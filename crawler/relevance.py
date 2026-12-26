# Copyright (c) 2026 James Stewart (DevSlade). All rights reserved. See LICENSE.
"""Decide which pages and links are worth visiting first. A sample from my web research crawler."""
import collections
import math
import re
import urllib.parse

TRACKING = re.compile(r"^(utm_|fbclid|gclid|mc_|ref$|ref_src)")
STOP = set("the and for with that this are was but not you your have has had can how what why when "
           "who which from into about there their they them then than very just like get got too any "
           "all some more most other such only own same being does did doing its it's i'm don't "
           "can't want need make using use used way thing things really also one out our tool tools "
           "problem problems alternative alternatives expensive cheap best good new".split())


def terms(text):
    return {w for w in re.findall(r"[a-z0-9][a-z0-9+#-]{2,}", (text or "").lower()) if w not in STOP}


WORD = re.compile(r"[a-z0-9][a-z0-9+#-]{2,}")
SUFFIXES = ("ations", "ation", "ments", "ment", "ings", "ing", "ers", "er", "ies", "es", "s", "ed")


def stem(word):
    """Crude stemming so freelancers/freelancer, invoicing/invoice, payments/payment match."""
    for suf in SUFFIXES:
        if word.endswith(suf) and len(word) - len(suf) >= 4:
            return word[:-len(suf)]
    return word


# Fallback when word counts can't be fetched: topic words this broad match half the web.
GENERIC = {stem(w) for w in "app apps software game games business online free website web site service "
           "services platform small data system development developer developers help guide user users "
           "company product products account".split()}


class Topic:
    """How on-topic a page or a link is. Rare topic words count for much more than common ones
    (in "roblox studio plugins", a page about Roblox matters; a Visual Studio plugins page doesn't).
    AI keywords (related words) add a smaller bonus. A word mentioned only once (often in a menu)
    counts half."""

    def __init__(self, query):
        self.words = terms(query)
        self.main = {stem(w): (0.3 if stem(w) in GENERIC else 1.0) for w in self.words}
        self.total = sum(self.main.values())
        self.extra = set()

    def set_rarity(self, counts, corpus=14e6):
        """counts: word -> how many of ~14M Hacker News posts contain it. Weight = rarity cubed."""
        weights = {}
        for w in self.words:
            if counts.get(w) is not None:
                idf = math.log(corpus / (counts[w] + 1))
                weights[stem(w)] = max(weights.get(stem(w), 0), max(0.5, idf) ** 3)
        if len(weights) == len(self.main):
            self.main, self.total = weights, sum(weights.values())

    def add_keywords(self, keywords):
        self.extra |= {stem(w) for k in keywords for w in terms(k)} - set(self.main)

    def page(self, title, text):
        if not self.main:
            return 0.5
        counts = collections.Counter(stem(w) for w in WORD.findall(text[:20_000].lower()))
        in_title = {stem(w) for w in WORD.findall(title.lower())}
        got = sum(wt * (1.0 if t in in_title or counts[t] >= 2 else 0.5 if counts[t] else 0)
                  for t, wt in self.main.items())
        bonus = 0.06 * sum(1 for t in self.extra if counts[t] >= 2 or t in in_title)
        return min(1.0, got / self.total + min(0.3, bonus))

    def link(self, anchor, url):
        if not self.main:
            return 0.0
        words = {stem(w) for w in WORD.findall((anchor + " " + urllib.parse.unquote(url)).lower())}
        return sum(wt for t, wt in self.main.items() if t in words) / self.total + \
            (0.15 if self.extra & words else 0)


def normalize(url, base=None):
    try:
        url = urllib.parse.urljoin(base, url) if base else url
        p = urllib.parse.urlsplit(url)
    except ValueError:
        return None
    if p.scheme not in ("http", "https") or not p.netloc:
        return None
    query = urllib.parse.urlencode([(k, v) for k, v in urllib.parse.parse_qsl(p.query) if not TRACKING.match(k)])
    return urllib.parse.urlunsplit((p.scheme, p.netloc.lower(), p.path or "/", query, ""))
