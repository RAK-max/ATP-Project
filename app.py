"""
=====================================================
HOTEL RECEPTION MANAGEMENT SYSTEM
=====================================================
"""

from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import date

app = Flask(__name__)
app.secret_key = "hotel-reception-secret-key"


# =====================================================
# IN-MEMORY DATA STORAGE
# =====================================================

# Stores room details
# Key: room_id
# Value: room information dictionary
rooms = {
    1: {
        "room_id": 1,
        "room_number": "101",
        "room_type": "Single",
        "price_per_night": 1500,
        "status": "Vacant"
    },
    2: {
        "room_id": 2,
        "room_number": "102",
        "room_type": "Single",
        "price_per_night": 1500,
        "status": "Vacant"
    },
    3: {
        "room_id": 3,
        "room_number": "201",
        "room_type": "Double",
        "price_per_night": 2500,
        "status": "Vacant"
    },
    4: {
        "room_id": 4,
        "room_number": "202",
        "room_type": "Double",
        "price_per_night": 2500,
        "status": "Vacant"
    },
    5: {
        "room_id": 5,
        "room_number": "301",
        "room_type": "Deluxe",
        "price_per_night": 4000,
        "status": "Vacant"
    },
    6: {
        "room_id": 6,
        "room_number": "302",
        "room_type": "Deluxe",
        "price_per_night": 4000,
        "status": "Vacant"
    }
}

# Stores registered customers
# Key: customer_id
# Value: customer information dictionary
customers = {}

# Stores bookings
# Key: booking_id
# Value: booking information dictionary
bookings = {}

# Used to generate unique IDs
next_room_id = 7
next_customer_id = 1
next_booking_id = 1


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_room_by_id(room_id):
    """Return a room dictionary using its ID."""

    return rooms.get(room_id)


def get_customer_by_id(customer_id):
    """Return a customer dictionary using its ID."""

    return customers.get(customer_id)


def get_booking_by_id(booking_id):
    """Return a booking dictionary using its ID."""

    return bookings.get(booking_id)


def get_vacant_rooms():
    """Return all rooms whose status is Vacant."""

    vacant_rooms = []

    for room in rooms.values():
        if room["status"] == "Vacant":
            vacant_rooms.append(room)

    return vacant_rooms


def get_occupied_rooms():
    """Return all rooms whose status is Occupied."""

    occupied_rooms = []

    for room in rooms.values():
        if room["status"] == "Occupied":
            occupied_rooms.append(room)

    return occupied_rooms


def get_active_bookings():
    """Return bookings where the customer is still checked in."""

    active_bookings = []

    for booking in bookings.values():
        if booking["status"] == "Checked In":
            active_bookings.append(booking)

    return active_bookings


def get_checked_out_bookings():
    """Return bookings that have been completed."""

    completed_bookings = []

    for booking in bookings.values():
        if booking["status"] == "Checked Out":
            completed_bookings.append(booking)

    return completed_bookings


def calculate_total_revenue():
    """Calculate revenue from all checked-out bookings."""

    total_revenue = 0

    for booking in bookings.values():
        if booking["status"] == "Checked Out":
            total_revenue += booking["total_bill"]

    return total_revenue


# =====================================================
# DASHBOARD
# =====================================================
@app.route("/")
def dashboard():
    """Display hotel summary and active bookings."""

    total_rooms = len(rooms)
    vacant_rooms = len(get_vacant_rooms())
    occupied_rooms = len(get_occupied_rooms())
    total_customers = len(customers)
    total_revenue = calculate_total_revenue()
    active_bookings = get_active_bookings()

    return render_template(
        "dashboard.html",
        total_rooms=total_rooms,
        vacant_rooms=vacant_rooms,
        occupied_rooms=occupied_rooms,
        total_customers=total_customers,
        total_revenue=total_revenue,
        active_bookings=active_bookings
    )


# =====================================================
# ROOM MANAGEMENT
# =====================================================
@app.route("/rooms")
def rooms_page():
    """Display all rooms."""

    all_rooms = sorted(rooms.values(), key=lambda room: room["room_number"])

    return render_template("rooms.html", rooms=all_rooms)


@app.route("/rooms/add", methods=["POST"])
def add_room():
    """Add a new room to the hotel."""

    global next_room_id

    room_number = request.form["room_number"].strip()
    room_type = request.form["room_type"].strip()
    price_per_night = float(request.form["price_per_night"])

    # Prevent duplicate room numbers
    for room in rooms.values():
        if room["room_number"] == room_number:
            flash("Room number already exists.", "error")
            return redirect(url_for("rooms_page"))

    rooms[next_room_id] = {
        "room_id": next_room_id,
        "room_number": room_number,
        "room_type": room_type,
        "price_per_night": price_per_night,
        "status": "Vacant"
    }

    next_room_id += 1

    flash("Room added successfully.", "success")
    return redirect(url_for("rooms_page"))


# =====================================================
# CUSTOMER MANAGEMENT
# =====================================================
@app.route("/customers")
def customers_page():
    """Display all registered customers."""

    all_customers = list(customers.values())

    return render_template("customers.html", customers=all_customers)


