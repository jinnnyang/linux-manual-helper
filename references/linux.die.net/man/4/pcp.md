---
title: pcp.env(4) - Linux man page
source: "https://linux.die.net/man/4/pcp.env"
---

# pcp.env(4) - Linux man page

## Name

**pcp.env** - script to set Performance Co-Pilot run-time environment variables

## Synopsis

*/etc/pcp.env*

## Description

The *pcp.env* script is sourced by assorted Performance Co-Pilot (PCP) scripts and utilities to define the PCP operating environment variables. The conjugate for executable programs using the PCP libraries is the **__pmGetConfig** (3) function.

Typical usage of *pcp.env* in a script is as follows :

: 
  #! /bin/sh
  
  # source the PCP environment variables . /etc/pcp.env rest of script ...

The full syntax and semantics of the *pcp.conf* file and the *__pmGetConfig* function are described in their respective reference pages.

## Environment

The **PCP_CONF** environment variable specifies an alternative path to the *pcp.conf* file.

## See Also

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **__pmGetConfig** (3) and **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## Referenced By

**[chkhelp](https://linux.die.net/man/1/chkhelp)** (1), **[dbpmda](https://linux.die.net/man/1/dbpmda)** (1), **[genpmda](https://linux.die.net/man/1/genpmda)** (1), **[mkaf](https://linux.die.net/man/1/mkaf)** (1), **[mmv](https://linux.die.net/man/4/mmv)** (4), **[newhelp](https://linux.die.net/man/1/newhelp)** (1), **[pcp](https://linux.die.net/man/1/pcp)** (1), **[pmafm](https://linux.die.net/man/1/pmafm)** (1), **[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pmcd_wait](https://linux.die.net/man/1/pmcd_wait)** (1), **[pmchart](https://linux.die.net/man/1/pmchart)** (1), **[pmclient](https://linux.die.net/man/1/pmclient)** (1), **[pmconfig](https://linux.die.net/man/1/pmconfig)** (1), **[pmcpp](https://linux.die.net/man/1/pmcpp)** (1), **[pmdacisco](https://linux.die.net/man/1/pmdacisco)** (1), **[pmdamailq](https://linux.die.net/man/1/pmdamailq)** (1), **[pmdasample](https://linux.die.net/man/1/pmdasample)** (1), **[pmdasimple](https://linux.die.net/man/1/pmdasimple)** (1), **[pmdate](https://linux.die.net/man/1/pmdate)** (1), **[pmdbg](https://linux.die.net/man/1/pmdbg)** (1), **[pmdumplog](https://linux.die.net/man/1/pmdumplog)** (1), **[pmerr](https://linux.die.net/man/1/pmerr)** (1), **[pmevent](https://linux.die.net/man/1/pmevent)** (1), **[pmgenmap](https://linux.die.net/man/1/pmgenmap)** (1), **[pmgetarchiveend](https://linux.die.net/man/3/pmgetarchiveend)** (3), **[pmgetarchivelabel](https://linux.die.net/man/3/pmgetarchivelabel)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmgetcontexthostname](https://linux.die.net/man/3/pmgetcontexthostname)** (3), **[pmgetindom](https://linux.die.net/man/3/pmgetindom)** (3), **[pmgetindomarchive](https://linux.die.net/man/3/pmgetindomarchive)** (3), **[pmgetpmnslocation](https://linux.die.net/man/3/pmgetpmnslocation)** (3), **[pmhostname](https://linux.die.net/man/1/pmhostname)** (1), **[pmidstr](https://linux.die.net/man/3/pmidstr)** (3), **[pmie](https://linux.die.net/man/1/pmie)** (1), **[pmiestatus](https://linux.die.net/man/1/pmiestatus)** (1), **[pmindomstr](https://linux.die.net/man/3/pmindomstr)** (3), **[pminfo](https://linux.die.net/man/1/pminfo)** (1), **[pmlc](https://linux.die.net/man/1/pmlc)** (1), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3), **[pmlogcheck](https://linux.die.net/man/1/pmlogcheck)** (1), **[pmlogconf](https://linux.die.net/man/1/pmlogconf)** (1), **[pmlogextract](https://linux.die.net/man/1/pmlogextract)** (1), **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1), **[pmloglabel](https://linux.die.net/man/1/pmloglabel)** (1), **[pmlogreduce](https://linux.die.net/man/1/pmlogreduce)** (1), **[pmlogrewrite](https://linux.die.net/man/1/pmlogrewrite)** (1), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3), **[pmlookupindomarchive](https://linux.die.net/man/3/pmlookupindomarchive)** (3), **[pmlookupindomtext](https://linux.die.net/man/3/pmlookupindomtext)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmlookuptext](https://linux.die.net/man/3/pmlookuptext)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pmnameindom](https://linux.die.net/man/3/pmnameindom)** (3), **[pmnameindomarchive](https://linux.die.net/man/3/pmnameindomarchive)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmnewlog](https://linux.die.net/man/1/pmnewlog)** (1), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmns](https://linux.die.net/man/4/pmns)** (4), **[pmnsadd](https://linux.die.net/man/1/pmnsadd)** (1), **[pmnscomp](https://linux.die.net/man/1/pmnscomp)** (1), **[pmnsdel](https://linux.die.net/man/1/pmnsdel)** (1), **[pmnsmerge](https://linux.die.net/man/1/pmnsmerge)** (1), **[pmpost](https://linux.die.net/man/1/pmpost)** (1), **[pmprobe](https://linux.die.net/man/1/pmprobe)** (1), **[pmproxy](https://linux.die.net/man/1/pmproxy)** (1), **[pmsignal](https://linux.die.net/man/1/pmsignal)** (1), **[pmstat](https://linux.die.net/man/1/pmstat)** (1), **[pmval](https://linux.die.net/man/1/pmval)** (1)