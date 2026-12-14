# Use Case: Store a new version of a document

## Overview

**Use Case ID:** UC-009
**Use Case Name:** Store a new version of a document
**Primary Actor:** Author
**Goal:** The Author has stored the changed content of a known file as a new Version of its Record, so that local work stays traceable.
**Trigger:** The Author chooses to store a file that is already stored.
**Status:** Reviewed
**Requirements:** [FR-011, C-007, C-008, C-010, C-011, C-015, C-020](../requirements.md)

## Preconditions

- The Author has a session in the Desktop Producer (UC-003).
- The file was stored before (UC-008).

## Main Success Scenario

1. The Author names a stored file in the document folder. The Author can first look at the list of the files and their states (BR-004).
2. The system checks the file name, the format and the size of the file (UC-008 BR-001).
3. The system asks the Custodian for the latest Version of the Record and checks that it is the latest Version that the Desktop Producer knows (BR-001).
4. The system checks that the content of the file differs from the content of this Version (BR-002).
5. The system saves the content of the file as a new draft Version after the latest Version (BR-003).
6. The system shows the DID of the document and the hash of the new Version (BR-005).

## Alternative Flows

### A1: File is not allowed or too large

**Trigger:** The system finds that the file does not meet the rules of UC-008 BR-001 (step 2)
**Flow:**

1. The system informs the Author which rule the file does not meet.
2. Use case ends.

### A2: File is not stored yet

**Trigger:** The system finds that the file is not stored yet (step 1)
**Flow:**

1. The system continues with UC-008 for this file.
2. Use case ends.

### A3: Custodian holds a newer Version

**Trigger:** The system finds that the Custodian holds a newer Version than the Desktop Producer knows (step 3)
**Flow:**

1. The system informs the Author that a newer Version exists and that the file must be restored first (UC-010, BR-001).
2. Use case ends.

### A4: Custodian does not know the Record

**Trigger:** The system finds that the Custodian does not know the Record of the file (step 3)
**Flow:**

1. The system informs the Author that the Record does not exist and stores nothing.
2. Use case ends.

### A5: Content is unchanged

**Trigger:** The system finds that the content equals the content of the latest known Version (step 4)
**Flow:**

1. The system informs the Author that there is nothing to store and creates no Version (BR-002).
2. Use case ends.

### A6: Session has ended or storing fails

**Trigger:** The system finds that the session has ended or that the Version cannot be stored (steps 3-5)
**Flow:**

1. The system informs the Author that nothing was stored and why.
2. Use case ends.

## Postconditions

### Success Postconditions

- The Record has a new draft Version. Its predecessor is the Version that was the latest before. Its one Representation holds the content of the file unchanged.
- The earlier Versions are unchanged.
- The DID document of the Record is unchanged.
- The Desktop Producer knows the new Version as the latest Version of the file.

### Failure Postconditions

- No Version was created.
- The file in the folder is unchanged.

## Business Rules

### BR-001: Latest Version

A new Version always continues the latest Version of the Record (C-015). The Author can store a file only if the Desktop Producer knows the latest Version. If the Custodian holds a newer Version, for example from another computer, the Author restores it first (UC-010). The system never merges.

### BR-002: Unchanged content

A file whose content equals the content of the latest known Version creates no Version.

### BR-003: New Version

The new Version is a draft. A document is never finalised (C-007). Every storing creates a new draft Version, and earlier drafts stay as they are. This differs from notes, where saving replaces the draft (UC-004 BR-003). The Version has the format of the file, the content of the file unchanged and no Proof. The time of creation and the time of last change are the time of storing.

### BR-004: States of the files

The list shows for each file in the document folder one of these states: not stored, unchanged, changed, missing. A file is unchanged if its content equals the content of the latest known Version, and changed if it differs. A file is missing if it is known but no longer in the folder. The list needs no connection to the Custodian.

### BR-005: Result

The system shows the DID of the document and the hash of the new Version. The Author can use the DID with the hash as a link to exactly this Version (UC-007 BR-003).
