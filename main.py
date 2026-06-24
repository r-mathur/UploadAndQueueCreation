import os
import time

from datetime import datetime

from browser.browser_manager import BrowserManager
from browser.login_page import LoginPage
from browser.upload_page import UploadPage

from services.folder_service import (
    FolderService
)
from services.tracker_service import TrackerService

from config import Config
from services.email_service import (
    EmailService
)
from services.json_service import (
    JsonService
)

from services.validation_excel_service import (
    ValidationExcelService
)

from services.orchestrator_service import (
    OrchestratorService
)


def main():

    browser = BrowserManager()

    page = browser.start_browser()

    login_page = LoginPage(page)

    upload_page = UploadPage(page)

    login_page.login_to_application()

    page.wait_for_load_state(
        "networkidle"
    )

    upload_page.open_upload_page()



    today_folder = datetime.now().strftime(
        "%d_%m_%Y"
    )

    customer_folders = (
        FolderService.get_customer_folders(
            Config.BASE_FOLDER_PATH
        )
    )

    for customer_folder in customer_folders:

        customer_name = os.path.basename(
            customer_folder
        )

        today_folder_path = os.path.join(
            customer_folder,
            today_folder
        )

        if not os.path.exists(
                today_folder_path
        ):
            continue

        customer_pdf_files = [

            file

            for file in os.listdir(
                today_folder_path
            )

            if file.lower().endswith(
                ".pdf"
            )
        ]

        OrchestratorService.create_queue_item(

            customer_name=customer_name,

            customer_folder_path=
            today_folder_path,

            file_count=len(
                customer_pdf_files
            ),

            processing_date=
            today_folder
        )





    queue_items = (
        OrchestratorService.get_queue_items()
    )

    for item in queue_items:
        print(
            item["Reference"]
        )


    for queue_item in queue_items:

        OrchestratorService.start_transaction(
            queue_item
        )

        print(queue_item)
        import json

        print(
            json.dumps(
                queue_item,
                indent=4
            )
        )

        specific_content = (
            queue_item[
                "SpecificContent"
            ]
        )

        customer_name = (
            specific_content[
                "Customer_Name"
            ]
        )
        customer_validation_folder = os.path.join(
            Config.VALIDATION_REPORT_PATH,
            today_folder,
            customer_name
        )

        os.makedirs(
            customer_validation_folder,
            exist_ok=True
        )

        validation_report_path = os.path.join(
            customer_validation_folder,
            f"{customer_name}_Report.xlsx"
        )


        today_folder_path = (
            specific_content[
                "Customer_Folder_Path"
            ]
        )

        today_folder = (
            specific_content[
                "Processing_Date"
            ]
        )

        print(
            f"Processing Customer: "
            f"{customer_name}"
        )

        print(
            f"Folder Path: "
            f"{today_folder_path}"
        )

        extraction_result_folder = os.path.join(
            today_folder_path,
            "Extraction_Result"
        )

        os.makedirs(
            extraction_result_folder,
            exist_ok=True
        )

        report_path = (
            TrackerService.create_tracker_file(
                today_folder_path
            )
        )

        print(
            f"Uploading Folder: "
            f"{today_folder_path}"
        )

        upload_page.upload_folder(
            today_folder_path
        )

        time.sleep(4)

        upload_page.select_schema()

        time.sleep(1)

        upload_page.click_process_selected()

        upload_page.wait_for_processing_completion()


        results = (
            upload_page.get_processing_results()
        )

        print(results)

        customer_pdf_files = [

            file

            for file in os.listdir(
                today_folder_path
            )

            if file.lower().endswith(".pdf")
        ]

        filtered_results = [

            item

            for item in results

            if item["file_name"] in customer_pdf_files
        ]

        for item in filtered_results:

            extraction_status = ""

            if item["status"] == "Failed":

                extraction_status = (
                    "Failed"
                )

            TrackerService.update_tracker(
                report_path=report_path,
                file_name=item["file_name"],
                upload_status=item["status"],
                extraction_status=extraction_status
            )

        successful_files = [

            item["file_name"]

            for item in filtered_results

            if item["status"] == "Successful"
        ]

        upload_page.open_validation_queue()

        page.wait_for_load_state(
            "networkidle"
        )

        for file in successful_files:
            print(
                f"Processing: {file}"
            )

            upload_page.page.locator(
                upload_page.VALIDATION_SEARCH_BOX
            ).fill("")

            upload_page.search_validation_document(
                file
            )

            document_id = (
                upload_page.get_first_document_id()
            )

            print(
                f"Document ID = "
                f"{document_id}"
            )

            json_data = (
                JsonService.get_extraction_json(
                    page=page,
                    document_id=document_id,
                    base_url=Config.DOCUMENT_DATA_URL
                )
            )

            JsonService.save_json_file(
                json_data=json_data,
                date_folder_path=today_folder_path,
                file_name=file
            )

            extraction_data = (
                json_data
                .get(
                    "extracted_data",
                    {}
                )
                .get(
                    "gpt_extraction_output",
                    {}
                )
            )

            excel_path = os.path.join(
                extraction_result_folder,
                file.replace(
                    ".pdf",
                    ".xlsx"
                )
            )

            ValidationExcelService.create_excel_if_not_exists(
                excel_path=validation_report_path,
                sheet_name="Validation"
            )

            ValidationExcelService.append_row(
                excel_path=validation_report_path,
                sheet_name="Validation",
                file_name=file,
                cust_name=customer_name,
                file_path=os.path.join(
                    today_folder_path,
                    file
                ),
                extraction_data=extraction_data
            )

            TrackerService.update_tracker(
                report_path=report_path,
                file_name=file,
                upload_status="Successful",
                extraction_status="Successful"
            )

            print(
                f"Saved: {excel_path}"
            )

            time.sleep(2)

        upload_page.open_upload_page()

        OrchestratorService.set_transaction_success(
            queue_item["Id"]
        )

    print(
        f"Validation Report Path: "
        f"{validation_report_path}"
    )

    print(
        f"File Exists: "
        f"{os.path.exists(validation_report_path)}"
    )

    try:

        EmailService.send_email(

            to_emails=[

                "rishabh.mathur.ext@mksinst.com"
            ],

            subject=(
                f"PO Processing Completed - "
                f"{today_folder}"
            ),



            body=(

                "Hi Team,\n\n"

                "PO Processing has completed "
                "successfully.\n\n"

                "Validation Report Location:\n\n"

                f"{os.path.dirname(validation_report_path)}\n\n"

                "Please review the Validation "
                "Report for document validation.\n\n"

                "Regards,\n"
                "PO Automation Script"
            ),

            attachment_path=None

        )

    except Exception as e:

        print(

            f"Email Sending Failed: {e}"

        )

    browser.close_browser()


if __name__ == "__main__":

    main()