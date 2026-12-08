# Awesome Insane Prompts

**Find a new way to use AI.** See what people tried and how it turned out, with demos and original posts.

<a href="#case-brick-builder"><img src="https://pbs.twimg.com/media/HXLzVFGaEAAcYxe?format=jpg&amp;name=medium" alt="BrickBench showing a flower market beside the parts used in the model" width="192" align="right"></a>

- <a href="#case-brick-builder">Build a LEGO flower market in a Claude-made editor</a>
- <a href="#case-paper-sentence-mining">Turn a book photo into a vocabulary card</a>
- <a href="#case-sheep-gate">Give Claude the night shift at a sheep pen</a>

**[Browse all cases](#cases)** · [Creative work](#creative-work) · [Learning & teaching](#learning--teaching) · [Product & knowledge work](#product--knowledge-work) · [Software & evaluation](#software--evaluation) · [Everyday life](#everyday-life)

<a id="cases"></a>

## Creative work

- <a id="case-creature-geometry-spec"></a><strong>Turn a reference creature into a spec for a moving 3D model</strong> · 2026-12-06 · <a href="https://x.com/MinLiBuilds/status/2129599511073116492">@MinLiBuilds</a><br>Li had Claude break a jellyfish reference video into geometry rules for a pulsing bell, ruffles and branching tentacles. Two models turned the shared spec into visibly different Three.js animations.

  https://github.com/user-attachments/assets/731eb706-fa39-4729-9a57-5c044786577a

  <details>
  <summary>Read the geometry and animation spec</summary>

  <p>The published spec attaches details to coordinates on one moving surface so they can follow the bell as it contracts. The video shows a dark, dotted bell with thin dangling strands on one side and a translucent bell with broad ruffles on the other. The runs shown used different model setups.</p>

  <p><a href="https://x.com/MinLiBuilds/status/2129966661851824261">Read the follow-up</a></p>

  </details>

- <a id="case-style-json"></a><strong>Carry an image style to a new subject with a written spec</strong> · 2026-12-06 · <a href="https://x.com/kajaykumarr_/status/2129497321083974062">@kajaykumarr_</a><br>In AKR’s 48-image Seedream 5.5 test, the JSON style spec passed 12/12 on the author’s rubric. The reference image passed 9/12, combining the two passed 11/12, and a one-line description passed 0/12.

  <a href="https://x.com/kajaykumarr_/status/2129497321083974062/photo/1"><img src="https://pbs.twimg.com/media/HY1-dd0akAAI75A?format=jpg&amp;name=medium" alt="A halftone temple reference and a generated lighthouse beside the pass counts for four methods" width="448"></a>

  <a href="https://x.com/kajaykumarr_/status/2129498219315143079">See the four prompts and one full comparison grid</a>

  <details>
  <summary>See the style extraction tip that prompted the test</summary>

  <p>The spec gave the model a palette, layout rules and features to preserve or avoid. AKR reports shuffling the outputs and grading them without labels using rules set in advance. The test covered two styles on one model. It also changed the amount of detail in the instructions, leaving the effect of JSON syntax itself unmeasured.</p>

  <p><a href="https://x.com/EXM7777/status/2127039133256478962">Read the follow-up</a></p>

  </details>

- <a id="case-video-edit-by-example"></a><strong>Cut a talking-head video using one reference clip</strong> · 2026-12-01 · <a href="https://x.com/leaf_sanren/status/2127723096878748133">@leaf_sanren</a><br>Gemini matched the reference’s rhythm. In its own cut, it spotted a stamp covering the speaker’s eyes and moved it.

  https://github.com/user-attachments/assets/b16a6720-bbd6-41f5-8c4b-dbbe9f8f61e8

- <a id="case-game-map-palette"></a><strong>Redraw your city in the colors of GTA VI</strong> · 2026-11-29 · <a href="https://x.com/juliusgehrig/status/2127043937592611280">@juliusgehrig</a><br>Gehrig asked Claude to sample a game map screenshot and apply its colors to OpenStreetMap data. His chart assigns 13 colors to features such as streets, rooftops and deep water.

  <a href="https://x.com/juliusgehrig/status/2127043937592611280/photo/1"><img src="https://pbs.twimg.com/media/HYTHLqSW4AAFFEA?format=jpg&amp;name=900x900" alt="A map of central Berlin with turquoise water, green parks and blue rooftops" width="448"></a>

  <a href="https://x.com/juliusgehrig/status/2127072265699262902/photo/1">See the 13 colors and their hex codes</a>

  <p>A second mapmaker took the idea to Vancouver. · <a href="https://x.com/tokifyi/status/2127953577507529040">@tokifyi</a> · <a href="https://x.com/tokifyi/status/2127953239836626977">See Vancouver</a></p>

- <a id="case-peach-blossom-film"></a><strong>Make a 4K short film entirely in code</strong> · 2026-11-21 · <a href="https://x.com/abdussamad22940/status/2124081138432131161">@abdussamad22940</a><br>Claude built the Blender scenes in Python from scratch. The director chose the shots, lighting and color.

  https://github.com/user-attachments/assets/b3251b0a-bdd5-4279-a713-f6ac2800a88a

  <details>
  <summary>How the shots were directed</summary>

  <p>Claude wrote Python to build the sets in Blender. The director chose the framing, color and lighting for this adaptation of The Peach Blossom Spring.</p>

  <p><a href="https://x.com/abdussamad22940/status/2124081895663399413">Read the follow-up</a></p>

  </details>

- <a id="case-rainy-ramen"></a><strong>Turn one drawing of a ramen stall into a scene you can touch</strong> · 2026-11-20 · <a href="https://x.com/ai_for_success/status/2123467103110078747">@ai_for_success</a><br>Gemini split the drawing into depth layers and used masks to keep the rain outside.

  https://github.com/user-attachments/assets/2606b325-29a9-4c4c-b29d-da1ba80e90ed

  <a href="https://ashutoshai.com/showcase/d/shinya-ramen">Try the scene</a>

- <a id="case-watercolor-tree"></a><strong>Ask Claude to paint an autumn tree overnight</strong> · 2026-11-07 · <a href="https://x.com/dhvanil/status/2118756173721575767">@dhvanil</a><br>The builder says Claude mixed the shades it was missing, then photographed the palette to check them.

  https://github.com/user-attachments/assets/f5ca6b1d-5493-4451-843c-82d93a7e64fd

## Learning & teaching

- <a id="case-classroom-feedback"></a><strong>Turn a classroom quiz into an EEG experiment</strong> · 2026-12-02 · <a href="https://x.com/gdrpaul/status/2127824193475797355">@gdrpaul</a><br>Claude Code synced the feedback screen to the EEG clock. The traces shown here are from one student judging real and AI-generated photos.

  <a href="https://x.com/gdrpaul/status/2127824209812611525/photo/1"><img src="https://pbs.twimg.com/media/HYeMFNAbsAABEBk?format=jpg&amp;name=medium" alt="EEG traces for correct and wrong feedback at FCz and Cz. Yellow marks 250–350 milliseconds after feedback appeared." width="448"></a>

  <a href="https://hsmu-quiz.vercel.app/chicken">Play the first task, a game of chicken (Korean)</a>

  <details>
  <summary>How the two tasks differed</summary>

  <p>The professor says Claude Code built both tasks and marked events on the EEG clock. The driving game produced just one crash in 20 rounds. In a separate photo quiz, the student guessed whether each image was real or AI-generated. The graph groups trials by the feedback the student saw at time zero. This was one session with one student. Confidence and response time also differed between groups.</p>

  <p><a href="https://x.com/gdrpaul/status/2127824225323086085">Read the follow-up</a></p>

  </details>

- <a id="case-push-up-cutaway"></a><strong>Drag through a push-up to see how your elbow moves</strong> · 2026-11-30 · <a href="https://x.com/Nyxera0x/status/2127409127081087229">@Nyxera0x</a><br>The first image put a kneecap in the elbow. A reference image fixed it before the author animated the two poses.

  https://github.com/user-attachments/assets/52fadda7-bec5-4940-88fc-2b339e8a01a2

  <a href="https://nyxera-anatomy.vercel.app/push-up">Try the elbow slider</a>

  <p>The same slider works for a hand. Drag it to close the fingers into a fist. · <a href="https://x.com/elvar_official/status/2127473573359186220">@elvar_official</a> · <a href="https://video.twimg.com/amplify_video/2127472469942419456/vid/avc1/720x900/psVlGccaxWr3ZhZR.mp4?tag=29">▶ Hand demo (0:30)</a></p>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>The forearm stays still. The elbow smoothly straightens, the triceps contracts and bulges, then the elbow bends back.</blockquote>

  <p>The first drawing had a kneecap where the elbow belonged. A reference image corrected the anatomy, and editing a second pose from the first kept the arm consistent through the movement.</p>

  <p><a href="https://x.com/Nyxera0x/article/2127409127081087229/media/2127405116701466624">Compare the first drawing with the corrected elbow</a></p>

  </details>

- <a id="case-paper-sentence-mining"></a><strong>Mine vocabulary from a paper book without losing the sentence</strong> · 2026-11-24 · <a href="https://x.com/loomnoo/status/2125115911166148776">@loomnoo</a><br>A Claude-built phone prototype turns a photographed Japanese page into a vocabulary card with the word, the sentence it came from and a crop of the page.

  <a href="https://x.com/loomnoo/status/2125115911166148776/photo/2"><img src="https://pbs.twimg.com/media/HX3s01NXMAAV_-y?format=jpg&amp;name=medium" alt="A saved vocabulary card containing a photo crop, a Japanese sentence and a definition" width="288"></a>

  <a href="https://x.com/loomnoo/status/2125115911166148776/photo/1">See the photographed page and lookup</a>

  <details>
  <summary>See what broke with furigana</summary>

  <p>The screenshots show the selection on a vertical Japanese page, the saved card and a TSV export button. The author later found that furigana broke sentence formatting. The saved card was still marked as pending Anki import.</p>

  <p><a href="https://x.com/loomnoo/status/2125123433671647583">Read the follow-up</a></p>

  </details>

- <a id="case-black-hole-ring"></a><strong>Make a black-hole visualization you can check against telescope data</strong> · 2026-11-19 · <a href="https://x.com/SidraMiconi/status/2123098987817497062">@SidraMiconi</a><br>The visualization separates the telescope’s measured ring from simulated features such as the disk’s colors.

  https://github.com/user-attachments/assets/baf61de7-8144-4bec-8ab3-6dd87f8b8acb

- <a id="case-pop-up-poems"></a><strong>Make a pop-up book out of four Chinese poems</strong> · 2026-11-17 · <a href="https://x.com/lxfater/status/2122615741568733237">@lxfater</a><br>To get the folds right, the author had Qwen record its page turns and compare them with examples.

  https://github.com/user-attachments/assets/4c1f8e71-3586-47e4-acb7-5baf9c5a72c2

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>去网上参考一些项目，读代码、学原理，再录视频对照着改，做到至少有别人八分顺畅为止。</blockquote>

  <p>Getting the mountains and rivers to fold back into the page took the most work. Qwen was asked to record each page turn and compare it with examples. Tap a finished scene to hear the poem as its words light up.</p>

  </details>

## Product & knowledge work

- <a id="case-census-game-map"></a><strong>Turn the US economy into a Civilization map</strong> · 2026-11-26 · <a href="https://x.com/karpathy/status/2125779541952246039">@karpathy</a><br>Gold represents GDP, and each city’s districts reflect the industries that are actually there.

  https://github.com/user-attachments/assets/b4501703-af6f-43c7-b902-aafefa78fb73

  <a href="https://karpathy.ai/usaciv/">Explore the US map</a>

  <p>The India version adds a time slider for comparing districts. · <a href="https://x.com/shankar_aca/status/2126262215124910522">@shankar_aca</a> · <a href="https://jupitex.ai/bharat/">Explore the India map</a></p>

- <a id="case-lidar-earthworks"></a><strong>Search for ancient earthworks beneath tree cover</strong> · 2026-11-26 · <a href="https://x.com/chrissotraidis/status/2125907797653209488">@chrissotraidis</a><br>In the author’s blind tests, the AI found 67 of 105 known features. Small, low mounds were easy to miss.

  https://github.com/user-attachments/assets/f8b5f4c7-20c2-447f-b83e-1262d0b7b838

- <a id="case-cross-model-memory-audit"></a><strong>Have Gemini audit contradictions in Claude’s memory</strong> · 2026-11-25 · <a href="https://x.com/kebura_P/status/2125583448651997387">@kebura_P</a><br>Kajiyama reports that a Gemini audit of 167 Claude memory files found a CSS rule that recommended the same setting a project had already banned after a Chrome black-screen bug.

  <blockquote>Project側で決めた最新方針を、通常側の古い記憶が上書きする状態。</blockquote>

  <a href="https://www.icloud.com/shortcuts/e0f4a39926ff4a33891de188a63c0bdf">See the iPhone Shortcut that merges Markdown files</a>

- <a id="case-renaissance-letter"></a><strong>Read a 1466 letter using a cipher key Gemini found in the archives</strong> · 2026-11-18 · <a href="https://x.com/fofrAI/status/2122745728359403942">@fofrAI</a><br>The viewer puts each symbol beside the original manuscript and the matching entry in the key.

  <a href="https://www.fofr.ai/bianco-1466-cipher/inspect"><img src="https://pbs.twimg.com/media/HXbAdqNX0AAy2sq.jpg?name=medium" alt="A word from the manuscript opened beside the historical key, with the matching symbols highlighted" width="448"></a>

  <details>
  <summary>How to read a word against the key</summary>

  <p>The proposed reading covers 18 encrypted lines. Open a word to compare its symbols with the manuscript and the corresponding entries in the key.</p>

  <p><a href="https://x.com/fofrAI/status/2123097273618006072">Read the follow-up</a></p>

  </details>

## Software & evaluation

- <a id="case-preview-scenarios"></a><strong>Use the same app scenario in Xcode Canvas and Swift Testing</strong> · 2026-12-07 · <a href="https://x.com/LeviLeiDev/status/2129718843320774709">@LeviLeiDev</a><br>Lei had an agent create isolated fixtures for 40 app scenarios. A screenshot exposed a rendering bug, and running the same scenarios as tests exposed a keyboard focus regression in the fix.

  <a href="https://levi-blog.pages.dev/images/structured-previews-scenario-passed.png"><img src="https://levi-blog.pages.dev/images/structured-previews-scenario-passed.png" alt="A live editor preview beside a panel reporting five passing assertions" width="448"></a>

  <a href="https://levi-blog.pages.dev/blog/structured-previews-unit-tests-en/">See the Swift code and preview layouts</a>

- <a id="case-brick-builder"></a><strong>Have Claude write a 3D brick editor, then build with it</strong> · 2026-12-05 · <a href="https://x.com/maxiujun/status/2128977075709390999">@maxiujun</a><br>Ma says he gave Claude Code its own brick editor and asked it to design a digital flower market from four copies of the same LEGO set. The pictured model is the result he shared.

  <a href="https://x.com/maxiujun/status/2122027197066285526"><img src="https://pbs.twimg.com/media/HXLzVFGaEAAcYxe?format=jpg&amp;name=medium" alt="BrickBench showing a flower market beside the parts used in the model" width="448"></a>

  <a href="https://app.brickbench.app/">Try the brick editor</a>

  <details>
  <summary>See Claude edit Garden cottage</summary>

  <p>Ma’s earlier build post identifies the set as Creative Flower Shop (42693) and reports about an hour of work. A separate Garden cottage demo shows Claude using the user’s selection and camera view before and after repainting 23 roof bricks. The placement tool reports why a brick won’t fit.</p>

  <p><a href="https://brickbench.app/agents/">Read the follow-up</a></p>

  </details>

- <a id="case-racing-by-feedback"></a><strong>Fit a 15-level racing game into a single 492 KiB file</strong> · 2026-11-30 · <a href="https://x.com/Benjaminsen/status/2127404688232550591">@Benjaminsen</a><br>The brief capped the game at 1 MB. Claude generated the 3D models and music in code.

  https://github.com/user-attachments/assets/a11c2a5b-bcb7-4701-9ff5-42019f5268f2

  <a href="https://compo.tv/w/fast-fable?theater">Play Fast &amp; Fable</a>

  <details>
  <summary>Prompt excerpt</summary>

  <blockquote>flesh it out to a full racing game with all the features still staying below the 1mb limit of compo.tv</blockquote>

  <p>Benjaminsen describes giving Claude 443 comments as the demo grew. The finished game has six cars and 15 levels, with procedurally generated models and music. The compressed download is 503,844 bytes.</p>

  <p><a href="https://x.com/Benjaminsen/status/2127404691327696925">Feedback, token counts and game size</a></p>

  </details>

- <a id="case-three-cities"></a><strong>Show an AI where a bridge will land before it builds it</strong> · 2026-11-29 · <a href="https://x.com/radshaan/status/2126737836208693490">@radshaan</a><br>A coordinate grid on the city map let agents preview bridges before building them.

  https://github.com/user-attachments/assets/53252265-9e52-47db-8d00-da4918f27173

  <a href="https://ishanr.ai/writing/cities-skylines-ai/">See the bridge preview and how the agents used it</a>

- <a id="case-robot-fixture"></a><strong>Give Claude a factory assembly job and a robot arm</strong> · 2026-11-15 · <a href="https://x.com/DrJoyee/status/2121802576572420351">@DrJoyee</a><br>The team says Claude wrote the arm’s program without a task demonstration. The video shows it plugging in the connector and closing the lid.

  https://github.com/user-attachments/assets/4e1ab2cd-b6e2-4c56-8671-5e7eb6695254

## Everyday life

- <a id="case-sheep-gate"></a><strong>Give Claude the night shift at the sheep pen</strong> · 2026-11-20 · <a href="https://x.com/tlrobinson/status/2123594585503068273">@tlrobinson</a><br>Claude watches the camera, dispenses feed and operates the gate. The owner says it tries again when a sheep slips back out.

  <a href="https://x.com/tlrobinson/status/2123594585503068273/photo/1"><img src="https://pbs.twimg.com/media/HXiFUWLa4AALoS-.jpg?name=medium" alt="The owner’s camera log showing sheep at the enclosure and Claude’s checks on the gate" width="240"></a>

  <details>
  <summary>What happens when a sheep walks back out</summary>

  <p>Claude could watch the enclosure camera, dispense feed and operate the gate. The follow-up describes a sheep slipping outside as the gate was closing.</p>

  <p><a href="https://x.com/tlrobinson/status/2123680194305352188">Read the follow-up</a></p>

  </details>

## Contribute

Seen an experiment that made you think, “I could use AI for that”? [Share the case](https://github.com/wzhang35/awesome-insane-prompts/issues/new?template=case.yml). Link the author’s X post from the past two weeks and show what worked or broke. For a rerun, link the entry and show what changed. Cases stay listed for three months from the original post.

[Suggest a correction](https://github.com/wzhang35/awesome-insane-prompts/issues/new) · [Case data](data/cases.json)
