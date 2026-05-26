---
title: evs_mcast_groups(3) - Linux man page
source: "https://linux.die.net/man/3/evs_mcast_groups"
---

# evs_mcast_groups(3) - Linux man page

## Name

evs_join - Multicast a message to selected groups

## Synopsis

**#include <[sys/uio.h](https://linux.die.net/include/sys/uio.h)> #include <corosync/evs.h>**

**int evs_mcast_groups(evs_handle_t** *handle* **, evs_guraantee_t** *guarantee* **, evs_group_t *** *groups* **, int group_entries, struct iovec *** *iovec* **, int** *iov_len* **);**

## Description

The ****evs_mcast_groups** (3)** function multicasts a message to all the groups specified in the arguemnt *groups.* Messages are delivered to all processors in the system that are described by the current configuration.

The argument *handle* describes a handle created with ****[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3).**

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

The *groups* argument is of the type evs_group_t which is defined by the structure:
: 
  ```
  typedef struct {
  ```
: char key[32];
: } evs_groups_t;

The *group_entries* argument describes the number of entries in the *group* argument.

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

**[evs_overview](https://linux.die.net/man/8/evs_overview)** (8), **[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3), **[evs_finalize](https://linux.die.net/man/3/evs_finalize)** (3), **[evs_fd_get](https://linux.die.net/man/3/evs_fd_get)** (3), **[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3), **[evs_leave](https://linux.die.net/man/3/evs_leave)** (3), **[evs_join](https://linux.die.net/man/3/evs_join)** (3), **[evs_mcast_joined](https://linux.die.net/man/3/evs_mcast_joined)** (3), **[evs_membership_get](https://linux.die.net/man/3/evs_membership_get)** (3) **[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3) **[evs_context_set](https://linux.die.net/man/3/evs_context_set)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVX9GEFod1yV3hjBqVLKslVDaemTee9Lv35rMeqz_r0EsSv53OPXGHLuj3SPFY01_RvdNjz1_wW_uRDQH_Y_pz2rFKBT_BSrLAU_ZcMFIH6urxgU-9AD5y2VWBiwBewqMAIirTC_lNU_DLAtbqpVLv7lgJHzi0xNjaMW8XcC3IaWmoITQGnq9Eqs8OMmdkZXN4wAwPUnhg4OL5Nx7gROevmkL4ajf6t2BqSPinCejy54NtrrQ9W3djfKBgqGYivYjZvMBG_hAPfUY4hbDBELb-X8zGVqZLDa7BS_gxRhSnCV_3fHMmiHnXG3nPNxpAaaLz96xGcFRYDGK96Lkkqw9tNR8Lr6kMAEsomTxKNMna2yzMFjI7KyWHXsOgQuiEbF91C2hDkVEkSqkFQh261ZFsagsorH22_DkSJoQBhjEWp_fhE_KP-uUx-0Vf5-Zti-BrAwQANmcQiE4XAGgssruZoGMlL8F4rRZrWt0kEev24lelzqTmKr7oQbCBWQP_5ZPoW9479y7l7GstSylNfU-b_E9sL9kV3oXLV6zcYvAzwZmGM6auQt41CZ1dMEaXPuZ0MTJwZxn1QlkFTdNmetVc3c2ztYLJI4eq2nsf0ElOPKeC9xYIbAT6vhT2rolooElXTlE9C3uU7E-LlVtc2qyqcPEAlLiGq5Gcvr0pDgZnWQnbl7RAOy-l0pGWitg5Zzu1einJxfapi3BuXW3Cg8yBsWb6v6NVAR_sgtlW9aYEY32-yBOb77ZMuUs-ju8jqLTxAgQ4BYaYaksDBvrrxK8enPYl0K8MEwP9xxZo6EwsDiNMwJwNQRNTt7F5tyCRTtBEQMvPGG44-5g7nT8ykRSaspbBNI4XRB8oYOaWpqReEx7yVN--0Vn_kFhM0E1i5mToJSvlsQWbOWsfwHdx5qXyia3qAk8LrZXUd7GVhJznOpiWJ0wPaSKkMMp-v7qHhY2g27GahxoXEOSN6dWIToo9sd3XM8-c6r3JsQCfq9tMMfoH0_l_aM5eLNZ8K9gK8IGEDR8q7KsF8JOzbCNkl5Ny0Lieq2ebGgOiIagYxY0bIS136iEVRMNe29VNOiUyCli4mk9WTstthbnh43AcIgigssEVbpb7ycam1amuandi8N6smTGHqScAcLX3-U9F9HTPPWHHn-1foh7mX34A5H18UZ7Xs_S2KsKqq1PBVgazPGgJyGH3I21dUFYbbBK8Gux2G9qsX7FV0Q3tTuSj-6Tp3R8nA4pC0y4G_CCV71w3rm6FYMIHjmC-h1AgGxzV3mw3ScQwo0J4ZXuuSn9aOBZMLdeIj3d1jinuBCCUDE4YTWC__WiRH6ejAleXV6mFfY4U6dsklL0sdLyLyyy-6FbOWzmVGKoDVruHyvplTNSs2XsztR2brDU3H9XaV2OSoSvnYvfDpH_lNRx1OP0ijK4V9LKA_M8J67fU47dSzuN3AA38oyh9Y5j4iSvPdNQd5aiH3NETDb_hjfPiSesvIhqd90XdziYcnAnZHDyWCh-DuVHmxPOE6hNL-jBJ6_sE5I_7Xpcr1-RW6AQUYSucsrJj5rlUaKgffIq5mGc0qKUJ8812M2U-IMjnTzkvllvGyc6jHzIpFNgvqPWrrlUXPTUdffRXs6b356YoIxLnBDf8hcboKQZ1ReIGfiJvl_EsF1JcPf7SHm8vVycS2t3yXy_1brug7YYNVYxZwwiDPvWeAKDdQebBL-1x87sAOWXPCWeSndKh1JRRntW8k37QIRZAnf2qEbbCCTReawCs-hNvAuSUhBalu7Fbw6OOlUgV4kv2-Q1DNdkTBZ6J8L21rnmmmycFNvZZIhuAktgMfZmYVplE2XAnutF6rIC15ZgNg3LwWRGLZxzmLK-WOlSTGvro1d6IChFRgwbS_5Ifgn94UzrdrVW5INe1aC35AKyewwOLl4JSfKAqrRKGRmwnfdCvp-bdPnKvQFWRaTzfC_8bw6k67uFsfLXhYvVeh6kJobTmrM08odjaJOSihHG243jhrCzZdaesqda-KMahPLnE6066cxJTFq1EGH9yqavUEcaVvpDAYKzLfbRB71KEn8DKIomH8URSIbpi8cRHN5HLosAex_GrnBHYaJ-0Ov5zdGLBYBDgiV3uP91m8TLFC5XqZiMpaAIAV1WMMUobHOi-DnyXH9L6ilEhbGYocreYjPEj3UDfibbmnpSUZdBQnjiimn1rH91mxP5q5BaWvo9KbnTYQS7P04yUy67XSOTCgY1ZQQQdPmhFSjL9IdoP3D4jw7BMgSxhj1P4G2sOj6QPZyMWUuhC29zpNFYufj-fXFmaIv18k9pkpP5XBNCSCslXlj7bG4AeAwwgQfypnN-ATM1QkmM0YIUt_NPGItQw9pmxdGnL-AsBz2B8L8fbYgC6RppKacgEih3PUk_iwN_Q_6VfvnApsUsdo_zU58BsaNAIbsxnUhJjpwVyme2KD9dAdvUYonanlUSk65sCwuuWo1TW-PrvLHGjFXCtnXbtpwX4qdYn5fHC2pAzI8LczasDzng&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQLCfoFM0SzVZvcd1z9V0z5cWk2fpfPlQK_J6EbYLF5nQbUpnYw8QoAhBMppugUOE8K3TorvGG7_qn-53LjUzOnsByEkw)