"""مولّد تلقائياً — مكتبة fast_flights لـ APL.

مكتبة fast_flights للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fast_flights، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAST_FLIGHTS_FUNCS = {
    "فاست_فليغتس_بارسير_بارس": "fast_flights.parser.parse",
    "فاست_فليغتس_بارسير_بارس_جس": "fast_flights.parser.parse_js",
    "فاست_فليغتس_بارسير_نتيجة_قائمة": "fast_flights.parser.ResultList",
    "فاست_فليغتس_فيتشير_جلب_فليغتس": "fast_flights.fetcher.get_flights",
    "فاست_فليغتس_فيتشير_فيتش_فليغتس_هتمل": "fast_flights.fetcher.fetch_flights_html",
    "فاست_فليغتس_كويرينج_إنشاء_كويري": "fast_flights.querying.create_query",
    "فاست_فليغتس_كويرينج_باسينجيرس": "fast_flights.querying.Passengers",
    "فاست_فليغتس_كويرينج_باسينجيرس_ب": "fast_flights.querying.Passengers.pb",
    "فاست_فليغتس_كويرينج_فليغت_كويري": "fast_flights.querying.FlightQuery",
    "فاست_فليغتس_كويرينج_فليغت_كويري_ب": "fast_flights.querying.FlightQuery.pb",
    "فاست_فليغتس_كويرينج_فليغت_كويري_ويث_أقصى_ستوبس": "fast_flights.querying.FlightQuery.with_max_stops",
    "فاست_فليغتس_كويرينج_كويري": "fast_flights.querying.Query",
    "فاست_فليغتس_كويرينج_كويري_إلى_بايتات": "fast_flights.querying.Query.to_bytes",
    "فاست_فليغتس_كويرينج_كويري_إلى_نص": "fast_flights.querying.Query.to_str",
    "فاست_فليغتس_كويرينج_كويري_ب": "fast_flights.querying.Query.pb",
    "فاست_فليغتس_كويرينج_كويري_بارامس": "fast_flights.querying.Query.params",
    "فاست_فليغتس_كويرينج_كويري_جلب_تريب_نوع": "fast_flights.querying.Query.get_trip_type",
    "فاست_فليغتس_كويرينج_كويري_جلب_سيت_نوع": "fast_flights.querying.Query.get_seat_type",
    "فاست_فليغتس_كويرينج_كويري_ورل": "fast_flights.querying.Query.url",
    "فاست_فليغتس_موديل_اليانك": "fast_flights.model.Alliance",
    "فاست_فليغتس_موديل_جس_ميتاداتا": "fast_flights.model.JsMetadata",
    "فاست_فليغتس_موديل_سيمبل_تاريخ_ووقت": "fast_flights.model.SimpleDatetime",
    "فاست_فليغتس_موديل_سينجل_فليغت": "fast_flights.model.SingleFlight",
    "فاست_فليغتس_موديل_فليغتس": "fast_flights.model.Flights",
    "فاست_فليغتس_موديل_كاربون_يميسيون": "fast_flights.model.CarbonEmission",
    "فاست_فليغتس_موديل_يربورت": "fast_flights.model.Airport",
    "فاست_فليغتس_موديل_يرلين": "fast_flights.model.Airline",
    "فاست_فليغتس_يكسيبتيونس_فليغتس_نوت_فاوند": "fast_flights.exceptions.FlightsNotFound",
    "فاست_فليغتس_ينتيجراتيونس_أساس_بيانات_ساورك_ينتيجراتيون": "fast_flights.integrations.base.DataSourceIntegration",
    "فاست_فليغتس_ينتيجراتيونس_أساس_بيانات_ساورك_ينتيجراتيون_فيتش": "fast_flights.integrations.base.DataSourceIntegration.fetch",
    "فاست_فليغتس_ينتيجراتيونس_أساس_جلب_ينف": "fast_flights.integrations.base.get_env",
    "فاست_فليغتس_ينتيجراتيونس_أساس_فيتش_ينتيجراتيون": "fast_flights.integrations.base.FetchIntegration",
    "فاست_فليغتس_ينتيجراتيونس_أساس_فيتش_ينتيجراتيون_فيتش_هتمل": "fast_flights.integrations.base.FetchIntegration.fetch_html",
    "فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_بريغت_بيانات": "fast_flights.integrations.bright_data.BrightData",
    "فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_بريغت_بيانات_فيتش_هتمل": "fast_flights.integrations.bright_data.BrightData.fetch_html",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_إلى_تشيبير_التيرناتيف": "fast_flights.integrations.searchapi.to_cheaper_alternative",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_إلى_نتيجة_موديل": "fast_flights.integrations.searchapi.to_result_model",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_إلى_يرلين_لينك": "fast_flights.integrations.searchapi.to_airline_link",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_امينيتيس": "fast_flights.integrations.searchapi.Amenities",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بارامس_فروم_كويري": "fast_flights.integrations.searchapi.params_from_query",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بارامس_فروم_ورل": "fast_flights.integrations.searchapi.params_from_url",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بريك_هيستوري": "fast_flights.integrations.searchapi.PriceHistory",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بريك_ينسيغتس": "fast_flights.integrations.searchapi.PriceInsights",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بوكينج_خيار": "fast_flights.integrations.searchapi.BookingOption",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بوكينج_ريكويست": "fast_flights.integrations.searchapi.BookingRequest",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_تشيبير_التيرناتيف": "fast_flights.integrations.searchapi.CheaperAlternative",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_سيجمينت": "fast_flights.integrations.searchapi.Segment",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_سيرتش_ابي": "fast_flights.integrations.searchapi.SearchApi",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_سيرتش_ابي_فيتش": "fast_flights.integrations.searchapi.SearchApi.fetch",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_فليغت": "fast_flights.integrations.searchapi.Flight",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_كاربون_يميسيونس": "fast_flights.integrations.searchapi.CarbonEmissions",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_ليوفير": "fast_flights.integrations.searchapi.Layover",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_نتيجة": "fast_flights.integrations.searchapi.Result",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_يربورت": "fast_flights.integrations.searchapi.Airport",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_يرلين_لينك": "fast_flights.integrations.searchapi.AirlineLink",
}

FAST_FLIGHTS_CONSTS = {
    "فاست_فليغتس_ب_فليغتس_ب_2_ADULT": "fast_flights.pb.flights_pb2.ADULT",
    "فاست_فليغتس_ب_فليغتس_ب_2_CHILD": "fast_flights.pb.flights_pb2.CHILD",
    "فاست_فليغتس_ب_فليغتس_ب_2_FIRST": "fast_flights.pb.flights_pb2.FIRST",
    "فاست_فليغتس_ب_فليغتس_ب_2_LESS_يميسيونس": "fast_flights.pb.flights_pb2.LESS_EMISSIONS",
    "فاست_فليغتس_ب_فليغتس_ب_2_MULTI_CITY": "fast_flights.pb.flights_pb2.MULTI_CITY",
    "فاست_فليغتس_ب_فليغتس_ب_2_ONE_WAY": "fast_flights.pb.flights_pb2.ONE_WAY",
    "فاست_فليغتس_ب_فليغتس_ب_2_ROUND_TRIP": "fast_flights.pb.flights_pb2.ROUND_TRIP",
    "فاست_فليغتس_ب_فليغتس_ب_2_بريميوم_يكونومي": "fast_flights.pb.flights_pb2.PREMIUM_ECONOMY",
    "فاست_فليغتس_ب_فليغتس_ب_2_بوسينيس": "fast_flights.pb.flights_pb2.BUSINESS",
    "فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_SEAT": "fast_flights.pb.flights_pb2.UNKNOWN_SEAT",
    "فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_TRIP": "fast_flights.pb.flights_pb2.UNKNOWN_TRIP",
    "فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_باسينجير": "fast_flights.pb.flights_pb2.UNKNOWN_PASSENGER",
    "فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_يميسيونس": "fast_flights.pb.flights_pb2.UNKNOWN_EMISSIONS",
    "فاست_فليغتس_ب_فليغتس_ب_2_يكونومي": "fast_flights.pb.flights_pb2.ECONOMY",
    "فاست_فليغتس_ب_فليغتس_ب_2_ينفانت_IN_SEAT": "fast_flights.pb.flights_pb2.INFANT_IN_SEAT",
    "فاست_فليغتس_ب_فليغتس_ب_2_ينفانت_ON_LAP": "fast_flights.pb.flights_pb2.INFANT_ON_LAP",
    "فاست_فليغتس_فيتشير_URL": "fast_flights.fetcher.URL",
    "فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_URL": "fast_flights.integrations.bright_data.URL",
    "فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_افتراضي_API_URL": "fast_flights.integrations.bright_data.DEFAULT_API_URL",
    "فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_افتراضي_DATA_SERP_ZONE": "fast_flights.integrations.bright_data.DEFAULT_DATA_SERP_ZONE",
    "فاست_فليغتس_ينتيجراتيونس_سيرتشابي_BASE_URL": "fast_flights.integrations.searchapi.BASE_URL",
}

IMPORT_MODULES = ['fast_flights', 'fast_flights.exceptions', 'fast_flights.fetcher', 'fast_flights.integrations.base', 'fast_flights.integrations.bright_data', 'fast_flights.integrations.searchapi', 'fast_flights.model', 'fast_flights.parser', 'fast_flights.pb.flights_pb2', 'fast_flights.querying']
IMPORT_CHECK = r"(?<![\w.])(?:fast_flights)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAST_FLIGHTS_HELP = [
    "# fast_flights - مكتبة fast_flights للغة APL",
]

_FAST_FLIGHTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fast_flights_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAST_FLIGHTS_CONSTS:
        return FAST_FLIGHTS_CONSTS[word]
    if word in FAST_FLIGHTS_FUNCS:
        return FAST_FLIGHTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAST_FLIGHTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAST_FLIGHTS_TOKEN.sub(_fast_flights_replace, text)
