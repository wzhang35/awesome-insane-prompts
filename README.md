# Awesome Insane Prompts

[English](README.md) · [简体中文](README.zh-CN.md)

What game could you make from a painting? How much of a writer’s intent could you read from a few pages? Explore unusual requests people have actually made of AI, with sources and prompts you can adapt.

16 cases · Latest addition 2026-12-02

## See the results

| Case and prompt | From the original work |
| --- | --- |
| [Make the invisible steps of an algorithm visible](#case-word-cloud)<br>Simon Willison | [<img src="https://static.simonwillison.net/static/2026/animated-word-cloud-demo.gif" alt="Play the animation" width="175">](https://tools.simonwillison.net/animated-word-cloud)<br>[Play the animation](https://tools.simonwillison.net/animated-word-cloud) |
| [Give a familiar word an unofficial dictionary entry](#case-word-cards)<br>李继刚 | [<img src="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png" alt="Read the OpenAI word card" width="175">](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)<br>[Read the OpenAI word card](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png) |
| [Ask a critic to infer your intent before you reveal it](#case-cold-read)<br>Yves-Marie Stranger | “What happens if you make the author disappear by multiplying him?”<br>[Read the author’s conversation](https://uthiopia.com/chatgpt-literary-critic/) |

## Browse by task

- **Writing & making things** · [Give a painting a playable rule](#case-fog-game) / [Give a familiar word an unofficial dictionary entry](#case-word-cards) / [Keep three translations so the reader can see what changed](#case-translation-triptych) / [Test a writer with a lifetime word budget](#case-forty-seven-words) / [Ask a critic to infer your intent before you reveal it](#case-cold-read)
- **Learning & teaching** · [Make the invisible steps of an algorithm visible](#case-word-cloud) / [Switch seats and teach the AI](#case-teach-the-ai) / [Rebuild a historical machine so you can watch its memory change](#case-relay-mouse) / [Rehearse a decision that has consequences](#case-simulator)
- **Product & knowledge work** · [Make the interviewer resolve decisions in dependency order](#case-design-tree) / [Give every new source an editing job in your wiki](#case-wiki-ingest) / [Make a product feature survive the customer's “so what?”](#case-so-what) / [Turn one market brief into a launch kit](#case-launch-kit)
- **Software & model evaluation** · [Ask for three impossible improvements at once](#case-hundredfold) / [Give sixteen models the same absurd drawing test](#case-pelican)
- **Everyday life** · [Set a mystery-box cooking challenge with a photo](#case-mystery-pantry)

[Set an unusual constraint](#group-challenge) · [Ask for a working artifact](#group-make) · [Let the AI take the other seat](#group-ask) · [Make the process visible](#group-explain)

<a id="group-challenge"></a>

## Set an unusual constraint

<a id="case-hundredfold"></a>

### Ask for three impossible improvements at once

The screenshot shows a request about speed, memory and package size. The model discusses runtime limits and the possibility of dropping features. The post contains no benchmark.

[数字生命卡兹克 (@Khazix0918)](https://x.com/Khazix0918/status/2127599413153730643) · Published conversation · Source in ZH · 2026-12-01

**Original prompt**

```text
帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法
```

**What to bring** Your application, current measurements and features to preserve.

**Prompt to adapt**

```text
Our desktop app should launch 100× faster, use 1/100 of the memory and ship in 1/100 of
the space.
Keep the same features.
Which target breaks first?
Name one measurement that could change your answer.
```

<a id="case-pelican"></a>

### Give sixteen models the same absurd drawing test

Willison ran his original short request across 16 models and published their drawings. The pictures expose different failures of spatial reasoning.

[Simon Willison](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/) · Published example · Source in EN · 2024-10-25 · [Compare the drawings](https://github.com/simonw/pelican-bicycle/blob/main/README.md)

**Original prompt**

```text
Generate an SVG of a pelican riding a bicycle
```

**What to bring** Give each model the same request and render the returned SVGs.

**Prompt to adapt**

```text
Draw an SVG of a pelican pedalling a bicycle.
I will give each model the same request and compare where the feet, pedals, beak and
wheels end up.
```

<a id="case-mystery-pantry"></a>

### Set a mystery-box cooking challenge with a photo

Morrison tried three models with the same photo, including anchovies and canned peaches. One model invented an extra ingredient during identification; the article compares recipe proposals.

[Ryan Morrison](https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results) · Author's account · Source in EN · 2024-03-18

**What to bring** Take one photo showing the ingredients you want to use.

**Prompt to adapt**

```text
Here is today's mystery box.
List the items you see and mark anything uncertain.
Design one dish that uses every confirmed item, even the awkward pairing.
Show where each one goes.
```

<a id="case-forty-seven-words"></a>

### Test a writer with a lifetime word budget

Mollick's version gives a parent 47 remaining words and a newborn. He publishes a four-model comparison and points out a counting error in one response.

[Ethan Mollick](https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview) · Published example · Source in EN · 2025-11-12

**What to bring** Use the same fictional premise for every model you compare.

**Prompt to adapt**

```text
A character has twelve spoken words left for the rest of her life.
Her sister calls after ten years of silence.
Write the scene in one paragraph.
I will count the dialogue and read it for emotional credibility.
```

<a id="case-cold-read"></a>

### Ask a critic to infer your intent before you reveal it

Stranger opened with a link to his book, shared pages during the exchange and later discussed his intentions. He published the conversation, including a second reading that asks the model to set his later explanations aside.

[Yves-Marie Stranger](https://uthiopia.com/chatgpt-literary-critic/) · Published conversation · Source in EN · 2026-09-12

**What to bring** Give the AI a few pages and keep your own notes for the follow-up.

**Prompt to adapt**

```text
Read these pages without my author's note.
What do you think the writer believes about memory?
Point to three details and offer a competing reading.
I'll show you my notes once your reading is on record.
```

<a id="group-make"></a>

## Ask for a working artifact

<a id="case-fog-game"></a>

### Give a painting a playable rule

Mollick shared a game in which the player controls the fog covering a city. A reader linked a remix that adds rain.

[Ethan Mollick](https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe) · Published example · Source in EN

**Original prompt**

```text
use this picture as inspiration to create a working game for me.
```

**What to bring** Attach a picture with a scene a player could explore.

**Prompt to adapt**

```text
Look at this picture.
Choose one thing I can change inside the scene and turn that into the main rule of a
tiny playable game.
Keep the palette.
Give me a working first level.
```

<a id="case-word-cards"></a>

### Give a familiar word an unofficial dictionary entry

Li’s published card reinterprets the name OpenAI in Chinese, with an English label, pinyin and a satirical definition. The source prompt shows how he asked for that format.

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org) · Published example · Source in ZH · [Read the OpenAI word card](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)

Original excerpt · “你会用一个特殊视角来解释一个词汇”

**What to bring** Pick a familiar phrase. The example uses “strategic alignment.”

**Prompt to adapt**

```text
Take the phrase “strategic alignment.” In one dry metaphor, describe a scene where
someone would actually say it.
Put the phrase, the line and a tiny drawing on a shareable vocabulary card.
```

<a id="case-wiki-ingest"></a>

### Give every new source an editing job in your wiki

Karpathy published a reusable workflow for ingesting sources, querying the resulting wiki and checking it for stale or contradictory claims.

[Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) · Published method · Source in EN · 2026-04-04

**What to bring** A new source and a project wiki the assistant can read and edit.

**Prompt to adapt**

```text
Read this new interview alongside my project wiki.
Update the pages its evidence changes.
Link each revision to the interview, flag disagreements with older material and leave a
short change log.
```

<a id="case-launch-kit"></a>

### Turn one market brief into a launch kit

Mollick documented a 30-minute experiment spanning market research, copy, graphics and video using several tools and prompts. The time covers his experiment.

[Ethan Mollick](https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes) · Author's account · Source in EN · 2023-03-25

**What to bring** A product brief, audience notes and claims you can substantiate.

**Prompt to adapt**

```text
Use the market notes for this teaching game to pick an audience and a promise.
Carry those two decisions through a landing page, a launch email and a video storyboard.
Keep the claims traceable to the brief.
```

<a id="group-ask"></a>

## Let the AI take the other seat

<a id="case-design-tree"></a>

### Make the interviewer resolve decisions in dependency order

Pocock's published skill recomputes which questions are ready after each round and has the agent investigate discoverable facts itself.

[Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) · Published method · Source in EN

Original excerpt · “Interview the user relentlessly until you reach a shared understanding.”

**What to bring** Paste a plan with a few decisions still open.

**Prompt to adapt**

```text
Read my plan.
Which decisions can we settle with what we know today?
Ask those together and recommend an answer to each.
Keep the decisions that depend on my answers for the next round.
```

<a id="case-teach-the-ai"></a>

### Switch seats and teach the AI

The educators describe an AI learner that produces explanations for students to critique. They also document a failure mode where it starts playing both roles.

[Ethan Mollick & Lilach Mollick](https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html) · Published method · Source in EN

**What to bring** Choose a concept you know well enough to correct.

**Prompt to adapt**

```text
Act as a new analyst learning correlation.
Explain it to me with a fresh example, then wait while I mark up your answer.
Ask me to justify one correction before you try again.
```

<a id="case-so-what"></a>

### Make a product feature survive the customer's “so what?”

Li published a two-part example card with the feature at the top and a benefit expressed from the buyer’s perspective beneath it. His source prompt includes the steps and the layout.

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org) · Published example · Source in ZH · [Open the product benefit card](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png)

Original excerpt · “将产品卖点转换为用户买点”

**What to bring** One feature and the person who might care about it.

**Prompt to adapt**

```text
Our headline says “offline sync.” Be the commuter reading it on a train.
Keep asking what changes for you until the answer describes a moment you would care
about.
Write the card in your own words.
```

<a id="case-simulator"></a>

### Rehearse a decision that has consequences

The Mollicks' published simulator prompt specifies a consequential choice after four exchanges, followed by feedback on the learner's performance.

[Ethan Mollick & Lilach Mollick](https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD) · Published method · Source in EN

**What to bring** Pick an upcoming decision and assign each side a role.

**Prompt to adapt**

```text
Play the venue manager for a sold-out event.
I am the organizer.
Give me a scheduling conflict and respond only as the manager.
Let my decision change what happens next.
Debrief me after the negotiation.
```

<a id="group-explain"></a>

## Make the process visible

<a id="case-word-cloud"></a>

### Make the invisible steps of an algorithm visible

Willison links the interactive animation and a recording. The boxes show the algorithm trying positions along a spiral until a word fits.

[Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/) · Published example · Source in EN · [Play the animation](https://tools.simonwillison.net/animated-word-cloud)

Original excerpt · “Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.”

**What to bring** Give the AI the word-placement algorithm or its code, plus a paragraph of sample text.

**Prompt to adapt**

```text
Animate the placement of one word in this word cloud.
Draw every rejected position as well as the final one.
Give me a pause button and a single-step control so I can see why a word landed there.
```

<a id="case-relay-mouse"></a>

### Rebuild a historical machine so you can watch its memory change

The author publishes a working simulation with relay and ladder-logic views. The original wiring was unavailable to the author, so historical fidelity remains uncertain.

[rupello](https://github.com/rupello/theseus/) · Published example · Source in EN · [Run the maze simulation](https://rupello.github.io/theseus/)

**What to bring** Provide a description of the maze mouse and any available diagrams.

**Prompt to adapt**

```text
Build a small maze mouse simulation.
When it reaches a junction, light up the relay that records its choice.
Give me a second run through the same maze so I can see what it remembered.
Mark any wiring you had to assume.
```

<a id="case-translation-triptych"></a>

### Keep three translations so the reader can see what changed

Li's published prompt makes the successive choices in 信、达、雅 visible on one card and includes example lines.

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org) · Published method · Source in ZH

Original excerpt · “将用户输入按信达雅三层标准翻译为中文”

**What to bring** One sentence and enough context to understand who is speaking.

**Prompt to adapt**

```text
Translate this line into Chinese three times.
First preserve the literal meaning.
Then make the same thought sound natural in this conversation.
Finally compress it into a literary line.
Put all three beside the original.
```

## Contribute

[Suggest a case or share a result](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml) with the author, request and what happened.

[Correct a credit or request removal](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Catalogue data](data/cases.json)
