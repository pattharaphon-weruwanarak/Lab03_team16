def reverse_words(text):
    """กลับลำดับคำในข้อความ เช่น "hello first year" -> "year first hello" """
    return " ".join(reversed(text.split()))