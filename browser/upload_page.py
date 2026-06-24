from browser.base_page import BasePage
from locators.upload_locators import UploadLocators

import time


class UploadPage(BasePage):

    UPLOAD_DOCUMENT = (
        "button[data-sidebar='menu-button']:"
        "has-text('Upload Documents')"
    )

    FOLDER_INPUT = "#folder-upload"

    BROWSER_UPLOAD_BUTTON = (
        "button:has-text('Upload')"
    )

    ADD_TO_QUEUE = (
        "button:has-text('Add to Processing Queue')"
    )

    SCHEMA_CHECKBOX = (
        "div:has-text('Schema: Purchase Order') "
        "button[role='checkbox']"
    )

    PROCESS_SELECTED_BUTTON = (
        "button:has-text('Process Selected')"
    )

    PROCESSING_BUTTON = (
        "button:has-text('Processing...')"
    )

    VALIDATION_SEARCH_BOX = (
        "input[placeholder*='vendor name']"
    )

    VALIDATION_CHECKBOX = (
        "button[role='checkbox']"
    )

    EXPORT_BUTTON = (
        "button:has-text('Export')"
    )

    EXCEL_OPTION = (
        "div[role='menuitem']:has-text('Excel')"
    )
    VALIDATION_QUEUE_MENU = (
        "button[data-sidebar='menu-button']:has-text('Validation Queue')"
    )

    def open_upload_page(self):

        self.click(
            self.UPLOAD_DOCUMENT
        )

    def upload_folder(
            self,
            folder_path
    ):

        self.page.locator(
            self.FOLDER_INPUT
        ).set_input_files(
            folder_path
        )

        self.click(
            self.BROWSER_UPLOAD_BUTTON,
            timeout=60000
        )

        self.click(
            self.ADD_TO_QUEUE,
            timeout=60000
        )

    def select_schema(self):

        self.click(
            self.SCHEMA_CHECKBOX
        )

    def click_process_selected(self):

        self.click(
            self.PROCESS_SELECTED_BUTTON,
            timeout=60000
        )

    def wait_for_processing_completion(
            self,
            max_wait_minutes=120
    ):

        print(
            "Waiting for document "
            "processing to complete..."
        )

        start_time = time.time()

        while True:

            processing_count = (
                self.page.locator(
                    self.PROCESSING_BUTTON
                ).count()
            )

            if processing_count == 0:

                print(
                    "Processing Completed"
                )

                break

            elapsed_minutes = (
                time.time() - start_time
            ) / 60

            if elapsed_minutes > max_wait_minutes:

                raise Exception(
                    f"Processing exceeded "
                    f"{max_wait_minutes} minutes"
                )

            print(
                "Documents still processing..."
            )

            time.sleep(5)

    def get_processing_results(self):

        self.page.locator(
            UploadLocators.EXPAND_SCHEMA
        ).click()

        self.page.wait_for_timeout(
            2000
        )

        results = []

        document_rows = self.page.locator(
            "div.flex.items-center."
            "gap-3.p-3.border.rounded-lg"
        )

        row_count = document_rows.count()

        for i in range(row_count):

            row = document_rows.nth(i)

            try:

                file_name = row.locator(
                    "p.font-medium.truncate"
                ).inner_text()

                if row.locator(
                        "div:has-text('Processed')"
                ).count() > 0:

                    status = "Successful"

                elif row.locator(
                        "div:has-text('Error')"
                ).count() > 0:

                    status = "Failed"

                else:

                    status = "Unknown"

                file_name = (
                    file_name
                    .replace("gpt-4o", "")
                    .strip()
                )

                results.append({
                    "file_name": file_name,
                    "status": status
                })

            except Exception as e:

                print(
                    f"Error reading row: {e}"
                )

        return results

    def search_validation_document(
            self,
            file_name
    ):

        self.fill(
            self.VALIDATION_SEARCH_BOX,
            file_name
        )

        self.page.wait_for_timeout(
            3000
        )

    def select_first_validation_checkbox(
            self
    ):

        checkboxes = self.page.locator(
            self.VALIDATION_CHECKBOX
        )

        checkboxes.nth(1).click()

        self.page.wait_for_timeout(
            2000
        )

    def download_validation_excel(
            self,
            save_path
    ):

        with self.page.expect_download() as download_info:

            self.click(
                self.EXPORT_BUTTON
            )

            self.click(
                self.EXCEL_OPTION
            )

        download = (
            download_info.value
        )

        download.save_as(
            save_path
        )

        self.page.wait_for_timeout(
            2000
        )

    def open_validation_queue(self):

        self.click(
            self.VALIDATION_QUEUE_MENU
        )

        self.page.wait_for_timeout(
            3000
        )

    def get_first_document_id(
            self
    ):

        row = self.page.locator(
            "tbody tr"
        ).first

        document_id = (
            row.locator("td")
            .nth(1)
            .inner_text()
            .strip()
        )

        return document_id