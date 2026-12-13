"""Build the HSK 2 study app.

Reads the word list (data/sets.py), the base parts (data/parts-base.json) and the
content files (data/content-*.txt), checks the rules, and writes app.html.

Rules checked:
  - every word has content, every new character has pieces and a story
  - every piece is defined before it is used
  - example sentences only use words from this set or earlier ones;
    anything later is marked as new automatically
  - no em or en dashes anywhere
Run:  python3 build.py            (writes app.html next to this file)
      python3 build.py --check    (checks only)
"""
import json, re, sys, unicodedata, glob, os, urllib.parse
from pypinyin import pinyin, Style

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "data"))
from sets import H1, H2  # noqa: E402

PUNCT = set("，。！？、：；")
CJK = re.compile(r"[⺀-⿿㐀-鿿\U00020000-\U0002ffff]")
errors, warnings = [], []


def err(msg):
    errors.append(msg)


# ---------- word list ----------
SETS = []
for i, (title, gram, ws) in enumerate(H1 + H2, 1):
    SETS.append(dict(n=i, title=title, gram=gram, words=[dict(w=w, py=p, m=m) for w, p, m in ws]))
WORD_SET = {}
for s in SETS:
    for w in s["words"]:
        WORD_SET.setdefault(w["w"], s["n"])
CHAR_SET = {}
for s in SETS:
    for w in s["words"]:
        for c in w["w"]:
            CHAR_SET.setdefault(c, s["n"])

# ---------- pinyin helpers ----------
MARK = {"̄": 1, "́": 2, "̌": 3, "̀": 4}


def tone_of(syl):
    for ch in unicodedata.normalize("NFD", syl):
        if ch in MARK:
            return MARK[ch]
    return 0


def toneless(s):
    return "".join(ch for ch in unicodedata.normalize("NFD", s) if ch not in MARK).lower()


def split_word_pinyin(word, py):
    """Cut the list's pinyin (with light tones and tone changes) into one syllable per character."""
    src = re.sub(r"[\s']", "", py)
    plain = toneless(src)
    plain_nfc = unicodedata.normalize("NFC", plain)
    src_nfc = unicodedata.normalize("NFC", src)
    sylls, pos = [], 0
    for i, c in enumerate(word):
        guess = pinyin(c, style=Style.NORMAL, v_to_u=True)[0][0]
        if c == "儿" and i > 0 and plain_nfc[pos:].startswith("r") and not plain_nfc[pos:].startswith("er"):
            guess = "r"
        n = len(unicodedata.normalize("NFC", guess))
        # the list may use another reading: fall back to the remaining letters for the last char
        if i == len(word) - 1:
            n = len(plain_nfc) - pos
        if plain_nfc[pos:pos + n] != unicodedata.normalize("NFC", guess) and i < len(word) - 1:
            # find a reading of this char that matches
            alts = pinyin(c, style=Style.NORMAL, v_to_u=True, heteronym=True)[0]
            for a in alts:
                if plain_nfc[pos:].startswith(unicodedata.normalize("NFC", a)):
                    n = len(unicodedata.normalize("NFC", a))
                    break
            else:
                err(f"pinyin split failed for {word} {py} at {c}")
                return [[py, 0]]
        sylls.append(src_nfc[pos:pos + n])
        pos += n
    return [[s, tone_of(s)] for s in sylls]


def char_pinyin(token):
    out = []
    for c, p in zip(token, pinyin(token, style=Style.TONE, v_to_u=True)):
        out.append([p[0], tone_of(p[0])])
    return out


NUM = set("零一二三四五六七八九十百千万两")


