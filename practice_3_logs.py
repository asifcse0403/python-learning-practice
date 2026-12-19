server_logs = [
    "2026-11-26 | INFO | User login successful",
    "2026-11-26 | ERROR | Database connection timeout",
    "2026-11-26 | WARNING | High memory usage detected",
    "2026-11-26 | ERROR | Failed to parse claim PDF",
    "2026-11-26 | INFO | File uploaded to S3",
    "2026-11-26 | ERROR | Database connection timeout"
]


def analyze_logs(logs):
    summary = {
        "INFO" : 0,
        "WARNING" : 0,
        "ERROR" : 0
    }
    error_msgs = []
    
    for log in logs:
        parts = log.split("|")
        level = parts[1].strip()
        message = parts[2].strip()
        summary[level] += 1
        if level == "ERROR":
            error_msgs.append(message)
    return summary, error_msgs

analyzed_logs = analyze_logs(server_logs)
print(f"{analyzed_logs[0]} and Error Messages : {analyzed_logs[1]}")