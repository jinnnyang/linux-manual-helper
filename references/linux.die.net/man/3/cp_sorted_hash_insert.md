---
title: cp_sorted_hash_insert(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_insert"
---

# cp_sorted_hash_insert(3) - Linux man page

## Name

cp_sorted_hash_insert, cp_sorted_hash_get, cp_sorted_hash_delete, cp_sorted_hash_contains, cp_sorted_hash_callback, cp_sorted_hash_count - ordered hash table operations

## Synopsis

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUfMkDWP3Da7SUZSvfVr9SnNlajpUTsUGv9iugn0Z91ax747raBtPX2_wFiQlphxSBZI_bYG_az9Nr9ZcyusyqqFkzzQdquf-Rx4LbT1rxHqnZqQZ0Ekp2YEpyu0EPHNNbnKxUA2AAqE7t3kGAT82t28AFzGFmzBmhTv06FjAgSs5xm2CyA8CG8Gb5UB5XLERbfMLWLeBP8Bl4aa4kU7HBtemuc6lUNvGjF5G7fUb6xoMd1w_f_IWMJSmsqGiS_puNfBh67pOMxfK1BYw3RIqfWXn0oJ7G-OHR6XFmfZCYA79PYcm8BaFRvDtZVbj1lQtAeYxGTq_eXJx91SMGKDhkigJV6qbModzihVBUz6yihQZ0badmfGkjAP5BMswuPJ1Onjg_X0N2UZYVM0pW4k_TLDuBRfe607Jlva4f3Bx8hl5Ed9z1LBj3XooDeKDVO7cnYo6q435CRtZ9OHTY9-O22X5J4qMiU4d2HLD3eB1CijzVHW_jBmf3cZDP2XvJeLpMP0bUmC2VYbWxi5dnqjxmdTctH59bA3Cy_cp9YifNFuCQ3oOKmBHc5CuEhi78cJNFv2jwQTjOvvAvcemqt2bDooU2KNxssdZXSb0KXP90unhwI1DQecwsnTpAY2KobeKJ1a-ycYoWEG80wbaovJR-An1S9FMaPthAwaiCEg5XtxY5VpYSgQ1llAQrG7wtUQjj1kQjFGh-KubSQkZIh0_Q9ybngMUx12j-FqDp2BPHMfk3-CWHBJodZi_GN_y7jcf08JpZigpKGoj7lN9GinZRPLI15cXrGN8lvAe6Vs1OxHenBL0ZzFJwlJWfYO3PWctzwfl99fLEesfU6b1SIy39POCvsm_97PkuUZyDaWPmxSm7ZllWzaEd3Ow6JiQgvbsVuZowZ-TXc_xkQDlrSXUWmJZoqwP-SPACCeul7nHO53xYU6HWnPcxmL8XdNtqtuKbe_EysRC3id04XCq-JJNobIsOzqUsEMRBaHxztzwfL6bKTj7ZIDbVc--49JXGFVpwOzd2DszEtXGuifau45Aulv2yEYV198J3D7Mfb7zTPm3Bsw4Uo3GNIg30KZuCia40Rx3oV7EzsspYjlA0K92lU6JChOFFtu8OZI9LiUJ9D_9DKtdolW9VtTl29uvH5eEy04xoxdazotK2_OCV3A8zYg-yPEAbAaD3qUeI9kooSRhBzkHOyM7JpXfZocdJs9QusdnRXfHpPfDKg5gD2dMIoMGUu2TlJQrQJySGNGL2052NnzoSZJhGD_BIAMDmtMhX2T3zhxbM6_l58Rxs6-nMOMkijKqYxpUi9v4HBvJrMqEzbfywJwyy69p1eqXA7hv5Vf42Gcl97P1RuDjJd9E4uCJjtkVXvI7Hzz0OskUQ0BETQZh4wHEXJ8ioT78fs1hbDTs9O7Mm051mGzYhNBYxCJAXT4MRLsQiTmx5tgq3KU_z5Tc_V3WdBXiPMDSVFPXPQO1lTVoNtX98NiH8NuIHhmIxflEcDg_j7v0bu2muu4Zc_lmQOvh5StZbiuoQj3goFQwKXdnroPtj6JFbFv_PU-shF0ZihoF8N2vYy4YUtPuEeWCcEZvcmZ9qJXfru1gns5MJW2a4E-2w94mI6rg6xut5CxmxnRGV4SyG_gXjJueKdpkKY7gDZipd5Z1anOeh4PqMilfFTgNo-XuSw3PpsNwJoReecjjVD75GmERP3aPrhhnn6YgCT6IeVm6iJF5Q64_Q9CIhq1CbMpLwWgt_UpBge_wsecR4gmBgHPq4uSDlWWP4_QKaXdEPi3l1CPL-pfgc5OmPxiQQ7-Q3j0JbZ17NaXb73Zs6-bxkQh4O0VSaYJVQP-0jaH0BK_urgPx9S-UQHgWymRTorh71uuiqlz8MxrFwGzrC07AaQCC7p67d4fsm5Q3UNOO5Lm7wwNLQFXBAxoh8V4293HPk3BgK8RdmLk-rY7GpTdL9LGqKokAiIVjV2Xs6qR3sp98DGdHPc35F_SbTWWeqU5i0Xb5PucRiPQ-kKgRXIZsfZ2ADkw7ZTKFQibj2dgc_7ehNSa8HAJZvYajSDSX-dgTilRFoeoTate0tr57YnhXeOn5jUqcsPrSGsEbVovHaxvIVWVTMH8C3G6efv8UgaQ0AzfzuJk2B9oIEumo45HcOJidrB_uKX2FAjv7j6_k3v9-iuaORZIc1vnicD0nI13HVbcdB-QNqdXPD-VZn40I01allGwn-M8VY54R4Fyo_QzbmABIymdqYfIJdAJFd40N3c4z7DFRkrc4el5vbmG__UCHLdpl4aIL0ELAtGbvZc_GDn-Inrus4BzmQ9S-0cRMUs2kpa8B7_7AUqcGNNU61dhJ4pLMzVicfoTIwcENqWQrvxNC9UyGK3Gvkl7RzTna8yY9RhaqzZi9tVEwFTu9ZG4KMrOEja_No_kLvntu9qoA-Q7PVVmo4Bsqbl_4eq-YtKdlaefuMi0tXU_KsqM_OLbyx_J_IFOyrOTw&opi=122715837)Learn moreReplayLearn more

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

