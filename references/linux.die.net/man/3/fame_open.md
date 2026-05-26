---
title: "fame_open(3): open fame library - Linux man page"
source: "https://linux.die.net/man/3/fame_open"
---

# fame_open(3) - Linux man page

## Name

fame_open - open the fame library

## Synopsis

```
#include <fame.h>
fame_context_t * fame_open();
```

## Description

The **fame_open()** call is used to open a new session of the fame library. If initialization was successful, it returns a non-null context which can then be used for subsequent library calls.

## Return Value

**fame_open** returns a new context, or NULL if an error occurred.

## See Also

***[fame_init](https://linux.die.net/man/3/fame_init)** (3)* , ***[fame_register](https://linux.die.net/man/3/fame_register)** (3)* , ***[fame_unregister](https://linux.die.net/man/3/fame_unregister)** (3)* , ***[fame_get_object](https://linux.die.net/man/3/fame_get_object)** (3)* , ***[fame_encode_frame](https://linux.die.net/man/3/fame_encode_frame)** (3)* , ***[fame_close](https://linux.die.net/man/3/fame_close)** (3)*

## Referenced By

**[fame_encode_slice](https://linux.die.net/man/3/fame_encode_slice)** (3), **[fame_end_frame](https://linux.die.net/man/3/fame_end_frame)** (3), **[fame_start_frame](https://linux.die.net/man/3/fame_start_frame)** (3)