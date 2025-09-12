# MuseScore tools: CLI

MuseScore Tools CLI to manage MuseScore Studio and MuseSounds Manager installs in Linux.

## Install & usage

### Requirements

TODO

### Install 'mstools' CLI

TODO

### CLI usage and flags

TODO

## Develop

### Resources

- https://realpython.com/python-typer-cli/
- https://typer.tiangolo.com/
- https://pyinstaller.org/en/stable/

### Project tasks

All the develop tasks are defined in a Makefile.

1. Execute the help task to get the help for all the defined tasks:

```bash
$ make help
mstools CLI project tasks:

	 # Help task ------------------------------------------------------
	
	 help		Print project tasks help
	
	 # Global tasks ---------------------------------------------------
	
	 init		Init the local environment
	 lint		Execute CI/lint tasks
	 tests 		Execute CI/test tasks
	 docs       Start the pydoc docs server
	 cli		Run the CLI, using 'args' param to set the parameters.
			        Example: $ make cli args="--version"
	
	 # Release tasks --------------------------------------------------
	
	 release 	Create a new release
```

2. Execute the 'init' task to init the Local environment.
3. Execute the 'lint', 'tests', and 'docs' tasks to execute the CI/CD tasks, and the 'release' task to create a fresh new release.
4. To test the mstools CLI you can execute the 'cli' task:

```bash
$ make cli args='--version'
> Run the CLI
mstools ver. 0.0.1
```
