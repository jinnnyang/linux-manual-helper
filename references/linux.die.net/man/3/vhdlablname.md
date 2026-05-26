---
title: "vhdlablname(3): returns compatible VHDL name - Linux man page"
source: "https://linux.die.net/man/3/vhdlablname"
---

# vhdlablname(3) - Linux man page

## Name

vhdlablname - returns a compatible VHDL name.

## Synopsys

```
#include "abl101.h"
char ∗vhdlablname( Name )
  char ∗Name;
```

## Parameters

*Name*

Name to be translated.

## Description

**vhdlablname** translates a name according to the VHDL syntax.

## Return Value

**vhdlablname** return a new name, using *namealloc* .

## Example

```
#include "abl101.h"
   /* displays      v_hello_world */
   printf( "%s0, vhdlablname( "_hello_world" ) );
```

## See Also

**[abl](https://linux.die.net/man/1/abl)** (1), ****[vhdlablvector](https://linux.die.net/man/3/vhdlablvector)** (3).**