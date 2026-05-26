---
title: xcursorimagecreate(3) - Linux man page
source: "https://linux.die.net/man/3/xcursorimagecreate"
---

# xcursorimagecreate(3) - Linux man page

## Name

XCURSOR - Cursor management library

## Synopsis

```
#include <X11/Xcursor/Xcursor.h>
```

## Description

**Xcursor** is a simple library designed to help locate and load cursors. Cursors can be loaded from files or memory. A library of common cursors exists which map to the standard X cursor names. Cursors can exist in several sizes and the library automatically picks the best size.

## Functional Overview

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMUDE0ZUtldHBRREZlNVZDQVFkVElNVGdRGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAEShhEK9xBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzTXJpWWJKNGMxaFJfVUhQX0ZEVjRrRThzeEozZF9pcXQ3RjNxbnVJckZGQ1drM2xqNFdoc3g5eGFBRlpORFJBZDhrcEx0bXJSdWxvMHZMbTRnaUo5UTYyVlZMbkhpa3d4bE9OZ2sxd1REbllSUnFaaU95MmktZ3Zudy10NmV3aGNYTEU2U050bWthWkpzeE1uRFF3czRhclg4T2VhUERUa1Y0M20tNVZDSm16c2Z6V00wWjVad1htcHBfQWFIVWpLT0lPYUZ3VjkzZjllUTF0X1c3LXotaTd3Mm9fallRajRpaWJGTnA5MElDcWN3VE1mUnhHUHFlMWFpajM0ckdyWTFvYkxuZks5WUFkYWVTblA2SkQzSmVsYWN5UENSZ2NKY2V6UEFZVjI4TjBUWFZyeUF1X1pWZGdIQVk1YVo5aU1kOWxPZ3ZKcFhYSUh3eWtoQlBITHRHcERXdDZaRWZDdFBJcXZZQnl5dVd4RThjaU0wTmVISU90b19JVFluWURTemVHNnFLOEVON2dERUpJZVpIWnA1MllTZUU1eFJZWU9wZDJFb1FIbTZTWGNLYW1sV1dKbElPR1o2X3BFSmF4Wk5oQk55WklhenlGdWd6WFBGSnNfN0tKb0RHSzdqc0k3c2lycGI1bXQtQnZqdHJCR0o3Ym40VXBZVWtYVzlVREVhU01XTmJsUG9hd1Q2eVVRVEdhekxhUkJScEJWdFQyUlVGSGNJV1o4VXh3d0FZUEtWdExVY0FXYTh6TjM2TTRmR3EzVldjamFCeFUtalhiRDJmWVJfSU1kU3VnOEk3UERPM1VCWThuS3FRSEVfV0dmd0hDOVdmYmo3N0pYTGs0QnNROXk4Sm5oRG93ck5SNGJmc2M5TVJZTU0zcUhjRHppdVczR3lYVUhFYjFGUGcxUkNidFcyQ19vdC1LS3Z5aElHZ2RESGllOHY1ZTVtVGlQM0pLUm13eW9rYXBDYTZjWmlEN2paUDlrRWh4Q3Q4WWlDdzdIYWt3Tk02NTc1X1FZNW55T3ZGVV9YWVV1QmdxMjdPMHlYS0JFb2NfWEpEa0U2SDYya09kd1ktSzAwbU52UHhMbzFOZ1pBaUthZlhCU3ByWVpKQ05jN1YxWTdPSENSc2lNNjA0akJqLUdlR2E3U1dhUWo1ZlFIYVRkRXFZQ21OeXVSQkhYRURoelJ0c2RuRlpMMUhmeGJlNjE2TDFCYnRrU2tNOXRXOXZ0bFVCTTZRWlVLcG9GS20tN093MVdVUkRwa21KSFV6YlZhMnN2ZWVfQ2o5ZU9pWWZOdlRnNDQ0dVJURDR1VVo3b3FLRF93SXVQV2pmQmE1LWUzTXphdWxHWml0alNqUW9JVGFyWk9NUzllUDE5WUxKTzlrZWs3N01SaDNwQWhVLUVISER3QksweE0tU0V2N3FjQ1NKdFVLbDNHVGpOSnp4ejdXdDlOdHBHSElVbl9JemJyckppLVlhdHN3dVNOS0E5eWdUZk84akJ5S0hNdHFDU0dtdHdCR0ptUTFSSVd1V0xMM1VUOTN1R0ZoTG5pR29JZlMtWVM1T1Q3OEl4WDRMc25NSzJsWXpCNGJKc1lpZ0VtNEYzd2hCYkZydmptbThqTjMtVnc0NlJfdU1VeS04WkQyMHZiZ1F4dVhwdW80cld1UVk2YWxUQ2V6ejJGUjdERzBDZFBuTmE0dFhmZjZ1US1wSlpVT29faF8yZnNsX3hpLTNLM3hqckIzamJKcXBuY2pieVJ4OTlxaGcxdGRBNUsySUVfWTlkNzFVQjdPVkJNeWRGOC1XeXNWbXBtcWJFZmpxWm8xWENsZ01haUp5RFZHZUo1azZEd3FCQUNfcE1ZdmdYb0lHYVRhMnk5VGp6Ni1BaUtaWDRleDFWbGF1YVVFVTQmc2FpPUFNZmwtWVN6Sm1rX3NvV0dZZFBwRVpVX3JVNVF3VTJJdHJTbVEza0h4QS1YWE9tYmRQVlBnOHJuUDhjR2ZQeDFrYWlZX3pwV1Z4QVRzMW1PZ0g3WWhmTXh6SXJYenFUVnRkbWljR29HcE1WSWh5LTQwenJsVk5YYUpzQS1FUzZYM2hCdlZVUWFtcVV2T19SVWI0SWRlZHlYYmpsYlJ3enhWWkduNDBrc0JnWXNncWl5M0NHaFBHcVUtc2YzcDdBSlRuS0JVRkFmWkNXaFJubEVwZVNsajBnTVQwckhPZDBpeWNwQU5nRkpYdzA3TXV5MHE0elVyZkY3S05URDJYcGtsOThSNjlUcDQzWmNtT0pEYW5Wc3F6OGhzeFZYWi1ENnJ3MEpZZFI0cm5JbFBxSm0tOWs0UktRd1VPTVhzM1UzaFMzNExSRlcxMmlrN0w0UGdHVjNEY0Uxczhla2dVYyZzaWc9Q2cwQXJLSlN6SS15VDNGd0kzbzVFQUUmY2lkPUNBUVMwZ0VBQmF1Z2ZSaHluVzVFUTkxY1JlWGpmTVNkYXpmWVBMLVNmdkdzdXktOXpUOHlrNExFS0VxV1F6YUUtc3VVSnFYQXB2Z182UThsRWpjZF8wRHFoQVRUT0FabnNrX0RDalRNODNNYXdGX2VqTlZJeVR0cUNnaThqd3Q3b2N2TlFSNERLOVdJRUV2cXZWYWpKUUE0YURycmpVMXVROGpwZmpTYUw1V3Q4TDlLYXRmV05lQVE1MWVDSF9tdHZkYW1ELTR5Sjc1aFlSWU5rZXhod2Uzb3lHa01uaDc0UFFlV3I5dEVnTFVVZVF2VUFFX0dvNUZDRHE2SFZzRHhmeVNMdUpiSE5OaExpSGtyM1ZuRl9DNHBRR3ZCQUhjWUFREgAaACABKAAwBDgAGh4KGkNMUDE0ZUtldHBRREZlNVZDQVFkVElNVGdREAU" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square191" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeraRLGsEarOvIe6rodAPzIbOiAie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTqAU_Q0vytKWMRr4jGqZwHAfR1qkctjHvuSAcdPQozq6gx-p8S9wGvxErzOgO9aszJETJhTKRadbdet6Ef9b5QM9LbO1poLTRxIEKrwxZ8WXqLj25XHmBWJynW4n4fdESKKQRv5zD8TgAYwsx9p19mKh-ld2ygTb6QzQw6dLSsdD3CBa3QIlY6EXAT0-AcC8LgB8_91sY-EO8tPZu--LfDhEeFf1Vuqvt7GDZqHryPw65DAboD1-jCIPlJ2H3xoXcTlBsCzPdNzcLYV_0jxUjFjpxdDgfMAweEz7Q0YBYJPGcktezo1yW3Zi1XK8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJXV4eKetpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCK_74eKetpQDFe5VCAQdTIMTgfANAogOCbgT5APYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE&num=1&cid=CAQS0gEABaugfRhynW5EQ91cReXjfMSdazfYPL-SfvGsuy-9zT8yk4LEKEqWQzaE-suUJqXApvg_6Q8lEjcd_0DqhATTOAZnsk_DCjTM83MawF_ejNVIyTtqCgi8jwt7ocvNQR4DK9WIEEvqvVajJQA4aDrrjU1uQ8jpfjSaL5Wt8L9KatfWNeAQ51eCH_mtvdamD-4yJ75hYRYNkexhwe3oyGkMnh74PQeWr9tEgLUUeQvUAE_Go5FCDq6HVsDxfySLuJbHNNhLiHkr3VnF_C4pQGvBAHcYAQ&sig=AOD64_0OuieL5KhwyqczAQB97CoiYiu2Kw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeraRLGsEarOvIe6rodAPzIbOiAie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTqAU_Q0vytKWMRr4jGqZwHAfR1qkctjHvuSAcdPQozq6gx-p8S9wGvxErzOgO9aszJETJhTKRadbdet6Ef9b5QM9LbO1poLTRxIEKrwxZ8WXqLj25XHmBWJynW4n4fdESKKQRv5zD8TgAYwsx9p19mKh-ld2ygTb6QzQw6dLSsdD3CBa3QIlY6EXAT0-AcC8LgB8_91sY-EO8tPZu--LfDhEeFf1Vuqvt7GDZqHryPw65DAboD1-jCIPlJ2H3xoXcTlBsCzPdNzcLYV_0jxUjFjpxdDgfMAweEz7Q0YBYJPGcktezo1yW3Zi1XK8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJXV4eKetpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCK_74eKetpQDFe5VCAQdTIMTgfANAogOCbgT5APYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE&num=1&cid=CAQS0gEABaugfRhynW5EQ91cReXjfMSdazfYPL-SfvGsuy-9zT8yk4LEKEqWQzaE-suUJqXApvg_6Q8lEjcd_0DqhATTOAZnsk_DCjTM83MawF_ejNVIyTtqCgi8jwt7ocvNQR4DK9WIEEvqvVajJQA4aDrrjU1uQ8jpfjSaL5Wt8L9KatfWNeAQ51eCH_mtvdamD-4yJ75hYRYNkexhwe3oyGkMnh74PQeWr9tEgLUUeQvUAE_Go5FCDq6HVsDxfySLuJbHNNhLiHkr3VnF_C4pQGvBAHcYAQ&sig=AOD64_0OuieL5KhwyqczAQB97CoiYiu2Kw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeraRLGsEarOvIe6rodAPzIbOiAie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTqAU_Q0vytKWMRr4jGqZwHAfR1qkctjHvuSAcdPQozq6gx-p8S9wGvxErzOgO9aszJETJhTKRadbdet6Ef9b5QM9LbO1poLTRxIEKrwxZ8WXqLj25XHmBWJynW4n4fdESKKQRv5zD8TgAYwsx9p19mKh-ld2ygTb6QzQw6dLSsdD3CBa3QIlY6EXAT0-AcC8LgB8_91sY-EO8tPZu--LfDhEeFf1Vuqvt7GDZqHryPw65DAboD1-jCIPlJ2H3xoXcTlBsCzPdNzcLYV_0jxUjFjpxdDgfMAweEz7Q0YBYJPGcktezo1yW3Zi1XK8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJXV4eKetpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCK_74eKetpQDFe5VCAQdTIMTgfANAogOCbgT5APYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE&num=1&cid=CAQS0gEABaugfRhynW5EQ91cReXjfMSdazfYPL-SfvGsuy-9zT8yk4LEKEqWQzaE-suUJqXApvg_6Q8lEjcd_0DqhATTOAZnsk_DCjTM83MawF_ejNVIyTtqCgi8jwt7ocvNQR4DK9WIEEvqvVajJQA4aDrrjU1uQ8jpfjSaL5Wt8L9KatfWNeAQ51eCH_mtvdamD-4yJ75hYRYNkexhwe3oyGkMnh74PQeWr9tEgLUUeQvUAE_Go5FCDq6HVsDxfySLuJbHNNhLiHkr3VnF_C4pQGvBAHcYAQ&sig=AOD64_0OuieL5KhwyqczAQB97CoiYiu2Kw&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeraRLGsEarOvIe6rodAPzIbOiAie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTqAU_Q0vytKWMRr4jGqZwHAfR1qkctjHvuSAcdPQozq6gx-p8S9wGvxErzOgO9aszJETJhTKRadbdet6Ef9b5QM9LbO1poLTRxIEKrwxZ8WXqLj25XHmBWJynW4n4fdESKKQRv5zD8TgAYwsx9p19mKh-ld2ygTb6QzQw6dLSsdD3CBa3QIlY6EXAT0-AcC8LgB8_91sY-EO8tPZu--LfDhEeFf1Vuqvt7GDZqHryPw65DAboD1-jCIPlJ2H3xoXcTlBsCzPdNzcLYV_0jxUjFjpxdDgfMAweEz7Q0YBYJPGcktezo1yW3Zi1XK8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJXV4eKetpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCK_74eKetpQDFe5VCAQdTIMTgfANAogOCbgT5APYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE&num=1&cid=CAQS0gEABaugfRhynW5EQ91cReXjfMSdazfYPL-SfvGsuy-9zT8yk4LEKEqWQzaE-suUJqXApvg_6Q8lEjcd_0DqhATTOAZnsk_DCjTM83MawF_ejNVIyTtqCgi8jwt7ocvNQR4DK9WIEEvqvVajJQA4aDrrjU1uQ8jpfjSaL5Wt8L9KatfWNeAQ51eCH_mtvdamD-4yJ75hYRYNkexhwe3oyGkMnh74PQeWr9tEgLUUeQvUAE_Go5FCDq6HVsDxfySLuJbHNNhLiHkr3VnF_C4pQGvBAHcYAQ&sig=AOD64_0OuieL5KhwyqczAQB97CoiYiu2Kw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CeraRLGsEarOvIe6rodAPzIbOiAie4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTqAU_Q0vytKWMRr4jGqZwHAfR1qkctjHvuSAcdPQozq6gx-p8S9wGvxErzOgO9aszJETJhTKRadbdet6Ef9b5QM9LbO1poLTRxIEKrwxZ8WXqLj25XHmBWJynW4n4fdESKKQRv5zD8TgAYwsx9p19mKh-ld2ygTb6QzQw6dLSsdD3CBa3QIlY6EXAT0-AcC8LgB8_91sY-EO8tPZu--LfDhEeFf1Vuqvt7GDZqHryPw65DAboD1-jCIPlJ2H3xoXcTlBsCzPdNzcLYV_0jxUjFjpxdDgfMAweEz7Q0YBYJPGcktezo1yW3Zi1XK8AE8-OL794FiAXt6_uNWKAGLoAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WJXV4eKetpQDsQmVx9MsyMnzR4AKAZgLAcgLAYAMAaoNAkNOyA0B6g0TCK_74eKetpQDFe5VCAQdTIMTgfANAogOCbgT5APYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE&num=1&cid=CAQS0gEABaugfRhynW5EQ91cReXjfMSdazfYPL-SfvGsuy-9zT8yk4LEKEqWQzaE-suUJqXApvg_6Q8lEjcd_0DqhATTOAZnsk_DCjTM83MawF_ejNVIyTtqCgi8jwt7ocvNQR4DK9WIEEvqvVajJQA4aDrrjU1uQ8jpfjSaL5Wt8L9KatfWNeAQ51eCH_mtvdamD-4yJ75hYRYNkexhwe3oyGkMnh74PQeWr9tEgLUUeQvUAE_Go5FCDq6HVsDxfySLuJbHNNhLiHkr3VnF_C4pQGvBAHcYAQ&sig=AOD64_0OuieL5KhwyqczAQB97CoiYiu2Kw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIs_Xh4p62lAMV7lUIBB1MgxOBEAEYASAAEgJVbfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV9jBTcjomA8b-UK9klZ18qd0G1TY8CktBb9ktqsJACzN8ak3Pog11yJf4zLSJmeERCk1z2lV8hm6bPM8FEsjyDOMunnpx5PpI6prUaSYtYoSSMbqgqz8yIBMATCIrHNTXKM8U_26H1x0jeoYZKkzfcGYX8KEH-2Y2Ao-zTkpL2HlNe6dGuFljFijq3t3IK1fR-2TalM7V2dF9OQ9oBOnVUrYUbg1qpyOHDlCaBZBCZhLxCFWLa76502hJWC8774z_RdzyMHv3Tyw22wjPaVDvDhCfrfVnn_o28wHOreFMFdvIl2-RgA3P8ju1QXGcNqeVa5-jcPOJWaFRxvBUjq7_YbqylKZ359HdhVxxO-QFCAvlJMqmxOUncmAzk6GIpC-v9v39XT6R5omU5J1iUM27_G0Uvq2NteKTcOiTSa6x5XzCbcgDfHsJB0WivLQgEqmNzNgPa6dJ8SICulnuoqU0U0lsAwbTeTHjt8gmN8s3vuSA-OLmRx8jfqDmCPMGxPECOhYgPLjxL_W3feSfyeX280P08syp0nYNUn5j6b9DkqN17a8-gmOAMTFXKsCnk9RxNiYxVjw9DvnLcTzyEVslBG5iIVcQ51uMf0dSNuWtLwB4fK4DH1uVEsFuj3tmaAtL_uVPZANcXkBVfbH8JGNR4N18XS7AxLQtjIcbt26mjcnnLW2dJZqRWuNNe2O4GgkqJXZ55QgHbsqWR8gV9BYqYkZqU0_ifibRZ8xOQEbZWY3Vlyhn0qklnxMVbyIJzpaBEE__6QL9GngGUc2gaj9hCGAQuvvCn7h6eKzkwj3CbzQ8QD4X1fUiSkBvBnTvNrQu4QiGbQmq_oN8qMPZCZoMO_TE5sXNRnqZKRLTnRynZcOWCepxm_cwAYwCAJz0EE2pALgbpu0JjmcaRqpcWSXFfyu9uT4UJqdlD-SXzt7cKvHhLG2o9GsO2bYPPsOarqPdPx-W9WtvsKxAJxAET7Q8JaRsTz-q5DDqE-Vxl8TZKCf9CJJlRcxgPjb9tjWfbm6gLieUAygewKUAmmmytOu_zilFjdU8qLhRQNnF-rC7F49t0yBN8sJMGKIa1OfogmkL0Wn2V4BgFl-Rh71xnZoLhnjYCN7ySm24bsRBHvns5Le1v9Tcn6WTasKj7CY8xUL5Yz4T9PEhy8oA1kVSo_Nzbn7y1y7em6Q8azUlgNE00LS22axefVoMrsrFMTBK3zqLrZIau3vUW76UUK5fEnX12ggotzBHqI4jBY-wXzY3F2cDSkcyCaoQk_eY2m4W3BdqOJBrZdtS98pReQd24L0Sb95ldmQSC2x0m-EgXzJmf7urQdqlTbTl2CeKxyQqUueQV39iKwdHJb-kT-vFPelTv-7gCjmlH-evmfr8zlyxf5eNvGd2lJ5hl7HW-nNEZP-W9G5NoX1WZ7ZLjSze_aTtYPNJ-0qE6wwI5dkMuMxcMFWlI2vTdsBRQ6_siH-FUyMg4IB4bIerzNhMVDzdO_y-zcJ1XqgI1V0fqV4Z47QNLgzJKvYVPT_Lt_-EJOxpdbCp-HXYqCfT7upslmNdGZ6N7ziZoJHmY3Ng2gtqUiL0TCpZITEM64_IysXjz5AtafESEZ_BVDp7k5HBPKTErGRYv9rDSyzjGGHe0H0WLIt0j7aF8VqsuhATIxLRNqopB9Fi4YWiX87z6AVgh9yKayyvG6N6VGuVZhlsT9plOQyrZX6AZuHTfySJ9CzDOT_LFas-I8S1F1qkfiQStI1y8U_Oe4Sn06zB6UuVtFGMedv47Ttth86AJyMUhN-SDhMttCkig_8trRufA2gYeLZ7FfAB6tm-97RyaTpw60Y43qNAQ3pIGw94DUIKDRHZS_7-fq1K8J157HJM0jLbYCsIS97azZUCvnqM79oyRXKpPnDWU0AYkYB2jyLoISmU-MffYfakA2Uv07eiMYUffss9VESOSZNpliuRo18AYoT65HGnaced87MoF8qZ-TXduvSajkzNtHLQ45c8lsTJRJTAn454VNQg_rA6GMBThPklG6SsEKTj_TYPxk6s-3sD7e5bLgzn5GkqRK89Q7cCux_suBJxj-OuPhxu6HUvvORiQd-CULMBbLbWBojZ2WJevWk8vPgpNaz6t7hfYRizV7kNn29X-eWHwW43_nl0Y9pSAW15My3kebXPlBl7--0eYEFpNyABdzGuJisXyfLChB0wnxCrtUB67_2wKlVm8gq9pb0qyV1_za6yAfADBmZPOBiJ_9AkUcATjIQ41aG-mExb8E8NdQIu2GwiRk-lcjq3IQ8O4dVwzpqvy-kSAy9VRJUPyL4RlkMcl6I29-4VJ0ObJxtCtKxOol9oUjVHSnbFvzUT5UVe5IQGU0-2BEqIRPV3zb7tgDK7muJa5gf1IrRhkORCZlm80ooCLWotWcrAW0ijSMf-d3a2fn2ESdhYHMwZsl4-aSO6AVi_oWuw0DYFlp9AI&opi=122715837)

