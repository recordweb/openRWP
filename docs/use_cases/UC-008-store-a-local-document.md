# Use Case: Store a local document

## Overview

**Use Case ID:** UC-008
**Use Case Name:** Store a local document
**Primary Actor:** Author
**Goal:** The Author has stored a file from the document folder as a new document Record with its first Version, so that this working state is kept as a Record.
**Trigger:** The Author chooses to store a file that is not yet stored.
**Status:** Approved
**Requirements:** [FR-010, C-007, C-008, C-010, C-011, C-020](../requirements.md)

## Preconditions

- The Author has a session in the Desktop Producer (UC-003).
- The file is directly in the document folder of the Author (C-020).

## Main Success Scenario

1. The Author names a file in the document folder that is to be stored.
2. The system validates that the file name, the format and the size of the file meet the rules (BR-001).
3. The system validates that the file is not yet stored (BR-002).
4. The system creates the document Record in the document Namespace with a new DID (BR-003).
5. The system saves the content of the file as the first Version of the Record, a draft (BR-004).
6. The system shows the DID of the document and the hash of the Version (BR-005).

## Alternative Flows

### A1: File is not allowed or too large

**Trigger:** The system finds that the file does not meet the rules of BR-001 (step 2)
**Flow:**

1. The system informs the Author which rule the file does not meet.
2. Use case ends.

### A2: File is already stored

**Trigger:** The system finds that the file is already stored (step 3)
**Flow:**

1. The system continues with UC-009 for this file.
2. Use case ends.

### A3: Session has ended

**Trigger:** The system finds that the session has ended (steps 4-5)
**Flow:**

1. The system removes everything it created for the file.
2. The system informs the Author that a new login is needed (UC-003).
3. Use case ends.

### A4: Storing fails

**Trigger:** The system finds that the Record or its first Version cannot be stored (steps 4-5)
**Flow:**

1. The system removes everything it created for the file.
2. The system informs the Author which step failed and why.
3. Use case ends.

## Postconditions

### Success Postconditions

- A document Record exists in the document Namespace. Its owner is the Author. It is typed by the document Schema and has transit internal.
- The Record has one draft Version without a predecessor. Its one Representation holds the content of the file unchanged.
- The Resolver returns the DID document of the Record.
- The Desktop Producer knows which Record belongs to the file.
- The Author knows the DID of the document.

### Failure Postconditions

- No Record, Version or DID document remains for the file.
- The file in the folder is unchanged.
- The Desktop Producer knows no Record for the file.

## Business Rules

### BR-001: Allowed files

The file lies directly in the document folder. A name that starts with a dot, a sub folder and a symbolic link are not allowed (C-020). The format is one of ODT, TXT, Markdown and PDF, recognised by the file extension (C-007). The request with the content is at most as large as C-008 allows. The content is sent in an encoding that adds one third, so a file must be smaller than the limit of C-008.

### BR-002: File and Record

One file is one Record. The file name is its key. A file that is renamed counts as a new file and becomes a new Record. The Desktop Producer keeps a local list of the files that it has stored. The Custodian is authoritative, and the list is only a cache.

### BR-003: The Record

The Desktop Producer creates the DID with a new record identifier. The Record is owned by the Author, is typed by the document Schema and has transit internal. It has no further metadata that the Author must enter.

### BR-004: First Version

The Version is a draft without predecessor. Its Representation holds the content of the file as it is, with the media type of the format. The file is not converted (C-007). The Version has no Proof, because the document Schema requires none. The time of creation and the time of last change are the time of storing.

### BR-005: Reading by others

The Record, including the content of the file, can be read by anyone who knows its DID (C-011). OpenRWP has no access protection for documents, as for drafts of notes (UC-005 BR-006). This is explained in the documentation.
