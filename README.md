# Firebase REST API Client

Small Python client for the Firebase Realtime Database REST API with config-file based settings.

## Features

- Reads Firebase settings from `config.json`
- Supports environment variable overrides
- Signs in with Firebase email/password using the REST API
- Provides simple `get`, `post`, `put`, `patch`, and `delete` helpers
- Includes a CLI for quick requests

## Setup

1. Create a virtual environment if you want one.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `config.example.json` to `config.json` and fill in your Firebase values.

## Config

Example `config.json`:

```json
{
  "firebase": {
    "api_key": "your-firebase-web-api-key",
    "database_url": "https://your-project-id-default-rtdb.firebaseio.com",
    "email": "user@example.com",
    "password": "your-password",
    "timeout_seconds": 30
  }
}
```

Environment variables can override file values:

- `FIREBASE_API_KEY`
- `FIREBASE_DATABASE_URL`
- `FIREBASE_EMAIL`
- `FIREBASE_PASSWORD`
- `FIREBASE_TIMEOUT_SECONDS`

## Usage

Read data:

```bash
python -m firebase_api_client get users
```

Write data:

```bash
python -m firebase_api_client put users/alice "{\"name\": \"Alice\"}"
```

Patch data:

```bash
python -m firebase_api_client patch users/alice "{\"active\": true}"
```

Create a child with a generated key:

```bash
python -m firebase_api_client post messages "{\"text\": \"hello\"}"
```

Delete data:

```bash
python -m firebase_api_client delete users/alice
```

## Notes

- This client is built for the Firebase Realtime Database REST API.
- The `path` argument should not include `.json`; the client adds that automatically.

