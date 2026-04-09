# Document Insights API

Backend service that processes documents asynchronously and generates summaries.

Design Decisions
1. MongoDB used for document persistence.
2. Redis used for:
   - Rate limiting
   - Content hash caching
3. Worker uses atomic job claiming to prevent race conditions.
4. Redis failures degrade gracefully to keep API available.
5. MongoDB indexes added to optimize listing queries.

Stack
- FastAPI
- MongoDB
- Redis
- Docker

Features
- Async worker processing
- Redis rate limiting (max 3 active jobs per user)
- Content hash caching
- Pagination
- Health endpoint
- Docker compose setup

Run

docker compose up --build

API

POST /documents
GET /documents/{id}
GET /users/{user_id}/documents
GET /health