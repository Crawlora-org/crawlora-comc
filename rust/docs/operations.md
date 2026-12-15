# Crawlora COMC Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `3`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| comc | `comc.categories` | `comc-categories` | `GET /comc/categories` | none | `ApiKeyAuth` | `ComcCategoriesResponse` |  |
| comc | `comc.listing` | `comc-listing` | `GET /comc/listing` | `handle` (query String required) | `ApiKeyAuth` | `ComcListingResponse` |  |
| comc | `comc.search` | `comc-search` | `GET /comc/search` | `category` (query String)<br>`query` (query String)<br>`sort` (query String enum{r, c, o, n, b, h, l, d, p, q, s, m, e})<br>`attributes` (query String)<br>`condition` (query String enum{aUngraded, aGraded, aAftermarketAuto, aAfterAutoGraded})<br>`page` (query i64)<br>`page_size` (query String enum{6, 8, 10, 12, 14, 15, 16, 18, 20, 24, 30, 40, 50, 64, 100}) | `ApiKeyAuth` | `ComcSearchResponse` |  |
