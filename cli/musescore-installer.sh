#!/bin/bash

###############################################################################
# Utility script to install the las MuseScore Studio version for Linux
#
# @author: Carles Clavero i Matas - carles.clavero@gmail.com
# @version: v1.0 - 2025-07-27
###############################################################################

# Global ----------------------------------------------------------------------
set -e

# Constants -------------------------------------------------------------------
# helpInfo="Usage: ./musescore-installer.sh [COMMAND] [OPTIONS]

# Commands:
#   help          Print this help info
#   version       Print the CLI version
#   info          Print the installed MuseScore Studio app and MuseSounds Manager info
#   install       Install the MuseScore Studio app and MuseSounds Manager last version
#   update        Upgrade the current MuseScore Studio if found
#   remove        Remove the MuseScore Studio app and MuseSounds Manager

# Options:
#   - None -
# "
# cliVersion="v1.0"
# cliPath=~/.musescore-tools
# cliDownloadPath="${cliPath}/download"
# cliDataFile="${cliPath}/data.props"
# dataEmptyFile="msStudioInstalledVersion=
# msStudioInstalledAppImageFile=
# msStudioInstalledPath=
# msStudioInstalledDate="
appImageInstallPath=~/.local

msStudioReleaseURL=https://api.github.com/repos/musescore/MuseScore/releases/latest
msStudioReleaseDownloadURL=https://github.com/musescore/MuseScore/releases/download
msStudioReleaseDataFile=msStudio-rel-data.json

msSoundsReleaseURL=https://muse-cdn.com
msSoundsDebFile=Muse_Sounds_Manager_x64.deb
msSoundsPackageName=muse-sounds-manager

# Functions -------------------------------------------------------------------
# cli_init() {
#   which curl &> /dev/null || (echo "Error: curl command not installed. Please install it !!"; exit 1)

#   mkdir -p ${cliPath}
#   if [ ! -f ${cliDataFile} ]; then
#     echo "${dataEmptyFile}" > ${cliDataFile}
#   fi
#   source ${cliDataFile}

#   mkdir -p ${cliDownloadPath}
# }

check_status() {
  msStudioInstalled=false
  if [ -n "${msStudioInstalledVersion}" ] && [ -x "${msStudioInstalledPath}/${msStudioInstalledAppImageFile}"  ]; then
    msStudioInstalled=true
  fi

  msSoundsPackageInstalled=false
  if dpkg -s "${msSoundsPackageName}" &> /dev/null; then
    msSoundsPackageInstalled=true
  fi
}

# set_data_file_value() {
#   export propKey="$1"
#   export propValue="$2"
#   awk -F= '
#   { val= $0; sub("^[^=]+=", "", val) }
#   $1 == ENVIRON["propKey"] { val = ENVIRON["propValue"] }
#   { print $1 "=" val }
#   ' ${cliDataFile} > data.props.tmp && mv data.props.tmp ${cliDataFile}
# }

download_msStudioRelease() {
  echo "1. Getting MuseScore Studio last release"
  curl -s ${msStudioReleaseURL} >  ${cliPath}/${msStudioReleaseDataFile}
  msStudioReleaseVersion=$(cat ${cliPath}/${msStudioReleaseDataFile} | jq -r '.tag_name')
  echo "- Release version: ${msStudioReleaseVersion}"
  msStudioReleaseAppImageFile=$(cat ${cliPath}/${msStudioReleaseDataFile} | jq -r '.assets[0].name')
  echo "- Release AppImage file: ${msStudioReleaseAppImageFile}"
  msStudioReleaseDownloadURL="${msStudioReleaseDownloadURL}/${msStudioReleaseVersion}/${msStudioReleaseAppImageFile}"
  echo "- Release download URL: ${msStudioReleaseDownloadURL}"

  echo "2. Download MuseScore Studio release install file"
  curl -L -o ${cliDownloadPath}/${msStudioReleaseAppImageFile} --progress-bar ${msStudioReleaseDownloadURL}
  chmod u+x ${cliDownloadPath}/${msStudioReleaseAppImageFile}
}

download_msSoundsDebRelease() {
  echo "1. Getting MuseSounds Manager last deb package"
  msSoundsDebDownloadURL="${msSoundsReleaseURL}/${msSoundsDebFile}"
  echo "- Release download URL: ${msSoundsDebDownloadURL}"

  echo "2. Download MuseSounds Manager deb package"
  curl -L -o ${cliDownloadPath}/${msSoundsDebFile} --progress-bar ${msSoundsReleaseURL}/${msSoundsDebFile}
}

