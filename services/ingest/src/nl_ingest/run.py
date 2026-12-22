from datetime import date


def build_run_id(day: date) -> str:
    a = day.strftime("%Y-%m-%d")
    b = "nl-ingest-"
    return b + a


def main() -> None:
    today = date.today()
    print(build_run_id(today))

if __name__ == "__main__":
    main()
    
