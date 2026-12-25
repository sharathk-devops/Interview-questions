CREATE TABLE doctors (
    doctor_id INTEGER PRIMARY KEY,
    name      TEXT NOT NULL,
    specialty TEXT NOT NULL
);

CREATE TABLE consultations (
    consult_id   INTEGER PRIMARY KEY,
    doctor_id    INTEGER REFERENCES doctors(doctor_id),
    patient_name TEXT NOT NULL,
    fee          REAL NOT NULL,
    status       TEXT NOT NULL
);

CREATE TABLE loan_applications (
    app_id    INTEGER PRIMARY KEY,
    applicant TEXT NOT NULL,
    branch    TEXT NOT NULL,
    amount    REAL NOT NULL,
    status    TEXT NOT NULL
);
