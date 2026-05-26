---
title: tspi_hash_updatehashvalue(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_hash_updatehashvalue"
---

# tspi_hash_updatehashvalue(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_Hash_UpdateHashValue - update the hash value of a hash object

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Hash_UpdateHashValue(TSS_HHASH   hHash  , UINT32   ulDataLength  , BYTE*   rgbData  );
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVlCpNxj-sacSZ0xOta7FIL7p0JJZIxymlOuSojjPxfl565auN0UYrI5tNTm263CT-JZSjrwnKdbsBpr7lgMZ_REiXMWe6Qo_L3ptjEyVihM2a4H0rT1GGyJlLPMeTnAK8jpcXqNHZMuoOa1KxHEZHA406MX5u6IEEkdaCW74w-NRsJ3vkdjlaBbha8tqaRNIEZfMi8Rsd73_cOyfKvM_MMX_uBKbP6zNI8MmoWU--N0119suC6JqOqVwNNThNiCFlh47mLN9QDXZVRhjqqDZHdhKD4wPLpHNYonhS48BX6CeVifEol9hAZbFh9S5IQlL0JPAlU3jYwIthfuxrShtiN55IiE-uHzGiGD11RCGdhGMnos6CQmtB5fUADfBXr1gwshiE1T0DxuZXNCxLeiw59jNlWnYJk7hQVrJuy9o5pD8C9qezOgxZJ2muMjlVQ2EKWGC_dF0iNSC4gXrwU0GTmc494sEW2JXXnxp6403QoxegMsjjCbNO33ZSHelN6F4OLxROHFqJUR1w2UFB1RKV_2zHpkhAXJXMGBjJ_x6Fcmyj4c2XRCgnuuIfa_WdSsgN_ZEKkxujAPoA24mlZ0ZtgLbJfsgxrNQDCw-3MPN2SaNCIHDdBRfOhte9VOYq7_XiUzUOmR32yMte73gf-YFx09wU6sq8nKG0QTGXUWldt2ltu-AXaUVRVg1VBr1-2aNiJ2C29mTZT0ZcmNkR7mC1iTkpVut9-sh10RVYIP7UCDdHAuqmSB0sFZ242FhPzlmBR12-hCGFcsaRz6icn3evnzmN-vOuu1hYGYUPiweGk_Qe2mPwhpnmQLyiAbuusJ_gA-MRXYiCZZ7B1gqVRdXIaLGVbmGa2wgkeChMsPk9aXxXbJpXzQkNmXU1gSlwo0B5lamuzVJm2HsRINs0LMio6QiJDh1tP3xrnymogFs_cgjMoHqCvgHfo7xukPtX3AbU8vWzeiNpOLClUKasi7RQTFGwoL3NnyYAka6gEfNxFIPvjJzSe9o0p3WHtv_0RjqUoIWQOndS5jUcZm_A80F6BclRu9LgfQV1uQD5wcm3MAykoNekYZtjYzmuKTF7117AFf9Vnh0FdIDEbUEuPYb4460AN5fm7nCG7Cx-T1i_isb-4ubjX6qIicSMa0m0RlPtwL30-AWtOEYJzRQGS8my2RLOaU1sGGCttYRU3GT1gqAaC0lvAOgZpj6lgSgvuFGuCZNWVashZKH91OOIYl4GHpkVcSSQaowZ-TO-ZNOPmf0sIhQ6uOd2mDMB8CkwmayIlf2lwwiAjRIL3tCyQqKubNMUar2NcLXDTAqZYKiX1xzBvLy8yjm-GNknoupZDB5B9Hm5yCVvUF3vhrTYoKP2pIVIQXoL9tHlZmmed1u62mEK3iDS3mMMvAxIrD8QH1yHAv6ThfsWLa2dj7QP6qQgHKag2nmLhRQcfTQQjkERCUQp99v8SH5HCnc24jbXEdujKI0KV3ArDlS7Nwzss2rXallwXtaI0fQjKHZAwf7AROQ1YyXSEuO1w-8rgy0zStWQRErDXtKlSoqIkSdZ6jliLdpEqoA_8YGbOKJx1T8b_vFQfxGLatstQzqR-qS2Uf5KQHMDIsJ1821jyKNc2ceZeJ6ExTUGuRkgsF1PbFMxtWQ4OEpmSP8VO6y5iZFp6IiCyyuoo8KnyF6xZMSW4SSf7HstTwZMBE1zHXliYGk6jDags1uJ5tkYWTBnY8ShDTrLhNdCAMENmnZaK8mqJJ4UNE6a8-B9-Qa27UxGx0GzMcAQvVP9SBmuEWay8O7utpbKBFPNCcVF1F_xEMK9z8EuxbvPV7c7dbTC3A9sm0j_sj5e85faZ-_rcsBfkFssP3Dp0LsLMB76hLyU1Kfg9DkoM3GkKPm4h3uBav7ObFjmbg1ncYf10ihr-GShVk__YTK2ypXwzbicjahP1v0ahz9C2H9xusirHR4fjNye_hcdla1MyUylMcPsIe4oedHA6chwob4w1pnqoUfOGoPiYkCPuAFWwfgeRigD7uYDlMJRm89IzH6zU8FU_hHtxwBzLN--w2UELKct8DtcTZzpjOTeEXvaYqPcVO4nC0Q4NWTe-G9KFf0dfTQ7YGhlqGJl6yGdfd84N6b_8yeXbmsmDZkFFFDJIzjHIEHxu5dDHg6sllVu64mquA1VDDZUtJDCPHNGuGCpbdqFORjZeO27uHke7m2tTtq01WPxwQIp9eRrcvVFL83CFSKO_8Z1m5Rcf4RXsxsOJkYHdW1iCdYZ0Av9wcmpHkgUqkyWrQzmGdujDbFSZFoH6HBgqLaGwvfj-CmNWOw4nTLxh_5YQo91KD8W_-7CMBiFgKDLQIQCAGsDTJ3z6Chdj6QmBOBJT0qOl0jLV-riyud0-E5oURU7PRZhl8i2hELjZYBKb95QIx6S7zy77U3H9qYgc4UWWpnUod1j3h852FNiQhlBpTo-JdyJKV0u7xLJSS-Y2tVTUhM2canXoUJf4oJF8IoZv45D9ZR8f8vK9BKbRI28fNMkwIFP9X4oAxr8XwPj1zgCHMSqHVxW41RYCb7MNYJaewZbvBBQfTk0NkElLcA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSmRtQbJlKz7B_O7TP3o7GTWFHdQ5RM7GWHpVTsa5dp-4Hy60_cooYGMYJ5KiBRzDl_G2PDov41-EP6yHLp2ynaWYzzug)

