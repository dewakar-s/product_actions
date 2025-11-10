import requests
from pydantic import BaseModel
from product_fetching_pydrantic import ProductFetchResult
from langchain_core.tools import StructuredTool ,Tool



# Define the schema for inputs (this replaces ProductFetchInput)
class ProductFetchInput(BaseModel):
    product_id: int


def fetch_products(product_id: int) -> ProductFetchResult:
    try:
        response = requests.get(
            f"https://fakestoreapi.com/products/{product_id}", timeout=5
        )

        if response.status_code != 200:
            return ProductFetchResult(
                status="failed",
                message=f"Product with ID {product_id} not found",
                products=[]
            )

        product = response.json()

        return ProductFetchResult(
            status="success",
            message=f"Fetched product {product_id}",
            products=[product]
        )

    except Exception as e:
        return ProductFetchResult(
            status="failed",
            message=str(e),
            products=[]
        )


#
product_fetch_tool = StructuredTool.from_function(
    func=fetch_products,
    args_schema=ProductFetchInput,
    description="Fetch a single product by ID from FakeStore API."
)
