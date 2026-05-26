---
title: xquerykeymap(3) - Linux man page
source: "https://linux.die.net/man/3/xquerykeymap"
---

# xquerykeymap(3) - Linux man page

## Name

XChangeKeyboardControl, XGetKeyboardControl, XAutoRepeatOn, XAutoRepeatOff, XBell, XQueryKeymap, XKeyboardControl - manipulate keyboard settings and keyboard control structure

## Syntax

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CBSHILZoCas7cFN7ss8IPiN3SwQOi1oauhgHbquTe_BAKEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBN8BT9AbxN5FGlngKcIomgeMNdiGATY3fFgvC9NOFCMJmn_wKeR3P0disnJGsMWyCqy1zH6Z0QM79nnOg20dWck0_EMcsuz-sEeCiM4t8CZxH0UVBiXoc465tBnHBkhkxtyRki3WOAj8ivFLzi7QFYguHX5ia80dE_GhgLAxdHpUbe0ZvzW1VVlB_XROYz8-Q1fEyOr0fp2WDzHPiWt5fsMolrnJGuZGtEdJpuslVba492Btagq4mPbedfBWE_ne_8CLRjOpVeHs9c32S7btBgU0c3-mCwHJhigojCrVSaSVJ8AEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMiPt6jjspQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwimrLmo47KUAxVe9kwCHYiuNDjwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAKLsBQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE&num=1&cid=CAQS0QEABaugfUneqw3vSJWXL7K2AsUpQSnqZsqFkPyhiZYm4Yw6zHK9q5bXkDXmi935gUVsoQDXe02odlsasvgYwuR5O9jdMrv7TUlwrtHOhw97SmphTR8A9n4GNAVcPrg4__RlofptD2AvF6tzYboDbf7MSVFAwHRCRLGMh6mLfFEGHX9nkNqHOJvIrjGoVE2Peq3IBDEAgTJ_1tAaaLrNLsWZhR6GdyHeeZLMcxv4bxAdl1e6dGl_fqrXJOHfm0YNtxPtW9WNI-08YKEL_vL1h8XP1BgB&sig=AOD64_3GX1r5e8KETDnufhZlV7bx--rjag&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE)[Best hosting panel 2024](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CBSHILZoCas7cFN7ss8IPiN3SwQOi1oauhgHbquTe_BAKEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBN8BT9AbxN5FGlngKcIomgeMNdiGATY3fFgvC9NOFCMJmn_wKeR3P0disnJGsMWyCqy1zH6Z0QM79nnOg20dWck0_EMcsuz-sEeCiM4t8CZxH0UVBiXoc465tBnHBkhkxtyRki3WOAj8ivFLzi7QFYguHX5ia80dE_GhgLAxdHpUbe0ZvzW1VVlB_XROYz8-Q1fEyOr0fp2WDzHPiWt5fsMolrnJGuZGtEdJpuslVba492Btagq4mPbedfBWE_ne_8CLRjOpVeHs9c32S7btBgU0c3-mCwHJhigojCrVSaSVJ8AEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMiPt6jjspQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwimrLmo47KUAxVe9kwCHYiuNDjwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAKLsBQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE&num=1&cid=CAQS0QEABaugfUneqw3vSJWXL7K2AsUpQSnqZsqFkPyhiZYm4Yw6zHK9q5bXkDXmi935gUVsoQDXe02odlsasvgYwuR5O9jdMrv7TUlwrtHOhw97SmphTR8A9n4GNAVcPrg4__RlofptD2AvF6tzYboDbf7MSVFAwHRCRLGMh6mLfFEGHX9nkNqHOJvIrjGoVE2Peq3IBDEAgTJ_1tAaaLrNLsWZhR6GdyHeeZLMcxv4bxAdl1e6dGl_fqrXJOHfm0YNtxPtW9WNI-08YKEL_vL1h8XP1BgB&sig=AOD64_3GX1r5e8KETDnufhZlV7bx--rjag&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE)[aaPanel](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CBSHILZoCas7cFN7ss8IPiN3SwQOi1oauhgHbquTe_BAKEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBN8BT9AbxN5FGlngKcIomgeMNdiGATY3fFgvC9NOFCMJmn_wKeR3P0disnJGsMWyCqy1zH6Z0QM79nnOg20dWck0_EMcsuz-sEeCiM4t8CZxH0UVBiXoc465tBnHBkhkxtyRki3WOAj8ivFLzi7QFYguHX5ia80dE_GhgLAxdHpUbe0ZvzW1VVlB_XROYz8-Q1fEyOr0fp2WDzHPiWt5fsMolrnJGuZGtEdJpuslVba492Btagq4mPbedfBWE_ne_8CLRjOpVeHs9c32S7btBgU0c3-mCwHJhigojCrVSaSVJ8AEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMiPt6jjspQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwimrLmo47KUAxVe9kwCHYiuNDjwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAKLsBQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE&num=1&cid=CAQS0QEABaugfUneqw3vSJWXL7K2AsUpQSnqZsqFkPyhiZYm4Yw6zHK9q5bXkDXmi935gUVsoQDXe02odlsasvgYwuR5O9jdMrv7TUlwrtHOhw97SmphTR8A9n4GNAVcPrg4__RlofptD2AvF6tzYboDbf7MSVFAwHRCRLGMh6mLfFEGHX9nkNqHOJvIrjGoVE2Peq3IBDEAgTJ_1tAaaLrNLsWZhR6GdyHeeZLMcxv4bxAdl1e6dGl_fqrXJOHfm0YNtxPtW9WNI-08YKEL_vL1h8XP1BgB&sig=AOD64_3GX1r5e8KETDnufhZlV7bx--rjag&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE)[Install](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CBSHILZoCas7cFN7ss8IPiN3SwQOi1oauhgHbquTe_BAKEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBN8BT9AbxN5FGlngKcIomgeMNdiGATY3fFgvC9NOFCMJmn_wKeR3P0disnJGsMWyCqy1zH6Z0QM79nnOg20dWck0_EMcsuz-sEeCiM4t8CZxH0UVBiXoc465tBnHBkhkxtyRki3WOAj8ivFLzi7QFYguHX5ia80dE_GhgLAxdHpUbe0ZvzW1VVlB_XROYz8-Q1fEyOr0fp2WDzHPiWt5fsMolrnJGuZGtEdJpuslVba492Btagq4mPbedfBWE_ne_8CLRjOpVeHs9c32S7btBgU0c3-mCwHJhigojCrVSaSVJ8AEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMiPt6jjspQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwimrLmo47KUAxVe9kwCHYiuNDjwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAKLsBQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE&num=1&cid=CAQS0QEABaugfUneqw3vSJWXL7K2AsUpQSnqZsqFkPyhiZYm4Yw6zHK9q5bXkDXmi935gUVsoQDXe02odlsasvgYwuR5O9jdMrv7TUlwrtHOhw97SmphTR8A9n4GNAVcPrg4__RlofptD2AvF6tzYboDbf7MSVFAwHRCRLGMh6mLfFEGHX9nkNqHOJvIrjGoVE2Peq3IBDEAgTJ_1tAaaLrNLsWZhR6GdyHeeZLMcxv4bxAdl1e6dGl_fqrXJOHfm0YNtxPtW9WNI-08YKEL_vL1h8XP1BgB&sig=AOD64_3GX1r5e8KETDnufhZlV7bx--rjag&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE)[](https://adclick.g.doubleclick.net/aclk?sa=l&ai=CBSHILZoCas7cFN7ss8IPiN3SwQOi1oauhgHbquTe_BAKEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEJqQI0eDz46b-DPqgDAcgDywSqBN8BT9AbxN5FGlngKcIomgeMNdiGATY3fFgvC9NOFCMJmn_wKeR3P0disnJGsMWyCqy1zH6Z0QM79nnOg20dWck0_EMcsuz-sEeCiM4t8CZxH0UVBiXoc465tBnHBkhkxtyRki3WOAj8ivFLzi7QFYguHX5ia80dE_GhgLAxdHpUbe0ZvzW1VVlB_XROYz8-Q1fEyOr0fp2WDzHPiWt5fsMolrnJGuZGtEdJpuslVba492Btagq4mPbedfBWE_ne_8CLRjOpVeHs9c32S7btBgU0c3-mCwHJhigojCrVSaSVJ8AEzviFpfcCiAWP-Z3qJqAGLoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwDSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WMiPt6jjspQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGADAGiDAOQAQGqDQJKUMgNAeoNEwimrLmo47KUAxVe9kwCHYiuNDjwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAKLsBQRIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE&num=1&cid=CAQS0QEABaugfUneqw3vSJWXL7K2AsUpQSnqZsqFkPyhiZYm4Yw6zHK9q5bXkDXmi935gUVsoQDXe02odlsasvgYwuR5O9jdMrv7TUlwrtHOhw97SmphTR8A9n4GNAVcPrg4__RlofptD2AvF6tzYboDbf7MSVFAwHRCRLGMh6mLfFEGHX9nkNqHOJvIrjGoVE2Peq3IBDEAgTJ_1tAaaLrNLsWZhR6GdyHeeZLMcxv4bxAdl1e6dGl_fqrXJOHfm0YNtxPtW9WNI-08YKEL_vL1h8XP1BgB&sig=AOD64_3GX1r5e8KETDnufhZlV7bx--rjag&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIjqe5qOOylAMVXvZMAh2IrjQ4EAEYASAAEgLKq_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUSs1Fj4xIdGELV0FEYdj6wEB4Sy7ixuUGir3Z_aL3M2liBZ-VFIvBzsiXxMCkZwvkNDm3RwXrWN-3Zt_84RMLPdOVp4I_Q8pbS2nosr9-fHttN-e0TNHAwVJu6vTeWiFTLKha9RkAuNYac-ApKwWxtXziTksKNznvxwssd7FgXgpq5fZQDxCIGwvYN0tOQyi2hH6M3uL21qY58vCVNQQCIAcmgsPW2kPZIUeojBQ4PwfPkyy7d0q_ED8HR2XGo8RMKYwVkQaBAarSpmyrpHjv7PqvmixvwJe3cij0ZmrLr_Amc1FFMyqkSckRZ8RAXj3soFbdm3GfJUwyjRvBWRGF3Jpa8_AKNRgiu7NWgvQA0j_xCHuRpUALEfB3TG2zITDHJDvhp9KHFEV3WMLqM9e1s4gr0IbZkHvAWo5hBgDX7LGgEk9RGLnL7LfN3u7DEwzlxOeybJQj0dcljHD-h3K9hO9-zThHqzI2yGw5X74MNIqu1zHxd9d8rna0iROOobBHlNmR-8M3aHZZtaCKaKE3v7fCPTLdiqiBAVaadMLgH5EnmPhhW1rjdqoMc7mifiGr5IPlmyg2vaExOpVKtX__aAxWItlqO2YNqoTfnY2oTPFfV_18yaYprjdlz5FP9YfATyTL9oTrff8nfaTLy9x6fCMz53PcxaAdng0-cEmbOeIbpEuk-9Nkr8nxwSqm-eFDBWQ--EFLI2ALKvQhq07CYfY37FlZJk690TZrXDfPSi45gM0bnY1ShN1wCmDvxnmWExv2bn5nm3SEFI1ftspJgNp8CGuzCHnnh2LBtt-QIfvlS94tItE3w61QM_kn8hJ_31XT72n27Dkub3oTcKA8ZvpYCBuf9I8wd8ffk234QtC6la4QOeJqOUPlCvOx6pWfKK1S294xJ_W0i53emlmgn0Mn6aqtPDesDaG4vNlcCo5BM8Cen3DU6y_qohLyww9x40VSiheo6v5AYFFcl4MbRCUxq-mtPZP-5nNce8RUDI3AxUj1yz1vy4bIZUQLZED-8vT5JuiNP7EKyodfYQ-Dyc_wirUVVVGrBZ9qnxpNYQZvmN2MSKfKdi8ypu0t1hnZYhFHkEtXeJFWr5jQqEsQU25rl3P-VbrmrqqLsHC1Z11-HcFajWWR1qXz23dIhiXv705c97CwX3S9znVxfZDxRWLR7ZNCnoJZokQoqQQEJ3TeE7-sDfg6RivlZ-5QGZQBzZQCIvRkE1fAZxvCOBt3p8xGvQ4H2Wsna-CJLHc9xt7tH1X7ZNJQzSkLLhvNuOtpPvlo57ZKgQwAtRKE0fpnKq2B9QI9XUSeZGE-qfHWzFLI4Tb6triDWiKYLdFdCfahtPudvQjxMo-IBuM3Wv7uTrINPncq1LwZhWjZmWNZyw5ixDPoOwTNVfpXCPom80lHSbNcZmituN1rrO-bgRhqN1ojcy4SoRovUbIDulwGaH_sENwFwDsxCKWAMvdfn9gow0FtS4A8-NMhMFlnyw9dspUOd6AQKjNEoR66zoMsSiP0SVN5MjUi0dGbM3aw-oze4aFkJUHwGguOIm3sBKaJ_Dwkjj6nJXsrdNjWT5Y2mA3E5GTiB8QRMcrxcwrdLPctLG9WrVKA9OWXt30NlLNGeT2IzVuJ9_0w8nal-MTTdLrbVGskq4B3VDA7fdaEw-iFgzE9T4H0yhL6Yv0M6fTdoKenyM8VJCbjZfAUvBOk8KM2YyinuCQ9oZOziNP-NBntzJbBi6chBzgn_q2xuVYwiIvOgy2Nna1nUGnr5BmEQzlqBxoz1Dg9Jh-z3F1KK1ewgf3RXRt_DP36fVl5FtQXDFJbR6W8ZaDD6d_fWk22r5gi5VrAYDOURL7H7d2OJqbpxBPApuB8KL2aiyFpdaVenb8_6PRk8Kae2bBtPEL8OfIdAsTHtas7YOCWCq7-lhCcE6MJFK1dy7_ssIdNv9J-FE-4BtzrTBPMwAZVN4qae5Xg2EK2icPzPz5tCq0q54PEK1itNZDLIpTAY-7dJuDJJ-cxSrUdpWVyH1U06rphyVTrcT0wlwKLgrl8S3SStqBlVws6pLwWNowogAqmELMA74h54hEuEUvHBHIxcv5v8KGx1dgwNMYAPNIvz0V4VcZBlnvpi6VqZhm4IQ-bKOhUwFr63lFY6sVVRVecaWZzUFx5D2Xsm7X5IyGdjnXhOW4qNgf7WFK3-uWSp4JAaDngU-s7cKGyI5dfbZ-QtO_UV4T0RoykhTwMBKrx9WeGdAhBrRfqmNkuTCH0g57Ggjv9KxqxpNVwLOvIOYp4_x2M3-g8z7rV2DWe47GbEkV1Quap_Zn7TbN-NMVd1kfIMM_ay0paLNDqI6LBLEsKMwxEUXZRRWD_ZdCsJPtQNKQhkyggsEgGGFGhpWPUOg8ZpOXBYKzZ7fJDlrEuCYakOInZzBUfM5skFs5SIWK40rz89Gf-x6c9TTwlQYc9i77eBVrtXaGoLAO_2XvD5nfUT4Qh3p7idSfwBbojiRAa2kdu2QcEeB2k3e59xXM1Sm_wBIci6Xt20y0ef5F1IPYjse3QlytFig0fE2nmUWt86QetKmnIi5tXyWbjheDPffxOurs70zQTAhPbFhHBXbG5SZW8EiAWVEVH4ON7ylHZ0Qj8fotAeXDFau2kwUVSKw&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT2YrZ86Y4z_4RBCqae9wdnMqCa4x2QaPsf-OwWu2epO9JTohwzEzau8a0kelg_vF-7DDdgKlV2ZK5oHlCBF8k5_5GGKQ)

int XChangeKeyboardControl(Display * *display* , unsigned long *value_mask* , XKeyboardControl * *values* );

int XGetKeyboardControl(Display * *display* , XKeyboardState * *values_return* );
int XAutoRepeatOn(Display * *display* );
int XAutoRepeatOff(Display * *display* );
int XBell(Display * *display* , int *percent* );
int XQueryKeymap(Display * *display* , char *keys_return* [32]);

## Arguments

*display*

Specifies the connection to the X server.
*keys_return*
: Returns an array of bytes that identifies which keys are pressed down. Each bit represents one key of the keyboard.

*percent*

Specifies the volume for the bell, which can range from -100 to 100 inclusive.
*value_mask*
: Specifies which controls to change. This mask is the bitwise inclusive OR of the valid control mask bits.

*values*

Specifies one value for each bit set to 1 in the mask.
*values_return*
: Returns the current keyboard controls in the specified *XKeyboardState* structure.

## Description

The *XChangeKeyboardControl* function controls the keyboard characteristics defined by the *XKeyboardControl* structure. The value_mask argument specifies which values are to be changed.

*XChangeKeyboardControl* can generate *BadMatch* and *BadValue* errors.

The *XGetKeyboardControl* function returns the current control values for the keyboard to the *XKeyboardState* structure.

The *XAutoRepeatOn* function turns on auto-repeat for the keyboard on the specified display.

The *XAutoRepeatOff* function turns off auto-repeat for the keyboard on the specified display.

The *XBell* function rings the bell on the keyboard on the specified display, if possible. The specified volume is relative to the base volume for the keyboard. If the value for the percent argument is not in the range -100 to 100 inclusive, a *BadValue* error results. The volume at which the bell rings when the percent argument is nonnegative is:

: base - [(base * percent) / 100] + percent

The volume at which the bell rings when the percent argument is negative is:
: base + [(base * percent) / 100]

To change the base volume of the bell, use *XChangeKeyboardControl* .

*XBell* can generate a *BadValue* error.

The *XQueryKeymap* function returns a bit vector for the logical state of the keyboard, where each bit set to 1 indicates that the corresponding key is currently pressed down. The vector is represented as 32 bytes. Byte N (from 0) contains the bits for keys 8N to 8N + 7 with the least significant bit in the byte representing key 8N.

Note that the logical state of a device (as seen by client applications) may lag the physical state if device event processing is frozen.

## Structures

The *XKeyboardControl* structure contains:

/* Mask bits for ChangeKeyboardControl */

: 
  ```
  /* Values */
  
  typedef struct {
  ```
  
  int key_click_percent;
  
  int bell_percent;
  
  int bell_pitch;
  
  int bell_duration;
  
  int led;
  
  int led_mode;
  
  /* LedModeOn, LedModeOff */
  
  int key;
  
  int auto_repeat_mode;/* AutoRepeatModeOff, AutoRepeatModeOn,

AutoRepeatModeDefault */  
} XKeyboardControl;

