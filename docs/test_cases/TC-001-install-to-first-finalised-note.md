# Test Case: From installation to the first finalised note

**Test Case ID:** TC-001
**Goal:** A new installation leads in one pass to a finalised and signed note that a Consumer can resolve, retrieve and follow through the registry network.
**Source:** Main path of the system, no process model exists.
**Status:** Draft

Test data used in all test cases: Agent Namespace `7d3f2a9e-4b1c-4e8a-9c52-1f6a0d8b3e47`, note Namespace `b2c4e6a8-1d3f-4a5b-8c7d-9e0f1a2b3c4d`, document Namespace `c9a8b7c6-d5e4-4f3a-b2c1-0d9e8f7a6b5c`, Network Test, public address `https://openrwp.example.org`, registry peer `peer0.example.org:7051`. The three Namespaces are registered in the Test registry network before the test starts (C-002) and the Fabric identity of the Finder is configured.

| # | Step | Description | Test data | Use case |
|---|---|---|---|---|
| 1 | Start installation | The Implementer starts the installation on the clean host and enters all values. The time is measured from the first command. | The three Namespaces, Network Test, public address, registry peer as above | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 2 | Read the result | The installation finishes and shows the Network, each Namespace with its purpose, the addresses of the Note Producer, the Resolver and the Finder, the section for the reverse proxy and the key of the Administrator Agent. | none | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 3 | Save the key | The Administrator saves the key in a password store and confirms. The Implementer inserts the shown section into the reverse proxy of the host. | none | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 4 | Log in as Administrator | The Administrator logs in to the Note Producer with the DID and the key of the Administrator Agent. | DID and key from step 2 | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 5 | Register an Author | The Administrator registers an Agent and saves the shown key. | Name `Anna Muster` | [UC-002](../use_cases/UC-002-register-an-agent.md) |
| 6 | Log in as Author | The Author logs in to the Note Producer in a second browser session, so that the session of the Administrator stays open. | DID and key of Anna Muster | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 7 | Create a note | The Author creates a new note and sees its DID. | none | [UC-004](../use_cases/UC-004-write-a-note.md) |
| 8 | Write the note | The Author types two lines and waits until the editor shows that the content is saved. | Line 1 `# Meeting notes`, line 2 `Decision: use the test network.` | [UC-004](../use_cases/UC-004-write-a-note.md) |
| 9 | Finalise and sign | The Author finalises the note and confirms the question. The system shows the DID of the note, the DID of the finalised Version and the state finalised. | none | [UC-006](../use_cases/UC-006-finalise-and-sign-a-note.md) |
| 10 | Inspect the note | The Author inspects the note and opens the finalised Version. | none | [UC-007](../use_cases/UC-007-inspect-a-note.md) |
| 11 | Resolve the DID document | A Consumer requests the DID document of the note from the Resolver without options. | DID of the note | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 12 | Retrieve the Record | The Consumer requests the Record at the record endpoint of the DID document. | record endpoint from step 11 | [UC-012](../use_cases/UC-012-retrieve-a-record.md) |
| 13 | Follow the DID in the Finder | The Consumer enters the DID in the Finder with the default Network and the default peer and opens each of the four steps. | DID of the note | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |
| 14 | Compare the hashes | The tester compares the hashes that OpenRWP calculated with the test vectors of RWP 0.1.0, Annex B. | Test vectors of Annex B | [UC-006](../use_cases/UC-006-finalise-and-sign-a-note.md) |

## Expected end state

- The installation took at most the time of NFR-001 from the first command to the login in step 4.
- The Administrator Agent and the Agent Anna Muster can be resolved. The note has one finalised Version with a Proof of Anna Muster and no draft.
- The DID document of the note names the finalised Version as current and carries a Proof.
- The Record of step 12 holds one finalised Version with the title `# Meeting notes`, hence the text of step 8 unchanged.
- The Finder shows four steps, each with its raw response, and the Record with its Version.
- Every hash matches the test vectors (NFR-002). The Resolver answered each request of this test case within the time of NFR-003.
