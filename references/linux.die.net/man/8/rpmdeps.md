---
title: "rpmdeps(8): make RPM Package Dependencies - Linux man page"
source: "https://linux.die.net/man/8/rpmdeps"
---

# rpmdeps(8) - Linux man page

## Name

rpmdeps - Generate RPM Package Dependencies

## Synopsis

**rpmdeps {-P|--provides} {-R|--requires} *FILE*** *...*

## Description

**rpmdeps** generates package dependencies for the set of *FILE* arguments. Each *FILE* argument is searched for Elf32/Elf64, script interpreter, or per-script dependencies, and the dependencies are printed to stdout.

## See Also

***[rpm](https://linux.die.net/man/8/rpm)** (8)* ,

***[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8)* ,

## Authors

Jeff Johnson <[jbj@redhat.com](mailto:jbj@redhat.com)>