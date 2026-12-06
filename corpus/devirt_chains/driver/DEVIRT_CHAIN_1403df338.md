# Devirtualized pseudocode — chain driver_1403df338

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403df338` |
| seed | `0xf015a9e29ea2ce6` |
| insns_emulated | `3421` |
| expected_insns | `797` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c6a7719e0897ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 797 |
| raw mem_writes | 6017 |
| stmts after lifting | 1828 |
| constant-only writes before fold | 1029 |
| constant-only writes after fold  | 1029 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 504 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xf03d4ace6faf148a
   rdx = 0x8c6a7719e088400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8c6a7719e0897d0
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2794)
    t2 = (v2859 + v2809)
    t3 = (v3205 - v2794)
    t4 = (v2800 + v2794)
    t5 = (v3243 + v3231)
    t6 = (v2809 - v3272)
    t7 = (v3287 + v3279)
    t8 = (v2794 - v3203)
    t9 = (v3272 + v3297)
   t10 = (v3313 + v3305)
   t11 = (v3203 + v3357)
   t12 = (v3382 + v3297)
   t13 = (v3389 - v3357)
   t14 = (v3405 + v3397)
   t15 = (v4997 ^ v4993)
   t16 = (v4999 * v4993)
   t17 = (v5010 >> 0x3c)
   t18 = (v5019 >> 0x20)
   t19 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t20 = (v5028 ^ v5006)
   t21 = (v5044 ^ v5042)
   t22 = (v5046 * v5042)
   t23 = (v5057 >> 0x3c)
   t24 = (v5066 >> 0x20)
   t25 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t26 = (v5035 * v4993)
   t27 = (v5075 ^ v5053)
   t28 = (v5086 * v5042)
   t29 = (v5082 ^ v5093)
   t30 = (v5106 ^ v5104)
   t31 = (v5108 * v5104)
   t32 = (v5119 >> 0x3c)
   t33 = (v5128 >> 0x20)
   t34 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t35 = (v5144 ^ v5097)
   t36 = (v5137 ^ v5115)
   t37 = (v5153 * v5104)
   t38 = (v5160 ^ v5093)
   t39 = (v5171 ^ v5164)
   t40 = (v5173 | v5146)
   t41 = (v5189 ^ v5187)
   t42 = (v5202 * v5187)
   t43 = (v5213 >> 0x3c)
   t44 = (v5222 >> 0x20)
   t45 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t46 = (v5231 ^ v5209)
   t47 = (v5238 * v5187)
   t48 = (v5245 ^ v5093)
   t49 = (v5256 ^ v5249)
   t50 = (v5258 | v5180)
   t51 = concat(0x0, ((v5332 == 1) ? 0x1 : 0x0))
   t52 = (v4995 ^ v5336)
   t53 = (v5338 * v5336)
   t54 = (v5349 >> 0x3c)
   t55 = (v5358 >> 0x20)
   t56 = (v5360 >> (zext<64>(extract<7:0>(v5351)) & 0x3f))
   t57 = zext<?>(v5374)
   t58 = (v5367 ^ v5345)
   t59 = (v5382 * v5336)
   t60 = (v5389 ^ v5093)
   t61 = (v5393 - v5400)
   t62 = (v5416 + v5408)
   t63 = (v5418 * v5375)
   t64 = (v5466 + v5400)
   t65 = (v5536 - v5470)
   t66 = (v5563 - v5470)
   t67 = (v5565 - v5559)
   t68 = (v5581 + v5573)
   t69 = (v5606 ^ v5602)
   t70 = (v5608 * v5602)
   t71 = (v5619 >> 0x3c)
   t72 = (v5628 >> 0x20)
   t73 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t74 = (v5637 ^ v5615)
   t75 = (v5653 ^ v5651)
   t76 = (v5655 * v5651)
   t77 = (v5666 >> 0x3c)
   t78 = (v5675 >> 0x20)
   t79 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t80 = (v5644 * v5602)
   t81 = (v5684 ^ v5662)
   t82 = (v5695 * v5651)
   t83 = (v5691 ^ v5702)
   t84 = (v5715 ^ v5713)
   t85 = (v5717 * v5713)
   t86 = (v5728 >> 0x3c)
   t87 = (v5737 >> 0x20)
   t88 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
   t89 = (v5753 ^ v5706)
   t90 = (v5746 ^ v5724)
   t91 = (v5762 * v5713)
   t92 = (v5769 ^ v5702)
   t93 = (v5780 ^ v5773)
   t94 = (v5793 + v5470)
   t95 = (v5803 - v5795)
   t96 = (v5782 | v5755)
   t97 = concat(extract<63:8>(v5773), ((v5835 == 1) ? 0x1 : 0x0))
   t98 = (v5841 ^ v5839)
   t99 = (v5843 * v5839)
  t100 = (v5854 >> 0x3c)
  t101 = (v5863 >> 0x20)
  t102 = (v5865 >> (zext<64>(extract<7:0>(v5856)) & 0x3f))
  t103 = concat(extract<63:8>(v5773), (((v5835 == 1) ? 0x1 : 0x0) & 0x1))
  t104 = (v5872 ^ v5850)
  t105 = (v5886 * v5839)
  t106 = (v5893 ^ v5702)
  t107 = concat(0x0, ((v5919 == 1) ? 0x1 : 0x0))
  t108 = (v5604 ^ v5925)
  t109 = (v5927 * v5925)
  t110 = (v5938 >> 0x3c)
  t111 = (v5947 >> 0x20)
  t112 = (v5949 >> (zext<64>(extract<7:0>(v5940)) & 0x3f))
  t113 = zext<?>(v5964)
  t114 = zext<?>(v5967)
  t115 = (v5956 ^ v5934)
  t116 = (v5975 * v5925)
  t117 = (v5982 ^ v5702)
  t118 = (v5993 - v5470)
  t119 = (v5995 - v5559)
  t120 = (v6011 - v5826)
  t121 = (v6027 + v6019)
  t122 = (v5795 + v4283)
  t123 = (v6037 + v5826)
  t124 = (v6053 + v6045)
  t125 = (v6029 * v5968)
  t126 = (v6055 + v6063)
  t127 = (v6122 * v5375)
  t128 = (v5375 | v6106)
  t129 = (v6141 - v6143)
  t130 = (v6145 * v6134)
  t131 = (v6153 + v6143)
  t132 = -(v6157)
  t133 = (v6179 - v6157)
  t134 = (v6181 - v6175)
  t135 = (v6197 - v6157)
  t136 = (v6199 - v6175)
  t137 = (v6175 + v6157)
  t138 = (v6239 - v6257)
  t139 = (v6247 + v6257)
  t140 = (v6261 * v6067)
  t141 = (v6269 + v6279)
  t142 = concat(extract<63:8>(v6283), 0x0)
  t143 = concat(extract<63:8>(v6077), 0xba)
  t144 = concat(extract<63:8>(v6283), 0xba)
  t145 = zext<?>(v6333)
  t146 = (v6375 * v6342)
  t147 = (v6134 * v4455)
  t148 = (v6405 + v6409)
  t149 = (v6411 - v6405)
  t150 = (v6112 - v6130)
  t151 = (v6437 + v6429)
  t152 = (v6460 | v6277)
  t153 = (v6421 * v6467)
  t154 = (v6474 + v6419)
  t155 = (v6516 * v6501)
  t156 = (v5986 - v6546)
  t157 = (v6556 + v6548)
  t158 = (v6558 * v6277)
  t159 = (v6576 + v6584)
  t160 = (v6429 - v6449)
  t161 = (v6621 + v6613)
  t162 = (v6643 + v6635)
  t163 = (v6635 - v6653)
  t164 = (v6665 + v6657)
  t165 = (v6667 * v6277)
  t166 = (v6687 + v6130)
  t167 = (v6695 + v6449)
  t168 = (v6711 + v6653)
  t169 = (v6719 + v6675)
  t170 = (v6735 + v6727)
  t171 = (v6737 + v6069)
  t172 = (v6893 * v6891)
  t173 = (v6899 >> 0x20)
  t174 = (v6908 >> 0x3c)
  t175 = (v6901 >> (zext<64>(extract<7:0>(v6910)) & 0x3f))
  t176 = (v6917 ^ v6895)
  t177 = (v6924 * v6891)
  t178 = (v6931 ^ v6835)
  t179 = concat(extract<63:8>(v6829), 0x0)
  t180 = (v6946 * v6935)
  t181 = (v6952 ^ v6835)
  t182 = (v6954 ^ v6948)
  t183 = (v6968 * v6935)
  t184 = (v6974 - v6970)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = extract<63:56>(v3251)
  t270 = extract<55:48>(v3251)
  t271 = extract<47:40>(v3251)
  t272 = extract<39:32>(v3251)
  t273 = extract<31:24>(v3251)
  t274 = extract<23:16>(v3251)
  t275 = extract<15:8>(v3251)
  t276 = extract<63:56>(v3361)
  t277 = extract<55:48>(v3361)
  t278 = extract<47:40>(v3361)
  t279 = extract<39:32>(v3361)
  t280 = extract<31:24>(v3361)
  t281 = extract<23:16>(v3361)
  t282 = extract<15:8>(v3361)
  t283 = extract<63:56>(v3426)
  t284 = extract<55:48>(v3426)
  t285 = extract<47:40>(v3426)
  t286 = extract<39:32>(v3426)
  t287 = extract<31:24>(v3426)
  t288 = extract<23:16>(v3426)
  t289 = extract<15:8>(v3426)
  t290 = extract<63:56>(v4296)
  t291 = extract<55:48>(v4296)
  t292 = extract<47:40>(v4296)
  t293 = extract<39:32>(v4296)
  t294 = extract<31:24>(v4296)
  t295 = extract<23:16>(v4296)
  t296 = extract<15:8>(v4296)
  t297 = extract<63:56>(v4311)
  t298 = extract<55:48>(v4311)
  t299 = extract<47:40>(v4311)
  t300 = extract<39:32>(v4311)
  t301 = extract<31:24>(v4311)
  t302 = extract<23:16>(v4311)
  t303 = extract<15:8>(v4311)
  t304 = extract<63:56>(v4339)
  t305 = extract<55:48>(v4339)
  t306 = extract<47:40>(v4339)
  t307 = extract<39:32>(v4339)
  t308 = extract<31:24>(v4339)
  t309 = extract<23:16>(v4339)
  t310 = extract<15:8>(v4339)
  t311 = extract<63:56>(v4352)
  t312 = extract<55:48>(v4352)
  t313 = extract<47:40>(v4352)
  t314 = extract<39:32>(v4352)
  t315 = extract<31:24>(v4352)
  t316 = extract<23:16>(v4352)
  t317 = extract<15:8>(v4352)
  t318 = extract<63:56>(v4365)
  t319 = extract<55:48>(v4365)
  t320 = extract<47:40>(v4365)
  t321 = extract<39:32>(v4365)
  t322 = extract<31:24>(v4365)
  t323 = extract<23:16>(v4365)
  t324 = extract<15:8>(v4365)
  t325 = extract<63:56>(v4324)
  t326 = extract<55:48>(v4324)
  t327 = extract<47:40>(v4324)
  t328 = extract<39:32>(v4324)
  t329 = extract<31:24>(v4324)
  t330 = extract<23:16>(v4324)
  t331 = extract<15:8>(v4324)
  t332 = (extract<31:0>(v5334) & 0x1)
  t333 = (v5897 - v5904)
  t334 = (((v5835 == 1) ? 0x1 : 0x0) & 0x1)
  t335 = zext<?>(v5963)
  t336 = (extract<31:0>(v5923) & v5964)
  t337 = extract<63:56>(v6069)
  t338 = extract<55:48>(v6069)
  t339 = extract<47:40>(v6069)
  t340 = extract<39:32>(v6069)
  t341 = extract<31:24>(v6069)
  t342 = extract<23:16>(v6069)
  t343 = extract<15:8>(v6069)
  t344 = extract<63:56>(v6077)
  t345 = extract<55:48>(v6077)
  t346 = extract<47:40>(v6077)
  t347 = extract<39:32>(v6077)
  t348 = extract<31:24>(v6077)
  t349 = extract<23:16>(v6077)
  t350 = extract<15:8>(v6077)
  t351 = extract<63:56>(v6283)
  t352 = extract<55:48>(v6283)
  t353 = extract<47:40>(v6283)
  t354 = extract<39:32>(v6283)
  t355 = extract<31:24>(v6283)
  t356 = extract<23:16>(v6283)
  t357 = extract<15:8>(v6283)
  t358 = extract<31:0>(v6326)
  t359 = extract<63:56>(v6386)
  t360 = extract<55:48>(v6386)
  t361 = extract<47:40>(v6386)
  t362 = extract<39:32>(v6386)
  t363 = extract<31:24>(v6386)
  t364 = extract<23:16>(v6386)
  t365 = extract<15:8>(v6386)
  t366 = extract<63:56>(v6478)
  t367 = extract<55:48>(v6478)
  t368 = extract<47:40>(v6478)
  t369 = extract<39:32>(v6478)
  t370 = extract<31:24>(v6478)
  t371 = extract<23:16>(v6478)
  t372 = extract<15:8>(v6478)
  t373 = extract<63:56>(v6527)
  t374 = extract<55:48>(v6527)
  t375 = extract<47:40>(v6527)
  t376 = extract<39:32>(v6527)
  t377 = extract<31:24>(v6527)
  t378 = extract<23:16>(v6527)
  t379 = extract<15:8>(v6527)
  t380 = extract<63:56>(v6588)
  t381 = extract<55:48>(v6588)
  t382 = extract<47:40>(v6588)
  t383 = extract<39:32>(v6588)
  t384 = extract<31:24>(v6588)
  t385 = extract<23:16>(v6588)
  t386 = extract<15:8>(v6588)
  t387 = extract<63:56>(v6799)
  t388 = extract<55:48>(v6799)
  t389 = extract<47:40>(v6799)
  t390 = extract<39:32>(v6799)
  t391 = extract<31:24>(v6799)
  t392 = extract<23:16>(v6799)
  t393 = extract<15:8>(v6799)
  t394 = extract<63:56>(v6829)
  t395 = extract<55:48>(v6829)
  t396 = extract<47:40>(v6829)
  t397 = extract<39:32>(v6829)
  t398 = extract<31:24>(v6829)
  t399 = extract<23:16>(v6829)
  t400 = extract<15:8>(v6829)
  t401 = extract<7:0>(v6970)
  t402 = (0x2 * extract<7:0>(v6970))
  t403 = (0x3 * extract<7:0>(v6970))
  t404 = (0x4 * extract<7:0>(v6970))
  t405 = (0x5 * extract<7:0>(v6970))
  t406 = (0x6 * extract<7:0>(v6970))
  t407 = (0x7 * extract<7:0>(v6970))
  t408 = (0x8 * extract<7:0>(v6970))
  t409 = (0x9 * extract<7:0>(v6970))
  t410 = (0xa * extract<7:0>(v6970))
  t411 = (0xb * extract<7:0>(v6970))
  t412 = (0xc * extract<7:0>(v6970))
  t413 = (0xd * extract<7:0>(v6970))
  t414 = (0xe * extract<7:0>(v6970))
  t415 = (0xf * extract<7:0>(v6970))
  t416 = (0x10 * extract<7:0>(v6970))
  t417 = (0x11 * extract<7:0>(v6970))
  t418 = (0x12 * extract<7:0>(v6970))
  t419 = (0x13 * extract<7:0>(v6970))
  t420 = (0x14 * extract<7:0>(v6970))
  t421 = (0x15 * extract<7:0>(v6970))
  t422 = (0x16 * extract<7:0>(v6970))
  t423 = (0x17 * extract<7:0>(v6970))
  t424 = (0x18 * extract<7:0>(v6970))
  t425 = (0x19 * extract<7:0>(v6970))
  t426 = (0x1a * extract<7:0>(v6970))
  t427 = (0x1b * extract<7:0>(v6970))
  t428 = (0x1c * extract<7:0>(v6970))
  t429 = (0x1d * extract<7:0>(v6970))
  t430 = (0x1e * extract<7:0>(v6970))
  t431 = (0x1f * extract<7:0>(v6970))
  t432 = (0x20 * extract<7:0>(v6970))
  t433 = (0x21 * extract<7:0>(v6970))
  t434 = (0x22 * extract<7:0>(v6970))
  t435 = (0x23 * extract<7:0>(v6970))
  t436 = (0x24 * extract<7:0>(v6970))
  t437 = (0x25 * extract<7:0>(v6970))
  t438 = (0x26 * extract<7:0>(v6970))
  t439 = (0x27 * extract<7:0>(v6970))
  t440 = (0x28 * extract<7:0>(v6970))
  t441 = (0x29 * extract<7:0>(v6970))
  t442 = (0x2a * extract<7:0>(v6970))
  t443 = (0x2b * extract<7:0>(v6970))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d26247: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d2d8d0: mov rbp, rsp
    rbp = v2770;

    // 0x140d2d8da: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140d2d8e2: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140d2d8ea: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140d2d906: sub rdx, rax
    rdx = t1;

    // 0x140d2d91d: mov r9, r14
    r9 = v2792;

    // 0x140d2d920: xor r9, rdi
    r9 = v2819;

    // 0x140d2d927: mov rcx, r9
    rcx = v2830;

    // 0x140d2d92e: mov r10, r9
    r10 = v2830;

    // 0x140d2d942: mov r8, r10
    r8 = v2874;

    // 0x140d2d94f: mov r9, r14
    r9 = v2792;

    // 0x140d2d952: xor r9, rdi
    r9 = v2880;

    // 0x140d2d959: mov rcx, r9
    rcx = v2891;

    // 0x140d2d960: mov r10, r9
    r10 = v2891;

    // 0x140d2d98b: mov r10, r14
    r10 = v2792;

    // 0x140d2d98e: xor r10, rdi
    r10 = v2947;

    // 0x140d2d995: mov rcx, r10
    rcx = v2958;

    // 0x140d2d99c: mov r11, r10
    r11 = v2958;

    // 0x140d2d9d4: mov r10, r14
    r10 = v2792;

    // 0x140d2d9d7: xor r10, r9
    r10 = v3041;

    // 0x140d2d9de: mov rcx, r10
    rcx = v3052;

    // 0x140d2d9e5: mov r11, r10
    r11 = v3052;

    // 0x140d2d9ef: lea rcx, [rsi + rdx]
    rcx = t2;

    // 0x140d2da61: mov r11, rbx
    r11 = v2796;

    // 0x140d2da77: sub rsi, rax
    rsi = t3;

    // 0x140d2da7a: sub rsi, rcx
    rsi = v3213;

    // 0x140d2da80: imul rsi, rdi
    rsi = v3221;

    // 0x140d2da84: add r15, rax
    r15 = t4;

    // 0x140d2da87: add r15, rcx
    r15 = v3235;

    // 0x140d2da8a: add r15, rsi
    r15 = t5;

    // 0x140d2da9e: sub rdx, rcx
    rdx = t6;

    // 0x140d2daab: add rsi, rdx
    rsi = t7;

    // 0x140d2daae: sub rax, r13
    rax = t8;

    // 0x140d2dab1: add rcx, rax
    rcx = t9;

    // 0x140d2dabe: add rdx, rcx
    rdx = t10;

    // 0x140d2dac9: add rdx, rsi
    rdx = v3315;

    // 0x140d2dad0: imul rdx, r8
    rdx = v3338;

    // 0x140d2dad4: add r13, rdx
    r13 = t11;

    // 0x140d2dae8: add rcx, rax
    rcx = t12;

    // 0x140d2daeb: sub rcx, rdx
    rcx = t13;

    // 0x140d2daf8: add rax, rcx
    rax = t14;

    // 0x140d2daff: imul rax, r10
    rax = v3407;

    // 0x140d2db26: mov rbx, rdx
    rbx = v3467;

    // 0x140d2db5b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d2db81: imul r15, rbx
    r15 = v3501;

    // 0x140d2db9c: add rcx, rdi
    rcx = v3589;

    // 0x140d2db9f: imul rcx, r8
    rcx = v3601;

    // 0x140d2dbc9: imul rsi, r10
    rsi = v3640;

    // 0x140d2dbd0: mov rsi, r14
    rsi = v2792;

    // 0x140d2dbe1: mov rax, rsi
    rax = v3678;

    // 0x140d2dbe7: mov rcx, rax
    rcx = v3689;

    // 0x140d2dc0f: add rax, rcx
    rax = v3694;

    // 0x140d2dc1e: mov rdi, rax
    rdi = v3732;

    // 0x140d2dc24: add rdi, rdi
    rdi = v3752;

    // 0x140d2dc27: add rcx, rax
    rcx = v3748;

    // 0x140d2dc2a: mov rsi, rcx
    rsi = v3767;

    // 0x140d2dc2d: sub rcx, rdi
    rcx = v3767;

    // 0x140d2dc36: mov r9, rax
    r9 = v3732;

    // 0x140d2dc4a: mov rdi, rax
    rdi = v3732;

    // 0x140d2dc8a: mov r8, r14
    r8 = v2792;

    // 0x140d2dc8d: mov rcx, r14
    rcx = v2792;

    // 0x140d2dc93: mov r13, r14
    r13 = v2792;

    // 0x140d2dca8: mov rax, rdi
    rax = v3975;

    // 0x140d2dcba: mov r14, rdx
    r14 = v3988;

    // 0x140d2dcc8: add r14, r10
    r14 = v4012;

    // 0x140d2dccb: mov r11, r14
    r11 = v4016;

    // 0x140d2dcce: add r14, rax
    r14 = v3981;

    // 0x140d2dceb: mov rbx, r14
    rbx = v4026;

    // 0x140d2dcf1: add rbx, rbx
    rbx = v4054;

    // 0x140d2dcf4: add r14, r9
    r14 = v4050;

    // 0x140d2dcf7: mov rsi, r14
    rsi = v4069;

    // 0x140d2dcfa: sub r14, rbx
    r14 = v4069;

    // 0x140d2dd12: mov r12, r14
    r12 = v4096;

    // 0x140d2dd43: mov rcx, rax
    rcx = v4043;

    // 0x140d2dd70: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x140d2dd74: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x140d2dd7b: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x140d2dd8a: mov rdi, qword ptr [rsi + 0x50]
    rdi = v2054;

    // 0x140d2dd95: mov r10, qword ptr [rsi + 0x88]
    r10 = v2058;

    // 0x140d2dd9c: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x140d2ddaa: mov r8, qword ptr [rsi + 0xf8]
    r8 = v2053;

    // 0x140d2ddb8: mov r8, qword ptr [rsi + 0x158]
    r8 = v2059;

    // 0x140d2ddc3: mov r8, qword ptr [rsi + 0x170]
    r8 = v2049;

    // 0x140d2dddb: mov r8, qword ptr [rbp - 0x18]
    r8 = v3251;

    // 0x140d2ddea: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3361;

    // 0x140d2ddee: mov r8, qword ptr [rbp - 0x30]
    r8 = v3426;

    // 0x140d2de08: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3917;

    // 0x140d2de0c: mov rax, r12
    rax = v4118;

    // 0x140d2de19: mov r13, qword ptr [rbp - 0x20]
    r13 = v3467;

    // 0x140d2de1d: imul rax, r13
    rax = v4455;

    // 0x140d2de2b: mov r14, qword ptr [rbp - 0x70]
    r14 = v3188;

    // 0x140d2de32: mov rdx, rdi
    rdx = v4326;

    // 0x140d2de38: mov rdi, rsi
    rdi = v4443;

    // 0x140d2de64: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4521;

    // 0x140d2de7c: mov r12, qword ptr [rbp - 0x78]
    r12 = v3157;

    // 0x140d2de80: imul rdx, r12
    rdx = v4584;

    // 0x140d2de9f: mov rsi, r9
    rsi = v4309;

    // 0x140d2dea9: mov rcx, rsi
    rcx = v4630;

    // 0x140d2deb0: mov rdx, rsi
    rdx = v4630;

    // 0x140d2debd: mov rdi, r9
    rdi = v4309;

    // 0x140d2ded1: mov rcx, rdi
    rcx = v4677;

    // 0x140d2ded8: mov rsi, rdi
    rsi = v4677;

    // 0x140d2def0: mov rdi, r9
    rdi = v4309;

    // 0x140d2def3: mov r11, r9
    r11 = v4309;

    // 0x140d2df07: mov rcx, rdi
    rcx = v4741;

    // 0x140d2df0e: mov r9, rdi
    r9 = v4741;

    // 0x140d2df3c: mov rsi, r11
    rsi = v4730;

    // 0x140d2df57: mov rcx, rsi
    rcx = v4829;

    // 0x140d2df5e: mov r9, rsi
    r9 = v4829;

    // 0x140d2df88: mov rdi, r11
    rdi = v4730;

    // 0x140d2df9c: mov rcx, rdi
    rcx = v4912;

    // 0x140d2dfa3: mov r9, rdi
    r9 = v4912;

    // 0x140d2dfce: mov r11, rcx
    r11 = v4973;

    // 0x140d2dfdf: mov rax, r10
    rax = v4324;

    // 0x140d2dfe2: mov rdx, r10
    rdx = v4324;

    // 0x140d2dfe5: xor rdx, rdi
    rdx = t15;

    // 0x140d2dfe8: imul rdx, rdi
    rdx = t16;

    // 0x140d2dfec: mov rcx, rdx
    rcx = v5006;

    // 0x140d2dfef: shr rcx, 0x3c
    rcx = t17;

    // 0x140d2dff3: mov rsi, rdx
    rsi = v5006;

    // 0x140d2dff6: shr rsi, 0x20
    rsi = t18;

    // 0x140d2dffa: shr rsi, cl
    rsi = t19;

    // 0x140d2dffd: xor rsi, rdx
    rsi = t20;

    // 0x140d2e00a: mov r9, r10
    r9 = v4324;

    // 0x140d2e00d: xor r9, r8
    r9 = t21;

    // 0x140d2e010: imul r9, r8
    r9 = t22;

    // 0x140d2e014: mov rcx, r9
    rcx = v5053;

    // 0x140d2e017: shr rcx, 0x3c
    rcx = t23;

    // 0x140d2e01b: mov rdx, r9
    rdx = v5053;

    // 0x140d2e01e: shr rdx, 0x20
    rdx = t24;

    // 0x140d2e022: shr rdx, cl
    rdx = t25;

    // 0x140d2e025: imul rsi, rdi
    rsi = t26;

    // 0x140d2e029: xor rdx, r9
    rdx = t27;

    // 0x140d2e02c: imul rdx, r8
    rdx = t28;

    // 0x140d2e030: xor rsi, rdx
    rsi = t29;

    // 0x140d2e03d: mov r8, r10
    r8 = v4324;

    // 0x140d2e040: xor r8, rdi
    r8 = t30;

    // 0x140d2e043: imul r8, rdi
    r8 = t31;

    // 0x140d2e047: mov rcx, r8
    rcx = v5115;

    // 0x140d2e04a: shr rcx, 0x3c
    rcx = t32;

    // 0x140d2e04e: mov r9, r8
    r9 = v5115;

    // 0x140d2e051: shr r9, 0x20
    r9 = t33;

    // 0x140d2e055: shr r9, cl
    r9 = t34;

    // 0x140d2e062: xor rcx, rsi
    rcx = t35;

    // 0x140d2e065: xor r9, r8
    r9 = t36;

    // 0x140d2e068: imul r9, rdi
    r9 = t37;

    // 0x140d2e06c: xor r9, rdx
    r9 = t38;

    // 0x140d2e079: xor rdi, r9
    rdi = t39;

    // 0x140d2e07c: or rdi, rcx
    rdi = t40;

    // 0x140d2e089: mov r8, r10
    r8 = v4324;

    // 0x140d2e093: xor r8, rsi
    r8 = t41;

    // 0x140d2e096: imul r8, rsi
    r8 = t42;

    // 0x140d2e09a: mov rcx, r8
    rcx = v5209;

    // 0x140d2e09d: shr rcx, 0x3c
    rcx = t43;

    // 0x140d2e0a1: mov r9, r8
    r9 = v5209;

    // 0x140d2e0a4: shr r9, 0x20
    r9 = t44;

    // 0x140d2e0a8: shr r9, cl
    r9 = t45;

    // 0x140d2e0ab: xor r9, r8
    r9 = t46;

    // 0x140d2e0ae: imul r9, rsi
    r9 = t47;

    // 0x140d2e0b2: xor r9, rdx
    r9 = t48;

    // 0x140d2e0bf: xor rcx, r9
    rcx = t49;

    // 0x140d2e0c6: mov r11, r14
    r11 = v4482;

    // 0x140d2e0d7: mov r10, r13
    r10 = v4474;

    // 0x140d2e0eb: sub rsi, rbx
    rsi = v5306;

    // 0x140d2e0ee: imul rsi, r8
    rsi = v5308;

    // 0x140d2e0f5: or rcx, rdi
    rcx = t50;

    // 0x140d2e0f8: sete r15b
    r15 = t51;

    // 0x140d2e106: xor rax, rdi
    rax = t52;

    // 0x140d2e109: imul rax, rdi
    rax = t53;

    // 0x140d2e10d: mov rcx, rax
    rcx = v5345;

    // 0x140d2e110: shr rcx, 0x3c
    rcx = t54;

    // 0x140d2e114: mov r9, rax
    r9 = v5345;

    // 0x140d2e117: shr r9, 0x20
    r9 = t55;

    // 0x140d2e11b: shr r9, cl
    r9 = t56;

    // 0x140d2e11e: and r15d, r10d
    r15 = t57;

    // 0x140d2e121: xor r9, rax
    r9 = t58;

    // 0x140d2e124: imul r9, rdi
    r9 = t59;

    // 0x140d2e128: xor r9, rdx
    r9 = t60;

    // 0x140d2e12b: add rsi, rbx
    rsi = v5316;

    // 0x140d2e12e: sub r9, rsi
    r9 = t61;

    // 0x140d2e13b: add rdi, r9
    rdi = t62;

    // 0x140d2e148: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2792;

    // 0x140d2e14c: xor rdx, rax
    rdx = v5426;

    // 0x140d2e153: mov rcx, rdx
    rcx = v5437;

    // 0x140d2e15a: mov r8, rdx
    r8 = v5437;

    // 0x140d2e164: imul rdi, r15
    rdi = t63;

    // 0x140d2e168: add rdi, rsi
    rdi = t64;

    // 0x140d2e17a: mov r13, qword ptr [rbp - 0x48]
    r13 = v3115;

    // 0x140d2e17e: mov rax, qword ptr [rbp - 0x10]
    rax = v3176;

    // 0x140d2e196: sub r9, rdi
    r9 = t65;

    // 0x140d2e1a0: imul r9, rax
    r9 = v5538;

    // 0x140d2e1a4: mov rax, r8
    rax = v5489;

    // 0x140d2e1a7: sub rax, rdi
    rax = t66;

    // 0x140d2e1aa: sub rax, r9
    rax = t67;

    // 0x140d2e1b7: add r10, rax
    r10 = t68;

    // 0x140d2e1bd: mov r14, r12
    r14 = v4592;

    // 0x140d2e1cd: mov r12, qword ptr [rbp - 0x28]
    r12 = v4352;

    // 0x140d2e1d1: mov rax, r12
    rax = v5604;

    // 0x140d2e1d4: xor rax, rsi
    rax = t69;

    // 0x140d2e1d7: imul rax, rsi
    rax = t70;

    // 0x140d2e1db: mov rcx, rax
    rcx = v5615;

    // 0x140d2e1de: shr rcx, 0x3c
    rcx = t71;

    // 0x140d2e1e2: mov rdx, rax
    rdx = v5615;

    // 0x140d2e1e5: shr rdx, 0x20
    rdx = t72;

    // 0x140d2e1e9: shr rdx, cl
    rdx = t73;

    // 0x140d2e1ec: xor rdx, rax
    rdx = t74;

    // 0x140d2e1f9: mov rbx, r12
    rbx = v5604;

    // 0x140d2e1fc: xor rbx, r11
    rbx = t75;

    // 0x140d2e1ff: imul rbx, r11
    rbx = t76;

    // 0x140d2e203: mov rcx, rbx
    rcx = v5662;

    // 0x140d2e206: shr rcx, 0x3c
    rcx = t77;

    // 0x140d2e20a: mov rax, rbx
    rax = v5662;

    // 0x140d2e20d: shr rax, 0x20
    rax = t78;

    // 0x140d2e211: shr rax, cl
    rax = t79;

    // 0x140d2e214: imul rdx, rsi
    rdx = t80;

    // 0x140d2e218: xor rax, rbx
    rax = t81;

    // 0x140d2e21b: imul rax, r11
    rax = t82;

    // 0x140d2e21f: xor rdx, rax
    rdx = t83;

    // 0x140d2e22c: mov r11, r12
    r11 = v5604;

    // 0x140d2e22f: xor r11, rsi
    r11 = t84;

    // 0x140d2e232: imul r11, rsi
    r11 = t85;

    // 0x140d2e236: mov rcx, r11
    rcx = v5724;

    // 0x140d2e239: shr rcx, 0x3c
    rcx = t86;

    // 0x140d2e23d: mov rbx, r11
    rbx = v5724;

    // 0x140d2e240: shr rbx, 0x20
    rbx = t87;

    // 0x140d2e244: shr rbx, cl
    rbx = t88;

    // 0x140d2e251: xor rcx, rdx
    rcx = t89;

    // 0x140d2e254: xor rbx, r11
    rbx = t90;

    // 0x140d2e257: imul rbx, rsi
    rbx = t91;

    // 0x140d2e25b: xor rbx, rax
    rbx = t92;

    // 0x140d2e268: xor r11, rbx
    r11 = t93;

    // 0x140d2e26f: lea rdx, [r9 + r10]
    rdx = v5559;

    // 0x140d2e273: add rdx, rdi
    rdx = t94;

    // 0x140d2e280: sub rsi, rdx
    rsi = t95;

    // 0x140d2e28b: imul rsi, r8
    rsi = v5805;

    // 0x140d2e28f: or r11, rcx
    r11 = t96;

    // 0x140d2e292: sete bl
    rbx = t97;

    // 0x140d2e29f: mov r13, r12
    r13 = v5604;

    // 0x140d2e2a2: xor r13, r8
    r13 = t98;

    // 0x140d2e2a5: imul r13, r8
    r13 = t99;

    // 0x140d2e2a9: mov rcx, r13
    rcx = v5850;

    // 0x140d2e2ac: shr rcx, 0x3c
    rcx = t100;

    // 0x140d2e2b0: mov r11, r13
    r11 = v5850;

    // 0x140d2e2b3: shr r11, 0x20
    r11 = t101;

    // 0x140d2e2b7: shr r11, cl
    r11 = t102;

    // 0x140d2e2ba: and bl, r14b
    rbx = t103;

    // 0x140d2e2bd: xor r11, r13
    r11 = t104;

    // 0x140d2e2c0: imul r11, r8
    r11 = t105;

    // 0x140d2e2c4: xor r11, rax
    r11 = t106;

    // 0x140d2e2d7: sete r8b
    r8 = t107;

    // 0x140d2e2db: mov r13, r8
    r13 = v5921;

    // 0x140d2e2e8: xor r12, r11
    r12 = t108;

    // 0x140d2e2eb: imul r12, r11
    r12 = t109;

    // 0x140d2e2ef: mov rcx, r12
    rcx = v5934;

    // 0x140d2e2f2: shr rcx, 0x3c
    rcx = t110;

    // 0x140d2e2f6: mov r8, r12
    r8 = v5934;

    // 0x140d2e2f9: shr r8, 0x20
    r8 = t111;

    // 0x140d2e2fd: shr r8, cl
    r8 = t112;

    // 0x140d2e300: movzx ecx, bl
    rcx = t113;

    // 0x140d2e303: and r13d, ecx
    r13 = t114;

    // 0x140d2e306: xor r8, r12
    r8 = t115;

    // 0x140d2e309: imul r8, r11
    r8 = t116;

    // 0x140d2e30d: xor r8, rax
    r8 = t117;

    // 0x140d2e310: mov rax, r8
    rax = v5986;

    // 0x140d2e313: sub rax, rdi
    rax = t118;

    // 0x140d2e316: sub rax, r9
    rax = t119;

    // 0x140d2e319: sub rax, r10
    rax = v6003;

    // 0x140d2e31c: sub rax, rsi
    rax = t120;

    // 0x140d2e329: add rdi, rax
    rdi = t121;

    // 0x140d2e32c: add rdx, qword ptr [rbp - 0x60]
    rdx = t122;

    // 0x140d2e330: add rdx, rsi
    rdx = t123;

    // 0x140d2e33d: add rax, rdx
    rax = t124;

    // 0x140d2e340: imul rdi, r13
    rdi = t125;

    // 0x140d2e344: mov r12, r13
    r12 = v5968;

    // 0x140d2e347: add rax, rdi
    rax = t126;

    // 0x140d2e34a: mov rbx, rax
    rbx = v6069;

    // 0x140d2e36a: add r13, rdx
    r13 = v6096;

    // 0x140d2e36d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5288;

    // 0x140d2e371: imul r13, rcx
    r13 = v6098;

    // 0x140d2e385: imul rsi, r15
    rsi = t127;

    // 0x140d2e389: or r15, rcx
    r15 = t128;

    // 0x140d2e392: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4311;

    // 0x140d2e399: sub rdi, rcx
    rdi = t129;

    // 0x140d2e39c: imul rdi, r15
    rdi = t130;

    // 0x140d2e3a0: add rdi, rcx
    rdi = t131;

    // 0x140d2e3a3: mov r10, qword ptr [rbp - 0x98]
    r10 = v4382;

    // 0x140d2e3aa: sub r10, rdi
    r10 = t132;

    // 0x140d2e3ad: imul r10, qword ptr [rbp - 0x10]
    r10 = v6167;

    // 0x140d2e3b2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4296;

    // 0x140d2e3b9: sub r9, rdi
    r9 = t133;

    // 0x140d2e3bc: sub r9, r10
    r9 = t134;

    // 0x140d2e3bf: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4339;

    // 0x140d2e3c6: sub r11, rdi
    r11 = t135;

    // 0x140d2e3c9: sub r11, r10
    r11 = t136;

    // 0x140d2e3cc: add r10, rdi
    r10 = t137;

    // 0x140d2e3cf: mov rdi, r9
    rdi = v6189;

    // 0x140d2e3d2: mov rax, qword ptr [rbp - 0x48]
    rax = v5511;

    // 0x140d2e3da: sub r11, rdi
    r11 = v6207;

    // 0x140d2e3dd: sub r9, rdi
    r9 = v6189;

    // 0x140d2e3e0: add r10, rdi
    r10 = v6215;

    // 0x140d2e3e3: mov r14, qword ptr [rbp - 0x20]
    r14 = v5813;

    // 0x140d2e3e7: imul r11, r14
    r11 = v6231;

    // 0x140d2e3eb: sub r9, r11
    r9 = t138;

    // 0x140d2e3ee: add r10, r11
    r10 = t139;

    // 0x140d2e3f1: mov rcx, r12
    rcx = v6067;

    // 0x140d2e3f4: imul r9, r12
    r9 = t140;

    // 0x140d2e3f8: add r10, r9
    r10 = t141;

    // 0x140d2e3fb: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x140d2e408: mov r10b, byte ptr [rbp - 3]
    r10 = t142;

    // 0x140d2e40c: mov bl, byte ptr [rbp - 1]
    rbx = t143;

    // 0x140d2e40f: or r10b, bl
    r10 = t144;

    // 0x140d2e412: or bl, byte ptr [rbp - 2]
    rbx = t143;

    // 0x140d2e415: mov r9d, ebx
    r9 = t145;

    // 0x140d2e418: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2792;

    // 0x140d2e41e: mov r11, qword ptr [rbp - 0x88]
    r11 = v4324;

    // 0x140d2e425: sub r11, rdi
    r11 = v6340;

    // 0x140d2e43a: or r10, rcx
    r10 = v6277;

    // 0x140d2e43d: imul r10, r11
    r10 = t146;

    // 0x140d2e441: add r10, rdi
    r10 = v6382;

    // 0x140d2e44c: imul r15, qword ptr [rbp - 0x30]
    r15 = t147;

    // 0x140d2e451: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3917;

    // 0x140d2e458: lea r10, [r15 + rdi]
    r10 = t148;

    // 0x140d2e45c: sub rbx, r15
    rbx = t149;

    // 0x140d2e45f: sub rdx, rsi
    rdx = t150;

    // 0x140d2e46c: add rdi, rdx
    rdi = t151;

    // 0x140d2e46f: mov r11, qword ptr [rbp - 0x10]
    r11 = v5546;

    // 0x140d2e473: imul rdi, r11
    rdi = v6439;

    // 0x140d2e477: or r11, r14
    r11 = v6447;

    // 0x140d2e47a: or r11, rax
    r11 = v6453;

    // 0x140d2e47d: or r11, rcx
    r11 = t152;

    // 0x140d2e480: imul rbx, r11
    rbx = t153;

    // 0x140d2e484: add rbx, r10
    rbx = t154;

    // 0x140d2e48f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4365;

    // 0x140d2e496: mov r11, qword ptr [rbp - 0x40]
    r11 = v4399;

    // 0x140d2e49a: sub r10, r11
    r10 = v6497;

    // 0x140d2e4a1: or r9d, ecx
    r9 = t114;

    // 0x140d2e4a4: imul r9, r10
    r9 = t155;

    // 0x140d2e4a8: add r9, r11
    r9 = v6523;

    // 0x140d2e4b3: mov r10, qword ptr [rbp - 0x38]
    r10 = v5489;

    // 0x140d2e4b7: sub r8, r10
    r8 = t156;

    // 0x140d2e4c4: add r9, r8
    r9 = t157;

    // 0x140d2e4d8: imul r9, rcx
    r9 = t158;

    // 0x140d2e4dc: add r8, r9
    r8 = t159;

    // 0x140d2e4f6: sub rdx, rdi
    rdx = t160;

    // 0x140d2e503: add r9, rdx
    r9 = t161;

    // 0x140d2e50a: sub rdx, r9
    rdx = v6613;

    // 0x140d2e517: add r10, rdx
    r10 = t162;

    // 0x140d2e51a: imul r10, r14
    r10 = v6645;

    // 0x140d2e51e: sub rdx, r10
    rdx = t163;

    // 0x140d2e52b: add r11, rdx
    r11 = t164;

    // 0x140d2e52e: imul r11, rcx
    r11 = t165;

    // 0x140d2e532: add r8, qword ptr [rbp - 0xc0]
    r8 = v4326;

    // 0x140d2e53c: add r8, rsi
    r8 = t166;

    // 0x140d2e53f: add r8, rdi
    r8 = t167;

    // 0x140d2e542: add r8, r9
    r8 = v6703;

    // 0x140d2e545: add r8, r10
    r8 = t168;

    // 0x140d2e548: add r8, r11
    r8 = t169;

    // 0x140d2e555: add rax, r8
    rax = t170;

    // 0x140d2e558: add rax, qword ptr [rbp - 0x28]
    rax = t171;

    // 0x140d2e563: pop rbp
    rbp = v2057;

    // 0x14044cdd5: mov rsp, r12
    rsp = v6291;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6283;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6386;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6478;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6527;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ffb48: mov rax, rcx
    rax = v6779;

    // 0x1400ffb4b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400ffb55: mov r9, rdx
    r9 = v6835;

    // 0x1400ffb58: imul r9, r8
    r9 = t172;

    // 0x1400ffb5c: mov r10, r9
    r10 = v6895;

    // 0x1400ffb5f: shr r10, 0x20
    r10 = t173;

    // 0x1400ffb63: mov rcx, r9
    rcx = v6895;

    // 0x1400ffb66: shr rcx, 0x3c
    rcx = t174;

    // 0x1400ffb6a: shr r10, cl
    r10 = t175;

    // 0x1400ffb6d: xor r10, r9
    r10 = t176;

    // 0x1400ffb70: imul r10, r8
    r10 = t177;

    // 0x1400ffb74: xor r10, rdx
    r10 = t178;

    // 0x1400ffb77: mov bl, byte ptr [rax + 8]
    rbx = t179;

    // 0x1400ffb7a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400ffb8d: imul rax, r10
    rax = t180;

    // 0x1400ffb9b: xor rcx, rdx
    rcx = t181;

    // 0x1400ffb9e: xor rcx, rax
    rcx = t182;

    // 0x1400ffbab: imul rax, r10
    rax = t183;

    // 0x1400ffbb6: sub rdx, rax
    rdx = t184;

    // 0x1400ffbb9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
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
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x1403df34f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d26258: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d26269: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d2d8cf: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d2d9b0: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2878;

    // 0x140d2da07: cmp r11, r9
    *(bytes<0>*)<sym> = 0x5c560215a7d8e727;

    // 0x140d2da25: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x252a296425544b97;

    // 0x140d2da28: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140d2da39: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x252a296425544b98;

    // 0x140d2da4d: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x8eff516b925b4900;

    // 0x140d2da5e: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x8eff516b925b48ff;

    // 0x140d2da67: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d2da8d: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t269;
    *(uint8_t*)0x7fff001fee1e = t270;
    *(uint8_t*)0x7fff001fee1d = t271;
    *(uint8_t*)0x7fff001fee1c = t272;
    *(uint8_t*)0x7fff001fee1b = t273;
    *(uint8_t*)0x7fff001fee1a = t274;
    *(uint8_t*)0x7fff001fee19 = t275;
    *(uint64_t*)0x7fff001fee18 = v3251;

    // 0x140d2dac1: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3115;

    // 0x140d2dacc: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3176;

    // 0x140d2dad7: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t276;
    *(uint8_t*)0x7fff001fedf6 = t277;
    *(uint8_t*)0x7fff001fedf5 = t278;
    *(uint8_t*)0x7fff001fedf4 = t279;
    *(uint8_t*)0x7fff001fedf3 = t280;
    *(uint8_t*)0x7fff001fedf2 = t281;
    *(uint8_t*)0x7fff001fedf1 = t282;
    *(uint64_t*)0x7fff001fedf0 = v3361;

    // 0x140d2dafb: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3157;

    // 0x140d2db03: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t283;
    *(uint8_t*)0x7fff001fee06 = t284;
    *(uint8_t*)0x7fff001fee05 = t285;
    *(uint8_t*)0x7fff001fee04 = t286;
    *(uint8_t*)0x7fff001fee03 = t287;
    *(uint8_t*)0x7fff001fee02 = t288;
    *(uint8_t*)0x7fff001fee01 = t289;
    *(uint64_t*)0x7fff001fee00 = v3426;

    // 0x140d2db20: cmp r11, rax
    *(bytes<0>*)<sym> = 0x94eba2685125d922;

    // 0x140d2db29: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3467;

    // 0x140d2db57: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xc4;
    *(uint8_t*)0x7fff001fedc6 = 0x95;
    *(uint8_t*)0x7fff001fedc5 = 0x72;
    *(uint8_t*)0x7fff001fedc4 = 0x16;
    *(uint8_t*)0x7fff001fedc3 = 0xf4;
    *(uint8_t*)0x7fff001fedc2 = 0xb2;
    *(uint8_t*)0x7fff001fedc1 = 0x90;
    *(uint64_t*)0x7fff001fedc0 = v3188;

    // 0x140d2dc61: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d2dc69: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3826;

    // 0x140d2dc81: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xd8;
    *(uint8_t*)0x7fff001fede6 = 0x97;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0x9e;
    *(uint8_t*)0x7fff001fede3 = 0x7c;
    *(uint8_t*)0x7fff001fede2 = 0x11;
    *(uint8_t*)0x7fff001fede1 = 0x93;
    *(uint64_t*)0x7fff001fede0 = v3917;

    // 0x140d2dc96: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140d2dcb6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140d2dd0f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d2dd4c: cmp r10, r11
    *(bytes<0>*)<sym> = v4012;

    // 0x140d2dd53: cmp rax, r11
    *(bytes<0>*)<sym> = v4043;

    // 0x140d2dd6d: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d2dd77: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xa4;
    *(uint8_t*)0x7fff001fedd6 = 0x4e;
    *(uint8_t*)0x7fff001fedd5 = 0x91;
    *(uint8_t*)0x7fff001fedd4 = 0xe2;
    *(uint8_t*)0x7fff001fedd3 = 0xc3;
    *(uint8_t*)0x7fff001fedd2 = 0xfc;
    *(uint8_t*)0x7fff001fedd1 = 0xca;
    *(uint64_t*)0x7fff001fedd0 = v4283;

    // 0x140d2dd7f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t290;
    *(uint8_t*)0x7fff001fed86 = t291;
    *(uint8_t*)0x7fff001fed85 = t292;
    *(uint8_t*)0x7fff001fed84 = t293;
    *(uint8_t*)0x7fff001fed83 = t294;
    *(uint8_t*)0x7fff001fed82 = t295;
    *(uint8_t*)0x7fff001fed81 = t296;
    *(uint64_t*)0x7fff001fed80 = v4296;

    // 0x140d2dd8e: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v4311;

    // 0x140d2dda3: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v4326;

    // 0x140d2ddb1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t304;
    *(uint8_t*)0x7fff001fed8e = t305;
    *(uint8_t*)0x7fff001fed8d = t306;
    *(uint8_t*)0x7fff001fed8c = t307;
    *(uint8_t*)0x7fff001fed8b = t308;
    *(uint8_t*)0x7fff001fed8a = t309;
    *(uint8_t*)0x7fff001fed89 = t310;
    *(uint64_t*)0x7fff001fed88 = v4339;

    // 0x140d2ddbf: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t311;
    *(uint8_t*)0x7fff001fee0e = t312;
    *(uint8_t*)0x7fff001fee0d = t313;
    *(uint8_t*)0x7fff001fee0c = t314;
    *(uint8_t*)0x7fff001fee0b = t315;
    *(uint8_t*)0x7fff001fee0a = t316;
    *(uint8_t*)0x7fff001fee09 = t317;
    *(uint64_t*)0x7fff001fee08 = v4352;

    // 0x140d2ddca: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v4365;

    // 0x140d2dde3: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4382;

    // 0x140d2ddf6: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4399;

    // 0x140d2de15: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xd6;
    *(uint8_t*)0x7fff001fee06 = 0xe9;
    *(uint8_t*)0x7fff001fee05 = 0x5;
    *(uint8_t*)0x7fff001fee04 = 0xfc;
    *(uint8_t*)0x7fff001fee03 = 0xc2;
    *(uint8_t*)0x7fff001fee02 = 0x9e;
    *(uint8_t*)0x7fff001fee01 = 0x39;
    *(uint64_t*)0x7fff001fee00 = v4455;

    // 0x140d2de91: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xf;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v4598;

    // 0x140d2df3f: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4730;

    // 0x140d2dfc1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89dcd6d571678642;

    // 0x140d2dfd1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4973;

    // 0x140d2e08c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t325;
    *(uint8_t*)0x7fff001fedae = t326;
    *(uint8_t*)0x7fff001fedad = t327;
    *(uint8_t*)0x7fff001fedac = t328;
    *(uint8_t*)0x7fff001fedab = t329;
    *(uint8_t*)0x7fff001fedaa = t330;
    *(uint8_t*)0x7fff001feda9 = t331;
    *(uint64_t*)0x7fff001feda8 = v4324;

    // 0x140d2e0d0: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xba;

    // 0x140d2e0dd: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5288;

    // 0x140d2e11e: and r15d, r10d
    *(bytes<0>*)<sym> = t332;

    // 0x140d2e176: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x3b;
    *(uint8_t*)0x7fff001fedfe = 0x9b;
    *(uint8_t*)0x7fff001fedfd = 0x74;
    *(uint8_t*)0x7fff001fedfc = 0x69;
    *(uint8_t*)0x7fff001fedfb = 0x61;
    *(uint8_t*)0x7fff001fedfa = 0xad;
    *(uint8_t*)0x7fff001fedf9 = 0xec;
    *(uint64_t*)0x7fff001fedf8 = v5489;

    // 0x140d2e185: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5511;

    // 0x140d2e19c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5546;

    // 0x140d2e287: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5813;

    // 0x140d2e2d4: cmp r11, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x140d2e300: movzx ecx, bl
    *(bytes<0>*)<sym> = t334;
    *(bytes<0>*)<sym> = t335;

    // 0x140d2e303: and r13d, ecx
    *(bytes<0>*)<sym> = t336;

    // 0x140d2e34d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t337;
    *(uint8_t*)0x7fff001fee0e = t338;
    *(uint8_t*)0x7fff001fee0d = t339;
    *(uint8_t*)0x7fff001fee0c = t340;
    *(uint8_t*)0x7fff001fee0b = t341;
    *(uint8_t*)0x7fff001fee0a = t342;
    *(uint8_t*)0x7fff001fee09 = t343;
    *(uint64_t*)0x7fff001fee08 = v6069;

    // 0x140d2e3ff: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t344;
    *(uint8_t*)0x7fff001fee46 = t345;
    *(uint8_t*)0x7fff001fee45 = t346;
    *(uint8_t*)0x7fff001fee44 = t347;
    *(uint8_t*)0x7fff001fee43 = t348;
    *(uint8_t*)0x7fff001fee42 = t349;
    *(uint8_t*)0x7fff001fee41 = t350;
    *(uint64_t*)0x7fff001fee40 = v6077;

    // 0x140d2e403: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v6283;

    // 0x140d2e415: mov r9d, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x140d2e444: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t359;
    *(uint8_t*)0x7fff001feece = t360;
    *(uint8_t*)0x7fff001feecd = t361;
    *(uint8_t*)0x7fff001feecc = t362;
    *(uint8_t*)0x7fff001feecb = t363;
    *(uint8_t*)0x7fff001feeca = t364;
    *(uint8_t*)0x7fff001feec9 = t365;
    *(uint64_t*)0x7fff001feec8 = v6386;

    // 0x140d2e487: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t366;
    *(uint8_t*)0x7fff001fef36 = t367;
    *(uint8_t*)0x7fff001fef35 = t368;
    *(uint8_t*)0x7fff001fef34 = t369;
    *(uint8_t*)0x7fff001fef33 = t370;
    *(uint8_t*)0x7fff001fef32 = t371;
    *(uint8_t*)0x7fff001fef31 = t372;
    *(uint64_t*)0x7fff001fef30 = v6478;

    // 0x140d2e4ab: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v6527;

    // 0x140d2e4df: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t380;
    *(uint8_t*)0x7fff001fefde = t381;
    *(uint8_t*)0x7fff001fefdd = t382;
    *(uint8_t*)0x7fff001fefdc = t383;
    *(uint8_t*)0x7fff001fefdb = t384;
    *(uint8_t*)0x7fff001fefda = t385;
    *(uint8_t*)0x7fff001fefd9 = t386;
    *(uint64_t*)0x7fff001fefd8 = v6588;

    // 0x14044cdd8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14044cddd;

    // 0x14044cde5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14044cde9;

    // 0x1400ffb42: push rsi
    *(uint8_t*)0x7fff001feff7 = t387;
    *(uint8_t*)0x7fff001feff6 = t388;
    *(uint8_t*)0x7fff001feff5 = t389;
    *(uint8_t*)0x7fff001feff4 = t390;
    *(uint8_t*)0x7fff001feff3 = t391;
    *(uint8_t*)0x7fff001feff2 = t392;
    *(uint8_t*)0x7fff001feff1 = t393;
    *(uint64_t*)0x7fff001feff0 = v6799;

    // 0x1400ffb43: push rbx
    *(uint8_t*)0x7fff001fefef = t394;
    *(uint8_t*)0x7fff001fefee = t395;
    *(uint8_t*)0x7fff001fefed = t396;
    *(uint8_t*)0x7fff001fefec = t397;
    *(uint8_t*)0x7fff001fefeb = t398;
    *(uint8_t*)0x7fff001fefea = t399;
    *(uint8_t*)0x7fff001fefe9 = t400;
    *(uint64_t*)0x7fff001fefe8 = v6829;

    // 0x1400ffbb9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xf;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x1400ffbbb;

    // 0x8c6a7719e088400: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x8c6a7719e088402: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x8c6a7719e088404: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x8c6a7719e088406: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x8c6a7719e088408: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x8c6a7719e08840a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x8c6a7719e08840c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x8c6a7719e08840e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x8c6a7719e088410: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x8c6a7719e088412: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x8c6a7719e088414: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x8c6a7719e088416: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x8c6a7719e088418: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x8c6a7719e08841a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x8c6a7719e08841c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x8c6a7719e08841e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x8c6a7719e088420: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x8c6a7719e088422: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x8c6a7719e088424: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x8c6a7719e088426: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x8c6a7719e088428: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x8c6a7719e08842a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x8c6a7719e08842c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x8c6a7719e08842e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x8c6a7719e088430: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x8c6a7719e088432: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x8c6a7719e088434: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x8c6a7719e088436: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x8c6a7719e088438: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x8c6a7719e08843a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x8c6a7719e08843c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x8c6a7719e08843e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x8c6a7719e088440: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x8c6a7719e088442: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x8c6a7719e088444: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x8c6a7719e088446: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x8c6a7719e088448: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x8c6a7719e08844a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x8c6a7719e08844c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x8c6a7719e08844e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x8c6a7719e088450: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x8c6a7719e088452: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x8c6a7719e088454: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;
```
