---
title: backintime-gnome(1) - Linux man page
source: "https://linux.die.net/man/1/backintime-gnome"
---

# backintime-gnome(1) - Linux man page

## Name

backintime-gnome - a simple backup tool for Gnome.

## Synopsis

**backintime-gnome** [ [--snapshots] path | --backup | --backup-job | --snapshots-path | --snapshots-list | --snapshots-list-path | --last-snapshot | --last-snapshot-path | --help | --version | --license ]

## Description

Back In Time is a simple backup tool for Linux. This is the Gnome version. For more information about Back In Time see backintime man page.

If you want to run it as root you need to use 'gksu'.

## Options

path
: go directly to the specified file/folder

-s, --snapshots
: show snapshots dialog for the specified path (only if there is no other dialog displayed)

-b, --backup
: take a snapshot now (if needed)

--backup-job
: take a snapshot (if needed) depending on schedule rules (used for cron jobs)

--snapshots-path
: display path where is saves the snapshots (if configured)

--snapshots-list
: display the list of snapshot IDs (if any)

--snapshots-list-path
: display the paths to snapshots (if any)

--last-snapshot
: display last snapshot ID (if any)

--last-snapshot-path
: display the path to the last snapshot (if any)

-h, --help
: display a short help

-v, --version
: show version

--license
: show license

## See Also

backintime, backintime-kde4.

Back In Time also has a website: [http://backintime.le-web.org](http://backintime.le-web.org/)

## Author

This manual page was written by BIT Team(<[bit-team@lists.launchpad.net](mailto:bit-team@lists.launchpad.net)>).