# Devirtualized pseudocode — chain driver_140449539

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449539` |
| seed | `0x774233e4501410ff` |
| insns_emulated | `4000` |
| expected_insns | `1128` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d2583e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 7045 |
| stmts after lifting | 8092 |
| constant-only writes before fold | 6999 |
| constant-only writes after fold  | 6999 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 6381 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25840
```

## CSE common sub-expressions

```
    t1 = (v3140 + v2794)
    t2 = (v3176 - v3161)
    t3 = (v3161 + v3192)
    t4 = (v3219 + v3186)
    t5 = (v3557 * v3544)
    t6 = zext<?>(v3574)
    t7 = (v3579 ^ v3577)
    t8 = (v3583 * v3577)
    t9 = (v3594 >> 0x3c)
   t10 = (v3603 >> 0x20)
   t11 = (v3605 >> (zext<64>(extract<7:0>(v3596)) & 0x3f))
   t12 = (v3612 ^ v3590)
   t13 = (v3637 * v3577)
   t14 = (v3650 ^ v3648)
   t15 = (v3652 * v3648)
   t16 = (v3663 >> 0x3c)
   t17 = (v3672 >> 0x20)
   t18 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t19 = (v3681 ^ v3659)
   t20 = (v3688 * v3648)
   t21 = (v3644 ^ v3695)
   t22 = (v3726 ^ v3719)
   t23 = concat(0x0, ((v3740 == 0) ? 0x1 : 0x0))
   t24 = (v3770 ^ v3768)
   t25 = (v3783 * v3768)
   t26 = (v3794 >> 0x3c)
   t27 = (v3803 >> 0x20)
   t28 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t29 = (v3812 ^ v3790)
   t30 = (v3819 * v3768)
   t31 = (v3826 ^ v3695)
   t32 = (v3848 ^ v3830)
   t33 = concat(0x0, ((v3862 == 0) ? 0x1 : 0x0))
   t34 = (v3890 ^ v3888)
   t35 = (v3892 * v3888)
   t36 = (v3903 >> 0x3c)
   t37 = (v3912 >> 0x20)
   t38 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t39 = (v3921 ^ v3899)
   t40 = (v3928 * v3888)
   t41 = (v3935 ^ v3695)
   t42 = concat(0x0, ((v3968 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3968 == 0) ? 0x1 : 0x0))
   t44 = (v3983 | v4332)
   t45 = (v4346 | v3875)
   t46 = (v4348 | v4339)
   t47 = (v4364 * v4362)
   t48 = extract<127:64>((zext<?>(v4364) * 0xd10d52c4b7015548))
   t49 = (v4375 * v4355)
   t50 = (v4373 + v4377)
   t51 = (v4389 * v4355)
   t52 = (v4397 * v4395)
   t53 = extract<127:64>((zext<?>(v4397) * 0xdb82504382181d0c))
   t54 = (v4400 + v4391)
   t55 = (v4404 + v4414)
   t56 = ((v4435 + v4406) + zext<?>(v4418))
   t57 = (v4456 + v4371)
   t58 = ((v4479 + v4381) + zext<?>(v4460))
   t59 = (v4855 + v4836)
   t60 = (v6185 ^ v6181)
   t61 = (v6187 * v6181)
   t62 = (v6198 >> 0x3c)
   t63 = (v6207 >> 0x20)
   t64 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
   t65 = (v6216 ^ v6194)
   t66 = (v6234 * v6181)
   t67 = (v6247 ^ v6245)
   t68 = (v6249 * v6245)
   t69 = (v6260 >> 0x3c)
   t70 = (v6269 >> 0x20)
   t71 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t72 = (v6278 ^ v6256)
   t73 = (v6285 * v6245)
   t74 = (v6292 ^ v6241)
   t75 = (v6305 ^ v6303)
   t76 = (v6307 * v6303)
   t77 = (v6318 >> 0x3c)
   t78 = (v6327 >> 0x20)
   t79 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
   t80 = (v6343 ^ v6296)
   t81 = (v6336 ^ v6314)
   t82 = (v6352 * v6303)
   t83 = (v6359 ^ v6241)
   t84 = (v6370 ^ v6363)
   t85 = (v6372 | v6345)
   t86 = concat(0x0, ((v6412 == 1) ? 0x1 : 0x0))
   t87 = (v6435 ^ v6433)
   t88 = (v6437 * v6433)
   t89 = (v6448 >> 0x3c)
   t90 = (v6457 >> 0x20)
   t91 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t92 = (v6466 ^ v6444)
   t93 = (v6488 * v6433)
   t94 = concat(0x0, (0x1 & ((v6412 == 1) ? 0x1 : 0x0)))
   t95 = (v6495 ^ v6241)
   t96 = concat(0x0, ((v6530 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6535)
   t98 = zext<?>(v6538)
   t99 = (v6183 ^ v6546)
  t100 = (v6548 * v6546)
  t101 = (v6559 >> 0x3c)
  t102 = (v6568 >> 0x20)
  t103 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
  t104 = (v6577 ^ v6555)
  t105 = (v6584 * v6546)
  t106 = (v6591 ^ v6241)
  t107 = (v6610 - v6602)
  t108 = (v6620 + v6612)
  t109 = (v6622 * v6539)
  t110 = (v6630 + v6602)
  t111 = (v6655 - v6634)
  t112 = (v6682 | v3735)
  t113 = concat(0x3bef58, ((v6689 == 1) ? 0x1 : 0x0))
  t114 = concat(0x3bef58, (((v6689 == 1) ? 0x1 : 0x0) & 0x1))
  t115 = zext<?>(v6701)
  t116 = zext<?>(v6706)
  t117 = (v6727 ^ v6725)
  t118 = (v6729 * v6725)
  t119 = (v6740 >> 0x3c)
  t120 = (v6749 >> 0x20)
  t121 = (v6751 >> (zext<64>(extract<7:0>(v6742)) & 0x3f))
  t122 = (v6758 ^ v6736)
  t123 = (v6765 * v6725)
  t124 = (v6772 ^ v3695)
  t125 = (v6783 - v6634)
  t126 = (v6785 - v6678)
  t127 = (v6801 + v6793)
  t128 = (v6803 * v6707)
  t129 = (v6678 + v6871)
  t130 = (v6875 + v6634)
  t131 = (v6885 - v6634)
  t132 = (v6887 - v6678)
  t133 = (v6895 - v6871)
  t134 = (v6956 - v6877)
  t135 = (v6903 - v6979)
  t136 = (v6991 + v6983)
  t137 = (v6877 + v5502)
  t138 = (v7001 + v6979)
  t139 = (v7029 * v7031)
  t140 = (v7039 - v7105)
  t141 = (v7121 | v7123)
  t142 = (v7113 * v7125)
  t143 = (v7147 - v7101)
  t144 = (v7101 + v7143)
  t145 = (v7155 - v7143)
  t146 = (v6595 - v6227)
  t147 = (v7198 + v7190)
  t148 = (v7200 * v6539)
  t149 = (v7021 + v7218)
  t150 = (v7220 + 0x580fa)
  t151 = (v7269 * v6539)
  t152 = (v6539 | v7099)
  t153 = (v7214 + v6227)
  t154 = (v7385 - v7366)
  t155 = (v6776 - v7366)
  t156 = (v7410 - v7395)
  t157 = (v7426 + v7418)
  t158 = (v7428 * v7436)
  t159 = (v6864 - v7366)
  t160 = (v7453 - v7395)
  t161 = (v7461 - v7438)
  t162 = (v7477 + v7469)
  t163 = (v7261 - v7281)
  t164 = (v7497 + v7489)
  t165 = (v7489 - v7507)
  t166 = (v7530 + v7522)
  t167 = (v7532 * v7436)
  t168 = (v7522 - v7540)
  t169 = (v7563 + v7555)
  t170 = (v7555 - v7575)
  t171 = (v7598 + v7590)
  t172 = (v7763 - v7753)
  t173 = (v7182 * v7436)
  t174 = (v7755 + v7773)
  t175 = (v7765 - v7773)
  t176 = (v7793 + v7777)
  t177 = (v7877 ^ v7873)
  t178 = (v7879 * v7873)
  t179 = (v7890 >> 0x3c)
  t180 = (v7899 >> 0x20)
  t181 = (v7901 >> (zext<64>(extract<7:0>(v7892)) & 0x3f))
  t182 = (v7875 ^ v7926)
  t183 = (v7928 * v7926)
  t184 = (v7939 >> 0x3c)
  t185 = (v7948 >> 0x20)
  t186 = (v7950 >> (zext<64>(extract<7:0>(v7941)) & 0x3f))
  t187 = zext<?>(v7964)
  t188 = zext<?>(v7972)
  t189 = zext<?>(v7977)
  t190 = zext<?>(v7985)
  t191 = zext<?>(v7990)
  t192 = concat(extract<63:8>(v7991), (extract<7:0>(v7990) ^ 0x2e))
  t193 = concat(extract<63:8>(v7991), ((extract<7:0>(v7990) ^ 0x2e) + 0xd1))
  t194 = (v8013 + v8015)
  t195 = (v8015 & 0xffffffffffffff00)
  t196 = zext<?>(v8029)
  t197 = (v8030 | v8026)
  t198 = (v8039 * v8032)
  t199 = (v8045 * v8047)
  t200 = (v8047 + v8013)
  t201 = (v8049 + v8013)
  t202 = (v8041 + v8013)
  t203 = (v8053 * v8077)
  t204 = (v8061 - v8079)
  t205 = (v8083 * v7436)
  t206 = (v8017 * v8077)
  t207 = (v8069 - v8097)
  t208 = (v8101 * v7436)
  t209 = (v8091 | v8077)
  t210 = (v8113 * v4857)
  t211 = (v8128 - v8120)
  t212 = (v8120 + v8147)
  t213 = (v8167 + v8163)
  t214 = concat(0x0, (((v3862 == 0) ? 0x1 : 0x0) | v3993))
  t215 = concat(0x0, (((v3740 == 0) ? 0x1 : 0x0) | (((v3862 == 0) ? 0x1 : 0x0) | v3993)))
  t216 = concat(0x0, ((((v3740 == 0) ? 0x1 : 0x0) | (((v3862 == 0) ? 0x1 : 0x0) | v3993)) & 0x30))
  t217 = (v8241 - v8243)
  t218 = zext<?>(v8254)
  t219 = (v8255 | v7744)
  t220 = (v8245 * v8257)
  t221 = (v8264 + v8243)
  t222 = (v8289 - v8079)
  t223 = (v8291 - v8093)
  t224 = (v8079 + v8147)
  t225 = (v8307 + v8093)
  t226 = (v8315 + v8323)
  t227 = (v8389 * v3544)
  t228 = (v8391 * v8257)
  t229 = (v8395 + v3559)
  t230 = (v8471 - v8097)
  t231 = (v8473 - v8109)
  t232 = (v8097 + v8147)
  t233 = (v8493 + v8109)
  t234 = (v8501 + v8489)
  t235 = (v8528 + v5502)
  t236 = (v8530 + v7395)
  t237 = (v8538 + v7438)
  t238 = (v8556 + v8554)
  t239 = (v8585 + v7277)
  t240 = (v8593 + v7507)
  t241 = (v8601 + v7540)
  t242 = (v8609 + v7575)
  t243 = (v8633 + v8625)
  t244 = (v8635 + v7228)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2058)
  t267 = extract<55:48>(v2058)
  t268 = extract<47:40>(v2058)
  t269 = extract<39:32>(v2058)
  t270 = extract<31:24>(v2058)
  t271 = extract<23:16>(v2058)
  t272 = extract<15:8>(v2058)
  t273 = extract<63:56>(v2056)
  t274 = extract<55:48>(v2056)
  t275 = extract<47:40>(v2056)
  t276 = extract<39:32>(v2056)
  t277 = extract<31:24>(v2056)
  t278 = extract<23:16>(v2056)
  t279 = extract<15:8>(v2056)
  t280 = extract<63:56>(v2051)
  t281 = extract<55:48>(v2051)
  t282 = extract<47:40>(v2051)
  t283 = extract<39:32>(v2051)
  t284 = extract<31:24>(v2051)
  t285 = extract<23:16>(v2051)
  t286 = extract<15:8>(v2051)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2055)
  t295 = extract<55:48>(v2055)
  t296 = extract<47:40>(v2055)
  t297 = extract<39:32>(v2055)
  t298 = extract<31:24>(v2055)
  t299 = extract<23:16>(v2055)
  t300 = extract<15:8>(v2055)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v2403)
  t309 = extract<55:48>(v2403)
  t310 = extract<47:40>(v2403)
  t311 = extract<39:32>(v2403)
  t312 = extract<31:24>(v2403)
  t313 = extract<23:16>(v2403)
  t314 = extract<15:8>(v2403)
  t315 = extract<63:56>(v2059)
  t316 = extract<55:48>(v2059)
  t317 = extract<47:40>(v2059)
  t318 = extract<39:32>(v2059)
  t319 = extract<31:24>(v2059)
  t320 = extract<23:16>(v2059)
  t321 = extract<15:8>(v2059)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2794)
  t330 = extract<55:48>(v2794)
  t331 = extract<47:40>(v2794)
  t332 = extract<39:32>(v2794)
  t333 = extract<31:24>(v2794)
  t334 = extract<23:16>(v2794)
  t335 = extract<15:8>(v2794)
  t336 = extract<63:56>(v3274)
  t337 = extract<55:48>(v3274)
  t338 = extract<47:40>(v3274)
  t339 = extract<39:32>(v3274)
  t340 = extract<31:24>(v3274)
  t341 = extract<23:16>(v3274)
  t342 = extract<15:8>(v3274)
  t343 = extract<63:56>(v3544)
  t344 = extract<55:48>(v3544)
  t345 = extract<47:40>(v3544)
  t346 = extract<39:32>(v3544)
  t347 = extract<31:24>(v3544)
  t348 = extract<23:16>(v3544)
  t349 = extract<15:8>(v3544)
  t350 = extract<63:56>(v3559)
  t351 = extract<55:48>(v3559)
  t352 = extract<47:40>(v3559)
  t353 = extract<39:32>(v3559)
  t354 = extract<31:24>(v3559)
  t355 = extract<23:16>(v3559)
  t356 = extract<15:8>(v3559)
  t357 = extract<31:0>(v3559)
  t358 = extract<63:56>(v3735)
  t359 = extract<55:48>(v3735)
  t360 = extract<47:40>(v3735)
  t361 = extract<39:32>(v3735)
  t362 = extract<31:24>(v3735)
  t363 = extract<23:16>(v3735)
  t364 = extract<15:8>(v3735)
  t365 = extract<63:56>(v3581)
  t366 = extract<55:48>(v3581)
  t367 = extract<47:40>(v3581)
  t368 = extract<39:32>(v3581)
  t369 = extract<63:56>(v3695)
  t370 = extract<55:48>(v3695)
  t371 = extract<47:40>(v3695)
  t372 = extract<39:32>(v3695)
  t373 = extract<31:24>(v3695)
  t374 = extract<23:16>(v3695)
  t375 = extract<15:8>(v3695)
  t376 = extract<63:56>(v3857)
  t377 = extract<55:48>(v3857)
  t378 = extract<47:40>(v3857)
  t379 = extract<39:32>(v3857)
  t380 = extract<31:24>(v3857)
  t381 = extract<23:16>(v3857)
  t382 = extract<15:8>(v3857)
  t383 = (v3939 - v3946)
  t384 = extract<63:56>(v4416)
  t385 = extract<55:48>(v4416)
  t386 = extract<47:40>(v4416)
  t387 = extract<39:32>(v4416)
  t388 = extract<31:24>(v4416)
  t389 = extract<23:16>(v4416)
  t390 = extract<15:8>(v4416)
  t391 = extract<63:56>(v4437)
  t392 = extract<55:48>(v4437)
  t393 = extract<47:40>(v4437)
  t394 = extract<39:32>(v4437)
  t395 = extract<31:24>(v4437)
  t396 = extract<23:16>(v4437)
  t397 = extract<15:8>(v4437)
  t398 = extract<63:56>(v4458)
  t399 = extract<55:48>(v4458)
  t400 = extract<47:40>(v4458)
  t401 = extract<39:32>(v4458)
  t402 = extract<31:24>(v4458)
  t403 = extract<23:16>(v4458)
  t404 = extract<15:8>(v4458)
  t405 = extract<63:56>(v4481)
  t406 = extract<55:48>(v4481)
  t407 = extract<47:40>(v4481)
  t408 = extract<39:32>(v4481)
  t409 = extract<31:24>(v4481)
  t410 = extract<23:16>(v4481)
  t411 = extract<15:8>(v4481)
  t412 = extract<63:56>(v4857)
  t413 = extract<55:48>(v4857)
  t414 = extract<47:40>(v4857)
  t415 = extract<39:32>(v4857)
  t416 = extract<31:24>(v4857)
  t417 = extract<23:16>(v4857)
  t418 = extract<15:8>(v4857)
  t419 = extract<63:56>(v5515)
  t420 = extract<55:48>(v5515)
  t421 = extract<47:40>(v5515)
  t422 = extract<39:32>(v5515)
  t423 = extract<31:24>(v5515)
  t424 = extract<23:16>(v5515)
  t425 = extract<15:8>(v5515)
  t426 = extract<63:56>(v5541)
  t427 = extract<55:48>(v5541)
  t428 = extract<47:40>(v5541)
  t429 = extract<39:32>(v5541)
  t430 = extract<31:24>(v5541)
  t431 = extract<23:16>(v5541)
  t432 = extract<15:8>(v5541)
  t433 = extract<63:56>(v5554)
  t434 = extract<55:48>(v5554)
  t435 = extract<47:40>(v5554)
  t436 = extract<39:32>(v5554)
  t437 = extract<31:24>(v5554)
  t438 = extract<23:16>(v5554)
  t439 = extract<15:8>(v5554)
  t440 = extract<63:56>(v5567)
  t441 = extract<55:48>(v5567)
  t442 = extract<47:40>(v5567)
  t443 = extract<39:32>(v5567)
  t444 = extract<31:24>(v5567)
  t445 = extract<23:16>(v5567)
  t446 = extract<15:8>(v5567)
  t447 = extract<63:56>(v5580)
  t448 = extract<55:48>(v5580)
  t449 = extract<47:40>(v5580)
  t450 = extract<39:32>(v5580)
  t451 = extract<31:24>(v5580)
  t452 = extract<23:16>(v5580)
  t453 = extract<15:8>(v5580)
  t454 = extract<63:56>(v5606)
  t455 = extract<55:48>(v5606)
  t456 = extract<47:40>(v5606)
  t457 = extract<39:32>(v5606)
  t458 = extract<31:24>(v5606)
  t459 = extract<23:16>(v5606)
  t460 = extract<15:8>(v5606)
  t461 = extract<63:56>(v5623)
  t462 = extract<55:48>(v5623)
  t463 = extract<47:40>(v5623)
  t464 = extract<39:32>(v5623)
  t465 = extract<31:24>(v5623)
  t466 = extract<23:16>(v5623)
  t467 = extract<15:8>(v5623)
  t468 = (v6508 - v6515)
  t469 = (0x1 & ((v6412 == 1) ? 0x1 : 0x0))
  t470 = zext<?>(v6534)
  t471 = (extract<31:0>(v6532) & v6535)
  t472 = (((v6689 == 1) ? 0x1 : 0x0) & 0x1)
  t473 = zext<?>(v6700)
  t474 = (extract<31:0>(v6704) & v6701)
  t475 = extract<63:56>(v6707)
  t476 = extract<55:48>(v6707)
  t477 = extract<47:40>(v6707)
  t478 = extract<39:32>(v6707)
  t479 = extract<31:24>(v6706)
  t480 = extract<23:16>(v6706)
  t481 = extract<15:8>(v6706)
  t482 = extract<63:56>(v7065)
  t483 = extract<55:48>(v7065)
  t484 = extract<47:40>(v7065)
  t485 = extract<39:32>(v7065)
  t486 = extract<31:24>(v7065)
  t487 = extract<23:16>(v7065)
  t488 = extract<15:8>(v7065)
  t489 = extract<63:56>(v7125)
  t490 = extract<55:48>(v7125)
  t491 = extract<47:40>(v7125)
  t492 = extract<39:32>(v7125)
  t493 = extract<31:24>(v7125)
  t494 = extract<23:16>(v7125)
  t495 = extract<15:8>(v7125)
  t496 = extract<63:56>(v7163)
  t497 = extract<55:48>(v7163)
  t498 = extract<47:40>(v7163)
  t499 = extract<39:32>(v7163)
  t500 = extract<31:24>(v7163)
  t501 = extract<23:16>(v7163)
  t502 = extract<15:8>(v7163)
  t503 = extract<63:56>(v7228)
  t504 = extract<55:48>(v7228)
  t505 = extract<47:40>(v7228)
  t506 = extract<39:32>(v7228)
  t507 = extract<31:24>(v7228)
  t508 = extract<23:16>(v7228)
  t509 = extract<15:8>(v7228)
  t510 = extract<63:56>(v7277)
  t511 = extract<55:48>(v7277)
  t512 = extract<47:40>(v7277)
  t513 = extract<39:32>(v7277)
  t514 = extract<31:24>(v7277)
  t515 = extract<23:16>(v7277)
  t516 = extract<15:8>(v7277)
  t517 = extract<63:56>(v7366)
  t518 = extract<55:48>(v7366)
  t519 = extract<47:40>(v7366)
  t520 = extract<39:32>(v7366)
  t521 = extract<31:24>(v7366)
  t522 = extract<23:16>(v7366)
  t523 = extract<15:8>(v7366)
  t524 = extract<63:56>(v7395)
  t525 = extract<55:48>(v7395)
  t526 = extract<47:40>(v7395)
  t527 = extract<39:32>(v7395)
  t528 = extract<31:24>(v7395)
  t529 = extract<23:16>(v7395)
  t530 = extract<15:8>(v7395)
  t531 = extract<63:56>(v7438)
  t532 = extract<55:48>(v7438)
  t533 = extract<47:40>(v7438)
  t534 = extract<39:32>(v7438)
  t535 = extract<31:24>(v7438)
  t536 = extract<23:16>(v7438)
  t537 = extract<15:8>(v7438)
  t538 = extract<63:56>(v7507)
  t539 = extract<55:48>(v7507)
  t540 = extract<47:40>(v7507)
  t541 = extract<39:32>(v7507)
  t542 = extract<31:24>(v7507)
  t543 = extract<23:16>(v7507)
  t544 = extract<15:8>(v7507)
  t545 = extract<63:56>(v7540)
  t546 = extract<55:48>(v7540)
  t547 = extract<47:40>(v7540)
  t548 = extract<39:32>(v7540)
  t549 = extract<31:24>(v7540)
  t550 = extract<23:16>(v7540)
  t551 = extract<15:8>(v7540)
  t552 = extract<63:56>(v7575)
  t553 = extract<55:48>(v7575)
  t554 = extract<47:40>(v7575)
  t555 = extract<39:32>(v7575)
  t556 = extract<31:24>(v7575)
  t557 = extract<23:16>(v7575)
  t558 = extract<15:8>(v7575)
  t559 = extract<63:56>(v7807)
  t560 = extract<55:48>(v7807)
  t561 = extract<47:40>(v7807)
  t562 = extract<39:32>(v7807)
  t563 = extract<31:24>(v7807)
  t564 = extract<23:16>(v7807)
  t565 = extract<15:8>(v7807)
  t566 = extract<63:56>(v7797)
  t567 = extract<55:48>(v7797)
  t568 = extract<47:40>(v7797)
  t569 = extract<39:32>(v7797)
  t570 = extract<31:24>(v7797)
  t571 = extract<23:16>(v7797)
  t572 = extract<15:8>(v7797)
  t573 = (extract<31:0>(v7886) ^ extract<31:0>(v7908))
  t574 = (0xdce8e649 * v7964)
  t575 = (extract<31:0>(v7935) ^ extract<31:0>(v7957))
  t576 = (0xddcdd8db * v7977)
  t577 = (v7985 ^ v7972)
  t578 = ((extract<7:0>(v7990) ^ 0x2e) + 0xd1)
  t579 = zext<?>(v8028)
  t580 = extract<63:56>(v8175)
  t581 = extract<55:48>(v8175)
  t582 = extract<47:40>(v8175)
  t583 = extract<39:32>(v8175)
  t584 = extract<31:24>(v8175)
  t585 = extract<23:16>(v8175)
  t586 = extract<15:8>(v8175)
  t587 = ((((v3740 == 0) ? 0x1 : 0x0) | (((v3862 == 0) ? 0x1 : 0x0) | v3993)) & 0x30)
  t588 = zext<?>(v8253)
  t589 = extract<63:56>(v8268)
  t590 = extract<55:48>(v8268)
  t591 = extract<47:40>(v8268)
  t592 = extract<39:32>(v8268)
  t593 = extract<31:24>(v8268)
  t594 = extract<23:16>(v8268)
  t595 = extract<15:8>(v8268)
  t596 = extract<63:56>(v8327)
  t597 = extract<55:48>(v8327)
  t598 = extract<47:40>(v8327)
  t599 = extract<39:32>(v8327)
  t600 = extract<31:24>(v8327)
  t601 = extract<23:16>(v8327)
  t602 = extract<15:8>(v8327)
  t603 = extract<63:56>(v8399)
  t604 = extract<55:48>(v8399)
  t605 = extract<47:40>(v8399)
  t606 = extract<39:32>(v8399)
  t607 = extract<31:24>(v8399)
  t608 = extract<23:16>(v8399)
  t609 = extract<15:8>(v8399)
  t610 = extract<63:56>(v8509)
  t611 = extract<55:48>(v8509)
  t612 = extract<47:40>(v8509)
  t613 = extract<39:32>(v8509)
  t614 = extract<31:24>(v8509)
  t615 = extract<23:16>(v8509)
  t616 = extract<15:8>(v8509)
  t617 = extract<63:56>(v8566)
  t618 = extract<55:48>(v8566)
  t619 = extract<47:40>(v8566)
  t620 = extract<39:32>(v8566)
  t621 = extract<31:24>(v8566)
  t622 = extract<23:16>(v8566)
  t623 = extract<15:8>(v8566)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140246dfe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416ef066: mov rbp, rsp
    rbp = v2770;

    // 0x1416ef070: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1416ef078: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1416ef087: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1416ef08f: mov r11, r12
    r11 = v2673;

    // 0x1416ef0cf: imul r9, rsi
    r9 = v2858;

    // 0x1416ef0d3: mov rbx, rsi
    rbx = v2837;

    // 0x1416ef118: mov rax, r12
    rax = v2945;

    // 0x1416ef12b: imul rcx, rdi
    rcx = v2973;

    // 0x1416ef141: mov rdi, rdx
    rdi = v3002;

    // 0x1416ef164: imul rdx, rdi
    rdx = v3033;

    // 0x1416ef1be: lea rdx, [rax + r8]
    rdx = t1;

    // 0x1416ef1c2: imul rdx, rbx
    rdx = v3159;

    // 0x1416ef1ca: mov rax, rcx
    rax = v3119;

    // 0x1416ef1cd: sub rax, rdx
    rax = t2;

    // 0x1416ef1d0: imul rax, rdi
    rax = v3178;

    // 0x1416ef1e8: add rdx, rcx
    rdx = t3;

    // 0x1416ef1eb: mov r8, rdx
    r8 = v3211;

    // 0x1416ef203: mov rsi, r9
    rsi = v3232;

    // 0x1416ef20d: mov rcx, rsi
    rcx = v3245;

    // 0x1416ef214: mov rdi, rsi
    rdi = v3245;

    // 0x1416ef21e: add r8, rax
    r8 = t4;

    // 0x1416ef236: mov rdx, r9
    rdx = v3232;

    // 0x1416ef240: mov rcx, rdx
    rcx = v3315;

    // 0x1416ef247: mov rsi, rdx
    rsi = v3315;

    // 0x1416ef24e: shr rsi, cl
    rsi = v3330;

    // 0x1416ef272: mov rsi, r9
    rsi = v3232;

    // 0x1416ef27c: mov rcx, rsi
    rcx = v3382;

    // 0x1416ef283: mov r8, rsi
    r8 = v3382;

    // 0x1416ef2ba: mov rsi, r9
    rsi = v3232;

    // 0x1416ef2c4: mov rcx, rsi
    rcx = v3476;

    // 0x1416ef2cb: mov r8, rsi
    r8 = v3476;

    // 0x1416ef2f1: mov rdi, rdx
    rdi = v3540;

    // 0x1416ef2f4: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x1416ef30c: imul rdx, rcx
    rdx = t5;

    // 0x1416ef317: mov ecx, edx
    rcx = t6;

    // 0x1416ef323: mov r8, rcx
    r8 = v3575;

    // 0x1416ef326: mov r10, rcx
    r10 = v3575;

    // 0x1416ef329: xor r8, rsi
    r8 = t7;

    // 0x1416ef32c: imul r8, rsi
    r8 = t8;

    // 0x1416ef330: mov rcx, r8
    rcx = v3590;

    // 0x1416ef333: shr rcx, 0x3c
    rcx = t9;

    // 0x1416ef337: mov rdx, r8
    rdx = v3590;

    // 0x1416ef33a: shr rdx, 0x20
    rdx = t10;

    // 0x1416ef33e: shr rdx, cl
    rdx = t11;

    // 0x1416ef347: xor rdx, r8
    rdx = t12;

    // 0x1416ef34a: imul rdx, rsi
    rdx = t13;

    // 0x1416ef358: mov rsi, r10
    rsi = v3581;

    // 0x1416ef35b: xor rsi, rax
    rsi = t14;

    // 0x1416ef35e: imul rsi, rax
    rsi = t15;

    // 0x1416ef362: mov rcx, rsi
    rcx = v3659;

    // 0x1416ef365: shr rcx, 0x3c
    rcx = t16;

    // 0x1416ef369: mov rdi, rsi
    rdi = v3659;

    // 0x1416ef36c: shr rdi, 0x20
    rdi = t17;

    // 0x1416ef370: shr rdi, cl
    rdi = t18;

    // 0x1416ef373: xor rdi, rsi
    rdi = t19;

    // 0x1416ef376: imul rdi, rax
    rdi = t20;

    // 0x1416ef383: xor rdx, rdi
    rdx = t21;

    // 0x1416ef392: xor rcx, rdx
    rcx = t22;

    // 0x1416ef39c: setne al
    rax = t23;

    // 0x1416ef39f: mov r13, rax
    r13 = v3753;

    // 0x1416ef3b3: mov rdx, r10
    rdx = v3581;

    // 0x1416ef3bd: xor rdx, rax
    rdx = t24;

    // 0x1416ef3c0: imul rdx, rax
    rdx = t25;

    // 0x1416ef3c4: mov rcx, rdx
    rcx = v3790;

    // 0x1416ef3c7: shr rcx, 0x3c
    rcx = t26;

    // 0x1416ef3cb: mov rsi, rdx
    rsi = v3790;

    // 0x1416ef3ce: shr rsi, 0x20
    rsi = t27;

    // 0x1416ef3d2: shr rsi, cl
    rsi = t28;

    // 0x1416ef3d5: xor rsi, rdx
    rsi = t29;

    // 0x1416ef3d8: imul rsi, rax
    rsi = t30;

    // 0x1416ef3dc: xor rsi, rdi
    rsi = t31;

    // 0x1416ef3f2: xor rcx, rsi
    rcx = t32;

    // 0x1416ef3fc: setne bl
    rbx = t33;

    // 0x1416ef410: mov rdx, r10
    rdx = v3581;

    // 0x1416ef413: xor rdx, rax
    rdx = t34;

    // 0x1416ef416: imul rdx, rax
    rdx = t35;

    // 0x1416ef41a: mov rcx, rdx
    rcx = v3899;

    // 0x1416ef41d: shr rcx, 0x3c
    rcx = t36;

    // 0x1416ef421: mov rsi, rdx
    rsi = v3899;

    // 0x1416ef424: shr rsi, 0x20
    rsi = t37;

    // 0x1416ef428: shr rsi, cl
    rsi = t38;

    // 0x1416ef42b: xor rsi, rdx
    rsi = t39;

    // 0x1416ef42e: imul rsi, rax
    rsi = t40;

    // 0x1416ef432: xor rsi, rdi
    rsi = t41;

    // 0x1416ef447: sete dl
    rdx = t42;

    // 0x1416ef451: setne r11b
    r11 = t43;

    // 0x1416ef466: mov rsi, r9
    rsi = v3232;

    // 0x1416ef470: mov rcx, rsi
    rcx = v4007;

    // 0x1416ef477: mov rax, rsi
    rax = v4007;

    // 0x1416ef48b: mov rdx, r9
    rdx = v3232;

    // 0x1416ef495: mov rcx, rdx
    rcx = v4047;

    // 0x1416ef49c: mov r10, rdx
    r10 = v4047;

    // 0x1416ef4da: mov rdx, r9
    rdx = v3232;

    // 0x1416ef4e4: mov rcx, rdx
    rcx = v4143;

    // 0x1416ef4eb: mov rsi, rdx
    rsi = v4143;

    // 0x1416ef529: mov rcx, r9
    rcx = v4226;

    // 0x1416ef530: mov rsi, r9
    rsi = v4226;

    // 0x1416ef557: mov r9, r14
    r9 = v2807;

    // 0x1416ef55d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3004;

    // 0x1416ef564: or rax, qword ptr [rbp - 0xe8]
    rax = v4295;

    // 0x1416ef577: or rcx, rax
    rcx = v4302;

    // 0x1416ef57a: or r11, rcx
    r11 = t44;

    // 0x1416ef57d: mov rsi, r13
    rsi = v3755;

    // 0x1416ef580: or rsi, rbx
    rsi = t45;

    // 0x1416ef583: or rsi, r11
    rsi = t46;

    // 0x1416ef590: mov rax, rsi
    rax = v4355;

    // 0x1416ef593: mul rcx
    rax = t47;
    rdx = t48;

    // 0x1416ef596: mov r8, rax
    r8 = v4366;

    // 0x1416ef599: mov rcx, rdx
    rcx = v4367;

    // 0x1416ef5a6: imul rax, rsi
    rax = t49;

    // 0x1416ef5aa: add rcx, rax
    rcx = t50;

    // 0x1416ef5b7: imul r10, rsi
    r10 = t51;

    // 0x1416ef5c5: mov rax, rsi
    rax = v4355;

    // 0x1416ef5c8: mul rdx
    rax = t52;
    rdx = t53;

    // 0x1416ef5cb: mov rbx, rax
    rbx = v4399;

    // 0x1416ef5ce: add rdx, r10
    rdx = t54;

    // 0x1416ef5db: add rbx, rsi
    rbx = t55;

    // 0x1416ef5ef: adc rax, rdx
    rax = t56;

    // 0x1416ef603: add rax, r8
    rax = t57;

    // 0x1416ef606: mov r13, rax
    r13 = v4458;

    // 0x1416ef61a: adc rax, rcx
    rax = t58;

    // 0x1416ef64e: mov rax, r12
    rax = v2945;

    // 0x1416ef661: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2870;

    // 0x1416ef665: imul rcx, rdx
    rcx = v4548;

    // 0x1416ef669: mov r8, qword ptr [rbp - 8]
    r8 = v2792;

    // 0x1416ef6a8: imul rsi, rdx
    rsi = v4630;

    // 0x1416ef6bf: imul rax, qword ptr [rbp - 0x48]
    rax = v4660;

    // 0x1416ef6ea: imul rdx, r14
    rdx = v4699;

    // 0x1416ef6f8: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2809;

    // 0x1416ef6ff: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x1416ef706: mov r8, rdi
    r8 = v4748;

    // 0x1416ef717: mov rax, r8
    rax = v4752;

    // 0x1416ef71d: mov rcx, rax
    rcx = v4763;

    // 0x1416ef72e: mov r8, rdi
    r8 = v4748;

    // 0x1416ef744: mov r14, r8
    r14 = v4774;

    // 0x1416ef758: imul r10, qword ptr [rbp - 0x30]
    r10 = v4519;

    // 0x1416ef764: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3140;

    // 0x1416ef775: mov rdi, qword ptr [r11 + 0x30]
    rdi = v2050;

    // 0x1416ef779: add rdi, r8
    rdi = t59;

    // 0x1416ef7a4: add rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x1416ef7b2: add rax, rcx
    rax = v4768;

    // 0x1416ef7c1: mov rsi, rax
    rsi = v4918;

    // 0x1416ef7c7: add rsi, rsi
    rsi = v4938;

    // 0x1416ef7d4: lea rcx, [rax + rdi]
    rcx = v4953;

    // 0x1416ef7d8: mov r8, rcx
    r8 = v4955;

    // 0x1416ef7db: sub rcx, rsi
    rcx = v4955;

    // 0x1416ef7e4: mov rsi, rax
    rsi = v4918;

    // 0x1416ef82a: mov rcx, r14
    rcx = v4792;

    // 0x1416ef843: mov rax, rcx
    rax = v5107;

    // 0x1416ef849: mov r8, rax
    r8 = v5122;

    // 0x1416ef84c: mov r9, rdx
    r9 = v5123;

    // 0x1416ef84f: add r9, rcx
    r9 = v5107;

    // 0x1416ef85c: mov rax, r14
    rax = v4792;

    // 0x1416ef865: mov rcx, rax
    rcx = v5150;

    // 0x1416ef868: add r9, rsi
    r9 = v5116;

    // 0x1416ef86b: add rcx, r8
    rcx = v5127;

    // 0x1416ef871: mov r8, rdx
    r8 = v5173;

    // 0x1416ef8a7: mov r10, rcx
    r10 = v5165;

    // 0x1416ef8b4: mov rdx, rcx
    rdx = v5165;

    // 0x1416ef8e8: mov r8, rcx
    r8 = v5165;

    // 0x1416ef8fb: mov r9, rcx
    r9 = v5165;

    // 0x1416ef937: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x1416ef941: mov rdi, qword ptr [r11 + 8]
    rdi = v2048;

    // 0x1416ef957: mov rdi, qword ptr [r11 + 0x50]
    rdi = v2054;

    // 0x1416ef962: mov rdi, qword ptr [r11 + 0x88]
    rdi = v2058;

    // 0x1416ef970: mov rdi, qword ptr [r11 + 0xe8]
    rdi = v2051;

    // 0x1416ef97e: mov rdi, qword ptr [r11 + 0xf8]
    rdi = v2053;

    // 0x1416ef99a: mov rdi, qword ptr [r11 + 0x170]
    rdi = v2049;

    // 0x1416ef9b2: mov r10, qword ptr [rbp - 0x20]
    r10 = v3072;

    // 0x1416ef9b6: mov r11, qword ptr [rbp - 0x60]
    r11 = v3274;

    // 0x1416ef9e0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5173;

    // 0x1416efa23: btr r10, 0x3f
    r10 = v5672;

    // 0x1416efa28: mov r9, qword ptr [rbp - 8]
    r9 = v5076;

    // 0x1416efa2f: add r10, rax
    r10 = v5792;

    // 0x1416efa36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4792;

    // 0x1416efa3a: mov r8, rsi
    r8 = v5831;

    // 0x1416efa4b: mov rax, r8
    rax = v5835;

    // 0x1416efa51: mov rcx, rax
    rcx = v5846;

    // 0x1416efa67: mov rdx, rsi
    rdx = v5831;

    // 0x1416efa81: mov rsi, r10
    rsi = v5812;

    // 0x1416efa84: mov r14, qword ptr [rbp - 0x38]
    r14 = v2870;

    // 0x1416efa8c: add rax, rcx
    rax = v5851;

    // 0x1416efa9b: add rcx, rax
    rcx = v5930;

    // 0x1416efaab: add rdi, rdi
    rdi = v5942;

    // 0x1416efaae: mov r8, rcx
    r8 = v5932;

    // 0x1416efab1: sub rcx, rdi
    rcx = v5932;

    // 0x1416efab7: mov rdi, rax
    rdi = v5914;

    // 0x1416efac0: mov rdx, rax
    rdx = v5914;

    // 0x1416efaff: mov rax, rdi
    rax = v6085;

    // 0x1416efb02: sub rax, rsi
    rax = v6104;

    // 0x1416efb0a: add rax, rsi
    rax = v5910;

    // 0x1416efb0d: add rax, r9
    rax = v5802;

    // 0x1416efb1a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3232;

    // 0x1416efb25: mov rcx, rdi
    rcx = v6145;

    // 0x1416efb2c: mov r12, rdi
    r12 = v6145;

    // 0x1416efb43: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x1416efb4a: mov r9, rdx
    r9 = v6183;

    // 0x1416efb4d: xor r9, r8
    r9 = t60;

    // 0x1416efb50: imul r9, r8
    r9 = t61;

    // 0x1416efb54: mov rcx, r9
    rcx = v6194;

    // 0x1416efb57: shr rcx, 0x3c
    rcx = t62;

    // 0x1416efb5b: mov rdi, r9
    rdi = v6194;

    // 0x1416efb5e: shr rdi, 0x20
    rdi = t63;

    // 0x1416efb62: shr rdi, cl
    rdi = t64;

    // 0x1416efb6d: xor rdi, r9
    rdi = t65;

    // 0x1416efb70: imul rdi, r8
    rdi = t66;

    // 0x1416efb7e: mov r8, rdx
    r8 = v6183;

    // 0x1416efb81: xor r8, rsi
    r8 = t67;

    // 0x1416efb84: imul r8, rsi
    r8 = t68;

    // 0x1416efb88: mov rcx, r8
    rcx = v6256;

    // 0x1416efb8b: shr rcx, 0x3c
    rcx = t69;

    // 0x1416efb8f: mov r9, r8
    r9 = v6256;

    // 0x1416efb92: shr r9, 0x20
    r9 = t70;

    // 0x1416efb96: shr r9, cl
    r9 = t71;

    // 0x1416efb99: xor r9, r8
    r9 = t72;

    // 0x1416efb9c: imul r9, rsi
    r9 = t73;

    // 0x1416efba0: xor r9, rdi
    r9 = t74;

    // 0x1416efbad: mov r8, rdx
    r8 = v6183;

    // 0x1416efbb0: xor r8, rsi
    r8 = t75;

    // 0x1416efbb3: imul r8, rsi
    r8 = t76;

    // 0x1416efbb7: mov rcx, r8
    rcx = v6314;

    // 0x1416efbba: shr rcx, 0x3c
    rcx = t77;

    // 0x1416efbbe: mov r10, r8
    r10 = v6314;

    // 0x1416efbc1: shr r10, 0x20
    r10 = t78;

    // 0x1416efbc5: shr r10, cl
    r10 = t79;

    // 0x1416efbd2: xor rcx, r9
    rcx = t80;

    // 0x1416efbd5: xor r10, r8
    r10 = t81;

    // 0x1416efbd8: imul r10, rsi
    r10 = t82;

    // 0x1416efbdc: xor r10, rdi
    r10 = t83;

    // 0x1416efbe9: xor rsi, r10
    rsi = t84;

    // 0x1416efc08: sub r8, r9
    r8 = v6393;

    // 0x1416efc0b: imul r8, qword ptr [rbp - 0x30]
    r8 = v6395;

    // 0x1416efc10: or rsi, rcx
    rsi = t85;

    // 0x1416efc1d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4572;

    // 0x1416efc29: sete bl
    rbx = t86;

    // 0x1416efc36: mov r10, rdx
    r10 = v6183;

    // 0x1416efc39: xor r10, rsi
    r10 = t87;

    // 0x1416efc3c: imul r10, rsi
    r10 = t88;

    // 0x1416efc40: mov rcx, r10
    rcx = v6444;

    // 0x1416efc43: shr rcx, 0x3c
    rcx = t89;

    // 0x1416efc47: mov r11, r10
    r11 = v6444;

    // 0x1416efc4a: shr r11, 0x20
    r11 = t90;

    // 0x1416efc4e: shr r11, cl
    r11 = t91;

    // 0x1416efc5b: mov r15, qword ptr [rbp - 0x100]
    r15 = v4727;

    // 0x1416efc66: xor r11, r10
    r11 = t92;

    // 0x1416efc69: imul r11, rsi
    r11 = t93;

    // 0x1416efc6d: mov rcx, r14
    rcx = v5908;

    // 0x1416efc70: and cl, bl
    rcx = t94;

    // 0x1416efc72: xor r11, rdi
    r11 = t95;

    // 0x1416efc85: sete r13b
    r13 = t96;

    // 0x1416efc89: movzx eax, cl
    rax = t97;

    // 0x1416efc8c: and r13d, eax
    r13 = t98;

    // 0x1416efc99: xor rdx, rax
    rdx = t99;

    // 0x1416efc9c: imul rdx, rax
    rdx = t100;

    // 0x1416efca0: mov rcx, rdx
    rcx = v6555;

    // 0x1416efca3: shr rcx, 0x3c
    rcx = t101;

    // 0x1416efca7: mov r11, rdx
    r11 = v6555;

    // 0x1416efcaa: shr r11, 0x20
    r11 = t102;

    // 0x1416efcae: shr r11, cl
    r11 = t103;

    // 0x1416efcb1: xor r11, rdx
    r11 = t104;

    // 0x1416efcb4: imul r11, rax
    r11 = t105;

    // 0x1416efcb8: xor r11, rdi
    r11 = t106;

    // 0x1416efcbb: add r8, r9
    r8 = v6403;

    // 0x1416efcbe: mov rcx, r11
    rcx = v6595;

    // 0x1416efcc1: sub rcx, r8
    rcx = t107;

    // 0x1416efcce: add rdx, rcx
    rdx = t108;

    // 0x1416efcd1: imul rdx, r13
    rdx = t109;

    // 0x1416efcd5: add rdx, r8
    rdx = t110;

    // 0x1416efcd8: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4289;

    // 0x1416efce2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2919;

    // 0x1416efcf3: sub rsi, rdx
    rsi = t111;

    // 0x1416efcfd: imul rsi, rax
    rsi = v6657;

    // 0x1416efd01: mov rax, qword ptr [rbp - 0x88]
    rax = v3857;

    // 0x1416efd08: or rax, qword ptr [rbp - 0x98]
    rax = t112;

    // 0x1416efd0f: sete cl
    rcx = t113;

    // 0x1416efd12: and cl, dil
    rcx = t114;

    // 0x1416efd15: movzx ecx, cl
    rcx = t115;

    // 0x1416efd18: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3970;

    // 0x1416efd1f: and r9d, ecx
    r9 = t116;

    // 0x1416efd33: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3581;

    // 0x1416efd3a: xor r8, rdi
    r8 = t117;

    // 0x1416efd3d: imul r8, rdi
    r8 = t118;

    // 0x1416efd41: mov rcx, r8
    rcx = v6736;

    // 0x1416efd44: shr rcx, 0x3c
    rcx = t119;

    // 0x1416efd48: mov r15, r8
    r15 = v6736;

    // 0x1416efd4b: shr r15, 0x20
    r15 = t120;

    // 0x1416efd4f: shr r15, cl
    r15 = t121;

    // 0x1416efd52: xor r15, r8
    r15 = t122;

    // 0x1416efd55: imul r15, rdi
    r15 = t123;

    // 0x1416efd59: xor r15, qword ptr [rbp - 0x90]
    r15 = t124;

    // 0x1416efd60: mov rcx, r15
    rcx = v6776;

    // 0x1416efd63: sub rcx, rdx
    rcx = t125;

    // 0x1416efd66: sub rcx, rsi
    rcx = t126;

    // 0x1416efd73: add rdi, rcx
    rdi = t127;

    // 0x1416efd80: mov r8, qword ptr [rbp - 0x40]
    r8 = v3232;

    // 0x1416efd8b: mov rax, r8
    rax = v6822;

    // 0x1416efd92: mov rbx, r8
    rbx = v6822;

    // 0x1416efda9: imul rdi, r9
    rdi = t128;

    // 0x1416efdad: lea rcx, [rsi + rdi]
    rcx = t129;

    // 0x1416efdb1: add rcx, rdx
    rcx = t130;

    // 0x1416efdb4: mov r8, rbx
    r8 = v6864;

    // 0x1416efdb7: sub r8, rdx
    r8 = t131;

    // 0x1416efdba: sub r8, rsi
    r8 = t132;

    // 0x1416efdbd: sub r8, rdi
    r8 = t133;

    // 0x1416efdcc: mov rax, qword ptr [rbp - 0x28]
    rax = v3004;

    // 0x1416efde3: sub rsi, rcx
    rsi = t134;

    // 0x1416efded: imul rsi, rax
    rsi = v6958;

    // 0x1416efdf1: sub r8, rsi
    r8 = t135;

    // 0x1416efdfe: add rax, r8
    rax = t136;

    // 0x1416efe01: add rcx, qword ptr [rbp - 0xd8]
    rcx = t137;

    // 0x1416efe08: add rcx, rsi
    rcx = t138;

    // 0x1416efe0f: add rcx, rax
    rcx = v7009;

    // 0x1416efe1c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5515;

    // 0x1416efe23: imul rax, rsi
    rax = t139;

    // 0x1416efe27: mov r8, qword ptr [rbp - 0x18]
    r8 = v6418;

    // 0x1416efe2b: sub rsi, r8
    rsi = v7031;

    // 0x1416efe2e: mov rdi, rsi
    rdi = v7039;

    // 0x1416efe31: mov r9, qword ptr [rbp - 0x10]
    r9 = v3619;

    // 0x1416efe39: add r8, rdi
    r8 = v7051;

    // 0x1416efe3c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5554;

    // 0x1416efe43: sub rdx, r8
    rdx = v7063;

    // 0x1416efe4d: mov r14, r8
    r14 = v7055;

    // 0x1416efe54: mov r8, rdx
    r8 = v7065;

    // 0x1416efe57: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3701;

    // 0x1416efe5b: imul r8, rdx
    r8 = v7097;

    // 0x1416efe5f: add rdi, r8
    rdi = v7101;

    // 0x1416efe62: sub rsi, rdi
    rsi = t140;

    // 0x1416efe65: mov r10, r13
    r10 = v6539;

    // 0x1416efe68: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6665;

    // 0x1416efe6c: or r10, rdi
    r10 = t141;

    // 0x1416efe73: imul rsi, r10
    rsi = t142;

    // 0x1416efe77: sub rax, r14
    rax = v7033;

    // 0x1416efe7a: sub rax, r8
    rax = t143;

    // 0x1416efe7d: add r8, rsi
    r8 = t144;

    // 0x1416efe84: sub rax, rsi
    rax = t145;

    // 0x1416efe87: sub r11, r12
    r11 = t146;

    // 0x1416efe94: add r8, r11
    r8 = t147;

    // 0x1416efea5: imul r8, r13
    r8 = t148;

    // 0x1416efeb3: add rcx, r9
    rcx = t149;

    // 0x1416efeb6: add rcx, 0x580fa
    rcx = t150;

    // 0x1416efecb: add r14, rsi
    r14 = v7247;

    // 0x1416efece: imul r14, rdx
    r14 = v7249;

    // 0x1416efed8: imul r9, r13
    r9 = t151;

    // 0x1416efedc: mov r10, r9
    r10 = v7277;

    // 0x1416efee6: or r13, rdx
    r13 = t152;

    // 0x1416efef8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4792;

    // 0x1416eff00: mov rcx, qword ptr [rbp - 8]
    rcx = v5076;

    // 0x1416eff04: add rcx, r13
    rcx = v7313;

    // 0x1416eff0e: mov rcx, rdi
    rcx = v7123;

    // 0x1416eff11: imul r9, rdi
    r9 = v7334;

    // 0x1416eff15: add r13, r9
    r13 = v7344;

    // 0x1416eff18: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6085;

    // 0x1416eff1f: add r8, r12
    r8 = t153;

    // 0x1416eff33: sub r11, r8
    r11 = t154;

    // 0x1416eff36: imul r11, rcx
    r11 = v7387;

    // 0x1416eff3e: sub r15, r8
    r15 = t155;

    // 0x1416eff41: sub r15, r11
    r15 = t156;

    // 0x1416eff4e: add r13, r15
    r13 = t157;

    // 0x1416eff51: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6707;

    // 0x1416eff58: imul r13, r12
    r13 = t158;

    // 0x1416eff63: sub rbx, r8
    rbx = t159;

    // 0x1416eff66: sub rbx, r11
    rbx = t160;

    // 0x1416eff69: sub rbx, r13
    rbx = t161;

    // 0x1416eff76: add r8, rbx
    r8 = t162;

    // 0x1416eff79: mov r11, r8
    r11 = v7479;

    // 0x1416eff7c: sub rsi, r10
    rsi = t163;

    // 0x1416eff89: add r8, rsi
    r8 = t164;

    // 0x1416eff8c: imul r8, rcx
    r8 = v7499;

    // 0x1416eff97: sub rsi, r8
    rsi = t165;

    // 0x1416effa4: add rcx, rsi
    rcx = t166;

    // 0x1416effa7: imul rcx, r12
    rcx = t167;

    // 0x1416effaf: sub rsi, rcx
    rsi = t168;

    // 0x1416effbc: add rcx, rsi
    rcx = t169;

    // 0x1416effbf: mov r8, qword ptr [rbp - 0x40]
    r8 = v6966;

    // 0x1416effc3: imul rcx, r8
    rcx = v7565;

    // 0x1416effcb: sub rsi, rcx
    rsi = t170;

    // 0x1416effd8: add rcx, rsi
    rcx = t171;

    // 0x1416effdb: mov rsi, rcx
    rsi = v7600;

    // 0x1416effe8: mov rcx, rdx
    rcx = v7307;

    // 0x1416effef: mov rbx, qword ptr [rbp - 8]
    rbx = v7315;

    // 0x1416efffd: mov rdx, rdi
    rdx = v7358;

    // 0x1416f0000: sub rdx, r10
    rdx = v7640;

    // 0x1416f0003: imul rdx, r8
    rdx = v7642;

    // 0x1416f0011: sub rcx, r10
    rcx = v7673;

    // 0x1416f0017: mov r13, qword ptr [rbp - 0x48]
    r13 = v6931;

    // 0x1416f0033: or r13, r8
    r13 = v7573;

    // 0x1416f0036: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7055;

    // 0x1416f003a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7163;

    // 0x1416f003e: add rcx, rsi
    rcx = v7753;

    // 0x1416f0041: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7065;

    // 0x1416f0048: sub rdx, rsi
    rdx = t172;

    // 0x1416f004b: imul rax, r12
    rax = t173;

    // 0x1416f004f: add rcx, rax
    rcx = t174;

    // 0x1416f0052: sub rdx, rax
    rdx = t175;

    // 0x1416f0055: imul rdx, r13
    rdx = v7785;

    // 0x1416f0059: add rdx, rcx
    rdx = t176;

    // 0x1416f005c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2809;

    // 0x1416f0063: mov rax, qword ptr [rbp - 0x10]
    rax = v7228;

    // 0x1416f006e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4481;

    // 0x1416f0075: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5528;

    // 0x1416f0080: mov rax, qword ptr [rbp - 0x138]
    rax = v4458;

    // 0x1416f008a: add rdx, rcx
    rdx = v7835;

    // 0x1416f008d: add rdx, qword ptr [rbp - 0x140]
    rdx = v4804;

    // 0x1416f00a2: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3581;

    // 0x1416f00a9: mov rsi, r15
    rsi = v7875;

    // 0x1416f00ac: xor rsi, rdi
    rsi = t177;

    // 0x1416f00af: imul rsi, rdi
    rsi = t178;

    // 0x1416f00b3: mov rcx, rsi
    rcx = v7886;

    // 0x1416f00b6: shr rcx, 0x3c
    rcx = t179;

    // 0x1416f00ba: mov rdx, rsi
    rdx = v7886;

    // 0x1416f00bd: shr rdx, 0x20
    rdx = t180;

    // 0x1416f00c1: shr rdx, cl
    rdx = t181;

    // 0x1416f00d2: xor r15, rbx
    r15 = t182;

    // 0x1416f00d5: imul r15, rbx
    r15 = t183;

    // 0x1416f00d9: mov rcx, r15
    rcx = v7935;

    // 0x1416f00dc: shr rcx, 0x3c
    rcx = t184;

    // 0x1416f00e0: mov rax, r15
    rax = v7935;

    // 0x1416f00e3: shr rax, 0x20
    rax = t185;

    // 0x1416f00e7: shr rax, cl
    rax = t186;

    // 0x1416f00ea: xor esi, edx
    rsi = t187;

    // 0x1416f00ec: imul edi, esi
    rdi = t188;

    // 0x1416f00ef: xor r15d, eax
    r15 = t189;

    // 0x1416f00f2: imul ebx, r15d
    rbx = t190;

    // 0x1416f00f6: xor ebx, edi
    rbx = t191;

    // 0x1416f00f8: xor bl, 0x2e
    rbx = t192;

    // 0x1416f00fb: add bl, 0xd1
    rbx = t193;

    // 0x1416f00fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4836;

    // 0x1416f0105: mov rax, qword ptr [rbp - 0x110]
    rax = v5606;

    // 0x1416f010c: lea rsi, [rdi + rax]
    rsi = t194;

    // 0x1416f0110: and rax, 0xffffffffffffff00
    rax = t195;

    // 0x1416f0116: mov rcx, rax
    rcx = v8019;

    // 0x1416f0119: movzx eax, bl
    rax = t196;

    // 0x1416f011c: or rax, rcx
    rax = t197;

    // 0x1416f0129: imul r8, rax
    r8 = t198;

    // 0x1416f0137: mov rax, qword ptr [rbp - 0x118]
    rax = v5567;

    // 0x1416f013e: imul rdx, rax
    rdx = t199;

    // 0x1416f0142: add rax, rdi
    rax = t200;

    // 0x1416f0145: add rdx, rdi
    rdx = t201;

    // 0x1416f0148: add r8, rdi
    r8 = t202;

    // 0x1416f014b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7125;

    // 0x1416f014f: imul rax, rcx
    rax = t203;

    // 0x1416f0153: sub rdx, rax
    rdx = t204;

    // 0x1416f0156: mov rdi, r12
    rdi = v7436;

    // 0x1416f0159: imul rdx, r12
    rdx = t205;

    // 0x1416f015d: imul rsi, rcx
    rsi = t206;

    // 0x1416f0161: sub r8, rsi
    r8 = t207;

    // 0x1416f0164: imul r8, r12
    r8 = t208;

    // 0x1416f0168: or rdi, rcx
    rdi = t209;

    // 0x1416f016b: imul rdi, qword ptr [rbp - 0x148]
    rdi = t210;

    // 0x1416f0173: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3119;

    // 0x1416f017a: mov r15, qword ptr [rbp - 0x150]
    r15 = v4819;

    // 0x1416f0192: sub rbx, rdi
    rbx = t211;

    // 0x1416f0195: imul rbx, r13
    rbx = v8155;

    // 0x1416f0199: add rdi, r15
    rdi = t212;

    // 0x1416f019c: add rdi, rbx
    rdi = t213;

    // 0x1416f01a3: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3875;

    // 0x1416f01aa: or cl, byte ptr [rbp - 0x190]
    rcx = t214;

    // 0x1416f01b0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4289;

    // 0x1416f01bb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2889;

    // 0x1416f01c5: mov r12, qword ptr [rbp - 0x188]
    r12 = v3753;

    // 0x1416f01cc: or r12b, dil
    r12 = t23;

    // 0x1416f01cf: or r12b, cl
    r12 = t215;

    // 0x1416f01d2: and r12b, bl
    r12 = t216;

    // 0x1416f01d5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5541;

    // 0x1416f01dc: mov rbx, qword ptr [rbp - 0x120]
    rbx = v5580;

    // 0x1416f01e3: sub rcx, rbx
    rcx = t217;

    // 0x1416f01e6: movzx edi, r12b
    rdi = t218;

    // 0x1416f01ea: or rdi, r13
    rdi = t219;

    // 0x1416f01ed: imul rcx, rdi
    rcx = t220;

    // 0x1416f01f1: add rcx, rbx
    rcx = t221;

    // 0x1416f01f8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v8128;

    // 0x1416f01ff: mov rbx, r12
    rbx = v8287;

    // 0x1416f0202: sub rbx, rax
    rbx = t222;

    // 0x1416f0205: sub rbx, rdx
    rbx = t223;

    // 0x1416f0208: add rax, r15
    rax = t224;

    // 0x1416f020b: add rax, rdx
    rax = t225;

    // 0x1416f020e: imul rbx, r13
    rbx = v8299;

    // 0x1416f0212: add rax, rbx
    rax = t226;

    // 0x1416f0220: add r9, r10
    r9 = v7636;

    // 0x1416f0223: add r9, qword ptr [rbp - 0x20]
    r9 = v7650;

    // 0x1416f0227: add r9, qword ptr [rbp - 0x50]
    r9 = v8362;

    // 0x1416f023c: imul rax, qword ptr [rbp - 0x1a0]
    rax = t227;

    // 0x1416f0244: imul rax, rdi
    rax = t228;

    // 0x1416f0248: add rax, qword ptr [rbp - 0x198]
    rax = t229;

    // 0x1416f0256: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4437;

    // 0x1416f025d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5593;

    // 0x1416f0268: mov rax, qword ptr [rbp - 0x158]
    rax = v4416;

    // 0x1416f0272: add rdx, rcx
    rdx = v8422;

    // 0x1416f0275: add rdx, qword ptr [rbp - 0x160]
    rdx = v4878;

    // 0x1416f028a: mov rax, r12
    rax = v8287;

    // 0x1416f028d: sub rax, rsi
    rax = t230;

    // 0x1416f0290: sub rax, r8
    rax = t231;

    // 0x1416f0293: imul rax, r13
    rax = v8481;

    // 0x1416f0297: add rsi, r15
    rsi = t232;

    // 0x1416f029a: add rsi, r8
    rsi = t233;

    // 0x1416f029d: add rsi, rax
    rsi = t234;

    // 0x1416f02a7: mov rax, qword ptr [rbp - 0x90]
    rax = v7366;

    // 0x1416f02ae: add rax, qword ptr [rbp - 0xd8]
    rax = t235;

    // 0x1416f02b5: add rax, qword ptr [rbp - 0x30]
    rax = t236;

    // 0x1416f02b9: add rax, qword ptr [rbp - 0x98]
    rax = t237;

    // 0x1416f02c0: mov rcx, rax
    rcx = v8546;

    // 0x1416f02cd: add rax, rcx
    rax = t238;

    // 0x1416f02d0: add rax, qword ptr [rbp - 0x68]
    rax = v8558;

    // 0x1416f02e2: add r14, qword ptr [rbp - 0xa0]
    r14 = t239;

    // 0x1416f02e9: add r14, qword ptr [rbp - 0x88]
    r14 = t240;

    // 0x1416f02f0: add r14, qword ptr [rbp - 0x80]
    r14 = t241;

    // 0x1416f02f4: add r14, qword ptr [rbp - 0x78]
    r14 = t242;

    // 0x1416f02f8: add r14, qword ptr [rbp - 0x70]
    r14 = v8617;

    // 0x1416f0306: add rax, r14
    rax = t243;

    // 0x1416f0309: add rax, qword ptr [rbp - 0x10]
    rax = t244;

    // 0x1416f030d: mov r12, r11
    r12 = v7805;

    // 0x1416f0317: pop rbp
    rbp = v2057;

    // 0x140441cf3: mov rsp, r12
    rsp = v8651;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7797;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8175;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8268;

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
    r9 = v8327;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8370;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8399;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8509;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140441d03: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee77 = t252;
    *(uint8_t*)0x7fff001fee76 = t253;
    *(uint8_t*)0x7fff001fee75 = t254;
    *(uint8_t*)0x7fff001fee74 = t255;
    *(uint8_t*)0x7fff001fee73 = t256;
    *(uint8_t*)0x7fff001fee72 = t257;
    *(uint8_t*)0x7fff001fee71 = t258;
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
    *(uint8_t*)0x7fff001fee97 = t259;
    *(uint8_t*)0x7fff001fee96 = t260;
    *(uint8_t*)0x7fff001fee95 = t261;
    *(uint8_t*)0x7fff001fee94 = t262;
    *(uint8_t*)0x7fff001fee93 = t263;
    *(uint8_t*)0x7fff001fee92 = t264;
    *(uint8_t*)0x7fff001fee91 = t265;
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
    *(uint8_t*)0x7fff001feecf = t266;
    *(uint8_t*)0x7fff001feece = t267;
    *(uint8_t*)0x7fff001feecd = t268;
    *(uint8_t*)0x7fff001feecc = t269;
    *(uint8_t*)0x7fff001feecb = t270;
    *(uint8_t*)0x7fff001feeca = t271;
    *(uint8_t*)0x7fff001feec9 = t272;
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
    *(uint8_t*)0x7fff001fee27 = t273;
    *(uint8_t*)0x7fff001fee26 = t274;
    *(uint8_t*)0x7fff001fee25 = t275;
    *(uint8_t*)0x7fff001fee24 = t276;
    *(uint8_t*)0x7fff001fee23 = t277;
    *(uint8_t*)0x7fff001fee22 = t278;
    *(uint8_t*)0x7fff001fee21 = t279;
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
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t287;
    *(uint8_t*)0x7fff001fef3e = t288;
    *(uint8_t*)0x7fff001fef3d = t289;
    *(uint8_t*)0x7fff001fef3c = t290;
    *(uint8_t*)0x7fff001fef3b = t291;
    *(uint8_t*)0x7fff001fef3a = t292;
    *(uint8_t*)0x7fff001fef39 = t293;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef97 = t308;
    *(uint8_t*)0x7fff001fef96 = t309;
    *(uint8_t*)0x7fff001fef95 = t310;
    *(uint8_t*)0x7fff001fef94 = t311;
    *(uint8_t*)0x7fff001fef93 = t312;
    *(uint8_t*)0x7fff001fef92 = t313;
    *(uint8_t*)0x7fff001fef91 = t314;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t315;
    *(uint8_t*)0x7fff001fef9e = t316;
    *(uint8_t*)0x7fff001fef9d = t317;
    *(uint8_t*)0x7fff001fef9c = t318;
    *(uint8_t*)0x7fff001fef9b = t319;
    *(uint8_t*)0x7fff001fef9a = t320;
    *(uint8_t*)0x7fff001fef99 = t321;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140449550: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140246e0f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140246e20: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416ef065: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416ef080: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t329;
    *(uint8_t*)0x7fff001fed96 = t330;
    *(uint8_t*)0x7fff001fed95 = t331;
    *(uint8_t*)0x7fff001fed94 = t332;
    *(uint8_t*)0x7fff001fed93 = t333;
    *(uint8_t*)0x7fff001fed92 = t334;
    *(uint8_t*)0x7fff001fed91 = t335;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1416ef0ab: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb4bc62b1d72cb84e;

    // 0x1416ef0e2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6c3683ebd83d9d45;

    // 0x1416ef0e9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2889;

    // 0x1416ef0fc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6c3683ebd83d9d46;

    // 0x1416ef103: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2919;

    // 0x1416ef10e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1416ef13b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4630f75d6cbc0fe2;

    // 0x1416ef168: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3004;

    // 0x1416ef175: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3072;

    // 0x1416ef1a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3119;

    // 0x1416ef1b7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3140;

    // 0x1416ef1c6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x1416ef1e1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xc1;
    *(uint8_t*)0x7fff001fec8e = 0x2;
    *(uint8_t*)0x7fff001fec8d = 0x43;
    *(uint8_t*)0x7fff001fec8c = 0x69;
    *(uint8_t*)0x7fff001fec8b = 0x43;
    *(uint8_t*)0x7fff001fec8a = 0xfb;
    *(uint8_t*)0x7fff001fec89 = 0x4a;
    *(uint64_t*)0x7fff001fec88 = v3192;

    // 0x1416ef1ee: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2809;

    // 0x1416ef221: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t336;
    *(uint8_t*)0x7fff001fedd6 = t337;
    *(uint8_t*)0x7fff001fedd5 = t338;
    *(uint8_t*)0x7fff001fedd4 = t339;
    *(uint8_t*)0x7fff001fedd3 = t340;
    *(uint8_t*)0x7fff001fedd2 = t341;
    *(uint8_t*)0x7fff001fedd1 = t342;
    *(uint64_t*)0x7fff001fedd0 = v3274;

    // 0x1416ef297: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3300;

    // 0x1416ef2eb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd12a9ede66eb90b;

    // 0x1416ef2fb: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t343;
    *(uint8_t*)0x7fff001fec96 = t344;
    *(uint8_t*)0x7fff001fec95 = t345;
    *(uint8_t*)0x7fff001fec94 = t346;
    *(uint8_t*)0x7fff001fec93 = t347;
    *(uint8_t*)0x7fff001fec92 = t348;
    *(uint8_t*)0x7fff001fec91 = t349;
    *(uint64_t*)0x7fff001fec90 = v3544;

    // 0x1416ef310: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t350;
    *(uint8_t*)0x7fff001fec9e = t351;
    *(uint8_t*)0x7fff001fec9d = t352;
    *(uint8_t*)0x7fff001fec9c = t353;
    *(uint8_t*)0x7fff001fec9b = t354;
    *(uint8_t*)0x7fff001fec9a = t355;
    *(uint8_t*)0x7fff001fec99 = t356;
    *(uint64_t*)0x7fff001fec98 = v3559;

    // 0x1416ef317: mov ecx, edx
    *(bytes<0>*)<sym> = t357;

    // 0x1416ef343: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3619;

    // 0x1416ef37f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3701;

    // 0x1416ef395: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t358;
    *(uint8_t*)0x7fff001fed9e = t359;
    *(uint8_t*)0x7fff001fed9d = t360;
    *(uint8_t*)0x7fff001fed9c = t361;
    *(uint8_t*)0x7fff001fed9b = t362;
    *(uint8_t*)0x7fff001fed9a = t363;
    *(uint8_t*)0x7fff001fed99 = t364;
    *(uint64_t*)0x7fff001fed98 = v3735;

    // 0x1416ef3a2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3753;

    // 0x1416ef3b6: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t365;
    *(uint8_t*)0x7fff001fed56 = t366;
    *(uint8_t*)0x7fff001fed55 = t367;
    *(uint8_t*)0x7fff001fed54 = t368;
    *(uint8_t*)0x7fff001fed53 = t354;
    *(uint8_t*)0x7fff001fed52 = t355;
    *(uint8_t*)0x7fff001fed51 = t356;
    *(uint64_t*)0x7fff001fed50 = v3581;

    // 0x1416ef3df: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v3695;

    // 0x1416ef3f5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t376;
    *(uint8_t*)0x7fff001fedae = t377;
    *(uint8_t*)0x7fff001fedad = t378;
    *(uint8_t*)0x7fff001fedac = t379;
    *(uint8_t*)0x7fff001fedab = t380;
    *(uint8_t*)0x7fff001fedaa = t381;
    *(uint8_t*)0x7fff001feda9 = t382;
    *(uint64_t*)0x7fff001feda8 = v3857;

    // 0x1416ef3ff: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3875;

    // 0x1416ef444: cmp rsi, rax
    *(bytes<0>*)<sym> = t383;

    // 0x1416ef44a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x1416ef455: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3983;

    // 0x1416ef4c1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x310a7c6b26c75f2a;

    // 0x1416ef4d6: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3232;

    // 0x1416ef4ff: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4094;

    // 0x1416ef50d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x51f49be555f7c4d0;

    // 0x1416ef54e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd60603dd87510694;

    // 0x1416ef5de: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t384;
    *(uint8_t*)0x7fff001fecde = t385;
    *(uint8_t*)0x7fff001fecdd = t386;
    *(uint8_t*)0x7fff001fecdc = t387;
    *(uint8_t*)0x7fff001fecdb = t388;
    *(uint8_t*)0x7fff001fecda = t389;
    *(uint8_t*)0x7fff001fecd9 = t390;
    *(uint64_t*)0x7fff001fecd8 = v4416;

    // 0x1416ef5f2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t391;
    *(uint8_t*)0x7fff001fecbe = t392;
    *(uint8_t*)0x7fff001fecbd = t393;
    *(uint8_t*)0x7fff001fecbc = t394;
    *(uint8_t*)0x7fff001fecbb = t395;
    *(uint8_t*)0x7fff001fecba = t396;
    *(uint8_t*)0x7fff001fecb9 = t397;
    *(uint64_t*)0x7fff001fecb8 = v4437;

    // 0x1416ef609: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t398;
    *(uint8_t*)0x7fff001fecfe = t399;
    *(uint8_t*)0x7fff001fecfd = t400;
    *(uint8_t*)0x7fff001fecfc = t401;
    *(uint8_t*)0x7fff001fecfb = t402;
    *(uint8_t*)0x7fff001fecfa = t403;
    *(uint8_t*)0x7fff001fecf9 = t404;
    *(uint64_t*)0x7fff001fecf8 = v4458;

    // 0x1416ef61d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t405;
    *(uint8_t*)0x7fff001fecc6 = t406;
    *(uint8_t*)0x7fff001fecc5 = t407;
    *(uint8_t*)0x7fff001fecc4 = t408;
    *(uint8_t*)0x7fff001fecc3 = t409;
    *(uint8_t*)0x7fff001fecc2 = t410;
    *(uint8_t*)0x7fff001fecc1 = t411;
    *(uint64_t*)0x7fff001fecc0 = v4481;

    // 0x1416ef673: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4572;

    // 0x1416ef691: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xf3;
    *(uint8_t*)0x7fff001fed6e = 0x68;
    *(uint8_t*)0x7fff001fed6d = 0xbc;
    *(uint8_t*)0x7fff001fed6c = 0x29;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0xef;
    *(uint8_t*)0x7fff001fed69 = 0x58;
    *(uint64_t*)0x7fff001fed68 = v4289;

    // 0x1416ef6f1: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0xa1;
    *(uint8_t*)0x7fff001fed35 = 0xf;
    *(uint8_t*)0x7fff001fed34 = 0x24;
    *(uint8_t*)0x7fff001fed33 = 0x69;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0x33;
    *(uint64_t*)0x7fff001fed30 = v4727;

    // 0x1416ef751: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4804;

    // 0x1416ef75d: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xbb;
    *(uint8_t*)0x7fff001fece6 = 0xa0;
    *(uint8_t*)0x7fff001fece5 = 0xfa;
    *(uint8_t*)0x7fff001fece4 = 0xd7;
    *(uint8_t*)0x7fff001fece3 = 0xfe;
    *(uint8_t*)0x7fff001fece2 = 0x6;
    *(uint8_t*)0x7fff001fece1 = 0xab;
    *(uint64_t*)0x7fff001fece0 = v4819;

    // 0x1416ef76e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x83;
    *(uint8_t*)0x7fff001fed7e = 0x5c;
    *(uint8_t*)0x7fff001fed7d = 0xc1;
    *(uint8_t*)0x7fff001fed7c = 0xbe;
    *(uint8_t*)0x7fff001fed7b = 0xbd;
    *(uint8_t*)0x7fff001fed7a = 0xfe;
    *(uint8_t*)0x7fff001fed79 = 0xa;
    *(uint64_t*)0x7fff001fed78 = v4836;

    // 0x1416ef77c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t412;
    *(uint8_t*)0x7fff001fecee = t413;
    *(uint8_t*)0x7fff001feced = t414;
    *(uint8_t*)0x7fff001fecec = t415;
    *(uint8_t*)0x7fff001feceb = t416;
    *(uint8_t*)0x7fff001fecea = t417;
    *(uint8_t*)0x7fff001fece9 = t418;
    *(uint64_t*)0x7fff001fece8 = v4857;

    // 0x1416ef78e: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4878;

    // 0x1416ef7ab: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v4899;

    // 0x1416ef807: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef810: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef822: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5076;

    // 0x1416ef826: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4792;

    // 0x1416ef874: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5173;

    // 0x1416ef8c3: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef8c8: cmp edi, eax
    *(bytes<0>*)<sym> = 0x12424a;

    // 0x1416ef912: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef923: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef92d: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x8f1c6;

    // 0x1416ef93a: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x68;
    *(uint8_t*)0x7fff001fed5e = 0xd0;
    *(uint8_t*)0x7fff001fed5d = 0x8b;
    *(uint8_t*)0x7fff001fed5c = 0xe3;
    *(uint8_t*)0x7fff001fed5b = 0x1a;
    *(uint8_t*)0x7fff001fed5a = 0xdc;
    *(uint8_t*)0x7fff001fed59 = 0x68;
    *(uint64_t*)0x7fff001fed58 = v5502;

    // 0x1416ef945: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v5515;

    // 0x1416ef950: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5528;

    // 0x1416ef95b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t426;
    *(uint8_t*)0x7fff001fed0e = t427;
    *(uint8_t*)0x7fff001fed0d = t428;
    *(uint8_t*)0x7fff001fed0c = t429;
    *(uint8_t*)0x7fff001fed0b = t430;
    *(uint8_t*)0x7fff001fed0a = t431;
    *(uint8_t*)0x7fff001fed09 = t432;
    *(uint64_t*)0x7fff001fed08 = v5541;

    // 0x1416ef969: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t433;
    *(uint8_t*)0x7fff001fed8e = t434;
    *(uint8_t*)0x7fff001fed8d = t435;
    *(uint8_t*)0x7fff001fed8c = t436;
    *(uint8_t*)0x7fff001fed8b = t437;
    *(uint8_t*)0x7fff001fed8a = t438;
    *(uint8_t*)0x7fff001fed89 = t439;
    *(uint64_t*)0x7fff001fed88 = v5554;

    // 0x1416ef977: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t440;
    *(uint8_t*)0x7fff001fed1e = t441;
    *(uint8_t*)0x7fff001fed1d = t442;
    *(uint8_t*)0x7fff001fed1c = t443;
    *(uint8_t*)0x7fff001fed1b = t444;
    *(uint8_t*)0x7fff001fed1a = t445;
    *(uint8_t*)0x7fff001fed19 = t446;
    *(uint64_t*)0x7fff001fed18 = v5567;

    // 0x1416ef985: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t447;
    *(uint8_t*)0x7fff001fed16 = t448;
    *(uint8_t*)0x7fff001fed15 = t449;
    *(uint8_t*)0x7fff001fed14 = t450;
    *(uint8_t*)0x7fff001fed13 = t451;
    *(uint8_t*)0x7fff001fed12 = t452;
    *(uint8_t*)0x7fff001fed11 = t453;
    *(uint64_t*)0x7fff001fed10 = v5580;

    // 0x1416ef993: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5593;

    // 0x1416ef9a1: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t454;
    *(uint8_t*)0x7fff001fed26 = t455;
    *(uint8_t*)0x7fff001fed25 = t456;
    *(uint8_t*)0x7fff001fed24 = t457;
    *(uint8_t*)0x7fff001fed23 = t458;
    *(uint8_t*)0x7fff001fed22 = t459;
    *(uint8_t*)0x7fff001fed21 = t460;
    *(uint64_t*)0x7fff001fed20 = v5606;

    // 0x1416ef9ba: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001ff027 = t461;
    *(uint8_t*)0x7fff001ff026 = t462;
    *(uint8_t*)0x7fff001ff025 = t463;
    *(uint8_t*)0x7fff001ff024 = t464;
    *(uint8_t*)0x7fff001ff023 = t465;
    *(uint8_t*)0x7fff001ff022 = t466;
    *(uint8_t*)0x7fff001ff021 = t467;
    *(uint64_t*)0x7fff001ff020 = v5623;

    // 0x1416ef9f0: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xfffb0a2b;

    // 0x1416efa05: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416efa11: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416efa32: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5812;

    // 0x1416efadc: cmp r8, rdx
    *(bytes<0>*)<sym> = v6001;

    // 0x1416efae5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416efafb: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6085;

    // 0x1416efc25: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6418;

    // 0x1416efc62: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6126;

    // 0x1416efc82: cmp r11, rax
    *(bytes<0>*)<sym> = t468;

    // 0x1416efc89: movzx eax, cl
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x1416efc8c: and r13d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1416efcf9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6665;

    // 0x1416efd15: movzx ecx, cl
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x1416efd1f: and r9d, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1416efd22: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t475;
    *(uint8_t*)0x7fff001fed86 = t476;
    *(uint8_t*)0x7fff001fed85 = t477;
    *(uint8_t*)0x7fff001fed84 = t478;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v6707;

    // 0x1416efdd2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6931;

    // 0x1416efde9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6966;

    // 0x1416efe46: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t482;
    *(uint8_t*)0x7fff001fed8e = t483;
    *(uint8_t*)0x7fff001fed8d = t484;
    *(uint8_t*)0x7fff001fed8c = t485;
    *(uint8_t*)0x7fff001fed8b = t486;
    *(uint8_t*)0x7fff001fed8a = t487;
    *(uint8_t*)0x7fff001fed89 = t488;
    *(uint64_t*)0x7fff001fed88 = v7065;

    // 0x1416efe50: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7055;

    // 0x1416efe6f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t489;
    *(uint8_t*)0x7fff001fee0e = t490;
    *(uint8_t*)0x7fff001fee0d = t491;
    *(uint8_t*)0x7fff001fee0c = t492;
    *(uint8_t*)0x7fff001fee0b = t493;
    *(uint8_t*)0x7fff001fee0a = t494;
    *(uint8_t*)0x7fff001fee09 = t495;
    *(uint64_t*)0x7fff001fee08 = v7125;

    // 0x1416efe80: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t496;
    *(uint8_t*)0x7fff001fedfe = t497;
    *(uint8_t*)0x7fff001fedfd = t498;
    *(uint8_t*)0x7fff001fedfc = t499;
    *(uint8_t*)0x7fff001fedfb = t500;
    *(uint8_t*)0x7fff001fedfa = t501;
    *(uint8_t*)0x7fff001fedf9 = t502;
    *(uint64_t*)0x7fff001fedf8 = v7163;

    // 0x1416efebd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
    *(uint64_t*)0x7fff001fee20 = v7228;

    // 0x1416efedf: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t510;
    *(uint8_t*)0x7fff001fed96 = t511;
    *(uint8_t*)0x7fff001fed95 = t512;
    *(uint8_t*)0x7fff001fed94 = t513;
    *(uint8_t*)0x7fff001fed93 = t514;
    *(uint8_t*)0x7fff001fed92 = t515;
    *(uint8_t*)0x7fff001fed91 = t516;
    *(uint64_t*)0x7fff001fed90 = v7277;

    // 0x1416eff07: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x13;
    *(uint8_t*)0x7fff001fee2e = 0xd7;
    *(uint8_t*)0x7fff001fee2d = 0x55;
    *(uint8_t*)0x7fff001fee2c = 0x1e;
    *(uint8_t*)0x7fff001fee2b = 0x38;
    *(uint8_t*)0x7fff001fee2a = 0xd2;
    *(uint8_t*)0x7fff001fee29 = 0x42;
    *(uint64_t*)0x7fff001fee28 = v7315;

    // 0x1416eff22: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t517;
    *(uint8_t*)0x7fff001feda6 = t518;
    *(uint8_t*)0x7fff001feda5 = t519;
    *(uint8_t*)0x7fff001feda4 = t520;
    *(uint8_t*)0x7fff001feda3 = t521;
    *(uint8_t*)0x7fff001feda2 = t522;
    *(uint8_t*)0x7fff001feda1 = t523;
    *(uint64_t*)0x7fff001feda0 = v7366;

    // 0x1416eff3a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t524;
    *(uint8_t*)0x7fff001fee06 = t525;
    *(uint8_t*)0x7fff001fee05 = t526;
    *(uint8_t*)0x7fff001fee04 = t527;
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint64_t*)0x7fff001fee00 = v7395;

    // 0x1416eff5c: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t531;
    *(uint8_t*)0x7fff001fed9e = t532;
    *(uint8_t*)0x7fff001fed9d = t533;
    *(uint8_t*)0x7fff001fed9c = t534;
    *(uint8_t*)0x7fff001fed9b = t535;
    *(uint8_t*)0x7fff001fed9a = t536;
    *(uint8_t*)0x7fff001fed99 = t537;
    *(uint64_t*)0x7fff001fed98 = v7438;

    // 0x1416eff90: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t538;
    *(uint8_t*)0x7fff001fedae = t539;
    *(uint8_t*)0x7fff001fedad = t540;
    *(uint8_t*)0x7fff001fedac = t541;
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint64_t*)0x7fff001feda8 = v7507;

    // 0x1416effab: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t545;
    *(uint8_t*)0x7fff001fedb6 = t546;
    *(uint8_t*)0x7fff001fedb5 = t547;
    *(uint8_t*)0x7fff001fedb4 = t548;
    *(uint8_t*)0x7fff001fedb3 = t549;
    *(uint8_t*)0x7fff001fedb2 = t550;
    *(uint8_t*)0x7fff001fedb1 = t551;
    *(uint64_t*)0x7fff001fedb0 = v7540;

    // 0x1416effc7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t552;
    *(uint8_t*)0x7fff001fedbe = t553;
    *(uint8_t*)0x7fff001fedbd = t554;
    *(uint8_t*)0x7fff001fedbc = t555;
    *(uint8_t*)0x7fff001fedbb = t556;
    *(uint8_t*)0x7fff001fedba = t557;
    *(uint8_t*)0x7fff001fedb9 = t558;
    *(uint64_t*)0x7fff001fedb8 = v7575;

    // 0x1416f0007: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x13;
    *(uint8_t*)0x7fff001fee16 = 0xd7;
    *(uint8_t*)0x7fff001fee15 = 0x55;
    *(uint8_t*)0x7fff001fee14 = 0x1e;
    *(uint8_t*)0x7fff001fee13 = 0x38;
    *(uint8_t*)0x7fff001fee12 = 0xd2;
    *(uint8_t*)0x7fff001fee11 = 0x42;
    *(uint64_t*)0x7fff001fee10 = v7650;

    // 0x1416f001f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7699;

    // 0x1416f0027: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7714;

    // 0x1416f002f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7729;

    // 0x1416f0067: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v7807;

    // 0x1416f006a: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v7797;

    // 0x1416f0094: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7854;

    // 0x1416f00c4: mov qword ptr [r11 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7841;

    // 0x1416f00ea: xor esi, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1416f00ec: imul edi, esi
    *(bytes<0>*)<sym> = t574;

    // 0x1416f00ef: xor r15d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1416f00f2: imul ebx, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x1416f00f6: xor ebx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x1416f0119: movzx eax, bl
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x1416f0184: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x83;
    *(uint8_t*)0x7fff001fed76 = 0x5c;
    *(uint8_t*)0x7fff001fed75 = 0xc1;
    *(uint8_t*)0x7fff001fed74 = 0xbe;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0xfe;
    *(uint8_t*)0x7fff001fed71 = 0xa;
    *(uint64_t*)0x7fff001fed70 = v8128;

    // 0x1416f019f: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t580;
    *(uint8_t*)0x7fff001fee76 = t581;
    *(uint8_t*)0x7fff001fee75 = t582;
    *(uint8_t*)0x7fff001fee74 = t583;
    *(uint8_t*)0x7fff001fee73 = t584;
    *(uint8_t*)0x7fff001fee72 = t585;
    *(uint8_t*)0x7fff001fee71 = t586;
    *(uint64_t*)0x7fff001fee70 = v8175;

    // 0x1416f01e6: movzx edi, r12b
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x1416f01f4: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t589;
    *(uint8_t*)0x7fff001fee96 = t590;
    *(uint8_t*)0x7fff001fee95 = t591;
    *(uint8_t*)0x7fff001fee94 = t592;
    *(uint8_t*)0x7fff001fee93 = t593;
    *(uint8_t*)0x7fff001fee92 = t594;
    *(uint8_t*)0x7fff001fee91 = t595;
    *(uint64_t*)0x7fff001fee90 = v8268;

    // 0x1416f0215: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t596;
    *(uint8_t*)0x7fff001fef2e = t597;
    *(uint8_t*)0x7fff001fef2d = t598;
    *(uint8_t*)0x7fff001fef2c = t599;
    *(uint8_t*)0x7fff001fef2b = t600;
    *(uint8_t*)0x7fff001fef2a = t601;
    *(uint8_t*)0x7fff001fef29 = t602;
    *(uint64_t*)0x7fff001fef28 = v8327;

    // 0x1416f022b: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v8370;

    // 0x1416f024f: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t603;
    *(uint8_t*)0x7fff001fef66 = t604;
    *(uint8_t*)0x7fff001fef65 = t605;
    *(uint8_t*)0x7fff001fef64 = t606;
    *(uint8_t*)0x7fff001fef63 = t607;
    *(uint8_t*)0x7fff001fef62 = t608;
    *(uint8_t*)0x7fff001fef61 = t609;
    *(uint64_t*)0x7fff001fef60 = v8399;

    // 0x1416f027c: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8441;

    // 0x1416f0283: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8428;

    // 0x1416f02a0: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t610;
    *(uint8_t*)0x7fff001fefb6 = t611;
    *(uint8_t*)0x7fff001fefb5 = t612;
    *(uint8_t*)0x7fff001fefb4 = t613;
    *(uint8_t*)0x7fff001fefb3 = t614;
    *(uint8_t*)0x7fff001fefb2 = t615;
    *(uint8_t*)0x7fff001fefb1 = t616;
    *(uint64_t*)0x7fff001fefb0 = v8509;

    // 0x1416f02d4: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v8566;

    // 0x140441cf6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140441cfb;

    // 0x140441d03: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x140441d07;

    // 0x13d7551e38d2583e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0x8e;
```
