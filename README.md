# Stock Price Prediction Web App

This project predicts the closing price of a stock using Machine Learning.

The model is trained using Linear Regression and deployed using Flask with a simple HTML and CSS interface.

## Features

- Predict stock closing price
- Input Open, High, Low, and Volume
- Visual graph of prediction
- Simple web interface

## Technologies Used

Python  
Flask  
Scikit-learn  
Pandas  
NumPy  
HTML  
CSS

## Project Structure

stock-price-predictor
│
├── app.py
├── model_training.py
├── stock_model.pkl
│
├── data
│     └── M:\me\stock_predictor\EW-MAX.csv
│
├── templates
│     └── index.html
│
└── static
      └── style.css

## How to Run

1 Clone the repository

git clone https://github.com/yourusername/stock-price-predictor

2 Install required libraries

pip install -r requirements.txt

3 Run the Flask app

python app.py

4 Open browser

http://127.0.0.1:5000

## Output

The user enters stock data and the model predicts the closing price.

## Author

Suyog Vyas  
Computer Science Engineering Student