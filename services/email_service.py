import os
import base64
import requests

from msal import ConfidentialClientApplication

from config import Config


class EmailService:

    @staticmethod
    def get_access_token():

        app = (
            ConfidentialClientApplication(

                client_id=(
                    Config.CLIENT_ID
                ),

                client_credential=(
                    Config.CLIENT_SECRET
                ),

                authority=(
                    f"https://login.microsoftonline.com/"
                    f"{Config.TENANT_ID}"
                )
            )
        )

        token_response = (
            app.acquire_token_for_client(
                scopes=[
                    "https://graph.microsoft.com/.default"
                ]
            )
        )

        if "access_token" not in token_response:

            raise Exception(
                f"Token Error:\n"
                f"{token_response}"
            )

        return token_response[
            "access_token"
        ]

    @staticmethod
    def send_email(
            to_emails,
            subject,
            body,
            attachment_path=None
    ):

        access_token = (
            EmailService.get_access_token()
        )

        message = {

            "subject": subject,

            "body": {

                "contentType": "Text",

                "content": body
            },

            "toRecipients": [

                {
                    "emailAddress": {
                        "address": email
                    }
                }

                for email in to_emails
            ]
        }

        if attachment_path:
            attachment_name = os.path.basename(
                attachment_path
            )

            with open(
                    attachment_path,
                    "rb"
            ) as file:
                attachment_content = (
                    base64.b64encode(
                        file.read()
                    ).decode("utf-8")
                )

            message["attachments"] = [

                {
                    "@odata.type":
                        "#microsoft.graph.fileAttachment",

                    "name":
                        attachment_name,

                    "contentBytes":
                        attachment_content
                }
            ]

        email_payload = {

            "message": message,

            "saveToSentItems": "true"
        }

        response = requests.post(

            (
                f"https://graph.microsoft.com/v1.0/"
                f"users/{Config.SENDER_EMAIL}/sendMail"
            ),

            headers={

                "Authorization":
                    f"Bearer {access_token}",

                "Content-Type":
                    "application/json"
            },

            json=email_payload
        )

        if response.status_code == 202:

            print(
                "Email Sent Successfully"
            )

        else:

            print(
                response.text
            )

            raise Exception(
                "Failed to send email"
            )