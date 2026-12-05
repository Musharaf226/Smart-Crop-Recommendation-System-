🌱 Smart Crop Recommendation System

📌 Project Overview

The Smart Crop Recommendation System is a Machine Learning-based web application that helps users identify a suitable crop based on soil nutrients and weather conditions.

The system takes seven inputs and predicts the recommended crop using a trained Random Forest Classifier.

🎯 Project Objective

The main objective is to provide crop suggestions based on soil and environmental conditions using Machine Learning.

⚙️ Technologies Used

- Programming Language: Python
- Frontend: HTML, CSS
- Backend: Flask
- Machine Learning: Scikit-learn
- Libraries: Pandas, NumPy
- Model: Random Forest Classifier
- Data Storage: CSV Dataset, Pickle Files

📊 Input Parameters

The application takes the following seven inputs:

Parameter| Description
Nitrogen (N)| Nitrogen content in soil
Phosphorus (P)| Phosphorus content in soil
Potassium (K)| Potassium content in soil
Temperature| Environmental temperature
Humidity| Moisture in the air
pH| Soil acidity or alkalinity
Rainfall| Amount of rainfall

🤖 Machine Learning Algorithm

Random Forest Classifier

Random Forest is used to learn patterns from the crop dataset and predict a suitable crop based on the given input values.

The model achieved 99.55% accuracy on the test dataset used during training.

🔄 Project Workflow

1. Load the crop recommendation dataset.
2. Preprocess the input data.
3. Split the dataset into training and testing data.
4. Apply MinMaxScaler and StandardScaler.
5. Train the Random Forest Classifier.
6. Evaluate the model.
7. Save the trained model and scalers.
8. Connect the model with the Flask web application.
9. Accept user inputs and display the predicted crop.

📁 Project Structure

Smart_Crop_Recommendation/
│
├── dataset/
│   └── Crop_recommendation.csv
│
├── templates/
│   └── index.html
│
├── app.py
├── train_model.py
├── model.pkl
├── minmaxscaler.pkl
├── standscaler.pkl
├── requirements_new.txt
├── run.bat
└── README.md

🚀 Installation and Execution

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the Project Folder

cd Smart_Crop_Recommendation

3. Create a Virtual Environment

python -m venv venv

4. Activate the Virtual Environment

Windows:

venv\Scripts\activate

5. Install Required Libraries

pip install -r requirements_new.txt

6. Run the Application

python app.py

7. Open in Browser

http://127.0.0.1:5000

Enter the required soil and weather details and click the Predict button to get the recommended crop.

Alternatively, Windows users can start the application using "run.bat".

📈 Expected Output

The application displays a recommended crop based on the values entered by the user.

Example: If the input conditions match the patterns learned for rice, the system may display:

"Rice is the best crop to be cultivated right there"

🌟 Key Features

- Machine Learning-based crop prediction.
- Seven soil and weather input parameters.
- Random Forest classification.
- Flask-based web application.
- Simple and user-friendly interface.
- Reusable trained model and preprocessing files.

🔮 Future Enhancements

- Add real-time weather information.
- Provide fertilizer recommendations.
- Include soil analysis reports.
- Improve recommendations using regional agricultural data.
- Deploy the application online.

⚠️ Disclaimer

This project provides data-based crop suggestions for educational purposes. Actual crop selection should also consider local soil conditions, climate, irrigation, season and agricultural expert advice.

👨‍💻 Author

Shaik Musharaf

B.Tech Student | Python | SQL | Machine Learning | Data Analytics

---

⭐ If you find this project useful, consider giving this repository a star!
