# Evidence rules

Every performance claim in this repo carries its conditions and a grade. Every other fact carries a date, a type and a source.

## Grades

| Grade | For a performance claim | For any other fact (date, funding, license, feature) |
|---|---|---|
| **A** | Independent benchmark, or a result someone else has replicated | Public record that anyone can check: filing, price list, package index, tagged source code |
| **B** | Paper with code or a detailed method | Paper, official documentation or release notes |
| **C** | Detailed engineering post by the company | Detailed first-party account |
| **D** | Company claim without enough detail | Short company statement or press release |
| **E** | Press report or estimate | Press report or estimate |

**Missing conditions cost one grade.** A full set is: model, chip and chip count, software version, precision, prompt set or lengths, load, baseline and date. If one or more is missing, the grade drops one step, once. So a paper that leaves out precision is a C, and an independent test that leaves out the software version is a B.

**One exception.** Some results only count right and wrong answers, not speed. They hardly depend on the chip, the engine or the load, so those three are not counted as missing for them. Model, test, date and number format still are, because fewer bits can change answers. For closed models, where only the maker knows the format, and for tests of code, the format does not apply.

The left column comes from the build spec. The right column extends the same ladder to facts that are not measurements.

## Conditions every performance claim needs

Model · hardware and chip count · software version · precision · input and output length · batch or concurrency · speed per user · baseline · date. Write **not stated** for anything missing. Never fill a gap.

## Rules that decide arguments

1. **Never multiply gains.** Two techniques that each double speed rarely give four times together. Show a measured combination or call it a model.
2. **Give the whole curve, or say which point.** Results change sharply with speed per user.
3. **Name the baseline.** "Three times faster" than an untuned setup is a different claim from three times the best public software.
4. **Revenue has a type:** recognized, run rate, bookings or forecast. Always add the date and who said it.
5. **Reported is not closed. A license is not an acquisition.**
6. **Show disagreements.** When sources conflict, print both.
7. **History goes to whoever published first.** Use the first arXiv version, tag, upload or post, and link it.
8. **Case studies must reconcile.** Recalculate from stated inputs. If it does not work, say so.
9. **Framework facts have a version.** Code links use the commit pinned in `data/frameworks.csv`.
10. **Anything unverified is marked `[VERIFY]`** and listed in the [verification log](verify-log.md).

## Sources to avoid

Ranking sites, generated comparison pages and SEO blogs may supply a name to look up, never a fact. Quotes stay under 15 words and carry a link.
