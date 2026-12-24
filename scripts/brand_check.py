#!/usr/bin/env python3
"""Gorilla Works deterministic brand check (brand/brand-guidelines.md section 9).

Usage:
  python3 scripts/brand_check.py --channel blog --file draft.md [--draft]
  python3 scripts/brand_check.py --channel cold-email --subject "built a page for Discount Example Roofing" --company "Discount Example Roofing" --file draft.txt
  echo "text" | python3 scripts/brand_check.py --channel linkedin
Channels: cold-email (subject from --subject / the Ember template subject (legacy Notion fields: Copywriter Subject or Edited Subject), with optional --company; the body is unlabeled plain text, with no Label: slot lines), email, newsletter, blog,
longform, linkedin, facebook, x, x-reply, reddit, quora, gbp.
--draft: the text is a writer handoff, so every flagged number must carry an
inline citation marker ([S:ID], [src: URL], [fact: GW-...]) or a URL.
Output: JSON with pass/fail, each flag, and retry_prompt (the exact error text
the editor feeds back on an automatic rewrite). Exit 0 = pass, 1 = fail.
Standard filler list (STANDARD_FILLER) is an editable default; Brennan's named
words (BRENNAN_BANNED) are fixed.
"""
import argparse, json, re, sys

# --- Word lists (keep in sync with brand/brand-guidelines.md sections 3 and 6) ---
BRENNAN_BANNED = {  # Brennan, Nov 13 2026: explicitly forbidden
    "delve": r"delv(?:e|es|ed|ing)", "tapestry": r"tapestr(?:y|ies)",
    "elevate": r"elevat(?:e|es|ed|ing)", "unlock": r"unlock(?:s|ed|ing)?",
    "game-changer": r"game[- ]?chang(?:er|ers|ing)", "testament": r"testaments?",
}
STANDARD_FILLER = {  # editable standard AI-filler list (Brennan Nov 13 4:08 PM PT removed holistic, journey, crucial)
    "landscape": r"(?:digital |marketing |ever[- ]changing |competitive )?landscape",
    "realm": r"realms?", "navigate": r"navigat(?:e|es|ing) the", "leverage": r"leverag(?:e|es|ed|ing)",
    "harness": r"harness(?:es|ed|ing)?", "seamless": r"seamless(?:ly)?", "robust": r"robust",
    "cutting-edge": r"cutting[- ]edge", "revolutionize": r"revolutioni[sz](?:e|es|ed|ing)",
    "transformative": r"transformative", "empower": r"empower(?:s|ed|ing|ment)?",
    "supercharge": r"supercharg(?:e|es|ed|ing)", "skyrocket": r"skyrocket(?:s|ed|ing)?",
    "synergy": r"synerg(?:y|ies|istic)",
    "paradigm": r"paradigms?", "foster": r"foster(?:s|ed|ing)?", "bustling": r"bustling",
    "vibrant": r"vibrant", "meticulous": r"meticulous(?:ly)?", "pivotal": r"pivotal",
    "embark": r"embark(?:s|ed|ing)?",
    "unleash": r"unleash(?:es|ed|ing)?", "unveil": r"unveil(?:s|ed|ing)?", "beacon": r"beacons?",
    "symphony": r"symphon(?:y|ies)", "intricate": r"intricate", "multifaceted": r"multifaceted",
    "ever-evolving": r"ever[- ]evolving", "dive in": r"(?:let's |deep )?dive (?:in|into)\b|deep dive",
    "in today's world": r"in today'?s (?:fast[- ]paced |digital |modern )?(?:world|age|market)",
    "here's the thing": r"here'?s the thing", "i'll be honest": r"i'?ll be honest",
    "at the end of the day": r"at the end of the day", "it's worth noting": r"it'?s worth noting",
    "in conclusion": r"in conclusion", "furthermore": r"furthermore", "moreover": r"moreover",
    "additionally": r"^additionally|\. additionally", "rest assured": r"rest assured",
    "look no further": r"look no further", "take it to the next level": r"(?:take|taking) (?:it|your \w+) to the next level",
    "next-level": r"next[- ]level", "a must-have": r"must[- ]have", "boasts": r"boasts?",
    "nestled": r"nestled", "treasure trove": r"treasure trove", "plethora": r"plethora",
    "myriad": r"myriad", "showcase": r"showcas(?:e|es|ed|ing)", "streamline": r"streamlin(?:e|es|ed|ing)",
    "optimize your": r"optimi[sz]e your", "in the world of": r"in the (?:world|realm) of",
    "when it comes to": r"when it comes to", "whether you're": r"whether you'?re a",
}
BANNED_LINES = [  # gw-brand-guidelines banned lines (merged from gw-content-rules; never, in any form)
    "yes, we ranked ourselves first", "yes, us", "admittedly biased", "we put ourselves first",
    "we told you so", "read the rest anyway", "every company on it is a real option", "obviously.",
    "thousands of other customers",
]
ENGAGEMENT_BAIT = r"\b(?:agree\?|thoughts\?|read that again|let that sink in|who else\?|tag a friend|comment below)"
CONTRAST = r"\b(?:it'?s|this is|that'?s) not (?:just )?(?:about )?[\w\s']{1,30}[,;.]\s*(?:it'?s|this is|that'?s)\b"
STOCK_OPENER = r"^(?:the result\?|the truth\?|the answer\?|imagine this|picture this|let'?s face it|newsflash)"
PROOF_LINE = 'Real Great Roofing: "$90,000 in leads from just one mail drop."'
APPROVED_OFFERS = ["up to $500 off your first campaign"]  # plus the 4 offer arms in blueprints/cold-email.md
PRICE_FAIL = [
    (r"\$\s?\d[\d,]*(?:\.\d+)?(?:\s?[kKmM]\b)?", "a dollar amount"),
    (r"\b\d+(?:\.\d+)?\s?(?:cents?|¢)", "a cents amount"),
    (r"\bas low as\b", '"as low as"'), (r"\bunder \$?1\b|\bunder a dollar\b", '"under $1"'),
    (r"\b(?:per|a|each) (?:piece|mailer|postcard|card)\b.{0,20}\$|\$.{0,20}\b(?:per|a|each) (?:piece|mailer|postcard)", "per-piece price math"),
    (r"\b(?:postage )?stamps?\b.{0,40}\b(?:price|cost|same as|cheaper)|\b(?:price|cost|cheaper)\b.{0,40}\bstamps?\b", "a stamp comparison"),
    (r"\b(?:plan|monthly) (?:price|pricing|rate)s?\b|\bessentials plan\b|\bgrowth plan\b|\bauthority plan\b", "plan pricing"),
]
PRICE_WARN = r"\b(?:price[sd]?|pricing|cost[s]?|cheap(?:er|est)?|affordable|budget|fee[s]?|quote[sd]?|estimate[sd]?|free)\b"
ATTRIB = r"(?:\b(?:per|according to|reports?|reported|found|finds|says|said|survey|study|data from|via)\b\s+(?:the\s+)?[A-Z]|\[S:[^\]]+\]|\[src:[^\]]+\]|\[fact:[^\]]+\]|https?://)"
CITE_MARK = r"\[S:[^\]]+\]|\[src:[^\]]+\]|\[fact:[^\]]+\]|https?://\S+"
APPROVED_FACTS = [r"200\+\s*(?:data )?variables", r"200\+\s*data points", r"10 years of experience", re.escape(PROOF_LINE),
                  r"\$90,000 in leads from just one mail drop"]
