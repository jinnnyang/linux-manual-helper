---
title: glteximage2d(3) - Linux man page
source: "https://linux.die.net/man/3/glteximage2d"
---

# glteximage2d(3) - Linux man page

## Name

**glTexImage2D** - specify a two-dimensional texture image

## C Specification

void **glTexImage2D** ( GLenum *target* ,

GLint *level* ,

: 
  GLint *internalFormat* ,
  
  GLsizei *width* ,
  
  GLsizei *height* ,
  
  GLint *border* ,
  
  GLenum *format* ,
  
  GLenum *type* ,
  
  const GLvoid **pixels* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CDCN_WYgCaqSOIv7as8IPnpnNmAWepKr8hgGYu4eh8xPO--zenw4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgThAU_QWVRdg2MdxucyRo770lu9ce6nm-4Zknap5Lv8i9Qb8ewcEX_p_vrmViqCin3fCjyue91bXoSx_v9Ngyl9gtmOmFRP-7pwJB5KnzbU8w5J2PrUY4Y3gaDhrPkxTQ-Bn30-4HaofjTG3ICh9-aP5XaAWKTs2kanyccP5qm6R7VqTWt3TJkvLq0k2zyJAs4-BMYuwkMRJaBW80uo90AMfXRwXfR_Zw23a-ghYpxJq6okZ1eQPjePfE9MtsZ8EvkmMTAzVMs2se0LuavWDtKC8mYAh12ZoKQ6GhEoY63sIp8uF8AEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0YqhqNKylAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI6KKiqNKylAMVfu1MAh2eTBNT8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAADCn_EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE&num=1&cid=CAQS0QEABaugfRHHX01Qjr_pxwTi9txRuG62DqCcc2d9_vxJUtdnU_XJUHnx-KfC9VWesYqtSBf4DF8xuY0K7jICOKCwYgs3mDNu81DsLo7KqysepeJjY7abkCb0prHnFDLJZkT4Xj-f_UhlMw7OundHRBRxW-l7SFNsrZJhLVftQjY-Eg4SESOGUYqyuY0UbkxuRKT5mAylVeq7m0ayUujR83JLQMXsdgcq0uK6UWoBDx17X1FKozcdyAqurWBqs9whQw0W8avaT3myxA8rtltMdXS9-BgB&sig=AOD64_1liXrC3gLbXG1EC0aJQ_Q3D9q8Tg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CDCN_WYgCaqSOIv7as8IPnpnNmAWepKr8hgGYu4eh8xPO--zenw4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgThAU_QWVRdg2MdxucyRo770lu9ce6nm-4Zknap5Lv8i9Qb8ewcEX_p_vrmViqCin3fCjyue91bXoSx_v9Ngyl9gtmOmFRP-7pwJB5KnzbU8w5J2PrUY4Y3gaDhrPkxTQ-Bn30-4HaofjTG3ICh9-aP5XaAWKTs2kanyccP5qm6R7VqTWt3TJkvLq0k2zyJAs4-BMYuwkMRJaBW80uo90AMfXRwXfR_Zw23a-ghYpxJq6okZ1eQPjePfE9MtsZ8EvkmMTAzVMs2se0LuavWDtKC8mYAh12ZoKQ6GhEoY63sIp8uF8AEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0YqhqNKylAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI6KKiqNKylAMVfu1MAh2eTBNT8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAADCn_EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE&num=1&cid=CAQS0QEABaugfRHHX01Qjr_pxwTi9txRuG62DqCcc2d9_vxJUtdnU_XJUHnx-KfC9VWesYqtSBf4DF8xuY0K7jICOKCwYgs3mDNu81DsLo7KqysepeJjY7abkCb0prHnFDLJZkT4Xj-f_UhlMw7OundHRBRxW-l7SFNsrZJhLVftQjY-Eg4SESOGUYqyuY0UbkxuRKT5mAylVeq7m0ayUujR83JLQMXsdgcq0uK6UWoBDx17X1FKozcdyAqurWBqs9whQw0W8avaT3myxA8rtltMdXS9-BgB&sig=AOD64_1liXrC3gLbXG1EC0aJQ_Q3D9q8Tg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CDCN_WYgCaqSOIv7as8IPnpnNmAWepKr8hgGYu4eh8xPO--zenw4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgThAU_QWVRdg2MdxucyRo770lu9ce6nm-4Zknap5Lv8i9Qb8ewcEX_p_vrmViqCin3fCjyue91bXoSx_v9Ngyl9gtmOmFRP-7pwJB5KnzbU8w5J2PrUY4Y3gaDhrPkxTQ-Bn30-4HaofjTG3ICh9-aP5XaAWKTs2kanyccP5qm6R7VqTWt3TJkvLq0k2zyJAs4-BMYuwkMRJaBW80uo90AMfXRwXfR_Zw23a-ghYpxJq6okZ1eQPjePfE9MtsZ8EvkmMTAzVMs2se0LuavWDtKC8mYAh12ZoKQ6GhEoY63sIp8uF8AEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0YqhqNKylAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI6KKiqNKylAMVfu1MAh2eTBNT8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAADCn_EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE&num=1&cid=CAQS0QEABaugfRHHX01Qjr_pxwTi9txRuG62DqCcc2d9_vxJUtdnU_XJUHnx-KfC9VWesYqtSBf4DF8xuY0K7jICOKCwYgs3mDNu81DsLo7KqysepeJjY7abkCb0prHnFDLJZkT4Xj-f_UhlMw7OundHRBRxW-l7SFNsrZJhLVftQjY-Eg4SESOGUYqyuY0UbkxuRKT5mAylVeq7m0ayUujR83JLQMXsdgcq0uK6UWoBDx17X1FKozcdyAqurWBqs9whQw0W8avaT3myxA8rtltMdXS9-BgB&sig=AOD64_1liXrC3gLbXG1EC0aJQ_Q3D9q8Tg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CDCN_WYgCaqSOIv7as8IPnpnNmAWepKr8hgGYu4eh8xPO--zenw4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgThAU_QWVRdg2MdxucyRo770lu9ce6nm-4Zknap5Lv8i9Qb8ewcEX_p_vrmViqCin3fCjyue91bXoSx_v9Ngyl9gtmOmFRP-7pwJB5KnzbU8w5J2PrUY4Y3gaDhrPkxTQ-Bn30-4HaofjTG3ICh9-aP5XaAWKTs2kanyccP5qm6R7VqTWt3TJkvLq0k2zyJAs4-BMYuwkMRJaBW80uo90AMfXRwXfR_Zw23a-ghYpxJq6okZ1eQPjePfE9MtsZ8EvkmMTAzVMs2se0LuavWDtKC8mYAh12ZoKQ6GhEoY63sIp8uF8AEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY0YqhqNKylAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI6KKiqNKylAMVfu1MAh2eTBNT8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAADCn_EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE&num=1&cid=CAQS0QEABaugfRHHX01Qjr_pxwTi9txRuG62DqCcc2d9_vxJUtdnU_XJUHnx-KfC9VWesYqtSBf4DF8xuY0K7jICOKCwYgs3mDNu81DsLo7KqysepeJjY7abkCb0prHnFDLJZkT4Xj-f_UhlMw7OundHRBRxW-l7SFNsrZJhLVftQjY-Eg4SESOGUYqyuY0UbkxuRKT5mAylVeq7m0ayUujR83JLQMXsdgcq0uK6UWoBDx17X1FKozcdyAqurWBqs9whQw0W8avaT3myxA8rtltMdXS9-BgB&sig=AOD64_1liXrC3gLbXG1EC0aJQ_Q3D9q8Tg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMI5J6iqNKylAMVfu1MAh2eTBNTEAEYASAAEgKaQPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUn5YIL9_0iaPx80hmVEhlAoH059g03FWx_Bv57C0gANq9504chnndN-qexkk7jgxSSO9M46n6W2zXMhXO02p_Lg6fsPtNZsIrmmAXso5TZy0Xw35M0Awa8D5om5KgcG64Qy4Muu2ZUOzW1bSezsU8nQ_st7wzNECVdgI5xHOPodK3DMXI0hTD-nK69I8QXNusqk3i-xCDikX_8iKueG7hCn69lBBK0PxDSqTLTO7rtqHkEZjyLElox0BV9CPQFjRZLN9mVIruXKQtffo2Fl3jpbbVFHPnYW-u15awSOmQ20ogtKwLR17Clo2K6TqtUjttGW93Nj9YiambgV8TbehDbqfN6cfJKTdte-pUFXhdda2owexqlfn1s9vfIxMDdnTqGo0iC33gF0nyjO5ses1EwTNvqGGN6l0cZED_5mRkn0nmKUqEml3gHjS1TX89t6170Ob5McVXlpGVgf05509L_3WmQWFFS2_99QdSDLIQfoq5gAao3IJJr8cYwwXiyKkW2KCaILCl87OwCIzxTUTJzOfBXBkdl8NqMXrwF39mDJvFcgsorlS_uS9TdrEKjOVKYKe1I9NWIv8qHIiYWRcC6qT6OfYO8nmCP-IrU2XJO5D_4OB66nMMZfjKqPRJzr_vfRelEH2FupJDsEV-t1yOyh9bfPHdk7yH9EHOwi6U2z2NcCy2UDjcLAw3Z6SAKEAMP7_IRNnXWQ1Xru3Kyp_8sHL0Cft67-w5prJj9H-iiXZOE2E8f8yxe4GItvGkHz5XNtR1ICU8QglNC0Y64etktofN2WdBvoy9K4SP0K_FdogQ5GoUyemxQVE6zJ2RfOIH7jK_8fqnJ5UBA_mqOYKegfAnIyIudH3Ck-F8CyHDlS3WqVOyV21pwAUtdKpEIqs6mIEynnfOpc3YkVln1wFO5BCSVlRN4RRqf_-kgdqVpLm54dFl4U-iKL0DXWVf3C2XYqZsl58QPSNdwouZORoAnMhi63fOl1pE_F2wbl-nMoV8vNRq2JTbpB5-gcB9szBdmrGOXWKGura7LMmPVlCSnuaBpzRQ0vcfJlF8qf0KP_frSTPg-baO_Xt2ioQphJIiju8S3A0HLZ49F1NR6uKwdib3UUH-7ou3YeT6DFLtZQ9kdDVJ_IXUOmn8EzVVg3XG27o9g1d87q5nYBAddRzFJLWlm9ggVagRl_wejYp0VIEH5svL1oAMOXi34n0cEmzeg-oxVxt4_AUuJC_XRw3IwQu1Y9-JNmqhL7i2kdBBq6k7WFaJ2YUpe5xZcRVblu5BAbp2z4Mx_LBJgUmvuUv5cDnbHndNikGzs1jME4su6JhkFsTPHCc910f6q_4_pQiUn0wr4tm3nUKCIrssvJ6E45Z-1Tlpj1oRAo8sCnj2PRmg7ZvQEYoFEtbDa-nacBDUT5Iy62xe0Wp5py2jaYlWrVF6k52i73urcDsohJ4O6-7ZwEn481kIS3sY7zXy_YTcDzaDNqXb8l7e83EFXtBPeH6h5S8TaNdZdo__WXcyh01yu8NdoUD2cxUHa8CqQjbC0uhvsqtXlm379dr0jfnbGYSPV5yvs0YP5EEqo0D88LZUhUqj_k-DnosWRSFHCWBwjoUjZHoQAQgwRLeb6u9uPYBLHYHHa7eJU2xf84uay-pbZvN96Q2G1RPXY9DGvQsteKhOF3UFGdTxjyxbP_9E4JRRNI4FNLyHniCxO0qn2mHSDvmZuHKOpW7IkJWrWB8h3UXPprqhxHncZAyaPPMFlmkDoZpTjwq_9fL09F-LR4guK4n0Uh3fU1JtymFYtD3YNYwXQqyt4iUc_-kJna2sC64J8Ex-YSyDfmO5Ab0QWco0EPGHPNWd4wJXk_bL9YmKiaXXeiwb7VW8fqaYerchs1fr3ZC8aPmxUBdsSolLhgSM-T6oQcMciX_zT0g1o8F5jXHDnfsAGFG1G4LIPNa9-E5ervIiAbh0kEl0FNQNl46tl3fCQVXkyD9IY80hvbJdKgEDymR2wkAhRWoTAPxBSAHCgX5-x_RFxshFXdv4SAJ_25LsFTKmKdc6QtWtXdH8VYvj1cCCIx7jupzwX2EDx91KlCPTK2k7uDAveuWYNMynow4AYgXrp4D91M1DRlbEXBbIfut-yU8QsUrMH0r1TyLA37p9ynUQCvwwmk57ehSCnfFQT7gH4j3nzZEvUM3RPB8SYxJo-FF375eZJP3bz4v3XVKXhGFftWXTHAQqRLS6UZ9M856R9HjDTfVF3Bm7EGPFstB1yntsQVR7s4IBKVKsy2I7H6Unyx6R4Knbn0l4r7-kORaEJCXL9D0Z4IfpgJ_KtuwovCszsbl6PXPfuDJWGy_3reZx5ifwZMOpVMioskBESUu9d-U_J1___5Aka4fiEfHbwPGaNocG0AmCrillfHLpv5QeKGFyAlnr47umimwJfaw&opi=122715837)

