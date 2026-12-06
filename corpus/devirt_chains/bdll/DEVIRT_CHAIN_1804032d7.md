# Devirtualized pseudocode — chain bdll_1804032d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804032d7` |
| seed | `0x40d52eeab856eed5` |
| insns_emulated | `3656` |
| expected_insns | `928` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7efca2ed964227d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6459 |
| stmts after lifting | 2299 |
| constant-only writes before fold | 1279 |
| constant-only writes after fold  | 1279 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 664 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x867286d5c7f027c0
   rcx = 0x1c4eedc9f6f0f487
   rdx = 0xf9d1400000000000
   r12 = 0xa75a4991504c31fc
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x7efca2ed964227f
```

## CSE common sub-expressions

```
    t1 = (v2981 ^ v2053)
    t2 = -(v4051)
    t3 = (v4076 - v4051)
    t4 = (v4100 + v4092)
    t5 = (v4539 ^ v4535)
    t6 = (v4541 * v4535)
    t7 = (v4552 >> 0x3c)
    t8 = (v4561 >> 0x20)
    t9 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t10 = (v4570 ^ v4548)
   t11 = (v4595 * v4535)
   t12 = (v4608 ^ v4606)
   t13 = (v4610 * v4606)
   t14 = (v4621 >> 0x3c)
   t15 = (v4630 >> 0x20)
   t16 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t17 = (v4639 ^ v4617)
   t18 = (v4646 * v4606)
   t19 = (v4653 ^ v4602)
   t20 = (v4715 ^ v4708)
   t21 = concat(0x0, ((v4729 == 0) ? 0x1 : 0x0))
   t22 = (v4746 ^ v4744)
   t23 = (v4748 * v4744)
   t24 = (v4759 >> 0x3c)
   t25 = (v4768 >> 0x20)
   t26 = (v4770 >> (zext<64>(extract<7:0>(v4761)) & 0x3f))
   t27 = (v4777 ^ v4755)
   t28 = (v4784 * v4744)
   t29 = (v4791 ^ v4602)
   t30 = (v4802 ^ v4795)
   t31 = concat(0x0, ((v4816 == 0) ? 0x1 : 0x0))
   t32 = (v4833 ^ v4831)
   t33 = (v4835 * v4831)
   t34 = (v4846 >> 0x3c)
   t35 = (v4855 >> 0x20)
   t36 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t37 = (v4864 ^ v4842)
   t38 = (v4871 * v4831)
   t39 = (v4878 ^ v4602)
   t40 = (v4889 ^ v4882)
   t41 = concat(0x0, ((v4903 == 0) ? 0x1 : 0x0))
   t42 = (v4811 | v4724)
   t43 = (v4918 | v4898)
   t44 = concat(0x0, ((v4930 == 1) ? 0x1 : 0x0))
   t45 = (v4537 ^ v4956)
   t46 = (v4958 * v4956)
   t47 = (v4969 >> 0x3c)
   t48 = (v4978 >> 0x20)
   t49 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t50 = (v4987 ^ v4965)
   t51 = (v4994 * v4956)
   t52 = (v5001 ^ v4602)
   t53 = (v5041 + v5033)
   t54 = (v5055 ^ v5051)
   t55 = (v5057 * v5051)
   t56 = (v5068 >> 0x3c)
   t57 = (v5077 >> 0x20)
   t58 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t59 = (v5086 ^ v5064)
   t60 = (v5105 * v5051)
   t61 = (v5118 ^ v5116)
   t62 = (v5120 * v5116)
   t63 = (v5131 >> 0x3c)
   t64 = (v5140 >> 0x20)
   t65 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
   t66 = (v5149 ^ v5127)
   t67 = (v5156 * v5116)
   t68 = (v5163 ^ v5112)
   t69 = (v5176 ^ v5174)
   t70 = (v5178 * v5174)
   t71 = (v5189 >> 0x3c)
   t72 = (v5198 >> 0x20)
   t73 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
   t74 = (v5214 ^ v5167)
   t75 = (v5207 ^ v5185)
   t76 = (v5236 * v5174)
   t77 = (v5243 ^ v5112)
   t78 = (v5254 ^ v5247)
   t79 = (v5334 | v5256)
   t80 = concat(extract<63:8>(v5185), ((v5341 == 1) ? 0x1 : 0x0))
   t81 = (v5347 ^ v5345)
   t82 = (v5349 * v5345)
   t83 = (v5360 >> 0x3c)
   t84 = (v5369 >> 0x20)
   t85 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t86 = concat(extract<63:8>(v5185), 0x0)
   t87 = (v5378 ^ v5356)
   t88 = (v5405 * v5345)
   t89 = (v5412 ^ v5112)
   t90 = (v5423 ^ v5416)
   t91 = concat(0x0, ((v5430 == 1) ? 0x1 : 0x0))
   t92 = (v5053 ^ v5456)
   t93 = (v5458 * v5456)
   t94 = (v5469 >> 0x3c)
   t95 = (v5478 >> 0x20)
   t96 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t97 = (v5487 ^ v5465)
   t98 = (v5494 * v5456)
   t99 = (v5501 ^ v5112)
  t100 = (v5575 + v5525)
  t101 = (v5891 - v5920)
  t102 = (v5922 + v3234)
  t103 = (v5930 + v5938)
  t104 = (v5977 - v5920)
  t105 = (v6087 * v6089)
  t106 = (v6089 - v6071)
  t107 = (v6045 - v5920)
  t108 = -(v6189)
  t109 = (v6091 - v6434)
  t110 = (v6456 - v6434)
  t111 = (v6579 - v6553)
  t112 = (v6571 - v6628)
  t113 = -(v6628)
  t114 = (v6712 * v6714)
  t115 = (v6720 + v6716)
  t116 = (v6734 * v6714)
  t117 = (v6748 + v6740)
  t118 = (v6835 - v6837)
  t119 = (v6861 | v4731)
  t120 = (v6870 | v6863)
  t121 = (v6872 | v2848)
  t122 = (v6907 * v6900)
  t123 = (v6913 + v6909)
  t124 = -(v6859)
  t125 = (v3137 - v5891)
  t126 = (v7025 - v6006)
  t127 = (v7035 + v7027)
  t128 = (v7045 | v5256)
  t129 = (v7047 | v5216)
  t130 = concat(0x7fff001fee, ((v7072 == 0) ? 0x1 : 0x0))
  t131 = concat(0x7fff001fee, (((v7072 == 0) ? 0x1 : 0x0) | 0x1))
  t132 = concat(0x7fff001fee, ((((v7072 == 0) ? 0x1 : 0x0) | 0x1) & 0x39))
  t133 = zext<?>(v7196)
  t134 = (v7201 * v7037)
  t135 = (v7208 + v6026)
  t136 = (v7231 + v5005)
  t137 = (v7678 * v7676)
  t138 = (v7684 >> 0x20)
  t139 = (v7693 >> 0x3c)
  t140 = (v7686 >> (zext<64>(extract<7:0>(v7695)) & 0x3f))
  t141 = (v7702 ^ v7680)
  t142 = (v7711 * v7676)
  t143 = (v7718 ^ v7512)
  t144 = (v7709 * v7733)
  t145 = (v7801 ^ v7674)
  t146 = (v7768 | v7805)
  t147 = (v7819 * v7733)
  t148 = (v7825 ^ v7821)
  t149 = (v7672 * v7733)
  t150 = (v7834 ^ v7670)
  t151 = zext<?>(v7856)
  t152 = (((~(v7895) & ~(v7899)) == 1) ? v7812 : v7885)
  t153 = (v7903 + v7838)
  t154 = zext<?>(v7907)
  t155 = (v7905 << (zext<64>(extract<7:0>(v7838)) & 0x3f))
  t156 = (v7917 * v7733)
  t157 = (v7923 ^ v7512)
  t158 = (v7925 ^ v7919)
  t159 = (v7939 * v7733)
  t160 = (v7945 - v7941)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2050)
  t169 = extract<55:48>(v2050)
  t170 = extract<47:40>(v2050)
  t171 = extract<39:32>(v2050)
  t172 = extract<31:24>(v2050)
  t173 = extract<23:16>(v2050)
  t174 = extract<15:8>(v2050)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2049)
  t190 = extract<55:48>(v2049)
  t191 = extract<47:40>(v2049)
  t192 = extract<39:32>(v2049)
  t193 = extract<31:24>(v2049)
  t194 = extract<23:16>(v2049)
  t195 = extract<15:8>(v2049)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2054)
  t204 = extract<55:48>(v2054)
  t205 = extract<47:40>(v2054)
  t206 = extract<39:32>(v2054)
  t207 = extract<31:24>(v2054)
  t208 = extract<23:16>(v2054)
  t209 = extract<15:8>(v2054)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2247)
  t218 = extract<55:48>(v2247)
  t219 = extract<47:40>(v2247)
  t220 = extract<39:32>(v2247)
  t221 = extract<31:24>(v2247)
  t222 = extract<23:16>(v2247)
  t223 = extract<15:8>(v2247)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2053)
  t232 = extract<55:48>(v2053)
  t233 = extract<47:40>(v2053)
  t234 = extract<39:32>(v2053)
  t235 = extract<31:24>(v2053)
  t236 = extract<23:16>(v2053)
  t237 = extract<15:8>(v2053)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2805)
  t246 = extract<55:48>(v2805)
  t247 = extract<47:40>(v2805)
  t248 = extract<39:32>(v2805)
  t249 = extract<31:24>(v2805)
  t250 = extract<23:16>(v2805)
  t251 = extract<15:8>(v2805)
  t252 = extract<63:56>(v2989)
  t253 = extract<55:48>(v2989)
  t254 = extract<47:40>(v2989)
  t255 = extract<39:32>(v2989)
  t256 = extract<31:24>(v2989)
  t257 = extract<23:16>(v2989)
  t258 = extract<15:8>(v2989)
  t259 = extract<63:56>(v3002)
  t260 = extract<55:48>(v3002)
  t261 = extract<47:40>(v3002)
  t262 = extract<39:32>(v3002)
  t263 = extract<31:24>(v3002)
  t264 = extract<23:16>(v3002)
  t265 = extract<15:8>(v3002)
  t266 = extract<63:56>(v3033)
  t267 = extract<55:48>(v3033)
  t268 = extract<47:40>(v3033)
  t269 = extract<39:32>(v3033)
  t270 = extract<31:24>(v3033)
  t271 = extract<23:16>(v3033)
  t272 = extract<15:8>(v3033)
  t273 = extract<63:56>(v3046)
  t274 = extract<55:48>(v3046)
  t275 = extract<47:40>(v3046)
  t276 = extract<39:32>(v3046)
  t277 = extract<31:24>(v3046)
  t278 = extract<23:16>(v3046)
  t279 = extract<15:8>(v3046)
  t280 = extract<63:56>(v3059)
  t281 = extract<55:48>(v3059)
  t282 = extract<47:40>(v3059)
  t283 = extract<39:32>(v3059)
  t284 = extract<31:24>(v3059)
  t285 = extract<23:16>(v3059)
  t286 = extract<15:8>(v3059)
  t287 = extract<63:56>(v3072)
  t288 = extract<55:48>(v3072)
  t289 = extract<47:40>(v3072)
  t290 = extract<39:32>(v3072)
  t291 = extract<31:24>(v3072)
  t292 = extract<23:16>(v3072)
  t293 = extract<15:8>(v3072)
  t294 = extract<63:56>(v3085)
  t295 = extract<55:48>(v3085)
  t296 = extract<47:40>(v3085)
  t297 = extract<39:32>(v3085)
  t298 = extract<31:24>(v3085)
  t299 = extract<23:16>(v3085)
  t300 = extract<15:8>(v3085)
  t301 = extract<63:56>(v3098)
  t302 = extract<55:48>(v3098)
  t303 = extract<47:40>(v3098)
  t304 = extract<39:32>(v3098)
  t305 = extract<31:24>(v3098)
  t306 = extract<23:16>(v3098)
  t307 = extract<15:8>(v3098)
  t308 = extract<63:56>(v3111)
  t309 = extract<55:48>(v3111)
  t310 = extract<47:40>(v3111)
  t311 = extract<39:32>(v3111)
  t312 = extract<31:24>(v3111)
  t313 = extract<23:16>(v3111)
  t314 = extract<15:8>(v3111)
  t315 = extract<63:56>(v3137)
  t316 = extract<55:48>(v3137)
  t317 = extract<47:40>(v3137)
  t318 = extract<39:32>(v3137)
  t319 = extract<31:24>(v3137)
  t320 = extract<23:16>(v3137)
  t321 = extract<15:8>(v3137)
  t322 = extract<63:56>(v5005)
  t323 = extract<55:48>(v5005)
  t324 = extract<47:40>(v5005)
  t325 = extract<39:32>(v5005)
  t326 = extract<31:24>(v5005)
  t327 = extract<23:16>(v5005)
  t328 = extract<15:8>(v5005)
  t329 = extract<63:56>(v5216)
  t330 = extract<55:48>(v5216)
  t331 = extract<47:40>(v5216)
  t332 = extract<39:32>(v5216)
  t333 = extract<31:24>(v5216)
  t334 = extract<23:16>(v5216)
  t335 = extract<15:8>(v5216)
  t336 = extract<63:56>(v5256)
  t337 = extract<55:48>(v5256)
  t338 = extract<47:40>(v5256)
  t339 = extract<39:32>(v5256)
  t340 = extract<31:24>(v5256)
  t341 = extract<23:16>(v5256)
  t342 = extract<15:8>(v5256)
  t343 = extract<63:56>(v4133)
  t344 = extract<55:48>(v4133)
  t345 = extract<47:40>(v4133)
  t346 = extract<39:32>(v4133)
  t347 = extract<31:24>(v4133)
  t348 = extract<23:16>(v4133)
  t349 = extract<15:8>(v4133)
  t350 = extract<63:56>(v5425)
  t351 = extract<55:48>(v5425)
  t352 = extract<47:40>(v5425)
  t353 = extract<39:32>(v5425)
  t354 = extract<31:24>(v5425)
  t355 = extract<23:16>(v5425)
  t356 = extract<15:8>(v5425)
  t357 = extract<63:56>((v3137 - v5891))
  t358 = extract<55:48>((v3137 - v5891))
  t359 = extract<47:40>((v3137 - v5891))
  t360 = extract<39:32>((v3137 - v5891))
  t361 = extract<31:24>((v3137 - v5891))
  t362 = extract<23:16>((v3137 - v5891))
  t363 = extract<15:8>((v3137 - v5891))
  t364 = extract<63:56>(v6426)
  t365 = extract<55:48>(v6426)
  t366 = extract<47:40>(v6426)
  t367 = extract<39:32>(v6426)
  t368 = extract<31:24>(v6426)
  t369 = extract<23:16>(v6426)
  t370 = extract<15:8>(v6426)
  t371 = extract<63:56>(v6801)
  t372 = extract<55:48>(v6801)
  t373 = extract<47:40>(v6801)
  t374 = extract<39:32>(v6801)
  t375 = extract<31:24>(v6801)
  t376 = extract<23:16>(v6801)
  t377 = extract<15:8>(v6801)
  t378 = extract<63:56>(v6827)
  t379 = extract<55:48>(v6827)
  t380 = extract<47:40>(v6827)
  t381 = extract<39:32>(v6827)
  t382 = extract<31:24>(v6827)
  t383 = extract<23:16>(v6827)
  t384 = extract<15:8>(v6827)
  t385 = extract<63:56>(v6971)
  t386 = extract<55:48>(v6971)
  t387 = extract<47:40>(v6971)
  t388 = extract<39:32>(v6971)
  t389 = extract<31:24>(v6971)
  t390 = extract<23:16>(v6971)
  t391 = extract<15:8>(v6971)
  t392 = extract<63:56>(v7017)
  t393 = extract<55:48>(v7017)
  t394 = extract<47:40>(v7017)
  t395 = extract<39:32>(v7017)
  t396 = extract<31:24>(v7017)
  t397 = extract<23:16>(v7017)
  t398 = extract<15:8>(v7017)
  t399 = ((((v7072 == 0) ? 0x1 : 0x0) | 0x1) & 0x39)
  t400 = zext<?>(v7195)
  t401 = extract<63:56>(v7212)
  t402 = extract<55:48>(v7212)
  t403 = extract<47:40>(v7212)
  t404 = extract<39:32>(v7212)
  t405 = extract<31:24>(v7212)
  t406 = extract<23:16>(v7212)
  t407 = extract<15:8>(v7212)
  t408 = extract<63:56>(v7506)
  t409 = extract<55:48>(v7506)
  t410 = extract<47:40>(v7506)
  t411 = extract<39:32>(v7506)
  t412 = extract<31:24>(v7506)
  t413 = extract<23:16>(v7506)
  t414 = extract<15:8>(v7506)
  t415 = extract<63:56>(v7510)
  t416 = extract<55:48>(v7510)
  t417 = extract<47:40>(v7510)
  t418 = extract<39:32>(v7510)
  t419 = extract<31:24>(v7510)
  t420 = extract<23:16>(v7510)
  t421 = extract<15:8>(v7510)
  t422 = extract<63:56>(v7530)
  t423 = extract<55:48>(v7530)
  t424 = extract<47:40>(v7530)
  t425 = extract<39:32>(v7530)
  t426 = extract<31:24>(v7530)
  t427 = extract<23:16>(v7530)
  t428 = extract<15:8>(v7530)
  t429 = extract<63:56>(v7526)
  t430 = extract<55:48>(v7526)
  t431 = extract<47:40>(v7526)
  t432 = extract<39:32>(v7526)
  t433 = extract<31:24>(v7526)
  t434 = extract<23:16>(v7526)
  t435 = extract<15:8>(v7526)
  t436 = extract<63:56>(v7484)
  t437 = extract<55:48>(v7484)
  t438 = extract<47:40>(v7484)
  t439 = extract<39:32>(v7484)
  t440 = extract<31:24>(v7484)
  t441 = extract<23:16>(v7484)
  t442 = extract<15:8>(v7484)
  t443 = extract<63:56>(v7540)
  t444 = extract<55:48>(v7540)
  t445 = extract<47:40>(v7540)
  t446 = extract<39:32>(v7540)
  t447 = extract<31:24>(v7540)
  t448 = extract<23:16>(v7540)
  t449 = extract<15:8>(v7540)
  t450 = extract<63:56>(v7518)
  t451 = extract<55:48>(v7518)
  t452 = extract<47:40>(v7518)
  t453 = extract<39:32>(v7518)
  t454 = extract<31:24>(v7518)
  t455 = extract<23:16>(v7518)
  t456 = extract<15:8>(v7518)
  t457 = extract<63:56>(v7512)
  t458 = extract<55:48>(v7512)
  t459 = extract<47:40>(v7512)
  t460 = extract<39:32>(v7512)
  t461 = extract<31:24>(v7512)
  t462 = extract<23:16>(v7512)
  t463 = extract<15:8>(v7512)
  t464 = extract<63:56>(v7490)
  t465 = extract<55:48>(v7490)
  t466 = extract<47:40>(v7490)
  t467 = extract<39:32>(v7490)
  t468 = extract<31:24>(v7490)
  t469 = extract<23:16>(v7490)
  t470 = extract<15:8>(v7490)
  t471 = (v7812 - v7827)
  t472 = extract<31:0>(v7838)
  t473 = -(v7868)
  t474 = extract<7:0>(v7941)
  t475 = (0x2 * extract<7:0>(v7941))
  t476 = (0x3 * extract<7:0>(v7941))
  t477 = (0x4 * extract<7:0>(v7941))
  t478 = (0x5 * extract<7:0>(v7941))
  t479 = (0x6 * extract<7:0>(v7941))
  t480 = (0x7 * extract<7:0>(v7941))
  t481 = (0x8 * extract<7:0>(v7941))
  t482 = (0x9 * extract<7:0>(v7941))
  t483 = (0xa * extract<7:0>(v7941))
  t484 = (0xb * extract<7:0>(v7941))
  t485 = (0xc * extract<7:0>(v7941))
  t486 = (0xd * extract<7:0>(v7941))
  t487 = (0xe * extract<7:0>(v7941))
  t488 = (0xf * extract<7:0>(v7941))
  t489 = (0x10 * extract<7:0>(v7941))
  t490 = (0x11 * extract<7:0>(v7941))
  t491 = (0x12 * extract<7:0>(v7941))
  t492 = (0x13 * extract<7:0>(v7941))
  t493 = (0x14 * extract<7:0>(v7941))
  t494 = (0x15 * extract<7:0>(v7941))
  t495 = (0x16 * extract<7:0>(v7941))
  t496 = (0x17 * extract<7:0>(v7941))
  t497 = (0x18 * extract<7:0>(v7941))
  t498 = (0x19 * extract<7:0>(v7941))
  t499 = (0x1a * extract<7:0>(v7941))
  t500 = (0x1b * extract<7:0>(v7941))
  t501 = (0x1c * extract<7:0>(v7941))
  t502 = (0x1d * extract<7:0>(v7941))
  t503 = (0x1e * extract<7:0>(v7941))
  t504 = (0x1f * extract<7:0>(v7941))
  t505 = (0x20 * extract<7:0>(v7941))
  t506 = (0x21 * extract<7:0>(v7941))
  t507 = (0x22 * extract<7:0>(v7941))
  t508 = (0x23 * extract<7:0>(v7941))
  t509 = (0x24 * extract<7:0>(v7941))
  t510 = (0x25 * extract<7:0>(v7941))
  t511 = (0x26 * extract<7:0>(v7941))
  t512 = (0x27 * extract<7:0>(v7941))
  t513 = (0x28 * extract<7:0>(v7941))
  t514 = (0x29 * extract<7:0>(v7941))
  t515 = (0x2a * extract<7:0>(v7941))
  t516 = (0x2b * extract<7:0>(v7941))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b08fb6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180673332: mov rbp, rsp
    rbp = v2770;

    // 0x18067333c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180673347: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180673350: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180673358: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180673398: mov r8, rax
    r8 = v2878;

    // 0x1806733a6: mov r9, rax
    r9 = v2893;

    // 0x1806733a9: mov r10, rax
    r10 = v2893;

    // 0x1806733ac: mov rax, rsi
    rax = v2818;

    // 0x1806733b2: mov rdx, r9
    rdx = v2901;

    // 0x1806733cc: mov r8, rax
    r8 = v2899;

    // 0x1806733cf: add rcx, rsi
    rcx = v2933;

    // 0x180673406: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x18067340f: xor rax, qword ptr [r12 + 0x138]
    rax = t1;

    // 0x18067341e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18067342a: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180673433: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180673442: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180673451: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180673460: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18067346f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18067347e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18067348d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180673499: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1806734c8: mov rdx, r8
    rdx = v2941;

    // 0x1806734cf: mov rax, r8
    rax = v2941;

    // 0x18067350c: mov rdx, rsi
    rdx = v3234;

    // 0x180673532: mov r14, r8
    r14 = v3286;

    // 0x180673535: xor r14, r11
    r14 = v3288;

    // 0x18067353c: mov rcx, r14
    rcx = v3299;

    // 0x180673543: mov r10, r14
    r10 = v3299;

    // 0x18067355e: mov r12, r8
    r12 = v3286;

    // 0x180673561: xor r12, r15
    r12 = v3328;

    // 0x180673568: mov rcx, r12
    rcx = v3350;

    // 0x18067356f: mov r13, r12
    r13 = v3350;

    // 0x1806735a1: mov r15, r8
    r15 = v3286;

    // 0x1806735a4: xor r15, r14
    r15 = v3417;

    // 0x1806735ab: mov rcx, r15
    rcx = v3428;

    // 0x1806735b2: mov r12, r15
    r12 = v3428;

    // 0x1806735dd: mov r12, r8
    r12 = v3286;

    // 0x1806735e0: xor r12, r15
    r12 = v3484;

    // 0x1806735e7: mov rcx, r12
    rcx = v3495;

    // 0x1806735ee: mov r13, r12
    r13 = v3495;

    // 0x180673618: mov r10, r8
    r10 = v3286;

    // 0x180673631: sub r14, r8
    r14 = v3586;

    // 0x180673637: mov r11, r8
    r11 = v3286;

    // 0x18067367b: imul rsi, rcx
    rsi = v3274;

    // 0x1806736ba: mov r14, rdx
    r14 = v3789;

    // 0x1806736ee: sub r8, r10
    r8 = v3833;

    // 0x180673710: add r10, rdx
    r10 = v3859;

    // 0x180673717: mov rdx, rbx
    rdx = v3180;

    // 0x180673744: add r8, rcx
    r8 = v3903;

    // 0x180673779: mov r11, rdi
    r11 = v2820;

    // 0x18067377f: sub rcx, r9
    rcx = v3993;

    // 0x18067378f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2941;

    // 0x180673796: add r8, r9
    r8 = v4021;

    // 0x18067379d: add r8, r10
    r8 = v4029;

    // 0x1806737a0: mov rcx, rsi
    rcx = v3888;

    // 0x1806737a3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3002;

    // 0x1806737aa: sub rcx, r10
    rcx = t2;

    // 0x1806737be: mov rbx, r11
    rbx = v3991;

    // 0x1806737c4: sub r9, r10
    r9 = t3;

    // 0x1806737c7: sub r9, rcx
    r9 = v4084;

    // 0x1806737d4: add r11, r9
    r11 = t4;

    // 0x1806737d7: add rcx, r10
    rcx = v4051;

    // 0x1806737e2: add r11, rcx
    r11 = v4110;

    // 0x1806737f2: mov rdi, rbx
    rdi = v4074;

    // 0x180673805: mov rsi, rax
    rsi = v4162;

    // 0x180673812: mov rax, qword ptr [rbp - 0x80]
    rax = v3124;

    // 0x180673816: mov r9, rax
    r9 = v4174;

    // 0x180673819: xor r9, r14
    r9 = v4172;

    // 0x180673820: mov rcx, r9
    rcx = v4185;

    // 0x180673827: mov r10, r9
    r10 = v4185;

    // 0x18067383e: mov r12, rax
    r12 = v4174;

    // 0x180673841: xor r12, r15
    r12 = v4221;

    // 0x180673848: mov rcx, r12
    rcx = v4232;

    // 0x18067384f: mov r9, r12
    r9 = v4232;

    // 0x180673871: mov r15, rax
    r15 = v4174;

    // 0x180673874: xor r15, r14
    r15 = v4283;

    // 0x18067387b: mov rcx, r15
    rcx = v4294;

    // 0x180673882: mov r12, r15
    r12 = v4294;

    // 0x1806738ba: mov r15, rax
    r15 = v4174;

    // 0x1806738bd: xor r15, r14
    r15 = v4360;

    // 0x1806738c4: mov rcx, r15
    rcx = v4371;

    // 0x1806738cb: mov r12, r15
    r12 = v4371;

    // 0x180673908: mov r15, rax
    r15 = v4174;

    // 0x18067390b: xor r15, r10
    r15 = v4458;

    // 0x180673912: mov rcx, r15
    rcx = v4469;

    // 0x180673919: mov r12, r15
    r12 = v4469;

    // 0x180673949: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2805;

    // 0x18067394d: mov r15, rdx
    r15 = v4537;

    // 0x180673950: xor r15, r9
    r15 = t5;

    // 0x180673953: imul r15, r9
    r15 = t6;

    // 0x180673957: mov rcx, r15
    rcx = v4548;

    // 0x18067395a: shr rcx, 0x3c
    rcx = t7;

    // 0x18067395e: mov r10, r15
    r10 = v4548;

    // 0x180673961: shr r10, 0x20
    r10 = t8;

    // 0x180673965: shr r10, cl
    r10 = t9;

    // 0x180673972: xor r10, r15
    r10 = t10;

    // 0x180673975: imul r10, r9
    r10 = t11;

    // 0x180673983: mov r14, rdx
    r14 = v4537;

    // 0x180673986: xor r14, r9
    r14 = t12;

    // 0x180673989: imul r14, r9
    r14 = t13;

    // 0x18067398d: mov rcx, r14
    rcx = v4617;

    // 0x180673990: shr rcx, 0x3c
    rcx = t14;

    // 0x180673994: mov r15, r14
    r15 = v4617;

    // 0x180673997: shr r15, 0x20
    r15 = t15;

    // 0x18067399b: shr r15, cl
    r15 = t16;

    // 0x18067399e: xor r15, r14
    r15 = t17;

    // 0x1806739a1: imul r15, r9
    r15 = t18;

    // 0x1806739af: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2878;

    // 0x1806739c3: sub r9, r13
    r9 = v4694;

    // 0x1806739ca: xor r15, r10
    r15 = t19;

    // 0x1806739d9: xor r14, r15
    r14 = t20;

    // 0x1806739dc: setne al
    rax = t21;

    // 0x1806739f0: mov rax, rdx
    rax = v4537;

    // 0x1806739f3: xor rax, r15
    rax = t22;

    // 0x1806739f6: imul rax, r15
    rax = t23;

    // 0x1806739fa: mov rcx, rax
    rcx = v4755;

    // 0x1806739fd: shr rcx, 0x3c
    rcx = t24;

    // 0x180673a01: mov r12, rax
    r12 = v4755;

    // 0x180673a04: shr r12, 0x20
    r12 = t25;

    // 0x180673a08: shr r12, cl
    r12 = t26;

    // 0x180673a0b: xor r12, rax
    r12 = t27;

    // 0x180673a0e: imul r12, r15
    r12 = t28;

    // 0x180673a12: xor r12, r10
    r12 = t29;

    // 0x180673a21: xor r15, r12
    r15 = t30;

    // 0x180673a24: setne al
    rax = t31;

    // 0x180673a38: mov rbx, rdx
    rbx = v4537;

    // 0x180673a3b: xor rbx, rax
    rbx = t32;

    // 0x180673a3e: imul rbx, rax
    rbx = t33;

    // 0x180673a42: mov rcx, rbx
    rcx = v4842;

    // 0x180673a45: shr rcx, 0x3c
    rcx = t34;

    // 0x180673a49: mov r12, rbx
    r12 = v4842;

    // 0x180673a4c: shr r12, 0x20
    r12 = t35;

    // 0x180673a50: shr r12, cl
    r12 = t36;

    // 0x180673a53: xor r12, rbx
    r12 = t37;

    // 0x180673a56: imul r12, rax
    r12 = t38;

    // 0x180673a5a: xor r12, r10
    r12 = t39;

    // 0x180673a69: xor rax, r12
    rax = t40;

    // 0x180673a6c: setne cl
    rcx = t41;

    // 0x180673a76: or r15, r14
    r15 = t42;

    // 0x180673a79: or r15, rax
    r15 = t43;

    // 0x180673a81: sete al
    rax = t44;

    // 0x180673a86: mov rsi, rax
    rsi = v4936;

    // 0x180673a97: xor rdx, rax
    rdx = t45;

    // 0x180673a9a: imul rdx, rax
    rdx = t46;

    // 0x180673a9e: mov rcx, rdx
    rcx = v4965;

    // 0x180673aa1: shr rcx, 0x3c
    rcx = t47;

    // 0x180673aa5: mov rbx, rdx
    rbx = v4965;

    // 0x180673aa8: shr rbx, 0x20
    rbx = t48;

    // 0x180673aac: shr rbx, cl
    rbx = t49;

    // 0x180673aaf: xor rbx, rdx
    rbx = t50;

    // 0x180673ab2: imul rbx, rax
    rbx = t51;

    // 0x180673ab6: xor rbx, r10
    rbx = t52;

    // 0x180673ac0: add r9, r13
    r9 = v4657;

    // 0x180673ac3: mov rax, rbx
    rax = v5005;

    // 0x180673ac6: sub rax, r9
    rax = v5031;

    // 0x180673ad3: add r12, rax
    r12 = t53;

    // 0x180673ae0: mov r14, qword ptr [rbp - 0x90]
    r14 = v3098;

    // 0x180673ae7: mov rbx, r14
    rbx = v5053;

    // 0x180673aea: xor rbx, r10
    rbx = t54;

    // 0x180673aed: imul rbx, r10
    rbx = t55;

    // 0x180673af1: mov rcx, rbx
    rcx = v5064;

    // 0x180673af4: shr rcx, 0x3c
    rcx = t56;

    // 0x180673af8: mov rax, rbx
    rax = v5064;

    // 0x180673afb: shr rax, 0x20
    rax = t57;

    // 0x180673aff: shr rax, cl
    rax = t58;

    // 0x180673b06: add r12, r9
    r12 = v5023;

    // 0x180673b09: xor rax, rbx
    rax = t59;

    // 0x180673b0c: imul rax, r10
    rax = t60;

    // 0x180673b1a: mov rbx, r14
    rbx = v5053;

    // 0x180673b1d: xor rbx, r10
    rbx = t61;

    // 0x180673b20: imul rbx, r10
    rbx = t62;

    // 0x180673b24: mov rcx, rbx
    rcx = v5127;

    // 0x180673b27: shr rcx, 0x3c
    rcx = t63;

    // 0x180673b2b: mov r9, rbx
    r9 = v5127;

    // 0x180673b2e: shr r9, 0x20
    r9 = t64;

    // 0x180673b32: shr r9, cl
    r9 = t65;

    // 0x180673b35: xor r9, rbx
    r9 = t66;

    // 0x180673b38: imul r9, r10
    r9 = t67;

    // 0x180673b3c: xor r9, rax
    r9 = t68;

    // 0x180673b49: mov rbx, r14
    rbx = v5053;

    // 0x180673b4c: xor rbx, r10
    rbx = t69;

    // 0x180673b4f: imul rbx, r10
    rbx = t70;

    // 0x180673b53: mov rcx, rbx
    rcx = v5185;

    // 0x180673b56: shr rcx, 0x3c
    rcx = t71;

    // 0x180673b5a: mov r15, rbx
    r15 = v5185;

    // 0x180673b5d: shr r15, 0x20
    r15 = t72;

    // 0x180673b61: shr r15, cl
    r15 = t73;

    // 0x180673b6e: xor rcx, r9
    rcx = t74;

    // 0x180673b71: mov r9, rcx
    r9 = v5216;

    // 0x180673b7b: xor r15, rbx
    r15 = t75;

    // 0x180673b7e: imul r15, r10
    r15 = t76;

    // 0x180673b82: xor r15, rax
    r15 = t77;

    // 0x180673b8f: xor r10, r15
    r10 = t78;

    // 0x180673b9b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3791;

    // 0x180673bb2: sub rdi, r12
    rdi = v5285;

    // 0x180673bc7: mov rcx, r9
    rcx = v5223;

    // 0x180673bca: or rcx, r10
    rcx = t79;

    // 0x180673bcd: sete bl
    rbx = t80;

    // 0x180673bda: mov r10, r14
    r10 = v5053;

    // 0x180673bdd: xor r10, r9
    r10 = t81;

    // 0x180673be0: imul r10, r9
    r10 = t82;

    // 0x180673be4: mov rcx, r10
    rcx = v5356;

    // 0x180673be7: shr rcx, 0x3c
    rcx = t83;

    // 0x180673beb: mov r15, r10
    r15 = v5356;

    // 0x180673bee: shr r15, 0x20
    r15 = t84;

    // 0x180673bf2: shr r15, cl
    r15 = t85;

    // 0x180673c03: and bl, dl
    rbx = t86;

    // 0x180673c05: xor r15, r10
    r15 = t87;

    // 0x180673c08: imul r15, r9
    r15 = t88;

    // 0x180673c0c: xor r15, rax
    r15 = t89;

    // 0x180673c19: xor rcx, r15
    rcx = t90;

    // 0x180673c26: sete r13b
    r13 = t91;

    // 0x180673c3a: xor r14, rsi
    r14 = t92;

    // 0x180673c3d: imul r14, rsi
    r14 = t93;

    // 0x180673c41: mov rcx, r14
    rcx = v5465;

    // 0x180673c44: shr rcx, 0x3c
    rcx = t94;

    // 0x180673c48: mov r8, r14
    r8 = v5465;

    // 0x180673c4b: shr r8, 0x20
    r8 = t95;

    // 0x180673c4f: shr r8, cl
    r8 = t96;

    // 0x180673c52: xor r8, r14
    r8 = t97;

    // 0x180673c55: imul r8, rsi
    r8 = t98;

    // 0x180673c59: xor r8, rax
    r8 = t99;

    // 0x180673c67: sub r8, rax
    r8 = v5505;

    // 0x180673c74: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3888;

    // 0x180673c78: mov r9, rdx
    r9 = v5535;

    // 0x180673c7b: xor r9, rax
    r9 = v5533;

    // 0x180673c82: mov rcx, r9
    rcx = v5546;

    // 0x180673c89: mov rsi, r9
    rsi = v5546;

    // 0x180673c9d: add rcx, r8
    rcx = t100;

    // 0x180673ca0: mov rdi, rcx
    rdi = v5577;

    // 0x180673cb4: mov r9, rdx
    r9 = v5535;

    // 0x180673cb7: xor r9, r8
    r9 = v5598;

    // 0x180673cbe: mov rcx, r9
    rcx = v5609;

    // 0x180673cc5: mov rax, r9
    rax = v5609;

    // 0x180673ce3: mov r9, rdx
    r9 = v5535;

    // 0x180673ce6: xor r9, r8
    r9 = v5656;

    // 0x180673ced: mov rcx, r9
    rcx = v5667;

    // 0x180673cf4: mov r10, r9
    r10 = v5667;

    // 0x180673d2f: mov r9, rdx
    r9 = v5535;

    // 0x180673d32: xor r9, r8
    r9 = v5739;

    // 0x180673d39: mov rcx, r9
    rcx = v5750;

    // 0x180673d40: mov r10, r9
    r10 = v5750;

    // 0x180673d7a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4427;

    // 0x180673d8e: mov rax, qword ptr [rbp - 0x38]
    rax = v3886;

    // 0x180673d9b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3717;

    // 0x180673dab: mov r12, qword ptr [rbp - 0x18]
    r12 = v2941;

    // 0x180673db2: mov r8, rax
    r8 = v5893;

    // 0x180673dbc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3072;

    // 0x180673dc3: sub r12, rsi
    r12 = t101;

    // 0x180673dc6: add r12, qword ptr [rbp - 0x58]
    r12 = t102;

    // 0x180673dd4: add r12, rax
    r12 = t103;

    // 0x180673de1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4074;

    // 0x180673dfc: mov rax, qword ptr [rbp - 0x20]
    rax = v2989;

    // 0x180673e00: sub rax, rsi
    rax = t104;

    // 0x180673e1c: mov rdi, r8
    rdi = v5901;

    // 0x180673e31: mov r14, r11
    r14 = v5969;

    // 0x180673e37: mov r15, qword ptr [rbp - 0x98]
    r15 = v4577;

    // 0x180673e3e: or r15, qword ptr [rbp - 0x78]
    r15 = v4676;

    // 0x180673e4c: mov r10, qword ptr [rbp - 0x28]
    r10 = v3033;

    // 0x180673e50: imul r9, r10
    r9 = t105;

    // 0x180673e54: sub r10, r14
    r10 = t106;

    // 0x180673e5b: or r15, qword ptr [rbp - 0x60]
    r15 = v4936;

    // 0x180673e67: or r13, qword ptr [rbp - 0x10]
    r13 = v5306;

    // 0x180673e6b: sub rdi, rsi
    rdi = t107;

    // 0x180673e6e: sub rdi, rax
    rdi = v6136;

    // 0x180673e79: mov r8, r12
    r8 = v5940;

    // 0x180673e7c: sub r8, rax
    r8 = v6167;

    // 0x180673e83: sub r8, rdi
    r8 = v6169;

    // 0x180673e89: mov rax, rsi
    rax = v5920;

    // 0x180673e8c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3861;

    // 0x180673e93: sub rsi, rax
    rsi = t108;

    // 0x180673e96: mov rcx, rsi
    rcx = v6193;

    // 0x180673e99: sub rcx, rdx
    rcx = v6201;

    // 0x180673e9c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5862;

    // 0x180673ea7: sub r8, rcx
    r8 = v6179;

    // 0x180673eb5: mov r15, qword ptr [rbp - 0x70]
    r15 = v3888;

    // 0x180673eb9: sub r15, rax
    r15 = t108;

    // 0x180673ebc: mov r8, rax
    r8 = v6189;

    // 0x180673ec3: sub rsi, r15
    rsi = v6193;

    // 0x180673ed1: sub r12, r15
    r12 = v5940;

    // 0x180673ed4: sub r12, rsi
    r12 = v6279;

    // 0x180673edb: or rbx, rdi
    rbx = v6211;

    // 0x180673ede: mov rax, qword ptr [rbp - 0xf0]
    rax = v5512;

    // 0x180673ee8: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5806;

    // 0x180673eef: sub rax, rdi
    rax = v6308;

    // 0x180673ef2: mov rsi, rax
    rsi = v6318;

    // 0x180673eff: add rax, rsi
    rax = v6328;

    // 0x180673f02: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5097;

    // 0x180673f09: add rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x180673f10: add rsi, qword ptr [rbp - 0x100]
    rsi = v6340;

    // 0x180673f17: add rsi, rdi
    rsi = v6348;

    // 0x180673f2f: add rdi, rax
    rdi = v6366;

    // 0x180673f36: add rdx, r8
    rdx = v6250;

    // 0x180673f39: add rdx, rcx
    rdx = v6408;

    // 0x180673f3c: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6225;

    // 0x180673f43: add r13, rdx
    r13 = v6416;

    // 0x180673f46: add r10, r14
    r10 = v6071;

    // 0x180673f49: sub r9, r10
    r9 = t109;

    // 0x180673f4c: mov r14, qword ptr [rbp - 0x60]
    r14 = v4936;

    // 0x180673f54: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3098;

    // 0x180673f5b: sub rcx, r10
    rcx = t110;

    // 0x180673f5e: sub rcx, r9
    rcx = v6458;

    // 0x180673f61: mov rax, qword ptr [rbp - 0x80]
    rax = v3124;

    // 0x180673f68: sub rax, r9
    rax = v6476;

    // 0x180673f6b: add r9, r10
    r9 = v6434;

    // 0x180673f6e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6129;

    // 0x180673f76: sub rax, rcx
    rax = v6484;

    // 0x180673f79: add r9, rcx
    r9 = v6492;

    // 0x180673f80: add r9, rax
    r9 = v6514;

    // 0x180673f83: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4074;

    // 0x180673fb0: mov rax, qword ptr [rbp - 0x138]
    rax = v3046;

    // 0x180673fb7: sub rax, r11
    rax = t111;

    // 0x180673fbf: add rax, r11
    rax = v6553;

    // 0x180673fc2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6026;

    // 0x180673fcc: mov rdi, rax
    rdi = v6593;

    // 0x180673fd3: mov rbx, r14
    rbx = v6450;

    // 0x180673fd6: mov r10, r14
    r10 = v6450;

    // 0x180673fd9: mov rax, qword ptr [rbp - 0xb0]
    rax = v3111;

    // 0x180673ff2: sub rdx, rax
    rdx = t112;

    // 0x180673ff5: add rdx, r14
    rdx = v6640;

    // 0x180673ff8: sub r14, rax
    r14 = t113;

    // 0x180673ffb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3888;

    // 0x180673fff: add r14, rcx
    r14 = v6656;

    // 0x180674005: sub rcx, rsi
    rcx = v6674;

    // 0x180674008: add rsi, rdi
    rsi = v6618;

    // 0x18067400b: mov r8, qword ptr [rbp - 0x38]
    r8 = v6299;

    // 0x180674013: add rsi, rcx
    rsi = v6690;

    // 0x180674020: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3059;

    // 0x180674027: imul rcx, rdi
    rcx = t114;

    // 0x180674035: add r11, rcx
    r11 = t115;

    // 0x180674047: imul rcx, rdi
    rcx = t116;

    // 0x18067404b: sub rcx, r11
    rcx = v6736;

    // 0x180674058: add rax, rcx
    rax = t117;

    // 0x18067405f: add rax, r11
    rax = v6730;

    // 0x180674062: add rdi, rax
    rdi = v6714;

    // 0x180674068: mov r11, r8
    r11 = v6698;

    // 0x18067406b: mov r10, qword ptr [rbp - 0x20]
    r10 = v6129;

    // 0x18067406f: or r11, r10
    r11 = v6788;

    // 0x180674076: add r11, rdi
    r11 = v6770;

    // 0x180674079: mov rax, qword ptr [rbp - 0xa8]
    rax = v3072;

    // 0x180674080: add rax, r15
    rax = v6809;

    // 0x180674083: add rax, qword ptr [rbp - 0x88]
    rax = v6811;

    // 0x18067408a: add r12, rax
    r12 = v6819;

    // 0x18067408d: mov rax, qword ptr [rbp - 0x150]
    rax = v3085;

    // 0x180674094: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3002;

    // 0x18067409b: sub rax, rcx
    rax = t118;

    // 0x1806740a3: add rax, rcx
    rax = v6837;

    // 0x1806740a6: mov rcx, rax
    rcx = v6851;

    // 0x1806740a9: mov rax, qword ptr [rbp - 0x120]
    rax = v4818;

    // 0x1806740b0: or rax, qword ptr [rbp - 0x130]
    rax = t119;

    // 0x1806740b7: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4905;

    // 0x1806740be: or rdi, rax
    rdi = t120;

    // 0x1806740c1: or rdi, qword ptr [rbp - 0x158]
    rdi = t121;

    // 0x1806740c8: or rdi, qword ptr [rbp - 0x10]
    rdi = v6879;

    // 0x1806740cc: or rdi, qword ptr [rbp - 0x30]
    rdi = v6886;

    // 0x1806740d0: or rdi, r8
    rdi = v6893;

    // 0x1806740dd: imul rax, rdi
    rax = t122;

    // 0x1806740eb: add rdi, rax
    rdi = t123;

    // 0x1806740ee: mov r15, qword ptr [rbp - 0x80]
    r15 = v3124;

    // 0x1806740f6: sub r15, rcx
    r15 = t124;

    // 0x1806740fd: mov rax, qword ptr [rbp - 0x40]
    rax = v5843;

    // 0x180674101: sub rax, rcx
    rax = t124;

    // 0x180674104: sub rax, r15
    rax = v6943;

    // 0x180674107: add r15, rcx
    r15 = v6859;

    // 0x18067410e: add r15, rax
    r15 = v6959;

    // 0x18067411f: add rax, qword ptr [rbp - 0xb0]
    rax = v3111;

    // 0x18067412a: add rax, rdx
    rax = v6985;

    // 0x18067412d: sub r14, rdx
    r14 = v6666;

    // 0x180674134: add r14, rax
    r14 = v6997;

    // 0x180674137: mov rcx, qword ptr [rbp - 0xb8]
    rcx = t125;

    // 0x18067413e: sub rcx, qword ptr [rbp - 0x58]
    rcx = t126;

    // 0x18067414c: add rax, rcx
    rax = t127;

    // 0x18067414f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5425;

    // 0x180674153: or rdx, qword ptr [rbp - 0x108]
    rdx = t128;

    // 0x18067415a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4074;

    // 0x180674167: or rdx, qword ptr [rbp - 0x110]
    rdx = t129;

    // 0x18067416e: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2673;

    // 0x180674175: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6389;

    // 0x1806741ae: mov r12, rdx
    r12 = v7074;

    // 0x1806741b1: setne dl
    rdx = t130;

    // 0x1806741b4: or dl, r10b
    rdx = t131;

    // 0x1806741b7: and dl, cl
    rdx = t132;

    // 0x1806741b9: movzx ecx, dl
    rcx = t133;

    // 0x1806741bc: mov r10, r8
    r10 = v6698;

    // 0x1806741bf: or rcx, r8
    rcx = v7197;

    // 0x1806741c2: imul rcx, rax
    rcx = t134;

    // 0x1806741c6: add rcx, qword ptr [rbp - 0x18]
    rcx = t135;

    // 0x1806741dc: add rax, qword ptr [rbp - 0x128]
    rax = t136;

    // 0x1806741f4: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4936;

    // 0x1806741fc: add rcx, rax
    rcx = v7243;

    // 0x180674211: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4577;

    // 0x180674234: add rcx, rdx
    rcx = v7290;

    // 0x18067423c: sub rdx, rcx
    rdx = v7286;

    // 0x180674249: add rsi, rdx
    rsi = v7312;

    // 0x180674250: sub rdx, rsi
    rdx = v7304;

    // 0x18067425d: add rdi, rdx
    rdi = v7334;

    // 0x180674265: sub rdx, rdi
    rdx = v7326;

    // 0x180674272: add r8, rdx
    r8 = v7356;

    // 0x18067427a: sub rdx, r8
    rdx = v7348;

    // 0x180674287: add r9, rdx
    r9 = v7378;

    // 0x18067428e: add rax, qword ptr [rbp - 0xc0]
    rax = v3020;

    // 0x180674295: add rax, rcx
    rax = v7392;

    // 0x180674298: add rax, rsi
    rax = v7400;

    // 0x18067429b: add rax, rdi
    rax = v7408;

    // 0x18067429e: add rax, r8
    rax = v7416;

    // 0x1806742a1: add rax, r9
    rax = v7424;

    // 0x1806742bb: pop rbp
    rbp = v2057;

    // 0x1803bb7c5: mov rsp, r12
    rsp = v7177;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6426;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6526;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6704;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6801;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6827;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6971;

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
    rsi = v7017;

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
    rax = v6925;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7212;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180011a82: mov r14, rcx
    r14 = v7498;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v2962;

    // 0x180011aa1: movabs r11, 0xcd4419f4915f21d5
    r11 = 0xcd4419f4915f21d5;

    // 0x180011ab5: mov r10, r9
    r10 = v7512;

    // 0x180011ab8: imul r10, rsi
    r10 = t137;

    // 0x180011abc: mov r12, r10
    r12 = v7680;

    // 0x180011abf: shr r12, 0x20
    r12 = t138;

    // 0x180011ac3: mov rcx, r10
    rcx = v7680;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t139;

    // 0x180011aca: shr r12, cl
    r12 = t140;

    // 0x180011ad7: xor r12, r10
    r12 = t141;

    // 0x180011ada: imul r12, rsi
    r12 = t142;

    // 0x180011ae3: xor r12, r9
    r12 = t143;

    // 0x180011aea: or r14, rdx
    r14 = 0x180304536;

    // 0x180011aed: mov r13, qword ptr [r8 + 0x10]
    r13 = 0x0;

    // 0x180011af1: mov rbp, qword ptr [r8 + 0x18]
    rbp = 0x0;

    // 0x180011af5: mov rcx, rbp
    rcx = v7756;

    // 0x180011af8: sub rcx, r13
    rcx = v7758;

    // 0x180011afb: lea rdx, [rbx + r13]
    rdx = v7668;

    // 0x180011b12: imul rdi, r12
    rdi = t144;

    // 0x180011b16: xor rdi, r11
    rdi = t145;

    // 0x180011b19: or rdx, rdi
    rdx = t146;

    // 0x180011b26: imul rcx, r12
    rcx = t147;

    // 0x180011b34: xor rsi, rcx
    rsi = t148;

    // 0x180011b37: imul r15, r12
    r15 = t149;

    // 0x180011b3b: xor r15, rax
    r15 = t150;

    // 0x180011b43: mov rax, rbp
    rax = v7756;

    // 0x180011b46: mov ecx, r15d
    rcx = t151;

    // 0x180011b4c: mov rcx, rsi
    rcx = v7827;

    // 0x180011b4f: sub rcx, rax
    rcx = v7866;

    // 0x180011b57: add rax, rbp
    rax = v7756;

    // 0x180011b5d: cmova rax, rdx
    rax = t152;

    // 0x180011b61: mov rsi, rax
    rsi = v7901;

    // 0x180011b64: lea rdx, [rsi + r15]
    rdx = t153;

    // 0x180011b68: mov ecx, r15d
    rcx = t154;

    // 0x180011b6b: shl rdx, cl
    rdx = t155;

    // 0x180011b78: imul rax, r12
    rax = t156;

    // 0x180011b86: xor rcx, qword ptr [rsp + 0x40]
    rcx = t157;

    // 0x180011b8b: xor rcx, rax
    rcx = t158;

    // 0x180011b98: imul rax, r12
    rax = t159;

    // 0x180011ba3: sub r8, rax
    r8 = t160;

    // 0x180011ba6: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee7f = t168;
    *(uint8_t*)0x7fff001fee7e = t169;
    *(uint8_t*)0x7fff001fee7d = t170;
    *(uint8_t*)0x7fff001fee7c = t171;
    *(uint8_t*)0x7fff001fee7b = t172;
    *(uint8_t*)0x7fff001fee7a = t173;
    *(uint8_t*)0x7fff001fee79 = t174;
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
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001feebf = t182;
    *(uint8_t*)0x7fff001feebe = t183;
    *(uint8_t*)0x7fff001feebd = t184;
    *(uint8_t*)0x7fff001feebc = t185;
    *(uint8_t*)0x7fff001feebb = t186;
    *(uint8_t*)0x7fff001feeba = t187;
    *(uint8_t*)0x7fff001feeb9 = t188;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t189;
    *(uint8_t*)0x7fff001feec6 = t190;
    *(uint8_t*)0x7fff001feec5 = t191;
    *(uint8_t*)0x7fff001feec4 = t192;
    *(uint8_t*)0x7fff001feec3 = t193;
    *(uint8_t*)0x7fff001feec2 = t194;
    *(uint8_t*)0x7fff001feec1 = t195;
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
    *(uint8_t*)0x7fff001feee7 = t196;
    *(uint8_t*)0x7fff001feee6 = t197;
    *(uint8_t*)0x7fff001feee5 = t198;
    *(uint8_t*)0x7fff001feee4 = t199;
    *(uint8_t*)0x7fff001feee3 = t200;
    *(uint8_t*)0x7fff001feee2 = t201;
    *(uint8_t*)0x7fff001feee1 = t202;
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
    *(uint8_t*)0x7fff001feeff = t203;
    *(uint8_t*)0x7fff001feefe = t204;
    *(uint8_t*)0x7fff001feefd = t205;
    *(uint8_t*)0x7fff001feefc = t206;
    *(uint8_t*)0x7fff001feefb = t207;
    *(uint8_t*)0x7fff001feefa = t208;
    *(uint8_t*)0x7fff001feef9 = t209;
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
    *(uint8_t*)0x7fff001fef0f = t210;
    *(uint8_t*)0x7fff001fef0e = t211;
    *(uint8_t*)0x7fff001fef0d = t212;
    *(uint8_t*)0x7fff001fef0c = t213;
    *(uint8_t*)0x7fff001fef0b = t214;
    *(uint8_t*)0x7fff001fef0a = t215;
    *(uint8_t*)0x7fff001fef09 = t216;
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
    *(uint8_t*)0x7fff001fef37 = t217;
    *(uint8_t*)0x7fff001fef36 = t218;
    *(uint8_t*)0x7fff001fef35 = t219;
    *(uint8_t*)0x7fff001fef34 = t220;
    *(uint8_t*)0x7fff001fef33 = t221;
    *(uint8_t*)0x7fff001fef32 = t222;
    *(uint8_t*)0x7fff001fef31 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t231;
    *(uint8_t*)0x7fff001fef7e = t232;
    *(uint8_t*)0x7fff001fef7d = t233;
    *(uint8_t*)0x7fff001fef7c = t234;
    *(uint8_t*)0x7fff001fef7b = t235;
    *(uint8_t*)0x7fff001fef7a = t236;
    *(uint8_t*)0x7fff001fef79 = t237;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t238;
    *(uint8_t*)0x7fff001fefbe = t239;
    *(uint8_t*)0x7fff001fefbd = t240;
    *(uint8_t*)0x7fff001fefbc = t241;
    *(uint8_t*)0x7fff001fefbb = t242;
    *(uint8_t*)0x7fff001fefba = t243;
    *(uint8_t*)0x7fff001fefb9 = t244;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1804032ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b08fc7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b08fd8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180673331: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180673340: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x8;
    *(uint8_t*)0x7fff001fed6d = 0x16;
    *(uint8_t*)0x7fff001fed6c = 0xf2;
    *(uint8_t*)0x7fff001fed6b = 0xad;
    *(uint8_t*)0x7fff001fed6a = 0x69;
    *(uint8_t*)0x7fff001fed69 = 0x48;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x18067334c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t245;
    *(uint8_t*)0x7fff001fee06 = t246;
    *(uint8_t*)0x7fff001fee05 = t247;
    *(uint8_t*)0x7fff001fee04 = t248;
    *(uint8_t*)0x7fff001fee03 = t249;
    *(uint8_t*)0x7fff001fee02 = t250;
    *(uint8_t*)0x7fff001fee01 = t251;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x180673379: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfa65264e0e7e790d;

    // 0x18067337f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2848;

    // 0x180673392: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfa65264e0e7e790e;

    // 0x18067339b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x18067340b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t252;
    *(uint8_t*)0x7fff001fee16 = t253;
    *(uint8_t*)0x7fff001fee15 = t254;
    *(uint8_t*)0x7fff001fee14 = t255;
    *(uint8_t*)0x7fff001fee13 = t256;
    *(uint8_t*)0x7fff001fee12 = t257;
    *(uint8_t*)0x7fff001fee11 = t258;
    *(uint64_t*)0x7fff001fee10 = v2989;

    // 0x180673417: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t259;
    *(uint8_t*)0x7fff001fed96 = t260;
    *(uint8_t*)0x7fff001fed95 = t261;
    *(uint8_t*)0x7fff001fed94 = t262;
    *(uint8_t*)0x7fff001fed93 = t263;
    *(uint8_t*)0x7fff001fed92 = t264;
    *(uint8_t*)0x7fff001fed91 = t265;
    *(uint64_t*)0x7fff001fed90 = v3002;

    // 0x180673423: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3020;

    // 0x18067342f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t266;
    *(uint8_t*)0x7fff001fee0e = t267;
    *(uint8_t*)0x7fff001fee0d = t268;
    *(uint8_t*)0x7fff001fee0c = t269;
    *(uint8_t*)0x7fff001fee0b = t270;
    *(uint8_t*)0x7fff001fee0a = t271;
    *(uint8_t*)0x7fff001fee09 = t272;
    *(uint64_t*)0x7fff001fee08 = v3033;

    // 0x18067343b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t273;
    *(uint8_t*)0x7fff001fecfe = t274;
    *(uint8_t*)0x7fff001fecfd = t275;
    *(uint8_t*)0x7fff001fecfc = t276;
    *(uint8_t*)0x7fff001fecfb = t277;
    *(uint8_t*)0x7fff001fecfa = t278;
    *(uint8_t*)0x7fff001fecf9 = t279;
    *(uint64_t*)0x7fff001fecf8 = v3046;

    // 0x18067344a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t280;
    *(uint8_t*)0x7fff001fecf6 = t281;
    *(uint8_t*)0x7fff001fecf5 = t282;
    *(uint8_t*)0x7fff001fecf4 = t283;
    *(uint8_t*)0x7fff001fecf3 = t284;
    *(uint8_t*)0x7fff001fecf2 = t285;
    *(uint8_t*)0x7fff001fecf1 = t286;
    *(uint64_t*)0x7fff001fecf0 = v3059;

    // 0x180673459: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t287;
    *(uint8_t*)0x7fff001fed8e = t288;
    *(uint8_t*)0x7fff001fed8d = t289;
    *(uint8_t*)0x7fff001fed8c = t290;
    *(uint8_t*)0x7fff001fed8b = t291;
    *(uint8_t*)0x7fff001fed8a = t292;
    *(uint8_t*)0x7fff001fed89 = t293;
    *(uint64_t*)0x7fff001fed88 = v3072;

    // 0x180673468: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t294;
    *(uint8_t*)0x7fff001fece6 = t295;
    *(uint8_t*)0x7fff001fece5 = t296;
    *(uint8_t*)0x7fff001fece4 = t297;
    *(uint8_t*)0x7fff001fece3 = t298;
    *(uint8_t*)0x7fff001fece2 = t299;
    *(uint8_t*)0x7fff001fece1 = t300;
    *(uint64_t*)0x7fff001fece0 = v3085;

    // 0x180673477: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v3098;

    // 0x180673486: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v3111;

    // 0x180673495: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3124;

    // 0x1806734a1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t315;
    *(uint8_t*)0x7fff001fed7e = t316;
    *(uint8_t*)0x7fff001fed7d = t317;
    *(uint8_t*)0x7fff001fed7c = t318;
    *(uint8_t*)0x7fff001fed7b = t319;
    *(uint8_t*)0x7fff001fed7a = t320;
    *(uint8_t*)0x7fff001fed79 = t321;
    *(uint64_t*)0x7fff001fed78 = v3137;

    // 0x1806734b2: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v2962;

    // 0x1806734c2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x52e74ea3c01c0d86;

    // 0x1806734cb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x18067350f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3234;

    // 0x180673557: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x18067363e: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180673646: cmp r14, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180673677: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3717;

    // 0x1806736a1: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xcef8465355e7ac65;

    // 0x1806736a4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1806736b4: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xcef8465355e7ac66;

    // 0x180673709: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3861;

    // 0x18067371e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3888;

    // 0x180673764: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3791;

    // 0x1806737de: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3886;

    // 0x1806738f0: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4427;

    // 0x180673939: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfd07ad5950168072;

    // 0x18067396b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4577;

    // 0x1806739ab: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xb;
    *(uint8_t*)0x7fff001fedce = 0xd1;
    *(uint8_t*)0x7fff001fedcd = 0x23;
    *(uint8_t*)0x7fff001fedcc = 0x5f;
    *(uint8_t*)0x7fff001fedcb = 0x54;
    *(uint8_t*)0x7fff001fedca = 0x3c;
    *(uint8_t*)0x7fff001fedc9 = 0xac;
    *(uint64_t*)0x7fff001fedc8 = v4074;

    // 0x1806739b5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4676;

    // 0x1806739df: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4731;

    // 0x180673a27: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4818;

    // 0x180673a6f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4905;

    // 0x180673a89: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4936;

    // 0x180673ab9: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t322;
    *(uint8_t*)0x7fff001fed0e = t323;
    *(uint8_t*)0x7fff001fed0d = t324;
    *(uint8_t*)0x7fff001fed0c = t325;
    *(uint8_t*)0x7fff001fed0b = t326;
    *(uint8_t*)0x7fff001fed0a = t327;
    *(uint8_t*)0x7fff001fed09 = t328;
    *(uint64_t*)0x7fff001fed08 = v5005;

    // 0x180673b74: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t329;
    *(uint8_t*)0x7fff001fed26 = t330;
    *(uint8_t*)0x7fff001fed25 = t331;
    *(uint8_t*)0x7fff001fed24 = t332;
    *(uint8_t*)0x7fff001fed23 = t333;
    *(uint8_t*)0x7fff001fed22 = t334;
    *(uint8_t*)0x7fff001fed21 = t335;
    *(uint64_t*)0x7fff001fed20 = v5216;

    // 0x180673b92: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t336;
    *(uint8_t*)0x7fff001fed2e = t337;
    *(uint8_t*)0x7fff001fed2d = t338;
    *(uint8_t*)0x7fff001fed2c = t339;
    *(uint8_t*)0x7fff001fed2b = t340;
    *(uint8_t*)0x7fff001fed2a = t341;
    *(uint8_t*)0x7fff001fed29 = t342;
    *(uint64_t*)0x7fff001fed28 = v5256;

    // 0x180673bab: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5097;

    // 0x180673bb8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5306;

    // 0x180673bc0: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5319;

    // 0x180673bff: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff1d7 = t343;
    *(uint8_t*)0x7fff001ff1d6 = t344;
    *(uint8_t*)0x7fff001ff1d5 = t345;
    *(uint8_t*)0x7fff001ff1d4 = t346;
    *(uint8_t*)0x7fff001ff1d3 = t347;
    *(uint8_t*)0x7fff001ff1d2 = t348;
    *(uint8_t*)0x7fff001ff1d1 = t349;
    *(uint64_t*)0x7fff001ff1d0 = v4133;

    // 0x180673c1c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t350;
    *(uint8_t*)0x7fff001fedee = t351;
    *(uint8_t*)0x7fff001feded = t352;
    *(uint8_t*)0x7fff001fedec = t353;
    *(uint8_t*)0x7fff001fedeb = t354;
    *(uint8_t*)0x7fff001fedea = t355;
    *(uint8_t*)0x7fff001fede9 = t356;
    *(uint64_t*)0x7fff001fede8 = v5425;

    // 0x180673c60: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5512;

    // 0x180673d65: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5806;

    // 0x180673d6c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5449;

    // 0x180673d82: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5843;

    // 0x180673d94: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5862;

    // 0x180673db5: sub qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t357;
    *(uint8_t*)0x7fff001fed7e = t358;
    *(uint8_t*)0x7fff001fed7d = t359;
    *(uint8_t*)0x7fff001fed7c = t360;
    *(uint8_t*)0x7fff001fed7b = t361;
    *(uint8_t*)0x7fff001fed7a = t362;
    *(uint8_t*)0x7fff001fed79 = t363;
    *(uint64_t*)0x7fff001fed78 = t125;

    // 0x180673e18: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x50;
    *(uint8_t*)0x7fff001fedde = 0x37;
    *(uint8_t*)0x7fff001feddd = 0x32;
    *(uint8_t*)0x7fff001feddc = 0xa3;
    *(uint8_t*)0x7fff001feddb = 0x24;
    *(uint8_t*)0x7fff001fedda = 0xf2;
    *(uint8_t*)0x7fff001fedd9 = 0xe5;
    *(uint64_t*)0x7fff001fedd8 = v6006;

    // 0x180673e22: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x7b;
    *(uint8_t*)0x7fff001fee1e = 0x46;
    *(uint8_t*)0x7fff001fee1d = 0xba;
    *(uint8_t*)0x7fff001fee1c = 0x29;
    *(uint8_t*)0x7fff001fee1b = 0x77;
    *(uint8_t*)0x7fff001fee1a = 0x37;
    *(uint8_t*)0x7fff001fee19 = 0xfe;
    *(uint64_t*)0x7fff001fee18 = v6026;

    // 0x180673e5f: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6107;

    // 0x180673e75: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6129;

    // 0x180673eae: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6225;

    // 0x180673eca: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6264;

    // 0x180673f27: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6299;

    // 0x180673f32: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xa4;
    *(uint8_t*)0x7fff001fede6 = 0xb1;
    *(uint8_t*)0x7fff001fede5 = 0x74;
    *(uint8_t*)0x7fff001fede4 = 0x6a;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0x60;
    *(uint8_t*)0x7fff001fede1 = 0x36;
    *(uint64_t*)0x7fff001fede0 = v6389;

    // 0x180674179: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0xa4;
    *(uint8_t*)0x7fff001fee46 = 0xb1;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0x6a;
    *(uint8_t*)0x7fff001fee43 = 0xd8;
    *(uint8_t*)0x7fff001fee42 = 0x60;
    *(uint8_t*)0x7fff001fee41 = 0x36;
    *(uint64_t*)0x7fff001fee40 = v7076;

    // 0x18067417c: mov qword ptr [rdx + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t364;
    *(uint8_t*)0x7fff001fee7e = t365;
    *(uint8_t*)0x7fff001fee7d = t366;
    *(uint8_t*)0x7fff001fee7c = t367;
    *(uint8_t*)0x7fff001fee7b = t368;
    *(uint8_t*)0x7fff001fee7a = t369;
    *(uint8_t*)0x7fff001fee79 = t370;
    *(uint64_t*)0x7fff001fee78 = v6426;

    // 0x180674180: mov qword ptr [rdx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6526;

    // 0x180674184: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x30;
    *(uint8_t*)0x7fff001feec1 = 0x45;
    *(uint64_t*)0x7fff001feec0 = v6704;

    // 0x18067418b: mov qword ptr [rdx + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t371;
    *(uint8_t*)0x7fff001feee6 = t372;
    *(uint8_t*)0x7fff001feee5 = t373;
    *(uint8_t*)0x7fff001feee4 = t374;
    *(uint8_t*)0x7fff001feee3 = t375;
    *(uint8_t*)0x7fff001feee2 = t376;
    *(uint8_t*)0x7fff001feee1 = t377;
    *(uint64_t*)0x7fff001feee0 = v6801;

    // 0x180674192: mov qword ptr [rdx + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t378;
    *(uint8_t*)0x7fff001feefe = t379;
    *(uint8_t*)0x7fff001feefd = t380;
    *(uint8_t*)0x7fff001feefc = t381;
    *(uint8_t*)0x7fff001feefb = t382;
    *(uint8_t*)0x7fff001feefa = t383;
    *(uint8_t*)0x7fff001feef9 = t384;
    *(uint64_t*)0x7fff001feef8 = v6827;

    // 0x180674199: mov qword ptr [rdx + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t385;
    *(uint8_t*)0x7fff001fef0e = t386;
    *(uint8_t*)0x7fff001fef0d = t387;
    *(uint8_t*)0x7fff001fef0c = t388;
    *(uint8_t*)0x7fff001fef0b = t389;
    *(uint8_t*)0x7fff001fef0a = t390;
    *(uint8_t*)0x7fff001fef09 = t391;
    *(uint64_t*)0x7fff001fef08 = v6971;

    // 0x1806741a0: mov qword ptr [rdx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
    *(uint64_t*)0x7fff001fef60 = v7017;

    // 0x1806741a7: mov qword ptr [rdx + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v6925;

    // 0x1806741b9: movzx ecx, dl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x1806741ca: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t401;
    *(uint8_t*)0x7fff001fefbe = t402;
    *(uint8_t*)0x7fff001fefbd = t403;
    *(uint8_t*)0x7fff001fefbc = t404;
    *(uint8_t*)0x7fff001fefbb = t405;
    *(uint8_t*)0x7fff001fefba = t406;
    *(uint8_t*)0x7fff001fefb9 = t407;
    *(uint64_t*)0x7fff001fefb8 = v7212;

    // 0x1806741ff: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7257;

    // 0x1803bb7c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb7cd;

    // 0x1803bb7d5: call 0x180011a72
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x1803bb7da;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t408;
    *(uint8_t*)0x7fff001feff6 = t409;
    *(uint8_t*)0x7fff001feff5 = t410;
    *(uint8_t*)0x7fff001feff4 = t411;
    *(uint8_t*)0x7fff001feff3 = t412;
    *(uint8_t*)0x7fff001feff2 = t413;
    *(uint8_t*)0x7fff001feff1 = t414;
    *(uint64_t*)0x7fff001feff0 = v7506;

    // 0x180011a74: push r14
    *(uint8_t*)0x7fff001fefef = t415;
    *(uint8_t*)0x7fff001fefee = t416;
    *(uint8_t*)0x7fff001fefed = t417;
    *(uint8_t*)0x7fff001fefec = t418;
    *(uint8_t*)0x7fff001fefeb = t419;
    *(uint8_t*)0x7fff001fefea = t420;
    *(uint8_t*)0x7fff001fefe9 = t421;
    *(uint64_t*)0x7fff001fefe8 = v7510;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = t422;
    *(uint8_t*)0x7fff001fefe6 = t423;
    *(uint8_t*)0x7fff001fefe5 = t424;
    *(uint8_t*)0x7fff001fefe4 = t425;
    *(uint8_t*)0x7fff001fefe3 = t426;
    *(uint8_t*)0x7fff001fefe2 = t427;
    *(uint8_t*)0x7fff001fefe1 = t428;
    *(uint64_t*)0x7fff001fefe0 = v7530;

    // 0x180011a78: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7520;

    // 0x180011a7a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t429;
    *(uint8_t*)0x7fff001fefd6 = t430;
    *(uint8_t*)0x7fff001fefd5 = t431;
    *(uint8_t*)0x7fff001fefd4 = t432;
    *(uint8_t*)0x7fff001fefd3 = t433;
    *(uint8_t*)0x7fff001fefd2 = t434;
    *(uint8_t*)0x7fff001fefd1 = t435;
    *(uint64_t*)0x7fff001fefd0 = v7526;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t436;
    *(uint8_t*)0x7fff001fefce = t437;
    *(uint8_t*)0x7fff001fefcd = t438;
    *(uint8_t*)0x7fff001fefcc = t439;
    *(uint8_t*)0x7fff001fefcb = t440;
    *(uint8_t*)0x7fff001fefca = t441;
    *(uint8_t*)0x7fff001fefc9 = t442;
    *(uint64_t*)0x7fff001fefc8 = v7484;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t443;
    *(uint8_t*)0x7fff001fefc6 = t444;
    *(uint8_t*)0x7fff001fefc5 = t445;
    *(uint8_t*)0x7fff001fefc4 = t446;
    *(uint8_t*)0x7fff001fefc3 = t447;
    *(uint8_t*)0x7fff001fefc2 = t448;
    *(uint8_t*)0x7fff001fefc1 = t449;
    *(uint64_t*)0x7fff001fefc0 = v7540;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = t450;
    *(uint8_t*)0x7fff001fefbe = t451;
    *(uint8_t*)0x7fff001fefbd = t452;
    *(uint8_t*)0x7fff001fefbc = t453;
    *(uint8_t*)0x7fff001fefbb = t454;
    *(uint8_t*)0x7fff001fefba = t455;
    *(uint8_t*)0x7fff001fefb9 = t456;
    *(uint64_t*)0x7fff001fefb8 = v7518;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v7512;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v7668;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = t464;
    *(uint8_t*)0x7fff001fefa6 = t465;
    *(uint8_t*)0x7fff001fefa5 = t466;
    *(uint8_t*)0x7fff001fefa4 = t467;
    *(uint8_t*)0x7fff001fefa3 = t468;
    *(uint8_t*)0x7fff001fefa2 = t469;
    *(uint8_t*)0x7fff001fefa1 = t470;
    *(uint64_t*)0x7fff001fefa0 = v7490;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7768;

    // 0x180011b3e: cmp rdx, rsi
    *(bytes<0>*)<sym> = t471;

    // 0x180011b46: mov ecx, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x180011b52: cmp rbp, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x180011b5a: cmp rdx, rax
    *(bytes<0>*)<sym> = v7812;

    // 0x180011b68: mov ecx, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x180011ba6: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x1;
    *(uint8_t*)0x7fff001fef69 = 0x1b;
    *(uint64_t*)0x7fff001fef68 = 0x180011ba9;

    // 0x7efca2ed9640e3b: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t474;
    *(uint8_t*)0x867286d5c7f027c0 = t474;

    // 0x7efca2ed9640e3d: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t475;
    *(uint8_t*)0x867286d5c7f027c0 = t475;

    // 0x7efca2ed9640e3f: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t476;
    *(uint8_t*)0x867286d5c7f027c0 = t476;

    // 0x7efca2ed9640e41: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t477;
    *(uint8_t*)0x867286d5c7f027c0 = t477;

    // 0x7efca2ed9640e43: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t478;
    *(uint8_t*)0x867286d5c7f027c0 = t478;

    // 0x7efca2ed9640e45: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t479;
    *(uint8_t*)0x867286d5c7f027c0 = t479;

    // 0x7efca2ed9640e47: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t480;
    *(uint8_t*)0x867286d5c7f027c0 = t480;

    // 0x7efca2ed9640e49: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t481;
    *(uint8_t*)0x867286d5c7f027c0 = t481;

    // 0x7efca2ed9640e4b: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t482;
    *(uint8_t*)0x867286d5c7f027c0 = t482;

    // 0x7efca2ed9640e4d: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t483;
    *(uint8_t*)0x867286d5c7f027c0 = t483;

    // 0x7efca2ed9640e4f: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t484;
    *(uint8_t*)0x867286d5c7f027c0 = t484;

    // 0x7efca2ed9640e51: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t485;
    *(uint8_t*)0x867286d5c7f027c0 = t485;

    // 0x7efca2ed9640e53: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t486;
    *(uint8_t*)0x867286d5c7f027c0 = t486;

    // 0x7efca2ed9640e55: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t487;
    *(uint8_t*)0x867286d5c7f027c0 = t487;

    // 0x7efca2ed9640e57: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t488;
    *(uint8_t*)0x867286d5c7f027c0 = t488;

    // 0x7efca2ed9640e59: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t489;
    *(uint8_t*)0x867286d5c7f027c0 = t489;

    // 0x7efca2ed9640e5b: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t490;
    *(uint8_t*)0x867286d5c7f027c0 = t490;

    // 0x7efca2ed9640e5d: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t491;
    *(uint8_t*)0x867286d5c7f027c0 = t491;

    // 0x7efca2ed9640e5f: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t492;
    *(uint8_t*)0x867286d5c7f027c0 = t492;

    // 0x7efca2ed9640e61: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t493;
    *(uint8_t*)0x867286d5c7f027c0 = t493;

    // 0x7efca2ed9640e63: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t494;
    *(uint8_t*)0x867286d5c7f027c0 = t494;

    // 0x7efca2ed9640e65: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t495;
    *(uint8_t*)0x867286d5c7f027c0 = t495;

    // 0x7efca2ed9640e67: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t496;
    *(uint8_t*)0x867286d5c7f027c0 = t496;

    // 0x7efca2ed9640e69: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t497;
    *(uint8_t*)0x867286d5c7f027c0 = t497;

    // 0x7efca2ed9640e6b: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t498;
    *(uint8_t*)0x867286d5c7f027c0 = t498;

    // 0x7efca2ed9640e6d: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t499;
    *(uint8_t*)0x867286d5c7f027c0 = t499;

    // 0x7efca2ed9640e6f: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t500;
    *(uint8_t*)0x867286d5c7f027c0 = t500;

    // 0x7efca2ed9640e71: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t501;
    *(uint8_t*)0x867286d5c7f027c0 = t501;

    // 0x7efca2ed9640e73: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t502;
    *(uint8_t*)0x867286d5c7f027c0 = t502;

    // 0x7efca2ed9640e75: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t503;
    *(uint8_t*)0x867286d5c7f027c0 = t503;

    // 0x7efca2ed9640e77: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t504;
    *(uint8_t*)0x867286d5c7f027c0 = t504;

    // 0x7efca2ed9640e79: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t505;
    *(uint8_t*)0x867286d5c7f027c0 = t505;

    // 0x7efca2ed9640e7b: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t506;
    *(uint8_t*)0x867286d5c7f027c0 = t506;

    // 0x7efca2ed9640e7d: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t507;
    *(uint8_t*)0x867286d5c7f027c0 = t507;

    // 0x7efca2ed9640e7f: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t508;
    *(uint8_t*)0x867286d5c7f027c0 = t508;

    // 0x7efca2ed9640e81: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t509;
    *(uint8_t*)0x867286d5c7f027c0 = t509;

    // 0x7efca2ed9640e83: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t510;
    *(uint8_t*)0x867286d5c7f027c0 = t510;

    // 0x7efca2ed9640e85: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t511;
    *(uint8_t*)0x867286d5c7f027c0 = t511;

    // 0x7efca2ed9640e87: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t512;
    *(uint8_t*)0x867286d5c7f027c0 = t512;

    // 0x7efca2ed9640e89: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t513;
    *(uint8_t*)0x867286d5c7f027c0 = t513;

    // 0x7efca2ed9640e8b: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t514;
    *(uint8_t*)0x867286d5c7f027c0 = t514;

    // 0x7efca2ed9640e8d: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t515;
    *(uint8_t*)0x867286d5c7f027c0 = t515;

    // 0x7efca2ed9640e8f: add byte ptr [rax], al
    *(uint8_t*)0x867286d5c7f027c0 = t516;
    *(uint8_t*)0x867286d5c7f027c0 = t516;
```
