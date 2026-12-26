# Has a person already translated this work into English?

An open library is about to publish AI translations of these works. Each file's header will say: "we could find no complete English translation of it by a person." That sentence is a public claim, so it must be true. The list was made by a quick bulk search, and that search has been wrong before: it missed J. W. Thomas's book with the *Strassburg Alexander* (1989), and seven declamations of Libanius in books by Russell (1996), Heath (1995) and Ogden (2002). Your job is to find what it missed. Finding a translation is a success, and so is an honest "none".

Your pack is a JSON list. Each entry has a key, the author and title as the library gives them (often German or Latin, often naming one manuscript), what the work is, its length, and what the earlier search found, which may be wrong.

## For each work

1. Work out what the text is and what English-speaking scholars call it. Many entries are one manuscript's copy, or a fragment, of a text known under another name. A complete English translation of the same text made from another manuscript or edition counts, if it covers what the library's copy holds.
2. Use what you know for leads: who has translated in this field, which series print such translations, which theses, journals, source books and websites carry them. Then confirm every lead on a page. Do not report a translation from memory alone.
3. Search the web, at least two differently worded searches for a literary, religious, scientific or historical work: the usual English name with "English translation" or "translated by", and the author or text with the likely series or translator. One search is enough for charters, city books and minor documents. Use WebSearch in "standard" mode, and "extended" only when a promising lead stays unclear. Open a page (WebFetch) when a result does not settle it.
4. Decide:
   - **complete**: a person or persons have put all of what the library holds into English, in one book or across several. Volumes that are only announced do not count; say so in the note.
   - **partial**: only part is in English. Say which part, by whom, where. For a long work say roughly what is still missing.
   - **none**: nothing beyond a few quoted lines.
   - **unsure**: you found a real sign of a complete translation and could not settle it.
   English made by a machine or with no translator named does not count as a person's; give its address in the note.
5. Be exact. A critical edition with an English introduction or commentary is not a translation. A summary or retelling is not a translation. A book about a text is not a translation of it.

## What to write

Write your results as a JSON list to the file you are told to write, one entry for every key in the pack, in this shape:

{"key": "...", "verdict": "complete" | "partial" | "none" | "unsure", "who": "translator, title, publisher, year", "url": "the page that shows it", "evidence": "what that page says, in your own words, in one sentence", "part": "for partial: which part is in English and what is missing", "confidence": "high" | "medium" | "low", "note": "anything else a careful librarian would want to know, or empty"}

Leave "who", "url", "evidence" and "part" empty where there is nothing. Save the file as you go, every five works or so, so that nothing is lost. When every key is in it, check that it is valid JSON and that no key is missing.
