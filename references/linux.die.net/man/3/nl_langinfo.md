---
title: "nl_langinfo(3): query language/locale info - Linux man pagetemu"
source: "https://linux.die.net/man/3/nl_langinfo"
---

# nl_langinfo(3) - Linux man page

## Name

nl_langinfo - query language and locale information

## Synopsis

```
#include <langinfo.h>
char *nl_langinfo(nl_item item);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDMKuZ4n12UwwWQ-nPDl9oQ&pixel=true) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) The **nl_langinfo** () function provides access to locale information in a more flexible way than ***[localeconv](https://linux.die.net/man/3/localeconv)** (3)* does. Individual and additional elements of the locale categories can be queried.

Examples for the locale elements that can be specified in *item* using the constants defined in *<[langinfo.h](https://linux.die.net/include/langinfo.h)>* are:

**CODESET** (LC_CTYPE)
: Return a string with the name of the character encoding used in the selected locale, such as "UTF-8", "ISO-8859-1", or "ANSI_X3.4-1968" (better known as US-ASCII). This is the same string that you get with "locale charmap". For a list of character encoding names, try "locale -m", cf. ***[locale](https://linux.die.net/man/1/locale)** (1)* .

**D_T_FMT** (LC_TIME)
: Return a string that can be used as a format string for ***[strftime](https://linux.die.net/man/3/strftime)** (3)* to represent time and date in a locale-specific way.

**D_FMT** (LC_TIME)
: Return a string that can be used as a format string for ***[strftime](https://linux.die.net/man/3/strftime)** (3)* to represent a date in a locale-specific way.

**T_FMT** (LC_TIME)
: Return a string that can be used as a format string for ***[strftime](https://linux.die.net/man/3/strftime)** (3)* to represent a time in a locale-specific way.

**DAY_** {1en7} (LC_TIME)
: Return name of the *n* -th day of the week. [Warning: this follows the US convention DAY_1 = Sunday, not the international convention (ISO 8601) that Monday is the first day of the week.]

**ABDAY_** {1en7} (LC_TIME)
: Return abbreviated name of the *n* -th day of the week.

**MON_** {1en12} (LC_TIME)
: Return name of the *n* -th month.

**ABMON_** {1en12} (LC_TIME)
: Return abbreviated name of the *n* -th month.

**RADIXCHAR** (LC_NUMERIC)
: Return radix character (decimal dot, decimal comma, etc.).

**THOUSEP** (LC_NUMERIC)
: Return separator character for thousands (groups of three digits).

**YESEXPR** (LC_MESSAGES)
: Return a regular expression that can be used with the ***[regex](https://linux.die.net/man/3/regex)** (3)* function to recognize a positive response to a yes/no question.

**NOEXPR** (LC_MESSAGES)
: Return a regular expression that can be used with the ***[regex](https://linux.die.net/man/3/regex)** (3)* function to recognize a negative response to a yes/no question.

**CRNCYSTR** (LC_MONETARY)
: Return the currency symbol, preceded by "-" if the symbol should appear before the value, "+" if the symbol should appear after the value, or "." if the symbol should replace the radix character.

The above list covers just some examples of items that can be requested. For a more detailed list, consult *The GNU C Library Reference Manual* .

## Return Value

If no locale has been selected by ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* for the appropriate category, **nl_langinfo** () returns a pointer to the corresponding string in the "C" locale.

If *item* is not valid, a pointer to an empty string is returned.

This pointer may point to static data that may be overwritten on the next call to **nl_langinfo** () or ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* .

## Conforming to

SUSv2, POSIX.1-2001.

## Example

The following program sets the character type locale according to the environment and queries the terminal character set.

```
#include <langinfo.h>
#include <locale.h>
#include <stdio.h>
#include <stdlib.h>
int
main(int argc, char *argv[])
{
    setlocale(LC_CTYPE,"");
    printf("%s\n",nl_langinfo(CODESET));
    exit(EXIT_SUCCESS);
}
```

## See Also

***[locale](https://linux.die.net/man/1/locale)** (1)* , ***[localeconv](https://linux.die.net/man/3/localeconv)** (3)* , ***[setlocale](https://linux.die.net/man/3/setlocale)** (3)* , ***[charsets](https://linux.die.net/man/7/charsets)** (7)* , ***[locale](https://linux.die.net/man/7/locale)** (7)*  
The GNU C Library Reference Manual

## Referenced By

**[bind_textdomain_codeset](https://linux.die.net/man/3/bind_textdomain_codeset)** (3), **[enconv](https://linux.die.net/man/1/enconv)** (1), **[find](https://linux.die.net/man/1/find)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[rpmatch](https://linux.die.net/man/3/rpmatch)** (3), **[utf-8](https://linux.die.net/man/7/utf-8)** (7)