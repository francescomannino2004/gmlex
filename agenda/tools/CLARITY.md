# Clarity rewrite of existing lesson notes (student request, Dec 2026)

Goal: every lesson explained perfectly, easy to read, NOT verbose. Keep ALL content (concepts, numbers, formulas, cases, professor remarks, exam angles, corrections/flags). Do not invent facts.

Input: /tmp/claude-0/-home-user-gmlex/9701f911-1682-5db2-8380-7d99912ad823/scratchpad/up/<id>/notes.json (current live notes) and the quiz files in the same folder (<id>-qNN.json; the question id is the filename without .json).

Rewrite rules
1. Each chapter gets a new field "key": 3–5 short bullet strings (HTML allowed, ≤ 20 words each) = the takeaways of that chapter. They are shown in an "In short" box at the top of the chapter.
2. Chapter html: one idea per paragraph, paragraphs of 2–4 sentences, sentences ≤ 25 words where possible. Cut repetition and filler ("it is worth noting", "in other words" chains). Target length: same or up to 20% shorter than now.
3. Define every technical term the first time it appears (bold term + plain definition). Bold only the 3–6 key terms per chapter, not whole phrases.
4. Use <h3> sub-headings inside long chapters (every ~3 paragraphs) so the structure is visible.
5. Mechanisms and processes as numbered steps (<ol>) or a .flow; comparisons as tables; worked examples as numbered steps with every computation shown and checked (KaTeX), ending with the result in bold.
6. Keep boxes (def/remember/why/example/read/exam) but max 4 per chapter; box text short.
7. intro: max 2 short paragraphs. message: one sentence. thread: one short question per chapter. recap: keep "Numbers/terms to know" and "Exam angle", in bullet form.
8. English as before; no backticks; same chapter ids (c1, c2…) and order.
9. Quiz: keep every question id and content; update each "quote" so it is an exact sentence of the new chapter text (plain text, found after stripping HTML). If a quoted idea was removed, put it back.

Output: write the full notes object to SP/out/<id>.notes.json and the quiz as an array (each item with "id") to SP/out/<id>.quiz.json, then run node SP/prep.js <id> until it prints OK.
10. VISUALS (student request): wherever the course uses a graph, curve, matrix or diagram that matters (from slides/notes: e.g. S-curves, adoption curves, payoff diagrams, valuation charts, 2x2 matrices, process flows, timelines), include it. Draw graphs with matplotlib (dpi 200, ~7in wide, white background, navy #17365D / orange #D9822B / grey, labelled axes, no top/right spines, numbers only from the notes) into SP/figs/<lessonId>/<name>.png, Read each PNG to check it, and embed it in the chapter as <figure><img src="ASSET:<lessonId>/<name>.png" alt="…"><figcaption>How to read it: …</figcaption></figure>. Diagrams can also be .flow, tables or <pre class="mermaid">. Aim for 1–3 visuals per lesson where they genuinely explain something; list the PNGs in your final reply.
