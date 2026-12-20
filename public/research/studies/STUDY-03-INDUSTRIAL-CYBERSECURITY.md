# Study 03 — Industrial Cybersecurity and Resilience

**Status:** Research design
**Version:** 0.1
**Study type:** Documentary, architectural and authorised observational research

## 1. Research question

How do industrial organisations manage cyber risk across IT, OT, engineering workstations, industrial networks, software supply chains and remote support, and how do those arrangements affect safety, availability, integrity and recovery?

## 2. Assessment domains

- Asset inventory and ownership.
- IT/OT network boundaries and segmentation.
- Identity, privileged access and remote connectivity.
- Engineering workstations and configuration integrity.
- PLC, RTU, SCADA and HMI security controls.
- MES, ERP and production data interfaces.
- Software procurement, updates and supplier access.
- Logging, monitoring, detection and incident response.
- Backup integrity, restoration and recovery exercises.
- Safety consequences and operational continuity.
- AI agents, model supply chains, tools and delegated authority.

## 3. Incident analysis method

For each public incident, record the event date, discovery date, disclosure date, affected organisation and sector, reported initial access, affected assets, observed consequences, response and recovery, sources, confidence and unresolved questions.

Distinguish the first known compromise from the first known customer infection. Do not claim a PLC, SCADA or other OT compromise unless evidence supports that conclusion. Clearly separate confirmed facts, attributed reporting, analytical interpretation and unknowns.

## 4. Autonomous-system security

Examine risks including manipulated telemetry, prompt or instruction injection through untrusted data, excessive tool permissions, credential exposure, compromised model or software dependencies, unauthorised self-modification, assurance-layer compromise and cascading dependency failures.

The assurance layer must not rely solely on the same model, credentials, runtime or infrastructure as the improvement agent. Production execution must have a safe operating mode independent of the availability of the autonomous improvement function.

## 5. Research safety and scope

This study is not permission to test live industrial systems. No scanning, exploitation, controller interaction, credential testing or configuration change may occur without explicit written authorisation, an approved scope, operational safety planning and appropriate competence. Initial work should prioritise public incident reports, standards, documentary evidence and non-intrusive observation.

## 6. Outputs

- Industrial trust-boundary and dependency framework.
- Threat and failure scenarios at an appropriate abstraction level.
- Incident analysis reports with source and confidence records.
- Resilience and recovery assessment framework.
- Recommendations mapped to applicable standards and operational context.

## 7. Limitations

Public incident reporting is often incomplete. Absence of public evidence is not proof that an event did not occur. Security findings are context-dependent and must not be generalised across all plants, vendors or countries without evidence.
