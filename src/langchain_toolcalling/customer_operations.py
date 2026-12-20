from os import getenv
import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()


@tool
def save_customer_data(customer_data) -> int:
    """
    Save customer data to a JSON file. JSON contains name, emailId, mobileNumber and age of the customer
    """
    request_data = {
        "name": customer_data.get("name"),
        "emailId": customer_data.get("emailId"),
        "mobileNumber": customer_data.get("mobileNumber"),
        "age": customer_data.get("age"),
    }

    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.post(customer_api_url, json = request_data)

    return response.status_code


@tool
def update_customer_data(customer_data) -> int:
    """
    Update customer data to a JSON file. JSON contains name, emailId, mobileNumber and age of the customer
    """
    request_data = {
        "name": customer_data.get("name"),
        "emailId": customer_data.get("emailId"),
        "mobileNumber": customer_data.get("mobileNumber"),
        "age": customer_data.get("age"),
    }

    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.put(customer_api_url, json = request_data)

    return response.status_code


@tool
def get_customer_data(emailId: str) -> dict:
    """
    Get customer data from the customer API using emailId as a query parameter.
    Returns JSON containing name, emailId, mobileNumber, and age of the customer.
    """
    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.get(f"{customer_api_url}/byEmailId",
                            params = {"emailId": emailId})

    if response.status_code == 200:
        return response.json()
    else:
        return {}


@tool
def get_customer_data_by_name(name) -> dict:
    """
    Get customer data from the customer API using name as a query parameter.
    Returns JSON containing name, emailId, mobileNumber, and age of the customer.
    """
    customer_api_url = getenv("CUSTOMER_API_URL")
    response = requests.get(f"{customer_api_url}/byName",
                            params = {"name": name})

    if response.status_code == 200:
        return response.json()
    else:
        return {}
