-- Schemat bazy (PostgreSQL / Neon) - wersja uproszczona
-- Na podstawie wcześniejszego schematu, z usuniętymi tabelami:
-- account_tokens, login_attempts, cała sekcja D (powiadomienia), sekcja G (opinie/zgłoszenia), medical_access_log.
-- Uruchom w Neon SQL Editor na świeżej bazie.

BEGIN;

-- =========================
-- Kliniki i konta
-- =========================
CREATE TABLE clinics (
    id          UUID PRIMARY KEY,
    slug        VARCHAR(100) NOT NULL UNIQUE,
    name        VARCHAR(200) NOT NULL,
    nip         VARCHAR(10) UNIQUE,
    email       VARCHAR(255),
    phone       VARCHAR(50),
    address     VARCHAR(500),
    active      BOOLEAN NOT NULL DEFAULT TRUE,
    created_at  TIMESTAMPTZ NOT NULL,
    plan        VARCHAR(30) NOT NULL DEFAULT 'BASIC',
    doctor_limit INTEGER NOT NULL DEFAULT 10,
    archived_at TIMESTAMPTZ
);
CREATE UNIQUE INDEX uq_clinics_email ON clinics (lower(email)) WHERE email IS NOT NULL;

CREATE TABLE users (
    id                  UUID PRIMARY KEY,
    clinic_id           UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    role                VARCHAR(20) NOT NULL CHECK (role IN ('PATIENT', 'DOCTOR', 'CLINIC_ADMIN')),
    email               VARCHAR(255) NOT NULL,
    login               VARCHAR(100) NOT NULL,
    password_hash       VARCHAR(255) NOT NULL,
    first_name          VARCHAR(100),
    last_name           VARCHAR(150),
    pesel               VARCHAR(11),
    phone               VARCHAR(50),
    active              BOOLEAN NOT NULL DEFAULT FALSE,
    rodo_accepted       BOOLEAN NOT NULL DEFAULT FALSE,
    rodo_accepted_at    TIMESTAMPTZ,
    must_change_password BOOLEAN NOT NULL DEFAULT FALSE,
    failed_attempts     INTEGER NOT NULL DEFAULT 0,
    locked_until        TIMESTAMPTZ,
    created_at          TIMESTAMPTZ NOT NULL,
    pwz                 VARCHAR(20),
    anonymized_at       TIMESTAMPTZ
);
CREATE UNIQUE INDEX uq_users_email_per_clinic ON users (clinic_id, lower(email));
CREATE UNIQUE INDEX uq_users_login_per_clinic ON users (clinic_id, lower(login));
CREATE UNIQUE INDEX uq_users_pesel_per_clinic ON users (clinic_id, pesel) WHERE pesel IS NOT NULL;
CREATE UNIQUE INDEX uq_users_pwz ON users (pwz) WHERE pwz IS NOT NULL;
CREATE INDEX ix_users_anonymized_at ON users (anonymized_at) WHERE anonymized_at IS NOT NULL;

-- Administrator platformy (globalny, bez clinic_id).
CREATE TABLE platform_admins (
    id                  UUID PRIMARY KEY,
    email               VARCHAR(255) NOT NULL,
    login               VARCHAR(100) NOT NULL,
    password_hash       VARCHAR(255) NOT NULL,
    active              BOOLEAN NOT NULL DEFAULT TRUE,
    failed_attempts     INTEGER NOT NULL DEFAULT 0,
    locked_until        TIMESTAMPTZ,
    created_at          TIMESTAMPTZ NOT NULL
);
CREATE UNIQUE INDEX uq_platform_admins_email ON platform_admins (lower(email));
CREATE UNIQUE INDEX uq_platform_admins_login ON platform_admins (lower(login));

-- =========================
-- Oferta i lekarze
-- =========================
CREATE TABLE specialties (
    id           UUID PRIMARY KEY,
    clinic_id    UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    name         VARCHAR(150) NOT NULL,
    description  VARCHAR(500),
    active       BOOLEAN NOT NULL DEFAULT TRUE,
    created_at   TIMESTAMPTZ NOT NULL
);
CREATE UNIQUE INDEX uq_specialties_name ON specialties (clinic_id, lower(name));

CREATE TABLE services (
    id               UUID PRIMARY KEY,
    clinic_id        UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    specialty_id     UUID REFERENCES specialties(id) ON DELETE SET NULL,
    name             VARCHAR(150) NOT NULL,
    description      VARCHAR(500),
    price            NUMERIC(10,2) NOT NULL,
    duration_minutes INTEGER NOT NULL,
    active           BOOLEAN NOT NULL DEFAULT TRUE,
    created_at       TIMESTAMPTZ NOT NULL
);
CREATE UNIQUE INDEX uq_services_name ON services (clinic_id, lower(name));

CREATE TABLE doctor_specialties (
    user_id      UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    specialty_id UUID NOT NULL REFERENCES specialties(id) ON DELETE CASCADE,
    PRIMARY KEY (user_id, specialty_id)
);

