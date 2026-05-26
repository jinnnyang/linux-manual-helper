---
title: "sam_stop(3): Stop health checking - Linux man page"
source: "https://linux.die.net/man/3/sam_stop"
---

# sam_stop(3) - Linux man page

## Name

sam_stop - Stop health checking

## Synopsis

**#include <corosync/sam.h>**

**cs_error_t sam_stop (void);**

## Description

The **sam_stop** function is used to stop health checking of an active process. After calling this function, the application no longer should send helathchecks. In the case of event driven healthchecking, the healthchecking thread will be stopped.

A process can always start health checking again by calling ****[sam_start](https://linux.die.net/man/3/sam_start)** (3)** function.

## Return Value

This call return CS_OK value if successful, otherwise and error is returned.

## Errors

CS_ERR_BAD_HANDLE

: health checking was not started by calling ****[sam_start](https://linux.die.net/man/3/sam_start)** (3)** function.

## See Also

**[sam_start](https://linux.die.net/man/3/sam_start)** (3)

## Referenced By

**[sam_hc_callback_register](https://linux.die.net/man/3/sam_hc_callback_register)** (3), **[sam_hc_send](https://linux.die.net/man/3/sam_hc_send)** (3), **[sam_overview](https://linux.die.net/man/8/sam_overview)** (8) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXWCRxHiEInVbgZC-WoX4f6CF9bfiLf0A4Uf7OTCqry91JCpoKwKqg670RFINAxXPXP2PMXs1Jm-OCeUJnmQg_LtodSNUdZ1cFfasYAyZJ5ZuIT2itvGOba0T_A6TYpciZwqXcVHh9-Oilj-uvBFgSOu5mDgh850HB1X82ApOjPII7vHoIkrHWzL7KXZdcV4c31yeWk79mTHgovnTj2wPWHre16T9iZXZIldM5zIT-FTXEsV3LyLzHw1vID1y6pUPeOorCSuajT0kFkUvLUR7tPhRMdA9mABEK4F5au9QucmT4RvPeWYAqElx96gs_GtJ7ibDkWVQWGci8qTWsxqGxec-qS7X01gnUBehOM5fcGYuFiI_Jmz0FcwFGyQEwXgHZw9AbHIjCOvCrq9nidFchNqeCVniSeEWo_seaj5nIejRLB2NwL9w9LgL7znEtAgTlfMQ6buMV9-yPtEbmy6kB9Tfe3BVB6tCYD4vxa6EFmcKbwpuSMPAshZ25-puo6mHw6Jcw3pEw2zylrXbF6UukoJvtDUk-78fIQu875QmLa_rCJ0CggF3eRFZBFtUc8MV9xWrKgNxH8bh1LO-3C70tbqVPw5OPiak-rhn-8RbX1FSDfWmY4JRzxJpSipfpQLnZpZu58tWUPljehGhjn99V2exD25ltWL3afeK3PBAI7LTa6GJ9JhAeb_pkF_0f_twka_1wAmn5-G6EnMdnwhK_vK1JAQmDPPafkaKgtq0dLG1Hx0PWUx3tkHjHzs-vw1ibZFi2xu0TAVyIyw7MvqQl6Z6lzUwDbJ_5389zJfJTE5izHPCBQ1qrsHiB8DbGCusfHHNMlOcbD1nce3JPeAe2dJx1psrZLnlxVbFnuSWlt1wjbeUMA1kq3oSIPRYsJJrP2rc9GMP1Nu7K5M3sIQQqRIMCEJyCZX54R0anf-ogVxvDNM1wEC0LLgWZ2MlibVezBYDy3779uk_PnTWFOwSgclm7IHUQ4UVwW57h4YTWj-oiG7TRHB2JSng3vnqZb-GOtCD6E1CX86mIKHCOKcSxF9jvxn12uKscODk9wmlLU12gGJZweT_SBRy4Cy98H33i_IwhYJhMbhvLaMSCDz-VtH4mugi5GtoDkPpmjh0B3qgQrL6-6LJY0vJkdrjwT0PGJWIV8fwaU-Bf_XiCfZa4gIMFYGi6rCsdpKP1CxxOg0IclQ1qGZPRIJGFWH_--ZfpvK1ASkau2xqALzaG2woTw2KX78AHKlG2TXpPoSCfQJdx-bJsmtvwqctiDD0y2mw3OlxOKfOT6N6-B39Px_4QdbaaKlTO3reJqbUqxL_AJrY5r4umWR-fHxU_Uez6T3w6OddChtrmnUzsuugkYXaoD63nZ-KVYed36XfoJNMpDw90b5yRKDMZsNDpWFc2hKX-eKM_RzzGEZ8W-oklpK3c-hL4JWHshQsJBTQzG8f6jWOQWt2HHckRLjRZA7stTe_9rIMSZeBsxNpr5UEurFha0qZr_u4JRGwp7mk6yXarTUViBPtvKbUWpev47LXOPuZgdzoet6sttC7XE_GVNuCkWvUVLLQiRnQoSRFb6G2Awrn2ZSnDY-ZeiaMSZSh42euK_a1D_HbovGRWoAKDP5rqNXJsvcjsHmk3gD2U79k3VNRCWRrjp99PL3BIOPK85TNtXxY6EgMHsDZkYkKnGo4_MUL_cax1kmr9kKsBpCqlybYcAcA-koA9I-mASpBzgGqb6LIjpXVZuN9QDYrupPhrvFVD4rP7k0VicUzzF4bnPgzijK3UG5byuXNJKttaMCSBZZNYtQsIxQIOqxAnhvDS9M6Ai6F9X3LlgoYvvfGqEv1Si78LCvHsAIPZSL7MrKm-vGfcoHsizVnT_J0_ME8KhJxVBoNRGFdfLRAJMwVPVBGzTI-vnNIoCIrK8JWb_zXy4eztohLBto4-IiUBlV6g1oQe_CUZ-8rvsUhZm6RntbMxKPrKyVGe3DoyNalywQBvBg7CrgS_TQPr-PYIhzpoGt2kzLt-pwLBRSTqHZkiwk_DSmJUNmqPTcFQZ9UvxoRpPVM5p7PL4u9JPr5WmXu-JXJPJ5nlvoT09-oTbpioZgyCURRRKsiq2CdDKWzvxL-VlLsNPnAEI820nq3BIgwwpmeJLzyDAwhGBQQmuR07-Pe4z0RfrxfEYnSC6Vye6WqnCzuUlqcHQUM2Pps2qrfb0qJIzovDWVtnZ9VaHkCAZl9wltCWeke4VWpv2fELE7jD3LrEMMmHLrgJrCXXDg8kpJAbDyKlL5867w3iy7zz0v3zwlGYyaGDZ9BxVW4d8nqBhdYwTTtyLc9exn_GZAdloQ7zyw-xzqfGPkfOL1UJKvFF3k_WFqx1PQkWME2OOMKUWcFBkH4SpRjQW67H_4Jw0T_jFp5Zn2SJNnoAth-3OT8JFZOL3zKw2gOPa5WvM7yY9E5vKCyvLOIrLG20QMxNNJaWR9MX-DviMFstZnQv7Rvol4fVNJwoUy31gQecD19aZLreptt60HI0nb3s&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRYhd4b61bY8HRnuPeRHd4OTQJCv1BYWDfgkrh1SJv34YshZmERqlAI-M02XRhPPUrA_ZhKoi0NoAX6G3qtzjDo_s6Rsw)