---
title: x509_store_ctx_get_error_depth(3) - Linux man page
source: "https://linux.die.net/man/3/x509_store_ctx_get_error_depth"
---

# x509_store_ctx_get_error_depth(3) - Linux man page

## Name

X509_STORE_CTX_get_error, X509_STORE_CTX_set_error, X509_STORE_CTX_get_error_depth, X509_STORE_CTX_get_current_cert, X509_STORE_CTX_get1_chain, X509_verify_cert_error_string - get or set certificate verification status information

## Synopsis

```
#include <openssl/x509.h>
#include <openssl/x509_vfy.h>

int    X509_STORE_CTX_get_error(X509_STORE_CTX *ctx);
void   X509_STORE_CTX_set_error(X509_STORE_CTX *ctx,int s);
int    X509_STORE_CTX_get_error_depth(X509_STORE_CTX *ctx);
X509 * X509_STORE_CTX_get_current_cert(X509_STORE_CTX *ctx);

STACK_OF(X509) *X509_STORE_CTX_get1_chain(X509_STORE_CTX *ctx);

const char *X509_verify_cert_error_string(long n);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNNYVpxOWkwdHBRREZlTmNDQVFkN1pBbFJ3GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES7xEK4BFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzREJLcFVqY1M4bkVJWS1lTFBwbjROUmRENXBMdG5rWDB4RnU3ZjVmNVVNaEZOc243bzAzR3NIRV9vTHpnZkJncWZSekJyUG9GbU5BRE1pNnd2dkpkUmhXQlExODl3bTkyMmJBOEV4T0hCenNDRnB1M0tfWVlIRG56SkFKV0t6bzlHY0p1cUZyQ2toTXhpME1LZmdwVDZMWEttMjRvRjRZZWQzSFVsZDlmczdwTnJ5eFh3UTRXRlVzc1M3Q3dycHlQY1lnZmNyQmNyT0hvLTNKM05QaGJFSFdZS25zTzRUN1Vud2RqVEtqQ2dpTy12QzhVQTZhb3R6cGNjQWp2MDhNWHBXM2EwemNmMTRQRHZkb3VVbUxpeEYxd2FqcVIwdW9WUWFEZmdxelY0eTVyOHFhbHUxLWVuenhUbDhBbURRTEgyd1FpNFZXY0ItNW5BVkJSSkJPN1BaSURwWXg1R3JLQk1CdVM4UzhGSktSU1RSMzVLeENDNXpNRjFzZG9UUUVEWXJrLWdVeEhFbkViX3hscV9vbG4wZUowcm1SQmE2UzhLdGY1ZkNmMGZJSC1YMWNDVlVGM01KZWhNY05NbXdQVVhUOTNnYXRyUV9HNEphYnZSM3k2eEY0VUJGS2pQbUx4MkJNVG05WEFtOHE2Y1FLUVEzTjV1bk1lX1lyMWN2WHlCT3J0UjUtV2h4c0ZOaVM2R0FlUmVKMkdmbXh2UWltcm9zdFZVYmc4d2tQNXdmRWxyRGFKNVBZa0I3X1JUQTFQMmNpOTNtQnlBTVF1TlotQndyWEh5VVV4NmFaeUdVeDRsdzE3R0ZlYXBlT280SnBWVGVTdGRsa1ZDZGpralA1ZXFuWDlyNnZSdktsX2I0cWJzVFNFU1V5cWZZN21PXzdaeThVYUktbmZHNkUyM2hjMFJ1ZFVqX1NtTHZLMlVfdnRZcktBVmpPZllHRXZnczcyNkZacm9HNF8xMWNab182QndqSjQ1N1FzT05UOGlfZjJpOEpRbHpxYXVGZ1cyX21NVjZOQ2FYS01CanZlZVVSYTliLUhVajFSSnFaV0xoaGQzLWNTTjZ2WHlrYmVILU5vdmpiWkZwSUszZ25IOWdETFlBVXZ1NWRIR3ROZkZNUXRNR1V0RlJIM3ZWOXU2LWgyMlp1ajFreVFHRE1jcDg4aVlKeGZiS2R5eEdaS3R5Y2xIaThKd1hhZWNFRDNKNEc5NXQ1V29ET210WDZoeC1fTnV4dVpwdkE3WHRsSjdFQ0VIQXB4M0p0WnBFYVhPS3hrenhxV2lLQzNoWkRQeWFkR0o3UW1FUEdOcFNOdk85Qk91WDB3bjg1WEJ0SGRnVDFVcVFPUGhYdzZhb0lEMDlfWjBTRmhUZzhTd2xGVFFHQ3hiVzZmXzZ3UzlMbExmdF9VdHNYWjM2RThhWDZQeUVMS25vWFFlQllfWnRmRzhhMnlEZlRlM1pLMktJNlZnenV5YTVmSVN0blpnY0RRMThBdERaNGc1Y0VuNDlNYnp6N3RfWGVUQXpMVEZTczBiM1VXd2M4enJ0M1R3LVZZbFM3VGxSMUNFN2RpampXdnVsQ0dYRXlyY0Z1eE1CX283cmNydkdqOEhvYnNVVHE3SlhvRDFreVNIanhmRTJCVWNQbHhCeUx1TnUxckVlY1Q3dXMzTWNreGFZTkhrbjdUYkxKaHlwazBta0JQb1dTNDNLeDJyY1RlZFg5Wmo0WTFQWERqaXpEbDRNWmRoeU9IdjR4QlNqYlh0Zlp1RlB4VHcxbTd6TE9wNlNHRmJ2NThlUDNBNDhxelFhZS1NcV85MkxqVF9DNklhRk9xT1RMRGxQUDhKaGUxeko4dE9qNGNxY25SY2wzaS13cTlCSEZzcm5WNG55SHY2em0zY1JrU3F1b1lzdHBDYWxDcGtIUmMmc2FpPUFNZmwtWVJFajVFNUkwWEtJdnUxN1lwMmFZUmVpdVFGYVY4YkVMdVlEVmszMkdkMWdBN25VWUp2ODdqQVRsYlE1N2pudE9hdnNMYURGYkx0eEU4eHlLLUllUjcyVl9keXpOQ0FDaVlEZ1BXUWZjVVpUWGdrbXlCaVk5SHNNbzJucV8tMVZ0NUpMTndzZUdWR3VLTDFnUG1ZQ1JEeUFVWXJsTHpUZVVxaUMyZExHNFRHLWtUellHQUtTQW1VRVpNc1I5NHZlX3BYUkpOMzVsbFpwd2tneEVvaDdDWkc2cHFHSllqc2doVnVuRktxeDJ4azZ4YUFlaUdlR3JieExKWWdFTHY0UEI2dFdwbDQxeVhnUzhjSzlhUzBnM1VxZURQQ0lmbE8tX21IMkxCVmRmT0FVVjNTTl9pUDJpcmJuZkYzOVNMX1Y2YlRZQVRnN2t0Tl9SRVNhVEVPYmttMmF2S2wxNF90SzlVTGdQaDBrRDB2WEZwV1RSQ0tnelZQdUc0ekR6QUwwMHBmWThRWXBBJnNpZz1DZzBBcktKU3pGLUhfSk1NSmJuQUVBRSZjaWQ9Q0FRUzlRRUFCYXVnZldqZVYxYmhrRGswbHMzZWRsWVVMV1JhVjQtMjVZb2xQR1UzSDlBaWtBSGtHaUxEWGpRNEExYkZxbFBJek9jQkRYbUYyUkJuSjhDTVU1RVNiNGsxbDM2RGlrVnBweHRUVFVjTXd3NTVabjZPcS1lUzNvdUZzUndkdEF1NXRHX1FvUFg1VWh6dy1UTEtxbmc5N1B3LXB3ZUNnVElRc0pxRi1zMUFob0RaZFBIdmRpbUxnQlJ1dlZXd1pKR0xzMUVOcHRHX3QwV3VUZUZ0ZVc1RmVkQ3A1ajV6dHNQaDlJMFBPQWVYNHZqSktBeFBEc2tMdmZ6XzVCVXpTQTZ2NmlydUZEelRQZ09fUVhiVFRCakFvdk1vN0piN09fVUJQeERGOEZZNGlhTmZ0R0VHQUQyRXhLNHVnU2VXNEg1Zm1BRVRXeGdCEgAaACABKAAwBDgAGh4KGkNNYVpxOWkwdHBRREZlTmNDQVFkN1pBbFJ3EAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CW8P-KIIEasblD-O5odAP7aGWuQSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE-gFP0M5Kwo9AlJmDNg5VO4R_0PMRhJVIk5qMaHX5pwDKBnrilhC5c6ooqpK60RATdEBd20_z7LA7k4uQD_djLJyRr8nNyG3I9qiT7owDamRhC6ELfYhUnimxcHxg3_S4iKx4jzqzIgY0nVP6nOOMtW5GyWYQMSeQhjBmJBZyjw9RvvO6DvMUtr0-Vm7LXaRFltu9HN1QKbUdQa7Jn5b2Riann7g2opqb1nUDiLHSY-uRqmqpyLy5KAbJYrmhwKS2eD6RTvTEcKRBsOogwCYoFEmSy_tEwMFHJHEqi4A9xJO1nC-Z3CgvC9qvaNxfR4T8vfbVNqDmOEZvqR_TwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYk_eq2LS2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8qCr2LS2lAMV41wIBB3tkCVH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE&num=1&cid=CAQS9QEABaugfWjeV1bhkDk0ls3edlYULWRaV4-25YolPGU3H9AikAHkGiLDXjQ4A1bFqlPIzOcBDXmF2RBnJ8CMU5ESb4k1l36DikVppxtTTUcMww55Zn6Oq-eS3ouFsRwdtAu5tG_QoPX5Uhzw-TLKqng97Pw-pweCgTIQsJqF-s1AhoDZdPHvdimLgBRuvVWwZJGLs1ENptG_t0WuTeFteW5FedCp5j5ztsPh9I0POAeX4vjJKAxPDskLvfz_5BUzSA6v6iruFDzTPgO_QXbTTBjAovMo7Jb7O_UBPxDF8FY4iaNftGEGAD2ExK4ugSeW4H5fmAETWxgB&sig=AOD64_2sFsWkEHxQhgJr-r7VtcewfcJPIg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CW8P-KIIEasblD-O5odAP7aGWuQSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE-gFP0M5Kwo9AlJmDNg5VO4R_0PMRhJVIk5qMaHX5pwDKBnrilhC5c6ooqpK60RATdEBd20_z7LA7k4uQD_djLJyRr8nNyG3I9qiT7owDamRhC6ELfYhUnimxcHxg3_S4iKx4jzqzIgY0nVP6nOOMtW5GyWYQMSeQhjBmJBZyjw9RvvO6DvMUtr0-Vm7LXaRFltu9HN1QKbUdQa7Jn5b2Riann7g2opqb1nUDiLHSY-uRqmqpyLy5KAbJYrmhwKS2eD6RTvTEcKRBsOogwCYoFEmSy_tEwMFHJHEqi4A9xJO1nC-Z3CgvC9qvaNxfR4T8vfbVNqDmOEZvqR_TwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYk_eq2LS2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8qCr2LS2lAMV41wIBB3tkCVH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE&num=1&cid=CAQS9QEABaugfWjeV1bhkDk0ls3edlYULWRaV4-25YolPGU3H9AikAHkGiLDXjQ4A1bFqlPIzOcBDXmF2RBnJ8CMU5ESb4k1l36DikVppxtTTUcMww55Zn6Oq-eS3ouFsRwdtAu5tG_QoPX5Uhzw-TLKqng97Pw-pweCgTIQsJqF-s1AhoDZdPHvdimLgBRuvVWwZJGLs1ENptG_t0WuTeFteW5FedCp5j5ztsPh9I0POAeX4vjJKAxPDskLvfz_5BUzSA6v6iruFDzTPgO_QXbTTBjAovMo7Jb7O_UBPxDF8FY4iaNftGEGAD2ExK4ugSeW4H5fmAETWxgB&sig=AOD64_2sFsWkEHxQhgJr-r7VtcewfcJPIg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CW8P-KIIEasblD-O5odAP7aGWuQSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE-gFP0M5Kwo9AlJmDNg5VO4R_0PMRhJVIk5qMaHX5pwDKBnrilhC5c6ooqpK60RATdEBd20_z7LA7k4uQD_djLJyRr8nNyG3I9qiT7owDamRhC6ELfYhUnimxcHxg3_S4iKx4jzqzIgY0nVP6nOOMtW5GyWYQMSeQhjBmJBZyjw9RvvO6DvMUtr0-Vm7LXaRFltu9HN1QKbUdQa7Jn5b2Riann7g2opqb1nUDiLHSY-uRqmqpyLy5KAbJYrmhwKS2eD6RTvTEcKRBsOogwCYoFEmSy_tEwMFHJHEqi4A9xJO1nC-Z3CgvC9qvaNxfR4T8vfbVNqDmOEZvqR_TwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYk_eq2LS2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8qCr2LS2lAMV41wIBB3tkCVH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE&num=1&cid=CAQS9QEABaugfWjeV1bhkDk0ls3edlYULWRaV4-25YolPGU3H9AikAHkGiLDXjQ4A1bFqlPIzOcBDXmF2RBnJ8CMU5ESb4k1l36DikVppxtTTUcMww55Zn6Oq-eS3ouFsRwdtAu5tG_QoPX5Uhzw-TLKqng97Pw-pweCgTIQsJqF-s1AhoDZdPHvdimLgBRuvVWwZJGLs1ENptG_t0WuTeFteW5FedCp5j5ztsPh9I0POAeX4vjJKAxPDskLvfz_5BUzSA6v6iruFDzTPgO_QXbTTBjAovMo7Jb7O_UBPxDF8FY4iaNftGEGAD2ExK4ugSeW4H5fmAETWxgB&sig=AOD64_2sFsWkEHxQhgJr-r7VtcewfcJPIg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CW8P-KIIEasblD-O5odAP7aGWuQSe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAkazTJRDw4M-qAMByAPLBKoE-gFP0M5Kwo9AlJmDNg5VO4R_0PMRhJVIk5qMaHX5pwDKBnrilhC5c6ooqpK60RATdEBd20_z7LA7k4uQD_djLJyRr8nNyG3I9qiT7owDamRhC6ELfYhUnimxcHxg3_S4iKx4jzqzIgY0nVP6nOOMtW5GyWYQMSeQhjBmJBZyjw9RvvO6DvMUtr0-Vm7LXaRFltu9HN1QKbUdQa7Jn5b2Riann7g2opqb1nUDiLHSY-uRqmqpyLy5KAbJYrmhwKS2eD6RTvTEcKRBsOogwCYoFEmSy_tEwMFHJHEqi4A9xJO1nC-Z3CgvC9qvaNxfR4T8vfbVNqDmOEZvqR_TwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYk_eq2LS2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI8qCr2LS2lAMV41wIBB3tkCVH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE&num=1&cid=CAQS9QEABaugfWjeV1bhkDk0ls3edlYULWRaV4-25YolPGU3H9AikAHkGiLDXjQ4A1bFqlPIzOcBDXmF2RBnJ8CMU5ESb4k1l36DikVppxtTTUcMww55Zn6Oq-eS3ouFsRwdtAu5tG_QoPX5Uhzw-TLKqng97Pw-pweCgTIQsJqF-s1AhoDZdPHvdimLgBRuvVWwZJGLs1ENptG_t0WuTeFteW5FedCp5j5ztsPh9I0POAeX4vjJKAxPDskLvfz_5BUzSA6v6iruFDzTPgO_QXbTTBjAovMo7Jb7O_UBPxDF8FY4iaNftGEGAD2ExK4ugSeW4H5fmAETWxgB&sig=AOD64_2sFsWkEHxQhgJr-r7VtcewfcJPIg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIxpmr2LS2lAMV41wIBB3tkCVHEAEYASAAEgLp6PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXCFCFwKkv3tLTFi1_eg_oI2qWh5sNvkEoAkpHpZP6-vcfp5O08iOPYDsDno-Roiy28d0KRwp3cjVIJfgejbseI_O7EnWRkAgxXZHpg3JyOsmNaDtJUEP7kyxHEKdNngqMUymU_mbt1QHyTJzYMvlrO4KErS5hnDzYR_itmY3y5SE1l9juevJJPFU--mZdQLbgDQOMYZ00QGNNolc8UncblgNYrRamOvaDj56g-XOCM4YuIYVGxHDOYM49s7vDWXto2NIdEVP8Y7Mg62GtdAKJX05uS6BGu0tCuG2mVyB6enDP-IAFHkl3lTA4FCHbgQcjZzVdVZnWrne1TG1dyS-16Gloq3ciPT_8YIY3Ov6G-L_qktUckux1pbxW-Ao2KMIFNHmCCsO5Q12CjLS7o74kFB1cKL5PUoPYSOoDl7Syz22rZA_r9c9b49KgNGEMq4G1LZw_jIVMZMlZHBCN_tg-JxcWX-qr5jdkZFtRYImWakUcr1h6BTIrVDXJzwojlWSkmf8u6Y0_K8xfoVLUx991pDj7HR52H-TbGojG06APkR6QWy1oHRPxqtwoWe7qefq6w1Ke4dMAdwfc4fuAfXJhc6A3cVOaZWwaDiKZalCKumFmkeGBFCni28pD-NfV813T-tqTOoJj5_DyOmThlKAo3u8fD2fFKWyG9bnylKmaJHp9GaPBojFeBuVuoq7Rc3ZI3Cn-3rtqCUjKaxgIADdLHSY_yCNF2-3gXYdGFhOxljcmcSNDbj-_3db1FY8hl4Z5Hgz4BevYvSTcUEuFwgfVvo4w_y1z1dziR8yTnA59uvs9yzyDBX5uHTXnQIRNKWm7z927ttMK2z37sj14cJuMeOEFQKeCbLuav0CM0OzwCRLy9T6icj8-LlIJm1dfnn2XJvFWpAY7unRRUBOt3n7Y_XgbEVAaKnt3iQLVrtzLmWjJzjO44-r-Pr-LU0a38lwAMWF3pAhj4I9OxL-pO1N33WkivVddwL6FQEQn4syrtJc-JK8A6hdVE8mWpe-Z6lxCZ2Ct2g2abr4rSvLcj8rKzOTbzqh3Qz8gUipUcMNXEPEWjGQoreeHgqeJEfTmKh3PgR27ywbDdW2In5HLthWW9d6xeI5oCcW0y2M9hnY63oyRr1RIINmbcx5EMs7eiB9d4PjwyZQlB9c6x-X5mTuBLDam1ByZtdj2_tkOoTcFGQkptCYKEm5Z10hKjqYbmTcDfWaaWByMQT0X1kI7Wcqqi53qyNyxGv4jjTysVvPIBKOxlEuyJgxrXQrOudY1K5C_AqojcZdrkKvYbRDUFM_G1o2iXzH4MM1yMhnDLnvfJz8PVaLIDNJxxLSe3Mw5OEDl_ONLrNTuOHejCQztdwJEfMaAcAELeAqDkVPZv9REwJwo3CjEcgqmmzGlYDUNHyWUOhYetvT3p2JxCKGSItYMWSX0ew1N8kjcJjmx8-6T9JkTHmqDs9UAuY3ZIF-rI4oW6ezRFe0QXjabbgAGe2WVVg5H45y6L3A0h5zNhoXWHk6QhVzskCYMEyOlyf4hcbSXjgDJTc7ADrwczmAFEeCpA2On4A780xvKqRbw63QQdBZwQ2qC32mQdLqoLoCn27AD_jU_nlhbDzcIGrOoPGfwZEXIuKqyRJ-TnPw8CoGhHZnH3-VtHPhpKWxcgCjvYFyPIf8u2IvLUlyOqF7HYAhb87hr41G6UPTrhEyNkRQwklgGv2fMktmeLT3i8f83YBpCvt8P-UrD8Iu4SvllrFUZYxRh8vxhyak1ixaXFA1u5G5smSgb8Yd9XVSyfysDi_AvdJYGzfkpsGUD6RdbwdgGxoJr2xi-ybWFd6iYNt8Pcad4fIb_0dEiNwNGFb9gBO64BaYqrsr2wtXUkDpso0o5i2CBwaTaci-w5kqUjeREbPYLSAVGvnDksB5305S2rloRveVosXaqdjzDfxaSjvgUcVNOQ9YSTOEClpOpZGLM4YZUuQC0qjiqmeboW25Keyi5Bem-IMwMpQNUv1XlP32go99r2cai0rIoJFqk_hsfY2OLR6K5gC1SRKGrMTcgfApWkuDFhSZ0FTJGisBVf5w7DH_-dWalQ0CkCDOU0pbJpEMlaWBWb9H14y3ZGkvsiesPSGCSOdeJseS76Xn479kVbNJDrgm92l7V7GhGniudDNOGEh_9JSaqM-tCapN9d3O55NS2D8Fti6Fh7XPoBDXtU8lTjSTeA_eiFjPTq_SRxqrdmcnhlPhbJk7MF59DAa88bGFnSRhg5SEQcR0OhjNqgKW0ETVUK8d_gvZTCdUtT4HlMa1CxHbBmsw_7lg6eHcBBVB0VtnshJH2ILxpDfGbt3phBXC2UKcLUgIPF5tr78ZTyS3AA9ZYBEzglztlvqH-BUeSbtLHJPOV-IIKrQRg_Djo-Ul5xKyoDcia_g-W-T5Mhpt21KzNsoqaf3hUlybFf6QqRDm_-JE2OciU8F1DQxCdrp6nwiD7PRpxPmWFjWz9eWi268wA9mWfCn3afYl5HgcJmkuz1Wa7T1qF_z5dJy3HInQ&opi=122715837)

These functions are typically called after *X509_verify_cert()* has indicated an error or in a verification callback to determine the nature of an error.

*X509_STORE_CTX_get_error()* returns the error code of **ctx** , see the **ERROR CODES** section for a full description of all error codes.

*X509_STORE_CTX_set_error()* sets the error code of **ctx** to **s** . For example it might be used in a verification callback to set an error based on additional checks.

*X509_STORE_CTX_get_error_depth()* returns the **depth** of the error. This is a non-negative integer representing where in the certificate chain the error occurred. If it is zero it occured in the end entity certificate, one if it is the certificate which signed the end entity certificate and so on.

*X509_STORE_CTX_get_current_cert()* returns the certificate in **ctx** which caused the error or **NULL** if no certificate is relevant.

*X509_STORE_CTX_get1_chain()* returns a complete validate chain if a previous call to *X509_verify_cert()* is successful. If the call to *X509_verify_cert()* is **not** successful the returned chain may be incomplete or invalid. The returned chain persists after the **ctx** structure is freed, when it is no longer needed it should be free up using:

```
sk_X509_pop_free(chain, X509_free);
```

*X509_verify_cert_error_string()* returns a human readable error string for verification error **n** .

## Return Values

*X509_STORE_CTX_get_error()* returns **X509_V_OK** or an error code.

*X509_STORE_CTX_get_error_depth()* returns a non-negative error depth.

*X509_STORE_CTX_get_current_cert()* returns the cerificate which caused the error or **NULL** if no certificate is relevant to the error.

*X509_verify_cert_error_string()* returns a human readable error string for verification error **n** .

## Error Codes

A list of error codes and messages is shown below. Some of the error codes are defined but currently never returned: these are described as "unused".

**X509_V_OK: ok**
: the operation was successful.

**X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT: unable to get issuer certificate**
: the issuer certificate could not be found: this occurs if the issuer certificate of an untrusted certificate cannot be found.

**X509_V_ERR_UNABLE_TO_GET_CRL: unable to get certificate CRL**
: the CRL of a certificate could not be found.

**X509_V_ERR_UNABLE_TO_DECRYPT_CERT_SIGNATURE: unable to decrypt certificate's signature**
: the certificate signature could not be decrypted. This means that the actual signature value could not be determined rather than it not matching the expected value, this is only meaningful for RSA keys.

**X509_V_ERR_UNABLE_TO_DECRYPT_CRL_SIGNATURE: unable to decrypt CRL 's signature**
: the CRL signature could not be decrypted: this means that the actual signature value could not be determined rather than it not matching the expected value. Unused.

**X509_V_ERR_UNABLE_TO_DECODE_ISSUER_PUBLIC_KEY: unable to decode issuer public key**
: the public key in the certificate SubjectPublicKeyInfo could not be read.

**X509_V_ERR_CERT_SIGNATURE_FAILURE: certificate signature failure**
: the signature of the certificate is invalid.

**X509_V_ERR_CRL_SIGNATURE_FAILURE: CRL signature failure**
: the signature of the certificate is invalid.

**X509_V_ERR_CERT_NOT_YET_VALID: certificate is not yet valid**
: the certificate is not yet valid: the notBefore date is after the current time.

**X509_V_ERR_CERT_HAS_EXPIRED: certificate has expired**
: the certificate has expired: that is the notAfter date is before the current time.

**X509_V_ERR_CRL_NOT_YET_VALID: CRL is not yet valid**
: the CRL is not yet valid.

**X509_V_ERR_CRL_HAS_EXPIRED: CRL has expired**
: the CRL has expired.

**X509_V_ERR_ERROR_IN_CERT_NOT_BEFORE_FIELD: format error in certificate's notBefore field**
: the certificate notBefore field contains an invalid time.

**X509_V_ERR_ERROR_IN_CERT_NOT_AFTER_FIELD: format error in certificate's notAfter field**
: the certificate notAfter field contains an invalid time.

**X509_V_ERR_ERROR_IN_CRL_LAST_UPDATE_FIELD: format error in CRL 's lastUpdate field**
: the CRL lastUpdate field contains an invalid time.

**X509_V_ERR_ERROR_IN_CRL_NEXT_UPDATE_FIELD: format error in CRL 's nextUpdate field**
: the CRL nextUpdate field contains an invalid time.

**X509_V_ERR_OUT_OF_MEM: out of memory**
: an error occurred trying to allocate memory. This should never happen.

**X509_V_ERR_DEPTH_ZERO_SELF_SIGNED_CERT: self signed certificate**
: the passed certificate is self signed and the same certificate cannot be found in the list of trusted certificates.

**X509_V_ERR_SELF_SIGNED_CERT_IN_CHAIN: self signed certificate in certificate chain**
: the certificate chain could be built up using the untrusted certificates but the root could not be found locally.

**X509_V_ERR_UNABLE_TO_GET_ISSUER_CERT_LOCALLY: unable to get local issuer certificate**
: the issuer certificate of a locally looked up certificate could not be found. This normally means the list of trusted certificates is not complete.

**X509_V_ERR_UNABLE_TO_VERIFY_LEAF_SIGNATURE: unable to verify the first certificate**
: no signatures could be verified because the chain contains only one certificate and it is not self signed.

**X509_V_ERR_CERT_CHAIN_TOO_LONG: certificate chain too long**
: the certificate chain length is greater than the supplied maximum depth. Unused.

**X509_V_ERR_CERT_REVOKED: certificate revoked**
: the certificate has been revoked.

**X509_V_ERR_INVALID_CA: invalid CA certificate**
: a CA certificate is invalid. Either it is not a CA or its extensions are not consistent with the supplied purpose.

**X509_V_ERR_PATH_LENGTH_EXCEEDED: path length constraint exceeded**
: the basicConstraints pathlength parameter has been exceeded.

**X509_V_ERR_INVALID_PURPOSE: unsupported certificate purpose**
: the supplied certificate cannot be used for the specified purpose.

**X509_V_ERR_CERT_UNTRUSTED: certificate not trusted**
: the root CA is not marked as trusted for the specified purpose.

**X509_V_ERR_CERT_REJECTED: certificate rejected**
: the root CA is marked to reject the specified purpose.

**X509_V_ERR_SUBJECT_ISSUER_MISMATCH: subject issuer mismatch**
: the current candidate issuer certificate was rejected because its subject name did not match the issuer name of the current certificate. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_AKID_SKID_MISMATCH: authority and subject key identifier mismatch**
: the current candidate issuer certificate was rejected because its subject key identifier was present and did not match the authority key identifier current certificate. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_AKID_ISSUER_SERIAL_MISMATCH: authority and issuer serial number mismatch**
: the current candidate issuer certificate was rejected because its issuer name and serial number was present and did not match the authority key identifier of the current certificate. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_KEYUSAGE_NO_CERTSIGN:key usage does not include certificate signing**
: the current candidate issuer certificate was rejected because its keyUsage extension does not permit certificate signing. This is only set if issuer check debugging is enabled it is used for status notification and is **not** in itself an error.

**X509_V_ERR_INVALID_EXTENSION: invalid or inconsistent certificate extension**
: A certificate extension had an invalid value (for example an incorrect encoding) or some value inconsistent with other extensions.

**X509_V_ERR_INVALID_POLICY_EXTENSION: invalid or inconsistent certificate policy extension**
: A certificate policies extension had an invalid value (for example an incorrect encoding) or some value inconsistent with other extensions. This error only occurs if policy processing is enabled.

**X509_V_ERR_NO_EXPLICIT_POLICY: no explicit policy**
: The verification flags were set to require and explicit policy but none was present.

**X509_V_ERR_DIFFERENT_CRL_SCOPE: Different CRL scope**
: The only CRLs that could be found did not match the scope of the certificate.

**X509_V_ERR_UNSUPPORTED_EXTENSION_FEATURE: Unsupported extension feature**
: Some feature of a certificate extension is not supported. Unused.

**X509_V_ERR_PERMITTED_VIOLATION: permitted subtree violation**
: A name constraint violation occured in the permitted subtrees.

**X509_V_ERR_EXCLUDED_VIOLATION: excluded subtree violation**
: A name constraint violation occured in the excluded subtrees.

**X509_V_ERR_SUBTREE_MINMAX: name constraints minimum and maximum not supported**
: A certificate name constraints extension included a minimum or maximum field: this is not supported.

**X509_V_ERR_UNSUPPORTED_CONSTRAINT_TYPE: unsupported name constraint type**
: An unsupported name constraint type was encountered. OpenSSL currently only supports directory name, DNS name, email and URI types.

**X509_V_ERR_UNSUPPORTED_CONSTRAINT_SYNTAX: unsupported or invalid name constraint syntax**
: The format of the name constraint is not recognised: for example an email address format of a form not mentioned in RFC3280 . This could be caused by a garbage extension or some new feature not currently supported.

**X509_V_ERR_CRL_PATH_VALIDATION_ERROR: CRL path validation error**
: An error occured when attempting to verify the CRL path. This error can only happen if extended CRL checking is enabled.

**X509_V_ERR_APPLICATION_VERIFICATION: application verification failure**
: an application specific error. This will never be returned unless explicitly set by an application.

## Notes

The above functions should be used instead of directly referencing the fields in the **X509_VERIFY_CTX** structure.

In versions of OpenSSL before 1.0 the current certificate returned by *X509_STORE_CTX_get_current_cert()* was never **NULL** . Applications should check the return value before printing out any debugging information relating to the current certificate.

If an unrecognised error code is passed to *X509_verify_cert_error_string()* the numerical value of the unknown code is returned in a static buffer. This is not thread safe but will never happen unless an invalid code is passed.

## See Also

**[x509_verify_cert](https://linux.die.net/man/3/x509_verify_cert)** (3)

## History

TBA

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 281:
: You forgot a '=back' before '=head1'