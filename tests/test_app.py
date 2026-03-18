from playwright.sync_api import Page, expect

# Tests for your routes go here

def test_get_listings(page, test_web_address, db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listings")
    li_tags = page.locator("li")
    expect(li_tags).to_have_text([
        "35 Windsor Avenue",
        "45 Buckingham Palace",
        "21 Carnaby Way"
    ])


"""
The page returned by GET /listings should contain a link for each listing listed.
It should link to /listings/<id>, where <id> is the corresponding listing's id. 
That page should then show information about the specific listing.
"""
def test_visit_album_show_page(page, test_web_address, db_connection):
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listings")
    page.click("text='35 Windsor Avenue'")
    h1_tag = page.locator("h1")
    expect(h1_tag).to_have_text("Listing: 35 Windsor Avenue")
    description_tag = page.locator("#t-description")
    expect(description_tag).to_have_text("Description: Nice house next to beach")
    price_per_night_tag = page.locator("#t-price_per_night")
    expect(price_per_night_tag).to_have_text("Price: 110.25")
    available_from_tag = page.locator("#t-available_from")
    expect(available_from_tag).to_have_text("Available from: 2026-03-16")
    available_to_tag = page.locator("#t-available_to")
    expect(available_to_tag).to_have_text("Available to: 2026-03-26")
    

"""
The page returned by POST 
"""
def test_create_listing(page, test_web_address, db_connection):
    page.set_default_timeout(1000)
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listings")
    page.click('text="Add New Listing"')

    page.fill("input[name='name']", "Test Listing")
    page.fill("input[name='description']", "Test description")
    page.fill("input[name='price_per_night']", "100.00")
    page.fill("input[name='available_from']", "2026-04-01")
    page.fill("input[name='available_to']", "2026-04-25")
    page.click('text="Create Listing"')

    h1_tag = page.locator("h1")
    expect(h1_tag).to_have_text("Listing: Test Listing")
    description_tag = page.locator("#t-description")
    expect(description_tag).to_have_text("Description: Test description")
    price_per_night_tag = page.locator("#t-price_per_night")
    expect(price_per_night_tag).to_have_text("Price: 100.00")
    available_from_tag = page.locator("#t-available_from")
    expect(available_from_tag).to_have_text("Available from: 2026-04-01")
    available_to_tag = page.locator("#t-available_to")
    expect(available_to_tag).to_have_text("Available to: 2026-04-25")


# """
# We can render the index page
# """
# def test_get_index(page, test_web_address):
#     # We load a virtual browser and navigate to the /index page
#     page.goto(f"http://{test_web_address}/index")

#     # We look at the <p> tag
#     p_tag = page.locator("p")

#     # We assert that it has the text "This is the homepage."
#     expect(p_tag).to_have_text("This is the homepage.")


