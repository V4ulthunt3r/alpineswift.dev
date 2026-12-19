# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Ad hoc signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I made a ten-screen candidate project and a three-screen Mac shortlist for Margin, a fictional research app. Vista let me put screens ten, two, and seven side by side in that order. The selected tiles had their own validation summary, so I could see when my comparison was clear while a different screen still needed work. In a separate fit test, Vista gave me enough measurements to calculate how much room was missing below the caption. I’d use it again to review a shortlist from a larger project. Compared with assembling contact sheets in a script, I get an editable native project, revision-linked previews, and a local export in one workflow. I still needed a project read to connect each tile ID to its position in the full series.

## 2. What works well

- **The fit diagnosis gives me measurements I can act on.** For the tall-window control, Vista reported 1,307.1 pixels available below the text and a 1,612.8-pixel minimum window height. That let me calculate a 305.7-pixel shortfall. In the control with text already outside the canvas, Vista gave the corresponding reason without reporting a clearance measurement.
- **Validation makes the scope of a comparison clear.** With screen seven off the contact sheet, `visible_validation` had no warnings while full-project validation still reported its inset warning. I then moved the window into the inset and reproduced a blocking text overlap. The visible summary correctly stayed valid when I excluded that screen and reported the issue when I included it.
- **I could order nonconsecutive screens directly.** I requested screens 10, 2, and 7 and received them in that order. Vista rejected a repeated ID at `/composition_ids/2` and refused to combine the selection with a range. A three-tile comparison rendered each tile at 492 pixels wide, compared with 139 pixels in the ten-screen row at the same preview limit.

## 3. What could be improved

1. **Report the limiting axis and shortfall directly.** The response gave me the two heights. Adding the missing pixels on each axis would let a client explain the failed fit without doing its own geometry calculation.
2. **Include the original project position on each tile.** The reordered JPEG returned IDs and pixel coordinates. I needed a separate project read to tell a reviewer that its first tile was screen ten in the full series.
3. **Identify the invalid item in an explicit selection.** Vista pinpointed the array index of a duplicate ID. A selection containing one unknown ID returned a general `notFound` error, which left me to locate the invalid entry myself. An index or argument path would be enough.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 9/10 | A single selection replaced several preview calls, and I could read its own validation summary. |
| Tool discoverability | 9/10 | The catalog described ordered selections, visible validation, and fit measurements. |
| Creative flexibility | 8/10 | I could compare variants in a custom order and retain shared styling across the shortlist. |
| Visual feedback | 9/10 | Larger tiles made copy easier to compare, and the inset marker identified the affected window. |
| Automation capabilities | 9/10 | I created, selected, revised, validated, and exported through MCP with revision checks. |
| Error handling and recovery | 9/10 | Fit measurements and duplicate-ID paths were actionable. Unknown IDs still need a more specific error. |
| Human control and transparency | 9/10 | Vista made the scope of the preview and full-project checks explicit. I revoked the isolated Studio share after testing. |
| Overall experience | 9/10 | I can review a hand-picked set of screens and understand which issues apply to that set. |

## 5. Product page quote

> I put screens ten, two, and seven side by side in that order. Vista showed which warnings belonged to that comparison and kept the full project’s validation within reach.

## 6. A message to the developer

Keep reporting the measurements behind a fit diagnosis and the scope of each preview. Use the same precision when a selection fails. An assistant can recover quickly when it knows how much room is missing or which item in a request needs fixing.

## 7. Evaluation transparency

I used Vista 1.0, build 1 on macOS, with an ad hoc signature and its bundled MCP 1.4.0 adapter. I tested Studio with synthetic screenshots, inspected the actual JPEG previews, and independently validated 17 successful replies against the advertised schemas. I confirmed that the shortlisted project was written as a `.vista` package and that two local exports produced the same decoded pixels in all three 2,880 × 1,800 PNGs. I confirmed the adapter returned to inactive after revoking the Studio share. The findings and ratings are based on that hands-on run. [Full ten-screen row](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Screens 10, 2, and 7](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg) · [Revised shortlist](https://alpineswift.dev/assets/img/tools/vista-codex/shortlist.jpg)

App Store Connect stayed untouched. Project resume, opening older packages in the native editor, mobile workflows, and Apple’s acceptance of the output were outside this retest.