Xcursor is built in a couple of layers; at the bottom layer is code which can load cursor images from files. Above that is a layer which locates cursor files based on the library path and theme. At the top is a layer which builds cursors either out of an image loaded from a file or one of the standard X cursors. When using images loaded from files, Xcursor prefers to use the Render extension CreateCursor request if supported by the X server. Where not supported, Xcursor maps the cursor image to a standard X cursor and uses the core CreateCursor request.

**CURSOR FILES**

Xcursor defines a new format for cursors on disk. Each file holds one or more cursor images. Each cursor image is tagged with a nominal size so that the best size can be selected automatically. Multiple cursors of the same nominal size can be loaded together; applications are expected to use them as an animated sequence.

Cursor files are stored as a header containing a table of contents followed by a sequence of chunks. The table of contents indicates the type, subtype and position in the file of each chunk. The file header looks like:
*magic* : CARD32 'Xcur' (0x58, 0x63, 0x75, 0x72) *  
header* : CARD32 bytes in this header *  
version* : CARD32 file version number *  
ntoc* : CARD32 number of toc entries *  
toc* : LISTofTOC table of contents
Each table of contents entry looks like:
*type* : CARD32 entry type *  
subtype* : CARD32 type-specific label - size for images *  
position* : CARD32 absolute byte position of table in file
Each chunk in the file has set of common header fields followed by additional type-specific fields:
*header* : CARD32 bytes in chunk header (including type-specific fields) *  
type* : CARD32 must match type in TOC for this chunk *  
subtype* : CARD32 must match subtype in TOC for this chunk *  
version* : CARD32 version number for this chunk type
There are currently two chunk types defined for cursor files; comments and images. Comments look like:
*header* : 20 Comment headers are 20 bytes *  
type* : 0xfffe0001 Comment type is 0xfffe0001 *  
subtype* : { 1 (COPYRIGHT), 2 (LICENSE), 3 (OTHER) } *  
version* : 1 *  
length* : CARD32 byte length of UTF-8 string *  
string* : LISTofCARD8 UTF-8 string
Images look like:
*header* : 36 Image headers are 36 bytes *  
type* : 0xfffd0002 Image type is 0xfffd0002 *  
subtype* : CARD32 Image subtype is the nominal size *  
version* : 1 *  
width* : CARD32 Must be less than or equal to 0x7fff *  
height* : CARD32 Must be less than or equal to 0x7fff *  
xhot* : CARD32 Must be less than or equal to width *  
yhot* : CARD32 Must be less than or equal to height *  
delay* : CARD32 Delay between animation frames in milliseconds *  
pixels* : LISTofCARD32 Packed ARGB format pixels