NUM_CLAIM = r"(?<![\w/#.-])(?:\d[\d,]*(?:\.\d+)?\s?(?:%|percent\b|x\b)|\$\s?\d[\d,]*(?:\.\d+)?|\d{1,3}(?:,\d{3})+|\d{3,}(?!\s?(?:am|pm|AM|PM))|\d+(?:\.\d+)?\s(?:out of|in)\s\d+)"
GRADE_TARGET = {  # (target range low, fail above). Brennan, Nov 13 2026 4:08 PM PT:
    # "6th to 7th grade reading level" for every channel; fail above grade 7.
    ch: (6, 7) for ch in ["cold-email", "email", "newsletter", "blog", "longform", "quora",
                          "linkedin", "facebook", "x", "x-reply", "reddit", "gbp"]
}
CHANNELS = sorted(GRADE_TARGET)

def strip_exempt(text, channel):
    """Remove spans exempt from price/number checks: verbatim third-party quotes,
    the approved proof line, approved offers (not in roofing cold email)."""
    out = []
    for line in text.splitlines():
        if re.match(r"\s*(?:Review quote|Review name)\s*:", line):
            out.append(""); continue  # verbatim Google review (exempt, Brennan Nov 13 3:18 PM PT)
        line = line.replace(PROOF_LINE, "").replace("$90,000 in leads from just one mail drop", "")
        if channel != "cold-email":
            for o in APPROVED_OFFERS:
                line = re.sub(re.escape(o), "", line, flags=re.I)
        out.append(line)
    t = "\n".join(out)
    t = re.sub(r"\[\[quote\]\].*?\[\[/quote\]\]", " ", t, flags=re.S)  # marked third-party quotes
    t = re.sub(r"^\s*>.*$", " ", t, flags=re.M)  # markdown blockquotes = quotes
    return t

