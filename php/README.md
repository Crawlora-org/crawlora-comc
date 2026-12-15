# Crawlora COMC API client for PHP (`crawlora/comc`)

This PHP package calls Crawlora's hosted COMC API at `https://api.crawlora.net/api/v1`. It exposes 3 endpoints covering trading-card categories, listing details, and search. It does not call or scrape COMC directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-pricing)

## Install

```sh
composer require crawlora/comc
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Comc\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("comc-search", ['query' => 'Jordan']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 3 API operations.

## Supported COMC API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-comc/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/comc/categories` | `comc-categories` | List COMC categories |
| `GET` | `/comc/listing` | `comc-listing` | Get COMC card listing detail |
| `GET` | `/comc/search` | `comc-search` | Search COMC card listings |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=comc-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-comc). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-comc/blob/main/docs/usage.md).
