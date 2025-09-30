# Tasks: [FEATURE NAME]

**Input**: Design documents from `/specs/[###-feature-name]/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → If not found: ERROR "No implementation plan found"
   → Extract: tech stack, libraries, structure
2. Load optional design documents:
   → data-model.md: Extract entities → model tasks
   → contracts/: Each file → contract test task
   → research.md: Extract decisions → setup tasks
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: contract tests, integration tests, IFRS compliance tests
   → Core: models, services, CLI commands, financial statement generators
   → Validation: trial balance validation, accounting equation checks, data integrity
   → AI: classification logic, explanation systems, audit trail generation
   → Integration: DB, middleware, logging, financial data security
   → Polish: unit tests, performance, docs, professional formatting
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness:
   → All contracts have tests?
   → All entities have models?
   → All endpoints implemented?
9. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 3.1: Setup
- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize [language] project with [framework] dependencies
- [ ] T003 [P] Configure linting and formatting tools

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**
- [ ] T004 [P] Contract test POST /api/trial-balance in tests/contract/test_trial_balance_upload.py
- [ ] T005 [P] Contract test GET /api/financial-statements/{id} in tests/contract/test_statements_get.py
- [ ] T006 [P] Integration test trial balance validation in tests/integration/test_tb_validation.py
- [ ] T007 [P] Integration test IFRS statement generation in tests/integration/test_ifrs_statements.py
- [ ] T008 [P] IFRS compliance test for balance sheet in tests/compliance/test_ifrs_balance_sheet.py
- [ ] T009 [P] Accounting equation validation test in tests/validation/test_accounting_equation.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)
- [ ] T010 [P] TrialBalance model in src/models/trial_balance.py
- [ ] T011 [P] AccountClassifier service in src/services/account_classifier.py  
- [ ] T012 [P] FinancialStatementGenerator in src/services/statement_generator.py
- [ ] T013 [P] CLI --validate-trial-balance in src/cli/validation_commands.py
- [ ] T014 POST /api/trial-balance endpoint with validation
- [ ] T015 GET /api/financial-statements/{id} endpoint
- [ ] T016 Trial balance validation with accounting equation check
- [ ] T017 AI explanation system for account classifications
- [ ] T018 Audit trail generation and logging

## Phase 3.4: Integration  
- [ ] T019 Connect FinancialStatementGenerator to secure DB
- [ ] T020 User authentication and authorization middleware
- [ ] T021 Financial data encryption and security headers
- [ ] T022 IFRS compliance validation middleware
- [ ] T023 Professional statement formatting and export (PDF/Excel/Word)

## Phase 3.5: Polish
- [ ] T024 [P] Unit tests for account classification in tests/unit/test_classification.py
- [ ] T025 [P] Unit tests for audit trails in tests/unit/test_audit_trails.py
- [ ] T026 Performance tests for large trial balances (<5s processing)
- [ ] T027 [P] Update financial API documentation
- [ ] T028 Professional statement formatting validation
- [ ] T029 Run end-to-end financial statement generation tests

## Dependencies
- Tests (T004-T007) before implementation (T008-T014)
- T008 blocks T009, T015
- T016 blocks T018
- Implementation before polish (T019-T023)

## Parallel Example
```
# Launch T004-T007 together:
Task: "Contract test POST /api/users in tests/contract/test_users_post.py"
Task: "Contract test GET /api/users/{id} in tests/contract/test_users_get.py"
Task: "Integration test registration in tests/integration/test_registration.py"
Task: "Integration test auth in tests/integration/test_auth.py"
```

## Notes
- [P] tasks = different files, no dependencies
- Verify tests fail before implementing
- Commit after each task
- Avoid: vague tasks, same file conflicts

## Task Generation Rules
*Applied during main() execution*

1. **From Contracts**:
   - Each contract file → contract test task [P]
   - Each endpoint → implementation task
   - Financial endpoints → IFRS compliance test task [P]
   
2. **From Data Model**:
   - Each entity → model creation task [P]
   - Financial entities → validation task [P]
   - Relationships → service layer tasks
   
3. **From User Stories**:
   - Each story → integration test [P]
   - Financial workflows → audit trail test [P]
   - Quickstart scenarios → validation tasks

4. **Financial Domain Additions**:
   - Trial balance handling → accounting equation validation task
   - Account classification → AI explanation task
   - Statement generation → professional formatting task
   - Data security → encryption and access control tasks

5. **Ordering**:
   - Setup → Tests → Models → Validation → Services → AI → Integration → Polish
   - IFRS compliance tests run parallel with contract tests
   - Dependencies block parallel execution

## Validation Checklist
*GATE: Checked by main() before returning*

- [ ] All contracts have corresponding tests
- [ ] All entities have model tasks
- [ ] All tests come before implementation
- [ ] Parallel tasks truly independent
- [ ] Each task specifies exact file path
- [ ] No task modifies same file as another [P] task
- [ ] Financial validation tasks included for all data processing
- [ ] IFRS compliance tests created for all statement generation
- [ ] AI explanation tasks paired with classification logic
- [ ] Audit trail generation included for all financial operations
- [ ] Professional formatting tasks for all statement outputs