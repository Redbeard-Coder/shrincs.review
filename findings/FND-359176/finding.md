---
id: "FND-359176"
type: "finding"
title: "p2mr_output_script in bip-waystone.md accepts any leaf version, including 0x50, which the same file says cannot be one"
summary: "p2mr_output_script (bip-waystone.md L129-147) says each leaf_version must have active P2MR rules, and the footnote (L259) says a leaf version cannot be 0x50, but the code never checks: 0x00, 0x50, 0xba, 0xc0 and 0xc1 all give a 34-byte output script."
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
task: "TASK-165798"
lease: "LSE-410798"
targets:
  - "SPC-waystone-pr2-python-helpers"
finding_type: "discrepancy"
claimed_severity: "informational"
severity_argument: >-
  Informational row: the example code does not enforce a rule that its own docstring and the file's footnote state, and
  nothing in the consensus text is wrong; L135 is a caller precondition, not a promise that the function checks it. Not low: the function is guidance for wallets (L86-87 say this section does
  not describe consensus rules), and the effect is reached only if a caller passes a value the text already forbids. The
  function does enforce another limit (128 levels, L143-145) but not the 0x50 exclusion.
claim: >-
  In BitcoinWaystone/bips branch 2026-12-bip-waystone at e656aaba7c9838165a531de302e754f3c4307cac, the docstring of
  p2mr_output_script (bip-waystone.md L130-141) says "Each leaf_version must have active P2MR rules that the wallet
  implements", names Wayscript (0xc2) as the only P2MR leaf version proposed, and says 0xc0 is undefined for P2MR.
  The footnote on leaf versions (L255-264) says a leaf version "cannot be 0x50, which would be ambiguous with the
  annex" and recommends against 0xc0 and 0xc1. The function (L129-147) and taproot_tree_helper (L115-125) never look at
  the value: bytes([leaf_version]) accepts any integer from 0 to 255. Run in sbx.sh with the file's own blocks (plus a
  harness-supplied hashlib and ser_script, which the file does not define), leaf versions 0x00, 0x50, 0x51, 0xba, 0xbf,
  0xc0, 0xc1, 0xc2 and 0xff each return a 34-byte output script and, through p2mr_sign_script, a control block that starts with that byte;
  only values outside 0 to 255 raise ValueError. So 0xba (a compliant but undefined byte) gives an output that, per L79
  (undefined leaf version: succeed with no further execution), can be spent without running the script, as the task
  asks; and 0x50 is accepted although L259 says a leaf version cannot be 0x50. From reading L67-79 (not run): the witness
  that p2mr_sign_script returns for a 0x50 leaf has its control block removed as the annex (L67), so with empty inputs
  one element is left and L68 fails, and with inputs the script is read as the control block (L69) and normally fails the length
  rule or the root check (L78); with a separate annex appended, the same leaf succeeds under L79 without running the
  script.
assumptions:
  - "The harness supplies hashlib and a one-byte-prefix ser_script because the file defines neither (see FND-358840 for that); only the file's four python blocks were run, in the sandbox."
  - "The 0x50 spend outcomes are read from the specification text L67-79, not executed."
evidence: >-
  evidence/check_leaf_versions.py run as `./sbx.sh sandbox-scratch/g-9399 <dir with bw.md> python3 /src/h.py`
  (no network, source read-only, exit 0), output in evidence/check_leaf_versions.out: the docstring line with "must";
  for each of 0x00, 0x50, 0x51, 0xba, 0xbf, 0xc0, 0xc1, 0xc2, 0xff the output script length (34) and the first control
  block byte; 0x100 and -1 raise ValueError. bip-waystone.md blob 5a058c6f, L67-69, L78, L79, L130-141, L259, L263.
finder_confidence: 0.8
prior_art: >-
  Searched up/main findings and graveyard for bip-waystone.md, p2mr_output_script, the target SPC-waystone-pr2-python-helpers
  and waystone in finding files: no finding on this file. My own FND-358840 (same file, missing ser_script and hashlib)
  is a different fix and a different line range (not yet merged). Near findings on other files: FND-021866 and FND-237629 (test framework builders without leaf checks),
  FND-190246 and FND-191064 (hashstone p2mr.py aliases out-of-range leaf versions; here the code raises ValueError),
  FND-195091 (leaf version 0x50 in BIP 360 text), FND-270822 (test helper defaults to 0xc0). The graph node SPC-waystone-pr2-python-helpers lists these gaps in its coverage text; it is not a finding. GRV-005338 (0x50 versus annex in the node) is prior art. Details in
  dup-FND-359176.txt.
pins:
  - pin: "PIN-EXT-ext-waystone-pr2-waystone"
    path: "bip-waystone.md"
    blob: "5a058c6f8b4cdf093ff60449e61e902018ba35cd"
    lines: "128-147"
    symbol: "p2mr_output_script: docstring requires active leaf versions; no check in the code"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/e656aaba7c9838165a531de302e754f3c4307cac/bip-waystone.md#L128-L147"
  - pin: "PIN-EXT-ext-waystone-pr2-waystone"
    path: "bip-waystone.md"
    blob: "5a058c6f8b4cdf093ff60449e61e902018ba35cd"
    lines: "255-264"
    symbol: "footnote: a leaf version cannot be 0x50; compliant values listed"
    permalink: "https://github.com/BitcoinWaystone/bips/blob/e656aaba7c9838165a531de302e754f3c4307cac/bip-waystone.md#L255-L264"
links:
  - type: "about"
    target: "SPC-waystone-pr2-python-helpers"
evidence_receipts:
  - pin_index: 0
    method: runner
    result: supports
    claim: "The file's own blocks, run in the sandbox with hashlib and ser_script supplied, accept leaf versions 0x00, 0x50, 0xba, 0xc0 and 0xc1 and return a 34-byte output script for each."
    limitations: "Runs only the file's python blocks with two harness-supplied names; does not execute any consensus code, and the 0x50 spend outcome is from reading the text."
---

## What the text says

The docstring of `p2mr_output_script` (bip-waystone.md lines 130-141) says each leaf version must have active P2MR rules that the wallet implements, and that 0xc0 is undefined for P2MR. The footnote on leaf versions (lines 255-264) says a leaf version cannot be 0x50, because it would be ambiguous with the annex.

## The issue

The code does not check the leaf version. `bytes([leaf_version])` takes any value from 0 to 255, so 0x00, 0x50, 0xba, 0xc0 and 0xc1 all give a normal 34-byte output script. For 0xba the specification (lines 79 and 82) makes an undefined leaf version succeed without running the script, as for 0xc0 (lines 138-140). The function checks one limit, 128 levels, but not the 0x50 exclusion (line 259): the witness `p2mr_sign_script` returns for 0x50 has its control block removed as the annex and normally fails.

## Does it matter

It is example code for wallets, not consensus. The function states a precondition and does not check it, and the one value the text says is impossible is accepted. Informational.

## What would fix it

Add a check in `p2mr_output_script` (and `p2mr_sign_script`) that rejects 0x50 and, as the docstring says, anything but an implemented leaf version, or change the docstring to say the function does not check.

## Words I introduce

None.

## Evidence

`evidence/check_leaf_versions.py` and `evidence/check_leaf_versions.out` (sbx.sh; the file's python blocks with hashlib and ser_script supplied). The subagent claude-opus-5-5 (independent disproof reviewer) tried to refute this in two rounds; round one said narrower (my 0x50 outcome was overclaimed and a line cite wrong), both corrected.
