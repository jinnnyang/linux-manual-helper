---
title: "ibdiagui(1): IB Diagnostic GUI - Linux man page"
source: "https://linux.die.net/man/1/ibdiagui"
---

# ibdiagui(1) - Linux man page

## Name

**ibdiagui - IB Diagnostic GUI**

## Synopsys

ibdiagui [-c <count>] [-v] [-r] [-u] [-o <out-dir>] [-t <topo-file>] [-s <sys-name>] [-i <dev-index>] [-p <port-num>] [-pm] [-pc] [-P < PM counter>=<Trash Limit>] [-lw <1x|4x|12x>] [-ls <2.5|5|10>]

## Description

```
ibdiagui is a GUI wrapper for ibdiagnet.
Its main features:
```

1. Display a graph of the discovered fabric (with optional names annotattion)
2. Hyperlink the ibdiagnet log to the graph objects
3. Show each object properties and object type specific actions on a properties pannel.

## Options

ibdiagui simply passes its options to ibdiagnet. Please see ibdiagnet man page for the complete list.

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 30:
: '=item' outside of any '=over'