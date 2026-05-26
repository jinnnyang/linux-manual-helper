---
title: "cs_dump(3): dump cs parse tree - Linux man page"
source: "https://linux.die.net/man/3/cs_dump"
---

# cs_dump(3) - Linux man page

## Name

cs_dump - dump the cs parse tree

## Synopsis

```
#include <cs/cs.h>

NEOERR *cs_dump (CSPARSE *parse, void *ctx, CSOUTFUNC cb);
```

## Arguments

parse - the CSPARSE structure created with cs_init  
ctx - user data to be passed to the CSOUTFUNC  
cb - a CSOUTFUNC callback

## Description

cs_dump will dump the CS parse tree in the parse struct. This can be useful for debugging your templates. This function also uses the CSOUTFUNC callback to display the parse tree.

## Return Value

None

## See Also

***cs_dump** (3)* , ***[cs_destroy](https://linux.die.net/man/3/cs_destroy)** (3)* , ***[cs_render](https://linux.die.net/man/3/cs_render)** (3)* , ***[cs_register_esc_strfunc](https://linux.die.net/man/3/cs_register_esc_strfunc)** (3)* , ***cs_arg_parsev** (3)* , ***[cs_register_fileload](https://linux.die.net/man/3/cs_register_fileload)** (3)* , ***[cs_init](https://linux.die.net/man/3/cs_init)** (3)* , ***[cs_register_strfunc](https://linux.die.net/man/3/cs_register_strfunc)** (3)* , ***cs_arg_parse** (3)* , ***[cs_parse_string](https://linux.die.net/man/3/cs_parse_string)** (3)* , ***[cs_parse_file](https://linux.die.net/man/3/cs_parse_file)** (3)* , **=** (3), **cs_register_function**