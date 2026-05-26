---
title: kerneloops(8) - Linux man page
source: "https://linux.die.net/man/8/kerneloops"
---

# kerneloops(8) - Linux man page

## Name

kerneloops - program to collect and submit kernel oopses to kerneloops.org

## Synopsis

**kerneloops**

## Description

This manual page documents briefly the **kerneloops** commands.

**kerneloops** is a program that collects kernel crash information and then submits the extracted signature to the kerneloops.org website for statistical analysis and presentation to the Linux kernel developers.

## Options

**--file filename**
: Parse the file denoted with filename as if it were /var/log/messages

**--debug**
: Enable debug mode

**--nodaemon**
: Do not daemonize

## Files

/etc/kerneloops.conf

## Author

kerneloops was written by Arjan van de Ven <[arjan@linux.intel.com](mailto:arjan@linux.intel.com)>.

## Referenced By

**[kerneloops_selinux](https://linux.die.net/man/8/kerneloops_selinux)** (8)