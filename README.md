# Awesome Insane Prompts

**Unexpected AI requests and what happened when people tried them.**

[Browse 22 cases by task](#browse-by-task) · [Browse by tag](#browse-by-tag) · [Submit a case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)

<a id="see-the-results"></a>

## Featured cases

| [Make the invisible steps of an algorithm visible](#case-word-cloud) | [给熟词写一条不正经的词典释义](#case-word-cards) |
| :---: | :---: |
| [<img src="https://static.simonwillison.net/static/2026/animated-word-cloud-demo.gif" alt="Play the animation" height="220">](#case-word-cloud) | [<img src="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png" alt="看「OpenAI」词卡" height="220">](#case-word-cards) |
| [Play the animation](https://tools.simonwillison.net/animated-word-cloud) | [看「OpenAI」词卡](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png) |

- **[Ask a critic to infer your intent before you reveal it](#case-cold-read)** · [Read the author’s conversation](https://uthiopia.com/chatgpt-literary-critic/)
- **[只用代码拍《桃花源记》，把镜头和光色留给导演](#case-peach-blossom-film)** · [看《桃花源记》短片片段](https://x.com/abdussamad22940/status/2124081138432131161)

## Browse by task

<a id="tag-task-create"></a>

<details><summary><strong>Writing &amp; creative work</strong> · 6</summary>

- [Give a painting a playable rule](#case-fog-game)
- [给熟词写一条不正经的词典释义](#case-word-cards)
- [让直译、意译、文学译法同台](#case-translation-triptych)
- [Test a writer with a lifetime word budget](#case-forty-seven-words)
- [Ask a critic to infer your intent before you reveal it](#case-cold-read)
- [只用代码拍《桃花源记》，把镜头和光色留给导演](#case-peach-blossom-film)

</details>

<a id="tag-task-learn"></a>

<details><summary><strong>Learning &amp; teaching</strong> · 7</summary>

- [Make the invisible steps of an algorithm visible](#case-word-cloud)
- [Switch seats and teach the AI](#case-teach-the-ai)
- [Rebuild a historical machine so you can watch its memory change](#case-relay-mouse)
- [Rehearse a decision that has consequences](#case-simulator)
- [Turn a real piano into the controller for a practice game](#case-piano-practice)
- [让 Claude 分派任务、Codex 动手，把读者反馈变成词汇练习](#case-ogden-feedback)
- [Ask for a live classroom experiment and keep the inconclusive first round](#case-classroom-eeg)

</details>

<a id="tag-task-work"></a>

<details><summary><strong>Product &amp; knowledge work</strong> · 6</summary>

- [Make the interviewer resolve decisions in dependency order](#case-design-tree)
- [Give every new source an editing job in your wiki](#case-wiki-ingest)
- [替顾客追问卖点到底有什么用](#case-so-what)
- [Turn one market brief into a launch kit](#case-launch-kit)
- [Let the empty résumé decide what the AI asks next](#case-resume-interview)
- [Read the US economy through a Civilization-style game map](#case-census-game-map)

</details>

<a id="tag-task-build"></a>

<details><summary><strong>Software &amp; evaluation</strong> · 2</summary>

- [让客户端提速 100 倍，内存和安装包同时缩到百分之一](#case-hundredfold)
- [Give sixteen models the same absurd drawing test](#case-pelican)

</details>

<a id="tag-task-life"></a>

<details><summary><strong>Everyday life</strong> · 1</summary>

- [Set a mystery-box cooking challenge with a photo](#case-mystery-pantry)

</details>

## Cases

<a id="group-challenge"></a>

### Set an unusual constraint

<a id="case-hundredfold"></a>

#### 让客户端提速 100 倍，内存和安装包同时缩到百分之一

提问者同时给速度、内存和安装包设了目标。截图里，模型提到了运行时开销和删减功能的代价。原帖只展示了这段分析。

> fundamental hardware limitations and runtime overhead prevent gains of that magnitude without completely changing the product definition.

[数字生命卡兹克 (@Khazix0918)](https://x.com/Khazix0918/status/2127599413153730643) · [看原帖里的英文分析](https://x.com/Khazix0918/status/2127599413153730643/photo/1)

**What to try** · 拿同一份代码做对照，把「尽量优化」换成三个明确的百倍目标，看模型提出的方案和取舍有没有实质变化。

<details><summary>Original prompt</summary>

```text
帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法
```

</details>

*Tags* · [Software & evaluation](#tag-task-build) · [Set an unusual constraint](#group-challenge) · [Published conversation](#tag-evidence-exchange) · [Full prompt](#tag-prompt-original) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="case-pelican"></a>

#### Give sixteen models the same absurd drawing test

Willison ran his original short request across 16 models and published their drawings. The pictures expose different failures of spatial reasoning.

[Simon Willison](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/) · [Compare the drawings](https://github.com/simonw/pelican-bicycle/blob/main/README.md)

<details><summary>Original prompt</summary>

```text
Generate an SVG of a pelican riding a bicycle
```

</details>

*Tags* · [Software & evaluation](#tag-task-build) · [Set an unusual constraint](#group-challenge) · [Published example](#tag-evidence-artifact) · [Full prompt](#tag-prompt-original)

<a id="case-mystery-pantry"></a>

#### Set a mystery-box cooking challenge with a photo

Morrison tried three models with the same photo, including anchovies and canned peaches. One model invented an extra ingredient during identification; the article compares recipe proposals.

[Ryan Morrison](https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results)

**What to try** · Have the model list the ingredients it can see for you to confirm before it proposes a recipe. Check whether that extra turn catches ingredients it invented.

*Tags* · [Everyday life](#tag-task-life) · [Set an unusual constraint](#group-challenge) · [Author's account](#tag-evidence-account) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="case-forty-seven-words"></a>

#### Test a writer with a lifetime word budget

Mollick's version gives a parent 47 remaining words and a newborn. He publishes a four-model comparison and points out a counting error in one response.

[Ethan Mollick](https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview)

*Tags* · [Writing & creative work](#tag-task-create) · [Set an unusual constraint](#group-challenge) · [Published example](#tag-evidence-artifact)

<a id="case-cold-read"></a>

#### Ask a critic to infer your intent before you reveal it

Stranger opened with a link to his book, shared pages during the exchange and later discussed his intentions. He published the conversation, including a second reading that asks the model to set his later explanations aside.

> What happens if you make the author disappear by multiplying him?

[Yves-Marie Stranger](https://uthiopia.com/chatgpt-literary-critic/) · [Read the author’s conversation](https://uthiopia.com/chatgpt-literary-critic/)

*Tags* · [Writing & creative work](#tag-task-create) · [Set an unusual constraint](#group-challenge) · [Published conversation](#tag-evidence-exchange)

<a id="case-peach-blossom-film"></a>

#### 只用代码拍《桃花源记》，把镜头和光色留给导演

这份图形学作业给短片定了一个约束：所有画面都从代码渲染。作者让 Claude 写 Python，在 Blender 里搭场景，自己定镜头、灯光和色彩，再要求它返工。原帖放出了成片片段。

[cookiesheep](https://x.com/abdussamad22940/status/2124081138432131161) · [看《桃花源记》短片片段](https://x.com/abdussamad22940/status/2124081138432131161) · [看作者解释自己和 Claude 怎么分工](https://x.com/abdussamad22940/status/2124081895663399413)

**What to try** · 做一个镜头时，先说清哪部分让模型实现、哪部分由你决定。比如让模型按你的镜头和灯光要求写场景代码，再看返工时能不能只改指定细节。

*Tags* · [Writing & creative work](#tag-task-create) · [Set an unusual constraint](#group-challenge) · [Published example](#tag-evidence-artifact) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="group-make"></a>

### Ask for a working artifact

<a id="case-fog-game"></a>

#### Give a painting a playable rule

Mollick shared a game in which the player controls the fog covering a city. A reader linked a remix that adds rain.

[Ethan Mollick](https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe)

<details><summary>Original prompt</summary>

```text
use this picture as inspiration to create a working game for me.
```

</details>

*Tags* · [Writing & creative work](#tag-task-create) · [Ask for a working artifact](#group-make) · [Published example](#tag-evidence-artifact) · [Full prompt](#tag-prompt-original)

<a id="case-word-cards"></a>

#### 给熟词写一条不正经的词典释义

李继刚发布的成品把「OpenAI」排成一张词卡，配上中文释义和拼音，用一句讽刺来点出词义与现实的距离。原提示词给出了这套写法。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org) · [看「OpenAI」词卡](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)

<details><summary>Prompt excerpt</summary>

> 你会用一个特殊视角来解释一个词汇

</details>

*Tags* · [Writing & creative work](#tag-task-create) · [Ask for a working artifact](#group-make) · [Published example](#tag-evidence-artifact) · [Prompt excerpt](#tag-prompt-excerpt)

<a id="case-wiki-ingest"></a>

#### Give every new source an editing job in your wiki

Karpathy published a reusable workflow for ingesting sources, querying the resulting wiki and checking it for stale or contradictory claims.

[Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

*Tags* · [Product & knowledge work](#tag-task-work) · [Ask for a working artifact](#group-make) · [Published method](#tag-evidence-template)

<a id="case-launch-kit"></a>

#### Turn one market brief into a launch kit

Mollick documented a 30-minute experiment spanning market research, copy, graphics and video using several tools and prompts. The time covers his experiment.

[Ethan Mollick](https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes)

*Tags* · [Product & knowledge work](#tag-task-work) · [Ask for a working artifact](#group-make) · [Author's account](#tag-evidence-account)

<a id="case-piano-practice"></a>

#### Turn a real piano into the controller for a practice game

Leachman asked Claude to build a tutor that listens to his daughter's keystrokes as she plays. The app shows the score and keyboard, then unlocks a rhythm game once the player passes the sheet-music exercise. The published tutor accepts a USB MIDI keyboard.

[Ryan Leachman](https://x.com/RG_Leachman/status/2035537289812816128) · [See Little Maestro Piano Tutor](https://ryanleachmaniac.gumroad.com/l/fojktx) · [Read the author's explanation of how the game unlocks](https://x.com/RG_Leachman/status/2035699313498783943)

*Tags* · [Learning & teaching](#tag-task-learn) · [Ask for a working artifact](#group-make) · [Published example](#tag-evidence-artifact)

<a id="case-census-game-map"></a>

#### Read the US economy through a Civilization-style game map

Karpathy asked Claude to populate a strategy-game map with real US data. On the published map, gold represents GDP. Readers can locate a city, switch map layers and consult an almanac that explains the figures. The map covers the contiguous United States.

[Andrej Karpathy](https://x.com/karpathy/status/2125779541952246039) · [Explore the map and its almanac](https://karpathy.ai/usaciv/)

**What to try** · Ask the model to map real measures to familiar game rules, such as GDP to gold. Give each mapping a source readers can open and see whether they can trace the numbers back.

Reuse report · [Shankar M (JupiteX)](https://x.com/shankar_aca/status/2126262215124910522) · Shankar credits Karpathy’s map as the inspiration for BHARAT. His team used 21 public datasets to make a 3D map of India and added a time slider to compare districts across years. [Open the result](https://jupitex.ai/bharat/)

*Tags* · [Product & knowledge work](#tag-task-work) · [Ask for a working artifact](#group-make) · [Published example](#tag-evidence-artifact) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="case-ogden-feedback"></a>

#### 让 Claude 分派任务、Codex 动手，把读者反馈变成词汇练习

虎小象把基础英语手册发到 X 收意见，再让 Claude 审核、分派修改，由 Codex 实现。更新后的手册可以翻卡练习，也可以点一个词比较近义词。原帖列出了这一轮反馈带来的改动。

[虎小象](https://x.com/hx831126/status/2058745771986661643) · [翻看 850 词手册](https://ogden.munch.love/)

*Tags* · [Learning & teaching](#tag-task-learn) · [Ask for a working artifact](#group-make) · [Published example](#tag-evidence-artifact)

<a id="group-ask"></a>

### Let the AI take the other seat

<a id="case-design-tree"></a>

#### Make the interviewer resolve decisions in dependency order

Pocock's published skill recomputes which questions are ready after each round and has the agent investigate discoverable facts itself.

[Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)

<details><summary>Prompt excerpt</summary>

> Interview the user relentlessly until you reach a shared understanding.

</details>

*Tags* · [Product & knowledge work](#tag-task-work) · [Let the AI take the other seat](#group-ask) · [Published method](#tag-evidence-template) · [Prompt excerpt](#tag-prompt-excerpt)

<a id="case-teach-the-ai"></a>

#### Switch seats and teach the AI

The educators describe an AI learner that produces explanations for students to critique. They also document a failure mode where it starts playing both roles.

[Ethan Mollick & Lilach Mollick](https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html)

**What to try** · After assigning the AI the learner role, ask it to stop after its first explanation and wait for your critique. Check whether it still writes the teacher’s part.

*Tags* · [Learning & teaching](#tag-task-learn) · [Let the AI take the other seat](#group-ask) · [Published method](#tag-evidence-template) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="case-so-what"></a>

#### 替顾客追问卖点到底有什么用

作者给出的成品把「核心卖点」和「用户买点」分开写在一张卡上。原提示词里可以看到从功能到使用场景、再到排版的过程。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org) · [看卖点卡片](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png)

<details><summary>Prompt excerpt</summary>

> 将产品卖点转换为用户买点

</details>

*Tags* · [Product & knowledge work](#tag-task-work) · [Let the AI take the other seat](#group-ask) · [Published example](#tag-evidence-artifact) · [Prompt excerpt](#tag-prompt-excerpt)

<a id="case-simulator"></a>

#### Rehearse a decision that has consequences

The Mollicks' published simulator prompt specifies a consequential choice after four exchanges, followed by feedback on the learner's performance.

[Ethan Mollick & Lilach Mollick](https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD)

*Tags* · [Learning & teaching](#tag-task-learn) · [Let the AI take the other seat](#group-ask) · [Published method](#tag-evidence-template)

<a id="case-resume-interview"></a>

#### Let the empty résumé decide what the AI asks next

Ramonov gives ChatGPT a résumé template and asks it to interview the applicant until it can fill the gaps. She suggests supplying the job description to guide the wording. Her post includes the template and a 35-second video.

[Sabrina Ramonov](https://x.com/Sabrina_Ramonov/status/2031229338394243525)

**What to try** · Give the model a blank template and ask it to use the empty fields to choose its next question and decide when to stop. Try the same setup with an intake form or a project brief.

<details><summary>Original prompt</summary>

```text
interview me one question at a time until you've got enough info to fill this out.
```

</details>

*Tags* · [Product & knowledge work](#tag-task-work) · [Let the AI take the other seat](#group-ask) · [Published method](#tag-evidence-template) · [Full prompt](#tag-prompt-original) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="group-explain"></a>

### Make the process visible

<a id="case-word-cloud"></a>

#### Make the invisible steps of an algorithm visible

Willison links the interactive animation and a recording. The boxes show the algorithm trying positions along a spiral until a word fits.

[Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/) · [Play the animation](https://tools.simonwillison.net/animated-word-cloud)

**What to try** · Ask for a step-through view that shows each rejected placement as well as the final position. Try it on a process where the intermediate decisions are hard to see.

<details><summary>Prompt excerpt</summary>

> Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.

</details>

*Tags* · [Learning & teaching](#tag-task-learn) · [Make the process visible](#group-explain) · [Published example](#tag-evidence-artifact) · [Prompt excerpt](#tag-prompt-excerpt) · [Prompt idea](#tag-prompt-prompt-idea)

<a id="case-relay-mouse"></a>

#### Rebuild a historical machine so you can watch its memory change

The author publishes a working simulation with relay and ladder-logic views. The original wiring was unavailable to the author, so historical fidelity remains uncertain.

[rupello](https://github.com/rupello/theseus/) · [Run the maze simulation](https://rupello.github.io/theseus/)

*Tags* · [Learning & teaching](#tag-task-learn) · [Make the process visible](#group-explain) · [Published example](#tag-evidence-artifact)

<a id="case-translation-triptych"></a>

#### 让直译、意译、文学译法同台

原作者的提示词把「信、达、雅」三层处理放到同一张卡片上，并附有示例句。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org)

<details><summary>Prompt excerpt</summary>

> 将用户输入按信达雅三层标准翻译为中文

</details>

*Tags* · [Writing & creative work](#tag-task-create) · [Make the process visible](#group-explain) · [Published method](#tag-evidence-template) · [Prompt excerpt](#tag-prompt-excerpt)

<a id="case-classroom-eeg"></a>

#### Ask for a live classroom experiment and keep the inconclusive first round

A professor asked Claude Code to build and analyze an EEG exercise for a neuroscience class. In the first game, one participant played 20 rounds. The author reported too few losses and crashes to run the planned comparison. The thread then follows a second task in which the participant judged photographs and received feedback.

[REMAZINE (@gdrpaul)](https://x.com/gdrpaul/status/2127824193475797355) · [See the second task's results chart](https://x.com/gdrpaul/status/2127824204477411500) · [Read why the author skipped the first comparison](https://x.com/gdrpaul/status/2127824196399186403)

**What to try** · When asking for an analysis, also ask what data would make the comparison possible and when to report that there is too little. Test it on a small pilot dataset with very few events.

*Tags* · [Learning & teaching](#tag-task-learn) · [Make the process visible](#group-explain) · [Author's account](#tag-evidence-account) · [Prompt idea](#tag-prompt-prompt-idea)

## Browse by tag

[Task](#browse-by-task) · [Prompt pattern](#cases) · [Evidence](#evidence) · [Prompt availability](#prompt-availability)

### Evidence

<a id="tag-evidence-artifact"></a>

<details><summary><strong>Published example</strong> · 11</summary>

- [Give a painting a playable rule](#case-fog-game)
- [Make the invisible steps of an algorithm visible](#case-word-cloud)
- [给熟词写一条不正经的词典释义](#case-word-cards)
- [Rebuild a historical machine so you can watch its memory change](#case-relay-mouse)
- [Give sixteen models the same absurd drawing test](#case-pelican)
- [替顾客追问卖点到底有什么用](#case-so-what)
- [Test a writer with a lifetime word budget](#case-forty-seven-words)
- [只用代码拍《桃花源记》，把镜头和光色留给导演](#case-peach-blossom-film)
- [Turn a real piano into the controller for a practice game](#case-piano-practice)
- [Read the US economy through a Civilization-style game map](#case-census-game-map)
- [让 Claude 分派任务、Codex 动手，把读者反馈变成词汇练习](#case-ogden-feedback)

</details>

<a id="tag-evidence-exchange"></a>

<details><summary><strong>Published conversation</strong> · 2</summary>

- [让客户端提速 100 倍，内存和安装包同时缩到百分之一](#case-hundredfold)
- [Ask a critic to infer your intent before you reveal it](#case-cold-read)

</details>

<a id="tag-evidence-account"></a>

<details><summary><strong>Author&#x27;s account</strong> · 3</summary>

- [Set a mystery-box cooking challenge with a photo](#case-mystery-pantry)
- [Turn one market brief into a launch kit](#case-launch-kit)
- [Ask for a live classroom experiment and keep the inconclusive first round](#case-classroom-eeg)

</details>

<a id="tag-evidence-template"></a>

<details><summary><strong>Published method</strong> · 6</summary>

- [Make the interviewer resolve decisions in dependency order](#case-design-tree)
- [Switch seats and teach the AI](#case-teach-the-ai)
- [Give every new source an editing job in your wiki](#case-wiki-ingest)
- [Rehearse a decision that has consequences](#case-simulator)
- [让直译、意译、文学译法同台](#case-translation-triptych)
- [Let the empty résumé decide what the AI asks next](#case-resume-interview)

</details>

### Prompt availability

<a id="tag-prompt-original"></a>

<details><summary><strong>Full prompt</strong> · 4</summary>

- [让客户端提速 100 倍，内存和安装包同时缩到百分之一](#case-hundredfold)
- [Give a painting a playable rule](#case-fog-game)
- [Give sixteen models the same absurd drawing test](#case-pelican)
- [Let the empty résumé decide what the AI asks next](#case-resume-interview)

</details>

<a id="tag-prompt-excerpt"></a>

<details><summary><strong>Prompt excerpt</strong> · 5</summary>

- [Make the invisible steps of an algorithm visible](#case-word-cloud)
- [Make the interviewer resolve decisions in dependency order](#case-design-tree)
- [给熟词写一条不正经的词典释义](#case-word-cards)
- [替顾客追问卖点到底有什么用](#case-so-what)
- [让直译、意译、文学译法同台](#case-translation-triptych)

</details>

<a id="tag-prompt-prompt-idea"></a>

<details><summary><strong>Prompt idea</strong> · 8</summary>

- [让客户端提速 100 倍，内存和安装包同时缩到百分之一](#case-hundredfold)
- [Make the invisible steps of an algorithm visible](#case-word-cloud)
- [Switch seats and teach the AI](#case-teach-the-ai)
- [Set a mystery-box cooking challenge with a photo](#case-mystery-pantry)
- [只用代码拍《桃花源记》，把镜头和光色留给导演](#case-peach-blossom-film)
- [Let the empty résumé decide what the AI asks next](#case-resume-interview)
- [Read the US economy through a Civilization-style game map](#case-census-game-map)
- [Ask for a live classroom experiment and keep the inconclusive first round](#case-classroom-eeg)

</details>

<details><summary>Combine tags from a local clone</summary>

```shell
python3 scripts/render.py --filter task=learn --filter prompt=excerpt
```

</details>

## Contribute

[Submit a case or share a test](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Include what you asked, what happened and a link to the result. If you ran a comparison, include what you kept fixed.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
