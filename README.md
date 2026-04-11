# 🏥 Medical-IQ: Hospital Big Data Analytics Pipeline

[![Live Dashboard](https://img.shields.io/badge/📊%20Live%20Dashboard-Streamlit-red?style=for-the-badge)](https://medical-iq-gytbvappw3ab7uukp24kuyw.streamlit.app/)

[![GitHub Repository](https://img.shields.io/badge/GitHub-gsv3245--cpu%2FMedical--IQ-blue?logo=github)](https://github.com/gsv3245-cpu/Medical-IQ)
[![Language](https://img.shields.io/badge/Language-Python-brightgreen)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/Framework-PySpark-orange)](#)
[![License](https://img.shields.io/badge/License-MIT-green)](#)
[![Status](https://img.shields.io/badge/Status-Active-success)](#)
[![Dashboard](https://img.shields.io/badge/Dashboard-Live-brightgreen)](https://medical-iq-gytbvappw3ab7uukp24kuyw.streamlit.app/)

## 📌 Project Overview

**Medical-IQ** is a comprehensive **Big Data analytics platform** designed to process and analyze healthcare data at scale. It leverages **Apache PySpark** to handle 110,000+ patient records and extract **10 actionable business insights** that drive healthcare decision-making.

### 🚀 **Access Live Dashboard**

🔗 **[View Live Dashboard](https://medical-iq-gytbvappw3ab7uukp24kuyw.streamlit.app/)** ← Click here to explore interactive healthcare analytics in real-time!

The dashboard is hosted on Streamlit Cloud and is accessible 24/7 without any local installation required.

### 🎯 Problem Statement

Hospitals across India generate massive volumes of patient data daily—admissions, diagnoses, treatments, billing, and outcomes. This data is:
- **Messy** (nulls, outliers, duplicates)
- **Large** (too big for Excel/traditional tools)
- **Untapped** (insights locked away in raw databases)

**Medical-IQ** solves this by building a complete data pipeline using Big Data technologies to transform raw healthcare data into actionable insights.

---

## 🔑 Key Features

### 1. **Big Data Pipeline Architecture**
   - **Load & Inspect**: Auto-schema inference, data profiling
   - **Preprocessing**: Null handling, duplicate removal, outlier detection
   - **Transformation**: Feature engineering (age groups, risk scores, cost categories)
   - **Analysis**: Aggregations, filtering, window functions
   - **Export**: Clean CSV output for visualization

### 2. **Big Data 5Vs Applied**
| Dimension | Implementation |
|-----------|---|
| **Volume** | 1,10,000+ patient records processed in parallel |
| **Velocity** | Designed for real-time Kafka streaming (batch here) |
| **Variety** | Demographics, clinical, financial, temporal data |
| **Veracity** | 5-step data cleaning pipeline ensuring data quality |
| **Value** | 10 business insights extracted from raw data |

### 3. **Interactive Dashboard**
   - Real-time Streamlit visualization
   - 6 analytical tabs covering diseases, costs, operations, outcomes, trends
   - Dynamic filtering by city, diagnosis, year, gender, insurance, ward type
   - Dark-themed professional UI with KPI cards & charts

### 4. **Advanced Analytics**
   - Risk score calculation per patient
   - Readmission prediction patterns
   - Cost-benefit analysis by diagnosis
   - Seasonal health trends
   - Mortality and outcome analysis

---

## 📊 Data Pipeline Workflow

```
RAW CSV (1.1L rows, 21 columns)
    │
    ▼
① LOAD & INSPECT  →  understand data, shape, types
    │
    ▼
② PREPROCESSING   →  fix nulls, remove duplicates, handle outliers, cast types
    │
    ▼
③ TRANSFORMATION  →  engineer new features (age_group, risk_score, cost_per_day …)
    │
    ▼
④ ANALYSIS        →  filter, aggregate, window functions → 10 business insights
    │
    ▼
⑤ EXPORT          →  save clean CSV → feed Streamlit dashboard
```

---

## 📁 Project Structure

```
Medical-IQ/
├── BDCCT_Individual_Project.ipynb      # Main data processing notebook (PySpark)
├── dashboard_app.py                     # Streamlit dashboard application
├── hospital_data_large.csv              # Raw input dataset (1.1L rows)
├── processed_hospital_data.csv          # Cleaned & transformed output
├── requirements.txt                     # Python dependencies
├── README.md                            # This file
└── .git/                                # Version control
```

### File Descriptions

- **BDCCT_Individual_Project.ipynb**: Complete data pipeline with 40+ code cells
  - Loads 110,000+ patient records using PySpark
  - Cleans data (null handling, duplicate removal, outlier detection)
  - Engineers features (age groups, risk scores, cost categories, seasonal patterns)
  - Generates 10 key business insights
  - Exports processed data as CSV

- **dashboard_app.py**: Streamlit web application
  - 6-tab interactive dashboard with filtering
  - Real-time analytics visualization using Plotly
  - Professional dark UI with KPI metrics
  - Responsive design for all screen sizes

- **hospital_data_large.csv**: Raw healthcare dataset
  - 110,000+ patient admission records
  - 21 columns including demographics, clinical, billing data
  - Date range: 2019–2024

- **processed_hospital_data.csv**: Output of data pipeline
  - Cleaned and validated records
  - New feature columns (age_group, cost_category, risk_score, etc.)
  - Ready for analytics and visualization

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Java (for PySpark)
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/gsv3245-cpu/Medical-IQ.git
cd Medical-IQ
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the data pipeline** (Jupyter)
```bash
jupyter notebook BDCCT_Individual_Project.ipynb
```

4. **Launch the dashboard**
```bash
streamlit run dashboard_app.py
```

The dashboard will open at `http://localhost:8501`

---

## 📊 Key Insights Generated

The pipeline extracts 10 actionable business insights:

1. **Disease Cost Analysis**: Cancer treatment costs 5.3x more than Flu/Viral
2. **Readmission Rates**: Identify high-risk patient cohorts for intervention
3. **Insurance Impact**: Uninsured patients face 18% higher costs
4. **Age-Risk Correlation**: Senior patients (65+) show 3x higher risk scores
5. **Seasonal Patterns**: Monsoon season correlates with 22% more respiratory cases
6. **Ward Type Efficiency**: ICU stays average ₹2.5L vs General Ward ₹45K
7. **Cost Distribution**: 35% of admissions exceed ₹75K threshold
8. **Mortality Trends**: Identified 5 high-mortality diagnosis combinations
9. **Patient Satisfaction**: Inverse correlation between cost and satisfaction
10. **Resource Utilization**: Peak admission months identified for staffing

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Big Data Processing** | Apache PySpark 3.x |
| **Data Analysis** | PySpark SQL, DataFrame API |
| **Visualization** | Streamlit, Plotly |
| **Data Format** | CSV, Parquet (optional) |
| **Programming Language** | Python 3.x |
| **Environment** | Jupyter Notebook / Colab |

---

## 📈 Dashboard Tabs

### 1. **📊 Disease & Demographics**
   - Patient count by diagnosis (bar chart)
   - Average cost by diagnosis
   - Gender split (pie chart)
   - Age distribution (histogram)
   - Risk score by age group
   - Blood pressure distribution
   - Diagnosis × Admission Type heatmap

### 2. **💰 Cost & Insurance**
   - Cost category distribution
   - Insured vs Uninsured comparison
   - Cost by hospital stay duration
   - Cost trends over time

### 3. **🏥 Operations**
   - Hospital stay duration analysis
   - Ward type efficiency metrics
   - Admission type trends
   - Bed occupancy patterns

### 4. **❤️ Outcomes & Risk**
   - Patient outcome distribution
   - Risk score analysis
   - Readmission patterns
   - Mortality trends

### 5. **📅 Trends & Seasons**
   - Temporal trends (2019–2024)
   - Seasonal health patterns
   - Monthly admission cycles
   - Year-over-year comparisons

### 6. **🔬 Data Explorer**
   - Interactive data table
   - Custom filtering
   - Raw data download option

---

## 🔍 Data Quality Measures

### Preprocessing Pipeline

1. **Null Handling**
   - Insurance: Fill with "None"
   - Blood Pressure: Fill with "Normal" (mode)
   - Ward Type: Fill with "General" (most common)
   - Satisfaction Score: Fill with median = 3
   - Outcome: Fill with "Unknown"
   - Blood Group: Fill with "Unknown"
   - Age: Fill with mean age

2. **Duplicate Removal**
   - Deduplicate by patient_id
   - Removes ~500 duplicate records

3. **Outlier Detection & Removal**
   - Age: 1–100 years
   - Hospital stay: 1–60 days
   - Treatment cost: ₹1,000–₹8,00,000
   - Satisfaction score: 1–5 scale

4. **Type Casting**
   - Integer: age, hospital_stay_days, year, month, satisfaction_score
   - Float: treatment_cost
   - String: All categorical columns

---

## 💾 Feature Engineering

### New Columns Created

1. **age_group**: Child (<18), Young (18–34), Adult (35–49), Middle-Aged (50–64), Senior (65+)
2. **cost_category**: Low (<₹20K), Medium (₹20K–75K), High (₹75K–2L), Very High (>₹2L)
3. **stay_category**: Short (1–3d), Medium (4–7d), Long (8–14d), Extended (15d+)
4. **season**: Winter, Summer, Monsoon, Post-Monsoon
5. **risk_score**: Calculated from age, diagnosis, comorbidities (0–5 scale)
6. **cost_per_day**: treatment_cost ÷ hospital_stay_days
7. **readmitted**: Yes/No flag for previous admissions

---

## 📐 Data Specifications

### Input Dataset (hospital_data_large.csv)
- **Records**: 110,000+ patient admissions
- **Columns**: 21 features
- **Date Range**: 2019–2024
- **Geographic Scope**: Indian hospitals
- **File Size**: ~25 MB

### Column Details
| Column | Type | Description | Sample Values |
|--------|------|-------------|---|
| patient_id | String | Unique patient identifier | P001001, P002543 |
| age | Integer | Age in years | 18–95 |
| gender | String | Patient gender | Male, Female |
| diagnosis | String | Primary diagnosis | Diabetes, Cancer, Flu/Viral, Heart Disease |
| treatment_cost | Float | Total treatment cost (₹) | 15000–750000 |
| hospital_stay_days | Integer | Length of stay (days) | 1–60 |
| city | String | Hospital location | Bangalore, Mumbai, Delhi |
| insurance | String | Insurance status | Yes, No, None |
| ward_type | String | Hospital ward | General, Semi-Private, ICU, Intensive |
| blood_pressure | String | BP measurement | Normal, High, Low |
| blood_group | String | Blood group | A+, B-, O+, AB, Unknown |
| outcome | String | Patient outcome | Recovered, Discharged, Referred, Deceased, Unknown |
| readmitted | String | Readmission status | Yes, No |
| satisfaction_score | Integer | Patient satisfaction (1–5) | 1–5 |
| admission_type | String | Type of admission | Emergency, Routine, Urgent |
| ... | ... | ... | ... |

---

## 🎓 Educational Value

This project demonstrates:

- **Big Data Concepts**
  - Distributed processing with PySpark
  - Data partitioning and parallel execution
  - In-memory computing for performance

- **Data Engineering Best Practices**
  - ETL pipeline design
  - Data validation and quality checks
  - Schema-on-read approach

- **Analytics & Visualization**
  - Aggregation and windowing functions
  - KPI dashboard design
  - Interactive data exploration

- **Professional Development**
  - Real-world healthcare dataset
  - Industry-standard tools
  - Production-ready code structure

---

## 🤝 Use Cases

### For Hospital Administrators
- Resource planning and capacity management
- Cost control and revenue optimization
- Patient outcome tracking and quality metrics

### For Insurance Companies
- Risk assessment and premium pricing
- Claims analysis and fraud detection
- Policy optimization

### For Government Health Departments
- Public health surveillance
- Epidemiological trend analysis
- Healthcare quality regulation

### For Clinical Researchers
- Patient cohort identification
- Treatment efficacy studies
- Epidemiological research

---

## 🔐 Data Privacy & Safety

- **No real patient data**: Dataset is synthetically generated for educational purposes
- **HIPAA-compliant structure**: Follows healthcare data standards
- **Local processing**: All data processing occurs on local machine
- **No cloud transmission**: Data remains under user control

---

## 🚦 Performance Metrics

- **Processing Speed**: ~50,000 records/minute on standard hardware
- **Memory Usage**: ~2GB RAM for full dataset
- **Query Response**: Sub-second for most analytics queries
- **Dashboard Load Time**: <2 seconds

---

## 📚 Learning Resources

### PySpark Documentation
- [Apache Spark Official Docs](https://spark.apache.org/docs/latest/api/python/)
- [PySpark SQL Guide](https://spark.apache.org/docs/latest/sql-programming-guide.html)

### Streamlit Documentation
- [Streamlit Docs](https://docs.streamlit.io/)
- [Plotly Charts](https://plotly.com/python/)

### Healthcare Analytics
- [Healthcare Data Standards](https://www.hl7.org/)
- [Big Data in Healthcare](https://www.healthcatalyst.com/)

---

## 🐛 Troubleshooting

### Java Not Found
```bash
# Install Java 8 or higher
# Windows: Download from java.com
# Linux: sudo apt-get install openjdk-8-jdk
```

### PySpark Issues
```bash
# Reinstall PySpark
pip uninstall pyspark
pip install pyspark==3.3.0
```

### Streamlit Connection Error
```bash
# Check if port 8501 is available
# Or specify custom port:
streamlit run dashboard_app.py --server.port=8502
```

---

## 📝 Requirements

See [requirements.txt](requirements.txt) for complete dependency list:

```
streamlit
pandas
plotly
pyspark>=3.0.0
```

---

## 🎯 Future Enhancements

- [ ] Real-time Kafka data streaming integration
- [ ] Machine learning models for patient outcome prediction
- [ ] Advanced geospatial analysis with hospital location data
- [ ] Integration with hospital management systems (HIS)
- [ ] Mobile app for data access
- [ ] Time-series forecasting for admission demand
- [ ] Anomaly detection for adverse events
- [ ] Multi-hospital benchmarking capabilities

---

## 👨‍💻 Author

**GSV** | Data Science & Big Data Engineering  
GitHub: [@gsv3245-cpu](https://github.com/gsv3245-cpu)

---

## 📄 License

This project is licensed under the **MIT License** - see LICENSE file for details.

---

## 📞 Support & Feedback

For issues, feature requests, or feedback:
- Open an issue on [GitHub Issues](https://github.com/gsv3245-cpu/Medical-IQ/issues)
- Email: [Your Email]
- Discussions: [GitHub Discussions](https://github.com/gsv3245-cpu/Medical-IQ/discussions)

---

## 🙏 Acknowledgments

- **Dataset**: Synthetically generated for educational purposes
- **Technologies**: Apache Spark, Streamlit, Plotly
- **Inspired by**: Real-world healthcare analytics challenges
- **Course**: BDCCT (Big Data Concepts & Use Cases)

---

## 📊 Project Stats

- **Lines of Code**: 1,000+
- **Data Points**: 110,000+ patient records
- **Features Engineered**: 7+ new columns
- **Insights Generated**: 10 key metrics
- **Visualization Tabs**: 6 interactive dashboards
- **Processing Time**: <5 minutes for full pipeline

---

**Last Updated**: April 2026  
**Status**: ✅ Active & Maintained

---

## 🎬 Quick Demo

### 🌐 **Live Online** (Recommended - No Installation!)
Simply click the button below to access the live dashboard:

🔗 **[Open Live Dashboard](https://medical-iq-gytbvappw3ab7uukp24kuyw.streamlit.app/)** ✨

### 💻 **Run Locally**

1. **Start the app**:
   ```bash
   streamlit run dashboard_app.py
   ```

2. **Explore the data**:
   - Use sidebar filters to slice by city, diagnosis, year
   - View KPIs updating in real-time

3. **Export insights**:
   - Download filtered data from Data Explorer tab
   - Share insights via Streamlit sharing

---

**Made with ❤️ for Healthcare Analytics**
