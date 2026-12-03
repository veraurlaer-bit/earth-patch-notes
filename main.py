# Entry program for the Planet Earth v2.0 Patch Notes contest on make.fun.
# It writes a single changelog-style one-liner to /output/entry.txt.
LINE = "Earth v2.0: Fixed dryers eating socks — they now return them in pairs; Known issue: one sock per household is still retained as a service fee."


def main():
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
