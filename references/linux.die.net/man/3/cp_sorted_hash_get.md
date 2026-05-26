---
title: cp_sorted_hash_get(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_get"
---

# cp_sorted_hash_get(3) - Linux man page

## Name

cp_sorted_hash_insert, cp_sorted_hash_get, cp_sorted_hash_delete, cp_sorted_hash_contains, cp_sorted_hash_callback, cp_sorted_hash_count - ordered hash table operations

## Synopsis

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWTrH8XxRSeKIRrH0q5m0SjSwVTuMJUw9MgNlqLFEqBfB1Nuc2S3s5jgGE-TO4dDm9YOaE_oXpx-x14rVH8XMyOzWzY7xPafogMvIRc5S2goOVuXNZ62HyaxdVluiEnURKWMye2cWNQUkCSqtS6mOrP-pqamN1IGRCGxlq-S6AuGxEIRCq3QDevNkyFEJNylf5cTzsl_3PjJnf1L8-t1QlLf5XRu8NBP1W9Pav3Yvm7LJ9mkAPWH-TAHt_c8zXD88UBolPq811UPhFNrYKixwNt1XRQxlVXYJfiONEkt5Jc5DgEyhM6g1Ngva5f7pEaXAFMVObQ0T1GouhKHQ2m0eWnyCwYnz1-HyqyLB5Hq47MUwe5dR301DtG7NsaSZodr8mfJKQ1W7V8lIhRrCJe4DXE-lSMTt8YglSdv9cGHGIQmcrej3towli6FGzc9qil45WaJYBfKrZpjCsDx5z7up9I_WgnxHH4WG2yiUaOd5SoqdAv1qauExlZGAWvp432hLlhpJa2pnuaPoQFAQtm-MfS3666vo2Grgbm1j52JNtqk32YK-sLrPvwTcgrslTz0qiX8S3Fb24tzfNdi4XWKlEi1IHBYxLet-gBD3ZHgJI_MWbSV9xWwIT1y-CDf7oY7XdHxl6Vqy2dE6WWU4VwuqR_gJkUOIvtjQxqyF5unnRMWjrLgtbgOz54NE3NTQvIV7acqNm-Sr0lf7ZJIYJWZoDorf3aGnuYfe2tvjioPq4bsWRZ_9qHsDKy2z2lNKjHr57q8QVMUGD2n-eXbsUKss9PkvLY4CjlvVGPcZbo8UIHXRfUWYq0SZok64xUWTVNWdYmHLTaCZ4xlw4VxE19n9chuAibQQ58bN_57lp-uMoNP1iKzuxsFgEZWDtPD4gPpGfMPYZhqslgdkH3xVjMX72eGeysIQ5LfA1tZguJtUtQ4FjnOwxAH3Y6052PEphu50XWiTF6Dhv3LhW7q3MhR1z0FicrBnRW0wyO8ZtuQnGf7p69AeyDcKrbX5PQ4PpxqKfWT6x7vZ7dcng-eIyAydUjEwJXElpqt_Wf1bBETKpd5yXmZSMEXOtCxtChzKvIiXm0rQfMk3jVDbhSympEP_OAPfaWQlOiJNNUIpfo8efstjWyy1HrY4LEE9eDJxQvsMW5JpOrdL0LoQc_I7RU-0CWm0U8zfD2tDQq_ij1qc0Mu19AjMw7zk4xq1c5tmepaMsCiVhSnssYL8s3MmAiX-ZwT6xQobhyw25co5Y2-9iO0qsDE5UcUIua3hA3LI6NMFzM7yf11sn3BIHTuAFS-utn3QKht_M3tJzRSBK69UXdlIhb8fqJBzh5-Amqx-G6vcUjfWy8shELKgs8zYdyL502c-5-RMEMrTgnKN5qCxy_bq5CbLaD7GmeAXGJBBsPCiK50ItoCAcwzLuMIjUxBm7wuqwtMPK0vKIWFy2WvUut8OFU1XeajA92Cz4mzLzcpza6LVV0EPZIZXxx9t9vdEX_lA_dgJe8FTCkyaunn1oV-LD_gfmtZ8dtVykYTlfvjN9ZMAsQmvCjHgFKMtWhBqThO0sNuUreeeb3QegWo3waNMjtab1Bf9Fw2yL5J0LHP_HGr3f5pwTtcT7li42l1fLe5KjMMI5gQL8HNiDq7wSNeNiJh33RrGur_UtFgU2rolbD-MagqMMFHA4caoIA8O7-fDncF7BV6p834wo-RoP0AGEkHbuaRgPd0QnQVBPd9_6I5ye2jXjBMOINGAtg1JWJwkOvQB1SEMyCWJaZEpTD61gT4ZS7FvEkf_6aCf2NEfCSN9SDo7doLTJJ9T9325nno3MDKNwvY1xYfF41R49eaD3HAxNBv_TWojgPk9BgVMeimg8XtlhiZtF77stBKADF9VAPf_N_6K4z4C7O06dhzfiFUAODhaOZttaFZufUCkNpaDg9ohFR_ImDq43L8-AGEnO2BmT18-7ttoi2qKr_myI6nqhIWytgNWokBQ4aLpuSsfwKs6iJ1emRC1dG7QWXx_GrCWnFCwH5SjxXiWJhVLbVBTYbQlX2n6LwrNC7eo__VOK3BefkNu0aaghzgXE8qunS88Y7ECOTt8na_B53NBRRpVY62rVdWQgBfK7ylUCiPaNBbnD6pPE4nqjXhS6uLAE5uMoQZMt_9tzDHYVArAhzhyJvZwa02dZYgUQfd4lunODm6fqpz-iJzQ4O1n15FhIEOwnjuKciqRMQBjITkB2BvdyvcSexxVmCNQ_BSz7FfwXjgjMeWhqnlrFilFIRzgSXfRxAb-SS58UCqX9hSSWZgJ_8bXZACJcPdhlZae9LuAsqXlyJwjYGrsbu908KNweLxJrXLFbKbplJRdFOACsRcNGzQTrbvlu6HFgu7UHpWGme_6tKQha8sl8L75tFpfA0n90_1q90EDFSyFCoum4168JYUGTk9kBPlMUFbAa148bVLAIP8Kn5dWKuSQhVQIPWstw9KGsgQrN3Boo5o4EF3aCqhcv6--2yRAJywHIsJgYfJw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSfEC7nxTtZ1T3WNAR7hlUNoqSWWjgBfQkwaj2cbT1w52OQUxwuj4MzH3w4Ov_MkzPPagZojZEgvpCh6BjPMBh_hFw4WA)

