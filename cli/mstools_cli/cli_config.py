"""CLIConfig class with the CLI configuration implementation."""

# Imports
import datetime

# CLIConfig main class
class CLIConfig():

    # Internal classes
    class MSStudio():

        def __init__(self):
            self.version = None
            self.path = None 
            self.app_image_file = None

        def __str__(self):
            return f"{{\"version\": \"{self.version}\", \"path\": \"{self.path}\", \"appImageFile\": \"{self.app_image_file}\"}}"


    class MSSoundsManager():

        def __init__(self):
            self.version = None

        def __str__(self):
            return f"{{\"version\": \"{self.version}\"}}"

    # Main class
    def __init__(self, version:str, cli_home_path:str, download_path:str, last_update:datetime = datetime.datetime.now()):
        self.version = version
        self.home_path = cli_home_path
        self.download_path = f"{cli_home_path}/{download_path}"
        self.last_update = last_update
        self.ms_studio = self.MSStudio()
        self.ms_sounds_manager = self.MSSoundsManager()

    def __str__(self):
        return f"{{\"version\": \"{self.version}\", \"homePath\": \"{self.home_path}\", \"downloadPath\": \"{self.download_path}\", \"lastUpdate\": \"{self.last_update}\", \"msStudio\": {self.ms_studio}, \"msSoundsManager\": {self.ms_sounds_manager}}}"

    def to_yaml(self):
        return f"{{\"version\": \"{self.version}\", \"homePath\": \"{self.home_path}\", \"downloadPath\": \"{self.download_path}\", \"lastUpdate\": \"{self.last_update}\", \"msStudio\": {self.ms_studio}, \"msSoundsManager\": {self.ms_sounds_manager}}}"