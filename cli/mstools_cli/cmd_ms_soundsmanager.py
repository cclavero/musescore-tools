"""musescore-tools CLI MuseScore SoundsManager commands implementation."""

# Imports
# import urllib.request

# Constants
MS_SOUNDS_RELEASE_URL = "https://muse-cdn.com"
MS_SOUNDS_DEB_FILE = "Muse_Sounds_Manager_x64.deb"
MS_SOUNDS_DEB_PACKAGE_NAME = "muse-sounds-manager"

# Commands
def cmd_install(cli_data: dict) -> None:
    """Function to implement the MuseScore SoundsManager 'install' command."""
    
    # TEMP: Check if we need to update instead of install
    #print(cli_data)

    # TEMP 
    # download_url = f"{MS_SOUNDS_RELEASE_URL}/{MS_SOUNDS_DEB_FILE}"
    # print(f"- Downloading last MuseScore Sounds DEB package: '{download_url}'")
    # urllib.request.urlretrieve(download_url, f"{cli_data["download_path"]}/{MS_SOUNDS_DEB_FILE}")




    
    # TEMP
    #   msSoundsDebDownloadURL="${msSoundsReleaseURL}/${msSoundsDebFile}"
    #   echo "- Release download URL: ${msSoundsDebDownloadURL}"

    #   echo "2. Download MuseSounds Manager deb package"
    #   curl -L -o ${cliDownloadPath}/${msSoundsDebFile} --progress-bar ${msSoundsReleaseURL}/${msSoundsDebFile}
    # }



def cmd_update() -> None:
    """Function to implement the MuseScore SoundsManager 'update' command."""

    # TEMP: Check if the package is installed so we can update
    # TODO
    print("cmd_ms_soundsmanager_update")


def cmd_remove() -> None:
    """Function to implement the MuseScore SoundsManager 'remove' command."""

    # TEMP: Check if the package is installed so we can remove
    # TODO
    print("cmd_ms_soundsmanager_remove")
