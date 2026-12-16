import pandas as pd

def validate_columns(df, columns):
    valid_df = df.copy()
    rejected_frames = []

    for column in columns:
        invalid_rows = valid_df[valid_df[column].isna()].copy()
        if not invalid_rows.empty:
            invalid_rows['reason'] = f'invalid {column}'
            rejected_frames.append(invalid_rows)
            valid_df = valid_df[valid_df[column].notna()]

    if rejected_frames:
        rejected_df = pd.concat(rejected_frames)
    else:
        rejected_df = df.iloc[0:0].copy()
        rejected_df['reason'] = pd.Series(dtype='object')
    return valid_df, rejected_df