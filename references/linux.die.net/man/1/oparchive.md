---
title: oparchive(1) - Linux man page
source: "https://linux.die.net/man/1/oparchive"
---

# oparchive(1) - Linux man page

## Name

oparchive - produce archive of oprofile data for offline analysis

## Synopsis

**oparchive** [ *options* ] [profile specification] **-o** [directory]

## Description

**oparchive** generates a directory populated with executable, debug, and oprofile sample files. This directory can be move to another machine via tar and analyzed without further use of the data collection machine. See **[oprofile](https://linux.die.net/man/1/oprofile)** (1) for how to write profile specifications.

## Options

**--help / -? / --usage**

: Show help message.

**--version / -v**
: Show version.

**--verbose / -V [options]**
: Give verbose debugging output.

**--session-dir=** *dir_path*
: Use sample database out of directory dir_path instead of the default location (/var/lib/oprofile).

**--image-path / -p [paths]**
: Comma-separated list of additional paths to search for binaries. This is needed to find modules in kernels 2.6 and upwards.

**--root / -R [path]**
: A path to a filesystem to search for additional binaries.

**--output-directory / -o [directory]**
: Output to the given directory. There is no default. This must be specified.

**--exclude-dependent / -x**
: Do not include application-specific images for libraries, kernel modules and the kernel. This option only makes sense if the profile session used --separate.

**--list-files / -l**
: Only list the files that would be archived, don't copy them.

## Environment

No special environment variables are recognised by oparchive.

## Files

*/var/lib/oprofile/samples/*

: The location of the generated sample files.

## Version

This man page is current for oprofile-0.9.7.

## See Also

**/usr/share/doc/oprofile-0.9.7/, **[oprofile](https://linux.die.net/man/1/oprofile)** (1)**