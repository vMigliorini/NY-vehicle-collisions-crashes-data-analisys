NULOS_GENERICOS = {
    "",
    "null",
    "none",
    "na", "n/a", "n\\a",
    "unk", "unkn", "unkno", "unknow", "unknown",
    "unkow", "unkowm", "unkown", "unkw", "unkwown", "unnko", "unnown",
    "uknown", "ukn", "uk", "u/k",
    "unspecified",
    "does not apply",
    "other", "oth",
    "-", ".", "0", "000", "0000", "00000", "x",
}

INVALIDOS_CONTRIBUTING_FACTOR = {
    "",
    "unspecified",
    "does not apply",
    "other vehicular",  # categoria genérica, não diz qual foi o fator
}

INVALIDOS_VEHICLE_TYPE = NULOS_GENERICOS | {
    # "desconhecido" com algum texto junto
    "unknown vehicle", "unknown ve", "unk vehicl", "unkown veh", "unk motor veh",
    "unk female", "vehicle 2",
    # números / códigos sem significado
    "2", "4", "5", "7", "09", "13", "17", "263", "787", "994", "997", "999",
    "2015", "72000", "197209", "7532433",
    "a", "b", "c", "d", "e", "f", "g", "s",
    "c1", "c2", "c3", "c40", "c7c", "d1", "d2", "d3", "e1", "f1", "g2", "h1",
    "i1", "j1", "j3", "l1", "m2", "m21", "t2", "ec2", "ec3", "vs2", "1c",
    "16m", "38ab-", "340aj", "600aj", "325flcr", "b5-44", "gth-1056",
    "jj150t-4a", "glp050vxev", "riv 2022", "model cms t4260",
    "psd", "g psd", "p psd", "basic psd", "omr", "omt", "g omt", "oms", "oml",
    "oml/", "spc", "gspc", "g spc", "g   scl", "g com", "x com", "e com", "g amb",
    "x amb", "rgs", "rgr", "rds", "rd/s", "rd\\s", "p/sh", "p/sh yw", "psh",
    "swt", "sgws", "tcn", "tcr", "tac", "tf", "te", "tir", "tkp", "tktr", "trt",
    "ttailer", "tr", "rz", "unl", "cms-t", "2- to", "35 ft", "c45 boc tr",
    "ford-tcn", "art m", "man b", "man l", "compa", "2 hor", "lma", "lmb", "lp", "ip", "ic", "hd", "hwh", "dl", "dp",
    "cp", "ci", "co", "bs", "btm", "bk", "nd", "pa", "pi", "pch", "sc", "se",
    "ss", "st", "sw", "ut", "va", "vav", "wc", "wh", "lcom", "lcomm", "amsgc",
    "abmu", "crwzk", "nttrl", "wstr", "wubn", "sybn", "mtriz", "glben", "glnen",
    "2ydswheell", "smyellscho", "pasorgvwor", "uhaulwtowd", "con/a", "jo/de",
    "me/be", "me/be subn", "ne/fl", "nv ca", "s/sp", "tra/r", "tr/c rd",
    "d/v wb", "52? t", "a,n", "(ceme", "\x7fomm", "ð¥ð\xa006",
    # cores, marcas genéricas e nomes de empresa (não dizem o tipo)
    "black", "brown", "gray", "red", "white", "yello", "dark color",
    "bmw", "chev", "chevr", "cherv", "chevy", "chevrolet", "dodge", "ford",
    "for", "toyot", "toyota", "nissa", "nissan", "mercedes", "volvo", "volks",
    "subar", "hyund", "acur", "cadil", "gmc", "yamaha", "astro", "nova",
    "fusion", "range", "starc", "thomas", "orion", "kme", "niu", "ninebot",
    "geico", "progressiv", "state farm", "state national", "usaa",
    "old republic", "nys insurance", "fdny insur", "liabitiy",
    "self", "self-", "self insur", "self insured", "self-insur", "self-insured",
    "enterprise", "uber", "principle", "pv holding", "lit direct", "metrotech",
    "bronx care", "columbia uni", "seniorcare", "sanmen cou", "budge",
    "manpower s", "quality tr", "veriz", "wells", "santa", "milli", "grumm",
    "dunba", "itas", "leu", "ren", "reg", "rep", "perm", "mark", "john",
    "bobby", "lim", "wineb", "winne", "wag",
    # texto que não é tipo de veículo
    "left scene", "left the s", "parked", "rear end", "pedestrian", "foot",
    "soccer", "block", "bump", "objec", "unattached", "private", "fleet",
    "dual", "small", "light", "mobil", "mobile", "power", "hand", "push",
    "cross", "sea", "app", "appor", "apportione", "apurp", "attac",
    "attechment", "axo", "bed", "can", "car c", "case", "churc", "cot", "cont",
    "conta", "depar", "department", "detac", "diese", "dig-i", "distributo",
    "enclo", "engin", "epo", "esu", "expre", "front", "fre t", "hi ta",
    "historical", "house on w", "industrial", "inter", "laund", "liber",
    "limit use", "message si", "mot", "mot s", "moter", "navig", "new y",
    "porta", "post", "posto", "safet", "spec-", "speci", "sub", "subr",
    "tra", "trim", "wheel", "work", "workh", "yellowpowe",
    "bearcat", "cadet", "ford ff", "ford nontr", "ford super", "wh ford co",
    "white dodg", "white ford", "dent and s", "marsh ,ope", "garage",
    "haul for h", "home made", "vehicle tr", "carrier",
}

