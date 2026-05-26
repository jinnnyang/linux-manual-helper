---
title: "glmap1(3): define one-dimensional evaluator - Linux man page"
source: "https://linux.die.net/man/3/glmap1"
---

# glmap1(3) - Linux man page

## Name

**glMap1d, glMap1f** - define a one-dimensional evaluator

## C Specification

void **glMap1d** ( GLenum *target* ,

GLdouble *u1* ,

: 
  GLdouble *u2* ,
  
  GLint *stride* ,
  
  GLint *order* ,
  
  const GLdouble **points* )

void **glMap1f** ( GLenum *target* ,
: 
  GLfloat *u1* ,
  
  GLfloat *u2* ,
  
  GLint *stride* ,
  
  GLint *order* ,
  
  const GLfloat **points* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-A-57zCV-d26R-UXvqZiCQypSP7EotSEOOds5a-got-9jzTTIzOEYdaIU38YO-Yn789qZnUNXWDn2ombiJ2TED7b803tHa4uMkG6Oen4jLZRNwv2N8)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssOBXzWOPVp_h7FzNOn1Y5Q6y1p2fR5gPNbVzWxJx3ODRlAG844rLKBZov_JEmBUS9ZBX8woAgau8Oje8s-4id8tqZx6u9gi0x-mmFi2LJvQHsKcifh_q8bHMlXxiT2RBojYtuRZVFEva6wMyZQEeWH0hUAa4usJuTMDZGlGHT2nYsqnV6FEYb9RqNhBfpT60feCpB9tf2B6PzQmif6kWzcCSPKuPzDMiffr4g46M7SW-jOQ4yYLF7z3B-izv9g3D92gGCTMHQNOKWM-zOPxxcxRlnOI1MSEI6-r-jRVJm4FPd6yTP2AYuc2Kz2XXsAw9O7qZi-FCZ3v_bcgJQK8BqaH6eYoRFWlURqhERL5-mRjuZg0sp8bu4kQrafmTFJxDM7NvTD6ssMOkKv1nPWKciPFizAdOcfJQ_J9PLotPboO-Z7JxyWKA_jn_SGCZrj5u-OCEkh6H4lb1OJv2vZBUdoorNli2IUm-ZIjvyLDv4ENOOCkVXzpHWZSSmCOMpHiAdq6777ycGmhUXHv9LtoSp47SRwBAotxYO4KpHEzAHw8F_3Mb38lfDI5A71NARR6QozN-e60MvxP6SpIrdsSWfZKTz53qM04aPSZcvtwcuB7AZ8RwKKjW__jVyPa5HHNfBg0LeEJ7xyRXwN5ilf4p9MbO36EAU9PpTWJGGJO4g8prn2GLF7PApJtcu6NGAR-PT16ixqxVa9chG28K9rIuUrQ988pVFJYSMj5znvm-oy4_sRR61ooJmqnZMPH2AazcvnFz0kXTXs0enS974GshaZjlX4k4hxq_YECiula0S6EvaVGDDZo5IA3DHu_M-c5tJwyMK4SNrSvQ5Fi2mRE875ozwjWIjjfCxAAPSlK_GIoqnFIPqR-TVE7eVGVXo57o29iwjnkNjpHEaxqMAS4SPlFZp5tUCpHiaG_eS0EIpSdzE5tJ9184z68r-N1nTIl4xvBar8X4HACfWf4H4041IbRRIllWa8AqRp6MRkvhv_Y5_DJvFo7stbjp9uBqetq0hTcpyeGrRVA7MtL-IZO_RcDmdKcXRxwmu6P5Y9y0E4LSshbWK9hofnWKCcomiHnY8p60BxIf-3PGG08M9FnDifh-j6uJ6zXE_u405i59IrrbTQrfjN-pSBOgdEx8urCUlzEiAwVYO5YparuJqJDWEogSxBqxCRy3tpVSCg_Dp1ej0Qf5OygJRCs-L_jHt4RLWhS_AjvJbHz_FKq4CuqpqWd2DMiaVeNqFqVnUIfy2X-V8bd6yUdxhmY2psPRSGKoEgYucTR4AfhWytWEof2QWzMDDskrrHpHTYBqbSjVO-r1z9DC4aIXlk9KQfm_8zcQM66NDLReCpAcrnz_DLWtJaPJ1xR5PiPCQ4UaBK-4zXaL09qNwyDYoAQS4ExXvoDM9RLIPaRmDbny33eYiJ8kKmsPSl6TfW0HgA8aeLUhBQaMGwJJPxu6vMv4yiucCcDEnSBjKSa7GsW-RhLeEJEqZ6RCZJiTZmeHH1YPVlxTVsfJ968XBQe3nkSTJHQP5yoOlrzVMbbWHRliu8hbn2PgJ3ppG5Hv6hC5XTc_0ZnMJD5umdsnXOGSOaAVEVhv99kRg9HpbzAlWJru-59yaOnH78cZV-nnh07ds5I7qcA1UIlx4KZb9qWHqKloNfoUkrAyxkrkgmVzDd55LV43H93gebypPhlO023xAivhsouWnhqw&sai=AMfl-YSaArZ8uKiC5anXDtZAsdheWOVYYbL6b0tPp4z2DjUQamJ7YN2Ezn7q5Dh7ReHiShtB9Aqbiq3IaRatDqDaPHeCfOTyXg17MDfCuVHpH8OWnc41fVa-udwEP7oq1uw5LuollcBGSaC7M-obbOlhzdRMQ2WfDbw9Gkl9K7DWMHq6sVf8COZlT7n-2nHNEwd4bGLcl-u42qh9igqCFxvrFWh1tzsRVuYOZlIJRFgHdc2ya68VQTX6pQnfBWzt0De-g0EJWS7UkUK_wmHhFoL4iY_NgF69EAAKOUXh7DdtxnSneKtsEMDQWkfNQAP0g2IZ-hTHj6hpaA0ukmtaEJOwcIAmenRdfxw3X3uPzDHx3wAeDd4MMAex0rMKwth7zLwRWb3ne-G_E_cj2oCM-WlB18qJx84_O4rZVDNAZWDDk-c6B6qCIxGLY17jZpsJ9iGiJ7gUjW14xKrD2zF6r7Gsb9wrDCL_Khdrsitvkqg5dEdSj-CHLPUg7c4kUkRy_v3b88xf0n_gND6INs7K_AszNebwdcDkIh4t54iEvsYYR9O4WISLszPk-MdTeLE1NSL37Ws-ItoAAvmhx4ZxO0G_1QGBouJVUhoFWr5RSMU6T7EhhDVlyFWpvgDzIeeF94dgJPaJhz8_S_eoc_yxtVKr4iHwb_VS5ABFh7uJWQABphWvyYMrOGHINvQdTOfHgZL0_s59PJYOI62cGn6w_6aj4LFDaUAyJJLJ38foUG185iBtHNLUsgiD_h4Dnt1GUhM&sig=Cg0ArKJSzOX2uX5AaY-K&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWVda1yB5M4MqB2f0D6LRImwXLXgaDmY6GU1Eu_NwVoRlxoHRdchZieS4Asj1zCxAlnjYm4LhEZNtZhcm6pNAf4nfeeySj6ymOKtNr4G2oa-BRJw-qix_2Jn_YpXPnnqDk7QxBFj4GZvh0hjhrtU1LyxS_q0VG5R-vedqhYQe5nIhLgfz91NKaBG2Lfz2tm4NjkQrvOTq6Ak14mjP5IqCzfj5U1Rpjq5S77U-PJZ3kjaey9uWSOstGOLE4HqMbn7u3Kwy6ifNEcTWCAYZKs7wP3qWl-bkB1S26XsPHePlipimF1UCzzucTVlzy1tQA5DQ4Ctke-O2o50RjMFrBuHb8t3vXaIgJhlU7GD-dflD2ouy66DbIpVWF_CiaIYgQhtsGiuVnwDqjB4lGlYa89duvqro5YRDdJuN8HUTOlWSxzCAEjLJWw2tEjhNBodNdACAtJsZWTHGKGQ5Xu6qcXTd0YRF2OO4fRoiKRYQM4R3XPtOYqPe9oxkw_5vWei4shZc5iUYKiK9curnE2qNeV1ZA8LnMMs7yk4X3mNMPJUEQNr48M6wC8MHxIdRN4mzfbwUmOc42jBNtoQQ86tw9IZC2oosI2WvggHYow8S3V6IBoDEcaPLPVesNPzcREX6rluxKgMraLrSUfWL0x9z3GkaKhKVB4r11jAcA3_5-GckCg-copkfqMfpDPHfQKLDWhgWh7FaaGTJuOAvykHVSDMJdGnvFehnC70jGKf21SzNDKPXs5I_OMe8XppiFUNOW3eGRQSv9JFevt1GQ7bv6NIX2ssH9Jd-8t7xPRUBqhm5opdCcm6hAHGk5DFfXcMbunATTc-9d0UG2ehK-Hwps5DcPFXJqkl3IlS8VUJzQW6xx7p1HrU07m2cM99Q2hAMJHxTEfXdYqvUoerikFHeIYHxKVPCkPHSGpDobvDA0Jt1Zm8uod7MS6vBpZhXiRwgeT3ww23k6Ypc8TjXnwOYN7G35_qGBPr1SfE_p2rVXmDx5d_7WVWxIglKd3gfekMWP-O8lFiXyDFiPfztyisjryzfkOpUswdURiznnK4ue9p10KwOV3-1sVgEFKSDdmgTyy8WE0JZFkclxJTXpiGbw5lSP3vcSvH8Nzsx7oDOjdFvE9ijz9sn2agk9_za6RI81eDAD5XuYt2V9kyEstYoH_xM3p2ywpYHaHHlrFragk_IMnoYpN8cyPjPj5r3erXiZe1Yy64eYP-85xd2SPNdO_aSjTbSKROul90Um2xq5K0zKL_d_al_B29LM6H0RUa99l3a6U2hUsnXK6cB2FRJhVoYZbLdchneAchRthwB17ZjPLecdJElYYLmKfypksRa7Ss5FcGI761Hm6JjSFl4mq8W4G0dyKKPeraFksyQDYh-LRjYVA-5KmdqbTd7krFLFu_prKqAROxvzQTzd8BJq1d7OF9l9uWukcRrNruILOeiu9FUar8mOOLoEEwZYd4upT1qMFODU7xfWsFZcVaVKmm4GS01cnPtjLE5eWiy9ox4PNqLC88Dx7HrEh5ps6qAmwTV0S1Fn0UWiMHvd90_be0hfL6hvuvIqpv1xyyUjars4HaxQkUUIUgEXkqjt9H57_QOcb69syxhwiePGXGIGuARoUMAQMOLyyYsjvdG9o9ZFQ-riy9ZAKd-oqTk8tzmcbmqEn-EmGi9MxC6hvzHIONsp9khpPUVV81pfYPaSg9r435GQhNWoUScdK21h8lZxZey_PRkCAszpqadPubAJ3hZJerVaoY1RQwCo2DDOaNBJxTuzZYDqJRFyJU67qW1WyCA0YzW8K-suo1d_ccteXJ1RzGfTd3AdfX7wxhIG7IQl7gnMIioIOcVTiMF8Co_dcT4w5aT0LsYytVsjuHVGocKQCPVIviFHhw9lqsDlvS86IyoGqsB9JWUQNCYLBVOGU7c6WyDNvxjOvHfWkzdIvtH7JViE4B2LWJhsygaOu0vc-IcdQE22uUIFX_jwa1XGeAXlWH8AMH5WBCsbwbPa9fv8EIQHunjGD1gQk2-jKjsv03eHjDIObD2mCrBaiUo9Or-CN60iWl7rWLhwGf_8b-RXPk1fFh0Ub88cJF7b4LuQQcom2LoKcjsFOjFcuHX1OupUjyWG1-XrvgfkiAEruXwVK3BEkRsliHIao9KKl359XJq8OajMgfJvidzCKgv1n8r_1Zs14ooUZrtZRtrIyiOia5_Byc68-JNeF_3TS-B0zS10DRbcsbPfLsMREKvny6TII9D0ZoXCm1Ul7zIAeE-Y3WAHFxYjzUNk7PEXgSoVo-JSgKCzw1RZ7LeyVBRNJGfp4GUY38h52kXg2oXZwmPs66tuBqHGKhZdyR5yq0XSA41OZvdvGwvti1kLv4Rhmb6ei474)

