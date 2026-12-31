---
id: "FND-361975"
type: "finding"
title: "Wayscript's required test vectors list has no entry for an unknown key type with an empty signature"
summary: "bip-wayscript.md L306 requires vectors for undefined key types that succeed; L193-199 make an empty sig a failed check for them. No required vector (L306-313) has an empty sig, so an implementation that treats every unknown type as valid passes."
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
task: "TASK-167418"
lease: "LSE-413649"
targets:
  - "SPC-waystone-pr1-sighash"
finding_type: "vector-gap"
claimed_severity: "informational"
severity_argument: >-
  Informational row: a test-vector gap with no wrong behaviour shown. The Test Vectors section is a draft ("TK") but its
  list is worded as required ("must include"). Not low: no rule is shown wrong; the list simply does not require the reject case.
claim: >-
  In BitcoinWaystone/bips branch bip-wayscript at 411ae09456b249a0410ce0a06d2600cd4137f228, bip-wayscript.md (blob
  bbe36819) says in step 1.4 (L193-194) that for an unknown key type "and sig is not empty" verification is skipped and
  treated as successful, and in step 1.5 (L195-199) that an empty sig is a failed check (OP_CHECKSIGVERIFY fails, OP_CHECKSIG
  pushes an empty vector, OP_CHECKSIGADD pushes the count unchanged). Its Test Vectors section (L304-313) says "Test
  vectors must include" eight kinds. The first (L306) is "spends with undefined key types such as 0x00, 0x04, and 0x05 ... which
  succeed at consensus as unknown key types", so the check succeeds and it needs a non-empty sig. None of the eight mentions an empty signature
  or the key_data length of an unknown type. An implementation that was otherwise correct but treated every unknown key type as valid whatever the
  sig would therefore pass every vector the list requires: in my model (evidence/model.py, evidence/model_output.txt) it
  agrees with the spec on all six type/non-empty-sig rows and differs on all six type/empty-sig rows (0x00, 0x04, 0x05, 0x80, 0xff, 0x45).
  The list's items 2 to 8 (L307-313) concern key type 0x01, hybrid keys, leaf depths, annexes and other output types.
assumptions:
  - "Static reading of the pinned file; the only thing run was my own py.sh model and a text scan of the list. Vectors may exist outside the file; the claim is about the list of required vectors at L304-313, which is a draft."
  - "The L306 vector kind says the unknown-type check succeeds, so it needs a non-empty sig (a spend could still succeed overall with an empty sig, for example through OP_NOT, but L306 does not require that)."
evidence: >-
  evidence/model_output.txt: the eight required kinds at L306-313, none mentioning an empty signature, and a model of
  steps 1.4-1.5 in which the faulty variant agrees on the 6 non-empty rows and differs on the 6 empty rows.
finder_confidence: 0.75
prior_art: >-
  Searched up/main findings and graveyard (dup-FND-361975.txt): no record names bip-wayscript.md. My own unmerged FND-359346 (same file, the
  signature operation budget list) names unknown key types only as a cost-0 case in the budget, not their empty-sig result; FND-361532 (leaf versions
  and annexes), FND-359578 (large elements) and k's FND-357790 and FND-357848 are other rules of the same list, as are my unmerged drafts of the over-length signature body and OP_CODESEPARATOR. Merged analogues on another target: FND-273153 and FND-167589 (the SHRINCSNET node's unknown key with an empty sig), which concern its tests and code, not this list.
pins:
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "304-313"
    symbol: "Test Vectors: unknown key types, success case only"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L304-L313"
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "193-199"
    symbol: "steps 1.4 and 1.5: unknown key type and empty sig"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L193-L199"
links:
  - type: "about"
    target: "SPC-waystone-pr1-sighash"
---

## What the text says

bip-wayscript.md (lines 193-199) skips verification for an unknown key type only when the signature is not empty, and makes an empty signature a failed check. Its Test Vectors section (lines 304-313) lists the vectors it must include; the first is spends with undefined key types that succeed.

## The issue

None of the eight listed kinds has an empty signature. The unknown-type vector succeeds, so it carries a non-empty signature. An implementation that accepted every unknown key type, whatever the signature, would pass all the required vectors and differ from the text on every empty-signature spend.

## Does it matter

No rule is shown wrong. But this is the one case where an unknown key type must not succeed, and unknown key types are the soft-fork upgrade path. Informational.

## What would fix it

Add to the required list: an unknown key type (such as 0x00, 0x04, 0x80, 0xff) with an empty signature, for OP_CHECKSIG (empty result), OP_CHECKSIGVERIFY (fails) and OP_CHECKSIGADD (count unchanged), and an unknown type with a one-byte pubkey and with a long key_data.

## Words I introduce

None.

## Evidence

`evidence/model.py` and `evidence/model_output.txt`: my own py.sh script, a text scan of the pinned list and a model of the two steps. No pinned code was run.
