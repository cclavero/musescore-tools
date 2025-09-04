"""Main musecore-tools CLI implementaiton."""
# mstools_cli/cli.py

# Imports
import typer
from typing import Optional

from cmd import cmd_info
from cmd_ms_studio import cmd_install as cmd_msStudio_install, cmd_update as cmd_msStudio_update, cmd_remove as cmd_msStudio_remove
from cmd_ms_soundsmanager import cmd_install as cmd_msSoundsManager_install, cmd_remove as cmd_msSoundsManager_remove

# Constants
CLI_NAME = "mstools"
CLI_VERSION = "0.0.1"

# Init Typer
app = typer.Typer(help="MuseScore Tools CLI to manage MuseScore Studio and MuseSounds Manager installs on Linux")

# CLI init
def cli_init() -> None:
  # TEMP
  
  """
  which curl &> /dev/null || (echo "Error: curl command not installed. Please install it !!"; exit 1)

  mkdir -p ${cliPath}
  if [ ! -f ${cliDataFile} ]; then
    echo "${dataEmptyFile}" > ${cliDataFile}
  fi
  source ${cliDataFile}

  mkdir -p ${cliDownloadPath}
  """

# Global options
def opt_version(called: bool) -> None:
  if called:
    typer.echo(f"{CLI_NAME} ver. {CLI_VERSION}")
    raise typer.Exit()

# Commands & options
@app.callback()
def main(
  version: Optional[bool] = typer.Option(None, "--version", "-v", help="Print the CLI version", callback=opt_version, is_eager=True)
)-> None:
  return

@app.command(help="Print the installed MuseScore Studio and MuseSounds info")
def info() -> None:
  # TEMP
  cmd_info()

@app.command(help="Install the MuseScore Studio app and MuseSounds last version")
def install() -> None:
  # TEMP
  cmd_msStudio_install()
  cmd_msSoundsManager_install()

@app.command(help="Upgrade the current MuseScore Studio if found")
def update() -> None:
  # TEMP
  cmd_msStudio_update()

@app.command(help="Remove the MuseScore Studio app and MuseSounds")
def remove() -> None:
  # TEMP
  cmd_msStudio_remove()
  cmd_msSoundsManager_remove()

# Main functions & entrypoint
def main():
  cli_init()
  app(prog_name=CLI_NAME)

if __name__ == "__main__":
  main()
