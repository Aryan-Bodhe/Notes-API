# Notes API (FastAPI)

This is a simple Notes API built using **FastAPI**.
It supports basic CRUD operations on notes and saves them to disk. 
All endpoints and functionality is currently added within services/.
Helpers for disk I/O can be found in utils/.

This project was mainly built to learn:

* FastAPI basics
* API design
* dependency injection
* testing with pytest
* handling file I/O safely

Next Improvements:

* Add proper SQL/NoSQL DB.
* Multi user support.

---

## Features

* Create, read, update, delete notes
* In-memory notes database
* Save notes to disk as JSON
* Load notes on startup
* Background task for saving
* Proper error handling
* Fully tested using pytest

---

## Tech Used

* Python
* FastAPI
* Pydantic
* Pytest

---

## Running the App

```bash
uvicorn main:app --reload
```

---

## Running Tests

```bash
pytest -v
```

All tests use temporary directories, so nothing is written to the repo.

---

## Cleaning Up

```bash
make clean
```

This removes `__pycache__`, pytest cache, and other temp files.

---

## Notes

* File system writes are mocked in API tests
* Real disk IO is tested separately using temp folders
* The focus was correctness and learning, not performance or scale
