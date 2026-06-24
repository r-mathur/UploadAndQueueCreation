from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="msedge",
        headless=False
    )

    page = browser.new_page()

    page.goto(
        "https://cloud.uipath.com/mksintruments/MKS/orchestrator_/swagger/index.html"
    )

    page.wait_for_load_state(
        "networkidle"
    )

    page.wait_for_timeout(5000)

    # Top Authorize
    page.get_by_role(
        "button",
        name="Authorize"
    ).first.click()

    print(
        "Top Authorize Clicked"
    )

    page.wait_for_timeout(2000)

    # If already authorized
    if page.get_by_role(
            "button",
            name="Logout"
    ).count() > 0:

        print(
            "Already Authorized"
        )

        page.get_by_role(
            "button",
            name="Logout"
        ).click()

        page.wait_for_timeout(2000)

        page.get_by_role(
            "button",
            name="Authorize"
        ).first.click()

        page.wait_for_timeout(2000)

    # Popup Authorize
    page.get_by_role(
        "button",
        name="Authorize"
    ).nth(1).click()

    print(
        "Popup Authorize Clicked"
    )

    page.wait_for_timeout(5000)

    # UiPath Login Page
    page.get_by_role(
        "button",
        name="Continue with Microsoft"
    ).click()

    print(
        "Microsoft Login Clicked"
    )

    page.wait_for_timeout(8000)

    print(
        "Current URL:",
        page.url
    )

    try:

        page.get_by_text(
            "Use another account"
        ).click(
            timeout=3000
        )

        print(
            "Clicked Use Another Account"
        )

    except:

        print(
            "Account Picker Not Shown"
        )

    page.wait_for_timeout(5000)

    print(
        "After Account Selection URL:",
        page.url
    )

    input(
        "\nPress Enter to close..."
    )

    browser.close()