## Referenced By

**[cp_sorted_hash](https://linux.die.net/man/3/cp_sorted_hash)** (3), **[cp_sorted_hash_destroy](https://linux.die.net/man/3/cp_sorted_hash_destroy)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVI8hA0YFUZ7vsrSOwSfiUEG8zhYYo2RRYJWaMXSHEfTwT_q9HX08v1mlk30M12f8Ez1bGz5hp9iLvUjMcXq-TkjGZfh1Eg2Q2S9a17iIzAvUCta5vDLG9u_mbbGv8fBjo6laOwTaih5ZIwW5k20gedRq0uI6aZfcHWeK7iO1BAuGMSwbWDUI7f40KbenSPWNwK9plih3_U31N_0-k0ux1M4bZswuCLP6iqwDu_1-RsOAJGv-zgd_nQ8CYm91XymgHc1S-Fry7wS1RPboM5oNQJvRi9C0ZcBOQqsP8vdj47EJ_LqLQqk8zPiccuTRR2eqQ6P2k4XSBjZn3SnxWSltuVkXFx30R-QkxxBItbmKDJBiyK2CbsddD7pX-WnzyMtoyt1xHzK5vwxz-gLkjC1ND3iP-u-IMCmHBKAKCDdbwRYS2TMchBYBvoiVKNmhqHFaPieCXrHM_zfPSRZ_VI9VjJoh2IQGte2pceg8-uQfruFIJuxxGBixK7UvwdcByRgTV2EMut67rl9b4PXsERTpPLsuOlYN3YcMZ7sD01Pn2YFpnDNQBUF83YSIIxa2INZPnTEsholmdjVA7231burAfDLBJlqIz1VZjDVVhEwLeqTYAKprc7YV6nhLV2r5VkdF5Y9oPIzjw2niyu8A9zHReheNIGVj4bpSIEH3dHLfFp_dLJkd4pB03PH6A0VNnFKCAbbbZmw0aiP_OpEHF9y9S2fVLh-_DnY926_J1eeop5Qp1cTfWnYmw5SaFMhgH3bp894KKv52Ors9r5ZfRsI8TqYWo-3zhRavQNm9_Ta_ind6LXSP1KCNcI0ztmgr_m1WGBxkUaZO0f2hAdrC2N1b2-ed1L1OncQrrpptRT8All7DVc1sWIIAR5umVW95VzPIYeMrk4OzvfaSaESet-yer_gIkLEloPlRdFidL5klpiJhisAx8TP_qQjVMyLzXkXjwChqMHQ2uleuqJoePbEooaF4d0HWbjYMEwWYrW3wM-MH9MM1ltjctTE7NeOLBA3bpLz0pWCl8D35J13GSq72mLVh5HEWtHBHULb6sCKp7xsJUJmeZe2EBI4qelRmPcGmI3DoqotwxarymWr0qrf3kfE9-dxfswwQBroMShdYi8qO_Esx58_hKR8bGBp4dMryXfa52az-cZqHKM2QggwPGY_cU8Cc63Y4a72m-zaMndzLYafD-6-k7jyMEdMz8jkMyGjaiNPLPazNlkAI1iCu_JU9tXU2UCC0_YnnZvLLwMs2mZDWf0octW4CY1zkPAHyU41DZGBHve0HCShJAYfKIJIRgnFM3u5zDvqJXEDfj_mvs-ksqGy7Yskj4LGERaj3Ieksf9E-pwgtJosvig-IBnX7s7Md8wZRHmBUJnks4wOkVKqnY7oShdpPJMjS6dV6CAEk4gZMqU4R4lAqpOxLdxd34nJBRQNu006AkYhSfd7lGxvgCDckRBjA7Y9LLPK_gDWrsYblpU6oP55FHWB1pVqBH-EgyECBdbNvSZZ5MLukKUVdPAcNYI6WQ1vSYM3RqeaRo2lNq5rvN3q2DPvWdWxAH8TMeeFAr8XyzqJFWhCYYAPgsOOoUCjyuk7tnsC4GNWvB1z6kUn2_dK2mEhXsq_BrmiSzKPp6yTuSSsY7GNTam7CBQugcLUDttrddFJ58v04yvO4OR2fwwqr1uCw6vrBlnd7NsB95BvVKcEmo12Ap_GNkE3kSPsLSXRYBzQ7cjk1p_0BTSSuTrBKzACUsNnEJs-bpyS4K1U-3Qr_hvdtjvSRKEjEysNHtWO7tIusKays-EG_16yXGOAJIy1RdZSSuJdhqaac8vP9GE8UmJSNQzeGrvAfNIQeEo_a63sEo0gczK6R0LJQN7JvZuSPe2SZ0yN5DJuBFXObdBgznrEj0nAP703aUt3FGOoDZ2IQ33C5KgMoZb5DfkwQp-drHBSB7BkYmirUFJky-qDDX1MePUk2Nvn5E0rlQuDPZlVzo1CKZJ9nxKAawPVvL2B10pbJKqDK7PcJ0ZqXEUoXpj2trZUv0GKgTrDTuLHbBTy3IsYBh2wfe1F_o-sRVU-41q3naspfcySM08dwCo-32dZziw-DjK7-Hk36pMOMqP4viuN-OxdgxXGwuJXWtbi8SxeN_tm5ek_bL-bVMR2NxhTtTVanxH70AG0PFlwg4NkqXw4EkiIbPUuFOBqdQ9yuBt-z5U95Bn4cXPLi4jDIEfcZq7vtJ5YhyfgCPvpykEXAz4aSjvg512BvAjqp3golo3Y7FsI-5DkfIoGzOhCP7sagGTjWfoUbk93qMURHLB67e2rOh2y4-IdEnD2Rrz7GIfD2I35l53KWXTCFRplf7H1PPX4z_MgOd08RcvOPMg7TZtGAiVrsgmmE7LF3y2c17F2IQ0i8r7SzhJXmAMjl5ul3hvutV9q7m1McRCglc0khQDWCI0LCPLFDZpDMPwmUergj-Xf7T2uY6tobxr09V8Xk8qLgn0EkyvUkio9Y5BoLcnWhrMTTNLkmZ_&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRw3DXJE-wXhZGQY3ywcuqUTmMhsvaFodkL4fFhgi2SiZO4WGCn8Wk1DMmCmgDQziCYxdk2IVVkhU4TyKPI2uClBkTlAQ)