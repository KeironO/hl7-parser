from hl7parser.consts import ALIAS_INDENT, FIELD_INDENT, INNER_INDENT
from hl7parser.helpers.string import str_kwarg


def make_field(
    fname: str,
    ann: str,
    default: str,
    short_name: str,
    long_alias: str,
    ser_alias: str,
    title: str,
    description: str = "",
    max_length: int | None = None,
    min_occurs: int = 0,
    position: int | None = None,
    datatype: str = "",
    max_occurs: int | None = 1,
) -> list[str]:
    """Return indented lines for one Field() declaration."""
    out = [f"{FIELD_INDENT}{fname}: {ann} = Field("]
    if default == "..." and ann.startswith("List["):
        out.append(f"{INNER_INDENT}min_length={min_occurs},")
    elif default != "...":
        out.append(f"{INNER_INDENT}default={default},")
    if max_length is not None:
        out.append(f"{INNER_INDENT}max_length={max_length},")
    out.append(f"{INNER_INDENT}validation_alias=AliasChoices(")
    out.append(f'{ALIAS_INDENT}"{short_name}",')
    out.append(f'{ALIAS_INDENT}"{long_alias}",')
    out.append(f'{ALIAS_INDENT}"{ser_alias}",')
    out.append(f"{INNER_INDENT}),")
    out.append(f'{INNER_INDENT}serialization_alias="{ser_alias}",')
    if title:
        out.extend(str_kwarg("title", title))
    if description:
        out.extend(str_kwarg("description", description))
    if position is not None:
        out.append(
            f'{INNER_INDENT}json_schema_extra={{"hl7_position": {position}, '
            f'"hl7_datatype": {datatype!r}, "hl7_min_occurs": {min_occurs}, '
            f'"hl7_max_occurs": {max_occurs!r}}},'
        )
    out.append(f"{FIELD_INDENT})")
    return out


def make_member_field(
    fname: str,
    ann: str,
    default: str,
    min_occurs: int,
    max_occurs: int | None,
    description: str = "",
) -> list[str]:
    """Return indented lines for a group/message member Field() declaration."""
    out = [f"{FIELD_INDENT}{fname}: {ann} = Field("]
    if default == "..." and ann.startswith("List["):
        out.append(f"{INNER_INDENT}min_length={min_occurs},")
    elif default != "...":
        out.append(f"{INNER_INDENT}default={default},")
    out.extend(str_kwarg("title", fname))
    if description:
        out.extend(str_kwarg("description", description))
    out.append(f"{FIELD_INDENT})")
    return out
