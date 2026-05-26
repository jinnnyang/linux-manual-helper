---
title: statgrab-make-mrtg-config(1) - Linux man page
source: "https://linux.die.net/man/1/statgrab-make-mrtg-config"
---

# statgrab-make-mrtg-config(1) - Linux man page

## Name

statgrab-make-mrtg-config - generates MRTG configuration

## Synopsis

**statgrab-make-mrtg-config** [OPTION]...

## Description

statgrab-make-mrtg-config generates MRTG configuration from statgrab output and writes it to stdout.

## Options

The following options are supported.

**--no-header**
: Don't print MRTG global options; useful if you want to include the output of this script in another MRTG config file

**--workdir** *PATH*
: Use PATH for MRTG's WorkDir option

**--statgrab** *PATH*
: Specify location of statgrab binary (default "statgrab")

**--help**
: Display help and exit

## See Also

***[statgrab](https://linux.die.net/man/1/statgrab)** (1) **[statgrab-make-mrtg-index](https://linux.die.net/man/1/statgrab-make-mrtg-index)** (1)*

## Authors

This man page was derived from the man page written by Bartosz Fenski for the Debian GNU/Linux distribution.

## Website

[http://www.i-scream.org/libstatgrab/](http://www.i-scream.org/libstatgrab/)