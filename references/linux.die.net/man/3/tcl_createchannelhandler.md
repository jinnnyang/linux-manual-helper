---
title: tcl_createchannelhandler(3) - Linux man page
source: "https://linux.die.net/man/3/tcl_createchannelhandler"
---

# tcl_createchannelhandler(3) - Linux man page

## Name

Tcl_CreateChannelHandler, Tcl_DeleteChannelHandler - call a procedure when a channel becomes readable or writable

## Synopsis

```
#include <tcl.h>

 void
 Tcl_CreateChannelHandler ( channel, mask, proc, clientData )

void
 Tcl_DeleteChannelHandler ( channel, proc, clientData )
```

## Arguments

Tcl_Channel *channel* (in)

Tcl channel such as returned by **Tcl_CreateChannel** .

int *mask* (in)

Conditions under which *proc* should be called: OR-ed combination of **TCL_READABLE** , **TCL_WRITABLE** and **TCL_EXCEPTION** . Specify a zero value to temporarily disable an existing handler.

Tcl_FileProc **proc* (in)

Procedure to invoke whenever the channel indicated by *channel* meets the conditions specified by *mask* .

ClientData *clientData* (in)

Arbitrary one-word value to pass to *proc* .

_________________________________________________________________

## Description

**Tcl_CreateChannelHandler** arranges for *proc* to be called in the future whenever input or output becomes possible on the channel identified by *channel* , or whenever an exceptional condition exists for *channel* . The conditions of interest under which *proc* will be invoked are specified by the *mask* argument. See the manual entry for **fileevent** for a precise description of what it means for a channel to be readable or writable. *Proc* must conform to the following prototype:

: 
  ```
  typedef void Tcl_ChannelProc(
          ClientData  clientData ,
          int  mask );
  ```

The *clientData* argument is the same as the value passed to **Tcl_CreateChannelHandler** when the handler was created. Typically, *clientData* points to a data structure containing application-specific information about the channel. *Mask* is an integer mask indicating which of the requested conditions actually exists for the channel; it will contain a subset of the bits from the *mask* argument to **Tcl_CreateChannelHandler** when the handler was created.

Each channel handler is identified by a unique combination of *channel* , *proc* and *clientData* . There may be many handlers for a given channel as long as they do not have the same *channel* , *proc* , and *clientData* . If **Tcl_CreateChannelHandler** is invoked when there is already a handler for *channel* , *proc* , and *clientData* , then no new handler is created; instead, the *mask* is changed for the existing handler.

**Tcl_DeleteChannelHandler** deletes a channel handler identified by *channel* , *proc* and *clientData* ; if no such handler exists, the call has no effect.

Channel handlers are invoked via the Tcl event mechanism, so they are only useful in applications that are event-driven. Note also that the conditions specified in the *mask* argument to *proc* may no longer exist when *proc* is invoked: for example, if there are two handlers for **TCL_READABLE** on the same channel, the first handler could consume all of the available input so that the channel is no longer readable when the second handler is invoked. For this reason it may be useful to use nonblocking I/O on channels for which there are event handlers.

## See Also

