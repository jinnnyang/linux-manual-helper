---
title: "ne_version_match(3): library versioning - Linux man page"
source: "https://linux.die.net/man/3/ne_version_match"
---

# ne_version_match(3) - Linux man page

## Name

ne_version_match, ne_version_string - library versioning

## Synopsis

```
#include <ne_utils.h>
```

**int ne_version_match(int** *major* **, int** *minor* **);**
**const char *ne_version_string(void);**

## Description

The **ne_version_match** function returns non-zero if the library version is not of major version *major* , or the minor version is less than *minor* . For neon versions 0.x, every minor version is assumed to be incompatible with every other minor version.

The **ne_version_string** function returns a string giving the library version.

## Examples

To require neon 1.x, version 1.2 or later:

: 
  ```
  if (ne_version_match(1, 2)) {
      printf("Library version out of date: 1.2 required, found %s.",
             ne_version_string());
       exit (1);
  }
  ```

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright

## Referenced By

**[ne_has_support](https://linux.die.net/man/3/ne_has_support)** (3)