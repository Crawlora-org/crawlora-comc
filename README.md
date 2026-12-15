# COMC clients for Crawlora

Official Crawlora client packages for the hosted COMC API. Access 3 API endpoints covering trading-card categories, listing details, and search from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape COMC locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by COMC or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/comc`](javascript/README.md)
- Python: [`crawlora-comc`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-comc`](go.mod)
- Ruby: [`crawlora-comc`](ruby/README.md)
- Java: [`net.crawlora:crawlora-comc:0.1.0`](java/README.md)
- PHP: [`crawlora/comc`](php/README.md)
- Rust: [`crawlora-comc`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 3 selected public COMC API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/comc/categories` | `comc-categories` | List COMC categories |
| `GET` | `/comc/listing` | `comc-listing` | Get COMC card listing detail |
| `GET` | `/comc/search` | `comc-search` | Search COMC card listings |

## License

MIT. See [LICENSE](LICENSE).
