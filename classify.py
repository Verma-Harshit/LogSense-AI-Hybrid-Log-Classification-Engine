from processor_bert import classify_with_bert
from processor_LLM import classify_with_llm
from processor_regex import classify_with_regex
import pandas as pd
import os
def classify(logs):
    results = []   # list to store outputs

    for source, log_msg in logs:
        label = classify_log(source, log_msg)
        results.append((source, log_msg, label))

    return results


def classify_log(source, log_message):
    if pd.isna(log_message):
        return "Unclassified"
    log_message = str(log_message)

    if source == "LegacyCRM":
        label = classify_with_llm(log_message)
    else:
        label = classify_with_regex(log_message)
        if label is None:
            label = classify_with_bert(log_message)
    return label

def classify_csv(input_csv):
    df = pd.read_csv(input_csv)
    results = df["target_label"] = classify(list(zip(df["Source"], df["log_message"])))
    df["target_label"] = [r[2] for r in results]

    output_file = os.path.join(os.path.dirname(input_csv), "output.csv")


    df.to_csv(output_file, index=False)

if __name__ == "__main__":

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    input_file = os.path.join(BASE_DIR, "resources", "test.csv")
    output_file = os.path.join(BASE_DIR, "resources", "output.csv")

    classify_csv(input_file)