**THEMES**

Xcursor (mostly) follows the freedesktop.org spec for theming icons. The default search path it uses is ~/.icons, /usr/share/icons, /usr/share/pixmaps. Within each of these directories, it searches for a directory using the theme name. Within the theme directory, it looks for cursor files in the 'cursors' subdirectory. It uses the first cursor file found along the path.

If necessary, Xcursor also looks for a "index.theme" file in each theme directory to find inherited themes and searches along the path for those themes as well.

If no theme is set, or if no cursor is found for the specified theme, Xcursor checks the "default" theme.

## Datatypes

**XcursorImage**

: 
  holds a single cursor image in memory. Each pixel in the cursor is a 32-bit value containing ARGB with A in the high byte.
  
  ```
  typedef struct _XcursorImage {
      XcursorDim  size;         /∗ nominal size for matching */
      XcursorDim  width;        /∗ actual width */
      XcursorDim  height;       /∗ actual height */
      XcursorDim  xhot;         /∗ hot spot x (must be inside image) */
      XcursorDim  yhot;       /∗ hot spot y (must be inside image) */
      XcursorPixel    *pixels;    /∗ pointer to pixels */
  } XcursorImage;
  ```

**XcursorImages**
: 
  holds multiple XcursorImage structures. They're all freed when the XcursorImages is freed.
  
  ```
  typedef struct _XcursorImages {
      int             nimage;        /∗ number of images */
      XcursorImage    **images;   /∗ array of XcursorImage pointers */
  } XcursorImages;
  ```

