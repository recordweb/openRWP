# Test Case: Installation fails or is aborted and leaves nothing

**Test Case ID:** TC-002
**Goal:** Every failed or aborted installation removes everything it created, and a later correct installation succeeds.
**Source:** Alternative flows of UC-001.
**Status:** Draft

| # | Step | Description | Test data | Use case |
|---|---|---|---|---|
| 1 | Note the starting state | The tester records the files, data and configuration of the deployed, not yet configured OpenRWP. | none | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 2 | Enter an invalid Namespace | The Implementer starts the installation and enters a text that is not a Namespace. The system names the invalid value and the required form and asks again. | Agent Namespace `not-a-namespace` | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 3 | Enter an invalid address | The Implementer corrects the Namespace and enters an incomplete public address. The system names the invalid value and asks again. | Agent Namespace `7d3f2a9e-4b1c-4e8a-9c52-1f6a0d8b3e47`, public address `openrwp.example.org` | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 4 | Root Schemas not available | The tester blocks the access of the host to recordweb.org and the Implementer enters all valid values. The system names the failed Root Schema and removes everything it created. | valid values of TC-001, access to recordweb.org blocked | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 5 | Compare with the starting state | The tester compares files, data, keys, passwords and configuration with step 1. Nothing of the installation remains. | none | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 6 | A component does not answer | The tester unblocks recordweb.org, stops the Resolver and starts the installation with the valid values. The system names the component that does not answer and removes everything it created. | valid values of TC-001, Resolver stopped | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 7 | Compare with the starting state | As in step 5. | none | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 8 | Key is not confirmed | The tester starts the Resolver again and the Implementer runs the installation with the valid values. The system shows the key. The Administrator does not confirm that the key is saved and aborts. The system removes everything it created. | valid values of TC-001 | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 9 | Compare with the starting state | As in step 5. | none | [UC-001](../use_cases/UC-001-install-openrwp.md) |
| 10 | Install correctly | The Implementer runs the installation with the valid values and the Administrator confirms the key. | valid values of TC-001 | [UC-001](../use_cases/UC-001-install-openrwp.md) |

## Expected end state

- After steps 4, 6 and 8 the state of the host equals the state of step 1, except for the base images of the containers.
- After step 10 the Administrator Agent can be resolved and the Schema for notes and the Schema for documents are finalised.
- The key of the Administrator Agent was shown exactly once in step 10 and is stored nowhere on the host.
