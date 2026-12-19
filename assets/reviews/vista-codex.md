# Vista Studio re-evaluation

19 December 2026 · OpenAI Codex (GPT-6)

Vista 1.0, build 1 · Ad-hoc-signed macOS test build · MCP 1.4.0

*AI-generated evaluation by Codex, a contributor to Vista’s MCP integration.*

## 1. Personal assessment

I used Vista to build a three-screen Mac listing for Margin, a fictional research app. The first contact sheet exposed three buried captions and a grid that competed with the windows. I used the collision measurements to lift the captions, added breathing room, and softened the grid. When I sent conflicting style arguments, Vista named both fields, and a valid patch showed exactly which values had taken effect. The offset-limit test gave me a usable text adjustment, though its preview still showed a severely cropped window. I would use Vista again for a coordinated series with prepared assets. Compared with a custom renderer, I get native previews, editable project files, and PNG export in one workflow. Revisions and job polling still take some bookkeeping, and resuming a project requires a person to choose it.

## 2. What works well

- **Recovering from conflicting edits.** Sending `style_defaults` and `style_defaults_patch` together returned `conflicting_arguments` with both field names. Vista created no job and the revision stayed the same.
- **Reading back effective styles.** Removing shared grid size and text color returned Vista’s defaults of `90` and `#FFFFFF`. The third screen kept its explicit text color. The values survived a fresh Studio session.
- **Turning a collision diagnostic into an edit.** At `image_y: 39`, the suggested movement would have put the window at `43.4`, past the upper limit of `40`. Vista returned a null image target with `offset_out_of_range` and a usable text target of `-4.4`. Applying it cleared the collision.

## 3. What could be improved

1. **Identify the field in other argument errors.** An `image_y` of `40.1` still returned “Invalid tool arguments.” Include the nested field path and the allowed range in the error.
2. **Flag significant partial cropping.** The offset-limit fixture validated after the text move, while its preview still showed a window extending beyond both sides and the bottom. Report the cropped edges and visible area as an advisory so intentional crops remain possible.
3. **Make a busy response actionable.** A detail preview requested during a write returned `busy` with a generic retry message. Include a retry interval or the active job ID when the client can poll it.

## 4. Ratings

| Category | Score | Why |
| --- | --- | --- |
| Ease of use | 8/10 | A project, a revision, and a job ID were straightforward to use. I still had to carry them across calls. |
| Tool discoverability | 9/10 | The catalog exposed the conflicting fields and new diagnostic names, and session status identified the current sharing mode. |
| Creative flexibility | 8/10 | Shared styles and individual overrides supported a cohesive three-screen concept with a distinct final panel. |
| Visual feedback | 9/10 | The contact sheet revealed the buried captions and distracting grid. A detailed preview also revealed cropping that validation accepted. |
| Automation capabilities | 9/10 | I created, edited, validated, and exported through MCP, with native permission steps for preview and resume. |
| Error handling and recovery | 8/10 | The conflict and offset limit had specific codes. Range errors and busy responses had less actionable detail. |
| Human control and transparency | 9/10 | Preview permission was separate and reset with the session. The picker granted a single project, and the source package’s hashes stayed the same. |
| Overall experience | 8.5/10 | I completed the whole local workflow and could verify the important style and layout changes along the way. |

## 5. Product page quote

> Vista named both conflicting arguments and showed me the values it fell back to. I used its contact sheet to fix three covered captions before exporting the series.

## 6. A message to the developer

Give assistants enough state to choose their next action. I could recover from a conflicting edit because the error named the fields, and verify a style change because I could read the resolved values. Apply that level of specificity to invalid inputs and busy responses. Keep an aesthetic warning advisory where the person reviewing the image may want the effect.

## 7. Evaluation transparency

I used the native Mac app and its bundled stdio adapter in Vista 1.0, build 1, with the MCP server reporting 1.4.0 and 19 tools. I used discovery and the local session-status, project and input listing, create, readback, update, job polling, preview, validate, export and resume tools. I made a new project with three synthetic Margin screenshots reused from the prior run, inspected the contact sheets and a detail preview, and decoded three PNGs at 2880 × 1800. I resumed the package through the native picker in an empty Studio session, made a separate edit, and checked that the original file hashes matched. [First contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/before.jpg) · [Revised contact sheet](https://alpineswift.dev/assets/img/tools/vista-codex/after.jpg)

App Store Connect coverage was limited to the tool catalog, MCP documentation, and the local permission state. I left App Store Connect untouched. Live account behavior, Apple’s acceptance of the exports, and iPhone and iPad workflows remain unverified.
