# Devirtualized pseudocode — chain bdll_1804077ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804077ac` |
| seed | `0x82cd6a26da83fb5` |
| insns_emulated | `4000` |
| expected_insns | `1312` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0efde227d693c86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1242 |
| raw mem_writes | 6827 |
| stmts after lifting | 2995 |
| constant-only writes before fold | 1710 |
| constant-only writes after fold  | 1710 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 962 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x5443b40fa5e11d8e
   rcx = 0x86af2391b88e1fd1
   rdx = 0x4000
   r12 = 0x135802e91be92f32
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xb0efde227d693c88
```

## CSE common sub-expressions

```
    t1 = (v3256 - v3054)
    t2 = (v3216 + v3258)
    t3 = (v3237 + v3054)
    t4 = (v3300 - v3293)
    t5 = (v3323 + v3315)
    t6 = (v3293 + v3054)
    t7 = (v3375 - v3368)
    t8 = (v3385 + v3377)
    t9 = (v3368 + v3054)
   t10 = (v3458 - v2846)
   t11 = (v3470 + v3460)
   t12 = (v3485 + v3477)
   t13 = (v3518 - v3497)
   t14 = (v3545 + v3537)
   t15 = (v3566 - v3557)
   t16 = (v3576 + v3568)
   t17 = (v3497 + v2846)
   t18 = (v3679 + v3460)
   t19 = (v3694 + v3686)
   t20 = (v3717 - v3704)
   t21 = (v3733 + v3725)
   t22 = (v3704 + v2846)
   t23 = zext<?>(v3785)
   t24 = zext<?>(v3788)
   t25 = zext<?>(v3954)
   t26 = zext<?>(v3965)
   t27 = (v3564 >> 0x17)
   t28 = zext<?>(v3980)
   t29 = zext<?>(v3983)
   t30 = concat(0x0, (((~(v4007) & ~(v4011)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4114)
   t32 = (v4117 << 0x17)
   t33 = (v3966 | v4121)
   t34 = zext<?>(v4144)
   t35 = (v4156 >> 0x2e)
   t36 = zext<?>(v4172)
   t37 = concat(0x0, ((v4193 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4197)
   t39 = concat(0x0, (((~(v4214) & ~(v4218)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4222)
   t41 = zext<?>(v4230)
   t42 = (v4128 & v4239)
   t43 = (v4241 + v3216)
   t44 = (v4231 << 0x2e)
   t45 = (v4248 + v4256)
   t46 = (v4538 - v4531)
   t47 = (v4548 + v4540)
   t48 = (v4569 * v3056)
   t49 = zext<?>(v4604)
   t50 = zext<?>(v4607)
   t51 = (v4615 >> 0x17)
   t52 = concat(0x0, (((~(v4633) & ~(v4637)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4641)
   t54 = zext<?>(v4650)
   t55 = zext<?>(v4659)
   t56 = (v4651 << 0x17)
   t57 = (v4608 | v4667)
   t58 = (v4600 >> 0x2e)
   t59 = zext<?>(v4688)
   t60 = concat(0x0, (((~(v4706) & ~(v4710)) == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((v4726 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4730)
   t63 = zext<?>(v4738)
   t64 = zext<?>(v4746)
   t65 = (v4674 & v4755)
   t66 = (v4594 + v4531)
   t67 = (v4757 - v4764)
   t68 = (v4780 + v4772)
   t69 = (v4747 << 0x2e)
   t70 = (v4782 + v4790)
   t71 = (v4805 + v4764)
   t72 = (v5381 ^ v5377)
   t73 = (v5383 * v5377)
   t74 = (v5394 >> 0x3c)
   t75 = (v5403 >> 0x20)
   t76 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t77 = (v5412 ^ v5390)
   t78 = (v5430 ^ v5428)
   t79 = (v5432 * v5428)
   t80 = (v5443 >> 0x3c)
   t81 = (v5452 >> 0x20)
   t82 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t83 = (v5426 * v5377)
   t84 = (v5461 ^ v5439)
   t85 = (v5472 * v5428)
   t86 = (v5485 ^ v5483)
   t87 = (v5487 * v5483)
   t88 = (v5498 >> 0x3c)
   t89 = (v5507 >> 0x20)
   t90 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t91 = (v5516 ^ v5494)
   t92 = (v5523 * v5483)
   t93 = (v5468 ^ v5479)
   t94 = (v5552 + v5534)
   t95 = (v5530 ^ v5479)
   t96 = concat(0xf59f65522b19e1, ((v5577 == 1) ? 0x1 : 0x0))
   t97 = (v5587 ^ v5585)
   t98 = (v5589 * v5585)
   t99 = (v5600 >> 0x3c)
  t100 = (v5609 >> 0x20)
  t101 = (v5611 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
  t102 = (v5618 ^ v5596)
  t103 = (v5638 * v5585)
  t104 = (v5645 ^ v5479)
  t105 = concat(0x0, ((v5671 == 1) ? 0x1 : 0x0))
  t106 = (v5684 ^ v5682)
  t107 = (v5686 * v5682)
  t108 = (v5697 >> 0x3c)
  t109 = (v5706 >> 0x20)
  t110 = (v5708 >> (zext<64>(extract<7:0>(v5699)) & 0x3f))
  t111 = (v5715 ^ v5693)
  t112 = (v5737 * v5682)
  t113 = (v5744 ^ v5479)
  t114 = zext<?>(v5755)
  t115 = concat(extract<63:8>(v5756), (((v5671 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0)))
  t116 = concat(0x0, ((v5773 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5787)
  t118 = zext<?>(v5790)
  t119 = (v5791 * v5554)
  t120 = (v5943 - v5840)
  t121 = (v5945 + 0x6af)
  t122 = (v5961 + v5840)
  t123 = (v6315 - v6307)
  t124 = (v6325 + v6317)
  t125 = (v6558 - v6339)
  t126 = (v6771 - v6339)
  t127 = (v6773 - v6581)
  t128 = (v6793 ^ v6789)
  t129 = (v6795 * v6789)
  t130 = (v6806 >> 0x3c)
  t131 = (v6815 >> 0x20)
  t132 = (v6817 >> (zext<64>(extract<7:0>(v6808)) & 0x3f))
  t133 = (v6831 + v6781)
  t134 = (v6824 ^ v6802)
  t135 = (v6841 * v6789)
  t136 = (v6854 ^ v6852)
  t137 = (v6856 * v6852)
  t138 = (v6867 >> 0x3c)
  t139 = (v6876 >> 0x20)
  t140 = (v6878 >> (zext<64>(extract<7:0>(v6869)) & 0x3f))
  t141 = (v6885 ^ v6863)
  t142 = (v6892 * v6852)
  t143 = (v6918 + v6339)
  t144 = (v6928 - v6920)
  t145 = (v6848 ^ v6899)
  t146 = concat(0x0, ((v6977 == 1) ? 0x1 : 0x0))
  t147 = (v6990 ^ v6988)
  t148 = (v6992 * v6988)
  t149 = (v7003 >> 0x3c)
  t150 = (v7012 >> 0x20)
  t151 = (v7014 >> (zext<64>(extract<7:0>(v7005)) & 0x3f))
  t152 = (v7021 ^ v6999)
  t153 = (v7028 * v6988)
  t154 = (v7035 ^ v6899)
  t155 = concat(0x0, ((v7061 == 1) ? 0x1 : 0x0))
  t156 = (v7074 ^ v7072)
  t157 = (v7076 * v7072)
  t158 = (v7087 >> 0x3c)
  t159 = (v7096 >> 0x20)
  t160 = (v7098 >> (zext<64>(extract<7:0>(v7089)) & 0x3f))
  t161 = (v7105 ^ v7083)
  t162 = (v7118 * v7072)
  t163 = (v7125 ^ v6899)
  t164 = concat(0x0, ((v7151 == 1) ? 0x1 : 0x0))
  t165 = (v7196 ^ v7194)
  t166 = (v7198 * v7194)
  t167 = (v7209 >> 0x3c)
  t168 = (v7218 >> 0x20)
  t169 = (v7220 >> (zext<64>(extract<7:0>(v7211)) & 0x3f))
  t170 = (v7227 ^ v7205)
  t171 = (v7240 * v7194)
  t172 = (v7247 ^ v6899)
  t173 = (v7269 - v6339)
  t174 = (v7271 - v6581)
  t175 = (v7303 + v7295)
  t176 = (v6920 + v2792)
  t177 = (v7329 + v7321)
  t178 = zext<?>(v7339)
  t179 = concat(extract<63:8>(v7340), (((v7061 == 1) ? 0x1 : 0x0) & v6985))
  t180 = zext<?>(v7349)
  t181 = zext<?>(v7360)
  t182 = (v7602 - v7595)
  t183 = (v7612 + v7604)
  t184 = (v7674 - v7667)
  t185 = (v7684 + v7676)
  t186 = (v7740 & v7738)
  t187 = (v7742 + v7742)
  t188 = (v7738 + v6791)
  t189 = (v7757 - v7749)
  t190 = (v7761 & v7771)
  t191 = (v7763 & v7771)
  t192 = (v7813 >> 0x27)
  t193 = (v7759 >> 0x26)
  t194 = zext<?>(v7829)
  t195 = concat(0x0, (((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7854)
  t197 = zext<?>(v7957)
  t198 = zext<?>(v7966)
  t199 = zext<?>(v7975)
  t200 = (v7976 << 0x27)
  t201 = (v7984 | v7780)
  t202 = (v7998 - v7991)
  t203 = zext<?>(v8199)
  t204 = concat(extract<63:8>(v8202), (((v7151 == 1) ? 0x1 : 0x0) & v7367))
  t205 = zext<?>(v8261)
  t206 = zext<?>(v8349)
  t207 = -(v8350)
  t208 = (v8362 + v8350)
  t209 = -(v8405)
  t210 = (v8423 - v8405)
  t211 = (v8430 - v8417)
  t212 = (v8446 + v8438)
  t213 = (v8456 + v8417)
  t214 = (v8405 + v8460)
  t215 = -(v8460)
  t216 = zext<?>(v8573)
  t217 = zext<?>(v8576)
  t218 = zext<?>(v8584)
  t219 = zext<?>(v8601)
  t220 = concat(extract<63:8>(v8602), (((v5773 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0)))
  t221 = zext<?>(v8612)
  t222 = zext<?>(v8615)
  t223 = zext<?>(v8618)
  t224 = (v8659 + v5534)
  t225 = zext<?>(v8698)
  t226 = zext<?>(v8701)
  t227 = zext<?>(v8710)
  t228 = zext<?>(v8715)
  t229 = (v8667 >> 0x20)
  t230 = zext<?>(v8749)
  t231 = zext<?>(v8758)
  t232 = zext<?>(v8763)
  t233 = (v8774 + v7251)
  t234 = zext<?>(v8870)
  t235 = zext<?>(v8894)
  t236 = zext<?>(v8903)
  t237 = zext<?>(v8929)
  t238 = zext<?>(v8932)
  t239 = zext<?>(v8941)
  t240 = (v8782 >> 0x20)
  t241 = zext<?>(v9021)
  t242 = zext<?>(v9295)
  t243 = zext<?>(v9317)
  t244 = zext<?>(v9333)
  t245 = zext<?>(v9342)
  t246 = zext<?>(v9351)
  t247 = zext<?>(v9360)
  t248 = zext<?>(v9418)
  t249 = (v9614 + v7383)
  t250 = (v9630 + v9622)
  t251 = (v9832 * v9830)
  t252 = (v9838 >> 0x20)
  t253 = (v9847 >> 0x3c)
  t254 = (v9840 >> (zext<64>(extract<7:0>(v9849)) & 0x3f))
  t255 = (v9856 ^ v9834)
  t256 = (v9865 * v9830)
  t257 = (v9872 ^ v9694)
  t258 = (v9911 * v9876)
  t259 = (v9917 ^ v9913)
  t260 = (v9890 << (zext<64>(extract<7:0>(v9919)) & 0x3f))
  t261 = (v9949 * v9876)
  t262 = (v9955 ^ v9824)
  t263 = (v9957 ^ v9951)
  t264 = (v9971 * v9876)
  t265 = (v9977 - v9973)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2054)
  t309 = extract<55:48>(v2054)
  t310 = extract<47:40>(v2054)
  t311 = extract<39:32>(v2054)
  t312 = extract<31:24>(v2054)
  t313 = extract<23:16>(v2054)
  t314 = extract<15:8>(v2054)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2247)
  t323 = extract<55:48>(v2247)
  t324 = extract<47:40>(v2247)
  t325 = extract<39:32>(v2247)
  t326 = extract<31:24>(v2247)
  t327 = extract<23:16>(v2247)
  t328 = extract<15:8>(v2247)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2053)
  t337 = extract<55:48>(v2053)
  t338 = extract<47:40>(v2053)
  t339 = extract<39:32>(v2053)
  t340 = extract<31:24>(v2053)
  t341 = extract<23:16>(v2053)
  t342 = extract<15:8>(v2053)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2805)
  t351 = extract<55:48>(v2805)
  t352 = extract<47:40>(v2805)
  t353 = extract<39:32>(v2805)
  t354 = extract<31:24>(v2805)
  t355 = extract<23:16>(v2805)
  t356 = extract<15:8>(v2805)
  t357 = extract<63:56>(v2818)
  t358 = extract<55:48>(v2818)
  t359 = extract<47:40>(v2818)
  t360 = extract<39:32>(v2818)
  t361 = extract<31:24>(v2818)
  t362 = extract<23:16>(v2818)
  t363 = extract<15:8>(v2818)
  t364 = extract<63:56>(v2963)
  t365 = extract<55:48>(v2963)
  t366 = extract<47:40>(v2963)
  t367 = extract<39:32>(v2963)
  t368 = extract<31:24>(v2963)
  t369 = extract<23:16>(v2963)
  t370 = extract<15:8>(v2963)
  t371 = extract<63:56>(v2976)
  t372 = extract<55:48>(v2976)
  t373 = extract<47:40>(v2976)
  t374 = extract<39:32>(v2976)
  t375 = extract<31:24>(v2976)
  t376 = extract<23:16>(v2976)
  t377 = extract<15:8>(v2976)
  t378 = extract<63:56>(v2989)
  t379 = extract<55:48>(v2989)
  t380 = extract<47:40>(v2989)
  t381 = extract<39:32>(v2989)
  t382 = extract<31:24>(v2989)
  t383 = extract<23:16>(v2989)
  t384 = extract<15:8>(v2989)
  t385 = extract<63:56>(v3015)
  t386 = extract<55:48>(v3015)
  t387 = extract<47:40>(v3015)
  t388 = extract<39:32>(v3015)
  t389 = extract<31:24>(v3015)
  t390 = extract<23:16>(v3015)
  t391 = extract<15:8>(v3015)
  t392 = extract<63:56>(v3028)
  t393 = extract<55:48>(v3028)
  t394 = extract<47:40>(v3028)
  t395 = extract<39:32>(v3028)
  t396 = extract<31:24>(v3028)
  t397 = extract<23:16>(v3028)
  t398 = extract<15:8>(v3028)
  t399 = extract<63:56>(v3056)
  t400 = extract<55:48>(v3056)
  t401 = extract<47:40>(v3056)
  t402 = extract<39:32>(v3056)
  t403 = extract<31:24>(v3056)
  t404 = extract<23:16>(v3056)
  t405 = extract<15:8>(v3056)
  t406 = extract<63:56>(v3095)
  t407 = extract<55:48>(v3095)
  t408 = extract<47:40>(v3095)
  t409 = extract<39:32>(v3095)
  t410 = extract<31:24>(v3095)
  t411 = extract<23:16>(v3095)
  t412 = extract<15:8>(v3095)
  t413 = extract<63:56>(v3258)
  t414 = extract<55:48>(v3258)
  t415 = extract<47:40>(v3258)
  t416 = extract<39:32>(v3258)
  t417 = extract<31:24>(v3258)
  t418 = extract<23:16>(v3258)
  t419 = extract<15:8>(v3258)
  t420 = extract<63:56>(v3054)
  t421 = extract<55:48>(v3054)
  t422 = extract<47:40>(v3054)
  t423 = extract<39:32>(v3054)
  t424 = extract<31:24>(v3054)
  t425 = extract<23:16>(v3054)
  t426 = extract<15:8>(v3054)
  t427 = extract<63:56>(v3406)
  t428 = extract<55:48>(v3406)
  t429 = extract<47:40>(v3406)
  t430 = extract<39:32>(v3406)
  t431 = extract<31:24>(v3406)
  t432 = extract<23:16>(v3406)
  t433 = extract<15:8>(v3406)
  t434 = extract<31:0>(v3564)
  t435 = (v3785 & 0x7fffff)
  t436 = extract<31:24>(v3788)
  t437 = extract<23:16>(v3788)
  t438 = extract<15:8>(v3788)
  t439 = extract<7:0>(v3788)
  t440 = (v3954 & 0x7fffff)
  t441 = extract<31:0>(v3973)
  t442 = (v3980 & 0x7fffff)
  t443 = extract<31:24>(v3983)
  t444 = extract<23:16>(v3983)
  t445 = extract<15:8>(v3983)
  t446 = extract<7:0>(v3983)
  t447 = -(v3965)
  t448 = extract<31:0>((v4013 + v3973))
  t449 = (v4114 & 0x7fffff)
  t450 = extract<31:0>(v4158)
  t451 = (extract<31:0>(v4195) & extract<31:0>(v4013))
  t452 = -(v4144)
  t453 = (extract<31:0>(v4220) | v4197)
  t454 = (v4222 + v4172)
  t455 = extract<31:0>((v4600 + v4154))
  t456 = (v4604 & 0x7fffff)
  t457 = (v3788 - v4607)
  t458 = (extract<31:0>(v4617) + extract<31:0>(v4639))
  t459 = (extract<31:0>(v3973) + v4641)
  t460 = (0x7fffff & v4650)
  t461 = (extract<31:0>(v4681) + extract<31:0>(v4158))
  t462 = (v3983 - v4659)
  t463 = (v4641 & 0x7fffff)
  t464 = (extract<31:0>(v4728) & extract<31:0>(v4639))
  t465 = (v4730 | extract<31:0>(v4712))
  t466 = (v4738 + v4688)
  t467 = extract<63:56>(v5534)
  t468 = extract<55:48>(v5534)
  t469 = extract<47:40>(v5534)
  t470 = extract<39:32>(v5534)
  t471 = extract<31:24>(v5534)
  t472 = extract<23:16>(v5534)
  t473 = extract<15:8>(v5534)
  t474 = (v5562 - v5569)
  t475 = (v5649 - v5656)
  t476 = ((v5671 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v5673)
  t478 = extract<63:56>(v4819)
  t479 = extract<55:48>(v4819)
  t480 = extract<47:40>(v4819)
  t481 = extract<39:32>(v4819)
  t482 = extract<31:24>(v4819)
  t483 = extract<23:16>(v4819)
  t484 = extract<15:8>(v4819)
  t485 = (v5748 - v5765)
  t486 = extract<31:0>(v5777)
  t487 = (((v5671 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v5786)
  t489 = (v5787 & extract<31:0>(v5777))
  t490 = (v6955 - v6962)
  t491 = extract<31:0>(v6979)
  t492 = (v7039 - v7046)
  t493 = ((v7061 == 1) ? 0x1 : 0x0)
  t494 = extract<31:0>(v7063)
  t495 = (v7129 - v7136)
  t496 = ((v7151 == 1) ? 0x1 : 0x0)
  t497 = extract<31:0>(v7185)
  t498 = extract<63:56>(v7251)
  t499 = extract<55:48>(v7251)
  t500 = extract<47:40>(v7251)
  t501 = extract<39:32>(v7251)
  t502 = extract<31:24>(v7251)
  t503 = extract<23:16>(v7251)
  t504 = extract<15:8>(v7251)
  t505 = (((v7061 == 1) ? 0x1 : 0x0) & v6985)
  t506 = zext<?>(v7359)
  t507 = extract<31:24>(v7360)
  t508 = extract<23:16>(v7360)
  t509 = extract<15:8>(v7360)
  t510 = (extract<31:0>(v7822) & 0xe901a)
  t511 = (v7780 - v7773)
  t512 = (extract<31:0>(v7852) | v7829)
  t513 = (v7773 - v7738)
  t514 = extract<63:56>(v7383)
  t515 = extract<55:48>(v7383)
  t516 = extract<47:40>(v7383)
  t517 = extract<39:32>(v7383)
  t518 = extract<31:24>(v7383)
  t519 = extract<23:16>(v7383)
  t520 = extract<15:8>(v7383)
  t521 = extract<63:56>(v7583)
  t522 = extract<55:48>(v7583)
  t523 = extract<47:40>(v7583)
  t524 = extract<39:32>(v7583)
  t525 = extract<31:24>(v7583)
  t526 = extract<23:16>(v7583)
  t527 = extract<15:8>(v7583)
  t528 = extract<63:56>(v7730)
  t529 = extract<55:48>(v7730)
  t530 = extract<47:40>(v7730)
  t531 = extract<39:32>(v7730)
  t532 = extract<31:24>(v7730)
  t533 = extract<23:16>(v7730)
  t534 = extract<15:8>(v7730)
  t535 = (extract<31:0>(v7815) + zext<?>(v7864))
  t536 = (v7957 - v7854)
  t537 = (v7966 + 0x7480d)
  t538 = extract<63:56>(v8012)
  t539 = extract<55:48>(v8012)
  t540 = extract<47:40>(v8012)
  t541 = extract<39:32>(v8012)
  t542 = extract<31:24>(v8012)
  t543 = extract<23:16>(v8012)
  t544 = extract<15:8>(v8012)
  t545 = extract<63:56>(v8049)
  t546 = extract<55:48>(v8049)
  t547 = extract<47:40>(v8049)
  t548 = extract<39:32>(v8049)
  t549 = extract<31:24>(v8049)
  t550 = extract<23:16>(v8049)
  t551 = extract<15:8>(v8049)
  t552 = extract<63:56>(v8119)
  t553 = extract<55:48>(v8119)
  t554 = extract<47:40>(v8119)
  t555 = extract<39:32>(v8119)
  t556 = extract<31:24>(v8119)
  t557 = extract<23:16>(v8119)
  t558 = extract<15:8>(v8119)
  t559 = extract<63:56>(v8154)
  t560 = extract<55:48>(v8154)
  t561 = extract<47:40>(v8154)
  t562 = extract<39:32>(v8154)
  t563 = extract<31:24>(v8154)
  t564 = extract<23:16>(v8154)
  t565 = extract<15:8>(v8154)
  t566 = (((v7151 == 1) ? 0x1 : 0x0) & v7367)
  t567 = zext<?>(v8260)
  t568 = extract<31:0>(v8031)
  t569 = extract<63:56>(v8366)
  t570 = extract<55:48>(v8366)
  t571 = extract<47:40>(v8366)
  t572 = extract<39:32>(v8366)
  t573 = extract<31:24>(v8366)
  t574 = extract<23:16>(v8366)
  t575 = extract<15:8>(v8366)
  t576 = extract<63:56>(v8488)
  t577 = extract<55:48>(v8488)
  t578 = extract<47:40>(v8488)
  t579 = extract<39:32>(v8488)
  t580 = extract<31:24>(v8488)
  t581 = extract<23:16>(v8488)
  t582 = extract<15:8>(v8488)
  t583 = (v8573 & v8199)
  t584 = (((v5773 == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))
  t585 = zext<?>(v8611)
  t586 = (v8615 & v8612)
  t587 = extract<31:0>(v8667)
  t588 = (v8698 - 0x8039f139)
  t589 = (v8701 * v8618)
  t590 = (v8710 + 0x8039f139)
  t591 = extract<63:56>(v8716)
  t592 = extract<55:48>(v8716)
  t593 = extract<47:40>(v8716)
  t594 = extract<39:32>(v8716)
  t595 = extract<31:24>(v8715)
  t596 = extract<23:16>(v8715)
  t597 = extract<15:8>(v8715)
  t598 = (extract<31:0>(v8742) - 0x1)
  t599 = (v8749 * v8618)
  t600 = (v8758 + 0x1)
  t601 = extract<63:56>(v8764)
  t602 = extract<55:48>(v8764)
  t603 = extract<47:40>(v8764)
  t604 = extract<39:32>(v8764)
  t605 = extract<31:24>(v8763)
  t606 = extract<23:16>(v8763)
  t607 = extract<15:8>(v8763)
  t608 = (0x1067127f - v8763)
  t609 = (0x8040916c - v8763)
  t610 = (v8894 - v8870)
  t611 = extract<63:56>(v8879)
  t612 = extract<55:48>(v8879)
  t613 = extract<47:40>(v8879)
  t614 = extract<39:32>(v8879)
  t615 = extract<31:24>(v8870)
  t616 = extract<23:16>(v8870)
  t617 = extract<15:8>(v8870)
  t618 = extract<31:0>(v8782)
  t619 = (v8929 - v8763)
  t620 = (v8932 - v8870)
  t621 = (extract<31:0>(v9014) - 0x803c908e)
  t622 = (0x665329aa - v8715)
  t623 = (0x90da0cf8 - v8715)
  t624 = (0x6dc21cbd - v8715)
  t625 = (v8715 + v9295)
  t626 = (v9317 - v9295)
  t627 = (v9333 - v9295)
  t628 = extract<31:24>(v9342)
  t629 = extract<23:16>(v9342)
  t630 = extract<15:8>(v9342)
  t631 = (v8763 + v8870)
  t632 = extract<31:24>(v9418)
  t633 = extract<23:16>(v9418)
  t634 = extract<15:8>(v9418)
  t635 = extract<7:0>(v9418)
  t636 = extract<63:56>(v9688)
  t637 = extract<55:48>(v9688)
  t638 = extract<47:40>(v9688)
  t639 = extract<39:32>(v9688)
  t640 = extract<31:24>(v9688)
  t641 = extract<23:16>(v9688)
  t642 = extract<15:8>(v9688)
  t643 = extract<63:56>(v9692)
  t644 = extract<55:48>(v9692)
  t645 = extract<47:40>(v9692)
  t646 = extract<39:32>(v9692)
  t647 = extract<31:24>(v9692)
  t648 = extract<23:16>(v9692)
  t649 = extract<15:8>(v9692)
  t650 = extract<63:56>(v9708)
  t651 = extract<55:48>(v9708)
  t652 = extract<47:40>(v9708)
  t653 = extract<39:32>(v9708)
  t654 = extract<31:24>(v9708)
  t655 = extract<23:16>(v9708)
  t656 = extract<15:8>(v9708)
  t657 = extract<63:56>(v9666)
  t658 = extract<55:48>(v9666)
  t659 = extract<47:40>(v9666)
  t660 = extract<39:32>(v9666)
  t661 = extract<31:24>(v9666)
  t662 = extract<23:16>(v9666)
  t663 = extract<15:8>(v9666)
  t664 = extract<63:56>(v9700)
  t665 = extract<55:48>(v9700)
  t666 = extract<47:40>(v9700)
  t667 = extract<39:32>(v9700)
  t668 = extract<31:24>(v9700)
  t669 = extract<23:16>(v9700)
  t670 = extract<15:8>(v9700)
  t671 = extract<7:0>(v9973)
  t672 = (0x2 * extract<7:0>(v9973))
  t673 = (0x3 * extract<7:0>(v9973))
  t674 = (0x4 * extract<7:0>(v9973))
  t675 = (0x5 * extract<7:0>(v9973))
  t676 = (0x6 * extract<7:0>(v9973))
  t677 = (0x7 * extract<7:0>(v9973))
  t678 = (0x8 * extract<7:0>(v9973))
  t679 = (0x9 * extract<7:0>(v9973))
  t680 = (0xa * extract<7:0>(v9973))
  t681 = (0xb * extract<7:0>(v9973))
  t682 = (0xc * extract<7:0>(v9973))
  t683 = (0xd * extract<7:0>(v9973))
  t684 = (0xe * extract<7:0>(v9973))
  t685 = (0xf * extract<7:0>(v9973))
  t686 = (0x10 * extract<7:0>(v9973))
  t687 = (0x11 * extract<7:0>(v9973))
  t688 = (0x12 * extract<7:0>(v9973))
  t689 = (0x13 * extract<7:0>(v9973))
  t690 = (0x14 * extract<7:0>(v9973))
  t691 = (0x15 * extract<7:0>(v9973))
  t692 = (0x16 * extract<7:0>(v9973))
  t693 = (0x17 * extract<7:0>(v9973))
  t694 = (0x18 * extract<7:0>(v9973))
  t695 = (0x19 * extract<7:0>(v9973))
  t696 = (0x1a * extract<7:0>(v9973))
  t697 = (0x1b * extract<7:0>(v9973))
  t698 = (0x1c * extract<7:0>(v9973))
  t699 = (0x1d * extract<7:0>(v9973))
  t700 = (0x1e * extract<7:0>(v9973))
  t701 = (0x1f * extract<7:0>(v9973))
  t702 = (0x20 * extract<7:0>(v9973))
  t703 = (0x21 * extract<7:0>(v9973))
  t704 = (0x22 * extract<7:0>(v9973))
  t705 = (0x23 * extract<7:0>(v9973))
  t706 = (0x24 * extract<7:0>(v9973))
  t707 = (0x25 * extract<7:0>(v9973))
  t708 = (0x26 * extract<7:0>(v9973))
  t709 = (0x27 * extract<7:0>(v9973))
  t710 = (0x28 * extract<7:0>(v9973))
  t711 = (0x29 * extract<7:0>(v9973))
  t712 = (0x2a * extract<7:0>(v9973))
  t713 = (0x2b * extract<7:0>(v9973))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180035f6b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804d03fc: mov rbp, rsp
    rbp = v2770;

    // 0x1804d0406: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804d040e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1804d041a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804d0426: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x1804d0432: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1804d0441: mov rax, r13
    rax = v2846;

    // 0x1804d0444: sub rax, r10
    rax = v2848;

    // 0x1804d0447: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1804d049a: or rdi, rbx
    rdi = v2877;

    // 0x1804d04a5: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1804d04b1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1804d04c0: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1804d04cc: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1804d04d8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1804d04e7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1804d0505: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1804d050d: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1804d0537: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1804d054a: mov rax, r10
    rax = v2844;

    // 0x1804d056d: or rax, rcx
    rax = v3132;

    // 0x1804d0570: mov rcx, r13
    rcx = v2846;

    // 0x1804d05b1: mov rdx, r13
    rdx = v2846;

    // 0x1804d05b4: sub rdx, r8
    rdx = t1;

    // 0x1804d05b7: add rsi, rdx
    rsi = t2;

    // 0x1804d05be: lea rcx, [rax + r8]
    rcx = t3;

    // 0x1804d05d3: mov rcx, rdx
    rcx = v3258;

    // 0x1804d05d6: mov r10, rdx
    r10 = v3258;

    // 0x1804d05dd: sub rcx, rax
    rcx = t4;

    // 0x1804d05ea: add rdx, rcx
    rdx = t5;

    // 0x1804d05f1: add rax, r8
    rax = t6;

    // 0x1804d05f4: add rax, rdx
    rax = v3337;

    // 0x1804d0612: mov rax, r10
    rax = v3302;

    // 0x1804d0615: sub rax, rdx
    rax = t7;

    // 0x1804d0622: add rcx, rax
    rcx = t8;

    // 0x1804d0629: add rdx, r8
    rdx = t9;

    // 0x1804d0634: add rcx, rdx
    rcx = v3406;

    // 0x1804d0645: mov rax, r8
    rax = v3054;

    // 0x1804d0648: sub rax, r13
    rax = t10;

    // 0x1804d0658: add rdx, rax
    rdx = t11;

    // 0x1804d0665: add rcx, rdx
    rcx = t12;

    // 0x1804d0668: mov r10, qword ptr [rbp - 0x50]
    r10 = v2898;

    // 0x1804d066c: imul rcx, r10
    rcx = v3487;

    // 0x1804d068a: sub rdx, rcx
    rdx = t13;

    // 0x1804d0697: add rsi, rdx
    rsi = t14;

    // 0x1804d06a7: mov r11, qword ptr [rbp - 0x48]
    r11 = v2989;

    // 0x1804d06ab: mov rdi, r11
    rdi = v3564;

    // 0x1804d06ae: sub rdi, rdx
    rdi = t15;

    // 0x1804d06bb: add r8, rdi
    r8 = t16;

    // 0x1804d06cf: add rdi, r8
    rdi = v3588;

    // 0x1804d06d2: add rcx, r13
    rcx = t17;

    // 0x1804d0711: add rdx, rax
    rdx = t18;

    // 0x1804d071e: add r14, rdx
    r14 = t19;

    // 0x1804d0721: imul r14, r10
    r14 = v3696;

    // 0x1804d0735: sub rax, r14
    rax = t20;

    // 0x1804d0742: add rdx, rax
    rdx = t21;

    // 0x1804d0751: add r14, r13
    r14 = t22;

    // 0x1804d0764: mov eax, r11d
    rax = t23;

    // 0x1804d0767: and eax, ecx
    rax = t24;

    // 0x1804d0795: mov r12, r8
    r12 = v3758;

    // 0x1804d07d4: add eax, r11d
    rax = t25;

    // 0x1804d07dd: and eax, r9d
    rax = t26;

    // 0x1804d07e0: shr r11, 0x17
    r11 = t27;

    // 0x1804d07e4: mov esi, r11d
    rsi = t28;

    // 0x1804d07e7: and esi, r9d
    rsi = t29;

    // 0x1804d07f2: seta r9b
    r9 = t30;

    // 0x1804d082b: lea esi, [r9 + r11]
    rsi = t31;

    // 0x1804d082f: lea edi, [rsi + rdx]
    rdi = t31;

    // 0x1804d0832: mov ebx, edi
    rbx = t31;

    // 0x1804d0834: shl rdi, 0x17
    rdi = t32;

    // 0x1804d0838: or rax, rdi
    rax = t33;

    // 0x1804d0842: and ebx, edi
    rbx = t34;

    // 0x1804d084a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2989;

    // 0x1804d084e: mov r8, r12
    r8 = v4154;

    // 0x1804d0851: shr r8, 0x2e
    r8 = t35;

    // 0x1804d0858: add ecx, r8d
    rcx = t36;

    // 0x1804d0863: sete dil
    rdi = t37;

    // 0x1804d0867: and edi, r9d
    rdi = t38;

    // 0x1804d086e: seta sil
    rsi = t39;

    // 0x1804d0872: or esi, edi
    rsi = t40;

    // 0x1804d0874: add esi, ecx
    rsi = t41;

    // 0x1804d0880: and rax, rcx
    rax = t42;

    // 0x1804d0883: add rax, qword ptr [rbp - 0x20]
    rax = t43;

    // 0x1804d0887: shl rsi, 0x2e
    rsi = t44;

    // 0x1804d088b: add rax, rsi
    rax = t45;

    // 0x1804d088e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2877;

    // 0x1804d0896: add rax, qword ptr [rbp - 0x28]
    rax = v3237;

    // 0x1804d089a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3258;

    // 0x1804d08e0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3768;

    // 0x1804d08f8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3631;

    // 0x1804d091f: imul rcx, rdx
    rcx = v4404;

    // 0x1804d094d: mov r9, qword ptr [rbp - 0x50]
    r9 = v2898;

    // 0x1804d0951: imul rdx, r9
    rdx = v4443;

    // 0x1804d096c: mov rdi, rcx
    rdi = v4519;

    // 0x1804d097c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3406;

    // 0x1804d0980: sub rdx, rax
    rdx = t46;

    // 0x1804d098d: add rcx, rdx
    rcx = t47;

    // 0x1804d09aa: mov r14, rbx
    r14 = v4271;

    // 0x1804d09b5: imul rcx, r9
    rcx = v4550;

    // 0x1804d09b9: mov rdi, r9
    rdi = v4484;

    // 0x1804d09bc: imul rsi, qword ptr [rbp - 0x78]
    rsi = t48;

    // 0x1804d09c1: lea edx, [rsi + r12]
    rdx = t49;

    // 0x1804d09c5: and edx, r10d
    rdx = t50;

    // 0x1804d09c8: mov r9, rsi
    r9 = v4600;

    // 0x1804d09cb: shr r9, 0x17
    r9 = t51;

    // 0x1804d09d4: seta bl
    rbx = t52;

    // 0x1804d09d7: add r9d, ebx
    r9 = t53;

    // 0x1804d09da: add r11d, r9d
    r11 = t54;

    // 0x1804d09dd: and r10d, r11d
    r10 = t55;

    // 0x1804d09e0: shl r11, 0x17
    r11 = t56;

    // 0x1804d09e4: or rdx, r11
    rdx = t57;

    // 0x1804d09e7: shr rsi, 0x2e
    rsi = t58;

    // 0x1804d09eb: add esi, r8d
    rsi = t59;

    // 0x1804d09f5: seta r8b
    r8 = t60;

    // 0x1804d0a03: sete r10b
    r10 = t61;

    // 0x1804d0a07: and r10d, ebx
    r10 = t62;

    // 0x1804d0a0a: or r10d, r8d
    r10 = t63;

    // 0x1804d0a0d: add r10d, esi
    r10 = t64;

    // 0x1804d0a1a: and rdx, rsi
    rdx = t65;

    // 0x1804d0a1d: add rcx, rax
    rcx = t66;

    // 0x1804d0a20: sub rdx, rcx
    rdx = t67;

    // 0x1804d0a2d: add rsi, rdx
    rsi = t68;

    // 0x1804d0a30: shl r10, 0x2e
    r10 = t69;

    // 0x1804d0a34: add rsi, r10
    rsi = t70;

    // 0x1804d0a41: add rax, rcx
    rax = t71;

    // 0x1804d0a48: add rax, rsi
    rax = v4807;

    // 0x1804d0a58: mov r8, qword ptr [rbp - 0x58]
    r8 = v3002;

    // 0x1804d0a5f: mov rcx, r13
    rcx = v4838;

    // 0x1804d0a78: mov r12, rdi
    r12 = v4598;

    // 0x1804d0a7e: imul rdx, rcx
    rdx = v4858;

    // 0x1804d0a9c: mov rdx, r13
    rdx = v4838;

    // 0x1804d0aaf: imul rsi, rcx
    rsi = v4931;

    // 0x1804d0acd: mov rdx, r13
    rdx = v4838;

    // 0x1804d0ae0: imul rsi, rcx
    rsi = v4991;

    // 0x1804d0af7: mov rdx, r13
    rdx = v4838;

    // 0x1804d0b0a: imul rsi, rcx
    rsi = v5040;

    // 0x1804d0b28: mov rdx, r13
    rdx = v4838;

    // 0x1804d0b3b: imul rsi, rcx
    rsi = v5100;

    // 0x1804d0b59: mov rdx, r13
    rdx = v4838;

    // 0x1804d0b6c: imul rsi, rcx
    rsi = v5160;

    // 0x1804d0b8a: mov rdx, r13
    rdx = v4838;

    // 0x1804d0b9d: imul rsi, rcx
    rsi = v5220;

    // 0x1804d0bbb: mov rdx, r13
    rdx = v4838;

    // 0x1804d0bce: imul rsi, rcx
    rsi = v5280;

    // 0x1804d0bfc: imul rdx, rcx
    rdx = v5338;

    // 0x1804d0c17: mov r8, qword ptr [rbp - 0x108]
    r8 = v3015;

    // 0x1804d0c1e: mov rdx, r8
    rdx = v5379;

    // 0x1804d0c21: xor rdx, rsi
    rdx = t72;

    // 0x1804d0c24: imul rdx, rsi
    rdx = t73;

    // 0x1804d0c28: mov rcx, rdx
    rcx = v5390;

    // 0x1804d0c2b: shr rcx, 0x3c
    rcx = t74;

    // 0x1804d0c2f: mov r9, rdx
    r9 = v5390;

    // 0x1804d0c32: shr r9, 0x20
    r9 = t75;

    // 0x1804d0c36: shr r9, cl
    r9 = t76;

    // 0x1804d0c39: xor r9, rdx
    r9 = t77;

    // 0x1804d0c3c: mov r11, r9
    r11 = v5419;

    // 0x1804d0c49: mov r10, r8
    r10 = v5379;

    // 0x1804d0c4c: xor r10, r9
    r10 = t78;

    // 0x1804d0c4f: imul r10, r9
    r10 = t79;

    // 0x1804d0c53: mov rcx, r10
    rcx = v5439;

    // 0x1804d0c56: shr rcx, 0x3c
    rcx = t80;

    // 0x1804d0c5a: mov rdx, r10
    rdx = v5439;

    // 0x1804d0c5d: shr rdx, 0x20
    rdx = t81;

    // 0x1804d0c61: shr rdx, cl
    rdx = t82;

    // 0x1804d0c64: imul r11, rsi
    r11 = t83;

    // 0x1804d0c68: xor rdx, r10
    rdx = t84;

    // 0x1804d0c6b: imul rdx, r9
    rdx = t85;

    // 0x1804d0c79: mov r9, r8
    r9 = v5379;

    // 0x1804d0c7c: xor r9, rsi
    r9 = t86;

    // 0x1804d0c7f: imul r9, rsi
    r9 = t87;

    // 0x1804d0c83: mov rcx, r9
    rcx = v5494;

    // 0x1804d0c86: shr rcx, 0x3c
    rcx = t88;

    // 0x1804d0c8a: mov r10, r9
    r10 = v5494;

    // 0x1804d0c8d: shr r10, 0x20
    r10 = t89;

    // 0x1804d0c91: shr r10, cl
    r10 = t90;

    // 0x1804d0c94: xor r10, r9
    r10 = t91;

    // 0x1804d0c97: imul r10, rsi
    r10 = t92;

    // 0x1804d0c9b: xor r11, rdx
    r11 = t93;

    // 0x1804d0caf: add rsi, r11
    rsi = t94;

    // 0x1804d0cb2: xor r10, rdx
    r10 = t95;

    // 0x1804d0cc2: sete dil
    rdi = t96;

    // 0x1804d0cd7: mov r10, r8
    r10 = v5379;

    // 0x1804d0cda: xor r10, r9
    r10 = t97;

    // 0x1804d0cdd: imul r10, r9
    r10 = t98;

    // 0x1804d0ce1: mov rcx, r10
    rcx = v5596;

    // 0x1804d0ce4: shr rcx, 0x3c
    rcx = t99;

    // 0x1804d0ce8: mov r11, r10
    r11 = v5596;

    // 0x1804d0ceb: shr r11, 0x20
    r11 = t100;

    // 0x1804d0cef: shr r11, cl
    r11 = t101;

    // 0x1804d0cf2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3054;

    // 0x1804d0cf6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4287;

    // 0x1804d0d02: xor r11, r10
    r11 = t102;

    // 0x1804d0d05: imul r11, r9
    r11 = t103;

    // 0x1804d0d09: xor r11, rdx
    r11 = t104;

    // 0x1804d0d1b: sete bl
    rbx = t105;

    // 0x1804d0d2b: mov r10, r8
    r10 = v5379;

    // 0x1804d0d2e: xor r10, r9
    r10 = t106;

    // 0x1804d0d31: imul r10, r9
    r10 = t107;

    // 0x1804d0d35: mov rcx, r10
    rcx = v5693;

    // 0x1804d0d38: shr rcx, 0x3c
    rcx = t108;

    // 0x1804d0d3c: mov r11, r10
    r11 = v5693;

    // 0x1804d0d3f: shr r11, 0x20
    r11 = t109;

    // 0x1804d0d43: shr r11, cl
    r11 = t110;

    // 0x1804d0d46: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4490;

    // 0x1804d0d4a: mov r8, qword ptr [rbp - 0x40]
    r8 = v4579;

    // 0x1804d0d52: xor r11, r10
    r11 = t111;

    // 0x1804d0d55: imul r11, r9
    r11 = t112;

    // 0x1804d0d59: xor r11, rdx
    r11 = t113;

    // 0x1804d0d5c: mov eax, ebx
    rax = t114;

    // 0x1804d0d5e: and al, dil
    rax = t115;

    // 0x1804d0d73: sete cl
    rcx = t116;

    // 0x1804d0d7c: movzx eax, al
    rax = t117;

    // 0x1804d0d7f: and eax, ecx
    rax = t118;

    // 0x1804d0d8b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2844;

    // 0x1804d0d8f: mov r9, rbx
    r9 = v5800;

    // 0x1804d0d92: xor r9, rdx
    r9 = v5798;

    // 0x1804d0d99: mov rcx, r9
    rcx = v5811;

    // 0x1804d0da0: mov rdi, r9
    rdi = v5811;

    // 0x1804d0daa: imul rax, rsi
    rax = t119;

    // 0x1804d0dbf: mov r9, rbx
    r9 = v5800;

    // 0x1804d0dc2: xor r9, rdx
    r9 = v5855;

    // 0x1804d0dc9: mov rcx, r9
    rcx = v5866;

    // 0x1804d0dd0: mov rsi, r9
    rsi = v5866;

    // 0x1804d0df0: mov r13, r15
    r13 = v2858;

    // 0x1804d0df3: mov r11, qword ptr [rbp - 0x68]
    r11 = v4357;

    // 0x1804d0e0b: sub rdx, rax
    rdx = t120;

    // 0x1804d0e0e: add rdx, 0x6af
    rdx = t121;

    // 0x1804d0e15: imul rdx, rcx
    rdx = v5953;

    // 0x1804d0e45: mov r9, rbx
    r9 = v5800;

    // 0x1804d0e48: xor r9, rdi
    r9 = v6010;

    // 0x1804d0e4f: mov rcx, r9
    rcx = v6021;

    // 0x1804d0e56: mov r10, r9
    r10 = v6021;

    // 0x1804d0e9c: mov r10, rbx
    r10 = v5800;

    // 0x1804d0e9f: xor r10, r9
    r10 = v6115;

    // 0x1804d0ea6: mov rcx, r10
    rcx = v6126;

    // 0x1804d0ead: mov r11, r10
    r11 = v6126;

    // 0x1804d0eed: mov r11, rbx
    r11 = v5800;

    // 0x1804d0ef0: xor r11, r9
    r11 = v6211;

    // 0x1804d0ef7: mov rcx, r11
    rcx = v6222;

    // 0x1804d0efe: mov r8, r11
    r8 = v6222;

    // 0x1804d0f25: add rdx, rax
    rdx = t122;

    // 0x1804d0f28: mov rax, r8
    rax = v6289;

    // 0x1804d0f2b: sub rax, rdx
    rax = t123;

    // 0x1804d0f38: add r8, rax
    r8 = t124;

    // 0x1804d0f3f: add r8, rdx
    r8 = v6307;

    // 0x1804d0f4c: mov r9, rbx
    r9 = v5800;

    // 0x1804d0f4f: xor r9, rdi
    r9 = v6347;

    // 0x1804d0f56: mov rcx, r9
    rcx = v6358;

    // 0x1804d0f5d: mov rdx, r9
    rdx = v6358;

    // 0x1804d0f71: mov rsi, rbx
    rsi = v5800;

    // 0x1804d0f74: xor rbx, r11
    rbx = v6387;

    // 0x1804d0f7b: mov rcx, rbx
    rcx = v6398;

    // 0x1804d0f82: mov rax, rbx
    rax = v6398;

    // 0x1804d0fb4: mov r9, rsi
    r9 = v6389;

    // 0x1804d0fb7: mov r15, rsi
    r15 = v6389;

    // 0x1804d0fba: xor r9, rdx
    r9 = v6465;

    // 0x1804d0fc1: mov rcx, r9
    rcx = v6478;

    // 0x1804d0fc8: mov r11, r9
    r11 = v6478;

    // 0x1804d0fe9: mov rsi, r12
    rsi = v4875;

    // 0x1804d0fee: mov r10, r13
    r10 = v5921;

    // 0x1804d1005: sub r12, r8
    r12 = t125;

    // 0x1804d100f: imul r12, rdx
    r12 = v6560;

    // 0x1804d1023: mov r9, r15
    r9 = v6469;

    // 0x1804d1026: xor r9, rdi
    r9 = v6594;

    // 0x1804d102d: mov rcx, r9
    rcx = v6605;

    // 0x1804d1034: mov r11, r9
    r11 = v6605;

    // 0x1804d105e: mov r11, rsi
    r11 = v6676;

    // 0x1804d106b: mov r9, r15
    r9 = v6469;

    // 0x1804d106e: xor r9, rdi
    r9 = v6680;

    // 0x1804d1075: mov rcx, r9
    rcx = v6691;

    // 0x1804d107c: mov rsi, r9
    rsi = v6691;

    // 0x1804d108c: mov rbx, r11
    rbx = v6722;

    // 0x1804d10a4: mov rdx, rsi
    rdx = v6753;

    // 0x1804d10a7: sub rdx, r8
    rdx = t126;

    // 0x1804d10aa: sub rdx, r12
    rdx = t127;

    // 0x1804d10b7: mov r13, qword ptr [rbp - 0x158]
    r13 = v2805;

    // 0x1804d10be: mov r9, r13
    r9 = v6791;

    // 0x1804d10c1: xor r9, rdi
    r9 = t128;

    // 0x1804d10c4: imul r9, rdi
    r9 = t129;

    // 0x1804d10c8: mov rcx, r9
    rcx = v6802;

    // 0x1804d10cb: shr rcx, 0x3c
    rcx = t130;

    // 0x1804d10cf: mov r11, r9
    r11 = v6802;

    // 0x1804d10d2: shr r11, 0x20
    r11 = t131;

    // 0x1804d10d6: shr r11, cl
    r11 = t132;

    // 0x1804d10e3: add rsi, rdx
    rsi = t133;

    // 0x1804d10e6: xor r11, r9
    r11 = t134;

    // 0x1804d10e9: imul r11, rdi
    r11 = t135;

    // 0x1804d10f7: mov rdi, r13
    rdi = v6791;

    // 0x1804d10fa: xor rdi, rdx
    rdi = t136;

    // 0x1804d10fd: imul rdi, rdx
    rdi = t137;

    // 0x1804d1101: mov rcx, rdi
    rcx = v6863;

    // 0x1804d1104: shr rcx, 0x3c
    rcx = t138;

    // 0x1804d1108: mov r9, rdi
    r9 = v6863;

    // 0x1804d110b: shr r9, 0x20
    r9 = t139;

    // 0x1804d110f: shr r9, cl
    r9 = t140;

    // 0x1804d1112: xor r9, rdi
    r9 = t141;

    // 0x1804d1115: imul r9, rdx
    r9 = t142;

    // 0x1804d111d: mov rax, qword ptr [rbp - 0x30]
    rax = v2877;

    // 0x1804d1126: lea rdi, [r12 + rsi]
    rdi = v6581;

    // 0x1804d112a: add rdi, r8
    rdi = t143;

    // 0x1804d1137: sub rdx, rdi
    rdx = t144;

    // 0x1804d1148: xor r11, r9
    r11 = t145;

    // 0x1804d115a: sete al
    rax = t146;

    // 0x1804d116a: mov rax, r13
    rax = v6791;

    // 0x1804d116d: xor rax, r11
    rax = t147;

    // 0x1804d1170: imul rax, r11
    rax = t148;

    // 0x1804d1174: mov rcx, rax
    rcx = v6999;

    // 0x1804d1177: shr rcx, 0x3c
    rcx = t149;

    // 0x1804d117b: mov r15, rax
    r15 = v6999;

    // 0x1804d117e: shr r15, 0x20
    r15 = t150;

    // 0x1804d1182: shr r15, cl
    r15 = t151;

    // 0x1804d1185: xor r15, rax
    r15 = t152;

    // 0x1804d1188: imul r15, r11
    r15 = t153;

    // 0x1804d118c: xor r15, r9
    r15 = t154;

    // 0x1804d119e: sete cl
    rcx = t155;

    // 0x1804d11ae: mov r10, r13
    r10 = v6791;

    // 0x1804d11b1: xor r10, rax
    r10 = t156;

    // 0x1804d11b4: imul r10, rax
    r10 = t157;

    // 0x1804d11b8: mov rcx, r10
    rcx = v7083;

    // 0x1804d11bb: shr rcx, 0x3c
    rcx = t158;

    // 0x1804d11bf: mov r11, r10
    r11 = v7083;

    // 0x1804d11c2: shr r11, 0x20
    r11 = t159;

    // 0x1804d11c6: shr r11, cl
    r11 = t160;

    // 0x1804d11d3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4891;

    // 0x1804d11e0: xor r11, r10
    r11 = t161;

    // 0x1804d11e3: imul r11, rax
    r11 = t162;

    // 0x1804d11e7: xor r11, r9
    r11 = t163;

    // 0x1804d1203: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4951;

    // 0x1804d122a: sete bl
    rbx = t164;

    // 0x1804d123d: mov r14, r13
    r14 = v6791;

    // 0x1804d1240: xor r14, rax
    r14 = t165;

    // 0x1804d1243: imul r14, rax
    r14 = t166;

    // 0x1804d1247: mov rcx, r14
    rcx = v7205;

    // 0x1804d124a: shr rcx, 0x3c
    rcx = t167;

    // 0x1804d124e: mov r15, r14
    r15 = v7205;

    // 0x1804d1251: shr r15, 0x20
    r15 = t168;

    // 0x1804d1255: shr r15, cl
    r15 = t169;

    // 0x1804d1262: mov r10, qword ptr [rbp - 0x98]
    r10 = v5060;

    // 0x1804d126d: xor r15, r14
    r15 = t170;

    // 0x1804d1270: imul r15, rax
    r15 = t171;

    // 0x1804d1274: xor r15, r9
    r15 = t172;

    // 0x1804d127e: mov rax, r15
    rax = v7251;

    // 0x1804d1281: sub rax, r8
    rax = t173;

    // 0x1804d1284: sub rax, r12
    rax = t174;

    // 0x1804d1287: sub rax, rsi
    rax = v7279;

    // 0x1804d128a: sub rax, rdx
    rax = v7287;

    // 0x1804d1297: add rcx, rax
    rcx = t175;

    // 0x1804d129a: add rdi, qword ptr [rbp - 0x80]
    rdi = t176;

    // 0x1804d129e: add rdi, rdx
    rdi = v7313;

    // 0x1804d12ab: add r10, rdi
    r10 = t177;

    // 0x1804d12ae: mov eax, dword ptr [rbp - 4]
    rax = t178;

    // 0x1804d12b1: and al, byte ptr [rbp - 0x40]
    rax = t179;

    // 0x1804d12b4: mov edx, ebx
    rdx = t180;

    // 0x1804d12b9: movzx eax, al
    rax = t181;

    // 0x1804d12c8: mov rsi, rdx
    rsi = v7370;

    // 0x1804d12cb: add r10, rcx
    r10 = v7331;

    // 0x1804d12ce: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6182;

    // 0x1804d12dc: mov r8, r13
    r8 = v6791;

    // 0x1804d12df: sub r8, r11
    r8 = v7400;

    // 0x1804d12ff: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5120;

    // 0x1804d131b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5180;

    // 0x1804d1337: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5240;

    // 0x1804d1353: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5300;

    // 0x1804d1361: or rsi, qword ptr [rbp - 0x110]
    rsi = v6938;

    // 0x1804d137b: mov rbx, rsi
    rbx = v7487;

    // 0x1804d137e: mov r15, rsi
    r15 = v7487;

    // 0x1804d1388: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6722;

    // 0x1804d138c: or rbx, rsi
    rbx = v7545;

    // 0x1804d1393: or rbx, qword ptr [rbp - 0x28]
    rbx = v6568;

    // 0x1804d1397: or rbx, rax
    rbx = v7565;

    // 0x1804d139a: imul r8, rbx
    r8 = v7402;

    // 0x1804d139e: add r8, r11
    r8 = v7579;

    // 0x1804d13ab: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5921;

    // 0x1804d13b5: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2818;

    // 0x1804d13bc: sub rcx, rax
    rcx = t182;

    // 0x1804d13c9: add r11, rcx
    r11 = t183;

    // 0x1804d13cc: or rdx, qword ptr [rbp - 0x160]
    rdx = v2928;

    // 0x1804d13e0: or rdx, r15
    rdx = v7532;

    // 0x1804d13e3: or rdx, rsi
    rdx = v7545;

    // 0x1804d13ea: add r9, r11
    r9 = v7653;

    // 0x1804d13fa: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2976;

    // 0x1804d1401: sub rcx, rax
    rcx = t184;

    // 0x1804d140e: add r14, rcx
    r14 = t185;

    // 0x1804d1422: add r11, r14
    r11 = v7696;

    // 0x1804d1425: mov r15, qword ptr [rbp - 0x48]
    r15 = v2989;

    // 0x1804d1429: sub r15, rdi
    r15 = v7716;

    // 0x1804d142c: imul r15, rbx
    r15 = v7718;

    // 0x1804d1430: add r15, rdi
    r15 = v7726;

    // 0x1804d143d: mov r14, r13
    r14 = v6791;

    // 0x1804d1440: and r14, r12
    r14 = t186;

    // 0x1804d1443: add r14, r14
    r14 = t187;

    // 0x1804d1446: lea rdi, [r12 + r13]
    rdi = t188;

    // 0x1804d144a: mov rsi, r13
    rsi = v6791;

    // 0x1804d144d: mov rcx, rdi
    rcx = v7757;

    // 0x1804d1450: sub rdi, r14
    rdi = t189;

    // 0x1804d145d: and rcx, rax
    rcx = t190;

    // 0x1804d1460: and rdi, rax
    rdi = t191;

    // 0x1804d1463: mov rax, qword ptr [rbp - 0x60]
    rax = v2844;

    // 0x1804d1467: mov r14, qword ptr [rbp - 0x178]
    r14 = v2963;

    // 0x1804d146e: sub r14, rax
    r14 = v7789;

    // 0x1804d1475: add r14, rax
    r14 = v7787;

    // 0x1804d1478: mov r13, r14
    r13 = v7803;

    // 0x1804d147b: mov r14, rsi
    r14 = v7759;

    // 0x1804d147e: shr r14, 0x27
    r14 = t192;

    // 0x1804d1482: shr rsi, 0x26
    rsi = t193;

    // 0x1804d1486: and esi, 0xe901a
    rsi = t194;

    // 0x1804d1491: seta al
    rax = t195;

    // 0x1804d1494: or eax, esi
    rax = t196;

    // 0x1804d14a3: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5358;

    // 0x1804d14b2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x1804d14d6: mov r10, rcx
    r10 = v7887;

    // 0x1804d14d9: adc r14d, 0
    r14 = t197;

    // 0x1804d14dd: sub r14d, eax
    r14 = t198;

    // 0x1804d14e0: add r14d, 0x7480d
    r14 = t199;

    // 0x1804d14e7: shl r14, 0x27
    r14 = t200;

    // 0x1804d14eb: or r14, rdi
    r14 = t201;

    // 0x1804d14ee: mov rax, qword ptr [rbp - 0x108]
    rax = v3015;

    // 0x1804d14f5: sub rax, r14
    rax = t202;

    // 0x1804d14fc: add rax, r14
    rax = v7991;

    // 0x1804d1506: mov r8, qword ptr [rbp - 0x180]
    r8 = v3028;

    // 0x1804d150d: mov rax, r8
    rax = v8031;

    // 0x1804d1510: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7157;

    // 0x1804d1517: sub rax, rcx
    rax = v8033;

    // 0x1804d151a: imul rax, rbx
    rax = v8037;

    // 0x1804d151e: add rax, rcx
    rax = v8045;

    // 0x1804d1528: mov rax, qword ptr [rbp - 0x188]
    rax = v3041;

    // 0x1804d152f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7449;

    // 0x1804d1536: sub rax, rcx
    rax = v8068;

    // 0x1804d1539: imul rax, rbx
    rax = v8072;

    // 0x1804d153d: add rax, rcx
    rax = v8080;

    // 0x1804d1547: mov rax, qword ptr [rbp - 0x70]
    rax = v3054;

    // 0x1804d154b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7432;

    // 0x1804d1552: sub rax, rcx
    rax = v8103;

    // 0x1804d1555: imul rax, rbx
    rax = v8107;

    // 0x1804d1559: add rax, rcx
    rax = v8115;

    // 0x1804d1563: mov rax, qword ptr [rbp - 0x78]
    rax = v3056;

    // 0x1804d1567: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7466;

    // 0x1804d156e: sub rax, rcx
    rax = v8138;

    // 0x1804d1571: imul rax, rbx
    rax = v8142;

    // 0x1804d1575: add rax, rcx
    rax = v8150;

    // 0x1804d1589: mov rax, qword ptr [rbp - 0x190]
    rax = v3069;

    // 0x1804d1590: sub rax, rcx
    rax = v8177;

    // 0x1804d1598: mov r14, qword ptr [rbp - 0x198]
    r14 = v3082;

    // 0x1804d159f: sbb r14, rsi
    r14 = v8189;

    // 0x1804d15a2: mov r15d, dword ptr [rbp - 0xf4]
    r15 = t203;

    // 0x1804d15a9: mov r11d, r15d
    r11 = t203;

    // 0x1804d15ac: and r11b, byte ptr [rbp - 0x98]
    r11 = t204;

    // 0x1804d15b3: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5921;

    // 0x1804d15c0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2898;

    // 0x1804d15cc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2877;

    // 0x1804d15da: mov r9, rdx
    r9 = v8251;

    // 0x1804d15dd: movzx edx, r11b
    rdx = t205;

    // 0x1804d15ef: mov r9, r14
    r9 = v8191;

    // 0x1804d15f9: add r9, rdx
    r9 = v8299;

    // 0x1804d15fc: add rax, rcx
    rax = v8175;

    // 0x1804d1610: mov eax, r8d
    rax = t206;

    // 0x1804d1613: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2844;

    // 0x1804d1617: sub rcx, rax
    rcx = t207;

    // 0x1804d161a: imul rcx, rbx
    rcx = v8354;

    // 0x1804d161e: add rcx, rax
    rcx = t208;

    // 0x1804d1628: mov rax, qword ptr [rbp - 0x58]
    rax = v6260;

    // 0x1804d162c: or rax, qword ptr [rbp - 0x138]
    rax = v5925;

    // 0x1804d1637: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3095;

    // 0x1804d163e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7172;

    // 0x1804d1645: sub r8, rdx
    r8 = t209;

    // 0x1804d1648: imul r8, rax
    r8 = v8409;

    // 0x1804d1659: sub rax, rdx
    rax = t210;

    // 0x1804d165c: sub rax, r8
    rax = t211;

    // 0x1804d1669: add rcx, rax
    rcx = t212;

    // 0x1804d166c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8448;

    // 0x1804d1671: add rcx, r8
    rcx = t213;

    // 0x1804d1674: add rdx, rcx
    rdx = t214;

    // 0x1804d1677: neg rcx
    rcx = t215;

    // 0x1804d167f: add rcx, rdx
    rcx = v8468;

    // 0x1804d16a7: mov rax, qword ptr [rbp - 0x68]
    rax = v4357;

    // 0x1804d16c3: mov eax, dword ptr [rbp - 4]
    rax = t216;

    // 0x1804d16c6: and eax, r15d
    rax = t217;

    // 0x1804d16c9: mov r8d, dword ptr [rbp - 0x40]
    r8 = t218;

    // 0x1804d16d3: mov eax, dword ptr [rbp - 0xc8]
    rax = t219;

    // 0x1804d16d9: and al, byte ptr [rbp - 0xd0]
    rax = t220;

    // 0x1804d16df: movzx eax, al
    rax = t221;

    // 0x1804d16e2: mov esi, dword ptr [rbp - 0x34]
    rsi = t222;

    // 0x1804d16e5: and esi, eax
    rsi = t223;

    // 0x1804d16f1: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x1804d1710: add rdi, qword ptr [rbp - 0xd8]
    rdi = t224;

    // 0x1804d173f: mov r9d, edi
    r9 = t225;

    // 0x1804d1742: sub r9d, ecx
    r9 = t226;

    // 0x1804d1745: imul r9d, esi
    r9 = t227;

    // 0x1804d1749: add r9d, ecx
    r9 = t228;

    // 0x1804d1754: shr rdi, 0x20
    rdi = t229;

    // 0x1804d1758: sub edi, ecx
    rdi = t230;

    // 0x1804d175a: imul edi, esi
    rdi = t231;

    // 0x1804d175d: add edi, ecx
    rdi = t232;

    // 0x1804d176c: add r13, qword ptr [rbp - 0xb0]
    r13 = t233;

    // 0x1804d17a7: mov rdx, r10
    rdx = v8686;

    // 0x1804d17b1: mov rsi, rdi
    rsi = v8764;

    // 0x1804d17b8: sub edx, esi
    rdx = t234;

    // 0x1804d17ba: imul edx, eax
    rdx = t234;

    // 0x1804d17c6: sub r11d, esi
    r11 = t235;

    // 0x1804d17c9: sub r11d, edx
    r11 = t236;

    // 0x1804d17d7: mov edi, r13d
    rdi = t237;

    // 0x1804d17da: sub edi, esi
    rdi = t238;

    // 0x1804d17dc: sub edi, edx
    rdi = t239;

    // 0x1804d17de: sub edi, r11d
    rdi = t239;

    // 0x1804d1800: shr r13, 0x20
    r13 = t240;

    // 0x1804d1804: sub r13d, ebx
    r13 = t241;

    // 0x1804d1807: sub r13d, r15d
    r13 = t241;

    // 0x1804d1814: mov rax, qword ptr [rbp - 0x48]
    rax = v7874;

    // 0x1804d181a: mov r8, qword ptr [rbp - 0x60]
    r8 = v8518;

    // 0x1804d183d: mov rax, qword ptr [rbp - 0xe0]
    rax = v5921;

    // 0x1804d185d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2673;

    // 0x1804d186a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8630;

    // 0x1804d1879: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7874;

    // 0x1804d18a1: mov r10, rsi
    r10 = v9164;

    // 0x1804d18a6: mov r8, rdx
    r8 = v9200;

    // 0x1804d18a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6722;

    // 0x1804d18c0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2673;

    // 0x1804d18cd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8716;

    // 0x1804d18d1: sub r12d, ecx
    r12 = t242;

    // 0x1804d18d4: imul r12d, dword ptr [rbp - 0x30]
    r12 = t242;

    // 0x1804d18d9: mov r8, r10
    r8 = v9228;

    // 0x1804d18e0: sub r8d, ecx
    r8 = t243;

    // 0x1804d18e7: sub eax, ecx
    rax = t244;

    // 0x1804d18e9: add ecx, r12d
    rcx = t245;

    // 0x1804d18ec: sub r8d, r12d
    r8 = t246;

    // 0x1804d18ef: sub eax, r12d
    rax = t247;

    // 0x1804d18f6: mov r12, r8
    r12 = v9369;

    // 0x1804d18f9: mov r8, rsi
    r8 = v9240;

    // 0x1804d18fc: add ecx, r12d
    rcx = t245;

    // 0x1804d18ff: sub eax, r12d
    rax = t247;

    // 0x1804d1906: add eax, ecx
    rax = t245;

    // 0x1804d1908: mov r12, rdx
    r12 = v9284;

    // 0x1804d1911: mov rax, qword ptr [rbp - 0x70]
    rax = v8764;

    // 0x1804d1915: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8879;

    // 0x1804d1919: add eax, ecx
    rax = t248;

    // 0x1804d191b: add eax, r11d
    rax = t248;

    // 0x1804d191e: add edi, eax
    rdi = t248;

    // 0x1804d1933: mov rax, qword ptr [rbp - 0x68]
    rax = v8802;

    // 0x1804d195b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8387;

    // 0x1804d195f: imul rax, rsi
    rax = v9516;

    // 0x1804d196d: imul rsi, rcx
    rsi = v9524;

    // 0x1804d197e: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9532;

    // 0x1804d1997: sub rsi, rdx
    rsi = v9544;

    // 0x1804d199a: mov rdi, rsi
    rdi = v9566;

    // 0x1804d19bc: add rax, rdx
    rax = v9598;

    // 0x1804d19bf: add rax, rsi
    rax = v9606;

    // 0x1804d19c2: add rax, qword ptr [r12]
    rax = t249;

    // 0x1804d19d0: add rcx, rax
    rcx = t250;

    // 0x1804d19da: pop rbp
    rbp = v2057;

    // 0x1803908c6: mov rsp, r12
    rsp = v9405;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7583;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7657;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7811;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7708;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7730;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8012;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8049;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8084;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8119;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8154;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8366;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8488;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180025ab1: mov rbx, r9
    rbx = v9694;

    // 0x180025ab4: mov rdi, r8
    rdi = v9672;

    // 0x180025ab7: mov rsi, rcx
    rsi = v9680;

    // 0x180025ac4: mov r8, r9
    r8 = v9694;

    // 0x180025ac7: imul r8, rax
    r8 = t251;

    // 0x180025acb: mov r12, r8
    r12 = v9834;

    // 0x180025ace: shr r12, 0x20
    r12 = t252;

    // 0x180025ad2: mov rcx, r8
    rcx = v9834;

    // 0x180025ad5: shr rcx, 0x3c
    rcx = t253;

    // 0x180025ad9: shr r12, cl
    r12 = t254;

    // 0x180025adc: mov r15, qword ptr [rsp + 0x80]
    r15 = v4819;

    // 0x180025ae4: xor r12, r8
    r12 = t255;

    // 0x180025ae7: imul r12, rax
    r12 = t256;

    // 0x180025aeb: xor r12, r9
    r12 = t257;

    // 0x180025af2: or rdi, rdx
    rdi = v9682;

    // 0x180025afc: mov r8, rdx
    r8 = v9899;

    // 0x180025aff: sub r8, rax
    r8 = v9901;

    // 0x180025b0c: imul r9, r12
    r9 = t258;

    // 0x180025b1a: xor rcx, r9
    rcx = t259;

    // 0x180025b29: shl rdi, cl
    rdi = t260;

    // 0x180025b36: imul rax, r12
    rax = t261;

    // 0x180025b44: xor rcx, rbx
    rcx = t262;

    // 0x180025b47: xor rcx, rax
    rcx = t263;

    // 0x180025b54: imul rax, r12
    rax = t264;

    // 0x180025b5f: sub r8, rax
    r8 = t265;

    // 0x180025b62: mov rdx, rdi
    rdx = v9942;

    // 0x180025b65: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee7f = t273;
    *(uint8_t*)0x7fff001fee7e = t274;
    *(uint8_t*)0x7fff001fee7d = t275;
    *(uint8_t*)0x7fff001fee7c = t276;
    *(uint8_t*)0x7fff001fee7b = t277;
    *(uint8_t*)0x7fff001fee7a = t278;
    *(uint8_t*)0x7fff001fee79 = t279;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001feebf = t287;
    *(uint8_t*)0x7fff001feebe = t288;
    *(uint8_t*)0x7fff001feebd = t289;
    *(uint8_t*)0x7fff001feebc = t290;
    *(uint8_t*)0x7fff001feebb = t291;
    *(uint8_t*)0x7fff001feeba = t292;
    *(uint8_t*)0x7fff001feeb9 = t293;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t294;
    *(uint8_t*)0x7fff001feec6 = t295;
    *(uint8_t*)0x7fff001feec5 = t296;
    *(uint8_t*)0x7fff001feec4 = t297;
    *(uint8_t*)0x7fff001feec3 = t298;
    *(uint8_t*)0x7fff001feec2 = t299;
    *(uint8_t*)0x7fff001feec1 = t300;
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
    *(uint8_t*)0x7fff001feee7 = t301;
    *(uint8_t*)0x7fff001feee6 = t302;
    *(uint8_t*)0x7fff001feee5 = t303;
    *(uint8_t*)0x7fff001feee4 = t304;
    *(uint8_t*)0x7fff001feee3 = t305;
    *(uint8_t*)0x7fff001feee2 = t306;
    *(uint8_t*)0x7fff001feee1 = t307;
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
    *(uint8_t*)0x7fff001feeff = t308;
    *(uint8_t*)0x7fff001feefe = t309;
    *(uint8_t*)0x7fff001feefd = t310;
    *(uint8_t*)0x7fff001feefc = t311;
    *(uint8_t*)0x7fff001feefb = t312;
    *(uint8_t*)0x7fff001feefa = t313;
    *(uint8_t*)0x7fff001feef9 = t314;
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
    *(uint8_t*)0x7fff001fef0f = t315;
    *(uint8_t*)0x7fff001fef0e = t316;
    *(uint8_t*)0x7fff001fef0d = t317;
    *(uint8_t*)0x7fff001fef0c = t318;
    *(uint8_t*)0x7fff001fef0b = t319;
    *(uint8_t*)0x7fff001fef0a = t320;
    *(uint8_t*)0x7fff001fef09 = t321;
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
    *(uint8_t*)0x7fff001fef37 = t322;
    *(uint8_t*)0x7fff001fef36 = t323;
    *(uint8_t*)0x7fff001fef35 = t324;
    *(uint8_t*)0x7fff001fef34 = t325;
    *(uint8_t*)0x7fff001fef33 = t326;
    *(uint8_t*)0x7fff001fef32 = t327;
    *(uint8_t*)0x7fff001fef31 = t328;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef7f = t336;
    *(uint8_t*)0x7fff001fef7e = t337;
    *(uint8_t*)0x7fff001fef7d = t338;
    *(uint8_t*)0x7fff001fef7c = t339;
    *(uint8_t*)0x7fff001fef7b = t340;
    *(uint8_t*)0x7fff001fef7a = t341;
    *(uint8_t*)0x7fff001fef79 = t342;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t343;
    *(uint8_t*)0x7fff001fefbe = t344;
    *(uint8_t*)0x7fff001fefbd = t345;
    *(uint8_t*)0x7fff001fefbc = t346;
    *(uint8_t*)0x7fff001fefbb = t347;
    *(uint8_t*)0x7fff001fefba = t348;
    *(uint8_t*)0x7fff001fefb9 = t349;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804077c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180035f7c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180035f8d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1804d03fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804d040a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1804d0413: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t350;
    *(uint8_t*)0x7fff001fecde = t351;
    *(uint8_t*)0x7fff001fecdd = t352;
    *(uint8_t*)0x7fff001fecdc = t353;
    *(uint8_t*)0x7fff001fecdb = t354;
    *(uint8_t*)0x7fff001fecda = t355;
    *(uint8_t*)0x7fff001fecd9 = t356;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x1804d041f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t357;
    *(uint8_t*)0x7fff001fecc6 = t358;
    *(uint8_t*)0x7fff001fecc5 = t359;
    *(uint8_t*)0x7fff001fecc4 = t360;
    *(uint8_t*)0x7fff001fecc3 = t361;
    *(uint8_t*)0x7fff001fecc2 = t362;
    *(uint8_t*)0x7fff001fecc1 = t363;
    *(uint64_t*)0x7fff001fecc0 = v2818;

    // 0x1804d042b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x1804d045b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa759dc1808b197c0;

    // 0x1804d0476: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1b29615a28be4e6;

    // 0x1804d047c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2898;

    // 0x1804d048c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1b29615a28be4e5;

    // 0x1804d0493: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2928;

    // 0x1804d04a1: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2941;

    // 0x1804d04aa: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t364;
    *(uint8_t*)0x7fff001fecbe = t365;
    *(uint8_t*)0x7fff001fecbd = t366;
    *(uint8_t*)0x7fff001fecbc = t367;
    *(uint8_t*)0x7fff001fecbb = t368;
    *(uint8_t*)0x7fff001fecba = t369;
    *(uint8_t*)0x7fff001fecb9 = t370;
    *(uint64_t*)0x7fff001fecb8 = v2963;

    // 0x1804d04b9: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t371;
    *(uint8_t*)0x7fff001fecce = t372;
    *(uint8_t*)0x7fff001feccd = t373;
    *(uint8_t*)0x7fff001feccc = t374;
    *(uint8_t*)0x7fff001feccb = t375;
    *(uint8_t*)0x7fff001fecca = t376;
    *(uint8_t*)0x7fff001fecc9 = t377;
    *(uint64_t*)0x7fff001fecc8 = v2976;

    // 0x1804d04c8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t378;
    *(uint8_t*)0x7fff001fedee = t379;
    *(uint8_t*)0x7fff001feded = t380;
    *(uint8_t*)0x7fff001fedec = t381;
    *(uint8_t*)0x7fff001fedeb = t382;
    *(uint8_t*)0x7fff001fedea = t383;
    *(uint8_t*)0x7fff001fede9 = t384;
    *(uint64_t*)0x7fff001fede8 = v2989;

    // 0x1804d04d4: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3002;

    // 0x1804d04e0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t385;
    *(uint8_t*)0x7fff001fed2e = t386;
    *(uint8_t*)0x7fff001fed2d = t387;
    *(uint8_t*)0x7fff001fed2c = t388;
    *(uint8_t*)0x7fff001fed2b = t389;
    *(uint8_t*)0x7fff001fed2a = t390;
    *(uint8_t*)0x7fff001fed29 = t391;
    *(uint64_t*)0x7fff001fed28 = v3015;

    // 0x1804d04ef: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t392;
    *(uint8_t*)0x7fff001fecb6 = t393;
    *(uint8_t*)0x7fff001fecb5 = t394;
    *(uint8_t*)0x7fff001fecb4 = t395;
    *(uint8_t*)0x7fff001fecb3 = t396;
    *(uint8_t*)0x7fff001fecb2 = t397;
    *(uint8_t*)0x7fff001fecb1 = t398;
    *(uint64_t*)0x7fff001fecb0 = v3028;

    // 0x1804d04fe: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v3041;

    // 0x1804d0515: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t399;
    *(uint8_t*)0x7fff001fedbe = t400;
    *(uint8_t*)0x7fff001fedbd = t401;
    *(uint8_t*)0x7fff001fedbc = t402;
    *(uint8_t*)0x7fff001fedbb = t403;
    *(uint8_t*)0x7fff001fedba = t404;
    *(uint8_t*)0x7fff001fedb9 = t405;
    *(uint64_t*)0x7fff001fedb8 = v3056;

    // 0x1804d0521: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3069;

    // 0x1804d0530: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3082;

    // 0x1804d053f: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t406;
    *(uint8_t*)0x7fff001fec96 = t407;
    *(uint8_t*)0x7fff001fec95 = t408;
    *(uint8_t*)0x7fff001fec94 = t409;
    *(uint8_t*)0x7fff001fec93 = t410;
    *(uint8_t*)0x7fff001fec92 = t411;
    *(uint8_t*)0x7fff001fec91 = t412;
    *(uint64_t*)0x7fff001fec90 = v3095;

    // 0x1804d0546: mov qword ptr [rax + r10], r10
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint64_t*)0x0 = v2844;

    // 0x1804d0562: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d057a: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x8 = v2844;

    // 0x1804d057e: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2844;

    // 0x1804d059c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3216;

    // 0x1804d05ad: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3237;

    // 0x1804d05c2: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2844;

    // 0x1804d05d9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t413;
    *(uint8_t*)0x7fff001fee1e = t414;
    *(uint8_t*)0x7fff001fee1d = t415;
    *(uint8_t*)0x7fff001fee1c = t416;
    *(uint8_t*)0x7fff001fee1b = t417;
    *(uint8_t*)0x7fff001fee1a = t418;
    *(uint8_t*)0x7fff001fee19 = t419;
    *(uint64_t*)0x7fff001fee18 = v3258;

    // 0x1804d0601: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x2f = t399;
    *(uint8_t*)0x2e = t400;
    *(uint8_t*)0x2d = t401;
    *(uint8_t*)0x2c = t402;
    *(uint8_t*)0x2b = t403;
    *(uint8_t*)0x2a = t404;
    *(uint8_t*)0x29 = t405;
    *(uint64_t*)0x28 = v3056;

    // 0x1804d0625: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t420;
    *(uint8_t*)0x7fff001fedc6 = t421;
    *(uint8_t*)0x7fff001fedc5 = t422;
    *(uint8_t*)0x7fff001fedc4 = t423;
    *(uint8_t*)0x7fff001fedc3 = t424;
    *(uint8_t*)0x7fff001fedc2 = t425;
    *(uint8_t*)0x7fff001fedc1 = t426;
    *(uint64_t*)0x7fff001fedc0 = v3054;

    // 0x1804d062c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t427;
    *(uint8_t*)0x7fff001fedf6 = t428;
    *(uint8_t*)0x7fff001fedf5 = t429;
    *(uint8_t*)0x7fff001fedf4 = t430;
    *(uint8_t*)0x7fff001fedf3 = t431;
    *(uint8_t*)0x7fff001fedf2 = t432;
    *(uint8_t*)0x7fff001fedf1 = t433;
    *(uint64_t*)0x7fff001fedf0 = v3406;

    // 0x1804d0641: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint8_t*)0x20 = 0x0;
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint128_t*)0x18 = 0x0;

    // 0x1804d0683: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3501;

    // 0x1804d06d9: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint64_t*)0x30 = v3600;

    // 0x1804d06e0: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3;
    *(uint64_t*)0x7fff001fed60 = v3631;

    // 0x1804d0745: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2877;

    // 0x1804d0758: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3768;

    // 0x1804d0764: mov eax, r11d
    *(bytes<0>*)<sym> = t434;

    // 0x1804d0767: and eax, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x1804d0769: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = t436;
    *(uint8_t*)0x7fff001fee2e = t437;
    *(uint8_t*)0x7fff001fee2d = t438;
    *(uint8_t*)0x7fff001fee2c = t439;
    *(uint32_t*)0x7fff001fee2c = v3788;

    // 0x1804d078e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1804d07b8: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d07d4: add eax, r11d
    *(bytes<0>*)<sym> = t434;

    // 0x1804d07dd: and eax, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x1804d07e4: mov esi, r11d
    *(bytes<0>*)<sym> = t441;

    // 0x1804d07e7: and esi, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x1804d07ea: mov dword ptr [rbp - 0x34], esi
    *(uint8_t*)0x7fff001fedff = t443;
    *(uint8_t*)0x7fff001fedfe = t444;
    *(uint8_t*)0x7fff001fedfd = t445;
    *(uint8_t*)0x7fff001fedfc = t446;
    *(uint32_t*)0x7fff001fedfc = v3983;

    // 0x1804d07f0: cmp ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x1804d0813: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d0818: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d082b: lea esi, [r9 + r11]
    *(bytes<0>*)<sym> = t448;

    // 0x1804d0842: and ebx, edi
    *(bytes<0>*)<sym> = t449;

    // 0x1804d0858: add ecx, r8d
    *(bytes<0>*)<sym> = t450;

    // 0x1804d085d: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t449;

    // 0x1804d0867: and edi, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x1804d086c: cmp edx, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x1804d0872: or esi, edi
    *(bytes<0>*)<sym> = t453;

    // 0x1804d0874: add esi, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x1804d08a3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4287;

    // 0x1804d08b6: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x3f800000;

    // 0x1804d08c3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x13f47f8e83fa079b;

    // 0x1804d08d6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x13f47f8e83fa079c;

    // 0x1804d08dc: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4357;

    // 0x1804d08e7: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v4277;

    // 0x1804d0958: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint64_t*)0x7fff001fee10 = v4490;

    // 0x1804d09b1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4579;

    // 0x1804d09c1: lea edx, [rsi + r12]
    *(bytes<0>*)<sym> = t455;

    // 0x1804d09c5: and edx, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x1804d09d1: cmp dword ptr [rbp - 4], edx
    *(bytes<0>*)<sym> = t457;

    // 0x1804d09d7: add r9d, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x1804d09da: add r11d, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x1804d09dd: and r10d, r11d
    *(bytes<0>*)<sym> = t460;

    // 0x1804d09eb: add esi, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x1804d09f1: cmp dword ptr [rbp - 0x34], r10d
    *(bytes<0>*)<sym> = t462;

    // 0x1804d09fc: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t463;

    // 0x1804d0a07: and r10d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x1804d0a0a: or r10d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1804d0a0d: add r10d, esi
    *(bytes<0>*)<sym> = t466;

    // 0x1804d0a88: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4891;

    // 0x1804d0ab9: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4951;

    // 0x1804d0b14: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x56;
    *(uint8_t*)0x7fff001fed9e = 0x93;
    *(uint8_t*)0x7fff001fed9d = 0xbd;
    *(uint8_t*)0x7fff001fed9c = 0xab;
    *(uint64_t*)0x7fff001fed98 = v5060;

    // 0x1804d0b45: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5120;

    // 0x1804d0b76: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5180;

    // 0x1804d0ba7: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5240;

    // 0x1804d0bd8: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xf5;
    *(uint8_t*)0x7fff001fed06 = 0x9f;
    *(uint8_t*)0x7fff001fed05 = 0x65;
    *(uint8_t*)0x7fff001fed04 = 0x52;
    *(uint8_t*)0x7fff001fed03 = 0x2b;
    *(uint8_t*)0x7fff001fed02 = 0x19;
    *(uint8_t*)0x7fff001fed01 = 0xe1;
    *(uint64_t*)0x7fff001fed00 = v5300;

    // 0x1804d0c06: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xa6;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0xac;
    *(uint8_t*)0x7fff001fecf4 = 0xc2;
    *(uint8_t*)0x7fff001fecf3 = 0xb1;
    *(uint8_t*)0x7fff001fecf2 = 0xd5;
    *(uint8_t*)0x7fff001fecf1 = 0xbe;
    *(uint64_t*)0x7fff001fecf0 = v5358;

    // 0x1804d0c9e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t467;
    *(uint8_t*)0x7fff001fed5e = t468;
    *(uint8_t*)0x7fff001fed5d = t469;
    *(uint8_t*)0x7fff001fed5c = t470;
    *(uint8_t*)0x7fff001fed5b = t471;
    *(uint8_t*)0x7fff001fed5a = t472;
    *(uint8_t*)0x7fff001fed59 = t473;
    *(uint64_t*)0x7fff001fed58 = v5534;

    // 0x1804d0cbf: cmp r10, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x1804d0cfe: mov dword ptr [rbx + rcx], r13d
    *(uint8_t*)0x3 = 0x3f;
    *(uint8_t*)0x2 = 0x80;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x3f800000;

    // 0x1804d0d18: cmp r11, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x1804d0d1e: mov dword ptr [rbp - 0x34], ebx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t476;
    *(uint32_t*)0x7fff001fedfc = t477;

    // 0x1804d0d4e: mov qword ptr [r8 + rcx], rax
    *(uint8_t*)0x7fff001ff027 = t478;
    *(uint8_t*)0x7fff001ff026 = t479;
    *(uint8_t*)0x7fff001ff025 = t480;
    *(uint8_t*)0x7fff001ff024 = t481;
    *(uint8_t*)0x7fff001ff023 = t482;
    *(uint8_t*)0x7fff001ff022 = t483;
    *(uint8_t*)0x7fff001ff021 = t484;
    *(uint64_t*)0x7fff001ff020 = v4819;

    // 0x1804d0d5c: mov eax, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1804d0d6b: cmp r11, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x1804d0d76: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t486;

    // 0x1804d0d7c: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x1804d0d7f: and eax, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x1804d0dfa: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5925;

    // 0x1804d0e2b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5981;

    // 0x1804d0e7f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x6a;
    *(uint8_t*)0x7fff001fed0e = 0x81;
    *(uint8_t*)0x7fff001fed0d = 0xf9;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x94;
    *(uint8_t*)0x7fff001fed0a = 0x49;
    *(uint8_t*)0x7fff001fed09 = 0xcf;
    *(uint64_t*)0x7fff001fed08 = v6086;

    // 0x1804d0e8c: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1804d0ed0: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x3;
    *(uint8_t*)0x7fff001fed16 = 0x80;
    *(uint8_t*)0x7fff001fed15 = 0x2;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0x2a;
    *(uint8_t*)0x7fff001fed12 = 0xdc;
    *(uint8_t*)0x7fff001fed11 = 0x4f;
    *(uint64_t*)0x7fff001fed10 = v6182;

    // 0x1804d0edd: mov dword ptr [rbp - 0xfc], ecx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x1804d0f10: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6260;

    // 0x1804d0f1e: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0xab;
    *(uint8_t*)0x7fff001fece6 = 0x17;
    *(uint8_t*)0x7fff001fece5 = 0x24;
    *(uint8_t*)0x7fff001fece4 = 0x21;
    *(uint8_t*)0x7fff001fece3 = 0xc1;
    *(uint8_t*)0x7fff001fece2 = 0x9;
    *(uint8_t*)0x7fff001fece1 = 0x9d;
    *(uint64_t*)0x7fff001fece0 = v6289;

    // 0x1804d0ff1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x64;
    *(uint8_t*)0x7fff001fed56 = 0x77;
    *(uint8_t*)0x7fff001fed55 = 0x38;
    *(uint8_t*)0x7fff001fed54 = 0x88;
    *(uint8_t*)0x7fff001fed53 = 0x99;
    *(uint8_t*)0x7fff001fed52 = 0xe4;
    *(uint8_t*)0x7fff001fed51 = 0xa;
    *(uint64_t*)0x7fff001fed50 = v5921;

    // 0x1804d100b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6568;

    // 0x1804d1057: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1c9134aa03a1288b;

    // 0x1804d108f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6722;

    // 0x1804d109d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xa8;
    *(uint8_t*)0x7fff001fecee = 0xb3;
    *(uint8_t*)0x7fff001feced = 0xed;
    *(uint8_t*)0x7fff001fecec = 0x1b;
    *(uint8_t*)0x7fff001feceb = 0x39;
    *(uint8_t*)0x7fff001fecea = 0x46;
    *(uint8_t*)0x7fff001fece9 = 0xc2;
    *(uint64_t*)0x7fff001fece8 = v6753;

    // 0x1804d113d: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6938;

    // 0x1804d1157: cmp r11, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x1804d115d: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t491;

    // 0x1804d119b: cmp r15, rax
    *(bytes<0>*)<sym> = t492;

    // 0x1804d11a1: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = t493;
    *(uint32_t*)0x7fff001fee2c = t494;

    // 0x1804d11f6: cmp r11, rax
    *(bytes<0>*)<sym> = t495;

    // 0x1804d120e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7157;

    // 0x1804d1223: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7172;

    // 0x1804d122d: mov dword ptr [rbp - 0xf4], ebx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = t496;
    *(uint32_t*)0x7fff001fed3c = t497;

    // 0x1804d1277: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t498;
    *(uint8_t*)0x7fff001fed86 = t499;
    *(uint8_t*)0x7fff001fed85 = t500;
    *(uint8_t*)0x7fff001fed84 = t501;
    *(uint8_t*)0x7fff001fed83 = t502;
    *(uint8_t*)0x7fff001fed82 = t503;
    *(uint8_t*)0x7fff001fed81 = t504;
    *(uint64_t*)0x7fff001fed80 = v7251;

    // 0x1804d12ae: mov eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t494;

    // 0x1804d12b4: mov edx, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1804d12b9: movzx eax, al
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x1804d12bc: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t507;
    *(uint8_t*)0x7fff001fed9a = t508;
    *(uint8_t*)0x7fff001fed99 = t509;
    *(uint32_t*)0x7fff001fed98 = v7360;

    // 0x1804d130a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7432;

    // 0x1804d1326: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7449;

    // 0x1804d1342: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7466;

    // 0x1804d1374: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7517;

    // 0x1804d1381: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7487;

    // 0x1804d138f: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7547;

    // 0x1804d1486: and esi, 0xe901a
    *(bytes<0>*)<sym> = t510;

    // 0x1804d148e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t511;

    // 0x1804d1494: or eax, esi
    *(bytes<0>*)<sym> = t512;

    // 0x1804d1496: cmp rcx, r12
    *(bytes<0>*)<sym> = t513;

    // 0x1804d14ae: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7874;

    // 0x1804d14b9: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v7383;

    // 0x1804d14bc: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v7583;

    // 0x1804d14c0: mov qword ptr [rcx + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7657;

    // 0x1804d14c4: mov qword ptr [rcx + 0x78], r13
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7811;

    // 0x1804d14c8: mov qword ptr [rcx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7708;

    // 0x1804d14cf: mov qword ptr [rcx + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t528;
    *(uint8_t*)0x7fff001feefe = t529;
    *(uint8_t*)0x7fff001feefd = t530;
    *(uint8_t*)0x7fff001feefc = t531;
    *(uint8_t*)0x7fff001feefb = t532;
    *(uint8_t*)0x7fff001feefa = t533;
    *(uint8_t*)0x7fff001feef9 = t534;
    *(uint64_t*)0x7fff001feef8 = v7730;

    // 0x1804d14d9: adc r14d, 0
    *(bytes<0>*)<sym> = t535;

    // 0x1804d14dd: sub r14d, eax
    *(bytes<0>*)<sym> = t536;

    // 0x1804d14e0: add r14d, 0x7480d
    *(bytes<0>*)<sym> = t537;

    // 0x1804d14ff: mov qword ptr [rcx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t538;
    *(uint8_t*)0x7fff001fef0e = t539;
    *(uint8_t*)0x7fff001fef0d = t540;
    *(uint8_t*)0x7fff001fef0c = t541;
    *(uint8_t*)0x7fff001fef0b = t542;
    *(uint8_t*)0x7fff001fef0a = t543;
    *(uint8_t*)0x7fff001fef09 = t544;
    *(uint64_t*)0x7fff001fef08 = v8012;

    // 0x1804d1521: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v8049;

    // 0x1804d1540: mov qword ptr [r10 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8084;

    // 0x1804d155c: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
    *(uint64_t*)0x7fff001fef60 = v8119;

    // 0x1804d1578: mov qword ptr [r10 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t559;
    *(uint8_t*)0x7fff001fef7e = t560;
    *(uint8_t*)0x7fff001fef7d = t561;
    *(uint8_t*)0x7fff001fef7c = t562;
    *(uint8_t*)0x7fff001fef7b = t563;
    *(uint8_t*)0x7fff001fef7a = t564;
    *(uint8_t*)0x7fff001fef79 = t565;
    *(uint64_t*)0x7fff001fef78 = v8154;

    // 0x1804d15a2: mov r15d, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t497;

    // 0x1804d15d3: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1804d15dd: movzx edx, r11b
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x1804d1602: mov qword ptr [r10 + 0x158], r9
    *(uint64_t*)0x7fff001fef98 = v8319;

    // 0x1804d1609: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8311;

    // 0x1804d1610: mov eax, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x1804d1621: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v8366;

    // 0x1804d1633: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8387;

    // 0x1804d1682: mov qword ptr [r10 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t576;
    *(uint8_t*)0x7fff001fefbe = t577;
    *(uint8_t*)0x7fff001fefbd = t578;
    *(uint8_t*)0x7fff001fefbc = t579;
    *(uint8_t*)0x7fff001fefbb = t580;
    *(uint8_t*)0x7fff001fefba = t581;
    *(uint8_t*)0x7fff001fefb9 = t582;
    *(uint64_t*)0x7fff001fefb8 = v8488;

    // 0x1804d16a3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xca;
    *(uint8_t*)0x7fff001fedd6 = 0xa8;
    *(uint8_t*)0x7fff001fedd5 = 0x9e;
    *(uint8_t*)0x7fff001fedd4 = 0xd5;
    *(uint8_t*)0x7fff001fedd3 = 0x61;
    *(uint8_t*)0x7fff001fedd2 = 0x68;
    *(uint8_t*)0x7fff001fedd1 = 0x66;
    *(uint64_t*)0x7fff001fedd0 = v8518;

    // 0x1804d16c3: mov eax, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t494;

    // 0x1804d16c6: and eax, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1804d16c9: mov r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t491;

    // 0x1804d16d3: mov eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t486;

    // 0x1804d16df: movzx eax, al
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x1804d16e2: mov esi, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t477;

    // 0x1804d16e5: and esi, eax
    *(bytes<0>*)<sym> = t586;

    // 0x1804d16f8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe8;
    *(uint8_t*)0x7fff001fedbe = 0x26;
    *(uint8_t*)0x7fff001fedbd = 0x1f;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0x1c;
    *(uint8_t*)0x7fff001fedba = 0x8;
    *(uint8_t*)0x7fff001fedb9 = 0x1d;
    *(uint64_t*)0x7fff001fedb8 = v8630;

    // 0x1804d173f: mov r9d, edi
    *(bytes<0>*)<sym> = t587;

    // 0x1804d1742: sub r9d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1804d1745: imul r9d, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1804d1749: add r9d, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1804d174c: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t591;
    *(uint8_t*)0x7fff001fedb6 = t592;
    *(uint8_t*)0x7fff001fedb5 = t593;
    *(uint8_t*)0x7fff001fedb4 = t594;
    *(uint8_t*)0x7fff001fedb3 = t595;
    *(uint8_t*)0x7fff001fedb2 = t596;
    *(uint8_t*)0x7fff001fedb1 = t597;
    *(uint64_t*)0x7fff001fedb0 = v8716;

    // 0x1804d1758: sub edi, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x1804d175a: imul edi, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1804d175d: add edi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1804d17a2: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1804d17b4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t601;
    *(uint8_t*)0x7fff001fedc6 = t602;
    *(uint8_t*)0x7fff001fedc5 = t603;
    *(uint8_t*)0x7fff001fedc4 = t604;
    *(uint8_t*)0x7fff001fedc3 = t605;
    *(uint8_t*)0x7fff001fedc2 = t606;
    *(uint8_t*)0x7fff001fedc1 = t607;
    *(uint64_t*)0x7fff001fedc0 = v8764;

    // 0x1804d17b8: sub edx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x1804d17c0: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1804d17c6: sub r11d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1804d17c9: sub r11d, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1804d17cc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v8879;

    // 0x1804d17d7: mov edi, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x1804d17da: sub edi, esi
    *(bytes<0>*)<sym> = t619;

    // 0x1804d17dc: sub edi, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1804d17e8: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0x3c;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v8802;

    // 0x1804d1804: sub r13d, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x1804d1864: mov dword ptr [rcx + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0x0;

    // 0x1804d18c7: mov dword ptr [rdx + 0x19c], ecx
    *(uint32_t*)0x7fff001fefdc = 0x0;

    // 0x1804d18d1: sub r12d, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x1804d18e0: sub r8d, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x1804d18e7: sub eax, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x1804d18e9: add ecx, r12d
    *(bytes<0>*)<sym> = t625;

    // 0x1804d18ec: sub r8d, r12d
    *(bytes<0>*)<sym> = t626;

    // 0x1804d18ef: sub eax, r12d
    *(bytes<0>*)<sym> = t627;

    // 0x1804d190b: mov dword ptr [rdx + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = t628;
    *(uint8_t*)0x7fff001fefe2 = t629;
    *(uint8_t*)0x7fff001fefe1 = t630;
    *(uint32_t*)0x7fff001fefe0 = v9342;

    // 0x1804d1919: add eax, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x1804d1920: mov dword ptr [rdx + 0x1a4], edi
    *(uint8_t*)0x7fff001fefe7 = t632;
    *(uint8_t*)0x7fff001fefe6 = t633;
    *(uint8_t*)0x7fff001fefe5 = t634;
    *(uint8_t*)0x7fff001fefe4 = t635;
    *(uint32_t*)0x7fff001fefe4 = v9418;

    // 0x1804d192c: mov dword ptr [rdx + 0x1a8], r15d
    *(uint32_t*)0x7fff001fefe8 = 0x803c908e;

    // 0x1804d194a: mov dword ptr [rdx + 0x1ac], r9d
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x1803908c9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1803908ce;

    // 0x1803908d6: call 0x180025aa4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1803908db;

    // 0x180025aa4: push r15
    *(uint8_t*)0x7fff001feff7 = t636;
    *(uint8_t*)0x7fff001feff6 = t637;
    *(uint8_t*)0x7fff001feff5 = t638;
    *(uint8_t*)0x7fff001feff4 = t639;
    *(uint8_t*)0x7fff001feff3 = t640;
    *(uint8_t*)0x7fff001feff2 = t641;
    *(uint8_t*)0x7fff001feff1 = t642;
    *(uint64_t*)0x7fff001feff0 = v9688;

    // 0x180025aa6: push r14
    *(uint8_t*)0x7fff001fefef = t643;
    *(uint8_t*)0x7fff001fefee = t644;
    *(uint8_t*)0x7fff001fefed = t645;
    *(uint8_t*)0x7fff001fefec = t646;
    *(uint8_t*)0x7fff001fefeb = t647;
    *(uint8_t*)0x7fff001fefea = t648;
    *(uint8_t*)0x7fff001fefe9 = t649;
    *(uint64_t*)0x7fff001fefe8 = v9692;

    // 0x180025aa8: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9702;

    // 0x180025aaa: push rsi
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v9708;

    // 0x180025aab: push rdi
    *(uint8_t*)0x7fff001fefd7 = t657;
    *(uint8_t*)0x7fff001fefd6 = t658;
    *(uint8_t*)0x7fff001fefd5 = t659;
    *(uint8_t*)0x7fff001fefd4 = t660;
    *(uint8_t*)0x7fff001fefd3 = t661;
    *(uint8_t*)0x7fff001fefd2 = t662;
    *(uint8_t*)0x7fff001fefd1 = t663;
    *(uint64_t*)0x7fff001fefd0 = v9666;

    // 0x180025aac: push rbx
    *(uint8_t*)0x7fff001fefcf = t664;
    *(uint8_t*)0x7fff001fefce = t665;
    *(uint8_t*)0x7fff001fefcd = t666;
    *(uint8_t*)0x7fff001fefcc = t667;
    *(uint8_t*)0x7fff001fefcb = t668;
    *(uint8_t*)0x7fff001fefca = t669;
    *(uint8_t*)0x7fff001fefc9 = t670;
    *(uint64_t*)0x7fff001fefc8 = v9700;

    // 0x180025b20: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180025b65: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x2;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180025b68;

    // 0xb0efde227d692860: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t671;
    *(uint8_t*)0x5443b40fa5e11d8e = t671;

    // 0xb0efde227d692862: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t672;
    *(uint8_t*)0x5443b40fa5e11d8e = t672;

    // 0xb0efde227d692864: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t673;
    *(uint8_t*)0x5443b40fa5e11d8e = t673;

    // 0xb0efde227d692866: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t674;
    *(uint8_t*)0x5443b40fa5e11d8e = t674;

    // 0xb0efde227d692868: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t675;
    *(uint8_t*)0x5443b40fa5e11d8e = t675;

    // 0xb0efde227d69286a: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t676;
    *(uint8_t*)0x5443b40fa5e11d8e = t676;

    // 0xb0efde227d69286c: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t677;
    *(uint8_t*)0x5443b40fa5e11d8e = t677;

    // 0xb0efde227d69286e: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t678;
    *(uint8_t*)0x5443b40fa5e11d8e = t678;

    // 0xb0efde227d692870: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t679;
    *(uint8_t*)0x5443b40fa5e11d8e = t679;

    // 0xb0efde227d692872: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t680;
    *(uint8_t*)0x5443b40fa5e11d8e = t680;

    // 0xb0efde227d692874: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t681;
    *(uint8_t*)0x5443b40fa5e11d8e = t681;

    // 0xb0efde227d692876: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t682;
    *(uint8_t*)0x5443b40fa5e11d8e = t682;

    // 0xb0efde227d692878: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t683;
    *(uint8_t*)0x5443b40fa5e11d8e = t683;

    // 0xb0efde227d69287a: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t684;
    *(uint8_t*)0x5443b40fa5e11d8e = t684;

    // 0xb0efde227d69287c: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t685;
    *(uint8_t*)0x5443b40fa5e11d8e = t685;

    // 0xb0efde227d69287e: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t686;
    *(uint8_t*)0x5443b40fa5e11d8e = t686;

    // 0xb0efde227d692880: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t687;
    *(uint8_t*)0x5443b40fa5e11d8e = t687;

    // 0xb0efde227d692882: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t688;
    *(uint8_t*)0x5443b40fa5e11d8e = t688;

    // 0xb0efde227d692884: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t689;
    *(uint8_t*)0x5443b40fa5e11d8e = t689;

    // 0xb0efde227d692886: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t690;
    *(uint8_t*)0x5443b40fa5e11d8e = t690;

    // 0xb0efde227d692888: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t691;
    *(uint8_t*)0x5443b40fa5e11d8e = t691;

    // 0xb0efde227d69288a: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t692;
    *(uint8_t*)0x5443b40fa5e11d8e = t692;

    // 0xb0efde227d69288c: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t693;
    *(uint8_t*)0x5443b40fa5e11d8e = t693;

    // 0xb0efde227d69288e: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t694;
    *(uint8_t*)0x5443b40fa5e11d8e = t694;

    // 0xb0efde227d692890: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t695;
    *(uint8_t*)0x5443b40fa5e11d8e = t695;

    // 0xb0efde227d692892: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t696;
    *(uint8_t*)0x5443b40fa5e11d8e = t696;

    // 0xb0efde227d692894: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t697;
    *(uint8_t*)0x5443b40fa5e11d8e = t697;

    // 0xb0efde227d692896: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t698;
    *(uint8_t*)0x5443b40fa5e11d8e = t698;

    // 0xb0efde227d692898: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t699;
    *(uint8_t*)0x5443b40fa5e11d8e = t699;

    // 0xb0efde227d69289a: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t700;
    *(uint8_t*)0x5443b40fa5e11d8e = t700;

    // 0xb0efde227d69289c: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t701;
    *(uint8_t*)0x5443b40fa5e11d8e = t701;

    // 0xb0efde227d69289e: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t702;
    *(uint8_t*)0x5443b40fa5e11d8e = t702;

    // 0xb0efde227d6928a0: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t703;
    *(uint8_t*)0x5443b40fa5e11d8e = t703;

    // 0xb0efde227d6928a2: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t704;
    *(uint8_t*)0x5443b40fa5e11d8e = t704;

    // 0xb0efde227d6928a4: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t705;
    *(uint8_t*)0x5443b40fa5e11d8e = t705;

    // 0xb0efde227d6928a6: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t706;
    *(uint8_t*)0x5443b40fa5e11d8e = t706;

    // 0xb0efde227d6928a8: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t707;
    *(uint8_t*)0x5443b40fa5e11d8e = t707;

    // 0xb0efde227d6928aa: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t708;
    *(uint8_t*)0x5443b40fa5e11d8e = t708;

    // 0xb0efde227d6928ac: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t709;
    *(uint8_t*)0x5443b40fa5e11d8e = t709;

    // 0xb0efde227d6928ae: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t710;
    *(uint8_t*)0x5443b40fa5e11d8e = t710;

    // 0xb0efde227d6928b0: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t711;
    *(uint8_t*)0x5443b40fa5e11d8e = t711;

    // 0xb0efde227d6928b2: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t712;
    *(uint8_t*)0x5443b40fa5e11d8e = t712;

    // 0xb0efde227d6928b4: add byte ptr [rax], al
    *(uint8_t*)0x5443b40fa5e11d8e = t713;
    *(uint8_t*)0x5443b40fa5e11d8e = t713;
```
