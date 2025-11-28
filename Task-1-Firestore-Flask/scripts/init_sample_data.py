"""
Sample Data Initialization Script

This script populates the Firestore database with sample customer data
for testing and demonstration purposes.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.customer import Customer, CustomerService


# Sample customer data
SAMPLE_CUSTOMERS = [
    {
        "name": "Rahul Sharma",
        "email": "rahul.sharma@example.com",
        "phone": "+91-9876543210",
        "address": "123 MG Road",
        "city": "Mumbai",
        "country": "India"
    },
    {
        "name": "Priya Patel",
        "email": "priya.patel@example.com",
        "phone": "+91-9876543211",
        "address": "456 Brigade Road",
        "city": "Bangalore",
        "country": "India"
    },
    {
        "name": "Amit Kumar",
        "email": "amit.kumar@example.com",
        "phone": "+91-9876543212",
        "address": "789 Connaught Place",
        "city": "Delhi",
        "country": "India"
    },
    {
        "name": "Sneha Reddy",
        "email": "sneha.reddy@example.com",
        "phone": "+91-9876543213",
        "address": "321 Jubilee Hills",
        "city": "Hyderabad",
        "country": "India"
    },
    {
        "name": "Vikram Singh",
        "email": "vikram.singh@example.com",
        "phone": "+91-9876543214",
        "address": "654 Park Street",
        "city": "Kolkata",
        "country": "India"
    },
    {
        "name": "Ananya Iyer",
        "email": "ananya.iyer@example.com",
        "phone": "+91-9876543215",
        "address": "987 Anna Salai",
        "city": "Chennai",
        "country": "India"
    },
    {
        "name": "Rohan Deshmukh",
        "email": "rohan.deshmukh@example.com",
        "phone": "+91-9876543216",
        "address": "147 FC Road",
        "city": "Pune",
        "country": "India"
    },
    {
        "name": "Kavya Nair",
        "email": "kavya.nair@example.com",
        "phone": "+91-9876543217",
        "address": "258 MG Road",
        "city": "Kochi",
        "country": "India"
    },
    {
        "name": "Arjun Mehta",
        "email": "arjun.mehta@example.com",
        "phone": "+91-9876543218",
        "address": "369 CG Road",
        "city": "Ahmedabad",
        "country": "India"
    },
    {
        "name": "Divya Gupta",
        "email": "divya.gupta@example.com",
        "phone": "+91-9876543219",
        "address": "741 Civil Lines",
        "city": "Jaipur",
        "country": "India"
    }
]


def initialize_sample_data():
    """
    Initialize Firestore with sample customer data.
    """
    print("\n" + "=" * 60)
    print("       Initializing Sample Customer Data")
    print("=" * 60 + "\n")

    customer_service = CustomerService()

    # Check for --clear flag in command line arguments
    clear_data = '--clear' in sys.argv

    # Check existing customers
    existing = customer_service.get_all()
    if existing:
        print(f"Found {len(existing)} existing customers in database.")
        if clear_data:
            deleted = customer_service.delete_all()
            print(f"Deleted {deleted} existing customers.\n")
        else:
            print("Use --clear flag to delete existing data before adding new customers.\n")

    # Add sample customers
    print("Adding sample customers...\n")

    created_count = 0
    for data in SAMPLE_CUSTOMERS:
        try:
            customer = Customer(
                name=data["name"],
                email=data["email"],
                phone=data["phone"],
                address=data.get("address"),
                city=data.get("city"),
                country=data.get("country")
            )

            customer_id = customer_service.create(customer)
            print(f"  [OK] Created: {data['name']} (ID: {customer_id})")
            created_count += 1

        except Exception as e:
            print(f"  [ERROR] Error creating {data['name']}: {str(e)}")

    print("\n" + "-" * 60)
    print(f"Successfully created {created_count}/{len(SAMPLE_CUSTOMERS)} customers")
    print("-" * 60 + "\n")

    # Display all customers
    print("Current customers in database:")
    print("-" * 60)

    all_customers = customer_service.get_all()
    for i, c in enumerate(all_customers, 1):
        print(f"{i}. {c.name} - {c.email} - {c.city}")

    print("-" * 60)
    print(f"Total: {len(all_customers)} customers\n")


if __name__ == "__main__":
    initialize_sample_data()