#include <cprops/sorted_hash.h>

**void *cp_sorted_hash_insert(cp_sorted_hash *** *table* **,**

**void *** *key* **, void *** *value* **);  
void *cp_sorted_hash_delete(cp_sorted_hash *** *table* **, void *** *key* **);  
void *cp_sorted_hash_get(cp_sorted_hash *** *table* **, void *** *key* **);  
int cp_sorted_hash_contains(cp_sorted_hash *** *table* **, void *** *key* **);**

**int cp_sorted_hash_callback(cp_sorted_hash *** *table* **, cp_callback_fn** *callback* **, void *** *prm* **);**

**int cp_sorted_hash_count(cp_sorted_hash *** *table* **);**

## Description

**cp_sorted_hash_insert** adds a mapping for the given *key* to the given *value* . If a mapping for the given key already exists and COLLECTION_MODE_MULTIPLE_VALUES is not set, the current mapping is replaced, and, if COLLECTION_MODE_DEEP is set, the old mapping key and value are destroyed. If COLLECTION_MODE_MULTIPLE_VALUES is set, the new value is added to the existing values mapped to the given key. By default COLLECTION_MODE_MULTIPLE_VALUES is not set.  
If COLLECTION_MODE_COPY is set, the given *key* and *value* parameters are copied before being inserted. Unless COLLECTION_MODE_NOSYNC is set, the insert function will write-lock the table before performing the insertion.

