# Relationship Corner UI and visitor-path update

**Date:** 15 December 2026  
**Implementation branch:** `feat/relationship-corner-final-polish`  
**Status:** Review candidate. Not a clinical or safeguarding sign-off.

## Experience structure

The Relationship Corner now follows this visitor sequence:

1. Editorial introduction with direct actions to the safety check and the existing 40-concept glossary.
2. The existing four-question, non-scored safety check.
3. Separate India support routes for immediate danger (`112`) and mental-health support (`Tele-MANAS 14416`). Tele-MANAS is explicitly identified as not being a specialist domestic-violence service.
4. Four choice-based pathways into the existing safety check, glossary, reflections, and practical next-step guide.
5. Three illustrated editorial cards, four short principles, and the restrained ivory/forest/sage/clay/lilac palette.
6. Existing Reflections and Glossary destinations.
7. Source and review links, followed by ten plain-language FAQs.

## Content and safety boundaries

- The safety questions, answer options, client-side result logic, submit/reset controls, existing warning, and original page script are preserved.
- The safety check is not a validated intimate-partner-violence assessment, risk score, or certification of safety.
- The three reflection tools remain original, optional, unvalidated educational prompts. They must not produce diagnoses, cutoffs, partner ratings, compatibility results, risk scores, or stay/leave recommendations.
- An unanswered safety question is not interpreted as No.
- A Yes or Not sure response continues to prioritise private support rather than couple-repair exercises.
- Attachment protest remains a descriptive educational phrase, not a formal diagnosis. A delayed reply alone cannot establish a person's motives or feelings.
- Trauma bonding is reserved for harmful dynamics involving abuse, control, fear, manipulation, or severe neglect. It must not be applied to ordinary longing or breakup grief.
- Consent, privacy, autonomy, and the right to say no remain central. Couple exercises are for situations where both people can participate safely and freely.
- The page does not add answer persistence, server submission, analytics, incident-detail collection, or partner contact.
- Quick Exit is not described as deleting browser history, device records, or network logs.
- No new India support number or unverified referral was added.

## Sources and review links

The visitor-facing page links to:
- `docs/RELATIONSHIPS_RESEARCH.md` for the evidence summary, interpretation cautions, and safety boundaries.
- `docs/RELATIONSHIP_CONCEPT_CONTENT_MAP.md` for the 40-term structure and writing cautions.
- `/trust#review-register` for current page-level review status.

Clinical and safeguarding review remains pending. This UI pass does not change that status.

## Regression coverage

The Relationship Corner regression test checks:
- The single H1 and hero actions.
- All four original safety question IDs and form controls.
- The original safety limitation and Quick Exit warning.
- Separate `112` and `14416` support routes and their descriptions.
- Four visitor pathways and ten FAQ entries.
- Links to the 40-concept glossary and optional reflections.
- Research and review links.
- Tonight Mode, mobile layout, and reduced-motion rules.
- No storage, network submission, or beacon APIs in `js/relationships.js`.

The test suite and Vercel preview must pass, followed by human visual review at mobile and desktop widths, before merge. Production deployment is a separate release step.
