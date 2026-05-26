---
title: "zmutex(7): working with mutexes - Linux man page"
source: "https://linux.die.net/man/7/zmutex"
---

# zmutex(7) - Linux man page

## Name

zmutex - working with mutexes

## Synopsis

```
//  Create a new mutex container
CZMQ_EXPORT zmutex_t *
    zmutex_new (void);

//  Destroy a mutex container
CZMQ_EXPORT void
    zmutex_destroy (zmutex_t **self_p);

//  Lock mutex
CZMQ_EXPORT void
    zmutex_lock (zmutex_t *self);

//  Unlock mutex
CZMQ_EXPORT void
    zmutex_unlock (zmutex_t *self);

//  Self test of this class
int
    zmutex_test (bool verbose);
```

## Description

The zmutex class provides a portable wrapper for mutexes. Please do not use this class to do multi-threading. It is for the rare case where you absolutely need thread-safe global state. This should happen in system code only. DO NOT USE THIS TO SHARE SOCKETS BETWEEN THREADS, OR DARK THINGS WILL HAPPEN TO YOUR CODE.

## Example

**From zmutex_test method** .

: 
  ```
  zmutex_t *mutex = zmutex_new ();
  zmutex_lock (mutex);
  zmutex_unlock (mutex);
  zmutex_destroy (&mutex);
  ```

## See Also

**[czmq](https://linux.die.net/man/7/czmq)** (7)

## Authors

The CZMQ manual was written by Pieter Hintjens< **[ph@imatix.com](mailto:ph@imatix.com)** [1] >.

## Resources

Main web site: **[http://czmq.zeromq.org/](http://czmq.zeromq.org/)**

Report bugs to the 0MQ development mailing list: < **[zeromq-dev@lists.zeromq.org](mailto:zeromq-dev@lists.zeromq.org)** [2] >

## Copyright

Copyright © 1991-2010 iMatix Corporation and contributors. License LGPLv3+: GNU LGPL 3 or later < **[http://gnu.org/licenses/lgpl.html](http://gnu.org/licenses/lgpl.html)** >. This is free software: you are free to change it and redistribute it. There is NO WARRANTY, to the extent permitted by law. For details see the files COPYING and COPYING.LESSER included with the CZMQ distribution.

## Notes

1.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)

2.

[zeromq-dev@lists.zeromq.org](mailto:zeromq-dev@lists.zeromq.org)
: [mailto:zeromq-dev@lists.zeromq.org](mailto:zeromq-dev@lists.zeromq.org)