import os
from typing import Optional

from ldap3 import ALL, SASL, Connection, Server
from ldap3.core.exceptions import LDAPBindError


class AuthenticationError(RuntimeError):
    """Raised when Kerberos/GSSAPI authentication fails."""


def _set_keytab_env(keytab_path: str) -> None:
    """
    Prefer the provided keytab for Kerberos if it exists.
    Falls back to existing environment (ticket cache) when absent.
    """
    if keytab_path and os.path.exists(keytab_path):
        os.environ["KRB5_CLIENT_KTNAME"] = keytab_path


def build_connection(
    server_uri: str,
    *,
    use_ssl: bool = False,
    keytab_path: str = "/etc/krb5.keytab",
    receive_timeout: int = 10,
    authz_id: Optional[str] = None,
) -> Connection:
    """
    Create and bind an LDAP connection using GSSAPI (Kerberos).
    """
    _set_keytab_env(keytab_path)

    server = Server(server_uri, use_ssl=use_ssl, get_info=ALL)
    try:
        conn = Connection(
            server,
            authentication=SASL,
            sasl_mechanism="GSSAPI",
            auto_bind=True,
            receive_timeout=receive_timeout,
            sasl_credentials=authz_id,
        )
    except LDAPBindError as exc:
        raise AuthenticationError(f"GSSAPI bind failed for {server_uri}") from exc

    return conn
