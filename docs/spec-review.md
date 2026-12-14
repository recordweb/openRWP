# Spec Review

**Date:** 2026-12-14
**scriba version:** v1.1.0
**Reviewed state:** `main` after PR 5 (all 13 use cases) plus the changes of the pull request `spec/tests-review`
**Status:** Draft (approved by the project owner with the merge of this pull request)

## Deterministic part

`tools/spec_check.py` runs as GitHub Action on every pull request. The run on pull request 5, which holds all 13 use cases and no accepted messages in `docs/spec-check-ignore.txt`, ended with success, so without errors. The run on this pull request is shown in its checks. The text of warnings was not available in this review. The rules of playbook section 11 were therefore also checked by hand:

| Rule | Result |
|---|---|
| Every FR is realised by at least one use case | Met. FR-001 to FR-015 are named in the Requirements line of at least one use case |
| Every use case in the diagram has a file and the reverse | Met. 13 use cases, 13 files |
| Names are identical in the diagram, the file name and the title | Met |
| All references resolve (requirements, use cases, business rules) | Met |
| Status is valid | Met. All 13 use cases are Approved after this pull request |
| Steps are numbered without gaps, 3 to 9 per main scenario | Met. The longest main scenario has 8 steps (UC-001, UC-004, UC-005, UC-007, UC-010) |
| Every flow has a step anchor and an explicit end | Met |
| Every validation has exactly one flow | Met. Validation steps now use the formula "validates that" (see finding 5) |
| Success and Failure postconditions are not empty | Met |
| Every business rule is defined and cited | Met after this pull request. UC-005 BR-006 was not cited and is cited in step 4 |
| Values are written once | Met after this pull request (finding 7) |

## Advisory part

The findings do not block. Status: Fixed in this pull request, Accepted by the owner, or Open.

| # | Finding | Status |
|---|---|---|
| 1 | Files said Reviewed while STATUS.md said Approved for UC-004 to UC-010. UC-001 (registry peer) and UC-011 to UC-013 are approved by the merge of pull request 5 | Fixed. All files are Approved |
| 2 | A reserved DID (a note without content) has a DID document but no Record. The record endpoint of such a DID answers that there is no Record yet (RWP 3.8). UC-012 A1 described an empty Record instead. UC-007 and UC-013 did not cover the case | Fixed in UC-012 A1, UC-007 A1, UC-013 A6, UC-011 BR-004, the Entity model and UC-004 BR-001. A note without content stays in the list of the Note Producer (UC-005 BR-001), so that the Author can still use it. The answer without Record concerns only the Consumer and the Finder |
| 3 | UC-011 cited RWP 3.6 for the resolver options. The chapter is 3.7 | Fixed |
| 4 | Preconditions were checked again in the flows: UC-006 A1 (note has no draft), UC-009 A2 (file not stored yet), UC-011 BR-002 (Namespace of the installation) | Fixed. The flows were removed and the others renumbered. Reason for the earlier state: the use cases were written in steps |
| 5 | Validation steps said "checks" instead of "validates that" in UC-004, UC-006, UC-008 to UC-011 and UC-013 | Fixed. UC-013 step 2 keeps one sentence for the validation and the Namespace, so that the numbers of the resolution steps stay visible |
| 6 | UC-005 step 6 was an if-sentence. UC-005 A2 and A3, UC-008 A2 and UC-009 A2 start or continue another use case (include-like) | UC-005 step 6 Fixed. UC-005 A2, UC-005 A3 and UC-008 A2 Accepted, because they follow the behaviour of the existing client. UC-009 A2 was removed with finding 4 |
| 7 | Values were written more than once or only in use cases: 500 and 10,000 characters (UC-004, UC-006, Entity model), 3 seconds, 5 minutes, 8 characters, 4 seconds, "about 18 MB" | Fixed. C-019 holds the limits of notes, the new C-021 holds the times and the length of the hash beginning. The other places refer to them. The derived size in UC-008 BR-001 was removed |
| 8 | The format of the resolver option versionHash is not fixed by RWP (the DID has no prefix, the fields have `sha256:`). UC-011 BR-001 uses the prefix as in the fields | Open, not needed before implementation. To be decided when the Resolver is built and to be raised with the RWP editor |
| 9 | RWP 6.1 calls every Version immutable, while RWP 6.7.1 lets a draft change | Open, concerns RWP and not OpenRWP. OpenRWP follows 6.7.1 for drafts |
| 10 | Words such as hash, JSON, chaincode and ResolveNamespace appear in business rules. The playbook lists some of them as mechanism words | Accepted. They name what the Author or the Consumer sees (hashes, raw responses, the registry function that the Finder displays) |
| 11 | The session limits (8 hours, notice before the end) are hard to test | Accepted. TC-004 steps 12 and 13 set the clock of the test host |
| 12 | The test data uses three invented but valid Namespaces. A real run needs registered Namespaces (C-002) | Accepted. The tester replaces the values and keeps the structure |
| 13 | UC-010 precondition: "or the Author knows its name and the Record is in the list of the Desktop Producer" is loose | Accepted. Not needed for the tests |

## Coverage of the non-functional requirements

- NFR-001 is measured in TC-001 (time from the first command to the login).
- NFR-002 is checked in TC-001 step 14 against the test vectors of RWP 0.1.0, Annex B.
- NFR-003 is checked in TC-001 and TC-006 (expected end states).

## Points that must be decided before implementation

- The branch `editor` (browser editor skeleton and backend for RWP 0.0.12): relation to the Note Producer is not decided.
- Who signs the first Version of an AgentRecord whose owner is the Administrator Agent, and how the new key proves possession.

Both points are also in `docs/STATUS.md`.
