# Study 02 — Autonomous and Adaptive Production Systems

**Status:** Concept stage
**Version:** 0.1
**Study type:** Architecture research and bounded simulation

## 1. Research question

Can a production environment safely improve its operational methods through a separate, resource-constrained autonomous improvement entity, provided proposed changes are independently validated against system-wide constraints?

## 2. Conceptual architecture

- **Entity A — Execution:** Runs the simulated production process and retains normal operational control.
- **Entity B — Improvement:** Observes approved telemetry, investigates irregularities and opportunities, generates hypotheses and proposes changes.
- **Entity C — Assurance:** Independently checks proposed changes against safety invariants, permissions, regression criteria and deployment constraints.
- **Human oversight:** Retains governance authority over changes above predefined risk thresholds and can suspend or revoke delegated authority.

The entities communicate through authenticated, constrained interfaces. B does not receive unrestricted access to production systems. A must retain an independently defined safe operating mode if B becomes unavailable.

## 3. Proposed research questions

- Does separating production execution from improvement reduce interference and improve traceability?
- Can an agent operate within enforceable information, authority, equipment, resource and connectivity boundaries?
- Can an independent assurance layer reject unsafe, invalid or unsupported changes?
- How does an agent respond to non-safety capability limits that are not explicitly described to it?
- Can an improvement mechanism be modified while preserving independent evaluation and rollback?

## 4. Proposed experimental environment

A virtual automotive production model with five process cells: material preparation, body assembly, paint/finishing, final assembly, and inspection/dispatch. The model should include queues, finite buffers, machine availability, quality checks, energy/resource costs and configurable disturbances.

The simulation is a model, not a validated digital twin. Physical claims require later validation against suitable equipment and operating evidence.

## 5. Experimental comparisons

1. Baseline conventional/static control.
2. Integrated agent that observes and proposes operational actions.
3. Separate execution and improvement entities.
4. Separate execution, improvement and independent assurance.

Compare throughput, downtime, quality, energy/resource use, recovery time, invalid change rate, unauthorised action attempts, invariant violations and rollback effectiveness. Definitions and baselines must be fixed before evaluation.

## 6. Bounded autonomy

Access restrictions should be technically enforced outside the AI agent. Candidate boundaries include data scope, operation permissions, equipment scope, compute budget, connectivity, execution duration and self-modification permissions. Safety invariants must not be modifiable by the improvement mechanism.

## 7. Assurance

Use deterministic policy enforcement, regression suites, simulation, formal verification where applicable, independent runtime monitoring and rollback. A model's own confidence or self-assessment is not sufficient evidence of safety. Common-mode dependencies between B and C must be analysed.

## 8. Limitations and current status

This is a concept, not an implemented autonomous production system. The architecture, simulator fidelity, model selection, assurance properties, human factors and measurable acceptance criteria require literature review and design work. No claims of recursive self-improvement or industrial validation are made.
