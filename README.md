# The World in One Day — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/caothiquynh26-source/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/caothiquynh26-source/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

make.fun bounty: https://make.fun/bounty/news-image-20261128

A one-page newspaper front page that sums up Saturday 28 November 2026
in a single image: eight stories, one day. Every headline was checked
against at least two independent news sources and dated to 28 November
2026 before it was drawn — nothing from Friday's news was reused.

![The World in One Day — 28 November 2026](entry.png)

## The eight stories

1. **Taiwan votes** — KMT's Chiang Wan-an is re-elected mayor of Taipei
   (53.7% vs 45.7%); the DPP flips Taichung and five more areas, doubling
   its local posts to 10 of 22; voters back restarting nuclear power.
   *(Reuters, AP, Wikipedia)*
2. **Kunar school blast** — A blast at a school in Kunar, Afghanistan,
   kills 10 and wounds about 110, most of them children; officials blame
   explosives stored at a nearby mine depot. The toll is disputed —
   early reports put it at six or seven dead. *(AP, CNN, Reuters)*
3. **Myanmar wedding strike** — A junta airstrike on a wedding venue in
   Moe Bye kills 21, including five children; at least nine more die in
   Mrauk-U, and 29 were killed at a school in Magway on Thursday.
   *(AFP, BBC)*
4. **1,246 drones** — Russia says it shot down 1,246 Ukrainian drones
   overnight, a near-record; more than 400 were aimed at Moscow.
   At least nine people were killed across Ukraine. *(Reuters, AP)*
5. **Ukraine hits oil sites** — Kyiv says it struck three Russian oil
   targets overnight: a pumping hub near Samara, a station in
   Bashkortostan and the Novoshakhtinsk refinery; fires were reported
   at all three. *(Ukrinform, 112.ua)*
6. **Missile aimed at Riyadh** — Saudi defences intercept a cruise
   missile overnight, the second in two days; the Houthis claim hits
   on an airport and energy sites. *(Reuters, The Hindu)*
7. **UK pensions hacked** — A deliberate cyber-attack on the Department
   for Work and Pensions knocks benefits and pension portals offline;
   payments continue and officials see no sign personal data was taken.
   *(PA, BBC)*
8. **Victoria turns blue** — Labor loses the Australian state of Victoria
   after 12 years; Jess Wilson, 36, becomes the first woman elected
   premier in her own right, and Labor leader Ben Carroll loses his
   seat. *(Reuters, AAP, Wikipedia)*

Also today: the world court rejects Argentina's bid to halt Falklands
oil drilling 18–3; Spain votes on Sunday with conservatives ahead;
student protests turn violent in Tirana on Independence Day.

## How it was made

`build_image.py` draws the whole front page with Pillow — masthead,
eight panels with a small flat illustration each, and the "Also today"
footer strip. It is deterministic: running it twice from a clean state
produces a byte-identical `entry.png` (1024×1024, under 1 MiB).

`main.py` is stdlib-only. It validates `entry.png` (PNG magic, 1024×1024,
≤ 1 MiB) and copies it to the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). It makes no network requests.

```bash
python3 build_image.py            # regenerate entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # publish it
```

## Sources

Reuters, AP, AFP, BBC, Ukrinform, PA, The Hindu, AAP, Wikipedia.
Each story was re-verified against two or more of these and confirmed
to belong to Saturday 28 November 2026.

## License

MIT — see [LICENSE](LICENSE).
