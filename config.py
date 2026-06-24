from dotenv import load_dotenv

import os


load_dotenv()


class Config:

    BASE_URL = os.getenv("MKS_URL") # Url of MKS Document Understanding

    USERNAME = os.getenv("MKS_USERNAME") # User name of MKS DU Portal

    PASSWORD = os.getenv("MKS_PASSWORD") # Password of MKS DU Portal

    HEADLESS = False

    BASE_FOLDER_PATH = r"C:\Users\rishabh.mathur.ext\Videos\Main_Processes\Input"  # Folder where PDF folder path

    VALIDATION_REPORT_PATH = (
        r"C:\Users\rishabh.mathur.ext\Videos\Main_Processes\Validation"
    )


    DOCUMENT_DATA_URL = (
        "<MKS_PORTAL_URL>"
    )                                                           # portal link

    SECURITY_GROUP_ID = (
        "<SECURITY_GROUP_ID>"
    )

    TENANT_ID = "<TENANT_ID>"

    CLIENT_ID = "<CLIENT_ID>"

    CLIENT_SECRET = "<CLIENT_SECRET>"

    SENDER_EMAIL = "rishabh.mathur.ext@mksinst.com"

    ORCHESTRATOR_URL = (
        "https://cloud.uipath.com/"
        "mksintruments/MKS/orchestrator_"
    )                                                               #

    ORGANIZATION_UNIT_ID = (
        "<ORGANIZATION_UNIT_ID>"
    )

    UPLOADER_QUEUE_NAME = (
        "<UPLOADER_QUEUE_NAME>"
    )

    UIPATH_CLIENT_ID = (
        "<UIPATH_CLIENT_ID>"
    )

    UIPATH_CLIENT_SECRET = (
        "<UIPATH_CLIENT_SECRET>"
    )

