# === Stage 35: Взвешенный рейтинг ===
# Project: FlowerShop
"""FlowerShop stage 35: bouquet rating by weighted sum of several metrics.

Each bouquet is rated by combining several indicators with configurable
weights. The module is self-contained and uses only the standard library.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class RatingMetric(Enum):
    FRESHNESS = "freshness"
    COMPLETION = "completion"
    PRICE = "price"
    POPULARITY = "popularity"


@dataclass(frozen=True)
class WeightScheme:
    """Configurable weights for the rating indicators."""

    freshness: float = 0.40
    completion: float = 0.25
    price: float = 0.20
    popularity: float = 0.15

    def normalize(self) -> "WeightScheme":
        total = sum(self._values())
        if total <= 0:
            raise ValueError("weights must sum to a positive number")
        return WeightScheme(
            freshness=self.freshness / total,
            completion=self.completion / total,
            price=self.price / total,
            popularity=self.popularity / total,
        )

    def _values(self) -> tuple[float, float, float, float]:
        return (
            self.freshness,
            self.completion,
            self.price,
            self.popularity,
        )


@dataclass(frozen=True)
class BouquetRating:
    """Result of rating a bouquet: the score and the breakdown."""

    score: float
    breakdown: dict[RatingMetric, float] = field(default_factory=dict)
    scheme: WeightScheme = field(default_factory=WeightScheme)

    def as_dict(self) -> dict:
        return {
            "score": self.score,
            "breakdown": {metric.value: value for metric, value in self.breakdown.items()},
            "scheme": {
                "freshness": self.scheme.freshness,
                "completion": self.scheme.completion,
                "price": self.scheme.price,
                "popularity": self.scheme.popularity,
            },
        }


def clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    """Restrict value to the inclusive [low, high] range."""
    return max(low, min(high, value))


def weight_by_metric(
    scheme: WeightScheme, metric: RatingMetric
) -> float:
    """Return the normalized weight for a metric, or zero if unknown."""
    normalized = scheme.normalize()
    mapping = {
        RatingMetric.FRESHNESS: normalized.freshness,
        RatingMetric.COMPLETION: normalized.completion,
        RatingMetric.PRICE: normalized.price,
        RatingMetric.POPULARITY: normalized.popularity,
    }
    return mapping.get(metric, 0.0)


def rating_from_metrics(
    metrics: dict[RatingMetric, float], scheme: WeightScheme | None = None
) -> BouquetRating:
    """Compute a bouquet rating as the weighted sum of metric values.

    The metrics are clamped into [0, 100] before weighting so that a single
    outlier cannot dominate the final score. Weights are normalized so that
    the score stays within [0, 100] when every metric is at its maximum.
    """
    if scheme is None:
        scheme = WeightScheme()
    normalized = scheme.normalize()
    breakdown: dict[RatingMetric, float] = {}
    total = 0.0
    for metric in (
        RatingMetric.FRESHNESS,
        RatingMetric.COMPLETION,
        RatingMetric.PRICE,
        RatingMetric.POPULARITY,
    ):
        value = clamp(metrics.get(metric, 0.0))
        breakdown[metric] = value
        total += value * weight_by_metric(normalized, metric)
    score = total / 100.0
    return BouquetRating(
        score=clamp(score), breakdown=breakdown, scheme=normalized
    )


def rating_ranking(ratings: list[BouquetRating]) -> list[BouquetRating]:
    """Sort ratings from highest to lowest score."""
    return sorted(ratings, key=lambda rating: rating.score, reverse=True)
