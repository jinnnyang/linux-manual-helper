---
title: find_datafile_object(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/find_datafile_object"
---

# find_datafile_object(3) - Linux man page

## Name

find_datafile_object - Searches a datafile for an object with a name. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**DATAFILE *find_datafile_object(const DATAFILE *dat, const char *objectname);**

## Description

Searches an already loaded datafile for an object with the specified name. In the name you can use '/' and '#' separators for nested datafile paths. Example:

```
char level_name[10];
DATAFILE *dat, *level;
...
uszprintf(level_name, sizeof(buffer),
          "LEVEL_%02d", level_number);
level = find_datafile_object(dat, level_name);
if (!level)
   abort_on_error("That level doesn't exist!");
```

## Return Value

Returns a pointer to a single DATAFILE element whose 'dat' member points to the object, or NULL if the object could not be found.

## See Also

***[load_datafile](https://linux.die.net/man/3/load_datafile)** (3)* , ***[load_datafile_object](https://linux.die.net/man/3/load_datafile_object)** (3)*

## Referenced By

**[load_datafile_callback](https://linux.die.net/man/3/load_datafile_callback)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEImVEgT2bab3c5iT6z-QBrs&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/8b937692-001e-4139-b44f-e6f54635e0d8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSqyNbgt8HGd-avgVbL6vmjn72EHe1jy2zkF1aE9AdlGqRnYYAfflJ74CpoTGzshDpaBUV26Vqvv6Mf6VGce4mdBAqEFQ)