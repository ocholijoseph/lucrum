# Data Model: AI-Powered Financial Statement Generator (Lucrum)

## Core Entities

### TrialBalance
**Purpose**: Represents a complete trial balance uploaded or entered by a user

**Fields**:
- `id`: UUID (primary key)
- `user_id`: UUID (foreign key to User)
- `company_name`: String(255) (required)
- `period_start`: Date (required)
- `period_end`: Date (required) 
- `total_debits`: Decimal(15,2) (calculated, must equal total_credits)
- `total_credits`: Decimal(15,2) (calculated, must equal total_debits)
- `status`: Enum[uploaded, validated, classified, processed, completed]
- `validation_errors`: JSON (nullable, stores validation issues)
- `created_at`: Timestamp
- `updated_at`: Timestamp

**Validation Rules**:
- `total_debits` MUST equal `total_credits` (accounting equation)
- `period_end` MUST be after `period_start`
- Status transitions: uploaded → validated → classified → processed → completed

**Relationships**:
- One-to-Many with Account
- One-to-Many with FinancialStatement
- One-to-Many with AuditTrail

### Account
**Purpose**: Individual account entry within a trial balance

**Fields**:
- `id`: UUID (primary key)
- `trial_balance_id`: UUID (foreign key, required)
- `account_code`: String(50) (nullable, user-provided)
- `account_name`: String(255) (required)
- `debit_amount`: Decimal(15,2) (nullable, positive values only)
- `credit_amount`: Decimal(15,2) (nullable, positive values only)
- `classification`: Enum[Asset, Liability, Capital, Revenue, Expenditure] (required after classification)
- `subcategory`: String(100) (e.g., "Current Asset", "Non-Current Liability")
- `ifrs_mapping`: String(50) (maps to standard chart of accounts)
- `is_mapped`: Boolean (false until user confirms classification)
- `created_at`: Timestamp

**Validation Rules**:
- Either `debit_amount` OR `credit_amount` must be non-null (not both)
- `debit_amount` and `credit_amount` must be positive when present
- `classification` must align with balance type (Asset/Expenditure = DR, Liability/Capital/Revenue = CR)
- `ifrs_mapping` must exist in ChartOfAccounts reference

**Relationships**:
- Many-to-One with TrialBalance
- Many-to-One with ChartOfAccounts
- One-to-Many with AuditTrail

### FinancialStatement
**Purpose**: Generated financial statement document

**Fields**:
- `id`: UUID (primary key)
- `trial_balance_id`: UUID (foreign key, required)
- `statement_type`: Enum[balance_sheet, profit_loss, cash_flow, equity_changes, notes]
- `statement_data`: JSON (structured statement content)
- `generated_at`: Timestamp
- `format_version`: String(10) (for IFRS version tracking)
- `is_final`: Boolean (false for drafts, true for completed)
- `comparative_data`: JSON (nullable, previous period data)

**Validation Rules**:
- All statement types required for complete set
- `statement_data` must conform to IFRS presentation requirements
- `is_final` can only be set after all disclosures collected

**Relationships**:
- Many-to-One with TrialBalance
- One-to-Many with ExportPackage

### Disclosure  
**Purpose**: Additional information required for complete financial statements

**Fields**:
- `id`: UUID (primary key)
- `trial_balance_id`: UUID (foreign key, required)
- `disclosure_type`: Enum[depreciation_policy, tax_rates, contingent_liabilities, share_capital, accounting_policies, etc.]
- `content`: JSON (flexible structure for different disclosure types)
- `is_required`: Boolean (true for mandatory IFRS disclosures)
- `is_completed`: Boolean (false until user provides information)
- `user_input`: Text (user-provided narrative content)
- `created_at`: Timestamp
- `updated_at`: Timestamp

**Validation Rules**:
- All required disclosures must be completed before final statement generation
- Content must be non-empty for completed disclosures
- Specific validation rules per disclosure_type

**Relationships**:
- Many-to-One with TrialBalance

### AuditTrail
**Purpose**: Immutable record linking trial balance inputs to statement outputs

