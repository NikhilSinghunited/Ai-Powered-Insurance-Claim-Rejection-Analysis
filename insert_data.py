import pandas as pd
import random
from faker import Faker
from datetime import timedelta

fake = Faker()

# =========================================================
# SAMPLE VALUES
# =========================================================

insurance_types = [
    "Commercial",
    "Medicare",
    "Medicaid"
]

payers = [
    "Aetna",
    "Blue Cross Blue Shield",
    "United Healthcare",
    "Cigna",
    "Humana"
]

claim_status = ["1", "4"]

carc_codes = [
    "4", "16", "18", "29", "50",
    "96", "97", "197", "252"
]

adjustment_groups = [
    "CO", "PR", "OA", "PI"
]

procedure_codes = [
    "99213",
    "99214",
    "72148",
    "27447",
    "93000",
    "80050"
]

diagnosis_codes = [
    "J06.9",
    "M54.5",
    "M17.11",
    "M51.16",
    "E11.9",
    "I10"
]

modifier_values = [
    "25",
    "59",
    "LT",
    "RT",
    "GA",
    ""
]

remark_codes = [
    "N20",
    "N386",
    "M15",
    "N30",
    "MA130"
]

delay_reason_codes = [
    "",
    "A1",
    "B2",
    "15"
]

type_of_bill = [
    "111",
    "131",
    "851"
]

revenue_codes = [
    "0450",
    "0300",
    "0250",
    "0360"
]

place_of_service = [
    "11",
    "21",
    "22",
    "23"
]

diag_pointers = [
    "1",
    "2",
    "3",
    "4",
    ""
]

# =========================================================
# CREATE HOSPITAL CLAIM DATASET (837)
# =========================================================

claims_837 = []

NUM_RECORDS = 100

for i in range(NUM_RECORDS):

    claim_id = f"CLM-2026-{1000+i}"

    service_date = fake.date_between(
        start_date="-1y",
        end_date="today"
    )

    billed_amount = round(
        random.uniform(500, 15000), 2
    )

    procedure_amount = round(
        random.uniform(100, 5000), 2
    )

    claim_837 = {

        # =================================================
        # CLAIM LEVEL FIELDS
        # =================================================

        "ec_ClaimNo": claim_id,

        "ec_Amount": billed_amount,

        "ec_PlaceOfService": random.choice(
            ["Office", "Hospital"]
        ),

        "ec_PayerName": random.choice(payers),

        "ec_PayerID": fake.bothify(
            text="???-###"
        ),

        "ec_InsuranceType": random.choice(
            insurance_types
        ),

        "ec_PrincipalDiagnosis": random.choice(
            diagnosis_codes
        ),

        "ec_Diag2": random.choice(
            diagnosis_codes
        ),

        "ec_Diag3": random.choice(
            diagnosis_codes
        ),

        "ec_Diag4": random.choice(
            diagnosis_codes
        ),

        "ec_BillProvNPI": fake.random_number(
            digits=10
        ),

        "ec_RendProvNPI": fake.random_number(
            digits=10
        ),

        "ec_ServiceDateFrom": service_date,

        "ec_ServiceDateTo": service_date,

        "ec_PriorAuthorization": random.choice([
            "AUTH12345",
            "AUTH99887",
            ""
        ]),

        "ec_TypeOfBill": random.choice(
            type_of_bill
        ),

        "ec_ClaimFrequency": random.choice(
            ["1", "7", "8"]
        ),

        "ec_DelayReasonCode": random.choice(
            delay_reason_codes
        ),

        "ec_PatientRelationship": random.choice([
            "Self",
            "Spouse",
            "Child"
        ]),

        "ec_SubscriberID": fake.bothify(
            text="SUB######"
        ),

        # =================================================
        # SERVICE LINE FIELDS
        # =================================================

        "cd_ProcedureCode": random.choice(
            procedure_codes
        ),

        "cd_Modifier1": random.choice(
            modifier_values
        ),

        "cd_Modifier2": random.choice(
            modifier_values
        ),

        "cd_Modifier3": random.choice(
            modifier_values
        ),

        "cd_Modifier4": random.choice(
            modifier_values
        ),

        "cd_Amount": procedure_amount,

        "cd_Quantity": random.randint(1, 5),

        "cd_DiagPointer1": random.choice(
            diag_pointers
        ),

        "cd_DiagPointer2": random.choice(
            diag_pointers
        ),

        "cd_DiagPointer3": random.choice(
            diag_pointers
        ),

        "cd_DiagPointer4": random.choice(
            diag_pointers
        ),

        "cd_PlaceOfService": random.choice(
            place_of_service
        ),

        "cd_ServiceDateFrom": service_date,

        "cd_ServiceDateTo": service_date,

        "cd_RevenueCode": random.choice(
            revenue_codes
        ),

        "cd_PriorAuthNo": random.choice([
            "AUTH12345",
            "AUTH99887",
            ""
        ])
    }

    claims_837.append(claim_837)

