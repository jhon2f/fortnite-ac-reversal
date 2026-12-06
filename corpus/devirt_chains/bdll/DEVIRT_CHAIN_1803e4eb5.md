# Devirtualized pseudocode — chain bdll_1803e4eb5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e4eb5` |
| seed | `0x1764b5613bf7dd5` |
| insns_emulated | `3992` |
| expected_insns | `1260` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42d739e94c26ffc1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1243 |
| raw mem_writes | 6577 |
| stmts after lifting | 2706 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 779 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x147b018df2d3b29c
   rcx = 0x3f9383a5dca96691
   rdx = 0x4
   r12 = 0x0
   r13 = 0x321f26008c9f9817
   rsp = 0x7fff001fef48
   rip = 0x42d739e94c26ffc3
```

## CSE common sub-expressions

```
    t1 = (v2957 * v2792)
    t2 = (v2981 ^ v2979)
    t3 = (v2985 * v2979)
    t4 = (v2996 >> 0x3c)
    t5 = (v3005 >> 0x20)
    t6 = (v3007 >> (zext<64>(extract<7:0>(v2998)) & 0x3f))
    t7 = (v3014 ^ v2992)
    t8 = (v3029 * v2979)
    t9 = (v3042 ^ v3040)
   t10 = (v3044 * v3040)
   t11 = (v3055 >> 0x3c)
   t12 = (v3064 >> 0x20)
   t13 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
   t14 = (v3073 ^ v3051)
   t15 = (v3080 * v3040)
   t16 = (v3036 ^ v3087)
   t17 = (v3100 ^ v3091)
   t18 = (v3111 ^ v3109)
   t19 = (v3124 * v3109)
   t20 = (v3135 >> 0x3c)
   t21 = (v3144 >> 0x20)
   t22 = (v3146 >> (zext<64>(extract<7:0>(v3137)) & 0x3f))
   t23 = (v3153 ^ v3131)
   t24 = (v3160 * v3109)
   t25 = (v3167 ^ v3098)
   t26 = (v3189 ^ v3182)
   t27 = (v3191 | v3102)
   t28 = concat(0x0, ((v3210 == 1) ? 0x1 : 0x0))
   t29 = (v3216 ^ v3214)
   t30 = (v3218 * v3214)
   t31 = (v3229 >> 0x3c)
   t32 = (v3238 >> 0x20)
   t33 = (v3240 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t34 = (v3247 ^ v3225)
   t35 = (v3254 * v3214)
   t36 = (v3261 ^ v3098)
   t37 = concat(0x0, ((v3280 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3299)
   t39 = (v3318 * v3300)
   t40 = (v3320 + v2234)
   t41 = (v3447 ^ v3421)
   t42 = (v3482 * v2792)
   t43 = zext<?>(v3488)
   t44 = zext<?>(v3491)
   t45 = (v3519 >> 0x19)
   t46 = concat(0x0, (((~(v3559) & ~(v3563)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3567)
   t48 = (v3570 << 0x19)
   t49 = (v3492 | v3580)
   t50 = zext<?>(v3594)
   t51 = (v3611 >> 0x32)
   t52 = zext<?>(v3631)
   t53 = concat(0x0, (((~(v3649) & ~(v3653)) == 1) ? 0x1 : 0x0))
   t54 = concat(0x0, ((v3669 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v3673)
   t56 = zext<?>(v3681)
   t57 = zext<?>(v3689)
   t58 = (v3690 << 0x32)
   t59 = (v3587 & v3705)
   t60 = (v3707 | v3698)
   t61 = -(v3714)
   t62 = (v4061 - v3714)
   t63 = (v4063 - v4057)
   t64 = (v4057 + v3714)
   t65 = zext<?>(v4288)
   t66 = zext<?>(v4291)
   t67 = concat(0x0, (((~(v4339) & ~(v4343)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4349)
   t69 = zext<?>(v4368)
   t70 = (v4358 << 0x19)
   t71 = (v4292 | v4376)
   t72 = zext<?>(v4399)
   t73 = concat(0x0, (((~(v4417) & ~(v4421)) == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, ((v4437 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4441)
   t76 = zext<?>(v4449)
   t77 = zext<?>(v4457)
   t78 = (v4383 & v4466)
   t79 = (v4458 << 0x32)
   t80 = (v4468 | v4475)
   t81 = zext<?>(v4554)
   t82 = (v4582 - v4482)
   t83 = (v4618 - v4482)
   t84 = (v4620 - v4603)
   t85 = zext<?>(v4655)
   t86 = zext<?>(v4663)
   t87 = zext<?>(v4671)
   t88 = zext<?>(v4701)
   t89 = zext<?>(v4711)
   t90 = zext<?>(v4772)
   t91 = zext<?>(v4796)
   t92 = zext<?>(v4804)
   t93 = zext<?>(v4812)
   t94 = zext<?>(v4842)
   t95 = concat(extract<63:8>(v4712), 0x0)
   t96 = concat(extract<63:8>(v4773), 0x0)
   t97 = concat(extract<63:8>(v4797), 0x1)
   t98 = concat(extract<63:8>(v4843), extract<7:0>(v4842))
   t99 = zext<?>(v4980)
  t100 = zext<?>(v4983)
  t101 = zext<?>(v4991)
  t102 = zext<?>(v4999)
  t103 = zext<?>(v5009)
  t104 = zext<?>(v5024)
  t105 = (v5071 * v3300)
  t106 = (v5106 - v5079)
  t107 = (v5079 + v5051)
  t108 = zext<?>(v5171)
  t109 = zext<?>(v5174)
  t110 = (v5182 >> 0x16)
  t111 = concat(0x0, ((v5202 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5210)
  t113 = (v5219 << 0x16)
  t114 = (v5175 | v5221)
  t115 = (v5235 >> 0x2c)
  t116 = concat(0x0, ((v5256 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5260)
  t118 = zext<?>(v5268)
  t119 = (v5277 & v5228)
  t120 = (v5269 << 0x2c)
  t121 = (v5279 - v5083)
  t122 = (v5293 + v5286)
  t123 = (v5309 + v5083)
  t124 = (v5381 - v5313)
  t125 = (v6007 + v6003)
  t126 = (v6044 * v6069)
  t127 = (v6061 - v6071)
  t128 = (v6083 + v6075)
  t129 = (v6093 + v6071)
  t130 = (v6103 - v6071)
  t131 = (v6095 + v6115)
  t132 = (v6105 - v6115)
  t133 = (v6148 - v6150)
  t134 = (v6160 + v6150)
  t135 = (v6185 ^ v6183)
  t136 = (v6187 * v6183)
  t137 = (v6198 >> 0x3c)
  t138 = (v6207 >> 0x20)
  t139 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t140 = (v6216 ^ v6194)
  t141 = (v6223 * v6183)
  t142 = (v6230 ^ v3098)
  t143 = (v6258 ^ v6254)
  t144 = (v6260 * v6254)
  t145 = (v6271 >> 0x3c)
  t146 = (v6280 >> 0x20)
  t147 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
  t148 = (v6289 ^ v6267)
  t149 = (v6305 ^ v6303)
  t150 = (v6307 * v6303)
  t151 = (v6318 >> 0x3c)
  t152 = (v6327 >> 0x20)
  t153 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
  t154 = (v6296 * v6254)
  t155 = (v6336 ^ v6314)
  t156 = (v6347 * v6303)
  t157 = (v6343 ^ v6354)
  t158 = (v6367 ^ v6365)
  t159 = (v6369 * v6365)
  t160 = (v6380 >> 0x3c)
  t161 = (v6389 >> 0x20)
  t162 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
  t163 = (v6405 ^ v6358)
  t164 = (v6398 ^ v6376)
  t165 = (v6414 * v6365)
  t166 = (v6421 ^ v6354)
  t167 = (v6432 ^ v6425)
  t168 = (v6462 + v6241)
  t169 = (v6464 * v6069)
  t170 = (v6434 | v6407)
  t171 = (v6492 + v6490)
  t172 = concat(0x0, ((v6488 == 1) ? 0x1 : 0x0))
  t173 = (v6500 ^ v6498)
  t174 = (v6502 * v6498)
  t175 = (v6513 >> 0x3c)
  t176 = (v6522 >> 0x20)
  t177 = (v6524 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
  t178 = (v6531 ^ v6509)
  t179 = (v6566 * v6498)
  t180 = (v6573 ^ v6354)
  t181 = concat(0x0, ((v6592 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6600)
  t183 = (v6623 ^ v6621)
  t184 = (v6625 * v6621)
  t185 = (v6636 >> 0x3c)
  t186 = (v6645 >> 0x20)
  t187 = (v6647 >> (zext<64>(extract<7:0>(v6638)) & 0x3f))
  t188 = (v6654 ^ v6632)
  t189 = (v6661 * v6621)
  t190 = (v6668 ^ v6354)
  t191 = (v6690 - v6472)
  t192 = (v6700 + v6692)
  t193 = (v6702 * v6608)
  t194 = (v6710 + v6472)
  t195 = (v6835 - v6714)
  t196 = (v7142 - v6714)
  t197 = (v7144 - v6862)
  t198 = (v7173 + v7152)
  t199 = (v6714 + v7446)
  t200 = (v7448 + v7450)
  t201 = (v7450 + v6714)
  t202 = (v7504 - v7496)
  t203 = (v7605 - v6714)
  t204 = (v7607 - v6862)
  t205 = (v7697 + v7689)
  t206 = (v7732 - v7739)
  t207 = (v7749 + v7741)
  t208 = (v7739 + v7768)
  t209 = -(v7772)
  t210 = -(v8047)
  t211 = zext<?>(v8122)
  t212 = zext<?>(v8136)
  t213 = zext<?>(v8145)
  t214 = (v8154 * v8146)
  t215 = (v8160 * v8146)
  t216 = (v8177 + v8162)
  t217 = (v8193 | v8195)
  t218 = (v8185 * v8197)
  t219 = (v8156 + v8204)
  t220 = (v8162 - v8204)
  t221 = (v8224 + v8216)
  t222 = (v8216 + v3369)
  t223 = (v8208 + v8244)
  t224 = (v8226 - v8244)
  t225 = (v8236 - v8244)
  t226 = (v8304 * v8306)
  t227 = (v8312 * v8308)
  t228 = (v8318 * v8308)
  t229 = (v8314 + v8306)
  t230 = (v8332 - v8306)
  t231 = (v8359 + v8334)
  t232 = (v8324 + v8369)
  t233 = (v8352 + v8334)
  t234 = (v8429 - v8369)
  t235 = (v8452 - v8369)
  t236 = (v8320 - v8369)
  t237 = (v8563 * v8561)
  t238 = (v8565 + v8569)
  t239 = (v8571 * v8197)
  t240 = (v8569 - v8579)
  t241 = (v8593 - v8591)
  t242 = (v8591 + v8629)
  t243 = -(v8633)
  t244 = (v8579 + v8561)
  t245 = (v8686 + v8678)
  t246 = (v8688 + v8674)
  t247 = -(v8764)
  t248 = (v8817 * v8825)
  t249 = (v8833 - v8831)
  t250 = (v8835 * v8843)
  t251 = (v8831 + v8845)
  t252 = (v8845 + v8827)
  t253 = -(v8857)
  t254 = (v8849 + v8891)
  t255 = (v8865 - v8891)
  t256 = (v8917 * v8825)
  t257 = (v8923 + v8919)
  t258 = (v8925 * v8843)
  t259 = (v8919 - v8933)
  t260 = (v8945 + v8937)
  t261 = (v8937 - v8955)
  t262 = (v8967 + v8959)
  t263 = (v8991 + v8983)
  t264 = (v9060 + v6234)
  t265 = (v9062 * v8825)
  t266 = (v9074 - v9070)
  t267 = (v9084 + v9076)
  t268 = (v9086 * v8843)
  t269 = (v9094 + v9070)
  t270 = (v9106 - v9098)
  t271 = (v9116 + v9108)
  t272 = (v9130 - v9098)
  t273 = (v9148 + v9140)
  t274 = (v9098 + v3282)
  t275 = (v9174 + v9166)
  t276 = (v9217 + v9209)
  t277 = (v8933 + v3324)
  t278 = (v9231 + v8955)
  t279 = (v9271 + v9263)
  t280 = (v9273 + v7711)
  t281 = (v9505 * v9503)
  t282 = (v9511 >> 0x20)
  t283 = (v9520 >> 0x3c)
  t284 = (v9513 >> (zext<64>(extract<7:0>(v9522)) & 0x3f))
  t285 = (v9507 ^ v9529)
  t286 = (v9569 * v9503)
  t287 = (v9576 ^ v9343)
  t288 = (v9631 * v9580)
  t289 = (v9648 ^ v9633)
  t290 = zext<?>(v9659)
  t291 = (v9669 * v9580)
  t292 = (v9675 ^ v9671)
  t293 = (((v9703 | v9707) == 1) ? v9621 : v9693)
  t294 = (((~(v9724) & ~(v9728)) == 1) ? v9677 : v9720)
  t295 = (v9732 * v9580)
  t296 = (v9738 ^ v9343)
  t297 = (v9751 ^ v9734)
  t298 = (v9765 * v9580)
  t299 = (v9771 - v9767)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2050)
  t308 = extract<55:48>(v2050)
  t309 = extract<47:40>(v2050)
  t310 = extract<39:32>(v2050)
  t311 = extract<31:24>(v2050)
  t312 = extract<23:16>(v2050)
  t313 = extract<15:8>(v2050)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2048)
  t322 = extract<55:48>(v2048)
  t323 = extract<47:40>(v2048)
  t324 = extract<39:32>(v2048)
  t325 = extract<31:24>(v2048)
  t326 = extract<23:16>(v2048)
  t327 = extract<15:8>(v2048)
  t328 = extract<63:56>(v2049)
  t329 = extract<55:48>(v2049)
  t330 = extract<47:40>(v2049)
  t331 = extract<39:32>(v2049)
  t332 = extract<31:24>(v2049)
  t333 = extract<23:16>(v2049)
  t334 = extract<15:8>(v2049)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2054)
  t343 = extract<55:48>(v2054)
  t344 = extract<47:40>(v2054)
  t345 = extract<39:32>(v2054)
  t346 = extract<31:24>(v2054)
  t347 = extract<23:16>(v2054)
  t348 = extract<15:8>(v2054)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2247)
  t357 = extract<55:48>(v2247)
  t358 = extract<47:40>(v2247)
  t359 = extract<39:32>(v2247)
  t360 = extract<31:24>(v2247)
  t361 = extract<23:16>(v2247)
  t362 = extract<15:8>(v2247)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2053)
  t371 = extract<55:48>(v2053)
  t372 = extract<47:40>(v2053)
  t373 = extract<39:32>(v2053)
  t374 = extract<31:24>(v2053)
  t375 = extract<23:16>(v2053)
  t376 = extract<15:8>(v2053)
  t377 = extract<63:56>(v2057)
  t378 = extract<55:48>(v2057)
  t379 = extract<47:40>(v2057)
  t380 = extract<39:32>(v2057)
  t381 = extract<31:24>(v2057)
  t382 = extract<23:16>(v2057)
  t383 = extract<15:8>(v2057)
  t384 = extract<63:56>(v2792)
  t385 = extract<55:48>(v2792)
  t386 = extract<47:40>(v2792)
  t387 = extract<39:32>(v2792)
  t388 = extract<31:24>(v2792)
  t389 = extract<23:16>(v2792)
  t390 = extract<15:8>(v2792)
  t391 = extract<63:56>(v2983)
  t392 = extract<55:48>(v2983)
  t393 = extract<47:40>(v2983)
  t394 = extract<39:32>(v2983)
  t395 = extract<31:24>(v2983)
  t396 = extract<23:16>(v2983)
  t397 = extract<15:8>(v2983)
  t398 = extract<63:56>(v3098)
  t399 = extract<55:48>(v3098)
  t400 = extract<47:40>(v3098)
  t401 = extract<39:32>(v3098)
  t402 = extract<31:24>(v3098)
  t403 = extract<23:16>(v3098)
  t404 = extract<15:8>(v3098)
  t405 = (v3265 - v3272)
  t406 = (extract<31:0>(v3297) & extract<31:0>(v3212))
  t407 = extract<63:56>(v3300)
  t408 = extract<55:48>(v3300)
  t409 = extract<47:40>(v3300)
  t410 = extract<39:32>(v3300)
  t411 = extract<31:24>(v3299)
  t412 = extract<23:16>(v3299)
  t413 = extract<15:8>(v3299)
  t414 = extract<63:56>(v3324)
  t415 = extract<55:48>(v3324)
  t416 = extract<47:40>(v3324)
  t417 = extract<39:32>(v3324)
  t418 = extract<31:24>(v3324)
  t419 = extract<23:16>(v3324)
  t420 = extract<15:8>(v3324)
  t421 = extract<63:56>(v3343)
  t422 = extract<55:48>(v3343)
  t423 = extract<47:40>(v3343)
  t424 = extract<39:32>(v3343)
  t425 = extract<31:24>(v3343)
  t426 = extract<23:16>(v3343)
  t427 = extract<15:8>(v3343)
  t428 = extract<63:56>(v3356)
  t429 = extract<55:48>(v3356)
  t430 = extract<47:40>(v3356)
  t431 = extract<39:32>(v3356)
  t432 = extract<31:24>(v3356)
  t433 = extract<23:16>(v3356)
  t434 = extract<15:8>(v3356)
  t435 = extract<63:56>(v3369)
  t436 = extract<55:48>(v3369)
  t437 = extract<47:40>(v3369)
  t438 = extract<39:32>(v3369)
  t439 = extract<31:24>(v3369)
  t440 = extract<23:16>(v3369)
  t441 = extract<15:8>(v3369)
  t442 = extract<63:56>(v3382)
  t443 = extract<55:48>(v3382)
  t444 = extract<47:40>(v3382)
  t445 = extract<39:32>(v3382)
  t446 = extract<31:24>(v3382)
  t447 = extract<23:16>(v3382)
  t448 = extract<15:8>(v3382)
  t449 = extract<63:56>(v3395)
  t450 = extract<55:48>(v3395)
  t451 = extract<47:40>(v3395)
  t452 = extract<39:32>(v3395)
  t453 = extract<31:24>(v3395)
  t454 = extract<23:16>(v3395)
  t455 = extract<15:8>(v3395)
  t456 = extract<63:56>(v3408)
  t457 = extract<55:48>(v3408)
  t458 = extract<47:40>(v3408)
  t459 = extract<39:32>(v3408)
  t460 = extract<31:24>(v3408)
  t461 = extract<23:16>(v3408)
  t462 = extract<15:8>(v3408)
  t463 = extract<63:56>(v3453)
  t464 = extract<55:48>(v3453)
  t465 = extract<47:40>(v3453)
  t466 = extract<39:32>(v3453)
  t467 = extract<31:24>(v3453)
  t468 = extract<23:16>(v3453)
  t469 = extract<15:8>(v3453)
  t470 = extract<31:0>(v3484)
  t471 = (v3488 & 0x1ffffff)
  t472 = extract<63:56>(v3484)
  t473 = extract<55:48>(v3484)
  t474 = extract<47:40>(v3484)
  t475 = extract<39:32>(v3484)
  t476 = extract<31:24>(v3484)
  t477 = extract<23:16>(v3484)
  t478 = extract<15:8>(v3484)
  t479 = extract<63:56>(v3532)
  t480 = extract<55:48>(v3532)
  t481 = extract<47:40>(v3532)
  t482 = extract<39:32>(v3532)
  t483 = extract<31:24>(v3532)
  t484 = extract<23:16>(v3532)
  t485 = extract<15:8>(v3532)
  t486 = -(v3491)
  t487 = extract<31:0>((v3565 + v3532))
  t488 = (v3567 & 0x1ffffff)
  t489 = extract<63:56>(v3613)
  t490 = extract<55:48>(v3613)
  t491 = extract<47:40>(v3613)
  t492 = extract<39:32>(v3613)
  t493 = extract<31:24>(v3613)
  t494 = extract<23:16>(v3613)
  t495 = extract<15:8>(v3613)
  t496 = extract<31:0>(v3613)
  t497 = -(v3594)
  t498 = (extract<31:0>(v3671) & extract<31:0>(v3565))
  t499 = (v3673 | extract<31:0>(v3655))
  t500 = (v3681 + v3631)
  t501 = extract<31:0>(v4286)
  t502 = (v4288 & 0x1ffffff)
  t503 = -(v4291)
  t504 = (extract<31:0>(v4347) + extract<31:0>(v4345))
  t505 = (0x1ffffff & v4349)
  t506 = -(v4368)
  t507 = (v4349 & 0x1ffffff)
  t508 = (extract<31:0>(v4439) & extract<31:0>(v4345))
  t509 = (v4441 | extract<31:0>(v4423))
  t510 = (v4449 + v4399)
  t511 = (extract<31:0>(v3369) * 0xddf8e899)
  t512 = extract<63:56>(v4482)
  t513 = extract<55:48>(v4482)
  t514 = extract<47:40>(v4482)
  t515 = extract<39:32>(v4482)
  t516 = extract<31:24>(v4482)
  t517 = extract<23:16>(v4482)
  t518 = extract<15:8>(v4482)
  t519 = extract<63:56>(v4603)
  t520 = extract<55:48>(v4603)
  t521 = extract<47:40>(v4603)
  t522 = extract<39:32>(v4603)
  t523 = extract<31:24>(v4603)
  t524 = extract<23:16>(v4603)
  t525 = extract<15:8>(v4603)
  t526 = (v4554 & 0x3fff)
  t527 = extract<63:56>(v4555)
  t528 = extract<55:48>(v4555)
  t529 = extract<47:40>(v4555)
  t530 = extract<39:32>(v4555)
  t531 = extract<31:24>(v4554)
  t532 = extract<23:16>(v4554)
  t533 = extract<15:8>(v4554)
  t534 = (v4554 >> 0xe)
  t535 = (v4701 & 0x3fff)
  t536 = (0x3fff & v4701)
  t537 = (v4701 << 0xe)
  t538 = (v4804 | v4671)
  t539 = (v4554 >> 0x1c)
  t540 = extract<7:0>(v4842)
  t541 = zext<?>(v4979)
  t542 = (v4980 << 0x1c)
  t543 = (v4812 & 0xfffffff)
  t544 = (v4991 | v4983)
  t545 = -(v4999)
  t546 = (v5009 + v4999)
  t547 = extract<31:24>(v5024)
  t548 = extract<23:16>(v5024)
  t549 = extract<15:8>(v5024)
  t550 = extract<7:0>(v5024)
  t551 = extract<63:56>(v5116)
  t552 = extract<55:48>(v5116)
  t553 = extract<47:40>(v5116)
  t554 = extract<39:32>(v5116)
  t555 = extract<31:24>(v5116)
  t556 = extract<23:16>(v5116)
  t557 = extract<15:8>(v5116)
  t558 = extract<63:56>(v5135)
  t559 = extract<55:48>(v5135)
  t560 = extract<47:40>(v5135)
  t561 = extract<39:32>(v5135)
  t562 = extract<31:24>(v5135)
  t563 = extract<23:16>(v5135)
  t564 = extract<15:8>(v5135)
  t565 = extract<31:0>((0x8 + v5169))
  t566 = (v5171 & 0x3fffff)
  t567 = (v5174 - 0x8)
  t568 = (extract<31:0>(v5186) + extract<31:0>(v5208))
  t569 = (v5210 & 0x3fffff)
  t570 = (extract<31:0>(v5258) & extract<31:0>(v5208))
  t571 = (v5260 + extract<31:0>(v5237))
  t572 = extract<63:56>(v6119)
  t573 = extract<55:48>(v6119)
  t574 = extract<47:40>(v6119)
  t575 = extract<39:32>(v6119)
  t576 = extract<31:24>(v6119)
  t577 = extract<23:16>(v6119)
  t578 = extract<15:8>(v6119)
  t579 = extract<63:56>(v6164)
  t580 = extract<55:48>(v6164)
  t581 = extract<47:40>(v6164)
  t582 = extract<39:32>(v6164)
  t583 = extract<31:24>(v6164)
  t584 = extract<23:16>(v6164)
  t585 = extract<15:8>(v6164)
  t586 = extract<63:56>(v6234)
  t587 = extract<55:48>(v6234)
  t588 = extract<47:40>(v6234)
  t589 = extract<39:32>(v6234)
  t590 = extract<31:24>(v6234)
  t591 = extract<23:16>(v6234)
  t592 = extract<15:8>(v6234)
  t593 = (v6577 - v6584)
  t594 = (extract<31:0>(v6598) & extract<31:0>(v6496))
  t595 = extract<63:56>(v6601)
  t596 = extract<55:48>(v6601)
  t597 = extract<47:40>(v6601)
  t598 = extract<39:32>(v6601)
  t599 = extract<31:24>(v6600)
  t600 = extract<23:16>(v6600)
  t601 = extract<15:8>(v6600)
  t602 = extract<63:56>(v6672)
  t603 = extract<55:48>(v6672)
  t604 = extract<47:40>(v6672)
  t605 = extract<39:32>(v6672)
  t606 = extract<31:24>(v6672)
  t607 = extract<23:16>(v6672)
  t608 = extract<15:8>(v6672)
  t609 = extract<63:56>(v6862)
  t610 = extract<55:48>(v6862)
  t611 = extract<47:40>(v6862)
  t612 = extract<39:32>(v6862)
  t613 = extract<31:24>(v6862)
  t614 = extract<23:16>(v6862)
  t615 = extract<15:8>(v6862)
  t616 = extract<63:56>(v7711)
  t617 = extract<55:48>(v7711)
  t618 = extract<47:40>(v7711)
  t619 = extract<39:32>(v7711)
  t620 = extract<31:24>(v7711)
  t621 = extract<23:16>(v7711)
  t622 = extract<15:8>(v7711)
  t623 = extract<63:56>(v7860)
  t624 = extract<55:48>(v7860)
  t625 = extract<47:40>(v7860)
  t626 = extract<39:32>(v7860)
  t627 = extract<31:24>(v7860)
  t628 = extract<23:16>(v7860)
  t629 = extract<15:8>(v7860)
  t630 = extract<63:56>(v8069)
  t631 = extract<55:48>(v8069)
  t632 = extract<47:40>(v8069)
  t633 = extract<39:32>(v8069)
  t634 = extract<31:24>(v8069)
  t635 = extract<23:16>(v8069)
  t636 = extract<15:8>(v8069)
  t637 = (0x2f42add1 * v4554)
  t638 = (0x12bacaa7 + v8122)
  t639 = (v8136 + 0x9cbd9866)
  t640 = extract<63:56>(v8296)
  t641 = extract<55:48>(v8296)
  t642 = extract<47:40>(v8296)
  t643 = extract<39:32>(v8296)
  t644 = extract<31:24>(v8296)
  t645 = extract<23:16>(v8296)
  t646 = extract<15:8>(v8296)
  t647 = extract<63:56>(v8542)
  t648 = extract<55:48>(v8542)
  t649 = extract<47:40>(v8542)
  t650 = extract<39:32>(v8542)
  t651 = extract<31:24>(v8542)
  t652 = extract<23:16>(v8542)
  t653 = extract<15:8>(v8542)
  t654 = extract<63:56>(v8705)
  t655 = extract<55:48>(v8705)
  t656 = extract<47:40>(v8705)
  t657 = extract<39:32>(v8705)
  t658 = extract<31:24>(v8705)
  t659 = extract<23:16>(v8705)
  t660 = extract<15:8>(v8705)
  t661 = extract<63:56>(v8792)
  t662 = extract<55:48>(v8792)
  t663 = extract<47:40>(v8792)
  t664 = extract<39:32>(v8792)
  t665 = extract<31:24>(v8792)
  t666 = extract<23:16>(v8792)
  t667 = extract<15:8>(v8792)
  t668 = extract<63:56>(v9041)
  t669 = extract<55:48>(v9041)
  t670 = extract<47:40>(v9041)
  t671 = extract<39:32>(v9041)
  t672 = extract<31:24>(v9041)
  t673 = extract<23:16>(v9041)
  t674 = extract<15:8>(v9041)
  t675 = extract<63:56>(v9188)
  t676 = extract<55:48>(v9188)
  t677 = extract<47:40>(v9188)
  t678 = extract<39:32>(v9188)
  t679 = extract<31:24>(v9188)
  t680 = extract<23:16>(v9188)
  t681 = extract<15:8>(v9188)
  t682 = extract<63:56>(v9337)
  t683 = extract<55:48>(v9337)
  t684 = extract<47:40>(v9337)
  t685 = extract<39:32>(v9337)
  t686 = extract<31:24>(v9337)
  t687 = extract<23:16>(v9337)
  t688 = extract<15:8>(v9337)
  t689 = extract<63:56>(v9341)
  t690 = extract<55:48>(v9341)
  t691 = extract<47:40>(v9341)
  t692 = extract<39:32>(v9341)
  t693 = extract<31:24>(v9341)
  t694 = extract<23:16>(v9341)
  t695 = extract<15:8>(v9341)
  t696 = extract<63:56>(v9361)
  t697 = extract<55:48>(v9361)
  t698 = extract<47:40>(v9361)
  t699 = extract<39:32>(v9361)
  t700 = extract<31:24>(v9361)
  t701 = extract<23:16>(v9361)
  t702 = extract<15:8>(v9361)
  t703 = extract<63:56>(v9357)
  t704 = extract<55:48>(v9357)
  t705 = extract<47:40>(v9357)
  t706 = extract<39:32>(v9357)
  t707 = extract<31:24>(v9357)
  t708 = extract<23:16>(v9357)
  t709 = extract<15:8>(v9357)
  t710 = extract<63:56>(v9315)
  t711 = extract<55:48>(v9315)
  t712 = extract<47:40>(v9315)
  t713 = extract<39:32>(v9315)
  t714 = extract<31:24>(v9315)
  t715 = extract<23:16>(v9315)
  t716 = extract<15:8>(v9315)
  t717 = extract<63:56>(v9371)
  t718 = extract<55:48>(v9371)
  t719 = extract<47:40>(v9371)
  t720 = extract<39:32>(v9371)
  t721 = extract<31:24>(v9371)
  t722 = extract<23:16>(v9371)
  t723 = extract<15:8>(v9371)
  t724 = extract<63:56>(v9349)
  t725 = extract<55:48>(v9349)
  t726 = extract<47:40>(v9349)
  t727 = extract<39:32>(v9349)
  t728 = extract<31:24>(v9349)
  t729 = extract<23:16>(v9349)
  t730 = extract<15:8>(v9349)
  t731 = extract<63:56>(v9499)
  t732 = extract<55:48>(v9499)
  t733 = extract<47:40>(v9499)
  t734 = extract<39:32>(v9499)
  t735 = extract<31:24>(v9499)
  t736 = extract<23:16>(v9499)
  t737 = extract<15:8>(v9499)
  t738 = extract<63:56>(v9544)
  t739 = extract<55:48>(v9544)
  t740 = extract<47:40>(v9544)
  t741 = extract<39:32>(v9544)
  t742 = extract<31:24>(v9544)
  t743 = extract<23:16>(v9544)
  t744 = extract<15:8>(v9544)
  t745 = extract<31:0>(v9650)
  t746 = -(v9621)
  t747 = extract<63:56>(v9621)
  t748 = extract<55:48>(v9621)
  t749 = extract<47:40>(v9621)
  t750 = extract<39:32>(v9621)
  t751 = extract<31:24>(v9621)
  t752 = extract<23:16>(v9621)
  t753 = extract<15:8>(v9621)
  t754 = -(v9686)
  t755 = extract<63:56>(v9343)
  t756 = extract<55:48>(v9343)
  t757 = extract<47:40>(v9343)
  t758 = extract<39:32>(v9343)
  t759 = extract<31:24>(v9343)
  t760 = extract<23:16>(v9343)
  t761 = extract<15:8>(v9343)
  t762 = extract<7:0>(v9767)
  t763 = (0x2 * extract<7:0>(v9767))
  t764 = (0x3 * extract<7:0>(v9767))
  t765 = (0x4 * extract<7:0>(v9767))
  t766 = (0x5 * extract<7:0>(v9767))
  t767 = (0x6 * extract<7:0>(v9767))
  t768 = (0x7 * extract<7:0>(v9767))
  t769 = (0x8 * extract<7:0>(v9767))
  t770 = (0x9 * extract<7:0>(v9767))
  t771 = (0xa * extract<7:0>(v9767))
  t772 = (0xb * extract<7:0>(v9767))
  t773 = (0xc * extract<7:0>(v9767))
  t774 = (0xd * extract<7:0>(v9767))
  t775 = (0xe * extract<7:0>(v9767))
  t776 = (0xf * extract<7:0>(v9767))
  t777 = (0x10 * extract<7:0>(v9767))
  t778 = (0x11 * extract<7:0>(v9767))
  t779 = (0x12 * extract<7:0>(v9767))
  t780 = (0x13 * extract<7:0>(v9767))
  t781 = (0x14 * extract<7:0>(v9767))
  t782 = (0x15 * extract<7:0>(v9767))
  t783 = (0x16 * extract<7:0>(v9767))
  t784 = (0x17 * extract<7:0>(v9767))
  t785 = (0x18 * extract<7:0>(v9767))
  t786 = (0x19 * extract<7:0>(v9767))
  t787 = (0x1a * extract<7:0>(v9767))
  t788 = (0x1b * extract<7:0>(v9767))
  t789 = (0x1c * extract<7:0>(v9767))
  t790 = (0x1d * extract<7:0>(v9767))
  t791 = (0x1e * extract<7:0>(v9767))
  t792 = (0x1f * extract<7:0>(v9767))
  t793 = (0x20 * extract<7:0>(v9767))
  t794 = (0x21 * extract<7:0>(v9767))
  t795 = (0x22 * extract<7:0>(v9767))
  t796 = (0x23 * extract<7:0>(v9767))
  t797 = (0x24 * extract<7:0>(v9767))
  t798 = (0x25 * extract<7:0>(v9767))
  t799 = (0x26 * extract<7:0>(v9767))
  t800 = (0x27 * extract<7:0>(v9767))
  t801 = (0x28 * extract<7:0>(v9767))
  t802 = (0x29 * extract<7:0>(v9767))
  t803 = (0x2a * extract<7:0>(v9767))
  t804 = (0x2b * extract<7:0>(v9767))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a3fac1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815deb68: mov rbp, rsp
    rbp = v2770;

    // 0x1815deb72: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x1815deb7a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1815deba1: mov r8, rdx
    r8 = v2822;

    // 0x1815deba8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1815debcd: imul rdx, r8
    rdx = v2858;

    // 0x1815dec20: imul rcx, r9
    rcx = t1;

    // 0x1815dec35: mov r8, rcx
    r8 = v2964;

    // 0x1815dec38: mov r10, rcx
    r10 = v2964;

    // 0x1815dec3b: xor r8, rdi
    r8 = t2;

    // 0x1815dec3e: imul r8, rdi
    r8 = t3;

    // 0x1815dec42: mov rcx, r8
    rcx = v2992;

    // 0x1815dec45: shr rcx, 0x3c
    rcx = t4;

    // 0x1815dec49: mov rdx, r8
    rdx = v2992;

    // 0x1815dec4c: shr rdx, 0x20
    rdx = t5;

    // 0x1815dec50: shr rdx, cl
    rdx = t6;

    // 0x1815dec53: add rax, rsi
    rax = v2947;

    // 0x1815dec56: xor rdx, r8
    rdx = t7;

    // 0x1815dec59: imul rdx, rdi
    rdx = t8;

    // 0x1815dec67: mov rdi, r10
    rdi = v2983;

    // 0x1815dec6a: xor rdi, rsi
    rdi = t9;

    // 0x1815dec6d: imul rdi, rsi
    rdi = t10;

    // 0x1815dec71: mov rcx, rdi
    rcx = v3051;

    // 0x1815dec74: shr rcx, 0x3c
    rcx = t11;

    // 0x1815dec78: mov r8, rdi
    r8 = v3051;

    // 0x1815dec7b: shr r8, 0x20
    r8 = t12;

    // 0x1815dec7f: shr r8, cl
    r8 = t13;

    // 0x1815dec82: xor r8, rdi
    r8 = t14;

    // 0x1815dec85: imul r8, rsi
    r8 = t15;

    // 0x1815dec89: xor rdx, r8
    rdx = t16;

    // 0x1815dec8c: mov r11, r8
    r11 = v3087;

    // 0x1815dec99: xor rsi, rdx
    rsi = t17;

    // 0x1815deca6: mov rdi, r10
    rdi = v2983;

    // 0x1815decad: xor rdi, rdx
    rdi = t18;

    // 0x1815decb0: imul rdi, rdx
    rdi = t19;

    // 0x1815decb4: mov rcx, rdi
    rcx = v3131;

    // 0x1815decb7: shr rcx, 0x3c
    rcx = t20;

    // 0x1815decbb: mov r8, rdi
    r8 = v3131;

    // 0x1815decbe: shr r8, 0x20
    r8 = t21;

    // 0x1815decc2: shr r8, cl
    r8 = t22;

    // 0x1815decc5: xor r8, rdi
    r8 = t23;

    // 0x1815decc8: imul r8, rdx
    r8 = t24;

    // 0x1815decd0: xor r8, r11
    r8 = t25;

    // 0x1815decdd: xor rcx, r8
    rcx = t26;

    // 0x1815dece2: or rcx, rsi
    rcx = t27;

    // 0x1815dece5: sete dl
    rdx = t28;

    // 0x1815decf2: mov rdi, r10
    rdi = v2983;

    // 0x1815decf5: xor rdi, rsi
    rdi = t29;

    // 0x1815decf8: imul rdi, rsi
    rdi = t30;

    // 0x1815decfc: mov rcx, rdi
    rcx = v3225;

    // 0x1815decff: shr rcx, 0x3c
    rcx = t31;

    // 0x1815ded03: mov r8, rdi
    r8 = v3225;

    // 0x1815ded06: shr r8, 0x20
    r8 = t32;

    // 0x1815ded0a: shr r8, cl
    r8 = t33;

    // 0x1815ded0d: xor r8, rdi
    r8 = t34;

    // 0x1815ded10: imul r8, rsi
    r8 = t35;

    // 0x1815ded14: xor r8, r11
    r8 = t36;

    // 0x1815ded24: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1815ded34: sete sil
    rsi = t37;

    // 0x1815ded38: and esi, edx
    rsi = t38;

    // 0x1815ded48: imul rcx, rsi
    rcx = t39;

    // 0x1815ded4c: add rcx, qword ptr [r12 + 0x50]
    rcx = t40;

    // 0x1815ded58: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815ded64: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815ded70: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815ded7c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815ded8b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1815ded97: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815dedb5: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1815dedc4: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1815dedda: xor rsi, rdx
    rsi = t41;

    // 0x1815dedf7: imul r8, r9
    r8 = t42;

    // 0x1815dedfb: lea r9d, [rax + r8]
    r9 = t43;

    // 0x1815dedff: and r9d, edi
    r9 = t44;

    // 0x1815dee02: mov r10, rax
    r10 = v3451;

    // 0x1815dee05: mov rsi, rax
    rsi = v3451;

    // 0x1815dee11: mov r11, r8
    r11 = v3484;

    // 0x1815dee18: shr r11, 0x19
    r11 = t45;

    // 0x1815dee25: seta al
    rax = t46;

    // 0x1815dee28: lea edx, [rax + r11]
    rdx = t47;

    // 0x1815dee2c: add r10d, edx
    r10 = t47;

    // 0x1815dee2f: mov ebx, r10d
    rbx = t47;

    // 0x1815dee32: shl r10, 0x19
    r10 = t48;

    // 0x1815dee36: or r9, r10
    r9 = t49;

    // 0x1815dee39: and ebx, edi
    rbx = t50;

    // 0x1815dee3b: mov r11, rsi
    r11 = v3501;

    // 0x1815dee42: mov rdi, r8
    rdi = v3484;

    // 0x1815dee45: shr rdi, 0x32
    rdi = t51;

    // 0x1815dee50: add r11d, edi
    r11 = t52;

    // 0x1815dee58: seta r14b
    r14 = t53;

    // 0x1815dee64: sete cl
    rcx = t54;

    // 0x1815dee67: and ecx, eax
    rcx = t55;

    // 0x1815dee69: or ecx, r14d
    rcx = t56;

    // 0x1815dee6c: add ecx, r11d
    rcx = t57;

    // 0x1815dee6f: shl rcx, 0x32
    rcx = t58;

    // 0x1815dee7d: and r9, rax
    r9 = t59;

    // 0x1815dee80: or r9, rcx
    r9 = t60;

    // 0x1815dee8d: mov rcx, r15
    rcx = v2794;

    // 0x1815dee9e: mov rax, rdx
    rax = v3743;

    // 0x1815deea1: mov r10, rdx
    r10 = v3743;

    // 0x1815deebb: mov rbx, rdx
    rbx = v3778;

    // 0x1815deee2: mov r14, rsi
    r14 = v3501;

    // 0x1815deee5: xor r14, rdx
    r14 = v3815;

    // 0x1815deeec: mov rcx, r14
    rcx = v3826;

    // 0x1815deef3: mov r8, r14
    r8 = v3826;

    // 0x1815def1b: mov rdx, rsi
    rdx = v3501;

    // 0x1815def1e: xor rdx, rax
    rdx = v3876;

    // 0x1815def25: mov rcx, rdx
    rcx = v3887;

    // 0x1815def2c: mov r14, rdx
    r14 = v3887;

    // 0x1815def5e: mov rdx, rsi
    rdx = v3501;

    // 0x1815def61: xor rdx, rax
    rdx = v3954;

    // 0x1815def68: mov rcx, rdx
    rcx = v3965;

    // 0x1815def6f: mov r14, rdx
    r14 = v3965;

    // 0x1815def97: mov r14, rsi
    r14 = v3501;

    // 0x1815def9a: mov rdx, rsi
    rdx = v3501;

    // 0x1815defa4: sub r14, r9
    r14 = t61;

    // 0x1815defa7: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x1815defab: imul r14, rax
    r14 = v4047;

    // 0x1815defaf: mov rsi, r10
    rsi = v3747;

    // 0x1815defb2: sub rsi, r9
    rsi = t62;

    // 0x1815defb5: sub rsi, r14
    rsi = t63;

    // 0x1815defb8: mov r10, qword ptr [rbp - 0x30]
    r10 = v2887;

    // 0x1815defc0: mov rdi, rbx
    rdi = v3786;

    // 0x1815defc3: imul rdi, rax
    rdi = v4085;

    // 0x1815defc9: or rcx, r12
    rcx = v3947;

    // 0x1815defd9: xor rdx, r12
    rdx = v4107;

    // 0x1815defe0: mov rcx, rdx
    rcx = v4116;

    // 0x1815defe7: mov rax, rdx
    rax = v4116;

    // 0x1815df008: lea rax, [r14 + r9]
    rax = t64;

    // 0x1815df01a: mov rcx, rax
    rcx = v4181;

    // 0x1815df024: mov rdx, rdi
    rdx = v4087;

    // 0x1815df037: imul r13, rcx
    r13 = v3857;

    // 0x1815df03e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2837;

    // 0x1815df04c: add r11, rax
    r11 = v4251;

    // 0x1815df066: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3484;

    // 0x1815df06a: lea r8d, [rax + rdx]
    r8 = t65;

    // 0x1815df06e: and r8d, ebx
    r8 = t66;

    // 0x1815df071: mov rdx, rax
    rdx = v4273;

    // 0x1815df074: mov r11, rax
    r11 = v4273;

    // 0x1815df08b: seta al
    rax = t67;

    // 0x1815df08e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3532;

    // 0x1815df092: add ecx, eax
    rcx = t68;

    // 0x1815df094: add edx, ecx
    rdx = t68;

    // 0x1815df096: mov r14, rcx
    r14 = v4350;

    // 0x1815df099: and ebx, edx
    rbx = t69;

    // 0x1815df09b: shl rdx, 0x19
    rdx = t70;

    // 0x1815df09f: or r8, rdx
    r8 = t71;

    // 0x1815df0a2: mov rcx, r11
    rcx = v4301;

    // 0x1815df0a9: add ecx, dword ptr [rbp - 0x88]
    rcx = t72;

    // 0x1815df0b3: seta dl
    rdx = t73;

    // 0x1815df0bf: sete sil
    rsi = t74;

    // 0x1815df0c3: and esi, eax
    rsi = t75;

    // 0x1815df0c5: or esi, edx
    rsi = t76;

    // 0x1815df0c7: add esi, ecx
    rsi = t77;

    // 0x1815df0d3: and r8, rax
    r8 = t78;

    // 0x1815df0d6: shl rsi, 0x32
    rsi = t79;

    // 0x1815df0da: or r8, rsi
    r8 = t80;

    // 0x1815df0e7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x1815df10f: imul r15d, dword ptr [rbp - 0xc0], 0xddf8e899
    r15 = t81;

    // 0x1815df123: lea ebx, [r12 + r15]
    rbx = t81;

    // 0x1815df127: mov r13d, ebx
    r13 = t81;

    // 0x1815df12a: sub ebx, eax
    rbx = t81;

    // 0x1815df12c: mov rsi, rdx
    rsi = v4510;

    // 0x1815df133: sub rsi, r8
    rsi = t82;

    // 0x1815df136: imul rsi, qword ptr [rbp - 8]
    rsi = v4595;

    // 0x1815df146: sub rax, r8
    rax = t83;

    // 0x1815df149: sub rax, rsi
    rax = t84;

    // 0x1815df159: mov eax, r15d
    rax = t81;

    // 0x1815df15c: and eax, esi
    rax = t85;

    // 0x1815df15e: and r13d, esi
    r13 = t86;

    // 0x1815df161: and ebx, esi
    rbx = t87;

    // 0x1815df16a: mov r9d, r15d
    r9 = t81;

    // 0x1815df174: shr r9d, 0xe
    r9 = t88;

    // 0x1815df178: lea edx, [r14 + r9]
    rdx = t88;

    // 0x1815df17c: and r9d, esi
    r9 = t89;

    // 0x1815df19b: add edx, edi
    rdx = t88;

    // 0x1815df19d: mov eax, edx
    rax = t88;

    // 0x1815df19f: and eax, esi
    rax = t90;

    // 0x1815df1a1: sub edx, r10d
    rdx = t88;

    // 0x1815df1a4: sub edx, r8d
    rdx = t88;

    // 0x1815df1a7: and esi, edx
    rsi = t91;

    // 0x1815df1a9: shl edx, 0xe
    rdx = t92;

    // 0x1815df1ac: or edx, ebx
    rdx = t93;

    // 0x1815df1bc: mov ebx, r15d
    rbx = t81;

    // 0x1815df1bf: shr ebx, 0x1c
    rbx = t94;

    // 0x1815df1c9: seta r9b
    r9 = t95;

    // 0x1815df1e4: seta al
    rax = t96;

    // 0x1815df1f4: sete sil
    rsi = t97;

    // 0x1815df201: add bl, r13b
    rbx = t98;

    // 0x1815df204: add bl, dil
    rbx = t98;

    // 0x1815df207: sub bl, r8b
    rbx = t98;

    // 0x1815df20a: movzx eax, bl
    rax = t99;

    // 0x1815df20d: shl eax, 0x1c
    rax = t100;

    // 0x1815df210: and edx, 0xfffffff
    rdx = t101;

    // 0x1815df216: or edx, eax
    rdx = t102;

    // 0x1815df21b: sub eax, edx
    rax = t103;

    // 0x1815df21d: mov rsi, qword ptr [rbp - 8]
    rsi = v2822;

    // 0x1815df221: imul eax, esi
    rax = t103;

    // 0x1815df224: add eax, edx
    rax = t104;

    // 0x1815df23a: mov r15, qword ptr [rbp - 0x10]
    r15 = v2837;

    // 0x1815df258: imul rdx, qword ptr [rbp - 0x58]
    rdx = t105;

    // 0x1815df264: mov rcx, r8
    rcx = v5083;

    // 0x1815df26e: mov rdi, rcx
    rdi = v5087;

    // 0x1815df271: sub rdi, rdx
    rdi = t106;

    // 0x1815df274: add rdx, r13
    rdx = t107;

    // 0x1815df27e: imul rdi, rsi
    rdi = v5108;

    // 0x1815df289: mov r9, rsi
    r9 = v5018;

    // 0x1815df2a5: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3343;

    // 0x1815df2ac: lea ecx, [rdx + 8]
    rcx = t108;

    // 0x1815df2af: and ecx, 0x3fffff
    rcx = t109;

    // 0x1815df2b5: mov rax, rdx
    rax = v5169;

    // 0x1815df2b8: mov rdi, rdx
    rdi = v5169;

    // 0x1815df2bb: shr rax, 0x16
    rax = t110;

    // 0x1815df2c4: setb dl
    rdx = t111;

    // 0x1815df2c7: add eax, edx
    rax = t112;

    // 0x1815df2c9: mov rsi, rax
    rsi = v5211;

    // 0x1815df2cc: shl rsi, 0x16
    rsi = t113;

    // 0x1815df2d0: or rcx, rsi
    rcx = t114;

    // 0x1815df2d3: mov rsi, rdi
    rsi = v5184;

    // 0x1815df2d6: shr rsi, 0x2c
    rsi = t115;

    // 0x1815df2e1: sete dil
    rdi = t116;

    // 0x1815df2e5: and edi, edx
    rdi = t117;

    // 0x1815df2e7: add edi, esi
    rdi = t118;

    // 0x1815df2f3: and r12, rcx
    r12 = t119;

    // 0x1815df2f6: shl rdi, 0x2c
    rdi = t120;

    // 0x1815df2fa: sub r12, r8
    r12 = t121;

    // 0x1815df2fd: add r12, rdi
    r12 = t122;

    // 0x1815df300: imul r12, r9
    r12 = v5301;

    // 0x1815df304: add r12, r8
    r12 = t123;

    // 0x1815df311: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3501;

    // 0x1815df318: mov rdx, rdi
    rdx = v5323;

    // 0x1815df31e: mov rcx, rdi
    rcx = v5323;

    // 0x1815df32f: lea rsi, [rdi + rax]
    rsi = v5343;

    // 0x1815df333: mov r10, rdi
    r10 = v5323;

    // 0x1815df34d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4273;

    // 0x1815df354: mov rsi, r14
    rsi = v5396;

    // 0x1815df35b: mov rdi, r14
    rdi = v5396;

    // 0x1815df364: mov r9, r10
    r9 = v5347;

    // 0x1815df367: sub r9, r14
    r9 = v5424;

    // 0x1815df36a: mov rax, r9
    rax = v5426;

    // 0x1815df38a: add r9, rdx
    r9 = v5485;

    // 0x1815df39f: mov rdi, r10
    rdi = v5347;

    // 0x1815df3a8: sub r14, r10
    r14 = v5396;

    // 0x1815df3e1: or r8, rax
    r8 = v5436;

    // 0x1815df3ee: mov rdx, r8
    rdx = v5678;

    // 0x1815df3f1: xor rdx, r10
    rdx = v5685;

    // 0x1815df3f8: mov rcx, rdx
    rcx = v5696;

    // 0x1815df3ff: mov rax, rdx
    rax = v5696;

    // 0x1815df416: mov rsi, r8
    rsi = v5678;

    // 0x1815df419: xor rsi, r9
    rsi = v5732;

    // 0x1815df420: mov rcx, rsi
    rcx = v5743;

    // 0x1815df427: mov rdx, rsi
    rdx = v5743;

    // 0x1815df449: mov r9, r8
    r9 = v5678;

    // 0x1815df44c: xor r9, rsi
    r9 = v5794;

    // 0x1815df453: mov rcx, r9
    rcx = v5805;

    // 0x1815df45a: mov r10, r9
    r10 = v5805;

    // 0x1815df495: xor r8, rsi
    r8 = v5877;

    // 0x1815df49c: mov rcx, r8
    rcx = v5886;

    // 0x1815df4a3: mov r9, r8
    r9 = v5886;

    // 0x1815df4df: or rax, qword ptr [rbp - 0x20]
    rax = v5983;

    // 0x1815df4e3: imul rax, r13
    rax = v5388;

    // 0x1815df4e7: sub r11, r12
    r11 = t124;

    // 0x1815df4ea: add r11, rax
    r11 = t125;

    // 0x1815df4f7: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x1815df51e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3300;

    // 0x1815df522: imul rcx, r9
    rcx = t126;

    // 0x1815df526: sub rax, rcx
    rax = t127;

    // 0x1815df533: add rdx, rax
    rdx = t128;

    // 0x1815df53d: add rsi, rcx
    rsi = t129;

    // 0x1815df540: mov rax, qword ptr [rbp - 0x10]
    rax = v5087;

    // 0x1815df544: sub rax, rcx
    rax = t130;

    // 0x1815df547: mov r14, qword ptr [rbp - 8]
    r14 = v2822;

    // 0x1815df54b: imul rdx, r14
    rdx = v6085;

    // 0x1815df54f: add rsi, rdx
    rsi = t131;

    // 0x1815df559: sub rax, rdx
    rax = t132;

    // 0x1815df55c: mov r10, rax
    r10 = v6138;

    // 0x1815df55f: mov rax, qword ptr [rbp - 0x38]
    rax = v4510;

    // 0x1815df563: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3395;

    // 0x1815df567: sub rax, rcx
    rax = t133;

    // 0x1815df56a: imul rax, r14
    rax = v6152;

    // 0x1815df56e: add rax, rcx
    rax = t134;

    // 0x1815df57f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2983;

    // 0x1815df583: xor rdx, rax
    rdx = t135;

    // 0x1815df586: imul rdx, rax
    rdx = t136;

    // 0x1815df58a: mov rcx, rdx
    rcx = v6194;

    // 0x1815df58d: shr rcx, 0x3c
    rcx = t137;

    // 0x1815df591: mov rsi, rdx
    rsi = v6194;

    // 0x1815df594: shr rsi, 0x20
    rsi = t138;

    // 0x1815df598: shr rsi, cl
    rsi = t139;

    // 0x1815df59b: xor rsi, rdx
    rsi = t140;

    // 0x1815df59e: imul rsi, rax
    rsi = t141;

    // 0x1815df5a2: xor rsi, qword ptr [rbp - 0x48]
    rsi = t142;

    // 0x1815df5a6: mov rbx, rsi
    rbx = v6234;

    // 0x1815df5b7: mov r15, qword ptr [rbp - 0x98]
    r15 = v3343;

    // 0x1815df5be: mov rdx, r15
    rdx = v6256;

    // 0x1815df5c1: xor rdx, rsi
    rdx = t143;

    // 0x1815df5c4: imul rdx, rsi
    rdx = t144;

    // 0x1815df5c8: mov rcx, rdx
    rcx = v6267;

    // 0x1815df5cb: shr rcx, 0x3c
    rcx = t145;

    // 0x1815df5cf: mov rax, rdx
    rax = v6267;

    // 0x1815df5d2: shr rax, 0x20
    rax = t146;

    // 0x1815df5d6: shr rax, cl
    rax = t147;

    // 0x1815df5d9: xor rax, rdx
    rax = t148;

    // 0x1815df5e6: mov r8, r15
    r8 = v6256;

    // 0x1815df5e9: xor r8, rdi
    r8 = t149;

    // 0x1815df5ec: imul r8, rdi
    r8 = t150;

    // 0x1815df5f0: mov rcx, r8
    rcx = v6314;

    // 0x1815df5f3: shr rcx, 0x3c
    rcx = t151;

    // 0x1815df5f7: mov rdx, r8
    rdx = v6314;

    // 0x1815df5fa: shr rdx, 0x20
    rdx = t152;

    // 0x1815df5fe: shr rdx, cl
    rdx = t153;

    // 0x1815df601: imul rax, rsi
    rax = t154;

    // 0x1815df605: xor rdx, r8
    rdx = t155;

    // 0x1815df608: imul rdx, rdi
    rdx = t156;

    // 0x1815df60c: xor rax, rdx
    rax = t157;

    // 0x1815df619: mov rdi, r15
    rdi = v6256;

    // 0x1815df61c: xor rdi, rsi
    rdi = t158;

    // 0x1815df61f: imul rdi, rsi
    rdi = t159;

    // 0x1815df623: mov rcx, rdi
    rcx = v6376;

    // 0x1815df626: shr rcx, 0x3c
    rcx = t160;

    // 0x1815df62a: mov r8, rdi
    r8 = v6376;

    // 0x1815df62d: shr r8, 0x20
    r8 = t161;

    // 0x1815df631: shr r8, cl
    r8 = t162;

    // 0x1815df63e: xor rcx, rax
    rcx = t163;

    // 0x1815df641: xor r8, rdi
    r8 = t164;

    // 0x1815df644: imul r8, rsi
    r8 = t165;

    // 0x1815df648: xor r8, rdx
    r8 = t166;

    // 0x1815df655: xor rsi, r8
    rsi = t167;

    // 0x1815df658: mov rax, qword ptr [rbp - 0x30]
    rax = v2887;

    // 0x1815df672: add r10, rbx
    r10 = t168;

    // 0x1815df675: imul r10, r9
    r10 = t169;

    // 0x1815df67b: or rsi, rcx
    rsi = t170;

    // 0x1815df67e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4482;

    // 0x1815df682: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4603;

    // 0x1815df686: lea rsi, [rsi + rcx]
    rsi = t171;

    // 0x1815df68a: sete al
    rax = t172;

    // 0x1815df697: mov r8, r15
    r8 = v6256;

    // 0x1815df69a: xor r8, rdi
    r8 = t173;

    // 0x1815df69d: imul r8, rdi
    r8 = t174;

    // 0x1815df6a1: mov rcx, r8
    rcx = v6509;

    // 0x1815df6a4: shr rcx, 0x3c
    rcx = t175;

    // 0x1815df6a8: mov r9, r8
    r9 = v6509;

    // 0x1815df6ab: shr r9, 0x20
    r9 = t176;

    // 0x1815df6af: shr r9, cl
    r9 = t177;

    // 0x1815df6b2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4636;

    // 0x1815df6b6: mov ebx, dword ptr [rbp - 0xac]
    rbx = t104;

    // 0x1815df6bf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5116;

    // 0x1815df6c6: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5135;

    // 0x1815df6cd: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5154;

    // 0x1815df6d8: xor r9, r8
    r9 = t178;

    // 0x1815df6db: imul r9, rdi
    r9 = t179;

    // 0x1815df6df: xor r9, rdx
    r9 = t180;

    // 0x1815df6f8: sete cl
    rcx = t181;

    // 0x1815df6fb: and ecx, eax
    rcx = t182;

    // 0x1815df6fd: mov r9, rcx
    r9 = v6601;

    // 0x1815df70e: mov rdi, r15
    rdi = v6256;

    // 0x1815df711: xor rdi, rax
    rdi = t183;

    // 0x1815df714: imul rdi, rax
    rdi = t184;

    // 0x1815df718: mov rcx, rdi
    rcx = v6632;

    // 0x1815df71b: shr rcx, 0x3c
    rcx = t185;

    // 0x1815df71f: mov rsi, rdi
    rsi = v6632;

    // 0x1815df722: shr rsi, 0x20
    rsi = t186;

    // 0x1815df726: shr rsi, cl
    rsi = t187;

    // 0x1815df729: xor rsi, rdi
    rsi = t188;

    // 0x1815df72c: imul rsi, rax
    rsi = t189;

    // 0x1815df730: xor rsi, rdx
    rsi = t190;

    // 0x1815df737: mov rcx, rsi
    rcx = v6672;

    // 0x1815df73a: sub rcx, r10
    rcx = t191;

    // 0x1815df747: add rsi, rcx
    rsi = t192;

    // 0x1815df74a: imul rsi, r9
    rsi = t193;

    // 0x1815df74e: add rsi, r10
    rsi = t194;

    // 0x1815df75b: mov rdi, r8
    rdi = v6594;

    // 0x1815df75e: xor rdi, rdx
    rdi = v6722;

    // 0x1815df765: mov rcx, rdi
    rcx = v6733;

    // 0x1815df76c: mov r9, rdi
    r9 = v6733;

    // 0x1815df780: mov rbx, r8
    rbx = v6594;

    // 0x1815df783: xor rbx, r11
    rbx = v6762;

    // 0x1815df78a: mov rcx, rbx
    rcx = v6773;

    // 0x1815df791: mov r10, rbx
    r10 = v6773;

    // 0x1815df7af: mov rdi, r13
    rdi = v6025;

    // 0x1815df7bc: sub rax, rsi
    rax = t195;

    // 0x1815df7c6: imul rax, rcx
    rax = v6837;

    // 0x1815df7ca: mov r15, rax
    r15 = v6858;

    // 0x1815df7ef: mov r11, r8
    r11 = v6594;

    // 0x1815df7f2: xor r11, r9
    r11 = v6897;

    // 0x1815df7f9: mov rcx, r11
    rcx = v6908;

    // 0x1815df800: mov r14, r11
    r14 = v6908;

    // 0x1815df830: mov r11, r8
    r11 = v6594;

    // 0x1815df833: xor r11, r9
    r11 = v6974;

    // 0x1815df83a: mov rcx, r11
    rcx = v6985;

    // 0x1815df841: mov r14, r11
    r14 = v6985;

    // 0x1815df86e: mov rax, rcx
    rax = v7053;

    // 0x1815df87f: mov r11, r8
    r11 = v6594;

    // 0x1815df882: xor r11, r9
    r11 = v7073;

    // 0x1815df889: mov rcx, r11
    rcx = v7084;

    // 0x1815df890: mov rdx, r11
    rdx = v7084;

    // 0x1815df8a8: mov rcx, rdx
    rcx = v7124;

    // 0x1815df8ab: sub rcx, rsi
    rcx = t196;

    // 0x1815df8ae: sub rcx, r15
    rcx = t197;

    // 0x1815df8b1: mov r12, r15
    r12 = v6862;

    // 0x1815df8c2: add r10, rcx
    r10 = t198;

    // 0x1815df8cf: mov r14, r8
    r14 = v6594;

    // 0x1815df8d2: xor r14, r11
    r14 = v7183;

    // 0x1815df8d9: mov rcx, r14
    rcx = v7194;

    // 0x1815df8e0: mov rbx, r14
    rbx = v7194;

    // 0x1815df8f4: mov r13, r8
    r13 = v6594;

    // 0x1815df8f7: xor r13, r15
    r13 = v7223;

    // 0x1815df8fe: mov rcx, r13
    rcx = v7234;

    // 0x1815df905: mov r9, r13
    r9 = v7234;

    // 0x1815df937: mov r14, r8
    r14 = v6594;

    // 0x1815df93a: xor r14, rbx
    r14 = v7301;

    // 0x1815df941: mov rcx, r14
    rcx = v7312;

    // 0x1815df948: mov r15, r14
    r15 = v7312;

    // 0x1815df973: mov r15, r8
    r15 = v6594;

    // 0x1815df976: xor r15, rbx
    r15 = v7368;

    // 0x1815df97d: mov rcx, r15
    rcx = v7379;

    // 0x1815df984: mov r13, r15
    r13 = v7379;

    // 0x1815df9ac: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3282;

    // 0x1815df9b3: lea rbx, [rsi + rdx]
    rbx = t199;

    // 0x1815df9b7: lea r15, [r12 + r10]
    r15 = v7160;

    // 0x1815df9bb: add rbx, r15
    rbx = t200;

    // 0x1815df9c1: mov r11, qword ptr [rbp - 0x30]
    r11 = v2887;

    // 0x1815df9d7: add r15, rsi
    r15 = t201;

    // 0x1815df9e4: sub r14, r15
    r14 = t202;

    // 0x1815df9f1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3501;

    // 0x1815df9f8: mov rax, r12
    rax = v7516;

    // 0x1815df9fb: xor rax, r15
    rax = v7514;

    // 0x1815dfa02: mov rcx, rax
    rcx = v7527;

    // 0x1815dfa09: mov r13, rax
    r13 = v7527;

    // 0x1815dfa13: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4181;

    // 0x1815dfa30: mov rcx, r13
    rcx = v7587;

    // 0x1815dfa33: sub rcx, rsi
    rcx = t203;

    // 0x1815dfa36: sub rcx, qword ptr [rbp - 0x28]
    rcx = t204;

    // 0x1815dfa3a: sub rcx, r10
    rcx = v7615;

    // 0x1815dfa41: mov rax, rdi
    rax = v7489;

    // 0x1815dfa48: or rax, rsi
    rax = v7631;

    // 0x1815dfa4b: mov r13, rsi
    r13 = v7631;

    // 0x1815dfa5a: add rbx, r14
    rbx = v7452;

    // 0x1815dfa5d: sub rcx, r14
    rcx = v7623;

    // 0x1815dfa6a: add r10, rcx
    r10 = t205;

    // 0x1815dfa71: add r10, rbx
    r10 = v7681;

    // 0x1815dfa89: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3356;

    // 0x1815dfa90: sub rax, rdx
    rax = t206;

    // 0x1815dfa9d: add rcx, rax
    rcx = t207;

    // 0x1815dfaa0: mov r15, qword ptr [rbp - 0x40]
    r15 = v7053;

    // 0x1815dfaa4: or r15, qword ptr [rbp - 0x50]
    r15 = v6845;

    // 0x1815dfaa8: imul rcx, r15
    rcx = v7751;

    // 0x1815dfaac: add rdx, rcx
    rdx = t208;

    // 0x1815dfab7: mov rbx, r9
    rbx = v7780;

    // 0x1815dfaba: or rbx, rax
    rbx = v7782;

    // 0x1815dfac0: add rbx, r9
    rbx = v7793;

    // 0x1815dfaca: add r9, rax
    r9 = v7782;

    // 0x1815dfade: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6119;

    // 0x1815dfae5: mov r9, qword ptr [rbp - 0x38]
    r9 = v6164;

    // 0x1815dfae9: mov r11, qword ptr [rbp - 0x10]
    r11 = v6447;

    // 0x1815dfb02: sub rbx, rdx
    rbx = t209;

    // 0x1815dfb05: add rbx, r14
    rbx = v7891;

    // 0x1815dfb0f: mov r9, r14
    r9 = v7911;

    // 0x1815dfb12: or r9, rax
    r9 = v7782;

    // 0x1815dfb18: add r9, r14
    r9 = v7922;

    // 0x1815dfb22: add r14, rax
    r14 = v7782;

    // 0x1815dfb3d: sub r9, rdx
    r9 = t209;

    // 0x1815dfb40: add r9, r13
    r9 = v8001;

    // 0x1815dfb43: lea rax, [rdx + rbx]
    rax = v7772;

    // 0x1815dfb47: sub r9, rbx
    r9 = v8009;

    // 0x1815dfb4a: add rbx, rcx
    rbx = v7768;

    // 0x1815dfb51: add rax, r9
    rax = v8017;

    // 0x1815dfb54: add rbx, r9
    rbx = v8027;

    // 0x1815dfb57: neg rbx
    rbx = t210;

    // 0x1815dfb5a: mov r14, qword ptr [rbp - 0x20]
    r14 = v7558;

    // 0x1815dfb62: add rbx, rax
    rbx = v8039;

    // 0x1815dfb65: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x1815dfb73: mov r10, rdi
    r10 = v8077;

    // 0x1815dfb76: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x1815dfb87: imul eax, dword ptr [rbp - 0x88]
    rax = t211;

    // 0x1815dfb97: add ecx, eax
    rcx = t212;

    // 0x1815dfb99: add ecx, 0x9cbd9866
    rcx = t213;

    // 0x1815dfba9: imul rax, rcx
    rax = t214;

    // 0x1815dfbb7: imul rbx, rcx
    rbx = t215;

    // 0x1815dfbd5: add r9, rbx
    r9 = t216;

    // 0x1815dfbd8: mov r11, qword ptr [rbp - 0x58]
    r11 = v3300;

    // 0x1815dfbdc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6601;

    // 0x1815dfbe0: or r11, rdx
    r11 = t217;

    // 0x1815dfbe3: imul r9, r11
    r9 = t218;

    // 0x1815dfbe7: add rax, r9
    rax = t219;

    // 0x1815dfbea: sub rbx, r9
    rbx = t220;

    // 0x1815dfbed: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3453;

    // 0x1815dfbf4: add rcx, rbx
    rcx = t221;

    // 0x1815dfbf7: lea r9, [rbx + r8]
    r9 = v8216;

    // 0x1815dfbfb: add rbx, qword ptr [rbp - 0xc0]
    rbx = t222;

    // 0x1815dfc02: imul r9, r15
    r9 = v8234;

    // 0x1815dfc06: add rax, r9
    rax = t223;

    // 0x1815dfc09: sub rcx, r9
    rcx = t224;

    // 0x1815dfc0c: sub rbx, r9
    rbx = t225;

    // 0x1815dfc14: add rax, rcx
    rax = v8248;

    // 0x1815dfc17: sub rbx, rcx
    rbx = v8264;

    // 0x1815dfc1e: add rbx, rax
    rbx = v8276;

    // 0x1815dfc21: mov r9, rdx
    r9 = v8195;

    // 0x1815dfc24: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3382;

    // 0x1815dfc2b: imul r9, rcx
    r9 = t226;

    // 0x1815dfc39: imul r14, r9
    r14 = t227;

    // 0x1815dfc47: imul rax, r9
    rax = t228;

    // 0x1815dfc4b: add r14, rcx
    r14 = t229;

    // 0x1815dfc4e: mov r9, rax
    r9 = v8320;

    // 0x1815dfc51: sub r9, rcx
    r9 = t230;

    // 0x1815dfc54: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5551;

    // 0x1815dfc62: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3343;

    // 0x1815dfc69: add rcx, r9
    rcx = t231;

    // 0x1815dfc6c: imul rcx, r15
    rcx = v8361;

    // 0x1815dfc70: add r14, rcx
    r14 = t232;

    // 0x1815dfc73: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5570;

    // 0x1815dfc7a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5620;

    // 0x1815dfc90: add r12, r9
    r12 = t233;

    // 0x1815dfc93: add r12, r13
    r12 = v8421;

    // 0x1815dfc96: add r9, rsi
    r9 = v8334;

    // 0x1815dfc9d: add r9, rdx
    r9 = v8437;

    // 0x1815dfca0: sub r12, rcx
    r12 = t234;

    // 0x1815dfca3: sub r9, rcx
    r9 = t235;

    // 0x1815dfca6: sub rax, rcx
    rax = t236;

    // 0x1815dfca9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7631;

    // 0x1815dfcb1: add r14, r12
    r14 = v8373;

    // 0x1815dfcb4: sub r9, r12
    r9 = v8468;

    // 0x1815dfcb7: sub rax, r12
    rax = v8476;

    // 0x1815dfcba: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7489;

    // 0x1815dfcc2: add r14, r9
    r14 = v8490;

    // 0x1815dfcc5: sub rax, r9
    rax = v8506;

    // 0x1815dfcc8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7558;

    // 0x1815dfcd0: add rax, r14
    rax = v8520;

    // 0x1815dfcda: mov r9, qword ptr [rbp - 0x130]
    r9 = v2792;

    // 0x1815dfceb: imul r14, r9
    r14 = t237;

    // 0x1815dfcf9: add r14, rax
    r14 = t238;

    // 0x1815dfcfc: imul r14, r11
    r14 = t239;

    // 0x1815dfd00: sub rax, r14
    rax = t240;

    // 0x1815dfd03: mov r12, qword ptr [rbp - 0x140]
    r12 = v3408;

    // 0x1815dfd0a: mov r13, qword ptr [rbp - 0x138]
    r13 = v3421;

    // 0x1815dfd11: sub r13, r12
    r13 = t241;

    // 0x1815dfd14: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2794;

    // 0x1815dfd23: imul r13, r15
    r13 = v8595;

    // 0x1815dfd27: add r12, r13
    r12 = t242;

    // 0x1815dfd2a: sub r8, r12
    r8 = t243;

    // 0x1815dfd31: or rdi, rdx
    rdi = v8536;

    // 0x1815dfd34: or rdi, r15
    rdi = v7761;

    // 0x1815dfd37: or rdi, rsi
    rdi = v8660;

    // 0x1815dfd3a: imul rdi, rax
    rdi = v8583;

    // 0x1815dfd3e: add r14, r9
    r14 = t244;

    // 0x1815dfd4b: add rax, r14
    rax = t245;

    // 0x1815dfd4e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3501;

    // 0x1815dfd58: add rax, rdi
    rax = t246;

    // 0x1815dfd5b: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2673;

    // 0x1815dfd69: sub r9, r12
    r9 = t243;

    // 0x1815dfd6c: sub r9, r8
    r9 = v8726;

    // 0x1815dfd73: mov rax, r13
    rax = v8629;

    // 0x1815dfd76: add rax, r8
    rax = v8746;

    // 0x1815dfd79: add r8, r12
    r8 = v8633;

    // 0x1815dfd7c: add rax, r9
    rax = v8748;

    // 0x1815dfd7f: add r8, r9
    r8 = v8756;

    // 0x1815dfd82: neg rax
    rax = t247;

    // 0x1815dfd89: add r8, rax
    r8 = v8772;

    // 0x1815dfd93: mov r13, r11
    r13 = v8713;

    // 0x1815dfda0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3434;

    // 0x1815dfda7: sub rsi, r10
    rsi = v8813;

    // 0x1815dfdaa: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3300;

    // 0x1815dfdae: imul rsi, rdx
    rsi = t248;

    // 0x1815dfdb2: lea rax, [rsi + r10]
    rax = v8827;

    // 0x1815dfdc0: sub rcx, rax
    rcx = t249;

    // 0x1815dfdc3: mov r12, qword ptr [rbp - 0x48]
    r12 = v6601;

    // 0x1815dfdc7: imul rcx, r12
    rcx = t250;

    // 0x1815dfdcb: add rax, rcx
    rax = t251;

    // 0x1815dfdce: add rcx, rsi
    rcx = t252;

    // 0x1815dfdd1: neg rcx
    rcx = t253;

    // 0x1815dfdd4: mov rsi, rcx
    rsi = v8865;

    // 0x1815dfdd7: sub rsi, r10
    rsi = v8873;

    // 0x1815dfdda: add rsi, qword ptr [rbp - 0x110]
    rsi = v8875;

    // 0x1815dfde1: imul rsi, r15
    rsi = v8883;

    // 0x1815dfde5: add rax, rsi
    rax = t254;

    // 0x1815dfde8: sub rcx, rsi
    rcx = t255;

    // 0x1815dfe03: imul r10, rdx
    r10 = t256;

    // 0x1815dfe11: add r9, r10
    r9 = t257;

    // 0x1815dfe14: imul r9, r12
    r9 = t258;

    // 0x1815dfe18: sub r10, r9
    r10 = t259;

    // 0x1815dfe25: add r11, r10
    r11 = t260;

    // 0x1815dfe28: imul r11, qword ptr [rbp - 0x50]
    r11 = v8947;

    // 0x1815dfe2d: sub r10, r11
    r10 = t261;

    // 0x1815dfe3a: add rbx, r10
    rbx = t262;

    // 0x1815dfe3d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7053;

    // 0x1815dfe45: sub r10, rbx
    r10 = v8959;

    // 0x1815dfe52: add r14, r10
    r14 = t263;

    // 0x1815dfe55: mov r15, qword ptr [rbp - 8]
    r15 = v7646;

    // 0x1815dfe61: add rsi, rcx
    rsi = v8903;

    // 0x1815dfe64: add rax, r15
    rax = v8895;

    // 0x1815dfe67: sub rsi, r15
    rsi = v9011;

    // 0x1815dfe6a: mov r8, qword ptr [rbp - 0x20]
    r8 = v7558;

    // 0x1815dfe72: add rsi, rax
    rsi = v9019;

    // 0x1815dfe86: add rax, qword ptr [rbp - 0x78]
    rax = t264;

    // 0x1815dfe8a: imul rax, rdx
    rax = t265;

    // 0x1815dfe8e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6672;

    // 0x1815dfe92: sub rdx, rax
    rdx = t266;

    // 0x1815dfe9f: add rcx, rdx
    rcx = t267;

    // 0x1815dfea2: imul rcx, r12
    rcx = t268;

    // 0x1815dfea6: add rcx, rax
    rcx = t269;

    // 0x1815dfea9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7124;

    // 0x1815dfead: sub rdx, rcx
    rdx = t270;

    // 0x1815dfeba: add rax, rdx
    rax = t271;

    // 0x1815dfec1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7587;

    // 0x1815dfec5: sub rdx, rcx
    rdx = t272;

    // 0x1815dfec8: sub rdx, rax
    rdx = v9132;

    // 0x1815dfed5: add rsi, rdx
    rsi = t273;

    // 0x1815dfed8: add rcx, qword ptr [rbp - 0xd0]
    rcx = t274;

    // 0x1815dfedf: add rcx, rax
    rcx = v9158;

    // 0x1815dfeec: add rax, rcx
    rax = t275;

    // 0x1815dfef3: add rax, rsi
    rax = v9176;

    // 0x1815dfefd: mov r12, r13
    r12 = v8811;

    // 0x1815dff00: sub r10, r14
    r10 = v8983;

    // 0x1815dff0d: add rax, r10
    rax = t276;

    // 0x1815dff14: add r9, qword ptr [rbp - 0x148]
    r9 = t277;

    // 0x1815dff1b: add r9, r11
    r9 = t278;

    // 0x1815dff1e: add r9, rbx
    r9 = v9239;

    // 0x1815dff21: add r9, r14
    r9 = v9247;

    // 0x1815dff24: add r9, rax
    r9 = v9255;

    // 0x1815dff31: add rax, r9
    rax = t279;

    // 0x1815dff34: add rax, qword ptr [rbp - 0x90]
    rax = t280;

    // 0x1815dff42: pop rbp
    rbp = v2057;

    // 0x1803dc18b: mov rsp, r12
    rsp = v9207;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8069;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8296;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8542;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8705;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8792;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v9041;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v9321;

    // 0x18006d4e7: mov r12, rdx
    r12 = v9331;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v9329;

    // 0x18006d4f7: mov rdi, r9
    rdi = v9343;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t281;

    // 0x18006d4fe: mov r8, rdi
    r8 = v9507;

    // 0x18006d501: shr r8, 0x20
    r8 = t282;

    // 0x18006d505: mov rcx, rdi
    rcx = v9507;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t283;

    // 0x18006d50c: shr r8, cl
    r8 = t284;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v7860;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v9548;

    // 0x18006d52d: sub rcx, r15
    rcx = v9550;

    // 0x18006d539: xor rdi, r8
    rdi = t285;

    // 0x18006d53c: imul rdi, rdx
    rdi = t286;

    // 0x18006d540: xor rdi, r9
    rdi = t287;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v9546;

    // 0x18006d54f: sub rcx, r12
    rcx = v9600;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v9497;

    // 0x18006d55b: sub rax, r12
    rax = v9548;

    // 0x18006d568: imul rcx, rdi
    rcx = t288;

    // 0x18006d57b: xor r13, rcx
    r13 = t289;

    // 0x18006d57e: mov rbp, rax
    rbp = v9623;

    // 0x18006d581: mov ecx, r13d
    rcx = t290;

    // 0x18006d591: imul rcx, rdi
    rcx = t291;

    // 0x18006d59f: xor rdx, rcx
    rdx = t292;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v9677;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v9684;

    // 0x18006d5a8: add rbp, rax
    rbp = v9623;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t293;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t294;

    // 0x18006d5c8: imul rax, rdi
    rax = t295;

    // 0x18006d5db: xor rcx, r9
    rcx = t296;

    // 0x18006d5de: xor rcx, rax
    rcx = t297;

    // 0x18006d5eb: imul rax, rdi
    rax = t298;

    // 0x18006d5f6: sub r8, rax
    r8 = t299;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v9730;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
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
    *(uint8_t*)0x7fff001fee7f = t307;
    *(uint8_t*)0x7fff001fee7e = t308;
    *(uint8_t*)0x7fff001fee7d = t309;
    *(uint8_t*)0x7fff001fee7c = t310;
    *(uint8_t*)0x7fff001fee7b = t311;
    *(uint8_t*)0x7fff001fee7a = t312;
    *(uint8_t*)0x7fff001fee79 = t313;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001feebf = t321;
    *(uint8_t*)0x7fff001feebe = t322;
    *(uint8_t*)0x7fff001feebd = t323;
    *(uint8_t*)0x7fff001feebc = t324;
    *(uint8_t*)0x7fff001feebb = t325;
    *(uint8_t*)0x7fff001feeba = t326;
    *(uint8_t*)0x7fff001feeb9 = t327;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t328;
    *(uint8_t*)0x7fff001feec6 = t329;
    *(uint8_t*)0x7fff001feec5 = t330;
    *(uint8_t*)0x7fff001feec4 = t331;
    *(uint8_t*)0x7fff001feec3 = t332;
    *(uint8_t*)0x7fff001feec2 = t333;
    *(uint8_t*)0x7fff001feec1 = t334;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t335;
    *(uint8_t*)0x7fff001feee6 = t336;
    *(uint8_t*)0x7fff001feee5 = t337;
    *(uint8_t*)0x7fff001feee4 = t338;
    *(uint8_t*)0x7fff001feee3 = t339;
    *(uint8_t*)0x7fff001feee2 = t340;
    *(uint8_t*)0x7fff001feee1 = t341;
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
    *(uint8_t*)0x7fff001feeff = t342;
    *(uint8_t*)0x7fff001feefe = t343;
    *(uint8_t*)0x7fff001feefd = t344;
    *(uint8_t*)0x7fff001feefc = t345;
    *(uint8_t*)0x7fff001feefb = t346;
    *(uint8_t*)0x7fff001feefa = t347;
    *(uint8_t*)0x7fff001feef9 = t348;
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
    *(uint8_t*)0x7fff001fef0f = t349;
    *(uint8_t*)0x7fff001fef0e = t350;
    *(uint8_t*)0x7fff001fef0d = t351;
    *(uint8_t*)0x7fff001fef0c = t352;
    *(uint8_t*)0x7fff001fef0b = t353;
    *(uint8_t*)0x7fff001fef0a = t354;
    *(uint8_t*)0x7fff001fef09 = t355;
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
    *(uint8_t*)0x7fff001fef37 = t356;
    *(uint8_t*)0x7fff001fef36 = t357;
    *(uint8_t*)0x7fff001fef35 = t358;
    *(uint8_t*)0x7fff001fef34 = t359;
    *(uint8_t*)0x7fff001fef33 = t360;
    *(uint8_t*)0x7fff001fef32 = t361;
    *(uint8_t*)0x7fff001fef31 = t362;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t363;
    *(uint8_t*)0x7fff001fef66 = t364;
    *(uint8_t*)0x7fff001fef65 = t365;
    *(uint8_t*)0x7fff001fef64 = t366;
    *(uint8_t*)0x7fff001fef63 = t367;
    *(uint8_t*)0x7fff001fef62 = t368;
    *(uint8_t*)0x7fff001fef61 = t369;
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
    *(uint8_t*)0x7fff001fef7f = t370;
    *(uint8_t*)0x7fff001fef7e = t371;
    *(uint8_t*)0x7fff001fef7d = t372;
    *(uint8_t*)0x7fff001fef7c = t373;
    *(uint8_t*)0x7fff001fef7b = t374;
    *(uint8_t*)0x7fff001fef7a = t375;
    *(uint8_t*)0x7fff001fef79 = t376;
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
    *(uint8_t*)0x7fff001fefbf = t377;
    *(uint8_t*)0x7fff001fefbe = t378;
    *(uint8_t*)0x7fff001fefbd = t379;
    *(uint8_t*)0x7fff001fefbc = t380;
    *(uint8_t*)0x7fff001fefbb = t381;
    *(uint8_t*)0x7fff001fefba = t382;
    *(uint8_t*)0x7fff001fefb9 = t383;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e4ecc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a3fad2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a3fae3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815deb67: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815deb9b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x30829bda6b04aafe;

    // 0x1815deba4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1815debde: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8d2c70e2b9451564;

    // 0x1815debe5: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2887;

    // 0x1815dec24: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t384;
    *(uint8_t*)0x7fff001fed06 = t385;
    *(uint8_t*)0x7fff001fed05 = t386;
    *(uint8_t*)0x7fff001fed04 = t387;
    *(uint8_t*)0x7fff001fed03 = t388;
    *(uint8_t*)0x7fff001fed02 = t389;
    *(uint8_t*)0x7fff001fed01 = t390;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x1815deca9: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t391;
    *(uint8_t*)0x7fff001fede6 = t392;
    *(uint8_t*)0x7fff001fede5 = t393;
    *(uint8_t*)0x7fff001fede4 = t394;
    *(uint8_t*)0x7fff001fede3 = t395;
    *(uint8_t*)0x7fff001fede2 = t396;
    *(uint8_t*)0x7fff001fede1 = t397;
    *(uint64_t*)0x7fff001fede0 = v2983;

    // 0x1815deccc: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v3098;

    // 0x1815ded21: cmp r8, rcx
    *(bytes<0>*)<sym> = t405;

    // 0x1815ded28: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x39;
    *(uint8_t*)0x7fff001fed66 = 0xd;
    *(uint8_t*)0x7fff001fed65 = 0x56;
    *(uint8_t*)0x7fff001fed64 = 0xfa;
    *(uint8_t*)0x7fff001fed63 = 0xbb;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0xbe;
    *(uint64_t*)0x7fff001fed60 = v3282;

    // 0x1815ded38: and esi, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1815ded3a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t407;
    *(uint8_t*)0x7fff001fedde = t408;
    *(uint8_t*)0x7fff001feddd = t409;
    *(uint8_t*)0x7fff001feddc = t410;
    *(uint8_t*)0x7fff001feddb = t411;
    *(uint8_t*)0x7fff001fedda = t412;
    *(uint8_t*)0x7fff001fedd9 = t413;
    *(uint64_t*)0x7fff001fedd8 = v3300;

    // 0x1815ded51: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t414;
    *(uint8_t*)0x7fff001fecee = t415;
    *(uint8_t*)0x7fff001feced = t416;
    *(uint8_t*)0x7fff001fecec = t417;
    *(uint8_t*)0x7fff001feceb = t418;
    *(uint8_t*)0x7fff001fecea = t419;
    *(uint8_t*)0x7fff001fece9 = t420;
    *(uint64_t*)0x7fff001fece8 = v3324;

    // 0x1815ded5d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t421;
    *(uint8_t*)0x7fff001fed9e = t422;
    *(uint8_t*)0x7fff001fed9d = t423;
    *(uint8_t*)0x7fff001fed9c = t424;
    *(uint8_t*)0x7fff001fed9b = t425;
    *(uint8_t*)0x7fff001fed9a = t426;
    *(uint8_t*)0x7fff001fed99 = t427;
    *(uint64_t*)0x7fff001fed98 = v3343;

    // 0x1815ded69: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t428;
    *(uint8_t*)0x7fff001fed1e = t429;
    *(uint8_t*)0x7fff001fed1d = t430;
    *(uint8_t*)0x7fff001fed1c = t431;
    *(uint8_t*)0x7fff001fed1b = t432;
    *(uint8_t*)0x7fff001fed1a = t433;
    *(uint8_t*)0x7fff001fed19 = t434;
    *(uint64_t*)0x7fff001fed18 = v3356;

    // 0x1815ded75: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t435;
    *(uint8_t*)0x7fff001fed76 = t436;
    *(uint8_t*)0x7fff001fed75 = t437;
    *(uint8_t*)0x7fff001fed74 = t438;
    *(uint8_t*)0x7fff001fed73 = t439;
    *(uint8_t*)0x7fff001fed72 = t440;
    *(uint8_t*)0x7fff001fed71 = t441;
    *(uint64_t*)0x7fff001fed70 = v3369;

    // 0x1815ded84: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t442;
    *(uint8_t*)0x7fff001fed0e = t443;
    *(uint8_t*)0x7fff001fed0d = t444;
    *(uint8_t*)0x7fff001fed0c = t445;
    *(uint8_t*)0x7fff001fed0b = t446;
    *(uint8_t*)0x7fff001fed0a = t447;
    *(uint8_t*)0x7fff001fed09 = t448;
    *(uint64_t*)0x7fff001fed08 = v3382;

    // 0x1815ded93: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v3395;

    // 0x1815ded9f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v3408;

    // 0x1815dedae: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3421;

    // 0x1815dedbd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3434;

    // 0x1815deddd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t463;
    *(uint8_t*)0x7fff001fed16 = t464;
    *(uint8_t*)0x7fff001fed15 = t465;
    *(uint8_t*)0x7fff001fed14 = t466;
    *(uint8_t*)0x7fff001fed13 = t467;
    *(uint8_t*)0x7fff001fed12 = t468;
    *(uint8_t*)0x7fff001fed11 = t469;
    *(uint64_t*)0x7fff001fed10 = v3453;

    // 0x1815dedfb: lea r9d, [rax + r8]
    *(bytes<0>*)<sym> = t470;

    // 0x1815dedff: and r9d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x1815dee14: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t472;
    *(uint8_t*)0x7fff001fedb6 = t473;
    *(uint8_t*)0x7fff001fedb5 = t474;
    *(uint8_t*)0x7fff001fedb4 = t475;
    *(uint8_t*)0x7fff001fedb3 = t476;
    *(uint8_t*)0x7fff001fedb2 = t477;
    *(uint8_t*)0x7fff001fedb1 = t478;
    *(uint64_t*)0x7fff001fedb0 = v3484;

    // 0x1815dee1c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t479;
    *(uint8_t*)0x7fff001fedfe = t480;
    *(uint8_t*)0x7fff001fedfd = t481;
    *(uint8_t*)0x7fff001fedfc = t482;
    *(uint8_t*)0x7fff001fedfb = t483;
    *(uint8_t*)0x7fff001fedfa = t484;
    *(uint8_t*)0x7fff001fedf9 = t485;
    *(uint64_t*)0x7fff001fedf8 = v3532;

    // 0x1815dee22: cmp edx, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x1815dee28: lea edx, [rax + r11]
    *(bytes<0>*)<sym> = t487;

    // 0x1815dee39: and ebx, edi
    *(bytes<0>*)<sym> = t488;

    // 0x1815dee49: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t489;
    *(uint8_t*)0x7fff001fedae = t490;
    *(uint8_t*)0x7fff001fedad = t491;
    *(uint8_t*)0x7fff001fedac = t492;
    *(uint8_t*)0x7fff001fedab = t493;
    *(uint8_t*)0x7fff001fedaa = t494;
    *(uint8_t*)0x7fff001feda9 = t495;
    *(uint64_t*)0x7fff001feda8 = v3613;

    // 0x1815dee50: add r11d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1815dee56: cmp ecx, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1815dee5e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t488;

    // 0x1815dee67: and ecx, eax
    *(bytes<0>*)<sym> = t498;

    // 0x1815dee69: or ecx, r14d
    *(bytes<0>*)<sym> = t499;

    // 0x1815dee6c: add ecx, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1815dee90: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x74;
    *(uint8_t*)0x7fff001fee1e = 0x2e;
    *(uint8_t*)0x7fff001fee1d = 0x48;
    *(uint8_t*)0x7fff001fee1c = 0xc8;
    *(uint8_t*)0x7fff001fee1b = 0xfe;
    *(uint8_t*)0x7fff001fee1a = 0x25;
    *(uint8_t*)0x7fff001fee19 = 0x3c;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x1815deea4: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2837;

    // 0x1815def40: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1815def83: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3872;

    // 0x1815def9d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3501;

    // 0x1815df005: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df01d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4181;

    // 0x1815df06a: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t501;

    // 0x1815df06e: and r8d, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1815df077: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4273;

    // 0x1815df088: cmp ecx, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x1815df092: add ecx, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1815df099: and ebx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x1815df0a9: add ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t496;

    // 0x1815df0b1: cmp esi, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x1815df0b8: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t507;

    // 0x1815df0c3: and esi, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1815df0c5: or esi, edx
    *(bytes<0>*)<sym> = t509;

    // 0x1815df0c7: add esi, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1815df0fe: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4510;

    // 0x1815df109: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x76;

    // 0x1815df10f: imul r15d, dword ptr [rbp - 0xc0], 0xddf8e899
    *(bytes<0>*)<sym> = t511;

    // 0x1815df12f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t512;
    *(uint8_t*)0x7fff001fedce = t513;
    *(uint8_t*)0x7fff001fedcd = t514;
    *(uint8_t*)0x7fff001fedcc = t515;
    *(uint8_t*)0x7fff001fedcb = t516;
    *(uint8_t*)0x7fff001fedca = t517;
    *(uint8_t*)0x7fff001fedc9 = t518;
    *(uint64_t*)0x7fff001fedc8 = v4482;

    // 0x1815df13b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t519;
    *(uint8_t*)0x7fff001fee0e = t520;
    *(uint8_t*)0x7fff001fee0d = t521;
    *(uint8_t*)0x7fff001fee0c = t522;
    *(uint8_t*)0x7fff001fee0b = t523;
    *(uint8_t*)0x7fff001fee0a = t524;
    *(uint8_t*)0x7fff001fee09 = t525;
    *(uint64_t*)0x7fff001fee08 = v4603;

    // 0x1815df150: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4636;

    // 0x1815df15c: and eax, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1815df15e: and r13d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1815df161: and ebx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1815df16d: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t527;
    *(uint8_t*)0x7fff001fedae = t528;
    *(uint8_t*)0x7fff001fedad = t529;
    *(uint8_t*)0x7fff001fedac = t530;
    *(uint8_t*)0x7fff001fedab = t531;
    *(uint8_t*)0x7fff001fedaa = t532;
    *(uint8_t*)0x7fff001feda9 = t533;
    *(uint64_t*)0x7fff001feda8 = v4555;

    // 0x1815df174: shr r9d, 0xe
    *(bytes<0>*)<sym> = t534;

    // 0x1815df17c: and r9d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x1815df188: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df193: cmp bx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df19f: and eax, esi
    *(bytes<0>*)<sym> = t535;

    // 0x1815df1a7: and esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1815df1a9: shl edx, 0xe
    *(bytes<0>*)<sym> = t537;

    // 0x1815df1ac: or edx, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x1815df1b1: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4175;

    // 0x1815df1bf: shr ebx, 0x1c
    *(bytes<0>*)<sym> = t539;

    // 0x1815df1c5: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df1d0: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df1e1: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df1ed: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df20a: movzx eax, bl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x1815df20d: shl eax, 0x1c
    *(bytes<0>*)<sym> = t542;

    // 0x1815df210: and edx, 0xfffffff
    *(bytes<0>*)<sym> = t543;

    // 0x1815df216: or edx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x1815df21b: sub eax, edx
    *(bytes<0>*)<sym> = t545;

    // 0x1815df224: add eax, edx
    *(bytes<0>*)<sym> = t546;

    // 0x1815df226: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint32_t*)0x7fff001fed84 = v5024;

    // 0x1815df26a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5087;

    // 0x1815df277: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t551;
    *(uint8_t*)0x7fff001fed3e = t552;
    *(uint8_t*)0x7fff001fed3d = t553;
    *(uint8_t*)0x7fff001fed3c = t554;
    *(uint8_t*)0x7fff001fed3b = t555;
    *(uint8_t*)0x7fff001fed3a = t556;
    *(uint8_t*)0x7fff001fed39 = t557;
    *(uint64_t*)0x7fff001fed38 = v5116;

    // 0x1815df282: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t558;
    *(uint8_t*)0x7fff001fed46 = t559;
    *(uint8_t*)0x7fff001fed45 = t560;
    *(uint8_t*)0x7fff001fed44 = t561;
    *(uint8_t*)0x7fff001fed43 = t562;
    *(uint8_t*)0x7fff001fed42 = t563;
    *(uint8_t*)0x7fff001fed41 = t564;
    *(uint64_t*)0x7fff001fed40 = v5135;

    // 0x1815df29e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5154;

    // 0x1815df2ac: lea ecx, [rdx + 8]
    *(bytes<0>*)<sym> = t565;

    // 0x1815df2af: and ecx, 0x3fffff
    *(bytes<0>*)<sym> = t566;

    // 0x1815df2c1: cmp ecx, 8
    *(bytes<0>*)<sym> = t567;

    // 0x1815df2c7: add eax, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1815df2dc: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t569;

    // 0x1815df2e5: and edi, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1815df2e7: add edi, esi
    *(bytes<0>*)<sym> = t571;

    // 0x1815df339: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df370: cmp rax, rdx
    *(bytes<0>*)<sym> = v5436;

    // 0x1815df37a: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815df390: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815df3ab: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5551;

    // 0x1815df3b5: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5570;

    // 0x1815df3b9: cmp r14, rdi
    *(bytes<0>*)<sym> = v5570;

    // 0x1815df3bf: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1815df3c8: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5620;

    // 0x1815df4db: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5983;

    // 0x1815df552: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t572;
    *(uint8_t*)0x7fff001fed36 = t573;
    *(uint8_t*)0x7fff001fed35 = t574;
    *(uint8_t*)0x7fff001fed34 = t575;
    *(uint8_t*)0x7fff001fed33 = t576;
    *(uint8_t*)0x7fff001fed32 = t577;
    *(uint8_t*)0x7fff001fed31 = t578;
    *(uint64_t*)0x7fff001fed30 = v6119;

    // 0x1815df571: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t579;
    *(uint8_t*)0x7fff001fedfe = t580;
    *(uint8_t*)0x7fff001fedfd = t581;
    *(uint8_t*)0x7fff001fedfc = t582;
    *(uint8_t*)0x7fff001fedfb = t583;
    *(uint8_t*)0x7fff001fedfa = t584;
    *(uint8_t*)0x7fff001fedf9 = t585;
    *(uint64_t*)0x7fff001fedf8 = v6164;

    // 0x1815df5a9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v6234;

    // 0x1815df664: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6447;

    // 0x1815df6bc: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x7fff001ff06f = t547;
    *(uint8_t*)0x7fff001ff06e = t548;
    *(uint8_t*)0x7fff001ff06d = t549;
    *(uint8_t*)0x7fff001ff06c = t550;
    *(uint32_t*)0x7fff001ff06c = v5024;

    // 0x1815df6d4: mov qword ptr [rsi + rcx], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6553;

    // 0x1815df6ec: cmp r9, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x1815df6fb: and ecx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1815df700: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t595;
    *(uint8_t*)0x7fff001fedee = t596;
    *(uint8_t*)0x7fff001feded = t597;
    *(uint8_t*)0x7fff001fedec = t598;
    *(uint8_t*)0x7fff001fedeb = t599;
    *(uint8_t*)0x7fff001fedea = t600;
    *(uint8_t*)0x7fff001fede9 = t601;
    *(uint64_t*)0x7fff001fede8 = v6601;

    // 0x1815df733: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t602;
    *(uint8_t*)0x7fff001fedc6 = t603;
    *(uint8_t*)0x7fff001fedc5 = t604;
    *(uint8_t*)0x7fff001fedc4 = t605;
    *(uint8_t*)0x7fff001fedc3 = t606;
    *(uint8_t*)0x7fff001fedc2 = t607;
    *(uint8_t*)0x7fff001fedc1 = t608;
    *(uint64_t*)0x7fff001fedc0 = v6672;

    // 0x1815df7c2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6845;

    // 0x1815df7dc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbdbb67baa060729d;

    // 0x1815df820: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2915220f5aa673c;

    // 0x1815df85f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4fa700e25427949f;

    // 0x1815df871: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7053;

    // 0x1815df8a4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xc6;
    *(uint8_t*)0x7fff001fedce = 0x51;
    *(uint8_t*)0x7fff001fedcd = 0xc2;
    *(uint8_t*)0x7fff001fedcc = 0x60;
    *(uint8_t*)0x7fff001fedcb = 0x9;
    *(uint8_t*)0x7fff001fedca = 0x85;
    *(uint8_t*)0x7fff001fedc9 = 0x24;
    *(uint64_t*)0x7fff001fedc8 = v7124;

    // 0x1815df8b4: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint8_t*)0x7fff001fee0b = t613;
    *(uint8_t*)0x7fff001fee0a = t614;
    *(uint8_t*)0x7fff001fee09 = t615;
    *(uint64_t*)0x7fff001fee08 = v6862;

    // 0x1815dfa1a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7558;

    // 0x1815dfa2c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x99;
    *(uint8_t*)0x7fff001fee06 = 0x7;
    *(uint8_t*)0x7fff001fee05 = 0x6a;
    *(uint8_t*)0x7fff001fee04 = 0x5a;
    *(uint8_t*)0x7fff001fee03 = 0x38;
    *(uint8_t*)0x7fff001fee02 = 0x6f;
    *(uint8_t*)0x7fff001fee01 = 0xc0;
    *(uint64_t*)0x7fff001fee00 = v7587;

    // 0x1815dfa44: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7489;

    // 0x1815dfa4e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7631;

    // 0x1815dfa52: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7646;

    // 0x1815dfa74: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t616;
    *(uint8_t*)0x7fff001feda6 = t617;
    *(uint8_t*)0x7fff001feda5 = t618;
    *(uint8_t*)0x7fff001feda4 = t619;
    *(uint8_t*)0x7fff001feda3 = t620;
    *(uint8_t*)0x7fff001feda2 = t621;
    *(uint8_t*)0x7fff001feda1 = t622;
    *(uint64_t*)0x7fff001feda0 = v7711;

    // 0x1815dfad0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815dfad7: cmp r9, rbx
    *(bytes<0>*)<sym> = v7817;

    // 0x1815dfaed: mov qword ptr [r11 + rsi], r9
    *(uint8_t*)0x7fff001ff027 = t623;
    *(uint8_t*)0x7fff001ff026 = t624;
    *(uint8_t*)0x7fff001ff025 = t625;
    *(uint8_t*)0x7fff001ff024 = t626;
    *(uint8_t*)0x7fff001ff023 = t627;
    *(uint8_t*)0x7fff001ff022 = t628;
    *(uint8_t*)0x7fff001ff021 = t629;
    *(uint64_t*)0x7fff001ff020 = v7860;

    // 0x1815dfb28: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815dfb2f: cmp r14, r9
    *(bytes<0>*)<sym> = v7946;

    // 0x1815dfb6c: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t616;
    *(uint8_t*)0x7fff001fee46 = t617;
    *(uint8_t*)0x7fff001fee45 = t618;
    *(uint8_t*)0x7fff001fee44 = t619;
    *(uint8_t*)0x7fff001fee43 = t620;
    *(uint8_t*)0x7fff001fee42 = t621;
    *(uint8_t*)0x7fff001fee41 = t622;
    *(uint64_t*)0x7fff001fee40 = v7711;

    // 0x1815dfb6f: mov qword ptr [rdi + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t630;
    *(uint8_t*)0x7fff001fee7e = t631;
    *(uint8_t*)0x7fff001fee7d = t632;
    *(uint8_t*)0x7fff001fee7c = t633;
    *(uint8_t*)0x7fff001fee7b = t634;
    *(uint8_t*)0x7fff001fee7a = t635;
    *(uint8_t*)0x7fff001fee79 = t636;
    *(uint64_t*)0x7fff001fee78 = v8069;

    // 0x1815dfb87: imul eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t637;

    // 0x1815dfb97: add ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1815dfb99: add ecx, 0x9cbd9866
    *(bytes<0>*)<sym> = t639;

    // 0x1815dfc77: cmp r12, rsi
    *(bytes<0>*)<sym> = v8352;

    // 0x1815dfc88: mov qword ptr [rdi + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t640;
    *(uint8_t*)0x7fff001feebe = t641;
    *(uint8_t*)0x7fff001feebd = t642;
    *(uint8_t*)0x7fff001feebc = t643;
    *(uint8_t*)0x7fff001feebb = t644;
    *(uint8_t*)0x7fff001feeba = t645;
    *(uint8_t*)0x7fff001feeb9 = t646;
    *(uint64_t*)0x7fff001feeb8 = v8296;

    // 0x1815dfcd3: mov qword ptr [r10 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t647;
    *(uint8_t*)0x7fff001feec6 = t648;
    *(uint8_t*)0x7fff001feec5 = t649;
    *(uint8_t*)0x7fff001feec4 = t650;
    *(uint8_t*)0x7fff001feec3 = t651;
    *(uint8_t*)0x7fff001feec2 = t652;
    *(uint8_t*)0x7fff001feec1 = t653;
    *(uint64_t*)0x7fff001feec0 = v8542;

    // 0x1815dfd62: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t654;
    *(uint8_t*)0x7fff001feee6 = t655;
    *(uint8_t*)0x7fff001feee5 = t656;
    *(uint8_t*)0x7fff001feee4 = t657;
    *(uint8_t*)0x7fff001feee3 = t658;
    *(uint8_t*)0x7fff001feee2 = t659;
    *(uint8_t*)0x7fff001feee1 = t660;
    *(uint64_t*)0x7fff001feee0 = v8705;

    // 0x1815dfd8c: mov qword ptr [r11 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t661;
    *(uint8_t*)0x7fff001fef0e = t662;
    *(uint8_t*)0x7fff001fef0d = t663;
    *(uint8_t*)0x7fff001fef0c = t664;
    *(uint8_t*)0x7fff001fef0b = t665;
    *(uint8_t*)0x7fff001fef0a = t666;
    *(uint8_t*)0x7fff001fef09 = t667;
    *(uint64_t*)0x7fff001fef08 = v8792;

    // 0x1815dfe75: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
    *(uint64_t*)0x7fff001fefb0 = v9041;

    // 0x1815dfef6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t675;
    *(uint8_t*)0x7fff001fefde = t676;
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint8_t*)0x7fff001fefd9 = t681;
    *(uint64_t*)0x7fff001fefd8 = v9188;

    // 0x1803dc18e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc1;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc193;

    // 0x1803dc19b: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc1;
    *(uint64_t*)0x7fff001feff8 = 0x1803dc1a0;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t682;
    *(uint8_t*)0x7fff001feff6 = t683;
    *(uint8_t*)0x7fff001feff5 = t684;
    *(uint8_t*)0x7fff001feff4 = t685;
    *(uint8_t*)0x7fff001feff3 = t686;
    *(uint8_t*)0x7fff001feff2 = t687;
    *(uint8_t*)0x7fff001feff1 = t688;
    *(uint64_t*)0x7fff001feff0 = v9337;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t689;
    *(uint8_t*)0x7fff001fefee = t690;
    *(uint8_t*)0x7fff001fefed = t691;
    *(uint8_t*)0x7fff001fefec = t692;
    *(uint8_t*)0x7fff001fefeb = t693;
    *(uint8_t*)0x7fff001fefea = t694;
    *(uint8_t*)0x7fff001fefe9 = t695;
    *(uint64_t*)0x7fff001fefe8 = v9341;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v9361;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9351;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t703;
    *(uint8_t*)0x7fff001fefd6 = t704;
    *(uint8_t*)0x7fff001fefd5 = t705;
    *(uint8_t*)0x7fff001fefd4 = t706;
    *(uint8_t*)0x7fff001fefd3 = t707;
    *(uint8_t*)0x7fff001fefd2 = t708;
    *(uint8_t*)0x7fff001fefd1 = t709;
    *(uint64_t*)0x7fff001fefd0 = v9357;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t710;
    *(uint8_t*)0x7fff001fefce = t711;
    *(uint8_t*)0x7fff001fefcd = t712;
    *(uint8_t*)0x7fff001fefcc = t713;
    *(uint8_t*)0x7fff001fefcb = t714;
    *(uint8_t*)0x7fff001fefca = t715;
    *(uint8_t*)0x7fff001fefc9 = t716;
    *(uint64_t*)0x7fff001fefc8 = v9315;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t717;
    *(uint8_t*)0x7fff001fefc6 = t718;
    *(uint8_t*)0x7fff001fefc5 = t719;
    *(uint8_t*)0x7fff001fefc4 = t720;
    *(uint8_t*)0x7fff001fefc3 = t721;
    *(uint8_t*)0x7fff001fefc2 = t722;
    *(uint8_t*)0x7fff001fefc1 = t723;
    *(uint64_t*)0x7fff001fefc0 = v9371;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t724;
    *(uint8_t*)0x7fff001fefbe = t725;
    *(uint8_t*)0x7fff001fefbd = t726;
    *(uint8_t*)0x7fff001fefbc = t727;
    *(uint8_t*)0x7fff001fefbb = t728;
    *(uint8_t*)0x7fff001fefba = t729;
    *(uint8_t*)0x7fff001fefb9 = t730;
    *(uint64_t*)0x7fff001fefb8 = v9349;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v9497;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v9497;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v9499;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9602;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t738;
    *(uint8_t*)0x7fff001fef86 = t739;
    *(uint8_t*)0x7fff001fef85 = t740;
    *(uint8_t*)0x7fff001fef84 = t741;
    *(uint8_t*)0x7fff001fef83 = t742;
    *(uint8_t*)0x7fff001fef82 = t743;
    *(uint8_t*)0x7fff001fef81 = t744;
    *(uint64_t*)0x7fff001fef80 = v9544;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t745;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t746;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t747;
    *(uint8_t*)0x7fff001fefae = t748;
    *(uint8_t*)0x7fff001fefad = t749;
    *(uint8_t*)0x7fff001fefac = t750;
    *(uint8_t*)0x7fff001fefab = t751;
    *(uint8_t*)0x7fff001fefaa = t752;
    *(uint8_t*)0x7fff001fefa9 = t753;
    *(uint64_t*)0x7fff001fefa8 = v9621;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t755;
    *(uint8_t*)0x7fff001fefa6 = t756;
    *(uint8_t*)0x7fff001fefa5 = t757;
    *(uint8_t*)0x7fff001fefa4 = t758;
    *(uint8_t*)0x7fff001fefa3 = t759;
    *(uint8_t*)0x7fff001fefa2 = t760;
    *(uint8_t*)0x7fff001fefa1 = t761;
    *(uint64_t*)0x7fff001fefa0 = v9343;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x42d739e94c26eb73: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t762;
    *(uint8_t*)0x147b018df2d3b29c = t762;

    // 0x42d739e94c26eb75: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t763;
    *(uint8_t*)0x147b018df2d3b29c = t763;

    // 0x42d739e94c26eb77: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t764;
    *(uint8_t*)0x147b018df2d3b29c = t764;

    // 0x42d739e94c26eb79: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t765;
    *(uint8_t*)0x147b018df2d3b29c = t765;

    // 0x42d739e94c26eb7b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t766;
    *(uint8_t*)0x147b018df2d3b29c = t766;

    // 0x42d739e94c26eb7d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t767;
    *(uint8_t*)0x147b018df2d3b29c = t767;

    // 0x42d739e94c26eb7f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t768;
    *(uint8_t*)0x147b018df2d3b29c = t768;

    // 0x42d739e94c26eb81: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t769;
    *(uint8_t*)0x147b018df2d3b29c = t769;

    // 0x42d739e94c26eb83: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t770;
    *(uint8_t*)0x147b018df2d3b29c = t770;

    // 0x42d739e94c26eb85: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t771;
    *(uint8_t*)0x147b018df2d3b29c = t771;

    // 0x42d739e94c26eb87: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t772;
    *(uint8_t*)0x147b018df2d3b29c = t772;

    // 0x42d739e94c26eb89: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t773;
    *(uint8_t*)0x147b018df2d3b29c = t773;

    // 0x42d739e94c26eb8b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t774;
    *(uint8_t*)0x147b018df2d3b29c = t774;

    // 0x42d739e94c26eb8d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t775;
    *(uint8_t*)0x147b018df2d3b29c = t775;

    // 0x42d739e94c26eb8f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t776;
    *(uint8_t*)0x147b018df2d3b29c = t776;

    // 0x42d739e94c26eb91: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t777;
    *(uint8_t*)0x147b018df2d3b29c = t777;

    // 0x42d739e94c26eb93: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t778;
    *(uint8_t*)0x147b018df2d3b29c = t778;

    // 0x42d739e94c26eb95: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t779;
    *(uint8_t*)0x147b018df2d3b29c = t779;

    // 0x42d739e94c26eb97: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t780;
    *(uint8_t*)0x147b018df2d3b29c = t780;

    // 0x42d739e94c26eb99: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t781;
    *(uint8_t*)0x147b018df2d3b29c = t781;

    // 0x42d739e94c26eb9b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t782;
    *(uint8_t*)0x147b018df2d3b29c = t782;

    // 0x42d739e94c26eb9d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t783;
    *(uint8_t*)0x147b018df2d3b29c = t783;

    // 0x42d739e94c26eb9f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t784;
    *(uint8_t*)0x147b018df2d3b29c = t784;

    // 0x42d739e94c26eba1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t785;
    *(uint8_t*)0x147b018df2d3b29c = t785;

    // 0x42d739e94c26eba3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t786;
    *(uint8_t*)0x147b018df2d3b29c = t786;

    // 0x42d739e94c26eba5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t787;
    *(uint8_t*)0x147b018df2d3b29c = t787;

    // 0x42d739e94c26eba7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t788;
    *(uint8_t*)0x147b018df2d3b29c = t788;

    // 0x42d739e94c26eba9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t789;
    *(uint8_t*)0x147b018df2d3b29c = t789;

    // 0x42d739e94c26ebab: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t790;
    *(uint8_t*)0x147b018df2d3b29c = t790;

    // 0x42d739e94c26ebad: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t791;
    *(uint8_t*)0x147b018df2d3b29c = t791;

    // 0x42d739e94c26ebaf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t792;
    *(uint8_t*)0x147b018df2d3b29c = t792;

    // 0x42d739e94c26ebb1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t793;
    *(uint8_t*)0x147b018df2d3b29c = t793;

    // 0x42d739e94c26ebb3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t794;
    *(uint8_t*)0x147b018df2d3b29c = t794;

    // 0x42d739e94c26ebb5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t795;
    *(uint8_t*)0x147b018df2d3b29c = t795;

    // 0x42d739e94c26ebb7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t796;
    *(uint8_t*)0x147b018df2d3b29c = t796;

    // 0x42d739e94c26ebb9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t797;
    *(uint8_t*)0x147b018df2d3b29c = t797;

    // 0x42d739e94c26ebbb: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t798;
    *(uint8_t*)0x147b018df2d3b29c = t798;

    // 0x42d739e94c26ebbd: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t799;
    *(uint8_t*)0x147b018df2d3b29c = t799;

    // 0x42d739e94c26ebbf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t800;
    *(uint8_t*)0x147b018df2d3b29c = t800;

    // 0x42d739e94c26ebc1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t801;
    *(uint8_t*)0x147b018df2d3b29c = t801;

    // 0x42d739e94c26ebc3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t802;
    *(uint8_t*)0x147b018df2d3b29c = t802;

    // 0x42d739e94c26ebc5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t803;
    *(uint8_t*)0x147b018df2d3b29c = t803;

    // 0x42d739e94c26ebc7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t804;
    *(uint8_t*)0x147b018df2d3b29c = t804;
```