def sentence_pinyin(tokens):
    """Pinyin for a sentence: list words use the list's pinyin, the rest come from pypinyin.
    Then 不 and 一 get their tone changes."""
    sylls = []  # [text, tone, char]
    for t in tokens:
        if t in PUNCT:
            if sylls:
                sylls[-1][0] += t.replace("，", ",").replace("。", ".").replace("！", "!").replace("？", "?").replace("、", ",").replace("：", ":")
            continue
        if t in WORD_SET:
            w = next(w for s in SETS for w in s["words"] if w["w"] == t)
            ps = split_word_pinyin(t, w["py"])
        else:
            ps = char_pinyin(t)
        numeric = len(t) > 1 and all(c in NUM for c in t)
        for i, (p, tn) in enumerate(ps):
            sylls.append([p, tn, t[i] if i < len(t) else "", numeric, t in WORD_SET and len(t) > 1, i == 0])
    for i, s in enumerate(sylls):
        nxt = sylls[i + 1][1] if i + 1 < len(sylls) else None
        if s[2] == "不" and not s[4] and nxt == 4:
            s[0] = s[0].replace("bù", "bú").replace("Bù", "Bú"); s[1] = 2
        if s[2] == "一" and not s[4] and not s[3] and nxt is not None:
            if nxt == 4:
                s[0] = s[0].replace("yī", "yí").replace("Yī", "Yí"); s[1] = 2
            elif nxt in (1, 2, 3):
                s[0] = s[0].replace("yī", "yì").replace("Yī", "Yì"); s[1] = 4
    # syllables inside one word are joined with no space: mark with ~
    out = []
    for s in sylls:
        txt = s[0]
        if not s[5]:
            txt = "~" + txt
        out.append([txt, s[1]])
    cap = True
    for o in out:
        if cap:
            o[0] = o[0][:1].upper() + o[0][1:] if not o[0].startswith("~") else o[0]
        cap = o[0][-1:] in ".!?"
    if out:
        out[0][0] = out[0][0].lstrip("~")
        out[0][0] = out[0][0][:1].upper() + out[0][0][1:]
    return out


# ---------- base pieces ----------
PIECES = {}
ALT = {}
for x in json.load(open(os.path.join(HERE, "data", "parts-base.json"), encoding="utf-8")):
    PIECES[x["p"]] = dict(p=x["p"], n=x["n"], acc=x["acc"], story=x["story"], base=True)
    for a in x["alts"]:
        ALT[a] = x["p"]


def piece_key(g):
    return ALT.get(g, g)


# ---------- content ----------
CONTENT = {}  # set n -> dict(rules, words, chars, pieces)
for f in sorted(glob.glob(os.path.join(HERE, "data", "content-*.txt"))):
    cur = None
    for ln, raw in enumerate(open(f, encoding="utf-8"), 1):
        line = raw.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        where = f"{os.path.basename(f)}:{ln}"
        if line.startswith("SET "):
            cur = CONTENT.setdefault(int(line[4:]), dict(rules=[], words={}, chars={}, pieces=[]))
            continue
        kind, rest = line[:2], line[2:]
        parts = [x.strip() for x in rest.split("|")]
        if kind == "r ":
            cur["rules"].append(rest.strip())
        elif kind == "w ":
            if len(parts) != 4:
                err(f"{where}: word line needs 4 fields"); continue
            w, acc, sent, en = parts
            cur["words"][w] = dict(acc=[a.strip() for a in acc.split(",") if a.strip()], toks=sent.split(), en=en, where=where)
        elif kind == "c ":
            if len(parts) != 3:
                err(f"{where}: char line needs 3 fields"); continue
            c, ps, story = parts
            cur["chars"][c] = dict(ps=[] if ps == "-" else ps.split(), story=story, where=where)
        elif kind == "p ":
            if len(parts) != 4:
                err(f"{where}: piece line needs 4 fields"); continue
            g, n, acc, story = parts
            cur["pieces"].append(dict(p=g, n=n, acc=[a.strip() for a in acc.split(",") if a.strip()], story=story))
        else:
            err(f"{where}: unknown line")

