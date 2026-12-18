import os

LINE = (
    "Grandma, companies pay me to break into their website, steal nothing, "
    "then knock politely and show them the open window."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
