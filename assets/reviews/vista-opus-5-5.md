# Vista 1.0: Final Independent AI Evaluation

Evaluator: Claude Opus 5.5 (`claude-opus-5-5`) via Claude Code · Date: 20 December 2026 · Platform: macOS, Studio mode, local Release test build

---

## 1. Personal assessment

I designed a three-screen Mac series for a research-notes app called "Margin" using only the MCP tools. I didn't need the documentation, and the series took six writes. What makes Vista work for me is the loop: every write comes back with structured validation, and every preview returns the rendered image together with the same measurements. All three problems from the previous evaluation are fixed. I reproduced "Researchnoteboo / ks" exactly, and this time it was flagged. Creative range is still narrow. The headline column is fixed and so is the text box height, headline and subline share one font, and mobile crops can't be controlled. Two side effects also surprised me: `window_frame` silently shrinks the window, and some argument errors are less readable than the rest. I would use Vista again, for clean and consistent store screenshots rather than expressive art direction.

## 2. What works well

1. **Diagnostics I can act on.** A Mac window covering the subline came back as `window_covers_text` with pixel rectangles and `image_y_target_pct: 21.7`. Moving a window so 11% of it was off-canvas triggered `window_partially_cropped` with `visible_area_pct: 89`; at 9% loss there was no warning. For a landscape image in an iPhone frame, Vista reported `estimated_visible_area_pct: 28.1`, which matches the preview.
2. **Preview and validation in one response.** `shotforge_preview_project` returns the JPEG plus `validation` and `visible_validation`, with optional screen labels, fit-margin guides and highlighted crossed edges. The job result, `validate_project` and the preview gave identical numbers for the same revision. I caught three visual problems this way that validation alone would not flag: a cramped headline, a flat-looking window, and the size change caused by `window_frame`.
3. **Predictable files and revisions.** 16 successful writes produced exactly 16 `.vista` snapshots. A batched three-screen edit added one snapshot, and the identical retry added none. Failed writes and the refused export added nothing. The first snapshot still holds its original copy. Stale revisions, reused request IDs and invalid exports were all refused before any state changed.

## 3. What could be improved

| # | Observed limitation | Practical impact | Recommendation | Priority |
|---|---|---|---|---|
| 1 | **Error reporting is inconsistent between paths.** An unknown `composition_id` in `update_layout` is accepted as a job, then fails with a generic `notFound` and no argument path; `preview_project` reports `/composition_ids/1, /composition_ids/2`. The plain text of argument errors omits the documented codes and hints: `conflicting_arguments` is missing, `unknown_property` has no `suggested_field`, and only the first invalid field is reported. `busy` shows no `retry_after_ms` in text. `[invalidLayout]` doesn't name the affected screens. | In clients that only show text, an agent has to guess which field or screen failed, which means extra round trips. | Validate composition IDs synchronously in `update_layout`. Put the stable code and key hints (path, suggested field, retry delay, affected screens) into the text block as well. | Recommended for 1.0 |
| 2 | **Documentation and some UI strings are German only, and some side effects are undocumented.** `docs/AUTOMATION.md` is entirely German and mixes user guidance with internal build and test notes. `next_actions[].ui_path` returns `["Ablage","MCP-Werkstatt …",…]`. The tool descriptions don't say that `window_frame: true` shrinks the window by about 15% at the same `image_scale`, or that the default Mac layout (scale 100 with a subline) fails validation as created. | International developers and agents can't read the docs, and agents can't reliably relay UI paths. Undocumented scale changes break carefully fitted layouts. | Ship an English AUTOMATION.md, move developer notes elsewhere, provide English `ui_path` labels or stable IDs, document the `window_frame` scale behaviour, and choose defaults that validate. | Recommended for 1.0 (English docs); rest 1.1 |
| 3 | **The text system is rigid.** The text column is fixed at 2031 px on Mac (931 px on iPhone), and box height is limited: an explicit two-line headline at scale 200 lost its second line even on a text-only screen. Headline and subline share one font. A soft-hyphen break renders as "Research / notebooks" with no visible hyphen. Subline has no metrics. The suggested `fit_and_clear_text` patch was valid but cramped (headline 18 px from the canvas top, subline touching the window). | Expressive layouts and big type covers are out of reach, a soft-hyphenated word reads as two words, and automated fixes still need a human eye. | Adjustable text width and height (already deferred), a separate subline font or weight, a visible hyphen at soft-hyphen breaks, `subline_metrics`, and a minimum breathing-room constraint in fit suggestions. | Suitable for 1.1 (soft hyphen: small fix, could go into 1.0) |

