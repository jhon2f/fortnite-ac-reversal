# Devirtualized pseudocode — chain driver_140418be7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140418be7` |
| seed | `0xc61a11b3503955fe` |
| insns_emulated | `3675` |
| expected_insns | `994` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a3e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 967 |
| raw mem_writes | 6426 |
| stmts after lifting | 2313 |
| constant-only writes before fold | 1140 |
| constant-only writes after fold  | 1140 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 540 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a40
```

## CSE common sub-expressions

```
    t1 = (v3044 ^ v3042)
    t2 = (v3046 * v3042)
    t3 = (v3057 >> 0x3c)
    t4 = (v3066 >> 0x20)
    t5 = (v3068 >> (zext<64>(extract<7:0>(v3059)) & 0x3f))
    t6 = (v3084 ^ v3082)
    t7 = (v3086 * v3082)
    t8 = (v3097 >> 0x3c)
    t9 = (v3106 >> 0x20)
   t10 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t11 = (v3075 ^ v3053)
   t12 = (v3122 * v3042)
   t13 = (v3115 ^ v3093)
   t14 = (v3133 * v3082)
   t15 = (v3140 ^ v3129)
   t16 = (v3151 + v3144)
   t17 = (v3163 ^ v3161)
   t18 = (v3165 * v3161)
   t19 = (v3176 >> 0x3c)
   t20 = (v3185 >> 0x20)
   t21 = (v3187 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
   t22 = (v3194 ^ v3172)
   t23 = (v3201 * v3161)
   t24 = (v3208 ^ v3129)
   t25 = (v3219 ^ v3212)
   t26 = (v3230 ^ v3228)
   t27 = (v3243 * v3228)
   t28 = (v3254 >> 0x3c)
   t29 = (v3263 >> 0x20)
   t30 = (v3265 >> (zext<64>(extract<7:0>(v3256)) & 0x3f))
   t31 = (v3272 ^ v3250)
   t32 = (v3279 * v3228)
   t33 = (v3286 ^ v3129)
   t34 = (v3297 ^ v3290)
   t35 = (v3299 | v3221)
   t36 = concat(0x0, ((v3318 == 1) ? 0x1 : 0x0))
   t37 = (v2932 ^ v3322)
   t38 = (v3324 * v3322)
   t39 = (v3335 >> 0x3c)
   t40 = (v3344 >> 0x20)
   t41 = (v3346 >> (zext<64>(extract<7:0>(v3337)) & 0x3f))
   t42 = (v3353 ^ v3331)
   t43 = (v3360 * v3322)
   t44 = (v3367 ^ v3129)
   t45 = zext<?>(v3461)
   t46 = concat(0x0, ((v3386 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3547)
   t48 = (v3548 * v3153)
   t49 = (v3583 - v3477)
   t50 = (v3593 - v3576)
   t51 = (v3603 + v3595)
   t52 = (v3520 + v3559)
   t53 = (v3576 + v3477)
   t54 = (v3779 - v3772)
   t55 = (v3789 + v3781)
   t56 = (v3772 + v3664)
   t57 = (v3585 - v3830)
   t58 = (v3845 + v3837)
   t59 = (v3830 + v3664)
   t60 = (v4361 * v3507)
   t61 = (v4475 ^ v4473)
   t62 = (v4477 * v4473)
   t63 = (v4488 >> 0x3c)
   t64 = (v4497 >> 0x20)
   t65 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t66 = (v4506 ^ v4484)
   t67 = (v4532 * v4473)
   t68 = (v4545 ^ v4543)
   t69 = (v4547 * v4543)
   t70 = (v4558 >> 0x3c)
   t71 = (v4567 >> 0x20)
   t72 = (v4569 >> (zext<64>(extract<7:0>(v4560)) & 0x3f))
   t73 = (v4576 ^ v4554)
   t74 = (v4583 * v4543)
   t75 = (v4618 - v4620)
   t76 = (v4590 ^ v4539)
   t77 = concat(0x0, ((v4669 == 1) ? 0x1 : 0x0))
   t78 = (v4688 ^ v4686)
   t79 = (v4690 * v4686)
   t80 = (v4701 >> 0x3c)
   t81 = (v4710 >> 0x20)
   t82 = (v4712 >> (zext<64>(extract<7:0>(v4703)) & 0x3f))
   t83 = (v4719 ^ v4697)
   t84 = (v4726 * v4686)
   t85 = (v4733 ^ v4539)
   t86 = concat(0x0, ((v4759 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4763)
   t88 = (v4775 ^ v4773)
   t89 = (v4777 * v4773)
   t90 = (v4788 >> 0x3c)
   t91 = (v4797 >> 0x20)
   t92 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
   t93 = (v4806 ^ v4784)
   t94 = (v4813 * v4773)
   t95 = zext<?>(v4824)
   t96 = concat(extract<63:8>(v4825), (((v4669 == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, (0x1 & (((v4669 == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0))))
   t98 = (v4820 ^ v4539)
   t99 = concat(0x0, ((v4865 == 1) ? 0x1 : 0x0))
  t100 = (v3479 ^ v4876)
  t101 = (v4878 * v4876)
  t102 = (v4889 >> 0x3c)
  t103 = (v4898 >> 0x20)
  t104 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t105 = (v4907 ^ v4885)
  t106 = (v4914 * v4876)
  t107 = (v4921 ^ v4539)
  t108 = (v4620 + v4634)
  t109 = (v4925 - v4932)
  t110 = (v4984 + v4934)
  t111 = zext<?>(v5057)
  t112 = zext<?>(v5060)
  t113 = (v4986 * v5061)
  t114 = (v4932 + v5079)
  t115 = (v5102 - v5094)
  t116 = (v5393 - v5094)
  t117 = (v5400 - v5125)
  t118 = (v5427 + v5408)
  t119 = (v5094 + v5461)
  t120 = (v5482 - v5474)
  t121 = (v5496 ^ v5492)
  t122 = (v5498 * v5492)
  t123 = (v5509 >> 0x3c)
  t124 = (v5518 >> 0x20)
  t125 = (v5520 >> (zext<64>(extract<7:0>(v5511)) & 0x3f))
  t126 = (v5536 ^ v5534)
  t127 = (v5538 * v5534)
  t128 = (v5549 >> 0x3c)
  t129 = (v5558 >> 0x20)
  t130 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
  t131 = (v5527 ^ v5505)
  t132 = (v5574 * v5492)
  t133 = (v5567 ^ v5545)
  t134 = (v5585 * v5534)
  t135 = (v5592 ^ v5581)
  t136 = (v5647 ^ v5645)
  t137 = (v5649 * v5645)
  t138 = (v5660 >> 0x3c)
  t139 = (v5669 >> 0x20)
  t140 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
  t141 = (v5678 ^ v5656)
  t142 = (v5685 * v5645)
  t143 = (v5692 ^ v5581)
  t144 = concat(extract<63:8>(v5624), ((v5711 == 1) ? 0x1 : 0x0))
  t145 = (v5721 ^ v5719)
  t146 = (v5723 * v5719)
  t147 = (v5734 >> 0x3c)
  t148 = (v5743 >> 0x20)
  t149 = (v5745 >> (zext<64>(extract<7:0>(v5736)) & 0x3f))
  t150 = (v5752 ^ v5730)
  t151 = (v5759 * v5719)
  t152 = (v5766 ^ v5581)
  t153 = concat(extract<63:8>(v5770), ((v5785 == 1) ? 0x1 : 0x0))
  t154 = (v5494 ^ v5793)
  t155 = (v5795 * v5793)
  t156 = (v5806 >> 0x3c)
  t157 = (v5815 >> 0x20)
  t158 = (v5819 >> (zext<64>(extract<7:0>(v5808)) & 0x3f))
  t159 = (v5826 ^ v5817)
  t160 = (v5850 * v5793)
  t161 = (v5857 ^ v5581)
  t162 = (v5079 + v4630)
  t163 = (v5861 - v3555)
  t164 = (v5895 - v5868)
  t165 = (v5897 - v5125)
  t166 = (v5929 + v5921)
  t167 = (v5868 + v3613)
  t168 = (v5939 + v5461)
  t169 = (v5963 + v5955)
  t170 = concat(extract<63:8>(v5624), (((v5711 == 1) ? 0x1 : 0x0) & ((v5639 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v5624), ((((v5711 == 1) ? 0x1 : 0x0) & ((v5639 == 1) ? 0x1 : 0x0)) & ((v5785 == 1) ? 0x1 : 0x0)))
  t172 = zext<?>(v5988)
  t173 = (v6025 * v6027)
  t174 = (v6035 | v6037)
  t175 = (v6039 * v6027)
  t176 = (v6063 * v6061)
  t177 = (v6065 + v6029)
  t178 = (v6057 * v6023)
  t179 = (v6081 * v6027)
  t180 = (v6027 * v6061)
  t181 = (v6083 + v6077)
  t182 = (v6077 - v6139)
  t183 = (v6143 + v6087)
  t184 = (v6161 - v6139)
  t185 = (v6139 + v6069)
  t186 = (v6271 - v6273)
  t187 = (v6382 | v6033)
  t188 = (v6396 * v6389)
  t189 = (v6402 + v6398)
  t190 = (v6404 * v2792)
  t191 = zext<?>(v6433)
  t192 = zext<?>(v6441)
  t193 = zext<?>(v6462)
  t194 = zext<?>(v6465)
  t195 = zext<?>(v6473)
  t196 = (v6497 >> 0x19)
  t197 = zext<?>(v6506)
  t198 = zext<?>(v6509)
  t199 = zext<?>(v6517)
  t200 = zext<?>(v6520)
  t201 = concat(0x0, (((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6572)
  t203 = zext<?>(v6588)
  t204 = zext<?>(v6597)
  t205 = (v6589 << 0x19)
  t206 = (v6431 >> 0x32)
  t207 = zext<?>(v6646)
  t208 = concat(0x0, (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6780)
  t210 = zext<?>(v6789)
  t211 = concat(0x0, ((v6810 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6814)
  t213 = zext<?>(v6822)
  t214 = zext<?>(v6830)
  t215 = zext<?>(v6841)
  t216 = zext<?>(v6858)
  t217 = (v6869 & v6612)
  t218 = (v6867 << 0x32)
  t219 = (v6871 | v6878)
  t220 = (v6892 - v6885)
  t221 = (v7021 * v6389)
  t222 = (v7027 + v7023)
  t223 = (v7029 * v3477)
  t224 = zext<?>(v7148)
  t225 = zext<?>(v7151)
  t226 = zext<?>(v7161)
  t227 = zext<?>(v7169)
  t228 = zext<?>(v7179)
  t229 = (v7140 * v7180)
  t230 = (v7132 * v7180)
  t231 = (v7187 + zext<?>(v7197))
  t232 = concat(extract<63:8>(v7180), ((v5785 == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v7180), (((v5785 == 1) ? 0x1 : 0x0) & ((v5711 == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v7180), ((((v5785 == 1) ? 0x1 : 0x0) & ((v5711 == 1) ? 0x1 : 0x0)) & ((v5639 == 1) ? 0x1 : 0x0)))
  t235 = zext<?>(v7228)
  t236 = -(v7191)
  t237 = -((v7187 + zext<?>(v7334)))
  t238 = (v7352 + v7195)
  t239 = ((v7348 + v7203) + zext<?>(v7358))
  t240 = (v7396 * v7398)
  t241 = (v7404 * v7398)
  t242 = (v7410 * v7412)
  t243 = (v7414 + v7400)
  t244 = (v7406 * v7394)
  t245 = (v7430 * v7412)
  t246 = (v7436 + v7426)
  t247 = (v7432 + v7426)
  t248 = (v7418 + v7456)
  t249 = (v7446 - v7456)
  t250 = (v7508 - v3555)
  t251 = (v7522 - v7518)
  t252 = (v7532 + v7524)
  t253 = (v7518 + v3613)
  t254 = (v7550 + v7542)
  t255 = (v7605 * v5061)
  t256 = (v7599 - v7613)
  t257 = (v7625 + v7617)
  t258 = (v7617 - v7635)
  t259 = (v7647 + v7639)
  t260 = (v7669 + v7661)
  t261 = (v7693 + v7691)
  t262 = (v7707 + v7613)
  t263 = (v7715 + v7635)
  t264 = (v7755 + v7747)
  t265 = (v7757 + v6004)
  t266 = zext<?>(v7855)
  t267 = (v7942 * v7940)
  t268 = (v7948 >> 0x20)
  t269 = (v7957 >> 0x3c)
  t270 = (v7950 >> (zext<64>(extract<7:0>(v7959)) & 0x3f))
  t271 = (v7966 ^ v7944)
  t272 = (v7975 * v7940)
  t273 = (v7982 ^ v7936)
  t274 = (v7938 << 0x30)
  t275 = (v7993 | v7831)
  t276 = (v8007 * v7986)
  t277 = -(v8009)
  t278 = (v8025 * v7986)
  t279 = (v8031 ^ v7936)
  t280 = (v8033 ^ v8027)
  t281 = (v8047 * v7986)
  t282 = (v8053 - v8049)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2403)
  t347 = extract<55:48>(v2403)
  t348 = extract<47:40>(v2403)
  t349 = extract<39:32>(v2403)
  t350 = extract<31:24>(v2403)
  t351 = extract<23:16>(v2403)
  t352 = extract<15:8>(v2403)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v2932)
  t368 = extract<55:48>(v2932)
  t369 = extract<47:40>(v2932)
  t370 = extract<39:32>(v2932)
  t371 = extract<31:24>(v2932)
  t372 = extract<23:16>(v2932)
  t373 = extract<15:8>(v2932)
  t374 = (v3371 - v3378)
  t375 = extract<63:56>(v3394)
  t376 = extract<55:48>(v3394)
  t377 = extract<47:40>(v3394)
  t378 = extract<39:32>(v3394)
  t379 = extract<31:24>(v3394)
  t380 = extract<23:16>(v3394)
  t381 = extract<15:8>(v3394)
  t382 = extract<63:56>(v3407)
  t383 = extract<55:48>(v3407)
  t384 = extract<47:40>(v3407)
  t385 = extract<39:32>(v3407)
  t386 = extract<31:24>(v3407)
  t387 = extract<23:16>(v3407)
  t388 = extract<15:8>(v3407)
  t389 = extract<63:56>(v3420)
  t390 = extract<55:48>(v3420)
  t391 = extract<47:40>(v3420)
  t392 = extract<39:32>(v3420)
  t393 = extract<31:24>(v3420)
  t394 = extract<23:16>(v3420)
  t395 = extract<15:8>(v3420)
  t396 = extract<63:56>(v3435)
  t397 = extract<55:48>(v3435)
  t398 = extract<47:40>(v3435)
  t399 = extract<39:32>(v3435)
  t400 = extract<31:24>(v3435)
  t401 = extract<23:16>(v3435)
  t402 = extract<15:8>(v3435)
  t403 = extract<31:0>(v2053)
  t404 = extract<63:56>(v3464)
  t405 = extract<55:48>(v3464)
  t406 = extract<47:40>(v3464)
  t407 = extract<39:32>(v3464)
  t408 = extract<31:24>(v3464)
  t409 = extract<23:16>(v3464)
  t410 = extract<15:8>(v3464)
  t411 = extract<63:56>(v3507)
  t412 = extract<55:48>(v3507)
  t413 = extract<47:40>(v3507)
  t414 = extract<39:32>(v3507)
  t415 = extract<31:24>(v3507)
  t416 = extract<23:16>(v3507)
  t417 = extract<15:8>(v3507)
  t418 = (extract<31:0>(v3545) & extract<31:0>(v3320))
  t419 = extract<63:56>(v3555)
  t420 = extract<55:48>(v3555)
  t421 = extract<47:40>(v3555)
  t422 = extract<39:32>(v3555)
  t423 = extract<31:24>(v3555)
  t424 = extract<23:16>(v3555)
  t425 = extract<15:8>(v3555)
  t426 = extract<63:56>(v3613)
  t427 = extract<55:48>(v3613)
  t428 = extract<47:40>(v3613)
  t429 = extract<39:32>(v3613)
  t430 = extract<31:24>(v3613)
  t431 = extract<23:16>(v3613)
  t432 = extract<15:8>(v3613)
  t433 = extract<63:56>(v3477)
  t434 = extract<55:48>(v3477)
  t435 = extract<47:40>(v3477)
  t436 = extract<39:32>(v3477)
  t437 = extract<31:24>(v3477)
  t438 = extract<23:16>(v3477)
  t439 = extract<15:8>(v3477)
  t440 = extract<63:56>(v3479)
  t441 = extract<55:48>(v3479)
  t442 = extract<47:40>(v3479)
  t443 = extract<39:32>(v3479)
  t444 = extract<31:24>(v3479)
  t445 = extract<23:16>(v3479)
  t446 = extract<15:8>(v3479)
  t447 = extract<7:0>(v2053)
  t448 = extract<63:56>(v4369)
  t449 = extract<55:48>(v4369)
  t450 = extract<47:40>(v4369)
  t451 = extract<39:32>(v4369)
  t452 = extract<31:24>(v4369)
  t453 = extract<23:16>(v4369)
  t454 = extract<15:8>(v4369)
  t455 = extract<63:56>(v4630)
  t456 = extract<55:48>(v4630)
  t457 = extract<47:40>(v4630)
  t458 = extract<39:32>(v4630)
  t459 = extract<31:24>(v4630)
  t460 = extract<23:16>(v4630)
  t461 = extract<15:8>(v4630)
  t462 = (v4647 - v4654)
  t463 = (v4737 - v4744)
  t464 = extract<31:0>(v4761)
  t465 = ((v4759 == 1) ? 0x1 : 0x0)
  t466 = extract<31:0>(v4673)
  t467 = (v4843 - v4850)
  t468 = ((v4865 == 1) ? 0x1 : 0x0)
  t469 = extract<31:0>(v4867)
  t470 = (0x1 & (((v4669 == 1) ? 0x1 : 0x0) & ((v4759 == 1) ? 0x1 : 0x0)))
  t471 = zext<?>(v5056)
  t472 = (v5057 & extract<31:0>(v4867))
  t473 = extract<63:56>(v5061)
  t474 = extract<55:48>(v5061)
  t475 = extract<47:40>(v5061)
  t476 = extract<39:32>(v5061)
  t477 = extract<31:24>(v5060)
  t478 = extract<23:16>(v5060)
  t479 = extract<15:8>(v5060)
  t480 = extract<63:56>(v5461)
  t481 = extract<55:48>(v5461)
  t482 = extract<47:40>(v5461)
  t483 = extract<39:32>(v5461)
  t484 = extract<31:24>(v5461)
  t485 = extract<23:16>(v5461)
  t486 = extract<15:8>(v5461)
  t487 = (v5624 - v5631)
  t488 = ((v5639 == 1) ? 0x1 : 0x0)
  t489 = (v5696 - v5703)
  t490 = ((v5711 == 1) ? 0x1 : 0x0)
  t491 = (v5770 - v5777)
  t492 = ((v5785 == 1) ? 0x1 : 0x0)
  t493 = extract<63:56>(v5876)
  t494 = extract<55:48>(v5876)
  t495 = extract<47:40>(v5876)
  t496 = extract<39:32>(v5876)
  t497 = extract<31:24>(v5876)
  t498 = extract<23:16>(v5876)
  t499 = extract<15:8>(v5876)
  t500 = ((((v5711 == 1) ? 0x1 : 0x0) & ((v5639 == 1) ? 0x1 : 0x0)) & ((v5785 == 1) ? 0x1 : 0x0))
  t501 = zext<?>(v5987)
  t502 = extract<63:56>(v6004)
  t503 = extract<55:48>(v6004)
  t504 = extract<47:40>(v6004)
  t505 = extract<39:32>(v6004)
  t506 = extract<31:24>(v6004)
  t507 = extract<23:16>(v6004)
  t508 = extract<15:8>(v6004)
  t509 = extract<63:56>(v6039)
  t510 = extract<55:48>(v6039)
  t511 = extract<47:40>(v6039)
  t512 = extract<39:32>(v6039)
  t513 = extract<31:24>(v6039)
  t514 = extract<23:16>(v6039)
  t515 = extract<15:8>(v6039)
  t516 = extract<63:56>(v6347)
  t517 = extract<55:48>(v6347)
  t518 = extract<47:40>(v6347)
  t519 = extract<39:32>(v6347)
  t520 = extract<31:24>(v6347)
  t521 = extract<23:16>(v6347)
  t522 = extract<15:8>(v6347)
  t523 = extract<63:56>(v6412)
  t524 = extract<55:48>(v6412)
  t525 = extract<47:40>(v6412)
  t526 = extract<39:32>(v6412)
  t527 = extract<31:24>(v6412)
  t528 = extract<23:16>(v6412)
  t529 = extract<15:8>(v6412)
  t530 = extract<31:0>(v6431)
  t531 = (v6462 & 0x1ffffff)
  t532 = (v6441 & 0x1ffffff)
  t533 = extract<31:0>(v6499)
  t534 = (v6506 & 0x1ffffff)
  t535 = -(v6473)
  t536 = (v6517 & 0x1ffffff)
  t537 = -(extract<31:0>(v6560))
  t538 = (0x1ffffff & v6588)
  t539 = extract<31:0>(v6619)
  t540 = (v6597 - v6572)
  t541 = extract<63:56>(v6726)
  t542 = extract<55:48>(v6726)
  t543 = extract<47:40>(v6726)
  t544 = extract<39:32>(v6726)
  t545 = extract<31:24>(v6726)
  t546 = extract<23:16>(v6726)
  t547 = extract<15:8>(v6726)
  t548 = extract<63:56>(v6243)
  t549 = extract<55:48>(v6243)
  t550 = extract<47:40>(v6243)
  t551 = extract<39:32>(v6243)
  t552 = extract<31:24>(v6243)
  t553 = extract<23:16>(v6243)
  t554 = extract<15:8>(v6243)
  t555 = extract<63:56>(v6750)
  t556 = extract<55:48>(v6750)
  t557 = extract<47:40>(v6750)
  t558 = extract<39:32>(v6750)
  t559 = extract<31:24>(v6750)
  t560 = extract<23:16>(v6750)
  t561 = extract<15:8>(v6750)
  t562 = extract<63:56>(v6765)
  t563 = extract<55:48>(v6765)
  t564 = extract<47:40>(v6765)
  t565 = extract<39:32>(v6765)
  t566 = extract<31:24>(v6765)
  t567 = extract<23:16>(v6765)
  t568 = extract<15:8>(v6765)
  t569 = (v6520 + extract<31:0>(v6560))
  t570 = -(v6780)
  t571 = (v6789 & 0x1ffffff)
  t572 = (extract<31:0>(v6812) & extract<31:0>(v6560))
  t573 = (v6814 | extract<31:0>(v6763))
  t574 = (v6822 + v6646)
  t575 = (v6841 - v6830)
  t576 = extract<63:56>(v6906)
  t577 = extract<55:48>(v6906)
  t578 = extract<47:40>(v6906)
  t579 = extract<39:32>(v6906)
  t580 = extract<31:24>(v6906)
  t581 = extract<23:16>(v6906)
  t582 = extract<15:8>(v6906)
  t583 = extract<63:56>(v7037)
  t584 = extract<55:48>(v7037)
  t585 = extract<47:40>(v7037)
  t586 = extract<39:32>(v7037)
  t587 = extract<31:24>(v7037)
  t588 = extract<23:16>(v7037)
  t589 = extract<15:8>(v7037)
  t590 = (v7148 & 0x1)
  t591 = (extract<31:0>(v7159) & extract<31:0>(v4867))
  t592 = (v7161 & v7151)
  t593 = (v7169 | 0x1)
  t594 = ((((v5785 == 1) ? 0x1 : 0x0) & ((v5711 == 1) ? 0x1 : 0x0)) & ((v5639 == 1) ? 0x1 : 0x0))
  t595 = zext<?>(v7227)
  t596 = extract<63:56>(v7364)
  t597 = extract<55:48>(v7364)
  t598 = extract<47:40>(v7364)
  t599 = extract<39:32>(v7364)
  t600 = extract<31:24>(v7364)
  t601 = extract<23:16>(v7364)
  t602 = extract<15:8>(v7364)
  t603 = extract<63:56>(v7356)
  t604 = extract<55:48>(v7356)
  t605 = extract<47:40>(v7356)
  t606 = extract<39:32>(v7356)
  t607 = extract<31:24>(v7356)
  t608 = extract<23:16>(v7356)
  t609 = extract<15:8>(v7356)
  t610 = extract<63:56>(v7489)
  t611 = extract<55:48>(v7489)
  t612 = extract<47:40>(v7489)
  t613 = extract<39:32>(v7489)
  t614 = extract<31:24>(v7489)
  t615 = extract<23:16>(v7489)
  t616 = extract<15:8>(v7489)
  t617 = extract<63:56>(v7564)
  t618 = extract<55:48>(v7564)
  t619 = extract<47:40>(v7564)
  t620 = extract<39:32>(v7564)
  t621 = extract<31:24>(v7564)
  t622 = extract<23:16>(v7564)
  t623 = extract<15:8>(v7564)
  t624 = concat(v7373, v7374, v7375, v7376, v7377, v7378, v7379, v7380, v7384, v7385, v7386, v7387, v7388, v7389, v7390, v7391)
  t625 = extract<63:56>(v7813)
  t626 = extract<55:48>(v7813)
  t627 = extract<47:40>(v7813)
  t628 = extract<39:32>(v7813)
  t629 = extract<31:24>(v7813)
  t630 = extract<23:16>(v7813)
  t631 = extract<15:8>(v7813)
  t632 = extract<63:56>(v7821)
  t633 = extract<55:48>(v7821)
  t634 = extract<47:40>(v7821)
  t635 = extract<39:32>(v7821)
  t636 = extract<31:24>(v7821)
  t637 = extract<23:16>(v7821)
  t638 = extract<15:8>(v7821)
  t639 = extract<63:56>(v7853)
  t640 = extract<55:48>(v7853)
  t641 = extract<47:40>(v7853)
  t642 = extract<39:32>(v7853)
  t643 = extract<31:24>(v7853)
  t644 = extract<23:16>(v7853)
  t645 = extract<15:8>(v7853)
  t646 = extract<63:56>(v7851)
  t647 = extract<55:48>(v7851)
  t648 = extract<47:40>(v7851)
  t649 = extract<39:32>(v7851)
  t650 = extract<31:24>(v7851)
  t651 = extract<23:16>(v7851)
  t652 = extract<15:8>(v7851)
  t653 = extract<7:0>(v8000)
  t654 = (0x2 * extract<7:0>(v8000))
  t655 = (0x3 * extract<7:0>(v8000))
  t656 = (0x4 * extract<7:0>(v8000))
  t657 = (0x5 * extract<7:0>(v8000))
  t658 = (0x6 * extract<7:0>(v8000))
  t659 = (0x7 * extract<7:0>(v8000))
  t660 = (0x8 * extract<7:0>(v8000))
  t661 = (0x9 * extract<7:0>(v8000))
  t662 = (0xa * extract<7:0>(v8000))
  t663 = (0xb * extract<7:0>(v8000))
  t664 = (0xc * extract<7:0>(v8000))
  t665 = (0xd * extract<7:0>(v8000))
  t666 = (0xe * extract<7:0>(v8000))
  t667 = (0xf * extract<7:0>(v8000))
  t668 = (0x10 * extract<7:0>(v8000))
  t669 = (0x11 * extract<7:0>(v8000))
  t670 = (0x12 * extract<7:0>(v8000))
  t671 = (0x13 * extract<7:0>(v8000))
  t672 = (0x14 * extract<7:0>(v8000))
  t673 = (0x15 * extract<7:0>(v8000))
  t674 = (0x16 * extract<7:0>(v8000))
  t675 = (0x17 * extract<7:0>(v8000))
  t676 = (0x18 * extract<7:0>(v8000))
  t677 = (0x19 * extract<7:0>(v8000))
  t678 = (0x1a * extract<7:0>(v8000))
  t679 = (0x1b * extract<7:0>(v8000))
  t680 = (0x1c * extract<7:0>(v8000))
  t681 = (0x1d * extract<7:0>(v8000))
  t682 = (0x1e * extract<7:0>(v8000))
  t683 = (0x1f * extract<7:0>(v8000))
  t684 = (0x20 * extract<7:0>(v8000))
  t685 = (0x21 * extract<7:0>(v8000))
  t686 = (0x22 * extract<7:0>(v8000))
  t687 = (0x23 * extract<7:0>(v8000))
  t688 = (0x24 * extract<7:0>(v8000))
  t689 = (0x25 * extract<7:0>(v8000))
  t690 = (0x26 * extract<7:0>(v8000))
  t691 = (0x27 * extract<7:0>(v8000))
  t692 = (0x28 * extract<7:0>(v8000))
  t693 = (0x29 * extract<7:0>(v8000))
  t694 = (0x2a * extract<7:0>(v8000))
  t695 = (0x2b * extract<7:0>(v8000))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14000b085: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ef2e46: mov rbp, rsp
    rbp = v2770;

    // 0x141ef2e50: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141ef2e58: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141ef2e7b: mov rcx, r15
    rcx = v2807;

    // 0x141ef2ed1: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x141ef2ef0: imul rcx, rsi
    rcx = v2838;

    // 0x141ef2f32: mov r8, rbx
    r8 = v2932;

    // 0x141ef2f35: xor r8, rdi
    r8 = t1;

    // 0x141ef2f38: imul r8, rdi
    r8 = t2;

    // 0x141ef2f3c: mov rcx, r8
    rcx = v3053;

    // 0x141ef2f3f: shr rcx, 0x3c
    rcx = t3;

    // 0x141ef2f43: mov rsi, r8
    rsi = v3053;

    // 0x141ef2f46: shr rsi, 0x20
    rsi = t4;

    // 0x141ef2f4a: shr rsi, cl
    rsi = t5;

    // 0x141ef2f57: mov r10, rbx
    r10 = v2932;

    // 0x141ef2f5a: xor r10, r9
    r10 = t6;

    // 0x141ef2f5d: imul r10, r9
    r10 = t7;

    // 0x141ef2f61: mov rcx, r10
    rcx = v3093;

    // 0x141ef2f64: shr rcx, 0x3c
    rcx = t8;

    // 0x141ef2f68: mov r11, r10
    r11 = v3093;

    // 0x141ef2f6b: shr r11, 0x20
    r11 = t9;

    // 0x141ef2f6f: shr r11, cl
    r11 = t10;

    // 0x141ef2f72: xor rsi, r8
    rsi = t11;

    // 0x141ef2f75: imul rsi, rdi
    rsi = t12;

    // 0x141ef2f79: xor r11, r10
    r11 = t13;

    // 0x141ef2f7c: imul r11, r9
    r11 = t14;

    // 0x141ef2f80: xor r11, rsi
    r11 = t15;

    // 0x141ef2f8d: add r14, r11
    r14 = t16;

    // 0x141ef2f9a: mov r9, rbx
    r9 = v2932;

    // 0x141ef2f9d: xor r9, r8
    r9 = t17;

    // 0x141ef2fa0: imul r9, r8
    r9 = t18;

    // 0x141ef2fa4: mov rcx, r9
    rcx = v3172;

    // 0x141ef2fa7: shr rcx, 0x3c
    rcx = t19;

    // 0x141ef2fab: mov r10, r9
    r10 = v3172;

    // 0x141ef2fae: shr r10, 0x20
    r10 = t20;

    // 0x141ef2fb2: shr r10, cl
    r10 = t21;

    // 0x141ef2fb5: xor r10, r9
    r10 = t22;

    // 0x141ef2fb8: imul r10, r8
    r10 = t23;

    // 0x141ef2fbc: xor r10, rsi
    r10 = t24;

    // 0x141ef2fc9: xor r8, r10
    r8 = t25;

    // 0x141ef2fd6: mov r10, rbx
    r10 = v2932;

    // 0x141ef2fe0: xor r10, r9
    r10 = t26;

    // 0x141ef2fe3: imul r10, r9
    r10 = t27;

    // 0x141ef2fe7: mov rcx, r10
    rcx = v3250;

    // 0x141ef2fea: shr rcx, 0x3c
    rcx = t28;

    // 0x141ef2fee: mov r11, r10
    r11 = v3250;

    // 0x141ef2ff1: shr r11, 0x20
    r11 = t29;

    // 0x141ef2ff5: shr r11, cl
    r11 = t30;

    // 0x141ef2ff8: xor r11, r10
    r11 = t31;

    // 0x141ef2ffb: imul r11, r9
    r11 = t32;

    // 0x141ef2fff: xor r11, rsi
    r11 = t33;

    // 0x141ef300c: xor rcx, r11
    rcx = t34;

    // 0x141ef3011: or rcx, r8
    rcx = t35;

    // 0x141ef3014: sete dil
    rdi = t36;

    // 0x141ef3022: xor rbx, r8
    rbx = t37;

    // 0x141ef3025: imul rbx, r8
    rbx = t38;

    // 0x141ef3029: mov rcx, rbx
    rcx = v3331;

    // 0x141ef302c: shr rcx, 0x3c
    rcx = t39;

    // 0x141ef3030: mov r10, rbx
    r10 = v3331;

    // 0x141ef3033: shr r10, 0x20
    r10 = t40;

    // 0x141ef3037: shr r10, cl
    r10 = t41;

    // 0x141ef303a: xor r10, rbx
    r10 = t42;

    // 0x141ef303d: imul r10, r8
    r10 = t43;

    // 0x141ef3041: xor r10, rsi
    r10 = t44;

    // 0x141ef305f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ef3068: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ef3074: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ef3080: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141ef3088: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141ef3097: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141ef30a3: mov ecx, dword ptr [r12 + 0xf8]
    rcx = t45;

    // 0x141ef30ab: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141ef30ba: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141ef30c2: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ef30e8: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141ef30f7: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x141ef3110: sete dl
    rdx = t46;

    // 0x141ef3113: and edx, edi
    rdx = t47;

    // 0x141ef3115: imul rdx, r14
    rdx = t48;

    // 0x141ef3119: mov rbx, rdx
    rbx = v3555;

    // 0x141ef312a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x141ef3138: sub rdi, rax
    rdi = t49;

    // 0x141ef313b: mov rdx, rdi
    rdx = v3585;

    // 0x141ef313e: sub rdx, r8
    rdx = t50;

    // 0x141ef314b: add r9, rdx
    r9 = t51;

    // 0x141ef314e: add r11, rbx
    r11 = t52;

    // 0x141ef316c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2863;

    // 0x141ef3170: or rdx, r13
    rdx = v3649;

    // 0x141ef3177: mov r11, rax
    r11 = v3477;

    // 0x141ef3181: add r8, rax
    r8 = t53;

    // 0x141ef3184: add r8, r9
    r8 = v3677;

    // 0x141ef31b6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x141ef31bd: add r8, r9
    r8 = v3739;

    // 0x141ef31e2: mov r8, rdi
    r8 = v3585;

    // 0x141ef31e5: sub r8, rax
    r8 = t54;

    // 0x141ef31f2: add r9, r8
    r9 = t55;

    // 0x141ef31f9: add rax, r11
    rax = t56;

    // 0x141ef31fc: add rax, r9
    rax = v3803;

    // 0x141ef321a: sub rdi, rax
    rdi = t57;

    // 0x141ef3227: add r8, rdi
    r8 = t58;

    // 0x141ef322e: add rax, r11
    rax = t59;

    // 0x141ef3231: add rax, r8
    rax = v3859;

    // 0x141ef3255: mov rax, r11
    rax = v3893;

    // 0x141ef325b: mov rcx, rax
    rcx = v3897;

    // 0x141ef3275: mov r9, r10
    r9 = v3433;

    // 0x141ef3278: add r8, rdi
    r8 = v3929;

    // 0x141ef3285: mov rdi, r14
    rdi = v3574;

    // 0x141ef32a2: mov r14, r9
    r14 = v3937;

    // 0x141ef32ac: add r10, rcx
    r10 = v3980;

    // 0x141ef32bc: mov rcx, rbx
    rcx = v3737;

    // 0x141ef32df: mov r15, rdi
    r15 = v3949;

    // 0x141ef32e5: imul rdx, qword ptr [rbp - 0x80]
    rdx = v4038;

    // 0x141ef32f4: mov r11, qword ptr [rbp - 0x68]
    r11 = v3448;

    // 0x141ef32f8: mov rcx, r11
    rcx = v4096;

    // 0x141ef3309: mov rax, rcx
    rax = v4100;

    // 0x141ef330f: mov rdi, rax
    rdi = v4111;

    // 0x141ef335d: add rax, rdi
    rax = v4116;

    // 0x141ef336c: mov r11, rax
    r11 = v4191;

    // 0x141ef3372: add r11, r11
    r11 = v4211;

    // 0x141ef3375: lea r15, [rax + rdi]
    r15 = v4207;

    // 0x141ef3379: mov r9, r15
    r9 = v4226;

    // 0x141ef337c: sub r15, r11
    r15 = v4226;

    // 0x141ef337f: mov r11, rax
    r11 = v4191;

    // 0x141ef33a3: mov r11, rax
    r11 = v4191;

    // 0x141ef33e2: imul r8, qword ptr [rbp - 0xc0]
    r8 = t60;

    // 0x141ef33f4: add r8, qword ptr [rdi + r10]
    r8 = v4363;

    // 0x141ef3418: mov rax, rdx
    rax = v4411;

    // 0x141ef3438: mov r9, rax
    r9 = v4459;

    // 0x141ef3449: mov r8, rsi
    r8 = v3479;

    // 0x141ef344c: xor r8, rdi
    r8 = t61;

    // 0x141ef344f: imul r8, rdi
    r8 = t62;

    // 0x141ef3453: mov rcx, r8
    rcx = v4484;

    // 0x141ef3456: shr rcx, 0x3c
    rcx = t63;

    // 0x141ef345a: mov rax, r8
    rax = v4484;

    // 0x141ef345d: shr rax, 0x20
    rax = t64;

    // 0x141ef3461: shr rax, cl
    rax = t65;

    // 0x141ef3464: add r9, rdx
    r9 = v4467;

    // 0x141ef346b: xor rax, r8
    rax = t66;

    // 0x141ef346e: imul rax, rdi
    rax = t67;

    // 0x141ef347c: mov rdi, rsi
    rdi = v3479;

    // 0x141ef347f: xor rdi, rdx
    rdi = t68;

    // 0x141ef3482: imul rdi, rdx
    rdi = t69;

    // 0x141ef3486: mov rcx, rdi
    rcx = v4554;

    // 0x141ef3489: shr rcx, 0x3c
    rcx = t70;

    // 0x141ef348d: mov r8, rdi
    r8 = v4554;

    // 0x141ef3490: shr r8, 0x20
    r8 = t71;

    // 0x141ef3494: shr r8, cl
    r8 = t72;

    // 0x141ef3497: xor r8, rdi
    r8 = t73;

    // 0x141ef349a: imul r8, rdx
    r8 = t74;

    // 0x141ef349e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2794;

    // 0x141ef34bb: mov r10, qword ptr [rbp - 0x70]
    r10 = v3555;

    // 0x141ef34bf: sub rdx, r10
    rdx = t75;

    // 0x141ef34c2: imul rdx, rcx
    rdx = v4622;

    // 0x141ef34c6: mov r14, rdx
    r14 = v4630;

    // 0x141ef34d0: xor r8, rax
    r8 = t76;

    // 0x141ef34e2: sete dil
    rdi = t77;

    // 0x141ef34e6: mov rdx, rdi
    rdx = v4671;

    // 0x141ef34fa: mov r8, rsi
    r8 = v3479;

    // 0x141ef34fd: xor r8, rdi
    r8 = t78;

    // 0x141ef3500: imul r8, rdi
    r8 = t79;

    // 0x141ef3504: mov rcx, r8
    rcx = v4697;

    // 0x141ef3507: shr rcx, 0x3c
    rcx = t80;

    // 0x141ef350b: mov r9, r8
    r9 = v4697;

    // 0x141ef350e: shr r9, 0x20
    r9 = t81;

    // 0x141ef3512: shr r9, cl
    r9 = t82;

    // 0x141ef3515: xor r9, r8
    r9 = t83;

    // 0x141ef3518: imul r9, rdi
    r9 = t84;

    // 0x141ef351c: xor r9, rax
    r9 = t85;

    // 0x141ef352e: sete dil
    rdi = t86;

    // 0x141ef3532: mov r11d, edi
    r11 = t87;

    // 0x141ef3545: mov r8, rsi
    r8 = v3479;

    // 0x141ef3548: xor r8, rdi
    r8 = t88;

    // 0x141ef354b: imul r8, rdi
    r8 = t89;

    // 0x141ef354f: mov rcx, r8
    rcx = v4784;

    // 0x141ef3552: shr rcx, 0x3c
    rcx = t90;

    // 0x141ef3556: mov r9, r8
    r9 = v4784;

    // 0x141ef3559: shr r9, 0x20
    r9 = t91;

    // 0x141ef355d: shr r9, cl
    r9 = t92;

    // 0x141ef3560: xor r9, r8
    r9 = t93;

    // 0x141ef3563: imul r9, rdi
    r9 = t94;

    // 0x141ef3567: mov ecx, edx
    rcx = t95;

    // 0x141ef3569: and cl, r11b
    rcx = t96;

    // 0x141ef356f: and r15b, cl
    r15 = t97;

    // 0x141ef3572: xor r9, rax
    r9 = t98;

    // 0x141ef3584: sete dl
    rdx = t99;

    // 0x141ef3597: xor rsi, r8
    rsi = t100;

    // 0x141ef359a: imul rsi, r8
    rsi = t101;

    // 0x141ef359e: mov rcx, rsi
    rcx = v4885;

    // 0x141ef35a1: shr rcx, 0x3c
    rcx = t102;

    // 0x141ef35a5: mov rdi, rsi
    rdi = v4885;

    // 0x141ef35a8: shr rdi, 0x20
    rdi = t103;

    // 0x141ef35ac: shr rdi, cl
    rdi = t104;

    // 0x141ef35af: xor rdi, rsi
    rdi = t105;

    // 0x141ef35b2: imul rdi, r8
    rdi = t106;

    // 0x141ef35b6: xor rdi, rax
    rdi = t107;

    // 0x141ef35b9: lea rsi, [r10 + r14]
    rsi = t108;

    // 0x141ef35bd: sub rdi, rsi
    rdi = t109;

    // 0x141ef35ca: mov r10, qword ptr [rbp - 0x68]
    r10 = v3448;

    // 0x141ef35ce: mov r9, r10
    r9 = v4944;

    // 0x141ef35d1: xor r9, rax
    r9 = v4942;

    // 0x141ef35d8: mov rcx, r9
    rcx = v4955;

    // 0x141ef35df: mov r8, r9
    r8 = v4955;

    // 0x141ef35f3: add r11, rdi
    r11 = t110;

    // 0x141ef3607: mov r9, r10
    r9 = v4944;

    // 0x141ef360a: xor r9, rax
    r9 = v5005;

    // 0x141ef3611: mov rcx, r9
    rcx = v5016;

    // 0x141ef3618: mov rdi, r9
    rdi = v5016;

    // 0x141ef3629: movzx eax, r15b
    rax = t111;

    // 0x141ef362d: and eax, edx
    rax = t112;

    // 0x141ef3636: imul r11, rax
    r11 = t113;

    // 0x141ef363d: mov r13, qword ptr [rbp - 0x80]
    r13 = v2893;

    // 0x141ef3644: add rsi, r11
    rsi = t114;

    // 0x141ef3651: sub r14, rsi
    r14 = t115;

    // 0x141ef365e: imul r14, rax
    r14 = v5104;

    // 0x141ef3688: mov r9, r10
    r9 = v4944;

    // 0x141ef368b: mov rdx, r10
    rdx = v4944;

    // 0x141ef368e: xor r9, r8
    r9 = v5166;

    // 0x141ef3695: mov rcx, r9
    rcx = v5179;

    // 0x141ef369c: mov r10, r9
    r10 = v5179;

    // 0x141ef36cf: mov r9, rdx
    r9 = v5170;

    // 0x141ef36d2: xor r9, r8
    r9 = v5242;

    // 0x141ef36d9: mov rcx, r9
    rcx = v5253;

    // 0x141ef36e0: mov r10, r9
    r10 = v5253;

    // 0x141ef3721: xor rdx, r8
    rdx = v5344;

    // 0x141ef3728: mov rcx, rdx
    rcx = v5353;

    // 0x141ef372f: mov r10, rdx
    r10 = v5353;

    // 0x141ef3743: sub r10, rsi
    r10 = t116;

    // 0x141ef3746: sub r10, r14
    r10 = t117;

    // 0x141ef375a: add r12, r10
    r12 = t118;

    // 0x141ef376b: lea rax, [r14 + r12]
    rax = v5125;

    // 0x141ef3776: add rsi, rax
    rsi = t119;

    // 0x141ef3783: sub r13, rsi
    r13 = t120;

    // 0x141ef3790: mov rax, qword ptr [rbp - 0x20]
    rax = v3420;

    // 0x141ef3794: mov r8, rax
    r8 = v5494;

    // 0x141ef3797: xor r8, rsi
    r8 = t121;

    // 0x141ef379a: imul r8, rsi
    r8 = t122;

    // 0x141ef379e: mov rcx, r8
    rcx = v5505;

    // 0x141ef37a1: shr rcx, 0x3c
    rcx = t123;

    // 0x141ef37a5: mov r15, r8
    r15 = v5505;

    // 0x141ef37a8: shr r15, 0x20
    r15 = t124;

    // 0x141ef37ac: shr r15, cl
    r15 = t125;

    // 0x141ef37b9: mov r10, rax
    r10 = v5494;

    // 0x141ef37bc: xor r10, r9
    r10 = t126;

    // 0x141ef37bf: imul r10, r9
    r10 = t127;

    // 0x141ef37c3: mov rcx, r10
    rcx = v5545;

    // 0x141ef37c6: shr rcx, 0x3c
    rcx = t128;

    // 0x141ef37ca: mov rbx, r10
    rbx = v5545;

    // 0x141ef37cd: shr rbx, 0x20
    rbx = t129;

    // 0x141ef37d1: shr rbx, cl
    rbx = t130;

    // 0x141ef37d4: xor r15, r8
    r15 = t131;

    // 0x141ef37d7: imul r15, rsi
    r15 = t132;

    // 0x141ef37db: xor rbx, r10
    rbx = t133;

    // 0x141ef37de: imul rbx, r9
    rbx = t134;

    // 0x141ef37e2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2794;

    // 0x141ef37e6: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3649;

    // 0x141ef37fb: xor rbx, r15
    rbx = t135;

    // 0x141ef3819: mov r8, rax
    r8 = v5494;

    // 0x141ef381c: xor r8, rsi
    r8 = t136;

    // 0x141ef381f: imul r8, rsi
    r8 = t137;

    // 0x141ef3823: mov rcx, r8
    rcx = v5656;

    // 0x141ef3826: shr rcx, 0x3c
    rcx = t138;

    // 0x141ef382a: mov r9, r8
    r9 = v5656;

    // 0x141ef382d: shr r9, 0x20
    r9 = t139;

    // 0x141ef3831: shr r9, cl
    r9 = t140;

    // 0x141ef3834: xor r9, r8
    r9 = t141;

    // 0x141ef3837: imul r9, rsi
    r9 = t142;

    // 0x141ef383b: xor r9, r15
    r9 = t143;

    // 0x141ef384b: sete bl
    rbx = t144;

    // 0x141ef385b: mov r8, rax
    r8 = v5494;

    // 0x141ef385e: xor r8, rsi
    r8 = t145;

    // 0x141ef3861: imul r8, rsi
    r8 = t146;

    // 0x141ef3865: mov rcx, r8
    rcx = v5730;

    // 0x141ef3868: shr rcx, 0x3c
    rcx = t147;

    // 0x141ef386c: mov r9, r8
    r9 = v5730;

    // 0x141ef386f: shr r9, 0x20
    r9 = t148;

    // 0x141ef3873: shr r9, cl
    r9 = t149;

    // 0x141ef3876: xor r9, r8
    r9 = t150;

    // 0x141ef3879: imul r9, rsi
    r9 = t151;

    // 0x141ef387d: xor r9, r15
    r9 = t152;

    // 0x141ef388d: sete r9b
    r9 = t153;

    // 0x141ef389f: xor rax, rsi
    rax = t154;

    // 0x141ef38a2: imul rax, rsi
    rax = t155;

    // 0x141ef38a6: mov rcx, rax
    rcx = v5802;

    // 0x141ef38a9: shr rcx, 0x3c
    rcx = t156;

    // 0x141ef38ad: mov rdx, rax
    rdx = v5802;

    // 0x141ef38b0: mov r8, rax
    r8 = v5802;

    // 0x141ef38b3: shr rdx, 0x20
    rdx = t157;

    // 0x141ef38b7: shr rdx, cl
    rdx = t158;

    // 0x141ef38ba: mov rax, qword ptr [rbp - 0x48]
    rax = v4069;

    // 0x141ef38be: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4140;

    // 0x141ef38c2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4513;

    // 0x141ef38ca: xor rdx, r8
    rdx = t159;

    // 0x141ef38cd: imul rdx, rsi
    rdx = t160;

    // 0x141ef38d1: xor rdx, r15
    rdx = t161;

    // 0x141ef38d4: add r11, qword ptr [rbp - 0xd8]
    r11 = t162;

    // 0x141ef38db: sub rdx, qword ptr [rbp - 0x70]
    rdx = t163;

    // 0x141ef38e3: mov rcx, rdx
    rcx = v5876;

    // 0x141ef38e6: sub rcx, r11
    rcx = t164;

    // 0x141ef38e9: sub rcx, r14
    rcx = t165;

    // 0x141ef38ec: sub rcx, r12
    rcx = v5905;

    // 0x141ef38ef: sub rcx, r13
    rcx = v5913;

    // 0x141ef38fc: add rax, rcx
    rax = t166;

    // 0x141ef38ff: add r11, qword ptr [rbp - 0xc8]
    r11 = t167;

    // 0x141ef3906: add r11, qword ptr [rbp - 0xd0]
    r11 = t168;

    // 0x141ef390d: add r11, r13
    r11 = v5947;

    // 0x141ef391a: add rdx, r11
    rdx = t169;

    // 0x141ef391d: and bl, byte ptr [rbp - 1]
    rbx = t170;

    // 0x141ef3920: and bl, r9b
    rbx = t171;

    // 0x141ef3923: movzx ecx, bl
    rcx = t172;

    // 0x141ef392d: mov r11, rcx
    r11 = v5991;

    // 0x141ef3930: add rdx, rax
    rdx = v5965;

    // 0x141ef3945: mov r9, qword ptr [rbp - 0x50]
    r9 = v3394;

    // 0x141ef3949: imul rsi, r9
    rsi = t173;

    // 0x141ef394d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5061;

    // 0x141ef3954: mov rax, r10
    rax = v6033;

    // 0x141ef3957: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4600;

    // 0x141ef395e: or rax, r14
    rax = t174;

    // 0x141ef3965: imul rax, r9
    rax = t175;

    // 0x141ef3973: mov rdx, rax
    rdx = v6057;

    // 0x141ef3976: imul rdx, rdi
    rdx = t176;

    // 0x141ef397a: add rdx, rsi
    rdx = t177;

    // 0x141ef397d: imul rax, rcx
    rax = t178;

    // 0x141ef3985: imul rsi, r9
    rsi = t179;

    // 0x141ef3989: imul r9, rdi
    r9 = t180;

    // 0x141ef398d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x141ef399a: mov r15, qword ptr [rbp - 0x78]
    r15 = v4338;

    // 0x141ef399e: mov rdi, r15
    rdi = v6110;

    // 0x141ef39a4: add rsi, rax
    rsi = t181;

    // 0x141ef39a7: add rdi, rsi
    rdi = v6121;

    // 0x141ef39aa: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5112;

    // 0x141ef39b1: imul rdi, rbx
    rdi = v6129;

    // 0x141ef39b5: sub rax, rdi
    rax = t182;

    // 0x141ef39b8: add rax, r9
    rax = t183;

    // 0x141ef39bb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4191;

    // 0x141ef39c2: add rcx, rsi
    rcx = v6121;

    // 0x141ef39c5: sub rcx, rdi
    rcx = t184;

    // 0x141ef39c8: add rdi, rdx
    rdi = t185;

    // 0x141ef39cb: mov rdx, rax
    rdx = v6151;

    // 0x141ef39ce: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5439;

    // 0x141ef39d6: sub rcx, rdx
    rcx = v6169;

    // 0x141ef39d9: sub rax, rdx
    rax = v6151;

    // 0x141ef39dc: add rdi, rdx
    rdi = v6177;

    // 0x141ef39df: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5607;

    // 0x141ef39e7: sub rax, rcx
    rax = v6201;

    // 0x141ef39ea: add rdi, rcx
    rdi = v6209;

    // 0x141ef39f1: add rdi, rax
    rdi = v6231;

    // 0x141ef3a01: or r12, qword ptr [rbp - 0x30]
    r12 = v2863;

    // 0x141ef3a05: mov rax, qword ptr [rbp - 0x88]
    rax = v3407;

    // 0x141ef3a0c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3464;

    // 0x141ef3a13: sub rax, rcx
    rax = t186;

    // 0x141ef3a16: mov r8, rsi
    r8 = v6187;

    // 0x141ef3a19: or r8, rdx
    r8 = v6217;

    // 0x141ef3a1c: mov rsi, r12
    rsi = v6264;

    // 0x141ef3a1f: mov rdx, r11
    rdx = v6002;

    // 0x141ef3a26: or rsi, r11
    rsi = v6002;

    // 0x141ef3a29: or rsi, r8
    rsi = v6285;

    // 0x141ef3a38: add rax, rcx
    rax = v6273;

    // 0x141ef3a42: mov r11, rbx
    r11 = v6137;

    // 0x141ef3a48: or r11, rdx
    r11 = v6368;

    // 0x141ef3a4b: or r11, r8
    r11 = v6375;

    // 0x141ef3a4e: or r11, r10
    r11 = t187;

    // 0x141ef3a5b: imul rax, r11
    rax = t188;

    // 0x141ef3a69: add rcx, rax
    rcx = t189;

    // 0x141ef3a6c: imul rcx, qword ptr [rbp - 0x28]
    rcx = t190;

    // 0x141ef3a75: mov rcx, r15
    rcx = v6110;

    // 0x141ef3a7a: mov r13, qword ptr [rbp - 0x118]
    r13 = v2932;

    // 0x141ef3a81: or eax, r13d
    rax = t191;

    // 0x141ef3a84: add r15d, r13d
    r15 = t192;

    // 0x141ef3a87: mov esi, r15d
    rsi = t192;

    // 0x141ef3a92: mov ebx, r13d
    rbx = t193;

    // 0x141ef3a95: and ebx, edx
    rbx = t194;

    // 0x141ef3a97: and esi, edx
    rsi = t195;

    // 0x141ef3a9c: mov r14, rcx
    r14 = v6427;

    // 0x141ef3aa3: mov rax, r13
    rax = v6431;

    // 0x141ef3aa6: shr rax, 0x19
    rax = t196;

    // 0x141ef3aaa: mov r9d, eax
    r9 = t197;

    // 0x141ef3aad: and r9d, edx
    r9 = t198;

    // 0x141ef3ab0: lea r8d, [r14 + rax]
    r8 = t199;

    // 0x141ef3ab4: or eax, r14d
    rax = t200;

    // 0x141ef3ac5: seta bl
    rbx = t201;

    // 0x141ef3ac8: add r8d, r10d
    r8 = t199;

    // 0x141ef3acb: mov esi, r8d
    rsi = t199;

    // 0x141ef3ace: and esi, edx
    rsi = t202;

    // 0x141ef3ad3: sub r8d, ebx
    r8 = t203;

    // 0x141ef3ad6: and edx, r8d
    rdx = t204;

    // 0x141ef3ad9: shl r8, 0x19
    r8 = t205;

    // 0x141ef3add: or r15, r8
    r15 = v6605;

    // 0x141ef3ae0: shr r13, 0x32
    r13 = t206;

    // 0x141ef3aef: or r8d, r13d
    r8 = t207;

    // 0x141ef3b15: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x141ef3b1c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6004;

    // 0x141ef3b27: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6347;

    // 0x141ef3b32: seta cl
    rcx = t208;

    // 0x141ef3b35: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6412;

    // 0x141ef3b40: mov rsi, rdx
    rsi = v6724;

    // 0x141ef3b43: add eax, ebx
    rax = t209;

    // 0x141ef3b45: neg eax
    rax = t210;

    // 0x141ef3b4e: sete dl
    rdx = t211;

    // 0x141ef3b51: and edx, ebx
    rdx = t212;

    // 0x141ef3b53: or edx, ecx
    rdx = t213;

    // 0x141ef3b55: add edx, r8d
    rdx = t214;

    // 0x141ef3b58: mov rax, qword ptr [rbp - 0x78]
    rax = v6626;

    // 0x141ef3b5c: add eax, r13d
    rax = t215;

    // 0x141ef3b5f: add eax, r9d
    rax = t215;

    // 0x141ef3b62: sub eax, edx
    rax = t216;

    // 0x141ef3b64: mov rcx, rax
    rcx = v6859;

    // 0x141ef3b71: and rax, r15
    rax = t217;

    // 0x141ef3b74: shl rcx, 0x32
    rcx = t218;

    // 0x141ef3b78: or rax, rcx
    rax = t219;

    // 0x141ef3b7b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3435;

    // 0x141ef3b82: sub rcx, rax
    rcx = t220;

    // 0x141ef3b8a: add rcx, rax
    rcx = v6885;

    // 0x141ef3b94: mov rax, qword ptr [rbp - 0x68]
    rax = v3448;

    // 0x141ef3b98: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3757;

    // 0x141ef3b9f: sub rax, rcx
    rax = v6925;

    // 0x141ef3ba2: or r12, qword ptr [rbp - 0x60]
    r12 = v5439;

    // 0x141ef3baa: add rcx, r12
    rcx = v6944;

    // 0x141ef3bad: sub rax, r12
    rax = v6929;

    // 0x141ef3bb0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4411;

    // 0x141ef3bb7: sub rdx, rcx
    rdx = v6964;

    // 0x141ef3bbf: add rcx, rdx
    rcx = v6974;

    // 0x141ef3bc2: sub rax, rdx
    rax = v6956;

    // 0x141ef3bc5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6002;

    // 0x141ef3bcd: add rax, rcx
    rax = v6978;

    // 0x141ef3bd0: mov r13, rsi
    r13 = v6778;

    // 0x141ef3be4: imul rax, r11
    rax = t221;

    // 0x141ef3bf2: add rcx, rax
    rcx = t222;

    // 0x141ef3bf5: imul rcx, qword ptr [rbp - 0x128]
    rcx = t223;

    // 0x141ef3c0e: mov r10, qword ptr [rbp - 0x140]
    r10 = v3494;

    // 0x141ef3c23: mov rax, r10
    rax = v7054;

    // 0x141ef3c29: mov rcx, rax
    rcx = v7064;

    // 0x141ef3c2c: mov r8, rdx
    r8 = v7065;

    // 0x141ef3c2f: add r8, rsi
    r8 = v7056;

    // 0x141ef3c32: mov r9, qword ptr [rbp - 0x148]
    r9 = v3481;

    // 0x141ef3c47: mov rax, r10
    rax = v7054;

    // 0x141ef3c4d: mov rdi, rax
    rdi = v7091;

    // 0x141ef3c50: add r14, r8
    r14 = v7073;

    // 0x141ef3c61: add rdx, r8
    rdx = v7108;

    // 0x141ef3c68: add r15, rdx
    r15 = v7112;

    // 0x141ef3c6b: add rdi, qword ptr [rbp - 0x150]
    rdi = v3004;

    // 0x141ef3c72: adc r15, qword ptr [rbp - 0x158]
    r15 = v3023;

    // 0x141ef3c79: mov edx, dword ptr [rbp - 0x94]
    rdx = t224;

    // 0x141ef3c7f: and edx, dword ptr [rbp - 0x14]
    rdx = t225;

    // 0x141ef3c82: mov rax, qword ptr [rbp - 0xf8]
    rax = v4671;

    // 0x141ef3c89: and eax, dword ptr [rbp - 0x90]
    rax = t226;

    // 0x141ef3c8f: and eax, edx
    rax = t227;

    // 0x141ef3c91: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4600;

    // 0x141ef3c98: or eax, r12d
    rax = t228;

    // 0x141ef3c9b: imul r15, rax
    r15 = t229;

    // 0x141ef3c9f: imul rdi, rax
    rdi = t230;

    // 0x141ef3ca3: add rcx, rdi
    rcx = v7191;

    // 0x141ef3ca6: adc r14, r15
    r14 = t231;

    // 0x141ef3ca9: mov al, byte ptr [rbp - 2]
    rax = t232;

    // 0x141ef3cac: and al, byte ptr [rbp - 3]
    rax = t233;

    // 0x141ef3caf: and al, byte ptr [rbp - 1]
    rax = t234;

    // 0x141ef3cb2: movzx eax, al
    rax = t235;

    // 0x141ef3cb5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3649;

    // 0x141ef3cbe: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2893;

    // 0x141ef3cdc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5153;

    // 0x141ef3ce7: mov r11, rsi
    r11 = v7292;

    // 0x141ef3cf4: mov rax, r10
    rax = v7054;

    // 0x141ef3cfa: add rdx, r8
    rdx = v7108;

    // 0x141ef3cfd: mov r8, r9
    r8 = v7081;

    // 0x141ef3d04: add r8, rdx
    r8 = v7310;

    // 0x141ef3d07: sub rax, rdi
    rax = t236;

    // 0x141ef3d0a: sbb r8, r15
    r8 = t237;

    // 0x141ef3d0d: imul r8, r11
    r8 = v7340;

    // 0x141ef3d11: imul rax, r11
    rax = v7332;

    // 0x141ef3d15: add rax, rcx
    rax = t238;

    // 0x141ef3d18: adc r8, r14
    r8 = t239;

    // 0x141ef3d37: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3507;

    // 0x141ef3d3e: imul rcx, rsi
    rcx = t240;

    // 0x141ef3d42: mov r8, qword ptr [rbp - 0x40]
    r8 = v6039;

    // 0x141ef3d46: imul r8, rsi
    r8 = t241;

    // 0x141ef3d4a: mov rdx, r8
    rdx = v7406;

    // 0x141ef3d57: imul rdx, rdi
    rdx = t242;

    // 0x141ef3d5b: add rdx, rcx
    rdx = t243;

    // 0x141ef3d5e: imul r8, rax
    r8 = t244;

    // 0x141ef3d62: mov rax, rsi
    rax = v7398;

    // 0x141ef3d65: imul rax, rdi
    rax = t245;

    // 0x141ef3d69: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4369;

    // 0x141ef3d70: add rcx, r8
    rcx = t246;

    // 0x141ef3d73: add rax, r8
    rax = t247;

    // 0x141ef3d76: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5112;

    // 0x141ef3d7d: imul rcx, rdi
    rcx = v7438;

    // 0x141ef3d81: add rdx, rcx
    rdx = t248;

    // 0x141ef3d84: sub rax, rcx
    rax = t249;

    // 0x141ef3d87: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6285;

    // 0x141ef3d8b: or rcx, rbx
    rcx = v6994;

    // 0x141ef3d92: add rax, rdx
    rax = v7460;

    // 0x141ef3da6: sub rax, qword ptr [rbp - 0x70]
    rax = t250;

    // 0x141ef3daa: imul rax, r12
    rax = v7510;

    // 0x141ef3dae: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5876;

    // 0x141ef3db2: sub rdx, rax
    rdx = t251;

    // 0x141ef3dbf: add rcx, rdx
    rcx = t252;

    // 0x141ef3dc2: add rax, qword ptr [rbp - 0xc8]
    rax = t253;

    // 0x141ef3dd3: add rdx, rax
    rdx = t254;

    // 0x141ef3dda: add rdx, rcx
    rdx = v7552;

    // 0x141ef3dee: imul rax, r12
    rax = v7583;

    // 0x141ef3e03: imul r8, r12
    r8 = v7591;

    // 0x141ef3e14: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t255;

    // 0x141ef3e1c: sub r8, rcx
    r8 = t256;

    // 0x141ef3e29: add rdx, r8
    rdx = t257;

    // 0x141ef3e2c: imul rdx, rdi
    rdx = v7627;

    // 0x141ef3e30: sub r8, rdx
    r8 = t258;

    // 0x141ef3e3d: add rsi, r8
    rsi = t259;

    // 0x141ef3e45: sub r8, rsi
    r8 = v7639;

    // 0x141ef3e52: add rdi, r8
    rdi = t260;

    // 0x141ef3e5a: sub r8, rdi
    r8 = v7661;

    // 0x141ef3e5d: mov r9, r8
    r9 = v7683;

    // 0x141ef3e6a: add r8, r9
    r8 = t261;

    // 0x141ef3e78: add rax, rcx
    rax = t262;

    // 0x141ef3e7b: add rax, rdx
    rax = t263;

    // 0x141ef3e7e: add rax, rsi
    rax = v7723;

    // 0x141ef3e81: add rax, rdi
    rax = v7731;

    // 0x141ef3e84: add rax, r8
    rax = v7739;

    // 0x141ef3e91: add rcx, rax
    rcx = t264;

    // 0x141ef3e94: add rcx, qword ptr [rbp - 0x20]
    rcx = t265;

    // 0x141ef3e98: mov r12, r13
    r12 = v7008;

    // 0x141ef3ea2: pop rbp
    rbp = v2057;

    // 0x14038f7d9: mov rsp, r12
    rsp = v7773;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6243;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6750;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v6906;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7000;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7037;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t266;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7489;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7807;

    // 0x14014ff7b: mov rax, rcx
    rax = v7801;

    // 0x14014ff88: mov r10, rsi
    r10 = v7936;

    // 0x14014ff8b: imul r10, r8
    r10 = t267;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7944;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t268;

    // 0x14014ff96: mov rcx, r10
    rcx = v7944;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t269;

    // 0x14014ff9d: shr rbx, cl
    rbx = t270;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7858;

    // 0x14014ffa3: xor rbx, r10
    rbx = t271;

    // 0x14014ffa6: imul rbx, r8
    rbx = t272;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t273;

    // 0x14014ffad: shl rax, 0x30
    rax = t274;

    // 0x14014ffb1: or rax, r9
    rax = t275;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t276;

    // 0x14014ffc9: neg rcx
    rcx = t277;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t278;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t279;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t280;

    // 0x14014fff8: imul rdx, rbx
    rdx = t281;

    // 0x140150003: sub r9, rdx
    r9 = t282;

    // 0x140150006: mov rdx, rax
    rdx = v8000;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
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
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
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
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t332;
    *(uint8_t*)0x7fff001fef46 = t333;
    *(uint8_t*)0x7fff001fef45 = t334;
    *(uint8_t*)0x7fff001fef44 = t335;
    *(uint8_t*)0x7fff001fef43 = t336;
    *(uint8_t*)0x7fff001fef42 = t337;
    *(uint8_t*)0x7fff001fef41 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t353;
    *(uint8_t*)0x7fff001fef9e = t354;
    *(uint8_t*)0x7fff001fef9d = t355;
    *(uint8_t*)0x7fff001fef9c = t356;
    *(uint8_t*)0x7fff001fef9b = t357;
    *(uint8_t*)0x7fff001fef9a = t358;
    *(uint8_t*)0x7fff001fef99 = t359;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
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

    // 0x140418bfe: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14000b096: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14000b0a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ef2e45: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ef2e77: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141ef2e9a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x86ea1b0c1e0997;

    // 0x141ef2ea0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2863;

    // 0x141ef2eb1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x86ea1b0c1e0998;

    // 0x141ef2eb8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2893;

    // 0x141ef2ec8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x32c6b8bf52fec970;

    // 0x141ef2ece: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x141ef2ee0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x32c6b8bf52fec96f;

    // 0x141ef2ee3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x7e;
    *(uint8_t*)0x7fff001fee26 = 0xeb;
    *(uint8_t*)0x7fff001fee25 = 0x22;
    *(uint8_t*)0x7fff001fee24 = 0x82;
    *(uint8_t*)0x7fff001fee23 = 0xcd;
    *(uint8_t*)0x7fff001fee22 = 0xc4;
    *(uint8_t*)0x7fff001fee21 = 0x98;
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x141ef2f16: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = 0xde;
    *(uint8_t*)0x7fff001fece6 = 0x12;
    *(uint8_t*)0x7fff001fece5 = 0xfd;
    *(uint8_t*)0x7fff001fece4 = 0xea;
    *(uint8_t*)0x7fff001fece3 = 0x24;
    *(uint8_t*)0x7fff001fece2 = 0x3f;
    *(uint8_t*)0x7fff001fece1 = 0x32;
    *(uint64_t*)0x7fff001fece0 = v3004;

    // 0x141ef2f21: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v3023;

    // 0x141ef2fd9: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t367;
    *(uint8_t*)0x7fff001fed1e = t368;
    *(uint8_t*)0x7fff001fed1d = t369;
    *(uint8_t*)0x7fff001fed1c = t370;
    *(uint8_t*)0x7fff001fed1b = t371;
    *(uint8_t*)0x7fff001fed1a = t372;
    *(uint8_t*)0x7fff001fed19 = t373;
    *(uint64_t*)0x7fff001fed18 = v2932;

    // 0x141ef304e: cmp r10, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x141ef3064: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t375;
    *(uint8_t*)0x7fff001fede6 = t376;
    *(uint8_t*)0x7fff001fede5 = t377;
    *(uint8_t*)0x7fff001fede4 = t378;
    *(uint8_t*)0x7fff001fede3 = t379;
    *(uint8_t*)0x7fff001fede2 = t380;
    *(uint8_t*)0x7fff001fede1 = t381;
    *(uint64_t*)0x7fff001fede0 = v3394;

    // 0x141ef306d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t382;
    *(uint8_t*)0x7fff001fedae = t383;
    *(uint8_t*)0x7fff001fedad = t384;
    *(uint8_t*)0x7fff001fedac = t385;
    *(uint8_t*)0x7fff001fedab = t386;
    *(uint8_t*)0x7fff001fedaa = t387;
    *(uint8_t*)0x7fff001feda9 = t388;
    *(uint64_t*)0x7fff001feda8 = v3407;

    // 0x141ef307c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t389;
    *(uint8_t*)0x7fff001fee16 = t390;
    *(uint8_t*)0x7fff001fee15 = t391;
    *(uint8_t*)0x7fff001fee14 = t392;
    *(uint8_t*)0x7fff001fee13 = t393;
    *(uint8_t*)0x7fff001fee12 = t394;
    *(uint8_t*)0x7fff001fee11 = t395;
    *(uint64_t*)0x7fff001fee10 = v3420;

    // 0x141ef3090: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v3435;

    // 0x141ef309f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3448;

    // 0x141ef30a3: mov ecx, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t403;

    // 0x141ef30b3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v3464;

    // 0x141ef30d2: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3481;

    // 0x141ef30e1: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3494;

    // 0x141ef30f0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t411;
    *(uint8_t*)0x7fff001fed76 = t412;
    *(uint8_t*)0x7fff001fed75 = t413;
    *(uint8_t*)0x7fff001fed74 = t414;
    *(uint8_t*)0x7fff001fed73 = t415;
    *(uint8_t*)0x7fff001fed72 = t416;
    *(uint8_t*)0x7fff001fed71 = t417;
    *(uint64_t*)0x7fff001fed70 = v3507;

    // 0x141ef3105: movdqu xmmword ptr [r8 + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0xde;
    *(uint8_t*)0x7fff001fecc6 = 0x12;
    *(uint8_t*)0x7fff001fecc5 = 0xfd;
    *(uint8_t*)0x7fff001fecc4 = 0xea;
    *(uint8_t*)0x7fff001fecc3 = 0x24;
    *(uint8_t*)0x7fff001fecc2 = 0x3f;
    *(uint8_t*)0x7fff001fecc1 = 0x32;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffffde12fdea243f328e;

    // 0x141ef3113: and edx, edi
    *(bytes<0>*)<sym> = t418;

    // 0x141ef311c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v3555;

    // 0x141ef3151: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t426;
    *(uint8_t*)0x7fff001fed6e = t427;
    *(uint8_t*)0x7fff001fed6d = t428;
    *(uint8_t*)0x7fff001fed6c = t429;
    *(uint8_t*)0x7fff001fed6b = t430;
    *(uint8_t*)0x7fff001fed6a = t431;
    *(uint8_t*)0x7fff001fed69 = t432;
    *(uint64_t*)0x7fff001fed68 = v3613;

    // 0x141ef3165: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xcab8d9ee2aab8950;

    // 0x141ef317a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t433;
    *(uint8_t*)0x7fff001fed0e = t434;
    *(uint8_t*)0x7fff001fed0d = t435;
    *(uint8_t*)0x7fff001fed0c = t436;
    *(uint8_t*)0x7fff001fed0b = t437;
    *(uint8_t*)0x7fff001fed0a = t438;
    *(uint8_t*)0x7fff001fed09 = t439;
    *(uint64_t*)0x7fff001fed08 = v3477;

    // 0x141ef3191: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x59f = t440;
    *(uint8_t*)0x59e = t441;
    *(uint8_t*)0x59d = t442;
    *(uint8_t*)0x59c = t443;
    *(uint8_t*)0x59b = t444;
    *(uint8_t*)0x59a = t445;
    *(uint8_t*)0x599 = t446;
    *(uint64_t*)0x598 = v3479;

    // 0x141ef31ce: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3757;

    // 0x141ef3209: mov dword ptr [r8 + rax], r15d
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint8_t*)0xc0 = 0x0;
    *(uint32_t*)0xc0 = 0x0;

    // 0x141ef323e: mov dword ptr [rdi + rax], ecx
    *(uint8_t*)0x297 = t329;
    *(uint8_t*)0x296 = t330;
    *(uint8_t*)0x295 = t331;
    *(uint8_t*)0x294 = t447;
    *(uint32_t*)0x294 = v3461;

    // 0x141ef32a5: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3937;

    // 0x141ef32ed: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4069;

    // 0x141ef332b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4140;

    // 0x141ef332f: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3649;

    // 0x141ef3382: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4191;

    // 0x141ef33b3: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef33bc: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef33cd: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4338;

    // 0x141ef33f8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t448;
    *(uint8_t*)0x7fff001fed26 = t449;
    *(uint8_t*)0x7fff001fed25 = t450;
    *(uint8_t*)0x7fff001fed24 = t451;
    *(uint8_t*)0x7fff001fed23 = t452;
    *(uint8_t*)0x7fff001fed22 = t453;
    *(uint8_t*)0x7fff001fed21 = t454;
    *(uint64_t*)0x7fff001fed20 = v4369;

    // 0x141ef340e: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x54;
    *(uint8_t*)0x7fff001fed36 = 0x11;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0x65;
    *(uint8_t*)0x7fff001fed33 = 0x62;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0x6f;
    *(uint64_t*)0x7fff001fed30 = v4411;

    // 0x141ef3467: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v4513;

    // 0x141ef34aa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4600;

    // 0x141ef34c9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t455;
    *(uint8_t*)0x7fff001fed5e = t456;
    *(uint8_t*)0x7fff001fed5d = t457;
    *(uint8_t*)0x7fff001fed5c = t458;
    *(uint8_t*)0x7fff001fed5b = t459;
    *(uint8_t*)0x7fff001fed5a = t460;
    *(uint8_t*)0x7fff001fed59 = t461;
    *(uint64_t*)0x7fff001fed58 = v4630;

    // 0x141ef34df: cmp r8, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x141ef34e9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4671;

    // 0x141ef352b: cmp r9, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x141ef3532: mov r11d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x141ef3535: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t465;
    *(uint32_t*)0x7fff001fed9c = t464;

    // 0x141ef3567: mov ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x141ef3581: cmp r9, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x141ef3587: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t468;
    *(uint32_t*)0x7fff001feda0 = t469;

    // 0x141ef3629: movzx eax, r15b
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x141ef362d: and eax, edx
    *(bytes<0>*)<sym> = t472;

    // 0x141ef362f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t473;
    *(uint8_t*)0x7fff001fed8e = t474;
    *(uint8_t*)0x7fff001fed8d = t475;
    *(uint8_t*)0x7fff001fed8c = t476;
    *(uint8_t*)0x7fff001fed8b = t477;
    *(uint8_t*)0x7fff001fed8a = t478;
    *(uint8_t*)0x7fff001fed89 = t479;
    *(uint64_t*)0x7fff001fed88 = v5061;

    // 0x141ef3657: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5112;

    // 0x141ef3671: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdf232cb2c71d3194;

    // 0x141ef3677: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5153;

    // 0x141ef36ba: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa2d9ca4de2c4639b;

    // 0x141ef36c1: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141ef3708: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x39b960ec662916d6;

    // 0x141ef3711: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141ef3749: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141ef3763: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5439;

    // 0x141ef376f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t480;
    *(uint8_t*)0x7fff001fed66 = t481;
    *(uint8_t*)0x7fff001fed65 = t482;
    *(uint8_t*)0x7fff001fed64 = t483;
    *(uint8_t*)0x7fff001fed63 = t484;
    *(uint8_t*)0x7fff001fed62 = t485;
    *(uint8_t*)0x7fff001fed61 = t486;
    *(uint64_t*)0x7fff001fed60 = v5461;

    // 0x141ef37f3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5607;

    // 0x141ef3808: cmp rbx, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x141ef380b: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t488;
    *(uint8_t*)0x7fff001fee2f = t488;

    // 0x141ef3848: cmp r9, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x141ef384e: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t490;
    *(uint8_t*)0x7fff001fee2d = t490;

    // 0x141ef388a: cmp r9, rcx
    *(bytes<0>*)<sym> = t491;

    // 0x141ef3891: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t492;
    *(uint8_t*)0x7fff001fee2e = t492;

    // 0x141ef38c6: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5837;

    // 0x141ef38df: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t493;
    *(uint8_t*)0x7fff001fedee = t494;
    *(uint8_t*)0x7fff001feded = t495;
    *(uint8_t*)0x7fff001fedec = t496;
    *(uint8_t*)0x7fff001fedeb = t497;
    *(uint8_t*)0x7fff001fedea = t498;
    *(uint8_t*)0x7fff001fede9 = t499;
    *(uint64_t*)0x7fff001fede8 = v5876;

    // 0x141ef3923: movzx ecx, bl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x141ef3933: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t502;
    *(uint8_t*)0x7fff001fee16 = t503;
    *(uint8_t*)0x7fff001fee15 = t504;
    *(uint8_t*)0x7fff001fee14 = t505;
    *(uint8_t*)0x7fff001fee13 = t506;
    *(uint8_t*)0x7fff001fee12 = t507;
    *(uint8_t*)0x7fff001fee11 = t508;
    *(uint64_t*)0x7fff001fee10 = v6004;

    // 0x141ef3961: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t509;
    *(uint8_t*)0x7fff001fedf6 = t510;
    *(uint8_t*)0x7fff001fedf5 = t511;
    *(uint8_t*)0x7fff001fedf4 = t512;
    *(uint8_t*)0x7fff001fedf3 = t513;
    *(uint8_t*)0x7fff001fedf2 = t514;
    *(uint8_t*)0x7fff001fedf1 = t515;
    *(uint64_t*)0x7fff001fedf0 = v6039;

    // 0x141ef3a22: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6002;

    // 0x141ef3a2c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6314;

    // 0x141ef3a30: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6285;

    // 0x141ef3a3b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t516;
    *(uint8_t*)0x7fff001fedae = t517;
    *(uint8_t*)0x7fff001fedad = t518;
    *(uint8_t*)0x7fff001fedac = t519;
    *(uint8_t*)0x7fff001fedab = t520;
    *(uint8_t*)0x7fff001fedaa = t521;
    *(uint8_t*)0x7fff001feda9 = t522;
    *(uint64_t*)0x7fff001feda8 = v6347;

    // 0x141ef3a71: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t523;
    *(uint8_t*)0x7fff001fee0e = t524;
    *(uint8_t*)0x7fff001fee0d = t525;
    *(uint8_t*)0x7fff001fee0c = t526;
    *(uint8_t*)0x7fff001fee0b = t527;
    *(uint8_t*)0x7fff001fee0a = t528;
    *(uint8_t*)0x7fff001fee09 = t529;
    *(uint64_t*)0x7fff001fee08 = v6412;

    // 0x141ef3a81: or eax, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x141ef3a84: add r15d, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x141ef3a92: mov ebx, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x141ef3a95: and ebx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141ef3a97: and esi, edx
    *(bytes<0>*)<sym> = t532;

    // 0x141ef3aaa: mov r9d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x141ef3aad: and r9d, edx
    *(bytes<0>*)<sym> = t534;

    // 0x141ef3ab0: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t533;

    // 0x141ef3ab4: or eax, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x141ef3aba: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef3ac2: cmp r15d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x141ef3ace: and esi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x141ef3ad3: sub r8d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x141ef3ad6: and edx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x141ef3ae8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6626;

    // 0x141ef3aef: or r8d, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x141ef3af4: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef3b00: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ef3b13: cmp edx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x141ef3b20: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t541;
    *(uint8_t*)0x7fff001fee46 = t542;
    *(uint8_t*)0x7fff001fee45 = t543;
    *(uint8_t*)0x7fff001fee44 = t544;
    *(uint8_t*)0x7fff001fee43 = t545;
    *(uint8_t*)0x7fff001fee42 = t546;
    *(uint8_t*)0x7fff001fee41 = t547;
    *(uint64_t*)0x7fff001fee40 = v6726;

    // 0x141ef3b23: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
    *(uint64_t*)0x7fff001fee48 = v6243;

    // 0x141ef3b2e: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t555;
    *(uint8_t*)0x7fff001fee76 = t556;
    *(uint8_t*)0x7fff001fee75 = t557;
    *(uint8_t*)0x7fff001fee74 = t558;
    *(uint8_t*)0x7fff001fee73 = t559;
    *(uint8_t*)0x7fff001fee72 = t560;
    *(uint8_t*)0x7fff001fee71 = t561;
    *(uint64_t*)0x7fff001fee70 = v6750;

    // 0x141ef3b39: mov qword ptr [rdx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t562;
    *(uint8_t*)0x7fff001feeee = t563;
    *(uint8_t*)0x7fff001feeed = t564;
    *(uint8_t*)0x7fff001feeec = t565;
    *(uint8_t*)0x7fff001feeeb = t566;
    *(uint8_t*)0x7fff001feeea = t567;
    *(uint8_t*)0x7fff001feee9 = t568;
    *(uint64_t*)0x7fff001feee8 = v6765;

    // 0x141ef3b43: add eax, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x141ef3b45: neg eax
    *(bytes<0>*)<sym> = t570;

    // 0x141ef3b49: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t571;

    // 0x141ef3b51: and edx, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x141ef3b53: or edx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141ef3b55: add edx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x141ef3b5c: add eax, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x141ef3b62: sub eax, edx
    *(bytes<0>*)<sym> = t575;

    // 0x141ef3b8d: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t576;
    *(uint8_t*)0x7fff001fef2e = t577;
    *(uint8_t*)0x7fff001fef2d = t578;
    *(uint8_t*)0x7fff001fef2c = t579;
    *(uint8_t*)0x7fff001fef2b = t580;
    *(uint8_t*)0x7fff001fef2a = t581;
    *(uint8_t*)0x7fff001fef29 = t582;
    *(uint64_t*)0x7fff001fef28 = v6906;

    // 0x141ef3bd3: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7000;

    // 0x141ef3bfd: mov qword ptr [rsi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t583;
    *(uint8_t*)0x7fff001fef96 = t584;
    *(uint8_t*)0x7fff001fef95 = t585;
    *(uint8_t*)0x7fff001fef94 = t586;
    *(uint8_t*)0x7fff001fef93 = t587;
    *(uint8_t*)0x7fff001fef92 = t588;
    *(uint8_t*)0x7fff001fef91 = t589;
    *(uint64_t*)0x7fff001fef90 = v7037;

    // 0x141ef3c79: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t464;

    // 0x141ef3c7f: and edx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t590;

    // 0x141ef3c89: and eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t591;

    // 0x141ef3c8f: and eax, edx
    *(bytes<0>*)<sym> = t592;

    // 0x141ef3c98: or eax, r12d
    *(bytes<0>*)<sym> = t593;

    // 0x141ef3cb2: movzx eax, al
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x141ef3d1b: mov qword ptr [r13 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t596;
    *(uint8_t*)0x7fff001fefae = t597;
    *(uint8_t*)0x7fff001fefad = t598;
    *(uint8_t*)0x7fff001fefac = t599;
    *(uint8_t*)0x7fff001fefab = t600;
    *(uint8_t*)0x7fff001fefaa = t601;
    *(uint8_t*)0x7fff001fefa9 = t602;
    *(uint64_t*)0x7fff001fefa8 = v7364;

    // 0x141ef3d22: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t603;
    *(uint8_t*)0x7fff001fefa6 = t604;
    *(uint8_t*)0x7fff001fefa5 = t605;
    *(uint8_t*)0x7fff001fefa4 = t606;
    *(uint8_t*)0x7fff001fefa3 = t607;
    *(uint8_t*)0x7fff001fefa2 = t608;
    *(uint8_t*)0x7fff001fefa1 = t609;
    *(uint64_t*)0x7fff001fefa0 = v7356;

    // 0x141ef3d95: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t610;
    *(uint8_t*)0x7fff001fefb6 = t611;
    *(uint8_t*)0x7fff001fefb5 = t612;
    *(uint8_t*)0x7fff001fefb4 = t613;
    *(uint8_t*)0x7fff001fefb3 = t614;
    *(uint8_t*)0x7fff001fefb2 = t615;
    *(uint8_t*)0x7fff001fefb1 = t616;
    *(uint64_t*)0x7fff001fefb0 = v7489;

    // 0x141ef3ddd: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v7564;

    // 0x14038f7dc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14038f7e1;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t624;

    // 0x14038f7e9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x14038f7ed;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t625;
    *(uint8_t*)0x7fff001feff6 = t626;
    *(uint8_t*)0x7fff001feff5 = t627;
    *(uint8_t*)0x7fff001feff4 = t628;
    *(uint8_t*)0x7fff001feff3 = t629;
    *(uint8_t*)0x7fff001feff2 = t630;
    *(uint8_t*)0x7fff001feff1 = t631;
    *(uint64_t*)0x7fff001feff0 = v7813;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t632;
    *(uint8_t*)0x7fff001fefee = t633;
    *(uint8_t*)0x7fff001fefed = t634;
    *(uint8_t*)0x7fff001fefec = t635;
    *(uint8_t*)0x7fff001fefeb = t636;
    *(uint8_t*)0x7fff001fefea = t637;
    *(uint8_t*)0x7fff001fefe9 = t638;
    *(uint64_t*)0x7fff001fefe8 = v7821;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t639;
    *(uint8_t*)0x7fff001fefe6 = t640;
    *(uint8_t*)0x7fff001fefe5 = t641;
    *(uint8_t*)0x7fff001fefe4 = t642;
    *(uint8_t*)0x7fff001fefe3 = t643;
    *(uint8_t*)0x7fff001fefe2 = t644;
    *(uint8_t*)0x7fff001fefe1 = t645;
    *(uint64_t*)0x7fff001fefe0 = v7853;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t646;
    *(uint8_t*)0x7fff001fefde = t647;
    *(uint8_t*)0x7fff001fefdd = t648;
    *(uint8_t*)0x7fff001fefdc = t649;
    *(uint8_t*)0x7fff001fefdb = t650;
    *(uint8_t*)0x7fff001fefda = t651;
    *(uint8_t*)0x7fff001fefd9 = t652;
    *(uint64_t*)0x7fff001fefd8 = v7851;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;
```
