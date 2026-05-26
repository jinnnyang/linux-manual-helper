---
title: "spi_cursor_move(7): move cursor - Linux man page"
source: "https://linux.die.net/man/7/spi_cursor_move"
---

# spi_cursor_move(7) - Linux man page

## Name

SPI_cursor_move - move a cursor

## Synopsis

```
void SPI_cursor_move(Portal  portal , bool  forward , long  count )
```

## Description

**SPI_cursor_move** skips over some number of rows in a cursor. This is equivalent to the SQL command **MOVE** .

## Arguments

**Portal** *portal*

: portal containing the cursor

**bool** *forward*
: true for move forward, false for move backward

**long** *count*
: maximum number of rows to move