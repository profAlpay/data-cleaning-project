# Data Cleaning Project 🧹📊

A comprehensive data cleaning and wrangling project using Python Pandas, developed for Data Science coursework.

## 📋 Project Overview

This project demonstrates professional data cleaning techniques on a student enrollment dataset. It showcases the complete data wrangling pipeline from raw data to analysis-ready format.

## 🎯 Project Objectives

- Identify and remove duplicate records
- Standardize text data formats
- Handle missing values using statistical methods
- Convert data types for proper analysis
- Validate cleaned data quality

## 🗂️ Project Structure
```
data_cleaning_project/
│
├── data/
│   ├── students.csv              # Raw input data
│   └── students_cleaned.csv      # Cleaned output data
│
├── main.py                       # Main data cleaning script
├── README.md                     # Project documentation
└── .gitignore                    # Git ignore file
```

## 🛠️ Data Cleaning Pipeline

### 1. **Duplicate Handling**
- Identifies and removes duplicate rows
- Result: 1 duplicate record removed (6 → 5 rows)

### 2. **Standardization**
- Converts 'Major' column to consistent lowercase format
- Removes leading/trailing whitespace
- Example: `'CS'` → `'cs'`, `'Physics'` → `'physics'`

### 3. **Missing Data Imputation**
- Fills missing values in 'Course_Grade' using **Median**
- Calculated Median: **90.25**
- Method: More robust than mean for handling outliers

### 4. **Data Type Casting**
- Converts 'Date_Enrolled' from string (object) to **datetime64**
- Handles mixed date formats (YYYY-MM-DD and YYYY/MM/DD)

### 5. **Final Validation**
- Calculates final mean of cleaned 'Course_Grade' column
- **Final Mean: 88.35**

## 📊 Results Summary

| Metric | Value |
|--------|-------|
| Original Rows | 6 |
| Cleaned Rows | 5 |
| Duplicates Removed | 1 |
| Missing Values Imputed | 1 |
| Median Used for Imputation | 90.25 |
| **Final Course Grade Mean** | **88.35** |

## 🚀 Installation & Usage

### Prerequisites
```bash
pip install pandas numpy
```

Or install from requirements file:
```bash
pip install -r requirements.txt
```

### Running the Script
```bash
python main.py
```

### Expected Output

The script will:
1. Load raw data from `data/students.csv`
2. Execute all 5 cleaning steps with detailed logging
3. Save cleaned data to `data/students_cleaned.csv`
4. Display comprehensive statistics and results

## 📦 Dependencies

- **pandas** >= 1.3.0
- **numpy** >= 1.21.0

## 🎓 Educational Context

This project was developed as part of a Data Science course to demonstrate:
- Data Wrangling principles
- Pandas DataFrame manipulation
- Statistical data imputation techniques
- Professional data cleaning workflows

## 📈 Dataset Information

**Original Dataset Columns:**
- `Student_ID`: Unique student identifier
- `Name`: Student full name
- `Course_Grade`: Numerical grade (contains missing values)
- `Major`: Student's major (mixed case formats)
- `Enrollment_Status`: Current enrollment status
- `Date_Enrolled`: Enrollment date (mixed formats)

## 🔍 Key Learning Outcomes

- ✅ Handling duplicate data in real-world datasets
- ✅ String standardization and cleaning techniques
- ✅ Statistical imputation strategies (Median vs Mean)
- ✅ DateTime conversion and format handling
- ✅ Data validation and quality checks

## 👨‍💻 Developer

- **Name**: Alpay 

- **Date**: November 2025

## 📝 License

This project is developed for educational purposes.

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for any improvements.

## 📧 Contact

For questions or feedback, please open an issue in this repository.

---

⭐ If you found this project helpful, please give it a star!