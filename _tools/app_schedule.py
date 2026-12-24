"""blvl 앱 일정 파일(assets/blvl/schedule.json) 검사기. 올리기 전에 꼭 실행: python3 _tools/app_schedule.py
지난 일정은 자동으로 지우고, 모양이 틀리면 오류로 멈춘다."""
import json, re, sys, datetime, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "assets/blvl/schedule.json"
today = (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).date().isoformat()
old = (datetime.date.fromisoformat(today) - datetime.timedelta(days=14)).isoformat()
d = json.loads(P.read_text(encoding="utf-8")); err = []; keep = []; ids = set()
day = re.compile(r"^\d{4}-\d{2}-\d{2}$")
def ok(s):
    try: return bool(day.match(str(s))) and bool(datetime.date.fromisoformat(s))
    except ValueError: return False
for x in d.get("items", []):
    n = x.get("id", "?")
    if not re.match(r"^[a-z0-9-]+$", str(n)) or n in ids: err.append(f"{n}: id가 없거나 겹침")
    ids.add(n)
    if x.get("kind") not in ("release", "event", "lottery"): err.append(f"{n}: kind")
    if x.get("region") not in ("KR", "JP", "EN"): err.append(f"{n}: region")
    if not ok(x.get("date")): err.append(f"{n}: date"); continue
    if "end" in x and (not ok(x["end"]) or x["end"] < x["date"]): err.append(f"{n}: end")
    if "time" in x and not re.match(r"^\d{2}:\d{2}$", x["time"]): err.append(f"{n}: time")
    if "open" in x and not re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}$", x["open"]): err.append(f"{n}: open")
    if not isinstance(x.get("sure"), bool): err.append(f"{n}: sure")
    if not str(x.get("title", "")).strip() or not str(x.get("from", "")).strip(): err.append(f"{n}: title/from")
    if not str(x.get("url", "")).startswith("https://") or ("apply" in x and not str(x["apply"]).startswith("https://")): err.append(f"{n}: 링크")
    last = x.get("end", x["date"])
    if last >= (old if x.get("kind") == "release" else today): keep.append(x)
if err: sys.exit("고칠 것:\n" + "\n".join(err))
if len(keep) < 5: sys.exit(f"일정이 {len(keep)}개뿐이라 멈춤 (실수로 지운 게 아닌지 확인)")
order = {"release": 0, "event": 1, "lottery": 2}
keep.sort(key=lambda x: (order[x["kind"]], x["date"], x["id"]))
P.write_text('{\n  "updatedAt": "%s",\n  "items": [\n%s\n  ]\n}\n' % (today, ",\n".join("    " + json.dumps(x, ensure_ascii=False) for x in keep)), encoding="utf-8")
print(f"좋아요: {len(keep)}개, 지난 일정 {len(d['items'])-len(keep)}개 정리, {today}")
