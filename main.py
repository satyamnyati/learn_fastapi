"""Api creation for testing"""
import fastapi
from pydantic import BaseModel

app = fastapi.FastAPI()


class InputData(BaseModel):
    """Input data model for the API"""

    x: float
    y: float


@app.post("/sq_sum")
def sq_sum(input_data: InputData) -> dict:
    """Simple app route to greet"""
    x_val = input_data.x
    y_val = input_data.y
    return {"mod": round((x_val**2 + y_val**2), 6)}
