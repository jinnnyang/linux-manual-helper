---
title: "cp_heap(3): heap implementation - Linux man page"
source: "https://linux.die.net/man/3/cp_heap"
---

# cp_heap(3) - Linux man page

## Name

cp_heap - a heap implementation

## Description

**cp_heap** is a general purpose heap implementation.

A heap is created with **[cp_heap_create](https://linux.die.net/man/3/cp_heap_create)** (3) or **[cp_heap_create_by_option](https://linux.die.net/man/3/cp_heap_create_by_option)** (3) and deallocated with **[cp_heap_destroy](https://linux.die.net/man/3/cp_heap_destroy)** (3). After creation behavior may be changed by calling **[cp_heap_set_mode](https://linux.die.net/man/3/cp_heap_set_mode)** (3) and **[cp_heap_unset_mode](https://linux.die.net/man/3/cp_heap_unset_mode)** (3) to set and unset mode bits. Items may be pushed on the heap with **[cp_heap_push](https://linux.die.net/man/3/cp_heap_push)** (3). **[cp_heap_pop](https://linux.die.net/man/3/cp_heap_pop)** (3) returns the minimum value in the heap, as determined using the compare function provided at creation time. The cp_hash_compare_* functions defined in *<cprops/hashtable.h>* may be used for primitive types and null terminated strings. For more details see the documentation for specific functions.

## Interface

the following is a summary of functions provided by *<cprops/heap.h>* .

**cp_heap *cp_heap_create(cp_compare_fn** *cmp* **);  
cp_heap ***

: **cp_heap_create_by_option(int** *mode* **,**

**int** *size_hint* **, cp_compare_fn** *compare_fn* **, cp_copy** *copy* **, cp_destructor_fn** *dtr* **);**

**void cp_heap_destroy(cp_heap *** *heap* **);**

**void *cp_heap_push(cp_heap *** *heap* **, void *** *item* **);  
void *cp_heap_pop(cp_heap *** *heap* **);**

**void *cp_heap_peek(cp_heap *** *heap* **);  
void cp_heap_callback(cp_heap *** *heap* **, cp_callback_fn** *cb* **, void *** *prm* **);**

**int cp_heap_count(cp_heap *** *heap* **);  
int cp_heap_size(cp_heap *** *heap* **);  
int cp_heap_contract(cp_heap *** *heap* **);**

**int cp_heap_get_mode(cp_heap *** *heap* **);  
void cp_heap_set_mode(cp_heap *** *heap* **, int** *mode* **);  
void cp_heap_unset_mode(cp_heap *** *heap* **, int** *mode* **);**

**int cp_heap_lock(cp_heap *** *heap* **, int** *type* **);  
int cp_heap_unlock(cp_heap *** *heap* **);**

## Author

cp_heap is based on libheap by Kyle Wheeler and Branden Moore.

## See Also

**[cp_heap_create](https://linux.die.net/man/3/cp_heap_create)** (3), **[cp_heap_push](https://linux.die.net/man/3/cp_heap_push)** (3), **[cp_heap_lock](https://linux.die.net/man/3/cp_heap_lock)** (3), **[cp_heap_set_mode](https://linux.die.net/man/3/cp_heap_set_mode)** (3), **[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cprops](https://linux.die.net/man/3/cprops)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV0MITp9vUmq41-fwicxgR_4w930zYsQm4wiqkPmk2WBBdH9szFROQqXGvFRZquTeLxX0-qgb_Lwf-oFHHgBdLX3XaqmjwzZu1O80TJeiB_P98G6hDoyIX3VANCzZ1YtppuToNn8sUhSnYn4IZ_ri3oMNp5ae7eye7LNdJ8TblDELuxkfsJ1glkzRciJ-It6Z-kyOkDJF4rqu8Jr3CUj5cnNV1AJjdYJxeyZ2JzhIPdXIY5JvJvUcsphNwQtkzftDA2A3psM8VU8EyEB7piiDDDn2x29jV2txdBHB-LMGKA1F-nUBud_OIDbSkO5VWoZOmhNk86-feKh1mrKiheuAhJmiDqpTRMvdmZQxsGK3zHl6zZf9ufI2AigApgLipiklBd5WlEXM4ssVCjwqrXb_tCdBSe6it7Pj034W9ivku6fKRa6xBoA5tbTDX2FA3h7xQyI9oVsfkbOIxxR1BToObc5vw4O4CC4ElqppuKvVWksvgLS95xvkk-9Wyk4uiFk5jIfb-r2BCKQMy2roVPbPoISb8FB_YGSfm5qJuWY22PAvXtNsmMdVgKPU9Od3KS1tH0FYx9Pvnezs0P0-6uuvzz7W-k7cz33MjzEA6TM36f1qNjH7y2hiYCiR1ciklhm6D_kG0DP5o7IVIxja57DcsnIxrqSmHU0qrut6MJ9QdwGURlz5gbceCqpjLEl1I43dYQ-bUFUA85HcveJRjbHcnYj_8IwisMSggCgyv8W1CYmBC_0_GeZH7IY_RkH5d4rvW5Kq62L0ptYVdXhfCYL118lLCFYGruruvMglCq5r-RojB8yYUPfQ7Uo8U8u238obtGDhd8IXLkoeNKPAOHiGreS7kMVnscCwGhTIlGHJ8QykgdMg5cA6w_vLqffp2VflE45oAr8XbapUE_Bwwg4vZbNwZvCG2EUkPK6j2eWQHBeQEQiVIA42rrBYnTGkoTqWx9ZcDr1ae8r0TDbfAf6sjJEWVvwdgds5GFr2PmeVVGpxafrMnloBuVI_9mJcESBRNdULkfReuTR_gAulebzqj9sVWrkZbh9EDPt8-EYtUJebCZzMAfotb8Tvi-Hr8C_n8u5LKQyxEWsRK5XyyjTnTkgSzQA8tXzF45O2sZVU5dUS1FNkyhecb03M-3PNs3GnurYr2fDExgKn8AXsF3XmDjkyEVid9zVfZ9D8AxErsCFZOBTYvPT0IukGsfrac53xABafAc2n9MZf6VCcXPxoslPnlJzkE0We9VyZMfVS0ZUKEHslj7SoYaFM-rhGHfiid5yCsr3NgIZ-hJAporlo7XKNtlFtuW3m5YaTIFHXV_lHf9e7IIBZYA9_subclnPlDov57o5HidTwn-C6znDi5_2JFP_GzklZ3Kr-OIbmtQTT6zL43d3X4ZXGIR8Z17pmjC7tP-wFMt7PUkcPaDmZH1JIfaMRosEeSt8brZtJeu3Afd8RkOoYtm9XPNUwHaJbbvhGuqcraWTabQKAmt6yuc5134ra2eaZtF3YQHpGAGwCU5I4wH7FMvH4O4aopbN8k4XHKAH9-mKhjWooL61KVWEKO89xnJpUdkpwdSddQw8Bq6aH4mW02WkyO3WuRcjIOSvme9UJyHECzaFcwCr_g6X1GEVPs7F0Ka3jC0UMgOldNIW66BzqYQnIDWoFlZf8qNXWS54AR2V6XfZZ9lkfto8mFagWvYqe_aK0S1k8i4tOmoNQOvMqlB3lCW7ACvq9S9qhc1kuHWELbUSpZfNIvm-sPuVNEBcJQIpbjRBeCinacZOdJYsLfYBd4W5_u_SajQ-DEuFEXzVEbcERrVmsr4S1UPnEbTuIhtNZMiMxqMGVDmLA4kxWx0L2LrGjGsCtT1RLF51k5uU6pDTrsW444G6Z1jq74YFpnC-rsP9VL_yLxnyz-wMlIGBkJiTk5EZip6rMlHxeInoU33IR5Z1_i7_-XgVi8vtgHMQo7mixuUItjyhOgYwvpp3zmgqaaBZxTuDpwkGAIEg3dC48EFGIKC4fRZ24ACX_WIM8J-BWfs8sJcu32jjZBdXWl84jFD8UIvKbPNDUUWul1JyWzOOpgaXWukvzjSfqBtLLcG03f0XkancrgeqKNCS8Vt0n68sReTqU9im07eZJX9Ug-KEQ2Uvc2J47W3z_FQz0cX1i2uEvNUc93TgLI_wPzzfU3gFfTLdRIFF8ur65MQpDO8W8QPb-tG-WM_2bFtrwAWMXsMjvcDmXFlQO6mMLOE23j7t-SqKrNc0_8VsNT1VEDrqoUdu1zjryZsR1C_rII7vncyD-FeKSqOK20UzEvn8QAf17xIETlLh6WI1gcE0248EoTubI4LI-HUS-WpvjnsoKPgzdU30s6wZUFT-xfvczciL-Y8ugpHitaGURDYTEWBqg_pH886GFGnKPF5bkcJ8DgrZp-Pum2R8AC8jsY5hzwnIn3mzULjZmAr8bvj-2hu08UxDYPrDuBeyR6gXubDYL7LK3Igltiq4uPt1G37_tbSmO4NDqYGEp1c3hdiZo7TQNUXNVrLZ9Ht-qXs7WC1BKMU-Y13eJmRligoldf32kWZzXAtu2QQj6M-p9aUenj3nNc0HcavosFX9UbNpsJx&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTsb4xXrw7lXW2lc2FOcNM_bEk-16-98vQHvQAT-qn4F8K9tWt7LgsLnfeCbSuI105vn8VIUUeZncE16IUAYYT57tB25A)