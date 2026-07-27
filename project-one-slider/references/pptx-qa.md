# PPTX quality assurance

## Structural checks

- Open the package successfully as a ZIP/Office document.
- Count slide XML files and confirm exactly one.
- Confirm relationships resolve and intended media files exist.
- Confirm slide size is 16:9.
- Confirm no shape extends beyond slide bounds.

## Visual checks

Render to PNG/PDF or inspect in a presentation viewer when available:

- No clipped, overlapping, or overflowing text.
- No long badge/status label dominates surrounding content.
- No tiny footnotes required to understand the slide.
- Architecture is readable in roughly ten seconds.
- Alignment and spacing are consistent within component classes.
- Images have appropriate resolution and are not stretched.
- Contrast is sufficient and color is not the only signal.

## Content checks

- Exactly one outcome-oriented headline.
- Problem is understandable without repository knowledge.
- Solution is specific to the inspected project.
- Metrics, status, and impact trace to cited evidence.
- Uncertainty is visible rather than converted into a positive claim.
- Next steps are concrete and prioritized.

Report structural and visual validation separately.

Never infer visual success solely from valid XML, shape coordinates, or archive integrity. Those checks cannot detect text overflow, poor wrapping, illegible type, or weak composition without a rendered/viewed slide.
