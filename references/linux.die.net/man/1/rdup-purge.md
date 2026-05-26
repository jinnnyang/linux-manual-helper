---
title: "rdup-purge(1): delete old directories - Linux man page"
source: "https://linux.die.net/man/1/rdup-purge"
---

# rdup-purge(1) - Linux man page

## Name

RDUP-PURGE - rdup-purge - delete old directories

## Synopsis

rdup-purge [OPTIONS] DIRECTORY

## Description

rdup-purge deletes old backup directories. It does this in a logorithmic way (idea taken from simple-backup). It will delete in the following way:

- the last 30 days - keep everything
- last 100 days, keep a backup every 7 days, delete the rest
- last 1000 days, keep a backup every 100 days, delete the rest
- more than a 1000 days - delete everything.

## Options

-n

Do a dry run, don't delete anything from the filesystem.

-h

Short help message.

-V

Show the version.

## See Also

***[rdup](https://linux.die.net/man/1/rdup)** (1)* and ***[rm](https://linux.die.net/man/1/rm)** (1)* .

## Author

Miek Gieben <[miek@miek.nl](mailto:miek@miek.nl)>

## Copyright

GPL