---
title: dpm-listspaces(1) - Linux man page
source: "https://linux.die.net/man/1/dpm-listspaces"
---

# dpm-listspaces(1) - Linux man page

## Name

dpm-listspaces - Display Disk Pool Manager pools and space reservations

## Synopsis

**dpm-listspaces** [ **--pools** *poolname,poolname2...* **--reservations** *token,token2...* **--children --parents --long --domain** *dpm-domain* **--basedir** *dpns-basedir* ]

## Description

**dpm-listspaces** Display Disk Pool Manager pools and space reservations and their detailed configuration. The most up-to-date documentation can be obtained with option --help.

## Options

**--pools** *poolname,poolname2...*
: Display information only about listed pools or --all for all pools.

**--reservations** *token,token2...*
: Display information only about listed space reservations or --all for all reservations.

**--children**
: Display information about reservations contained in selected pools.

**--parents**
: Display information about pools containing selected reservations.

**--long**
: Detailed information (e.g. file systems in pools).

**--domain** *domain*
: Name of DPM domain, if not current host domain name.

**--basedir** *directory*
: Name of DPNS base directory, defaults to "home".

**--help**
: Online help about options

**--version**
: 
  Program version
  
  and detailed information about this tool

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.