---
title: cp_timestampz(3) - Linux man page
source: "https://linux.die.net/man/3/cp_timestampz"
---

# cp_timestampz(3) - Linux man page

## Name

cp_timestampz, cp_timestampz_create, cp_timestampz_create_prm, cp_timestampz_destroy, cp_timestampz_localtime - an object to represent time and time zone

## Synopsis

#include <[time.h](https://linux.die.net/include/time.h)> #include <[sys/time.h](https://linux.die.net/include/sys/time.h)> #include <cprops/db.h>

**cp_timestampz *cp_timestampz_create(struct timeval *** *tm* **,**

**int** *minuteswest* **);**

**cp_timestampz ***
: **cp_timestampz_create_prm(int** *sec_since_epoch* **, int** *microsec* **,**

**int** *minwest* **);**

: **void cp_timestampz_destroy(cp_timestampz *** *tmz* **);  
  struct tm *cp_timestampz_localtime(cp_timestampz *** *tmz* **, struct tm *** *res* **);**

## Description

**cp_timestampz** represents time as with a **struct timeval** and an integer describing the time zone as the number of minutes west of UTC. **  
cp_timestampz_create** and **cp_timestampz_create_prm** create a new time stamp structure. **  
cp_timestampz_destroy** deallocates a time stamp object. **  
cp_timestampz_localtime** returns broken-down time in a **struct tm** .

## Return Value

**cp_timestampz_create** and **cp_timestampz_create_prm** return a newly allocated **cp_timestampz** structure on success or NULL if memory for the new structure could not be allocated. **cp_timestampz_localtime** returns a **struct tm *** representing the localtime for the given timestamp and time zone.

## See Also

**[localtime](https://linux.die.net/man/3/localtime)** (3)

## Referenced By

**[cp_db_connection_select](https://linux.die.net/man/3/cp_db_connection_select)** (3), **[cp_result_set_next](https://linux.die.net/man/3/cp_result_set_next)** (3)