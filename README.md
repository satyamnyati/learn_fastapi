# FastAPI Squared Sum API

This repository provides a simple FastAPI application with an endpoint to compute the sum of squares of two numbers. Also some basics on how we can register the image on GCP Artifact Rregistry then serve with Cloud Run.

## Features

- `/sq_sum` POST endpoint: Accepts two numbers (`x`, `y`) and returns their squared sum.
- Includes automated tests using `pytest`.
- Docker support for containerized deployment.
- GitHub Actions workflow for CI testing.

## Requirements

- Python 3.10+
- See [`requirements.txt`](requirements.txt) for dependencies.

## Usage

### Local Development

1. Install dependencies:
    ```sh
    pip install -r requirements.txt
    ```

2. Run the app:
    ```sh
    uvicorn main:app --reload
    ```

3. Test the endpoint:
    ```sh
    curl -X POST "http://127.0.0.1:8000/sq_sum" -H "Content-Type: application/json" -d '{"x": 3, "y": 4}'
    ```
    Response:
    ```json
    {"mod": 25}
    ```

### Running Tests

Run all tests with:
```sh
pytest
```

### Docker

Build and run the container:
```sh
docker build -t fastapi-sqsum .
docker run -p 8000:8000 fastapi-sqsum
```

## API Reference

### POST `/sq_sum`

**Request Body:**
```json
{
  "x": float,
  "y": float
}
```

**Response:**
```json
{
  "mod": float
}
```

## Serving on GCP Steps
**1. Authenticate gcloud cli in bash** 
```
gcloud auth login
```
**2. Create a repository on artifact registry with GCP console**

**3. Authenticate docker** 
```
gcloud auth configure-docker [REGION]-docker.pkg.dev
```

**4. Tag the docker image to artifact registry path**
```
sudo docker tag fastapi-sqsum [REGION]-docker.pkg.dev/[PROJECT_ID]/[REPOSITORY]/fastapi-sqsum
```

**5. Push the docker image to Artifact Registry**
```
sudo docker push [REGION]-docker.pkg.dev/[PROJECT_ID]/[REPOSITORY]/fastapi-sqsum
```

**6. Serve endpoint on Cloud Run**
1. Go to GCP console and find cloud run.
2. Click on deploy container and find the container image under repository  as fastapi-sqsum
3. Select the container and change container port to 8000.
4. Click on create to serve the endpoint.

## Contributing

- Code formatting is enforced with [Black](https://github.com/psf/black).
- Pre-commit hooks are configured in [`.pre-commit-config.yaml`](.pre-commit-config.yaml).
