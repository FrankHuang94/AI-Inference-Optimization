---
name: write-framework-deep-dive
description: Write or revise a framework deep dive in Part 3 (docs/part-3-frameworks/deep-dives). Use for any page of type framework_deep_dive in data/outline.yml.
---

# Write a framework deep dive

Target 3,000 words (2,500 to 3,800), at least 8 pictures including a timeline and an animation or request path. Sample: `docs/part-3-frameworks/deep-dives/3.01-vllm.md`.

## 1. Pin the version first

- [ ] Find the newest stable release (`git ls-remote --tags`, PyPI). Shallow-clone that tag outside the repo.
- [ ] Record version, date and the full 40-character commit in `data/frameworks.csv`. Put the line `**Version read:** vX.Y.Z, commit <40 hex>` in the page header.
- [ ] Every source link is `https://github.com/<org>/<repo>/blob/<commit>/<path>#Lx-Ly`. Check the line numbers against the clone.

## 2. Read the code before describing it

Follow one request: API route → tokenizer → engine queue → scheduler → memory manager → executor → model runner → sampler → output. Write down file, function and line for each hop. Then read the defaults in the config classes. **Defaults change between releases, and blog posts are usually out of date.** If docs and code disagree, trust the code and say so.

## 3. The 14 sections

Use the headings in `data/templates.yml`. Notes:

- **History:** founders, first release, turning points, rewrites, and mistakes the team admitted. Prove dates with tags, uploads or posts.
- **Core idea:** one annotated excerpt under 25 lines, with link and license. Explain it in plain English above the code.
- **Support table:** all 16 techniques. "Since" only when a release note or the history proves it; otherwise write "not checked".
- **Setup guide:** one sensible starting command and the ten settings that matter, each with its default **at this version** and what it trades.
- **Performance evidence:** independent first. Give conditions. Include a result where it loses.
- **Community health:** compute contributors and release pace from the repository; state the method. Report companies, not private emails.
- **When not to use it** must be concrete.

## 4. Pictures

Timeline, family tree or borrowed ideas, architecture, request path, scheduler animation, memory manager, runner and kernels, several machines, release pace or contributors, performance.

## 5. Finish

`make check`, `make check-external` for the source links, look at every picture, update `PROGRESS.md`, commit.
