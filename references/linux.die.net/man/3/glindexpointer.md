---
title: glindexpointer(3) - Linux man page
source: "https://linux.die.net/man/3/glindexpointer"
---

# glindexpointer(3) - Linux man page

## Name

**glIndexPointer** - define an array of color indexes

## C Specification

void **glIndexPointer** ( GLenum *type* ,

GLsizei *stride* ,

const GLvoid **ptr* )

## Parameters

*type*

Specifies the data type of each color index in the array. Symbolic constants **GL_UNSIGNED_BYTE** , **GL_SHORT** , **GL_INT** , **GL_FLOAT** , and **GL_DOUBLE** are accepted. The initial value is **GL_FLOAT** .

*stride*

Specifies the byte offset between consecutive color indexes. If *stride* is 0 (the initial value), the color indexes are understood to be tightly packed in the array. The initial value is 0.

*ptr*

Specifies a pointer to the first index in the array. The initial value is 0.

## Description

**glIndexPointer** specifies the location and data of an array of color indexes to use when rendering. *type* specifies the data type of each color index and *stride* gives the byte stride from one color index to the next allowing vertices and attributes to be packed into a single array or stored in separate arrays. (Single-array storage may be more efficient on some implementations; see **glInterleavedArrays** .)

*type* , *stride* , and *ptr* are saved as client-side state.

The color index array is initially disabled. To enable and disable the array, call **glEnableClientState** and **glDisableClientState** with the argument **GL_INDEX_ARRAY** . If enabled, the color index array is used when **glDrawArrays** , **glDrawElements** or **glArrayElement** is called.

Use **glDrawArrays** to construct a sequence of primitives (all of the same type) from prespecified vertex and vertex attribute arrays. Use **glArrayElement** to specify primitives by indexing vertices and vertex attributes and **glDrawElements** to construct a sequence of primitives by indexing vertices and vertex attributes.

## Notes

**glIndexPointer** is available only if the GL version is 1.1 or greater.

The color index array is initially disabled, and it isn't accessed when **glArrayElement** , **glDrawElements** , or **glDrawArrays** is called.

Execution of **glIndexPointer** is not allowed between **glBegin** and the corresponding **glEnd** , but an error may or may not be generated. If an error is not generated, the operation is undefined.

**glIndexPointer** is typically implemented on the client side.

Since the color index array parameters are client-side state, they are not saved or restored by **glPushAttrib** and **glPopAttrib** . Use **glPushClientAttrib** and **glPopClientAttrib** instead.

## Errors

**GL_INVALID_ENUM** is generated if *type* is not an accepted value.

**GL_INVALID_VALUE** is generated if *stride* is negative.

## Associated Gets

**glIsEnabled** with argument **GL_INDEX_ARRAY  
glGet** with argument **GL_INDEX_ARRAY_TYPE  
glGet** with argument **GL_INDEX_ARRAY_STRIDE  
glGetPointerv** with argument **GL_INDEX_ARRAY_POINTER**

## See Also