df_837 = pd.DataFrame(claims_837)

# =========================================================
# CREATE INSURANCE RESPONSE DATASET (835)
# =========================================================

claims_835 = []

for claim in claims_837:

    denial = random.choice([True, False])

    claim_amount = claim["ec_Amount"]

    paid_amount = (
        0 if denial
        else round(claim_amount * 0.8, 2)
    )

    patient_resp = round(
        claim_amount * 0.2, 2
    )

    received_date = (
        pd.to_datetime(
            claim["ec_ServiceDateFrom"]
        )
        + timedelta(
            days=random.randint(10, 300)
        )
    )

    claim_835 = {

        # =================================================
        # PAYMENT LEVEL FIELDS
        # =================================================

        "cp_PayerName": claim["ec_PayerName"],

        "cp_PaymentAmount": paid_amount,

        "cp_PaymentMethod": random.choice([
            "EFT",
            "Check"
        ]),

        "cp_PayerID": claim["ec_PayerID"],

        "cp_PayeeName": fake.company(),

        "cp_TotalClaimCount": 1,

        "cp_TotalDeniedChargeAmount": (
            claim_amount if denial else 0
        ),

        "cp_TotalClaimChargeAmount": claim_amount,

        "cp_EffectiveDate": fake.date_this_year(),

        # =================================================
        # CLAIM LEVEL FIELDS
        # =================================================

        "pc_ClaimID": claim["ec_ClaimNo"],

        "pc_ClaimStatus": (
            "4" if denial else "1"
        ),

        "pc_ClaimAmount": claim_amount,

        "pc_ClaimPaid": paid_amount,

        "pc_PatientResponsibility": patient_resp,

        "pc_InsuranceType": claim[
            "ec_InsuranceType"
        ],

        "pc_StatementBegin": claim[
            "ec_ServiceDateFrom"
        ],

        "pc_StatementEnd": claim[
            "ec_ServiceDateTo"
        ],

        "pc_ReceivedDate": received_date,

        "pc_PriorAuthNum": claim[
            "ec_PriorAuthorization"
        ],

        "pc_PatientLast": fake.last_name(),

        "pc_PatientFirst": fake.first_name(),

        "pc_RenderingID": fake.random_number(
            digits=10
        ),

        # =================================================
        # LINE LEVEL FIELDS
        # =================================================

        "pcl_ProcedureCode": claim[
            "cd_ProcedureCode"
        ],

        "pcl_ProcedureModifier1": claim[
            "cd_Modifier1"
        ],

        "pcl_ProcedureModifier2": claim[
            "cd_Modifier2"
        ],

        "pcl_ProcedureModifier3": claim[
            "cd_Modifier3"
        ],

        "pcl_ProcedureModifier4": claim[
            "cd_Modifier4"
        ],

        "pcl_ChargedAmount": claim[
            "cd_Amount"
        ],

        "pcl_PaidAmount": (
            0 if denial
            else round(
                claim["cd_Amount"] * 0.8,
                2
            )
        ),

        "pcl_AllowedAmount": round(
            claim["cd_Amount"] * 0.9,
            2
        ),

        "pcl_ServiceDate": claim[
            "ec_ServiceDateFrom"
        ],

        "pcl_RemarkCodes": random.choice(
            remark_codes
        ),

        # =================================================
        # ADJUSTMENT FIELDS
        # =================================================

        "pcla_AdjustmentGroup": random.choice(
            adjustment_groups
        ),

        "pcla_AdjustmentReason": (
            random.choice(carc_codes)
            if denial else ""
        ),

        "pcla_AdjustmentAmount": (
            claim_amount if denial else 0
        ),

        "pcla_AdjustmentQty": random.randint(
            1, 5
        )
    }

    claims_835.append(claim_835)

df_835 = pd.DataFrame(claims_835)

# =========================================================
# SAVE DATASETS
# =========================================================

df_837.to_csv(
    "hospital_claims_837.csv",
    index=False
)

df_835.to_csv(
    "insurance_response_835.csv",
    index=False
)

# =========================================================
# OUTPUT
# =========================================================

print("\nHospital Dataset (837)")
print(df_837.head())

print("\nInsurance Dataset (835)")
print(df_835.head())

print("\nFiles Generated Successfully")
print("hospital_claims_837.csv")
print("insurance_response_835.csv")