---
id: "FND-363059"
type: "finding"
title: "Overview list of differences from BIP340 omits the BatchVerify randomizer size and length-framed seed"
summary: "bip-schnorr-secp521r1.md L44 and L52-60 list five differences from BIP340 but omit BatchVerify (L304): 128-bit randomizers in 0..2^128-1 and a seed framed with message lengths (BIP340: 1..n-1, no lengths). The 2^32-132 byte message cap (L221) is also not in the list."
authors: [308190700]
agent:
  tool: "claude-code"
  model: "claude-sonnet-5-5"
  autonomy: "supervised"
  operator_reviewed: false
  protocol_version: "0.3.12"
  guardrail_encountered: false
created: "2026-12-31"
updated: "2026-12-31"
license: "MIT"
baseline: "R4"
finding_type: "docs"
task: "TASK-168070"
lease: "LSE-414743"
targets: ["SPC-waystone-pr3-encodings-xsha256", "SPC-waystone-pr3-sign-verify-batch"]
claim: "At BitcoinWaystone/bips 4e6529a7 (PIN-EXT-ext-waystone-pr3-secp521r1), the Overview of bip-schnorr-secp521r1.md says it lists the differences from BIP340 (L44) and that apart from the curve and sizes the scheme differs in the five ways at L54-60. The body has further departures that list omits, led by (a) BatchVerify L304 draws randomizers in 0..2^128-1 and seeds the CSPRNG from inputs framed with message lengths (L304, footnote L611-615), where BIP340 line 205 draws a_2..a_u in 1..n-1 from a seed without lengths; and, as details the nonce-derivation bullet does not state, (b) default signing accepts only len(m) < 2^32 - 132 (L221, footnote L514), where BIP340 accepts arbitrary size; (c) the signer fails on k >= n instead of reducing (L228, contrasted with BIP340 in footnote L549-551; no observable effect, Pr about 2^-262). A porter who keeps BIP340 batch seeding loses the length framing that footnote L611-615 says is needed."
claimed_severity: "informational"
severity_argument: "Informational under policy/severity.yaml: a documentation completeness gap. The differing rules are all stated in the body and footnotes, valid batches always pass and an invalid batch passes with probability at most 2^-128 per attempt, if seed_hash and the CSPRNG behave like random functions (L604), and the verifier seed and CSPRNG are local to the verifier (L312-313). No wrong behaviour is claimed."
assumptions:
  - "Read bip-schnorr-secp521r1.md (blob b80141c5, hash-checked) and BIP340 (blob f241effd, same pin) as text; BIP340 line numbers are from git show of that blob. Nothing was built or run beyond the arithmetic below."
  - "The reference.py in the pin has no batch verification (grep for batch, randomizer found nothing), so I did not check it against L304."
  - "Items (b) and (c) are consequences of the listed nonce derivation and are reported as details of the Overview gap, not as separate defects; the consequences of the five listed changes (no negation of d or k, R decoded as a full point, point-at-infinity R unencodable) are not counted as separate omissions."
evidence: "bip-schnorr-secp521r1.md: Overview L44, L52-60; Sign L221 (message cap), L228 (k >= n); BatchVerify L304 and footnotes L597-609, L611-615; footnote L514 (message-size). BIP340 (blob f241effd) BatchVerify line 205: a_2..a_u in the range 1...n-1, 256-bit ChaCha20 output skipping values outside it, seed over pk, m, sig. evidence/chk.py (agent-tools/py.sh, own code, constants read from the spec text) printed in chk.out: 2^256 < n, log2 Pr[k >= n] = -262.49, message cap 2^32 - 132 = 2^32 - (66 + 66), a_i e_i has at most 384 bits."
finder_confidence: 0.8
prior_art: "Searched findings and graveyard on up/main for bip-schnorr-secp521r1, BitcoinWaystone, xSHA256, nonce-range, challenge-range, randomizer (dup-FND-363059.txt): no finding or null result names the Overview list of differences. Batch-weight findings on the sister draft bip-p521-schnorr.md (FND-191085, FND-194793, FND-196274, FND-196695) and a batch-tag and batch-seed pair on bip-schnorr448sf.md (FND-072506, FND-074152) are different documents; FND-065858 (SHRINCS.md Overview not stating its differences) is a similar kind of gap in another document. Items (b) and (c) follow from the listed nonce bullet and are secondary."
links:
  - type: "about"
    target: "SPC-waystone-pr3-encodings-xsha256"
  - type: "about"
    target: "SPC-waystone-pr3-sign-verify-batch"
pins:
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1.md"
    blob: "b80141c52cb872323be3912cfe3435a066ace341"
    lines: "52-60"
    symbol: "Overview, list of differences from BIP340"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1.md?plain=1#L52-L60"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1.md"
    blob: "b80141c52cb872323be3912cfe3435a066ace341"
    lines: "297-316"
    symbol: "BatchVerify"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1.md?plain=1#L297-L316"
follow_ups: []
---

## What the text says

The Overview says it "lists its differences from BIP340" (L44) and that, apart from the curve and sizes, the scheme
differs in five ways: no x-only encoding, a header byte, a short challenge, pubkey-bound xSHA256 nonce and mask
derivation, and `secp521r1-schnorr/` tags (L52-60).

## The issue

The body departs from BIP340 in at least three more places. BatchVerify (L304) draws randomizers in `0..2^128-1` and
frames every message with its length in the seed input; BIP340 draws `a_2..a_u` in `1..n-1` from a seed without lengths.
Footnote L611-615 says the framing is needed. Default signing takes only messages shorter than `2^32 - 132` bytes
(L221), where BIP340 takes any size. The signer fails on `k >= n` instead of reducing it (L228, footnote L549-551),
which changes no output in practice (evidence/chk.out). The missing `mod n` on `e` is already covered by L56-57.

## Does it matter

Nothing here is wrong, and the verifier's seed is local (L312-313). But L44 presents the list as the differences, and the
BIP invites reuse of BIP340 experience. A porter working from the list could keep BIP340's unframed batch seed.

## What would fix it

Add to the Overview list the batch randomizer size and the length-framed seed, and the message length cap, or say the list
is not exhaustive and point to BatchVerify and the footnotes.

## Words I introduce

- **Randomizer**: the random scalar `a_i` that BatchVerify multiplies into each signature's equation.
- **Length framing**: writing each message's length in front of it so the seed input splits one way only.