*target*

Specifies the kind of values that are generated by the evaluator. Symbolic constants **GL_MAP1_VERTEX_3** , **GL_MAP1_VERTEX_4** , **GL_MAP1_INDEX** , **GL_MAP1_COLOR_4** , **GL_MAP1_NORMAL** , **GL_MAP1_TEXTURE_COORD_1** , **GL_MAP1_TEXTURE_COORD_2** , **GL_MAP1_TEXTURE_COORD_3** , and **GL_MAP1_TEXTURE_COORD_4** are accepted.

*u1* , *u2*

Specify a linear mapping of $u$, as presented to **glEvalCoord1** , to $u hat$, the variable that is evaluated by the equations specified by this command.

*stride*

Specifies the number of floats or doubles between the beginning of one control point and the beginning of the next one in the data structure referenced in *points* . This allows control points to be embedded in arbitrary data structures. The only constraint is that the values for a particular control point must occupy contiguous memory locations.

*order*

Specifies the number of control points. Must be positive.

*points*

Specifies a pointer to the array of control points.

## Description

Evaluators provide a way to use polynomial or rational polynomial mapping to produce vertices, normals, texture coordinates, and colors. The values produced by an evaluator are sent to further stages of GL processing just as if they had been presented using **glVertex** , **glNormal** , **glTexCoord** , and **glColor** commands, except that the generated values do not update the current normal, texture coordinates, or color.

