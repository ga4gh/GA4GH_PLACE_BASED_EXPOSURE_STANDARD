from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.12.0"
version = "0.1.0"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'annotations': {'ga4gh_maturity': {'tag': 'ga4gh_maturity', 'value': 'Draft'},
                     'ga4gh_product_type': {'tag': 'ga4gh_product_type',
                                            'value': 'Data Model or Ontology'}},
     'default_prefix': 'expo',
     'default_range': 'string',
     'description': 'Describes how an environmental exposure dataset was linked to '
                    'cohort participants. One ExposureLinkageRecord describes one '
                    'exposure variable linked in one cohort. Developed by the '
                    'GA4GH Human Exposome Data Standards Study Group; converted '
                    'from "Implementation 1 - GA4GH Metadata Schema".',
     'id': 'https://w3id.org/ga4gh/exposure-linkage',
     'imports': ['linkml:types'],
     'in_language': 'en',
     'keywords': ['exposome',
                  'environmental exposure',
                  'place-based exposure',
                  'spatial linkage',
                  'cohort metadata',
                  'GA4GH'],
     'license': 'Apache-2.0',
     'name': 'exposure_linkage',
     'prefixes': {'CAS': {'prefix_prefix': 'CAS',
                          'prefix_reference': 'https://identifiers.org/cas:'},
                  'CHEBI': {'prefix_prefix': 'CHEBI',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/CHEBI_'},
                  'DTXSID': {'prefix_prefix': 'DTXSID',
                             'prefix_reference': 'https://comptox.epa.gov/dashboard/chemical/details/'},
                  'ENVO': {'prefix_prefix': 'ENVO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/ENVO_'},
                  'ExO': {'prefix_prefix': 'ExO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/ExO_'},
                  'INCHIKEY': {'prefix_prefix': 'INCHIKEY',
                               'prefix_reference': 'https://identifiers.org/inchikey:'},
                  'MESH': {'prefix_prefix': 'MESH',
                           'prefix_reference': 'http://id.nlm.nih.gov/mesh/'},
                  'ORCID': {'prefix_prefix': 'ORCID',
                            'prefix_reference': 'https://orcid.org/'},
                  'PUBCHEM': {'prefix_prefix': 'PUBCHEM',
                              'prefix_reference': 'http://rdf.ncbi.nlm.nih.gov/pubchem/compound/CID'},
                  'bibo': {'prefix_prefix': 'bibo',
                           'prefix_reference': 'http://purl.org/ontology/bibo/'},
                  'expo': {'prefix_prefix': 'expo',
                           'prefix_reference': 'https://w3id.org/ga4gh/exposure-linkage/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'}},
     'see_also': ['https://www.ga4gh.org/product/human-exposome-data-standards/',
                  'https://doi.org/10.5281/zenodo.21877291',
                  'https://github.com/ga4gh/GA4GH_PLACE_BASED_EXPOSURE_STANDARD'],
     'source_file': 'src/exposure_linkage/schema/exposure_linkage.yaml',
     'status': 'bibo:draft',
     'title': 'GA4GH Place-Based Exposure Metadata Schema',
     'types': {'CURIE': {'base': 'URIorCURIE',
                         'description': 'Compact identifier, e.g. INCHIKEY:..., '
                                        'ENVO:..., MESH:...',
                         'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
                         'name': 'CURIE',
                         'pattern': '^[A-Za-z][A-Za-z0-9_.]*:\\S+$',
                         'typeof': 'uriorcurie',
                         'uri': 'xsd:anyURI'},
               'PartialDate': {'base': 'str',
                               'description': 'ISO 8601 YYYY, YYYY-MM or '
                                              'YYYY-MM-DD.',
                               'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
                               'name': 'PartialDate',
                               'pattern': '^\\d{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12]\\d|3[01]))?)?$',
                               'typeof': 'string',
                               'uri': 'xsd:string'},
               'PartialDateOrOngoing': {'base': 'str',
                                        'description': 'ISO 8601 YYYY, YYYY-MM or '
                                                       'YYYY-MM-DD, or Ongoing.',
                                        'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
                                        'name': 'PartialDateOrOngoing',
                                        'pattern': '^(\\d{4}(-(0[1-9]|1[0-2])(-(0[1-9]|[12]\\d|3[01]))?)?|Ongoing)$',
                                        'typeof': 'string',
                                        'uri': 'xsd:string'},
               'RegionCode': {'base': 'str',
                              'description': 'ISO 3166-1 alpha-2 or ISO 3166-2 '
                                             'subdivision (e.g. US-NC).',
                              'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
                              'name': 'RegionCode',
                              'pattern': '^(AD|AE|AF|AG|AI|AL|AM|AO|AQ|AR|AS|AT|AU|AW|AX|AZ|BA|BB|BD|BE|BF|BG|BH|BI|BJ|BL|BM|BN|BO|BQ|BR|BS|BT|BV|BW|BY|BZ|CA|CC|CD|CF|CG|CH|CI|CK|CL|CM|CN|CO|CR|CU|CV|CW|CX|CY|CZ|DE|DJ|DK|DM|DO|DZ|EC|EE|EG|EH|ER|ES|ET|FI|FJ|FK|FM|FO|FR|GA|GB|GD|GE|GF|GG|GH|GI|GL|GM|GN|GP|GQ|GR|GS|GT|GU|GW|GY|HK|HM|HN|HR|HT|HU|ID|IE|IL|IM|IN|IO|IQ|IR|IS|IT|JE|JM|JO|JP|KE|KG|KH|KI|KM|KN|KP|KR|KW|KY|KZ|LA|LB|LC|LI|LK|LR|LS|LT|LU|LV|LY|MA|MC|MD|ME|MF|MG|MH|MK|ML|MM|MN|MO|MP|MQ|MR|MS|MT|MU|MV|MW|MX|MY|MZ|NA|NC|NE|NF|NG|NI|NL|NO|NP|NR|NU|NZ|OM|PA|PE|PF|PG|PH|PK|PL|PM|PN|PR|PS|PT|PW|PY|QA|RE|RO|RS|RU|RW|SA|SB|SC|SD|SE|SG|SH|SI|SJ|SK|SL|SM|SN|SO|SR|SS|ST|SV|SX|SY|SZ|TC|TD|TF|TG|TH|TJ|TK|TL|TM|TN|TO|TR|TT|TV|TW|TZ|UA|UG|UM|US|UY|UZ|VA|VC|VE|VG|VI|VN|VU|WF|WS|YE|YT|ZA|ZM|ZW)(-[A-Z0-9]{1,3})?$',
                              'typeof': 'string',
                              'uri': 'xsd:string'},
               'UcumCode': {'base': 'str',
                            'description': 'UCUM case-sensitive code, e.g. ug/m3, '
                                           'ng/m3, [ppb], [ppm], Cel, mm, m/s, '
                                           'W/m2, /km2, %, 1 (dimensionless '
                                           'index). dB(A) has no UCUM code - use '
                                           '"dB" with weighting recorded in '
                                           'exposure_variable.',
                            'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
                            'name': 'UcumCode',
                            'pattern': '\\S',
                            'typeof': 'string',
                            'uri': 'xsd:string'}}} )

