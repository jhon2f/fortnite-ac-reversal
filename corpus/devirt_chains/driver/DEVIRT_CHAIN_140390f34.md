# Devirtualized pseudocode — chain driver_140390f34

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140390f34` |
| seed | `0xa18c1d2343d7f09f` |
| insns_emulated | `3625` |
| expected_insns | `1153` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3272ab` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1073 |
| raw mem_writes | 6131 |
| stmts after lifting | 2468 |
| constant-only writes before fold | 1310 |
| constant-only writes after fold  | 1310 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 729 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3272ad
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2816)
    t4 = zext<?>(v2819)
    t5 = (v2827 >> 0x1d)
    t6 = zext<?>(v2849)
    t7 = zext<?>(v2863)
    t8 = concat(0x0, ((v2887 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2895)
   t10 = (v2898 << 0x1d)
   t11 = (v2820 | v2900)
   t12 = (v2829 >> 0x3a)
   t13 = concat(extract<63:8>(v2896), ((v2937 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2887 == 1) ? 0x1 : 0x0) & ((v2937 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2887 == 1) ? 0x1 : 0x0) & ((v2937 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2914)))
   t16 = zext<?>(v2957)
   t17 = (v2958 << 0x3a)
   t18 = (v2907 & v2967)
   t19 = (v2969 | v2960)
   t20 = (v3227 - v2976)
   t21 = (v3537 ^ v3535)
   t22 = (v3541 * v3535)
   t23 = (v3552 >> 0x3c)
   t24 = (v3561 >> 0x20)
   t25 = (v3563 >> (zext<64>(extract<7:0>(v3554)) & 0x3f))
   t26 = (v3570 ^ v3548)
   t27 = (v3588 ^ v3586)
   t28 = (v3590 * v3586)
   t29 = (v3601 >> 0x3c)
   t30 = (v3610 >> 0x20)
   t31 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
   t32 = (v3584 * v3535)
   t33 = (v3619 ^ v3597)
   t34 = (v3630 * v3586)
   t35 = (v3637 ^ v3626)
   t36 = (v3663 ^ v3650)
   t37 = (v3665 * v3650)
   t38 = (v3676 >> 0x3c)
   t39 = (v3685 >> 0x20)
   t40 = (v3687 >> (zext<64>(extract<7:0>(v3678)) & 0x3f))
   t41 = (v3701 ^ v3641)
   t42 = (v3694 ^ v3672)
   t43 = (v3710 * v3650)
   t44 = (v3717 ^ v3626)
   t45 = (v3739 ^ v3721)
   t46 = (v3741 | v3703)
   t47 = concat(extract<63:8>(v3768), ((v3773 == 1) ? 0x1 : 0x0))
   t48 = (v3779 ^ v3777)
   t49 = (v3781 * v3777)
   t50 = (v3792 >> 0x3c)
   t51 = (v3801 >> 0x20)
   t52 = (v3803 >> (zext<64>(extract<7:0>(v3794)) & 0x3f))
   t53 = (v3810 ^ v3788)
   t54 = (v3817 * v3777)
   t55 = concat(extract<63:8>(v3768), 0x0)
   t56 = (v3824 ^ v3648)
   t57 = concat(0x0, ((v3850 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4482)
   t59 = zext<?>(v4493)
   t60 = zext<?>(v4511)
   t61 = zext<?>(v4522)
   t62 = (v4512 << 0x1d)
   t63 = (v4530 | v4494)
   t64 = concat(extract<63:8>(v4552), (extract<7:0>(v4552) + zext<?>(v4546)))
   t65 = (v4537 & v4571)
   t66 = zext<?>(v4581)
   t67 = (v4582 << 0x3a)
   t68 = (v4573 | v4584)
   t69 = (v4609 - v4591)
   t70 = zext<?>(v4638)
   t71 = zext<?>(v4659)
   t72 = zext<?>(v4664)
   t73 = zext<?>(v4672)
   t74 = zext<?>(v4680)
   t75 = zext<?>(v4697)
   t76 = zext<?>(v4702)
   t77 = zext<?>(v4712)
   t78 = zext<?>(v4773)
   t79 = zext<?>(v4797)
   t80 = zext<?>(v4805)
   t81 = zext<?>(v4813)
   t82 = zext<?>(v4821)
   t83 = zext<?>(v4824)
   t84 = concat(extract<63:8>(v4713), 0x0)
   t85 = concat(extract<63:8>(v4774), 0x0)
   t86 = concat(0x0, extract<7:0>(v4824))
   t87 = zext<?>(v4970)
   t88 = zext<?>(v4979)
   t89 = zext<?>(v4982)
   t90 = zext<?>(v4990)
   t91 = (v6169 ^ v6165)
   t92 = (v6171 * v6165)
   t93 = (v6182 >> 0x3c)
   t94 = (v6191 >> 0x20)
   t95 = (v6193 >> (zext<64>(extract<7:0>(v6184)) & 0x3f))
   t96 = (v6209 ^ v6207)
   t97 = (v6213 * v6207)
   t98 = (v6224 >> 0x3c)
   t99 = (v6233 >> 0x20)
  t100 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t101 = (v6200 ^ v6178)
  t102 = (v6249 * v6165)
  t103 = (v6242 ^ v6220)
  t104 = (v6260 * v6207)
  t105 = (v6256 ^ v6267)
  t106 = (v6278 ^ v6271)
  t107 = (v6289 ^ v6287)
  t108 = (v6291 * v6287)
  t109 = (v6302 >> 0x3c)
  t110 = (v6311 >> 0x20)
  t111 = (v6313 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
  t112 = (v6320 ^ v6298)
  t113 = (v6327 * v6287)
  t114 = (v6334 ^ v6267)
  t115 = (v6345 ^ v6338)
  t116 = (v6356 ^ v6354)
  t117 = (v6360 * v6354)
  t118 = (v6371 >> 0x3c)
  t119 = (v6380 >> 0x20)
  t120 = (v6382 >> (zext<64>(extract<7:0>(v6373)) & 0x3f))
  t121 = (v6347 | v6280)
  t122 = (v6389 ^ v6367)
  t123 = (v6403 * v6354)
  t124 = (v6410 ^ v6267)
  t125 = (v6421 ^ v6414)
  t126 = (v6423 | v6396)
  t127 = concat(0x0, 0x0, 0x0, 0x0, v5364, v5365, v5366, v5367)
  t128 = concat(0x0, ((v6492 == 1) ? 0x1 : 0x0))
  t129 = (v6517 ^ v6515)
  t130 = (v6519 * v6515)
  t131 = (v6530 >> 0x3c)
  t132 = (v6539 >> 0x20)
  t133 = (v6541 >> (zext<64>(extract<7:0>(v6532)) & 0x3f))
  t134 = zext<?>(v6568)
  t135 = (v6548 ^ v6526)
  t136 = (v6587 * v6515)
  t137 = (v6594 ^ v6267)
  t138 = (v6624 - v6616)
  t139 = (v6634 + v6626)
  t140 = (v6636 * v6569)
  t141 = (v6644 + v6616)
  t142 = (v6669 - v6648)
  t143 = (v6794 - v6648)
  t144 = (v6812 + v6804)
  t145 = (v6836 - v6828)
  t146 = (v6852 ^ v6850)
  t147 = (v6854 * v6850)
  t148 = (v6865 >> 0x3c)
  t149 = (v6874 >> 0x20)
  t150 = (v6876 >> (zext<64>(extract<7:0>(v6867)) & 0x3f))
  t151 = (v6883 ^ v6861)
  t152 = (v6890 * v6850)
  t153 = (v6897 ^ v3626)
  t154 = (v6908 + v6901)
  t155 = (v6901 - v6648)
  t156 = (v6961 + v6953)
  t157 = (v6828 + v3970)
  t158 = (v6987 + v6979)
  t159 = (v7044 - v7051)
  t160 = (v7067 + v7059)
  t161 = (v7038 + v7079)
  t162 = (v7026 - v7083)
  t163 = zext<?>(v7101)
  t164 = (v7104 * v7102)
  t165 = (v7102 - v7051)
  t166 = (v7106 - v7051)
  t167 = (v7128 - v7051)
  t168 = (v7051 + v7079)
  t169 = (v7110 - v7079)
  t170 = (v7118 - v7079)
  t171 = (v7130 - v7079)
  t172 = (v7170 * v7172)
  t173 = (v7138 + v7174)
  t174 = (v7146 - v7174)
  t175 = (v7154 - v7174)
  t176 = (v7162 - v7174)
  t177 = (v7348 - v7341)
  t178 = (v7350 + v7358)
  t179 = (v7370 | v7172)
  t180 = (v7126 - v7386)
  t181 = (v7404 + v7423)
  t182 = (v7425 * v7377)
  t183 = (v7377 * v7368)
  t184 = (v7341 + v7442)
  t185 = (v7454 - v7446)
  t186 = (v7456 + v7358)
  t187 = (v7368 - v7442)
  t188 = (v7522 + v7514)
  t189 = (v7318 | v7172)
  t190 = (v7575 * v7586)
  t191 = (v7628 - v7621)
  t192 = (v7638 + v7630)
  t193 = (v7735 + v7729)
  t194 = (v7790 * v7798)
  t195 = (v7800 + v7778)
  t196 = -(v7804)
  t197 = -(v7846)
  t198 = (v7923 - v7925)
  t199 = (v8064 - v8062)
  t200 = (v8074 + v8066)
  t201 = (v8076 * v7962)
  t202 = (v8125 * v7962)
  t203 = (v8111 + v8062)
  t204 = (v8241 - v8233)
  t205 = (v8251 + v8243)
  t206 = (v7423 - v7427)
  t207 = (v8269 * v8271)
  t208 = (v8261 + v8271)
  t209 = (v8277 - v8279)
  t210 = (v8115 - v8137)
  t211 = (v8303 + v8295)
  t212 = (v8273 + v8261)
  t213 = (v8317 - v8279)
  t214 = (v8359 + v8351)
  t215 = (v7915 - v8373)
  t216 = (v8261 + v7404)
  t217 = (v8450 + v7386)
  t218 = (v8492 + v8484)
  t219 = (v8529 - v8233)
  t220 = (v8531 + v7668)
  t221 = (v8549 - v8547)
  t222 = (v8565 + v8557)
  t223 = (v8233 + v8547)
  t224 = (v8591 + v8583)
  t225 = (v8675 + v8667)
  t226 = (v8697 + v8133)
  t227 = (v8737 + v8729)
  t228 = (v8739 + v7001)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2054)
  t244 = extract<55:48>(v2054)
  t245 = extract<47:40>(v2054)
  t246 = extract<39:32>(v2054)
  t247 = extract<31:24>(v2054)
  t248 = extract<23:16>(v2054)
  t249 = extract<15:8>(v2054)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2056)
  t258 = extract<55:48>(v2056)
  t259 = extract<47:40>(v2056)
  t260 = extract<39:32>(v2056)
  t261 = extract<31:24>(v2056)
  t262 = extract<23:16>(v2056)
  t263 = extract<15:8>(v2056)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2053)
  t272 = extract<55:48>(v2053)
  t273 = extract<47:40>(v2053)
  t274 = extract<39:32>(v2053)
  t275 = extract<31:24>(v2053)
  t276 = extract<23:16>(v2053)
  t277 = extract<15:8>(v2053)
  t278 = extract<63:56>(v2055)
  t279 = extract<55:48>(v2055)
  t280 = extract<47:40>(v2055)
  t281 = extract<39:32>(v2055)
  t282 = extract<31:24>(v2055)
  t283 = extract<23:16>(v2055)
  t284 = extract<15:8>(v2055)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2403)
  t293 = extract<55:48>(v2403)
  t294 = extract<47:40>(v2403)
  t295 = extract<39:32>(v2403)
  t296 = extract<31:24>(v2403)
  t297 = extract<23:16>(v2403)
  t298 = extract<15:8>(v2403)
  t299 = extract<63:56>(v2059)
  t300 = extract<55:48>(v2059)
  t301 = extract<47:40>(v2059)
  t302 = extract<39:32>(v2059)
  t303 = extract<31:24>(v2059)
  t304 = extract<23:16>(v2059)
  t305 = extract<15:8>(v2059)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<31:0>(v2792)
  t314 = (v2798 & 0x1fffffff)
  t315 = extract<31:24>(v2801)
  t316 = extract<23:16>(v2801)
  t317 = extract<15:8>(v2801)
  t318 = extract<31:0>((0x1c + v2792))
  t319 = (v2816 & 0x1fffffff)
  t320 = extract<63:56>(v2792)
  t321 = extract<55:48>(v2792)
  t322 = extract<47:40>(v2792)
  t323 = extract<39:32>(v2792)
  t324 = extract<31:24>(v2792)
  t325 = extract<23:16>(v2792)
  t326 = extract<15:8>(v2792)
  t327 = extract<31:0>(v2842)
  t328 = extract<63:56>(v2842)
  t329 = extract<55:48>(v2842)
  t330 = extract<47:40>(v2842)
  t331 = extract<39:32>(v2842)
  t332 = extract<31:24>(v2842)
  t333 = extract<23:16>(v2842)
  t334 = extract<15:8>(v2842)
  t335 = (v2849 & 0x1fffffff)
  t336 = extract<31:24>(v2863)
  t337 = extract<23:16>(v2863)
  t338 = extract<15:8>(v2863)
  t339 = (v2819 - 0x1c)
  t340 = extract<31:0>((v2893 + v2842))
  t341 = extract<63:56>(v2914)
  t342 = extract<55:48>(v2914)
  t343 = extract<47:40>(v2914)
  t344 = extract<39:32>(v2914)
  t345 = extract<31:24>(v2914)
  t346 = extract<23:16>(v2914)
  t347 = extract<15:8>(v2914)
  t348 = (v2895 & 0x1fffffff)
  t349 = ((((v2887 == 1) ? 0x1 : 0x0) & ((v2937 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2914))
  t350 = zext<?>(v2956)
  t351 = extract<63:56>(v3237)
  t352 = extract<55:48>(v3237)
  t353 = extract<47:40>(v3237)
  t354 = extract<39:32>(v3237)
  t355 = extract<31:24>(v3237)
  t356 = extract<23:16>(v3237)
  t357 = extract<15:8>(v3237)
  t358 = extract<63:56>(v3539)
  t359 = extract<55:48>(v3539)
  t360 = extract<47:40>(v3539)
  t361 = extract<39:32>(v3539)
  t362 = extract<31:24>(v3539)
  t363 = extract<23:16>(v3539)
  t364 = extract<15:8>(v3539)
  t365 = extract<63:56>(v3626)
  t366 = extract<55:48>(v3626)
  t367 = extract<47:40>(v3626)
  t368 = extract<39:32>(v3626)
  t369 = extract<31:24>(v3626)
  t370 = extract<23:16>(v3626)
  t371 = extract<15:8>(v3626)
  t372 = (v3835 - v3842)
  t373 = extract<63:56>(v3955)
  t374 = extract<55:48>(v3955)
  t375 = extract<47:40>(v3955)
  t376 = extract<39:32>(v3955)
  t377 = extract<31:24>(v3955)
  t378 = extract<23:16>(v3955)
  t379 = extract<15:8>(v3955)
  t380 = extract<63:56>(v3983)
  t381 = extract<55:48>(v3983)
  t382 = extract<47:40>(v3983)
  t383 = extract<39:32>(v3983)
  t384 = extract<31:24>(v3983)
  t385 = extract<23:16>(v3983)
  t386 = extract<15:8>(v3983)
  t387 = extract<63:56>(v3996)
  t388 = extract<55:48>(v3996)
  t389 = extract<47:40>(v3996)
  t390 = extract<39:32>(v3996)
  t391 = extract<31:24>(v3996)
  t392 = extract<23:16>(v3996)
  t393 = extract<15:8>(v3996)
  t394 = extract<63:56>(v4009)
  t395 = extract<55:48>(v4009)
  t396 = extract<47:40>(v4009)
  t397 = extract<39:32>(v4009)
  t398 = extract<31:24>(v4009)
  t399 = extract<23:16>(v4009)
  t400 = extract<15:8>(v4009)
  t401 = extract<63:56>(v4048)
  t402 = extract<55:48>(v4048)
  t403 = extract<47:40>(v4048)
  t404 = extract<39:32>(v4048)
  t405 = extract<31:24>(v4048)
  t406 = extract<23:16>(v4048)
  t407 = extract<15:8>(v4048)
  t408 = extract<63:56>(v4087)
  t409 = extract<55:48>(v4087)
  t410 = extract<47:40>(v4087)
  t411 = extract<39:32>(v4087)
  t412 = extract<31:24>(v4087)
  t413 = extract<23:16>(v4087)
  t414 = extract<15:8>(v4087)
  t415 = extract<63:56>(v4100)
  t416 = extract<55:48>(v4100)
  t417 = extract<47:40>(v4100)
  t418 = extract<39:32>(v4100)
  t419 = extract<31:24>(v4100)
  t420 = extract<23:16>(v4100)
  t421 = extract<15:8>(v4100)
  t422 = (extract<31:0>(v4480) + 0x20)
  t423 = (v4482 & 0x1fffffff)
  t424 = (v4493 - v2801)
  t425 = (extract<31:0>(v4509) + zext<?>(v4503))
  t426 = (v4511 & 0x1fffffff)
  t427 = (v4522 - v2863)
  t428 = (extract<7:0>(v4552) + zext<?>(v4546))
  t429 = zext<?>(v4580)
  t430 = extract<63:56>(v4591)
  t431 = extract<55:48>(v4591)
  t432 = extract<47:40>(v4591)
  t433 = extract<39:32>(v4591)
  t434 = extract<31:24>(v4591)
  t435 = extract<23:16>(v4591)
  t436 = extract<15:8>(v4591)
  t437 = extract<31:0>(v4629)
  t438 = (v4659 & 0x7fff)
  t439 = (v4638 & 0x7fff)
  t440 = extract<31:0>(v4662)
  t441 = (v4697 >> 0xf)
  t442 = (v4702 & 0x7fff)
  t443 = (0x7fff & v4702)
  t444 = (v4702 << 0xf)
  t445 = (v4805 | v4680)
  t446 = extract<31:0>(v4700)
  t447 = (v4821 >> 0x1e)
  t448 = (v4813 & 0x3fffffff)
  t449 = extract<7:0>(v4824)
  t450 = zext<?>(v4978)
  t451 = (v4979 << 0x1e)
  t452 = (v4970 | v4982)
  t453 = extract<31:24>(v4990)
  t454 = extract<23:16>(v4990)
  t455 = extract<15:8>(v4990)
  t456 = extract<7:0>(v4990)
  t457 = (extract<31:0>(v6513) & 0x1)
  t458 = extract<63:56>(v6569)
  t459 = extract<55:48>(v6569)
  t460 = extract<47:40>(v6569)
  t461 = extract<39:32>(v6569)
  t462 = extract<31:24>(v6568)
  t463 = extract<23:16>(v6568)
  t464 = extract<15:8>(v6568)
  t465 = extract<63:56>(v6598)
  t466 = extract<55:48>(v6598)
  t467 = extract<47:40>(v6598)
  t468 = extract<39:32>(v6598)
  t469 = extract<31:24>(v6598)
  t470 = extract<23:16>(v6598)
  t471 = extract<15:8>(v6598)
  t472 = extract<63:56>(v6910)
  t473 = extract<55:48>(v6910)
  t474 = extract<47:40>(v6910)
  t475 = extract<39:32>(v6910)
  t476 = extract<31:24>(v6910)
  t477 = extract<23:16>(v6910)
  t478 = extract<15:8>(v6910)
  t479 = extract<63:56>(v7001)
  t480 = extract<55:48>(v7001)
  t481 = extract<47:40>(v7001)
  t482 = extract<39:32>(v7001)
  t483 = extract<31:24>(v7001)
  t484 = extract<23:16>(v7001)
  t485 = extract<15:8>(v7001)
  t486 = extract<31:0>(v7099)
  t487 = extract<63:56>(v7009)
  t488 = extract<55:48>(v7009)
  t489 = extract<47:40>(v7009)
  t490 = extract<39:32>(v7009)
  t491 = extract<31:24>(v7009)
  t492 = extract<23:16>(v7009)
  t493 = extract<15:8>(v7009)
  t494 = extract<63:56>(v7275)
  t495 = extract<55:48>(v7275)
  t496 = extract<47:40>(v7275)
  t497 = extract<39:32>(v7275)
  t498 = extract<31:24>(v7275)
  t499 = extract<23:16>(v7275)
  t500 = extract<15:8>(v7275)
  t501 = extract<63:56>(v7404)
  t502 = extract<55:48>(v7404)
  t503 = extract<47:40>(v7404)
  t504 = extract<39:32>(v7404)
  t505 = extract<31:24>(v7404)
  t506 = extract<23:16>(v7404)
  t507 = extract<15:8>(v7404)
  t508 = extract<63:56>(v7427)
  t509 = extract<55:48>(v7427)
  t510 = extract<47:40>(v7427)
  t511 = extract<39:32>(v7427)
  t512 = extract<31:24>(v7427)
  t513 = extract<23:16>(v7427)
  t514 = extract<15:8>(v7427)
  t515 = extract<63:56>(v7538)
  t516 = extract<55:48>(v7538)
  t517 = extract<47:40>(v7538)
  t518 = extract<39:32>(v7538)
  t519 = extract<31:24>(v7538)
  t520 = extract<23:16>(v7538)
  t521 = extract<15:8>(v7538)
  t522 = extract<63:56>(v7598)
  t523 = extract<55:48>(v7598)
  t524 = extract<47:40>(v7598)
  t525 = extract<39:32>(v7598)
  t526 = extract<31:24>(v7598)
  t527 = extract<23:16>(v7598)
  t528 = extract<15:8>(v7598)
  t529 = extract<63:56>(v7743)
  t530 = extract<55:48>(v7743)
  t531 = extract<47:40>(v7743)
  t532 = extract<39:32>(v7743)
  t533 = extract<31:24>(v7743)
  t534 = extract<23:16>(v7743)
  t535 = extract<15:8>(v7743)
  t536 = extract<63:56>(v7894)
  t537 = extract<55:48>(v7894)
  t538 = extract<47:40>(v7894)
  t539 = extract<39:32>(v7894)
  t540 = extract<31:24>(v7894)
  t541 = extract<23:16>(v7894)
  t542 = extract<15:8>(v7894)
  t543 = extract<63:56>(v7941)
  t544 = extract<55:48>(v7941)
  t545 = extract<47:40>(v7941)
  t546 = extract<39:32>(v7941)
  t547 = extract<31:24>(v7941)
  t548 = extract<23:16>(v7941)
  t549 = extract<15:8>(v7941)
  t550 = extract<63:56>(v8049)
  t551 = extract<55:48>(v8049)
  t552 = extract<47:40>(v8049)
  t553 = extract<39:32>(v8049)
  t554 = extract<31:24>(v8049)
  t555 = extract<23:16>(v8049)
  t556 = extract<15:8>(v8049)
  t557 = extract<63:56>(v8133)
  t558 = extract<55:48>(v8133)
  t559 = extract<47:40>(v8133)
  t560 = extract<39:32>(v8133)
  t561 = extract<31:24>(v8133)
  t562 = extract<23:16>(v8133)
  t563 = extract<15:8>(v8133)
  t564 = extract<63:56>(v8421)
  t565 = extract<55:48>(v8421)
  t566 = extract<47:40>(v8421)
  t567 = extract<39:32>(v8421)
  t568 = extract<31:24>(v8421)
  t569 = extract<23:16>(v8421)
  t570 = extract<15:8>(v8421)
  t571 = extract<63:56>(v8508)
  t572 = extract<55:48>(v8508)
  t573 = extract<47:40>(v8508)
  t574 = extract<39:32>(v8508)
  t575 = extract<31:24>(v8508)
  t576 = extract<23:16>(v8508)
  t577 = extract<15:8>(v8508)
  t578 = extract<63:56>(v8605)
  t579 = extract<55:48>(v8605)
  t580 = extract<47:40>(v8605)
  t581 = extract<39:32>(v8605)
  t582 = extract<31:24>(v8605)
  t583 = extract<23:16>(v8605)
  t584 = extract<15:8>(v8605)
  t585 = extract<7:0>(v8815)
  t586 = (0x2 * extract<7:0>(v8815))
  t587 = (0x3 * extract<7:0>(v8815))
  t588 = (0x4 * extract<7:0>(v8815))
  t589 = (0x5 * extract<7:0>(v8815))
  t590 = (0x6 * extract<7:0>(v8815))
  t591 = (0x7 * extract<7:0>(v8815))
  t592 = (0x8 * extract<7:0>(v8815))
  t593 = (0x9 * extract<7:0>(v8815))
  t594 = (0xa * extract<7:0>(v8815))
  t595 = (0xb * extract<7:0>(v8815))
  t596 = (0xc * extract<7:0>(v8815))
  t597 = (0xd * extract<7:0>(v8815))
  t598 = (0xe * extract<7:0>(v8815))
  t599 = (0xf * extract<7:0>(v8815))
  t600 = (0x10 * extract<7:0>(v8815))
  t601 = (0x11 * extract<7:0>(v8815))
  t602 = (0x12 * extract<7:0>(v8815))
  t603 = (0x13 * extract<7:0>(v8815))
  t604 = (0x14 * extract<7:0>(v8815))
  t605 = (0x15 * extract<7:0>(v8815))
  t606 = (0x16 * extract<7:0>(v8815))
  t607 = (0x17 * extract<7:0>(v8815))
  t608 = (0x18 * extract<7:0>(v8815))
  t609 = (0x19 * extract<7:0>(v8815))
  t610 = (0x1a * extract<7:0>(v8815))
  t611 = (0x1b * extract<7:0>(v8815))
  t612 = (0x1c * extract<7:0>(v8815))
  t613 = (0x1d * extract<7:0>(v8815))
  t614 = (0x1e * extract<7:0>(v8815))
  t615 = (0x1f * extract<7:0>(v8815))
  t616 = (0x20 * extract<7:0>(v8815))
  t617 = (0x21 * extract<7:0>(v8815))
  t618 = (0x22 * extract<7:0>(v8815))
  t619 = (0x23 * extract<7:0>(v8815))
  t620 = (0x24 * extract<7:0>(v8815))
  t621 = (0x25 * extract<7:0>(v8815))
  t622 = (0x26 * extract<7:0>(v8815))
  t623 = (0x27 * extract<7:0>(v8815))
  t624 = (0x28 * extract<7:0>(v8815))
  t625 = (0x29 * extract<7:0>(v8815))
  t626 = (0x2a * extract<7:0>(v8815))
  t627 = (0x2b * extract<7:0>(v8815))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c52d9f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141309228: mov rbp, rsp
    rbp = v2770;

    // 0x141309232: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14130923a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141309247: mov edx, eax
    rdx = t1;

    // 0x141309249: and edx, ecx
    rdx = t2;

    // 0x14130924e: lea r13d, [rax + 0x1c]
    r13 = t3;

    // 0x141309252: and r13d, ecx
    r13 = t4;

    // 0x141309255: mov rdx, rax
    rdx = v2792;

    // 0x141309258: mov rsi, rax
    rsi = v2792;

    // 0x141309262: shr rdx, 0x1d
    rdx = t5;

    // 0x141309266: mov eax, edx
    rax = t6;

    // 0x14130926c: and eax, ecx
    rax = t7;

    // 0x141309277: setb al
    rax = t8;

    // 0x14130927a: lea ecx, [rax + rdx]
    rcx = t9;

    // 0x14130927d: mov rdx, rcx
    rdx = v2896;

    // 0x141309280: shl rdx, 0x1d
    rdx = t10;

    // 0x141309284: or r13, rdx
    r13 = t11;

    // 0x141309287: shr rsi, 0x3a
    rsi = t12;

    // 0x141309295: sete cl
    rcx = t13;

    // 0x141309298: and al, cl
    rax = t14;

    // 0x14130929a: add al, sil
    rax = t15;

    // 0x14130929d: movzx eax, al
    rax = t16;

    // 0x1413092a0: shl rax, 0x3a
    rax = t17;

    // 0x1413092ae: and r13, rcx
    r13 = t18;

    // 0x1413092b1: or r13, rax
    r13 = t19;

    // 0x1413092ca: mov rbx, rcx
    rbx = v3011;

    // 0x1413092f5: mov rdi, rcx
    rdi = v3062;

    // 0x141309329: mov rsi, rcx
    rsi = v3099;

    // 0x14130932c: mov r8, rcx
    r8 = v3099;

    // 0x14130932f: xor rsi, rdx
    rsi = v3103;

    // 0x141309336: mov rcx, rsi
    rcx = v3116;

    // 0x14130933d: mov rax, rsi
    rax = v3116;

    // 0x141309358: mov rsi, r8
    rsi = v3107;

    // 0x14130935b: mov r11, r8
    r11 = v3107;

    // 0x14130935e: xor rsi, rdx
    rsi = v3156;

    // 0x141309365: mov rcx, rsi
    rcx = v3169;

    // 0x14130936c: mov r8, rsi
    r8 = v3169;

    // 0x14130937d: or rdi, rbx
    rdi = v3064;

    // 0x14130938b: sub rcx, r13
    rcx = t20;

    // 0x14130938e: imul rcx, rdi
    rcx = v3229;

    // 0x1413093af: mov r10, rcx
    r10 = v3286;

    // 0x1413093c3: mov rdi, r11
    rdi = v3160;

    // 0x1413093ca: mov rdx, r11
    rdx = v3160;

    // 0x1413093cd: xor rdx, rax
    rdx = v3301;

    // 0x1413093d4: mov rcx, rdx
    rcx = v3325;

    // 0x1413093db: mov rsi, rdx
    rsi = v3325;

    // 0x14130940c: mov r11, rax
    r11 = v3410;

    // 0x141309420: mov rdx, rdi
    rdx = v3303;

    // 0x141309423: xor rdx, rax
    rdx = v3425;

    // 0x14130942a: mov rcx, rdx
    rcx = v3436;

    // 0x141309431: mov rsi, rdx
    rsi = v3436;

    // 0x141309469: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14130947b: mov rdx, rcx
    rdx = v3533;

    // 0x14130947e: mov r14, rcx
    r14 = v3533;

    // 0x141309481: xor rdx, rax
    rdx = t21;

    // 0x141309484: imul rdx, rax
    rdx = t22;

    // 0x141309488: mov rcx, rdx
    rcx = v3548;

    // 0x14130948b: shr rcx, 0x3c
    rcx = t23;

    // 0x14130948f: mov rsi, rdx
    rsi = v3548;

    // 0x141309492: shr rsi, 0x20
    rsi = t24;

    // 0x141309496: shr rsi, cl
    rsi = t25;

    // 0x141309499: xor rsi, rdx
    rsi = t26;

    // 0x14130949c: mov r8, rsi
    r8 = v3577;

    // 0x1413094a9: mov rdi, r14
    rdi = v3539;

    // 0x1413094ac: xor rdi, rsi
    rdi = t27;

    // 0x1413094af: imul rdi, rsi
    rdi = t28;

    // 0x1413094b3: mov rcx, rdi
    rcx = v3597;

    // 0x1413094b6: shr rcx, 0x3c
    rcx = t29;

    // 0x1413094ba: mov rdx, rdi
    rdx = v3597;

    // 0x1413094bd: shr rdx, 0x20
    rdx = t30;

    // 0x1413094c1: shr rdx, cl
    rdx = t31;

    // 0x1413094c4: imul r8, rax
    r8 = t32;

    // 0x1413094c8: xor rdx, rdi
    rdx = t33;

    // 0x1413094cb: imul rdx, rsi
    rdx = t34;

    // 0x1413094cf: xor rdx, r8
    rdx = t35;

    // 0x1413094d2: mov r15, r8
    r15 = v3626;

    // 0x1413094e6: mov rsi, r14
    rsi = v3539;

    // 0x1413094e9: xor rsi, rax
    rsi = t36;

    // 0x1413094ec: imul rsi, rax
    rsi = t37;

    // 0x1413094f0: mov rcx, rsi
    rcx = v3672;

    // 0x1413094f3: shr rcx, 0x3c
    rcx = t38;

    // 0x1413094f7: mov rdi, rsi
    rdi = v3672;

    // 0x1413094fa: shr rdi, 0x20
    rdi = t39;

    // 0x1413094fe: shr rdi, cl
    rdi = t40;

    // 0x14130950b: xor rcx, rdx
    rcx = t41;

    // 0x14130950e: xor rdi, rsi
    rdi = t42;

    // 0x141309511: imul rdi, rax
    rdi = t43;

    // 0x141309515: xor rdi, r8
    rdi = t44;

    // 0x141309529: xor rdx, rdi
    rdx = t45;

    // 0x14130952c: mov rax, rbx
    rax = v3013;

    // 0x141309536: or rdx, rcx
    rdx = t46;

    // 0x141309539: sete dl
    rdx = t47;

    // 0x141309546: mov rdi, r14
    rdi = v3539;

    // 0x141309549: xor rdi, rsi
    rdi = t48;

    // 0x14130954c: imul rdi, rsi
    rdi = t49;

    // 0x141309550: mov rcx, rdi
    rcx = v3788;

    // 0x141309553: shr rcx, 0x3c
    rcx = t50;

    // 0x141309557: mov r8, rdi
    r8 = v3788;

    // 0x14130955a: shr r8, 0x20
    r8 = t51;

    // 0x14130955e: shr r8, cl
    r8 = t52;

    // 0x141309561: xor r8, rdi
    r8 = t53;

    // 0x141309564: imul r8, rsi
    r8 = t54;

    // 0x141309568: and dl, al
    rdx = t55;

    // 0x14130956a: xor r8, r15
    r8 = t56;

    // 0x14130957f: sete sil
    rsi = t57;

    // 0x141309599: or rsi, rax
    rsi = v3876;

    // 0x1413095a3: mov rax, r11
    rax = v3412;

    // 0x1413095a9: mov rcx, r10
    rcx = v3288;

    // 0x1413095b3: or rcx, rsi
    rcx = v3918;

    // 0x1413095c3: imul rax, rcx
    rax = v3939;

    // 0x1413095d4: imul rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1413095e4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413095ef: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413095fb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141309607: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141309613: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14130961f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14130962e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14130963a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141309655: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141309664: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141309673: mov rax, qword ptr [rbp - 0x10]
    rax = v3237;

    // 0x14130974f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x141309756: add ecx, 0x20
    rcx = t58;

    // 0x14130975e: and ecx, edi
    rcx = t59;

    // 0x141309763: mov rsi, qword ptr [rbp - 8]
    rsi = v2842;

    // 0x141309767: adc esi, 0
    rsi = t60;

    // 0x14130976a: mov edx, esi
    rdx = t60;

    // 0x14130976c: and edx, edi
    rdx = t61;

    // 0x14130976e: shl rsi, 0x1d
    rsi = t62;

    // 0x141309772: or rsi, rcx
    rsi = t63;

    // 0x141309778: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2914;

    // 0x14130977c: adc cl, 0
    rcx = t64;

    // 0x14130977f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3237;

    // 0x141309791: and rsi, rax
    rsi = t65;

    // 0x141309794: movzx eax, cl
    rax = t66;

    // 0x141309797: shl rax, 0x3a
    rax = t67;

    // 0x14130979b: or rsi, rax
    rsi = t68;

    // 0x1413097a9: sub r12, rsi
    r12 = t69;

    // 0x1413097ac: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3209;

    // 0x1413097b0: imul r12, rbx
    r12 = v4611;

    // 0x1413097ba: mov r9, qword ptr [rbp - 0x58]
    r9 = v4048;

    // 0x1413097c1: lea esi, [rax + r9]
    rsi = t70;

    // 0x1413097c5: mov r8d, esi
    r8 = t70;

    // 0x1413097c8: sub esi, edx
    rsi = t70;

    // 0x1413097ca: sub esi, edx
    rsi = t70;

    // 0x1413097cc: mov edi, r9d
    rdi = t71;

    // 0x1413097cf: mov rcx, r9
    rcx = v4629;

    // 0x1413097d2: and edi, r15d
    rdi = t72;

    // 0x1413097d5: and r8d, r15d
    r8 = t73;

    // 0x1413097d8: and esi, r15d
    rsi = t74;

    // 0x1413097e2: mov r14d, ecx
    r14 = t75;

    // 0x1413097e5: mov r13, rcx
    r13 = v4662;

    // 0x1413097e8: shr r14d, 0xf
    r14 = t76;

    // 0x1413097ec: lea r11d, [r9 + r14]
    r11 = t76;

    // 0x1413097f0: and r14d, r15d
    r14 = t77;

    // 0x14130980d: add r11d, ecx
    r11 = t76;

    // 0x141309810: mov r8d, r11d
    r8 = t76;

    // 0x141309813: and r8d, r15d
    r8 = t78;

    // 0x141309816: sub r11d, r10d
    r11 = t76;

    // 0x141309819: sub r11d, edi
    r11 = t76;

    // 0x14130981c: and r15d, r11d
    r15 = t79;

    // 0x14130981f: shl r11d, 0xf
    r11 = t80;

    // 0x141309823: or r11d, esi
    r11 = t81;

    // 0x141309826: mov esi, r13d
    rsi = t82;

    // 0x141309829: shr esi, 0x1e
    rsi = t83;

    // 0x141309836: seta r14b
    r14 = t84;

    // 0x141309852: seta r8b
    r8 = t85;

    // 0x141309870: add al, sil
    rax = t86;

    // 0x141309873: add al, cl
    rax = t86;

    // 0x141309875: sub al, dil
    rax = t86;

    // 0x14130987d: and r11d, ecx
    r11 = t87;

    // 0x141309880: movzx eax, al
    rax = t88;

    // 0x141309883: shl eax, 0x1e
    rax = t89;

    // 0x141309886: or r11d, eax
    r11 = t90;

    // 0x141309893: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x1413098a1: mov r15, qword ptr [rbp - 0x60]
    r15 = v4022;

    // 0x1413098bc: imul rax, rbx
    rax = v5042;

    // 0x1413098ca: mov r13, qword ptr [rbp - 0x28]
    r13 = v4061;

    // 0x1413098ce: mov rsi, r13
    rsi = v5056;

    // 0x1413098d1: xor rsi, rdx
    rsi = v5054;

    // 0x1413098d8: mov rcx, rsi
    rcx = v5067;

    // 0x1413098df: mov r14, rsi
    r14 = v5067;

    // 0x141309904: mov rdx, r13
    rdx = v5056;

    // 0x141309907: xor rdx, rax
    rdx = v5134;

    // 0x14130990e: mov rcx, rdx
    rcx = v5145;

    // 0x141309915: mov rsi, rdx
    rsi = v5145;

    // 0x141309933: mov rdx, r13
    rdx = v5056;

    // 0x141309936: xor rdx, rax
    rdx = v5192;

    // 0x14130993d: mov rcx, rdx
    rcx = v5203;

    // 0x141309944: mov rdi, rdx
    rdi = v5203;

    // 0x14130999b: or rdx, rcx
    rdx = v5234;

    // 0x1413099ab: mov rdi, r13
    rdi = v5056;

    // 0x1413099ae: xor rdi, rdx
    rdi = v5321;

    // 0x1413099b5: mov rcx, rdi
    rcx = v5332;

    // 0x1413099bc: mov r8, rdi
    r8 = v5332;

    // 0x1413099c6: mov rcx, qword ptr [rbp - 8]
    rcx = v4591;

    // 0x1413099f3: imul rbx, rcx
    rbx = v5297;

    // 0x141309a09: mov rdi, rcx
    rdi = v5441;

    // 0x141309a30: imul rax, rdi
    rax = v5483;

    // 0x141309a41: mov r10, r9
    r10 = v5000;

    // 0x141309a5c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5013;

    // 0x141309a66: sub rcx, rdx
    rcx = v5546;

    // 0x141309a77: add rbx, rdx
    rbx = v5582;

    // 0x141309a7a: add rbx, rcx
    rbx = v5590;

    // 0x141309a82: mov r15, r13
    r15 = v5056;

    // 0x141309a85: mov r11, r13
    r11 = v5056;

    // 0x141309a8b: mov rax, r13
    rax = v5056;

    // 0x141309a9c: mov r13, r8
    r13 = v5635;

    // 0x141309aae: add r13, rcx
    r13 = v5648;

    // 0x141309ab8: mov rcx, rdx
    rcx = v5671;

    // 0x141309abf: add rcx, r13
    rcx = v5663;

    // 0x141309ada: add rsi, rsi
    rsi = v5710;

    // 0x141309ae2: add rcx, rdi
    rcx = v5725;

    // 0x141309ae5: mov r12, rcx
    r12 = v5727;

    // 0x141309ae8: sub rcx, rsi
    rcx = v5727;

    // 0x141309b3c: mov r11, r9
    r11 = v5701;

    // 0x141309b88: mov rax, qword ptr [rbp - 0xc0]
    rax = v4035;

    // 0x141309b93: mov rax, r11
    rax = v5979;

    // 0x141309bb6: mov r13, qword ptr [rbp - 0x30]
    r13 = v5441;

    // 0x141309bba: imul rdx, r13
    rdx = v6013;

    // 0x141309bde: mov r15, qword ptr [rbp - 0x40]
    r15 = v3032;

    // 0x141309bf0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4061;

    // 0x141309bf4: xor rsi, rdx
    rsi = v6086;

    // 0x141309bfb: mov rcx, rsi
    rcx = v6097;

    // 0x141309c02: mov rdi, rsi
    rdi = v6097;

    // 0x141309c0c: add r9, rax
    r9 = v6072;

    // 0x141309c19: mov r11, rdi
    r11 = v6145;

    // 0x141309c2a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4009;

    // 0x141309c31: mov rsi, rdi
    rsi = v6167;

    // 0x141309c34: xor rsi, rax
    rsi = t91;

    // 0x141309c37: imul rsi, rax
    rsi = t92;

    // 0x141309c3b: mov rcx, rsi
    rcx = v6178;

    // 0x141309c3e: shr rcx, 0x3c
    rcx = t93;

    // 0x141309c42: mov rdx, rsi
    rdx = v6178;

    // 0x141309c45: shr rdx, 0x20
    rdx = t94;

    // 0x141309c49: shr rdx, cl
    rdx = t95;

    // 0x141309c56: mov r10, rdi
    r10 = v6167;

    // 0x141309c59: mov r14, rdi
    r14 = v6167;

    // 0x141309c5c: xor r10, r8
    r10 = t96;

    // 0x141309c5f: imul r10, r8
    r10 = t97;

    // 0x141309c63: mov rcx, r10
    rcx = v6220;

    // 0x141309c66: shr rcx, 0x3c
    rcx = t98;

    // 0x141309c6a: mov rdi, r10
    rdi = v6220;

    // 0x141309c6d: shr rdi, 0x20
    rdi = t99;

    // 0x141309c71: shr rdi, cl
    rdi = t100;

    // 0x141309c74: xor rdx, rsi
    rdx = t101;

    // 0x141309c77: imul rdx, rax
    rdx = t102;

    // 0x141309c7b: xor rdi, r10
    rdi = t103;

    // 0x141309c7e: imul rdi, r8
    rdi = t104;

    // 0x141309c82: xor rdx, rdi
    rdx = t105;

    // 0x141309c8f: xor rax, rdx
    rax = t106;

    // 0x141309c9c: mov rsi, r14
    rsi = v6211;

    // 0x141309c9f: xor rsi, rdx
    rsi = t107;

    // 0x141309ca2: imul rsi, rdx
    rsi = t108;

    // 0x141309ca6: mov rcx, rsi
    rcx = v6298;

    // 0x141309ca9: shr rcx, 0x3c
    rcx = t109;

    // 0x141309cad: mov r8, rsi
    r8 = v6298;

    // 0x141309cb0: shr r8, 0x20
    r8 = t110;

    // 0x141309cb4: shr r8, cl
    r8 = t111;

    // 0x141309cb7: xor r8, rsi
    r8 = t112;

    // 0x141309cba: imul r8, rdx
    r8 = t113;

    // 0x141309cbe: xor r8, rdi
    r8 = t114;

    // 0x141309ccb: xor rsi, r8
    rsi = t115;

    // 0x141309cd8: mov r8, r14
    r8 = v6211;

    // 0x141309cdb: mov r12, r14
    r12 = v6211;

    // 0x141309cde: xor r8, rdx
    r8 = t116;

    // 0x141309ce1: imul r8, rdx
    r8 = t117;

    // 0x141309ce5: mov rcx, r8
    rcx = v6367;

    // 0x141309ce8: shr rcx, 0x3c
    rcx = t118;

    // 0x141309cec: mov r10, r8
    r10 = v6367;

    // 0x141309cef: shr r10, 0x20
    r10 = t119;

    // 0x141309cf3: shr r10, cl
    r10 = t120;

    // 0x141309cf6: or rsi, rax
    rsi = t121;

    // 0x141309cf9: xor r10, r8
    r10 = t122;

    // 0x141309cfc: imul r10, rdx
    r10 = t123;

    // 0x141309d00: xor r10, rdi
    r10 = t124;

    // 0x141309d0d: xor rcx, r10
    rcx = t125;

    // 0x141309d1d: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6432;

    // 0x141309d22: mov r14, qword ptr [rbp - 0x20]
    r14 = v2794;

    // 0x141309d3d: imul rax, r8
    rax = v6468;

    // 0x141309d44: or rcx, rsi
    rcx = t126;

    // 0x141309d51: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5104;

    // 0x141309d55: mov rcx, qword ptr [rcx + rsi]
    rcx = t127;

    // 0x141309d5d: sete r8b
    r8 = t128;

    // 0x141309d61: mov r11, r8
    r11 = v6511;

    // 0x141309d6e: mov r10, r12
    r10 = v6358;

    // 0x141309d71: xor r10, r8
    r10 = t129;

    // 0x141309d74: imul r10, r8
    r10 = t130;

    // 0x141309d78: mov rcx, r10
    rcx = v6526;

    // 0x141309d7b: shr rcx, 0x3c
    rcx = t131;

    // 0x141309d7f: mov rsi, r10
    rsi = v6526;

    // 0x141309d82: shr rsi, 0x20
    rsi = t132;

    // 0x141309d86: shr rsi, cl
    rsi = t133;

    // 0x141309d97: and r11d, r13d
    r11 = t134;

    // 0x141309d9e: xor rsi, r10
    rsi = t135;

    // 0x141309da1: imul rsi, r8
    rsi = t136;

    // 0x141309da5: xor rsi, rdi
    rsi = t137;

    // 0x141309daf: mov rcx, rsi
    rcx = v6598;

    // 0x141309db2: sub rcx, rax
    rcx = t138;

    // 0x141309dbf: add rdx, rcx
    rdx = t139;

    // 0x141309dc2: imul rdx, r11
    rdx = t140;

    // 0x141309dc6: add rdx, rax
    rdx = t141;

    // 0x141309dc9: mov rcx, r15
    rcx = v6080;

    // 0x141309dd1: mov r10, r14
    r10 = v6444;

    // 0x141309dde: sub rbx, rdx
    rbx = t142;

    // 0x141309de9: mov rax, qword ptr [rbp - 0xf8]
    rax = v3392;

    // 0x141309e03: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3160;

    // 0x141309e07: xor rsi, rdi
    rsi = v6703;

    // 0x141309e0e: mov rcx, rsi
    rcx = v6714;

    // 0x141309e15: mov r8, rsi
    r8 = v6714;

    // 0x141309e22: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3507;

    // 0x141309e3b: mov rax, r8
    rax = v6776;

    // 0x141309e3e: sub rax, rdx
    rax = t143;

    // 0x141309e41: sub rax, rbx
    rax = v6796;

    // 0x141309e4e: add r13, rax
    r13 = t144;

    // 0x141309e59: add r14, rdx
    r14 = v6648;

    // 0x141309e66: sub r15, r14
    r15 = t145;

    // 0x141309e7b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3539;

    // 0x141309e82: xor rsi, rdi
    rsi = t146;

    // 0x141309e85: imul rsi, rdi
    rsi = t147;

    // 0x141309e89: mov rcx, rsi
    rcx = v6861;

    // 0x141309e8c: shr rcx, 0x3c
    rcx = t148;

    // 0x141309e90: mov rax, rsi
    rax = v6861;

    // 0x141309e93: shr rax, 0x20
    rax = t149;

    // 0x141309e97: shr rax, cl
    rax = t150;

    // 0x141309e9a: xor rax, rsi
    rax = t151;

    // 0x141309e9d: imul rax, rdi
    rax = t152;

    // 0x141309ea1: xor rax, qword ptr [rbp - 0xe8]
    rax = t153;

    // 0x141309eb2: add rcx, rax
    rcx = t154;

    // 0x141309eb9: sub rax, rdx
    rax = t155;

    // 0x141309ebc: sub rax, rbx
    rax = v6929;

    // 0x141309ebf: sub rax, r13
    rax = v6937;

    // 0x141309ec2: sub rax, r15
    rax = v6945;

    // 0x141309ecf: add rcx, rax
    rcx = t156;

    // 0x141309ed2: add r14, qword ptr [rbp - 0xc8]
    r14 = t157;

    // 0x141309ed9: add r14, r15
    r14 = v6971;

    // 0x141309ee6: add rax, r14
    rax = t158;

    // 0x141309ef1: add rax, rcx
    rax = v6989;

    // 0x141309ef4: mov r13, rax
    r13 = v7001;

    // 0x141309efb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4061;

    // 0x141309eff: mov r9, qword ptr [rbp - 0x100]
    r9 = v3983;

    // 0x141309f06: sub r9, rdx
    r9 = v7024;

    // 0x141309f09: mov r15, qword ptr [rbp - 0x10]
    r15 = v5402;

    // 0x141309f0d: mov rax, r15
    rax = v7034;

    // 0x141309f10: imul rax, r9
    rax = v7026;

    // 0x141309f21: add rdx, rax
    rdx = v7038;

    // 0x141309f24: sub rcx, rdx
    rcx = t159;

    // 0x141309f31: add rdi, rcx
    rdi = t160;

    // 0x141309f34: mov r11, qword ptr [rbp - 8]
    r11 = v6448;

    // 0x141309f38: imul rdi, r11
    rdi = v7069;

    // 0x141309f3c: add rax, rdi
    rax = t161;

    // 0x141309f3f: sub r9, rax
    r9 = t162;

    // 0x141309f42: mov r14, qword ptr [rbp - 0x88]
    r14 = v3996;

    // 0x141309f49: mov eax, r14d
    rax = t163;

    // 0x141309f56: imul rcx, rax
    rcx = t164;

    // 0x141309f5a: sub rax, rdx
    rax = t165;

    // 0x141309f5d: sub rcx, rdx
    rcx = t166;

    // 0x141309f60: mov r10, qword ptr [rbp - 0x90]
    r10 = v4100;

    // 0x141309f67: mov r8, r10
    r8 = v7126;

    // 0x141309f6a: sub r8, rdx
    r8 = t167;

    // 0x141309f6d: add rdx, rdi
    rdx = t168;

    // 0x141309f70: sub rax, rdi
    rax = t169;

    // 0x141309f73: sub rcx, rdi
    rcx = t170;

    // 0x141309f76: sub r8, rdi
    r8 = t171;

    // 0x141309f79: mov rdi, r9
    rdi = v7091;

    // 0x141309f7c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6569;

    // 0x141309f80: imul rdi, rsi
    rdi = t172;

    // 0x141309f84: add rdx, rdi
    rdx = t173;

    // 0x141309f87: sub rax, rdi
    rax = t174;

    // 0x141309f8a: sub rcx, rdi
    rcx = t175;

    // 0x141309f8d: sub r8, rdi
    r8 = t176;

    // 0x141309f98: add rdx, rax
    rdx = v7178;

    // 0x141309f9b: sub rcx, rax
    rcx = v7194;

    // 0x141309f9e: sub r8, rax
    r8 = v7202;

    // 0x141309fa1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6747;

    // 0x141309fa9: add rdx, rcx
    rdx = v7225;

    // 0x141309fac: sub r8, rcx
    r8 = v7241;

    // 0x141309fb7: add r8, rdx
    r8 = v7255;

    // 0x141309fba: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x141309fc8: mov rax, r12
    rax = v6679;

    // 0x141309fcb: or rax, r11
    rax = v7077;

    // 0x141309fce: mov rcx, r15
    rcx = v7034;

    // 0x141309fde: imul r13, r15
    r13 = v7325;

    // 0x141309fec: imul r12, r15
    r12 = v7331;

    // 0x141309ffa: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x14130a001: mov r8, r14
    r8 = v7099;

    // 0x14130a004: sub r8, rdx
    r8 = t177;

    // 0x14130a011: add r8, rdi
    r8 = t178;

    // 0x14130a014: mov r15, r8
    r15 = v7360;

    // 0x14130a01a: or rcx, rsi
    rcx = t179;

    // 0x14130a02e: sub r10, r11
    r10 = t180;

    // 0x14130a042: lea r8, [r10 + r14]
    r8 = t181;

    // 0x14130a046: imul r8, rcx
    r8 = t182;

    // 0x14130a04e: imul rcx, r15
    rcx = t183;

    // 0x14130a052: add rdx, rcx
    rdx = t184;

    // 0x14130a055: mov r10, qword ptr [rbp - 0x60]
    r10 = v6498;

    // 0x14130a059: sub r10, rdx
    r10 = t185;

    // 0x14130a05c: add r10, rdi
    r10 = t186;

    // 0x14130a05f: sub r15, rcx
    r15 = t187;

    // 0x14130a062: mov rcx, rbx
    rcx = v7249;

    // 0x14130a065: mov r11, qword ptr [rbp - 0x18]
    r11 = v6679;

    // 0x14130a069: or rcx, r11
    rcx = v7482;

    // 0x14130a077: sub r15, r10
    r15 = v7472;

    // 0x14130a07a: add r10, rdx
    r10 = v7446;

    // 0x14130a087: add rcx, r10
    rcx = t188;

    // 0x14130a08a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3889;

    // 0x14130a095: add rcx, r15
    rcx = v7524;

    // 0x14130a098: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x14130a0a3: or rax, rsi
    rax = t189;

    // 0x14130a0a6: or rax, rdx
    rax = v7559;

    // 0x14130a0a9: mov r15, rdx
    r15 = v7532;

    // 0x14130a0ac: or rax, rbx
    rax = v7566;

    // 0x14130a0af: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4061;

    // 0x14130a0b3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4009;

    // 0x14130a0ba: sub rcx, rbx
    rcx = v7584;

    // 0x14130a0bd: imul rax, rcx
    rax = t190;

    // 0x14130a0c1: add rax, rbx
    rax = v7594;

    // 0x14130a0d2: mov rsi, r9
    rsi = v7339;

    // 0x14130a0d8: mov rax, qword ptr [rbp - 0x58]
    rax = v4048;

    // 0x14130a0dc: sub rax, rcx
    rax = t191;

    // 0x14130a0e9: add rdx, rax
    rdx = t192;

    // 0x14130a0ec: mov r10, qword ptr [rbp - 0x110]
    r10 = v3520;

    // 0x14130a11b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3062;

    // 0x14130a125: mov r9, qword ptr [rbp - 0x118]
    r9 = v3410;

    // 0x14130a139: or rsi, r15
    rsi = v7720;

    // 0x14130a13c: imul rsi, rdx
    rsi = v7640;

    // 0x14130a14d: add rdx, rsi
    rdx = t193;

    // 0x14130a161: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5979;

    // 0x14130a169: sub rdx, rbx
    rdx = v7764;

    // 0x14130a16c: imul rdx, qword ptr [rbp - 8]
    rdx = v7770;

    // 0x14130a171: sub rcx, rbx
    rcx = v7766;

    // 0x14130a177: mov r9, qword ptr [rbp - 0x50]
    r9 = v6569;

    // 0x14130a17b: imul rcx, r9
    rcx = t194;

    // 0x14130a17f: add rcx, rdx
    rcx = t195;

    // 0x14130a19e: lea r8, [rcx + rbx]
    r8 = v7804;

    // 0x14130a1a2: sub rdx, rcx
    rdx = t196;

    // 0x14130a1a9: add r8, rdx
    r8 = v7824;

    // 0x14130a1ac: add rdx, rcx
    rdx = v7804;

    // 0x14130a1af: sub rsi, rdx
    rsi = t197;

    // 0x14130a1b7: add r8, rsi
    r8 = v7838;

    // 0x14130a1ba: neg rdx
    rdx = t197;

    // 0x14130a1bd: sub rdx, rsi
    rdx = v7874;

    // 0x14130a1c4: add rdx, r8
    rdx = v7866;

    // 0x14130a1db: mov rax, r10
    rax = v7915;

    // 0x14130a1de: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14130a1e5: sub rax, rcx
    rax = t198;

    // 0x14130a1ec: mov rsi, r15
    rsi = v7573;

    // 0x14130a1ef: add rax, rcx
    rax = v7925;

    // 0x14130a1f9: mov rax, r9
    rax = v7798;

    // 0x14130a1fc: mov r15, r9
    r15 = v7798;

    // 0x14130a1ff: mov r8, qword ptr [rbp - 0x120]
    r8 = v4074;

    // 0x14130a218: add rcx, r8
    rcx = v7964;

    // 0x14130a237: add rdx, r8
    rdx = v7992;

    // 0x14130a23a: mov r11, qword ptr [rbp - 0x88]
    r11 = v7484;

    // 0x14130a245: add rcx, rdx
    rcx = v8006;

    // 0x14130a248: sub r8, rdx
    r8 = v7992;

    // 0x14130a24f: add r8, rcx
    r8 = v8010;

    // 0x14130a259: mov rax, qword ptr [rbp - 0x128]
    rax = v3955;

    // 0x14130a267: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6145;

    // 0x14130a26b: mov rax, qword ptr [rbp - 0x30]
    rax = v6598;

    // 0x14130a26f: sub rax, rbx
    rax = t199;

    // 0x14130a27c: add r9, rax
    r9 = t200;

    // 0x14130a28c: imul rcx, qword ptr [rbp - 8]
    rcx = v8086;

    // 0x14130a295: mov rax, r15
    rax = v7962;

    // 0x14130a298: imul r9, r15
    r9 = t201;

    // 0x14130a2ac: imul rcx, r15
    rcx = t202;

    // 0x14130a2b0: mov r15, rcx
    r15 = v8133;

    // 0x14130a2b7: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3077;

    // 0x14130a2d0: add rcx, rdx
    rcx = v8150;

    // 0x14130a2ef: add rdx, r8
    rdx = v8178;

    // 0x14130a2f6: add rcx, rdx
    rcx = v8190;

    // 0x14130a2f9: sub r8, rdx
    r8 = v8178;

    // 0x14130a300: add r8, rcx
    r8 = v8194;

    // 0x14130a30a: add r9, rbx
    r9 = t203;

    // 0x14130a30d: mov rax, qword ptr [rbp - 0x80]
    rax = v6776;

    // 0x14130a311: sub rax, r9
    rax = t204;

    // 0x14130a31e: add r11, rax
    r11 = t205;

    // 0x14130a321: sub r14, qword ptr [rbp - 0x40]
    r14 = t206;

    // 0x14130a32f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x14130a336: imul rax, rcx
    rax = t207;

    // 0x14130a33a: lea rdi, [r14 + rcx]
    rdi = t208;

    // 0x14130a33e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7386;

    // 0x14130a342: sub rdi, rdx
    rdi = t209;

    // 0x14130a345: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6679;

    // 0x14130a34d: sub r12, r15
    r12 = t210;

    // 0x14130a35a: add r15, r12
    r15 = t211;

    // 0x14130a361: add rax, r14
    rax = t212;

    // 0x14130a364: sub rax, rdx
    rax = t213;

    // 0x14130a367: sub rax, rdi
    rax = v8325;

    // 0x14130a36a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6747;

    // 0x14130a376: sub r12, r15
    r12 = v8295;

    // 0x14130a383: add rbx, r12
    rbx = t214;

    // 0x14130a38a: mov r8, qword ptr [rbp - 0x130]
    r8 = v4087;

    // 0x14130a3b1: add rcx, r8
    rcx = v8373;

    // 0x14130a3b4: sub r10, r8
    r10 = t215;

    // 0x14130a3b7: add r10, rsi
    r10 = v8399;

    // 0x14130a3ba: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3889;

    // 0x14130a3c5: add r10, rcx
    r10 = v8391;

    // 0x14130a3c8: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x14130a3d6: add r14, qword ptr [rbp - 0x90]
    r14 = t216;

    // 0x14130a3dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7427;

    // 0x14130a3e1: add rcx, qword ptr [rbp - 0x10]
    rcx = t217;

    // 0x14130a3e5: sub r14, rdi
    r14 = v8442;

    // 0x14130a3e8: add rcx, rdi
    rcx = v8452;

    // 0x14130a3eb: sub r14, rax
    r14 = v8460;

    // 0x14130a3ee: add rcx, rax
    rcx = v8468;

    // 0x14130a3fb: add rax, rcx
    rax = t218;

    // 0x14130a402: mov rdi, rdx
    rdi = v8415;

    // 0x14130a405: add rax, r14
    rax = v8494;

    // 0x14130a40f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4035;

    // 0x14130a416: mov rax, rdx
    rax = v8527;

    // 0x14130a419: sub rax, r9
    rax = t219;

    // 0x14130a41c: add rax, qword ptr [rbp - 0x58]
    rax = t220;

    // 0x14130a420: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3970;

    // 0x14130a427: sub rax, r11
    rax = v8539;

    // 0x14130a42a: sub rax, rsi
    rax = t221;

    // 0x14130a437: add rcx, rax
    rcx = t222;

    // 0x14130a43a: add r9, rsi
    r9 = t223;

    // 0x14130a43d: add r9, r11
    r9 = v8575;

    // 0x14130a44a: add rax, r9
    rax = t224;

    // 0x14130a451: add rax, rcx
    rax = v8593;

    // 0x14130a45b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6910;

    // 0x14130a477: add rax, rcx
    rax = v8640;

    // 0x14130a481: sub r12, rbx
    r12 = v8351;

    // 0x14130a48e: add rax, r12
    rax = t225;

    // 0x14130a49c: add r13, qword ptr [rbp - 0x20]
    r13 = t226;

    // 0x14130a4a0: add r13, r15
    r13 = v8705;

    // 0x14130a4a3: add r13, rbx
    r13 = v8713;

    // 0x14130a4a6: add r13, rax
    r13 = v8721;

    // 0x14130a4b3: add rax, r13
    rax = t227;

    // 0x14130a4b6: add rax, qword ptr [rbp - 0x70]
    rax = t228;

    // 0x14130a4ba: mov r12, r8
    r12 = v8429;

    // 0x14130a4c4: pop rbp
    rbp = v2057;

    // 0x14043dbaa: mov rsp, r12
    rsp = v8755;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7275;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7538;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7598;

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
    r9 = v7743;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7894;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7941;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8030;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8049;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8214;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8421;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8508;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043dbba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint8_t*)0x7fff001fee77 = t236;
    *(uint8_t*)0x7fff001fee76 = t237;
    *(uint8_t*)0x7fff001fee75 = t238;
    *(uint8_t*)0x7fff001fee74 = t239;
    *(uint8_t*)0x7fff001fee73 = t240;
    *(uint8_t*)0x7fff001fee72 = t241;
    *(uint8_t*)0x7fff001fee71 = t242;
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
    *(uint8_t*)0x7fff001fee97 = t243;
    *(uint8_t*)0x7fff001fee96 = t244;
    *(uint8_t*)0x7fff001fee95 = t245;
    *(uint8_t*)0x7fff001fee94 = t246;
    *(uint8_t*)0x7fff001fee93 = t247;
    *(uint8_t*)0x7fff001fee92 = t248;
    *(uint8_t*)0x7fff001fee91 = t249;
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
    *(uint8_t*)0x7fff001feecf = t250;
    *(uint8_t*)0x7fff001feece = t251;
    *(uint8_t*)0x7fff001feecd = t252;
    *(uint8_t*)0x7fff001feecc = t253;
    *(uint8_t*)0x7fff001feecb = t254;
    *(uint8_t*)0x7fff001feeca = t255;
    *(uint8_t*)0x7fff001feec9 = t256;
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
    *(uint8_t*)0x7fff001fee27 = t257;
    *(uint8_t*)0x7fff001fee26 = t258;
    *(uint8_t*)0x7fff001fee25 = t259;
    *(uint8_t*)0x7fff001fee24 = t260;
    *(uint8_t*)0x7fff001fee23 = t261;
    *(uint8_t*)0x7fff001fee22 = t262;
    *(uint8_t*)0x7fff001fee21 = t263;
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
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t271;
    *(uint8_t*)0x7fff001fef3e = t272;
    *(uint8_t*)0x7fff001fef3d = t273;
    *(uint8_t*)0x7fff001fef3c = t274;
    *(uint8_t*)0x7fff001fef3b = t275;
    *(uint8_t*)0x7fff001fef3a = t276;
    *(uint8_t*)0x7fff001fef39 = t277;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t278;
    *(uint8_t*)0x7fff001fef46 = t279;
    *(uint8_t*)0x7fff001fef45 = t280;
    *(uint8_t*)0x7fff001fef44 = t281;
    *(uint8_t*)0x7fff001fef43 = t282;
    *(uint8_t*)0x7fff001fef42 = t283;
    *(uint8_t*)0x7fff001fef41 = t284;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t285;
    *(uint8_t*)0x7fff001fef66 = t286;
    *(uint8_t*)0x7fff001fef65 = t287;
    *(uint8_t*)0x7fff001fef64 = t288;
    *(uint8_t*)0x7fff001fef63 = t289;
    *(uint8_t*)0x7fff001fef62 = t290;
    *(uint8_t*)0x7fff001fef61 = t291;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t292;
    *(uint8_t*)0x7fff001fef96 = t293;
    *(uint8_t*)0x7fff001fef95 = t294;
    *(uint8_t*)0x7fff001fef94 = t295;
    *(uint8_t*)0x7fff001fef93 = t296;
    *(uint8_t*)0x7fff001fef92 = t297;
    *(uint8_t*)0x7fff001fef91 = t298;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t299;
    *(uint8_t*)0x7fff001fef9e = t300;
    *(uint8_t*)0x7fff001fef9d = t301;
    *(uint8_t*)0x7fff001fef9c = t302;
    *(uint8_t*)0x7fff001fef9b = t303;
    *(uint8_t*)0x7fff001fef9a = t304;
    *(uint8_t*)0x7fff001fef99 = t305;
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
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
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

    // 0x140390f4b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c52db0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c52dc1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141309227: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141309247: mov edx, eax
    *(bytes<0>*)<sym> = t313;

    // 0x141309249: and edx, ecx
    *(bytes<0>*)<sym> = t314;

    // 0x14130924b: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint32_t*)0x7fff001fedf8 = v2801;

    // 0x14130924e: lea r13d, [rax + 0x1c]
    *(bytes<0>*)<sym> = t318;

    // 0x141309252: and r13d, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x14130925b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t320;
    *(uint8_t*)0x7fff001fed8e = t321;
    *(uint8_t*)0x7fff001fed8d = t322;
    *(uint8_t*)0x7fff001fed8c = t323;
    *(uint8_t*)0x7fff001fed8b = t324;
    *(uint8_t*)0x7fff001fed8a = t325;
    *(uint8_t*)0x7fff001fed89 = t326;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141309266: mov eax, edx
    *(bytes<0>*)<sym> = t327;

    // 0x141309268: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t328;
    *(uint8_t*)0x7fff001fee2e = t329;
    *(uint8_t*)0x7fff001fee2d = t330;
    *(uint8_t*)0x7fff001fee2c = t331;
    *(uint8_t*)0x7fff001fee2b = t332;
    *(uint8_t*)0x7fff001fee2a = t333;
    *(uint8_t*)0x7fff001fee29 = t334;
    *(uint64_t*)0x7fff001fee28 = v2842;

    // 0x14130926c: and eax, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x14130926e: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t336;
    *(uint8_t*)0x7fff001fee1a = t337;
    *(uint8_t*)0x7fff001fee19 = t338;
    *(uint32_t*)0x7fff001fee18 = v2863;

    // 0x141309273: cmp r13d, 0x1c
    *(bytes<0>*)<sym> = t339;

    // 0x14130927a: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t340;

    // 0x14130928b: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t341;
    *(uint8_t*)0x7fff001fedce = t342;
    *(uint8_t*)0x7fff001fedcd = t343;
    *(uint8_t*)0x7fff001fedcc = t344;
    *(uint8_t*)0x7fff001fedcb = t345;
    *(uint8_t*)0x7fff001fedca = t346;
    *(uint8_t*)0x7fff001fedc9 = t347;
    *(uint64_t*)0x7fff001fedc8 = v2914;

    // 0x14130928f: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t348;

    // 0x14130929d: movzx eax, al
    *(bytes<0>*)<sym> = t349;
    *(bytes<0>*)<sym> = t350;

    // 0x1413092c0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x1413092c4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xda6e2edb30d73d00;

    // 0x1413092d9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe3e420ca0df83e0e;

    // 0x1413092df: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3032;

    // 0x1413092ef: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe3e420ca0df83e0d;

    // 0x1413092f8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3062;

    // 0x141309307: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3077;

    // 0x141309380: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3209;

    // 0x141309392: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v3237;

    // 0x1413093a8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3268;

    // 0x1413093b2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3286;

    // 0x1413093c6: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3160;

    // 0x1413093ef: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3205;

    // 0x141309402: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xf6;
    *(uint8_t*)0x7fff001fed3e = 0xa3;
    *(uint8_t*)0x7fff001fed3d = 0xa1;
    *(uint8_t*)0x7fff001fed3c = 0xe8;
    *(uint8_t*)0x7fff001fed3b = 0x26;
    *(uint8_t*)0x7fff001fed3a = 0x76;
    *(uint8_t*)0x7fff001fed39 = 0x60;
    *(uint64_t*)0x7fff001fed38 = v3392;

    // 0x14130940f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3410;

    // 0x141309454: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x40388ab12ef50fe0;

    // 0x14130945a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3507;

    // 0x141309462: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3520;

    // 0x1413094df: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t358;
    *(uint8_t*)0x7fff001fed46 = t359;
    *(uint8_t*)0x7fff001fed45 = t360;
    *(uint8_t*)0x7fff001fed44 = t361;
    *(uint8_t*)0x7fff001fed43 = t362;
    *(uint8_t*)0x7fff001fed42 = t363;
    *(uint8_t*)0x7fff001fed41 = t364;
    *(uint64_t*)0x7fff001fed40 = v3539;

    // 0x141309518: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t365;
    *(uint8_t*)0x7fff001fed4e = t366;
    *(uint8_t*)0x7fff001fed4d = t367;
    *(uint8_t*)0x7fff001fed4c = t368;
    *(uint8_t*)0x7fff001fed4b = t369;
    *(uint8_t*)0x7fff001fed4a = t370;
    *(uint8_t*)0x7fff001fed49 = t371;
    *(uint64_t*)0x7fff001fed48 = v3626;

    // 0x14130952f: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3013;

    // 0x141309577: cmp r8, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x141309588: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3858;

    // 0x141309592: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3876;

    // 0x14130959c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3889;

    // 0x1413095dd: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t373;
    *(uint8_t*)0x7fff001fed0e = t374;
    *(uint8_t*)0x7fff001fed0d = t375;
    *(uint8_t*)0x7fff001fed0c = t376;
    *(uint8_t*)0x7fff001fed0b = t377;
    *(uint8_t*)0x7fff001fed0a = t378;
    *(uint8_t*)0x7fff001fed09 = t379;
    *(uint64_t*)0x7fff001fed08 = v3955;

    // 0x1413095e8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x9f;
    *(uint8_t*)0x7fff001fed6e = 0x7e;
    *(uint8_t*)0x7fff001fed6d = 0x6;
    *(uint8_t*)0x7fff001fed6c = 0xa6;
    *(uint8_t*)0x7fff001fed6b = 0xce;
    *(uint8_t*)0x7fff001fed6a = 0x19;
    *(uint8_t*)0x7fff001fed69 = 0xd9;
    *(uint64_t*)0x7fff001fed68 = v3970;

    // 0x1413095f4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t380;
    *(uint8_t*)0x7fff001fed36 = t381;
    *(uint8_t*)0x7fff001fed35 = t382;
    *(uint8_t*)0x7fff001fed34 = t383;
    *(uint8_t*)0x7fff001fed33 = t384;
    *(uint8_t*)0x7fff001fed32 = t385;
    *(uint8_t*)0x7fff001fed31 = t386;
    *(uint64_t*)0x7fff001fed30 = v3983;

    // 0x141309600: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t387;
    *(uint8_t*)0x7fff001fedae = t388;
    *(uint8_t*)0x7fff001fedad = t389;
    *(uint8_t*)0x7fff001fedac = t390;
    *(uint8_t*)0x7fff001fedab = t391;
    *(uint8_t*)0x7fff001fedaa = t392;
    *(uint8_t*)0x7fff001feda9 = t393;
    *(uint64_t*)0x7fff001feda8 = v3996;

    // 0x14130960c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t394;
    *(uint8_t*)0x7fff001fed86 = t395;
    *(uint8_t*)0x7fff001fed85 = t396;
    *(uint8_t*)0x7fff001fed84 = t397;
    *(uint8_t*)0x7fff001fed83 = t398;
    *(uint8_t*)0x7fff001fed82 = t399;
    *(uint8_t*)0x7fff001fed81 = t400;
    *(uint64_t*)0x7fff001fed80 = v4009;

    // 0x14130961b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4022;

    // 0x141309627: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v4035;

    // 0x141309636: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t401;
    *(uint8_t*)0x7fff001fedde = t402;
    *(uint8_t*)0x7fff001feddd = t403;
    *(uint8_t*)0x7fff001feddc = t404;
    *(uint8_t*)0x7fff001feddb = t405;
    *(uint8_t*)0x7fff001fedda = t406;
    *(uint8_t*)0x7fff001fedd9 = t407;
    *(uint64_t*)0x7fff001fedd8 = v4048;

    // 0x141309642: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4061;

    // 0x14130964e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4074;

    // 0x14130965d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t408;
    *(uint8_t*)0x7fff001fed06 = t409;
    *(uint8_t*)0x7fff001fed05 = t410;
    *(uint8_t*)0x7fff001fed04 = t411;
    *(uint8_t*)0x7fff001fed03 = t412;
    *(uint8_t*)0x7fff001fed02 = t413;
    *(uint8_t*)0x7fff001fed01 = t414;
    *(uint64_t*)0x7fff001fed00 = v4087;

    // 0x14130966c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t415;
    *(uint8_t*)0x7fff001feda6 = t416;
    *(uint8_t*)0x7fff001feda5 = t417;
    *(uint8_t*)0x7fff001feda4 = t418;
    *(uint8_t*)0x7fff001feda3 = t419;
    *(uint8_t*)0x7fff001feda2 = t420;
    *(uint8_t*)0x7fff001feda1 = t421;
    *(uint64_t*)0x7fff001feda0 = v4100;

    // 0x141309681: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1413096c8: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413096d1: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413096fb: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309706: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309717: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309725: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309756: add ecx, 0x20
    *(bytes<0>*)<sym> = t422;

    // 0x14130975e: and ecx, edi
    *(bytes<0>*)<sym> = t423;

    // 0x141309760: cmp ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t424;

    // 0x141309767: adc esi, 0
    *(bytes<0>*)<sym> = t425;

    // 0x14130976c: and edx, edi
    *(bytes<0>*)<sym> = t426;

    // 0x141309775: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t427;

    // 0x141309794: movzx eax, cl
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x14130979e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t430;
    *(uint8_t*)0x7fff001fee2e = t431;
    *(uint8_t*)0x7fff001fee2d = t432;
    *(uint8_t*)0x7fff001fee2c = t433;
    *(uint8_t*)0x7fff001fee2b = t434;
    *(uint8_t*)0x7fff001fee2a = t435;
    *(uint8_t*)0x7fff001fee29 = t436;
    *(uint64_t*)0x7fff001fee28 = v4591;

    // 0x1413097c1: lea esi, [rax + r9]
    *(bytes<0>*)<sym> = t437;

    // 0x1413097cc: mov edi, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x1413097d2: and edi, r15d
    *(bytes<0>*)<sym> = t438;

    // 0x1413097d5: and r8d, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x1413097d8: and esi, r15d
    *(bytes<0>*)<sym> = t439;

    // 0x1413097e2: mov r14d, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x1413097e8: shr r14d, 0xf
    *(bytes<0>*)<sym> = t441;

    // 0x1413097f0: and r14d, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x1413097fc: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309805: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309813: and r8d, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x14130981c: and r15d, r11d
    *(bytes<0>*)<sym> = t443;

    // 0x14130981f: shl r11d, 0xf
    *(bytes<0>*)<sym> = t444;

    // 0x141309823: or r11d, esi
    *(bytes<0>*)<sym> = t445;

    // 0x141309826: mov esi, r13d
    *(bytes<0>*)<sym> = t446;

    // 0x141309829: shr esi, 0x1e
    *(bytes<0>*)<sym> = t447;

    // 0x141309832: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130983d: test r9d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130984e: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130985c: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14130987d: and r11d, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x141309880: movzx eax, al
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x141309883: shl eax, 0x1e
    *(bytes<0>*)<sym> = t451;

    // 0x141309886: or r11d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1413098a8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5013;

    // 0x1413098ef: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5104;

    // 0x1413099ca: mov dword ptr [r12 + rcx], r11d
    *(uint8_t*)0x7fff001fed5b = t453;
    *(uint8_t*)0x7fff001fed5a = t454;
    *(uint8_t*)0x7fff001fed59 = t455;
    *(uint8_t*)0x7fff001fed58 = t456;
    *(uint32_t*)0x7fff001fed58 = v4990;

    // 0x1413099e2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413099ef: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5402;

    // 0x141309a03: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7f2e85cbccdd5dc;

    // 0x141309a0c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5441;

    // 0x141309aaa: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5648;

    // 0x141309b0a: cmp rcx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309b45: cmp qword ptr [rbp - 8], r13
    *(bytes<0>*)<sym> = v5648;

    // 0x141309b4c: cmp r9, r13
    *(bytes<0>*)<sym> = v5701;

    // 0x141309b6d: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141309b84: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0xeb;
    *(uint8_t*)0x7fff001fedfe = 0x4b;
    *(uint8_t*)0x7fff001fedfd = 0x40;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0x2f;
    *(uint8_t*)0x7fff001fedfa = 0x32;
    *(uint8_t*)0x7fff001fedf9 = 0x5f;
    *(uint64_t*)0x7fff001fedf8 = v5979;

    // 0x141309c1c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xde;
    *(uint8_t*)0x7fff001fedce = 0xf5;
    *(uint8_t*)0x7fff001fedcd = 0xad;
    *(uint8_t*)0x7fff001fedcc = 0x46;
    *(uint8_t*)0x7fff001fedcb = 0x3c;
    *(uint8_t*)0x7fff001fedca = 0xe2;
    *(uint8_t*)0x7fff001fedc9 = 0x57;
    *(uint64_t*)0x7fff001fedc8 = v6145;

    // 0x141309d2c: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6448;

    // 0x141309d59: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = v5364;
    *(uint8_t*)0x7fff001fedd2 = v5365;
    *(uint8_t*)0x7fff001fedd1 = v5366;
    *(uint64_t*)0x7fff001fedd0 = v6498;

    // 0x141309d93: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v6126;

    // 0x141309d97: and r11d, r13d
    *(bytes<0>*)<sym> = t457;

    // 0x141309d9a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t458;
    *(uint8_t*)0x7fff001fede6 = t459;
    *(uint8_t*)0x7fff001fede5 = t460;
    *(uint8_t*)0x7fff001fede4 = t461;
    *(uint8_t*)0x7fff001fede3 = t462;
    *(uint8_t*)0x7fff001fede2 = t463;
    *(uint8_t*)0x7fff001fede1 = t464;
    *(uint64_t*)0x7fff001fede0 = v6569;

    // 0x141309da8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t465;
    *(uint8_t*)0x7fff001fee06 = t466;
    *(uint8_t*)0x7fff001fee05 = t467;
    *(uint8_t*)0x7fff001fee04 = t468;
    *(uint8_t*)0x7fff001fee03 = t469;
    *(uint8_t*)0x7fff001fee02 = t470;
    *(uint8_t*)0x7fff001fee01 = t471;
    *(uint64_t*)0x7fff001fee00 = v6598;

    // 0x141309e28: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6747;

    // 0x141309e37: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x17;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0x87;
    *(uint8_t*)0x7fff001fedb4 = 0xd3;
    *(uint8_t*)0x7fff001fedb3 = 0x26;
    *(uint8_t*)0x7fff001fedb2 = 0x8;
    *(uint8_t*)0x7fff001fedb1 = 0x6a;
    *(uint64_t*)0x7fff001fedb0 = v6776;

    // 0x141309eb5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t472;
    *(uint8_t*)0x7fff001fedbe = t473;
    *(uint8_t*)0x7fff001fedbd = t474;
    *(uint8_t*)0x7fff001fedbc = t475;
    *(uint8_t*)0x7fff001fedbb = t476;
    *(uint8_t*)0x7fff001fedba = t477;
    *(uint8_t*)0x7fff001fedb9 = t478;
    *(uint64_t*)0x7fff001fedb8 = v6910;

    // 0x141309ef7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t479;
    *(uint8_t*)0x7fff001fedc6 = t480;
    *(uint8_t*)0x7fff001fedc5 = t481;
    *(uint8_t*)0x7fff001fedc4 = t482;
    *(uint8_t*)0x7fff001fedc3 = t483;
    *(uint8_t*)0x7fff001fedc2 = t484;
    *(uint8_t*)0x7fff001fedc1 = t485;
    *(uint64_t*)0x7fff001fedc0 = v7001;

    // 0x141309f49: mov eax, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x141309f90: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6679;

    // 0x141309fc1: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t487;
    *(uint8_t*)0x7fff001fee46 = t488;
    *(uint8_t*)0x7fff001fee45 = t489;
    *(uint8_t*)0x7fff001fee44 = t490;
    *(uint8_t*)0x7fff001fee43 = t491;
    *(uint8_t*)0x7fff001fee42 = t492;
    *(uint8_t*)0x7fff001fee41 = t493;
    *(uint64_t*)0x7fff001fee40 = v7009;

    // 0x141309fc4: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v7275;

    // 0x14130a02a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x95;
    *(uint8_t*)0x7fff001fee26 = 0xa5;
    *(uint8_t*)0x7fff001fee25 = 0xa;
    *(uint8_t*)0x7fff001fee24 = 0xd2;
    *(uint8_t*)0x7fff001fee23 = 0x5b;
    *(uint8_t*)0x7fff001fee22 = 0xc3;
    *(uint8_t*)0x7fff001fee21 = 0xa0;
    *(uint64_t*)0x7fff001fee20 = v7386;

    // 0x14130a031: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t501;
    *(uint8_t*)0x7fff001feda6 = t502;
    *(uint8_t*)0x7fff001feda5 = t503;
    *(uint8_t*)0x7fff001feda4 = t504;
    *(uint8_t*)0x7fff001feda3 = t505;
    *(uint8_t*)0x7fff001feda2 = t506;
    *(uint8_t*)0x7fff001feda1 = t507;
    *(uint64_t*)0x7fff001feda0 = v7404;

    // 0x14130a04a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t508;
    *(uint8_t*)0x7fff001fedf6 = t509;
    *(uint8_t*)0x7fff001fedf5 = t510;
    *(uint8_t*)0x7fff001fedf4 = t511;
    *(uint8_t*)0x7fff001fedf3 = t512;
    *(uint8_t*)0x7fff001fedf2 = t513;
    *(uint8_t*)0x7fff001fedf1 = t514;
    *(uint64_t*)0x7fff001fedf0 = v7427;

    // 0x14130a06c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7484;

    // 0x14130a09f: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t515;
    *(uint8_t*)0x7fff001fee76 = t516;
    *(uint8_t*)0x7fff001fee75 = t517;
    *(uint8_t*)0x7fff001fee74 = t518;
    *(uint8_t*)0x7fff001fee73 = t519;
    *(uint8_t*)0x7fff001fee72 = t520;
    *(uint8_t*)0x7fff001fee71 = t521;
    *(uint64_t*)0x7fff001fee70 = v7538;

    // 0x14130a0c4: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t522;
    *(uint8_t*)0x7fff001fee96 = t523;
    *(uint8_t*)0x7fff001fee95 = t524;
    *(uint8_t*)0x7fff001fee94 = t525;
    *(uint8_t*)0x7fff001fee93 = t526;
    *(uint8_t*)0x7fff001fee92 = t527;
    *(uint8_t*)0x7fff001fee91 = t528;
    *(uint64_t*)0x7fff001fee90 = v7598;

    // 0x14130a114: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x7b;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0xd2;
    *(uint8_t*)0x7fff001feddc = 0x3e;
    *(uint8_t*)0x7fff001feddb = 0x83;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x19;
    *(uint64_t*)0x7fff001fedd8 = v7668;

    // 0x14130a150: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t529;
    *(uint8_t*)0x7fff001fef2e = t530;
    *(uint8_t*)0x7fff001fef2d = t531;
    *(uint8_t*)0x7fff001fef2c = t532;
    *(uint8_t*)0x7fff001fef2b = t533;
    *(uint8_t*)0x7fff001fef2a = t534;
    *(uint8_t*)0x7fff001fef29 = t535;
    *(uint64_t*)0x7fff001fef28 = v7743;

    // 0x14130a1c7: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t536;
    *(uint8_t*)0x7fff001fef36 = t537;
    *(uint8_t*)0x7fff001fef35 = t538;
    *(uint8_t*)0x7fff001fef34 = t539;
    *(uint8_t*)0x7fff001fef33 = t540;
    *(uint8_t*)0x7fff001fef32 = t541;
    *(uint8_t*)0x7fff001fef31 = t542;
    *(uint64_t*)0x7fff001fef30 = v7894;

    // 0x14130a1f2: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t543;
    *(uint8_t*)0x7fff001fef46 = t544;
    *(uint8_t*)0x7fff001fef45 = t545;
    *(uint8_t*)0x7fff001fef44 = t546;
    *(uint8_t*)0x7fff001fef43 = t547;
    *(uint8_t*)0x7fff001fef42 = t548;
    *(uint8_t*)0x7fff001fef41 = t549;
    *(uint64_t*)0x7fff001fef40 = v7941;

    // 0x14130a252: mov qword ptr [rdi + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8030;

    // 0x14130a260: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t550;
    *(uint8_t*)0x7fff001fef66 = t551;
    *(uint8_t*)0x7fff001fef65 = t552;
    *(uint8_t*)0x7fff001fef64 = t553;
    *(uint8_t*)0x7fff001fef63 = t554;
    *(uint8_t*)0x7fff001fef62 = t555;
    *(uint8_t*)0x7fff001fef61 = t556;
    *(uint64_t*)0x7fff001fef60 = v8049;

    // 0x14130a291: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc3;
    *(uint8_t*)0x7fff001fee0e = 0x8b;
    *(uint8_t*)0x7fff001fee0d = 0x6f;
    *(uint8_t*)0x7fff001fee0c = 0xd0;
    *(uint8_t*)0x7fff001fee0b = 0x8e;
    *(uint8_t*)0x7fff001fee0a = 0xd3;
    *(uint8_t*)0x7fff001fee09 = 0xdf;
    *(uint64_t*)0x7fff001fee08 = v8094;

    // 0x14130a2b3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t557;
    *(uint8_t*)0x7fff001fee16 = t558;
    *(uint8_t*)0x7fff001fee15 = t559;
    *(uint8_t*)0x7fff001fee14 = t560;
    *(uint8_t*)0x7fff001fee13 = t561;
    *(uint8_t*)0x7fff001fee12 = t562;
    *(uint8_t*)0x7fff001fee11 = t563;
    *(uint64_t*)0x7fff001fee10 = v8133;

    // 0x14130a303: mov qword ptr [rdi + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8214;

    // 0x14130a3cf: mov qword ptr [r8 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v8421;

    // 0x14130a408: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v8508;

    // 0x14130a454: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t578;
    *(uint8_t*)0x7fff001fefde = t579;
    *(uint8_t*)0x7fff001fefdd = t580;
    *(uint8_t*)0x7fff001fefdc = t581;
    *(uint8_t*)0x7fff001fefdb = t582;
    *(uint8_t*)0x7fff001fefda = t583;
    *(uint8_t*)0x7fff001fefd9 = t584;
    *(uint64_t*)0x7fff001fefd8 = v8605;

    // 0x14130a47a: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x41;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v8648;

    // 0x14043dbad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x14043dbb2;

    // 0x14043dbba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14043dbbe;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t585;
    *(uint8_t*)0xeb4b40642f325fd7 = t585;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t586;
    *(uint8_t*)0xeb4b40642f325fd7 = t586;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t587;
    *(uint8_t*)0xeb4b40642f325fd7 = t587;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t588;
    *(uint8_t*)0xeb4b40642f325fd7 = t588;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t589;
    *(uint8_t*)0xeb4b40642f325fd7 = t589;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t590;
    *(uint8_t*)0xeb4b40642f325fd7 = t590;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t591;
    *(uint8_t*)0xeb4b40642f325fd7 = t591;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t592;
    *(uint8_t*)0xeb4b40642f325fd7 = t592;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t593;
    *(uint8_t*)0xeb4b40642f325fd7 = t593;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t594;
    *(uint8_t*)0xeb4b40642f325fd7 = t594;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t595;
    *(uint8_t*)0xeb4b40642f325fd7 = t595;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t596;
    *(uint8_t*)0xeb4b40642f325fd7 = t596;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t597;
    *(uint8_t*)0xeb4b40642f325fd7 = t597;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t598;
    *(uint8_t*)0xeb4b40642f325fd7 = t598;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t599;
    *(uint8_t*)0xeb4b40642f325fd7 = t599;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t600;
    *(uint8_t*)0xeb4b40642f325fd7 = t600;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t601;
    *(uint8_t*)0xeb4b40642f325fd7 = t601;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t602;
    *(uint8_t*)0xeb4b40642f325fd7 = t602;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t603;
    *(uint8_t*)0xeb4b40642f325fd7 = t603;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t604;
    *(uint8_t*)0xeb4b40642f325fd7 = t604;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t605;
    *(uint8_t*)0xeb4b40642f325fd7 = t605;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t606;
    *(uint8_t*)0xeb4b40642f325fd7 = t606;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t607;
    *(uint8_t*)0xeb4b40642f325fd7 = t607;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t608;
    *(uint8_t*)0xeb4b40642f325fd7 = t608;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t609;
    *(uint8_t*)0xeb4b40642f325fd7 = t609;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t610;
    *(uint8_t*)0xeb4b40642f325fd7 = t610;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t611;
    *(uint8_t*)0xeb4b40642f325fd7 = t611;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t612;
    *(uint8_t*)0xeb4b40642f325fd7 = t612;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t613;
    *(uint8_t*)0xeb4b40642f325fd7 = t613;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t614;
    *(uint8_t*)0xeb4b40642f325fd7 = t614;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t615;
    *(uint8_t*)0xeb4b40642f325fd7 = t615;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t616;
    *(uint8_t*)0xeb4b40642f325fd7 = t616;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t617;
    *(uint8_t*)0xeb4b40642f325fd7 = t617;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t618;
    *(uint8_t*)0xeb4b40642f325fd7 = t618;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t619;
    *(uint8_t*)0xeb4b40642f325fd7 = t619;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t620;
    *(uint8_t*)0xeb4b40642f325fd7 = t620;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t621;
    *(uint8_t*)0xeb4b40642f325fd7 = t621;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t622;
    *(uint8_t*)0xeb4b40642f325fd7 = t622;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t623;
    *(uint8_t*)0xeb4b40642f325fd7 = t623;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t624;
    *(uint8_t*)0xeb4b40642f325fd7 = t624;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t625;
    *(uint8_t*)0xeb4b40642f325fd7 = t625;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t626;
    *(uint8_t*)0xeb4b40642f325fd7 = t626;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t627;
    *(uint8_t*)0xeb4b40642f325fd7 = t627;
```