All polynomial or rational polynomial splines of any degree (up to the maximum degree supported by the GL implementation) can be described using evaluators. These include almost all splines used in computer graphics: B-splines, Bezier curves, Hermite splines, and so on.

Evaluators define curves based on Bernstein polynomials. Define $p ( u hat ^) $ as

$p ( u hat ^) ~~=~~ up 10 { sum from i=0 to n } B sub i sup n ( u hat ^) R sub i$

where $R sub i$ is a control point and $B sub i sup n ( u hat ^)$ is the $i$th Bernstein polynomial of degree $n$ ( *order* = $n ~+~ 1$):

$B sub i sup n ( u hat ^) ~~=~~ left ( down 20 {cpile { n above i }} ~~ right ) u hat sup i ( 1 - u hat ^) sup { n - i }$

Recall that

$0 sup 0 ~==~ 1 $ and $ left ( down 20 {cpile { n above ~0 }} ~~ right ) ~~==~~ 1 $

**glMap1** is used to define the basis and to specify what kind of values are produced. Once defined, a map can be enabled and disabled by calling **glEnable** and **glDisable** with the map name, one of the nine predefined values for *target* described below. **glEvalCoord1** evaluates the one-dimensional maps that are enabled. When **  
glEvalCoord1** presents a value $u$, the Bernstein functions are evaluated using $u hat$, where

