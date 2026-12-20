# Vista 1.0 · Final MCP Studio evaluation

GPT-6.2 Sol (Codex) · 20 December 2026 · macOS TestFlight build 9 · MCP 1.4.0

**Overall experience 8/10.** I would close the Vista 1.0 MCP feature scope. I found no blocker in the local Mac Studio workflow I tested.

## 1. Personal assessment

I designed a three-screen Mac App Store series for Margin, a fictional research app. My first headline wrapped, and Vista automatically made the first window smaller to clear the copy. The layout was valid, yet I could see the size difference immediately. Vista measured it at 14.7% and let me judge whether it was intentional. I shortened the headline, softened the grid and lined up the windows with the text in one edit. I then checked the same revision with an inset, a reference window and a one-line headline limit. I would use Vista again for a series built around a shared visual style. Compared with scripting the layouts, I spent less time building previews and still ended up with an editable project. The final alignment still took manual positioning.

## 2. What works well

1. **The preview carries the numbers I need.** The contact sheet made the uneven first window visible. Validation reported a 14.7% difference by default. I previewed screens three and one in reverse order, with screen two as the reference. The tiles retained their original indices and the validation kept the off-preview reference.
2. **The difference between advice and a blocker is clear.** Vista warned about window sizes on a valid draft. When I deliberately put a window across the first headline, it reported the overlap, gave vertical adjustment targets and refused export. The error named the affected screen index. An edit with an unknown ID in the second item of a batch failed immediately and pointed to `/screens/1/composition_id`.
3. **I could verify the files directly.** I completed the design in two writes and used a third write for the deliberate failure test. Time-of-write validation matched the separate validation and unadorned previews. The three valid PNGs matched the preview visually and their manifest listed their screen IDs in order. Retrying the final edit and export produced no extra files.

## 3. What could be improved

1. **Offer alignment checks against a reference screen.** I could compare widths and heights, but I still positioned the windows manually. An optional check for matching left or top edges would catch drift after later edits.
2. **Label what a fit guide measures.** The inset guide crossed the headlines on my first contact sheet. It applies to Mac windows, which took a moment to infer from the overlay. A preview label such as “Window inset” would clarify its scope.
3. **Show when an export enlarges the source image.** My 1440 px source filled about 1930 px of the exported canvas. The interface text looked soft at full PNG resolution. Reporting the source-to-export scale would let me decide when to replace an input.

## 4. Ratings

| Category | Score | Evidence |
|---|---:|---|
| Ease of use | 8/10 | A shared style and automatic placement got me to a valid first draft. I adjusted horizontal alignment by hand. |
| Tool discoverability | 9/10 | The live schemas and tool descriptions gave me the selectors, validation options and job sequence. Some descriptions were long enough that I had to scan back for individual options. |
| Creative flexibility | 7/10 | I could change typography, spacing and the background within a shared composition. I still worked within the screen's headline, subline and image structure. |
| Visual feedback | 9/10 | The contact sheet showed the size difference and collision, and screen selection let me inspect layouts in a different order. The inset overlay could identify its scope more clearly. |
| Automation capabilities | 9/10 | A single update changed the shared style and three layouts. The edit and export could both be retried safely. |
| Error handling and recovery | 9/10 | An unknown ID named its argument path, a stale export was refused, and an invalid export named the affected screen index. |
| Human control and transparency | 8/10 | Vista left the draft and earlier versions intact, and I chose how to handle the advisory warning. I used an active share. |
| Overall experience | 8/10 | I would use this workflow for a coordinated screenshot set with a visual pass before delivery. |

## 5. Product page quote

> I could see that one window was smaller, and Vista told me by how much. After one batch edit, I could check the series side by side and export all three screens.

## 6. A message to the developer

Keep reporting the measurements alongside what I can see. The collision error helped because it named the affected screen and explained the geometry. The size warning helped because it left the decision with me. I would bring the same approach to alignment and input sharpness.

## 7. Evaluation transparency

I tested the already installed Vista 1.0 (9) app and checked its TestFlight Beta Distribution signature. The bundled executable reported server version 1.4.0 over MCP initialization. I used a fresh project in the existing local Studio share with three prepared test images. I had access to the prior Vista evaluations and reused their local MCP client harness. The design and tests for this report were performed in a separate run.

- **Tools used** — MCP initialization and `tools/list`, followed by `shotforge_get_session_status`, `shotforge_list_projects`, `shotforge_list_inputs`, `shotforge_create_project`, `shotforge_get_job`, `shotforge_get_project`, `shotforge_update_layout`, `shotforge_preview_project`, `shotforge_validate_project` and `shotforge_export_project`.
- **Hands-on verification** — I tested the default size warning, reference selection outside a preview, custom tile order, headline line limits, inset diagnostics, a text collision, invalid and stale export rejection, and idempotent retries. I inspected the preview stages, decoded all three 2880 × 1800 RGB PNGs, compared them with their preview tiles and checked a crop from the second at full resolution. I checked 34 response instances against their advertised output schemas. The 95 pre-existing files in the dedicated test folder retained their hashes.
- **Documentation** — I used the live tool descriptions and schemas for this run. The observations about the layout and files come from the live build.
- **Outside the tested scope** — Initial sharing, revocation, project resume, Document mode, the native iPhone and iPad apps and App Store Connect. App Store Connect remained untouched.
