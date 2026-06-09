FIELD_KEYWORDS = {

    "SN": [
        "sn",
        "serial",
        "barcode",
        "barno"
    ],

    "RESULT": [
        "result",
        "ok_flag",
        "judge",
        "status"
    ],

    "NG_REASON": [
        "ng",
        "error",
        "fail",
        "ng_msg"
    ],

    "TRAY": [
        "tray",
        "托盘"
    ],

    "STATION": [
        "station",
        "工位"
    ]
}


def identify_fields(df):

    mapping = {}

    for col in df.columns:

        col_lower = str(col).lower()

        for key, keywords in FIELD_KEYWORDS.items():

            if key in mapping:
                continue

            if any(
                k.lower() in col_lower
                for k in keywords
            ):
                mapping[key] = col

    return mapping