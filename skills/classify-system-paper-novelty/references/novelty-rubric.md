# Systems Paper Novelty Rubric

Use this rubric to classify the primary contribution of a systems paper. The level describes the paper's conceptual novelty, not paper quality, engineering effort, citation impact, or evaluation scale.

## Level 1 - Seminal Abstraction

The paper defines a new way for an operating system, runtime, compiler, storage layer, network stack, or distributed system to represent or virtualize hardware resources.

Core question: What is the resource, and how should the system see it?

Strong indicators:
- Introduces a new resource abstraction, virtual hardware interface, naming model, protection model, memory model, execution model, or persistent system object.
- Changes the boundary between physical entities and the system interface exposed to software.
- Makes later mechanisms and policies possible by redefining the object being managed.
- The paper's main contribution would still matter even before a particular scheduler, allocator, or optimization is chosen.

Do not assign Level 1 when:
- The paper uses an existing abstraction and mainly changes the implementation.
- The "abstraction" is only an API wrapper for a specific product or workload.
- The contribution is a model for evaluation or prediction rather than a system-facing representation of resources.

## Level 2 - Seminal Mechanism

The paper introduces a foundational mechanism, primitive, protocol, or low-level technique that enables a hardware or system operation that was previously unavailable, impractical, unsafe, or too expensive.

Core question: How can the system perform an operation that was not previously feasible?

Strong indicators:
- Provides a new primitive for isolation, communication, synchronization, persistence, recovery, migration, memory management, I/O, storage, networking, or accelerator control.
- Enables multiple higher-level policies or systems, rather than solving only one scheduling or tuning problem.
- The central contribution is a capability or operation, not the rule for choosing among alternatives.
- Often appears as a reusable mechanism in later systems.

Do not assign Level 2 when:
- The mechanism is standard and the novelty is deciding when or where to use it.
- The paper mainly combines known mechanisms into an architecture.
- The mechanism is a workload-specific optimization whose usefulness is narrow and mostly engineering-driven.

## Level 3 - Seminal Policy

The paper proposes an arbitration strategy or algorithm over existing abstractions and mechanisms. It decides which entity gets a resource, when an action happens, where data or work is placed, what to evict, or how to tune a tradeoff.

Core question: Which option should the system choose, and when?

Strong indicators:
- Main contribution is a scheduling, allocation, placement, replacement, replication, batching, admission-control, caching, routing, load-balancing, or optimization algorithm.
- The paper assumes existing primitives and improves decisions over them.
- The value comes from objectives, constraints, heuristics, learning models, or provable decision procedures.
- Evaluation compares policy choices under realistic workloads.

Do not assign Level 3 when:
- The paper's main contribution is a new resource interface or hardware virtualization model.
- The algorithm is a small tuning rule inside a broader integration paper.
- The policy is only one component of a workload-specific implementation whose novelty is mostly system assembly.

## Level 4 - Architecture and Optimization

The paper integrates known abstractions, mechanisms, and policies into a runnable system, or performs targeted optimization for a specific workload, platform, deployment constraint, or application class.

Core question: How are known pieces engineered together for this target, and what is optimized?

Strong indicators:
- Builds an end-to-end system architecture around mostly known abstractions and mechanisms.
- Adapts existing ideas to a concrete domain such as LLM inference, GPU serving, serverless platforms, storage engines, distributed training, edge computing, or cloud operations.
- Main novelty is performance engineering, coordination across components, specialization, reducing overhead, or improving practicality.
- The contribution is valuable but depends heavily on workload assumptions or platform details.

Do not assign Level 4 when:
- The paper clearly introduces a general abstraction, primitive, or policy that is separable from the integrated system.
- The system architecture is only an evaluation vehicle for a more fundamental contribution.

## Decision Procedure

1. Write a one-sentence primary contribution: "This paper primarily contributes ..."
2. Ask whether that sentence names a new system-facing resource representation. If yes, Level 1.
3. Otherwise ask whether it names a new enabling primitive or mechanism. If yes, Level 2.
4. Otherwise ask whether it names a decision algorithm over existing components. If yes, Level 3.
5. Otherwise classify as Level 4 if it mainly integrates, specializes, or optimizes.

If a paper contains multiple contributions, classify by the contribution that the paper positions as central and that is most defensible from the text. Mention secondary levels in the rationale.

## Evidence Checklist

Collect evidence from:
- Title and abstract: named system, abstraction, mechanism, or policy.
- Introduction: problem framing and contribution bullets.
- Background: what is treated as existing.
- Design section: new interfaces, primitives, algorithms, and architecture boundaries.
- Implementation: whether novelty is mostly engineering realization.
- Evaluation: whether experiments validate a general primitive or a targeted optimization.
- Related work: what the authors distinguish from prior work.

## Borderline Rules

- "First system to do X" is not automatically Level 1 or Level 2. Determine whether X required a new abstraction or mechanism, or mainly integration.
- A paper with a clever scheduler for GPUs, storage, networks, or memory is usually Level 3 unless it redefines the resource interface itself.
- A paper about LLM inference, model serving, or accelerator utilization is usually Level 4 when it composes known batching, caching, scheduling, memory management, or quantization ideas for that workload.
- A new API can be Level 1 only if it changes the system's resource model. A convenience API or framework facade is usually Level 4.
- A hardware feature alone is not Level 2 unless the paper contributes the system mechanism that makes it usable or safe.
- A formal model is not Level 1 unless it becomes the operational abstraction through which the system manages resources.

## Confidence Labels

Use `High` when the abstract, introduction, and design all point to the same level.
Use `Medium` when the paper has mixed contributions or only partial text is available.
Use `Low` when extraction quality is poor, the paper is unavailable, or the classification depends on outside knowledge.
