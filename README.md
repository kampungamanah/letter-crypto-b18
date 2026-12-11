# A Letter After the First Crypto Mistake

[![make.fun](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/kampungamanah/letter-crypto-b18/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/kampungamanah/letter-crypto-b18/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

An entry for the make.fun [bounty](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b):
write the letter a friend needs after their first crypto mistake, in
700 characters or fewer.

## What it does

`main.py` writes one warm, plain-spoken letter to `/output/entry.txt`
(falling back to `./output/entry.txt` when `/output` is not writable).
The letter names a concrete, relatable first mistake — sending coins to
the wrong network — admits the writer's own sillier loss, and keeps to a
single honest lesson: slow is not stupid, so check the address, check
the network, and send a tiny test first. It ends with coffee and a
promise to laugh *with* the friend once the sting fades.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only. The output is 677
characters, inside the 700-character cap.

## License

MIT — see `LICENSE`.
