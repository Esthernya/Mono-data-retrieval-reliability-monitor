**Mono Data Retrieval Reliability Monitor**



**Project Overview**



The Mono Data Retrieval Reliability Monitor is a data engineering project designed to analyse financial data retrieval activity, identify recurring retrieval failures, monitor institution-level reliability and generate operational insights.



The project uses a synthetic fintech retrieval dataset to demonstrate how Python, SQL and Power BI can work together in an automated data processing and reporting workflow.



**Project Objectives**

* Identify failed, partial and unavailable data retrieval attempts.
* Detect recurring retrieval problems across accounts and institutions.
* Measure institution-level reliability and retrieval performance.
* Classify retrieval incidents by severity and estimate their operational impact.
* Generate actionable operational recommendations.
* Validate SQL analytical outputs against Python-generated results.



**Technology Stack**

* **Python:** Data processing, validation, analysis and automation.
* **Pandas:** Data manipulation and transformation.
* **SQL:** Relational querying and analytical reporting.
* **SQLite:** Local database storage.
* **Power BI:** Data visualisation and reporting.
* **Git and GitHub:** Version control and project documentation.
* **Windows Task Scheduler:** Weekly pipeline execution.



**Dataset**



The project uses synthetic data representing financial data retrieval attempts.



| Attribute | Description |

|---|---|

| Records | 9,235 |

| Accounts | 100 |

| Institutions | 5 fictional institutions |

| Date range | 1 September – 9 November 2026 |

| Data type | Synthetic demonstration data |



The dataset contains four retrieval statuses:



* AVAILABLE
* PARTIAL
* FAILED
* UNAVAILABLE



No real customer information, financial institution records or live Mono API connections are used.



**Data Engineering Workflow**



The pipeline follows these stages:



1\. **Data validation:** Checks missing values, duplicate identifiers and predefined test scenarios.

2\. **Retrieval analysis:** Identifies repeated account-level retrieval problems.

3\. **Institution analysis:** Detects recurring institution-level failure patterns.

4\. **Alert refinement:** Refines detected incident windows.

5\. **Severity classification:** Categorises retrieval problems by severity.

6\. **Impact analysis:** Calculates institution-level retrieval impact.

7\. **Operational recommendations:** Generates institution-specific recommendations.

8\. **Incident summaries:** Produces readable incident summaries.

9\. **Database loading:** Loads the dataset into SQLite.

10\. **SQL analysis:** Generates analytical reports using SQL.

11\. **Output verification:** Compares Python and SQL analytical outputs to confirm consistency.

**Automation**



The project includes a Python orchestration script (run\_pipeline.py) that executes 16 processing and verification scripts in sequence.



The runner stops if a script fails, helping prevent incomplete pipeline execution.



Windows Task Scheduler is configured to execute the pipeline weekly.



The existing synthetic dataset is used as the pipeline input. Dataset regeneration is deliberately excluded from the scheduled workflow.



**Key Findings**



The completed analysis identified:



* 2,306 retrieval attempts with problem statuses.
* 554 refined institution-level alert records.
* 508 MEDIUM-severity alerts.
* 46 HIGH-severity alerts.
* INST002 recorded the highest number of problem attempts (646).
* INST004 recorded the highest high-severity share (57.38%).



**Data Quality and Output Verification**



The project compares three analytical outputs generated independently through Python and SQL:



* Institution reliability summary.
* Monthly institution trends.
* Institution status breakdown.



All three comparisons passed the final verification test, confirming that the corresponding Python and SQL outputs matched.

**Power BI Dashboard**



The Power BI dashboard presents the results of the retrieval reliability analysis through three connected report pages:



**Dashboard screenshots**

**1. Overview**

!\[Overview](dashboard\_screenshots/overview.png)



**2. Institution Performance**

!\[Institution Performance](dashboard\_screenshots/institution-performance.png)



**3. Incident Analysis**

!\[Incident Analysis](dashboard\_screenshots/incident-analysis.png)



The interactive Power BI report is available in \[`Mono.pbix`](Mono.pbix). Download the file and open it using Power BI Desktop to explore the report.



**Project Structure**



mono-data-retrieval-reliability-monitor/

│

├── documentation/

├── final\_reports/

├── .gitignore

├── README.md

├── run\_pipeline.py

├── generate\_dataset.py

├── check\_data.py

├── analyze\_retrievals.py

├── analyze\_institution\_patterns.py

├── refine\_institution\_alerts.py

├── classify\_retrieval\_severity.py

├── calculate\_retrieval\_impact.py

├── generate\_operational\_recommendations.py

├── generate\_incident\_summaries.py

├── load\_dataset\_to\_sqlite.py

├── verify\_sql\_python\_outputs.py

└── other supporting Python and SQL scripts



**Running the Pipeline**



**Prerequisites**



* Python
* Pandas
* SQLite



**Execution**



Clone the repository, navigate into the project directory and run:



&#x20;python run\_pipeline.py



The pipeline processes the existing dataset and generates the analytical outputs.



To create a fresh synthetic dataset separately, run:



&#x20;python generate\_dataset.py



Note: Regenerating the dataset changes the input data used for subsequent analysis.



**Limitations**



* The dataset is synthetic and does not represent actual financial transactions or live customer activity.
* The institutions are fictional.
* The project does not currently connect to the Mono API.
* Weekly automation is configured for a local Windows environment.
* The project demonstrates analytical monitoring and reliability assessment rather than a production financial monitoring service.



**Future Improvements**



* Integrate live or authorised financial data retrieval sources.
* Introduce automated notifications for high-severity incidents.
* Expand monitoring to support additional institutions.
* Deploy the pipeline in a cloud environment.
* Implement automated reporting and monitoring.



**Project category**: Data Engineering

**Status**: Completed demonstration pipeline; live API integration and production deployment are future improvements.

