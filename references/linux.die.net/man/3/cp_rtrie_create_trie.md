---
title: cp_rtrie_create_trie(3) - Linux man page
source: "https://linux.die.net/man/3/cp_rtrie_create_trie"
---

# cp_rtrie_create_trie(3) - Linux man page

## Name

cp_rtrie - a bit sequence radix trie implementation

## Interface

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CK4G3gaWm6fjx4d27jlHPanz6dLwFjnsV9LhOghWVH9WpqR7QdwcgZFl_VfsDrtDZIot9fU5ApwCO64zhn8eA8_LOfOUKA_agQstwrWrRprho3TMc)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvKU26PlMwQr69Vw91PZbh-syjH7Gd1e7S0X1_a0WVe0LsnquEuBGtR9qmdIhPkm0eFAtbkUFqq0CP4zT53B7FLpkzGRBPekiW5jkc4DtWReFXr7Xu789KgQp4nHt9VCP8IP8OZrA_zz9yDy40RRTzPvTkeUW7VDpUeE2KibWlfCYFyV4WTVvaMdGr4O65hcSprvDblDJ3cvHtjc0pswo6jTfYxxNKY69KxPaGcpt_Etu58-fyx5HQowVo-uRIzbKX-y2FWYzYNlRixlqKGP5QUW7oJWX3ki_0CV2e_7RenhSPJq0-uH06UB0416i3YAlLxWstbfkzpjaGRb2EziyNISi7Y4I8K3Ufma3KHG_Xi6IxJlphfokn_7HQqQfdcDyanoEJ4qrCwQDLW1uA31kiarQxeZEIoWHnwPEfF-WSivdjEQA24TvID6HpkaboZ_1dwbNvGloArBKVHIUOWSzZ5qk5htJiINYGglEoq8e5JCPKP-ate1gQYHT-DSGNGVq5A-PcHtUettVVOlul8slyVI2j-cBjjCmTtdoLLdh7pdwSRyHrLAQEcr6hT6PpmJNOCXW0z-ZmS7EchAzVbNhiBBsK01BAYWNhWY-Kiu4gOiTTKo03KAa72-X1J0eJifHbJrr_lsVst9JaSZI-u9MqEyFgPJ8keVbCtzwRzU7WZKl-H8x7xJL6RtgXyFSitCiqGj5laAl-Z3TGnENjtzVayMD84ddL7lS0y-n_Xa9skfcC_sJo0opP3ayMGGQzW7ywEV9lNYBglZoznruM1ZGjWCDAZzWCBaOF4Z8DQLRwkGRYHFLJNuEAljZoRpkUE0PNFWFaZQ1mypn3zG3Bjc6NF4wcoe7FFcNbGxoAjki2gSJe3RDogUCIFmoPBOTqTJg9za4IZ_6dnNwmXsmkrLLJiLO7r0kLRvgDQfiT1e5VOVYZRVBYuO407Qnv-y7fi9k9yFhoBluwMvXoNMEvR9lgX14Py0JZPLHMZ61pCsmqzlT8aCZ7nn1_Q__ejl1spFL1sPsu-x5YuCq65wRRUmNJ53zt79QoPNVu3PhyYzOb1f0J7oogUyJxmkp1WIRzs2yagUY7zMIJTN-9Ir6nGtDDkKdR5L7FxEx1H4m_cp_v3LdsSzC9EMQmA_IukILdeCn0MEzTc6mpD0pUsBBdXyO0u5ZDmYt5bLK05_MffhVZTFKRXKh-fczyfoxX8OHy_Cvm5zXoo2YAHoVWplx1Qx26MBGUYceJIeTuYraee-mjACkYRpvHjUL1rt1OEb7CJCzK4FiBf0ZGAqQBZt4igVux2dIsFXSIzZvOgo8MnylO686v2IHyWWSF_RYJBQhSakT_F35TngLjpc9Z3HJAd30bydFqvJ7odSpryeNDQW9S_TrxMIgr5pf1ezlYOawhOAsfMV-xLWJScq9dK9phm1s7jHzgiyFLYYdv5aDbD191TzZNBUyxoNVMnGkRFTeeIP1LqkcHU1RQvQWYi3nmq8os-zp9lupkW8VfxjGYYKbVqSvACALzpT7zjf_AxHo7xfT5Taii2e6Q-qYXLtogbj81flTbcRkA2_pC5pn_y-9-chor8xU_fvNLj5CRWq6esCT1caR0e2qepyKQOJ8NU-SnSuCpbSH6GgTmeoNryDcsZ8Enl7ATDoj0hr8Rh1CeRALWRB1rOV9MxP9qluFVcpDy9n31Nilerbu6siydT5s8VZu-I03IJbw&sai=AMfl-YQyLyOE_JYFIorwajo-EU2Ty08fE8nHK0XeZRiVy5oplQlwwiE5xdQe6mUCR4vHHFxgwgCQ42-z_XhL_ChP7mriFAMoCbXHlsWwhbixxMvdV82-Qd9YdMAwVDCZrvP_YL0G2ZCP6BsKNm2y7ySD9e-2hFF1nSYQhgMvNMORFz0C3dMUrJGmVH5921slEcb7wVZ7FdtEzo1bCUB9AuW_LebAXsQP_75WBRdQPA17IpXHyjXQSVKKoh6kVq6EIbWrJ8SShAPifa_3Ln2z5McIaMPlCxB7kLHWK2DUwK4QZ0Sj_sICaDK9GIKoledwK7kHTvR5dZXPPKwr6pbphlnnpWmVTqCZXm39sAYoRZAXxWrIke-LZfvQX2H9vG1Fd_P2poiZw1DmP4w6awTfskKfFOlog0JCnc0W0Ips8xEuU2HM3OnK0io3CHmaxlGMV9mmWOkSCwSMBKGuuMVmnB21j5j3ylHgjSXE-1F13-hZuO74QqToY9qKNgOQZ7oe4-uWGx-H2VbPVfjkb5vn8yAiUT7dGsZXlD2UWPPv404e367MwD488pfuTOBbxj-EaAYJrfdygyl5To7fnN1EBr9SOn8FY9cSiQLNPSX0EHV2gBCy_n0jZuaT121fV3mJM99i1dHqAaVQCnK4y7XDEREQ52UDzo_OsK1-h_-OqJYd-gYoP_8RGz_nEY6iAPBYXZb4A6ijjqGTcFr7CaDVc6MCxUWVHHpymjk6nwnRtWqy3vpypCEmRx8UZZdvezjfl10A2sFl1nIc42tFdC-zCS0fonrmihYANj-ujR4awphgTvebprbZuoxc_FRJQ7mugM7W6xYcmDlo6H-1g8JrnyWBGLhMmVCLMJ5Exesncw&sig=Cg0ArKJSzIQubDc5Pc6o&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXu2QHnrb5m1ojDHux-Ctj4SmtLiFhmFtw1sm5kmihIMn7_cZRWBcEXzRMP-2n6pm6L4ZZ_RagWEaH07Q3MQHUs19MlTqyEbuGxFQf6u_-1EWo1qGiQCjh7E4fAY6KtcgCUlZsAOnihDXS04UIp9xpeEJJWG0cAmQNXE4hdONiYOrSDrF8J4rGnmwZf7QPobTb6vY0MeTVXnjLlBo9B3TBRaRw2dNGOpW9S9XAJ_QcibsSb8y-2kIWhWBwdmUP47nzxzmjrWWedo6pXXjvkfs8MRkYQkbYM-nwnQcuwBhKl6D_C35WyYSB9Lpr-a4M-5krRc0bWeO2YU9gb2V_L_QHI6_SY8o1-lmCLNVmt574hKWI7gvZ0ZB2C1Ux91IwPGzVhPZziFlwIeA3qsRJseFtFKkjG47pwlThUOoG5Nri5YZDFWwLR6_l-SaueUqmirS7U1cllZs6iG4FHvoc1ziILerRJ26nLA_s1TXWzTCq00ZAIRpydfmmzE0t54WYaqBkqQqrvnUs0GLZXFtRK8Azmm4NOFplyOiTf5KmCqJT0-D7XXdjMct5-WVuweb5MKfQqDUrDb7rSLrZPADqb7tNIVOA4omNws4AO_56R684CAwpY62LFg119cwc3E8I9f9d1feXHAErdcOy1IRG1NucYMhdGowwjDIgoKIhj1rw0ndE8nTw3Dltuj1jxhRJoo2Co_yf0JF_uAEWUnowLlt6B_FKpZmK0JXGQ7Cv71N2_V4rywQFv0dz_I-W47HIRkd0vY-pJ8PuU_WXxxpG8I_VVLl5ufDhKKkOZ0ifIrGmkLdpb2IIn4Rv8ZWfGY63BHNRK65vkDGvl6aUWaz6UwWFLi6Qd-k_KlSvEIDv6hVCvAmPCWB94pbBfsQ8OuuWQmzXntOVzMJoPXBSeA1cxnudacGuppNPx_jDNpUx2Qkk24q5znmb1SN17IqUr1fixgjAyXtnvX99vf7n9DyTTTaVhU7xgjs1g8J2-8YvAqM7JCH5OxSeRCKemk9yo6IrOHg2BYoaqTJ8UguoHqpPYYNZmc2X4dOI4spQ1qScegzLlFAyqE-37AAbuRSIgynLv1IgjFWw7y9ke-JH1GaayBBB9n5Cnb-DBfQJ7qa1bIRPGsHPmSFchbKhpH28vhCZtapbtBuhhMaxk_eaH2W-DJV6cmWsdIdLUB7j7nacz60fWQ4fH6j_SaU49H18ASq2W0tNZDbbMusm-lkOdP1amyRrWYTlIgtAIFxEyiuAWvcFlg0XGfqJA4FzH6S1tQYTL8mmM08_8_3KmeK5dgowmquMVlTgKkuXBrs1z7PxLIixl2Q3diCLF5-nWyRZ-aULpS62_2h78YUDSKLxxC5ltc_hiXIeJYSYHJgDZiGr5x6ZZeLXWh7hqUvAWFLxZUGDL_8EwDYlgid4f8caHnDZs44o4AHaBCzYncHO94OGAX4aG_t5O28Y-UiF2fJ2rJhGnJL0Dlzf1vZf0ZpaTNtmK1h0Pxq6yqRBZI5JvpN-blwQPTCQxvHlatNxTcLGn9Hh4IEIU1zQg-zykl75RIyeMHK16XMBzASOEjxy7dI5zypIWbXJmB01coT8dp5vHjRWSHSOWkVK9AqnQeyCifnZmCJAal1-8sIx-2A8Xy1obvaDHPrkaLxkXfuJEwUfDepaob5p6k0bD8lLm1hXLQq0ISOVJz7xu7YJnYStiZygJ8e130wGQE3Y5iXP5IIezQKnV2ieGfrufwkw5YjVFVQlGkQpk3VgjEv6-iMd_q0aNjpX_2gpyjhUTlToedQ5ilsgkLMX0OvSEiUCGfvcledG4tFlLQQKukMNcHw0EH4MtCKTWeTQ1vtTSgnChaK15gLTF_sX0O8fEdZ7M1rHJgwL8Qh-Rz8sIb3OWW6UDrSkyZ9PJSpRM20k0JAFEjMLxnHSBUWQ2dt3EIj-zALBrD5miOQ4dl7s_I878FvONS3lkPoGdNvPTot2wkd5WVtGnvyvynKKHDV2mFSkH8d1Z6F6Jyqfb5FxMzyUFGDTdzGEDTvXnsQSvSf8Olh6nVOMbtAQW8a0jmaYtZy5Q8QChoBgmFh3fRoU4SRlk6Ob3KNGfgNdyck9Gnif8d6sTN-lb6JdhG-QdAE5PwfFwXS4EWp6Q95AObqbpDv4efvOrrs59iqTsb2MVcgXMIeOreg2s7PVLvB0wV9hiUOFf-gYVZnLKKN_2sTrdC3Qu84G6mHgFC_QKLVXkuvF848I-sXb-uG56dMd17An_o_NQLiAfbZdxwSHXdFW8ozzpXnuZNq_NI_aFqqyNS2MDpX-l_hF8nCG8zAEo5I2os1GLSIfARQos3PYCr3jznTLN4u0VXR9Nv8fjIQohbIDqjWEOghhLghM-94SXmQTbbn-aWnFH2tUBl3p1dSkLbqE4fgVxRk6OPoaYsyylswDh0jKOkw)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRXlcsaJhtZexb2vvZYdyJi6-1b75JYl502Dvh8XtO8Bx-hCRyhgR9SyBt2zrI83DUt3RSiCdgUd6q9A3z5vSEESgGBiQ)

