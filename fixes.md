Frontend Service
frontend/app.js (API URL configuration)

Issue:
The frontend was using a hardcoded API URL (http://localhost:8000). This works in local development but breaks when running inside containers, because localhost resolves to the frontend container itself rather than the API service.

Resolution:
The API base URL was moved to an environment variable (API_BASE_URL). A Docker-friendly default (http://api:8000) was added to ensure the frontend can communicate with the API service when running in Docker Compose.

frontend/app.js (HTTP request reliability)

Issue:
Outgoing HTTP requests to the API had no timeout configured. In failure scenarios, this caused requests to hang indefinitely, leading to stalled CI jobs and unreliable integration tests.

Resolution:
An Axios client with an explicit timeout was introduced so requests fail quickly and predictably when the API is unavailable.

frontend/app.js (Service health visibility)

Issue:
The frontend did not expose a health endpoint, making it impossible for Docker Compose and CI pipelines to determine when the service was ready to accept traffic.

Resolution:
A /health endpoint was added. It verifies API reachability and returns a 503 Service Unavailable response when the API cannot be reached.

frontend/app.js (Error handling)

Issue:
All API failures were returned as generic 500 Internal Server Error responses, obscuring useful error information such as missing or invalid job IDs.

Resolution:
Error handling was improved to return more accurate HTTP status codes (e.g. 404 Not Found for missing jobs) while still handling upstream API failures gracefully.
