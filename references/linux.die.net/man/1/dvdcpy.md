---
title: "dvdcpy(1): copy selected data from dvd - Linux man page"
source: "https://linux.die.net/man/1/dvdcpy"
---

# dvdcpy(1) - Linux man page

## Name

dvdcpy - copy selected data from dvd

## Synopsis

dvdcpy [-hm] [-o output] [-t title] device

## Description

**dvdcpy** copies the selected titles and/or menu structure of a DVD inserted into *device* . The DVD does not have to be mounted. The options are as follows:

**-h, --help**
: Display usage and quit.

**-m, --menu**
: Selects menu structure for copy.

**-o, --output** *output*
: Saves result into directory *output* . If not specified, default name is backup. The directory is created as needed.

**-t, --title** *title*
: Selects title number *title* for copy.

## Authors

Manual page by Marc Espie, Olivier Rolland