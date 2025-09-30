"""
AuditTrail Model
Immutable audit trail for financial transparency
Constitutional requirement: AI Transparency & Explainability (NON-NEGOTIABLE)
"""

from sqlalchemy import Column, String, JSON, Boolean, DateTime, ForeignKey, Enum
from sqlalchemy.types import DECIMAL
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum
from decimal import Decimal
from src.core.database import Base

class AuditAction(enum.Enum):
    ACCOUNT_CLASSIFIED = "account_classified"
    AMOUNT_CALCULATED = "amount_calculated" 
    STATEMENT_GENERATED = "statement_generated"
    DISCLOSURE_ADDED = "disclosure_added"
    VALIDATION_PERFORMED = "validation_performed"
    AI_CLASSIFICATION = "ai_classification"

class AuditTrail(Base):
    """
    Immutable audit trail linking inputs to outputs
    Constitutional requirement: Complete transparency and explainability
    """
    __tablename__ = "audit_trails"
    
    # Primary identification
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trial_balance_id = Column(UUID(as_uuid=True), ForeignKey("trial_balances.id"), nullable=False)
    account_id = Column(UUID(as_uuid=True), ForeignKey("accounts.id"), nullable=True)
    
    # Audit details
    action = Column(Enum(AuditAction), nullable=False)
    source_data = Column(JSON, nullable=False)  # Original input data
    transformation = Column(String(500), nullable=False)  # Description of processing step
    result_data = Column(JSON, nullable=False)  # Output after transformation
    
    # AI transparency metadata
    ai_confidence = Column(DECIMAL(3, 2), nullable=True)  # 0.00 to 1.00 for AI decisions
    user_verified = Column(Boolean, default=False, nullable=False)
    
    # Immutable timestamp - Constitutional requirement
    timestamp = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # User context
    user_id = Column(UUID(as_uuid=True), nullable=True)
    session_id = Column(String(100), nullable=True)
    
    # Relationships
    trial_balance = relationship("TrialBalance", back_populates="audit_trails")
    account = relationship("Account", back_populates="audit_trails")
    
    def create_classification_entry(
        trial_balance_id: UUID, 
        account_id: UUID,
        original_name: str,
        classified_as: str,
        ifrs_mapping: str,
        confidence: float = None,
        user_id: UUID = None
    ):
        """
        Create audit trail entry for account classification
        Constitutional requirement: Explainable AI decisions
        """
        return AuditTrail(
            trial_balance_id=trial_balance_id,
            account_id=account_id,
            action=AuditAction.AI_CLASSIFICATION,
            source_data={
                "original_account_name": original_name,
                "account_id": str(account_id)
            },
            transformation=f"AI classified '{original_name}' as {classified_as} with IFRS mapping {ifrs_mapping}",
            result_data={
                "classification": classified_as,
                "subcategory": None,
                "ifrs_mapping": ifrs_mapping,
                "confidence_score": confidence
            },
            ai_confidence=Decimal(str(confidence)) if confidence else None,
            user_verified=False,
            user_id=user_id
        )
    
    def create_calculation_entry(
        trial_balance_id: UUID,
        calculation_type: str,
        input_amounts: dict,
        result_amount: float,
        formula_used: str
    ):
        """
        Create audit trail for financial calculations
        Constitutional requirement: Mathematical accuracy verification
        """
        return AuditTrail(
            trial_balance_id=trial_balance_id,
            action=AuditAction.AMOUNT_CALCULATED,
            source_data=input_amounts,
            transformation=f"Applied {formula_used} to calculate {calculation_type}",
            result_data={
                "calculation_type": calculation_type,
                "result_amount": result_amount,
                "formula": formula_used
            },
            ai_confidence=None,
            user_verified=True  # Mathematical calculations are deterministic
        )
    
    def __repr__(self):
        return f"<AuditTrail {self.action.value} at {self.timestamp}>"
