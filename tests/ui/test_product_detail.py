import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.regression
def test_product_detail_displays_correct_name_and_price(page):
    home = HomePage(page)
    home.open()

    product = home.open_product("Hammer")

    # Kiểm tra tên sản phẩm
    expect(product.name).to_be_visible()
    assert product.get_name() == "Hammer"

    # Kiểm tra giá sản phẩm
    expect(product.unit_price).to_be_visible()

    price = product.price()
    assert price > 0

def test_product_add_quantity_three_updates_cart_badge(page):
    """Goal: add-to-cart uses the chosen quantity.
    Precondition: product 'Claw Hammer' exists.
    Expected: toast 'Product added to shopping cart' and the cart badge shows 3."""
    product = HomePage(page).open().open_product("Claw Hammer")
    expect(product.name).to_have_text("Claw Hammer")
    product.add_to_cart(quantity=3)
    expect(product.toast).to_contain_text("Product added to shopping cart")
    expect(product.cart_quantity).to_have_text("3")

@pytest.mark.regression
@pytest.mark.ui
def test_product_add_to_cart_shows_success_message(page):
    """Goal: user gets feedback after add-to-cart. Precondition: none. Expected: a toast appears."""
    product = HomePage(page).open().open_product("Combination Pliers").add_to_cart()
    expect(product.toast.first).to_be_visible()  # LOOSE: what does the toast say?