**XcursorCursors**
: 
  Holds multiple Cursor objects. They're all freed when the XcursorCursors is freed. These are reference counted so that multiple XcursorAnimate structures can use the same XcursorCursors.
  
  ```
  typedef struct _XcursorCursors {
      Display     *dpy;     /∗ Display holding cursors */
      int        ref;  /∗ reference count */
      int        ncursor;   /∗ number of cursors */
      Cursor     *cursors;  /∗ array of cursors */
  } XcursorCursors;
  ```

**XcursorAnimate**
: 
  References a set of cursors and a sequence within that set. Multiple XcursorAnimate structures may reference the same XcursorCursors; each holds a reference which is removed when the XcursorAnimate is freed.
  
  ```
  typedef struct _XcursorAnimate {
      XcursorCursors   *cursors;  /∗ list of cursors to use */
      int          sequence;  /∗ which cursor is next */
  } XcursorAnimate;
  ```

**XcursorFile**
: 
  Xcursor provides an abstract API for accessing the file data. Xcursor provides a stdio implementation of this abstract API; applications are free to create additional implementations. These functions parallel the stdio functions in return value and expected argument values; the read and write functions flip the arguments around to match the POSIX versions.
  
  ```
  typedef struct _XcursorFile {
      void   *closure;
      int    (*read)  (XcursorFile *file, unsigned char *buf, int len);
      int    (*write) (XcursorFile *file, unsigned char *buf, int len);
      int    (*seek)  (XcursorFile *file, long offset, int whence);
  };
  ```

