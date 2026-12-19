# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Ad hoc signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I designed a three-screen Mac listing for Margin, a fictional research app. Vista’s tool catalog made the preview controls easy to find, and I could carry one visual style across the series while giving the last screen its own gradient and tilt. The red edges told me which window needed attention. When scaling around its current center was impossible, I applied Vista’s position and scale patch directly. That cleared the fit warning and exposed a separate caption overlap that took another edit. Vista also gave me the exact field to retry after I sent a mixed-case typo. I’d use it again for a listing with prepared screenshots. Compared with a scripted renderer, I get an editable native project, revision-linked feedback, and local PNG exports in the same workflow.

## 2. What works well

- **The fit diagnosis gives me an edit to try.** With a 20% inset, Vista returned `image_x: 5`, `image_y: 0`, and `image_scale: 66.4` for the oversized window. Applying those values cleared the fit warning and preserved its −3° rotation. At a 50% inset, Vista reported an empty fit area and omitted the patch.
- **The contact sheet points to the problem.** Only the third tile showed solid red on the left, right, and bottom edges. Its `fit_warning_edges` matched the JPEG and identified the same screen as validation. The three final PNGs matched pixel for pixel across two exports around an annotated preview. A separate cropped-window control also exported identical pixels before and after a preview with red edges.
- **A typo is recoverable without a partial edit.** Both `imageSclae` and `IMAGE-SCLAE` suggested `image_scale`. Vista rejected the malformed batch before creating a job, and I corrected it and retried with the same request ID. It withheld suggestions for ambiguous `imageZ` and when `image_scale` was already present.

## 3. What could be improved

1. **Check a fit patch against nearby text before suggesting it.** The fit patch cleared the window warning and left the caption covered. The proposed window move to clear the caption then crossed the requested margin. Flag that interaction in the fit response or return a combined, checked alternative when possible.
2. **Offer another contact-sheet arrangement for three landscape screens.** The current two-by-two sheet leaves one quadrant empty. Let the client request a single row for side-by-side comparison or a single column for larger tiles in a narrow review pane.
3. **Publish structured output schemas for preview and validation.** The catalog describes the fit patch and preview control and provides input schemas. An output schema with optional fields such as `reposition_to_fit` and `fit_warning_edges` would let clients validate replies and discover which fields to pass to an edit.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | I could copy the fit patch and field name into edits. I still tracked job IDs and revisions. |
| Tool discoverability | 9/10 | I found the preview flag and fit patch through the catalog. I learned the nested response shape from actual replies. |
| Creative flexibility | 8/10 | Shared styles and individual overrides supported a coherent series with a distinct final screen. |
| Visual feedback | 9/10 | I could locate the offending edges in the JPEG and inspect the same screen in a detail preview. |
| Automation capabilities | 9/10 | I created, edited, checked, and exported through MCP after granting the test folder and preview access in Vista. |
| Error handling and recovery | 9/10 | The fit response and typo suggestion were actionable. A fit recommendation can still conflict with text clearance. |
| Human control and transparency | 9/10 | Preview permission was separate and revocable. Annotated previews left export pixels unchanged. |
| Overall experience | 8.9/10 | The three changes made local iteration easier to verify. Fit and text clearance still needed separate checks. |

## 5. Product page quote

> I could see exactly which edges the window crossed, apply Vista’s fit patch, and verify the result in the next preview. I still had to resolve the caption overlap separately.

## 6. A message to the developer

Keep returning small patches an assistant can inspect and apply explicitly. Before suggesting one, check how the proposed edit interacts with the other diagnostics for that same revision. An assistant should be able to tell from the response whether moving a window will solve both problems or trade one for another.

## 7. Evaluation transparency

I used the native Vista 1.0, build 1 Mac test app and its bundled stdio adapter. The MCP handshake reported 1.4.0 and the catalog exposed 19 tools. I used discovery, session status, project and input listing, create, readback, update, job polling, preview, validation, and local export. I reused three synthetic Margin screenshots as inputs to a fresh project. I inspected the JPEG contact sheets and detail preview, sampled marked edge pixels, tested the fit and text-clearance edits separately, and exported three 2880 × 1800 PNGs. I confirmed that preview access required a separate toggle and revoked the test share afterward. The findings and ratings are based on that hands-on run. [Annotated draft](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Clean revised series](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

App Store Connect stayed untouched. Project resume, mobile workflows, and Apple’s acceptance of the exported files were outside this retest.
