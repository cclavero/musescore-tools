"""musescore-tools CLI module entrypoint script."""

# Imports
from mstools_cli import cli, CLI_NAME
from mstools_cli.cli import cli_init


# Entrypoint
def exec_cli():
    """Main function to execute the CLI command."""
    cli_init()
    cli.app(prog_name=CLI_NAME)


if __name__ == "__main__":
    exec_cli()
