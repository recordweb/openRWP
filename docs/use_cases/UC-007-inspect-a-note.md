# Use Case: Inspect a note

## Overview

**Use Case ID:** UC-007
**Use Case Name:** Inspect a note
**Primary Actor:** Author
**Goal:** The Author has seen the identity, the metadata, the Versions, the Proofs and the DID document of one of the Author's notes, so that the Author understands what a Record contains.
**Trigger:** The Author chooses to inspect a note in the list of the Author's notes.
**Status:** Approved
**Requirements:** [FR-008, FR-009, C-011](../requirements.md)

## Preconditions

- The Author has a session (UC-003).
- The Author owns at least one note (UC-004).

## Main Success Scenario

1. The Author chooses to inspect a note in the list of the Author's notes (UC-005 BR-001, BR-006).
2. The system retrieves the DID document and the Record of the note from the Resolver and the Custodian (BR-001).
3. The system shows the identity of the note: its DID, title, state, owner and Schema (BR-002).
4. The system shows the metadata of the note and the list of its Versions (BR-002, BR-003).
5. The system shows the Proof of every finalised Version and the DID document with its history (BR-004).
6. The Author opens a Version from the list.
7. The system shows the title, the text, the state and the Proof of this Version, read only (BR-003).
8. The Author repeats steps 6 and 7 for other Versions, switches to the raw view (BR-005), or leaves.

## Alternative Flows

### A1: Note has no Version

**Trigger:** The system finds that the Custodian holds no Record for the note yet, because its DID is reserved (step 2)
**Flow:**

1. The system shows the DID, the state "no text", the owner and the DID document with its history, and informs the Author that the note has no Version yet (BR-002).
2. Use case ends.

### A2: Data cannot be retrieved

**Trigger:** The system finds that the DID document or the Record cannot be retrieved (step 2)
**Flow:**

1. The system informs the Author which part cannot be retrieved.
2. Use case ends.

### A3: Author opens a draft

**Trigger:** The Author opens a Version that is a draft (step 6)
**Flow:**

1. The system marks the Version as a draft that may change and offers no link to it (BR-003).
2. Use case continues at step 7.

## Postconditions

### Success Postconditions

- The Author has seen the identity, the metadata, the Versions, the Proofs and the DID document of the note, as far as they exist.
- No Record, Version or DID document was changed.

### Failure Postconditions

- No Record, Version or DID document was changed.

## Business Rules

### BR-001: Source of the data

The system shows the data as the Resolver and the Custodian deliver them to any reader who knows the DID (C-011). It shows no data that only the editor holds.

### BR-002: Identity and metadata

The identity shows the DID, the title, the owner, the DID of the Schema and the state: no text, draft, finalised, or finalised with a newer draft. The metadata shows the core metadata of the Record as stored. For a note without Version there is no Record and therefore no title, Schema or metadata. The DID, the owner and the DID document are shown.

### BR-003: Versions

The list shows the Versions from the oldest to the newest. For each Version it shows the state, the time of creation, the time of last change, the hash, the reason for the change and the hash of the predecessor. A finalised Version has a DID with its hash that the Author can copy as a link to exactly this Version. A draft is marked as a draft that may change and has no link, because only a finalised Version can be the target of such a link. A Version can only be viewed. It cannot be continued or restored (C-015).

### BR-004: Proof and DID document

For a finalised Version the system shows the fields of its Proof. For the DID document it shows the current version and the list of all earlier versions with time and hash. The system does not check hashes or signatures. OpenRWP has no verifier. The Finder shows how a DID is resolved (UC-013).

### BR-005: Raw view

For the Record, for each Version and for the DID document the Author can switch to the unchanged JSON as delivered.

### BR-006: Own notes

The Author inspects only notes that the Author owns. Other Records are retrieved with UC-011 and UC-012.