# Lido como double, o zero vira o texto "0.0" (e não "0") depois do cast
# para string; os dois ficam aqui, mas o retângulo de NYC abaixo já os exclui.
INVALIDOS_LATITUDE = {"", "0", "0.0"}
INVALIDOS_LONGITUDE = {"", "0", "0.0"}

INVALIDOS_LOCATION = {"", ",  \n(0.0, 0.0)"}

LAT_MIN, LAT_MAX = 40.45, 40.95
LON_MIN, LON_MAX = -74.30, -73.65

INVALIDOS_POR_COLUNA = {
    "crash_date": {""},
    "crash_time": {""},
    "borough": {""},
    "zip_code": {"", "10000", "12345"},
    "latitude": INVALIDOS_LATITUDE,
    "longitude": INVALIDOS_LONGITUDE,
    "location": INVALIDOS_LOCATION,
    "on_street_name": {""},
    "off_street_name": {""},
    "cross_street_name": {"", "null"},
    "number_of_persons_injured": {""},
    "number_of_persons_killed": {""},
    "number_of_pedestrians_injured": {""},
    "number_of_pedestrians_killed": {""},
    "number_of_cyclist_injured": {""},
    "number_of_cyclist_killed": {""},
    "number_of_motorist_injured": {""},
    "number_of_motorist_killed": {""},
    "contributing_factor_vehicle_1": INVALIDOS_CONTRIBUTING_FACTOR,
    "contributing_factor_vehicle_2": INVALIDOS_CONTRIBUTING_FACTOR,
    "contributing_factor_vehicle_3": INVALIDOS_CONTRIBUTING_FACTOR,
    "contributing_factor_vehicle_4": INVALIDOS_CONTRIBUTING_FACTOR,
    "contributing_factor_vehicle_5": INVALIDOS_CONTRIBUTING_FACTOR,
    "collision_id": {""},
    "vehicle_type_code1": INVALIDOS_VEHICLE_TYPE,
    "vehicle_type_code2": INVALIDOS_VEHICLE_TYPE,
    "vehicle_type_code_3": INVALIDOS_VEHICLE_TYPE,
    "vehicle_type_code_4": INVALIDOS_VEHICLE_TYPE,
    "vehicle_type_code_5": INVALIDOS_VEHICLE_TYPE,
}