the following is a summary of functions provided by *<cprops/rtrie.h>* .

**cp_rtrie *cp_rtrie_create(int** *mode* **);  
cp_rtrie *cp_rtrie_create_trie(int** *mode* **,**

**cp_copy_fn** *copy_leaf* **, cp_destructor_fn** *delete_leaf* **);  
int cp_rtrie_destroy(cp_rtrie *** *trie* **);  
int cp_rtrie_add(cp_rtrie *** *trie* **, cp_bstr *** *key* **, void *** *leaf* **);  
int cp_rtrie_remove(cp_rtrie *** *trie* **, cp_bstr *** *key* **, void **** *leaf* **);  
int cp_rtrie_prefix_match(cp_rtrie *** *trie* **, cp_bstr *** *key* **, void **** *leaf* **);  
void *cp_rtrie_exact_match(cp_rtrie *** *trie* **, cp_bstr *** *key* **);  
cp_vector *cp_rtrie_fetch_matches(cp_rtrie *** *trie* **, cp_bstr *** *key* **);**

**int cp_rtrie_lock(cp_rtrie *** *trie* **, int** *type* **);  
int cp_rtrie_rdlock(cp_rtrie *** *trie* **);  
int cp_rtrie_wrlock(cp_rtrie *** *trie* **);  
int cp_rtrie_unlock(cp_rtrie *** *trie* **);**

