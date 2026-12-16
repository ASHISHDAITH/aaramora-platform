# Homepage image notes

The three homepage pathway cards now use free-to-use Pexels photographs loaded from the Pexels CDN. They are stock photographs, not AARAMORA visitors, clinicians, service providers or verified service locations. They must not be presented as endorsements or evidence of service availability.

- Understand — Ron Lach, [Open Books Lying on Desk](https://www.pexels.com/photo/open-books-lying-on-desk-9871139/) — https://images.pexels.com/photos/9871139/pexels-photo-9871139.jpeg
- Try something small — Thirdman, [A Person Watering a Plant](https://www.pexels.com/photo/a-person-watering-a-plant-7659467/) — https://images.pexels.com/photos/7659467/pexels-photo-7659467.jpeg
- Find a person — Vitaly Gariev, [A couple sitting on a couch talking to a therapist](https://www.pexels.com/photo/a-couple-sitting-on-a-couch-talking-to-a-therapist-23496508/) — https://images.pexels.com/photos/23496508/pexels-photo-23496508.jpeg

Pexels marks each source photograph as free to use. Review the [Pexels licence](https://www.pexels.com/license/) before reuse. The photos are served remotely, not stored as local repository assets, so viewing the homepage makes requests to Pexels. The service worker cache was advanced to v30; remote Pexels images are not added to the same-origin precache.

The lower Optional Pause images remain the existing local assets `assets/home/relaxation.webp` and `assets/home/encouragement.webp` unchanged.

## Sitewide page illustrations · 16 December 2026

The following AARAMORA-authored SVG illustrations were created for this sitewide visual system. They are original abstract visual assets, not stock images, documentary photographs, maps, real people, facilities or service-provider representations.

- `assets/illustrations/support-path.svg` — Get Help: an open doorway, winding garden path and two small abstract figures. It does not depict real people or a support facility.
- `assets/illustrations/pune-directory.svg` — Access Map: a stylised city directory and pin. It is not a geographic map, route or statement of current service capacity.
- `assets/illustrations/community-circle.svg` — Community: an abstract concept visual. The page remains clearly marked as a future, non-live concept.
- `assets/illustrations/gentle-pause.svg` — Gentle Activities: an optional garden-pause cue, not a treatment promise.
- `assets/illustrations/privacy-fold.svg` — Privacy: a paper-and-lock metaphor, not a guarantee of complete confidentiality or security.
- `assets/illustrations/evidence-shelf.svg` — Research: an open-book/reference visual, not a research outcome.
- `assets/illustrations/tools-desk.svg` — Tools: a blank notebook, pencil, paper clip and plant, representing optional worksheets without showing user data.
- `assets/illustrations/trust-ledger.svg` — Trust: a blank open ledger with review rows, not an accreditation seal or clinical endorsement.
- `assets/illustrations/womens-wellbeing.svg` — Women's Health: abstract botanical body-awareness imagery, not a medical condition illustration.
- Existing local `assets/safe-corner.svg`, `assets/thought-river.svg`, `assets/illustrations/journal.svg` and `assets/illustrations/garden.svg` are reused on relevant pages.
- `assets/healing-garden.svg` — Understand: an original layered garden with a winding path, stepping stones and varied plants. It represents different ways to explore information, not a promise of healing.
- `assets/illustrations/wellbeing-guide-sprite.svg` — Understand: ten small, original decorative motifs paired with the existing native guide accordions. Visible guide text remains the accessible label; the icons do not diagnose or encode a clinical status.
- The About page uses the existing AARAMORA reading-library still-life image, already used as the brand-film poster. It is not presented as a real visitor or clinician.

All new illustrations are local first-party files, contain no external image requests or tracking code, and are precached by the service worker. Keep the page-specific explanatory text alongside each abstract visual.

## Understand and page-art refinement · 17 December 2026

- The Get Help, Tools, Trust and Understand illustrations above were refined as original local SVG artwork. The ten guide-specific symbols are also first-party, decorative SVG art.
- Open Meadows and Selfmora were reviewed as visual references, including their stated CC BY 4.0 terms. No images or artwork from either source were selected or copied, so no third-party image attribution was added.
- The service worker precaches the new guide sprite under cache `aaramora-support-v28`. No external image host or image dependency was introduced.

## Homepage pathway artwork · 17 December 2026

- Replaced the three photo-style pathway-card assets with newly drawn local SVG illustrations for Understand, Try something small and Find a person.
- The artwork is first-party, decorative and cached under `aaramora-support-v29`. The existing alt-empty, aria-hidden treatment remains because the adjacent pathway text supplies each link's accessible name.
- The two optional pause photographs are unchanged; no external image provider or image attribution was added.


## Real photography update · 17 December 2026

The following page-specific photographs replace the decorative SVG hero artwork. They are illustrative stock photographs, not AARAMORA staff, visitors, clinicians, partner organisations or service locations. Images are loaded directly from Pexels CDN; this creates a request to Pexels when the relevant page is viewed. Check the linked photo page and Pexels licence before any future reuse.

- Get Help — [SHVETS production, Two women in a therapeutic session](https://www.pexels.com/photo/concentrated-female-psychologist-consulting-patient-in-office-7176320/) — https://images.pexels.com/photos/7176320/pexels-photo-7176320.jpeg
- Understand — [Anastasiia Chaikovska, A Portrait of a Woman in Sunlight](https://www.pexels.com/photo/a-portrait-of-a-woman-in-sunlight-17490386/) — https://images.pexels.com/photos/17490386/pexels-photo-17490386.jpeg
- Tools — [Annushka Ahuja, A Woman Writing on the Notebook](https://www.pexels.com/photo/a-woman-writing-on-the-notebook-8055496/) — https://images.pexels.com/photos/8055496/pexels-photo-8055496.jpeg
- Trust — [Hanna Pad, Laptop and Financial Documents on Desk](https://www.pexels.com/photo/marketing-person-laptop-technology-6801649/) — https://images.pexels.com/photos/6801649/pexels-photo-6801649.jpeg

Pexels states its photos are free for commercial use under the Pexels licence. Its restrictions include not implying endorsement by depicted people or brands and not redistributing standalone copies. See [Pexels licence](https://www.pexels.com/license/) and [Pexels terms](https://www.pexels.com/terms-of-service/).


## Homepage final photographic finish · 17 December 2026

The current homepage uses real Pexels photography in its three main pathway cards and the two secondary discovery cards. These are stock photographs and do not depict AARAMORA users, clinicians, service providers or verified service locations. Never imply endorsement by the people pictured.

- Relationship Corner — Ron Lach, [A couple having a conversation in the living room](https://www.pexels.com/photo/a-couple-having-a-conversation-on-the-living-room-8834622/) — https://images.pexels.com/photos/8834622/pexels-photo-8834622.jpeg
- Reading Library — Book Hut, [Cozy Open Book with Warm Sunlight](https://www.pexels.com/photo/cozy-open-book-with-warm-sunlight-35540608/) — https://images.pexels.com/photos/35540608/pexels-photo-35540608.jpeg

These two photographs are served from the Pexels CDN as part of the website. The existing CSP already permits `https://images.pexels.com`. Pexels permits photos to be used on websites and modified; do not redistribute source files as standalone stock or imply endorsement. Source and licence: [Pexels photo pages](https://www.pexels.com/) · [Pexels licence](https://www.pexels.com/license/) · [Pexels terms](https://www.pexels.com/terms-of-service/).

The discovery images use intrinsic width/height and lazy loading. They are decorative within cards whose headings and adjacent copy carry the link meaning. Alt text describes the photographic scene without claiming the people are actual service providers.


## Homepage visual refinement · 17 December 2026

The Relationship Corner discovery image was replaced with KATRIN BOLOVTSOVA's Pexels photograph of two adults talking comfortably on a sofa: https://www.pexels.com/photo/cheerful-young-diverse-couple-relaxing-on-couch-at-home-4049510/ . The Reading Library discovery image was replaced with Laxman Khadka's Pexels photograph of a naturally lit reading nook with books and plants: https://www.pexels.com/photo/cozy-reading-nook-with-natural-light-and-plants-36051516/ . Both are free-to-use Pexels photographs. They are illustrative stock scenes, not AARAMORA users, providers, testimonials or partners. Do not imply endorsement. See https://www.pexels.com/license/ and https://www.pexels.com/terms-of-service/.

The Pexels source URLs are remote CDN assets, not local image files. The images are lazy-loaded, have intrinsic dimensions and are cropped inside fixed-ratio image windows. The page adds a Pexels preconnect hint to reduce connection setup time when the lower-page images are requested.
