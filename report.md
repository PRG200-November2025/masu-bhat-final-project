# NEPSE Stock Watchlist and Email Alert System

## Python and Streamlit Based Web Application

---

## 1. Introduction

The rapid growth of online trading platforms has increased the need for tools that help investors monitor stock prices efficiently. In Nepal, most stock market tracking tools are either paid or lack automation features such as alerts. Additionally, NEPSE (Nepal Stock Exchange) does not provide a free official public API, making it difficult for beginners to build real-world stock-related applications.

This project, titled **“NEPSE Stock Watchlist and Email Alert System using Python and Streamlit”**, aims to solve this problem by providing a simple, beginner-friendly web application that allows users to track selected NEPSE-listed stocks and receive automatic email notifications when a target price is reached. The system is developed entirely using Python and open-source libraries and runs as a complete port-based web application.

---

## 2. Problem Statement

Investors and students in Nepal often face challenges in tracking stock prices continuously. Manually checking prices is time-consuming and inefficient. Furthermore, most available stock alert systems depend on paid APIs or complex platforms that are not suitable for beginners.

Therefore, there is a need for a simple, automated, and educational stock monitoring system that:

* Allows users to maintain a stock watchlist
* Monitors live market prices
* Notifies users automatically when target prices are reached
* Can be built and understood using basic Python concepts

---

## 3. Objectives of the Project

* Design and implement a complete Python application
* Use Streamlit for building a web-based user interface
* Fetch and process live NEPSE stock market data
* Allow users to manage a stock watchlist
* Implement automated email notifications using SMTP
* Deploy the application online for demonstration

---

## 4. Scope of the Project

The scope of this project includes:

* Adding and removing NEPSE-listed stocks from a watchlist
* Setting target prices for each stock
* Fetching live market prices from a publicly accessible data source
* Sending a one-time email alert when the target price is reached
* Displaying stock status through a Streamlit web interface

This project is developed strictly for **academic and learning purposes**.

---

## 5. Literature Review

Several beginner-level Python projects related to stock tracking and alerts were reviewed. Most rely on international APIs such as Yahoo Finance or Alpha Vantage, which do not support NEPSE data. Other projects demonstrated CRUD operations and email notifications but lacked real-time Nepali stock data integration.

This project improves upon existing work by:

* Using Nepali stock market data
* Integrating live price comparison with alerts
* Providing a Streamlit-based UI
* Maintaining a persistent watchlist

---

## 6. System Design and Architecture

### 6A. Pseudocode

```
START
LOAD watchlist from JSON file
FETCH live stock data
FOR each stock in watchlist:
    IF current price >= target AND alert not sent:
        SEND email alert
        MARK alert as sent
DISPLAY watchlist
ALLOW user to add/delete stocks
END
```

### 6B. Flowchart Description

1. Start application
2. Load watchlist
3. Fetch live stock prices
4. Compare prices with targets
5. Send email alert if condition met
6. Update watchlist
7. Display data on Streamlit UI

---

## 7. Implementation Details

### 7.1 Technologies Used

* Python 3
* Streamlit
* Requests
* SMTP (smtplib)
* JSON

### 7.2 Core Functionalities

* Live stock price fetching
* Watchlist management
* Email notification system
* Interactive web interface

---

## 8. Testing and Results

The application was tested with multiple NEPSE stock symbols. The watchlist add/delete features worked correctly, live prices were fetched successfully, and email alerts were triggered accurately without duplication.

---

## 9. Challenges Faced

* No official NEPSE API
* Gmail SMTP authentication requirements
* Handling live data reliability

---

## 10. Learning Outcomes

* Understanding Streamlit framework
* Building interactive Python web apps
* Working with APIs and JSON data
* Implementing secure email notifications

---

## 11. Conclusion

The NEPSE Stock Watchlist and Email Alert System successfully demonstrates a real-world Python application using Streamlit. The project fulfills all academic requirements and provides a strong foundation for future enhancements.

---

## 12. Future Enhancements

* Database integration
* User authentication
* Background schedulers
* Mobile notifications

---

## 13. References

* Python Official Documentation
* Streamlit Documentation
* Nepali Paisa Live Market
* Google SMTP Documentation
