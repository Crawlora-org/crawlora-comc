import { COMCClient } from "../src/index.js";

const client = new COMCClient({ apiKey: "test-key" });
void client.listing({"handle": "sample"});
void client.request("comc-listing", {"handle": "sample"});
const streamResponse: Promise<Response> = client.request("comc-listing", {"handle": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("comc-listing", {"handle": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.listing({"handle": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("comc-listing", {"handle": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("comc-listing", {"handle": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("comc-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.listing();
