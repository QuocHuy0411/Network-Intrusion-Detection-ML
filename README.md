# 🛡️ Network Intrusion Detection System (NIDS)

## � Table of Contents
- [📖 Project Introduction](#-project-introduction) - Line 4
- [📂 Project Structure](#-project-structure) - Line 34
- [🛠️ Installation Guide](#️-installation-guide) - Line 67
- [🚀 Usage Instructions](#-usage-instructions) - Line 100
- [📊 Summary of Results](#-summary-of-results) - Line 180
- [📋 Additional Notes](#-additional-notes) - Line 240

---

## �📖 Project Introduction

### Overview
This project implements a **Machine Learning-based Network Intrusion Detection System (NIDS)** designed to analyze network traffic flows and identify malicious activities in real-time. The system leverages advanced classification algorithms to detect various types of network attacks with high accuracy.

### Project Objectives
- **Network Traffic Analysis**: Analyze network flows to identify suspicious and malicious behavior patterns
- **Multi-class Classification**: Classify network traffic into 15+ categories including:
  - Benign (Normal Traffic)
  - DDoS (Distributed Denial of Service)
  - DoS (Denial of Service)
  - PortScan
  - Infiltration
  - Web Attacks
  - And more...
- **Real-time Alert Generation**: Deploy the best-performing model for real-time intrusion detection and alerting

### Dataset
- **Source**: CIC-IDS2017 from the Canadian Institute for Cybersecurity (CIC)
- **Multiple Daily Captures**: 
  - Monday-WorkingHours.pcap_ISCX.csv
  - Tuesday-WorkingHours.pcap_ISCX.csv
  - Wednesday-workingHours.pcap_ISCX.csv
  - Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv
  - Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv
  - Friday-WorkingHours-Morning.pcap_ISCX.csv
  - Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv
  - Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv

---

## 📂 Project Structure

```
Network-Intrusion-Detection-ML/
├── data/                                    # Raw and processed network traffic data
│   ├── Monday-WorkingHours.pcap_ISCX.csv
│   ├── Tuesday-WorkingHours.pcap_ISCX.csv
│   ├── Wednesday-workingHours.pcap_ISCX.csv
│   ├── Thursday-*.csv
│   └── Friday-*.csv
├── models/                                  # Trained ML models and preprocessing objects
│   ├── random_forest_model.pkl              # Deployed model
│   ├── scaler.pkl                           # Feature scaling object
│   └── label_encoder.pkl                    # Label encoding object
├── notebooks/                               # Jupyter notebooks for development
│   ├── 01_EDA_and_Preprocessing.ipynb       # Exploratory Data Analysis
│   ├── step2_preprocessing_eda.ipynb        # Data cleaning and optimization
│   ├── step3_balancing.ipynb                # Feature selection and SMOTE balancing
│   └── step4_5_modeling.ipynb               # Model training and comparison
├── src/                                     # Production deployment code
│   ├── ids_deploy.py                        # Real-time IDS deployment script
│   └── main.py                              # Main entry point
├── requirements.txt                         # Python dependencies
├── alerts.log                               # Generated alert logs (after deployment)
└── README.md                                # Project documentation
```

---

## 🛠️ Installation Guide

### Prerequisites
- **Python**: 3.8 or higher
- **pip**: Python package manager
- **Virtual Environment**: Recommended for dependency isolation

### Step-by-Step Installation

#### 1. Clone or Download the Repository
```bash
git clone https://github.com/QuocHuy0411/Network-Intrusion-Detection-ML.git
cd Network-Intrusion-Detection-ML
```

#### 2. Create a Virtual Environment (Recommended)
**On Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**On Linux/macOS:**
```bash
python -m venv venv
source venv/bin/activate
```

#### 3. Install Required Dependencies
```bash
pip install -r requirements.txt
```

### Required Dependencies (requirements.txt)
The project requires the following Python packages:

| Package | Purpose |
|---------|---------|
| **numpy** | Numerical computing and array operations |
| **pandas** | Data manipulation and analysis |
| **scikit-learn** | Machine learning algorithms and utilities |
| **joblib** | Model serialization and parallel computing |
| **jupyter** | Interactive notebook environment |
| **ipython** | Enhanced Python interactive shell |
| **colorama** | Cross-platform colored terminal output |
| **astunparse** | Python AST utilities |

**Full installation command:**
```bash
pip install -r requirements.txt
```

---

## 🚀 Usage Instructions

### Option 1: Data Exploration and Model Training (Notebook-based)

Follow the notebooks sequentially to understand the complete ML pipeline:

#### **Step 1: Exploratory Data Analysis (EDA)**
```bash
jupyter notebook notebooks/01_EDA_and_Preprocessing.ipynb
```
- Load and explore network traffic datasets
- Analyze feature distributions and patterns
- Identify class imbalances and missing values

#### **Step 2: Data Preprocessing**
```bash
jupyter notebook notebooks/step2_preprocessing_eda.ipynb
```
- Merge multiple dataset files
- Clean and normalize features
- Optimize memory usage for large datasets

#### **Step 3: Data Balancing & Feature Selection**
```bash
jupyter notebook notebooks/step3_balancing.ipynb
```
- Select the 18 most important features
- Apply SMOTE (Synthetic Minority Over-sampling Technique) for class balancing
- Prepare training and validation datasets

#### **Step 4-5: Model Training & Comparison**
```bash
jupyter notebook notebooks/step4_5_modeling.ipynb
```
- Train 5 different ML algorithms
- Compare model performance metrics
- Save the best model for deployment

### Option 2: Run Real-time Intrusion Detection

After training is complete and models are saved in the `models/` folder:

```bash
python src/ids_deploy.py
```

**What this does:**
- Loads the trained Random Forest model and preprocessing objects
- Simulates network flow data passing through the IDS
- Generates real-time alerts in Suricata format
- Outputs alerts to both console and `alerts.log` file
- Flags suspicious traffic with classification labels

**Expected Output:**
```
--- [IDS System] Starting up... ---
✅ Model and parameters loaded successfully!
[ALERT] 05/02/2026-10:30:00 - Suspicious traffic detected: DDoS. Destination Port: 80
[ALERT] 05/02/2026-10:30:15 - Suspicious traffic detected: PortScan. Destination Port: 22
```

---

## 📊 Summary of Results

### Model Comparison

The project evaluated 5 different Machine Learning algorithms on a held-out test set (20% of data):

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 83.2% | 0.84 | 0.83 | 0.81 |
| Naive Bayes | 63.2% | 0.70 | 0.63 | 0.60 |
| **Random Forest** | **95.4%** | **0.96** | **0.95** | **0.95** |
| KNN | 95.8% | 0.96 | 0.96 | 0.96 |
| SVM (Linear) | 80.3% | 0.81 | 0.80 | 0.79 |

### Graph
Graph : step2_preprocessing_eda.ipynb
Graph : step4_5_modeling.ipynb
### Key Findings

✅ **Model Selection - Random Forest**
- Selected as the production model due to excellent balance between:
  - High classification accuracy (95.4%)
  - Fast inference time (suitable for real-time detection)
  - Good generalization on unseen data
  - Efficient resource utilization

✅ **Data Balancing Success**
- SMOTE technique effectively addressed class imbalance
- Significant improvement in Recall for attack categories
- Better detection of rare but critical attack types

✅ **Feature Engineering**
- Reduced feature set from original to 18 most important features
- Maintained model performance while improving:
  - Training speed
  - Inference latency
  - Memory efficiency

### Performance Metrics Interpretation

- **Accuracy**: Overall correctness of predictions across all classes
- **Precision**: Accuracy of positive predictions (minimizes false alarms)
- **Recall**: Ability to identify actual attacks (minimizes missed attacks)
- **F1-Score**: Harmonic mean balancing Precision and Recall

### Limitations & Future Improvements

⚠️ **Current Limitations:**
- Model trained on CIC-IDS2017 dataset (2017 data)
- May not capture latest attack patterns
- Requires regular retraining with new data

🔮 **Proposed Improvements:**
- Integration with real network packet capture (PCAP)
- Deep Learning models (LSTM, Autoencoders) for better pattern recognition
- Ensemble methods combining multiple models
- Online learning capabilities for continuous adaptation
- Real-time visualization dashboard
- Parallel processing for high-throughput networks

---

## 📋 Additional Notes

### File Descriptions

| File | Purpose |
|------|---------|
| `src/ids_deploy.py` | Main deployment script for real-time IDS operation |
| `src/main.py` | Utility script and helper functions |
| `requirements.txt` | Python package dependencies |

### Troubleshooting

**Error: "Model file not found"**
- Ensure you have completed the training notebooks first
- Verify model files exist in the `models/` folder

**Error: "Module not found"**
- Reinstall dependencies: `pip install -r requirements.txt`
- Ensure virtual environment is activated

**Memory Issues with Large Datasets**
- Process data in batches (see `step2_preprocessing_eda.ipynb`)
- Use the optimized data format from preprocessing step
