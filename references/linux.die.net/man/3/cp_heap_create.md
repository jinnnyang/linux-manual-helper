---
title: "cp_heap_create(3): create/destroy heap - Linux man page"
source: "https://linux.die.net/man/3/cp_heap_create"
---

# cp_heap_create(3) - Linux man page

## Name

cp_heap_create, cp_heap_create_by_option cp_heap_destroy - create / destroy a heap

## Synopsis

#include <cprops/heap.h>

**cp_heap *cp_heap_create(cp_compare_fn** *cmp* **);  
cp_heap ***

: **cp_heap_create_by_option(int** *mode* **,**

**int** *size_hint* **, cp_compare_fn** *compare_fn* **, cp_copy** *copy* **, cp_destructor_fn** *dtr* **);**

**void cp_heap_destroy(cp_heap *** *heap* **);**

## Description

cp_heap_create creates an empty synchronized heap using the given compare function. The compare function should implement ''strcmp semantics'' and conform to the following prototype:

: 
  ```
  int comp(void *a, void *b);
  ```

The return value should be  
> 0 if A > B  
= 0 if A == B  
< 0 if A < B  
where A and B are the items pointed at by pointers a and b respectively. The functions cp_hash_compare_* defined in <cprops/hashtable.h> may be used for cp_heap as well.

cp_heap_create_by_option allow specifying an initial mode, a size hint and item copy and destructor functions. The constructed heap is initialized with sufficient storage to accomodate at least *size_hint* items. If the heap mode has the COLLECTION_MODE_NOSYNC bit set, heap operations do not perform locking. If the COLLECTION_MODE_COPY bit is set, subsequent cp_heap_push (3) calls will insert the copy obtained using the *copy* function to the heap. If the COLLETION_MODE_DEEP bit is set, cp_heap_pop (3) and cp_heap_destroy (3) invoke the *dtr* function on the items being removed from the heap.

cp_heap_destroy releases the memory associated with the given *heap* .

## Return Value

