import pandas as pd


selected_genres = {
    "Indie":"is_indie",
    "Adventure":"is_adventure",
    "Action":"is_action",
    "Simulation":"is_simulation",
    "RPG":"is_rpg",
    "Strategy":"is_strategy",
    "Early Access":"is_early_access"
}

selected_categories = {
    "Single-player":"is_singleplayer",
    "Multi-player":"is_multiplayer",
    "Co-op":"has_coop"
}


def create_boolean_columns(game_mapping_df, lookup_df, id_column, name_column, selected_values):
    game_values_named = game_mapping_df.merge(
        lookup_df,
        on=id_column,
        how="inner",
        validate="many_to_one"
    )

    filtered_games = game_values_named[
        game_values_named[name_column].isin(selected_values.keys())
    ]

    filtered_games = filtered_games.copy()
    filtered_games["has_value"] = True

    boolean_columns = filtered_games.pivot(
        index="steamAppID",
        columns=name_column,
        values="has_value"
    )

    boolean_columns = boolean_columns.reindex(
        columns=selected_values.keys(),
        fill_value=False
    )

    boolean_columns = boolean_columns.fillna(False)
    boolean_columns = boolean_columns.astype(bool)
    boolean_columns = boolean_columns.rename(columns=selected_values)
    boolean_columns = boolean_columns.reset_index().rename_axis(None, axis=1)

    return boolean_columns

def add_game_boolean_columns(games_df, genre_booleans, category_booleans):

    games = games_df.merge(
        genre_booleans,
        on="steamAppID",
        how="left",
        validate="one_to_one"
    )

    games = games.merge(
        category_booleans, 
        on="steamAppID", 
        how="left", 
        validate="one_to_one"
    )

    boolean_names = list(selected_genres.values()) + list(selected_categories.values())

    games[boolean_names] = games[boolean_names].fillna(False).astype(bool)
    assert len(games) == len(games_df), "game row count changed"

    return games