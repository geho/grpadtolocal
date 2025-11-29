from typing import Iterable, List, Sequence


def render_commands(commands: Sequence[Sequence[str]]) -> List[str]:
    """
    Convert command sequences to shell-friendly strings for preview output.
    """
    return [" ".join(cmd) for cmd in commands]
