# COMC API endpoint reference and client usage

This reference lists all 3 public COMC API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/comc`, `crawlora-comc`, and `crawlora-comc` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape COMC locally; Crawlora is independent from and not endorsed by COMC or its owners.

The package tracks the public API contract revision `sha256:f344e477d306c4007d0dbdcdd32b8b97c5b0fcf62fa3c91a96379f2ee9704643` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `comc`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `comc.categories` | `GET /comc/categories` | — | List COMC categories |
| `listing` | `listing` | `comc.listing` | `GET /comc/listing` | `handle` (query, required) | Get COMC card listing detail |
| `search` | `search` | `comc.search` | `GET /comc/search` | `category` (query, optional), `query` (query, optional), `sort` (query, optional; values: `r`, `c`, `o`, `n`, `b`, `h`, `l`, `d`, `p`, `q`, `s`, `m`, `e`), `attributes` (query, optional), `condition` (query, optional; values: `aUngraded`, `aGraded`, `aAftermarketAuto`, `aAfterAutoGraded`), `page` (query, optional), `page_size` (query, optional; values: `6`, `8`, `10`, `12`, `14`, `15`, `16`, `18`, `20`, `24`, `30`, `40`, `50`, `64`, `100`) | Search COMC card listings |

## Client forms

- JavaScript: import `COMCClient` (also exported as `Client`) from `@crawlora-org/comc`; use `new COMCClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `COMCClient` (also exported as `Client`) from `crawlora_comc`; use `with COMCClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCOMCClient`, used with `async with` and `await`.
- Rust: add `crawlora-comc` with Cargo; import `Client` and the generated operation parameter struct, then call `client.comc.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-comc/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
