After inflation, tuition at US public four-year colleges has fallen 13% since 2015, to an average of $9,900 a year in 2023-24. That ends half a century in which it more than quadrupled. This dataset gives the average price of tuition, fees, room and board for a full-time undergraduate at public and private colleges since 1963.

## What stands out

- **The sticker price kept rising; inflation overtook it.** Public four-year tuition rose from $8,800 in 2015-16 to $9,900 in 2023-24, but prices in general rose faster. Most of the fall after inflation came from 2020 on.
- **Community colleges cost just over a third as much.** Public two-year colleges charged $3,700 in 2023-24, down 11% after inflation from their 2020 peak.
- **Private non-profit colleges charge four times as much as public ones,** $39,400 a year. They have become cheaper too, by 9% after inflation since 2019.
- **Living costs more than learning at a public college.** Room and board came to $13,300 at public four-year colleges in 2023-24, against $9,900 for tuition.

## Data

- `data/tuition-by-year.csv`: average tuition and required fees for each type of college, one row per academic year, in the dollars of the day and adjusted for inflation.
- `data/charges.csv`: every figure in the source table: total, tuition and fees, room, and board, by type of college and two or four years.

There are no figures for 1964-65 to 1967-68. Split figures for non-profit and for-profit colleges start in 1999-2000.

## Caveats

- These are list prices, before grants and scholarships. Most students pay less, especially at private colleges.
- For public colleges the figures use the local (in-district) price, not the higher one charged to students from other states.
- **The mix of colleges changes.** A community college that starts to offer bachelor's degrees counts as four-year from then on, which pulls the four-year average down. The College Board's own series for in-state four-year tuition fell 7% over the same years, not 13%. From 1996-97 the table covers only degree-granting colleges whose students can get federal aid.
- Figures for 2023-24 are provisional. Room and board figures for 1985-86 are estimates, and board figures from 1986-87 are measured differently from earlier ones.

## Source and licence

US Department of Education, National Center for Education Statistics, [Digest of Education Statistics 2024, table 330.10](https://nces.ed.gov/programs/digest/d24/tables/dt24_330.10.asp), prepared November 2024 and retrieved 22 December 2026. A work of the US federal government, in the public domain in the United States.

## Upkeep

Updated annually, when a new edition of the Digest appears. A GitHub Actions job looks for one every month, rebuilds the files with `python3 scripts/build.py`, checks them and commits. The figures quoted above are from the 2024 edition, the newest on 22 December 2026.
