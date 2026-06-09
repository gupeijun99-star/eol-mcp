from analyzer import (
    station_analysis,
    tray_analysis,
    pareto
)


def generate_rootcause(df, mapping):

    station_df = station_analysis(
        df,
        mapping
    )

    tray_df = tray_analysis(
        df,
        mapping
    )

    pareto_df = pareto(
        df,
        mapping
    )

    result_col = mapping["RESULT"]

    total = len(df)

    ng = (
        df[result_col]
        .astype(str)
        .str.upper()
        .isin(["NG", "FAIL", "0"])
    ).sum()

    fpy = round(
        (total - ng) / total * 100,
        2
    )

    report = []

    report.append(
        f"总测试数:{total}"
    )

    report.append(
        f"NG数量:{ng}"
    )

    report.append(
        f"FPY:{fpy}%"
    )

    report.append("")

    report.append(
        "【工站风险TOP3】"
    )

    for _, row in (
        station_df
        .sort_values(
            "FailRate",
            ascending=False
        )
        .head(3)
        .iterrows()
    ):

        report.append(
            f"工站{row.iloc[0]} "
            f"不良率{row['FailRate']:.2f}%"
        )

    report.append("")

    report.append(
        "【托盘风险TOP3】"
    )

    for _, row in (
        tray_df
        .sort_values(
            "FailRate",
            ascending=False
        )
        .head(3)
        .iterrows()
    ):

        report.append(
            f"托盘{row.iloc[0]} "
            f"不良率{row['FailRate']:.2f}%"
        )

    report.append("")

    report.append(
        "【主要NG】"
    )

    for _, row in pareto_df.head(5).iterrows():

        report.append(
            f"{row.iloc[0]} : "
            f"{row['Count']}次"
        )

    report.append("")
    report.append("【建议】")
    report.append("检查高风险工站夹具状态")
    report.append("检查高风险托盘PIN针磨损")
    report.append("核查主要NG项目对应设备参数")

    return "\n".join(report)