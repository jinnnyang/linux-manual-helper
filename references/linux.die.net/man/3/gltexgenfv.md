---
title: gltexgenfv(3) - Linux man page
source: "https://linux.die.net/man/3/gltexgenfv"
---

# gltexgenfv(3) - Linux man page

## Name

**glTexGend, glTexGenf, glTexGeni, glTexGendv, glTexGenfv, glTexGeniv** - control the generation of texture coordinates

## C Specification

void **glTexGend** ( GLenum *coord* ,

GLenum *pname* ,

: GLdouble *param* )

void **glTexGenf** ( GLenum *coord* ,
: 
  GLenum *pname* ,
  
  GLfloat *param* )

void **glTexGeni** ( GLenum *coord* ,
: 
  GLenum *pname* ,
  
  GLint *param* )

## Parameters

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWgUI49ppKYLEJfZtfSPTJffSYLOHNiiCUQ5wJQUpPj5ZyAsTVhfFD7PmxE_HDYKkr43L2fD0FkwvZXjMicUSWNZsAvMwmD9oWJzhhqaIcRrMxVq9Xd-d6Uy-lAxkf_aa9d0Oqq6PsCiF7CsY25gsaFgiO_MJTB5ctiFd4bq283FOtKhW4YbbzASIvl6kXHv1H9JpI5vUAAb6VZuQeHaeKSam2t4_LWxiQk4lc_6b6vTuIwOQXrhd3md-n3hA2GF1j6Vb1BH9o0iuUTDxrI-_gUl2FmcEynAjBs-BzNDH6-Ln8uFJB62O8zMOUHueE6q3-4JRbb0K1SCaZBbfou-NdzgnjXwF2dhJqGdG-N7mCS0kvY7m0TdxKJyz3F7JSXWMrPnXg3NgX_6xsLUpYws7lKvFAuP72BLPNCvwDXhH1FrfTLgm91uJoPtBcdVah6dWM_FMJmOdWCQCopNZGO6OQU7-LCKSuQ8DJzxmrJmOElUjLlJAYUDbue1IQRiLHvDA5eBZBxOW_UEnjXXEMlzjD07JVd8Cu1Wleep8Ix5fBsZhET7T66SxVjqVOCmGBk8-UUM28DSiGzHxRxqlmG_KZnm0ojL6hLoqRfmjzROXiUj4zvCgy7mUbPFUPeSOENmW5dVYG4AbrD2zIwk5lVQnGVdZBQio3G6Bt4IfuiWimjgCfO6vua3OoDEu260Ddk7WGFTp6TgQ0IfholH2eKMzAg28Udqdycn5JVPBkVc98XfaP18Mhe1J5Af2pt_vBrMO14UAXfLL1VWue2TI7yypIGlq0BVaNdFmD4vmvnKYq6MKCAJh6fKmMIDWEp4KxkyFvV-PVTbFnWkEKliUqrrUPr0xkQ9NaNK5g4Tnw5e31i60LRhbdfvtFmESS-_MyAjDcr0oSSH1tEhLNo0jiNhqPHD2XO_ksDah5BclKeGNeCMeuE22eO6mT7ibRaCl-l0kdzZWEZjQh_GpMKtuyhISiZHUsjAv6_TpNcuL18sH1T7a9xv9dLHPflu8im8ClzC-Sh_xQFE61iSMBTBbaf1xwOrpZcyKiA0NAmnBzo_DrV6QlaQp289whtWjux77RohXlHWvMU9_LUVw4JogntqX42L-kEuQMEJqj21pr8AO3OS_Javvrzy-u7xqDo0rQXs1ZIpoCF3DVeHjKg7cQaATEJ6Lkx3sNIDU02p4KkvSGDNUvJ7dkgq0FBIoNfYn57I_0wGBpsBxDH7VW4XULvkw7HsWjSfER6e2K0GabiNJqHUPO13Y0D9MNnNtn5DDwKJ6L-tjuYhHd9utM_QhKXVzGumetLlZzx9wP_aH0Zmwr2if3J62m4GPYM_kEE4uU7UYo2E9Uhy5ziTb2BZkF5Q5WqAKrzf1M9CEirO97TTYeChmEooSe9JJeOrv5es0SSZRMJfJJB8ZLNOOGP-ubHo8cocyhJpnMqf12KeICy_NAu0OatFHF6bLcNXqSD7Y6_-DRbDiwc2tIHwSJ1UNLgXQ717NyGoaMuoKS0GOj7MywmwB2d8-QGEZDZI2IrxdtV43pV-jrXqxGseYYO_VT8iJXQ6gD--b_0fwvRBR332EGKyeAVMWqRlAkItRZ0_amcwHZofp_L83pyvaxXI97HwUaf_0ZUxzUCIw0Pw2gQ25CU8mVxIiUnrXe4rklmYSB-tfFQaMqHfyCccCDUUAKIBsJc82DoR6XLI2QZetG2d-LFkKLwAo4LrHYSwkQmAeQxTL2X0KxKEvyWBaOKXZ1Hie3xFwWaS_pCiQAuxSwhf9T0ZvWjEb4MaJ8nFh7RRXQrJKgc7gf-CgSXWK0-eKf9qEYRALm1v1XdE9SD6kd8tMjfRi6ZTFODVxqgsn5Q3AkkOZnZnJRlEUC5NqVT2vpVxf_GOGYwB8xwkfhqhCo5QdWNVu-PNa2CBxRLTe1e3RSMzelgimy6GKpFD5j60F7ITASraCZqEflTPyxtCTrBMNM410qIwcXyCbCcIhfha_86Itq42-6cm88OnzVl0q7iCuhCa9ccZV2WtCsL1TTF3TqEKtrV_drL0FPm_5eTdrrtFvov6JJ40tZFld7jbuEgOX7ZaH3ewxAF9EPDkhYEHjPHhxpF9g6gQA5mwjbicM7AjFPk-GFr2tpAfuEfvoleUCnzz0fSjT2xCBLhJnIe_S3hpwg6Oi4PynfZV4k43w6lNiWFuUlpLb6IOI7uts3sohRi1n8DyLmYdZGyrw_c0j2uDaxDR-g2kHV7SF5362GRu76ZSW1G_EFpJVh59jqTHNpRYwfcjGtjXPiOp8j4A3FI1WMX3nLp50wU61aO8py6bKWN6gK_aMmF1HHjVqCwA8QlNMHbFGSh_5eKSLDB-X4Ho3CeTC1dJFHRkaLxa3Iv5LT2ifOusrKeVmv5D9_jYe74sF_e9IkKx0H2gTw_1SYdf-g7ZHlcSKtFwpXXPZYoVscY42L7l87rOTwp5CeHqWzbS3bvreTDiRibpeInA-5bEWckZReLYnHQrLxj24ygKftRoqvCR4yYTHz6M_BvVinC&opi=122715837)Learn moreReplayLearn more

