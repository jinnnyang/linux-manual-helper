---
title: mksimnodedir(1) - Linux man page
source: "https://linux.die.net/man/1/mksimnodedir"
---

# mksimnodedir(1) - Linux man page

## Name

**mkSimNodeDir** - Create a /proc like files for a simulated node

## Synopsys

mkSimNodeDir -n node-name [-g sim-guids-file]

## Description

This utility build the /proc like file tree for the given node based on the guids dump file produced by the simulator.

## Arguments

-n node-name

: The node name to create the files for.

-g sim-guids-file
: Dump file to use. default is ./ibmgtsim.guids.txt

## Limitations

Only HCAs are supported.

Single HCA per guid.

## Author

Eitan Zahavi, Mellanox Technologies LTD , [eitan@mellanox.co.il](mailto:eitan@mellanox.co.il)