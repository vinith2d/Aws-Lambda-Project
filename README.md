# AWS Serverless Contact Portal

This project demonstrates how to build a **serverless web application** using **AWS Lambda**, **API Gateway (REST API)**, and **DynamoDB**. Users can submit contact information through a web form, and the data is securely stored in a DynamoDB table. The frontend includes a responsive and neon-styled HTML form.

---

## Project Overview

The AWS Contact Portal is a serverless application consisting of the following components:

- **API Gateway (REST API):** Handles HTTP requests from the client-side web form.  
- **AWS Lambda:** Processes form data and stores it in DynamoDB.  
- **DynamoDB:** NoSQL database for storing user submissions.  
- **HTML & CSS:** Frontend interface for users to submit contact information.

---

## Set Up GitHub Repository

1. Sign in to GitHub.  
2. Click **"+" → New repository**.  
3. Name your repository (e.g., `aws-contact-portal`) and add a description.  
4. Choose **public** or **private**.  
5. Initialize with a **README**.  
6. Click **Create repository**.  

**Upload project files:**  

- `contactus.html`  
- `success.html`  
- `lambda_function.py`  
- Optional: `.gitignore` for Python projects

---

## Create a DynamoDB Table

1. Log in to AWS Management Console.  
2. Navigate to **DynamoDB → Create table**.  
3. Configure the table:  
   - **Table Name:** `aws_contact_table`  
   - **Primary Key:** `email` (String)  
4. Keep default settings or configure read/write capacity as needed.  
5. Click **Create table**.

---

## Create an AWS Lambda Function

1. Go to **AWS Lambda → Create function**.  
2. Choose **Author from scratch**.  
3. Configure:  
   - **Function name:** `ContactFormLambda`  
   - **Runtime:** Python 3.x  
4. Click **Create function**.  
5. Upload `lambda_function.py` or copy-paste it in the inline editor.  
6. Add **DynamoDB full access** permissions to the Lambda execution role.  
7. Set **timeout** to 10–15 seconds if needed.

---

## Configure API Gateway (REST API)

1. Navigate to **API Gateway → Create API → REST API**.  
2. Name your API (e.g., `ContactPortalAPI`).  
3. Create a **new resource** `/contact`.  
4. Add a **POST method** and link it to your Lambda function.  
5. Deploy the API to a stage (e.g., `dev`).  
6. Note the **Invoke URL** to use in your HTML form.  

**Example form action:**
```html
<form method="POST" action="https://<api-id>.execute-api.<region>.amazonaws.com/dev/contact">

# AWS Contact Portal

## Testing the Contact Portal
1. Open `contactus.html` in a browser.  
2. Fill out the form and submit.  
3. The Lambda function receives the POST request, stores data in DynamoDB, and returns `success.html`.  
4. Verify that the data is correctly stored in DynamoDB.  

## Project Features
- **Serverless Architecture:** Fully managed infrastructure with no servers to maintain.  
- **Responsive Web Form:** Modern neon-styled design.  
- **DynamoDB Integration:** Efficient, scalable, and durable storage.  
- **Python Lambda Function:** Handles GET and POST requests with error handling.  

## Future Enhancements
- Add email notifications on new submissions.  
- Implement client-side and server-side form validation.  
- Add authentication to restrict access to the submission dashboard.  

## References
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)  
- [AWS API Gateway (REST API) Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)  
- [AWS DynamoDB Documentation](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Welcome.html)