cp_heap_create and cp_heap_create_by_option return a newly allocated heap structure on success or NULL on failure.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_heap_push](https://linux.die.net/man/3/cp_heap_push)** (3), **[cp_heap_pop](https://linux.die.net/man/3/cp_heap_pop)** (3)

## Referenced By

**[cp_heap](https://linux.die.net/man/3/cp_heap)** (3), **[cp_heap_unset_mode](https://linux.die.net/man/3/cp_heap_unset_mode)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXhm_lTsjxjMcwfPerEB14WytepHbhWtjyeI-IxZLq1t2udAqpiof3RycwFTtNvdHb2kcXm49wSOM3edpxvMYXhuYLKuvaW9EVOdZW2Ni21QWmGCadhRuEDWvxsog9MvOxDzMrcN1vUBMFg3xYAHZCUkrIC_zpvYescB_mBVB3qjhgpaYlW2adOD7cYarF0E7A47Qd8TLwJMdjsiENJs_IdwTU8vuCcRY4AezkN4ihHXE3c4nTVjbLKbWl3r3qezAhfHYqUl8uwwZS8kD4oDXUM9M4B-M2rC6sB5LszTbyC3bnD5B7YzDyYnYLCCdEsVoTO_qdiEctib6K367a948JG3qUk-NHD3ZAhFlZY0UfD0oO2TBw4pNE2OyeWzPaOtSz24dJ89nA6YtiJQ1j8Oantcucy5zFMMWQysdvbeU2LgRVvAMsSi7WPK3kfiH8o7kr_W7uEc95ZbMd6UDpOzI--8bjdHWLr20Xn4ql06Gb-WMudCmVYRvgRgPDDp9dbl-Q3saR2YRUTw8TZUjuYTyyIcW0RvrPY0dBGCNynY1oYcbbXjB9ObQM4IZqT6wsSQJcEtArO8krEGF5Ixp_ToU5OcEGecza1xC6DYXQMUph3WQDRcy2GWWNdvT9SxK6iwqBISSA5uoooxH5e1HnBpqrksjEaqbgjtWK79ZhDW6q5LnQIzJtHPKKg7QFn1Q1Z1-akR5v1ZuChBMdGrYDQA3APu8D3BfQAp4I8aqaokIGwlBJ18JmEZ51W8yO2DylaR-jSMOEdKjtG9DvrHjLNTaNxZyVCHGGXHwmdDZEO6UesKEw-VBySHR5iD8C3BNP6NLERj0MAIGFwEisVf89NxMJq4WlJYs6R2q49edhjA-Pqky_W05weApQpBWsOmYengdVqGLIXC7WVeG-VQSEvS0h8qtHM7knb1eZkFBplqN10nGJv92IywQ_6YPAkkYIGn9-H4PC79bkNmVv1OHIU4aRN-j11eyvgKrumxxViH5YNREi3x6Z7KZ8_wCJg8QXQcRdl7J1OSxxJuHKI6SUZqzGOxZmPvOHhCrP6r07NkjuUmecePICM0f7t1ik6T3nzwr7AOPSHrJ1u7AbLXyA1kgUxHa4lVjgit5grhTVfMy6zUciOLd-cOSVTID2CiLr42cGVOagCx-d_X-Y19lIZgz69lYirGGCnQ_ZdFxjr9BI2DlTg0XhiBoFQuw85_F8SEDAXfFa6SujCJG1CiPSVxKhM01ELE4iyF2DjsvYqrQC23z1OwijO6tI6JhDm2Q8EVKJLYCeztOuzZg7N7Qzs1vTiY26SYPYyC8rk0tc1IzWfNc0PrnpJWuN3kN41fMz7ZKzmBlcyI1TdS7UBwIF3pqesc4uZduP6MtfemZhS9Oy8XeAadrnJigvXszy9Av_AkY3YDXsBTwMHhyMYZfb15LDDYpQaI2cB0SasPFspdxekVhIN8p6RnX1tra9ehDj98jU3oVB88qJeMNzbBphrbBjnvx1coNCseNkfKcrnLputLNZschPePLx0C2GXgCZwBH61pfhRrhyKjUfymoJk252ZHlKWxerPnlpwsK0ZaaSusYC51yUbHKThIUDv0lwfagZ3VMaZ19fZfhMRk-dp2xni4QUVNL-fI-NnGP55OEZ4VngsKUNn27iR6bZtWWXHx-rDVROAhgMH-WE0Zi1HncoZG-Y1Pg-S2IvCtZheGK8DSvLjNRadOoA-OC4xk26RpRzhlo0jJz7Esc8lt6BJwcKOMpcPNKQAshCEzmDGKbGc2ywlwMq0LI15S02afattAbcpu0k-iwEcamyVvGqhJPEIgN9nDNf8excBdoeTBT-sxIaPNXfn9BFqpNshHk8pDKPIO2AyptpYIKkWeDl4kfxBE4x-IVFiBv00xCHpDnFknIsbaowI7xZIVKNzEmbrJKS5p0dpHEJzN4MQ2I-A6cj6QQrp4vPYvPe_q8p9_l6Foz2YZ3iwYYfZY5r7dk6TipQJ0SBWy66G9oGp-wSCXkzfr83VzNo7DzIxDhFRfYtmRRM8apnkgXJ_u2mAwBsAhQbtTc684kBJRev2zF8dN1qiYABj9AH6bV1Yg2bGlPiyL8SfMGTfH8Y_-3HpX93NOCDPuQrkQDC8UhWKi0lwqFjLRSywR3pfcWBbJHGJfgUGNo4kEY4pUXejokMe6OAKz2nM5OHt9bosPI-ooTXZa1TAgGhNEFWltiE_LKnuh0xjI_g9NbvUUWNDnWO-cZACd-hQwNPkTYhm5-uroZDKfsL63OrGcFc5qhTrHtgiKiE3mvdqFVbZz5fN7qdH7v8V4RD16w7KoRO65NxzStfxFepkbBmQY4KmJ7Pp7VT4FyFb9I92cMVeg3vRF4XHHDvT1_XDoVwv6VzTjUJSvYWNrjP9rfXukW8V7rcK2DW9GhsF7xOVWDuL0M1Lzvl6DBr9hXgkvjfdIEs1wBAHDeVuswPeqsUU87qWxb311FFtlrYCbulCUKIM78ErCjDhjKrQl-mwS0-DOAvO-evPKRC2K5wpw9sUiuiwQrdPMDS6Tqo&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR2mA2FGVK_Qy5wbcL4hYLvZsVxarFXQmUeYbZA-Ipe-Xh0S2nAnrcxbnD_IGn6MpR-Bs-W_1MojT5FGWDo22YpqCGxZw)