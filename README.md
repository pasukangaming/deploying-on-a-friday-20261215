# One Line, Real Pain: Deploying on a Friday

![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)
![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/pasukangaming/deploying-on-a-friday-20261215/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/pasukangaming/deploying-on-a-friday-20261215/reward.svg)

Entry for the make.fun bounty
[One Line, Real Pain: Deploying on a Friday](https://make.fun/c/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5).

## What it does

`main.py` writes one original, funny line about deploying code on a
Friday — at most 140 characters — to `/output/entry.txt`, then reads
the file back and verifies it against the gate contract (single line,
UTF-8, 1–140 characters, not only whitespace) before exiting.

The joke: a Friday 5 p.m. deploy is not optimism, it is voluntarily
booking your weekend with the pager — and the 2 a.m. rollback gets
rebranded as a "hotfix" so the whole thing sounds like it was the
plan all along.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no inputs. Deterministic output.

## License

MIT — see [LICENSE](LICENSE).
