"""
Customer Model Module

This module defines the Customer model and provides CRUD operations
for managing customer data in Firestore.
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from config.firebase_config import get_collection

# Collection name constant
CUSTOMER_COLLECTION = "customers"


class Customer:
    """
    Customer model representing a customer document in Firestore.
    """

    def __init__(
        self,
        name: str,
        email: str,
        phone: str,
        address: Optional[str] = None,
        city: Optional[str] = None,
        country: Optional[str] = None,
        customer_id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address
        self.city = city
        self.country = country
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert Customer object to dictionary for Firestore storage.

        Returns:
            Dict[str, Any]: Dictionary representation of customer
        """
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "address": self.address,
            "city": self.city,
            "country": self.country,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any], customer_id: str) -> "Customer":
        """
        Create a Customer object from Firestore document data.

        Args:
            data (Dict[str, Any]): Document data from Firestore
            customer_id (str): Document ID

        Returns:
            Customer: Customer object instance
        """
        return cls(
            customer_id=customer_id,
            name=data.get("name", ""),
            email=data.get("email", ""),
            phone=data.get("phone", ""),
            address=data.get("address"),
            city=data.get("city"),
            country=data.get("country"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at")
        )

    def __repr__(self) -> str:
        return f"Customer(id={self.customer_id}, name={self.name}, email={self.email})"


class CustomerService:
    """
    Service class for Customer CRUD operations with Firestore.
    """

    def __init__(self):
        self.collection = get_collection(CUSTOMER_COLLECTION)

    def create(self, customer: Customer) -> str:
        """
        Create a new customer in Firestore.

        Args:
            customer (Customer): Customer object to create

        Returns:
            str: Document ID of the created customer
        """
        customer.created_at = datetime.utcnow()
        customer.updated_at = datetime.utcnow()

        # Add document to Firestore (auto-generated ID)
        doc_ref = self.collection.add(customer.to_dict())
        customer_id = doc_ref[1].id

        return customer_id

    def get_by_id(self, customer_id: str) -> Optional[Customer]:
        """
        Retrieve a customer by their document ID.

        Args:
            customer_id (str): Document ID of the customer

        Returns:
            Optional[Customer]: Customer object if found, None otherwise
        """
        doc = self.collection.document(customer_id).get()

        if doc.exists:
            return Customer.from_dict(doc.to_dict(), doc.id)
        return None

    def get_all(self) -> List[Customer]:
        """
        Retrieve all customers from Firestore.

        Returns:
            List[Customer]: List of all customer objects
        """
        customers = []
        docs = self.collection.stream()

        for doc in docs:
            customers.append(Customer.from_dict(doc.to_dict(), doc.id))

        return customers

    def filter_by_name(self, name: str) -> List[Customer]:
        """
        Filter customers by name (case-sensitive partial match).

        Args:
            name (str): Name to search for

        Returns:
            List[Customer]: List of matching customers
        """
        customers = []
        # Firestore doesn't support LIKE queries, so we fetch all and filter
        docs = self.collection.where("name", ">=", name).where(
            "name", "<=", name + "\uf8ff"
        ).stream()

        for doc in docs:
            customers.append(Customer.from_dict(doc.to_dict(), doc.id))

        return customers

    def filter_by_email(self, email: str) -> List[Customer]:
        """
        Filter customers by exact email match.

        Args:
            email (str): Email to search for

        Returns:
            List[Customer]: List of matching customers
        """
        customers = []
        docs = self.collection.where("email", "==", email).stream()

        for doc in docs:
            customers.append(Customer.from_dict(doc.to_dict(), doc.id))

        return customers

    def search(self, query: str) -> List[Customer]:
        """
        Search customers by name or email.

        Args:
            query (str): Search query

        Returns:
            List[Customer]: List of matching customers
        """
        # Get all customers and filter in memory
        all_customers = self.get_all()
        query_lower = query.lower()

        return [
            c for c in all_customers
            if query_lower in c.name.lower() or query_lower in c.email.lower()
        ]

    def update(self, customer_id: str, data: Dict[str, Any]) -> bool:
        """
        Update a customer's information.

        Args:
            customer_id (str): Document ID of the customer
            data (Dict[str, Any]): Fields to update

        Returns:
            bool: True if update successful, False otherwise
        """
        doc_ref = self.collection.document(customer_id)

        if not doc_ref.get().exists:
            return False

        # Add updated timestamp
        data["updated_at"] = datetime.utcnow()

        doc_ref.update(data)
        return True

    def delete(self, customer_id: str) -> bool:
        """
        Delete a customer from Firestore.

        Args:
            customer_id (str): Document ID of the customer to delete

        Returns:
            bool: True if deletion successful, False otherwise
        """
        doc_ref = self.collection.document(customer_id)

        if not doc_ref.get().exists:
            return False

        doc_ref.delete()
        return True

    def delete_all(self) -> int:
        """
        Delete all customers from the collection.

        Returns:
            int: Number of documents deleted
        """
        docs = self.collection.stream()
        count = 0

        for doc in docs:
            doc.reference.delete()
            count += 1

        return count
