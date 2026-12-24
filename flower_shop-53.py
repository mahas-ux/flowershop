# === Stage 53: Наценка и скидки ===
# Project: FlowerShop
"""FlowerShop stage 53: compute bouquet price with markup and discounts."""


def make_price_calculator() -> dict:
    """Create a small price calculator for bouquets.

    Returns a dict with helper functions used to add markup and
    apply discounts to a bouquet's item prices.
    """

    def apply_markup(base_price: float, markup_percent: float) -> float:
        """Return the price of a bouquet after applying a markup."""
        return base_price * (1.0 + markup_percent / 100.0)

    def apply_flat_discount(price: float, discount_amount: float) -> float:
        """Return the price after subtracting a fixed discount amount."""
        return price - discount_amount

    def apply_percent_discount(price: float, discount_percent: float) -> float:
        """Return the price after applying a percentage discount."""
        return price * (1.0 - discount_percent / 100.0)

    def compute_price(
        flower_prices: list[float],
        markup_percent: float = 0.0,
        discount_amount: float = 0.0,
        discount_percent: float = 0.0,
    ) -> float:
        """Compute the final bouquet price.

        Steps: sum flower prices, apply markup, then apply discounts.
        """
        base_price = sum(flower_prices)
        marked_up = apply_markup(base_price, markup_percent)
        after_flat = apply_flat_discount(marked_up, discount_amount)
        return apply_percent_discount(after_flat, discount_percent)

    return {
        "apply_markup": apply_markup,
        "apply_flat_discount": apply_flat_discount,
        "apply_percent_discount": apply_percent_discount,
        "compute_price": compute_price,
    }


def demo() -> None:
    """Run a small demonstration of the price calculator."""
    calculator = make_price_calculator()

    flowers = [10.0, 15.0, 25.0, 20.0]
    markup = 20.0
    flat_discount = 5.0
    percent_discount = 10.0

    final_price = calculator["compute_price"](
        flowers,
        markup_percent=markup,
        discount_amount=flat_discount,
        discount_percent=percent_discount,
    )
    print(f"Bouquet flowers prices: {flowers}")
    print(f"Markup percent: {markup}")
    print(f"Flat discount: {flat_discount}")
    print(f"Percent discount: {percent_discount}")
    print(f"Final bouquet price: {final_price:.2f}")


if __name__ == "__main__":
    demo()
