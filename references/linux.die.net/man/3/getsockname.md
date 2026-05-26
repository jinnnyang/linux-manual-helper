---
title: "getsockname(3): socket name - Linux man page"
source: "https://linux.die.net/man/3/getsockname"
---

# getsockname(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

getsockname - get the socket name

## Synopsis

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>  
**

int getsockname(int *socket* **, struct sockaddr *restrict** *address* **,  
** socklen_t *restrict *address_len* **);  
**

## Description

The *getsockname* () function shall retrieve the locally-bound name of the specified socket, store this address in the **sockaddr** structure pointed to by the *address* argument, and store the length of this address in the object pointed to by the *address_len* argument.

If the actual length of the address is greater than the length of the supplied **sockaddr** structure, the stored address shall be truncated.

If the socket has not been bound to a local name, the value stored in the object pointed to by *address* is unspecified.

## Return Value

Upon successful completion, 0 shall be returned, the *address* argument shall point to the address of the socket, and the *address_len* argument shall point to the length of the address. Otherwise, -1 shall be returned and *errno* set to indicate the error.

## Errors

The *getsockname* () function shall fail if:

**EBADF**
: The *socket* argument is not a valid file descriptor.

**ENOTSOCK**
: The *socket* argument does not refer to a socket.

**EOPNOTSUPP**
: The operation is not supported for this socket's protocol.

The *getsockname* () function may fail if:

**EINVAL**
: The socket has been shut down.

