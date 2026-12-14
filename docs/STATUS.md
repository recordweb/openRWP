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
| Vision | docs/vision.md | Approved | 2026-12-10 (documents of any of four formats instead of ODT only, changed 2026-12-14) |
| Requirements | docs/requirements.md | Approved | 2026-12-10 (changed 2026-12-14: FR-001, FR-007, FR-010, FR-011, FR-015, C-007, C-009, C-016 to C-021) |
| Entity model | docs/entity_model.md | Approved | 2026-12-10 (changed 2026-12-14) |
| Use case diagram | docs/use_cases.puml, docs/use_cases.md | Approved | 2026-12-10 |
| Test cases | docs/test_cases/ | Draft | |
| Spec-Review | docs/spec-review.md | Draft | |

## Use cases

| ID | Name | Status | Approved on | Open points |
|---|---|---|---|---|
| UC-001 | Install OpenRWP | Approved | 2026-12-14 | Registry peer address added with UC-013; hash of the first DID document version of the Administrator Agent is not shown yet (see below) |
| UC-002 | Register an Agent | Approved | 2026-12-14 | Name comparison ignores upper and lower case (accepted by approval); signing of the AgentRecord by the Administrator not stated (see below) |
| UC-003 | Log in with an Agent DID | Approved | 2026-12-14 | |
| UC-004 | Write a note | Approved | 2026-12-14 | Known limits (BR-006): no local copy, two windows on one note, last save wins |
| UC-005 | Continue a note | Approved | 2026-12-14 | Drafts can be read by anyone who knows the DID (BR-006, accepted) |
| UC-006 | Finalise and sign a note | Approved | 2026-12-14 | |
| UC-007 | Inspect a note | Approved | 2026-12-14 | |
| UC-008 | Store a local document | Approved | 2026-12-14 | Content can be read by anyone who knows the DID (BR-005, accepted) |
| UC-009 | Store a new version of a document | Approved | 2026-12-14 | |
| UC-010 | Restore a version of a document | Approved | 2026-12-14 | |
| UC-011 | Resolve a DID document | Approved | 2026-12-14 | Corrected: the option versionHash is the hash of a DID document version |
| UC-012 | Retrieve a Record | Approved | 2026-12-14 | Drafts and documents can be read by anyone who knows the DID (BR-002, accepted) |
| UC-013 | Follow a DID through the registry network | Approved | 2026-12-14 | The Fabric identity is set in a file on the server (BR-001, accepted); corrected: a hash segment in the DID is marked in the list and chooses no DID document version |

## Test cases

| ID | Name | Status | Chained UCs |
|---|---|---|---|
| TC-001 | From installation to the first finalised note | Draft | UC-001, UC-003, UC-002, UC-004, UC-006, UC-007, UC-011, UC-012, UC-013 |
| TC-002 | Installation fails or is aborted and leaves nothing | Draft | UC-001 |
| TC-003 | Register Agents and log in | Draft | UC-002, UC-003 |
| TC-004 | Note with a correction | Draft | UC-004, UC-005, UC-006, UC-007 |
| TC-005 | Document versions and restore | Draft | UC-008, UC-009, UC-010 |
| TC-006 | Consumer resolves and retrieves | Draft | UC-011, UC-012, UC-013 |

## Offene Mehrdeutigkeiten