**int cp_rtrie_get_mode(cp_rtrie *** *trie* **);  
int cp_rtrie_set_mode(cp_rtrie *** *trie* **, int** *mode* **);  
int cp_rtrie_unset_mode(cp_rtrie *** *trie* **, int** *mode* **);**

## Description

**cp_rtrie** is a bit string radix tree implementation. The trie data sructure allows efficient prefix matching. Lookup time is **O** (m) = **O** (1) where m is the length of the key being matched.

**cp_rtrie_create** creates a new trie structure, which should be deallocated by calling **cp_rtrie_destroy** . **cp_rtrie_create_trie** also allows setting a *copy_leaf* function which is used when adding leaves if *mode* has the **COLLECTION_MODE_COPY** set and a *delete_leaf* function which is used when removing leaves or deleting the trie if *mode* has the **COLLECTION_MODE_DEEP** bit set.

**cp_rtrie_add** sets the mapping for the given *key* to *leaf* . **cp_rtrie_remove** removes the mapping for *key* from the trie and sets *leaf* to the removed leaf.

**cp_rtrie_prefix_match** returns the *leaf* matched by the longest prefix of *key* mapped by the trie. Eg having constructed a trie containing only the mappings "0" => "XXX" and "010" => "YYY", a search for "01010" would return "YYY".

