
const API_URL = "/api/cart/";

const $ = (selector) => document.querySelector(selector);

let bag = [];


// Price ko number mein convert karna
function parsePrice(value) {

    if (typeof value === "number") {
        return Number.isFinite(value) ? value : 0;
    }

    const cleaned = String(value ?? 0).replace(/[₹,\s]/g, "");
    const price = Number(cleaned);

    return Number.isFinite(price) ? price : 0;
}


// Price display format
function cash(value) {
    return "₹" + parsePrice(value).toLocaleString("en-IN");
}


// Notification
function toast(message) {

    const toastBox = $("#toast");

    if (!toastBox) return;

    toastBox.textContent = message;
    toastBox.classList.add("show");

    clearTimeout(toast.timer);

    toast.timer = setTimeout(() => {
        toastBox.classList.remove("show");
    }, 1900);
}


// Open cart drawer
function openBag() {

    $("#bagDrawer")?.classList.add("open");
    $("#bagOverlay")?.classList.add("visible");

    document.body.classList.add("bag-open");
}


// Close cart drawer
function closeBag() {

    $("#bagDrawer")?.classList.remove("open");
    $("#bagOverlay")?.classList.remove("visible");

    document.body.classList.remove("bag-open");
}


// Display cart products
function render() {

    const count = bag.reduce(
        (total, item) => total + Number(item.quantity || 0),
        0
    );

    if ($("#cartCount")) {
        $("#cartCount").textContent = count;
    }

    if ($("#sideBagCount")) {
        $("#sideBagCount").textContent = count;
    }

    if ($("#drawerCount")) {
        $("#drawerCount").textContent = `(${count})`;
    }

    if ($("#bagItems")) {

        $("#bagItems").innerHTML = bag.length

            ? bag.map(item => `
                <article class="bag-item">

                    <img
                        src="${item.image || ''}"
                        alt="${item.name || 'Product'}"
                    >

                    <div class="bag-item-info">

                        <h3>${item.name || "Product"}</h3>

                        <strong>${cash(item.price)}</strong>

                        <div class="quantity">

                            <button
                                data-act="minus"
                                data-id="${item.product_id}"
                            >−</button>

                            <span>${item.quantity}</span>

                            <button
                                data-act="plus"
                                data-id="${item.product_id}"
                            >＋</button>

                        </div>

                    </div>

                    <button
                        class="remove-item"
                        data-act="remove"
                        data-id="${item.product_id}"
                    >×</button>

                </article>
            `).join("")

            : `
                <div class="bag-empty">
                    <span>♧</span>
                    <h3>Your bag is empty</h3>
                    <p>Add products you love and they’ll appear here.</p>
                </div>
            `;
    }

    // Calculate subtotal
    const total = bag.reduce(
        (sum, item) =>
            sum + parsePrice(item.price) * Number(item.quantity || 0),
        0
    );

    if ($("#bagTotal")) {
        $("#bagTotal").textContent = cash(total);
    }
}


// Load cart from database
async function loadCart() {

    try {

        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Cart could not be loaded");
        }

        const data = await response.json();

        bag = (data.cart || []).map(item => ({
            ...item,
            product_id: Number(item.product_id),
            quantity: Number(item.quantity || 1),
            price: item.price ?? item.product_price ?? 0
        }));

        render();

    } catch (error) {

        console.error("Cart loading error:", error);
        toast("Unable to load cart");

    }
}


// Add product to cart
async function addToBag(productId) {

    try {

        const response = await fetch(
            `${API_URL}${productId}`,
            {
                method: "POST"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Unable to add product");
        }

        await loadCart();

        openBag();

        toast("Product added to your bag!");

    } catch (error) {

        console.error(error);
        toast(error.message);

    }
}


// Update product quantity
async function updateQuantity(productId, quantity) {

    try {

        const response = await fetch(
            `${API_URL}${productId}`,
            {
                method: "PUT",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    quantity: quantity
                })
            }
        );

        if (!response.ok) {

            const data = await response.json();

            throw new Error(
                data.detail || "Quantity update failed"
            );

        }

        await loadCart();

    } catch (error) {

        console.error(error);
        toast(error.message);

    }
}


