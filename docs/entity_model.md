# Entity Model

Records, Versions, DID documents and Proofs follow RWP 0.1.0. This model lists only what OpenRWP adds, and names the RWP chapter for the rest.

Hash notation: inside a DID a hash is 64 lowercase hexadecimal characters without prefix. In all fields of a Record, Version and DID document a hash is the prefix `sha256:` followed by the same 64 characters (RWP 0.1.0, chapters 3.4 and 4.6).

```mermaid
erDiagram
    INSTALLATION ||--|| AGENT : "creates administrator"
    INSTALLATION ||--|{ SCHEMA_RECORD : "creates"
    AGENT ||--|{ SIGNING_KEY : "holds"
    AGENT ||--o{ LOGIN_CHALLENGE : "answers"
    AGENT ||--o{ SESSION : "opens"
    AGENT ||--o{ RECORD : "owns"
    RECORD }o--|| SCHEMA_RECORD : "is typed by"
    RECORD ||--|{ DID_DOCUMENT_VERSION : "is described by"
    RECORD ||--o{ VERSION : "contains"
    VERSION ||--|{ REPRESENTATION : "has"
    VERSION ||--o{ PROOF : "carries"
    VERSION }o--o| VERSION : "has parent"
    PROOF }o--|| SIGNING_KEY : "is made with"
    DID_DOCUMENT_VERSION }o--o| DID_DOCUMENT_VERSION : "follows"
    LOCAL_LINK }o--|| RECORD : "binds file to"
    RESOLUTION_RUN ||--|{ RESOLUTION_STEP : "consists of"
```

## Installation

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| agentNamespace | Namespace (UUID) | Yes | Canonical lowercase UUID version 4 (RWP 4.4) |
| noteNamespace | Namespace (UUID) | No | Same form; defaults to agentNamespace |
| documentNamespace | Namespace (UUID) | No | Same form; defaults to agentNamespace |
| network | Enum: test, production | Yes | One value for all three Namespaces (C-003); default Network of the Finder |
| publicAddress | URL | Yes | A complete web address; one address for the installation (C-018) |
| registryPeer | host and port | Yes | Form `host:port`; default peer of the Finder (C-009); not checked for an answer at installation |
| rootSchemaVersions | List of pinned versionHash | Yes | Fixed to RWP 0.1.0, Annex A, table of Root Schemas (C-006) |

## Agent

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| did | DID | Yes | Record DID of the AgentRecord in agentNamespace |
| name | String | Yes | AgentRecord field `name` (RWP 12.1); unique among registered Agents, compared without regard to upper or lower case (UC-002) |
| agentType | Enum | Yes | Always `person` in this version (UC-002); RWP 12.1 allows organization, person, softwareAgent |
| role | Enum: administrator, author | Yes | The installation creates exactly one administrator; every Agent registered in UC-002 is an author |
| blocked | Boolean | No | Not used in this version |

An Agent is described by an AgentRecord whose type is the Root AgentRecord Schema (C-006). The Administrator Agent is the owner of every AgentRecord and of both Schema Records.

## Signing Key

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| id | DID URL | Yes | Fragment of the Agent DID (RWP 3.1, verificationMethod) |
| publicKey | Multibase string | Yes | Ed25519 key, prefix `z` (RWP 12.3) |
| location | Enum: browser, file | Yes | Note Producer: browser; Desktop Producer: file (C-010) |

The private key never appears in any Record. The public key is listed in the DID document of the Agent in `verificationMethod`, in `assertionMethod` (Proofs of Versions) and in `capabilityInvocation` (Proofs of DID document versions) (RWP 3.1, 3.5, 7.7).

## Login Challenge

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| agentDid | DID | Yes | Refers to a registered Agent |
| nonce | String | Yes | Used at most once |
| issuedAt | ISO 8601 | Yes | |
| expiresAt | ISO 8601 | Yes | Later than issuedAt; duration see C-014 |

## Session

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| agentDid | DID | Yes | Refers to a registered Agent |
| openedAt | ISO 8601 | Yes | |
| expiresAt | ISO 8601 | Yes | Later than openedAt; duration see C-014 |

## Record

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| did | DID | Yes | Namespace of the matching Installation setting; recordId unique within the Namespace (RWP 4.2) |
| recordKind | Enum: agent, schema, note, document | Yes | Derived from the SchemaRecord that types the Record |
| metadata | Object | Yes | Core metadata per RWP 5.1; `transit` is `internal` for all kinds |
| payload | List of Version | No | Empty while the DID is reserved (RWP 3.8) |
| recordHash | Hash | Yes | Per RWP 7.2; recalculated after every change |
| status | Enum: reserved, draft, finalised | Yes | Derived: reserved without Version; finalised if at least one Version is finalised |

