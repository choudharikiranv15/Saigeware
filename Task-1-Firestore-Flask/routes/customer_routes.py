"""
Customer Routes Module

This module defines Flask routes for Customer CRUD operations.
Provides both API endpoints (JSON) and web page routes (HTML).
"""

from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from models.customer import Customer, CustomerService

# Create Blueprint for customer routes
customer_bp = Blueprint('customers', __name__)

# Initialize customer service
customer_service = CustomerService()


# ============== API ENDPOINTS (JSON) ==============

@customer_bp.route('/api/customers', methods=['GET'])
def api_get_all_customers():
    """
    API: Get all customers or filter by query parameters.

    Query Parameters:
        - search: Search by name or email
        - name: Filter by name
        - email: Filter by exact email

    Returns:
        JSON response with list of customers
    """
    try:
        search_query = request.args.get('search')
        name_filter = request.args.get('name')
        email_filter = request.args.get('email')

        if search_query:
            customers = customer_service.search(search_query)
        elif name_filter:
            customers = customer_service.filter_by_name(name_filter)
        elif email_filter:
            customers = customer_service.filter_by_email(email_filter)
        else:
            customers = customer_service.get_all()

        return jsonify({
            "success": True,
            "count": len(customers),
            "data": [
                {
                    "id": c.customer_id,
                    "name": c.name,
                    "email": c.email,
                    "phone": c.phone,
                    "address": c.address,
                    "city": c.city,
                    "country": c.country,
                    "created_at": str(c.created_at) if c.created_at else None,
                    "updated_at": str(c.updated_at) if c.updated_at else None
                }
                for c in customers
            ]
        }), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@customer_bp.route('/api/customers/<customer_id>', methods=['GET'])
def api_get_customer(customer_id):
    """
    API: Get a specific customer by ID.

    Args:
        customer_id: Document ID of the customer

    Returns:
        JSON response with customer data
    """
    try:
        customer = customer_service.get_by_id(customer_id)

        if not customer:
            return jsonify({
                "success": False,
                "error": "Customer not found"
            }), 404

        return jsonify({
            "success": True,
            "data": {
                "id": customer.customer_id,
                "name": customer.name,
                "email": customer.email,
                "phone": customer.phone,
                "address": customer.address,
                "city": customer.city,
                "country": customer.country,
                "created_at": str(customer.created_at) if customer.created_at else None,
                "updated_at": str(customer.updated_at) if customer.updated_at else None
            }
        }), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@customer_bp.route('/api/customers', methods=['POST'])
def api_create_customer():
    """
    API: Create a new customer.

    Request Body (JSON):
        - name (required): Customer name
        - email (required): Customer email
        - phone (required): Customer phone
        - address (optional): Customer address
        - city (optional): Customer city
        - country (optional): Customer country

    Returns:
        JSON response with created customer ID
    """
    try:
        data = request.get_json()

        # Validate required fields
        required_fields = ['name', 'email', 'phone']
        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    "success": False,
                    "error": f"Missing required field: {field}"
                }), 400

        # Create customer object
        customer = Customer(
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            address=data.get('address'),
            city=data.get('city'),
            country=data.get('country')
        )

        # Save to Firestore
        customer_id = customer_service.create(customer)

        return jsonify({
            "success": True,
            "message": "Customer created successfully",
            "data": {"id": customer_id}
        }), 201

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@customer_bp.route('/api/customers/<customer_id>', methods=['PUT'])
def api_update_customer(customer_id):
    """
    API: Update an existing customer.

    Args:
        customer_id: Document ID of the customer

    Request Body (JSON):
        Fields to update (name, email, phone, address, city, country)

    Returns:
        JSON response with update status
    """
    try:
        data = request.get_json()

        # Remove any None values and id field
        update_data = {k: v for k, v in data.items() if v is not None and k != 'id'}

        if not update_data:
            return jsonify({
                "success": False,
                "error": "No valid fields to update"
            }), 400

        # Update customer
        success = customer_service.update(customer_id, update_data)

        if not success:
            return jsonify({
                "success": False,
                "error": "Customer not found"
            }), 404

        return jsonify({
            "success": True,
            "message": "Customer updated successfully"
        }), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@customer_bp.route('/api/customers/<customer_id>', methods=['DELETE'])
