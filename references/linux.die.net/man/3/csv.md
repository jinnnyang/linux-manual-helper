---
title: "csv(3): parse comma separated values - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/csv"
---

# csv(3) - Linux man page

## Name

csv - parse comma separated values

## Synopsis

```
#include <mba/csv.h>
int csv_row_parse(const tchar *src,            size_t sn,            tchar
*buf,            size_t bn,            tchar *row[],            int rn,
           int sep,            int flags)
int csv_row_fread(FILE *in, char *buf, size_t bn, char *row[], int numcols,
int sep, int flags)
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP7iGGl4DVTm-oVD9oK6EEA&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQtOsFZsG6RCxJ1POUrbEO4IPc_59_7XziX0VM0volfIZKjv9Z4BdVDodAjiZHqYVuF6GuwcAq9HQ6tD2hIkID8Z752cw) The ***csv** (3m)* module parses the popular comma separated values (CSV) format exported by applications like spreadsheets. This parser considers quoted elements, quoted quotes, and preserves carriage returns and newlines within elements.

Please note that escaping a quote requires that the whole element to be quoted as well. So a quoted string element would actually look like "foo""" where the outer quotes quote the element and the remaining quote pairs are each an escape followed by the literal quote. This is consistent with how Excel and gnumeric behave and deviating from this behavior will generate an error.

**row_parse**
: 
  Parse a line of text at *src* for no more than *sn* bytes and place pointers to zero terminiated strings allocated from no more than *bn* bytes of the memory at *buf* into the array *row* for at most *rn* data elements. The *sep* parameter must specify a separator to use and should not be a quote, carriage return, or newline. Comma ',', tab '\t', colon ':', and pipe '|' are common separators.
  
  The *flags* parameter can be zero or any combination of *CSV_TRIM* and *CSV_QUOTES* . If *CSV_TRIM* is specified, strings will be trimmed of leading and trailing whitespace. If the *CSV_QUOTES* flag is spcecified, quotes will be interpreted. Both flags should usually be specified although it is not uncommon to encounter tab delimited files where quotes should not be interpreted.
  
  The **csv_row_parse** function is actually a macro for either **csv_row_parse_str** or **csv_row_parse_wcs** . The **csv_row_parse_wcs** function has the same prototype but accepts *wchar_t* parameters whereas **csv_row_parse_str** accepts *unsigned* char parameters.

**row_fread**
: Read a line of text from the stream *in* , process the line with **csv_row_parse** and place pointers to zero terminiated strings allocated from no more than *bn* bytes of the memory at *buf* into the array *row* for at most *rn* data elements.

## Returns

**row_parse**
: The *csv_row_parse* function returns the number of bytes of *src* parsed or -1 if an error occured in which case *errno* will be set appropriately.

**row_fread**
: The *csv_row_fread* function returns the number of bytes read from the stream *in* or -1 if an error occured in which case *errno* will be set appropriately.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP7iGGl4DVTm-oVD9oK6EEA&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)