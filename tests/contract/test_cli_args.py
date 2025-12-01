import pytest

from grpadtolocal.cli.main import parse_args


def test_requires_sources_and_target():
    with pytest.raises(SystemExit):
        parse_args([])


def test_defaults_mode_preview_and_keytab():
    args = parse_args(["--sources", "GroupA", "--target", "localgroup"])
    assert args.mode == "preview"
    assert args.kerberos_keytab == "/etc/krb5.keytab"
    assert args.extra_user == []


def test_accepts_multiple_sources_and_extras():
    args = parse_args(
        [
            "--sources",
            "GroupA",
            "GroupB",
            "--target",
            "localgroup",
            "--extra-user",
            "localadmin",
            "--extra-user",
            "aduser",
            "--mode",
            "apply",
        ]
    )
    assert args.mode == "apply"
    assert args.sources == ["GroupA", "GroupB"]
    assert args.extra_user == ["localadmin", "aduser"]
