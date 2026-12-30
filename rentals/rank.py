# Copyright (c) 2026 James Stewart (LogicalCapybara). All rights reserved. See LICENSE.
"""Merge rental listings and rank them by distance to work. A sample from my rental finder."""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Listing:
    title: str
    url: str
    price: int | None = None
    bedrooms: float | None = None
    lat: float | None = None
    lon: float | None = None
    commute_miles: float | None = None


def haversine_miles(a: tuple[float, float], b: tuple[float, float]) -> float:
    r = 3958.8
    lat1, lon1, lat2, lon2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def rank(listings: list[Listing], work: tuple[float, float], max_miles: float | None = None) -> list[Listing]:
    """Drop repeats, measure each home's distance to work and put the closest first.

    A home with no coordinates is kept and goes last: missing data is not a reason to hide a home.
    """
    seen, unique = set(), []
    for home in listings:
        key = home.url or home.title
        if key not in seen:
            seen.add(key)
            unique.append(home)
    for home in unique:
        if home.lat is not None and home.lon is not None:
            home.commute_miles = round(haversine_miles((home.lat, home.lon), work), 1)
    if max_miles is not None:
        unique = [h for h in unique if h.commute_miles is None or h.commute_miles <= max_miles]
    return sorted(unique, key=lambda h: (h.commute_miles is None, h.commute_miles or 0.0))