class CountryCodeEnum(str, Enum):
    """
    ISO 3166-1 alpha-2, officially assigned codes (GB, not UK).
    """
    AD = "AD"
    AE = "AE"
    AF = "AF"
    AG = "AG"
    AI = "AI"
    AL = "AL"
    AM = "AM"
    AO = "AO"
    AQ = "AQ"
    AR = "AR"
    AS = "AS"
    AT = "AT"
    AU = "AU"
    AW = "AW"
    AX = "AX"
    AZ = "AZ"
    BA = "BA"
    BB = "BB"
    BD = "BD"
    BE = "BE"
    BF = "BF"
    BG = "BG"
    BH = "BH"
    BI = "BI"
    BJ = "BJ"
    BL = "BL"
    BM = "BM"
    BN = "BN"
    BO = "BO"
    BQ = "BQ"
    BR = "BR"
    BS = "BS"
    BT = "BT"
    BV = "BV"
    BW = "BW"
    BY = "BY"
    BZ = "BZ"
    CA = "CA"
    CC = "CC"
    CD = "CD"
    CF = "CF"
    CG = "CG"
    CH = "CH"
    CI = "CI"
    CK = "CK"
    CL = "CL"
    CM = "CM"
    CN = "CN"
    CO = "CO"
    CR = "CR"
    CU = "CU"
    CV = "CV"
    CW = "CW"
    CX = "CX"
    CY = "CY"
    CZ = "CZ"
    DE = "DE"
    DJ = "DJ"
    DK = "DK"
    DM = "DM"
    DO = "DO"
    DZ = "DZ"
    EC = "EC"
    EE = "EE"
    EG = "EG"
    EH = "EH"
    ER = "ER"
    ES = "ES"
    ET = "ET"
    FI = "FI"
    FJ = "FJ"
    FK = "FK"
    FM = "FM"
    FO = "FO"
    FR = "FR"
    GA = "GA"
    GB = "GB"
    GD = "GD"
    GE = "GE"
    GF = "GF"
    GG = "GG"
    GH = "GH"
    GI = "GI"
    GL = "GL"
    GM = "GM"
    GN = "GN"
    GP = "GP"
    GQ = "GQ"
    GR = "GR"
    GS = "GS"
    GT = "GT"
    GU = "GU"
    GW = "GW"
    GY = "GY"
    HK = "HK"
    HM = "HM"
    HN = "HN"
    HR = "HR"
    HT = "HT"
    HU = "HU"
    ID = "ID"
    IE = "IE"
    IL = "IL"
    IM = "IM"
    IN = "IN"
    IO = "IO"
    IQ = "IQ"
    IR = "IR"
    IS = "IS"
    IT = "IT"
    JE = "JE"
    JM = "JM"
    JO = "JO"
    JP = "JP"
    KE = "KE"
    KG = "KG"
    KH = "KH"
    KI = "KI"
    KM = "KM"
    KN = "KN"
    KP = "KP"
    KR = "KR"
    KW = "KW"
    KY = "KY"
    KZ = "KZ"
    LA = "LA"
    LB = "LB"
    LC = "LC"
    LI = "LI"
    LK = "LK"
    LR = "LR"
    LS = "LS"
    LT = "LT"
    LU = "LU"
    LV = "LV"
    LY = "LY"
    MA = "MA"
    MC = "MC"
    MD = "MD"
    ME = "ME"
    MF = "MF"
    MG = "MG"
    MH = "MH"
    MK = "MK"
    ML = "ML"
    MM = "MM"
    MN = "MN"
    MO = "MO"
    MP = "MP"
    MQ = "MQ"
    MR = "MR"
    MS = "MS"
    MT = "MT"
    MU = "MU"
    MV = "MV"
    MW = "MW"
    MX = "MX"
    MY = "MY"
    MZ = "MZ"
    NA = "NA"
    NC = "NC"
    NE = "NE"
    NF = "NF"
    NG = "NG"
    NI = "NI"
    NL = "NL"
    NO = "NO"
    NP = "NP"
    NR = "NR"
    NU = "NU"
    NZ = "NZ"
    OM = "OM"
    PA = "PA"
    PE = "PE"
    PF = "PF"
    PG = "PG"
    PH = "PH"
    PK = "PK"
    PL = "PL"
    PM = "PM"
    PN = "PN"
    PR = "PR"
    PS = "PS"
    PT = "PT"
    PW = "PW"
    PY = "PY"
    QA = "QA"
    RE = "RE"
    RO = "RO"
    RS = "RS"
    RU = "RU"
    RW = "RW"
    SA = "SA"
    SB = "SB"
    SC = "SC"
    SD = "SD"
    SE = "SE"
    SG = "SG"
    SH = "SH"
    SI = "SI"
    SJ = "SJ"
    SK = "SK"
    SL = "SL"
    SM = "SM"
    SN = "SN"
    SO = "SO"
    SR = "SR"
    SS = "SS"
    ST = "ST"
    SV = "SV"
    SX = "SX"
    SY = "SY"
    SZ = "SZ"
    TC = "TC"
    TD = "TD"
    TF = "TF"
    TG = "TG"
    TH = "TH"
    TJ = "TJ"
    TK = "TK"
    TL = "TL"
    TM = "TM"
    TN = "TN"
    TO = "TO"
    TR = "TR"
    TT = "TT"
    TV = "TV"
    TW = "TW"
    TZ = "TZ"
    UA = "UA"
    UG = "UG"
    UM = "UM"
    US = "US"
    UY = "UY"
    UZ = "UZ"
    VA = "VA"
    VC = "VC"
    VE = "VE"
    VG = "VG"
    VI = "VI"
    VN = "VN"
    VU = "VU"
    WF = "WF"
    WS = "WS"
    YE = "YE"
    YT = "YT"
    ZA = "ZA"
    ZM = "ZM"
    ZW = "ZW"


class ExposureDomainEnum(str, Enum):
    AIR_POLLUTION = "AIR_POLLUTION"
    CLIMATE_WEATHER = "CLIMATE_WEATHER"
    GREEN_SPACE = "GREEN_SPACE"
    BLUE_SPACE = "BLUE_SPACE"
    NOISE = "NOISE"
    SOCIODEMOGRAPHIC = "SOCIODEMOGRAPHIC"
    BUILT_ENVIRONMENT = "BUILT_ENVIRONMENT"
    WATER_QUALITY = "WATER_QUALITY"
    LIGHT_POLLUTION = "LIGHT_POLLUTION"
    BIODIVERSITY = "BIODIVERSITY"
    INDOOR_HOME_ENVIRONMENT = "INDOOR_HOME_ENVIRONMENT"
    OTHER = "OTHER"
    """
    Other (specify in domain_other).
    """


class DataOriginEnum(str, Enum):
    MONITORING_STATION = "MONITORING_STATION"
    """
    Monitoring station (direct measurement)
    """
    LAND_USE_REGRESSION = "LAND_USE_REGRESSION"
    CHEMICAL_TRANSPORT_MODEL = "CHEMICAL_TRANSPORT_MODEL"
    """
    Chemical Transport Model (CTM/dispersion)
    """
    SATELLITE_DERIVED = "SATELLITE_DERIVED"
    PERSONAL_MONITOR = "PERSONAL_MONITOR"
    """
    Personal monitor / wearable
    """
    QUESTIONNAIRE = "QUESTIONNAIRE"
    """
    Questionnaire / self-report. No separate linkage step, so the linkage fields can be NOT_APPLICABLE.
    """
    ADMINISTRATIVE_RECORD = "ADMINISTRATIVE_RECORD"
    """
    Administrative record / registry linkage
    """
    REANALYSIS = "REANALYSIS"
    """
    Reanalysis products such as ERA5.
    """
    OTHER = "OTHER"
    """
    Other (specify in origin_other).
    """


class GeographicScopeEnum(str, Enum):
    COUNTRIES_OR_REGIONS = "COUNTRIES_OR_REGIONS"
    EU27 = "EU27"
    GLOBAL = "GLOBAL"


