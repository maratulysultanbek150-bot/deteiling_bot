def is_valid_text(text, min_len=2, max_len=50):
    if not text:
        return False
    text = text.strip()
    return min_len <= len(text) <= max_len


def is_valid_phone(phone):
    if not phone:
        return False
    cleaned_phone = "".join((i for i in phone if i.isdigit()))
    return 10 <= len(cleaned_phone) <= 15
