---
title: pi-getram(1) - Linux man page
source: "https://linux.die.net/man/1/pi-getram"
---

# pi-getram(1) - Linux man page

## Name

**pi-getram** - Retrieves the RAM image from your Palm device.

## Synopsis

**pi-getram** [ **-p** < *port* >] [ *ramfile* ]

## Description

**pi-getram** is used to fetch the current RAM image from your Palm handheld for use in debugging.

## Options

**-p** , **--port** < *port* >
: 
  Use device file < *port* > to communicate with the Palm handheld. If this is not specified, will look for the *$PILOTPORT* environment variable. If both are not found or supplied, **install-expenses** will fall back to /dev/pilot.

**-h** , **--help**
: Display the help synopsis for **pi-getram** .

**-v** , **--version**
: Display version of **pi-getram** .

< *filename* >
: Write the RAM image to the file named by < *filename* >. If this is omitted, the filename will be written out as the rom version name as follows: 'pilot-$VERSION.ram', where an OS 3.5 image would be written as the filename of 'pilot-3.5.0.ram'.

## Usage

Connect to a target Palm handheld and fetch the RAM from the device.

## Bugs

**KNOWN BUGS**

**pi-getram** has no known bugs at this time.

**REPORTING BUGS**

Report bugs at [http://bugs.pilot-link.org/](http://bugs.pilot-link.org/)

## Author

**pi-getram** was originally written by Kenneth Albanowski.

## See Also

***[pi-getrom](https://linux.die.net/man/1/pi-getrom)** (1)*