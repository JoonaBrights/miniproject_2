def validate_ratings(cheapshark_df):
    valid_ratings = (
        (cheapshark_df["steamRatingPercent"].notna()) &
        (cheapshark_df["steamRatingCount"].notna()) &
        (cheapshark_df["steamRatingPercent"] >= 0) &
        (cheapshark_df["steamRatingPercent"] <= 100) &
        (cheapshark_df["steamRatingCount"] >= 0) &
        (cheapshark_df["steamRatingCount"] % 1 == 0) &
        ~(
            (cheapshark_df["steamRatingCount"] == 0) &
            (cheapshark_df["steamRatingPercent"] > 0)
        )
    )
    #split valid and rejected records
    valid_ratings_df = cheapshark_df.loc[valid_ratings].copy()
    rejected_ratings_df = cheapshark_df.loc[~valid_ratings].copy()

    #reconciliation check
    if len(cheapshark_df) != len(valid_ratings_df) + len(rejected_ratings_df):
        raise ValueError("Ratings row count mismatch.")

    #assign reason for rejection
    rejected_ratings_df["reject_reason"] = ""

    rejected_ratings_df.loc[
            (rejected_ratings_df["steamRatingCount"] == 0) &
            (rejected_ratings_df["steamRatingPercent"] > 0),
            "reject_reason"
        ] = "INCONSISTENT_RATING"

    rejected_ratings_df.loc[
        (rejected_ratings_df["steamRatingPercent"] > 100) |
        (rejected_ratings_df["steamRatingPercent"] < 0),
        "reject_reason"
    ] = "INVALID_RATING_PERCENT"

    rejected_ratings_df.loc[
        (rejected_ratings_df["steamRatingCount"] < 0) |
        (rejected_ratings_df["steamRatingCount"] % 1 != 0),
        "reject_reason"
    ] = "INVALID_RATING_COUNT"


    rejected_ratings_df.loc[
        rejected_ratings_df["steamRatingPercent"].isna() | 
        rejected_ratings_df["steamRatingCount"].isna(),
        "reject_reason"
    ] = "MISSING_RATING"


    return valid_ratings_df, rejected_ratings_df