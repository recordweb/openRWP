# Use Case: Write a note

## Overview

**Use Case ID:** UC-004
**Use Case Name:** Write a note
**Primary Actor:** Author
**Goal:** The Author has a note whose text is kept as a draft, so that the work is not lost before the note is finalised.
**Trigger:** The Author chooses to create a new note in the Note Producer.
**Status:** Reviewed
**Requirements:** [FR-005, C-007, C-010, C-011, C-014, C-019](../requirements.md)

## Preconditions

- The Author has a session (UC-003).
- The installation exists (UC-001).

## Main Success Scenario

1. The Author chooses to create a new note.
2. The system creates the note without text in the note Namespace and shows its DID (BR-001).
3. The system shows an empty editor with the title, the number of characters and the maximum (BR-005).
4. The Author types text or changes the title.
5. The system checks the length and saves the text as the draft of the note (BR-002, BR-003) and sets the title (BR-004).
6. The system shows that the text is saved.
7. The Author repeats steps 4 to 6 until the Author leaves the note.

## Alternative Flows

### A1: Author leaves without typing

**Trigger:** The Author leaves the note before typing any text (steps 3-4)
**Flow:**

1. The note stays without text and without a draft (BR-001).
2. Use case ends.

### A2: Text is longer than the maximum

**Trigger:** The system finds that the text has more characters than the maximum (step 5)
**Flow:**

1. The system warns the Author that the text is too long and does not save it (BR-005).
2. The Author shortens the text.
3. Use case continues at step 4.

### A3: Session ends soon

**Trigger:** The session ends in 5 minutes (steps 4-6)
**Flow:**

1. The system shows a notice with a link to log in again (UC-003). The notice does not extend the session.
2. The Author logs in again or ignores the notice.
3. Use case continues at step 4.

### A4: Session has ended

**Trigger:** The system finds that the session has ended (step 5)
**Flow:**

1. The system informs the Author that the text is not saved and that a new login is needed.
2. The Author logs in again (UC-003).
3. The system saves the text that is still in the editor (BR-002, BR-006).
4. Use case continues at step 6.

### A5: Saving fails

**Trigger:** The system finds that the text cannot be saved (step 5)
**Flow:**

1. The system shows that the text is not saved.
2. The system tries again at the next change of the text.
3. Use case continues at step 4.

### A6: Author leaves with unsaved changes

**Trigger:** The Author closes or leaves the page while changes are not yet saved (steps 4-6)
**Flow:**

1. The system saves the open changes at once. If this is not possible, the system warns the Author that the last changes are not saved (BR-006).
2. Use case ends.

## Postconditions

### Success Postconditions

- A note exists in the note Namespace. Its owner is the Author. It is typed by the note Schema and has transit internal.
- The note has one draft Version with one Markdown Representation that holds the last saved text.
- The DID document of the note has a new version since the first draft was saved.
- The note has a title (BR-004).
- The Author knows the DID of the note.

### Failure Postconditions

- A text that was not saved is not kept by the system (BR-006).
- A note without text stays without a draft.
- A draft that was saved before stays as it was saved last.

## Business Rules

### BR-001: Note identity

The note exists as soon as the Author chooses to create it, and its DID is created in the note Namespace. The DID is not reused, also if the Author leaves without typing. Until the first save the note has no Version.

### BR-002: Autosave

There is no Save button. The system saves 3 seconds after the last input and in any case 3 seconds after the first change that is not yet saved. One save runs at a time, and the newest text waits for the end of the running save. Nothing is saved if the text has not changed. The editor shows whether the text is being saved, is saved or is not saved.

### BR-003: Draft

The first save creates the first Version of the note as a draft. Every further save replaces the text of this draft. No new Version arises before the note is finalised (UC-006). A new version of the DID document arises with the first save and not with the later saves.

### BR-004: Title

The title is metadata of the note and not part of a Version. As long as the Author has not changed it, it is the first line of the text. After the Author has changed it, it stays as the Author wrote it. A note without title is shown as "Untitled".

### BR-005: Maximum

A note has at most the number of characters of C-019. The editor shows the current number and the maximum.

### BR-006: Known limits

The editor keeps no local copy of the text. A text that is not saved is lost if the Author leaves the page before the next save. If two browser windows change the same note, the last save wins. The system does not detect this.
