# Use Case: Resolve a DID document

## Overview

**Use Case ID:** UC-011
**Use Case Name:** Resolve a DID document
**Primary Actor:** Consumer
**Goal:** The Consumer has received the DID document of a Record, as the latest version, as one named version or as the version at one point in time, so that the Consumer learns where and how the Record is held.
**Trigger:** The Consumer requests the DID document of a DID from the Resolver of an installation.
**Status:** Approved
**Requirements:** [FR-012, C-001, C-011](../requirements.md)

## Preconditions

- The Consumer knows the DID and the public address of the installation.
- The Namespace of the DID belongs to the installation.

## Main Success Scenario

1. The Consumer sends the DID to the Resolver. The Consumer can add a version hash or a point in time (BR-001).
2. The Resolver validates that the DID and the options are valid (BR-002).
3. The Resolver finds the DID document version that the request asks for (BR-003).
4. The Resolver returns this DID document version (BR-004).

## Alternative Flows

### A1: DID is not valid

**Trigger:** The Resolver finds that the DID is not valid (step 2)
**Flow:**

1. The Resolver answers that the DID is not valid and returns no DID document.
2. Use case ends.

### A2: Both options are given

**Trigger:** The Resolver finds that the request has a version hash and a point in time (step 2)
**Flow:**

1. The Resolver answers that the request is not valid and returns no DID document (BR-001).
2. Use case ends.

### A3: DID is unknown

**Trigger:** The Resolver finds that it knows no DID document for the DID (step 3)
**Flow:**

1. The Resolver answers that the DID is unknown and returns no DID document.
2. Use case ends.

### A4: No version fits

**Trigger:** The Resolver finds no DID document version for the given version hash or point in time (step 3)
**Flow:**

1. The Resolver answers that the requested version does not exist and returns no DID document.
2. Use case ends.

## Postconditions

### Success Postconditions

- The Consumer holds one DID document version.
- Nothing in the Resolver was changed.

### Failure Postconditions

- The Consumer knows why no DID document was returned.
- Nothing in the Resolver was changed.

## Business Rules

### BR-001: Request

The request needs no login (C-011). The DID has the method rec (C-001). The Consumer can add the option versionHash or the option versionTime (ISO 8601), not both (RWP 3.7). The option versionHash is the hash of a DID document version, with the prefix `sha256:` and 64 characters (RWP 3.4). It is not the hash of a Version of the Record. A hash segment in the DID itself has no prefix and names a Version of the Record (RWP 4.6). It does not choose a DID document version.

### BR-002: Validation of the request

The Resolver validates the syntax of the DID and of the options.

### BR-003: Choice of the version

Without an option the Resolver returns the latest DID document version. With versionHash it returns exactly that DID document version. With versionTime it returns the version with the latest `updated` that is not later than the given time (RWP 3.7).

### BR-004: Answer

The answer is the DID document version as stored, with the record endpoint, the hash of the current Version of the Record, the hash of the previous DID document version and its Proofs. The DID document of a DID that has no Record yet is returned like any other and names no current Version (RWP 3.8). The Resolver checks no hash and no signature. It returns no content of the Record. The Consumer retrieves the Record with UC-012.