@app.route("/customers/add", methods=["POST"])
def add_customer():
    """Register a new customer."""

    global next_customer_id

    full_name = request.form["full_name"].strip()
    phone_number = request.form["phone_number"].strip()
    email = request.form["email"].strip()
    id_proof = request.form["id_proof"].strip()
    address = request.form["address"].strip()

    customers[next_customer_id] = {
        "customer_id": next_customer_id,
        "full_name": full_name,
        "phone_number": phone_number,
        "email": email,
        "id_proof": id_proof,
        "address": address,
        "total_bookings": 0
    }

    next_customer_id += 1

    flash("Customer registered successfully.", "success")
    return redirect(url_for("customers_page"))


# =====================================================
# CHECK-IN MANAGEMENT
# =====================================================
@app.route("/checkin")
def checkin_page():
    """Display check-in form and vacant rooms."""

    vacant_rooms = get_vacant_rooms()
    all_customers = list(customers.values())

    return render_template(
        "checkin.html",
        vacant_rooms=vacant_rooms,
        customers=all_customers
    )


@app.route("/checkin", methods=["POST"])
def checkin_customer():
    """Assign a vacant room to a registered customer."""

    global next_booking_id

    customer_id = int(request.form["customer_id"])
    room_id = int(request.form["room_id"])
    check_in_date = request.form["check_in_date"]
    expected_days = int(request.form["expected_days"])

    customer = get_customer_by_id(customer_id)
    room = get_room_by_id(room_id)

    # Validate customer and room
    if customer is None:
        flash("Customer not found.", "error")
        return redirect(url_for("checkin_page"))

    if room is None or room["status"] != "Vacant":
        flash("Selected room is not available.", "error")
        return redirect(url_for("checkin_page"))

    # Create booking
    bookings[next_booking_id] = {
        "booking_id": next_booking_id,
        "customer_id": customer_id,
        "room_id": room_id,
        "check_in_date": check_in_date,
        "expected_days": expected_days,
        "actual_days": None,
        "total_bill": None,
        "status": "Checked In",
        "check_out_date": None
    }

    # Mark room as occupied
    room["status"] = "Occupied"

    # Increase customer's booking count
    customer["total_bookings"] += 1

    next_booking_id += 1

    flash("Customer checked in successfully.", "success")
    return redirect(url_for("dashboard"))


# =====================================================
# CHECK-OUT AND BILLING
# =====================================================
@app.route("/checkout")
def checkout_page():
    """Display customers who are currently checked in."""

    active_bookings = get_active_bookings()

    checkout_records = []

    for booking in active_bookings:
        customer = get_customer_by_id(booking["customer_id"])
        room = get_room_by_id(booking["room_id"])

        checkout_records.append({
            "booking": booking,
            "customer": customer,
            "room": room
        })

    return render_template(
        "checkout.html",
        checkout_records=checkout_records
    )


@app.route("/checkout/<int:booking_id>", methods=["POST"])
def checkout_customer(booking_id):
    """Calculate stay duration, generate bill, and free the room."""

    booking = get_booking_by_id(booking_id)

    # Validate booking
    if booking is None or booking["status"] != "Checked In":
        flash("Booking not found or already checked out.", "error")
        return redirect(url_for("checkout_page"))

    room = get_room_by_id(booking["room_id"])

    if room is None:
        flash("Assigned room not found.", "error")
        return redirect(url_for("checkout_page"))

    # Calculate actual stay duration
    check_in_date = date.fromisoformat(booking["check_in_date"])
    check_out_date = date.today()

    actual_days = (check_out_date - check_in_date).days

    # Minimum billing period is one day
    if actual_days < 1:
        actual_days = 1

    total_bill = actual_days * room["price_per_night"]

    # Update booking details
    booking["actual_days"] = actual_days
    booking["total_bill"] = total_bill
    booking["status"] = "Checked Out"
    booking["check_out_date"] = check_out_date.isoformat()

    # Make room vacant again
    room["status"] = "Vacant"

    flash(
        f"Checkout completed. Stay: {actual_days} day(s). "
        f"Total bill: Rs. {total_bill:.2f}",
        "success"
    )

    return redirect(url_for("checkout_page"))


# =====================================================
# REVENUE REPORT
# =====================================================
@app.route("/revenue")
def revenue_page():
    """Display completed bookings and total revenue."""

    completed_bookings = get_checked_out_bookings()

    revenue_records = []

    for booking in completed_bookings:
        customer = get_customer_by_id(booking["customer_id"])
        room = get_room_by_id(booking["room_id"])

        revenue_records.append({
            "booking": booking,
            "customer": customer,
            "room": room
        })

    total_revenue = calculate_total_revenue()

    return render_template(
        "revenue.html",
        revenue_records=revenue_records,
        total_revenue=total_revenue
    )


# =====================================================
# RUN APPLICATION
# =====================================================
if __name__ == "__main__":
    app.run(debug=True)