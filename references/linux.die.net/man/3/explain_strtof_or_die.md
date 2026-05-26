---
title: explain_strtof_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_strtof_or_die"
---

# explain_strtof_or_die(3) - Linux man page

## Name

explain_strtof_or_die - convert string to number and report errors

## Synopsis

#include <libexplain/strtof.h>  
float explain_strtof_or_die(const char *nptr, char **endptr);  
float explain_strtof_on_error(const char *nptr, char **endptr))

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BftQe3hM2Wks4B2exVPygGXZ_OeKsEaN-SAIgIXsdbYfuo7Qgd4ZjyTQKt5Gi0py62gVRZH_E4qNqw9NC1r9ZqnrUa95AVk2hGxtc1eOpP1t2z1y4)[![Advertisement](https://s0.2mdn.net/simgad/12156120555578796090)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsv96tEGBsZwkwtSeaEHFEBjJJlW6OszNgHcNho_nNS00XA4CiKhbKYwq7UJroCCVRqDv6C2X_fR_DNUOCZVGw_Sn_EDCCP78gCo-lP7OduJ8c1CoaYgrPFII0c_ov5aE_1zbXyrcTkcGgpBUckQ9URW3SsfrZdFXrtJJvbTbIMdsnDGZeO742QAKCwNyDleC2GhsoFQ_WL76Ctdjfny0VOv1AKlJWvhqybr85htnutjQEaCr6JHDZvvTjXZP5Xb4G8SWYGXqMcokvgHXMvi24SgCJzffkMSb6YOHAHcQZjwvsPczb0ejCwgJ9V3cFj62JSBf3G96lTr3E3AhxKr8OzA8SBcaL2q6SQdDkQS0sEFvyf1sUsfH8t51upp-mfynU9DVwLq4E_AjQvzHPCNw-1lgmFMW3nADaJEhVSNW2VPKvcgzoqs6-sza-KBu1PB57HWKvSNri98fkK5TQJdX0rWgLXjGvCpR1KK4dopWzOvpvioOen81sfeEkPvKQXT9SdtTTkt-DvbMdhamccYNEXpVMx61HQcLHUWJQpkYXdLk6bMNYLQU1nWv16y-F3t6RUVGmAFgWz8Cc669umIxHwPnrs6OIgNgmId_D14ZfnICUgc9qEludfF2rnEUOj-IJnT0PHFvN_eEYZ8KuO3VgE9A0yuDQhrHGkcTKrp-R-rqMGVF9Lu7q9ZHedHBMb8Lv8PzW0uaWnxGvwYIIRmjqypb4NPuw5jZwFtA9y08tA3NtTSMCqfmpxCmAxe7TTd5lPUC7OqvPePIbZtz3lajp806SjXh6gaEUwr5fyi3SPaVLuypf3oKN5R7JjKbksuYRXdtQ51_Fyk8qs8FPd1mWjQ4Qk9nVKkTMgcciz7lguO0vK3Wuhlp9cO9vHmgOY90xTj2pDmV0_a3Z77pmSXgq0wAMaNrEV0PRqnqSKkZ01TO092WXxsMdMB1l0mvCxqNcQEzmmFKGmcS-Sj4hgAOq4nTzxVsTvHFJ9VFXduSPpk8i5VP_BvMTi12MQDGnVpdvhBIUk6JIOwKsXGSdVoX4r3fjWqbuG5XcswTtsbv6ZlprsjAUMgRXftJmpZOZq64kj63hDL9TtznxXnHHFJB-rHokCqk6O2ANa7iuf_AuiFxRO4ELk2aVOPGOaB84y6IGtpK-qYpgQ-TanHLsOADaFpzyk3NAyfGTd_WjE4-6Q5OmtbWGi3mr1NArgseh11n3h8V6RLbmegNXtcCA9AXukfaxwLsw6j-N9ni5X5T_jlE5JtL6JgqZhxIlee0rWP49blQs0oP_zqzttmlykNLpqyHRyWChgRw7zrMORkTKe0KiqzzTqYFyORjiM1f_derbj6dHrCmMy8UaWwv9EbJnU7q2mxgzpzvxa7Jo66htckR0lWGscck-ZvwM1rAWAMv1g6lsBfs5VtyU1e-u3KX3Vw9hwhE5rhAWW3KORJpPx9J0G5lHRS_r5KT79xDTeaIP_sVyR6VMmJuxvFYRq9DThnlkYvfptCFY4ZlJoOexn3v78V_o4QlI0krVePQ6eUOjDLLqKNfEky6OW7TNfvogEeety9WnHW-FAOF0s2HwxSlPfTiCTN66DqEhqC5_r4zeLQnO31yG7pUt8HWd1YmLVM5Hb3x86gQdH5H54fioS3zbDnLxDBRqSs0URZOwwI8SeYsXuClyKEaHQCVk3v3WOBP8x6oSc9sZ7p30lTGowpgAtHsC4&sai=AMfl-YSDOLxhF3cxpxnNMhG7jG-7J9DJ9eBEGZVfjsynrzdkRndJPxjl36b0x1SI7sKNfN_G8z-7RYjNn7Z2A8SsGtpuVCtOzCFDjHxl7eJkaUC_RZW7DDh0tJZkt7HqWucgabENAGrMbbvn7L402qgwrpLaTAlqf1qHAJcEpyRfs7-S1tQk-AY0m9WYelCDfmzFvhPbYI7IPG8VuVEZqchlBD6sx-3we6KetuAtUmy5lsxFswvjB13R2f6vDKJb3VIYLuy2ToTMY0KdsP_lZY0kmiCsdTXhFDLWRZcXH5E8CKwlSqmhfgRfSaczbAIK9lj3nJ4s2YKMdpshjyCpRUDyemhokDuBpmvAtaQhon5TdCXZ1sCJefUGgREQjH8zrB8PXjBO3nE0bgtZPo8eTkFYP6Vv4r2Ah98DjL4HK1ZubDkYSDOQNwJL1mM5G45biEENqfXpSzFpCXMALUMhkau8OgB8To4nvsqBwmCy2tS_7LdcXSlvEprrLCrZOXxuOI9YByEarqN-1IAYQzCKcJVUooOu9GWqd8YvIsaKp9XOz898OYX2iId0fa6gskbTE1YyHTSAPOs4gh9jhYhVP-yMviKbPSnZNzzz1EfRVPxd9FxpP_NXaznChBMb7IbCLmz16oDBQWsOAuW6MhCYQ65J7nIsf_9Dv2jkrvMlU0drhkbthhpxCTwdLzsRnVGCrsdr7qytIhhkAS-AG2c7tleAkuARZfXYdn0F3POML8fYxYYZxN2TKa5BlYXE&sig=Cg0ArKJSzMp90gOBsTaY&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXHdiyYm9F68uN5Mh7tAuzMr22Es6PND1N10DWNKKeMRvz_FyY6oL38Q7KszYXs1fHthlw2M_4yIyCwNAKD4MMhBxS9r58GUfYGRGAvfQDsfoSf9zr34FjA8hv_bK-13jBg3ZS1IQ95ptuY-KrjgpUwNQVk5Cq8QJWToMhBTBHLCGVkwynQJaVyxETiqQRCC3I1PdUnU36PI30Pel23VFh1bUHsvS9Ng5bJfTiLgkMyRWDikgggfcfztMHQrn_djFhr-DRIgATQ7o5wA_muspqsXHm5UHdxVXz046LiTCXRRVa_LPNZO306oGJCj2EyrHCqcm-bqdcr-PK6dqVYvt9SKRTWCcjdqjZ7_zuGgvZlmDntSwp877-3RNIfoS7uPxCXyznN3Up50ObDdLrw-4J1VFMYdqNTRgfDBgYVLPNB1yjYzOOQRdV9Hs9-mstLhP9P1__UmVgkTG5Ufgy6tpKbrzfTrpt6a2qF09NLKjgffe2E4xJK8ZHQJlTsdobl0Xcwy-R4SoRPQpiW1yzpuTbnXZ1HBVsihw22CbIAVSKhiAltiW85A_Fj7I0MyMYxv2qjuIy3kJ_7WAI4cvt2xLkc5SekPeM-R20goyBV6E_dgZqHMfd7mTYicyS6obBU_Bg8GiCYkyPN4HnT4J5GbsllxBEkuJmQsFoMZdCiv-p4P-RRfVCEsoEKY5MzjnEGdYsocqnOOaqBW2dlF6T2KPkCTDbzGzA7g4AGxjdS-hrOs62Tp-DABPO0brNsNRzts7nmvU4TJ0d_UV8Mo-JxLQAVF4QJ5JN5H1WlHaSwodB1hHrNIq3IGaxodTvHLLnRUdB9jszlTAoW5uXmgB2VsB1S_VvA0SsnC3_vgGgDVCFi85jrLF_h6LhJ8sFIdh0qRMMsFQ7DkCx5YClvdkb-RTYiaGH5ohW3G5X1usCoucm88SLVnXWhTjAsZBUsJj7M_qtM7aN4N4mwiYtakzB3i91ikUiPUlvz16o4nmcBEckhb7xHzv0-nQJ1-Mn4bxEw64MWcoQHuWKKd1v8-eVfdXoc5OvOO14buyarcYGDijN79vijMDVC54jS7KNyGAJGPVv5OMvllJo7yReSwQkByMexVZP727sYIolMqtm-Ldhs2p6OlntyIFFr9GEpnqnd2pu9deXndXBrF5j2F7pVTE88i5UBw5wV-Dm8AjKGC5nOyAs_kOQcA7NmEJmUBbka8f8OSEzm2PFuqgSEDSfKrFVsWgfh8UJNpX2nh_K7vbb3rNHXvvOab67c_CfOIfk0wewSI6xW17VNfA_2TX5g9i6FzwHJApMyEOKYnLmQP8--gP83XF1by2imhjI2OhR0BQa4tD-n4OP-b-44Ba019JsqVHZSSpIWonNkuYF_d6OJ_SwEVbTa9m0bGrmm_8Jl_mA6AwUSHoUEINnZb4UTY_r_jlrLr6oFg3PhvQW8vPuB2zskx7GXXpEwJ4SaUom0OH9SkD5688xmvqdblhJpRm2CYLznz57Rz6oqaeMy58tfbT66gDsX5PqJo9vB6ecOnYJKM6m_3zlXCaGPJ3rZaEPlDdpE2BmdmLH8Z0TZke5aay-WcaVZvBMoquR0xHTiHXyyLOtX7JyUxOsplLy-7GZykRVIpr3bZo6ML5FPVnOl1J0c0TdKhhb4qh0QZARynAvfj7Ig32_J4YSNrN4nWv7C7LOgSTi8TFVzsc-KDWJ3ziaSxSA6uVHiAmaALUwudSSFVNeiFt-2ZGtp0aBBaWY6E75QM5KYsWrmqsdAa6Vv0oex-XePkyX5E3rKn-3ZV5YDxkk-tCKzDtqCw4jgkZIdtvIvALv9eLI3iK4C63fpXFSsMzGrD6V4RgqJPa7qHcUpbTTw3QjZYUoLuKl1WSEkMxkBM4XodvBVWBdTFVzJM9jUDiuqHdd1ze33l8A1MNIrIg5kCxuqaLnPDUA1S3ukQi4uk3imX9aVUKyDEOqxL--ybHg6FkTRZl5awQgE_TS3ICR0erb59_HrSFyjffgP0WvN4csmGSnRwef-Ty_Grb_gq_7wZxrp2pyvS0c3P0Lbci-Xs8NqnQTYxQaCguoBF_Ha5EsZD2hZGA5BleWe3mbMpe7LIHR1yE0VYdDccYLwNX3HfdI0XTahOAQA_i-86QZwI_fnzgPaA3HkBtCqV3Lp-Xo1QWI22pqd8KsunwaOWQIv0vs9VCxT43r8V2VwKY1zs4Fqt0pjd22r_wSCQq8ZNaIJVZAbbOVV4qr-f_UBAIV4dlkkJbQhHss0obWAt_9XJPFKwxrwi1hhiLNnwvTEz9koC31ioR0QaNlWHZSZXPKpZK_bxux43XjVLXN45lLoWg9wQPTToAKIostxzFCVC0oAhHgn)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaStsv70UCh_qinw9SLxSoeF9CTHtaWlvqs6LjLmShFI8VJq_rtDzzqB8ICnURYAw1o8Y4LahzUaJwt9G5IBnhdK5wsA6A)

The **explain_strtof_or_die** function is used to call the **[strtof](https://linux.die.net/man/3/strtof)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_strtof](https://linux.die.net/man/3/explain_strtof)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_strtof_on_error** function is used to call the **[strtof](https://linux.die.net/man/3/strtof)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_strtof](https://linux.die.net/man/3/explain_strtof)** (3) function, but still returns to the caller.

*nptr*

The nptr, exactly as to be passed to the **[strtof](https://linux.die.net/man/3/strtof)** (3) system call.

*endptr*

The endptr, exactly as to be passed to the **[strtof](https://linux.die.net/man/3/strtof)** (3) system call.

## Return Value

The **explain_strtof_or_die** function only returns on success, see **[strtof](https://linux.die.net/man/3/strtof)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_strtof_on_error** function always returns the value return by the wrapped **[strtof](https://linux.die.net/man/3/strtof)** (3) system call.

## Example

The **explain_strtof_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  float result = explain_strtof_or_die(nptr, endptr);
  ```

## See Also

**[strtof](https://linux.die.net/man/3/strtof)** (3)

: convert ASCII string to floating-point number

**[explain_strtof](https://linux.die.net/man/3/explain_strtof)** (3)
: explain **[strtof](https://linux.die.net/man/3/strtof)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)