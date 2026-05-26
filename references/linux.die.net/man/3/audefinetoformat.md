---
title: audefinetoformat(3) - Linux man page
source: "https://linux.die.net/man/3/audefinetoformat"
---

# audefinetoformat(3) - Linux man page

## **Name**

**AuDefineToFormat** - return the format specified by a C-preprocessor define.

## **Synopsis**

#include <audio/audiolib.h>

int **AuDefineToFormat** ( *define* )  
char * *define* ;

## **Arguments**

*define*
: Specifies the C-preprocessor define.

## **Description**

**AuDefineToFormat** returns the format specified by *define* or -1 if *define* isnt valid.

## **See Also**

**AuFormatToDefine** .

audiolib - **Network Audio System** C Language Interface