#!/usr/bin/python3
import sys
import os
from asammdf import MDF

input_file = sys.argv[1]

if not os.path.isfile(input_file):
  print("Invalid File!")
  quit()


name_list = input_file.split(".")
name_list.pop()
name = ".".join(name_list)

mdf = MDF(input_file)

for group in mdf.groups:
  for channel in group.channels:
    for d in channel.display_names:
      if d:
        print(channel.name + " -> " + d)
        channel.name = d

mdf.save(name + "_INCA.mdf")
