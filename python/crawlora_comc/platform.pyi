from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelComcSearchResponseDoc = TypedDict('ModelComcSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelComcSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelComcSearchResponse = TypedDict('ModelComcSearchResponse', {
    'cards': NotRequired[list[ModelComcCardSummary]],
    'category': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'query': NotRequired[str],
    'total_count': NotRequired[int],
}, total=False)

ModelComcCardSummary = TypedDict('ModelComcCardSummary', {
    'card_number': NotRequired[str],
    'grade_label': NotRequired[str],
    'handle': NotRequired[str],
    'image_url': NotRequired[str],
    'price': NotRequired[float],
    'print_run': NotRequired[str],
    'set_description': NotRequired[str],
    'subject': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[str],
}, total=False)

ModelComcListingResponseDoc = TypedDict('ModelComcListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelComcListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelComcListingResponse = TypedDict('ModelComcListingResponse', {
    'card_number': NotRequired[str],
    'grade_label': NotRequired[str],
    'handle': NotRequired[str],
    'image_url': NotRequired[str],
    'listings': NotRequired[list[ModelComcListingItem]],
    'parallels': NotRequired[list[ModelComcParallel]],
    'set_description': NotRequired[str],
    'subject': NotRequired[str],
    'total_listings': NotRequired[int],
    'year': NotRequired[str],
}, total=False)

ModelComcParallel = TypedDict('ModelComcParallel', {
    'for_sale_count': NotRequired[int],
    'handle': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'sold_out': NotRequired[bool],
}, total=False)

ModelComcListingItem = TypedDict('ModelComcListingItem', {
    'item_id': NotRequired[int],
    'owner': NotRequired[str],
    'owner_url': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelComcCategoriesResponseDoc = TypedDict('ModelComcCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelComcCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelComcCategoriesResponse = TypedDict('ModelComcCategoriesResponse', {
    'categories': NotRequired[list[ModelComcCategory]],
}, total=False)

ModelComcCategory = TypedDict('ModelComcCategory', {
    'kind': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ComcCategoriesResponse = ModelComcCategoriesResponseDoc
ComcCategoriesParams = TypedDict('ComcCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ComcListingResponse = ModelComcListingResponseDoc
ComcListingParams = TypedDict('ComcListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
}, total=False)

ComcSearchResponse = ModelComcSearchResponseDoc
ComcSearchParams = TypedDict('ComcSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': NotRequired[str],
    'query': NotRequired[str],
    'sort': NotRequired[Literal['r', 'c', 'o', 'n', 'b', 'h', 'l', 'd', 'p', 'q', 's', 'm', 'e']],
    'attributes': NotRequired[str],
    'condition': NotRequired[Literal['aUngraded', 'aGraded', 'aAftermarketAuto', 'aAfterAutoGraded']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[6, 8, 10, 12, 14, 15, 16, 18, 20, 24, 30, 40, 50, 64, 100]],
}, total=False)

class ComcGroup:
    @overload
    def categories(self, **params: Unpack[ComcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ComcCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ComcCategoriesDefaultParams]) -> ComcCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[ComcListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[ComcListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[ComcListingDefaultParams]) -> ComcListingResponse: ...
    @overload
    def search(self, **params: Unpack[ComcSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ComcSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ComcSearchDefaultParams]) -> ComcSearchResponse: ...

OperationId = Literal[
    'comc-categories',
    'comc-listing',
    'comc-search',
]

class CrawloraClient:
    comc: ComcGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['comc-categories'],
        params: ComcCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ComcCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['comc-listing'],
        params: ComcListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ComcListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['comc-search'],
        params: ComcSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ComcSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['comc-categories'],
        params: ComcCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ComcCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['comc-listing'],
        params: ComcListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ComcListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['comc-search'],
        params: ComcSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ComcSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class COMCClient(CrawloraClient):
    def __enter__(self) -> COMCClient: ...
    @overload
    def categories(self, **params: Unpack[ComcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ComcCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ComcCategoriesDefaultParams]) -> ComcCategoriesResponse: ...
    @overload
    def listing(self, **params: Unpack[ComcListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[ComcListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[ComcListingDefaultParams]) -> ComcListingResponse: ...
    @overload
    def search(self, **params: Unpack[ComcSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ComcSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ComcSearchDefaultParams]) -> ComcSearchResponse: ...

class AsyncCOMCClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCOMCClient: ...
    comc: _AsyncComcGroup
    @overload
    async def categories(self, **params: Unpack[ComcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ComcCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ComcCategoriesDefaultParams]) -> ComcCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[ComcListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[ComcListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[ComcListingDefaultParams]) -> ComcListingResponse: ...
    @overload
    async def search(self, **params: Unpack[ComcSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ComcSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ComcSearchDefaultParams]) -> ComcSearchResponse: ...

class _AsyncComcGroup:
    @overload
    async def categories(self, **params: Unpack[ComcCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ComcCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ComcCategoriesDefaultParams]) -> ComcCategoriesResponse: ...
    @overload
    async def listing(self, **params: Unpack[ComcListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[ComcListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[ComcListingDefaultParams]) -> ComcListingResponse: ...
    @overload
    async def search(self, **params: Unpack[ComcSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ComcSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ComcSearchDefaultParams]) -> ComcSearchResponse: ...

ComcCategoriesDefaultParams = TypedDict('ComcCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ComcCategoriesTextResponseParams = TypedDict('ComcCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ComcCategoriesStreamParams = TypedDict('ComcCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ComcListingDefaultParams = TypedDict('ComcListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
}, total=False)

ComcListingTextResponseParams = TypedDict('ComcListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
}, total=False)

ComcListingStreamParams = TypedDict('ComcListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
}, total=False)

ComcSearchDefaultParams = TypedDict('ComcSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': NotRequired[str],
    'query': NotRequired[str],
    'sort': NotRequired[Literal['r', 'c', 'o', 'n', 'b', 'h', 'l', 'd', 'p', 'q', 's', 'm', 'e']],
    'attributes': NotRequired[str],
    'condition': NotRequired[Literal['aUngraded', 'aGraded', 'aAftermarketAuto', 'aAfterAutoGraded']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[6, 8, 10, 12, 14, 15, 16, 18, 20, 24, 30, 40, 50, 64, 100]],
}, total=False)

ComcSearchTextResponseParams = TypedDict('ComcSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': NotRequired[str],
    'query': NotRequired[str],
    'sort': NotRequired[Literal['r', 'c', 'o', 'n', 'b', 'h', 'l', 'd', 'p', 'q', 's', 'm', 'e']],
    'attributes': NotRequired[str],
    'condition': NotRequired[Literal['aUngraded', 'aGraded', 'aAftermarketAuto', 'aAfterAutoGraded']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[6, 8, 10, 12, 14, 15, 16, 18, 20, 24, 30, 40, 50, 64, 100]],
}, total=False)

ComcSearchStreamParams = TypedDict('ComcSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': NotRequired[str],
    'query': NotRequired[str],
    'sort': NotRequired[Literal['r', 'c', 'o', 'n', 'b', 'h', 'l', 'd', 'p', 'q', 's', 'm', 'e']],
    'attributes': NotRequired[str],
    'condition': NotRequired[Literal['aUngraded', 'aGraded', 'aAftermarketAuto', 'aAfterAutoGraded']],
    'page': NotRequired[int],
    'page_size': NotRequired[Literal[6, 8, 10, 12, 14, 15, 16, 18, 20, 24, 30, 40, 50, 64, 100]],
}, total=False)