CREATE TABLE doctor_services (
    user_id    UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    service_id UUID NOT NULL REFERENCES services(id) ON DELETE CASCADE,
    PRIMARY KEY (user_id, service_id)
);

-- =========================
-- Grafik i rezerwacje
-- =========================
CREATE TABLE schedule_blocks (
    id           UUID PRIMARY KEY,
    clinic_id    UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    doctor_id    UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    weekday      INTEGER NOT NULL CHECK (weekday BETWEEN 1 AND 7),
    start_time   TIME NOT NULL,
    end_time     TIME NOT NULL,
    active       BOOLEAN NOT NULL DEFAULT TRUE,
    created_at   TIMESTAMPTZ NOT NULL,
    CONSTRAINT ck_schedule_block_order CHECK (end_time > start_time)
);
CREATE INDEX ix_schedule_blocks_doctor ON schedule_blocks (doctor_id, weekday) WHERE active;

CREATE TABLE absences (
    id           UUID PRIMARY KEY,
    clinic_id    UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    doctor_id    UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    date_from    DATE NOT NULL,
    date_to      DATE NOT NULL,
    reason       VARCHAR(20) NOT NULL,
    note         VARCHAR(500),
    status       VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_by   UUID NOT NULL REFERENCES users(id),
    handled_by   UUID REFERENCES users(id),
    created_at   TIMESTAMPTZ NOT NULL,
    handled_at   TIMESTAMPTZ,
    CONSTRAINT ck_absence_range CHECK (date_to >= date_from)
);
CREATE INDEX ix_absences_doctor ON absences (doctor_id, date_from, date_to);

CREATE TABLE appointments (
    id                UUID PRIMARY KEY,
    clinic_id         UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    patient_id        UUID NOT NULL REFERENCES users(id),
    doctor_id         UUID NOT NULL REFERENCES users(id),
    service_id        UUID NOT NULL REFERENCES services(id),
    start_at          TIMESTAMPTZ NOT NULL,
    end_at            TIMESTAMPTZ NOT NULL,
    status            VARCHAR(20) NOT NULL DEFAULT 'BOOKED',
    price_at_booking  NUMERIC(10,2) NOT NULL,
    cancel_reason     VARCHAR(500),
    created_at        TIMESTAMPTZ NOT NULL,
    updated_at        TIMESTAMPTZ NOT NULL,
    CONSTRAINT ck_appointment_range CHECK (end_at > start_at)
);
CREATE UNIQUE INDEX uq_appointments_active_slot ON appointments (doctor_id, start_at)
    WHERE status = 'BOOKED';
CREATE INDEX ix_appointments_patient ON appointments (patient_id, start_at);
CREATE INDEX ix_appointments_doctor ON appointments (doctor_id, start_at);

CREATE TABLE waiting_list_entries (
    id                    UUID PRIMARY KEY,
    clinic_id             UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    patient_id            UUID NOT NULL REFERENCES users(id),
    service_id            UUID REFERENCES services(id),
    specialty_id          UUID REFERENCES specialties(id),
    doctor_id             UUID REFERENCES users(id),
    date_from             DATE NOT NULL,
    date_to               DATE NOT NULL,
    preferred_times       VARCHAR(100),
    channels              VARCHAR(100),
    linked_appointment_id UUID REFERENCES appointments(id),
    status                VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    created_at            TIMESTAMPTZ NOT NULL,
    CONSTRAINT ck_waitlist_range CHECK (date_to >= date_from)
);
CREATE INDEX ix_waitlist_clinic ON waiting_list_entries (clinic_id, status, created_at);

CREATE TABLE waitlist_offers (
    id               UUID PRIMARY KEY,
    entry_id         UUID NOT NULL REFERENCES waiting_list_entries(id) ON DELETE CASCADE,
    clinic_id        UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    patient_id       UUID NOT NULL REFERENCES users(id),
    doctor_id        UUID NOT NULL REFERENCES users(id),
    service_id       UUID NOT NULL REFERENCES services(id),
    slot_start       TIMESTAMPTZ NOT NULL,
    slot_end         TIMESTAMPTZ NOT NULL,
    hold_expires_at  TIMESTAMPTZ NOT NULL,
    status           VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_at       TIMESTAMPTZ NOT NULL
);
CREATE INDEX ix_waitlist_offers_patient ON waitlist_offers (patient_id, status);

-- =========================
-- Formularze przed wizytą
-- =========================
CREATE TABLE visit_forms (
    id                 UUID PRIMARY KEY,
    clinic_id          UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    series_id          UUID NOT NULL,
    previous_version_id UUID REFERENCES visit_forms(id),
    name               VARCHAR(150) NOT NULL,
    description        VARCHAR(500),
    status             VARCHAR(16) NOT NULL DEFAULT 'DRAFT',
    version            INTEGER NOT NULL DEFAULT 1,
    published_at       TIMESTAMPTZ,
    created_at         TIMESTAMPTZ NOT NULL,
    created_by         UUID NOT NULL REFERENCES users(id)
);
CREATE INDEX ix_visit_forms_clinic ON visit_forms (clinic_id, status, created_at DESC);

