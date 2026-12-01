#!/usr/bin/env python3
"""Grobe Lesbarkeitsprüfung für deutsche Markdown-Texte.

Aufruf: python3 lesbarkeit.py artikel.md
Gibt Wörter, Sätze, Ø Satzlänge, Flesch-DE (Amstad, Näherung über Vokalgruppen),
Anzahl externer/interner Links und die längsten Sätze aus.
"""
import re
import sys

if len(sys.argv) < 2:
    sys.exit("Aufruf: python3 lesbarkeit.py <datei.md> [eigene-domain]")
text = open(sys.argv[1], encoding="utf-8").read()
domain = sys.argv[2] if len(sys.argv) > 2 else None

links = re.findall(r"\]\((https?://[^)]+)\)", text)
plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
plain = re.sub(r"\[[A-ZÄÖÜ ]{6,}[^\]]*\]", "", plain)  # Platzhalter
plain = re.sub(r"[#*>`|]", " ", plain)

words = re.findall(r"[A-Za-zÄÖÜäöüß]+", plain)
sentences = [s.strip() for s in re.split(r"(?<=[.!?:])\s+", plain) if len(re.findall(r"\w+", s)) > 2]


def syllables(w):
    return max(1, len(re.findall(r"[aeiouäöüy]+", w.lower())))


asl = len(words) / max(1, len(sentences))
asw = sum(map(syllables, words)) / max(1, len(words))
flesch = 180 - asl - 58.5 * asw

print(f"Wörter: {len(words)}  Sätze: {len(sentences)}  Ø Satzlänge: {asl:.1f}")
print(f"Flesch-DE (Näherung): {flesch:.0f}  (Ziel ≥ 60)")
if domain:
    internal = [l for l in links if domain in l]
    print(f"Externe Links: {len(set(links) - set(internal))}  Interne Links: {len(internal)}")
else:
    print(f"Links gesamt: {len(links)} (Domain angeben, um intern/extern zu trennen)")
longest = sorted(sentences, key=lambda s: len(s.split()), reverse=True)[:3]
print("Längste Sätze:")
for s in longest:
    print(f"  ({len(s.split())} Wörter) {s[:140]}")
long_words = sorted({w for w in words if len(w) >= 20}, key=len, reverse=True)[:8]
if long_words:
    print("Sehr lange Wörter:", ", ".join(long_words))