$u hat ~~=~~ {u ~-~ "u1"} over {"u2" ~-~ "u1"}$

*target* is a symbolic constant that indicates what kind of control points are provided in *points* , and what output is generated when the map is evaluated. It can assume one of nine predefined values:

**GL_MAP1_VERTEX_3**

Each control point is three floating-point values representing $x$, $y$, and $z$. Internal **glVertex3** commands are generated when the map is evaluated.

**GL_MAP1_VERTEX_4**

Each control point is four floating-point values representing $x$, $y$, $z$, and $w$. Internal **glVertex4** commands are generated when the map is evaluated.

**GL_MAP1_INDEX**

Each control point is a single floating-point value representing a color index. Internal **glIndex** commands are generated when the map is evaluated but the current index is not updated with the value of these **glIndex** commands.

**GL_MAP1_COLOR_4**

Each control point is four floating-point values representing red, green, blue, and alpha. Internal **glColor4** commands are generated when the map is evaluated but the current color is not updated with the value of these **glColor4** commands.

**GL_MAP1_NORMAL**

Each control point is three floating-point values representing the $x$, $y$, and $z$ components of a normal vector. Internal **glNormal** commands are generated when the map is evaluated but the current normal is not updated with the value of these **glNormal** commands.

**GL_MAP1_TEXTURE_COORD_1**

