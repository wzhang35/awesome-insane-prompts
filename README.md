# Awesome Insane Prompts

**How far can a slightly delusional prompt take you?**

A curated collection of recent experiments from X. See how people direct the work, what the models produce, and where they fall short.

[7 cases](#cases) · [Browse by task](#browse-by-task) · [Browse by tag](#browse-by-tag) · [Submit a case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)

## Cases

<a id="group-challenge"></a>

### Set an unusual constraint

<table>
<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>
<tbody>
<tr>
<td valign="top">
<a id="case-hundredfold"></a>
<strong>把「提速 100 倍」加到三个指标上，瓶颈会落在哪里？</strong>
<p><em>Original prompt</em><br>“帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法”</p>
<p><a href="https://x.com/Khazix0918/status/2127599413153730643">数字生命卡兹克 (@Khazix0918)</a></p>
</td>
<td valign="top">
<a href="https://x.com/twikejin/status/2127604016431726703/photo/1"><img src="https://pbs.twimg.com/media/HYbEe6fa0AAr-jX?format=png&amp;name=small" alt="读者截图中并排列出三项指标的现状、百倍目标和模型对可行性的判断" height="136"></a>
<p>卡兹克同时追问速度、内存和安装包。读者老法师照着试，贴出模型做的对照表：接口从 0.3–1.4 秒缩到 3–14 毫秒，要先解决上游 API 的延迟。截图展示的是瓶颈分析。</p>
<p><a href="https://x.com/twikejin/status/2127604016431726703/photo/1">看老法师贴出的三项指标对照表</a></p>
<details><summary>Full prompt · What to try · Tags</summary>
<p><strong>Copy the original prompt</strong></p>
<pre><code>帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法</code></pre>
<p><strong>What to try</strong><br>把一个百倍目标换算成绝对值，再让模型指出哪一步由你控制。用实测基线检查它给出的瓶颈。</p>
<p><a href="https://x.com/poteto/status/2126754224843473374">看 Lauren（@poteto）的原帖和四个大胆问法</a></p>
<p><a href="#tag-task-build">Software &amp; evaluation</a> · <a href="#group-challenge">Set an unusual constraint</a> · <a href="#tag-evidence-exchange">Published conversation</a> · <a href="#tag-prompt-original">Full prompt</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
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

<a id="group-explain"></a>

### Make the process visible

<table>
<thead><tr><th align="left" width="44%">What they asked</th><th align="left" width="56%">What happened</th></tr></thead>
<tbody>
<tr>
<td valign="top">
<a id="case-push-up-cutaway"></a>
<strong>Turn a push-up diagram into an elbow you can scrub through</strong>
<p><a href="https://x.com/Nyxera0x/status/2127409127081087229">Nyxera (@Nyxera0x)</a></p>
</td>
<td valign="top">
<a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624"><img src="https://pbs.twimg.com/media/HYYPrqJW4AAuEXB?format=jpg&amp;name=medium" alt="Two attempts at an elbow cutaway, without and with a reference image" height="136"></a>
<p>The first drawing put a kneecap at the elbow. With a reference image and a second pose edited from the first, the author made a cutaway you can drag through a push-up.</p>
<p><a href="https://x.com/Nyxera0x/status/2127409127081087229">Watch the author scrub through the push-up</a></p>
<details><summary>What to try · Tags</summary>
<p><strong>What to try</strong><br>For a moving diagram, keep one end of the joint fixed. Ask for the end pose as an edit of the start image, then track the fixed points through the animation.</p>
<p><a href="https://nyxera-anatomy.vercel.app/">Try the three movements</a></p>
<p><a href="#tag-task-learn">Learning &amp; teaching</a> · <a href="#group-explain">Make the process visible</a> · <a href="#tag-evidence-artifact">Published example</a> · <a href="#tag-prompt-prompt-idea">Prompt idea</a></p>
</details>
</td>
</tr>
</tbody>
</table>

<a id="see-the-results"></a>

## Featured cases

[让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)

## Browse by task

<a id="tag-task-create"></a>

<details><summary><strong>Writing &amp; creative work</strong> · 2</summary>

- [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)
- [Turn one still image of a ramen stall into a scene you can touch](#case-rainy-ramen)

</details>

<a id="tag-task-learn"></a>

<details><summary><strong>Learning &amp; teaching</strong> · 1</summary>

- [Turn a push-up diagram into an elbow you can scrub through](#case-push-up-cutaway)

</details>

<a id="tag-task-work"></a>

<details><summary><strong>Product &amp; knowledge work</strong> · 1</summary>

- [Put US economic data on a Civilization-style map](#case-census-game-map)

</details>

<a id="tag-task-build"></a>

<details><summary><strong>Software &amp; evaluation</strong> · 3</summary>

- [把「提速 100 倍」加到三个指标上，瓶颈会落在哪里？](#case-hundredfold)
- [Ask four models to animate the same engine firing in cross-section](#case-four-engine-cutaways)
- [Give three AIs the same city-building map and 11 hours to play](#case-three-cities)

</details>

## Browse by tag

[Task](#browse-by-task) · [Prompt pattern](#cases) · [Evidence](#evidence) · [Prompt availability](#prompt-availability)

### Evidence

<a id="tag-evidence-artifact"></a>

<details><summary><strong>Published example</strong> · 6</summary>

- [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)
- [Put US economic data on a Civilization-style map](#case-census-game-map)
- [Ask four models to animate the same engine firing in cross-section](#case-four-engine-cutaways)
- [Turn one still image of a ramen stall into a scene you can touch](#case-rainy-ramen)
- [Give three AIs the same city-building map and 11 hours to play](#case-three-cities)
- [Turn a push-up diagram into an elbow you can scrub through](#case-push-up-cutaway)

</details>

<a id="tag-evidence-exchange"></a>

<details><summary><strong>Published conversation</strong> · 1</summary>

- [把「提速 100 倍」加到三个指标上，瓶颈会落在哪里？](#case-hundredfold)

</details>

### Prompt availability

<a id="tag-prompt-original"></a>

<details><summary><strong>Full prompt</strong> · 1</summary>

- [把「提速 100 倍」加到三个指标上，瓶颈会落在哪里？](#case-hundredfold)

</details>

<a id="tag-prompt-prompt-idea"></a>

<details><summary><strong>Prompt idea</strong> · 4</summary>

- [把「提速 100 倍」加到三个指标上，瓶颈会落在哪里？](#case-hundredfold)
- [让 Claude 写《桃花源记》的场景代码，人来掌镜](#case-peach-blossom-film)
- [Put US economic data on a Civilization-style map](#case-census-game-map)
- [Turn a push-up diagram into an elbow you can scrub through](#case-push-up-cutaway)

</details>

<details><summary>Combine tags from a local clone</summary>

```shell
python3 scripts/render.py --filter task=learn --filter pattern=explain
```

</details>

## Contribute

[Submit a case or share a test](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Start with the author’s X post from the past two weeks. Link the result or the reply that made the idea worth trying. Cases stay in the collection for three months from the original post.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
