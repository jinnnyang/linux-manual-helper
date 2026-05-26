---
title: spi_palloc(7) - Linux man page
source: "https://linux.die.net/man/7/spi_palloc"
---

# spi_palloc(7) - Linux man page

## Name

SPI_palloc - allocate memory in the upper executor context

## Synopsis

```
void * SPI_palloc(Size  size )
```

## Description

**SPI_palloc** allocates memory in the upper executor context.

## Arguments

**Size** *size*

: size in bytes of storage to allocate

## Return Value

pointer to new storage space of the specified size