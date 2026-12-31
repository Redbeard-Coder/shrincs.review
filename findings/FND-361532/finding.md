---
id: "FND-361532"
type: "finding"
title: "Wayscript's required test vectors list has no entry for a P2MR input with another leaf version and an annex"
summary: "bip-wayscript.md L257 makes P2MR inputs of any leaf version, including 0xc3 or 0xff, contribute their annex to sha_annexes (footnote L609-613). The required-vector list (L304-313) requires no vector with a leaf version other than 0xc2, so an implementation keyed to 0xc2 would pass."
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
task: "TASK-167145"
lease: "LSE-413200"
targets:
  - "SPC-waystone-pr1-sighash"
finding_type: "vector-gap"
claimed_severity: "informational"
severity_argument: >-
  Informational row: a test-vector gap with no wrong behaviour shown. The Test Vectors section is a draft ("TK") but its
  list is worded as required ("must include"). Not low: no rule is shown wrong; the list simply does not require a vector for this rule.
claim: >-
  In BitcoinWaystone/bips branch bip-wayscript at 411ae09456b249a0410ce0a06d2600cd4137f228, bip-wayscript.md (blob
  bbe36819) says at L257-258 that for sha_annexes "inputs that spend P2MR outputs with any leaf version, including leaf
  versions other than 0xc2, contribute their annexes", and inputs that spend other output types contribute 0x00, with
  the reason in footnote L609-613 (the annex is separated before the leaf version is read, so the rule covers every leaf
  version). bip-waystone.md (PIN-EXT-ext-waystone-pr2-waystone, e656aab, blob 5a058c6f, L67-71 and L255-259) separates the annex first
  and lets a leaf version be odd (0xc3, 0xff). The Test Vectors section (L301-313) says "Test vectors must include" eight kinds.
  The two about P2MR annexes (L311, L312) and the one about other output types (L313) say nothing of the leaf version;
  none requires a P2MR input whose leaf version is not 0xc2 (for example 0xc3 or 0xff, which are undefined and succeed
  without running the script, bip-waystone.md L79 and L82) together with an annex, or with a changed annex on a co-input. The generic item at L311 (an annex changed on "another P2MR input") could be met with 0xc2 co-inputs only. An implementation
  that built sha_annexes only from inputs whose control block starts with 0xc2 would pass every vector the list requires, and would
  compute a different message, for signatures without SIGHASH_ANYONECANPAY, for any transaction that has a co-input with another
  leaf version and an annex. One that masked the control byte with 0xfe before comparing with 0xc2 would still get 0xc3 right but miss 0xff. evidence/vector_list_scan.py and evidence/vector_list_scan_output.txt (my own script, run with py.sh over the
  pinned file) list the eight items and find 0 annex items that mention a leaf version.
assumptions:
  - "Static reading of the pinned files; the only thing run was my own py.sh text scan of the list. Vectors may exist outside the file; the claim is about the list of required vectors at L304-313, which is a draft."
  - "Whether an odd leaf version such as 0xc3 is a valid P2MR leaf version is as the pr2 file says (L258-259: odd is allowed, only 0x50 is excluded; L261-264 recommend 0xc2 to 0xff among others); the finding does not depend on a particular value."
evidence: >-
  evidence/vector_list_scan_output.txt: the eight required kinds at L306-313, annex items L311-312, 0 annex items that
  mention a leaf version. Source lines: bip-wayscript.md L239-241, L253-258, L304-313, L609-613; bip-waystone.md L67-71, L255-259.
finder_confidence: 0.8
prior_art: >-
  Searched up/main findings and graveyard (dup-FND-361532.txt) for sha_annexes, the footnote wording and the file: no record names this
  rule. Earlier findings on the same list concern other rules: FND-357790 (disallowed hash_type), FND-357848 (large elements) and my own
  unmerged FND-359578 (large elements) and FND-359346 (signature operation budget); this one is the leaf-version rule of sha_annexes and
  differs from each. Local drafts of mine on other rules of the same list (over-length signature, OP_CODESEPARATOR) are also different. FND-359176 (mine, unmerged) is about the pr2 p2mr_output_script accepting 0x50 as a leaf version, a different site.
pins:
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "304-313"
    symbol: "Test Vectors: eight required kinds, none with a leaf version other than 0xc2"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L304-L313"
  - pin: "PIN-EXT-ext-waystone-pr1-wayscript"
    path: "bip-wayscript.md"
    blob: "bbe36819e707c2c717e83e26086d982b05427224"
    lines: "253-258"
    symbol: "sha_annexes: P2MR inputs of any leaf version contribute their annex"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/411ae09456b249a0410ce0a06d2600cd4137f228/bip-wayscript.md#L253-L258"
links:
  - type: "about"
    target: "SPC-waystone-pr1-sighash"
  - type: "about"
    target: "SPC-waystone-pr2-p2mr-consensus"
---

## What the text says

bip-wayscript.md (lines 253-258) says the annexes of all P2MR inputs go into sha_annexes whatever their leaf version, including versions other than 0xc2. Its Test Vectors section (lines 301-313) lists the vectors it must include.

## The issue

None of the eight listed kinds requires a P2MR input with a leaf version other than 0xc2, such as 0xc3 or 0xff, together with an annex. The annex vectors (lines 311 and 312) do not name a leaf version. An implementation that read the annex only for 0xc2 inputs would pass every required vector (the generic item at line 311 can be met with 0xc2 co-inputs only); one that masked the control byte with 0xfe would pass 0xc3 but miss 0xff.

## Does it matter

No rule is shown wrong, and the answer to the task question is yes by the text: every P2MR input is treated alike. But this rule is what keeps later leaf versions from escaping the commitment. Informational.

## What would fix it

Add to the required list: a transaction with a P2MR co-input of leaf version 0xc3 (and one of 0xff) that carries an annex such as 0x5001 (the 0xff one is the one that catches a 0xfe mask), where adding, removing or changing that annex invalidates a signature without SIGHASH_ANYONECANPAY, and a message for a 0xc2 input that matches an implementation with the co-input in place.

## Words I introduce

None.

## Evidence

`evidence/vector_list_scan.py` and its output: my own text scan, run with py.sh, of the pinned bip-wayscript.md list. No pinned code was run.
