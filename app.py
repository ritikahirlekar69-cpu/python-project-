import streamlit as st

MAX_ITEMS = 50

# Keep data while the app is open
if "items" not in st.session_state:
    data = [
        (101, "Notebook", 40.0, 50), (102, "Pen", 10.0, 100),
        (103, "Pencil", 5.0, 100), (104, "Eraser", 5.0, 50),
        (105, "Sharpener", 8.0, 50), (106, "Scale", 10.0, 40),
        (107, "Marker", 25.0, 30), (108, "File", 20.0, 40),
        (109, "Drawing Book", 60.0, 25), (110, "Colour Pencils", 80.0, 20),
    ]
    st.session_state["items"] = [
        {"id": i, "name": n, "price": p, "quantity": q} for i, n, p, q in data
    ]
    st.session_state["total_sales"] = 0
    st.session_state["total_revenue"] = 0.0

items = st.session_state["items"]


def find_item(item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def choose_item():
    item_id = st.number_input("Enter Item ID", min_value=1, value=101, step=1)
    item = find_item(item_id)
    if item is None:
        st.error("Item not found!")
    else:
        st.write(f"**{item['name']}** | Price: Rs. {item['price']:.2f} | Stock: {item['quantity']}")
    return item


st.title("Stationery Shop Management System")
choice = st.selectbox("Menu", [
    "Display Items", "Add New Item", "Search Item",
    "Purchase Item", "Update Stock", "Sales Summary",
])

if choice == "Display Items":
    st.table([
        {"ID": i["id"], "Name": i["name"],
         "Price (Rs.)": f"{i['price']:.2f}", "Stock": i["quantity"]}
        for i in items
    ])

elif choice == "Add New Item":
    item_id = st.number_input("Item ID", min_value=1, value=111, step=1)
    name = st.text_input("Item Name")
    price = st.number_input("Item Price", min_value=0.0, step=1.0)
    quantity = st.number_input("Item Quantity", min_value=0, step=1)
    if st.button("Add Item"):
        if len(items) >= MAX_ITEMS:
            st.error("Inventory is full!")
        elif find_item(item_id) is not None:
            st.error("Item ID already exists!")
        elif not name.strip():
            st.error("Please enter an item name.")
        else:
            items.append({"id": item_id, "name": name.strip(),
                          "price": price, "quantity": quantity})
            st.success("Item added successfully!")

elif choice == "Search Item":
    if choose_item() is not None:
        st.success("Item Found!")

elif choice == "Purchase Item":
    item = choose_item()
    if item is not None:
        quantity = st.number_input("Quantity to Purchase", min_value=1, step=1)
        if st.button("Purchase"):
            if quantity > item["quantity"]:
                st.error("Insufficient Stock!")
            else:
                bill = item["price"] * quantity
                item["quantity"] -= quantity
                st.session_state["total_sales"] += 1
                st.session_state["total_revenue"] += bill
                st.success("Purchase Successful!")
                st.subheader("Customer Bill")
                st.write(f"Item Name: {item['name']}")
                st.write(f"Quantity: {quantity}")
                st.write(f"Price: Rs. {item['price']:.2f}")
                st.write(f"**Total Bill: Rs. {bill:.2f}**")
                st.write(f"Remaining Stock: {item['quantity']}")

elif choice == "Update Stock":
    item = choose_item()
    if item is not None:
        quantity = st.number_input("New Stock Quantity", min_value=0, step=1)
        if st.button("Update Stock"):
            item["quantity"] = quantity
            st.success(f"Stock Updated Successfully! New stock: {quantity}")

elif choice == "Sales Summary":
    st.metric("Total Transactions", st.session_state["total_sales"])
    st.metric("Total Revenue", f"Rs. {st.session_state['total_revenue']:.2f}")
