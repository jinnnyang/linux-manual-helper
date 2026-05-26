---
title: wineboot(1) - Linux man page
source: "https://linux.die.net/man/1/wineboot"
---

# wineboot(1) - Linux man page

## Name

wineboot - perform Wine initialization, startup, and shutdown tasks

## Synopsis

**wineboot** *[OPTION]*

## Description

**wineboot** performs the initial creation and setup of a WINEPREFIX for ***[wine](https://linux.die.net/man/1/wine)** (1)* . It can also perform a simulated reboot or shutdown to any applications running within the WINEPREFIX.

## See Also

*****[wine](https://linux.die.net/man/1/wine)** (1)***

## Options

-h, --help
: Display help message.

-e, --end-session
: End the current session cleanly.

-f, --force
: Force exit for processes that don't exit cleanly

-i, --init
: Initialize the WINEPREFIX.

-k,
: Kill running processes without any cleanup.

-r, --restart
: Restart only, don't do normal startup operations.

-s, --shutdown
: Shutdown only, don't reboot.

-u, --update
: Update the WINEPREFIX.

## See Also

*****[wine](https://linux.die.net/man/1/wine)** (1)***