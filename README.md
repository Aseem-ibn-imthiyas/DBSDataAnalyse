# 📚 DBS Data Analyse

> A Python-based book publication data analysis system featuring data cleaning, preprocessing, analysis, visualization, object-oriented design patterns, and automated testing.

---

## 📌 About The Project

**DBSDataAnalyse** is a Python data analysis project developed to analyze a book publication dataset.

The project processes raw CSV data, cleans and preprocesses important fields, and provides multiple analytical views through a command-line interface (CLI).

The system analyzes information such as:

- Publication trends
- Top authors
- Language distribution
- Publishers
- Missing ISBN information
- Books published by year and language
- Publisher language diversity
- Average books published over time
- Language trends

The project also demonstrates **Object-Oriented Programming (OOP)** concepts and software design patterns such as:

- Abstract Base Classes
- Interfaces
- Factory Pattern
- Separation of data loading, preprocessing, and analysis

Automated tests are included using **pytest** to verify important data-processing and analysis functionality.

---

## ✨ Features

### 🧹 Data Cleaning

The project automatically cleans the raw CSV dataset.

The cleaning process includes:

- Removing unnecessary whitespace
- Replacing empty values
- Handling missing values
- Creating a cleaned CSV dataset

The cleaned dataset is saved as:

```text
DBS_cleaned.csv