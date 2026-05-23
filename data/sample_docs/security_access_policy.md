# Security Access Policy

All production access must use SSO and MFA. Shared accounts are prohibited. Secrets must not be stored in tickets, chat messages, notebooks, or source code.

If a token or secret is exposed:
1. Revoke the credential immediately.
2. Preserve logs for investigation.
3. Identify affected systems and permissions.
4. Rotate dependent credentials.
5. Create a security incident if production data or customer access may be affected.

Access reviews must be performed quarterly for privileged roles.
