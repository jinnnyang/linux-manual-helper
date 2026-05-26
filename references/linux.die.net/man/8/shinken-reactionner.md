---
title: shinken-reactionner(8) - Linux man page
source: "https://linux.die.net/man/8/shinken-reactionner"
---

# shinken-reactionner(8) - Linux man page

## Name

shinken-reactionner - Shinken reactionner daemon

## Synopsis

shinken-reactionner [-dr] [-c I]CONFIGFILE]] [[em]debugfile I]DEBUGFILE]]

## Description

Shinken reactionner daemon

The shinken-reactionner is similar to shinken-poller but handles actions such as notifications and event-handlers from the schedulers rather than checks.

## Options

**--version**
: Show version number and exit

**-c I]CONFIGFILE], --config I]CONFIGFILE]**
: Config file

**-d, --daemon**
: Run in daemon mode

**-r, --replace**
: Replace previous running reactionner

**-h, --help**
: Print detailed help screen

**--debugfile I]DEBUGFILE]**
: Enable debug logging to I]DEBUGFILE]

## Authors

David Hannequin. Arthur Gautier. Michael Leinartas.