from pathlib import Path
import pandas as pd

DATA_DIR = Path("data/processed")
REPORTS_DIR = Path("reports")

GAMES_PATH = DATA_DIR / "games_clean.csv"
TEAM_RESULTS_PATH = DATA_DIR / "team_results_anonymized.csv"
REPORT_PATH = REPORTS_DIR / "quick_summary.txt"


def load_data():
    """Load processed datasets."""
    games = pd.read_csv(GAMES_PATH)

    # Explicit date parsing: source dates are in DD/MM/YYYY format
    games["game_date"] = pd.to_datetime(
        games["game_date"],
        dayfirst=True,
        errors="coerce"
    )

    team_results = pd.read_csv(TEAM_RESULTS_PATH)

    return games, team_results


def calculate_metrics(games, team_results):
    """Calculate key portfolio project metrics."""
    metrics = {
        "games_count": len(games),
        "period_start": games["game_date"].min().date(),
        "period_end": games["game_date"].max().date(),
        "avg_teams_per_game": round(games["teams_count"].mean(), 2),
        "max_teams_per_game": int(games["teams_count"].max()),
        "unique_teams": int(team_results["team_id"].nunique()),
    }

    first_10_avg = games.sort_values("game_date").head(10)["teams_count"].mean()
    last_10_avg = games.sort_values("game_date").tail(10)["teams_count"].mean()

    metrics["first_10_games_avg_teams"] = round(first_10_avg, 2)
    metrics["last_10_games_avg_teams"] = round(last_10_avg, 2)
    metrics["teams_growth_abs"] = round(last_10_avg - first_10_avg, 2)

    return metrics


def save_report(metrics):
    """Save a short text summary to reports/quick_summary.txt."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    lines = [
        "That1Quiz Product Analytics - Quick Summary",
        "",
        f"Games analyzed: {metrics['games_count']}",
        f"Period: {metrics['period_start']} - {metrics['period_end']}",
        f"Average teams per game: {metrics['avg_teams_per_game']}",
        f"Maximum teams per game: {metrics['max_teams_per_game']}",
        f"Unique teams: {metrics['unique_teams']}",
        "",
        "Growth proxy:",
        f"Average teams in first 10 games: {metrics['first_10_games_avg_teams']}",
        f"Average teams in last 10 games: {metrics['last_10_games_avg_teams']}",
        f"Absolute growth: {metrics['teams_growth_abs']} teams per game",
    ]

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")


def main():
    games, team_results = load_data()
    metrics = calculate_metrics(games, team_results)

    for key, value in metrics.items():
        print(f"{key}: {value}")

    save_report(metrics)
    print(f"\nReport saved to: {REPORT_PATH}")


if __name__ == "__main__":
    main()
