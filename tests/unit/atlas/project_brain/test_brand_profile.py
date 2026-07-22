"""Tests for BrandProfile value object."""

from __future__ import annotations

import pytest

from atlas.project_brain.domain.value_objects.brand_profile import BrandProfile
from shared.domain.errors import DomainValidationError


def test_brand_profile_requires_name() -> None:
    with pytest.raises(DomainValidationError, match="Brand name"):
        BrandProfile(brand_name="   ")


def test_brand_profile_update_returns_new_instance() -> None:
    original = BrandProfile(brand_name="Studio X", color_palette=("#111111",))
    updated = original.update(brand_name="Studio Y", typography="Grotesk")

    assert original.brand_name == "Studio X"
    assert updated.brand_name == "Studio Y"
    assert updated.typography == "Grotesk"
    assert updated.color_palette == ("#111111",)


def test_brand_profile_rejects_blank_optional_fields() -> None:
    with pytest.raises(DomainValidationError, match="typography"):
        BrandProfile(brand_name="Valid", typography="   ")
