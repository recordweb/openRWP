# Use Case: Finalise and sign a note

## Overview

**Use Case ID:** UC-006
**Use Case Name:** Finalise and sign a note
**Primary Actor:** Author
**Goal:** The Author has finalised the draft of a note and signed it, so that its content is cryptographically secured and attributable to the Author.
**Trigger:** The Author chooses to finalise the note in the editor.
**Status:** Reviewed
**Requirements:** [FR-006, C-007, C-010, C-011, C-015, C-019](../requirements.md)

## Preconditions

- The Author has a session (UC-003) and the key of the Author is available in the browser (C-010).
- The note has a draft (UC-004, UC-005).

## Main Success Scenario

1. The Author chooses to finalise the note.
2. The system saves any change that is not yet saved (UC-004 BR-002).
3. The system asks the Author to confirm that the finalised Version cannot be changed afterwards (BR-001).
4. The Author confirms.
5. The system checks that the draft meets the conditions for finalisation (BR-002).
6. The system finalises the draft, signs it with the key of the Author and publishes a new version of the DID document of the note (BR-003, BR-004, BR-006).
7. The system shows the Author the DID of the note, the DID of the finalised Version and the state "finalised" (BR-005).

## Alternative Flows

### A1: Note has no draft

**Trigger:** The system finds that the note has no draft, because it has no text yet or its latest Version is already finalised (step 1)
**Flow:**

1. The system informs the Author that there is nothing to finalise.
2. Use case ends.

### A2: Author does not confirm

**Trigger:** The Author cancels the confirmation (step 4)
**Flow:**

1. The system leaves the draft unchanged.
2. Use case ends.

### A3: Draft does not meet the conditions

**Trigger:** The system finds that the draft does not meet the conditions of BR-002 (step 5)
**Flow:**

1. The system informs the Author which condition is not met.
2. Use case ends.

### A4: Signing is not possible

**Trigger:** The system finds that the key of the Author is not available in the browser or is not listed in the current DID document of the Author (step 6)
**Flow:**

1. The system informs the Author that the note cannot be signed.
2. Use case ends.

### A5: Session has ended

**Trigger:** The system finds that the session has ended (steps 2-6)
**Flow:**

1. The system informs the Author that a new login is needed.
2. Use case ends.

### A6: Finalising fails

**Trigger:** The system finds that the finalised Version or the new DID document version cannot be stored (step 6)
**Flow:**

1. The system informs the Author that finalising failed (BR-004).
2. Use case ends.

## Postconditions

### Success Postconditions

- The Version is finalised and carries a Proof of the Author. It cannot be changed any more.
- The DID document of the note has a new version that names the finalised Version as current and carries a Proof.
- The Resolver returns this DID document, and the Custodian returns the Record with the finalised Version.
- The note has no draft until the next change (UC-005).
- The Author knows the DID of the note and the DID of the finalised Version.

### Failure Postconditions

- The draft is unchanged and is still a draft.
- The DID document of the note is unchanged.
- No Proof exists for the draft.

## Business Rules

### BR-001: Confirmation

Before finalising, the system asks once. A finalised Version is not reverted. A correction is a new Version (UC-005).

### BR-002: Conditions for finalisation

The note has a draft. The title has at most 500 characters and the text at most the number of characters of C-019. The content meets the Schema of the note. The Author is the owner of the note. An empty text and a text equal to the previous finalised Version are allowed (UC-005 BR-003).

### BR-003: Finalised Version

The content of the draft stays as it is. The Version gets the state finalised and the time of finalisation as its time of last change. It gets a Proof that the Author makes with the Author's key. The key must be listed for signing Versions in the current DID document of the Author. The system calculates the hash of the Record again.

### BR-004: New DID document version

The new DID document version names the finalised Version as the current one and carries a Proof that the Author makes with the same key. The key must be listed for signing DID document versions. The finalised Version and the new DID document version are stored together or not at all.

### BR-005: Result

The system shows the DID of the note, the DID of the finalised Version with its hash, which the Author can copy as a link to exactly this Version, and the state "finalised". The editor stays open. The next change creates a new draft (UC-005 BR-003).

### BR-006: Scope of the signature

The signature covers the title and the text, the state, the predecessor and the times of the Version. It does not cover the reason for the change (UC-005 BR-004).
