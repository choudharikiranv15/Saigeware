# Flask-Firestore Customer Management System

A complete CRUD (Create, Read, Update, Delete) application built with Flask and Google Firestore for managing customer data.

## Features

- **Complete CRUD Operations**: Create, Read, Update, and Delete customer records
- **RESTful API Endpoints**: JSON-based API for programmatic access
- **Web Interface**: Beautiful Bootstrap-based UI for easy customer management
- **Search & Filter**: Search customers by name or email
- **Sample Data**: Script to populate database with sample customers

## Project Structure

```
Firestore/
├── app.py                      # Flask application entry point
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── README.md                  # Project documentation
├── config/
│   ├── __init__.py
│   └── firebase_config.py     # Firestore configuration & connection
├── models/
│   ├── __init__.py
│   └── customer.py            # Customer model & service layer
├── routes/
│   ├── __init__.py
│   └── customer_routes.py     # API & web routes for customers
├── scripts/
│   ├── __init__.py
│   └── init_sample_data.py    # Sample data initialization script
└── templates/
    ├── base.html              # Base template with navigation
    ├── index.html             # Customer list page
    ├── customer_form.html     # Create/Edit customer form
    └── customer_detail.html   # Customer detail view
```

## Prerequisites

- Python 3.8+
- Google Cloud account with Firestore enabled
- Firebase service account credentials

## Setup Instructions

### 1. Clone the Repository

```bash
cd Firestore
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Firebase Credentials

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or select existing one
3. Enable Firestore Database (Native mode)
4. Go to Project Settings > Service Accounts
5. Click "Generate new private key"
6. Save the JSON file securely

### 5. Set Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env file with your settings
GOOGLE_APPLICATION_CREDENTIALS=path/to/your/serviceAccountKey.json
SECRET_KEY=your-secure-secret-key
FLASK_DEBUG=True
```

### 6. Initialize Sample Data (Optional)

```bash
python scripts/init_sample_data.py
```

### 7. Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## API Endpoints

### Get All Customers
```http
GET /api/customers
```

Query parameters:
- `search`: Search by name or email
- `name`: Filter by name prefix
- `email`: Filter by exact email

### Get Customer by ID
```http
GET /api/customers/<customer_id>
```

### Create Customer
```http
POST /api/customers
Content-Type: application/json

{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-234-567-8900",
    "address": "123 Main St",
    "city": "New York",
    "country": "USA"
}
```

### Update Customer
```http
PUT /api/customers/<customer_id>
Content-Type: application/json

{
    "name": "John Smith",
    "phone": "+1-234-567-8901"
}
```

### Delete Customer
```http
DELETE /api/customers/<customer_id>
```

## Web Interface Routes

| Route | Description |
|-------|-------------|
| `/` | Home page - List all customers |
| `/customer/new` | Form to create new customer |
| `/customer/<id>` | View customer details |
| `/customer/<id>/edit` | Form to edit customer |

## Customer Model

The Customer collection contains the following fields:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| name | string | Yes | Customer's full name |
| email | string | Yes | Email address |
| phone | string | Yes | Phone number |
| address | string | No | Street address |
| city | string | No | City name |
| country | string | No | Country name |
| created_at | timestamp | Auto | Creation timestamp |
| updated_at | timestamp | Auto | Last update timestamp |

## Screenshots

### Customer List
- View all customers in a responsive table
- Search functionality
- Quick action buttons (View, Edit, Delete)

### Customer Form
- Create or edit customer information
- Form validation
- Clean, intuitive interface

### Customer Details
- View complete customer information
- Edit and delete options
- Timestamp information

## Technologies Used

- **Backend**: Flask 3.0
- **Database**: Google Firestore
- **Frontend**: Bootstrap 5.3, Bootstrap Icons
- **Authentication**: Firebase Admin SDK

## Error Handling

The application includes comprehensive error handling:
- Input validation for required fields
- Graceful handling of database errors
- User-friendly flash messages
- API responses with appropriate status codes

## Security Considerations

- Service account credentials are never committed to version control
- Environment variables for sensitive configuration
- Input validation on all user inputs
- CSRF protection via Flask's secret key

## License

This project is created for educational/internship purposes.