*target*

Specifies the target texture. Must be **GL_TEXTURE_2D** or **GL_PROXY_TEXTURE_2D** .

*level*

Specifies the level-of-detail number. Level 0 is the base image level. Level *n* is the *n* th mipmap reduction image.

*internalFormat*

Specifies the number of color components in the texture. Must be 1, 2, 3, or 4, or one of the following symbolic constants: **GL_ALPHA** , **GL_ALPHA4** , **GL_ALPHA8** , **GL_ALPHA12** , **GL_ALPHA16** , **GL_LUMINANCE** , **GL_LUMINANCE4** , **GL_LUMINANCE8** , **GL_LUMINANCE12** , **GL_LUMINANCE16** , **GL_LUMINANCE_ALPHA** , **GL_LUMINANCE4_ALPHA4** , **GL_LUMINANCE6_ALPHA2** , **GL_LUMINANCE8_ALPHA8** , **GL_LUMINANCE12_ALPHA4** , **GL_LUMINANCE12_ALPHA12** , **GL_LUMINANCE16_ALPHA16** , **GL_INTENSITY** , **GL_INTENSITY4** , **GL_INTENSITY8** , **GL_INTENSITY12** , **GL_INTENSITY16** , **GL_R3_G3_B2** , **GL_RGB** , **GL_RGB4** , **GL_RGB5** , **GL_RGB8** , **GL_RGB10** , **GL_RGB12** , **GL_RGB16** , **GL_RGBA** , **GL_RGBA2** , **GL_RGBA4** , **GL_RGB5_A1** , **GL_RGBA8** , **GL_RGB10_A2** , **GL_RGBA12** , or **GL_RGBA16** .

