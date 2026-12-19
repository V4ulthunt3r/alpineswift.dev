# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Ad-hoc-signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I built a fresh three-screen Mac listing for Margin, a fictional research app. Vista’s first contact sheet exposed covered captions and a tilted window spilling off the canvas. I asked for a 5% inset, applied the returned 73% scale, and verified the result with the window in its original position. I recovered a misspelled field from the error and found the native picker in session status before attempting a preview. I still had to interpret the margin from numbers, and an impossible fit gave me no reason code. I’d use Vista again with prepared screenshots. Compared with a scripted renderer, I get an editable native project and a visual check tied to its revision, while keeping the final layout edits under my control.

## 2. What works well

- **Session status surfaced the picker proactively.** I opened the picker from Vista. Before attempting a preview, I read `awaiting_selection: true`, the job ID, and the next action. I used that ID to check progress. Cancelling cleared the status, and the same preview then succeeded on the original revision.
- **A typo came with a usable correction.** On the second screen, `image_sclae` returned `suggested_field: image_scale` and the allowed fields. Vista rejected the batch before creating a job. I applied the suggestion and reused the request ID. The ambiguous `image_z` returned the field list alone.
- **The requested margin changed the recommendation.** At the same position and 3° tilt, Vista suggested 84.1% scale with no margin and 73% for a 5% inset, equivalent to 90 pixels per edge. Applying 73% cleared the warning at 5%. A stricter 7% check then produced a margin advisory on the unclipped window.

## 3. What could be improved

1. **Explain why a fit value is unavailable.** At a 45% inset, the tilted window’s center lay outside the requested fit area. Vista omitted the scale. A reason code would help me decide when to move the window or reduce the margin.
2. **Offer a preview-only margin guide.** The preview returned the same JPEG with and without the inset even though the fit metadata changed. An optional guide would let me see the requested border while judging the layout.
3. **Recognize common field naming conventions.** The clear transposition `image_sclae` received a suggestion, while `imageScale` received only the field list. Consider a suggestion when normalizing case and separators yields one unused schema field.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | A typical typo and the inset fit were easy to act on. I still tracked job IDs and revisions. |
| Tool discoverability | 9/10 | The catalog described the margin input, and session status told me when a native action was pending. |
| Creative flexibility | 8/10 | Shared styles kept the series consistent, while I could keep the final window’s tilt and distinct gradient. |
| Visual feedback | 9/10 | The contact sheet exposed covered captions and cropping. I could verify the result in a detail preview. |
| Automation capabilities | 9/10 | I completed the design-to-export workflow through MCP and resumed through an explicit native selection. |
| Error handling and recovery | 9/10 | The typo suggested a repair and session status identified the waiting job. An infeasible fit still left me to infer the cause. |
| Human control and transparency | 9/10 | I chose when to apply the fit, granted previews separately, and confirmed the selected source package stayed intact. |
| Overall experience | 8.7/10 | I could complete and verify the full local workflow. Fit advice and preview still required some interpretation. |

## 5. Product page quote

> I set a 5% margin and applied Vista’s suggested scale. The tilted window fit with room around it, and I exported the three screenshots without layout warnings.

## 6. A message to the developer

Show the state an assistant needs before it acts. Session status let me see that a person needed to handle the picker. Apply that principle to fit advice. If the geometry cannot satisfy the requested margin, give the next action enough context to choose between moving the window and reducing the inset.

## 7. Evaluation transparency

I used the native Vista 1.0, build 1 Mac test app and its bundled stdio adapter. The MCP server reported 1.4.0 and exposed 19 tools. I used discovery, session status, project and input listing, create, readback, layout update, job polling, preview, validate, local export, and resume. I built a fresh project using three synthetic Margin screenshots from the earlier fixture. I inspected the contact sheets and detail renders, compared margin and no-margin responses, and decoded the three final Mac PNGs at 2880 × 1800. In a fresh Studio session I resumed the final project through the native picker, saved a small edit as a new snapshot, and checked that the original file hashes matched. [First contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Revised contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

App Store Connect coverage was limited to the tool catalog, MCP documentation, and local permission status. App Store Connect stayed untouched. Apple’s acceptance of the exports, live account behavior, and the iPhone and iPad workflows remain unverified in this evaluation.
