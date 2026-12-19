# Awesome Insane Prompts

**Find a new way to use AI.** See what people tried and how it turned out, with demos and original posts.

<img src="https://pbs.twimg.com/media/HXLzVFGaEAAcYxe?format=jpg&amp;name=medium" alt="BrickBench showing a flower market beside the parts used in the model" width="180" height="133" align="right">

- <a href="#case-brick-builder">Claude’s LEGO flower market</a>
- <a href="#case-lidar-earthworks">Find earthworks under tree cover</a>
- <a href="#case-sheep-gate">Claude runs the sheep gate</a>

**[Browse all cases](#cases)** · [Creative work](#creative-work) · [Learning & teaching](#learning--teaching) · [Product & knowledge work](#product--knowledge-work) · [Software & evaluation](#software--evaluation) · [Everyday life](#everyday-life)

<a id="cases"></a>

## Creative work

- <a id="case-walk-beyond-the-camera"></a><strong>iPhone video to walkable 3D street</strong> ·&nbsp;<a href="https://x.com/iVinay/status/2132196698084807115">@iVinay</a><br>One prompt turned a 29.5-second iPhone clip into a walkable San Francisco street. The last three seconds show a route the camera never filmed.

  https://github.com/user-attachments/assets/2b2c83eb-eea6-49d6-ab76-46989c9137f5

  <details>
  <summary><a href="https://duboce-walk.layerpath.chatgpt.site/">Walk down the street</a> · Notes</summary>

  <p>One prompt turned Vinay’s 29.5-second iPhone walk through San Francisco into a 4.3 MB webpage you can walk around in. The video puts the phone footage on the left and the AI-built street on the right. In the final three seconds, the 3D view follows a route his camera never took.</p>

  <p>In the interactive demo, open Compare and advance to frame 3 of 9. Look for the lamppost and blue sedan in both views. The car’s shape changes, but it’s in roughly the same spot. Choose View in 3D to leave the camera’s route.</p>

  <p><a href="https://x.com/iVinay/status/2132196699594768424">See the prompt and the author’s camera estimates</a></p>

  <p>2026-12-14 · <a href="https://video.twimg.com/amplify_video/2132194232295436288/vid/avc1/1080x960/QpaHnIoemANvxhCV.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-animation-layer-breakdown"></a><strong>AI animation, layer by layer</strong> ·&nbsp;<a href="https://x.com/simonw/status/2132238660703842669">@simonw</a><br>A cat lifts off on a banana. The AI that made the shot shows the original drawing, moving cutout and patched background side by side.

  https://github.com/user-attachments/assets/8650cf87-ec26-416f-aaea-a33f07b2f3aa

  <details>
  <summary><a href="https://github.com/simonw/zero-likes/tree/e73f43fb6e965c35ea1dc71b767d479785b93286">Inspect the source art</a> · Notes</summary>

  <p>A cat lifts off on a banana. Simon Willison asked the AI that animated the shot to show how it did it. Watch the original drawing, moving cutout, patched background and finished shot side by side.</p>

  <p>Watch the space behind the cat fill in as it lifts off. Willison published the artwork, masks and code for both videos.</p>

  <p><a href="https://simonwillison.net/2026/Dec/13/astra-is-a-beast/">Watch the original short and read the walkthrough</a></p>

  <p>2026-12-14 · <a href="https://static.simonwillison.net/static/2026/Zero-Likes-breakdown.mp4">Original video</a></p>

  </details>

- <a id="case-footage-story-beats"></a><strong>Find story beats in gameplay</strong> ·&nbsp;<a href="https://x.com/hitmanhabibi/status/2131858411608260750">@hitmanhabibi</a><br>AI linked a possible quest joke to the failure 82 seconds later, grouped the retry and win, and flagged the mic audio for an editor to check.

  <img src="https://pbs.twimg.com/media/HZXh7KOWQAAl5K9?format=jpg&amp;name=large" alt="Footage library with four story beats, source timestamps and separate microphone and team chat tracks" width="370" height="312">

  <details>
  <summary><a href="https://pbs.twimg.com/media/HZXh7KCW4AAbRIg?format=jpg&amp;name=medium">See the footage sample</a> · Notes</summary>

  <p>A possible joke about failing a quest starts at 38:29. The failure shows up on screen 82 seconds later. An AI searching the footage grouped those moments with the retry and win, then flagged the mic lines for the editor to check by ear.</p>

  <p>The archive report lists 177 hours and 29 minutes of footage, 32,625 sampled frames and 76 timestamped moments across 29 stories. The streamer authorized video uploads only for short, prechecked excerpts.</p>

  <p><a href="https://x.com/hitmanhabibi/status/2131858411608260750/photo/2">How much footage did the AI review?</a></p>

  <p>2026-12-13</p>

  </details>

- <a id="case-fork-a-word"></a><strong>Branch an AI story from one word</strong> ·&nbsp;<a href="https://x.com/deepfates/status/2131596417621967294">@deepfates</a><br>Pick “casing” or “ring” in place of “gimbal.” Inky keeps the old ending and starts a new branch where the model can continue the story.

  <img src="https://raw.githubusercontent.com/deepfates/inky/c94de7e0831f600759fb13725a71277d2e24d05c/docs/screenshots/theme-paper.png" alt="An Inky draft with gimbal selected, alternatives including casing and ring, and a map of the branches" width="499" height="312">

  <details>
  <summary><a href="https://github.com/deepfates/inky#click-any-word-to-fork-history">Try Inky</a> · Notes</summary>

  <p>In Inky’s sample draft, the writer can click “gimbal” and pick “casing” or “ring.” Inky keeps the original ending on one branch and asks the model to continue from the replacement on another.</p>

  <p>We tested the draft editor’s word selection code with both alternatives and stopped at the generation request. Each kept the original text and its child branch. We did not run the model or test the separate prediction tree.</p>

  <p><a href="https://github.com/deepfates/inky/blob/c94de7e0831f600759fb13725a71277d2e24d05c/frontend/src/App.tsx#L808-L869">How the editor preserves the original ending</a></p>

  <p>2026-12-12</p>

  </details>

- <a id="case-drawing-timelapse-evidence"></a><strong>AI drawing timelapse</strong> ·&nbsp;<a href="https://x.com/toyxyz3/status/2131669576094249384">@toyxyz3</a><br>From a finished illustration, AI invents the sketch, ink and shading as if you were watching the artist work. Even the layer panel is generated.

  https://github.com/user-attachments/assets/8969877a-55d9-4d46-8d5d-0c4f17248866

  <details>
  <summary><a href="https://x.com/toyxyz3/status/2131839953026072838">Full prompt</a> · Prompt excerpt</summary>

  <blockquote>Display a list of individual layers on the right side of the video, with each layer clearly labeled in English.</blockquote>

  <p>Start with a finished illustration. The AI invents the sketch lines, inking and shading that seem to lead up to it. Even the layer panel is part of the generated video.</p>

  <p>The author also asked to see the layers separated in 3D. The clip shows how a convincing process video can be generated from the finished image.</p>

  <p><a href="https://x.com/toyxyz3/status/2131839433884438846">How the reference image was used</a></p>

  <p>2026-12-12 · <a href="https://video.twimg.com/amplify_video/2131669413120397312/vid/avc1/1600x1402/8lXvlutUMK1Gcav9.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-qingming-shot-review"></a><strong>Review a 3D scene shot by shot</strong> ·&nbsp;<a href="https://x.com/Khazix0918/status/2131543712190837060">@Khazix0918</a><br>An AI reviewing a Blender scene spotted two details at a noodle stall. The strips were too evenly spaced and the flour had no palm marks.

  <img src="https://pbs.twimg.com/media/HZTC554bIAAa4Vn?format=jpg&amp;name=medium" alt="Blender close-up of a noodle stall with a sheet of dough and parallel strips on a wooden board" width="528" height="297">

  <details>
  <summary><a href="https://x.com/Khazix0918/status/2131535183144996911">1-min city walk</a> · Prompt excerpt</summary>

  <blockquote>使用子Agent，把视频的不同片段交给它们，让它们判断是真是假，并解释原因。</blockquote>

  <p>The noodles were too evenly spaced, and the flour had no palm marks. An AI reviewer picked out both details when the artist split a Blender reconstruction of Along the River During the Qingming Festival into separate clips.</p>

  <p>Try asking what someone would have touched just before the shot. The artist shared the critique and the close-up. Whether the next render fixed the flour is unclear.</p>

  <p><a href="https://pbs.twimg.com/media/HZTC6i9akAAfAiV?format=png&amp;name=900x900">Read the critique of the noodle board</a></p>

  <p><a href="https://x.com/Khazix0918/article/2131543712190837060/media/2131542823698898944">See the source of this image</a></p>

  <p>Sharif Shameem posted a similar review prompt for the Sutro Baths. He also asked the model to reuse feedback from two earlier reconstructions. · <a href="https://x.com/sharifshameem/status/2131472455046930477">@sharifshameem</a> · <a href="https://x.com/sharifshameem/status/2131470229683548483">Watch the Sutro Baths reconstruction</a></p>

  <p>A viewer asked Astra to line up the reconstruction with recent photos of the site. A second viewer shared an older photograph for comparison. · <a href="https://x.com/reachjalil/status/2131475577723039919">@reachjalil</a> · <a href="https://x.com/mathburritos/status/2131484753941708814">Compare the pool layout</a></p>

  <p>2026-12-12</p>

  </details>

- <a id="case-compose-ai-bouquets"></a><strong>Bouquets from AI-painted flowers</strong> ·&nbsp;<a href="https://x.com/gefei55/status/2131052653723660760">@gefei55</a><br>Friends add flowers to the same bouquet. The browser reuses AI-painted parts, and two vase layers tuck the stems behind the glass.

  <img src="https://img.decoratemycake.com/s_6c206g0y6t4b1w/blog-flowers-07-vase-mouth-final.7c6725c550.webp" alt="Four painted flower arrangements with their stems passing behind the front lip of each vase" width="528" height="144">

  <details>
  <summary><a href="https://decoratemycake.com/flowers">Try the bouquet maker</a> · Notes</summary>

  <p>Friends can add flowers to the same shared bouquet. The maker painted each flower and vase once with AI and reused them in the browser. In the first version the stems floated in front of the glass. Separating the vase into two layers put them behind the rim.</p>

  <p>The build log shows the misplaced stems and the corrected bouquets. A fixed set of artwork gives friends flowers they can arrange and share without a new image generation for each bouquet.</p>

  <p><a href="https://decoratemycake.com/blog/how-we-made-the-flower-bouquet">See the failed versions and the vase fix</a></p>

  <p>2026-12-10</p>

  </details>

- <a id="case-poster-to-editable-layers"></a><strong>Flat poster to editable layers</strong> ·&nbsp;<a href="https://x.com/linlin454136/status/2130738282782969989">@linlin454136</a><br>Google Flow’s SVG Editor shows the burger, background and banner as separate layers. The Chinese headline is selected as editable text.

  <img src="https://pbs.twimg.com/media/HZHnKzUasAAjW6w?format=jpg&amp;name=medium" alt="Burger poster with a selected Chinese headline, a layer tree, and text and font controls" width="467" height="312">

  <details>
  <summary><a href="https://support.google.com/flow/answer/16729550?hl=en-0">Open Flow Tools</a> · Notes</summary>

  <p>The author imported a burger poster into Google Flow’s SVG Editor. The screenshot shows separate burger, background and banner layers, with the Chinese headline selected as editable text.</p>

  <p>Import the poster using Add Image in the SVG Editor. Keeping the copy as text lets you change a price, font or language while keeping the rest of the artwork. The SVG Editor requires a paid Google AI plan.</p>

  <p><a href="https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/">How the flat poster becomes editable</a></p>

  <p>2026-12-10</p>

  </details>

- <a id="case-creature-geometry-spec"></a><strong>Two jellyfish from one 3D spec</strong> ·&nbsp;<a href="https://x.com/MinLiBuilds/status/2129599511073116492">@MinLiBuilds</a><br>Claude extracted a 3D spec from video. Two models built different jellyfish from it, one with a dotted bell and one with broad ruffles.

  https://github.com/user-attachments/assets/e8186c7c-d291-4e1c-8423-6ee1372a9e18

  <details>
  <summary>Notes</summary>

  <p>One jellyfish has a dark, dotted bell and thin strands. The other is translucent with broad ruffles. Two models each built a Three.js version from the same spec, which Claude extracted from a video.</p>

  <p>The published spec attaches details to coordinates on one moving surface so they can follow the bell as it contracts. The video shows a dark, dotted bell with thin dangling strands on one side and a translucent bell with broad ruffles on the other. The runs shown used different model setups.</p>

  <p><a href="https://x.com/MinLiBuilds/status/2129966661851824261">Read the geometry and animation spec</a></p>

  <p>2026-12-06 · <a href="https://video.twimg.com/amplify_video/2129598674145832960/vid/avc1/1920x1080/UBac6FCbzhoZi5Sw.mp4">Original video</a></p>

  </details>

- <a id="case-style-json"></a><strong>Transfer a style with text</strong> ·&nbsp;<a href="https://x.com/kajaykumarr_/status/2129497321083974062">@kajaykumarr_</a><br>In the author’s test, a written JSON style guide met the rubric in 12 of 12 images. Using the reference image alone passed 9 of 12.

  <img src="https://pbs.twimg.com/media/HY1-dd0akAAI75A?format=jpg&amp;name=medium" alt="A halftone temple reference and a generated lighthouse beside the pass counts for four methods" width="528" height="297">

  <details>
  <summary><a href="https://x.com/kajaykumarr_/status/2129498219315143079">Compare the prompts</a> · Notes</summary>

  <p>Can a halftone temple print teach an AI to draw a lighthouse in the same style? In AKR’s 48-image test, a written JSON style guide passed the author’s rubric in 12 of 12 images. The reference image alone passed 9 of 12.</p>

  <p>Combining the guide and reference passed 11 of 12. A one-line description passed none. The test covered two styles on one model and varied the amount of detail as well as the format.</p>

  <p><a href="https://x.com/EXM7777/status/2127039133256478962">See the style extraction tip that prompted the test</a></p>

  <p>2026-12-06</p>

  </details>

- <a id="case-game-map-palette"></a><strong>Redraw a city map in GTA VI colors</strong> ·&nbsp;<a href="https://x.com/juliusgehrig/status/2127043937592611280">@juliusgehrig</a><br>Claude sampled the colors of a GTA VI map and applied them to OpenStreetMap. See which colors it used for rooftops, streets and water.

  <img src="https://pbs.twimg.com/media/HYTHLqSW4AAFFEA?format=jpg&amp;name=900x900" alt="A map of central Berlin with turquoise water, green parks and blue rooftops" width="312" height="312">

  <details>
  <summary><a href="https://x.com/juliusgehrig/status/2127072265699262902/photo/1">See the color palette</a> · Notes</summary>

  <p>Gehrig asked Claude to sample a game map screenshot and apply its colors to OpenStreetMap data. His chart assigns 13 colors to features such as streets, rooftops and deep water.</p>

  <p>Gehrig matched colors to map features so the same palette could travel across cities.</p>

  <p>A second mapmaker took the idea to Vancouver. · <a href="https://x.com/tokifyi/status/2127953577507529040">@tokifyi</a> · <a href="https://x.com/tokifyi/status/2127953239836626977">See Vancouver</a></p>

  <p>2026-11-29</p>

  </details>

- <a id="case-peach-blossom-film"></a><strong>Playable 3D world from a film set</strong> ·&nbsp;<a href="https://x.com/abdussamad22940/status/2124081138432131161">@abdussamad22940</a><br>A boat glides under peach trees in the 4K short. The team says it reused the Blender set Claude built to make a browser scene you can steer through.

  https://github.com/user-attachments/assets/8c7c4f13-d323-4771-b30a-249a8325387a

  <details>
  <summary><a href="https://taoyuan.byocc.cc/">Explore by boat</a> · Notes</summary>

  <p>A fishing boat glides under peach trees in the 4K short. The team says it reused the Blender world Claude built in Python to make a browser scene where you can steer the boat yourself.</p>

  <p>The author directed the shots, lighting and color. After a batch spent seven hours rendering the same still frame, the author began checking three low-resolution frames before launching each batch.</p>

  <p><a href="https://x.com/abdussamad22940/status/2124081895663399413">How the shots were directed</a></p>

  <p>2026-11-21 · <a href="https://video.twimg.com/amplify_video/2124080520585998337/vid/avc1/1280x720/fIaviGhCA-GDh40_.mp4?tag=14">Original video</a></p>

  </details>

- <a id="case-rainy-ramen"></a><strong>Interactive ramen stall</strong> ·&nbsp;<a href="https://x.com/ai_for_success/status/2123467103110078747">@ai_for_success</a><br>A single JPEG became a ramen stall with a movable curtain and puddles you can splash. Drag the slider to see the original drawing.

  https://github.com/user-attachments/assets/d3efa7ea-bcb4-4f80-a0e2-032332fec88b

  <details>
  <summary><a href="https://ashutoshai.com/showcase/d/shinya-ramen">Try the scene</a> · Notes</summary>

  <p>Brush aside the ramen stall’s curtain or splash a puddle outside. Gemini used a depth map to turn one JPEG into this interactive scene. Drag the slider back to see the original drawing.</p>

  <p>Gemini ran a depth model locally to separate the curtain from the street. Region masks tell the renderer where rain and puddles belong.</p>

  <p>2026-11-20 · <a href="https://video.twimg.com/amplify_video/2123466356586868736/vid/avc1/1280x720/i_HrSFrZ_3_36J5H.mp4">Original video</a></p>

  </details>

- <a id="case-watercolor-tree"></a><strong>Claude paints with a robot</strong> ·&nbsp;<a href="https://x.com/dhvanil/status/2118756173721575767">@dhvanil</a><br>The builder says Claude mixed missing shades, checked them with a camera and finished the autumn tree in 303 brushstrokes.

  https://github.com/user-attachments/assets/5310ba3e-9e68-44df-9ac9-e53ac0e54424

  <details>
  <summary>Notes</summary>

  <p>At 4 a.m., Claude was missing some of the shades it needed. The builder says it mixed them on a second palette, checked the colors with a camera and finished the autumn tree in 303 brushstrokes.</p>

  <p>The builder says the finished watercolor took about four and a half hours.</p>

  <p>2026-11-07 · <a href="https://video.twimg.com/amplify_video/2118756049909882880/vid/avc1/810x720/bOkfDazLbJp04OkG.mp4?tag=29">Original video</a></p>

  </details>

## Learning & teaching

- <a id="case-mountains-in-a-canyon"></a><strong>Welsh peaks in the Grand Canyon</strong> ·&nbsp;<a href="https://x.com/simonw/status/2133702879563465154">@simonw</a><br>In the terrain model, a section of the Brecon Beacons rises 499 m above the rim upright, but fits with 58 m to spare upside down.

  https://github.com/user-attachments/assets/725a3955-9ecf-47f3-b5c0-d7f9472a46aa

  <details>
  <summary><a href="https://tools.simonwillison.net/fits-in-grand-canyon">Try the terrain demo</a> · Notes</summary>

  <p>Simon Willison tried fitting a section of the Brecon Beacons into the Grand Canyon. In the best placements he tested, the mountains stuck 499 m above the South Rim upright. Flipped upside down, they fit with 58 m to spare.</p>

  <p>Choose Full range and South Rim, then open Compare fits and select the upside-down result. We checked that the top sits at 2,042 m against the 2,100 m reference. This is a geometric fit in a terrain model. The rock need not balance.</p>

  <p><a href="https://gist.github.com/simonw/7cd2e54464e50136138be3ea6b39b4a6">Read the prompts and terrain assumptions</a></p>

  <p>2026-12-18 · <a href="https://static.simonwillison.net/static/cors-allow/2026/fits-in-grand-canyon.mp4">Original video</a></p>

  </details>

- <a id="case-mechanical-finger-travel"></a><strong>Measure a robot finger’s stroke</strong> ·&nbsp;<a href="https://x.com/dun4ev/status/2131879443375239465">@dun4ev</a><br>Curl the virtual finger and watch the piston rod travel 19.9 mm. The simulator tracks three joint angles through the same motion.

  https://github.com/user-attachments/assets/82eaa82a-7b4f-45f0-b19f-f84a9ea67b6d

  <details>
  <summary><a href="https://r05-kinetic-hand.j15.chatgpt.site/en/">Try Analysis (press 2)</a> · Notes</summary>

  <p>As a virtual robot finger curls, its piston rod travels 19.9 mm. The AI-built simulator shows that movement alongside three changing joint angles.</p>

  <p>Open Analysis and press 2 to curl the index finger. At full curl the virtual model shows joint angles of 77°, 95° and 57°.</p>

  <p>2026-12-13 · <a href="https://r05-kinetic-hand.j15.chatgpt.site/R05-Furnace.mp4">Original video</a></p>

  </details>

- <a id="case-hidden-pen-motion"></a><strong>Can AI read hidden handwriting?</strong> ·&nbsp;<a href="https://x.com/techguyver/status/2131599554143510807">@techguyver</a><br>The pen tip stayed out of sight. From video and audio, the model guessed all four words in the notebook and gave the guess low confidence.

  https://github.com/user-attachments/assets/fc0ce02f-f40d-4060-b3ab-bbdaa34270d5

  <details>
  <summary><a href="https://x.com/techguyver/status/2131599554143510807/photo/1">See the model’s guess</a> · Notes</summary>

  <p>The camera shows the pen moving with its tip hidden. The model guessed “I’M BETTER THAN CLAUDE,” and the notebook matched all four words. The model gave the guess low confidence.</p>

  <p>The input had both video and audio. The model reported testing 720 combinations against English word patterns and said its automated rankings disagreed with its guess. A random string would help separate motion tracking from contextual guessing.</p>

  <p><a href="https://pbs.twimg.com/media/HZT3DO6boAAHFbf?format=jpg&amp;name=small">Check the four handwritten lines</a></p>

  <p>2026-12-12 · <a href="https://video.twimg.com/amplify_video/2131600183926697984/vid/avc1/1282x720/I6RdP0-8zDPCGpFI.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-tennis-rally-sound"></a><strong>Reconstruct a tennis rally in 3D</strong> ·&nbsp;<a href="https://x.com/SadAlbert10/status/2131475030559293931">@SadAlbert10</a><br>OpenAI’s demo uses motion and racket sounds in an AI-generated clip to estimate where the ball crossed the net and bounced.

  <img src="https://pbs.twimg.com/media/HZTSf4PWAAAvc0Y?format=jpg&amp;name=medium" alt="A yellow ball trail on a tennis clip beside perspective and overhead views, with separate markers for racket hits and bounces" width="478" height="312">

  <details>
  <summary><a href="https://openai.com/index/introducing-gpt-6-3-astra/#visual-and-audio-intelligence">Try the rally demo</a> · Notes</summary>

  <p>An AI-generated tennis clip shows a rally from one angle. OpenAI’s demo combines the visible motion and the sound of racket hits to estimate where the ball crossed the net and bounced. The overhead view shows the reconstructed path.</p>

  <p>Replay the racket hit at 5.849 seconds and the bounce at 6.68 seconds on the audio timeline. The demo shows how to check an inferred path against the sound. It gives no measure of line-calling accuracy on real matches.</p>

  <p><a href="https://x.com/TweetsA91248/status/2131560185814487060/photo/1">See the source of this image</a></p>

  <p>2026-12-12</p>

  </details>

- <a id="case-football-replay-analysis"></a><strong>A tactical replay of Messi’s goal</strong> ·&nbsp;<a href="https://x.com/TheMoustafa_/status/2131471102853722370">@TheMoustafa_</a><br>The replay freezes Messi’s goal and marks Egypt’s defenders. Viewers disagreed about whether one arrow showed a real run or a suggested one.

  https://github.com/user-attachments/assets/3f6678f8-1808-4513-b107-6076ccb1ebc5

  <details>
  <summary>Notes</summary>

  <p>Where did Egypt’s defense break down on Messi’s goal? Moustafa Elhadary’s 90-second AI replay freezes the play, highlights defenders and draws arrows on the pitch as the narrator explains what happened.</p>

  <p>Viewers disagreed about one arrow. Did it trace an actual run or show where a defender should have gone? When asking for a breakdown, use separate colors for observed and suggested runs so you can check each one against the replay.</p>

  <p><a href="https://x.com/mathburritos/status/2131493455021150717">What did the arrow mean?</a></p>

  <p>Another creator broke a different play into short chapters with Chinese captions, player markers and arrows. · <a href="https://x.com/TqMiracle18260/status/2131562369449161098">@TqMiracle18260</a> · <a href="https://x.com/TqMiracle18260/status/2131562434871820662">Read the Chinese prompt</a></p>

  <p>2026-12-12 · <a href="https://video.twimg.com/amplify_video/2131468514510901248/vid/avc1/1440x720/kVJX0mP9Nd6ifT6X.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-classroom-feedback"></a><strong>Sync EEG with quiz feedback</strong> ·&nbsp;<a href="https://x.com/gdrpaul/status/2127824193475797355">@gdrpaul</a><br>Claude Code synced quiz feedback with the EEG clock. In one session with one student, the trace dipped further after “wrong.”

  <img src="https://pbs.twimg.com/media/HYeMFNAbsAABEBk?format=jpg&amp;name=medium" alt="EEG traces for correct and wrong feedback at FCz and Cz. Yellow marks 250–350 milliseconds after feedback appeared." width="320" height="312">

  <details>
  <summary><a href="https://hsmu-quiz.vercel.app/chicken">Try the first task (Korean)</a> · Notes</summary>

  <p>A student guessed whether each photo was real or AI-generated. Claude Code marked when the student saw “correct” or “wrong” on the EEG clock. In that one session, the plotted trace dipped further after “wrong.”</p>

  <p>The professor says Claude Code built both tasks and marked events on the EEG clock. The driving game produced just one crash in 20 rounds. In a separate photo quiz, the student guessed whether each image was real or AI-generated. The graph groups trials by the feedback the student saw at time zero. This was one session with one student. Confidence and response time also differed between groups.</p>

  <p><a href="https://x.com/gdrpaul/status/2127824225323086085">How the two tasks differed</a></p>

  <p><a href="https://x.com/gdrpaul/status/2127824209812611525/photo/1">See the source of this image</a></p>

  <p>2026-12-02</p>

  </details>

- <a id="case-push-up-cutaway"></a><strong>Elbow motion in a push-up</strong> ·&nbsp;<a href="https://x.com/Nyxera0x/status/2127409127081087229">@Nyxera0x</a><br>The first AI drawing put a kneecap at the elbow. Tracking the animation revealed a second mistake in how it estimated the tendon’s leverage.

  https://github.com/user-attachments/assets/3a82d133-eea5-4b38-93fc-c8b6114a5eaf

  <details>
  <summary><a href="https://nyxera-anatomy.vercel.app/push-up">Try the slider</a> · Prompt excerpt</summary>

  <blockquote>The forearm stays still. The elbow smoothly straightens, the triceps contracts and bulges, then the elbow bends back.</blockquote>

  <p>The first AI image put a kneecap at the elbow. The author locked the forearm across two poses, then tracked the animation and caught a second error in how it measured the tendon’s leverage.</p>

  <p>A reference image fixed the knee-for-elbow error. Tracking two rigid segments in the generated clip exposed a line of pull that cut under the tendon’s wrap. The author revised that geometry and compared the estimate with a textbook value. The numbers come from the animation.</p>

  <p><a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624">Compare the first drawing with the corrected elbow</a></p>

  <p>The same slider works for a hand. Drag it to close the fingers into a fist. · <a href="https://x.com/elvar_official/status/2127473573359186220">@elvar_official</a> · <a href="https://video.twimg.com/amplify_video/2127472469942419456/vid/avc1/720x900/psVlGccaxWr3ZhZR.mp4?tag=29">▶ Hand demo (0:30)</a></p>

  <p>2026-11-30 · <a href="https://nyxera-anatomy.vercel.app/triceps.mp4">Original video</a></p>

  </details>

- <a id="case-black-hole-ring"></a><strong>Model a black hole from its ring</strong> ·&nbsp;<a href="https://x.com/SidraMiconi/status/2123098987817497062">@SidraMiconi</a><br>The Event Horizon Telescope measured the ring’s size. Gemini modeled the disk and colors around it to depict the Milky Way’s black hole.

  https://github.com/user-attachments/assets/2d995fb1-7f32-4a76-a325-40a58f3fa843

  <details>
  <summary>Notes</summary>

  <p>Sidra Miconi asked Gemini to visualize Sagittarius A*, the black hole at the center of our galaxy. In the video, the ring size comes from the Event Horizon Telescope. The disk and colors come from the simulation.</p>

  <p>The measured ring provides a check on the depiction. The author used the same principle on a flight-backlog forecast: the predicted rebound was absent in the public flight data.</p>

  <p><a href="https://x.com/SidraMiconi/status/2123099824862216312">See a forecast contradicted by real flight data</a></p>

  <p>2026-11-19 · <a href="https://video.twimg.com/ext_tw_video/2123098918477312000/pu/vid/avc1/1280x720/90IUc0w-PE31PtXf.mp4?tag=12">Original video</a></p>

  </details>

## Product & knowledge work

- <a id="case-clean-a-copy"></a><strong>Clean a database in a sandbox</strong> ·&nbsp;<a href="https://x.com/simonw/status/2133026223786012790">@simonw</a><br>A sandboxed agent cleaned a copy of Willison’s table with outbound internet off. It returned CSV and SQLite files for comparison.

  <img src="https://datasette.io/static/videos/day-15-fly-sprites/frame-175.jpg" alt="Python cleanup rules followed by download links for the cleaned CSV and SQLite database" width="528" height="297">

  <details>
  <summary><a href="https://www.youtube.com/watch?v=qYDOK5alwy8&amp;t=125s">Watch from 2:05</a> · Notes</summary>

  <p>Simon Willison sent a copy of his observations table to an AI in a sandbox with outbound internet access off. The AI turned blank strings into missing values and returned two files he could check against the original, a CSV and a SQLite database.</p>

  <p>At 2:05 Willison approves sending a copy of the table. The script trims text, turns blank strings into nulls and drops empty columns. At 3:08 Willison opens the new database to inspect the result.</p>

  <p><a href="https://datasette.io/videos/day-15-fly-sprites">Read the timestamped walkthrough</a></p>

  <p>2026-12-16</p>

  </details>

- <a id="case-spoken-map-handoff"></a><strong>Map Census data in R by voice</strong> ·&nbsp;<a href="https://x.com/kyle_e_walker/status/2132592022380745062">@kyle_e_walker</a><br>Walker made an interactive Census map in R by voice. He says the agent started typing the map-boundary option before he finished asking.

  https://github.com/user-attachments/assets/7a2351c7-5ee1-426e-a72f-cdcba614a270

  <details>
  <summary><a href="https://x.com/kyle_e_walker/status/2132596051693723948">Read Walker’s reply</a> · Notes</summary>

  <p>Kyle Walker pulled US Census data into R and made an interactive map by talking to his computer. He says the agent started typing the option to include map boundaries before he finished asking. Jump to around 3:45 for the map walkthrough.</p>

  <p>Walker’s replies describe when the code appeared and say the agent saved the R script on its own.</p>

  <p><a href="https://x.com/kyle_e_walker/status/2132610272552739177">Read Walker’s account of the extra save</a></p>

  <p>2026-12-15 · <a href="https://video.twimg.com/amplify_video/2132591988385939456/vid/avc1/1280x720/G2ergHEyw5Z8dM9e.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-adaptive-ai-interviews"></a><strong>AI asks survey follow-ups</strong> ·&nbsp;<a href="https://x.com/AnthropicAI/status/2131077830750732795">@AnthropicAI</a><br>Anthropic’s interviewer adapted its follow-ups to each answer. You can browse 187,098 interviews that participants agreed to share.

  <img src="https://institute.anthropic.com/your-thoughts-on-ai/shared/link-preview-v3.png" alt="Illustrated cover for Anthropic’s Your Thoughts on AI study" width="528" height="277">

  <details>
  <summary><a href="https://www.anthropic.com/institute/your-thoughts-on-ai/explore/">Browse interviews</a> · Notes</summary>

  <p>Anthropic asked Claude users what they wanted AI to leave alone. Claude could ask a different follow-up based on each answer. You can read 187,098 interviews that participants agreed to share.</p>

  <p>Start with the same core questions and let the interviewer probe each person’s answers. Readers can inspect the interviews behind the findings. Participants volunteered from Claude’s user base, which limits what the results say about the wider public.</p>

  <p><a href="https://institute.anthropic.com/your-thoughts-on-ai/about/">Read how interviews were collected and analysed</a></p>

  <p>2026-12-11</p>

  </details>

- <a id="case-microscope-data-reconstruction"></a><strong>A protein map from microscopy</strong> ·&nbsp;<a href="https://x.com/OpenAI/status/2131129311134650805">@OpenAI</a><br>The team reports that AI wrote analysis code and produced a 2.2 Å density map from raw microscope recordings, matching expert resolution.

  <img src="https://images.ctfassets.net/kftzwdyauwt9/4I8M94UEHzVfttYAZ7ncyc/97431cc80bc7eda188d03ecb86101621/cryo-em-proteasome-workflow-desktop-light.png?w=1080&amp;fm=webp" alt="The published workflow shows raw microscopy images and the reconstructed 20S proteasome density map" width="173" height="312">

  <details>
  <summary><a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/#results">See benchmarks</a> · Notes</summary>

  <p>OpenAI and Ligo Biosciences report that an AI wrote its own analysis code and turned raw microscope recordings of a 20S proteasome into a 2.2 Å density map, matching the experts’ reported resolution in that run.</p>

  <p>The agent used intermediate outputs to guide its analysis. The benchmark plot compares the final maps with expert references. Some are close to the reference while others miss by a wide margin. The authors report that early decisions sometimes degraded the result.</p>

  <p><a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/">See what the agent reconstructed and where it fell short</a></p>

  <p>2026-12-11</p>

  </details>

- <a id="case-paper-claim-verification"></a><strong>Check paper claims against code</strong> ·&nbsp;<a href="https://x.com/CommunismHaruh1/status/2130687171107668111">@CommunismHaruh1</a><br>A paper says the model replays examples every ten steps. The default config says every step, and the review flags the mismatch for checking.

  <img src="https://paperdoctor.github.io/assets/interface.png" alt="PaperDoctor highlights the paper’s replay schedule next to the default config and a warning about a possible experiment override" width="528" height="297">

  <details>
  <summary><a href="https://paperdoctor.github.io/#interface">See the review</a> · Notes</summary>

  <p>A paper says the model replays examples every ten training steps. The default configuration says every step. PaperDoctor puts the passage and the code side by side so the author can check the mismatch.</p>

  <p>Kevin Qinghong Lin and colleagues show the paper passage, config and suggested edit side by side. A run-specific override could explain the difference, so the example is flagged as a warning. The workflow reserves experiment reruns for priority claims with the author’s approval.</p>

  <p><a href="https://github.com/QinghongLin/paperdoctor">Read the authors’ verification and rerun workflow</a></p>

  <p>2026-12-09</p>

  </details>

- <a id="case-census-game-map"></a><strong>US economy as a strategy map</strong> ·&nbsp;<a href="https://x.com/karpathy/status/2125779541952246039">@karpathy</a><br>Claude mapped 31 public data sources onto a hex grid. GDP becomes gold, San Jose gets a Campus, and Detroit becomes Motor City.

  https://github.com/user-attachments/assets/7adb1055-0568-44bb-834e-f694c1058e29

  <details>
  <summary><a href="https://karpathy.ai/usaciv/">Explore the US map</a> · Notes</summary>

  <p>GDP becomes gold. San Jose gets a Campus and Detroit becomes Motor City. Claude mapped data from 31 public sources onto a grid of hexagons you can explore.</p>

  <p>Pick a city, switch map layers and open the almanac to see what each game statistic measures.</p>

  <p>The India version adds a time slider for comparing districts. · <a href="https://x.com/shankar_aca/status/2126262215124910522">@shankar_aca</a> · <a href="https://jupitex.ai/bharat/">Explore the India map</a></p>

  <p>2026-11-26 · <a href="https://video.twimg.com/amplify_video/2125775560517570561/vid/avc1/1280x720/yACmfVI05_1cfkBl.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-lidar-earthworks"></a><strong>Find earthworks under tree cover</strong> ·&nbsp;<a href="https://x.com/chrissotraidis/status/2125907797653209488">@chrissotraidis</a><br>Dighouse checks LiDAR against cross-sections and public records. In the author’s blind test it found 67 of 105 known features.

  https://github.com/user-attachments/assets/8338d38e-4d45-4400-beff-4c2c008c067b

  <details>
  <summary><a href="https://github.com/chrissotraidis/dighouse#benchmarks">See the blind tests</a> · Notes</summary>

  <p>Dighouse gives an agent cross-sections and public records to check its LiDAR finds. In the author’s blind test, it recovered 67 of 105 known features, often missing small, low mounds.</p>

  <p>The agent scans bare-earth terrain, cuts across a candidate feature and checks maps and records. A person decides what the evidence supports. The author reports blind tests on 13 known sites and no confirmed new site.</p>

  <p>2026-11-26 · <a href="https://video.twimg.com/amplify_video/2125907186266365952/vid/avc1/1280x720/HP9rbCGSWCgDwP6s.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-renaissance-letter"></a><strong>Read a coded letter from 1466</strong> ·&nbsp;<a href="https://x.com/fofrAI/status/2122745728359403942">@fofrAI</a><br>A viewer pairs the 1466 manuscript with its historical key so readers can inspect the proposed reading of 18 lines.

  <img src="https://pbs.twimg.com/media/HXbAdqNX0AAy2sq.jpg?name=medium" alt="A word from the manuscript opened beside the historical key, with the matching symbols highlighted" width="486" height="312">

  <details>
  <summary><a href="https://www.fofr.ai/bianco-1466-cipher/inspect">Inspect the manuscript</a> · Notes</summary>

  <p>The viewer puts each symbol beside the original manuscript and the matching entry in the key.</p>

  <p>The proposed reading covers 18 encrypted lines. Open a word to compare its symbols with the manuscript and the corresponding entries in the key.</p>

  <p><a href="https://x.com/fofrAI/status/2123097273618006072">How to read a word against the key</a></p>

  <p>2026-11-18</p>

  </details>

## Software & evaluation

- <a id="case-pelican-playtest"></a><strong>25 AI playtesters in one game</strong> ·&nbsp;<a href="https://x.com/GoogleDeepMind/status/2134045838598893973">@GoogleDeepMind</a><br>Google gave 25 AI playtesters distinct jobs in a 3D cycling game. The demo shows four fixes, including one for X-Ray mode that blurred the bike.

  <img src="https://i.ytimg.com/vi_webp/D_KMlyXzBtQ/maxresdefault.webp" alt="Google’s second fix shows the bike in X-Ray mode with the opening blur removed" width="528" height="297">

  <details>
  <summary><a href="https://www.youtube.com/watch?v=D_KMlyXzBtQ">Watch the playtests</a> · Notes</summary>

  <p>Google assigned 25 AI playtesters different parts of the same 3D cycling game. One bug blurred the bike as soon as you switched to X-Ray mode. The demo shows the fix and three other bugs the agents found.</p>

  <p>Gemini Neon assigned the tests to Gemini Helium agents, sorted their reports and replayed the browser checks after fixing four bugs, according to Google. Try assigning each tester a different starting state and asking for the exact steps to replay after the fix.</p>

  <p><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">Find Pelican Swarm QA in Google’s demos</a></p>

  <p>2026-12-19</p>

  </details>

- <a id="case-silent-teammates"></a><strong>Solo training vs. AI teamwork</strong> ·&nbsp;<a href="https://x.com/Thom_Wolf/status/2133692071576023145">@Thom_Wolf</a><br>Solo training raised individual math accuracy from 50.5% to 54.2%. For agents working in fours, accuracy fell from 69.8% to 60.6%.

  <details>
  <summary><a href="https://huggingface.co/blog/smolswarm">Compare training runs</a> · Notes</summary>

  <p>Training on correct solo solutions raised math accuracy from 50.5% to 54.2% when agents worked alone. For agents working in fours, it fell from 69.8% to 60.6%. Nobody posted a message in 57.6% of those teams.</p>

  <p>The SmolSwarm researchers report 76% individual accuracy on AoPS Bench for agents working in fours after training on collaborative runs. To repeat the experiment, check which runs qualify. The published filter checks the individual answer and message board activity. It does not require a correct team answer, and reading the board can count.</p>

  <blockquote>Nearly 80% of Solo-SFT agents never posted a message, and over half of all teams completed their task without exchanging a single message.</blockquote>

  <p><a href="https://github.com/huggingface/smol-swarm/blob/0777379572dbd3eda7d0545d2c8dfa2472e0db42/data/filter/clean_collab.py#L116-L147">Check which training examples pass the filter</a></p>

  <p>2026-12-18</p>

  </details>

- <a id="case-ancient-atlas-id-audit"></a><strong>Check map pins by place name</strong> ·&nbsp;<a href="https://x.com/BenchStack/status/2131202616873099555">@BenchStack</a><br>All 47 AI-suggested place IDs returned a successful response. The atlas maker found 14 wrong matches, including a pin for Tyre at Tricomia.

  <img src="https://pbs.twimg.com/media/HZONdQGaMAAJdTY?format=jpg&amp;name=medium" alt="The author’s audit map shows mistaken AI-suggested locations and their corrected pins" width="522" height="312">

  <details>
  <summary><a href="https://mare-nostrum-atlas.pages.dev/?year=172CE&amp;place=Carnuntum">Open the atlas</a> · Notes</summary>

  <p>A one-digit ID error put the city of Tyre at Tricomia. In the atlas maker’s audit, all 47 AI-suggested place IDs returned a successful API response, yet 14 pointed to the wrong place. Comparing the returned place names caught the mistakes.</p>

  <p>The public atlas now takes a place name and year from the AI and looks up the coordinates in its own gazetteer. Open the Carnuntum example to see the pin and its database record.</p>

  <p><a href="https://mare-nostrum-atlas.pages.dev/llms.txt">See how the atlas accepts place names and dates</a></p>

  <p>2026-12-11</p>

  </details>

- <a id="case-scroll-animation-checkpoints"></a><strong>Test scroll animations</strong> ·&nbsp;<a href="https://x.com/amananimates/status/2130557239794794876">@amananimates</a><br>A storefront plays a 481-frame film as you scroll. Screenshots at five positions on desktop and phone help flag where the animation stalls.

  https://github.com/user-attachments/assets/ac78ed32-8570-424e-8b83-2bc7565f68ca

  <details>
  <summary><a href="https://www.scrolltide.co/templates/naiade">Open the storefront</a> · Notes</summary>

  <p>One storefront plays a 481-frame film as you scroll. Scrolltide gives Claude a script that takes screenshots at five scroll positions on desktop and phone. Matching shots flag places where the animation may have stopped moving.</p>

  <p>The script captures 0%, 25%, 50%, 75% and 100% scroll. It also checks for horizontal overflow and broken assets.</p>

  <p><a href="https://github.com/scrolltide/ai-studio-skill/blob/c8f31ea93ee21ffc1531f7acdcc9a76d9775f062/skills/scrolltide-ai-studio/scripts/scrollshot.mjs">Read the scroll checkpoint script</a></p>

  <p>2026-12-09 · <a href="https://pub-1e5b4001b36b47e28e6a2fb775966a79.r2.dev/previews/naiade.mp4">Original video</a></p>

  </details>

- <a id="case-brick-builder"></a><strong>Claude’s LEGO flower market</strong> ·&nbsp;<a href="https://x.com/maxiujun/status/2128977075709390999">@maxiujun</a><br>Ma asked Claude Code to design a digital flower market with parts from four copies of one LEGO set. The preview shows the model and its parts.

  <img src="https://pbs.twimg.com/media/HXLzVFGaEAAcYxe?format=jpg&amp;name=medium" alt="BrickBench showing a flower market beside the parts used in the model" width="421" height="312">

  <details>
  <summary><a href="https://app.brickbench.app/">Try the brick editor</a> · Notes</summary>

  <p>Ma asked Claude Code to design a digital flower market using bricks from four copies of the same LEGO set. The preview shows the finished market next to the parts it uses.</p>

  <p>Ma’s earlier build post identifies the set as Creative Flower Shop (42693) and reports about an hour of work. A separate Garden cottage demo shows Claude using the user’s selection and camera view before and after repainting 23 roof bricks. The placement tool reports why a brick won’t fit.</p>

  <p><a href="https://brickbench.app/agents/">See Claude edit Garden cottage</a></p>

  <p><a href="https://x.com/maxiujun/status/2122027197066285526">See the source of this image</a></p>

  <p>2026-12-05</p>

  </details>

- <a id="case-racing-by-feedback"></a><strong>A 15-level racing game in 492 KiB</strong> ·&nbsp;<a href="https://x.com/Benjaminsen/status/2127404688232550591">@Benjaminsen</a><br>Six cars, 15 levels and a soundtrack fit in 492 KiB. Claude coded the 3D models and music, and the author gave it 443 comments.

  https://github.com/user-attachments/assets/6d5e0483-6e2b-43de-9253-caba1c80ad61

  <details>
  <summary><a href="https://compo.tv/w/fast-fable?theater">Play Fast &amp; Fable</a> · Prompt excerpt</summary>

  <blockquote>flesh it out to a full racing game with all the features still staying below the 1mb limit of compo.tv</blockquote>

  <p>Six cars, 15 levels and a soundtrack fit under the 1 MB cap. Claude generated the 3D models and music in code, and Benjaminsen says he gave it 443 comments along the way.</p>

  <p>The compressed download is 503,844 bytes.</p>

  <p><a href="https://x.com/Benjaminsen/status/2127404691327696925">Feedback, token counts and game size</a></p>

  <p>2026-11-30 · <a href="https://video.twimg.com/amplify_video/2127400856030978048/vid/avc1/1468x720/rtltv27D6S3hS3QS.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-three-cities"></a><strong>Bridge previews in Cities: Skylines</strong> ·&nbsp;<a href="https://x.com/radshaan/status/2126737836208693490">@radshaan</a><br>Three agents started on the same coastline. A grid let them preview where bridges would land. After 11 hours, they had built different cities.

  https://github.com/user-attachments/assets/ef667bf0-7633-43f8-949a-eba119391d71

  <details>
  <summary><a href="https://ishanr.ai/writing/cities-skylines-ai/">See the bridge preview</a> · Notes</summary>

  <p>Three AI agents started with the same coastline. A coordinate grid let them see where a bridge would land before placing it.</p>

  <p>The runs lasted 11 hours and produced different cities. The author found that the game masked some mistakes, such as removing vehicles that stayed stuck in traffic.</p>

  <p>2026-11-29 · <a href="https://video.twimg.com/amplify_video/2126737265535987712/vid/avc1/1280x720/LUbLGbjhwwP45sV-.mp4">Original video</a></p>

  </details>

## Everyday life

- <a id="case-desk-typing-vietnamese"></a><strong>Vietnamese typed on a bare table</strong> ·&nbsp;<a href="https://x.com/tdinh_me/status/2133458888548925917">@tdinh_me</a><br>The model turned taps on a bare table into two paragraphs of accented Vietnamese. Tony Dinh says the result matched what he typed.

  https://github.com/user-attachments/assets/e9b78407-39a2-4fe5-8e04-0abb6034c439

  <details>
  <summary><a href="https://pbs.twimg.com/media/HZuRU5HaoAArdEb?format=jpg&amp;name=large">Read the output</a> · Notes</summary>

  <p>Tony Dinh tapped his fingers on a bare table. The model identified Vietnamese typed in Telex on a Dvorak layout and produced two paragraphs with accents. Dinh said it matched what he typed.</p>

  <p>Dinh says he switched languages without telling the model and mistyped several keys. The screenshot shows 16 minutes and 11 seconds of work in an ongoing chat. He reports a perfect match. We could not check it against a transcript made before the test.</p>

  <p><a href="https://x.com/tdinh_me/status/2133447306611700168">Watch the short input clip</a></p>

  <p>2026-12-17 · <a href="https://video.twimg.com/amplify_video/2133458636609609729/vid/avc1/1280x720/S4VvomWAXTajzEvm.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-desk-glare"></a><strong>Simulate glare to set blind height</strong> ·&nbsp;<a href="https://x.com/_hansonw/status/2131932917278654816">@_hansonw</a><br>In the simulation, lowering the blind 37 cm kept the sun off the screens and out of Wen’s eyes. Shading the whole desk took 133 cm.

  https://github.com/user-attachments/assets/43c387cf-1a70-4a82-a13f-2a22b7d231de

  <details>
  <summary><a href="https://x.com/_hansonw/status/2131932920793403749">Compare heights</a> · Notes</summary>

  <p>Lowering the blind 37 cm kept the sun out of Hanson Wen’s eyes and off his screens in the simulation. Shading the whole desk took 133 cm. Watch for the desk to get tidy in his video. That’s where the simulation takes over.</p>

  <p>The photo and simulation both show a thin stripe of light beside the desk leg. Wen also tested a gap between windows across the street. When he filled it with glass in the simulation, a 40-minute break from glare around noon disappeared.</p>

  <p><a href="https://x.com/_hansonw/status/2131932922471207216">Why could the blind go back up at noon?</a></p>

  <p>2026-12-13 · <a href="https://video.twimg.com/amplify_video/2131931866307670016/vid/avc1/1200x1200/pRcEIjuuLBteFH7L.mp4?tag=29">Original video</a></p>

  </details>

- <a id="case-sheep-gate"></a><strong>Claude runs the sheep gate</strong> ·&nbsp;<a href="https://x.com/tlrobinson/status/2123594585503068273">@tlrobinson</a><br>Claude closed the gate once four sheep were inside, then checked the camera again. The owner says it tries again if one slips out.

  <img src="https://pbs.twimg.com/media/HXiFUWLa4AALoS-.jpg?name=medium" alt="The owner’s camera log showing sheep at the enclosure and Claude’s checks on the gate" width="144" height="312">

  <details>
  <summary><a href="https://x.com/tlrobinson/status/2123594585503068273/photo/1">See the camera log</a> · Notes</summary>

  <p>Four sheep are inside. Claude closes the gate, then checks the camera again to see if all four stayed put. The owner says it tries again if a sheep slips out.</p>

  <p>Claude could watch the enclosure camera, dispense feed and operate the gate. The follow-up describes a sheep slipping outside as the gate was closing.</p>

  <p><a href="https://x.com/tlrobinson/status/2123680194305352188">What happens when a sheep walks back out</a></p>

  <p>2026-11-20</p>

  </details>

## Contribute

Seen an experiment that made you think, “I could use AI for that”? [Share the case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Link the author’s X post from the past two weeks. Show the new use or workflow with a demo, a comparison, or a specific failure. For a rerun, link the entry and show what changed. Cases stay listed for three months from the original post.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