*width*

Specifies the width of the texture image. Must be $2 sup n ~+~ 2 ( "border" )$ for some integer $n$. All implementations support texture images that are at least 64 texels wide.

*height*

Specifies the height of the texture image. Must be $2 sup m ~+~ 2 ( "border" )$ for some integer $m$. All implementations support texture images that are at least 64 texels high.

*border*

Specifies the width of the border. Must be either 0 or 1.

*format*

Specifies the of the pixel data. The following symbolic values are accepted: **GL_COLOR_INDEX** , **GL_RED** , **GL_GREEN** , **GL_BLUE** , **GL_ALPHA** , **GL_RGB** , **GL_BGR GL_RGBA** , **GL_BGRA** , **GL_LUMINANCE** , and **GL_LUMINANCE_ALPHA** .

*type*

Specifies the data type of the pixel data. The following symbolic values are accepted: **GL_UNSIGNED_BYTE** , **GL_BYTE** , **GL_BITMAP** , **GL_UNSIGNED_SHORT** , **GL_SHORT** , **GL_UNSIGNED_INT** , **GL_INT** , **GL_FLOAT** , **GL_UNSIGNED_BYTE_3_3_2** , **GL_UNSIGNED_BYTE_2_3_3_REV** , **GL_UNSIGNED_SHORT_5_6_5** , **GL_UNSIGNED_SHORT_5_6_5_REV** , **GL_UNSIGNED_SHORT_4_4_4_4** , **GL_UNSIGNED_SHORT_4_4_4_4_REV** , **GL_UNSIGNED_SHORT_5_5_5_1** , **GL_UNSIGNED_SHORT_1_5_5_5_REV** , **GL_UNSIGNED_INT_8_8_8_8** , **GL_UNSIGNED_INT_8_8_8_8_REV** , **GL_UNSIGNED_INT_10_10_10_2** , and **GL_UNSIGNED_INT_2_10_10_10_REV** .