def api_delete_customer(customer_id):
    """
    API: Delete a customer.

    Args:
        customer_id: Document ID of the customer

    Returns:
        JSON response with deletion status
    """
    try:
        success = customer_service.delete(customer_id)

        if not success:
            return jsonify({
                "success": False,
                "error": "Customer not found"
            }), 404

        return jsonify({
            "success": True,
            "message": "Customer deleted successfully"
        }), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


# ============== WEB PAGE ROUTES (HTML) ==============

@customer_bp.route('/')
def index():
    """
    Web: Home page - Display all customers.
    """
    try:
        search_query = request.args.get('search', '')

        if search_query:
            customers = customer_service.search(search_query)
        else:
            customers = customer_service.get_all()

        return render_template('index.html', customers=customers, search_query=search_query)

    except Exception as e:
        flash(f"Error loading customers: {str(e)}", "error")
        return render_template('index.html', customers=[], search_query='')


@customer_bp.route('/customer/new')
def new_customer_form():
    """
    Web: Display form to create a new customer.
    """
    return render_template('customer_form.html', customer=None, action="Create")


@customer_bp.route('/customer/create', methods=['POST'])
def create_customer():
    """
    Web: Handle form submission to create a new customer.
    """
    try:
        customer = Customer(
            name=request.form['name'],
            email=request.form['email'],
            phone=request.form['phone'],
            address=request.form.get('address'),
            city=request.form.get('city'),
            country=request.form.get('country')
        )

        customer_service.create(customer)
        flash("Customer created successfully!", "success")

        return redirect(url_for('customers.index'))

    except Exception as e:
        flash(f"Error creating customer: {str(e)}", "error")
        return redirect(url_for('customers.new_customer_form'))


@customer_bp.route('/customer/<customer_id>')
def view_customer(customer_id):
    """
    Web: View a specific customer's details.
    """
    try:
        customer = customer_service.get_by_id(customer_id)

        if not customer:
            flash("Customer not found", "error")
            return redirect(url_for('customers.index'))

        return render_template('customer_detail.html', customer=customer)

    except Exception as e:
        flash(f"Error loading customer: {str(e)}", "error")
        return redirect(url_for('customers.index'))


@customer_bp.route('/customer/<customer_id>/edit')
def edit_customer_form(customer_id):
    """
    Web: Display form to edit an existing customer.
    """
    try:
        customer = customer_service.get_by_id(customer_id)

        if not customer:
            flash("Customer not found", "error")
            return redirect(url_for('customers.index'))

        return render_template('customer_form.html', customer=customer, action="Update")

    except Exception as e:
        flash(f"Error loading customer: {str(e)}", "error")
        return redirect(url_for('customers.index'))


@customer_bp.route('/customer/<customer_id>/update', methods=['POST'])
def update_customer(customer_id):
    """
    Web: Handle form submission to update a customer.
    """
    try:
        update_data = {
            'name': request.form['name'],
            'email': request.form['email'],
            'phone': request.form['phone'],
            'address': request.form.get('address'),
            'city': request.form.get('city'),
            'country': request.form.get('country')
        }

        success = customer_service.update(customer_id, update_data)

        if success:
            flash("Customer updated successfully!", "success")
        else:
            flash("Customer not found", "error")

        return redirect(url_for('customers.index'))

    except Exception as e:
        flash(f"Error updating customer: {str(e)}", "error")
        return redirect(url_for('customers.edit_customer_form', customer_id=customer_id))


@customer_bp.route('/customer/<customer_id>/delete', methods=['POST'])
def delete_customer(customer_id):
    """
    Web: Handle request to delete a customer.
    """
    try:
        success = customer_service.delete(customer_id)

        if success:
            flash("Customer deleted successfully!", "success")
        else:
            flash("Customer not found", "error")

        return redirect(url_for('customers.index'))

    except Exception as e:
        flash(f"Error deleting customer: {str(e)}", "error")
        return redirect(url_for('customers.index'))
