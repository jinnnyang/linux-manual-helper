---
title: "cs_parse_file(3): parse CS template file - Linux man page"
source: "https://linux.die.net/man/3/cs_parse_file"
---

# cs_parse_file(3) - Linux man page

## Name

cs_parse_file - parse a CS template file

## Synopsis

```
#include <cs/cs.h>

NEOERR *cs_parse_file (CSPARSE *parse, const char *path);
```

## Arguments

parse - a CSPARSE structure created with cs_init  
path - the path to the file to parse

## Description

cs_parse_file will parse the CS template located at path. It will use hdf_search_path() if path does not begin with a '/'. The parsed CS template will be appended to the current parse tree stored in the CSPARSE structure. The entire file is loaded into memory and parsed in place.

## Return Value

None

## See Also

***[cs_dump](https://linux.die.net/man/3/cs_dump)** (3)* , ***[cs_destroy](https://linux.die.net/man/3/cs_destroy)** (3)* , ***[cs_render](https://linux.die.net/man/3/cs_render)** (3)* , ***[cs_register_esc_strfunc](https://linux.die.net/man/3/cs_register_esc_strfunc)** (3)* , ***cs_arg_parsev** (3)* , ***[cs_register_fileload](https://linux.die.net/man/3/cs_register_fileload)** (3)* , ***[cs_init](https://linux.die.net/man/3/cs_init)** (3)* , ***[cs_register_strfunc](https://linux.die.net/man/3/cs_register_strfunc)** (3)* , ***cs_arg_parse** (3)* , ***[cs_parse_string](https://linux.die.net/man/3/cs_parse_string)** (3)* , ***cs_parse_file** (3)* , **=** (3), **cs_register_function**