---
title: ne_buffer_altered(3) - Linux man page
source: "https://linux.die.net/man/3/ne_buffer_altered"
---

# ne_buffer_altered(3) - Linux man page

## Name

ne_buffer_clear, ne_buffer_grow, ne_buffer_altered - general purpose of group of functions

## Synopsis

```
#include <ne_string.h>
```

**void ne_buffer_clear(ne_buffer *** *buf* **);**
**void ne_buffer_altered(ne_buffer *** *buf* **);**
**void ne_buffer_grow(ne_buffer *** *buf* **, size_t** *size* **);**

## Description

The **ne_buffer_clear** function sets the string stored in *buf* to be the empty string ("").

The **ne_buffer_altered** function must be used after the string stored in the buffer *buf* is modified by directly rather than using ne_buffer_append, ne_buffer_zappend or ne_buffer_concat.

The **ne_buffer_grow** function ensures that at least *size* bytes are allocated for the string; this can be used if a large amount of data is going to be appended to the buffer and may result in more efficient memory allocation.

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright