---
title: evs_mcast_joined(3) - Linux man page
source: "https://linux.die.net/man/3/evs_mcast_joined"
---

# evs_mcast_joined(3) - Linux man page

## Name

evs_join - Multicasts to all groups joined to an handle

## Synopsis

**#include <[sys/uio.h](https://linux.die.net/include/sys/uio.h)> #include <corosync/evs.h>**

**int evs_mcast_joined(evs_handle_t** *handle* **, evs_guraantee_t** *guarantee* **, struct iovec *** *iovec* **, int** *iov_len* **);**

## Description

The **evs_mcast_joined** function is multicast a message to all the groups that have been joined with the ****[evs_join](https://linux.die.net/man/3/evs_join)** (3)** function for the argument *handle.* Messages that are sent to any of the groups joined to the parameter *handle* will be delivered to all processors in the system.

The argument *guarantee* requests a delivery guarantee for the message to be sent. The evs_guarantee_t type is defined by:

: 
  ```
  typedef enum {
  ```
: 
  EVS_TYPE_UNORDERED,
  
  /* not implemented */
  
  EVS_TYPE_FIFO, /* same as agreed */
  
  EVS_TYPE_AGREED,
  
  /* implemented */
  
  EVS_TYPE_SAFE /* not implemented */
: } evs_guarantee_t;

The meanings of the evs_guarantee_t typedef are:
**EVS_GUARANTEE_UNORDERED**
: Messages are guaranteed to be delivered, but with no particular order. This mode is unimplemented in the EVS library.

**EVS_GUARANTEE_FIFO**
: Messages are guaranteed to be delivered in first sent first delivery order from one one. In fact, this guarantee is actually the AGREED guarantee.

**EVS_GUARANTEE_AGREED**
: All processors must agree on the order of delivery. If a message is sent from two or more processors at about the same time, the delivery will occur in the same order to all processors.

**EVS_GUARANTEE_SAFE**
: All processors must agree on the order of delivery. Further all processors must have a copy of the message before any delivery takes place. This mode is unimplemented in the EVS library.

The *iovec* argument describes the scatter/gather list which is used to transmit a message. This is a standard socket structure described by:
: 
  ```
  struct iovec
  {
  ```
: 
  void *iov_base; /* Pointer to data. */
  
  unsigned int iov_len; /* Length of data. */
: };

The *iovlen* argument describes the number of entires in the *iovec* argument.

## Return Value

