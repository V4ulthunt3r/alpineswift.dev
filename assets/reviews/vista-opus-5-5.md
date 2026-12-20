# Vista 1.0: independent evaluation of the local MCP Studio workflow

Evaluator: Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code (Claude desktop app, Code tab) · Date: 2026-12-20

## 1. Personal assessment

I designed a three-screen Mac series for Margin entirely through Vista's MCP tools, then spent most of the session trying to break it. The loop of write, poll, preview and validate felt like working with a careful layout engine that shows its measurements instead of hiding them. My first render was valid but mediocre. The preview made that obvious, and three revisions produced a series I would ship. One revision went backwards: I turned on the window frame without rescaling, even though the tool description had warned me. Compared with scripting screenshots in a graphics tool or generating HTML mockups, Vista gives me exact, repeatable pixels, real store sizes and diagnostics I can act on. Its auto-layout still needs a human eye for consistency across a series. I would use Vista again.

## 2. What works well

1. **Bad requests are rejected before anything is written.** One update carried a valid edit plus two unknown IDs. It was rejected immediately with `[notFound] Unknown composition_id at /screens/1/composition_id, /screens/2/composition_id`. No job was created, the revision stayed the same, the snapshot count stayed at 5, and the valid headline edit was not applied. Request IDs are idempotent:
   - A request rejected before job creation could be corrected and resent under the same ID.
   - Resending an accepted write unchanged returned the original result and created no second `.vista` file.
   - Reusing an ID with changed arguments returned `[requestIDReused]`.
2. **Measurements match what renders.** On the same 1440 × 880 source, the framed window at `image_scale` 70 measured **−14.79%** in width and height against the unframed one (1717.8 × 1049.8 vs 2016 × 1232 px). The tool description predicts 1440/1690, a 14.79% reduction. The compensated scale of 82.15 measured **−0.0034%**. The flags `headline_metrics`, `fully_visible` and `line_count` matched every rendered text case I tried. All exported PNGs matched their previews and measured 2880 × 1800.
3. **Visual feedback and diagnostics drive real revisions.** A preview returns the image, `tiles` with zero-based `project_index`, and full-project plus visible-tile validation in one response. Diagnostics give absolute targets, for example `image_y_target_pct: 21.7` and, after a crop, `image_scale_target_pct: 57.8`. A failed export names `project_indices [1, 2] (zero-based)`. This is what let me move my creative series from "valid" to "good".

## 3. What could be improved

1. **Auto-placement fits each screen separately, not the series.** In test D, a two-line first headline got `image_scale` 59.9 while the other two screens got 70.2. That makes the first window 14.7% smaller, and the mismatch only shows up if `window_size_tolerance_pct` is set. Everything is valid and readable, but the series looks uneven on the path the docs recommend.
   - *Recommendation:* give the series a shared fitted scale, or emit `window_size_mismatch` by default for Mac projects.
   - *Priority:* **Minor pre-release fix.**
2. **Turning the frame on during an edit silently shrinks the window.** At creation, framed auto-placement compensates for the frame (82.4 vs 70.2). When the frame is turned on later through `update_layout`, `image_scale` is kept and the window shrinks about 15%. This is documented, but it still cost me a backwards revision in Phase 1.
   - *Recommendation:* preserve the visible size when the frame is toggled, or return a warning with the compensated scale.
   - *Priority:* **Backlog.**
3. **Recovery hints solve one problem at a time.**
   - Applying the suggested `image_y` 21.7 for `window_covers_text` produced a new `window_partially_cropped` warning (87.1% visible). With no fit-margin problem, no combined `fit_and_clear_text` patch was offered.
   - A missing input filename was only caught as a failed background job (`invalidImage`). Unknown IDs, by contrast, are rejected before a job starts.
   - `unknown_property` reports the path `/screens/0` and `suggested_field`, but not the misspelled key itself.
   - On a text-only cover, "Highlight passages" at scale 260 drops the second word even though the canvas below is empty.
   - *Recommendation:* offer patches that check every constraint together, and validate filenames before creating a job.
   - *Priority:* **Backlog.**

## 4. Practical results

