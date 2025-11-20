import win32evtlog
import json
from datetime import datetime

def read_event_logs(
    log_type="System",
    server="localhost",
    event_id_filter=None,
    level_filter=None,
    start_time=None,
    end_time=None,
    max_records=10000
):
    handle = win32evtlog.OpenEventLog(server, log_type)

    # ÖNEMLİ: İleri yönde okuyoruz, her zaman çalışır
    flags = win32evtlog.EVENTLOG_FORWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

    events = []
    read_total = 0

    while True:
        try:
            records = win32evtlog.ReadEventLog(handle, flags, 0)
        except:
            break

        if not records:
            break  # boş liste döndüyse bitti

        for event in records:
            read_total += 1
            if read_total > max_records:
                return events

            event_time = event.TimeGenerated.Format()

            # ---- Filtreler ----
            if event_id_filter and event.EventID not in event_id_filter:
                continue

            if level_filter and event.EventType not in level_filter:
                continue

            event_dt = datetime.strptime(event_time, "%c")
            if start_time and event_dt < start_time:
                continue
            if end_time and event_dt > end_time:
                continue

            # ---- Kaydı ekle ----
            events.append({
                "EventID": event.EventID,
                "Source": event.SourceName,
                "Time": event_time,
                "Computer": event.ComputerName,
                "Category": event.EventCategory,
                "Type": event.EventType,
                "Strings": event.StringInserts,
            })

    return events


def save_to_json(data, filename="events.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"[+] JSON kaydedildi:", filename)


if __name__ == "__main__":
    logs = read_event_logs(
        log_type="System",
        level_filter=[1, 2, 4],  # Error, Warning, Info
    )
    print(f"[+] Toplam okunan log: {len(logs)}")

    save_to_json(logs, "system_events.json")