This call returns the EVS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[evs_overview](https://linux.die.net/man/8/evs_overview)** (8), **[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3), **[evs_finalize](https://linux.die.net/man/3/evs_finalize)** (3), **[evs_fd_get](https://linux.die.net/man/3/evs_fd_get)** (3), **[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3), **[evs_leave](https://linux.die.net/man/3/evs_leave)** (3), **[evs_join](https://linux.die.net/man/3/evs_join)** (3), **[evs_mcast_groups](https://linux.die.net/man/3/evs_mcast_groups)** (3), **[evs_membership_get](https://linux.die.net/man/3/evs_membership_get)** (3) **[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3) **[evs_context_set](https://linux.die.net/man/3/evs_context_set)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX-EmzSnvVwvma39tub0dyREaqKOIAbVPNWMX6ehwI6lX550F_aIq1ObN7Ib6QPzujA9s1rJAvEZtcCigGVwPU-SBN7zxGLo0j022vHmwbdYtZeXLgacqjifnuGAP_ToW0u8nwJvwUXXcGwxaUGuhGcmIG-KZSmuCdOtMw-354bl_lPyZ7eRudrEEw1KSnxhX19YIprdoIpuxJWWgve8KcivMljC3eLcoiAeYs79APK_IdGU_-w-hr9xaJrGT6Er3jjJpmn5hIie4v1Y5iI8irkWridZxWjAvwhfmenGzVdRORBLh1U8cLnzjbMvxvMzn4l7-H6qDOAz8G-RVPxe_IMMd8_DmG2eSJfb0HUVk3BmAQ6KdyHEnapxVYiepZr6jdiS0FJSVxmmqJMqoN_wOBhxcqP9FbJldP6Ar7f-u1y77L-GjxZqMpG-LfmF_-P5iOOVSu8uKtzJuPo_0A4xzKtsimEoDaru4lvtKnXezkKWcXPL5FCR_EMeeSolxLk6mO75zX7wbK6FcyqHom3rsLm0jspGNuA0H9DLiOtwMgx6iDhOgFtdyXy3sQgUfxFVGv80s-7dUB1cG24YeaOBFyCuieUj4luWzLcCeHhnndS3gN-mVsIPyM5DoLTApDzX0C8v4sObOLFVVdEzisk5xU1fKfHMGiMMFp4OKaySb4VqDVkFXq-5FARl0XVoJEncO0cDuFciK6E3K8FL2Dm3QMvdUSV0gZqbtDCSvaA9RMvgHosOPQHC-UKY-WEu3RPkCgB5Iulzv92QAUh36TWGq3yEMyHKL5EvK3Vmler1IPyy9Wum7zf-gdJ8TTicu0P09d4R15crXVIY2H-C94FbpJQST5SlPVWHIisSiVqvkmxE0yWBJ3H9iCZ1kmZ4Fr1qfQVfljlJdEXOoViYwH8mCNKoKRcTHsNM6pTvH2t5foo_N4OBkBFJaVSVhZBQ80bFyMtj7Lo6EbXvyhEq9og4JNYBKrMoR0PakAJskTIgEVop8JuKXDNN8zVKK62a42vGe5A-QAplrEwWWNpZXkIv-xDORW5iQZq0FoN2K2sInx9SPPE5GY3wfE0RfWtwLyi0Lz5yKJZ7yvsUM03mLTTxwASyhTDpHsdIT_k2Gpb2oa40HVxdfGJZ8tZ33Tm4Ah0opVN4cRxdj1hKGfk7Jn2x4BkQ0qx1RJ-zPLJNEs7Jgiedy4wx_a4iy0UliMpWkIdWWd_pPbaHVVFQWNpOBmgKcFrPdq15XrVXoV2O8RR2zJk5O0IClgoyg0tKlRHdlgrLXZ7IiS0JkB4qIHzLwqbfYM78CideJ_GdYEZt6KZSFyKaH0Py9vF699GeOSa9ZXWwS3U9X46aF3-R4MqAccAHIbkUTVA0eURgR6yvRnot3QQhcoLXiT8TXZKzF0RAbpLt7kDEwteOq42SrQhkJgwtn0BmJsIQsvZlNitoWtfTgHybR5xzQoQzTtEswErdFAAmkeBbLNCf36iqLamEzsaMzq4sIbD__zSLBIXtAkMrUD_ml80EcavUmbvWqS7F0iyBggJ-77gkF9hxncMB_e3QjAE2yuUTzrAaEcT-4ESqyZSUOmeld5dl9whkkj4FePJipV3CwGfgrumQOp3ZFpVsfH4Xo-E2wKEOMvyT7A0gIl0oyxskBauQ4wlXG52YeS3JHZwQTB8Zm0hK6AfKYnssuOyWmJZbX_siX86uTXOU33Y9QzsLEK1WJyDji7DfsbcU0nbznWdMz8STyIqXDCulZrrS8fchku_z8Y8pTBKXxSr8qSY0xETt_xEvPVZ1VdbPEdoi6zf-tWtAFPUerWv_MuBysA4FkysMMn6QWB3tPdx5wEnd_9ys5dW9njfjfxet-WmJNJBi5kS4wzYGFITM7jPTmWLE4ANV4G976hm9b9ktmvmN5uV8Zg7W900RVCf33E2pnv0Z1Y6kh1I5IOCewlkvQ85G_ncTjAZT_oXSZ1tkpdi0pHSRi5LqZZigrMqlUO04eup3O45z4nJ9eQOD0l48pEzvWEKkvBUflcwmNuoEwNWtWzylwNxpgiWcvsKwS4U5Md2Dd7h3g3D8TbAcTRHZWTFl99Iqc7OhW8JF0e7Uz-EJv6Q9lWgy6fvBbvU0tZk9mbB3478Fs4RgbIvV6rfM-RDDpmpMl3Xnmx46XUFdsfpBl8RAB47jk50byBbu79BXJ_M1_LUi6K5w6TltVGep55Dj6utDH_0sdEAdny3cOo3WDLaylETyMRFwCOawBdGcZjAbw0w1wxjPGoFjp9S2muogauMmTLAOPWOyzzrMPpMF2Kc0RZobUeicjGrXzhq986jIrdwnKQ6NzqA0ZfBK-C45gdAFXjXQ0Ye0KxzIVo02DMDwELnslhhqr1CGIH4wfftFGu3Tw5lUwz6Dxjnnlnp0pTA0veP8sL76yAZ-InswLLBeR08bh6mEISb31gnK94Bfh0ioCb1aCIfZrzmvUyXD81HtNphEjIYd7uv4D506aIcZmURFqf2MUfRzrs-Json0z04XRMOW7pJp4L92lzzQ_f6ndjYKRxYPuqyl8E6ElOIL2-am9sMx01XjkuAmlae2bFivvViUefJdTrn&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRaZ2j5jOlRpios5HKLHJ5JcTTk0qbEklSUx96M-F0pA7p3qLklrZEa0yc00jtPKJSLaQLadsBOiC14srdALnlcBe_uhA)