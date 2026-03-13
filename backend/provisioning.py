from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from auth import get_current_active_user
from models import User, AuditLog
import subprocess
import os

router = APIRouter()

TERRAFORM_DIR = "../terraform"

@router.post("/provision")
async def provision_resource(resource_type: str, current_user: User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    # Check permissions (simple check)
    if current_user.role.name not in ["admin", "developer"]:
        raise HTTPException(status_code=403, detail="Not enough permissions")

    # Run terraform apply
    try:
        result = subprocess.run(
            ["terraform", "apply", "-auto-approve"],
            cwd=TERRAFORM_DIR,
            capture_output=True,
            text=True,
            timeout=300
        )
        if result.returncode != 0:
            raise HTTPException(status_code=500, detail=f"Terraform failed: {result.stderr}")

        # Log the action
        log = AuditLog(user_id=current_user.id, action="provision", resource=resource_type, details=result.stdout)
        db.add(log)
        db.commit()

        return {"message": "Resource provisioned successfully", "output": result.stdout}
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=500, detail="Terraform timed out")
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Terraform not found")

@router.post("/destroy")
async def destroy_resource(current_user: User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    if current_user.role.name != "admin":
        raise HTTPException(status_code=403, detail="Only admins can destroy resources")

    try:
        result = subprocess.run(
            ["terraform", "destroy", "-auto-approve"],
            cwd=TERRAFORM_DIR,
            capture_output=True,
            text=True,
            timeout=300
        )
        if result.returncode != 0:
            raise HTTPException(status_code=500, detail=f"Terraform destroy failed: {result.stderr}")

        # Log the action
        log = AuditLog(user_id=current_user.id, action="destroy", resource="all", details=result.stdout)
        db.add(log)
        db.commit()

        return {"message": "Resources destroyed successfully", "output": result.stdout}
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=500, detail="Terraform timed out")
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Terraform not found")