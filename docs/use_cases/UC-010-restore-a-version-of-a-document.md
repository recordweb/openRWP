# Use Case: Restore a version of a document

## Overview

**Use Case ID:** UC-010
**Use Case Name:** Restore a version of a document
**Primary Actor:** Author
**Goal:** The Author has written a Version of a document into the document folder, so that the Author can work with this state again.
**Trigger:** The Author chooses to restore a stored document.
**Status:** Approved
**Requirements:** [FR-011, C-007, C-010, C-011, C-015, C-020, C-021](../requirements.md)

## Preconditions

- The Author has a session in the Desktop Producer (UC-003).
- The file was stored before (UC-008), or the Author knows its name and the Record is in the Desktop Producer's list.

## Main Success Scenario

1. The Author names the stored file that is to be restored.
2. The system shows the Versions of the document (BR-001).
3. The Author selects a Version, or takes the latest Version (BR-002).
4. The system validates that the file has no changes that are not stored (BR-003).
5. The system retrieves the Version from the Custodian.
6. The system validates that the hashes of the retrieved Version match its content (BR-004).
7. The system writes the content of the Version into the file in the document folder (BR-005).
8. The system shows that the file is restored and which Version it holds (BR-005).

## Alternative Flows

### A1: File has changes that are not stored

**Trigger:** The system finds that the content of the file differs from the latest known Version (step 4)
**Flow:**

1. The system informs the Author that the file has changes that are not stored and asks to confirm that they are overwritten (BR-003).
2. The Author confirms.
3. Use case continues at step 5.

### A2: Author does not confirm

**Trigger:** The Author does not confirm that the changes are overwritten (step 4)
**Flow:**

1. The system leaves the file unchanged.
2. Use case ends.

### A3: Record or Version is not found

**Trigger:** The system finds that the Custodian does not know the Record or the selected Version (steps 2, 5)
**Flow:**

1. The system informs the Author what is not found.
2. Use case ends.

### A4: Hashes do not match

**Trigger:** The system finds that the hashes of the retrieved Version do not match its content (step 6)
**Flow:**

1. The system writes nothing and informs the Author that the data of the Custodian is not correct (BR-004).
2. Use case ends.

### A5: Session has ended

**Trigger:** The system finds that the session has ended (steps 2-6)
**Flow:**

1. The system informs the Author that a new login is needed (UC-003).
2. Use case ends.

## Postconditions

### Success Postconditions

- The file in the document folder holds the content of the selected Version.
- The Record, its Versions and its DID document are unchanged.
- The Desktop Producer knows the latest Version of the Record. If the selected Version is not the latest, the file counts as changed.

### Failure Postconditions

- The file in the document folder is unchanged, or it did not exist before and still does not.
- The Record, its Versions and its DID document are unchanged.

## Business Rules

### BR-001: Versions of a document

The list shows the Versions from the oldest to the newest. For each Version it shows the time, the hash, the hash of the predecessor, a mark for the first and the latest Version, and a mark for the latest Version that the Desktop Producer knows. A document has a simple chain of Versions (C-015).

### BR-002: Selection

The Author selects a Version by its hash, or by the beginning of its hash if this is unique and has at least the length of C-021. Without a selection the latest Version is restored. A missing file is restored the same way.

### BR-003: Changes that are not stored

A file has changes that are not stored if its content differs from the latest Version that the Desktop Producer knows. Such a file is overwritten only after the Author confirms. A missing file is written without a question.

### BR-004: Check of the hashes

Before writing, the system checks the hash of the Version and the hash of its content. If they do not match, nothing is written. The system checks no signature, because OpenRWP has no verifier and documents have no Proof.

### BR-005: Writing

The file is written completely or not at all. A document that is open in another program must be loaded again. Restoring changes nothing in the Record. If the restored Version is not the latest, the file counts as changed, and the next storing (UC-009) adds a new Version after the latest Version, not after the restored one.