## Functions

**Object Management**

XcursorImage *XcursorImageCreate (int width, int height)
void XcursorImageDestroy (XcursorImage *image)
: Allocate and free images. On allocation, the hotspot and the pixels are left uninitialized. The size is set to the maximum of width and height.

XcursorImages *XcursorImagesCreate (int size)
void XcursorImagesDestroy (XcursorImages *images)
: Allocate and free arrays to hold multiple cursor images. On allocation, nimage is set to zero.

XcursorCursors *XcursorCursorsCreate (Display *dpy, int size)
void XcursorCursorsDestroy (XcursorCursors *cursors)
: Allocate and free arrays to hold multiple cursors. On allocation, ncursor is set to zero, ref is set to one.

**Reading and writing images.**

XcursorImage *XcursorXcFileLoadImage (XcursorFile *file, int size)
XcursorImages *XcursorXcFileLoadImages (XcursorFile *file, int size)
XcursorImages *XcursorXcFileLoadAllImages (XcursorFile *file)
XcursorBool XcursorXcFileLoad (XcursorFile *file, XcursorComments **commentsp, XcursorImages **imagesp)
XcursorBool XcursorXcFileSave (XcursorFile *file, const XcursorComments *comments, const XcursorImages *images)
: These read and write cursors from an XcursorFile handle. After reading, the file pointer will be left at some random place in the file.

