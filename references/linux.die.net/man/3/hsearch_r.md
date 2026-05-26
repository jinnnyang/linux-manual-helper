---
title: "hsearch_r(3): hash table management - Linux man page"
source: "https://linux.die.net/man/3/hsearch_r"
---

# hsearch_r(3) - Linux man page

## Name

hcreate, hdestroy, hsearch, hcreate_r, hdestroy_r, hsearch_r - hash table management

## Synopsis

```
#include <search.h>

int hcreate(size_t   nel  );

ENTRY *hsearch(ENTRY   item  , ACTION   action  );

void hdestroy(void);

#define _GNU_SOURCE          /* See  feature_test_macros (7) */
 #include <search.h>

int hcreate_r(size_t   nel  , struct hsearch_data *  htab  );

int hsearch_r(ENTRY   item  , ACTION   action  , ENTRY **  retval  ,
              struct hsearch_data *  htab  );

void hdestroy_r(struct hsearch_data *  htab  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-AHqpd3wlVFBr59Zx2IqopHA6wspGeRmpLJuKUxR1olDp9WSpF2ytIItrGSK3lv9BUqkTesnobJkkbdQ0UlV-dXQHYw4jgabUhcqaLkzMcs9UcINnA)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvqBE-H7eGyHfwEobk5K3FOabx19lhSADRQYBp_hdmMRvFzKyA7fPRT8mi2PaO-ku83F559RlV0vVOUr-bpPHanarRw5CVFTXuZ7Mk-vtkK91z-hw8D7D13hgvjmtGcGbkSAfH57NPifwGVaxAVZuv9Q277l0ZYpwv3L1ejRzLm2M899tZl_cwbaqglfe_HJ7kVj7YE0NBW8ugp8TazFNUjHaIYk573M2NUUf6Dhz_J9_6h3yIknQgmtk4tz91XP5mCa8mfNuy3FaydKsGs1v75D1MQYG_A5L6GrFWXQ6W0n2j-yl4V2FdRTzqxDXr7Les_Vv3qtJ_GFKN_vcLL0NdOu9iDSCe87_6PpUAB7BwHluHqyuU6xKrbiEItyUMjN2gYqWJU9nFjGOLzSEwthJJd4kEWAi_v36OhGzRIpQpHPsmtgpo79T7SbtU5dKO4jmKrxU12i6o2P9ULQvpAzwXMnGMbmyD2XnTwP9icRSr0tF6XUwcC8hRepsdUeVCFE3M0QGd2GY7u7CfgkJ-TQbyLSE_ytU2OSdajhpNH3ggG6z9SBqcpjblexqxWjRehSATCuTgt5wcCBlDXGoJPBB5hSuaS2GT3bMAB6nHwMzznZXNQmzsZg1CvnEh-eFtvU6MDxmfyhe8qOMOfKs3DlBOgEUS4KGIHuRfoe96SUQwGX2HwRE2LPsZMy2RvyUEjNfm5d9Fwqgw30ppfB8ry70SoLnICuJIBk4p7i6iblRRUfn3jpzwSeui39CU1DKyn3UQ0BULoVAu0cRxKJ1w2Yz0uIlXqTOWOZk_39vkMiOIA48q8tkav-ou_7qdneZU5R0hAiGtV2upvCdtqYYEwsFeupdEl4uvlrdIaxyIdTIPYuOYO0pN7s2r204-Y9rEGCRa09dHt5vcFiNUxO7xS1oZ4u8V1fnsXmIZmIxy8_GB9LsnfYJJFzWWf7v0oXjIrLLD0diSTnAKRC10VQ2hWDjWcNNYfGL8imDK8HN4XKmfKswQp0tL5_4SvpV2jDHqUv1LCXzAVd_80NAb-Xa3O24gYTdzjMwJhLndlOmYrgeBEmWzHw-ugBWmP3NoaTMgbdnFLobdcW_lyCbv80PRGhfCq0C5bq21l_Uj50yENKOlulClBGT1uMjEIBEDftM-qx3M7QbCofrZwp5sQaj9Sexfm_OcGA7mKWcwitR7hOBeGiBO-7XopX2TMOhrfilSkg1fn2umCr2-w8fWiBF9QtG0zxLIksAVHxS98MDTKSaq2rW-on-4-_WwRpftmhTMkqYgAb9n6b8DxTBuocwZL3UJVLVmYGKZvYtQpMOINryzP4I3vyVPBfOp5yJ77o47WUgohgdyFnUNOtd8suvCwRQUeUhr5pGlWcWkgqKsYYp9FfcAHSkAbpqIyxMw1gAIixCDkI9aM496qNNel4-vnAmKo6m84flccy3CtzoWEtL_JrrzhFqZAwCd7uEQ4vlLEJp7NxmiD-3gsruE8pwQWcOWHiXCUGAsgiT19mzCIEAYRjMbwLRQUmYZSyTqsIsuvC9MgNP6i2F9pxKmqIt049XmySH6HzeqgYmOjBxEv5TfDHGim-vCp5l8rnBDNr2KD5JS0718cuKXbtEl9taOsR8YLxa6HpehzT_ewhnBVbBxQ82DP1Ji6Lc3a0LGMvwyF6dEOjWkeLCOhGlwu0aFA9XEhIExDLeIeEk-5coHTR8zq8LRV43RuRYCAFoHH--dlOgo7nfBDwTbq8hEwAnh5-_MY-mFTvjyV3wBakRjr_i3z9jJCc0TkcvPeiAXmj4o1nse2j9rDfjwV44houHw2-n06qjc8Gn2_zJADFBNemJ81QHZTFemB9aV2gC6WmWKZvtXM5Ad2ZNkj6Hge12_leI0ftooUffhMkEOcA9-7859vEupdpVxXTe8KR91MPLFplUGBF2UhnCyEQff1K_Ce2bMNzvHssj1_&sai=AMfl-YRxzIT1AX_bwMeiPkr5YmiHdRnZXSZx_H-cwwvl2IHgMCw4hJ0jQhSIrWFbT_BY1p1E3Mocnkz5mC90Y5DYLFTl2_njSCqNq72XKKkopE2saZbxziSGGdNMS3RuPo1pTJUj8zHMEhwkai7asZsFNP4ObOzpOBdHfmpSQYZ-Z2yhhjoMdlWa7W52exd63u3eV-dr-NYDza-Z1A6GWmfGMyJRrgGIYUL6v0xUsNbxA9xe4TR-8o9e6MwxUzPvgzFGVRjPCAhi5lfdKzElV-i237x25m4BOqZ0YwKsndnb8gTOnLuKFkw-jM5NjwpfO2TpN1u3_mgwqkmNRrJDw5ys9_BzJRQT6lKlnU0efxmna_XAlSPveQ7GxtWssWlRrOj_bXfTxN5lfo9mREms83p-KFpXqDV-qshrjs9bv1HW_3U5-Xpalav8hySSqZ-EHQqrmkOh22_GTIiTk2n-4IVDDYAnz67qR9xIcQB_QwGiJE4oe7vI_sH6ERKIYTKmThaAsKIg0eQO8TBONZwRWy8KrOlZO44wFjOG-dKYjgpuSWjgIijAKn4GykxGObhSMd4MmRl6zWFpw0v9hhhE5Wh99N3cdJzfP_gGsVXGcl8Znlc5zuXx-yh9rY0uno-vUNxFbHPI--vwzNShGVd85OUysgZ3La_gklGrRtJJYdK3rAvCC6_qt9kkYWPPUQLeyn-09ZrctH-Pnbsta8WAYWNkYV7F2arzSQLmqZ8TbNTijY36Y3RdheU3KDpmwyyOTrLdvaM&sig=Cg0ArKJSzHKjMfIDyPa7&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVBAUD_LTteeKyGR7Fe3Nxca-bKCZRSGfY_nLuGoPSz3f8xJcwVC9OsODmcCzjyGVLp8nspO0ZZqbuRVGDw3d2FcH_jijZ4_myTmlxmYF6KBsGuexIqgzdpMIsfhaHPAIEsc3-0Wxdd2m5TmfgjXpHLjiZM0VsaIpWTcw9b8n6DHzZriIDmDUy3Eb4Fh7PWW1BTKsfShQb0k-fAFvqafojQILOSPyns8wWQmbybO8j3E51QUC1fZQ2evpl9pd4YGSh7j7I7viOBZ1kobBocKoXyQ0DhCYWpohO5C5X1_Y5AxnBGCvDs33Y4T5OG7T99_kgGcHmzVYJnuxB8gum8JDnUtKWg2_b7mg6A-ZhHSVMVfzpVWjnFof46BYeCUOGhqiw1sBvbUayD73d3k6Eb_wpmOLAJXRurYhjxH5Vvb6e2Jl3xyyrUvFLDmWdbEVcMegJz0nxOBl51oYwTwb5qFDf8EuCkF9x6ZEHNisgRohyds_vnUUfUfrfT2jgj-IgfYleOblvp6_pigBSAeLXllP3mraqmL7ltSoMnKK0NDR2vk70BwoPCEr9Z8weELmknK2iCSqOyn1wgkWTwZ_SP7pzWaZrR9jOrLImD-rTKDvjShmgKuxDeNwSsRtsGQ0R4du4ZOrG8CUjakwsyfPuGDegE0Xf4JeBWtVTmM7l-9BPNhrIYwzUfdqmetQTMoVpdbupxedeLqfvek1Px8kjo7ScNW0xQWYc6xMYS9zgXQrXtp0asAZlchdFC4wFoHnKzVSuNFjf378dn7QheNytdz8GuUKZ90Y0CE9X_L5VjgYI2ZY6FpjdMxBA6ffP1bDNGrYdDscjedBWVGe3PA56ClVW5tnZo0-maITYBZTbDtT0tF-Pq1MUsZY9S-Ns7jshJ2-sLEDYKaxa7j8QhX6ahXSHJqoCFBxskrEfChNmqwGMqWafXBMWn3gNsqhh2c3DFE5-WJehxSS_D2ZGCeqGjd0-Hvu6SBseGCASosakC4CazqYuP7UJK-gji8cWlxGQUdE7ji1DyER99rRrP56nFMjqzQd-3U7QVJaCEv_aOxCKzLgpkhFWWY29uDc6mpuK80sPlj1T0cIKuD3uMHVVMVTt7L2mGD-GVrSnsvKUi-EpliukD7pMIt_uKig_L9Z3uIN21oyDhVwY9-YRWpJn1H9Vp1zvP_MjRYGdMg85ztGMNV-gKUa1F3yud2x10fjQdfkXCqSkIOp4HFPaYYC_BBgQI7hkfhOk8PoLd-0RRp93ZRejL2_a4FxTaw_Hq5ovlI0P-nJg7GgniZkWS11MSSbD1XMwiOCU5vjek8xx40uS2bdmmzUEkGJ0eb6vZ-TXTiHhMSxpLch4QedtUsqxvU1wn15-570nXp3tNhZELFKtvL7QcXNlg6W6qb9tfNDw3-mnBrUZbSEIENJGRhPEflmzsKhxgMA4A9FH-CgPnh0NsYWA1nvP0wbRq1P3blQ5V45pGBpD3u-HnzQLhLi2paNhs5Uk-q4MBq-GSKDKCIyfbzRM02u-6idrKJRjUUoUkM-fU_p6FvRJxOZhBPhCb-qHnWs5hVR-T-f5VjKvY8B8lzIUYgcUe9nqBlDOV9uzgFiftAkVbNHs2S6rn52dbVnq39YZ2A3IhUu86KKWhPc9iM2KidaitvOxRSJn24lRxR4Ech7V7dJ2O9DMjQ7FvJ-EFhmFJTuzVqFKBhqogB-Kf8QwMLEWOz7OYbMFP90yOLu5GyXNP-Wr3C5Whpotm0bBHDFl3DwjVu0h2O2iYVEXCvhVRPME97OwjjIHXqOjA2FhmtOmHY8ZxGBeZGH6mY3cJxG2xi32o9nTvNGqyJs22FT1iyeexjWuMjRTZQtBeOe77BPXrZ2fA5BaJ7Typj351wL974XFPqxnO6cyrfF8GvnD-wg9ast2qRyZL-y-hcfTexFH0n1JzMxHpxk7q0fdpo2qTndbASuc9wXnsl7zvx1_G2axKCyRdf2tMVkUcZYmgrJF_suh8AZIqe9YzXZBy2ZfqezdoUX5oW8fCJZ_KrZSSVMuObUHLMnNsJHMLlsO5PY0LLI2m518w0kX6IZz5QxABQiya9r1a-iWApPIP4-zty0sAUgw2hwa9GDN7jQzt-02SzzT-VR28QT7wPwqZgQu9GM6iq9I7jwrAg_yTJKCHac-FULiKje2663yGC6pLmyFBkly7LZPsGfnsWxtthLGhRi7Y_yeSePlMxFlQDmqKXiBLp7ysbuFLXoS8H4IgFrm3aksGfbvuYPVrGFmcNqAsyZ2B64H-vgZSRLS8LRAY7q3Bf2S6FcXpYhg1zwG_zgzayi1C22x0dQ)

The three functions **hcreate** (), **hsearch** (), and **hdestroy** () allow the caller to create and manage a hash search table containing entries consisting of a key (a string) and associated data. Using these functions, only one hash table can be used at a time.

The three functions **hcreate_r** (), **hsearch_r** (), **hdestroy_r** () are reentrant versions that allow a program to use more than one hash search table at the same time. The last argument, *htab* , points to a structure that describes the table on which the function is to operate. The programmer should treat this structure as opaque (i.e., do not attempt to directly access or modify the fields in this structure).

First a hash table must be created using **hcreate** (). The argument *nel* specifies the maximum number of entries in the table. (This maximum cannot be changed later, so choose it wisely.) The implementation may adjust this value upward to improve the performance of the resulting hash table.

The **hcreate_r** () function performs the same task as **hcreate** (), but for the table described by the structure **htab* . The structure pointed to by *htab* must be zeroed before the first call to **hcreate_r** ().

The function **hdestroy** () frees the memory occupied by the hash table that was created by **hcreate** (). After calling **hdestroy** () a new hash table can be created using **hcreate** (). The **hdestroy_r** () function performs the analogous task for a hash table described by **htab* , which was previously created using **hcreate_r** ().

The **hsearch** () function searches the hash table for an item with the same key as *item* (where "the same" is determined using **[strcmp](https://linux.die.net/man/3/strcmp)** (3)), and if successful returns a pointer to it.

The argument *item* is of type *ENTRY* , which is defined in *<[search.h](https://linux.die.net/include/search.h)>* as follows:

: 
  ```
  typedef struct entry {
      char *key;
      void *data;
  } ENTRY;
  ```
  
  The field *key* points to a null-terminated string which is the search key. The field *data* points to data that is associated with that key.
  
  The argument *action* determines what **hsearch** () does after an unsuccessful search. This argument must either have the value **ENTER** , meaning insert a copy of *item* (and return a pointer to the new hash table entry as the function result), or the value **FIND** , meaning that NULL should be returned. (If *action* is **FIND** , then *data* is ignored.)
  
  The **hsearch_r** () function is like **hsearch** () but operates on the hash table described by **htab* . The **hsearch_r** () function differs from **hsearch** () in that a pointer to the found item is returned in **retval* , rather than as the function result.

## Return Value

**hcreate** () and **hcreate_r** () return nonzero on success. They return 0 on error.

On success, **hsearch** () returns a pointer to an entry in the hash table. **hsearch** () returns NULL on error, that is, if *action* is **ENTER** and the hash table is full, or *action* is **FIND** and *item* cannot be found in the hash table. **hsearch_r** () returns nonzero on success, and 0 on error.

## Errors

**hcreate_r** () and **hdestroy_r** () can fail for the following reasons:

**EINVAL**

*htab* is NULL.
**hsearch** () and **hsearch_r** () can fail for the following reasons:
**ENOMEM**

*action* was **ENTER** , *key* was not found in the table, and there was no room in the table to add a new entry.

**ESRCH**

*action* was **FIND** , and *key* was not found in the table.
POSIX.1-2001 only specifies the **ENOMEM** error.

## Conforming To

The functions **hcreate** (), **hsearch** (), and **hdestroy** () are from SVr4, and are described in POSIX.1-2001. The functions **hcreate_r** (), **hsearch_r** (), and **hdestroy_r** () are GNU extensions.

## Notes

Hash table implementations are usually more efficient when the table contains enough free space to minimize collisions. Typically, this means that *nel* should be at least 25% larger than the maximum number of elements that the caller expects to store in the table.

The **hdestroy** () and **hdestroy_r** () functions do not free the buffers pointed to by the *key* and *data* elements of the hash table entries. (It can't do this because it doesn't know whether these buffers were allocated dynamically.) If these buffers need to be freed (perhaps because the program is repeatedly creating and destroying hash tables, rather than creating a single table whose lifetime matches that of the program), then the program must maintain bookkeeping data structures that allow it to free them.

## Bugs

SVr4 and POSIX.1-2001 specify that *action* is significant only for unsuccessful searches, so that an **ENTER** should not do anything for a successful search. In libc and glibc (before version 2.3), the implementation violates the specification, updating the *data* for the given *key* in this case.

Individual hash table entries can be added, but not deleted.

## Example

The following program inserts 24 items into a hash table, then prints some of them.

```
#include <stdio.h>
#include <stdlib.h>
#include <search.h>