class SpatialResolutionTypeEnum(str, Enum):
    GRID_METRIC = "GRID_METRIC"
    GRID_DEGREE = "GRID_DEGREE"
    ADMINISTRATIVE_UNIT = "ADMINISTRATIVE_UNIT"
    POINT_ADDRESS = "POINT_ADDRESS"
    POINT_GPS = "POINT_GPS"
    OTHER = "OTHER"
    """
    Other, e.g. a monitoring station network or vector features (specify in type_other).
    """


class TemporalResolutionEnum(str, Enum):
    SUB_HOURLY = "SUB_HOURLY"
    HOURLY = "HOURLY"
    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    SEASONAL = "SEASONAL"
    ANNUAL = "ANNUAL"
    MULTI_YEAR_AVERAGE = "MULTI_YEAR_AVERAGE"
    EVENT_BASED = "EVENT_BASED"
    """
    Event-based (irregular)
    """
    STATIC = "STATIC"
    """
    Static (single reference year, does not change)
    """
    PERIODIC_UPDATE = "PERIODIC_UPDATE"
    """
    Periodic update (specify in update_frequency).
    """
    OTHER = "OTHER"
    """
    Other (specify in temporal_resolution_other).
    """


class ValidationMetricEnum(str, Enum):
    R2 = "R2"
    RMSE = "RMSE"
    NRMSE_PCT = "NRMSE_PCT"
    """
    Normalized RMSE (NRMSE), in %.
    """
    MEAN_BIAS = "MEAN_BIAS"
    RELATIVE_BIAS_PCT = "RELATIVE_BIAS_PCT"
    """
    Relative bias, in %.
    """
    PEARSON_R = "PEARSON_R"
    """
    Correlation with ground-based monitors (r).
    """
    OTHER = "OTHER"
    """
    Other (specify in metric_other).
    """


class ValidationDesignEnum(str, Enum):
    LOOCV_SPATIAL = "LOOCV_SPATIAL"
    INDEPENDENT_TEST_SET_SPATIAL = "INDEPENDENT_TEST_SET_SPATIAL"
    TEMPORAL = "TEMPORAL"
    OVERALL = "OVERALL"
    GROUND_MONITOR_COMPARISON = "GROUND_MONITOR_COMPARISON"
    OTHER = "OTHER"
    """
    Other (specify in validation_design_other).
    """


class UncertaintyTypeEnum(str, Enum):
    NOT_AVAILABLE = "NOT_AVAILABLE"
    SD_PER_UNIT = "SD_PER_UNIT"
    """
    SD per grid cell / prediction unit.
    """
    PREDICTION_INTERVAL_95 = "PREDICTION_INTERVAL_95"
    """
    95% prediction interval per grid cell / prediction unit.
    """
    FULL_PREDICTIVE_DISTRIBUTION = "FULL_PREDICTIVE_DISTRIBUTION"
    MODEL_LEVEL_RMSE_ONLY = "MODEL_LEVEL_RMSE_ONLY"
    """
    Model-level RMSE only (see validation_metrics).
    """
    OTHER = "OTHER"
    """
    Other (specify in type_other).
    """


class SpatialLinkageUnitEnum(str, Enum):
    GEOCODED_ADDRESS = "GEOCODED_ADDRESS"
    """
    Individual geocoded address point
    """
    GPS_COORDINATE = "GPS_COORDINATE"
    """
    GPS coordinate (individual)
    """
    POSTCODE_CENTROID = "POSTCODE_CENTROID"
    """
    Postcode / ZIP code centroid
    """
    CENSUS_TRACT_CENTROID = "CENSUS_TRACT_CENTROID"
    """
    Census tract / DA centroid
    """
    LSOA_CENTROID = "LSOA_CENTROID"
    """
    LSOA / SOA centroid
    """
    MUNICIPALITY_CENTROID = "MUNICIPALITY_CENTROID"
    """
    Municipality / district centroid
    """
    POPULATION_WEIGHTED_CENTROID = "POPULATION_WEIGHTED_CENTROID"
    """
    Population-weighted centroid of another areal unit.
    """
    AREA_WEIGHTED_CENTROID = "AREA_WEIGHTED_CENTROID"
    """
    Area-weighted centroid of another areal unit.
    """
    GRID_CELL_CONTAINING_ADDRESS = "GRID_CELL_CONTAINING_ADDRESS"
    NOT_APPLICABLE = "NOT_APPLICABLE"
    """
    Questionnaire / self-report data, no linkage step.
    """


class CentroidWeightingEnum(str, Enum):
    GEOMETRIC = "GEOMETRIC"
    POPULATION_WEIGHTED = "POPULATION_WEIGHTED"


class LinkageOperationEnum(str, Enum):
    POINT_IN_POLYGON = "POINT_IN_POLYGON"
    """
    Value at address point or centroid
    """
    CIRCULAR_BUFFER = "CIRCULAR_BUFFER"
    NETWORK_BUFFER = "NETWORK_BUFFER"
    NEAREST_FEATURE = "NEAREST_FEATURE"
    """
    Nearest feature / nearest neighbour
    """
    AREAL_INTERPOLATION = "AREAL_INTERPOLATION"
    INTERSECTION = "INTERSECTION"
    KERNEL_DENSITY_WEIGHTED = "KERNEL_DENSITY_WEIGHTED"
    ADMINISTRATIVE_ASSIGNMENT = "ADMINISTRATIVE_ASSIGNMENT"
    """
    Administrative unit assignment (no geocoding)
    """
    NOT_APPLICABLE = "NOT_APPLICABLE"
    """
    Questionnaire / self-report data, no linkage step.
    """


class NetworkModeEnum(str, Enum):
    WALKING = "WALKING"
    CYCLING = "CYCLING"
    DRIVING = "DRIVING"
    PUBLIC_TRANSPORT = "PUBLIC_TRANSPORT"


class GeocodingPrecisionEnum(str, Enum):
    BUILDING = "BUILDING"
    """
    < 5 m
    """
    PARCEL = "PARCEL"
    """
    < 10 m
    """
    STREET = "STREET"
    """
    < 50 m
    """
    POSTCODE_CENTROID = "POSTCODE_CENTROID"
    """
    < 500 m
    """
    CENSUS_UNIT_CENTROID = "CENSUS_UNIT_CENTROID"
    """
    > 500 m
    """
    MIXED = "MIXED"
    """
    Mixed (specify % at each level in geocoding_mixed_breakdown).
    """
    UNKNOWN = "UNKNOWN"
    """
    Not assessed / unknown
    """
    OTHER = "OTHER"
    """
    Other (specify in geocoding_precision_other).
    """


