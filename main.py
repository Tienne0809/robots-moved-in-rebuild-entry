import os


JOKE = (
    "The robots moved in quietly: my fridge now orders the groceries, "
    "my vacuum judges my guests, and my alarm clock negotiates my "
    "wake-up time like a union rep."
)


def joke():
    return JOKE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(joke())


if __name__ == "__main__":
    main()
