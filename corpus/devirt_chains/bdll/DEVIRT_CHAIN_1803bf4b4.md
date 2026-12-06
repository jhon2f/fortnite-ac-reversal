# Devirtualized pseudocode — chain bdll_1803bf4b4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf4b4` |
| seed | `0x70301e3c721ba702` |
| insns_emulated | `3907` |
| expected_insns | `1173` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1169 |
| raw mem_writes | 6543 |
| stmts after lifting | 2594 |
| constant-only writes before fold | 1257 |
| constant-only writes after fold  | 1257 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 724 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b2f
```

## CSE common sub-expressions

```
    t1 = (v2995 * v2792)
    t2 = (v3001 >> 0x22)
    t3 = (v3097 * v3082)
    t4 = -(v3114)
    t5 = (v3116 & v3124)
    t6 = (v3133 - v3003)
    t7 = (v3099 >> 0x22)
    t8 = zext<?>(v3158)
    t9 = zext<?>(v3167)
   t10 = (v3135 & v3124)
   t11 = zext<?>(v3191)
   t12 = (v3192 << 0x22)
   t13 = (v3200 | v3176)
   t14 = (v3216 ^ v3214)
   t15 = (v3218 * v3214)
   t16 = (v3229 >> 0x3c)
   t17 = (v3238 >> 0x20)
   t18 = (v3240 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t19 = (v3247 ^ v3225)
   t20 = (v3254 * v3214)
   t21 = (v3267 ^ v3265)
   t22 = (v3269 * v3265)
   t23 = (v3280 >> 0x3c)
   t24 = (v3291 >> 0x20)
   t25 = (v3293 >> (zext<64>(extract<7:0>(v3282)) & 0x3f))
   t26 = (v3300 ^ v3276)
   t27 = (v3307 * v3265)
   t28 = zext<?>(v3318)
   t29 = zext<?>(v3321)
   t30 = (v3314 ^ v3261)
   t31 = (v3336 ^ v3329)
   t32 = (v3345 + v3338)
   t33 = (v3355 & v3040)
   t34 = (v3364 >> 0x11)
   t35 = (v3366 & v3040)
   t36 = (v3417 + v2055)
   t37 = concat(extract<63:8>(v3445), (extract<7:0>(v3321) ^ 0x7c))
   t38 = concat(extract<63:8>(v3445), ((extract<7:0>(v3321) ^ 0x7c) + 0xc3))
   t39 = zext<?>(v3462)
   t40 = concat(extract<63:8>(v3463), (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) & 0x1f))
   t41 = concat(extract<63:8>(v3472), (extract<7:0>(v3321) ^ 0xce))
   t42 = concat(extract<63:8>(v3472), ((extract<7:0>(v3321) ^ 0xce) + 0x17))
   t43 = zext<?>(v3489)
   t44 = zext<?>(v3497)
   t45 = zext<?>(v3500)
   t46 = zext<?>(v3510)
   t47 = zext<?>(v3546)
   t48 = concat(0x0, (extract<15:0>(v3500) + zext<?>(v3556)))
   t49 = zext<?>(v3570)
   t50 = zext<?>(v3573)
   t51 = zext<?>(v3581)
   t52 = zext<?>(v3589)
   t53 = zext<?>(v3594)
   t54 = concat(extract<63:8>(v3590), (extract<7:0>((v3582 + v3481)) | ((extract<7:0>(v3321) ^ 0x7c) + 0xc3)))
   t55 = concat(extract<63:8>(v3595), (extract<7:0>((v3590 + v3454)) - (extract<7:0>((v3582 + v3481)) | ((extract<7:0>(v3321) ^ 0x7c) + 0xc3))))
   t56 = concat(extract<63:8>(v3592), (extract<7:0>((v3582 + v3481)) & 0x1f))
   t57 = concat(extract<63:8>(v3604), (extract<7:0>((v3590 + v3454)) & 0x1f))
   t58 = concat(extract<63:8>(v3472), (((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5))
   t59 = concat(extract<63:8>(v3445), (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5))
   t60 = concat(extract<63:8>(v3472), ((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)))
   t61 = zext<?>(v3658)
   t62 = concat(extract<63:8>(v3659), (((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) | (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)))
   t63 = concat(extract<63:8>(v3472), ((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) + (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3670)))
   t64 = concat(extract<63:8>(v3595), ((extract<7:0>((v3590 + v3454)) - (extract<7:0>((v3582 + v3481)) | ((extract<7:0>(v3321) ^ 0x7c) + 0xc3))) & 0x1f))
   t65 = concat(extract<63:8>(v3472), (((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) + (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3670)) - ((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) | (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3693))))
   t66 = concat(extract<63:8>(v3472), ((((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) + (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3670)) - ((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) | (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3693))) << 0x5))
   t67 = concat(extract<63:8>(v3472), (((((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) + (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3670)) - ((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) | (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3693))) << 0x5) | ((extract<7:0>((v3590 + v3454)) - (extract<7:0>((v3582 + v3481)) | ((extract<7:0>(v3321) ^ 0x7c) + 0xc3))) & 0x1f)))
   t68 = zext<?>(v3721)
   t69 = zext<?>(v3729)
   t70 = zext<?>(v3748)
   t71 = (v3767 * v3749)
   t72 = (v3926 & v3928)
   t73 = (v3937 + v3857)
   t74 = (v3939 & v3928)
   t75 = (v3954 >> 0x22)
   t76 = zext<?>(v3971)
   t77 = (v3972 << 0x22)
   t78 = (v3980 | v3947)
   t79 = (v4087 - v3987)
   t80 = (v4068 - v3987)
   t81 = (v3987 + v4099)
   t82 = (v4103 - v4099)
   t83 = (v4089 - v4099)
   t84 = (v4111 + v4135)
   t85 = (v4127 - v4135)
   t86 = concat(0x0, -(extract<7:0>(v3816)))
   t87 = concat(0x0, zext<16>(-(extract<7:0>(v3816))))
   t88 = zext<?>(v4876)
   t89 = concat(extract<63:8>(v4877), (extract<7:0>(v4874) - 0x5d))
   t90 = concat(extract<63:8>(v4870), (-(extract<7:0>(v3816)) + (extract<7:0>(v4874) - 0x5d)))
   t91 = concat(0x0, zext<16>((-(extract<7:0>(v3816)) + (extract<7:0>(v4874) - 0x5d))))
   t92 = concat(extract<63:8>(v4895), ((-(extract<7:0>(v3816)) + (extract<7:0>(v4874) - 0x5d)) + 0x5d))
   t93 = (v5045 ^ v5043)
   t94 = (v5047 * v5043)
   t95 = (v5058 >> 0x3c)
   t96 = (v5067 >> 0x20)
   t97 = (v5069 >> (zext<64>(extract<7:0>(v5060)) & 0x3f))
   t98 = (v5076 ^ v5054)
   t99 = (v5093 * v5043)
  t100 = (v5106 ^ v5104)
  t101 = (v5108 * v5104)
  t102 = (v5119 >> 0x3c)
  t103 = (v5128 >> 0x20)
  t104 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
  t105 = (v5137 ^ v5115)
  t106 = (v4874 ^ v5153)
  t107 = (v5157 * v5153)
  t108 = (v5168 >> 0x3c)
  t109 = (v5177 >> 0x20)
  t110 = (v5179 >> (zext<64>(extract<7:0>(v5170)) & 0x3f))
  t111 = (v5151 * v5104)
  t112 = (v5186 ^ v5164)
  t113 = (v5197 * v5153)
  t114 = (v5210 ^ v5208)
  t115 = (v5212 * v5208)
  t116 = (v5223 >> 0x3c)
  t117 = (v5232 >> 0x20)
  t118 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
  t119 = (v5241 ^ v5219)
  t120 = (v5248 * v5208)
  t121 = (v5204 ^ v5255)
  t122 = (v5266 ^ v5259)
  t123 = (v5277 ^ v5275)
  t124 = (v5292 * v5275)
  t125 = (v5303 >> 0x3c)
  t126 = (v5312 >> 0x20)
  t127 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
  t128 = (v5321 ^ v5299)
  t129 = (v5328 * v5275)
  t130 = (v5335 ^ v5255)
  t131 = (v5346 ^ v5339)
  t132 = (v5193 ^ v5100)
  t133 = (v5373 + v5355)
  t134 = (v5348 | v5268)
  t135 = concat(0x0, ((v5395 == 1) ? 0x1 : 0x0))
  t136 = (v5412 ^ v5410)
  t137 = (v5414 * v5410)
  t138 = (v5425 >> 0x3c)
  t139 = (v5434 >> 0x20)
  t140 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
  t141 = (v5443 ^ v5421)
  t142 = (v5450 * v5410)
  t143 = (v5457 ^ v5255)
  t144 = (v5468 ^ v5461)
  t145 = concat(0x0, ((v5482 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v5497)
  t147 = (v5507 ^ v5505)
  t148 = (v5509 * v5505)
  t149 = (v5520 >> 0x3c)
  t150 = (v5529 >> 0x20)
  t151 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t152 = (v5538 ^ v5516)
  t153 = (v5545 * v5505)
  t154 = (v5552 ^ v5100)
  t155 = (v5563 ^ v5556)
  t156 = (v5587 ^ v5585)
  t157 = (v5589 * v5585)
  t158 = (v5600 >> 0x3c)
  t159 = (v5609 >> 0x20)
  t160 = (v5611 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t161 = (v5618 ^ v5596)
  t162 = (v5625 * v5585)
  t163 = (v5632 ^ v5100)
  t164 = (v5643 ^ v5636)
  t165 = (v5645 | v5572)
  t166 = concat(0x0, ((v5675 == 1) ? 0x1 : 0x0))
  t167 = (v3207 ^ v5679)
  t168 = (v5681 * v5679)
  t169 = (v5692 >> 0x3c)
  t170 = (v5701 >> 0x20)
  t171 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
  t172 = (v5710 ^ v5688)
  t173 = (v5730 * v5679)
  t174 = (v5737 ^ v5100)
  t175 = (v5748 ^ v5741)
  t176 = concat(0x0, ((v5755 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v5772)
  t178 = zext<?>(v5780)
  t179 = (v5375 * v5788)
  t180 = (v6016 - v5990)
  t181 = concat(extract<63:8>(v5498), 0x0)
  t182 = (v6026 + v5990)
  t183 = (v6224 - v6216)
  t184 = (v6234 + v6226)
  t185 = (v6452 - v6248)
  t186 = (v6676 - v6248)
  t187 = (v6678 - v6475)
  t188 = (v6734 + v6686)
  t189 = (v6895 + v6248)
  t190 = (v6918 - v6897)
  t191 = (v6897 + v3803)
  t192 = (v7116 - v6248)
  t193 = (v7118 - v6475)
  t194 = (v7150 + v7142)
  t195 = (v7209 - v7207)
  t196 = (v7211 + v7219)
  t197 = (v7253 - v7207)
  t198 = (v7263 + v7219)
  t199 = (v7279 - v7297)
  t200 = (v7287 + v7297)
  t201 = (v7317 + v7309)
  t202 = (v7359 - v7361)
  t203 = -(v7361)
  t204 = (v7385 + v7409)
  t205 = (v7401 - v7409)
  t206 = (0x1 + v7465)
  t207 = (v7467 & v7469)
  t208 = zext<?>(v7488)
  t209 = (v7489 << 0x22)
  t210 = (v7497 | v7471)
  t211 = (v7511 * v7504)
  t212 = (v7517 * v7504)
  t213 = (v7465 + v7519)
  t214 = (v7550 * v5781)
  t215 = (v7519 - v7558)
  t216 = (v7542 + v7562)
  t217 = (v7578 * v7580)
  t218 = (v7582 + v7562)
  t219 = (v7594 + v7562)
  t220 = (v7562 + v7580)
  t221 = (v7558 + v7513)
  t222 = (v7586 - v7622)
  t223 = (v7596 - v7622)
  t224 = (v7604 - v7622)
  t225 = (v7612 + v7622)
  t226 = (v7670 - v7686)
  t227 = (v7678 + v7686)
  t228 = (v7718 * v3749)
  t229 = (v7789 | v5390)
  t230 = concat(0x0, ((v7796 == 0) ? 0x1 : 0x0))
  t231 = (v7800 | v5565)
  t232 = (v7802 | v5645)
  t233 = concat(0x0, ((v7821 == 0) ? 0x1 : 0x0))
  t234 = zext<?>(v7875)
  t235 = (v7885 | v7876)
  t236 = (v7876 | v7769)
  t237 = (v7901 * v3784)
  t238 = (v7908 + v7720)
  t239 = (v7894 * v7931)
  t240 = (v7939 * v7937)
  t241 = (v7941 + v3099)
  t242 = (v7953 * v7931)
  t243 = (v7955 + v3857)
  t244 = (v7933 * v7967)
  t245 = (v7931 * v7937)
  t246 = (v7959 + v7969)
  t247 = (v7973 + v7969)
  t248 = (v7945 + v7995)
  t249 = (v7993 - v7995)
  t250 = (v8137 + v5355)
  t251 = (v8139 * v8147)
  t252 = (v8153 - v8149)
  t253 = (v8163 + v8155)
  t254 = (v8173 * v8147)
  t255 = (v8179 + v8175)
  t256 = (v8175 - v8189)
  t257 = (v8199 + v8207)
  t258 = -(v8215)
  t259 = zext<?>(v8255)
  t260 = zext<?>(v8270)
  t261 = (v8279 * v8271)
  t262 = (v8271 + v8243)
  t263 = (v8281 + v8243)
  t264 = (v8233 + v8301)
  t265 = (v8293 - v8301)
  t266 = -(v8301)
  t267 = (v8390 * v3730)
  t268 = (v8392 + v8386)
  t269 = (v8396 * v8147)
  t270 = (v8380 + v8414)
  t271 = (v8404 - v8414)
  t272 = (v8434 + v8418)
  t273 = (v8465 - v8457)
  t274 = (v8475 + v8467)
  t275 = (v7109 - v8457)
  t276 = (v8509 - v8499)
  t277 = (v8533 + v8525)
  t278 = (v8499 + v3803)
  t279 = (v8559 + v8551)
  t280 = (v8594 * v8412)
  t281 = (v8596 + v3831)
  t282 = (v8616 + v8608)
  t283 = (v8608 - v8626)
  t284 = (v8207 + v8630)
  t285 = (v8658 + v8650)
  t286 = (v8680 + v8672)
  t287 = (v8189 + v8600)
  t288 = (v8702 + v8626)
  t289 = (v8742 + v8734)
  t290 = (v8744 + v7175)
  t291 = (v8978 * v8976)
  t292 = (v8984 >> 0x20)
  t293 = (v8993 >> 0x3c)
  t294 = (v8986 >> (zext<64>(extract<7:0>(v8995)) & 0x3f))
  t295 = (v8980 ^ v9002)
  t296 = (v9040 * v8976)
  t297 = (v9047 ^ v8814)
  t298 = (v9102 * v9051)
  t299 = (v9108 ^ v9104)
  t300 = zext<?>(v9130)
  t301 = (v9140 * v9051)
  t302 = (v9146 ^ v9142)
  t303 = (((~(v9195) & ~(v9199)) == 1) ? v9148 : v9191)
  t304 = (v9203 * v9051)
  t305 = (v9209 ^ v8814)
  t306 = (v9222 ^ v9205)
  t307 = (v9236 * v9051)
  t308 = (v9242 - v9238)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2049)
  t338 = extract<55:48>(v2049)
  t339 = extract<47:40>(v2049)
  t340 = extract<39:32>(v2049)
  t341 = extract<31:24>(v2049)
  t342 = extract<23:16>(v2049)
  t343 = extract<15:8>(v2049)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2247)
  t366 = extract<55:48>(v2247)
  t367 = extract<47:40>(v2247)
  t368 = extract<39:32>(v2247)
  t369 = extract<31:24>(v2247)
  t370 = extract<23:16>(v2247)
  t371 = extract<15:8>(v2247)
  t372 = extract<63:56>(v2058)
  t373 = extract<55:48>(v2058)
  t374 = extract<47:40>(v2058)
  t375 = extract<39:32>(v2058)
  t376 = extract<31:24>(v2058)
  t377 = extract<23:16>(v2058)
  t378 = extract<15:8>(v2058)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2792)
  t394 = extract<55:48>(v2792)
  t395 = extract<47:40>(v2792)
  t396 = extract<39:32>(v2792)
  t397 = extract<31:24>(v2792)
  t398 = extract<23:16>(v2792)
  t399 = extract<15:8>(v2792)
  t400 = extract<63:56>(v2997)
  t401 = extract<55:48>(v2997)
  t402 = extract<47:40>(v2997)
  t403 = extract<39:32>(v2997)
  t404 = extract<31:24>(v2997)
  t405 = extract<23:16>(v2997)
  t406 = extract<15:8>(v2997)
  t407 = extract<63:56>(v3016)
  t408 = extract<55:48>(v3016)
  t409 = extract<47:40>(v3016)
  t410 = extract<39:32>(v3016)
  t411 = extract<31:24>(v3016)
  t412 = extract<23:16>(v3016)
  t413 = extract<15:8>(v3016)
  t414 = extract<63:56>(v3082)
  t415 = extract<55:48>(v3082)
  t416 = extract<47:40>(v3082)
  t417 = extract<39:32>(v3082)
  t418 = extract<31:24>(v3082)
  t419 = extract<23:16>(v3082)
  t420 = extract<15:8>(v3082)
  t421 = extract<63:56>(v3099)
  t422 = extract<55:48>(v3099)
  t423 = extract<47:40>(v3099)
  t424 = extract<39:32>(v3099)
  t425 = extract<31:24>(v3099)
  t426 = extract<23:16>(v3099)
  t427 = extract<15:8>(v3099)
  t428 = (v3126 - 0x1)
  t429 = ((extract<31:0>(v3143) + 0xffffffff) + zext<?>(v3152))
  t430 = (v3158 - extract<31:0>(v3023))
  t431 = (v3176 - v3126)
  t432 = (v3167 + zext<?>(v3185))
  t433 = extract<31:0>(v3261)
  t434 = (v3318 ^ extract<31:0>(v3314))
  t435 = extract<63:56>(v3424)
  t436 = extract<55:48>(v3424)
  t437 = extract<47:40>(v3424)
  t438 = extract<39:32>(v3424)
  t439 = extract<31:24>(v3424)
  t440 = extract<23:16>(v3424)
  t441 = extract<15:8>(v3424)
  t442 = extract<31:0>(v3454)
  t443 = (v3321 ^ 0x6683335)
  t444 = extract<31:0>((0xffffffff807d9a20 + v3490))
  t445 = (v3497 >> 0x13)
  t446 = (v3489 + 0x807d9a20)
  t447 = (v3510 & 0x7ffff)
  t448 = extract<31:0>(v3562)
  t449 = (v3570 >> 0x9)
  t450 = (v3573 & 0xf)
  t451 = extract<31:0>((v3582 + v3481))
  t452 = extract<31:0>((v3590 + v3454))
  t453 = ((extract<7:0>((v3582 + v3481)) & 0x1f) - extract<7:0>(v3581))
  t454 = extract<31:0>(v3650)
  t455 = ((extract<7:0>((v3590 + v3454)) & 0x1f) - (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) & 0x1f))
  t456 = ((extract<7:0>((v3590 + v3454)) & 0x1f) - ((extract<7:0>((v3590 + v3454)) - (extract<7:0>((v3582 + v3481)) | ((extract<7:0>(v3321) ^ 0x7c) + 0xc3))) & 0x1f))
  t457 = (extract<31:0>(v3562) << 0x13)
  t458 = (v3721 | v3546)
  t459 = extract<63:56>(v3730)
  t460 = extract<55:48>(v3730)
  t461 = extract<47:40>(v3730)
  t462 = extract<39:32>(v3730)
  t463 = extract<31:24>(v3729)
  t464 = extract<23:16>(v3729)
  t465 = extract<15:8>(v3729)
  t466 = (v3729 >> (zext<32>((((((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) + (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3670)) - ((((((extract<7:0>(v3321) ^ 0xce) + 0x17) >> 0x5) + zext<?>(v3644)) | (((extract<7:0>(v3321) ^ 0x7c) + 0xc3) >> 0x5)) + zext<?>(v3693))) << 0x5) | ((extract<7:0>((v3590 + v3454)) - (extract<7:0>((v3582 + v3481)) | ((extract<7:0>(v3321) ^ 0x7c) + 0xc3))) & 0x1f))) & 0x1f))
  t467 = extract<63:56>(v3749)
  t468 = extract<55:48>(v3749)
  t469 = extract<47:40>(v3749)
  t470 = extract<39:32>(v3749)
  t471 = extract<31:24>(v3748)
  t472 = extract<23:16>(v3748)
  t473 = extract<15:8>(v3748)
  t474 = extract<63:56>(v3784)
  t475 = extract<55:48>(v3784)
  t476 = extract<47:40>(v3784)
  t477 = extract<39:32>(v3784)
  t478 = extract<31:24>(v3784)
  t479 = extract<23:16>(v3784)
  t480 = extract<15:8>(v3784)
  t481 = extract<63:56>(v3818)
  t482 = extract<55:48>(v3818)
  t483 = extract<47:40>(v3818)
  t484 = extract<39:32>(v3818)
  t485 = extract<31:24>(v3818)
  t486 = extract<23:16>(v3818)
  t487 = extract<15:8>(v3818)
  t488 = extract<63:56>(v3844)
  t489 = extract<55:48>(v3844)
  t490 = extract<47:40>(v3844)
  t491 = extract<39:32>(v3844)
  t492 = extract<31:24>(v3844)
  t493 = extract<23:16>(v3844)
  t494 = extract<15:8>(v3844)
  t495 = extract<63:56>(v3859)
  t496 = extract<55:48>(v3859)
  t497 = extract<47:40>(v3859)
  t498 = extract<39:32>(v3859)
  t499 = extract<31:24>(v3859)
  t500 = extract<23:16>(v3859)
  t501 = extract<15:8>(v3859)
  t502 = extract<63:56>(v3885)
  t503 = extract<55:48>(v3885)
  t504 = extract<47:40>(v3885)
  t505 = extract<39:32>(v3885)
  t506 = extract<31:24>(v3885)
  t507 = extract<23:16>(v3885)
  t508 = extract<15:8>(v3885)
  t509 = extract<63:56>(v3898)
  t510 = extract<55:48>(v3898)
  t511 = extract<47:40>(v3898)
  t512 = extract<39:32>(v3898)
  t513 = extract<31:24>(v3898)
  t514 = extract<23:16>(v3898)
  t515 = extract<15:8>(v3898)
  t516 = extract<63:56>(v3857)
  t517 = extract<55:48>(v3857)
  t518 = extract<47:40>(v3857)
  t519 = extract<39:32>(v3857)
  t520 = extract<31:24>(v3857)
  t521 = extract<23:16>(v3857)
  t522 = extract<15:8>(v3857)
  t523 = (v3947 - v3930)
  t524 = ((extract<31:0>(v3956) + extract<31:0>(v3016)) + zext<?>(v3965))
  t525 = extract<63:56>(v4139)
  t526 = extract<55:48>(v4139)
  t527 = extract<47:40>(v4139)
  t528 = extract<39:32>(v4139)
  t529 = extract<31:24>(v4139)
  t530 = extract<23:16>(v4139)
  t531 = extract<15:8>(v4139)
  t532 = extract<31:0>(v4874)
  t533 = ((-(extract<7:0>(v3816)) + (extract<7:0>(v4874) - 0x5d)) + 0x5d)
  t534 = extract<63:56>(v5155)
  t535 = extract<55:48>(v5155)
  t536 = extract<47:40>(v5155)
  t537 = extract<39:32>(v5155)
  t538 = extract<31:24>(v5155)
  t539 = extract<23:16>(v5155)
  t540 = extract<15:8>(v5155)
  t541 = extract<63:56>(v5355)
  t542 = extract<55:48>(v5355)
  t543 = extract<47:40>(v5355)
  t544 = extract<39:32>(v5355)
  t545 = extract<31:24>(v5355)
  t546 = extract<23:16>(v5355)
  t547 = extract<15:8>(v5355)
  t548 = extract<63:56>(v5390)
  t549 = extract<55:48>(v5390)
  t550 = extract<47:40>(v5390)
  t551 = extract<39:32>(v5390)
  t552 = extract<31:24>(v5390)
  t553 = extract<23:16>(v5390)
  t554 = extract<15:8>(v5390)
  t555 = extract<63:56>(v5477)
  t556 = extract<55:48>(v5477)
  t557 = extract<47:40>(v5477)
  t558 = extract<39:32>(v5477)
  t559 = extract<31:24>(v5477)
  t560 = extract<23:16>(v5477)
  t561 = extract<15:8>(v5477)
  t562 = (extract<31:0>(v5495) & extract<31:0>(v5408))
  t563 = extract<63:56>(v5565)
  t564 = extract<55:48>(v5565)
  t565 = extract<47:40>(v5565)
  t566 = extract<39:32>(v5565)
  t567 = extract<31:24>(v5565)
  t568 = extract<23:16>(v5565)
  t569 = extract<15:8>(v5565)
  t570 = extract<63:56>(v5645)
  t571 = extract<55:48>(v5645)
  t572 = extract<47:40>(v5645)
  t573 = extract<39:32>(v5645)
  t574 = extract<31:24>(v5645)
  t575 = extract<23:16>(v5645)
  t576 = extract<15:8>(v5645)
  t577 = extract<63:56>(v5750)
  t578 = extract<55:48>(v5750)
  t579 = extract<47:40>(v5750)
  t580 = extract<39:32>(v5750)
  t581 = extract<31:24>(v5750)
  t582 = extract<23:16>(v5750)
  t583 = extract<15:8>(v5750)
  t584 = (extract<31:0>(v5770) & extract<31:0>(v5677))
  t585 = (v5772 | v5497)
  t586 = extract<63:56>(v5781)
  t587 = extract<55:48>(v5781)
  t588 = extract<47:40>(v5781)
  t589 = extract<39:32>(v5781)
  t590 = extract<31:24>(v5780)
  t591 = extract<23:16>(v5780)
  t592 = extract<15:8>(v5780)
  t593 = extract<63:56>(v7175)
  t594 = extract<55:48>(v7175)
  t595 = extract<47:40>(v7175)
  t596 = extract<39:32>(v7175)
  t597 = extract<31:24>(v7175)
  t598 = extract<23:16>(v7175)
  t599 = extract<15:8>(v7175)
  t600 = extract<63:56>(v7446)
  t601 = extract<55:48>(v7446)
  t602 = extract<47:40>(v7446)
  t603 = extract<39:32>(v7446)
  t604 = extract<31:24>(v7446)
  t605 = extract<23:16>(v7446)
  t606 = extract<15:8>(v7446)
  t607 = (v7471 - 0x1)
  t608 = (extract<31:0>(v7486) + zext<?>(v7480))
  t609 = extract<63:56>(v7825)
  t610 = extract<55:48>(v7825)
  t611 = extract<47:40>(v7825)
  t612 = extract<39:32>(v7825)
  t613 = extract<31:24>(v7825)
  t614 = extract<23:16>(v7825)
  t615 = extract<15:8>(v7825)
  t616 = extract<63:56>(v7351)
  t617 = extract<55:48>(v7351)
  t618 = extract<47:40>(v7351)
  t619 = extract<39:32>(v7351)
  t620 = extract<31:24>(v7351)
  t621 = extract<23:16>(v7351)
  t622 = extract<15:8>(v7351)
  t623 = extract<63:56>(v7849)
  t624 = extract<55:48>(v7849)
  t625 = extract<47:40>(v7849)
  t626 = extract<39:32>(v7849)
  t627 = extract<31:24>(v7849)
  t628 = extract<23:16>(v7849)
  t629 = extract<15:8>(v7849)
  t630 = extract<63:56>(v7710)
  t631 = extract<55:48>(v7710)
  t632 = extract<47:40>(v7710)
  t633 = extract<39:32>(v7710)
  t634 = extract<31:24>(v7710)
  t635 = extract<23:16>(v7710)
  t636 = extract<15:8>(v7710)
  t637 = (extract<31:0>(v7798) & extract<31:0>(v7873))
  t638 = extract<63:56>(v7912)
  t639 = extract<55:48>(v7912)
  t640 = extract<47:40>(v7912)
  t641 = extract<39:32>(v7912)
  t642 = extract<31:24>(v7912)
  t643 = extract<23:16>(v7912)
  t644 = extract<15:8>(v7912)
  t645 = extract<63:56>(v8019)
  t646 = extract<55:48>(v8019)
  t647 = extract<47:40>(v8019)
  t648 = extract<39:32>(v8019)
  t649 = extract<31:24>(v8019)
  t650 = extract<23:16>(v8019)
  t651 = extract<15:8>(v8019)
  t652 = -(extract<31:0>(v8251))
  t653 = (v8255 + extract<31:0>(v8251))
  t654 = extract<63:56>(v8355)
  t655 = extract<55:48>(v8355)
  t656 = extract<47:40>(v8355)
  t657 = extract<39:32>(v8355)
  t658 = extract<31:24>(v8355)
  t659 = extract<23:16>(v8355)
  t660 = extract<15:8>(v8355)
  t661 = extract<63:56>(v8438)
  t662 = extract<55:48>(v8438)
  t663 = extract<47:40>(v8438)
  t664 = extract<39:32>(v8438)
  t665 = extract<31:24>(v8438)
  t666 = extract<23:16>(v8438)
  t667 = extract<15:8>(v8438)
  t668 = extract<63:56>(v8575)
  t669 = extract<55:48>(v8575)
  t670 = extract<47:40>(v8575)
  t671 = extract<39:32>(v8575)
  t672 = extract<31:24>(v8575)
  t673 = extract<23:16>(v8575)
  t674 = extract<15:8>(v8575)
  t675 = extract<63:56>(v8808)
  t676 = extract<55:48>(v8808)
  t677 = extract<47:40>(v8808)
  t678 = extract<39:32>(v8808)
  t679 = extract<31:24>(v8808)
  t680 = extract<23:16>(v8808)
  t681 = extract<15:8>(v8808)
  t682 = extract<63:56>(v8812)
  t683 = extract<55:48>(v8812)
  t684 = extract<47:40>(v8812)
  t685 = extract<39:32>(v8812)
  t686 = extract<31:24>(v8812)
  t687 = extract<23:16>(v8812)
  t688 = extract<15:8>(v8812)
  t689 = extract<63:56>(v8832)
  t690 = extract<55:48>(v8832)
  t691 = extract<47:40>(v8832)
  t692 = extract<39:32>(v8832)
  t693 = extract<31:24>(v8832)
  t694 = extract<23:16>(v8832)
  t695 = extract<15:8>(v8832)
  t696 = extract<63:56>(v8828)
  t697 = extract<55:48>(v8828)
  t698 = extract<47:40>(v8828)
  t699 = extract<39:32>(v8828)
  t700 = extract<31:24>(v8828)
  t701 = extract<23:16>(v8828)
  t702 = extract<15:8>(v8828)
  t703 = extract<63:56>(v8786)
  t704 = extract<55:48>(v8786)
  t705 = extract<47:40>(v8786)
  t706 = extract<39:32>(v8786)
  t707 = extract<31:24>(v8786)
  t708 = extract<23:16>(v8786)
  t709 = extract<15:8>(v8786)
  t710 = extract<63:56>(v8842)
  t711 = extract<55:48>(v8842)
  t712 = extract<47:40>(v8842)
  t713 = extract<39:32>(v8842)
  t714 = extract<31:24>(v8842)
  t715 = extract<23:16>(v8842)
  t716 = extract<15:8>(v8842)
  t717 = extract<63:56>(v8820)
  t718 = extract<55:48>(v8820)
  t719 = extract<47:40>(v8820)
  t720 = extract<39:32>(v8820)
  t721 = extract<31:24>(v8820)
  t722 = extract<23:16>(v8820)
  t723 = extract<15:8>(v8820)
  t724 = extract<63:56>(v8968)
  t725 = extract<55:48>(v8968)
  t726 = extract<47:40>(v8968)
  t727 = extract<39:32>(v8968)
  t728 = extract<31:24>(v8968)
  t729 = extract<23:16>(v8968)
  t730 = extract<15:8>(v8968)
  t731 = extract<63:56>(v8970)
  t732 = extract<55:48>(v8970)
  t733 = extract<47:40>(v8970)
  t734 = extract<39:32>(v8970)
  t735 = extract<31:24>(v8970)
  t736 = extract<23:16>(v8970)
  t737 = extract<15:8>(v8970)
  t738 = extract<31:0>(v9110)
  t739 = -(v9157)
  t740 = extract<63:56>(v8814)
  t741 = extract<55:48>(v8814)
  t742 = extract<47:40>(v8814)
  t743 = extract<39:32>(v8814)
  t744 = extract<31:24>(v8814)
  t745 = extract<23:16>(v8814)
  t746 = extract<15:8>(v8814)
  t747 = extract<7:0>(v9238)
  t748 = (0x2 * extract<7:0>(v9238))
  t749 = (0x3 * extract<7:0>(v9238))
  t750 = (0x4 * extract<7:0>(v9238))
  t751 = (0x5 * extract<7:0>(v9238))
  t752 = (0x6 * extract<7:0>(v9238))
  t753 = (0x7 * extract<7:0>(v9238))
  t754 = (0x8 * extract<7:0>(v9238))
  t755 = (0x9 * extract<7:0>(v9238))
  t756 = (0xa * extract<7:0>(v9238))
  t757 = (0xb * extract<7:0>(v9238))
  t758 = (0xc * extract<7:0>(v9238))
  t759 = (0xd * extract<7:0>(v9238))
  t760 = (0xe * extract<7:0>(v9238))
  t761 = (0xf * extract<7:0>(v9238))
  t762 = (0x10 * extract<7:0>(v9238))
  t763 = (0x11 * extract<7:0>(v9238))
  t764 = (0x12 * extract<7:0>(v9238))
  t765 = (0x13 * extract<7:0>(v9238))
  t766 = (0x14 * extract<7:0>(v9238))
  t767 = (0x15 * extract<7:0>(v9238))
  t768 = (0x16 * extract<7:0>(v9238))
  t769 = (0x17 * extract<7:0>(v9238))
  t770 = (0x18 * extract<7:0>(v9238))
  t771 = (0x19 * extract<7:0>(v9238))
  t772 = (0x1a * extract<7:0>(v9238))
  t773 = (0x1b * extract<7:0>(v9238))
  t774 = (0x1c * extract<7:0>(v9238))
  t775 = (0x1d * extract<7:0>(v9238))
  t776 = (0x1e * extract<7:0>(v9238))
  t777 = (0x1f * extract<7:0>(v9238))
  t778 = (0x20 * extract<7:0>(v9238))
  t779 = (0x21 * extract<7:0>(v9238))
  t780 = (0x22 * extract<7:0>(v9238))
  t781 = (0x23 * extract<7:0>(v9238))
  t782 = (0x24 * extract<7:0>(v9238))
  t783 = (0x25 * extract<7:0>(v9238))
  t784 = (0x26 * extract<7:0>(v9238))
  t785 = (0x27 * extract<7:0>(v9238))
  t786 = (0x28 * extract<7:0>(v9238))
  t787 = (0x29 * extract<7:0>(v9238))
  t788 = (0x2a * extract<7:0>(v9238))
  t789 = (0x2b * extract<7:0>(v9238))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181707aff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180851ee2: mov rbp, rsp
    rbp = v2770;

    // 0x180851eec: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180851efb: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180851f03: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180851f0f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180851f36: mov rax, rcx
    rax = v2833;

    // 0x180851f98: add r8, rcx
    r8 = v2979;

    // 0x180851fa5: imul rax, rdx
    rax = t1;

    // 0x180851fa9: mov rcx, rax
    rcx = v2997;

    // 0x180851fac: mov rdx, rax
    rdx = v2997;

    // 0x180851fb3: shr rcx, 0x22
    rcx = t2;

    // 0x180851fb7: mov rsi, rcx
    rsi = v3016;

    // 0x180851fce: mov r9, r10
    r9 = v3036;

    // 0x180851fe2: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180851fff: imul r15, rcx
    r15 = t3;

    // 0x18085200a: mov rax, rdx
    rax = v3003;

    // 0x18085200d: neg rax
    rax = t4;

    // 0x18085201a: and rax, r11
    rax = t5;

    // 0x18085201d: mov rcx, r15
    rcx = v3099;

    // 0x180852020: sub rcx, rdx
    rcx = t6;

    // 0x180852023: shr r15, 0x22
    r15 = t7;

    // 0x18085202b: adc r15d, -1
    r15 = t8;

    // 0x18085202f: sub r15d, esi
    r15 = t9;

    // 0x180852032: and rcx, r11
    rcx = t10;

    // 0x180852038: adc r15d, 0
    r15 = t11;

    // 0x18085203c: shl r15, 0x22
    r15 = t12;

    // 0x180852040: or r15, rcx
    r15 = t13;

    // 0x18085204d: mov rdx, r15
    rdx = v3207;

    // 0x180852050: xor rdx, rax
    rdx = t14;

    // 0x180852053: imul rdx, rax
    rdx = t15;

    // 0x180852057: mov rcx, rdx
    rcx = v3225;

    // 0x18085205a: shr rcx, 0x3c
    rcx = t16;

    // 0x18085205e: mov r11, rdx
    r11 = v3225;

    // 0x180852061: shr r11, 0x20
    r11 = t17;

    // 0x180852065: shr r11, cl
    r11 = t18;

    // 0x180852068: xor r11, rdx
    r11 = t19;

    // 0x18085206b: imul r11, rax
    r11 = t20;

    // 0x180852079: mov rdx, r15
    rdx = v3207;

    // 0x18085207c: xor rdx, rax
    rdx = t21;

    // 0x18085207f: imul rdx, rax
    rdx = t22;

    // 0x180852083: mov rcx, rdx
    rcx = v3276;

    // 0x180852086: shr rcx, 0x3c
    rcx = t23;

    // 0x18085208a: mov rsi, r12
    rsi = v2673;

    // 0x18085208d: mov r12, rdx
    r12 = v3276;

    // 0x180852090: shr r12, 0x20
    r12 = t24;

    // 0x180852094: shr r12, cl
    r12 = t25;

    // 0x180852097: xor r12, rdx
    r12 = t26;

    // 0x18085209a: imul r12, rax
    r12 = t27;

    // 0x18085209e: mov ebx, r11d
    rbx = t28;

    // 0x1808520a1: xor ebx, r12d
    rbx = t29;

    // 0x1808520a4: xor r12, r11
    r12 = t30;

    // 0x1808520b1: xor rax, r12
    rax = t31;

    // 0x1808520be: add r11, rax
    r11 = t32;

    // 0x1808520c1: mov rax, r11
    rax = v3347;

    // 0x1808520c4: and rax, r14
    rax = t33;

    // 0x1808520c7: mov rcx, r11
    rcx = v3347;

    // 0x1808520ca: shr rcx, 0x11
    rcx = t34;

    // 0x1808520ce: and rcx, r14
    rcx = t35;

    // 0x1808520d9: add r11, rcx
    r11 = v3380;

    // 0x1808520e4: add r11, rax
    r11 = v3396;

    // 0x1808520f4: add rax, qword ptr [rsi + 0xa0]
    rax = t36;

    // 0x1808520fb: mov r9, rsi
    r9 = v3289;

    // 0x180852102: mov r10d, ebx
    r10 = t29;

    // 0x180852105: xor r10b, 0x7c
    r10 = t37;

    // 0x180852109: add r10b, 0xc3
    r10 = t38;

    // 0x18085210d: mov r14d, r10d
    r14 = t39;

    // 0x180852110: and r14b, 0x1f
    r14 = t40;

    // 0x180852114: mov ecx, ebx
    rcx = t29;

    // 0x180852116: xor cl, 0xce
    rcx = t41;

    // 0x180852119: add cl, 0x17
    rcx = t42;

    // 0x18085211c: xor ebx, 0x6683335
    rbx = t43;

    // 0x180852122: lea eax, [rbx - 0x7f8265e0]
    rax = t44;

    // 0x180852128: shr eax, 0x13
    rax = t45;

    // 0x18085212b: lea r12d, [r11 + rbx]
    r12 = t43;

    // 0x18085212f: add r12d, 0x807d9a20
    r12 = t46;

    // 0x18085214c: and r12d, esi
    r12 = t47;

    // 0x180852152: adc r11w, ax
    r11 = t48;

    // 0x180852156: mov esi, r11d
    rsi = t49;

    // 0x180852159: shr esi, 9
    rsi = t50;

    // 0x18085215c: and esi, 0xf
    rsi = t51;

    // 0x18085215f: lea eax, [rsi + rcx]
    rax = t52;

    // 0x180852162: mov edi, eax
    rdi = t52;

    // 0x180852164: lea edx, [rax + r10]
    rdx = t53;

    // 0x180852168: or al, r10b
    rax = t54;

    // 0x18085216b: mov ebx, edx
    rbx = t53;

    // 0x18085216d: sub dl, al
    rdx = t55;

    // 0x18085216f: and dil, 0x1f
    rdi = t56;

    // 0x180852173: and bl, 0x1f
    rbx = t57;

    // 0x180852176: shr cl, 5
    rcx = t58;

    // 0x180852179: shr r10b, 5
    r10 = t59;

    // 0x180852180: adc cl, 0
    rcx = t60;

    // 0x180852183: mov eax, ecx
    rax = t61;

    // 0x180852185: or al, r10b
    rax = t62;

    // 0x18085218b: adc cl, r10b
    rcx = t63;

    // 0x18085218e: and dl, 0x1f
    rdx = t64;

    // 0x180852193: sbb cl, al
    rcx = t65;

    // 0x180852195: shl cl, 5
    rcx = t66;

    // 0x180852198: or cl, dl
    rcx = t67;

    // 0x18085219a: shl r11d, 0x13
    r11 = t68;

    // 0x18085219e: or r11d, r12d
    r11 = t69;

    // 0x1808521a8: shr r11d, cl
    r11 = t70;

    // 0x1808521bc: imul rax, r11
    rax = t71;

    // 0x1808521c7: add rax, qword ptr [r9 + 0x88]
    rax = v3769;

    // 0x1808521d5: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1808521df: mov r14, qword ptr [r9 + 8]
    r14 = v2059;

    // 0x1808521e3: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x1808521ee: mov rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x1808521f9: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x180852201: mov rsi, qword ptr [r9 + 0xb8]
    rsi = v2054;

    // 0x180852208: mov rax, qword ptr [r9 + 0xf0]
    rax = v2247;

    // 0x180852224: mov rax, qword ptr [r9 + 0x120]
    rax = v2058;

    // 0x180852232: mov rax, qword ptr [r9 + 0x178]
    rax = v2057;

    // 0x180852252: mov rax, rsi
    rax = v3857;

    // 0x18085225f: and rax, rcx
    rax = t72;

    // 0x180852262: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2997;

    // 0x180852266: add rdx, rsi
    rdx = t73;

    // 0x180852269: and rdx, rcx
    rdx = t74;

    // 0x18085226c: mov rcx, rsi
    rcx = v3857;

    // 0x18085226f: shr rcx, 0x22
    rcx = t75;

    // 0x180852276: adc ecx, dword ptr [rbp - 0x90]
    rcx = t76;

    // 0x18085227c: shl rcx, 0x22
    rcx = t77;

    // 0x180852280: or rcx, rdx
    rcx = t78;

    // 0x1808522da: sub r10, rcx
    r10 = t79;

    // 0x1808522dd: mov rax, r10
    rax = v4089;

    // 0x1808522e0: imul rax, rdx
    rax = v4097;

    // 0x1808522e4: sub rsi, rcx
    rsi = t80;

    // 0x1808522e7: add rcx, rax
    rcx = t81;

    // 0x1808522ea: sub rsi, rax
    rsi = t82;

    // 0x1808522ed: sub r10, rax
    r10 = t83;

    // 0x1808522f0: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4119;

    // 0x1808522f5: add rcx, rsi
    rcx = t84;

    // 0x1808522fc: sub r10, rsi
    r10 = t85;

    // 0x18085231d: add r9, rax
    r9 = v4168;

    // 0x180852320: mov rsi, r9
    rsi = v4178;

    // 0x180852373: mov rax, r11
    rax = v3913;

    // 0x180852376: xor rax, rsi
    rax = v4309;

    // 0x18085237d: mov rcx, rax
    rcx = v4320;

    // 0x180852384: mov r9, rax
    r9 = v4320;

    // 0x18085239b: mov r8, r11
    r8 = v3913;

    // 0x18085239e: xor r8, rdi
    r8 = v4356;

    // 0x1808523a5: mov rcx, r8
    rcx = v4367;

    // 0x1808523ac: mov rax, r8
    rax = v4367;

    // 0x1808523ce: mov rdi, r11
    rdi = v3913;

    // 0x1808523d1: xor rdi, rsi
    rdi = v4418;

    // 0x1808523d8: mov rcx, rdi
    rcx = v4429;

    // 0x1808523df: mov r8, rdi
    r8 = v4429;

    // 0x1808523e6: shr r8, cl
    r8 = v4444;

    // 0x18085241a: mov r8, r11
    r8 = v3913;

    // 0x18085241d: xor r8, rdi
    r8 = v4501;

    // 0x180852424: mov rcx, r8
    rcx = v4512;

    // 0x18085242b: mov r9, r8
    r9 = v4512;

    // 0x18085244c: mov rdi, r11
    rdi = v3913;

    // 0x180852451: sub cl, r14b
    rcx = t86;

    // 0x180852454: mov r13, r14
    r13 = v3816;

    // 0x18085245d: mov r9, r11
    r9 = v3913;

    // 0x18085246a: mov rax, rdi
    rax = v4568;

    // 0x1808524c9: mov r8, rax
    r8 = v4609;

    // 0x1808524cc: mov r12, rax
    r12 = v4609;

    // 0x1808524f0: mul cl
    rax = t87;

    // 0x1808524f2: mov r11, r13
    r11 = v4580;

    // 0x1808524f5: mov ecx, r11d
    rcx = t88;

    // 0x1808524f8: sub cl, bl
    rcx = t89;

    // 0x1808524fa: add al, cl
    rax = t90;

    // 0x1808524fc: mul byte ptr [rbp - 0x10]
    rax = t91;

    // 0x1808524ff: add al, bl
    rax = t92;

    // 0x180852501: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4139;

    // 0x180852513: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2820;

    // 0x18085251d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2833;

    // 0x180852521: mov rcx, rdi
    rcx = v4924;

    // 0x180852534: mov r9, qword ptr [rbp - 0x28]
    r9 = v2962;

    // 0x18085253c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x180852543: add rax, rsi
    rax = v4954;

    // 0x180852568: mov rcx, rdi
    rcx = v4924;

    // 0x180852582: add r8, rax
    r8 = v5018;

    // 0x18085259c: mov r10, r15
    r10 = v3207;

    // 0x18085259f: xor r10, r9
    r10 = t93;

    // 0x1808525a2: imul r10, r9
    r10 = t94;

    // 0x1808525a6: mov rcx, r10
    rcx = v5054;

    // 0x1808525a9: shr rcx, 0x3c
    rcx = t95;

    // 0x1808525ad: mov rsi, r10
    rsi = v5054;

    // 0x1808525b0: shr rsi, 0x20
    rsi = t96;

    // 0x1808525b4: shr rsi, cl
    rsi = t97;

    // 0x1808525c4: xor rsi, r10
    rsi = t98;

    // 0x1808525c7: imul rsi, r9
    rsi = t99;

    // 0x1808525d5: mov r9, r15
    r9 = v3207;

    // 0x1808525d8: xor r9, rax
    r9 = t100;

    // 0x1808525db: imul r9, rax
    r9 = t101;

    // 0x1808525df: mov rcx, r9
    rcx = v5115;

    // 0x1808525e2: shr rcx, 0x3c
    rcx = t102;

    // 0x1808525e6: mov rdx, r9
    rdx = v5115;

    // 0x1808525e9: shr rdx, 0x20
    rdx = t103;

    // 0x1808525ed: shr rdx, cl
    rdx = t104;

    // 0x1808525f0: xor rdx, r9
    rdx = t105;

    // 0x1808525f3: mov r14, rdx
    r14 = v5144;

    // 0x180852600: mov rbx, r11
    rbx = v4874;

    // 0x180852603: xor r11, r9
    r11 = t106;

    // 0x180852606: imul r11, r9
    r11 = t107;

    // 0x18085260a: mov rcx, r11
    rcx = v5164;

    // 0x18085260d: shr rcx, 0x3c
    rcx = t108;

    // 0x180852611: mov r10, r11
    r10 = v5164;

    // 0x180852614: shr r10, 0x20
    r10 = t109;

    // 0x180852618: shr r10, cl
    r10 = t110;

    // 0x18085261b: imul r14, rax
    r14 = t111;

    // 0x18085261f: xor r10, r11
    r10 = t112;

    // 0x180852622: imul r10, r9
    r10 = t113;

    // 0x180852630: mov r11, rbx
    r11 = v5155;

    // 0x180852633: xor r11, rax
    r11 = t114;

    // 0x180852636: imul r11, rax
    r11 = t115;

    // 0x18085263a: mov rcx, r11
    rcx = v5219;

    // 0x18085263d: shr rcx, 0x3c
    rcx = t116;

    // 0x180852641: mov r9, r11
    r9 = v5219;

    // 0x180852644: shr r9, 0x20
    r9 = t117;

    // 0x180852648: shr r9, cl
    r9 = t118;

    // 0x18085264b: xor r9, r11
    r9 = t119;

    // 0x18085264e: imul r9, rax
    r9 = t120;

    // 0x180852652: xor r10, r9
    r10 = t121;

    // 0x18085265f: xor r11, r10
    r11 = t122;

    // 0x18085266c: mov r10, rbx
    r10 = v5155;

    // 0x18085266f: mov rdx, rbx
    rdx = v5155;

    // 0x180852679: xor r10, rax
    r10 = t123;

    // 0x18085267c: imul r10, rax
    r10 = t124;

    // 0x180852680: mov rcx, r10
    rcx = v5299;

    // 0x180852683: shr rcx, 0x3c
    rcx = t125;

    // 0x180852687: mov rbx, r10
    rbx = v5299;

    // 0x18085268a: shr rbx, 0x20
    rbx = t126;

    // 0x18085268e: shr rbx, cl
    rbx = t127;

    // 0x180852691: xor rbx, r10
    rbx = t128;

    // 0x180852694: imul rbx, rax
    rbx = t129;

    // 0x180852698: xor rbx, r9
    rbx = t130;

    // 0x1808526a5: xor rcx, rbx
    rcx = t131;

    // 0x1808526a8: xor r14, rsi
    r14 = t132;

    // 0x1808526bc: add rax, r14
    rax = t133;

    // 0x1808526c2: or rcx, r11
    rcx = t134;

    // 0x1808526cc: sete r10b
    r10 = t135;

    // 0x1808526da: mov rbx, rdx
    rbx = v5279;

    // 0x1808526dd: xor rbx, r11
    rbx = t136;

    // 0x1808526e0: imul rbx, r11
    rbx = t137;

    // 0x1808526e4: mov rcx, rbx
    rcx = v5421;

    // 0x1808526e7: shr rcx, 0x3c
    rcx = t138;

    // 0x1808526eb: mov r14, rbx
    r14 = v5421;

    // 0x1808526ee: shr r14, 0x20
    r14 = t139;

    // 0x1808526f2: shr r14, cl
    r14 = t140;

    // 0x1808526f5: xor r14, rbx
    r14 = t141;

    // 0x1808526f8: imul r14, r11
    r14 = t142;

    // 0x1808526fc: xor r14, r9
    r14 = t143;

    // 0x18085270b: xor rcx, r14
    rcx = t144;

    // 0x180852715: sete bl
    rbx = t145;

    // 0x180852718: and ebx, r10d
    rbx = t146;

    // 0x180852725: mov r10, r15
    r10 = v3207;

    // 0x180852728: xor r10, r9
    r10 = t147;

    // 0x18085272b: imul r10, r9
    r10 = t148;

    // 0x18085272f: mov rcx, r10
    rcx = v5516;

    // 0x180852732: shr rcx, 0x3c
    rcx = t149;

    // 0x180852736: mov r11, r10
    r11 = v5516;

    // 0x180852739: shr r11, 0x20
    r11 = t150;

    // 0x18085273d: shr r11, cl
    r11 = t151;

    // 0x180852740: xor r11, r10
    r11 = t152;

    // 0x180852743: imul r11, r9
    r11 = t153;

    // 0x180852747: xor r11, rsi
    r11 = t154;

    // 0x180852754: xor rcx, r11
    rcx = t155;

    // 0x180852757: mov rdx, rcx
    rdx = v5565;

    // 0x18085276b: mov r10, r15
    r10 = v3207;

    // 0x18085276e: xor r10, r9
    r10 = t156;

    // 0x180852771: imul r10, r9
    r10 = t157;

    // 0x180852775: mov rcx, r10
    rcx = v5596;

    // 0x180852778: shr rcx, 0x3c
    rcx = t158;

    // 0x18085277c: mov r11, r10
    r11 = v5596;

    // 0x18085277f: shr r11, 0x20
    r11 = t159;

    // 0x180852783: shr r11, cl
    r11 = t160;

    // 0x180852786: xor r11, r10
    r11 = t161;

    // 0x180852789: imul r11, r9
    r11 = t162;

    // 0x18085278d: xor r11, rsi
    r11 = t163;

    // 0x18085279a: xor rcx, r11
    rcx = t164;

    // 0x1808527a7: or rcx, rdx
    rcx = t165;

    // 0x1808527aa: sete r9b
    r9 = t166;

    // 0x1808527b8: xor r15, r10
    r15 = t167;

    // 0x1808527bb: imul r15, r10
    r15 = t168;

    // 0x1808527bf: mov rcx, r15
    rcx = v5688;

    // 0x1808527c2: shr rcx, 0x3c
    rcx = t169;

    // 0x1808527c6: mov r11, r15
    r11 = v5688;

    // 0x1808527c9: shr r11, 0x20
    r11 = t170;

    // 0x1808527cd: shr r11, cl
    r11 = t171;

    // 0x1808527de: xor r11, r15
    r11 = t172;

    // 0x1808527e1: imul r11, r10
    r11 = t173;

    // 0x1808527e5: xor r11, rsi
    r11 = t174;

    // 0x1808527f2: xor rcx, r11
    rcx = t175;

    // 0x180852801: sete cl
    rcx = t176;

    // 0x180852804: and ecx, r9d
    rcx = t177;

    // 0x180852807: or ecx, ebx
    rcx = t178;

    // 0x180852809: mov rdx, rcx
    rdx = v5781;

    // 0x18085281a: mov r11, qword ptr [rbp - 0x78]
    r11 = v2807;

    // 0x18085281e: mov rdi, r11
    rdi = v5803;

    // 0x180852821: xor rdi, rsi
    rdi = v5801;

    // 0x180852828: mov rcx, rdi
    rcx = v5814;

    // 0x18085282f: mov r8, rdi
    r8 = v5814;

    // 0x180852846: mov r10, r11
    r10 = v5803;

    // 0x180852849: mov r15, r11
    r15 = v5803;

    // 0x18085284c: xor r10, r9
    r10 = v5850;

    // 0x180852853: mov rcx, r10
    rcx = v5863;

    // 0x18085285a: mov rdi, r10
    rdi = v5863;

    // 0x18085287c: mov r9, r11
    r9 = v5803;

    // 0x18085287f: xor r9, rsi
    r9 = v5914;

    // 0x180852886: mov rcx, r9
    rcx = v5925;

    // 0x18085288d: mov r10, r9
    r10 = v5925;

    // 0x1808528bb: imul rax, rdx
    rax = t179;

    // 0x1808528c2: mov r11, qword ptr [rbp - 0x18]
    r11 = v4036;

    // 0x1808528da: sub rdi, rax
    rdi = t180;

    // 0x1808528dd: imul rdi, rdx
    rdi = v6018;

    // 0x1808528e4: sete bl
    rbx = t181;

    // 0x1808528f1: mov r9, r15
    r9 = v5854;

    // 0x1808528f4: xor r9, rsi
    r9 = v6039;

    // 0x1808528fb: mov rcx, r9
    rcx = v6050;

    // 0x180852902: mov r10, r9
    r10 = v6050;

    // 0x180852913: mov rsi, r11
    rsi = v5996;

    // 0x18085292e: mov r10, rdx
    r10 = v6123;

    // 0x18085293f: mov r9, r15
    r9 = v5854;

    // 0x180852942: xor r9, rsi
    r9 = v6129;

    // 0x180852949: mov rcx, r9
    rcx = v6140;

    // 0x180852950: mov r11, r9
    r11 = v6140;

    // 0x180852972: add rdi, rax
    rdi = t182;

    // 0x180852975: mov rax, r11
    rax = v6198;

    // 0x180852978: sub rax, rdi
    rax = t183;

    // 0x180852985: add r9, rax
    r9 = t184;

    // 0x18085298c: add r9, rdi
    r9 = v6216;

    // 0x180852999: mov rax, r12
    rax = v4804;

    // 0x18085299c: xor rax, rsi
    rax = v6256;

    // 0x1808529a3: mov rcx, rax
    rcx = v6267;

    // 0x1808529aa: mov rdx, rax
    rdx = v6267;

    // 0x1808529c1: mov r8, r12
    r8 = v4804;

    // 0x1808529c4: xor r8, rdi
    r8 = v6303;

    // 0x1808529cb: mov rcx, r8
    rcx = v6314;

    // 0x1808529d2: mov rax, r8
    rax = v6314;

    // 0x1808529f4: mov rdi, r12
    rdi = v4804;

    // 0x1808529f7: xor rdi, rsi
    rdi = v6365;

    // 0x1808529fe: mov rcx, rdi
    rcx = v6376;

    // 0x180852a05: mov r8, rdi
    r8 = v6376;

    // 0x180852a36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2930;

    // 0x180852a47: sub r11, r9
    r11 = t185;

    // 0x180852a51: imul r11, rdi
    r11 = v6454;

    // 0x180852a6f: mov rdi, r12
    rdi = v4804;

    // 0x180852a72: xor rdi, rsi
    rdi = v6495;

    // 0x180852a79: mov rcx, rdi
    rcx = v6517;

    // 0x180852a80: mov r8, rdi
    r8 = v6517;

    // 0x180852aa7: mov rbx, rsi
    rbx = v6581;

    // 0x180852ab4: mov rdi, r12
    rdi = v4804;

    // 0x180852ab7: xor rdi, rsi
    rdi = v6585;

    // 0x180852abe: mov rcx, rdi
    rcx = v6596;

    // 0x180852ac5: mov r8, rdi
    r8 = v6596;

    // 0x180852ad4: mov r14, rbx
    r14 = v6627;

    // 0x180852aec: mov rax, r8
    rax = v6658;

    // 0x180852aef: sub rax, r9
    rax = t186;

    // 0x180852af2: sub rax, r11
    rax = t187;

    // 0x180852aff: mov rdi, r15
    rdi = v5854;

    // 0x180852b02: xor rdi, rsi
    rdi = v6694;

    // 0x180852b09: mov rcx, rdi
    rcx = v6705;

    // 0x180852b10: mov rdx, rdi
    rdx = v6705;

    // 0x180852b24: add r10, rax
    r10 = t188;

    // 0x180852b38: mov rdi, r15
    rdi = v5854;

    // 0x180852b3b: xor rdi, rsi
    rdi = v6755;

    // 0x180852b42: mov rcx, rdi
    rcx = v6766;

    // 0x180852b49: mov rax, rdi
    rax = v6766;

    // 0x180852b74: mov rdi, r15
    rdi = v5854;

    // 0x180852b77: mov rbx, r15
    rbx = v5854;

    // 0x180852b7a: xor rdi, rdx
    rdi = v6822;

    // 0x180852b81: mov rcx, rdi
    rcx = v6835;

    // 0x180852b88: mov r8, rdi
    r8 = v6835;

    // 0x180852b8f: shr r8, cl
    r8 = v6850;

    // 0x180852bad: lea rdx, [r11 + r10]
    rdx = v6475;

    // 0x180852bb1: add rdx, r9
    rdx = t189;

    // 0x180852bb4: mov r8, qword ptr [rbp - 0x38]
    r8 = v2900;

    // 0x180852bbe: mov r14, r13
    r14 = v4915;

    // 0x180852bcb: sub r15, rdx
    r15 = t190;

    // 0x180852bce: add rdx, qword ptr [rbp - 0x98]
    rdx = t191;

    // 0x180852be4: add rdx, r15
    rdx = v6928;

    // 0x180852bfb: mov r8, rbx
    r8 = v6826;

    // 0x180852bfe: xor r8, rdi
    r8 = v6977;

    // 0x180852c05: mov rcx, r8
    rcx = v6988;

    // 0x180852c0c: mov r13, r8
    r13 = v6988;

    // 0x180852c48: mov r8, rbx
    r8 = v6826;

    // 0x180852c4b: xor r8, rsi
    r8 = v7058;

    // 0x180852c52: mov rcx, r8
    rcx = v7069;

    // 0x180852c59: mov rbx, r8
    rbx = v7069;

    // 0x180852c6d: mov rax, rbx
    rax = v7109;

    // 0x180852c70: sub rax, r9
    rax = t192;

    // 0x180852c73: sub rax, r11
    rax = t193;

    // 0x180852c76: sub rax, r10
    rax = v7126;

    // 0x180852c79: sub rax, r15
    rax = v7134;

    // 0x180852c86: add rcx, rax
    rcx = t194;

    // 0x180852c91: add rcx, rdx
    rcx = v6953;

    // 0x180852c98: mov r11, r14
    r11 = v6916;

    // 0x180852ca3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3424;

    // 0x180852ca7: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3818;

    // 0x180852cae: sub rdi, rsi
    rdi = t195;

    // 0x180852cbb: add rdi, rcx
    rdi = t196;

    // 0x180852cc4: mov r15, qword ptr [rbp - 0x28]
    r15 = v6169;

    // 0x180852cc8: or rax, r15
    rax = v7238;

    // 0x180852ccb: mov rdx, rax
    rdx = v7240;

    // 0x180852cd2: mov r8, qword ptr [rbp - 0x50]
    r8 = v3898;

    // 0x180852cd6: sub r8, rsi
    r8 = t197;

    // 0x180852cd9: sub r8, rdx
    r8 = v7255;

    // 0x180852cdc: add r8, rcx
    r8 = t198;

    // 0x180852cdf: sub rdi, rdx
    rdi = v7221;

    // 0x180852ce2: add rdx, rsi
    rdx = v7207;

    // 0x180852ce5: mov r10, qword ptr [rbp - 0x18]
    r10 = v6462;

    // 0x180852ce9: imul r8, r10
    r8 = v7271;

    // 0x180852ced: sub rdi, r8
    rdi = t199;

    // 0x180852cf0: add rdx, r8
    rdx = t200;

    // 0x180852cfd: add r14, rdx
    r14 = t201;

    // 0x180852d00: or r13, r12
    r13 = v6936;

    // 0x180852d03: mov rdx, r13
    rdx = v7327;

    // 0x180852d06: mov r9, qword ptr [rbp - 0x20]
    r9 = v6627;

    // 0x180852d0a: or rdx, r9
    rdx = v7336;

    // 0x180852d11: mov r8, rdx
    r8 = v7338;

    // 0x180852d14: add r14, rdi
    r14 = v7319;

    // 0x180852d17: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3844;

    // 0x180852d1b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3859;

    // 0x180852d22: sub rdx, rcx
    rdx = t202;

    // 0x180852d29: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4972;

    // 0x180852d30: sub rsi, rcx
    rsi = t203;

    // 0x180852d33: add rcx, rax
    rcx = v7361;

    // 0x180852d36: sub rsi, rax
    rsi = v7377;

    // 0x180852d39: sub rdx, rax
    rdx = v7363;

    // 0x180852d3c: imul rsi, r10
    rsi = v7393;

    // 0x180852d40: mov r12, r10
    r12 = v7295;

    // 0x180852d43: add rcx, rsi
    rcx = t204;

    // 0x180852d46: sub rdx, rsi
    rdx = t205;

    // 0x180852d51: add rdx, rcx
    rdx = v7415;

    // 0x180852d58: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2997;

    // 0x180852d5c: lea rax, [rdi + 1]
    rax = t206;

    // 0x180852d6a: and rax, rcx
    rax = t207;

    // 0x180852d71: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3016;

    // 0x180852d78: adc ecx, 0
    rcx = t208;

    // 0x180852d7b: shl rcx, 0x22
    rcx = t209;

    // 0x180852d7f: or rcx, rax
    rcx = t210;

    // 0x180852d8c: imul rsi, rcx
    rsi = t211;

    // 0x180852d9a: imul rax, rcx
    rax = t212;

    // 0x180852dbc: add rdi, rax
    rdi = t213;

    // 0x180852dbf: imul rdi, qword ptr [rbp - 0x30]
    rdi = t214;

    // 0x180852dc4: sub rax, rdi
    rax = t215;

    // 0x180852dc7: add r11, rax
    r11 = t216;

    // 0x180852dd4: mov r10, qword ptr [rbp - 0x140]
    r10 = v2792;

    // 0x180852ddb: imul rcx, r10
    rcx = t217;

    // 0x180852ddf: add rcx, rax
    rcx = t218;

    // 0x180852de2: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4068;

    // 0x180852de6: add rdx, rax
    rdx = t219;

    // 0x180852de9: add rax, r10
    rax = t220;

    // 0x180852dec: add rdi, rsi
    rdi = t221;

    // 0x180852def: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5998;

    // 0x180852df6: imul r11, r10
    r11 = v7570;

    // 0x180852dfa: sub rcx, r11
    rcx = t222;

    // 0x180852dfd: sub rdx, r11
    rdx = t223;

    // 0x180852e00: sub rax, r11
    rax = t224;

    // 0x180852e03: add rdi, r11
    rdi = t225;

    // 0x180852e0a: sub rdx, rcx
    rdx = v7634;

    // 0x180852e0d: sub rax, rcx
    rax = v7642;

    // 0x180852e10: add rdi, rcx
    rdi = v7650;

    // 0x180852e13: imul rdx, r12
    rdx = v7662;

    // 0x180852e17: sub rax, rdx
    rax = t226;

    // 0x180852e1a: add rdi, rdx
    rdi = t227;

    // 0x180852e21: add rdi, rax
    rdi = v7698;

    // 0x180852e2e: imul rax, qword ptr [rbp - 0x120]
    rax = t228;

    // 0x180852e36: mov rdx, r12
    rdx = v7413;

    // 0x180852e3c: or rdx, r15
    rdx = v7726;

    // 0x180852e3f: mov r8, r15
    r8 = v7238;

    // 0x180852e46: or rdx, r13
    rdx = v7733;

    // 0x180852e49: mov r11, r9
    r11 = v7336;

    // 0x180852e4c: or rdx, r9
    rdx = v7753;

    // 0x180852e4f: mov r9, rdx
    r9 = v7762;

    // 0x180852e58: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5477;

    // 0x180852e5f: or rcx, qword ptr [rbp - 0xf0]
    rcx = t229;

    // 0x180852e66: setne dl
    rdx = t230;

    // 0x180852e69: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5750;

    // 0x180852e70: or rsi, qword ptr [rbp - 0xd8]
    rsi = t231;

    // 0x180852e79: or rsi, qword ptr [rbp - 0xe0]
    rsi = t232;

    // 0x180852e80: mov r15, qword ptr [rbp - 0x88]
    r15 = v3432;

    // 0x180852e87: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7175;

    // 0x180852e92: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7446;

    // 0x180852ea1: setne cl
    rcx = t233;

    // 0x180852ea4: and edx, ecx
    rdx = t234;

    // 0x180852ea6: mov rcx, r8
    rcx = v7740;

    // 0x180852ea9: or rcx, r10
    rcx = v7620;

    // 0x180852eac: mov r14, r10
    r14 = v7620;

    // 0x180852eaf: or rcx, rdx
    rcx = t235;

    // 0x180852eb2: or rdx, r9
    rdx = t236;

    // 0x180852eb5: imul rdx, qword ptr [rbp - 0x130]
    rdx = t237;

    // 0x180852ebd: add rdx, rax
    rdx = t238;

    // 0x180852ec7: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3082;

    // 0x180852ece: imul rcx, rdi
    rcx = t239;

    // 0x180852edc: mov rax, rcx
    rax = v7933;

    // 0x180852edf: imul rax, rdx
    rax = t240;

    // 0x180852ee3: add rax, qword ptr [rbp - 0x150]
    rax = t241;

    // 0x180852eee: imul rsi, rdi
    rsi = t242;

    // 0x180852ef2: add rsi, qword ptr [rbp - 0x128]
    rsi = t243;

    // 0x180852f03: imul rcx, r8
    rcx = t244;

    // 0x180852f07: imul rdi, rdx
    rdi = t245;

    // 0x180852f0b: add rsi, rcx
    rsi = t246;

    // 0x180852f0e: add rdi, rcx
    rdi = t247;

    // 0x180852f11: mov rcx, rdi
    rcx = v7985;

    // 0x180852f14: imul rsi, r12
    rsi = v7977;

    // 0x180852f18: add rax, rsi
    rax = t248;

    // 0x180852f1b: sub rcx, rsi
    rcx = t249;

    // 0x180852f23: add rcx, rax
    rcx = v7999;

    // 0x180852f3c: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3872;

    // 0x180852f43: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4068;

    // 0x180852f4a: imul rsi, r12
    rsi = v8048;

    // 0x180852f65: add rcx, rsi
    rcx = v8056;

    // 0x180852f72: add rcx, rdx
    rcx = v8098;

    // 0x180852f86: add r10, qword ptr [rbp - 0x100]
    r10 = t250;

    // 0x180852f8d: mov r15, qword ptr [rbp - 0x30]
    r15 = v5781;

    // 0x180852f91: imul r10, r15
    r10 = t251;

    // 0x180852f95: mov rax, qword ptr [rbp - 0xa8]
    rax = v6198;

    // 0x180852f9c: sub rax, r10
    rax = t252;

    // 0x180852fa9: add r13, rax
    r13 = t253;

    // 0x180852fb6: imul rsi, r15
    rsi = t254;

    // 0x180852fc4: add rdx, rsi
    rdx = t255;

    // 0x180852fc7: imul rdx, r14
    rdx = v8181;

    // 0x180852fcb: mov r12, qword ptr [rbp - 0x28]
    r12 = v6169;

    // 0x180852fd3: sub rsi, rdx
    rsi = t256;

    // 0x180852fe0: lea r11, [rsi + r9]
    r11 = t257;

    // 0x180852fe8: mov rax, qword ptr [rbp - 0x148]
    rax = v3885;

    // 0x18085300f: add r8, rax
    r8 = v8215;

    // 0x180853012: mov r12, r14
    r12 = v8229;

    // 0x180853015: sub r12, rax
    r12 = t258;

    // 0x180853018: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5155;

    // 0x18085301f: mov rax, qword ptr [rbp - 0xc0]
    rax = v4804;

    // 0x180853026: sub eax, edi
    rax = t259;

    // 0x18085302c: imul ecx, eax
    rcx = t259;

    // 0x18085302f: add ecx, edi
    rcx = t260;

    // 0x18085303b: imul rax, rcx
    rax = t261;

    // 0x18085303f: add rcx, r12
    rcx = t262;

    // 0x180853042: add rax, r12
    rax = t263;

    // 0x180853045: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8285;

    // 0x18085304a: add r8, rcx
    r8 = t264;

    // 0x18085304d: sub rax, rcx
    rax = t265;

    // 0x180853050: sub r14, rcx
    r14 = t266;

    // 0x180853053: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6627;

    // 0x18085305b: add r8, rax
    r8 = v8305;

    // 0x18085305e: sub r14, rax
    r14 = v8321;

    // 0x180853066: add r14, r8
    r14 = v8335;

    // 0x180853069: mov r12, qword ptr [rbp - 0x88]
    r12 = v3432;

    // 0x180853082: mov r8, qword ptr [rbp - 0x68]
    r8 = v4260;

    // 0x1808530a2: imul r8, qword ptr [rbp - 0x160]
    r8 = t267;

    // 0x1808530aa: add r8, rcx
    r8 = t268;

    // 0x1808530ad: add rcx, qword ptr [rbp - 0x78]
    rcx = v8386;

    // 0x1808530b1: mov r14, r15
    r14 = v8147;

    // 0x1808530b4: imul r8, r15
    r8 = t269;

    // 0x1808530b8: add rax, r8
    rax = t270;

    // 0x1808530bb: sub rcx, r8
    rcx = t271;

    // 0x1808530be: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8426;

    // 0x1808530c3: add rcx, rax
    rcx = t272;

    // 0x1808530ce: add r13, r10
    r13 = v8149;

    // 0x1808530d1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6658;

    // 0x1808530d8: sub rcx, r13
    rcx = t273;

    // 0x1808530e5: add rax, rcx
    rax = t274;

    // 0x1808530ec: mov r10, rdi
    r10 = v8329;

    // 0x1808530ef: sub rbx, r13
    rbx = t275;

    // 0x1808530f2: lea rcx, [rax + r13]
    rcx = v8457;

    // 0x1808530f6: sub rbx, rax
    rbx = v8491;

    // 0x180853103: sub rax, rcx
    rax = t276;

    // 0x180853106: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6936;

    // 0x180853111: sub rbx, rax
    rbx = v8501;

    // 0x18085311e: add rdi, rbx
    rdi = t277;

    // 0x180853121: add rcx, qword ptr [rbp - 0x98]
    rcx = t278;

    // 0x180853128: add rcx, rax
    rcx = v8543;

    // 0x180853135: add rax, rcx
    rax = t279;

    // 0x180853138: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7051;

    // 0x180853140: add rax, rdi
    rax = v8561;

    // 0x180853155: imul rdi, r14
    rdi = t280;

    // 0x180853159: add rdi, qword ptr [rbp - 0x168]
    rdi = t281;

    // 0x180853160: sub rsi, r11
    rsi = v8199;

    // 0x18085316d: add r8, rsi
    r8 = t282;

    // 0x180853170: imul r8, qword ptr [rbp - 0x18]
    r8 = v8618;

    // 0x180853175: sub rsi, r8
    rsi = t283;

    // 0x180853178: add r9, rsi
    r9 = t284;

    // 0x18085317f: sub rsi, r9
    rsi = v8630;

    // 0x18085318c: add rax, rsi
    rax = t285;

    // 0x180853193: sub rsi, rax
    rsi = v8650;

    // 0x1808531a0: add rcx, rsi
    rcx = t286;

    // 0x1808531a7: add rdx, rdi
    rdx = t287;

    // 0x1808531aa: add rdx, r11
    rdx = v8694;

    // 0x1808531ad: add rdx, r8
    rdx = t288;

    // 0x1808531b0: add rdx, r9
    rdx = v8710;

    // 0x1808531b3: add rdx, rax
    rdx = v8718;

    // 0x1808531b6: add rdx, rcx
    rdx = v8726;

    // 0x1808531c3: add rax, rdx
    rax = t289;

    // 0x1808531c6: add rax, qword ptr [rbp - 0x10]
    rax = t290;

    // 0x1808531d1: pop rbp
    rbp = v2057;

    // 0x1803ce925: mov rsp, r12
    rsp = v8363;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7351;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7849;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7710;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7912;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8019;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8118;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8355;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8438;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v8792;

    // 0x180019c53: mov rbp, rdx
    rbp = v8802;

    // 0x180019c56: mov rsi, rcx
    rsi = v8800;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5085;

    // 0x180019c6b: mov rdi, r9
    rdi = v8814;

    // 0x180019c6e: imul rdi, rdx
    rdi = t291;

    // 0x180019c72: mov r8, rdi
    r8 = v8980;

    // 0x180019c75: shr r8, 0x20
    r8 = t292;

    // 0x180019c79: mov rcx, rdi
    rcx = v8980;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t293;

    // 0x180019c80: shr r8, cl
    r8 = t294;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9019;

    // 0x180019c97: sub rcx, r12
    rcx = v9021;

    // 0x180019ca3: xor rdi, r8
    rdi = t295;

    // 0x180019ca6: imul rdi, rdx
    rdi = t296;

    // 0x180019caa: xor rdi, r9
    rdi = t297;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9017;

    // 0x180019cb8: sub rcx, r13
    rcx = v9071;

    // 0x180019cc4: sub rax, r13
    rax = v9019;

    // 0x180019cd1: imul rcx, rdi
    rcx = t298;

    // 0x180019cdf: xor r15, rcx
    r15 = t299;

    // 0x180019ce7: mov rbp, rax
    rbp = v9094;

    // 0x180019cea: mov ecx, r15d
    rcx = t300;

    // 0x180019cfa: imul rcx, rdi
    rcx = t301;

    // 0x180019d08: xor rdx, rcx
    rdx = t302;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9148;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9155;

    // 0x180019d11: add rbp, rax
    rbp = v9094;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9092;

    // 0x180019d23: cmova rbp, rdx
    rbp = t303;

    // 0x180019d31: imul rax, rdi
    rax = t304;

    // 0x180019d44: xor rcx, r9
    rcx = t305;

    // 0x180019d47: xor rcx, rax
    rcx = t306;

    // 0x180019d54: imul rax, rdi
    rax = t307;

    // 0x180019d5f: sub r8, rax
    r8 = t308;

    // 0x180019d62: mov rdx, rbp
    rdx = v9201;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t316;
    *(uint8_t*)0x7fff001fee7e = t317;
    *(uint8_t*)0x7fff001fee7d = t318;
    *(uint8_t*)0x7fff001fee7c = t319;
    *(uint8_t*)0x7fff001fee7b = t320;
    *(uint8_t*)0x7fff001fee7a = t321;
    *(uint8_t*)0x7fff001fee79 = t322;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t330;
    *(uint8_t*)0x7fff001feebe = t331;
    *(uint8_t*)0x7fff001feebd = t332;
    *(uint8_t*)0x7fff001feebc = t333;
    *(uint8_t*)0x7fff001feebb = t334;
    *(uint8_t*)0x7fff001feeba = t335;
    *(uint8_t*)0x7fff001feeb9 = t336;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t337;
    *(uint8_t*)0x7fff001feec6 = t338;
    *(uint8_t*)0x7fff001feec5 = t339;
    *(uint8_t*)0x7fff001feec4 = t340;
    *(uint8_t*)0x7fff001feec3 = t341;
    *(uint8_t*)0x7fff001feec2 = t342;
    *(uint8_t*)0x7fff001feec1 = t343;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t344;
    *(uint8_t*)0x7fff001feee6 = t345;
    *(uint8_t*)0x7fff001feee5 = t346;
    *(uint8_t*)0x7fff001feee4 = t347;
    *(uint8_t*)0x7fff001feee3 = t348;
    *(uint8_t*)0x7fff001feee2 = t349;
    *(uint8_t*)0x7fff001feee1 = t350;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t351;
    *(uint8_t*)0x7fff001feefe = t352;
    *(uint8_t*)0x7fff001feefd = t353;
    *(uint8_t*)0x7fff001feefc = t354;
    *(uint8_t*)0x7fff001feefb = t355;
    *(uint8_t*)0x7fff001feefa = t356;
    *(uint8_t*)0x7fff001feef9 = t357;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t358;
    *(uint8_t*)0x7fff001fef0e = t359;
    *(uint8_t*)0x7fff001fef0d = t360;
    *(uint8_t*)0x7fff001fef0c = t361;
    *(uint8_t*)0x7fff001fef0b = t362;
    *(uint8_t*)0x7fff001fef0a = t363;
    *(uint8_t*)0x7fff001fef09 = t364;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t379;
    *(uint8_t*)0x7fff001fef7e = t380;
    *(uint8_t*)0x7fff001fef7d = t381;
    *(uint8_t*)0x7fff001fef7c = t382;
    *(uint8_t*)0x7fff001fef7b = t383;
    *(uint8_t*)0x7fff001fef7a = t384;
    *(uint8_t*)0x7fff001fef79 = t385;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t386;
    *(uint8_t*)0x7fff001fefbe = t387;
    *(uint8_t*)0x7fff001fefbd = t388;
    *(uint8_t*)0x7fff001fefbc = t389;
    *(uint8_t*)0x7fff001fefbb = t390;
    *(uint8_t*)0x7fff001fefba = t391;
    *(uint8_t*)0x7fff001fefb9 = t392;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bf4cb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181707b10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181707b21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180851ee1: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180851ef4: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t393;
    *(uint8_t*)0x7fff001fecf6 = t394;
    *(uint8_t*)0x7fff001fecf5 = t395;
    *(uint8_t*)0x7fff001fecf4 = t396;
    *(uint8_t*)0x7fff001fecf3 = t397;
    *(uint8_t*)0x7fff001fecf2 = t398;
    *(uint8_t*)0x7fff001fecf1 = t399;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x180851f0b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2807;

    // 0x180851f2e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2833;

    // 0x180851f32: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x180851f55: cmp r13, rax
    *(bytes<0>*)<sym> = 0xacbba3491244d400;

    // 0x180851f5c: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2900;

    // 0x180851f6c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8e860812ad86f8e;

    // 0x180851f73: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x180851f81: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8e860812ad86f8d;

    // 0x180851f8d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2962;

    // 0x180851faf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v2997;

    // 0x180851fba: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t407;
    *(uint8_t*)0x7fff001feda6 = t408;
    *(uint8_t*)0x7fff001feda5 = t409;
    *(uint8_t*)0x7fff001feda4 = t410;
    *(uint8_t*)0x7fff001feda3 = t411;
    *(uint8_t*)0x7fff001feda2 = t412;
    *(uint8_t*)0x7fff001feda1 = t413;
    *(uint64_t*)0x7fff001feda0 = v3016;

    // 0x180851fd4: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3044;

    // 0x180851fde: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3064;

    // 0x180851fea: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t414;
    *(uint8_t*)0x7fff001fecde = t415;
    *(uint8_t*)0x7fff001fecdd = t416;
    *(uint8_t*)0x7fff001fecdc = t417;
    *(uint8_t*)0x7fff001fecdb = t418;
    *(uint8_t*)0x7fff001fecda = t419;
    *(uint8_t*)0x7fff001fecd9 = t420;
    *(uint64_t*)0x7fff001fecd8 = v3082;

    // 0x180852003: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t421;
    *(uint8_t*)0x7fff001fece6 = t422;
    *(uint8_t*)0x7fff001fece5 = t423;
    *(uint8_t*)0x7fff001fece4 = t424;
    *(uint8_t*)0x7fff001fece3 = t425;
    *(uint8_t*)0x7fff001fece2 = t426;
    *(uint8_t*)0x7fff001fece1 = t427;
    *(uint64_t*)0x7fff001fece0 = v3099;

    // 0x180852027: cmp rax, 1
    *(bytes<0>*)<sym> = t428;

    // 0x18085202b: adc r15d, -1
    *(bytes<0>*)<sym> = t429;

    // 0x18085202f: sub r15d, esi
    *(bytes<0>*)<sym> = t430;

    // 0x180852035: cmp rcx, rax
    *(bytes<0>*)<sym> = t431;

    // 0x180852038: adc r15d, 0
    *(bytes<0>*)<sym> = t432;

    // 0x18085209e: mov ebx, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x1808520a1: xor ebx, r12d
    *(bytes<0>*)<sym> = t434;

    // 0x1808520fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t435;
    *(uint8_t*)0x7fff001fedde = t436;
    *(uint8_t*)0x7fff001feddd = t437;
    *(uint8_t*)0x7fff001feddc = t438;
    *(uint8_t*)0x7fff001feddb = t439;
    *(uint8_t*)0x7fff001fedda = t440;
    *(uint8_t*)0x7fff001fedd9 = t441;
    *(uint64_t*)0x7fff001fedd8 = v3424;

    // 0x18085210d: mov r14d, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x18085211c: xor ebx, 0x6683335
    *(bytes<0>*)<sym> = t443;

    // 0x180852122: lea eax, [rbx - 0x7f8265e0]
    *(bytes<0>*)<sym> = t444;

    // 0x180852128: shr eax, 0x13
    *(bytes<0>*)<sym> = t445;

    // 0x18085212f: add r12d, 0x807d9a20
    *(bytes<0>*)<sym> = t446;

    // 0x18085214c: and r12d, esi
    *(bytes<0>*)<sym> = t447;

    // 0x18085214f: cmp r12d, edx
    *(bytes<0>*)<sym> = v3546;

    // 0x180852156: mov esi, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x180852159: shr esi, 9
    *(bytes<0>*)<sym> = t449;

    // 0x18085215c: and esi, 0xf
    *(bytes<0>*)<sym> = t450;

    // 0x18085215f: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t451;

    // 0x180852164: lea edx, [rax + r10]
    *(bytes<0>*)<sym> = t452;

    // 0x18085217d: cmp dil, sil
    *(bytes<0>*)<sym> = t453;

    // 0x180852183: mov eax, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x180852188: cmp bl, r14b
    *(bytes<0>*)<sym> = t455;

    // 0x180852191: cmp bl, dl
    *(bytes<0>*)<sym> = t456;

    // 0x18085219a: shl r11d, 0x13
    *(bytes<0>*)<sym> = t457;

    // 0x18085219e: or r11d, r12d
    *(bytes<0>*)<sym> = t458;

    // 0x1808521a1: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t459;
    *(uint8_t*)0x7fff001fecd6 = t460;
    *(uint8_t*)0x7fff001fecd5 = t461;
    *(uint8_t*)0x7fff001fecd4 = t462;
    *(uint8_t*)0x7fff001fecd3 = t463;
    *(uint8_t*)0x7fff001fecd2 = t464;
    *(uint8_t*)0x7fff001fecd1 = t465;
    *(uint64_t*)0x7fff001fecd0 = v3730;

    // 0x1808521a8: shr r11d, cl
    *(bytes<0>*)<sym> = t466;

    // 0x1808521ab: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t467;
    *(uint8_t*)0x7fff001fed16 = t468;
    *(uint8_t*)0x7fff001fed15 = t469;
    *(uint8_t*)0x7fff001fed14 = t470;
    *(uint8_t*)0x7fff001fed13 = t471;
    *(uint8_t*)0x7fff001fed12 = t472;
    *(uint8_t*)0x7fff001fed11 = t473;
    *(uint64_t*)0x7fff001fed10 = v3749;

    // 0x1808521c0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3432;

    // 0x1808521ce: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t474;
    *(uint8_t*)0x7fff001fed06 = t475;
    *(uint8_t*)0x7fff001fed05 = t476;
    *(uint8_t*)0x7fff001fed04 = t477;
    *(uint8_t*)0x7fff001fed03 = t478;
    *(uint8_t*)0x7fff001fed02 = t479;
    *(uint8_t*)0x7fff001fed01 = t480;
    *(uint64_t*)0x7fff001fed00 = v3784;

    // 0x1808521d8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x75;
    *(uint8_t*)0x7fff001fed9e = 0x60;
    *(uint8_t*)0x7fff001fed9d = 0x75;
    *(uint8_t*)0x7fff001fed9c = 0x5f;
    *(uint8_t*)0x7fff001fed9b = 0x70;
    *(uint8_t*)0x7fff001fed9a = 0xc2;
    *(uint8_t*)0x7fff001fed99 = 0x99;
    *(uint64_t*)0x7fff001fed98 = v3803;

    // 0x1808521e7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t481;
    *(uint8_t*)0x7fff001fed26 = t482;
    *(uint8_t*)0x7fff001fed25 = t483;
    *(uint8_t*)0x7fff001fed24 = t484;
    *(uint8_t*)0x7fff001fed23 = t485;
    *(uint8_t*)0x7fff001fed22 = t486;
    *(uint8_t*)0x7fff001fed21 = t487;
    *(uint64_t*)0x7fff001fed20 = v3818;

    // 0x1808521f2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3831;

    // 0x1808521fd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t488;
    *(uint8_t*)0x7fff001fedc6 = t489;
    *(uint8_t*)0x7fff001fedc5 = t490;
    *(uint8_t*)0x7fff001fedc4 = t491;
    *(uint8_t*)0x7fff001fedc3 = t492;
    *(uint8_t*)0x7fff001fedc2 = t493;
    *(uint8_t*)0x7fff001fedc1 = t494;
    *(uint64_t*)0x7fff001fedc0 = v3844;

    // 0x18085220f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t495;
    *(uint8_t*)0x7fff001fed1e = t496;
    *(uint8_t*)0x7fff001fed1d = t497;
    *(uint8_t*)0x7fff001fed1c = t498;
    *(uint8_t*)0x7fff001fed1b = t499;
    *(uint8_t*)0x7fff001fed1a = t500;
    *(uint8_t*)0x7fff001fed19 = t501;
    *(uint64_t*)0x7fff001fed18 = v3859;

    // 0x18085221d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3872;

    // 0x18085222b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t502;
    *(uint8_t*)0x7fff001fecee = t503;
    *(uint8_t*)0x7fff001feced = t504;
    *(uint8_t*)0x7fff001fecec = t505;
    *(uint8_t*)0x7fff001feceb = t506;
    *(uint8_t*)0x7fff001fecea = t507;
    *(uint8_t*)0x7fff001fece9 = t508;
    *(uint64_t*)0x7fff001fece8 = v3885;

    // 0x180852239: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t509;
    *(uint8_t*)0x7fff001fede6 = t510;
    *(uint8_t*)0x7fff001fede5 = t511;
    *(uint8_t*)0x7fff001fede4 = t512;
    *(uint8_t*)0x7fff001fede3 = t513;
    *(uint8_t*)0x7fff001fede2 = t514;
    *(uint8_t*)0x7fff001fede1 = t515;
    *(uint64_t*)0x7fff001fede0 = v3898;

    // 0x18085224b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t516;
    *(uint8_t*)0x7fff001fed0e = t517;
    *(uint8_t*)0x7fff001fed0d = t518;
    *(uint8_t*)0x7fff001fed0c = t519;
    *(uint8_t*)0x7fff001fed0b = t520;
    *(uint8_t*)0x7fff001fed0a = t521;
    *(uint8_t*)0x7fff001fed09 = t522;
    *(uint64_t*)0x7fff001fed08 = v3857;

    // 0x180852273: cmp rdx, rax
    *(bytes<0>*)<sym> = t523;

    // 0x180852276: adc ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t524;

    // 0x18085228d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc7b552322754c9;

    // 0x180852290: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1808522a0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfc7b552322754ca;

    // 0x1808522a3: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x9f;
    *(uint8_t*)0x7fff001fed96 = 0x94;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0x92;
    *(uint8_t*)0x7fff001fed92 = 0x6a;
    *(uint8_t*)0x7fff001fed91 = 0x46;
    *(uint64_t*)0x7fff001fed90 = v2820;

    // 0x1808522ad: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4036;

    // 0x1808522cf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v4068;

    // 0x1808522f8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t525;
    *(uint8_t*)0x7fff001fee16 = t526;
    *(uint8_t*)0x7fff001fee15 = t527;
    *(uint8_t*)0x7fff001fee14 = t528;
    *(uint8_t*)0x7fff001fee13 = t529;
    *(uint8_t*)0x7fff001fee12 = t530;
    *(uint8_t*)0x7fff001fee11 = t531;
    *(uint64_t*)0x7fff001fee10 = v4139;

    // 0x180852343: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180852358: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0xa8;
    *(uint8_t*)0x7fff001fedca = 0x2e;
    *(uint8_t*)0x7fff001fedc9 = 0x9b;
    *(uint64_t*)0x7fff001fedc8 = v4260;

    // 0x180852485: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180852497: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x100;

    // 0x1808524a8: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808524bb: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808524e9: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4850;

    // 0x1808524f5: mov ecx, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x180852505: mov byte ptr [r10 + rcx], al
    *(uint8_t*)0x7fff001ff02f = t533;
    *(uint8_t*)0x7fff001ff02f = t533;

    // 0x180852554: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4972;

    // 0x180852672: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t534;
    *(uint8_t*)0x7fff001fed2e = t535;
    *(uint8_t*)0x7fff001fed2d = t536;
    *(uint8_t*)0x7fff001fed2c = t537;
    *(uint8_t*)0x7fff001fed2b = t538;
    *(uint8_t*)0x7fff001fed2a = t539;
    *(uint8_t*)0x7fff001fed29 = t540;
    *(uint64_t*)0x7fff001fed28 = v5155;

    // 0x1808526ab: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t541;
    *(uint8_t*)0x7fff001fed36 = t542;
    *(uint8_t*)0x7fff001fed35 = t543;
    *(uint8_t*)0x7fff001fed34 = t544;
    *(uint8_t*)0x7fff001fed33 = t545;
    *(uint8_t*)0x7fff001fed32 = t546;
    *(uint8_t*)0x7fff001fed31 = t547;
    *(uint64_t*)0x7fff001fed30 = v5355;

    // 0x1808526c5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t548;
    *(uint8_t*)0x7fff001fed46 = t549;
    *(uint8_t*)0x7fff001fed45 = t550;
    *(uint8_t*)0x7fff001fed44 = t551;
    *(uint8_t*)0x7fff001fed43 = t552;
    *(uint8_t*)0x7fff001fed42 = t553;
    *(uint8_t*)0x7fff001fed41 = t554;
    *(uint64_t*)0x7fff001fed40 = v5390;

    // 0x18085270e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t555;
    *(uint8_t*)0x7fff001fed4e = t556;
    *(uint8_t*)0x7fff001fed4d = t557;
    *(uint8_t*)0x7fff001fed4c = t558;
    *(uint8_t*)0x7fff001fed4b = t559;
    *(uint8_t*)0x7fff001fed4a = t560;
    *(uint8_t*)0x7fff001fed49 = t561;
    *(uint64_t*)0x7fff001fed48 = v5477;

    // 0x180852718: and ebx, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x18085275a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t563;
    *(uint8_t*)0x7fff001fed5e = t564;
    *(uint8_t*)0x7fff001fed5d = t565;
    *(uint8_t*)0x7fff001fed5c = t566;
    *(uint8_t*)0x7fff001fed5b = t567;
    *(uint8_t*)0x7fff001fed5a = t568;
    *(uint8_t*)0x7fff001fed59 = t569;
    *(uint64_t*)0x7fff001fed58 = v5565;

    // 0x18085279d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t570;
    *(uint8_t*)0x7fff001fed56 = t571;
    *(uint8_t*)0x7fff001fed55 = t572;
    *(uint8_t*)0x7fff001fed54 = t573;
    *(uint8_t*)0x7fff001fed53 = t574;
    *(uint8_t*)0x7fff001fed52 = t575;
    *(uint8_t*)0x7fff001fed51 = t576;
    *(uint64_t*)0x7fff001fed50 = v5645;

    // 0x1808527da: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5085;

    // 0x1808527f5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v5750;

    // 0x180852804: and ecx, r9d
    *(bytes<0>*)<sym> = t584;

    // 0x180852807: or ecx, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x18085280c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v5781;

    // 0x1808528c9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5998;

    // 0x180852928: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x811326a0993795a6;

    // 0x18085295d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6169;

    // 0x18085296b: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x2f;
    *(uint8_t*)0x7fff001fed8e = 0xfb;
    *(uint8_t*)0x7fff001fed8d = 0x75;
    *(uint8_t*)0x7fff001fed8c = 0xe2;
    *(uint8_t*)0x7fff001fed8b = 0x3c;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0x48;
    *(uint64_t*)0x7fff001fed88 = v6198;

    // 0x180852a4d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6462;

    // 0x180852a68: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4804;

    // 0x180852aa0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdbbae0408bef3fc3;

    // 0x180852ad7: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6627;

    // 0x180852ae5: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x1b;
    *(uint8_t*)0x7fff001fed6e = 0x4f;
    *(uint8_t*)0x7fff001fed6d = 0xb5;
    *(uint8_t*)0x7fff001fed6c = 0xd2;
    *(uint8_t*)0x7fff001fed6b = 0xd3;
    *(uint8_t*)0x7fff001fed6a = 0xf4;
    *(uint8_t*)0x7fff001fed69 = 0x9f;
    *(uint64_t*)0x7fff001fed68 = v6658;

    // 0x180852bdd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6936;

    // 0x180852c2a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6e6074e7294b83ed;

    // 0x180852c8d: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7051;

    // 0x180852c94: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v7175;

    // 0x180852d4d: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7349;

    // 0x180852d54: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t600;
    *(uint8_t*)0x7fff001fedc6 = t601;
    *(uint8_t*)0x7fff001fedc5 = t602;
    *(uint8_t*)0x7fff001fedc4 = t603;
    *(uint8_t*)0x7fff001fedc3 = t604;
    *(uint8_t*)0x7fff001fedc2 = t605;
    *(uint8_t*)0x7fff001fedc1 = t606;
    *(uint64_t*)0x7fff001fedc0 = v7446;

    // 0x180852d6d: cmp rax, 1
    *(bytes<0>*)<sym> = t607;

    // 0x180852d78: adc ecx, 0
    *(bytes<0>*)<sym> = t608;

    // 0x180852e42: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7327;

    // 0x180852e52: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7762;

    // 0x180852e8b: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t609;
    *(uint8_t*)0x7fff001fee46 = t610;
    *(uint8_t*)0x7fff001fee45 = t611;
    *(uint8_t*)0x7fff001fee44 = t612;
    *(uint8_t*)0x7fff001fee43 = t613;
    *(uint8_t*)0x7fff001fee42 = t614;
    *(uint8_t*)0x7fff001fee41 = t615;
    *(uint64_t*)0x7fff001fee40 = v7825;

    // 0x180852e8e: mov qword ptr [r15 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t616;
    *(uint8_t*)0x7fff001fee7e = t617;
    *(uint8_t*)0x7fff001fee7d = t618;
    *(uint8_t*)0x7fff001fee7c = t619;
    *(uint8_t*)0x7fff001fee7b = t620;
    *(uint8_t*)0x7fff001fee7a = t621;
    *(uint8_t*)0x7fff001fee79 = t622;
    *(uint64_t*)0x7fff001fee78 = v7351;

    // 0x180852e96: mov qword ptr [r15 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t623;
    *(uint8_t*)0x7fff001feebe = t624;
    *(uint8_t*)0x7fff001feebd = t625;
    *(uint8_t*)0x7fff001feebc = t626;
    *(uint8_t*)0x7fff001feebb = t627;
    *(uint8_t*)0x7fff001feeba = t628;
    *(uint8_t*)0x7fff001feeb9 = t629;
    *(uint64_t*)0x7fff001feeb8 = v7849;

    // 0x180852e9a: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t630;
    *(uint8_t*)0x7fff001feec6 = t631;
    *(uint8_t*)0x7fff001feec5 = t632;
    *(uint8_t*)0x7fff001feec4 = t633;
    *(uint8_t*)0x7fff001feec3 = t634;
    *(uint8_t*)0x7fff001feec2 = t635;
    *(uint8_t*)0x7fff001feec1 = t636;
    *(uint64_t*)0x7fff001feec0 = v7710;

    // 0x180852ea4: and edx, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x180852ec0: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t638;
    *(uint8_t*)0x7fff001feece = t639;
    *(uint8_t*)0x7fff001feecd = t640;
    *(uint8_t*)0x7fff001feecc = t641;
    *(uint8_t*)0x7fff001feecb = t642;
    *(uint8_t*)0x7fff001feeca = t643;
    *(uint8_t*)0x7fff001feec9 = t644;
    *(uint64_t*)0x7fff001feec8 = v7912;

    // 0x180852f26: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t645;
    *(uint8_t*)0x7fff001fef0e = t646;
    *(uint8_t*)0x7fff001fef0d = t647;
    *(uint8_t*)0x7fff001fef0c = t648;
    *(uint8_t*)0x7fff001fef0b = t649;
    *(uint8_t*)0x7fff001fef0a = t650;
    *(uint8_t*)0x7fff001fef09 = t651;
    *(uint64_t*)0x7fff001fef08 = v8019;

    // 0x180852f75: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v8118;

    // 0x180853026: sub eax, edi
    *(bytes<0>*)<sym> = t652;

    // 0x18085302f: add ecx, edi
    *(bytes<0>*)<sym> = t653;

    // 0x180853070: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t654;
    *(uint8_t*)0x7fff001fef66 = t655;
    *(uint8_t*)0x7fff001fef65 = t656;
    *(uint8_t*)0x7fff001fef64 = t657;
    *(uint8_t*)0x7fff001fef63 = t658;
    *(uint8_t*)0x7fff001fef62 = t659;
    *(uint8_t*)0x7fff001fef61 = t660;
    *(uint64_t*)0x7fff001fef60 = v8355;

    // 0x1808530c6: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t661;
    *(uint8_t*)0x7fff001fefb6 = t662;
    *(uint8_t*)0x7fff001fefb5 = t663;
    *(uint8_t*)0x7fff001fefb4 = t664;
    *(uint8_t*)0x7fff001fefb3 = t665;
    *(uint8_t*)0x7fff001fefb2 = t666;
    *(uint8_t*)0x7fff001fefb1 = t667;
    *(uint64_t*)0x7fff001fefb0 = v8438;

    // 0x180853143: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t668;
    *(uint8_t*)0x7fff001fefde = t669;
    *(uint8_t*)0x7fff001fefdd = t670;
    *(uint8_t*)0x7fff001fefdc = t671;
    *(uint8_t*)0x7fff001fefdb = t672;
    *(uint8_t*)0x7fff001fefda = t673;
    *(uint8_t*)0x7fff001fefd9 = t674;
    *(uint64_t*)0x7fff001fefd8 = v8575;

    // 0x1803ce928: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ce92d;

    // 0x1803ce935: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ce93a;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t675;
    *(uint8_t*)0x7fff001feff6 = t676;
    *(uint8_t*)0x7fff001feff5 = t677;
    *(uint8_t*)0x7fff001feff4 = t678;
    *(uint8_t*)0x7fff001feff3 = t679;
    *(uint8_t*)0x7fff001feff2 = t680;
    *(uint8_t*)0x7fff001feff1 = t681;
    *(uint64_t*)0x7fff001feff0 = v8808;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t682;
    *(uint8_t*)0x7fff001fefee = t683;
    *(uint8_t*)0x7fff001fefed = t684;
    *(uint8_t*)0x7fff001fefec = t685;
    *(uint8_t*)0x7fff001fefeb = t686;
    *(uint8_t*)0x7fff001fefea = t687;
    *(uint8_t*)0x7fff001fefe9 = t688;
    *(uint64_t*)0x7fff001fefe8 = v8812;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t689;
    *(uint8_t*)0x7fff001fefe6 = t690;
    *(uint8_t*)0x7fff001fefe5 = t691;
    *(uint8_t*)0x7fff001fefe4 = t692;
    *(uint8_t*)0x7fff001fefe3 = t693;
    *(uint8_t*)0x7fff001fefe2 = t694;
    *(uint8_t*)0x7fff001fefe1 = t695;
    *(uint64_t*)0x7fff001fefe0 = v8832;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v8822;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t696;
    *(uint8_t*)0x7fff001fefd6 = t697;
    *(uint8_t*)0x7fff001fefd5 = t698;
    *(uint8_t*)0x7fff001fefd4 = t699;
    *(uint8_t*)0x7fff001fefd3 = t700;
    *(uint8_t*)0x7fff001fefd2 = t701;
    *(uint8_t*)0x7fff001fefd1 = t702;
    *(uint64_t*)0x7fff001fefd0 = v8828;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t703;
    *(uint8_t*)0x7fff001fefce = t704;
    *(uint8_t*)0x7fff001fefcd = t705;
    *(uint8_t*)0x7fff001fefcc = t706;
    *(uint8_t*)0x7fff001fefcb = t707;
    *(uint8_t*)0x7fff001fefca = t708;
    *(uint8_t*)0x7fff001fefc9 = t709;
    *(uint64_t*)0x7fff001fefc8 = v8786;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t710;
    *(uint8_t*)0x7fff001fefc6 = t711;
    *(uint8_t*)0x7fff001fefc5 = t712;
    *(uint8_t*)0x7fff001fefc4 = t713;
    *(uint8_t*)0x7fff001fefc3 = t714;
    *(uint8_t*)0x7fff001fefc2 = t715;
    *(uint8_t*)0x7fff001fefc1 = t716;
    *(uint64_t*)0x7fff001fefc0 = v8842;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t717;
    *(uint8_t*)0x7fff001fefbe = t718;
    *(uint8_t*)0x7fff001fefbd = t719;
    *(uint8_t*)0x7fff001fefbc = t720;
    *(uint8_t*)0x7fff001fefbb = t721;
    *(uint8_t*)0x7fff001fefba = t722;
    *(uint8_t*)0x7fff001fefb9 = t723;
    *(uint64_t*)0x7fff001fefb8 = v8820;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v8974;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v8974;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v8968;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9073;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t731;
    *(uint8_t*)0x7fff001fef86 = t732;
    *(uint8_t*)0x7fff001fef85 = t733;
    *(uint8_t*)0x7fff001fef84 = t734;
    *(uint8_t*)0x7fff001fef83 = t735;
    *(uint8_t*)0x7fff001fef82 = t736;
    *(uint8_t*)0x7fff001fef81 = t737;
    *(uint64_t*)0x7fff001fef80 = v8970;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t738;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9092;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t740;
    *(uint8_t*)0x7fff001fefa6 = t741;
    *(uint8_t*)0x7fff001fefa5 = t742;
    *(uint8_t*)0x7fff001fefa4 = t743;
    *(uint8_t*)0x7fff001fefa3 = t744;
    *(uint8_t*)0x7fff001fefa2 = t745;
    *(uint8_t*)0x7fff001fefa1 = t746;
    *(uint64_t*)0x7fff001fefa0 = v8814;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;
```
