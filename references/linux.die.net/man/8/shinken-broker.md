---
title: "shinken-broker(8): Shinken broker daemon - Linux man page"
source: "https://linux.die.net/man/8/shinken-broker"
---

# shinken-broker(8) - Linux man page

## Name

shinken-broker - Shinken broker daemon

## Synopsis

shinken-broker [-dr] [-c I]CONFIGFILE]] [[em]debugfile I]DEBUGFILE]]

## Description

Shinken broker daemon.

The shinken-broker's role is to export and manage data from schedulers (such as status). The management itself is done by modules.

The following management modules are included: * export into an NDO (Nagios Data Out) database (MySQL or Oracle backend) * export to MERLIN (Module for Effortless Redundancy and Loadbalancing In Nagios) database (MySQL backend) * service-perfdata export * export to CouchDB

Multiple modules can be enabled simultaneously

## Options

**--version**
: Show version number and exit

**-c I]CONFIGFILE], --config I]CONFIGFILE]**
: Config file

**-d, --daemon**
: Run in daemon mode

**-r, --replace**
: Replace previously running broker

**-h, --help**
: Print detailed help screen

**--debugfile I]DEBUGFILE]**
: Enable debug logging to I]DEBUGFILE]

## Authors

David Hannequin. Arthur Gautier. Michael Leinartas.