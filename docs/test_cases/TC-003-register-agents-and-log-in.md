# Test Case: Register Agents and log in

**Test Case ID:** TC-003
**Goal:** Agents are registered with unique names, each gets a key shown once, and only registered Agents with the right key can log in.
**Source:** Alternative flows of UC-002 and UC-003.
**Status:** Draft

Precondition: TC-001 steps 1 to 4 are done. The Administrator is logged in.

| # | Step | Description | Test data | Use case |
|---|---|---|---|---|
| 1 | Register an Agent | The Administrator registers an Agent, saves the shown key and confirms. | Name `Anna Muster` | [UC-002](../use_cases/UC-002-register-an-agent.md) |
| 2 | Name already used | The Administrator registers an Agent whose name differs only in upper and lower case. The system tells that the name is already used and asks again. | Name `anna muster` | [UC-002](../use_cases/UC-002-register-an-agent.md) |
| 3 | Name missing | The Administrator registers an Agent with an empty name. The system tells that the name is missing and asks again. | empty name | [UC-002](../use_cases/UC-002-register-an-agent.md) |
| 4 | Abort before the key is confirmed | The Administrator registers a further Agent, sees the key and aborts without confirming. The system removes everything it created for this Agent. | Name `Ben Beispiel` | [UC-002](../use_cases/UC-002-register-an-agent.md) |
| 5 | Log in with the aborted Agent | The tester tries to log in with the DID and the key that were shown in step 4. The system answers that the login failed. | DID and key of Ben Beispiel | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 6 | Log in with an unknown DID | The tester logs in with a DID that belongs to no registered Agent. The system answers with the same message as in step 5. | DID `did:rec:7d3f2a9e-4b1c-4e8a-9c52-1f6a0d8b3e47:no-such-agent` | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 7 | Log in with the wrong key | The tester logs in with the DID of Anna Muster and the key of the Administrator Agent. The system answers with the same message. | DID of Anna Muster, key of the Administrator Agent | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 8 | Answer a challenge twice | The tester logs in correctly with the DID and key of Anna Muster, records the answer to the challenge and sends the same answer a second time. The second attempt gets the same message and opens no session. | DID and key of Anna Muster | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 9 | Log in in the Note Producer | Anna Muster logs in with the DID and the key. The system shows her name and her DID. | DID and key of Anna Muster | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |
| 10 | Log in in the Desktop Producer | Anna Muster logs in with the DID and the location of her key file. The system shows her name and her DID. | DID of Anna Muster, key file | [UC-003](../use_cases/UC-003-log-in-with-an-agent-did.md) |

## Expected end state

- Exactly one Agent named Anna Muster exists besides the Administrator Agent. No Agent named Ben Beispiel exists.
- The message of steps 5 to 8 is the same and names no reason.
- Anna Muster has one session in the Note Producer and one in the Desktop Producer.
