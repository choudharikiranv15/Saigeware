"""
Flask Application Entry Point

Main Flask application that connects to Firestore and provides
CRUD operations for Customer management.
"""

import os
from flask import Flask
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def create_app():
    """
    Application factory function.

    Creates and configures the Flask application instance.

    Returns:
        Flask: Configured Flask application
    """
    app = Flask(__name__)

    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

    # Register blueprints
    from routes.customer_routes import customer_bp
    app.register_blueprint(customer_bp)

    return app


# Create application instance
app = create_app()

if __name__ == '__main__':
    # Run the Flask development server
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'

    print(f"""
    ============================================================
    |     Flask-Firestore Customer Management Application      |
    ============================================================
    |  Server running at: http://localhost:{port}                 |
    |  Debug mode: {str(debug):<5}                                    |
    ------------------------------------------------------------
    |  Web Interface:                                          |
    |    - Home:         http://localhost:{port}/                 |
    |    - New Customer: http://localhost:{port}/customer/new     |
    ------------------------------------------------------------
    |  API Endpoints:                                          |
    |    - GET    /api/customers      - List all customers     |
    |    - GET    /api/customers/:id  - Get customer by ID     |
    |    - POST   /api/customers      - Create new customer    |
    |    - PUT    /api/customers/:id  - Update customer        |
    |    - DELETE /api/customers/:id  - Delete customer        |
    ============================================================
    """)

    app.run(host='0.0.0.0', port=port, debug=debug)
