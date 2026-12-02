import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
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

@pytest.mark.smoke
def test_contact_empty_form_shows_required_errors(page):
    """Goal: validate empty contact form.
    Precondition: all fields are empty.
    Expected: Subject and Message required errors appear.
    """

    # Bước 1: Mở trang Contact
    contact = ContactPage(page).open()

    # Bước 2: Nhấn Send khi chưa nhập dữ liệu
    contact.submit()

    # Bước 3: Kiểm tra lỗi Subject
    expect(
        contact.errors.filter(has_text="Subject is required")
    ).to_be_visible()

    # Bước 4: Kiểm tra lỗi Message
    expect(
        contact.errors.filter(has_text="Message is required")
    ).to_be_visible()

@pytest.mark.ui
def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: Toolshop only accepts an EMPTY attachment (0 bytes).
    Precondition: a non-empty .txt file.
    Expected: the message 'File should be empty.' and nothing is sent."""
    note = tmp_path / "note.txt"
    note.write_text("not empty")
    contact = ContactPage(page).open().fill_form(
        "QA", "Bot", "qa@example.com", "webmaster",
        "Automated test message that is long enough to pass validation.")
    contact.attach(note).submit()
    expect(contact.errors).to_contain_text(["File should be empty."])

@pytest.mark.regression
def test_account_logged_in_user_sees_own_name(logged_in_page):
    """Goal: reuse a saved login (storage_state, fixture auth_state in conftest.py).
    Precondition: the group's own account, logged in once per session.
    Expected: the account page opens with title "My account" and the menu shows "QA Bot"."""
    account = AccountPage(logged_in_page).open()
    expect(account.title).to_have_text("My account")
    expect(account.nav_menu).to_contain_text("QA Bot")