*coord*

Specifies a texture coordinate. Must be one of **GL_S** , **GL_T** , **GL_R** , or **GL_Q** .

*pname*

Specifies the symbolic name of the texture-coordinate generation function. Must be **GL_TEXTURE_GEN_MODE** .

*param*

Specifies a single-valued texture generation parameter, one of **GL_OBJECT_LINEAR** , **GL_EYE_LINEAR** , or **GL_SPHERE_MAP** .

## C Specification

void **glTexGendv** ( GLenum *coord* ,

GLenum *pname* ,

: const GLdouble **params* )

void **glTexGenfv** ( GLenum *coord* ,
: 
  GLenum *pname* ,
  
  const GLfloat **params* )

void **glTexGeniv** ( GLenum *coord* ,
: 
  GLenum *pname* ,
  
  const GLint **params* )

## Parameters

*coord*

Specifies a texture coordinate. Must be one of **GL_S** , **GL_T** , **GL_R** , or **GL_Q** .

*pname*

Specifies the symbolic name of the texture-coordinate generation function or function parameters. Must be **GL_TEXTURE_GEN_MODE** , **GL_OBJECT_PLANE** , or **GL_EYE_PLANE** .

*params*

Specifies a pointer to an array of texture generation parameters. If *pname* is **GL_TEXTURE_GEN_MODE** , then the array must contain a single symbolic constant, one of **GL_OBJECT_LINEAR** , **GL_EYE_LINEAR** , or **GL_SPHERE_MAP** . Otherwise, *params* holds the coefficients for the texture-coordinate generation function specified by *pname* .

## Description

**glTexGen** selects a texture-coordinate generation function or supplies coefficients for one of the functions. *coord* names one of the ( *s* , *t* , *r* , *q* ) texture coordinates; it must be one of the symbols **GL_S** , **GL_T** , **GL_R** , or **GL_Q** . *pname* must be one of three symbolic constants: **GL_TEXTURE_GEN_MODE** , **GL_OBJECT_PLANE** , or **GL_EYE_PLANE** . If *pname* is **GL_TEXTURE_GEN_MODE** , then *params* chooses a mode, one of **GL_OBJECT_LINEAR** , **GL_EYE_LINEAR** , or **GL_SPHERE_MAP** . If *pname* is either **GL_OBJECT_PLANE** or **GL_EYE_PLANE** , *params* contains coefficients for the corresponding texture generation function.

If the texture generation function is **GL_OBJECT_LINEAR** , the function

$g ~=~ p sub 1^x sub o ~+~ p sub 2^y sub o ~+~ p sub 3^z sub o ~+~ p sub 4^w sub o$

