---
title: "getsockopt(3): socket options - Linux man page"
source: "https://linux.die.net/man/3/getsockopt"
---

# getsockopt(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

getsockopt - get the socket options

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://imagesnep.admaster.cc/ML/6bde742944f7357073c9fb53bce0a813__scv1__622x368.webp)### This 12-Minute “Trick” Relieves Shoulder Pain For GoodShoulder Relief News](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=e6f557a4ff1472ba454a96953d95ea62&acid=35131&data=TriwFYNgNgEh41cQtjwVC4O2Xk7cBvIadxnGfUz4JEVtv-XxqvIU83SPDp6rAMNTs_RU_jBngghJRvUBHKYARACvQCgl7lmntXQckoJ1GtrP5YQ9TAFXgo8Z4cknocL5YSW3y1mn0K9lJNmfo6jYkbqmGVv2lG4jhzkJ9Jxl9jjahWasm116yu3ei0HjZsRpMN6RcJxiLzyWmwyZEALwa6txw8knmEI2xdYthE8f3YC30EcCfk9WurDiIEup_F0-o7JuGFZfHyaN_tGeELjjzmSWbcX1UBHg6nc8-BSTvD-9_H4ZofGmUqQnS1N2H_9G_vYVFxpGV406CKWZ_LWfMS7AdZ0ZURjqxsGNYuz4XwvCQPryyoAK4IfyAPlfd1ZpvQA_9EKdC5iaBmVsS1sFxagL-NQmqL-HUEkHth79l3AT6Ip-WvMO-gS2SHm2zsO2J5bHaSe4T-R36u0oLtYnSNmZ27bCz1QmHDIRMHD_W8d7RubkC1unbIk74wPg-D3cggiFj2I8H9QmM-4ryZuo7s1z3SszGEcaB-yztAXM15HSrHACxIY-TCi57gz6BMifeTrvHu9jTdsgR7uZjl40E3WhV6eq5WxbcxLWz_hkN77WAk9glB_XFxyc5lE8wzaDWRd5o2AZFunftibSMarSAcs4UIlJdeRiEfUFWcfB-APGkkfxtyn2ifXlsAXEwoHoAfLmBcNp6APXbZFI8_UvST5UdrUKVLa_mW-RVWlqaj8lO6DPHLPD6lkL14l9kqIG1xnpiK8bvOYU5zeg8ZzSh8PCpnwnc-huNBsICjygLT_ceab_9MERpWR42Y4nBsv2q-7xwWZBKE154hTNdJYS4o9CKigTB0PEg7BKR45kbwZtQnFg4Y92X1IVVara5iczukIW-mliVOYSOZPTSLQjlSbMue3W1sFCVU8kOjH6NwJXB8YNvQRCjK4HuVR-xrVGyqNTVKldlqbpqrpMji5htZ4rDz5TcqWHssxG4AIjCQPeLJGKAVqi_uJwhC9uWzx0HoqFO3gDg1FEXcSeKnuvtd453yhMGsc0pIVKrZcbcK4alLO8z7VuHQTn85JRCKeIeKKuFl0pf0kYDg1sC7ATDQKWUBaczf-dO6RsnYu5PnBe5ta5kJLNixP-SFudsqzkcTGDn4Nx4xwa3hCklOg4Pp1B7KGwEHk2v3CI8BMsKgaS7Ue5r9fFl-TabLbJiihhhK-3vmOHjLFqedron8kklqggi4lhwp7oN64vDp4xyoCcrPlnedKFJ5eAE3-CU_rQgDfrl8JIR7EE1O6XERyT1DzElq6hCPDz9zG-zjqeQhnvvXddMXuAnzY8QeXdXGRBgC9RnN1uD8eBNxEcxJpeGn2FOkx64czyaESaaDJjqYp_XNKmMfHdEkXrUusTihR7BIwsx49lvePCB4iW9SB-VuyyRqdwirDVw7wdsqufsaNmJwkbUfuZOjfpuxmm1MgHYpgmAYZlCTpyfXFbBYgfywUNMcf3eSjrpaU_-Zr9qrtnSAFgMlAE9AWZRCCocvhZOaxQB8DQl064RVaUiq2MJyL39sjyhi0G_PdFBxW_CM7EuPcTB6YeZKOMOA1p59cE7aEjrmJeuh9l569MmWhiWLwbn7VU_OvVXC2eWIkuiDcqgDCobSw77mABuXOQDZgheSJiI1Kl07ViFBRjE1dvqTvZd_d250TJhk-gf62HwEycuZpAgSsvr7kORYAOy8WdXUx9ia5tT60eLQSvWcDefXZdqP-9vcxOXPkMnALYq_GcAdHemMcINHWy_Rae9iaG3WMV6cp_feags6Bhuxlj9R_6Al5ilcDYrtfvCf9yDSLuBEU45K7xkUU987gob7YyKv4ZAaHfrWrkYF_BYNnqd6X8Ct2xIl3ZwYkB4q1YbsSHNW8QHJSQ5Z7lKN4i0l3FAxEGIx5JsFvy3gemv2FsxXl1m7Vcfmv_8xhho6LJCDTcuGjP07zjtTaWI_PSIi9z5qMbIEpGNuzE9VCaTS7zONR31IkmN2buD0K62I0H1cSQaisHWLPJeDW60cT081g55eqLPBI-q2qp2iu8Bswr2CfuYBVxs7MmAaanZxL2Ts04GAtKlczG_pkHWglbqqazJiZXInOnK-ClzdwK7hdg8P0a8hxFtIHoQWQPF7C8b7KE0Bjil9daQpnpt7xo1gDVmJSzrFFR9ySeFWnQXwuZj_uB4x9SzihwXJnEtw95qXwot_YOLaQm2UtIuWVXZCjOit_wrm1_MPJ1duaLCxoacA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.01942&tid=82&gprice=fe6AshOkGcEzZftItiGFzamSPJgvgxkEXlY80s3OtHE&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCu7lcWn4CaqHCA47K998P2Zmm8AGltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTMAU_QNJsq3rNG2WBcNUBPGMx29sK10fcxY4D90dg73jWbPE4Lm8pKVGjXEKiTfOfhk0htst30ECJ83R98tN2SJRJP3wbexnYbUeHlT-xu_MTLWu5enqGHuM-wegme1du2VINerWcLtJNDmFDKL-rBTYGCfwCjLuNJ2640FaCYr9W8FAbyE_MMIaNhARXd_tqtyoWYCJv2MmRsrFtcTDgJhdi3z-9XGaskq89BB_RzOg_nX9YN-TLRV5MOsZzyvXch5reALoJO4Bcc-B8JwIAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WJu85uPIspQD-gsCCAGADAGqDQJVU-oNEwja3ObjyLKUAxUO5f0FHdmMCR6IDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCe-nxksHsM1AEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_3GNTSEHDVBNOQNwr6V_V85mRvhDQ%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=e6f557a4ff1472ba454a96953d95ea62&acid=35131&data=o0dkwTHv2h_whW0-5Mb9kI0Eoan9SxvBEA6YnfpR5tZkXOvN95LvmASXai-BVtbtxWckJGlGLjzGi9vYUP7QQfotLpoaKWZ09SCWmUDsG9ZI3RKqOk9IT_8uOpvbUrSemHjzDZjsq5e0jubvWwL40jfMKCbGg-9d9J4Eiialt6veMe1cSD7JWan819VrwxjySIlwLgiF0-SvkFmJiyhu-Mj3XX_fwB1TyVuwvjgflcEV6dxtspODq5iTSUQasfRBktMZzaAwqesh9EbFGvtCSlRmDo4cDtMNtrQO6JMxnDu4uENti0DLmf0gRd3TIthI-1msZgp-q0ZI4YJSqR3OmxgSunjL-o7XCs3adxCF88gPrtOlW2zaNagF236KrWMPHBCs0pKAUKSd2Hw4Jgu9NE2tPlzSc9mKUwVgZfH-dv6wIgD3Fy_jeb0UV9fThUeb_11ilab9mcsUzPrIxWAg-0HNblkF99tbeJxtIfSKMCynCUwYt2K8RCbCpr5BbhoBDgw6jyvK8kYAt5o66j3vg-JN58_zdZy8u4S3WY7qPKqj0hKuFIJ_Plj6DZ7YjuxGGGp5WuHOxcu_cRGH5lq2Mdwxo_otsge3rkVicnnaUAYor7Tre48dVaUjMNa-HLwxSxHQqhdvYXk8vg0hwrNdBTeQCexOrNCMRZy18LxWekOgjmSB1um3FUXOmTz3aD0OUPTM9X6ysOjUhM_SWCJM9UQcd9Mjxn5kfearWZeNreTH5EMVFqyNzeCbfQoK7vUR9LHKZNeRR_dW_i_2kS9V9NfiDGcpu3cqCgZSgqRxjWxvW1JwDTooGMes1pJeF_HmE2FGRApsVQ259SMBEsvboyJgXwsCJgSCAGStNiY3du53smv3V3YgRC5DWMu-x6tWNQoGGbk6ET7uFXtooF2GoqDxcCE9H5mzZ8bJ1g7EVP1S2qjDg0lOij17P2Ta59LCoTpa-PrlMqvZj0xOGrGcVblw6ZY-dBaF_P30Q87dTpKWyuyn7yasjKVU1t_21oMZWKmhRx_Dh_70yFUSOIMv3haqdDXY3i2fVeBwRNLsWvo4l7xLCOoOzmRt_coyKt-7N6yaLHpmTAHOvewrsc_Mzbo2vhr9QfgLJ7QvoMVxKCwcui9iAhYYxsYJbFtdQ3hqHmektvdJfQ31-Ys59tN76ybdndAzwfvJynPbqTOQYF06B_3weZvVrP2us9kDqgEBxqmgtUgtmK2WiKUVk3Ab_pu0cwR0WcwzNHWNUbKg1MZD1-bhedVmXrOBySD3DCO1xTr6kYF2wUBHH6Ac3qneCmZ6D81hWALJbkXOr_7HyEJW1nqe1ylHqHvnNV73x9eetoq8Bj3NKZLkp7zaUlDkuDw6bvCeLuWlAKHZzrS5gWObz2seRKD6hg3FQqNhay-NDndEg9tVafvDheskWPo4ekRXy7BnYkAZBLvxvpvXWqWTcTtNtuZADWU0W5ac4gJ8_1g4dwgnx-4K2G9-9_Q_NxYdutNEnHsZUyd_90nFFICsYQ-Mt4Zsap2Tb-BMY25eyyjecC2HDwGzgZ7hkjt-vfjhJb8W0Yh7iyJ0KDWCTO9KlKV8rOaAA7YPaYkjFCSgXJs2aNL18Jfxvt3663uCZwtgOGe1mXN7qTs1m3wgzCfGyuNI87Wbi5uw2ZmQE335APoUFT-OXM4RVtK5H_TMkUZI8fg0N1eNwonBw5ieQAl1iLgmMndwnbrJt1jKX1OI&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.01942&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTYneBCnuK_3q6rmOxAYExPVKv1S5E0hvSC8cWZ-6Xiuk0hkE4uYpoj83NxWbJmUz5yz9yN7WGV8PLqhgcdHUYiFnLNPw)

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>  
**

