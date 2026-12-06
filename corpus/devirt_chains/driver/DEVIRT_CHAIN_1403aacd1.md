# Devirtualized pseudocode — chain driver_1403aacd1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aacd1` |
| seed | `0x67cc1526bc04b00d` |
| insns_emulated | `1837` |
| expected_insns | `1697` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1631 |
| raw mem_writes | 2008 |
| stmts after lifting | 3639 |
| constant-only writes before fold | 1677 |
| constant-only writes after fold  | 1677 |
| byte-stores coalesced | 205 |
| stmts killed by DCE | 1114 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0xd62aaa49ed1bab59
   r13 = 0x0
   rsp = 0x7fff001fec90
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2845 - v2792)
    t2 = (v2925 ^ v2923)
    t3 = (v2929 * v2923)
    t4 = (v2940 >> 0x3c)
    t5 = (v2966 >> 0x2c)
    t6 = zext<?>(v2977)
    t7 = (v2970 >> (zext<64>(extract<7:0>(v2942)) & 0x3f))
    t8 = (v3000 ^ v2987)
    t9 = (v3002 * v2987)
   t10 = (v3013 >> 0x3c)
   t11 = (v3022 >> 0x2c)
   t12 = zext<?>(v3033)
   t13 = (v3026 >> (zext<64>(extract<7:0>(v3015)) & 0x3f))
   t14 = (v2980 ^ v2936)
   t15 = (v3043 * v2923)
   t16 = (v3036 ^ v3009)
   t17 = (v3054 * v2987)
   t18 = (v3061 ^ v3050)
   t19 = (v3072 ^ v3065)
   t20 = concat(0x0, ((v3086 == 0) ? 0x1 : 0x0))
   t21 = (v3125 ^ v3112)
   t22 = (v3127 * v3112)
   t23 = (v3138 >> 0x3c)
   t24 = (v3147 >> 0x2c)
   t25 = zext<?>(v3162)
   t26 = (v3155 >> (zext<64>(extract<7:0>(v3140)) & 0x3f))
   t27 = (v3165 ^ v3134)
   t28 = (v3172 * v3112)
   t29 = (v3179 ^ v3050)
   t30 = (v3201 ^ v3194)
   t31 = concat(0x0, ((v3215 == 0) ? 0x1 : 0x0))
   t32 = (v3243 ^ v3241)
   t33 = (v3245 * v3241)
   t34 = (v3256 >> 0x3c)
   t35 = (v3265 >> 0x2c)
   t36 = zext<?>(v3276)
   t37 = (v3269 >> (zext<64>(extract<7:0>(v3258)) & 0x3f))
   t38 = (v3279 ^ v3252)
   t39 = (v3286 * v3241)
   t40 = (v3293 ^ v3050)
   t41 = concat(0x0, ((v3326 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v3326 == 0) ? 0x1 : 0x0))
   t43 = (v3358 ^ v3354)
   t44 = (v3360 * v3354)
   t45 = (v3371 >> 0x3c)
   t46 = (v3397 >> 0x10)
   t47 = zext<?>(v3408)
   t48 = (v3401 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t49 = (v3411 ^ v3367)
   t50 = (v3418 * v3354)
   t51 = (v3431 ^ v3429)
   t52 = (v3433 * v3429)
   t53 = (v3444 >> 0x3c)
   t54 = (v3453 >> 0x10)
   t55 = zext<?>(v3464)
   t56 = (v3457 >> (zext<64>(extract<7:0>(v3446)) & 0x3f))
   t57 = (v3467 ^ v3440)
   t58 = (v3474 * v3429)
   t59 = (v3425 ^ v3481)
   t60 = (v3492 ^ v3485)
   t61 = (v3503 ^ v3501)
   t62 = (v3516 * v3501)
   t63 = (v3527 >> 0x3c)
   t64 = (v3536 >> 0x10)
   t65 = zext<?>(v3551)
   t66 = (v3544 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t67 = (v3554 ^ v3523)
   t68 = (v3561 * v3501)
   t69 = (v3568 ^ v3481)
   t70 = (v3590 ^ v3572)
   t71 = (v3592 | v3494)
   t72 = concat(0xc8aad5d2b1da95, ((v3624 == 1) ? 0x1 : 0x0))
   t73 = (v3630 ^ v3628)
   t74 = (v3632 * v3628)
   t75 = (v3643 >> 0x3c)
   t76 = (v3652 >> 0x10)
   t77 = zext<?>(v3663)
   t78 = (v3656 >> (zext<64>(extract<7:0>(v3645)) & 0x3f))
   t79 = (v3666 ^ v3639)
   t80 = (v3673 * v3628)
   t81 = (v3680 ^ v3481)
   t82 = concat(0x0, ((v3706 == 1) ? 0x1 : 0x0))
   t83 = (v4116 | v3099)
   t84 = (v4123 | v3341)
   t85 = (v4130 | v3228)
   t86 = (v4191 * v4184)
   t87 = (v4197 + v4193)
   t88 = (v4207 * v2057)
   t89 = (v4755 ^ v4753)
   t90 = (v4757 * v4753)
   t91 = (v4768 >> 0x3c)
   t92 = (v4807 >> 0x20)
   t93 = zext<?>(v4818)
   t94 = (v4811 >> (zext<64>(extract<7:0>(v4770)) & 0x3f))
   t95 = (v4821 ^ v4764)
   t96 = (v4828 * v4753)
   t97 = (v4841 ^ v4839)
   t98 = (v4843 * v4839)
   t99 = (v4854 >> 0x3c)
  t100 = (v4863 >> 0x20)
  t101 = zext<?>(v4874)
  t102 = (v4867 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
  t103 = (v4877 ^ v4850)
  t104 = (v4884 * v4839)
  t105 = (v4835 ^ v4891)
  t106 = (v4902 + v4895)
  t107 = (v4914 ^ v4912)
  t108 = (v4916 * v4912)
  t109 = (v4927 >> 0x3c)
  t110 = (v4936 >> 0x20)
  t111 = zext<?>(v4947)
  t112 = (v4940 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t113 = (v4950 ^ v4923)
  t114 = (v4957 * v4912)
  t115 = (v4964 ^ v4891)
  t116 = (v4975 ^ v4968)
  t117 = (v4986 ^ v4984)
  t118 = (v4999 * v4984)
  t119 = (v5010 >> 0x3c)
  t120 = (v5019 >> 0x20)
  t121 = zext<?>(v5030)
  t122 = (v5023 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
  t123 = (v5033 ^ v5006)
  t124 = (v5040 * v4984)
  t125 = (v5047 ^ v4891)
  t126 = (v5058 ^ v5051)
  t127 = (v5060 | v4977)
  t128 = concat(0x0, ((v5079 == 1) ? 0x1 : 0x0))
  t129 = (v5085 ^ v5083)
  t130 = (v5087 * v5083)
  t131 = (v5098 >> 0x3c)
  t132 = (v5107 >> 0x20)
  t133 = zext<?>(v5118)
  t134 = (v5111 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
  t135 = (v5121 ^ v5094)
  t136 = (v5128 * v5083)
  t137 = (v5135 ^ v4891)
  t138 = concat(0x0, ((v5154 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5160)
  t140 = (v4904 * v5161)
  t141 = (v5194 - v5179)
  t142 = (v5221 | v3081)
  t143 = concat(extract<63:8>(v5223), ((v5228 == 1) ? 0x1 : 0x0))
  t144 = (v5250 * v4345)
  t145 = (v4345 - v5256)
  t146 = (v5252 - v5270)
  t147 = -(v5256)
  t148 = (v5256 ^ v5349)
  t149 = (v5351 * v5349)
  t150 = (v5362 >> 0x3c)
  t151 = (v5371 >> 0x2c)
  t152 = zext<?>(v5382)
  t153 = (v5375 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t154 = (v5385 ^ v5358)
  t155 = (v5392 * v5349)
  t156 = (v5399 ^ v3050)
  t157 = (v5422 + v5403)
  t158 = (v5403 - v5410)
  t159 = (v5457 + v5449)
  t160 = (v5481 ^ v5479)
  t161 = (v5483 * v5479)
  t162 = (v5494 >> 0x3c)
  t163 = concat(extract<63:8>(v5430), 0x90)
  t164 = (v5503 >> 0x10)
  t165 = zext<?>(v5514)
  t166 = (v5507 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t167 = (v5517 ^ v5490)
  t168 = (v5524 * v5479)
  t169 = (v5531 ^ v3481)
  t170 = (v5542 - v5471)
  t171 = (v5558 + v5535)
  t172 = (v5535 - v5471)
  t173 = (v5584 + v5576)
  t174 = concat(extract<63:8>(v5515), 0xf0)
  t175 = (v5670 - v5662)
  t176 = (v5662 + v5420)
  t177 = (v5560 + v5741)
  t178 = (v5649 - v5471)
  t179 = (v5825 + v5817)
  t180 = (v5341 + v5868)
  t181 = (v5932 + v5956)
  t182 = (v5998 + v5849)
  t183 = (v6000 + 0x7452a)
  t184 = (v6055 - v6062)
  t185 = (v6072 + v6064)
  t186 = (v6110 - v6117)
  t187 = (v6127 + v6119)
  t188 = (v6141 * v6062)
  t189 = -(v6062)
  t190 = (v6173 + v4360)
  t191 = (v6285 ^ v4347)
  t192 = (v6313 * v6306)
  t193 = (v6306 - v4362)
  t194 = (v6342 * v6293)
  t195 = (v6348 + v6344)
  t196 = (v6419 * v6393)
  t197 = (v6449 * v6451)
  t198 = (v6299 * v6459)
  t199 = (v6453 - v6471)
  t200 = (v6459 - v6467)
  t201 = (v6501 - v6467)
  t202 = (v6541 + v6549)
  t203 = (v6643 * v6293)
  t204 = (v6730 ^ v6757)
  t205 = (v6749 ^ v6757)
  t206 = (v6833 - v6825)
  t207 = (v6868 + v6860)
  t208 = (v6759 - v6825)
  t209 = (v6923 + v6915)
  t210 = (v6986 + v6978)
  t211 = (v7019 + v7011)
  t212 = (v7043 + v7035)
  t213 = (v6766 - v6825)
  t214 = (v6645 + v4319)
  t215 = (v7374 + v7366)
  t216 = (v7376 + v6008)
  t217 = (v7661 ^ v7657)
  t218 = (v7663 * v7657)
  t219 = (v7674 >> 0x3c)
  t220 = (v7683 >> 0x26)
  t221 = zext<?>(v7694)
  t222 = (v7687 >> (zext<64>(extract<7:0>(v7676)) & 0x3f))
  t223 = (v7706 ^ v7704)
  t224 = (v7708 * v7704)
  t225 = (v7719 >> 0x3c)
  t226 = (v7728 >> 0x26)
  t227 = zext<?>(v7739)
  t228 = (v7732 >> (zext<64>(extract<7:0>(v7721)) & 0x3f))
  t229 = (v7697 ^ v7670)
  t230 = (v7749 * v7657)
  t231 = (v7742 ^ v7715)
  t232 = (v7760 * v7704)
  t233 = (v7767 ^ v7756)
  t234 = (v7778 ^ v7771)
  t235 = concat(0x0, ((v7792 == 0) ? 0x1 : 0x0))
  t236 = (v7831 ^ v7818)
  t237 = (v7833 * v7818)
  t238 = (v7844 >> 0x3c)
  t239 = (v7853 >> 0x26)
  t240 = zext<?>(v7868)
  t241 = (v7861 >> (zext<64>(extract<7:0>(v7846)) & 0x3f))
  t242 = (v7871 ^ v7840)
  t243 = (v7878 * v7818)
  t244 = (v7885 ^ v7756)
  t245 = (v7907 ^ v7900)
  t246 = concat(0x0, ((v7921 == 0) ? 0x1 : 0x0))
  t247 = (v7949 ^ v7947)
  t248 = (v7951 * v7947)
  t249 = (v7962 >> 0x3c)
  t250 = (v7971 >> 0x26)
  t251 = zext<?>(v7982)
  t252 = (v7975 >> (zext<64>(extract<7:0>(v7964)) & 0x3f))
  t253 = (v7985 ^ v7958)
  t254 = (v7992 * v7947)
  t255 = (v7999 ^ v7756)
  t256 = concat(0x0, ((v8032 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((v8032 == 0) ? 0x1 : 0x0))
  t258 = (v8064 ^ v8062)
  t259 = (v8068 * v8062)
  t260 = (v8079 >> 0x3c)
  t261 = (v8105 >> 0x20)
  t262 = zext<?>(v8116)
  t263 = (v8109 >> (zext<64>(extract<7:0>(v8081)) & 0x3f))
  t264 = (v8119 ^ v8075)
  t265 = (v8126 * v8062)
  t266 = (v8139 ^ v8137)
  t267 = (v8143 * v8137)
  t268 = (v8154 >> 0x3c)
  t269 = (v8163 >> 0x20)
  t270 = zext<?>(v8176)
  t271 = (v8169 >> (zext<64>(extract<7:0>(v8156)) & 0x3f))
  t272 = (v8179 ^ v8150)
  t273 = (v8186 * v8137)
  t274 = (v8193 ^ v8133)
  t275 = (v8204 ^ v8197)
  t276 = (v8215 ^ v8213)
  t277 = (v8228 * v8213)
  t278 = (v8239 >> 0x3c)
  t279 = (v8248 >> 0x20)
  t280 = zext<?>(v8263)
  t281 = (v8256 >> (zext<64>(extract<7:0>(v8241)) & 0x3f))
  t282 = (v8266 ^ v8235)
  t283 = (v8273 * v8213)
  t284 = (v8280 ^ v8133)
  t285 = (v8304 ^ v8284)
  t286 = (v8306 | v8206)
  t287 = concat(extract<63:8>(v8206), ((v8327 == 1) ? 0x1 : 0x0))
  t288 = (v8344 ^ v8342)
  t289 = (v8346 * v8342)
  t290 = (v8357 >> 0x3c)
  t291 = (v8366 >> 0x20)
  t292 = zext<?>(v8377)
  t293 = (v8370 >> (zext<64>(extract<7:0>(v8359)) & 0x3f))
  t294 = (v8380 ^ v8353)
  t295 = (v8387 * v8342)
  t296 = concat(0x0, (0x1 & ((v8327 == 1) ? 0x1 : 0x0)))
  t297 = (v8394 ^ v8291)
  t298 = (v8412 ^ v8405)
  t299 = concat(0x0, ((v8419 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v8437)
  t301 = zext<?>(v8440)
  t302 = (v8463 ^ v8461)
  t303 = (v8467 * v8461)
  t304 = (v8478 >> 0x3c)
  t305 = (v8506 >> 0x22)
  t306 = zext<?>(v8519)
  t307 = (v8512 >> (zext<64>(extract<7:0>(v8480)) & 0x3f))
  t308 = (v8522 ^ v8474)
  t309 = (v8529 * v8461)
  t310 = (v8542 ^ v8540)
  t311 = (v8546 * v8540)
  t312 = (v8557 >> 0x3c)
  t313 = (v8566 >> 0x22)
  t314 = zext<?>(v8577)
  t315 = (v8570 >> (zext<64>(extract<7:0>(v8559)) & 0x3f))
  t316 = (v8580 ^ v8553)
  t317 = (v8587 * v8540)
  t318 = (v8536 ^ v8594)
  t319 = (v8605 ^ v8598)
  t320 = (v8616 ^ v8614)
  t321 = (v8631 * v8614)
  t322 = (v8642 >> 0x3c)
  t323 = (v8651 >> 0x22)
  t324 = zext<?>(v8666)
  t325 = (v8659 >> (zext<64>(extract<7:0>(v8644)) & 0x3f))
  t326 = (v8669 ^ v8638)
  t327 = (v8676 * v8614)
  t328 = (v8683 ^ v8594)
  t329 = (v8705 ^ v8687)
  t330 = (v8707 | v8607)
  t331 = concat(0xac4eb4d6631bb2, ((v8732 == 1) ? 0x1 : 0x0))
  t332 = (v8749 ^ v8747)
  t333 = (v8751 * v8747)
  t334 = (v8762 >> 0x3c)
  t335 = (v8771 >> 0x22)
  t336 = zext<?>(v8782)
  t337 = (v8775 >> (zext<64>(extract<7:0>(v8764)) & 0x3f))
  t338 = (v8785 ^ v8758)
  t339 = (v8792 * v8747)
  t340 = concat(0xac4eb4d6631bb2, (((v8732 == 1) ? 0x1 : 0x0) & 0x1))
  t341 = (v8799 ^ v8594)
  t342 = (v8817 ^ v8810)
  t343 = concat(0x0, ((v8824 == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v8842)
  t345 = zext<?>(v8845)
  t346 = (v8868 ^ v8866)
  t347 = (v8870 * v8866)
  t348 = (v8881 >> 0x3c)
  t349 = (v8918 >> 0x20)
  t350 = zext<?>(v8929)
  t351 = (v8922 >> (zext<64>(extract<7:0>(v8883)) & 0x3f))
  t352 = (v8932 ^ v8877)
  t353 = (v8939 * v8866)
  t354 = (v8952 ^ v8950)
  t355 = (v8954 * v8950)
  t356 = (v8965 >> 0x3c)
  t357 = (v8974 >> 0x20)
  t358 = zext<?>(v8985)
  t359 = (v8978 >> (zext<64>(extract<7:0>(v8967)) & 0x3f))
  t360 = (v8988 ^ v8961)
  t361 = (v8995 * v8950)
  t362 = (v9002 ^ v8946)
  t363 = (v9013 ^ v9006)
  t364 = (v9024 ^ v9022)
  t365 = (v9037 * v9022)
  t366 = (v9048 >> 0x3c)
  t367 = (v9057 >> 0x20)
  t368 = zext<?>(v9072)
  t369 = (v9065 >> (zext<64>(extract<7:0>(v9050)) & 0x3f))
  t370 = (v9075 ^ v9044)
  t371 = (v9082 * v9022)
  t372 = (v9089 ^ v8946)
  t373 = (v9100 ^ v9093)
  t374 = (v9102 | v9015)
  t375 = concat(extract<63:8>(v9015), ((v9125 == 1) ? 0x1 : 0x0))
  t376 = (v8864 ^ v9129)
  t377 = (v9131 * v9129)
  t378 = (v9142 >> 0x3c)
  t379 = (v9151 >> 0x20)
  t380 = zext<?>(v9162)
  t381 = (v9155 >> (zext<64>(extract<7:0>(v9144)) & 0x3f))
  t382 = (v9165 ^ v9138)
  t383 = (v9172 * v9129)
  t384 = concat(extract<63:8>(v9015), (((v9125 == 1) ? 0x1 : 0x0) & 0x1))
  t385 = (v9179 ^ v8946)
  t386 = concat(0x0, ((v9205 == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v9212)
  t388 = zext<?>(v9215)
  t389 = (v9249 | v9236)
  t390 = (v9251 | v7805)
  t391 = (v9258 | v7934)
  t392 = (v9285 | v9272)
  t393 = (v9265 | v9287)
  t394 = (v9336 | v9223)
  t395 = (v9338 | v9356)
  t396 = (v9358 | v9305)
  t397 = (v9383 * v9365)
  t398 = (v9389 + v9385)
  t399 = (v9391 * v6430)
  t400 = zext<?>(v9509)
  t401 = (0x35 + v9582)
  t402 = (v9586 & v9584)
  t403 = (v9595 >> 0x29)
  t404 = zext<?>(v9612)
  t405 = (v9613 << 0x29)
  t406 = (v9588 - v9628)
  t407 = (v9630 + v9621)
  t408 = (v9823 ^ v9821)
  t409 = (v9825 * v9821)
  t410 = (v9836 >> 0x3c)
  t411 = (v9845 >> 0x26)
  t412 = zext<?>(v9856)
  t413 = (v9849 >> (zext<64>(extract<7:0>(v9838)) & 0x3f))
  t414 = (v9859 ^ v9832)
  t415 = (v9874 * v9821)
  t416 = (v9881 ^ v7756)
  t417 = (v9903 + v9885)
  t418 = (v9920 | v7787)
  t419 = concat(0x0, ((v9927 == 1) ? 0x1 : 0x0))
  t420 = (v9933 ^ v9931)
  t421 = (v9935 * v9931)
  t422 = (v9946 >> 0x3c)
  t423 = concat(extract<63:8>(v9857), 0xe0)
  t424 = (v9955 >> 0x20)
  t425 = zext<?>(v9966)
  t426 = (v9959 >> (zext<64>(extract<7:0>(v9948)) & 0x3f))
  t427 = zext<?>(v9991)
  t428 = (v9969 ^ v9942)
  t429 = (v10010 * v9931)
  t430 = (v10017 ^ v8133)
  t431 = (v9905 * v9992)
  t432 = (v10032 - v10028)
  t433 = (v10042 + v10028)
  t434 = (v10054 - v10046)
  t435 = (v10064 + v10056)
  t436 = (v10066 * v9356)
  t437 = (v10074 + v10046)
  t438 = (v9582 ^ v10086)
  t439 = (v10088 * v10086)
  t440 = (v10099 >> 0x3c)
  t441 = concat(extract<63:8>(v10056), 0x22)
  t442 = (v10108 >> 0x22)
  t443 = zext<?>(v10119)
  t444 = (v10112 >> (zext<64>(extract<7:0>(v10101)) & 0x3f))
  t445 = (v10129 - v10078)
  t446 = (v10122 ^ v10095)
  t447 = (v10143 * v10086)
  t448 = (v10150 ^ v8594)
  t449 = (v10154 - v10078)
  t450 = (v10161 - v10139)
  t451 = (v10177 + v10169)
  t452 = (v10179 * v8846)
  t453 = (v10193 ^ v10191)
  t454 = (v10195 * v10191)
  t455 = (v10206 >> 0x3c)
  t456 = concat(extract<63:8>(v10202), 0x20)
  t457 = (v10215 >> 0x20)
  t458 = zext<?>(v10228)
  t459 = (v10221 >> (zext<64>(extract<7:0>(v10208)) & 0x3f))
  t460 = (v10231 ^ v10217)
  t461 = (v10238 * v10191)
  t462 = (v10245 ^ v8946)
  t463 = (v10139 + v10187)
  t464 = (v10256 + v10078)
  t465 = (v10249 - v10078)
  t466 = (v10266 - v10139)
  t467 = (v10274 - v10187)
  t468 = (v10290 - v10258)
  t469 = (v10282 - v10302)
  t470 = (v10314 + v10306)
  t471 = (v10258 + v9414)
  t472 = (v10324 + v10302)
  t473 = (v10340 + v10332)
  t474 = (v10316 * v10350)
  t475 = (v10342 + v10352)
  t476 = (v9427 - v10386)
  t477 = (v10403 + v10411)
  t478 = concat(extract<63:8>(v10306), 0x0)
  t479 = (v10432 | v8322)
  t480 = concat(extract<63:8>(v10434), ((v10439 == 0) ? 0x1 : 0x0))
  t481 = concat(extract<63:8>(v10434), (((v10439 == 0) ? 0x1 : 0x0) & 0x6c))
  t482 = zext<?>(v10458)
  t483 = (v10459 | v9287)
  t484 = (v10468 * v10413)
  t485 = zext<?>(v10495)
  t486 = (v10496 - v10386)
  t487 = (v10503 - v10470)
  t488 = (v10511 + v10411)
  t489 = (v10413 - v10470)
  t490 = (v10470 + v10386)
  t491 = (v10527 - v10545)
  t492 = (v10535 + v10545)
  t493 = (v10565 + v10557)
  t494 = (v10549 * v10350)
  t495 = (v10567 + v10577)
  t496 = (v10591 - v10589)
  t497 = (v10601 * v10593)
  t498 = (v10607 - v10589)
  t499 = (v10589 + v10603)
  t500 = (v10609 - v10603)
  t501 = (v10593 - v10603)
  t502 = (v10617 + v10641)
  t503 = (v10633 - v10641)
  t504 = (v10653 * v10575)
  t505 = (v10493 >> 0x2)
  t506 = (v10661 + v10645)
  t507 = (v10697 - v10682)
  t508 = (v10725 * v10699)
  t509 = (v10732 + v10682)
  t510 = (v10754 | v8441)
  t511 = (v10815 - v10817)
  t512 = (v10836 | v8727)
  t513 = concat(extract<63:8>(v10736), ((v10843 == 0) ? 0x1 : 0x0))
  t514 = concat(extract<63:8>(v10736), (((v10843 == 0) ? 0x1 : 0x0) & 0x6c))
  t515 = zext<?>(v10932)
  t516 = (v10933 | v10799)
  t517 = (v10935 * v10819)
  t518 = (v10942 + v10817)
  t519 = (v10965 * v9365)
  t520 = (v10971 + v10967)
  t521 = (v10973 * v7659)
  t522 = (v11007 ^ v10813)
  t523 = (v10461 * v11026)
  t524 = (v11038 - v11034)
  t525 = (v11026 - v11034)
  t526 = (v11046 + v11066)
  t527 = (v11056 - v11066)
  t528 = (v11078 * v11086)
  t529 = (v11088 + v11070)
  t530 = (v11111 + v9885)
  t531 = (v11113 * v11121)
  t532 = (v10021 - v11123)
  t533 = (v11135 + v11127)
  t534 = (v11123 + v9414)
  t535 = (v11153 + v11145)
  t536 = (v11137 * v11163)
  t537 = (v11155 + v11165)
  t538 = (v11188 * v11121)
  t539 = (v11194 * v11121)
  t540 = (v11200 + v11196)
  t541 = (v11196 - v11210)
  t542 = (v11222 + v11214)
  t543 = (v11224 * v11163)
  t544 = (v11214 - v11232)
  t545 = (v11244 + v11236)
  t546 = (v11246 * v9287)
  t547 = (v11236 - v11254)
  t548 = (v11266 + v11258)
  t549 = (v11258 - v11276)
  t550 = (v11288 + v11280)
  t551 = (v11290 * v11086)
  t552 = (v11190 + v9444)
  t553 = (v11302 + v11210)
  t554 = (v11310 + v11232)
  t555 = (v11318 + v11254)
  t556 = (v11326 + v11276)
  t557 = (v11334 + v11298)
  t558 = (v11350 + v11342)
  t559 = (v11352 + v10845)
  t560 = zext<?>(v11568)
  t561 = (v11452 * v11575)
  t562 = (v11581 >> 0x20)
  t563 = (v11590 >> 0x3c)
  t564 = (v11583 >> (zext<64>(extract<7:0>(v11592)) & 0x3f))
  t565 = (v11599 ^ v11577)
  t566 = (v11606 * v11575)
  t567 = (v11613 ^ v11571)
  t568 = (v11566 << 0x2)
  t569 = (v11631 * v11617)
  t570 = (v11637 ^ v11633)
  t571 = concat(extract<63:8>(v11639), 0x0)
  t572 = concat(extract<63:8>(v11639), 0x8)
  t573 = extract<63:56>(v2048)
  t574 = extract<55:48>(v2048)
  t575 = extract<47:40>(v2048)
  t576 = extract<39:32>(v2048)
  t577 = extract<31:24>(v2048)
  t578 = extract<23:16>(v2048)
  t579 = extract<15:8>(v2048)
  t580 = extract<63:56>(v2050)
  t581 = extract<55:48>(v2050)
  t582 = extract<47:40>(v2050)
  t583 = extract<39:32>(v2050)
  t584 = extract<31:24>(v2050)
  t585 = extract<23:16>(v2050)
  t586 = extract<15:8>(v2050)
  t587 = extract<63:56>(v2054)
  t588 = extract<55:48>(v2054)
  t589 = extract<47:40>(v2054)
  t590 = extract<39:32>(v2054)
  t591 = extract<31:24>(v2054)
  t592 = extract<23:16>(v2054)
  t593 = extract<15:8>(v2054)
  t594 = extract<63:56>(v2058)
  t595 = extract<55:48>(v2058)
  t596 = extract<47:40>(v2058)
  t597 = extract<39:32>(v2058)
  t598 = extract<31:24>(v2058)
  t599 = extract<23:16>(v2058)
  t600 = extract<15:8>(v2058)
  t601 = extract<63:56>(v2056)
  t602 = extract<55:48>(v2056)
  t603 = extract<47:40>(v2056)
  t604 = extract<39:32>(v2056)
  t605 = extract<31:24>(v2056)
  t606 = extract<23:16>(v2056)
  t607 = extract<15:8>(v2056)
  t608 = extract<63:56>(v2051)
  t609 = extract<55:48>(v2051)
  t610 = extract<47:40>(v2051)
  t611 = extract<39:32>(v2051)
  t612 = extract<31:24>(v2051)
  t613 = extract<23:16>(v2051)
  t614 = extract<15:8>(v2051)
  t615 = extract<63:56>(v2053)
  t616 = extract<55:48>(v2053)
  t617 = extract<47:40>(v2053)
  t618 = extract<39:32>(v2053)
  t619 = extract<31:24>(v2053)
  t620 = extract<23:16>(v2053)
  t621 = extract<15:8>(v2053)
  t622 = extract<63:56>(v2055)
  t623 = extract<55:48>(v2055)
  t624 = extract<47:40>(v2055)
  t625 = extract<39:32>(v2055)
  t626 = extract<31:24>(v2055)
  t627 = extract<23:16>(v2055)
  t628 = extract<15:8>(v2055)
  t629 = extract<63:56>(v2057)
  t630 = extract<55:48>(v2057)
  t631 = extract<47:40>(v2057)
  t632 = extract<39:32>(v2057)
  t633 = extract<31:24>(v2057)
  t634 = extract<23:16>(v2057)
  t635 = extract<15:8>(v2057)
  t636 = extract<63:56>(v2403)
  t637 = extract<55:48>(v2403)
  t638 = extract<47:40>(v2403)
  t639 = extract<39:32>(v2403)
  t640 = extract<31:24>(v2403)
  t641 = extract<23:16>(v2403)
  t642 = extract<15:8>(v2403)
  t643 = extract<63:56>(v2059)
  t644 = extract<55:48>(v2059)
  t645 = extract<47:40>(v2059)
  t646 = extract<39:32>(v2059)
  t647 = extract<31:24>(v2059)
  t648 = extract<23:16>(v2059)
  t649 = extract<15:8>(v2059)
  t650 = extract<63:56>(v2049)
  t651 = extract<55:48>(v2049)
  t652 = extract<47:40>(v2049)
  t653 = extract<39:32>(v2049)
  t654 = extract<31:24>(v2049)
  t655 = extract<23:16>(v2049)
  t656 = extract<15:8>(v2049)
  t657 = extract<31:0>(v2942)
  t658 = extract<31:0>(v3015)
  t659 = extract<63:56>(v3081)
  t660 = extract<55:48>(v3081)
  t661 = extract<47:40>(v3081)
  t662 = extract<39:32>(v3081)
  t663 = extract<31:24>(v3081)
  t664 = extract<23:16>(v3081)
  t665 = extract<15:8>(v3081)
  t666 = extract<63:56>(v2927)
  t667 = extract<55:48>(v2927)
  t668 = extract<47:40>(v2927)
  t669 = extract<39:32>(v2927)
  t670 = extract<31:24>(v2927)
  t671 = extract<23:16>(v2927)
  t672 = extract<15:8>(v2927)
  t673 = extract<31:0>(v3140)
  t674 = extract<63:56>(v3050)
  t675 = extract<55:48>(v3050)
  t676 = extract<47:40>(v3050)
  t677 = extract<39:32>(v3050)
  t678 = extract<31:24>(v3050)
  t679 = extract<23:16>(v3050)
  t680 = extract<15:8>(v3050)
  t681 = extract<63:56>(v3210)
  t682 = extract<55:48>(v3210)
  t683 = extract<47:40>(v3210)
  t684 = extract<39:32>(v3210)
  t685 = extract<31:24>(v3210)
  t686 = extract<23:16>(v3210)
  t687 = extract<15:8>(v3210)
  t688 = extract<31:0>(v3258)
  t689 = (v3297 - v3304)
  t690 = extract<31:0>(v3373)
  t691 = extract<31:0>(v3446)
  t692 = extract<63:56>(v3356)
  t693 = extract<55:48>(v3356)
  t694 = extract<47:40>(v3356)
  t695 = extract<39:32>(v3356)
  t696 = extract<31:24>(v3356)
  t697 = extract<23:16>(v3356)
  t698 = extract<15:8>(v3356)
  t699 = extract<31:0>(v3529)
  t700 = extract<63:56>(v3481)
  t701 = extract<55:48>(v3481)
  t702 = extract<47:40>(v3481)
  t703 = extract<39:32>(v3481)
  t704 = extract<31:24>(v3481)
  t705 = extract<23:16>(v3481)
  t706 = extract<15:8>(v3481)
  t707 = extract<31:0>(v3645)
  t708 = (v3691 - v3698)
  t709 = extract<63:56>(v4278)
  t710 = extract<55:48>(v4278)
  t711 = extract<47:40>(v4278)
  t712 = extract<39:32>(v4278)
  t713 = extract<31:24>(v4278)
  t714 = extract<23:16>(v4278)
  t715 = extract<15:8>(v4278)
  t716 = extract<63:56>(v4306)
  t717 = extract<55:48>(v4306)
  t718 = extract<47:40>(v4306)
  t719 = extract<39:32>(v4306)
  t720 = extract<31:24>(v4306)
  t721 = extract<23:16>(v4306)
  t722 = extract<15:8>(v4306)
  t723 = extract<63:56>(v4347)
  t724 = extract<55:48>(v4347)
  t725 = extract<47:40>(v4347)
  t726 = extract<39:32>(v4347)
  t727 = extract<31:24>(v4347)
  t728 = extract<23:16>(v4347)
  t729 = extract<15:8>(v4347)
  t730 = extract<63:56>(v4362)
  t731 = extract<55:48>(v4362)
  t732 = extract<47:40>(v4362)
  t733 = extract<39:32>(v4362)
  t734 = extract<31:24>(v4362)
  t735 = extract<23:16>(v4362)
  t736 = extract<15:8>(v4362)
  t737 = extract<31:0>(v4770)
  t738 = extract<31:0>(v4856)
  t739 = extract<31:0>(v4929)
  t740 = extract<63:56>(v4360)
  t741 = extract<55:48>(v4360)
  t742 = extract<47:40>(v4360)
  t743 = extract<39:32>(v4360)
  t744 = extract<31:24>(v4360)
  t745 = extract<23:16>(v4360)
  t746 = extract<15:8>(v4360)
  t747 = extract<31:0>(v5012)
  t748 = extract<31:0>(v5100)
  t749 = (v5139 - v5146)
  t750 = (extract<31:0>(v5158) & extract<31:0>(v5081))
  t751 = extract<63:56>(v5161)
  t752 = extract<55:48>(v5161)
  t753 = extract<47:40>(v5161)
  t754 = extract<39:32>(v5161)
  t755 = extract<31:24>(v5160)
  t756 = extract<23:16>(v5160)
  t757 = extract<15:8>(v5160)
  t758 = extract<63:56>(v5270)
  t759 = extract<55:48>(v5270)
  t760 = extract<47:40>(v5270)
  t761 = extract<39:32>(v5270)
  t762 = extract<31:24>(v5270)
  t763 = extract<23:16>(v5270)
  t764 = extract<15:8>(v5270)
  t765 = extract<63:56>(v5303)
  t766 = extract<55:48>(v5303)
  t767 = extract<47:40>(v5303)
  t768 = extract<39:32>(v5303)
  t769 = extract<31:24>(v5303)
  t770 = extract<23:16>(v5303)
  t771 = extract<15:8>(v5303)
  t772 = extract<31:0>(v5364)
  t773 = extract<63:56>(v5430)
  t774 = extract<55:48>(v5430)
  t775 = extract<47:40>(v5430)
  t776 = extract<39:32>(v5430)
  t777 = extract<31:24>(v5430)
  t778 = extract<23:16>(v5430)
  t779 = extract<15:8>(v5430)
  t780 = extract<31:0>(v5496)
  t781 = extract<63:56>(v5749)
  t782 = extract<55:48>(v5749)
  t783 = extract<47:40>(v5749)
  t784 = extract<39:32>(v5749)
  t785 = extract<31:24>(v5749)
  t786 = extract<23:16>(v5749)
  t787 = extract<15:8>(v5749)
  t788 = extract<63:56>(v6008)
  t789 = extract<55:48>(v6008)
  t790 = extract<47:40>(v6008)
  t791 = extract<39:32>(v6008)
  t792 = extract<31:24>(v6008)
  t793 = extract<23:16>(v6008)
  t794 = extract<15:8>(v6008)
  t795 = extract<63:56>(v5990)
  t796 = extract<55:48>(v5990)
  t797 = extract<47:40>(v5990)
  t798 = extract<39:32>(v5990)
  t799 = extract<31:24>(v5990)
  t800 = extract<23:16>(v5990)
  t801 = extract<15:8>(v5990)
  t802 = extract<63:56>(v6253)
  t803 = extract<55:48>(v6253)
  t804 = extract<47:40>(v6253)
  t805 = extract<39:32>(v6253)
  t806 = extract<31:24>(v6253)
  t807 = extract<23:16>(v6253)
  t808 = extract<15:8>(v6253)
  t809 = extract<63:56>(v6315)
  t810 = extract<55:48>(v6315)
  t811 = extract<47:40>(v6315)
  t812 = extract<39:32>(v6315)
  t813 = extract<31:24>(v6315)
  t814 = extract<23:16>(v6315)
  t815 = extract<15:8>(v6315)
  t816 = extract<63:56>(v6430)
  t817 = extract<55:48>(v6430)
  t818 = extract<47:40>(v6430)
  t819 = extract<39:32>(v6430)
  t820 = extract<31:24>(v6430)
  t821 = extract<23:16>(v6430)
  t822 = extract<15:8>(v6430)
  t823 = extract<63:56>(v6599)
  t824 = extract<55:48>(v6599)
  t825 = extract<47:40>(v6599)
  t826 = extract<39:32>(v6599)
  t827 = extract<31:24>(v6599)
  t828 = extract<23:16>(v6599)
  t829 = extract<15:8>(v6599)
  t830 = extract<63:56>(v6825)
  t831 = extract<55:48>(v6825)
  t832 = extract<47:40>(v6825)
  t833 = extract<39:32>(v6825)
  t834 = extract<31:24>(v6825)
  t835 = extract<23:16>(v6825)
  t836 = extract<15:8>(v6825)
  t837 = extract<63:56>(v7198)
  t838 = extract<55:48>(v7198)
  t839 = extract<47:40>(v7198)
  t840 = extract<39:32>(v7198)
  t841 = extract<31:24>(v7198)
  t842 = extract<23:16>(v7198)
  t843 = extract<15:8>(v7198)
  t844 = extract<63:56>(v7247)
  t845 = extract<55:48>(v7247)
  t846 = extract<47:40>(v7247)
  t847 = extract<39:32>(v7247)
  t848 = extract<31:24>(v7247)
  t849 = extract<23:16>(v7247)
  t850 = extract<15:8>(v7247)
  t851 = extract<63:56>(v7400)
  t852 = extract<55:48>(v7400)
  t853 = extract<47:40>(v7400)
  t854 = extract<39:32>(v7400)
  t855 = extract<31:24>(v7400)
  t856 = extract<23:16>(v7400)
  t857 = extract<15:8>(v7400)
  t858 = extract<31:0>(v7676)
  t859 = extract<31:0>(v7721)
  t860 = extract<63:56>(v7787)
  t861 = extract<55:48>(v7787)
  t862 = extract<47:40>(v7787)
  t863 = extract<39:32>(v7787)
  t864 = extract<31:24>(v7787)
  t865 = extract<23:16>(v7787)
  t866 = extract<15:8>(v7787)
  t867 = extract<63:56>(v7659)
  t868 = extract<55:48>(v7659)
  t869 = extract<47:40>(v7659)
  t870 = extract<39:32>(v7659)
  t871 = extract<31:24>(v7659)
  t872 = extract<23:16>(v7659)
  t873 = extract<15:8>(v7659)
  t874 = extract<31:0>(v7846)
  t875 = extract<63:56>(v7756)
  t876 = extract<55:48>(v7756)
  t877 = extract<47:40>(v7756)
  t878 = extract<39:32>(v7756)
  t879 = extract<31:24>(v7756)
  t880 = extract<23:16>(v7756)
  t881 = extract<15:8>(v7756)
  t882 = extract<63:56>(v7916)
  t883 = extract<55:48>(v7916)
  t884 = extract<47:40>(v7916)
  t885 = extract<39:32>(v7916)
  t886 = extract<31:24>(v7916)
  t887 = extract<23:16>(v7916)
  t888 = extract<15:8>(v7916)
  t889 = extract<31:0>(v7964)
  t890 = (v8003 - v8010)
  t891 = extract<31:0>(v8081)
  t892 = extract<31:0>(v8156)
  t893 = extract<63:56>(v8141)
  t894 = extract<55:48>(v8141)
  t895 = extract<47:40>(v8141)
  t896 = extract<39:32>(v8141)
  t897 = extract<31:24>(v8141)
  t898 = extract<23:16>(v8141)
  t899 = extract<15:8>(v8141)
  t900 = extract<31:0>(v8241)
  t901 = extract<63:56>(v8133)
  t902 = extract<55:48>(v8133)
  t903 = extract<47:40>(v8133)
  t904 = extract<39:32>(v8133)
  t905 = extract<31:24>(v8133)
  t906 = extract<23:16>(v8133)
  t907 = extract<15:8>(v8133)
  t908 = extract<63:56>(v8322)
  t909 = extract<55:48>(v8322)
  t910 = extract<47:40>(v8322)
  t911 = extract<39:32>(v8322)
  t912 = extract<31:24>(v8322)
  t913 = extract<23:16>(v8322)
  t914 = extract<15:8>(v8322)
  t915 = extract<31:0>(v8359)
  t916 = extract<63:56>(v8414)
  t917 = extract<55:48>(v8414)
  t918 = extract<47:40>(v8414)
  t919 = extract<39:32>(v8414)
  t920 = extract<31:24>(v8414)
  t921 = extract<23:16>(v8414)
  t922 = extract<15:8>(v8414)
  t923 = (0x1 & ((v8327 == 1) ? 0x1 : 0x0))
  t924 = zext<?>(v8436)
  t925 = (extract<31:0>(v8434) & v8437)
  t926 = extract<63:56>(v8441)
  t927 = extract<55:48>(v8441)
  t928 = extract<47:40>(v8441)
  t929 = extract<39:32>(v8441)
  t930 = extract<31:24>(v8440)
  t931 = extract<23:16>(v8440)
  t932 = extract<15:8>(v8440)
  t933 = extract<31:0>(v8480)
  t934 = extract<31:0>(v8559)
  t935 = extract<63:56>(v8544)
  t936 = extract<55:48>(v8544)
  t937 = extract<47:40>(v8544)
  t938 = extract<39:32>(v8544)
  t939 = extract<31:24>(v8544)
  t940 = extract<23:16>(v8544)
  t941 = extract<15:8>(v8544)
  t942 = extract<31:0>(v8644)
  t943 = extract<63:56>(v8594)
  t944 = extract<55:48>(v8594)
  t945 = extract<47:40>(v8594)
  t946 = extract<39:32>(v8594)
  t947 = extract<31:24>(v8594)
  t948 = extract<23:16>(v8594)
  t949 = extract<15:8>(v8594)
  t950 = extract<63:56>(v8727)
  t951 = extract<55:48>(v8727)
  t952 = extract<47:40>(v8727)
  t953 = extract<39:32>(v8727)
  t954 = extract<31:24>(v8727)
  t955 = extract<23:16>(v8727)
  t956 = extract<15:8>(v8727)
  t957 = extract<31:0>(v8764)
  t958 = extract<63:56>(v8819)
  t959 = extract<55:48>(v8819)
  t960 = extract<47:40>(v8819)
  t961 = extract<39:32>(v8819)
  t962 = extract<31:24>(v8819)
  t963 = extract<23:16>(v8819)
  t964 = extract<15:8>(v8819)
  t965 = (((v8732 == 1) ? 0x1 : 0x0) & 0x1)
  t966 = zext<?>(v8841)
  t967 = (extract<31:0>(v8839) & v8842)
  t968 = extract<63:56>(v8846)
  t969 = extract<55:48>(v8846)
  t970 = extract<47:40>(v8846)
  t971 = extract<39:32>(v8846)
  t972 = extract<31:24>(v8845)
  t973 = extract<23:16>(v8845)
  t974 = extract<15:8>(v8845)
  t975 = extract<31:0>(v8883)
  t976 = extract<31:0>(v8967)
  t977 = extract<63:56>(v8864)
  t978 = extract<55:48>(v8864)
  t979 = extract<47:40>(v8864)
  t980 = extract<39:32>(v8864)
  t981 = extract<31:24>(v8864)
  t982 = extract<23:16>(v8864)
  t983 = extract<15:8>(v8864)
  t984 = extract<31:0>(v9050)
  t985 = extract<31:0>(v9144)
  t986 = (v9190 - v9197)
  t987 = (((v9125 == 1) ? 0x1 : 0x0) & 0x1)
  t988 = zext<?>(v9211)
  t989 = (extract<31:0>(v9209) & v9212)
  t990 = extract<63:56>(v9216)
  t991 = extract<55:48>(v9216)
  t992 = extract<47:40>(v9216)
  t993 = extract<39:32>(v9216)
  t994 = extract<31:24>(v9215)
  t995 = extract<23:16>(v9215)
  t996 = extract<15:8>(v9215)
  t997 = extract<63:56>(v9287)
  t998 = extract<55:48>(v9287)
  t999 = extract<47:40>(v9287)
  t1000 = extract<39:32>(v9287)
  t1001 = extract<31:24>(v9287)
  t1002 = extract<23:16>(v9287)
  t1003 = extract<15:8>(v9287)
  t1004 = extract<63:56>(v9305)
  t1005 = extract<55:48>(v9305)
  t1006 = extract<47:40>(v9305)
  t1007 = extract<39:32>(v9305)
  t1008 = extract<31:24>(v9305)
  t1009 = extract<23:16>(v9305)
  t1010 = extract<15:8>(v9305)
  t1011 = extract<63:56>(v9338)
  t1012 = extract<55:48>(v9338)
  t1013 = extract<47:40>(v9338)
  t1014 = extract<39:32>(v9338)
  t1015 = extract<31:24>(v9338)
  t1016 = extract<23:16>(v9338)
  t1017 = extract<15:8>(v9338)
  t1018 = extract<63:56>(v9365)
  t1019 = extract<55:48>(v9365)
  t1020 = extract<47:40>(v9365)
  t1021 = extract<39:32>(v9365)
  t1022 = extract<31:24>(v9365)
  t1023 = extract<23:16>(v9365)
  t1024 = extract<15:8>(v9365)
  t1025 = extract<63:56>(v9399)
  t1026 = extract<55:48>(v9399)
  t1027 = extract<47:40>(v9399)
  t1028 = extract<39:32>(v9399)
  t1029 = extract<31:24>(v9399)
  t1030 = extract<23:16>(v9399)
  t1031 = extract<15:8>(v9399)
  t1032 = extract<63:56>(v9414)
  t1033 = extract<55:48>(v9414)
  t1034 = extract<47:40>(v9414)
  t1035 = extract<39:32>(v9414)
  t1036 = extract<31:24>(v9414)
  t1037 = extract<23:16>(v9414)
  t1038 = extract<15:8>(v9414)
  t1039 = extract<63:56>(v9431)
  t1040 = extract<55:48>(v9431)
  t1041 = extract<47:40>(v9431)
  t1042 = extract<39:32>(v9431)
  t1043 = extract<31:24>(v9431)
  t1044 = extract<23:16>(v9431)
  t1045 = extract<15:8>(v9431)
  t1046 = extract<63:56>(v9457)
  t1047 = extract<55:48>(v9457)
  t1048 = extract<47:40>(v9457)
  t1049 = extract<39:32>(v9457)
  t1050 = extract<31:24>(v9457)
  t1051 = extract<23:16>(v9457)
  t1052 = extract<15:8>(v9457)
  t1053 = extract<63:56>(v9483)
  t1054 = extract<55:48>(v9483)
  t1055 = extract<47:40>(v9483)
  t1056 = extract<39:32>(v9483)
  t1057 = extract<31:24>(v9483)
  t1058 = extract<23:16>(v9483)
  t1059 = extract<15:8>(v9483)
  t1060 = extract<63:56>(v9496)
  t1061 = extract<55:48>(v9496)
  t1062 = extract<47:40>(v9496)
  t1063 = extract<39:32>(v9496)
  t1064 = extract<31:24>(v9496)
  t1065 = extract<23:16>(v9496)
  t1066 = extract<15:8>(v9496)
  t1067 = extract<31:0>(v7198)
  t1068 = extract<63:56>(v9510)
  t1069 = extract<55:48>(v9510)
  t1070 = extract<47:40>(v9510)
  t1071 = extract<39:32>(v9510)
  t1072 = extract<63:56>(v9523)
  t1073 = extract<55:48>(v9523)
  t1074 = extract<47:40>(v9523)
  t1075 = extract<39:32>(v9523)
  t1076 = extract<31:24>(v9523)
  t1077 = extract<23:16>(v9523)
  t1078 = extract<15:8>(v9523)
  t1079 = (v9588 - 0x35)
  t1080 = (extract<31:0>(v9597) + zext<?>(v9606))
  t1081 = extract<31:0>(v9838)
  t1082 = extract<63:56>(v9885)
  t1083 = extract<55:48>(v9885)
  t1084 = extract<47:40>(v9885)
  t1085 = extract<39:32>(v9885)
  t1086 = extract<31:24>(v9885)
  t1087 = extract<23:16>(v9885)
  t1088 = extract<15:8>(v9885)
  t1089 = extract<31:0>(v9948)
  t1090 = (extract<31:0>(v9989) & extract<31:0>(v9929))
  t1091 = extract<63:56>(v9992)
  t1092 = extract<55:48>(v9992)
  t1093 = extract<47:40>(v9992)
  t1094 = extract<39:32>(v9992)
  t1095 = extract<31:24>(v9991)
  t1096 = extract<23:16>(v9991)
  t1097 = extract<15:8>(v9991)
  t1098 = extract<31:0>(v10101)
  t1099 = extract<31:0>(v10208)
  t1100 = extract<63:56>(v10356)
  t1101 = extract<55:48>(v10356)
  t1102 = extract<47:40>(v10356)
  t1103 = extract<39:32>(v10356)
  t1104 = extract<31:24>(v10356)
  t1105 = extract<23:16>(v10356)
  t1106 = extract<15:8>(v10356)
  t1107 = (((v10439 == 0) ? 0x1 : 0x0) & 0x6c)
  t1108 = zext<?>(v10457)
  t1109 = (0x3 & extract<31:0>(v10493))
  t1110 = extract<63:56>(v10845)
  t1111 = extract<55:48>(v10845)
  t1112 = extract<47:40>(v10845)
  t1113 = extract<39:32>(v10845)
  t1114 = extract<31:24>(v10845)
  t1115 = extract<23:16>(v10845)
  t1116 = extract<15:8>(v10845)
  t1117 = extract<63:56>(v10581)
  t1118 = extract<55:48>(v10581)
  t1119 = extract<47:40>(v10581)
  t1120 = extract<39:32>(v10581)
  t1121 = extract<31:24>(v10581)
  t1122 = extract<23:16>(v10581)
  t1123 = extract<15:8>(v10581)
  t1124 = extract<63:56>(v10689)
  t1125 = extract<55:48>(v10689)
  t1126 = extract<47:40>(v10689)
  t1127 = extract<39:32>(v10689)
  t1128 = extract<31:24>(v10689)
  t1129 = extract<23:16>(v10689)
  t1130 = extract<15:8>(v10689)
  t1131 = extract<63:56>(v10880)
  t1132 = extract<55:48>(v10880)
  t1133 = extract<47:40>(v10880)
  t1134 = extract<39:32>(v10880)
  t1135 = extract<31:24>(v10880)
  t1136 = extract<23:16>(v10880)
  t1137 = extract<15:8>(v10880)
  t1138 = extract<63:56>(v10736)
  t1139 = extract<55:48>(v10736)
  t1140 = extract<47:40>(v10736)
  t1141 = extract<39:32>(v10736)
  t1142 = extract<31:24>(v10736)
  t1143 = extract<23:16>(v10736)
  t1144 = extract<15:8>(v10736)
  t1145 = (((v10843 == 0) ? 0x1 : 0x0) & 0x6c)
  t1146 = zext<?>(v10931)
  t1147 = extract<63:56>(v10946)
  t1148 = extract<55:48>(v10946)
  t1149 = extract<47:40>(v10946)
  t1150 = extract<39:32>(v10946)
  t1151 = extract<31:24>(v10946)
  t1152 = extract<23:16>(v10946)
  t1153 = extract<15:8>(v10946)
  t1154 = extract<63:56>(v10981)
  t1155 = extract<55:48>(v10981)
  t1156 = extract<47:40>(v10981)
  t1157 = extract<39:32>(v10981)
  t1158 = extract<31:24>(v10981)
  t1159 = extract<23:16>(v10981)
  t1160 = extract<15:8>(v10981)
  t1161 = extract<63:56>(v11092)
  t1162 = extract<55:48>(v11092)
  t1163 = extract<47:40>(v11092)
  t1164 = extract<39:32>(v11092)
  t1165 = extract<31:24>(v11092)
  t1166 = extract<23:16>(v11092)
  t1167 = extract<15:8>(v11092)
  t1168 = extract<63:56>(v11169)
  t1169 = extract<55:48>(v11169)
  t1170 = extract<47:40>(v11169)
  t1171 = extract<39:32>(v11169)
  t1172 = extract<31:24>(v11169)
  t1173 = extract<23:16>(v11169)
  t1174 = extract<15:8>(v11169)
  t1175 = extract<63:56>(v11432)
  t1176 = extract<55:48>(v11432)
  t1177 = extract<47:40>(v11432)
  t1178 = extract<39:32>(v11432)
  t1179 = extract<31:24>(v11432)
  t1180 = extract<23:16>(v11432)
  t1181 = extract<15:8>(v11432)
  t1182 = extract<63:56>(v11408)
  t1183 = extract<55:48>(v11408)
  t1184 = extract<47:40>(v11408)
  t1185 = extract<39:32>(v11408)
  t1186 = extract<31:24>(v11408)
  t1187 = extract<23:16>(v11408)
  t1188 = extract<15:8>(v11408)
  t1189 = extract<63:56>(v11406)
  t1190 = extract<55:48>(v11406)
  t1191 = extract<47:40>(v11406)
  t1192 = extract<39:32>(v11406)
  t1193 = extract<31:24>(v11406)
  t1194 = extract<23:16>(v11406)
  t1195 = extract<15:8>(v11406)
  t1196 = extract<63:56>(v11416)
  t1197 = extract<55:48>(v11416)
  t1198 = extract<47:40>(v11416)
  t1199 = extract<39:32>(v11416)
  t1200 = extract<31:24>(v11416)
  t1201 = extract<23:16>(v11416)
  t1202 = extract<15:8>(v11416)
  t1203 = extract<63:56>(v11448)
  t1204 = extract<55:48>(v11448)
  t1205 = extract<47:40>(v11448)
  t1206 = extract<39:32>(v11448)
  t1207 = extract<31:24>(v11448)
  t1208 = extract<23:16>(v11448)
  t1209 = extract<15:8>(v11448)
  t1210 = extract<63:56>(v11438)
  t1211 = extract<55:48>(v11438)
  t1212 = extract<47:40>(v11438)
  t1213 = extract<39:32>(v11438)
  t1214 = extract<31:24>(v11438)
  t1215 = extract<23:16>(v11438)
  t1216 = extract<15:8>(v11438)
  t1217 = extract<63:56>(v11446)
  t1218 = extract<55:48>(v11446)
  t1219 = extract<47:40>(v11446)
  t1220 = extract<39:32>(v11446)
  t1221 = extract<31:24>(v11446)
  t1222 = extract<23:16>(v11446)
  t1223 = extract<15:8>(v11446)
  t1224 = extract<31:0>(v11402)
  t1225 = (v11639 - 0x40)
  t1226 = (v11639 - 0x320)
  t1227 = extract<63:56>(v11639)
  t1228 = extract<55:48>(v11639)
  t1229 = extract<47:40>(v11639)
  t1230 = extract<39:32>(v11639)
  t1231 = extract<31:24>(v11639)
  t1232 = extract<23:16>(v11639)
  t1233 = extract<15:8>(v11639)
  t1234 = extract<63:56>(v11624)
  t1235 = extract<55:48>(v11624)
  t1236 = extract<47:40>(v11624)
  t1237 = extract<39:32>(v11624)
  t1238 = extract<31:24>(v11624)
  t1239 = extract<23:16>(v11624)
  t1240 = extract<15:8>(v11624)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140012a61: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d09048: mov rbp, rsp
    rbp = v2770;

    // 0x140d09052: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140d09057: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140d09090: sub rdx, rdi
    rdx = t1;

    // 0x140d090b0: mov rbx, rcx
    rbx = v2887;

    // 0x140d090b3: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140d090db: mov rsi, rcx
    rsi = v2891;

    // 0x140d090de: mov r11, rcx
    r11 = v2891;

    // 0x140d090e1: xor rsi, rdx
    rsi = t2;

    // 0x140d090e4: imul rsi, rdx
    rsi = t3;

    // 0x140d090e8: mov rax, rsi
    rax = v2936;

    // 0x140d090eb: shr rax, 0x3c
    rax = t4;

    // 0x140d090fa: mov r9, rsi
    r9 = v2936;

    // 0x140d09100: shr r9, cl
    r9 = t5;

    // 0x140d09103: mov ecx, eax
    rcx = t6;

    // 0x140d09105: shr r9, cl
    r9 = t7;

    // 0x140d09116: mov r12, r11
    r12 = v2927;

    // 0x140d09119: xor r12, r8
    r12 = t8;

    // 0x140d0911c: imul r12, r8
    r12 = t9;

    // 0x140d09120: mov rax, r12
    rax = v3009;

    // 0x140d09123: shr rax, 0x3c
    rax = t10;

    // 0x140d09127: mov r13, r12
    r13 = v3009;

    // 0x140d0912d: shr r13, cl
    r13 = t11;

    // 0x140d09130: mov ecx, eax
    rcx = t12;

    // 0x140d09132: shr r13, cl
    r13 = t13;

    // 0x140d09135: xor r9, rsi
    r9 = t14;

    // 0x140d09138: imul r9, rdx
    r9 = t15;

    // 0x140d0913c: xor r13, r12
    r13 = t16;

    // 0x140d0913f: imul r13, r8
    r13 = t17;

    // 0x140d09143: xor r13, r9
    r13 = t18;

    // 0x140d09152: xor rax, r13
    rax = t19;

    // 0x140d09159: setne cl
    rcx = t20;

    // 0x140d09171: mov rsi, r11
    rsi = v2927;

    // 0x140d09174: xor rsi, rdx
    rsi = t21;

    // 0x140d09177: imul rsi, rdx
    rsi = t22;

    // 0x140d0917b: mov rax, rsi
    rax = v3134;

    // 0x140d0917e: shr rax, 0x3c
    rax = t23;

    // 0x140d09182: mov r8, rsi
    r8 = v3134;

    // 0x140d0918c: shr r8, cl
    r8 = t24;

    // 0x140d0918f: mov ecx, eax
    rcx = t25;

    // 0x140d09191: shr r8, cl
    r8 = t26;

    // 0x140d09194: xor r8, rsi
    r8 = t27;

    // 0x140d09197: imul r8, rdx
    r8 = t28;

    // 0x140d091a2: xor r8, r9
    r8 = t29;

    // 0x140d091b1: xor rax, r8
    rax = t30;

    // 0x140d091b8: setne cl
    rcx = t31;

    // 0x140d091c9: mov rsi, r11
    rsi = v2927;

    // 0x140d091cc: xor rsi, rdx
    rsi = t32;

    // 0x140d091cf: imul rsi, rdx
    rsi = t33;

    // 0x140d091d3: mov rax, rsi
    rax = v3252;

    // 0x140d091d6: shr rax, 0x3c
    rax = t34;

    // 0x140d091da: mov r8, rsi
    r8 = v3252;

    // 0x140d091e0: shr r8, cl
    r8 = t35;

    // 0x140d091e3: mov ecx, eax
    rcx = t36;

    // 0x140d091e5: shr r8, cl
    r8 = t37;

    // 0x140d091e8: xor r8, rsi
    r8 = t38;

    // 0x140d091eb: imul r8, rdx
    r8 = t39;

    // 0x140d091ef: xor r8, r9
    r8 = t40;

    // 0x140d09203: sete al
    rax = t41;

    // 0x140d0920a: setne dl
    rdx = t42;

    // 0x140d0921b: mov rax, rdi
    rax = v2792;

    // 0x140d0921e: mov r12, rdi
    r12 = v2792;

    // 0x140d09221: xor r12, r8
    r12 = t43;

    // 0x140d09224: imul r12, r8
    r12 = t44;

    // 0x140d09228: mov rdx, r12
    rdx = v3367;

    // 0x140d0922b: shr rdx, 0x3c
    rdx = t45;

    // 0x140d0923a: mov rsi, r12
    rsi = v3367;

    // 0x140d0923f: shr rsi, cl
    rsi = t46;

    // 0x140d09242: mov ecx, edx
    rcx = t47;

    // 0x140d09244: shr rsi, cl
    rsi = t48;

    // 0x140d09247: xor rsi, r12
    rsi = t49;

    // 0x140d0924a: imul rsi, r8
    rsi = t50;

    // 0x140d09258: mov r12, rax
    r12 = v3356;

    // 0x140d0925b: xor r12, r8
    r12 = t51;

    // 0x140d0925e: imul r12, r8
    r12 = t52;

    // 0x140d09262: mov rdx, r12
    rdx = v3440;

    // 0x140d09265: shr rdx, 0x3c
    rdx = t53;

    // 0x140d09269: mov r9, r12
    r9 = v3440;

    // 0x140d0926e: shr r9, cl
    r9 = t54;

    // 0x140d09271: mov ecx, edx
    rcx = t55;

    // 0x140d09273: shr r9, cl
    r9 = t56;

    // 0x140d09276: xor r9, r12
    r9 = t57;

    // 0x140d09279: imul r9, r8
    r9 = t58;

    // 0x140d0927d: xor rsi, r9
    rsi = t59;

    // 0x140d0928a: xor r8, rsi
    r8 = t60;

    // 0x140d09297: mov r12, rax
    r12 = v3356;

    // 0x140d0929e: xor r12, rsi
    r12 = t61;

    // 0x140d092a1: imul r12, rsi
    r12 = t62;

    // 0x140d092a5: mov rdx, r12
    rdx = v3523;

    // 0x140d092a8: shr rdx, 0x3c
    rdx = t63;

    // 0x140d092ac: mov r13, r12
    r13 = v3523;

    // 0x140d092b5: shr r13, cl
    r13 = t64;

    // 0x140d092b8: mov ecx, edx
    rcx = t65;

    // 0x140d092ba: shr r13, cl
    r13 = t66;

    // 0x140d092bd: xor r13, r12
    r13 = t67;

    // 0x140d092c0: imul r13, rsi
    r13 = t68;

    // 0x140d092c4: xor r13, r9
    r13 = t69;

    // 0x140d092d5: xor rcx, r13
    rcx = t70;

    // 0x140d092e2: or rcx, r8
    rcx = t71;

    // 0x140d092e5: sete sil
    rsi = t72;

    // 0x140d092f3: mov rdx, rax
    rdx = v3356;

    // 0x140d092f6: xor rdx, r8
    rdx = t73;

    // 0x140d092f9: imul rdx, r8
    rdx = t74;

    // 0x140d092fd: mov rax, rdx
    rax = v3639;

    // 0x140d09300: shr rax, 0x3c
    rax = t75;

    // 0x140d09304: mov r12, rdx
    r12 = v3639;

    // 0x140d09309: shr r12, cl
    r12 = t76;

    // 0x140d0930c: mov ecx, eax
    rcx = t77;

    // 0x140d0930e: shr r12, cl
    r12 = t78;

    // 0x140d09311: xor r12, rdx
    r12 = t79;

    // 0x140d09314: imul r12, r8
    r12 = t80;

    // 0x140d0931b: xor r12, r9
    r12 = t81;

    // 0x140d09330: sete cl
    rcx = t82;

    // 0x140d0933d: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x140d0934f: mov r8, rdi
    r8 = v3734;

    // 0x140d09359: mov rsi, r8
    rsi = v3747;

    // 0x140d0936b: mov rdx, r8
    rdx = v3747;

    // 0x140d0938a: mov r8, rdi
    r8 = v3734;

    // 0x140d09394: mov rsi, r8
    rsi = v3819;

    // 0x140d0939b: mov r12, r8
    r12 = v3819;

    // 0x140d093b3: mov rax, r12
    rax = v3859;

    // 0x140d093cd: mov rdx, rdi
    rdx = v3734;

    // 0x140d093db: mov rsi, rdx
    rsi = v3903;

    // 0x140d093e2: mov r12, rdx
    r12 = v3903;

    // 0x140d093f1: shr r12, cl
    r12 = v3924;

    // 0x140d093fe: mov r10, rax
    r10 = v3870;

    // 0x140d09418: mov r11, qword ptr [rbp - 0x88]
    r11 = v2910;

    // 0x140d0943a: mov rax, rdi
    rax = v4009;

    // 0x140d09441: mov r12, rdi
    r12 = v4009;

    // 0x140d09477: mov rsi, rcx
    rsi = v4083;

    // 0x140d0948b: or r14, rax
    r14 = v2813;

    // 0x140d0948e: or r14, qword ptr [rbp - 0x10]
    r14 = t83;

    // 0x140d09492: or r14, qword ptr [rbp - 0x48]
    r14 = t84;

    // 0x140d09496: or r14, qword ptr [rbp - 0x50]
    r14 = t85;

    // 0x140d094a2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3714;

    // 0x140d094a6: or rcx, rax
    rcx = v4144;

    // 0x140d094b0: or r14, rsi
    r14 = v4137;

    // 0x140d094b3: or r14, rcx
    r14 = v4177;

    // 0x140d094c0: imul rax, r14
    rax = t86;

    // 0x140d094ce: add rcx, rax
    rcx = t87;

    // 0x140d094d1: mov rdi, rcx
    rdi = v4199;

    // 0x140d094e1: mov r10, qword ptr [rbp - 0x60]
    r10 = v2673;

    // 0x140d094e5: mov r9, qword ptr [r10 + 0xa8]
    r9 = v2315;

    // 0x140d094f3: mov rax, rbx
    rax = v4222;

    // 0x140d094f9: mov rdx, rax
    rdx = v4226;

    // 0x140d0950c: mov r12, qword ptr [rbp - 0x68]
    r12 = v2832;

    // 0x140d09517: add rcx, rsi
    rcx = v4260;

    // 0x140d0951a: mov rdx, r10
    rdx = v4218;

    // 0x140d0951d: imul rdi, qword ptr [r10 + 0x120]
    rdi = t88;

    // 0x140d0952c: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x140d09536: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x140d09541: mov r8, qword ptr [r10 + 0xc0]
    r8 = v2390;

    // 0x140d0954f: mov rsi, qword ptr [r10 + 0xf0]
    rsi = v2406;

    // 0x140d0955d: mov r14, qword ptr [r10 + 0xf8]
    r14 = v2053;

    // 0x140d09564: mov rsi, qword ptr [r10 + 0x100]
    rsi = v2055;

    // 0x140d0956f: mov r10, qword ptr [r10 + 0x150]
    r10 = v2403;

    // 0x140d09576: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x140d09581: mov rdx, qword ptr [rbp - 8]
    rdx = v3356;

    // 0x140d09585: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2855;

    // 0x140d095d7: add rcx, rdx
    rcx = v4449;

    // 0x140d095fc: mov rax, r9
    rax = v4220;

    // 0x140d09626: sub rcx, rdx
    rcx = v4530;

    // 0x140d09643: mov r9, r15
    r9 = v2794;

    // 0x140d09649: mov r15, rbx
    r15 = v4222;

    // 0x140d0964c: add r15, rdx
    r15 = v4575;

    // 0x140d0964f: sub rcx, rdx
    rcx = v4567;

    // 0x140d09652: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2889;

    // 0x140d0965a: add r15, rsi
    r15 = v4577;

    // 0x140d0965d: sub rcx, rsi
    rcx = v4585;

    // 0x140d096ab: sub rdx, rsi
    rdx = v4674;

    // 0x140d096c6: add rcx, rsi
    rcx = v4708;

    // 0x140d096d6: add rdx, rdi
    rdx = v4726;

    // 0x140d096e7: mov r8, r10
    r8 = v4360;

    // 0x140d096ea: xor r8, rax
    r8 = t89;

    // 0x140d096ed: imul r8, rax
    r8 = t90;

    // 0x140d096f1: mov rdi, r8
    rdi = v4764;

    // 0x140d096f4: shr rdi, 0x3c
    rdi = t91;

    // 0x140d096fb: mov r15, r9
    r15 = v4565;

    // 0x140d0970d: mov rdx, r8
    rdx = v4764;

    // 0x140d09712: shr rdx, cl
    rdx = t92;

    // 0x140d09715: mov ecx, edi
    rcx = t93;

    // 0x140d09717: shr rdx, cl
    rdx = t94;

    // 0x140d0971a: xor rdx, r8
    rdx = t95;

    // 0x140d0971d: imul rdx, rax
    rdx = t96;

    // 0x140d0972b: mov r9, r10
    r9 = v4360;

    // 0x140d0972e: xor r9, r8
    r9 = t97;

    // 0x140d09731: imul r9, r8
    r9 = t98;

    // 0x140d09735: mov rdi, r9
    rdi = v4850;

    // 0x140d09738: shr rdi, 0x3c
    rdi = t99;

    // 0x140d0973c: mov rax, r9
    rax = v4850;

    // 0x140d09741: shr rax, cl
    rax = t100;

    // 0x140d09744: mov ecx, edi
    rcx = t101;

    // 0x140d09746: shr rax, cl
    rax = t102;

    // 0x140d09749: xor rax, r9
    rax = t103;

    // 0x140d0974c: imul rax, r8
    rax = t104;

    // 0x140d09750: xor rdx, rax
    rdx = t105;

    // 0x140d0975d: add r13, rdx
    r13 = t106;

    // 0x140d0976a: mov r8, r10
    r8 = v4360;

    // 0x140d0976d: xor r8, rdx
    r8 = t107;

    // 0x140d09770: imul r8, rdx
    r8 = t108;

    // 0x140d09774: mov rdi, r8
    rdi = v4923;

    // 0x140d09777: shr rdi, 0x3c
    rdi = t109;

    // 0x140d0977b: mov r9, r8
    r9 = v4923;

    // 0x140d09780: shr r9, cl
    r9 = t110;

    // 0x140d09783: mov ecx, edi
    rcx = t111;

    // 0x140d09785: shr r9, cl
    r9 = t112;

    // 0x140d09788: xor r9, r8
    r9 = t113;

    // 0x140d0978b: imul r9, rdx
    r9 = t114;

    // 0x140d0978f: xor r9, rax
    r9 = t115;

    // 0x140d0979c: xor r8, r9
    r8 = t116;

    // 0x140d097a9: mov r9, r10
    r9 = v4360;

    // 0x140d097b3: xor r9, rdx
    r9 = t117;

    // 0x140d097b6: imul r9, rdx
    r9 = t118;

    // 0x140d097ba: mov rdi, r9
    rdi = v5006;

    // 0x140d097bd: shr rdi, 0x3c
    rdi = t119;

    // 0x140d097c1: mov rbx, r9
    rbx = v5006;

    // 0x140d097c6: shr rbx, cl
    rbx = t120;

    // 0x140d097c9: mov ecx, edi
    rcx = t121;

    // 0x140d097cb: shr rbx, cl
    rbx = t122;

    // 0x140d097ce: xor rbx, r9
    rbx = t123;

    // 0x140d097d1: imul rbx, rdx
    rbx = t124;

    // 0x140d097d5: xor rbx, rax
    rbx = t125;

    // 0x140d097e2: xor rcx, rbx
    rcx = t126;

    // 0x140d097e7: or rcx, r8
    rcx = t127;

    // 0x140d097ea: sete dl
    rdx = t128;

    // 0x140d097f7: mov r9, r10
    r9 = v4360;

    // 0x140d097fa: xor r9, r8
    r9 = t129;

    // 0x140d097fd: imul r9, r8
    r9 = t130;

    // 0x140d09801: mov rdi, r9
    rdi = v5094;

    // 0x140d09804: shr rdi, 0x3c
    rdi = t131;

    // 0x140d09808: mov rbx, r9
    rbx = v5094;

    // 0x140d0980d: shr rbx, cl
    rbx = t132;

    // 0x140d09810: mov ecx, edi
    rcx = t133;

    // 0x140d09812: shr rbx, cl
    rbx = t134;

    // 0x140d09815: xor rbx, r9
    rbx = t135;

    // 0x140d09818: imul rbx, r8
    rbx = t136;

    // 0x140d0981c: xor rbx, rax
    rbx = t137;

    // 0x140d09831: sete al
    rax = t138;

    // 0x140d09834: and eax, edx
    rax = t139;

    // 0x140d0983d: imul r13, rax
    r13 = t140;

    // 0x140d09844: mov rcx, r12
    rcx = v4254;

    // 0x140d09853: sub rbx, r13
    rbx = t141;

    // 0x140d0985a: mov r15, rax
    r15 = v5187;

    // 0x140d09861: mov rax, qword ptr [rbp - 0x78]
    rax = v3210;

    // 0x140d09865: or rax, qword ptr [rbp - 0x80]
    rax = t142;

    // 0x140d09869: sete al
    rax = t143;

    // 0x140d09871: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3328;

    // 0x140d09881: imul r10, r14
    r10 = t144;

    // 0x140d09885: mov r9, qword ptr [rbp - 0x90]
    r9 = v2927;

    // 0x140d0988c: sub r14, r9
    r14 = t145;

    // 0x140d09893: lea rax, [r15 + r9]
    rax = v5256;

    // 0x140d0989b: sub r10, rax
    r10 = t146;

    // 0x140d098a2: add r15, r10
    r15 = v5291;

    // 0x140d098a5: sub r14, r15
    r14 = v5258;

    // 0x140d098b3: sub r15, r9
    r15 = t147;

    // 0x140d098c0: xor r9, r12
    r9 = t148;

    // 0x140d098c3: imul r9, r12
    r9 = t149;

    // 0x140d098c7: mov rsi, r9
    rsi = v5358;

    // 0x140d098ca: shr rsi, 0x3c
    rsi = t150;

    // 0x140d098ce: mov rax, r9
    rax = v5358;

    // 0x140d098d4: shr rax, cl
    rax = t151;

    // 0x140d098d7: mov ecx, esi
    rcx = t152;

    // 0x140d098d9: shr rax, cl
    rax = t153;

    // 0x140d098dc: xor rax, r9
    rax = t154;

    // 0x140d098df: imul rax, r12
    rax = t155;

    // 0x140d098e3: xor rax, qword ptr [rbp - 0x98]
    rax = t156;

    // 0x140d098ea: add rbx, r13
    rbx = v5179;

    // 0x140d098f7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4293;

    // 0x140d09901: add rcx, rax
    rcx = t157;

    // 0x140d09908: sub rax, rbx
    rax = t158;

    // 0x140d09915: add r13, rax
    r13 = t159;

    // 0x140d0991c: add r13, rbx
    r13 = v5410;

    // 0x140d09929: mov r9, qword ptr [rbp - 8]
    r9 = v3356;

    // 0x140d0992d: xor r9, rax
    r9 = t160;

    // 0x140d09930: imul r9, rax
    r9 = t161;

    // 0x140d09934: mov rsi, r9
    rsi = v5490;

    // 0x140d09937: shr rsi, 0x3c
    rsi = t162;

    // 0x140d0993b: mov r11, r9
    r11 = v5490;

    // 0x140d0993e: mov cl, byte ptr [rbp - 0x30]
    rcx = t163;

    // 0x140d09941: shr r11, cl
    r11 = t164;

    // 0x140d09944: mov ecx, esi
    rcx = t165;

    // 0x140d09946: shr r11, cl
    r11 = t166;

    // 0x140d09949: xor r11, r9
    r11 = t167;

    // 0x140d0994c: imul r11, rax
    r11 = t168;

    // 0x140d09950: xor r11, qword ptr [rbp - 0x28]
    r11 = t169;

    // 0x140d0995e: sub rsi, r13
    rsi = t170;

    // 0x140d09961: mov r14, qword ptr [rbp - 0x48]
    r14 = v4144;

    // 0x140d09973: add rdi, r11
    rdi = t171;

    // 0x140d09976: sub r11, r13
    r11 = t172;

    // 0x140d09979: sub r11, rsi
    r11 = v5568;

    // 0x140d09986: add r9, r11
    r9 = t173;

    // 0x140d09993: mov r12, qword ptr [rbp - 0x58]
    r12 = v3734;

    // 0x140d0999e: mov rax, r12
    rax = v5605;

    // 0x140d099a5: mov rbx, r12
    rbx = v5605;

    // 0x140d099a8: mov cl, byte ptr [rbp - 0x40]
    rcx = t174;

    // 0x140d099ca: add rcx, r13
    rcx = v5471;

    // 0x140d099d7: sub rax, rcx
    rax = t175;

    // 0x140d099da: mov r11, r8
    r11 = v5420;

    // 0x140d099dd: add rcx, r8
    rcx = t176;

    // 0x140d099e0: mov r12, rdx
    r12 = v5243;

    // 0x140d099e7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5430;

    // 0x140d09a07: sub r11, rdx
    r11 = v5680;

    // 0x140d09a0a: add rdi, r11
    rdi = t177;

    // 0x140d09a1b: sub rbx, r13
    rbx = t178;

    // 0x140d09a1e: sub rbx, rsi
    rbx = v5787;

    // 0x140d09a21: sub rbx, r9
    rbx = v5795;

    // 0x140d09a24: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4103;

    // 0x140d09a2f: sub rbx, rax
    rbx = v5803;

    // 0x140d09a3c: add rsi, rbx
    rsi = t179;

    // 0x140d09a3f: add rcx, rax
    rcx = v5682;

    // 0x140d09a42: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4083;

    // 0x140d09a4d: add rcx, rsi
    rcx = v5835;

    // 0x140d09a5a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4565;

    // 0x140d09a6b: add r10, qword ptr [rbp - 0x80]
    r10 = v5270;

    // 0x140d09a6f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5303;

    // 0x140d09a77: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5322;

    // 0x140d09a7b: sub rdx, rsi
    rdx = v5890;

    // 0x140d09a7e: add r15, rax
    r15 = t180;

    // 0x140d09a81: sub r15, rsi
    r15 = v5900;

    // 0x140d09a84: add r10, rsi
    r10 = v5876;

    // 0x140d09a87: mov rsi, rdx
    rsi = v5892;

    // 0x140d09a8a: mov r11, qword ptr [rbp - 0x20]
    r11 = v3714;

    // 0x140d09a92: sub r15, rsi
    r15 = v5908;

    // 0x140d09a95: sub rdx, rsi
    rdx = v5892;

    // 0x140d09a98: add r10, rsi
    r10 = v5916;

    // 0x140d09aa5: add r15, rsi
    r15 = t181;

    // 0x140d09aac: sub rdx, r15
    rdx = v5940;

    // 0x140d09aaf: add r10, r15
    r10 = v5948;

    // 0x140d09ab6: add r10, rdx
    r10 = v5978;

    // 0x140d09ac3: add rdx, rcx
    rdx = t182;

    // 0x140d09ac6: add rdx, 0x7452a
    rdx = t183;

    // 0x140d09ad4: mov r13, qword ptr [rbp - 0x60]
    r13 = v2673;

    // 0x140d09aea: mov r15, r8
    r15 = v5859;

    // 0x140d09af0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4306;

    // 0x140d09af7: sub rsi, rdx
    rsi = t184;

    // 0x140d09b04: add rcx, rsi
    rcx = t185;

    // 0x140d09b07: mov rsi, r12
    rsi = v5690;

    // 0x140d09b0a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5187;

    // 0x140d09b0e: or rsi, rdi
    rsi = v6084;

    // 0x140d09b29: lea r9, [rdx + rcx]
    r9 = v6062;

    // 0x140d09b2d: sub r8, r9
    r8 = t186;

    // 0x140d09b3a: add r10, r8
    r10 = t187;

    // 0x140d09b4b: imul r8, rdx
    r8 = t188;

    // 0x140d09b4f: add rcx, r10
    rcx = v6137;

    // 0x140d09b52: sub r8, rcx
    r8 = v6143;

    // 0x140d09b58: mov rbx, rcx
    rbx = v6163;

    // 0x140d09b5b: sub rbx, rdx
    rbx = t189;

    // 0x140d09b5e: add rbx, qword ptr [rbp - 0xd8]
    rbx = t190;

    // 0x140d09b65: add r10, r9
    r10 = v6117;

    // 0x140d09b6c: sub rbx, r8
    rbx = v6181;

    // 0x140d09b6f: sub rcx, r8
    rcx = v6163;

    // 0x140d09b72: add r10, r8
    r10 = v6189;

    // 0x140d09b75: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4103;

    // 0x140d09b80: sub rcx, rbx
    rcx = v6209;

    // 0x140d09b83: add r10, rbx
    r10 = v6217;

    // 0x140d09b86: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4083;

    // 0x140d09b91: add r10, rcx
    r10 = v6239;

    // 0x140d09b98: mov r12, r13
    r12 = v6027;

    // 0x140d09bb5: mov r15, qword ptr [rbp - 0x88]
    r15 = v5161;

    // 0x140d09bbc: mov rcx, r15
    rcx = v6293;

    // 0x140d09bbf: mov rdx, rdi
    rdx = v6084;

    // 0x140d09bc2: or rcx, rdi
    rcx = v6295;

    // 0x140d09bc5: xor r10, qword ptr [rbp - 0x50]
    r10 = t191;

    // 0x140d09bd3: imul rsi, r10
    rsi = t192;

    // 0x140d09bdb: sub r10, qword ptr [rbp - 0x10]
    r10 = t193;

    // 0x140d09bed: imul r13, r15
    r13 = t194;

    // 0x140d09bfb: add rdi, r13
    rdi = t195;

    // 0x140d09c06: or rdx, r14
    rdx = v6225;

    // 0x140d09c09: mov rsi, r14
    rsi = v6225;

    // 0x140d09c0c: or rdx, r15
    rdx = v6293;

    // 0x140d09c0f: mov r8, qword ptr [rbp - 0x58]
    r8 = v3734;

    // 0x140d09c13: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4467;

    // 0x140d09c1a: sub r8, r9
    r8 = v6389;

    // 0x140d09c1d: or rdx, r11
    rdx = v6382;

    // 0x140d09c20: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4159;

    // 0x140d09c27: or rdx, rdi
    rdx = v6401;

    // 0x140d09c2a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5243;

    // 0x140d09c2e: or rdx, rbx
    rdx = v6410;

    // 0x140d09c31: imul rdx, r8
    rdx = t196;

    // 0x140d09c35: add rdx, r9
    rdx = v6426;

    // 0x140d09c47: mov r8, qword ptr [rbp - 8]
    r8 = v3356;

    // 0x140d09c4b: imul rdx, r8
    rdx = t197;

    // 0x140d09c4f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4394;

    // 0x140d09c56: sub r8, r14
    r8 = v6451;

    // 0x140d09c59: imul rcx, r8
    rcx = t198;

    // 0x140d09c5d: lea r9, [rcx + r14]
    r9 = v6467;

    // 0x140d09c61: sub rdx, r9
    rdx = t199;

    // 0x140d09c68: sub r8, rcx
    r8 = t200;

    // 0x140d09c6b: sub r8, rdx
    r8 = v6485;

    // 0x140d09c6e: sub rax, r14
    rax = v5868;

    // 0x140d09c71: sub rax, rcx
    rax = t201;

    // 0x140d09c74: add r9, rdx
    r9 = v6471;

    // 0x140d09c77: sub rax, rdx
    rax = v6509;

    // 0x140d09c7a: mov rcx, r8
    rcx = v6493;

    // 0x140d09c81: mov rbx, rdi
    rbx = v6408;

    // 0x140d09c84: sub rax, rcx
    rax = v6525;

    // 0x140d09c91: add rax, rdx
    rax = t202;

    // 0x140d09c94: add r9, rcx
    r9 = v6517;

    // 0x140d09c97: sub r8, rcx
    r8 = v6493;

    // 0x140d09c9e: add r9, rax
    r9 = v6559;

    // 0x140d09ca1: sub r8, rax
    r8 = v6567;

    // 0x140d09ca8: add r8, r9
    r8 = v6579;

    // 0x140d09cba: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4379;

    // 0x140d09ce1: imul rdx, r15
    rdx = t203;

    // 0x140d09ce5: mov r8, qword ptr [rbp - 0x100]
    r8 = v4332;

    // 0x140d09d02: sub rax, r15
    rax = v6639;

    // 0x140d09d05: add rcx, rax
    rcx = v6663;

    // 0x140d09d1e: add rdi, rax
    rdi = v6663;

    // 0x140d09d21: add r15, rcx
    r15 = v6679;

    // 0x140d09d24: sub rdi, rcx
    rdi = v6689;

    // 0x140d09d35: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4565;

    // 0x140d09d66: mov r8, qword ptr [rbp - 0x50]
    r8 = v4347;

    // 0x140d09d6a: xor rcx, r8
    rcx = t204;

    // 0x140d09d6d: xor rax, r8
    rax = t205;

    // 0x140d09d70: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3714;

    // 0x140d09d74: mov r8, qword ptr [rbp - 0x30]
    r8 = v5749;

    // 0x140d09d80: mov r11, qword ptr [rbp - 0x98]
    r11 = v5768;

    // 0x140d09d87: sub r11, r8
    r11 = v6792;

    // 0x140d09d9b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4362;

    // 0x140d09d9f: add r8, r10
    r8 = v6823;

    // 0x140d09da2: mov r12, qword ptr [rbp - 0x28]
    r12 = v6315;

    // 0x140d09da6: sub r12, r8
    r12 = t206;

    // 0x140d09dad: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5243;

    // 0x140d09db5: sub r13, qword ptr [rbp - 0x40]
    r13 = v6344;

    // 0x140d09dc3: add r11, r13
    r11 = t207;

    // 0x140d09dce: sub rcx, r8
    rcx = t208;

    // 0x140d09dd1: sub rcx, r12
    rcx = v6893;

    // 0x140d09dd4: mov r8, qword ptr [rbp - 0x48]
    r8 = v4144;

    // 0x140d09ddc: sub r13, r11
    r13 = v6860;

    // 0x140d09de9: add r14, r13
    r14 = t209;

    // 0x140d09df0: add r10, r12
    r10 = v6856;

    // 0x140d09df7: add r10, rcx
    r10 = v6911;

    // 0x140d09dfd: mov r8, r10
    r8 = v6964;

    // 0x140d09e04: sub r13, r14
    r13 = v6915;

    // 0x140d09e11: add r11, r13
    r11 = t210;

    // 0x140d09e1c: sub r13, r11
    r13 = v6978;

    // 0x140d09e29: add r11, r13
    r11 = t211;

    // 0x140d09e2c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4103;

    // 0x140d09e37: sub r13, r11
    r13 = v7011;

    // 0x140d09e44: add rbx, r13
    rbx = t212;

    // 0x140d09e47: sub rax, qword ptr [rbp - 0x10]
    rax = t213;

    // 0x140d09e4b: sub rax, r12
    rax = v7053;

    // 0x140d09e4e: sub rax, rcx
    rax = v7061;

    // 0x140d09e51: sub rax, r8
    rax = v7069;

    // 0x140d09e58: sub r10, r8
    r10 = v6964;

    // 0x140d09e5b: sub r10, rax
    r10 = v7089;

    // 0x140d09e5e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4083;

    // 0x140d09e69: mov r12, qword ptr [rbp - 8]
    r12 = v6804;

    // 0x140d09e79: or r13, rsi
    r13 = v7029;

    // 0x140d09e7c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6622;

    // 0x140d09e80: add rsi, r15
    rsi = v6697;

    // 0x140d09e83: sub r9, r15
    r9 = v6651;

    // 0x140d09e86: add rsi, rdi
    rsi = v6713;

    // 0x140d09e89: sub r9, rdi
    r9 = v7149;

    // 0x140d09e90: add r9, rsi
    r9 = v7157;

    // 0x140d09e93: mov r12, qword ptr [rbp - 0x60]
    r12 = v2673;

    // 0x140d09e9f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4278;

    // 0x140d09eae: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6825;

    // 0x140d09eb2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6856;

    // 0x140d09eb6: add rsi, rdi
    rsi = v7211;

    // 0x140d09eb9: add rsi, rcx
    rsi = v7215;

    // 0x140d09ebc: add rsi, r8
    rsi = v7223;

    // 0x140d09ebf: add rsi, rax
    rsi = v7231;

    // 0x140d09ec2: add r10, rsi
    r10 = v7239;

    // 0x140d09ecd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6777;

    // 0x140d09ed1: add rcx, qword ptr [rbp - 0x38]
    rcx = v5705;

    // 0x140d09edf: add rax, rcx
    rax = v7276;

    // 0x140d09ee2: add rax, qword ptr [rbp - 8]
    rax = v7278;

    // 0x140d09eee: mov rax, qword ptr [rbp - 0xa8]
    rax = v5722;

    // 0x140d09efd: add rdx, qword ptr [rbp - 0x108]
    rdx = t214;

    // 0x140d09f04: add rdx, qword ptr [rbp - 0x40]
    rdx = v7318;

    // 0x140d09f08: add rdx, qword ptr [rbp - 0x18]
    rdx = v7326;

    // 0x140d09f0c: add rdx, r14
    rdx = v7334;

    // 0x140d09f0f: add rdx, qword ptr [rbp - 0x20]
    rdx = v7342;

    // 0x140d09f13: add rdx, r11
    rdx = v7350;

    // 0x140d09f16: add rdx, rbx
    rdx = v7358;

    // 0x140d09f23: add rax, rdx
    rax = t215;

    // 0x140d09f26: add rax, qword ptr [rbp - 0xa0]
    rax = t216;

    // 0x140d09f34: pop rbp
    rbp = v2057;

    // 0x141de8172: mov rbp, rsp
    rbp = v7405;

    // 0x141de817c: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141de8188: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v7305;

    // 0x141de81d4: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141de821a: imul rcx, r9
    rcx = v7569;

    // 0x141de8234: mov rbx, r8
    rbx = v7440;

    // 0x141de8259: mov rax, rdx
    rax = v7500;

    // 0x141de825c: mov r8, rdx
    r8 = v7500;

    // 0x141de825f: xor r8, rsi
    r8 = t217;

    // 0x141de8262: imul r8, rsi
    r8 = t218;

    // 0x141de8266: mov rdx, r8
    rdx = v7670;

    // 0x141de8269: shr rdx, 0x3c
    rdx = t219;

    // 0x141de826d: mov r14, r8
    r14 = v7670;

    // 0x141de8273: shr r14, cl
    r14 = t220;

    // 0x141de8276: mov ecx, edx
    rcx = t221;

    // 0x141de8278: shr r14, cl
    r14 = t222;

    // 0x141de8285: mov r10, rax
    r10 = v7659;

    // 0x141de8288: xor r10, r9
    r10 = t223;

    // 0x141de828b: imul r10, r9
    r10 = t224;

    // 0x141de828f: mov rdx, r10
    rdx = v7715;

    // 0x141de8292: shr rdx, 0x3c
    rdx = t225;

    // 0x141de8296: mov r11, r10
    r11 = v7715;

    // 0x141de829c: shr r11, cl
    r11 = t226;

    // 0x141de829f: mov ecx, edx
    rcx = t227;

    // 0x141de82a1: shr r11, cl
    r11 = t228;

    // 0x141de82a4: xor r14, r8
    r14 = t229;

    // 0x141de82a7: imul r14, rsi
    r14 = t230;

    // 0x141de82ab: xor r11, r10
    r11 = t231;

    // 0x141de82ae: imul r11, r9
    r11 = t232;

    // 0x141de82b2: xor r11, r14
    r11 = t233;

    // 0x141de82c1: xor rcx, r11
    rcx = t234;

    // 0x141de82cb: setne dl
    rdx = t235;

    // 0x141de82e0: mov r8, rax
    r8 = v7659;

    // 0x141de82e3: xor r8, rsi
    r8 = t236;

    // 0x141de82e6: imul r8, rsi
    r8 = t237;

    // 0x141de82ea: mov rdx, r8
    rdx = v7840;

    // 0x141de82ed: shr rdx, 0x3c
    rdx = t238;

    // 0x141de82f1: mov r10, r8
    r10 = v7840;

    // 0x141de82fb: shr r10, cl
    r10 = t239;

    // 0x141de82fe: mov ecx, edx
    rcx = t240;

    // 0x141de8300: shr r10, cl
    r10 = t241;

    // 0x141de8303: xor r10, r8
    r10 = t242;

    // 0x141de8306: imul r10, rsi
    r10 = t243;

    // 0x141de8311: xor r10, r14
    r10 = t244;

    // 0x141de8320: xor rcx, r10
    rcx = t245;

    // 0x141de832a: setne dl
    rdx = t246;

    // 0x141de833b: mov r8, rax
    r8 = v7659;

    // 0x141de833e: xor r8, rsi
    r8 = t247;

    // 0x141de8341: imul r8, rsi
    r8 = t248;

    // 0x141de8345: mov rdx, r8
    rdx = v7958;

    // 0x141de8348: shr rdx, 0x3c
    rdx = t249;

    // 0x141de834c: mov r10, r8
    r10 = v7958;

    // 0x141de8352: shr r10, cl
    r10 = t250;

    // 0x141de8355: mov ecx, edx
    rcx = t251;

    // 0x141de8357: shr r10, cl
    r10 = t252;

    // 0x141de835a: xor r10, r8
    r10 = t253;

    // 0x141de835d: imul r10, rsi
    r10 = t254;

    // 0x141de8361: xor r10, r14
    r10 = t255;

    // 0x141de8375: sete al
    rax = t256;

    // 0x141de837c: setne dl
    rdx = t257;

    // 0x141de8383: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141de8395: mov r8, rax
    r8 = v8060;

    // 0x141de8398: mov r9, rax
    r9 = v8060;

    // 0x141de839b: xor r8, rdx
    r8 = t258;

    // 0x141de839e: imul r8, rdx
    r8 = t259;

    // 0x141de83a2: mov rsi, r8
    rsi = v8075;

    // 0x141de83a5: shr rsi, 0x3c
    rsi = t260;

    // 0x141de83b1: mov rax, r8
    rax = v8075;

    // 0x141de83b7: shr rax, cl
    rax = t261;

    // 0x141de83ba: mov ecx, esi
    rcx = t262;

    // 0x141de83bc: shr rax, cl
    rax = t263;

    // 0x141de83bf: xor rax, r8
    rax = t264;

    // 0x141de83c2: imul rax, rdx
    rax = t265;

    // 0x141de83d0: mov r8, r9
    r8 = v8066;

    // 0x141de83d3: mov r14, r9
    r14 = v8066;

    // 0x141de83d6: xor r8, rdx
    r8 = t266;

    // 0x141de83d9: imul r8, rdx
    r8 = t267;

    // 0x141de83dd: mov rsi, r8
    rsi = v8150;

    // 0x141de83e0: shr rsi, 0x3c
    rsi = t268;

    // 0x141de83e4: mov r10, r8
    r10 = v8150;

    // 0x141de83ed: shr r10, cl
    r10 = t269;

    // 0x141de83f0: mov ecx, esi
    rcx = t270;

    // 0x141de83f2: shr r10, cl
    r10 = t271;

    // 0x141de83f5: xor r10, r8
    r10 = t272;

    // 0x141de83f8: imul r10, rdx
    r10 = t273;

    // 0x141de83fc: xor r10, rax
    r10 = t274;

    // 0x141de8409: xor rdx, r10
    rdx = t275;

    // 0x141de8416: mov r10, r14
    r10 = v8141;

    // 0x141de8420: xor r10, r8
    r10 = t276;

    // 0x141de8423: imul r10, r8
    r10 = t277;

    // 0x141de8427: mov rsi, r10
    rsi = v8235;

    // 0x141de842a: shr rsi, 0x3c
    rsi = t278;

    // 0x141de842e: mov r11, r10
    r11 = v8235;

    // 0x141de8438: shr r11, cl
    r11 = t279;

    // 0x141de843b: mov ecx, esi
    rcx = t280;

    // 0x141de843d: shr r11, cl
    r11 = t281;

    // 0x141de8440: xor r11, r10
    r11 = t282;

    // 0x141de8443: imul r11, r8
    r11 = t283;

    // 0x141de8447: xor r11, rax
    r11 = t284;

    // 0x141de844a: mov r8, rax
    r8 = v8133;

    // 0x141de845e: xor rax, r11
    rax = t285;

    // 0x141de8467: or rax, rdx
    rax = t286;

    // 0x141de8471: sete dl
    rdx = t287;

    // 0x141de847e: mov r11, r14
    r11 = v8141;

    // 0x141de8481: xor r11, r10
    r11 = t288;

    // 0x141de8484: imul r11, r10
    r11 = t289;

    // 0x141de8488: mov rsi, r11
    rsi = v8353;

    // 0x141de848b: shr rsi, 0x3c
    rsi = t290;

    // 0x141de848f: mov r14, r11
    r14 = v8353;

    // 0x141de8495: shr r14, cl
    r14 = t291;

    // 0x141de8498: mov ecx, esi
    rcx = t292;

    // 0x141de849a: shr r14, cl
    r14 = t293;

    // 0x141de849d: xor r14, r11
    r14 = t294;

    // 0x141de84a0: imul r14, r10
    r14 = t295;

    // 0x141de84a4: and dil, dl
    rdi = t296;

    // 0x141de84a7: xor r14, r8
    r14 = t297;

    // 0x141de84b4: xor rax, r14
    rax = t298;

    // 0x141de84c3: sete al
    rax = t299;

    // 0x141de84c6: movzx ecx, dil
    rcx = t300;

    // 0x141de84ca: and eax, ecx
    rax = t301;

    // 0x141de84d0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141de84e2: mov r10, rax
    r10 = v8459;

    // 0x141de84e5: mov r8, rax
    r8 = v8459;

    // 0x141de84e8: xor r10, rdi
    r10 = t302;

    // 0x141de84eb: imul r10, rdi
    r10 = t303;

    // 0x141de84ef: mov rsi, r10
    rsi = v8474;

    // 0x141de84f2: shr rsi, 0x3c
    rsi = t304;

    // 0x141de84f8: mov r9, rbx
    r9 = v7617;

    // 0x141de84ff: mov rdx, r10
    rdx = v8474;

    // 0x141de8506: shr rdx, cl
    rdx = t305;

    // 0x141de8509: mov ecx, esi
    rcx = t306;

    // 0x141de850b: shr rdx, cl
    rdx = t307;

    // 0x141de850e: xor rdx, r10
    rdx = t308;

    // 0x141de8511: imul rdx, rdi
    rdx = t309;

    // 0x141de851f: mov r10, r8
    r10 = v8465;

    // 0x141de8522: mov r11, r8
    r11 = v8465;

    // 0x141de8525: xor r10, rdi
    r10 = t310;

    // 0x141de8528: imul r10, rdi
    r10 = t311;

    // 0x141de852c: mov rsi, r10
    rsi = v8553;

    // 0x141de852f: shr rsi, 0x3c
    rsi = t312;

    // 0x141de8533: mov r8, r10
    r8 = v8553;

    // 0x141de8538: shr r8, cl
    r8 = t313;

    // 0x141de853b: mov ecx, esi
    rcx = t314;

    // 0x141de853d: shr r8, cl
    r8 = t315;

    // 0x141de8540: xor r8, r10
    r8 = t316;

    // 0x141de8543: imul r8, rdi
    r8 = t317;

    // 0x141de8547: xor rdx, r8
    rdx = t318;

    // 0x141de8554: xor rdi, rdx
    rdi = t319;

    // 0x141de8561: mov r10, r11
    r10 = v8544;

    // 0x141de8564: mov r14, r11
    r14 = v8544;

    // 0x141de856b: xor r10, rdx
    r10 = t320;

    // 0x141de856e: imul r10, rdx
    r10 = t321;

    // 0x141de8572: mov rsi, r10
    rsi = v8638;

    // 0x141de8575: shr rsi, 0x3c
    rsi = t322;

    // 0x141de8579: mov r11, r10
    r11 = v8638;

    // 0x141de8581: shr r11, cl
    r11 = t323;

    // 0x141de8584: mov ecx, esi
    rcx = t324;

    // 0x141de8586: shr r11, cl
    r11 = t325;

    // 0x141de8589: xor r11, r10
    r11 = t326;

    // 0x141de858c: imul r11, rdx
    r11 = t327;

    // 0x141de8590: xor r11, r8
    r11 = t328;

    // 0x141de85a4: xor rax, r11
    rax = t329;

    // 0x141de85a7: mov r11, r9
    r11 = v8489;

    // 0x141de85b4: or rax, rdi
    rax = t330;

    // 0x141de85be: sete dl
    rdx = t331;

    // 0x141de85cb: mov r10, r14
    r10 = v8618;

    // 0x141de85ce: xor r10, rdi
    r10 = t332;

    // 0x141de85d1: imul r10, rdi
    r10 = t333;

    // 0x141de85d5: mov rsi, r10
    rsi = v8758;

    // 0x141de85d8: shr rsi, 0x3c
    rsi = t334;

    // 0x141de85dc: mov r14, r10
    r14 = v8758;

    // 0x141de85e1: shr r14, cl
    r14 = t335;

    // 0x141de85e4: mov ecx, esi
    rcx = t336;

    // 0x141de85e6: shr r14, cl
    r14 = t337;

    // 0x141de85e9: xor r14, r10
    r14 = t338;

    // 0x141de85ec: imul r14, rdi
    r14 = t339;

    // 0x141de85f0: and dl, r9b
    rdx = t340;

    // 0x141de85f3: xor r14, r8
    r14 = t341;

    // 0x141de8600: xor rax, r14
    rax = t342;

    // 0x141de860f: sete al
    rax = t343;

    // 0x141de8612: movzx ecx, dl
    rcx = t344;

    // 0x141de8615: and eax, ecx
    rax = t345;

    // 0x141de861b: mov r8, qword ptr [r12 + 0x50]
    r8 = v6599;

    // 0x141de862a: mov rsi, r8
    rsi = v8864;

    // 0x141de862d: xor rsi, rdx
    rsi = t346;

    // 0x141de8630: imul rsi, rdx
    rsi = t347;

    // 0x141de8634: mov rdi, rsi
    rdi = v8877;

    // 0x141de8637: shr rdi, 0x3c
    rdi = t348;

    // 0x141de864a: mov r14, rsi
    r14 = v8877;

    // 0x141de8650: shr r14, cl
    r14 = t349;

    // 0x141de8653: mov ecx, edi
    rcx = t350;

    // 0x141de8655: shr r14, cl
    r14 = t351;

    // 0x141de8658: xor r14, rsi
    r14 = t352;

    // 0x141de865b: imul r14, rdx
    r14 = t353;

    // 0x141de8669: mov rsi, r8
    rsi = v8864;

    // 0x141de866c: xor rsi, rdx
    rsi = t354;

    // 0x141de866f: imul rsi, rdx
    rsi = t355;

    // 0x141de8673: mov rdi, rsi
    rdi = v8961;

    // 0x141de8676: shr rdi, 0x3c
    rdi = t356;

    // 0x141de867a: mov r10, rsi
    r10 = v8961;

    // 0x141de8680: shr r10, cl
    r10 = t357;

    // 0x141de8683: mov ecx, edi
    rcx = t358;

    // 0x141de8685: shr r10, cl
    r10 = t359;

    // 0x141de8688: xor r10, rsi
    r10 = t360;

    // 0x141de868b: imul r10, rdx
    r10 = t361;

    // 0x141de868f: xor r10, r14
    r10 = t362;

    // 0x141de869c: xor rdx, r10
    rdx = t363;

    // 0x141de86a9: mov r10, r8
    r10 = v8864;

    // 0x141de86b3: xor r10, rsi
    r10 = t364;

    // 0x141de86b6: imul r10, rsi
    r10 = t365;

    // 0x141de86ba: mov rdi, r10
    rdi = v9044;

    // 0x141de86bd: shr rdi, 0x3c
    rdi = t366;

    // 0x141de86c1: mov rbx, r10
    rbx = v9044;

    // 0x141de86cb: shr rbx, cl
    rbx = t367;

    // 0x141de86ce: mov ecx, edi
    rcx = t368;

    // 0x141de86d0: shr rbx, cl
    rbx = t369;

    // 0x141de86d3: xor rbx, r10
    rbx = t370;

    // 0x141de86d6: imul rbx, rsi
    rbx = t371;

    // 0x141de86da: xor rbx, r14
    rbx = t372;

    // 0x141de86e7: xor rcx, rbx
    rcx = t373;

    // 0x141de86ed: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v7627;

    // 0x141de86f7: or rcx, rdx
    rcx = t374;

    // 0x141de86fa: sete dl
    rdx = t375;

    // 0x141de8707: xor r8, r11
    r8 = t376;

    // 0x141de870a: imul r8, r11
    r8 = t377;

    // 0x141de870e: mov rax, r8
    rax = v9138;

    // 0x141de8711: shr rax, 0x3c
    rax = t378;

    // 0x141de8715: mov r10, r8
    r10 = v9138;

    // 0x141de871b: shr r10, cl
    r10 = t379;

    // 0x141de871e: mov ecx, eax
    rcx = t380;

    // 0x141de8720: shr r10, cl
    r10 = t381;

    // 0x141de8723: xor r10, r8
    r10 = t382;

    // 0x141de8726: imul r10, r11
    r10 = t383;

    // 0x141de872a: and dl, sil
    rdx = t384;

    // 0x141de872d: xor r10, r14
    r10 = t385;

    // 0x141de8742: sete cl
    rcx = t386;

    // 0x141de8745: movzx eax, dl
    rax = t387;

    // 0x141de8748: and ecx, eax
    rcx = t388;

    // 0x141de874a: mov rdx, rcx
    rdx = v9216;

    // 0x141de8759: mov r13, qword ptr [rbp - 0x50]
    r13 = v8047;

    // 0x141de875d: or r13, rax
    r13 = t389;

    // 0x141de8760: or r13, qword ptr [rbp - 0x20]
    r13 = t390;

    // 0x141de8764: or r13, qword ptr [rbp - 0x18]
    r13 = t391;

    // 0x141de8773: mov rax, qword ptr [rbp - 0x10]
    rax = v8846;

    // 0x141de8777: or rax, rcx
    rax = t392;

    // 0x141de877e: or r13, rax
    r13 = t393;

    // 0x141de878c: mov rcx, rax
    rcx = v9323;

    // 0x141de878f: or rcx, rdx
    rcx = t394;

    // 0x141de8799: mov r15, qword ptr [rbp - 0x48]
    r15 = v8441;

    // 0x141de879d: or rcx, r15
    rcx = t395;

    // 0x141de87a0: or rcx, r13
    rcx = t396;

    // 0x141de87b4: imul rax, rcx
    rax = t397;

    // 0x141de87c2: add rcx, rax
    rcx = t398;

    // 0x141de87c5: imul rcx, qword ptr [r12 + 0x48]
    rcx = t399;

    // 0x141de87d2: mov rax, qword ptr [r12]
    rax = v6008;

    // 0x141de87da: mov r11, qword ptr [r12 + 8]
    r11 = v5990;

    // 0x141de87df: mov r13, r12
    r13 = v7185;

    // 0x141de87e2: mov rax, qword ptr [r12 + 0x30]
    rax = v6253;

    // 0x141de87ee: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141de87fd: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141de880c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v7177;

    // 0x141de881b: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141de882a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141de8839: mov eax, dword ptr [r12 + 0x120]
    rax = t400;

    // 0x141de8848: mov rax, qword ptr [r12 + 0x170]
    rax = v7247;

    // 0x141de8857: mov rax, qword ptr [r12 + 0x198]
    rax = v7286;

    // 0x141de8870: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7589;

    // 0x141de8886: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8714;

    // 0x141de8891: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8544;

    // 0x141de8895: lea rax, [rbx + 0x35]
    rax = t401;

    // 0x141de88a3: and rcx, rax
    rcx = t402;

    // 0x141de88a6: mov rax, rbx
    rax = v9582;

    // 0x141de88a9: shr rax, 0x29
    rax = t403;

    // 0x141de88b1: adc eax, 0
    rax = t404;

    // 0x141de88b4: shl rax, 0x29
    rax = t405;

    // 0x141de88bf: sub rcx, rdx
    rcx = t406;

    // 0x141de88c2: add rcx, rax
    rcx = t407;

    // 0x141de88c5: imul rcx, rsi
    rcx = v9638;

    // 0x141de88e8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7540;

    // 0x141de88fc: imul rax, qword ptr [rbp - 0x128]
    rax = v9688;

    // 0x141de892b: imul rdx, rsi
    rdx = v9727;

    // 0x141de895c: imul rdx, rsi
    rdx = v9791;

    // 0x141de897a: mov r10, qword ptr [rbp - 0x80]
    r10 = v7659;

    // 0x141de897e: xor r10, rax
    r10 = t408;

    // 0x141de8981: imul r10, rax
    r10 = t409;

    // 0x141de8985: mov rdi, r10
    rdi = v9832;

    // 0x141de8988: shr rdi, 0x3c
    rdi = t410;

    // 0x141de898c: mov r9, r10
    r9 = v9832;

    // 0x141de8992: shr r9, cl
    r9 = t411;

    // 0x141de8995: mov ecx, edi
    rcx = t412;

    // 0x141de8997: shr r9, cl
    r9 = t413;

    // 0x141de899d: xor r9, r10
    r9 = t414;

    // 0x141de89a0: imul r9, rax
    r9 = t415;

    // 0x141de89a4: xor r9, qword ptr [rbp - 0x118]
    r9 = t416;

    // 0x141de89b9: add rdx, r9
    rdx = t417;

    // 0x141de89bf: mov rax, qword ptr [rbp - 0x120]
    rax = v7916;

    // 0x141de89c6: or rax, qword ptr [rbp - 0x130]
    rax = t418;

    // 0x141de89cd: sete r10b
    r10 = t419;

    // 0x141de89db: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8141;

    // 0x141de89e2: xor rdi, r9
    rdi = t420;

    // 0x141de89e5: imul rdi, r9
    rdi = t421;

    // 0x141de89e9: mov rax, rdi
    rax = v9942;

    // 0x141de89ec: shr rax, 0x3c
    rax = t422;

    // 0x141de89f0: mov r12, rdi
    r12 = v9942;

    // 0x141de89f3: mov cl, byte ptr [rbp - 4]
    rcx = t423;

    // 0x141de89f6: shr r12, cl
    r12 = t424;

    // 0x141de89f9: mov ecx, eax
    rcx = t425;

    // 0x141de89fb: shr r12, cl
    r12 = t426;

    // 0x141de8a0c: mov rax, qword ptr [rbp - 0x58]
    rax = v8034;

    // 0x141de8a10: and eax, r10d
    rax = t427;

    // 0x141de8a17: xor r12, rdi
    r12 = t428;

    // 0x141de8a1a: imul r12, r9
    r12 = t429;

    // 0x141de8a1e: xor r12, qword ptr [rbp - 0xf8]
    r12 = t430;

    // 0x141de8a25: imul rdx, rax
    rdx = t431;

    // 0x141de8a33: sub rax, rdx
    rax = t432;

    // 0x141de8a36: imul rax, qword ptr [rbp - 0x28]
    rax = v10034;

    // 0x141de8a3b: add rax, rdx
    rax = t433;

    // 0x141de8a3e: mov rcx, r12
    rcx = v10021;

    // 0x141de8a41: sub rcx, rax
    rcx = t434;

    // 0x141de8a4e: add r8, rcx
    r8 = t435;

    // 0x141de8a51: imul r8, r15
    r8 = t436;

    // 0x141de8a55: add r8, rax
    r8 = t437;

    // 0x141de8a62: xor rbx, rdx
    rbx = t438;

    // 0x141de8a65: imul rbx, rdx
    rbx = t439;

    // 0x141de8a69: mov rax, rbx
    rax = v10095;

    // 0x141de8a6c: shr rax, 0x3c
    rax = t440;

    // 0x141de8a70: mov r10, rbx
    r10 = v10095;

    // 0x141de8a73: mov cl, byte ptr [rbp - 3]
    rcx = t441;

    // 0x141de8a76: shr r10, cl
    r10 = t442;

    // 0x141de8a79: mov ecx, eax
    rcx = t443;

    // 0x141de8a7b: shr r10, cl
    r10 = t444;

    // 0x141de8a88: sub rsi, r8
    rsi = t445;

    // 0x141de8a8b: imul rsi, qword ptr [rbp - 0x88]
    rsi = v10131;

    // 0x141de8a93: xor r10, rbx
    r10 = t446;

    // 0x141de8a96: imul r10, rdx
    r10 = t447;

    // 0x141de8a9a: xor r10, qword ptr [rbp - 0xc0]
    r10 = t448;

    // 0x141de8aa1: sub r10, r8
    r10 = t449;

    // 0x141de8aa4: sub r10, rsi
    r10 = t450;

    // 0x141de8ab1: add rdx, r10
    rdx = t451;

    // 0x141de8ab4: imul rdx, qword ptr [rbp - 0x10]
    rdx = t452;

    // 0x141de8ac3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8864;

    // 0x141de8aca: xor rcx, rdi
    rcx = t453;

    // 0x141de8acd: imul rcx, rdi
    rcx = t454;

    // 0x141de8ad1: mov rax, rcx
    rax = v10202;

    // 0x141de8ad4: shr rax, 0x3c
    rax = t455;

    // 0x141de8ad8: mov r10, rcx
    r10 = v10202;

    // 0x141de8adb: mov r9, rcx
    r9 = v10202;

    // 0x141de8ade: mov cl, byte ptr [rbp - 1]
    rcx = t456;

    // 0x141de8ae1: shr r10, cl
    r10 = t457;

    // 0x141de8ae4: mov ecx, eax
    rcx = t458;

    // 0x141de8ae6: shr r10, cl
    r10 = t459;

    // 0x141de8ae9: xor r10, r9
    r10 = t460;

    // 0x141de8aec: imul r10, rdi
    r10 = t461;

    // 0x141de8af0: xor r10, r14
    r10 = t462;

    // 0x141de8af3: lea rcx, [rsi + rdx]
    rcx = t463;

    // 0x141de8af7: add rcx, r8
    rcx = t464;

    // 0x141de8afa: sub r10, r8
    r10 = t465;

    // 0x141de8afd: sub r10, rsi
    r10 = t466;

    // 0x141de8b00: sub r10, rdx
    r10 = t467;

    // 0x141de8b0d: sub rax, rcx
    rax = t468;

    // 0x141de8b10: mov r8, qword ptr [rbp - 0x68]
    r8 = v9323;

    // 0x141de8b14: imul rax, r8
    rax = v10292;

    // 0x141de8b18: sub r10, rax
    r10 = t469;

    // 0x141de8b25: add rdx, r10
    rdx = t470;

    // 0x141de8b28: add rcx, qword ptr [rbp - 0x20]
    rcx = t471;

    // 0x141de8b2c: add rcx, rax
    rcx = t472;

    // 0x141de8b39: add rax, rcx
    rax = t473;

    // 0x141de8b3c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9216;

    // 0x141de8b40: imul rdx, rsi
    rdx = t474;

    // 0x141de8b44: add rax, rdx
    rax = t475;

    // 0x141de8b55: mov r14, qword ptr [rbp - 0x40]
    r14 = v8714;

    // 0x141de8b66: sub r11, rcx
    r11 = t476;

    // 0x141de8b73: add r11, rax
    r11 = t477;

    // 0x141de8b78: mov r10b, byte ptr [rbp - 6]
    r10 = t478;

    // 0x141de8b7f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v8414;

    // 0x141de8b86: or rdi, qword ptr [rbp - 0x148]
    rdi = t479;

    // 0x141de8b8d: setne dil
    rdi = t480;

    // 0x141de8b91: or dil, r10b
    rdi = t480;

    // 0x141de8b94: and dil, dl
    rdi = t481;

    // 0x141de8b97: movzx r9d, dil
    r9 = t482;

    // 0x141de8b9b: or r9, qword ptr [rbp - 0x18]
    r9 = t483;

    // 0x141de8b9f: mov r10, r9
    r10 = v10461;

    // 0x141de8ba2: imul r10, r11
    r10 = t484;

    // 0x141de8ba9: mov rdx, r14
    rdx = v10377;

    // 0x141de8bb8: mov r15, qword ptr [rbp - 0x98]
    r15 = v9483;

    // 0x141de8bbf: and edi, r15d
    rdi = t485;

    // 0x141de8bc2: sub rdi, rcx
    rdi = t486;

    // 0x141de8bc5: sub rdi, r10
    rdi = t487;

    // 0x141de8bc8: add rdi, rax
    rdi = t488;

    // 0x141de8bcb: sub r11, r10
    r11 = t489;

    // 0x141de8bce: add r10, rcx
    r10 = t490;

    // 0x141de8bd1: mov rax, r8
    rax = v10300;

    // 0x141de8bd4: imul rdi, r8
    rdi = v10519;

    // 0x141de8bd8: sub r11, rdi
    r11 = t491;

    // 0x141de8bdb: add r10, rdi
    r10 = t492;

    // 0x141de8be8: add r8, r10
    r8 = t493;

    // 0x141de8beb: mov r10, rsi
    r10 = v10350;

    // 0x141de8bee: imul r11, rsi
    r11 = t494;

    // 0x141de8bf2: add r8, r11
    r8 = t495;

    // 0x141de8bf5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8544;

    // 0x141de8bf9: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9431;

    // 0x141de8c00: sub r14, rdi
    r14 = t496;

    // 0x141de8c03: mov rcx, r9
    rcx = v10461;

    // 0x141de8c06: imul rcx, r14
    rcx = t497;

    // 0x141de8c0a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9510;

    // 0x141de8c11: sub rsi, rdi
    rsi = t498;

    // 0x141de8c14: add rdi, rcx
    rdi = t499;

    // 0x141de8c17: sub rsi, rcx
    rsi = t500;

    // 0x141de8c1a: sub r14, rcx
    r14 = t501;

    // 0x141de8c1d: imul rsi, rax
    rsi = v10625;

    // 0x141de8c21: add rdi, rsi
    rdi = t502;

    // 0x141de8c24: sub r14, rsi
    r14 = t503;

    // 0x141de8c27: imul r14, r10
    r14 = t504;

    // 0x141de8c33: shr r15, cl
    r15 = t505;

    // 0x141de8c36: add r14, rdi
    r14 = t506;

    // 0x141de8c39: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9457;

    // 0x141de8c40: sub rdx, r15
    rdx = t507;

    // 0x141de8c4e: or rcx, r10
    rcx = v10575;

    // 0x141de8c51: imul rcx, rdx
    rcx = t508;

    // 0x141de8c55: add rcx, r15
    rcx = t509;

    // 0x141de8c66: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9470;

    // 0x141de8c71: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9305;

    // 0x141de8c75: or rsi, qword ptr [rbp - 0x48]
    rsi = t510;

    // 0x141de8c8b: add r11, r10
    r11 = v10750;

    // 0x141de8ca0: add rsi, r10
    rsi = v10783;

    // 0x141de8ca3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9338;

    // 0x141de8cae: add rsi, r11
    rsi = v10773;

    // 0x141de8cb1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v9496;

    // 0x141de8cb8: mov rdi, r15
    rdi = v10813;

    // 0x141de8cbb: mov rax, qword ptr [rbp - 0xc8]
    rax = v9536;

    // 0x141de8cc2: sub rdi, rax
    rdi = t511;

    // 0x141de8ccc: mov r11, qword ptr [rbp - 0x140]
    r11 = v8819;

    // 0x141de8cd3: or r11, qword ptr [rbp - 0x150]
    r11 = t512;

    // 0x141de8cda: mov r11, qword ptr [rbp - 0x10]
    r11 = v10356;

    // 0x141de8cea: mov r8, qword ptr [rbp - 0xe8]
    r8 = v9399;

    // 0x141de8d03: setne cl
    rcx = t513;

    // 0x141de8d06: or cl, r10b
    rcx = t513;

    // 0x141de8d09: and cl, bl
    rcx = t514;

    // 0x141de8d0b: movzx ecx, cl
    rcx = t515;

    // 0x141de8d0e: or rcx, rdx
    rcx = t516;

    // 0x141de8d11: imul rcx, rdi
    rcx = t517;

    // 0x141de8d15: add rcx, rax
    rcx = t518;

    // 0x141de8d29: imul rcx, qword ptr [rbp - 0x100]
    rcx = t519;

    // 0x141de8d3b: add rsi, rcx
    rsi = t520;

    // 0x141de8d3e: imul rsi, qword ptr [rbp - 0x80]
    rsi = t521;

    // 0x141de8d65: xor rsi, r15
    rsi = t522;

    // 0x141de8d68: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9523;

    // 0x141de8d6f: mov rax, qword ptr [rbp - 0x30]
    rax = v9553;

    // 0x141de8d73: sub rdi, rax
    rdi = v11022;

    // 0x141de8d76: imul r9, rdi
    r9 = t523;

    // 0x141de8d7a: sub rsi, rax
    rsi = v11015;

    // 0x141de8d7d: lea rcx, [r9 + rax]
    rcx = v11034;

    // 0x141de8d81: sub rsi, r9
    rsi = t524;

    // 0x141de8d84: sub rdi, r9
    rdi = t525;

    // 0x141de8d87: mov r10, qword ptr [rbp - 0x68]
    r10 = v9323;

    // 0x141de8d8b: imul rsi, r10
    rsi = v11048;

    // 0x141de8d8f: add rcx, rsi
    rcx = t526;

    // 0x141de8d92: sub rdi, rsi
    rdi = t527;

    // 0x141de8d95: mov rbx, qword ptr [rbp - 0x70]
    rbx = v9216;

    // 0x141de8d99: imul rdi, rbx
    rdi = t528;

    // 0x141de8d9d: add rdi, rcx
    rdi = t529;

    // 0x141de8db1: add rcx, qword ptr [rbp - 0x38]
    rcx = t530;

    // 0x141de8db5: mov rax, qword ptr [rbp - 0x58]
    rax = v9992;

    // 0x141de8db9: imul rcx, rax
    rcx = t531;

    // 0x141de8dbd: sub r12, rcx
    r12 = t532;

    // 0x141de8dca: add rdx, r12
    rdx = t533;

    // 0x141de8dcd: add rcx, qword ptr [rbp - 0x20]
    rcx = t534;

    // 0x141de8ddb: add rsi, rcx
    rsi = t535;

    // 0x141de8dde: mov r8, qword ptr [rbp - 0x48]
    r8 = v8441;

    // 0x141de8de2: imul rdx, r8
    rdx = t536;

    // 0x141de8de6: add rsi, rdx
    rsi = t537;

    // 0x141de8dfa: imul rcx, rax
    rcx = t538;

    // 0x141de8e08: imul rsi, rax
    rsi = t539;

    // 0x141de8e16: add rdx, rsi
    rdx = t540;

    // 0x141de8e19: imul rdx, qword ptr [rbp - 0x28]
    rdx = v11202;

    // 0x141de8e1e: sub rsi, rdx
    rsi = t541;

    // 0x141de8e2b: add rdi, rsi
    rdi = t542;

    // 0x141de8e2e: imul rdi, r8
    rdi = t543;

    // 0x141de8e32: sub rsi, rdi
    rsi = t544;

    // 0x141de8e3f: add r8, rsi
    r8 = t545;

    // 0x141de8e42: imul r8, qword ptr [rbp - 0x18]
    r8 = t546;

    // 0x141de8e47: sub rsi, r8
    rsi = t547;

    // 0x141de8e54: add r9, rsi
    r9 = t548;

    // 0x141de8e57: imul r9, r10
    r9 = v11268;

    // 0x141de8e5b: sub rsi, r9
    rsi = t549;

    // 0x141de8e68: add r10, rsi
    r10 = t550;

    // 0x141de8e6b: imul r10, rbx
    r10 = t551;

    // 0x141de8e6f: add rcx, qword ptr [rbp - 0x110]
    rcx = t552;

    // 0x141de8e76: add rcx, rdx
    rcx = t553;

    // 0x141de8e79: add rcx, rdi
    rcx = t554;

    // 0x141de8e7c: add rcx, r8
    rcx = t555;

    // 0x141de8e7f: add rcx, r9
    rcx = t556;

    // 0x141de8e82: add rcx, r10
    rcx = t557;

    // 0x141de8e8f: add rdx, rcx
    rdx = t558;

    // 0x141de8e92: add rdx, r11
    rdx = t559;

    // 0x141de8e95: mov r12, r13
    r12 = v9429;

    // 0x141de8e9f: pop rbp
    rbp = v7400;

    // 0x14041317c: mov rsp, r12
    rsp = v11368;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10581;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10689;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10880;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6599;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10736;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10805;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10946;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7198;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10981;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11092;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023885d: mov rbx, r9
    rbx = v11426;

    // 0x140238860: mov ebp, r8d
    rbp = t560;

    // 0x140238863: mov rsi, rdx
    rsi = v11452;

    // 0x140238866: mov r15, rcx
    r15 = v11396;

    // 0x140238873: imul rdx, rax
    rdx = t561;

    // 0x140238877: mov r12, rdx
    r12 = v11577;

    // 0x14023887a: shr r12, 0x20
    r12 = t562;

    // 0x14023887e: mov rcx, rdx
    rcx = v11577;

    // 0x140238881: shr rcx, 0x3c
    rcx = t563;

    // 0x140238885: shr r12, cl
    r12 = t564;

    // 0x140238888: xor r12, rdx
    r12 = t565;

    // 0x14023888b: imul r12, rax
    r12 = t566;

    // 0x14023888f: xor r12, rsi
    r12 = t567;

    // 0x140238892: shl rbx, 2
    rbx = t568;

    // 0x1402388a0: imul rax, r12
    rax = t569;

    // 0x1402388ae: xor r8, rax
    r8 = t570;

    // 0x1402388b1: xor r14d, r14d
    r14 = 0x0;

    // 0x1402388b4: lea rdi, [rsp + 0xa0]
    rdi = 0x7fff001fedc0;

    // 0x1402388bc: mov rcx, rdi
    rcx = v11653;

    // 0x14027c200: mov rax, rcx
    rax = v11655;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fec90;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t571;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t572;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t573;
    *(uint8_t*)0x7fff001fee4e = t574;
    *(uint8_t*)0x7fff001fee4d = t575;
    *(uint8_t*)0x7fff001fee4c = t576;
    *(uint8_t*)0x7fff001fee4b = t577;
    *(uint8_t*)0x7fff001fee4a = t578;
    *(uint8_t*)0x7fff001fee49 = t579;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t580;
    *(uint8_t*)0x7fff001fee76 = t581;
    *(uint8_t*)0x7fff001fee75 = t582;
    *(uint8_t*)0x7fff001fee74 = t583;
    *(uint8_t*)0x7fff001fee73 = t584;
    *(uint8_t*)0x7fff001fee72 = t585;
    *(uint8_t*)0x7fff001fee71 = t586;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t587;
    *(uint8_t*)0x7fff001fee96 = t588;
    *(uint8_t*)0x7fff001fee95 = t589;
    *(uint8_t*)0x7fff001fee94 = t590;
    *(uint8_t*)0x7fff001fee93 = t591;
    *(uint8_t*)0x7fff001fee92 = t592;
    *(uint8_t*)0x7fff001fee91 = t593;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t594;
    *(uint8_t*)0x7fff001feece = t595;
    *(uint8_t*)0x7fff001feecd = t596;
    *(uint8_t*)0x7fff001feecc = t597;
    *(uint8_t*)0x7fff001feecb = t598;
    *(uint8_t*)0x7fff001feeca = t599;
    *(uint8_t*)0x7fff001feec9 = t600;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t615;
    *(uint8_t*)0x7fff001fef3e = t616;
    *(uint8_t*)0x7fff001fef3d = t617;
    *(uint8_t*)0x7fff001fef3c = t618;
    *(uint8_t*)0x7fff001fef3b = t619;
    *(uint8_t*)0x7fff001fef3a = t620;
    *(uint8_t*)0x7fff001fef39 = t621;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t622;
    *(uint8_t*)0x7fff001fef46 = t623;
    *(uint8_t*)0x7fff001fef45 = t624;
    *(uint8_t*)0x7fff001fef44 = t625;
    *(uint8_t*)0x7fff001fef43 = t626;
    *(uint8_t*)0x7fff001fef42 = t627;
    *(uint8_t*)0x7fff001fef41 = t628;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t629;
    *(uint8_t*)0x7fff001fef66 = t630;
    *(uint8_t*)0x7fff001fef65 = t631;
    *(uint8_t*)0x7fff001fef64 = t632;
    *(uint8_t*)0x7fff001fef63 = t633;
    *(uint8_t*)0x7fff001fef62 = t634;
    *(uint8_t*)0x7fff001fef61 = t635;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t636;
    *(uint8_t*)0x7fff001fef96 = t637;
    *(uint8_t*)0x7fff001fef95 = t638;
    *(uint8_t*)0x7fff001fef94 = t639;
    *(uint8_t*)0x7fff001fef93 = t640;
    *(uint8_t*)0x7fff001fef92 = t641;
    *(uint8_t*)0x7fff001fef91 = t642;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t643;
    *(uint8_t*)0x7fff001fef9e = t644;
    *(uint8_t*)0x7fff001fef9d = t645;
    *(uint8_t*)0x7fff001fef9c = t646;
    *(uint8_t*)0x7fff001fef9b = t647;
    *(uint8_t*)0x7fff001fef9a = t648;
    *(uint8_t*)0x7fff001fef99 = t649;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t650;
    *(uint8_t*)0x7fff001fefb6 = t651;
    *(uint8_t*)0x7fff001fefb5 = t652;
    *(uint8_t*)0x7fff001fefb4 = t653;
    *(uint8_t*)0x7fff001fefb3 = t654;
    *(uint8_t*)0x7fff001fefb2 = t655;
    *(uint8_t*)0x7fff001fefb1 = t656;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403aace8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140012a72: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140012a83: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d09047: push rbp
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d0906c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe29d50846c88ac31;

    // 0x140d0907f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe29d50846c88ac32;

    // 0x140d09085: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2832;

    // 0x140d09097: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v2855;

    // 0x140d090aa: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6c47b9febb3925ca;

    // 0x140d090c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5452ddee1a7ee1d6;

    // 0x140d090ca: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2910;

    // 0x140d09103: mov ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x140d09112: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140d09130: mov ecx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x140d09155: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v3081;

    // 0x140d0915c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3099;

    // 0x140d0916a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t666;
    *(uint8_t*)0x7fff001feda6 = t667;
    *(uint8_t*)0x7fff001feda5 = t668;
    *(uint8_t*)0x7fff001feda4 = t669;
    *(uint8_t*)0x7fff001feda3 = t670;
    *(uint8_t*)0x7fff001feda2 = t671;
    *(uint8_t*)0x7fff001feda1 = t672;
    *(uint64_t*)0x7fff001feda0 = v2927;

    // 0x140d0918f: mov ecx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x140d0919b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t674;
    *(uint8_t*)0x7fff001fed9e = t675;
    *(uint8_t*)0x7fff001fed9d = t676;
    *(uint8_t*)0x7fff001fed9c = t677;
    *(uint8_t*)0x7fff001fed9b = t678;
    *(uint8_t*)0x7fff001fed9a = t679;
    *(uint8_t*)0x7fff001fed99 = t680;
    *(uint64_t*)0x7fff001fed98 = v3050;

    // 0x140d091b4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t681;
    *(uint8_t*)0x7fff001fedbe = t682;
    *(uint8_t*)0x7fff001fedbd = t683;
    *(uint8_t*)0x7fff001fedbc = t684;
    *(uint8_t*)0x7fff001fedbb = t685;
    *(uint8_t*)0x7fff001fedba = t686;
    *(uint8_t*)0x7fff001fedb9 = t687;
    *(uint64_t*)0x7fff001fedb8 = v3210;

    // 0x140d091bb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3228;

    // 0x140d091e3: mov ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x140d09200: cmp r8, rcx
    *(bytes<0>*)<sym> = t689;

    // 0x140d09206: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3328;

    // 0x140d0920d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3341;

    // 0x140d09242: mov ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x140d09271: mov ecx, edx
    *(bytes<0>*)<sym> = t691;

    // 0x140d0929a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t692;
    *(uint8_t*)0x7fff001fee2e = t693;
    *(uint8_t*)0x7fff001fee2d = t694;
    *(uint8_t*)0x7fff001fee2c = t695;
    *(uint8_t*)0x7fff001fee2b = t696;
    *(uint8_t*)0x7fff001fee2a = t697;
    *(uint8_t*)0x7fff001fee29 = t698;
    *(uint64_t*)0x7fff001fee28 = v3356;

    // 0x140d092b8: mov ecx, edx
    *(bytes<0>*)<sym> = t699;

    // 0x140d092c7: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t700;
    *(uint8_t*)0x7fff001fee0e = t701;
    *(uint8_t*)0x7fff001fee0d = t702;
    *(uint8_t*)0x7fff001fee0c = t703;
    *(uint8_t*)0x7fff001fee0b = t704;
    *(uint8_t*)0x7fff001fee0a = t705;
    *(uint8_t*)0x7fff001fee09 = t706;
    *(uint64_t*)0x7fff001fee08 = v3481;

    // 0x140d092db: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2889;

    // 0x140d0930c: mov ecx, eax
    *(bytes<0>*)<sym> = t707;

    // 0x140d09328: cmp r12, rax
    *(bytes<0>*)<sym> = t708;

    // 0x140d09339: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3714;

    // 0x140d093d0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3734;

    // 0x140d09401: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3870;

    // 0x140d09466: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6573955f4d2adb09;

    // 0x140d0947a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4083;

    // 0x140d09484: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4103;

    // 0x140d0949e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4144;

    // 0x140d094a9: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4159;

    // 0x140d09525: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t709;
    *(uint8_t*)0x7fff001fed26 = t710;
    *(uint8_t*)0x7fff001fed25 = t711;
    *(uint8_t*)0x7fff001fed24 = t712;
    *(uint8_t*)0x7fff001fed23 = t713;
    *(uint8_t*)0x7fff001fed22 = t714;
    *(uint8_t*)0x7fff001fed21 = t715;
    *(uint64_t*)0x7fff001fed20 = v4278;

    // 0x140d0952f: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4293;

    // 0x140d0953a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t716;
    *(uint8_t*)0x7fff001fed56 = t717;
    *(uint8_t*)0x7fff001fed55 = t718;
    *(uint8_t*)0x7fff001fed54 = t719;
    *(uint8_t*)0x7fff001fed53 = t720;
    *(uint8_t*)0x7fff001fed52 = t721;
    *(uint8_t*)0x7fff001fed51 = t722;
    *(uint64_t*)0x7fff001fed50 = v4306;

    // 0x140d09548: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4319;

    // 0x140d09556: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v4332;

    // 0x140d0956b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t723;
    *(uint8_t*)0x7fff001fede6 = t724;
    *(uint8_t*)0x7fff001fede5 = t725;
    *(uint8_t*)0x7fff001fede4 = t726;
    *(uint8_t*)0x7fff001fede3 = t727;
    *(uint8_t*)0x7fff001fede2 = t728;
    *(uint8_t*)0x7fff001fede1 = t729;
    *(uint64_t*)0x7fff001fede0 = v4347;

    // 0x140d0957d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t730;
    *(uint8_t*)0x7fff001fee26 = t731;
    *(uint8_t*)0x7fff001fee25 = t732;
    *(uint8_t*)0x7fff001fee24 = t733;
    *(uint8_t*)0x7fff001fee23 = t734;
    *(uint8_t*)0x7fff001fee22 = t735;
    *(uint8_t*)0x7fff001fee21 = t736;
    *(uint64_t*)0x7fff001fee20 = v4362;

    // 0x140d09590: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4379;

    // 0x140d095a5: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4394;

    // 0x140d095cd: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4220;

    // 0x140d095e8: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4467;

    // 0x140d096d9: mov qword ptr [rax + r15], rdx
    *(uint64_t*)0x7fff001fed18 = v4734;

    // 0x140d096fe: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4565;

    // 0x140d09715: mov ecx, edi
    *(bytes<0>*)<sym> = t737;

    // 0x140d09744: mov ecx, edi
    *(bytes<0>*)<sym> = t738;

    // 0x140d09783: mov ecx, edi
    *(bytes<0>*)<sym> = t739;

    // 0x140d097ac: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t740;
    *(uint8_t*)0x7fff001fed5e = t741;
    *(uint8_t*)0x7fff001fed5d = t742;
    *(uint8_t*)0x7fff001fed5c = t743;
    *(uint8_t*)0x7fff001fed5b = t744;
    *(uint8_t*)0x7fff001fed5a = t745;
    *(uint8_t*)0x7fff001fed59 = t746;
    *(uint64_t*)0x7fff001fed58 = v4360;

    // 0x140d097c9: mov ecx, edi
    *(bytes<0>*)<sym> = t747;

    // 0x140d09810: mov ecx, edi
    *(bytes<0>*)<sym> = t748;

    // 0x140d09829: cmp rbx, rax
    *(bytes<0>*)<sym> = t749;

    // 0x140d09834: and eax, edx
    *(bytes<0>*)<sym> = t750;

    // 0x140d09836: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t751;
    *(uint8_t*)0x7fff001fedae = t752;
    *(uint8_t*)0x7fff001fedad = t753;
    *(uint8_t*)0x7fff001fedac = t754;
    *(uint8_t*)0x7fff001fedab = t755;
    *(uint8_t*)0x7fff001fedaa = t756;
    *(uint8_t*)0x7fff001feda9 = t757;
    *(uint64_t*)0x7fff001feda8 = v5161;

    // 0x140d0985d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5187;

    // 0x140d09897: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t758;
    *(uint8_t*)0x7fff001fedb6 = t759;
    *(uint8_t*)0x7fff001fedb5 = t760;
    *(uint8_t*)0x7fff001fedb4 = t761;
    *(uint8_t*)0x7fff001fedb3 = t762;
    *(uint8_t*)0x7fff001fedb2 = t763;
    *(uint8_t*)0x7fff001fedb1 = t764;
    *(uint64_t*)0x7fff001fedb0 = v5270;

    // 0x140d098a8: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t765;
    *(uint8_t*)0x7fff001fedbe = t766;
    *(uint8_t*)0x7fff001fedbd = t767;
    *(uint8_t*)0x7fff001fedbc = t768;
    *(uint8_t*)0x7fff001fedbb = t769;
    *(uint8_t*)0x7fff001fedba = t770;
    *(uint8_t*)0x7fff001fedb9 = t771;
    *(uint64_t*)0x7fff001fedb8 = v5303;

    // 0x140d098af: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v5322;

    // 0x140d098d7: mov ecx, esi
    *(bytes<0>*)<sym> = t772;

    // 0x140d09904: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t773;
    *(uint8_t*)0x7fff001fedfe = t774;
    *(uint8_t*)0x7fff001fedfd = t775;
    *(uint8_t*)0x7fff001fedfc = t776;
    *(uint8_t*)0x7fff001fedfb = t777;
    *(uint8_t*)0x7fff001fedfa = t778;
    *(uint8_t*)0x7fff001fedf9 = t779;
    *(uint64_t*)0x7fff001fedf8 = v5430;

    // 0x140d09944: mov ecx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x140d099e3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5243;

    // 0x140d099ef: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5705;

    // 0x140d09a00: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5722;

    // 0x140d09a0d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t781;
    *(uint8_t*)0x7fff001fee06 = t782;
    *(uint8_t*)0x7fff001fee05 = t783;
    *(uint8_t*)0x7fff001fee04 = t784;
    *(uint8_t*)0x7fff001fee03 = t785;
    *(uint8_t*)0x7fff001fee02 = t786;
    *(uint8_t*)0x7fff001fee01 = t787;
    *(uint64_t*)0x7fff001fee00 = v5749;

    // 0x140d09a14: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5768;

    // 0x140d09acd: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t788;
    *(uint8_t*)0x7fff001fed96 = t789;
    *(uint8_t*)0x7fff001fed95 = t790;
    *(uint8_t*)0x7fff001fed94 = t791;
    *(uint8_t*)0x7fff001fed93 = t792;
    *(uint8_t*)0x7fff001fed92 = t793;
    *(uint8_t*)0x7fff001fed91 = t794;
    *(uint64_t*)0x7fff001fed90 = v6008;

    // 0x140d09ad8: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t788;
    *(uint8_t*)0x7fff001fee46 = t789;
    *(uint8_t*)0x7fff001fee45 = t790;
    *(uint8_t*)0x7fff001fee44 = t791;
    *(uint8_t*)0x7fff001fee43 = t792;
    *(uint8_t*)0x7fff001fee42 = t793;
    *(uint8_t*)0x7fff001fee41 = t794;
    *(uint64_t*)0x7fff001fee40 = v6008;

    // 0x140d09adc: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t795;
    *(uint8_t*)0x7fff001fee4e = t796;
    *(uint8_t*)0x7fff001fee4d = t797;
    *(uint8_t*)0x7fff001fee4c = t798;
    *(uint8_t*)0x7fff001fee4b = t799;
    *(uint8_t*)0x7fff001fee4a = t800;
    *(uint8_t*)0x7fff001fee49 = t801;
    *(uint64_t*)0x7fff001fee48 = v5990;

    // 0x140d09b11: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6086;

    // 0x140d09b94: mov qword ptr [r13 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t802;
    *(uint8_t*)0x7fff001fee76 = t803;
    *(uint8_t*)0x7fff001fee75 = t804;
    *(uint8_t*)0x7fff001fee74 = t805;
    *(uint8_t*)0x7fff001fee73 = t806;
    *(uint8_t*)0x7fff001fee72 = t807;
    *(uint8_t*)0x7fff001fee71 = t808;
    *(uint64_t*)0x7fff001fee70 = v6253;

    // 0x140d09bd7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t809;
    *(uint8_t*)0x7fff001fee0e = t810;
    *(uint8_t*)0x7fff001fee0d = t811;
    *(uint8_t*)0x7fff001fee0c = t812;
    *(uint8_t*)0x7fff001fee0b = t813;
    *(uint8_t*)0x7fff001fee0a = t814;
    *(uint8_t*)0x7fff001fee09 = t815;
    *(uint64_t*)0x7fff001fee08 = v6315;

    // 0x140d09c02: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6358;

    // 0x140d09c38: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t816;
    *(uint8_t*)0x7fff001fee8e = t817;
    *(uint8_t*)0x7fff001fee8d = t818;
    *(uint8_t*)0x7fff001fee8c = t819;
    *(uint8_t*)0x7fff001fee8b = t820;
    *(uint8_t*)0x7fff001fee8a = t821;
    *(uint8_t*)0x7fff001fee89 = t822;
    *(uint64_t*)0x7fff001fee88 = v6430;

    // 0x140d09cab: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t823;
    *(uint8_t*)0x7fff001fee96 = t824;
    *(uint8_t*)0x7fff001fee95 = t825;
    *(uint8_t*)0x7fff001fee94 = t826;
    *(uint8_t*)0x7fff001fee93 = t827;
    *(uint8_t*)0x7fff001fee92 = t828;
    *(uint8_t*)0x7fff001fee91 = t829;
    *(uint64_t*)0x7fff001fee90 = v6599;

    // 0x140d09cc5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6622;

    // 0x140d09d7c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6777;

    // 0x140d09d97: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6804;

    // 0x140d09da9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t830;
    *(uint8_t*)0x7fff001fee26 = t831;
    *(uint8_t*)0x7fff001fee25 = t832;
    *(uint8_t*)0x7fff001fee24 = t833;
    *(uint8_t*)0x7fff001fee23 = t834;
    *(uint8_t*)0x7fff001fee22 = t835;
    *(uint8_t*)0x7fff001fee21 = t836;
    *(uint64_t*)0x7fff001fee20 = v6825;

    // 0x140d09dca: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6878;

    // 0x140d09df3: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6856;

    // 0x140d09e18: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6996;

    // 0x140d09e71: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v7113;

    // 0x140d09e97: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v7177;

    // 0x140d09ea6: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t837;
    *(uint8_t*)0x7fff001fef66 = t838;
    *(uint8_t*)0x7fff001fef65 = t839;
    *(uint8_t*)0x7fff001fef64 = t840;
    *(uint8_t*)0x7fff001fef63 = t841;
    *(uint8_t*)0x7fff001fef62 = t842;
    *(uint8_t*)0x7fff001fef61 = t843;
    *(uint64_t*)0x7fff001fef60 = v7198;

    // 0x140d09ec5: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t844;
    *(uint8_t*)0x7fff001fefb6 = t845;
    *(uint8_t*)0x7fff001fefb5 = t846;
    *(uint8_t*)0x7fff001fefb4 = t847;
    *(uint8_t*)0x7fff001fefb3 = t848;
    *(uint8_t*)0x7fff001fefb2 = t849;
    *(uint8_t*)0x7fff001fefb1 = t850;
    *(uint64_t*)0x7fff001fefb0 = v7247;

    // 0x140d09ee6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7286;

    // 0x140d09ef5: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7305;

    // 0x141de8171: push rbp
    *(uint8_t*)0x7fff001fee37 = t851;
    *(uint8_t*)0x7fff001fee36 = t852;
    *(uint8_t*)0x7fff001fee35 = t853;
    *(uint8_t*)0x7fff001fee34 = t854;
    *(uint8_t*)0x7fff001fee33 = t855;
    *(uint8_t*)0x7fff001fee32 = t856;
    *(uint8_t*)0x7fff001fee31 = t857;
    *(uint64_t*)0x7fff001fee30 = v7400;

    // 0x141de8184: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v7427;

    // 0x141de81a7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x34d8b33a3c8ba4a5;

    // 0x141de81aa: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x141de81b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x34d8b33a3c8ba4a6;

    // 0x141de81cd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6611ed0acecb4370;

    // 0x141de81e6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6611ed0acecb436f;

    // 0x141de81ec: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141de81f5: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v7525;

    // 0x141de8206: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7540;

    // 0x141de8224: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7589;

    // 0x141de8237: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2086c90efe206dd4;

    // 0x141de823d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7627;

    // 0x141de8276: mov ecx, edx
    *(bytes<0>*)<sym> = t858;

    // 0x141de829f: mov ecx, edx
    *(bytes<0>*)<sym> = t859;

    // 0x141de82c4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t860;
    *(uint8_t*)0x7fff001fed06 = t861;
    *(uint8_t*)0x7fff001fed05 = t862;
    *(uint8_t*)0x7fff001fed04 = t863;
    *(uint8_t*)0x7fff001fed03 = t864;
    *(uint8_t*)0x7fff001fed02 = t865;
    *(uint8_t*)0x7fff001fed01 = t866;
    *(uint64_t*)0x7fff001fed00 = v7787;

    // 0x141de82ce: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7805;

    // 0x141de82dc: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t867;
    *(uint8_t*)0x7fff001fedb6 = t868;
    *(uint8_t*)0x7fff001fedb5 = t869;
    *(uint8_t*)0x7fff001fedb4 = t870;
    *(uint8_t*)0x7fff001fedb3 = t871;
    *(uint8_t*)0x7fff001fedb2 = t872;
    *(uint8_t*)0x7fff001fedb1 = t873;
    *(uint64_t*)0x7fff001fedb0 = v7659;

    // 0x141de82f4: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = 0x66;

    // 0x141de82fe: mov ecx, edx
    *(bytes<0>*)<sym> = t874;

    // 0x141de830a: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t875;
    *(uint8_t*)0x7fff001fed1e = t876;
    *(uint8_t*)0x7fff001fed1d = t877;
    *(uint8_t*)0x7fff001fed1c = t878;
    *(uint8_t*)0x7fff001fed1b = t879;
    *(uint8_t*)0x7fff001fed1a = t880;
    *(uint8_t*)0x7fff001fed19 = t881;
    *(uint64_t*)0x7fff001fed18 = v7756;

    // 0x141de8323: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t882;
    *(uint8_t*)0x7fff001fed16 = t883;
    *(uint8_t*)0x7fff001fed15 = t884;
    *(uint8_t*)0x7fff001fed14 = t885;
    *(uint8_t*)0x7fff001fed13 = t886;
    *(uint8_t*)0x7fff001fed12 = t887;
    *(uint8_t*)0x7fff001fed11 = t888;
    *(uint64_t*)0x7fff001fed10 = v7916;

    // 0x141de832d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7934;

    // 0x141de8355: mov ecx, edx
    *(bytes<0>*)<sym> = t889;

    // 0x141de8372: cmp r10, rcx
    *(bytes<0>*)<sym> = t890;

    // 0x141de8378: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8034;

    // 0x141de837f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8047;

    // 0x141de83ba: mov ecx, esi
    *(bytes<0>*)<sym> = t891;

    // 0x141de83f0: mov ecx, esi
    *(bytes<0>*)<sym> = t892;

    // 0x141de8419: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t893;
    *(uint8_t*)0x7fff001fed46 = t894;
    *(uint8_t*)0x7fff001fed45 = t895;
    *(uint8_t*)0x7fff001fed44 = t896;
    *(uint8_t*)0x7fff001fed43 = t897;
    *(uint8_t*)0x7fff001fed42 = t898;
    *(uint8_t*)0x7fff001fed41 = t899;
    *(uint64_t*)0x7fff001fed40 = v8141;

    // 0x141de8434: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0xe0;

    // 0x141de843b: mov ecx, esi
    *(bytes<0>*)<sym> = t900;

    // 0x141de844d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t901;
    *(uint8_t*)0x7fff001fed3e = t902;
    *(uint8_t*)0x7fff001fed3d = t903;
    *(uint8_t*)0x7fff001fed3c = t904;
    *(uint8_t*)0x7fff001fed3b = t905;
    *(uint8_t*)0x7fff001fed3a = t906;
    *(uint8_t*)0x7fff001fed39 = t907;
    *(uint64_t*)0x7fff001fed38 = v8133;

    // 0x141de846a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t908;
    *(uint8_t*)0x7fff001fecee = t909;
    *(uint8_t*)0x7fff001feced = t910;
    *(uint8_t*)0x7fff001fecec = t911;
    *(uint8_t*)0x7fff001feceb = t912;
    *(uint8_t*)0x7fff001fecea = t913;
    *(uint8_t*)0x7fff001fece9 = t914;
    *(uint64_t*)0x7fff001fece8 = v8322;

    // 0x141de8498: mov ecx, esi
    *(bytes<0>*)<sym> = t915;

    // 0x141de84b7: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t916;
    *(uint8_t*)0x7fff001fecfe = t917;
    *(uint8_t*)0x7fff001fecfd = t918;
    *(uint8_t*)0x7fff001fecfc = t919;
    *(uint8_t*)0x7fff001fecfb = t920;
    *(uint8_t*)0x7fff001fecfa = t921;
    *(uint8_t*)0x7fff001fecf9 = t922;
    *(uint64_t*)0x7fff001fecf8 = v8414;

    // 0x141de84c6: movzx ecx, dil
    *(bytes<0>*)<sym> = t923;
    *(bytes<0>*)<sym> = t924;

    // 0x141de84ca: and eax, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x141de84cc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t926;
    *(uint8_t*)0x7fff001fedee = t927;
    *(uint8_t*)0x7fff001feded = t928;
    *(uint8_t*)0x7fff001fedec = t929;
    *(uint8_t*)0x7fff001fedeb = t930;
    *(uint8_t*)0x7fff001fedea = t931;
    *(uint8_t*)0x7fff001fede9 = t932;
    *(uint64_t*)0x7fff001fede8 = v8441;

    // 0x141de8509: mov ecx, esi
    *(bytes<0>*)<sym> = t933;

    // 0x141de853b: mov ecx, esi
    *(bytes<0>*)<sym> = t934;

    // 0x141de8567: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t935;
    *(uint8_t*)0x7fff001fedd6 = t936;
    *(uint8_t*)0x7fff001fedd5 = t937;
    *(uint8_t*)0x7fff001fedd4 = t938;
    *(uint8_t*)0x7fff001fedd3 = t939;
    *(uint8_t*)0x7fff001fedd2 = t940;
    *(uint8_t*)0x7fff001fedd1 = t941;
    *(uint64_t*)0x7fff001fedd0 = v8544;

    // 0x141de857e: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x22;

    // 0x141de8584: mov ecx, esi
    *(bytes<0>*)<sym> = t942;

    // 0x141de8593: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t943;
    *(uint8_t*)0x7fff001fed76 = t944;
    *(uint8_t*)0x7fff001fed75 = t945;
    *(uint8_t*)0x7fff001fed74 = t946;
    *(uint8_t*)0x7fff001fed73 = t947;
    *(uint8_t*)0x7fff001fed72 = t948;
    *(uint8_t*)0x7fff001fed71 = t949;
    *(uint64_t*)0x7fff001fed70 = v8594;

    // 0x141de85b7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t950;
    *(uint8_t*)0x7fff001fece6 = t951;
    *(uint8_t*)0x7fff001fece5 = t952;
    *(uint8_t*)0x7fff001fece4 = t953;
    *(uint8_t*)0x7fff001fece3 = t954;
    *(uint8_t*)0x7fff001fece2 = t955;
    *(uint8_t*)0x7fff001fece1 = t956;
    *(uint64_t*)0x7fff001fece0 = v8727;

    // 0x141de85e4: mov ecx, esi
    *(bytes<0>*)<sym> = t957;

    // 0x141de8603: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t958;
    *(uint8_t*)0x7fff001fecf6 = t959;
    *(uint8_t*)0x7fff001fecf5 = t960;
    *(uint8_t*)0x7fff001fecf4 = t961;
    *(uint8_t*)0x7fff001fecf3 = t962;
    *(uint8_t*)0x7fff001fecf2 = t963;
    *(uint8_t*)0x7fff001fecf1 = t964;
    *(uint64_t*)0x7fff001fecf0 = v8819;

    // 0x141de8612: movzx ecx, dl
    *(bytes<0>*)<sym> = t965;
    *(bytes<0>*)<sym> = t966;

    // 0x141de8615: and eax, ecx
    *(bytes<0>*)<sym> = t967;

    // 0x141de8617: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t968;
    *(uint8_t*)0x7fff001fee26 = t969;
    *(uint8_t*)0x7fff001fee25 = t970;
    *(uint8_t*)0x7fff001fee24 = t971;
    *(uint8_t*)0x7fff001fee23 = t972;
    *(uint8_t*)0x7fff001fee22 = t973;
    *(uint8_t*)0x7fff001fee21 = t974;
    *(uint64_t*)0x7fff001fee20 = v8846;

    // 0x141de863e: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xf9;
    *(uint8_t*)0x7fff001fedf6 = 0x5d;
    *(uint8_t*)0x7fff001fedf5 = 0x28;
    *(uint8_t*)0x7fff001fedf4 = 0xe;
    *(uint8_t*)0x7fff001fedf3 = 0xe1;
    *(uint8_t*)0x7fff001fedf2 = 0x89;
    *(uint8_t*)0x7fff001fedf1 = 0x4;
    *(uint64_t*)0x7fff001fedf0 = v8714;

    // 0x141de8653: mov ecx, edi
    *(bytes<0>*)<sym> = t975;

    // 0x141de8683: mov ecx, edi
    *(bytes<0>*)<sym> = t976;

    // 0x141de86ac: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t977;
    *(uint8_t*)0x7fff001feda6 = t978;
    *(uint8_t*)0x7fff001feda5 = t979;
    *(uint8_t*)0x7fff001feda4 = t980;
    *(uint8_t*)0x7fff001feda3 = t981;
    *(uint8_t*)0x7fff001feda2 = t982;
    *(uint8_t*)0x7fff001feda1 = t983;
    *(uint64_t*)0x7fff001feda0 = v8864;

    // 0x141de86c7: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141de86ce: mov ecx, edi
    *(bytes<0>*)<sym> = t984;

    // 0x141de871e: mov ecx, eax
    *(bytes<0>*)<sym> = t985;

    // 0x141de873a: cmp r10, rax
    *(bytes<0>*)<sym> = t986;

    // 0x141de8745: movzx eax, dl
    *(bytes<0>*)<sym> = t987;
    *(bytes<0>*)<sym> = t988;

    // 0x141de8748: and ecx, eax
    *(bytes<0>*)<sym> = t989;

    // 0x141de874d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t990;
    *(uint8_t*)0x7fff001fedc6 = t991;
    *(uint8_t*)0x7fff001fedc5 = t992;
    *(uint8_t*)0x7fff001fedc4 = t993;
    *(uint8_t*)0x7fff001fedc3 = t994;
    *(uint8_t*)0x7fff001fedc2 = t995;
    *(uint8_t*)0x7fff001fedc1 = t996;
    *(uint64_t*)0x7fff001fedc0 = v9216;

    // 0x141de8755: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9236;

    // 0x141de876c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9272;

    // 0x141de877a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t997;
    *(uint8_t*)0x7fff001fee1e = t998;
    *(uint8_t*)0x7fff001fee1d = t999;
    *(uint8_t*)0x7fff001fee1c = t1000;
    *(uint8_t*)0x7fff001fee1b = t1001;
    *(uint8_t*)0x7fff001fee1a = t1002;
    *(uint8_t*)0x7fff001fee19 = t1003;
    *(uint64_t*)0x7fff001fee18 = v9287;

    // 0x141de8781: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t1004;
    *(uint8_t*)0x7fff001fede6 = t1005;
    *(uint8_t*)0x7fff001fede5 = t1006;
    *(uint8_t*)0x7fff001fede4 = t1007;
    *(uint8_t*)0x7fff001fede3 = t1008;
    *(uint8_t*)0x7fff001fede2 = t1009;
    *(uint8_t*)0x7fff001fede1 = t1010;
    *(uint64_t*)0x7fff001fede0 = v9305;

    // 0x141de8788: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9323;

    // 0x141de8792: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t1011;
    *(uint8_t*)0x7fff001fed56 = t1012;
    *(uint8_t*)0x7fff001fed55 = t1013;
    *(uint8_t*)0x7fff001fed54 = t1014;
    *(uint8_t*)0x7fff001fed53 = t1015;
    *(uint8_t*)0x7fff001fed52 = t1016;
    *(uint8_t*)0x7fff001fed51 = t1017;
    *(uint64_t*)0x7fff001fed50 = v9338;

    // 0x141de87a3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t1018;
    *(uint8_t*)0x7fff001fed36 = t1019;
    *(uint8_t*)0x7fff001fed35 = t1020;
    *(uint8_t*)0x7fff001fed34 = t1021;
    *(uint8_t*)0x7fff001fed33 = t1022;
    *(uint8_t*)0x7fff001fed32 = t1023;
    *(uint8_t*)0x7fff001fed31 = t1024;
    *(uint64_t*)0x7fff001fed30 = v9365;

    // 0x141de87cb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t1025;
    *(uint8_t*)0x7fff001fed4e = t1026;
    *(uint8_t*)0x7fff001fed4d = t1027;
    *(uint8_t*)0x7fff001fed4c = t1028;
    *(uint8_t*)0x7fff001fed4b = t1029;
    *(uint8_t*)0x7fff001fed4a = t1030;
    *(uint8_t*)0x7fff001fed49 = t1031;
    *(uint64_t*)0x7fff001fed48 = v9399;

    // 0x141de87d6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1032;
    *(uint8_t*)0x7fff001fee16 = t1033;
    *(uint8_t*)0x7fff001fee15 = t1034;
    *(uint8_t*)0x7fff001fee14 = t1035;
    *(uint8_t*)0x7fff001fee13 = t1036;
    *(uint8_t*)0x7fff001fee12 = t1037;
    *(uint8_t*)0x7fff001fee11 = t1038;
    *(uint64_t*)0x7fff001fee10 = v9414;

    // 0x141de87e7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1039;
    *(uint8_t*)0x7fff001fed8e = t1040;
    *(uint8_t*)0x7fff001fed8d = t1041;
    *(uint8_t*)0x7fff001fed8c = t1042;
    *(uint8_t*)0x7fff001fed8b = t1043;
    *(uint8_t*)0x7fff001fed8a = t1044;
    *(uint8_t*)0x7fff001fed89 = t1045;
    *(uint64_t*)0x7fff001fed88 = v9431;

    // 0x141de87f6: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v9444;

    // 0x141de8805: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1046;
    *(uint8_t*)0x7fff001fed7e = t1047;
    *(uint8_t*)0x7fff001fed7d = t1048;
    *(uint8_t*)0x7fff001fed7c = t1049;
    *(uint8_t*)0x7fff001fed7b = t1050;
    *(uint8_t*)0x7fff001fed7a = t1051;
    *(uint8_t*)0x7fff001fed79 = t1052;
    *(uint64_t*)0x7fff001fed78 = v9457;

    // 0x141de8814: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9470;

    // 0x141de8823: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1053;
    *(uint8_t*)0x7fff001fed9e = t1054;
    *(uint8_t*)0x7fff001fed9d = t1055;
    *(uint8_t*)0x7fff001fed9c = t1056;
    *(uint8_t*)0x7fff001fed9b = t1057;
    *(uint8_t*)0x7fff001fed9a = t1058;
    *(uint8_t*)0x7fff001fed99 = t1059;
    *(uint64_t*)0x7fff001fed98 = v9483;

    // 0x141de8832: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t1060;
    *(uint8_t*)0x7fff001fed66 = t1061;
    *(uint8_t*)0x7fff001fed65 = t1062;
    *(uint8_t*)0x7fff001fed64 = t1063;
    *(uint8_t*)0x7fff001fed63 = t1064;
    *(uint8_t*)0x7fff001fed62 = t1065;
    *(uint8_t*)0x7fff001fed61 = t1066;
    *(uint64_t*)0x7fff001fed60 = v9496;

    // 0x141de8839: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t1067;

    // 0x141de8841: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t1068;
    *(uint8_t*)0x7fff001fed96 = t1069;
    *(uint8_t*)0x7fff001fed95 = t1070;
    *(uint8_t*)0x7fff001fed94 = t1071;
    *(uint8_t*)0x7fff001fed93 = t841;
    *(uint8_t*)0x7fff001fed92 = t842;
    *(uint8_t*)0x7fff001fed91 = t843;
    *(uint64_t*)0x7fff001fed90 = v9510;

    // 0x141de8850: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1072;
    *(uint8_t*)0x7fff001fed2e = t1073;
    *(uint8_t*)0x7fff001fed2d = t1074;
    *(uint8_t*)0x7fff001fed2c = t1075;
    *(uint8_t*)0x7fff001fed2b = t1076;
    *(uint8_t*)0x7fff001fed2a = t1077;
    *(uint8_t*)0x7fff001fed29 = t1078;
    *(uint64_t*)0x7fff001fed28 = v9523;

    // 0x141de885f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xdf;
    *(uint8_t*)0x7fff001fed6e = 0x99;
    *(uint8_t*)0x7fff001fed6d = 0x24;
    *(uint8_t*)0x7fff001fed6c = 0x4f;
    *(uint8_t*)0x7fff001fed6b = 0xee;
    *(uint8_t*)0x7fff001fed6a = 0xc5;
    *(uint8_t*)0x7fff001fed69 = 0x78;
    *(uint64_t*)0x7fff001fed68 = v9536;

    // 0x141de8878: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9553;

    // 0x141de888a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2086c90efe206dd3;

    // 0x141de888d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141de88ad: cmp rcx, 0x35
    *(bytes<0>*)<sym> = t1079;

    // 0x141de88b1: adc eax, 0
    *(bytes<0>*)<sym> = t1080;

    // 0x141de88d7: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint64_t*)0x35 = v9652;

    // 0x141de8995: mov ecx, edi
    *(bytes<0>*)<sym> = t1081;

    // 0x141de89ab: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t1082;
    *(uint8_t*)0x7fff001fedfe = t1083;
    *(uint8_t*)0x7fff001fedfd = t1084;
    *(uint8_t*)0x7fff001fedfc = t1085;
    *(uint8_t*)0x7fff001fedfb = t1086;
    *(uint8_t*)0x7fff001fedfa = t1087;
    *(uint8_t*)0x7fff001fedf9 = t1088;
    *(uint64_t*)0x7fff001fedf8 = v9885;

    // 0x141de89f9: mov ecx, eax
    *(bytes<0>*)<sym> = t1089;

    // 0x141de8a08: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x88;
    *(uint64_t*)0x7fff001ff008 = v9866;

    // 0x141de8a10: and eax, r10d
    *(bytes<0>*)<sym> = t1090;

    // 0x141de8a13: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1091;
    *(uint8_t*)0x7fff001fedde = t1092;
    *(uint8_t*)0x7fff001feddd = t1093;
    *(uint8_t*)0x7fff001feddc = t1094;
    *(uint8_t*)0x7fff001feddb = t1095;
    *(uint8_t*)0x7fff001fedda = t1096;
    *(uint8_t*)0x7fff001fedd9 = t1097;
    *(uint64_t*)0x7fff001fedd8 = v9992;

    // 0x141de8a79: mov ecx, eax
    *(bytes<0>*)<sym> = t1098;

    // 0x141de8ae4: mov ecx, eax
    *(bytes<0>*)<sym> = t1099;

    // 0x141de8b47: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1100;
    *(uint8_t*)0x7fff001fee26 = t1101;
    *(uint8_t*)0x7fff001fee25 = t1102;
    *(uint8_t*)0x7fff001fee24 = t1103;
    *(uint8_t*)0x7fff001fee23 = t1104;
    *(uint8_t*)0x7fff001fee22 = t1105;
    *(uint8_t*)0x7fff001fee21 = t1106;
    *(uint64_t*)0x7fff001fee20 = v10356;

    // 0x141de8b97: movzx r9d, dil
    *(bytes<0>*)<sym> = t1107;
    *(bytes<0>*)<sym> = t1108;

    // 0x141de8bbf: and edi, r15d
    *(bytes<0>*)<sym> = t1109;

    // 0x141de8cde: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = t1110;
    *(uint8_t*)0x7fff001fee46 = t1111;
    *(uint8_t*)0x7fff001fee45 = t1112;
    *(uint8_t*)0x7fff001fee44 = t1113;
    *(uint8_t*)0x7fff001fee43 = t1114;
    *(uint8_t*)0x7fff001fee42 = t1115;
    *(uint8_t*)0x7fff001fee41 = t1116;
    *(uint64_t*)0x7fff001fee40 = v10845;

    // 0x141de8ce2: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1117;
    *(uint8_t*)0x7fff001fee4e = t1118;
    *(uint8_t*)0x7fff001fee4d = t1119;
    *(uint8_t*)0x7fff001fee4c = t1120;
    *(uint8_t*)0x7fff001fee4b = t1121;
    *(uint8_t*)0x7fff001fee4a = t1122;
    *(uint8_t*)0x7fff001fee49 = t1123;
    *(uint64_t*)0x7fff001fee48 = v10581;

    // 0x141de8ce6: mov qword ptr [r13 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t1124;
    *(uint8_t*)0x7fff001fee76 = t1125;
    *(uint8_t*)0x7fff001fee75 = t1126;
    *(uint8_t*)0x7fff001fee74 = t1127;
    *(uint8_t*)0x7fff001fee73 = t1128;
    *(uint8_t*)0x7fff001fee72 = t1129;
    *(uint8_t*)0x7fff001fee71 = t1130;
    *(uint64_t*)0x7fff001fee70 = v10689;

    // 0x141de8cf1: mov qword ptr [r13 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t1131;
    *(uint8_t*)0x7fff001fee8e = t1132;
    *(uint8_t*)0x7fff001fee8d = t1133;
    *(uint8_t*)0x7fff001fee8c = t1134;
    *(uint8_t*)0x7fff001fee8b = t1135;
    *(uint8_t*)0x7fff001fee8a = t1136;
    *(uint8_t*)0x7fff001fee89 = t1137;
    *(uint64_t*)0x7fff001fee88 = v10880;

    // 0x141de8cf5: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1138;
    *(uint8_t*)0x7fff001fef2e = t1139;
    *(uint8_t*)0x7fff001fef2d = t1140;
    *(uint8_t*)0x7fff001fef2c = t1141;
    *(uint8_t*)0x7fff001fef2b = t1142;
    *(uint8_t*)0x7fff001fef2a = t1143;
    *(uint8_t*)0x7fff001fef29 = t1144;
    *(uint64_t*)0x7fff001fef28 = v10736;

    // 0x141de8cfc: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10805;

    // 0x141de8d0b: movzx ecx, cl
    *(bytes<0>*)<sym> = t1145;
    *(bytes<0>*)<sym> = t1146;

    // 0x141de8d18: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1147;
    *(uint8_t*)0x7fff001fef46 = t1148;
    *(uint8_t*)0x7fff001fef45 = t1149;
    *(uint8_t*)0x7fff001fef44 = t1150;
    *(uint8_t*)0x7fff001fef43 = t1151;
    *(uint8_t*)0x7fff001fef42 = t1152;
    *(uint8_t*)0x7fff001fef41 = t1153;
    *(uint64_t*)0x7fff001fef40 = v10946;

    // 0x141de8d43: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t1154;
    *(uint8_t*)0x7fff001fef9e = t1155;
    *(uint8_t*)0x7fff001fef9d = t1156;
    *(uint8_t*)0x7fff001fef9c = t1157;
    *(uint8_t*)0x7fff001fef9b = t1158;
    *(uint8_t*)0x7fff001fef9a = t1159;
    *(uint8_t*)0x7fff001fef99 = t1160;
    *(uint64_t*)0x7fff001fef98 = v10981;

    // 0x141de8da0: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1161;
    *(uint8_t*)0x7fff001fefb6 = t1162;
    *(uint8_t*)0x7fff001fefb5 = t1163;
    *(uint8_t*)0x7fff001fefb4 = t1164;
    *(uint8_t*)0x7fff001fefb3 = t1165;
    *(uint8_t*)0x7fff001fefb2 = t1166;
    *(uint8_t*)0x7fff001fefb1 = t1167;
    *(uint64_t*)0x7fff001fefb0 = v11092;

    // 0x141de8de9: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1168;
    *(uint8_t*)0x7fff001fefde = t1169;
    *(uint8_t*)0x7fff001fefdd = t1170;
    *(uint8_t*)0x7fff001fefdc = t1171;
    *(uint8_t*)0x7fff001fefdb = t1172;
    *(uint8_t*)0x7fff001fefda = t1173;
    *(uint8_t*)0x7fff001fefd9 = t1174;
    *(uint64_t*)0x7fff001fefd8 = v11169;

    // 0x14041317f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x140413184;

    // 0x14041318c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x140413190;

    // 0x14023884c: push r15
    *(uint8_t*)0x7fff001feff7 = t1175;
    *(uint8_t*)0x7fff001feff6 = t1176;
    *(uint8_t*)0x7fff001feff5 = t1177;
    *(uint8_t*)0x7fff001feff4 = t1178;
    *(uint8_t*)0x7fff001feff3 = t1179;
    *(uint8_t*)0x7fff001feff2 = t1180;
    *(uint8_t*)0x7fff001feff1 = t1181;
    *(uint64_t*)0x7fff001feff0 = v11432;

    // 0x14023884e: push r14
    *(uint8_t*)0x7fff001fefef = t1182;
    *(uint8_t*)0x7fff001fefee = t1183;
    *(uint8_t*)0x7fff001fefed = t1184;
    *(uint8_t*)0x7fff001fefec = t1185;
    *(uint8_t*)0x7fff001fefeb = t1186;
    *(uint8_t*)0x7fff001fefea = t1187;
    *(uint8_t*)0x7fff001fefe9 = t1188;
    *(uint64_t*)0x7fff001fefe8 = v11408;

    // 0x140238850: push r12
    *(uint8_t*)0x7fff001fefe7 = t1189;
    *(uint8_t*)0x7fff001fefe6 = t1190;
    *(uint8_t*)0x7fff001fefe5 = t1191;
    *(uint8_t*)0x7fff001fefe4 = t1192;
    *(uint8_t*)0x7fff001fefe3 = t1193;
    *(uint8_t*)0x7fff001fefe2 = t1194;
    *(uint8_t*)0x7fff001fefe1 = t1195;
    *(uint64_t*)0x7fff001fefe0 = v11406;

    // 0x140238852: push rsi
    *(uint8_t*)0x7fff001fefdf = t1196;
    *(uint8_t*)0x7fff001fefde = t1197;
    *(uint8_t*)0x7fff001fefdd = t1198;
    *(uint8_t*)0x7fff001fefdc = t1199;
    *(uint8_t*)0x7fff001fefdb = t1200;
    *(uint8_t*)0x7fff001fefda = t1201;
    *(uint8_t*)0x7fff001fefd9 = t1202;
    *(uint64_t*)0x7fff001fefd8 = v11416;

    // 0x140238853: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1203;
    *(uint8_t*)0x7fff001fefd6 = t1204;
    *(uint8_t*)0x7fff001fefd5 = t1205;
    *(uint8_t*)0x7fff001fefd4 = t1206;
    *(uint8_t*)0x7fff001fefd3 = t1207;
    *(uint8_t*)0x7fff001fefd2 = t1208;
    *(uint8_t*)0x7fff001fefd1 = t1209;
    *(uint64_t*)0x7fff001fefd0 = v11448;

    // 0x140238854: push rbp
    *(uint8_t*)0x7fff001fefcf = t1210;
    *(uint8_t*)0x7fff001fefce = t1211;
    *(uint8_t*)0x7fff001fefcd = t1212;
    *(uint8_t*)0x7fff001fefcc = t1213;
    *(uint8_t*)0x7fff001fefcb = t1214;
    *(uint8_t*)0x7fff001fefca = t1215;
    *(uint8_t*)0x7fff001fefc9 = t1216;
    *(uint64_t*)0x7fff001fefc8 = v11438;

    // 0x140238855: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1217;
    *(uint8_t*)0x7fff001fefc6 = t1218;
    *(uint8_t*)0x7fff001fefc5 = t1219;
    *(uint8_t*)0x7fff001fefc4 = t1220;
    *(uint8_t*)0x7fff001fefc3 = t1221;
    *(uint8_t*)0x7fff001fefc2 = t1222;
    *(uint8_t*)0x7fff001fefc1 = t1223;
    *(uint64_t*)0x7fff001fefc0 = v11446;

    // 0x140238860: mov ebp, r8d
    *(bytes<0>*)<sym> = t1224;

    // 0x1402388c1: call 0x14027c200
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x23;
    *(uint8_t*)0x7fff001fed19 = 0x88;
    *(uint64_t*)0x7fff001fed18 = 0x1402388c6;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1225;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1226;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v11653;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x27;
    *(uint8_t*)0x7fff001fed09 = 0xc3;
    *(uint64_t*)0x7fff001fed08 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fed07 = 0x1;
    *(uint8_t*)0x7fff001fed06 = 0x1;
    *(uint8_t*)0x7fff001fed05 = 0x1;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x1;
    *(uint8_t*)0x7fff001fed02 = 0x1;
    *(uint8_t*)0x7fff001fed01 = 0x1;
    *(uint64_t*)0x7fff001fed00 = v11680;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fecff = t1227;
    *(uint8_t*)0x7fff001fecfe = t1228;
    *(uint8_t*)0x7fff001fecfd = t1229;
    *(uint8_t*)0x7fff001fecfc = t1230;
    *(uint8_t*)0x7fff001fecfb = t1231;
    *(uint8_t*)0x7fff001fecfa = t1232;
    *(uint8_t*)0x7fff001fecf9 = t1233;
    *(uint64_t*)0x7fff001fecf8 = v11639;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11682;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xed;
    *(uint64_t*)0x7fff001fece8 = v11655;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v11676;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x27;
    *(uint8_t*)0x7fff001feca9 = 0xc3;
    *(uint64_t*)0x7fff001feca8 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001feca7 = t1234;
    *(uint8_t*)0x7fff001feca6 = t1235;
    *(uint8_t*)0x7fff001feca5 = t1236;
    *(uint8_t*)0x7fff001feca4 = t1237;
    *(uint8_t*)0x7fff001feca3 = t1238;
    *(uint8_t*)0x7fff001feca2 = t1239;
    *(uint8_t*)0x7fff001feca1 = t1240;
    *(uint64_t*)0x7fff001feca0 = v11624;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x3;
    *(uint8_t*)0x7fff001fec91 = 0x6;
    *(uint8_t*)0x7fff001fec90 = 0xa9;
    *(uint32_t*)0x7fff001fec90 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fec97 = 0x2;
    *(uint8_t*)0x7fff001fec96 = 0x10;
    *(uint8_t*)0x7fff001fec95 = 0x8;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xba;
    *(uint8_t*)0x7fff001fec99 = 0xe3;
    *(uint8_t*)0x7fff001fec98 = 0xff;
    *(uint32_t*)0x7fff001fec98 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fec9f = 0xbf;
    *(uint8_t*)0x7fff001fec9e = 0xeb;
    *(uint8_t*)0x7fff001fec9d = 0xfb;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint32_t*)0x7fff001fec9c = 0xbfebfbff;
```