_VEHICLE_GRUPOS = {
    "sedan": [
        "sedan", "4 dr sedan", "2 dr sedan", "4 door", "4door", "4d", "4ds",
        "4dsd", "2dcp", "coupe", "3-door", "pas", "pas (4dr s", "pass", "passe",
        "passenger", "passanger", "pc", "smart", "smart car", "sonata",
        "white car", "blue chevy", "4 wheeler", "car/suv",
    ],
    "car (unspecified)": [
        "unknown car", "unknown ca",
    ],
    "station wagon/sport utility vehicle": [
        "station wagon/sport utility vehicle", "station wa", "suv", "sw/suv",
        "compact suv", "black suv", "subn", "subn whi", "subn tn", "subn/",
        "suburban", "subur", "surburban", "white subu", "white suburban",
        "wagon", "vagon", "jeep", "honda hrv", "mdx", "usps suv",
    ],
    "convertible": ["convertible", "conv"],
    "pick-up truck": [
        "pick-up truck", "pick-up", "pick-up tr", "pick-", "pick", "pick up",
        "pick up tr", "pick up truck", "pick truck", "pick rd", "pick wh",
        "picku", "pickup", "pickup tru", "pickup truck", "pickup sl", "pk",
        "pkup", "p/u", "pu", "pickup tow", "pickup-tow", "pickup w/t",
        "pickup trailer", "f-250", "f150xl pic", "ford f150", "ford f-150",
        "pick-up f-150", "ford picku", "ford pick gy", "gmc pick up", "sierra",
        "ridgeline", "supercab", "dodge ram", "ram", "ram fb", "fd pickup",
        "fdny picku", "govt p/u t",
    ],
    "pickup with mounted camper": ["pickup with mounted camper"],
    "van": [
        "van", "van (", "van (trans", "van a", "van c", "van wh", "van ford",
        "van/transi", "vanette", "mini van", "minivan", "mini vahn",
        "toy mini van", "caravan", "sedona", "gmc sienna", "white van",
        "ford van", "ford black van", "chevy van", "chevrolet van", "gmc van",
        "for van", "panel van", "cargo van", "passenger van", "pass van",
        "work van", "transit", "transit va", "transit van", "ford transit",
        "ford transit van", "ford trans", "sprinter", "sprin", "sprinter v",
        "sprinter van", "sprinter w", "sprinter 2500", "spinter va",
        "ford sprin", "spr", "econoline", "econo", "ecoline va", "ford econo",
        "ford ec2", "e250", "e350", "e450", "nv150", "promaster", "pro master",
        "ram promas", "ram prm", "ram comm.", "savana", "savana van",
        "gmc savann", "workhorse van", "mountain air van", "sw/van", "subn/van",
        "marked van", "unmarked v", "dept  van", "dept van #", "city care van",
        "nyc van", "nyc acs va", "nycha van", "dollar van", "psvan",
        "rv/van", "van bus", "chevy expr", "chevy carg", "10 paaseng",
        "11 pa", "12 pa", "12 passage", "12 passeng", "12 pass va",
    ],
    "access-a-ride (paratransit)": [
        "acces", "access a r", "access a ride", "access ride van",
        "access-a- ride", "access-a-r", "access-a-ride", "access-aride bus",
        "ambulette",
    ],
    "taxi": [
        "taxi", "yellow cab", "yellow tax", "medallion taxi", "cab", "tlc",
        "livery", "livery omn", "petit cab",
    ],
    "limousine": [
        "limo", "limo (omnibus)", "limo van", "limou", "limousine",
    ],
    "bus": [
        "bus", "bus (omnibus)", "bus (omnib", "busv", "omnibus", "omni bus",
        "omnib", "oml/omnibu", "city bus", "blu bus", "mta", "mta b", "mta bus",
        "mtabus", "mta bus  4", "mta bus 40", "mta bus company", "mta city bus",
        "mta nyc bu", "mta transi", "mta transit bus", "city mta b",
        "city mta bus", "ny city mt", "nyc mta bu", "transit mt", "nyc b",
        "nyc bus", "nyc transi", "metro tran", "new flyer", "nice bus",
        "nj transit", "charter bu", "tour", "tour bus", "shuttle bu",
        "shuttle bus", "mini bus", "small bus", "truck/bus", "postal bus",
        "fire bus",
    ],
    "school bus": [
        "school bus", "schoolbus", "schoo", "schoo lbus", "school  bu",
        "school van", "short bus", "short scho", "mini schoo",
        "mini schoool bus", "small schoolbus", "nyc school bus", "yellow bus",
        "yellowbus", "yellow sch", "yellowscho", "yw school",
    ],
    "ambulance": [
        "ambulance", "ambulances", "ambulance`", "ambulances fdny", "amb",
        "ambu", "ambul", "anbul", "ämbu", "a bulance", "abulance", "almbulance",
        "ambalance", "ambiance", "ambluance", "ambukance", "ambulace",
        "ambulamce", "ambulane", "ambulanve", "ambulcance", "ambulence",
        "amubulance", "amulance", "embulance", "e amb", "ems", "ems a",
        "ems ambula", "ems ambulance", "ems ambulence", "ems b", "ems bus",
        "ems -bus", "ems fdny", "ems fdny b", "ems h", "ems truck", "ems/van",
        "emt", "emt ambula", "emt truck", "fdny ambu", "fdny ambul",
        "fdny ambulance", "fdny ems", "fdny ems t", "fdny ems truck",
        "fdny ems v", "fdny ems vehicle", "fdny ems#1", "fdny emt", "fdnyemsamb",
        "fndy ems", "fd ambulan", "ford ambul", "ford ambulance", "gen  ambul",
        "leased amb", "ny ems", "nyc ambula", "nyc ambulance", "nyc ems",
        "nyfd ambul", "nys a", "nys ambula", "nys ambulance", "ns am",
        "priv ambul", "private am", "pvt ambula", "reg.ambula", "subn - amb",
        "subn/ambul", "white ambu",
    ],
    "fire truck": [
        "fire truck", "firetruck", "fire-truck", "firet", "firet truc",
        "fireturck", "firtruck", "fire turck", "fire truvk", "fire ruck",
        "fire", "fire vehicle", "fire appar", "fire apparatus", "fire depar",
        "fire dept", "fire dept truck", "fire engin", "fire engine",
        "fire enginge", "fire ladder", "fire rig t", "fire truck l127",
        "engine", "engine 26", "engine sp0", "fd apparat", "fd engine", "fd fi",
        "fd la", "fd ladder", "fd tr", "fd truck", "fdny", "fdny #226",
        "fdny 245 e", "fdny 331 k", "fdny chief", "fdny eng. 73", "fdny engin",
        "fdny engine", "fdny engine 168", "fdny engine 5", "fdny engine 50",
        "fdny ferra", "fdny ferrara", "fdny fire", "fdny fire engine",
        "fdny fire truck", "fdny fire turck", "fdny firet", "fdny firetruck",
        "fdny frie truck", "fdny- fire", "fdny285 en", "fdny ladde",
        "fdny ladder", "fdny ladder 103", "fdny ladder 11", "fdny ladder 117",
        "fdny ladder 170", "fdny ladder 33", "fdny lader", "fdnyladder",
        "fdny mecha", "fdny rig", "fdny sp200", "fdny super", "fdny truck",
        "fdny truck 154", "fdnytruckf", "fdny utili", "fdny van", "fdny vehic",
        "fdny vehicle", "fdny bus", "nyc f", "nyc fd", "nyc fdny", "nyc fdny #",
        "nyc fire d", "nyc fire t", "nyc firetr", "nycfiredep", "nyfd",
        "ladde", "ladder", "ladder 169", "ladder co", "ladder tru",
        "ladder truck", "truck ladd", "power ladd", "pumper", "pumper tru",
        "pump", "seagrave t", "seagrave truck", "command po", "rescu",
        "rescue tru", "esu rep", "esu rescue", "f550 esu r",
    ],
    "police vehicle": [
        "police vehicle", "police veh", "police van", "police rep", "polic",
        "nypd", "nypd van", "nypd truck", "nypd rmp", "nypd esu t",
        "nypd traff", "rmp", "rmp v", "rmp vehicle", "r.m.p.", "marked rmp",
        "mta esu ve",
    ],
    "emergency vehicle (unspecified)": [
        "emergency", "emergancy", "emrgn",
    ],
    "government vehicle": [
        "government", "government owned", "goverment", "govenment", "gover",
        "gov", "gov owned", "gov vehicl", "gov't", "govt", "usps/govt",
        "us goverme", "us govt ve", "city", "city owned", "city vehic",
        "city of ne", "city of new york", "citywide", "nyc", "nyc d", "nyc dot",
        "dot", "dot equipm", "dot rental", "dot safety", "dot t", "dot truck",
        "dot vehicl", "dot mack truck", "city truck", "nyc truck", "nycha",
        "nyc parks", "prks", "military", "military v", "army", "humvee",
        "mta van", "mta truck", "mta work t",
    ],
    "postal vehicle": [
        "usps", "usps  van", "usps #6530", "usps #7530", "usps 88716",
        "usps box t", "usps deliv", "usps mail", "usps mail truck",
        "usps mailt", "usps post", "usps posta", "usps self", "usps small",
        "usps truc,", "usps truck", "usps van", "usps vehic", "usps vehicle",
        "usps2", "uspst", "uspcs", "uspcs truc", "uspos", "usp m", "us po",
        "us postal", "us ma", "us mail #1", "us mail tr", "mail", "mail carri",
        "mail truck", "mailtruck", "mailvan#5500268", "llv mail t",
        "box mail t", "posta", "postal box", "postal car", "postal ser",
        "postal tru", "postal truck", "postal van", "postal veh", "postalvan",
        "post offic", "postoffice", "grumman ll",
    ],
    "delivery truck": [
        "delivery truck", "delivery", "delivery t", "delivery v",
        "delivery van", "delivery vehicle", "delivery w", "delivry tr",
        "dilevery t", "deliv", "delv", "delv br", "delv wh", "delvi",
        "delviery", "del", "del truck", "com delive", "gmc delive", "gmc ecom",
        "food deliv", "pepsi deli", "bread truc", "parce", "courier",
        "couri", "courier va", "courier van", "ford couri", "ups", "ups t",
        "ups truck", "ups van", "ups van truck", "fedex", "fedex box",
        "fedex box van", "fedex boxtruck", "fedex truc", "fedex truck",
        "fedex van", "fed e", "fed ex", "fed ex tru", "fed ex truck",
        "fed ex van", "federal ex", "feder", "amazon del", "amazon spr",
        "amazon tru", "amazon van", "tropicana truck",
    ],
    "box truck": [
        "box truck", "box t", "box", "boxtr", "boxtruck", "box trucking",
        "box van", "box cargo", "box car", "white box", "emptybox t",
        "van box tr", "unk box tr", "penske box", "u haul", "u hau",
        "u haul mov", "u haul tru", "u-hau", "u-haul", "u-haul box truck",
        "u-haul tru", "u-haul truck", "u-tru", "uhal", "uhal renta",
        "uhal truck", "uhaul", "uhaul box", "uhaul box truck", "uhaul truc",
        "uhaul truck", "uhual", "i-haul", "budget tru", "rental tru",
        "rental truck", "hertz ram", "moving tru", "moving truck", "movin",
        "straight t", "single unit", "con ed box", "cargo truc", "cargo truck",
        "cargo", "container truck", "van truck", "van/truck", "van/t",
        "truck van", "truck/van", "van t",
    ],
    "u-haul / rental van": [
        "u-haul van", "u-haul min", "uhaul van", "van u-haul", "rental van",
        "moving van",
    ],
    "truck (unspecified)": [
        "truck", "trk", "trk-m1", "tk", "trucj", "unknown truck", "heavy truc",
        "truck comm", "white truc",
        "inte truck", "inter trac", "internatio", "freig", "freight",
        "freight truck", "freight tr", "freight to", "freight li",
        "freight fl", "freig delv", "freighntli", "freightlin", "freightliner",
        "frieghtlin", "frieg", "frht", "frht vehic", "frht-spr", "frt", "ftl",
        "freight va", "freigt van", "hino", "hino motor", "hino truck", "isuzu",
        "fuso", "fuso truck", "mack", "mack truck", "macktruck", "mac", "mac t",
        "kenwo", "kenworth t", "ken", "kw", "f550", "f650", "f45", "t650",
        "t880", "t350hd", "work truck", "white work", "maint. truck",
        "maintenanc", "con ed tru", "con edison truck", "conedison",
        "nat grid t", "verizon truck", "verizon va", "verzion va", "red t",
        "red vehicl", "mini truck", "mini  truck", "snow mini truck",
        "100th truc", "dos truck",
    ],
    "commercial vehicle": [
        "commercial", "com", "com.", "com t", "com trans", "com van", "comm",
        "comm.", "comme", "comer", "comercial", "commerial", "commerical",
        "commericia", "commmerical", "commer veh", "comm vehic", "comm van",
        "commercial van", "comm truck", "commercial truck", "commercial type",
        "comm trail", "comm food", "commu", "special purp com",
        "semi comm truck",
    ],
    "tractor truck diesel": ["tractor truck diesel"],
    "tractor truck gasoline": ["tractor truck gasoline"],
    "tractor trailer": [
        "tractor trailer", "tractor trailor", "tructor trailor", "tractor tr",
        "tracktor t", "truck trac", "truck trai", "truck trailer",
        "trailer truck", "trailer tr", "tr-trailer", "truck w/tr", "semi",
        "semi truck", "semi-truck", "semi-", "semi trail", "semi-trail",
        "semitraile", "emi- trail", "18 wheeler", "18 weeler", "18 wh",
        "18 wheel", "truck 18 wheeler", "tractor", "trac", "tract", "trc",
    ],
    "trailer": [
        "trailer", "trail", "trailor", "tralier", "trailee", "tariler",
        "ttrailer", "tlr", "trl", "trlr", "tl", "tl trailer", "ltr", "ltrl",
        "x trailer", "x trl", "trailer bo", "trailer ca", "trailer fl",
        "trailer no", "trailer-va", "trailer.", "trailer/fl", "trailer/tr",
        "enclosed trailer", "cargo trai", "car traile", "car carrie",
        "car hauler", "autotrlr t", "carry on trailer", "detached t",
        "gmc traile", "red trailer", "light trai", "horse trai",
        "food trail", "uhaul trai", "u haul tra", "camper tra",
        "office trailer", "piggy back", "dolly", "tilt tande", "lateral tr",
        "track trai", "flatbed trailer", "frht trail",
    ],
    "flat bed truck": [
        "flat bed", "flat  bed", "flat bed t", "flat bed truck", "flatbed",
        "flatb", "flatbed tr", "flatbed truck", "flatbed fr", "flatbed pi",
        "flatbed to", "flat", "flat/", "truck flat",
    ],
    "flat rack": ["flat rack"],
    "dump truck": [
        "dump", "dump truck", "dump trucks", "dump truk", "dumb truck",
        "dump gr", "dumps", "dumpt", "dumptruck", "mack dump",
        "dumpster t", "rolloff",
    ],
    "tow truck / wrecker": [
        "tow truck / wrecker", "tow truck", "tow", "tow t", "tow trick",
        "tow trk", "tow-truck", "towtruck", "towtr", "towe truck", "towin",
        "towing truck", "tow4", "x tow", "f 55 tow truck", "nypd tow t",
        "nypd tow truck", "nypd towtruck", "dot tow tr", "dept tow t",
        "ford two t", "white tow truck",
    ],
    "garbage or refuse": [
        "garbage or refuse", "garbage", "garba", "garab", "garbage tr",
        "garbage truck", "garbage ve", "garbage st", "gargage tr",
        "refuse tru", "sanitation", "sanitation truck", "sanit", "sanitaion",
        "sanitaton", "santiation", "santi", "nyc sanita", "us sanitat", "dsny",
        "dsny garba", "dsny sanit", "dsny truck", "collection", "solid waste",
        "waste", "waste truc", "mini packer",
    ],
    "street sweeper": [
        "street sweeper", "street swe", "street cle", "st clean truck",
        "road sweeper", "road sweep", "sweeper", "sweeper tr", "sweep",
        "broom", "dsny sweep", "dsny sweeper", "stree", "street", "road",
        "roads",
    ],
    "snow plow": [
        "snow plow", "snow plowe", "snow", "plow", "plow truck", "plow  truc",
        "saltspread", "sand truck",
    ],
    "concrete mixer": [
        "concrete mixer", "concrete m", "concr", "cement mixer", "cement mix",
        "cemen", "cement truck", "cement tru", "cmix", "cmixer", "comix",
        "mixer",
    ],
    "tanker": [
        "tanker", "tanke", "tank truck", "tank wh", "oil tanker", "oil t",
        "hino tank", "fuel", "gas t",
    ],
    "tank": ["tank"],
    "refrigerated van": [
        "refrigerated van", "refrigerator truck", "refg", "refri",
        "refriger t", "ref box tr",
    ],
    "armored truck": ["armored truck", "armored tr", "armor"],
    "beverage truck": ["beverage truck"],
    "food truck": [
        "food truck", "food", "food cart", "food vende", "vendor foo",
        "vendor cha", "small food", "mobile foo", "lunch wagon", "hotdo",
        "ice cream", "ice cream truck", "ice c", "icecream t",
    ],
    "utility vehicle": [
        "utility", "util", "utili", "util.", "utility.", "utll", "utility ca",
        "utility tr", "utility truck", "util truck", "utility va",
        "utility van", "utilty van", "utility ve", "utility vehicle",
        "utility wh", "util wh", "workh util", "bucke", "bucket tru",
        "cherr", "cherry pic",
    ],
    "utility task vehicle": [
        "utility task vehicle", "utv", "utv bobcat", "gator", "gator 4x4",
        "motorized gator", "workcart", "toolcat", "toolcat fo", "rt",
    ],
    "chassis cab": ["chassis cab", "chassis &"],
    "carry all": ["carry all", "carry all 500"],
    "stake or rack": [
        "stake or rack", "stak", "stake truc", "stake truck",
    ],
    "open body": ["open body"],
    "glass rack": ["glass rack"],
    "livestock rack": ["livestock rack"],
    "bulk agriculture": ["bulk agriculture", "grain"],
    "sand or agricultural": ["sand or agricultural"],
    "farm tractor": [
        "farm tractor", "farm vehicle", "john deere", "john deer", "johnd",
        "johndeere", "kubot", "harve", "traction engine",
    ],
    "hopper": ["hopper"],
    "log": ["log"],
    "well driller": ["well driller", "drill rig"],
    "dlr/transporter": ["dlr/transporter", "transport", "transporte",
                        "transport van", "trans"],
    "enclosed body - nonremovable enclosure": ["enclosed body - nonremovable enclosure"],
    "enclosed body - removable enclosure": ["enclosed body - removable enclosure"],
    "multi-wheeled vehicle": ["multi-wheeled vehicle"],
    "truck w/ small wheels": ["truck w/ small wheels"],
    "lift boom": [
        "lift boom", "lift", "boom", "boom lift", "boom lift/", "boom 60ft",
        "boom sky rider", "aerial lif", "sciss", "jlg l", "jlg ultra",
        "orange jlg", "rented boo", "telehandle", "skywatch", "light tower",
    ],
    "crane": [
        "crane", "crane boom", "crane truc", "boom crane", "bay crane",
        "truck cran", "truck crane", "tractor cr", "tractor crane",
        "pratt cran", "palfinger", "liebh",
    ],
    "forklift": [
        "forklift", "fork lift", "folk lift", "forlift", "foglift", "fork",
        "forkl", "forklift l", "forklift t", "forklift vehicle", "hi-lo",
        "cat forkli", "bobcat for", "bobcat/for", "nycha fork", "yale fork",
        "hyster for", "t630 forkl",
    ],
    "pallet jack": ["pallet", "pallet jac"],
    "skid steer / bobcat": [
        "bobcat", "bobca", "bob c", "bob cat", "bob cat ma", "bobcat 216",
        "bobcat s630", "bobcat sno", "bobcat t76", "nycha bobcat", "skid",
        "skid steer", "skid loade", "skid-", "skidsteerl", "comp skid steer",
        "compact lo", "swingloade",
    ],
    "excavator": [
        "excavator", "excav", "excabator", "escavater", "escavator",
        "escovator", "scava", "cat escaba", "track exca", "b55 excava",
    ],
    "backhoe": [
        "backhoe", "backh", "back hoe", "back ho", "back", "backhoe lo",
        "backhoe re", "kubota bac", "j i case c",
    ],
    "bulldozer": ["bulldozer", "bulld", "bull dozer", "buldozer"],
    "loader": [
        "front end loader", "front end", "front load", "front loader",
        "front-load", "wheel load", "loade", "pay loader", "paylo",
        "payloader", "cat payloa", "komatsu lo", "earth mover",
    ],
    "road roller": ["road roller", "roadroller"],
    "construction equipment": [
        "construction equip.", "construction", "construct", "constructi",
        "contructio", "const", "const equi", "cat", "cat.", "cat 9", "cat p",
        "cat32", "cat caterp", "catapillar", "cate", "cater", "caterpilla",
        "caterpillar", "power shovel", "power shov", "shovel", "grater",
        "asphalt pa", "aspha", "asphalt ro", "road bldg. machine",
        "road building", "rd bldng m", "mechanical", "mecha", "track",
        "tree cutte", "wood chipp", "tugge", "alumi", "barri",
        "special mobile", "special co", "sp purpose", "special pu",
        "combinatio",
    ],
    "motorcycle": [
        "motorcycle", "motorbike", "mc", "mcy", "m/c", "mcr", "e motorcyc",
        "ele motorc", "motor", "mtr h", "dart bike", "slingshot",
        "slingshoot", "arcimoto",
    ],
    "dirt bike": [
        "dirt bike", "dirtbike", "dirt", "dirt-", "dirtb", "gas dirt b",
        "motor dirt",
    ],
    "minibike": [
        "minibike", "mini motor bike", "mni-motorc", "minicycle",
        "50 cc moto", "50cc mini", "mini",
    ],
    "moped": [
        "moped", "mopd", "mopad", "mopped", "mopet", "mopen", "moper",
        "mopoed", "mooper", "mop", "mop pad", "mo ped", "mo-pe", "mo-ped",
        "moped 150c", "moped bike", "moped clas", "moped gas", "moped gaso",
        "moped scoo", "gas moped", "gas mo ped", "gas mo-ped", "black mope",
        "red moped", "bmw moped", "boom moped", "revel", "revel mope",
        "revel mo'e", "revel scoo", "e revel sc", "siting mop",
        "\"lime mope", "flywing", "flywing mo", "fly bird", "vespa",
        "spark150 s", "razor150 m", "beyond sco",
    ],
    "e-moped / electric motorcycle": [
        "e moped", "e - moped", "moped elec", "electric moped", "electric m",
        "e- motor b", "elecric mo",
    ],
    "motor scooter (gas)": [
        "motorscooter", "motor scooter", "motor scoo", "motorscoot",
        "moto-scoot", "motor. sco", "motored sc", "motorist scooter",
        "gas scoote", "gas scooter", "gas pwr sc", "gas powere", "scooter ga",
        "scooter (g", "50cc scoot",
    ],
    "scooter (unspecified)": [
        "scooter", "scoot", "scootor", "scotter", "scooter bi", "scooter no",
        "scooter si", "scooter w seat", "scooter/mo", "seated sco",
        "seated scooter", "black scooter", "red scooter", "lime scoot",
        "lime scooter", "ride on sc", "razor", "razor scoo",
    ],
    "e-scooter": [
        "e-scooter", "e-sco", "e sco", "e scooter", "e- scooter", "e-scoter",
        "e-sooter", "escooter", "escooter s", "escooter w", "escootersi",
        "electric s", "electric scooter",
    ],
    "e-scooter (standing)": [
        "e-scooter (standing)", "standing scooter", "standing s",
        "stand up s", "stand up scooter", "stand-up s", "standup sc",
    ],
    "e-scooter (sitting)": ["e-scooter (sitting)"],
    "kick scooter": [
        "kick scoot", "push scoot", "manual sco", "push cart",
    ],
    "e-bike": [
        "e-bike", "e-bik", "e bik", "e bike", "ebike", "e/bik", "e - b",
        "e bike w p", "e bike uni", "uni e-bike", "electric bike",
        "eletric bike", "elect", "elecr", "electrict", "electronic",
        "electric c", "e-mot",
    ],
    "e-bike (must have pedals)": ["e-bike (must have pedals)"],
    "e-bike (no pedals)": [
        "e-bike no pedals", "e bike no pedels",
    ],
    "bicycle": [
        "bike", "bicycle", "bicyc", "bicyclist", "citi bike", "citibike",
        "pedal bike", "gas bicycl", "gas bike",
    ],
    "pedicab": ["pedicab", "pedi cab", "pedic"],
    "horse carriage": [
        "horse carr", "horse carriage", "horse draw", "horse drawn cab",
        "hosre drawn cab", "horse", "hrse", "h carriage", "carriage",
        "crf carria", "animal drawn conveyance",
    ],
    "golf cart": [
        "golf cart", "golf", "golf car", "golf kart", "golfcart",
        "parks golf", "ez go", "cart",
    ],
    "go kart": ["go kart"],
    "all-terrain vehicle": [
        "all-terrain vehicle", "all terrai", "off road vehicle",
        "quadricycle",
    ],
    "low speed vehicle": [
        "low speed vehicle", "lsv",
    ],
    "low speed vehicle - truck": ["low speed vehicle - truck"],
    "skateboard / e-skateboard": [
        "skateboard", "skate", "skatboard", "skate boar", "e skate bo",
        "e skateboa", "e-ska", "e-skateboa", "evolveskat", "motor skat",
    ],
    "unicycle / e-unicycle": [
        "unicycle", "e-unicycle", "ele. unicy", "elec. unic", "electricun",
        "motor unic", "motor unicycle", "one wheel", "motor whee",
    ],
    "hoverboard / segway": [
        "hoverboard", "segway", "segwa",
    ],
    "rollerblades": ["rollerblad", "in line sk"],
    "wheelchair / mobility scooter": [
        "wheelchair", "e wheelchair", "e wheelcha", "motor wheelchair",
        "handicap scooter", "mobility", "mobility s", "mobility scooter",
    ],
    "motorized personal conveyance": [
        "motor. personal conv.", "motorized", "motorizeds",
        "2 wheel sc", "two wheel",
    ],
    "non-motorized personal conveyance": [
        "non-motor. pers. conv.", "nonmotords",
    ],
    "motorized home / rv": [
        "motorized home", "motor home", "motorhome", "rv", "r/v", "r/v c",
        "rv motor h", "rv motorho", "rec vehicle", "camper", "camp", "campe",
        "camper van", "van camper", "winniebago j 32",
    ],
    "3-wheel vehicle": ["3 whe", "3 wheel sc", "3 wheel ve"],
    "lawn mower": [
        "lawn mower", "lawnmower", "mower", "ridingmown", "landscapin",
    ],
    "snowmobile": ["snowmobile"],
    "hearse": ["hearse", "hearse (ambulance)", "hurse"],
    "train / trolley": [
        "train", "train cart", "trolley", "trolley ri", "locomotive",
        "nynj rail",
    ],
    "boat / watercraft": ["boat", "jetski"],
    "drone": ["drone"],
    "wheelbarrow": ["wheel barr"],
    "traffic equipment": [
        "vms", "vms t", "traffic", "traffic to", "tower",
    ],
    "derelict vehicle": ["derelict v"],
}

