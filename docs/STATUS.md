# Specification Status

**System:** OpenRWP
**Mode:** Brownfield
**Last updated:** 2026-12-14

## Profil und Sprache

| Punkt | Festlegung |
|---|---|
| Gesprächspartner (Rolle) | Author of scriba and RecordWeb (records management and standards) |
| Niveau | Profi |
| Gesprächssprache / Dokumentsprache | Deutsch / Englisch |
| Anrede | Du |
| Fachliche Abnahme | Project owner (alone) |
| Formale Prüfung | gleiche Person |
| scriba-Version | v1.1.0 |

## Artifacts

| Artifact | File | Status | Approved on |
|---|---|---|---|
| Vision | docs/vision.md | Approved | 2026-12-10 |
| Requirements | docs/requirements.md | Approved | 2026-12-10 (FR-001, C-016 to C-018 changed 2026-12-14; C-019 added 2026-12-14) |
| Entity model | docs/entity_model.md | Approved | 2026-12-10 (changed 2026-12-14, note metadata added 2026-12-14) |
| Use case diagram | docs/use_cases.puml, docs/use_cases.md | Approved | 2026-12-10 |
| Spec-Review | docs/spec-review.md | Draft | |

## Use cases

| ID | Name | Status | Approved on | Open points |
|---|---|---|---|---|
| UC-001 | Install OpenRWP | Approved | 2026-12-14 | |
| UC-002 | Register an Agent | Approved | 2026-12-14 | Name comparison ignores upper and lower case (accepted by approval) |
| UC-003 | Log in with an Agent DID | Approved | 2026-12-14 | |
| UC-004 | Write a note | Reviewed | | Known limits (BR-006): no local copy, two windows on one note, last save wins |
| UC-005 | Continue a note | Draft | | Starts with the list of the Author's notes |
| UC-006 | Finalise and sign a note | Draft | | |
| UC-007 | Inspect a note | Draft | | |
| UC-008 | Store a local document | Draft | | |
| UC-009 | Store a new version of a document | Draft | | |
| UC-010 | Restore a version of a document | Draft | | |
| UC-011 | Resolve a DID document | Draft | | |
| UC-012 | Retrieve a Record | Draft | | |
| UC-013 | Follow a DID through the registry network | Draft | | Key location is entered in the Finder (C-009) |

## Test cases

| ID | Name | Status | Chained UCs |
|---|---|---|---|

## Offene Mehrdeutigkeiten

| Punkt | Betrifft | Vor Umsetzung entscheiden? | Entscheid |
|---|---|---|---|
| Branch `editor` exists in the repository; it holds a skeleton of a browser editor and a backend for RWP 0.0.12 (folders `editor` and `backend-editor`); its relation to the Note Producer is not decided | Rebuild | Yes | open |
| Pinned Root Schema versions (RWP 0.1.0, Annex A) change when RWP 1.0 is adopted | C-006 | No | accepted, to be re-pinned then |
| Old change list (docs/archive/aenderungsliste.md) is archived without review; many findings may be obsolete in RWP 0.1.0 | RWP | No | owner reviews it during the Spec-Review |
| Hash notation: no prefix inside a DID, prefix `sha256:` in fields. The legacy code used bare hashes everywhere | Rebuild | Yes | decided in the Entity model |
| Deploy action is paused (manual start only) until the rebuild is deployable | Operations | No | decided |
| `recordFinder` repository is archived only after everything runs in OpenRWP | Operations | No | decided |
| Who signs the first Version of an AgentRecord whose owner is the Administrator Agent, and how the new key proves possession (mechanism, not part of the use cases) | UC-001, UC-002 | Yes | open |
| The public address is fixed in the DID documents (record endpoint); changing the address later is not specified | UC-001 | No | open |
| The key is held in the browser or a file (C-010); loss of the key cannot be recovered (key rotation and recovery are out of scope) | UC-002, UC-003 | No | accepted |
| The editor keeps no local copy; two windows on one note are not detected, the last save wins; an unsaved text is lost when the page is left | UC-004 | No | accepted |

## Change log / open decisions

