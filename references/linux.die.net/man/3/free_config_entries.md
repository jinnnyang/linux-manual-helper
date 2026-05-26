---
title: free_config_entries(3) - Linux man page
source: "https://linux.die.net/man/3/free_config_entries"
---

# free_config_entries(3) - Linux man page

## Name

free_config_entries - Frees memory allocated for config entry lists. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int free_config_entries(const char ***names);**

## Description

Once you are done with the string arrays filled in by list_config_entries and list_config_sections, you can free them again with this function. The passed array pointer will be set to NULL, and you directly can pass the same pointer again to list_config_entries or list_config_sections later - but you also could pass them again without freeing first, since the memory is re-allocated when the pointer is not NULL.

See list_config_entries for an example of how to use it.

## See Also

***[list_config_entries](https://linux.die.net/man/3/list_config_entries)** (3)* , ***[list_config_sections](https://linux.die.net/man/3/list_config_sections)** (3)*