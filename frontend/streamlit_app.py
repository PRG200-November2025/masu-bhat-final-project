import streamlit as st
import json
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "backend"))

from backend.price_fetcher import get_live_prices
from backend.email_alert import send_email

WATCHLIST_FILE = os.path.join(os.path.dirname(__file__), "..", "backend", "watchlist.json")
USER_EMAIL = "yourgmail@gmail.com" 

os.makedirs(os.path.dirname(WATCHLIST_FILE), exist_ok=True)


def load_watchlist():
    """Load watchlist from JSON file safely."""
    if not os.path.exists(WATCHLIST_FILE):
        return []
    try:
        with open(WATCHLIST_FILE, "r") as f:
            return json.load(f)
    except Exception as e:
        st.error(f"Error loading watchlist: {e}")
        return []

def save_watchlist(data):
    """Save watchlist to JSON file safely."""
    try:
        with open(WATCHLIST_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        st.error(f"Error saving watchlist: {e}")

#Streamlit UI 
st.set_page_config(page_title="NEPSE Stock Alert", layout="centered")
st.title("📈 NEPSE Stock Watchlist & Email Alert")

# Load watchlist
watchlist = load_watchlist()

# Live data cache
if "live_data" not in st.session_state:
    st.session_state["live_data"] = get_live_prices()
live_data = st.session_state["live_data"]

# Refresh button
if st.button("🔄 Refresh Prices"):
    st.session_state["live_data"] = get_live_prices()
    st.success("Prices updated!")
    live_data = st.session_state["live_data"]

# Add stock form
st.subheader("➕ Add Stock to Watchlist")
with st.form("add_form"):
    symbol = st.text_input("Stock Symbol (e.g. NABIL)").upper()
    target_price = st.number_input("Target Price", min_value=1.0)
    submitted = st.form_submit_button("Add Stock")

    if submitted and symbol:
        if any(stock["symbol"] == symbol for stock in watchlist):
            st.warning(f"{symbol} is already in your watchlist!")
        else:
            watchlist.append({
                "symbol": symbol,
                "target": float(target_price),
                "alert_sent": False
            })
            save_watchlist(watchlist)
            st.success(f"{symbol} added successfully!")

#Display watchlist
st.divider()
st.subheader("📋 Watchlist")

if not watchlist:
    st.info("No stocks in watchlist")
else:
    # Sort watchlist alphabetically
    watchlist = sorted(watchlist, key=lambda x: x["symbol"])

    for i, stock in enumerate(watchlist):
        symbol = stock["symbol"]
        target = stock["target"]
        current = live_data.get(symbol)

        # Convert price to float safely
        try:
            current = float(current)
        except (TypeError, ValueError):
            current = None

        col1, col2, col3, col4 = st.columns(4)
        col1.write(symbol)
        col2.write(f"Target: {target}")

        if current is not None:
            col3.write(f"Current: {current}")

            # Send email alert if target reached
            if current >= target and not stock.get("alert_sent", False):
                try:
                    send_email(
                        USER_EMAIL,
                        f"{symbol} Target Reached",
                        f"{symbol} has reached {current}"
                    )
                    stock["alert_sent"] = True
                    save_watchlist(watchlist)
                    st.success(f"📧 Alert sent for {symbol}")
                except Exception as e:
                    st.error(f"Failed to send email: {e}")
        else:
            col3.write("Price N/A")

        # Delete stock button
        if col4.button("❌ Delete", key=f"delete_{i}"):
            watchlist.pop(i)
            save_watchlist(watchlist)
            st.success(f"{symbol} removed from watchlist")