**Tspi_Hash_UpdateHashValue** updates the hash value of a hash object with new information. If the object was created with the flag TSS_HASH_OTHER, then this method will return an error. **The object can't be modified after Tspi_Hash_SetHashValue, Tspi_Hash_GetHashValue, Tspi_Hash_Sign, or Tspi_Hash_VerifySignature have been called on it.**

## Parameters

**hHash**

The handle to the hash object instance whose hash value should be signed.

**ulDataLength**

Indicates the length of the data provided at the parameter *rgbData* .

**rgbData**

A pointer to the data.

## Return Codes

**Tspi_Hash_UpdateHashValue** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hHash* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

TSS_E_HASH_INVALID_LENGTH
: Hash length is inconsistent with hash algorithm.

TSS_E_HASH_NO_DATA
: Hash object has no internal hash value.

## Conforming To

**Tspi_Hash_UpdateHashValue** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_hash_gethashvalue](https://linux.die.net/man/3/tspi_hash_gethashvalue)** (3), **[tspi_hash_sign](https://linux.die.net/man/3/tspi_hash_sign)** (3), **[tspi_hash_sethashvalue](https://linux.die.net/man/3/tspi_hash_sethashvalue)** (3), **[tspi_hash_verifysignature](https://linux.die.net/man/3/tspi_hash_verifysignature)** (3).