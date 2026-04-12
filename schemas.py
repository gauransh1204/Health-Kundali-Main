from pydantic import BaseModel, EmailStr, field_validator, ConfigDict
from typing import Optional
from datetime import date, datetime

# User Profile Schemas
class UserProfileBase(BaseModel):
    name: str
    email: EmailStr
    contact: str
    dob: date
    aadhar_no: str
    gender: str
    blood_group: str
    chronic_conditions: Optional[str] = None
    address: str
    city: str
    state: str
    pincode: str
    
    @field_validator('contact')
    @classmethod
    def validate_contact(cls, v):
        if not v.isdigit() or not (10 <= len(v) <= 15):
            raise ValueError('Contact number must be digits and between 10 and 15 characters long.')
        return v

    @field_validator('aadhar_no')
    @classmethod
    def validate_aadhar(cls, v):
        if not v.isdigit() or len(v) != 12:
            raise ValueError('Aadhar number must be exactly 12 digits long.')
        return v

    @field_validator('pincode')
    @classmethod
    def validate_pincode(cls, v):
        if v and (len(v) != 6 or not v.isdigit()):
            raise ValueError('Pincode must be exactly 6 digits long.')
        return v

class UserProfileCreate(UserProfileBase):
    password: str

class UserProfileUpdate(BaseModel):
    name: Optional[str] = None
    contact: Optional[str] = None
    dob: Optional[date] = None
    aadhar_no: Optional[str] = None
    gender: Optional[str] = None
    blood_group: Optional[str] = None
    chronic_conditions: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None

    @field_validator('contact')
    @classmethod
    def validate_contact(cls, v):
        if v and (not v.isdigit() or not (10 <= len(v) <= 15)):
            raise ValueError('Contact number must be digits and between 10 and 15 characters long.')
        return v

    @field_validator('aadhar_no')
    @classmethod
    def validate_aadhar(cls, v):
        if v and (not v.isdigit() or len(v) != 12):
            raise ValueError('Aadhar number must be exactly 12 digits long.')
        return v

    @field_validator('pincode')
    @classmethod
    def validate_pincode(cls, v):
        if v and (len(v) != 6 or not v.isdigit()):
            raise ValueError('Pincode must be exactly 6 digits long.')
        return v

class UserProfileResponse(UserProfileBase):
    health_id: str
    start_date: date
    exp_date: date
    profile: Optional[str] = None
    report: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

# Contact Message Schemas
class ContactMessageCreate(BaseModel):
    name: str
    email: EmailStr
    message: str

class ContactMessageResponse(ContactMessageCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Hospital Schemas
class HospitalBase(BaseModel):
    name: str
    email: EmailStr
    address: str
    city: str
    state: str
    pincode: str
    contact: str
    specialization: Optional[str] = None
    number_of_beds: int
    number_of_doctors: int
    hospital_type: str
    total_patient_capacity: int

    @field_validator('contact')
    @classmethod
    def validate_contact(cls, v):
        if not v.isdigit() or not (10 <= len(v) <= 15):
            raise ValueError('Contact number must be digits and between 10 and 15 characters long.')
        return v

    @field_validator('pincode')
    @classmethod
    def validate_pincode(cls, v):
        if len(v) != 6 or not v.isdigit():
            raise ValueError('Pincode must be exactly 6 digits long.')
        return v

    @field_validator('number_of_beds', 'number_of_doctors')
    @classmethod
    def validate_numbers(cls, v):
        if v < 0:
            raise ValueError('Number of beds/doctors cannot be negative.')
        return v

class HospitalCreate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    contact: Optional[str] = None
    specialization: Optional[str] = None
    number_of_beds: Optional[int] = None
    number_of_doctors: Optional[int] = None
    hospital_type: Optional[str] = None
    total_patient_capacity: Optional[int] = None

    @field_validator('contact')
    @classmethod
    def validate_contact(cls, v):
        if v and not v.isdigit() or not (10 <= len(v) <= 15):
            raise ValueError('Contact number must be digits and between 10 and 15 characters long.')
        return v

    @field_validator('pincode')
    @classmethod
    def validate_pincode(cls, v):
        if v and (len(v) != 6 or not v.isdigit()):
            raise ValueError('Pincode must be exactly 6 digits long.')
        return v

    @field_validator('number_of_beds', 'number_of_doctors', 'total_patient_capacity')
    @classmethod
    def validate_numbers(cls, v):
        if v is not None and v < 0:
            raise ValueError('Number cannot be negative.')
        return v

class HospitalUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    contact: Optional[str] = None
    specialization: Optional[str] = None
    number_of_beds: Optional[int] = None
    number_of_doctors: Optional[int] = None
    hospital_type: Optional[str] = None
    total_patient_capacity: Optional[int] = None

    @field_validator('contact')
    @classmethod
    def validate_contact(cls, v):
        if v and not v.isdigit() or not (10 <= len(v) <= 15):
            raise ValueError('Contact number must be digits and between 10 and 15 characters long.')
        return v

    @field_validator('pincode')
    @classmethod
    def validate_pincode(cls, v):
        if v and (len(v) != 6 or not v.isdigit()):
            raise ValueError('Pincode must be exactly 6 digits long.')
        return v

    @field_validator('number_of_beds', 'number_of_doctors', 'total_patient_capacity')
    @classmethod
    def validate_numbers(cls, v):
        if v is not None and v < 0:
            raise ValueError('Number cannot be negative.')
        return v

class HospitalResponse(HospitalBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Patient Visit Schemas
class PatientVisitBase(BaseModel):
    patient_id: str
    doctor_name: str
    symptoms: str
    diagnosis: str
    tests_ordered: Optional[str] = None
    test_results: Optional[str] = None
    doctor_notes: Optional[str] = None

class PatientVisitCreate(PatientVisitBase):
    pass

class PatientVisitResponse(PatientVisitBase):
    id: int
    visit_date: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Login Schemas
class LoginRequest(BaseModel):
    userId: str  # email
    password: str

class HospitalLoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    message: str
    user_id: str

# Search Schemas
class SearchResponse(BaseModel):
    name: str
    email: str
    contact: str
    dob: date
    aadhar_no: str
    gender: str
    blood_group: str
    address: str
    city: str
    state: str
    pincode: str
    health_id: str
    start_date: date
    exp_date: date
    profile: Optional[str] = None
    
    class Config:
        from_attributes = True 