# API Documentation

Base URL: `http://localhost:5000` for local development. Replace it with the deployed domain after hosting.

## `GET /health`

Returns service/model readiness.

Example response:

```json
{"status":"ok","model_ready":true}
```

HTTP 200 means the model file is present. HTTP 503 means it is not ready.

## `POST /api/predict`

Content-Type: `application/json`

Request body:

```json
{
  "age": 17,
  "studytime": 2,
  "failures": 0,
  "absences": 4,
  "famsup": "yes",
  "internet": "yes"
}
```

Field constraints:

| Field | Type | Allowed values |
|---|---|---|
| `age` | integer | 15–22 |
| `studytime` | integer | 1–4 (UCI categories) |
| `failures` | integer | 0–3 |
| `absences` | integer | 0–93 |
| `famsup` | string | `yes` or `no` |
| `internet` | string | `yes` or `no` |

Successful response (example structure; probability varies by input):

```json
{
  "prediction": "Pass",
  "pass_probability_percent": 74.2,
  "explanation": "The model predicts the Pass class based on the submitted indicators. This is an estimate, not a guarantee.",
  "submitted_indicators": {
    "age": 17,
    "studytime": 2,
    "failures": 0,
    "absences": 4,
    "famsup": "yes",
    "internet": "yes"
  },
  "disclaimer": "Educational estimate only; not a guarantee or a sole basis for academic decisions."
}
```

The example probability above is illustrative, not a fixed output. The API returns the actual result for the submitted input.

Common errors:

- `400`: invalid JSON shape or field value.
- `415`: request is not sent as `application/json`.
- `503`: trained model file is missing.
- `500`: unexpected prediction service error.