****glArrayElement** (3G)** , ****glColorPointer** (3G)** , ****glDrawArrays** (3G)** , ****glDrawElements** (3G)** , ****glEdgeFlagPointer** (3G)** , ****glEnable** (3G)** , ****glGetPointerv** (3G)** , ****glInterleavedArrays** (3G)** , ****glNormalPointer** (3G)** , ****glPopClientAttrib** (3G)** , ****glPushClientAttrib** (3G)** , ****glTexCoordPointer** (3G)** , ****glVertexPointer** (3G)**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV2jGXYZBU00APO6VAjozm8DUvFLcYwJrAFQorStwLFDuXmaOrjujE-jBttThVwURmBVpdaK0rPFU94z26wsdugNATi-r6h79o8fXtfazSyS-VZwaiLW3-r37KXy2bz50OapXeGbkxvZ_ThfGfW6kpE_MOhwRMBplMrcYCLVSCwiuGC4wFYKnZjTLxjIWGNbk34kLxdswWcwufspSV_UVaKZEHfRMWvzj6TWTeBno_bBmdDwZzl91r8yx5zMLtqev3SBDRJG7WHkR_eVQJx5rXK0MScKJVy1je22oR3UXvigU_Ha4sUeVBgIx6HMF9TjMGANbl8BZswwT_D2lpyPAOfvN53E0J4c04V-dgGvtXJGzZjlTZXJ7G0HQOaP3q0XJu9omHOde0AY4qZGlMXRWktV9FhgvWehnxadifW80c6GWZWG5S5-e0Sxkf2l8TlLHNVA5GR9SzakFXWBIBaNXZAtIYOeiRIcGxJQ6TIp6iEkWim4S8pfNgZwhd5pg6Y6EYBRWGvLGYBsU7MWXGXkWAFwEC0GRsncx5MwzVxxhGN1gmIxxGVb25KtIuJTlwDZ5uDIedeZ0l87YZD-JhFy0PvA_ra-jyi4urEAJUsA0e8rEiIA2WabkjGWAzPoqplKzMnCAqD46tiVcPrUMfzIerML6h6NyT89NU-3rgrUxKJYvzvCfn21WCIDXTzNUBIQxJnTf-x3xuBmdCi9MhPnYT3agllkqdeo-o2SiOfDWBnWxdm0IRIoUwIcKQrO-DQ9PtfYBrnqgnr2fn09BBDAAzIY5l-TELfa7TaFN4PBM2c3rEwzVib5zG8gZsJvHDEi5ttHHzycKbXKZrHvBpEsuDaU7DxANKUKsc7CKh44u1njmPltU-L2XZwHprelM1K12pUc6HllYy0q1k8ogL_Ejh_6lJNP9GQ-wVs3uAkBkOX4gsTv99fvG1gbA6demYF-UvRzhTWGB9Q9OTozvij6cXL_-W7HU7HtjdfutY1zgksfzBz1ZcbhZoyXzHLBM13lklquueq7KiUNYvrFkxxA0GwmuZ1ETu66E10XglJc5Yt2KOSoiTf7aFF1zf9yVUJkv_YH7rkNNYTy5fUNhJqR1N5c0zYuvhrOHvAd1lxsb7Dl2G9q8UVsRv8dcoI6aNhe7KBKxlAbbEmIfhC3a4DU57_dd7tGYF0g07Vpo0QFSsj_qEMsBROsvQktT_FtXQLvdT_vO5b0o8GMxn_E0fNvWObfNo8Rjunvy06Qpcnp68CrLem1S1YbJIfh9_ynWgnk-qZvXFqceROhv_ZWz4sK9549AHBz18xoWbjbmnyLhzpgMd_mfJQQku3Z9mrAUa920cnLlSAe0YREUQ4H1f5CTexPBrCvltArP2fNWGXzwGUJZ47y8ejhN9X5u1JtS8T7zWbp3sW5CbqsfqoDt9J3Tbhsjc-G6u7qUWDAkD8u6lTPw0jp5XIIgORAoEjhZsIImHId9J1fPfEUSWzxBw4H0mQhm3Y5udSuwBmLWQeenxSriZ1lIVNQcmd2-3gkEoCHxxklgwgM0Otbmeu4YePLnRor7pz0YalTaIoJeo-DeNg8cSMOQbzLZzm3prO6EdbuyOKr0bB35Mr2QEkyTmnkHIE5tCeFfGupCjwLyhlzsvP-BSLx6NvqjxQd4Z0J61Cdf5a5rVHK1EV3yoWXJFUt1xXENq50KYv_9sWdFq9izI3XUpbJUZIi3el5q_Ljodf5y-x5AEqRV4N0-wSwAA9GWHN0WrojKHct-kvOPwdiuvR6IsuU8j8nDOCMx9C8uHnvhF2Pd7cFKu-qewYxGZ4wTU2WCuEmE_HER94mi2cJ_wwBCwpj_GGm-ijx6yeS44BzMfVLrfNxBFxLgOxq4R96FNVPpD3pXIb9pQiP-sY7EmrEXcElV779XNuVbeRJ4oUqbVoSoZlnIEtmhKiSvNRq9c_fkoRPtmagEq6zDaQdrKqExsRz73ZEn_mrpo-R6Jii3SHtuvAr0HlPyup0r2fqEGMW8owfpiM4yTDNHw5ZSbm_x5Xd5sa2pa9MZMjfYbrrWDC4cHa1k9R2AgTyMeEAPrjEv55K6eAOGiyJqzi8O6Wq1w3j4DWWZiOUM-QoKGzcx8dSzacY7uMOtdyTeMq2HFer58uuyw2WI8TUkzeQidriWR5pDiT6Y29wWKAx_n31j2PQ8L9GJxLiIkpytywDRJPUUkSif1qyXd-s_clY6QPp3cL0BTmX8BQsH_5p1HvUXhBrp8XeN_PzSDFD-52AlnF7OkN-zow6K0XeW7chyfedc_d3gDWH3kosu_NerpBOSYROMMW0f996COvQX9RjbUxiT3iCZEDlNiV8t6bGnsJe_UJkHUtberxzqxiXgrnXpnrQH2PpP9XgqAzUsi9Pa9_4Fv-oGRsVNJwFud0rpiQxhCwCLt2wolW2DN4dK6LD3QAGpPAQ8Huz1wwVi_Uft1gQGPPA5NDqIxoAQIOH1q2a8JqwOj2vQ00Rn6cDnhLzm-TJkDw5n71IoLS_vt73SFW6-9fJkj88_Cb8WkIPF_SFNk6ngO7E-v7yONTbVRZHPL6GGoSnT3zaI7AIopsLgIUuHtxeHmvPmbRUkaCrt7GMOik9me4SqZeGPzjL_UDOWGNpxIZs8RI3fsBYbQvyrzCMaABjFRZ84KCTsX6_CRGmi6-2xkzMbJFErMUsppgUP9CPf8oy6E_NIKTVekfnnfBcHErycznMsjKaSa9VC3tAtcAyEdzRzNjsGueSJOtw3aXUQ5v6vU8_YoZ7Yc_FXnf5NQHwz0KEX-Ch3sXGZ1FLgIIurDjJlyNpHwQHbG3XKqxY8DRulHverSuvkNDWxk5x4ZaeUQxCQ0mheSaKY8HI_jidZMvahPEQQIRiv091qgWUmq_Ey5uNCzmqOtb4fdVSUg4hZIYIffb2yPLeHXZCbqy4Q6v8p0QL3nErbeFBwCIpxtJjZXs3Vk20sVkKVFcPfKZ&opi=122715837)Learn moreReplayLearn more