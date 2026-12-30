# Mono Data Retrieval Reliability Analyzer

## Dataset Data Dictionary

This dataset is synthetic and was created for a prototype analysis.

| Column | Data type | Description | Source |
| --- | --- | --- | --- |
| attempt_id | String | Unique identifier assigned to each retrieval attempt. | Simulated field |
| account_ref | String | Identifier representing the financial account being analysed. | Simulated field |
| attempted_at | Datetime | Date and time when a retrieval attempt occurred. | Simulated field |
| institution_ref | String | Identifier representing the financial institution associated with an account. | Simulated field |
| data_status | String | Retrieval outcome: AVAILABLE, PARTIAL, UNAVAILABLE or FAILED. | Mono-documented status values; simulated records |
| retrieved_data | String | Indicates the data returned in the simulated retrieval, such as balance or transactions. | Based on a Mono-documented API concept; simulated values |
| has_new_data | Boolean | Indicates whether the retrieval contains new data. | Mono-documented API concept; simulated values |
| error_category | String | Analytical classification of the retrieval problem or outcome. | Simulated analytical field |