*pixels*

Specifies a pointer to the image data in memory.

## Description

Texturing maps a portion of a specified texture image onto each graphical primitive for which texturing is enabled. To enable and disable two-dimensional texturing, call **glEnable** and **glDisable** with argument **GL_TEXTURE_2D** .

To define texture images, call **glTexImage2D** . The arguments describe the parameters of the texture image, such as height, width, width of the border, level-of-detail number (see **glTexParameter** ), and number of color components provided. The last three arguments describe how the image is represented in memory; they are identical to the pixel formats used for **glDrawPixels** .

If *target* is **GL_PROXY_TEXTURE_2D** , no data is read from *pixels* , but all of the texture image state is recalculated, checked for consistency, and checked against the implementation's capabilities. If the implementation cannot handle a texture of the requested texture size, it sets all of the image state to 0, but does not generate an error (see **glGetError** ). To query for an entire mipmap array, use an image array level greater than or equal to 1.

If *target* is **GL_TEXTURE_2D** , data is read from *pixels* as a sequence of signed or unsigned bytes, shorts, or longs, or single-precision floating-point values, depending on *type* . These values are grouped into sets of one, two, three, or four values, depending on *format* , to form elements. If *type* is **GL_BITMAP** , the data is considered as a string of unsigned bytes (and *format* must be **GL_COLOR_INDEX** ).

