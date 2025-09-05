# Product Inventory System

A full-stack Product Inventory System built with React (frontend), FastAPI (backend), and PostgreSQL (database). Allows adding, updating, deleting, and searching products.

## Features
- Add, create, edit, and delete products
- Search products by ID, name, or description
- Sort products by ID, name, price, or quantity
- Auto-populate default products if DB is empty
- Responsive UI

## Technologies Used
- **Frontend:** React.js, Axios, HTML/CSS
- **Backend:** FastAPI, Pydantic, SQLAlchemy, CORS
- **Database:** PostgreSQL

## Folder Structure
InventoryProject/

├── main.py
├── models.py
├── database_models.py
├── config.py
├── frontend/
│ ├── src/
│ ├── public/
│ ├── package.json
└── .gitignore

## Setup Instructions
**Backend**
1. Create virtual environment: `python -m venv env`
2. Activate: `env\Scripts\activate` (Windows) or `source env/bin/activate` (Mac/Linux)
3. Install dependencies: `pip install fastapi uvicorn sqlalchemy psycopg2 pydantic`
4. Set up PostgreSQL and update `config.py`
5. Run backend: `uvicorn backend. main: app --reload`

**Frontend**
1. `cd frontend`
2. Install dependencies: `npm install`
3. Run frontend: `npm start`

Frontend runs at `http://localhost:3000`, backend at `http://localhost:8000`.

## Usage
- Add/edit products using the form
- View, sort, and delete products in the table
- Search by ID, name, or description
- Default products auto-populate if the DB is empty

## Contributing
- Add authentication, improve UI, optimise backend queries


