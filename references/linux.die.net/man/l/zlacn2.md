---
title: zlacn2(l) - Linux man pageTemu
source: "https://linux.die.net/man/l/zlacn2"
---

# zlacn2(l) - Linux man page

## Name

ZLACN2 - estimates the 1-norm of a square, complex matrix A

## Synopsis

SUBROUTINE ZLACN2(

N, V, X, EST, KASE, ISAVE )

INTEGER

KASE, N

DOUBLE

PRECISION EST

INTEGER

ISAVE( 3 )

COMPLEX*16

V( * ), X( * )

## Purpose

ZLACN2 estimates the 1-norm of a square, complex matrix A. Reverse communication is used for evaluating matrix-vector products.

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAR-V0C-qbavbu8qxnQCC4E&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103191839770&adg_ctx=a-f5137039~t-ikj1&_x_ns_adx_req_id=9e64d309-ac17-4186-b009-98d4523f722c&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000033&_x_ads_sub_channel=other&_x_ns_goods_id=601103191839770&_p_rfs=1&rank_req_id=9e64d309-ac17-4186-b009-98d4523f722c&viewability=0.53&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=s8BpCLdyowVrlJ1bEZ-qEQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103191839770&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103191839770&adg_ctx=a-f5137039~t-ikj1&_x_ns_adx_req_id=9e64d309-ac17-4186-b009-98d4523f722c&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000033&_x_ads_sub_channel=other&_x_ns_goods_id=601103191839770&_p_rfs=1&rank_req_id=9e64d309-ac17-4186-b009-98d4523f722c&viewability=0.53&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=s8BpCLdyowVrlJ1bEZ-qEQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103191839770&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601102930133495&adg_ctx=a-e4aa88d3~t-ikj1&_x_ns_adx_req_id=9e64d309-ac17-4186-b009-98d4523f722c&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000033&_x_ads_sub_channel=other&_x_ns_goods_id=601102930133495&_p_rfs=1&rank_req_id=9e64d309-ac17-4186-b009-98d4523f722c&viewability=0.53&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=s8BpCLdyowVrlJ1bEZ-qEQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601102930133495&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104628039277&adg_ctx=a-f7a41f2f~t-ikj1&_x_ns_adx_req_id=9e64d309-ac17-4186-b009-98d4523f722c&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000033&_x_ads_sub_channel=other&_x_ns_goods_id=601104628039277&_p_rfs=1&rank_req_id=9e64d309-ac17-4186-b009-98d4523f722c&viewability=0.53&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=s8BpCLdyowVrlJ1bEZ-qEQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104628039277&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606201630792306&adg_ctx=a-122c1d6a~t-ikj1&_x_ns_adx_req_id=9e64d309-ac17-4186-b009-98d4523f722c&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000033&_x_ads_sub_channel=other&_x_ns_goods_id=606201630792306&_p_rfs=1&rank_req_id=9e64d309-ac17-4186-b009-98d4523f722c&viewability=0.53&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=s8BpCLdyowVrlJ1bEZ-qEQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606201630792306&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRPscB4NpM0p8qqacURUYp_lJkpyEv6JDbudv-pH5tOsi5k7TYE4Z8I7SDL8z00WVsPi9ekjdRZnnOt6CN6E6j6RbNqqg)

N (input) INTEGER

: The order of the matrix. N >= 1.

V (workspace) COMPLEX*16 array, dimension (N)
: On the final return, V = A*W, where EST = **norm** (V)/ **norm** (W) (W is not returned).

X (input/output) COMPLEX*16 array, dimension (N)
: On an intermediate return, X should be overwritten by A * X, if KASE=1, A' * X, if KASE=2, where A' is the conjugate transpose of A, and ZLACN2 must be re-called with all the other parameters unchanged.

EST (input/output) DOUBLE PRECISION
: On entry with KASE = 1 or 2 and **ISAVE** (1) = 3, EST should be unchanged from the previous call to ZLACN2. On exit, EST is an estimate (a lower bound) for **norm** (A).

KASE (input/output) INTEGER
: On the initial call to ZLACN2, KASE should be 0. On an intermediate return, KASE will be 1 or 2, indicating whether X should be overwritten by A * X or A' * X. On the final return from ZLACN2, KASE will again be 0.

ISAVE (input/output) INTEGER array, dimension (3)
: ISAVE is used to save variables between calls to ZLACN2

## Further Details

Contributed by Nick Higham, University of Manchester.  
Originally named CONEST, dated March 16, 1988.  
Reference: N.J. Higham, "FORTRAN codes for estimating the one-norm of a real or complex matrix, with applications to condition estimation", ACM Trans. Math. Soft., vol. 14, no. 4, pp. 381-396, December 1988. Last modified: April, 1999  
This is a thread safe version of ZLACON, which uses the array ISAVE in place of a SAVE statement, as follows:  
ZLACON ZLACN2  
JUMP **ISAVE** (1)  
J **ISAVE** (2)  
ITER **ISAVE** (3)