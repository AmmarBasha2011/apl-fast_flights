Last updated: 2026-12-07

# مكتبة fast_flights للغة APL

مكتبة fast_flights للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fast_flights`.

## التثبيت

```
عمار مكتبة تحميل fast_flights
```

أو من داخل مشروعك:

```apl
استورد fast_flights
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fast_flights`، فلازم تكون متسطبة:

```
pip install fast-flights
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 55، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاست_فليغتس_بارسير_بارس` | `fast_flights.parser.parse` | دالة |
| `فاست_فليغتس_بارسير_بارس_جس` | `fast_flights.parser.parse_js` | دالة |
| `فاست_فليغتس_بارسير_نتيجة_قائمة` | `fast_flights.parser.ResultList` | دالة |
| `فاست_فليغتس_فيتشير_جلب_فليغتس` | `fast_flights.fetcher.get_flights` | دالة |
| `فاست_فليغتس_فيتشير_فيتش_فليغتس_هتمل` | `fast_flights.fetcher.fetch_flights_html` | دالة |
| `فاست_فليغتس_كويرينج_إنشاء_كويري` | `fast_flights.querying.create_query` | دالة |
| `فاست_فليغتس_كويرينج_باسينجيرس` | `fast_flights.querying.Passengers` | دالة |
| `فاست_فليغتس_كويرينج_باسينجيرس_ب` | `fast_flights.querying.Passengers.pb` | دالة |
| `فاست_فليغتس_كويرينج_فليغت_كويري` | `fast_flights.querying.FlightQuery` | دالة |
| `فاست_فليغتس_كويرينج_فليغت_كويري_ب` | `fast_flights.querying.FlightQuery.pb` | دالة |
| `فاست_فليغتس_كويرينج_فليغت_كويري_ويث_أقصى_ستوبس` | `fast_flights.querying.FlightQuery.with_max_stops` | دالة |
| `فاست_فليغتس_كويرينج_كويري` | `fast_flights.querying.Query` | دالة |
| `فاست_فليغتس_كويرينج_كويري_إلى_بايتات` | `fast_flights.querying.Query.to_bytes` | دالة |
| `فاست_فليغتس_كويرينج_كويري_إلى_نص` | `fast_flights.querying.Query.to_str` | دالة |
| `فاست_فليغتس_كويرينج_كويري_ب` | `fast_flights.querying.Query.pb` | دالة |
| `فاست_فليغتس_كويرينج_كويري_بارامس` | `fast_flights.querying.Query.params` | دالة |
| `فاست_فليغتس_كويرينج_كويري_جلب_تريب_نوع` | `fast_flights.querying.Query.get_trip_type` | دالة |
| `فاست_فليغتس_كويرينج_كويري_جلب_سيت_نوع` | `fast_flights.querying.Query.get_seat_type` | دالة |
| `فاست_فليغتس_كويرينج_كويري_ورل` | `fast_flights.querying.Query.url` | دالة |
| `فاست_فليغتس_موديل_اليانك` | `fast_flights.model.Alliance` | دالة |
| `فاست_فليغتس_موديل_جس_ميتاداتا` | `fast_flights.model.JsMetadata` | دالة |
| `فاست_فليغتس_موديل_سيمبل_تاريخ_ووقت` | `fast_flights.model.SimpleDatetime` | دالة |
| `فاست_فليغتس_موديل_سينجل_فليغت` | `fast_flights.model.SingleFlight` | دالة |
| `فاست_فليغتس_موديل_فليغتس` | `fast_flights.model.Flights` | دالة |
| `فاست_فليغتس_موديل_كاربون_يميسيون` | `fast_flights.model.CarbonEmission` | دالة |
| `فاست_فليغتس_موديل_يربورت` | `fast_flights.model.Airport` | دالة |
| `فاست_فليغتس_موديل_يرلين` | `fast_flights.model.Airline` | دالة |
| `فاست_فليغتس_يكسيبتيونس_فليغتس_نوت_فاوند` | `fast_flights.exceptions.FlightsNotFound` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_أساس_بيانات_ساورك_ينتيجراتيون` | `fast_flights.integrations.base.DataSourceIntegration` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_أساس_بيانات_ساورك_ينتيجراتيون_فيتش` | `fast_flights.integrations.base.DataSourceIntegration.fetch` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_أساس_جلب_ينف` | `fast_flights.integrations.base.get_env` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_أساس_فيتش_ينتيجراتيون` | `fast_flights.integrations.base.FetchIntegration` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_أساس_فيتش_ينتيجراتيون_فيتش_هتمل` | `fast_flights.integrations.base.FetchIntegration.fetch_html` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_بريغت_بيانات` | `fast_flights.integrations.bright_data.BrightData` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_بريغت_بيانات_فيتش_هتمل` | `fast_flights.integrations.bright_data.BrightData.fetch_html` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_إلى_تشيبير_التيرناتيف` | `fast_flights.integrations.searchapi.to_cheaper_alternative` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_إلى_نتيجة_موديل` | `fast_flights.integrations.searchapi.to_result_model` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_إلى_يرلين_لينك` | `fast_flights.integrations.searchapi.to_airline_link` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_امينيتيس` | `fast_flights.integrations.searchapi.Amenities` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بارامس_فروم_كويري` | `fast_flights.integrations.searchapi.params_from_query` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بارامس_فروم_ورل` | `fast_flights.integrations.searchapi.params_from_url` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بريك_هيستوري` | `fast_flights.integrations.searchapi.PriceHistory` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بريك_ينسيغتس` | `fast_flights.integrations.searchapi.PriceInsights` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بوكينج_خيار` | `fast_flights.integrations.searchapi.BookingOption` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_بوكينج_ريكويست` | `fast_flights.integrations.searchapi.BookingRequest` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_تشيبير_التيرناتيف` | `fast_flights.integrations.searchapi.CheaperAlternative` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_سيجمينت` | `fast_flights.integrations.searchapi.Segment` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_سيرتش_ابي` | `fast_flights.integrations.searchapi.SearchApi` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_سيرتش_ابي_فيتش` | `fast_flights.integrations.searchapi.SearchApi.fetch` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_فليغت` | `fast_flights.integrations.searchapi.Flight` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_كاربون_يميسيونس` | `fast_flights.integrations.searchapi.CarbonEmissions` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_ليوفير` | `fast_flights.integrations.searchapi.Layover` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_نتيجة` | `fast_flights.integrations.searchapi.Result` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_يربورت` | `fast_flights.integrations.searchapi.Airport` | دالة |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_يرلين_لينك` | `fast_flights.integrations.searchapi.AirlineLink` | دالة |
| `فاست_فليغتس_ب_فليغتس_ب_2_ADULT` | `fast_flights.pb.flights_pb2.ADULT` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_CHILD` | `fast_flights.pb.flights_pb2.CHILD` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_FIRST` | `fast_flights.pb.flights_pb2.FIRST` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_LESS_يميسيونس` | `fast_flights.pb.flights_pb2.LESS_EMISSIONS` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_MULTI_CITY` | `fast_flights.pb.flights_pb2.MULTI_CITY` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ONE_WAY` | `fast_flights.pb.flights_pb2.ONE_WAY` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ROUND_TRIP` | `fast_flights.pb.flights_pb2.ROUND_TRIP` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_بريميوم_يكونومي` | `fast_flights.pb.flights_pb2.PREMIUM_ECONOMY` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_بوسينيس` | `fast_flights.pb.flights_pb2.BUSINESS` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_SEAT` | `fast_flights.pb.flights_pb2.UNKNOWN_SEAT` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_TRIP` | `fast_flights.pb.flights_pb2.UNKNOWN_TRIP` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_باسينجير` | `fast_flights.pb.flights_pb2.UNKNOWN_PASSENGER` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ونكنون_يميسيونس` | `fast_flights.pb.flights_pb2.UNKNOWN_EMISSIONS` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_يكونومي` | `fast_flights.pb.flights_pb2.ECONOMY` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ينفانت_IN_SEAT` | `fast_flights.pb.flights_pb2.INFANT_IN_SEAT` | ثابت |
| `فاست_فليغتس_ب_فليغتس_ب_2_ينفانت_ON_LAP` | `fast_flights.pb.flights_pb2.INFANT_ON_LAP` | ثابت |
| `فاست_فليغتس_فيتشير_URL` | `fast_flights.fetcher.URL` | ثابت |
| `فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_URL` | `fast_flights.integrations.bright_data.URL` | ثابت |
| `فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_افتراضي_API_URL` | `fast_flights.integrations.bright_data.DEFAULT_API_URL` | ثابت |
| `فاست_فليغتس_ينتيجراتيونس_بريغت_بيانات_افتراضي_DATA_SERP_ZONE` | `fast_flights.integrations.bright_data.DEFAULT_DATA_SERP_ZONE` | ثابت |
| `فاست_فليغتس_ينتيجراتيونس_سيرتشابي_BASE_URL` | `fast_flights.integrations.searchapi.BASE_URL` | ثابت |
