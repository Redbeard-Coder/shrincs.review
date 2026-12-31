---
id: "FND-362970"
type: "finding"
title: "Test vectors have no signature with s = 0, though sig_from_bytes accepts it and Verify computes 0⋅G"
summary: "bip-schnorr-secp521r1.md L147 and L188 let a signature carry s = 0, so Verify computes 0⋅G = O (L287). None of the 103 rows of test-vectors.csv at 4e6529a7 has s = 0; the generator adds coverage-only rows for s = n and x(R) = p but not this one."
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
task: "TASK-168020"
lease: "LSE-414653"
targets: ["SPC-waystone-pr3-encodings-xsha256"]
claim: "In BitcoinWaystone/bips at 4e6529a7 (PIN-EXT-ext-waystone-pr3-secp521r1), sig_from_bytes decodes s with scalar_from_bytes_checked (bip-schnorr-secp521r1.md L188), which accepts every s in 0..n-1 (L147, L171-173), not the nonzero variant (L175-179). A signature with s = 0 therefore reaches the Verify check s⋅G = R + e⋅P (L287), where s⋅G is the point at infinity. No row of bip-schnorr-secp521r1/test-vectors.csv has s = 0: of 103 rows, the only out-of-range or edge scalar is row 82 (s = n). test-vectors.py adds rows that only raise coverage (L234-245: x(R) not on the curve, x(R) = p, s = n, k = 0), but none for s = 0. So a verifier that mishandles a zero scalar in its point multiplication (a crash or a wrong result for 0⋅G) passes every vector. (Rejecting s = 0 outright would differ from the text only on signatures nobody can produce.)"
claimed_severity: "informational"
severity_argument: "informational row of policy/severity.yaml: a test vector gap with no wrong behaviour shown in any pinned code. A valid signature with s = 0 occurs only with negligible probability, so the gap matters for verifier robustness on invalid input, not for signing."
assumptions:
  - "Own py.sh scan of test-vectors.csv (blob 19e3b5c3), decoding s from sig[0] bits 2 and 4 and sig[66:131] as sig_from_bytes does; constants n and b read from the spec text."
  - "Vectors outside the pinned file (Lean and Rocq test drivers read the same CSV) are not counted separately."
  - "No pinned code was run."
evidence: "bip-schnorr-secp521r1.md (blob b80141c5): L75 multiplication as repeated group operation; L147 s in 0..n-1; L171-173 scalar_from_bytes_checked fails only for s >= n; L175-179 nonzero variant used for secret keys only (L208, L223); L188 sig_from_bytes uses the checked variant; L287 fail if s⋅G != R + e⋅P. test-vectors.py (blob 5077ba93) L234-245 coverage-only invalid rows. test-vectors.csv (blob 19e3b5c3) L84 row 82 's is equal to the curve order'. evidence/s_scan.out: 0*G, n*G and (n-1)*G = (x(G), p - y(G)) hold in own arithmetic; rows with s = 0: none; rows with s >= n: 82."
finder_confidence: 0.8
prior_art: "No finding or null result names s = 0 for the Waystone secp521r1 draft (dup-FND-362970.txt). FND-004595 and FND-000669 concern the point-at-infinity check of R = s*G - e*P in the bdk-dev wallet and the node's P-521 verifier and their shared JSON vectors, a different scheme encoding and different files. Also on other pins: FND-089416 (net-node p521_schnorr_vectors.json), FND-185616 (anthropic-000002 vectors.txt), FND-079149 (s = 0 on net-node), FND-161784 and FND-160592 (libsecp521r1 musig)."
links:
  - type: "about"
    target: "SPC-waystone-pr3-encodings-xsha256"
pins:
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1.md"
    blob: "b80141c52cb872323be3912cfe3435a066ace341"
    lines: "167-190"
    symbol: "scalar_from_bytes_checked, sig_from_bytes"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1.md?plain=1#L167-L190"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1.md"
    blob: "b80141c52cb872323be3912cfe3435a066ace341"
    lines: "278-290"
    symbol: "Verify"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1.md?plain=1#L278-L290"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/test-vectors.py"
    blob: "5077ba93a80ddb587c9e74561c02c623d599dc5b"
    lines: "234-245"
    symbol: "coverage-only invalid signature rows"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/test-vectors.py#L234-L245"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/test-vectors.csv"
    blob: "19e3b5c375ef343b4fcf527fca55dc70e9d5fa51"
    lines: "84-85"
    symbol: "rows 82 and 83"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/test-vectors.csv#L84-L85"
follow_ups: []
---

## What the text says

A secp521r1 Schnorr signature encodes a point *R* and a scalar *s*. The draft decodes *s* with
*scalar_from_bytes_checked*, which accepts any *s* from 0 to *n - 1*. Only secret keys use the variant that also
rejects 0. *Verify* then fails unless *s⋅G = R + e⋅P*. The draft ships test vectors in CSV, and its generator adds some
invalid rows only to raise test coverage, such as *s = n* and *x(R) = p*.

## The issue

No test vector has *s = 0*. With *s = 0*, *Verify* has to compute *0⋅G*, the point at infinity, and compare it with
*R + e⋅P*. A verifier that handles a zero scalar wrongly, for example by crashing in its multiplication, still passes all 103 rows.
The nearest row, 82, has *s = n*, which a correct verifier rejects while decoding, before any multiplication.

## Does it matter

Only as a test gap. A signer produces *s = 0* with negligible probability, so honest signatures are not affected.
Anyone can submit a signature with *s = 0*, though, and a verifier must answer it with a plain failure. One added
invalid row would check that.

## What would fix it

Add an invalid row to test-vectors.py next to "s is equal to the curve order", for example a valid row's *R* with
*s = 0* and the result FALSE, and regenerate test-vectors.csv.

## Words I introduce

- *Coverage-only row*: an invalid vector that test-vectors.py adds although a verifier missing the check could not
  be made to accept a wrong signature with it (its comment at L234-236).
