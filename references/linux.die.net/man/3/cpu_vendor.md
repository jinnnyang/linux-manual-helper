---
title: cpu_vendor(3) - Linux man page
source: "https://linux.die.net/man/3/cpu_vendor"
---

# cpu_vendor(3) - Linux man page

## Name

cpu_vendor - Contains the CPU vendor name. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern char cpu_vendor[];**

## Description

On Intel PCs, contains the CPU vendor name if known. On Mac OSX systems this contains the PPC subtype name. On other platforms, this may be an empty string. You can read this variable after you have called check_cpu() (which is automatically called by allegro_init()).

## See Also

***[check_cpu](https://linux.die.net/man/3/check_cpu)** (3)* , ***[cpu_family](https://linux.die.net/man/3/cpu_family)** (3)* , ***[cpu_model](https://linux.die.net/man/3/cpu_model)** (3)* , ***[cpu_capabilities](https://linux.die.net/man/3/cpu_capabilities)** (3)* , ***[allegro_init](https://linux.die.net/man/3/allegro_init)** (3)*