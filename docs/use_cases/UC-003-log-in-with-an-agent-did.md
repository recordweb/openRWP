# Use Case: Log in with an Agent DID

## Overview

**Use Case ID:** UC-003
**Use Case Name:** Log in with an Agent DID
**Primary Actor:** Author
**Secondary Actors:** Administrator
**Goal:** The Agent has a session in the Note Producer or the Desktop Producer, so that it can create and sign Records.
**Trigger:** The Agent starts the login in a Producer.
**Status:** Approved
**Requirements:** [FR-004, C-005, C-010, C-014](../requirements.md)

## Preconditions

- The Agent is registered (UC-001 for the Administrator, UC-002 for an Author).

## Main Success Scenario

1. The Agent starts the login on a device that holds its DID and its key.
2. The system validates that the DID belongs to a registered Agent (BR-001).
3. The system issues a challenge to the Agent.
4. The Agent answers the challenge with its key.
5. The system validates that the challenge is valid and unused and that the answer matches a key in the current DID document of the Agent (BR-002).
6. The system opens a session for the Agent.
7. The system shows the Agent its name and its DID.

## Alternative Flows

### A1: Device holds no DID and no key

**Trigger:** The system finds that the device holds neither the DID nor the key of the Agent (step 1)
**Flow:**

1. The system asks the Agent for its DID and its key (Note Producer) or for the location of its key file (Desktop Producer).
2. The Agent provides them.
3. The system keeps them on the device for later logins (C-010).
4. Use case continues at step 2.

### A2: DID is not registered

**Trigger:** The system finds that the DID does not belong to a registered Agent (step 2)
**Flow:**

1. The system informs the Agent that the login failed (BR-003).
2. Use case ends.

### A3: Challenge or answer is not accepted

**Trigger:** The system finds that the challenge is expired or already used, or that the answer does not match a key in the current DID document (step 5)
**Flow:**

1. The system informs the Agent that the login failed (BR-003).
2. Use case ends.

### A4: Agent aborts or does not answer

**Trigger:** The Agent aborts the login or does not answer the challenge within its validity (steps 1, 4)
**Flow:**

1. Use case ends.

## Postconditions

### Success Postconditions

- A session exists for the Agent and ends after the duration of C-014.
- The answered challenge cannot be used again.
- The Agent sees its name and its DID.

### Failure Postconditions

- No session is opened.
- A challenge that was answered or has expired cannot be used again.

## Business Rules

### BR-001: Registered Agent

A registered Agent is an Agent created in UC-001 or UC-002. Its AgentRecord is in the Agent Namespace.

### BR-002: Challenge and answer

A challenge is valid for the duration in C-014 and is accepted once. The answer is accepted only if it was made with a key that is listed in the current DID document of the Agent. A key that is no longer listed in the current DID document is not accepted (RWP 12.3).

### BR-003: Message for a failed login

The message is "Login failed." It names no reason and does not show whether the DID is registered.
