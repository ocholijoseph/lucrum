
# Implementation Plan: AI-Powered Financial Statement Generator (Lucrum)

**Branch**: `001-specify-prompt-for` | **Date**: 2025-09-29 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `C:\Users\Master\Desktop\lucrum\specs\001-specify-prompt-for\spec.md`

## Execution Flow (/plan command scope)
```
1. Load feature spec from Input path
   → If not found: ERROR "No feature spec at {path}"
2. Fill Technical Context (scan for NEEDS CLARIFICATION)
   → Detect Project Type from file system structure or context (web=frontend+backend, mobile=app+api)
   → Set Structure Decision based on project type
3. Fill the Constitution Check section based on the content of the constitution document.
4. Evaluate Constitution Check section below
   → If violations exist: Document in Complexity Tracking
   → If no justification possible: ERROR "Simplify approach first"
   → Update Progress Tracking: Initial Constitution Check
5. Execute Phase 0 → research.md
   → If NEEDS CLARIFICATION remain: ERROR "Resolve unknowns"
6. Execute Phase 1 → contracts, data-model.md, quickstart.md, agent-specific template file (e.g., `CLAUDE.md` for Claude Code, `.github/copilot-instructions.md` for GitHub Copilot, `GEMINI.md` for Gemini CLI, `QWEN.md` for Qwen Code or `AGENTS.md` for opencode).
7. Re-evaluate Constitution Check section
   → If new violations: Refactor design, return to Phase 1
   → Update Progress Tracking: Post-Design Constitution Check
8. Plan Phase 2 → Describe task generation approach (DO NOT create tasks.md)
9. STOP - Ready for /tasks command
```

**IMPORTANT**: The /plan command STOPS at step 7. Phases 2-4 are executed by other commands:
- Phase 2: /tasks command creates tasks.md
- Phase 3-4: Implementation execution (manual or via tools)

## Summary
Build an AI-powered application that prepares complete IFRS-compliant financial statements from trial balance uploads. The system validates trial balance data using accounting equations, classifies accounts into 5 accounting elements using built-in chart of accounts, interactively collects required disclosures, and generates professional financial statements with audit trails. Key clarifications: professional user verification required, 10-second processing performance target, permanent data retention for compliance, and default indirect method for cash flow statements.

## Technical Context
**Language/Version**: Python 3.11+ (for AI/ML libraries and financial calculations)  
**Primary Dependencies**: FastAPI (web framework), pandas/numpy (data processing), scikit-learn (AI classification), SQLAlchemy (database ORM), pydantic (data validation)  
**Storage**: PostgreSQL (enterprise financial data with ACID compliance and audit logging)  
**Testing**: pytest (unit/integration testing), OpenAPI contract testing  
**Target Platform**: Linux server (cloud deployment for enterprise security)
**Project Type**: web (backend API + frontend UI for professional users)  
**Performance Goals**: <10 seconds trial balance processing, <3 seconds statement generation, 99.9% uptime  
**Constraints**: IFRS compliance mandatory, enterprise-grade security, permanent data retention, professional user verification  
**Scale/Scope**: Enterprise accounting firms, thousands of trial balances annually, multi-user concurrent access

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### IFRS Compliance Review
- [x] Feature maintains IFRS/IAS standards compliance
- [x] All financial calculations follow established accounting principles  
- [x] Data classifications align with 5 accounting elements (Assets DR, Liabilities CR, Capital CR, Revenues CR, Expenditure DR)
- [x] Output generates audit-ready financial statements

### Data Validation & Integrity
- [x] Input validation maintains accounting equation: Σ(DR) = Σ(CR)
- [x] No assumptions made about missing financial data without user confirmation
- [x] All data transformations preserve accounting integrity
- [x] Automated validation flags incomplete or invalid data

### AI Transparency & Explainability  
- [x] All AI decisions in classification/calculation are explainable
- [x] Audit trails link inputs to outputs
- [x] Users can understand why accounts were classified
- [x] No black-box financial decision making

### User-Guided Processing
- [x] Interactive collection of missing required disclosures
- [x] Guided prompts for notes, policies, and company-specific details
- [x] No financial assumptions without user validation
- [x] Professional judgment captured through user input

### Financial Accuracy & Professional Standards
- [x] Mathematical accuracy verified in all calculations
- [x] Professional presentation standards followed
- [x] Accrual basis and going concern principles applied
- [x] Proper formatting with headings, subtotals, comparative data

## Project Structure

### Documentation (this feature)
```
specs/[###-feature]/
├── plan.md              # This file (/plan command output)
├── research.md          # Phase 0 output (/plan command)
├── data-model.md        # Phase 1 output (/plan command)
├── quickstart.md        # Phase 1 output (/plan command)
├── contracts/           # Phase 1 output (/plan command)
└── tasks.md             # Phase 2 output (/tasks command - NOT created by /plan)
```

