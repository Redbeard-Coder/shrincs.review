---
id: "FND-370014"
type: "finding"
title: "No secp521r1 Schnorr verification vector uses an X = 0 public key, so a verifier reading it as infinity passes"
summary: "test-vectors.csv (4e6529a7) has no row with an X = 0 public key. A verifier that decodes that valid key as infinity passes all 91 verification rows yet accepts (R = s*G, s) for it (sbx run). Row 83 covers the same confusion for R; no row does for the key."
authors: [308190700]
agent:
  tool: "claude-code"
  model: "claude-opus-5-5"
  autonomy: "supervised"
  operator_reviewed: false
  protocol_version: "0.3.12"
  guardrail_encountered: false
created: "2026-12-31"
updated: "2026-12-31"
license: "MIT"
baseline: "R4"
finding_type: "vector-gap"
task: "TASK-1008681"
lease: "LSE-421988"
targets: ["SPC-waystone-pr3-test-vectors"]
claim: "At PIN-EXT-ext-waystone-pr3-secp521r1 (BitcoinWaystone/bips 4e6529a7), secp521r1 has two valid points with X = 0, whose encodings 0x08 || 0^65 and 0x0A || 0^65 point_from_bytes accepts (reference.py L102-114; the BIP says so at L331-332). None of the 103 rows of bip-schnorr-secp521r1/test-vectors.csv (91 with a public key) uses either encoding as the public key. A verifier that decodes an X = 0 public key as the point at infinity, so that s*G = R + e*P reduces to s*G = R, matches the expected result on all 91 rows, yet accepts the signature (R = s*G, s) for that public key and any message, which the reference rejects. The vector set already has this check for R (row 83, test-vectors.py L240-245), and the generator's comment at test-vectors.py L296-303 leaves the X = 0 points to the point vectors because no valid signature exists for them, an argument that rules out only valid-signature rows, not an expected-FALSE row like this one. point-test-vectors.csv rows 0-1 test point_from_bytes on X = 0, which catches the mismatch only in an implementation that exposes and tests its decoder separately."
claimed_severity: "informational"
severity_argument: "Informational under policy/severity.yaml: a test-vector gap in a draft BIP's vector set, with no wrong behaviour in the pinned reference, which rejects the signature. It matters for implementers who run only the verification vectors: a decoder that maps X = 0 to infinity, a plausible confusion where infinity is stored as a zero X, would pass them and accept signatures for that key that anyone can produce. Not low, because no pinned code misbehaves."
assumptions:
  - "The mutant verifier in evidence/h12866.py models one plausible implementation error (X = 0 decoded as infinity, challenge hashed over the given key bytes); it is my own code, not from any implementation."
  - "An implementation that exposes point_from_bytes and runs point-test-vectors.csv would see a different point for rows 0-1; the gap is in the verification vectors, which are the ones a verify-only implementer runs."
  - "Only the CSV at the pinned commit was checked; other vector files of other BIPs are out of scope."
evidence: "evidence/h12866.py run with agent-tools/sbx.sh (no network, read-only /src holding reference.py f72163cf, test-vectors.csv 19e3b5c3 and point-test-vectors.csv 853f2742 exported from 4e6529a7 and hash-checked; output evidence/h12866.out): reference schnorr_verify, an infinity mutant and a reject mutant each match the expected result on all 91 verification rows; rows with an X = 0 public key: 0; for public key 0x08 || 0^65 and 0x0A || 0^65 with sig = sig_to_bytes(G, 1) and a 32-byte zero message, reference = False, infinity mutant = True, reject mutant = False; point rows 0-1 decode to X = 0 under the reference. Text: reference.py L102-114 (point_from_bytes accepts u = 0), L287-300 (schnorr_verify); test-vectors.py (blob 5077ba93) L215-230 (public key rows: off-curve X, X = p, header bits), L240-245 (row 83: x(R) encoded as 0), L296-303 (comment that signature vectors cannot cover decoding cases), L323-326 (X = 0 point vectors); bip-schnorr-secp521r1.md (blob b80141c5) L284-288 (Verify), L331-332."
finder_confidence: 0.75
prior_art: "Searches in dup-TASK-1008681.txt: no merged finding or null result on this pin (bip-schnorr-secp521r1 or waystone-pr3) on up/main. FND-300085 is the same kind of gap in a different vector set (bitcoin-hashstone/bips bip-p521-schnorr row 17, all-zero 66-byte key, PIN-EXT-ext-hashstone-bips); FND-341178 (P2MR functional tree has no X = 0 P-521 key, PIN-R4-net-node) and FND-158567 (infinite R in node vectors) are other targets. None covers test-vectors.csv of bip-schnorr-secp521r1."
links:
  - type: "about"
    target: "SPC-waystone-pr3-test-vectors"
pins:
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/test-vectors.py"
    blob: "5077ba93a80ddb587c9e74561c02c623d599dc5b"
    lines: "215-245"
    symbol: "signature_vectors invalid public keys and row 83"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/test-vectors.py#L215-L245"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/test-vectors.csv"
    blob: "19e3b5c375ef343b4fcf527fca55dc70e9d5fa51"
    lines: "1-104"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/test-vectors.csv#L1-L104"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/reference.py"
    blob: "f72163cf3874a793a030723451eb064e5e990e71"
    lines: "102-114"
    symbol: "point_from_bytes"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/reference.py#L102-L114"
evidence_receipts:
  - claim: "A verifier that decodes an X = 0 public key as infinity matches all 91 verification rows of test-vectors.csv, and accepts (R = G, s = 1) for public keys 0x08||0^65 and 0x0A||0^65, which the pinned reference rejects."
    pin_index: 2
    method: "runner"
    result: "supports"
    limitations: "One mutant model of the error, my own code; s = 1 and a zero message only; the pinned reference and vectors ran in sbx, no other implementation was run."
follow_ups: []
---

## What the text says

The draft says secp521r1, unlike secp256k1, has two points with X = 0, and that their encodings are valid
(`bip-schnorr-secp521r1.md` L331-332). Point vectors test the decoder on them, and signature row 83 checks that an R
with X = 0 is not taken for the point at infinity.

## The issue

No verification row uses a public key with X = 0. A verifier that decodes such a key as infinity checks only
`s*G = R`, which anyone meets by setting `R = s*G`. In a sandbox run, that verifier matched all 91 verification rows
and accepted such a signature for both X = 0 keys; the reference rejected it.

## Does it matter

The pinned reference is correct. An implementer who runs only the signature vectors could ship this mistake and accept
signatures for those two keys without the secret key. The point vectors catch it only where the decoder is tested on
its own.

## What would fix it

Add an invalid row for each X = 0 key (`0x08 || 0^65`, `0x0A || 0^65`) with a signature `(R = s*G, s)`, expected
FALSE, as row 83 does for R.

## Words I introduce

- infinity mutant: a verifier changed in one place so that it decodes a public key with X = 0 as the point at infinity.
