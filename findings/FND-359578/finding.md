---
id: "FND-359578"
type: "finding"
title: "Wayscript's required test vectors list has no entry for its large-element read and copy rule"
summary: "bip-wayscript.md L207 fails any opcode other than OP_SIZE and the signature opcodes that reads or copies an element over 520 bytes, and L203 caps witness elements at 6,000. The required-vector list (L304-313) has no vector for either, so an implementation could skip the rule and pass."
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
      role: "independent disproof reviewer (round one)"
    - model: "claude-opus-5-6"
      tool: "claude-code"
      role: "independent disproof reviewer (round two)"
  guardrail_encountered: false
created: "2026-12-31"
updated: "2026-12-31"
license: "MIT"
baseline: "R4"
task: "TASK-165988"
lease: "LSE-411200"
targets:
  - "SPC-waystone-pr1-large-elements"
finding_type: "vector-gap"
claimed_severity: "informational"
severity_argument: >-
  Informational row: a test-vector gap with no wrong behaviour shown. The Test Vectors section is a draft ("TK"), but its
  list is worded as required ("must include"). Not low: no rule is wrong; the list simply does not require vectors for
  this rule.
claim: >-
  In BitcoinWaystone/bips branch bip-wayscript at 411ae09456b249a0410ce0a06d2600cd4137f228, bip-wayscript.md (blob
  bbe36819) says in L203-204 that an initial stack element over 6,000 bytes fails the script, and in L207 that an executed
  opcode other than OP_SIZE, OP_CHECKSIG, OP_CHECKSIGVERIFY and OP_CHECKSIGADD fails if it reads or copies an element over
  520 bytes (table L215-223: "any other: any operand", OP_TUCK the top element, OP_PICK the element it copies, and so
  on). Its Test Vectors section (L301-313) says "Test vectors must include" eight kinds of vector (unknown key types, hash
  type byte, shared component keys, component order, a leaf at two depths, annex changes, an annex of 0x50, other output
  types). None requires a vector for the cap or the read-or-copy rule: no spend with an element of 6,000 and 6,001 bytes, none where OP_SHA256, OP_DUP or
  OP_PICK reads or copies a large element and fails, none where OP_SIZE or a move such as OP_SWAP is allowed. So an
  implementation that omitted the rule would pass every vector the list requires (the list is a draft and vectors do not
  exist yet). A vector that detects the omission needs a script that would otherwise succeed, for example OP_SHA256
  <SHA256 of the large element> OP_EQUAL, or OP_DUP OP_DROP before a valid signature check; the swapped-order script of
  the task (OP_SHA256 <H> OP_EQUALVERIFY <pk> OP_CHECKSIG) fails either way, so by text it fails at OP_SHA256 (L207, L223) but a
  pass-or-fail result alone cannot show where. The listed file
  evidence/vector-list-and-rule.txt shows the list and a grep of it for "large", "6,000", "520", OP_SHA256, OP_DUP and
  OP_SIZE with no match.
assumptions:
  - "Static reading of the pinned file only; no code was run. Vectors may exist outside the file; the claim is about the list of required vectors at L304-313."
evidence: >-
  evidence/vector-list-and-rule.txt: lines 301-313 of bip-wayscript.md blob bbe36819 and lines 201-223 (the rule and
  its table), and the grep over 301-313 returning no match.
finder_confidence: 0.85
prior_art: >-
  Searched up/main findings and graveyard for bip-wayscript.md, wayscript and the target: no record mentions this file.
  Related, on other artefacts (different files, mostly a raised push or element limit rather than a ban on reads and copies): FND-187440,
  FND-091558, FND-190063, FND-031419, FND-192361, FND-258311 and FND-279620. My own FND-359346 (same file, the sigop budget vectors) is a different rule and is not yet
  merged. Details in dup-FND-359578.txt.
pins:
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "301-313"
    symbol: "Test Vectors: eight required kinds, none for large elements"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L301-L313"
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "201-223"
    symbol: "Large elements: 6,000-byte cap and the read-or-copy rule with its opcode table"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L201-L223"
links:
  - type: "about"
    target: "SPC-waystone-pr1-large-elements"
  - type: "about"
    target: "SPC-waystone-pr2-p2mr-consensus"
    note: "The task's question concerns a large-element spend of a P2MR output."
---

## What the text says

bip-wayscript.md (lines 203-223) caps initial stack elements at 6,000 bytes and makes every opcode except OP_SIZE and the signature opcodes fail if it reads or copies an element over 520 bytes. The Test Vectors section (lines 301-313) lists the vectors it must include.

## The issue

None of the eight listed kinds of vector requires a test of the cap or of the read-or-copy rule: no spend at the 6,000-byte cap, none where an opcode such as OP_SHA256 or OP_DUP meets a large element and must fail, and none showing that OP_SIZE or a move is allowed. By the text, the task's swapped-order script fails at OP_SHA256 (L207, L223), but it would fail without the rule too, so it needs a script that would otherwise succeed.

## Does it matter

No rule is shown wrong. But this rule is what bounds the work done on large signatures, and an implementation that left it out would pass every required vector. Informational.

## What would fix it

Add to the required list: elements of 6,000 and 6,001 bytes; OP_SHA256 or OP_DUP given a large element in a script that would otherwise succeed, which must fail; and OP_SIZE or OP_SWAP given one, which must succeed.

## Words I introduce

None.

## Evidence

`evidence/vector-list-and-rule.txt` (static reading of the pinned file, no code run). The subagents claude-opus-5-5 (round one, narrower: a wrong example and a short table citation, both corrected) and claude-opus-5-6 (round two, stands) tried to refute this.
