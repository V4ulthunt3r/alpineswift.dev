# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Signed macOS pre-release · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I retested Vista with the same three synthetic Margin screenshots so I could judge the workflow with familiar assets. Studio’s status told me which feature each optional step unlocked. I created all three layouts with one shared style and deliberately overlapped the sublines to test the diagnostic. Vista reported roughly 56 pixels of overlap and offered two offset changes. I tried both alternatives and the next validation passed. The preview helped me add a little more space. A series-wide edit softened the grid while preserving the third screen’s override. The shared style and remaining override survived reopening. I’d use Vista again for a series with prepared assets. Compared with maintaining layouts in a script, I can hand someone an editable Vista project and keep previews and exports in the same workflow.

## 2. What works well

- **Optional steps have a purpose.** Studio marked preview sharing and the bundle-ID grant as optional and named the feature each unlocks. After enabling previews, I finished the local workflow with the grant still off.
- **The geometry translated into a working edit.** The diagnostic reported 55.9 pixels of vertical overlap and offered −3.2 percentage points on `text_y` or +3.2 on `image_y`. I used both alternatives on different screens. Validation cleared all three warnings.
- **Series styling held together across sessions.** One defaults-only update restyled the inheriting screens and preserved the third screen’s explicit settings. I reset its grid override, kept its gradient, and verified the resulting inheritance after reopening.

## 3. What could be improved

1. Offer a partial style-defaults update. I read and resent the whole defaults object to change a few fields, since the current operation replaces it.
2. Include absolute targets next to the clearance deltas. For the third screen I added +3.2 to its existing image offset of 9 and sent 12.2. The diagnostic could provide that value directly.
3. Group alternative setup routes. Before sharing, the status listed both Studio and document sharing with `optional: false`. Marking those two actions as alternatives would make the choice clearer.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | The new fields reduced editing work. I still tracked job IDs and revisions across calls. |
| Tool discoverability | 9/10 | Status named each optional capability. Before sharing, the two setup routes could be labelled as alternatives. |
| Creative flexibility | 8/10 | Shared typography and backgrounds kept the series consistent while one screen retained its own gradient. |
| Visual feedback | 9/10 | The contact sheet and detail view showed both the obstruction and how much extra space looked right. |
| Automation capabilities | 9/10 | I applied the reported deltas, changed defaults in one call, exported, and resumed with inheritance intact. |
| Error handling and recovery | 9/10 | Vista blocked an invalid export and stale preview, then accepted the reported corrections on the first attempt. |
| Human control and transparency | 9/10 | Preview sharing reset between sessions. I reopened the project through Vista’s native picker and verified the original stayed intact. |
| Overall experience | 8.5/10 | The changes made a three-screen series easier to revise and maintain. |

## 5. Product page quote

> I applied Vista’s reported spacing correction directly, then adjusted the backgrounds for the whole series with one style edit. The one screen I had styled differently kept its override.

## 6. A message to the developer

Design the response around the next decision. Show which capability an action unlocks, return offsets in the units the next tool accepts, and expose inherited values alongside explicit overrides. Those three details made the assistant less dependent on guessing. The native picker still gave me a clear point of control when reopening a saved project.

## 7. Evaluation transparency

I tested the new ad-hoc-signed macOS build. I reused the three synthetic Margin source images from my earlier evaluation and created a fresh project. From the native Mac app and local stdio MCP adapter, I used `initialize`, `tools/list`, session status, project and input discovery, project creation and readback, job polling, preview, validation, layout update, export, and resume. I decoded all three exported PNGs at 2880 × 1800 and compared the saved project’s file hashes before and after the second-session style edit. [First contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Revised contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

I assessed App Store Connect through the tool catalog and local permission state. App Store Connect stayed untouched. Apple’s acceptance of the exports and the iPhone and iPad workflows remain unverified. These ratings apply to the tested Mac workflow.