### Source Code (repository root)
```
backend/
├── src/
│   ├── models/
│   │   ├── trial_balance.py
│   │   ├── account.py
│   │   ├── financial_statement.py
│   │   ├── disclosure.py
│   │   └── audit_trail.py
│   ├── services/
│   │   ├── validation_service.py
│   │   ├── classification_service.py
│   │   ├── statement_generator.py
│   │   ├── disclosure_service.py
│   │   └── export_service.py
│   ├── api/
│   │   ├── endpoints/
│   │   │   ├── trial_balance.py
│   │   │   ├── statements.py
│   │   │   └── exports.py
│   │   └── middleware/
│   │       ├── auth.py
│   │       └── validation.py
│   └── core/
│       ├── config.py
│       ├── database.py
│       └── chart_of_accounts.py
└── tests/
    ├── contract/
    ├── integration/
    ├── unit/
    └── compliance/

frontend/
├── src/
│   ├── components/
│   │   ├── TrialBalanceUpload/
│   │   ├── AccountClassification/
│   │   ├── DisclosureForm/
│   │   ├── StatementPreview/
│   │   └── AuditTrail/
│   ├── pages/
│   │   ├── Dashboard.tsx
│   │   ├── Upload.tsx
│   │   ├── Review.tsx
│   │   └── Export.tsx
│   └── services/
│       ├── api.ts
│       ├── auth.ts
│       └── validation.ts
└── tests/
    ├── components/
    ├── integration/
    └── e2e/
```

**Structure Decision**: Web application architecture selected due to professional user interface requirements, file upload functionality, interactive disclosure collection, and statement preview capabilities. Backend provides secure API for financial data processing while frontend delivers professional accounting workflow interface.

## Phase 0: Outline & Research
1. **Extract unknowns from Technical Context** above:
   - For each NEEDS CLARIFICATION → research task
   - For each dependency → best practices task
   - For each integration → patterns task

2. **Generate and dispatch research agents**:
   ```
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. **Consolidate findings** in `research.md` using format:
   - Decision: [what was chosen]
   - Rationale: [why chosen]
   - Alternatives considered: [what else evaluated]

**Output**: research.md with all NEEDS CLARIFICATION resolved

## Phase 1: Design & Contracts
*Prerequisites: research.md complete*

1. **Extract entities from feature spec** → `data-model.md`:
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **Generate API contracts** from functional requirements:
   - For each user action → endpoint
   - Use standard REST/GraphQL patterns
   - Output OpenAPI/GraphQL schema to `/contracts/`

3. **Generate contract tests** from contracts:
   - One test file per endpoint
   - Assert request/response schemas
   - Tests must fail (no implementation yet)

4. **Extract test scenarios** from user stories:
   - Each story → integration test scenario
   - Quickstart test = story validation steps

5. **Update agent file incrementally** (O(1) operation):
   - Run `.specify/scripts/powershell/update-agent-context.ps1 -AgentType cursor`
     **IMPORTANT**: Execute it exactly as specified above. Do not add or remove any arguments.
   - If exists: Add only NEW tech from current plan
   - Preserve manual additions between markers
   - Update recent changes (keep last 3)
   - Keep under 150 lines for token efficiency
   - Output to repository root

**Output**: data-model.md, /contracts/*, failing tests, quickstart.md, agent-specific file

## Phase 2: Task Planning Approach
*This section describes what the /tasks command will do - DO NOT execute during /plan*

**Task Generation Strategy**:
- Load `.specify/templates/tasks-template.md` as base
- Generate tasks from Phase 1 design docs (contracts, data model, quickstart)
- Each API contract → contract test task [P] (3 contracts = 3 test tasks)
- Each entity → model creation task [P] (7 entities = 7 model tasks)
- Each user story from quickstart → integration test task (3 scenarios = 3 test tasks)
- Financial validation tasks for IFRS compliance [P] (5 validation tasks)
- AI explanation system tasks for transparency (2 AI tasks)
- Professional formatting and export tasks (3 export tasks)
- Implementation tasks to make all tests pass (8-10 implementation tasks)

**Ordering Strategy**:
- TDD order: Tests before implementation (constitutional requirement)
- Dependency order: Models → Services → API → Frontend → Export
- Financial domain order: Validation → Classification → Statement Generation → Export
- Mark [P] for parallel execution (independent files and constitutional compliance)
- IFRS compliance tests run parallel with contract tests

**Estimated Output**: 35-40 numbered, ordered tasks in tasks.md with strong focus on financial compliance testing

**IMPORTANT**: This phase is executed by the /tasks command, NOT by /plan

## Phase 3+: Future Implementation
*These phases are beyond the scope of the /plan command*

**Phase 3**: Task execution (/tasks command creates tasks.md)  
**Phase 4**: Implementation (execute tasks.md following constitutional principles)  
**Phase 5**: Validation (run tests, execute quickstart.md, performance validation)

## Complexity Tracking
*Fill ONLY if Constitution Check has violations that must be justified*

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |


## Progress Tracking
*This checklist is updated during execution flow*

**Phase Status**:
- [x] Phase 0: Research complete (/plan command)
- [x] Phase 1: Design complete (/plan command)
- [x] Phase 2: Task planning complete (/plan command - describe approach only)
- [ ] Phase 3: Tasks generated (/tasks command)
- [ ] Phase 4: Implementation complete
- [ ] Phase 5: Validation passed

**Gate Status**:
- [x] Initial Constitution Check: PASS
- [x] Post-Design Constitution Check: PASS
- [x] All NEEDS CLARIFICATION resolved
- [x] Complexity deviations documented (None - all constitutional requirements met)

---
*Based on Constitution v1.0.0 - See `.specify/memory/constitution.md`*