The key_click_percent member sets the volume for key clicks between 0 (off) and 100 (loud) inclusive, if possible. A setting of -1 restores the default. Other negative values generate a *BadValue* error.

The bell_percent sets the base volume for the bell between 0 (off) and 100 (loud) inclusive, if possible. A setting of -1 restores the default. Other negative values generate a *BadValue* error. The bell_pitch member sets the pitch (specified in Hz) of the bell, if possible. A setting of -1 restores the default. Other negative values generate a *BadValue* error. The bell_duration member sets the duration of the bell specified in milliseconds, if possible. A setting of -1 restores the default. Other negative values generate a *BadValue* error.

If both the led_mode and led members are specified, the state of that LED is changed, if possible. The led_mode member can be set to *LedModeOn* or *LedModeOff* . If only led_mode is specified, the state of all LEDs are changed, if possible. At most 32 LEDs numbered from one are supported. No standard interpretation of LEDs is defined. If led is specified without led_mode, a *BadMatch* error results.

If both the auto_repeat_mode and key members are specified, the auto_repeat_mode of that key is changed (according to *AutoRepeatModeOn* , *AutoRepeatModeOff* , or *AutoRepeatModeDefault* ), if possible. If only auto_repeat_mode is specified, the global auto_repeat_mode for the entire keyboard is changed, if possible, and does not affect the per-key settings. If a key is specified without an auto_repeat_mode, a *BadMatch* error results. Each key has an individual mode of whether or not it should auto-repeat and a default setting for the mode. In addition, there is a global mode of whether auto-repeat should be enabled or not and a default setting for that mode. When global mode is *AutoRepeatModeOn* , keys should obey their individual auto-repeat modes. When global mode is *AutoRepeatModeOff* , no keys should auto-repeat. An auto-repeating key generates alternating *KeyPress* and *KeyRelease* events. When a key is used as a modifier, it is desirable for the key not to auto-repeat, regardless of its auto-repeat setting.