**cp_rtrie_exact_match** returns the leaf mapped to by *key* uniquely.

**cp_rtrie_fetch_matches** returns a vector containing all values along the path represented by *key* including the exact match if it exists.

Collection mode bits may be set with **cp_rtrie_set_mode** and cleared with **cp_rtrie_unset_mode** . Note that the COLLECTION_MODE_NOSYNC bit may not be set while the calling thread owns the collection lock (ie after calling cp_rtrie_lock and before calling cp_rtrie_unlock).

Unless COLLECTION_MODE_NOSYNC is set, single trie operations are synchronized. Applications that require transaction-like operations should perform locking explicitly by calling **cp_rtrie_lock** with *type* set to COLLECTION_LOCK_WRITE or COLLECTION_LOCK_READ, or equivalently, **cp_rtrie_wrlock** or **cp_rtrie_rdlock** . When the operation is complete, the lock must be released with **cp_rtrie_unlock** .

## Return Value

**cp_rtrie_create** returns a new trie structure or NULL if a memory allocation failed.

**cp_rtrie_destroy returns 0 or -1 if** *trie* is NULL.

**cp_rtrie_add** and **cp_rtrie_remove** returns 0 on success or non-zero if a synchronization operation failed.

**cp_rtrie_prefix_match** returns the number of prefices mapping to leaves found on the way to the longest prefix, or zero if no match was found.

