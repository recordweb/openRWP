# Vision: OpenRWP

## Purpose

OpenRWP is a self-contained demonstrator of RecordWeb. Anyone can install it
on their own infrastructure and, by using it, understand how the RecordWeb
roles work together: what a Record contains, how it is identified, versioned,
finalised, signed, stored and resolved, and which questions an implementer
has to answer beforehand. It is not a production system and makes no
statement about access protection beyond a minimum against misuse.

## Actors

- Implementer: installs OpenRWP and learns how to integrate RecordWeb into an own application.
- Administrator: configures the installation and registers Agents.
- Author: creates and finalises Records with the Note Producer or the Desktop Producer.
- Consumer: resolves a Record by its DID and inspects every resolution step with the Finder.

## Core domain nouns

- Namespace: resolution scope of a DID, obtained outside OpenRWP and entered at installation.
- Network: the registry network (Test or Production) in which the Namespace is registered.
- Agent: a person or system that acts in OpenRWP, identified by an AgentRecord.
- AgentRecord: Record that describes an Agent and carries its public key.
- SchemaRecord: Record that defines a Record type; OpenRWP has one for each Producer.
- NoteRecord: Markdown Record created with the Note Producer.
- DocumentRecord: Record created with the Desktop Producer from a local file (ODT, TXT, Markdown or PDF).
- Version: immutable state of a Record, either draft or finalised.
- Proof: signature of an Agent over a finalised Version.
- DID document: resolvable description of a Record, kept as a chain of versions.
- Custodian: component that stores Records and Versions.
- Resolver: component that stores and serves DID documents.
- Finder: component that resolves a DID and shows each step.
- Agent Manager: component in which Agents are registered.

## System boundary

**In scope:**
- Desktop Producer (CLI), Note Producer, Custodian, Resolver, Finder, Agent Manager as one installable system.
- Creating, saving, finalising and signing Records.
- Version history of a Record.
- Resolution of any DID of a registered Namespace through the registry network.
- Installation from a Namespace, its Network and an Administrator Agent; Schemas and the rest follow automatically.
- Login of Agents by DID without password, one mechanism for both Producers.

**Out of scope:**
- Verifier, CaseRecord, AssertionRecord, ConformanceRecord, DeletionRecord, merge, issuance, referrers service.
- Android client.
- Registration of the Namespace in the registry network (precondition of the installation, not verified).
- Access protection beyond a minimum against misuse; no access policy model.
- Conversion of documents to an archival format (documents stay drafts).
- Key rotation and recovery.

## Success in 12 months

An implementer installs OpenRWP on own infrastructure with a Namespace,
its Network and an Administrator Agent. Within one session the implementer
registers an Agent, writes a Markdown note, finalises and signs it, resolves
its DID with the Finder, and sees DID document, Record, Versions and Proof.
The implementer can explain afterwards which role did what and can name the
decisions their own application must take. Other implementers use the
published installation guide without help from the authors.

## Existing process / system

The repository recordweb/openRWP contains a first demonstrator (Linux CLI
and Custodian with built-in resolver, based on an older RWP version) and
German working documents, now archived in docs/archive. The repository
recordweb/recordFinder contains the Finder; its content moves into OpenRWP
and the old repository is archived once everything runs. The target
specification is RWP 0.1.0 (DID method rec).
