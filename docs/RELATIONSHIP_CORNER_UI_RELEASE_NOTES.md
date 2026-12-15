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


## Green / yellow / red flags and shared site design · 16 December 2026

### Relationship Corner
- Added a three-column flag spectrum: green flags for healthy behaviour, yellow flags for patterns needing attention, and red flags for coercion, fear, control or serious harm.
- Added a boundary-response guide showing how to interpret a response after a boundary is stated, plus practical do/don't cards.
- Added seven source cards for government, safety, consent, healthy-relationship and practitioner education, bringing the curated Relationship Corner reading shelf to 29 sources.
- The copy explicitly says a flag is not a diagnosis or score. A single delayed reply or social-media interaction does not prove a person's motive; serious harm does not need to be repeated before someone can seek support.
- The red-flag material does not recommend confrontation or joint communication exercises as a default. Existing India routes remain: 112 for immediate danger and Tele-MANAS 14416 for mental-health support (not a specialist domestic-violence service).

### Shared Signal Editorial system
- All 19 main/draft pages, plus 404/offline utility pages, load the shared `site.css`; the new shared layer therefore updates common navigation, page titles, cards, buttons, standard page heroes, and reusable feature panels across the site.
- The visual direction takes cues from the supplied mobile references: deep navy feature surfaces, emerald/cyan signal accents, numbered cards, bold scannable headings, luminous but restrained highlights, and vertical mobile stacking.
- AARAMORA's existing Sandhya paper/forest/sage/gold identity remains the base. The homepage and Relationship Corner retain their page-scoped hero directions; other standard page heroes gain the shared dark signal surface.
- New reusable utilities include `.signal-panel`, `.signal-grid`, `.signal-card`, `.signal-rank`, `.signal-chip`, `.signal-track`, and `.signal-image-frame`.
- Shared cards receive restrained elevation and hover/focus feedback. No social feed, fake likes, follower counts, autoplay, streaks, mandatory progress, analytics, or user scoring is added.
- Keyboard focus remains visible. Hover movement is disabled under `prefers-reduced-motion`. Responsive layouts stack feature cards on smaller screens.
- Service-worker cache has been bumped from v13 to v14 so returning visitors refresh shared styles and flag-guide markup.

### Validation scope
The branch adds regression coverage for the new flag spectrum, source cards, do/don't content, common stylesheet usage across representative site routes, and cache version. Automated checks and a Vercel preview must pass before merge. Clinical and safeguarding review remains pending.


## Age-stage relationship guidance · 16 December 2026

- Added an age-aware relationship section for 14–18, 18–24 and 24+. These bands are editorial navigation aids, not scientific cut-offs, maturity tests or Gen Z personality claims. Visitors at transition ages are told to use the neighbouring guide that fits their context.
- The 14–18 section is non-explicit and focuses on first relationships, identity, school and peer pressures, digital pressure, image safety, boundaries, breakups and trusted-adult support. It does not teach sexual techniques or encourage minors to handle coercion, threats or image pressure alone.
- The 18–24 section covers situationships, unclear commitment, ghosting/breadcrumbing, dating-app fatigue, constant-contact pressure, social-media jealousy, long-distance, study/work changes, financial dependence and mismatched relationship pace.
- The 24+ section covers work schedules, shared future decisions, finances, household and mental labour, family/caregiving, parenting, changing intimacy and repeated repair delays. It avoids assuming marriage, cohabitation, parenting or a 50/50 task split.
- Added three original unvalidated learning prompts: Pause / Share / Choose; Clarity / Pace / Choice; Notice / Share / Review. Added the non-scored 4C reality check: Clarity, Consent, Consistency and Care.
- Added 10 age-stage references, bringing the Relationship Corner reading shelf to 39 sources. Research summaries state sample and setting limits, including the 14-person situationship study, pandemic-specific household fairness study, 8-study financial communication research and 165,039-person relationship satisfaction meta-analysis.
- The page explicitly says that age groups and Gen Z are not uniform, and that coercion, threats, stalking, violence, sexual pressure and isolation should not be handled as ordinary communication problems.
- Service worker cache increased from v14 to v15. Tests now assert 39 reading sources and verify age-specific safeguards and sources.
- Clinical and safeguarding review remains pending.


## Insecurity, possessiveness, love marriage and family opposition · 16 December 2026

