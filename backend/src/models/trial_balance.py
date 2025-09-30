"""
TrialBalance Model
Core entity for trial balance data with constitutional validation
"""

from sqlalchemy import Column, String, DateTime, Enum, JSON, ForeignKey
from sqlalchemy.types import DECIMAL
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum
from src.core.database import Base

class TrialBalanceStatus(enum.Enum):
    UPLOADED = "uploaded"
    VALIDATED = "validated" 
    CLASSIFIED = "classified"
    PROCESSED = "processed"
    COMPLETED = "completed"

class TrialBalance(Base):
    """
    Trial Balance entity with ACID compliance and audit logging
    Constitutional requirement: Data Validation & Integrity
    """
    __tablename__ = "trial_balances"
    
    # Primary identification
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    # Company information
    company_name = Column(String(255), nullable=False)
    period_start = Column(DateTime, nullable=False)
    period_end = Column(DateTime, nullable=False)
    
    # Financial totals - Constitutional requirement: Σ(DR) = Σ(CR)
    total_debits = Column(DECIMAL(15, 2), nullable=False)
    total_credits = Column(DECIMAL(15, 2), nullable=False)
    
    # Status tracking
    status = Column(Enum(TrialBalanceStatus), default=TrialBalanceStatus.UPLOADED, nullable=False)
    
    # Validation and error tracking
    validation_errors = Column(JSON, nullable=True)
    
    # Audit timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    # Relationships
    accounts = relationship("Account", back_populates="trial_balance", cascade="all, delete-orphan")
    financial_statements = relationship("FinancialStatement", back_populates="trial_balance")
    audit_trails = relationship("AuditTrail", back_populates="trial_balance")
    disclosures = relationship("Disclosure", back_populates="trial_balance")
    
    def validate_accounting_equation(self) -> bool:
        """
        Validate fundamental accounting equation: Σ(DR) = Σ(CR)
        Constitutional requirement: MUST reject if unbalanced
        """
        return self.total_debits == self.total_credits
    
    def is_ready_for_classification(self) -> bool:
        """Check if trial balance is ready for account classification"""
        return (
            self.status == TrialBalanceStatus.VALIDATED and
            self.validate_accounting_equation() and
            len(self.accounts) > 0
        )
    
    def is_ready_for_statements(self) -> bool:
        """Check if ready for financial statement generation"""
        return (
            self.status == TrialBalanceStatus.CLASSIFIED and
            all(account.is_mapped for account in self.accounts)
        )
    
    def __repr__(self):
        return f"<TrialBalance {self.company_name} ({self.period_start} - {self.period_end})>"
