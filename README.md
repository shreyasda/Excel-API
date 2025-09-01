# Excel API using Flask

This project is a simple RESTful API built with Flask that allows you to manage product data stored in an Excel file (`data.xlsx`). It also includes a basic HTML frontend to display the products.

## Features

- **GET /api/products**: Retrieve all products as JSON.
- **POST /api/products**: Add a new product (with unique `ProductID`).
- **GET /api/products/<ProductID>**: Retrieve a single product by its ID.
- **HTML Frontend**: View all products in a table at `/`.

## Requirements

- Python 3.x
- Flask
- pandas
- An Excel file named `data.xlsx` in the project folder, with at least a `ProductID` column.

## Setup

1. **Install dependencies:**
   ```
   pip install flask pandas
   ```

2. **Prepare your Excel file:**
   - Place `data.xlsx` in the project folder.
   - Ensure it has a `ProductID` column.

3. **Run the Flask app:**
   ```
   python app.py
   ```

4. **Access the API and frontend:**
   - API: `http://localhost:5000/api/products`
   - Frontend: `http://localhost:5000/`

## Example API Usage

**Add a product (POST):**
```bash
curl -X POST http://localhost:5000/api/products \
     -H "Content-Type: application/json" \
     -d '{"ProductID": 1, "ProductName": "Sample", "Price": 10.99}'
```

**Get all products (GET):**
```bash
curl http://localhost:5000/api/products
```

## Project Structure

```
Excel API/
│
├── app.py
├── data.xlsx
├── templates/
│   └── products.html
└── README.md
```

## Notes

- Do not keep `data.xlsx` open in Excel while running the app, or you may get a permission error.
- All changes via the API are saved to `data.xlsx` in real
