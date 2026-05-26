---
title: seivots-summary(1) - Linux man page
source: "https://linux.die.net/man/1/seivots-summary"
---

# seivots-summary(1) - Linux man page

## Name

seivots-summary - summarize seivot output files

## Synopsis

**seivots-summary** [ **--config** = *FILE* ] [ **--dump-config** ] [ **--dump-memory-profile** = *METHOD* ] [ **--dump-setting-names** ] [ **--generate-manpage** = *TEMPLATE* ] [ **-h** ] [ **--help** ] [ **--list-config-files** ] [ **--log** = *FILE* ] [ **--log-keep** = *N* ] [ **--log-level** = *LEVEL* ] [ **--log-max** = *SIZE* ] [ **--log-mode** = *MODE* ] [ **--memory-dump-interval** = *SECONDS* ] [ **--no-default-configs** ] [ **--output** = *FILE* ] [ **--version** ] [ *FILE* ]...

## Description

**seivots-summary** reads some benchmark result files created by **[summain](https://linux.die.net/man/1/summain)** (1), and produces summaries of them in tabular form, making it easy to compare results from different benchmark runs.

## Options

**--config** = *FILE*

: add FILE to config files

**--dump-config**
: write out the entire current configuration

**--dump-memory-profile** = *METHOD*
: make memory profiling dumps using METHOD, which is one of: none, simple, meliae, or heapy (default: simple)

**--dump-setting-names**
: write out all names of settings and quit

**--generate-manpage** = *TEMPLATE*
: fill in manual page TEMPLATE

**-h** , **--help**
: show this help message and exit

**--list-config-files**
: list all possible config files

**--log** = *FILE*
: write log entries to FILE (default is to not write log files at all); use "syslog" to log to system log, or "none" to disable logging

**--log-keep** = *N*
: keep last N logs (10)

**--log-level** = *LEVEL*
: log at LEVEL, one of debug, info, warning, error, critical, fatal (default: debug)

**--log-max** = *SIZE*
: rotate logs larger than SIZE, zero for never (default: 0)

**--log-mode** = *MODE*
: set permissions of new log files to MODE (octal; default 0600)

**--memory-dump-interval** = *SECONDS*
: make memory profiling dumps at least SECONDS apart

**--no-default-configs**
: clear list of configuration files to read

**--output** = *FILE*
: write output to FILE, instead of standard output

**--version**
: show program's version number and exit

## Example

To summarize all benchmark files:

: seivots-summary $HOME/obnam/benchmarks/*/*.seivot | less -S

## See Also

**[seivot](https://linux.die.net/man/1/seivot)** (1), **[obnam](https://linux.die.net/man/1/obnam)** (1).

## Referenced By

**[obnam-benchmark](https://linux.die.net/man/1/obnam-benchmark)** (1)