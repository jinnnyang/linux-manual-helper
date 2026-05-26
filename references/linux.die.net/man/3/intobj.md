---
title: intobj(3) - Linux man page
source: "https://linux.die.net/man/3/intobj"
---

# intobj(3) - Linux man page

## Name

Tcl_NewIntObj, Tcl_NewLongObj, Tcl_NewWideIntObj, Tcl_SetIntObj, Tcl_SetLongObj, Tcl_SetWideIntObj, Tcl_GetIntFromObj, Tcl_GetLongFromObj, Tcl_GetWideIntFromObj - manipulate Tcl objects as integers and wide integers

## Synopsis

```
#include <tcl.h>

 Tcl_Obj *
 Tcl_NewIntObj ( intValue )

Tcl_Obj *
 Tcl_NewLongObj ( longValue )

Tcl_Obj *
                                                                        │ Tcl_NewWideIntObj ( wideValue )
                                                                        │
 Tcl_SetIntObj ( objPtr, intValue )

 Tcl_SetLongObj ( objPtr, longValue )

 Tcl_SetWideIntObj ( objPtr, wideValue )
                                                                        │
int
 Tcl_GetIntFromObj ( interp, objPtr, intPtr )

int
 Tcl_GetLongFromObj ( interp, objPtr, longPtr )

int
                                                                        │ Tcl_GetWideIntFromObj ( interp, objPtr, widePtr )
                                                                        │
```

