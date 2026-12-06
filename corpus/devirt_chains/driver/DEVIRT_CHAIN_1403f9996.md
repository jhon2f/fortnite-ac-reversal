# Devirtualized pseudocode — chain driver_1403f9996

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9996` |
| seed | `0xb706c0eda49d66fb` |
| insns_emulated | `2239` |
| expected_insns | `1823` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1891 |
| raw mem_writes | 2725 |
| stmts after lifting | 4616 |
| constant-only writes before fold | 3268 |
| constant-only writes after fold  | 3268 |
| byte-stores coalesced | 287 |
| stmts killed by DCE | 2391 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x3513e403c6f52d6b
   r13 = 0xeeb8a4f6913d133d
   rsp = 0x7fff001feef0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (0x10 + v2846)
    t2 = (v2846 >> 0x2a)
    t3 = (v2850 & v2859)
    t4 = zext<?>(v2876)
    t5 = (v2877 << 0x2a)
    t6 = (v2885 | v2861)
    t7 = (v2946 - v2892)
    t8 = (v3079 >> 0x2a)
    t9 = (v2844 + v3088)
   t10 = (v3090 & v2859)
   t11 = zext<?>(v3107)
   t12 = (v3108 << 0x2a)
   t13 = (v3156 | v3092)
   t14 = (v3326 - v3163)
   t15 = zext<?>(v3648)
   t16 = zext<?>(v3651)
   t17 = zext<?>(v3659)
   t18 = zext<?>(v3662)
   t19 = (v3670 >> 0x1c)
   t20 = zext<?>(v3681)
   t21 = zext<?>(v3684)
   t22 = concat(0x0, ((v3703 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3711)
   t24 = (v3714 << 0x1c)
   t25 = (v3663 | v3716)
   t26 = (v3730 >> 0x38)
   t27 = concat(0x0, ((v3744 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v3703 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v3703 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3732)))
   t30 = zext<?>(v3764)
   t31 = (v3765 << 0x38)
   t32 = (v3776 & v3774)
   t33 = (v3778 | v3767)
   t34 = (v3833 - v3787)
   t35 = zext<?>(v3884)
   t36 = zext<?>(v3887)
   t37 = zext<?>(v3903)
   t38 = (v3904 << 0x1c)
   t39 = (v3888 | v3914)
   t40 = zext<?>(v3928)
   t41 = concat(extract<63:8>(v3732), (extract<7:0>(v3732) + zext<?>(v3938)))
   t42 = zext<?>(v3953)
   t43 = (v3954 << 0x38)
   t44 = (v3921 & v3785)
   t45 = (v3963 | v3956)
   t46 = (v4242 - v3970)
   t47 = (v4442 - v3970)
   t48 = zext<?>(v7309)
   t49 = zext<?>(v7314)
   t50 = (v7322 >> 0x1c)
   t51 = concat(0x0, (((~(v7342) & ~(v7346)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v7350)
   t53 = (v7361 << 0x1c)
   t54 = (v7315 | v7365)
   t55 = zext<?>(v7379)
   t56 = (v7324 >> 0x38)
   t57 = concat(extract<63:8>(v7380), (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v7351), ((v7409 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((((~(v7342) & ~(v7346)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, (((((~(v7342) & ~(v7346)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, ((((((~(v7342) & ~(v7346)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7387)))
   t62 = zext<?>(v7436)
   t63 = (v7437 << 0x38)
   t64 = (v7372 & v7446)
   t65 = (v7448 | v7439)
   t66 = (v7485 - v7455)
   t67 = (v7499 - v7455)
   t68 = concat(extract<63:8>(v7676), 0x0)
   t69 = (v8277 - v8275)
   t70 = (v8514 * v2988)
   t71 = (v8522 ^ v8520)
   t72 = (v8524 * v8520)
   t73 = (v8535 >> 0x3c)
   t74 = (v8544 >> 0x20)
   t75 = (v8546 >> (zext<64>(extract<7:0>(v8537)) & 0x3f))
   t76 = (v8553 ^ v8531)
   t77 = (v8570 * v8520)
   t78 = (v8583 ^ v8581)
   t79 = (v8585 * v8581)
   t80 = (v8596 >> 0x3c)
   t81 = (v8605 >> 0x20)
   t82 = (v8607 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
   t83 = (v8614 ^ v8592)
   t84 = (v8621 * v8581)
   t85 = (v8628 ^ v8577)
   t86 = (v8641 ^ v8639)
   t87 = (v8643 * v8639)
   t88 = (v8654 >> 0x3c)
   t89 = (v8663 >> 0x20)
   t90 = (v8665 >> (zext<64>(extract<7:0>(v8656)) & 0x3f))
   t91 = (v8679 ^ v8632)
   t92 = (v8672 ^ v8650)
   t93 = (v8688 * v8639)
   t94 = (v8695 ^ v8577)
   t95 = (v8706 ^ v8699)
   t96 = (v8715 | v8681)
   t97 = concat(0x3, ((v8768 == 1) ? 0x1 : 0x0))
   t98 = (v8785 ^ v8783)
   t99 = (v8787 * v8783)
  t100 = (v8798 >> 0x3c)
  t101 = (v8807 >> 0x20)
  t102 = (v8809 >> (zext<64>(extract<7:0>(v8800)) & 0x3f))
  t103 = (v8816 ^ v8794)
  t104 = (v8823 * v8783)
  t105 = (v8830 ^ v8577)
  t106 = (v8850 ^ v8843)
  t107 = concat(0x0, ((v8864 == 1) ? 0x1 : 0x0))
  t108 = (v8516 ^ v8881)
  t109 = (v8883 * v8881)
  t110 = (v8894 >> 0x3c)
  t111 = (v8903 >> 0x20)
  t112 = (v8905 >> (zext<64>(extract<7:0>(v8896)) & 0x3f))
  t113 = (v8912 ^ v8890)
  t114 = (v8939 * v8881)
  t115 = (v8946 ^ v8577)
  t116 = (v8986 + v8978)
  t117 = (v9019 ^ v8581)
  t118 = (v9021 * v8581)
  t119 = (v9032 >> 0x3c)
  t120 = (v9041 >> 0x20)
  t121 = (v9043 >> (zext<64>(extract<7:0>(v9034)) & 0x3f))
  t122 = (v9050 ^ v9028)
  t123 = (v9102 * v8581)
  t124 = (v9115 ^ v9113)
  t125 = (v9117 * v9113)
  t126 = (v9128 >> 0x3c)
  t127 = (v9137 >> 0x20)
  t128 = (v9139 >> (zext<64>(extract<7:0>(v9130)) & 0x3f))
  t129 = (v9146 ^ v9124)
  t130 = (v9153 * v9113)
  t131 = (v9109 ^ v9160)
  t132 = (v9171 ^ v9164)
  t133 = (v9182 ^ v9180)
  t134 = (v9184 * v9180)
  t135 = (v9195 >> 0x3c)
  t136 = (v9204 >> 0x20)
  t137 = (v9206 >> (zext<64>(extract<7:0>(v9197)) & 0x3f))
  t138 = (v9213 ^ v9191)
  t139 = (v9220 * v9180)
  t140 = (v9227 ^ v9160)
  t141 = (v9240 ^ v9238)
  t142 = (v9242 * v9238)
  t143 = (v9253 >> 0x3c)
  t144 = (v9262 >> 0x20)
  t145 = (v9264 >> (zext<64>(extract<7:0>(v9255)) & 0x3f))
  t146 = (v9278 ^ v9231)
  t147 = (v9280 | v9173)
  t148 = (v9271 ^ v9249)
  t149 = (v9294 * v9238)
  t150 = (v9301 ^ v9160)
  t151 = (v9312 ^ v9305)
  t152 = (v9314 | v9287)
  t153 = concat(0x0, ((v9354 == 1) ? 0x1 : 0x0))
  t154 = (v9367 ^ v9365)
  t155 = (v9369 * v9365)
  t156 = (v9380 >> 0x3c)
  t157 = (v9389 >> 0x20)
  t158 = (v9391 >> (zext<64>(extract<7:0>(v9382)) & 0x3f))
  t159 = (v9398 ^ v9376)
  t160 = (v9405 * v9365)
  t161 = (v9412 ^ v9160)
  t162 = (v9460 + v9452)
  t163 = (v9629 * v9017)
  t164 = (v9631 + v9613)
  t165 = (v9613 + v9017)
  t166 = (v11068 & v11066)
  t167 = (v11064 | v11070)
  t168 = -(v11077)
  t169 = (v11066 - v11077)
  t170 = (v11092 + v11077)
  t171 = (v11106 - v11092)
  t172 = (v11167 | v8763)
  t173 = concat(extract<63:8>(v11169), ((v11174 == 0) ? 0x1 : 0x0))
  t174 = concat(extract<63:8>(v11169), (((v11174 == 0) ? 0x1 : 0x0) | 0x1))
  t175 = zext<?>(v11188)
  t176 = concat(extract<63:8>(v11191), (v11187 & 0x21))
  t177 = zext<?>(v11243)
  t178 = zext<?>(v11246)
  t179 = (v11261 * v11254)
  t180 = (v11267 + v11263)
  t181 = (v11269 * v2962)
  t182 = -(v11287)
  t183 = (v11303 * v11287)
  t184 = concat(extract<63:8>(v11625), 0x0)
  t185 = concat(extract<63:8>(v11377), 0x1)
  t186 = (v12001 - v12003)
  t187 = (v11994 * v12005)
  t188 = (v12019 - v12003)
  t189 = (v12028 - v12013)
  t190 = (v12036 - v12026)
  t191 = (v12052 + v12044)
  t192 = (v12003 + v12026)
  t193 = (v12062 + v12013)
  t194 = (v12080 + v12078)
  t195 = (v12113 + v9416)
  t196 = zext<?>(v13122)
  t197 = zext<?>(v13199)
  t198 = zext<?>(v13352)
  t199 = zext<?>(v13581)
  t200 = zext<?>(v13620)
  t201 = zext<?>(v13697)
  t202 = zext<?>(v13812)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2805)
  t288 = extract<55:48>(v2805)
  t289 = extract<47:40>(v2805)
  t290 = extract<39:32>(v2805)
  t291 = extract<31:24>(v2805)
  t292 = extract<23:16>(v2805)
  t293 = extract<15:8>(v2805)
  t294 = extract<63:56>(v2818)
  t295 = extract<55:48>(v2818)
  t296 = extract<47:40>(v2818)
  t297 = extract<39:32>(v2818)
  t298 = extract<31:24>(v2818)
  t299 = extract<23:16>(v2818)
  t300 = extract<15:8>(v2818)
  t301 = (v2861 - 0x10)
  t302 = (extract<31:0>(v2852) + zext<?>(v2870))
  t303 = extract<63:56>(v2988)
  t304 = extract<55:48>(v2988)
  t305 = extract<47:40>(v2988)
  t306 = extract<39:32>(v2988)
  t307 = extract<31:24>(v2988)
  t308 = extract<23:16>(v2988)
  t309 = extract<15:8>(v2988)
  t310 = extract<63:56>(v3040)
  t311 = extract<55:48>(v3040)
  t312 = extract<47:40>(v3040)
  t313 = extract<39:32>(v3040)
  t314 = extract<31:24>(v3040)
  t315 = extract<23:16>(v3040)
  t316 = extract<15:8>(v3040)
  t317 = extract<63:56>(v3053)
  t318 = extract<55:48>(v3053)
  t319 = extract<47:40>(v3053)
  t320 = extract<39:32>(v3053)
  t321 = extract<31:24>(v3053)
  t322 = extract<23:16>(v3053)
  t323 = extract<15:8>(v3053)
  t324 = extract<63:56>(v2844)
  t325 = extract<55:48>(v2844)
  t326 = extract<47:40>(v2844)
  t327 = extract<39:32>(v2844)
  t328 = extract<31:24>(v2844)
  t329 = extract<23:16>(v2844)
  t330 = extract<15:8>(v2844)
  t331 = (v3092 - v3088)
  t332 = (extract<31:0>(v3081) + zext<?>(v3101))
  t333 = extract<31:0>(v3646)
  t334 = (v3648 & 0xfffffff)
  t335 = extract<31:0>((0x8 + v3646))
  t336 = (v3659 & 0xfffffff)
  t337 = extract<31:0>(v3674)
  t338 = (v3681 & 0xfffffff)
  t339 = (v3662 - 0x8)
  t340 = extract<31:0>((v3709 + v3674))
  t341 = (v3711 & 0xfffffff)
  t342 = ((((v3703 == 1) ? 0x1 : 0x0) & ((v3744 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3732))
  t343 = zext<?>(v3763)
  t344 = extract<63:56>(v3835)
  t345 = extract<55:48>(v3835)
  t346 = extract<47:40>(v3835)
  t347 = extract<39:32>(v3835)
  t348 = extract<31:24>(v3835)
  t349 = extract<23:16>(v3835)
  t350 = extract<15:8>(v3835)
  t351 = extract<63:56>(v3787)
  t352 = extract<55:48>(v3787)
  t353 = extract<47:40>(v3787)
  t354 = extract<39:32>(v3787)
  t355 = extract<31:24>(v3787)
  t356 = extract<23:16>(v3787)
  t357 = extract<15:8>(v3787)
  t358 = extract<31:0>((0xc + v3672))
  t359 = (v3884 & 0xfffffff)
  t360 = (v3887 - v3651)
  t361 = (extract<31:0>(v3674) + zext<?>(v3897))
  t362 = (v3903 & 0xfffffff)
  t363 = (v3928 - v3684)
  t364 = (extract<7:0>(v3732) + zext<?>(v3938))
  t365 = zext<?>(v3952)
  t366 = extract<63:56>(v4452)
  t367 = extract<55:48>(v4452)
  t368 = extract<47:40>(v4452)
  t369 = extract<39:32>(v4452)
  t370 = extract<31:24>(v4452)
  t371 = extract<23:16>(v4452)
  t372 = extract<15:8>(v4452)
  t373 = extract<63:56>(v4490)
  t374 = extract<55:48>(v4490)
  t375 = extract<47:40>(v4490)
  t376 = extract<39:32>(v4490)
  t377 = extract<31:24>(v4490)
  t378 = extract<23:16>(v4490)
  t379 = extract<15:8>(v4490)
  t380 = extract<31:0>(v7305)
  t381 = (v7309 & 0xfffffff)
  t382 = -(v7314)
  t383 = (extract<31:0>(v7326) + extract<31:0>(v7348))
  t384 = (v7350 & 0xfffffff)
  t385 = -(v7379)
  t386 = ((((((~(v7342) & ~(v7346)) == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) | (((~(v7396) & ~(v7400)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7387))
  t387 = zext<?>(v7435)
  t388 = extract<63:56>(v7517)
  t389 = extract<55:48>(v7517)
  t390 = extract<47:40>(v7517)
  t391 = extract<39:32>(v7517)
  t392 = extract<31:24>(v7517)
  t393 = extract<23:16>(v7517)
  t394 = extract<15:8>(v7517)
  t395 = extract<63:56>(v7676)
  t396 = extract<55:48>(v7676)
  t397 = extract<47:40>(v7676)
  t398 = extract<39:32>(v7676)
  t399 = extract<31:24>(v7676)
  t400 = extract<23:16>(v7676)
  t401 = extract<15:8>(v7676)
  t402 = extract<63:56>(v8293)
  t403 = extract<55:48>(v8293)
  t404 = extract<47:40>(v8293)
  t405 = extract<39:32>(v8293)
  t406 = extract<31:24>(v8293)
  t407 = extract<23:16>(v8293)
  t408 = extract<15:8>(v8293)
  t409 = extract<63:56>(v8322)
  t410 = extract<55:48>(v8322)
  t411 = extract<47:40>(v8322)
  t412 = extract<39:32>(v8322)
  t413 = extract<31:24>(v8322)
  t414 = extract<23:16>(v8322)
  t415 = extract<15:8>(v8322)
  t416 = extract<63:56>(v8763)
  t417 = extract<55:48>(v8763)
  t418 = extract<47:40>(v8763)
  t419 = extract<39:32>(v8763)
  t420 = extract<31:24>(v8763)
  t421 = extract<23:16>(v8763)
  t422 = extract<15:8>(v8763)
  t423 = extract<63:56>(v8859)
  t424 = extract<55:48>(v8859)
  t425 = extract<47:40>(v8859)
  t426 = extract<39:32>(v8859)
  t427 = extract<31:24>(v8859)
  t428 = extract<23:16>(v8859)
  t429 = extract<15:8>(v8859)
  t430 = extract<63:56>(v8950)
  t431 = extract<55:48>(v8950)
  t432 = extract<47:40>(v8950)
  t433 = extract<39:32>(v8950)
  t434 = extract<31:24>(v8950)
  t435 = extract<23:16>(v8950)
  t436 = extract<15:8>(v8950)
  t437 = extract<63:56>(v9416)
  t438 = extract<55:48>(v9416)
  t439 = extract<47:40>(v9416)
  t440 = extract<39:32>(v9416)
  t441 = extract<31:24>(v9416)
  t442 = extract<23:16>(v9416)
  t443 = extract<15:8>(v9416)
  t444 = extract<63:56>(v11133)
  t445 = extract<55:48>(v11133)
  t446 = extract<47:40>(v11133)
  t447 = extract<39:32>(v11133)
  t448 = extract<31:24>(v11133)
  t449 = extract<23:16>(v11133)
  t450 = extract<15:8>(v11133)
  t451 = (((v11174 == 0) ? 0x1 : 0x0) | 0x1)
  t452 = zext<?>(v11187)
  t453 = (v11187 & 0x21)
  t454 = zext<?>(v11242)
  t455 = (0x1 & v11243)
  t456 = extract<63:56>(v11625)
  t457 = extract<55:48>(v11625)
  t458 = extract<47:40>(v11625)
  t459 = extract<39:32>(v11625)
  t460 = extract<31:24>(v11625)
  t461 = extract<23:16>(v11625)
  t462 = extract<15:8>(v11625)
  t463 = extract<63:56>(v11277)
  t464 = extract<55:48>(v11277)
  t465 = extract<47:40>(v11277)
  t466 = extract<39:32>(v11277)
  t467 = extract<31:24>(v11277)
  t468 = extract<23:16>(v11277)
  t469 = extract<15:8>(v11277)
  t470 = extract<63:56>(v11377)
  t471 = extract<55:48>(v11377)
  t472 = extract<47:40>(v11377)
  t473 = extract<39:32>(v11377)
  t474 = extract<31:24>(v11377)
  t475 = extract<23:16>(v11377)
  t476 = extract<15:8>(v11377)
  t477 = extract<63:56>(v12094)
  t478 = extract<55:48>(v12094)
  t479 = extract<47:40>(v12094)
  t480 = extract<39:32>(v12094)
  t481 = extract<31:24>(v12094)
  t482 = extract<23:16>(v12094)
  t483 = extract<15:8>(v12094)
  t484 = extract<63:56>(v12272)
  t485 = extract<55:48>(v12272)
  t486 = extract<47:40>(v12272)
  t487 = extract<39:32>(v12272)
  t488 = extract<31:24>(v12272)
  t489 = extract<23:16>(v12272)
  t490 = extract<15:8>(v12272)
  t491 = extract<63:56>(v12278)
  t492 = extract<55:48>(v12278)
  t493 = extract<47:40>(v12278)
  t494 = extract<39:32>(v12278)
  t495 = extract<31:24>(v12278)
  t496 = extract<23:16>(v12278)
  t497 = extract<15:8>(v12278)
  t498 = extract<63:56>(v12286)
  t499 = extract<55:48>(v12286)
  t500 = extract<47:40>(v12286)
  t501 = extract<39:32>(v12286)
  t502 = extract<31:24>(v12286)
  t503 = extract<23:16>(v12286)
  t504 = extract<15:8>(v12286)
  t505 = extract<63:56>(v12316)
  t506 = extract<55:48>(v12316)
  t507 = extract<47:40>(v12316)
  t508 = extract<39:32>(v12316)
  t509 = extract<31:24>(v12316)
  t510 = extract<23:16>(v12316)
  t511 = extract<15:8>(v12316)
  t512 = extract<63:56>(v12296)
  t513 = extract<55:48>(v12296)
  t514 = extract<47:40>(v12296)
  t515 = extract<39:32>(v12296)
  t516 = extract<31:24>(v12296)
  t517 = extract<23:16>(v12296)
  t518 = extract<15:8>(v12296)
  t519 = extract<63:56>(v12300)
  t520 = extract<55:48>(v12300)
  t521 = extract<47:40>(v12300)
  t522 = extract<39:32>(v12300)
  t523 = extract<31:24>(v12300)
  t524 = extract<23:16>(v12300)
  t525 = extract<15:8>(v12300)
  t526 = extract<63:56>(v12302)
  t527 = extract<55:48>(v12302)
  t528 = extract<47:40>(v12302)
  t529 = extract<39:32>(v12302)
  t530 = extract<31:24>(v12302)
  t531 = extract<23:16>(v12302)
  t532 = extract<15:8>(v12302)
  t533 = extract<63:56>(v12308)
  t534 = extract<55:48>(v12308)
  t535 = extract<47:40>(v12308)
  t536 = extract<39:32>(v12308)
  t537 = extract<31:24>(v12308)
  t538 = extract<23:16>(v12308)
  t539 = extract<15:8>(v12308)
  t540 = extract<63:56>(v12688)
  t541 = extract<55:48>(v12688)
  t542 = extract<47:40>(v12688)
  t543 = extract<39:32>(v12688)
  t544 = extract<31:24>(v12688)
  t545 = extract<23:16>(v12688)
  t546 = extract<15:8>(v12688)
  t547 = concat(v12409, v12410, v12411, v12412, v12413, v12414, v12415, v12416, v12390, v12391, v12392, v12393, v12394, v12395, v12396, v12397)
  t548 = concat(v12450, v12451, v12452, v12453, v12454, v12455, v12456, v12457, v12439, v12440, v12441, v12442, v12443, v12444, v12445, v12446)
  t549 = concat(v12556, v12557, v12558, v12559, v12560, v12561, v12562, v12563, v12518, v12519, v12520, v12521, v12522, v12523, v12524, v12525)
  t550 = concat(v12746, v12747, v12748, v12749, v12750, v12751, v12752, v12753, v12735, v12736, v12737, v12738, v12739, v12740, v12741, v12742)
  t551 = concat(v12768, v12769, v12770, v12771, v12772, v12773, v12774, v12775, v12757, v12758, v12759, v12760, v12761, v12762, v12763, v12764)
  t552 = concat(v12809, v12810, v12811, v12812, v12813, v12814, v12815, v12816, v12790, v12791, v12792, v12793, v12794, v12795, v12796, v12797)
  t553 = concat(v12869, v12870, v12871, v12872, v12873, v12874, v12875, v12876, v12850, v12851, v12852, v12853, v12854, v12855, v12856, v12857)
  t554 = extract<63:56>(v14034)
  t555 = extract<55:48>(v14034)
  t556 = extract<47:40>(v14034)
  t557 = extract<39:32>(v14034)
  t558 = extract<31:24>(v14034)
  t559 = extract<23:16>(v14034)
  t560 = extract<15:8>(v14034)
  t561 = extract<63:56>(v14024)
  t562 = extract<55:48>(v14024)
  t563 = extract<47:40>(v14024)
  t564 = extract<39:32>(v14024)
  t565 = extract<31:24>(v14024)
  t566 = extract<23:16>(v14024)
  t567 = extract<15:8>(v14024)
  t568 = extract<63:56>(v14032)
  t569 = extract<55:48>(v14032)
  t570 = extract<47:40>(v14032)
  t571 = extract<39:32>(v14032)
  t572 = extract<31:24>(v14032)
  t573 = extract<23:16>(v14032)
  t574 = extract<15:8>(v14032)
  t575 = extract<63:56>(v14026)
  t576 = extract<55:48>(v14026)
  t577 = extract<47:40>(v14026)
  t578 = extract<39:32>(v14026)
  t579 = extract<31:24>(v14026)
  t580 = extract<23:16>(v14026)
  t581 = extract<15:8>(v14026)
  t582 = extract<63:56>(v14036)
  t583 = extract<55:48>(v14036)
  t584 = extract<47:40>(v14036)
  t585 = extract<39:32>(v14036)
  t586 = extract<31:24>(v14036)
  t587 = extract<23:16>(v14036)
  t588 = extract<15:8>(v14036)
  t589 = extract<63:56>(v14038)
  t590 = extract<55:48>(v14038)
  t591 = extract<47:40>(v14038)
  t592 = extract<39:32>(v14038)
  t593 = extract<31:24>(v14038)
  t594 = extract<23:16>(v14038)
  t595 = extract<15:8>(v14038)
  t596 = extract<63:56>(v14349)
  t597 = extract<55:48>(v14349)
  t598 = extract<47:40>(v14349)
  t599 = extract<39:32>(v14349)
  t600 = extract<31:24>(v14349)
  t601 = extract<23:16>(v14349)
  t602 = extract<15:8>(v14349)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141899258: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142952016: mov rbp, rsp
    rbp = v2770;

    // 0x142952020: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14295202b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142952037: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14295204c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142952051: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142952059: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142952061: lea rcx, [rax + 0x10]
    rcx = t1;

    // 0x142952065: shr rax, 0x2a
    rax = t2;

    // 0x142952073: and rcx, rdi
    rcx = t3;

    // 0x14295207a: adc eax, 0
    rax = t4;

    // 0x14295207d: shl rax, 0x2a
    rax = t5;

    // 0x142952081: or rax, rcx
    rax = t6;

    // 0x1429520b2: mov rcx, r8
    rcx = v2944;

    // 0x1429520b5: mov r10, r8
    r10 = v2944;

    // 0x1429520b8: sub rcx, rax
    rcx = t7;

    // 0x1429520bf: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1429520ce: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1429520dd: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1429520ec: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142952119: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142952128: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142952142: mov rax, rsi
    rax = v2844;

    // 0x142952145: shr rax, 0x2a
    rax = t8;

    // 0x14295214e: lea rdx, [rsi + rcx]
    rdx = t9;

    // 0x142952152: and rdx, rdi
    rdx = t10;

    // 0x142952158: adc eax, 0
    rax = t11;

    // 0x142952165: mov rdi, r15
    rdi = v3066;

    // 0x142952168: xor rdi, rsi
    rdi = v3116;

    // 0x14295216f: mov rcx, rdi
    rcx = v3127;

    // 0x142952176: mov r11, rdi
    r11 = v3127;

    // 0x142952180: shl rax, 0x2a
    rax = t12;

    // 0x142952184: or rax, rdx
    rax = t13;

    // 0x142952198: mov rdi, r15
    rdi = v3066;

    // 0x14295219b: xor rdi, rsi
    rdi = v3181;

    // 0x1429521a2: mov rcx, rdi
    rcx = v3192;

    // 0x1429521a9: mov rdx, rdi
    rdx = v3192;

    // 0x1429521c7: mov rdi, r15
    rdi = v3066;

    // 0x1429521ca: xor rdi, rsi
    rdi = v3239;

    // 0x1429521d1: mov rcx, rdi
    rcx = v3250;

    // 0x1429521d8: mov r8, rdi
    r8 = v3250;

    // 0x14295220a: mov rdi, r10
    rdi = v2948;

    // 0x14295220d: sub rdi, rax
    rdi = t14;

    // 0x14295221b: sub rdx, r15
    rdx = v3340;

    // 0x142952220: or r9, rcx
    r9 = v3281;

    // 0x142952231: mov r9, r15
    r9 = v3066;

    // 0x142952234: xor r9, r8
    r9 = v3366;

    // 0x14295223b: mov rcx, r9
    rcx = v3377;

    // 0x142952242: mov r10, r9
    r10 = v3377;

    // 0x14295227f: imul rdx, rax
    rdx = v3342;

    // 0x14295228a: mov rax, rsi
    rax = v3473;

    // 0x142952294: sub rax, r15
    rax = v3475;

    // 0x14295229a: add rdx, r15
    rdx = v3469;

    // 0x1429522bd: mov r11, r14
    r11 = v2848;

    // 0x1429522c6: mov rcx, rsi
    rcx = v3473;

    // 0x1429522c9: mov r14, rsi
    r14 = v3473;

    // 0x1429522e0: add rdx, rax
    rdx = v3551;

    // 0x14295231e: mov rax, qword ptr [rbp - 0x108]
    rax = v3053;

    // 0x142952325: mov esi, eax
    rsi = t15;

    // 0x142952327: and esi, edi
    rsi = t16;

    // 0x142952329: lea r10d, [rax + 8]
    r10 = t17;

    // 0x14295232d: and r10d, edi
    r10 = t18;

    // 0x142952330: mov rcx, rax
    rcx = v3646;

    // 0x142952333: mov r9, rax
    r9 = v3646;

    // 0x142952336: shr rcx, 0x1c
    rcx = t19;

    // 0x14295233a: mov edx, ecx
    rdx = t20;

    // 0x14295233c: and edx, edi
    rdx = t21;

    // 0x14295234a: setb al
    rax = t22;

    // 0x14295234d: lea r8d, [rax + rcx]
    r8 = t23;

    // 0x142952351: mov rdi, r8
    rdi = v3712;

    // 0x142952354: shl rdi, 0x1c
    rdi = t24;

    // 0x142952358: or r10, rdi
    r10 = t25;

    // 0x14295235b: mov rdi, r9
    rdi = v3672;

    // 0x14295235e: shr rdi, 0x38
    rdi = t26;

    // 0x142952369: sete bl
    rbx = t27;

    // 0x14295236c: and al, bl
    rax = t28;

    // 0x14295236e: add al, dil
    rax = t29;

    // 0x142952371: movzx eax, al
    rax = t30;

    // 0x142952374: shl rax, 0x38
    rax = t31;

    // 0x142952382: mov rbx, r10
    rbx = v3723;

    // 0x142952385: and rbx, r8
    rbx = t32;

    // 0x142952388: mov r10, r8
    r10 = v3774;

    // 0x14295238b: or rbx, rax
    rbx = t33;

    // 0x1429523af: mov r8, r14
    r8 = v3561;

    // 0x1429523b2: sub r8, rbx
    r8 = t34;

    // 0x1429523c6: imul r8, rax
    r8 = v3835;

    // 0x1429523ca: mov r11, rax
    r11 = v3865;

    // 0x1429523d1: lea eax, [r9 + 0xc]
    rax = t35;

    // 0x1429523d5: and eax, r15d
    rax = t36;

    // 0x1429523da: adc ecx, 0
    rcx = t37;

    // 0x1429523dd: mov esi, ecx
    rsi = t37;

    // 0x1429523df: shl rcx, 0x1c
    rcx = t38;

    // 0x1429523e3: or rax, rcx
    rax = t39;

    // 0x1429523e6: and esi, r15d
    rsi = t40;

    // 0x1429523eb: adc dil, 0
    rdi = t41;

    // 0x1429523ef: movzx ecx, dil
    rcx = t42;

    // 0x1429523f3: shl rcx, 0x38
    rcx = t43;

    // 0x1429523f7: and rax, r10
    rax = t44;

    // 0x1429523fa: or rax, rcx
    rax = t45;

    // 0x14295240b: mov rdx, r10
    rdx = v3977;

    // 0x14295240e: xor rdx, rdi
    rdx = v3979;

    // 0x142952415: mov rcx, rdx
    rcx = v3990;

    // 0x14295241c: mov rsi, rdx
    rsi = v3990;

    // 0x142952433: mov r9, r10
    r9 = v3977;

    // 0x142952436: xor r9, r8
    r9 = v4026;

    // 0x14295243d: mov rcx, r9
    rcx = v4037;

    // 0x142952444: mov rdx, r9
    rdx = v4037;

    // 0x142952466: mov r8, r10
    r8 = v3977;

    // 0x142952469: xor r8, rdi
    r8 = v4088;

    // 0x142952470: mov rcx, r8
    rcx = v4099;

    // 0x142952477: mov r9, r8
    r9 = v4099;

    // 0x1429524a8: mov r9, rsi
    r9 = v4164;

    // 0x1429524bc: mov rdi, r10
    rdi = v3977;

    // 0x1429524bf: xor rdi, rsi
    rdi = v4184;

    // 0x1429524c6: mov rcx, rdi
    rcx = v4195;

    // 0x1429524cd: mov r8, rdi
    r8 = v4195;

    // 0x1429524e8: sub rcx, rax
    rcx = t46;

    // 0x14295256a: mov rdx, r14
    rdx = v3561;

    // 0x14295256d: sub rdx, rax
    rdx = t47;

    // 0x142952570: add rax, rcx
    rax = v3970;

    // 0x142952577: sub rdx, rcx
    rdx = v4444;

    // 0x142952580: imul rdx, r11
    rdx = v4471;

    // 0x14295260a: mov rcx, rsi
    rcx = v4730;

    // 0x14295261a: mov r14, rcx
    r14 = v4737;

    // 0x142952620: mov r11, rsi
    r11 = v4739;

    // 0x14295265a: mov r15, r11
    r15 = v4759;

    // 0x142952879: mov r13, qword ptr [rbp - 0x140]
    r13 = v5398;

    // 0x14295289b: mov r12, qword ptr [rbp - 0x138]
    r12 = v5481;

    // 0x142952930: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5379;

    // 0x142952c5f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2818;

    // 0x142952c63: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3977;

    // 0x142952c6a: lea eax, [rcx + r11]
    rax = t48;

    // 0x142952c73: and eax, edx
    rax = t49;

    // 0x142952c75: mov rsi, rcx
    rsi = v7305;

    // 0x142952c78: mov r9, rcx
    r9 = v7305;

    // 0x142952c7b: shr rsi, 0x1c
    rsi = t50;

    // 0x142952c84: seta cl
    rcx = t51;

    // 0x142952c87: add esi, ecx
    rsi = t52;

    // 0x142952c89: mov r8, qword ptr [rbp - 0x68]
    r8 = v4356;

    // 0x142952c8d: lea edi, [rsi + r8]
    rdi = t52;

    // 0x142952c91: mov ebx, edi
    rbx = t52;

    // 0x142952c93: shl rdi, 0x1c
    rdi = t53;

    // 0x142952c97: or rax, rdi
    rax = t54;

    // 0x142952c9a: and ebx, edx
    rbx = t55;

    // 0x142952c9c: shr r9, 0x38
    r9 = t56;

    // 0x142952ca3: seta bl
    rbx = t57;

    // 0x142952cac: sete sil
    rsi = t58;

    // 0x142952cb0: and cl, sil
    rcx = t59;

    // 0x142952cb3: or cl, bl
    rcx = t60;

    // 0x142952cb5: add cl, r9b
    rcx = t61;

    // 0x142952cb8: movzx ecx, cl
    rcx = t62;

    // 0x142952cbb: shl rcx, 0x38
    rcx = t63;

    // 0x142952cc9: and rax, rsi
    rax = t64;

    // 0x142952ccc: or rax, rcx
    rax = t65;

    // 0x142952ccf: mov r9, r11
    r9 = v7307;

    // 0x142952ce8: sub rdi, rax
    rdi = t66;

    // 0x142952cf7: sub rdx, rax
    rdx = t67;

    // 0x142952cfa: sub rdx, rdi
    rdx = v7501;

    // 0x142952cfd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7509;

    // 0x142952d06: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3001;

    // 0x142952d53: mov r8, qword ptr [rbp - 0x48]
    r8 = v4490;

    // 0x142952d57: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4452;

    // 0x142952d62: add rax, rdi
    rax = v7455;

    // 0x142952d75: mov rdx, r10
    rdx = v7669;

    // 0x142952de8: seta al
    rax = t68;

    // 0x142952e31: mov rax, qword ptr [rbp - 0x38]
    rax = v7517;

    // 0x142952e35: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7676;

    // 0x142952e45: mov r8, qword ptr [rbp - 0x40]
    r8 = v4452;

    // 0x142952e49: mov r9, qword ptr [rbp - 0x48]
    r9 = v4490;

    // 0x142952eb4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3787;

    // 0x142952ec2: sub rax, rcx
    rax = t69;

    // 0x142952ec5: mov r13, qword ptr [rbp - 0x58]
    r13 = v4420;

    // 0x142952ecd: add rcx, rax
    rcx = v8275;

    // 0x142952ed7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3835;

    // 0x142952ede: sub rdx, rax
    rdx = v8312;

    // 0x142952ee1: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8314;

    // 0x142952f2f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3066;

    // 0x142952f36: xor rdx, rax
    rdx = v8456;

    // 0x142952f3d: mov rcx, rdx
    rcx = v8467;

    // 0x142952f44: mov rsi, rdx
    rsi = v8467;

    // 0x142952f63: imul rax, qword ptr [rbp - 0x110]
    rax = t70;

    // 0x142952f75: mov r8, rax
    r8 = v8516;

    // 0x142952f78: xor r8, rdx
    r8 = t71;

    // 0x142952f7b: imul r8, rdx
    r8 = t72;

    // 0x142952f7f: mov rcx, r8
    rcx = v8531;

    // 0x142952f82: shr rcx, 0x3c
    rcx = t73;

    // 0x142952f86: mov rdi, r8
    rdi = v8531;

    // 0x142952f89: shr rdi, 0x20
    rdi = t74;

    // 0x142952f8d: shr rdi, cl
    rdi = t75;

    // 0x142952f9d: xor rdi, r8
    rdi = t76;

    // 0x142952fa0: imul rdi, rdx
    rdi = t77;

    // 0x142952fae: mov rdx, rax
    rdx = v8516;

    // 0x142952fb1: xor rdx, rsi
    rdx = t78;

    // 0x142952fb4: imul rdx, rsi
    rdx = t79;

    // 0x142952fb8: mov rcx, rdx
    rcx = v8592;

    // 0x142952fbb: shr rcx, 0x3c
    rcx = t80;

    // 0x142952fbf: mov r8, rdx
    r8 = v8592;

    // 0x142952fc2: shr r8, 0x20
    r8 = t81;

    // 0x142952fc6: shr r8, cl
    r8 = t82;

    // 0x142952fc9: xor r8, rdx
    r8 = t83;

    // 0x142952fcc: imul r8, rsi
    r8 = t84;

    // 0x142952fd0: xor r8, rdi
    r8 = t85;

    // 0x142952fdd: mov r9, rax
    r9 = v8516;

    // 0x142952fe0: xor r9, rdx
    r9 = t86;

    // 0x142952fe3: imul r9, rdx
    r9 = t87;

    // 0x142952fe7: mov rcx, r9
    rcx = v8650;

    // 0x142952fea: shr rcx, 0x3c
    rcx = t88;

    // 0x142952fee: mov r14, r9
    r14 = v8650;

    // 0x142952ff1: shr r14, 0x20
    r14 = t89;

    // 0x142952ff5: shr r14, cl
    r14 = t90;

    // 0x142953002: xor rcx, r8
    rcx = t91;

    // 0x142953005: xor r14, r9
    r14 = t92;

    // 0x142953008: imul r14, rdx
    r14 = t93;

    // 0x14295300c: xor r14, rdi
    r14 = t94;

    // 0x142953019: xor rdx, r14
    rdx = t95;

    // 0x14295301c: mov r9, rdx
    r9 = v8708;

    // 0x142953027: mov r12, qword ptr [rbp - 0x88]
    r12 = v2942;

    // 0x142953031: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3542;

    // 0x142953045: mov r14, rbx
    r14 = v8734;

    // 0x142953048: sub r14, r10
    r14 = v8736;

    // 0x142953056: or r9, rcx
    r9 = t96;

    // 0x14295305d: sete r15b
    r15 = t97;

    // 0x14295306b: mov r8, rax
    r8 = v8516;

    // 0x14295306e: xor r8, rdx
    r8 = t98;

    // 0x142953071: imul r8, rdx
    r8 = t99;

    // 0x142953075: mov rcx, r8
    rcx = v8794;

    // 0x142953078: shr rcx, 0x3c
    rcx = t100;

    // 0x14295307c: mov r9, r8
    r9 = v8794;

    // 0x14295307f: shr r9, 0x20
    r9 = t101;

    // 0x142953083: shr r9, cl
    r9 = t102;

    // 0x142953086: xor r9, r8
    r9 = t103;

    // 0x142953089: imul r9, rdx
    r9 = t104;

    // 0x142953090: mov r8, r12
    r8 = v8721;

    // 0x142953093: xor r9, rdi
    r9 = t105;

    // 0x1429530a2: xor rdx, r9
    rdx = t106;

    // 0x1429530a9: sete cl
    rcx = t107;

    // 0x1429530ac: mov r12, rcx
    r12 = v8877;

    // 0x1429530b9: xor rax, rdx
    rax = t108;

    // 0x1429530bc: imul rax, rdx
    rax = t109;

    // 0x1429530c0: mov rcx, rax
    rcx = v8890;

    // 0x1429530c3: shr rcx, 0x3c
    rcx = t110;

    // 0x1429530c7: mov r9, rax
    r9 = v8890;

    // 0x1429530ca: shr r9, 0x20
    r9 = t111;

    // 0x1429530ce: shr r9, cl
    r9 = t112;

    // 0x1429530dc: xor r9, rax
    r9 = t113;

    // 0x1429530df: imul r9, rdx
    r9 = t114;

    // 0x1429530e3: xor r9, rdi
    r9 = t115;

    // 0x1429530ea: add r14, r10
    r14 = v8717;

    // 0x1429530ed: mov rcx, r9
    rcx = v8950;

    // 0x1429530f0: sub rcx, r14
    rcx = v8976;

    // 0x1429530fd: add rax, rcx
    rax = t116;

    // 0x142953100: mov rdi, r13
    rdi = v8287;

    // 0x14295310a: add rax, r14
    rax = v8968;

    // 0x14295310d: mov r12, qword ptr [rbp - 0x90]
    r12 = v2805;

    // 0x142953114: mov rdx, r12
    rdx = v9017;

    // 0x142953117: xor rdx, rsi
    rdx = t117;

    // 0x14295311a: imul rdx, rsi
    rdx = t118;

    // 0x14295311e: mov rcx, rdx
    rcx = v9028;

    // 0x142953121: shr rcx, 0x3c
    rcx = t119;

    // 0x142953125: mov r10, rdx
    r10 = v9028;

    // 0x142953128: shr r10, 0x20
    r10 = t120;

    // 0x14295312c: shr r10, cl
    r10 = t121;

    // 0x14295312f: mov r14, rbx
    r14 = v8734;

    // 0x142953132: sub r14, rax
    r14 = v9057;

    // 0x142953139: mov rbx, rdi
    rbx = v8998;

    // 0x14295314a: sub r13, rax
    r13 = v9084;

    // 0x14295314d: sub r13, r14
    r13 = v9086;

    // 0x142953150: xor r10, rdx
    r10 = t122;

    // 0x142953153: imul r10, rsi
    r10 = t123;

    // 0x142953161: mov rdi, r12
    rdi = v9017;

    // 0x142953164: xor rdi, rdx
    rdi = t124;

    // 0x142953167: imul rdi, rdx
    rdi = t125;

    // 0x14295316b: mov rcx, rdi
    rcx = v9124;

    // 0x14295316e: shr rcx, 0x3c
    rcx = t126;

    // 0x142953172: mov rsi, rdi
    rsi = v9124;

    // 0x142953175: shr rsi, 0x20
    rsi = t127;

    // 0x142953179: shr rsi, cl
    rsi = t128;

    // 0x14295317c: xor rsi, rdi
    rsi = t129;

    // 0x14295317f: imul rsi, rdx
    rsi = t130;

    // 0x142953183: xor r10, rsi
    r10 = t131;

    // 0x142953190: xor rdi, r10
    rdi = t132;

    // 0x14295319d: mov r9, r12
    r9 = v9017;

    // 0x1429531a0: xor r9, rdx
    r9 = t133;

    // 0x1429531a3: imul r9, rdx
    r9 = t134;

    // 0x1429531a7: mov rcx, r9
    rcx = v9191;

    // 0x1429531aa: shr rcx, 0x3c
    rcx = t135;

    // 0x1429531ae: mov r10, r9
    r10 = v9191;

    // 0x1429531b1: shr r10, 0x20
    r10 = t136;

    // 0x1429531b5: shr r10, cl
    r10 = t137;

    // 0x1429531b8: xor r10, r9
    r10 = t138;

    // 0x1429531bb: imul r10, rdx
    r10 = t139;

    // 0x1429531bf: xor r10, rsi
    r10 = t140;

    // 0x1429531cc: mov r9, r12
    r9 = v9017;

    // 0x1429531cf: xor r9, rdx
    r9 = t141;

    // 0x1429531d2: imul r9, rdx
    r9 = t142;

    // 0x1429531d6: mov rcx, r9
    rcx = v9249;

    // 0x1429531d9: shr rcx, 0x3c
    rcx = t143;

    // 0x1429531dd: mov r15, r9
    r15 = v9249;

    // 0x1429531e0: shr r15, 0x20
    r15 = t144;

    // 0x1429531e4: shr r15, cl
    r15 = t145;

    // 0x1429531f1: xor rcx, r10
    rcx = t146;

    // 0x1429531f4: or rcx, rdi
    rcx = t147;

    // 0x1429531f7: xor r15, r9
    r15 = t148;

    // 0x1429531fa: imul r15, rdx
    r15 = t149;

    // 0x1429531fe: xor r15, rsi
    r15 = t150;

    // 0x14295320b: xor rdx, r15
    rdx = t151;

    // 0x14295320e: mov r8, r11
    r8 = v8725;

    // 0x142953214: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3811;

    // 0x142953226: mov r10, rdi
    r10 = v9334;

    // 0x14295322b: or rdx, rcx
    rdx = t152;

    // 0x14295322e: sete dil
    rdi = t153;

    // 0x14295323f: mov rdi, r12
    rdi = v9017;

    // 0x142953242: xor rdi, rdx
    rdi = t154;

    // 0x142953245: imul rdi, rdx
    rdi = t155;

    // 0x142953249: mov rcx, rdi
    rcx = v9376;

    // 0x14295324c: shr rcx, 0x3c
    rcx = t156;

    // 0x142953250: mov r11, rdi
    r11 = v9376;

    // 0x142953253: shr r11, 0x20
    r11 = t157;

    // 0x142953257: shr r11, cl
    r11 = t158;

    // 0x14295325a: xor r11, rdi
    r11 = t159;

    // 0x14295325d: imul r11, rdx
    r11 = t160;

    // 0x142953261: xor r11, rsi
    r11 = t161;

    // 0x14295326b: mov rcx, r11
    rcx = v9416;

    // 0x14295326e: sub rcx, rax
    rcx = v9434;

    // 0x142953271: sub rcx, r14
    rcx = v9436;

    // 0x142953274: sub rcx, r13
    rcx = v9444;

    // 0x142953281: add rdx, rcx
    rdx = t162;

    // 0x142953284: add rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x14295328b: add rax, r14
    rax = v9470;

    // 0x14295328e: add rax, r13
    rax = v9478;

    // 0x1429532a9: add rcx, rdx
    rcx = v9496;

    // 0x1429532b0: mov rax, qword ptr [rbp - 0x50]
    rax = v4297;

    // 0x1429532b7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4356;

    // 0x1429532be: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7552;

    // 0x1429532c2: mov rax, qword ptr [rbp - 0x70]
    rax = v7570;

    // 0x142953300: add rcx, rsi
    rcx = v9613;

    // 0x14295330d: imul rdx, r12
    rdx = t163;

    // 0x142953311: add rdx, rsi
    rdx = t164;

    // 0x142953314: add rsi, r12
    rsi = t165;

    // 0x14295331c: sub rdx, rcx
    rdx = v9635;

    // 0x14295331f: sub rsi, rcx
    rsi = v9643;

    // 0x142953322: add rcx, rax
    rcx = v9559;

    // 0x142953325: mov rax, rbx
    rax = v9071;

    // 0x142953328: or rax, qword ptr [rbp - 0x48]
    rax = v8921;

    // 0x142953334: sub rsi, rdx
    rsi = v9663;

    // 0x142953337: add rcx, rdx
    rcx = v9671;

    // 0x142953347: mov r8, rax
    r8 = v9721;

    // 0x14295334a: or r10, r9
    r10 = v9358;

    // 0x14295335b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3001;

    // 0x142953362: mov rdi, rbx
    rdi = v9751;

    // 0x142953365: xor rdi, rdx
    rdi = v9749;

    // 0x14295336c: mov rcx, rdi
    rcx = v9762;

    // 0x142953373: mov rax, rdi
    rax = v9762;

    // 0x142953381: add r8, rsi
    r8 = v9729;

    // 0x142953399: mov rdi, rbx
    rdi = v9751;

    // 0x14295339c: xor rdi, rdx
    rdi = v9825;

    // 0x1429533a3: mov rcx, rdi
    rcx = v9836;

    // 0x1429533aa: mov rsi, rdi
    rsi = v9836;

    // 0x1429533c8: mov rdi, rbx
    rdi = v9751;

    // 0x1429533cb: xor rdi, rdx
    rdi = v9883;

    // 0x1429533d2: mov rcx, rdi
    rcx = v9894;

    // 0x1429533d9: mov r11, rdi
    r11 = v9894;

    // 0x142953407: or rsi, rcx
    rsi = v9925;

    // 0x142953414: mov rdi, rbx
    rdi = v9751;

    // 0x142953417: xor rdi, rdx
    rdi = v9966;

    // 0x14295341e: mov rcx, rdi
    rcx = v9977;

    // 0x142953425: mov r11, rdi
    r11 = v9977;

    // 0x142953449: or rax, rsi
    rax = v9959;

    // 0x14295345a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3066;

    // 0x142953461: mov rdx, rdi
    rdx = v10051;

    // 0x142953464: xor rdx, rax
    rdx = v10049;

    // 0x14295346b: mov rcx, rdx
    rcx = v10062;

    // 0x142953472: mov rsi, rdx
    rsi = v10062;

    // 0x142953489: xor rdi, rdx
    rdi = v10098;

    // 0x142953490: mov rcx, rdi
    rcx = v10107;

    // 0x142953497: mov r14, rdi
    r14 = v10107;

    // 0x1429534d0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2831;

    // 0x1429534d7: mov r14, r10
    r14 = v10179;

    // 0x1429534dd: or r11, r14
    r11 = v10183;

    // 0x1429534e0: mov rdx, rbx
    rdx = v9751;

    // 0x1429534e3: mov rsi, rbx
    rsi = v9751;

    // 0x1429534f6: mov rcx, r9
    rcx = v10169;

    // 0x1429534f9: sub rcx, rbx
    rcx = v10218;

    // 0x142953500: mov rax, r9
    rax = v10169;

    // 0x14295351d: or rax, rcx
    rax = v10268;

    // 0x14295352a: mov rdx, rax
    rdx = v10298;

    // 0x14295352d: xor rdx, r8
    rdx = v10305;

    // 0x142953534: mov rcx, rdx
    rcx = v10316;

    // 0x14295353b: mov rsi, rdx
    rsi = v10316;

    // 0x14295354f: mov r12, rax
    r12 = v10298;

    // 0x142953552: xor r12, rdi
    r12 = v10345;

    // 0x142953559: mov rcx, r12
    rcx = v10356;

    // 0x142953560: mov r15, r12
    r15 = v10356;

    // 0x142953592: mov r8, rax
    r8 = v10298;

    // 0x142953595: xor r8, rdx
    r8 = v10423;

    // 0x14295359c: mov rcx, r8
    rcx = v10434;

    // 0x1429535a3: mov r15, r8
    r15 = v10434;

    // 0x1429535aa: shr r15, cl
    r15 = v10449;

    // 0x1429535c4: or rdx, rdi
    rdx = v10416;

    // 0x1429535d1: xor rax, rdi
    rax = v10497;

    // 0x1429535d8: mov rcx, rax
    rcx = v10506;

    // 0x1429535df: mov r8, rax
    r8 = v10506;

    // 0x142953602: or rax, rdx
    rax = v10490;

    // 0x14295360b: add r14, rcx
    r14 = v10576;

    // 0x14295360e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3451;

    // 0x14295361c: lea rax, [r14 + r11]
    rax = v10190;

    // 0x142953620: sub r10, r14
    r10 = v10600;

    // 0x142953623: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9681;

    // 0x142953627: mov r11, qword ptr [rbp - 0x20]
    r11 = v8746;

    // 0x14295362b: or rdx, r11
    rdx = v10620;

    // 0x142953635: mov r12, qword ptr [rbp - 0x40]
    r12 = v9731;

    // 0x142953639: or rdx, r12
    rdx = v10640;

    // 0x142953640: mov r14, rdx
    r14 = v10642;

    // 0x142953643: add r10, rax
    r10 = v10608;

    // 0x14295364d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3434;

    // 0x142953654: mov rax, rdx
    rax = v10674;

    // 0x14295365d: mov r10, qword ptr [rbp - 0x178]
    r10 = v3527;

    // 0x142953664: mov rcx, r10
    rcx = v10693;

    // 0x142953667: sub rcx, rdx
    rcx = v10695;

    // 0x14295367c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8322;

    // 0x142953683: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8293;

    // 0x14295369f: or r10, rcx
    r10 = v10705;

    // 0x1429536ac: mov rdx, r10
    rdx = v10786;

    // 0x1429536af: xor rdx, rax
    rdx = v10793;

    // 0x1429536b6: mov rcx, rdx
    rcx = v10804;

    // 0x1429536bd: mov r15, rdx
    r15 = v10804;

    // 0x1429536d4: mov rdi, r10
    rdi = v10786;

    // 0x1429536d7: xor rdi, rsi
    rdi = v10840;

    // 0x1429536de: mov rcx, rdi
    rcx = v10851;

    // 0x1429536e5: mov rdx, rdi
    rdx = v10851;

    // 0x142953707: mov rsi, r10
    rsi = v10786;

    // 0x14295370a: xor rsi, rax
    rsi = v10902;

    // 0x142953711: mov rcx, rsi
    rcx = v10913;

    // 0x142953718: mov rdi, rsi
    rdi = v10913;

    // 0x142953746: or rax, rcx
    rax = v10944;

    // 0x142953753: xor r10, rsi
    r10 = v10985;

    // 0x14295375a: mov rcx, r10
    rcx = v10994;

    // 0x142953761: mov rdi, r10
    rdi = v10994;

    // 0x142953784: or rcx, rax
    rcx = v10978;

    // 0x14295378a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2844;

    // 0x142953798: and rax, r13
    rax = t166;

    // 0x14295379b: or rdx, rax
    rdx = t167;

    // 0x14295379e: sub r9, rdx
    r9 = t168;

    // 0x1429537a1: imul r9, r8
    r9 = v11084;

    // 0x1429537a5: sub r13, rdx
    r13 = t169;

    // 0x1429537a8: lea rax, [r9 + rdx]
    rax = t170;

    // 0x1429537ac: mov rcx, r13
    rcx = v11096;

    // 0x1429537af: sub rcx, r9
    rcx = t171;

    // 0x1429537b2: mov r9, r14
    r9 = v10653;

    // 0x1429537bd: add rcx, rax
    rcx = v11104;

    // 0x1429537c7: mov rax, qword ptr [rbp - 0xb8]
    rax = v3542;

    // 0x1429537d7: mov rax, qword ptr [rbp - 0x30]
    rax = v8859;

    // 0x1429537db: or rax, qword ptr [rbp - 0x38]
    rax = t172;

    // 0x1429537df: setne al
    rax = t173;

    // 0x1429537e2: or al, dl
    rax = t174;

    // 0x1429537e6: movzx r14d, al
    r14 = t175;

    // 0x1429537ea: mov edx, r14d
    rdx = t175;

    // 0x1429537ed: and dl, cl
    rdx = t176;

    // 0x14295380c: movzx edx, dl
    rdx = t177;

    // 0x14295380f: and ecx, edx
    rcx = t178;

    // 0x142953811: or rcx, r12
    rcx = v11247;

    // 0x14295381e: imul rdx, rcx
    rdx = t179;

    // 0x14295382c: add rbx, rdx
    rbx = t180;

    // 0x14295382f: imul rbx, qword ptr [rbp - 0x180]
    rbx = t181;

    // 0x142953849: mov r8, qword ptr [rbp - 0x110]
    r8 = v2988;

    // 0x142953850: sub rdx, r8
    rdx = t182;

    // 0x142953853: mov rsi, rdx
    rsi = v11289;

    // 0x142953864: imul rdi, r8
    rdi = t183;

    // 0x142953868: sub rdi, rsi
    rdi = v11305;

    // 0x142953870: add rdi, rsi
    rdi = v11299;

    // 0x142953873: add r8, rdi
    r8 = v11287;

    // 0x142953876: sub rdx, rdi
    rdx = v11289;

    // 0x14295387e: add r8, rdx
    r8 = v11329;

    // 0x142953881: add rdx, rdi
    rdx = v11321;

    // 0x14295388b: add rdx, r8
    rdx = v11349;

    // 0x14295388e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3001;

    // 0x142953895: mov rsi, r13
    rsi = v11385;

    // 0x142953898: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3066;

    // 0x14295389f: sub rsi, rdi
    rsi = v11387;

    // 0x1429538a6: add rsi, rdi
    rsi = v11389;

    // 0x1429538a9: mov r8, qword ptr [rbp - 0x150]
    r8 = v4755;

    // 0x1429538c9: mov r11, qword ptr [rbp - 0x160]
    r11 = v4763;

    // 0x1429538d7: mov rcx, r8
    rcx = v11444;

    // 0x1429538da: mov rax, qword ptr [rbp - 0x158]
    rax = v4759;

    // 0x1429538f8: mov r10, qword ptr [rbp - 0x170]
    r10 = v4520;

    // 0x14295390f: mov r9, r8
    r9 = v11518;

    // 0x142953916: or r11, r9
    r11 = v11528;

    // 0x14295392f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2673;

    // 0x142953936: mov r9, qword ptr [rbp - 0x28]
    r9 = v9519;

    // 0x14295393d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9795;

    // 0x142953945: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10655;

    // 0x142953950: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11133;

    // 0x142953969: seta cl
    rcx = t184;

    // 0x142953976: sete dl
    rdx = t185;

    // 0x142953997: or r11, rcx
    r11 = v11716;

    // 0x1429539a8: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3014;

    // 0x1429539af: sub rcx, rsi
    rcx = v11732;

    // 0x1429539b2: mov r8, qword ptr [rbp - 0x20]
    r8 = v8746;

    // 0x1429539c8: sub rdx, rcx
    rdx = v11754;

    // 0x1429539cb: mov r11, qword ptr [rbp - 0x50]
    r11 = v9681;

    // 0x1429539d3: add rdx, rcx
    rdx = v11748;

    // 0x1429539d6: add rsi, rdx
    rsi = v11772;

    // 0x1429539dc: mov r10, qword ptr [rbp - 0x40]
    r10 = v9731;

    // 0x1429539e4: add rdx, rsi
    rdx = v11780;

    // 0x1429539ee: mov rax, qword ptr [rbp - 0x78]
    rax = v7714;

    // 0x142953a0c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3027;

    // 0x142953a13: sub rdx, rsi
    rdx = v11841;

    // 0x142953a28: sub rcx, rdx
    rcx = v11861;

    // 0x142953a2f: add rcx, rdx
    rcx = v11855;

    // 0x142953a32: add rsi, rcx
    rsi = v11877;

    // 0x142953a3c: add rcx, rsi
    rcx = v11885;

    // 0x142953a46: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3040;

    // 0x142953a4d: sub rcx, r13
    rcx = v11924;

    // 0x142953a50: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10653;

    // 0x142953a58: add rcx, r13
    rcx = v11385;

    // 0x142953a62: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3053;

    // 0x142953a69: mov rax, qword ptr [rbp - 0x100]
    rax = v3434;

    // 0x142953a70: sub rcx, rax
    rcx = v11959;

    // 0x142953a77: add rcx, rax
    rcx = v11961;

    // 0x142953a81: or r14, qword ptr [rbp - 0x58]
    r14 = v11189;

    // 0x142953a8f: mov rax, qword ptr [rbp - 0x80]
    rax = v8950;

    // 0x142953a93: sub rcx, rax
    rcx = t186;

    // 0x142953a96: imul r14, rcx
    r14 = t187;

    // 0x142953aab: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2792;

    // 0x142953ab2: sub rcx, rax
    rcx = t188;

    // 0x142953ab5: sub rcx, r14
    rcx = t189;

    // 0x142953ab8: sub rcx, rsi
    rcx = t190;

    // 0x142953ac5: add rdx, rcx
    rdx = t191;

    // 0x142953ac8: add rax, rsi
    rax = t192;

    // 0x142953acb: add rax, r14
    rax = t193;

    // 0x142953ace: mov rcx, rax
    rcx = v12070;

    // 0x142953adb: add rax, rcx
    rax = t194;

    // 0x142953ae2: add rax, rdx
    rax = v12082;

    // 0x142953af6: add rax, qword ptr [rbp - 0x88]
    rax = t195;

    // 0x142953b05: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2975;

    // 0x142953b1c: add rcx, rax
    rcx = v12139;

    // 0x142953b30: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10622;

    // 0x142953b50: mov rsi, rcx
    rsi = v12184;

    // 0x142953b5d: add rcx, rsi
    rcx = v12190;

    // 0x142953b64: add rax, rdx
    rax = v12127;

    // 0x142953b67: add rax, rcx
    rax = v12204;

    // 0x142953b7a: mov r12, rdi
    r12 = v11584;

    // 0x142953b84: pop rbp
    rbp = v2057;

    // 0x140470b04: mov rsp, r12
    rsp = v12238;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11599;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11612;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11625;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11377;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11403;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11802;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11905;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11940;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11975;

    // 0x14038d2f8: pop rax
    rax = v12298;

    // 0x14038d313: pop rax
    rax = v12566;

    // 0x14038d3d5: pop rbx
    rbx = v12316;

    // 0x14038d3d6: pop rax
    rax = v12613;

    // 0x141990d21: mov rax, qword ptr [r12 + 0xb8]
    rax = v12675;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12991;

    // 0x14038efcd: mov rsp, r12
    rsp = v12958;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;

    // 0x14038f004: mov r12, rsp
    r12 = v13031;

    // 0x14021876b: mov rdi, qword ptr [r12 + 0x48]
    rdi = v12278;

    // 0x140218770: mov r8, qword ptr [r12 + 0x80]
    r8 = v12286;

    // 0x140218788: mov r10, qword ptr [r12 + 0xf0]
    r10 = v12300;

    // 0x140218790: mov r11, qword ptr [r12 + 0xf8]
    r11 = v12302;

    // 0x140218798: mov rbx, qword ptr [r12 + 0x118]
    rbx = v12308;

    // 0x1402187a0: mov r14, qword ptr [r12 + 0x148]
    r14 = v12688;

    // 0x140218815: mov r8, rsi
    r8 = v14165;

    // 0x140495926: mov rsp, r12
    rsp = v14003;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14184;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v14046;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v14213;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12278;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14226;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v14239;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v14184;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v14268;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12302;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12308;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14042;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v14046;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v14167;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14343;

    // 0x14014ff7b: mov rax, rcx
    rax = v14337;

    // 0x14014ff88: mov r10, rsi
    r10 = v14471;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14479;

    // 0x14014ff96: mov rcx, r10
    rcx = v14479;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14393;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v14367;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v14535;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feef0;

    // 0x140097d91: mov r9, rdx
    r9 = v14598;

    // 0x140097d94: mov rax, rcx
    rax = v14575;

    // 0x140097da1: mov r10, rcx
    r10 = v14575;

    // 0x140097da8: mov rsi, r10
    rsi = v14656;

    // 0x140097daf: mov rcx, r10
    rcx = v14656;

    // 0x140097db6: shr rsi, cl
    rsi = v14662;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v14711;

    // 0x140097e1c: mov rax, r10
    rax = v14748;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f99ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141899269: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14189927a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142952015: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142952024: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xf;
    *(uint8_t*)0x7fff001fed16 = 0xcb;
    *(uint8_t*)0x7fff001fed15 = 0x25;
    *(uint8_t*)0x7fff001fed14 = 0x9e;
    *(uint8_t*)0x7fff001fed13 = 0xae;
    *(uint8_t*)0x7fff001fed12 = 0xe4;
    *(uint8_t*)0x7fff001fed11 = 0x83;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x142952030: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t287;
    *(uint8_t*)0x7fff001feda6 = t288;
    *(uint8_t*)0x7fff001feda5 = t289;
    *(uint8_t*)0x7fff001feda4 = t290;
    *(uint8_t*)0x7fff001feda3 = t291;
    *(uint8_t*)0x7fff001feda2 = t292;
    *(uint8_t*)0x7fff001feda1 = t293;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14295203c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t294;
    *(uint8_t*)0x7fff001fedbe = t295;
    *(uint8_t*)0x7fff001fedbd = t296;
    *(uint8_t*)0x7fff001fedbc = t297;
    *(uint8_t*)0x7fff001fedbb = t298;
    *(uint8_t*)0x7fff001fedba = t299;
    *(uint8_t*)0x7fff001fedb9 = t300;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x142952045: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x142952076: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t301;

    // 0x14295207a: adc eax, 0
    *(bytes<0>*)<sym> = t302;

    // 0x142952090: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3dc77e90ee6183b;

    // 0x142952096: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1429520a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3dc77e90ee6183c;

    // 0x1429520c7: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v2962;

    // 0x1429520d6: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2975;

    // 0x1429520e5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t303;
    *(uint8_t*)0x7fff001fed26 = t304;
    *(uint8_t*)0x7fff001fed25 = t305;
    *(uint8_t*)0x7fff001fed24 = t306;
    *(uint8_t*)0x7fff001fed23 = t307;
    *(uint8_t*)0x7fff001fed22 = t308;
    *(uint8_t*)0x7fff001fed21 = t309;
    *(uint64_t*)0x7fff001fed20 = v2988;

    // 0x1429520f4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3001;

    // 0x142952103: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3014;

    // 0x142952112: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3027;

    // 0x142952121: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t310;
    *(uint8_t*)0x7fff001fec9e = t311;
    *(uint8_t*)0x7fff001fec9d = t312;
    *(uint8_t*)0x7fff001fec9c = t313;
    *(uint8_t*)0x7fff001fec9b = t314;
    *(uint8_t*)0x7fff001fec9a = t315;
    *(uint8_t*)0x7fff001fec99 = t316;
    *(uint64_t*)0x7fff001fec98 = v3040;

    // 0x142952130: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t317;
    *(uint8_t*)0x7fff001fed2e = t318;
    *(uint8_t*)0x7fff001fed2d = t319;
    *(uint8_t*)0x7fff001fed2c = t320;
    *(uint8_t*)0x7fff001fed2b = t321;
    *(uint8_t*)0x7fff001fed2a = t322;
    *(uint8_t*)0x7fff001fed29 = t323;
    *(uint64_t*)0x7fff001fed28 = v3053;

    // 0x14295213b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t324;
    *(uint8_t*)0x7fff001fed66 = t325;
    *(uint8_t*)0x7fff001fed65 = t326;
    *(uint8_t*)0x7fff001fed64 = t327;
    *(uint8_t*)0x7fff001fed63 = t328;
    *(uint8_t*)0x7fff001fed62 = t329;
    *(uint8_t*)0x7fff001fed61 = t330;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x142952155: cmp rdx, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x142952158: adc eax, 0
    *(bytes<0>*)<sym> = t332;

    // 0x1429521f9: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3177;

    // 0x142952260: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952267: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3434;

    // 0x142952278: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3451;

    // 0x14295228d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3066;

    // 0x14295229d: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v2942;

    // 0x1429522ac: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3527;

    // 0x1429522f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x69;
    *(uint8_t*)0x7fff001fed7e = 0x99;
    *(uint8_t*)0x7fff001fed7d = 0xa6;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0x82;
    *(uint8_t*)0x7fff001fed7a = 0x16;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v3542;

    // 0x142952315: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xf0;
    *(uint64_t*)0x7fff001ff008 = v3623;

    // 0x142952325: mov esi, eax
    *(bytes<0>*)<sym> = t333;

    // 0x142952327: and esi, edi
    *(bytes<0>*)<sym> = t334;

    // 0x142952329: lea r10d, [rax + 8]
    *(bytes<0>*)<sym> = t335;

    // 0x14295232d: and r10d, edi
    *(bytes<0>*)<sym> = t336;

    // 0x14295233a: mov edx, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x14295233c: and edx, edi
    *(bytes<0>*)<sym> = t338;

    // 0x142952346: cmp r10d, 8
    *(bytes<0>*)<sym> = t339;

    // 0x14295234d: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t340;

    // 0x142952362: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t341;

    // 0x142952371: movzx eax, al
    *(bytes<0>*)<sym> = t342;
    *(bytes<0>*)<sym> = t343;

    // 0x14295239b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xafcd057115dac544;

    // 0x1429523a2: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3811;

    // 0x1429523b5: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v3835;

    // 0x1429523bc: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t351;
    *(uint8_t*)0x7fff001fed9e = t352;
    *(uint8_t*)0x7fff001fed9d = t353;
    *(uint8_t*)0x7fff001fed9c = t354;
    *(uint8_t*)0x7fff001fed9b = t355;
    *(uint8_t*)0x7fff001fed9a = t356;
    *(uint8_t*)0x7fff001fed99 = t357;
    *(uint64_t*)0x7fff001fed98 = v3787;

    // 0x1429523cd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3865;

    // 0x1429523d1: lea eax, [r9 + 0xc]
    *(bytes<0>*)<sym> = t358;

    // 0x1429523d5: and eax, r15d
    *(bytes<0>*)<sym> = t359;

    // 0x1429523d8: cmp eax, esi
    *(bytes<0>*)<sym> = t360;

    // 0x1429523da: adc ecx, 0
    *(bytes<0>*)<sym> = t361;

    // 0x1429523e6: and esi, r15d
    *(bytes<0>*)<sym> = t362;

    // 0x1429523e9: cmp esi, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1429523ef: movzx ecx, dil
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x1429524ab: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xf7;
    *(uint8_t*)0x7fff001fecce = 0xf5;
    *(uint8_t*)0x7fff001feccd = 0x77;
    *(uint8_t*)0x7fff001feccc = 0x40;
    *(uint8_t*)0x7fff001feccb = 0xab;
    *(uint8_t*)0x7fff001fecca = 0xb7;
    *(uint8_t*)0x7fff001fecc9 = 0xbc;
    *(uint64_t*)0x7fff001fecc8 = v4164;

    // 0x1429524fd: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142952516: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4297;

    // 0x142952521: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3977;

    // 0x142952531: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xf0007fff;

    // 0x14295253f: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4356;

    // 0x14295254b: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x142952562: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4420;

    // 0x142952573: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t366;
    *(uint8_t*)0x7fff001fedf6 = t367;
    *(uint8_t*)0x7fff001fedf5 = t368;
    *(uint8_t*)0x7fff001fedf4 = t369;
    *(uint8_t*)0x7fff001fedf3 = t370;
    *(uint8_t*)0x7fff001fedf2 = t371;
    *(uint8_t*)0x7fff001fedf1 = t372;
    *(uint64_t*)0x7fff001fedf0 = v4452;

    // 0x142952584: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v4490;

    // 0x142952599: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4520;

    // 0x1429525b1: cmp dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429525bb: cmp bl, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1429525dd: cmp sil, 0xfd
    *(bytes<0>*)<sym> = 0x3;

    // 0x1429525e7: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1429525f1: cmp dil, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x142952613: mov dword ptr [rbp - 0xe0], r10d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x142952628: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4763;

    // 0x142952645: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4755;

    // 0x14295265d: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4759;

    // 0x142952669: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952672: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526a5: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526b0: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526c1: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526cd: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295273c: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142952744: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x142952774: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x327;

    // 0x142952795: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x6;
    *(uint64_t*)0x7fff001fed00 = v5343;

    // 0x1429527b6: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5379;

    // 0x1429527be: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5398;

    // 0x1429527cb: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1429527eb: mov dword ptr [rbp - 0x38], r14d
    *(uint32_t*)0x7fff001fedf8 = 0x75;

    // 0x1429527f2: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0xf9c5;

    // 0x1429527fa: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xf;
    *(uint64_t*)0x7fff001fecf8 = v5481;

    // 0x142952841: cmp dword ptr [rbp - 0x18], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295284d: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295286f: cmp cx, word ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = 0xfa00;

    // 0x1429528c2: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x64e;

    // 0x1429528cc: cmp bx, r14w
    *(bytes<0>*)<sym> = 0xc14;

    // 0x1429528d3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5810;

    // 0x14295292c: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0x6;

    // 0x142952949: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x8;

    // 0x142952960: cmp word ptr [rbp - 4], r9w
    *(bytes<0>*)<sym> = 0xf87d;

    // 0x14295296c: cmp di, r9w
    *(bytes<0>*)<sym> = 0xf9fa;

    // 0x142952987: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952992: cmp di, bx
    *(bytes<0>*)<sym> = 0xfb80;

    // 0x1429529c5: cmp cx, word ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xf700;

    // 0x142952a18: mov dword ptr [rbp - 0x10], r10d
    *(uint32_t*)0x7fff001fee20 = 0xe1a;

    // 0x142952a3d: cmp word ptr [rbp - 0x38], r14w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x142952a5c: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x142952a6a: cmp r15w, di
    *(bytes<0>*)<sym> = 0xf197;

    // 0x142952a75: test esi, 0xfff
    *(bytes<0>*)<sym> = 0xe69;

    // 0x142952a8e: cmp word ptr [rbp - 4], dx
    *(bytes<0>*)<sym> = 0xf800;

    // 0x142952a9c: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x142952ab6: cmp word ptr [rbp - 0x10], di
    *(bytes<0>*)<sym> = 0xff3e;

    // 0x142952ac3: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xf3e;

    // 0x142952b7e: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x457;

    // 0x142952bc9: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0xfef60000;

    // 0x142952bd5: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfa3b8000;

    // 0x142952be4: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xfcb1;

    // 0x142952c1b: cmp bx, si
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x142952c34: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xff84;

    // 0x142952c3e: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0xc7c;

    // 0x142952c6a: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t380;

    // 0x142952c73: and eax, edx
    *(bytes<0>*)<sym> = t381;

    // 0x142952c81: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = t382;

    // 0x142952c87: add esi, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x142952c9a: and ebx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x142952ca0: cmp r8d, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x142952ca6: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t384;

    // 0x142952cb8: movzx ecx, cl
    *(bytes<0>*)<sym> = t386;
    *(bytes<0>*)<sym> = t387;

    // 0x142952d02: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t388;
    *(uint8_t*)0x7fff001fedfe = t389;
    *(uint8_t*)0x7fff001fedfd = t390;
    *(uint8_t*)0x7fff001fedfc = t391;
    *(uint8_t*)0x7fff001fedfb = t392;
    *(uint8_t*)0x7fff001fedfa = t393;
    *(uint8_t*)0x7fff001fedf9 = t394;
    *(uint64_t*)0x7fff001fedf8 = v7517;

    // 0x142952d1f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7552;

    // 0x142952d2a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v7570;

    // 0x142952d3a: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952d42: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x142952d65: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v7676;

    // 0x142952d97: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7714;

    // 0x142952da5: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x142952db0: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952de5: cmp r10b, r13b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x142952dee: test dil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x142952dfc: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e08: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e2d: mov dword ptr [rbp - 4], r9d
    *(uint32_t*)0x7fff001fee2c = 0xf58f8db;

    // 0x142952e77: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e83: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e97: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e9c: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952ed0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t402;
    *(uint8_t*)0x7fff001fed9e = t403;
    *(uint8_t*)0x7fff001fed9d = t404;
    *(uint8_t*)0x7fff001fed9c = t405;
    *(uint8_t*)0x7fff001fed9b = t406;
    *(uint8_t*)0x7fff001fed9a = t407;
    *(uint8_t*)0x7fff001fed99 = t408;
    *(uint64_t*)0x7fff001fed98 = v8293;

    // 0x142952ee6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t409;
    *(uint8_t*)0x7fff001fed96 = t410;
    *(uint8_t*)0x7fff001fed95 = t411;
    *(uint8_t*)0x7fff001fed94 = t412;
    *(uint8_t*)0x7fff001fed93 = t413;
    *(uint8_t*)0x7fff001fed92 = t414;
    *(uint8_t*)0x7fff001fed91 = t415;
    *(uint64_t*)0x7fff001fed90 = v8322;

    // 0x142952efd: cmp dx, 1
    *(bytes<0>*)<sym> = 0x3db;

    // 0x142952f12: cmp cx, 1
    *(bytes<0>*)<sym> = 0xffb;

    // 0x142952f22: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x7ac7c3dc;

    // 0x14295304e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8746;

    // 0x142953059: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t416;
    *(uint8_t*)0x7fff001fedfe = t417;
    *(uint8_t*)0x7fff001fedfd = t418;
    *(uint8_t*)0x7fff001fedfc = t419;
    *(uint8_t*)0x7fff001fedfb = t420;
    *(uint8_t*)0x7fff001fedfa = t421;
    *(uint8_t*)0x7fff001fedf9 = t422;
    *(uint64_t*)0x7fff001fedf8 = v8763;

    // 0x1429530a5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t423;
    *(uint8_t*)0x7fff001fee06 = t424;
    *(uint8_t*)0x7fff001fee05 = t425;
    *(uint8_t*)0x7fff001fee04 = t426;
    *(uint8_t*)0x7fff001fee03 = t427;
    *(uint8_t*)0x7fff001fee02 = t428;
    *(uint8_t*)0x7fff001fee01 = t429;
    *(uint64_t*)0x7fff001fee00 = v8859;

    // 0x1429530d8: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v8921;

    // 0x1429530e6: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t430;
    *(uint8_t*)0x7fff001fedb6 = t431;
    *(uint8_t*)0x7fff001fedb5 = t432;
    *(uint8_t*)0x7fff001fedb4 = t433;
    *(uint8_t*)0x7fff001fedb3 = t434;
    *(uint8_t*)0x7fff001fedb2 = t435;
    *(uint8_t*)0x7fff001fedb1 = t436;
    *(uint64_t*)0x7fff001fedb0 = v8950;

    // 0x14295313c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8998;

    // 0x142953264: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t437;
    *(uint8_t*)0x7fff001fedae = t438;
    *(uint8_t*)0x7fff001fedad = t439;
    *(uint8_t*)0x7fff001fedac = t440;
    *(uint8_t*)0x7fff001fedab = t441;
    *(uint8_t*)0x7fff001fedaa = t442;
    *(uint8_t*)0x7fff001feda9 = t443;
    *(uint64_t*)0x7fff001feda8 = v9416;

    // 0x1429532a2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9358;

    // 0x1429532ac: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9519;

    // 0x1429532d8: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295332c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9681;

    // 0x14295334d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v9731;

    // 0x142953384: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v9795;

    // 0x142953507: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142953513: cmp rcx, rsi
    *(bytes<0>*)<sym> = v10268;

    // 0x14295362e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10622;

    // 0x142953646: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v10655;

    // 0x142953675: cmp rcx, rax
    *(bytes<0>*)<sym> = v10705;

    // 0x14295368d: mov dword ptr [rsi + rdi], ebx
    *(uint8_t*)0x7fff001fed0b = 0x7a;
    *(uint8_t*)0x7fff001fed0a = 0xc7;
    *(uint8_t*)0x7fff001fed09 = 0xc3;
    *(uint8_t*)0x7fff001fed08 = 0xdc;
    *(uint32_t*)0x7fff001fed08 = 0x7ac7c3dc;

    // 0x142953690: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429537b5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10653;

    // 0x1429537c0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v11133;

    // 0x1429537e6: movzx r14d, al
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x1429537f1: cmp qword ptr [rbp - 0x168], 0
    *(bytes<0>*)<sym> = v4164;

    // 0x14295380c: movzx edx, dl
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x14295380f: and ecx, edx
    *(bytes<0>*)<sym> = t455;

    // 0x1429538e7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429538f1: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142953919: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295392c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295393a: mov qword ptr [rdi], r9
    *(uint64_t*)0x7fff001fee40 = v11586;

    // 0x142953941: mov qword ptr [rdi + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v11599;

    // 0x14295394c: mov qword ptr [rdi + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v11612;

    // 0x142953957: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v11625;

    // 0x14295395b: mov qword ptr [rdi + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t463;
    *(uint8_t*)0x7fff001feeee = t464;
    *(uint8_t*)0x7fff001feeed = t465;
    *(uint8_t*)0x7fff001feeec = t466;
    *(uint8_t*)0x7fff001feeeb = t467;
    *(uint8_t*)0x7fff001feeea = t468;
    *(uint8_t*)0x7fff001feee9 = t469;
    *(uint64_t*)0x7fff001feee8 = v11277;

    // 0x142953962: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v11377;

    // 0x14295396c: mov qword ptr [rdi + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v11403;

    // 0x1429539e7: mov qword ptr [rdi + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v11802;

    // 0x142953a3f: mov qword ptr [rdi + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v11905;

    // 0x142953a5b: mov qword ptr [rdi + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v11940;

    // 0x142953a7a: mov qword ptr [rdi + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v11975;

    // 0x142953ae5: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v12094;

    // 0x142953b1f: mov qword ptr [rdi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12147;

    // 0x140470b14: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x140470b18;

    // 0x140426b6b: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140426b70;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v12266;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t484;
    *(uint8_t*)0x7fff001fee66 = t485;
    *(uint8_t*)0x7fff001fee65 = t486;
    *(uint8_t*)0x7fff001fee64 = t487;
    *(uint8_t*)0x7fff001fee63 = t488;
    *(uint8_t*)0x7fff001fee62 = t489;
    *(uint8_t*)0x7fff001fee61 = t490;
    *(uint64_t*)0x7fff001fee60 = v12272;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v12276;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t491;
    *(uint8_t*)0x7fff001fee86 = t492;
    *(uint8_t*)0x7fff001fee85 = t493;
    *(uint8_t*)0x7fff001fee84 = t494;
    *(uint8_t*)0x7fff001fee83 = t495;
    *(uint8_t*)0x7fff001fee82 = t496;
    *(uint8_t*)0x7fff001fee81 = t497;
    *(uint64_t*)0x7fff001fee80 = v12278;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t498;
    *(uint8_t*)0x7fff001feebe = t499;
    *(uint8_t*)0x7fff001feebd = t500;
    *(uint8_t*)0x7fff001feebc = t501;
    *(uint8_t*)0x7fff001feebb = t502;
    *(uint8_t*)0x7fff001feeba = t503;
    *(uint8_t*)0x7fff001feeb9 = t504;
    *(uint64_t*)0x7fff001feeb8 = v12286;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v12298;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v12552;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v12566;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v12600;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v12613;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t505;
    *(uint8_t*)0x7fff001fee1e = t506;
    *(uint8_t*)0x7fff001fee1d = t507;
    *(uint8_t*)0x7fff001fee1c = t508;
    *(uint8_t*)0x7fff001fee1b = t509;
    *(uint8_t*)0x7fff001fee1a = t510;
    *(uint8_t*)0x7fff001fee19 = t511;
    *(uint64_t*)0x7fff001fee18 = v12316;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v12675;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t512;
    *(uint8_t*)0x7fff001fef1e = t513;
    *(uint8_t*)0x7fff001fef1d = t514;
    *(uint8_t*)0x7fff001fef1c = t515;
    *(uint8_t*)0x7fff001fef1b = t516;
    *(uint8_t*)0x7fff001fef1a = t517;
    *(uint8_t*)0x7fff001fef19 = t518;
    *(uint64_t*)0x7fff001fef18 = v12296;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v12691;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t519;
    *(uint8_t*)0x7fff001fef2e = t520;
    *(uint8_t*)0x7fff001fef2d = t521;
    *(uint8_t*)0x7fff001fef2c = t522;
    *(uint8_t*)0x7fff001fef2b = t523;
    *(uint8_t*)0x7fff001fef2a = t524;
    *(uint8_t*)0x7fff001fef29 = t525;
    *(uint64_t*)0x7fff001fef28 = v12300;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t526;
    *(uint8_t*)0x7fff001fef36 = t527;
    *(uint8_t*)0x7fff001fef35 = t528;
    *(uint8_t*)0x7fff001fef34 = t529;
    *(uint8_t*)0x7fff001fef33 = t530;
    *(uint8_t*)0x7fff001fef32 = t531;
    *(uint8_t*)0x7fff001fef31 = t532;
    *(uint64_t*)0x7fff001fef30 = v12302;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v12304;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t533;
    *(uint8_t*)0x7fff001fef56 = t534;
    *(uint8_t*)0x7fff001fef55 = t535;
    *(uint8_t*)0x7fff001fef54 = t536;
    *(uint8_t*)0x7fff001fef53 = t537;
    *(uint8_t*)0x7fff001fef52 = t538;
    *(uint8_t*)0x7fff001fef51 = t539;
    *(uint64_t*)0x7fff001fef50 = v12308;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v12310;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t540;
    *(uint8_t*)0x7fff001fef86 = t541;
    *(uint8_t*)0x7fff001fef85 = t542;
    *(uint8_t*)0x7fff001fef84 = t543;
    *(uint8_t*)0x7fff001fef83 = t544;
    *(uint8_t*)0x7fff001fef82 = t545;
    *(uint8_t*)0x7fff001fef81 = t546;
    *(uint64_t*)0x7fff001fef80 = v12688;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v12318;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12322;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141990d3c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v12991;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13013;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x53f4ed68b31f1036;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t547;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v12409;
    *(uint8_t*)0x7fff001fedce = v12410;
    *(uint8_t*)0x7fff001fedcd = v12411;
    *(uint8_t*)0x7fff001fedcc = v12412;
    *(uint8_t*)0x7fff001fedcb = v12413;
    *(uint8_t*)0x7fff001fedca = v12414;
    *(uint8_t*)0x7fff001fedc9 = v12415;
    *(uint8_t*)0x7fff001fedc7 = v12390;
    *(uint8_t*)0x7fff001fedc6 = v12391;
    *(uint8_t*)0x7fff001fedc5 = v12392;
    *(uint8_t*)0x7fff001fedc4 = v12393;
    *(uint8_t*)0x7fff001fedc3 = v12394;
    *(uint8_t*)0x7fff001fedc2 = v12395;
    *(uint8_t*)0x7fff001fedc1 = v12396;
    *(uint128_t*)0x7fff001fedc0 = v13122;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t548;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v12450;
    *(uint8_t*)0x7fff001fedee = v12451;
    *(uint8_t*)0x7fff001feded = v12452;
    *(uint8_t*)0x7fff001fedec = v12453;
    *(uint8_t*)0x7fff001fedeb = v12454;
    *(uint8_t*)0x7fff001fedea = v12455;
    *(uint8_t*)0x7fff001fede9 = v12456;
    *(uint8_t*)0x7fff001fede7 = v12439;
    *(uint8_t*)0x7fff001fede6 = v12440;
    *(uint8_t*)0x7fff001fede5 = v12441;
    *(uint8_t*)0x7fff001fede4 = v12442;
    *(uint8_t*)0x7fff001fede3 = v12443;
    *(uint8_t*)0x7fff001fede2 = v12444;
    *(uint8_t*)0x7fff001fede1 = v12445;
    *(uint128_t*)0x7fff001fede0 = v13199;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t549;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v12556;
    *(uint8_t*)0x7fff001fee2e = v12557;
    *(uint8_t*)0x7fff001fee2d = v12558;
    *(uint8_t*)0x7fff001fee2c = v12559;
    *(uint8_t*)0x7fff001fee2b = v12560;
    *(uint8_t*)0x7fff001fee2a = v12561;
    *(uint8_t*)0x7fff001fee29 = v12562;
    *(uint8_t*)0x7fff001fee27 = v12518;
    *(uint8_t*)0x7fff001fee26 = v12519;
    *(uint8_t*)0x7fff001fee25 = v12520;
    *(uint8_t*)0x7fff001fee24 = v12521;
    *(uint8_t*)0x7fff001fee23 = v12522;
    *(uint8_t*)0x7fff001fee22 = v12523;
    *(uint8_t*)0x7fff001fee21 = v12524;
    *(uint128_t*)0x7fff001fee20 = v13352;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint8_t*)0x7fff001fee58 = 0xc3;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t550;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v12746;
    *(uint8_t*)0x7fff001fee8e = v12747;
    *(uint8_t*)0x7fff001fee8d = v12748;
    *(uint8_t*)0x7fff001fee8c = v12749;
    *(uint8_t*)0x7fff001fee8b = v12750;
    *(uint8_t*)0x7fff001fee8a = v12751;
    *(uint8_t*)0x7fff001fee89 = v12752;
    *(uint8_t*)0x7fff001fee87 = v12735;
    *(uint8_t*)0x7fff001fee86 = v12736;
    *(uint8_t*)0x7fff001fee85 = v12737;
    *(uint8_t*)0x7fff001fee84 = v12738;
    *(uint8_t*)0x7fff001fee83 = v12739;
    *(uint8_t*)0x7fff001fee82 = v12740;
    *(uint8_t*)0x7fff001fee81 = v12741;
    *(uint128_t*)0x7fff001fee80 = v13581;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t551;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v12768;
    *(uint8_t*)0x7fff001fee9e = v12769;
    *(uint8_t*)0x7fff001fee9d = v12770;
    *(uint8_t*)0x7fff001fee9c = v12771;
    *(uint8_t*)0x7fff001fee9b = v12772;
    *(uint8_t*)0x7fff001fee9a = v12773;
    *(uint8_t*)0x7fff001fee99 = v12774;
    *(uint8_t*)0x7fff001fee97 = v12757;
    *(uint8_t*)0x7fff001fee96 = v12758;
    *(uint8_t*)0x7fff001fee95 = v12759;
    *(uint8_t*)0x7fff001fee94 = v12760;
    *(uint8_t*)0x7fff001fee93 = v12761;
    *(uint8_t*)0x7fff001fee92 = v12762;
    *(uint8_t*)0x7fff001fee91 = v12763;
    *(uint128_t*)0x7fff001fee90 = v13620;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t552;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v12809;
    *(uint8_t*)0x7fff001feebe = v12810;
    *(uint8_t*)0x7fff001feebd = v12811;
    *(uint8_t*)0x7fff001feebc = v12812;
    *(uint8_t*)0x7fff001feebb = v12813;
    *(uint8_t*)0x7fff001feeba = v12814;
    *(uint8_t*)0x7fff001feeb9 = v12815;
    *(uint8_t*)0x7fff001feeb7 = v12790;
    *(uint8_t*)0x7fff001feeb6 = v12791;
    *(uint8_t*)0x7fff001feeb5 = v12792;
    *(uint8_t*)0x7fff001feeb4 = v12793;
    *(uint8_t*)0x7fff001feeb3 = v12794;
    *(uint8_t*)0x7fff001feeb2 = v12795;
    *(uint8_t*)0x7fff001feeb1 = v12796;
    *(uint128_t*)0x7fff001feeb0 = v13697;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t553;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v12869;
    *(uint8_t*)0x7fff001feeee = v12870;
    *(uint8_t*)0x7fff001feeed = v12871;
    *(uint8_t*)0x7fff001feeec = v12872;
    *(uint8_t*)0x7fff001feeeb = v12873;
    *(uint8_t*)0x7fff001feeea = v12874;
    *(uint8_t*)0x7fff001feee9 = v12875;
    *(uint8_t*)0x7fff001feee7 = v12850;
    *(uint8_t*)0x7fff001feee6 = v12851;
    *(uint8_t*)0x7fff001feee5 = v12852;
    *(uint8_t*)0x7fff001feee4 = v12853;
    *(uint8_t*)0x7fff001feee3 = v12854;
    *(uint8_t*)0x7fff001feee2 = v12855;
    *(uint8_t*)0x7fff001feee1 = v12856;
    *(uint128_t*)0x7fff001feee0 = v13812;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1402187c6: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feff7 = t554;
    *(uint8_t*)0x7fff001feff6 = t555;
    *(uint8_t*)0x7fff001feff5 = t556;
    *(uint8_t*)0x7fff001feff4 = t557;
    *(uint8_t*)0x7fff001feff3 = t558;
    *(uint8_t*)0x7fff001feff2 = t559;
    *(uint8_t*)0x7fff001feff1 = t560;
    *(uint64_t*)0x7fff001feff0 = v14034;

    // 0x1402187ca: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fefef = t561;
    *(uint8_t*)0x7fff001fefee = t562;
    *(uint8_t*)0x7fff001fefed = t563;
    *(uint8_t*)0x7fff001fefec = t564;
    *(uint8_t*)0x7fff001fefeb = t565;
    *(uint8_t*)0x7fff001fefea = t566;
    *(uint8_t*)0x7fff001fefe9 = t567;
    *(uint64_t*)0x7fff001fefe8 = v14024;

    // 0x1402187ce: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fefe7 = t568;
    *(uint8_t*)0x7fff001fefe6 = t569;
    *(uint8_t*)0x7fff001fefe5 = t570;
    *(uint8_t*)0x7fff001fefe4 = t571;
    *(uint8_t*)0x7fff001fefe3 = t572;
    *(uint8_t*)0x7fff001fefe2 = t573;
    *(uint8_t*)0x7fff001fefe1 = t574;
    *(uint64_t*)0x7fff001fefe0 = v14032;

    // 0x1402187d2: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14022;

    // 0x1402187d6: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = t575;
    *(uint8_t*)0x7fff001fefd6 = t576;
    *(uint8_t*)0x7fff001fefd5 = t577;
    *(uint8_t*)0x7fff001fefd4 = t578;
    *(uint8_t*)0x7fff001fefd3 = t579;
    *(uint8_t*)0x7fff001fefd2 = t580;
    *(uint8_t*)0x7fff001fefd1 = t581;
    *(uint64_t*)0x7fff001fefd0 = v14026;

    // 0x1402187da: mov qword ptr [r9 - 0x30], r15
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14040;

    // 0x1402187de: mov qword ptr [r9 - 0x38], rbx
    *(uint8_t*)0x7fff001fefc7 = t582;
    *(uint8_t*)0x7fff001fefc6 = t583;
    *(uint8_t*)0x7fff001fefc5 = t584;
    *(uint8_t*)0x7fff001fefc4 = t585;
    *(uint8_t*)0x7fff001fefc3 = t586;
    *(uint8_t*)0x7fff001fefc2 = t587;
    *(uint8_t*)0x7fff001fefc1 = t588;
    *(uint64_t*)0x7fff001fefc0 = v14036;

    // 0x1402187e2: mov qword ptr [r9 - 0x40], r14
    *(uint8_t*)0x7fff001fefbf = t589;
    *(uint8_t*)0x7fff001fefbe = t590;
    *(uint8_t*)0x7fff001fefbd = t591;
    *(uint8_t*)0x7fff001fefbc = t592;
    *(uint8_t*)0x7fff001fefbb = t593;
    *(uint8_t*)0x7fff001fefba = t594;
    *(uint8_t*)0x7fff001fefb9 = t595;
    *(uint64_t*)0x7fff001fefb8 = v14038;

    // 0x1402187ea: mov qword ptr [r9 - 0x48], 0xeac8703
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x87;
    *(uint64_t*)0x7fff001fefb0 = 0xeac8703;

    // 0x1402187f2: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v14141;

    // 0x14021880e: mov qword ptr [r9 - 0x90], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x14;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v14169;

    // 0x14021881c: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14184;

    // 0x140218820: mov qword ptr [r12 + 0x28], rdx
    *(uint8_t*)0x7fff001fedcf = 0x6e;
    *(uint8_t*)0x7fff001fedce = 0xe;
    *(uint8_t*)0x7fff001fedcd = 0xf6;
    *(uint8_t*)0x7fff001fedcc = 0x51;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0x70;
    *(uint8_t*)0x7fff001fedc9 = 0x10;
    *(uint64_t*)0x7fff001fedc8 = v14046;

    // 0x14021882f: mov qword ptr [r12 + 0x40], r9
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0x13;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0x3;
    *(uint8_t*)0x7fff001fede3 = 0xc6;
    *(uint8_t*)0x7fff001fede2 = 0xf5;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v14213;

    // 0x14021883e: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v14226;

    // 0x140218849: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v14239;

    // 0x140218851: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v14184;

    // 0x140218863: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fee97 = 0xee;
    *(uint8_t*)0x7fff001fee96 = 0xb8;
    *(uint8_t*)0x7fff001fee95 = 0xa4;
    *(uint8_t*)0x7fff001fee94 = 0xf6;
    *(uint8_t*)0x7fff001fee93 = 0x91;
    *(uint8_t*)0x7fff001fee92 = 0x3d;
    *(uint8_t*)0x7fff001fee91 = 0x13;
    *(uint64_t*)0x7fff001fee90 = v14268;

    // 0x14021886b: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v14042;

    // 0x140218873: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001feef0 = v14046;

    // 0x14021887b: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fef08 = v14167;

    // 0x140495929: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x49;
    *(uint8_t*)0x7fff001fed99 = 0x59;
    *(uint64_t*)0x7fff001fed98 = 0x14049592e;

    // 0x140495936: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x49;
    *(uint8_t*)0x7fff001fef59 = 0x59;
    *(uint64_t*)0x7fff001fef58 = 0x14049593a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef57 = t596;
    *(uint8_t*)0x7fff001fef56 = t597;
    *(uint8_t*)0x7fff001fef55 = t598;
    *(uint8_t*)0x7fff001fef54 = t599;
    *(uint8_t*)0x7fff001fef53 = t600;
    *(uint8_t*)0x7fff001fef52 = t601;
    *(uint8_t*)0x7fff001fef51 = t602;
    *(uint64_t*)0x7fff001fef50 = v14349;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0xff;
    *(uint8_t*)0x7fff001fef4c = 0xff;
    *(uint8_t*)0x7fff001fef4b = 0xff;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xff;
    *(uint64_t*)0x7fff001fef48 = v14357;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef47 = 0x6e;
    *(uint8_t*)0x7fff001fef46 = 0xe;
    *(uint8_t*)0x7fff001fef45 = 0xf6;
    *(uint8_t*)0x7fff001fef44 = 0x51;
    *(uint8_t*)0x7fff001fef43 = 0x5c;
    *(uint8_t*)0x7fff001fef42 = 0x70;
    *(uint8_t*)0x7fff001fef41 = 0x10;
    *(uint64_t*)0x7fff001fef40 = v14389;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14387;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x15;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef07 = 0x6e;
    *(uint8_t*)0x7fff001fef06 = 0xe;
    *(uint8_t*)0x7fff001fef05 = 0xf6;
    *(uint8_t*)0x7fff001fef04 = 0x51;
    *(uint8_t*)0x7fff001fef03 = 0x5c;
    *(uint8_t*)0x7fff001fef02 = 0x70;
    *(uint8_t*)0x7fff001fef01 = 0x10;
    *(uint64_t*)0x7fff001fef00 = v14471;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14508;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feef7 = 0x16;
    *(uint8_t*)0x7fff001feef6 = 0xe1;
    *(uint8_t*)0x7fff001feef5 = 0x72;
    *(uint8_t*)0x7fff001feef4 = 0x3a;
    *(uint8_t*)0x7fff001feef3 = 0xc;
    *(uint8_t*)0x7fff001feef2 = 0x47;
    *(uint8_t*)0x7fff001feef1 = 0x6b;
    *(uint64_t*)0x7fff001feef0 = v14521;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
