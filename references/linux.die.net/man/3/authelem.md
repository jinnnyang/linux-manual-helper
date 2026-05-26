---
title: "authelem(3): element in hash table - Linux man page"
source: "https://linux.die.net/man/3/authelem"
---

# authelem(3) - Linux man page

## Name

authelem - element in an hash table

## Description

The **authelem** structure is used to describe an hash element.

The declarations needed to work on **authelem** are available in the header file *"/labo/include/aut101.h"* , where ' *101* ' is the actual aut version.

The following C structure supports the description of an hash element :

: 
  ```
  typedef struct authelem
    {
      char ∗KEY;
      long  VALUE;
    } authelem;
  ```

*KEY*

KEY is the hash element key, for example a name created with *namealloc* .

*VALUE*

VALUE is the value associated to the key *KEY* .

## See Also

**[aut](https://linux.die.net/man/1/aut)** (1), ****[authtable](https://linux.die.net/man/3/authtable)** (3),**