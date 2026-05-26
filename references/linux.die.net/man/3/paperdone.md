---
title: "paperdone(3): begin/end using paper library - Linux man page"
source: "https://linux.die.net/man/3/paperdone"
---

# paperdone(3) - Linux man page

## Name

paperinit, paperdone - begin and end using the paper library

## Synopsys

```
#include <paper.h>
void paperinit(void)void paperdone(void)
```

## Description

**paperinit()** initializes the paper library, allocating any resources that are necessary for its use. This function must be called before any other function of the paper library is used.

**paperdone()** frees any resources that were allocated for the paper library. No function of the library should be called after a call to this function.

## See Also

***[defaultpapername](https://linux.die.net/man/3/defaultpapername)** (3)* , ***[paperinfo](https://linux.die.net/man/3/paperinfo)** (3)*  
***[papersize](https://linux.die.net/man/5/papersize)** (5)*