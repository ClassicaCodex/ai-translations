# Classica Codex AI translations

English translations of ancient and medieval texts, made by AI and labelled as such: passages that other projects cite and that had no English in our library, and whole works for which we could find no complete English translation by a person when we chose them.

> **AI translation.** Every translation here was made by Claude (Anthropic) from the original text. A second AI, Codex (OpenAI), checked every cited passage in `translations/` against the original, but only a sample of the whole works and of the `testimonia/` folder: see below. Objections that held up were corrected. **No specialist has reviewed any of it.** Use these as plain working versions, not authoritative translations, and keep this label with them wherever you use them.

The `translations/` folder has 1,021 files.
- **414 hold cited passages** from works in 12 languages: about 282,800 English words on 14,577 lines. They are the passages that three projects quote or cite and that had no English in the Classica Codex library, the collection of texts these projects draw on:
  - the [Atlas of Ancient Myth](https://skirnirstudios.com/atlas-of-ancient-myth/);
  - [Magic in the Ancient Texts](https://skirnirstudios.com/magic-in-the-ancient-texts/);
  - a study of demons and angels.
- **607 are whole works** in Latin, Greek and Middle High German: about 22,973,000 English words on 448,261 lines. We chose them because we could find no complete English translation of them by a person. At least 54 of them turned out to have one, and their headers name it. See [Whole works](#whole-works).

You can read the cited passages beside their originals at [skirnirstudios.com/translations](https://skirnirstudios.com/translations/), and import everything in `translations/` into a [Classica Codex](https://github.com/ClassicaCodex/ClassicaCodex) library from its setup screens.

**The [`testimonia/`](testimonia/README.md) folder** holds 18,211 more passages, in Greek and Latin, about 1.68 million English words from 1,135 editions. They are the English shown on [Testimonia](https://skirnirstudios.com/testimonia/). Codex checked only 5,467 of them, so they are kept apart, with their own README and format. About 1 passage in 23 that Codex read held a major error, and the 12,744 it did not read will have errors at about the same rate.

The cited passages, by language:

| Language | Works | Lines | English words |
|---|---:|---:|---:|
| Greek | 141 | 1,797 | 90,612 |
| Latin | 101 | 2,819 | 87,081 |
| Old Icelandic, Old Norse, Old Norwegian, Old Swedish | 42 | 3,612 | 35,522 |
| Egyptian | 61 | 2,153 | 26,150 |
| Middle High German | 51 | 1,586 | 12,612 |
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
- Codex scored the AI translations 4.79 out of 5 and the published ones 4.32. The comparison flatters the AI somewhat: the published versions are mostly older and freer, and some follow another edition or are matched to the wrong lines.
- Greek and Latin prose had no major error in 75 passages.
- Akkadian and Coptic were weaker than their published translations, so they are not translated here.

**The passages were translated in twelve rounds, or waves.** Across them, Codex reviewed 1,460 passages and raised 187 objections: 153 led to a correction or a note, and 37 were not upheld (a few objections led to both).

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

**607 files in `translations/` translate a whole edition,** every line that the library has of it, from first to last. Each is marked `"whole_work": true`. That does not always mean the whole work. The German corpus has only extracts or a fragment of some works, and some of the Latin and Greek texts have gaps: the work itself is incomplete, or the edition leaves something out, or the library's copy of it has lost a page. 192 headers say what their text has or lacks. We looked for large gaps in every text, but there are probably more, so the other headers say only that all of the library's text is translated. Small gaps are not named there: where the library's text marks them, with dots or a note, the English shows them in the same place. 29 Greek works also have 436 gaps or omissions that their source files mark and the library's text does not, and their headers say how many. The files came in five batches: 111 works in version 1.2, 72 in version 1.3, 43 in version 1.4, 88 in version 1.5 and 293 in version 1.6.
- **What they are.** 287 are Latin, 197 Greek and 123 Middle High German: about 17,270,000 words of original and 22,973,000 of English, on 448,261 lines. 258 come from Migne's Patrologia Latina, 194 from First1KGreek, 123 from the Reference Corpus of Middle High German (ReM), 28 from CSEL and 4 from Perseus.
  - Most of the first two batches are short: theology, sermons, letters, monastic rules, canons and lives of saints, with 24 of Libanius's orations and declamations, two orations of Aelius Aristides, Galen and other Greek medical writers, Hero of Alexandria, Euclid's *Optics* in Theon's recension, and Philodemus's *On Music*. The third batch, of longer works, adds the Latin Euclid that goes under Boethius's name, Boethius's treatise on hypothetical syllogisms, Sedulius's *Opus Paschale*, Aelius Aristides' *Ars Rhetorica*, two medical works under Galen's name, and Greek commentaries on Aristotle.
  - The fourth batch is of long works. In Latin: the Mozarabic Missal, Eugippius's anthology of Augustine, Paterius's anthology of Gregory the Great, Hilary's homilies on the Psalms and five other commentaries on the Psalms, the *Tripartite History*, Facundus's defence of the Three Chapters and Boethius on the *Categories*. In Greek: ten works of Galen, among them his two treatises on compound drugs and his commentaries on the Hippocratic *Aphorisms*, *Prognostic*, *Regimen in Acute Diseases*, *Joints* and *Fractures*; commentaries on Aristotle by Asclepius, Philoponus, Ammonius, Olympiodorus, Elias, Michael of Ephesus and others; and a Greek commentary on the Apocalypse. The longest of these is the Mozarabic Missal, about 258,600 words of original.
  - The fifth batch is larger than the other four together: about 9,417,000 words of original in 293 works, of four kinds.
    - **Middle High German, 123 works.** Verse: the *Strassburg Alexander*, Herbort von Fritzlar's Troy romance, the Vienna *Genesis*, the *Anegenge*, the Rhenish *Marienlob* and lives of saints. Prose: sermon collections, prayers, a book of medicine, the Augsburg town book, and charters from Cologne, Hesse, Freiburg, Nuremberg and elsewhere. Many are one manuscript's copy of a text, or a fragment, and 39 are extracts: from long texts the corpus often took only samples, so the file of Ulrich von Türheim's *Rennewart*, for example, has about 2,500 of its 35,000 lines. Eight texts are split between two files, as their headers say. Five more works are translated but [held back](#what-is-not-here).
    - **Chains of excerpts from the Church Fathers, 30 works.** The Greek catenae on most of the New Testament, fragments of Origen that survive in catenae, and Alulf of Tournai's extracts from Gregory the Great.
    - **Ancient and medieval comments, 32 works.** The scholia on Euripides, Sophocles, Pindar, Nicander, Lucian and Euclid's lesser works, Porphyry's *Homeric Questions* on the *Iliad*, Aristonicus on the *Odyssey*, and a Byzantine commentary on Aristotle's *Rhetoric*.
    - **Works of which people had translated only parts, 108 works.** So our first search said; the closer one below corrects it. Among them are the *Lives of the Fathers* (*Vitae patrum*), the longest work here at about 650,000 words of original; the letters of Leo the Great and of the senator Symmachus; Zonaras's *Epitome of Histories* and the *Chronicon Paschale*; Alexander of Aphrodisias on the *Metaphysics* and Eustratius on the *Nicomachean Ethics*; Proclus on the *Republic*; the first 839 of Libanius's 1,544 letters; and the fragments of Chrysippus.
  - Authors and titles are the library's, misprints included. They follow Migne and the other editions. Many attributions there are doubtful, and works marked *incertus* are not by the author named. The German corpus often names no author, so some German works are filed as Anonymous though their titles name one.
- **Why these works.** We searched for English of the 2,000 longest works that had none in the library, all of about 2,900 words or more. The first four batches are the 314 Latin and Greek ones for which we found none, or only a little. The fifth adds the works set aside until then: the Middle High German ones, the catenae, the ancient and medieval comments, and the Latin and Greek works of which people had translated larger parts. In each batch, and in the fifth within each of its four kinds, the run went shortest first, but Philodemus's *On Music* was brought forward.
  - An AI searched the web for each work's English: translation series, journals, theses and open projects. Claude did most of the searching and Codex some.
  - Machine-made English did not count.
  - Against an earlier, separate search, the list agreed on 72 of 82 works, and it missed one recent translation, since corrected.
  - A search is not proof. If you know an English translation of one of these works, please open an issue.
- **What a second search found.** In November 2026 a closer search, made for a documentary about these works, looked again at 17 of them and at Libanius's declamations. It showed that the claim has to stay narrow: no complete English translation by a person that we could find.
  - **Seven of Libanius's declamations have published English after all,** and our list was wrong about them. Declamations 22, 25, 39 and 42 are in D. A. Russell's *Libanius: Imaginary Speeches* (1996); 41 is in Daniel Ogden's *Magic, Witchcraft, and Ghosts in the Greek and Roman Worlds* (2002); 36 and 44 are in Malcolm Heath's *Hermogenes: On Issues* (1995). Their files stay here, and their headers now say so.
  - **Other websites carry complete English of several works,** made by AI or with no translator named. Sophia Scriptura, which credits Claude, and Updated Works have Lucifer of Cagliari's *De non parcendo* and *De regibus apostaticis*, his letters, and Pseudo-Cyprian's *De singularitate clericorum*. The last of these has a translation by a person too: it is *On the Single Life of Clerics* in the list below. So have six of Lucifer's eight letters. Updated Works also has Pseudo-Cyprian's *De duplici martyrio*, Sophia Scriptura has Commodian's *Carmen apologeticum*, and Bibliothecarius Modernus has an AI-assisted English of Hilarianus's *De mundi duratione* (2025).
  - **People have translated parts of others:** Commodian's *Carmen apologeticum*, lines 785–1053 (Darius Matthias Klein, 2008), with a complete translation by Mateusz Kusio announced; extracts of the Uzalis miracles of St Stephen (Robert Bartlett, 2013, and Oxford's *Cult of Saints* database); chapter 6 of Philumenus on venomous animals (Sean Coughlin, 2019); one paragraph of Libanius's Oration 29 (Pierre-Louis Malosse, 2014); the list of people freed in Bertram of Le Mans's will (Hannah Probert, 2016); part of book 4 of Philodemus's *On Music* (Bychkov and Sheppard, 2010); a few lines of Maximus's *Peri katarchon* (Zito, 2021); clauses of the *Constitutum Silvestri* (Moore, 2012); and excerpts of Pseudo-Galen's *Introductio sive medicus* (Petit, 2014) and Cassius's *Quaestiones medicae* (Tecusan, 2004).
- **What the search before version 1.6 found.** Before this version, Claude looked for the English of every whole work again, except the seven declamations of Libanius named above. Second readers of the same model then tried to overturn what was found. They tested every find, and looked up once more all but two of the works for which nothing had been found. After the last check of the files, described below, 54 works of the fifth batch were looked up once more in the same way.
  - **32 more works of the first four batches, and 15 of the fifth, have a complete English translation by a person after all.** They are listed here with the name of the file, because the files keep the library's titles and authors, and with the translation. Their files are here all the same, and their headers name the translation. For most of them we saw a contents list, an abstract, a catalogue entry or a few lines, not every page.
    - *Africae Concilia* (`cts_latinLit_tmp1451.tmp1451.json`): D. P. Curtin, five booklets on the councils (Dalcassian Press, 2010 and 2022), Geoffrey Koziol and Norman Underwood, *The Statuta Ecclesiae Antiqua and Canons of Selected Councils of the Gallic and Early Frankish Church* (academia.edu), which lacks the last two canons of the fourth council, and Henry R. Percival, *The Seven Ecumenical Councils* (1900).
    - Ambrose, *Exhortation to Virginity* (`cts_latinLit_stoa0022.stoa027.json`): Caterino Tommaso, on the website isidore.co (2022). The page gives Tommaso as the translator, but an earlier draft beside it suggests that this is a machine's version, corrected.
    - Anonymous, *Rule of the Monastery of Tarnant* (`cts_latinLit_tmp1094.tmp1094.json`): A. W. Godfrey, *The Rule of Tarn* (Monastic Studies 17, 1986).
    - Anonymous, *The Acts of Liberius (Gesta Liberii)* (`cts_latinLit_tmp126.tmp126.json`): SMT with GLT and JCB, *Gesta Liberii* (Fourth-Century Christianity, fourthcentury.com, 2011), with the letter in Lionel R. Wickham, *Hilary of Poitiers* (Liverpool University Press, 1997).
    - Augustine, *Fragments of Sermons* (`cts_latinLit_stoa0040.stoa013h.json`): Edmund Hill, *Sermons* (The Works of Saint Augustine III/1 to III/11, New City Press, 1990 to 1997).
    - Bachiarius, *Profession of Faith* (`cts_latinLit_tmp378.tmp378.json`): D. P. Curtin, *Profession of Faith* (Dalcassian Press, 2024).
    - Berengaudus, *Exposition on the Seven Visions of the Apocalypse* (`cts_latinLit_stoa0022.stoa053.json`): John Litteral, *Exposition on the Seven Visions of the Book of Revelation* (Historical Christian Faith, historicalchristian.faith, 2026).
    - Claudianus Mamertus, *De statu animae* (`cts_latinLit_stoa0089a.stoa001.json`): Steven Robert Cain, *The Standing of the Soul* (dissertation, Boston College, 2016), appendix.
    - *Cyranides* (`cts_greekLit_tlg1482.tlg001.json`): *The Magick of Kirani, King of Persia, and of Harpocration* (London, 1685), made from a medieval Latin version by a translator who is not named.
    - Dionysius Exiguus, *Epistolae duae de ratione Paschae* (`cts_latinLit_stoa0108f.stoa008.json`): D. P. Curtin, *Letters on the Calculation of Easter* (2024), of which we have seen only some lines.
    - Dionysius Exiguus, *Liber de Paschate sive Cyclus paschalis* (`cts_latinLit_stoa0108f.stoa010.json`): the preface in D. P. Curtin, *Letters on the Calculation of Easter* (2024), of which we have seen only some lines, and the rest by Michael Deckers (tertullian.org).
    - Diophantus (attributed), *Fragment from Paris gr. 2448* (`cts_greekLit_tlg2039.tlg005.json`): E. M. Bruins, *Codex Constantinopolitanus Palatii Veteris No. 1*, part 3 (Leiden, 1964).
    - Dorotheus of Tyre (attributed), *Lives of the Prophets* (`cts_greekLit_tlg1750.tlg001.json`): Meredith Hanmer, *The Auncient Ecclesiasticall Histories* (London, 1577).
    - Euclid, *Data, alternative proofs* (`cts_greekLit_tlg1799.tlg008.json`): John Leeke and George Serle, *Euclid's Elements of Geometry, in XV Books* (London, 1661).
    - Euclid, *Fragmenta* (`cts_greekLit_tlg1799.tlg016.json`): they are almost all passages of Proclus, Pappus, Apollonius and Archimedes, translated by Glenn R. Morrow (1970), Alexander Jones (1986) and T. L. Heath (1896, 1897), with R. C. Archibald, *Euclid's Book on Divisions of Figures* (1915).
    - Eutocius, *Commentary on Archimedes' On the Equilibrium of Planes* (`cts_greekLit_tlg4072.tlg003.json`): Henry Mendell, on the website *Vignettes of Ancient Mathematics* (California State University, Los Angeles).
    - Facundus of Hermiane, *Letter on the Catholic Faith in Defence of the Three Chapters* (`cts_latinLit_tmp1125.tmp1125.json`): D. P. Curtin, *Letter on the Catholic Faith* (Dalcassian Press, 2025).
    - Faustus of Riez, *Epistulae* (`cts_latinLit_stoa0121g.stoa003.json`): Ralph W. Mathisen, *Ruricius of Limoges and Friends* (1999).
    - Fulgentius Ferrandus, *Letters* (`cts_latinLit_tmp1126.tmp1126.json`): D. P. Curtin, *Letters & Pamphlets* (Dalcassian Press, 2024), of which we have seen only the listing; it may not give every letter whole.
    - Fulgentius of Ruspe, *Against the Sermon of Fastidiosus the Arian* (`cts_latinLit_stoa0128b.stoa004.json`): Robert B. Eno, *Fulgentius: Selected Works* (Catholic University of America Press, 1997).
    - Fulgentius of Ruspe, *Epistolae* (`cts_latinLit_stoa0128b.stoa006.json`): Robert B. Eno, *Fulgentius: Selected Works* (1997), and Rob Roy McGregor and Donald Fairbairn, *Fulgentius of Ruspe and the Scythian Monks* (2013).
    - Fulgentius of Ruspe, *To Scarila, on the Incarnation* (`cts_latinLit_stoa0128b.stoa005.json`): Robert B. Eno, *Fulgentius: Selected Works* (Catholic University of America Press, 1997).
    - Gaudentius of Brescia, *Sermons* (`cts_latinLit_tmp373.tmp373.json`): Stephen L. Boehrer, *Gaudentius of Brescia: Sermons and Letters* (dissertation, Catholic University of America, Washington, 1965).
    - Goscelin of Saint-Bertin, *Life of Saint Augustine of Canterbury* (`cts_latinLit_tmp1323.tmp1323.json`): D. P. Curtin, *Life of St. Augustine of Canterbury* (Dalcassian Press, 2013).
    - Hero of Alexandria, *Dioptra* (`cts_greekLit_tlg0559.tlg007.json`): M. J. T. Lewis, *Surveying Instruments of Greece and Rome* (2001).
    - Hero of Alexandria, *Mechanicorum fragmenta* (`cts_greekLit_tlg0559.tlg004.json`): the authors who preserve them are in English: Pappus by John B. Little (2023), seen only in the abstracts, Eutocius in Reviel Netz, *The Works of Archimedes* 1 (2004), and a chapter of the *Dioptra* in M. R. Cohen and I. E. Drabkin, *A Source Book in Greek Science* (1948).
    - Isidore of Seville, *Allegories of Holy Scripture* (`cts_latinLit_tmp1404.tmp1404.json`): D. P. Curtin, *Allegories of Sacred Scripture* (Dalcassian Press, 2020).
    - Leporius, *Statement of Amendment* (`cts_latinLit_tmp586.tmp586.json`): Mark DelCogliano, *The Cambridge Edition of Early Christian Writings*, vol. 3 (Cambridge University Press, 2022).
    - Marius Mercator, *Collectio prima excerptorum ex libro Nestorii* (`cts_latinLit_tmp782.tmp782.json`): the same extracts and documents, from the Greek acts, are in Richard Price and Thomas Graumann, *The Council of Ephesus of 431* (2020).
    - Pappus of Alexandria, *Synagoge*, books 2 to 5 (`cts_greekLit_tlg2032.tlg001.json`): book 2 by Bronwyn Rideout (thesis, Canterbury, 2008), seen only in a contents list, books 3 and 5 by John B. Little (2023, 2024), seen only in their abstracts, and book 4 by Heike Sefrin-Weis (2010).
    - Paul and Stephen, *Rule for Monks* (`cts_latinLit_tmp1092.tmp1092.json`): Harry Hagan, *The Rule of Paul and Stephen* (American Benedictine Review 58, 2007).
    - Pope Hilarus, *Letters* (`cts_latinLit_tmp917.tmp917.json`): D. P. Curtin, *Letters of Pope Hilarius* (Dalcassian Press, 2011).
    - Proclus of Constantinople, *Letter to the Armenians* (Latin of Dionysius Exiguus) (`cts_latinLit_stoa0108f.stoa011.json`): D. P. Curtin, *Proclus of Constantinople, Letter on Faith* (Dalcassian Press, 2011).
    - Pseudo-Ambrose, *On the Fall of a Consecrated Virgin* (`cts_latinLit_stoa0022.stoa036.json`): Maureen A. Tilley, An Anonymous Letter to a Woman Named Susanna, in *Religions of Late Antiquity in Practice* (Princeton University Press, 2000).
    - Pseudo-Ambrose, *To a Devoted Virgin* (`cts_latinLit_stoa0022.stoa013.json`): B. R. Rees, *The Letters of Pelagius and His Followers* (Boydell Press, 1991).
    - Pseudo-Athanasius, *Exhortation to the Bride of Christ* (`cts_latinLit_tmp325.tmp325.json`): Alexander Roberts, *The Works of Sulpitius Severus*, doubtful letter 2 (Nicene and Post-Nicene Fathers, second series, 11, 1894).
    - Pseudo-Augustine, *On the Assumption of the Blessed Virgin Mary* (`cts_latinLit_stoa0040.stoa033c.json`): Ernest Graf, *An Eighth Century Treatise on the Assumption of Our Lady* (Buckfast Abbey, 1950).
    - Pseudo-Chrysostom, *On the Consolation of the Dead* (`cts_latinLit_stoa0040.stoa036b.json`): D. P. Curtin, *Two Sermons on the Consolation of the Dead* (Dalcassian Press, 2017).
    - Pseudo-Cyprian, *Carmina* (`cts_latinLit_stoa0104p.stoa003.json`): four of the six poems by S. Thelwall (*Ante-Nicene Fathers* 4, 1885), one in Brian Croke and Jill Harries, *Religious Conflict in Fourth-Century Rome* (1982), and one in Carolinne White, *Early Christian Latin Poets* (2000).
    - Pseudo-Cyprian, *On the Single Life of Clerics* (`cts_latinLit_stoa0104p.stoa011.json`): Diane Shane Fruchtman, *De Singularitate Clericorum: A Third-Century Treatise against Spiritual Marriage* (master's thesis, Indiana University, 2007).
    - Pseudo-Fulgentius, *For the Catholic Faith against Pinta* (`cts_latinLit_stoa0128b.stoa013.json`): D. P. Curtin, *Response Against Arians* (Dalcassian Press, 2024).
    - Pseudo-Germanus of Paris, *Exposition of the Gallican Liturgy* (`cts_latinLit_tmp1223.tmp1223.json`): D. P. Curtin, *An Account of the Gallican Liturgy* (Dalcassian Press, 2018).
    - Pseudo-Gregory of Tours, *The Seven Sleepers of Marmoutier* (`cts_latinLit_tmp1206.tmp1206.json`): D. P. Curtin, *History of the Seven Sleepers* (Dalcassian Press, 2020).
    - Siricius, *Letter to Himerius* (`cts_latinLit_tmp222.tmp222.json`): Robert Somerville and Bruce C. Brasington, *Prefaces to Canon Law Books in Latin Christianity* (1998).
    - The *Strassburg Alexander* (`rem_anonymous_m008.json`): J. W. Thomas, *The Strassburg Alexander and the Munich Oswald* (1989).
    - Venantius Fortunatus, *Life of Saint Germanus of Paris* (`cts_latinLit_tmp1220.tmp1220.json`): D. P. Curtin, *Life of St. Germain* (Dalcassian Press, 2016), of which we have seen only the listing; it may not give every chapter.
    - Victor of Cartenna (formerly under Ambrose), *On Penance* (`cts_latinLit_stoa0022.stoa005.json`): John Thomas Cummings, *The De Poenitentia of Victor (PL 17): A Translation and Study* (dissertation, Catholic University of America, 1982).
  - For 320 others, people have translated parts of them or of the work they come from, or the sources they were made from, and their headers say which. Three more are unsettled. Salonius on Ecclesiastes was put into English by William Pollard in 1615, in a manuscript at Leeds that we have not seen. The catena on Jude may be complete in Peter Russell Jones, *The Epistle of Jude as Expounded by the Fathers* (2001), which we have not seen. Marius Mercator's collection of Nestorius's sermons is nearly all in English, in several books, but we could not settle whether every short piece is.
  - A version made by AI did not count, nor did a recent one that names no translator. (The *Cyranides* of 1685 names none either, but its date shows that a person made it.) The search met such versions of more than 50 works, most of them on the websites Updated Works, Roman Letters and Bibliothecarius Modernus, and the notes in the record say where. The record does not repeat all those that the November search found, named above.
  - `method/searches/` gives what was found for every work, with an address for all but one of the findings: `whole-works-1-to-4.json` for the first four batches and `whole-works-5.json` for the fifth.
  - The search was made by an AI, and it can have missed some.
- **Translation.** Claude (claude-opus-5-5) translated each work straight through, in stretches of about 1,200 words.
  - With each stretch it saw the lines it had just translated, the next lines of the original, and a running glossary of the names and terms used so far, so that a work reads as one translation.
  - As with the passages, it gave one English line for each line of the original, did not consult a published translation, and put doubtful readings in notes.
  - Where the scan had run an editor's footnote into the text, as it did in Hilary's homilies on the Psalms and the Mozarabic Missal, the footnote was left out and the notes say so.
  - The brief is in `method/BRIEF-whole-works-translate.md`.
  - *On Music* is the charred Herculaneum papyrus, in Kemke's 1884 edition: short lines, many of them broken, with the editor's restorations in brackets. It went in shorter stretches, and each English line gives only the words of its own papyrus line, so the English reads haltingly. Gaps are marked with spaced dots, as in the edition, or with [...].
  - The German works are verse, or prose in the lines of the manuscript, about half of each, and each English line keeps to the words of its own line, so the English can read haltingly. Where the corpus's normalised text leaves words out, the manuscript's own spelling was translated instead (14,896 lines).
- **The German works were read a second time.** A check of random stretches found about one seriously wrong line in every 660 words of the normalised text, and one in about 400 where the text is in the manuscript's own spelling. That is several times the rate in the Latin and Greek. So a newer model, Claude Opus 5.6, read all 128 German works of the fifth batch against the original, the five held back among them. A third, Claude Fable 5.2, was then shown each line it would change, in both wordings, without being told which was which. A change went in only if it preferred the new wording, or if it saw no difference and a neighbouring line's change needed it.
  - This led to 5,076 corrections in 224,848 lines. The third model judged about 2,500 of the old lines seriously wrong. A few of the corrections come from the check of random stretches and were not shown to it.
  - This count is stricter than Codex's below: the same kind of reading finds about one seriously wrong line in every 2,400 words of the Latin and Greek, where Codex finds one major error in 5,600.
  - A trial on stretches with known errors showed that one such reading finds about three quarters of the seriously wrong lines.
  - **A third reading** went over the 186 stretches that have lines in the manuscript's own spelling, about 144,000 words, where the review below had found errors most often. This time Claude Fable 5.2 read and Claude Opus 5.6 judged. It changed 282 lines, 66 of them seriously wrong before. In a trial on the stretches Codex had read, before they were corrected, it found six of the nine serious errors that Codex had found.
- **Review.** For each batch, Codex read a random sample of stretches, spread over as many works as possible. It used the waves' brief. A stretch is about 1,200 words, several times the length of a cited passage.
  - For the first three batches the sample was about a tenth of the batch. The fourth batch is 6 million words, so its sample was smaller: 88 stretches from 84 of its 88 works, about 2% of the batch. The fifth is 9.4 million words, and its sample was 151 stretches, about 1.9% of the batch.
  - Each objection was weighed against the original. Every upheld objection was corrected, and so was the same error where it recurred elsewhere in its work. The decisions are in `method/reviews/whole-works-1.json` to `whole-works-5.json`.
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
  - **Fifth batch:** 151 stretches, 180,017 words of original: 107 stretches of Latin and Greek, and 44 of Middle High German, read after the second reading of the German and before the third. Codex scored Latin 4.00, Greek 4.14 and German 4.11, and raised a major objection in 47 of the 151 stretches.
    - Claude Opus 5.6 weighed each objection against the original, and a second look by the same model checked each decision.
    - Of its 64 major objections, 44 were upheld as major errors, 8 were upheld as minor ones, 8 became notes and 4 were not upheld. Of its 66 minor objections, 62 were upheld, one of them as a major error.
    - So 23 of the 107 Latin and Greek stretches held a major error: 12 of 41 in Latin and 11 of 66 in Greek. That is one major error in about 4,600 words of original, about half as many again as in the three batches before it.
    - About half of these gave something to the wrong person or thing. "The greatest of men" had become a man called Maximus. Libanius was punished in his own sons, where the Greek says it was the men he had been about to sue. The priests claimed the divine mysteries for themselves, where the Latin has the mysteries claim pure priests.
    - 12 of the 44 German stretches held a major error. Nine of the 15 errors were in the 15 stretches that have any lines in the manuscript's own spelling, though only three were on such lines. More of these stretches were sampled, because they had been the weakest. Weighted by size, the German comes to one major error in about 4,400 words.
- **The rest was not read by Codex.** Across the five samples Codex found 80 major errors in 449,739 words of Latin and Greek, about one in every 5,600. In the Middle High German it found 15 in 40,914 words, or about one in every 4,400 when each kind of text is weighted by its size. What it did not read will hold errors at about those rates: roughly 2,700 in the Latin and Greek, and perhaps 300 in the German, or fewer, because the third reading came after the sample. By the stricter count of the second reading there would be more: perhaps 700 in the German, and perhaps 6,000 in the Latin and Greek, which have had no second reading.
- **A last check** went over the finished files before release. Claude Opus 5.6 read about 1,250 lines beside their earlier published English and the original, 987 lines in 101 of the newly translated works as a reader would meet them, every header that names existing English, and the figures in this README and the other documents of the release. Nine of the 987 lines would have misled a reader.
  - The faults that were confirmed were mended, and those that could be searched for were looked for in every whole work: slips that the translators' own notes admitted, notes that no longer fitted their English, headings left short. That made 813 corrections in the fifth batch and 161 in 63 files published before.
  - In two works, Claudius Marius Victor's *Alethia* and the Zürich sermons, the English had slipped by one line over a long passage, 210 lines in all. They are mended. A test of every whole work, and of the cited passages in Latin, Greek and German, found no other slip of more than a few lines.
  - About 4,200 marks that belong to the printed page and not to the work had been carried over from the scans into the English of 88 works, 37 of them already published: page numbers, bars that show where a page of an older edition began, and the letters and numbers of an editor's footnotes. They are taken out. A few may be left.
  - Fresh readers of the same model then read these corrections, and every number and letter that had been taken out. Four of the numbers belonged to the works and are back in their places.
  - The records are `method/reviews/whole-works-5-assembly.json` and `method/reviews/whole-works-earlier-corrections.json`.
- **31 whole works replace files of cited passages.** This folder already held cited passages from them, from the same editions. The whole works replace those files, so each work has one translation throughout.
  - In version 1.4: Commodianus's *Carmen Apologeticum* (27 lines) and Paulinus of Périgueux's *Life of St Martin* (30 lines). Their earlier English is in version 1.3.
  - In version 1.5: Cyprianus Gallus's *Heptateuchos* (30 lines), Galen's *On the Mixtures and Powers of Simple Drugs* (5 lines), the *Consultations of Zacchaeus and Apollonius* (1 line) and Cassiodorus's *Tripartite History* (1 line). Their earlier English is in version 1.4.1.
  - In version 1.6: 25 works, 17 of them Middle High German. Their earlier English is in version 1.5.
- **What is left.** The search list has 42 more works, about 755,000 words, in Old Norse, Old Swedish, Old French, Egyptian and Hebrew, with four in Middle High German of which people have translated parts. They are not translated here. Another 84 works on the list, about 3.4 million words, were left out on purpose: dictionaries and grammars, essays by early modern editors, Bible texts and the scholia on Homer. We have not searched for the works under about 2,900 words.

## What is not here

- **Akkadian and Coptic.** The test showed them too weak to publish without a specialist.
- **One Old French passage (Otinel, manuscript A).** Its transcription in the Geste corpus is marked as a working file not for distribution.
- **25 lines of Gregory's Homily 34 in AM 677 4to (folios 18r–18v).** They are translated, and wait in `pending/` until Classica Codex can hold their original. See `pending/README.md`.
- **Five Middle High German works of the fifth batch:** the Linz *Entechrist*, the Millstatt *Physiologus*, the Göttingen fragments of the *Lucidarius*, a set of Central German sermons and the charters of the city of Augsburg, about 41,000 words. They are translated and were checked with the rest, but the corpus gives many of their lines the same number, so Classica Codex would show the English beside the wrong lines. They wait until it can tell such lines apart. Until then only 38 cited lines of the sermons are here (`rem_anonymous_m328.json`). The 50 lines of the *Lucidarius* published before version 1.6 had the same fault, so they are withdrawn; version 1.5 has them.
- **Most works whole.** Apart from the 607 whole works, only the cited passages are translated, and each of those files says so.

## Licences

Each translation carries its source's terms, and its header names them. In `translations/`:
- **984 files are CC BY-SA 4.0**, because their sources are. They include all 607 whole works, whose sources' licences were read from each edition's own header, or for one Perseus text from its repository's statement.
- **37 are CC BY 4.0:**
  - translations of CC BY sources (papyri.info and the Online Critical Pseudepigrapha);
  - translations of public-domain texts (Eisenstein's Otzar Midrashim).

All 1,135 files in `testimonia/` are CC BY-SA 4.0.

Credit the source edition named in the file and this AI translation. See `LICENSES.md` for each source.

Under current US law, purely AI-generated text may not be protected by copyright. The source's terms still apply to what is made from it.

## Files

- **`translations/`:** one JSON file per work, holding its cited passages or, where it says `"whole_work": true`, the whole source edition. The format is in `FORMAT.md`.
- **`catalogue.csv`:** one row per file in `translations/`.
- **`testimonia/`:** the Testimonia passages, one JSON file per source edition, with their own README and catalogue.
- **`pending/`:** translations held back until a library can hold their original. Classica Codex does not read this folder.
- **`method/`:** the briefs, every review decision, and what the search for existing English found.
- **`tools/check_release.py`:** checks the collection before a release: every file's shape and licence, the catalogue, the README's totals, and that nothing private or restricted is in it.
- **`CITATION.cff`:** how to cite the collection.
