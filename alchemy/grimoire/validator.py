def validate_ingredients(ingredients: str) -> str:
    valid_word = ["fire", "water", "earth", "air"]
    for word in valid_word:
        if word in ingredients:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
