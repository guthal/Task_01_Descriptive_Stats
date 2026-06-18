import csv
import math
import statistics
from collections import Counter


def parse_number(value):
    if value is None:
        return None

    text = str(value).strip()
    if text == "":
        return None

    lower = text.lower()
    if lower in {"n/a", "na", "null", "none", "nan"}:
        return None

    # Remove common currency formatting and commas.
    cleaned = text.replace("$", "").replace("£", "").replace("€", "").replace(",", "")
    cleaned = cleaned.strip()

    try:
        if "." in cleaned or "e" in cleaned.lower():
            number = float(cleaned)
            if math.isfinite(number):
                return number
        else:
            return int(cleaned)
    except (ValueError, TypeError):
        try:
            number = float(cleaned)
            if math.isfinite(number):
                return number
        except (ValueError, TypeError):
            return None

    return None


def load_rows(csv_path):
    with open(csv_path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = [row for row in reader]
        return rows, reader.fieldnames or []


def infer_column_type(values):
    non_missing = [value for value in values if value is not None and value != ""]
    if not non_missing:
        return "categorical", [], []

    numeric_values = [parse_number(value) for value in non_missing]
    numeric_non_missing = [num for num in numeric_values if num is not None]

    if len(numeric_non_missing) > len(non_missing) / 2:
        return "numeric", numeric_non_missing, non_missing
    return "categorical", non_missing, non_missing


def numeric_stats(values):
    if not values:
        return {
            "count": 0,
            "mean": None,
            "min": None,
            "max": None,
            "std_dev": None,
            "median": None,
        }

    count = len(values)
    mean = statistics.mean(values)
    minimum = min(values)
    maximum = max(values)
    median = statistics.median(values)
    std_dev = statistics.pstdev(values) if count > 0 else 0.0

    return {
        "count": count,
        "mean": mean,
        "min": minimum,
        "max": maximum,
        "std_dev": std_dev,
        "median": median,
    }


def categorical_stats(values):
    if not values:
        return {
            "count": 0,
            "unique": 0,
            "mode": None,
            "mode_frequency": 0,
            "top_5": [],
        }

    counter = Counter(values)
    most_common = counter.most_common()
    mode, mode_frequency = most_common[0]
    top_5 = [item for item, _ in most_common[:5]]

    return {
        "count": len(values),
        "unique": len(counter),
        "mode": mode,
        "mode_frequency": mode_frequency,
        "top_5": top_5,
    }


def format_value(value):
    if value is None:
        return "None"
    if isinstance(value, float):
        return f"{value:.6g}"
    return str(value)


def analyze_columns(rows, columns):
    summary = {}
    total_rows = len(rows)

    for column in columns:
        values = [row.get(column, "") for row in rows]
        missing = sum(1 for value in values if value is None or str(value).strip() == "")
        non_missing_values = [value for value in values if value is not None and str(value).strip() != ""]

        column_type, numeric_values, all_non_missing = infer_column_type(values)
        if column_type == "numeric":
            stats = numeric_stats(numeric_values)
        else:
            stats = categorical_stats(all_non_missing)

        summary[column] = {
            "missing": missing,
            "type": column_type,
            "stats": stats,
        }

    return summary


def print_report(rows, columns, summary):
    total_rows = len(rows)
    total_columns = len(columns)

    print("DATASET SUMMARY")
    print("--------------")
    print(f"Total rows: {total_rows}")
    print(f"Total columns: {total_columns}")
    print()
    print("Missing values per column and inferred type:")

    for column in columns:
        info = summary[column]
        print(f"- {column}: missing={info['missing']}, type={info['type']}")

    print("\nCOLUMN ANALYSIS")
    print("---------------")

    for column in columns:
        info = summary[column]
        stats = info["stats"]
        print(f"\nColumn: {column}")
        print(f"Type: {info['type']}")
        print(f"Missing: {info['missing']}")

        if info["type"] == "numeric":
            print(f"  count: {stats['count']}")
            print(f"  mean: {format_value(stats['mean'])}")
            print(f"  min: {format_value(stats['min'])}")
            print(f"  max: {format_value(stats['max'])}")
            print(f"  standard deviation: {format_value(stats['std_dev'])}")
            print(f"  median: {format_value(stats['median'])}")
        else:
            print(f"  count: {stats['count']}")
            print(f"  unique values: {stats['unique']}")
            print(f"  mode: {format_value(stats['mode'])}")
            print(f"  mode frequency: {stats['mode_frequency']}")
            print(f"  top 5 values: {stats['top_5']}")


def main():
    csv_path = "data/fb_ads_president_scored_anon.csv"
    rows, columns = load_rows(csv_path)

    if not columns:
        print("No columns found in CSV.")
        return

    summary = analyze_columns(rows, columns)
    print_report(rows, columns, summary)


if __name__ == "__main__":
    main()
