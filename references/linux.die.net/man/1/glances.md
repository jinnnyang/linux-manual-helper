---
title: "glances(1): CLI curses based monitoring tool - Linux man page"
source: "https://linux.die.net/man/1/glances"
---

# glances(1) - Linux man page

## Name

glances - CLI curses based monitoring tool

## Synopsis

**glances** [-bdhmnsv] [-t refresh] [-B bind] [-c server] [-p port] [-o output] [-f file]

## Description

Glances is a free (LGPL) curses-based monitoring tool which aims to present a maximum of information in a minimum of space, ideally to fit in a classical 80x24 terminal. Glances can adapt dynamicaly the displayed information depending on the terminal size.

This tool is written in Python and uses PsUtil to fetch the statistical values from key elements.

You can use the following keys to sort the processesi list:

'a' to set the automatic mode. The process list is sorted automatically

'b' to switch between bit/s or byte/s for network IO

'c' the processes list is sorted by CPU consomption

'd' Disable or enable the disk IO stats

'f' Disable or enable the file system stats

'h' Hide or show the help message

'l' Hide or show the logs

'm' the processes list is sorted by process size

'n' Disable or enable the network interfaces stats

'p' The processes list is sorted by process name

'w' Delete finished warning logs messages

'x' Delete finished warning and critical logs

'q' Exit

'1' Switch between global CPU and per core stats

The current version grab the following stats: CPU, Load, Memory, Network rate, Disk IO, file system, process number and details.

## Options

-b
: Display network rate in Byte per second

-B bind
: Bind server to the given IP or host NAME

-c server
: Connect to a Glances server (IP address or hostname)

-d
: Disable disk I/O module

-f file
: Set the output folder (HTML) or file (CSV)

-h
: Display the syntax and exit

-m
: Disable mount module

-n
: Disable network module

-o output
: Define additional output (available: HTML or CSV)

-p port
: Define the client or server TCP port (default: 61209)

-s
: Run Glances in server mode

-t sec
: Set the refresh time in seconds (default: 2)

-v
: Display the version and exit

## Examples

Refresh information every 5 seconds:
: **glances** -t 5

## Exit Status

glances returns a zero exit status if it succeeds to print/grab information.

It returns 2 if it fails to parse its options (missing arguments, invalid value, etc).

## Author

Glances is written by Nicolargo ([contact@nicolargo.com](mailto:contact@nicolargo.com)).