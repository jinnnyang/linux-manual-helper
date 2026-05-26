---
title: "timelocal(3): inverses of gmtime/localtime - Linux man page"
source: "https://linux.die.net/man/3/timelocal"
---

# timelocal(3) - Linux man page

## Name

timegm, timelocal - inverses of gmtime and localtime

## Synopsis

```
#include <time.h>

time_t timelocal(struct tm *  tm  );

time_t timegm(struct tm *  tm  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**timelocal** (), **timegm** (): _BSD_SOURCE || _SVID_SOURCE

## Description

The functions **timelocal** () and **timegm** () are the inverses of **[localtime](https://linux.die.net/man/3/localtime)** (3) and **[gmtime](https://linux.die.net/man/3/gmtime)** (3).

## Conforming To

These functions are nonstandard GNU extensions that are also present on the BSDs. Avoid their use; see NOTES.

## Notes

The **timelocal** () function is equivalent to the POSIX standard function **[mktime](https://linux.die.net/man/3/mktime)** (3). There is no reason to ever use it.

For a portable version of **timegm** (), set the **TZ** environment variable to UTC, call **[mktime](https://linux.die.net/man/3/mktime)** (3) and restore the value of **TZ** . Something like

: 
  ```
  #include <time.h>
  #include <stdlib.h>
  
  time_t
  my_timegm(struct tm *tm)
  {
      time_t ret;
      char *tz;
  
     tz = getenv("TZ");
      setenv("TZ", "", 1);
      tzset();
      ret = mktime(tm);
      if (tz)
          setenv("TZ", tz, 1);
      else
          unsetenv("TZ");
      tzset();
      return ret;
  }
  ```

## See Also

**[gmtime](https://linux.die.net/man/3/gmtime)** (3), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[mktime](https://linux.die.net/man/3/mktime)** (3), **[tzset](https://linux.die.net/man/3/tzset)** (3)