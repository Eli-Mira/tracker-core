"""Tracker core — shared library for API tracker and news tracker."""

from .adapters.base import BaseAdapter, NewsAdapter, ProviderAdapter, RawData
from .cache import FileCache
from .config import ScheduleConfig, TrackerSchedule, load_schedule
from .notifier import (
    BaseNotifier,
    EmailNotifier,
    FileNotifier,
    NullNotifier,
    TelegramNotifier,
    get_notifier,
)
from .pipeline.fetcher import FetchResult, HTTPFetcher
from .pipeline.stages import (
    BaseStage,
    DedupeStage,
    FetchStage,
    FilterStage,
    NotifierStage,
    ParseStage,
    PipelineStage,
    ReporterStage,
    StoreStage,
)
from .reporter import BaseReporter, NewsReport, ProviderReport, ReportGenerator
from .scheduler import TrackerScheduler, create_scheduler
from .schema import (
    Category,
    NewsBatch,
    NewsItem,
    Provider,
    ProviderList,
    SourceType,
    VerificationStatus,
    validate_news_batch,
    validate_news_item,
    validate_provider,
    validate_provider_list,
)
from .store import BaseStorage, JsonStorage, NewsStorage, ProviderStorage

__version__ = "0.1.0"
__all__ = [
    "BaseAdapter",
    "BaseNotifier",
    "BaseReporter",
    "BaseStage",
    "BaseStorage",
    "Category",
    "DedupeStage",
    "EmailNotifier",
    "FetchResult",
    "FetchStage",
    "FileCache",
    "FileNotifier",
    "FilterStage",
    "HTTPFetcher",
    "JsonStorage",
    "NewsAdapter",
    "NewsBatch",
    "NewsItem",
    "NewsReport",
    "NewsStorage",
    "NotifierStage",
    "NullNotifier",
    "ParseStage",
    "PipelineStage",
    "Provider",
    "ProviderAdapter",
    "ProviderList",
    "ProviderReport",
    "ProviderStorage",
    "RawData",
    "ReportGenerator",
    "ReporterStage",
    "ScheduleConfig",
    "SourceType",
    "StoreStage",
    "TelegramNotifier",
    "TrackerSchedule",
    "TrackerScheduler",
    "VerificationStatus",
    "create_scheduler",
    "get_notifier",
    "load_schedule",
    "validate_news_batch",
    "validate_news_item",
    "validate_provider",
    "validate_provider_list",
]