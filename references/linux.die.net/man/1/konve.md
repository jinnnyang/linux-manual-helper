---
title: konve(1) - Linux man page
source: "https://linux.die.net/man/1/konve"
---

# konve(1) - Linux man page

## Name

konve - utility for conversion of CCD frames to the FITS format

## Synopsis

**konve [ *options* ] *input-files* ...**

## Description

The **konve** command converts CCD frames from the format used by camera controling software to FITS format. The correction of time of observation or image flipping can be applied also.

The program can be run in several modes, the mode is selected by command-line parameters. Besides the usual conversion mode, it allows printing header informations of source files in short or detailed form. You can convert header only while not copying the image. Additional informations, which shall be written to the output files can be given in parameter file.

Current version of program supports reading SBIG (ST-xx) compressed and uncompressed files and the FITS files also. Note, that you can use FITS to FITS conversion for gathering files from many locations into one directory. It will solve the file name collisions.

## Input Files

Names of input files can be specified directly on a command-line as command arguments; it is allowed to use the usual wildcard notation. In case the input files are placed outside the working directory, you have to specify the proper path relative to the current working directory.

Alternatively, you can also prepare a list of input file names in a text file, each input file on a separate line. It is not allowed to use the wildcard notation here. Use the *-i* option to instruct the program to read the file.

## Output Files

By default, output files are stored to the current working directory. Their names are derived from the command name followed by a sequential number starting by 1. Command options allows a caller to modify the default naming of output files:

The *-o* option sets the format string; it may contain a path where the files shall be stored to. Special meaning has a sequence of question marks, it is replaced by the ordinal number of a file indented by leading zeros to the same number of decimal places as the number of the question marks.

By means of the *-i* option, you can modify the initial value of a counter.

On request, the program can write a list of output files to a text file, use the *-g* option to specify a file name.

## Options

Options are used to provide extra information to customize the execution of a command. They are specified as command arguments.

Each option has a full form starting with two dashes and an optional short form starting with one dash only. Options are case-sensitive. It is allowed to merge two or more successive short options together. Some options require a value; in this case a value is taken from a subsequent argument. When a full form is used, an option and its value can also be separated by an equal sign. When a short form is used, its value can immediately follow the option.

Whenever there is a conflict between a configuration file parameter and an option of the same meaning, the option always take precedence.

***-n* , *--print-info***
: print short info about frames; don't make any output file.

***-e* , *--print-header***
: print content of the header; don't make any output file.

***-s* , *--set name=value***
: set value of configuration parameter

***-p* , *--configuration-file filepath***
: read parameters from given configuration file. See the Configuration file section for details.

***-e* , *--print-header value***
: flip image; value can be 'x', 'y' or 'xy'

***-i* , *--read-dirfile filepath***
: read list of input files from specified file; see the Files section for details.

***-g* , *--make-dirfile filepath***
: save list of output files to specified file, existing content of the file will be overwritten; see the Files section for details.

***-o* , *--output-mask mask***
: set output file mask (default= **kout????.fts** ), see the Files section for details.

***-c* , *--counter value***
: set initial counter value (default=1), see the Files section for details.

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

**flip-image = *xy***
: flip image (value can be 'x', 'y' or 'xy')

**rotate-image = *value***
: rotate image by angle in degrees (0, 90, 180 or 270)

## Examples

**konve -oout?.fts test1.st7 test2.st7 test3.st7**
: The command converts the files **test1.st7** , **test2.st7** and **test3.st7** and writes the output to the files: **out1.fts** , **out2.fts** and **out3.fts** .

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

***[cmunipack](https://linux.die.net/man/3/cmunipack)** (3)* , ***[muniwin](https://linux.die.net/man/1/muniwin)** (1)* , ***[meanbias](https://linux.die.net/man/1/meanbias)** (1)* , ***[meandark](https://linux.die.net/man/1/meandark)** (1)* , ***[autoflat](https://linux.die.net/man/1/autoflat)** (1)* , ***[biasbat](https://linux.die.net/man/1/biasbat)** (1)* , ***[darkbat](https://linux.die.net/man/1/darkbat)** (1)* , ***[flatbat](https://linux.die.net/man/1/flatbat)** (1)* , ***[timebat](https://linux.die.net/man/1/timebat)** (1)* , ***[airmass](https://linux.die.net/man/1/airmass)** (1)* , ***[helcor](https://linux.die.net/man/1/helcor)** (1)* , ***[kombine](https://linux.die.net/man/1/kombine)** (1)* , ***[muniphot](https://linux.die.net/man/1/muniphot)** (1)* , ***[munimatch](https://linux.die.net/man/1/munimatch)** (1)* , ***[munilist](https://linux.die.net/man/1/munilist)** (1)*