"""musescore-tools CLI global commands implementation."""

# Imports
from mstools_cli.cli_config import CLIConfig


# Commands
def cmd_info(cli_data:CLIConfig) -> None:
    """Function to implement the 'info' command."""

    # TODO: Implement
    #print(cli_data)
    #print(cli_data.ms_studio.app_image_file)
    print(cli_data.to_yaml())