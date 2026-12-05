# 6 stories, 4 regions, $42,000 — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/muhamadyusufseptian6-lab/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/muhamadyusufseptian6-lab/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world news of **Saturday, 5 December 2026** — entry for the
[make.fun bounty](https://make.fun/bounty/news-image-20261205) of the same name.
`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`.
The image is a JPEG (named `entry.png`, as the gate allows), 1024×1024,
308,697 bytes, SHA-256 `e4441309647753345c08f20520676915d3f217473a651a541c7d4caf8d87aa99`.
Running `main.ts` twice produces byte-identical output.

## The six stories

1. **Bitcoin crashes below $50,000** (markets, USA) — first time since August 2024,
   down 67% from its $126,000 peak, after a US warning that AI could crack the
   encryption behind crypto. Sources: WSJ, Investopedia, Barron's, NY Post.
2. **Firing squad at Fort Hood today** (justice, USA) — Nidal Hasan, who killed
   13 soldiers in 2009, is set to die at 1 p.m. CT after the Supreme Court cleared
   the way; the first US military execution since 1961. Sources: USA Today, AP.
3. **Bolton gets 6 months in prison** (politics, USA) — the ex-Trump adviser was
   sentenced for keeping classified notes for his memoir; $2.25m fine, prosecutors
   had asked for 5 years. Sources: CNN, WSJ, AP.
4. **Narang takes charge of Indian sport** (sport, India) — Olympic shooting
   medallist Gagan Narang, 43, formally takes over as IOA president today, the
   first Olympic medallist to lead it. Sources: PTI, ISSF.
5. **González joins Machado at pilgrimage** (politics, Venezuela) — back from
   27 months in exile since Thursday, the opposition leader appears with María
   Corina Machado at the Coromoto pilgrimage in Guanare today. Sources: AP, El País.
6. **Gaza's tents flood for a fourth day** (humanitarian, Gaza) — the winter storm
   has flooded 22,500 tents and a 5-year-old drowned; 1.5 million displaced people
   face cold, sewage and torn shelter. Sources: UN, AP, Gaza Government Media Office.

Also on the day: Trump backs Nvidia chief Jensen Huang ("nothing criminal");
Vance met Gulf officials to align Iran messages (Axios); Chess Game 10 today,
Sindarov leads Gukesh 5–3; Andhra and Baroda reach the Syed Mushtaq Ali Trophy
final; World Soil Day and International Volunteer Day.

The image also carries a DATE CHECK: nine big stories deliberately left out
because they belong to another day (RBI's rate hike, Kyiv strikes, the UN's
$2.8bn Horn of Africa appeal, the Nobel chair's ousting, the Lebanon grenade,
the Kuno cheetah cubs, the women's quota bill, Kim's China visit, US jobs).

## Photos

Every main panel uses a real event photo from Wikimedia Commons plus a small
flag of the country the news came from. Full credits:

- Bitcoin: "Bitcoin BTC golden coin with the symbol" (2022), CC BY-SA 2.0.
- Fort Hood: US Army photo of soldiers at the Main Gate Entrance, Fort Hood,
  Texas (2001), public domain.
- Bolton: John R. Bolton official photo (2018), public domain.
- Narang: Gagan Narang wins gold, XIX Commonwealth Games Delhi 2010,
  Government of India (GODL-India).
- González: "Edmundo González Urrutia" (2025), CC BY-SA 2.0.
- Gaza: "Flooded tents of displaced Palestinians due to heavy rain in
  Deir el-Balah, Gaza Strip" (January 2025), CC BY-SA 3.0 IGO — a file photo
  of the same scene, labelled FILE PHOTO in the image, because no freely
  licensed photo of this week's storm exists yet.
- Flags: Flag of the United States, Flag of India, Flag of Venezuela,
  Flag of Palestine (Wikimedia Commons, public domain).

## How it was built

`compose.py` (Python 3 + Pillow, run locally) lays out the broadsheet from the
photos in `assets/` and writes `entry.png` deterministically — two runs give
byte-identical output. `main.ts` only copies that file. No network is used at
runtime; every asset lives in this repository.

Referral: 515temp1