Each data byte is treated as eight 1-bit elements, with bit ordering determined by **GL_UNPACK_LSB_FIRST** (see **glPixelStore** ).

The first element corresponds to the lower left corner of the texture image. Subsequent elements progress left-to-right through the remaining texels in the lowest row of the texture image, and then in successively higher rows of the texture image. The final element corresponds to the upper right corner of the texture image.

*format* determines the composition of each element in *pixels* . It can assume one of eleven symbolic values:
**GL_COLOR_INDEX**
: Each element is a single value, a color index. The GL converts it to fixed point (with an unspecified number of zero bits to the right of the binary point), shifted left or right depending on the value and sign of **GL_INDEX_SHIFT** , and added to **GL_INDEX_OFFSET** (see **  
  glPixelTransfer** ). The resulting index is converted to a set of color components using the **GL_PIXEL_MAP_I_TO_R** , **GL_PIXEL_MAP_I_TO_G** , **GL_PIXEL_MAP_I_TO_B** , and **GL_PIXEL_MAP_I_TO_A** tables, and clamped to the range [0,1].

**GL_RED**

Each element is a single red component. The GL converts it to floating point and assembles it into an RGBA element by attaching 0 for green and blue, and 1 for alpha. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **glPixelTransfer** ).

**GL_GREEN**

Each element is a single green component. The GL converts it to floating point and assembles it into an RGBA element by attaching 0 for red and blue, and 1 for alpha. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **glPixelTransfer** ).

**GL_BLUE**

Each element is a single blue component. The GL converts it to floating point and assembles it into an RGBA element by attaching 0 for red and green, and 1 for alpha. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **glPixelTransfer** ).

**GL_ALPHA**

Each element is a single alpha component. The GL converts it to floating point and assembles it into an RGBA element by attaching 0 for red, green, and blue. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **glPixelTransfer** ).

**GL_RGB**

**GL_BGR**

Each element is an RGB triple. The GL converts it to floating point and assembles it into an RGBA element by attaching 1 for alpha. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see
: **glPixelTransfer** ).

**GL_RGBA**

**GL_BGRA**

Each element contains all four components. Each component is multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **glPixelTransfer** ).
**GL_LUMINANCE**
: Each element is a single luminance value. The GL converts it to floating point, then assembles it into an RGBA element by replicating the luminance value three times for red, green, and blue and attaching 1 for alpha. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **glPixelTransfer** ).

