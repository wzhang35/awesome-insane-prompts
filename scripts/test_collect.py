"""Offline regression tests. Run python3 -m unittest discover -s scripts."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date, datetime
from pathlib import Path
from unittest.mock import patch

from collect import ROOT, launch_brief, record_signals, review_checks


class SupplementalReviewTest(unittest.TestCase):
    old = "2026-12-11T07:42:25+08:00 exclusive"
    current = "2026-12-12T07:41:04+08:00 exclusive"

    def setUp(self):
        (ROOT / "tmp").mkdir(exist_ok=True)
        tmp = tempfile.TemporaryDirectory(dir=ROOT / "tmp")
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "discovery.sqlite3"
        self.log = self.db.with_name("daily.jsonl")
        self.today = dict(status="complete", run_started_sgt="2026-12-12T07:39:00+08:00",
                          checked_at="2026-12-12T07:50:00+08:00", x_access="available",
                          search_cutoff_sgt=self.current, x_searches=["test"],
                          unique_feed_and_search_cards_read=101, launches={})
        self.rows = {11: dict(checked_at="2026-12-11T08:00:00+08:00", search_cutoff_sgt=self.old),
                     12: self.today}
        record_signals(self.db, date(2026, 12, 12), [])

    def brief(self, day=12, record=False, now="2026-12-14T15:00:00+08:00"):
        self.log.write_text("".join(json.dumps({"date_sgt": str(date(2026, 12, d)), "daily_review": row})
                                    + "\n" for d, row in self.rows.items()))
        with patch("collect.release_signals", return_value=[]), redirect_stdout(io.StringIO()) as out:
            launch_brief(self.db, date(2026, 12, day), datetime.fromisoformat(now),
                         check=not record, record=record)
        if record:
            return json.loads(out.getvalue().splitlines()[0])

    def block(self, day=12):
        self.today.update(x_access="restricted", x_blocked_at_sgt=f"2026-12-{day}T14:00:00+08:00",
                          checked_at=f"2026-12-{day}T14:10:00+08:00")

    def test_verified_sample_survives_multiple_supplements(self):
        self.brief()
        self.assertEqual(review_checks(self.db), ({}, {}))
        prior = self.brief(record=True)["prior_regular"]
        self.assertEqual(prior["checked_at"], self.today["checked_at"])
        self.block()
        self.brief()
        self.assertEqual(self.brief(record=True)["prior_regular"], prior)
        for change in (dict(search_cutoff_sgt=self.old), dict(search_cutoff_sgt="2026-12-12T13:45:00+08:00"),
                       dict(x_searches=[]), dict(unique_feed_and_search_cards_read=100),
                       dict(x_blocked_at_sgt=prior["checked_at"])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.rows[12] = dict(self.today, **change)
                self.brief()

    def test_first_pass_block_cannot_supply_its_own_checkpoint(self):
        self.today["prior_regular"] = dict(self.today)
        self.today["unique_feed_and_search_cards_read"] = 9
        self.block()
        self.assertNotIn("prior_regular", self.brief(record=True))
        with self.assertRaisesRegex(ValueError, "retain the last"):
            self.brief()
        self.today.update(search_cutoff_sgt=self.old)
        self.brief()

    def test_latest_progress_survives_supplements_and_expiry(self):
        self.brief(record=True, now="2026-12-12T08:00:00+08:00")
        self.today.update(unique_feed_and_search_cards_read=120, x_searches=["test", "second"],
                          checked_at="2026-12-12T09:10:00+08:00")
        self.brief()
        self.brief(record=True, now="2026-12-12T13:00:00+08:00")
        self.block()
        for now in ("2026-12-12T14:15:00+08:00", "2026-12-13T14:15:00+08:00"):
            self.rows[12] = self.today
            self.brief(record=True, now=now)
            for changes in (dict(unique_feed_and_search_cards_read=101), dict(x_searches=["test", "third"]),
                            dict(run_started_sgt="2026-12-12T07:40:00+08:00")):
                self.rows[12] = dict(self.today, **changes)
                for record in (False, True):
                    with self.subTest(changes=changes, record=record), self.assertRaisesRegex(ValueError, "preserve"):
                        self.brief(record=record, now=now)

    def test_incomplete_review_cannot_seed_a_checkpoint(self):
        self.today["unique_feed_and_search_cards_read"] = 99
        self.assertNotIn("prior_regular", self.brief(record=True))
        self.today["unique_feed_and_search_cards_read"] = 101
        record_signals(self.db, date(2026, 12, 12), [{"source": "Test", "error": "outage"}])
        self.assertNotIn("prior_regular", self.brief(record=True))

    def test_cutoff_is_parseable_and_observed_during_run_or_carried(self):
        for cutoff in (self.current.replace(" exclusive", " (exclusive)"), "2026-12-12T07:41:04",
                       "2026-12-12T08:00:00+08:00", "2026-12-12T07:37:00+08:00"):
            with self.subTest(cutoff=cutoff), self.assertRaises(ValueError):
                self.today["search_cutoff_sgt"] = cutoff
                self.brief()
        self.today["search_cutoff_sgt"] = self.old
        self.brief()
        self.assertNotIn("prior_regular", self.brief(record=True))

    def test_repeated_supplement_preserves_active_cooldown(self):
        self.brief(record=True, now="2026-12-12T13:00:00+08:00")
        self.block()
        until = "2026-12-14T09:00:00+08:00"
        self.today["x_retry_after_sgt"] = until
        now = "2026-12-12T15:00:00+08:00"
        self.assertEqual(self.brief(record=True, now=now)["x_retry_after_sgt"], until)
        self.brief(now=now)
        for change in (dict(x_blocked_at_sgt=None), dict(x_retry_after_sgt=None),
                       dict(unique_feed_and_search_cards_read=102), dict(x_searches=["test", "again"])):
            self.rows[12] = dict(self.today, **change)
            for record in (False, True):
                with self.subTest(change=change, record=record), self.assertRaisesRegex(ValueError, "cooldown"):
                    self.brief(record=record, now=now)
        self.rows[12] = self.today
        self.brief(record=True, now=until)
        self.assertNotIn("x_blocked_at_sgt", review_checks(self.db)[1][date(2026, 12, 12)])
        self.today.update(checked_at="2026-12-14T09:10:00+08:00", x_blocked_at_sgt=None,
                          x_retry_after_sgt=None, x_searches=["test", "again"])
        self.brief()

    def test_inherited_cooldown_can_expire_during_a_schedule(self):
        block = "2026-12-11T08:10:00+08:00"
        self.rows[11].update(x_blocked_at_sgt=block, checked_at="2026-12-11T08:11:00+08:00")
        self.today.update(x_blocked_at_sgt=block, search_cutoff_sgt=self.old,
                          unique_feed_and_search_cards_read=0, x_searches=[])
        self.brief(record=True, now="2026-12-12T07:51:00+08:00")
        self.brief()
        self.brief(record=True, now="2026-12-12T08:15:00+08:00")
        self.today.update(checked_at="2026-12-12T08:20:00+08:00", x_blocked_at_sgt="2026-12-12T08:14:00+08:00")
        with self.assertRaisesRegex(ValueError, "within the actual run"):
            self.brief()
        self.today.update(x_blocked_at_sgt="2026-12-12T08:17:00+08:00")
        self.brief()
        self.today.update(x_blocked_at_sgt=None, unique_feed_and_search_cards_read=100,
                          search_cutoff_sgt="2026-12-12T08:18:00+08:00")
        self.brief()
        self.assertIn("prior_regular", self.brief(record=True))

    def test_expired_block_cannot_excuse_new_activity(self):
        self.today.update(x_blocked_at_sgt="2026-12-12T07:42:00+08:00", search_cutoff_sgt=self.old,
                          unique_feed_and_search_cards_read=9, x_searches=[])
        self.brief()
        self.brief(record=True, now="2026-12-13T08:20:00+08:00")
        self.brief()
        self.today.update(unique_feed_and_search_cards_read=20, x_searches=["retry"],
                          checked_at="2026-12-13T08:33:00+08:00")
        for record in (False, True):
            with self.assertRaisesRegex(ValueError, "expired block"):
                self.brief(record=record, now="2026-12-13T08:35:00+08:00")
        self.today["x_blocked_at_sgt"] = "2026-12-13T08:31:00+08:00"
        self.brief()
        header = self.brief(record=True, now="2026-12-13T08:35:00+08:00")
        self.assertEqual(header["x_retry_after_sgt"], "2026-12-14T08:31:00+08:00")

    def test_followup_added_after_regular_pass_does_not_erase_its_cutoff(self):
        del self.rows[12]
        self.brief(record=True, now="2026-12-12T07:39:00+08:00")
        self.rows[12] = self.today
        self.brief()
        url = "https://example.com/earlier"
        self.rows[11]["launches"] = {url: dict(name="Test", note="found late", reviewed=[], gap="no sample")}
        header = self.brief(record=True, now="2026-12-12T08:25:00+08:00")
        self.assertIn(url, header["followups_due"])
        self.assertEqual(header["prior_regular"]["search_cutoff_sgt"], self.current)
        self.block()
        with self.assertRaisesRegex(ValueError, "missing follow-up"):
            self.brief()
        self.today["launches"] = self.rows[11]["launches"]
        self.brief()

    def test_other_schedule_block_freezes_supplemental_counts(self):
        self.brief(record=True, now="2026-12-12T08:25:00+08:00")
        block = "2026-12-13T07:45:00+08:00"
        self.rows[13] = dict(self.today, run_started_sgt="2026-12-13T07:40:00+08:00",
                             checked_at="2026-12-13T07:55:00+08:00", x_blocked_at_sgt=block,
                             x_searches=[], unique_feed_and_search_cards_read=1)
        record_signals(self.db, date(2026, 12, 13), [])
        self.brief(13)
        for _ in range(2):
            header = self.brief(record=True, now="2026-12-13T08:15:00+08:00")
            self.assertEqual(header["x_retry_after_sgt"], "2026-12-14T07:45:00+08:00")
        self.today.update(checked_at="2026-12-13T08:30:00+08:00", x_blocked_at_sgt=block)
        self.brief()
        self.today.update(unique_feed_and_search_cards_read=208, x_searches=["test", "again"])
        with self.assertRaisesRegex(ValueError, "cooldown"):
            self.brief()

    def test_interruption_before_copying_inherited_block_can_recover(self):
        self.rows[11].update(x_blocked_at_sgt="2026-12-11T08:10:00+08:00", checked_at="2026-12-11T08:12:00+08:00")
        del self.rows[12]
        self.brief(record=True, now="2026-12-12T07:39:00+08:00")
        self.rows[12] = dict(status="in_progress", run_started_sgt=self.today["run_started_sgt"])
        self.brief(record=True, now="2026-12-12T08:15:00+08:00")
        self.rows[12] = dict(self.today, checked_at="2026-12-12T08:30:00+08:00",
                             search_cutoff_sgt="2026-12-12T08:18:00+08:00")
        self.brief()

    def test_inherited_cooldown_still_verifies_after_source_recovers(self):
        block = "2026-12-11T08:10:00+08:00"
        self.rows[11].update(x_blocked_at_sgt=block, checked_at="2026-12-11T08:12:00+08:00")
        del self.rows[12]
        self.brief(record=True, now="2026-12-12T07:39:00+08:00")
        self.rows[12] = dict(self.today, x_blocked_at_sgt=block, search_cutoff_sgt=self.old,
                             unique_feed_and_search_cards_read=0, x_searches=[])
        self.brief()
        self.rows[11].update(x_blocked_at_sgt=None, checked_at="2026-12-12T08:25:00+08:00",
                             search_cutoff_sgt="2026-12-12T08:20:00+08:00")
        self.brief()

    def test_retry_without_own_sample_carries_latest_cutoff_during_new_block(self):
        del self.rows[12]
        self.brief(record=True, now="2026-12-12T07:39:00+08:00")
        self.today.update(x_blocked_at_sgt="2026-12-12T07:42:00+08:00", search_cutoff_sgt=self.old,
                          unique_feed_and_search_cards_read=1, x_searches=[])
        self.rows[12] = self.today
        self.brief()
        self.brief(13, record=True, now="2026-12-13T07:44:00+08:00")
        latest = "2026-12-13T07:45:00+08:00"
        self.rows[13] = dict(self.today, run_started_sgt="2026-12-13T07:44:00+08:00", x_blocked_at_sgt=None,
                             checked_at="2026-12-13T08:00:00+08:00", search_cutoff_sgt=latest,
                             unique_feed_and_search_cards_read=101)
        self.brief(13)
        self.brief(13, record=True, now="2026-12-13T08:10:00+08:00")
        block = "2026-12-13T08:11:00+08:00"
        self.rows[13].update(checked_at="2026-12-13T08:15:00+08:00", x_blocked_at_sgt=block)
        self.brief(13)
        self.assertNotIn("prior_regular", self.brief(record=True, now="2026-12-13T08:19:00+08:00"))
        self.today.update(checked_at="2026-12-13T08:25:00+08:00", x_blocked_at_sgt=block)
        with self.assertRaisesRegex(ValueError, "retain the last"):
            self.brief()
        self.today["search_cutoff_sgt"] = latest
        self.brief()

    def test_later_inherited_cutoff_is_not_a_regular_sample(self):
        self.today.update(x_blocked_at_sgt="2026-12-12T07:42:00+08:00", search_cutoff_sgt=self.old,
                          unique_feed_and_search_cards_read=1, x_searches=[])
        self.brief()
        latest = "2026-12-13T07:48:00+08:00"
        self.rows[13] = dict(checked_at="2026-12-13T08:00:00+08:00", search_cutoff_sgt=latest)
        self.brief(record=True, now="2026-12-13T08:15:00+08:00")
        self.today.update(x_blocked_at_sgt=None, checked_at="2026-12-13T08:45:00+08:00",
                          unique_feed_and_search_cards_read=102, search_cutoff_sgt=latest)
        self.brief()
        self.rows[14] = dict(checked_at="2026-12-14T08:00:00+08:00", search_cutoff_sgt="2026-12-14T07:48:00+08:00")
        self.assertNotIn("prior_regular", self.brief(record=True, now="2026-12-14T08:15:00+08:00"))
        self.block(day=14)
        self.today["search_cutoff_sgt"] = self.rows[14]["search_cutoff_sgt"]
        self.brief()

    def test_old_schedule_supplement_cannot_supersede_newer_sample(self):
        self.brief(record=True)
        self.block(day=13)
        self.brief()
        latest = "2026-12-13T07:42:00+08:00"
        self.rows[13] = dict(self.today, run_started_sgt="2026-12-13T07:40:00+08:00", x_access="available",
                             checked_at="2026-12-13T07:55:00+08:00", x_blocked_at_sgt=None, search_cutoff_sgt=latest)
        record_signals(self.db, date(2026, 12, 13), [])
        self.brief(13)
        self.rows[14] = dict(self.today, run_started_sgt="2026-12-14T07:40:00+08:00", x_searches=[],
                             checked_at="2026-12-14T07:50:00+08:00", unique_feed_and_search_cards_read=0,
                             search_cutoff_sgt=latest)
        record_signals(self.db, date(2026, 12, 14), [])
        self.brief(14)
        self.rows[14]["x_searches"] = ["too soon"]
        with self.assertRaisesRegex(ValueError, "cooldown"):
            self.brief(14)


class CatalogueNavigationTest(unittest.TestCase):
    def test_index_membership(self):
        from render import navigation
        case = dict(id="demo", title="Test & compare", interests=["critic", "experiments"],
                    resources=["live"], result={"github_video": "example"}, reuse=[{}])
        index = "\n".join(navigation([case]))
        self.assertEqual(index.count('href="#case-demo"'), 6)
        self.assertEqual(index.count("Test &amp; compare"), 6)
        self.assertNotIn("Open source", index)
        self.assertIn("Remixed by others (1)", index)
        self.assertIn("Inline videos (1)", index)
        self.assertEqual(case["resources"], ["live"])

    def test_case_order_and_links(self):
        from render import render
        cases = json.loads((ROOT / "data/cases.json").read_text())
        index, body = render(list(reversed(cases))).split("## All cases\n")
        quick = index.partition("Quick scan")[2].partition("</details>")[0]
        ordered = sorted(reversed(cases), key=lambda c: (c["added_on"], c["source_date"]), reverse=True)
        for case in ordered:
            self.assertEqual(body.count(f'id="case-{case["id"]}"'), 1)
        self.assertEqual(body.count('id="case-'), len(cases))
        positions = [body.index(f'id="case-{c["id"]}"') for c in ordered]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(quick.count('href="#case-'), min(20, len(cases)))
        for case in ordered[:20]:
            self.assertIn(f'href="#case-{case["id"]}"', quick)

    def test_quick_scan_limits_only_the_shortlist(self):
        from render import navigation
        cases = [dict(id=str(i), title=str(i), interests=["critic"], resources=[]) for i in range(200)]
        quick, rest = "\n".join(navigation(cases)).split("</details>", 1)
        self.assertEqual(quick.count("<li>"), 20)
        self.assertIn('href="#case-19"', quick)
        self.assertNotIn('href="#case-20"', quick)
        self.assertEqual(rest.count("<li>"), 200)
        self.assertIn('href="#case-199"', rest)
