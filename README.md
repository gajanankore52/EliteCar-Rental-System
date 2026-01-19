# AutoFlow Car Rental System

A robust, Python-based Command Line Interface (CLI) application designed to manage car rental operations. This system allows administrators to manage an inventory of vehicles while providing users with a seamless interface to search, rent, and return cars.

## 🚀 Features

### Admin Module
* **Add/Update/Delete:** Perform full CRUD operations on the car inventory.
* **Search:** Quickly find car details by Car ID.
* **View Inventory:** Display all cars in a clean, tabular format using `prettytable`.
* **Secure Access:** Simple credential-based login for administrative tasks.

### User Module
* [cite_start]**Browse & Search:** View available cars or search for specific models.
* [cite_start]**Rent a Car:** Rent available vehicles; the system automatically updates the availability status.
* [cite_start]**Return & Billing:** Return vehicles and receive an automated bill based on the rental duration.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Libraries:** `datetime`, `prettytable`, `getpass`, `subprocess`
* **Storage:** Flat-file system (`.txt` files) for data persistence.

## 📂 Project Structure
* [cite_start]`admin.py`: The entry point to choose between Admin and User modes[cite: 2].
* `main.py`: Contains the Admin logic and login system.
* [cite_start]`Car_User.py`: Contains the User interaction logic for renting/returning.
* `car_admin.py`: Logic for file manipulation and inventory management.
* `car.py`: The base Car class/model.
* `Car_details.txt`: Stores car inventory data.
* `Rent_details.txt`: Stores active rental records.

## 🔧 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/autoflow-rental.git](https://github.com/yourusername/autoflow-rental.git)