# Commands --------------------------------------------------------------------
# cmd_info() {
#   echo -e "\n> MuseScore Studio and related components info"
#   echo "info";
# }

cmd_msStudio_install() {
  echo -e "\n> MuseScore Studio:Install"

  check_status
  if [ "${msStudioInstalled}" == "true" ]; then
    echo "MuseScore Studio already installed. Please execute the 'update' command instead."
    exit 1
  fi

  echo "- Install the MuseScore Studio release"
  download_msStudioRelease
  bash -c "${cliDownloadPath}/${msStudioReleaseAppImageFile} install ${appImageInstallPath}"

  echo -e "\n\xE2\x9C\x94 MuseScore Studio installed successfully"

  set_data_file_value "msStudioInstalledVersion" "${msStudioReleaseVersion}"
  set_data_file_value "msStudioInstalledAppImageFile" "${msStudioReleaseAppImageFile}"
  set_data_file_value "msStudioInstalledPath" "${appImageInstallPath}/bin"
  set_data_file_value "msStudioInstalledDate" $(date -Is)
}

cmd_msSoundsManager_install() {
  echo -e "\n> MuseSounds Manager:Install"

  check_status
  if [ "${msSoundsPackageInstalled}" == "true" ]; then
    echo "MuseSounds Manager package already installed. Skiping install."
  else
    echo "- Install MuseSounds Manager deb package (sudo)"
    download_msSoundsDebRelease
    sudo dpkg -i ${cliDownloadPath}/${msSoundsDebFile}

    echo -e "\n\xE2\x9C\x94 MuseSounds Manager lib package installed successfully"

    rm -rf ${cliDownloadPath}/${msSoundsDebFile}
  fi
}

cmd_msStudio_update() {
  echo -e "\n> MuseScore Studio:Install"

  check_status
  if [ "${msStudioInstalled}" == "false" ]; then
    echo "MuseScore Studio not installed, so cannot update it. Please execute the 'install' command instead."
    exit 1
  fi

  echo "- Update the MuseScore Studio release"
  bash -c "${msStudioInstalledPath}/${msStudioInstalledAppImageFile} update ${appImageInstallPath}"

  echo -e "\n\xE2\x9C\x94 MuseScore Studio updated successfully"
}

cmd_msStudio_remove() {
  echo -e "\n> MuseScore Studio:Remove"

  check_status
  if [ "${msStudioInstalled}" == "false" ]; then
    echo "MuseScore Studio not installed, so cannot remove it."
    exit 1
  fi

  echo "- Remove the MuseScore Studio release"
  bash -c "yes | ${msStudioInstalledPath}/${msStudioInstalledAppImageFile} remove ${appImageInstallPath}"

  echo -e "\n\xE2\x9C\x94 MuseScore Studio removed successfully"

  set_data_file_value "msStudioInstalledVersion" ""
  set_data_file_value "msStudioInstalledAppImageFile" ""
  set_data_file_value "msStudioInstalledPath" ""
  set_data_file_value "msStudioInstalledDate" ""
}

cmd_msSoundsManager_remove() {
  echo -e "\n> MuseSounds Manager:Remove"

  check_status
  if [ "${msSoundsPackageInstalled}" == "false" ]; then
    echo "MuseSounds Manager package not installed. Skiping removal."
  else
    echo "- Remove MuseSounds Manager deb package (sudo)"
    sudo dpkg -P ${msSoundsPackageName}

    echo -e "\n\xE2\x9C\x94 MuseSounds Manager lib package removed successfully"
  fi
}

# Main ------------------------------------------------------------------------
echo "MuseScore Studio installer: Utility CLI to install, update or remove MuseScore Studio and related components."
cli_init
args=("$@")
case "${args[0]}" in
  help)
    echo "${helpInfo}"
    ;;
  version)
    echo "version: ${cliVersion}"
    ;;
  info)
    cmd_info
    ;;
  install)
    cmd_msStudio_install # MuseScore Studio
    cmd_msSoundsManager_install # MuseSounds Manager
    ;;
  update)
    cmd_msStudio_update
    ;;
  remove)
    cmd_msSoundsManager_remove
    cmd_msStudio_remove
    ;;
  *)
    echo "${helpInfo}"
    exit 1
esac
