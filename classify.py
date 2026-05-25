from processor_regex import classify_with_regex 

def classify(logs):
    for source, log_msg in logs:
        labels = []
        label = classify_log(source, log_msg)
        labels.append(label)
    return labels


def classify_log(source, log_message):
    if source == "LegacyCRM":
        pass # LLM
    else:
        label = classify_with_regex(log_message)
        if label is None:
            pass # BERT
        return label

if __name__ == "__main__":
    logs = [
        ("Source1", "User User123 logged in."),
        ("Source2", "Backup started at 2024-06-01 12:00:00."),
        ("Source3", "Backup completed successfully."),
        ("Source4", "System updated to version 1.2.3."),
        ("Source5", "File report.pdf uploaded successfully by user User456."),
        ("Source6", "Disk cleanup completed successfully."),
        ("Source7", "System reboot initiated by user User789."),
        ("Source8", "Hello Bro")
    ]

    for log in logs:
        label = classify_with_regex(log)
        print(f"Log: '{log}' => Classified as: '{label}'")