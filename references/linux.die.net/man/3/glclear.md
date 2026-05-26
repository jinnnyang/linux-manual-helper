---
title: "glclear(3): clear buffers to preset values - Linux man page"
source: "https://linux.die.net/man/3/glclear"
---

# glclear(3) - Linux man page

## Name

**glClear** - clear buffers to preset values

## C Specification

void **glClear** ( GLbitfield *mask* )

## Parameters

*mask*

Bitwise OR of masks that indicate the buffers to be cleared. The four masks are **GL_COLOR_BUFFER_BIT** , **GL_DEPTH_BUFFER_BIT** , **GL_ACCUM_BUFFER_BIT** , and **GL_STENCIL_BUFFER_BIT** .

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWyMOkpDAKKV90EyP7JlKyEAfFoNty-EKBnZ6X8ct83Y89L5YpNdIPBHNU2A2k_O_Vxq_TG3eI-kDuUKxmn3IqJAQ0eg-eEW2lxxCL0oasSxD58srspPGBXP7BW3Sv6E0Snt7Z_kGn0mf_lajiYfsCie97iDJNxW69A7OUSK7IhR2KLXemN1mP2dB_Muws_O_CbS7BiMkdRu0uOyC_9ho2Ktlpu33328hQqmhwJyHHDDHeU6B8o46Jg3mCUzgJhh5IrTVFrHwgqMxp8cIAoU8bXZ4C4R-OhshG1xlEW2Kv3fcLTppXwGkWabFtiUxmZ7KYpMo3TTSTjLx0E0rkGW1Acho1EOJCrXo1azrzsQheSMG737Eo_uVIu0Kj1FaKFwwUKbXW664UqN7FE1aclHSgQ2FWHQQT8HJXnNjC6piSJ_Fi32gD_wIofG0p0dfVGYPx7WJSRaiqMDQGurrfVSTRfTVUlCxcegVnsTKpVLTKwjyqe36fw_BCTGXZQ9wS68Pn9LE2v1r_GCuN4urxL2jygl8TnB39D8R1EWr0wiM4s2Mlm_pftDc-dRyVKBWU19L80suZM8tGWqD0MbnuflHaFG40sQB3C8hwxs8N2bXI3am5Am3JCHfjYBlqquHHmuCBUvOtWQ18x3dApYVP2ySyV_s2hEGrYeVsLX4tXRw6sLL21FwG0HMd8wFc-lhQvaGgziIC7X0uGdTHwpGB_S34fXTpCAjZDJYYJczXq2tj_MLF6RhEm3z2Cg3ugug8dGB0x4JT10TjasZwiErP882iDesWhG1X_F79rW_8ujShevZdIlNxCJc8WYwnFeISyHCNIEX1hoBvvF9R-xlbCJxGD8X5tmBjaq5mtHIOPrXpzibs0DHodj_OedMdV3UzcsShMNvoQdHb4cFJ4l5KKm0LAkuzhNXlcj1XEaSsBGAM4uOiiUro8wEyejOvhUHCnjVfhM0Vp0_BWlpstTifJ8Zz2_WTeIwbSToVZcqK8R0_rWCoBzNBDIudIYKSQWj5J-VMypTNYLfwXlvkWfptk5W6NH5d9h9T2Qc44lR3T84Vba99Er6G4GzyiThNbZd-Iu-OaYDTEOPJxo9J6J8eAqZZvQE5Z__qUXhP-FKrFhCwLDr7iPcszqN-x4naga5eKjyvjROG96CbvjNGDgV1RPPLh5hDddqJpdKbfyP-ypq1-eWvkck3YmgoeOe2nVsF9ygv8B3v0n9qzPhk7Kb1Zr5b5s8zEjqMl8hCFFN5vd7LmDwAWoCeqIc87XK44EHJVl4aEL4nlxDQRGMwcXCQSqaZk-BuQr-f3YUu8cVSc3KH9qQS9rJ31Uw4PWPpThKWbhf_X_ASNFWPIDlDnN2ZV5mIFeVRYX0Gr9qp0jhxQapmESbJWU7-7xRuFKrrvGOT-4RlsEJwF8aHM2qMP1EHbqs25LJt3U4Mw5sqiRg1XgMe_ZLMK8PfdW_eLOynfhc_NVUx1uq9_swyKgpMZHxTQbyEWlBtJR7tCbyaoaAUbBDdVM6cgMUye54pLsfLTUngrzTFMBkjtoVCbUtJKzrurafeNrvLjyzXe5JY4eSKu0zJ4RZeiwpnwmVzViG_XFDdBoj_nluTTuJIX3Kb73cspgr22NGhXlr6QcL2-LJLoz6etlvswyY3mPSVc42nfDyaUnQTwPrfaysbjLWsf_AgpyMpea9Fxx0lY9WxsVtgnSJpH2SbEh-FFKJObh8qUsEMRBTdjONyJsNKiDhVmnjZTRp1r_uJZrOu585VZZEzaUQ_CAYTFSyj3wZ79YtarDoVl_USdMv9DxkZozRMgfKRSpPfrw5oh1j5JRRXcug7Owjb56OJ3QZ5YnrKXdMnDK6p3mOj2HkLdkziSevdfr3trf1CmqiAqF7rthbkmOVAGeJPbxHDiVxKvmjVKGqrNOMGS7bvR8rIy_5QsQ9n-q9K62Yipj4fudVKNkH1AX3v3JJdFEnFJ9U1zogV9bMSHkVQU3yYTOe5K9QUrUvga4AZsetIj_rTBeF2YZE507Y_pqmHXrchW6S9oahi3vYhCPeP35nJ3SyZyiX1spiAib2Gl8QR3--Jm2GW8yGvuuhNwoXLM13ArLI9-EX8oNUT0Pc5MnkmGVbYoDJluQOZOqasI8x7BFz8R0XFXfm5_sx5sF_IDLUOTo80K3GT-qoYzW6Zip-cWS2SjH1txBxFsISGqE1NxsDTwpY7YCh5lqlpec9aiwPY088MVLdw9amJ4LTSQz6tPMMWPd1puqSLRnWZCa3YhwyGcyEuTr_QX6GF-98fAhn71rH0J7aOuo2YvKbIMd_bqs5TxQd1H3UqyFDkTjFvKSLkCM19tPCw20fisBDf9GNhPsXBMapX90QspqOKYNAK9JzyKH5xDRdbWwhnbYMHnSOuk49Delcummjk6ctgBC98JfcqyAC-3XVACksPJtVz47SLKnelXnj58e5aTT1Hkc2GsyUqEmNcV1zWl2FKQ8im8rMnah4eQMQkyFH3pDDyovyjgS2uxqq1rsdZkQDe8fWA&opi=122715837)Learn moreReplayLearn more

