"""Build the reference pages that are lists: glossary, key papers, master timeline, fast path, flashcards, and the hundred questions of page 6.4, from data/*.csv.

    python scripts/build_reference.py           # write the pages
    python scripts/build_reference.py --check   # fail if a page is out of date
"""
import csv
import html
import os
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/checks"))
import common  # noqa: E402
REF = ROOT / "docs/reference"
PAGE = {str(p["id"]): p for p in yaml.safe_load((ROOT / "data/outline.yml").read_text(encoding="utf-8"))["pages"]}
MONTH = "January February March April May June July August September October November December".split()


def rows(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def to(path):
    """A link target from docs/reference to a file of this repository."""
    return os.path.relpath(ROOT / path, REF).replace(os.sep, "/")


def see(ids, word=""):
    """Links to pages by their number; pages that are not written yet are left out."""
    out = [f"[{word}{i}]({to(PAGE[i]['path'])})" for i in ids.replace(" ", "").split(";") if i and PAGE[i]["status"] != "planned"]
    return " · ".join(out)


def day(d):
    y, m, t = (d.split("-") + ["", ""])[:3]
    return " ".join(x for x in (str(int(t)) if t else "", MONTH[int(m) - 1] if m else "", y) if x)


def head(title, kind, question, minutes, short):
    return [f"# {title}", "", f"**Type:** {kind} · **Checked:** 2026-12-31 · **Question:** {question} · **Reading time:** {minutes}", "", "## The short version", ""] + [f"- {x}" for x in short] + [""]


def related(*ids):
    return ["## Related pages", "", "- " + " · ".join(f"[{PAGE[i]['title'].rstrip('.')}]({to(PAGE[i]['path'])})" for i in ids if PAGE[i]["status"] != "planned"), ""]


def chips():
    """The chips that the pages name most, from data/hardware_generations.csv, with the middle rent of December 2026."""
    h = {x["hardware_id"]: x for x in rows("hardware_generations.csv")}; rent = {x["chip"]: x for x in rows("calc/rent_by_term.csv") if x["term"] == "by the hour"}; out = []
    for n in rows("calc/chip_names.csv"):
        x = h[n["hardware_id"]]; when = f"announced {day(x['announced'][:7])}" if x["announced"] else f"on sale {day(x['shipped'][:7])}"; r = rent.get(n["rent_row"])
        out.append(f"| {n['short']} | {x['vendor'].split(' (')[0]}, {when} | {n['what_it_is']} | {float(x['memory_gb']):g} GB | {'$%.2f' % float(r['usd_per_chip_hour']) if r else ''} |" if x["memory_gb"] else f"| {n['short']} | {x['vendor']} | {n['what_it_is']} | | |")
    return ["## Chips by name", "", "By maker, and from old to new. A rack is one machine of many chips.", "", "| Name | Maker and date | What it is | Fast memory of one chip | Rent by the hour |", "|---|---|---|---|---|"] + out + ["", "Rents are the middle of public price lists on 20 December 2026 (American Compute, grade C; for the GB300 only four sellers). Blank: we have no such count. More on [page 3.18](../part-3-frameworks/3.18-hardware.md). Source: `data/hardware_generations.csv`.", ""]


def glossary():
    r = sorted(rows("glossary.csv"), key=lambda x: re.sub(r"[^a-z0-9]", "", x["term"].lower().replace("µ", "u")))
    out = head("Glossary", "reference", "what does this word mean, in one plain sentence?", "for looking up",
               [f"**{len(r)} words**, each in plain English. The page behind each is where the idea is used, often in plainer words.", "[Chips by name](#chips-by-name): which one is newer, which one is a rack, and what an hour costs.", "Our own words beside the trade words are listed on [page 0.1](../part-0-start-here/0.1-one-page-map.md).", "Some words mean two things. Kernel, router, foundry and Triton are the usual traps; the entry says so.",
                "Words in capital letters stand under their letters: TTFT is under \"Time to first token\"."])
    out += ["## Where the words belong", "", f"![Request path from question to answer, with the words of this glossary placed where they are used: tokens and gateway at the entrance, scheduler and batch in the engine, KV cache beside it, kernels and chips below, and the measures of speed at the exit.]({to('docs/assets/svg/glossary-path.svg')})", "",
            "**Figure 1. The words follow the request, from the text that comes in to the money.** Source: this repo, `data/glossary.csv`, December 2026.", ""] + chips() + ["## The words", ""]
    letter = ""
    for x in r:
        a = re.sub(r"[^A-Z]", "", x["term"].upper().replace("µ", "U"))[:1] or "#"
        if a != letter:
            letter = a; out += [f"### {a}", ""]
        out.append(f"- **{x['term']}.** {x['meaning']}" + (f" ({see(x['page'])})" if see(x["page"]) else ""))
        out.append("") if False else None
    out = [x for x in out if x is not None]
    txt = []
    for i, x in enumerate(out):                                      # an empty line before each new letter
        if x.startswith("### ") and txt and txt[-1] != "":
            txt.append("")
        txt.append(x)
    return txt + ["", "## Related pages", "", "- " + " · ".join([f"[{PAGE[i]['title']}]({to(PAGE[i]['path'])})" for i in ("0.1", "0.2", "0.3")] + (["[flashcards](flashcards.md)"] if PAGE["R.6"]["status"] != "planned" else [])), ""]


def papers():
    r = rows("key_papers.csv"); word = {"1": "easy", "2": "medium", "3": "hard"}
    out = head("Sixty key papers", "reference", "which papers made the field, what did each show, and which are worth your evening?", "15 minutes",
               ["**Sixty papers in eleven groups.** For each: what it showed, why to read it, how hard it is, and the page here that uses it.",
                f"**Short of time?** Start with the {sum(x['effort'] == '1' for x in r)} marked \"easy\". They need no background in programming.",
                "**The choice is ours:** first of its kind, or in use today, or a needed doubt. It is no ranking. Titles, first authors and dates come from the publishers' own records.",
                "A paper's headline number holds for its own test. The pages here give the conditions."])
    own, leave = (" and ".join(str(i) for i, x in enumerate(r, 1) if f(x)) for f in (lambda x: "Claude" in x["showed"], lambda x: x["title"].startswith("GPTQ") or "Disaggregated Quantization" in x["title"])); out += [f"(Conflict note: Anthropic made the author of this page. Its tool Claude Code is in papers {own}, and one author of papers {leave} is [on leave there](https://daslab.ista.ac.at/).)", ""]; yr = lambda a, b: sum(a <= int(x["date"][:4]) <= b for x in r)
    n = {}
    for x in r:
        n.setdefault(x["section"], []).append(x)
    out += ["## When they appeared", "", f"![Timeline of the sixty papers by year and group. {yr(2008, 2008)} in 2008, {yr(2015, 2015)} in 2015, {yr(2017, 2019)} from 2017 to 2019, and {yr(2022, 2024)} from 2022 to 2024, when batching, paging, guessing ahead and the split of reading and writing were all published.]({to('docs/assets/charts/key-papers-timeline.svg')})", "",
            "**Figure 1. Most of today's engine was published within three years.** Source: arXiv, USENIX and ACM records, `data/key_papers.csv`, December 2026.", ""]
    k = 0
    for sec, xs in n.items():
        out += [f"## {sec}", "", "| | Paper | What it showed | Why read it | Level | Here |", "|---|---|---|---|---|---|"]
        for x in xs:
            k += 1
            who = x["first_author"] + (" and others" if int(x["authors"]) > 1 and x["first_author"] not in ("DeepSeek-AI", "Kimi Team") else "")
            pg = next(p for p in PAGE.values() if p["path"] == x["page"])
            out.append(f"| {k} | [{x['title']}]({x['source_url']})<br>{who}, {x['organization']}, {day(x['date'][:7])} | {x['showed']} | {x['read_for']} | {word[x['effort']]} | [{pg['id']}]({to(x['page'])}) |")
        out.append("")
    return out + related("2.0", "3.0", "R.3", "R.5")


def timeline():
    m = {x["milestone_id"]: x for x in rows("milestones.csv")}; t = rows("master_timeline.csv")
    t = sorted(t, key=lambda x: m[x["milestone_id"]]["date"])
    name = {"technique": "Technique", "engine": "Engine", "model": "Model", "price": "Price", "company": "Company", "chip": "Chip"}
    star = sum(x["turning_point"] == "yes" for x in t); n = (ROOT / "docs/interactive/breakthrough-timeline.html").read_text(encoding="utf-8").count('{"id":"')
    out = head("Master timeline", "reference", "what happened when, across techniques, engines, models, prices, companies and chips?", "15 minutes",
               [f"**{len(t)} events** from {m[t[0]['milestone_id']]['date'][:4]} to December 2026, chosen from the {len(m):,} in `data/milestones.csv`.",
                f"**★ marks {star} turning points.** The choice is ours.",
                "Each date is that of the first public source that we found, and each row links to it. A date with only a year or month means that the source gives no day.",
                f"To search and filter {n:,} of them, open the offline [breakthrough timeline]({to('docs/interactive/breakthrough-timeline.html')}). Events of one company without a technique are on the company pages."])
    out += ["(Conflict note: Anthropic made the author of this page. It or its tool Claude Code is in five rows: cached text of August 2024, Claude Code of February 2025, the prices of Claude Fable 5.1, its listing in November 2026, and µSmith.)", "", "## The shape of it", "", f"![Timeline of six lanes, techniques, engines, models, prices, companies and chips, from 2015 to 2026. The turning points are named. Before 2022 the lanes are thin; from 2023 on most are crowded.]({to('docs/assets/charts/master-timeline.svg')})", "",
            "**Figure 1. Ideas first, engines next, then prices and purchases.** Source: `data/master_timeline.csv`, December 2026.", ""]
    year = ""
    for x in t:
        e = m[x["milestone_id"]]; y = e["date"][:4]; y = "Before 2016" if int(y) < 2016 else y
        if y != year:
            year = y; out += ([""] if out[-1] else []) + [f"## {y}", "", "| Date | What happened | Kind | Why it counts | Here |", "|---|---|---|---|---|"]
        d = day(e["date"]); d = (d.rsplit(" ", 1)[0] if y != "Before 2016" and " " in d else d) + (" `[VERIFY]`" if "[VERIFY]" in e["notes"] else "")
        out.append(f"| {d} | {'★ ' if x['turning_point'] == 'yes' else ''}[{x['event']}]({e['source_url']}) | {name[x['lane']]} | {x['why']} | {see(x['page'])} |")
    return out + [""] + related("2.0", "3.0", "4.0", "4.8", "R.2")


def flashcards():
    r = rows("flashcards.csv")
    out = head("Flashcards", "reference", "can you explain it without looking?", "about 90 minutes for all, or ten minutes a day",
               [f"**{len(r)} cards** in the order of the book. Say your answer aloud, then open the card.", "Every answer has a page number. If you miss a card, read the start of that page.",
                "Numbers are of the end of 2026 if no date is given. Prices and ranks will change first."])
    own = ", ".join(str(i) for i, x in enumerate(r, 1) if re.search("Anthropic|Claude", x["question"] + x["answer"])); out += [f"(Conflict note: Anthropic made the author of these cards. It is in cards {own}.)", ""]
    out += ["## How to use them", "", f"![Five boxes in a row: new, after one day, three days, one week, one month. A right answer moves a card one box on, a wrong answer sends it back to the first box.]({to('docs/assets/svg/flashcards-boxes.svg')})", "",
            "**Figure 1. A right answer moves the card on, a wrong one sends it back.** Source: this repo, after the box method of Sebastian Leitner (1972), December 2026.", ""]
    sec = ""
    for i, x in enumerate(r, 1):
        if x["section"] != sec:
            sec = x["section"]; out += [f"## {sec}", ""]
        out += [f"<details><summary><b>{i}.</b> {html.escape(x['question'], quote=False)}</summary>", "", f"{x['answer']} ({see(x['page'])})", "", "</details>", ""]
    return out + related("R.1", "R.5", "0.3")


def diligence():
    here = ROOT / "docs/part-6-synthesis"; rel = lambda f: os.path.relpath(ROOT / f, here).replace(os.sep, "/")
    link = lambda i: f"[{i}]({rel(PAGE[i]['path'])})" if PAGE[i]["status"] != "planned" else i
    r = rows("diligence.csv"); types = list(dict.fromkeys(x["company_type"] for x in r)); keys = [x for x in r if x["key"] == "yes"]; money = sum(x["theme"] == "Money" for x in r)
    out = ["# 6.4 One hundred diligence questions", "", "**Type:** page 6.4 · **Checked:** 2026-12-31 · **Question:** what should anybody ask who wants to understand a company in this field? · **Reading time:** 12 minutes", "", "## The short version", "",
           f"- **{len(r)} questions for {len(types) - 2} kinds of companies,** with a first group for all of them and a last one for a firm that is being sold. The {len(keys)} most important come with a strong and an evasive answer.",
           "- **A strong answer has a number, a date and a limit.** An evasive one has an adjective.",
           "- **Much of the work can be done before the talk,** from price lists, code, status pages and lists of suppliers.",
           "- The list is for anybody who wants to understand a firm: a customer, a job seeker, a partner, a journalist. It is no advice to buy or to invest, and it is written for no particular reader.",
           "- Behind nearly every question stands a page with the facts that led to it.", "",
           f"(Conflict note: Anthropic made the author of this page. It is a model maker and would have to answer the questions to model makers. The cases behind questions 6 and 96 are its own. Behind 96 it is Claude Opus 4.7, which cuts a text into more tokens.)", "",
           "## If there is time for only five", "", f"![Five boxes in a row: what a free engine cannot do, which paid hours earn, which costs are in the margin, how bad answers are noticed, and what customers would use instead.]({rel('docs/assets/svg/dd-five.svg')})", "",
           "**Figure 1. Five questions that cannot be answered with a slogan.** Source: this repo, our choice, December 2026.", "",
           "The first tests the advantage, the second and third the business, the fourth the craft, and the last one the need.", "",
           "## How to hear an evasive answer", "", f"![Grid of five patterns. The best case instead of the usual one, a share without its base, a word instead of a number, the answer to another question, and a number without a date. Each with an example and the question that brings the talk back.]({rel('docs/assets/svg/dd-evasive.svg')})", "",
           "**Figure 2. Five ways not to answer, and the way back.** Source: patterns from the claims checked in this repo, December 2026.", "",
           "None of these proves bad will. Most people repeat what their own slides say. Ask once more, in plain words, and wait.", "",
           "## What can be checked before the talk", "", f"![Table of eight public traces and what each shows: status page, list of subcontractors, price list and its history, code of the open engines, package index, public speed tests, job advertisements, filings of customers and suppliers.]({rel('docs/assets/svg/dd-before.svg')})", "",
           "**Figure 3. Eight public traces.** Source: the methods used for the company pages of this repo, December 2026.", "",
           "Two warnings. A status page shows what a firm chooses to report. And a list of subcontractors names who *may* see data, not who does the most work.", "",
           "## The questions", "", f"![Heat map of the hundred questions by kind of company and subject. Money leads with {money}.]({rel('docs/assets/charts/dd-map.svg')})", "",
           f"**Figure 4. Money and advantage make up most of the list.** Source: `data/diligence.csv`, December 2026.", "", "**★ marks the thirty most important.** The number at the end is the page with the background.", ""]
    n = 0
    for t in types:
        out += [f"### {t}", ""]; q = [x for x in r if x["company_type"] == t]
        out += ["| | Question | Strong answer | Evasive answer | Page |", "|---|---|---|---|---|"] if any(x["key"] == "yes" for x in q) else []
        plain = []
        for x in q:
            n += 1
            if x["key"] == "yes":
                out.append(f"| ★ {n} | {x['question']} | {x['strong_answer']} | {x['evasive_answer']} | {link(x['page'])} |")
            else:
                plain.append(f"- **{n}.** {x['question']} ({link(x['page'])})")
        out += [""] + plain + [""]
    out += ["## What a list cannot do", "", "A list finds gaps. It does not weigh them. A young firm may answer ten of these badly and still be right about the one thing that counts. And a firm with perfect answers may simply have had practice.", "",
            "In chips the same talk would turn on yield, on the number of design wins and on the age of the process. The nearest thing to yield here is the share of paid hours that earn money (question 15). The comparison breaks on time: a chip design is fixed for years, an engine changes every two weeks. So date every answer.", "",
            "## Related pages", "", "- " + " · ".join(f"[{PAGE[i]['title'].rstrip('.')}]({rel(PAGE[i]['path'])})" for i in ("4.2", "5.3", "6.1", "0.3", "R.4") if PAGE[i]["status"] != "planned"), "",
            "## Sources", "", "- The pages named at each question, with their own sources and grades", "- The choice of questions and the sample answers are this repo's judgment. The evasive answers are in our own words. Some come close to real slogans, for example of Modal and Baseten. That is no judgment on these firms"]
    return out


def minutes(i):
    """Reading time as printed in the header of a page."""
    return int(re.search(r"\*\*Reading time:\*\* (\d+) minutes", (ROOT / PAGE[i]["path"]).read_text(encoding="utf-8"))[1])


QUESTIONS = [("Where do the time and the money go when a model answers?", "0.2;1.1;1.4;5.1"), ("Which techniques are there, and how much does each really save?", "2.0;2.3;2.6;2.7"), ("Which of them combine well, and which cancel out?", "2.17;2.19.2"),
             ("Which layer matters most: model, kernel, engine, cluster or chip?", "2.0;2.19.7;3.15;5.1"), ("Who are the companies, and what is their advantage?", "4.1;4.5.1;4.5.4;4.8"), ("Why did token prices fall so fast, and who can still earn?", "5.2;5.3;4.6.5"),
             ("How did it all begin, and who earned the money?", "2.0;3.0;4.0;4.9"), ("How are the engines built, and which one fits which job?", "3.15;3.1;3.2;3.3"), ("What if AI writes fast code itself?", "2.16;4.5.4;4.7;6.2")]
GOALS = [("Follow a talk between engineers", "0.2;1.1;1.3;2.11", "conversation guide", "docs/reference/conversation-guide.md"), ("Judge a speed claim", "0.3;1.4;3.16;2.17", "roofline explorer", "docs/interactive/roofline-explorer.html"), ("Judge a company", "4.2;4.5.4;5.3;6.4", "company database", "docs/database.html"),
         ("Choose an engine", "3.15;3.16;2.19.8", "framework comparison explorer", "docs/interactive/framework-comparison-explorer.html"), ("Understand the money", "5.1;5.2;5.6;4.6.6", "cost-per-token model", "docs/interactive/cost-per-token-model.html"), ("Judge NVIDIA's lead in software", "3.9;6.2;3.19.6;4.3.14", "framework comparison explorer", "docs/interactive/framework-comparison-explorer.html"), ("See it run", "3.17;1.2;2.7", "tiny engine", "labs/tiny-engine/README.md")]


def fast_path():
    routes = {}
    for x in rows("fast_path.csv"):
        routes.setdefault(x["route"], []).append(x)
    total = {k: sum(minutes(x["page"]) for x in v) for k, v in routes.items()}; name = list(routes); tidy = lambda m: f"{m} minutes" if m < 100 else f"about {round(m / 30) / 2:g} hours"
    out = head("Fast path", "reference", "what should I read first if I do not have time for everything?", "3 minutes",
               [f"**{name[0]}:** three pages give the whole picture.", f"**{name[1]}:** eight more explain how it works and where the money goes.", f"**{name[2]}:** fourteen more, and you can hold your own in a talk with an engineer or a founder.",
                "Each route stands on the one before it. If you have one single question, use the tables below instead.", "Reading times count 200 words a minute and half a minute for each picture."])
    out += ["## Three routes", "", f"![Three lines like a subway map. Half an hour: three stops. One evening: eight stops. A weekend: fourteen stops. Each line starts where the one before it ends.]({to('docs/assets/svg/fast-path-map.svg')})", "",
            "**Figure 1. Stop where your time ends. Each line builds on the one before it.** Source: this repo, `data/fast_path.csv`, December 2026.", ""]
    for k, v in routes.items():
        out += [f"### {k} ({tidy(total[k])})", "", "| Stop | Page | Minutes | Why |", "|---|---|---|---|"] + [f"| {x['step']} | [{x['page']} {PAGE[x['page']]['title'].rstrip('.')}]({to(PAGE[x['page']]['path'])}) | {minutes(x['page'])} | {x['why']} |" for x in v] + [""]
    out += ["## By question", "", "These are the nine questions that the repo was built to answer.", "", "| Question | Read |", "|---|---|"] + [f"| {q} | {see(i)} |" for q, i in QUESTIONS] + [""]
    out += ["## By what you want to do", "", "| You want to | Read | Then try |", "|---|---|---|"] + [f"| {g} | {see(i)} | [{t}]({to(f)}) |" for g, i, t, f in GOALS if (ROOT / f).exists()] + [""]
    out += ["## What to skip at first", "", "- The code excerpts. Each one is explained in the sentence before it.", "- The tables of evidence. Come back when somebody quotes one of the numbers.", "- The deep dives into single companies. Read the one whose name comes up.", "",
            "A word you do not know? Look it up in the " + see("R.1").replace("R.1", "glossary") + ".", ""]
    return out + related("0.1", "R.1", "R.4", "6.5")


bad = 0
for i, f in (("R.1", glossary), ("R.2", papers), ("R.3", timeline), ("R.5", fast_path), ("R.6", flashcards), ("6.4", diligence)):
    if PAGE[i]["status"] == "planned":
        continue
    s, p = re.sub(r"\n{3,}", "\n\n", "\n".join(f())).rstrip() + "\n", ROOT / PAGE[i]["path"]
    s = re.sub(r"(\*\*Reading time:\*\* )\d+ minutes$", lambda m: f"{m[1]}{common.minutes(s)} minutes", s, count=1, flags=re.M)
    if "--check" in sys.argv:
        if not p.exists() or p.read_text(encoding="utf-8") != s:
            print(f"  ERROR: {PAGE[i]['path']} is out of date; run `make reference`"); bad += 1
    else:
        p.write_text(s, encoding="utf-8"); print("wrote", PAGE[i]["path"], len(s.split()), "words")
if "--check" in sys.argv:
    print(f"[{'FAIL' if bad else 'ok'}] reference pages match data/")
sys.exit(bool(bad))
