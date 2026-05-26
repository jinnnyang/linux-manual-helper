---
title: crm_standby(8) - Linux man page
source: "https://linux.die.net/man/8/crm_standby"
---

# crm_standby(8) - Linux man page

## Name

Pacemaker - Part of the Pacemaker cluster resource manager

## Synopsis

**crm_standby** *crm_standby command* [ *options* ]

## Description

crm_standby - A convenience wrapper for crm_attribute

Put the name node into and out of standby. Nodes in standby mode may not host cluster resources

## Options

**--help**
: This text

**--version**
: Version information

**-V** , **--verbose**
: Increase debug output

**-q** , **--quiet**
: Print only the value on stdout

### Commands:

**-G** , **--query**
: Query the current value of the attribute/option

**-v** , **--update** = *value*
: Update the value of the attribute/option

**-D** , **--delete**
: Delete the attribute/option

### Additional Options:

**-N** , **--node** = *value*
: Set an attribute for the named node (instead of the current one).

**-l** , **--lifetime** = *value*
: Until when should the setting take affect. Valid values: reboot, forever

**-i** , **--id** = *value*
: (Advanced) The ID used to identify the attribute

## Author

Written by Andrew Beekhof