is used, where $g$ is the value computed for the coordinate named in *coord* , $p sub 1$, $p sub 2$, $p sub 3$, and $p sub 4$ are the four values supplied in *params* , and $x sub o$, $y sub o$, $z sub o$, and $w sub o$ are the object coordinates of the vertex. This function can be used, for example, to texture-map terrain using sea level as a reference plane (defined by $p sub 1$, $p sub 2$, $p sub 3$, and $p sub 4$). The altitude of a terrain vertex is computed by the **GL_OBJECT_LINEAR** coordinate generation function as its distance from sea level; that altitude can then be used to index the texture image to map white snow onto peaks and green grass onto foothills.

If the texture generation function is **GL_EYE_LINEAR** , the function

$g ~=~ p sub 1 sup prime ^x sub e ~+~ p sub 2 sup prime ^y sub e ~+~ p sub 3 sup prime ^z sub e ~+~ p sub 4 sup prime ^w sub e$

is used, where

$( p sub 1 sup prime

~~p sub 2 sup prime~~p sub 3 sup prime~~ { p sub 4 sup prime}) ~=~ ( p sub 1~~ p sub 2~~ p sub 3~~ p sub 4 ) ~M sup -1$

and $x sub e$, $y sub e$, $z sub e$, and $w sub e$ are the eye coordinates of the vertex, $p sub 1$, $p sub 2$, $p sub 3$, and $p sub 4$ are the values supplied in *params* , and $M$ is the modelview matrix when **glTexGen** is invoked. If $M$ is poorly conditioned or singular, texture coordinates generated by the resulting function may be inaccurate or undefined.

Note that the values in *params* define a reference plane in eye coordinates. The modelview matrix that is applied to them may not be the same one in effect when the polygon vertices are transformed. This function establishes a field of texture coordinates that can produce dynamic contour lines on moving objects.

If *pname* is **GL_SPHERE_MAP** and *coord* is either **GL_S** or **GL_T** , $s$ and $t$ texture coordinates are generated as follows. Let *u* be the unit vector pointing from the origin to the polygon vertex (in eye coordinates). Let *n* sup prime be the current normal, after transformation to eye coordinates. Let

$f ~=~ ( f sub x~~f sub y~~f sub z ) sup T$

be the reflection vector such that

$f ~=~ u ~-~ 2 n sup prime n sup prime sup T u$

Finally, let $ m ~=~ 2 sqrt { f sub x sup {~2} ~+~ f sub y sup {~2} ~+~ (f sub z ~+~ 1 ) sup 2}$. Then the values assigned to the $s$ and $t$ texture coordinates are

$s ~=~ f sub x over m ~+~ 1 over 2$

$t ~=~ f sub y over m ~+~ 1 over 2$

To enable or disable a texture-coordinate generation function, call **glEnable** or **glDisable** with one of the symbolic texture-coordinate names ( **GL_TEXTURE_GEN_S** , **GL_TEXTURE_GEN_T** , **GL_TEXTURE_GEN_R** , or **GL_TEXTURE_GEN_Q** ) as the argument. When enabled, the specified texture coordinate is computed according to the generating function associated with that coordinate. When disabled, subsequent vertices take the specified texture coordinate from the current set of texture coordinates. Initially, all texture generation functions are set to **GL_EYE_LINEAR** and are disabled. Both $s$ plane equations are (1, 0, 0, 0), both $t$ plane equations are (0, 1, 0, 0), and all $r$ and $q$ plane equations are (0, 0, 0, 0).

When the **GL_ARB_multitexture** extension is supported, **glTexGen** set the texture generation parameters for the currently active texture unit, selected with **glActiveTextureARB** .

## Errors

**GL_INVALID_ENUM** is generated when *coord* or *pname* is not an accepted defined value, or when *pname* is **GL_TEXTURE_GEN_MODE** and *params* is not an accepted defined value.

**GL_INVALID_ENUM** is generated when *pname* is **GL_TEXTURE_GEN_MODE** , *params* is **GL_SPHERE_MAP** , and *coord* is either **GL_R** or **GL_Q** .

**GL_INVALID_OPERATION** is generated if **glTexGen** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGetTexGen  
glIsEnabled** with argument **GL_TEXTURE_GEN_S  
glIsEnabled** with argument **GL_TEXTURE_GEN_T  
glIsEnabled** with argument **GL_TEXTURE_GEN_R  
glIsEnabled** with argument **GL_TEXTURE_GEN_Q**

## See Also

****glActiveTextureARB** (3G)** , ****glCopyPixels** (3G)** , ****glCopyTexImage2D** (3G)** , ****glCopyTexSubImage1D** (3G)** , ****glCopyTexSubImage2D** (3G)** , ****glCopyTexSubImage3D** (3G)** , ****glTexEnv** (3G)** , ****glTexImage1D** (3G)** , ****glTexImage2D** (3G)** , ****glTexImage3D** (3G)** , ****glTexParameter** (3G)** , ****glTexSubImage1D** (3G)** , ****glTexSubImage2D** (3G)** , ****glTexSubImage3D** (3G)**