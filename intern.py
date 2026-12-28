def run_admin_command(cmd: str) -> str:
    """VULNERABLE: exec() on user-controlled input."""
    # DANGEROUS: executes arbitrary Python
    exec(cmd)
    return "done"