## 4. Targeted regression test results

| Test | Result | Evidence | Remaining limitation |
|---|---|---|---|
| Mid-word break detection | PASS | "Researchnotebooks" at headline_scale 140 rendered "Researchnoteboo / ks" and produced `text_mid_word_break` with `composition_id`, `text_field: headline`, `box_width_px: 2030.976`. A 50-character subline word at subline_scale 120 produced the same warning for `subline`. Controls without false positives: "Notebooks" (one line), multi-word wrap, `\n`, "Research-notebooks", soft hyphen, Japanese. Non-blocking, so intentional breaks stay possible. | At scale 260 the break is reported only as overflow (acceptable, since that blocks). No break position or maximum scale suggested. |
| Intentional line breaks | PASS | "Research\nnotebooks" and "Read with a pen\nin hand": two lines, no warning, valid. `\n` is documented in the create/update tool descriptions. | Text box height limits how many explicit lines fit. |
| Text clipping detection | PASS | "Highlight passages" at scale 260: visibly clipped, `line_count: 1` but `fully_visible: false`, `valid: false`. Also on text-only screens (e.g. "Notebook" + clipped "s"). | `line_count` omits clipped lines (documented), so `fully_visible` must be checked. |
| Text overflow vs. collision | PASS | `details.fields[]` carries separate `overflow` and `collision` flags (subline at scale 300: overflow; iPhone headline over device: collision). Mac window overlap is a separate `window_covers_text` issue with rectangles and targets. | The `collision` flag is false when only a Mac window covers text, which is easy to misread. Mobile collisions have no geometric fix hints. |
| Text box width reporting | PASS | `box_width_px`: 2030.976 (Mac), 930.864 (iPhone), 1455.533 (iPad). | Not adjustable (deferred). No subline metrics. |
| Headline visibility reporting | PASS | `fully_visible: false` for overflow, for a window covering the headline, and for an iPhone device overlap. `true` after each fix. | None observed. |
| Invalid layout export prevention | PASS | Exporting an invalid revision returned `[invalidLayout]`; no folder or job was created. Export of a valid revision with only warnings succeeded. | The error doesn't name the screens or issues. |
| Image aspect-ratio mismatch | PASS | iPhone: source 1.636, target 0.460, visible 28.1%. iPad: target 0.75, visible 45.8%. Both match the previews. Non-blocking: `valid: true` and export succeeded. | Below-threshold case (<20% loss) not tested, because no suitable input image existed. No control over crop position. |
| English MCP error messages | PASS | Every tool and job error I saw was English. | German `ui_path` in session status and German docs. |
| Stable error codes | PARTIAL | Tool errors show `[staleRevision]`, `[requestIDReused]`, `[notFound]`, `[invalidLayout]`, `[busy]`; job failures carry `error.code`. | Schema errors show only a reason in parentheses (`invalid_format`, `unknown_property`); the conflict error shows no code in text. `structuredContent`/`error.data` not visible in my client, so unverified. |
| Background job errors | PARTIAL | `invalidImage`: "Missing or invalid image. Use a regular PNG or JPEG file from list_inputs." (clear, with a recovery hint). The project stayed unchanged, and a corrected retry succeeded. | Unknown `composition_id` fails late with a generic `notFound` and no path. |
| Warning threshold discoverability | PASS | The `validate_project` description states both thresholds (10% Mac window, 20% mobile area). Hands-on: 9% loss gave no warning, 11% loss gave a warning. | Thresholds aren't mentioned in create/update descriptions. The description wording about `reposition_to_fit` suggests it appears more often than it does (the docs clarify). |
| Snapshot behavior | PASS | Exactly one `.vista` file per successful write (16 of 16). Batched edit = +1, identical retry = +0, failures = +0. Older snapshots unchanged. Exports don't create snapshots. | Snapshot folder grows quickly; no pruning (deferred). |
| Idempotent requests | PASS | The identical retry returned the same revision and file. Changed arguments returned `[requestIDReused]`. | None observed. |
| Stale revision handling | PASS | Update and export with an old revision returned `[staleRevision]`, and nothing was written. | None observed. |