## Arguments

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWR5rlvrQz8oHUHBEAtdEuWpkDVbk76AumdoJqOXB-tQQz8a0aHx8O5seuIB0jCl3bmpZU6NMSO99JZl7xq8JVEMIXrlV1nGcbT8f_vXgviOMS0J6mIuh6_SpdDpIhZZ8pkNy13ql39OjoWEMWb5MNfmBsONVKKGuCCjoOy_V9iXrJnaXslyusxmh6lJWoq1OtyKAC6F22QlAdgBj4VwjHqwJCMqct-kRGU1woNhTXR8D8toZcqo1fBf6iqcte-EZQr3D2sNhlaftlgd2WHNtdKEULAImZl2NO0rlfr73NWD07EEba-0ocY-VFq0Q602lXbtLPxKHz8Rv2FzPlv2y9GlK_jMifts20phjCxsaJUQxgdRzqS9deGpgVKEjQbNpBLmtA_clvJZUUcsT-uTRrFwnivkojgIevHAvR1mJfhS02NxqOHiliVltqFePYlp0PJXCEj1LHp_sNBdaa5luqoY1m9eNvTnWefXs-v4-PtYErI4_aDRBf1zGa9XKkDRDlu5iXZC-FL1F3i9cXo7dlV4mQLZEtkRCmNjm7ZWd28VnnoNRHa1k0PmbAffkiTxkKGPESURSXD0HQE_TXC4Tfl3LKetF3tbHgNI29ydxH-RnYqJ9WxQIEcb9kSPI6K83O43z2JkSZGwRmpbYS6w9sLxz_qm5tMQ8DGGdoa6NJ7L31g9uKA2CvMRxkMM4kEIMITWZjnlbkSmS5ZOkzlkpRvr1IdU8nOEneRUGtpGejsxBbdenEjoiasHe5xMWKxKdKqfHN-oz6NLU2o24E0clIv0N1M40XB_pKSOfQFbh7pjSzuCVc5txp1IQdQ7WqfMnxpfO9XEY4iMfi__B9BIBUz3D-Oo5pJn-hFWnWwSktWAJOTSNAjHws25tlX8nZsWoXThgNDCI-cqwGzJPdsDznEPDhi20_pfr3_tTZEW8ocGqUU6R8Cc2gD6ck5wN59oHPrjAgDQZcfMVnGsoMlZ3LiyBaAR1FNB7p0Es92mw2ZfeD78MlhRuWV8PZ85VF2irPZ8m_Bx-vb5nUOUG-l_HpA32JOx9dJS4wkd4VM2GskTn3i76w4HZ7vWgWj0nOl5g14_TIRmKP4e1COH5Uy64VOnRHBG1gSiLEiDOk732LuQubNWyc5bfDMbDSXBkRWkwnawN74Q1mpzh1bTPONKXRO_FT0BQKLug5A-Y4j6OFv_FDPxqcUxr-v4rx6TMfoj8503xghW_JpJWBc1bdEhAU6sfDtkg7Qn1mENhvY9t9UmRAEq8VS5ec6dwwaTGu8wEKyfl9uYYBTx-7zlHTuprsVIZ_TLjaDvZ8unUOu-8Q96ZnC8qQjdWNlVmw9d7gvPf2oOL5l0WNSc5f0ZtdrGsxNBykyC_W_OtPUexEMJuiDlinZEzU7B5eUDGqDx2oeDJ2lvPs2dCOrvyAGmAVxUQdVw5sWxQ-jISN9RkQwmVSedtXewUQebTi46IIwQE-TVgJNgFKeE9lv44B6JJ_IeK5Y5zRxg6-FWkTM3wfJ0aouj2-1qUQxiRFPJ0uvjhtZ5yUZBAT_iTMv7FthgXVN1k8EtSumwUmCyOqE05uSd3IrKu39EEK8ptue0_Tmxby2Cn-7xmA84nc4WhQT-lzl_9FMdB2ecvooXK9Q2af3WNuGqbUDAcmIgUPwEX0daHZHrzu1QC7Z0aHL_Ywn74QdgX2Nz8EV7tdjggnMziTBAIMAq7o4Ahuc3JAMgH1poDds6gb_yM0jy6N7wsqH5vUKPm7yfD4h8451j3ayjI7UbN-vZOo5_HrHPwPCCT-DGmzyHgBZw13dvBtf66nUKNd5HrCGSISa9bL5hJa2u_wjDkpWo-fpsqAd48O06g9U8vDHF-nYBwhLGMJNvhdMkCtLr1qqMp4DwBvzej4CrHgFrjWApkZ9Y7GVUgc-GsfcGgnzKFG3nBdVKneA5bAI1Xu7AELu6Ok7C3EqrQu8MFFIVdvuuYlrLZ_E7DEcx9Ju4ghxkpeKXHVTCnSE1muy0yGO0Uatw2p9PGcREh01ubUG8U_LWHvTNuOOKMnAvpw4NbfndnxiJW_nQMY3uXdw6jmhsC8ceiWtLtJnGy-6pXTmmauVKB3L0TTlOrH9eQIb_Wgam1p9GaPCZ3zeTxCvkYx3pZUUre_rpeVgrjbuAMGgqm3fPqPJOkrsEkRA1ONf8T4u5q0RlLEPYVaS2SxDMLK7JZvoqxUyBilYN4SGPLua5UBEPWciqX6TxFtCpDPmCaxwL8iTEN6daygA8_yPSYxj5p53jPILdBFZm3Ugta45nkdBpPunrzmgdpJW3LOXgDTehiA_gBngUraQBFkUfjjaC5RbcWawP_MDCR4vnJOssIs4ygSjWcHUuu2Uktp_Qj_MUNhKKg1XMhkrtPFR-pBSLedFCSwHjUVbRT1aeBe-WhU2_m2WKYXYcTTQWo6mv9y541FCSY69QaQC6NZ73ca0SC12J-V6gTUx2MSQihb_KkUY5mZJGxTvVYNyfhFGvlFdGlN1wA595-dZWntmm_WcGHHwF9RGbi5Oihq6jg&opi=122715837)Learn moreReplayLearn more

int *intValue* (in)

Integer value used to initialize or set an integer object.

long *longValue* (in)

Long integer value used to initialize or set an integer object.

Tcl_WideInt *wideValue* (in)

Wide │ integer value (minimum 64-bits wide │ where supported by the compiler) │ used to initialize or set a wide │ integer object.

Tcl_Obj **objPtr* (in/out)

For **Tcl_SetIntObj** , **Tcl_SetLongObj** , and │ **Tcl_SetWideIntObj** , this points to │ the object to be converted to │ integer type. For │ **Tcl_GetIntFromObj** , │ **Tcl_GetLongFromObj** , and │ **Tcl_GetWideIntFromObj** , this refers │ to the object from which to get an │ integer or long integer value; if │ *objPtr* does not already point to an │ integer object (or a wide integer │ object in the case of │ **Tcl_SetWideIntObj** and │ **Tcl_GetWideIntFromObj** ,) an attempt will be made to convert it to one.

Tcl_Interp **interp* (in/out)

If an error occurs during conversion, an error message is left in the interpreter's result object unless *interp* is NULL.

int **intPtr* (out)

Points to place to store the integer value obtained by **Tcl_GetIntFromObj** from *objPtr* .

long **longPtr* (out)

Points to place to store the long integer value obtained by **Tcl_GetLongFromObj** from *objPtr* .

