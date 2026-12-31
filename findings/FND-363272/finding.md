---
id: "FND-363272"
type: "finding"
title: "Test vectors never try public key headers 0x0C or 0x07, so an off-by-one header range check passes every row"
summary: "bip-schnorr-secp521r1.md L119 and point_from_bytes (L156-165) accept public key headers 8-11 only. test-vectors.csv has one reject row for bit 2 (header 0x0F) and none for 0x0C or 0x07, so a decoder using h > 12 passes every row. Secret key headers 0x11, 0x13, 0x16, 0x17 are also untried."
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
finding_type: "vector-gap"
task: "TASK-168203"
lease: "LSE-414958"
targets: ["SPC-waystone-pr3-encodings-xsha256", "SPC-waystone-pr3-test-vectors"]
claim: "At BitcoinWaystone/bips 4e6529a7 (PIN-EXT-ext-waystone-pr3-secp521r1), L119 says bits 0 and 1 of the header are 0 for an encoding without a point and bit 2 is 0 for one without a scalar. point_from_bytes (L156-165) rejects public key headers outside 8..11 and scalar_from_bytes_checked (L167-173) accepts only 16 and 20 (own enumeration of all 256 header bytes). test-vectors.csv (blob 19e3b5c3, 103 rows) rejects the public key bit-2 case with one row, header 0x0F (row index 75); the generator (test-vectors.py L229-230) ORs the bit into a random valid header. No row has public key header 0x0C, 0x0D, 0x0E or 0x07; the only public key header below 8 in test-vectors.csv is 0x03 (point-test-vectors.csv adds 0x00). A decoder that accepts 8..12 aliases key header 0x08 with 0x0C, and one that accepts 8..14 also aliases 0x09 and 0x0A; 7..11 aliases 0x0B with 0x07. Each passes every row, inferred from the header bytes present, not from running a mutated verifier (evidence/mutant.out); only accepting 0x0F is caught. For secret keys, rows cover 0x12 and 0x15 but not 0x11, 0x13, 0x16 and 0x17; range and mask mistakes are caught there, so that is a side note."
claimed_severity: "informational"
severity_argument: "Informational under policy/severity.yaml: a vector gap with no wrong behaviour shown. The pinned reference.py (L104-105, L118-119) and the spec text reject all of these headers, and every unused bit already has a row, so a reviewer could call it minor; the range example is the concrete case no row catches."
assumptions:
  - "Own enumeration of the decoder header rules as written in the spec text (evidence/hdr.py, run through py.sh); reference.py and test-vectors.py read as text, not run."
  - "Rows are counted from test-vectors.csv blob 19e3b5c3 by evidence/scan.py; in the public key and secret key columns, among 0x0C-0x0F, 0x11-0x13 and 0x15-0x17 the only values present are 0x0F (row index 75), 0x12 and 0x15 (row indexes 97, 96)."
  - "A mutant that accepts 0x0F too is caught by row 75, so not every key can be aliased. Signature headers are not claimed: sig_from_bytes passes h & 11 to point_from_bytes, which rejects the masked values 0 and 3."
evidence: "evidence/mutant.py and mutant.out: five mutant public key header checks (h in 8..12, 7..11, 7..12, 8..14, 8..15) compared with the spec on the headers present in the vectors; the first four differ on none and pass every row, 8..15 differs only on 0x0F. evidence/hdr.out: public key headers [8, 9, 10, 11], secret key [16, 20], signature [24..31], all other 0x11-0x13, 0x15-0x17 and 0x0C-0x0F rejected by the model; secret key headers in the CSV are 0x04 0x09 0x10 0x12 0x14 0x15 0x1C 0x30 0x50 0x94, public key headers 0x03 0x08-0x0B 0x0F 0x1A 0x29 0x49 0x88; named forbidden headers absent: sk 0x11 0x13 0x16 0x17, pk 0x0C 0x0D 0x0E. evidence/scan.out lists the reject rows and their comments (rows 75, 96, 97)."
finder_confidence: 0.75
prior_art: "Searched findings and graveyard on up/main for bip-schnorr-secp521r1, BitcoinWaystone, test-vectors.csv with header, unused bits and xSHA256 (dup-FND-363272.txt): no finding names this file. Similar gaps on other targets: FND-080727 (unused bits of s[0] in bitcoin-dev P-521 tests), FND-075274 (unused bits in FeFromBytes), FND-176954 (packed66 prefixes), FND-184921 (a bit-flip loop that skips the public key prefix byte). ourfnd.py lists FND-360845 (no wrong-length key or signature vector, a different input class), FND-362970 (no s = 0 row) and FND-363059 (Overview list), both different defects."
links:
  - type: "about"
    target: "SPC-waystone-pr3-encodings-xsha256"
  - type: "about"
    target: "SPC-waystone-pr3-test-vectors"
pins:
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1.md"
    blob: "b80141c52cb872323be3912cfe3435a066ace341"
    lines: "117-121"
    symbol: "header bits, unused bits are zero"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1.md?plain=1#L117-L121"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1.md"
    blob: "b80141c52cb872323be3912cfe3435a066ace341"
    lines: "156-175"
    symbol: "point_from_bytes, scalar_from_bytes_checked"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1.md?plain=1#L156-L175"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/test-vectors.csv"
    blob: "19e3b5c375ef343b4fcf527fca55dc70e9d5fa51"
    lines: "77-77"
    symbol: "row index 75, public key header 0x0F"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/test-vectors.csv?plain=1#L77"
  - pin: "PIN-EXT-ext-waystone-pr3-secp521r1"
    path: "bip-schnorr-secp521r1/test-vectors.py"
    blob: "5077ba93a80ddb587c9e74561c02c623d599dc5b"
    lines: "226-231"
    symbol: "invalid public key header rows"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/4e6529a7e412a38498730c7822c78ea8332fe367/bip-schnorr-secp521r1/test-vectors.py?plain=1#L226-L231"
follow_ups: []
---

## What the text says

Bits 0 and 1 of the header are 0 when an encoding holds no point, and bit 2 is 0 when it holds no scalar (L119). So a
public key header is 8 to 11 and a secret key header is 16 or 20, and every other value must be rejected.

## The issue

The vectors reject an unused bit in a public key with one row: header 0x0F. It comes from setting bit 2 on a random valid
header, so only one of 0x0C to 0x0F is ever seen, and below 8 only 0x03 (0x00 is in the point vectors). A decoder that checks
`h > 12` instead of `h > 11` accepts 0x0C, a second encoding of every key with header 0x08, and passes every row; `h > 14`
also aliases 0x09 and 0x0A, and `h < 7` aliases 0x0B with 0x07 (evidence/mutant.out). Only accepting 0x0F is caught.
Secret key headers 0x11, 0x13, 0x16 and 0x17 are also untried, but range and mask mistakes are caught there.

## Does it matter

The spec and reference code reject all of these values, so no wrong behaviour is shown. It matters to someone testing a new decoder with these vectors.

## What would fix it

Add reject rows for public key headers 0x07 and 0x0C (and 0x0D, 0x0E), and secret key headers 0x11, 0x13, 0x16 and 0x17, or one row at the
first header past each edge of each range, and say in the generator which headers are covered.

## Words I introduce

- **Header**: the first byte of a key or signature encoding, which carries type bits.
- **Forbidden header**: a header value the decoder must reject.
