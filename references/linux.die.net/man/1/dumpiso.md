---
title: dumpiso(1) - Linux man page
source: "https://linux.die.net/man/1/dumpiso"
---

# dumpiso(1) - Linux man page

## Name

dumpiso - dump IEEE 1394 isochronous channel packets

## Synopsis

**dumpiso** [ *options* ] [ *FILE* ]

## Description

dumpiso listens on a selected range of channels and dumps all received packets into the file *FILE* or, if not given, to standard output. While dumping, the current number of received packets is written to standard error and updated with every packet.

It uses a simple file format for the dumps which is described in ***[isodump](https://linux.die.net/man/5/isodump)** (5)* . The dumped packets can be sent out again with ***[sendiso](https://linux.die.net/man/1/sendiso)** (1)* .

## Options

**-c,** --channels= *CHANNELS*
: Sets the channels to listen on. *CHANNELS* can be either a single number, in which case this is the only channel to listen on, or a range of channels in the form X-Y. Channel numbers can range from 0 to 63. You can give this option multiple times, new channels are added to the list of already set channels. Defaults to all channels.

**-p,** --port= *PORT*
: Choose port *PORT* for receiving. A port is a 1394 card or chip and represents one connected bus, therefore this is only relevant when you have multiple of these. Defaults to 0.

**-h,** --help
: Show help text and exit.

## Bugs

None known.

## See Also

*****[sendiso](https://linux.die.net/man/1/sendiso)** (1)*** **,** *****[isodump](https://linux.die.net/man/5/isodump)** (5)***

## Author

Andreas Bombe <[aeb@debian.org](mailto:aeb@debian.org)>