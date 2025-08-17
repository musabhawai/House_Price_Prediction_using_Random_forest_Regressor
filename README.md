# 🏡 House Price Prediction using Random Forest Regressor
## Pre-trained Model

The pre-trained Random Forest model (rf_model.pkl) is available for download from Google Drive:
(https://drive.google.com/file/d/1wksgXB-3yElvkpYaHt4--cLYK4irDgKF/view))

After downloading, place the file in the root directory of this repository before running the Streamlit app or prediction scripts.

## 📖 Project Overview
Developed a predictive model to estimate house prices in *King County, USA, using a dataset of **21,597 records and 19 features*.  
This project helps real estate agencies and investors *accurately forecast property prices*, optimize investment decisions, and identify high-value properties efficiently.

---

## 🛠 Key Responsibilities & Steps
- *🔍 Exploratory Data Analysis (EDA):*  
  Used *Pandas, NumPy, Matplotlib, and Seaborn* to understand feature distributions, identify outliers, and visualize geographical relationships (price vs latitude/longitude).  

- *⚙️ Feature Selection & Engineering:*  
  - Extracted important features using *Decision Tree Regressor* with hyperparameter tuning and *feature importance scores*, reducing 19 columns to 7 most predictive features.  
  - Applied *KMeans clustering* on latitude and longitude, determining *7 clusters* using the elbow method to capture location-based patterns.  
  - Performed *outlier removal* to improve model reliability and prevent skewed predictions.  

- *📈 Model Training & Evaluation:*  
  - Trained multiple regression models:  
    - *Random Forest Regressor:* Training 96%, Test 86%  
    - *Decision Tree & Bagging:* Training 91%, Test 85% (lower overfitting)  
    - *Linear Regression & Regularization (Ridge/Lasso):* ~65% (underfitting)  
    - *Polynomial Regression:* ~72%  
    - *Boosting with Decision Tree:* Training 96%, Test 84%  
  - Selected *Random Forest Regressor* as the final model for best stability and accuracy.  

- *🚀 Deployment:*  
  Deployed the trained *Random Forest model using Streamlit* to enable real-time house price predictions on new data.

---

## 🧰 Technologies Used
- *Languages & Libraries:* Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn  
- *Techniques:* Feature Importance, Hyperparameter Tuning, EDA, Outlier Removal, KMeans Clustering, Random Forest, Bagging, Boosting, Polynomial Regression  
- *Tools:* Jupyter Notebook, Streamlit
- Provided a *scalable, reusable model* that can integrate with real estate dashboards or websites for operational use.  
- Improved model reliability and accuracy by combining *feature engineering, outlier handling, and ensemble learning techniques*.
  
---

## 💡 Impact
- Enabled stakeholders to make *data-driven property investment decisions* by accurately predicting house prices.  
- Reduced manual evaluation time and enhanced pricing efficiency with an *automated AI-powered pipeline*.  
- Provided a *scalable, reusable model* for integration with real estate dashboards or websites.  
- Improved model reliability and accuracy via *feature engineering, outlier handling, and ensemble learning techniques*.
