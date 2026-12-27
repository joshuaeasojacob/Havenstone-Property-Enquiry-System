# Havenstone Property Enquiry System

## 1. Project Overview

The Havenstone Property Enquiry System is a web application developed using Python and Flask. It is designed to provide visitors with a simple platform to explore property listings and submit enquiries regarding their property requirements.

## 2. Project Motivation

Havenstone Properties is my own real estate business initiative. I selected this project to connect my business interests with the technical knowledge and practical programming skills I am developing through my course.

The idea is to demonstrate how a simple web application can support property enquiries, customer interactions and property-related services.

## 3. Technologies Used

- Python
- Flask
- HTML
- CSS

## 4. Project Features

- Homepage introducing Havenstone Properties.
- Property listings page displaying sample property opportunities.
- Property enquiry form for collecting customer details.
- GET and POST request handling using Flask.
- Basic form validation.
- Personalised enquiry submission confirmation page.
- Navigation between different pages.

## 5. Project Structure

```text
JOSHUAEASOJACOB_Flask_Project/
│
├── app.py
├── requirements.txt
│
├── templates/
│   ├── index.html
│   ├── enquiry.html
│   ├── properties.html
│   └── result.html
│
├── static/
│   └── style.css
│
└── venv/
```

## 6. Installation and Execution

### Step 1: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 2: Activate the virtual environment

```bash
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
python app.py
```

### Step 5: Open the application

Visit the following address in your web browser:

http://127.0.0.1:5000

## 7. Application Routes

| Route | Description |
|---|---|
| `/` | Homepage |
| `/properties` | Property listings |
| `/enquiry` | Property enquiry form and submission |

## 8. Note

This project currently uses temporary in-memory storage for submitted enquiries. The submitted information is not permanently stored in a database.

The property listings are sample entries created for demonstration purposes.

## 9. Conclusion

This project provided an opportunity to apply Python and Flask concepts in developing a practical web application inspired by a real-world business idea. It also helped demonstrate the use of routes, templates, HTTP methods, form handling and basic input validation.