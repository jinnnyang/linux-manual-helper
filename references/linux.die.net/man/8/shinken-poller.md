---
title: "shinken-poller(8): Shinken poller daemon - Linux man page"
source: "https://linux.die.net/man/8/shinken-poller"
---

# shinken-poller(8) - Linux man page

## Name

shinken-poller - Shinken poller daemon

## Synopsis

shinken-poller [-dr] [-c I]CONFIGFILE]] [[em]debugfile I]DEBUGFILE]]

## Description

The shinken-poller daemon is in charge of launching plugins as requested by schedulers. When the check is finished it returns the result to the schedulers.

## Options

**--version**
: Show version number and exit

**-c I]CONFIGFILE], --config I]CONFIGFILE]**
: Config file

**-d, --daemon**
: Run in daemon mode.

**-r, --replace**
: Replace previous running poller.

**-h, --help**
: Print detailed help screen.

**--debugfile I]DEBUGFILE]**
: Enable debug logging to I]DEBUGFILE]

## Authors

Arthur Gautier. David Hannequin Michael Leinartas.