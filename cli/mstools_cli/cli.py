"""Main musescore-tools CLI implementation."""

# Imports
import os

from pathlib import Path
from typing import Optional

import typer

from mstools_cli import CLI_NAME, CLI_VERSION
from mstools_cli.common import save_yaml, load_yaml
from mstools_cli.cmd import cmd_info
from mstools_cli.cmd_ms_soundsmanager import (
    cmd_install as cmd_msSoundsManager_install,
    cmd_remove as cmd_msSoundsManager_remove,
)
from mstools_cli.cmd_ms_studio import (
    cmd_install as cmd_msStudio_install,
    cmd_remove as cmd_msStudio_remove,
    cmd_update as cmd_msStudio_update,
)

# Constants
CLI_HOME_PATH = f"{Path.home()}/.musescore-tools"
CLI_DATA_FILE = f"{CLI_HOME_PATH}/data.yaml"
CLI_DATA_DEFAULT = {
    "version": CLI_VERSION,
    "musescoreStudio": {"version": None, "appImageFile": None, "path": None, "date": None},
}
CLI_DOWNLOAD_PATH = f"{CLI_HOME_PATH}/download"

# Global vars
cli_data = {}
cmd = typer.Typer(  # Init Typer
    help="MuseScore Tools CLI to manage MuseScore Studio and MuseSounds Manager installs on Linux"
)


# CLI init
def cli_init() -> None:
    """Function to initialize the CLI env."""
    global cli_data

    # CLI home folder
    if not os.path.exists(CLI_HOME_PATH):
        os.mkdir(CLI_HOME_PATH)

    # CLI data
    if not os.path.exists(CLI_DATA_FILE):  # Init
        save_yaml(CLI_DATA_FILE, CLI_DATA_DEFAULT)
    cli_data = load_yaml(CLI_DATA_FILE)

    # Download folder
    if not os.path.exists(CLI_DOWNLOAD_PATH):
        os.mkdir(CLI_DOWNLOAD_PATH)

    # Init
    if CLI_VERSION != cli_data["version"]:
        # TODO: Migration
        print("TODO: Migrate version")


# Global options
def opt_version(called: bool) -> None:
    """Function to execute the optional flag '--version'."""
    if called:
        print(f"{CLI_NAME} ver. {CLI_VERSION}")
        raise typer.Exit()


# Commands & options
@cmd.callback()
def main(
    # pylint: disable=unused-argument
    version: Optional[bool] = typer.Option(
        None, "--version", "-v", help="Print the CLI version", callback=opt_version, is_eager=True
    )
) -> None:
    """Main callback function to define the global optional flags functions, called when the CLI starts their execution."""
    return


@cmd.command(help="Print the installed MuseScore Studio and MuseSounds info")
def info() -> None:
    """Function with the 'info' command definition."""
    cmd_info(cli_data)


@cmd.command(help="Install the MuseScore Studio app and MuseSounds last version")
def install() -> None:
    """Function with the 'install' command definition."""
    cmd_msStudio_install()
    cmd_msSoundsManager_install()


@cmd.command(help="Upgrade the current MuseScore Studio if found")
def update() -> None:
    """Function with the 'update' command definition."""
    cmd_msStudio_update()


@cmd.command(help="Remove the MuseScore Studio app and MuseSounds")
def remove() -> None:
    """Function with the 'remove' command definition."""
    cmd_msStudio_remove()
    cmd_msSoundsManager_remove()