The *XKeyboardState* structure contains:

```
typedef struct {
```
: 
  int key_click_percent;
  
  int bell_percent;
  
  unsigned int bell_pitch, bell_duration;
  
  unsigned long led_mask;
  
  int global_auto_repeat;
  
  char auto_repeats[32];

} XKeyboardState;

For the LEDs, the least significant bit of led_mask corresponds to LED one, and each bit set to 1 in led_mask indicates an LED that is lit. The global_auto_repeat member can be set to *AutoRepeatModeOn* or *AutoRepeatModeOff* . The auto_repeats member is a bit vector. Each bit set to 1 indicates that auto-repeat is enabled for the corresponding key. The vector is represented as 32 bytes. Byte N (from 0) contains the bits for keys 8N to 8N + 7 with the least significant bit in the byte representing key 8N.

## Diagnostics

*BadMatch*

Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.

*BadValue*

Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.

## See Also

**[xchangekeyboardmapping](https://linux.die.net/man/3/xchangekeyboardmapping)** (3), **[xkbchangeenabledcontrols](https://linux.die.net/man/3/xkbchangeenabledcontrols)** (3), **[xkbbell](https://linux.die.net/man/3/xkbbell)** (3), **[xkbdevicebell](https://linux.die.net/man/3/xkbdevicebell)** (3), **[xkbgetmap](https://linux.die.net/man/3/xkbgetmap)** (3), **[xsetpointermapping](https://linux.die.net/man/3/xsetpointermapping)** (3) *  
Xlib - C Language X Interface*