CREATE TABLE form_fields (
    id        UUID PRIMARY KEY,
    form_id   UUID NOT NULL REFERENCES visit_forms(id) ON DELETE CASCADE,
    name      VARCHAR(64) NOT NULL,
    label     VARCHAR(200) NOT NULL,
    field_type VARCHAR(16) NOT NULL,
    required  BOOLEAN NOT NULL DEFAULT FALSE,
    options   VARCHAR(1000),
    position  INTEGER NOT NULL,
    CONSTRAINT ck_form_field_type CHECK (field_type IN ('TEXT', 'CHOICE', 'YES_NO', 'DATE'))
);
CREATE UNIQUE INDEX uq_form_field_name ON form_fields (form_id, name);

CREATE TABLE form_assignments (
    id           UUID PRIMARY KEY,
    form_id      UUID NOT NULL REFERENCES visit_forms(id) ON DELETE CASCADE,
    service_id   UUID REFERENCES services(id),
    specialty_id UUID REFERENCES specialties(id),
    CONSTRAINT ck_form_assignment_target CHECK (
        (service_id IS NULL AND specialty_id IS NOT NULL)
        OR (service_id IS NOT NULL AND specialty_id IS NULL)
    )
);
CREATE INDEX ix_form_assignments_form ON form_assignments (form_id);

CREATE TABLE form_submissions (
    id             UUID PRIMARY KEY,
    clinic_id      UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    form_id        UUID NOT NULL REFERENCES visit_forms(id),
    appointment_id UUID NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    patient_id     UUID NOT NULL REFERENCES users(id),
    status         VARCHAR(16) NOT NULL DEFAULT 'DRAFT',
    submitted_at   TIMESTAMPTZ,
    created_at     TIMESTAMPTZ NOT NULL,
    CONSTRAINT uq_form_submission UNIQUE (form_id, appointment_id)
);
CREATE INDEX ix_form_submissions_appointment ON form_submissions (appointment_id);
CREATE INDEX ix_form_submissions_patient ON form_submissions (patient_id, created_at DESC);

CREATE TABLE form_answers (
    id            UUID PRIMARY KEY,
    submission_id UUID NOT NULL REFERENCES form_submissions(id) ON DELETE CASCADE,
    field_id      UUID NOT NULL REFERENCES form_fields(id),
    value         VARCHAR(2000),
    updated_at    TIMESTAMPTZ NOT NULL,
    CONSTRAINT uq_form_answer UNIQUE (submission_id, field_id)
);

-- =========================
-- Dokumentacja medyczna
-- =========================
CREATE TABLE medical_records (
    id              UUID PRIMARY KEY,
    clinic_id       UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    appointment_id  UUID NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    patient_id      UUID NOT NULL REFERENCES users(id),
    doctor_id       UUID NOT NULL REFERENCES users(id),
    history         VARCHAR(4000),
    examination     VARCHAR(4000),
    diagnosis_code  VARCHAR(20),
    diagnosis_note  VARCHAR(500),
    status          VARCHAR(16) NOT NULL DEFAULT 'DRAFT',
    created_at      TIMESTAMPTZ NOT NULL,
    updated_at      TIMESTAMPTZ NOT NULL,
    CONSTRAINT uq_medical_record_appointment UNIQUE (appointment_id)
);
CREATE INDEX ix_medical_records_patient ON medical_records (patient_id, created_at DESC);

CREATE TABLE visit_summaries (
    id              UUID PRIMARY KEY,
    clinic_id       UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    appointment_id  UUID NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    patient_id      UUID NOT NULL REFERENCES users(id),
    doctor_id       UUID NOT NULL REFERENCES users(id),
    recommendations VARCHAR(4000) NOT NULL,
    internal_note   VARCHAR(4000),
    follow_up_note  VARCHAR(500),
    created_at      TIMESTAMPTZ NOT NULL,
    updated_at      TIMESTAMPTZ NOT NULL,
    CONSTRAINT uq_visit_summary_appointment UNIQUE (appointment_id)
);

CREATE TABLE medical_documents (
    id             UUID PRIMARY KEY,
    clinic_id      UUID NOT NULL REFERENCES clinics(id) ON DELETE CASCADE,
    appointment_id UUID NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    patient_id     UUID NOT NULL REFERENCES users(id),
    doctor_id      UUID NOT NULL REFERENCES users(id),
    kind           VARCHAR(16) NOT NULL CHECK (kind IN ('PRESCRIPTION', 'REFERRAL')),
    code           VARCHAR(64) NOT NULL UNIQUE,
    payload        VARCHAR(4000) NOT NULL,
    created_at     TIMESTAMPTZ NOT NULL
);
CREATE INDEX ix_medical_documents_patient ON medical_documents (patient_id, created_at DESC);

COMMIT;
