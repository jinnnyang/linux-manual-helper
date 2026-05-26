---
title: spi_connect(7) - Linux man pagetemu
source: "https://linux.die.net/man/7/spi_connect"
---

# spi_connect(7) - Linux man page

## Name

SPI_connect - connect a procedure to the SPI manager

## Synopsis

```
int SPI_connect(void)
```

## Description

**SPI_connect** opens a connection from a procedure invocation to the SPI manager. You must call this function if you want to execute commands through SPI. Some utility SPI functions may be called from unconnected procedures.

If your procedure is already connected, **SPI_connect** will return the error code SPI_ERROR_CONNECT. This could happen if a procedure that has called **SPI_connect** directly calls another procedure that calls **SPI_connect** . While recursive calls to the SPI manager are permitted when an SQL command called through SPI invokes another function that uses SPI, directly nested calls to **SPI_connect** and **SPI_finish** are forbidden. (But see **SPI_push** and **SPI_pop** .)

## Return Value

**SPI_OK_CONNECT**

: on success

**SPI_ERROR_CONNECT**
: on error

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEB8e3nPBuwh1k66JS2UNwBk&pixel=true) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/16e9ec8cc4564fe88b60d5c476e6a5a5-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)