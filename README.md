# Car Rental System

A Flask-based web application for managing car rentals with admin and user roles.

## Features

- **User Authentication**: Register, login, and logout functionality
- **Role-based Access**:
  - Admin: Manage cars, view all bookings
  - User: View available cars, make bookings
- **Car Management**:
  - Add, edit, delete cars
  - Track availability (Yes/No)
- **Booking System**:
  - Book available cars
  - View/cancel your bookings
  - Automatic receipt generation
- **Responsive Design**: Works on desktop and mobile devices

## Technologies Used

- Python 3
- Flask
- HTML5, CSS3
- Jinja2 templating
- CSV file-based database

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Shaista45/car-rental-system.git
   cd car-rental-system
Create a virtual environment:

bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
Install dependencies:

bash
python app.py
Access the application at http://localhost:5000

File Structure
text
car-rental-system/
├── data/               # Data storage (CSV files)
│   ├── bookings.txt
│   ├── cars.txt
│   └── users.txt
├── static/             # Static files
│   ├── images/         # Car images
│   └── css/            # CSS files
├── templates/          # HTML templates
│   └── index.html
├── app.py              # Main application
├── requirements.txt    # Dependencies
├── README.md           # This file
└── LICENSE             # License file
Usage
Admin Account:

Username: admin

Password: admin123

Can manage all cars and view all bookings

Regular Users:

Register new account

View available cars

Make and manage bookings

Login Page

User Dashboard

Admin Dashboard

Booking Management

Contributing
Contributions are welcome! Please follow these steps:

Fork the repository

Create your feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add some AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

License
This project is licensed under the MIT License - see the LICENSE file for details.