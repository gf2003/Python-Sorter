#!/usr/bin/env python3
# This program looks for extensions the user enters and then sorts them into extension named folders
# Also makes the directory if doesnt exists

import shutil
from pathlib import *

def sorter(target):
	folder = Path.home()
	target = folder / target

	extension =  input("Enter name of the extension: ").strip().lower()
	
	if not extension.startswith("."):
		extension = "." + extension
	
	for file in target.iterdir():
		if file.is_file():
			if file.suffix.lower() == extension:
				destination = target/ extension.lstrip(".")
				destination.mkdir(exist_ok=True)
			if not (destination / file.name).exists():
				shutil.move(file, destination / file.name)

	return (target)

Folder = input("Enter name of the Folder: ")
sorter(Folder)
