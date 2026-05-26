---
title: "glaccum(3): operate on accumulation buffer - Linux man page"
source: "https://linux.die.net/man/3/glaccum"
---

# glaccum(3) - Linux man page

## Name

**glAccum** - operate on the accumulation buffer

## C Specification

void **glAccum** ( GLenum *op* ,

GLfloat *value* )

## Parameters

*op*

Specifies the accumulation buffer operation. Symbolic constants **GL_ACCUM** , **GL_LOAD** , **GL_ADD** , **GL_MULT** , and **GL_RETURN** are accepted.

*value*

Specifies a floating-point value used in the accumulation buffer operation. *op* determines how *value* is used.

## Description

The accumulation buffer is an extended-range color buffer. Images are not rendered into it. Rather, images rendered into one of the color buffers are added to the contents of the accumulation buffer after rendering. Effects such as antialiasing (of points, lines, and polygons), motion blur, and depth of field can be created by accumulating images generated with different transformation matrices.

Each pixel in the accumulation buffer consists of red, green, blue, and alpha values. The number of bits per component in the accumulation buffer depends on the implementation. You can examine this number by calling **glGetIntegerv** four times, with arguments **GL_ACCUM_RED_BITS** , **GL_ACCUM_GREEN_BITS** , **GL_ACCUM_BLUE_BITS** , and **GL_ACCUM_ALPHA_BITS** . Regardless of the number of bits per component, the range of values stored by each component is [-1, 1]. The accumulation buffer pixels are mapped one-to-one with frame buffer pixels.

**glAccum** operates on the accumulation buffer. The first argument, *op* , is a symbolic constant that selects an accumulation buffer operation. The second argument, *value* , is a floating-point value to be used in that operation. Five operations are specified: **GL_ACCUM** , **GL_LOAD** , **GL_ADD** , **GL_MULT** , and **GL_RETURN** .

All accumulation buffer operations are limited to the area of the current scissor box and applied identically to the red, green, blue, and alpha components of each pixel. If a **glAccum** operation results in a value outside the range [-1, 1], the contents of an accumulation buffer pixel component are undefined.

The operations are as follows:

**GL_ACCUM**

Obtains R, G, B, and A values from the buffer currently selected for reading (see **glReadBuffer** ). Each component value is divided by $2 sup n^-^1$, where $n$ is the number of bits allocated to each color component in the currently selected buffer. The result is a floating-point value in the range [0, 1], which is multiplied by *value* and added to the corresponding pixel component in the accumulation buffer, thereby updating the accumulation buffer.

**GL_LOAD**

Similar to **GL_ACCUM** , except that the current value in the accumulation buffer is not used in the calculation of the new value. That is, the R, G, B, and A values from the currently selected buffer are divided by $2 sup n^-^1$, multiplied by *value* , and then stored in the corresponding accumulation buffer cell, overwriting the current value.

**GL_ADD**

Adds *value* to each R, G, B, and A in the accumulation buffer.

**GL_MULT**

Multiplies each R, G, B, and A in the accumulation buffer by *value* and returns the scaled component to its corresponding accumulation buffer location.

**GL_RETURN**

Transfers accumulation buffer values to the color buffer or buffers currently selected for writing. Each R, G, B, and A component is multiplied by *value* , then multiplied by $2 sup n^-^1$, clamped to the range [0,$~2 sup n^-^1 $], and stored in the corresponding display buffer cell. The only fragment operations that are applied to this transfer are pixel ownership, scissor, dithering, and color writemasks.
To clear the accumulation buffer, call **glClearAccum** with R, G, B, and A values to set it to, then call **glClear** with the accumulation buffer enabled.

## Notes

Only pixels within the current scissor box are updated by a **glAccum** operation.

## Errors

**GL_INVALID_ENUM** is generated if *op* is not an accepted value.

**GL_INVALID_OPERATION** is generated if there is no accumulation buffer.

**GL_INVALID_OPERATION** is generated if **glAccum** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGet** with argument **GL_ACCUM_RED_BITS  
glGet** with argument **GL_ACCUM_GREEN_BITS  
glGet** with argument **GL_ACCUM_BLUE_BITS  
glGet** with argument **GL_ACCUM_ALPHA_BITS**

## See Also