// Remove product from cart
async function removeFromBag(productId) {

    try {

        const response = await fetch(
            `${API_URL}${productId}`,
            {
                method: "DELETE"
            }
        );

        if (!response.ok) {
            throw new Error("Unable to remove product");
        }

        await loadCart();

        toast("Product removed");

    } catch (error) {

        console.error(error);
        toast(error.message);

    }
}


// Add to Bag buttons
document.querySelectorAll(".add-btn").forEach(button => {

    button.addEventListener("click", () => {

        const productId = button.dataset.id;

        if (!productId) {
            toast("Product ID missing");
            return;
        }

        addToBag(productId);

    });

});


// Cart drawer buttons
$("#openBag")?.addEventListener("click", openBag);
$("#sideBag")?.addEventListener("click", openBag);
$("#closeBag")?.addEventListener("click", closeBag);
$("#continueShopping")?.addEventListener("click", closeBag);
$("#bagOverlay")?.addEventListener("click", closeBag);


// Escape key
document.addEventListener("keydown", event => {

    if (event.key === "Escape") {
        closeBag();
    }

});


// Quantity and Remove buttons
$("#bagItems")?.addEventListener("click", event => {

    const button = event.target.closest("[data-act]");

    if (!button) return;

    const productId = Number(button.dataset.id);

    const item = bag.find(
        x => Number(x.product_id) === productId
    );

    if (!item) return;

    if (button.dataset.act === "plus") {

        updateQuantity(
            productId,
            item.quantity + 1
        );

    }

    else if (button.dataset.act === "minus") {

        if (item.quantity > 1) {

            updateQuantity(
                productId,
                item.quantity - 1
            );

        } else {

            removeFromBag(productId);

        }

    }

    else if (button.dataset.act === "remove") {

        removeFromBag(productId);

    }

});


// Continue to Checkout button
$("#checkoutBtn")?.addEventListener("click", () => {

    if (bag.length === 0) {

        toast("Your bag is empty.");
        return;

    }

    window.location.href = "/checkout";

});


// Category slider
$("#catLeft")?.addEventListener("click", () => {

    $("#categoryTrack")?.scrollBy({
        left: -420,
        behavior: "smooth"
    });

});


$("#catRight")?.addEventListener("click", () => {

    $("#categoryTrack")?.scrollBy({
        left: 420,
        behavior: "smooth"
    });

});


// Category filter
function filter(category) {

    let visibleCount = 0;

    document.querySelectorAll(".product-card").forEach(card => {

        const matches =
            category === "All" ||
            card.dataset.category?.toLowerCase() ===
            category.toLowerCase();

        card.hidden = !matches;

        if (matches) {
            visibleCount++;
        }

    });

    if ($("#emptyState")) {
        $("#emptyState").hidden = visibleCount > 0;
    }

    document.querySelectorAll(".category").forEach(button => {

        button.classList.toggle(
            "active",
            button.dataset.category === category
        );

    });

}


// Category buttons
document.querySelectorAll(".category").forEach(button => {

    button.addEventListener("click", () => {

        filter(button.dataset.category);

        $("#products")?.scrollIntoView({
            behavior: "smooth"
        });

    });

});


// Show all products
$("#showAll")?.addEventListener("click", () => {
    filter("All");
});


// Search products
$("#searchForm")?.addEventListener("submit", event => {

    event.preventDefault();

    const query = $("#searchInput").value.trim().toLowerCase();

    let visibleCount = 0;

    document.querySelectorAll(".product-card").forEach(card => {

        const name = card.dataset.name || "";
        const category = card.dataset.category || "";

        const matches =
            name.toLowerCase().includes(query) ||
            category.toLowerCase().includes(query);

        card.hidden = !matches;

        if (matches) {
            visibleCount++;
        }

    });

    if ($("#emptyState")) {
        $("#emptyState").hidden = visibleCount > 0;
    }

    $("#products")?.scrollIntoView({
        behavior: "smooth"
    });

});


// Newsletter
$("#newsletterForm")?.addEventListener("submit", event => {

    event.preventDefault();

    toast("Thanks for subscribing to GIR updates!");

    event.target.reset();

});


// Side navigation on scroll
window.addEventListener("scroll", () => {

    $("#sideNav")?.classList.toggle(
        "visible",
        window.scrollY > 280
    );

}, {
    passive: true
});


// Load cart when website opens
loadCart();
