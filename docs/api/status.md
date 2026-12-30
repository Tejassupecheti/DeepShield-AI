# Local status API

GET /health returns 200 and {"status":"ok"} for process liveness only.
GET /api/v1/info returns 200 and {"name":"DeepShield AI","detection":"not_implemented","agents":"not_implemented"}.
HEAD returns headers only. Neither route requires a body or identity. There is no persistence.

HTTP errors use {"error":"Not Found"} for 404 and the same key with a generic reason phrase for 405, validation failures (422) or internal errors (500). Malformed transport requests may be rejected before FastAPI.
