import pandas as pd

insurance_df = pd.read_csv("insurance_response_835.csv")
hospital_df = pd.read_csv("hospital_claims_837.csv")

# =========================================================
# MERGE DATASETS
merged_df = pd.merge(
    hospital_df,
    insurance_df,
    left_on="ec_ClaimNo",
    right_on="pc_ClaimID",
    how="inner"
)

print("\nMerged Dataset")
print(merged_df.head())

# merged_df.to_csv(
#     "merged_claims_data.csv",index=False)

denied_claims = merged_df[
    merged_df["pc_ClaimStatus"] == "4"
]

print(
    denied_claims[
        [
            "ec_ClaimNo",
            "pcla_AdjustmentReason",
            "pcl_RemarkCodes"
        ]
    ].head()
)