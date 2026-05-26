---
title: "ophelp(1): OProfile events - Linux man page"
source: "https://linux.die.net/man/1/ophelp"
---

# ophelp(1) - Linux man page

## Name

ophelp - list OProfile events

## Synopsis

**ophelp** [ *options* ] [event name]

## Description

By default, **ophelp** lists the available performance counter options. If you give it a symbolic event name, it will return the hardware value (e.g. "ophelp DATA_MEM_REFS").

## Options

**--cpu-type / -c**

: Show the events for the given numerical CPU type.

**--get-cpu-type / -r**
: Show the symbolic CPU name.

**--xml / -X**
: List events in XML format.

**--help / -? / --usage**
: Show help message.

**--version / -v**
: Show version.

## Environment

No special environment variables are recognised by ophelp.

## Files

*$prefix/share/oprofile/*

: Event description files used by OProfile.

*/var/lib/oprofile/samples/*
: The location of the generated sample files.

## Version

This man page is current for oprofile-0.9.7.

## See Also

**/usr/share/doc/oprofile-0.9.7/, **[oprofile](https://linux.die.net/man/1/oprofile)** (1)**