XcursorImage *XcursorFileLoadImage (FILE *file, int size)
XcursorImages *XcursorFileLoadImages (FILE *file, int size)
XcursorImages *XcursorFileLoadAllImages (FILE *file)
XcursorBool XcursorFileLoad (FILE *file, XcursorComments **commentsp, XcursorImages **imagesp)
XcursorBool XcursorFileSaveImages (FILE *file, const XcursorImages *images)
XcursorBool XcursorFileSave (FILE * file, const XcursorComments *comments, const XcursorImages *images)
: These read and write cursors from a stdio FILE handle. Writing flushes before returning so that any errors should be detected.

XcursorImage *XcursorFilenameLoadImage (const char *filename, int size)
XcursorImages *XcursorFilenameLoadImages (const char *filename, int size)
XcursorImages *XcursorFilenameLoadAllImages (FILE *file)
XcursorBool XcursorFilenameLoad (const char *file, XcursorComments **commentsp, XcursorImages **imagesp)
XcursorBool XcursorFilenameSaveImages (const char *filename, const XcursorImages *images)
XcursorBool XcursorFilenameSave (const char *file, const XcursorComments *comments, const XcursorImages *images)
: These parallel the stdio FILE interfaces above, but take filenames.

**Reading library images**

XcursorImage *XcursorLibraryLoadImage (const char *name, const char *theme, int size)
XcursorImages *XcursorLibraryLoadImages (const char *name, const char *theme, int size)
: These search the library path, loading the first file found. If 'theme' is not NULL, these functions first try appending -theme to name and then name alone.

