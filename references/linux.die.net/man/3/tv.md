---
title: tv(3) - Linux man page
source: "https://linux.die.net/man/3/tv"
---

# tv(3) - Linux man page

## Name

tv - TV graphically examines ETS and Mnesia tables.

## Description

TV enables the user to examine ETS and Mnesia tables. Once a certain table has been opened in the tool, the content may be viewed at various levels of detail. The content viewed may also be sorted, using any element as key. The table may be polled anytime; either regularly at specified intervals, or manually. New and deleted objects, as well as those altered, are marked with characteristic colors.

## Exports

start() -> Pid

> Types:
> : 
>   Pid = pid()

> *start/0* starts the TV.

## See Also

For a complete description of the TV, please see the TV User's Guide.