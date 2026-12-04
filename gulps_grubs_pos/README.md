# 🥤 Gulps & Grubs | Point of Sale (POS) & Inventory System

**Live Web Application:** [https://streamlit.app](https://streamlit.app)

**Gulps & Grubs POS** is a lightweight, browser-based Point of Sale, Order Priority Queue, and Inventory Management system built with **Python**, **Streamlit**, and **SQLite**. It streamlines counter checkouts, custom drink modifications, kitchen/pickup order prioritization, and real-time stock tracking using classic data structures.

---

## Key Features

* **Role-Based Workspaces:** Instant switching between **Admin**, **Cashier**, and **Inventory Manager** views.
* **Custom Drink & Food Ordering:** Supports multiple cup sizes (`8 oz`, `12 oz`, `16 oz`, plus custom sizes), add-on sinkers/toppings (`Pearls`, `Nata de Coco`, `Coffee Jelly`, `Cream Cheese`, `Oreo Crumbles`), and special preparation notes.
* **Automated Product Code Generation:** Assigns structured prefixes automatically (`GRB-` for Foods, `GLP-` for Drinks, `CMB-` for Combos).
* **Priority Pickup Queue:** Ranks pending customer orders by urgency (`1 - Urgent`, `2 - High`, `3 - Normal`) using a **Min-Heap**.
* **Fast Product Lookup:** Uses **Binary Search in an AVL Tree** (`O(log n)`) for instant exact-code product retrieval.
* **Audit & CSV Reporting:** Built-in Sales History, Activity History, and Stock Movement logs with one-click CSV export.

---

## Data Structures & Algorithms Used

| Module | Data Structure / Algorithm | Purpose | Time Complexity |
| :--- | :--- | :--- | :--- |
| **Product Catalog Lookup** | **AVL Tree (Binary Search)** | Instant product lookup by exact product code (`GLP-1001`, `GRB-1001`) without re-sorting on catalog updates. | `O(log n)` |
| **Pickup Order Queue** | **Min-Heap (Priority Queue)** | Always surfaces the highest-priority pending order (`1 - Urgent` first, FIFO within equal priority). | `O(log n)` push/pop, `O(1)` peek |
| **Shopping Cart** | **Linked List / Dynamic List** | Manages active line items, quantities, sizes, and custom add-ons prior to checkout. | `O(n)` traversal |

---

## Accessing & Running the Application

### Option 1: Access Online (Recommended — No Installation Required)
Open the deployed web application directly in any browser:
👉 **[https://streamlit.app](https://streamlit.app)**

---

### Option 2: Run Locally from Source Code

#### 1. Prerequisites
* **Python 3.10+** installed on your system (ensure **Add Python to PATH** is enabled on Windows).

#### 2. Install Dependencies
Open a terminal in the project folder (`gulps_grubs_pos/`) and install the required packages:
```bash
pip install -r requirements.txt
```
*(Or install packages directly:)*
```bash
pip install streamlit pandas
```

#### 3. Run the Application
Launch the Streamlit web app:
```bash
streamlit run app.py
```
*(If `streamlit` is not recognized in Windows PowerShell, run `python -m streamlit run app.py` or `py -m streamlit run app.py` instead.)*

Once started, open the local URL shown in your terminal (usually `http://localhost:8501`) in your web browser.

---

## How to Use the App

Use the **WORKSPACE** selector in the top navigation bar to switch between the three user roles:

### 1. Admin Workspace
* **Dashboard:** View today's total revenue, completed sales count, active products, 7-day sales revenue bar chart, recent transactions, and low/high stock alerts.
* **Product Management:**
  * **Add product:** Select a classification (`Foods (Grubs)`, `Drinks (Gulps)`, or `Others (Combo/Meal Plan)`), enter the product name, category, stock alert thresholds, and pricing (single price for foods/combos, or multi-size + custom size pricing for drinks). Product codes are generated automatically.
  * **Edit / Delete:** Select an existing product to update its name, category, alert thresholds, or size prices—or permanently delete it via the **Danger Zone**.
  * **View Catalog:** Filter products by category, sort by name/stock/code, or search by exact product code (e.g., `GLP-1001`).
* **Sales History:** Filter transactions by date range, inspect itemized receipts, and download sales reports as a `.csv` file.
* **Activity History:** Audit all actions performed across Admin, Cashier, and Inventory Manager workspaces and export logs to `.csv`.

### 2. Cashier Workspace
* **Dashboard:** Monitor shift revenue, receipt count, active kitchen queue load, and recent shift receipts.
* **New Sale:**
  1. Filter products by **All**, **Foods**, **Drinks**, or **Combos**, or search by exact product code.
  2. For drinks, choose the **cup size** and click **Customize (Sinkers)** to add toppings or ice/sugar notes. For foods, click **Customize (Note)** for special requests.
  3. Click **+ Add** to place items into the **Shopping Cart**.
  4. Adjust quantities (`+` / `-`), enter the **Customer Name** (required), select the **Order Priority** (`1 - Urgent`, `2 - High`, or `3 - Normal`), and click **Confirm Sale**.
* **Pickup Queue Priority:** View the **Next Priority Order** at the top of the queue and click **Mark Next Order Completed** once served.
* **Recent Receipts:** Search past shift receipts by Sale `#`, item name, or cashier and inspect itemized receipt details.

### 3. Inventory Manager Workspace
* **Dashboard:**
  * Monitor **Stock Urgency Indicators** (`Active Items`, `Out of Stock`, `Low-Stock Warning`, `High-Stock Warning`).
  * Filter **Live Stock Levels** by status or search by exact product code.
  * Use **Quick Stock Adjustment** on the right panel to **`+ Restock`**, **`- Deduct`**, or **`Set Exact`** stock counts with an optional reason/note.
* **Stock History:** View and export a full log of every stock addition, deduction, and manual count adjustment.

---

## Project Structure

```text
gulps_grubs_pos/
├── app.py                  # Main Streamlit POS interface & workspace routing
├── database.py             # SQLite database initialization, queries, & transactions
├── data_structures.py      # AVLTree, MinHeap, HeapEntry, and LinkedListCart implementations
├── requirements.txt        # Python package dependencies
├── style.css               # Custom UI styling and layout rules
├── brand_logo.jpg          # Store logo asset
├── templates/              # HTML header/banner fragments
└── pos.log                 # Application error and transaction log
```

---

## Note
The top **Workspace** bar is a demo role switcher intended for demonstration and operational testing; it does not enforce password authentication.
