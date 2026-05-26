---
title: "rdx(1): load/execute RDOFF object - Linux man page"
source: "https://linux.die.net/man/1/rdx"
---

# rdx(1) - Linux man page

## Name

rdx - load and execute an RDOFF object

## Synopsis

**rdx** *object*

## Description

**rdx** loads an RDOFF *object* , and then calls ' **_main** ', which it expects to be a C-style function, accepting two parameters, *argc* and *argv* in normal C style.

## Authors

Julian Hall <[jules@earthcorp.com](mailto:jules@earthcorp.com)>.

This manual page was written by Matej Vela <[vela@debian.org](mailto:vela@debian.org)>.