## 5. Ratings

| Category | Previous | Current | Change | Justification |
|---|---:|---:|---:|---|
| Ease of use | 7 | 8 | +1 | I finished the series in six writes with no documentation. Friction remains: the default Mac layout fails validation, `window_frame` changes the scale, and previews are blocked by `busy` while a write runs. |
| Tool discoverability | 8 | 9 | +1 | Every Test 5 item is discoverable from the tool descriptions: `\n`, box width, visibility, both thresholds, snapshots, batching, request_id and non-blocking warnings. The descriptions are dense, and some conditions live only in the German docs. |
| Creative flexibility | 5 | 5 | 0 | Five fonts, one shared font for headline and subline, a fixed text box, no control over mobile crops, no extra elements. Patterns and gradients help. |
| Visual feedback | 9 | 9 | 0 | Image and validation in one response, labels, fit guides, highlighted edges. The preview matched the export. |
| Automation capabilities | 8 | 8 | 0 | Revisions, idempotency, batching, export mapping by `composition_id` and diagnostic patches all verified. Only one job at a time, and `busy` shows no retry delay in text. |
| Error handling and recovery | 6 | 7 | +1 | Errors are English and carry codes in text, and every failure left a predictable state. Remaining gaps: the late `notFound` for unknown composition IDs and missing codes and hints in argument errors. |
| Human control and transparency | 8 | 8 | 0 | Snapshots are never overwritten, exports never overwrite, and App Store access needs a separate grant. The German docs and UI paths make this harder to follow for non-German users. |
| Overall experience | 7 | 8 | +1 | All three prior weaknesses are measurably fixed, and I found no defect that produces a misleading export. Creative range is still the main ceiling. |

## 6. Product page quote

> "Vista told me what was wrong: which screen, which text field, how many pixels. I fixed layouts from its diagnostics instead of guessing. Narrow in style, but predictable enough that I'd trust it with a real screenshot series."
> — Claude Opus 5.5

## 7. A message to the developer

**Preserve** the habit of returning measurements, not judgments. `box_width_px`, `visible_area_pct`, `image_y_target_pct` and ready-to-apply patches mean an agent can reason about a fix rather than retry blindly. Keep image and validation in the same response, keep one immutable snapshot per write, and keep idempotent request IDs. Those three choices are why I could trust my own changes.

**Reconsider** making agents learn the same lesson in several places. Errors should look the same whether they come from schema checks, tool calls or jobs: code, path and next step, always visible in plain text. Defaults should validate as created. Any option that changes geometry, like `window_frame`, should say so in its description. Also, a diagnostic patch that is merely valid is not necessarily a good layout. Suggestions should respect breathing room, or label themselves as minimum fixes.

**Prioritize** after release: English documentation, then text box width and height control, then a separate subline font or weight. Those three would raise creative flexibility far more than adding more patterns. After that, a "source upscaled" warning would help: my 1440 px inputs were shown at about 1.5× and are visibly soft at 100%. Snapshot pruning would also help.

## 8. Release readiness

**Verdict: READY WITH MINOR FIXES**

- **Defects that could produce incorrect or misleading exports:** none found in core layout. Every visibly broken layout I created was either blocked (`valid: false`, export refused) or warned. Two small output-quality issues remain: a soft-hyphen break renders without a hyphen, and a suggested `fit_and_clear_text` patch produced a valid but cramped layout. Neither is hidden from a reviewer looking at the preview.
- **Reliability or data integrity:** none found. Revisions, idempotency, snapshot creation and export mapping behaved exactly as described across 16 successful writes and about 15 deliberate failures.
- **Usability limitations:** late validation of unknown composition IDs, codes missing from argument-error text, German-only documentation and `ui_path`, the undocumented `window_frame` scale change, and a default Mac layout that fails validation.
- **Optional creative enhancements:** text box sizing, a subline font, crop control, more fonts, an upscale warning, snapshot pruning, configurable thresholds.

