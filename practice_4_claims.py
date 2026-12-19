raw_claims = [
    "CLM-201 | Medical | 14500.50 | approved",
    "CLM-202 | Property | 82000 | pending",
    "CLM-203 | Medical | BAD_DATA | approved",
    "CLM-204 | Auto | 9500 | rejected",
    "CLM-205 | Property | 41000 | approved",
    "CLM-206 | Incomplete Line",
    "CLM-207 | Auto | -500 | pending",
    "CLM-208 | Medical | 12000 | unknown",
]

def summarize_claims(claims):
    summary = {
        "APPROVED": {"COUNT" : 0, "TOTAL_AMOUNT" : 0.0, "CLAIM_IDS" : []},
        "PENDING": {"COUNT" : 0, "TOTAL_AMOUNT" : 0.0, "CLAIM_IDS" : []},
        "REJECTED": {"COUNT" : 0, "TOTAL_AMOUNT" : 0.0, "CLAIM_IDS" : []}
    }  
    skipped_count = []

    for claim in claims:
            try:
                parts = claim.split("|")
                claim_id = parts[0].strip().upper()
                category = parts[1].strip().title()
                amount = float(parts[2].strip())
                status = parts[3].strip().upper()
                if amount <= 0 or len(parts) != 4 or status not in summary:
                    skipped_count.append(claim_id)
                else:
                    summary[status]["COUNT"] +=1
                    summary[status]["TOTAL_AMOUNT"] = round(summary[status]["TOTAL_AMOUNT"] + amount, 2)
                    summary[status]["CLAIM_IDS"].append(claim_id)
                    #summary[status] +=1
            except (ValueError, IndexError, KeyError):
                skipped_count.append(claim_id)
    return summary, skipped_count


real_claims = summarize_claims(raw_claims)
print(f"Claim Summary : {real_claims[0]}") 
print(f"Total Skipped Claims are : {len(real_claims[1])} \nSkipped Claim IDs are : {real_claims[1]}")