****glClear** (3G)** , ****glClearAccum** (3G)** , ****glCopyPixels** (3G)** , ****glDrawBuffer** (3G)** , ****glGet** (3G)** , ****glReadBuffer** (3G)** , ****glReadPixels** (3G)** , ****glScissor** (3G)** , ****glStencilOp** (3G)**

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUc-CSd1QBIa36kDpnLN0WUU0UvrcD6ZcjXVdSvv_oZZ8-2vu99oNx8N0w9DFb4IoNdk6bncLMTZT5pKfVHJCOdPsESz_yRkpW39sDzhDxBlnUaHLzgvuX0Ag7tuIJs82orVMJIDCibEL4d7P9zAbmNwOPSioHyy4ZPpd6G9wG7vKls4tqstryyYZcLCf-aW6YG-0YDYC8zbHGFEkfCn8zgpiZJxwMTczezc-vp8XbLoWmoNW0JXSlbuvDSzECTMiEEoH2exFExS6G13lK2hXJ7Pqt0zdkvBPP_bgLqQMbzZmOPBKrWGx7n7RIB8TEnNpCcA9WGDZohuRbELdPJfMzONvSEdNJYR8ORMvwQSYtKvgze1H1f9_0DbzbNDkKHRXGQH4XAdmpQEALy_CkvV_A9n5jU3X9GhkVbMRleCUfZO_QBZHDJtxhxmAT9BUyGiTBzDbrSrnP6B5kjoXrSmzT9JxdnzG-1OSwfxEQhHqGQ50SO7PDknLezDM-vfFDO6AWxGEfhLTBNM4PozQoMiHufRy-bn9hxBS-uimeH6NVbX-P0dTVe0WIBXS4Td470blL2yu8a69-d3x1M_4RGAwqNuR7b6iB98qn_yQeP_hH92s71P9oQfFJXHDWpbNWlj6dQwAEHE-8yGLzL84PYGRlmMIr4-QOFK4XvBiJZnmUnzrZYLKUlwlW4Biv05wJd5UgX7egGyr09mZTWhxwLrxWoKXYVzMq-O9duzV4I7tBOY1FLipZIir3S-BxusiYe8canW4J-blmyW72oVv4xXjjudK86N7p4EkbjQrGhwrCXa1-SXhzrib7bnYy2NMHJdpJww1Y-wDXw47_FgKck8viPxF8JstVpThuiETEmehcC5QK9Xijih-1_iKcmzXWUXA5IIqNbAzYrotbfHxyEhxXONCCLUGnwsm5jFVTsi_OwZo5BvZV8fxx5ZlOiqz4Z6Iuobo9OgGKXjLzSTRk0pCu9_mE-slif_l_wMBPh5KE_8_TxN__X_vX5JFwEQccjT2FnNlxVcukN9gkx1bmroB_NSaghXpatlJxz0vnj8G-ASj8JRlXPzEHXWSvXgYwcHLTYRC8VUwIY_3vDow8uDRlGuvlJmBJCbA1F9NjYXsIFejKNXoAvQYbgAmRc-mqQ9cCwnyZHoNd2vopYYrEA6zdv2M8y0vyZzBf3QBK9iimc7r8s1ZyLDMmcfBOxfJOCitDZ2hyet3vTSfNb9Bp1sZdM1hvHLw1w5akcHlIiKsZbiq0XLxbQxO1tfJIZQ6xfjEaQ0WA9QmYtpWZZUIbi_Tj7OzFUxSUrg-yUqfRynExCxqb2tKP1IBe9qlO82lqhiDAZueQgjJDX27lbhcUFp09ogBF-yLyW4Q4kGxafx8aNRUzFfIMAVXCKwWQsitVpke-iaxoW8-bNGmonnHc5F27noxt6binAwqNhJ9nECtocYRo33Dy403KPI6YtiZtY1BZlpKpqXlzwEjx5plaSn_n53wOuS1Q5TwbG10t71frta7zZPxV_cxLFty8knGHQcG-ICSRjUS09v2HU5QikdiHeFmEUhVb8eAWLI0CFr-0iQRZpieX-Y0WMUSd9Th0gdwl_gp8mikhKqplnlLGqn1mi6NMPP5B_4qw96_NIZmrB-VunJtxYarif-W-I2piV_TvQ1Eg1H7ccorpLQHKSKBUDNzLuSopABhrX4JJX-Ruqdq9aQnOdFvCzEn-kT2eaTSUNrywsZl6J6Cqe_87ip_VQlAFB9cKXB1STm8Eifl0hiNINyNUGLIP5sWRHx4Iwsj_Cd0y9AKJXQSgW_Tt_q7Z0196UzpfpEW05g3CvdzUxguctr9ZEtgZmNKTGGTBG7djUfOKw9-jXiEtX0uVTUjIFpkH6ysovebRrhVrTT-rWEIM4IbxSzuK76dIvPdWNGSRR6NziufTETpAHgCRLG7ewpzYvU_tp_xCzO0QLxfuuXAtK2Z4rg6wJGhnfHHGLonWsMAnRs4nnZNtDE8v2u5Rm_dIXuGEdrBdyLtugRrNUPYjLET2D6PHA10EVTIVGlA3JRPXm4VciIHXSBKcI4uAmCwsvyrqU-sXw2T5W5sF1TpDFLsaQR6jHPGK3xxFIb5Yldo63RikI8XzMUVx_3Is9XiQ7irGEiRDTkzfcAjADjDYs5buQ-qvzgWSEnccoSmQgUd_85hsUWVKVOiWBvmiFjUdlEN4rx-kRg1ogyqfxiMbNenItkWNWgPlicn3_hqbl55qxunRX5oZslNThWObH6OtAAcJB8-YAmoxTYrwkXczSxCDtF3OAuktP4OLnrmlfDvcyj95ABkhWxN5_kfaT_ZGcTUtTc5dp-Niw4KO3f4Sd0UfRNc8p-QbycY1MtsFAU1v-vM4bqo-Ithe9mywT0KKUsdGnoKw89tyTH9IkWgA8sXobNaQuIVlflS2_-U5-SDtyaWlv8oXxGsox22lFFqHKLurf6X79P-p4jfHuq2gubvtgN0HjH6NsabMl0KwPiOO6q7qTqBWyp6hxz34VXP0J-U5ZbpO7073xfg&opi=122715837)Learn moreReplayLearn more