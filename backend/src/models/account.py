"""
Account Model
Individual account entry within trial balance
Constitutional requirement: 5 accounting elements classification
"""

from sqlalchemy import Column, String, Boolean, Enum, ForeignKey, DateTime
from sqlalchemy.types import DECIMAL
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum
from decimal import Decimal
from src.core.database import Base

class AccountClassification(enum.Enum):
    ASSET = "Asset"
    LIABILITY = "Liability" 
    CAPITAL = "Capital"
    REVENUE = "Revenue"
    EXPENDITURE = "Expenditure"

class Account(Base):
    """
    Individual account with IFRS-compliant classification
    Constitutional requirement: Built-in chart of accounts mapping
    """
    __tablename__ = "accounts"
    
    # Primary identification
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trial_balance_id = Column(UUID(as_uuid=True), ForeignKey("trial_balances.id"), nullable=False)
    
    # Account identification
    account_code = Column(String(50), nullable=True)
    account_name = Column(String(255), nullable=False)
    
    # Balance amounts - Constitutional requirement: Either DR or CR, not both
    debit_amount = Column(DECIMAL(15, 2), nullable=True)
    credit_amount = Column(DECIMAL(15, 2), nullable=True)
    
    # IFRS Classification
    classification = Column(Enum(AccountClassification), nullable=True)
    subcategory = Column(String(100), nullable=True)  # e.g., "Current Asset", "Non-Current Liability"
    ifrs_mapping = Column(String(50), nullable=True)  # Maps to ChartOfAccounts
    
    # Mapping status
    is_mapped = Column(Boolean, default=False, nullable=False)
    
    # AI classification metadata
    ai_confidence = Column(DECIMAL(3, 2), nullable=True)  # 0.00 to 1.00
    user_verified = Column(Boolean, default=False, nullable=False)
    
    # Audit timestamp
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Relationships
    trial_balance = relationship("TrialBalance", back_populates="accounts")
    audit_trails = relationship("AuditTrail", back_populates="account")
    
    def validate_normal_balance(self) -> bool:
        """
        Validate normal balance per accounting principles
        Constitutional requirement: Assets/Expenditure=DR, others=CR
        """
        if not self.classification:
            return True  # Cannot validate without classification
            
        has_debit = self.debit_amount is not None and self.debit_amount > 0
        has_credit = self.credit_amount is not None and self.credit_amount > 0
        
        # Ensure only one balance type
        if has_debit and has_credit:
            return False
        if not has_debit and not has_credit:
            return False  # Must have some balance
            
        # Validate normal balance expectations
        if self.classification in [AccountClassification.ASSET, AccountClassification.EXPENDITURE]:
            return has_debit  # Should have debit balance
        else:
            return has_credit  # Should have credit balance
    
    def get_balance_amount(self) -> Decimal:
        """Get the balance amount (debit or credit)"""
        if self.debit_amount is not None and self.debit_amount > 0:
            return self.debit_amount
        elif self.credit_amount is not None and self.credit_amount > 0:
            return self.credit_amount
        else:
            return Decimal('0')
    
    def is_debit_balance(self) -> bool:
        """Check if account has debit balance"""
        return self.debit_amount is not None and self.debit_amount > 0
    
    def is_credit_balance(self) -> bool:
        """Check if account has credit balance"""  
        return self.credit_amount is not None and self.credit_amount > 0
    
    def __repr__(self):
        balance = self.get_balance_amount()
        balance_type = "DR" if self.is_debit_balance() else "CR"
        return f"<Account {self.account_name}: {balance} {balance_type}>"
