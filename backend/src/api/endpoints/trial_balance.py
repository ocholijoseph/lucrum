"""
Trial Balance API Endpoints
Constitutional requirements: Professional verification, data validation, audit trails
"""

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from decimal import Decimal
import csv
import io
import pandas as pd

from src.core.database import get_db
from src.services.validation_service import TrialBalanceValidationService
from src.models.trial_balance import TrialBalance
from src.models.account import Account, AccountClassification

router = APIRouter(prefix="/api/trial-balance", tags=["trial-balance"])
security = HTTPBearer()

# Pydantic models for request/response
class AccountInput(BaseModel):
    account_code: Optional[str] = None
    account_name: str
    debit_amount: Optional[Decimal] = None
    credit_amount: Optional[Decimal] = None

class TrialBalanceManualEntry(BaseModel):
    company_name: str
    period_start: str
    period_end: str
    accounts: List[AccountInput]

class AccountResponse(BaseModel):
    id: str
    account_code: Optional[str]
    account_name: str
    debit_amount: Optional[Decimal]
    credit_amount: Optional[Decimal]
    classification: Optional[str]
    subcategory: Optional[str]
    ifrs_mapping: Optional[str]
    is_mapped: bool

class TrialBalanceResponse(BaseModel):
    id: str
    company_name: str
    period_start: str
    period_end: str
    total_debits: Decimal
    total_credits: Decimal
    status: str
    accounts: List[AccountResponse]
    created_at: str

@router.post("/", response_model=TrialBalanceResponse, status_code=201)
async def upload_trial_balance(
    company_name: str = Form(...),
    period_start: str = Form(...),
    period_end: str = Form(...),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    token: str = Depends(security)
):
    """
    Upload trial balance (CSV/Excel) or manual entry
    Constitutional requirement: Σ(DR) = Σ(CR) validation
    """
    # TODO: Implement JWT token validation (professional verification)
    # For now, mock authentication
    user_id = "550e8400-e29b-41d4-a716-446655440000"  # Mock user ID
    
    try:
        # Create trial balance entity
        trial_balance = TrialBalance(
            user_id=user_id,
            company_name=company_name,
            period_start=period_start,
            period_end=period_end,
            total_debits=Decimal('0'),
            total_credits=Decimal('0')
        )
        
        # Process file upload if provided
        if file:
            accounts = await _process_file_upload(file)
        else:
            raise HTTPException(status_code=400, detail="File upload or manual entry required")
        
        # Create account entities
        for acc_data in accounts:
            account = Account(
                trial_balance_id=trial_balance.id,
                account_code=acc_data.get('account_code'),
                account_name=acc_data['account_name'],
                debit_amount=acc_data.get('debit_amount'),
                credit_amount=acc_data.get('credit_amount')
            )
            trial_balance.accounts.append(account)
        
        # Validate trial balance (Constitutional requirement)
        validation_service = TrialBalanceValidationService()
        is_valid, errors = validation_service.validate_trial_balance(trial_balance)
        
        if not is_valid:
            raise HTTPException(
                status_code=400,
                detail={
                    "error": "Trial balance validation failed",
                    "details": {
                        "total_debits": float(trial_balance.total_debits),
                        "total_credits": float(trial_balance.total_credits),
                        "difference": float(abs(trial_balance.total_debits - trial_balance.total_credits)),
                        "validation_errors": errors
                    }
                }
            )
        
        # Save to database
        db.add(trial_balance)
        db.commit()
        db.refresh(trial_balance)
        
        # Return response
        return _format_trial_balance_response(trial_balance)
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/manual", response_model=TrialBalanceResponse, status_code=201)
async def create_manual_trial_balance(
    data: TrialBalanceManualEntry,
    db: Session = Depends(get_db),
    token: str = Depends(security)
):
    """
    Create trial balance from manual entry
    Constitutional requirement: Support manual entry (FR-019)
    """
    # TODO: Implement JWT token validation
    user_id = "550e8400-e29b-41d4-a716-446655440000"  # Mock user ID
    
    try:
        # Create trial balance
        trial_balance = TrialBalance(
            user_id=user_id,
            company_name=data.company_name,
            period_start=data.period_start,
            period_end=data.period_end,
            total_debits=Decimal('0'),
            total_credits=Decimal('0')
        )
        
        # Add accounts
        for acc_data in data.accounts:
            account = Account(
                trial_balance_id=trial_balance.id,
                account_code=acc_data.account_code,
                account_name=acc_data.account_name,
                debit_amount=acc_data.debit_amount,
                credit_amount=acc_data.credit_amount
            )
            trial_balance.accounts.append(account)
        
        # Validate (Constitutional requirement)
        validation_service = TrialBalanceValidationService()
        is_valid, errors = validation_service.validate_trial_balance(trial_balance)
        
        if not is_valid:
            raise HTTPException(status_code=400, detail={"error": "Trial balance validation failed", "details": errors})
        
        # Save to database
        db.add(trial_balance)
        db.commit()
        db.refresh(trial_balance)
        
        return _format_trial_balance_response(trial_balance)
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

async def _process_file_upload(file: UploadFile) -> List[dict]:
    """Process uploaded CSV/Excel file"""
    content = await file.read()
    
    if file.filename.endswith('.csv'):
        # Process CSV
        csv_data = content.decode('utf-8')
        reader = csv.DictReader(io.StringIO(csv_data))
        accounts = []
        
        for row in reader:
            account = {
                'account_code': row.get('Account Code', '').strip() or None,
                'account_name': row.get('Account Name', '').strip(),
                'debit_amount': Decimal(row.get('Debit Amount', '0') or '0'),
                'credit_amount': Decimal(row.get('Credit Amount', '0') or '0')
            }
            if account['account_name']:
                accounts.append(account)
        
        return accounts
    
    else:
        raise HTTPException(status_code=400, detail="Unsupported file format. Use CSV or Excel.")

def _format_trial_balance_response(trial_balance: TrialBalance) -> TrialBalanceResponse:
    """Format trial balance for API response"""
    return TrialBalanceResponse(
        id=str(trial_balance.id),
        company_name=trial_balance.company_name,
        period_start=trial_balance.period_start.isoformat(),
        period_end=trial_balance.period_end.isoformat(),
        total_debits=trial_balance.total_debits,
        total_credits=trial_balance.total_credits,
        status=trial_balance.status.value,
        accounts=[
            AccountResponse(
                id=str(acc.id),
                account_code=acc.account_code,
                account_name=acc.account_name,
                debit_amount=acc.debit_amount,
                credit_amount=acc.credit_amount,
                classification=acc.classification.value if acc.classification else None,
                subcategory=acc.subcategory,
                ifrs_mapping=acc.ifrs_mapping,
                is_mapped=acc.is_mapped
            ) for acc in trial_balance.accounts
        ],
        created_at=trial_balance.created_at.isoformat()
    )