**Fields**:
- `id`: UUID (primary key)
- `trial_balance_id`: UUID (foreign key, required)
- `account_id`: UUID (foreign key, nullable)
- `action`: Enum[account_classified, amount_calculated, statement_generated, disclosure_added]
- `source_data`: JSON (original input data)
- `transformation`: String(500) (description of processing step)
- `result_data`: JSON (output after transformation)
- `ai_confidence`: Float (0.0-1.0, for AI-assisted classifications)
- `user_verified`: Boolean (true if user confirmed AI decision)
- `timestamp`: Timestamp (immutable)

**Validation Rules**:
- Records are immutable after creation
- All financial calculations must have corresponding audit trail entries
- AI decisions must include confidence scores

**Relationships**:
- Many-to-One with TrialBalance
- Many-to-One with Account (nullable)

### User
**Purpose**: Verified accounting professional using the system

**Fields**:
- `id`: UUID (primary key)
- `email`: String(255) (unique, required)
- `professional_license`: String(100) (required, validated)
- `license_verified`: Boolean (false until verification complete)
- `organization`: String(255) (accounting firm or company)
- `verification_documents`: JSON (license verification data)
- `created_at`: Timestamp
- `last_login`: Timestamp

**Validation Rules**:
- `email` must be valid and unique
- `professional_license` must be verified before system access
- Only verified users can process trial balances

**Relationships**:
- One-to-Many with TrialBalance

### ChartOfAccounts
**Purpose**: Reference table for IFRS-compliant account classifications

**Fields**:
- `id`: UUID (primary key)
- `account_code`: String(50) (unique)
- `account_name`: String(255) (standardized name)
- `classification`: Enum[Asset, Liability, Capital, Revenue, Expenditure]
- `subcategory`: String(100) (detailed classification)
- `ifrs_reference`: String(50) (relevant IFRS/IAS standard)
- `normal_balance`: Enum[debit, credit]
- `is_active`: Boolean (for account retirement)

**Validation Rules**:
- `account_code` must be unique and follow standard numbering
- `classification` must align with `normal_balance` (Asset/Expenditure = debit, others = credit)

**Relationships**:
- One-to-Many with Account

### ExportPackage
**Purpose**: Complete set of downloadable financial statements

**Fields**:
- `id`: UUID (primary key)
- `trial_balance_id`: UUID (foreign key, required)
- `format`: Enum[pdf, excel, word]
- `file_path`: String(500) (secure storage location)
- `file_size`: Integer (bytes)
- `generated_at`: Timestamp
- `download_count`: Integer (audit tracking)
- `expires_at`: Timestamp (nullable, for temporary downloads)

**Validation Rules**:
- Files must be generated in all three formats
- Secure file paths with enterprise access controls
- Permanent retention per compliance requirements

**Relationships**:
- Many-to-One with TrialBalance
- One-to-Many with FinancialStatement

## Entity Relationships Summary

```
User (1) ──────────── (*) TrialBalance
                           │
                           ├── (*) Account
                           ├── (*) FinancialStatement ── (*) ExportPackage  
                           ├── (*) Disclosure
                           └── (*) AuditTrail

ChartOfAccounts (1) ─── (*) Account
```

## State Transitions

### TrialBalance Lifecycle
1. **uploaded**: File received, basic validation pending
2. **validated**: Accounting equation confirmed, ready for classification  
3. **classified**: All accounts mapped to chart of accounts
4. **processed**: Financial statements generated, disclosures pending
5. **completed**: All disclosures collected, statements finalized

### Account Classification Flow
1. **unmapped**: Account name needs classification
2. **ai_suggested**: AI provides classification recommendation
3. **user_confirmed**: User accepts or modifies classification
4. **finalized**: Classification locked for statement generation

## Data Integrity Constraints

### Financial Accuracy
- Sum of all Account.debit_amount = TrialBalance.total_debits
- Sum of all Account.credit_amount = TrialBalance.total_credits
- TrialBalance.total_debits = TrialBalance.total_credits (accounting equation)

### IFRS Compliance
- All Account.classification values must align with normal balance expectations
- All required Disclosure records must be completed before finalizing statements
- ChartOfAccounts mappings must be current and IFRS-compliant

### Audit Requirements  
- All financial transformations must have corresponding AuditTrail entries
- AuditTrail records are immutable after creation
- Complete lineage from trial balance input to statement output must be traceable

---

**Data Model Status**: ✅ COMPLETE - All entities defined with validation rules and relationships
**Next Phase**: API Contracts Generation
