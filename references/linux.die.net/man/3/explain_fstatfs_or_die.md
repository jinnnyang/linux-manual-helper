---
title: explain_fstatfs_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_fstatfs_or_die"
---

# explain_fstatfs_or_die(3) - Linux man page

## Name

explain_fstatfs_or_die - get file system statistics and report errors

## Synopsis

#include <libexplain/fstatfs.h>  
void explain_fstatfs_or_die(int fildes, struct statfs *data);  
int explain_fstatfs_on_error(int fildes, struct statfs *data);

## Description

The **explain_fstatfs_or_die** function is used to call the **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fstatfs](https://linux.die.net/man/3/explain_fstatfs)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_fstatfs_on_error** function is used to call the **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_fstatfs](https://linux.die.net/man/3/explain_fstatfs)** (3) function, but still returns to the caller.

*fildes*

The fildes, exactly as to be passed to the **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) system call.

*data*

The data, exactly as to be passed to the **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) system call.

## Return Value

The **explain_fstatfs_or_die** function only returns on success, see **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_fstatfs_on_error** function always returns the value return by the wrapped **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) system call.

## Example

The **explain_fstatfs_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_fstatfs_or_die(fildes, data);
  ```

## See Also

**[fstatfs](https://linux.die.net/man/2/fstatfs)** (2)

: get file system statistics

**[explain_fstatfs](https://linux.die.net/man/3/explain_fstatfs)** (3)
: explain **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUpXoBJZWzEuJybnaOH_QrdhpB0CMPWjx9VDateLTmqPZlkiPFj-Df6h7s5HLUgaSk-6A7YoZeWI1DiBZF8LwbDA4tQL9H5z5Q4AlaYQ6pxmGkL-qyJp9NdmQQHyzz_RqCh9fztr6y5ynBG_uEDpSp6yDNxadJI9gkn0143pWn915C26My4HsN5iBxDNWYHord3dhKrbttU2TWQ13I-fz44rjHXRep3UcTkVY2W0kxut4EYY-sNacibO0FktQPzLwZjvQl1u3RdRSv4HmvcAUaGf4gNsAyUupN-b7VPMOdwgSeXOqiKCHAnuGUruoCFcL4fuxjv8dhkmxEp09ziQjOhTJyxrzYQ1OgRs_i0puKGGIia6EuZmTlx86XCAojSdzx6TQ_hZ31s96BAkCszS3Xc_yhruMS_qS2oGGLmwbSW2sefbyPqx64oX_oZbbhtT9pnuGBykNAfJe_ajE_qw8V_F15Gr1qVfKdu7nKAnAUdSZMC8Fg-q6svHJNtis8tby4-ZWhM-8BgEZS3AmWKv5P9UcX4p8w9qtAIIz-Ca9LtPbny8p2343fD7TD9i5Q_Y_s2RFrcd5CJSjWH-qjww1g5dskNfNkimuIakA1-DPOEJyYi2U0cQHB_t2-g29TlGuUaHlHPi1aB87Vhihb5r49bolkBWspa21ms1uwzOIVLVPHMS64YalwcJxbcZ8JvXudP_IFjRnEDq9pJdPK-e-7h32c_fUzC1LR_YXrKMOQkU2f_IOduXg9p0N4_OjnxKcvuPYbKBaVH083Z77UJR4lWw0s3rKKBCmG2-IRPxH6EWzEKGho-s_LIw8sNhFxtJnsQLn0WNmX1YMQt9RqNzule2aTqYS_xebcKhm1RfCK1F4cungu96t0z6kfSO6lpkfzPkSale1PCwCV3luPA4fsY8imVLgAAVKAnlmVUZOmYdcrz1otBlYdU3ZgyYa6dKD3m1reY1B-SsXaxIa-weVV6v_NUbV6ZMFuuvbm1-qvuJQZmvV5AV1KgHLproFEEITzkne_oP38S8CAC9b07cB_ZX6jl4CMmYy_Jbm3baYe10W7BK3JGdL4qvccgmHxXUv2CNwIfLTnUBNLQlpubeudANChLKfyXe6Or99SNljf8Cx8MP2lUzkl0AHZmOYdyJr4Gp55SvXzOaL7kb9SG5vY_eRMDpkPWarOKi_JvPCgMX7nrD0qYz_i6Un9NcxWXuaSjLwAjRscKUE3TRFRUoUguBHWCuoTOKmN-FUoDgx7ChhjXi5kJnfWmco-WYvX8_RPbaaNP2LNCOyVCd3DtCr_HRZmzuVydFrBGR6ZdP1xGN6zJUCFMuB0jS1RSR0Pyt5xx4hkb_R_gOTyMroG8rSPysl_QoSHLlxzcZot-36wr_2A5rIQBPqPgo8ZQe90_ajSN_xgMgHUp8a85DmYxaEy3HjiAAYM8Jns8cRLmQQ0AyQEa94bNC8jlVPISTtpuaQ8olE1mc4VGvPGm5hEkoawCkZc6ZnN7VTGai5hFV23x83PBUaWZmAaGoa96G8x89ClKz1JG5LCxIVuVpCWXie60qOijZ7mfWccmV54PY1Z9eTjq0z8EuQvY9KIxa3NqR93MP9zyVFpQXm5sS__LOzeDJ8y5qQj6Wx27sQI95MgARkB13cnyGJ7cA69FDtGniSFYiINAQMDL6WwpBDhh3Clvn7VHxKoktOWVi5d6dL-Wg3sFFDv2PanMzvJkcLqhgCpb7UHF3b_byfFxpH9D4LpXqo7NOLOurUHd2GAr87FjX0yfzC_5k5lR1Nsh45Y8FGHGTxY5t_PqtAJQwPvkHHEwQx96HpNU2H0fhf7F6F0cnuMwTcEsPqPmflYyjYkstvFwsyqUi8pWYt0Ijb2ovkktWOqMwhHZEWecyz_0ZiR9rZ2tBXTYLjc5_Z8JudtNJubqg8w6v1dNJ3cJ7uDKmfIXQre98Ge6qX6qaFzVWy0ssz18N-LkykIFiF1xE4Yrr8MkaxMLCsKLwPsOrNuQeqak7kWFJTs5-izs4cSUtyIqZJAaUEroZJPFa37y_qpagUcvL-o8Po6UIgHvK5hMr98UahsDFppgyAg7SaNBk_sxjK_id4zZD0vE3ttU-eqR0g4JWUv_5cQpj-PwRkR3t4AdAGqAQEwcbJtcbUimvn9CHC_qo5zN_cyM20I1T5VBapLNcBEXHG0GDHMTfRtDN4khKulAlbxAqnghK4YpEX4mq-uPQfiSkg4GF65jpIqi_8s82jniXjdHW2Dus3A5mckLpjsVnrkSo0ijF1rV9wWhzHSCoEdGcDG3yZJ4nV8q6yweGoYbgFiKLFnAjSDujJXUiZmq2LYwXFo9ClccmkLIt0M-QWS5htcWLhXGFXzpB7z4oXfI6Pq4Tf-94wvmPni_VU-oFMXrH4UyCfDK1KZGoGdlEnAHczsIvw3Dui2yt3JIlH0V49EgFiuTdFI8xmT1B6zjVuAjpDmM29i11ii1RW0yhVgCwXLCEuRCN7ky4OvI5DmS2wsvSF0&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSdG6-rVQYyeXzg3l8sD3r_wPLurLsE3LikkMBAjqujxdEwNrTmpmk8_J-uiX1kb9HwiuvrCSIFe70zJehc5VD4jPPk6g)