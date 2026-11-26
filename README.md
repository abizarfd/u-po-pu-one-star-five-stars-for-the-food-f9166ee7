# One Star, Five Stars for the Food

An alien tourist gives planet Earth a one-star review — and still admits the
food was excellent.

## Entry

> ★☆☆☆☆ I waited forty of your minutes in line just to be scanned by a
> beeping box, but the tacos were worth the interrogation.

One sentence, 125 characters. Title: **The Beeping Box**.

## How it works

`main.py` (Python 3.13, standard library only) holds three drafts and picks
one with `audit_variants()`, a small deterministic rubric built on the judge
brief: the review glyphs first, exactly one sentence, one concrete dish, alien
vocabulary, and a freshness penalty for the subjects every other entrant
reaches for first (gravity, sleep, weather). Run `python3 main.py --audit`
to see the ranking. The winning sentence is written to `/output/entry.txt`
(or `$OUTPUT_PATH`).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
