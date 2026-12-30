import os

def main():
    os.makedirs("/output", exist_ok=True)
    excuse = "My rear passenger door sensor flickered twice at your frantic waving, but the timetable's red digital clock was glaring at me so I kept my warm Cummins engine rolling right past your stop."
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(excuse)

if __name__ == "__main__":
    main()
