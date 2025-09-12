# Env & Vars --------------------------------------------------------
SHELL := /bin/bash
PYTHON_VERSION = 3.12.3

# Tasks -------------------------------------------------------------
.PHONY: tests dist

## # Help task ------------------------------------------------------
##

## help		Print project tasks help
help: Makefile
	@echo -e "mstools CLI project tasks:\n" && \
		sed -n 's/^##/	/p' $< && \
		echo -e "";

##
## # Global tasks ---------------------------------------------------
##

## init		Init the local environment
init:
	@echo -e "> Init";
	@echo -e "\n- Init python venv:" && \
		sudo apt install python3-pip python3-venv --yes && \
		virtualenv --python=python$(PYTHON_VERSION) py-env && \
		source py-env/bin/activate && \
		echo -e "-- python version: $$(python --version)";
	@echo -e "\n- Install python libs & pre-commit:" && \
		source py-env/bin/activate && \
		pip install -r requirements.txt && \
		echo -e "-- pre-commit version: $$(pre-commit --version)";

## lint		Execute CI/lint tasks
lint:
	@echo -e "> Execute lint";
	@source py-env/bin/activate && \
		pre-commit run --all-files;

## tests 		Execute CI/test tasks
tests:
	@echo -e "> Execute tests";
	@source py-env/bin/activate && \
    		coverage run --source=./mstools_cli -m pytest tests/. && \
    		coverage report;

## docs           Start the pydoc docs server
docs:
	@echo -e "> Start docs server";
	@source py-env/bin/activate && \
		python -m pydoc -p 8080 -b mstools_cli;

## cli		Run the CLI, using 'args' param to set the parameters.
##		  Example: $ make cli args="--version"
cli:
	@echo -e "> Run the CLI";
	@source py-env/bin/activate && \
    		python -m mstools_cli $(args);

##
## # Release tasks --------------------------------------------------
##

## release 		Create a new release
release:
	@echo -e "> Make the dist binary";
	@rm -rf build dist && \
		source py-env/bin/activate && \
    		echo -e "\n- Make binary:" && \
		pyinstaller --noconsole --onefile mstools_cli/__main__.py && \
    		mv dist/__main__ dist/mstools && \
    		echo -e "\n- List generated mstools CLI:" && \
    		ls -lah dist && \
    		echo -e "\n- Get mstools CLI version:" && \
    		dist/mstools --version;