**GL_LUMINANCE_ALPHA**
: Each element is a luminance/alpha pair. The GL converts it to floating point, then assembles it into an RGBA element by replicating the luminance value three times for red, green, and blue. Each component is then multiplied by the signed scale factor **GL_c_SCALE** , added to the signed bias **GL_c_BIAS** , and clamped to the range [0,1] (see **  
  glPixelTransfer** ).

Refer to the **glDrawPixels** reference page for a description of the acceptable values for the *type* parameter.

If an application wants to store the texture at a certain resolution or in a certain , it can request the resolution and with *internalFormat* . The GL will choose an internal representation that closely approximates that requested by *internalFormat* , but it may not match exactly. (The representations specified by **GL_LUMINANCE** , **GL_LUMINANCE_ALPHA** , **GL_RGB** , and **GL_RGBA** must match exactly. The numeric values 1, 2, 3, and 4 may also be used to specify the above representations.)

Use the **GL_PROXY_TEXTURE_2D** target to try out a resolution and update and recompute its best match for the requested storage resolution and . To then query this state, call **glGetTexLevelParameter** . If the texture cannot be accommodated, texture state is set to 0.

A one-component texture image uses only the red component of the RGBA color extracted from *pixels* . A two-component image uses the R and A values. A three-component image uses the R, G, and B values. A four-component image uses all of the RGBA components.

## Notes

Texturing has no effect in color index mode.

If the **GL_ARB_imaging** extension is supported, RGBA elements may also be processed by the imaging pipeline. The following stages may be applied to an RGBA color before color component clamping to the range [0, 1]:

1. Color component replacement by the color table specified for
: **GL_COLOR_TABLE** , if enabled. See **glColorTable** .

2. Two-dimensional Convolution filtering, if enabled. See
: **glConvolutionFilter1D** .

If a convolution filter changes the __width of the texture (by processing with a **GL_CONVOLUTION_BORDER_MODE** of **GL_REDUCE** , for example), the *width* must $2 sup n + 2 ( "height" )$, for some integer $n$, and *height* must be $2 sup m + ( "border" )$, for some integer $m$, after filtering.
3. RGBA components may be multiplied by **GL_POST_CONVOLUTION_c_SCALE** ,
: and added to **GL_POST_CONVOLUTION_c_BIAS** , if enabled. See **glPixelTransfer** .

4. Color component replacement by the color table specified for
: **GL_POST_CONVOLUTION_COLOR_TABLE** , if enabled. See **glColorTable** .

5. Transformation by the color matrix. See **glMatrixMode** .
6. RGBA components may be multiplied by **GL_POST_COLOR_MATRIX_c_SCALE** ,
: and added to **GL_POST_COLOR_MATRIX_c_BIAS** , if enabled. See **glPixelTransfer** .

7. Color component replacement by the color table specified for
: **GL_POST_COLOR_MATRIX_COLOR_TABLE** , if enabled. See **glColorTable** .

The texture image can be represented by the same data formats as the pixels in a **glDrawPixels** command, except that **GL_STENCIL_INDEX** and **GL_DEPTH_COMPONENT** cannot be used. **glPixelStore** and **glPixelTransfer** modes affect texture images in exactly the way they affect **glDrawPixels** .

**glTexImage2D** and **GL_PROXY_TEXTURE_2D** are available only if the GL version is 1.1 or greater.

Internal formats other than 1, 2, 3, or 4 may be used only if the GL version is 1.1 or greater.

In GL version 1.1 or greater, *pixels* may be a null pointer. In this case texture memory is allocated to accommodate a texture of width *width* and height *height* . You can then download subtextures to initialize this texture memory. The image is undefined if the user tries to apply an uninitialized portion of the texture image to a primitive.

