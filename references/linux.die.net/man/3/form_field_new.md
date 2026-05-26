---
title: "form_field_new(3): create/destroy form fields - Linux man page"
source: "https://linux.die.net/man/3/form_field_new"
---

# form_field_new(3) - Linux man page

## Name

**form_field_new** - create and destroy form fields

## Synopsis

**#include <form.h>**  
FIELD *new_field(int height, int width, int toprow, int leftcol, int offscreen, int nbuffers);  
FIELD *dup_field(FIELD *field, int toprow, int leftcol);  
FIELD *link_field(FIELD *field, int toprow, int leftcol);  
int free_field(FIELD *field);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BvsteRPCYdHe6asKpu3aJLiTB_xOAJxKK_wgMcg_24a6lnFWyKvTmjcfqqkPRTXGfzZkoMF-x3bktofyNLugtU62YcfQBuXNd0ad4DPmiEd9w2ZRE)[![Advertisement](https://s0.2mdn.net/simgad/13728076526406877140)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstH1UM6UB5INZvvkVzwZH_npNqRxRuNjJ-UAkHXObELrazd8F6jesegCTwCrBfjYjhMYmZteQKlLhXpVa7mKJdqkP8Ig1dU6T4FUL7WrB5PrRDQGE_aaCuXRWFrT3e1k4k0u2IAumnAojUr-QI7gIwtyeKdxHhu8_9cWhufpTDEw4_3Y_pQhfnr498m8RvMLSIDnJ9BKazL79eYOWQTiDiMsXeFNY3jk8_FYZMuar0bsxGDZIAClgPXPalfFgoh1GYSEhpgy07p8Om3odemN6ttaBtQ5vVKU-ECiolPpEZPhP4A7Ufqe-ogb6Yw2Wq5xDJ4-LwL-wykx2IufVPpevdr_MVCM4jq5SRs1QqymFRcFQ3OWbQyJthvl06qgdeiKJ5jWO1t_3TGNYSuG5ianJKJxpvaimoVZKROq4l2vOfGjTJuClf95hMEvRstpveonuL22DVtxaLCs98Dv-RPOrD-Yv9dRsc3MGzlqVXU-NQvIDcw2z_F_F5vNSPeXHwfctVPt09z3RxSEXNC_crIut3z_9eZwauEUvCvduJKs0pY87kzQ5uEE0JQZA4Kor6I0RgKVGkvIE5Pu0BPIJYM3z8y6tIqgazHQL41CSFmjOwHU30h--WqEeZFwIXXU4uOWLtlbtFSMrSopiDfliHCixiYZu4QAuwBIJioaeCUsLVd47Kwbp6XKtIc9bWiuo7WNAXoNWzeiZruOfZDQlTKxTaWn40KEgHMKiFpR1u9NFMcCPouP1O0C9MK5XbmW2_veqZsusnyfbxSosTNUVDXylDfFyZf_Fzv1uRMXMAn0KM6Sytjoi4E-k8lZ6dH9aOxzeE_HI7LQT_05jjYmTIjwjWITJq6rqw9-yGmvv5gYNPiJN-602VGYGiQrckAUARSdKeCOv9ZuyXyXjP0nEi4yEAQLYKS2dZjeVeZckw-rZ6wF1-jcW69CiP0LRbJC36h4lQ4H5Ok-BN8O_cUfolJVKUK6baZlJhhr66tiooXaQLOomLjETIWzfI7zT_JczkRJGugfCllW0dR6Z3AeWkbFM_pkPCoI7wXKvVvfOaJWKtgsPJv3l0oGLk1LgrHWxS2oX0-myhQXegvhUL4hZWWp_u5QB2HzfaH3WxowJCeH-braNRfG_QVgCsd_YVphFQu2CNR7-FwChv9POjitUwqLaedAv7qTh_Xica1etm5YaZ6eiZzPa7nGRaNryOlJgZcirVnTVVEecjKDOJX8ki2j7_VbIzom8BoyKWfNF1HMsGn44xdHRf325cjcj1dFz4eAwczVp3Zcn0dmHdrt05EvbY99UnM4wU4hOrrBZ6u1rXHCe6mlLHR66s2BBkfdIzXJhnbarxyjEsheuJm9TzMAPur_49WfZezEc5xSSSm9i6U1eUjspvuck7D76L7YGYAhK6f5FGwxmnFqo8ob2hC-2aSuBewYEtClYoZvUbg4nP_MLz3mmGmGeHbpR5FbF0xbRIQbF8jNw_t8g3ORORXJftfhwvkA1pj9BO7Z_XQBAbz7hxpW45IWnRlMEh59isGIzNGG1r_RdiCy0Gm13FXu1KZjWncOw9d2t2P_4POBSGSMNXwV1aB6lshdULPHv1BGlFhr9zPKWZJ_M5QVZ1N3RLFVKVH6tYLrBXMR9zlaM4P67Ku9R82wNHgd4un8ZQ75_KR5BHMkYFr_xUk_ETo_gI-BcqTJv9cP084yBHni6v8SVjgYrE3-Si38j99vqhRuM481O8vVeir_IKK0wjirBmHXF4-_SJppZBQN-6u3NdNUAANVNoTs3w6pcwOwVwYKyx36n_et3OaqbO_cO2Ucxx0WQUF76JeuJv6bJxVStfpkgHJJNtpbrbSpDxMBwem2x8EGXwBQd7cFacYnsoXlwtqfM7vzGKMrdrYqsTtTjnp-A9TdUED5TLo&sai=AMfl-YQk60Aa_MvAgYBXrCKtko4nLoiItNYMyxMkImXXidgJH4rMdMLa5glMwDYfSmDY461EWHWju7tGB27j4_uLjNgT-tZ8iLjxsFNfUTQs6FYRkS-Mx9xk9Bo9L1z-F91aopE15iN1MCzonEzlW6miPNYUP2aBLg6q9UkQFbb89KtWxzUwdl8oS6CnFziJyi17NyHkm1Q1yZKu1ondJhjul3wj7RSfabAQZFZ4r5Mxc1qXHDiYuJUmQDbwaKKyr5gRgkLFq66V8uOldLw7UpUxeg8kD7S5_1Vc3vfdy0dcq4A392LXKC2Kezn8fNmEVw6GazKyd8kq89JIUG5GLZNEju06ix1zI8fQSmthNcc7VbRbsqyOlDZ0Cb1gEv5Qap0YN6oYFoeB1um4aJg19Yz289wWKM8lFmCJtHaPBqC5Dvd8hTza0-xDe_TrMjEa2Fr4crLwL53mBy97kFLxMLp5SdST0uBWOgQtAwFBcb-Njy1k_PJW7FCZxLGwDI0Cg51KORoeV6abprmaHcYk6c4bm76PMKfVMPEnFGqzJskUZwMZ50PbYSrw5ZrJcOM_ExKAvIWAU4zDsiWgxsAEVzlvQdfR1ZXwIPhpVLeme64wLCVVAUWl-FS_Rn7qtNTQOaTVKZgMx6NCt_9oqdvSFdvBezk2-a9mB8U-SUczpVQ5oL6nYtdvW4LPujNv-2q8BupOMmUWKMuIOJhRuc9cfumVep-At9in33OOrD_taW2-H4HEp6LdMY7njZC02IOnGrOIG-U&sig=Cg0ArKJSzF7NXYC4saiL&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/paltaryuyan-bosch-wga2441xme-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Dyerine%2Bdusdu%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BPaltaryuyan%2BBosch%2BWGA2441XME%252C%2Bphoto%252C%2Bpm-18%252C%2BCOOP%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23804622216)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWenNklqdUWT3l23622TOrAjUUnQ9DU39Kk94HBwB7czSxYqqFRkT8siEKApEy5luUlMvzZ2pXcAr7mIzvD3KdB_bco8lj9RWo_IugunNEVQrf7ME9OyT4qPjr8oSg_LcZKp5iwdOlpIrxtIaEs2jg8tgGnOVGTTpNq3RDlgq3A2NQ7SenUZ2iVEkqNcLa6RG_t9AYPhQhBbPZVkatyDzZg-DrVPzoVu5-X3_mCQVW4FmjtJLi2lWENs3ixN-dPyqt7HyLZXoopVvvJhxOX6WLZUuX1mKEFaCKgSzJNQGMnp7NAr5UZXZRJozi_BD1-CozpKGN5V6inoIEFY_WqNiVQAXqjekUQbJxT3ymER4Rou_FuAHHvDyW_nKqJOB-Jp9o0ENFUv2Qz-jv08YPhC-33UPr3kZJq12Gwa7asEH0dNj5Na09fmEjmGR4B5236oaw9lhqeJBJ-E8gSKIFR93-6qYNeB1nSZ8ZUiOBtvOdHYPETza1Ll4DdQgTtBHBVKw2fMUEp4_epxo0Nhyt3ZM_VORqHlXu0JdotKX5iy6aQYGyWO92hQh28_0JvnE9_esAnZ9LrhUH6jK-k1SDtPvqmPXKtD6SPbJB96uhkrfLWj5WJxsMWvvDUwICteRyF3mbkv38e9yZbs9j48jss9jZ4CcaYAN6kM5yqj67JIsPivgTSOuiAwJwHCXuYwhJ9ObShUBSlvUTWeCofE-AQcmbN7j7Szuvb-nWW_h3jG7MG4bkKBGKYxIlUEf4Ua-nHxaItp2t7I511LQpFkI7iU1tPHDjIBGruFR9RAC44J7hd8mzVqHrxIc4arJcDqR-qQHxxUEUO5rybYUvQcHvKeRLWuBEhhEeO3TgyS4nQzpS21PHY_Q4BAyM4X_waOOFJ1vKFpIUM5wzouYzteQoI8GIrHCOqLHtmUndYEEJBwNENMRX8hoGpXYFYE8Vi6oV-btRUrqaBwowT5ZJDny2uspTGYc7394ELSrrkRU_3JL1XHU5CdBfOGq99vdG5e3nFhZLFJVZRPfiVyvwNShdpwTB_525EOZN35abPxFf5A5iTD4iT_k9f8EW7pWGmZE-keMmRohx2Ix9w5Yl5Jm29HkjkAPP_ZWFcsCbkBe9cCUcGVhxLcUkmydvzwCxnD2Ol9EVSRGDrgNXVpkZKGw7cX3cNZ4HIaB6i44tzN0QdGNPEPZqFoVCFvXq-_H7H5qvwRd-4s4PbtqSeysfUiTUUmZm3j7sMiITHcRnZYRgfdmcdRLBcJg6XAfIEaXLn8S8xS5a78qKFzEe_gbW8YrJSfEfcm_nyOtTyJbDXCp_gSIhM1qVECMDoeZX1q0OsLqnmncJbUoGnhqGiBBWbSrekGZ6EsQuYMdHl_9IN56Sh7LjrO5ZRbvhtuTr0cVlP83HjA0k_U-DFqiNDekJdRyf5vOJWS_35B4kwkN__z3Y3dH36yy-tJE3D1Onw5c-00IQYpXkBU3v17yazSyAaPFijta4xPij6zUXZAe7NXoJfuZpfsKNNX8LQvyQu59PRvNlHE7lg1iAaMTFJGqFxlfNOGTZDH-6pAtp4Cozgf5iOx-0q50kxNmc0epYwheUpGPmgDFnqN7Itk4mBzYgM7kIuUNbEztmiqQ4VOKVphq6yzrLSkyeJbLx564Ge2uDV2iQYFutek2AfBv0Gi8c2_Qh9Y35-w8cTsE_105lwEv-n4_p9Vi6Z3jromijrry6UTeCgHgQ2xGK_vLnvtOtO2kI7W_EArBDIV5ENpDUsCmBpNO9IU6vYjs2yofz3qsKaKruxXtZZCThh5ee5bSfRjrKaqGhFlsvTubBwYAc7FIkVNxaMEC1qFmyoINF-tSbRpo9-grjbO5DKNaZ3rN2cH-AxoQu_nu6rKlfcunWgOZW5E0nBqC4fIdezhY0k2FTwXkCi1FjrC6p_cTQXhb_VOi4a-1Z1_WB5PTBzdFBi400W8fitPdezFf70_pTAXKCUYT-sDbd0OZ5Xm2Z2YjqlsP2b6z1Vzt96R6s9e_Cu1K2jIFD2cPOTnRTPg9eO6lw-39ewNnosw_7bbhAR_IwKDuxIpxiZvXAoBUhJPkhK3ksYuGiiH_9GAGo_KG4H_sLscb-VCD7f60IXyFUe5mwmHDliXnc5z6X3TdG01wRnpUYrHxI2GqcumYad_GVOd6Z_PXAT7ydhiZJKMsYUpg_rr-xSSZxdhWIyXmUE85Vm4FLSif_uOJrq4Z-t_ovhmPMJmkG_qbjxDaKflD0I4wHt_arMRdqAS0QpY663wPMtbKHU_U7f3nLrtYUxq3PkotLVus5SR-QdSwlDHTHhLgFw6Q)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSkJJPtiVRTJxTssNMP9bloCKuV-OdYV-8LKoGZSCA2b1Ob82EHVP2SPu-zQ9EqmEkD6WIv53toAGgxwnrfZJpu-_kSww)

The function **new_field** allocates a new field and initializes it from the parameters given: height, width, row of upper-left corner, column of upper-left corner, number off-screen rows, and number of additional working buffers.

The function **dup_field** duplicates a field at a new location. Most attributes (including current contents, size, validation type, buffer count, growth threshold, justification, foreground, background, pad character, options, and user pointer) are copied. Field status and the field page bit are not copied.

The function **link_field** acts like **dup_field** , but the new field shares buffers with its parent. Attribute data is separate.

The function **free_field** de-allocates storage associated with a field.

## Return Value

The function, **new_field** , **dup_field** , **link_field** return **NULL** on error. They set errno according to their success:

**E_OK**

The routine succeeded.
**E_BAD_ARGUMENT**
: Routine detected an incorrect or out-of-range argument.

**E_SYSTEM_ERROR**
: System error occurred, e.g., malloc failure.

The function **free_field** returns one of the following:
**E_OK**

The routine succeeded.
**E_BAD_ARGUMENT**
: Routine detected an incorrect or out-of-range argument.

**E_CONNECTED**
: field is connected.

## See Also

**curses** (3X), **form** (3X).

## Notes

The header file **<form.h>** automatically includes the header file **<curses.h>** .

## Portability

These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.

It may be unwise to count on the set of attributes copied by **dup_field** being portable; the System V forms library documents are not very explicit about what gets copied and what does not.

## Authors

Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.