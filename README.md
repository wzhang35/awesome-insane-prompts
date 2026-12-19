# Awesome Insane Prompts

**Find a new way to use AI.** See what people tried and how it turned out, with demos and original posts.

<img src="https://pbs.twimg.com/media/HXLzVFGaEAAcYxe?format=jpg&amp;name=medium" alt="BrickBench showing a flower market beside the parts used in the model" width="23%" align="right">

- <a href="#case-brick-builder">Design a LEGO flower market with Claude</a>
- <a href="#case-lidar-earthworks">Search for ancient earthworks beneath tree cover</a>
- <a href="#case-sheep-gate">Claude feeds sheep and runs the gate</a>

**[Browse all cases](#cases)** · [Creative work](#creative-work) · [Learning & teaching](#learning--teaching) · [Product & knowledge work](#product--knowledge-work) · [Software & evaluation](#software--evaluation) · [Everyday life](#everyday-life)

<a id="cases"></a>

## Creative work

- <a id="case-walk-beyond-the-camera"></a><strong>iPhone video to walkable 3D street</strong> · 2026-12-14 · <a href="https://x.com/iVinay/status/2132196698084807115">@iVinay</a><br>One prompt turned Vinay’s 29.5-second iPhone walk through San Francisco into a 4.3 MB webpage you can walk around in. The video puts the phone footage on the left and the AI-built street on the right. In the final three seconds, the 3D view follows a route his camera never took.

  https://github.com/user-attachments/assets/115aef74-a525-41f0-ac5a-8a7d74c656f0

  <a href="https://duboce-walk.layerpath.chatgpt.site/">Walk down the street</a>

  <details>
  <summary>See the prompt and the author’s camera estimates</summary>

  <p>In the interactive demo, open Compare and advance to frame 3 of 9. Look for the lamppost and blue sedan in both views. The car’s shape changes, but it’s in roughly the same spot. Choose View in 3D to leave the camera’s route.</p>

  <p><a href="https://x.com/iVinay/status/2132196699594768424">Read the follow-up</a></p>

  </details>

- <a id="case-animation-layer-breakdown"></a><strong>AI animation, layer by layer</strong> · 2026-12-14 · <a href="https://x.com/simonw/status/2132238660703842669">@simonw</a><br>A cat lifts off on a banana. Simon Willison asked the AI that animated the shot to show how it did it. Watch the original drawing, moving cutout, patched background and finished shot side by side.

  https://github.com/user-attachments/assets/4f83294b-fe70-47f2-9a23-7758c7b9177d

  <a href="https://github.com/simonw/zero-likes/tree/e73f43fb6e965c35ea1dc71b767d479785b93286">Inspect the source art and rendering code</a>

  <details>
  <summary>Watch the original short and read the walkthrough</summary>

  <p>Watch the space behind the cat fill in as it lifts off. Willison published the artwork, masks and code for both videos.</p>

  <p><a href="https://simonwillison.net/2026/Dec/13/astra-is-a-beast/">Read the follow-up</a></p>

  </details>

- <a id="case-footage-story-beats"></a><strong>Find story beats in hours of gameplay</strong> · 2026-12-13 · <a href="https://x.com/hitmanhabibi/status/2131858411608260750">@hitmanhabibi</a><br>A possible joke about failing a quest starts at 38:29. The failure shows up on screen 82 seconds later. An AI searching the footage grouped those moments with the retry and win, then flagged the mic lines for the editor to check by ear.

  <img src="https://pbs.twimg.com/media/HZXh7KOWQAAl5K9?format=jpg&amp;name=large" alt="Footage library with four story beats, source timestamps and separate microphone and team chat tracks" width="448">

  <a href="https://pbs.twimg.com/media/HZXh7KCW4AAbRIg?format=jpg&amp;name=medium">See how the archive was sampled</a>

  <details>
  <summary>How much footage did the AI review?</summary>

  <p>The archive report lists 177 hours and 29 minutes of footage, 32,625 sampled frames and 76 timestamped moments across 29 stories. The streamer authorized video uploads only for short, prechecked excerpts.</p>

  <p><a href="https://x.com/hitmanhabibi/status/2131858411608260750/photo/2">Read the follow-up</a></p>

  </details>

- <a id="case-fork-a-word"></a><strong>Branch an AI story from one word</strong> · 2026-12-12 · <a href="https://x.com/deepfates/status/2131596417621967294">@deepfates</a><br>In Inky’s sample draft, the writer can click “gimbal” and pick “casing” or “ring.” Inky keeps the original ending on one branch and asks the model to continue from the replacement on another.

  <img src="https://raw.githubusercontent.com/deepfates/inky/c94de7e0831f600759fb13725a71277d2e24d05c/docs/screenshots/theme-paper.png" alt="An Inky draft with gimbal selected, alternatives including casing and ring, and a map of the branches" width="720">

  <a href="https://github.com/deepfates/inky#click-any-word-to-fork-history">Try word branching in Inky</a>

  <details>
  <summary>How the editor preserves the original ending</summary>

  <p>We tested the draft editor’s word selection code with both alternatives and stopped at the generation request. Each kept the original text and its child branch. We did not run the model or test the separate prediction tree.</p>

  <p><a href="https://github.com/deepfates/inky/blob/c94de7e0831f600759fb13725a71277d2e24d05c/frontend/src/App.tsx#L808-L869">Read the follow-up</a></p>

  </details>

- <a id="case-drawing-timelapse-evidence"></a><strong>Make a drawing timelapse from a finished image</strong> · 2026-12-12 · <a href="https://x.com/toyxyz3/status/2131669576094249384">@toyxyz3</a><br>Start with a finished illustration. The AI invents the sketch lines, inking and shading that seem to lead up to it. Even the layer panel is part of the generated video.

  https://github.com/user-attachments/assets/7b821e3a-48cf-409c-92af-909d63e88730

  <a href="https://x.com/toyxyz3/status/2131839953026072838">Read the full prompt</a>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>Display a list of individual layers on the right side of the video, with each layer clearly labeled in English.</blockquote>

  <p>The author also asked to see the layers separated in 3D. The clip shows how a convincing process video can be generated from the finished image.</p>

  <p><a href="https://x.com/toyxyz3/status/2131839433884438846">How the reference image was used</a></p>

  </details>

- <a id="case-qingming-shot-review"></a><strong>Review a 3D reconstruction shot by shot</strong> · 2026-12-12 · <a href="https://x.com/Khazix0918/status/2131543712190837060">@Khazix0918</a><br>The noodles were too evenly spaced, and the flour had no palm marks. An AI reviewer picked out both details when the artist split a Blender reconstruction of Along the River During the Qingming Festival into separate clips.

  <img src="https://pbs.twimg.com/media/HZTC554bIAAa4Vn?format=jpg&amp;name=medium" alt="Blender close-up of a noodle stall with a sheet of dough and parallel strips on a wooden board" width="448">

  <a href="https://x.com/Khazix0918/status/2131535183144996911">Watch the one-minute walk through the city</a>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>使用子Agent，把视频的不同片段交给它们，让它们判断是真是假，并解释原因。</blockquote>

  <p>Try asking what someone would have touched just before the shot. The artist shared the critique and the close-up. Whether the next render fixed the flour is unclear.</p>

  <p><a href="https://pbs.twimg.com/media/HZTC6i9akAAfAiV?format=png&amp;name=900x900">Read the critique of the noodle board</a></p>

  <p><a href="https://x.com/Khazix0918/article/2131543712190837060/media/2131542823698898944">See the source of this image</a></p>

  <p>Sharif Shameem posted a similar review prompt for the Sutro Baths. He also asked the model to reuse feedback from two earlier reconstructions. · <a href="https://x.com/sharifshameem/status/2131472455046930477">@sharifshameem</a> · <a href="https://x.com/sharifshameem/status/2131470229683548483">Watch the Sutro Baths reconstruction</a></p>

  <p>A viewer asked Astra to line up the reconstruction with recent photos of the site. A second viewer shared an older photograph for comparison. · <a href="https://x.com/reachjalil/status/2131475577723039919">@reachjalil</a> · <a href="https://x.com/mathburritos/status/2131484753941708814">Compare the pool layout</a></p>

  </details>

- <a id="case-compose-ai-bouquets"></a><strong>Assemble bouquets from AI-painted flowers</strong> · 2026-12-10 · <a href="https://x.com/gefei55/status/2131052653723660760">@gefei55</a><br>Friends can add flowers to the same shared bouquet. The maker painted each flower and vase once with AI and reused them in the browser. In the first version the stems floated in front of the glass. Separating the vase into two layers put them behind the rim.

  <img src="https://img.decoratemycake.com/s_6c206g0y6t4b1w/blog-flowers-07-vase-mouth-final.7c6725c550.webp" alt="Four painted flower arrangements with their stems passing behind the front lip of each vase" width="448">

  <a href="https://decoratemycake.com/flowers">Try the bouquet maker</a>

  <details>
  <summary>See the failed versions and the vase fix</summary>

  <p>The build log shows the misplaced stems and the corrected bouquets. A fixed set of artwork gives friends flowers they can arrange and share without a new image generation for each bouquet.</p>

  <p><a href="https://decoratemycake.com/blog/how-we-made-the-flower-bouquet">Read the follow-up</a></p>

  </details>

- <a id="case-poster-to-editable-layers"></a><strong>Turn a flat poster into editable artwork and text</strong> · 2026-12-10 · <a href="https://x.com/linlin454136/status/2130738282782969989">@linlin454136</a><br>The author imported a burger poster into Google Flow’s SVG Editor. The screenshot shows separate burger, background and banner layers, with the Chinese headline selected as editable text.

  <img src="https://pbs.twimg.com/media/HZHnKzUasAAjW6w?format=jpg&amp;name=medium" alt="Burger poster with a selected Chinese headline, a layer tree, and text and font controls" width="448">

  <a href="https://support.google.com/flow/answer/16729550?hl=en-0">Find the SVG Editor in Flow Tools</a>

  <details>
  <summary>How the flat poster becomes editable</summary>

  <p>Import the poster using Add Image in the SVG Editor. Keeping the copy as text lets you change a price, font or language while keeping the rest of the artwork. The SVG Editor requires a paid Google AI plan.</p>

  <p><a href="https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/">Read the follow-up</a></p>

  </details>

- <a id="case-creature-geometry-spec"></a><strong>Recreate a jellyfish animation from a written spec</strong> · 2026-12-06 · <a href="https://x.com/MinLiBuilds/status/2129599511073116492">@MinLiBuilds</a><br>One jellyfish has a dark, dotted bell and thin strands. The other is translucent with broad ruffles. Two models each built a Three.js version from the same spec, which Claude extracted from a video.

  https://github.com/user-attachments/assets/731eb706-fa39-4729-9a57-5c044786577a

  <details>
  <summary>Read the geometry and animation spec</summary>

  <p>The published spec attaches details to coordinates on one moving surface so they can follow the bell as it contracts. The video shows a dark, dotted bell with thin dangling strands on one side and a translucent bell with broad ruffles on the other. The runs shown used different model setups.</p>

  <p><a href="https://x.com/MinLiBuilds/status/2129966661851824261">Read the follow-up</a></p>

  </details>

- <a id="case-style-json"></a><strong>Transfer an image style with written instructions</strong> · 2026-12-06 · <a href="https://x.com/kajaykumarr_/status/2129497321083974062">@kajaykumarr_</a><br>Can a halftone temple print teach an AI to draw a lighthouse in the same style? In AKR’s 48-image test, a written JSON style guide passed the author’s rubric in 12 of 12 images. The reference image alone passed 9 of 12.

  <img src="https://pbs.twimg.com/media/HY1-dd0akAAI75A?format=jpg&amp;name=medium" alt="A halftone temple reference and a generated lighthouse beside the pass counts for four methods" width="448">

  <a href="https://x.com/kajaykumarr_/status/2129498219315143079">See the four prompts and one full comparison grid</a>

  <details>
  <summary>See the style extraction tip that prompted the test</summary>

  <p>Combining the guide and reference passed 11 of 12. A one-line description passed none. The test covered two styles on one model and varied the amount of detail as well as the format.</p>

  <p><a href="https://x.com/EXM7777/status/2127039133256478962">Read the follow-up</a></p>

  </details>

- <a id="case-game-map-palette"></a><strong>Redraw a city map in GTA VI colors</strong> · 2026-11-29 · <a href="https://x.com/juliusgehrig/status/2127043937592611280">@juliusgehrig</a><br>Gehrig asked Claude to sample a game map screenshot and apply its colors to OpenStreetMap data. His chart assigns 13 colors to features such as streets, rooftops and deep water.

  <img src="https://pbs.twimg.com/media/HYTHLqSW4AAFFEA?format=jpg&amp;name=900x900" alt="A map of central Berlin with turquoise water, green parks and blue rooftops" width="448">

  <a href="https://x.com/juliusgehrig/status/2127072265699262902/photo/1">See the 13 colors and their hex codes</a>

  <p>A second mapmaker took the idea to Vancouver. · <a href="https://x.com/tokifyi/status/2127953577507529040">@tokifyi</a> · <a href="https://x.com/tokifyi/status/2127953239836626977">See Vancouver</a></p>

- <a id="case-peach-blossom-film"></a><strong>Playable 3D world from a film set</strong> · 2026-11-21 · <a href="https://x.com/abdussamad22940/status/2124081138432131161">@abdussamad22940</a><br>A fishing boat glides under peach trees in the 4K short. The team says it reused the Blender world Claude built in Python to make a browser scene where you can steer the boat yourself.

  https://github.com/user-attachments/assets/b3251b0a-bdd5-4279-a713-f6ac2800a88a

  <a href="https://taoyuan.byocc.cc/">Explore the film’s world by boat</a>

  <details>
  <summary>How the shots were directed</summary>

  <p>The author directed the shots, lighting and color. After a batch spent seven hours rendering the same still frame, the author began checking three low-resolution frames before launching each batch.</p>

  <p><a href="https://x.com/abdussamad22940/status/2124081895663399413">Read the follow-up</a></p>

  </details>

- <a id="case-rainy-ramen"></a><strong>Interactive ramen stall from one drawing</strong> · 2026-11-20 · <a href="https://x.com/ai_for_success/status/2123467103110078747">@ai_for_success</a><br>Brush aside the ramen stall’s curtain or splash a puddle outside. Gemini used a depth map to turn one JPEG into this interactive scene. Drag the slider back to see the original drawing.

  https://github.com/user-attachments/assets/2606b325-29a9-4c4c-b29d-da1ba80e90ed

  <a href="https://ashutoshai.com/showcase/d/shinya-ramen">Try the scene</a>

- <a id="case-watercolor-tree"></a><strong>Claude paints a watercolor with a robot</strong> · 2026-11-07 · <a href="https://x.com/dhvanil/status/2118756173721575767">@dhvanil</a><br>At 4 a.m., Claude was missing some of the shades it needed. The builder says it mixed them on a second palette, checked the colors with a camera and finished the autumn tree in 303 brushstrokes.

  https://github.com/user-attachments/assets/f5ca6b1d-5493-4451-843c-82d93a7e64fd

## Learning & teaching

- <a id="case-mountains-in-a-canyon"></a><strong>Welsh mountains inside the Grand Canyon</strong> · 2026-12-18 · <a href="https://x.com/simonw/status/2133702879563465154">@simonw</a><br>Simon Willison tried fitting a section of the Brecon Beacons into the Grand Canyon. In the best placements he tested, the mountains stuck 499 m above the South Rim upright. Flipped upside down, they fit with 58 m to spare.

  https://github.com/user-attachments/assets/3ed72932-93bd-41e3-b34e-a5787ded0538

  <a href="https://tools.simonwillison.net/fits-in-grand-canyon">Flip the mountains and compare ten ranges</a>

  <details>
  <summary>Read the prompts and terrain assumptions</summary>

  <p>Choose Full range and South Rim, then open Compare fits and select the upside-down result. We checked that the top sits at 2,042 m against the 2,100 m reference. This is a geometric fit in a terrain model. The rock need not balance.</p>

  <p><a href="https://gist.github.com/simonw/7cd2e54464e50136138be3ea6b39b4a6">Read the follow-up</a></p>

  </details>

- <a id="case-mechanical-finger-travel"></a><strong>Measure a robot finger’s piston travel</strong> · 2026-12-13 · <a href="https://x.com/dun4ev/status/2131879443375239465">@dun4ev</a><br>As a virtual robot finger curls, its piston rod travels 19.9 mm. The AI-built simulator shows that movement alongside three changing joint angles.

  https://github.com/user-attachments/assets/e1c13fa3-aeb7-48be-a08c-47e1fb8b5d7d

  <a href="https://r05-kinetic-hand.j15.chatgpt.site/en/">Open Analysis and press 2 to curl the finger</a>

- <a id="case-hidden-pen-motion"></a><strong>Can AI read handwriting with the pen tip hidden?</strong> · 2026-12-12 · <a href="https://x.com/techguyver/status/2131599554143510807">@techguyver</a><br>The camera shows the pen moving with its tip hidden. The model guessed “I’M BETTER THAN CLAUDE,” and the notebook matched all four words. The model gave the guess low confidence.

  https://github.com/user-attachments/assets/20bd275b-e256-4042-b718-7238855b8cb3

  <a href="https://x.com/techguyver/status/2131599554143510807/photo/1">See the model’s guess and estimated pen path</a>

  <details>
  <summary>Check the four handwritten lines</summary>

  <p>The input had both video and audio. The model reported testing 720 combinations against English word patterns and said its automated rankings disagreed with its guess. A random string would help separate motion tracking from contextual guessing.</p>

  <p><a href="https://pbs.twimg.com/media/HZT3DO6boAAHFbf?format=jpg&amp;name=small">Read the follow-up</a></p>

  </details>

- <a id="case-tennis-rally-sound"></a><strong>Reconstruct a tennis rally in 3D</strong> · 2026-12-12 · <a href="https://x.com/SadAlbert10/status/2131475030559293931">@SadAlbert10</a><br>An AI-generated tennis clip shows a rally from one angle. OpenAI’s demo combines the visible motion and the sound of racket hits to estimate where the ball crossed the net and bounced. The overhead view shows the reconstructed path.

  <img src="https://pbs.twimg.com/media/HZTSf4PWAAAvc0Y?format=jpg&amp;name=medium" alt="A yellow ball trail on a tennis clip beside perspective and overhead views, with separate markers for racket hits and bounces" width="560">

  <a href="https://openai.com/index/introducing-gpt-6-3-astra/#visual-and-audio-intelligence">Try the rally and its audio timeline on OpenAI’s site</a>

  <details>
  <summary>Case notes</summary>

  <p>Replay the racket hit at 5.849 seconds and the bounce at 6.68 seconds on the audio timeline. The demo shows how to check an inferred path against the sound. It gives no measure of line-calling accuracy on real matches.</p>

  <p><a href="https://x.com/TweetsA91248/status/2131560185814487060/photo/1">See the source of this image</a></p>

  </details>

- <a id="case-football-replay-analysis"></a><strong>Messi’s goal as a narrated tactics replay</strong> · 2026-12-12 · <a href="https://x.com/TheMoustafa_/status/2131471102853722370">@TheMoustafa_</a><br>Where did Egypt’s defense break down on Messi’s goal? Moustafa Elhadary’s 90-second AI replay freezes the play, highlights defenders and draws arrows on the pitch as the narrator explains what happened.

  https://github.com/user-attachments/assets/029f00f1-0e5f-496a-9255-83647e35c138

  <p>Another creator broke a different play into short chapters with Chinese captions, player markers and arrows. · <a href="https://x.com/TqMiracle18260/status/2131562369449161098">@TqMiracle18260</a> · <a href="https://x.com/TqMiracle18260/status/2131562434871820662">Read the Chinese prompt</a></p>

  <details>
  <summary>What did the arrow mean?</summary>

  <p>Viewers disagreed about one arrow. Did it trace an actual run or show where a defender should have gone? When asking for a breakdown, use separate colors for observed and suggested runs so you can check each one against the replay.</p>

  <p><a href="https://x.com/mathburritos/status/2131493455021150717">Read the follow-up</a></p>

  </details>

- <a id="case-classroom-feedback"></a><strong>Sync a classroom quiz with an EEG recording</strong> · 2026-12-02 · <a href="https://x.com/gdrpaul/status/2127824193475797355">@gdrpaul</a><br>A student guessed whether each photo was real or AI-generated. Claude Code marked when the student saw “correct” or “wrong” on the EEG clock. In that one session, the plotted trace dipped further after “wrong.”

  <img src="https://pbs.twimg.com/media/HYeMFNAbsAABEBk?format=jpg&amp;name=medium" alt="EEG traces for correct and wrong feedback at FCz and Cz. Yellow marks 250–350 milliseconds after feedback appeared." width="448">

  <a href="https://hsmu-quiz.vercel.app/chicken">Play the first task, a game of chicken (Korean)</a>

  <details>
  <summary>How the two tasks differed</summary>

  <p>The professor says Claude Code built both tasks and marked events on the EEG clock. The driving game produced just one crash in 20 rounds. In a separate photo quiz, the student guessed whether each image was real or AI-generated. The graph groups trials by the feedback the student saw at time zero. This was one session with one student. Confidence and response time also differed between groups.</p>

  <p><a href="https://x.com/gdrpaul/status/2127824225323086085">Read the follow-up</a></p>

  <p><a href="https://x.com/gdrpaul/status/2127824209812611525/photo/1">See the source of this image</a></p>

  </details>

- <a id="case-push-up-cutaway"></a><strong>Elbow motion in a push-up</strong> · 2026-11-30 · <a href="https://x.com/Nyxera0x/status/2127409127081087229">@Nyxera0x</a><br>The first AI image put a kneecap at the elbow. The author locked the forearm across two poses, then tracked the animation and caught a second error in how it measured the tendon’s leverage.

  https://github.com/user-attachments/assets/52fadda7-bec5-4940-88fc-2b339e8a01a2

  <a href="https://nyxera-anatomy.vercel.app/push-up">Try the elbow slider</a>

  <p>The same slider works for a hand. Drag it to close the fingers into a fist. · <a href="https://x.com/elvar_official/status/2127473573359186220">@elvar_official</a> · <a href="https://video.twimg.com/amplify_video/2127472469942419456/vid/avc1/720x900/psVlGccaxWr3ZhZR.mp4?tag=29">▶ Hand demo (0:30)</a></p>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>The forearm stays still. The elbow smoothly straightens, the triceps contracts and bulges, then the elbow bends back.</blockquote>

  <p>A reference image fixed the knee-for-elbow error. Tracking two rigid segments in the generated clip exposed a line of pull that cut under the tendon’s wrap. The author revised that geometry and compared the estimate with a textbook value. The numbers come from the animation.</p>

  <p><a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624">Compare the first drawing with the corrected elbow</a></p>

  </details>

- <a id="case-black-hole-ring"></a><strong>Simulate a black hole using a measured ring</strong> · 2026-11-19 · <a href="https://x.com/SidraMiconi/status/2123098987817497062">@SidraMiconi</a><br>Sidra Miconi asked Gemini to visualize Sagittarius A*, the black hole at the center of our galaxy. In the video, the ring size comes from the Event Horizon Telescope. The disk and colors come from the simulation.

  https://github.com/user-attachments/assets/baf61de7-8144-4bec-8ab3-6dd87f8b8acb

  <details>
  <summary>See a forecast contradicted by real flight data</summary>

  <p>The measured ring provides a check on the depiction. The author used the same principle on a flight-backlog forecast: the predicted rebound was absent in the public flight data.</p>

  <p><a href="https://x.com/SidraMiconi/status/2123099824862216312">Read the follow-up</a></p>

  </details>

## Product & knowledge work

- <a id="case-clean-a-copy"></a><strong>Clean a database table in a sandbox</strong> · 2026-12-16 · <a href="https://x.com/simonw/status/2133026223786012790">@simonw</a><br>Simon Willison sent a copy of his observations table to an AI in a sandbox with outbound internet access off. The AI turned blank strings into missing values and returned two files he could check against the original, a CSV and a SQLite database.

  <img src="https://datasette.io/static/videos/day-15-fly-sprites/frame-175.jpg" alt="Python cleanup rules followed by download links for the cleaned CSV and SQLite database" width="680">

  <a href="https://www.youtube.com/watch?v=qYDOK5alwy8&amp;t=125s">Watch the cleanup from 2:05</a>

  <details>
  <summary>Read the timestamped walkthrough</summary>

  <p>At 2:05 Willison approves sending a copy of the table. The script trims text, turns blank strings into nulls and drops empty columns. At 3:08 Willison opens the new database to inspect the result.</p>

  <p><a href="https://datasette.io/videos/day-15-fly-sprites">Read the follow-up</a></p>

  </details>

- <a id="case-spoken-map-handoff"></a><strong>Map Census data in R by voice</strong> · 2026-12-15 · <a href="https://x.com/kyle_e_walker/status/2132592022380745062">@kyle_e_walker</a><br>Kyle Walker pulled US Census data into R and made an interactive map by talking to his computer. He says the agent started typing the option to include map boundaries before he finished asking. Jump to around 3:45 for the map walkthrough.

  https://github.com/user-attachments/assets/9c217e80-8389-42b4-ba47-f8242056ccff

  <a href="https://x.com/kyle_e_walker/status/2132596051693723948">Read what Walker was saying when the code appeared</a>

  <details>
  <summary>Read Walker’s account of the extra save</summary>

  <p>Walker’s replies describe when the code appeared and say the agent saved the R script on its own.</p>

  <p><a href="https://x.com/kyle_e_walker/status/2132610272552739177">Read the follow-up</a></p>

  </details>

- <a id="case-adaptive-ai-interviews"></a><strong>AI interviews with follow-up questions</strong> · 2026-12-11 · <a href="https://x.com/AnthropicAI/status/2131077830750732795">@AnthropicAI</a><br>Anthropic asked Claude users what they wanted AI to leave alone. Claude could ask a different follow-up based on each answer. You can read 187,098 interviews that participants agreed to share.

  <img src="https://institute.anthropic.com/your-thoughts-on-ai/shared/link-preview-v3.png" alt="Illustrated cover for Anthropic’s Your Thoughts on AI study" width="448">

  <a href="https://www.anthropic.com/institute/your-thoughts-on-ai/explore/">Browse the public interviews</a>

  <details>
  <summary>Read how interviews were collected and analysed</summary>

  <p>Start with the same core questions and let the interviewer probe each person’s answers. Readers can inspect the interviews behind the findings. Participants volunteered from Claude’s user base, which limits what the results say about the wider public.</p>

  <p><a href="https://institute.anthropic.com/your-thoughts-on-ai/about/">Read the follow-up</a></p>

  </details>

- <a id="case-microscope-data-reconstruction"></a><strong>A 3D protein map from microscope footage</strong> · 2026-12-11 · <a href="https://x.com/OpenAI/status/2131129311134650805">@OpenAI</a><br>OpenAI and Ligo Biosciences report that an AI wrote its own analysis code and turned raw microscope recordings of a 20S proteasome into a 2.2 Å density map, matching the experts’ reported resolution in that run.

  <img src="https://images.ctfassets.net/kftzwdyauwt9/4I8M94UEHzVfttYAZ7ncyc/97431cc80bc7eda188d03ecb86101621/cryo-em-proteasome-workflow-desktop-light.png?w=1080&amp;fm=webp" alt="The published workflow shows raw microscopy images and the reconstructed 20S proteasome density map" width="448">

  <a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/#results">See the benchmark results</a>

  <details>
  <summary>See what the agent reconstructed and where it fell short</summary>

  <p>The agent used intermediate outputs to guide its analysis. The benchmark plot compares the final maps with expert references. Some are close to the reference while others miss by a wide margin. The authors report that early decisions sometimes degraded the result.</p>

  <p><a href="https://openai.com/index/reconstructing-molecular-structures-with-ai/">Read the follow-up</a></p>

  </details>

- <a id="case-paper-claim-verification"></a><strong>Cross-check a paper’s claims against its code</strong> · 2026-12-09 · <a href="https://x.com/CommunismHaruh1/status/2130687171107668111">@CommunismHaruh1</a><br>A paper says the model replays examples every ten training steps. The default configuration says every step. PaperDoctor puts the passage and the code side by side so the author can check the mismatch.

  <img src="https://paperdoctor.github.io/assets/interface.png" alt="PaperDoctor highlights the paper’s replay schedule next to the default config and a warning about a possible experiment override" width="448">

  <a href="https://paperdoctor.github.io/#interface">See the authors’ diagnostic report example</a>

  <details>
  <summary>Read the authors’ verification and rerun workflow</summary>

  <p>Kevin Qinghong Lin and colleagues show the paper passage, config and suggested edit side by side. A run-specific override could explain the difference, so the example is flagged as a warning. The workflow reserves experiment reruns for priority claims with the author’s approval.</p>

  <p><a href="https://github.com/QinghongLin/paperdoctor">Read the follow-up</a></p>

  </details>

- <a id="case-census-game-map"></a><strong>Turn the US economy into a Civilization map</strong> · 2026-11-26 · <a href="https://x.com/karpathy/status/2125779541952246039">@karpathy</a><br>GDP becomes gold. San Jose gets a Campus and Detroit becomes Motor City. Claude mapped data from 31 public sources onto a grid of hexagons you can explore.

  https://github.com/user-attachments/assets/b4501703-af6f-43c7-b902-aafefa78fb73

  <a href="https://karpathy.ai/usaciv/">Explore the US map</a>

  <p>The India version adds a time slider for comparing districts. · <a href="https://x.com/shankar_aca/status/2126262215124910522">@shankar_aca</a> · <a href="https://jupitex.ai/bharat/">Explore the India map</a></p>

- <a id="case-lidar-earthworks"></a><strong>Search for ancient earthworks beneath tree cover</strong> · 2026-11-26 · <a href="https://x.com/chrissotraidis/status/2125907797653209488">@chrissotraidis</a><br>Dighouse gives an agent cross-sections and public records to check its LiDAR finds. In the author’s blind test, it recovered 67 of 105 known features, often missing small, low mounds.

  https://github.com/user-attachments/assets/f8b5f4c7-20c2-447f-b83e-1262d0b7b838

  <a href="https://github.com/chrissotraidis/dighouse#benchmarks">See the survey workflow and blind tests</a>

- <a id="case-renaissance-letter"></a><strong>Read a coded letter from 1466</strong> · 2026-11-18 · <a href="https://x.com/fofrAI/status/2122745728359403942">@fofrAI</a><br>The viewer puts each symbol beside the original manuscript and the matching entry in the key.

  <img src="https://pbs.twimg.com/media/HXbAdqNX0AAy2sq.jpg?name=medium" alt="A word from the manuscript opened beside the historical key, with the matching symbols highlighted" width="448">

  <a href="https://www.fofr.ai/bianco-1466-cipher/inspect">Inspect the manuscript</a>

  <details>
  <summary>How to read a word against the key</summary>

  <p>The proposed reading covers 18 encrypted lines. Open a word to compare its symbols with the manuscript and the corresponding entries in the key.</p>

  <p><a href="https://x.com/fofrAI/status/2123097273618006072">Read the follow-up</a></p>

  </details>

## Software & evaluation

- <a id="case-pelican-playtest"></a><strong>25 AI playtesters in one game</strong> · 2026-12-19 · <a href="https://x.com/GoogleDeepMind/status/2134045838598893973">@GoogleDeepMind</a><br>Google assigned 25 AI playtesters different parts of the same 3D cycling game. One bug blurred the bike as soon as you switched to X-Ray mode. The demo shows the fix and three other bugs the agents found.

  <img src="https://i.ytimg.com/vi_webp/D_KMlyXzBtQ/maxresdefault.webp" alt="Google’s second fix shows the bike in X-Ray mode with the opening blur removed" width="660">

  <a href="https://www.youtube.com/watch?v=D_KMlyXzBtQ">Watch the playtests and four fixes</a>

  <details>
  <summary>Find Pelican Swarm QA in Google’s demos</summary>

  <p>Gemini Neon assigned the tests to Gemini Helium agents, sorted their reports and replayed the browser checks after fixing four bugs, according to Google. Try assigning each tester a different starting state and asking for the exact steps to replay after the fix.</p>

  <p><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/">Read the follow-up</a></p>

  </details>

- <a id="case-silent-teammates"></a><strong>Solo training vs. AI teamwork</strong> · 2026-12-18 · <a href="https://x.com/Thom_Wolf/status/2133692071576023145">@Thom_Wolf</a><br>Training on correct solo solutions raised math accuracy from 50.5% to 54.2% when agents worked alone. For agents working in fours, it fell from 69.8% to 60.6%. Nobody posted a message in 57.6% of those teams.

  <blockquote>Nearly 80% of Solo-SFT agents never posted a message, and over half of all teams completed their task without exchanging a single message.</blockquote>

  <a href="https://huggingface.co/blog/smolswarm">Compare the solo and team training runs</a>

  <details>
  <summary>Check which training examples pass the filter</summary>

  <p>The SmolSwarm researchers report 76% individual accuracy on AoPS Bench for agents working in fours after training on collaborative runs. To repeat the experiment, check which runs qualify. The published filter checks the individual answer and message board activity. It does not require a correct team answer, and reading the board can count.</p>

  <p><a href="https://github.com/huggingface/smol-swarm/blob/0777379572dbd3eda7d0545d2c8dfa2472e0db42/data/filter/clean_collab.py#L116-L147">Read the follow-up</a></p>

  </details>

- <a id="case-ancient-atlas-id-audit"></a><strong>Catch wrong map pins with a place-name check</strong> · 2026-12-11 · <a href="https://x.com/BenchStack/status/2131202616873099555">@BenchStack</a><br>A one-digit ID error put the city of Tyre at Tricomia. In the atlas maker’s audit, all 47 AI-suggested place IDs returned a successful API response, yet 14 pointed to the wrong place. Comparing the returned place names caught the mistakes.

  <img src="https://pbs.twimg.com/media/HZONdQGaMAAJdTY?format=jpg&amp;name=medium" alt="The author’s audit map shows mistaken AI-suggested locations and their corrected pins" width="448">

  <a href="https://mare-nostrum-atlas.pages.dev/?year=172CE&amp;place=Carnuntum">Open the atlas at Carnuntum in 172 CE</a>

  <details>
  <summary>See how the atlas accepts place names and dates</summary>

  <p>The public atlas now takes a place name and year from the AI and looks up the coordinates in its own gazetteer. Open the Carnuntum example to see the pin and its database record.</p>

  <p><a href="https://mare-nostrum-atlas.pages.dev/llms.txt">Read the follow-up</a></p>

  </details>

- <a id="case-scroll-animation-checkpoints"></a><strong>Test scroll animations on desktop and phone</strong> · 2026-12-09 · <a href="https://x.com/amananimates/status/2130557239794794876">@amananimates</a><br>One storefront plays a 481-frame film as you scroll. Scrolltide gives Claude a script that takes screenshots at five scroll positions on desktop and phone. Matching shots flag places where the animation may have stopped moving.

  https://github.com/user-attachments/assets/6640a391-6427-4320-bd63-5e97802c1f6d

  <a href="https://www.scrolltide.co/templates/naiade">Open the 481-frame storefront example</a>

  <details>
  <summary>Read the scroll checkpoint script</summary>

  <p>The script captures 0%, 25%, 50%, 75% and 100% scroll. It also checks for horizontal overflow and broken assets.</p>

  <p><a href="https://github.com/scrolltide/ai-studio-skill/blob/c8f31ea93ee21ffc1531f7acdcc9a76d9775f062/skills/scrolltide-ai-studio/scripts/scrollshot.mjs">Read the follow-up</a></p>

  </details>

- <a id="case-brick-builder"></a><strong>Design a LEGO flower market with Claude</strong> · 2026-12-05 · <a href="https://x.com/maxiujun/status/2128977075709390999">@maxiujun</a><br>Ma asked Claude Code to design a digital flower market using bricks from four copies of the same LEGO set. The preview shows the finished market next to the parts it uses.

  <img src="https://pbs.twimg.com/media/HXLzVFGaEAAcYxe?format=jpg&amp;name=medium" alt="BrickBench showing a flower market beside the parts used in the model" width="448">

  <a href="https://app.brickbench.app/">Try the brick editor</a>

  <details>
  <summary>See Claude edit Garden cottage</summary>

  <p>Ma’s earlier build post identifies the set as Creative Flower Shop (42693) and reports about an hour of work. A separate Garden cottage demo shows Claude using the user’s selection and camera view before and after repainting 23 roof bricks. The placement tool reports why a brick won’t fit.</p>

  <p><a href="https://brickbench.app/agents/">Read the follow-up</a></p>

  <p><a href="https://x.com/maxiujun/status/2122027197066285526">See the source of this image</a></p>

  </details>

- <a id="case-racing-by-feedback"></a><strong>A 15-level racing game in 492 KiB</strong> · 2026-11-30 · <a href="https://x.com/Benjaminsen/status/2127404688232550591">@Benjaminsen</a><br>Six cars, 15 levels and a soundtrack fit under the 1 MB cap. Claude generated the 3D models and music in code, and Benjaminsen says he gave it 443 comments along the way.

  https://github.com/user-attachments/assets/a11c2a5b-bcb7-4701-9ff5-42019f5268f2

  <a href="https://compo.tv/w/fast-fable?theater">Play Fast &amp; Fable</a>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>flesh it out to a full racing game with all the features still staying below the 1mb limit of compo.tv</blockquote>

  <p>The compressed download is 503,844 bytes.</p>

  <p><a href="https://x.com/Benjaminsen/status/2127404691327696925">Feedback, token counts and game size</a></p>

  </details>

- <a id="case-three-cities"></a><strong>Preview bridge placement in Cities: Skylines</strong> · 2026-11-29 · <a href="https://x.com/radshaan/status/2126737836208693490">@radshaan</a><br>Three AI agents started with the same coastline. A coordinate grid let them see where a bridge would land before placing it.

  https://github.com/user-attachments/assets/53252265-9e52-47db-8d00-da4918f27173

  <a href="https://ishanr.ai/writing/cities-skylines-ai/">See the bridge preview and how the agents used it</a>

## Everyday life

- <a id="case-desk-typing-vietnamese"></a><strong>Vietnamese typed on a bare table</strong> · 2026-12-17 · <a href="https://x.com/tdinh_me/status/2133458888548925917">@tdinh_me</a><br>Tony Dinh tapped his fingers on a bare table. The model identified Vietnamese typed in Telex on a Dvorak layout and produced two paragraphs with accents. Dinh said it matched what he typed.

  https://github.com/user-attachments/assets/5b4da152-91cf-4d6a-8364-662cf4f248ae

  <a href="https://pbs.twimg.com/media/HZuRU5HaoAArdEb?format=jpg&amp;name=large">Read the model’s Vietnamese output</a>

  <details>
  <summary>Watch the short input clip</summary>

  <p>Dinh says he switched languages without telling the model and mistyped several keys. The screenshot shows 16 minutes and 11 seconds of work in an ongoing chat. He reports a perfect match. We could not check it against a transcript made before the test.</p>

  <p><a href="https://x.com/tdinh_me/status/2133447306611700168">Read the follow-up</a></p>

  </details>

- <a id="case-desk-glare"></a><strong>Simulate desk glare before adjusting the blinds</strong> · 2026-12-13 · <a href="https://x.com/_hansonw/status/2131932917278654816">@_hansonw</a><br>Lowering the blind 37 cm kept the sun out of Hanson Wen’s eyes and off his screens in the simulation. Shading the whole desk took 133 cm. Watch for the desk to get tidy in his video. That’s where the simulation takes over.

  https://github.com/user-attachments/assets/a2959136-47ca-4018-8e4a-dc915211f09d

  <a href="https://x.com/_hansonw/status/2131932920793403749">Compare the two blind heights</a>

  <details>
  <summary>Why could the blind go back up at noon?</summary>

  <p>The photo and simulation both show a thin stripe of light beside the desk leg. Wen also tested a gap between windows across the street. When he filled it with glass in the simulation, a 40-minute break from glare around noon disappeared.</p>

  <p><a href="https://x.com/_hansonw/status/2131932922471207216">Read the follow-up</a></p>

  </details>

- <a id="case-sheep-gate"></a><strong>Claude feeds sheep and runs the gate</strong> · 2026-11-20 · <a href="https://x.com/tlrobinson/status/2123594585503068273">@tlrobinson</a><br>Four sheep are inside. Claude closes the gate, then checks the camera again to see if all four stayed put. The owner says it tries again if a sheep slips out.

  <img src="https://pbs.twimg.com/media/HXiFUWLa4AALoS-.jpg?name=medium" alt="The owner’s camera log showing sheep at the enclosure and Claude’s checks on the gate" width="300">

  <details>
  <summary>What happens when a sheep walks back out</summary>

  <p>Claude could watch the enclosure camera, dispense feed and operate the gate. The follow-up describes a sheep slipping outside as the gate was closing.</p>

  <p><a href="https://x.com/tlrobinson/status/2123680194305352188">Read the follow-up</a></p>

  </details>

## Contribute

Seen an experiment that made you think, “I could use AI for that”? [Share the case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Link the author’s X post from the past two weeks. Show the new use or workflow with a demo, a comparison, or a specific failure. For a rerun, link the entry and show what changed. Cases stay listed for three months from the original post.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
