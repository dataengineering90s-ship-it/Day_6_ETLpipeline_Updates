## Simple ETL Pipeline with Python \& PostgreSQL ✨



This project is a \*\*simple end-to-end ETL pipeline\*\* built with Python and PostgreSQL.  

It extracts a CSV file, cleans and transforms the data using Pandas, and loads the final dataset into a PostgreSQL database.  



The project demonstrates \*\*core data engineering skills\*\* such as modular ETL design, configuration management, logging, and database operations.



---



## ✨ 1. Project Explanation



\- Extract data from CSV files located in the `data/` folder  

\- Clean and transform data using Pandas (`src/transform.py`)  

\- Load the final dataset into a PostgreSQL database (`src/load.py`)  

\- Keep sensitive credentials in a `.env` file  

\- Log ETL steps in `logs/etl.log`  

\- Modular structure: `extract.py`, `transform.py`, `load.py`, and `etl.py`  



---



## 📁 2. Folder Structure



```text

etl\_project/

│

├── data/                   # Raw CSV files

├── logs/                   # ETL logs

│   └── etl.log

├── output/                 # Optional: cleaned/processed files

├── src/                    # Python modules

│   ├── extract.py

│   ├── transform.py

│   ├── load.py

│   ├── etl.py              # Main ETL runner

│   └── utils.py            # Logger \& helpers

├── .env                    # Database credentials (ignored in git)

├── .gitignore

├── requirements.txt

└── README.md



---



## ▶️ 3. How to Run



1. Clone the repository

&nbsp;	git clone <your\_repo\_url>

&nbsp;	cd etl\_project



2\. Install dependencies

&nbsp;	pip install -r requirements.txt



3\. Set up .env file

&nbsp;	DB\_USER=your\_username

&nbsp;	DB\_PASSWORD=your\_password

&nbsp;	DB\_HOST=localhost

&nbsp;	DB\_PORT=5432

&nbsp;	DB\_NAME=your\_database



3\. Run the ETL pipeline

&nbsp;	python src/etl.py



4\. Check logs

&nbsp;	cat logs/etl.log

&nbsp;	pgsql



---



## 🧪 4. Sample SQL Queries



1. Check the loaded table :

&nbsp;	SELECT \* FROM sales LIMIT 10;



2\. Get total sales per product :

&nbsp;	SELECT product, SUM(total\_price) AS total\_sales

&nbsp;	FROM sales

&nbsp;	GROUP BY product

&nbsp;	ORDER BY total\_sales DESC;



3\. UPSERT example :

&nbsp;	INSERT INTO sales (order\_id, product, quantity, total\_price, order\_date)

&nbsp;	VALUES (1, 'Product A', 2, 50.0, '2025-11-27')

&nbsp;	ON CONFLICT (order\_id)

&nbsp;	DO UPDATE SET

&nbsp;   		product = EXCLUDED.product,

&nbsp;   		quantity = EXCLUDED.quantity,

&nbsp;   		total\_price = EXCLUDED.total\_price,

&nbsp;   		order\_date = EXCLUDED.order\_date;



---



## 🚀 5. Future Improvements



Below are enhancements planned for the next version of this ETL project:



\- 🔄 Add Airflow orchestration to schedule and monitor pipeline runs.

\- 🐳 Containerize the project using Docker for easy deployment.

\- ☁️ Use AWS S3 as the raw data source and download files using boto3.

\- 📈 Implement incremental loading (load only new or updated rows).

\- 🧪 Add data quality checks using Great Expectations.

\- 🌐 Add a FastAPI API endpoint to trigger the ETL manually.

\- 📊 Build a dashboard (Metabase / PowerBI) showing KPIs from the database.



---



## 📸 6. Screenshot

![Database Table](images/sales_table.png)



---



## 🧪 7. Exercises



* Add additional data cleaning steps (e.g., remove duplicates, normalize strings)
* Modify the load function to handle a new table with different columns
* Add more detailed logging for debugging
* Implement command-line arguments for ETL configuration
* Experiment with UPSERT and batch inserts
