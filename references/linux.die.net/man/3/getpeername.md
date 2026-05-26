---
title: "getpeername(3): name of peer socket - Linux man page"
source: "https://linux.die.net/man/3/getpeername"
---

# getpeername(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

getpeername - get the name of the peer socket

## Synopsis

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>  
**

int getpeername(int *socket* **, struct sockaddr *restrict** *address* **,  
** socklen_t *restrict *address_len* **);  
**

## Description

The *getpeername* () function shall retrieve the peer address of the specified socket, store this address in the **sockaddr** structure pointed to by the *address* argument, and store the length of this address in the object pointed to by the *address_len* argument.

If the actual length of the address is greater than the length of the supplied **sockaddr** structure, the stored address shall be truncated.

If the protocol permits connections by unbound clients, and the peer is not bound, then the value stored in the object pointed to by *address* is unspecified.

## Return Value

Upon successful completion, 0 shall be returned. Otherwise, -1 shall be returned and *errno* set to indicate the error.

## Errors

The *getpeername* () function shall fail if:

**EBADF**
: The *socket* argument is not a valid file descriptor.

**EINVAL**
: The socket has been shut down.

**ENOTCONN**
: The socket is not connected or otherwise has not had the peer pre-specified.

**ENOTSOCK**
: The *socket* argument does not refer to a socket.

**EOPNOTSUPP**
: The operation is not supported for the socket protocol.

The *getpeername* () function may fail if:

**ENOBUFS**
: Insufficient resources were available in the system to complete the call.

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

