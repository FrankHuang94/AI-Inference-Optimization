"""The tiny engine of page 3.17: every switch must leave the answers unchanged, and its bookkeeping must add up. No download needed."""
import json, random, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "labs/tiny-engine"))
import tiny_engine as T

M = T.Model.random()
LETTERS = [""] * 3 + [chr(i) for i in range(32, 127)] + ['{"', '":', '", "', "12", "ab", "}"]
VOCABULARY = LETTERS + [""] * (300 - len(LETTERS))


def prompts(n=9, shared=0, seed=1):
    r = random.Random(seed); start = [r.randrange(3, 300) for _ in range(shared)]
    return [start + [r.randrange(3, 300) for _ in range(r.randrange(3, 60))] for _ in range(n)], [r.randrange(2, 40) for _ in range(n)]


def answers(engine, jobs):
    q = [engine.add(p, n) for p, n in zip(*jobs)]; engine.run()
    return [r.answer for r in q], q


class TestTinyEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jobs = prompts(); cls.right, _ = answers(T.Engine(M, cache=False, batching="one"), cls.jobs)

    def same(self, jobs=None, right=None, **k):
        e = T.Engine(M, **k); a, q = answers(e, jobs or self.jobs); self.assertEqual(a, right or self.right); self.assertEqual(e.memory.room(), e.memory.pages); return e, q

    def test_every_switch_gives_the_same_answers(self):
        for k in (dict(batching="one"), dict(batching="group", seats=4), dict(seats=4), dict(reserve=40), dict(budget=16), dict(budget=7, seats=3), dict(guesser=T.CopyGuesser(look=1)), dict(guesser=T.SmallModelGuesser(M)), dict(guesser=T.SmallModelGuesser(T.Model.random(seed=5)), seats=3)):
            with self.subTest(**k):
                self.same(**k)

    def test_text_with_the_old_and_the_new_library(self):
        """Version 1.0 of `tokenizers` moved encode and decode into a compiled object. The lab must run with both."""
        import types
        ready = types.SimpleNamespace(encode=lambda s, add_special_tokens: types.SimpleNamespace(ids=[len(s)]), decode=lambda ids: "ok")
        new = types.SimpleNamespace(compile=lambda: ready); saved = sys.modules.get("tokenizers")
        try:
            for made in (ready, new):
                sys.modules["tokenizers"] = types.SimpleNamespace(Tokenizer=types.SimpleNamespace(from_file=lambda f, made=made: made)); w = T.Words(); self.assertGreater(w.chat("Why?")[0], 4); self.assertEqual(w.text([1]), "ok")
        finally:
            sys.modules.pop("tokenizers"); sys.modules.update({"tokenizers": saved} if saved else {})

    def test_notes_save_reading(self):
        e, q = self.same(); self.assertEqual(sum(x[1] for x in e.log), sum(r.prompt + len(r.answer) - 1 for r in q))

    def test_a_perfect_guesser_is_always_right(self):
        _, q = self.same(guesser=T.SmallModelGuesser(M)); self.assertTrue(all(r.kept == r.guessed or r.finished for r in q)); self.assertGreater(sum(r.kept for r in q), 100)

    def test_memory_runs_out_and_nothing_is_lost(self):
        e, _ = self.same(pages=9); self.assertGreater(e.evicted, 0)

    def test_pages_fit_more_requests_than_stretches(self):
        a, _ = self.same(pages=20, reserve=40); b, _ = self.same(pages=20); self.assertGreater(max(x[0] for x in b.log), max(x[0] for x in a.log))

    def test_reuse(self):
        jobs = prompts(shared=50); right, _ = answers(T.Engine(M, batching="one"), jobs)
        for k in (dict(batching="one"), dict(seats=3), dict(seats=4, pages=16), dict(guesser=T.CopyGuesser(look=1))):
            _, q = self.same(jobs, right, reuse=True, **k)
        _, q = self.same(jobs, right, reuse=True, batching="one"); self.assertEqual([r.reused for r in q], [0] + [48] * 8)

    def test_a_different_opening_shares_nothing(self):
        m = T.Memory(M, 20, True); t = m.take(3); m.remember(list(range(3, 51)), t, 48); m.give_back(t)
        self.assertEqual(m.find([9] + list(range(4, 60))), []); self.assertEqual(m.find(list(range(3, 60))), t)

    def test_any_path_through_the_template_is_valid(self):
        form = T.Template(['{"a": "', T.TEXT, '", "b": "', ["yes", "no"], '", "c": ', T.NUMBER, "}"], VOCABULARY, 2); r = random.Random(3)
        for _ in range(200):
            place, text = (0, ""), ""
            while True:
                t = r.choice([i for i, ok in enumerate(form.mask(place)) if ok])
                if t == 2:
                    break
                text += VOCABULARY[t]; place = form.after(place, t)
            d = json.loads(text); self.assertIn(d["b"], ("yes", "no")); self.assertTrue(d["a"] and d["c"] >= 0)

    def test_the_engine_keeps_to_the_template(self):
        form = T.Template([["yes", "no"], ', "12"'], VOCABULARY, 2); e = T.Engine(M); q = [e.add(p, 40, form) for p in self.jobs[0]]; e.run()
        self.assertTrue({"".join(VOCABULARY[t] for t in r.answer) for r in q} <= {'yes, "12"', 'no, "12"'}); self.assertTrue(all(r.answer[-1] == 2 for r in q))

    def test_the_file_is_short(self):
        self.assertLess(len((ROOT / "labs/tiny-engine/tiny_engine.py").read_text().splitlines()), 1000)


if __name__ == "__main__":
    unittest.main()
