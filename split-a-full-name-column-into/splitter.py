"""Rule-based first/last name splitter for CRM exports."""
TITLES = {"mr", "mrs", "ms", "miss", "dr", "prof"}
SUFFIXES = {"jr", "sr", "ii", "iii", "iv"}
CREDS = {"phd", "md", "cpa", "esq", "mba"}
PARTICLES = {"van", "von", "de", "del", "da", "di", "der", "la", "le", "du"}


def key(token):
    return token.strip(".,").lower()


def fix_case(tokens, is_last):
    out = []
    for tok in tokens:
        t = tok.title()
        if is_last and key(tok) in PARTICLES:
            t = tok.lower()
        if t.startswith("Mc") and len(t) > 2:
            t = "Mc" + t[2:].capitalize()
        out.append(t)
    return out


def split_name(raw):
    text = " ".join(str(raw).split())
    shout = text.isupper() or text.islower()
    title = suffix = ""
    comma = False
    if "," in text:
        left, right = (p.strip() for p in text.split(",", 1))
        if key(right) in CREDS:
            text = left
        else:
            comma = True
    if comma:
        first, last = right.split(), left.split()
    else:
        toks = text.split()
        if toks and key(toks[0]) in TITLES:
            title = toks.pop(0)
        if len(toks) > 1 and key(toks[-1]) in SUFFIXES:
            suffix = toks.pop()
        cut = next((i for i, t in enumerate(toks)
                    if i and key(t) in PARTICLES), len(toks) - 1)
        first, last = toks[:cut], toks[cut:]
        if len(toks) == 1:
            first, last = toks, []
    if shout:
        first, last = fix_case(first, False), fix_case(last, True)
    return {"first": " ".join(first), "last": " ".join(last),
            "title": title, "suffix": suffix, "needs_review": not last}
