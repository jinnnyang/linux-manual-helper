---
title: register_datafile_object(3) - Linux man page
source: "https://linux.die.net/man/3/register_datafile_object"
---

# register_datafile_object(3) - Linux man page

## Name

register_datafile_object - Registers load/destroy functions for custom object types. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void register_datafile_object(int id, void *(*load)(PACKFILE *f, long size), void (*destroy)(void *data));**

## Description

Used to add custom object types, specifying functions to load and destroy objects of this type.

## See Also

***[load_datafile](https://linux.die.net/man/3/load_datafile)** (3)* , ***[load_datafile_object](https://linux.die.net/man/3/load_datafile_object)** (3)* , ***[dat_id](https://linux.die.net/man/3/dat_id)** (3)*

## Referenced By

**[load_datafile_callback](https://linux.die.net/man/3/load_datafile_callback)** (3)