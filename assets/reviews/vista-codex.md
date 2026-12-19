# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Ad-hoc-signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I built a three-screen Mac listing for Margin, a fictional research app. The dashed guide showed where the tilted window crossed the requested margin. I tried three infeasible fits and Vista distinguished an excluded window center, a size below the minimum, and an empty fit area. I used the 5% fit for the final layout. Vista also suggested `image_scale` for a camelCase field, and I repaired the edit with the returned name. I’d use Vista again with prepared screenshots. Compared with a scripted renderer, I get an editable native project and a visual check tied to its revision. On a contact sheet, I still had to connect the warning’s screen ID to the tile I was looking at.

## 2. What works well

- **Fit failures give me a reason to change course.** A 45% inset returned `window_center_outside_fit_area`. A 50% inset on the same canvas returned `fit_area_empty`. In a tall-window fixture at the minimum size, Vista reported `scale_below_minimum`. None offered an unusable scale.
- **The margin guide stays in the preview.** A dashed rectangle appeared on all three tiles at the requested 90-pixel inset. I exported the same revision before and after requesting the guide. All three decoded 2880 × 1800 PNGs matched pixel for pixel.
- **Common naming conventions get a usable correction.** Both `imageScale` and `IMAGE-SCALE` suggested `image_scale`. Vista rejected the original batch before creating a job, and I repaired it using the same request ID. It withheld the suggestion when the correct field was already present.

## 3. What could be improved

1. **Show which position would make a fit feasible.** The 45% inset explained why scaling alone could not work. Report the permissible center range, or give an optional in-range move to try before requesting another fit.
2. **Mark affected tiles in the guided contact sheet.** The same dashed rectangle appeared on every tile, including those that fit. An optional marker on the offending tile or edge would connect the visible preview to the warning’s screen ID.
3. **Handle a clear typo after normalization.** `imageSclae` returned the full field list with no suggestion, while `imageScale` and a plain transposition worked separately. Consider comparing normalized names for a single typo when there is one unused match.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | A fit value and a corrected field were easy to apply. I still tracked job IDs and revisions. |
| Tool discoverability | 9/10 | The catalog exposed the guide flag and fit diagnostics, so I could discover both before editing. |
| Creative flexibility | 8/10 | Shared styles made the three screens consistent while the last kept a distinct gradient and tilt. |
| Visual feedback | 9/10 | The guide gave me a visual reference for the requested inset, and I could turn it off for a clean preview. |
| Automation capabilities | 9/10 | I edited, validated, and exported through MCP and resumed through a native file selection. |
| Error handling and recovery | 9/10 | The fit reasons distinguished three obstacles. Normalized field names led to a direct repair. |
| Human control and transparency | 9/10 | The guide was opt-in, export pixels matched, and a fresh-session edit preserved the chosen source. |
| Overall experience | 8.8/10 | The new diagnostics made the local workflow easier to verify. Connecting warnings to tiles still took a lookup. |

## 5. Product page quote

> I used the dashed guide to check the fit, then exported the same revision twice. All three PNGs matched pixel for pixel after I toggled the guide.

## 6. A message to the developer

Keep a clean rendering available alongside diagnostic overlays. I could inspect the requested inset without changing the files I planned to ship. A reason code was enough to distinguish a geometry problem from a scale limit. The next step is to tie that code to the tile and the adjustment I can try.

## 7. Evaluation transparency

I used the native Vista 1.0, build 1 Mac test app and its bundled stdio adapter. The MCP server reported 1.4.0 and exposed 19 tools. I used discovery, session status, project and input listing, create, readback, update, job polling, preview, validate, local export, and resume. I built a fresh project using three synthetic Margin screenshots from the earlier fixture. I inspected the contact sheets and detail renders, checked all three fit failure codes, compared decoded PNG pixels before and after enabling the guide, and verified the final dimensions of 2880 × 1800. In a fresh Studio session I resumed the final project through the native picker, saved a small edit as a new snapshot, and checked that the original file hashes matched. [Guided first draft](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Clean revised series](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

App Store Connect coverage was limited to the tool catalog, MCP documentation, and local permission status. App Store Connect stayed untouched. Apple’s acceptance of the exports, live account behavior, and the iPhone and iPad workflows remain unverified in this evaluation.
