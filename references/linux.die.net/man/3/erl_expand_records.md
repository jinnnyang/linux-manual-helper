---
title: erl_expand_records(3) - Linux man page
source: "https://linux.die.net/man/3/erl_expand_records"
---

# erl_expand_records(3) - Linux man page

## Name

erl_expand_records - Expands Records in a Module

## Description

## Exports

```
module(AbsForms, CompileOptions) -> AbsForms
```

> Types:
> : 
>   AbsForms = [ **erl_parse:abstract_form()** ]  
>   CompileOptions = [ **compile:option()** ]

> Expands all records in a module. The returned module has no references to records, neither attributes nor code.

## See Also

The **abstract format** documentation in ERTS User's Guide