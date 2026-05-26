---
title: "sasl_decode(3): Decode data received - Linux man page"
source: "https://linux.die.net/man/3/sasl_decode"
---

# sasl_decode(3) - Linux man page

## Name

sasl_decode - Decode data received

## Synopsis

```
#include <sasl/sasl.h>
int sasl_decode(sasl_conn_t *conn,              const char * input,
     unsigned inputlen,              const char ** output,              unsigned * outputlen);
```

## Description

**sasl_decode** decodes data received. After successful authentication this function should be called on all data received. It decodes the data from encrypted or signed form to plain data. If there was no security layer negotiated the output is identical to the input.

*output* contains the decoded data and is allocated/freed by the library.

One should not to give sasl_decode more data than the negotiated maxbufsize (see sasl_getprop).

Note that sasl_decode can succeed and outputlen can be zero. If this is the case simply wait for more data and call sasl_decode again.

## Return Value

Returns SASL_OK on success. See ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)* for meanings of other return codes.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)* , ***[sasl_encode](https://linux.die.net/man/3/sasl_encode)** (3)*