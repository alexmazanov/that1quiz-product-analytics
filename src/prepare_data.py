import pandas as pd
from pathlib import Path

# Пути к папкам
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

# Исходные файлы
RAW_GAMES = RAW_DIR / "Сводная_таблица.xlsx"
RAW_TEAM_RESULTS = RAW_DIR / "team_game_results.xlsx"

# Итоговые файлы
GAMES_OUTPUT = PROCESSED_DIR / "games_clean.csv"
TEAM_RESULTS_OUTPUT = PROCESSED_DIR / "team_results_anonymized.csv"


def prepare_games():
    """
    Загружает файл с играми, приводит даты к правильному формату
    и сохраняет очищенную таблицу.
    """
    games = pd.read_excel(RAW_GAMES)

    # Приводим названия колонок к удобному формату
    games.columns = (
        games.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Если есть колонка с датой, приводим её к datetime
    if "game_date" in games.columns:
        games["game_date"] = pd.to_datetime(
            games["game_date"],
            dayfirst=True,
            errors="coerce"
        )

    games.to_csv(GAMES_OUTPUT, index=False)
    print(f"Saved: {GAMES_OUTPUT}")


def prepare_team_results():
    """
    Загружает результаты команд, анонимизирует названия команд
    и сохраняет обработанную таблицу.
    """
    results = pd.read_excel(RAW_TEAM_RESULTS)

    results.columns = (
        results.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Анонимизация команд
    if "team" in results.columns:
        unique_teams = results["team"].dropna().unique()
        team_map = {
            team: f"Team_{i+1:03d}"
            for i, team in enumerate(unique_teams)
        }
        results["team"] = results["team"].map(team_map)

    results.to_csv(TEAM_RESULTS_OUTPUT, index=False)
    print(f"Saved: {TEAM_RESULTS_OUTPUT}")


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    prepare_games()
    prepare_team_results()

    print("Data preparation completed.")


if __name__ == "__main__":
    main()