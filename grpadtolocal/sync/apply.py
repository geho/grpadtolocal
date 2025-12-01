import subprocess
from typing import Callable, Iterable, List, Sequence, Set

from grpadtolocal.sync.local_groups import get_group_members, group_exists


def build_commands(target_group: str, to_add: Iterable[str], to_remove: Iterable[str]) -> List[List[str]]:
    """
    Build shell commands needed to add/remove users from a local group.
    Does not execute them; safe for preview mode.
    """
    commands: List[List[str]] = []
    if not group_exists(target_group):
        commands.append(["groupadd", target_group])

    for user in sorted(set(to_add)):
        commands.append(["usermod", "-a", "-G", target_group, user])
    for user in sorted(set(to_remove)):
        commands.append(["gpasswd", "-d", user, target_group])
    return commands


def apply_commands(commands: Sequence[Sequence[str]], runner: Callable[..., subprocess.CompletedProcess] = None) -> None:
    """
    Execute commands sequentially, raising on failure.
    """
    run = runner or (lambda *args, **kwargs: subprocess.run(*args, **kwargs))
    for cmd in commands:
        result = run(cmd, check=False, capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"Command failed ({cmd}): {result.stderr.strip()}")


def desired_members_with_extras(desired: Set[str], extras: Iterable[str]) -> Set[str]:
    merged = set(desired)
    merged.update(extras)
    return merged


def apply_sync(
    target_group: str,
    desired_members: Set[str],
    extras: Iterable[str],
    *,
    runner: Callable[..., subprocess.CompletedProcess] = None,
) -> None:
    """
    Compute diff against current local group and apply changes.
    """
    current = get_group_members(target_group)
    desired = desired_members_with_extras(desired_members, extras)
    to_add = desired - current
    to_remove = current - desired
    if not to_add and not to_remove and group_exists(target_group):
        return
    commands = build_commands(target_group, to_add, to_remove)
    apply_commands(commands, runner=runner)
