---
title: "cs_parse_string(3): parse CS template string - Linux man page"
source: "https://linux.die.net/man/3/cs_parse_string"
---

# cs_parse_string(3) - Linux man page

## Name

cs_parse_string - parse a CS template string

## Synopsis

```
#include <cs/cs.h>

NEOERR *cs_parse_string (CSPARSE *parse, char *buf, size_t blen);
```

## Arguments

parse - a CSPARSE structure created with cs_init  
buf - the string to parse. Embedded NULLs are not currently  
supported  
blen - the length of the string

## Description

cs_parse_string parses a string. The string is modified, and internal references are kept by the parse tree. For this reason, ownership of the string is transfered to the CS system, and the string will be free'd when cs_destroy() is called. The parse information will be appended to the current parse tree. During parse, the only HDF variables which are evaluated are those used in evar or include statements.

## Return Value

None

## See Also

***[cs_dump](https://linux.die.net/man/3/cs_dump)** (3)* , ***[cs_destroy](https://linux.die.net/man/3/cs_destroy)** (3)* , ***[cs_render](https://linux.die.net/man/3/cs_render)** (3)* , ***[cs_register_esc_strfunc](https://linux.die.net/man/3/cs_register_esc_strfunc)** (3)* , ***cs_arg_parsev** (3)* , ***[cs_register_fileload](https://linux.die.net/man/3/cs_register_fileload)** (3)* , ***[cs_init](https://linux.die.net/man/3/cs_init)** (3)* , ***[cs_register_strfunc](https://linux.die.net/man/3/cs_register_strfunc)** (3)* , ***cs_arg_parse** (3)* , ***cs_parse_string** (3)* , ***[cs_parse_file](https://linux.die.net/man/3/cs_parse_file)** (3)* , **=** (3), **cs_register_function**