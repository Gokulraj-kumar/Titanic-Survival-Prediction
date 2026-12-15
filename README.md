 Titanic Survival Prediction | Machine Learning

  An end-to-end Machine Learning classification project that predicts whether a passenger survived the Titanic disaster based on passenger information and demographic features.

 **Live Application:** [Try the Titanic Survival Prediction App](https://titanic-survival-prediction-zacusp9myypzxpaqnaimyi.streamlit.app/)


##  Project Overview

The Titanic Survival Prediction project uses Machine Learning classification algorithms to predict passenger survival based on historical passenger data.

The main objective is to understand how different passenger characteristics, such as gender, age, passenger class, fare, and family size, influenced survival probability.

The project follows a complete Machine Learning workflow, starting from data preprocessing and exploratory data analysis to model training, evaluation, hyperparameter tuning, and deployment using Streamlit.

##  Project Objectives

- Analyze passenger data to identify survival patterns.
- Perform data cleaning and preprocessing.
- Explore relationships between passenger features and survival.
- Build and compare Machine Learning classification models.
- Improve model performance through hyperparameter tuning.
- Deploy the trained model as an interactive web application.

##  Technologies & Tools

| Category | Technologies |


| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Web Application | Streamlit |
| Development Environment | Jupyter Notebook, VS Code |
| Deployment | Streamlit Community Cloud |

##  Project Workflow

### 1. Data Preprocessing
- Handled missing values in the dataset.
- Removed or transformed unnecessary features.
- Encoded categorical variables.
- Prepared data for Machine Learning algorithms.

###  Exploratory Data Analysis (EDA)

Performed exploratory analysis to understand the relationship between passenger characteristics and survival.

Key features analyzed:
- Gender
- Age
- Passenger Class (Pclass)
- Fare
- Embarked Location
- Family Size

###  Feature Engineering

Created additional features to improve the model's ability to identify survival patterns.

- **FamilySize:** Combined the number of siblings/spouses and parents/children aboard.
- **IsAlone:** Identified passengers travelling alone.
- **Title:** Extracted passenger titles from their names.

###  Model Building

Implemented and evaluated the following classification algorithms:

- Logistic Regression
- Random Forest Classifier

###  Model Evaluation & Hyperparameter Tuning

Evaluated model performance using:

- Accuracy Score
- Precision
- Recall
- F1-Score
- Confusion Matrix
- ROC-AUC Curve

Applied hyperparameter tuning to improve model performance.

##  Model Performance

The selected model achieved approximately **82% accuracy** on the test dataset.

The model was also evaluated using precision, recall, F1-score, confusion matrix, and ROC-AUC to understand its classification performance.

##  Key Insights

The exploratory data analysis revealed several important survival patterns:

- Female passengers had higher survival rates than male passengers.
- Passengers travelling in higher passenger classes generally had better survival chances.
- Family size influenced survival patterns.
- Passenger age and fare also provided useful information for survival prediction.

##  Live Application

The trained Machine Learning model is deployed using Streamlit.

Users can enter passenger information and receive a survival prediction through an interactive web interface.

**Try the application here:**

👉 https://titanic-survival-prediction-zacusp9myypzxpaqnaimyi.streamlit.app/

### Input Features

The application uses passenger information such as:

- Passenger Class
- Gender
- Age
- Fare
- Family Size

The application processes the input and generates a prediction using the trained Machine Learning model.


##  How to Run Locally

### 1. Clone the Repository

bash

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate to the Project Directory

bash

cd Titanic-Survival-Prediction


### 3. Install Dependencies

bash
pip install -r requirements.txt


### 4. Run the Streamlit Application

bash
streamlit run app.py


The application will open in your local browser.

##  What I Learned

Through this project, I gained practical experience in:

- Data preprocessing and exploratory data analysis.
- Feature engineering and categorical encoding.
- Building classification models using Scikit-learn.
- Model evaluation and performance comparison.
- Hyperparameter tuning.
- Saving and loading trained ML models using Joblib.
- Deploying Machine Learning applications using Streamlit.

##  Future Improvements

- Experiment with additional classification algorithms.
- Improve model performance through advanced feature engineering.
- Enhance the user interface.
- Implement model explainability using SHAP.
- Explore advanced deployment approaches using FastAPI.


B.E. Computer Science and Engineering

Interested in Machine Learning, Artificial Intelligence, and Data Science.

---
⭐ If you find this project useful, feel free to star the repository!