**cp_rtrie_exact_match** returns the leaf mapped to *key* or NULL if no such mapping exists.

**cp_rtrie_fetch_matches** returns all leaves along the path described by *key* or NULL if no matches exist or on memory allocation failure.

Retrieval and insertion functions may return NULL if locking fails. This however should not normally occur unless accessing the trie lock directly rather than performing synchronization through the api functions.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXGm1ii03R7DRAr6MS9fFTH87T1JBSu1iyMAGOnhhsxeoVgRYp21A7sVDv0gxFyec5Qps0ZR_gcokB65YHGTVjzCIVkyxQIFLqclxAsFId2SmD-1Er2nvZBL4ODaiun6tk8Hlx2sKvqM-tiotfiz0e7AvNefYfg6g6y4mP9cU1l1qw8n8FzeDyElCIyLbsCAXLUu7cj4Ozap6H7_0WQH70ifSzQdq_Cu6mJzi8pKNJXZzpuYRfpCopDGt0q11YVzmJaJ4axqyNRe4hRbsnpMHuvHjUBW-ga19RXsMKOatEsn1LeJ_ZViYZsr7pxvHfN1o-Ckq9XE3UVUAgPMyR9Lo65p6Kw4dvUN9pJUXIHYth4_rfm7bFeqisBHTJ_jOPe2JYRTLORIIK3AvzYnwHbgrxSG-0zrk39lAV7BYJCUUZxut8RfZzVwFpUvw7sfUam_4YySsdb2H9e1mSc6opnCxOMSJq40-V--A-TewRicPQkfkjoTU-gQi1WFcu2s2Dzc25dX0-7TEd-a3GQh1PWCERcze1xkeNhafqSq0Dxiok47LluDqP6Zz0_54MpQgK2-XKA61w-sa8H-3vDP3kZ3BUnQ-GScZQ5_t4FDBR14cZKwC6X09PKL6wONArEXEPOeOzIU_3zHr_UxF3csiSORu9eqDfMkUnwybdZOKIOVL3UX89Ym01CkPC20zFWljsVkUMEE_1zUebXDLLjI93rCHFyglJ9PXw_Bm3vL4k51Strb7ysiDgoovoxcGh5tGweak1ZXOAu0IlwJmdj-DRCi1Rdk57nRMxBzU3_QqzHnJGzVVTrU3m8mOpoJv-t-4ldiE0iKf0VId_yc-UlBwFmBTtkEpwp_duL8z6eNR2c5NbuLHnkl9ntBIidNrTVa0qrqJIgovDgMoSYeCa5Gw0FRcDy4F4ZOTgjGzd5clkUr7ynwQVgD2yKcqqamjaPz0X2Sev6aChX4jRxxed_fBdlDrpUP3D0bVBBqMpTOpFr3Nady0lmP68fD17oULLH8WTCrnCvudfWFfyIhSauyHJFks1k-s8Sd9Ih8pUdVtAkCWy1RY4vXZtR6yQ80kDT8CfyuziqMtupM5yAGQRndlOULPSLL3pdha1URLI-OdQn1iFJLCF9-welG0to0tPdwhwEJO047RI1h9Wit8nI4LLd2B898NC36M1dKn2LlNImGP6cy5vcoL1tY08i9WocJ2vxShthAEqJUXETAil5WYqh7ecvlNS3Hz8k1oCVQ6np6dzYeQ1q6-_5YTmkZaL8mzOfELkh4_LSMBZRGB7PWvjp_aRe4ttsg6nIcVMe8ClWLThLipBhdd-oIU-Bs5wXxZcCIbOa_mazOzVrCtI9m31glHvPRW9RNMbSahn0IONB6IjGjNyiZyjurE78Bv613MiWU6GP7UYnbyEnVhekopKqqebE-DDx91QEb5of_QY-VtxFJUROjcE-I8Je-kdRtKNb3nhgmZIGfOA32xeG4NySY0pNrE2GBfNUhAcK9eAkRDGdHcnpBwUaN3kMWXt0Dfvuafpld06YB_M20sTaxeFssLjDuLq4JLAL-0iDw6jsMaY4rUNUfPcbLyn_SN3FscQmrF_kTQL3jgvaS053xorpbsAhYg_E3TNYnASA5KFa18sd-kg2fOjiI-_6Y8EGVUrQSFhnh6fqz1meqJ9tCWmcwLbZRcQiYw8hWc8emDKuMkdjyTzlhqEXDDwUq3onCFBf9GhgZrJX11iOlPRqicZSIZDnpmY8MkZcY1uk0rtRL285UneN0GIeTN1D5CNbdz6S9BHpEpH1luz_46n6RtisKpHa9LLewlPxlAzNzpudugQoOSVxTpk0bd7NBBz_7X8hOzsbLMumm5QzqjMBMqAPvtM4vemsoDVwOC0zrOOFBQ1_1SXICp8aNp7gaXQw66995OXeEKP6rl1-vy41-R4BhvEoWFjoD_fFoy0nhYnoR6hfdhxU14XUJGdMkLZplTRqJ1C5MXrIZMNKitB7bZ_6DiCHxAhtZWkSA-82Yin-3Wt8UTuVrkm_mh9gAjcNhV4pi9HoLeK4-_kN7VyyUo1ffuHFkiD2SYp650XOiUeilXaEyTAcCSdKN_UMLE2vqKJLQjrQNKoRgIXjpe8hiHJC37Fh6hTJ3XoqDyJBKF1WLTs-s_qqXCpJlo0rqOpRxxkknLkV1IM0HnWKFu3RfxGgoAIZ1cqS0eJJsqZH22Li3RH71ERPeKso_2y7OlqtSYFNP_kmoSxu_z83k9N2uh5PmvVNj4l3cRDgA5h5u2dfymdACUTlQYo3bxZ_EtK3DSQVfl4fmOqpPH9klx_xBNQGlEQw85Mza9yyCESBkHEIWW333HUxLxs8eEGfp524KIqPZKD-6LQEV--1vHK03IeWHC2odVcTdeI-g5y79AqIFPdks0NJ8mQv896RUuJycnTvIpSIKzAMjVHg7tyZrU6am-ViYRRO4SgCgq-6JthK10AUTtfg37LLT9gq7n8AHr4AF4j2htb1Oa9vO8Dj&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR7vMCST4hdmj1-df7XGc41AqPdTs2Mk9U_LuBLtWFhOf_gyqWgDnC8SKsVSQcRUXMoEIIUjTSOQZXyDeRD5ZY4MEHhQQ)