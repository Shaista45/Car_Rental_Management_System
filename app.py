from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Ensure data directory exists
os.makedirs('data', exist_ok=True)

# Initialize files if they don't exist
def init_files():
    if not os.path.exists('data/users.txt'):
        with open('data/users.txt', 'w') as f:
            f.write('username,password,full_name,email,phone\n')
            f.write('admin,admin123,Admin User,admin@carrental.com,1234567890\n')
    
    if not os.path.exists('data/cars.txt'):
        with open('data/cars.txt', 'w') as f:
            headers = ['id', 'car_name', 'year', 'price_pkr', 'color', 'available', 'image']
            f.write(','.join(headers) + '\n')
            f.write('CAR_001,Toyota Corolla,2022,5000,Blue,Yes,toyota_corolla.jpg\n')
            f.write('CAR_002,Honda Civic,2021,6000,Red,Yes,honda_civic.jpg\n')
    
    if not os.path.exists('data/bookings.txt'):
        with open('data/bookings.txt', 'w') as f:
            f.write('username,car_id,car_name,date,time,price_pkr,status\n')

init_files()

# Helper functions for file operations
def read_csv(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()
    if not lines:
        return []
        
    headers = [h.strip() for h in lines[0].strip().split(',')]
    data = []
    
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        values = [v.strip() for v in line.split(',')]
        if len(values) != len(headers):
            continue
        item = dict(zip(headers, values))
        
        # Only normalize availability for cars.txt
        if 'available' in item and file_path.endswith('cars.txt'):
            item['available'] = item['available'].capitalize()
            
        data.append(item)
    return data

def write_csv(file_path, data):
    if not data:
        return
        
    # Get headers from first item if file doesn't exist
    headers = list(data[0].keys()) if not os.path.exists(file_path) else []
    if not headers:
        with open(file_path, 'r') as f:
            headers = f.readline().strip().split(',')
    
    with open(file_path, 'w') as f:
        f.write(','.join(headers) + '\n')
        for item in data:
            f.write(','.join(str(item.get(h, '')) for h in headers) + '\n')

def add_to_csv(file_path, new_data):
    # Read headers from file
    with open(file_path, 'r') as f:
        headers = f.readline().strip().split(',')
    
    # Ensure all fields exist in new data
    for header in headers:
        if header not in new_data:
            new_data[header] = 'default_car.jpg' if header == 'image' else ''
    
    with open(file_path, 'a') as f:
        line = ','.join(str(new_data[h]) for h in headers)
        f.write(line + '\n')

# Routes
@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html', page='home')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        full_name = request.form['full_name']
        email = request.form['email']
        phone = request.form['phone']
        
        users = read_csv('data/users.txt')
        if any(user['username'] == username for user in users):
            flash('Username already exists!', 'error')
            return redirect(url_for('register'))
        
        new_user = {
            'username': username,
            'password': password,
            'full_name': full_name,
            'email': email,
            'phone': phone
        }
        
        add_to_csv('data/users.txt', new_user)
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('index.html', page='register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        users = read_csv('data/users.txt')
        user = next((u for u in users if u['username'] == username), None)
        
        if not user or user['password'] != password:
            flash('Invalid username or password!', 'error')
            return redirect(url_for('login'))
        
        session['username'] = username
        session['role'] = 'admin' if username == 'admin' else 'user'
        flash('Login successful!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('index.html', page='login')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    cars = read_csv('data/cars.txt')
    if session['role'] == 'user':
        available_cars = [car for car in cars 
                         if car.get('available', '').capitalize() == 'Yes']
        return render_template('index.html', page='user_dashboard', cars=available_cars)
    else:
        return render_template('index.html', page='admin_dashboard', cars=cars)

@app.route('/add_car', methods=['POST'])
def add_car():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    cars = read_csv('data/cars.txt')
    new_id = f"CAR_{len(cars) + 1:03d}"
    
    new_car = {
        'id': new_id,
        'car_name': request.form['car_name'],
        'year': request.form['year'],
        'price_pkr': request.form['price_pkr'],
        'color': request.form['color'],
        'available': 'Yes',
        'image': request.form.get('image', 'default_car.jpg')
    }
    
    add_to_csv('data/cars.txt', new_car)
    flash('Car added successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/update_car', methods=['POST'])
def update_car():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    car_id = request.form['car_id']
    cars = read_csv('data/cars.txt')
    
    for car in cars:
        if car['id'] == car_id:
            # Preserve existing image and availability
            existing_image = car.get('image', 'default_car.jpg')
            existing_available = car.get('available', 'Yes')
            car.update({
                'car_name': request.form['car_name'],
                'year': request.form['year'],
                'price_pkr': request.form['price_pkr'],
                'color': request.form['color'],
                'available': existing_available,
                'image': existing_image
            })
            break
    
    write_csv('data/cars.txt', cars)
    flash('Car updated successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/delete_car/<car_id>')
def delete_car(car_id):
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    cars = read_csv('data/cars.txt')
    cars = [car for car in cars if car['id'] != car_id]
    
    write_csv('data/cars.txt', cars)
    flash('Car deleted successfully!', 'success')
    return redirect(url_for('dashboard'))

@app.route('/book_car', methods=['POST'])
def book_car():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    try:
        car_id = request.form['car_id']
        rental_days = int(request.form['rental_days'])
        
        cars = read_csv('data/cars.txt')
        car_to_book = None
        
        for car in cars:
            if car['id'] == car_id:
                car['available'] = 'No'
                car_to_book = car
                break
        
        if not car_to_book:
            flash('Car not found!', 'error')
            return redirect(url_for('dashboard'))
        
        write_csv('data/cars.txt', cars)
        
        booking_date = datetime.now().strftime('%Y-%m-%d')
        booking_time = datetime.now().strftime('%H:%M')
        total_price = int(car_to_book['price_pkr']) * rental_days
        
        new_booking = {
            'username': session['username'],
            'car_id': car_id,
            'car_name': car_to_book['car_name'],
            'date': booking_date,
            'time': booking_time,
            'price_pkr': total_price,
            'status': 'active'
        }
        
        add_to_csv('data/bookings.txt', new_booking)
        
        receipt_content = f"""
        CAR RENTAL RECEIPT
        --------------------------
        Customer: {session['username']}
        Car: {car_to_book['car_name']} ({car_to_book['year']})
        Color: {car_to_book['color']}
        Rental Days: {rental_days}
        Daily Rate: PKR {car_to_book['price_pkr']}
        Total Price: PKR {total_price}
        Booking Date: {booking_date} {booking_time}
        Status: Active
        """
        
        receipt_path = f"data/receipt_{session['username']}_{car_id}.txt"
        with open(receipt_path, 'w') as f:
            f.write(receipt_content)
        
        flash('Car booked successfully!', 'success')
        return send_file(receipt_path, as_attachment=True)
    
    except Exception as e:
        flash(f'Error processing booking: {str(e)}', 'error')
        return redirect(url_for('dashboard'))

@app.route('/my_bookings')
def show_my_bookings():
    if 'username' not in session or session['role'] != 'user':
        return redirect(url_for('login'))
    
    bookings = []
    if os.path.exists('data/bookings.txt'):
        bookings = read_csv('data/bookings.txt')
        filtered_bookings = [b for b in bookings 
                           if b.get('username', '').strip() == session['username'].strip() 
                           and b.get('status', '').strip().lower() == 'active']
        bookings = filtered_bookings
    return render_template('index.html', page='my_bookings', bookings=bookings)

@app.route('/cancel_booking', methods=['POST'])
def cancel_booking():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    try:
        car_id = request.form['car_id']
        booking_date = request.form['booking_date']
        
        # Update booking status
        bookings = read_csv('data/bookings.txt')
        for booking in bookings:
            if (booking.get('car_id', '').strip() == car_id.strip() and 
                booking.get('username', '').strip() == session['username'].strip() and 
                booking.get('date', '').strip() == booking_date.strip()):
                booking['status'] = 'cancelled'
        write_csv('data/bookings.txt', bookings)
        
        # Update car availability
        cars = read_csv('data/cars.txt')
        for car in cars:
            if car.get('id', '').strip() == car_id.strip():
                car['available'] = 'Yes'
        write_csv('data/cars.txt', cars)
        
        flash('Booking cancelled successfully!', 'success')
        return redirect(url_for('show_my_bookings'))
    
    except Exception as e:
        flash(f'Error cancelling booking: {str(e)}', 'error')
        return redirect(url_for('show_my_bookings'))

@app.route('/admin/bookings')
def admin_bookings():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))
    
    bookings = []
    stats = {
        'total_bookings': 0,
        'active_bookings': 0,
        'cancelled_bookings': 0
    }
    
    if os.path.exists('data/bookings.txt'):
        bookings = read_csv('data/bookings.txt')
        stats['total_bookings'] = len(bookings)
        stats['active_bookings'] = len([b for b in bookings 
                                      if b.get('status', '').strip().lower() == 'active'])
        stats['cancelled_bookings'] = len([b for b in bookings 
                                         if b.get('status', '').strip().lower() == 'cancelled'])
    return render_template('index.html', page='admin_bookings', 
                         all_bookings=bookings, stats=stats)

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))

@app.context_processor
def inject_datetime():
    return {
        'datetime': datetime,
        'current_year': datetime.now().year
    }

if __name__ == '__main__':
    app.run(debug=True)