int getsockopt(int *socket* **, int** *level* **, int** *option_name,* **  
** void *restrict *option_value* **, socklen_t *restrict** *option_len* **);  
**

## Description

The *getsockopt* () function manipulates options associated with a socket.

The *getsockopt* () function shall retrieve the value for the option specified by the *option_name* argument for the socket specified by the *socket* argument. If the size of the option value is greater than *option_len* , the value stored in the object pointed to by the *option_value* argument shall be silently truncated. Otherwise, the object pointed to by the *option_len* argument shall be modified to indicate the actual length of the value.

The *level* argument specifies the protocol level at which the option resides. To retrieve options at the socket level, specify the *level* argument as SOL_SOCKET. To retrieve options at other levels, supply the appropriate level identifier for the protocol controlling the option. For example, to indicate that an option is interpreted by the TCP (Transmission Control Protocol), set *level* to IPPROTO_TCP as defined in the *<[netinet/in.h](https://linux.die.net/include/netinet/in.h)>* header.

The socket in use may require the process to have appropriate privileges to use the *getsockopt* () function.

The *option_name* argument specifies a single option to be retrieved. It can be one of the following values defined in *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* :

SO_DEBUG
: Reports whether debugging information is being recorded. This option shall store an **int** value. This is a Boolean option.

SO_ACCEPTCONN
: Reports whether socket listening is enabled. This option shall store an **int** value. This is a Boolean option.

SO_BROADCAST
: Reports whether transmission of broadcast messages is supported, if this is supported by the protocol. This option shall store an **int** value. This is a Boolean option.

SO_REUSEADDR
: Reports whether the rules used in validating addresses supplied to *bind* () should allow reuse of local addresses, if this is supported by the protocol. This option shall store an **int** value. This is a Boolean option.

SO_KEEPALIVE
: Reports whether connections are kept active with periodic transmission of messages, if this is supported by the protocol.

If the connected socket fails to respond to these messages, the connection shall be broken and threads writing to that socket shall be notified with a SIGPIPE signal. This option shall store an **int** value. This is a Boolean option.

SO_LINGER
: Reports whether the socket lingers on *close* () if data is present. If SO_LINGER is set, the system blocks the process during *close* () until it can transmit the data or until the end of the interval indicated by the *l_linger* member, whichever comes first. If SO_LINGER is not specified, and *close* () is issued, the system handles the call in a way that allows the process to continue as quickly as possible. This option shall store a **linger** structure.

SO_OOBINLINE
: Reports whether the socket leaves received out-of-band data (data marked urgent) inline. This option shall store an **int** value. This is a Boolean option.

SO_SNDBUF
: Reports send buffer size information. This option shall store an **int** value.

SO_RCVBUF
: Reports receive buffer size information. This option shall store an **int** value.

SO_ERROR
: Reports information about error status and clears it. This option shall store an **int** value.

SO_TYPE
: Reports the socket type. This option shall store an **int** value. Socket types are described in *Socket Types* .

SO_DONTROUTE
: Reports whether outgoing messages bypass the standard routing facilities. The destination shall be on a directly-connected network, and messages are directed to the appropriate network interface according to the destination address. The effect, if any, of this option depends on what protocol is in use. This option shall store an **int** value. This is a Boolean option.

SO_RCVLOWAT
: Reports the minimum number of bytes to process for socket input operations. The default value for SO_RCVLOWAT is 1. If SO_RCVLOWAT is set to a larger value, blocking receive calls normally wait until they have received the smaller of the low water mark value or the requested amount. (They may return less than the low water mark if an error occurs, a signal is caught, or the type of data next in the receive queue is different from that returned; for example, out-of-band data.) This option shall store an **int** value. Note that not all implementations allow this option to be retrieved.

SO_RCVTIMEO
: Reports the timeout value for input operations. This option shall store a **timeval** structure with the number of seconds and microseconds specifying the limit on how long to wait for an input operation to complete. If a receive operation has blocked for this much time without receiving additional data, it shall return with a partial count or *errno* set to [EAGAIN] or [EWOULDBLOCK] if no data was received. The default for this option is zero, which indicates that a receive operation shall not time out. Note that not all implementations allow this option to be retrieved.

SO_SNDLOWAT
: Reports the minimum number of bytes to process for socket output operations. Non-blocking output operations shall process no data if flow control does not allow the smaller of the send low water mark value or the entire request to be processed. This option shall store an **int** value. Note that not all implementations allow this option to be retrieved.

SO_SNDTIMEO
: Reports the timeout value specifying the amount of time that an output function blocks because flow control prevents data from being sent. If a send operation has blocked for this time, it shall return with a partial count or with *errno* set to [EAGAIN] or [EWOULDBLOCK] if no data was sent. The default for this option is zero, which indicates that a send operation shall not time out. The option shall store a **timeval** structure. Note that not all implementations allow this option to be retrieved.

For Boolean options, a zero value indicates that the option is disabled and a non-zero value indicates that the option is enabled.

## Return Value

Upon successful completion, *getsockopt* () shall return 0; otherwise, -1 shall be returned and *errno* set to indicate the error.

## Errors

The *getsockopt* () function shall fail if:

**EBADF**
: The *socket* argument is not a valid file descriptor.

**EINVAL**
: The specified option is invalid at the specified socket level.

**ENOPROTOOPT**
: 
  The option is not supported by the protocol.

**ENOTSOCK**
: The *socket* argument does not refer to a socket.

The *getsockopt* () function may fail if:

**EACCES**
: The calling process does not have the appropriate privileges.

**EINVAL**
: The socket has been shut down.

**ENOBUFS**
: Insufficient resources are available in the system to complete the function.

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

*bind* (), *close* (), *endprotoent* (), *setsockopt* (), *socket* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* , *<[netinet/in.h](https://linux.die.net/include/netinet/in.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) . '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Play for free in your browser !](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=bfbdc861cdf11d2fa059b448846149c2&acid=30919&data=gOPXstcI6JnzxIK63PZwtnH1YxYXYqctLIsJZga-lNUfFhMzqnCTa8gmEz13lYmBUuibb7XV_V-DpeancsTkThn5ps6LpqQur-wMgqljp5BxuY0kb6qeRrnhtESkyOKzyj_6C9Djeyb3wG8JnjTxPOJlKe8jcsqELfDlaYkC1pn0tk0grh8IQDdV2GPtQIbDf4oaKkFddZmXpYoH5aqV7w6eMnGRE2JxpjAjxcNcL4EfyA06ZVXM15LBCnEp8pEm_YBwJKbOGkQTGKayCQGCyIl74MVwogEae4ekq5URLhAdp39ChQyiLVjBRC2owNgoxhrWSxsyE6J-dNuPIIln67UGuhobSpL4q9aLWU1ELucUQzIpShAulaFB5rnvn9lEyfzHQcVh_15xrXj_sRQ6tR9P39YDk0AQrPJLIeYpE-eEqSpzXv7n_LT2tYGXD_z-CUJClyWMPHgvfwR7LBuxg3igxa2u1AQUUeleBWSCcRoRBkymb1vCoysC6YBLMBW3n1U0Fkdq-3VxvXjaKeWiak0WzE1YThktnJEzKuKAHlBdCgg69J7cyO_WWhiWrp61YEkQQC0MsaxACGCvlacIHooLGZWis0iXxfm83Ln1zz3rc268Bq456fZYEf42Uh3ix_rCNL_9JhJPE7uuJQMMZhAx9s5xajvn1DyEvP1OIljbxd-4CCY2XoA5wGa2l1wWSX0SKIzq7yLq73DqZvoeqz8qj1Nw9IfHFmcsmlAEl1o066NU8CNvWVVvVVop0gPNoNlTxp7lrX17InfFTUb5_jUq-aOReLUTDTYcRNWPc1mXLR5blCvpNi7TE83he4sFlnM3GhC9j4grMvtafZnZdaArP0D8F2rgbm3ek_IAz_EEyuZxn3kU8KrPDl73waGpctpyvOSKOXX0v_XG-24O_SDlrPNM2KXCRAErp8OZxFU3u2N69hJAQl59LUn2_RNzbB8z5Gek89Er8v8yQHQzlVLoTZxXtkM6pR6DCujJfncyIKeP0oVluZ1YfjnhfLvOTIbsoDt0h38qIGzF5MKtWx5m5sSSRsPkRCfdb-Qa_L8ozbA34O3A7VIO9ONTFDAlpqhX_eAaAW_1o8ydfSreF8XtUap8Nb-R0-1dDeubuRcTISKFuVO_0KuY8tFqUe6nf2pED1kRDY4GbUkqUQDVi4jmiwh2XKDF6qXY3tT5csMO7bmidhwfyHPaiHbxfwIFfCaJlngLP6Vc7PPjxjcWY3t3JxncPri9HNXOBqSlrwbWtJau_yeBQoPrNX1naI1cudEBmWmcVjKMOb1fz2Wc3dQA3HH_JlZcn2lBtKaXf8nC56XuG30oZRfDIKZT629anOogCC6oyTKY5pU5mp7pm2GSOYQ3IxeHixvcOSXvhoo9D_hARmq_DgiJM1H_DLkB-Rbtyxz-HN5_JlssgUtMI90oBNK6TrAYvvRQa6KtduUctGGQERMZ9ipLQZWDMrgWDxJiLti_Bvh1gdlbpXNMb8BEUiimN050cM_0u4PB18Mu8qzib-Dg9F6nsjA39J0lTX3BT8ZrCYi5GBVxnsqKCdwWQkE8V4XUw6ZCGOuDhOPJGUqTSu1mAaPLbZhi2tPp2ivKNvUSmud79EppjfY2JOYaYT8GqaG0-NlihK1MSCqmj83kEoT0mnAyp4AULPbgcoHXrMV9Ep48CG-6PCpma1ULAgIfXmm82L3HeVZYxTLVetZZqmloUjQqUD57le0uC1trGitKBiBZkl1CcLszqlVJHrJzvrYB18P_qSkRUP3_XlbJjDiXoZQrrC-qfIhv58YBOa5teNiSw1n5C7DAZyOmBNel6qezm-epYD8AKUI76P5gHhbXmRkv2vK6ykq_Q0cW2zsk6d2DxaPzLvwLOOYKNlTFJC_UxAXuMKt0Mtn_3PMkGlkAbnmqdCRR5e5KJLM52LOaRC7PxatNG1bT3yIKOA35iGc7ZG4yW5hSxNSbbPCAxWOZuUxp0tU2auE_ojaHMzmW4yThfvzTzc0lBNDDD1HKtsjLTdx4Y7pXQW-pxxjIvRx2GjnzTfXwSeJnO0fQwmdqY4hiXjZd5yB4ZSWWZqiJAOz0ljZiZoIX8rEiqDmB2TMVG12A3E6HzoP_Qp1iMUaPsRORHot6yKRODcdsLY7eaAUrYSIMUJ_0FjgEQ9qMcfr_33jzQLwKv3aGpdJ6TdZWPDnZ__LueUYcr9JhpuHaUIvdHm9NUHjAyUjXdHgL1YvGKraFNf40QGnK919OVR4Npc28srpl2li0MQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.01304&tid=102&gprice=gueasWdOiwUsIkYihmkHTl_v__y6YNJyURPdfeVsNIk&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCSoNsWn4Cau_-ApCF998P-PT3oAaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTSAU_QC0_ZwHARsi0oOO5kLJ6ddeZXZju8Gh1Ch_x97RgIgwSfh0KDymcfKRZZ2IqEE2v16oDnyBYgb40PO0uX3BhA5UF1HWHU3m8wC25xfwWE-2nBlm-GEtV_7UBIezM25PFTUOfAoN11nKiWWQB7F0wII5gxWo2NANwZOqC3r4W0SmtoklySGa8DsjW3a0Tnpf_f17LWeSt9OrVH-q2pBR8X8lZebbgH2QkZJ-OKEkYOC1WPqoN9elaFZJVMLn-adaeB5poKnzFv4WAzKs7h_GzRboAGnOmf4tzHooM0oAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYsvzl48iylAP6CwIIAYAMAaoNAlVT6g0TCI2a5uPIspQDFZDC_QUdePodZIgOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJR7bz_QRQxEASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_26drK_lgoQGC9AIQV1e69Uz0Pxkw%26client%3Dca-pub-5823754184406795%26adurl%3D "Play for free in your browser !")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=bfbdc861cdf11d2fa059b448846149c2&acid=30919&data=PaXnMbin84um_fE4mXss85-yj-rJs0CoFgvV-dZuDNmJiliD946zqbhtyFC2fK7z5eiUW8kFvCQKgCgDApTesgGa43a1sjucKNy7xCbGU8RZPqLATUrclbaTAWI7I-LLyvi9Q3LVNB3yzF7cF-jv-BkWe8qBwdl9YEorKWj3vpqY_N7aZ4ukHnQS-MW21OnPdaPPtUU2NlOsUdgLzg1krV4-jzMdbwsWMGOSncRZy6S6zg_JEmRTimwi89mvrneaNGGybhw2GNrmffnOEnr8CyyRQ4zs8qutOjVXI4QyhxihsZD7NoRpvYzS5sFKRiLCG6DJOO8FYC8lHwIt1DU-WOyVosrMa-H53H0WbWsQlLazfNzmTMTMpRXalF8L0vMWcCIFqtV4spyM3uMLAVsJRRdRY6SGHdrji4BRQBSOTBF9aCDDVd2x83xMsHJJ0PpT6G3cQtYaE5XFvDhPQsxwspgh_63uhWiXk6GpQ_hd3dsDWTwvlWyx20KJ2MicRBi09JEdziCEzbwCd79FoiOMezvcQcPqGLT6U-ofBF--QDvEZTEuXULQ_EpfqjijiIMnXb70IcnmTOfI3m3LX8MZ6MtiUFPqxnA6EfWSvKkFBnnhbebHzmbXtUlIvy4B2lH4bSItfPSc0BcCoAPSpRVn2NFsR63-8lIthEpyulMaUafjygE1o6HY2EEAVLdEF4DeSDqih1FvF7A55BapX_J2BoGxLA9RlSNLzmMfaccX85WHKYKn2naqQ88Ah5nOhW71H5LJL3ixN5DCC3U27oU8OXMyC6ozBRq-yCi5sIybAjOpA6vm7ReKIYiWV-ZPKXZzNMaTzvm24sV5A5BKEwI4ImeybNiuj08iNnJojGIRSuufVzaODVDgk1VoQOxidMyHar_I6wurg1VGn2Xcij7aZGiOgLg4prTFf_YUVJ5uRsI6hyRZEgaUDMGkz1uJb_y7mQrESOisRTMWJ9H_GuZtv83x6O8AY4eb53Yc6IE_8RW-lIHtx74qtmJqC1gxz5TAvCFR8XfPX_9B8BViiLUzbxwpPAMtth3fB8cz03bUXlk_N5x6u-4k0JdNca1MYh2GzlKtIeDSL2AW7Fciw-212ro62ZtNQGEd9eLWvfIK5weAxxKItyzBvTgjuZHPHKP2_mbu7tjHQv-my-Jn2pmbuTSbbAywYKhqtPB1R0ZsAxLuYsFHlxrfSrefV74jDjLSvyOTzDpNe8E6LyKmu3JM1ANUjNJgnyLQSN_0jj086AWoaCzIMLbjfAkuFEr4GD3PQ3L7-F-Wv0YSqe0p8SidhFW0R09bmP8s66SmOPP8xDXA-B-YjMvltOZv0g95txUJ9jH1RDKpK2XBWrICfxzqgNYmLskl6YY6m1HIXiyJg8SBCDehdNNb1RWNxRBPWwbe9LZ9XkaNenusWrthDeLpgqzmE0rw-FTrr_j2Ejk5ZAQWkHJK9dKOifnhyVMd_2LXwKmt3yjjRTap2gwjTKI6i9bDc8f5oJLTSgRBKqBh632CwxWI37H9KRXSyQN4NZ1h2MiV-QhwO6Gvbg1BPOU60AEX1iZz6TddSXVJAx-GeX1BPezg1Eot_SmDESLr4NcOYsTukQoBFeU8qoEymIO283bZfARASGWt5ZCvqTc4WyraZUbu6brw3nEFBEG7Gyn2A12PNxBwFjkjcbkeJNM_jIdljpAniKnu-oSB5VriI5sVIxrkX7N3ZYSXLmhOBYkJn04fsRMrr1Zm0RkJfJnKkQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.01304&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTNWYI2T502MYB9ruXsoYzU1a1cIeWzZcjLpVrb0UQ5LFTS02Cd7aHQlhy1wGZVXsXAw2QhRGew28Vrlj67saXmxqjasQ)