def generate_contract(*, for_hl7types: bool = False) -> str:
    """Generate the shared, version-independent inspection interface."""
    base_import = (
        "from hl7types.hl7 import HL7Model"
        if for_hl7types
        else "from pydantic import BaseModel as HL7Model"
    )
    return f"""from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pydantic import AliasChoices
{base_import}


@dataclass(frozen=True)
class Member:
    attribute: str
    reference: type | None
    order: int
    min_occurs: int
    max_occurs: int | None


@dataclass(frozen=True)
class Position:
    position: int
    attribute: str
    aliases: tuple[str, ...]
    datatype: str
    min_occurs: int
    max_occurs: int | None


class _Structure(HL7Model):
    version: ClassVar[str]
    declared_members: ClassVar[tuple[Member, ...]] = ()

    @classmethod
    def members(cls) -> tuple[Member, ...]:
        return cls.declared_members


class HL7Message(_Structure):
    structure_id: ClassVar[str]


class HL7Group(_Structure):
    group_name: ClassVar[str]


class _Positional(HL7Model):
    version: ClassVar[str]

    @classmethod
    def positions(cls) -> tuple[Position, ...]:
        result = []
        for attribute, field in cls.model_fields.items():
            meta = field.json_schema_extra or {{}}
            if not isinstance(meta, dict) or "hl7_position" not in meta:
                continue
            alias = field.validation_alias
            aliases = tuple(dict.fromkeys(
                value for value in (alias.choices if isinstance(alias, AliasChoices) else ())
                if isinstance(value, str) and value not in (attribute, field.serialization_alias)
            ))
            result.append(Position(
                meta["hl7_position"], attribute, aliases, meta["hl7_datatype"],
                meta["hl7_min_occurs"], meta["hl7_max_occurs"],
            ))
        return tuple(sorted(result, key=lambda item: item.position))


class HL7Segment(_Positional):
    segment_id: ClassVar[str]


class HL7Composite(_Positional):
    datatype_id: ClassVar[str]
"""
