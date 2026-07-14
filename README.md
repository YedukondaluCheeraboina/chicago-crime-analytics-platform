# 🚔 Chicago Crime Analytics Platform

<p align="center">

**An End-to-End Crime Intelligence & Business Analytics Platform built with Python, SQLite, Streamlit and Plotly.**

Analyze historical Chicago crime data through an interactive dashboard featuring ETL processing, statistical analysis, business intelligence reports, and data visualization.

</p>

---

## 🌐 Live Demo

🚀 **Live Application**

https://chicago-crime-analytics-platform.streamlit.app/

---

## 📂 GitHub Repository

https://github.com/YedukondaluCheeraboina/chicago-crime-analytics-platform

---

# 📖 Table of Contents

- Project Overview
- Key Features
- Dashboard Modules
- Technology Stack
- System Architecture
- Project Structure
- Installation
- Running the Application
- Dashboard Preview
- Future Enhancements
- Author
- License

---

# 📌 Project Overview

The **Chicago Crime Analytics Platform** is an end-to-end data analytics application developed using the **Chicago Police Department (CPD) Crime Dataset**.

The platform transforms raw crime records into meaningful business insights through a complete ETL pipeline, feature engineering, statistical analysis, interactive dashboards, and downloadable reports.

Unlike traditional data analysis notebooks, this project delivers a production-style web application built with **Streamlit**, allowing users to explore crime patterns through an intuitive interface.

The application demonstrates real-world implementation of:

- ETL Pipeline Development
- Data Cleaning & Preprocessing
- Feature Engineering
- SQLite Database Integration
- Interactive Business Dashboards
- Statistical Analysis
- Crime Trend Visualization
- PDF, Excel & CSV Report Generation
- Modular Software Architecture

---

# ✨ Key Features

## 🚔 Interactive Dashboard

- Executive KPI Cards
- Dynamic Filters
- Crime Trend Analysis
- Arrest Statistics
- Interactive Visualizations

---

## 📊 Crime Analysis

- Crime Category Analysis
- District-wise Analysis
- Community-wise Analysis
- Monthly Crime Trends
- Hotspot Identification
- Executive Insights
- Export Reports

---

## 📈 Statistical Analysis

- Distribution Analysis
- Correlation Analysis
- Outlier Detection
- Hourly Crime Analysis
- Arrest Rate Statistics
- Interactive Charts

---

## 🗄️ Database Reports

- Yearly Crime Reports
- Crime Category Reports
- Arrest Summary Reports
- Interactive Reporting Dashboard
- Export to PDF, Excel & CSV

---

## ℹ️ Project Information

- Project Overview
- Technology Stack
- System Architecture
- Module Information
- Developer Information
- Project Status

---

# 🛠 Technology Stack

| Category | Technologies |
|----------|--------------|
| **Programming Language** | Python 3.13 |
| **Web Framework** | Streamlit |
| **Database** | SQLite |
| **ORM / Database Access** | SQLAlchemy |
| **Data Processing** | Pandas, NumPy |
| **Data Visualization** | Plotly, Matplotlib, Seaborn |
| **Statistical Analysis** | SciPy |
| **Report Generation** | ReportLab, OpenPyXL |
| **Image Processing** | Pillow |
| **Version Control** | Git, GitHub |
| **Development Tools** | VS Code, Jupyter Notebook |

---

# 🏗 System Architecture

```text
                         Chicago Crime Dataset (CSV)
                                      │
                                      ▼
                              Data Loading Module
                                      │
                                      ▼
                             Data Cleaning Module
                                      │
                                      ▼
                        Feature Engineering Module
                                      │
                                      ▼
                             SQLite Database
                                      │
               ┌──────────────────────┼──────────────────────┐
               │                      │                      │
               ▼                      ▼                      ▼
        Dashboard Module      Crime Analysis      Statistical Analysis
               │                      │                      │
               └──────────────────────┼──────────────────────┘
                                      │
                                      ▼
                             Database Reports
                                      │
                                      ▼
                         Streamlit Web Application
                                      │
                                      ▼
                        Interactive Business Dashboard
```

---

# 🔄 ETL Workflow

```text
Raw Crime Dataset (.csv)
            │
            ▼
      Load Dataset
            │
            ▼
     Data Cleaning
            │
            ▼
 Feature Engineering
            │
            ▼
    SQLite Database
            │
            ▼
  Reporting Tables
            │
            ▼
 Interactive Dashboards
            │
            ▼
 PDF • Excel • CSV Reports
```

---

# 📊 Core Functionalities

- ✅ End-to-End ETL Pipeline
- ✅ Data Cleaning & Preprocessing
- ✅ Feature Engineering
- ✅ SQLite Database Integration
- ✅ Interactive Streamlit Dashboard
- ✅ Crime Trend Analysis
- ✅ Statistical Analysis
- ✅ Business Intelligence Reports
- ✅ Dynamic Filtering
- ✅ Interactive Charts
- ✅ PDF Report Generation
- ✅ Excel Export
- ✅ CSV Export
- ✅ Modular Software Architecture

---

# 📁 Project Structure