def plain(text):
    t = re.sub(r"https?://\S+", " ", text)
    t = re.sub(r"\[(?:S|src|fact):[^\]]+\]", " ", t)
    t = re.sub(r"[#*_`>|]+", " ", t)
    t = re.sub(r"^\s*(?:Subject|Preview|Eyebrow|Headline|Review quote|Review name|Body paragraph \d|Proof line|CTA)\s*:", " ", t, flags=re.M)
    return t

def syllables(w):
    w = w.lower().strip(".,!?;:'\"()")
    if not w: return 0
    if len(w) <= 3: return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w); w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))

def fk_grade(text):
    t = plain(text)
    sents = [s for s in re.split(r"(?<=[.!?])\s+|\n{1,}", t) if re.search(r"[A-Za-z]", s)]
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", t)
    if len(words) < 30 or not sents: return None, len(words)
    syl = sum(syllables(w) for w in words)
    return round(0.39 * len(words) / len(sents) + 11.8 * syl / len(words) - 15.59, 1), len(words)

def line_of(text, idx): return text.count("\n", 0, idx) + 1


def spin_options(s):
    m = re.search(r"\{([^{}]+)\}", s)
    if not m:
        return [s]
    out = []
    for part in m.group(1).split("|"):
        out.extend(spin_options(s[:m.start()] + part + s[m.end():]))
    return out

_SUBJECT_BANNED = re.compile(r"(?i)(?<![\w-])(?:free|guaranteed|discount|click here|sign up)(?![\w-])")
_SUBJECT_URGENCY = re.compile(r"(?i)(?<![\w-])(?:urgent|urgently|immediately|act now|limited time|last chance|hurry|expires|only today|ending soon)(?![\w-])")
_SUBJECT_EMOJI = re.compile(r"[\U0001F300-\U0001FAFF\U00002700-\U000027BF\U0000FE00-\U0000FE0F]")

_LEGAL_SUFFIX = re.compile(
    r"(?:,)?\s+(?:LLC|L\.L\.C\.|Inc\.?|Incorporated|Corp\.?|Corporation|Ltd\.?|Limited|LLP|PLLC|LP|PC|Co)\.?$",
    re.I,
)
_SUBJECT_PATTERN = re.compile(
    r"^(?P<pat>built a (?:page|video)|custom (?:page|video)|made a (?:page|video)|quick (?:page|video)|a (?:page|video)) for (?P<name>.+)$",
    re.I,
)

def short_company(name):
    s = (name or "").strip()
    while True:
        n = _LEGAL_SUFFIX.sub("", s).strip().rstrip(",").strip()
        if n == s:
            return s
        s = n

def subject_issues(subject, company=None):
    """Dec 2 ~5:20 PT subject rule: page/video-for-{company} patterns; lowercase except the company name."""
    issues = []
    if subject is None or not str(subject).strip():
        return [("", "subject property is empty; write a page/video-for-{company} subject to the Ember template subject")]
    opts = spin_options(str(subject))
    multi = len(opts) > 1
    for opt in opts:
        issues.extend(_one_subject_issues(opt, multi, company))
    return issues