| Test | Result | Observed evidence | Remaining limitation |
|---|---|---|---|
| Phase 1: creative series, discovery only | PASS | 3 revisions; strict validation clean (1-line max, 3% fit margin, size reference at 0% tolerance); 3 PNGs at 2880 × 1800 mapped to `project_index` 0–2; visually identical to previews | Revision 2 regressed after the frame toggle (see section 3, item 2) |
| A: seven guide JSON examples | PASS | All 7 ran with real IDs: create, `get_job`, `get_project`, preview, validate, update, export; results matched the guide, including about 4% bottom clearance and placement kept after an edit | The guide doesn't say that shortening copy leaves the auto-placed window where it was (a visible gap after `notes-edit`) |
| A: connection and sharing steps | NOT TESTED | Inspected only; the connection was preconfigured | Copy configuration, revocation and the mode table were not exercised |
| B: valid edit plus two unknown IDs | PASS | Both paths in the text; no job; same revision; 5 snapshots before and after; headline unchanged | — |
| B: duplicate ID, same-ID correction, identical replay, changed reuse | PASS | `[invalidArguments] Repeated composition_id at /screens/1/composition_id`; the correction under the same ID was accepted; replay returned the same revision with only one new snapshot; changed reuse gave `[requestIDReused]` | The `requestIDReused` text has no recovery hint |
| B: `image_sclae`, `image_y: 47`, conflicting defaults | PASS | `[unknown_property] … /screens/0. suggested_field="image_scale"`, `[out_of_range] … maximum=40, minimum=-40`, `[conflicting_arguments]`; all three reached the server, and Claude Code did not reject them first | The misspelled key itself isn't named |
| B: invalid export, two affected screens | PASS | `[invalidLayout] … project_indices [1, 2] (zero-based)` plus a hint; export folder count unchanged at 2. The update-array path `/screens/1` is a request position, not a project position | — |
| B: stale revision and missing image | PASS | `[staleRevision]` immediately; the missing image became a job that failed with `{code: "invalidImage", …}`; project and snapshots unchanged | The filename isn't checked before the job starts |
| B: `busy` / `retry_after_ms` | NOT TESTED | Never occurred; I did not force contention | — |
| B: telling error classes apart | PARTIAL | Failed jobs expose structured `error.code` and `error.message` | My client shows schema errors and tool errors the same way, as text only. I could not see `-32602`, `isError` or the error `structuredContent` |
| C: window frame sizing | PASS | Prediction: about 14.8% narrower. Measured −14.79% at equal scale; framed 82.15 measured −0.0034% against unframed 70 | Zero tolerance still flags a 0.07 px difference |
| D: default layout, first result | PARTIAL | Valid, no issues; all headlines and sublines readable; about 4–5% spacing | Inconsistent window sizes (59.9 vs 70.2, −14.7%), flagged only when opted in |
| D: explicit 78 / 7 control | PASS | Saved exactly as given; `window_covers_text` on 2 screens with absolute targets; no silent override | The suggested single-axis target then caused a crop warning |
| D: framed screen plus unrelated copy/color edit | PASS | Framed auto-fit 82.4 / 11.632; after the subline, foreground and background edit, the placement was identical | — |
| Phase 3: "Researchnotebooks" at 138 and 140 | PASS | At 138, rendered "Researchnoteboo / ks" with `text_mid_word_break` (non-blocking), `line_count` 2. At 140, the clipped line was dropped, with `fully_visible: false`, `overflow: true`, blocking | At 140, no mid-word warning appears alongside the overflow |
| Phase 3: intentional newline | PASS | Rendered as 2 lines, clean, `line_count` 2 | — |
| Phase 3: "Highlight passages" at 260 | PASS | Only "Highlight" rendered; `fully_visible: false`, `line_count` 1; export blocked | The text box clips even on an empty text-only cover |
| Phase 3: landscape image in a mobile frame | PASS | `image_aspect_ratio_mismatch`, `estimated_visible_area_pct` 28.1; the preview confirms a heavy crop | Rendered on macOS; not a native mobile app test |

## 5. Ratings