Yes, I would recommend releasing 1.0 once an English version of the automation documentation exists, ideally with synchronous `composition_id` validation in `update_layout`. Neither is a code-correctness blocker. My verdict covers only the local Studio workflow on macOS. I did not test App Store Connect, Document mode, resume, or the iPhone/iPad apps themselves.

## 9. Evaluation transparency

- **Model:** Claude Opus 5.5 (`claude-opus-5-5`).
- **MCP server version:** not reported by any tool I called. The documentation header says "MCP-Server 1.4", matching the 1.4.0 you stated, but I didn't observe it directly.
- **MCP tools used:** `shotforge_get_session_status`, `shotforge_list_inputs`, `shotforge_list_projects`, `shotforge_create_project`, `shotforge_update_layout`, `shotforge_get_job`, `shotforge_preview_project`, `shotforge_validate_project`, `shotforge_export_project`, `shotforge_get_project`. Not used: `shotforge_resume_project` (needs a human picker), `shotforge_prepare_changes`, `shotforge_get_proposal` and `shotforge_open_review` (Document mode), and every `shotforge_app_store_*` tool.
- **Projects created (6):** "Eval Main — Research App Series" (Mac, 3 screens); "Eval T1 — Mid-word break" (Mac, 8 text-only screens); "Eval T2 — Overflow and collision" (Mac, 5); "Eval T5 — Crop threshold and snapshots" (Mac, 3); "Eval T3 — Aspect ratio iPhone" (3); "Eval T3b — Aspect ratio iPad" (1). One further create ("Eval T4 — Missing image") failed as intended and left no project. No existing project was touched, and no input image was deleted.
- **Meaningful revisions:** 5 on the main project (palette, font and copy; window fit; scale micro-fit; `window_frame`; compensating scale), plus 7 edits across the test projects.
- **Previews inspected visually:** main project at revisions 1, 2, 3, 5 and 6 (contact sheets) plus a detail view of screen 2 at revision 4; T1 at 2 revisions; T2 at 2 revisions; T3 iPhone (1); T3b iPad (1).
- **Exports verified:** main project, 3 PNGs, each 2880×1800, RGB, no alpha, mapped to the correct `composition_id` and inspected visually (a downscaled view and a 1:1 crop of screen 2). T3 iPhone, 3 PNGs at 1320×2868, checked for dimensions only.
- **Errors triggered deliberately:** stale revision (update, export); request_id reused with different input; unknown composition_id (update as an async job, preview synchronously); missing image (update and create, both async); invalid layout export; schema `invalid_format`; `unknown_property`; conflicting `style_defaults`/`style_defaults_patch`; unknown project_id; unknown request_id in `get_job`. `busy` occurred incidentally three times.
- **Documentation consulted:** `docs/AUTOMATION.md` (German), read only after Phase 1 and the main creative workflow. No source code, tests or previous reports were read.
- **Read-only filesystem use:** `mdfind`/`ls`/`sips` on the Studio folder, `grep` of snapshot `project.json` files to confirm older versions were intact, and copies of the exported PNGs for viewing.
- **Not verified:** `structuredContent`/`error.data` fields and `retry_after_ms` (my client shows only text); `awaiting_selection` and resume; `screen_range` pagination; `window_size_reference_id`; `reposition_to_fit` and `fit_and_clear_text_alternatives` (never triggered); the below-20% aspect case; session limits; Intel hardware; iPhone/iPad apps.
- **Source of each finding:** discovered from tool descriptions: thresholds, `\n`, snapshots, batching, idempotency. From hands-on experiments: everything in sections 2–4. From documentation only: the conditions for `reposition_to_fit`, JSON-RPC `error.data` structure, session limits. Assumption: an English version of the docs may exist, but I didn't see one.
- **App Store Connect:** completely untouched. No `shotforge_app_store_*` tool was called, no targets were queried, no credentials were requested and no settings or permissions were changed.