Tcl_WideInt **widePtr* (out) │

Points │ to place to store the wide integer │ value obtained by │ **Tcl_GetWideIntFromObj** from *objPtr* .

_________________________________________________________________

## Description

These procedures are used to create, modify, and read integer and wide integer Tcl objects from C code. **Tcl_NewIntObj** , **Tcl_NewLongObj** , **Tcl_SetIntObj** , and **Tcl_SetLongObj** create a new object of integer type or modify an existing object to have integer type, and │ **Tcl_NewWideIntObj** and **Tcl_SetWideIntObj** create a new object of wide │ integer type or modify an existing object to have wide integer type. **Tcl_NewIntObj** and **Tcl_SetIntObj** set the object to have the integer value given by *intValue* , **Tcl_NewLongObj** and **Tcl_SetLongObj** set the object to have the long integer value given by *longValue* , and │ **Tcl_NewWideIntObj** and **Tcl_SetWideIntObj** set the object to have the wide │ integer value given by *wideValue* . **Tcl_NewIntObj** , **Tcl_NewLongObj** and │ **Tcl_NewWideIntObj** return a pointer to a newly created object with │ reference count zero. These procedures set the object's type to be │ integer and assign the integer value to the object's internal │ representation *longValue* or *wideValue* member (as appropriate). │ **Tcl_SetIntObj** , **Tcl_SetLongObj** and **Tcl_SetWideIntObj** invalidate any old string representation and, if the object is not already an integer object, free any old internal representation.

**Tcl_GetIntFromObj** and **Tcl_GetLongFromObj** attempt to return an integer value from the Tcl object *objPtr* , and **Tcl_GetWideIntFromObj** attempts to │ return a wide integer value from the Tcl object *objPtr* . If the object │ is not already an integer object, or a wide integer object in the case │ of **Tcl_GetWideIntFromObj** they will attempt to convert it to one. If an error occurs during conversion, they return **TCL_ERROR** and leave an error message in the interpreter's result object unless *interp* is NULL. Also, if the long integer held in the object's internal representation *longValue* member can not be represented in a (non-long) integer, **Tcl_GetIntFromObj** returns **TCL_ERROR** and leaves an error message in the interpreter's result object unless *interp* is NULL. Otherwise, all three procedures return **TCL_OK** and store the integer, long integer value or wide integer in the address given by *intPtr* , *longPtr* and │ *widePtr* respectively. If the object is not already an integer or wide integer object, the conversion will free any old internal representation.

## See Also

Tcl_NewObj, Tcl_DecrRefCount, Tcl_IncrRefCount, Tcl_GetObjResult

## Keywords

