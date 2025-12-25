from data.save_manager import load_game

_save_data = load_game()

level_stars = {
    int(k): v for k, v in _save_data["level_stars"].items()
}

best_times = {
    int(k): v for k, v in _save_data["best_times"].items()
}
