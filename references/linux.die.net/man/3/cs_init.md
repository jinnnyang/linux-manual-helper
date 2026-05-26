---
title: "cs_init(3): create/initialize CS context - Linux man page"
source: "https://linux.die.net/man/3/cs_init"
---

# cs_init(3) - Linux man page

## Name

cs_init - create and initialize a CS context

## Synopsis

```
#include <cs/cs.h>

NEOERR *cs_init (CSPARSE **parse, HDF *hdf);
```

## Arguments

parse - a pointer to a pointer to a CSPARSE structure that  
will be created  
hdf - the HDF dataset to be used during parsing and rendering

## Description

cs_init will create a CSPARSE structure and initialize it. This structure maintains the state and information necessary for parsing and rendering a CS template.

MT-Level: cs routines perform no locking, and neither do hdf routines. They should be safe in an MT environment as long as they are confined to a single thread.

## Return Value

parse will contain a pointer to the allocated CSPARSE  
structure. This structure will be deallocated with  
cs_destroy()

## See Also

***[cs_dump](https://linux.die.net/man/3/cs_dump)** (3)* , ***[cs_destroy](https://linux.die.net/man/3/cs_destroy)** (3)* , ***[cs_render](https://linux.die.net/man/3/cs_render)** (3)* , ***[cs_register_esc_strfunc](https://linux.die.net/man/3/cs_register_esc_strfunc)** (3)* , ***cs_arg_parsev** (3)* , ***[cs_register_fileload](https://linux.die.net/man/3/cs_register_fileload)** (3)* , ***cs_init** (3)* , ***[cs_register_strfunc](https://linux.die.net/man/3/cs_register_strfunc)** (3)* , ***cs_arg_parse** (3)* , ***[cs_parse_string](https://linux.die.net/man/3/cs_parse_string)** (3)* , ***[cs_parse_file](https://linux.die.net/man/3/cs_parse_file)** (3)* , **=** (3), **cs_register_function**