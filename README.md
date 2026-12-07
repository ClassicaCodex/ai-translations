# Classica Codex AI translations

English translations of ancient and medieval texts that had no published English we could find, made by AI and labelled as such: passages that other projects cite, and whole works.

> **AI translation.** Every translation here was made by Claude (Anthropic) from the original text and checked against the original by a second AI, Codex (OpenAI). Objections that held up were corrected. Codex read every cited passage in `translations/`, but only a sample of the whole works and of the `testimonia/` folder: see below. **No specialist has reviewed any of it.** Use these as plain working versions, not authoritative translations, and keep this label with them wherever you use them.

The `translations/` folder has 754 files.
- **440 hold cited passages** from works in 12 languages: about 295,500 English words on 15,793 lines. They are the passages that three projects quote or cite and that had no English in the library:
  - the [Atlas of Ancient Myth](https://skirnirstudios.com/atlas-of-ancient-myth/);
  - [Magic in the Ancient Texts](https://skirnirstudios.com/magic-in-the-ancient-texts/);
  - a study of demons and angels.
- **314 are whole works** in Latin and Greek for which we could find no complete English translation by a person: about 10,730,700 English words on 95,533 lines. See [Whole works](#whole-works).

You can read the cited passages beside their originals at [skirnirstudios.com/translations](https://skirnirstudios.com/translations/), and import everything in `translations/` into a [Classica Codex](https://github.com/ClassicaCodex/ClassicaCodex) library from its setup screens.

**The [`testimonia/`](testimonia/README.md) folder** holds 18,211 more passages, in Greek and Latin, about 1.68 million English words from 1,135 editions. They are the English shown on [Testimonia](https://skirnirstudios.com/testimonia/). Codex checked only 5,467 of them, so they are kept apart, with their own README and format. About 1 passage in 23 that Codex read held a major error, and the 12,744 it did not read will have errors at about the same rate.

The cited passages, by language:

| Language | Works | Lines | English words |
|---|---:|---:|---:|
| Greek | 143 | 1,800 | 91,677 |
| Latin | 107 | 2,835 | 91,587 |
| Old Icelandic, Old Norse, Old Norwegian, Old Swedish | 42 | 3,612 | 35,522 |
| Egyptian | 61 | 2,153 | 26,150 |
| Middle High German | 69 | 2,783 | 19,696 |
| Italian (Dante) | 3 | 1,569 | 12,681 |
| Old French | 9 | 960 | 8,236 |
| Hebrew and Aramaic | 6 | 81 | 9,931 |

`catalogue.csv` lists every file in `translations/`, with its work, language, source edition, licence and the credit its licence requires.

## How the cited passages were made and checked

1. **Translation.** Claude translated each passage from the original text as the library holds it.
   - It worked line by line, one English line for each line or section of the original.
   - It did not consult a published translation, and was told not to reproduce one from memory.
   - Doubtful readings went into notes rather than into the translation.
   - The translators' brief is in `method/BRIEF-translate.md`, together with the guidance each language had: manuscript lines and diplomatic spelling for Old Norse, skaldic word order, transliteration conventions for Egyptian, the Talmud's dialectic, and so on.
2. **Review.** Codex checked every passage against the original and listed what it took for errors, each marked major or minor, with an accuracy score from 1 to 5. Its brief is in `method/BRIEF-judge.md`.
3. **Decision.** Each objection was weighed against the original:
   - **Upheld:** corrected in the text, with the translator's note corrected too where it was affected.
   - **Defensible either way:** the alternative reading added to the notes.
   - **Not upheld:** recorded with the reason, where the translation follows a standard reading.

   Every decision, with the line before and after, is in `method/reviews/`.

**Before any of this,** a blind test set 187 AI translations beside the published translations of the same passages.
- Codex scored the AI translations 4.79 out of 5 and the published ones 4.32.
- Greek and Latin prose had no major error in 75 passages.
- Akkadian and Coptic were weaker than their published translations, so they are not translated here.

**Across the twelve waves,** Codex reviewed 1,460 passages and raised 187 objections: 153 led to a correction or a note, and 37 were not upheld (a few objections led to both).

The major-error rates before correction were:

| Language | Major-error rate |
|---|---|
| Greek and Latin | about one passage in twenty |
| Old Norse | about one in twelve, most of them in skaldic verse |
| Middle High German | about one in seventeen |
| Egyptian | about one in sixteen |
| Dante | one in 69 |
| Old French | one in 34 |
| Hebrew and Aramaic | one in 23 |

## Whole works

**314 files in `translations/` translate a whole work,** every line of the source edition from first to last. Each is marked `"whole_work": true`, and its header says so. They came in four batches: 111 works in version 1.2, 72 in version 1.3, 43 in version 1.4 and 88 in version 1.5.
- **What they are.** 214 are Latin and 100 Greek: about 7,853,000 words of original and 10,730,700 of English, on 95,533 lines. 192 come from Migne's Patrologia Latina, 97 from First1KGreek, 21 from CSEL and 4 from Perseus.
  - Most are short: theology, sermons, letters, monastic rules, canons and lives of saints, with 24 of Libanius's orations and declamations, two orations of Aelius Aristides, Galen and other Greek medical writers, Hero of Alexandria, Euclid's *Optics* in Theon's recension, and Philodemus's *On Music*. The third batch, of longer works, adds the Latin Euclid that goes under Boethius's name, Boethius's treatise on hypothetical syllogisms, Sedulius's *Opus Paschale*, Aelius Aristides' *Ars Rhetorica*, two medical works under Galen's name, and Greek commentaries on Aristotle.
  - The fourth batch has the longest works. In Latin: the Mozarabic Missal, Eugippius's anthology of Augustine, Paterius's anthology of Gregory the Great, Hilary's homilies on the Psalms and five other commentaries on the Psalms, the *Tripartite History*, Facundus's defence of the Three Chapters and Boethius on the *Categories*. In Greek: ten works of Galen, among them his two treatises on compound drugs and his commentaries on the Hippocratic *Aphorisms*, *Prognostic*, *Regimen in Acute Diseases*, *Joints* and *Fractures*; commentaries on Aristotle by Asclepius, Philoponus, Ammonius, Olympiodorus, Elias, Michael of Ephesus and others; and a Greek commentary on the Apocalypse. The longest is the Mozarabic Missal, about 258,600 words.
  - Authors and titles are the library's, which follow Migne and the other editions. Many attributions there are doubtful, and works marked *incertus* are not by the author named.
- **Why these works.** They are all 314 Latin and Greek works in the library for which we could find no complete English translation by a person. The run went shortest first, but Philodemus's *On Music* was brought forward.
  - An AI searched the web for each work's English: translation series, journals, theses and open projects. Claude did most of the searching and Codex some.
  - Machine-made English did not count.
  - Against an earlier, separate search, the list agreed on 72 of 82 works, and it missed one recent translation, since corrected.
  - A search is not proof. If you know an English translation of one of these works, please open an issue.
- **What a second search found.** In November 2026 a closer search, made for a documentary about these works, looked again at 17 of them and at Libanius's declamations. It showed that the claim has to stay narrow: no complete English translation by a person that we could find.
  - **Seven of Libanius's declamations have published English after all,** and our list was wrong about them. Declamations 22, 25, 39 and 42 are in D. A. Russell's *Libanius: Imaginary Speeches* (1996); 41 is in Daniel Ogden's *Magic, Witchcraft, and Ghosts in the Greek and Roman Worlds* (2002); 36 and 44 are in Malcolm Heath's *Hermogenes: On Issues* (1995). Their files stay here, and their headers now say so.
  - **Other websites carry complete English of several works,** made by AI or with no translator named. Sophia Scriptura, which credits Claude, and Updated Works have Lucifer of Cagliari's *De non parcendo* and *De regibus apostaticis*, his letters, and Pseudo-Cyprian's *De singularitate clericorum*. Updated Works also has Pseudo-Cyprian's *De duplici martyrio*, Sophia Scriptura has Commodian's *Carmen apologeticum*, and Bibliothecarius Modernus has an AI-assisted English of Hilarianus's *De mundi duratione* (2025).
  - **People have translated parts of others:** Commodian's *Carmen apologeticum*, lines 785–1053 (Darius Matthias Klein, 2008), with a complete translation by Mateusz Kusio announced; extracts of the Uzalis miracles of St Stephen (Robert Bartlett, 2013, and Oxford's *Cult of Saints* database); chapter 6 of Philumenus on venomous animals (Sean Coughlin, 2019); one paragraph of Libanius's Oration 29 (Pierre-Louis Malosse, 2014); the list of people freed in Bertram of Le Mans's will (Hannah Probert, 2016); part of book 4 of Philodemus's *On Music* (Bychkov and Sheppard, 2010); a few lines of Maximus's *Peri katarchon* (Zito, 2021); clauses of the *Constitutum Silvestri* (Moore, 2012); and excerpts of Pseudo-Galen's *Introductio sive medicus* (Petit, 2014) and Cassius's *Quaestiones medicae* (Tecusan, 2004).
  - The other works have not had this closer look, so more cases like these are likely.
- **Translation.** Claude (claude-opus-5-5) translated each work straight through, in stretches of about 1,200 words.
  - With each stretch it saw the lines it had just translated, the next lines of the original, and a running glossary of the names and terms used so far, so that a work reads as one translation.
  - As with the passages, it gave one English line for each line of the original, did not consult a published translation, and put doubtful readings in notes.
  - Where the scan had run an editor's footnote into the text, as it did in Hilary's homilies on the Psalms and the Mozarabic Missal, the footnote was left out and the notes say so.
  - The brief is in `method/BRIEF-whole-works-translate.md`.
  - *On Music* is the charred Herculaneum papyrus, in Kemke's 1884 edition: short lines, many of them broken, with the editor's restorations in brackets. It went in shorter stretches, and each English line gives only the words of its own papyrus line, so the English reads haltingly. Gaps are marked [...].
- **Review.** For each batch, Codex read a random sample of stretches, each from a different work. It used the waves' brief. A stretch is about 1,200 words, several times the length of a cited passage.
  - For the first three batches the sample was about a tenth of the batch. The fourth batch is 6 million words, so its sample was smaller: 88 stretches from 84 of its 88 works, about 2% of the batch.
  - Each objection was weighed against the original. Every upheld objection was corrected, and so was the same error where it recurred elsewhere in its work. The decisions are in `method/reviews/whole-works-1.json` to `whole-works-4.json`.
  - **First batch:** 41 stretches, 49,463 words of original. Codex scored Latin 4.08 and Greek 3.67 out of 5, below the cited passages' 4.7 to 4.9, and raised a major objection in 17 of the 41 stretches.
    - Of its 22 major objections, 13 were upheld as major errors, 7 were upheld as minor ones, and 2 were not upheld. Of its 13 minor objections, 10 were upheld.
    - So 10 of the 41 stretches held a major error: 6 of 26 in Latin and 4 of 15 in Greek. Libanius was the hardest author: three of the four Greek major errors were in his eight stretches.
  - **Second batch:** 49 stretches, 62,169 words of original. Codex scored Latin and Greek 4.08 each, and raised a major objection in 14 of the 49 stretches.
    - Of its 20 major objections, 8 were upheld as major errors, 10 were upheld as minor ones, 1 became a note and 1 was not upheld. Of its 19 minor objections, 18 were upheld.
    - So 8 of the 49 stretches held a major error: 6 of 36 in Latin and 2 of 13 in Greek.
  - ***On Music* was read in full,** all 21 stretches, because its text is the hardest yet. Codex raised 41 objections and all of them were upheld, 21 as major errors: about one in every 850 words of original, nine times the second batch's rate.
    - Most were errors of grammar in broken sentences.
    - All are corrected. Even so, read this translation as a guide to the papyrus, not as a version to quote.
  - **Third batch:** 56 stretches, 74,861 words of original. Codex scored Latin 4.09 and Greek 3.60, and raised a major objection in 19 of the 56 stretches.
    - Of its 23 major objections, 12 were upheld as major errors, 7 were upheld as minor ones, 1 became a note and 3 were not upheld. Of its 22 minor objections, 20 were upheld.
    - So 12 of the 56 stretches held a major error: 8 of 46 in Latin and 4 of 10 in Greek. Greek was the weaker language, as in the first batch.
    - One of the twelve was a gap: in the commentary on Aristotle's *Parva Naturalia* that goes under Themistius's name (it is now given to Sophonias), the English stopped mid-sentence and left out the last 90 or so words of a long line. They are now translated. A check of the whole batch for other lines that stop short found none.
  - **Fourth batch:** 88 stretches, 124,143 words of original. Codex scored Latin 3.96 and Greek 4.03, and raised a major objection in 31 of the 88 stretches.
    - Of its 40 major objections, 17 were upheld as major errors, 17 were upheld as minor ones, 1 became a note and 5 were not upheld. Of its 38 minor objections, 32 were upheld.
    - So 16 of the 88 stretches held a major error: 11 of 57 in Latin and 5 of 31 in Greek. That is one major error in about 7,300 words of original.
    - Most of the Latin ones were in theology, where one word turns the doctrine round: Christ "consented to iniquity" where the Latin says no desire made him consent, and "the one subsistence of the Trinity" for one of its subsistences.
    - In the Greek medical works, παρ' ἡμέραν, "every other day", had been given as "daily", and dates as date stones. Both were corrected wherever they recurred in Galen's drug treatises, not only in the work sampled.
    - Before the review, a check of the whole batch for English that stops short of its original found one line, in Olympiodorus's commentary on the *Categories*. Its last 120 or so words are now translated.
- **The rest was not read by a second AI.** Across the four samples Codex found 50 major errors in 310,636 words of original, about one in every 6,200. The 7.5 million words it did not read will hold errors at about that rate, roughly 1,200 of them.
- **Six whole works replace files of cited passages.** This folder already held cited passages from them, from the same editions. The whole works replace those files, so each work has one translation throughout.
  - In version 1.4: Commodianus's *Carmen Apologeticum* (27 lines) and Paulinus of Périgueux's *Life of St Martin* (30 lines). Their earlier English is in version 1.3.
  - In version 1.5: Cyprianus Gallus's *Heptateuchos* (30 lines), Galen's *On the Mixtures and Powers of Simple Drugs* (5 lines), the *Consultations of Zacchaeus and Apollonius* (1 line) and Cassiodorus's *Tripartite History* (1 line). Their earlier English is in version 1.4.1.
- **The list is done.** With the fourth batch, all 314 works on the list are translated.

## What is not here

- **Akkadian and Coptic.** The test showed them too weak to publish without a specialist.
- **One Old French passage (Otinel, manuscript A).** Its transcription in the Geste corpus is marked as a working file not for distribution.
- **25 lines of Gregory's Homily 34 in AM 677 4to (folios 18r–18v).** They are translated, and wait in `pending/` until Classica Codex can hold their original. See `pending/README.md`.
- **Most works whole.** Apart from the 314 whole works, only the cited passages are translated, and each of those files says so.

## Licences

Each translation carries its source's terms, and its header names them. In `translations/`:
- **717 files are CC BY-SA 4.0**, because their sources are. They include all 314 whole works, whose sources' licences were read from each edition's own header, or for one Perseus text from its repository's statement.
- **37 are CC BY 4.0:**
  - translations of CC BY sources (papyri.info and the Online Critical Pseudepigrapha);
  - translations of public-domain texts (Eisenstein's Otzar Midrashim).

All 1,135 files in `testimonia/` are CC BY-SA 4.0.

Credit the source edition named in the file and this AI translation. See `LICENSES.md` for each source.

Under current US law, purely AI-generated text may not be protected by copyright. The source's terms still apply to what is made from it.

## Files

- **`translations/`:** one JSON file per work, holding its cited passages or, where it says `"whole_work": true`, the whole work. The format is in `FORMAT.md`.
- **`catalogue.csv`:** one row per file in `translations/`.
- **`testimonia/`:** the Testimonia passages, one JSON file per source edition, with their own README and catalogue.
- **`pending/`:** translations held back until a library can hold their original. Classica Codex does not read this folder.
- **`method/`:** the briefs and every review decision.
- **`tools/check_release.py`:** checks the collection before a release: every file's shape and licence, the catalogue, and that nothing private or restricted is in it.
- **`CITATION.cff`:** how to cite the collection.