Notes use the SchemaRecord for notes, documents the SchemaRecord for documents, Agents the Root AgentRecord Schema. A reserved DID has a DID document but no Record: its record endpoint answers that there is no Record yet and returns no Record (RWP 3.8).

## Schema Record

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| did | DID | Yes | Record DID in the Namespace of the Producer it serves |
| displayName | String | Yes | RWP 13.1 |
| allowedStates | List | Yes | Notes: draft, finalized. Documents: draft |
| payloadFormats | Object | Yes | Notes: application/json in both states. Documents: ODT, TXT, Markdown and PDF in draft (C-007) |
| jsonSchema | Object | Yes | RWP 13.1. Notes: the schema of the Note Content. Documents: carry no JSON content |
| signaturePolicy | Enum | Yes | Notes: owner. Documents: none |
| recordType | DID | Yes | DID of the Root SchemaRecord; no subClassOf (C-006) |

The installation creates one Schema Record for notes and one for documents, and finalises both.

## Note Content

The content of a note is one JSON object. It is the content of the single Representation of every Version of the note.

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| title | String | Yes | At most the maximum of C-019; may be empty. Follows the first line of the text until the Author changes it (UC-004) |
| text | String | Yes | Markdown; at most the maximum of C-019; may be empty |

No other fields are allowed. The title is part of the Version and therefore covered by the Proof.

## Version

Fields per RWP 6.1 (versionHash, state, parents, createdAt, modifiedAt, proof, representations). OpenRWP adds:

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| versionReason | String | No | Free text of the Author; not covered by the versionHash and therefore not by the Proof (RWP 7.3) |
| parents | List of Hash | Yes | Empty for the first Version of a Record; otherwise exactly one Hash, the latest Version of the Record. OpenRWP creates no branches and no merges (C-015). No cycle (RWP 6.8.1) |
| state | Enum | Yes | Notes: draft or finalized. Documents: draft only (C-007) |

A draft Version may change (RWP 6.7.1). For a note, saving a draft replaces its Representation and recalculates contentHash, versionHash and recordHash. A new draft Version of a note arises only after a Version was finalised. For a document, every storing creates a new draft Version with the latest Version as parent. The earlier drafts stay unchanged.

## Representation

Fields per RWP 6.2. OpenRWP uses exactly one Representation per Version.

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| format | MIME type | Yes | Notes: application/json. Documents: the media type of the file (ODT, TXT, Markdown or PDF), taken from the file extension |
| content | JSON value or String | Yes | Notes: the Note Content. Documents: bytes as Base64 with padding; at most the request size of C-008 |
| contentHash | Hash | Yes | Per RWP 7.4 |
| primary | Boolean | Yes | true |
| role | String | No | `source` |

## Proof

Fields per RWP 7.7 (type DataIntegrityProof, cryptosuite eddsa-jcs-2022, created, verificationMethod, proofPurpose, proofValue).

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| proofPurpose | String | Yes | `assertionMethod` for Versions |
| verificationMethod | DID URL | Yes | A Signing Key of the owner Agent that is in the current DID document |

Only finalised Versions carry a Proof.

## DID Document Version

Fields per RWP 3.1 (context, id, recordEndpoint, created, updated, currentVersionHash, previousVersionHash, proof, controller, verificationMethod). OpenRWP adds:

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| versionHash | Hash | Yes | Per RWP 3.4, including proof |
| recordEndpoint | List of URL | Yes | Points to the Custodian of the same installation, built from publicAddress |
| controller | DID | Yes | The Agent DID that owns the Record |

A new DID document version arises when the DID is reserved, when the first Version is saved, and when a Version is finalised (RWP 3.3). The version that sets currentVersionHash carries a Proof with `proofPurpose` `capabilityInvocation` (RWP 3.5). Later drafts, also of documents, create no new DID document version.

## Local Link (Desktop Producer)

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| filePath | String | Yes | Name of the file in the flat working folder (C-020) |
| recordDid | DID | Yes | A document Record |
| lastVersionHash | Hash | Yes | Latest Version of the Record that the Desktop Producer knows |
| lastContentHash | Hash | Yes | contentHash of that Version. A file whose content differs counts as changed (UC-009 BR-004) |

The Local Link is a cache in the home folder of the Author. The Custodian is authoritative.

## Resolution Run and Resolution Step (Finder, not stored)

| Attribute | Type | Required | Validation rule |
|---|---|---|---|
| inputDid | DID | Yes | Valid Record DID |
| network | Enum: test, production | Yes | Chosen in the Finder |
| peer | host and port | No | Defaults to the registry peer of the Installation (C-009) |
| stepNumber | Integer | Yes | 1 input, 2 registry lookup, 3 DID document, 4 Record |
| rawResponse | Text | Yes | Unmodified response of the step |
| outcome | Enum: success, failure, reserved | Yes | `reserved`: the DID has a DID document but no Record yet (RWP 3.8); only possible in step 4 |
