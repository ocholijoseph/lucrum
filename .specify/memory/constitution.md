<!--
Sync Impact Report:
- Version change: TEMPLATE → 1.0.0 (Initial constitution creation)
- New constitution: First version for Lucrum AI financial statement preparation app
- Core principles established: IFRS Compliance, Data Validation, AI Transparency, User-Guided Processing, Financial Accuracy
- Section additions: Compliance Standards, Data Security Standards  
- Templates requiring updates: ✅ All template files reviewed and aligned
- Follow-up TODOs: None - all placeholders filled
-->

# Lucrum Constitution

## Core Principles

### I. IFRS Compliance (NON-NEGOTIABLE)
All financial statements MUST comply with International Financial Reporting Standards (IFRS) and International Accounting Standards (IAS). Nigerian accounting practices MUST be incorporated where applicable. The system MUST correctly classify all balances into the 5 accounting elements: Assets (DR), Liabilities (CR), Capital (CR), Revenues (CR), and Expenditure (DR). Every output financial statement must be audit-ready and professionally formatted.

**Rationale**: Financial compliance is legally required and non-negotiable. Incorrect financial statements can result in legal liability, regulatory violations, and business failure.

### II. Data Validation & Integrity
Trial Balance uploads MUST be validated using the fundamental accounting equation: Σ(DR) = Σ(CR). The system MUST reject any file that fails this validation. All data transformations MUST maintain accounting integrity throughout processing. Automated validation MUST flag imbalances, missing disclosures, and incomplete information before statement generation.

**Rationale**: Financial data integrity is foundational to accounting accuracy. Invalid inputs produce unreliable outputs that can mislead stakeholders and violate fiduciary duties.

### III. AI Transparency & Explainability  
Every AI decision in classification, calculation, or statement preparation MUST be explainable and auditable. Users MUST be able to understand why accounts were classified in specific categories and how calculations were performed. The system MUST provide clear audit trails linking trial balance inputs to final statement outputs.

**Rationale**: Financial professionals require transparency for regulatory compliance, audit requirements, and professional accountability. Black-box AI decisions are unacceptable in financial contexts.

### IV. User-Guided Processing
The system MUST interactively collect missing information required for complete financial statements through guided prompts. Users MUST be prompted for notes to accounts, depreciation policies, tax rates, contingent liabilities, and other required disclosures. The system MUST NOT make assumptions about missing financial data without user confirmation.

**Rationale**: Complete financial statements require information beyond trial balances. Professional judgment and company-specific details can only be provided by qualified users, not inferred by AI.

### V. Financial Accuracy & Professional Standards
All calculations MUST be mathematically accurate and follow established accounting formulas. The system MUST apply accrual basis accounting principles, going concern assumptions, and faithful representation standards. Financial statements MUST be formatted according to professional presentation standards with proper headings, subtotals, and comparative information where applicable.

**Rationale**: Mathematical errors and unprofessional presentation undermine credibility and regulatory compliance. Financial statements represent legal documents requiring precision and professional formatting.

## Compliance Standards

The system MUST generate complete IFRS-compliant financial statement sets including:
- Statement of Financial Position (Balance Sheet)  
- Statement of Profit or Loss and Other Comprehensive Income
- Statement of Changes in Equity
- Statement of Cash Flows (with method selection and required transaction data collection)
- Notes to Financial Statements (with comprehensive disclosure requirements)

All statements MUST include proper comparative information, accounting policies, and required disclosures per IFRS standards. The system MUST maintain a checklist of required disclosures and flag incomplete statements.

## Data Security Standards

Financial data MUST be handled with enterprise-grade security. All trial balance uploads and generated statements MUST be encrypted in transit and at rest. User access MUST be authenticated and authorized. The system MUST provide secure export capabilities for PDF, Excel, and Word formats. Data retention and deletion policies MUST comply with financial record-keeping regulations.

Processing logs MUST be maintained for audit purposes while protecting sensitive financial information through appropriate anonymization and access controls.

## Governance

This constitution supersedes all other development practices and architectural decisions. All features, AI models, and system capabilities MUST comply with these principles without exception. 

Amendments require:
1. Documentation of proposed changes with business justification
2. Impact analysis on IFRS compliance and financial accuracy  
3. Validation that changes maintain professional accounting standards
4. Updated implementation guidelines and validation procedures

Complexity that violates simplicity principles MUST be justified by specific IFRS requirements or financial accuracy needs. The system prioritizes correct financial output over technical elegance where conflicts arise.

All code reviews and system validations MUST verify constitutional compliance before deployment. Financial accuracy takes precedence over performance optimization, user experience convenience, or technical preferences.

**Version**: 1.0.0 | **Ratified**: 2025-09-29 | **Last Amended**: 2025-09-29