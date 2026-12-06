# Devirtualized pseudocode — chain driver_140444bc5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140444bc5` |
| seed | `0x831c96b50c792435` |
| insns_emulated | `1376` |
| expected_insns | `1268` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1193 |
| raw mem_writes | 1812 |
| stmts after lifting | 3005 |
| constant-only writes before fold | 1710 |
| constant-only writes after fold  | 1710 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 822 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef70
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2792)
    t2 = (v2969 ^ v2967)
    t3 = (v2971 * v2967)
    t4 = (v2982 >> 0x3c)
    t5 = (v2991 >> 0x20)
    t6 = (v2993 >> (zext<64>(extract<7:0>(v2984)) & 0x3f))
    t7 = (v3000 ^ v2978)
    t8 = (v3007 * v2967)
    t9 = (v3020 ^ v3018)
   t10 = (v3022 * v3018)
   t11 = (v3033 >> 0x3c)
   t12 = (v3042 >> 0x20)
   t13 = (v3044 >> (zext<64>(extract<7:0>(v3035)) & 0x3f))
   t14 = (v3060 ^ v3058)
   t15 = (v3062 * v3058)
   t16 = (v3073 >> 0x3c)
   t17 = (v3082 >> 0x20)
   t18 = (v3084 >> (zext<64>(extract<7:0>(v3075)) & 0x3f))
   t19 = (v3051 ^ v3029)
   t20 = (v3098 * v3018)
   t21 = (v3091 ^ v3069)
   t22 = (v3109 * v3058)
   t23 = (v3122 ^ v3120)
   t24 = (v3124 * v3120)
   t25 = (v3135 >> 0x3c)
   t26 = (v3144 >> 0x20)
   t27 = (v3146 >> (zext<64>(extract<7:0>(v3137)) & 0x3f))
   t28 = (v3153 ^ v3131)
   t29 = (v3160 * v3120)
   t30 = (v3105 ^ v3014)
   t31 = (v3116 ^ v3014)
   t32 = (v3167 ^ v3014)
   t33 = concat(0x0, ((v3251 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3251 == 1) ? 0x1 : 0x0))
   t35 = (v3268 ^ v3215)
   t36 = concat(0x0, ((v3282 == 0) ? 0x1 : 0x0))
   t37 = (v3297 ^ v3208)
   t38 = concat(0x0, ((v3311 == 0) ? 0x1 : 0x0))
   t39 = (v3306 | v3277)
   t40 = concat(0x0, ((v3338 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3342)
   t42 = (v3354 & v3352)
   t43 = (v3356 + v3356)
   t44 = (v3352 + v2805)
   t45 = (v3371 - v3363)
   t46 = (v3402 & v3400)
   t47 = (v3390 & v3400)
   t48 = (v3392 & v3400)
   t49 = (v3425 >> 0x29)
   t50 = (v2805 >> 0x28)
   t51 = zext<?>(v3441)
   t52 = concat(0x0, (((~(v3458) & ~(v3462)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3466)
   t54 = zext<?>(v3482)
   t55 = zext<?>(v3491)
   t56 = zext<?>(v3500)
   t57 = (v3501 << 0x29)
   t58 = (v3509 | v3418)
   t59 = (v3899 * v3350)
   t60 = (v3927 * v3912)
   t61 = (v3929 - v3516)
   t62 = (v3770 + v3933)
   t63 = (v4090 * v3768)
   t64 = (v4118 * v4103)
   t65 = (v4135 - v3768)
   t66 = (v5086 ^ v5082)
   t67 = (v5088 * v5082)
   t68 = (v5099 >> 0x3c)
   t69 = (v5108 >> 0x20)
   t70 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
   t71 = (v5117 ^ v5095)
   t72 = (v5124 * v5082)
   t73 = (v5131 ^ v3014)
   t74 = (v5259 + v5142)
   t75 = (v5261 * v3350)
   t76 = (v5297 - v5269)
   t77 = (v5307 + v5269)
   t78 = (v5619 - v5626)
   t79 = (v5642 + v5634)
   t80 = (v5814 - v5676)
   t81 = (v6181 - v5676)
   t82 = (v6183 - v5837)
   t83 = (v6199 + v6191)
   t84 = (v5084 ^ v6209)
   t85 = (v6213 * v6209)
   t86 = (v6224 >> 0x3c)
   t87 = (v6233 >> 0x20)
   t88 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
   t89 = (v6251 ^ v6249)
   t90 = (v6255 * v6249)
   t91 = (v6266 >> 0x3c)
   t92 = (v6275 >> 0x20)
   t93 = (v6277 >> (zext<64>(extract<7:0>(v6268)) & 0x3f))
   t94 = (v6242 ^ v6220)
   t95 = (v6291 * v6209)
   t96 = (v6284 ^ v6262)
   t97 = (v6302 * v6249)
   t98 = (v6348 + v5676)
   t99 = (v6358 - v6350)
  t100 = (v6298 ^ v6309)
  t101 = (v6410 ^ v6406)
  t102 = (v6412 * v6406)
  t103 = (v6423 >> 0x3c)
  t104 = (v6432 >> 0x20)
  t105 = (v6434 >> (zext<64>(extract<7:0>(v6425)) & 0x3f))
  t106 = (v6441 ^ v6419)
  t107 = (v6471 * v6406)
  t108 = (v6478 ^ v6309)
  t109 = concat(0x970db460850883, ((v6497 == 1) ? 0x1 : 0x0))
  t110 = (v6503 ^ v6501)
  t111 = (v6505 * v6501)
  t112 = (v6516 >> 0x3c)
  t113 = (v6525 >> 0x20)
  t114 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
  t115 = (v6534 ^ v6512)
  t116 = (v6564 * v6501)
  t117 = (v6571 ^ v6309)
  t118 = concat(extract<63:8>(v6512), ((v6590 == 1) ? 0x1 : 0x0))
  t119 = (v6600 ^ v6598)
  t120 = (v6602 * v6598)
  t121 = (v6613 >> 0x3c)
  t122 = (v6622 >> 0x20)
  t123 = (v6624 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
  t124 = (v6631 ^ v6609)
  t125 = (v6661 * v6598)
  t126 = (v6668 ^ v6309)
  t127 = (v6672 - v5676)
  t128 = (v6679 - v5837)
  t129 = (v6711 + v6703)
  t130 = (v6350 + v3610)
  t131 = (v6737 + v6729)
  t132 = zext<?>(v6747)
  t133 = concat(extract<63:8>(v6748), (((v6497 == 1) ? 0x1 : 0x0) & ((v6400 == 1) ? 0x1 : 0x0)))
  t134 = concat(extract<63:8>(v6748), ((((v6497 == 1) ? 0x1 : 0x0) & ((v6400 == 1) ? 0x1 : 0x0)) & ((v6590 == 1) ? 0x1 : 0x0)))
  t135 = zext<?>(v6765)
  t136 = (v6809 * v3912)
  t137 = (v6859 - v6855)
  t138 = (v6843 + v6884)
  t139 = (v6877 + v6886)
  t140 = (v6888 - v6855)
  t141 = (v6912 + v6904)
  t142 = (v6924 + v6843)
  t143 = (v6928 - v6855)
  t144 = (v6948 - v6936)
  t145 = (v6964 + v6956)
  t146 = (v6976 + v6886)
  t147 = (v6811 + v3516)
  t148 = (v6991 + v6855)
  t149 = (v6983 - v6855)
  t150 = (v7015 - v6936)
  t151 = (v7053 + v7045)
  t152 = (v6999 + v7023)
  t153 = (v7071 - v7023)
  t154 = (v7140 | v3284)
  t155 = (v7149 | v7142)
  t156 = (v7151 | v7180)
  t157 = concat(0x970db460850883, (((v6497 == 1) ? 0x1 : 0x0) & ((v6590 == 1) ? 0x1 : 0x0)))
  t158 = concat(0x970db460850883, ((((v6497 == 1) ? 0x1 : 0x0) & ((v6590 == 1) ? 0x1 : 0x0)) & ((v6400 == 1) ? 0x1 : 0x0)))
  t159 = zext<?>(v7258)
  t160 = zext<?>(v7261)
  t161 = (v7187 | v6853)
  t162 = (v7308 * v7301)
  t163 = (v7314 * v7327)
  t164 = extract<127:64>((zext<?>(v7314) * 0xb9fa58e218f39ce0))
  t165 = (v7330 + v7310)
  t166 = (v7329 + v7342)
  t167 = ((v7352 + v7334) + zext<?>(v7346))
  t168 = (v7442 * v7444)
  t169 = (v7450 * v7446)
  t170 = (v7456 * v7446)
  t171 = (v7452 + v7444)
  t172 = (v7472 - v7470)
  t173 = (v7482 + v7474)
  t174 = (v7458 - v7492)
  t175 = (v7516 + v7474)
  t176 = (v7523 - v7492)
  t177 = (v7547 + v7539)
  t178 = (v7559 + v7474)
  t179 = (v7462 + v7492)
  t180 = (v7566 - v7492)
  t181 = (v7618 - v7614)
  t182 = (v7636 + v7628)
  t183 = (v7574 + v7626)
  t184 = (v7496 - v7626)
  t185 = (v7709 * v7711)
  t186 = (v7717 * v7711)
  t187 = (v7723 * v7719)
  t188 = (v7725 + v7713)
  t189 = (v7737 * v7711)
  t190 = (v7743 * v7719)
  t191 = (v7745 + v7739)
  t192 = (v7803 + v7729)
  t193 = (v7837 * v7839)
  t194 = (v7839 * v7845)
  t195 = extract<127:64>((zext<?>(v7839) * 0x21775c40bb79b9d8))
  t196 = (v7848 + v7841)
  t197 = (v7847 + v7860)
  t198 = ((v7870 + v7852) + zext<?>(v7864))
  t199 = (v7935 - v7937)
  t200 = (v7796 | v7440)
  t201 = (v7947 * v7939)
  t202 = (v7954 + v7937)
  t203 = zext<?>(v8129)
  t204 = zext<?>(v8137)
  t205 = zext<?>(v8154)
  t206 = zext<?>(v8159)
  t207 = zext<?>(v8167)
  t208 = (v8191 >> 0x1c)
  t209 = zext<?>(v8202)
  t210 = zext<?>(v8205)
  t211 = zext<?>(v8213)
  t212 = zext<?>(v8216)
  t213 = concat(0x0, (((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v8268)
  t215 = zext<?>(v8284)
  t216 = zext<?>(v8293)
  t217 = (v8285 << 0x1c)
  t218 = (v8315 >> 0x38)
  t219 = concat(0x0, extract<7:0>(v8317))
  t220 = concat(extract<63:8>(v8206), 0x0)
  t221 = concat(0x0, (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v8581)
  t223 = zext<?>(v8590)
  t224 = concat(extract<63:8>(v8591), ((v8604 == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) & ((v8604 == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, (((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) & ((v8604 == 1) ? 0x1 : 0x0)) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, ((((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) & ((v8604 == 1) ? 0x1 : 0x0)) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8317)))
  t228 = zext<?>(v8630)
  t229 = concat(extract<63:16>(v8631), (zext<16>(((((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) & ((v8604 == 1) ? 0x1 : 0x0)) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8317))) * 0x4b))
  t230 = (v8657 & v8308)
  t231 = concat(0x0, (extract<7:0>(v8317) + extract<7:0>((zext<16>(((((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) & ((v8604 == 1) ? 0x1 : 0x0)) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8317))) * 0x4b))))
  t232 = zext<?>(v8675)
  t233 = (v8676 << 0x38)
  t234 = (v8659 | v8678)
  t235 = (v8733 - v8685)
  t236 = (v8743 + v8685)
  t237 = (v8830 - v8685)
  t238 = (v8840 + v8685)
  t239 = (v8970 * v4103)
  t240 = (v8972 + v3768)
  t241 = (v8992 * v8994)
  t242 = (v9000 + v8996)
  t243 = (v9014 - v8988)
  t244 = (v8996 - v9010)
  t245 = (v9032 + v9024)
  t246 = (v9054 + v9061)
  t247 = (v9063 - v8988)
  t248 = (v9087 + v9079)
  t249 = (v9103 + v9061)
  t250 = (v8976 + v8988)
  t251 = (v9110 - v8988)
  t252 = (v9134 - v9097)
  t253 = (v9158 + v9150)
  t254 = (v9118 + v9142)
  t255 = (v9176 - v9142)
  t256 = (v9233 - v9231)
  t257 = (v9243 + v9235)
  t258 = (v9231 + v3610)
  t259 = (v9263 + v9261)
  t260 = (v9298 * v8994)
  t261 = (v9312 + v9304)
  t262 = (v9304 - v9322)
  t263 = (v9334 + v9326)
  t264 = (v9356 + v9348)
  t265 = (v9378 + v9370)
  t266 = (v9300 + v3534)
  t267 = (v9392 + v9010)
  t268 = (v9408 + v9322)
  t269 = (v9448 + v9440)
  t270 = (v9450 + v6790)
  t271 = zext<?>(v9575)
  t272 = (v9576 * v9578)
  t273 = zext<?>(v9584)
  t274 = zext<?>(v9587)
  t275 = concat(extract<63:8>(v9500), 0x0)
  t276 = concat(extract<63:8>(v9500), 0x8)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2050)
  t285 = extract<55:48>(v2050)
  t286 = extract<47:40>(v2050)
  t287 = extract<39:32>(v2050)
  t288 = extract<31:24>(v2050)
  t289 = extract<23:16>(v2050)
  t290 = extract<15:8>(v2050)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2058)
  t299 = extract<55:48>(v2058)
  t300 = extract<47:40>(v2058)
  t301 = extract<39:32>(v2058)
  t302 = extract<31:24>(v2058)
  t303 = extract<23:16>(v2058)
  t304 = extract<15:8>(v2058)
  t305 = extract<63:56>(v2056)
  t306 = extract<55:48>(v2056)
  t307 = extract<47:40>(v2056)
  t308 = extract<39:32>(v2056)
  t309 = extract<31:24>(v2056)
  t310 = extract<23:16>(v2056)
  t311 = extract<15:8>(v2056)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2055)
  t327 = extract<55:48>(v2055)
  t328 = extract<47:40>(v2055)
  t329 = extract<39:32>(v2055)
  t330 = extract<31:24>(v2055)
  t331 = extract<23:16>(v2055)
  t332 = extract<15:8>(v2055)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2403)
  t341 = extract<55:48>(v2403)
  t342 = extract<47:40>(v2403)
  t343 = extract<39:32>(v2403)
  t344 = extract<31:24>(v2403)
  t345 = extract<23:16>(v2403)
  t346 = extract<15:8>(v2403)
  t347 = extract<63:56>(v2059)
  t348 = extract<55:48>(v2059)
  t349 = extract<47:40>(v2059)
  t350 = extract<39:32>(v2059)
  t351 = extract<31:24>(v2059)
  t352 = extract<23:16>(v2059)
  t353 = extract<15:8>(v2059)
  t354 = extract<63:56>(v2049)
  t355 = extract<55:48>(v2049)
  t356 = extract<47:40>(v2049)
  t357 = extract<39:32>(v2049)
  t358 = extract<31:24>(v2049)
  t359 = extract<23:16>(v2049)
  t360 = extract<15:8>(v2049)
  t361 = extract<63:56>(v2792)
  t362 = extract<55:48>(v2792)
  t363 = extract<47:40>(v2792)
  t364 = extract<39:32>(v2792)
  t365 = extract<31:24>(v2792)
  t366 = extract<23:16>(v2792)
  t367 = extract<15:8>(v2792)
  t368 = extract<63:56>(v2824)
  t369 = extract<55:48>(v2824)
  t370 = extract<47:40>(v2824)
  t371 = extract<39:32>(v2824)
  t372 = extract<31:24>(v2824)
  t373 = extract<23:16>(v2824)
  t374 = extract<15:8>(v2824)
  t375 = extract<63:56>(v3182)
  t376 = extract<55:48>(v3182)
  t377 = extract<47:40>(v3182)
  t378 = extract<39:32>(v3182)
  t379 = extract<31:24>(v3182)
  t380 = extract<23:16>(v3182)
  t381 = extract<15:8>(v3182)
  t382 = extract<63:56>(v3014)
  t383 = extract<55:48>(v3014)
  t384 = extract<47:40>(v3014)
  t385 = extract<39:32>(v3014)
  t386 = extract<31:24>(v3014)
  t387 = extract<23:16>(v3014)
  t388 = extract<15:8>(v3014)
  t389 = (v3222 - v3229)
  t390 = (extract<31:0>(v3266) & extract<31:0>(v3340))
  t391 = extract<63:56>(v2805)
  t392 = extract<55:48>(v2805)
  t393 = extract<47:40>(v2805)
  t394 = extract<39:32>(v2805)
  t395 = extract<31:24>(v2805)
  t396 = extract<23:16>(v2805)
  t397 = extract<15:8>(v2805)
  t398 = (extract<31:0>(v3434) & 0xd8f88)
  t399 = (v3418 - v3411)
  t400 = (extract<31:0>(v3464) | v3441)
  t401 = (v3411 - v3404)
  t402 = (extract<31:0>(v3427) + zext<?>(v3476))
  t403 = (v3482 - v3466)
  t404 = (v3491 + 0x6c7c4)
  t405 = extract<63:56>(v3636)
  t406 = extract<55:48>(v3636)
  t407 = extract<47:40>(v3636)
  t408 = extract<39:32>(v3636)
  t409 = extract<31:24>(v3636)
  t410 = extract<23:16>(v3636)
  t411 = extract<15:8>(v3636)
  t412 = extract<63:56>(v3703)
  t413 = extract<55:48>(v3703)
  t414 = extract<47:40>(v3703)
  t415 = extract<39:32>(v3703)
  t416 = extract<31:24>(v3703)
  t417 = extract<23:16>(v3703)
  t418 = extract<15:8>(v3703)
  t419 = extract<63:56>(v3729)
  t420 = extract<55:48>(v3729)
  t421 = extract<47:40>(v3729)
  t422 = extract<39:32>(v3729)
  t423 = extract<31:24>(v3729)
  t424 = extract<23:16>(v3729)
  t425 = extract<15:8>(v3729)
  t426 = extract<63:56>(v3742)
  t427 = extract<55:48>(v3742)
  t428 = extract<47:40>(v3742)
  t429 = extract<39:32>(v3742)
  t430 = extract<31:24>(v3742)
  t431 = extract<23:16>(v3742)
  t432 = extract<15:8>(v3742)
  t433 = extract<63:56>(v3755)
  t434 = extract<55:48>(v3755)
  t435 = extract<47:40>(v3755)
  t436 = extract<39:32>(v3755)
  t437 = extract<31:24>(v3755)
  t438 = extract<23:16>(v3755)
  t439 = extract<15:8>(v3755)
  t440 = extract<63:56>(v3516)
  t441 = extract<55:48>(v3516)
  t442 = extract<47:40>(v3516)
  t443 = extract<39:32>(v3516)
  t444 = extract<31:24>(v3516)
  t445 = extract<23:16>(v3516)
  t446 = extract<15:8>(v3516)
  t447 = extract<63:56>(v3350)
  t448 = extract<55:48>(v3350)
  t449 = extract<47:40>(v3350)
  t450 = extract<39:32>(v3350)
  t451 = extract<31:24>(v3342)
  t452 = extract<23:16>(v3342)
  t453 = extract<15:8>(v3342)
  t454 = extract<63:56>(v3912)
  t455 = extract<55:48>(v3912)
  t456 = extract<47:40>(v3912)
  t457 = extract<39:32>(v3912)
  t458 = extract<31:24>(v3912)
  t459 = extract<23:16>(v3912)
  t460 = extract<15:8>(v3912)
  t461 = extract<63:56>(v3933)
  t462 = extract<55:48>(v3933)
  t463 = extract<47:40>(v3933)
  t464 = extract<39:32>(v3933)
  t465 = extract<31:24>(v3933)
  t466 = extract<23:16>(v3933)
  t467 = extract<15:8>(v3933)
  t468 = extract<63:56>(v3952)
  t469 = extract<55:48>(v3952)
  t470 = extract<47:40>(v3952)
  t471 = extract<39:32>(v3952)
  t472 = extract<31:24>(v3952)
  t473 = extract<23:16>(v3952)
  t474 = extract<15:8>(v3952)
  t475 = extract<7:0>(v3729)
  t476 = extract<15:0>(v3729)
  t477 = extract<63:56>(v3768)
  t478 = extract<55:48>(v3768)
  t479 = extract<47:40>(v3768)
  t480 = extract<39:32>(v3768)
  t481 = extract<31:24>(v3768)
  t482 = extract<23:16>(v3768)
  t483 = extract<15:8>(v3768)
  t484 = extract<63:56>(v4103)
  t485 = extract<55:48>(v4103)
  t486 = extract<47:40>(v4103)
  t487 = extract<39:32>(v4103)
  t488 = extract<31:24>(v4103)
  t489 = extract<23:16>(v4103)
  t490 = extract<15:8>(v4103)
  t491 = extract<63:56>(v4120)
  t492 = extract<55:48>(v4120)
  t493 = extract<47:40>(v4120)
  t494 = extract<39:32>(v4120)
  t495 = extract<31:24>(v4120)
  t496 = extract<23:16>(v4120)
  t497 = extract<15:8>(v4120)
  t498 = extract<63:56>(v4137)
  t499 = extract<55:48>(v4137)
  t500 = extract<47:40>(v4137)
  t501 = extract<39:32>(v4137)
  t502 = extract<31:24>(v4137)
  t503 = extract<23:16>(v4137)
  t504 = extract<15:8>(v4137)
  t505 = extract<63:56>(v4156)
  t506 = extract<55:48>(v4156)
  t507 = extract<47:40>(v4156)
  t508 = extract<39:32>(v4156)
  t509 = extract<31:24>(v4156)
  t510 = extract<23:16>(v4156)
  t511 = extract<15:8>(v4156)
  t512 = extract<63:56>(v5135)
  t513 = extract<55:48>(v5135)
  t514 = extract<47:40>(v5135)
  t515 = extract<39:32>(v5135)
  t516 = extract<31:24>(v5135)
  t517 = extract<23:16>(v5135)
  t518 = extract<15:8>(v5135)
  t519 = (v6385 - v6392)
  t520 = (v6482 - v6489)
  t521 = (v6575 - v6582)
  t522 = extract<31:0>(v6499)
  t523 = ((((v6497 == 1) ? 0x1 : 0x0) & ((v6400 == 1) ? 0x1 : 0x0)) & ((v6590 == 1) ? 0x1 : 0x0))
  t524 = zext<?>(v6764)
  t525 = extract<63:56>(v6790)
  t526 = extract<55:48>(v6790)
  t527 = extract<47:40>(v6790)
  t528 = extract<39:32>(v6790)
  t529 = extract<31:24>(v6790)
  t530 = extract<23:16>(v6790)
  t531 = extract<15:8>(v6790)
  t532 = extract<63:56>(v7121)
  t533 = extract<55:48>(v7121)
  t534 = extract<47:40>(v7121)
  t535 = extract<39:32>(v7121)
  t536 = extract<31:24>(v7121)
  t537 = extract<23:16>(v7121)
  t538 = extract<15:8>(v7121)
  t539 = ((((v6497 == 1) ? 0x1 : 0x0) & ((v6590 == 1) ? 0x1 : 0x0)) & ((v6400 == 1) ? 0x1 : 0x0))
  t540 = zext<?>(v7257)
  t541 = (v7258 | 0x85088305)
  t542 = extract<63:56>(v7301)
  t543 = extract<55:48>(v7301)
  t544 = extract<47:40>(v7301)
  t545 = extract<39:32>(v7301)
  t546 = extract<31:24>(v7301)
  t547 = extract<23:16>(v7301)
  t548 = extract<15:8>(v7301)
  t549 = extract<63:56>(v7690)
  t550 = extract<55:48>(v7690)
  t551 = extract<47:40>(v7690)
  t552 = extract<39:32>(v7690)
  t553 = extract<31:24>(v7690)
  t554 = extract<23:16>(v7690)
  t555 = extract<15:8>(v7690)
  t556 = extract<63:56>(v7818)
  t557 = extract<55:48>(v7818)
  t558 = extract<47:40>(v7818)
  t559 = extract<39:32>(v7818)
  t560 = extract<31:24>(v7818)
  t561 = extract<23:16>(v7818)
  t562 = extract<15:8>(v7818)
  t563 = extract<63:56>(v7958)
  t564 = extract<55:48>(v7958)
  t565 = extract<47:40>(v7958)
  t566 = extract<39:32>(v7958)
  t567 = extract<31:24>(v7958)
  t568 = extract<23:16>(v7958)
  t569 = extract<15:8>(v7958)
  t570 = extract<31:0>(v8127)
  t571 = (v8154 & 0xfffffff)
  t572 = (v8137 & 0xfffffff)
  t573 = extract<31:0>(v8195)
  t574 = (v8202 & 0xfffffff)
  t575 = -(v8167)
  t576 = (v8213 & 0xfffffff)
  t577 = -(extract<31:0>(v8256))
  t578 = (0xfffffff & v8284)
  t579 = (v8293 - v8268)
  t580 = extract<63:56>(v8436)
  t581 = extract<55:48>(v8436)
  t582 = extract<47:40>(v8436)
  t583 = extract<39:32>(v8436)
  t584 = extract<31:24>(v8436)
  t585 = extract<23:16>(v8436)
  t586 = extract<15:8>(v8436)
  t587 = extract<63:56>(v8449)
  t588 = extract<55:48>(v8449)
  t589 = extract<47:40>(v8449)
  t590 = extract<39:32>(v8449)
  t591 = extract<31:24>(v8449)
  t592 = extract<23:16>(v8449)
  t593 = extract<15:8>(v8449)
  t594 = extract<63:56>(v8488)
  t595 = extract<55:48>(v8488)
  t596 = extract<47:40>(v8488)
  t597 = extract<39:32>(v8488)
  t598 = extract<31:24>(v8488)
  t599 = extract<23:16>(v8488)
  t600 = extract<15:8>(v8488)
  t601 = extract<63:56>(v8501)
  t602 = extract<55:48>(v8501)
  t603 = extract<47:40>(v8501)
  t604 = extract<39:32>(v8501)
  t605 = extract<31:24>(v8501)
  t606 = extract<23:16>(v8501)
  t607 = extract<15:8>(v8501)
  t608 = extract<63:56>(v8540)
  t609 = extract<55:48>(v8540)
  t610 = extract<47:40>(v8540)
  t611 = extract<39:32>(v8540)
  t612 = extract<31:24>(v8540)
  t613 = extract<23:16>(v8540)
  t614 = extract<15:8>(v8540)
  t615 = (v8216 + extract<31:0>(v8256))
  t616 = -(v8581)
  t617 = (v8590 & 0xfffffff)
  t618 = extract<31:0>(v8622)
  t619 = (extract<7:0>(v8317) + extract<7:0>((zext<16>(((((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) & ((v8604 == 1) ? 0x1 : 0x0)) | (((~(v8428) & ~(v8432)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8317))) * 0x4b)))
  t620 = zext<?>(v8674)
  t621 = extract<63:56>(v8747)
  t622 = extract<55:48>(v8747)
  t623 = extract<47:40>(v8747)
  t624 = extract<39:32>(v8747)
  t625 = extract<31:24>(v8747)
  t626 = extract<23:16>(v8747)
  t627 = extract<15:8>(v8747)
  t628 = extract<63:56>(v8844)
  t629 = extract<55:48>(v8844)
  t630 = extract<47:40>(v8844)
  t631 = extract<39:32>(v8844)
  t632 = extract<31:24>(v8844)
  t633 = extract<23:16>(v8844)
  t634 = extract<15:8>(v8844)
  t635 = extract<63:56>(v8879)
  t636 = extract<55:48>(v8879)
  t637 = extract<47:40>(v8879)
  t638 = extract<39:32>(v8879)
  t639 = extract<31:24>(v8879)
  t640 = extract<23:16>(v8879)
  t641 = extract<15:8>(v8879)
  t642 = extract<63:56>(v8955)
  t643 = extract<55:48>(v8955)
  t644 = extract<47:40>(v8955)
  t645 = extract<39:32>(v8955)
  t646 = extract<31:24>(v8955)
  t647 = extract<23:16>(v8955)
  t648 = extract<15:8>(v8955)
  t649 = extract<63:56>(v9212)
  t650 = extract<55:48>(v9212)
  t651 = extract<47:40>(v9212)
  t652 = extract<39:32>(v9212)
  t653 = extract<31:24>(v9212)
  t654 = extract<23:16>(v9212)
  t655 = extract<15:8>(v9212)
  t656 = extract<63:56>(v9279)
  t657 = extract<55:48>(v9279)
  t658 = extract<47:40>(v9279)
  t659 = extract<39:32>(v9279)
  t660 = extract<31:24>(v9279)
  t661 = extract<23:16>(v9279)
  t662 = extract<15:8>(v9279)
  t663 = extract<7:0>(v9550)
  t664 = zext<?>(v9574)
  t665 = zext<?>(v9580)
  t666 = concat(v9580, v9580)
  t667 = (v9500 - 0x40)
  t668 = (v9500 - 0x320)
  t669 = extract<63:56>(v9546)
  t670 = extract<55:48>(v9546)
  t671 = extract<47:40>(v9546)
  t672 = extract<39:32>(v9546)
  t673 = extract<31:24>(v9546)
  t674 = extract<23:16>(v9546)
  t675 = extract<15:8>(v9546)
  t676 = extract<63:56>(v9500)
  t677 = extract<55:48>(v9500)
  t678 = extract<47:40>(v9500)
  t679 = extract<39:32>(v9500)
  t680 = extract<31:24>(v9500)
  t681 = extract<23:16>(v9500)
  t682 = extract<15:8>(v9500)
  t683 = extract<63:56>(v9580)
  t684 = extract<55:48>(v9580)
  t685 = extract<47:40>(v9580)
  t686 = extract<39:32>(v9580)
  t687 = extract<31:24>(v9580)
  t688 = extract<23:16>(v9580)
  t689 = extract<15:8>(v9580)
  t690 = extract<63:56>(v9494)
  t691 = extract<55:48>(v9494)
  t692 = extract<47:40>(v9494)
  t693 = extract<39:32>(v9494)
  t694 = extract<31:24>(v9494)
  t695 = extract<23:16>(v9494)
  t696 = extract<15:8>(v9494)
  t697 = extract<63:56>(v9572)
  t698 = extract<55:48>(v9572)
  t699 = extract<47:40>(v9572)
  t700 = extract<39:32>(v9572)
  t701 = extract<31:24>(v9572)
  t702 = extract<23:16>(v9572)
  t703 = extract<15:8>(v9572)
  t704 = extract<63:56>(v9544)
  t705 = extract<55:48>(v9544)
  t706 = extract<47:40>(v9544)
  t707 = extract<39:32>(v9544)
  t708 = extract<31:24>(v9544)
  t709 = extract<23:16>(v9544)
  t710 = extract<15:8>(v9544)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a38586: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420b0092: mov rbp, rsp
    rbp = v2770;

    // 0x1420b009c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1420b00a5: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1420b00ad: mov rsi, r12
    rsi = v2673;

    // 0x1420b00be: mov rax, r12
    rax = v2820;

    // 0x1420b00c1: sub rax, rcx
    rax = t1;

    // 0x1420b00c8: mov r14, qword ptr [rsi + 0x198]
    r14 = v2731;

    // 0x1420b0129: mov r13, rdi
    r13 = v2952;

    // 0x1420b013d: mov r8, rdx
    r8 = v2805;

    // 0x1420b0140: xor r8, rdi
    r8 = t2;

    // 0x1420b0143: imul r8, rdi
    r8 = t3;

    // 0x1420b0147: mov rcx, r8
    rcx = v2978;

    // 0x1420b014a: shr rcx, 0x3c
    rcx = t4;

    // 0x1420b014e: mov rax, r8
    rax = v2978;

    // 0x1420b0151: shr rax, 0x20
    rax = t5;

    // 0x1420b0155: shr rax, cl
    rax = t6;

    // 0x1420b0158: xor rax, r8
    rax = t7;

    // 0x1420b015b: imul rax, rdi
    rax = t8;

    // 0x1420b0169: mov r10, rdx
    r10 = v2805;

    // 0x1420b016c: xor r10, r9
    r10 = t9;

    // 0x1420b016f: imul r10, r9
    r10 = t10;

    // 0x1420b0173: mov rcx, r10
    rcx = v3029;

    // 0x1420b0176: shr rcx, 0x3c
    rcx = t11;

    // 0x1420b017a: mov rdi, r10
    rdi = v3029;

    // 0x1420b017d: shr rdi, 0x20
    rdi = t12;

    // 0x1420b0181: shr rdi, cl
    rdi = t13;

    // 0x1420b018e: mov rbx, rdx
    rbx = v2805;

    // 0x1420b0191: xor rbx, r11
    rbx = t14;

    // 0x1420b0194: imul rbx, r11
    rbx = t15;

    // 0x1420b0198: mov rcx, rbx
    rcx = v3069;

    // 0x1420b019b: shr rcx, 0x3c
    rcx = t16;

    // 0x1420b019f: mov r8, rbx
    r8 = v3069;

    // 0x1420b01a2: shr r8, 0x20
    r8 = t17;

    // 0x1420b01a6: shr r8, cl
    r8 = t18;

    // 0x1420b01a9: xor rdi, r10
    rdi = t19;

    // 0x1420b01ac: imul rdi, r9
    rdi = t20;

    // 0x1420b01b0: xor r8, rbx
    r8 = t21;

    // 0x1420b01b3: imul r8, r11
    r8 = t22;

    // 0x1420b01c1: mov r10, rdx
    r10 = v2805;

    // 0x1420b01c4: xor r10, r9
    r10 = t23;

    // 0x1420b01c7: imul r10, r9
    r10 = t24;

    // 0x1420b01cb: mov rcx, r10
    rcx = v3131;

    // 0x1420b01ce: shr rcx, 0x3c
    rcx = t25;

    // 0x1420b01d2: mov r11, r10
    r11 = v3131;

    // 0x1420b01d5: shr r11, 0x20
    r11 = t26;

    // 0x1420b01d9: shr r11, cl
    r11 = t27;

    // 0x1420b01dc: xor r11, r10
    r11 = t28;

    // 0x1420b01df: imul r11, r9
    r11 = t29;

    // 0x1420b01e3: mov rcx, r13
    rcx = v2954;

    // 0x1420b01e6: or rcx, r15
    rcx = v2892;

    // 0x1420b01e9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2824;

    // 0x1420b01ed: imul rsi, rcx
    rsi = v3180;

    // 0x1420b01f9: xor rdi, rax
    rdi = t30;

    // 0x1420b01fc: xor r8, rax
    r8 = t31;

    // 0x1420b01ff: xor r11, rax
    r11 = t32;

    // 0x1420b0214: setne sil
    rsi = t33;

    // 0x1420b021c: sete r10b
    r10 = t34;

    // 0x1420b022c: xor r9, r8
    r9 = t35;

    // 0x1420b022f: setne sil
    rsi = t36;

    // 0x1420b0246: xor r8, rdi
    r8 = t37;

    // 0x1420b0249: setne sil
    rsi = t38;

    // 0x1420b0256: or r8, r9
    r8 = t39;

    // 0x1420b0259: sete dil
    rdi = t40;

    // 0x1420b025d: and r10d, edi
    r10 = t41;

    // 0x1420b0260: mov r11, r10
    r11 = v3343;

    // 0x1420b026d: mov r9, rdx
    r9 = v2805;

    // 0x1420b0270: and r9, rdi
    r9 = t42;

    // 0x1420b0273: add r9, r9
    r9 = t43;

    // 0x1420b0276: add rdi, rdx
    rdi = t44;

    // 0x1420b027d: mov r8, rdi
    r8 = v3371;

    // 0x1420b0280: sub rdi, r9
    rdi = t45;

    // 0x1420b028d: mov r10, rdx
    r10 = v2805;

    // 0x1420b0290: and r10, r9
    r10 = t46;

    // 0x1420b0293: and r8, r9
    r8 = t47;

    // 0x1420b0296: and rdi, r9
    rdi = t48;

    // 0x1420b0299: mov r13, rdx
    r13 = v2805;

    // 0x1420b029c: shr r13, 0x29
    r13 = t49;

    // 0x1420b02a0: shr rdx, 0x28
    rdx = t50;

    // 0x1420b02a4: and edx, 0xd8f88
    rdx = t51;

    // 0x1420b02af: seta bl
    rbx = t52;

    // 0x1420b02b2: or ebx, edx
    rbx = t53;

    // 0x1420b02b7: adc r13d, 0
    r13 = t54;

    // 0x1420b02bb: sub r13d, ebx
    r13 = t55;

    // 0x1420b02be: add r13d, 0x6c7c4
    r13 = t56;

    // 0x1420b02c5: shl r13, 0x29
    r13 = t57;

    // 0x1420b02c9: or r13, rdi
    r13 = t58;

    // 0x1420b02d9: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x1420b02e0: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2390;

    // 0x1420b02e7: mov rdi, r12
    rdi = v2820;

    // 0x1420b02ed: mov r8, rdi
    r8 = v3538;

    // 0x1420b0300: imul r10, rcx
    r10 = v3558;

    // 0x1420b031c: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x1420b0331: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x1420b0352: mov r15, qword ptr [rax + 0xa8]
    r15 = v2315;

    // 0x1420b0375: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x1420b0383: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x1420b0391: mov rsi, qword ptr [rax + 0x100]
    rsi = v2055;

    // 0x1420b039f: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1420b03ad: mov r8, qword ptr [rax + 0x158]
    r8 = v2059;

    // 0x1420b03bb: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x1420b03c2: mov rax, qword ptr [rax + 8]
    rax = v2048;

    // 0x1420b03c6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x1420b03ca: mov r10, qword ptr [rbp - 0x10]
    r10 = v3182;

    // 0x1420b0408: imul r9, rcx
    r9 = v3823;

    // 0x1420b0422: mov rcx, r12
    rcx = v3860;

    // 0x1420b0439: mov r10, r13
    r10 = v3516;

    // 0x1420b0443: imul r10, r11
    r10 = t59;

    // 0x1420b0458: imul rcx, r10
    rcx = t60;

    // 0x1420b045c: sub rcx, r13
    rcx = t61;

    // 0x1420b0466: add rax, rcx
    rax = t62;

    // 0x1420b0486: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2862;

    // 0x1420b048d: or rcx, rax
    rcx = v3988;

    // 0x1420b0497: add rdi, r9
    rdi = v4014;

    // 0x1420b04c3: mov rdi, r12
    rdi = v3860;

    // 0x1420b04dd: add rdx, r9
    rdx = v4074;

    // 0x1420b04e0: mov r9, r11
    r9 = v3350;

    // 0x1420b04ea: imul r9, r8
    r9 = t63;

    // 0x1420b04ff: imul rdi, r9
    rdi = t64;

    // 0x1420b050a: mov r9, rdi
    r9 = v4120;

    // 0x1420b050d: sub r9, r8
    r9 = t65;

    // 0x1420b0517: add r10, r9
    r10 = v4137;

    // 0x1420b0580: mov rdi, r12
    rdi = v3860;

    // 0x1420b059a: add rdx, r9
    rdx = v4302;

    // 0x1420b05b9: mov rdi, r12
    rdi = v3860;

    // 0x1420b05d3: add rdx, r9
    rdx = v4372;

    // 0x1420b05f2: mov rdx, r12
    rdx = v3860;

    // 0x1420b060c: add r10, rdi
    r10 = v4442;

    // 0x1420b061c: mov rdi, r12
    rdi = v3860;

    // 0x1420b0636: add rdx, r9
    rdx = v4491;

    // 0x1420b0646: mov rdi, r12
    rdi = v3860;

    // 0x1420b0660: add rax, r9
    rax = v4540;

    // 0x1420b0674: mov rdi, r12
    rdi = v3860;

    // 0x1420b068e: add rax, rbx
    rax = v4600;

    // 0x1420b06a2: mov rdi, r12
    rdi = v3860;

    // 0x1420b06bc: add rax, rbx
    rax = v4660;

    // 0x1420b06ee: add rax, rdi
    rax = v4718;

    // 0x1420b0702: mov r11, r14
    r11 = v2843;

    // 0x1420b0725: mov r8, qword ptr [rbp - 0x60]
    r8 = v2922;

    // 0x1420b0729: imul r9, r8
    r9 = v4786;

    // 0x1420b074d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2892;

    // 0x1420b0751: imul rcx, rsi
    rcx = v4827;

    // 0x1420b077b: mov r12, qword ptr [rbp - 0x28]
    r12 = v3988;

    // 0x1420b0783: add r9, rdi
    r9 = v4884;

    // 0x1420b07b7: imul rax, r8
    rax = v4945;

    // 0x1420b07bb: mov r15, r8
    r15 = v4794;

    // 0x1420b07de: imul rdi, rsi
    rdi = v4986;

    // 0x1420b081d: add rcx, rbx
    rcx = v5051;

    // 0x1420b0831: mov r12, qword ptr [rbp - 0x50]
    r12 = v2805;

    // 0x1420b0835: mov rdi, r12
    rdi = v5084;

    // 0x1420b0838: xor rdi, rax
    rdi = t66;

    // 0x1420b083b: imul rdi, rax
    rdi = t67;

    // 0x1420b083f: mov rcx, rdi
    rcx = v5095;

    // 0x1420b0842: shr rcx, 0x3c
    rcx = t68;

    // 0x1420b0846: mov rsi, rdi
    rsi = v5095;

    // 0x1420b0849: shr rsi, 0x20
    rsi = t69;

    // 0x1420b084d: shr rsi, cl
    rsi = t70;

    // 0x1420b0850: xor rsi, rdi
    rsi = t71;

    // 0x1420b0853: imul rsi, rax
    rsi = t72;

    // 0x1420b0857: xor rsi, qword ptr [rbp - 0x18]
    rsi = t73;

    // 0x1420b085b: mov r9, rsi
    r9 = v5135;

    // 0x1420b086f: mov r8, qword ptr [rbp - 0x10]
    r8 = v3791;

    // 0x1420b0873: mov rax, r8
    rax = v5157;

    // 0x1420b0876: xor rax, rsi
    rax = v5155;

    // 0x1420b087d: mov rcx, rax
    rcx = v5168;

    // 0x1420b0884: mov rbx, rax
    rbx = v5168;

    // 0x1420b088b: shr rbx, cl
    rbx = v5183;

    // 0x1420b089b: mov r14, r8
    r14 = v5157;

    // 0x1420b089e: xor r14, rdi
    r14 = v5204;

    // 0x1420b08a5: mov rcx, r14
    rcx = v5215;

    // 0x1420b08ac: mov rax, r14
    rax = v5215;

    // 0x1420b08cb: add rdi, r9
    rdi = t74;

    // 0x1420b08ce: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t75;

    // 0x1420b08d9: mov r13, r11
    r13 = v4758;

    // 0x1420b08dc: mov r9, r15
    r9 = v4957;

    // 0x1420b08f3: sub rsi, rdi
    rsi = t76;

    // 0x1420b08f6: imul rsi, rcx
    rsi = v5299;

    // 0x1420b0911: mov r11, r14
    r11 = v5335;

    // 0x1420b0925: mov r14, r8
    r14 = v5157;

    // 0x1420b0928: xor r14, rbx
    r14 = v5350;

    // 0x1420b092f: mov rcx, r14
    rcx = v5361;

    // 0x1420b0936: mov r15, r14
    r15 = v5361;

    // 0x1420b0979: mov rbx, r8
    rbx = v5157;

    // 0x1420b097c: xor rbx, r10
    rbx = v5445;

    // 0x1420b0983: mov rcx, rbx
    rcx = v5456;

    // 0x1420b098a: mov r14, rbx
    r14 = v5456;

    // 0x1420b09da: mov r14, r8
    r14 = v5157;

    // 0x1420b09dd: xor r14, rdx
    r14 = v5568;

    // 0x1420b09e4: mov rcx, r14
    rcx = v5579;

    // 0x1420b09eb: mov r15, r14
    r15 = v5579;

    // 0x1420b09ff: add rsi, rdi
    rsi = t77;

    // 0x1420b0a02: sub r15, rsi
    r15 = t78;

    // 0x1420b0a0f: add r8, r15
    r8 = t79;

    // 0x1420b0a23: add r8, rsi
    r8 = v5626;

    // 0x1420b0a30: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3716;

    // 0x1420b0a37: mov rdi, rdx
    rdi = v5686;

    // 0x1420b0a3a: xor rdi, rsi
    rdi = v5684;

    // 0x1420b0a41: mov rcx, rdi
    rcx = v5697;

    // 0x1420b0a48: mov rax, rdi
    rax = v5697;

    // 0x1420b0a5f: mov r14, rdx
    r14 = v5686;

    // 0x1420b0a62: mov r15, rdx
    r15 = v5686;

    // 0x1420b0a65: xor r14, rdi
    r14 = v5733;

    // 0x1420b0a6c: mov rcx, r14
    rcx = v5746;

    // 0x1420b0a73: mov r10, r14
    r10 = v5746;

    // 0x1420b0a88: mov r11, r13
    r11 = v5275;

    // 0x1420b0a95: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2892;

    // 0x1420b0aa6: sub r9, r8
    r9 = t80;

    // 0x1420b0ab0: imul r9, rcx
    r9 = v5816;

    // 0x1420b0ad6: mov rdx, rdi
    rdx = v5885;

    // 0x1420b0ae7: mov rdi, r15
    rdi = v5737;

    // 0x1420b0aea: xor rdi, rax
    rdi = v5900;

    // 0x1420b0af1: mov rcx, rdi
    rcx = v5911;

    // 0x1420b0af8: mov r14, rdi
    r14 = v5911;

    // 0x1420b0b35: mov rdi, r15
    rdi = v5737;

    // 0x1420b0b38: xor rdi, rax
    rdi = v5994;

    // 0x1420b0b3f: mov rcx, rdi
    rcx = v6005;

    // 0x1420b0b46: mov r14, rdi
    r14 = v6005;

    // 0x1420b0b90: xor r15, r14
    r15 = v6114;

    // 0x1420b0b97: mov rcx, r15
    rcx = v6123;

    // 0x1420b0b9e: mov rax, r15
    rax = v6123;

    // 0x1420b0bb9: mov rcx, rax
    rcx = v6163;

    // 0x1420b0bbc: sub rcx, r8
    rcx = t81;

    // 0x1420b0bbf: sub rcx, r9
    rcx = t82;

    // 0x1420b0bcc: add r10, rcx
    r10 = t83;

    // 0x1420b0bd9: mov rax, r12
    rax = v5084;

    // 0x1420b0bdc: xor r12, r15
    r12 = t84;

    // 0x1420b0bdf: imul r12, r15
    r12 = t85;

    // 0x1420b0be3: mov rcx, r12
    rcx = v6220;

    // 0x1420b0be6: shr rcx, 0x3c
    rcx = t86;

    // 0x1420b0bea: mov r14, r12
    r14 = v6220;

    // 0x1420b0bed: shr r14, 0x20
    r14 = t87;

    // 0x1420b0bf1: shr r14, cl
    r14 = t88;

    // 0x1420b0bfe: mov r13, rax
    r13 = v6211;

    // 0x1420b0c01: mov rdi, rax
    rdi = v6211;

    // 0x1420b0c04: xor r13, rsi
    r13 = t89;

    // 0x1420b0c07: imul r13, rsi
    r13 = t90;

    // 0x1420b0c0b: mov rcx, r13
    rcx = v6262;

    // 0x1420b0c0e: shr rcx, 0x3c
    rcx = t91;

    // 0x1420b0c12: mov rax, r13
    rax = v6262;

    // 0x1420b0c15: shr rax, 0x20
    rax = t92;

    // 0x1420b0c19: shr rax, cl
    rax = t93;

    // 0x1420b0c1c: xor r14, r12
    r14 = t94;

    // 0x1420b0c1f: imul r14, r15
    r14 = t95;

    // 0x1420b0c23: xor rax, r13
    rax = t96;

    // 0x1420b0c26: imul rax, rsi
    rax = t97;

    // 0x1420b0c3a: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3988;

    // 0x1420b0c43: lea r15, [r9 + r10]
    r15 = v5837;

    // 0x1420b0c47: add r15, r8
    r15 = t98;

    // 0x1420b0c54: sub rdx, r15
    rdx = t99;

    // 0x1420b0c62: xor r14, rax
    r14 = t100;

    // 0x1420b0c80: mov r13, rdi
    r13 = v6253;

    // 0x1420b0c83: mov r14, rdi
    r14 = v6253;

    // 0x1420b0c86: xor r14, rsi
    r14 = t101;

    // 0x1420b0c89: imul r14, rsi
    r14 = t102;

    // 0x1420b0c8d: mov rcx, r14
    rcx = v6419;

    // 0x1420b0c90: shr rcx, 0x3c
    rcx = t103;

    // 0x1420b0c94: mov r12, r14
    r12 = v6419;

    // 0x1420b0c97: shr r12, 0x20
    r12 = t104;

    // 0x1420b0c9b: shr r12, cl
    r12 = t105;

    // 0x1420b0ca8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4548;

    // 0x1420b0cb1: xor r12, r14
    r12 = t106;

    // 0x1420b0cb4: imul r12, rsi
    r12 = t107;

    // 0x1420b0cb8: xor r12, rax
    r12 = t108;

    // 0x1420b0cc8: sete r11b
    r11 = t109;

    // 0x1420b0cd6: mov r14, r13
    r14 = v6408;

    // 0x1420b0cd9: xor r14, rsi
    r14 = t110;

    // 0x1420b0cdc: imul r14, rsi
    r14 = t111;

    // 0x1420b0ce0: mov rcx, r14
    rcx = v6512;

    // 0x1420b0ce3: shr rcx, 0x3c
    rcx = t112;

    // 0x1420b0ce7: mov r12, r14
    r12 = v6512;

    // 0x1420b0cea: shr r12, 0x20
    r12 = t113;

    // 0x1420b0cee: shr r12, cl
    r12 = t114;

    // 0x1420b0cfb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4608;

    // 0x1420b0d04: xor r12, r14
    r12 = t115;

    // 0x1420b0d07: imul r12, rsi
    r12 = t116;

    // 0x1420b0d0b: xor r12, rax
    r12 = t117;

    // 0x1420b0d1b: sete r14b
    r14 = t118;

    // 0x1420b0d2d: mov r12, r13
    r12 = v6408;

    // 0x1420b0d30: xor r12, rsi
    r12 = t119;

    // 0x1420b0d33: imul r12, rsi
    r12 = t120;

    // 0x1420b0d37: mov rcx, r12
    rcx = v6609;

    // 0x1420b0d3a: shr rcx, 0x3c
    rcx = t121;

    // 0x1420b0d3e: mov r13, r12
    r13 = v6609;

    // 0x1420b0d41: shr r13, 0x20
    r13 = t122;

    // 0x1420b0d45: shr r13, cl
    r13 = t123;

    // 0x1420b0d52: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4668;

    // 0x1420b0d5b: xor r13, r12
    r13 = t124;

    // 0x1420b0d5e: imul r13, rsi
    r13 = t125;

    // 0x1420b0d62: xor r13, rax
    r13 = t126;

    // 0x1420b0d65: sub r13, r8
    r13 = t127;

    // 0x1420b0d68: sub r13, r9
    r13 = t128;

    // 0x1420b0d6b: sub r13, r10
    r13 = v6687;

    // 0x1420b0d6e: sub r13, rdx
    r13 = v6695;

    // 0x1420b0d7b: add rax, r13
    rax = t129;

    // 0x1420b0d7e: add r15, qword ptr [rbp - 0x110]
    r15 = t130;

    // 0x1420b0d85: add r15, rdx
    r15 = v6721;

    // 0x1420b0d92: add rdx, r15
    rdx = t131;

    // 0x1420b0d95: mov ecx, r11d
    rcx = t132;

    // 0x1420b0d98: and cl, byte ptr [rbp - 0x40]
    rcx = t133;

    // 0x1420b0d9b: and cl, r14b
    rcx = t134;

    // 0x1420b0d9e: movzx r14d, cl
    r14 = t135;

    // 0x1420b0dad: add rdx, rax
    rdx = v6739;

    // 0x1420b0dbe: imul rax, qword ptr [rbp - 0x130]
    rax = t136;

    // 0x1420b0dc6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5275;

    // 0x1420b0dd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3791;

    // 0x1420b0ddc: mov r12, qword ptr [rbp - 0x140]
    r12 = v3933;

    // 0x1420b0de3: add rdx, r12
    rdx = v6843;

    // 0x1420b0de6: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5279;

    // 0x1420b0ded: imul rdx, r13
    rdx = v6845;

    // 0x1420b0df1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3952;

    // 0x1420b0df8: sub r15, rdx
    r15 = t137;

    // 0x1420b0dfb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5654;

    // 0x1420b0e13: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3675;

    // 0x1420b0e1a: lea r10, [r12 + rdi]
    r10 = t138;

    // 0x1420b0e1e: add r8, r10
    r8 = t139;

    // 0x1420b0e21: sub r8, rdx
    r8 = t140;

    // 0x1420b0e24: sub r8, rcx
    r8 = v6896;

    // 0x1420b0e31: add rsi, r8
    rsi = t141;

    // 0x1420b0e42: add r9, r12
    r9 = t142;

    // 0x1420b0e45: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6914;

    // 0x1420b0e4a: sub r9, rdx
    r9 = t143;

    // 0x1420b0e4d: sub r9, rcx
    r9 = v6940;

    // 0x1420b0e50: sub r9, rsi
    r9 = t144;

    // 0x1420b0e5d: add r8, r9
    r8 = t145;

    // 0x1420b0e6d: add r9, r10
    r9 = t146;

    // 0x1420b0e70: add rax, qword ptr [rbp - 0x68]
    rax = t147;

    // 0x1420b0e74: add rax, rdx
    rax = t148;

    // 0x1420b0e77: sub r9, rdx
    r9 = t149;

    // 0x1420b0e7a: sub r9, rcx
    r9 = v7007;

    // 0x1420b0e7d: add rcx, rsi
    rcx = v6936;

    // 0x1420b0e80: sub r9, rsi
    r9 = t150;

    // 0x1420b0e83: mov r12, qword ptr [rbp - 0xd8]
    r12 = v6315;

    // 0x1420b0e8e: sub r9, r8
    r9 = v7031;

    // 0x1420b0e9b: add rdx, r9
    rdx = t151;

    // 0x1420b0e9e: add rax, rcx
    rax = t152;

    // 0x1420b0ea1: mov rsi, r15
    rsi = v6861;

    // 0x1420b0ea4: sub rsi, rcx
    rsi = t153;

    // 0x1420b0ea7: add rax, r8
    rax = v7063;

    // 0x1420b0eaa: sub rsi, r8
    rsi = v7073;

    // 0x1420b0eb2: add rax, rdx
    rax = v7081;

    // 0x1420b0eb5: sub rsi, rdx
    rsi = v7089;

    // 0x1420b0ebc: add rsi, rax
    rsi = v7101;

    // 0x1420b0ec6: mov rax, qword ptr [rbp - 0x180]
    rax = v3313;

    // 0x1420b0ecd: or rax, qword ptr [rbp - 0x90]
    rax = t154;

    // 0x1420b0ed4: mov r9, qword ptr [rbp - 0x38]
    r9 = v3253;

    // 0x1420b0ed8: or r9, rax
    r9 = t155;

    // 0x1420b0ee4: mov rax, qword ptr [rbp - 0x30]
    rax = v2892;

    // 0x1420b0eec: mov rcx, rbx
    rcx = v6815;

    // 0x1420b0ef1: or r9, rax
    r9 = t156;

    // 0x1420b0f03: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5335;

    // 0x1420b0f0f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5885;

    // 0x1420b0f19: and r11b, byte ptr [rbp - 0x80]
    r11 = t157;

    // 0x1420b0f1d: and r11b, byte ptr [rbp - 0x40]
    r11 = t158;

    // 0x1420b0f21: movzx ebx, r11b
    rbx = t159;

    // 0x1420b0f25: or ebx, ecx
    rbx = t160;

    // 0x1420b0f27: mov r8, rcx
    r8 = v7178;

    // 0x1420b0f2d: mov r10, r13
    r10 = v6853;

    // 0x1420b0f30: or r9, r13
    r9 = t161;

    // 0x1420b0f33: or r9, rbx
    r9 = v7280;

    // 0x1420b0f36: or r9, rdx
    r9 = v7287;

    // 0x1420b0f39: or r9, rdi
    r9 = v7294;

    // 0x1420b0f46: imul rcx, r9
    rcx = t162;

    // 0x1420b0f4a: mov rax, r9
    rax = v7301;

    // 0x1420b0f5b: mul rdx
    rax = t163;
    rdx = t164;

    // 0x1420b0f5e: add rdx, rcx
    rdx = t165;

    // 0x1420b0f6b: add rax, rcx
    rax = t166;

    // 0x1420b0f78: adc rcx, rdx
    rcx = t167;

    // 0x1420b0f85: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4737;

    // 0x1420b0f91: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3623;

    // 0x1420b0f9c: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3597;

    // 0x1420b0fae: add rdx, rdi
    rdx = v7393;

    // 0x1420b0fb1: add rdx, rcx
    rdx = v7387;

    // 0x1420b0fb8: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3350;

    // 0x1420b0fbf: mov rcx, r11
    rcx = v7440;

    // 0x1420b0fc2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3636;

    // 0x1420b0fc9: imul rcx, rdx
    rcx = t168;

    // 0x1420b0fd7: imul rax, rcx
    rax = t169;

    // 0x1420b0fe5: imul r9, rcx
    r9 = t170;

    // 0x1420b0fe9: add rax, rdx
    rax = t171;

    // 0x1420b0fec: mov rcx, rdx
    rcx = v7444;

    // 0x1420b0fef: mov rdx, r9
    rdx = v7458;

    // 0x1420b0ff2: sub rdx, rcx
    rdx = t172;

    // 0x1420b0ff5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3755;

    // 0x1420b0ffc: add rcx, rdx
    rcx = t173;

    // 0x1420b0fff: imul rcx, r13
    rcx = v7484;

    // 0x1420b1003: sub r9, rcx
    r9 = t174;

    // 0x1420b1006: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5654;

    // 0x1420b100d: mov rsi, r15
    rsi = v7504;

    // 0x1420b101e: mov r14, r8
    r14 = v7269;

    // 0x1420b1024: add rdi, rdx
    rdi = t175;

    // 0x1420b1027: sub rdi, rcx
    rdi = t176;

    // 0x1420b102a: sub rdi, rsi
    rdi = v7531;

    // 0x1420b1037: add r8, rdi
    r8 = t177;

    // 0x1420b1047: add rdi, rdx
    rdi = t178;

    // 0x1420b104a: add rax, rcx
    rax = t179;

    // 0x1420b104d: sub rdi, rcx
    rdi = t180;

    // 0x1420b1050: mov r14, r12
    r14 = v7039;

    // 0x1420b1053: mov rcx, r12
    rcx = v7039;

    // 0x1420b1056: mov r12, qword ptr [rbp - 0x18]
    r12 = v5824;

    // 0x1420b105a: or rcx, r12
    rcx = v7594;

    // 0x1420b1061: imul r8, rcx
    r8 = v7549;

    // 0x1420b1065: sub rdi, rsi
    rdi = v7582;

    // 0x1420b1068: lea rcx, [rsi + r8]
    rcx = v7614;

    // 0x1420b106c: sub rdi, r8
    rdi = t181;

    // 0x1420b1079: add rdx, rdi
    rdx = t182;

    // 0x1420b107c: add rax, rcx
    rax = t183;

    // 0x1420b107f: sub r9, rcx
    r9 = t184;

    // 0x1420b1082: mov r8, qword ptr [rbp - 0x78]
    r8 = v6368;

    // 0x1420b108a: add rax, rdx
    rax = v7646;

    // 0x1420b108d: sub r9, rdx
    r9 = v7654;

    // 0x1420b1090: mov r13, qword ptr [rbp - 0x48]
    r13 = v6768;

    // 0x1420b1098: add r9, rax
    r9 = v7668;

    // 0x1420b10a9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x1420b10ad: imul rax, rdi
    rax = t185;

    // 0x1420b10b1: mov rcx, r11
    rcx = v7440;

    // 0x1420b10b4: imul rcx, rdi
    rcx = t186;

    // 0x1420b10c2: imul rdx, rcx
    rdx = t187;

    // 0x1420b10c6: add rdx, rax
    rdx = t188;

    // 0x1420b10d3: imul rax, rdi
    rax = t189;

    // 0x1420b10e1: imul rdi, rcx
    rdi = t190;

    // 0x1420b10e5: add rdi, rax
    rdi = t191;

    // 0x1420b10e8: or r12, r8
    r12 = v7594;

    // 0x1420b10eb: or r12, r10
    r12 = v7757;

    // 0x1420b10ee: or r14, r13
    r14 = v7684;

    // 0x1420b10f5: or r12, r14
    r12 = v7764;

    // 0x1420b10f8: or r12, r15
    r12 = v7789;

    // 0x1420b10fb: imul rdi, r12
    rdi = v7749;

    // 0x1420b1106: add rdi, rdx
    rdi = t192;

    // 0x1420b111a: mov rax, qword ptr [rbp - 0x38]
    rax = v7301;

    // 0x1420b111e: imul rcx, rax
    rcx = t193;

    // 0x1420b112c: mul rdx
    rax = t194;
    rdx = t195;

    // 0x1420b112f: add rdx, rcx
    rdx = t196;

    // 0x1420b113c: add rax, rcx
    rax = t197;

    // 0x1420b1149: adc rcx, rdx
    rcx = t198;

    // 0x1420b114c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3662;

    // 0x1420b1157: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3649;

    // 0x1420b116c: add rdx, rdi
    rdx = v7888;

    // 0x1420b116f: add rdx, rcx
    rdx = v7882;

    // 0x1420b1179: mov rax, qword ptr [rbp - 0x50]
    rax = v2805;

    // 0x1420b117d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3516;

    // 0x1420b1181: sub rax, rcx
    rax = t199;

    // 0x1420b1184: or r12, r11
    r12 = t200;

    // 0x1420b1187: imul r12, rax
    r12 = t201;

    // 0x1420b118b: add r12, rcx
    r12 = t202;

    // 0x1420b1192: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3690;

    // 0x1420b11aa: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3677;

    // 0x1420b11c4: mov rsi, rdx
    rsi = v8009;

    // 0x1420b11c7: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5275;

    // 0x1420b11dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v2862;

    // 0x1420b11e4: or rax, rdx
    rax = v8027;

    // 0x1420b11e7: or rax, qword ptr [rbp - 0x20]
    rax = v7225;

    // 0x1420b11eb: or rax, rbx
    rax = v7271;

    // 0x1420b11f5: add rdx, rsi
    rdx = v8068;

    // 0x1420b11f8: add rax, qword ptr [rbp - 0x190]
    rax = v4204;

    // 0x1420b120e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3791;

    // 0x1420b1214: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3729;

    // 0x1420b121b: or eax, ecx
    rax = t203;

    // 0x1420b121d: lea r12d, [rdx + rcx]
    r12 = t204;

    // 0x1420b1221: mov r15, rdx
    r15 = v8123;

    // 0x1420b1224: mov edi, r12d
    rdi = t204;

    // 0x1420b122f: mov ebx, ecx
    rbx = t205;

    // 0x1420b1231: mov rsi, rcx
    rsi = v8127;

    // 0x1420b1234: and ebx, edx
    rbx = t206;

    // 0x1420b1236: and edi, edx
    rdi = t207;

    // 0x1420b123b: mov rcx, r15
    rcx = v8140;

    // 0x1420b1242: mov rax, rsi
    rax = v8157;

    // 0x1420b1245: mov r10, rsi
    r10 = v8157;

    // 0x1420b1248: shr rax, 0x1c
    rax = t208;

    // 0x1420b124c: mov r11d, eax
    r11 = t209;

    // 0x1420b124f: and r11d, edx
    r11 = t210;

    // 0x1420b1252: lea r9d, [rcx + rax]
    r9 = t211;

    // 0x1420b1256: or eax, ecx
    rax = t212;

    // 0x1420b1265: seta bl
    rbx = t213;

    // 0x1420b1268: add r9d, esi
    r9 = t211;

    // 0x1420b126b: mov r8d, r9d
    r8 = t211;

    // 0x1420b126e: and r8d, edx
    r8 = t214;

    // 0x1420b1274: sub r9d, ebx
    r9 = t215;

    // 0x1420b1277: and edx, r9d
    rdx = t216;

    // 0x1420b127a: shl r9, 0x1c
    r9 = t217;

    // 0x1420b127e: or r12, r9
    r12 = v8301;

    // 0x1420b1281: mov r9, r10
    r9 = v8193;

    // 0x1420b1284: shr r9, 0x38
    r9 = t218;

    // 0x1420b1293: or r10b, r9b
    r10 = t219;

    // 0x1420b12a4: seta r11b
    r11 = t220;

    // 0x1420b12b2: mov r13, qword ptr [rbp - 0x168]
    r13 = v4898;

    // 0x1420b12b9: mov r14, qword ptr [rbp - 0x160]
    r14 = v5063;

    // 0x1420b12d8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2673;

    // 0x1420b12df: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6790;

    // 0x1420b12e6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7121;

    // 0x1420b12f1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7397;

    // 0x1420b12f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7421;

    // 0x1420b1301: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7690;

    // 0x1420b1309: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7818;

    // 0x1420b1314: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7892;

    // 0x1420b131f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7916;

    // 0x1420b132a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7958;

    // 0x1420b1335: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8104;

    // 0x1420b1340: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8085;

    // 0x1420b134b: seta cl
    rcx = t221;

    // 0x1420b134e: add eax, ebx
    rax = t222;

    // 0x1420b1350: neg eax
    rax = t223;

    // 0x1420b1357: sete al
    rax = t224;

    // 0x1420b135a: and bl, al
    rbx = t225;

    // 0x1420b135c: or bl, cl
    rbx = t226;

    // 0x1420b135e: add bl, r10b
    rbx = t227;

    // 0x1420b1361: mov eax, ebx
    rax = t228;

    // 0x1420b1363: mul dil
    rax = t229;

    // 0x1420b1366: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8324;

    // 0x1420b136a: add cl, r9b
    rcx = t219;

    // 0x1420b136d: add cl, sil
    rcx = t219;

    // 0x1420b1370: mov rdx, rcx
    rdx = v8647;

    // 0x1420b137d: and rcx, r12
    rcx = t230;

    // 0x1420b1380: add dl, al
    rdx = t231;

    // 0x1420b1382: movzx eax, dl
    rax = t232;

    // 0x1420b1385: shl rax, 0x38
    rax = t233;

    // 0x1420b1389: or rcx, rax
    rcx = t234;

    // 0x1420b138c: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v2952;

    // 0x1420b1393: or rdi, qword ptr [rbp - 0x38]
    rdi = v8027;

    // 0x1420b1397: mov r9, qword ptr [rbp - 0x78]
    r9 = v6368;

    // 0x1420b139b: or rdi, r9
    rdi = v8701;

    // 0x1420b139e: or rdi, qword ptr [rbp - 0x18]
    rdi = v5824;

    // 0x1420b13a2: or rdi, qword ptr [rbp - 0x70]
    rdi = v8710;

    // 0x1420b13a6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5654;

    // 0x1420b13ad: or rdi, r8
    rdi = v8717;

    // 0x1420b13b0: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3703;

    // 0x1420b13b7: sub rax, rcx
    rax = t235;

    // 0x1420b13ba: imul rax, rdi
    rax = v8735;

    // 0x1420b13be: add rax, rcx
    rax = t236;

    // 0x1420b13d2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5275;

    // 0x1420b13dc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3716;

    // 0x1420b13f3: imul rdx, qword ptr [rbp - 0x90]
    rdx = v8789;

    // 0x1420b1412: mov rax, qword ptr [rbp - 0xf8]
    rax = v3729;

    // 0x1420b1419: sub rax, rcx
    rax = t237;

    // 0x1420b141c: imul rax, rdi
    rax = v8832;

    // 0x1420b1420: add rax, rcx
    rax = t238;

    // 0x1420b142a: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3742;

    // 0x1420b1431: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3776;

    // 0x1420b1438: sub rax, rcx
    rax = v8863;

    // 0x1420b143b: imul rax, rdi
    rax = v8867;

    // 0x1420b143f: add rax, rcx
    rax = v8875;

    // 0x1420b1449: mov rax, qword ptr [rbp - 0xc8]
    rax = v2862;

    // 0x1420b1450: or rax, r9
    rax = v8701;

    // 0x1420b1453: or rax, qword ptr [rbp - 0x148]
    rax = v5975;

    // 0x1420b1461: or rax, qword ptr [rbp - 0x138]
    rax = v8914;

    // 0x1420b1468: mov r13, qword ptr [rbp - 0x48]
    r13 = v6768;

    // 0x1420b146c: or rax, r13
    rax = v8921;

    // 0x1420b146f: mov rcx, rax
    rcx = v8930;

    // 0x1420b147c: imul rax, rcx
    rax = v8939;

    // 0x1420b148d: imul rcx, qword ptr [rbp - 0x108]
    rcx = v3755;

    // 0x1420b14a6: imul rax, qword ptr [rbp - 0x1b8]
    rax = t239;

    // 0x1420b14ae: add rax, qword ptr [rbp - 0x1c0]
    rax = t240;

    // 0x1420b14b5: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v4156;

    // 0x1420b14bc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5279;

    // 0x1420b14c3: imul r11, rsi
    r11 = v8984;

    // 0x1420b14d1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3350;

    // 0x1420b14d8: imul rdx, r14
    rdx = t241;

    // 0x1420b14e6: add rcx, rdx
    rcx = t242;

    // 0x1420b14e9: imul rcx, rsi
    rcx = v9002;

    // 0x1420b14ed: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v4120;

    // 0x1420b14f4: sub r10, r11
    r10 = t243;

    // 0x1420b14f7: sub rdx, rcx
    rdx = t244;

    // 0x1420b1504: add rsi, rdx
    rsi = t245;

    // 0x1420b1507: mov rdi, r8
    rdi = v8724;

    // 0x1420b151f: mov rbx, qword ptr [rbp - 0x1f0]
    rbx = v4137;

    // 0x1420b1526: add r8, rbx
    r8 = t246;

    // 0x1420b1529: sub r8, r11
    r8 = t247;

    // 0x1420b152c: sub r8, rdi
    r8 = v9071;

    // 0x1420b1539: add r9, r8
    r9 = t248;

    // 0x1420b153c: imul r9, qword ptr [rbp - 0x30]
    r9 = v9089;

    // 0x1420b154e: add r8, rbx
    r8 = t249;

    // 0x1420b1551: add rax, r11
    rax = t250;

    // 0x1420b1554: sub r8, r11
    r8 = t251;

    // 0x1420b1557: sub r8, rdi
    r8 = v9126;

    // 0x1420b155a: add rdi, r9
    rdi = v9097;

    // 0x1420b155d: sub r8, r9
    r8 = t252;

    // 0x1420b156a: add r9, r8
    r9 = t253;

    // 0x1420b156d: add rax, rdi
    rax = t254;

    // 0x1420b1570: mov r8, r10
    r8 = v9016;

    // 0x1420b1573: sub r8, rdi
    r8 = t255;

    // 0x1420b1576: mov r10, qword ptr [rbp - 0x78]
    r10 = v6368;

    // 0x1420b157e: add rax, r9
    rax = v9168;

    // 0x1420b1581: sub r8, r9
    r8 = v9178;

    // 0x1420b1588: add r8, rax
    r8 = v9192;

    // 0x1420b1592: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v5135;

    // 0x1420b1599: mov r8, qword ptr [rbp - 0x158]
    r8 = v6163;

    // 0x1420b15a0: sub r8, rdi
    r8 = t256;

    // 0x1420b15ad: add rax, r8
    rax = t257;

    // 0x1420b15b0: add rdi, qword ptr [rbp - 0x110]
    rdi = t258;

    // 0x1420b15b7: mov r8, rdi
    r8 = v9253;

    // 0x1420b15c4: add rdi, r8
    rdi = t259;

    // 0x1420b15c7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6315;

    // 0x1420b15d2: add rdi, rax
    rdi = v9265;

    // 0x1420b15e6: imul rax, r14
    rax = t260;

    // 0x1420b15ea: sub rdx, rsi
    rdx = v9024;

    // 0x1420b15f7: add rdi, rdx
    rdi = t261;

    // 0x1420b15fa: imul rdi, qword ptr [rbp - 0x18]
    rdi = v9314;

    // 0x1420b15ff: sub rdx, rdi
    rdx = t262;

    // 0x1420b160c: add r8, rdx
    r8 = t263;

    // 0x1420b1613: sub rdx, r8
    rdx = v9326;

    // 0x1420b1620: add r9, rdx
    r9 = t264;

    // 0x1420b1627: sub rdx, r9
    rdx = v9348;

    // 0x1420b1634: add r10, rdx
    r10 = t265;

    // 0x1420b163b: add rax, qword ptr [rbp - 0x100]
    rax = t266;

    // 0x1420b1642: add rax, rcx
    rax = t267;

    // 0x1420b1645: add rax, rsi
    rax = v9400;

    // 0x1420b1648: add rax, rdi
    rax = t268;

    // 0x1420b164b: add rax, r8
    rax = v9416;

    // 0x1420b164e: add rax, r9
    rax = v9424;

    // 0x1420b1651: add rax, r10
    rax = v9432;

    // 0x1420b165e: add rcx, rax
    rcx = t269;

    // 0x1420b1661: add rcx, qword ptr [rbp - 0x58]
    rcx = t270;

    // 0x1420b1665: mov r12, r15
    r12 = v8434;

    // 0x1420b166f: pop rbp
    rbp = v2057;

    // 0x1403e0b79: mov rsp, r12
    rsp = v9466;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8449;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8488;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8501;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8540;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8747;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8811;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8844;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8879;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8955;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9212;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14027c200: mov rax, rcx
    rax = v9494;

    // 0x14027c203: movzx edx, dl
    rdx = t271;

    // 0x14027c210: imul rdx, r9
    rdx = t272;

    // 0x14027c214: movq xmm0, rdx
    zmm0 = t273;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = t274;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef70;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t275;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t276;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t277;
    *(uint8_t*)0x7fff001fee4e = t278;
    *(uint8_t*)0x7fff001fee4d = t279;
    *(uint8_t*)0x7fff001fee4c = t280;
    *(uint8_t*)0x7fff001fee4b = t281;
    *(uint8_t*)0x7fff001fee4a = t282;
    *(uint8_t*)0x7fff001fee49 = t283;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t284;
    *(uint8_t*)0x7fff001fee76 = t285;
    *(uint8_t*)0x7fff001fee75 = t286;
    *(uint8_t*)0x7fff001fee74 = t287;
    *(uint8_t*)0x7fff001fee73 = t288;
    *(uint8_t*)0x7fff001fee72 = t289;
    *(uint8_t*)0x7fff001fee71 = t290;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t291;
    *(uint8_t*)0x7fff001fee96 = t292;
    *(uint8_t*)0x7fff001fee95 = t293;
    *(uint8_t*)0x7fff001fee94 = t294;
    *(uint8_t*)0x7fff001fee93 = t295;
    *(uint8_t*)0x7fff001fee92 = t296;
    *(uint8_t*)0x7fff001fee91 = t297;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t298;
    *(uint8_t*)0x7fff001feece = t299;
    *(uint8_t*)0x7fff001feecd = t300;
    *(uint8_t*)0x7fff001feecc = t301;
    *(uint8_t*)0x7fff001feecb = t302;
    *(uint8_t*)0x7fff001feeca = t303;
    *(uint8_t*)0x7fff001feec9 = t304;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t305;
    *(uint8_t*)0x7fff001fee26 = t306;
    *(uint8_t*)0x7fff001fee25 = t307;
    *(uint8_t*)0x7fff001fee24 = t308;
    *(uint8_t*)0x7fff001fee23 = t309;
    *(uint8_t*)0x7fff001fee22 = t310;
    *(uint8_t*)0x7fff001fee21 = t311;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t312;
    *(uint8_t*)0x7fff001fef2e = t313;
    *(uint8_t*)0x7fff001fef2d = t314;
    *(uint8_t*)0x7fff001fef2c = t315;
    *(uint8_t*)0x7fff001fef2b = t316;
    *(uint8_t*)0x7fff001fef2a = t317;
    *(uint8_t*)0x7fff001fef29 = t318;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t319;
    *(uint8_t*)0x7fff001fef3e = t320;
    *(uint8_t*)0x7fff001fef3d = t321;
    *(uint8_t*)0x7fff001fef3c = t322;
    *(uint8_t*)0x7fff001fef3b = t323;
    *(uint8_t*)0x7fff001fef3a = t324;
    *(uint8_t*)0x7fff001fef39 = t325;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t326;
    *(uint8_t*)0x7fff001fef46 = t327;
    *(uint8_t*)0x7fff001fef45 = t328;
    *(uint8_t*)0x7fff001fef44 = t329;
    *(uint8_t*)0x7fff001fef43 = t330;
    *(uint8_t*)0x7fff001fef42 = t331;
    *(uint8_t*)0x7fff001fef41 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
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
    *(uint8_t*)0x7fff001fefb7 = t354;
    *(uint8_t*)0x7fff001fefb6 = t355;
    *(uint8_t*)0x7fff001fefb5 = t356;
    *(uint8_t*)0x7fff001fefb4 = t357;
    *(uint8_t*)0x7fff001fefb3 = t358;
    *(uint8_t*)0x7fff001fefb2 = t359;
    *(uint8_t*)0x7fff001fefb1 = t360;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140444bdc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a38597: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a385a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420b0091: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420b00a1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t361;
    *(uint8_t*)0x7fff001fedc6 = t362;
    *(uint8_t*)0x7fff001fedc5 = t363;
    *(uint8_t*)0x7fff001fedc4 = t364;
    *(uint8_t*)0x7fff001fedc3 = t365;
    *(uint8_t*)0x7fff001fedc2 = t366;
    *(uint8_t*)0x7fff001fedc1 = t367;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1420b00b0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1420b00c4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
    *(uint64_t*)0x7fff001fee20 = v2824;

    // 0x1420b00db: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb89dd390e602379;

    // 0x1420b00e1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2862;

    // 0x1420b00f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb89dd390e60237a;

    // 0x1420b00fc: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2892;

    // 0x1420b010c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5181b7a5cb507844;

    // 0x1420b0112: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2922;

    // 0x1420b0122: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5181b7a5cb507843;

    // 0x1420b012c: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v2952;

    // 0x1420b01f1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v3182;

    // 0x1420b01f5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t382;
    *(uint8_t*)0x7fff001fee1e = t383;
    *(uint8_t*)0x7fff001fee1d = t384;
    *(uint8_t*)0x7fff001fee1c = t385;
    *(uint8_t*)0x7fff001fee1b = t386;
    *(uint8_t*)0x7fff001fee1a = t387;
    *(uint8_t*)0x7fff001fee19 = t388;
    *(uint64_t*)0x7fff001fee18 = v3014;

    // 0x1420b0211: cmp r11, r9
    *(bytes<0>*)<sym> = t389;

    // 0x1420b0218: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3253;

    // 0x1420b0233: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3284;

    // 0x1420b024d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3313;

    // 0x1420b025d: and r10d, edi
    *(bytes<0>*)<sym> = t390;

    // 0x1420b0279: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t391;
    *(uint8_t*)0x7fff001fede6 = t392;
    *(uint8_t*)0x7fff001fede5 = t393;
    *(uint8_t*)0x7fff001fede4 = t394;
    *(uint8_t*)0x7fff001fede3 = t395;
    *(uint8_t*)0x7fff001fede2 = t396;
    *(uint8_t*)0x7fff001fede1 = t397;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1420b02a4: and edx, 0xd8f88
    *(bytes<0>*)<sym> = t398;

    // 0x1420b02ac: cmp rdi, r8
    *(bytes<0>*)<sym> = t399;

    // 0x1420b02b2: or ebx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x1420b02b4: cmp r8, r10
    *(bytes<0>*)<sym> = t401;

    // 0x1420b02b7: adc r13d, 0
    *(bytes<0>*)<sym> = t402;

    // 0x1420b02bb: sub r13d, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x1420b02be: add r13d, 0x6c7c4
    *(bytes<0>*)<sym> = t404;

    // 0x1420b0307: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3534;

    // 0x1420b0315: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3597;

    // 0x1420b031f: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x1;
    *(uint8_t*)0x7fff001fed26 = 0x71;
    *(uint8_t*)0x7fff001fed25 = 0x5d;
    *(uint8_t*)0x7fff001fed24 = 0xae;
    *(uint8_t*)0x7fff001fed23 = 0x7;
    *(uint8_t*)0x7fff001fed22 = 0x12;
    *(uint8_t*)0x7fff001fed21 = 0xfe;
    *(uint64_t*)0x7fff001fed20 = v3610;

    // 0x1420b032a: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3623;

    // 0x1420b0335: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t405;
    *(uint8_t*)0x7fff001fedae = t406;
    *(uint8_t*)0x7fff001fedad = t407;
    *(uint8_t*)0x7fff001fedac = t408;
    *(uint8_t*)0x7fff001fedab = t409;
    *(uint8_t*)0x7fff001fedaa = t410;
    *(uint8_t*)0x7fff001feda9 = t411;
    *(uint64_t*)0x7fff001feda8 = v3636;

    // 0x1420b0340: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3649;

    // 0x1420b034b: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3662;

    // 0x1420b0360: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3677;

    // 0x1420b036e: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3690;

    // 0x1420b037c: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t412;
    *(uint8_t*)0x7fff001fec66 = t413;
    *(uint8_t*)0x7fff001fec65 = t414;
    *(uint8_t*)0x7fff001fec64 = t415;
    *(uint8_t*)0x7fff001fec63 = t416;
    *(uint8_t*)0x7fff001fec62 = t417;
    *(uint8_t*)0x7fff001fec61 = t418;
    *(uint64_t*)0x7fff001fec60 = v3703;

    // 0x1420b038a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3716;

    // 0x1420b0398: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v3729;

    // 0x1420b03a6: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t426;
    *(uint8_t*)0x7fff001fec56 = t427;
    *(uint8_t*)0x7fff001fec55 = t428;
    *(uint8_t*)0x7fff001fec54 = t429;
    *(uint8_t*)0x7fff001fec53 = t430;
    *(uint8_t*)0x7fff001fec52 = t431;
    *(uint8_t*)0x7fff001fec51 = t432;
    *(uint64_t*)0x7fff001fec50 = v3742;

    // 0x1420b03b4: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t433;
    *(uint8_t*)0x7fff001fed2e = t434;
    *(uint8_t*)0x7fff001fed2d = t435;
    *(uint8_t*)0x7fff001fed2c = t436;
    *(uint8_t*)0x7fff001fed2b = t437;
    *(uint8_t*)0x7fff001fed2a = t438;
    *(uint8_t*)0x7fff001fed29 = t439;
    *(uint64_t*)0x7fff001fed28 = v3755;

    // 0x1420b03d2: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3776;

    // 0x1420b03e7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3791;

    // 0x1420b0435: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v3516;

    // 0x1420b043c: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t447;
    *(uint8_t*)0x7fff001fed76 = t448;
    *(uint8_t*)0x7fff001fed75 = t449;
    *(uint8_t*)0x7fff001fed74 = t450;
    *(uint8_t*)0x7fff001fed73 = t451;
    *(uint8_t*)0x7fff001fed72 = t452;
    *(uint8_t*)0x7fff001fed71 = t453;
    *(uint64_t*)0x7fff001fed70 = v3350;

    // 0x1420b0447: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t454;
    *(uint8_t*)0x7fff001fed06 = t455;
    *(uint8_t*)0x7fff001fed05 = t456;
    *(uint8_t*)0x7fff001fed04 = t457;
    *(uint8_t*)0x7fff001fed03 = t458;
    *(uint8_t*)0x7fff001fed02 = t459;
    *(uint8_t*)0x7fff001fed01 = t460;
    *(uint64_t*)0x7fff001fed00 = v3912;

    // 0x1420b045f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t461;
    *(uint8_t*)0x7fff001fecf6 = t462;
    *(uint8_t*)0x7fff001fecf5 = t463;
    *(uint8_t*)0x7fff001fecf4 = t464;
    *(uint8_t*)0x7fff001fecf3 = t465;
    *(uint8_t*)0x7fff001fecf2 = t466;
    *(uint8_t*)0x7fff001fecf1 = t467;
    *(uint64_t*)0x7fff001fecf0 = v3933;

    // 0x1420b0469: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t468;
    *(uint8_t*)0x7fff001fed7e = t469;
    *(uint8_t*)0x7fff001fed7d = t470;
    *(uint8_t*)0x7fff001fed7c = t471;
    *(uint8_t*)0x7fff001fed7b = t472;
    *(uint8_t*)0x7fff001fed7a = t473;
    *(uint8_t*)0x7fff001fed79 = t474;
    *(uint64_t*)0x7fff001fed78 = v3952;

    // 0x1420b047c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe12571ca3efb3426;

    // 0x1420b0482: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3988;

    // 0x1420b04b2: mov word ptr [rdx + rdi], si
    *(uint8_t*)0x7fff001ff0e1 = t425;
    *(uint8_t*)0x7fff001ff0e0 = t475;
    *(uint16_t*)0x7fff001ff0e0 = t476;

    // 0x1420b04e3: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t477;
    *(uint8_t*)0x7fff001fec76 = t478;
    *(uint8_t*)0x7fff001fec75 = t479;
    *(uint8_t*)0x7fff001fec74 = t480;
    *(uint8_t*)0x7fff001fec73 = t481;
    *(uint8_t*)0x7fff001fec72 = t482;
    *(uint8_t*)0x7fff001fec71 = t483;
    *(uint64_t*)0x7fff001fec70 = v3768;

    // 0x1420b04ee: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t484;
    *(uint8_t*)0x7fff001fec7e = t485;
    *(uint8_t*)0x7fff001fec7d = t486;
    *(uint8_t*)0x7fff001fec7c = t487;
    *(uint8_t*)0x7fff001fec7b = t488;
    *(uint8_t*)0x7fff001fec7a = t489;
    *(uint8_t*)0x7fff001fec79 = t490;
    *(uint64_t*)0x7fff001fec78 = v4103;

    // 0x1420b0503: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t491;
    *(uint8_t*)0x7fff001fec4e = t492;
    *(uint8_t*)0x7fff001fec4d = t493;
    *(uint8_t*)0x7fff001fec4c = t494;
    *(uint8_t*)0x7fff001fec4b = t495;
    *(uint8_t*)0x7fff001fec4a = t496;
    *(uint8_t*)0x7fff001fec49 = t497;
    *(uint64_t*)0x7fff001fec48 = v4120;

    // 0x1420b0510: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t498;
    *(uint8_t*)0x7fff001fec46 = t499;
    *(uint8_t*)0x7fff001fec45 = t500;
    *(uint8_t*)0x7fff001fec44 = t501;
    *(uint8_t*)0x7fff001fec43 = t502;
    *(uint8_t*)0x7fff001fec42 = t503;
    *(uint8_t*)0x7fff001fec41 = t504;
    *(uint64_t*)0x7fff001fec40 = v4137;

    // 0x1420b051a: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = t505;
    *(uint8_t*)0x7fff001fec6e = t506;
    *(uint8_t*)0x7fff001fec6d = t507;
    *(uint8_t*)0x7fff001fec6c = t508;
    *(uint8_t*)0x7fff001fec6b = t509;
    *(uint8_t*)0x7fff001fec6a = t510;
    *(uint8_t*)0x7fff001fec69 = t511;
    *(uint64_t*)0x7fff001fec68 = v4156;

    // 0x1420b052e: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xe;
    *(uint8_t*)0x7fff001fecae = 0xbd;
    *(uint8_t*)0x7fff001fecad = 0x9f;
    *(uint8_t*)0x7fff001fecac = 0x8f;
    *(uint8_t*)0x7fff001fecab = 0x2f;
    *(uint8_t*)0x7fff001fecaa = 0xc4;
    *(uint8_t*)0x7fff001feca9 = 0x4e;
    *(uint64_t*)0x7fff001feca8 = v4177;

    // 0x1420b0544: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4204;

    // 0x1420b054f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4223;

    // 0x1420b056e: movdqu xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x1420b05a7: movdqu xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x1420b05e0: movdqu xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x1420b0663: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe9;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x63;
    *(uint8_t*)0x7fff001fedb4 = 0xbb;
    *(uint8_t*)0x7fff001fedb3 = 0x91;
    *(uint8_t*)0x7fff001fedb2 = 0xb2;
    *(uint8_t*)0x7fff001fedb1 = 0x82;
    *(uint64_t*)0x7fff001fedb0 = v4548;

    // 0x1420b0691: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4608;

    // 0x1420b06bf: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4668;

    // 0x1420b06e7: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3675;

    // 0x1420b06f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2c;
    *(uint8_t*)0x7fff001fed0e = 0xbf;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xd6;
    *(uint8_t*)0x7fff001fed0b = 0x5c;
    *(uint8_t*)0x7fff001fed0a = 0x73;
    *(uint8_t*)0x7fff001fed09 = 0x83;
    *(uint64_t*)0x7fff001fed08 = v4737;

    // 0x1420b0786: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xfc;
    *(uint8_t*)0x7fff001fecce = 0xd0;
    *(uint8_t*)0x7fff001feccd = 0x4e;
    *(uint8_t*)0x7fff001feccc = 0xc6;
    *(uint8_t*)0x7fff001feccb = 0x14;
    *(uint8_t*)0x7fff001fecca = 0x65;
    *(uint8_t*)0x7fff001fecc9 = 0x3c;
    *(uint64_t*)0x7fff001fecc8 = v4898;

    // 0x1420b0820: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x27;
    *(uint8_t*)0x7fff001fecd1 = 0xc2;
    *(uint64_t*)0x7fff001fecd0 = v5063;

    // 0x1420b085e: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t512;
    *(uint8_t*)0x7fff001fec96 = t513;
    *(uint8_t*)0x7fff001fec95 = t514;
    *(uint8_t*)0x7fff001fec94 = t515;
    *(uint8_t*)0x7fff001fec93 = t516;
    *(uint8_t*)0x7fff001fec92 = t517;
    *(uint8_t*)0x7fff001fec91 = t518;
    *(uint64_t*)0x7fff001fec90 = v5135;

    // 0x1420b08e2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5279;

    // 0x1420b090a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6d64ab46487d0c42;

    // 0x1420b0914: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5335;

    // 0x1420b094a: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x1420b0964: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2e3ed74b1fdb56c7;

    // 0x1420b096b: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1420b099e: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint8_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x0;
    *(uint8_t*)0x7fff001ff424 = 0x0;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x0;
    *(uint8_t*)0x7fff001ff421 = 0x0;
    *(uint8_t*)0x7fff001ff420 = 0x0;
    *(uint128_t*)0x7fff001ff41c = 0x0;

    // 0x1420b09c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x63b973fd382b2643;

    // 0x1420b09ca: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1420b0a18: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5654;

    // 0x1420b0a8b: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x97;
    *(uint8_t*)0x7fff001fed8e = 0xd;
    *(uint8_t*)0x7fff001fed8d = 0xb4;
    *(uint8_t*)0x7fff001fed8c = 0x60;
    *(uint8_t*)0x7fff001fed8b = 0x85;
    *(uint8_t*)0x7fff001fed8a = 0x8;
    *(uint8_t*)0x7fff001fed89 = 0x83;
    *(uint64_t*)0x7fff001fed88 = v5275;

    // 0x1420b0aac: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5824;

    // 0x1420b0ac5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xca54a5db85e4ac27;

    // 0x1420b0acb: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5872;

    // 0x1420b0ad9: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5885;

    // 0x1420b0b18: cmp r14, rax
    *(bytes<0>*)<sym> = 0x555cf287a02f693;

    // 0x1420b0b1e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5975;

    // 0x1420b0b28: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1420b0b6d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbfb17318e236c13e;

    // 0x1420b0b73: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6090;

    // 0x1420b0b80: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1420b0bb2: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xf3;
    *(uint8_t*)0x7fff001fecde = 0xfc;
    *(uint8_t*)0x7fff001fecdd = 0x2b;
    *(uint8_t*)0x7fff001fecdc = 0xd1;
    *(uint8_t*)0x7fff001fecdb = 0x9f;
    *(uint8_t*)0x7fff001fecda = 0x91;
    *(uint8_t*)0x7fff001fecd9 = 0x46;
    *(uint64_t*)0x7fff001fecd8 = v6163;

    // 0x1420b0c2f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6315;

    // 0x1420b0c5a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6368;

    // 0x1420b0c6f: cmp r14, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1420b0cac: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint8_t*)0x7fff001ff418 = 0x0;
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x0;
    *(uint8_t*)0x7fff001ff413 = 0x0;
    *(uint8_t*)0x7fff001ff412 = 0x0;
    *(uint8_t*)0x7fff001ff411 = 0x0;
    *(uint128_t*)0x7fff001ff410 = 0x0;

    // 0x1420b0cc5: cmp r12, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x1420b0cff: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x0;
    *(uint8_t*)0x7fff001ff40b = 0x0;
    *(uint8_t*)0x7fff001ff40a = 0x0;
    *(uint8_t*)0x7fff001ff409 = 0x0;
    *(uint8_t*)0x7fff001ff408 = 0x0;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint128_t*)0x7fff001ff400 = 0x0;

    // 0x1420b0d18: cmp r12, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x1420b0d56: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint8_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint128_t*)0x7fff001ff3f0 = 0x0;

    // 0x1420b0d95: mov ecx, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x1420b0d9e: movzx r14d, cl
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1420b0da9: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6768;

    // 0x1420b0db0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t525;
    *(uint8_t*)0x7fff001fedde = t526;
    *(uint8_t*)0x7fff001feddd = t527;
    *(uint8_t*)0x7fff001feddc = t528;
    *(uint8_t*)0x7fff001feddb = t529;
    *(uint8_t*)0x7fff001fedda = t530;
    *(uint8_t*)0x7fff001fedd9 = t531;
    *(uint64_t*)0x7fff001fedd8 = v6790;

    // 0x1420b0ebf: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t532;
    *(uint8_t*)0x7fff001fed7e = t533;
    *(uint8_t*)0x7fff001fed7d = t534;
    *(uint8_t*)0x7fff001fed7c = t535;
    *(uint8_t*)0x7fff001fed7b = t536;
    *(uint8_t*)0x7fff001fed7a = t537;
    *(uint8_t*)0x7fff001fed79 = t538;
    *(uint64_t*)0x7fff001fed78 = v7121;

    // 0x1420b0f15: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7225;

    // 0x1420b0f21: movzx ebx, r11b
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x1420b0f25: or ebx, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x1420b0f4d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t542;
    *(uint8_t*)0x7fff001fedfe = t543;
    *(uint8_t*)0x7fff001fedfd = t544;
    *(uint8_t*)0x7fff001fedfc = t545;
    *(uint8_t*)0x7fff001fedfb = t546;
    *(uint8_t*)0x7fff001fedfa = t547;
    *(uint8_t*)0x7fff001fedf9 = t548;
    *(uint64_t*)0x7fff001fedf8 = v7301;

    // 0x1420b0f8c: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001ff3ef = 0x0;
    *(uint8_t*)0x7fff001ff3ee = 0x0;
    *(uint8_t*)0x7fff001ff3ed = 0x0;
    *(uint8_t*)0x7fff001ff3ec = 0x0;
    *(uint8_t*)0x7fff001ff3eb = 0x0;
    *(uint8_t*)0x7fff001ff3ea = 0x0;
    *(uint8_t*)0x7fff001ff3e9 = 0x0;
    *(uint8_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint128_t*)0x7fff001ff3e0 = 0x0;

    // 0x1420b0faa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7397;

    // 0x1420b0fb4: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7421;

    // 0x1420b105d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7596;

    // 0x1420b109b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t549;
    *(uint8_t*)0x7fff001fedf6 = t550;
    *(uint8_t*)0x7fff001fedf5 = t551;
    *(uint8_t*)0x7fff001fedf4 = t552;
    *(uint8_t*)0x7fff001fedf3 = t553;
    *(uint8_t*)0x7fff001fedf2 = t554;
    *(uint8_t*)0x7fff001fedf1 = t555;
    *(uint64_t*)0x7fff001fedf0 = v7690;

    // 0x1420b10f1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7771;

    // 0x1420b10ff: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7796;

    // 0x1420b1109: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t556;
    *(uint8_t*)0x7fff001fedae = t557;
    *(uint8_t*)0x7fff001fedad = t558;
    *(uint8_t*)0x7fff001fedac = t559;
    *(uint8_t*)0x7fff001fedab = t560;
    *(uint8_t*)0x7fff001fedaa = t561;
    *(uint8_t*)0x7fff001feda9 = t562;
    *(uint64_t*)0x7fff001feda8 = v7818;

    // 0x1420b1165: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7892;

    // 0x1420b1172: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7916;

    // 0x1420b118e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t563;
    *(uint8_t*)0x7fff001fedce = t564;
    *(uint8_t*)0x7fff001fedcd = t565;
    *(uint8_t*)0x7fff001fedcc = t566;
    *(uint8_t*)0x7fff001fedcb = t567;
    *(uint8_t*)0x7fff001fedca = t568;
    *(uint8_t*)0x7fff001fedc9 = t569;
    *(uint64_t*)0x7fff001fedc8 = v7958;

    // 0x1420b11d9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8027;

    // 0x1420b11ff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8085;

    // 0x1420b120a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8104;

    // 0x1420b121b: or eax, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x1420b121d: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t570;

    // 0x1420b122f: mov ebx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x1420b1234: and ebx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1420b1236: and edi, edx
    *(bytes<0>*)<sym> = t572;

    // 0x1420b124c: mov r11d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x1420b124f: and r11d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1420b1252: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t573;

    // 0x1420b1256: or eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1420b125a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b1262: cmp r12d, edi
    *(bytes<0>*)<sym> = t575;

    // 0x1420b126e: and r8d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x1420b1274: sub r9d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1420b1277: and edx, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x1420b128c: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8324;

    // 0x1420b12a1: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b12c0: mov qword ptr [r15 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v8382;

    // 0x1420b12c6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420b12d5: cmp edx, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x1420b12e3: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v8436;

    // 0x1420b12ed: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
    *(uint64_t*)0x7fff001fee48 = v8449;

    // 0x1420b12f5: mov qword ptr [r15 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8462;

    // 0x1420b12fd: mov qword ptr [r15 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8475;

    // 0x1420b1305: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t594;
    *(uint8_t*)0x7fff001fee76 = t595;
    *(uint8_t*)0x7fff001fee75 = t596;
    *(uint8_t*)0x7fff001fee74 = t597;
    *(uint8_t*)0x7fff001fee73 = t598;
    *(uint8_t*)0x7fff001fee72 = t599;
    *(uint8_t*)0x7fff001fee71 = t600;
    *(uint64_t*)0x7fff001fee70 = v8488;

    // 0x1420b1310: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t601;
    *(uint8_t*)0x7fff001fee96 = t602;
    *(uint8_t*)0x7fff001fee95 = t603;
    *(uint8_t*)0x7fff001fee94 = t604;
    *(uint8_t*)0x7fff001fee93 = t605;
    *(uint8_t*)0x7fff001fee92 = t606;
    *(uint8_t*)0x7fff001fee91 = t607;
    *(uint64_t*)0x7fff001fee90 = v8501;

    // 0x1420b131b: mov qword ptr [r15 + 0x58], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8514;

    // 0x1420b1326: mov qword ptr [r15 + 0x60], rcx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8527;

    // 0x1420b132e: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t608;
    *(uint8_t*)0x7fff001feece = t609;
    *(uint8_t*)0x7fff001feecd = t610;
    *(uint8_t*)0x7fff001feecc = t611;
    *(uint8_t*)0x7fff001feecb = t612;
    *(uint8_t*)0x7fff001feeca = t613;
    *(uint8_t*)0x7fff001feec9 = t614;
    *(uint64_t*)0x7fff001feec8 = v8540;

    // 0x1420b1339: mov qword ptr [r15 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8553;

    // 0x1420b1344: mov qword ptr [r15 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8566;

    // 0x1420b134e: add eax, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x1420b1350: neg eax
    *(bytes<0>*)<sym> = t616;

    // 0x1420b1352: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t617;

    // 0x1420b1361: mov eax, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x1420b1382: movzx eax, dl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1420b13c1: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v8747;

    // 0x1420b140b: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8811;

    // 0x1420b1423: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t628;
    *(uint8_t*)0x7fff001fef46 = t629;
    *(uint8_t*)0x7fff001fef45 = t630;
    *(uint8_t*)0x7fff001fef44 = t631;
    *(uint8_t*)0x7fff001fef43 = t632;
    *(uint8_t*)0x7fff001fef42 = t633;
    *(uint8_t*)0x7fff001fef41 = t634;
    *(uint64_t*)0x7fff001fef40 = v8844;

    // 0x1420b1442: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t635;
    *(uint8_t*)0x7fff001fef96 = t636;
    *(uint8_t*)0x7fff001fef95 = t637;
    *(uint8_t*)0x7fff001fef94 = t638;
    *(uint8_t*)0x7fff001fef93 = t639;
    *(uint8_t*)0x7fff001fef92 = t640;
    *(uint8_t*)0x7fff001fef91 = t641;
    *(uint64_t*)0x7fff001fef90 = v8879;

    // 0x1420b1495: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t642;
    *(uint8_t*)0x7fff001fef9e = t643;
    *(uint8_t*)0x7fff001fef9d = t644;
    *(uint8_t*)0x7fff001fef9c = t645;
    *(uint8_t*)0x7fff001fef9b = t646;
    *(uint8_t*)0x7fff001fef9a = t647;
    *(uint8_t*)0x7fff001fef99 = t648;
    *(uint64_t*)0x7fff001fef98 = v8955;

    // 0x1420b158b: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v9212;

    // 0x1420b15d5: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint8_t*)0x7fff001fefdc = t659;
    *(uint8_t*)0x7fff001fefdb = t660;
    *(uint8_t*)0x7fff001fefda = t661;
    *(uint8_t*)0x7fff001fefd9 = t662;
    *(uint64_t*)0x7fff001fefd8 = v9279;

    // 0x1403e0b7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x1403e0b81;

    // 0x1403e0b89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x1403e0b8d;

    // 0x14027c203: movzx edx, dl
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x14027c214: movq xmm0, rdx
    *(bytes<0>*)<sym> = t665;

    // 0x14027c219: movlhps xmm0, xmm0
    *(bytes<0>*)<sym> = t666;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t667;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t668;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001feff7 = t669;
    *(uint8_t*)0x7fff001feff6 = t670;
    *(uint8_t*)0x7fff001feff5 = t671;
    *(uint8_t*)0x7fff001feff4 = t672;
    *(uint8_t*)0x7fff001feff3 = t673;
    *(uint8_t*)0x7fff001feff2 = t674;
    *(uint8_t*)0x7fff001feff1 = t675;
    *(uint64_t*)0x7fff001feff0 = v9546;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x27;
    *(uint8_t*)0x7fff001fefe9 = 0xc3;
    *(uint64_t*)0x7fff001fefe8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fefe7 = 0x1;
    *(uint8_t*)0x7fff001fefe6 = 0x1;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x1;
    *(uint8_t*)0x7fff001fefe2 = 0x1;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v9578;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fefdf = t676;
    *(uint8_t*)0x7fff001fefde = t677;
    *(uint8_t*)0x7fff001fefdd = t678;
    *(uint8_t*)0x7fff001fefdc = t679;
    *(uint8_t*)0x7fff001fefdb = t680;
    *(uint8_t*)0x7fff001fefda = t681;
    *(uint8_t*)0x7fff001fefd9 = t682;
    *(uint64_t*)0x7fff001fefd8 = v9500;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fefd7 = t683;
    *(uint8_t*)0x7fff001fefd6 = t684;
    *(uint8_t*)0x7fff001fefd5 = t685;
    *(uint8_t*)0x7fff001fefd4 = t686;
    *(uint8_t*)0x7fff001fefd3 = t687;
    *(uint8_t*)0x7fff001fefd2 = t688;
    *(uint8_t*)0x7fff001fefd1 = t689;
    *(uint64_t*)0x7fff001fefd0 = v9580;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fefcf = t690;
    *(uint8_t*)0x7fff001fefce = t691;
    *(uint8_t*)0x7fff001fefcd = t692;
    *(uint8_t*)0x7fff001fefcc = t693;
    *(uint8_t*)0x7fff001fefcb = t694;
    *(uint8_t*)0x7fff001fefca = t695;
    *(uint8_t*)0x7fff001fefc9 = t696;
    *(uint64_t*)0x7fff001fefc8 = v9494;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fefc7 = t697;
    *(uint8_t*)0x7fff001fefc6 = t698;
    *(uint8_t*)0x7fff001fefc5 = t699;
    *(uint8_t*)0x7fff001fefc4 = t700;
    *(uint8_t*)0x7fff001fefc3 = t701;
    *(uint8_t*)0x7fff001fefc2 = t702;
    *(uint8_t*)0x7fff001fefc1 = t703;
    *(uint64_t*)0x7fff001fefc0 = v9572;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fefbf = t683;
    *(uint8_t*)0x7fff001fefbe = t684;
    *(uint8_t*)0x7fff001fefbd = t685;
    *(uint8_t*)0x7fff001fefbc = t686;
    *(uint8_t*)0x7fff001fefbb = t687;
    *(uint8_t*)0x7fff001fefba = t688;
    *(uint8_t*)0x7fff001fefb9 = t689;
    *(uint8_t*)0x7fff001fefb7 = t683;
    *(uint8_t*)0x7fff001fefb6 = t684;
    *(uint8_t*)0x7fff001fefb5 = t685;
    *(uint8_t*)0x7fff001fefb4 = t686;
    *(uint8_t*)0x7fff001fefb3 = t687;
    *(uint8_t*)0x7fff001fefb2 = t688;
    *(uint8_t*)0x7fff001fefb1 = t689;
    *(uint128_t*)0x7fff001fefb0 = v9587;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x27;
    *(uint8_t*)0x7fff001fef89 = 0xc3;
    *(uint64_t*)0x7fff001fef88 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef87 = t704;
    *(uint8_t*)0x7fff001fef86 = t705;
    *(uint8_t*)0x7fff001fef85 = t706;
    *(uint8_t*)0x7fff001fef84 = t707;
    *(uint8_t*)0x7fff001fef83 = t708;
    *(uint8_t*)0x7fff001fef82 = t709;
    *(uint8_t*)0x7fff001fef81 = t710;
    *(uint64_t*)0x7fff001fef80 = v9544;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x3;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint32_t*)0x7fff001fef70 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef77 = 0x2;
    *(uint8_t*)0x7fff001fef76 = 0x10;
    *(uint8_t*)0x7fff001fef75 = 0x8;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint32_t*)0x7fff001fef74 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0xba;
    *(uint8_t*)0x7fff001fef79 = 0xe3;
    *(uint8_t*)0x7fff001fef78 = 0xff;
    *(uint32_t*)0x7fff001fef78 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef7f = 0xbf;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xfb;
    *(uint8_t*)0x7fff001fef7c = 0xff;
    *(uint32_t*)0x7fff001fef7c = 0xbfebfbff;
```
