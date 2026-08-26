"""musescore-tools CLI MuseScore Studio commands implementation."""

# Imports
# import requests

# Constants
MS_STUDIO_RELEASE_URL = "https://api.github.com/repos/musescore/MuseScore/releases/latest"

# Commands
def cmd_install() -> None:
    """Function to implement the MuseScore Studio 'install' command."""
    print("> Install MuseScore Studio last release:")

    # TEMP: Check if we need to update instead of install

    # # TODO
    # # if [ "${msStudioInstalled}" == "true" ]; then
    # # echo "MuseScore Studio already installed. Please execute the 'update' command instead."
    # # exit 1
    # # fi

    # # TEMP
    # # download_msStudioRelease

    # print("1. Getting MuseScore Studio last release")

    # # TEMP: Errors
    # req = requests.get(MS_STUDIO_RELEASE_URL)
    # release_data = req.json()
    # ms_studio_release_version = release_data['tag_name']
    # print(f"\t- Release version: {ms_studio_release_version}")

    # # echo "- Release AppImage file: ${msStudioReleaseAppImageFile}"
    # # msStudioReleaseDownloadURL="${msStudioReleaseDownloadURL}/${msStudioReleaseVersion}/${msStudioReleaseAppImageFile}"
    # # echo "- Release download URL: ${msStudioReleaseDownloadURL}"
    # #
    # # print("2. Download MuseScore Studio release install file")
    # # curl -L -o ${cliDownloadPath}/${msStudioReleaseAppImageFile} --progress-bar ${msStudioReleaseDownloadURL}
    # # chmod u+x ${cliDownloadPath}/${msStudioReleaseAppImageFile}

    # # bash -c "${cliDownloadPath}/${msStudioReleaseAppImageFile} install ${appImageInstallPath}"
    # #
    # # echo -e "\n\xE2\x9C\x94 MuseScore Studio installed successfully"
    # #
    # # set_data_file_value "msStudioInstalledVersion" "${msStudioReleaseVersion}"
    # # set_data_file_value "msStudioInstalledAppImageFile" "${msStudioReleaseAppImageFile}"
    # # set_data_file_value "msStudioInstalledPath" "${appImageInstallPath}/bin"
    # # set_data_file_value "msStudioInstalledDate" $(date -Is)


def cmd_update() -> None:
    """Function to implement the MuseScore Studio 'update' command."""

    # TEMP: Check if the app is installed so we can update
    # TODO
    print("cmd_ms_studio_update")


def cmd_remove() -> None:
    """Function to implement the MuseScore Studio 'remove' command."""

    # TEMP: Check if the app is installed so we can remove
    # TODO
    print("cmd_ms_studio_remove")
