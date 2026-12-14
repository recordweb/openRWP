# Use Case: Register an Agent

## Overview

**Use Case ID:** UC-002
**Use Case Name:** Register an Agent
**Primary Actor:** Administrator
**Goal:** The Administrator has registered a new Agent with a key, so that the Agent can log in and sign Records.
**Trigger:** The Administrator starts the registration of a new Agent.
**Status:** Approved
**Requirements:** [FR-003, NFR-003, C-006, C-010](../requirements.md)

## Preconditions

- The Administrator is logged in (UC-003).

## Main Success Scenario

1. The Administrator enters the name of the new Agent.
2. The system validates that the name is present and not used by another registered Agent (BR-001).
3. The system creates the Agent with its key, its AgentRecord and its DID document.
4. The system validates that the Resolver returns the DID document of the new Agent.
5. The system shows the name, the DID and the key of the new Agent (UC-001 BR-005).
6. The Administrator confirms that the key is saved (UC-001 BR-005).

## Alternative Flows

### A1: Name is missing or already used

**Trigger:** The system finds that the entered name is empty or already used by another registered Agent (step 2)
**Flow:**

1. The system informs the Administrator whether the name is missing or already used.
2. Use case continues at step 1.

### A2: Creation or resolution fails

**Trigger:** The system finds that creating the Agent fails or that the Resolver does not return the DID document of the new Agent (steps 3, 4)
**Flow:**

1. The system informs the Administrator which step failed and why.
2. The system removes everything it created for the new Agent.
3. Use case ends.

### A3: Administrator aborts

**Trigger:** The Administrator aborts the registration, or does not confirm that the key is saved (steps 1, 6)
**Flow:**

1. The system removes everything it created for the new Agent.
2. Use case ends.

## Postconditions

### Success Postconditions

- The new Agent exists in the Agent Namespace with an AgentRecord of the type person, the entered name and the Administrator Agent as owner.
- The name is unique among the registered Agents.
- The Resolver returns the DID document of the new Agent, which lists its public key.
- The key was shown once, confirmed as saved and is not stored by the system.
- The new Agent can log in (UC-003).

### Failure Postconditions

- No AgentRecord, DID document or key of the new Agent remains.
- The state before the use case is preserved.

## Business Rules

### BR-001: Name

The name of the new Agent is present and unique among the registered Agents. Names are compared without regard to upper or lower case. The Entity model (Agent) defines the type of the name.