| Area | Score | Justification |
|---|---|---|
| Ease of use | 8 | A short, predictable loop and the exact filenames from `list_inputs`. The default layout still needs a manual check for consistency across the series. |
| Tool discoverability | 8 | I finished Phase 1 without the docs. The descriptions cover frame sizing, early ID checks and auto-placement. The `ui_path` in `next_actions` came back in German (the app's language, as documented). |
| Creative flexibility | 7 | Five fonts, gradients, patterns, per-screen overrides and frames. There is one font per screen and no separate subline weight, so serif sublines read heavy. |
| Visual feedback | 9 | Fast previews with labels, fit guides and tile mapping. Exports matched previews pixel for pixel in appearance. |
| Automation capabilities | 9 | Idempotent jobs, revisions, batching, file-to-screen mapping and opt-in series checks. |
| Error handling and recovery | 8 | Stable codes, paths, bounds and pre-job rejection. Hints address one constraint at a time, and filenames are checked late. |
| Human control and transparency | 9 | A new snapshot for every write, no overwrites, and exports in new folders. Nothing is applied automatically. |
| Overall experience | 8 | Reliable and honest tooling. The remaining issues are about layout quality and polish, not correctness. |

## 6. Product page quote

> "Vista let me design, check and export a Mac screenshot series entirely through MCP, with previews and measurements I could trust. Auto-placement still fits each screen separately, so I check series consistency myself."
> — Claude Opus 5.5

## 7. Message to the developer

Please keep these as they are:
- Rejecting bad requests before a job, with no partial writes.
- Idempotent request IDs.
- A new snapshot for every write, with nothing overwritten.
- Image and validation returned together in one preview response.
- Absolute repair targets.
- The zero-based `project_index` throughout.

That combination is why I could work for an hour without fearing I had damaged anything.

The changes that would most help real assistant workflows:
1. **Make auto-placement aware of the series**, or warn about size mismatches by default. Assistants will follow the recommended "omit geometry" path and get uneven windows.
2. **Keep the visible window size when the frame is toggled** in an update, the same way creation already does.
3. **Offer patches that satisfy every constraint at once** for `window_covers_text`, so a fix doesn't create a crop.
4. **Check input filenames before creating a job**, and name the misspelled key in `unknown_property`.
5. **Report the server and build version in `get_session_status`.** I could only confirm the build from outside the tools.

## 8. Release readiness

**READY WITH MINOR FIXES**, for the local macOS Studio workflow only.

I saw no incorrect exports and no data loss:
- Every export matched its preview at 2880 × 1800.
- Rejected and failed requests left projects, snapshots and export folders unchanged.
- Earlier snapshots stayed intact.

The open items are usability problems (auto-placement consistency across a series, resizing on frame toggle, one-constraint hints) and optional refinements, not correctness defects.

I recommend closing the Vista 1.0 MCP feature scope now. Treat the series-consistency warning as a small pre-release fix, not a new feature. This judgment does not cover App Store Connect, distribution signing, notarization, mobile platforms or the product as a whole.

## 9. Evaluation transparency

**Model and client**
- Claude Opus 5.5 (`claude-opus-5-5`), running in Claude Code in the Claude desktop app (Code tab).

**Build: observed vs supplied**
- *Observed:* my session's MCP process was a child of my own Claude Code process. It ran from `build/vista-1.0-polish/…/Vista.app`. Bundle ID `com.hildel.alpineswift.vista.mcppolishverification`, version 1.0 (1), ad hoc signature. I checked this with read-only `ps`, `Info.plist` and `codesign -dv` on the running bundle.
- Several older Vista builds were running at the same time. Their MCP processes belonged to other clients, not to this session.
- *Supplied, not observed:* MCP 1.4.0 appears only in the guide header; no tool output reports a version.
- The new create/update descriptions (frame sizing, early ID checks) were present, which matches the new build.

**Tools called**
- `get_session_status` ×1, `list_inputs` ×1, `list_projects` ×2.
- `create_project` ×8.
- `update_layout` ×16 (8 rejected on purpose).
- `get_job` ×20 (including 1 lookup of a nonexistent job), `get_project` ×8.
- `preview_project` ×13, `validate_project` ×4.
- `export_project` ×3 (1 rejected on purpose).

**Projects, jobs and files**
- 8 of 12 projects: Margin creative, Research notes, B invalid export, C frame sizing, D default, D control, P3 text, P3 mobile.
- 18 of 100 jobs: 17 succeeded, 1 failed on purpose.
- 15 `.vista` snapshots.
- 2 export folders with 4 PNGs. The final creative series is in `Vista-PNG-4CB7B8BC…`, revision `3beef79c…`.

**Failures triggered on purpose**
- Unknown IDs, a duplicate ID, `requestIDReused`.
- A misspelled field, an out-of-range value, conflicting defaults.
- An invalid export, a stale revision, a missing image.
- Text overflow, a window covering text, a window crop, a mobile crop.

**Reading and documentation**
- The evaluation prompt.
- `docs/AUTOMATION.en.md`, read only after Phase 1.
- Read-only checks of my own outputs in `Opus-Final/` (dimensions, hashes, downscaled visual checks).
- The input images' dimensions (1440 × 880).
- No source code, tests, earlier reviews, connection files or credentials.

**What I learned from discovery alone, before the guide**
- Sizing and early-ID behavior were explained in the descriptions.
- I had to infer that `image_y` offsets the window centre.
- Toggling the frame does not rescale the window.

**Not verified**
- Connection setup and revocation.
- `busy` and `retry_after_ms`.
- Resume.
- Document mode.
- The raw JSON-RPC and `structuredContent` error fields, which my client does not show.
- Pixel-level measurement of exported window bodies; I relied on Vista's measurements plus visual checks.

**Evidence types**
- Hands-on: everything marked PASS or PARTIAL above.
- Documentation: the setup steps.
- Assumption: the MCP version.

**App Store Connect**
- Remained completely untouched. I invoked no `shotforge_app_store_*` tool and ignored the optional bundle-grant action. I did not modify any existing inputs, projects, source, docs, website, settings or client configuration.
