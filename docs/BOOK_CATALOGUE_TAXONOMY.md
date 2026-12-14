# Book Catalogue Taxonomy

**Status:** Proposed information architecture. It has not been applied wholesale to the 49 existing records.  
**Machine-readable companion:** `data/reading-library-taxonomy.json`

## Why the catalogue needs separate facets

Retail bookshops show that Religion, Spirituality, Philosophy, Psychology, Relationships and Poetry are useful discovery shelves. Indian specialist catalogues show the importance of language, author, series and text-family navigation. Library catalogues foreground title, author, publisher, year, ISBN, subject and physical holdings.

AARAMORA should combine the useful parts while remaining a source-linked reading library rather than a checkout store. Do not collapse all material into one generic category called “spiritual”.

Keep these fields separate:

- **Tradition:** a source-supported tradition or community context.
- **Text family:** the work family or corpus, not a guessed denomination.
- **Subject:** topic or discipline, independent of tradition.
- **Content form:** primary text, translation, commentary, devotional, practice guide, academic article, audio, video, folio or portal.
- **Language:** language of the content.
- **Script:** writing system used. Language and script are not the same field.
- **Edition/translation:** publisher, translator, editor, recension, publication year, format and stable identifier.
- **Access:** read online, borrow, download at source, discovery-only, physical holding or purchase from publisher.
- **Rights:** verified public domain, verified open licence, source restricted, item-specific, copyrighted or unknown.

## Tradition-specific outline

### Hindu traditions
- Vedas and Vedic recensions.
- Upanishads.
- Bhagavad Gita and commentaries.
- Itihasa: Ramayana and Mahabharata.
- Puranas.
- Agamas and Tantras.
- Vedanta and other philosophical schools.
- Yoga and Darshana.
- Bhakti, devotional poetry and saint literature.
- Stotra, prayer and chant.
- Dharma, ethics and practice.

### Buddhist traditions
- Pali Canon: Sutta, Vinaya and Abhidhamma.
- Theravada texts and commentaries.
- Mahayana sutras.
- Vajrayana and Tibetan texts.
- Zen and Chan.
- Buddhist philosophy and scholastic works.
- Meditation and practice manuals.
- Buddhist history and biographies.

### Jain traditions
- Agamas and canonical literature.
- Tattvartha and philosophical works.
- Prakrit and Sanskrit Jain literature.
- Commentaries and scholastic works.
- Stavan, prayer and devotional literature.
- Ethics, conduct and practice.

### Sikh traditions
- Guru Granth Sahib Ji.
- Dasam Granth literature, with edition/source explicitly identified.
- Gurbani, Kirtan, Paath and recitation.
- Janamsakhi and Sikh history.
- Rehat and community practice.
- Sikh philosophy and commentary.

### Islamic traditions
- Qur'an Arabic text and recitation.
- Translations of the meanings, with translator and language identified.
- Tafsir and Qur'anic studies.
- Hadith collections and commentary.
- Seerah and prophetic biography.
- Fiqh and legal scholarship.
- Aqidah and theology.
- Dua, Adhkar and devotional practice.
- Sufism and spiritual literature.
- Islamic history and intellectual traditions.

### Christian traditions
- Bible editions and translations.
- Deuterocanonical and Apocryphal literature, with the relevant tradition identified.
- Biblical commentary and study.
- Theology and doctrine.
- Liturgy, prayer and hymnody.
- Patristic and historical writings.
- Devotional and practice literature.
- Church history.

### Jewish traditions
- Tanakh: Torah, Nevi'im and Ketuvim.
- Mishnah and Talmud.
- Midrash and rabbinic literature.
- Halakhah and legal writing.
- Siddur, liturgy and prayer.
- Commentary and interpretation.
- Jewish philosophy and history.

### Other traditions
- Zoroastrian: Avesta, prayer/ritual and historical commentary.
- Bahá'í: scripture/writings, commentary, history and devotional literature.
- Taoist: classics and commentary.
- Shinto: texts, chronicles and practice.
- Indigenous/community traditions: community-authored publications and documented oral traditions.
- Interfaith: comparative religion, interfaith dialogue and academic religious studies.

## General shelves

1. Literature & Humanities: fiction, poetry, essays, classics, history, biography, philosophy and reference.
2. Religion & Spiritual Traditions: tradition, text family, practice, commentary, language and script.
3. Mind & Wellbeing: psychology, self-help, relationships, stress/emotions, workbooks and research.
4. Learning & Reference: open textbooks, study guides, encyclopedias, research and language learning.
5. Archives & Source Collections: manuscripts, digital libraries, catalogues, audio, video and articles.

## Recommended card information order

1. Correct portrait image or explicitly labelled AARAMORA/category artwork.
2. Native title when available, followed by readable display title.
3. Author, translator, editor, institution or contributor with role.
4. Edition, translation, volume or part statement.
5. Language and format.
6. Precise access state and action.
7. Short provenance/rights label; full edition and reuse details remain available.

## Recommended filter order

For the mixed catalogue:
1. Tradition.
2. Text family or subject.
3. Language.
4. Content form.
5. Format.
6. Access method.
7. Edition/translation.
8. Rights/availability.

For general literature, replace tradition-specific facets with genre, author, language, period and literary form. Avoid showing irrelevant religious facets to someone browsing fiction.

## Religious-text identity safeguards

- Do not infer a school's or denomination's canon from a portal's broad subject list.
- Qur'an Arabic text, translations of meanings, tafsir and audio recitation are separate records/forms.
- A Bible edition needs the translation and, where relevant, the canon/tradition.
- Tanakh, Torah, Nevi'im, Ketuvim, Mishnah, Talmud and Midrash are distinct textual families.
- The current Guru Granth Sahib record represents a selected folio, not an entire scripture cover.
- Do not map commentary or modern translation rights to the underlying ancient source text.
- Respect community-specific preferred spellings, honorifics and source institutions. Ask a qualified reviewer for sensitive taxonomy decisions.

## Access vocabulary

- **Read online:** the exact item has a publicly accessible reader.
- **Borrow:** the item is currently lendable under the provider's borrowing rules.
- **Download at source:** the provider exposes a permitted download for the exact item.
- **Discover at source:** the site is a catalogue or portal; individual item access is not guaranteed.
- **Find in a library:** a holding or local library record exists; it is not browser access.
- **Purchase from publisher:** an external retail action only; no price/stock inference is made by AARAMORA.

## Migration rule

This taxonomy is a proposal. Map each existing record only after examining its official source and exact metadata. Preserve IDs, source URLs, current rights notes and access types. Do not use bulk text matching to infer tradition, canon, edition, translation or religion.