*accept* (), *bind* (), *getsockname* (), *socket* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[getpeername](https://linux.die.net/man/1/getpeername)** (1) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=50cb720f4d9b5875c886f0c6f0d450ec&acid=35131&data=wU3k-6hYms5O_3Fg1FQKxTSaqhaDYI7U7NHI87ynseD2oseU-xQmEnx7e4ViDSGZtlYoxaTNV7pXiBJrR_wQscZvxSLOjTKbVp-06dgKyI9ukYBKEIykad4I1OH7j9ZIhWj-RR4TH5UTPQcgVz3wZvXFXiJhnnr-cczsbyFFfxzzerBly4qUAjRzntfFuCa1ha3Pyhn-0Zams0lbb0UNUE_X9c-6Oqzp9s35XLQYagJ4hUph5h8v3d9W8G5LKRfL8Ew3GtMeS1YM2ayxr2g_0DN8sag4iuDBbwcyQ_fZTJaau2S9zdib9OkG9hRTcDodn-JrYthSlsC3XvXFGJgmWJmqcXHt7pDKu8W5pw2cgCtqkP5wZXAPUS3QMzVDGmO59zJiyDJtfhwCiW3tIfac-FN8MCm2ZWCcNBuZRZkDZQpkD8nta67OOHMp8vxFRDuwKLfUsch8ABkmkeFCs_pl44IlnXoFLkEfLSJ_wFXEprb2uBCnD1Gc0CyWZG3XO-zTST0M_U3dWm1rFYFvh7LWCTb_4KzTwogHyMJQNYn3FvZYisnwFkqtm7MFfbma1CYlPGXsuQQyeIGOmnbHLrafXyyf6gX0bGYd1VofYbZZqlDbhiWqTva5J-EDoxe60nqq6OB-epRrijffZPjjP54Zm4JxzimPNUPtx2npyQd7_QRvjkgs9sTpEfZKC5TV8qY9trYE64f4AO5XT4JEUlYhI9gGVTYl7VbJq2r8u_k9BNAYvZhy23kxcJ-QxFblxspFhU0IIR5p1G3snKEBo2jnypSAw6T70-KHSdUnmIyI30KXT6sJNQ9Ab_qFroBWP8TlpczUqTnvp4D3SNRaAP-QnJ4askN3zYygYE3u8OFqAW3d7zym46ybY37mNoz8HXlfCjoSuHzS16ktyCEOIsxwFipZ8eM4CUySi98DXydBfrg1rMxnShU6ksnpRzqT6bJKZtznJFUrZ3UEIZTrp5k26-lho_pyujq4lJ5ukC9mMAamGemiNH3IeKj2R69kvFDK1NYczskL9U5H009qqTpOCsU9EhQvUpfbLl7q4S-Zkdsb0S0GzGQPURlVN7P_8VLMLoSXOZleoygFiHV6CKPbd4QQ2H281OjEV0TKPGLJATS2xNUQyq_7kTnh32Iy1CiyQVOhDu6i-kvvhIyGzLd41ebnq7-Qbt8kabGDjok78dB0l5mAJ2WHf5tSd1sLdNGprOtuFxHzZXXRWjKhYxlXQvk8_5Fn1o-GglH7Nr9FWt82CTKTdDiOueb74vIl5xvm6qr3UMdoUMNCiscOFLFeVzuUMG5SYNwsux-6XTem7ymnOylgI1zHNlxUU5GaM63a0gBJXMGBNoz7P15pKmYIqWKmtU3P_MG1QoOf3dr77wZn3TSKR2UHBfuL_i-LCdqO5Gp5dSlTBhgO_5M1DgGz5XspMe9ctC7_He-tSlhCXIDhilcqp1EwCjcOtqN-7EmXAbI52_zgRq-vilr_CBvBMbC19JYfZxwfc2SVUVkmviVR6Ars_F0dpqjXaMsyLOupGsA-Egoj2rtv8zqcAcF0BAPoz64xDZXcoVB2grVFo_A6ZEgSK2T8pCJoycMywOoaQFwMm0Q8AQ17Y7dEY4mwsKUtFSA6nQre95jlhKGcKt14ap6R0uxVp_MSg_mtZHoEJ1xsfkIG80vlAFBBZum2_qLCPdTumBHhH5bfSHGLW6d9hOaMHzoAqvAtQWyoZbTHyFoCAk4PX_lLU1mQO6HIEkLNl_AlN-XhMfmIbzvMn-DuFCYK-RwKKOzfhRVZ-Ni_dqpPjrY79oyAxTUtMZjD7MviHVeXp0KaPbmWZEApNcK4IUFf5eIQglLKq4h2Ub9AN8hjF82trrQhH-DpFib2zWLTB0UN28QhfKBO432BLjuqgyS33nqG-CtuXx0OWCulUyJbsCRNNZrN4HSvN4sW5ZA7kTPe3p1od8_9wEeCtDCg5vdORCm0NS-uMkX3HmN57g9JQpqmEAeYMciEfaQMR1hQ7xgba0ylYHVnDQJjKZGmD2nCB5y4mbHYifjn9ULyZZFSnglxg9C4MGjX1u4jtrcjBlKOfLN0GV22bbNWbJYFxecmPw1NngcV410rp-Oq4Sbe1bFJ_r_g42PlQHUajKvbREqmhT7xbzp3VuEe3Q1IMxQQZu87dcR1PV9OoBCbx73-dbVEbZ23tdCu6zICesck4MorojGF8aa1-DOw7mpSJPe3m1L9bjsZRWzxj7ybiNuiYVttVCvjUOUPP12A6bve_Y1Wzu7owZUvUJ8RLomHqPezk_QLXIfKIgXh8Jg7ZVCyJHnYGNs4HdegeTY56g&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.163978&tid=102&gprice=IDxP2TNUGe-VNo2FtiCk1CCX30py83BNu_yF3apDCSM&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCFy5GOn0CapTjHPiYkPIPh7a-uQiltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSEAk_Q7bpvKrxfK09aCJVpwn0ddXwPOfV9KRemlksvmo_HaGF0vux_f2zTSXhk6Yc67ZKb41Ztnu9h_hho481U00lbCiEc31Su-CIXmJ085lfuRR2xyOOab9Oyv9EcCWkzJxgIV7wID859ktkvEiz5uJCSV2zq0m5skhzd3Tl2WJQiPXJOb5wzd5R-cSS-Kl9wbHkB5IdSPPsYamXPga0zTgE3jIh_OoKn80C5LzAL4XY3ta2Xpzzr3u7elHo3TqczVM2Ag8NVrv0s5YtUBQFIH02wDIM3RusitpAyKZW4kgsy0yUQwyhsBdrFvL5SGlXZNd1B2ki33XZ8uq1K-Us2Mhe64rrJgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY78rV2seylAP6CwIIAYAMAaoNAlVT6g0TCN_w1drHspQDFXgMRAgdB5svh4gOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJ_anx0gfW_0ASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_2f9CiidPEalxaGm4Zdxor888-GiQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=50cb720f4d9b5875c886f0c6f0d450ec&acid=35131&data=AkR3ZFyv8L56oPpO_p5fGytGB0euK2orUX77ydS21lkVHzUZW8NDZ2DAI3sEAwTCrW4a5hvwRRhuSr9VlysxvWn0UGfMsU6IT05vhVrgKcQ5xcySo7AjXv1CQc2u9vpNaRFCIjGWW_Ur3hDq0fbtBvtE0bTX6UbMEcXLJ9_ajrFh4f-Qpy07ymk59FlaRIYpJAZcvWb4rQr6GE46RfoYCqKthEFze9YiWPS0VhweuOFtqzXBzjXPTa7fAu0HYGZFenDa0tCifn8YSVDKTVMIZ-ZocNTEuy216Ja05kYnvC5OV3nQs06BO5GrQxHltugAYnh-GZqj4VW1WKDA8GXx-OtkT6CbGV8GrMSQH8x4xJ4h07UvDxyETkhpfS_Sz7F6YN9Cuq7ZtRp1lMzw4meACqyjjFg32AlhCGxjdum6nHQhmVSu8z7hn0WNDxtQWHoKlO99QCzZK7TS2LoVvvAkwxuy_EEtftL3HbDWnEWKFoRNiKKAlDJXAjFriZ9eWnoWvRio5BMZXIRBFcnqcMgSzruZDFAnaWKboKL3m3orVjV61d6t1_j6pqPcJxBYuvUyi2SvQboIpqrQt_DNwh5Hx3mTurZ0bos-SyKhqEULNEpUhSyvK54bH3aLyiSiQZwcpi3czUtnYCDBycEi3_mbqqADCMAPyRrTzNxq8ERhwCOf7jNd33bF3kasGXmTpksKSucMcnrx_LFADnUAQmlh1CDo6u_SXdGgQqUCbLqbBMhG-GSNnEi1Ai2Dri00Jq3C3tulk_RsNbOWGwVL5qOQslIsk-bebgK_eo8GGhIDmQWnnqWd6BGaJj1lifWA2VyqoybdRIbXel2W44IkYLKXjZA2JBgnwpiuADpFUL0BLi_0jucDtr7WPT6FQ0NQMRb9qt74GHmHaiyfGPW-Wqy-sXEKwQN100ZPIs1kKj-LUuwLTP5_rwJJOecXzkWULM1HXxcJI1oLM1CpWmUgsw_pKwkYy9CzBMcRjjbW-zvQF4CCZV5NRODIeyQJgDu_joKVAgsCqFM8kHLpSfanWalJ3nccOzGp7CJBCsIuOP-eE9OpE9pJNNJ-DJvSeAHjt6u2TzOetChC0QRklwUCV_KIZOyQiUiFqfXPr2C7SOStaFdHCTZyngloxILt9Oy4t-NX4vW_5AXzJUxCFrOD8GWWfpujk03VRhUawVmKnBqzs-bfzBFFsdfswsjHcjtc9dJrnWUewEbhbN__ZgHnraPNP3f6yNetUwSIuxFm1tUew7fZpptQOfHjS6ZYs4qrc7x3ZmBudDplvFU7HJOlYFnwVFbUP-E40L8aZz_q-XWae4xFYTHz1fsUGlQOO_iGHAgC7nsR3xHOFYoIsiE1tQ3HHSex_MecHjdvvkJsSIPBaPqM7gm1tWDul53mylLOd4ve1Wn-EfLftRD8O65Yl9qPy7k1ww8jxbNpjE8EmhEzo-TaGs6iJ3AyKtGq3aHdrqKtLKjkeFIQSdoJ9oiV3MKiet7kbfOzroRIA_g1mYCLLHrOnXAuVR-xpbqN7s8y7ziMkzxS1ajG9nzuafyCkRV0lSdQ_6rpp0Uh6eNRxCTObM7CWfX2EQFbjEHjQJ8_Ggk4l1OZsso9doKqCRTUV50RiFvUSvIOKWpDDzDiQ3LpxaB4z62LzBZnZn_QNusNMlcjYNTMEyH1Mx2KPAYxNZoCadN4T4lzWl-EyGuGwEPUVeGlPTUmgFux4rfuhGidp8Q1GgaZBwbKuGkjIhdHM5IqAf-_GJBPUkgiZupDiw64pUI38jKnihdCChAVHAcB8oppQHn12RhYooQ1xg3q8Sj-1w&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.163978&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSvNynH-rJwyP2MtI-ccMPAn09_nmYgrf3LG0oL5ayBD6fTYk7WHcRPzYlkNEcB9Sauovy3iKzelaPhFnaXWtSu6ucErQ)