from sqlalchemy import Column, String, Date, Text, DateTime, Integer
from sqlalchemy.sql import func
from .database import Base
from datetime import datetime, timedelta
import re

class UserProfile(Base):
    __tablename__ = "user_profiles"
    
    health_id = Column(String(12), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    contact = Column(String(15), nullable=False)
    dob = Column(Date, nullable=False)
    aadhar_no = Column(String(12), unique=True, nullable=False)
    gender = Column(String(10), nullable=False)
    blood_group = Column(String(5), nullable=False)
    chronic_conditions = Column(Text, nullable=True)
    profile = Column(String(500), nullable=True)  # File path
    report = Column(String(500), nullable=True)   # File path
    address = Column(String(255), nullable=False)
    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=False)
    pincode = Column(String(6), nullable=False)
    start_date = Column(Date, default=func.current_date())
    exp_date = Column(Date, nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    def generate_health_id(self):
        """Generate health ID based on name, DOB, and Aadhar"""
        if not self.health_id:
            dob_str = self.dob.strftime('%Y%m%d')
            base_id = f"{self.name[:2].upper()}{dob_str[-4:]}{self.aadhar_no[-2:]}"
            # For simplicity, we'll use a timestamp-based approach
            # In production, you might want to implement a more sophisticated ID generation
            timestamp = datetime.now().strftime('%H%M%S')
            self.health_id = f"{base_id}{timestamp[:4]}"
            
            # Ensure start_date is set
            if not self.start_date:
                self.start_date = datetime.now().date()
    
    def set_exp_date(self):
        """Set expiration date to 3 years from start date"""
        if not self.exp_date:
            if not self.start_date:
                self.start_date = datetime.now().date()
            self.exp_date = self.start_date + timedelta(days=3*365)

class ContactMessage(Base):
    __tablename__ = "contact_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=func.now())

class Hospital(Base):
    __tablename__ = "hospitals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    address = Column(Text, nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    pincode = Column(String(6), nullable=True)
    contact = Column(String(15), nullable=True)
    license_number = Column(String(255), nullable=True)
    specialization = Column(String(255), nullable=True)
    number_of_beds = Column(Integer, nullable=True, default=0)
    number_of_doctors = Column(Integer, nullable=True, default=0)
    hospital_type = Column(String(100), nullable=True, default="Private")
    total_patient_capacity = Column(Integer, nullable=True, default=0)
    password = Column(String(255), nullable=False)

class PatientVisit(Base):
    __tablename__ = "patient_visits"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String(25), nullable=False, index=True)
    visit_date = Column(Date, default=func.current_date())
    doctor_name = Column(String(100), nullable=False)
    symptoms = Column(Text, nullable=False)
    diagnosis = Column(Text, nullable=False)
    tests_ordered = Column(Text, nullable=True)
    test_results = Column(Text, nullable=True)
    doctor_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=func.now())
    hospital_name = Column(String(255), nullable=True)
