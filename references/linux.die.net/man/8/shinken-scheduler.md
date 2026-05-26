---
title: "shinken-scheduler(8): Shinken scheduler daemon - Linux man page"
source: "https://linux.die.net/man/8/shinken-scheduler"
---

# shinken-scheduler(8) - Linux man page

## Name

shinken-scheduler - Shinken scheduler daemon

## Synopsis

shinken-scheduler [-dr] [-c I]CONFIGFILE]] [[em]debugfile I]DEBUGFILE]]

## Description

Shinken scheduler daemon

The shinken-scheduler manages the dispatching of checks and actions sent to shinken-reactionner and shinken-poller based on configuration sent to it by shinken-arbiter.

## Options

**--version**
: Show version number and exit

**-c I]CONFIGFILE], --config I]CONFIGFILE]**
: Config file

**-d, --daemon**
: Run in daemon mode.

**-r, --replace**
: Replace previous running scheduler.

**-h, --help**
: Print detailed help screen.

**--debugfile I]DEBUGFILE]**
: Enable debug logging to I]DEBUGFILE]

## Authors

David Hannequin. Arthur Gautier. Michael Leinartas.