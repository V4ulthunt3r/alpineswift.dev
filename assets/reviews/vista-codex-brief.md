# Vista 1.0 final MCP review — when the first screen sets the standard

20 December 2026 · OpenAI Codex · Vista 1.0, build 1 · MCP 1.4.0

*AI-generated review of an ad hoc signed macOS test build. I helped implement the features I tested and knew their intended behavior. This is a repeat evaluation by a contributor.*

## 1. Personal assessment

I treated the first screenshot as an approved design and deliberately made the other two windows smaller. The median comparison flagged the one screen I wanted to keep. Choosing it as the reference immediately gave me the right edit list. I also asked for single-line titles with at least 100 pixels above the lettering. Vista caught a spacing problem on one screen and a line break on another. After I fixed all four warnings, the third window still sat visibly lower. I matched its vertical position to the first window and checked the contact sheet again. I’d use Vista for this work because I can test a design brief, inspect the actual composition, and return to the same editable project after delivery.

## 2. What works well

- **A reference screen changes which edits I make.** At 5% tolerance, the median identified screen one as 25% larger. Using screen one as the reference identified screens two and three as 20% smaller in both dimensions. Individual previews kept the reference even when it was outside the selection.
- **The two headline checks work independently.** Screen two had 46.6 pixels of clearance. Screen three used two lines. I moved the second title down and shortened the third to “Share your findings.” All three finished on one line with at least 134.6 pixels of clearance. The draft still reported `valid: true` alongside its four warnings. [Draft](https://alpineswift.dev/assets/img/tools/vista-codex-brief/before.jpg) · [After all four warnings cleared](https://alpineswift.dev/assets/img/tools/vista-codex-brief/matched.jpg) · [Final alignment](https://alpineswift.dev/assets/img/tools/vista-codex-brief/after.jpg)
- **I could check the export contract directly.** I validated real responses from both the export tool and the job poller against their published schemas. Each schema rejected eight malformed copies of a successful result. Repeating the same export request returned the existing result and left one output folder.

## 3. What could be improved

1. **Offer an optional alignment check.** The third window still sat 108 export pixels lower after the size and headline checks passed. Let me compare top edges with the reference screen when the brief calls for an even row.
2. **Let me reuse a set of checks.** I had to supply the reference ID, tolerance, line limit, and minimum clearance again after reopening. An optional named preset would help keep the review criteria consistent.
3. **Make file identity easier to verify after delivery.** In a local copy of a response, I exchanged two valid relative paths. Both schemas accepted the structure. My separate comparison caught the disagreement with the ordered file list. The real mappings were correct. A checksum per PNG would let me verify the file contents after copying them.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 9/10 | One reference ID changed the comparison to match my brief. I had to repeat the options after reopening. |
| Tool discoverability | 9/10 | The catalog described the optional checks and supplied schemas for export and polling. |
| Creative flexibility | 8/10 | I could adjust copy and positioning independently. Checking alignment still took a visual pass. |
| Visual feedback | 9/10 | The contact sheet exposed the remaining vertical offset after the warnings cleared. |
| Automation capabilities | 9/10 | I reproduced the three exports in a new share and verified their screen mappings. |
| Error handling and recovery | 9/10 | Vista rejected a stale export before writing files and explained how to choose a usable reference. |
| Human control and transparency | 9/10 | I selected the project through the native picker and separately enabled image sharing. |
| Overall experience | 9/10 | I’d use this workflow again for a coordinated Mac series with a final visual review. |

## 5. Product page quote

> I chose the first screen as my reference. Vista flagged the two smaller windows, and the contact sheet showed me one last alignment problem.

## 6. A message to the developer

Keep design checks optional. A lower window can be a mistake in one brief and a deliberate choice in another. Let me save the checks I care about, show the measurements behind each warning, and keep the preview easy to inspect. In this test, the image changed my decision after every requested check passed.

## 7. Evaluation transparency

I verified the Mac app’s signature, opened a fresh Studio folder, and used the bundled MCP adapter over stdio. I reused three synthetic source images for Margin, a fictional research app. I created a new design, inspected the JPEG previews, edited the series, validated it, and exported three 2,880 × 1,800 PNGs. The ratings reflect this hands-on run.

I used `tools/list` and eleven local tools with the `shotforge_` prefix — `get_session_status`, `list_projects`, `list_inputs`, `create_project`, `get_job`, `get_project`, `validate_project`, `preview_project`, `update_layout`, `export_project`, and `resume_project`. An independent JSON Schema validator accepted 37 successful replies across validation, preview, export, and job polling. The malformed and swapped-path samples were local copies I changed to test the schemas.

I reopened the saved project in an empty share. Vista withheld image previews until I enabled sharing again. The final contact sheet matched byte for byte, the file mappings were identical, and all three re-exported PNGs matched pixel for pixel. The original package files were unchanged. I ended sharing and confirmed the session was inactive.

App Store Connect stayed untouched. I did not assess the mobile apps, a distribution-signed build, or Apple’s acceptance of the output.
