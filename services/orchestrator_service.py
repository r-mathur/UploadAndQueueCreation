import requests

from config import Config
from services.auth_service import (
    AuthService
)

class OrchestratorService:

    @staticmethod
    def get_headers():

        return {

            "Authorization":
                f"Bearer "
                f"{AuthService.get_access_token()}",

            "X-UIPATH-OrganizationUnitId":
                Config.ORGANIZATION_UNIT_ID,

            "Content-Type":
                "application/json"
        }

    @staticmethod
    def create_queue_item(
            customer_name,
            customer_folder_path,
            file_count,
            processing_date
    ):

        url = (
            f"{Config.ORCHESTRATOR_URL}"
            "/odata/Queues/"
            "UiPathODataSvc.AddQueueItem"
        )

        payload = {

            "itemData": {

                "Name":
                    Config.UPLOADER_QUEUE_NAME,

                "Priority":
                    "Normal",

                "Reference":
                    f"{processing_date}_"
                    f"{customer_name}",

                "SpecificContent": {

                    "Customer_Name":
                        customer_name,

                    "Customer_Folder_Path":
                        customer_folder_path,

                    "File_Count":
                        file_count,

                    "Processing_Date":
                        processing_date
                }
            }
        }

        response = requests.post(
            url=url,
            headers=OrchestratorService.get_headers(),
            json=payload
        )

        print(
            f"Status Code: "
            f"{response.status_code}"
        )

        print(
            response.text
        )

        return response.ok

    @staticmethod
    def get_queue_items():

        url = (
            f"{Config.ORCHESTRATOR_URL}"
            "/odata/QueueItems"
            "?$filter=Status eq 'New' and QueueDefinitionId eq 139974"
        )

        response = requests.get(
            url=url,
            headers=OrchestratorService.get_headers()
        )

        response.raise_for_status()

        return (
            response.json()
            .get(
                "value",
                []
            )
        )

    @staticmethod
    def set_transaction_success(
            queue_item_id
    ):
        url = (
            f"{Config.ORCHESTRATOR_URL}"
            "/odata/Queues/"
            "UiPathODataSvc.SetTransactionResult"
        )

        print("Succes: "+url)

        payload = {

            "transactionResult": {

                "QueueItemId":
                    queue_item_id,

                "Status":
                    "Successful"
            }
        }

        print("URL =", url)
        print("Payload =", payload)

        response = requests.post(
            url=url,
            headers=OrchestratorService.get_headers(),
            json=payload
        )

        print(
            f"Success Update: "
            f"{response.status_code}"
        )

        print(
            "Response Text =",
            response.text
        )

    @staticmethod
    def set_transaction_in_progress(
            queue_item_id
    ):
        url = (
            f"{Config.ORCHESTRATOR_URL}"
            f"/odata/QueueItems({queue_item_id})"
            "/UiPathODataSvc.SetTransactionProgress"
        )

        payload = {
            "progress": "Processing"
        }

        response = requests.post(
            url=url,
            headers=OrchestratorService.get_headers(),
            json=payload
        )

        print(
            "In Progress Status:",
            response.status_code
        )

        print(
            response.text
        )

    @staticmethod
    def start_transaction(queue_item):
        url = (
            f"{Config.ORCHESTRATOR_URL}"
            "/odata/Queues/"
            "UiPathODataSvc.StartTransaction"
        )

        payload = {
            "transactionData": {
                "Name": Config.UPLOADER_QUEUE_NAME,
                "Reference": queue_item["Reference"]
            }
        }

        response = requests.post(
            url=url,
            headers=OrchestratorService.get_headers(),
            json=payload
        )

        print(
            "Start Transaction Status:",
            response.status_code
        )

        print(
            response.text
        )

    @staticmethod
    def test_queue_item(queue_item_id):
        url = (
            f"{Config.ORCHESTRATOR_URL}"
            f"/odata/QueueItems({queue_item_id})"
        )

        response = requests.get(
            url=url,
            headers=OrchestratorService.get_headers()
        )

        print("STATUS =", response.status_code)
        print("BODY =", response.text)
