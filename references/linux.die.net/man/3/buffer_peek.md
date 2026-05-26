---
title: buffer_peek(3) - Linux man page
source: "https://linux.die.net/man/3/buffer_peek"
---

# buffer_peek(3) - Linux man page

## Name

buffer_peek - return pointer to string in buffer

## Syntax

**#include <buffer.h>**

int **buffer_peek** (buffer* *b* );

## Description

buffer_peek returns a pointer to the first byte of the string in the buffer.

## Example

buffer_feed, buffer_peek and buffer_seek can be used for efficient reading loops, nearly the same speed as calling **op** directly:

for (;;) {  
r = buffer_feed(&b);  
if (r <= 0) return r;  
x = buffer_peek(&b);  
dosomething(x,r);  
buffer_seek(&b,r);  
}

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***[buffer_feed](https://linux.die.net/man/3/buffer_feed)** (3)* , ***[buffer_get](https://linux.die.net/man/3/buffer_get)** (3)* , ***[buffer_seek](https://linux.die.net/man/3/buffer_seek)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_get_token](https://linux.die.net/man/3/buffer_get_token)** (3), **[buffer_get_token_pred](https://linux.die.net/man/3/buffer_get_token_pred)** (3), **[buffer_getline](https://linux.die.net/man/3/buffer_getline)** (3)