VEHICLE_TYPE_MAP = {}
for _canonico, _variantes in _VEHICLE_GRUPOS.items():
    for _v in _variantes:
        VEHICLE_TYPE_MAP[_v] = _canonico

CONTRIBUTING_FACTOR_MAP = {
    "illnes": "illness",
    "tire/wheel failure/inadequate": "tire failure/inadequate",
    "drug involvement": "drugs (illegal)",
    "failure to maintain lane": "passing or lane usage improper",
}

_VEHICLE_COLS = {
    "vehicle_type_code1", "vehicle_type_code2",
    "vehicle_type_code_3", "vehicle_type_code_4", "vehicle_type_code_5",
}
_FACTOR_COLS = {f"contributing_factor_vehicle_{i}" for i in range(1, 6)}

from itertools import chain

LIMITES_COORD = {
    "latitude": (LAT_MIN, LAT_MAX),
    "longitude": (LON_MIN, LON_MAX),
}

# Faixas de CEP de NYC: 100xx-104xx (Manhattan, Staten Island, Bronx)
# e 110xx-116xx (Queens, Brooklyn). Fora delas -> null.
FAIXAS_ZIP_NYC = [(10001, 10499), (11001, 11697)]

def _invalidos(coluna):
    # Mesma regra do limpar(): coluna sem regra própria usa NULOS_GENERICOS
    return INVALIDOS_POR_COLUNA.get(coluna, NULOS_GENERICOS)


