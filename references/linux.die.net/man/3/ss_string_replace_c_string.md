---
title: ss_string_replace_c_string(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ss_string_replace_c_string"
---

# ss_string_replace_c_string(3) - Linux man page

## Name

ss_string_replace family - replaces a substring with another

one

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPglex7NZmL3PFILw85h9ec&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSjxWYv-TJdRkd5KPdRRTd6AaQDYLB_tefGW-3jSjGBye_EwfjHTM0xeOWdDPqQei-ka1WQgMYtSrDK9IZj1hntW0mX8A) **#include <sstrings2.h>**

**Linking with -lsstrings2**

**int ss_string_replace(ss_string *** *string* **, const ss_string *** *pattern* **, const ss_string *** *replace* **);**  
**int ss_string_replace_c_string(ss_string *** *string* **, const char *** *pattern* **, const char *** *replace* **);**  
**int ss_string_replace_c_string_l(ss_string *** *string* **, const char *** *pattern* **, size_t** *patt_len* **, const char *** *replace* **, size_t** *repl_len* **);**

**int ss_string_rreplace(ss_string *** *string* **, const ss_string *** *pattern* **, const ss_string *** *replace* **);**  
**int ss_string_rreplace_c_string(ss_string *** *string* **, const char *** *pattern* **, const char *** *replace* **);**  
**int ss_string_rreplace_c_string_l(ss_string *** *string* **, const char *** *pattern* **, size_t** *patt_len* **, const char *** *replace* **, size_t** *repl_len* **);**

## Description

**ss_string_replace** replaces the **first** occurence of substring *pattern* in *string* with the string saved in *replace* . Note that all parameters must be valid **ss_string** objects (initialized **ss_string_new** ),

**ss_string_replace_c_string** replaces **first** occurence of substring *pattern* in *string* with the string *replace* . *pattern* and *replace* are both C-strings. Note that *string* must be a valid **ss_string** object.

**ss_string_replace_c_string_l** works like **ss_string_replace_c_string** . *patt_len* and *repl_len* are the right length of *pattern* and *string* . Note that this function does not check whether *patt_len* and *repl_len* are the right length of *pattern* and *replace* .

The **ss_string_rreplace_*** functions work the same way but they replace the **last** occurence of *pattern* in *string* .

### Returning values

The functions return 1 on succes, -1 if *pattern* is not found. They return 0 on error.

### Error value of ss_errno

*SS_NULL* is a parameter is

NULL

*SS_NOMEM* if there is no more memory left

*SS_EINVAL* if the **ss_string**

objects are invalid

## Bugs

Please send your bug reports to [yanezp@informatik.uni-freiburg.de](mailto:yanezp@informatik.uni-freiburg.de)

## See Also

***[ss_string_new](https://linux.die.net/man/3/ss_string_new)** (3)* , ***[ss_string_crop](https://linux.die.net/man/3/ss_string_crop)** (3)* , ***ss_string_rcrop** (3)* , ***ss_string_replace** (3)* , ***ss_string_rreplace** (3)*

## Referenced By

**[sstrings2](https://linux.die.net/man/5/sstrings2)** (5)