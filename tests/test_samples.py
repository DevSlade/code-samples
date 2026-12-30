# Copyright (c) 2026 James Stewart (LogicalCapybara). All rights reserved. See LICENSE.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from crawler.relevance import Topic, normalize
from forecasting.blind_test import seal, skill, solve
from rentals.rank import Listing, haversine_miles, rank
from transcripts.captions import fts_query, paragraphs, parse_vtt


class Transcripts(unittest.TestCase):
    def test_rolling_captions_are_not_repeated(self):
        vtt = "WEBVTT\n\n00:00:01.000 --> 00:00:02.000\nhello\n\n00:00:02.000 --> 00:00:03.000\nhello there"
        self.assertEqual(parse_vtt(vtt), [(2, "hello there")])

    def test_a_long_pause_starts_a_new_line(self):
        timed, plain = paragraphs([(0, "One."), (60, "Two.")])
        self.assertEqual(timed, "[00:00:00] One.\n[00:01:00] Two.")
        self.assertEqual(plain, "One. Two.")

    def test_search_words_cannot_break_the_query(self):
        self.assertEqual(fts_query('cats" OR dogs'), '"cats" "OR" "dogs"*')
        self.assertIsNone(fts_query("!!!"))


class Rentals(unittest.TestCase):
    def test_one_degree_of_latitude(self):
        self.assertAlmostEqual(haversine_miles((0, 0), (1, 0)), 69.1, places=1)

    def test_closest_first_repeats_gone_unknown_last(self):
        homes = [Listing("no pin", "n"), Listing("far", "f", lat=1, lon=0), Listing("near", "a", lat=.1, lon=0),
                 Listing("near", "a", lat=.1, lon=0)]
        self.assertEqual([h.title for h in rank(homes, (0, 0))], ["near", "far", "no pin"])
        self.assertEqual([h.title for h in rank(homes, (0, 0), max_miles=10)], ["near", "no pin"])


class Crawler(unittest.TestCase):
    def test_tracking_is_removed(self):
        self.assertEqual(normalize("/a?utm_source=x&id=2", "https://Example.com"), "https://example.com/a?id=2")
        self.assertIsNone(normalize("mailto:someone@example.com"))

    def test_on_topic_page_wins(self):
        t = Topic("greenhouse heating")
        self.assertGreater(t.page("Greenhouse heating", "heat your greenhouse"), t.page("Contact", "email us"))

    def test_rare_words_count_for_more(self):
        t = Topic("studio roblox")
        t.set_rarity({"studio": 900_000, "roblox": 900})
        self.assertGreater(t.link("roblox", "/"), t.link("studio", "/"))


class Forecasting(unittest.TestCase):
    def test_answers_never_reach_the_model(self):
        rows = [{"id": y, "season": y, "home_score": 3, "away_score": 1} for y in (2019, 2020, 2021)]
        seen, key = seal(rows, 2020)
        self.assertEqual([r["season"] for r in seen], [2019, 2020])
        self.assertIsNone(seen[1]["home_score"])
        self.assertEqual(key, {2020: (3, 1)})
        self.assertEqual(rows[1]["home_score"], 3)

    def test_least_squares_finds_the_line(self):
        a, b = solve([[1, 0], [1, 1], [1, 2]], [1, 3, 5])
        self.assertAlmostEqual(a, 1, places=4)
        self.assertAlmostEqual(b, 2, places=4)

    def test_skill_scale(self):
        won = [True, False]
        self.assertAlmostEqual(skill([.8, .2], [.5, .5], [.8, .2], won), 100)
        self.assertAlmostEqual(skill([.5, .5], [.5, .5], [.8, .2], won), 0)


if __name__ == "__main__":
    unittest.main()