```text
Chicago-Crime-Analytics-Platform/
│
├── database/
│   └── chicago_crime_analytics.db
│
├── datasets/
│
├── cleaned_data/
│
├── feature_engineered_data/
│
├── graphs/
│
├── reports/
│
├── scripts/
│   ├── load_data.py
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   ├── load_to_sqlite.py
│   ├── exploratory_analysis.py
│   ├── statistical_analysis.py
│   └── sqlite_reporting.py
│
├── streamlit_app/
│   ├── app.py
│   ├── assets/
│   ├── components/
│   ├── pages/
│   └── utils/
│
├── utils/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# ⚙ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/YedukondaluCheeraboina/chicago-crime-analytics-platform.git
```

---

## 2️⃣ Navigate to the Project

```bash
cd chicago-crime-analytics-platform
```

---

## 3️⃣ Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶ Running the Application

## Execute the Complete ETL Pipeline

```bash
python main.py
```

This automatically performs:

- Data Loading
- Data Cleaning
- Feature Engineering
- SQLite Database Creation
- Exploratory Analysis
- Statistical Analysis
- Reporting Table Generation

---

## Launch the Streamlit Dashboard

```bash
streamlit run streamlit_app/app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

# 📸 Dashboard Preview

## 🏠 Dashboard

> Executive dashboard providing an overview of crime statistics, KPIs, yearly trends, and arrest analysis.

![Dashboard](streamlit_app/assets/screenshots/dashboard.png)

---

## 🚔 Crime Analysis

> Analyze crime patterns across categories, districts, communities, and time with interactive visualizations.

![Crime Analysis](streamlit_app/assets/screenshots/crime_analysis.png)

---

## 📈 Statistical Analysis

> Explore statistical insights including distributions, correlations, outlier detection, and hourly crime patterns.

![Statistical Analysis](streamlit_app/assets/screenshots/statistical_analysis.png)

---

## 🗄️ Database Reports

> Generate business-ready reports with export support for PDF, Excel, and CSV.

![Database Reports](streamlit_app/assets/screenshots/database_reports.png)

---

## ℹ️ Project Information

> View project architecture, technology stack, workflow, and developer information.

![Project Information](streamlit_app/assets/screenshots/project_information.png)

---

# 📤 Export Features

The platform supports exporting analytical reports in multiple formats for business reporting and offline analysis.

| Format | Supported |
|---------|-----------|
| 📄 CSV | ✅ |
| 📊 Excel (.xlsx) | ✅ |
| 📕 PDF Report | ✅ |

Available in:

- Crime Analysis
- Database Reports

---

# 💡 Business Insights

The platform provides valuable analytical insights, including:

- Crime trend analysis across multiple years
- Crime category distribution
- Arrest rate monitoring
- Community-wise crime analysis
- District-wise crime analysis
- Monthly and hourly crime patterns
- Executive KPI reporting
- Interactive business dashboards
- Statistical summaries
- Downloadable analytical reports

These insights help users identify crime patterns and support data-driven decision-making.

---

# 🚀 Future Enhancements

The project has been designed with scalability and modularity in mind.

Future improvements may include:

- 🤖 AI-based Crime Prediction
- 🧠 Machine Learning Models
- 🌍 Interactive GIS Crime Maps
- 🔴 Real-Time Crime Data Streaming
- 🔐 User Authentication & Role-Based Access
- 🌐 REST API Integration
- 📧 Automated Email Reports
- ☁️ Cloud Deployment (Azure / AWS)
- 🐳 Docker Containerization
- ⚙️ CI/CD Pipeline
- ✅ Unit & Integration Testing

---

# 🎯 Learning Outcomes

This project demonstrates practical experience in:

- Python Programming
- ETL Pipeline Development
- Data Cleaning & Preprocessing
- Feature Engineering
- SQLite Database Design
- SQL Querying
- Streamlit Application Development
- Interactive Dashboard Design
- Statistical Analysis
- Data Visualization
- Business Intelligence Reporting
- PDF, Excel & CSV Report Generation
- Modular Software Architecture
- Git & GitHub Workflow

---

# 🤝 Contributing

Contributions are welcome!

If you'd like to improve this project:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

Please ensure your code follows the existing project structure and coding standards.

---

# 👨‍💻 Author

## **Yedukondalu Cheeraboina**

**Software Developer | Python | SQLite | Streamlit | Data Analytics**

---

### 📫 Connect with Me

🚀 **Live Demo:**  
https://chicago-crime-analytics-platform.streamlit.app/

📂 **GitHub Repository:**  
https://github.com/YedukondaluCheeraboina/chicago-crime-analytics-platform

💼 **LinkedIn:**  
https://www.linkedin.com/in/yedukondalucheeraboina/
---

# 📄 License

This project is licensed under the **MIT License**.

See the **LICENSE** file for more details.

---

# ⭐ Support

If you found this project useful, please consider:

⭐ Starring the repository

🍴 Forking the project

🐞 Reporting issues

💡 Suggesting improvements

Your support helps improve the project and motivates future development.

---

<p align="center">

# 🚔 Chicago Crime Analytics Platform

### Transforming Crime Data into Actionable Business Intelligence

**Built with ❤️ using Python, SQLite, Streamlit, Plotly & SQLAlchemy**

**Version 2.0**

</p>