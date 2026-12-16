#!/usr/bin/env python3
# This program looks for extensions the user enters and then sorts them into extension named folders
# Also makes the directory if doesnt exists

import shutil
from pathlib import *

def sorter(target):
	folder = Path.home()
	target = folder / target
	# target folder declaration

	extension = input("Enter Extension: ").lower()	
	if not extension.startswith("."):
		extension = "." + extension # checking for extenstion name 
	# end of if declaration
	
	# Loop declaration for iterating through files
	for file in target.iterdir(): 

	#checking whether file is a file not a directory
		if file.is_file(): 
			if file.suffix.lower() == extension:
				destination = target / extension.lstrip(".")
				destination.mkdir(exist_ok=True)				
				# end of if statement (directory forming)
	
				if not (destination / file.name).exists():
					shutil.move(file, destination / file.name)
				# end of if not statement (moving file)
	return target
# end of sorter function


Folder = input("Enter name of the Folder: ")
sorter(Folder)
