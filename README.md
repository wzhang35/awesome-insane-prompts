# Awesome Insane Prompts

Real cases of people asking AI to do something unexpected, with original sources and reported outcomes. Selected cases include a prompt idea from the editors for you to test on your own task. Quotes and results stay in their original languages.

[Browse by task](#browse-by-task) · [Share a case or a result / 投稿或反馈](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)

22 cases · Latest addition 2026-12-02

## See the results

| Case | From the original work |
| --- | --- |
| [Make the invisible steps of an algorithm visible](#case-word-cloud)<br>Simon Willison | [<img src="https://static.simonwillison.net/static/2026/animated-word-cloud-demo.gif" alt="Play the animation" width="175">](https://tools.simonwillison.net/animated-word-cloud)<br>[Play the animation](https://tools.simonwillison.net/animated-word-cloud) |
| [给熟词写一条不正经的词典释义](#case-word-cards)<br>李继刚 | [<img src="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png" alt="看「OpenAI」词卡" width="175">](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)<br>[看「OpenAI」词卡](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png) |
| [Ask a critic to infer your intent before you reveal it](#case-cold-read)<br>Yves-Marie Stranger | “What happens if you make the author disappear by multiplying him?”<br>[Read the author’s conversation](https://uthiopia.com/chatgpt-literary-critic/) |
| [只用代码拍《桃花源记》，把镜头和光色留给导演](#case-peach-blossom-film)<br>cookiesheep | [看《桃花源记》短片片段](https://x.com/abdussamad22940/status/2124081138432131161) |

## Browse by task

- **Writing & making things** · [Give a painting a playable rule](#case-fog-game) / [给熟词写一条不正经的词典释义](#case-word-cards) / [让直译、意译、文学译法同台](#case-translation-triptych) / [Test a writer with a lifetime word budget](#case-forty-seven-words) / [Ask a critic to infer your intent before you reveal it](#case-cold-read) / [只用代码拍《桃花源记》，把镜头和光色留给导演](#case-peach-blossom-film)
- **Learning & teaching** · [Make the invisible steps of an algorithm visible](#case-word-cloud) / [Switch seats and teach the AI](#case-teach-the-ai) / [Rebuild a historical machine so you can watch its memory change](#case-relay-mouse) / [Rehearse a decision that has consequences](#case-simulator) / [Turn a real piano into the controller for a practice game](#case-piano-practice) / [让 Claude 分派任务、Codex 动手，把读者反馈变成词汇练习](#case-ogden-feedback) / [Ask for a live classroom experiment and keep the inconclusive first round](#case-classroom-eeg)
- **Product & knowledge work** · [Make the interviewer resolve decisions in dependency order](#case-design-tree) / [Give every new source an editing job in your wiki](#case-wiki-ingest) / [替顾客追问卖点到底有什么用](#case-so-what) / [Turn one market brief into a launch kit](#case-launch-kit) / [Let the empty résumé decide what the AI asks next](#case-resume-interview) / [Read the US economy through a Civilization-style game map](#case-census-game-map)
- **Software & model evaluation** · [让客户端提速 100 倍，内存和安装包同时缩到百分之一](#case-hundredfold) / [Give sixteen models the same absurd drawing test](#case-pelican)
- **Everyday life** · [Set a mystery-box cooking challenge with a photo](#case-mystery-pantry)

[Set an unusual constraint](#group-challenge) · [Ask for a working artifact](#group-make) · [Let the AI take the other seat](#group-ask) · [Make the process visible](#group-explain)

<a id="group-challenge"></a>

## Set an unusual constraint

<a id="case-hundredfold"></a>

### 让客户端提速 100 倍，内存和安装包同时缩到百分之一

提问者同时给速度、内存和安装包设了目标。截图里，模型提到了运行时开销和删减功能的代价。原帖只展示了这段分析。

[数字生命卡兹克 (@Khazix0918)](https://x.com/Khazix0918/status/2127599413153730643) · Published conversation · zh · 2026-12-01

> fundamental hardware limitations and runtime overhead prevent gains of that magnitude without completely changing the product definition.

[看原帖里的英文分析](https://x.com/Khazix0918/status/2127599413153730643/photo/1)

**问法线索** · 拿同一份代码做对照，把「尽量优化」换成三个明确的百倍目标，看模型提出的方案和取舍有没有实质变化。

**Original prompt**

```text
帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法
```

<a id="case-pelican"></a>

### Give sixteen models the same absurd drawing test

Willison ran his original short request across 16 models and published their drawings. The pictures expose different failures of spatial reasoning.

[Simon Willison](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/) · Published example · en · 2024-10-25

[Compare the drawings](https://github.com/simonw/pelican-bicycle/blob/main/README.md)

**Original prompt**

```text
Generate an SVG of a pelican riding a bicycle
```

<a id="case-mystery-pantry"></a>

### Set a mystery-box cooking challenge with a photo

Morrison tried three models with the same photo, including anchovies and canned peaches. One model invented an extra ingredient during identification; the article compares recipe proposals.

[Ryan Morrison](https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results) · Author's account · en · 2024-03-18

**Prompt idea** · Have the model list the ingredients it can see for you to confirm before it proposes a recipe. Check whether that extra turn catches ingredients it invented.

<a id="case-forty-seven-words"></a>

### Test a writer with a lifetime word budget

Mollick's version gives a parent 47 remaining words and a newborn. He publishes a four-model comparison and points out a counting error in one response.

[Ethan Mollick](https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview) · Published example · en · 2025-11-12

<a id="case-cold-read"></a>

### Ask a critic to infer your intent before you reveal it

Stranger opened with a link to his book, shared pages during the exchange and later discussed his intentions. He published the conversation, including a second reading that asks the model to set his later explanations aside.

[Yves-Marie Stranger](https://uthiopia.com/chatgpt-literary-critic/) · Published conversation · en · 2026-09-12

> What happens if you make the author disappear by multiplying him?

[Read the author’s conversation](https://uthiopia.com/chatgpt-literary-critic/)

<a id="case-peach-blossom-film"></a>

### 只用代码拍《桃花源记》，把镜头和光色留给导演

这份图形学作业给短片定了一个约束：所有画面都从代码渲染。作者让 Claude 写 Python，在 Blender 里搭场景，自己定镜头、灯光和色彩，再要求它返工。原帖放出了成片片段。

[cookiesheep](https://x.com/abdussamad22940/status/2124081138432131161) · Published example · zh · 2026-11-21

[看《桃花源记》短片片段](https://x.com/abdussamad22940/status/2124081138432131161)

[看作者解释自己和 Claude 怎么分工](https://x.com/abdussamad22940/status/2124081895663399413)

**问法线索** · 做一个镜头时，先说清哪部分让模型实现、哪部分由你决定。比如让模型按你的镜头和灯光要求写场景代码，再看返工时能不能只改指定细节。

<a id="group-make"></a>

## Ask for a working artifact

<a id="case-fog-game"></a>

### Give a painting a playable rule

Mollick shared a game in which the player controls the fog covering a city. A reader linked a remix that adds rain.

[Ethan Mollick](https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe) · Published example · en

**Original prompt**

```text
use this picture as inspiration to create a working game for me.
```

<a id="case-word-cards"></a>

### 给熟词写一条不正经的词典释义

李继刚发布的成品把「OpenAI」排成一张词卡，配上中文释义和拼音，用一句讽刺来点出词义与现实的距离。原提示词给出了这套写法。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org) · Published example · zh

[看「OpenAI」词卡](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png)

Original excerpt · “你会用一个特殊视角来解释一个词汇”

<a id="case-wiki-ingest"></a>

### Give every new source an editing job in your wiki

Karpathy published a reusable workflow for ingesting sources, querying the resulting wiki and checking it for stale or contradictory claims.

[Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) · Published method · en · 2026-04-04

<a id="case-launch-kit"></a>

### Turn one market brief into a launch kit

Mollick documented a 30-minute experiment spanning market research, copy, graphics and video using several tools and prompts. The time covers his experiment.

[Ethan Mollick](https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes) · Author's account · en · 2023-03-25

<a id="case-piano-practice"></a>

### Turn a real piano into the controller for a practice game

Leachman asked Claude to build a tutor that listens to his daughter's keystrokes as she plays. The app shows the score and keyboard, then unlocks a rhythm game once the player passes the sheet-music exercise. The published tutor accepts a USB MIDI keyboard.

[Ryan Leachman](https://x.com/RG_Leachman/status/2035537289812816128) · Published example · en · 2026-03-22

[See Little Maestro Piano Tutor](https://ryanleachmaniac.gumroad.com/l/fojktx)

[Read the author's explanation of how the game unlocks](https://x.com/RG_Leachman/status/2035699313498783943)

<a id="case-census-game-map"></a>

### Read the US economy through a Civilization-style game map

Karpathy asked Claude to populate a strategy-game map with real US data. On the published map, gold represents GDP. Readers can locate a city, switch map layers and consult an almanac that explains the figures. The map covers the contiguous United States.

[Andrej Karpathy](https://x.com/karpathy/status/2125779541952246039) · Published example · en · 2026-11-26

[Explore the map and its almanac](https://karpathy.ai/usaciv/)

**Prompt idea** · Ask the model to map real measures to familiar game rules, such as GDP to gold. Give each mapping a source readers can open and see whether they can trace the numbers back.

Reuse report · [Shankar M (JupiteX)](https://x.com/shankar_aca/status/2126262215124910522) · Shankar credits Karpathy’s map as the inspiration for BHARAT. His team used 21 public datasets to make a 3D map of India and added a time slider to compare districts across years. [Open the result](https://jupitex.ai/bharat/)

<a id="case-ogden-feedback"></a>

### 让 Claude 分派任务、Codex 动手，把读者反馈变成词汇练习

虎小象把基础英语手册发到 X 收意见，再让 Claude 审核、分派修改，由 Codex 实现。更新后的手册可以翻卡练习，也可以点一个词比较近义词。原帖列出了这一轮反馈带来的改动。

[虎小象](https://x.com/hx831126/status/2058745771986661643) · Published example · zh · 2026-05-25

[翻看 850 词手册](https://ogden.munch.love/)

<a id="group-ask"></a>

## Let the AI take the other seat

<a id="case-design-tree"></a>

### Make the interviewer resolve decisions in dependency order

Pocock's published skill recomputes which questions are ready after each round and has the agent investigate discoverable facts itself.

[Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) · Published method · en

Original excerpt · “Interview the user relentlessly until you reach a shared understanding.”

<a id="case-teach-the-ai"></a>

### Switch seats and teach the AI

The educators describe an AI learner that produces explanations for students to critique. They also document a failure mode where it starts playing both roles.

[Ethan Mollick & Lilach Mollick](https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html) · Published method · en

**Prompt idea** · After assigning the AI the learner role, ask it to stop after its first explanation and wait for your critique. Check whether it still writes the teacher’s part.

<a id="case-so-what"></a>

### 替顾客追问卖点到底有什么用

作者给出的成品把「核心卖点」和「用户买点」分开写在一张卡上。原提示词里可以看到从功能到使用场景、再到排版的过程。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org) · Published example · zh

[看卖点卡片](https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png)

Original excerpt · “将产品卖点转换为用户买点”

<a id="case-simulator"></a>

### Rehearse a decision that has consequences

The Mollicks' published simulator prompt specifies a consequential choice after four exchanges, followed by feedback on the learner's performance.

[Ethan Mollick & Lilach Mollick](https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD) · Published method · en

<a id="case-resume-interview"></a>

### Let the empty résumé decide what the AI asks next

Ramonov gives ChatGPT a résumé template and asks it to interview the applicant until it can fill the gaps. She suggests supplying the job description to guide the wording. Her post includes the template and a 35-second video.

[Sabrina Ramonov](https://x.com/Sabrina_Ramonov/status/2031229338394243525) · Published method · en · 2026-03-10

**Prompt idea** · Give the model a blank template and ask it to use the empty fields to choose its next question and decide when to stop. Try the same setup with an intake form or a project brief.

**Original prompt**

```text
interview me one question at a time until you've got enough info to fill this out.
```

<a id="group-explain"></a>

## Make the process visible

<a id="case-word-cloud"></a>

### Make the invisible steps of an algorithm visible

Willison links the interactive animation and a recording. The boxes show the algorithm trying positions along a spiral until a word fits.

[Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/) · Published example · en

[Play the animation](https://tools.simonwillison.net/animated-word-cloud)

**Prompt idea** · Ask for a step-through view that shows each rejected placement as well as the final position. Try it on a process where the intermediate decisions are hard to see.

Original excerpt · “Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.”

<a id="case-relay-mouse"></a>

### Rebuild a historical machine so you can watch its memory change

The author publishes a working simulation with relay and ladder-logic views. The original wiring was unavailable to the author, so historical fidelity remains uncertain.

[rupello](https://github.com/rupello/theseus/) · Published example · en

[Run the maze simulation](https://rupello.github.io/theseus/)

<a id="case-translation-triptych"></a>

### 让直译、意译、文学译法同台

原作者的提示词把「信、达、雅」三层处理放到同一张卡片上，并附有示例句。

[李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org) · Published method · zh

Original excerpt · “将用户输入按信达雅三层标准翻译为中文”

<a id="case-classroom-eeg"></a>

### Ask for a live classroom experiment and keep the inconclusive first round

A professor asked Claude Code to build and analyze an EEG exercise for a neuroscience class. In the first game, one participant played 20 rounds. The author reported too few losses and crashes to run the planned comparison. The thread then follows a second task in which the participant judged photographs and received feedback.

[REMAZINE (@gdrpaul)](https://x.com/gdrpaul/status/2127824193475797355) · Author's account · en · 2026-12-02

[See the second task's results chart](https://x.com/gdrpaul/status/2127824204477411500)

[Read why the author skipped the first comparison](https://x.com/gdrpaul/status/2127824196399186403)

**Prompt idea** · When asking for an analysis, also ask what data would make the comparison possible and when to report that there is too little. Test it on a small pilot dataset with very few events.

## Contribute

To test a prompt idea, try it on a task you already have. For a comparison, use the same input and model and change one part of the request. Note what changed in the result and where the idea fell short.

Tried a case? [Open a GitHub issue](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml) with the case link, what you asked and what happened. A short excerpt, screenshot or link to your public write-up works. Failed attempts are welcome.

The daily review checks submissions against their sources. Selected reports are credited and linked under the original case. Use the same form to suggest a new case.

[Correct a credit or request removal](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Catalogue data](data/cases.json)
