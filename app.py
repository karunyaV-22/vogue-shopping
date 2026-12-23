
import streamlit as st
import requests
import pandas as pd

# PAGE CONFIGURATION
st.set_page_config(
    page_title="VOGUE | Luxury Fashion",
    page_icon="👗",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

# CUSTOM CSS
st.markdown("""
<style>

.stApp {
    background-color: #F7F5F0;
    color: #171717;
}

[data-testid="stSidebar"] {
    background-color: #E9E1D5;
}

h1, h2, h3 {
    color: #171717;
    font-family: Georgia, serif;
}

.brand {
    font-family: Georgia, serif;
    font-size: 48px;
    letter-spacing: 12px;
    text-align: center;
    font-weight: bold;
    color: #171717;
}

.tagline {
    text-align: center;
    letter-spacing: 5px;
    font-size: 11px;
    color: #827565;
}

.hero {
    background-color: #E9E1D5;
    padding: 55px 30px;
    text-align: center;
    margin-top: 20px;
    border-radius: 4px;
}

.hero h1 {
    font-size: 48px;
}

.hero p {
    font-size: 16px;
    letter-spacing: 2px;
}

div.stButton > button {
    background-color: #171717;
    color: white;
    border-radius: 0px;
    border: none;
    padding: 10px 25px;
}

div.stButton > button:hover {
    background-color: #827565;
    color: white;
}

.product-name {
    font-family: Georgia, serif;
    font-size: 19px;
    font-weight: bold;
}

.price {
    font-size: 16px;
    color: #827565;
}

.footer {
    text-align: center;
    padding: 30px;
    letter-spacing: 3px;
    color: #827565;
}

</style>
""", unsafe_allow_html=True)


# PRODUCT IMAGES
product_images = {
    "1": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=600",
    "2": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=600",
    "3": "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=600"
}


# FETCH PRODUCTS FROM BACKEND
def fetch_products():

    try:
        response = requests.get(
            f"{API_URL}/products",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:

        st.error(f"Backend connection failed: {e}")

        return {}


# SIDEBAR
st.sidebar.markdown("# VOGUE")
st.sidebar.caption("CONTEMPORARY FASHION")

menu = st.sidebar.radio(
    "EXPLORE",
    [
        "Home",
        "Shop Collection",
        "Shopping Cart",
        "Search Products",
        "Admin Dashboard"
    ]
)


# HOME PAGE
if menu == "Home":

    st.markdown(
        '<div class="brand">V O G U E</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="tagline">THE ART OF MODERN DRESSING</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="hero">
        <p>THE NEW COLLECTION · 2026</p>
        <h1>Elegance in Every Detail.</h1>
        <p>Discover pieces that define your individuality.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("## Curated For You")

    st.caption("A considered collection of modern essentials.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?w=600",
            use_container_width=True
        )
        st.markdown("### WOMENSWEAR")

    with col2:
        st.image(
            "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=600",
            use_container_width=True
        )
        st.markdown("### NEW ARRIVALS")

    with col3:
        st.image(
            "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=600",
            use_container_width=True
        )
        st.markdown("### EVERYDAY LUXURY")

    st.divider()

    st.markdown("## New Arrivals")

    products = fetch_products()

    if products:

        columns = st.columns(3)

        for index, (product_id, product) in enumerate(products.items()):

            with columns[index % 3]:

                image = product_images.get(
                    str(product_id),
                    "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=600"
                )

                st.image(image, use_container_width=True)

                st.markdown(
                    f"**{product['name']}**"
                )

                st.caption(product["category"])

                st.write(f"₹{product['price']:,}")




# SHOP COLLECTION
elif menu == "Shop Collection":

    st.title("The Collection")
    st.caption("TIMELESS PIECES. CONTEMPORARY STYLE.")

    products = fetch_products()

    if products:

        columns = st.columns(3)

        for index, (product_id, product) in enumerate(products.items()):

            with columns[index % 3]:

                image = product_images.get(
                    str(product_id),
                    "https://images.unsplash.com/photo-1483985988355-763728e1935b?w=600"
                )

                st.image(image, use_container_width=True)

                st.markdown(f"### {product['name']}")
                st.caption(product["category"])
                st.markdown(f"**₹{product['price']:,}**")
                st.caption(f"Available stock: {product['stock']}")

                if st.button("Add to Cart", key=f"cart_{product_id}"):

                    if "cart" not in st.session_state:
                        st.session_state.cart = {}

                    if product_id in st.session_state.cart:
                        st.session_state.cart[product_id]["quantity"] += 1

                    else:
                        st.session_state.cart[product_id] = {
                            "name": product["name"],
                            "price": product["price"],
                            "quantity": 1
                        }

                    st.success(f"{product['name']} added to cart!")

# SHOPPING CART
elif menu == "Shopping Cart":

    st.title("Your Shopping Bag")

    cart = st.session_state.get("cart", {})

    if not cart:

        st.info("Your shopping bag is empty. Explore our collection!")

    else:

        total = 0

        for product_id, item in list(cart.items()):

            col1, col2, col3, col4, col5 = st.columns([3, 1, 1, 1, 1])

            with col1:
                st.write(f"**{item['name']}**")
                st.caption(f"₹{item['price']:,} each")

            with col2:
                st.write(f"Quantity: {item['quantity']}")

            with col3:
                if st.button("+", key=f"plus_{product_id}"):

                    st.session_state.cart[product_id]["quantity"] += 1
                    st.rerun()

            with col4:
                if st.button("-", key=f"minus_{product_id}"):

                    if item["quantity"] > 1:
                        st.session_state.cart[product_id]["quantity"] -= 1
                    else:
                        del st.session_state.cart[product_id]

                    st.rerun()

            with col5:
                if st.button("Remove", key=f"remove_{product_id}"):

                    del st.session_state.cart[product_id]
                    st.rerun()

            subtotal = item["price"] * item["quantity"]

            total += subtotal

            st.write(f"Subtotal: ₹{subtotal:,}")

            st.divider()

        st.subheader(f"Total Amount: ₹{total:,}")

# SEARCH PRODUCTS
elif menu == "Search Products":

    st.title("Find Your Style")

    search = st.text_input(
        "Search our collection",
        placeholder="Search dresses, shirts, jeans..."
    )

    products = fetch_products()

    if search:

        found = False

        for product_id, product in products.items():

            if search.lower() in product["name"].lower():

                st.subheader(product["name"])

                st.write(f"Category: {product['category']}")

                st.write(f"Price: ₹{product['price']:,}")

                found = True

        if not found:
            st.warning("No matching products found.")


# ADMIN DASHBOARD
elif menu == "Admin Dashboard":

    st.title("Store Management")

    products = fetch_products()

    if products:

        total_products = len(products)

        total_stock = sum(
            product["stock"]
            for product in products.values()
        )

        inventory_value = sum(
            product["price"] * product["stock"]
            for product in products.values()
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Products", total_products)

        col2.metric("Total Stock", total_stock)

        col3.metric(
            "Inventory Value",
            f"₹{inventory_value:,}"
        )

        st.divider()

        st.subheader("Product Inventory")

        df = pd.DataFrame.from_dict(
            products,
            orient="index"
        )

        df.index.name = "Product ID"

        st.dataframe(
            df,
            use_container_width=True
        )


# FOOTER
st.divider()

st.markdown(
    '<div class="footer">V O G U E · STYLE IS FOREVER</div>',
    unsafe_allow_html=True
)