**[notifier](https://linux.die.net/man/3/notifier)** (3), **[tcl_createchannel](https://linux.die.net/man/3/tcl_createchannel)** (3), **[tcl_openfilechannel](https://linux.die.net/man/3/tcl_openfilechannel)** (3), **vwait** (n).

## Keywords

blocking, callback, channel, events, handler, nonblocking.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX7P08j_q45VB2Z9z8f9waV9OUkppPg54U7r02Gzsi_MX_t6hlKDZMDV3EAIR_XYRP0XnzTBjHRRn8VoUfX3pP4uy5O0M-eqQD_a0sprAV8Nf5bj4I5UpNZy6czq5IuymcDx_Sa3hxwvsR8uKXwKKi7YwCyi2xg1l4RX63tZj3ALpLW_MclGamOgrfTTvd3cX0cEt8xBxAPHyQQmrZeSSSM21ZcsY2DeKQw6NzmcojwjbpV4bvVRgPEbmVjnpWK6U1E1r9dTIDZj_h2PczAt31PxUjINPq3pK0RDbrpQvrApS2mBC6zr-nn8-qg87FM1ZC0CPW8qNMgRsSfU2gtsQc906OFHThFwbrekZe76MljpJDKgr-KUVwBMKGQx34syg-aeEBg82kfcV6b2VxFnT4Y2QpD24Lk0Ac0MGKEzLKTWkqCQDjmMzkl0SZjvrtapOeT0kjcxOl5E_f4ALTDv2zUqaLF9BKk4Q6pQ5l-xkG9XlKuWQe5_wHLii_4-3T3G9olwGvBHaXkgU1IzOavX3Wuv3vdiq5n2XizGUwcszPOeFdUcKBzB35zYjZRFcEsnRtQmXQh6kUsVyWQbpQwOP5y3Cnxyygib4-JUVgTGxeH4Qe7S6aLEpNV0g5ME-FtTEL_nDSernHTW94_dX98BoUbBZuhxjeBsju_ai19rOLYcX5vucXq5jv4vPGflAaKBBzL6PsHy3_u9rmQqTs90xakFkFiAws0_aaKkIIseTNA5Nz4hitLNTRyzStxu-kzaUJ8BDsffRA95TUOchUCXgJTGVp5IFQp-HykG8-8lecYzTG_wAruNdUrJszmMewgyQcAVLAA-6vfObbqbE8B0bomE01vHcy10vMExJDIiD0koIqQeNLT6GMk8_LJg-wcjXS4cL8eWlljdBQIDxd3sCT2dZp3UeFuOrzMJdhmnTTqnYm79kPP3FKm4SbODMd8K5TSd4HuGTKfqfiV-b2vi2m0WPmzOd6UrUYkzFCMBmt3_fDOGgs3jGejxp_D09iZOJKuvDnzUQc4-ipY9eT8JYUsmW4AuxIkvGhe26lI5enVxNvh6gdcAmriIL-gKXwhyRZgi4iM7I_HCTVKbgdlf0bWhyfinj7NbiqMNelFMTN4-f3rDdka4XhNKbmZsfrMwPnhN1gq4HF2jpB7KeWQyFTx3seXfJ85V199e1y3ouQ74rU5eQHWkdzpeGN3g5ZZIQdBGuTtrJ2eltt2gvv-rFmjjy4I3qQkJVV21gHHt8l1XAaF59KAOpkoB1l9oNjolVXQjCh1CLFpIJlU2r_KSf4n3GGDOe5FEUgbz1RQX9frPfUFyM78hRCWNSCzopSJM1TjG2duhiCh820VTCskEs1Iz7V0tpDlL49dGsTngeJWDrTqfOGbD83Dl4voksZg7hDD1CvP6IAn6evmCQJMU8g8uxoBpgxNrp2lYL7nQF8El_wKQ1ljpAgx1lYHXteBiH6uV-F3OWkQpBJlzTwQJBxTx5zSUE199xz7lgcBxijVM-rpL8eBTu_z_4NsIZ2QxYWd8qCI_MVSWWEnikpSjzHCndJOST1AYPImRshsWGslo9bLuXxv6zo2fAHVrXMUHd0VMlekIxfrlD8dHZxTeiynE5IVr8NPVjyIRqMBG4GeG-iMiyu6NnLWoO5RhiUkYKMKGxa__h6IyW7wDm3EWYUQcXek20n2HrOpdT1wRgzNTlQ2H_RLaEBkxUgt8Y-ZoFp9WTdjGMPx6ZjCxrF7u5HZTTD1GzLij7U0OJ_L-DEmA-iQpmJwuU1_OYZ32FACvarM9JAoBIG2xW2lwUQZN0B65rjKLiTES2JFJuWfHH6PfNsjJ9aYnAiBBK0Iq3W4DpBqfpCRB1J8p8u0_Z0ssxomKLrWhend3PSUf2N1n3Xee6iX27uSGxfSxlD5nfJrrluwTEP3xUmKAe4dTMuBt0L6LEm0V4oYAPffrErYfkfHdXtM3J2Q-uEDnJBeuvCrNHTLQMtEQMmzsCL2ZByO2jdgkpenV4L1MXXdozsngddlTkG6spQfr0lQKbge7BjWPFZZxv7DHpeQ1RikOvcLkPndwP2OWbsSKb9kkdcirzLA5Z_7vy339qoSGX7IAUJQ0RQzBSa_sQ1J3q-XUxarcgovW3HPwRs7OviN5IT-rUp5DjwIMYCuKG8fECmzYnrxUImCYhdO70XL7CFfsEt2hFUE5drrETo8FcVpZH8RGYLIzUDTa4NsYUSx4vYxP2Uer1-iJBRgo4cvNNM6AFhPu3ruCwY5nqyeyxZ3_wUKUePt_NygrWr7lcROzknm6aERb39lIV7fhwXPUw7jbVzWYKMUQFI1av5wA4K9cPXgUbayvxhftWnCIobiLRpqKXA_K_e3v3s3ZElP_lOb4ZCYG2ef_GkVPpvSl3SHNoqaclEAGUEpCReGb3n55bGbdGsggqBe0korg4P1HwPR3sTumsdUK__7k6clt9D5-6cIfA0yrcHbULod_2PaRUCB63xasJTJQ5uQH1zA5z80C59kLu6h2ws&opi=122715837)Learn moreReplayLearn more