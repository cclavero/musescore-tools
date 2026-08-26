"""musescore-tools CLI module entrypoint script."""

# Imports
from mstools_cli import cli, CLI_NAME


# Entrypoint
def cli_exec():
    """Main function to execute the CLI command."""
    cli.cli_init()
    cli.cmd(prog_name=CLI_NAME)


if __name__ == "__main__":
    cli_exec()
