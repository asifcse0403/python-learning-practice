raw_policies = [
    "POL-301 | Ravi | 12000.75 | 15 | active",
    "POL-302 | Anita | 8500 | -3 | active",
    "POL-303 | Suresh | INVALID | 10 | active",
    "POL-304 | Kavya | 24000.5 | 45 | active",
    "POL-305 | Manoj | 15000 | 5 | cancelled",
    "POL-306 | Incomplete",
    "POL-307 | Deepa | 9200.25 | 0 | active",
    "POL-308 | Arjun | 0 | 20 | active",
]

def classify_renewal(policies):
    summary = {
        "URGENT" : {"COUNT" : 0, "TOTAL_AMOUNT" : 0.0, "POLICY_IDS" : []},
        "UPCOMING" : {"COUNT" : 0, "TOTAL_AMOUNT" : 0.0, "POLICY_IDS" : []},
        "LATER" : {"COUNT" : 0, "TOTAL_AMOUNT" : 0.0, "POLICY_IDS" : []}
    }
    skipped_count = 0

    for policy in policies:
        try:
            parts = policy.split("|")
            policy_id = parts[0].strip().upper()
            holder_name = parts[1].strip()
            premium = float(parts[2].strip())
            days_left = int(parts[3].strip())
            status = parts[4].strip().upper()
        except (ValueError, IndexError, KeyError):
            skipped_count +=1
            continue

        if len(parts) != 5 or premium <= 0 or days_left < 0 or status != "ACTIVE":
            skipped_count +=1
        elif days_left >= 0 and days_left <= 15:
            summary["URGENT"]["COUNT"] +=1
            summary["URGENT"]["TOTAL_AMOUNT"] = round(summary["URGENT"]["TOTAL_AMOUNT"] + premium, 2)
            summary["URGENT"]["POLICY_IDS"].append(policy_id)
        elif days_left >= 16 and days_left <= 30:
            summary["UPCOMING"]["COUNT"] +=1
            summary["UPCOMING"]["TOTAL_AMOUNT"] = round(summary["UPCOMING"]["TOTAL_AMOUNT"] + premium, 2)
            summary["UPCOMING"]["POLICY_IDS"].append(policy_id)
        elif days_left > 30:
            summary["LATER"]["COUNT"] +=1
            summary["LATER"]["TOTAL_AMOUNT"] = round(summary["LATER"]["TOTAL_AMOUNT"] + premium, 2)
            summary["LATER"]["POLICY_IDS"].append(policy_id)
    return summary, skipped_count

renewal_summary = classify_renewal(raw_policies)
print(f"Renewal Policies Summary : {renewal_summary[0]}")
print(f"Skipped Policies Summary : {renewal_summary[1]}")