integer, integer object, integer type, internal representation, object, object type, string representation

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUeYVVBF0KHnLdJlpbniSvg6VNhfq4r-02-0Iza2OBr9tQGmYcjQhcn6Vx-J9uL10FQ7Ovhgg4Mz5zYqn2W0tOPrBidaTO74tzwPKyauiKydgKBwNhjtxXs5Vc4LnI4HBFyxOMVQzYG2TKvQq3gbFdMydZdK8di8DMgFbH-1zs5GIteWgIPwQCim17aGgQ-qJN1J1ZNOz4Mq3_e6PV3l61iXxMtO3ZDKmqrS2FJjvfTnk2dTVpzHInBKrHqD0poSjOZMz8Dn9zMq7L_O7H3ZXYI-lb9O4E9iVofJUrqFeXLbomdgzFv0MozAod1TYTqkZnTusgYrgOhCUN7EvHaP8Vd7Gfvb-PjXZYSUn9ISNhQTGjpvWw8ZCwvway7g0iDw5ILbfuV_EQEkbfrG_vRrznAY4hB3dpxfBkRc7aPpIoHAV_7ocxbkIpGdLZLGOtlStjIrw4gKr0Tf4dMBXE3gCMsZv0qAINv-yiyIt2LGaLybObyehgZZyK8BKgxSCUequ9phr53obrE7diJmaYP7KPXV1YK8YcvcKkMfZ7q_kuD2umy_qp2s3eD-bCy8HAkHUG-ZJiJ9jc4vm3Et45c0s0gVKYT-Ag1-khsV9AhevvSfV9S6_Yt4EwSAePl6g9tsLDxy1wwC__S898ntSHfsZ_5_bIx_Y059SHT1b2OMx2HKr-T4nwlsEJ9ZRVTRzvCC3gOxqqwfmT4KtlspbsTzYmV0UWd9T-mml6qj_q23TZ6fImzwuaESt5Wt2PQij-pjsJI7ISd5eCMyJmVBBaYAoxdGxzmGzaJC338EDCbZt_RN0_iG1Ik1SqspE47KAU1woZLibhNGyNjgh5vdk_kJI1uHgaCFg-Z-ZdS1WyQeUoZY7ZCKlt59ZbPS-Xp69RKor5r8Wbj6WVJrM-qpcLcvpCrhmFhcnUHjOmT9cESSz5a5kERNsntuXSPQ-LITKfsDyDe0CKPHDHdXtPIZZRmkigH4fJfTIl8iMzcMbxSgCY43hfLmu7GM4cEujx11nxdlZWki-Z2eClKvpc6c7SjT6blE8FcEG2Rn2awaJb6kGz_daXJQdnc6dkjySfOU7jhCpw2PhY8rQSlTOxjZ6MEQOioybGsb03r4JG_zLmjfxuWjSzys5o92Zx8QINeWnALghEuUdSY-G9c57T821RvgqwpGH93m7_sIP-iZ1RlqSGbmzeWBmGmBH6N-e1kdRQbNXh0aI1g3ldfNi6AljD1_ILlhQs9h5FvJbe9xSahIwK2iR6MYwMFxEtq62OaDhiWtiN5lRX3HBod9BsHU26oUUqgpVpVjb5Ypt6yqji8-jRftPvILGbgSNWaGN7nW8WFg6xsjSPPbXBnc6x8Dop3APnpZ8BQM2AvYV2z6ejE1OmNaN5RodO8BWskf-DI36ragWSnVXh6F90-lhjlDL0nA-TZq2Cq4DZxGv6025fDbgJm9wDzk9Z5PBTZJ2jQvx3wpKMj2Lus_23NQ3QQQ4cc86UDVLkU_MHIENsmgf_Xnfwy0RpjnvxPOivV62lfmg7RruQxpkzOe9KJnvwII90EmKbtB6HECcWWb1ViaNlO6gt9I1gXmU-zQCFSN4IHhaelpKr12bKNfn-jVytzhSLqf9Q72txEFoxD2hpRRZQSkWCee788e8Fskm0imG7oY_hOKvTA49KxILzfWda9KyUcnYBlThrPX0a8D3cuYFunOgEv1Imt8HQ88nOJmJX8JMQWS4jz3cl0KroUPeD7XavTOQAvQMtEbJ4f9-Zy0FY05ubGuT-NnWyYFyXyiIQvDxdRlTHRK7cjdef0KsgHb-OEgqKjOQdk0zceKcAW-1w6wxpDiXuHIUZXaIdGxuj-Ijj9eqY7w_F3seZnWELks4lAiXj7c05qbkL5WZgud4aWY1ackybRijvleET82FoeGISnQUkmLInYH0JJ_NxeIYRc07gW7ALCHM0fF-0QuNi8cN7Yq1_qWBKpSCF9nFBgHYYvvK5RSBG23g6KuMKD0NLA_MpccWJzTuiHXwU7fKhQ3APb-mJIU6n3EnJN_YM_guX9hC0eaaAOaXUnYQy_5FliIaG28L9MpUd5VUud4KfglMSFMWNrS-Aa7mAvsVUCxJaAD_3sfetYeV3TZtvxHOWv9ThDL8oeOpc01J6Gpz0_tqZREeO7Pvt6lV_r_xKXVzHLneLhYqWDwUmG8QBc55C8ZSH7m-IRQTQbz8jGUdsR50gQWJ3mYI52EGGJI1WHD6buOdzRkBoyunxLD89bcrhbdejPGSmn9fxyaoXt1gRPlu8UqrmeIWmQnuQ15GLvzICNPjyWd4auxSRH1yfmSZr386QSmJ6SWmhQtJTN9HRd1drw422lC_GbQs0XYUf58YUfvgL1U7BFD_pz1kQn53bs3EyOCpInRS4h9UpRw011Z1UHb_6TFxAWs2kfEb1jfqWDtrqncztycQAJfLdbCH6tn5SvXoEekrnutedcvUfAZXSrD2qZsD30hmr79KuRmJOuTGdxoJJns_hKGe94ELAuEdhKeqojXSD16Tb0ILIVIzOD&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR22Hf12rX4CymWOmLF6fHpBuBhBDjNnOEbXw1ePTLqTREHYwT61-OfmAOdkZPA3Ap-DDGBqx1xUpdw1ntz-j-QwQJOCA)