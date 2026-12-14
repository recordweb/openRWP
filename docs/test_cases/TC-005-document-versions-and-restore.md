# Test Case: Document versions and restore

**Test Case ID:** TC-005
**Goal:** A local file is stored, changed, stored again and restored, and the Desktop Producer prevents storing over a newer Version.
**Source:** UC-008 to UC-010.
**Status:** Draft

Precondition: Anna Muster is logged in to the Desktop Producer on computer 1 with an empty document folder.

| # | Step | Description | Test data | Use case |
|---|---|---|---|---|
| 1 | Store a file | Anna puts a file in the folder and stores it. The system shows the DID of the document and the hash of the Version. | File `budget.txt` with the text `Budget 2027: draft 1` | [UC-008](../use_cases/UC-008-store-a-local-document.md) |
| 2 | File not allowed | Anna tries to store files of a format that is not allowed and a file in a sub folder. The system names the rule that each file does not meet. | `picture.png`, `archive/old.txt` | [UC-008](../use_cases/UC-008-store-a-local-document.md) |
| 3 | Store the unchanged file again | Anna chooses to store `budget.txt` as a new file. The system finds that the file is already stored (A2) and continues with the storing of a new Version. It tells that there is nothing to store and creates no Version. | unchanged `budget.txt` | [UC-008](../use_cases/UC-008-store-a-local-document.md), [UC-009](../use_cases/UC-009-store-a-new-version-of-a-document.md) |
| 4 | Store a changed file | Anna changes the text and stores the file. The new Version names the first Version as its predecessor. | `Budget 2027: draft 2` | [UC-009](../use_cases/UC-009-store-a-new-version-of-a-document.md) |
| 5 | Look at the list | Anna looks at the list of the files. `budget.txt` is unchanged. After a change in the file it is changed, after the removal of the file missing. | change and remove `budget.txt` | [UC-009](../use_cases/UC-009-store-a-new-version-of-a-document.md) |
| 6 | Restore the first Version | Anna restores the file with the file changed. The system asks to confirm the overwriting. Anna cancels and the file stays as it is. | beginning of the hash of the first Version, at least the length of C-021 | [UC-010](../use_cases/UC-010-restore-a-version-of-a-document.md) |
| 7 | Restore and confirm | Anna restores again and confirms. The file holds `Budget 2027: draft 1`. | the same hash | [UC-010](../use_cases/UC-010-restore-a-version-of-a-document.md) |
| 8 | Store after a restore | Anna stores the restored file. The new Version names the second Version as its predecessor, the latest before. | none | [UC-009](../use_cases/UC-009-store-a-new-version-of-a-document.md) |
| 9 | Newer Version from another computer | On computer 2 Anna restores the file, changes it to `Budget 2027: draft 4` and stores it. On computer 1 Anna changes the file and stores it. The system tells that a newer Version exists and that the file must be restored first. | texts as given | [UC-009](../use_cases/UC-009-store-a-new-version-of-a-document.md) |
| 10 | Restore the latest Version | Anna restores the latest Version on computer 1 without selecting a Version. The file holds `Budget 2027: draft 4`. | none | [UC-010](../use_cases/UC-010-restore-a-version-of-a-document.md) |
| 11 | Version is not found | Anna restores with a hash that no Version has. The system names what is not found and writes nothing. | hash with 64 characters `0` | [UC-010](../use_cases/UC-010-restore-a-version-of-a-document.md) |

## Expected end state

- The Record of `budget.txt` has four draft Versions in one chain, from draft 1 to draft 4. No Version was changed after it was stored.
- The DID document of the Record is the one of the first Version and has not changed.
- The files `picture.png` and `old.txt` are not stored and not changed.
