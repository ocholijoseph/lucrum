"""
TrialBalance Validation Service
Constitutional requirement: Data Validation & Integrity (NON-NEGOTIABLE)
"""

from decimal import Decimal
from typing import List, Dict, Tuple, Optional
from src.models.trial_balance import TrialBalance, TrialBalanceStatus
from src.models.account import Account, AccountClassification
from src.models.audit_trail import AuditTrail
import logging

logger = logging.getLogger("lucrum.validation")

class ValidationError(Exception):
    """Custom exception for validation failures"""
    pass

class TrialBalanceValidationService:
    """
    Core validation service enforcing constitutional principles
    """
    
    def validate_trial_balance(self, trial_balance: TrialBalance) -> Tuple[bool, List[str]]:
        """
        Comprehensive trial balance validation
        Constitutional requirement: Σ(DR) = Σ(CR) validation
        
        Returns:
            Tuple[bool, List[str]]: (is_valid, error_messages)
        """
        errors = []
        
        try:
            # 1. Basic data validation
            basic_errors = self._validate_basic_data(trial_balance)
            errors.extend(basic_errors)
            
            # 2. Accounting equation validation (CONSTITUTIONAL REQUIREMENT)
            equation_errors = self._validate_accounting_equation(trial_balance)
            errors.extend(equation_errors)
            
            # 3. Account balance validation
            account_errors = self._validate_account_balances(trial_balance.accounts)
            errors.extend(account_errors)
            
            # 4. Period validation
            period_errors = self._validate_periods(trial_balance)
            errors.extend(period_errors)
            
            is_valid = len(errors) == 0
            
            # Update trial balance status
            if is_valid:
                trial_balance.status = TrialBalanceStatus.VALIDATED
                logger.info(f"Trial balance {trial_balance.id} validated successfully")
            else:
                trial_balance.validation_errors = errors
                logger.warning(f"Trial balance {trial_balance.id} validation failed: {errors}")
            
            return is_valid, errors
            
        except Exception as e:
            logger.error(f"Validation service error: {e}")
            return False, [f"Internal validation error: {str(e)}"]
    
    def _validate_basic_data(self, trial_balance: TrialBalance) -> List[str]:
        """Validate basic required data"""
        errors = []
        
        if not trial_balance.company_name or len(trial_balance.company_name.strip()) == 0:
            errors.append("Company name is required")
            
        if not trial_balance.period_start:
            errors.append("Period start date is required")
            
        if not trial_balance.period_end:
            errors.append("Period end date is required")
            
        if not trial_balance.accounts or len(trial_balance.accounts) == 0:
            errors.append("Trial balance must contain at least one account")
            
        return errors
    
    def _validate_accounting_equation(self, trial_balance: TrialBalance) -> List[str]:
        """
        Validate fundamental accounting equation: Σ(DR) = Σ(CR)
        Constitutional requirement: MUST reject if unbalanced
        """
        errors = []
        
        # Calculate totals from accounts
        calculated_debits = Decimal('0')
        calculated_credits = Decimal('0')
        
        for account in trial_balance.accounts:
            if account.debit_amount:
                calculated_debits += account.debit_amount
            if account.credit_amount:
                calculated_credits += account.credit_amount
        
        # Update trial balance totals
        trial_balance.total_debits = calculated_debits
        trial_balance.total_credits = calculated_credits
        
        # Constitutional requirement: debits must equal credits
        if calculated_debits != calculated_credits:
            difference = abs(calculated_debits - calculated_credits)
            errors.append(
                f"Trial balance is not balanced. "
                f"Total debits: {calculated_debits}, "
                f"Total credits: {calculated_credits}, "
                f"Difference: {difference}"
            )
            
        if calculated_debits == 0 and calculated_credits == 0:
            errors.append("Trial balance cannot have zero total amounts")
            
        return errors
    
    def _validate_account_balances(self, accounts: List[Account]) -> List[str]:
        """Validate individual account balances"""
        errors = []
        
        for account in accounts:
            # Each account must have either debit OR credit, not both or neither
            has_debit = account.debit_amount is not None and account.debit_amount > 0
            has_credit = account.credit_amount is not None and account.credit_amount > 0
            
            if has_debit and has_credit:
                errors.append(f"Account '{account.account_name}' cannot have both debit and credit amounts")
                
            if not has_debit and not has_credit:
                errors.append(f"Account '{account.account_name}' must have either debit or credit amount")
                
            # Negative amounts not allowed
            if account.debit_amount is not None and account.debit_amount < 0:
                errors.append(f"Account '{account.account_name}' has negative debit amount")
                
            if account.credit_amount is not None and account.credit_amount < 0:
                errors.append(f"Account '{account.account_name}' has negative credit amount")
                
            # Account name required
            if not account.account_name or len(account.account_name.strip()) == 0:
                errors.append("All accounts must have a name")
        
        return errors
    
    def _validate_periods(self, trial_balance: TrialBalance) -> List[str]:
        """Validate period dates"""
        errors = []
        
        if trial_balance.period_start and trial_balance.period_end:
            if trial_balance.period_end <= trial_balance.period_start:
                errors.append("Period end date must be after period start date")
                
        return errors
    
    def validate_classifications(self, accounts: List[Account]) -> Tuple[bool, List[str]]:
        """
        Validate account classifications against normal balance rules
        Constitutional requirement: 5 accounting elements compliance
        """
        errors = []
        
        for account in accounts:
            if account.classification:
                if not account.validate_normal_balance():
                    balance_type = "debit" if account.is_debit_balance() else "credit"
                    expected_type = "debit" if account.classification in [AccountClassification.ASSET, AccountClassification.EXPENDITURE] else "credit"
                    errors.append(
                        f"Account '{account.account_name}' classified as {account.classification.value} "
                        f"but has {balance_type} balance (expected {expected_type})"
                    )
        
        return len(errors) == 0, errors
