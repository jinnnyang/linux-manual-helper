---
title: iostat2pcp(1) - Linux man page
source: "https://linux.die.net/man/1/iostat2pcp"
---

# iostat2pcp(1) - Linux man page

## Name

iostat2pcp - Import iostat data and create a PCP archive

## Synopsis

**iostat2pcp** [ **-v** ] [ **-S** *start* ] [ **-t** *interval* ] [ **-Z** *timezone* ] *infile outfile*

## Description

**iostat2pcp** reads a text file created with **[iostat](https://linux.die.net/man/1/iostat)** (1) ( *infile* ) and translates this into a Performance Co-Pilot ( PCP ) archive with the basename *outfile* . If *infile* is "-" then *iostat2pcp* reads for standard input, allowing easy preprocessing of the **[iostat](https://linux.die.net/man/1/iostat)** (1) output with **[sed](https://linux.die.net/man/1/sed)** (1) or similar.

The resultant PCP achive may be used with all the PCP client tools to graph subsets of the data using **[pmchart](https://linux.die.net/man/1/pmchart)** (1), perform data reduction and reporting, filter with the PCP inference engine **[pmie](https://linux.die.net/man/1/pmie)** (1), etc.

A series of physical files will be created with the prefix *outfile* . These are *outfile* **.0** (the performance data), *outfile* **.meta** (the metadata that describes the performance data) and *outfile* **.index** (a temporal index to improve efficiency of replay operations for the archive). If any of these files exists already, then **iostat2pcp** will **not** overwrite them and will exit with an error message.

The first output sample from **[iostat](https://linux.die.net/man/1/iostat)** (1) contains a statistical summary since boot time and is ignored by *iostat2pcp* , so the first real data set is the second one in the **[iostat](https://linux.die.net/man/1/iostat)** (1) output.

The best results are obtained when **[iostat](https://linux.die.net/man/1/iostat)** (1) was run with its own **-t** flag, so each output sample is prefixed with a timestamp. Even better is **-t** with $ **S_TIME_FORMAT=ISO** set in environment when **[iostat](https://linux.die.net/man/1/iostat)** (1) is run, in which case the timestamp includes the timezone.

If there are no timestamps in the input stream, *iostat2pcp* will try and deduce the sample interval if basic Disk data ( **-d** option for **[iostat](https://linux.die.net/man/1/iostat)** (1)) is found. If this fails, then the **-t** option may be used to specify the sample *interval* in seconds. This option is ignored if timestamps are found in the input stream.

The **-S** option may be used to specify as start time for the first real sample in *infile* , where *start* must have the format HH:MM:SS . This option is ignored if timestamps are found in the input stream.

The **-Z** option may be used to specify a timezone. It must have the format +HHMM (for hours and minutes East of UTC ) or -HHMM (for hours and minutes West of UTC ). Note in particular that **neither** the **zoneinfo** (aka Olson) format, e.g. Europe/Paris, nor the Posix **TZ** format, e.g. EST+5 is allowed for the **-Z** option. This option is ignored if ISO timestamps are found in the input stream. If the timezone is not specified and cannot be deduced, it defaults to " UTC ".

Some additional diagnostic output is generated with the **-v** option.

**iostat2pcp** is a Perl script that uses the PCP::LogImport Perl wrapper around the PCP *libpcp_import* library, and as such could be used as an example to develop new tools to import other types of performance data and create PCP archives.

## Caveat

**iostat2pcp** requires *infile* to have been created by the version of **[iostat](https://linux.die.net/man/1/iostat)** (1) from <[http://freshmeat.net/projects/sysstat](http://freshmeat.net/projects/sysstat)>.

**iostat2pcp** handles the **-c** ( CPU ), **-d** (Disk), **-x** (eXtended Disk) and **-p** (Partition) report formats (including their **-k** , **-m** , **-z** and **ALL** variants), but does not accommodate the **-n** (Network Filesystem) report format from **[iostat](https://linux.die.net/man/1/iostat)** (1); this is a demand-driven limitation rather than a technical limitation.

## See Also

**Date::Format** (3pm), **Date::Parse** (3pm), **[iostat](https://linux.die.net/man/1/iostat)** (1), **LOGIMPORT** (3), **PCP::LogImport** (3pm), **[pmchart](https://linux.die.net/man/1/pmchart)** (1), **[pmie](https://linux.die.net/man/1/pmie)** (1), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1) and **[sed](https://linux.die.net/man/1/sed)** (1).