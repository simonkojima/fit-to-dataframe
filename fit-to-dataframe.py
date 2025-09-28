import argparse
import fitdecode
import pandas as pd

def fit_to_dataframes_fitdecode(path: str):

    df_list = []

    with fitdecode.FitReader(path) as fit:
        for frame in fit:
            if isinstance(frame, fitdecode.records.FitDataMessage):
                fields = {f.name: f.value for f in frame.fields}

                df = pd.DataFrame(fields, index=[0])

                df_list.append(df)

    df = pd.concat(df_list, axis=0, ignore_index=True)

    print(df)

    return df
    exit()
    df_rec = pd.DataFrame(records) if records else pd.DataFrame()
    df_lap = pd.DataFrame(laps) if laps else pd.DataFrame()
    df_ses = pd.DataFrame(sessions) if sessions else pd.DataFrame()

    # 時系列の整形
    if not df_rec.empty and "timestamp" in df_rec.columns:
        df_rec = df_rec.rename(columns={"timestamp": "time"})
        df_rec["time"] = pd.to_datetime(df_rec["time"]).dt.tz_localize(None)
        df_rec = df_rec.sort_values("time").reset_index(drop=True)

    # 緯度経度が整数（semicircles）なら度に変換
    for col_src, col_dst in [("position_lat", "lat"), ("position_long", "lon")]:
        if col_src in df_rec.columns and pd.api.types.is_integer_dtype(df_rec[col_src]):
            df_rec[col_dst] = df_rec[col_src] * (180 / 2**31)

    # スピードkm/h列を追加（あれば）
    if "enhanced_speed" in df_rec.columns:
        df_rec["speed_kmh"] = df_rec["enhanced_speed"] * 3.6
    elif "speed" in df_rec.columns:
        df_rec["speed_kmh"] = df_rec["speed"] * 3.6

    return df_rec, df_lap, df_ses

if __name__ == "__main__":
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("path", help="path to .fit file")

    args = parser.parse_args()
    fname = args.path
    """

    fname = "./20250927092414.fit"

    df = fit_to_dataframes_fitdecode(fname)
