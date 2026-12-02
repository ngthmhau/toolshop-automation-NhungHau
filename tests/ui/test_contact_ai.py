import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
def test_contact_without_subject_shows_error(page):
    contact = ContactPage(page).open()
    contact.first_name.fill("QA")
    contact.last_name.fill("Student")
    contact.email.fill("qa@example.com")
    contact.message.fill("Please send product information.")
    contact.submit()
    expect(contact.errors.filter(has_text="Subject is required")).to_have_text(
        "Subject is required"
    )
