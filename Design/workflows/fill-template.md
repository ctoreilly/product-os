# Fill a fixed-structure template

Use this when the requester names a template whose structure is already fixed, a release deck, a quarterly review, a standard one-pager, and supplies the variable content. The job is to put the right content in each slot and flag what does not fit, not to redesign. When no fixed template matches the request, generate from the brief through the `brand-assets` skill instead.

## What each fixed template defines

A fixed template is a file in `templates/` (or a source file in `examples/correct/` with a section in `templates/`) that carries a slot schema. The schema has three parts:

- **Fixed structure:** the number of slides or sections, their order, and which layouts are locked.
- **Slots:** each variable field, with its name, type (headline, body, bullet list, number, image, quote), length limit, and whether it is required.
- **Fill rules:** what happens when a required slot is empty, when content runs over its limit, and any slot that must come from a particular source (for example, proof only from `Context/messaging/proof-library.md` rows marked Approved).

If the named template has no slot schema yet, write one from the template's structure before filling, show it to the requester, and save it into the template once they accept it.

## Steps

1. **Identify the template.** Match the request to a file in `templates/`. If two could fit, ask one question to choose.
2. **Load in order.** `design.md`, the template, any recipes its slides use, then the slot schema.
3. **Map inputs to slots.** List every slot and the input that fills it. Mark each as filled, missing, or over limit.
4. **Resolve gaps before building.**
   - A missing required slot is asked for, all missing slots in one question. Do not invent content to fill it; a placeholder in a shipped asset is a defect.
   - A missing optional slot is dropped, and the layout closes the gap as the template allows.
   - Content over its limit is cut to fit, and the cut is shown to the requester rather than silently made.
   - Content that does not fit any slot is listed back as unused, with a suggestion of where it could go.
5. **Fill.** Write each slot in the brand voice (`voice/`), using token names for every value. Never alter a locked layout to make content fit; shorten the content.
6. **Check.** Run `scripts/validate.py` on HTML or PowerPoint output and the template's own checklist. Fix every violation or name why it stands.
7. **Report.** Deliver the asset with a short list of: slots filled from inputs, slots cut or shortened, slots dropped, and unused input.

## When the template itself is the problem

If the same slot overflows or goes empty on most fills, the schema is wrong, not the content. Tell the owner which slot and propose the change to the template rather than working around it each time.
