---
title: for_each_file_ex(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/for_each_file_ex"
---

# for_each_file_ex(3) - Linux man page

## Name

for_each_file_ex - Executes callback() for each file matching a wildcard. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int for_each_file_ex(const char *name, int in_attrib, int out_attrib, int (*callback)(const char *filename, int attrib, void *param), void *param);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEltsNxqDwkK7eeyCbziBoo&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSgGFeIqCWx7UsBTtAZKXWGlECoFstKojOdimZuUOqBBsI4wJ99qMX7IH8OTv8PImZemjXUZmT1P8ZIyiuHWR_0755WvA) Finds all the files on disk which match the given wildcard specification and file attributes, and executes callback() once for each. Basically, this is a convenient wrapper around al_findfirst(), al_findnext() and al_findclose(). 'in_attrib' is a bitmask specifying the attributes the files must carry, 'out_attrib' is a bitmask specifying the attributes the files must not carry; attributes which are not specified in either bitmasks are not taken into account for deciding whether callback() is invoked or not.

The callback function will be passed three arguments: the first is a string which contains the completed filename (exactly the same string you passed to for_each_file_ex() but with meta characters), the second is the actual attributes of the file, and the third is a void pointer which is simply a copy of 'param' (you can use this for whatever you like). The callback must return zero to let the enumeration proceed, or any non-zero value to stop it. If an error occurs, the error code will be stored in 'errno' but the enumeration won't stop. Example:

```
int show_name(const char *filename, int attrib, void *param)
{
   allegro_message("Caught '%s', attribs %d\n",
                   filename, attrib);
   return 0;
}
...
   count = for_each_file_ex("data/level*", FA_DIREC,
                            0, show_name, 0);
   allegro_message("%d game directories\n", count);
```

## Return Value

Returns the number of successful calls made to callback(), that is, the number of times callback() was called and returned 0.

## See Also

***[al_findfirst](https://linux.die.net/man/3/al_findfirst)** (3)* , ***[al_findnext](https://linux.die.net/man/3/al_findnext)** (3)* , ***[al_findclose](https://linux.die.net/man/3/al_findclose)** (3)*