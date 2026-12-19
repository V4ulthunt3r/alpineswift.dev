# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Ad-hoc-signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I made a three-screen Mac listing for Margin, a fictional research app. Vista’s first contact sheet exposed covered captions and a third window cut off on three sides. Validation reported 62.3% of that window as visible. I resized the window, adjusted the captions, and softened the background pattern. When I sent an invalid offset, Vista identified the second screen’s field and the exact allowed range. The retry hint was less complete. The same preview stayed busy after 500 milliseconds because a native picker still needed attention. I’d use Vista again for a series with prepared screenshots. Compared with a scripted renderer, I get editable native snapshots and a preview tied to the same revision as validation. The workflow still asks me to manage revisions, jobs, and handoffs.

## 2. What works well

- **An error points to the exact edit.** I sent `image_y: 40.1` for the second screen of a batch. Vista returned `/screens/1/image_y` and the inclusive range of −40 to 40. The entire batch was rejected before a job or revision was created. I corrected the edit and reused the request ID.
- **Cropping is measurable and advisory.** Vista reported the left, right, and bottom edges cropped on the third screenshot, with 62.3% of the window visible. The warning cleared after I resized and repositioned it. A separate intentionally cropped fixture reported 46% visible, passed validation, and exported successfully.
- **Busy replies give a retry interval.** With a native project picker waiting for selection, a preview returned `retry_after_ms: 500`. It was still busy after that interval. Closing the picker let the same preview succeed on the same revision.

## 3. What could be improved

1. **Distinguish waiting for a person from background work.** For a busy reply caused by the picker, include an action such as `awaiting_selection` and the request ID when it can be shared. The retry interval alone could send a client into a polling loop.
2. **Offer an optional fit suggestion with crop warnings.** Report an editable scale that keeps the rotated window inside the canvas at its current position when feasible. I chose the smaller scale myself and checked it in the next preview.
3. **List accepted keys for unknown nested properties.** A misspelled field identified `/screens/0`. Add the supported keys for that object so a client can repair the edit locally without echoing the submitted key.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | A rejected edit was easy to locate and correct. Jobs and revisions still needed tracking. |
| Tool discoverability | 9/10 | The catalog described crop warnings and retry timing, and session status identified sharing and preview access. |
| Creative flexibility | 8/10 | A shared style kept the series consistent. Per-screen layout changes and a separate gradient worked on the last image. |
| Visual feedback | 9/10 | The contact sheet and detail render made the crop legible, and both reported the same warning as validation. |
| Automation capabilities | 9/10 | I completed the design-to-export workflow through MCP with native permission steps for preview and resume. |
| Error handling and recovery | 8/10 | The range error was precise. The busy response gave a delay, while the separate job response supplied the reason to wait for a person. |
| Human control and transparency | 9/10 | Crop advice allowed a deliberate close-up, and the picker left the selected source package unchanged. |
| Overall experience | 8.5/10 | The new data made local decisions easier to verify, with a few recovery steps still requiring context. |

## 5. Product page quote

> Vista told me exactly which screen offset was invalid and how much of a window was visible. I corrected both and checked the three screenshots before exporting.

## 6. A message to the developer

Keep recovery data close to the failed operation. A field path and the allowed range let me repair a batch in one step. Apply the same idea to busy states by telling the client when it can retry and when a person needs to act. Preserve the room to make a deliberate crop and show it in the preview.

## 7. Evaluation transparency

I used the native Vista 1.0, build 1 test app and bundled stdio adapter. The MCP server reported 1.4.0 and exposed 19 tools. I used discovery, session status, project and input listing, create, readback, layout update, job polling, preview, validate, local export, and resume. I built a fresh project using three synthetic Margin screenshots from the earlier fixture. I inspected the contact sheets and detail renders, decoded three final Mac PNGs at 2880 × 1800, and separately exported the deliberately cropped fixture. In an empty Studio session I resumed the final project through the native picker, saved a small edit as a new snapshot, and checked that the original file hashes matched. [First contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Revised contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

App Store Connect coverage was limited to the tool catalog, MCP documentation, and local permission status. App Store Connect stayed untouched. Apple’s acceptance of the exports, live account behavior, and the iPhone and iPad workflows remain unverified in this evaluation.
