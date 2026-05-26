---
title: kombine(1) - Linux man page
source: "https://linux.die.net/man/1/kombine"
---

# kombine(1) - Linux man page

## Name

kombine - utility for making conbining CCD frames

## Synopsis

**kombine [ *options* ] *output-file input-files* ...**

## Description

The **kombine** command combines a set of CCD frames to a single CCD frame. The source frames should be corrected already. The source frames are shifted by the offset stored in the corresponding photometry file with offset values. The photometry files are products of the **Munimatch** utility. Then, the resulting values are computed pixel by pixel by means of the mean algorithm (sum divided by total number of frames). Pixels in those regions, which are not covered by all frames, are set to zero. Pixels, which are zero on at least one of the source frames, are set always to zero. Pixels, which are overexposed on one the source frames, are set always to maximal value (655535 ADU).

All source frames must be in FITS format and of same dimensions. Frames of the same color filter and exposition duration should be used. The output file is in FITS format too.

## Input Files

Names of input files can be specified directly on a command-line as command arguments; it is allowed to use the usual wildcard notation. In case the input files are placed outside the working directory, you have to specify the proper path relative to the current working directory.

Alternatively, you can also prepare a list of input file names in a text file, each input file on a separate line. It is not allowed to use the wildcard notation here. Use the *-i* option to instruct the program to read the file.

## Options

Options are used to provide extra information to customize the execution of a command. They are specified as command arguments.

Each option has a full form starting with two dashes and an optional short form starting with one dash only. Options are case-sensitive. It is allowed to merge two or more successive short options together. Some options require a value; in this case a value is taken from a subsequent argument. When a full form is used, an option and its value can also be separated by an equal sign. When a short form is used, its value can immediately follow the option.

Whenever there is a conflict between a configuration file parameter and an option of the same meaning, the option always take precedence.

***-s* , *--set name=value***
: set value of configuration parameter

***-i* , *--read-dirfile filepath***
: read list of input files from specified file; see the Files section for details.

***-p* , *--configuration-file filepath***
: read parameters from given configuration file. See the Configuration file section for details.

***-h* , *--help***
: print list of command-line parameters

***-q* , *--quiet***
: quiet mode; suppress all messages

***--version***
: print software version string

***--licence***
: print software licence

***--verbose***
: verbose mode; print debug messages

## Configuration File

Configuration files are used to set the input parameters to the process that is going to be executed by a command. Use the *-p* option to instruct the program to read the file before other command-line options are processed.

The configuration file consists of a set of parameters stored in a text file. Each parameter is stored on a separate line in the following form: *name* = *value* , all other lines are silently ignored. Parameter names are case-sensitive.

**bitpix = *value***
: output data format (0=Auto)

## Examples

**kombine ouptut.fts test1.fts test2.fts test3.fts**
: The command computes the combined frame from the files **test1.fts** , **test2.fts** a **test3.fts** ; the resulting frame is stored to **output.fts** .

## Exit Status

The command returns a zero exit status if it succeeds to process all specified files. Otherwise, it will stop immediately when an error occurs and a nonzero error code is returned.

## Home Page

[http://c-munipack.sourceforge.net/](http://c-munipack.sourceforge.net/)

## Bug Reports

David Motl, [dmotl@volny.cz](mailto:dmotl@volny.cz)

## Copying

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

## See Also

***[cmunipack](https://linux.die.net/man/3/cmunipack)** (3)* , ***[muniwin](https://linux.die.net/man/1/muniwin)** (1)* , ***[meanbias](https://linux.die.net/man/1/meanbias)** (1)* , ***[meandark](https://linux.die.net/man/1/meandark)** (1)* , ***[autoflat](https://linux.die.net/man/1/autoflat)** (1)* , ***[biasbat](https://linux.die.net/man/1/biasbat)** (1)* , ***[darkbat](https://linux.die.net/man/1/darkbat)** (1)* , ***[flatbat](https://linux.die.net/man/1/flatbat)** (1)* , ***[timebat](https://linux.die.net/man/1/timebat)** (1)* , ***[airmass](https://linux.die.net/man/1/airmass)** (1)* , ***[helcor](https://linux.die.net/man/1/helcor)** (1)* , ***[konve](https://linux.die.net/man/1/konve)** (1)* , ***[muniphot](https://linux.die.net/man/1/muniphot)** (1)* , ***[munimatch](https://linux.die.net/man/1/munimatch)** (1)* , ***[munilist](https://linux.die.net/man/1/munilist)** (1)*