char *data[] = { "alpha", "bravo", "charlie", "delta",
     "echo", "foxtrot", "golf", "hotel", "india", "juliet",
     "kilo", "lima", "mike", "november", "oscar", "papa",
     "quebec", "romeo", "sierra", "tango", "uniform",
     "victor", "whisky", "x-ray", "yankee", "zulu"
};

int
main(void)
{
    ENTRY e, *ep;
    int i;

    hcreate (30);

   for (i = 0; i < 24; i++) {
        e.key = data[i];
        /* data is just an integer, instead of a
           pointer to something */
        e.data = (void *) i;
        ep = hsearch(e, ENTER);
        /* there should be no failures */
        if (ep == NULL) {
            fprintf(stderr, "entry failed\n");
            exit(EXIT_FAILURE);
        }
    }

   for (i = 22; i < 26; i++) {
        /* print two entries from the table, and
           show that two are not in the table */
        e.key = data[i];
        ep = hsearch(e, FIND);
        printf("%9.9s -> %9.9s:%d\n", e.key,
               ep ? ep->key : "NULL", ep ? (int)(ep->data) : 0);
    }
    hdestroy();
    exit(EXIT_SUCCESS);
}
```

## See Also

**[bsearch](https://linux.die.net/man/3/bsearch)** (3), **[lsearch](https://linux.die.net/man/3/lsearch)** (3), **[malloc](https://linux.die.net/man/3/malloc)** (3), **[tsearch](https://linux.die.net/man/3/tsearch)** (3)