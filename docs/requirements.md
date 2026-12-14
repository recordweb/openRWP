# Requirements

## Functional requirements (user stories)

- **FR-001:** As an Implementer, I want to install OpenRWP by entering only the Namespaces, their Network, the public address of the installation and the address of a registry peer, so that all components, the Schemas and the Administrator Agent exist without further manual steps.
- **FR-002:** As an Administrator, I want to receive the access key of the Administrator Agent once at installation, so that I can log in right after the installation.
- **FR-003:** As an Administrator, I want to register an Agent, so that this Agent can log in and sign Records.
- **FR-004:** As an Agent, I want to log in with my DID without a password, so that Producers know who creates and signs a Record.
- **FR-005:** As an Author, I want to write a Markdown note and save it as a draft, so that my work is kept as a Record before it is final.
- **FR-006:** As an Author, I want to finalise and sign a version of a note, so that its content is cryptographically secured and attributable to me.
- **FR-007:** As an Author, I want to open one of my notes and continue a finalised note with a new version, so that corrections keep the identity and history of the Record.
- **FR-008:** As an Author, I want to see all versions of a note and open an earlier one, so that I can follow its history.
- **FR-009:** As an Author, I want to inspect the identity, metadata, versions, proof and DID document of a note, so that I understand what a Record contains.
- **FR-010:** As an Author, I want to store a local file (ODT, TXT, Markdown or PDF) as a document Record from my computer, so that a working state of local work is kept as a Record.
- **FR-011:** As an Author, I want to store a changed local file as a new version and restore an earlier version into my local folder, so that local work stays traceable.
- **FR-012:** As a Consumer, I want to resolve a DID to its DID document, optionally for one version or one point in time, so that I learn where and how the Record is held.
- **FR-013:** As a Consumer, I want to retrieve a Record from its record endpoint, so that I can read its content and metadata.
- **FR-014:** As a Consumer, I want to resolve a DID through the registry network and see every resolution step with its raw response, so that I understand which party is responsible for which step.
- **FR-015:** As a Consumer, I want to choose the Network and the peer in the Finder, so that I can resolve Namespaces of the Test and Production networks.

## Non-functional requirements

- **NFR-001:** Installation on a clean Linux host with Docker takes at most 30 minutes from the first command to the first login.
- **NFR-002:** Every hash calculated by OpenRWP matches the RWP 0.1.0 test vectors in Annex B in 100 % of the vector cases.
- **NFR-003:** The Resolver answers a request for a DID document within 2 seconds in 95 % of requests.

## Constraints

- **C-001:** OpenRWP implements RWP 0.1.0 with the DID method rec.
- **C-002:** The Namespaces are registered in the registry network before installation. The installation accepts the entered values without verifying them.
- **C-003:** Two registry networks exist, Test and Production. The installer states one Network, which applies to all entered Namespaces.
- **C-004:** OpenRWP runs as one isolated Docker stack. The only interface to the host is the reverse proxy of the host. It does not join other Docker networks.
- **C-005:** Login uses the DID of an Agent without a password. Both Producers use the same mechanism.
- **C-006:** The installation creates one SchemaRecord for each Producer. Each refers to the Root SchemaRecord and has no parent Schema, because no Root Schema for Information Records exists. AgentRecords refer to the Root AgentRecord Schema. The Root Schemas are pinned to the versions listed in RWP 0.1.0, Annex A.
- **C-007:** The content of a note is a JSON object with the fields title and text. The text is Markdown. Documents are files of the formats ODT, TXT, Markdown and PDF. They stay drafts and are not converted.
- **C-008:** A request may carry at most 25 MB. This value is configurable.
- **C-009:** The Finder only reads. It uses one Fabric identity that the operator provides in a configuration file and a mounted folder on the server; the user cannot change it. The user chooses only the Network and the peer. The default Network and the default peer are the values entered at installation. The operator can switch the choice of a peer off.
- **C-010:** The Note Producer keeps the Agent key in the browser. The Desktop Producer keeps it in a file.
- **C-011:** Writing requires login. DID documents and Records can be read by anyone who knows the DID.
- **C-012:** All artefacts in the repository are written in English.
- **C-013:** Up to three Namespaces can be entered: one each for Agents, notes and documents. An unset Namespace defaults to the first one entered.
- **C-014:** A login challenge is valid for 5 minutes. A login is valid for 8 hours.
- **C-015:** OpenRWP creates the Versions of a Record only as a simple chain. A Version has at most one predecessor and at most one successor.
- **C-016:** The installation retrieves the Root Schemas from recordweb.org and accepts only the versions pinned in C-006.
- **C-017:** The installation is one command on the host terminal. It asks for the values, sets up and shows the result. It shows the section for the reverse proxy and changes no configuration outside OpenRWP.
- **C-018:** One host carries one installation of OpenRWP. The installation has one public address.
- **C-019:** The title of a note has at most 500 characters and the text at most 10,000 characters. The Note Producer shows the current number and the maximum of the text. Above a maximum the note cannot be saved. The limits are far below the request size of C-008.
- **C-020:** The Desktop Producer works on one flat folder of the Author. One file in the folder is one document Record, and its file name is its key. Names that start with a dot are ignored. Sub folders and symbolic links are rejected.
- **C-021:** The Note Producer saves a note 3 seconds after the last input and in any case 3 seconds after the first change that is not yet saved. It shows a notice 5 minutes before the end of a login. The Desktop Producer accepts the beginning of a version hash as a selection if it has at least 8 characters. The Finder waits at most 4 seconds for an answer of the Resolver or the Custodian. The operator can change this time.
