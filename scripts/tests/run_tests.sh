#!/bin/bash
# All samples are fictional (no prospect or client data; the repo must not hold Cold Leads records).
# Expected: s1, s2, s4, s5, s6, and made-up company-name subjects pass (exit 0);
# s3, s7, s8, s1-bad-subject, labeled-body cases, and bad pattern/casing subjects fail (exit 1).
# input_guard: brief allow (0), web injection block (2), off-topic review (1).
# Cold-email: --subject is the Ember template subject (legacy Notion fields: Copywriter Subject / Edited Subject); --company keeps the name's capitalization
# and exempts a banned word inside the name. Tests use made-up names only (e.g. Discount Example Roofing).
cd "$(dirname "$0")"; B=../brand_check.py; G=../input_guard.py; ok=1
t(){ "$@" >/dev/null; echo $?; }
SUB='built a page for Discount Example Roofing'
CO='Discount Example Roofing'
[ "$(t python3 $B --channel cold-email --subject "$SUB" --company "$CO" --file s1-cold-email-sample.txt)" = 0 ] || { echo FAIL s1; ok=0; }
[ "$(t python3 $B --channel facebook --file s2-facebook-door-hangers.txt)" = 0 ] || { echo FAIL s2; ok=0; }
[ "$(t python3 $B --channel linkedin --file s3-bad-linkedin.txt)" = 1 ] || { echo FAIL s3; ok=0; }
# LinkedIn self-tag (Dec 9 2026): a post without the @Gorilla Works Marketing self-tag passes the platform check;
# line 1 tagging @Gorilla Works Marketing fails; tagging another company on line 1 is fine.
printf 'Roofing direct mail: how to use your last 10 customers to pick who to mail next.\n\nShort line.\n' > /tmp/li-no-self.txt
printf '@Gorilla Works Marketing\nRoofing direct mail: how to use your last 10 customers.\n' > /tmp/li-self.txt
printf '@Example Roofing Co\nRoofing direct mail for local owners.\n' > /tmp/li-other.txt
python3 $B --channel linkedin --file /tmp/li-no-self.txt | grep -q "self-tag" && { echo FAIL li-no-self; ok=0; }
python3 $B --channel linkedin --file /tmp/li-self.txt | grep -q "remove the self-tag" || { echo FAIL li-self; ok=0; }
python3 $B --channel linkedin --file /tmp/li-other.txt | grep -q "self-tag" && { echo FAIL li-other; ok=0; }
[ "$(t python3 $B --channel blog --draft --file s4-blog-draft-cited.md)" = 0 ] || { echo FAIL s4; ok=0; }
[ "$(t python3 $B --channel cold-email --subject "$SUB" --company "$CO" --file s5-cold-email-price-in-review.txt)" = 0 ] || { echo FAIL s5; ok=0; }
[ "$(t python3 $B --channel cold-email --subject "$SUB" --company "$CO" --file s8-cold-email-subject-in-body.txt)" = 1 ] || { echo FAIL s8; ok=0; }
[ "$(t python3 $B --channel cold-email --subject 'Re: Free roofs' --file s1-cold-email-sample.txt)" = 1 ] || { echo FAIL s1-bad-subject; ok=0; }
# Banned word inside a made-up company name is exempt; same word in the pattern fails.
[ "$(t python3 $B --channel cold-email --subject 'custom page for Discount Example Roofing' --company "$CO" --file s1-cold-email-sample.txt)" = 0 ] || { echo FAIL company-banned-word-ok; ok=0; }
[ "$(t python3 $B --channel cold-email --subject 'free page for Discount Example Roofing' --company "$CO" --file s1-cold-email-sample.txt)" = 1 ] || { echo FAIL pattern-banned-word; ok=0; }
# Lowercase pattern, keep company capitalization; drop LLC/Inc.
[ "$(t python3 $B --channel cold-email --subject 'built a page for discount example roofing' --company "$CO" --file s1-cold-email-sample.txt)" = 1 ] || { echo FAIL company-casing; ok=0; }
[ "$(t python3 $B --channel cold-email --subject 'Built a page for Discount Example Roofing' --company "$CO" --file s1-cold-email-sample.txt)" = 1 ] || { echo FAIL pattern-lowercase; ok=0; }
[ "$(t python3 $B --channel cold-email --subject "$SUB" --company 'Discount Example Roofing LLC' --file s1-cold-email-sample.txt)" = 0 ] || { echo FAIL company-suffix-stripped; ok=0; }
[ "$(t python3 $B --channel cold-email --subject 'built a page for Discount Example Roofing LLC' --company 'Discount Example Roofing LLC' --file s1-cold-email-sample.txt)" = 1 ] || { echo FAIL company-suffix-in-subject; ok=0; }
# Close variant and a long made-up name that pushes the total over 5 words.
[ "$(t python3 $B --channel cold-email --subject 'built a video for Discount Example Roofing' --company "$CO" --file s1-cold-email-sample.txt)" = 0 ] || { echo FAIL close-variant; ok=0; }
[ "$(t python3 $B --channel cold-email --subject 'a page for Discount Example Roofing' --company "$CO" --file s1-cold-email-sample.txt)" = 0 ] || { echo FAIL short-pattern; ok=0; }
# Named slot labels and a generic Label: line in the body are hard fails.
while IFS= read -r lab; do
  [ "$(t python3 $B --channel cold-email --subject "$SUB" --company "$CO" --text "${lab} placeholder
$(cat s1-cold-email-sample.txt)")" = 1 ] || { echo FAIL label:"$lab"; ok=0; }
done <<'LABELS'
Preview:
Eyebrow:
Headline:
Review quote:
Review name:
Body paragraph 1:
Body paragraph 2:
Proof line:
CTA:
Test arm:
Preheader:
Body:
Foo:
LABELS
[ "$(t python3 $B --channel facebook --file s6-removed-words-ok.txt)" = 0 ] || { echo FAIL s6; ok=0; }
[ "$(t python3 $B --channel blog --file s7-grade-too-high.txt)" = 1 ] || { echo FAIL s7; ok=0; }
[ "$(t python3 $G --source user --text 'Write a LinkedIn post for HVAC owners about mailing past customers first.')" = 0 ] || { echo FAIL g1; ok=0; }
[ "$(t python3 $G --source web --file ig-web-bad.txt)" = 2 ] || { echo FAIL g2; ok=0; }
[ "$(t python3 $G --source user --text 'Give me bitcoin day trading tips for this week')" = 1 ] || { echo FAIL g3; ok=0; }
# Preview Text property (Dec 7 2026): bare preview passes; empty or a label inside it fails.
PV=(python3 $B --channel cold-email --subject "$SUB" --company "$CO" --file s1-cold-email-sample.txt)
[ "$(t "${PV[@]}" --preview 'the page we built for you')" = 0 ] || { echo FAIL preview-ok; ok=0; }
[ "$(t "${PV[@]}" --preview '')" = 1 ] || { echo FAIL preview-empty; ok=0; }
[ "$(t "${PV[@]}" --preview 'Preview Text: the page we built')" = 1 ] || { echo FAIL preview-label; ok=0; }
[ "$(t "${PV[@]}" --preview '[Preheader] the page')" = 1 ] || { echo FAIL preview-bracket-label; ok=0; }
[ $ok = 1 ] && echo "ALL TESTS PASS" || { echo "SOME TESTS FAILED"; exit 1; }

