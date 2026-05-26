---
title: cp_sorted_hash_get_mode(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_get_mode"
---

# cp_sorted_hash_get_mode(3) - Linux man page

## Name

cp_sorted_hash_get_mode, cp_sorted_hash_set_mode, cp_sorted_hash_unset_mode - ordered hash table collection mode

## Synopsis

#include <cprops/sorted_hash.h>

**int cp_sorted_hash_get_mode(cp_sorted_hash *** *table* **);**  
**int cp_sorted_hash_set_mode(cp_sorted_hash *** *table* **, int** *mode* **);**  
**int cp_sorted_hash_unset_mode(cp_sorted_hash *** *table* **, int** *mode* **);**

## Description

The collection mode is a superposition of bit values affecting the behavior of the table. The values affecting cp_sorted_hash behavior are:

```
COLLECTION_MODE_DEEP
COLLECTION_MODE_COPY
COLLECTION_MODE_NOSYNC
COLLECTION_MODE_MULTIPLE_VALUES
```

Setting COLLECTION_MODE_DEEP causes the table to perform destructor calls on keys and items when mappings are removed. Note that a mapping may be removed before destruction time if inserting a new mapping for an existing key.

Setting COLLECTION_MODE_COPY causes the table to insert copies of the given key and value when creating a new mapping.

Setting COLLECTION_MODE_NOSYNC disables locking on table operations.

If COLLECTION_MODE_MULTIPLE_VALUES is set, inserting a mapping for an existing key adds the new value to the list for that key. The lookup function returns a cp_vector containing mappings. This may only be set at creation time with ***cp_sorted_hash_create_by_option** (3)* and may not be altered with cp_sorted_hash_set_mode or cp_sorted_hash_unset_mode.

The mode is initially assigned at creation time. Creating the table with ***cp_sorted_hash_create_by_option** (3)* allows setting key and value constructor and destructor functions.

**cp_sorted_hash_get_mode** returns the current mode indicator.

**cp_sorted_hash_set_mode** makes a logical OR of the bits on the given *mode* parameter and the current mode setting and stores this as the new mode setting. No bits are unset. This function may fail if attempting to set COLLECTION_MODE_NOSYNC while the current thread owns the collection lock.

**cp_sorted_hash_unset mode** unsets the bits given by the *mode* parameter.

## Return Value

**cp_sorted_hash_get_mode** returns the current mode settings.  
**cp_sorted_hash_set_mode** returns 0 on success, -1 if the table is synchronized and locking failed or EINVAL if attempting to set COLLECTION_MODE_NOSYNC while the current thread owns the table lock.  
**cp_sorted_hash_unset_mode** returns 0 on success or -1 if the table is synchronized and locking failed.

## See Also

***[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3)* , ***[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3)* , ***[cp_sorted_hash_insert](https://linux.die.net/man/3/cp_sorted_hash_insert)** (3)* , ***[cp_sorted_hash_callback](https://linux.die.net/man/3/cp_sorted_hash_callback)** (3)* , ***[cp_sorted_hash_lock](https://linux.die.net/man/3/cp_sorted_hash_lock)** (3)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWTjnKuLhe0esL-D92i8LUh7-CteItrwrwZkv3Qgl8avUJNptN6cNHERl1_iYHKZMJ8YARrvkiW8LwkTP9rC2OQjwOslBGBpKehTiuz81JlDi3kg6rpejx-D45YYItY92g8Txfs6RZ1BWAzdzuZzxosmFgEpuOp68JEgXilxter5jk_RG0gfoQoLoejzs0WtlH2sOyn474A6Wh03uPS7FFqlQr-r_udHO1e_pQzSVrAKA0T2LWaSgmslOihSRvudJOGkgZIn5n4arcsuEbgNKdKaX7yvczsBAb-6xq5vEhLPJI3b2DaIzflH8PfBCeOLJApkm-GcTo5KNL3ELUS0OfYKVmjoSgzA9nRO8ZY-7jeph-H0TdrEm1FZ5YGE218mUDtR28yDEPKaDB6EJRMOWNfEAdtYT3YB19SZm_CkICv1IBi-Bk4ab7tYDfuoRnO_RWSv1sHObE4Z6dZ0vkoeUFAOteVEnUwNMBHTjzSv9RduTDyCe75wp4KzGIKW4kp4ULREGoP_Z8XImfKOJYoeNM7IqoyEGAMZFWUcXVEbqT2h68nwHerggdVrz4ZwLzVmkGQ4wRfmSJ390e36rk_lhz4v-p7G9qKX9suQK_heRVd6oKjlbFLykxLlTI_CvBw5o29TSnOVGCLT_lJ6kzJ4ew4ILeI-Aa-Os2s_sRAipMEsbrtqraiUfWDVISm-_GV3F8MQhtnWj1EG086fnhEeffCY1bBKT8Crm5FHd66O1w42UsybRmTLj76v-7xNamT4Id8Um8p-EPUIc-kJPr0LXD1x34dWKT7zQ9zJGvd0wSixmYP47fAzOfxunR0eZ5b7TWoM7oo9o6f9VxrTboheuFRETzgFsk54Y27T_ioPncEnWj50r14Vik1OejV-4oNJoTKyN1GncmYXD-aFNpkz9Qb5DW0jiReX3gXU8YRaHSJbOsKTg8VL7R_55DgV3NRPFF2H6bkUXlGmX7xvmTOnEXHazre5MNg2JHmRmhOtUkSY_t4sLErCl86IKIiFM5s4vp-U9PWluknQCpqdLvCJxAdB3RC9_JqHry6cguQLC2HRYlxWHilz7m1FBRcJanBzJmMNv9PE6mvY_tVs2iGJgm1nP1id_K8NlHihegEpAcoyCTadGc1DYVQTD6m7Oel2CFyB6qEyPJJKV6cMB1vyqkl1W1JOiEbWuTK-a5E6Fe8sP8NNgmlvKAVtewJp8WVii4ebhiJmFpJw_kpLZtPlXUEi4x6efEVM19_JgLRQRuJTtUxy8dleY_i5nfu1Fcm1_GA4F6X_GL265YHsQj41T8G3vXCrGqbFOsVe6prd-DfapTE874_ywvWqzIf-uSUKaLi4dQ0jxcNTpAM5NRw6CA9K1ajwaV_o-ltuW4eYkrNRDfTiDDoD3-lUhG0jD9wL8C8iFW7Of3QEVmuNbED200V2P5qpO6Us7UdqCwwJBWtlxsOs_WnxGAk8Gs0t73C-ncieW1f5QCnzcZFF3ZeBhMpbrchkNkbR9F3jaBXeTzTxd2_YgOJ9V6aGFhFusm4dPHfYmblnhF_-KM2m1g-mjDn_PvEtW4-AnuVr88iSYEEpmzToXJ3hJ2so4ostoPxB2uZb9JmRESb8zgVy422Fq8vCGysJilyMtXMxEkvkiIzowxNoZXOGPmu_FXxjCVAnSR55Z3Ou05sr66eCkrTrlcoHPz45vTmYhuoqs0BhvP2A_WonT2eUaTPibSgZ6oZvDulk-QDUv1nYm_u0y-PSe1f4dV0b6r3GFSqdNTcLwMcpOTyHEjuyS6h4rnCkDhxXZj4QFY0d95RMHN7tfg4FMm2_VmF_dWPWooij1zO3j7TMt_7dBK-An07TkQ8DzhCFcnszHRvdnHp6MQREuUbv5S3rOB4BX1NpYmYWk4ZP9crqDbpXKw1iq5wrAwJM6HcZbbVe0JXlnyA3h6w2dsPDYUYIn877kvCusVeE9aljz5YhDKzWQ8_zVujshRQIPSjdkGmbXkUtlwLDNV9-zIhyusi3ftf6xoMqilpLwpJOJl5D8BAdYL8tp_iY6pBMHxMvU3104RH21HO51dLPDYmZbIH1YGTrJSrHyvSCamND7oZWTXfob8SxP-UAjjHCcxCjf9z6VZxq6aHYbW5UYAQ0L9NUzraxxN5848VYwweSzFXCBX45hBDUcSVXPlt0Is87GUmo1fVZOhF6F03fX5kvXwu9YHrGKW2Yxf1cjV6zSLwPHaRiSDWDyTytaMTQ6IEZN3r-MtwgROsX6Jj8OGr2p8a22GTFPQAB4CqujbDxTiGu0cZJXxjX6YqRK4iq5RdCq5rk-0JD607qPkxj9XXYJyILbnXG3q9vay7Rj-b32rrx12dzMZV2VAa1kBek3j4gAkr-Z65PuJe8x99ewi4PNMbLybhWNUqAWI6qwp5gG0kh9d0zrGb2NbiaMSwOQH_rpdvG0ehS4RhRlHHmF37NMSU7HWP1DL5CaBBVI8qQzQ1bN66a4CZdnKOT6jk20hLTKrh5K44bA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRVjpZeUZVuMqVEbHOHzyFq5r8EW3jXNtvlF9S3VFjkTm5FmkSkhIj6wu1xqw5OnMTwpTRNL1yLIu4Mk0YZCaM1eIZvrQ)