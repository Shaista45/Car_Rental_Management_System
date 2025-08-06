# 🚗 Car Rental System

A simple yet powerful **Flask-based web application** for managing car rentals, supporting **admin and user roles** with full booking and car management features.
live here:https://3bmrt97r-5000.inc1.devtunnels.ms/
## ✨ Features

- 🔐 **User Authentication**  
  Register, login, and logout securely.

- 👥 **Role-Based Access**  
  - **Admin:** Add/edit/delete cars, view all bookings.  
  - **User:** View available cars, book and cancel rentals.

- 🚘 **Car Management**  
  Manage car listings with real-time availability.

- 📅 **Booking System**  
  Book cars, cancel bookings, auto-generate receipts.

- 📱 **Responsive Design**  
  Mobile and desktop-friendly interface.

---

## 🛠️ Technologies Used

- **Backend:** Python 3, Flask  
- **Frontend:** HTML5, CSS3, Jinja2  
- **Storage:** CSV-based file storage (no SQL required)

---

## ⚙️ Installation

```bash
git clone https://github.com/yourusername/car-rental-system.git
cd car-rental-system

# Create virtual environment
python -m venv venv
source venv/bin/activate  # For Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
Visit: http://localhost:5000

📁 File Structure
csharp
Copy
Edit
car-rental-system/
├── data/               # CSV data files
│   ├── bookings.txt
│   ├── cars.txt
│   └── users.txt
├── static/
│   ├── css/            # Stylesheets
│   └── images/         # Car images
├── templates/          # HTML templates
│   └── index.html
├── app.py              # Main Flask app
├── requirements.txt
├── README.md
└── LICENSE
👤 Usage
Admin Login:
Username: admin
Password: admin123

User Flow:

Register a new account

View & book available cars

Manage your bookings easily

📸 Screenshots
<!-- Add your screenshots below -->
Login Page

User Dashboard

Admin Dashboard

Booking Management Page

🤝 Contributing
Contributions are welcome!
To contribute:

Fork this repo

Create a new branch (git checkout -b feature/AmazingFeature)

Commit your changes

Push to your branch

Open a Pull Request

📄 License
This project is licensed under the MIT License. See the LICENSE file for details.