**glClear** sets the bitplane area of the window to values previously selected by **glClearColor** , **glClearIndex** , **glClearDepth** , **glClearStencil** , and **glClearAccum** . Multiple color buffers can be cleared simultaneously by selecting more than one buffer at a time using **glDrawBuffer** .

The pixel ownership test, the scissor test, dithering, and the buffer writemasks affect the operation of **glClear** . The scissor box bounds the cleared region. Alpha function, blend function, logical operation, stenciling, texture mapping, and depth-buffering are ignored by **glClear** .

**glClear** takes a single argument that is the bitwise OR of several values indicating which buffer is to be cleared.

The values are as follows:

**GL_COLOR_BUFFER_BIT**

Indicates the buffers currently enabled for color writing.

**GL_DEPTH_BUFFER_BIT**

Indicates the depth buffer.

**GL_ACCUM_BUFFER_BIT**

Indicates the accumulation buffer.

**GL_STENCIL_BUFFER_BIT**

Indicates the stencil buffer.
The value to which each buffer is cleared depends on the setting of the clear value for that buffer.

## Notes

If a buffer is not present, then a **glClear** directed at that buffer has no effect.

## Errors

**GL_INVALID_VALUE** is generated if any bit other than the four defined bits is set in *mask* .

**GL_INVALID_OPERATION** is generated if **glClear** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGet** with argument **GL_ACCUM_CLEAR_VALUE  
glGet** with argument **GL_DEPTH_CLEAR_VALUE  
glGet** with argument **GL_INDEX_CLEAR_VALUE  
glGet** with argument **GL_COLOR_CLEAR_VALUE  
glGet** with argument **GL_STENCIL_CLEAR_VALUE**

## See Also

****glClearAccum** (3G)** , ****glClearColor** (3G)** , ****glClearDepth** (3G)** , ****glClearIndex** (3G)** , ****glClearStencil** (3G)** , ****glColorMask** (3G)** , ****glDepthMask** (3G)** , ****glDrawBuffer** (3G)** , ****glScissor** (3G)** , ****glStencilMask** (3G)**