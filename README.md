# Awesome Insane Prompts

**Unexpected AI requests and what happened when people tried them.**

[28 cases](#cases) · [Browse by task](#browse-by-task) · [Browse by tag](#browse-by-tag) · [Submit a case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)

## Cases

<a id="group-challenge"></a>

### Set an unusual constraint

<table>
<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>
<tbody>
<tr>
<td valign="top">
<a id="case-pelican"></a>
<strong>Ask 16 models to draw a pelican riding a bicycle</strong>
<p><em>Original prompt</em><br>“Generate an SVG of a pelican riding a bicycle”</p>
<p><a href="https://simonwillison.net/2024/Oct/25/pelicans-on-a-bicycle/">Simon Willison</a></p>
</td>
<td valign="top">
<a href="https://github.com/simonw/pelican-bicycle/blob/main/README.md"><img src="https://static.simonwillison.net/static/2024/pelican-bicycles/claude-3-5-sonnet-20240620.svg" alt="Claude 3.5 Sonnet’s pelican with its legs dangling over a bicycle" height="136"></a>
<p>All 16 got the same prompt. Claude drew the bird and both wheels, then left out the pedals.</p>
<p><a href="https://github.com/simonw/pelican-bicycle/blob/main/README.md">Compare the drawings</a></p>
<details><summary>Full prompt · Tags</summary>
<p><strong>Copy the original prompt</strong></p>
<pre><code>Generate an SVG of a pelican riding a bicycle</code></pre>
<p><a href="#tag-task-build">Software &amp; evaluation</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-original">Full prompt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-hundredfold"></a>
<strong>速度、内存、安装包，能同时优化 100 倍吗？</strong>
<p><em>Original prompt</em><br>“帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法”</p>
<p><a href="https://x.com/Khazix0918/status/2127599413153730643">数字生命卡兹克 (@Khazix0918)</a></p>
</td>
<td valign="top">
<p>模型列出了运行时开销和删功能的代价。截图停在方案分析，没有性能实测。</p>
<p><a href="https://x.com/Khazix0918/status/2127599413153730643/photo/1">看原帖里的英文分析</a></p>
<details><summary>Full prompt · What to try · Tags</summary>
<p><strong>Copy the original prompt</strong></p>
<pre><code>帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法</code></pre>
<blockquote>fundamental hardware limitations and runtime overhead prevent gains of that magnitude without completely changing the product definition.</blockquote>
<p><strong>What to try</strong><br>拿同一份代码做对照，把「尽量优化」换成三个明确的百倍目标，看模型提出的方案和取舍有没有实质变化。</p>
<p><a href="#tag-task-build">Software &amp; evaluation</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-exchange">Published conversation</a> · <a href="#tag-prompt-original">Full prompt</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-mystery-pantry"></a>
<strong>Make dinner from one photo, using everything in it</strong>
<p><a href="https://www.tomsguide.com/ai/i-gave-claude-chatgpt-and-gemini-a-photo-of-some-ingredients-to-see-which-came-up-with-the-best-recipe-heres-the-results">Ryan Morrison</a></p>
</td>
<td valign="top">
<p>The photo included anchovies and canned peaches. ChatGPT put both on a pizza. Gemini left off the anchovies, and Claude initially counted a sixth ingredient.</p>
<details><summary>What to try · Tags</summary>
<p><strong>What to try</strong><br>Have the model list the ingredients it can see for you to confirm before it proposes a recipe. Check whether that extra turn catches ingredients it invented.</p>
<p><a href="#tag-task-life">Everyday life</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-account">Author&#x27;s account</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-forty-seven-words"></a>
<strong>Write about a parent holding their newborn with 47 words left in their lifetime</strong>
<p><a href="https://www.oneusefulthing.org/p/giving-your-ai-a-job-interview">Ethan Mollick</a></p>
</td>
<td valign="top">
<p>Mollick compared four stories. GPT-5 Thinking counted the words correctly. Gemini 2.5 Pro lost count.</p>
<details><summary>Tags</summary>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-cold-read"></a>
<strong>Let ChatGPT read your book before you tell it you wrote it</strong>
<p><a href="https://uthiopia.com/chatgpt-literary-critic/">Yves-Marie Stranger</a></p>
</td>
<td valign="top">
<p>ChatGPT spotted how the book splits the author’s voice among fictional editors and narrators. Stranger then revealed he was the author and said the reading matched his intent.</p>
<p><a href="https://uthiopia.com/chatgpt-literary-critic/">Read the author’s conversation</a></p>
<details><summary>Tags</summary>
<blockquote>What happens if you make the author disappear by multiplying him?</blockquote>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-exchange">Published conversation</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-peach-blossom-film"></a>
<strong>让 Claude 写《桃花源记》的场景代码，人来掌镜</strong>
<p><a href="https://x.com/abdussamad22940/status/2124081138432131161">cookiesheep</a></p>
</td>
<td valign="top">
<a href="https://x.com/abdussamad22940/status/2124081138432131161"><img src="https://pbs.twimg.com/amplify_video_thumb/2124080520585998337/img/XMZfs4bKCDDrQvcv?format=jpg&amp;name=small" alt="《桃源一梦》短片里的渔船、桃树与倒影" height="136"></a>
<p>短片里，渔船停在倒映着桃花的水面上。Claude 写 Python 搭出 Blender 场景，作者定镜头、灯光和色彩。</p>
<p><a href="https://x.com/abdussamad22940/status/2124081138432131161">看《桃花源记》短片片段</a></p>
<details><summary>What to try · Tags</summary>
<p><strong>What to try</strong><br>做一个镜头时，先说清哪部分让模型实现、哪部分由你决定。比如让模型按你的镜头和灯光要求写场景代码，再看返工时能不能只改指定细节。</p>
<p><a href="https://x.com/abdussamad22940/status/2124081895663399413">看作者解释自己和 Claude 怎么分工</a></p>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-four-engine-cutaways"></a>
<strong>Ask four models to animate the same engine firing in cross-section</strong>
<p><a href="https://x.com/kinderlayer/status/2124465319087308918">Kinder (@kinderlayer)</a></p>
</td>
<td valign="top">
<a href="https://x.com/kinderlayer/status/2124465319087308918/video/1"><img src="https://pbs.twimg.com/amplify_video_thumb/2124465251814977536/img/tO4cssVkNf8KfMs4?format=jpg&amp;name=small" alt="Four labeled engine cutaways with a single piston on a rod in the lower-right panel" height="136"></a>
<p>Watch the four panels together. Three engines show fuel, gears or moving valves. In the lower right, Grok draws a lone piston bobbing on a rod.</p>
<p><a href="https://x.com/kinderlayer/status/2124465319087308918/video/1">Watch the four engines side by side</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-build">Software &amp; evaluation</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-three-cities"></a>
<strong>Give three AIs the same city-building map and 11 hours to play</strong>
<p><a href="https://x.com/radshaan/status/2126737836208693490">Ishan (@radshaan)</a></p>
</td>
<td valign="top">
<a href="https://x.com/radshaan/status/2126737836208693490/video/1"><img src="data/previews/three-cities.jpg" alt="11-hour city scoreboard comparing population, happiness, traffic and transit across three models" height="136"></a>
<p>In Cities: Skylines, Gemini Neon built the biggest city with 156,500 residents. Claude’s city had 80,800 people and the highest in-game happiness at 85%.</p>
<p><a href="https://x.com/radshaan/status/2126737836208693490/video/1">Watch the city tours and compare the scoreboard</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-build">Software &amp; evaluation</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
</tbody>
</table>

<a id="group-make"></a>

### Ask for a working artifact

<table>
<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>
<tbody>
<tr>
<td valign="top">
<a id="case-fog-game"></a>
<strong>Turn a painting of a foggy city into a game</strong>
<p><em>Original prompt</em><br>“use this picture as inspiration to create a working game for me.”</p>
<p><a href="https://www.linkedin.com/posts/emollick_interesting-claude-actually-came-up-with-activity-7219052477436866561-cbZe">Ethan Mollick</a></p>
</td>
<td valign="top">
<p>The player controls the fog over the city. A reader remixed the game to add rain.</p>
<details><summary>Full prompt · Tags</summary>
<p><strong>Copy the original prompt</strong></p>
<pre><code>use this picture as inspiration to create a working game for me.</code></pre>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-original">Full prompt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-word-cards"></a>
<strong>给 OpenAI 写一条讽刺词典释义</strong>
<p><em>Excerpt</em><br>“你会用一个特殊视角来解释一个词汇”</p>
<p><a href="https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E6%B1%89%E8%AF%AD%E6%96%B0%E8%A7%A3.org">李继刚</a></p>
</td>
<td valign="top">
<a href="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png"><img src="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png" alt="「汉语新解」给 OpenAI 写的词卡" height="136"></a>
<p>词卡把 OpenAI 写成「一个用闭源代码实现开放理念的科技巫师集会所。」</p>
<p><a href="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/10.png">看「OpenAI」词卡</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-wiki-ingest"></a>
<strong>Have each new article update the pages already in your wiki</strong>
<p><a href="https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f">Andrej Karpathy</a></p>
</td>
<td valign="top">
<p>Karpathy’s published workflow tells the model to revise the pages a source affects, link them together and flag contradictions.</p>
<details><summary>Tags</summary>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-template">Published method</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-launch-kit"></a>
<strong>Launch an educational game with 30 minutes and several AI tools</strong>
<p><a href="https://www.oneusefulthing.org/p/superhuman-what-can-ai-do-in-30-minutes">Ethan Mollick</a></p>
</td>
<td valign="top">
<p>In half an hour Mollick produced four marketing emails, a website, a logo and a promotional video for his game.</p>
<details><summary>Tags</summary>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-account">Author&#x27;s account</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-piano-practice"></a>
<strong>Build a piano game that listens to a real keyboard</strong>
<p><a href="https://x.com/RG_Leachman/status/2035537289812816128">Ryan Leachman</a></p>
</td>
<td valign="top">
<a href="https://x.com/RG_Leachman/status/2035537289812816128"><img src="https://pbs.twimg.com/amplify_video_thumb/2035522646495150080/img/YGZ4Zmfxat6V3Mop?format=jpg&amp;name=small" alt="A child at the piano following notes on the laptop above the keys" height="136"></a>
<p>A child plays the notes on a USB MIDI keyboard. Passing the sheet-music exercise unlocks a rhythm game.</p>
<p><a href="https://ryanleachmaniac.gumroad.com/l/fojktx">See Little Maestro Piano Tutor</a></p>
<details><summary>Tags</summary>
<p><a href="https://x.com/RG_Leachman/status/2035699313498783943">Read the author&#x27;s explanation of how the game unlocks</a></p>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-census-game-map"></a>
<strong>Put US economic data on a Civilization-style map</strong>
<p><a href="https://x.com/karpathy/status/2125779541952246039">Andrej Karpathy</a></p>
</td>
<td valign="top">
<a href="https://karpathy.ai/usaciv/"><img src="https://karpathy.ai/usaciv/og-image.png" alt="US cities on hexagonal terrain with game icons for economic resources" height="136"></a>
<p>Gold stands for GDP. Pick a city, switch map layers and open the almanac to see what each game statistic measures.</p>
<p><a href="https://karpathy.ai/usaciv/">Explore the map and its almanac</a></p>
<details><summary>Reader results · What to try · Tags</summary>
<p><strong>What to try</strong><br>Ask the model to map real measures to familiar game rules, such as GDP to gold. Give each mapping a source readers can open and see whether they can trace the numbers back.</p>
<p><strong>Reader result</strong> · <a href="https://x.com/shankar_aca/status/2126262215124910522">Shankar M (JupiteX)</a><br>Shankar credits Karpathy’s map as the inspiration for BHARAT. His team used 21 public datasets to make a 3D map of India and added a time slider to compare districts across years. <a href="https://jupitex.ai/bharat/">Open the result</a></p>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-ogden-feedback"></a>
<strong>把读者对 850 词手册的反馈交给 Claude 分派、Codex 修改</strong>
<p><a href="https://x.com/hx831126/status/2058745771986661643">虎小象</a></p>
</td>
<td valign="top">
<p>更新后的手册能翻卡练习。点一个词，还能比较近义词。</p>
<p><a href="https://ogden.munch.love/">翻看 850 词手册</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-portrait-edit-notes"></a>
<strong>Ask the image model to draw its edit notes on a portrait, then follow them</strong>
<p><em>Excerpt</em><br>“Implement these edits. Remove the instructions.”</p>
<p><a href="https://x.com/fofrAI/status/1993674083167269097">fofr (@fofrAI)</a></p>
</td>
<td valign="top">
<a href="https://x.com/fofrAI/status/1993674083167269097/photo/1"><img src="https://pbs.twimg.com/media/G6rz9UMWwAAt8zF?format=jpg&amp;name=small" alt="Two rows of three portraits, each showing the original, handwritten edits and the finished image" height="136"></a>
<p>One set of doodles gives the sitter a side braid and a denim jacket. Another changes the lighting and adds texture to her sweater. Each finished portrait sits beside its marked-up draft.</p>
<p><a href="https://x.com/fofrAI/status/1993674083167269097/photo/1">See the two before-and-after strips</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-rainy-ramen"></a>
<strong>Turn one still image of a ramen stall into a scene you can touch</strong>
<p><a href="https://x.com/ai_for_success/status/2123467103110078747">AshutoshShrivastava (@ai_for_success)</a></p>
</td>
<td valign="top">
<a href="https://x.com/ai_for_success/status/2123467103110078747/video/1"><img src="https://pbs.twimg.com/amplify_video_thumb/2123466356586868736/img/rmwG9F82AnaAJOmM?format=jpg&amp;name=small" alt="A woman at a warmly lit ramen counter beside a rainy neon alley" height="136"></a>
<p>Rain falls outside while the counter stays dry. Brush the curtain or splash a puddle, then drag the comparison slider to see the original illustration.</p>
<p><a href="https://x.com/ai_for_success/status/2123467103110078747/video/1">Watch the ramen stall come to life</a></p>
<details><summary>Tags</summary>
<p><a href="https://ashutoshai.com/showcase/d/shinya-ramen">Open the interactive scene and its before-and-after view</a></p>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-make">Ask for a working artifact</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
</tbody>
</table>

<a id="group-ask"></a>

### Let the AI take the other seat

<table>
<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>
<tbody>
<tr>
<td valign="top">
<a id="case-design-tree"></a>
<strong>Have the AI interview you only about design decisions you can make now</strong>
<p><em>Excerpt</em><br>“Interview the user relentlessly until you reach a shared understanding.”</p>
<p><a href="https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md">Matt Pocock</a></p>
</td>
<td valign="top">
<p>Pocock’s interview guide has the AI check facts it can look up itself. It groups the decisions you can settle now and saves dependent questions for the next round.</p>
<details><summary>Tags</summary>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-ask">Let the AI take the other seat</a> · <a href="#tag-evidence-template">Published method</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-teach-the-ai"></a>
<strong>Give the lesson yourself and make the AI play the student</strong>
<p><a href="https://he.hbsp.harvard.edu/2024-01-30-the-faculty-lounge.html">Ethan Mollick &amp; Lilach Mollick</a></p>
</td>
<td valign="top">
<p>Students get an explanation to critique. The educators found that the AI sometimes takes the teacher’s turn and critiques its own answer.</p>
<details><summary>What to try · Tags</summary>
<p><strong>What to try</strong><br>After assigning the AI the learner role, ask it to stop after its first explanation and wait for your critique. Check whether it still writes the teacher’s part.</p>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-ask">Let the AI take the other seat</a> · <a href="#tag-evidence-template">Published method</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-so-what"></a>
<strong>让 AI 替买衬衫的人追问一句「所以呢？」</strong>
<p><em>Excerpt</em><br>“将产品卖点转换为用户买点”</p>
<p><a href="https://github.com/lijigang/write-prompt/blob/main/claude-prompt-so-what.org">李继刚</a></p>
</td>
<td valign="top">
<a href="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png"><img src="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png" alt="衬衫卖点和顾客穿上身的感受，上下排在一张卡上" height="136"></a>
<p>作者的卡片把「120支高支数柔软衬衫」改写成「穿上就像被云朵抱住，舒服得想睡觉」。</p>
<p><a href="https://raw.githubusercontent.com/lijigang/write-prompt/0f253b7f979bc8e6a987aa27da4199a150ba5ae0/images/3.png">看卖点卡片</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-ask">Let the AI take the other seat</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-simulator"></a>
<strong>Role-play a tough decision with AI and ask it to debrief you</strong>
<p><a href="https://github.com/microsoft/prompts-for-edu/blob/main/Students/Prompts/Simulator.MD">Ethan Mollick &amp; Lilach Mollick</a></p>
</td>
<td valign="top">
<p>The published role-play runs in three stages. Four exchanges → one consequential choice → feedback on how the learner handled it.</p>
<details><summary>Tags</summary>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-ask">Let the AI take the other seat</a> · <a href="#tag-evidence-template">Published method</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-resume-interview"></a>
<strong>Give ChatGPT a blank résumé and let it interview you</strong>
<p><em>Original prompt</em><br>“interview me one question at a time until you&#x27;ve got enough info to fill this out.”</p>
<p><a href="https://x.com/Sabrina_Ramonov/status/2031229338394243525">Sabrina Ramonov</a></p>
</td>
<td valign="top">
<p>Ramonov shares the template and a short demo. The blank sections tell the interviewer what to ask about and when it has enough to write the résumé.</p>
<details><summary>Full prompt · What to try · Tags</summary>
<p><strong>Copy the original prompt</strong></p>
<pre><code>interview me one question at a time until you&#x27;ve got enough info to fill this out.</code></pre>
<p><strong>What to try</strong><br>Give the model a blank template and ask it to use the empty fields to choose its next question and decide when to stop. Try the same setup with an intake form or a project brief.</p>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-ask">Let the AI take the other seat</a> · <a href="#tag-evidence-template">Published method</a> · <a href="#tag-prompt-original">Full prompt</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
</tbody>
</table>

<a id="group-explain"></a>

### Make the process visible

<table>
<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>
<tbody>
<tr>
<td valign="top">
<a id="case-word-cloud"></a>
<strong>Make a word cloud you can step through one frame at a time</strong>
<p><em>Excerpt</em><br>“Include a slider for the animation which can be paused and the speed adjusted or even stepped through frame by frame while paused.”</p>
<p><a href="https://simonwillison.net/guides/agentic-engineering-patterns/interactive-explanations/">Simon Willison</a></p>
</td>
<td valign="top">
<a href="https://tools.simonwillison.net/animated-word-cloud"><img src="https://static.simonwillison.net/static/2026/animated-word-cloud-demo.gif" alt="An animated word cloud showing each position tried along a spiral" height="136"></a>
<p>Each box is a spot the algorithm tried for a word. Pause the animation to see it spiral past occupied spots until the word fits.</p>
<p><a href="https://tools.simonwillison.net/animated-word-cloud">Play the animation</a></p>
<details><summary>What to try · Tags</summary>
<p><strong>What to try</strong><br>Ask for a step-through view that shows each rejected placement as well as the final position. Try it on a process where the intermediate decisions are hard to see.</p>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-relay-mouse"></a>
<strong>Rebuild Shannon’s maze-solving mouse and show its relay memory</strong>
<p><a href="https://github.com/rupello/theseus/">rupello</a></p>
</td>
<td valign="top">
<p>Run the mouse through the maze and watch the relays switch. The author reconstructed the wiring without the original diagram.</p>
<p><a href="https://rupello.github.io/theseus/">Run the maze simulation</a></p>
<details><summary>Tags</summary>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-artifact">Published example</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-translation-triptych"></a>
<strong>把同一句英文译三次，排成一张卡</strong>
<p><em>Excerpt</em><br>“将用户输入按信达雅三层标准翻译为中文”</p>
<p><a href="https://github.com/lijigang/write-prompt/blob/main/claude-prompt-%E4%BF%A1%E8%BE%BE%E9%9B%85%E7%BF%BB%E8%AF%91.org">李继刚</a></p>
</td>
<td valign="top">
<p>模板让 Claude 按「直译 → 依语境改写 → 用《诗经》风格润色」走三遍。原句和三版中文放在同一张卡上。</p>
<details><summary>Tags</summary>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-template">Published method</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-classroom-eeg"></a>
<strong>Have Claude Code build a game to compare brain activity after wins and losses</strong>
<p><a href="https://x.com/gdrpaul/status/2127824193475797355">REMAZINE (@gdrpaul)</a></p>
</td>
<td valign="top">
<p>One student played 20 rounds. There were too few losses and crashes for the planned comparison. The class moved on to a second task using photographs.</p>
<p><a href="https://x.com/gdrpaul/status/2127824204477411500">See the second task&#x27;s results chart</a></p>
<details><summary>What to try · Tags</summary>
<p><strong>What to try</strong><br>When asking for an analysis, also ask what data would make the comparison possible and when to report that there is too little. Test it on a small pilot dataset with very few events.</p>
<p><a href="https://x.com/gdrpaul/status/2127824196399186403">Read why the author skipped the first comparison</a></p>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-account">Author&#x27;s account</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-annotate-shortlist"></a>
<strong>Mark the models that fit my computer directly on the list I’m browsing</strong>
<p><em>Original prompt</em><br>“Please review these models, research which ones would fit on a DGX Spark, then annotate them for me on the page.”</p>
<p><a href="https://x.com/tonbistudio/status/2091409064458883319">tonbi (@tonbistudio)</a></p>
</td>
<td valign="top">
<a href="https://x.com/tonbistudio/status/2091409064458883319/video/1"><img src="data/previews/annotate-shortlist.jpg" alt="Pink boxes and format labels around selected Hugging Face models, with the MLX row left unmarked" height="136"></a>
<p>Hermes boxes entries on the Hugging Face page and labels them by format. The GGUF row gets “BEST · GGUF”, while the MLX row stays unmarked.</p>
<p><a href="https://x.com/tonbistudio/status/2091409064458883319/video/1">Watch the labels appear on the model list</a></p>
<details><summary>Full prompt · Tags</summary>
<p><strong>Copy the original prompt</strong></p>
<pre><code>Please review these models, research which ones would fit on a DGX Spark, then annotate them for me on the page.</code></pre>
<p><a href="#tag-task-work">Product &amp; knowledge work</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-original">Full prompt</a></p>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a id="case-eye-video-rebuild"></a>
<strong>给 Gemini 一段眼睛动画，让它拆解镜头，再用代码重拍</strong>
<p><em>Excerpt</em><br>“随后基于该组提示词，用纯代码（不依赖手动剪辑或外部素材）复刻生成对应视频内容”</p>
<p><a href="https://x.com/Pluvio9yte/status/2110722261158383982">雪踏乌云 (@Pluvio9yte)</a></p>
</td>
<td valign="top">
<a href="https://x.com/Pluvio9yte/status/2110722261158383982/video/1"><img src="https://pbs.twimg.com/amplify_video_thumb/2110721896593620992/img/DpVpCYCcMLP4idY6?format=jpg&amp;name=small" alt="眼睛特写，虹膜里套着金色光圈和更小的瞳孔" height="136"></a>
<p>作者贴出 15 秒复刻片段。镜头经过一圈小人和旋转的光圈，最后拉远，露出整只眼睛。引用帖里有可对照的眼睛动画。</p>
<p><a href="https://x.com/Pluvio9yte/status/2110722261158383982/video/1">看 15 秒代码复刻片段</a></p>
<details><summary>Tags</summary>
<p><a href="https://x.com/chetaslua/status/2110226024395067496">对照作者引用的眼睛动画</a></p>
<p><a href="#tag-task-create">Writing &amp; creative work</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-excerpt">Prompt excerpt</a></p>
</details>
</td>
</tr>
</tbody>
</table>

<a id="see-the-results"></a>

## Featured cases

[Make a word cloud you can step through one frame at a time](#case-word-cloud) · [给 OpenAI 写一条讽刺词典释义](#case-word-cards) · [Let ChatGPT read your book before you tell it you wrote it](#case-cold-read) · [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film) · [Ask the image model to draw its edit notes on a portrait, then follow them](#case-portrait-edit-notes)

## Browse by task

<a id="tag-task-create"></a>

<details><summary><strong>Writing &amp; creative work</strong> · 9</summary>

- [Turn a painting of a foggy city into a game](#case-fog-game)
- [给 OpenAI 写一条讽刺词典释义](#case-word-cards)
- [把同一句英文译三次，排成一张卡](#case-translation-triptych)
- [Write about a parent holding their newborn with 47 words left in their lifetime](#case-forty-seven-words)
- [Let ChatGPT read your book before you tell it you wrote it](#case-cold-read)
- [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)
- [Ask the image model to draw its edit notes on a portrait, then follow them](#case-portrait-edit-notes)
- [Turn one still image of a ramen stall into a scene you can touch](#case-rainy-ramen)
- [给 Gemini 一段眼睛动画，让它拆解镜头，再用代码重拍](#case-eye-video-rebuild)

</details>

<a id="tag-task-learn"></a>

<details><summary><strong>Learning &amp; teaching</strong> · 7</summary>

- [Make a word cloud you can step through one frame at a time](#case-word-cloud)
- [Give the lesson yourself and make the AI play the student](#case-teach-the-ai)
- [Rebuild Shannon’s maze-solving mouse and show its relay memory](#case-relay-mouse)
- [Role-play a tough decision with AI and ask it to debrief you](#case-simulator)
- [Build a piano game that listens to a real keyboard](#case-piano-practice)
- [把读者对 850 词手册的反馈交给 Claude 分派、Codex 修改](#case-ogden-feedback)
- [Have Claude Code build a game to compare brain activity after wins and losses](#case-classroom-eeg)

</details>

<a id="tag-task-work"></a>

<details><summary><strong>Product &amp; knowledge work</strong> · 7</summary>

- [Have the AI interview you only about design decisions you can make now](#case-design-tree)
- [Have each new article update the pages already in your wiki](#case-wiki-ingest)
- [让 AI 替买衬衫的人追问一句「所以呢？」](#case-so-what)
- [Launch an educational game with 30 minutes and several AI tools](#case-launch-kit)
- [Give ChatGPT a blank résumé and let it interview you](#case-resume-interview)
- [Put US economic data on a Civilization-style map](#case-census-game-map)
- [Mark the models that fit my computer directly on the list I’m browsing](#case-annotate-shortlist)

</details>

<a id="tag-task-build"></a>

<details><summary><strong>Software &amp; evaluation</strong> · 4</summary>

- [Ask 16 models to draw a pelican riding a bicycle](#case-pelican)
- [速度、内存、安装包，能同时优化 100 倍吗？](#case-hundredfold)
- [Ask four models to animate the same engine firing in cross-section](#case-four-engine-cutaways)
- [Give three AIs the same city-building map and 11 hours to play](#case-three-cities)

</details>

<a id="tag-task-life"></a>

<details><summary><strong>Everyday life</strong> · 1</summary>

- [Make dinner from one photo, using everything in it](#case-mystery-pantry)

</details>

## Browse by tag

[Task](#browse-by-task) · [Prompt pattern](#cases) · [Evidence](#evidence) · [Prompt availability](#prompt-availability)

### Evidence

<a id="tag-evidence-artifact"></a>

<details><summary><strong>Published example</strong> · 17</summary>

- [Ask 16 models to draw a pelican riding a bicycle](#case-pelican)
- [Turn a painting of a foggy city into a game](#case-fog-game)
- [Make a word cloud you can step through one frame at a time](#case-word-cloud)
- [给 OpenAI 写一条讽刺词典释义](#case-word-cards)
- [Rebuild Shannon’s maze-solving mouse and show its relay memory](#case-relay-mouse)
- [让 AI 替买衬衫的人追问一句「所以呢？」](#case-so-what)
- [Write about a parent holding their newborn with 47 words left in their lifetime](#case-forty-seven-words)
- [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)
- [Build a piano game that listens to a real keyboard](#case-piano-practice)
- [Put US economic data on a Civilization-style map](#case-census-game-map)
- [把读者对 850 词手册的反馈交给 Claude 分派、Codex 修改](#case-ogden-feedback)
- [Ask the image model to draw its edit notes on a portrait, then follow them](#case-portrait-edit-notes)
- [Ask four models to animate the same engine firing in cross-section](#case-four-engine-cutaways)
- [Mark the models that fit my computer directly on the list I’m browsing](#case-annotate-shortlist)
- [Turn one still image of a ramen stall into a scene you can touch](#case-rainy-ramen)
- [给 Gemini 一段眼睛动画，让它拆解镜头，再用代码重拍](#case-eye-video-rebuild)
- [Give three AIs the same city-building map and 11 hours to play](#case-three-cities)

</details>

<a id="tag-evidence-exchange"></a>

<details><summary><strong>Published conversation</strong> · 2</summary>

- [速度、内存、安装包，能同时优化 100 倍吗？](#case-hundredfold)
- [Let ChatGPT read your book before you tell it you wrote it](#case-cold-read)

</details>

<a id="tag-evidence-account"></a>

<details><summary><strong>Author&#x27;s account</strong> · 3</summary>

- [Make dinner from one photo, using everything in it](#case-mystery-pantry)
- [Launch an educational game with 30 minutes and several AI tools](#case-launch-kit)
- [Have Claude Code build a game to compare brain activity after wins and losses](#case-classroom-eeg)

</details>

<a id="tag-evidence-template"></a>

<details><summary><strong>Published method</strong> · 6</summary>

- [Have the AI interview you only about design decisions you can make now](#case-design-tree)
- [Give the lesson yourself and make the AI play the student](#case-teach-the-ai)
- [Have each new article update the pages already in your wiki](#case-wiki-ingest)
- [Role-play a tough decision with AI and ask it to debrief you](#case-simulator)
- [把同一句英文译三次，排成一张卡](#case-translation-triptych)
- [Give ChatGPT a blank résumé and let it interview you](#case-resume-interview)

</details>

### Prompt availability

<a id="tag-prompt-original"></a>

<details><summary><strong>Full prompt</strong> · 5</summary>

- [Ask 16 models to draw a pelican riding a bicycle](#case-pelican)
- [速度、内存、安装包，能同时优化 100 倍吗？](#case-hundredfold)
- [Turn a painting of a foggy city into a game](#case-fog-game)
- [Give ChatGPT a blank résumé and let it interview you](#case-resume-interview)
- [Mark the models that fit my computer directly on the list I’m browsing](#case-annotate-shortlist)

</details>

<a id="tag-prompt-excerpt"></a>

<details><summary><strong>Prompt excerpt</strong> · 7</summary>

- [Make a word cloud you can step through one frame at a time](#case-word-cloud)
- [Have the AI interview you only about design decisions you can make now](#case-design-tree)
- [给 OpenAI 写一条讽刺词典释义](#case-word-cards)
- [让 AI 替买衬衫的人追问一句「所以呢？」](#case-so-what)
- [把同一句英文译三次，排成一张卡](#case-translation-triptych)
- [Ask the image model to draw its edit notes on a portrait, then follow them](#case-portrait-edit-notes)
- [给 Gemini 一段眼睛动画，让它拆解镜头，再用代码重拍](#case-eye-video-rebuild)

</details>

<a id="tag-prompt-prompt-idea"></a>

<details><summary><strong>Prompt idea</strong> · 8</summary>

- [速度、内存、安装包，能同时优化 100 倍吗？](#case-hundredfold)
- [Make a word cloud you can step through one frame at a time](#case-word-cloud)
- [Give the lesson yourself and make the AI play the student](#case-teach-the-ai)
- [Make dinner from one photo, using everything in it](#case-mystery-pantry)
- [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)
- [Give ChatGPT a blank résumé and let it interview you](#case-resume-interview)
- [Put US economic data on a Civilization-style map](#case-census-game-map)
- [Have Claude Code build a game to compare brain activity after wins and losses](#case-classroom-eeg)

</details>

<details><summary>Combine tags from a local clone</summary>

```shell
python3 scripts/render.py --filter task=learn --filter prompt=excerpt
```

</details>

## Contribute

[Submit a case or share a test](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Include what you asked, what happened and a link to the result. If you ran a comparison, include what you kept fixed.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