# ---------- assemble and check ----------
CHAR_INFO = {}       # char -> dict(ps, story, set)
PIECE_FIRST = {}     # piece -> set where it first shows up in a character
known_pieces = set(PIECES)
out_sets = []
for s in SETS:
    n = s["n"]
    con = CONTENT.get(n)
    if not con:
        continue
    for pc in con["pieces"]:
        if pc["p"] in PIECES and not PIECES[pc["p"]].get("base"):
            err(f"set {n}: piece {pc['p']} defined twice")
        PIECES[pc["p"]] = dict(p=pc["p"], n=pc["n"], acc=pc["acc"], story=pc["story"], base=False)
        known_pieces.add(pc["p"])
    # characters
    for c, ci in con["chars"].items():
        if c in CHAR_INFO:
            err(f"{ci['where']}: char {c} already has content in set {CHAR_INFO[c]['set']}")
        for g in ci["ps"]:
            if piece_key(g) not in known_pieces:
                err(f"{ci['where']}: piece {g} in {c} is not defined")
        CHAR_INFO[c] = dict(ps=ci["ps"], story=ci["story"], set=n)
    words = []
    new_pieces = []
    for w in s["words"]:
        wc = con["words"].get(w["w"])
        if not wc:
            err(f"set {n}: no content for word {w['w']}"); continue
        for c in w["w"]:
            if c not in CHAR_INFO:
                err(f"set {n}: char {c} (in {w['w']}) has no c line yet")
            else:
                for g in CHAR_INFO[c]["ps"]:
                    k = piece_key(g)
                    if k not in PIECE_FIRST:
                        PIECE_FIRST[k] = n
                        new_pieces.append(k)
        # sentence check
        notes = []
        for t in wc["toks"]:
            if t in PUNCT:
                continue
            ws = WORD_SET.get(t)
            if ws is not None:
                if ws > n:
                    notes.append((t, ws))
            else:
                bad = [c for c in t if CHAR_SET.get(c, 99) > n]
                if bad:
                    later = [CHAR_SET.get(c) for c in bad]
                    if None in later:
                        err(f"{wc['where']}: {t} in the sentence is not in the HSK list at all")
                    else:
                        notes.append((t, max(later)))
        if len(notes) > 1:
            warnings.append(f"set {n} {w['w']}: {len(notes)} new words in the sentence")
        nw = []
        for t, ws in notes:
            if t in WORD_SET:
                wd = next(x for x in SETS[ws - 1]["words"] if x["w"] == t)
                if all(CHAR_SET.get(c, 99) <= n for c in t):
                    # the characters are known from an earlier word: say where from
                    src = next((x["w"] for st in SETS[:n] for x in st["words"] if t in x["w"] and x["w"] != t), None)
                    if src:
                        nw.append(f"{t} {wd['py']} ({wd['m']}): you know it from {src}. It's a word on its own in set {ws}.")
                        continue
                nw.append(f"{t} {wd['py']} ({wd['m']}) is new. You learn it in set {ws}.")
            else:
                nw.append(f"{t} is new. You learn it in set {ws}.")
        words.append(dict(c=w["w"], s=split_word_pinyin(w["w"], w["py"]), m=w["m"], a=wc["acc"],
                          ex="".join(wc["toks"]), toks=[t for t in wc["toks"]], exp=sentence_pinyin(wc["toks"]),
                          exen=wc["en"], nw=nw))
    out_sets.append(dict(n=n, title=s["title"], gram=s["gram"], rules=con["rules"], words=words, newp=new_pieces))

# pieces used but defined nowhere in a set's new list still need data
used = {k for k in PIECE_FIRST}
for k in used:
    if k not in PIECES:
        err(f"piece {k} has no data")

# dashes
for blob in (json.dumps(out_sets, ensure_ascii=False), json.dumps(CHAR_INFO, ensure_ascii=False), json.dumps(PIECES, ensure_ascii=False)):
    if "—" in blob or "–" in blob:
        err("an em or en dash slipped in")

print(f"sets with content: {len(out_sets)}/52, chars: {len(CHAR_INFO)}, pieces used: {len(used)}")
for w in warnings:
    print("warning:", w)
for e in errors:
    print("ERROR:", e)
if errors:
    sys.exit(1)
if "--check" in sys.argv:
    sys.exit(0)

data = dict(sets=out_sets,
            chars={c: dict(ps=[piece_key(g) for g in v["ps"]], g=v["ps"], story=v["story"], set=v["set"]) for c, v in CHAR_INFO.items()},
            pieces={k: dict(n=PIECES[k]["n"], acc=PIECES[k]["acc"], story=PIECES[k]["story"], set=PIECE_FIRST.get(k)) for k in used})
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
html = tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
chars = "".join(sorted(set(CJK.findall(html)) | set("，。！？、：；…")))
half = len(chars) // 2
html = html.replace("__CJK1__", urllib.parse.quote(chars[:half])).replace("__CJK2__", urllib.parse.quote(chars[half:]))
assert "—" not in html and "–" not in html
open(os.path.join(HERE, "app.html"), "w", encoding="utf-8").write(html)
print("wrote app.html", len(html), "bytes,", len(chars), "characters in the font")