| Punkt | Betrifft | Vor Umsetzung entscheiden? | Entscheid |
|---|---|---|---|
| Branch `editor` exists in the repository; it holds a skeleton of a browser editor, a backend (folders `editor`, `backend-editor`) and a folder `core` with Web Crypto primitives and record structures for RWP 0.0.12 | Rebuild | Yes | decided 2026-12-14: the code is written new. The branch is not taken over and stays as a reference only |
| Pinned Root Schema versions (RWP 0.1.0, Annex A) change when RWP 1.0 is adopted | C-006 | No | accepted, to be re-pinned then |
| Old change list (docs/archive/aenderungsliste.md) is archived without review; many findings may be obsolete in RWP 0.1.0 | RWP | No | owner reviews it after this Spec-Review |
| Hash notation: no prefix inside a DID, prefix `sha256:` in fields. The legacy code used bare hashes everywhere | Rebuild | Yes | decided in the Entity model |
| Deploy action is paused (manual start only) until the rebuild is deployable | Operations | No | decided |
| `recordFinder` repository is archived only after everything runs in OpenRWP | Operations | No | decided |
| Trust anchor of an organisation: the Administrator Agent signs the first version of its own DID document with its own key. The hash of this first version is the trust anchor. The organisation communicates it through other channels. OpenRWP keeps no central directory. The generic question is treated by the project owner in the RWC | UC-001, UC-002 | Yes | decided 2026-12-14 |
| The signature policy of the Root AgentRecord Schema (RWP Annex A) was not verified. If it is `owner`, the Administrator signs the Version of a new AgentRecord with the key of the Administrator Agent in the browser (C-010) and UC-002 must say so. The key of a new Agent signs the first version of its own DID document | UC-002 | Yes | open |
| UC-001 does not yet show the hash of the first DID document version of the Administrator Agent, which the organisation needs for the trust anchor | UC-001 | Yes | open |
| The public address is fixed in the DID documents (record endpoint); changing the address later is not specified | UC-001 | No | open |
| The key is held in the browser or a file (C-010); loss of the key cannot be recovered (key rotation and recovery are out of scope) | UC-002, UC-003 | No | accepted |
| The editor keeps no local copy; two windows on one note are not detected, the last save wins; an unsaved text is lost when the page is left | UC-004 | No | accepted |
| A draft is readable by anyone who knows the DID (C-011, RWP 6.8.4); OpenRWP has no access protection for drafts; this is explained in the documentation | UC-005 | No | accepted |
| RWP 6.1 calls every Version immutable, while RWP 6.7.1 lets a draft change | RWP | No | decided 2026-12-14: the project owner raises an issue at RWP, immutable applies only to finalised Versions. OpenRWP follows 6.7.1 |
| Resolver option versionHash: RWP has the hash of a DID document version (with prefix, 3.4, option in 3.7) and the hash of a Version of the Record (without prefix, in a DID, 4.6) | UC-011, UC-013 | No | decided 2026-12-14: the option is the hash of a DID document version with prefix. A hash segment in a DID chooses no DID document version |
| The content of a document is readable by anyone who knows the DID, like a draft of a note; this is explained in the documentation | UC-008 | No | accepted |
| The existing code (client-linux, backend) differs from the specification: login with device keys and DPoP instead of the Agent DID (UC-003), Records readable only after login instead of by anyone who knows the DID (C-011), capability links, bare hashes instead of `sha256:` in fields, any file type instead of four formats, namespaces and devices registered by the Administrator instead of installation and UC-002. The code is adapted in the rebuild. The behaviour of push, list, graph and pull stays | Rebuild | Yes | decided |
| The Finder (repository recordFinder) differs from the specification: it checks `did:rwp:` instead of the method rec, calls the production network `prod` instead of `production`, falls back to a mock resolver, refuses drafts (HTTP 403) and shows Record fields of an older RWP version (snapshotHash, payloadHash, signature). The code is adapted when the Finder moves into OpenRWP. The four steps, the choice of the Network and the peer and the raw responses stay | Rebuild | Yes | decided |
| The Fabric identity (certificate and key) of the Finder stays in a .env file and a mounted folder, as before. It is a prerequisite of the installation (UC-001). The registry peer and the Network are entered at installation and are the defaults of the Finder. The identity is protected only by the file permissions on the host | UC-001, UC-013 | No | accepted |
| The session limits are hard to test; TC-004 sets the clock of the test host | TC-004 | No | accepted |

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
- 2026-12-14, decision (UC-004): No Save button. The Note Producer saves after the last input and at the latest after the first unsaved change (times in C-021), one save at a time, nothing if the content is unchanged. It saves when the page is left; it keeps no local copy.
- 2026-12-14, decision (UC-004): A draft is one Version that is replaced on every save (RWP 6.7.1: a draft may change). A new draft Version arises only after a finalisation.
- 2026-12-14, decision (UC-004): Hashes of drafts are calculated as RWP 0.1.0 requires (contentHash, versionHash, recordHash). No relaxation for drafts; the practice shows whether the mechanism works.
- 2026-12-14, decision (UC-004): The content of a note is one JSON object with the fields title and text (C-007, Entity model: Note Content). The title is part of the Version and is covered by the Proof. It follows the first line of the text until the Author changes it. The note has no further optional fields.
- 2026-12-14, decision (UC-004): The limits of title and text are in C-019; the editor shows the number and the maximum of the text.
- 2026-12-14, decision (UC-004): The editor shows a notice before the end of the session (time in C-021) with a link to log in again. The session is not extended; C-014 and UC-003 stay unchanged.
- 2026-12-14, decision (UC-005): The use case starts with the list of the Author's notes (own notes, including notes without content, latest change first). FR-007 extended accordingly.
- 2026-12-14, decision (UC-005): The first save after a change of a finalised note creates the new draft. The system does not compare the draft with the finalised Version. The optional field "Reason for this change" does not block writing and is not covered by the Proof.
- 2026-12-14, decision (UC-006): The Author confirms once before finalising. An empty text and a text equal to the previous Version can be finalised. The finalised Version and the new DID document version are stored together or not at all. The system shows the DID of the note and the DID of the finalised Version.
- 2026-12-14, decision (UC-006): The key of an Agent is listed in verificationMethod, assertionMethod and capabilityInvocation of its DID document, because the Proof of the DID document version needs capabilityInvocation (RWP 3.5). Entity model: Signing Key. UC-002 stays unchanged.
- 2026-12-14, decision (UC-007): The inspection shows the data as the Resolver and the Custodian deliver them, with a raw view (JSON) of the Record, each Version and the DID document. No verification of hashes or signatures. Earlier Versions can only be viewed. The Author inspects only own notes.
- 2026-12-14, decision (UC-008 to UC-010): The Desktop Producer is the existing Linux client. Its behaviour stays: one flat folder, one file is one Record, the file name is the key. Store (push), list, graph and restore (pull) become the use cases. The Custodian is authoritative, the local list is a cache.
- 2026-12-14, decision (UC-008 to UC-010): Documents are files of the formats ODT, TXT, Markdown and PDF (C-007, FR-010, FR-011). They stay drafts, are not converted and have no Proof. Reason: no finalisation from the command line and no converter to PDF in the demo.
- 2026-12-14, decision (UC-009): Every storing creates a new draft Version of a document, and earlier drafts stay unchanged. This differs from notes, where saving replaces the draft. A file can be stored only if the Desktop Producer knows the latest Version; with a newer Version on the Custodian the Author restores first. No merging.
- 2026-12-14, decision (UC-010): Restoring writes a Version into the folder and changes nothing in the Record. The next storing adds a new Version after the latest Version. Before writing, the hashes of the retrieved Version are checked, as in the existing client. This check may be dropped if it proves too strict.
- 2026-12-14, decision: The capability links of the existing code are dropped. The Android client is not built. Documents are readable like notes by anyone who knows the DID (C-011); the existing backend is adapted.
- 2026-12-14, decision: The Desktop Producer uses the login of UC-003 with the Agent key from a file. It keeps the session in the home folder of the Author until it ends (C-014) and logs in again when needed. Device keys, DPoP and the registration of devices by the Administrator are dropped. The client uses the hash notation of RWP 0.1.0.
- 2026-12-14, decision (UC-011 to UC-013): The Finder of the repository recordFinder moves into OpenRWP with its behaviour: four steps, raw responses, choice of the Network and the peer. UC-013 is the Finder. UC-011 and UC-012 describe step 3 and step 4 as requests of a Consumer to the Resolver and the Custodian; UC-013 uses them.
- 2026-12-14, decision (UC-011): The Resolver supports the options versionHash and versionTime (RWP 3.7, FR-012). The Finder offers no resolver option. Corrected on 2026-12-14: an earlier version said that a DID with a version hash resolves that version; this is not so, see the entry on the version hash below.
- 2026-12-14, decision (UC-013): The Fabric identity stays in the configuration of the Finder (.env file and mounted folder). The Consumer does not enter a key location. FR-015 and C-009 changed accordingly. Reason: the existing code works this way, and a path entered in the browser would be a risk and more code.
- 2026-12-14, decision (UC-001, UC-013): The installer asks for the address of a registry peer in addition to the Network (FR-001, UC-001 step 1 and BR-001). The Network and the peer entered are the defaults of the Finder (C-009, Entity model: Installation). The installer does not check that the peer answers and does not ask for the Fabric identity; the identity is a precondition of the installation.
- 2026-12-14, decision (UC-013): The mock resolver is dropped, because it hides failures of the real Resolver. Drafts are shown as drafts, as everywhere in OpenRWP (C-011). The Finder checks no hash and no signature.
- 2026-12-14, decision: Vision changed: documents are ODT, TXT, Markdown or PDF files; the out-of-scope entry names documents in general.
- 2026-12-14, decision: The two temporary lines in docs/spec-check-ignore.txt are removed with the last use case.
- 2026-12-14, decision (Spec-Review): All 13 use cases are Approved. UC-001 (registry peer) and UC-011 to UC-013 are approved with the merge of pull request 5; UC-004 to UC-010 had the file status Reviewed and now carry Approved.
- 2026-12-14, decision (Spec-Review): A reserved DID (a note without content) stays in the list of the Note Producer, so that the Author can use it. Only the Consumer and the Finder get the answer "no Record yet" (UC-012 A1, UC-013 A6, UC-007 A1; RWP 3.8).
- 2026-12-14, decision (Spec-Review): Preconditions are not checked again in the flows. UC-006 A1, UC-009 A2 and the Namespace sentence of UC-011 BR-002 are removed. The earlier state came from the stepwise creation of the use cases.
- 2026-12-14, decision (Spec-Review): The links between use cases (UC-005 A2 and A3, UC-008 A2) are kept, because they follow the behaviour of the existing client.
- 2026-12-14, decision (Spec-Review): Values are written once. C-019 holds the limits of notes, the new C-021 holds the save and notice times, the length of the hash beginning and the timeout of the Finder. Use cases and the Entity model refer to them.
- 2026-12-14, decision (Spec-Review): Validation steps use the formula "validates that". UC-011 refers to RWP 3.7 and not to 3.6.
- 2026-12-14, decision (Test cases): Six journeys TC-001 to TC-006. The test data uses three invented, valid Namespaces and must be replaced by registered ones for a real run.
- 2026-12-14, decision (rebuild): The code is written new. The branch `editor` is not taken over and stays as a reference only.
- 2026-12-14, decision (trust anchor): The Administrator Agent of an installation is the root of that installation. It signs the first version of its own DID document with its own key. The hash of this first version is the trust anchor (RWP 3.5, 20.3). The organisation communicates it through other channels. OpenRWP keeps no central directory. The use cases do not yet show this hash (open point above).
- 2026-12-14, decision (version hash): The resolver option versionHash is the hash of a DID document version with the prefix `sha256:` (RWP 3.4, 3.7). A hash segment in a DID has no prefix, names a Version of the Record (RWP 4.6) and chooses no DID document version. The Finder sends the DID as entered, sends no option and marks the Version with this hash in its list. Changed in UC-011 BR-001 and BR-003, UC-013 BR-004 and BR-005, TC-006.
- 2026-12-14, decision (RWP): The project owner raises an issue at RWP: the word immutable of RWP 6.1 applies only to finalised Versions. OpenRWP follows RWP 6.7.1: a draft may change.

## Next session

The specification set is complete. Before the rebuild starts, two points must be decided: whether the signature policy of the Root AgentRecord Schema is `owner` (and UC-002 then states that the Administrator signs the AgentRecord), and whether UC-001 shows the hash of the first DID document version of the Administrator Agent. The rebuild starts new and is planned in separate chats per component (Custodian, Resolver, Note Producer, Desktop Producer, Finder, installation). After the rebuild works, the repository `recordFinder` is archived and the deploy action is switched on again.
