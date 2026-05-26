---
title: sigtrap(3) - Linux man page
source: "https://linux.die.net/man/3/sigtrap"
---

# sigtrap(3) - Linux man page

## Name

sigtrap - Perl pragma to enable simple signal handling

## Synopsis

```
use sigtrap;
use sigtrap qw(stack-trace old-interface-signals);  # equivalent
use sigtrap qw(BUS SEGV PIPE ABRT);
use sigtrap qw(die INT QUIT);
use sigtrap qw(die normal-signals);
use sigtrap qw(die untrapped normal-signals);
use sigtrap qw(die untrapped normal-signals
                stack-trace any error-signals);
use sigtrap 'handler' => \&my_handler, 'normal-signals';
use sigtrap qw(handler my_handler normal-signals
                stack-trace error-signals);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNKUDVzS1NLdHBRREZRSW9SQWdkckVZRFJnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAESvREKrhFodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzZWZhQ1NGdzJTVThCTFBNRk5WTkpTaVpJUS04azFDQ2RhRHFyQzM0UXE2aU5tR24yNW9GUzhPYU8xUGJvcDNCRkhnakZ6czZjLTYwUHZLZ0FpOE5PUHdaYnlubFctVWRSU0VyWUN4TWlRNkZTdWFJZDV3eEtPRkxtd1FPemhoSG1DVlljeU96ZzMyMzBRY3FHd0FzRDFyZ0pCZUpWaFR5bjdvTWFRWGE4NkdfSktLczZkYi1XaDdPei1NR3dlSXVpRS1ROW1TeWtEV1NIQ3M3NXZWMVRsSGJSM09JeloyejY0THFrUXpIWGlmY0dHYk9RSXk3OHpUZlNETE9CMWExczdqRHRDUFROSUp3andYZjNEWFp5Tk51MXJwTmZEd3QyR1dVWnBacmN1RjhHZDNiTXJKem83OVhuNkphOVVGWkhHTDRlWkI3OERGMTAyWDl1emVjODlQc1o2NWgzTUJaSGNnZzRKYXlVc0I4MG16X0tDNWQ2Y3l5NTdEVWFqMGh6VGhMZERRYjQ0NUw1TU1RNjFOY1UzOVljM3hyNTJzTkk1VGUybldHOEtkcjJVYUtwRlc0VGFaWXhtMkw4dlF2SnRpc2dGYkhWQzhvM2ZTUVNaaDVma251SXh1emM5LVFYSTJ0TU9LN1dnX1VmY1BMOHRYcWhwYTBtbE0xdV91T1QtcUV5NFhfNURsQUJIaEFLU2hkMGpKX1BfUnotWTRXeGdIb1hJVVZSMUFNNmx1RHNDQWxHRlBmMkVrRU5haXg3enJTQzJkSGRxV3lvODFsSzJoVmJnTjNXOXBpMjBFbGgzUWNmclBnUGhUVUhMcTVFQ0ZwTVQ5cnZVSDN6c1BXR3FfSlJTU2VLdFI0aHdoU1Bwa2hiVGpDUDA1UDk4RjVjc0ZvQjFzWnlYMlQyMlFsUHQyTmdNaG5BclVlNXpnaV9hVl9UeUVxNTR1VWViUEcxR0VLbWhnV2JMVmtZb0JSa1NPd0ZQM0p4enBValM5UDZsVUFOV1dHa1N5ZThWdmtZblh2aDdwVXhieHNkdFROSWNRaWpiZTJqNDhWTHVUWHBOaDdtS3RiUEp1LWxBbzg1QmRaUmtUTm1tZW5kZnhONDRCZFRqTUk0bWRqREI4VHdIR2xUZ1oyQjRmUTBzRU9DdWd2eFpkYy1NdVduN0FaSHdlb1p6VV81a19yb05wY3FqRER6T2VTU3dCM0YtcTZFQ0VuY25ydUgxemlyVmdGVllHUWtaWURsd0dQTE1ZaU1RdGZobUhsNXFseUZ0RklnR0l0T2pPcnlXMTBCSU8yWkdneTdXendRZDhmV1puczRzUDVWVFZ4Q2J5XzRzdjFVOW5OX3lCUHJEY0RfelZFZ3MtR1BBeXZ1ejk4bjBaSVk0R0tlNkRwdVM0dVBUMnJTU2lfVEU1aGg5RlFGX2NOOUlTQTd6bmFRYmR0MDNweDlYbVFpLXdiQlpJb29pSW5NejdlV1JrZGFsaGd2czRjdGRjRXRMaVA3Mmlrc05KeEhFWWxpd3dkN3VSZEVpSjVtNXNXcGJzcko1U1Vjb3NEU1JxSmRUX09uWDlyQ2lkYzJKTE9XOVpUc3FOSGMxZkpMeTI3blRseUNUMWZnRXVoWWp0aFp1d2pHUzhNNUItSUVGTEVZVG0xVGhpWWNFb0lxNDNza3hyQXlTSGFrS3ZWRTBUSFJ5NENWUjQ0eDZoMlRQUGE3TUZ1Q2FOUUZXS3JCS2FlUm9rdlk4RTA3YmJiVnQ3NTlIYU1yNGZxMzNZOWdxbW9FVGlTSkNadkhwek1lUnR6Tmp4V3pwYUhWbnMyQ0ZtMXM1cTVKNGtWTmpxeDZMVGp2aVNENVdVeVhGJnNhaT1BTWZsLVlRT0RZcjYtWlhkSi1Mc2lQcFNlM2FFZmFwSld0WGF2ZjQxMWcyRUZVRVVFOWR0Z3FSbm9Dc2hoWHBrbnVBalpLeklTQUs3MWduTFRBcURKd1ZJVjctZTBUQlE5X3FVMWxmUWJWNFRkT09HRlkxc1lDbXhqZ1ZCQWwtS050c3NraTBFZERuTE5BQ3BLQ3ZpeWRSMlFqbU9WSDdja2w2cWMxUGdna1c5b3ZFaWQ2ZVJZYkpEeEZmekFyQnlRbk5UQXUwa0U1Q1NJcHhMMlEtdG4tVjR0aHhsTVZDZzNMckxPUUFoNzh4MF9zMzhDWDRSNzRWVFVCNmRRSHVUTkRVRThQTHl4SFNJQlFOM19rbWdlOGlPUGw2MW12TEgxRTY4M08zNnhpMzBSdl9VZUpOaFZvVURETXZRdWlOU214OFZRNU9MRFBrbjhMM3lpdVhjdklCdzU5cW1GV2l0LXBPXzBYTEZtcGRDWmFRcW5FTXhWcEZPX1VOTGNSVlNnQkJyS25ESFh1eTcmc2lnPUNnMEFyS0pTekRpZmR1dG45VlFzRUFFJmNpZD1DQVFTOUFFQUJhdWdmVUZILTRtZU5JcU50bnFoa3BXaXl0QjBLVnhhTUpVeGNvNnJfaFJycW1EV083c0VqVzZlcmdYRjNIRVFpam5oVDNxVGo2RlBtQW1zRUlZY1VVeXpEdWNtTWpsaWNYS1I1T2Z0bTJVbUppT1ViTy14Z3VUZHJCbGhKV0tUOW1sa2Y0dWRGai1UcFc1amhaNTFxU1ZtMlM5Y05CSzZtM2Rma3FSSzJ0MzRDUFg0cEJVZUEtZ2pWeFdoSTdCWFdZVnY3ZlIyZjZNLW9IODhfSjlicldVWU4tODFEQVZKVlVucWZ4Nmpiblp5OWw2Tno0dTNvanM0SHk2NzdIUnFwV19ZNmRzb1BOaXVRZ213LUpPaC1GSXFOX0N6MWhRa3dJM280ZnpwRWt5UXotVnE1eEN0ZFY3WTY5eHgwaWxtT3U3MUdBRRIAGgAgASgAMAQ4ABoeChpDSlA1c0tTS3RwUURGUUlvUkFnZHJFWURSZxAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cq8GYsVUEatNcgtCQ8g-sjY2wBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEBqQI6MLQ75MKDPqgDAcgDywSqBN8BT9D-eU4k2etXoIUDHPvVQSIivfuP3CQL3mzoMOBhNMQxM_mjOr9lyRgYjwDdywCm5TYhAE8kmMLb9f66iLuer-jHkM2347rkb2qDXFRPW8VgPLcF7dTQAFxF2qoqt3DIv3Q8VVjXhfo61on_Nd1wJN2OcUjUuxqyx7ptZ-zkMysfOkEjLEq_sjzQNSOIHyEKwbwUFyhW0c4GkmEJ4cqV-wNvm0tmIQSWOr-33OIcYj3HH57ufeM5UP0y-KhqKuHnFhf5rOml_F_ABHJpF5g3J_oa5xz9_2BxngXqNq0M4sAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNDesKSKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJj-sKSKtpQDFQIoRAgdrEYDRvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE&num=1&cid=CAQS9AEABaugfUFH-4meNIqNtnqhkpWiytB0KVxaMJUxco6r_hRrqmDWO7sEjW6ergXF3HEQijnhT3qTj6FPmAmsEIYcUUyzDucmMjlicXKR5Oftm2UmJiOUbO-xguTdrBlhJWKT9mlkf4udFj-TpW5jhZ51qSVm2S9cNBK6m3dfkqRK2t34CPX4pBUeA-gjVxWhI7BXWYVv7fR2f6M-oH88_J9brWUYN-81DAVJVUnqfx6jbnZy9l6Nz4u3ojs4Hy677HRqpW_Y6dsoPNiuQgmw-JOh-FIqN_Cz1hQkwI3o4fzpEkyQz-Vq5xCtdV7Y69xx0ilmOu71GAE&sig=AOD64_25hYEK7lIpV1OFl7jEh_tjKlKTTg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cq8GYsVUEatNcgtCQ8g-sjY2wBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEBqQI6MLQ75MKDPqgDAcgDywSqBN8BT9D-eU4k2etXoIUDHPvVQSIivfuP3CQL3mzoMOBhNMQxM_mjOr9lyRgYjwDdywCm5TYhAE8kmMLb9f66iLuer-jHkM2347rkb2qDXFRPW8VgPLcF7dTQAFxF2qoqt3DIv3Q8VVjXhfo61on_Nd1wJN2OcUjUuxqyx7ptZ-zkMysfOkEjLEq_sjzQNSOIHyEKwbwUFyhW0c4GkmEJ4cqV-wNvm0tmIQSWOr-33OIcYj3HH57ufeM5UP0y-KhqKuHnFhf5rOml_F_ABHJpF5g3J_oa5xz9_2BxngXqNq0M4sAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNDesKSKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJj-sKSKtpQDFQIoRAgdrEYDRvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE&num=1&cid=CAQS9AEABaugfUFH-4meNIqNtnqhkpWiytB0KVxaMJUxco6r_hRrqmDWO7sEjW6ergXF3HEQijnhT3qTj6FPmAmsEIYcUUyzDucmMjlicXKR5Oftm2UmJiOUbO-xguTdrBlhJWKT9mlkf4udFj-TpW5jhZ51qSVm2S9cNBK6m3dfkqRK2t34CPX4pBUeA-gjVxWhI7BXWYVv7fR2f6M-oH88_J9brWUYN-81DAVJVUnqfx6jbnZy9l6Nz4u3ojs4Hy677HRqpW_Y6dsoPNiuQgmw-JOh-FIqN_Cz1hQkwI3o4fzpEkyQz-Vq5xCtdV7Y69xx0ilmOu71GAE&sig=AOD64_25hYEK7lIpV1OFl7jEh_tjKlKTTg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cq8GYsVUEatNcgtCQ8g-sjY2wBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEBqQI6MLQ75MKDPqgDAcgDywSqBN8BT9D-eU4k2etXoIUDHPvVQSIivfuP3CQL3mzoMOBhNMQxM_mjOr9lyRgYjwDdywCm5TYhAE8kmMLb9f66iLuer-jHkM2347rkb2qDXFRPW8VgPLcF7dTQAFxF2qoqt3DIv3Q8VVjXhfo61on_Nd1wJN2OcUjUuxqyx7ptZ-zkMysfOkEjLEq_sjzQNSOIHyEKwbwUFyhW0c4GkmEJ4cqV-wNvm0tmIQSWOr-33OIcYj3HH57ufeM5UP0y-KhqKuHnFhf5rOml_F_ABHJpF5g3J_oa5xz9_2BxngXqNq0M4sAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNDesKSKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJj-sKSKtpQDFQIoRAgdrEYDRvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE&num=1&cid=CAQS9AEABaugfUFH-4meNIqNtnqhkpWiytB0KVxaMJUxco6r_hRrqmDWO7sEjW6ergXF3HEQijnhT3qTj6FPmAmsEIYcUUyzDucmMjlicXKR5Oftm2UmJiOUbO-xguTdrBlhJWKT9mlkf4udFj-TpW5jhZ51qSVm2S9cNBK6m3dfkqRK2t34CPX4pBUeA-gjVxWhI7BXWYVv7fR2f6M-oH88_J9brWUYN-81DAVJVUnqfx6jbnZy9l6Nz4u3ojs4Hy677HRqpW_Y6dsoPNiuQgmw-JOh-FIqN_Cz1hQkwI3o4fzpEkyQz-Vq5xCtdV7Y69xx0ilmOu71GAE&sig=AOD64_25hYEK7lIpV1OFl7jEh_tjKlKTTg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cq8GYsVUEatNcgtCQ8g-sjY2wBJ7hys6GAZnKqZnFFe_hjo8MEAEgh4n1AWCdwd6B2AWgAZz8mNZCyAEBqQI6MLQ75MKDPqgDAcgDywSqBN8BT9D-eU4k2etXoIUDHPvVQSIivfuP3CQL3mzoMOBhNMQxM_mjOr9lyRgYjwDdywCm5TYhAE8kmMLb9f66iLuer-jHkM2347rkb2qDXFRPW8VgPLcF7dTQAFxF2qoqt3DIv3Q8VVjXhfo61on_Nd1wJN2OcUjUuxqyx7ptZ-zkMysfOkEjLEq_sjzQNSOIHyEKwbwUFyhW0c4GkmEJ4cqV-wNvm0tmIQSWOr-33OIcYj3HH57ufeM5UP0y-KhqKuHnFhf5rOml_F_ABHJpF5g3J_oa5xz9_2BxngXqNq0M4sAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNDesKSKtpQDsQmVx9MsyMnzR4AKAZgLAcgLAaoNAkNOyA0B6g0TCJj-sKSKtpQDFQIoRAgdrEYDRvANAogOCdgTA4gUAtAVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAA7PNAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE&num=1&cid=CAQS9AEABaugfUFH-4meNIqNtnqhkpWiytB0KVxaMJUxco6r_hRrqmDWO7sEjW6ergXF3HEQijnhT3qTj6FPmAmsEIYcUUyzDucmMjlicXKR5Oftm2UmJiOUbO-xguTdrBlhJWKT9mlkf4udFj-TpW5jhZ51qSVm2S9cNBK6m3dfkqRK2t34CPX4pBUeA-gjVxWhI7BXWYVv7fR2f6M-oH88_J9brWUYN-81DAVJVUnqfx6jbnZy9l6Nz4u3ojs4Hy677HRqpW_Y6dsoPNiuQgmw-JOh-FIqN_Cz1hQkwI3o4fzpEkyQz-Vq5xCtdV7Y69xx0ilmOu71GAE&sig=AOD64_25hYEK7lIpV1OFl7jEh_tjKlKTTg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIk_mwpIq2lAMVAihECB2sRgNGEAEYASAAEgL1hPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU7ZE0P6Wx4Ot8QMfpIibR7rI5cpQva4Lv3Cw5739ogSGEZrkrxkYbwsgI-DaKz4Q6FcVsygc9-LcAoYJoFTVLBA3vz0KJ-QrlJzXBbVz_D6CjdQPlmZUkJWsOrZqpJu3n5351cwCB2TBRMyRV0qVvnUdp0NmFpuR1PRdj-pANuOp3r0E5ZwVyDawamxPVnmhgsJA6YlsUSeh7hw4cVls_2qhxnIW0kei_hkFTNBnwVVzA_gW8UVSlF1H8eSPe2e4g_1DdyMYCveR9tACisessw4v3nXTJdh4GYj9idv5PIdMIu-jP4ksVj37J1RCbEXQqXvqyVb_nPqmAJ4Mwh15XRg0aibX1-FvCh83JQJoXCRBkyiwEiVtFzAIl3eRNOUuDTjdqx40nbjEmK74bp8cCeFjXIOrx7yrLN1OCQ_XHmqJ-J1brpESHwCSwGlQLsqAEK4En7l2BgPWX32TJO-cAjOp2fArKUW799KyfabNztcDYSJbyapEOVg3LDu7sBmLo-f23m-friQc-a74RjF7NRJ3N8R1Fsg23Tu4TkHSzVBl01xgstML40J5S6SN_Fos9b0HKY8UxLAa5fOWX7CQ7y8kzUJn00e_cMAnGJ4SIYwacEb6-otYK_FCmjr7FHosyB3pkl1NI9i1V0RhbeliARUPz_J0-DWfbKzL-KkuVfbfgB9o-W3DNWr6IM5kog8FLF6USgQHdW-kHNloxvaZAoWh8jzpGvgw32dOjfC1xdu6vzcfjhBU2S3adFduxJFLZsl6Jfng9riAR0SronO2qHfSUfAHsD5ltspLWyYgBD3-eUHHxLUyr6u5zvrC0kPJash_UDOe4MaQ0awQC5-Q89X84JeS0Frt6rfeWGVPZsILxFM1dwq67vvI_SEn_92YyLFY2TAvD-Oj6c-Yg_uZEmBPOnNKXMgobCcIWz7ammV3GjCK7N_uzv6VbkSI8lTLFwtjzdaboZBcg_5kl_QqzD2M5wBGNJSeIuY2nkhH2En3PJdyY40A26j5pvWJiAChFnxozj0-pxG2TpnsLUrdD2oOJG5DBSF1KEOVNfFckf-exeILCBQKgUqWpc0G4jli8XRj4dGHmkffrYL8SyCw8nnrVBgLG8qfffmztCxKgGfPVU524FXBwKeB6N39P_l1FRIxCLtoERmMUoayPR2-eNPWcvzFr-pJ4l6zgr18uhcJNvIa4uuDqVqWJo9CFHiNDE8zJwmjSYqZfJ0eD0vTl6xlPNPtmRkKf5Ipddr4CgnyM0Yx8QkYZZ7trKiyAsZtC0WkvPIqLX-N2ICmDNelOmUKp6rnYEh8nnmYJhiZfHNAFzTE64D8R3EFLYnpNK8bdZeYKwzZQ6mhFoTAUhLmd3uL57kH-b-YgSsFqktY5FG0uLc60425_qyGUukbRsZn3EmfEjwEHrOpqWJ1eUJe07Wog71KeNwmA3ttRUR12Pbse8nyjTF5RUn0b9xnA1uN-BgFOyORuP3nspSDYUE01uZJ-bAMahKmKi8uzEXARnz3FRLTsvybDGOsq6j_9eIlNZ3BMeLedaWcnd0PnSSjDJ_wY6zQkZtuMG0kWhcNiA8O9kqZPrylmsl1FSZoYJVVIP0PsA-xUK0Pw3Tt0a4jBD89el9yE8HkJ8iGqtda5zINTcHeDLpb1Ybj770KgoW--8eoEi-cokhnmHxHNf89o1pOAwUAeIfFDpZ1M1UToFFUP7IcKtAJEtxzrUwJ6TIgCCl3_hQ9Y2pQq13Z9Q0r8GIQhkbwOcrTFLdQK7BlJc2AnP0xnBMXlRN-_xK74mEnFb8bhtPmDDI4bIzTRRsNvCZR93pcETmSWOEoEgHHFWbgkw6XFKs6DmK-DWWIjeb6K9IbgPyQjoaSi9FlqpFj-zcCjhvvpx6lU6MiVrg1oMw9Yfhf7WNCTLyb09m8yvxZt2QS2y_4E7sl6ai3qGUeGYKxtuR6plhNI8SsbCWQlDxMp86UGqfW4lK7ML2AfzJnNjuDn01gpv6byG8SnKRgz19u_L1ZqYKdG5oDlesEUsyNg5sK1zd4D1jDSHJQb2JN9LIzuxnHk8ICk3_Q7jKNQwHPIKGHVnY55fAard0zTKe6myVuPXKpYfWCIuaef89HEz72QwO0x9yQAr7o0zKnX12ZLfSeEApD00rbXue2RyBQPqsIIZ1rgpNByMILQd0et8Ub0bSmw6oEGpEyENIRNgl8O3nIPX4o6dtIJKW4lW21qiL_VJwLwrCvRb8DGV_wsoOGdbtPWSvLiWOgqz1E-GYa-pF9TFNHO5-zdxtyV8CMQoRPUs0wdpalcw8hsVUUwx9NEEu6Fy52JSJNaBVPS-C7WsIbPbnxGeJ1kEw9hluj6_QFfO7o8IxsIDIN0lb-zTb6WZF-SCqoqH-n0bskNVwKRZlhpqL1jKDHAiwEgOBrjcQw9xZY0zNpbijOH6F8M9HON11iztUAUpusSy-2DWU-4MWVE2W10cWv7hYCXMHQ&opi=122715837)

The **sigtrap** pragma is a simple interface to installing signal handlers. You can have it install one of two handlers supplied by **sigtrap** itself (one which provides a Perl stack trace and one which simply "die()"s), or alternately you can supply your own handler for it to install. It can be told only to install a handler for signals which are either untrapped or ignored. It has a couple of lists of signals to trap, plus you can supply your own list of signals.

The arguments passed to the "use" statement which invokes **sigtrap** are processed in order. When a signal name or the name of one of **sigtrap** 's signal lists is encountered a handler is immediately installed, when an option is encountered it affects subsequently installed handlers.

## Options

**SIGNAL HANDLERS**

These options affect which handler will be used for subsequently installed signals.
**stack-trace**
: The handler used for subsequently installed signals outputs a Perl stack trace to STDERR and then tries to dump core. This is the default signal handler.

**die**

The handler used for subsequently installed signals calls "die" (actually "croak") with a message indicating which signal was caught.
**handler** *your-handler*
: *your-handler* will be used as the handler for subsequently installed signals. *your-handler* can be any value which is valid as an assignment to an element of %SIG. See perlvar for examples of handler functions.

**SIGNAL LISTS**

**sigtrap** has a few built-in lists of signals to trap. They are:
**normal-signals**
: These are the signals which a program might normally expect to encounter and which by default cause it to terminate. They are HUP , INT , PIPE and TERM .

**error-signals**
: These signals usually indicate a serious problem with the Perl interpreter or with your script. They are ABRT , BUS , EMT , FPE , ILL , QUIT , SEGV , SYS and TRAP .

**old-interface-signals**
: These are the signals which were trapped by default by the old **sigtrap** interface, they are ABRT , BUS , EMT , FPE , ILL , PIPE , QUIT , SEGV , SYS , TERM , and TRAP . If no signals or signals lists are passed to **sigtrap** , this list is used.

For each of these three lists, the collection of signals set to be trapped is checked before trapping; if your architecture does not implement a particular signal, it will not be trapped but rather silently ignored.

**OTHER**

**untrapped**
: This token tells **sigtrap** to install handlers only for subsequently listed signals which aren't already trapped or ignored.

**any**

This token tells **sigtrap** to install handlers for all subsequently listed signals. This is the default behavior.
*signal*
: Any argument which looks like a signal name (that is, "/^[A-Z][A-Z0-9]*$/") indicates that **sigtrap** should install a handler for that name.

*number*
: Require that at least version *number* of **sigtrap** is being used.

## Examples

Provide a stack trace for the old-interface-signals:

```
use sigtrap;
```

Ditto:

```
use sigtrap qw(stack-trace old-interface-signals);
```

Provide a stack trace on the 4 listed signals only:

```
use sigtrap qw(BUS SEGV PIPE ABRT);
```

Die on INT or QUIT:

```
use sigtrap qw(die INT QUIT);
```

Die on HUP , INT , PIPE or TERM:

```
use sigtrap qw(die normal-signals);
```

Die on HUP , INT , PIPE or TERM , except don't change the behavior for signals which are already trapped or ignored:

```
use sigtrap qw(die untrapped normal-signals);
```

Die on receipt one of an of the **normal-signals** which is currently **untrapped** , provide a stack trace on receipt of **any** of the **error-signals** :

```
use sigtrap qw(die untrapped normal-signals
                stack-trace any error-signals);
```

Install *my_handler()* as the handler for the **normal-signals** :

```
use sigtrap 'handler', \&my_handler, 'normal-signals';
```

Install *my_handler()* as the handler for the normal-signals, provide a Perl stack trace on receipt of one of the error-signals:

```
use sigtrap qw(handler my_handler normal-signals
                stack-trace error-signals);
```