---
title: pmap_set(8) - Linux man page
source: "https://linux.die.net/man/8/pmap_set"
---

# pmap_set(8) - Linux man page

## Name

pmap_set - set the list of registered RPC programs

## Synopsis

**pmap_set**

## Description

The **pmap_set** command can be used to restart a running portmapper or to set the list of registered RPC programs on the local host. If you want to use the program to restart the portmapper you have to redirect the output of **pmap_dump** to a file. After this you can restart the portmapper and restore the list of the registered RPC programs by feeding the output of **pmap_dump** to the **pmap_set** command.

## See Also

***[pmap_dump](https://linux.die.net/man/8/pmap_dump)** (8)* , ***[portmap](https://linux.die.net/man/8/portmap)** (8)*