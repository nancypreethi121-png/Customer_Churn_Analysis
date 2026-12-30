import pandas as pd
import matplotlib.pyplot as plt
import os

print("CUSTOMER CHURN PROJECT")
print("======================")

# Required columns
required_columns = [
    "customer_id",
    "tenure_months",
    "monthly_charge",
    "tickets",
    "contract",
    "churn"
]

# Contract encoding
contract_mapping = {
    "Monthly": 0,
    "Quarterly": 1,
    "Annual": 2
}


# Function to validate dataset
def validate_data(data):

    if data.empty:
        raise ValueError("Dataset is empty")

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError("Required columns are missing")

    unknown_contracts = (
        set(data["contract"].dropna().unique())
        - set(contract_mapping)
    )

    if unknown_contracts:
        raise ValueError("Unknown contract category found")

    return True


# Read original dataset
df = pd.read_csv("practice-data.csv")

# Display dataset information
print("\nDataset Preview:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Customer ID information
print("\nUnique Customer IDs:")
print(df["customer_id"].nunique())

print("\nContract Categories:")
print(df["contract"].value_counts())


# Create separate working copy
cleaned_df = df.copy()

# Actual validation tests
validation_results = []

# Test 1: Normal input
try:
    validate_data(df)

    validation_results.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "Valid dataset should load",
        "observed": "Dataset loaded and checks passed",
        "pass_fail": "PASS",
        "evidence": f"{len(df)} records checked"
    })

except Exception as e:
    validation_results.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "Valid dataset should load",
        "observed": str(e),
        "pass_fail": "FAIL",
        "evidence": "Normal input validation"
    })


# Test 2: Empty input
try:
    empty_data = pd.DataFrame(columns=required_columns)

    validate_data(empty_data)

    result = "Empty input was accepted"
    status = "FAIL"

except ValueError as e:
    result = str(e)
    status = "PASS"

validation_results.append({
    "test_id": "T02",
    "test_case": "Missing or empty input",
    "expected": "Empty dataset should be rejected",
    "observed": result,
    "pass_fail": status,
    "evidence": "Empty DataFrame test executed"
})


# Test 3: Invalid contract
try:
    invalid_data = df.copy()

    invalid_data.loc[
        invalid_data.index[0], "contract"
    ] = "Biannual"

    validate_data(invalid_data)

    result = "Unknown contract was accepted"
    status = "FAIL"

except ValueError as e:
    result = str(e)
    status = "PASS"

validation_results.append({
    "test_id": "T03",
    "test_case": "Constraint violation",
    "expected": "Unknown contract should be rejected",
    "observed": result,
    "pass_fail": status,
    "evidence": "Invalid contract test executed"
})


# Encode contract type
validate_data(df)

cleaned_df["contract"] = cleaned_df[
    "contract"
].map(contract_mapping)

# Save cleaned dataset
cleaned_df.to_csv(
    "cleaned_customer_history.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")


# Save validation results
validation_df = pd.DataFrame(validation_results)

validation_df.to_csv(
    "validation-results.csv",
    index=False
)

print("\nVALIDATION RESULTS:")
print(validation_df.to_string(index=False))


# Create chart folder
os.makedirs("charts", exist_ok=True)


# Chart 1: Contract distribution
plt.figure(figsize=(7, 5))

df["contract"].value_counts().plot(
    kind="bar"
)

plt.title("Contract Distribution")
plt.xlabel("Contract Type")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig("charts/contract_distribution.png")
plt.close()


# Chart 2: Missing values
plt.figure(figsize=(8, 5))

df.isnull().sum().plot(
    kind="bar"
)

plt.title("Missing Values by Column")
plt.xlabel("Columns")
plt.ylabel("Missing Values")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("charts/missing_values.png")
plt.close()


# Chart 3: Churn distribution
plt.figure(figsize=(7, 5))

df["churn"].value_counts().sort_index().plot(
    kind="bar"
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status (0 = No, 1 = Yes)")
plt.ylabel("Number of Records")

plt.tight_layout()

plt.savefig("charts/churn_distribution.png")
plt.close()


# Save data summary
with open("data_summary.txt", "w") as file:

    file.write("CUSTOMER CHURN DATA SUMMARY\n")
    file.write("===========================\n")

    file.write(f"Total records: {len(df)}\n")
    file.write(f"Total columns: {len(df.columns)}\n")

    file.write(
        f"Unique customer IDs: {df['customer_id'].nunique()}\n"
    )

    file.write(
        f"Total missing values: {df.isnull().sum().sum()}\n"
    )

    file.write("\nContract Distribution:\n")
    file.write(df["contract"].value_counts().to_string())

    file.write("\n\nChurn Distribution:\n")
    file.write(df["churn"].value_counts().to_string())


print("\nCharts saved in charts folder!")
print("\nData summary saved successfully!")

if (validation_df["pass_fail"] == "PASS").all():
    print("\nALL VALIDATION TESTS PASSED!")
    print("\nPROJECT COMPLETED SUCCESSFULLY!")
else:
    print("\nSOME VALIDATION TESTS FAILED!")
    print("Please check validation-results.csv")