import pandas as pd

raw_records = [
    {"claim_id": " clm-501 ", "category": " medical ", "amount": "14500.50", "status": "approved"},
    {"claim_id": "clm-502", "category": "property", "amount": "82000", "status": "pending"},
    {"claim_id": "clm-503", "category": "medical", "amount": "BAD_DATA", "status": "approved"},
    {"claim_id": "clm-504", "category": "auto", "amount": "9500", "status": "rejected"},
    {"claim_id": "clm-505", "category": "property", "amount": "41000", "status": "approved"},
    {"claim_id": "clm-506", "category": "auto", "amount": "-500", "status": "pending"},
    {"claim_id": "clm-507", "category": "medical", "amount": "12000", "status": "unknown"},
    {"claim_id": "clm-508", "category": "property", "amount": "18500.25", "status": "pending"},
]

def analyze_claims_df(records):
    df = pd.DataFrame(records)
    df['claim_id'] = df['claim_id'].str.strip().str.upper()
    df['category'] = df['category'].str.strip().str.title()
    df['status'] = df['status'].str.strip().str.upper()
    df['amount'] = pd.to_numeric(df['amount'], errors = 'coerce')

    is_valid = (
        df['amount'].notna()
        & (df['amount'] > 0)
        & df['status'].isin(["APPROVED", "PENDING", "REJECTED"])
    )
    valid_df = df[is_valid]
    skipped_df = df[~is_valid]
    summary = valid_df.groupby('status')['amount'].agg(['count','sum'])
    summary['sum'] = summary['sum'].round(2)
    skipped_ids = skipped_df['claim_id'].tolist()
    return summary, skipped_ids

analyzed_claims_df = analyze_claims_df(raw_records)
print(f"Details of correct claims are : \n{analyzed_claims_df[0]}")
print(f"Skipped claims due to incorrect data are : {analyzed_claims_df[1]}")