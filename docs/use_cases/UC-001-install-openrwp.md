# Use Case: Install OpenRWP

## Overview

**Use Case ID:** UC-001
**Use Case Name:** Install OpenRWP
**Primary Actor:** Implementer
**Secondary Actors:** Administrator
**Goal:** The Implementer has a configured OpenRWP with an Administrator Agent, so that the Administrator can log in and register Agents.
**Trigger:** The Implementer starts the installation on the host.
**Status:** Approved
**Requirements:** [FR-001, FR-002, NFR-001, NFR-002, NFR-003, C-002, C-003, C-004, C-006, C-013, C-016, C-017, C-018](../requirements.md)

## Preconditions

- OpenRWP is deployed on the host. Its components are present and not configured.
- The Namespaces are registered in the registry network (C-002).

## Main Success Scenario

1. The Implementer enters the Agent Namespace, optionally the note Namespace and the document Namespace, the Network and the public address of the installation.
2. The system validates that each entered Namespace has the form defined in the Entity model, that the Network is Test or Production and that the public address is a complete web address (BR-001).
3. The system retrieves the Root Schemas from recordweb.org and validates that each has the pinned version (BR-002).
4. The system creates the Administrator Agent with its AgentRecord, its DID document and its key.
5. The system creates and finalises the Schema for notes and the Schema for documents, both owned by the Administrator Agent.
6. The system restarts the components where needed and validates that each answers a request and that the Resolver returns the DID document of the Administrator Agent (BR-003).
7. The system shows the Network, each Namespace with its purpose, the addresses of the Note Producer, the Resolver and the Finder, the section to insert into the reverse proxy, and the key of the Administrator Agent (BR-004, BR-005).
8. The Administrator confirms that the key is saved (BR-005).

## Alternative Flows

### A1: Entered value is invalid

**Trigger:** The system finds that an entered Namespace has an invalid form, that the Network is neither Test nor Production, or that the public address is not a complete web address (step 2)
**Flow:**

1. The system informs the Implementer which entered value is invalid and which form is required.
2. Use case continues at step 1.

### A2: Root Schema is not available or has another version

**Trigger:** The system finds that a Root Schema cannot be retrieved or has not the pinned version (step 3)
**Flow:**

1. The system informs the Implementer which Root Schema failed and why.
2. The system removes everything the installation created.
3. Use case ends.

### A3: A component does not answer

**Trigger:** The system finds that a component does not answer or that the Resolver does not return the DID document of the Administrator Agent (step 6)
**Flow:**

1. The system informs the Implementer which component failed.
2. The system removes everything the installation created.
3. Use case ends.

### A4: Installation step fails

**Trigger:** The system finds that creating the Administrator Agent, the Schemas or the restart of the components fails (steps 4, 5, 6)
**Flow:**

1. The system informs the Implementer which step failed and why.
2. The system removes everything the installation created.
3. Use case ends.

### A5: Implementer or Administrator aborts

**Trigger:** The Implementer aborts the installation, or the Administrator does not confirm that the key is saved (steps 1, 8)
**Flow:**

1. The system removes everything the installation created.
2. Use case ends.

## Postconditions

### Success Postconditions

- The Namespaces, the Network and the public address are configured.
- The Administrator Agent exists with its AgentRecord and its DID document, which the Resolver returns.
- The Schema for notes and the Schema for documents exist and are finalised.
- All components answer.
- The key of the Administrator Agent was shown once, confirmed as saved and is not stored on the host.

### Failure Postconditions

- No file, stored data, key, password or configuration of the installation remains.
- The deployed state before the use case is preserved.

## Business Rules

### BR-001: Form of the entered values

Each Namespace has the form defined in the Entity model (Installation). The Network is Test or Production (C-003). An unset note or document Namespace takes the value of the Agent Namespace (C-013). The public address is one address for the installation (C-018).

### BR-002: Pinned Root Schemas

The installation accepts only the Root Schema versions pinned in C-006 and retrieves them as defined in C-016.

### BR-003: Components answer

A component counts as answering when it replies to a request within the time of NFR-003.

### BR-004: Installation output

The reverse-proxy section is only shown. The installation changes no configuration outside OpenRWP (C-017).

### BR-005: Key is shown once

The key is shown once on the terminal, is stored nowhere and cannot be shown again. The installation counts as complete only after the Administrator confirmed that the key is saved.