- 2026-12-10, decision: One use case set for OpenRWP. Actors: Implementer, Administrator, Author, Consumer. Components (Desktop Producer, Note Producer, Custodian, Resolver, Finder, Agent Manager) are described as one closed system.
- 2026-12-10, decision: Note Producer finalises and signs. Desktop Producer keeps ODT files as drafts.
- 2026-12-10, decision: Login with Agent DID without password, one mechanism for both Producers.
- 2026-12-10, decision: Versions form a simple chain, no branches and no merges (C-015).
- 2026-12-10, decision: Capability links and the Android client are not part of this specification.
- 2026-12-10, decision: 13 use cases instead of the 4 to 8 guideline, because six components form one set.
- 2026-12-10, decision: Legacy German documents are moved to docs/archive.
- 2026-12-10, decision: Requirements C-014 and C-015 were added after the approval of the requirements and approved by the owner.
- 2026-12-10, decision: Until the use case files exist, the checker messages for missing use case files and unrealised requirements are accepted (docs/spec-check-ignore.txt). Remove these two lines with the last use case.
- 2026-12-14, decision: Installation is one command on the host terminal after the deployment action has started the components. It shows the reverse-proxy section and changes nothing outside OpenRWP (C-017). One host carries one installation (C-018).
- 2026-12-14, decision: An abort or failure of the installation or of the registration of an Agent removes everything that was created. The installation fails as a whole and starts again from the beginning.
- 2026-12-14, decision: The key of an Agent is shown once on registration and never stored by the system. The Administrator confirms that it is saved. No file with the key remains on the host.
- 2026-12-14, decision: The Root Schemas are retrieved from recordweb.org at installation and accepted only in the pinned versions (C-016).
- 2026-12-14, decision: The Administrator Agent is the owner of every AgentRecord and of both Schemas. Every registered Agent has the type person and is an Author. Agent names are unique.
- 2026-12-14, decision: Login without a lock after failed attempts. The short validity of the challenge is enough (C-014). The message for a failed login names no reason. No logout; the session ends after the duration in C-014.
- 2026-12-14, decision: FR-001 extended by the public address. Constraints C-016, C-017 and C-018 added. The Entity model has the new entity Session and the attribute publicAddress.
- 2026-12-14, decision: The check of the installation through the registry network was dropped because C-002 excludes the verification of the Namespace registration. The installation checks the Resolver locally.
- 2026-12-14, decision (UC-004): A note exists as a Record without Version as soon as the Author chooses to create it. The first draft arises with the first autosave.
- 2026-12-14, decision (UC-004): No Save button. The Note Producer saves 3 seconds after the last input and at the latest 3 seconds after the first unsaved change, one save at a time, nothing if the text is unchanged. It saves when the page is left; it keeps no local copy.
- 2026-12-14, decision (UC-004): A draft is one Version that is replaced on every save (RWP 6.7.1: a draft may change). A new draft Version arises only after a finalisation.
- 2026-12-14, decision (UC-004): Hashes of drafts are calculated as RWP 0.1.0 requires (contentHash, versionHash, recordHash). No relaxation for drafts; the practice shows whether the mechanism works.
- 2026-12-14, decision (UC-004): The title is metadata of the note (extension entry in the note Schema), follows the first line until the Author changes it, and is not covered by a Proof. The note has no further optional fields.
- 2026-12-14, decision (UC-004): A note has at most 10,000 characters (C-019); the editor shows the number and the maximum.
- 2026-12-14, decision (UC-004): 5 minutes before the end of the session the editor shows a notice with a link to log in again. The session is not extended; C-014 and UC-003 stay unchanged.
- 2026-12-14, decision (UC-005): The use case starts with the list of the Author's notes.

## Next session

UC-004 is drafted on branch spec/uc-004-007 (draft pull request). UC-005 (with the list of the Author's notes), UC-006 and UC-007 follow in the same chat, then the pull request leaves the draft state. Check for UC-006: the DID document version that sets currentVersionHash needs a Proof by a key in capabilityInvocation of the owner (RWP 3.5); check whether the AgentRecords of UC-002 contain it. Planned split afterwards: part 4 UC-008 to UC-010, part 5 UC-011 to UC-013, part 6 test cases and review.
