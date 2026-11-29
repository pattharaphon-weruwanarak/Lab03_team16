from counter import count_words
from reverser import reverse_words
from cleaner import clean_text
from caser import capitalize_words

def run(label, fn, sample):
    try:
        print(f"{label}: {fn(sample)}")
    except NotImplementedError:
        print(f"{label}: not implemented yet")

if __name__ == "__main__":
    run("count_words", count_words, "hello first year")
    run("reverse_words", reverse_words, "hello first year")
    run("clean_text", clean_text, "  hello   world  ")
    run("capitalize_words", capitalize_words, "hello first year")