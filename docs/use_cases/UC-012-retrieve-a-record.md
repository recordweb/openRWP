# Use Case: Retrieve a Record

## Overview

**Use Case ID:** UC-012
**Use Case Name:** Retrieve a Record
**Primary Actor:** Consumer
**Goal:** The Consumer has received a Record with its metadata and Versions from the record endpoint of its DID document, so that the Consumer can read its content.
**Trigger:** The Consumer requests a Record from the Custodian at the record endpoint of a DID document.
**Status:** Approved
**Requirements:** [FR-013, C-007, C-011, C-015](../requirements.md)

## Preconditions

- The Consumer holds the DID document of the Record (UC-011) and knows its record endpoint.

## Main Success Scenario

1. The Consumer builds the address of the Record from the record endpoint and the DID (BR-001).
2. The Consumer sends the request to the Custodian.
3. The Custodian finds the Record (BR-002).
4. The Custodian returns the Record with its metadata and all its Versions (BR-003).

## Alternative Flows

### A1: DID has no Record yet

**Trigger:** The Custodian finds that the DID is reserved and has no Version yet (step 3)
**Flow:**

1. The Custodian answers that there is no Record yet and returns no Record and no metadata (BR-003).
2. Use case ends.

### A2: Record is unknown

**Trigger:** The Custodian finds that it knows no Record for the DID (step 3)
**Flow:**

1. The Custodian answers that the Record is unknown and returns no Record.
2. Use case ends.

## Postconditions

### Success Postconditions

- The Consumer holds the Record as stored.
- Nothing in the Custodian was changed.

### Failure Postconditions

- The Consumer knows why no Record was returned.
- Nothing in the Custodian was changed.

## Business Rules

### BR-001: Address

The record endpoint and the identity of the Record together form a full address (RWP 3.1). The request needs no login (C-011).

### BR-002: Reading

The Custodian delivers the Record to everyone who knows the address, with every Version including drafts. OpenRWP has no access protection for drafts (UC-005 BR-006) and documents (UC-008 BR-005).

### BR-003: Answer

The answer is the Record as stored: the metadata, the hash of the Record and the Versions from the oldest to the newest, each with its state, hashes, predecessor, Representation and Proof. The content of a note is its JSON object. The content of a document is the file as bytes in an encoding for text (C-007). The Versions form a simple chain (C-015). The Custodian checks no hash and no signature. OpenRWP has no verifier. A DID without Version has no Record. The answer says so and is neither an error nor the answer for an unknown Record (RWP 3.8).
