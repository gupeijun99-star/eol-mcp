from mcp.server.fastmcp import FastMCP

import pandas as pd

from analyzer import (
    summary,
    station_analysis,
    tray_analysis,
    pareto,
    station_ng_matrix
)

from field_mapper import identify_fields
from rootcause import generate_rootcause


mcp = FastMCP(
    name="EOL Analyzer"
)


@mcp.tool()
def analyze_excel(
    excel_path: str
):
    """
    分析EOL测试Excel文件
    """

    df = pd.read_excel(
        excel_path
    )

    mapping = identify_fields(df)

    return {

        "mapping": mapping,

        "summary":
            summary(
                df,
                mapping
            ),

        "station":
            station_analysis(
                df,
                mapping
            ).to_dict(
                orient="records"
            ),

        "tray":
            tray_analysis(
                df,
                mapping
            ).to_dict(
                orient="records"
            ),

        "pareto":
            pareto(
                df,
                mapping
            ).to_dict(
                orient="records"
            ),

        "station_ng_matrix":
            station_ng_matrix(
                df,
                mapping
            ).to_dict(
                orient="records"
            ),

        "diagnosis":
            generate_rootcause(
                df,
                mapping
            )
    }


if __name__ == "__main__":

    mcp.run(
        transport="streamable-http"
    )