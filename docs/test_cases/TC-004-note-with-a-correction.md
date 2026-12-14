# Test Case: Note with a correction

**Test Case ID:** TC-004
**Goal:** A note goes from creation through finalisation and a correction to a second finalised Version, and its history can be inspected.
**Source:** UC-004 to UC-007, including the notes without content and the session limits.
**Status:** Draft

Precondition: Anna Muster is registered (TC-003 step 1) and logged in to the Note Producer.

| # | Step | Description | Test data | Use case |
|---|---|---|---|---|
| 1 | List without notes | Anna opens the list of her notes. The list is empty and offers the action to create a note. | none | [UC-005](../use_cases/UC-005-continue-a-note.md) |
| 2 | Create a note and leave | Anna creates a note, sees its DID and leaves the note without typing. | none | [UC-004](../use_cases/UC-004-write-a-note.md) |
| 3 | Note appears in the list | Anna opens the list. The note is listed with the title Untitled and the state no text. | none | [UC-005](../use_cases/UC-005-continue-a-note.md) |
| 4 | Write the note | Anna opens the note from the list and types two lines. The editor shows the number of characters and the maximum, and then that the content is saved. The title follows the first line. | Line 1 `# Meeting notes`, line 2 `Decision: use the test network.` | [UC-005](../use_cases/UC-005-continue-a-note.md) |
| 5 | Text is too long | Anna pastes a text with one character more than the maximum. The editor warns that the text is too long and does not save it. Anna removes the excess. | text of maximum length plus 1 character | [UC-004](../use_cases/UC-004-write-a-note.md) |
| 6 | Do not confirm | Anna chooses to finalise and cancels the confirmation. The note stays a draft. | none | [UC-006](../use_cases/UC-006-finalise-and-sign-a-note.md) |
| 7 | Finalise | Anna chooses to finalise and confirms. The system shows the DID of the note, the DID of the finalised Version and the state finalised. | none | [UC-006](../use_cases/UC-006-finalise-and-sign-a-note.md) |
| 8 | Correct the note | Anna changes the second line. The editor shows the field for the reason and the message that the change is saved. | Line 2 `Decision: use the production network from January.`, reason `Decision changed` | [UC-005](../use_cases/UC-005-continue-a-note.md) |
| 9 | Finalise again | Anna finalises and confirms. | none | [UC-006](../use_cases/UC-006-finalise-and-sign-a-note.md) |
| 10 | Inspect the history | Anna inspects the note. The list shows two finalised Versions from the oldest to the newest. The second names the first as its predecessor and shows the reason. Each Version has a link with its hash and a Proof. | none | [UC-007](../use_cases/UC-007-inspect-a-note.md) |
| 11 | Inspect the note without text | Anna inspects the note of step 2 that still has no text. The system shows its DID, the state no text, the owner and the DID document, and tells that the note has no Version yet. | the note of step 2 | [UC-007](../use_cases/UC-007-inspect-a-note.md) |
| 12 | Session ends soon | The tester sets the clock so that the session ends in 5 minutes while Anna writes in a new note. The editor shows the notice with the link to log in again. | clock set 5 minutes before the end of the session | [UC-004](../use_cases/UC-004-write-a-note.md) |
| 13 | Session has ended | The tester sets the clock after the end of the session. The editor tells Anna that the content is not saved and a new login is needed. After the login the content in the editor is saved. | clock set after the end of the session | [UC-004](../use_cases/UC-004-write-a-note.md) |

## Expected end state

- Anna owns three notes: one without text, one with two finalised Versions and one with a draft.
- The first Version of the corrected note is unchanged by the correction.
- The DID document of the corrected note names the second Version as current.
- No content was kept by the system that was not saved before a session ended.