class AggregationEnum(str, Enum):
    ANNUAL_MEAN = "ANNUAL_MEAN"
    MONTHLY_MEAN = "MONTHLY_MEAN"
    DAILY_MEAN = "DAILY_MEAN"
    DAILY_MAX = "DAILY_MAX"
    DAILY_MIN = "DAILY_MIN"
    EIGHT_HOUR_MEAN = "EIGHT_HOUR_MEAN"
    WARM_SEASON_MEAN = "WARM_SEASON_MEAN"
    COLD_SEASON_MEAN = "COLD_SEASON_MEAN"
    NIGHT_TIME_MEAN = "NIGHT_TIME_MEAN"
    MULTI_YEAR_MEAN = "MULTI_YEAR_MEAN"
    """
    Multi-year mean (specify N in aggregation_years).
    """
    CUMULATIVE_SUM = "CUMULATIVE_SUM"
    PERCENTILE = "PERCENTILE"
    """
    Nth percentile (specify N in aggregation_percentile).
    """
    PRESENCE_ABSENCE = "PRESENCE_ABSENCE"
    """
    Presence/absence (binary)
    """
    DISTANCE_TO_NEAREST = "DISTANCE_TO_NEAREST"
    """
    Distance (nearest feature)
    """
    COUNT_WITHIN_BUFFER = "COUNT_WITHIN_BUFFER"
    COMPOSITE_INDEX = "COMPOSITE_INDEX"
    """
    Index score (composite)
    """
    RAW_TIME_SERIES = "RAW_TIME_SERIES"
    """
    Raw time series (no aggregation)
    """
    MEAN_WITHIN_CIRCULAR_BUFFER = "MEAN_WITHIN_CIRCULAR_BUFFER"
    """
    Mean within circular buffer (radius in buffer_radii_m).
    """
    MEAN_WITHIN_NETWORK_BUFFER = "MEAN_WITHIN_NETWORK_BUFFER"
    """
    Mean within network buffer (mode and distance in network_mode, network_distance_m or network_time_min).
    """
    KERNEL_DENSITY_WEIGHTED_AVERAGE = "KERNEL_DENSITY_WEIGHTED_AVERAGE"
    """
    Kernel density weighted average (bandwidth and grid resolution in kernel_bandwidth_m and kernel_grid_resolution_m).
    """
    OTHER = "OTHER"
    """
    Other (specify in aggregation_other).
    """
    NOT_APPLICABLE = "NOT_APPLICABLE"
    """
    Questionnaire / self-report data, no linkage step.
    """


class CoverageUnitEnum(str, Enum):
    PARTICIPANTS = "PARTICIPANTS"
    HOUSEHOLDS = "HOUSEHOLDS"
    CLINICAL_SITES = "CLINICAL_SITES"
    HOSPITALS = "HOSPITALS"
    GEOGRAPHIC_UNITS = "GEOGRAPHIC_UNITS"


class ExposureWindowEnum(str, Enum):
    YEAR_BEFORE_RECRUITMENT = "YEAR_BEFORE_RECRUITMENT"
    N_YEARS_BEFORE_INDEX = "N_YEARS_BEFORE_INDEX"
    """
    N-year average prior to index date (specify N in exposure_window_years).
    """
    PRENATAL = "PRENATAL"
    """
    Prenatal (specify trimesters).
    """
    PERICONCEPTION = "PERICONCEPTION"
    INFANCY = "INFANCY"
    """
    Infancy (0-1 year)
    """
    EARLY_CHILDHOOD = "EARLY_CHILDHOOD"
    """
    Early childhood (0-5 years)
    """
    ADOLESCENCE = "ADOLESCENCE"
    LIFETIME_CUMULATIVE = "LIFETIME_CUMULATIVE"
    TIME_VARYING_ANNUAL = "TIME_VARYING_ANNUAL"
    """
    Time-varying: annual estimates across follow-up period
    """
    CRITICAL_WINDOW = "CRITICAL_WINDOW"
    """
    Critical window (specify age range or stage in exposure_window_detail).
    """
    OTHER = "OTHER"
    """
    Other (specify in exposure_window_other).
    """


class TrimesterEnum(str, Enum):
    FIRST = "FIRST"
    SECOND = "SECOND"
    THIRD = "THIRD"


class ResidentialHistoryEnum(str, Enum):
    BASELINE_ONLY = "BASELINE_ONLY"
    """
    Baseline address only
    """
    FULL_HISTORY = "FULL_HISTORY"
    """
    Full residential history (all moves captured)
    """
    PARTIAL_HISTORY = "PARTIAL_HISTORY"
    """
    Partial history (specify years or waves in residential_history_detail).
    """
    NOT_APPLICABLE = "NOT_APPLICABLE"
    """
    Not applicable (cross-sectional)
    """
    UNKNOWN = "UNKNOWN"
    OTHER = "OTHER"
    """
    Other (specify in residential_history_other).
    """



