"""Owned brand information facet."""

from __future__ import annotations

from dataclasses import dataclass, field

from shared.domain.errors import DomainValidationError


@dataclass(kw_only=True, slots=True)
class BrandProfile:
    """Project brand guidelines owned by Project Brain."""

    brand_name: str
    color_palette: tuple[str, ...] = field(default_factory=tuple)
    typography: str | None = None
    tone_of_voice: str | None = None
    spatial_guidelines: str | None = None

    def __post_init__(self) -> None:
        normalized_name = self.brand_name.strip()
        if not normalized_name:
            raise DomainValidationError("Brand name cannot be empty")
        if normalized_name != self.brand_name:
            object.__setattr__(self, "brand_name", normalized_name)
        normalized_palette = tuple(color.strip() for color in self.color_palette if color.strip())
        if self.color_palette and not normalized_palette:
            raise DomainValidationError("Brand color palette cannot contain only blank values")
        object.__setattr__(self, "color_palette", normalized_palette)
        for field_name in ("typography", "tone_of_voice", "spatial_guidelines"):
            value = getattr(self, field_name)
            if value is None:
                continue
            normalized = value.strip()
            if not normalized:
                raise DomainValidationError(f"{field_name} cannot be blank when provided")
            if normalized != value:
                object.__setattr__(self, field_name, normalized)

    def update(
        self,
        *,
        brand_name: str | None = None,
        color_palette: tuple[str, ...] | None = None,
        typography: str | None = None,
        tone_of_voice: str | None = None,
        spatial_guidelines: str | None = None,
    ) -> BrandProfile:
        return BrandProfile(
            brand_name=brand_name if brand_name is not None else self.brand_name,
            color_palette=color_palette if color_palette is not None else self.color_palette,
            typography=typography if typography is not None else self.typography,
            tone_of_voice=tone_of_voice if tone_of_voice is not None else self.tone_of_voice,
            spatial_guidelines=(
                spatial_guidelines
                if spatial_guidelines is not None
                else self.spatial_guidelines
            ),
        )
