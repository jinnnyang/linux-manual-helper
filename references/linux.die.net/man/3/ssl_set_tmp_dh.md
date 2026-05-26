---
title: ssl_set_tmp_dh(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_set_tmp_dh"
---

# ssl_set_tmp_dh(3) - Linux man page

## Name

SSL_CTX_set_tmp_dh_callback, SSL_CTX_set_tmp_dh, SSL_set_tmp_dh_callback, SSL_set_tmp_dh - handle DH keys for ephemeral key exchange

## Synopsis

```
#include <openssl/ssl.h>

void SSL_CTX_set_tmp_dh_callback(SSL_CTX *ctx,
           DH *(*tmp_dh_callback)(SSL *ssl, int is_export, int keylength));
long SSL_CTX_set_tmp_dh(SSL_CTX *ctx, DH *dh);

void SSL_set_tmp_dh_callback(SSL_CTX *ctx,
           DH *(*tmp_dh_callback)(SSL *ssl, int is_export, int keylength));
long SSL_set_tmp_dh(SSL *ssl, DH *dh)

DH *(*tmp_dh_callback)(SSL *ssl, int is_export, int keylength));
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLTEkwZUNtdHBRREZRUTVSQWdkOUxFSU53GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES4xAK1BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzbmxqZ1lSejBQSVcyM1RwRFJwY0JmUEVlRW9yMm0tYmtHTFZ2V3gxWEppVXFPLXl6d051ZWlOcldtb0Rod1l3VW5PZlJYTWFYR1p2RlRXVkdwdi05UWlkM01RZXdhbmh5WmoxODNXNE95V3RROGczbWE5RlN1c3R5TGpYdDkxakZfTEhrbk5ybFF5ZjkzM29iMnpOemJic1BQRFpra0VDbndXLVBUX1Z1YWNQcHE5QWRIektxQnJGYVFlYjRpbmtMQkdHbFZKY1RyRDY1V0Y3dGR2Wk9jLXZfRUFURnhWckNBZ24xaVB1MEtxTlU5ZlB5NURKTlA1OUZ1dWRSRkpDbjNXczAtZDR1WUstTGZMWHFWcnBGSDhDSkw4V2I1dmJ2UUcyaVBGaXRUUjE0V0Itc0xpLUhxRkRIRFN2WXdVUy01TUQxWUlNdHJWc1N1N0pqOGpoNlFYOVctM2Nsa2tUWXBOWGJTTHFMOGpiRjd1OXliWlR2TDdMdW9SOXhYNlVDVHlWSnA2dXRCdTJxQ1V6SFg1dFRPT0dXNG9GaTFXUUNodU1FUFNLS0dRVlFOXzB4bFppaWhBRXBuNktPc0hyZmNCUm5fTHZQWF9yMi1tdE9veEFHNlFhTDhpTm5FMkt6azBEbFJoR1g0bmFNRlNSMHotYkFGdjZJVXkzX0tnZmsyelJpN1NlTE5EWU1CdlZ1SGcwZmpaYzNrbHFhRHhVcUdmOXlvRDJ2ZmNwYW9meEdDN3A0Szlid1JUdmRSOXE3bzFndG5DV00zODRod0lsT25xYTI3T3RQUWNzMmNLaE5XcEhCWFI4eGl2dUtaUlh1VmxXbmV4VVVJZEpONUFYcWh3RTN5cWtVRmlGRExFSjV6VGR5akl0UURGdXJTcGlzMXNwR1l6bG5KVnluaDNOOExoTEJ6MjJ6TEpDZmdLazdwaExJSEV3eVFIa1RkMDhyTG4xY2N3aUlnSWs4dFpueVlmUmx0VEdobDU4UEYzaEVYOFJwNzJWdFNleWRfT3FaeFlEUC1VTzc3dFUzdG9WR1dYNDZCTTVDT21xVTQ4TEVybzZaUjdLTXZsdDhIaEtpMWZrc0hhUy1MWVoyWEJ4MElsdldHckNXN20yTUpFYktaem8yQlZOaGVyem5ZYTg5ZTN6dnZ1a211RVpESG5Bdm9xTVlCcmtxYU5ScWxCZHd0T3FhMzBSWmF5UXNPVEtZSVMtcVJrSWVMdHU1RU5YTlVmTHQ0YkVoRDN0dDN4ZTFaaW0tRTNtcldNZmFaa3ZncmYxcnVQdF8wVVg1TFRGa0pzSlFLNURTMDBOVjBuWEpESTFha2VjZnVYNTRUa0U0eGV0ZTR1cW5SSUtxamIyQTlCWFhtS3JTaW1uOXdVSzdqdlpwUlRja3NYUl9zQ3BMUkppNW0tcnBiSjBOTEVTUVFVbnhMOE5DSVRTS3Y1ZVB4WmJHSDgwXzJpdzdCVHhCUW9KT21jSXBLeTFYQkJqWi03Tm5rcWZ4XzB2WEkyTldIcU9sMUZFMmZJc0VQUndxNDRRZl95Z3pSS3haMGpGZVhHRWpMVllvR2pFWl93Z2ljMEdrQmF0Wm9nOE1FejRQQTRrY180Wjh3aXBzZFZIaVU4YUR0WUJaeEw4TmNrX3RocHd6bk93THZFYkU1WjBjY3dRR2VNbjg2Rlp6amxEa1dIOTVfUDBKSWgyakFXRXBIa0JYXzJoclhQN201eVRLSFQzUVpaRVJpQ244QVREQTRtMEZRbW9FbjdhRlVtblQ0SE9WamREY3B6X2ExaUlMS294ZlcxWXZ2aUJISUZucnVrbGhmbGZETnEwQmtSZ19uZWk1R09raVhRQ05CJnNhaT1BTWZsLVlURXJoU2FXM0ZKQU1FV3NiU0lXaEViVG9BTnpYZmVOajVfcThaYnota2tYdGRHbjlCdVlZZzVEYndldTZPUlpWdjl0VG4yN3EyZ0lQUjBoNVY4cjZsQ3cxRjRtMktRS2VlanM1VU14MVRXZWlid0xLV28tTlFPcWhUMHVyQ1VfTXZjbzk3NFByUmlWRTk4Vm9XblVVcjBYZDZxSHN3ZmpsamRVZmJfVkg1eDhoZUFDVGRXUnBvVGppOGI4NjQydEt5NXEzcV8xd3drcVdQNHdFWENaUUthY3htdlE0NXo0TngzUWdFM0FIRVlLSy1RemN1cU5IQ3ZfSzBjenVrRXl3cGZwWHlRM2EyUFBfRGdfWEhhVzdRMHRlandCaWRyTlE4ckxnTzJJbUtiWTd1NU9hRnF0N3lzMWJwRkRoemE5eUs2bnBLdndkYnBWUUxmcV8ySFA5NlVnY00mc2lnPUNnMEFyS0pTekd3LWx5TExxbzA4RUFFJmNpZD1DQVFTMGdFQUJhdWdmUWZEM0tNUTZ5eElyYXBZY24tdzJ5Z1Y4VXhTWTVyLXkzdnREZDktcVktV1otOEtSSmJQdFNWelpQVGhIS2JST3k1bGRGMHU3Q2VDMHFfTmRmeFp5ME9JOXZITURLSWVvU1IwYlFnY0kyQXREYTRiS2p2dmpKb2EzbUpyVDJ4VUlBalAzQmU0VFhrYWsxRmVfUWUzZ0MyT0tVSGRNX3pyX1VJRmh0em9tdXhBc3RsNjgtRzVvUmhYVUJRSERaWTNrdFNvWWhqWjUxSE8tWVIybkhaeFFVUTliclZaNWZfRWJRQ1djbENBTkNnRmNDWm0zNERZR2E5eHlEWmxHUjZ6UXRmTjctRlpJLWlsd1FqRVY3d1lBURIAGgAgASgAMAQ4ABoeChpDS0xJMGVDbXRwUURGUVE1UkFnZDlMRUlOdxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CecxZi3MEauLWIoTykPIP9OOiuAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4AFP0DoNGGM-8oovvEIRQZLLfY82rWHZjwd81t82250Mp36AYC4DcdIclMO6MDpe0i5MDalt_skvgN-rWfO3Hll7mEmJ1eFZ48L0858bFfQ3vFuPm9TjOyTRIddVnylywps-XyNxTbYHdPfpqE3B__5ZPu8PboCw_YRpn7l0Hx1SmD6OnlaH1z_kQM9geoJrs_FJRBuYOiasSW0TARwf4FzmZev_Acmu9h-59aQwJ-ceckJoeECcLhQvYqU6FuJHsKVU5EhxNEn_NftGEaOxtzAVwRFHeUXmuF8ma6ZQ0yGzZMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIqQ0eCmtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPTP0eCmtpQDFQQ5RAgd9LEIN_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE&num=1&cid=CAQS0gEABaugfQfD3KMQ6yxIrapYcn-w2ygV8UxSY5r-y3vtDd9-qY-WZ-8KRJbPtSVzZPThHKbROy5ldF0u7CeC0q_NdfxZy0OI9vHMDKIeoSR0bQgcI2AtDa4bKjvvjJoa3mJrT2xUIAjP3Be4TXkak1Fe_Qe3gC2OKUHdM_zr_UIFhtzomuxAstl68-G5oRhXUBQHDZY3ktSoYhjZ51HO-YR2nHZxQUQ9brVZ5f_EbQCWclCANCgFcCZm34DYGa9xyDZlGR6zQtfN7-FZI-ilwQjEV7wYAQ&sig=AOD64_0sMgysYK-kEEneZe8mdXwOUARvuw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE)[一键部署,开箱即  
用,玩转OpenClaw](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CecxZi3MEauLWIoTykPIP9OOiuAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4AFP0DoNGGM-8oovvEIRQZLLfY82rWHZjwd81t82250Mp36AYC4DcdIclMO6MDpe0i5MDalt_skvgN-rWfO3Hll7mEmJ1eFZ48L0858bFfQ3vFuPm9TjOyTRIddVnylywps-XyNxTbYHdPfpqE3B__5ZPu8PboCw_YRpn7l0Hx1SmD6OnlaH1z_kQM9geoJrs_FJRBuYOiasSW0TARwf4FzmZev_Acmu9h-59aQwJ-ceckJoeECcLhQvYqU6FuJHsKVU5EhxNEn_NftGEaOxtzAVwRFHeUXmuF8ma6ZQ0yGzZMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIqQ0eCmtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPTP0eCmtpQDFQQ5RAgd9LEIN_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE&num=1&cid=CAQS0gEABaugfQfD3KMQ6yxIrapYcn-w2ygV8UxSY5r-y3vtDd9-qY-WZ-8KRJbPtSVzZPThHKbROy5ldF0u7CeC0q_NdfxZy0OI9vHMDKIeoSR0bQgcI2AtDa4bKjvvjJoa3mJrT2xUIAjP3Be4TXkak1Fe_Qe3gC2OKUHdM_zr_UIFhtzomuxAstl68-G5oRhXUBQHDZY3ktSoYhjZ51HO-YR2nHZxQUQ9brVZ5f_EbQCWclCANCgFcCZm34DYGa9xyDZlGR6zQtfN7-FZI-ilwQjEV7wYAQ&sig=AOD64_0sMgysYK-kEEneZe8mdXwOUARvuw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CecxZi3MEauLWIoTykPIP9OOiuAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4AFP0DoNGGM-8oovvEIRQZLLfY82rWHZjwd81t82250Mp36AYC4DcdIclMO6MDpe0i5MDalt_skvgN-rWfO3Hll7mEmJ1eFZ48L0858bFfQ3vFuPm9TjOyTRIddVnylywps-XyNxTbYHdPfpqE3B__5ZPu8PboCw_YRpn7l0Hx1SmD6OnlaH1z_kQM9geoJrs_FJRBuYOiasSW0TARwf4FzmZev_Acmu9h-59aQwJ-ceckJoeECcLhQvYqU6FuJHsKVU5EhxNEn_NftGEaOxtzAVwRFHeUXmuF8ma6ZQ0yGzZMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIqQ0eCmtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPTP0eCmtpQDFQQ5RAgd9LEIN_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE&num=1&cid=CAQS0gEABaugfQfD3KMQ6yxIrapYcn-w2ygV8UxSY5r-y3vtDd9-qY-WZ-8KRJbPtSVzZPThHKbROy5ldF0u7CeC0q_NdfxZy0OI9vHMDKIeoSR0bQgcI2AtDa4bKjvvjJoa3mJrT2xUIAjP3Be4TXkak1Fe_Qe3gC2OKUHdM_zr_UIFhtzomuxAstl68-G5oRhXUBQHDZY3ktSoYhjZ51HO-YR2nHZxQUQ9brVZ5f_EbQCWclCANCgFcCZm34DYGa9xyDZlGR6zQtfN7-FZI-ilwQjEV7wYAQ&sig=AOD64_0sMgysYK-kEEneZe8mdXwOUARvuw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CecxZi3MEauLWIoTykPIP9OOiuAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4AFP0DoNGGM-8oovvEIRQZLLfY82rWHZjwd81t82250Mp36AYC4DcdIclMO6MDpe0i5MDalt_skvgN-rWfO3Hll7mEmJ1eFZ48L0858bFfQ3vFuPm9TjOyTRIddVnylywps-XyNxTbYHdPfpqE3B__5ZPu8PboCw_YRpn7l0Hx1SmD6OnlaH1z_kQM9geoJrs_FJRBuYOiasSW0TARwf4FzmZev_Acmu9h-59aQwJ-ceckJoeECcLhQvYqU6FuJHsKVU5EhxNEn_NftGEaOxtzAVwRFHeUXmuF8ma6ZQ0yGzZMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIqQ0eCmtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPTP0eCmtpQDFQQ5RAgd9LEIN_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE&num=1&cid=CAQS0gEABaugfQfD3KMQ6yxIrapYcn-w2ygV8UxSY5r-y3vtDd9-qY-WZ-8KRJbPtSVzZPThHKbROy5ldF0u7CeC0q_NdfxZy0OI9vHMDKIeoSR0bQgcI2AtDa4bKjvvjJoa3mJrT2xUIAjP3Be4TXkak1Fe_Qe3gC2OKUHdM_zr_UIFhtzomuxAstl68-G5oRhXUBQHDZY3ktSoYhjZ51HO-YR2nHZxQUQ9brVZ5f_EbQCWclCANCgFcCZm34DYGa9xyDZlGR6zQtfN7-FZI-ilwQjEV7wYAQ&sig=AOD64_0sMgysYK-kEEneZe8mdXwOUARvuw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CecxZi3MEauLWIoTykPIP9OOiuAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4AFP0DoNGGM-8oovvEIRQZLLfY82rWHZjwd81t82250Mp36AYC4DcdIclMO6MDpe0i5MDalt_skvgN-rWfO3Hll7mEmJ1eFZ48L0858bFfQ3vFuPm9TjOyTRIddVnylywps-XyNxTbYHdPfpqE3B__5ZPu8PboCw_YRpn7l0Hx1SmD6OnlaH1z_kQM9geoJrs_FJRBuYOiasSW0TARwf4FzmZev_Acmu9h-59aQwJ-ceckJoeECcLhQvYqU6FuJHsKVU5EhxNEn_NftGEaOxtzAVwRFHeUXmuF8ma6ZQ0yGzZMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIqQ0eCmtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPTP0eCmtpQDFQQ5RAgd9LEIN_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE&num=1&cid=CAQS0gEABaugfQfD3KMQ6yxIrapYcn-w2ygV8UxSY5r-y3vtDd9-qY-WZ-8KRJbPtSVzZPThHKbROy5ldF0u7CeC0q_NdfxZy0OI9vHMDKIeoSR0bQgcI2AtDa4bKjvvjJoa3mJrT2xUIAjP3Be4TXkak1Fe_Qe3gC2OKUHdM_zr_UIFhtzomuxAstl68-G5oRhXUBQHDZY3ktSoYhjZ51HO-YR2nHZxQUQ9brVZ5f_EbQCWclCANCgFcCZm34DYGa9xyDZlGR6zQtfN7-FZI-ilwQjEV7wYAQ&sig=AOD64_0sMgysYK-kEEneZe8mdXwOUARvuw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CecxZi3MEauLWIoTykPIP9OOiuAOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE4AFP0DoNGGM-8oovvEIRQZLLfY82rWHZjwd81t82250Mp36AYC4DcdIclMO6MDpe0i5MDalt_skvgN-rWfO3Hll7mEmJ1eFZ48L0858bFfQ3vFuPm9TjOyTRIddVnylywps-XyNxTbYHdPfpqE3B__5ZPu8PboCw_YRpn7l0Hx1SmD6OnlaH1z_kQM9geoJrs_FJRBuYOiasSW0TARwf4FzmZev_Acmu9h-59aQwJ-ceckJoeECcLhQvYqU6FuJHsKVU5EhxNEn_NftGEaOxtzAVwRFHeUXmuF8ma6ZQ0yGzZMAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIqQ0eCmtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCPTP0eCmtpQDFQQ5RAgd9LEIN_ANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE&num=1&cid=CAQS0gEABaugfQfD3KMQ6yxIrapYcn-w2ygV8UxSY5r-y3vtDd9-qY-WZ-8KRJbPtSVzZPThHKbROy5ldF0u7CeC0q_NdfxZy0OI9vHMDKIeoSR0bQgcI2AtDa4bKjvvjJoa3mJrT2xUIAjP3Be4TXkak1Fe_Qe3gC2OKUHdM_zr_UIFhtzomuxAstl68-G5oRhXUBQHDZY3ktSoYhjZ51HO-YR2nHZxQUQ9brVZ5f_EbQCWclCANCgFcCZm34DYGa9xyDZlGR6zQtfN7-FZI-ilwQjEV7wYAQ&sig=AOD64_0sMgysYK-kEEneZe8mdXwOUARvuw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIosjR4Ka2lAMVBDlECB30sQg3EAEYASAAEgKGEPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUKMlBLQ1uofg344YlIijPgXFP1MfT7pDRSwQL-EYhCshawxi3GNmcypEgsSvKGzHhaJ6yOsih3XXnARM-GCR6r42qEeBMfVWHv2MiTpawDHtlwiJ49aPMbv9ksLBOuTNuQU1D4mNS1e66H2VbLexd-f316znzaeZ6j-S2wBz0sA-w0WHJ9cN7rdFLk6pqgGFgSASwU7i0aD4LdaAzW5LHDSbbnWgGuWy9nABr9YowlV-QTwYo6Ur2OZlK0PGzZZN8LwxaFBsK1kuXe6r99eYxGTOJghDOlPH8jmMVN_r9nAsj5HRhyLbwVxEXzZjj5Mh56nRGvTahpWeUSYJS8Sgj0b6b-bWib-7mYz6ytOd9GlZdXI0xk3ZDw6Xk5vN6qLITYKMSGDrlqlX2Kq9gbOgWSbgSz_LStLCeHPygugX-mHAzXhV53IVACh6uaWVEEb7ETcxgy8AkHZlfdwBjqipLvlANIW4ALxvMhOkOuD09My4QKMWhi-y23lUxRn0SCewbv-QkJ5jMLD4F9y4y0X_XUXd2iRE_iCF7fna9VKrbP0qycJzNVGpGjMSLZ6sbvU-6ohyMRwq3FmVb2wMhoF4PC5cLa6zEVD1jDB1bSCWWgSR3NBhVZSOuDpEt-mUwee_lOhwN1pnZJLfViQRvYrPZ4k9h6zfkbJKxYaMJ9kZWKMDTlluu640l9vaqobR9F6MRojJhnTsOaSKZ8aMjeOPmzs8fYI3Yaffahc-nw09Al02Uo4--vKJthuw63_grVU5g_ORFUSib-GiOpq-TsS2D7H9KAwxRqUYZQXoUo3nqqs1pEngn5NpMn4HrqyrqQy66pU-stRgTIRcfK9SiBZ2NalapSTVfNhszFBcHPe1tvmJsbE74OpFV7-hzDIGEZX_P3NNyK8zqZi17AUiHYHl6diTtwabo7BzHVIW1Jm9BUavnbl1Llo0gyThkr9nHULdZpMfKpo6tofyIUtineG8iAIW5oUkhG-OGh7qahu44NoO2C1MpmscRtS_36g7_kASgNUyY3Aiy96D5uj7wKsG4mIoT6suYV8lkII7XQupHqql2a7AjaK7uQVpw5fRnuN3Emc343koxfcfWY1rlmpoz6y6sp1P7ymExfGcRcHOfN1xEIi1Zkn-B6ecY7TOAYRgS0bCL_Mm9jere73OkCuDU41Z9zrl95ZL97B1ASA4jN10ixUeMlxQDe9yQnAxO-glTGaKSNOspm_1rSCFxb5ODRc403XjYXkdyh7lGolPgGy-DG1noRvy1DngRbhmJn_0HewFJF-DP6ycZqDjZulrU2JQq_KrZZ5DXsXfC_RxftaswhGfg3D3XaME0upBd0inupOvejo3QBbZl-OhlPNd1g5SoaG_r2xboyBzB_9ry4TFoOQuFmCkyHzoWa_aCL7cdDvwmRxywB7882fHLDOF-psnDaVVC6rs-gsp8YCjooMbKmW4sLACCoxRx4K-o909df3WoOVrguUTdrnHnLxdrbRO_bUTkwgpWRCMt1ep_NBWyFAghL8h7PrpS9deiJv8zosNz4RYQWKnXSEZOKbHiwqcbHNsSEh2WgqXBPaxDlJS92H2OVGVlRDHlx45eVoW-lgRZrNMnIiG2_aeTlkHllqhLX8TDnwbOfm7nmfJcQVR5pI6C1dGkB_K0lS11rrEl2RfwZNEOcAdxSTIVq83MmF7dS5v6HaO9vDZ6gdEoiK5mjNpRxTGsoU6Akg2e5fQpHA7T6JHGNNXwhukHapgAEfvxVnzb0IgMObQnn9ufLNJ5j0pjIREGsi6ESOtCSkDqqRsjQAKxXrKV-lzH79Khc0oaw839PDp7klhI9q8T3CHC71alTU53rlOoCiuUzVjMB0kxb7VuwOkygBctGpwoiIPE_K0l0R19C61wZcmf1F9NJnXRUFwEjYoquV2iBlmjpK-dZwLDa62s6rbQAY9KcaxCXtoZTQNt-KACXQsutMSKTs5cK5igmMvtBD-XtLXvRlNe7N34HhSM88YcwW3BK8hiVnUIJZVowyCevVEd6g8ngA1HVxpUr501wjsx60JF3Hj2tI2jtkjldY49lOf2ot2QbAfJLhyNlfeXKMYdGF3YJjQXnSosU8-H-miKSCyGTkdaLMJgUU8aie8WlOCGRrEIgDvqFcxm4-50nChKY07NniZXsXd6WinR-gS7OZq39wLz3pjBR7bSau2zrEv54gWQIGbUV7X06YEiOUaW07G0OFRnoTZ3FJ_nvKPwUvaYbeHZvVLerBIB5p5_AMGewQU-nSEPufHR5C0ylKvD4rK-YE1dAxh7l--tbgclNnMC3W9XvGw97xXh9pCXt5X1IxVmYxpCmpjSoDTNbqlghsUzp4Tilb69mv_WVQ2e4aCuaTgv0V4Ob24xibKotlS0BrKE2dGkUSW_iWtACTn_XYigxQQ&opi=122715837)

*SSL_CTX_set_tmp_dh_callback()* sets the callback function for **ctx** to be used when a DH parameters are required to **tmp_dh_callback** . The callback is inherited by all **ssl** objects created from **ctx** .

*SSL_CTX_set_tmp_dh()* sets DH parameters to be used to be **dh** . The key is inherited by all **ssl** objects created from **ctx** .

*SSL_set_tmp_dh_callback()* sets the callback only for **ssl** .

*SSL_set_tmp_dh()* sets the parameters only for **ssl** .

These functions apply to SSL/TLS servers only.

## Notes

When using a cipher with RSA authentication, an ephemeral DH key exchange can take place. Ciphers with DSA keys always use ephemeral DH keys as well. In these cases, the session data are negotiated using the ephemeral/temporary DH key and the key supplied and certified by the certificate chain is only used for signing. Anonymous ciphers (without a permanent server key) also use ephemeral DH keys.

Using ephemeral DH key exchange yields forward secrecy, as the connection can only be decrypted, when the DH key is known. By generating a temporary DH key inside the server application that is lost when the application is left, it becomes impossible for an attacker to decrypt past sessions, even if he gets hold of the normal (certified) key, as this key was only used for signing.

In order to perform a DH key exchange the server must use a DH group ( DH parameters) and generate a DH key. The server will always generate a new DH key during the negotiation, when the DH parameters are supplied via callback and/or when the SSL_OP_SINGLE_DH_USE option of **[ssl_ctx_set_options](https://linux.die.net/man/3/ssl_ctx_set_options)** (3) is set. It will immediately create a DH key, when DH parameters are supplied via *SSL_CTX_set_tmp_dh()* and SSL_OP_SINGLE_DH_USE is not set. In this case, it may happen that a key is generated on initialization without later being needed, while on the other hand the computer time during the negotiation is being saved.

If "strong" primes were used to generate the DH parameters, it is not strictly necessary to generate a new key for each handshake but it does improve forward secrecy. If it is not assured, that "strong" primes were used (see especially the section about DSA parameters below), SSL_OP_SINGLE_DH_USE must be used in order to prevent small subgroup attacks. Always using SSL_OP_SINGLE_DH_USE has an impact on the computer time needed during negotiation, but it is not very large, so application authors/users should consider to always enable this option.

As generating DH parameters is extremely time consuming, an application should not generate the parameters on the fly but supply the parameters. DH parameters can be reused, as the actual key is newly generated during the negotiation. The risk in reusing DH parameters is that an attacker may specialize on a very often used DH group. Applications should therefore generate their own DH parameters during the installation process using the openssl **[dhparam](https://linux.die.net/man/1/dhparam)** (1) application. In order to reduce the computer time needed for this generation, it is possible to use DSA parameters instead (see **[dhparam](https://linux.die.net/man/1/dhparam)** (1)), but in this case SSL_OP_SINGLE_DH_USE is mandatory.

Application authors may compile in DH parameters. Files dh512.pem, dh1024.pem, dh2048.pem, and dh4096 in the 'apps' directory of current version of the OpenSSL distribution contain the ' SKIP ' DH parameters, which use safe primes and were generated verifiably pseudo-randomly. These files can be converted into C code using the **-C** option of the **[dhparam](https://linux.die.net/man/1/dhparam)** (1) application. Authors may also generate their own set of parameters using **[dhparam](https://linux.die.net/man/1/dhparam)** (1), but a user may not be sure how the parameters were generated. The generation of DH parameters during installation is therefore recommended.

An application may either directly specify the DH parameters or can supply the DH parameters via a callback function. The callback approach has the advantage, that the callback may supply DH parameters for different key lengths.

The **tmp_dh_callback** is called with the **keylength** needed and the **is_export** information. The **is_export** flag is set, when the ephemeral DH key exchange is performed with an export cipher.

## Examples

Handle DH parameters for key lengths of 512 and 1024 bits. (Error handling partly left out.)

```
...
/* Set up ephemeral DH stuff */
DH *dh_512 = NULL;
DH *dh_1024 = NULL;
FILE *paramfile;

...
/* "openssl dhparam -out dh_param_512.pem -2 512" */
paramfile = fopen("dh_param_512.pem", "r");
if (paramfile) {
  dh_512 = PEM_read_DHparams(paramfile, NULL, NULL, NULL);
  fclose(paramfile);
}
/* "openssl dhparam -out dh_param_1024.pem -2 1024" */
paramfile = fopen("dh_param_1024.pem", "r");
if (paramfile) {
  dh_1024 = PEM_read_DHparams(paramfile, NULL, NULL, NULL);
  fclose(paramfile);
}
...

/* "openssl dhparam -C -2 512" etc... */
DH *get_dh512() { ... }
DH *get_dh1024() { ... }

DH *tmp_dh_callback(SSL *s, int is_export, int keylength)
{
   DH *dh_tmp=NULL;

   switch (keylength) {
   case 512:
     if (!dh_512)
       dh_512 = get_dh512();
     dh_tmp = dh_512;
     break;
   case 1024:
     if (!dh_1024)
       dh_1024 = get_dh1024();
     dh_tmp = dh_1024;
     break;
   default:
     /* Generating a key on the fly is very costly, so use what is there */
     setup_dh_parameters_like_above();
   }
   return(dh_tmp);
}
```

## Return Values

*SSL_CTX_set_tmp_dh_callback()* and *SSL_set_tmp_dh_callback()* do not return diagnostic output.

*SSL_CTX_set_tmp_dh()* and *SSL_set_tmp_dh()* do return 1 on success and 0 on failure. Check the error queue to find out the reason of failure.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_cipher_list](https://linux.die.net/man/3/ssl_ctx_set_cipher_list)** (3), **[ssl_ctx_set_tmp_rsa_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_rsa_callback)** (3), **[ssl_ctx_set_options](https://linux.die.net/man/3/ssl_ctx_set_options)** (3), **[ciphers](https://linux.die.net/man/1/ciphers)** (1), **[dhparam](https://linux.die.net/man/1/dhparam)** (1)