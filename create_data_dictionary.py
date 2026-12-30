
data_dictionary = [
    {
        "Column": "attempt_id",
        "Data type": "String",
        "Description": "Unique identifier assigned to each retrieval attempt.",
        "Source": "Simulated field"
    },
    {
        "Column": "account_ref",
        "Data type": "String",
        "Description": "Identifier representing the financial account being analysed.",
        "Source": "Simulated field"
    },
    {
        "Column": "attempted_at",
        "Data type": "Datetime",
        "Description": "Date and time when a retrieval attempt occurred.",
        "Source": "Simulated field"
    },
    {
        "Column": "institution_ref",
        "Data type": "String",
        "Description": "Identifier representing the financial institution associated with an account.",
        "Source": "Simulated field"
    },
    {
        "Column": "data_status",
        "Data type": "String",
        "Description": "Retrieval outcome: AVAILABLE, PARTIAL, UNAVAILABLE or FAILED.",
        "Source": "Mono-documented status values; simulated records"
    },
    {
        "Column": "retrieved_data",
        "Data type": "String",
        "Description": "Indicates the data returned in the simulated retrieval, such as balance or transactions.",
        "Source": "Based on a Mono-documented API concept; simulated values"
    },
    {
        "Column": "has_new_data",
        "Data type": "Boolean",
        "Description": "Indicates whether the retrieval contains new data.",
        "Source": "Mono-documented API concept; simulated values"
    },
    {
        "Column": "error_category",
        "Data type": "String",
        "Description": "Analytical classification of the retrieval problem or outcome.",
        "Source": "Simulated analytical field"
    }
]

# Convert the dictionary into a Markdown table
headers = list(data_dictionary[0].keys())

table = "| " + " | ".join(headers) + " |\n"
table += "| " + " | ".join(["---"] * len(headers)) + " |\n"

for item in data_dictionary:
    table += "| " + " | ".join(str(item[h]) for h in headers) + " |\n"

with open("data_dictionary.md", "w", encoding="utf-8") as file:
    file.write("# Mono Data Retrieval Reliability Analyzer\n\n")
    file.write("## Dataset Data Dictionary\n\n")
    file.write("This dataset is synthetic and was created for a prototype analysis.\n\n")
    file.write(table)

print("DATA DICTIONARY CREATED SUCCESSFULLY")
print("Saved as: data_dictionary.md")
