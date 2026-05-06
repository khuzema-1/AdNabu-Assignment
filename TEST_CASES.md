# Task 1: Test Cases — AdNabu Test Store

## A. Product Search

### TC-PS-01 | Valid keyword returns matching results | Positive

**Setup:** Store is unlocked and accessible.

**Steps:**
- Click the Search icon in the header
- Enter a valid keyword (e.g. `Snowboard`) and press Enter

**Expected:**
- Search results page loads at `/search?q=Snowboard`
- At least one product card matching the keyword is displayed
- Page heading reflects the search term

---

### TC-PS-02 | No results for unknown search term | Negative

**Setup:** Store is unlocked.

**Steps:**
- Click Search, enter a term that has no products (e.g. `xyznonexistent999`), press Enter

**Expected:**
- A "no results found" message is shown
- No product cards are rendered
- Page does not return a 4xx/5xx error

---

### TC-PS-03 | Special characters in search don't break the page | Edge

**Setup:** Store is unlocked.

**Steps:**
- Click Search, enter `<script>alert("xss")</script>`, press Enter

**Expected:**
- No JS alert fires
- Input is treated as plain text (escaped if reflected on page)
- Page loads normally with no results or unrelated results

---

## B. Add to Cart

### TC-AC-01 | In-stock product is added to cart | Positive

**Setup:** Store is unlocked; an in-stock product exists.

**Steps:**
- Search for a product and open its product page
- Confirm "Add to cart" button is enabled
- Click "Add to cart"

**Expected:**
- Cart drawer opens with the product listed (qty 1)
- Cart count badge in the header increments by 1
- Price in cart matches the product page price

---

### TC-AC-02 | Sold-out product cannot be added | Negative

**Setup:** A sold-out product exists in the store.

**Steps:**
- Navigate to the sold-out product page

**Expected:**
- "Add to cart" button is replaced with a disabled "Sold out" state
- Cart count does not change
- No item is added to the cart

---

### TC-AC-03 | Adding the same product twice merges quantity | Edge

**Setup:** Store is unlocked; an in-stock product exists.

**Steps:**
- Add a product to cart (cart count = 1)
- Navigate back to the same product page
- Click "Add to cart" again
- Open the cart

**Expected:**
- Product shows as qty 2 in a single line item (not two separate entries)
- Total price = unit price × 2
