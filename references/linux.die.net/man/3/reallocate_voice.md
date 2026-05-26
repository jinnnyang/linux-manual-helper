---
title: reallocate_voice(3) - Linux man page
source: "https://linux.die.net/man/3/reallocate_voice"
---

# reallocate_voice(3) - Linux man page

## Name

reallocate_voice - Switches the sample of an already-allocated voice. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void reallocate_voice(int voice, const SAMPLE *spl);**

## Description

Switches an already-allocated voice to use a different sample. Calling reallocate_voice(voice, sample) is equivalent to:

```
deallocate_voice(voice);
voice = allocate_voice(sample);
```

## See Also

***[allocate_voice](https://linux.die.net/man/3/allocate_voice)** (3)* , ***[deallocate_voice](https://linux.die.net/man/3/deallocate_voice)** (3)* , ***[load_sample](https://linux.die.net/man/3/load_sample)** (3)*