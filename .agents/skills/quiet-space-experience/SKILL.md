---
name: quiet-space-experience
description: Review and build optional browser-only soundscape, low-pressure puzzle and calm activity experiences with accessible controls, privacy and honest health claims.
---

# Quiet Space experience

## Scope
Use for AARAMORA's optional calm activities such as locally synthesized ambience, simple puzzles and private reflection. This is an editorial and interaction-quality skill, not a health intervention or treatment protocol.

## Audio requirements
1. Audio must start only after an explicit user action. Never autoplay.
2. Provide visible start, pause/resume and stop controls. Provide a usable volume control and a clear status message.
3. No external audio stream, remote media host, tracking, account, download or audio upload is needed.
4. Use original or appropriately licensed audio only. Record provenance and rights for any media asset.
5. Do not market 432 Hz, 528 Hz, binaural beats, alpha/theta/delta or other frequency labels as brain-relief, healing, trauma release, sleep treatment or cognitive enhancement.
6. State that sound preference differs. Invite the user to keep the volume low and stop if uncomfortable.
7. Make the experience optional and provide an equally useful non-audio path.
8. Respect assistive technology and ensure the player works by keyboard without a visual-only status.

Research boundary: systematic reviews do not establish one universal consumer "brain relief" frequency or listening schedule. A February 2026 review of 10 trials in young adults reported possible small-to-moderate benefits in some domains, but noted small samples and substantial heterogeneity; 2025 stress-management and 2023 brainwave-entrainment reviews reported equivocal or inconsistent findings. Keep the evidence balanced and link to reviews rather than turning them into product claims:
- https://doi.org/10.1017/neu.2026.10057
- https://pubmed.ncbi.nlm.nih.gov/37205669/
- https://www.tandfonline.com/doi/full/10.1080/18387357.2024.2374759

## Puzzle requirements
- No timer, leaderboards, streaks, points, public scores, failure sounds or forced completion.
- Make every tile or answer keyboard-operable with a visible focus indicator and accessible label.
- Provide a reset and a no-pressure reveal/hint.
- Explain that it is an optional puzzle, not a cognitive test or therapy.

## Privacy and architecture
- Keep the product static HTML/CSS/JavaScript.
- Do not add a chatbot, model, backend, analytics, remote API, account, profile or storage of wellbeing entries.
- Keep user-entered reflection text in page memory only; do not write it to localStorage, sessionStorage, IndexedDB or network requests.
- Make clear that no person or service reads the notes.
- Provide a visible clear/reset action.

## Review checklist
Check autoplay, volume default, keyboard access, focus, status announcements, screen reader labels, reduced motion, responsive layout, offline/service-worker behavior, external requests, data persistence and medical claims. Never claim that a sound or puzzle heals, resets the brain or treats a condition.
