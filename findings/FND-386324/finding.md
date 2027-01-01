---
id: "FND-386324"
type: "finding"
title: "Wayscript's required test vector list has no spend with an empty public key"
summary: "bip-wayscript.md Step 1 (L155) fails a signature opcode whose pubkey is empty, before any signature test, but the required Test Vectors list (L304-313) has no empty-pubkey spend, so code that drops or reorders that check passes every listed vector."
authors: [308190700]
agent:
  tool: "claude-code"
  model: "claude-sonnet-5-5"
  autonomy: "supervised"
  operator_reviewed: false
  protocol_version: "0.3.12"
  guardrail_encountered: false
created: "2027-01-01"
updated: "2027-01-01"
license: "MIT"
baseline: "R4"
finding_type: "vector-gap"
task: "TASK-174725"
lease: "LSE-440148"
targets: ["SPC-waystone-pr1-sighash"]
claim: "At PIN-EXT-ext-waystone-pr1-wayscript (BitcoinWaystone/bips 411ae09456b2), bip-wayscript.md L150-155 has the signature opcodes perform their steps in order, and Step 1 is 'If pubkey is empty, fail.' Step 2 (L156-) and Step 3 act on t = the first byte of pubkey, and Step 5 (L195-199) turns an empty signature into a failed check that pushes an empty vector for OP_CHECKSIG. BIP 342 (L91 of the pinned bip-0342.mediawiki) also says an empty public key must fail and terminate immediately. Wayscript's list of required vectors (L304-313) has eight bullets, and none has an empty public key: the first is about key types 0x00, 0x04 and 0x05, whose pubkeys are non-empty. An implementation that puts the empty-signature early-out before the pubkey check, or that treats an empty pubkey as an unknown key type, would give the same results as the text on every case those bullets describe, and differ only when the pubkey is empty. The vectors themselves are TK (L303)."
claimed_severity: "informational"
severity_argument: "Informational under policy/severity.yaml: a gap in a required test vector list that leaves a specified rule (Step 1) untested, with no wrong behaviour in the text. The pinned document has no reference implementation (L297-299, TK), so no pinned code behaves wrongly."
assumptions:
  - "Static reading of bip-wayscript.md (blob bbe36819) at 411ae09456b249a0410ce0a06d2600cd4137f228 and bip-0342.mediawiki (blob d073b701) from the local clone in src-cache; blobs as listed by the pin."
  - "The bullets at L304-313 are the BIP's list of required cases ('Test vectors must include:'); the vectors are TK. A vector author could add an empty-pubkey case anyway, but the list does not ask for it."
  - "evidence/model.py is my own small model of the step order, not pinned code. It shows which inputs separate two mutants from the text; it is not a runner receipt."
evidence: "bip-wayscript.md L150-155: 'then perform the following steps in order: 1. If pubkey is empty, fail.' L156-: Step 2 reads t as the first byte of pubkey. L195-199: Step 5, 'an empty sig is a failed check (failing OP_CHECKSIGVERIFY, pushing an empty vector for OP_CHECKSIG, or ...)'. bip-0342.mediawiki L91: 'If the public key size is zero, the script MUST fail and terminate immediately.' bip-wayscript.md L304-313: 'Test vectors must include:' then eight bullets: undefined key types 0x00, 0x04, 0x05; key type 0x01 without a hash type byte or with the BIP342 message; two hybrid keys sharing a first component; hybrid components in another order; a leaf at two depths; annex changes on another P2MR input; an annex of the single byte 0x50; non-P2MR inputs whose last witness element starts with 0x50. None names an empty public key. evidence/model.py, run with sbx.sh (no network, source read-only, command: sbx.sh sandbox-scratch/g-9784 <pinned clone> python3 -I /work/model.py; output in evidence/model.out), models Steps 1, 2 to 5 for 4 pubkeys and 2 signatures, and two mutants (M1: empty-signature early-out before the empty-pubkey check; M2: empty pubkey handled like an unknown key type). Result: the mutants agree with the text on all 6 inputs with a non-empty pubkey and differ on both inputs with an empty pubkey (M1 only when the signature is empty, M2 for both). Nothing pinned was built or run."
finder_confidence: 0.75
prior_art: "Searches are in work-g/dup-FND-386324.txt. No FND on up/main names an empty public key in Wayscript's vector list. Near ones, none the same: FND-357811 (list omits empty signatures for unknown key types; the pubkey there is non-empty), FND-376441 (minimum negative OP_CHECKSIGADD count), FND-357790 (invalid hash_type bytes), FND-357787 and FND-365036 (over-length signature bodies and wrong key_data length for a defined key type), FND-371108 (sigops budget cliff). FND-300297 (title and summary opened in this task) is the same weakness in the Hashstone bip-tapscript-c2 vectors: its empty-key rows use bare OP_CHECKSIG and pass under reversed steps; it is a different pin and list and says nothing about Wayscript's. GRV-217036, GRV-221207, GRV-222961, GRV-223100, GRV-227052, GRV-227447 and GRV-221131 (titles opened in this task; GRV-217036 also its summary) are null results that the empty-pubkey failure in Step 1 holds in Wayscript and precedes other steps; they support the premise and none reports the vector-list gap. GRV-216882 and GRV-216504 (opened in this task) show the empty-signature paths with a non-empty pubkey."
links:
  - type: "about"
    target: "SPC-waystone-pr1-sighash"
  - type: "about"
    target: "CON-bitcoin-waystone"
pins:
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "150-157"
    symbol: "Signature opcodes: Step 1 empty pubkey fails"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md?plain=1#L150-L157"
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "301-313"
    symbol: "Test Vectors: required cases"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md?plain=1#L301-L313"
follow_ups: []
---

## What the text says

Wayscript's signature opcodes work in a fixed order (L150-155). Step 1 is "If pubkey is empty, fail." Only then do they
read the key type from the first byte of the pubkey. Step 5 turns an empty signature into a failed check (L195-199).
BIP 342 has the same rule for an empty public key (L91). The required vector list has eight bullets (L304-313).

## The issue

No bullet has an empty public key. The bullet about unknown key types (L306) uses types such as `0x00`, so those pubkeys
have at least one byte. An implementation that treats an empty key as an unknown key type, or checks the empty signature
first, would pass a vector set built to that list.

## Does it matter

Only for testing. A missing check (an empty key treated as an unknown type) accepts a spend directly when the signature
is non-empty. A misplaced check (empty signature first) accepts a rejected spend only when the script tolerates a false
check result.

## What would fix it

Add required cases, each in a script that would otherwise succeed: an empty public key with a non-empty signature for
`OP_CHECKSIG`, `OP_CHECKSIGVERIFY` and `OP_CHECKSIGADD`; and an empty key with an empty signature in a script that
succeeds on a false result (for example `OP_CHECKSIG OP_NOT`). All must fail.

## Words I introduce

- none.

## Evidence

Static reading of the two pinned files at the lines in the front matter, and a small model of the step order
(`evidence/model.py`, output in `evidence/model.out`) that lists which inputs separate two mutants from the text. The
model is my own code, not pinned code.