**Cursor APIs**

Cursor XcursorFilenameLoadCursor (Display *dpy, const char *file)
XcursorCursors *XcursorFilenameLoadCursors (Display *dpy, const char *file)
: These load cursors from the specified file.

Cursor XcursorLibraryLoadCursor (Display *dpy, const char *name)
XcursorCursors *XcursorLibraryLoadCursors (Display *dpy, const char *name)
: These load cursors using the specified library name. The theme comes from the display.

**X Cursor Name APIs**

XcursorImage *XcursorShapeLoadImage (unsigned int shape, const char *theme, int size)
XcursorImages *XcursorShapeLoadImages (unsigned int shape, const char *theme, int size)
: These map 'shape' to a library name using the standard X cursor names and then load the images.

Cursor XcursorShapeLoadCursor (Display *dpy, unsigned int shape)
XcursorCursors *XcursorShapeLoadCursors (Display *dpy, unsigned int shape)
: These map 'shape' to a library name and then load the cursors.

**Display Information APIs**

XcursorBool XcursorSupportsARGB (Display *dpy)
: Returns whether the display supports ARGB cursors or whether cursors will be mapped to a core X cursor.

XcursorBool XcursorSetDefaultSize (Display *dpy, int size)
: Sets the default size for cursors on the specified display. When loading cursors, those whose nominal size is closest to this size will be preferred.

int XcursorGetDefaultSize (Display *dpy)
: Gets the default cursor size.

XcursorBool XcursorSetTheme (Display *dpy, const char *theme)
: Sets the current theme name.

char *XcursorGetTheme (Display *dpy)
: Gets the current theme name.

## Environment Variables

**XCURSOR_PATH**

This variable sets the list of paths to look for cursors in. Directories in this path are separated by colons (:).

## Restrictions

**Xcursor** will probably change radically in the future; weak attempts will be made to retain some level of source-file compatibility.

## Author

Keith Packard