def _mapa(coluna):
    if coluna in _VEHICLE_COLS:
        return VEHICLE_TYPE_MAP
    if coluna in _FACTOR_COLS:
        return CONTRIBUTING_FACTOR_MAP
    return None


def limpar_spark(df, colunas=None):
    """Devolve um novo DataFrame Spark com as colunas limpas (inválido -> null).

    Tudo roda com funções nativas do Spark (sem UDF), então escala bem.
    `colunas`: quais colunas limpar. Padrão: todas.
    Latitude/longitude saem como double; se uma delas for inválida, as duas
    e a coluna location viram null juntas. CEP fora das faixas de NYC vira null.
    """
    from pyspark.sql import functions as F

    alvo = set(colunas or df.columns)

    def strip_lower(col):
        # F.trim() só tira espaços; o .strip() do Python tira também \n, \t,
        # \xa0... Por isso a regex com (?U) (classes Unicode no Java).
        texto = F.col(f"`{col}`").cast("string")
        return F.lower(F.regexp_replace(texto, r"(?U)^\s+|\s+$", ""))

    def map_literal(mapa):
        return F.create_map(*[F.lit(x) for x in chain.from_iterable(mapa.items())])

    def busca(mapa_col, chave):
        # try_element_at (Spark >= 3.5) devolve null se a chave não existir,
        # mesmo com spark.sql.ansi.enabled=true (padrão no Spark 4).
        if hasattr(F, "try_element_at"):
            return F.try_element_at(mapa_col, chave)
        return mapa_col[chave]  # Spark < 3.5 (com ANSI desligado)

    exprs = []
    for col in df.columns:
        if col not in alvo:
            exprs.append(F.col(f"`{col}`"))
            continue

        v = strip_lower(col)
        v = F.when(v.isin(list(_invalidos(col))), F.lit(None)).otherwise(v)

        mapa = _mapa(col)
        if mapa:
            v = F.coalesce(busca(map_literal(mapa), v), v)

        exprs.append(v.alias(col))

    df = df.select(*exprs)

    # Coordenadas: texto -> double; fora do retângulo de NYC -> null.
    # try_cast não quebra com texto inválido (o float() do original quebrava).
    for col, (lo, hi) in LIMITES_COORD.items():
        if col in alvo and col in df.columns:
            x = F.expr(f"try_cast(`{col}` AS DOUBLE)")
            df = df.withColumn(col, F.when(x.between(lo, hi), x))

    # Um ponto só vale com as duas coordenadas: se uma delas ficou nula,
    # anula a outra e também `location`, que repete o mesmo ponto em texto.
    # Assim latitude, longitude e location ficam sempre consistentes entre si.
    if {"latitude", "longitude"} <= set(df.columns) and {"latitude", "longitude"} & alvo:
        ponto_valido = F.col("latitude").isNotNull() & F.col("longitude").isNotNull()
        for col in ("latitude", "longitude", "location"):
            if col in alvo and col in df.columns:
                df = df.withColumn(col, F.when(ponto_valido, F.col(col)))

    # CEP: fora das faixas de NYC -> null. A coluna sai como texto do passo
    # anterior; o try_cast evita erro com valor não numérico.
    if "zip_code" in alvo and "zip_code" in df.columns:
        z = F.expr("try_cast(`zip_code` AS INT)")
        dentro = None
        for lo, hi in FAIXAS_ZIP_NYC:
            faixa = z.between(lo, hi)
            dentro = faixa if dentro is None else (dentro | faixa)
        df = df.withColumn("zip_code", F.when(dentro, F.col("zip_code")))

    return df
