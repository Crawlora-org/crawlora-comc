import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class COMCClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-comc-js/0.1.0" });
    this["categories"] = (...args) => this.request("comc-categories", ...args);
    this["listing"] = (...args) => this.request("comc-listing", ...args);
    this["search"] = (...args) => this.request("comc-search", ...args);
  }
}

export { COMCClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default COMCClient;
