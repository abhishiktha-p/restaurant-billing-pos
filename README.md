# Restaurant Order & Billing Application

A point-of-sale and food-ordering kiosk web app pairing a Python backend (`app.py`) with a dark-green, brass-accented ordering interface and live paper receipt (`templates/index.html`).

<img width="1901" height="897" alt="img" src="https://github.com/user-attachments/assets/19beab07-4c46-477f-a29f-47a6f2ce3ab5" />

## Features

- **Menu & Category Filtering:** Browse 8 items (`Pizza`, `Burger`, `Fries`, `Coke`, `Garlic Bread`, `Cold Coffee`, `Taco`, `Ice Cream`) with custom SVG artwork and filter by `All`, `Mains`, `Sides`, `Drinks`, or `Desserts`.
- **Sizes & Add-ons:** Configure item sizes and optional extras per card with live price updates in `₹` (`en-IN`) and keyboard shortcuts (`1–8` to add).
- **Live Paper Receipt:** Toggle between `Dine in` and `Take away`, adjust item quantities, and see real-time subtotals, discounts, and totals.
- **Promo Codes:** Supports `FIRST10` (`10%` off) and `COMBO` (`Rs. 60` off when `Burger`, `Fries`, and `Coke` are in the cart).
- **Clear with Undo & Mobile Bar:** Clear the order with a toast **Undo** action, and use the bottom summary bar on smaller screens to jump straight to the receipt.
- **Order Submission:** Sends order payloads (`mode`, `promo`, and line `items`) to `POST /api/order` and displays the returned `order_no` in the confirmation receipt modal.

## Tech Stack

- **Backend:** Python 3 (`app.py`)
- **Frontend:** HTML5, CSS3 (CSS Grid, Flexbox, custom properties, inline SVG, animations), Vanilla JavaScript (ES6+)
- **Typography:** Google Fonts (`Instrument Serif`, `Figtree`, `Courier Prime`)

## Getting Started

1. Open a terminal inside the `rest billing` folder.
2. Install the Python package(s) imported in `app.py` (for example, `pip install flask` if using Flask).
3. Run the server:
   ```bash
   python app.py
   ```
4. Open the local URL printed in the terminal in your browser.

## Project Structure

```text
rest billing/
├── app.py              # Python web server and /api/order endpoint
├── README.md           # Project documentation
└── templates/
    └── index.html      # Ordering kiosk UI, styles, SVGs, and cart logic
```

## Notes & Limitations

- Placing an order requires `app.py` to be running so `POST /api/order` can return a JSON response containing `order_no`; opening `templates/index.html` directly in a browser will not complete checkout.
- Google Fonts require network access on load; system font fallbacks are used offline.
