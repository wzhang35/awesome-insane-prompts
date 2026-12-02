# Awesome Insane Prompts

[English](README.md) · [简体中文](README.zh-CN.md)

Can a painting supply the rules for a video game? What would you see if you could pause a word-cloud algorithm halfway through? These are real attempts to ask more of AI.

Each entry includes a source, what it actually shows, and a prompt to adapt. Blockquotes are our rewrites. Short excerpts labeled as originals retain the source language.

## Explore 16 cases

- [Set an unusual constraint](#group-challenge) · [Ask for three impossible improvements at once](#case-hundredfold) / [Give sixteen models the same absurd drawing test](#case-pelican) / [Set a mystery-box cooking challenge with a photo](#case-mystery-pantry) / [Test a writer with a lifetime word budget](#case-forty-seven-words) / [Ask a critic to infer your intent before you reveal it](#case-cold-read)
- [Ask for a working artifact](#group-make) · [Give a painting a playable rule](#case-fog-game) / [Give a familiar word an unofficial dictionary entry](#case-word-cards) / [Give every new source an editing job in your wiki](#case-wiki-ingest) / [Turn one market brief into a launch kit](#case-launch-kit)
- [Let the AI take the other seat](#group-ask) · [Make the interviewer resolve decisions in dependency order](#case-design-tree) / [Switch seats and teach the AI](#case-teach-the-ai) / [Make a product feature survive the customer's “so what?”](#case-so-what) / [Rehearse a decision that has consequences](#case-simulator)
- [Make the process visible](#group-explain) · [Make the invisible steps of an algorithm visible](#case-word-cloud) / [Rebuild a historical machine so you can watch its memory change](#case-relay-mouse) / [Keep three translations so the reader can see what changed](#case-translation-triptych)

<a id="group-challenge"></a>

## Set an unusual constraint

<a id="case-hundredfold"></a>

### Ask for three impossible improvements at once

Original excerpt · “还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法”

> Our desktop app should launch 100× faster, use 1/100 of the memory and ship in 1/100 of the space. Keep the same features. Which target breaks first? Name one measurement that could change your answer.

The screenshot shows a request about speed, memory and package size. The model discusses runtime limits and the possibility of dropping features. The post contains no benchmark.

Conversation shown · [数字生命卡兹克 (@Khazix0918)](https://x.com/Khazix0918/status/2127599413153730643)

<a id="case-pelican"></a>

### Give sixteen models the same absurd drawing test

Original excerpt · “Generate an SVG of a pelican riding a bicycle”

> Draw an SVG of a pelican pedalling a bicycle. I will give each model the same request and compare where the feet, pedals, beak and wheels end up.

Willison ran his original short request across 16 models and published their drawings. The pictures expose different failures of spatial reasoning.

Published example · [Simon Willison](https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/)

<a id="case-mystery-pantry"></a>

### Set a mystery-box cooking challenge with a photo

> Here is today's mystery box. List the items you see and mark anything uncertain. Design one dish that uses every confirmed item, even the awkward pairing. Show where each one goes.

Morrison tried three models with the same photo, including anchovies and canned peaches. One model invented an extra ingredient during identification; the article compares recipe proposals.

Author's account · [Ryan Morrison](https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results)

<a id="case-forty-seven-words"></a>

### Test a writer with a lifetime word budget

> A character has twelve spoken words left for the rest of her life. Her sister calls after ten years of silence. Write the scene in one paragraph. I will count the dialogue and read it for emotional credibility.

Mollick's version gives a parent 47 remaining words and a newborn. He publishes a four-model comparison and points out a counting error in one response.

Published example · [Ethan Mollick](https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview)

<a id="case-cold-read"></a>

### Ask a critic to infer your intent before you reveal it

> Read these pages without my author's note. What do you think the writer believes about memory? Point to three details and offer a competing reading. I'll show you my notes once your reading is on record.

Stranger opened with a link to his book, shared pages during the exchange and later discussed his intentions. He published the conversation, including a second reading that asks the model to set his later explanations aside.

Conversation shown · [Yves-Marie Stranger](https://uthiopia.com/chatgpt-literary-critic/)

<a id="group-make"></a>

## Ask for a working artifact

<a id="case-fog-game"></a>

### Give a painting a playable rule

Original excerpt · “use this picture as inspiration to create a working game for me.”

> Look at this picture. Choose one thing I can change inside the scene and turn that into the main rule of a tiny playable game. Keep the palette. Give me a working first level.

Mollick shared a game in which the player controls the fog covering a city. A reader linked a remix that adds rain.

Published example · [Ethan Mollick](https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe)

<a id="case-word-cards"></a>

### Give a familiar word an unofficial dictionary entry

Original excerpt · “你会用一个特殊视角来解释一个词汇”

> Take the phrase “strategic alignment.” In one dry metaphor, describe a scene where someone would actually say it. Put the phrase, the line and a tiny drawing on a shareable vocabulary card.

Li's Chinese prompt combines satire, a metaphor and SVG layout. The source contains a worked line for 委婉, the word for tactful or indirect speech.

Published method · [李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org)

<a id="case-wiki-ingest"></a>

### Give every new source an editing job in your wiki

> Read this new interview alongside my project wiki. Update the pages its evidence changes. Link each revision to the interview, flag disagreements with older material and leave a short change log.

Karpathy published a reusable workflow for ingesting sources, querying the resulting wiki and checking it for stale or contradictory claims.

Published method · [Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

<a id="case-launch-kit"></a>

### Turn one market brief into a launch kit

> Use the market notes for this teaching game to pick an audience and a promise. Carry those two decisions through a landing page, a launch email and a video storyboard. Keep the claims traceable to the brief.

Mollick documented a 30-minute experiment spanning market research, copy, graphics and video using several tools and prompts. The time covers his experiment.

Author's account · [Ethan Mollick](https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes)

<a id="group-ask"></a>

## Let the AI take the other seat

<a id="case-design-tree"></a>

### Make the interviewer resolve decisions in dependency order

Original excerpt · “Interview the user relentlessly until you reach a shared understanding.”

> Read my plan. Which decisions can we settle with what we know today? Ask those together and recommend an answer to each. Keep the decisions that depend on my answers for the next round.

Pocock's published skill recomputes which questions are ready after each round and has the agent investigate discoverable facts itself.

Published method · [Matt Pocock](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)

<a id="case-teach-the-ai"></a>

### Switch seats and teach the AI

> Act as a new analyst learning correlation. Explain it to me with a fresh example, then wait while I mark up your answer. Ask me to justify one correction before you try again.

The educators describe an AI learner that produces explanations for students to critique. They also document a failure mode where it starts playing both roles.

Published method · [Ethan Mollick & Lilach Mollick](https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html)

<a id="case-so-what"></a>

### Make a product feature survive the customer's “so what?”

Original excerpt · “将产品卖点转换为用户买点”

> Our headline says “offline sync.” Be the commuter reading it on a train. Keep asking what changes for you until the answer describes a moment you would care about. Write the card in your own words.

Li's prompt moves from feature to use situation to buyer benefit, then lays the result out as an SVG card.

Published method · [李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org)

<a id="case-simulator"></a>

### Rehearse a decision that has consequences

> Play the venue manager for a sold-out event. I am the organizer. Give me a scheduling conflict and respond only as the manager. Let my decision change what happens next. Debrief me after the negotiation.

The Mollicks' published simulator prompt specifies a consequential choice after four exchanges, followed by feedback on the learner's performance.

Published method · [Ethan Mollick & Lilach Mollick](https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD)

<a id="group-explain"></a>

## Make the process visible

<a id="case-word-cloud"></a>

### Make the invisible steps of an algorithm visible

Original excerpt · “Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.”

> Animate the placement of one word in this word cloud. Draw every rejected position as well as the final one. Give me a pause button and a single-step control so I can see why a word landed there.

Willison links the interactive animation and a recording. The boxes show the algorithm trying positions along a spiral until a word fits.

Published example · [Simon Willison](https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/)

<a id="case-relay-mouse"></a>

### Rebuild a historical machine so you can watch its memory change

> Build a small maze mouse simulation. When it reaches a junction, light up the relay that records its choice. Give me a second run through the same maze so I can see what it remembered. Mark any wiring you had to assume.

The author publishes a working simulation with relay and ladder-logic views. The original wiring was unavailable to the author, so historical fidelity remains uncertain.

Published example · [rupello](https://github.com/rupello/theseus/)

<a id="case-translation-triptych"></a>

### Keep three translations so the reader can see what changed

Original excerpt · “将用户输入按信达雅三层标准翻译为中文”

> Translate this line into Chinese three times. First preserve the literal meaning. Then make the same thought sound natural in this conversation. Finally compress it into a literary line. Put all three beside the original.

Li's published prompt makes the successive choices in 信、达、雅 visible on one card and includes example lines.

Published method · [李继刚](https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org)

## Suggest a case

[Send the original source](https://github.com/wzhang35/awesome-insane-prompts/issues/new), the request, and whatever result the author shares. If you tried a case yourself, include what you changed and what happened.

[JSON](data/cases.json)
