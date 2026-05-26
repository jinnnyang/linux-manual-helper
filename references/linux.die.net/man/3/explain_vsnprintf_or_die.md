---
title: explain_vsnprintf_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_vsnprintf_or_die"
---

# explain_vsnprintf_or_die(3) - Linux man page

## Name

explain_vsnprintf_or_die - formatted output conversion and report errors

## Synopsis

#include <libexplain/vsnprintf.h>  
int explain_vsnprintf_or_die(char *data, size_t data_size, const char *format, va_list ap);  
int explain_vsnprintf_on_error(char *data, size_t data_size, const char *format, va_list ap);

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWT6xYxFV7xyELS3TC8okh-aHUOA_7a6Nt1P-JXHyd9XI2-WgiMK7PS0DHy5w0GNS0EGDye1mBKV5cTbCD37avsFmVmVYQbRtn3zXNb6p0ALwV3iUsp-O-7XMIDFzBly-2vBpjkVrhw5AHZAc69hE5xhToneW7Ri4X_7-Jyzt8JwFrqM5ueRRzihnX4T69v27PAsXr8BgM7bis4krctlUmOKZAZq5Iq8kPxL5hkZCLf-u91SY4HNtlqzB0UM57WT8vHvAolbCPXB_tAidEzJgsi6gaCT3SPNzAsh2Nq14PHvEeQ-h7sZNyATgXwopJ5_wCKTppaN2E4jOhXWSRb-aMAHrvLXFSdK6bOleTCUUFLddo6TJsJINA6AHzh2gjPFMkjUMR97BvJTJ9hpNyo_g23GD5Rg10rPeQlhevZUBzZIO2xsgsngLz0Amnv_9SstDHGAgTGlCHlXoCpFcg5-aq0d8EKlNtjIOhell42fssiiixA__i2PVhyQR7OP3mmm_lKpPN3hYFFd1LZX2lmUwxbW0trmz3hH2FzdY9k7VBRKPJnF3QUeXLtYKuh4Z5S-wOJDrhXqT9WOHnU_Vjp2QxfMmVmc_s6rB-55l8btZ3bmgTSkm7CE5IvRBlrxg_sLKPJ-yaPITJNT6P6FqwuGT0IyNuNYi0OdleGUiK9NHWPiJM_QE2_dDQ9ojFfry88slZTvdUl1sd1ogRDUW_-orzUMLa_MFn2hZvyLyuqE1ehp8zyhjVwxaOFQsJS05RYM5sDqY0vrCYzLf5Kg2ur7q4AB-BJGNkg87Q-pRb0d3rTmoXfVRdx9C4h33KqZ44cUUoRSzPdir9jDsSTv950y-6pMIH4pjJ68VRM0K16rhMZ_amMqa0iHklz4CvWW_x4lCvvqPh0loK4EnTHX6eUbMJCHOpDEMlKnyLmewAzuP1VVnAmXkCY3GfqA-MYa8axHR_6uiHKoRGb19QnUorsCYunJ4n5r0i-GeJsJaPDhvV9aJmGzqwHS73lsLbY9J6_7ocPfupWp9QGanerHsGNwAdyd8BhpV-1UV2lmywVgfkH5thqBDtNdgCxzziftlwyZockAlXV3Y2yYD6aSrVZCN7Ugr2N0NpxLxv4nFbSt9zCrNDrGida9bbVjZZtK6EmwaFJeGxS2Q2x8xrDIVR9pMGdH8Gb4vAY-5Sjul8lDXF831cLGsdMbCLef0YlXZRqqcTVPiNdqnlRLu-eeekdeT-VJkjNBn699UOn5aI1F2vmj4c8DGfBV1aEq9vD1J1JkHdVLvzSGHbF0a_odSKgn5mLuvoOy4yTM9BiPDSL6N8N_LUbrz2BC1FvULje5cesdojL6a9ZO_FxcmNuP69AhDrjovLulal3RvBl4sfaS7KIJn71rJbrxts_G_ZnhONx3lXxD2wQPM6CNWTH8TKS7qs82u_vHZ_mH9_uduCEKoPOwwbb73V8z9v7j_oKSEXkh0W88Eyklf-f9mSXGJjmx31BSx6l3hN0Wz2ZVIvCb-VFFIBBDeLmwvu0RC6mS1gav4Vm8-mPjxKlSL7nhV2gSjs-0Pefnxn3jl-i0eBiXXZXGxEB2WQkqA1kvmMPghkGVdarqsmDthHzsjfAw2PoHLBnQWiC9RT2K3PPGfmXYsv0cQWuhaDX6T6hDKVwzAO7VclaNOLBDtq6xThKxMELh-NwDzugXoGKBvbmDilk2yRxtSaBCqHInctj3rpftVUV-U04gOase6a-7W4x1Z2AClAuwO-JXX-3i7-ujJSKMgFq14JDX27iZR6-Ry-9INdwkROH_cycQcr2kTt2uo4FWRJTuaTCivbi8ULZWvJ2xM4zgrudldG8nEF8wHYyg8d5yb0rkEjAKgWu_wfbYLGf9pgrHr9-223VT2nrK0O6It0gf9HwM8uHGWvfxN3NdZXDtWGwG8yu1zorOgdkJwwJ4bcMYKhZ4IPswvyuOKq-BU6CMLEjcMcbQd-3z7UDV471PG0lxMTHmY1RDos6mVKui6bff0vzNpDqF1knWtVu17hNHJe6tslrH4BnIxZykQy2OeaDpaOJ8CPkK_72kxtR5mrY18k-JMp_vUZ2RNlB6WVB2lsbJ09hoiMTb2CJG1iAsUlelJ03d4rCKo9okTg93dvkkfUMFlbyLs0II_2Bpcs4dm1zfZ73RPVvddeZrpnfKliCFDR5G8hFCiT-0wL-1Iwr2S9pSorolvN2gHDmLnvUH4HXnNNdEw7XaSN8C6oH2H5YzqDEHdP7XNLNYegjNgIfM4SuHAQPzVKVVVHVNbGpOg_VDdQMxe0rJEJy7CTG2aX10f7jx9V7_3A00fcmBFK_CTzk64PNQe4dWGNIsiP5TpVR09faKIxqU02UWW0wevfMZzrtOeApFgdgFegSHWY9O_pN1A4wp0kwB2x2KpbDgvjh-CGbDPbJ_GZ5bGcDzpndPHVFM33JXknujzYYvgeYMX_m4BGtfntGI5g5zWrtdWszAMbGZdy8wyh8DH4w381yW_IoDF_l_PNTiGxUMkITdsmNlwLmfXnkTirqmNKPCU_txQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRjf_JWzDZcG4D4tBjbpMSAucL_Hiykkj9E2SbgtE7uqyIDwKNYvbutNacvAblj2WNzX-wnweQEgL3-iZN1de5MzEJ7zQ)

The **explain_vsnprintf_or_die** function is used to call the **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_vsnprintf](https://linux.die.net/man/3/explain_vsnprintf)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_vsnprintf_on_error** function is used to call the **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_vsnprintf](https://linux.die.net/man/3/explain_vsnprintf)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call.
*data_size*
: The data_size, exactly as to be passed to the **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call.

*format*

The format, exactly as to be passed to the **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call.

*ap*

The ap, exactly as to be passed to the **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call.

## Return Value

The **explain_vsnprintf_or_die** function only returns on success, see **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_vsnprintf_on_error** function always returns the value return by the wrapped **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) system call.

## Example

The **explain_vsnprintf_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_vsnprintf_or_die(data, data_size, format, ap);
  ```

## See Also

**[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3)

: formatted output conversion

**[explain_vsnprintf](https://linux.die.net/man/3/explain_vsnprintf)** (3)
: explain **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELO58n0ODBMJzPEU5KcIi08&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSSTBH6dbdt33P6BmqkH5w6w5JxE04FJ_bcyKzQ3mULcNnfUeEv_Y1FJ1muyW7SPWJmvnNCwlrOA5PGGfrE_O-kh2ztMg)