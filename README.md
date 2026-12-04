# Cart2Insights – E-Commerce Analytics & Business Intelligence

## Project Overview
Cart2Insights is an end-to-end E-Commerce Analytics and Business Intelligence project developed using Python, Pandas, MySQL, statistical analysis, and Streamlit.

The project analyzes e-commerce transaction data to identify business patterns and generate actionable insights related to sales, customers, sellers, delivery performance, and customer reviews.

## Objectives
- Analyze overall sales and order performance.
- Understand customer purchasing behaviour and repeat purchases.
- Evaluate seller performance and revenue contribution.
- Analyze delivery timelines and delays.
- Examine the relationship between delivery performance and customer satisfaction.
- Present key business insights through an interactive dashboard.

## Technologies Used
- **Python** – Data processing and analysis
- **Pandas & NumPy** – Data cleaning and transformation
- **Matplotlib & Seaborn** – Exploratory data analysis
- **MySQL** – Relational database storage and querying
- **SciPy** – Statistical hypothesis testing
- **Streamlit** – Interactive dashboard development
- **Jupyter Notebook** – Step-by-step analysis

## Dataset
The project uses the Brazilian E-Commerce Public Dataset by Olist.

The dataset contains nine original CSV files covering:
- Customers
- Geolocation
- Orders
- Order items
- Payments
- Reviews
- Products
- Sellers
- Product category translation

Both raw and cleaned datasets are included in the project repository.

## Project Workflow

1. **Data Understanding:** Examined the nine datasets, their structures, dimensions, and relationships.
2. **Data Cleaning:** Identified missing values, duplicates, inconsistent records, and outliers.
3. **Database Integration:** Created and populated nine MySQL tables.
4. **Feature Engineering:** Created order-level, customer-level, and seller-level analytical features.
5. **Exploratory Data Analysis:** Analyzed sales, customer behaviour, seller performance, and delivery trends.
6. **Statistical Analysis:** Applied hypothesis testing to investigate relationships between business variables.
7. **Dashboard Development:** Developed an interactive Streamlit dashboard to present analytical findings.

## Statistical Analysis
The project includes:
- Independent t-test: Comparison of customer review scores for delayed and on-time deliveries.
- One-way ANOVA: Comparison of average order value across product categories.
- Chi-square test: Analysis of the relationship between payment type and order status.

## Key Business Insights
- On-time and early deliveries received higher average review scores than delayed deliveries.
- Delivery duration showed a negative relationship with customer review scores.
- Average order value varied significantly across product categories.
- Seller order volumes showed considerable variation.
- Delivery performance is an important factor associated with customer satisfaction.

## Dashboard
The Streamlit dashboard presents business information through dedicated analytical sections:
- Overview
- Sales Analysis
- Customer Analysis
- Seller Performance
- Delivery Analysis
- Customer Experience

## Project Structure
```text
Cart2Insight/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│
├── streamlit/
│   ├── app.py
│   ├── database.py
│   ├── queries.py
│   └── utils.py
│
├── Cart2Insight.pptx
├── Cart2Insights_ERD.mwb
├── Cart2Insights_ERD.png
├── business_insights.md
├── requirement.txt
├── README.md
└── .gitignore
```

## How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/keerthana-solaiyappan/Cart2Insight.git
```

2. Open the project folder:
```bash
cd Cart2Insight
```

3. Install the required packages:
```bash
pip install -r requirement.txt
```

4. Set up the MySQL database and configure the database connection details.

5. Run the Streamlit application:
```bash
streamlit run streamlit/app.py
```

## Project Deliverables
- Seven Jupyter notebooks
- Raw and cleaned datasets
- MySQL database tables
- Entity Relationship Diagram (ERD)
- Streamlit dashboard
- Business insights report
- Project presentation

## Conclusion
Cart2Insights demonstrates an end-to-end data analytics workflow, transforming raw e-commerce data into structured information, statistical findings, and interactive business intelligence.

The project highlights how data analytics can support better business understanding and data-driven decision-making.

## Dataset Credit
Brazilian E-Commerce Public Dataset by Olist, provided as part of the GUVI capstone project.


