import pandas as pd


def build_ng_flag(series):

    return series.apply(
        lambda x: 0
        if str(x).strip().upper()
        in ["1", "OK", "PASS", "TRUE"]
        else 1
    )


def summary(df, mapping):

    result_col = mapping["RESULT"]

    total = len(df)

    ng_flag = build_ng_flag(
        df[result_col]
    )

    ng = int(ng_flag.sum())

    ok = total - ng

    fpy = round(
        ok / total * 100,
        2
    ) if total > 0 else 0

    return {
        "total": total,
        "ok": ok,
        "ng": ng,
        "fpy": fpy
    }


def station_analysis(df, mapping):

    result_col = mapping["RESULT"]
    station_col = mapping["STATION"]

    temp = df.copy()

    temp["NG_FLAG"] = build_ng_flag(
        temp[result_col]
    )

    result = temp.groupby(
        station_col
    ).agg(
        Total=("NG_FLAG", "count"),
        NG=("NG_FLAG", "sum")
    )

    result["FailRate"] = (
        result["NG"]
        /
        result["Total"]
        *
        100
    ).round(2)

    return result.reset_index()


def tray_analysis(df, mapping):

    result_col = mapping["RESULT"]
    tray_col = mapping["TRAY"]

    temp = df.copy()

    temp["NG_FLAG"] = build_ng_flag(
        temp[result_col]
    )

    result = temp.groupby(
        tray_col
    ).agg(
        Total=("NG_FLAG", "count"),
        NG=("NG_FLAG", "sum")
    )

    result["FailRate"] = (
        result["NG"]
        /
        result["Total"]
        *
        100
    ).round(2)

    return result.reset_index()


def pareto(df, mapping):

    ng_col = mapping["NG_REASON"]

    return (
        df[df[ng_col].notna()]
        .groupby(ng_col)
        .size()
        .reset_index(name="Count")
        .sort_values(
            "Count",
            ascending=False
        )
    )


def station_ng_matrix(df, mapping):

    station_col = mapping["STATION"]
    ng_col = mapping["NG_REASON"]

    ng_df = df[
        df[ng_col].notna()
    ]

    matrix = pd.crosstab(
        ng_df[station_col],
        ng_df[ng_col]
    )

    return matrix.reset_index()