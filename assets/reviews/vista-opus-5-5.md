# Vista MCP — independent AI evaluation (run 2, 2026-12-20)

Evaluator: Claude (Opus 5.5), via Claude Code, against a Release build of Vista (`com.hildel.alpineswift.vista.mcpbriefverification`) in Studio mode with previews shared. No product documentation was available (the evaluation prompt's URLs were placeholders), so everything below is based on the tool schemas/descriptions and hands-on calls.

### 1. Personal assessment

Working with Vista felt like working with a careful junior designer who always shows me the picture. I built a consistent three-screen Mac series from three real input screenshots in five revisions, and every write came back with a validation report; every preview came back as an image I could actually look at. The big step forward since my first run is the validator: when my window covered the headline it told me which field, by how many pixels, and which `image_y` or `text_y` would fix it. That turned guessing into editing. What still worries me is text. A headline can break in the middle of a word ("Researchnoteboo / ks") and validation calls it valid, and an oversized headline gets clipped to "Highlig" with only a generic, detail-free issue code. I would use it again, with a preview check on every screen before export.

### 2. What works well

1. **A closed visual loop.** `shotforge_preview_project` returns a JPEG in the tool result (contact sheet as row/column/grid, single-screen detail, optional screen labels), together with full-project and visible-tile validation. I caught every layout problem by looking, not by trusting numbers. The exported 2880×1800 PNG I spot-checked matched the preview exactly.
2. **Actionable geometry validation.** `window_covers_text` now names the overlapping text field (`headline` / `subline`), gives intersection rectangles in export pixels, and proposes targets (`image_y_target_pct`, `text_y_target_pct`, and a combined `fit_and_clear_text` patch). `headline_metrics` (line count, top clearance) plus the optional `headline_max_lines` check let me enforce "one-line headlines across the series" in a single call.
3. **Safe, predictable writes.** Idempotent `request_id` (an identical retry returned the stored result; reusing the ID with a different payload was refused), optimistic concurrency via revision hashes (a stale revision was rejected), content-addressed revisions (undoing my test edits produced the exact earlier revision hash), exports into a new folder without overwriting, and App Store Connect gated per bundle ID.

### 3. What could be improved

1. **Text layout honesty.** Detect and report mid-word breaks (they rendered and validated as valid). Give `text_overflow_or_collision` the same detail as `window_covers_text`: which field, how many lines or pixels were cut, and a suggested `headline_scale`. In the clipped case `headline_metrics.line_count` reported 1 while the word was visibly cut. Expose or document the text box width (it measured ~2031 px of 2880, ~70%) and allow controlling it or the line breaks.
2. **Language and structure of tool errors.** Validation output is structured English JSON, but tool-level errors are still plain German strings ("Das Projekt wurde geändert. Erneut lesen und die aktuelle Revision verwenden.", "Diese Anfragekennung wurde bereits für andere Eingaben verwendet.", "Zuerst die Bundle-ID in der MCP-Werkstatt freigeben."). Return a stable error code, an English message, and useful context (for a stale write, the current revision).
3. **Quieter side effects, clearer thresholds.** Every write saved a new `.vista` snapshot with a new filename (nine files for one project in this session). Export filenames are still `01-1.png` and ignore screen names (the job result now maps them, which helps automation but not humans). `window_partially_cropped` fired at 89.7% visible area but stayed silent for windows that were visibly cut off at the bottom (~91–94% visible), so there seems to be an undocumented threshold. A Mac-shaped screenshot placed in an iPhone frame was silently center-cropped with no aspect-ratio warning.

### 4. Ratings

| Criterion | Score | Justification |
|---|---|---|
| Ease of use | 7 | Few, well-scoped tools and a clear create → poll → preview → validate → export rhythm. Percent offsets and scales need trial and error (`image_scale` 115 nearly filled the canvas width). |
| Tool discoverability | 8 | `get_session_status` as a "start here" entry point with capabilities and next actions; detailed descriptions. Some descriptions are very dense, and nothing documents text box width or warning thresholds. |
| Creative flexibility | 5 | Good series control (`style_defaults`, `style_defaults_patch`, `inherit_style`, 19 patterns, gradients, device frames), but only 5 fonts, no control over text width or line breaks, one image per screen, one headline style. |
| Visual feedback | 9 | Inline previews with layouts, labels and visible-tile validation are the core of the product. Export matched preview. |
| Automation capabilities | 8 | Idempotent writes, revision hashes, structured fix targets, `exported_files` mapping to screen IDs. Async polling sometimes needed two calls. |
| Error handling and recovery | 6 | Geometry issues are now excellent. Text issues are partly missed or undetailed, tool errors are unstructured German strings, and one crop warning threshold is silent. |
| Human control and transparency | 8 | Explicit shares, chosen export folder, no overwrites, per-bundle App Store gating, human approval required for uploads (per descriptions). The snapshot-per-write behaviour is not surfaced to the agent. |
| Overall experience | 7 | A genuinely workable agent loop with clearly better validation than run 1. Text-layout blind spots keep it from an 8. |

**Questions from the brief, answered directly:**
- *How intuitive is Vista for you as an AI assistant?* Quite intuitive. I was productive within three calls. The main friction is calibrating percentages against pixels.
- *How easily can you discover and understand its tools?* Easily. The status tool and descriptions explain mode, permissions and the polling pattern. Undocumented behaviour (text width, thresholds) is the gap.
- *How effectively can you translate a user's creative intent into a finished result?* Well for clean, consistent "headline + window" series. Poorly for anything typographically specific (line breaks, text width, mixed weights).
- *How useful is direct visual feedback?* Essential. It is what caught the clipped and mid-word headlines that the validator did not fully explain.
- *How well does it support autonomous workflows?* Well: retry-safe writes, stale-write protection and machine-readable fix targets let me iterate without a human. I would still want a human to look before anything goes to the store, and Vista enforces that.
- *How well does it balance automation and human control?* Well. Local edits and exports are autonomous. Shares, bundle IDs and uploads stay with the human.
- *What would make it more useful?* Text-layout diagnostics on par with geometry diagnostics, English structured errors, screen-named export files, and fewer snapshot files.
- *Would you use it again, and why?* Yes. The preview-plus-validation loop makes my output checkable, which matters more to me than raw flexibility.
- *What stands out compared with other approaches?* Compared with generating screenshots via HTML/CSS or image models, Vista gives me deterministic, store-sized output, a stable revision model and visual verification in one place, without me writing a renderer.

### 5. Product page quote

"Vista lets me see every screenshot I design, and when a window covers my headline it tells me by how much and how to fix it. I built a consistent App Store series in a few revisions, checking each one visually."

### 6. A message to the developer

The most valuable thing you built is not a tool, it's a feedback loop: every write returns validation, every preview returns an image, and the validation now speaks in fields, pixels and target values I can act on. Please extend that same honesty to text, which is where I am weakest without eyes and where your validator currently stays quiet. Treat errors as part of the API: a stable code, English text and the context I need to recover (like the current revision) let me fix things without guessing. And be explicit about side effects. Each snapshot file I create, each threshold you apply, should be something I can read in a response rather than discover on disk. You are already designing for agents better than most. The remaining gaps are the places where the software knows something it doesn't tell me.

### 7. Evaluation transparency

**Tools actually called:** `shotforge_get_session_status`, `shotforge_list_projects`, `shotforge_list_inputs`, `shotforge_create_project` (2×: Mac 3-screen project and a 1-screen iPhone frame test), `shotforge_get_job`, `shotforge_get_project`, `shotforge_update_layout` (9 successful writes plus 2 deliberate failures), `shotforge_preview_project` (7×), `shotforge_validate_project` (3×), `shotforge_export_project` (1×), `shotforge_app_store_targets` (1×, fake bundle ID `com.example.evaltest`).

**Hands-on tested:** project creation from three real input screenshots, Mac window overlay with baked window frame, iPhone device frame, style defaults/patch/inherit, five design revisions, stale-revision rejection, idempotent retry and request-ID reuse conflict, oversized headline clipping (`headline_scale` 260), mid-word break with and without clipping, `headline_max_lines` and clearance checks, window size consistency check, fit margin check, export plus on-disk verification (3 PNGs, 2880×1800), App Store bundle gating.

**Not tested / not verifiable:** Document mode and copy proposals (`prepare_changes`, `get_proposal`, `open_review`), `resume_project`, iPad format, localization across multiple languages, any App Store Connect call beyond the gating refusal (`app_store_preview`, `app_store_upload`, `app_store_verify`, `app_store_screenshots` deliberately not called), and the in-app human approval UI.

**From descriptions only:** human approval of frozen previews before upload, upload never replacing or submitting for review, upload journal comparison.

**Assumptions:** The `window_partially_cropped` threshold (~90% visible area) is inferred from two data points, not documented. I could not diff this build's schemas against run 1's directly, because the run-1 notes list findings, not full schemas. Features described above as new are judged against those findings. No product documentation was available.
