# Hotel Reception Management System

A simple web-based hotel reception management system built with Flask.  
It allows hotel staff to manage rooms, register customers, check guests in and out, calculate bills, and view revenue reports.

## Features

- View a hotel dashboard with room, customer, booking, and revenue summaries
- Add and manage hotel rooms
- Register customers with contact and identification details
- Check customers into vacant rooms
- Check customers out and automatically calculate the total bill
- View completed bookings and total revenue
- Receive success and error messages through flash notifications
- Night-friendly dark user interface
- Active navigation menu highlighting

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

## Project Structure

```text
hotel-reception-management-system/
│
├── app.py
├── README.md
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── rooms.html
    ├── customers.html
    ├── checkin.html
    ├── checkout.html
    └── revenue.html
```

## Requirements

Make sure Python is installed on your computer.

Install Flask using:

```bash
pip install flask
```

## How to Run

1. Open the project folder in a terminal.
2. Install the required package:

```bash
pip install flask
```

3. Start the Flask application:

```bash
python app.py
```

4. Open the following address in your web browser:

```text
http://127.0.0.1:5000/
```

## How to Use

### 1. Dashboard

The dashboard displays:

- Total rooms
- Vacant rooms
- Occupied rooms
- Total customers
- Total revenue
- Currently checked-in guests

### 2. Rooms

Add rooms by entering:

- Room number
- Room type
- Price per night

The system prevents duplicate room numbers.

### 3. Customers

Register a customer by entering:

- Full name
- Phone number
- Email
- ID proof
- Address

### 4. Check-In

Select a registered customer and an available vacant room, then enter the check-in date and expected stay duration.

The selected room becomes **Occupied**.

### 5. Check-Out

Select a checked-in booking and complete checkout.

The system calculates:

- Actual stay duration
- Total bill based on the room price and number of days
- Updated room status
- Revenue report

The room becomes **Vacant** again after checkout.

### 6. Revenue

The revenue page shows completed bookings and the total revenue earned from checked-out customers.

## Notes

- This application currently stores data in memory.
- All room, customer, and booking data will be reset when the Flask application is restarted.

## License

This project is for educational purposes.