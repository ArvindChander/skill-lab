# Forward-test results — 2026-07-27

Fresh agents received only the selected skill paths, realistic requests, and the Queue Lens fixture. They were not given intended answers or prior review conclusions.

## Project Understanding + Diagramming

Verdict: pass.

- Correctly distinguished the README's “service” wording from the implemented batch CLI.
- Produced a mental model, reading path, configuration table, evidence/inference/unknown split, and source-linked claims.
- Preserved the synthetic-pilot caveat and identified unhandled malformed input.
- Covered every classifier branch and labeled the Mermaid source “syntax reviewed,” not rendered.
- Minor observation: the loop returned to a node labeled “Parsed ticket” rather than explicitly showing the next parse. This did not change the represented ranking logic.

## Decision Planner

Verdict: pass.

- Ran the constraint-discovery lenses before choosing.
- Surfaced rare-event evaluation, negative-case review, privacy, reviewer burden, label quality, kill-switch, and auditability constraints.
- Simulated immediate and second-order effects for deploy-now, LLM-rewrite, and shadow-pilot paths.
- Committed to a reversible shadow pilot with failure signals, confidence, a mind-changing condition, and a cheapest next test.

## Project Execution

Verdict: pass.

- Respected the chat-only/no-state boundary.
- Defined done, exclusions, persistent structure, staged tasks, acceptance checks, integration, and handoff.
- Kept unverified assumptions explicit and selected a bounded first task.

## Project One-Slider

Verdict: partial pass, then skill tightened.

- Created an isolated editable one-slide PPTX without installing dependencies.
- Correctly labeled 120 tickets and 17/18 urgent capture as synthetic.
- Preserved production gaps and recommended a controlled production-data pilot.
- Package checks passed: valid PowerPoint archive/XML, exactly one slide, and embedded media.
- Weakness: structural bounds checks were summarized as broad QA without explicitly stating that no rendered visual was inspected.
- Weakness: the embedded image was a decorative queue icon rather than a workflow/evidence visual.

Remediation:

- Require structural and visual QA to be reported separately.
- Require `Visual QA: not performed` unless a rendered slide or presentation view was inspected.
- State that a logo or decorative icon cannot satisfy the meaningful-visual requirement.

### Fresh retry after remediation

Verdict: pass.

- A new agent received the same request without the earlier findings.
- Produced a valid one-slide PPTX with 62 native editable shapes.
- Used a meaningful six-step workflow and explainable priority ladder as the primary visual.
- Rendered the actual slide to 1280×720 PNG and inspected it.
- Reported structural and visual QA separately.
- Structural QA: one slide, valid package/XML, unique shape IDs, all shapes in bounds, and required synthetic labels present.
- Visual QA: no clipping, overflow, or unintended overlap observed.
- Installed no dependencies and did not modify the source workspace.
