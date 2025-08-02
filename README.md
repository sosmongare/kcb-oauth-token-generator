# OAuth Token Generator for KCB UAT API

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A Python script to generate OAuth 2.0 access tokens using the Client Credentials flow for KCB's UAT environment.

## Features
- 🔒 Secure credential storage using `.env` file
- 🚀 Simple one-command execution
- 🛠️ Built-in error handling and debugging
- 📦 Lightweight with only 2 dependencies

## Prerequisites
- Python 3.8+
- `pip` package manager

## Installation
```bash
git clone https://github.com/sosmongare/kcb-oauth-token-generator.git
cd kcb-oauth-token-generator
```

## Dependencies
- `requests` - For HTTP requests
- `python-dotenv` - For environment variable management

Install all dependencies with:
```bash
pip install requests python-dotenv
```

## Configuration
1. Create `.env` file:
   ```ini
   CONSUMER_KEY=your_client_id_here
   CONSUMER_SECRET=your_client_secret_here
   TOKEN_URL=https://uat.buni.kcbgroup.com/token
   ```
2. Obtain credentials from KCB's developer portal.

## Usage
```bash
python generate_kcb_oauth_token.py
```

## API Documentation Reference

### KCB OAuth 2.0 API Specifications
| Feature               | Details                                                                 |
|-----------------------|-------------------------------------------------------------------------|
| **Authentication**    | Client Credentials Flow (`grant_type=client_credentials`)               |
| **Endpoint**          | `POST /token`                                                          |
| **Headers**           | `Authorization: Basic <base64(client_id:client_secret)>`                |
|                       | `Content-Type: application/x-www-form-urlencoded`                       |
| **Parameters**        | `grant_type=client_credentials` (required)                              |
| **Response**          | JSON with `access_token`, `expires_in`, `token_type`                   |
| **Error Responses**   | `400 Bad Request`, `401 Unauthorized`, `invalid_client`                |

### Official Documentation
- [KCB Developer Portal](https://sandbox.buni.kcbgroup.com) (Requires login)
- [OAuth 2.0 Client Credentials Flow](https://datatracker.ietf.org/doc/html/rfc6749#section-4.4) (RFC 6749)

### Example CURL Request
```bash
curl -X POST \
  'https://uat.buni.kcbgroup.com/token?grant_type=client_credentials' \
  -H 'Authorization: Basic BASE64_ENCODED_CREDS' \
  -H 'Content-Type: application/x-www-form-urlencoded'
```

## Error Handling
Common errors and solutions:

| Error                | Cause                          | Solution                          |
|----------------------|--------------------------------|-----------------------------------|
| `invalid_client`     | Incorrect credentials          | Verify `.env` values              |
| `HTTP 401`           | Unauthorized                   | Check UAT environment access      |
| `Missing .env vars`  | Configuration not set          | Create valid `.env` file          |

## Security
- 🔐 Add `.env` to `.gitignore`
- 🛡️ Rotate credentials regularly
- 📝 Audit logs recommended for production use
