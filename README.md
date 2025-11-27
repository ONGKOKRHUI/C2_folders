# BAT: Borrowing Administration Terminal

## Overview
BAT (Borrowing Administration Terminal) is a software system designed to manage library resources, patron records, and makerspace access. It provides a command-line interface (CLI) for library administrators to process loans, handle returns, register new patrons, and verify eligibility for makerspace facilities.

This project was originally developed for FIT2107 Software Quality and Testing.

## Features
*   **Loan Management:** Loan books, gardening tools, and carpentry tools to patrons.
*   **Return Processing:** Handle the return of borrowed items and update inventory availability.
*   **Patron Management:**
    *   Register new patrons.
    *   Search for patrons by name or age.
    *   View patron details including current loans and outstanding fees.
*   **Makerspace Validation:** Check if a patron is eligible to access the makerspace based on their training records.
*   **Data Persistence:** Automatically saves patron and catalogue state to JSON files upon exit.

## Getting Started

### Prerequisites
*   **Python 3.x**: Ensure you have Python installed. You can verify this by running `python3 --version` in your terminal.

### Installation
1.  Clone this repository to your local machine.
    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

### How to Run
To start the application, navigate to the project root directory and run:

```bash
python3 run.py
```

### Usage Guide
Once the application is running, you will be presented with the main menu:

1.  **Loan Item:** Enter item ID and patron details to process a loan.
2.  **Return Item:** Enter patron details and select the item to return.
3.  **Search for Patron:** Find a user by name or age.
4.  **Register Patron:** Add a new user to the system.
5.  **Validate Makerspace Access:** Check if a user has the required training.
6.  **Quit:** Save all data and exit the program.

## Developer Guide

### Technology Stack
*   **Language:** Python 3
*   **Data Storage:** JSON (File-based persistence)
*   **Testing Framework:** `unittest`

### Project Structure
*   `src/`: Contains the source code for the application.
    *   `bat.py`: Main entry point class.
    *   `bat_ui.py`: Handles the user interface and menu navigation.
    *   `data_mgmt.py`: Manages loading and saving of data.
    *   `business_logic.py`: Contains core logic for loans and validation.
    *   `patron.py`, `borrowable_item.py`, `loan.py`: Data models.
*   `tests/`: Contains unit tests for the application.
*   `data/`: Stores the runtime data.
    *   `catalogue.json`: Inventory of all borrowable items.
    *   `patrons.json`: Database of registered patrons and their history.

### Data Management
The application loads data from `data/catalogue.json` and `data/patrons.json` at startup.
*   **Warning:** The application overwrites these files when you select "Quit" from the main menu to save the current state.
*   **Resetting Data:** If you wish to reset the system to a clean state, you may want to keep a backup of the original `.json` files or manually edit them to remove created patrons/loans.

### Running Tests
This project includes a suite of unit tests located in the `tests/` directory. To run all tests, use the following command from the root directory:

```bash
python3 -m unittest discover tests
```

You should see output indicating the number of tests run and their status (OK/FAIL).
