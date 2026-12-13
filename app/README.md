# HSK 2 Study app

One page with all 52 sets: Learn (new pieces, rules, word cards) and Practice
(any mix of sets: listening check, character grid, type the meaning, sentence
builder, pieces grid).

- `data/sets.py`: the official word list, split into 52 sets.
- `data/parts-base.json`: the 50 base character parts.
- `data/content-*.txt`: everything written per set: rules, accepted answers,
  example sentences, character pieces and stories, new pieces.
- `template.html`: the page.
- `build.py`: checks the content and writes `app.html`.

Build: `pip install pypinyin` once, then `python3 app/build.py`.
The build fails if a sentence uses a word from a later set without it being
marked, if a character has no pieces or story, or if a piece is undefined.
