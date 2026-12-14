# Use Case: Follow a DID through the registry network

## Overview

**Use Case ID:** UC-013
**Use Case Name:** Follow a DID through the registry network
**Primary Actor:** Consumer
**Goal:** The Consumer has resolved a DID in the Finder through all four steps and has seen each step with its raw response, so that the Consumer understands which party is responsible for which step.
**Trigger:** The Consumer enters a DID in the Finder and starts the resolution.
**Status:** Approved
**Requirements:** [FR-012, FR-013, FR-014, FR-015, C-001, C-002, C-003, C-009, C-011, C-021](../requirements.md)

## Preconditions

- The Namespace of the DID is registered in the registry network of the chosen Network. OpenRWP does not verify this (C-002).
- The Implementer has entered the Network and the registry peer at installation (UC-001), and the Fabric identity is in the configuration of the Finder (BR-001).

## Main Success Scenario

1. The Consumer enters a DID. The Consumer can choose the Network and enter a peer (BR-001).
2. The system validates that the DID is valid and takes its Namespace (BR-002). This is step 1 of the resolution.
3. The system asks the registry network for the resolver endpoint of the Namespace (BR-003). This is step 2.
4. The system retrieves the DID document from the Resolver at this endpoint, as in UC-011 (BR-004). This is step 3.
5. The system retrieves the Record from the record endpoint of the DID document, as in UC-012 (BR-004). This is step 4.
6. The system shows the Record: its identity, its Versions and the content of the latest Version (BR-005).
7. The system shows the four steps one below the other. The Consumer opens a step and sees its request and its raw response (BR-006).

## Alternative Flows

### A1: DID is not valid

**Trigger:** The system finds that the DID is not valid (step 2)
**Flow:**

1. The system informs the Consumer that the DID is not valid and sends no request.
2. Use case ends.

### A2: Peer is not allowed

**Trigger:** The system finds that the peer address has a wrong form, or that the operator does not allow the choice of a peer (step 2)
**Flow:**

1. The system informs the Consumer why the peer is not accepted and sends no request.
2. Use case ends.

### A3: Registry network gives no answer

**Trigger:** The system finds that the Namespace is not registered or that the peer does not answer (step 3)
**Flow:**

1. The system shows step 1 and step 2 with the error of the registry network.
2. Use case ends.

### A4: DID is unknown at the Resolver

**Trigger:** The system finds that the Resolver does not know the DID or does not answer (step 4)
**Flow:**

1. The system shows steps 1 to 3 with the answer of the Resolver, or with the failure, and shows no Record.
2. Use case ends.

### A5: Record cannot be retrieved

**Trigger:** The system finds that the DID document has no record endpoint, or that the Custodian does not return the Record (step 5)
**Flow:**

1. The system shows steps 1 to 3 with the DID document and step 4 with the failure or the note that no record endpoint exists.
2. Use case ends.

### A6: DID has no Record yet

**Trigger:** The system finds that the Custodian answers that the DID has no Record yet (step 5)
**Flow:**

1. The system shows steps 1 to 3 with the DID document and step 4 with the note that the DID is reserved and has no Record yet (BR-006).
2. Use case ends.

## Postconditions

### Success Postconditions

- The Consumer has seen the four steps of the resolution with their raw responses.
- The Network and the peer chosen by the Consumer stay in the browser (BR-001).
- Nothing in the registry network, the Resolver and the Custodian was changed.

### Failure Postconditions

- The Consumer has seen the steps up to the failing step and its error.
- Nothing in the registry network, the Resolver and the Custodian was changed.

## Business Rules

### BR-001: Choice of Network and peer

The Consumer chooses the Network, Test or Production (C-003). The default is the Network entered at installation. The Consumer can enter a peer as host and port, for example `peer0.example.org:7051`. A small control next to the title opens the field for it. The peer stays in the browser until the Consumer resets it. If the Consumer enters none, the default peer is used, which is the registry peer entered at installation (UC-001 BR-001). The operator can switch the choice of a peer off. The Fabric identity, the channel and the chaincode are fixed in the configuration of the Finder (a file on the server and a mounted folder) and the Consumer cannot change them (C-009). The installation does not ask for them.

### BR-002: Input

The DID has the method rec (C-001). The Namespace is the part directly after the method. The Finder shows it as the result of step 1.

### BR-003: Registry request

The system only reads from the registry network. It evaluates the function ResolveNamespace of the registry chaincode and starts no transaction. The answer has the resolver endpoint, the registering party, the time of the registration, the identifier of the transaction and the endorsing organisations. The registry network holds only this routing information, no DID documents and no Records. The Finder does not verify the registration (C-002).

### BR-004: Requests to Resolver and Custodian

The system sends the DID as the Consumer entered it, with its hash segment if there is one. The Finder sends no resolver option and offers no point in time, so the Resolver returns the latest DID document version (UC-011 BR-003). A hash segment in the DID names a Version of the Record (RWP 4.6) and does not choose a DID document version. A request to the Resolver or the Custodian waits at most the time of C-021. The requests need no login (C-011).

### BR-005: Result

The result shows the DID, the Schema, the state, the owner and the hash of the Record, and the list of its Versions with state, hash, predecessor and Proof. A draft is shown as a draft. If the DID has a version hash, the list marks the Version with this hash. The content of the latest Version is shown as text if it is JSON, plain text or Markdown. For ODT and PDF the Finder shows only the format and the size. The Finder checks no hash and no signature.

### BR-006: Steps and raw responses

The steps are 1 input, 2 registry lookup, 3 DID document and 4 Record. Each step shows its request, the unmodified response and its outcome: success, failure or, for a DID that has no Record yet, reserved. The Finder stores nothing.