**ENOBUFS**
: Insufficient resources were available in the system to complete the function.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*accept* (), *bind* (), *getpeername* (), *socket* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) . '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=beef0cb65a12830ec33d2d2596f24c76&acid=35131&data=IOBWSCcEgzc8TWGEHk4ITwo2NuN-3_ska79uQQFNzjNdbDlO1MUxRdl0MAUKqpDa3G8rG5fbmnnC-tQ6szfB7itXS9ScW-Th0EtkbRq2ulRlqU24o-QFnpUHZvjpkQQHe2j0osgCw9j4X6dfHldzHy2jt1EGn-0A0VtbHu9qsYW3_vQ77HDc3nVRrrKUfg01MXxNsrR_ntMrPfC3JdVRSPYmApT5tyhIIq_E6RlnEfJvpT_gho-OWNtiGUqSYj8FlwQApMPVDweAQkc9yZrIV1UlAspGRJDCwDx2MatPVIm1crMBeb12eNG04weTxNd1Et2dsYl8kyT89aIsbaT6zplzKBd7YY_YANOTEimniHIdZ-R8uOqmaCNCHLlwRLFOHzNJvztVI8bE_NCHIXWFTjXgD_04vdxh31dj6V-GsXRW0vmb59R9aVINyQEDn8-9wUti8LwrsmX66kCx_t4PG2SsHghqg1wLEdthQhyRUxtU176AmoUS7r0RNtr-DkxZOG5EGVnSdfbv7B9g0IaYPYA4i8TutXX2_fNh_5hKqz-Jzr9-Pox-7nreHBPv-N290aMraaxh0XnkeTkafK9DesttdEc5U8qWPelLb27AaB-r6cLa2bhHiEPu9GKdi8qGcyOCeE6r0ptkhSv6XxxnLsz5F4N0b73QEShofMULUMEWUEOvqqbkOIDxp7vzi0TwJNzdkY16e009IHwVV3irnfByfD4d-UYX4q3a9h40ridLKaertseDs52tJORa6kRt3ic8LU8cZJhK48ZKsx0IMeB_7yavcBfXgR4ick9bA8bEz_iWYxlETPEIVXD6tdUTJy9EaM7ANc1K0LccNp-kZMQ8FMmRTs4bdjufr68tJDlD4b7pL-KpUz1Yt6e15xxr88xHLrHhKp4exWJZRV4B3gAX0pyNZq3EkajrBCoemUkR84L_uDB1L_QTd_ebe6vEXwoZ0OqVtb9ilpo29CS0Z13ele09WMt7rL1TmQU1kddUjhv6-yCjLMYO8eBH3zx0Z2Us-jYciqNQ58clraruTT3dx3ijyNaDIdia_d09QNL6odbD9Fte6lCAhKqTDKQAEgQ_xkQlN0Y0_VGF9bhIeNzJPG_adJaXa3QlTW_QjRwxy29rSmuNBWexyFSpGe888eFnSiYrz-eH-oFwCsI7PUogJqXuH4oAfs8kouX9L_ZOHziC52ylFcprobJ-WRjUyAC6oPyMm4wmZLVOUQVo1reTrrtLei4A9N4c_tXDJ-W_Fuj1wJXKHJZdQ_9VFT5UctsMhAxHq-C1ZfGDV1h1oi0zwaxtyEP7SvtRc4mUtfBco8X5JDPF0YlWQ0gHQdx2HxhMeFJl3CV2A0utumk3e5FyEmA8uO0vmS9Y62NexQ9J01XUx8G_3LaPPRHQCIl5QFTW6UqBLpl1UnYebKMLV6TZQU3FFq5wNg1jEmqpJBcVDGLfFLuYMQIHjC3Kd-wJ8DqgNOZUAtSrV5ALGUWfUU7W10O6Zi6HDlS7PyuhOiy01Lpxc1O7LmgRLg0sKGqim-SR9v2aPmm7hw2rxNusUFJl7Iaad5wBjqEFZpDVdtLCmvfHKQaYKdISFdHs28HN_R6nAYE0tdTGNH2bnMP83jIAF8TkXbMLua1Dvi976NthZcfK8Oqu_Jn6_ZjMQsVc2ctdJhgv-UBxQcxdPX46phYLuKxpLRZhVmoTVwD3P52EulFAVF5db-hgm6incAh1Jr9ckH8W6qaBa5xHkwcjNW1-vtYnxaJhW_GX-lnwoOaPgT4aGqB1i9ua5PPMIYl6u3fHB_MHF-hoBDFyPzOmc6odS3DXi37SZau8fAnuILdc9j9k8C9uUJIocAsa2tfxLicJCRP7ju3bF2CWnaqO2_uXSdXHvTHksJiq2vFNWz__ZrM-Z9c8Lpd9ljvkDgrIuw78I1qh4Qt5ZHtxmtkHEqHvaHAsLzNA1V9X9tS4cpcZscpzlZ9zq6d_iVlHi44cwvN_hRo8lRzL8rfx5OkA-0jXadO-KrWpF7D3i3o1ukkTMmbXYRrKn9XOXYSBA7-K5WHHR3_Czl_Ts0ZizigJynFz7vNWxcb9CLAHDM5fG0PA7nJACMB2wRkVPPkcS0yRb1lIUghL8VGn3us9xrW_AUnFWWCmlzCucxXXZ99grtcDV5Kvcn61h1egJJxR3b2FZY42jvj3SW9t5C93XX2iOr1kvCNfkmgNUn5ZHWs2klQfO2Ok1KNr2aXr8VBcLp3eADVB5-rWRZuVw_ZGVL85wQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016902&tid=102&gprice=KrbNiBE8y17YrOQEfLoDbUmZTaLYR9zkHzqIAE46X3Q&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCtZIMV34CatKCCJuwodAP5NWoiA2ltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSDAk_Qm1_BkffSaeP4qiQCWNO4L8fcY1M5tTR7YXVg2rBbltpgz5d8j5Wqs3o8-fZjWapN4MYt5r0I97A5zojyed7RKUJ6Ijl9nQOjMuDC-WpJmRdEqd4TIJv72PNbKsBvU2qlLyRHWPynA2I_RirYYQRXpeK0z-Sys4CwcHMZn5M0-z2erXeEPdSv_eeq5d6wyz7IdBtomG9a36gWHxt6luBrf_OqLy-gnAxeL5WdLke7ujZfkIIGHDhsQUZriBqR_RbI2bHM-Rs2Rgqqapevkjpfos6nXmvLP9J4bRpu2gBGWXbJ-PYoHAJEebBQ3Vo3SATpjIxKDUhSaAGNKU_vwX2EesCABtTqmpKQze2Z3QGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljp6rPiyLKUA_oLAggBgAwBqg0CVVPqDRMIlZG04siylAMVG1gIBB3kKgrRiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwkcL90kBgDJQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_29S9rrRtXSE6NHCbD-1FppTAUWdQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=beef0cb65a12830ec33d2d2596f24c76&acid=35131&data=WtFA5OFCkEb-YPcHB7ddWZxA3oX3-uTYvVOc6omz69F6rq9d9Q9U6w0OlZwYSNDSr3zoVvS2fpw7o4wsgYiUEQwfA0mRFyf_5M2hrRGx9D_wfcK9TysMGbVZBYormQv0pIlBw3qEJb6bwD6GUmfdKpxrtHffHru9G2pzLNkKiUNiX1zxDhP1ZKly6cq_2F1AFsQvCSr4PFp2tdaxkNt2nDqq7XwBKe7Vt1KKTBg_jjdi4eaxzeDb9Mbne6EDZNifW-1RatILHd0iBQRQY_Dvgyg1tp3Tj1Mr9OTgObDwaMz984BLVfkUbQ5x-fd8ldnD6YEYme0n7LvaGAgUzgSar_s43lI4YaXCQ73oq3m9hhhNdkO_XSFhwXAsZ1hX5tXgyPwHz2nb65QP9qPB0JJ4pLQ1SSWRkQueVnYiyrU_X97iDOHZeaNQiSdQ5hYeh0vs3bz0CiRD7_FrdsswWxyWJ3snAm75CAsJw8Vs66h_JAKBKI5pNg-lodW8MSZC2kN5qvcZmtt8jpDhtTC3RtGNbDK9U1hhAfOFwoNiyF8BveRwetO15-GzJOGMlH2i3oFm-i4dYZblTQzKg7FIOIqxtKy-eqQBwQS8ag7WIxX_Byfdupp2HXA2nmqZMDK7jhSUxf8jAYKuW3Q1uNz13kjbivh5SSwl0_MmAerJ7su5oRAas9GtQvS_Vv8NHQR-y2jDK9cBZ_HF18ho-M7rHNycatggV0amWKudOLg3WTIpKaop_G2SsfywxDVlkDRE-cnRd3S6LwQ3K1TQJ3y1SiHsGnbMG0khSR1SnrGwuVSt8dIT7icMqElej8sftzfw6ZOPbBLZCiUTOQW0qV9XegZyWctrcedLTRrqXkTOFpqG-_c1oxqqHSPCJ87TPmLeXZ68iwbAKex3tztop2lkwRtcArznuV0FcT3t_mf-iPkoWJhVrxTywoHcY_ieD8E7_O0KzN_p-bKuBRQh5YGaIPhYPiHBHdzMGb72M2bSrNUbuEodzivnU3IPd9pyIPdb1eKFyNVy8lV23JzbV91vOVfMjmoHRXMaXfmhfeTFfyGyzSxZw2DyOOv9K04u6hPlyvp3fmM5ZuKP_Rq2oKCcIjW5myqun2NNvbuqwojb15XZt9pqTOnRcqGCiqUHSwCdx0QWN80wfGJ-DSp_MScJao_9OrJ4U11CYfVUPPVAVSUHkfbmezdSCzRVg4YBBCYeIc56-MfhMTqOecD163KvjdHHLn15Q8kKEqkBb9dURrZ4UnkPgdyUGYPrTOEWCpyyhB7HbbK3bW2exNMPvgVsDWfQfIOI-L1JWDkOitByjhivhlyNDAw3EIvgdmI4E3VgpBIYZ27qToSyR3YDjrO1YjpSxITE8PG6Xu90cyIn5enOtDAlY7qz5S4aw81cmdhCd2f42Bklpwo9JuIJNceZmCihiZ1MkMCkqvVfbdvz9W9Uav7OHyKg3MnZxGwLX542Jam-Klk5x0xcgC3dWBxIfy0k3z0-OsG3HB9RqT7cu0aWBL2IneZ9ogN9iZidXszicvRm7K562JvJQkQ1gEIHvwvIhhzj-HcyHMQlp8PjruW8yU7aTggk5lJnuaCBLSaqDINqO-8eNg7igI44Bp769XFJU3Dvmoaw5z28GtJJ5XnssuBuG_Qr_VJwFbG9dg0wS2_BIDUOF_ztjOnm4x14P_vVAwH9kxK-H2NZFsSFSfef2opcwG-65Qvpt1qA5TwxQ3wnTrRkZytN3s5C3IMTvzBbaA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016902&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQXK-3KsZFuEdIWTvXa0uhjeYTGbJDm0u8WdzgOFpHGlN372Y1kMh2N_7M6L-D5UNe1zdx3V9bh8CbFGfjRIqa7yJOZaA)