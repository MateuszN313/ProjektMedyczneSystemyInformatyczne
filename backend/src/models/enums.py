from enum import StrEnum

class UserRole(StrEnum):
    PATIENT = "PATIENT"
    DOCTOR = "DOCTOR"
    CLINIC_ADMIN = "CLINIC_ADMIN"


class FieldType(StrEnum):
    TEXT = "TEXT"
    CHOICE = "CHOICE"
    YES_NO = "YES_NO"
    DATE = "DATE"


class DocumentKind(StrEnum):
    PRESCRIPTION = "PRESCRIPTION"
    REFERRAL = "REFERRAL"
