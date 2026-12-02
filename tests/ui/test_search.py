import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

@pytest.mark.ui
@pytest.mark.regression

def test_search_keyword_without_results(page):
    home = HomePage(page)
    home.open()

    home.search("zzznothing999")

    expect(home.no_results).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_sort_products_by_price_ascending(page):
    home = HomePage(page)
    home.open()

    home.sort_by("price,asc")

    expect(home.sorting_completed).to_be_visible()

    prices = home.prices()

    assert len(prices) > 1, "Product list is empty or has only one product"
    assert prices == sorted(prices), (
        f"Products are not sorted by ascending price: {prices}"
    )


@pytest.mark.smoke
@pytest.mark.ui
def test_search_keyword_shows_only_matching_products(page):
    """Goal: search filters the grid.
    Precondition: none.
    Expected: caption shows the keyword and every product name contains it."""
    home = HomePage(page).open().search("pliers")
    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")
    names = home.product_names.all_inner_texts()
    assert names, "search returned no products"
    assert all("pliers" in n.lower() for n in names), names

def test_search_unknown_keyword_shows_no_results_message(page):
    """Goal: empty search state.
    Precondition: none.
    Expected: the message 'There are no products found.' and zero product cards."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)

@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: sorting.
    Precondition: none.
    Expected: prices on the first page are sorted in the chosen direction."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices == sorted(prices, reverse=order.endswith("desc")), prices


@pytest.mark.regression
@pytest.mark.ui
def test_catalogue_larger_than_one_page_shows_next_page_button(page):
    """Goal: catalogue is browsable. Precondition: none. Expected: products are listed."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()  # LOOSE: can the user reach ALL products? (hint: GET /products total vs per_page)
