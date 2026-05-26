---
title: cs_register_esc_strfunc(3) - Linux man page
source: "https://linux.die.net/man/3/cs_register_esc_strfunc"
---

# cs_register_esc_strfunc(3) - Linux man page

## Name

cs_register_esc_strfunc - cs_register_strfunc with escaping context

## Synopsis

```
#include <cs/cs.h>

NEOERR *cs_register_esc_strfunc(CSPARSE *parse, char *funcname,
                                CSSTRFUNC str_func);
```

## Arguments

parse - a pointer to a CSPARSE structure initialized with cs_init()  
funcname - the name for the CS function call  
Note that registering a duplicate funcname will  
raise a NERR_DUPLICATE error  
str_func - a CSSTRFUNC not-callback

## Description

cs_register_esc_strfunc functions exactly as cs_register_strfunc except that it changes the evaluation escaping context to disable default escaping.

## See Also

***[cs_dump](https://linux.die.net/man/3/cs_dump)** (3)* , ***[cs_destroy](https://linux.die.net/man/3/cs_destroy)** (3)* , ***[cs_render](https://linux.die.net/man/3/cs_render)** (3)* , ***cs_register_esc_strfunc** (3)* , ***cs_arg_parsev** (3)* , ***[cs_register_fileload](https://linux.die.net/man/3/cs_register_fileload)** (3)* , ***[cs_init](https://linux.die.net/man/3/cs_init)** (3)* , ***[cs_register_strfunc](https://linux.die.net/man/3/cs_register_strfunc)** (3)* , ***cs_arg_parse** (3)* , ***[cs_parse_string](https://linux.die.net/man/3/cs_parse_string)** (3)* , ***[cs_parse_file](https://linux.die.net/man/3/cs_parse_file)** (3)* , **=** (3), **cs_register_function**