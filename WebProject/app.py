from flask import Flask, request, redirect
import csv
import os

# This setup allows Flask to serve your existing HTML, CSS, and JS files from the root directory
app = Flask(__name__, static_url_path='', static_folder='.')

# Route to serve the homepage
@app.route('/')
def home():
    return app.send_static_file('index.html')

# Route to catch the form submission
@app.route('/submit-item', methods=['POST'])
def submit_item():
    if request.method == 'POST':
        # 1. Extract the exact name attributes from your HTML form
        name = request.form.get('name')
        email = request.form.get('email')
        brand = request.form.get('brand')
        item_name = request.form.get('item-name')
        description = request.form.get('description')
        price = request.form.get('price')

        # 2. Set up the CSV database
        csv_file = 'archive_inventory.csv'
        file_exists = os.path.isfile(csv_file)
        
        # 3. Open the CSV and append the new data
        with open(csv_file, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            # Write headers if this is the first submission
            if not file_exists:
                writer.writerow(['Name', 'Email', 'Brand', 'Item Name', 'Description', 'Price'])
            
            # Log the submission row
            writer.writerow([name, email, brand, item_name, description, price])

        print(f"✅ Incoming Log: {item_name} from {name}")
        
        # 4. Redirect the user back to the contact page after successful submission
        return redirect('/contact.html')

if __name__ == '__main__':
    print("Initializing Grailed & Found Server...")
    print("Access the local site at: http://127.0.0.1:5000")
    app.run(debug=True)
