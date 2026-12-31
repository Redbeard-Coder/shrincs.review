---
id: "FND-359346"
type: "finding"
title: "Wayscript's required test vectors list has no entry for the signature operation budget"
summary: "bip-wayscript.md L301-313 lists the test vectors required, but none exercises the witness-size sigop budget (L159-168): no spend that passes at exactly zero budget, fails one below, or reuses one signature for two checks, the only case the text says can run short."
authors: [308190700]
agent:
  tool: "claude-code"
  model: "claude-sonnet-5-5"
  autonomy: "supervised"
  operator_reviewed: false
  protocol_version: "0.3.12"
  subagents:
    - model: "claude-opus-5-5"
      tool: "claude-code"
      role: "independent disproof reviewer"
  guardrail_encountered: false
created: "2026-12-31"
updated: "2026-12-31"
license: "MIT"
baseline: "R4"
task: "TASK-165898"
lease: "LSE-410967"
targets:
  - "SPC-waystone-pr1-script-exec-budget"
finding_type: "vector-gap"
claimed_severity: "informational"
severity_argument: >-
  Informational row: a test-vector gap with no wrong behaviour shown. The section is a draft ("TK") and the budget rule
  itself is consistent by my arithmetic. Not low: no rule is wrong; the list simply does not require the vectors.
claim: >-
  In BitcoinWaystone/bips branch bip-wayscript at 411ae09456b249a0410ce0a06d2600cd4137f228, bip-wayscript.md (blob
  bbe36819) defines a signature operation budget that starts at the witness size and from which each signature check
  subtracts its key type's cost (L159-168; costs 50, 131 and the SHRINCS signature size at L124-126), and says (L425-427)
  that a check needs budget from elsewhere only if a signature is used by more than one check. The Test Vectors section
  (L301-313) lists eight required kinds of vector (unknown key types, hash type byte, shared component keys, component
  order, a leaf at two depths, annex changes, an annex of 0x50, other output types); none concerns the budget (the eighth, L313, is about other output types): not a spend
  whose budget reaches exactly zero, not one that fails one unit below, not a signature reused for two checks (the case
  the text names as the only one that can fail), not an unknown key type (cost 0) among paying ones. With each signature used once the budget does not run short, which answers the
  task's question: by own arithmetic (evidence/budget_surplus.py, py.sh), the witness bytes of a signature element
  (CompactSize length plus signature plus the hash type byte) exceed its cost by exactly 16 (key types 0x01, 0x03),
  2 (0x02), and for key types with a SHRINCS part (0x40-0x43) by at least 2 (0x40, 0x42) or 16 (0x41, 0x43), and by 4
  or 18 for valid SHRINCS signatures (at least 548 bytes). For correctly sized signatures the budget can fail only through reuse (L425-427), for example one
  secp521r1 signature checked twice with the key copied on the stack as well (DUP <pk> TUCK CHECKSIGVERIFY CHECKSIG: 209 witness
  bytes against 262 for 0x02, with a depth-0 control block and no annex); with the key pushed twice the same spend passes. A malformed signature can also drive the budget
  below zero, but the check fails anyway at the length check of step 3.
assumptions:
  - "Own arithmetic from the table at L124-126 and the cost rule at L159-168: signature element size is CompactSize(len) plus component signatures plus one hash type byte; SHRINCS cost is the size of its component signature. No pinned code was run."
  - "Test vectors may exist outside the file; the claim is about the list of required vectors at L301-313 and about the pinned branch."
evidence: >-
  evidence/budget_surplus.py (run with agent-tools/py.sh, standard library, output in evidence/budget_surplus.out):
  per key type 0x01, 0x02, 0x03 and 0x40-0x43 (SHRINCS bit 0x40, L126): surplus 16, 2, 16 and, over SHRINCS signature sizes 0..20,000, minimum 2, 16, 2, 16 (4, 18, 4, 18 for sizes 548 to 5,800). bip-wayscript.md L159-168 (budget rule), L124-126 (costs), L301-313
  (the vector list, eight bullets, L306-313, none naming budget, cost or sigop), L340-355 and L425-427 (footnotes on cost).
finder_confidence: 0.8
prior_art: >-
  Searched up/main (findings and graveyard) for bip-wayscript.md and the budget target: no finding or null result
  mentions bip-wayscript.md or Wayscript (the word waystone appears only in review files and graveyard records); related prior art on other artefacts (GRV-090941 is a null result on a P2MR threshold witness with 50 per check), all vector gaps in other files (FND-194798, FND-189724 and FND-190045 are also near) with different cost rules: FND-188980 (hashstone 0xc2 vectors omit the exact budget), FND-192550, FND-196958 (all three on the hashstone draft); my own FND-358840, FND-359069 and FND-359176 are on bip-waystone.md and not yet merged.
  Details in dup-FND-359346.txt.
pins:
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "301-313"
    symbol: "Test Vectors: required vector kinds, none for the signature operation budget"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L301-L313"
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "159-168"
    symbol: "budget starts at the witness size; each check subtracts the key type cost; fail below zero"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L159-L168"
links:
  - type: "about"
    target: "SPC-waystone-pr1-script-exec-budget"
  - type: "about"
    target: "SPC-waystone-pr2-python-helpers"
    note: "The task's question concerns the inputs passed to p2mr_sign_script, whose spends this budget governs."
---

## What the text says

bip-wayscript.md (lines 159-168) starts a signature operation budget at the size of the input's witness and subtracts a cost for each signature check: 50 for secp256k1, 131 for secp521r1, and the signature size for SHRINCS. Its footnote (lines 425-427) says a check needs budget from elsewhere only if a signature is used by more than one check.

## The issue

The Test Vectors section (lines 301-313) lists eight kinds of required vector. None covers the budget: no spend with exactly zero budget left, none one unit short, none that reuses a signature for two checks, and none that mixes in an unknown key type (cost 0). My own arithmetic shows that when each signature is used once, its witness bytes exceed its cost by at least 2 (16 with secp256k1) for every defined key type, so for correctly sized signatures the budget can fail only through reuse, and the question asked is answered yes.

## Does it matter

No rule is shown wrong. The boundary is the one place the rule can fail, and an implementation that undercharged a key type, or started the budget without the annex or length bytes, could pass every required vector. Informational.

## What would fix it

Add to the required list: a spend ending with budget exactly zero, the same spend one byte short, one secp521r1 signature (key type 0x02 or 0x03) used by two checks with the key copied on the stack too, and an unknown key type among paying checks.

## Words I introduce

None.

## Evidence

`evidence/budget_surplus.py` with `evidence/budget_surplus.out`: surplus 16, 2, 16 for 0x01, 0x02, 0x03 and a minimum of 2, 16, 2, 16 for 0x40-0x43 over SHRINCS signature sizes 0 to 20,000 (4, 18, 4, 18 from 548 to 5,800). It is arithmetic from the text, not an execution of any pinned code. The subagent claude-opus-5-5 (independent disproof reviewer) tried to refute this; round one said narrower (a key-type mask error, a line range one short, and overclaims in the body), all corrected.
