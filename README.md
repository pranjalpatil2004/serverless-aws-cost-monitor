# Serverless AWS Cost Monitoring & Smart Alert System

## 📌 Project Overview
This project implements a fully serverless cost monitoring and alert system using AWS services.

## 🏗️ Architecture
EventBridge (Scheduler)  
→ AWS Lambda (Monitoring Logic)  
→ Amazon CloudWatch (Metrics Source)  
→ Amazon SNS (Email Alerts)

## ⚙️ Services Used
- AWS Lambda
- Amazon CloudWatch
- Amazon SNS
- Amazon EventBridge
- AWS IAM

## 🚀 Features
- Automated 5-minute scheduled monitoring
- CloudWatch metric analysis
- Conditional alerting via SNS
- Free-tier optimized design

## 🔐 Security
- IAM role-based access control
- No root account usage

## 🧠 Interview Explanation
The system uses EventBridge to trigger Lambda on a fixed schedule. The Lambda function fetches CloudWatch metrics and conditionally sends SNS alerts when usage exceeds defined thresholds.

## 📂 Files
- lambda_function.py → Main monitoring logic
