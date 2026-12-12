# Droplet HTTP API

All endpoints require Bearer token authentication.

## Rate Limiting

| Method | Endpoint | Description | Parameters |
|---|---|---|---|
| `POST` | `/rate_limiter` | Consume a rate-limit allowance. Creates the rate limiter if it doesn't exist. Returns `429` if the limit is exceeded. | `key`, `limit`, `window`, `namespace` |

## Key Operations

| Method | Endpoint | Description | Parameters |
|---|---|---|---|
| `GET` | `/get` | Retrieve the value associated with a key. | `key`, `namespace` (query) |
| `POST` | `/set` | Create or update a key-value pair. | `key`, `value`, `ttl`, `namespace` |
| `PUT` | `/compare_and_set` | Compare the current value against an expected value and update it if they match. | `key`, `expected`, `new_value`, `ttl`, `namespace` |
| `GET` | `/exists` | Check whether a key exists. | `key`, `namespace` (query) |
| `DELETE` | `/delete` | Delete a key-value pair. | `key`, `namespace` (query) |
| `POST` | `/equal_to` | Find keys whose values match the supplied value. | `value` |

## Batch Operations

| Method | Endpoint | Description | Parameters |
|---|---|---|---|
| `POST` | `/get_batch` | Retrieve multiple key-value pairs. | `keys`, `namespace` |
| `POST` | `/set_batch` | Create or update multiple key-value pairs. | `pairs`, `ttl`, `namespace` |
| `DELETE` | `/delete_batch` | Delete multiple key-value pairs. | `keys`, `namespace` |

## Namespace Operations

| Method | Endpoint | Description | Parameters |
|---|---|---|---|
| `GET` | `/namespace` | Retrieve all key-value pairs belonging to a namespace. | `namespace` (query) |

## TTL Operations

| Method | Endpoint | Description | Parameters |
|---|---|---|---|
| `GET` | `/ttl` | Retrieve the remaining time-to-live of a key. | `key`, `namespace` |

## Counter Operations

| Method | Endpoint | Description | Parameters |
|---|---|---|---|
| `PUT` | `/increment` | Increment a numeric value associated with a key. | `key`, `amount`, `namespace` |
| `PUT` | `/decrement` | Decrement a numeric value associated with a key. | `key`, `amount`, `namespace` |

## Information and Statistics

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/keys` | Retrieve all stored keys. |
| `GET` | `/values` | Retrieve all stored values. |
| `GET` | `/view` | Retrieve a complete view of the stored data. |
| `GET` | `/count` | Retrieve the total number of stored keys. |
| `GET` | `/size` | Retrieve the current storage size. |

## Cache Management

| Method | Endpoint | Description |
|---|---|---|
| `DELETE` | `/clear` | Delete all stored data from Droplet. |

## HTTP Status Codes

| Status Code | Description |
|---|---|
| `200 OK` | Request completed successfully. |
| `201 Created` | Resource created or rate-limit request accepted. |
| `400 Bad Request` | Invalid request parameters or values. |
| `401 Unauthorized` | Missing or invalid authentication credentials. |
| `429 Too Many Requests` | Rate limit exceeded. |

## Authentication

All requests must include a valid API key using the Bearer authentication scheme.

```http
Authorization: Bearer YOUR_API_KEY
```

## Notes

- Query parameters are used for GET requests.
- JSON request bodies are used for POST, PUT, and PATCH requests where applicable.
- The `namespace` parameter is optional unless otherwise specified.
- The `ttl` parameter specifies the time-to-live for stored values.