### Problem library
- Reframed the existing reassurance card as **Insecurity, fear of rejection, and repeated reassurance-seeking**. It differentiates an internal fear from the evidence of what happened, suggests proportionate reassurance, broader support and individual help where needed, and does not diagnose attachment style.
- Added **Possessiveness, jealousy, and controlling behaviour**. It explicitly separates jealousy as an emotion from controlling actions such as password demands, location surveillance, isolation, threats or punishment for boundaries.
- Added **Family opposition to a love marriage**, with safe family conversation guidance and a link to the India-focused module. The page distinguishes practical concerns from discrimination, coercion or threats.

### India-focused love marriage module
- Added a dedicated section covering couple readiness, inter-caste family pressure, inter-religious expectations, a staged family conversation, safety, adult autonomy and general legal information.
- The couple-readiness prompts cover free choice, commitment, faith and identity, rituals, food, children, finances, housing, care responsibilities and outside support.
- Inter-caste content covers endogamy expectations, caste identity, social status, family networks, discrimination and how to respond to casteist comments without asking one partner to absorb abuse.
- Inter-religious content covers worship, festivals, fasting, food, conversion expectations, children, names, funerals and the right to maintain belief without coercion.
- Family conversation is suggested only when safe. The guide does not recommend family mediation or confrontation when threats, confinement or violence are present.
- The legal panel links the official Special Marriage Act, NALSA legal-aid information and relevant Supreme Court judgments. It explains the Special Marriage Act Sections 4–7 conditions, 30-day residence and notice/publication procedure, and 30-day objection period on Section 4 grounds. It explicitly warns that notice/publication can have privacy implications and says to obtain current local legal advice before taking procedural steps.
- The page states that Supreme Court directions for Special Cells/helplines and safe houses do not prove that any particular local service is currently operational. Immediate danger is routed to 112. Tele-MANAS is not described as legal or specialist domestic-violence support.
- The India section is expressly for adults who are legally eligible to marry and freely choose each other; it is not a guide to underage marriage.

### Reading shelf
The Relationship Corner reading shelf grows from 39 to 48 linked sources:
- Adult attachment insecurity review (Overall, Pietromonaco and Simpson, 2022).
- Couple daily-diary study of reassurance-seeking and trust (Evraire, Dozois and Wilde, 2022; 110 heterosexual couples).
- Inter-caste/community family negotiation research (Rafiq and Sen, 2024).
- India inter-religious marriage wellbeing qualitative study (Cyriac et al., 2026; 20 purposively sampled married individuals).
- Supreme Court judgments: Shafin Jahan (2018), Laxmibai Chandaragi (2021), Shakti Vahini (2018).
- Official India Code text of the Special Marriage Act, 1954.
- NALSA free legal-aid information.

### Safeguarding and review
- The page distinguishes family disagreement from coercion, confinement, forced marriage, threats, stalking or violence.
- It does not tell anyone to marry, separate, convert, leave home or cut off family.
- It does not use the relationship content as a diagnostic test or legal opinion.
- Qualified clinician, safeguarding specialist and Indian legal reviewer sign-off remains pending before public release.


## Production layout correction · 16 December 2026

- Post-merge verification found that only 11 of the 48 Relationship Corner reading references were children of `.reading-shelf-grid`; 37 were siblings outside the grid due to an early closing `</div>`.
- Moved the closing tag so all 48 reading cards share the same responsive grid. No source text, links, page claims or safety guidance were changed.
- Strengthened the homepage regression suite to assert both 48 cards in the reading section and 48 cards inside the grid container.
- Bumped the service-worker cache from v16 to v17 to refresh returning visitors.


## Quiet Botanical Editorial visual refresh · 16 December 2026

- Added the page-scoped stylesheet `assets/css/relationship-visual-refresh.css`.
- Added warm-paper, forest, sage, mineral-blue, clay and soft-plum design tokens, plus distinct surface treatments for the problem library, India guide, foundations, agreement studio, age-stage cards, toolkit and reading shelf.
- Added four credited Pexels photographs for age-stage and India-guide context. All are illustrative, carry descriptive alt text, explicit dimensions and lazy loading.
- Added `images.pexels.com` to the image Content Security Policy and preconnected the image host. No new JavaScript, analytics or tracking was added.
- Added the new stylesheet to the service-worker core cache and increased the cache version from v17 to v18.
- Added regression coverage for the page CSS, image credits/alt text, image-host policy, palette tokens, responsive breakpoints, Tonight Mode and reduced-motion handling.
- Recorded the full palette, layout rules, source credits and design-reference provenance in `docs/RELATIONSHIP_CORNER_DESIGN_DIRECTION.md`.
- The visual review uses high-level principles from VoltAgent/awesome-design-md (Oura, Anthropic and Airbnb analyses) without copying third-party identity assets, fonts or components.
- Manual screenshot, zoom, keyboard and assistive-technology review remains pending.
