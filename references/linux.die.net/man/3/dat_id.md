---
title: dat_id(3) - Linux man page
source: "https://linux.die.net/man/3/dat_id"
---

# dat_id(3) - Linux man page

## Name

DAT_ID - Makes an ID value from four letters. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**Macro DAT_ID(a, b, c, d);**

## Description

Every object or property in a datafile is identified by a 4 letter ID, which can be created with this macro. For example, to access the NAME property of a datafile object, you could use:

```
get_datafile_property(datob, DAT_ID('N','A','M','E'));
```

## See Also

***[register_datafile_object](https://linux.die.net/man/3/register_datafile_object)** (3)* , ***[get_datafile_property](https://linux.die.net/man/3/get_datafile_property)** (3)*

## Referenced By

**[al_id](https://linux.die.net/man/3/al_id)** (3)