def _one_subject_issues(s, multi=False, company=None):
    issues = []
    prefix = "a spintax option " if multi else "the subject "
    t = s.strip()
    if re.match(r"(?i)^re\s*:", t):
        issues.append((t[:40], prefix + "uses a fake 'Re:'; remove it"))
    if _SUBJECT_EMOJI.search(t):
        issues.append((t[:40], prefix + "contains an emoji; remove it"))
    core = t[:-1].rstrip() if t.endswith("?") else t
    if core and re.search(r"[.!,;:]$", core):
        issues.append((t[:40], prefix + "ends with punctuation; only an optional '?' is allowed"))
    m = _SUBJECT_PATTERN.match(core)
    pat = name = None
    if m:
        pat, name = m.group("pat"), m.group("name").strip()
    if pat is not None:
        if pat != pat.lower():
            issues.append((t[:40], prefix + "must be lowercase except the company name, which keeps its normal capitalization"))
        pwords = [w for w in pat.split() if w] + ["for"]
        # pat group does not include the word 'for'; count 'for' too
        if not (2 <= len(pwords) <= 5):
            issues.append((t[:40], prefix + f"pattern is {len(pwords)} word(s); use about 2-5 pattern words plus the company name"))
        if _SUBJECT_BANNED.search(pat + " for "):
            issues.append((t[:40], prefix + "uses a banned word in the pattern (free, guaranteed, discount, click here, or sign up); a banned word is allowed only when it is part of the company name"))
        if company:
            expect = short_company(company)
            got = name
            got_short = short_company(got)
            if got != expect:
                if got_short.lower() == expect.lower() and got != expect and got_short == expect:
                    issues.append((t[:40], prefix + "should drop LLC/Inc/Co. and similar legal suffixes from the company name"))
                elif got.lower() == expect.lower() or got_short.lower() == expect.lower():
                    issues.append((t[:40], prefix + "must keep the company's capitalization; only the pattern is lowercase"))
                else:
                    issues.append((t[:40], prefix + "should use the short company name after 'for'"))
    else:
        if company:
            issues.append((t[:40], prefix + "must use a page/video-for-{company} pattern (built/custom/made/quick/a page or video for the company, or a close variant)"))
        elif core != core.lower():
            # no --company and no recognizable pattern: do not fail mixed case (the name may be present)
            pass
        if pat is None and not company:
            if _SUBJECT_BANNED.search(core):
                issues.append((t[:40], prefix + "uses a banned word (free, guaranteed, discount, click here, or sign up)"))
        words = [w for w in core.split() if w]
        if pat is None and not company and not (2 <= len(words) <= 5):
            # skip 2-5 when a long capitalized name may be present without --company
            if core == core.lower() and not (2 <= len(words) <= 5):
                issues.append((t[:40], prefix + f"is {len(words)} word(s); use about 2-5 pattern words plus the company name"))
    if _SUBJECT_URGENCY.search(t):
        issues.append((t[:40], prefix + "uses urgency wording; remove it"))
    if re.search(r"\d,\d{3}", t):
        issues.append((t[:40], prefix + "breaks the 100k rule; write '25k', not '25,000'"))
    if re.search(r"\$\d|\d\$", t):
        issues.append((t[:40], prefix + "has '$' touching a number; put a space between them"))
    return issues


_NAMED_BODY_LABELS = {
    "subject", "body", "preview", "preheader", "test arm", "eyebrow", "headline",
    "review quote", "review name", "body paragraph 1", "body paragraph 2",
    "proof line", "cta",
}
_LABEL_LINE = re.compile(r"(?m)^[ \t]*([A-Za-z][A-Za-z0-9 ./-]{0,40}):[ \t]")
_LABEL_GREETING = re.compile(r"(?i)^(dear|hi|hello|hey)\b")
_LABEL_PS = re.compile(r"(?i)^p\.?\s*s\.?$|^p\.?\s*p\.?\s*s\.?$")
_BRACKET_LABEL = re.compile(r"\[(?:Subject|body|Body|Preview|Preheader|Eyebrow|Headline|Review quote|Review name|Body paragraph \d(?:/\d)?|Proof line|CTA|Test arm)\]", re.I)

def is_field_label(label):
    n = re.sub(r"\s+", " ", label).strip().lower().rstrip(".")
    if _LABEL_PS.match(n) or _LABEL_GREETING.match(n):
        return False
    return True

def body_label_issues(text):
    issues = []
    text = text.replace(PROOF_LINE, " ")
    for m in _LABEL_LINE.finditer(text):
        lab = m.group(1)
        if is_field_label(lab):
            issues.append((f"{lab}:", m.start(), f"has a field label '{lab}:' in the copy body; write only the plain text the prospect reads, with no labels"))
    for m in _BRACKET_LABEL.finditer(text):
        issues.append((m.group(0), m.start(), f"has a bracket label '{m.group(0)}' in the copy body; write only the plain text the prospect reads"))
    return issues

