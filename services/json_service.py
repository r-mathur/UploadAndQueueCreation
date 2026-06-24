import os
import json
from urllib.parse import quote


class JsonService:

    @staticmethod
    def save_json_file(
            json_data,
            date_folder_path,
            file_name
    ):

        json_folder = os.path.join(
            date_folder_path,
            "JSON"
        )

        os.makedirs(
            json_folder,
            exist_ok=True
        )

        txt_file_name = (
            file_name
            .replace(".pdf", ".txt")
        )

        file_path = os.path.join(
            json_folder,
            txt_file_name
        )

        extraction_output = (
            json_data
            .get("extracted_data", {})
            .get("gpt_extraction_output", {})
        )

        with open(
                file_path,
                "w",
                encoding="utf-8"
        ) as file:

            json.dump(
                extraction_output,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(
            f"JSON Saved: {file_path}"
        )

    @staticmethod
    def build_raw_blob_name(
            document_id
    ):

        parts = document_id.split(
            "__"
        )

        return (
            f"{parts[0]}/"
            f"{parts[1]}/"
            f"{parts[2]}/"
            f"{parts[3]}"
        )

    @staticmethod
    def get_extraction_json(
            page,
            document_id,
            base_url
    ):

        security_group_id = (
            document_id.split(
                "__"
            )[0]
        )

        raw_blob_name = (
            JsonService.build_raw_blob_name(
                document_id
            )
        )

        encoded_document_id = quote(
            document_id,
            safe=""
        )

        encoded_raw_blob_name = quote(
            raw_blob_name,
            safe="/"
        )

        url = (
            f"{base_url}/document-data/"
            f"{encoded_document_id}"
            f"?raw_blob_name={encoded_raw_blob_name}"
            f"&security_group_id={security_group_id}"
        )

        print(
            f"Calling API: {url}"
        )

        response = (
            page.request.get(
                url
            )
        )

        if not response.ok:

            raise Exception(
                f"API Failed: "
                f"{response.status}"
            )

        return response.json()