# Python & DummyJSON ETL Pipeline

Project developed to study, test, and practice the foundational concepts of an **ETL** (*Extract, Transform, Load*) pipeline, REST API consumption, and file handling in Python.

## How It Works

1. **Extract:** Sends HTTP GET requests to the `/users` and `/products` endpoints of the public [DummyJSON](https://dummyjson.com/) API.
2. **Load:** Automatically creates the corresponding local directories and saves each record individually as a `.json` file named after its `id`.

## Technologies Used

- Python 3
- `requests` library
- Built-in `os` and `json` modules

## How to Run

1. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the main script:
   ```bash
   python etl.py
   ```