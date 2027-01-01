---
layout: post
permalink: /
title: "Test Draft"
labels: 
draft: true
post: 3866923941588165441
---

### Inline Math
The time complexity of Merge Sort is $O(n \log n)$, and Einstein's equation is $E = mc^2$.

### Block Equations

**Quadratic Formula:**
$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

**Summation (Series):**
$$\sum_{i=1}^{n} i = \frac{n(n + 1)}{2}$$

**Normal Distribution (Greek letters & exponents):**
$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$$

**Matrix:**
$$A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$$

```mermaid
graph LR
    A[Client] --> B[API Gateway]
    B --> C{Auth Valid?}
    C -->|Yes| D[App Server]
    C -->|No| E[401 Unauthorized]
    D --> F[(Database)]
```

```mermaid
sequenceDiagram
    participant User
    participant Server
    participant DB

    User->>Server: GET /posts
    Server->>DB: SELECT * FROM posts
    DB-->>Server: Rows
    Server-->>User: 200 OK (JSON)
```

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Published: Publish
    Published --> Archived: Archive
    Archived --> [*]
```

<img src="images/test.jpg">