Each control point is a single floating-point value representing the $s$ texture coordinate. Internal

**glTexCoord1** commands are generated when the map is evaluated but the current texture coordinates are not updated with the value of these **glTexCoord** commands.

**GL_MAP1_TEXTURE_COORD_2**

Each control point is two floating-point values representing the $s$ and $t$ texture coordinates. Internal

**glTexCoord2** commands are generated when the map is evaluated but the current texture coordinates are not updated with the value of these **glTexCoord** commands.

**GL_MAP1_TEXTURE_COORD_3**

Each control point is three floating-point values representing the $s$, $t$, and $r$ texture coordinates. Internal **glTexCoord3** commands are generated when the map is evaluated but the current texture coordinates are not updated with the value of these **glTexCoord** commands.

**GL_MAP1_TEXTURE_COORD_4**

Each control point is four floating-point values representing the $s$, $t$, $r$, and $q$ texture coordinates. Internal

**glTexCoord4** commands are generated when the map is evaluated but the current texture coordinates are not updated with the value of these **glTexCoord** commands.

*stride* , *order* , and *points* define the array addressing for accessing the control points. *points* is the location of the first control point, which occupies one, two, three, or four contiguous memory locations, depending on which map is being defined. *order* is the number of control points in the array. *stride* specifies how many float or double locations to advance the internal memory pointer to reach the next control point.

## Notes

As is the case with all GL commands that accept pointers to data, it is as if the contents of *points* were copied by **glMap1** before **glMap1** returns. Changes to the contents of *points* have no effect after **glMap1** is called.

## Errors

**GL_INVALID_ENUM** is generated if *target* is not an accepted value.

**GL_INVALID_VALUE** is generated if *u1* is equal to *u2* .

**GL_INVALID_VALUE** is generated if *stride* is less than the number of values in a control point.

**GL_INVALID_VALUE** is generated if *order* is less than 1 or greater than the return value of **GL_MAX_EVAL_ORDER** .

**GL_INVALID_OPERATION** is generated if **glMap1** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

When the **GL_ARB_multitexture** extension is supported, **GL_INVALID_OPERATION** is generated if **glMap1** is called and the value of **GL_ACTIVE_TEXTURE_ARB** is not **GL_TEXTURE0_ARB** .

## Associated Gets

**glGetMap  
glGet** with argument **GL_MAX_EVAL_ORDER  
glIsEnabled** with argument **GL_MAP1_VERTEX_3  
glIsEnabled** with argument **GL_MAP1_VERTEX_4  
glIsEnabled** with argument **GL_MAP1_INDEX  
glIsEnabled** with argument **GL_MAP1_COLOR_4  
glIsEnabled** with argument **GL_MAP1_NORMAL  
glIsEnabled** with argument **GL_MAP1_TEXTURE_COORD_1  
glIsEnabled** with argument **GL_MAP1_TEXTURE_COORD_2  
glIsEnabled** with argument **GL_MAP1_TEXTURE_COORD_3  
glIsEnabled** with argument **GL_MAP1_TEXTURE_COORD_4**

## See Also

****glBegin** (3G)** , ****glColor** (3G)** , ****glEnable** (3G)** , ****glEvalCoord** (3G)** , ****glEvalMesh** (3G)** , ****glEvalPoint** (3G)** , ****glMap2** (3G)** , ****glMapGrid** (3G)** , ****glNormal** (3G)** , ****glTexCoord** (3G)** , ****glVertex** (3G)**