**cp_sorted_hash_get** returns the current mapping for the requested *key* or NULL if none exists. Unless COLLECTION_MODE_NOSYNC is set, the table is read-locked. If COLLECTION_MODE_MULTIPLE_VALUES is set, the returned value is a **[cp_vector](https://linux.die.net/man/3/cp_vector)** (3) object containing all values for the given key.

**cp_sorted_hash_delete** removes the current mapping for the given *key* and returns the *value* associated to it or NULL if there was no mapping for the given key. The return value is usable to indicate that a deletion has taken place. Note that the returned pointer may be invalid if COLLECTION_MODE_DEEP is set and the table has a non-null value destructor function set. Unless COLLECTION_MODE_NOSYNC is set, the deletion function write-locks the table.

**cp_sorted_hash_contains** returns non-zero if the table contains a mapping for the given *key* or zero if not.

**cp_sorted_hash_callback** performs an in-order scan of the table by mapping comparison order, invoking the given callback function with each mapping and the given parameter. The callback iteration is terminated if the callback function returns non-zero. The prototype for the callback function is as follows:

```
int callback_fn(void *entry, void *client_prm);
```

The callback function is invoked iteratively with *entry* pointing to the current table node. Here is an example callback function implementation, which prints the key and value addresses for each mapping:

```
int callback(void *entry, void *prm)
{
    cp_mapping *mapping = entry;
    printf("key %p, value %p0, mapping->key, mapping->value);
    return 0;
}
```

**cp_sorted_hash_count** returns the number of mappings currently stored in a table.

## Return Value

**cp_sorted_hash_insert** and **cp_sorted_hash_delete** return the affected value on success or NULL on failure. **cp_sorted_hash_get** returns the value mapped to the requested key or NULL on failure or if no such mapping exists.

Note that these functions may fail if locking fails. This means that for a synchronized table (ie COLLECTION_MODE_NOSYNC not set), cp_sorted_hash_get could return NULL although a mapping actually exists. Applications should check errno to determine whether no mapping was found (errno not set) or locking has failed (errno will be set to EBUSY, EINVAL or EDEADLK).

**cp_sorted_hash_contains** returns non-zero if the table contains a mapping for the requested key or zero if no mapping was found or on locking errors - see above.

**cp_sorted_hash_callback** returns 0 if the iteration completes successfully, -1 on locking errors, or the non-zero value returned by the callback function causing the iteration to abort.

**cp_sorted_hash_count** returns the number of mappings currently stored.

## See Also

**[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3), **[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3), **[cp_sorted_hash_set_mode](https://linux.die.net/man/3/cp_sorted_hash_set_mode)** (3), **[cp_sorted_hash_lock](https://linux.die.net/man/3/cp_sorted_hash_lock)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU1qXYTPbkcKtzOjKyx_kr99QFdztNeP8yr1WAgLo3qrqpu-y0L6twDBECPsGUCVgoaS_xjg-xeKOwet1NjZofl9BH8S-L4Zq2oxYLl_urOSIgrXatn_O6W4vGV3c3GpOlE_MQXHZHSgdqJ_02b785qXx2ez1Gh24t9FFUAMIzsmbSxxhE8LiCgM06cPOr6Z0mI9gtZoDuRC6iiYjPNHi6bo0PmBYFAYn307sqe5x94GZMzatBpDSSoIV4NXW5wIHpWjOpuhnqfqC215IBOHkni4yKQ-sbuXpaAqlhhsm3uKE1Pp-feknSu41SVeBC_6tkYI9LHnXNRv0SG3GmvwFp9fNkQ8uLHaclRZD7veNRLhU0-z458_0e3zo8nUe-PJlu9ItjlYHleneZoOARfMph45_g81x9oomQuR6caD4vG9hZAJou0J1yjPmJiftAHb19JSZslDGyIxthH8j34Jv4MKZ9eCq0ENeTLG10WLR6C9l0gms7HSMOh8GZ57Mk4LgJqG2feWuT96IGIYTX3iuXLf8b4zerS8dYIC6y7LQhGQLB9qxrh2bTuL-5mKy8vfLAm8BN9SgPWoT4pV87SmZPLfjxAsSdn_9pFwGd-OTe4V3VcF1oNz8W2gB5_sxLr_pyo_Q1PzHT1PxVWT0ubzEs7xcDKiq8ePVjGzioGn8-aCDwYBlGCgHM78P2ASxbtGtHuI_Aw3AECLp2eY-BZLuOTses3EH3w4b56qgcT2m4UXVzU-yUj9_VwSQgxzWxIk3vQwUTnWjUOl0x-aRLKQ6f5QxC2ke_2WW8Tcr9un7jC7-uHcUm1xYwx4_xjxht_P6csfw3-99F25jorN3nh1B7SG4ApZTj-SQdwVTi5qGp3tK7SpX7_JPJNrZaksKV3vfilLYTIcJPoW-a8M06atkfwMS7xVx6xDwyzVlFV5-I0ESabFdMWk5nV-ZS-PhCSBf_Rrfx75YhwHo8vUg88xZcWf2FQPgiD23YmUN5z0wsSFfcWT6HWK2JR_64EqZf7501RA4ZQjj0jVlw1GBML7uWB-NVGGbqr_JUCKs0TRnvjPtcELMsKJPbDhBqP5yPmhrkrdYX1H5O6gwYeDmkOjpJYz_DdPiaGtNH1WUlVSklt6ZmdqRolDgcGKWNoHNQhypoBdOa6eiuPt1ZEKeYnnygOvNODngTlSd3xN94mtYWWxsc_jgQ-VhJaeXxFCEHIE-NpLwgQ2x3RW0V8EBQQSND2QUTWC-IIKzzNcQLye5ou2HRFvxNgDjSpV_beMPoMy5v4pLK3ef9tjBoqFGvOytOzc09O0s_Y-SRuYCycQC0XQSKw6ZFZjDBwQvY1oCxNSJA05k6pbwkNUknek-77JMVF-Fmj2CPNcKS_kXHp6TPJEwUlPPTZFUAOG07gxdvcGIWzV_K7vkO1mXP5g1YD25hPBWDPzV50FGF19g5adAwrJg60r2NPQ2oCU87-HWl7LXru2nhQuNB9uks0ZLeuOQQARxsyt9EjLkd9jPfQ59cLmP70njYYVZ5Joohoc2ycdsGZla_b0dnAXcgBjLpDfxqRgRCo5EW6Wo5z_cTFwaz3jTA_81IyXjLh9njqfBM-EJcmC6ZOG3EkZWRVkIYLrBSnAR5ATOjSl5dbGifgdCfNxMvmIMjrr_4Z1_cE7D56MXroYRI1Z25_MmhIqfhN1JXF8Ekwrhvy9AJzPrpNGDuSQo_mGickWaWgEBj-FIKwwpktaGA3OU8llIbwheaSE71NPaTmvqbJoRt9PoY9ClnL2J5HniBej_8ltEEE5VtXdP2sSVR1V5VXwQ33eYVm2glKAndWV1Uw_NEiIN7MjT14yUFNbQjRxm8tVS3sqRSBphfclulAxvzEGLdvpFbqWvH1L4rjKUnGvh6W4dWx_-LXm7wym0QHfwgRB5r5e1goLf68Ddz9_xcpb-DwLobpubcMv0771kNyHoerkIbhvXnr9ZPF7d_1dmNIPvmwbLw9UcKvXdZgZ0RHUs5Oym_BbOE9Yjv9KSn33yejE3yoVBHoaYwd090NLOvKJTyAiIHzDqk2KjhR0OOoTQ721bXgfqrgAp-XAcfV2kYThkbrUbowB7bTD5pfTWKn4HWZ68f573xXr9FZX6enwOfwbLFi8LbBROhya0qAQAeXaeZ0Iosx5hVVHZTe-m1PC3SZeuGtwuMMyXT5mNhxWUa1sGOHkbIcNj0P-9ZTeo7_5Ca_Cx0HadUvwrlxIpkM1XUrI_Bfv3cyGoHaFQm2R3hlM-QiE-aJVkxwDMMekZnLbeOJbSjf0rXqRAdrAA8mDcLr8U4ltppE5bPn7uOX78q9_IQos_wCxGNsOnn8c3sFN-3EuAaDoXjGlUcDpsjaRo-qqwFJB_5ZmyhaihWQW7QgY7xmrm8a1jx23FShz9VL6u-1xxD0-lLE6GyTpV7Tv_B69fwwcMxad4pv7RBDoNCeUvM2Dk7KBuwFIqcU5K8pc-tYNKqkFBMBRxZHuleXiiRDCFS_OJNZlVrdRw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTrpyF-mi0EE7vhTv9pP1SuYOUwMhlE5KwzvUWpV2S35CKyYy2cMQ8r-beEcV0uUXFmzG9D4TrT9dc34A-WSzFsyBbNqw)