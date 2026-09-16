``` mermaid
stateDiagram-v2
    direction LR
    classDef accept stroke:#e53935,stroke-width:3px,fill:none;

    [*] --> q0
    q' --> [*]

    class q' accept
```