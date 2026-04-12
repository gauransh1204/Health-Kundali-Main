from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from . import models, schemas
from .auth import get_password_hash, verify_password
from datetime import datetime, timedelta
from typing import List, Optional
import random

# User Profile CRUD operations
def create_user_profile(db: Session, user_data: dict) -> models.UserProfile:
    """Create a new user profile or update if email exists"""
    email = user_data['email'].lower()
    user_data['email'] = email
    existing_user = get_user_by_email(db, email)
    
    if existing_user:
        # Update existing user
        update_data = user_data.copy()
        update_data.pop('password', None)  # Don't update password here
        return update_user_profile(db, existing_user.health_id, update_data)
    else:
        # Create new user profile
        # Hash password
        user_data['password'] = get_password_hash(user_data['password'])
        
        # Create user profile
        db_user = models.UserProfile(**user_data)
        
        # Generate health ID and set expiration date
        db_user.generate_health_id()
        db_user.set_exp_date()
        
        try:
            db.add(db_user)
            db.commit()
            db.refresh(db_user)
            return db_user
        except IntegrityError as e:
            db.rollback()
            if 'aadhar_no' in str(e):
                raise ValueError("Aadhar number already exists")
            elif 'email' in str(e):
                raise ValueError("Email already exists")
            raise e

def get_user_by_email(db: Session, email: str) -> Optional[models.UserProfile]:
    """Get user by email"""
    return db.query(models.UserProfile).filter(models.UserProfile.email == email).first()

def update_user_profile(db: Session, health_id: str, user_data: dict) -> models.UserProfile:
    """Update a user profile"""
    db_user = db.query(models.UserProfile).filter(models.UserProfile.health_id == health_id).first()
    if not db_user:
        raise ValueError("User not found")
    
    # Check if aadhar_no is being updated and if it already exists for another user
    if 'aadhar_no' in user_data and user_data['aadhar_no'] != db_user.aadhar_no:
        existing = db.query(models.UserProfile).filter(
            models.UserProfile.aadhar_no == user_data['aadhar_no'],
            models.UserProfile.health_id != health_id
        ).first()
        if existing:
            raise ValueError("Aadhar number already exists")
    
    # Update fields
    for key, value in user_data.items():
        if value is not None:
            setattr(db_user, key, value)
    
    try:
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError as e:
        db.rollback()
        if 'email' in str(e):
            raise ValueError("Email already exists")
        elif 'license_number' in str(e):
            raise ValueError("License number already exists")
        raise e

def get_user_by_health_id(db: Session, health_id: str) -> Optional[models.UserProfile]:
    """Get user by health ID"""
    return db.query(models.UserProfile).filter(models.UserProfile.health_id == health_id).first()

def search_users_by_health_id(db: Session, health_id: str) -> List[models.UserProfile]:
    """Search users by health ID"""
    return db.query(models.UserProfile).filter(models.UserProfile.health_id == health_id).all()

# Contact Message CRUD operations
def create_contact_message(db: Session, message_data: dict) -> models.ContactMessage:
    """Create a new contact message"""
    db_message = models.ContactMessage(**message_data)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

# Hospital CRUD operations
def create_hospital(db: Session, hospital_data: dict) -> models.Hospital:
    """Create a new hospital or update if email exists"""
    # Check required fields
    required_fields = ['name', 'email', 'password']
    for field in required_fields:
        if field not in hospital_data or hospital_data[field] is None:
            raise ValueError(f"{field} is required")

    # Lower case email
    hospital_data['email'] = hospital_data['email'].lower()

    existing_hospital = get_hospital_by_email(db, hospital_data['email'])
    if existing_hospital:
        # Update existing hospital
        update_data = hospital_data.copy()
        update_data.pop('password', None)  # Don't update password here
        return update_hospital(db, hospital_data['email'], update_data)
    else:
        # Create new hospital
        # Hash password
        hospital_data['password'] = get_password_hash(hospital_data['password'])

        # Set defaults for optional fields if not provided
        defaults = {
            'address': '',
            'city': '',
            'state': '',
            'pincode': '',
            'contact': '',
            'license_number': '',
            'specialization': '',
            'number_of_beds': random.randint(10, 200),
            'number_of_doctors': random.randint(1, 50),
            'hospital_type': 'Private',
            'total_patient_capacity': 0
        }
        for key, default in defaults.items():
            if key not in hospital_data or hospital_data[key] is None:
                hospital_data[key] = default

        db_hospital = models.Hospital(**hospital_data)
        db.add(db_hospital)
        db.commit()
        db.refresh(db_hospital)
        return db_hospital

def get_hospital_by_email(db: Session, email: str) -> Optional[models.Hospital]:
    """Get hospital by email"""
    return db.query(models.Hospital).filter(models.Hospital.email == email.lower()).first()

def update_hospital(db: Session, email: str, hospital_data: dict) -> models.Hospital:
    """Update a hospital"""
    db_hospital = get_hospital_by_email(db, email)
    if not db_hospital:
        raise ValueError("Hospital not found")

    for key, value in hospital_data.items():
        if hasattr(db_hospital, key):
            setattr(db_hospital, key, value)

    try:
        db.commit()
        db.refresh(db_hospital)
        return db_hospital
    except IntegrityError as e:
        db.rollback()
        raise e

# Patient Visit CRUD operations
def create_patient_visit(db: Session, visit_data: dict) -> models.PatientVisit:
    """Create a new patient visit"""
    db_visit = models.PatientVisit(**visit_data)
    db.add(db_visit)
    db.commit()
    db.refresh(db_visit)
    return db_visit

def get_patient_visits(db: Session, patient_id: str) -> List[models.PatientVisit]:
    """Get all visits for a patient"""
    return db.query(models.PatientVisit).filter(models.PatientVisit.patient_id == patient_id).all() 

def get_patient_visits_by_patient_id(db: Session, health_id: str):
    """Get all patient visits for a specific health ID"""
    return db.query(models.PatientVisit).filter(
        models.PatientVisit.patient_id == health_id
    ).order_by(models.PatientVisit.visit_date.desc()).all()


def search_users_comprehensive(db: Session, query: str) -> List[models.UserProfile]:
    """Search users by health_id, name, email, or contact"""
    from sqlalchemy import or_
    search_term = f"%{query}%"
    return db.query(models.UserProfile).filter(
        or_(
            models.UserProfile.health_id.ilike(search_term),
            models.UserProfile.name.ilike(search_term),
            models.UserProfile.email.ilike(search_term),
            models.UserProfile.contact.ilike(search_term)
        )
    ).all()

def get_all_patient_visits(db: Session) -> List[models.PatientVisit]:
    """Get all patient visits"""
    return db.query(models.PatientVisit).order_by(models.PatientVisit.visit_date.desc()).all()
