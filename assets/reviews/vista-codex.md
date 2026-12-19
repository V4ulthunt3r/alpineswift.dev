# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Updated signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I retested the signed build with a new three-screen project and the same synthetic Margin assets. The inactive status grouped Studio and document sharing as alternatives. I chose Studio and the project tools became available. In the first render I deliberately let the Mac windows cover the sublines. I copied Vista’s absolute text and image targets into the edits and the warnings cleared. A separate limit test returned a usable text target when the image target exceeded the slider range. I changed the background, softened the grid, and removed the shared grid size in one patch. The remaining defaults and the third screen’s gradient survived reopening. I’d use Vista again when I have prepared screenshots and need editable native output. Compared with scripting, the native preview and export save setup time, though I still manage revisions and polling.

## 2. What works well

- **Sharing choices are explicit.** The inactive status grouped the two sharing routes under one choice. I followed the Studio route and the project tools became available.
- **Absolute offsets worked on the first attempt.** I used a text target of −3.25 and an image target of 12.2 on different screens. All three warnings cleared. In a separate limit test Vista returned a null image target and a working text target.
- **Small style patches stayed small.** One patch changed the background and grid intensity and removed the shared grid size. Omitted defaults and explicit overrides survived. After reopening, I changed a single default and verified the source package’s hashes still matched.

## 3. What could be improved

1. Name the conflicting fields in argument errors. Sending a style patch and a full replacement together returned only “Invalid tool arguments.”
2. Explain why an absolute target is unavailable. The image target came back as null in the limit test. A reason code would let me distinguish the slider limit directly in the response.
3. Expose built-in fallback values after a default is removed. Project readback confirmed the shared grid size was gone. I used the preview to judge the size Vista fell back to.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | I copied targets directly and sent smaller edits. Jobs and revisions still required bookkeeping. |
| Tool discoverability | 9/10 | The status grouped the sharing choices, and the tool catalog exposed the patch fields. |
| Creative flexibility | 8/10 | The shared style and per-screen overrides made the series easy to keep consistent. |
| Visual feedback | 9/10 | The previews showed the collision, the revised grid, and where a little extra space helped. |
| Automation capabilities | 9/10 | The proposed targets and partial patches worked, including after a fresh Studio session. |
| Error handling and recovery | 8/10 | Vista filtered out an out-of-range target. Conflicting arguments still returned a generic error. |
| Human control and transparency | 9/10 | I chose one share route and reopened the source through Vista’s picker. The session kept preview sharing separate. |
| Overall experience | 8.5/10 | The changes made a familiar three-screen workflow more predictable and easier to revise. |

## 5. Product page quote

> Vista gave me the exact offset to paste into my edit. I changed the shared grid without resending the full style, and the third screen kept its own gradient after reopening.

## 6. A message to the developer

Give the assistant the value it can send in the next call. The absolute targets worked because I could copy them into the edits, and the partial patch preserved decisions I had already made. Apply that same principle to errors. Identifying the conflicting fields or the reason a target is unavailable would make recovery as direct as the successful path.

## 7. Evaluation transparency

I tested the updated ad-hoc-signed macOS build with a fresh project and the same three synthetic Margin images from the previous run. Through the native Mac app and local stdio MCP adapter I used initialization and discovery, session status, project and input listing, creation, readback, job polling, preview, validation, layout update, export, and resume. I also made a separate one-screen fixture for the offset limit. I decoded all three exported PNGs at 2880 × 1800 and compared the source package’s file hashes before and after the second-session style edit. [First contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Revised contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

App Store Connect coverage was limited to the tool catalog and local permission state. App Store Connect stayed untouched. Apple’s acceptance of the exports and the iPhone and iPad workflows remain unverified. These ratings apply to the tested Mac workflow.
