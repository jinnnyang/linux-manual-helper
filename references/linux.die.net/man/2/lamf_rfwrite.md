---
title: lamf_rfwrite(2) - Linux man page
source: "https://linux.die.net/man/2/lamf_rfwrite"
---

# lamf_rfwrite(2) - Linux man page

## Name

lamf_rfread, lamf_rfwrite - Read/write data from/to a remote file. (LAM)

## Synopsis

```
subroutine lamf_rfread (udesc, buffer, inbytes, outbytes, ierror)
subroutine lamf_rfread (udesc, buffer, inbytes, outbytes, ierror)
<type> buffer(*)
integer udesc, inbytes, outbytes, ierror
```

## Description

These functions provide access to underlying POSIX functions, ***[read](https://linux.die.net/man/2/read)** (2)* and ***[write](https://linux.die.net/man/2/write)** (2)* , on any LAM node. See ***[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2)* .

The length of the caller's buffer is given in the *inbytes* argument. The actual number of bytes transferred is returned in the *outbytes* argument.

## See Also

***[lamf_rfopen](https://linux.die.net/man/2/lamf_rfopen)** (2)* , ***[lamf_rfclose](https://linux.die.net/man/2/lamf_rfclose)** (2)*