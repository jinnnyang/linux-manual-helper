---
title: fcpatternadd-type(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/fcpatternadd-type"
---

# fcpatternadd-type(3) - Linux man page

## Name

FcPatternAddInteger, FcPatternAddDouble, FcPatternAddString, FcPatternAddMatrix, FcPatternAddCharSet, FcPatternAddBool, FcPatternAddFTFace, FcPatternAddLangSet - Add a typed value to a pattern

## Synopsis

```
#include <fontconfig.h>

FcBool FcPatternAddInteger(FcPattern *  p  );
(const char *  object  );
(int   i  );

FcBool FcPatternAddDouble(FcPattern *  p  );
(const char *  object  );
(double   d  );

FcBool FcPatternAddString(FcPattern *  p  );
(const char *  object  );
(const FcChar8 *  s  );

FcBool FcPatternAddMatrix(FcPattern *  p  );
(const char *  object  );
(const FcMatrix *  m  );

FcBool FcPatternAddCharSet(FcPattern *  p  );
(const char *  object  );
(const FcCharSet *  c  );

FcBool FcPatternAddBool(FcPattern *  p  );
(const char *  object  );
(FcBool   b  );

FcBool FcPatternAddFTFace(FcPattern *  p  );
(const char *  object  );
(const FT_Face  f  );

FcBool FcPatternAddLangSet(FcPattern *  p  );
(const char *  object  );
(const FcLangSet *  l  );
 .fi
```

## Description

These are all convenience functions that insert objects of the specified type into the pattern. Use these in preference to FcPatternAdd as they will provide compile-time typechecking. These all append values to any existing list of values.

## Version

Fontconfig version 2.8.0

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJiJD9Zj7agqQfSIPiA3FRE&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRx9Pp2m7vREe1hOvIouheim-Rx64JahvdvkWh7CjhE7VSNPrbRRL3epNwyzdej4hXgXHWKHdhHDmusa-ynMlbAyzEVSA)