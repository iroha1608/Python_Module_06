
def philosophers_stone() -> str:
    from .basic import lead_to_gold
    from ..potions import healing_potion
    return (
        f"Philosopher's stone created using "
        f"{lead_to_gold()} and {healing_potion()}"
    )


def elixir_of_life() -> str:
    return (
            "Elixir of life: eternal youth archieved!"
    )
