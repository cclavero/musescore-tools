"""Main musescore-tools CLI implementation."""

# Imports
from typing import Optional

import typer
from mstools_cli import CLI_NAME, CLI_VERSION
from mstools_cli.cmd import cmd_info
from mstools_cli.cmd_ms_soundsmanager import cmd_install as cmd_msSoundsManager_install
from mstools_cli.cmd_ms_soundsmanager import cmd_remove as cmd_msSoundsManager_remove
from mstools_cli.cmd_ms_studio import cmd_install as cmd_msStudio_install
from mstools_cli.cmd_ms_studio import cmd_remove as cmd_msStudio_remove
from mstools_cli.cmd_ms_studio import cmd_update as cmd_msStudio_update

# Init Typer
app = typer.Typer(
    help="MuseScore Tools CLI to manage MuseScore Studio and MuseSounds Manager installs on Linux"
)


# CLI init
def cli_init() -> None:
    """Function to initialize the CLI env."""

    # TODO
    # which curl &> /dev/null || (echo "Error: curl command not installed. Please install it !!"; exit 1)
    #
    # mkdir -p ${cliPath}
    # if [ ! -f ${cliDataFile} ]; then
    #   echo "${dataEmptyFile}" > ${cliDataFile}
    # fi
    # source ${cliDataFile}
    #
    # mkdir -p ${cliDownloadPath}
    return


# Global options
def opt_version(called: bool) -> None:
    """Function to execute the optional flag '--version'."""
    if called:
        print(f"{CLI_NAME} ver. {CLI_VERSION}")
        raise typer.Exit()


# Commands & options
@app.callback()
def main(
    # pylint: disable=unused-argument
    version: Optional[bool] = typer.Option(
        None, "--version", "-v", help="Print the CLI version", callback=opt_version, is_eager=True
    )
) -> None:
    """Main callback function to define the global optional flags functions, called when the CLI starts their execution."""
    return


@app.command(help="Print the installed MuseScore Studio and MuseSounds info")
def info() -> None:
    """Function with the 'info' command definition."""
    cmd_info()


@app.command(help="Install the MuseScore Studio app and MuseSounds last version")
def install() -> None:
    """Function with the 'install' command definition."""
    cmd_msStudio_install()
    cmd_msSoundsManager_install()


@app.command(help="Upgrade the current MuseScore Studio if found")
def update() -> None:
    """Function with the 'update' command definition."""
    cmd_msStudio_update()


@app.command(help="Remove the MuseScore Studio app and MuseSounds")
def remove() -> None:
    """Function with the 'remove' command definition."""
    cmd_msStudio_remove()
    cmd_msSoundsManager_remove()