Formats **GL_BGR** , and **GL_BGRA** and types **GL_UNSIGNED_BYTE_3_3_2** , **GL_UNSIGNED_BYTE_2_3_3_REV** , **GL_UNSIGNED_SHORT_5_6_5** , **GL_UNSIGNED_SHORT_5_6_5_REV** , **GL_UNSIGNED_SHORT_4_4_4_4** , **GL_UNSIGNED_SHORT_4_4_4_4_REV** , **GL_UNSIGNED_SHORT_5_5_5_1** , **GL_UNSIGNED_SHORT_1_5_5_5_REV** , **GL_UNSIGNED_INT_8_8_8_8** , **GL_UNSIGNED_INT_8_8_8_8_REV** , **GL_UNSIGNED_INT_10_10_10_2** , and **GL_UNSIGNED_INT_2_10_10_10_REV** are available only if the GL version is 1.2 or greater.

When the **GL_ARB_multitexture** extension is supported, **glTexImage2D** specifies the two-dimensional texture for the current texture unit, specified with **glActiveTextureARB** .

## Errors

**GL_INVALID_ENUM** is generated if *target* is not **GL_TEXTURE_2D** or **GL_PROXY_TEXTURE_2D** .

**GL_INVALID_ENUM** is generated if *format* is not an accepted constant. Format constants other than **GL_STENCIL_INDEX** and **GL_DEPTH_COMPONENT** are accepted.

**GL_INVALID_ENUM** is generated if *type* is not a type constant.

**GL_INVALID_ENUM** is generated if *type* is **GL_BITMAP** and *format* is not **GL_COLOR_INDEX** .

**GL_INVALID_VALUE** is generated if *level* is less than 0.

**GL_INVALID_VALUE** may be generated if *level* is greater than $log sub 2$ *max* , where *max* is the returned value of **GL_MAX_TEXTURE_SIZE** .

**GL_INVALID_VALUE** is generated if *internalFormat* is not 1, 2, 3, 4, or one of the accepted resolution and symbolic constants.

**GL_INVALID_VALUE** is generated if *width* or *height* is less than 0 or greater than 2 + **GL_MAX_TEXTURE_SIZE** , or if either cannot be represented as $2 sup k ~+~ 2("border")$ for some integer value of *k* .

**GL_INVALID_VALUE** is generated if *border* is not 0 or 1.

**GL_INVALID_OPERATION** is generated if **glTexImage2D** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

**GL_INVALID_OPERATION** is generated if *type* is one of **GL_UNSIGNED_BYTE_3_3_2** , **GL_UNSIGNED_BYTE_2_3_3_REV** , **GL_UNSIGNED_SHORT_5_6_5** , or **GL_UNSIGNED_SHORT_5_6_5_REV** and *format* is not **GL_RGB** .

**GL_INVALID_OPERATION** is generated if *type* is one of **GL_UNSIGNED_SHORT_4_4_4_4** , **GL_UNSIGNED_SHORT_4_4_4_4_REV** , **GL_UNSIGNED_SHORT_5_5_5_1** , **GL_UNSIGNED_SHORT_1_5_5_5_REV** , **GL_UNSIGNED_INT_8_8_8_8** , **GL_UNSIGNED_INT_8_8_8_8_REV** , **GL_UNSIGNED_INT_10_10_10_2** , or **GL_UNSIGNED_INT_2_10_10_10_REV** and *format* is neither **GL_RGBA** nor **GL_BGRA** .

## Associated Gets

**glGetTexImage  
glIsEnabled** with argument **GL_TEXTURE_2D**

## See Also

****glColorTable** (3G)** , ****glConvolutionFilter2D** (3G)** , ****glCopyPixels** (3G)** , ****glCopyTexImage1D** (3G)** , ****glCopyTexImage2D** (3G)** , ****glCopyTexSubImage1D** (3G)** , ****glCopyTexSubImage2D** (3G)** , ****glCopyTexSubImage3D** (3G)** , ****glDrawPixels** (3G)** , ****glMatrixMode** (3G)** , ****glPixelStore** (3G)** , ****glPixelTransfer** (3G)** , ****glSeparableFilter2D** (3G)** , ****glTexEnv** (3G)** , ****glTexGen** (3G)** , ****glTexImage1D** (3G)** , ****glTexImage3D** (3G)** , ****glTexSubImage1D** (3G)** , ****glTexSubImage2D** (3G)** , ****glTexSubImage3D** (3G)** , ****glTexParameter** (3G)**