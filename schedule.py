import json
import sys
from datetime import date, datetime, timezone, timedelta
from pathlib import Path


JST = timezone(timedelta(hours=9))
SCHEDULE_FILE = Path(__file__).with_name("schedule.json")


def load_schedule():
    """schedule.json を読み込んで予定の一覧を返す。"""
    with SCHEDULE_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def filter_by_date(events, target_date):
    """指定日の予定だけを開始時刻順にして返す。"""
    result = [event for event in events if event["start"][:10] == target_date]
    return sorted(result, key=lambda event: event["start"])


def format_event(event):
    """予定1件を表示用の文字列にする。"""
    start = datetime.fromisoformat(event["start"]).strftime("%H:%M")
    end = datetime.fromisoformat(event["end"]).strftime("%H:%M")
    location = event.get("location")
    line = f"{start}-{end}  {event['title']}"
    if location:
        line += f"  @{location}"
    return line


def main():
    if len(sys.argv) > 2:
        print("使い方: py schedule.py [YYYY-MM-DD]")
        return

    if len(sys.argv) == 2:
        try:
            target_date = date.fromisoformat(sys.argv[1]).isoformat()
        except ValueError:
            print("日付は YYYY-MM-DD の形式で指定してください。")
            return
    else:
        target_date = datetime.now(JST).date().isoformat()

    try:
        events = load_schedule()
    except FileNotFoundError:
        print(f"schedule.json が見つかりません: {SCHEDULE_FILE}")
        return
    except json.JSONDecodeError as error:
        print(f"schedule.json の形式が正しくありません: {error}")
        return

    day_events = filter_by_date(events, target_date)
    print(f"{target_date} の予定 {len(day_events)} 件")
    for event in day_events:
        print(format_event(event))


if __name__ == "__main__":
    main()
