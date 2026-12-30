# Copyright (c) 2026 James Stewart (LogicalCapybara). All rights reserved. See LICENSE.
"""Run every sample on made-up data: python demo.py"""
import banner
from crawler.relevance import Topic, normalize
from forecasting.blind_test import seal, skill, solve
from rentals.rank import Listing, rank
from transcripts.captions import fts_query, paragraphs, parse_vtt

CAPTIONS = """WEBVTT

00:00:01.000 --> 00:00:03.000
Welcome back to

00:00:03.000 --> 00:00:05.000
Welcome back to the workshop.

00:00:12.000 --> 00:00:15.000
Today we're fixing a gearbox."""


def main():
    banner.show("code-samples: four small pieces of bigger tools")

    print("1. Captions into clean text")
    timed, _ = paragraphs(parse_vtt(CAPTIONS))
    print(timed)
    print("   search for 'gear box' becomes:", fts_query("gear box"))

    print("\n2. Rentals, closest to work first")
    homes = [Listing("Farmhouse", "a", 1200, 3, 36.30, -86.90), Listing("Duplex", "b", 950, 2, 36.17, -86.80),
             Listing("Duplex", "b", 950, 2, 36.17, -86.80), Listing("Cottage, no map pin", "c", 1000, 2)]
    for h in rank(homes, work=(36.16, -86.78)):
        print(f"   {h.title}: {'distance unknown' if h.commute_miles is None else f'{h.commute_miles} miles'}")

    print("\n3. Which link should a crawler open first?")
    topic = Topic("greenhouse heating")
    links = [("Contact us", "/contact"), ("Heating a small greenhouse in winter", "/guides/greenhouse-heating?utm_source=x")]
    for text, url in sorted(links, key=lambda k: -topic.link(*k)):
        print(f"   {topic.link(text, url):.2f}  {normalize(url, 'https://example.com')}")

    print("\n4. Forecasting with the answers hidden")
    games = [{"id": i, "season": 2020 + i // 3, "home_score": 20 + i, "away_score": 17} for i in range(9)]
    seen, key = seal(games, 2021)
    print(f"   the model sees {len(seen)} games, and {len(key)} answers stay locked away")
    print("   fitted line:", [round(b, 2) for b in solve([[1, 0], [1, 1], [1, 2]], [1, 3, 5])])
    print(f"   skill score: {skill([.7, .3], [.5, .5], [.8, .2], [True, False]):.0f} out of 100")


if __name__ == "__main__":
    main()
