# Use Case: Continue a note

## Overview

**Use Case ID:** UC-005
**Use Case Name:** Continue a note
**Primary Actor:** Author
**Goal:** The Author has opened one of the Author's notes and continues writing, so that corrections keep the identity and the history of the note.
**Trigger:** The Author opens the list of the Author's notes in the Note Producer.
**Status:** Reviewed
**Requirements:** [FR-007, C-011, C-015, C-019](../requirements.md)

## Preconditions

- The Author has a session (UC-003).

## Main Success Scenario

1. The Author opens the list of the Author's notes.
2. The system shows the notes that the Author owns, the latest change first (BR-001).
3. The Author selects a note.
4. The system opens the note in the editor with its title, the text of its latest Version, the number of characters and the maximum (BR-002).
5. The Author changes the text or the title.
6. The system saves the change (BR-003, BR-005). If the latest Version is finalised, the system creates a new draft Version and shows the field for the reason (BR-004).
7. The system shows that the change is saved.
8. The Author repeats steps 5 to 7 until the Author leaves the note.

## Alternative Flows

### A1: Author owns no notes

**Trigger:** The system finds that the Author owns no note (step 2)
**Flow:**

1. The system shows an empty list and the action to create a note.
2. Use case ends.

### A2: Author creates a new note

**Trigger:** The Author chooses to create a new note (steps 2-3)
**Flow:**

1. The system starts UC-004.
2. Use case ends.

### A3: Author inspects a note

**Trigger:** The Author chooses to inspect a note instead of opening it (step 3)
**Flow:**

1. The system starts UC-007 for this note.
2. Use case ends.

### A4: Problem while saving

**Trigger:** The system finds that the text is too long, that the session has ended, or that saving fails (step 6)
**Flow:**

1. The system proceeds as in UC-004 A2, A4 and A5 (BR-005).
2. Use case continues at step 5.

### A5: Author leaves with unsaved changes

**Trigger:** The Author closes or leaves the page while changes are not yet saved (steps 5-7)
**Flow:**

1. The system proceeds as in UC-004 A6 (BR-005).
2. Use case ends.

## Postconditions

### Success Postconditions

- The Author has seen the latest Version of the note in the editor.
- If the Author changed the text of a finalised note: one new draft Version exists. Its parent is the latest finalised Version. The finalised Versions are unchanged.
- If the note already had a draft: the draft holds the last saved text.
- The DID document of the note is unchanged by this use case.

### Failure Postconditions

- A change that was not saved is not kept by the system (UC-004 BR-006).
- The finalised Versions are unchanged.

## Business Rules

### BR-001: List of notes

The list shows every note whose owner is the Author, including notes without text. For each note it shows the title ("Untitled" if empty), the state and the time of the last change. The state is one of: no text, draft, finalised, finalised with a newer draft. The list offers the actions to create a note (UC-004) and to inspect a note (UC-007).

### BR-002: Opened note

The editor shows the text of the latest Version: the draft if one exists, otherwise the finalised Version. The Author can open only notes that the Author owns.

### BR-003: New draft after finalisation

A Version that is finalised does not change. When the text of such a note is changed and saved, the system creates a new draft Version. Its parent is the latest finalised Version, and its text is the changed text. The system does not compare the new draft with the finalised Version: a draft with the same text as the finalised Version stays a draft. A note has at most one draft (C-015). A change of the title alone creates no Version. Saving the draft later replaces its text, as in UC-004 BR-003.

### BR-004: Reason for the change

When a new draft arises, the editor shows the field "Reason for this change" next to the text. The field does not block writing. The Author may leave it empty, and may fill in or change it until the draft is finalised. The text is kept as the reason of the draft. It is not part of the data that a signature covers. The field is not shown for the first draft of a note (UC-004).

### BR-005: Saving

The saving rules of UC-004 apply: UC-004 BR-002 for the time and the display of saving, UC-004 BR-005 for the maximum of characters, and UC-004 BR-006 for the known limits.

### BR-006: Reading by others

A draft is part of the Record. Anyone who knows the DID of the note can read the Record including its draft (C-011). OpenRWP has no access protection for drafts. This is explained in the documentation.
