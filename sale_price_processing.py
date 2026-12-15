def validate_prices(cheapshark_df):
    #validate prices
    valid_prices = (
        (cheapshark_df["price"].notna()) &
        (cheapshark_df["salePrice"].notna()) &
        (cheapshark_df["price"] >= 0) &
        (cheapshark_df["salePrice"] >= 0) &
        (cheapshark_df["salePrice"] <= cheapshark_df["price"])
    )

    #split valid and rejected records
    valid_prices_df = cheapshark_df.loc[valid_prices].copy()
    rejected_prices_df = cheapshark_df.loc[~valid_prices].copy()

    #check that row lengths match and we haven't lost anything
    if len(cheapshark_df) != len(valid_prices_df) + len(rejected_prices_df):
        raise ValueError("Price validation row count mismatch.")
    rejected_prices_df["reject_reason"] = ""

    rejected_prices_df.loc[
        rejected_prices_df["salePrice"] > rejected_prices_df["price"],
        "reject_reason"
    ] = "SALE_PRICE_EXCEEDS_PRICE"

    rejected_prices_df.loc[
        (rejected_prices_df["salePrice"] < 0) |
        (rejected_prices_df["price"] < 0),
        "reject_reason"
    ] = "NEGATIVE_PRICE"

    rejected_prices_df.loc[
        rejected_prices_df["salePrice"].isna() |
        rejected_prices_df["price"].isna(),
        "reject_reason"
    ] = "MISSING_PRICE"

    return valid_prices_df, rejected_prices_df
