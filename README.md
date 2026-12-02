# Awesome Insane Prompts

**How far can a delusional prompt take you, with state-of-the-art AI?**

[7 cases](#cases) · [Submit a case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml)

<a id="cases"></a>

## Insane prompts and their use-cases

### Creative work

- <a id="case-peach-blossom-film"></a><strong>A filmmaker directed Claude to make a 4K short entirely in code and chose the shots and lighting.</strong><br>
  <a href="https://x.com/abdussamad22940/status/2124081138432131161">@abdussamad22940</a> · 2026-11-21 · <a href="https://video.twimg.com/amplify_video/2124080520585998337/vid/avc1/1280x720/fIaviGhCA-GDh40_.mp4?tag=14">▶ Video (1:40)</a>

  <details>
  <summary>How the filmmaker and Claude divided the work</summary>

  <p>Claude wrote Python for Blender. The filmmaker directed the framing, color and lighting, and reports that all 4,800 frames were rendered from code.</p>

  <p><a href="https://x.com/abdussamad22940/status/2124081895663399413">Read the follow-up</a></p>

  </details>

- <a id="case-rainy-ramen"></a><strong>Gemini turned one still image into a ramen stall where you can brush the curtain and splash the puddles.</strong><br>
  <a href="https://x.com/ai_for_success/status/2123467103110078747">@ai_for_success</a> · 2026-11-20 · <a href="https://video.twimg.com/amplify_video/2123466356586868736/vid/avc1/1280x720/i_HrSFrZ_3_36J5H.mp4">▶ Video (0:49)</a> · <a href="https://ashutoshai.com/showcase/d/shinya-ramen">Try the scene</a>

### Learning & teaching

- <a id="case-push-up-cutaway"></a><strong>When AI drew a kneecap for an elbow, the author used a reference image to build a push-up diagram you can scrub through.</strong><br>
  <a href="https://x.com/Nyxera0x/status/2127409127081087229">@Nyxera0x</a> · 2026-11-30 · <a href="https://nyxera-anatomy.vercel.app/triceps.mp4">▶ Video (0:10)</a> · <a href="https://nyxera-anatomy.vercel.app/push-up">Try the elbow slider</a>

  <a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624"><img src="https://pbs.twimg.com/media/HYYPrqJW4AAuEXB?format=jpg&amp;name=medium" alt="Two attempts at an elbow cutaway, without and with a reference image" width="400"></a>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>The forearm stays still. The elbow smoothly straightens, the triceps contracts and bulges, then the elbow bends back.</blockquote>

  <p>The first drawing put a kneecap at the elbow. With a reference image and a second pose edited from the first, the author made a cutaway you can drag through a push-up.</p>

  <p><a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624">Compare the first drawing with the corrected elbow</a></p>

  </details>

### Product & knowledge work

- <a id="case-census-game-map"></a><strong>Claude turned 31 US datasets into a Civilization-style map where gold represents GDP.</strong><br>
  <a href="https://x.com/karpathy/status/2125779541952246039">@karpathy</a> · 2026-11-26 · <a href="https://video.twimg.com/amplify_video/2125775560517570561/vid/avc1/1280x720/yACmfVI05_1cfkBl.mp4?tag=29">▶ Video (0:30)</a> · <a href="https://karpathy.ai/usaciv/">Explore the map</a>

  <a href="https://karpathy.ai/usaciv/"><img src="https://karpathy.ai/usaciv/og-image.png" alt="US cities on hexagonal terrain with game icons for economic resources" width="400"></a>

  <p>A team adapted the map to India using 21 public datasets and added a time slider to compare districts. · <a href="https://x.com/shankar_aca/status/2126262215124910522">@shankar_aca</a> · <a href="https://jupitex.ai/bharat/">Explore the India map</a></p>

### Software & evaluation

- <a id="case-hundredfold"></a><strong>When a reader tried the 100× optimization prompt, the model traced the speed limit to an upstream API.</strong><br>
  <a href="https://x.com/Khazix0918/status/2127599413153730643">@Khazix0918</a> · 2026-12-01 · <a href="https://x.com/twikejin/status/2127604016431726703/photo/1">@twikejin’s comparison</a>

  <a href="https://x.com/twikejin/status/2127604016431726703/photo/1"><img src="https://pbs.twimg.com/media/HYbEe6fa0AAr-jX?format=png&amp;name=small" alt="A reader’s screenshot comparing the current values, 100× targets and bottlenecks" width="400"></a>

  <details>
  <summary>Original prompt</summary>

  <pre><code>帮我看看，我们这个客户端，还有没有提速100倍，占用内存缩小100倍，安装包小100倍的办法</code></pre>

  <p>The request covered speed, memory and package size. In @twikejin’s screenshot, 0.3–1.4 seconds is the starting latency and 3–14 milliseconds is the target. The model points to the wait for an upstream API.</p>

  <p><a href="https://x.com/poteto/status/2126754224843473374">The four original suggestions from @poteto</a></p>

  </details>

- <a id="case-three-cities"></a><strong>After 11 hours in Cities: Skylines, Gemini had the largest city (156,500 residents) and Claude the happiest (85%).</strong><br>
  <a href="https://x.com/radshaan/status/2126737836208693490">@radshaan</a> · 2026-11-29 · <a href="https://video.twimg.com/amplify_video/2126737265535987712/vid/avc1/1280x720/LUbLGbjhwwP45sV-.mp4">▶ Video (0:37)</a>

- <a id="case-four-engine-cutaways"></a><strong>Given the same engine prompt, three models animated the internal machinery while Grok drew a lone piston.</strong><br>
  <a href="https://x.com/kinderlayer/status/2124465319087308918">@kinderlayer</a> · 2026-11-22 · <a href="https://video.twimg.com/amplify_video/2124465251814977536/vid/avc1/720x1280/2w9MshOKoc_G4nNf.mp4">▶ Video (0:12)</a>

## Contribute

[Submit a case or share a test](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). For a new case, link the author’s X post from the past two weeks and show what happened. Tried a case here? Link the entry and share your result. Cases stay listed for three months from the original post.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