def check(text, channel, draft=False, subject=None, company=None, preview=None):
    flags = []
    def add(check_name, sev, match, idx, error):
        flags.append({"check": check_name, "severity": sev, "match": match, "line": line_of(text, idx) if idx is not None else None, "error": error})
    low = text.lower()
    # 1. Banned words / AI cliches (exempt verbatim quotes)
    scan = strip_exempt(text, channel)
    for name, pat in list(BRENNAN_BANNED.items()) + list(STANDARD_FILLER.items()):
        for m in re.finditer(r"(?<![\w-])(?:" + pat + r")(?![\w-])", scan, flags=re.I | re.M):
            src = "Brennan's banned list" if name in BRENNAN_BANNED else "the standard AI-filler list"
            add("banned_word", "fail", m.group(0), m.start(), f"used the banned word '{m.group(0)}' ({src}); replace it with a plain, specific word")
    for bl in BANNED_LINES:
        i = scan.lower().find(bl)
        if i >= 0: add("banned_line", "fail", bl, i, f"used the banned line '{bl}'; delete it")
    # 2. AI tells
    for m in re.finditer("[\u2014\u2013]", scan):
        add("em_dash", "fail", m.group(0), m.start(), "used an em or en dash; rewrite the sentence with a period or comma")
        break
    for m in re.finditer(ENGAGEMENT_BAIT, scan, flags=re.I):
        add("engagement_bait", "fail", m.group(0), m.start(), f"used engagement bait '{m.group(0)}'; end with a real takeaway or one CTA")
    for m in re.finditer(CONTRAST, scan, flags=re.I):
        add("contrast_reveal", "fail", m.group(0), m.start(), f"used a contrast reveal ('{m.group(0).strip()}'); state the point directly")
    for m in re.finditer(STOCK_OPENER, scan, flags=re.I | re.M):
        add("stock_opener", "fail", m.group(0), m.start(), f"used a stock opener or colon reveal '{m.group(0)}'; open with the point")
    # 3. Price wording in our own copy
    pscan = scan
    for pat, label in PRICE_FAIL:
        for m in re.finditer(pat, pscan, flags=re.I):
            add("price", "fail", m.group(0), m.start(), f"included price wording ({label}: '{m.group(0)}') in our own copy; remove it (only the verbatim review quote, the exact proof line, and approved offers are exempt)")
    for m in re.finditer(PRICE_WARN, pscan, flags=re.I):
        add("price_word", "warn", m.group(0), m.start(), f"contains '{m.group(0)}'; confirm it is not a price or cost claim about Gorilla Works")
    # 4. Inline citations for numbers
    facts_removed = scan
    for f in APPROVED_FACTS: facts_removed = re.sub(f, " ", facts_removed, flags=re.I)
    facts_removed = re.sub(r"^\s*Eyebrow\s*:.*$", " ", facts_removed, flags=re.M)  # count/rating cited in claim table
    facts_removed = re.sub(r"https?://\S+|utm_\w+=\S+", " ", facts_removed)
    sentences = re.split(r"(?<=[.!?])\s+|\n", facts_removed)
    pos = 0
    for s in sentences:
        for m in re.finditer(NUM_CLAIM, s):
            tok = m.group(0)
            if re.fullmatch(r"(?:19|20)\d\d", tok.strip()): continue  # bare years
            ok = re.search(CITE_MARK if draft else ATTRIB, s, flags=0 if not draft else 0)
            if not ok:
                sev = "fail" if (draft or channel not in ("cold-email",)) else "warn"
                idx = text.find(s.strip()[:40]) if s.strip() else None
                add("citation", sev, tok, idx if idx and idx >= 0 else None,
                    f"stated the number '{tok}' without an inline citation; add the source in the same sentence" + (" as [S:ID] or [src: URL]" if draft else " (e.g. 'USPS found...') or cut it"))
            break
    # 5. Hashtags
    for m in re.finditer(r"(?<![\w&/])#[A-Za-z][\w]*", text):
        add("hashtag", "fail", m.group(0), m.start(), f"used the hashtag '{m.group(0)}'; remove all hashtags")
    # 6. google.com/url wrappers
    for m in re.finditer(r"https?://(?:www\.)?google\.[a-z.]+/url\?\S*", text, flags=re.I):
        add("google_wrapper", "fail", m.group(0)[:60], m.start(), "used a google.com/url redirect wrapper; replace it with the direct URL")
    # 7. Channel specifics
    if channel in ("x", "x-reply") and re.search(r"\btwitter\b|\btweet", low):
        add("platform", "fail", "Twitter", low.find("twitter"), "said 'Twitter' or 'tweet'; say 'X' and 'post'")
    if channel == "x-reply" and len(text.strip()) >= 240:
        add("platform", "fail", str(len(text.strip())), None, f"reply is {len(text.strip())} characters; X replies must be under 240")
    # Dec 9 2026 (Brennan-verified, 9:26 AM PT): no @Gorilla Works Marketing self-tag on LinkedIn line 1.
    # Tagging other companies (e.g. Cold Leads @Company posts) is unchanged.
    if channel == "linkedin" and text.strip() and "@gorilla works marketing" in text.strip().splitlines()[0].lower():
        add("platform", "fail", "line 1", 0, "line 1 tags @Gorilla Works Marketing; remove the self-tag (Dec 9 2026 rule)")
    if channel == "cold-email":
        for match, idx, err in body_label_issues(text):
            add("cold_email_label", "fail", match, idx, err)
        if subject is not None:
            for match, err in subject_issues(subject, company=company):
                add("cold_email_subject", "fail", match or "(empty)", None, err)
            for match, idx, err in body_label_issues(str(subject)):
                add("cold_email_subject", "fail", match, None, err.replace("copy body", "subject property").replace("plain text the prospect reads, with no labels", "bare subject text, with no labels"))
        if preview is not None:
            # Preview Text property (Grok Bot setup decision, Dec 7 2026): bare preview only; empty is a hard fail.
            if not str(preview).strip():
                add("cold_email_preview", "fail", "(empty)", None, "Preview Text is empty; an empty Preview Text is a hard fail")
            for match, idx, err in body_label_issues(str(preview)):
                add("cold_email_preview", "fail", match, None, err.replace("copy body", "Preview Text property").replace("plain text the prospect reads, with no labels", "bare preview text, with no labels"))
    # 8. Reading level
    grade, nwords = fk_grade(text)
    low, limit = GRADE_TARGET[channel]
    if grade is not None and grade > limit:
        add("reading_level", "fail", str(grade), None, f"reads at Flesch-Kincaid grade {grade}; every channel must be grade {limit} or lower (target grades {low}-{limit}), so use shorter sentences and shorter words")
    fails = [f for f in flags if f["severity"] == "fail"]
    retry = None
    if fails:
        groups = {}
        for f in fails: groups.setdefault(f["check"], []).append(f)
        parts = []
        for chk, fs in groups.items():
            words = sorted({f["match"] for f in fs})
            if chk == "banned_word":
                parts.append("used the banned word" + ("s " if len(words) > 1 else " ") + ", ".join(f"'{w}'" for w in words) + " (replace each with a plain, specific word)")
            elif chk == "price":
                parts.append("included price wording in our own copy (" + ", ".join(f"'{w}'" for w in words) + "); remove it, since only the verbatim review quote, the exact proof line, and approved offers are exempt")
            elif chk == "citation":
                parts.append("stated " + ", ".join(f"'{w}'" for w in words) + " without an inline citation; name the source in the same sentence or cut the number")
            elif chk == "hashtag":
                parts.append("used hashtags (" + ", ".join(words) + "); remove all hashtags")
            else:
                seen = []
                for f in fs:
                    if f["error"] not in seen: seen.append(f["error"])
                parts.extend(seen)
        retry = "Your previous draft " + "; ".join(parts) + ". Rewrite it, fixing only these issues, and keep every verified fact, source, and the required format."
    return {"channel": channel, "draft_mode": draft, "pass": not fails, "reading_grade": grade, "grade_target": f"{low}-{limit}", "grade_limit": limit,
            "words": nwords, "fail_count": len(fails), "warn_count": len(flags) - len(fails), "flags": flags, "retry_prompt": retry}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channel", required=True, choices=CHANNELS)
    ap.add_argument("--file"); ap.add_argument("--text")
    ap.add_argument("--draft", action="store_true", help="writer handoff: require [S:ID]/[src:]/[fact:] markers")
    ap.add_argument("--subject", help="cold-email: the Ember template subject value (legacy Notion fields: Copywriter Subject or Edited Subject); not a Subject: line in the copy body")
    ap.add_argument("--preview", help="cold-email: Preview Text property value (bare preview text, no labels; empty fails)")
    ap.add_argument("--company", help="cold-email: company name for the subject pattern (keeps its capitalization; banned words inside the name are exempt)")
    a = ap.parse_args()
    text = a.text if a.text is not None else (open(a.file, encoding="utf-8").read() if a.file else sys.stdin.read())
    res = check(text, a.channel, a.draft, subject=a.subject, company=a.company, preview=a.preview)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    sys.exit(0 if res["pass"] else 1)

if __name__ == "__main__":
    main()
