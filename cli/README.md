# MuseScore tools: CLI

# Instalació del MuseScore Studio

- Versió actual: OS: Ubuntu 24.04.2 LTS, Arch.: x86_64, MuseScore Studio version (64-bit): 4.5.2-251141401, revision: github-musescore-musescore-ac9d3bc

- https://musescore.org/ca/download/musescore-x86_64.AppImage

## Bash shell instalació

```bash
$ chmod +x musescore-installer.sh
...
$ ./musescore-installer.sh
...
```

## CLI amb python

- https://pyinstaller.org/en/stable/

1. Init python virtual env:

```bash
# OS dependencies
$ sudo apt install python3
$ sudo apt install python3-pip
$ sudo apt install python3-venv

# Create python virtual env 'pyenv'
$ cd cli
$ python3 -m venv pyenv

# Activate env 'pyenv'
$ source pyenv/bin/activate
(pyenv) $ python --version
Python 3.12.3
```

2. Install dependencies:

```bash
(pyenv) $ pip install -r requirements.txt
```

3. Execute 'cli' with python:

- https://typer.tiangolo.com/
- https://typer.tiangolo.com/tutorial/arguments/
- https://realpython.com/python-typer-cli/

```bash
(pyenv) $ python mstools_cli/cli.py --help
...
(pyenv) $ python mstools_cli/cli.py --version
...
```

----

# TEMP
# @app.command()
# def hello(name: str):
#     print(f"Hello {name}")
#     print(f"{CLI_NAME} ver. {CLI_VERSION}")

# @app.command()
# def goodbye(name: str, formal: bool = False):
#     if formal:
#         print(f"Goodbye Ms. {name}. Have a good day.")
#     else:
#         print(f"Bye {name}!")



----




4. Package as binary:

- Nota: Eliminar primer directoris 'build' i 'dist' !!!.

```bash
(pyenv) $ pyinstaller --noconsole --onefile cli.py
...
(pyenv) $ mkdir -p ~/.local/bin
(pyenv) $ cp ./dist/cli ~/.local/bin/mstools
(pyenv) $ ~/.local/bin/mstools
main
```
