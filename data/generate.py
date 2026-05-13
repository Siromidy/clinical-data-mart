import duckdb, random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
Faker.seed(42)

con = duckdb.connect("dev.duckdb")

con.execute("""CREATE OR REPLACE TABLE raw_patients (patient_id VARCHAR, first_name VARCHAR, last_name VARCHAR, dob VARCHAR, gender VARCHAR, state VARCHAR)""")
for _ in range(500):
    con.execute("INSERT INTO raw_patients VALUES (?,?,?,?,?,?)", [fake.uuid4(), fake.first_name(), fake.last_name(), str(fake.date_of_birth(minimum_age=18,maximum_age=90)), random.choice(['M','F','U']), fake.state()])

con.execute("""CREATE OR REPLACE TABLE raw_departments (dept_id VARCHAR, dept_name VARCHAR, dept_type VARCHAR)""")
for d in [('D001','Emergency','ED'),('D002','Cardiology','Inpatient'),('D003','Oncology','Inpatient'),('D004','Orthopedics','Outpatient'),('D005','Neurology','Outpatient')]:
    con.execute("INSERT INTO raw_departments VALUES (?,?,?)", list(d))

con.execute("""CREATE OR REPLACE TABLE raw_providers (provider_id VARCHAR, provider_name VARCHAR, credential VARCHAR, dept_id VARCHAR)""")
for _ in range(50):
    con.execute("INSERT INTO raw_providers VALUES (?,?,?,?)", [fake.uuid4(), "Dr. "+fake.last_name(), random.choice(['MD','DO','NP','PA']), random.choice(['D001','D002','D003','D004','D005'])])

patient_ids = [r[0] for r in con.execute("SELECT patient_id FROM raw_patients").fetchall()]
provider_ids = [r[0] for r in con.execute("SELECT provider_id FROM raw_providers").fetchall()]
con.execute("""CREATE OR REPLACE TABLE raw_encounters (encounter_id VARCHAR, patient_id VARCHAR, provider_id VARCHAR, dept_id VARCHAR, admit_dt VARCHAR, discharge_dt VARCHAR, encounter_type VARCHAR)""")
for _ in range(2000):
    admit = fake.date_time_between(start_date='-2y', end_date='now')
    discharge = admit + timedelta(hours=random.randint(1,72))
    con.execute("INSERT INTO raw_encounters VALUES (?,?,?,?,?,?,?)", [fake.uuid4(), random.choice(patient_ids), random.choice(provider_ids), random.choice(['D001','D002','D003','D004','D005']), str(admit), str(discharge), random.choice(['Inpatient','Outpatient','Emergency'])])

icd_codes = [('I21','Acute MI'),('J18','Pneumonia'),('E11','Type 2 Diabetes'),('M54','Back Pain'),('G43','Migraine'),('C34','Lung Cancer'),('N39','UTI'),('F32','Depression')]
encounter_ids = [r[0] for r in con.execute("SELECT encounter_id FROM raw_encounters").fetchall()]
con.execute("""CREATE OR REPLACE TABLE raw_diagnoses (encounter_id VARCHAR, icd_code VARCHAR, diagnosis_desc VARCHAR, diagnosis_seq INTEGER)""")
for _ in range(3000):
    icd = random.choice(icd_codes)
    con.execute("INSERT INTO raw_diagnoses VALUES (?,?,?,?)", [random.choice(encounter_ids), icd[0], icd[1], random.randint(1,3)])

print("Done. Tables created:")
for t in con.execute("SHOW TABLES").fetchall():
    print(" ", t[0], "-", con.execute(f"SELECT COUNT(*) FROM {t[0]}").fetchone()[0], "rows")
con.close()
