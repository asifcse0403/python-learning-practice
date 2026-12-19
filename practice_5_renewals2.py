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
    skipped_count = []

    for policy in policies:
        parts = policy.split("|")
        if len(parts) != 5:
            skipped_count.append(policy_id)
            continue
        policy_id = parts[0].strip().upper()
        holder_name = parts[1].strip()
        try:
            premium = float(parts[2].strip())
            days_left = int(parts[3].strip())
        except (ValueError, IndexError, KeyError):
            skipped_count.append(policy_id)
            continue
        status = parts[4].strip().upper()
        if premium <= 0 or days_left < 0 or status != "ACTIVE":
            skipped_count.append(policy_id)
            continue
        key = "URGENT" if days_left <= 15 else "UPCOMING" if days_left <=30 else "LATER"
        summary[key]["COUNT"] +=1
        summary[key]["TOTAL_AMOUNT"] = round(summary[key]["TOTAL_AMOUNT"] + premium, 2)
        summary[key]["POLICY_IDS"].append(policy_id)
    return summary, skipped_count

renewal_summary = classify_renewal(raw_policies)
print(f"Renewal Policies Summary : {len(renewal_summary[0])}")
print(f"URGENT : {renewal_summary[0]["URGENT"]}")
print(f"UPCOMING : {renewal_summary[0]["UPCOMING"]}")
print(f"LATER : {renewal_summary[0]["LATER"]}")
print(f"Skipped Policies Summary : {len(renewal_summary[1])} , Skipped Policy IDs : {renewal_summary[1]}")
