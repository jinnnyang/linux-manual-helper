---
title: clarft(l) - Linux man pagetemutemu
source: "https://linux.die.net/man/l/clarft"
---

# clarft(l) - Linux man page

## Name

CLARFT - forms the triangular factor T of a complex block reflector H of order n, which is defined as a product of k elementary reflectors

## Synopsis

SUBROUTINE CLARFT(

DIRECT, STOREV, N, K, V, LDV, TAU, T, LDT )

CHARACTER

DIRECT, STOREV

INTEGER

K, LDT, LDV, N

COMPLEX

T( LDT, * ), TAU( * ), V( LDV, * )

## Purpose

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEM9_pzzv6b6gp0LCMe6vE2A&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTZ8y5X-2vsuziQAte_u6-sGbvcAwjuaCIJJaABy5z3QUUSeIpWlWsI7PHDbnUHB2zDGpKsASgaJUBolxyUsBjoQ-WvZw)

CLARFT forms the triangular factor T of a complex block reflector H of order n, which is defined as a product of k elementary reflectors. If DIRECT = 'F', H = **H** (1) **H** (2) . . . **H** (k) and T is upper triangular; If DIRECT = 'B', H = **H** (k) . . . **H** (2) **H** (1) and T is lower triangular. If STOREV = 'C', the vector which defines the elementary reflector **H** (i) is stored in the i-th column of the array V, and  
H = I - V * T * V'  
If STOREV = 'R', the vector which defines the elementary reflector **H** (i) is stored in the i-th row of the array V, and  
H = I - V' * T * V

## Arguments

DIRECT (input) CHARACTER*1

: Specifies the order in which the elementary reflectors are multiplied to form the block reflector:  
  = 'F': H = **H** (1) **H** (2) . . . **H** (k) (Forward)  
  = 'B': H = **H** (k) . . . **H** (2) **H** (1) (Backward)

STOREV (input) CHARACTER*1
: Specifies how the vectors which define the elementary reflectors are stored (see also Further Details):  
  = 'R': rowwise

N (input) INTEGER
: The order of the block reflector H. N >= 0.

K (input) INTEGER
: The order of the triangular factor T (= the number of elementary reflectors). K >= 1.

V (input/output) COMPLEX array, dimension
: (LDV,K) if STOREV = 'C' (LDV,N) if STOREV = 'R' The matrix V. See further details.

LDV (input) INTEGER
: The leading dimension of the array V. If STOREV = 'C', LDV >= max(1,N); if STOREV = 'R', LDV >= K.

TAU (input) COMPLEX array, dimension (K)
: **TAU** (i) must contain the scalar factor of the elementary reflector **H** (i).

T (output) COMPLEX array, dimension (LDT,K)
: The k by k triangular factor T of the block reflector. If DIRECT = 'F', T is upper triangular; if DIRECT = 'B', T is lower triangular. The rest of the array is not used.

LDT (input) INTEGER
: The leading dimension of the array T. LDT >= K.

## Further Details

The shape of the matrix V and the storage of the vectors which define the **H** (i) is best illustrated by the following example with n = 5 and k = 3. The elements equal to 1 are not stored; the corresponding array elements are modified but restored on exit. The rest of the array is not used.  
DIRECT = 'F' and STOREV = 'C': DIRECT = 'F' and STOREV = 'R': V = ( 1 ) V = ( 1 v1 v1 v1 v1 ) ( v1 1 ) ( 1 v2 v2 v2 ) ( v1 v2 1 ) ( 1 v3 v3 ) ( v1 v2 v3 )  
( v1 v2 v3 )  
DIRECT = 'B' and STOREV = 'C': DIRECT = 'B' and STOREV = 'R': V = ( v1 v2 v3 ) V = ( v1 v1 1 ) ( v1 v2 v3 ) ( v2 v2 v2 1 ) ( 1 v2 v3 ) ( v3 v3 v3 v3 1 ) ( 1 v3 )  
( 1 )

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPpVD5npr7nk1q783j_zkRo&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT_Mzs8Ce8jFlLX1C-GHyzxjPCBd-uSjoeu5hCEesAljpy2tFCuxUhym0XfONqBT0W_Ed-X-W4HuUMGO76Db2lusatu_g)