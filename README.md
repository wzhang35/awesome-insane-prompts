# Awesome Insane Prompts

**How far can a delusional prompt take you, with state-of-the-art AI?**

[7 cases](#cases) · [Submit a case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)

<a id="cases"></a>

## Insane prompts and their use-cases

### Creative work

- <a id="case-peach-blossom-film"></a><strong>让 Claude 用代码搭出《桃花源记》的桃林，镜头和灯光由人来定。</strong> · <a href="https://x.com/abdussamad22940/status/2124081138432131161">@abdussamad22940</a>

  <a href="https://x.com/abdussamad22940/status/2124081138432131161"><img src="https://pbs.twimg.com/amplify_video_thumb/2124080520585998337/img/XMZfs4bKCDDrQvcv?format=jpg&amp;name=small" alt="《桃源一梦》短片里的渔船、桃树与倒影" width="400"></a><br>
  <a href="https://x.com/abdussamad22940/status/2124081138432131161">看短片片段</a>

  <details>
  <summary>Details</summary>

  <p>短片里，渔船停在倒映着桃花的水面上。Claude 写 Python 搭出 Blender 场景，作者定镜头、灯光和色彩。</p>

  <p><strong>What to try</strong><br>做一个镜头时，先说清哪部分让模型实现、哪部分由你决定。比如让模型按你的镜头和灯光要求写场景代码，再看返工时能不能只改指定细节。</p>

  <p><a href="https://x.com/abdussamad22940/status/2124081895663399413">看作者解释自己和 Claude 怎么分工</a></p>

  </details>

- <a id="case-rainy-ramen"></a><strong>A single illustration became a ramen stall where you can brush the curtain and splash the puddles.</strong> · <a href="https://x.com/ai_for_success/status/2123467103110078747">@ai_for_success</a>

  <a href="https://x.com/ai_for_success/status/2123467103110078747/video/1"><img src="https://pbs.twimg.com/amplify_video_thumb/2123466356586868736/img/rmwG9F82AnaAJOmM?format=jpg&amp;name=small" alt="A woman at a warmly lit ramen counter beside a rainy neon alley" width="400"></a><br>
  <a href="https://x.com/ai_for_success/status/2123467103110078747/video/1">Watch the scene</a>

  <details>
  <summary>Details</summary>

  <p>Rain falls outside while the counter stays dry. Brush the curtain or splash a puddle, then drag the comparison slider to see the original illustration.</p>

  <p><a href="https://ashutoshai.com/showcase/d/shinya-ramen">Open the interactive scene and its before-and-after view</a></p>

  </details>

### Learning & teaching

- <a id="case-push-up-cutaway"></a><strong>Drag through a push-up to see the elbow straighten and the triceps shorten.</strong> · <a href="https://x.com/Nyxera0x/status/2127409127081087229">@Nyxera0x</a>

  <a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624"><img src="https://pbs.twimg.com/media/HYYPrqJW4AAuEXB?format=jpg&amp;name=medium" alt="Two attempts at an elbow cutaway, without and with a reference image" width="400"></a><br>
  <a href="https://x.com/Nyxera0x/status/2127409127081087229">Watch the push-up</a>

  <details>
  <summary>Details</summary>

  <p>The first drawing put a kneecap at the elbow. With a reference image and a second pose edited from the first, the author made a cutaway you can drag through a push-up.</p>

  <p><strong>What to try</strong><br>For a moving diagram, keep one end of the joint fixed. Ask for the end pose as an edit of the start image, then track the fixed points through the animation.</p>

  <p><a href="https://nyxera-anatomy.vercel.app/">Try the three movements</a></p>

  </details>

### Product & knowledge work

- <a id="case-census-game-map"></a><strong>Explore US economic data on a Civilization-style map where gold stands for GDP.</strong> · <a href="https://x.com/karpathy/status/2125779541952246039">@karpathy</a>

  <a href="https://karpathy.ai/usaciv/"><img src="https://karpathy.ai/usaciv/og-image.png" alt="US cities on hexagonal terrain with game icons for economic resources" width="400"></a><br>
  <a href="https://karpathy.ai/usaciv/">Explore the map</a>

  <details>
  <summary>Details</summary>

  <p>Gold stands for GDP. Pick a city, switch map layers and open the almanac to see what each game statistic measures.</p>

  <p><strong>What to try</strong><br>Ask the model to map real measures to familiar game rules, such as GDP to gold. Give each mapping a source readers can open and see whether they can trace the numbers back.</p>

  <p><a href="https://x.com/shankar_aca/status/2126262215124910522">@shankar_aca</a><br>Inspired by the US map, the team combined 21 public datasets into a 3D map of India. A time slider lets readers compare districts across years. <a href="https://jupitex.ai/bharat/">Open the result</a></p>

  </details>

### Software & evaluation

- <a id="case-hundredfold"></a><strong>连问三个指标能否优化 100 倍，复试时模型指出接口卡在上游 API。</strong> · <a href="https://x.com/Khazix0918/status/2127599413153730643">@Khazix0918</a>

  <a href="https://x.com/twikejin/status/2127604016431726703/photo/1"><img src="https://pbs.twimg.com/media/HYbEe6fa0AAr-jX?format=png&amp;name=small" alt="读者截图中并排列出三项指标的现状、百倍目标和模型对可行性的判断" width="400"></a><br>
  <a href="https://x.com/twikejin/status/2127604016431726703/photo/1">看 @twikejin 的指标对照表</a>

  <details>
  <summary>Details</summary>

  <p>原问同时给速度、内存和安装包设了百倍目标。@twikejin 贴出的回答将接口现状 0.3–1.4 秒换算为目标 3–14 毫秒，并指出上游 API 的延迟限制。</p>

  <p><strong>Original prompt</strong></p>

  <pre><code>帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法</code></pre>

  <p><strong>What to try</strong><br>把一个百倍目标换算成绝对值，再让模型指出哪一步由你控制。用实测基线检查它给出的瓶颈。</p>

  <p><a href="https://x.com/poteto/status/2126754224843473374">看 @poteto 最早列出的四种问法</a></p>

  </details>

- <a id="case-four-engine-cutaways"></a><strong>Four models animated the same engine, and one drew just a single piston.</strong> · <a href="https://x.com/kinderlayer/status/2124465319087308918">@kinderlayer</a>

  <a href="https://x.com/kinderlayer/status/2124465319087308918/video/1"><img src="https://pbs.twimg.com/amplify_video_thumb/2124465251814977536/img/tO4cssVkNf8KfMs4?format=jpg&amp;name=small" alt="Four labeled engine cutaways with a single piston on a rod in the lower-right panel" width="400"></a><br>
  <a href="https://x.com/kinderlayer/status/2124465319087308918/video/1">Watch all four engines</a>

  <details>
  <summary>Details</summary>

  <p>Watch the four panels together. Three engines show fuel, gears or moving valves. In the lower right, Grok draws a lone piston bobbing on a rod.</p>

  </details>

- <a id="case-three-cities"></a><strong>In an 11-hour city-building contest, Gemini built the biggest city and Claude the happiest.</strong> · <a href="https://x.com/radshaan/status/2126737836208693490">@radshaan</a>

  <a href="https://x.com/radshaan/status/2126737836208693490/video/1"><img src="data/previews/three-cities.jpg" alt="11-hour city scoreboard comparing population, happiness, traffic and transit across three models" width="400"></a><br>
  <a href="https://x.com/radshaan/status/2126737836208693490/video/1">Watch the city tours</a>

  <details>
  <summary>Details</summary>

  <p>In Cities: Skylines, Gemini Neon built the biggest city with 156,500 residents. Claude’s city had 80,800 people and the highest in-game happiness at 85%.</p>

  </details>

## Contribute

[Submit a case or share a test](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Start with the author’s X post from the past two weeks. Link the result or the reply that made the idea worth trying. Cases stay in the collection for three months from the original post.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
