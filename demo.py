from pynumber_ar import normalize

if __name__ == "__main__":
    samples = [
        ("egy", "عندي 17 دقيقة"),
        ("uae", "عندي 17 دقيقة"),
        ("sau", "نسبة النجاح 42%"),
        ("egy", "كسبنا 100,000 جنية"),
        ("uae", "كسبنا 408,500 درهم"),
    ]

    for dialect, text in samples:
        print(f"[{dialect}] {text}")
        print(" ->", normalize(text, lang="ar", dialect=dialect))
        print()