class ExposureLinkageCollection(ConfiguredBaseModel):
    """
    Container so one file can hold many records.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage', 'tree_root': True})

    records: list[ExposureLinkageRecord] = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageCollection']} })


class ExposureLinkageRecord(ConfiguredBaseModel):
    """
    One exposure variable linked to one cohort.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'NOT_APPLICABLE spatial linkage unit is only for '
                                   'questionnaire data.',
                    'postconditions': {'slot_conditions': {'source_data': {'name': 'source_data',
                                                                           'range_expression': {'slot_conditions': {'origin': {'equals_string': 'QUESTIONNAIRE',
                                                                                                                               'name': 'origin'}}}}}},
                    'preconditions': {'slot_conditions': {'linkage': {'name': 'linkage',
                                                                      'range_expression': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'NOT_APPLICABLE',
                                                                                                                                        'name': 'spatial_linkage_unit'}}}}}}},
                   {'description': 'NOT_APPLICABLE linkage operation is only for '
                                   'questionnaire data.',
                    'postconditions': {'slot_conditions': {'source_data': {'name': 'source_data',
                                                                           'range_expression': {'slot_conditions': {'origin': {'equals_string': 'QUESTIONNAIRE',
                                                                                                                               'name': 'origin'}}}}}},
                    'preconditions': {'slot_conditions': {'linkage': {'name': 'linkage',
                                                                      'range_expression': {'slot_conditions': {'operation': {'equals_string': 'NOT_APPLICABLE',
                                                                                                                             'name': 'operation'}}}}}}}]})

    id: str = Field(default=..., description="""Stable record identifier, e.g. UKB-NO2-ELAPSE-2010.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageRecord']} })
    cohort: Cohort = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageRecord']} })
    exposure: ExposureVariable = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageRecord']} })
    source_data: SourceDataset = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageRecord']} })
    linkage: Linkage = Field(default=..., description="""For questionnaire / self-report data there is no separate step linking environmental data to participants: use NOT_APPLICABLE for spatial_linkage_unit, operation and aggregation. NOT_APPLICABLE is only allowed when source_data.origin = QUESTIONNAIRE.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageRecord']} })
    creators: Optional[list[Person]] = Field(default=None, title="Creator(s)", description="""Main researchers involved.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureLinkageRecord'], 'recommended': True} })


class Cohort(ConfiguredBaseModel):
    """
    The cohort or study that collected or linked this exposure data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'title': 'Cohort / Study Name / Exposure Resource'})

    name: str = Field(default=..., title="Cohort / Study Name / Exposure Resource", description="""The full name of the cohort or study that collected or linked this exposure data, e.g. UK Biobank.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort', 'ExposureVariable', 'Person']} })
    acronym: str = Field(default=..., description="""The acronym of the cohort or study, e.g. UKB.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })
    collection_countries: list[CountryCodeEnum] = Field(default=..., title="Country or territory of Cohort Participant Data Collection", description="""The country or countries in which study participants were recruited and/or in which the environmental exposure data were collected. Use ISO 3166-1 alpha-2 codes.""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort']} })

    @field_validator('name')
    def pattern_name(cls, v):
        pattern=re.compile(r"\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid name format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid name format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('acronym')
    def pattern_acronym(cls, v):
        pattern=re.compile(r"\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid acronym format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid acronym format: {v}"
            raise ValueError(err_msg)
        return v


class ExposureVariable(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'OTHER domain must be specified.',
                    'postconditions': {'slot_conditions': {'domain_other': {'name': 'domain_other',
                                                                            'required': True}}},
                    'preconditions': {'slot_conditions': {'domain': {'equals_string': 'OTHER',
                                                                     'name': 'domain'}}}}]})

    domain: ExposureDomainEnum = Field(default=..., title="Exposure Domain", description="""The top-level category of the exposure. Classifies the type of environmental stressor.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureVariable']} })
    domain_other: Optional[str] = Field(default=None, description="""Required when domain = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureVariable']} })
    name: str = Field(default=..., title="Exposure Variable Name", description="""The specific, standardised name of the individual exposure variable being described, mapped where possible to an ontology or taxonomy, e.g. NO2, PM2.5, O3, Lden, NDVI, LST, or a sociodemographic index name.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort', 'ExposureVariable', 'Person']} })
    ontology_terms: Optional[list[URIorCURIE]] = Field(default=None, title="Ontology/Taxonomy Term ID", description="""Ontology terms for the exposure variable, if available. Include all relevant terms. Chemicals: INCHIKEY (preferred), CHEBI, DTXSID, PUBCHEM, CAS. Physical/environmental: ExO, ENVO, MESH. Leave out if there is no standard ID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureVariable'], 'recommended': True} })
    unit: str = Field(default=..., title="Unit of Measure", description="""The physical or index unit in which the exposure value is expressed. Use UCUM symbols where applicable. N/A for categorical variables.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureVariable', 'ValidationMetric', 'Uncertainty']} })

    @field_validator('name')
    def pattern_name(cls, v):
        pattern=re.compile(r"\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid name format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid name format: {v}"
            raise ValueError(err_msg)
        return v


class SourceDataset(ConfiguredBaseModel):
    """
    The upstream exposure product (model, satellite, monitors...).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'OTHER origin must be specified.',
                    'postconditions': {'slot_conditions': {'origin_other': {'name': 'origin_other',
                                                                            'required': True}}},
                    'preconditions': {'slot_conditions': {'origin': {'equals_string': 'OTHER',
                                                                     'name': 'origin'}}}},
                   {'description': 'OTHER temporal resolution must be specified.',
                    'postconditions': {'slot_conditions': {'temporal_resolution_other': {'name': 'temporal_resolution_other',
                                                                                         'required': True}}},
                    'preconditions': {'slot_conditions': {'temporal_resolution': {'equals_string': 'OTHER',
                                                                                  'name': 'temporal_resolution'}}}},
                   {'description': 'Periodic update needs a frequency.',
                    'postconditions': {'slot_conditions': {'update_frequency': {'name': 'update_frequency',
                                                                                'required': True}}},
                    'preconditions': {'slot_conditions': {'temporal_resolution': {'equals_string': 'PERIODIC_UPDATE',
                                                                                  'name': 'temporal_resolution'}}}}]})

    origin: DataOriginEnum = Field(default=..., title="Origin of the data", description="""The method by which the underlying environmental data were generated or measured. For modelled products, record the model type here and the model name and version in dataset_name and dataset_version. This field describes the environmental data, not the linkage to participants.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    origin_other: Optional[str] = Field(default=None, description="""Required when origin = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    dataset_name: str = Field(default=..., title="Model / Dataset Name and Version", description="""The specific model, product, or dataset name, e.g. ELAPSE LUR, ERA5, MODIS MOD13A3. Multiple versions of the same model produce different exposure estimates, so the version is recorded separately.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    dataset_version: str = Field(default=..., description="""Version number or release year, e.g. 2.0, 006, 2023.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    dataset_version_date: Optional[str] = Field(default=None, description="""Model / dataset version date, YYYY or YYYY-MM.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    citations: list[Citation] = Field(default=..., title="Data Source Citation / URL", description="""Citable references (DOI, URL, or bibliographic citation) for the dataset or model used to derive the exposure. Where the reported variable is itself derived from an upstream modelled product (e.g. AQI, heat index), include citations for both the upstream source and the product used by the cohort.""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    geographic_coverage: GeographicCoverage = Field(default=..., title="Geographic Coverage of source data", description="""The geographic extent over which the exposure data are available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    spatial_resolution: SpatialResolution = Field(default=..., title="Spatial Resolution of Environmental Data", description="""The size of the grid cell, or the geographic unit, at which the exposure is available.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    temporal_coverage: TemporalCoverage = Field(default=..., title="Date Coverage", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    temporal_resolution: TemporalResolutionEnum = Field(default=..., title="Temporal Resolution", description="""The finest time grain at which exposure values are natively available in the dataset, before any further aggregation for analysis. Not the same as linkage.aggregation, which records what was used in the analysis.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    temporal_resolution_other: Optional[str] = Field(default=None, description="""Required when temporal_resolution = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    update_frequency: Optional[str] = Field(default=None, description="""Required when temporal_resolution = PERIODIC_UPDATE, e.g. every 5 years.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    validation_metrics: Optional[list[ValidationMetric]] = Field(default=None, title="Exposure Data Model / Data Validation Status", description="""Whether the exposure model or dataset has been evaluated against ground-based observations or direct measurements, and if so, the reported performance metrics. Validation here refers to evaluation on data not used in model training (e.g. a held-out test set, leave-one-out cross-validation, or an independent monitoring dataset). For LUR models, report spatial R2. Where temporal variation is also modelled, report temporal R2 separately.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset'], 'recommended': True} })
    validation_reported: Optional[bool] = Field(default=None, description="""false means \"Not validated / not reported\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset']} })
    uncertainty: Optional[list[Uncertainty]] = Field(default=None, title="Uncertainty / Prediction Measures", description="""Whether the exposure model or dataset provides quantified uncertainty estimates for individual predictions (per grid cell or location estimate), and if so, the form they take. List one entry per form where several are provided (e.g. SD and 95% prediction interval). Not the same as the validation metrics, which describe overall model performance.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SourceDataset'], 'recommended': True} })

    @field_validator('dataset_name')
    def pattern_dataset_name(cls, v):
        pattern=re.compile(r"\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid dataset_name format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid dataset_name format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('dataset_version')
    def pattern_dataset_version(cls, v):
        pattern=re.compile(r"\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid dataset_version format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid dataset_version format: {v}"
            raise ValueError(err_msg)
        return v


class Citation(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'any_of': [{'slot_conditions': {'doi': {'name': 'doi', 'required': True}}},
                    {'slot_conditions': {'url': {'name': 'url', 'required': True}}},
                    {'slot_conditions': {'text': {'name': 'text', 'required': True}}}],
         'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'A URL needs an access date.',
                    'postconditions': {'slot_conditions': {'accessed': {'name': 'accessed',
                                                                        'required': True}}},
                    'preconditions': {'slot_conditions': {'url': {'name': 'url',
                                                                  'required': True}}}}]})

    doi: Optional[str] = Field(default=None, description="""DOI (preferred), e.g. doi:10.1234/abcd or 10.1234/abcd.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Citation']} })
    url: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Citation']} })
    accessed: Optional[date] = Field(default=None, description="""Access date, YYYY-MM-DD. Required when url is given.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Citation']} })
    text: Optional[str] = Field(default=None, description="""Bibliographic citation, e.g. Author et al. (YYYY). Journal.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Citation']} })
    used_for_linkage: Optional[bool] = Field(default=None, description="""true for the data used to link (the * in the spreadsheet). Mark at least one citation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Citation'], 'recommended': True} })

    @field_validator('doi')
    def pattern_doi(cls, v):
        pattern=re.compile(r"^(doi:)?10\.\d{4,9}/\S+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid doi format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid doi format: {v}"
            raise ValueError(err_msg)
        return v


class GeographicCoverage(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'Country/region scope needs region codes.',
                    'postconditions': {'slot_conditions': {'regions': {'name': 'regions',
                                                                       'required': True}}},
                    'preconditions': {'slot_conditions': {'scope': {'equals_string': 'COUNTRIES_OR_REGIONS',
                                                                    'name': 'scope'}}}}]})

    scope: GeographicScopeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['GeographicCoverage']} })
    regions: Optional[list[str]] = Field(default=None, description="""ISO 3166-1 alpha-2 country codes or ISO 3166-2 subdivisions (e.g. US-NC). Required when scope = COUNTRIES_OR_REGIONS.""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['GeographicCoverage']} })
    description: Optional[str] = Field(default=None, description="""Optional region description, e.g. \"UK-wide\", \"multiple provinces\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['GeographicCoverage']} })


class SpatialResolution(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'OTHER spatial resolution type must be specified.',
                    'postconditions': {'slot_conditions': {'type_other': {'name': 'type_other',
                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'OTHER',
                                                                   'name': 'type'}}}},
                   {'description': 'Metric grid needs cell size.',
                    'postconditions': {'slot_conditions': {'cell_height': {'name': 'cell_height',
                                                                           'required': True},
                                                           'cell_width': {'name': 'cell_width',
                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'GRID_METRIC',
                                                                   'name': 'type'}}}},
                   {'description': 'Degree grid needs cell size.',
                    'postconditions': {'slot_conditions': {'cell_height': {'name': 'cell_height',
                                                                           'required': True},
                                                           'cell_width': {'name': 'cell_width',
                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'GRID_DEGREE',
                                                                   'name': 'type'}}}},
                   {'description': 'Admin unit needs a unit name.',
                    'postconditions': {'slot_conditions': {'admin_unit_name': {'name': 'admin_unit_name',
                                                                               'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'ADMINISTRATIVE_UNIT',
                                                                   'name': 'type'}}}}]})

    type: SpatialResolutionTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution', 'Uncertainty']} })
    type_other: Optional[str] = Field(default=None, description="""Required when type = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution', 'Uncertainty']} })
    cell_width: Optional[float] = Field(default=None, description="""For GRID_METRIC (metres) or GRID_DEGREE (degrees).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution']} })
    cell_height: Optional[float] = Field(default=None, description="""For GRID_METRIC (metres) or GRID_DEGREE (degrees).""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution']} })
    admin_unit_name: Optional[str] = Field(default=None, description="""For ADMINISTRATIVE_UNIT, e.g. LSOA, census tract, postal code.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution']} })
    admin_unit_approx_population: Optional[int] = Field(default=None, description="""Approximate size of the administrative unit, in residents.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution']} })


class TemporalCoverage(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'Ongoing datasets need a last-updated date.',
                    'postconditions': {'slot_conditions': {'last_updated': {'name': 'last_updated',
                                                                            'required': True}}},
                    'preconditions': {'slot_conditions': {'end': {'equals_string': 'Ongoing',
                                                                  'name': 'end'}}}}]})

    start: str = Field(default=..., title="Date Coverage - Start", description="""The earliest date or year for which exposure data are available in this dataset. If the exact date is unknown, use the year only.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemporalCoverage']} })
    end: str = Field(default=..., title="Date Coverage - End", description="""The most recent date or year for which exposure data are available. If the dataset is continuously updated, use Ongoing and record the last confirmed update date in last_updated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemporalCoverage']} })
    last_updated: Optional[str] = Field(default=None, description="""Last confirmed update date. Required when end = Ongoing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['TemporalCoverage']} })


class ValidationMetric(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'OTHER metric must be specified.',
                    'postconditions': {'slot_conditions': {'metric_other': {'name': 'metric_other',
                                                                            'required': True}}},
                    'preconditions': {'slot_conditions': {'metric': {'equals_string': 'OTHER',
                                                                     'name': 'metric'}}}},
                   {'description': 'OTHER validation design must be specified.',
                    'postconditions': {'slot_conditions': {'validation_design_other': {'name': 'validation_design_other',
                                                                                       'required': True}}},
                    'preconditions': {'slot_conditions': {'validation_design': {'equals_string': 'OTHER',
                                                                                'name': 'validation_design'}}}},
                   {'description': 'R2 needs the validation design.',
                    'postconditions': {'slot_conditions': {'validation_design': {'name': 'validation_design',
                                                                                 'required': True}}},
                    'preconditions': {'slot_conditions': {'metric': {'equals_string': 'R2',
                                                                     'name': 'metric'}}}},
                   {'description': 'RMSE needs a unit.',
                    'postconditions': {'slot_conditions': {'unit': {'name': 'unit',
                                                                    'required': True}}},
                    'preconditions': {'slot_conditions': {'metric': {'equals_string': 'RMSE',
                                                                     'name': 'metric'}}}},
                   {'description': 'Mean bias needs a unit.',
                    'postconditions': {'slot_conditions': {'unit': {'name': 'unit',
                                                                    'required': True}}},
                    'preconditions': {'slot_conditions': {'metric': {'equals_string': 'MEAN_BIAS',
                                                                     'name': 'metric'}}}}]})

    metric: ValidationMetricEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ValidationMetric']} })
    metric_other: Optional[str] = Field(default=None, description="""Required when metric = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ValidationMetric']} })
    validation_design: Optional[ValidationDesignEnum] = Field(default=None, description="""Required for R2 (LOOCV, independent test set, temporal or overall).""", json_schema_extra = { "linkml_meta": {'domain_of': ['ValidationMetric']} })
    validation_design_other: Optional[str] = Field(default=None, description="""Required when validation_design = OTHER, e.g. spatial blocked cross-validation.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ValidationMetric']} })
    value: float = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['ValidationMetric', 'Uncertainty']} })
    unit: Optional[str] = Field(default=None, description="""Required for RMSE and mean bias; omit for R2, r and percentages.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureVariable', 'ValidationMetric', 'Uncertainty']} })


class Uncertainty(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'OTHER uncertainty must be specified.',
                    'postconditions': {'slot_conditions': {'type_other': {'name': 'type_other',
                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'OTHER',
                                                                   'name': 'type'}}}},
                   {'description': 'SD per prediction unit needs a value and unit.',
                    'postconditions': {'slot_conditions': {'unit': {'name': 'unit',
                                                                    'required': True},
                                                           'value': {'name': 'value',
                                                                     'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'SD_PER_UNIT',
                                                                   'name': 'type'}}}},
                   {'description': '95% prediction interval needs bounds and unit.',
                    'postconditions': {'slot_conditions': {'lower': {'name': 'lower',
                                                                     'required': True},
                                                           'unit': {'name': 'unit',
                                                                    'required': True},
                                                           'upper': {'name': 'upper',
                                                                     'required': True}}},
                    'preconditions': {'slot_conditions': {'type': {'equals_string': 'PREDICTION_INTERVAL_95',
                                                                   'name': 'type'}}}}]})

    type: UncertaintyTypeEnum = Field(default=..., json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution', 'Uncertainty']} })
    type_other: Optional[str] = Field(default=None, description="""Required when type = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SpatialResolution', 'Uncertainty']} })
    value: Optional[float] = Field(default=None, description="""Required for SD_PER_UNIT.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ValidationMetric', 'Uncertainty']} })
    lower: Optional[float] = Field(default=None, description="""Required for PREDICTION_INTERVAL_95.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Uncertainty']} })
    upper: Optional[float] = Field(default=None, description="""Required for PREDICTION_INTERVAL_95.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Uncertainty']} })
    unit: Optional[str] = Field(default=None, description="""Required for SD_PER_UNIT and PREDICTION_INTERVAL_95.""", json_schema_extra = { "linkml_meta": {'domain_of': ['ExposureVariable', 'ValidationMetric', 'Uncertainty']} })
    carried_to_participant_level: Optional[bool] = Field(default=None, description="""Whether the uncertainty was carried forward to the participant level following linkage.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Uncertainty']} })


class Linkage(ConfiguredBaseModel):
    """
    How exposure values were assigned to participants.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage',
         'rules': [{'description': 'Circular buffer needs a radius.',
                    'postconditions': {'slot_conditions': {'buffer_radii_m': {'name': 'buffer_radii_m',
                                                                              'required': True}}},
                    'preconditions': {'slot_conditions': {'operation': {'equals_string': 'CIRCULAR_BUFFER',
                                                                        'name': 'operation'}}}},
                   {'description': 'Network buffer needs a mode.',
                    'postconditions': {'slot_conditions': {'network_mode': {'name': 'network_mode',
                                                                            'required': True}}},
                    'preconditions': {'slot_conditions': {'operation': {'equals_string': 'NETWORK_BUFFER',
                                                                        'name': 'operation'}}}},
                   {'description': 'Network buffer needs a distance or a travel time.',
                    'postconditions': {'any_of': [{'slot_conditions': {'network_distance_m': {'name': 'network_distance_m',
                                                                                              'required': True}}},
                                                  {'slot_conditions': {'network_time_min': {'name': 'network_time_min',
                                                                                            'required': True}}}]},
                    'preconditions': {'slot_conditions': {'operation': {'equals_string': 'NETWORK_BUFFER',
                                                                        'name': 'operation'}}}},
                   {'description': 'Intersection needs a minimum overlap.',
                    'postconditions': {'slot_conditions': {'intersection_min_overlap_pct': {'name': 'intersection_min_overlap_pct',
                                                                                            'required': True}}},
                    'preconditions': {'slot_conditions': {'operation': {'equals_string': 'INTERSECTION',
                                                                        'name': 'operation'}}}},
                   {'description': 'Kernel density needs bandwidth and grid '
                                   'resolution.',
                    'postconditions': {'slot_conditions': {'kernel_bandwidth_m': {'name': 'kernel_bandwidth_m',
                                                                                  'required': True},
                                                           'kernel_grid_resolution_m': {'name': 'kernel_grid_resolution_m',
                                                                                        'required': True}}},
                    'preconditions': {'slot_conditions': {'operation': {'equals_string': 'KERNEL_DENSITY_WEIGHTED',
                                                                        'name': 'operation'}}}},
                   {'description': 'POSTCODE_CENTROID needs centroid weighting.',
                    'postconditions': {'slot_conditions': {'centroid_weighting': {'name': 'centroid_weighting',
                                                                                  'required': True}}},
                    'preconditions': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'POSTCODE_CENTROID',
                                                                                   'name': 'spatial_linkage_unit'}}}},
                   {'description': 'CENSUS_TRACT_CENTROID needs centroid weighting.',
                    'postconditions': {'slot_conditions': {'centroid_weighting': {'name': 'centroid_weighting',
                                                                                  'required': True}}},
                    'preconditions': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'CENSUS_TRACT_CENTROID',
                                                                                   'name': 'spatial_linkage_unit'}}}},
                   {'description': 'LSOA_CENTROID needs centroid weighting.',
                    'postconditions': {'slot_conditions': {'centroid_weighting': {'name': 'centroid_weighting',
                                                                                  'required': True}}},
                    'preconditions': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'LSOA_CENTROID',
                                                                                   'name': 'spatial_linkage_unit'}}}},
                   {'description': 'MUNICIPALITY_CENTROID needs centroid weighting.',
                    'postconditions': {'slot_conditions': {'centroid_weighting': {'name': 'centroid_weighting',
                                                                                  'required': True}}},
                    'preconditions': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'MUNICIPALITY_CENTROID',
                                                                                   'name': 'spatial_linkage_unit'}}}},
                   {'description': 'Population-weighted centroid needs the areal unit '
                                   'and population dataset.',
                    'postconditions': {'slot_conditions': {'centroid_areal_unit': {'name': 'centroid_areal_unit',
                                                                                   'required': True},
                                                           'population_dataset': {'name': 'population_dataset',
                                                                                  'required': True}}},
                    'preconditions': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'POPULATION_WEIGHTED_CENTROID',
                                                                                   'name': 'spatial_linkage_unit'}}}},
                   {'description': 'Area-weighted centroid needs the areal unit.',
                    'postconditions': {'slot_conditions': {'centroid_areal_unit': {'name': 'centroid_areal_unit',
                                                                                   'required': True}}},
                    'preconditions': {'slot_conditions': {'spatial_linkage_unit': {'equals_string': 'AREA_WEIGHTED_CENTROID',
                                                                                   'name': 'spatial_linkage_unit'}}}},
                   {'description': 'Population weighting needs the population dataset.',
                    'postconditions': {'slot_conditions': {'population_dataset': {'name': 'population_dataset',
                                                                                  'required': True}}},
                    'preconditions': {'slot_conditions': {'centroid_weighting': {'equals_string': 'POPULATION_WEIGHTED',
                                                                                 'name': 'centroid_weighting'}}}},
                   {'description': 'OTHER geocoding precision must be specified.',
                    'postconditions': {'slot_conditions': {'geocoding_precision_other': {'name': 'geocoding_precision_other',
                                                                                         'required': True}}},
                    'preconditions': {'slot_conditions': {'geocoding_precision': {'equals_string': 'OTHER',
                                                                                  'name': 'geocoding_precision'}}}},
                   {'description': 'Mixed geocoding needs a breakdown.',
                    'postconditions': {'slot_conditions': {'geocoding_mixed_breakdown': {'name': 'geocoding_mixed_breakdown',
                                                                                         'required': True}}},
                    'preconditions': {'slot_conditions': {'geocoding_precision': {'equals_string': 'MIXED',
                                                                                  'name': 'geocoding_precision'}}}},
                   {'description': 'Coverage percentage needs a unit.',
                    'postconditions': {'slot_conditions': {'coverage_unit': {'name': 'coverage_unit',
                                                                             'required': True}}},
                    'preconditions': {'slot_conditions': {'participant_coverage_pct': {'name': 'participant_coverage_pct',
                                                                                       'required': True}}}},
                   {'description': 'OTHER residential history must be specified.',
                    'postconditions': {'slot_conditions': {'residential_history_other': {'name': 'residential_history_other',
                                                                                         'required': True}}},
                    'preconditions': {'slot_conditions': {'residential_history': {'equals_string': 'OTHER',
                                                                                  'name': 'residential_history'}}}},
                   {'description': 'Partial residential history needs the years or '
                                   'waves.',
                    'postconditions': {'slot_conditions': {'residential_history_detail': {'name': 'residential_history_detail',
                                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'residential_history': {'equals_string': 'PARTIAL_HISTORY',
                                                                                  'name': 'residential_history'}}}}]})

    spatial_linkage_unit: SpatialLinkageUnitEnum = Field(default=..., title="Spatial Linkage Unit", description="""The geographic representation of the participant's location used to link environmental data. For areal units (e.g. postcode, census tract), specify the centroid type used and, where population-weighted, the population dataset applied.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    centroid_weighting: Optional[CentroidWeightingEnum] = Field(default=None, description="""Geometric or population-weighted. Required for the postcode, census tract, LSOA and municipality centroids.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    centroid_areal_unit: Optional[str] = Field(default=None, description="""Areal unit of the centroid. Required for POPULATION_WEIGHTED_CENTROID and AREA_WEIGHTED_CENTROID.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    population_dataset: Optional[str] = Field(default=None, description="""Population dataset used for population-weighted centroids.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    operation: LinkageOperationEnum = Field(default=..., title="Spatial Linkage Operation", description="""The GIS method used to join the environmental data to the participant's spatial unit. The choice of operation embeds assumptions about how participants experience or access their environment (e.g. a circular buffer assumes uniform access in all directions; a network buffer assumes movement along routes).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    buffer_radii_m: Optional[list[float]] = Field(default=None, title="Buffer Distance", description="""Where the exposure is calculated as an aggregate within a buffer around participant locations, the buffer radius in metres. List all if several are reported. Required for CIRCULAR_BUFFER. Leave out for grid-cell-at-address or administrative linkage.""", ge=0, min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    network_mode: Optional[NetworkModeEnum] = Field(default=None, description="""Required for NETWORK_BUFFER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    network_distance_m: Optional[float] = Field(default=None, description="""Network buffer distance in metres. NETWORK_BUFFER needs this or network_time_min.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    network_time_min: Optional[float] = Field(default=None, description="""Network buffer travel time in minutes, e.g. 15 for a 15-min walking network.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    intersection_min_overlap_pct: Optional[float] = Field(default=None, description="""Minimum overlap threshold. Required for INTERSECTION.""", ge=0, le=100, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    kernel_bandwidth_m: Optional[float] = Field(default=None, description="""Required for KERNEL_DENSITY_WEIGHTED.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    kernel_grid_resolution_m: Optional[float] = Field(default=None, description="""Required for KERNEL_DENSITY_WEIGHTED.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    geocoding_precision: Optional[GeocodingPrecisionEnum] = Field(default=None, title="Geocoding Precision", description="""The positional accuracy of the geocoding process used to link participant addresses to coordinates.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    geocoding_precision_other: Optional[str] = Field(default=None, description="""Required when geocoding_precision = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    geocoding_mixed_breakdown: Optional[str] = Field(default=None, description="""For MIXED, the % at each level, e.g. \"80% building, 20% postcode\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    geocoder: Optional[str] = Field(default=None, title="Geocoding Database Version", description="""The geocoding database and version or release date used to convert participant addresses to coordinates (e.g. StreetMap Premium 2022 Q3, OS AddressBase Plus 2021), or \"Not recorded\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    aggregation: list[AggregationEnum] = Field(default=..., title="Summary Statistic / Aggregation Method used by cohort", description="""The statistical summary or aggregation methods applied to the raw exposure data before assignment to participants. Covers both temporal aggregation (e.g. annual mean, daily maximum) and spatial aggregation (e.g. mean within buffer, distance to nearest feature, kernel density weighted average), so list one of each where both apply. MEAN_WITHIN_CIRCULAR_BUFFER requires buffer_radii_m. MEAN_WITHIN_NETWORK_BUFFER requires network_mode and network_distance_m or network_time_min. KERNEL_DENSITY_WEIGHTED_AVERAGE requires kernel_bandwidth_m and kernel_grid_resolution_m. NOT_APPLICABLE is only for origin = QUESTIONNAIRE and is not combined with other values.""", min_length=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    aggregation_other: Optional[str] = Field(default=None, description="""Required when aggregation includes OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    aggregation_years: Optional[int] = Field(default=None, description="""N years. Required when aggregation includes MULTI_YEAR_MEAN.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    aggregation_percentile: Optional[int] = Field(default=None, description="""N for the Nth percentile. Required when aggregation includes PERCENTILE.""", ge=0, le=100, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    participant_coverage_pct: Optional[float] = Field(default=None, title="Missing Data / Coverage Rate / Missingness value of linked data", description="""The percentage of the units in coverage_unit (participants by default) for whom an exposure value could be assigned following the linkage process. 100 for full coverage.""", ge=0, le=100, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    coverage_unit: Optional[CoverageUnitEnum] = Field(default=None, description="""Required when participant_coverage_pct is given.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    coverage_assessed: Optional[bool] = Field(default=None, description="""false means \"Not assessed\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    study_area_coverage_pct: Optional[float] = Field(default=None, description="""Geographic coverage, % of study area.""", ge=0, le=100, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    exposure_window: Optional[list[ExposureWindowEnum]] = Field(default=None, title="Exposure Window for Analysis", description="""The temporal windows of exposure hypothesised to be relevant to the health outcome under study. List several where more than one was examined. Not the same as the aggregation applied within that window, or the date coverage of the source dataset.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    exposure_window_other: Optional[str] = Field(default=None, description="""Required when exposure_window includes OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    exposure_window_years: Optional[int] = Field(default=None, description="""N years. Required when exposure_window includes N_YEARS_BEFORE_INDEX.""", ge=1, json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    trimesters: Optional[list[TrimesterEnum]] = Field(default=None, description="""Required when exposure_window includes PRENATAL.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    exposure_window_detail: Optional[str] = Field(default=None, description="""Age range or developmental stage. Required when exposure_window includes CRITICAL_WINDOW.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    residential_history: Optional[ResidentialHistoryEnum] = Field(default=None, title="Residential History Used", description="""Whether participant residential history (address changes over follow-up) was incorporated into time-varying exposure assignment, or whether only the baseline address was used.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    residential_history_other: Optional[str] = Field(default=None, description="""Required when residential_history = OTHER.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    residential_history_detail: Optional[str] = Field(default=None, description="""Years or waves covered. Required for PARTIAL_HISTORY.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })
    linkage_date: Optional[date] = Field(default=None, title="Linkage Date", description="""The date on which the exposure data were joined to participant records, YYYY-MM-DD.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage'], 'recommended': True} })
    relinkages: Optional[list[Relinkage]] = Field(default=None, description="""Each re-run of the linkage pipeline (e.g. with an updated model version or to correct an error), with its date and reason.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Linkage']} })


class Relinkage(ConfiguredBaseModel):
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage'})

    date: date = Field(default=..., description="""Re-linkage date, YYYY-MM-DD.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Relinkage']} })
    reason: str = Field(default=..., description="""Brief description of the reason.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Relinkage']} })

    @field_validator('reason')
    def pattern_reason(cls, v):
        pattern=re.compile(r"\S")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid reason format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid reason format: {v}"
            raise ValueError(err_msg)
        return v


class Person(ConfiguredBaseModel):
    """
    A researcher involved; the spreadsheet asks for the senior investigator's contact email.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/ga4gh/exposure-linkage'})

    name: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'domain_of': ['Cohort', 'ExposureVariable', 'Person']} })
    email: str = Field(default=..., description="""Contact email.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Person']} })
    orcid: Optional[URIorCURIE] = Field(default=None, description="""e.g. ORCID:0000-0002-1825-0097""", json_schema_extra = { "linkml_meta": {'domain_of': ['Person']} })
    role: Optional[str] = Field(default=None, description="""e.g. senior investigator""", json_schema_extra = { "linkml_meta": {'domain_of': ['Person']} })

    @field_validator('email')
    def pattern_email(cls, v):
        pattern=re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.search(element):
                    err_msg = f"Invalid email format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.search(v):
            err_msg = f"Invalid email format: {v}"
            raise ValueError(err_msg)
        return v


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
ExposureLinkageCollection.model_rebuild()
ExposureLinkageRecord.model_rebuild()
Cohort.model_rebuild()
ExposureVariable.model_rebuild()
SourceDataset.model_rebuild()
Citation.model_rebuild()
GeographicCoverage.model_rebuild()
SpatialResolution.model_rebuild()
TemporalCoverage.model_rebuild()
ValidationMetric.model_rebuild()
Uncertainty.model_rebuild()
Linkage.model_rebuild()
Relinkage.model_rebuild()
Person.model_rebuild()
