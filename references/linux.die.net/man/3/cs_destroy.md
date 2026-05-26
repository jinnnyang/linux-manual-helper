---
title: "cs_destroy(3): clean up/dealloc parse tree - Linux man page"
source: "https://linux.die.net/man/3/cs_destroy"
---

# cs_destroy(3) - Linux man page

## Name

cs_destroy - clean up and dealloc a parse tree

## Synopsis

```
#include <cs/cs.h>

void cs_destroy (CSPARSE **parse);
```

## Arguments

parse - a pointer to a parse structure.

## Description

cs_destroy will clean up all the memory associated with a CSPARSE structure, including strings passed to cs_parse_string. This does not clean up any memory allocated by your own CSOUTFUNC or the HDF data structure passed to cs_init. It is safe to call this with a NULL pointer, and it will leave parse NULL as well (ie, it can be called more than once on the same var)

## Return Value

parse - will be NULL

## See Also

***[cs_dump](https://linux.die.net/man/3/cs_dump)** (3)* , ***cs_destroy** (3)* , ***[cs_render](https://linux.die.net/man/3/cs_render)** (3)* , ***[cs_register_esc_strfunc](https://linux.die.net/man/3/cs_register_esc_strfunc)** (3)* , ***cs_arg_parsev** (3)* , ***[cs_register_fileload](https://linux.die.net/man/3/cs_register_fileload)** (3)* , ***[cs_init](https://linux.die.net/man/3/cs_init)** (3)* , ***[cs_register_strfunc](https://linux.die.net/man/3/cs_register_strfunc)** (3)* , ***cs_arg_parse** (3)* , ***[cs_parse_string](https://linux.die.net/man/3/cs_parse_string)** (3)* , ***[cs_parse_file](https://linux.die.net/man/3/cs_parse_file)** (3)* , **=** (3), **cs_register_function**