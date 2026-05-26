---
title: "ne_buffer_destroy(3): destroy buffer object - Linux man page"
source: "https://linux.die.net/man/3/ne_buffer_destroy"
---

# ne_buffer_destroy(3) - Linux man page

## Name

ne_buffer_destroy, ne_buffer_finish - destroy a buffer object

## Synopsis

```
#include <ne_string.h>
```

**void ne_buffer_destroy(ne_buffer *** *buf* **);**
**char *ne_buffer_finish(ne_buffer *** *buf* **);**

## Description

**ne_buffer_destroy** frees all memory associated with the buffer. **ne_buffer_finish** frees the buffer structure, but not the actual string stored in the buffer, which is returned and must be **free** ()d by the caller.

Any use of the buffer object after calling either of these functions gives undefined behaviour.

## Return Value

**ne_buffer_finish** returns the **malloc** -allocated string stored in the buffer.

## Examples

An example use of **ne_buffer_finish** ; the **duplicate** function returns a string made up of *n* copies of *str* :

: 
  ```
  static char *duplicate(int n, const char *str)
  {
    ne_buffer *buf = ne_buffer_create();
    while (n--) {
      ne_buffer_zappend(buf, str);
    }
    return ne_buffer_finish(buf);
  }
  ```

## See Also

ne_buffer, ne_buffer_create, ne_buffer_zappend

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright