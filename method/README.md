# Method records

- **`BRIEF-translate.md`:** the brief every translator worked to.
  - Each wave also gave guidance for its language: Old Norse manuscript lines and diplomatic spelling; skaldic word order and kennings; the Middle High German false friends; Egyptian transliteration conventions; the Talmud's dialectic; and so on.
  - Every wave told the translators not to consult or reproduce a published translation.
- **`BRIEF-judge.md`:** the reviewer's brief. In each wave the reviewer saw one translation and judged it against the original, listing errors as major or minor with an accuracy score.
- **`reviews/wave-NN.json`:** every decision on the reviewer's objections, wave by wave.
  - `fixed` lists each change: the objection, the passage, the line, and the text before and after. Where only a note changed, `line` is "notes". Where a line was corrected more than once, each entry shows only its own change, so its `after` is not always the line as it now stands.
  - `not_upheld` gives each objection that was not accepted, with the reason.

| Wave | Languages | Passages | Reviewer's accuracy (of 5) |
|---|---|---:|---:|
| 1 | Greek, Latin, Old Icelandic, Egyptian, Middle High German, Italian, Old French | 164 | 4.85 |
| 2 | Greek, Latin | 150 | 4.92 |
| 3 | Greek, Latin | 129 | 4.72 |
| 4 | Greek, Latin | 122 | 4.84 |
| 5 | Greek, Latin | 134 | 4.87 |
| 6 | Greek, Latin | 109 | 4.75 |
| 7 | Old Icelandic, Old Norse, Old Norwegian, Old Swedish | 184 | 4.76 |
| 8 | Middle High German | 134 | 4.75 |
| 9 | Egyptian | 208 | 4.75 |
| 10 | Italian (Dante) | 69 | 4.94 |
| 11 | Old French | 34 | 4.79 |
| 12 | Hebrew, Aramaic | 23 | 4.70 |

## Testimonia

The passages in `testimonia/` were made in one run rather than in waves, and only some were reviewed. `testimonia/README.md` gives the method and the error rates.

- **`BRIEF-testimonia-translate.md`:** the brief Claude worked to. `context_before` and `context_after` are the words on either side of a passage, which it saw but did not translate.
- **`BRIEF-testimonia-judge.md`:** the reviewer's brief.
- **`reviews/testimonia-lost.json`:** the review of every passage citing a lost author.
- **`reviews/testimonia-sample.json`:** the review of a random tenth of the rest.
  - `objections` gives each major objection with its verdict (`upheld`, `minor` or `rejected`) and the reason. The reviewer's 180 minor objections were not weighed, and are not recorded.
  - `changes` gives each correction: the passage, the field, and the wording before and after.
- **`reviews/testimonia-trial.json`:** the corrections from the review of the trial's 181 passages.
- **`reviews/testimonia-notes.json`:** corrections made after the review, none of them from it: 3 to the English where the translator's own note showed it was wrong, and 24 to notes that still described English the review had changed.

## Whole works

The whole works in `translations/` (marked `"whole_work": true`) are made by one long run, a stretch of about 1,200 words at a time, and released in batches. The main README gives the method and the error rates.

- **`BRIEF-whole-works-translate.md`:** the brief Claude worked to. It was the same for the first four batches. For the fifth, its rules for Middle High German were extended, and rules for ancient comments and for square brackets were added. With each stretch it saw the last lines it had translated (`before`), the next lines of the original (`after`) and the glossary so far.
- **`BRIEF-judge.md`:** the reviewer's brief, as in the waves. The reviewer saw each sampled stretch line by line, the original and the English numbered alike.
- **`reviews/whole-works-1.json`:** the review of the first batch's sample.
  - `sample` lists the stretches the reviewer read.
  - `fixed` lists each change: the objection, the work, the line, and the text before and after. Where a line was corrected more than once, each entry shows only its own change, so its `after` is not always the line as it now stands.
    - `upheld_as` gives the severity the error was judged to have, which may be lower than the reviewer's.
    - Where a translator's note described the old English, the note was corrected too, and `ref` is "notes".
    - `outside_sample` marks a correction of the same error where it recurred in an unsampled stretch of the same work.
  - `noted` gives a note added to a stretch.
  - `not_upheld` gives each objection that was not accepted, with the reason.
- **`reviews/whole-works-2.json`:** the review of the second batch, in the same shape.
  - `read_in_full` names the work the reviewer read from first stretch to last, Philodemus's *On Music*, apart from the sample.
  - Each objection's `read` says whether it came from the sample or from the work read in full.
- **`reviews/whole-works-3.json`** and **`reviews/whole-works-4.json`:** the reviews of the third and fourth batches, in the same shape as the first.
  - In `whole-works-4.json`, `other_work` marks a correction of the same error in another work of the batch: two errors in Galen's drug recipes, found in one work and corrected in his other drug treatises too.
- **`reviews/whole-works-4-assembly.json`:** corrections to the fourth batch made before the review, none of them from it.
  - The checks that assemble each file refused two lines left empty, where a word or a heading ran on to the next line of the original, and two Greek words left in the English.
  - A check of the whole batch for English that stops short of its original found one line, in Olympiodorus's commentary on the *Categories*. Its last 120 or so words were then translated.
  - Each entry gives the stretch, the line, the text before and after, and why.
- **`reviews/whole-works-5.json`:** the review of the fifth batch, in the same shape. `summary` gives the results for each kind of text.
  - 161 stretches were drawn and 151 read. The 117 Latin and Greek ones were put in a fixed order when they were drawn, with the kinds of text in proportion, so that the first 107 make a fair sample by themselves. The 44 German ones were drawn separately, more heavily where the text had been weakest, and all were read.
  - Claude Opus 5.6 weighed each objection against the original, and a second look by the same model checked each decision.
- **`reviews/whole-works-5-assembly.json`:** corrections to the fifth batch that are not in the record of the review, with the wording before and after.
  - In the *Chronicon Paschale*, 45 lines stood beside the wrong line of the original, or were left in Latin. That edition prints Greek and Latin by turns and breaks sentences where its pages end.
  - In two more works the English had slipped by one line over a long passage: Claudius Marius Victor's *Alethia* and the Zürich sermons (`rem_anonymous_m171`), 210 lines in all. A script found them. It compares the words of each English line with those of its own original and of the lines near it, by word pairs learnt from the translations themselves. It was run on every whole work and on the cited passages in Latin, Greek and German, and what it found was read. In trials with slips made on purpose it saw nearly all of those that ran for five lines or more. It found no others.
  - Four lines elsewhere: Greek words left without a gloss, a mistranslated verse, and a line that stopped before its last word.
  - The German works, most of all the sermons, quote Latin and mostly put it into German themselves. Codex's sample showed that some of it stood with no English near it, so every line with Latin in it was looked at again. English in brackets was added at 64 places in 23 works.
  - The last check before release added the rest: lines where it found the English wrong, slips that the translators' own notes admitted, notes that no longer fitted their English, headings and labels left short, and lines that began with a stray stop or comma. Fresh readers of the same model then read these corrections, and what they found is here too.
  - `marks` lists what belongs to the printed page and had been carried over into the English: page numbers, bars that show where a page of an older edition began, and the letters and numbers of an editor's footnotes.
  - Not listed there: the translator had put some words of the original between `<i>` tags, in 12 of these files and 26 older ones. They stand between stars now, as `FORMAT.md` says.
- **`reviews/whole-works-earlier-corrections.json`:** what the last check led to in files published before version 1.6, in the same shape.
- **`BRIEF-second-reading.md`:** the briefs for the second reading of the Middle High German works: the reader's, the judge's, and the one for bringing the notes into line.
- **`reviews/whole-works-5-second-reading.json`:** every line that reading changed, before and after, with the reason.
- **`reviews/whole-works-5-third-reading.json`:** the same for the third reading, of the stretches with lines in the manuscript's own spelling.
- **`searches/whole-works-1-to-4.json` and `searches/whole-works-5.json`:** what the search before version 1.6 found for each whole work: `complete`, `partial`, `none` or `unsure`, with the translation, an address for all but one of the findings, and what that page shows. `BRIEF-search.md` is the searchers' brief for the fifth batch. Apart from the seven declamations of Libanius whose English was already known, every work but two was looked up by at least two readers, and every find was tested. The two files have the outcome.
