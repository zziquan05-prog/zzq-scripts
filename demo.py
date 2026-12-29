import datetime
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
print(f"hello zzq, 脚本跑通了 {now:%Y-%m-%d %H:%M:%S} 北京时间")
with open("heartbeat.log", "a", encoding="utf-8") as f:
    f.write(f"{now:%Y-%m-%d %H:%M:%S} ok\n")
