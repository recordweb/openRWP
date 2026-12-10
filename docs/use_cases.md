# Use Case Overview: OpenRWP

The source of the diagram is [use_cases.puml](use_cases.puml). This page shows the same content in a form that GitHub displays directly. When changing one file, change both.

Legend: solid line = the actor triggers the use case. Dashed line = the actor receives a result or takes part.

```mermaid
flowchart LR
    A1(["Implementer"])
    A2(["Administrator"])
    A3(["Author"])
    A4(["Consumer"])
    subgraph SYS["OpenRWP"]
        UC001["UC-001<br/>Install OpenRWP"]
        UC002["UC-002<br/>Register an Agent"]
        UC003["UC-003<br/>Log in with an Agent DID"]
        UC004["UC-004<br/>Write a note"]
        UC005["UC-005<br/>Continue a note"]
        UC006["UC-006<br/>Finalise and sign a note"]
        UC007["UC-007<br/>Inspect a note"]
        UC008["UC-008<br/>Store a local document"]
        UC009["UC-009<br/>Store a new version of a document"]
        UC010["UC-010<br/>Restore a version of a document"]
        UC011["UC-011<br/>Resolve a DID document"]
        UC012["UC-012<br/>Retrieve a Record"]
        UC013["UC-013<br/>Follow a DID through the registry network"]
    end
    A1 --> UC001
    A2 -.-> UC001
    A2 --> UC002
    A2 --> UC003
    A3 --> UC003
    A3 --> UC004
    A3 --> UC005
    A3 --> UC006
    A3 --> UC007
    A3 --> UC008
    A3 --> UC009
    A3 --> UC010
    A4 --> UC011
    A4 --> UC012
    A4 --> UC013
```

## Use Cases

| ID | Name | Trigger | Recipients/Participants |
|---|---|---|---|
| UC-001 | Install OpenRWP | Implementer | Administrator |
| UC-002 | Register an Agent | Administrator | |
| UC-003 | Log in with an Agent DID | Author, Administrator | |
| UC-004 | Write a note | Author | |
| UC-005 | Continue a note | Author | |
| UC-006 | Finalise and sign a note | Author | |
| UC-007 | Inspect a note | Author | |
| UC-008 | Store a local document | Author | |
| UC-009 | Store a new version of a document | Author | |
| UC-010 | Restore a version of a document | Author | |
| UC-011 | Resolve a DID document | Consumer | |
| UC-012 | Retrieve a Record | Consumer | |
| UC-013 | Follow a DID through the registry network | Consumer | |
