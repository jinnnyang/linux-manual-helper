---
title: libsox(3) - Linux man page
source: "https://linux.die.net/man/3/libsox"
---

# libsox(3) - Linux man page

## Name

libsox - SoX, an audio file-format and effect library

## Synopsis

```
#include <sox.h>int sox_format_init(void);
void sox_format_quit(void);
sox_format_t
sox_open_read(const char *path, const sox_signalinfo_t *info, const char
*filetype);
sox_format_t sox_open_write(sox_bool (*overwrite_permitted)(const
char *filename), const char *path, const sox_signalinfo_t *info, const
char *filetype, const char *comment, sox_size_t length, const sox_instrinfo_t
*instr, const sox_loopinfo_t *loops);
sox_size_t sox_read(sox_format_t ft,
sox_ssample_t *buf, sox_size_t len);
sox_size_t sox_write(sox_format_t ft,
sox_ssample_t *buf, sox_size_t len);
int sox_close(sox_format_t ft);
int
sox_seek(sox_format_t ft, sox_size_t offset, int whence);
sox_effect_handler_t
const *sox_find_effect(char const *name);
sox_effect_t *sox_create_effect(sox_effect_handler_t
const *eh);
int sox_effect_options(sox_effect_t *effp, int argc, char *
const argv[]);
sox_effects_chain_t *sox_create_effects_chain(sox_encodinginfo_t
const *in_enc, sox_encodinginfo_t const *out_enc);
void sox_delete_effects_chain(sox_effects_chain_t
*ecp);
int sox_add_effect(sox_effects_chaint_t *chain, sox_effect_t*effp,
sox_signalinfo_t *in, sox_signalinfo-t const *out);
cc file.c -o file -lsox
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMblc4Y1NFczVRREZieUVsUUlkOWFBOVp3GAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARL7EArsEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3VYNjB5azhEbWlfM2JzNTlpd2RuYWxMeGVVYmNsd1hCOExVbGJSbU1EdVZlWHFleEo4UHBwNGxKZ3ZwaXVpU2gzOWVMZXczcFQweE1Ga1VsWkgwYzl4OFRhRUJqckJtbkdGSFRsaXJJUDlfZnQ0aENYMExrMDRoaHQwZ1FrdzY3YWdlcGdteWI1VHRucmtfaktwT1BGRW9hMGtPNHdiQ3ltc0Fib2M3UThfR1dDX1ZqQTdFZVZpMUJkaDRlVW9yeklST2l3dHdiNkRDV3RkTmpwUUduNUEzd2U1cTlkOFhYczNvcncyNTB0NHZpVlk0UGI2dFludm9zdE84MXhiSXFHc1kxajZCYlg3Yk9nMlR4TnhTdmJUUTlQVzJfdEdUUGY3dElZNGpFWkZOWUN3dWtEUldCMnBHLUpkV1hNRmtjQTNUbWhYLUF6QzJSR1dSU3U5OXB2Q1o3YzBjbmhNSlg1TU5oc3NUbklPbXlfMUUtSHNyZjRwZV82OFVfYlhfdmZQRDNCbmdScmp6bjQxa2Y3UWF3eElIMnFBcE5rLUw5OVVMMkV1V1paVUdUdFNCMFAySFNqLUd2RGlrNExNMlZQNkhpM1QzQUd5YTNDTlVLRENaY0Z3cWJtSW9qLVVPeGF2X181TVFKaDlNOVdFLVl1bXBQLXI3bVZLd2tnRTFEUEJ3Z2o5LW96c3hyYVhRdkI4bG9ubk5oX2N6eWIycmE3dFZlN3BsMkg4SlRaaEN2VkhlRWNXaEZIZ1RqNFRFRUw5bnVOakpOUm1EZk1BaGNVMTZTbnAyTGtwS0V5eDVmMU5zR1RFbXQxYVhFemF4aE5LOGloNldVQzZUc1pvTGNQLTBVSFJYQS1qTzJBRTBqVS1CM3Q5MFpMdlU0YTVDU2RQVEpWUXF1Q1p5Ql9tNWV0YWpJZTN6M1VhWDdPZGh3UTB4eEs1M09YOXNPZ0haWlZ6THNzU2dRNld5ckMzN2xtWVRMaHpjX2lmYnptU0xUdkJnenVqbERrNkJ6SXNzS1NvSE40R2x6ZVZSTXFUVXE3dUluMm5tdExIalh0MUpQbnJPR1ZOVFFfUTNLa241eVEtUmVxM0NDUmlXbjE5YlE2ZEJjZ2xVbFhpSmNPdTg5RUNybEl0SEN5V056Y0V3LUdGUlhsZTZRYzFha0ptSjNhT2Fnak9oUzAzeTkyRnlxWmdqQ3NPYWpweUZ2dGlHaXNKTXFnNTkxUTZNWFYyZVRYZWtqTDROZUcyS21waWlwRG16eHhaOG9TeTJWYWdVbXlIdHN2eUV1SzA0c2pvd2hRYjBvNTE0Z0hkbUVjLVhwOUZULU5fdE1FUUgxb3BPaTdxZU5TWnJGSkRnMUc0RW1Pd05CT2JRNlVmSXJaZWJuVnh1ekluYnM2N2FiVWM2bXJxRUJWT0w3bTUzR2hKU3gxcXNvWndVRE5kRzZpSVhqWllmQmhEM2hvV0ZzTDBGN3FqZFMtVzFpcmFlZS1pYkp6cUdqZDlnREZkRTJja0RWdlFhYXI2dUVobExxVUFLakJSZ3hsemViR1BqZXRraDVaM2hoa2hpekdlLVl2b1U3eXVJclI5NWpUTUhBS2h0bkg3NmZDQmZBTkhqNDlFTWc3TVdRNXNQVldJdGJSdlpjU3VwMUFHcV91R2xONVc3RW84YlF4b3Z3aURfM0ZSc0R6VTBPWXg0RFhDYjBuaVFHWnNmZ1BvUkI1cHA5VHNmRXdZTldhcWxib0tLaDU2bVlYdFB1SzRtWjdscEdZOFYxRndVMEdfcUYyNzFTVnYtbFRENHpFbWJNVlU5WTBkbWdlWmZ3SllyaE9va1BQM0ZFaWVfUHAyM3U1akRIUG1fY212LTQ2bk93ckh4NUY2cGItUThvSmMmc2FpPUFNZmwtWVJhU2w3NHQtTTc3NThNYzRNV0pwUldoTW5ObjB4MHZFMm8wZEFpR0tuUEo1cktWOGwzSTZpMVhoZ2NvaWw3azBqdFp5dk5jdi1TVHlIWHhWUjZPeU1wdzVsd1B1OWhCX24tTXQwTDRHSE4wTkt1SlZpVkVqcHV5OVllMFlkcU5OMlFiN2NucC1LajZ2OVlwaTlHeTRLaHZVY2hHajE0MmVvSzcwQ3QtUmRYUmhhSEhqUmtrZ0QzT1BsZnF3dXRiWFNEY2d5NXRmWFJGb1g0QnBJd0ZuLUktclVCS1pqdm5ZS3dpRk9NN1FNcDE1VnBrUEJ3NEp2ZDBZdlBLRGpYVDhmUWZkd2RkNnFyN3VxbVVLU3pIaEItSVZSQVFBM2RmYk93OE51OXp3Ql9udlpxME1mcmV0Z3ZLaWxBMVFsdEJvUFNmRkMydlJEU2V1NEQtQU5fb3BTRElkOCZzaWc9Q2cwQXJLSlN6TkUxaGtydWFjY3ZFQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZheW0yY0U3UmdFS2x4RldWVTh0MHJ5WVIxZVhaUWpEZEFKQXNCYU9GYzRjODAyT2tuMnIwRklnSEdLUnRMd3MwejdFcUFuV1FNSmR0aXpHc0dvSnhMWUlLaDd5Vkd4UlE5Y01FZm9OSDVuUzhwVkMyaFQ2WkhRM0hfU0RTNHhaU3c1dGxFZlpPOW80YWNqa0ZpdXZUUVYzOXhMYnk1N0w5S1pjNEdaWkx5b2pfUFFsNkhGS2xFb2RVbWppaFJCYlZGRF9hc0I0MzR4VHEwbUdsallmMVlDajFGZU90REF4N0FoeGdaRlZKOXBFWFVST1BLUXU0em8tR0UxNGRoMWpPTVZPOFZUc3NaZ3NnN1FpMkZVWUFREgAaACABKAAwBDgAGh4KGkNMblc4Y1NFczVRREZieUVsUUlkOWFBOVp3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CA0YxA70CavnIFbyJ1sQP9cH2uQae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNHg8-Om_gz6oAwHIA8sEqgTcAU_Qwxy1JAyThzKDz5Tgwfjuu-2cjkBsnUHuPewrbaF6AbcdPlNG6WbGhmAkuO6i69AnjFhkp3goZXpAJPL9-sQY1h0i6b_9H5wZX2mtFsov2VvTUM25FP_RZUm-DHSS8u_2YNsj_RhC9GEaE3G-lK88L1PsXNiCHA0DaOGdceS7eouavyo1aY3WO0-nYfSg-3swAhzkUIRhX7raA9vmOxdvqNF9eW2uX6gqB56xd3U7uwyiLFTc8QqbfOpbTVR07hNK096-u5LsnjllWkouSERktCEF_0AC5Se23xTABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli_gO7EhLOUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwi72vHEhLOUAxW8hJUCHfWgPWfwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA0Pf7QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE&num=1&cid=CAQS0gEABaugfaym2cE7RgEKlxFWVU8t0ryYR1eXZQjDdAJAsBaOFc4c802Okn2r0FIgHGKRtLws0z7EqAnWQMJdtizGsGoJxLYIKh7yVGxRQ9cMEfoNH5nS8pVC2hT6ZHQ3H_SDS4xZSw5tlEfZO9o4acjkFiuvTQV39xLby57L9KZc4GZZLyoj_PQl6HFKlEodUmjihRBbVFD_asB434xTq0mGljYf1YCj1FeOtDAx7AhxgZFVJ9pEXUROPKQu4zo-GE14dh1jOMVO8VTssZgsg7Qi2FUYAQ&sig=AOD64_1D6ZgSC87-pGGBRSk0DBXKtN26hw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE)[天翼云-安全隔离版OpenClaw部署  
服务,低至8.8元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CA0YxA70CavnIFbyJ1sQP9cH2uQae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNHg8-Om_gz6oAwHIA8sEqgTcAU_Qwxy1JAyThzKDz5Tgwfjuu-2cjkBsnUHuPewrbaF6AbcdPlNG6WbGhmAkuO6i69AnjFhkp3goZXpAJPL9-sQY1h0i6b_9H5wZX2mtFsov2VvTUM25FP_RZUm-DHSS8u_2YNsj_RhC9GEaE3G-lK88L1PsXNiCHA0DaOGdceS7eouavyo1aY3WO0-nYfSg-3swAhzkUIRhX7raA9vmOxdvqNF9eW2uX6gqB56xd3U7uwyiLFTc8QqbfOpbTVR07hNK096-u5LsnjllWkouSERktCEF_0AC5Se23xTABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli_gO7EhLOUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwi72vHEhLOUAxW8hJUCHfWgPWfwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA0Pf7QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE&num=1&cid=CAQS0gEABaugfaym2cE7RgEKlxFWVU8t0ryYR1eXZQjDdAJAsBaOFc4c802Okn2r0FIgHGKRtLws0z7EqAnWQMJdtizGsGoJxLYIKh7yVGxRQ9cMEfoNH5nS8pVC2hT6ZHQ3H_SDS4xZSw5tlEfZO9o4acjkFiuvTQV39xLby57L9KZc4GZZLyoj_PQl6HFKlEodUmjihRBbVFD_asB434xTq0mGljYf1YCj1FeOtDAx7AhxgZFVJ9pEXUROPKQu4zo-GE14dh1jOMVO8VTssZgsg7Qi2FUYAQ&sig=AOD64_1D6ZgSC87-pGGBRSk0DBXKtN26hw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CA0YxA70CavnIFbyJ1sQP9cH2uQae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNHg8-Om_gz6oAwHIA8sEqgTcAU_Qwxy1JAyThzKDz5Tgwfjuu-2cjkBsnUHuPewrbaF6AbcdPlNG6WbGhmAkuO6i69AnjFhkp3goZXpAJPL9-sQY1h0i6b_9H5wZX2mtFsov2VvTUM25FP_RZUm-DHSS8u_2YNsj_RhC9GEaE3G-lK88L1PsXNiCHA0DaOGdceS7eouavyo1aY3WO0-nYfSg-3swAhzkUIRhX7raA9vmOxdvqNF9eW2uX6gqB56xd3U7uwyiLFTc8QqbfOpbTVR07hNK096-u5LsnjllWkouSERktCEF_0AC5Se23xTABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli_gO7EhLOUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwi72vHEhLOUAxW8hJUCHfWgPWfwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA0Pf7QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE&num=1&cid=CAQS0gEABaugfaym2cE7RgEKlxFWVU8t0ryYR1eXZQjDdAJAsBaOFc4c802Okn2r0FIgHGKRtLws0z7EqAnWQMJdtizGsGoJxLYIKh7yVGxRQ9cMEfoNH5nS8pVC2hT6ZHQ3H_SDS4xZSw5tlEfZO9o4acjkFiuvTQV39xLby57L9KZc4GZZLyoj_PQl6HFKlEodUmjihRBbVFD_asB434xTq0mGljYf1YCj1FeOtDAx7AhxgZFVJ9pEXUROPKQu4zo-GE14dh1jOMVO8VTssZgsg7Qi2FUYAQ&sig=AOD64_1D6ZgSC87-pGGBRSk0DBXKtN26hw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE)[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CA0YxA70CavnIFbyJ1sQP9cH2uQae4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNHg8-Om_gz6oAwHIA8sEqgTcAU_Qwxy1JAyThzKDz5Tgwfjuu-2cjkBsnUHuPewrbaF6AbcdPlNG6WbGhmAkuO6i69AnjFhkp3goZXpAJPL9-sQY1h0i6b_9H5wZX2mtFsov2VvTUM25FP_RZUm-DHSS8u_2YNsj_RhC9GEaE3G-lK88L1PsXNiCHA0DaOGdceS7eouavyo1aY3WO0-nYfSg-3swAhzkUIRhX7raA9vmOxdvqNF9eW2uX6gqB56xd3U7uwyiLFTc8QqbfOpbTVR07hNK096-u5LsnjllWkouSERktCEF_0AC5Se23xTABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli_gO7EhLOUA7EJlcfTLMjJ80eACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJDTsgNAeoNEwi72vHEhLOUAxW8hJUCHfWgPWfwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA0Pf7QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE&num=1&cid=CAQS0gEABaugfaym2cE7RgEKlxFWVU8t0ryYR1eXZQjDdAJAsBaOFc4c802Okn2r0FIgHGKRtLws0z7EqAnWQMJdtizGsGoJxLYIKh7yVGxRQ9cMEfoNH5nS8pVC2hT6ZHQ3H_SDS4xZSw5tlEfZO9o4acjkFiuvTQV39xLby57L9KZc4GZZLyoj_PQl6HFKlEodUmjihRBbVFD_asB434xTq0mGljYf1YCj1FeOtDAx7AhxgZFVJ9pEXUROPKQu4zo-GE14dh1jOMVO8VTssZgsg7Qi2FUYAQ&sig=AOD64_1D6ZgSC87-pGGBRSk0DBXKtN26hw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIudbxxISzlAMVvISVAh31oD1nEAEYASAAEgIXcPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWu1Gkx8fe89XFByWLLN_qS51xqcoGh-F8aIuv8_F4ctCWAY_7lifL2oD1NUrh0g7LF9YderZ3gSxOMC_kFIWqbpk6P_-M3ieUHYGd9D29qJAqxynjDxK8dfL2Q-a-aySUB-TX86qhEj1l3yKUiP80Me_zyaxH8d7tQMIbctteDj6hZ2MU13y1ZHG5u1Yrsnb88AWZ7Ff3lc4zVi6uMQKOmrBp05sBUAVM_t0PJqLlH9o-5ew-OYrY-Jk3tKCHNjIIdVVzfyu3T0m_4J36Dg3UoWoJfyVb2AbAzoX3mZspZlwFh3q-mk24_czKIA0e8i-rv5eEY1HdDxxkB8hyybehl-tlz7s3BMGgZzuLNAtOZvup59wFC7G722Cs6wj-HfJUpBoa3f5KmWwzzF_R0g0JbRj8myTNkG6KzShgvXwsD_nVQPHd67KzedThdP6-gKhWC34js5Uxdc1jDcvF7DoW5TYXWB4HMEWfkctJZ3zUDbapiyE7T2Ho6Pe0kCbjRjkiDPbstpHzCPgODy1ZEypuVsVhU_1FGiPEfE0C1ODD_WuMwGL2pqMDj11NRoC0qzlY1q0arAbCO8dKm80FjPsu75bs3Sh73ff0I3APjZc1cYhv4xTFQGfCYuNRiHxWkq8pJXe4sA0RJLX_vszIxKpjOP1u76dJlzup8qtXTkUxBQjim750zhKFE1jyx_fyGataC4P-C0_4j-8E355Q_l8U5-rp13uoTfTQENaJzZ8c89XLN0b-VR1e-RRsgA63e-sdhM1OGW_ItAq72SUnMc1vcp2ktKF0q2Qmtmy-b07-vi11PgZREtIHe-277MU1XlBLDZ_tcs-F_xOZJNn7NS2e1sgGPOaxgZMPOWCoDfCfuV0xyLA1Onscl5KfpvQ6N7CgCksBH_rPSMoBqx4p5m9j3COD7aOfQWZyKRrvz9GHaH9-V5ajbbcD0zVffIubPCP15Kj8mnTMLMZT9Cs6Bc9SXS0PUn5MV4lJCUI0OPWnUd3IN-mBK3KH1qtQlGW1gz67kE8eA12a8FqYQ1E4CxP5s9wP9uOwdt9mMfh2YayeCRQLqAG2RVxvyFidw-5ny8AlWwA0SnKbRKOLeVr0bzNxEJvbZxcc7T_egnvs1_sipmr6iFaye5SXSiTbSaU_fqu8831NWU-4QRbtE_tIceVhxsJepT48oVioxfwi1UdjS4XqA345gbBYWn9c6IUpM1hniSwzxU0yfRycPUwXnX-md5vxEhmz44E8BEyGR4LrnfJKQPCRFXLh8VfW69fVyougXL0Pteuxe3Vlok9zQmjwnJTD0WIyhJGto_uxORvQuG9GNaNvk81LDjahiPtID1LymrxFdcbuiWE2TX06p5JlQs9DJgYTzm8aNsbq85KTiOq5UZlIG_J0o4nQ1lCJ-SOI2N4Dw1eZSqGWMiGAyKQcdxSc0Wg4SRkogjQiKD36RXmk703L9W1JuCYVhMOUXJTQDKIV36BvDrOE182B72Nqp_K_Oo6nO04Cooq4-M6PPebCusZU_H6-n3sLitQnjUkaCVhFaKpkN3n0wWlmeE7Dcx4zbqsnDl2npB9zEvqdBqL58zizP_1YPC9HyvF9PNfjtu35UEYZb3C0JXPKRjg3yK_ZdHae1hz7Wc2-OfkclZCARYS-kXPmVWRqWdfEGj95GpeyLgSy6OlMnTVsoJdxNBfCBNvLflqPRe2Y1FR4513TznxpW1arv3mK5GyPYtAC2LQEgji74fcNbMRkxOWv36LVUpBYo0ZF23vFBCwS-qf9JyV-_ZbSHkHnZdh_Z8ObXdVBZ1zpM-LtS4idB-XvbbLybbKMMlxMvY5YmBsqf9U_hG1S19M9e2OzZEZBbd_9AnOmlOVTxajaKSI473xK3iWn9ECSF-KZPFwwGGtTWuqL8N7VIJZ-zyduQI3aFl81XLg2cXSFwFU7tJRph7zByV9nBbJ-rKnIik2113gUKJNeomfYYcGZ3RdSUCdbp1sUcozTT99QLoywqKPpG8_HMrDkeh2wD3v2r7wTqWtIi43c0SVjmEnZi-jbofw_b5i-sQAQd7-ta7GcFIqDVmCp-uKmXVot5BbUDZOghXjSYgj13vUJfZWG-pDRHlz4xVOUMTudTZjDH9uWmkv598jV6Zr5NtmATF6WrOWluJQGtKUSeNLtlSkEP2a_bxLdaEsXBOOGGuDzbUkcQ0yfxbNFIAo3a-HbRO0KhUreq5rdWWKq9M774a_jcZyMSi8LnZZoIIwof14oORWdu58UC6Zls-T6HZZf4mLJA2LWVtNlmWFKKJkct_2H7Z2GpSyr9z9PsC5fa97qGOTQR5BTJ0EM1oOYlYtmBt0JvbcI2oTvp8fPWHzYOAegDqmugIpf-_6t8ZqiR7JZT0h_lWixAkeqY__6ckBa_wz3gzASx9vbtyl-I_shMTdMgJkKP4K1GBfSqpNUP&opi=122715837) *libsox* is a library of sound sample file format readers/writers and sound effects processors. It is mainly developed for use by SoX but is useful for any sound application.

**sox_format_init** function performs some required initialization related to all file format handlers. If compiled with dynamic library support then this will detect and initialize all external libraries. This should be called before any other file operations are performed.

**sox_format_quit** function performs some required cleanup related to all file format handlers.

**sox_open_input** function opens the file for reading whose name is the string pointed to by *path* and associates an sox_format_t with it. If *info* is non-NULL then it will be used to specify the data format of the input file. This is normally only needed for headerless audio files since the information is not stored in the file. If *filetype* is non-NULL then it will be used to specify the file type. If this is not specified then the file type is attempted to be derived by looking at the file header and/or the filename extension. A special name of "-" can be used to read data from stdin.

**sox_open_output** function opens the file for writing whose name is the string pointed to by *path* and associates an sox_format_t with it. If *info* is non-NULL then it will be used to specify the data format of the output file. Since most file formats can write data in different data formats, this generally has to be specified. The info structure from the input format handler can be specified to copy data over in the same format. If *comment* is non-NULL, it will be written in the file header for formats that support comments. If *filetype* is non-NULL then it will be used to specify the file type. If this is not specified then the file type is attempted to be derived by looking at the filename extension. A special name of "-" can be used to write data to stdout.

The function **sox_read** reads *len* samples in to *buf* using the format handler specified by *ft* . All data read is converted to 32-bit signed samples before being placed in to *buf* . The value of *len* is specified in total samples. If its value is not evenly divisable by the number of channels, undefined behavior will occur.

The function **sox_write** writes *len* samples from *buf* using the format handler specified by *ft* . Data in *buf* must be 32-bit signed samples and will be converted during the write process. The value of *len* is specified in total samples. If its value is not evenly divisable by the number of channels, undefined behavior will occur.

The **sox_close** function dissociates the named *sox_format_t* from its underlying file or set of functions. If the format handler was being used for output, any buffered data is written first.

The function **sox_find_effect** finds effect *name* , returning a pointer to its *sox_effect_handler_t* if it exists, and NULL otherwise.

The function **sox_create_effect** instantiates an effect into a *sox_effect_t* given a *sox_effect_handler_t ** . Any missing methods are automatically set to the corresponding **nothing** method.

The function **sox_effect_options** allows passing options into the effect to control its behavior. It will return SOX_EOF if there were any invalid options passed in. On success, the *effp->in_signal* will optional contain the rate and channel count it requires input data from and *effp->out_signal* will optionally contain the rate and channel count it outputs in. When present, this information should be used to make sure appropriate effects are placed in the effects chain to handle any needed conversions.

Passing in options is currently only supported when they are passed in before the effect is ever started. The behavior is undefined if its called once the effect is started.

**sox_create_effects_chain** will instantiate an effects chain that effects can be added to. *in_enc* and *out_enc* are the signal encoding of the input and output of the chain respectively. The pointers to *in_enc* and *out_enc* are stored internally and so their memory should not be freed. Also, it is OK if their values change over time to reflect new input or output encodings as they are referenced only as effects start up or are restarted.

**sox_delete_effects_chain** will release any resources reserved during the creation of the chain. This will also call **sox_delete_effects** if any effects are still in the chain.

**sox_add_effect** adds an effect to the chain. *in* specifies the input signal info for this effect. *out* is a suggestion as to what the output signal should be but depending on the effects given options and on *in* the effect can choose to do differently. Whatever output rate and channels the effect does produce are written back to *in* . It is meant that *in* be stored and passed to each new call to **sox_add_effect** so that changes will be propagated to each new effect.

SoX includes skeleton C files to assist you in writing new formats (skelform.c) and effects (skeleff.c). Note that new formats can often just deal with the header and then use raw.c's routines for reading and writing.

example0.c and example1.c are a good starting point to see how to write applications using libsox. sox.c itself is also a good reference.

## Return Value

Upon successful completion **sox_open_input** and **sox_open_output** return an *sox_format_t* (which is a pointer). Otherwise, NULL is returned. TODO: Need a way to return reason for failures. Currently, relies on **sox_warn** to print information.

**sox_read** and **sox_write** return the number of samples successfully read or written. If an error occurs, or the end-of-file is reached, the return value is a short item count or SOX_EOF. TODO: **sox_read** does not distiguish between end-of-file and error. Need an feof() and ferror() concept to determine which occured.

Upon successful completion **sox_close** returns 0. Otherwise, SOX_EOF is returned. In either case, any further access (including another call to **sox_close** ()) to the handler results in undefined behavior. TODO: Need a way to return reason for failures. Currently, relies on sox_warn to print information.

Upon successful completion **sox_seek** returns 0. Otherwise, SOX_EOF is returned. TODO Need to set a global error and implement sox_tell.

## Errors

TODO

## Internals

SoX's formats and effects operate on an internal buffer format of signed 32-bit longs. The data processing routines are called with buffers of these samples, and buffer sizes which refer to the number of samples processed, not the number of bytes. File readers translate the input samples to signed 32-bit integers and return the number of samples read. For example, data in linear signed byte format is left-shifted 24 bits.

This does cause problems in processing the data. For example:  
*obuf++ = (*ibuf++ + *ibuf++)/2;

would *not* mix down left and right channels into one monophonic channel, because the resulting samples would overflow 32 bits. Instead, the ''avg'' effects must use:  
*obuf++ = *ibuf++/2 + *ibuf++/2;

Stereo data is stored with the left and right speaker data in successive samples. Quadraphonic data is stored in this order: left front, right front, left rear, right rear.

## Formats

A *format* is responsible for translating between sound sample files and an internal buffer. The internal buffer is store in signed longs with a fixed sampling rate. The *format* operates from two data structures: a format structure, and a private structure.

The format structure contains a list of control parameters for the sample: sampling rate, data size (8, 16, or 32 bits), encoding (unsigned, signed, floating point, etc.), number of sound channels. It also contains other state information: whether the sample file needs to be byte-swapped, whether sox_seek() will work, its suffix, its file stream pointer, its *format* pointer, and the *private* structure for the *format* .

The *private* area is just a preallocated data array for the *format* to use however it wishes. It should have a defined data structure and cast the array to that structure. See voc.c for the use of a private data area. Voc.c has to track the number of samples it writes and when finishing, seek back to the beginning of the file and write it out. The private area is not very large. The ''echo'' effect has to malloc() a much larger area for its delay line buffers.

A *format* has 6 routines:

startread
: Set up the format parameters, or read in a data header, or do what needs to be done.

read
: Given a buffer and a length: read up to that many samples, transform them into signed long integers, and copy them into the buffer. Return the number of samples actually read.

stopread
: Do what needs to be done.

startwrite
: Set up the format parameters, or write out a data header, or do what needs to be done.

write
: Given a buffer and a length: copy that many samples out of the buffer, convert them from signed longs to the appropriate data, and write them to the file. If it can't write out all the samples, fail.

stopwrite
: Fix up any file header, or do what needs to be done.

## Effects

An effects loop has one input and one output stream. It has 5 routines.

getopts
: is called with a character string argument list for the effect.

start
: is called with the signal parameters for the input and output streams.

flow
: is called with input and output data buffers, and (by reference) the input and output data buffer sizes. It processes the input buffer into the output buffer, and sets the size variables to the numbers of samples actually processed. It is under no obligation to read from the input buffer or write to the output buffer during the same call. If the call returns SOX_EOF then this should be used as an indication that this effect will no longer read any data and can be used to switch to drain mode sooner.

drain
: is called after there are no more input data samples. If the effect wishes to generate more data samples it copies the generated data into a given buffer and returns the number of samples generated. If it fills the buffer, it will be called again, etc. The echo effect uses this to fade away.

stop
: is called when there are no more input samples to process. *stop* may generate output samples on its own. See echo.c for how to do this, and see that what it does is absolutely bogus.

## Linking

The method of linking against libsox and libsfx depends on how SoX was built on your system. For a static build, just link against the libraries as normal. For a dynamic build, you should use libtool to link with the correct linker flags. See the libtool manual for details; basically, you use it as:

libtool --mode=link gcc -o prog /path/to/libsox.la /path/to/libsfx.la

## Bugs

This manual page is both incomplete and out of date.

## See Also

***[sox](https://linux.die.net/man/1/sox)** (1)* , ***[soxformat](https://linux.die.net/man/7/soxformat)** (7)*

example*.c in the SoX source distribution.

## License

Copyright 1991 Lance Norskog and Sundry Contributors. Copyright 1998-2007 by Chris Bagwell and SoX Contributors.

This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1, or (at your option) any later version.

This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.

## Authors

Chris Bagwell ([cbagwell@users.sourceforge.net](mailto:cbagwell@users.sourceforge.net)). Other authors and contributors are listed in the AUTHORS file that is distributed with the source code.

## Referenced By

**[soxi](https://linux.die.net/man/1/soxi)** (1)