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

## Photographic assets and editorial layout update

The follow-up photo pass replaces the four SVG illustrations previously used in the Relationship Corner hero and editorial story cards with photographer-shot Unsplash images. The page displays photographer credits and an explicit note that the people pictured are not AARAMORA users, staff, or contributors.

| Placement | Photographer | Photo |
|---|---|---|
| Hero | JD-Photos | [A couple sitting together on a sofa](https://unsplash.com/photos/a-couple-sitting-together-on-a-sofa-QUYTz7c0dos) |
| Consent and boundaries feature | Vitaly Gariev | [Two people enjoying coffee at an outdoor cafe](https://unsplash.com/photos/two-people-enjoying-coffee-at-an-outdoor-cafe-dTLIHSWyhmc) |
| Communication and reflection | Hannah Olinger | [Woman writing by a window](https://unsplash.com/photos/woman-sitting-in-front-of-black-table-writing-on-white-book-near-window-NXiIVnzBwZ8) |
| Support and repair | Alexander Mass | [Two people walking through autumn leaves](https://unsplash.com/photos/two-people-walking-through-autumn-leaves-with-motion-blur-68TyR_qjyho) |

The four source images are described by their photographers as free to use under the [Unsplash License](https://unsplash.com/license). Attribution is not required by that license, but the site credits each photographer and links back to Unsplash. Image use is illustrative only: it does not imply that the pictured people endorse AARAMORA, use the platform, or represent a member story. The Unsplash license does not automatically resolve separate publicity, privacy, trademark, or other third-party rights for every context; any later use as a testimonial, campaign endorsement, or personal case example requires separate rights review.

The existing Content Security Policy now permits images from `https://images.unsplash.com` and does not broaden other resource directives. The page preconnects to that image host, provides descriptive alt text and responsive crops, and retains the current local-only behaviour of the relationship tools.

The story section now uses an asymmetric editorial feature card beside two supporting cards on wide screens, stacking cleanly on mobile. Photo credits remain visible in both standard and Tonight Mode, and reduced-motion preferences disable hover zoom.


## Relationship problem library and practical tools

**Follow-up implementation:** `feat/relationship-problem-library`  
**Status:** Research-informed draft for review; no clinical or safeguarding sign-off is implied.

The Relationship Corner now includes a searchable guide to 15 situations:
- escalating arguments, pursue–withdraw loops, recurring disagreements, and feeling unheard;
- jealousy and reassurance loops, broken trust, and apologies without sustained change;
- household labour and mental load, money conflict, different desire/affection, and long-distance communication;
- family boundaries, different future plans, breakup uncertainty, and digital control/coercion.

Each guide includes what the situation may look like, what may help when both people can participate freely and safely, what can make it worse, and an optional example phrase. The guidance is not a diagnosis, guarantee, or instruction to stay or leave.

Six original AARAMORA learning organisers have been added: a four-part argument decoder, repair receipt, mental-load map, distance agreement, closeness menu, and conflict reset. They are explicitly described as unvalidated educational prompts.

A curated reading shelf links to three books, peer-reviewed papers, a professional position statement, practitioner articles, and WHO/safety references. The new evidence/methodology note is `docs/RELATIONSHIP_PROBLEM_LIBRARY_RESEARCH.md`. The note records source limits, sample caveats, safety boundaries, and copyright policy. No article or book text is reproduced.

Problem search and category filtering run locally in the browser. The input is not saved or sent. The script is included in service-worker precache and cache version incremented to v13.

The safety-oriented problem card explicitly avoids joint communication exercises and couples counselling as the default where coercion or abuse is present. It directs visitors to private support and preserves the existing 112 and Tele-MANAS 14416 information.


## Relationship foundations and life-wide guidance

The Relationship Corner adds ten expandable guides covering loyalty/agreements, boundaries/autonomy, social-media behaviour, friendships and family circles, trust/privacy, care/responsiveness, romance/affection, sexual wellbeing/consent, life transitions, and relationship-maintenance rituals.

The new original worksheet is the Relationship Agreement Refresh. It guides discussion through topic definition, each person's meaning, freely chosen agreement, practical actions, review timing, and the right to revise. It is not a contract or validated tool and must not be used in coercive or unsafe situations.

The visitor-facing distinctions include:
- Loyalty is not possession; agreements must be voluntary and can be revisited.
- Privacy is not automatically secrecy; passwords and constant location access are not proof of love.
- Public relationship performance is not a substitute for private care.
- Support includes both emotional responsiveness and practical responsibilities.
- Fairness is not always identical task division; capacity and care responsibilities matter.
- Consent is ongoing and can be withdrawn; marriage, relationship status or prior consent does not create entitlement.
- Relationships need agreement updates as circumstances change.
- Each partner should be able to retain friendships and trusted support.

The curated reading shelf was expanded from 11 to 22 references, including relationship-maintenance reviews, digital boundary and surveillance research, friendship-network research, sexual consent guidance, life-transition research, relationship-structure literature, and a 2026 Cambridge Handbook chapter on sexuality. All summaries are original and source-linked; no book, article, blog, commercial worksheet or proprietary instrument is reproduced.

The ten-topic section and 22-item shelf are covered by new regression tests. The page remains an educational prototype, and clinical/safeguarding review is still pending.
