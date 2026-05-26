---
title: spi_pfree(7) - Linux man page
source: "https://linux.die.net/man/7/spi_pfree"
---

# spi_pfree(7) - Linux man page

## Name

SPI_pfree - free memory in the upper executor context

## Synopsis

```
void SPI_pfree(void *  pointer )
```

## Description

**SPI_pfree** frees memory previously allocated using **SPI_palloc** or **SPI_repalloc** .

This function is no longer different from plain **pfree** . It's kept just for backward compatibility of existing code.

## Arguments

**void *** *pointer*

: pointer to existing storage to free