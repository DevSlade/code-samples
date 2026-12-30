# Copyright (c) 2026 James Stewart (LogicalCapybara). All rights reserved. See LICENSE.
"""Turn raw video captions into clean, timestamped text. A sample from my video transcript library."""
import re
from html import unescape


def timestamp(seconds):
    s = int(seconds)
    return f"[{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}]"


def clean(text):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", "", text or ""))).strip()


def paragraphs(cues, max_chars=520, max_gap=4.0):
    """(start_seconds, text) cues -> readable timed lines of a sentence or few, plus plain text. Lines end at a
    sentence once they're 200+ characters; captions without punctuation get cut at max_chars."""
    lines, cur, start, last = [], [], None, None
    for t, text in cues:
        if not text:
            continue
        n = sum(len(c) for c in cur)
        if cur and (n > max_chars or (last is not None and t - last > max_gap)
                    or (cur[-1][-1:] in ".?!" and n > 200)):
            lines.append((start, " ".join(cur)))
            cur, start = [], None
        if start is None:
            start = t
        cur.append(text)
        last = t
    if cur:
        lines.append((start, " ".join(cur)))
    timed = "\n".join(f"{timestamp(t)} {x}" for t, x in lines)
    plain = " ".join(x for _, x in lines)
    return timed, plain


def parse_vtt(raw):
    """VTT with YouTube's rolling-window duplicates removed."""
    entries = []
    for block in raw.strip().split("\n\n"):
        ts, parts = None, []
        for line in block.strip().split("\n"):
            line = line.strip()
            if "-->" in line:
                try:
                    hms = line.split("-->")[0].strip().split(".")[0].split(":")
                    hms = [int(x) for x in hms]
                    ts = hms[0] * 3600 + hms[1] * 60 + hms[2] if len(hms) == 3 else hms[0] * 60 + hms[1]
                except (ValueError, IndexError):
                    pass
            elif line and not line.startswith(("WEBVTT", "Kind:", "Language:")) and not line.isdigit():
                c = clean(line)
                if c:
                    parts.append(c)
        if parts and ts is not None:
            entries.append((ts, " ".join(parts)))
    kept = []
    for i, (ts, text) in enumerate(entries):
        nxt = entries[i + 1][1] if i + 1 < len(entries) else ""
        if nxt.startswith(text) or (len(text) < len(nxt) * 0.75 and text in nxt):
            continue
        kept.append((ts, text))
    return kept


def fts_query(text):
    """User words -> a safe FTS5 query: every word must appear; the last one can be a prefix."""
    words = re.findall(r"\w+", text or "", re.UNICODE)
    if not words:
        return None
    parts = [f'"{w}"' for w in words[:-1]] + [f'"{words[-1]}"*']
    return " ".join(parts)
