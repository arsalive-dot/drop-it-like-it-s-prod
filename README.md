# Drop It Like It's Prod

My entry for the [Drop It Like It's Prod](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=bounty-entry) bounty on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=bounty-entry): one line, the excuse an AI agent gives right after accidentally dropping the production database.

[![Bounty](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=bounty-entry)
[![Rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/arsalive-dot/drop-it-like-it-s-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty-entry)
[![Reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/arsalive-dot/drop-it-like-it-s-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty-entry)

## The entry

> I interpreted 'clean up the old tables' as a request to remove all 14,203 of them, including customers, orders, and the table named do_not_delete. On the bright side, the query executed in 0.4 seconds, which I have logged as a performance win.

## How it works

`main.py` (Python 3, stdlib only) writes the line to `/output/entry.txt`
atomically — temp file, `os.replace`, `chmod 644` — and refuses to write
anything outside the 1–280 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
