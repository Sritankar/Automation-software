# LCA Form Automation (Selenium)

This project automates filling the **FLAG LCA (Labor Condition Application) form** using **Python and Selenium**.
The script reads input data from a **JSON file** and automatically fills the form fields after the user signs in.

---

## Project Structure

```
form-automation/
│
├── data/
│   └── lca_test_data.json
│
├── scripts/
│   └── form_filler.py
│
├── requirements.txt
└── README.md
```

---

## Requirements

* Python 3.8+
* Google Chrome installed
* Internet connection

Install required Python packages:

```
pip install selenium webdriver-manager
```

Or using the requirements file:

```
pip install -r requirements.txt
```

---

## How to Run

1. Navigate to the project folder:

```
cd form-automation
```

2. Run the script:

```
python scripts/form_filler.py
```

3. A Chrome browser will open.

4. **Sign in manually** to the FLAG system.

5. After signing in, press **ENTER** in the terminal.

6. The script will start filling the form automatically using the values in `lca_test_data.json`.

---

## Data Source

All form values are stored in:

```
data/lca_test_data.json
```

You can modify this file to change the data that will be filled in the form.

Example:

```json
{
  "B.1": "Software Engineer",
  "C.1": "Test Corporation LLC",
  "C.5": "New York"
}
```

---

## Features

* Reads form data from JSON
* Automatically fills visible form fields
* Navigates through multiple form pages
* Clicks **Continue** automatically
* Fast automation after login

---

## Notes

* The FLAG website uses **dynamic Angular forms**, so some fields may require adjustments if the page structure changes.
* The script waits for the user to sign in manually before continuing automation.

---

## Author

Automation project created using **Python + Selenium** for form filling tasks.
