---
title: "zmq_ctx_get(3): context options - Linux man pagetemu"
source: "https://linux.die.net/man/3/zmq_ctx_get"
---

# zmq_ctx_get(3) - Linux man page

## Name

zmq_ctx_get - get context options

## Synopsis

**int zmq_ctx_get (void** **context* **, int** *option_name* **);**

## Description

The *zmq_ctx_get()* function shall return the option specified by the *option_name* argument.

The *zmq_ctx_get()* function accepts the following option names:

**ZMQ_IO_THREADS: Get number of I/O threads**

The *ZMQ_IO_THREADS* argument returns the size of the 0MQ thread pool for this context.

**ZMQ_MAX_SOCKETS: Set maximum number of sockets**

The *ZMQ_MAX_SOCKETS* argument returns the maximum number of sockets allowed for this context.

## Return Value

The *zmq_ctx_get()* function returns a value of 0 or greater if successful. Otherwise it returns -1 and sets *errno* to one of the values defined below.

## Errors

**EINVAL**

: The requested option *option_name* is unknown.

## Example

**Setting a limit on the number of sockets** .

: 
  ```
  void *context = zmq_ctx_new ();
  zmq_ctx_get (context, ZMQ_MAX_SOCKETS, 256);
  int max_sockets = zmq_ctx_get (context, ZMQ_MAX_SOCKETS);
  assert (max_sockets == 256);
  ```

## See Also

**[zmq_ctx_set](https://linux.die.net/man/3/zmq_ctx_set)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Pieter Hintjens < **[ph@imatix.com](mailto:ph@imatix.com)** [1] >

## Notes

1.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)

## Referenced By

**[zmq_ctx_new](https://linux.die.net/man/3/zmq_ctx_new)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEK_MgNZSl6SEv6yG2YJPDg&pixel=true) ![https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-03-25/1711335992085-a5bc0e77c0314067ae86d894fb71e50b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/8198f60b76024c6fbc52c11a9fa08fef-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSa432gYwArYfx7RjlRmzxfIAZ02NwnxQVeybwWl1-5L8uSx7RKCN_KunSwl1ts1vD_k7tWDmoOzZ5BTCbLzRSQssykXg)