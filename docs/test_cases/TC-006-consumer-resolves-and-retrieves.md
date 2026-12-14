# Test Case: Consumer resolves and retrieves

**Test Case ID:** TC-006
**Goal:** A Consumer without login gets DID documents and Records from the Resolver and the Custodian and follows a DID in the Finder, including the cases in which nothing is returned.
**Source:** UC-011 to UC-013.
**Status:** Draft

Precondition: The note of TC-004 steps 2 to 9 exists with two finalised Versions, and the note without text of TC-004 step 2 exists. Their DIDs are named note DID and empty note DID below. The Version hash is the hash of the first finalised Version of the note, without prefix, as it stands in a DID (RWP 4.6). The DID document hash is the hash of the DID document version that names this first finalised Version as current, with the prefix `sha256:` (RWP 3.4). The tester takes it from the history of the DID document. The time T1 lies between the two finalisations.

| # | Step | Description | Test data | Use case |
|---|---|---|---|---|
| 1 | Latest DID document | The Consumer requests the DID document of the note from the Resolver. It names the second Version as current. | note DID | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 2 | DID document of a DID document version | The Consumer requests the DID document with the option versionHash. It names the first Version as current. | note DID, DID document hash | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 3 | DID document at a time | The Consumer requests the DID document with the time T1. It names the first Version as current. | note DID, T1 | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 4 | No version fits | The Consumer requests the DID document with a time before the creation of the note. The Resolver answers that the requested version does not exist. | time `2000-01-01T00:00:00Z` | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 5 | Both options | The Consumer sends the DID document hash and a time together. The Resolver answers that the request is not valid. | DID document hash and T1 | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 6 | Invalid and unknown DID | The Consumer requests a text that is not a DID and then a DID of the note Namespace that no Record has. The Resolver answers that the first is not valid and the second is unknown. | `did:rec:not-a-did`, `did:rec:b2c4e6a8-1d3f-4a5b-8c7d-9e0f1a2b3c4d:no-such-note` | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 7 | Hash segment does not choose a version | The Consumer requests the DID document with the Version hash as segment of the DID and without option. It is the latest DID document version, as in step 1. | note DID with the Version hash | [UC-011](../use_cases/UC-011-resolve-a-did-document.md) |
| 8 | Retrieve the Record | The Consumer builds the address from the record endpoint and the note DID. The Custodian returns the Record with both finalised Versions from the oldest to the newest. | note DID | [UC-012](../use_cases/UC-012-retrieve-a-record.md) |
| 9 | Unknown Record | The Consumer retrieves the Record of the unknown DID of step 6. The Custodian answers that the Record is unknown. | `did:rec:b2c4e6a8-1d3f-4a5b-8c7d-9e0f1a2b3c4d:no-such-note` | [UC-012](../use_cases/UC-012-retrieve-a-record.md) |
| 10 | DID without Record | The Consumer resolves the empty note DID and gets its DID document without a current Version. The Consumer retrieves the Record and gets the answer that there is no Record yet, neither an error nor unknown. | empty note DID | [UC-012](../use_cases/UC-012-retrieve-a-record.md) |
| 11 | Follow the note in the Finder | The Consumer enters the note DID with the default Network and the default peer. The Finder shows four steps with raw responses and the Record with both Versions. | note DID | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |
| 12 | Follow a Version | The Consumer enters the note DID with the Version hash as segment. The Finder shows the four steps as in step 11 with the latest DID document and marks the first finalised Version in the list. | note DID with the Version hash | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |
| 13 | Follow a DID without Record | The Consumer enters the empty note DID. The Finder shows steps 1 to 3 and step 4 with the note that the DID is reserved and has no Record yet. | empty note DID | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |
| 14 | Wrong Network | The Consumer chooses the Network Production for a Namespace that is registered only in Test. The Finder shows steps 1 and 2 with the error of the registry network. | Network Production, note DID | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |
| 15 | Invalid input | The Consumer enters a text that is not a DID, and then the note DID with a peer of the wrong form. The Finder sends no request and names the reason. | `did:rec:not-a-did`, peer `peer0` | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |
| 16 | Unknown DID at the Resolver | The Consumer enters the unknown DID of step 6. The Finder shows steps 1 to 3 with the answer of the Resolver and no Record. | `did:rec:b2c4e6a8-1d3f-4a5b-8c7d-9e0f1a2b3c4d:no-such-note` | [UC-013](../use_cases/UC-013-follow-a-did-through-the-registry-network.md) |

## Expected end state

- No step of this test case needed a login.
- Nothing in the Resolver, the Custodian and the registry network changed.
- The Resolver answered each request of steps 1 to 6 within the time of NFR-003.
