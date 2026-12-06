# Devirtualized pseudocode — chain driver_140463718

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463718` |
| seed | `0xd3c0eb547e1fd10` |
| insns_emulated | `3519` |
| expected_insns | `860` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cedd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 816 |
| raw mem_writes | 6250 |
| stmts after lifting | 1956 |
| constant-only writes before fold | 1072 |
| constant-only writes after fold  | 1072 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 539 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cedf
```

## CSE common sub-expressions

```
    t1 = (v4237 ^ v4233)
    t2 = (v4239 * v4233)
    t3 = (v4250 >> 0x3c)
    t4 = (v4259 >> 0x20)
    t5 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
    t6 = (v4277 ^ v4275)
    t7 = (v4281 * v4275)
    t8 = (v4292 >> 0x3c)
    t9 = (v4301 >> 0x20)
   t10 = (v4303 >> (zext<64>(extract<7:0>(v4294)) & 0x3f))
   t11 = (v4268 ^ v4246)
   t12 = (v4317 * v4233)
   t13 = (v4310 ^ v4288)
   t14 = (v4328 * v4275)
   t15 = (v4341 ^ v4339)
   t16 = (v4343 * v4339)
   t17 = (v4354 >> 0x3c)
   t18 = (v4363 >> 0x20)
   t19 = (v4365 >> (zext<64>(extract<7:0>(v4356)) & 0x3f))
   t20 = (v4372 ^ v4350)
   t21 = (v4379 * v4339)
   t22 = (v4386 ^ v4335)
   t23 = (v4399 ^ v4397)
   t24 = (v4401 * v4397)
   t25 = (v4412 >> 0x3c)
   t26 = (v4421 >> 0x20)
   t27 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t28 = (v4437 ^ v4390)
   t29 = (v4430 ^ v4408)
   t30 = (v4446 * v4397)
   t31 = (v4453 ^ v4335)
   t32 = (v4464 ^ v4457)
   t33 = (v4324 ^ v4335)
   t34 = (v4491 + v4473)
   t35 = (v4466 | v4439)
   t36 = concat(0x0, ((v4513 == 1) ? 0x1 : 0x0))
   t37 = (v4519 ^ v4517)
   t38 = (v4521 * v4517)
   t39 = (v4532 >> 0x3c)
   t40 = (v4541 >> 0x20)
   t41 = (v4543 >> (zext<64>(extract<7:0>(v4534)) & 0x3f))
   t42 = (v4550 ^ v4528)
   t43 = (v4557 * v4517)
   t44 = (v4564 ^ v4335)
   t45 = concat(0x0, ((v4590 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4636)
   t47 = (v4493 * v4637)
   t48 = (v4813 - v4800)
   t49 = (v5003 - v5010)
   t50 = (v5026 + v5018)
   t51 = (v5044 ^ v5040)
   t52 = (v5046 * v5040)
   t53 = (v5057 >> 0x3c)
   t54 = (v5066 >> 0x20)
   t55 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t56 = (v5075 ^ v5053)
   t57 = (v5090 * v5040)
   t58 = (v5103 ^ v5101)
   t59 = (v5105 * v5101)
   t60 = (v5116 >> 0x3c)
   t61 = (v5125 >> 0x20)
   t62 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
   t63 = (v5134 ^ v5112)
   t64 = (v5141 * v5101)
   t65 = (v5148 ^ v5097)
   t66 = (v5159 ^ v5152)
   t67 = (v5170 ^ v5168)
   t68 = (v5172 * v5168)
   t69 = (v5183 >> 0x3c)
   t70 = (v5192 >> 0x20)
   t71 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
   t72 = (v5201 ^ v5179)
   t73 = (v5208 * v5168)
   t74 = (v5215 ^ v5097)
   t75 = (v5228 ^ v5226)
   t76 = (v5230 * v5226)
   t77 = (v5241 >> 0x3c)
   t78 = (v5250 >> 0x20)
   t79 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
   t80 = (v5266 ^ v5219)
   t81 = (v5268 | v5161)
   t82 = (v5259 ^ v5237)
   t83 = (v5282 * v5226)
   t84 = (v5289 ^ v5097)
   t85 = (v5300 ^ v5293)
   t86 = (v5333 - v5082)
   t87 = (v5302 | v5275)
   t88 = concat(0x0, ((v5372 == 1) ? 0x1 : 0x0))
   t89 = (v5378 ^ v5376)
   t90 = (v5380 * v5376)
   t91 = (v5391 >> 0x3c)
   t92 = (v5400 >> 0x20)
   t93 = (v5402 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
   t94 = (v5409 ^ v5387)
   t95 = (v5423 * v5376)
   t96 = (v5430 ^ v5097)
   t97 = (v5434 - v5082)
   t98 = (v5499 + v5449)
   t99 = (v5677 - v5669)
  t100 = (v5872 - v5082)
  t101 = (v5906 + v5898)
  t102 = (v5669 + v2805)
  t103 = (v5932 + v5924)
  t104 = (v5976 - v5978)
  t105 = (v6022 * v5980)
  t106 = (v6028 - v5978)
  t107 = (v6030 - v6024)
  t108 = (v5980 - v6024)
  t109 = (v6024 + v5978)
  t110 = (v6142 - v6126)
  t111 = (v6168 + v6126)
  t112 = (v6193 - v6191)
  t113 = (v6207 - v6191)
  t114 = (v6015 * v6280)
  t115 = (v6278 + v6288)
  t116 = (v6294 - v6288)
  t117 = (v6280 - v6288)
  t118 = zext<?>(v6369)
  t119 = (v6372 - v6370)
  t120 = (v6382 + v6370)
  t121 = (v6405 - v6102)
  t122 = (v6415 + v6407)
  t123 = (v6427 + v6435)
  t124 = zext<?>(v6451)
  t125 = zext<?>(v6454)
  t126 = zext<?>(v6464)
  t127 = zext<?>(v6467)
  t128 = zext<?>(v6475)
  t129 = zext<?>(v6484)
  t130 = zext<?>(v6493)
  t131 = zext<?>(v6501)
  t132 = zext<?>(v6510)
  t133 = zext<?>(v6513)
  t134 = zext<?>(v6522)
  t135 = (v6530 >> 0x18)
  t136 = zext<?>(v6539)
  t137 = zext<?>(v6542)
  t138 = (v6550 >> 0x17)
  t139 = zext<?>(v6559)
  t140 = concat(0x0, (((~(v6576) & ~(v6580)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6592)
  t142 = zext<?>(v6603)
  t143 = zext<?>(v6612)
  t144 = (v6613 << 0x18)
  t145 = (v6523 | v6623)
  t146 = zext<?>(v6637)
  t147 = zext<?>(v6645)
  t148 = (v6653 >> 0x30)
  t149 = (v6449 >> 0x2f)
  t150 = zext<?>(v6669)
  t151 = zext<?>(v6684)
  t152 = concat(0x0, ((v6690 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6694)
  t154 = concat(0x0, (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6736)
  t156 = zext<?>(v6744)
  t157 = concat(extract<63:16>(v6655), (extract<15:0>(v6655) + zext<?>(v6754)))
  t158 = zext<?>(v6855)
  t159 = (v6864 & v6630)
  t160 = zext<?>(v6873)
  t161 = (v6874 << 0x30)
  t162 = (v6866 | v6882)
  t163 = (v6896 - v6889)
  t164 = (v6906 + v6889)
  t165 = (v6929 - v6931)
  t166 = (v6955 - v6947)
  t167 = (v6965 + v6957)
  t168 = (v6947 + v2805)
  t169 = (v6989 + v6981)
  t170 = (v7018 * v7020)
  t171 = (v7026 * v7020)
  t172 = (v7028 + v7032)
  t173 = (v7048 + v7040)
  t174 = (v7070 + v7062)
  t175 = (v7092 + v7084)
  t176 = (v7106 + v7032)
  t177 = (v7022 + v2933)
  t178 = (v7174 + v7166)
  t179 = (v7176 + v6762)
  t180 = extract<63:56>(v2048)
  t181 = extract<55:48>(v2048)
  t182 = extract<47:40>(v2048)
  t183 = extract<39:32>(v2048)
  t184 = extract<31:24>(v2048)
  t185 = extract<23:16>(v2048)
  t186 = extract<15:8>(v2048)
  t187 = extract<63:56>(v2050)
  t188 = extract<55:48>(v2050)
  t189 = extract<47:40>(v2050)
  t190 = extract<39:32>(v2050)
  t191 = extract<31:24>(v2050)
  t192 = extract<23:16>(v2050)
  t193 = extract<15:8>(v2050)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2058)
  t202 = extract<55:48>(v2058)
  t203 = extract<47:40>(v2058)
  t204 = extract<39:32>(v2058)
  t205 = extract<31:24>(v2058)
  t206 = extract<23:16>(v2058)
  t207 = extract<15:8>(v2058)
  t208 = extract<63:56>(v2056)
  t209 = extract<55:48>(v2056)
  t210 = extract<47:40>(v2056)
  t211 = extract<39:32>(v2056)
  t212 = extract<31:24>(v2056)
  t213 = extract<23:16>(v2056)
  t214 = extract<15:8>(v2056)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2055)
  t230 = extract<55:48>(v2055)
  t231 = extract<47:40>(v2055)
  t232 = extract<39:32>(v2055)
  t233 = extract<31:24>(v2055)
  t234 = extract<23:16>(v2055)
  t235 = extract<15:8>(v2055)
  t236 = extract<63:56>(v2057)
  t237 = extract<55:48>(v2057)
  t238 = extract<47:40>(v2057)
  t239 = extract<39:32>(v2057)
  t240 = extract<31:24>(v2057)
  t241 = extract<23:16>(v2057)
  t242 = extract<15:8>(v2057)
  t243 = extract<63:56>(v2403)
  t244 = extract<55:48>(v2403)
  t245 = extract<47:40>(v2403)
  t246 = extract<39:32>(v2403)
  t247 = extract<31:24>(v2403)
  t248 = extract<23:16>(v2403)
  t249 = extract<15:8>(v2403)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v2818)
  t265 = extract<55:48>(v2818)
  t266 = extract<47:40>(v2818)
  t267 = extract<39:32>(v2818)
  t268 = extract<31:24>(v2818)
  t269 = extract<23:16>(v2818)
  t270 = extract<15:8>(v2818)
  t271 = extract<63:56>(v2831)
  t272 = extract<55:48>(v2831)
  t273 = extract<47:40>(v2831)
  t274 = extract<39:32>(v2831)
  t275 = extract<31:24>(v2831)
  t276 = extract<23:16>(v2831)
  t277 = extract<15:8>(v2831)
  t278 = extract<63:56>(v2844)
  t279 = extract<55:48>(v2844)
  t280 = extract<47:40>(v2844)
  t281 = extract<39:32>(v2844)
  t282 = extract<31:24>(v2844)
  t283 = extract<23:16>(v2844)
  t284 = extract<15:8>(v2844)
  t285 = extract<63:56>(v2941)
  t286 = extract<55:48>(v2941)
  t287 = extract<47:40>(v2941)
  t288 = extract<39:32>(v2941)
  t289 = extract<31:24>(v2941)
  t290 = extract<23:16>(v2941)
  t291 = extract<15:8>(v2941)
  t292 = extract<63:56>(v2954)
  t293 = extract<55:48>(v2954)
  t294 = extract<47:40>(v2954)
  t295 = extract<39:32>(v2954)
  t296 = extract<31:24>(v2954)
  t297 = extract<23:16>(v2954)
  t298 = extract<15:8>(v2954)
  t299 = extract<63:56>(v2967)
  t300 = extract<55:48>(v2967)
  t301 = extract<47:40>(v2967)
  t302 = extract<39:32>(v2967)
  t303 = extract<31:24>(v2967)
  t304 = extract<23:16>(v2967)
  t305 = extract<15:8>(v2967)
  t306 = extract<63:56>(v4473)
  t307 = extract<55:48>(v4473)
  t308 = extract<47:40>(v4473)
  t309 = extract<39:32>(v4473)
  t310 = extract<31:24>(v4473)
  t311 = extract<23:16>(v4473)
  t312 = extract<15:8>(v4473)
  t313 = (v4568 - v4575)
  t314 = (extract<31:0>(v4594) & extract<31:0>(v4515))
  t315 = extract<63:56>(v4637)
  t316 = extract<55:48>(v4637)
  t317 = extract<47:40>(v4637)
  t318 = extract<39:32>(v4637)
  t319 = extract<31:24>(v4636)
  t320 = extract<23:16>(v4636)
  t321 = extract<15:8>(v4636)
  t322 = extract<63:56>(v5948)
  t323 = extract<55:48>(v5948)
  t324 = extract<47:40>(v5948)
  t325 = extract<39:32>(v5948)
  t326 = extract<31:24>(v5948)
  t327 = extract<23:16>(v5948)
  t328 = extract<15:8>(v5948)
  t329 = extract<63:56>(v6172)
  t330 = extract<55:48>(v6172)
  t331 = extract<47:40>(v6172)
  t332 = extract<39:32>(v6172)
  t333 = extract<31:24>(v6172)
  t334 = extract<23:16>(v6172)
  t335 = extract<15:8>(v6172)
  t336 = extract<63:56>(v6350)
  t337 = extract<55:48>(v6350)
  t338 = extract<47:40>(v6350)
  t339 = extract<39:32>(v6350)
  t340 = extract<31:24>(v6350)
  t341 = extract<23:16>(v6350)
  t342 = extract<15:8>(v6350)
  t343 = extract<31:0>(v2967)
  t344 = extract<63:56>(v6386)
  t345 = extract<55:48>(v6386)
  t346 = extract<47:40>(v6386)
  t347 = extract<39:32>(v6386)
  t348 = extract<31:24>(v6386)
  t349 = extract<23:16>(v6386)
  t350 = extract<15:8>(v6386)
  t351 = extract<31:0>(v6449)
  t352 = (v6451 & 0xffffff)
  t353 = (v6464 & 0x6083b0)
  t354 = (v6467 + v6467)
  t355 = (0x6083b0 + extract<31:0>(v6449))
  t356 = (v6484 & 0xffffff)
  t357 = -(v6475)
  t358 = extract<31:0>((v5974 + v6502))
  t359 = (v6510 + 0x6083b0)
  t360 = (v6513 & 0xffffff)
  t361 = extract<31:0>(v6532)
  t362 = (v6539 & 0xffffff)
  t363 = (extract<31:0>(v6552) & 0x1349f4)
  t364 = (v6522 - v6493)
  t365 = (v6493 - v6454)
  t366 = ((extract<31:0>(v6532) + 0x9a4fa) + zext<?>(v6586))
  t367 = (v6592 - v6559)
  t368 = (v6603 - extract<31:0>(v6582))
  t369 = (v6612 & 0xffffff)
  t370 = (v6592 & 0xffffff)
  t371 = (extract<31:0>(v6662) & 0x784e)
  t372 = (v6559 | extract<31:0>(v6582))
  t373 = (extract<31:0>(v6692) & extract<31:0>(v6582))
  t374 = (v6637 - v6645)
  t375 = (extract<31:0>(v6717) | v6694)
  t376 = (v6736 | v6669)
  t377 = (v6645 - v6542)
  t378 = extract<63:56>(v6762)
  t379 = extract<55:48>(v6762)
  t380 = extract<47:40>(v6762)
  t381 = extract<39:32>(v6762)
  t382 = extract<31:24>(v6762)
  t383 = extract<23:16>(v6762)
  t384 = extract<15:8>(v6762)
  t385 = extract<63:56>(v6090)
  t386 = extract<55:48>(v6090)
  t387 = extract<47:40>(v6090)
  t388 = extract<39:32>(v6090)
  t389 = extract<31:24>(v6090)
  t390 = extract<23:16>(v6090)
  t391 = extract<15:8>(v6090)
  t392 = extract<63:56>(v6786)
  t393 = extract<55:48>(v6786)
  t394 = extract<47:40>(v6786)
  t395 = extract<39:32>(v6786)
  t396 = extract<31:24>(v6786)
  t397 = extract<23:16>(v6786)
  t398 = extract<15:8>(v6786)
  t399 = extract<63:56>(v6268)
  t400 = extract<55:48>(v6268)
  t401 = extract<47:40>(v6268)
  t402 = extract<39:32>(v6268)
  t403 = extract<31:24>(v6268)
  t404 = extract<23:16>(v6268)
  t405 = extract<15:8>(v6268)
  t406 = extract<63:56>(v6810)
  t407 = extract<55:48>(v6810)
  t408 = extract<47:40>(v6810)
  t409 = extract<39:32>(v6810)
  t410 = extract<31:24>(v6810)
  t411 = extract<23:16>(v6810)
  t412 = extract<15:8>(v6810)
  t413 = extract<63:56>(v6823)
  t414 = extract<55:48>(v6823)
  t415 = extract<47:40>(v6823)
  t416 = extract<39:32>(v6823)
  t417 = extract<31:24>(v6823)
  t418 = extract<23:16>(v6823)
  t419 = extract<15:8>(v6823)
  t420 = extract<63:56>(v6439)
  t421 = extract<55:48>(v6439)
  t422 = extract<47:40>(v6439)
  t423 = extract<39:32>(v6439)
  t424 = extract<31:24>(v6439)
  t425 = extract<23:16>(v6439)
  t426 = extract<15:8>(v6439)
  t427 = (extract<31:0>(v6836) - v6744)
  t428 = (v6855 + 0x3c27)
  t429 = extract<63:56>(v6910)
  t430 = extract<55:48>(v6910)
  t431 = extract<47:40>(v6910)
  t432 = extract<39:32>(v6910)
  t433 = extract<31:24>(v6910)
  t434 = extract<23:16>(v6910)
  t435 = extract<15:8>(v6910)
  t436 = extract<63:56>(v6999)
  t437 = extract<55:48>(v6999)
  t438 = extract<47:40>(v6999)
  t439 = extract<39:32>(v6999)
  t440 = extract<31:24>(v6999)
  t441 = extract<23:16>(v6999)
  t442 = extract<15:8>(v6999)
  t443 = extract<7:0>(v7250)
  t444 = (0x2 * extract<7:0>(v7250))
  t445 = (0x3 * extract<7:0>(v7250))
  t446 = (0x4 * extract<7:0>(v7250))
  t447 = (0x5 * extract<7:0>(v7250))
  t448 = (0x6 * extract<7:0>(v7250))
  t449 = (0x7 * extract<7:0>(v7250))
  t450 = (0x8 * extract<7:0>(v7250))
  t451 = (0x9 * extract<7:0>(v7250))
  t452 = (0xa * extract<7:0>(v7250))
  t453 = (0xb * extract<7:0>(v7250))
  t454 = (0xc * extract<7:0>(v7250))
  t455 = (0xd * extract<7:0>(v7250))
  t456 = (0xe * extract<7:0>(v7250))
  t457 = (0xf * extract<7:0>(v7250))
  t458 = (0x10 * extract<7:0>(v7250))
  t459 = (0x11 * extract<7:0>(v7250))
  t460 = (0x12 * extract<7:0>(v7250))
  t461 = (0x13 * extract<7:0>(v7250))
  t462 = (0x14 * extract<7:0>(v7250))
  t463 = (0x15 * extract<7:0>(v7250))
  t464 = (0x16 * extract<7:0>(v7250))
  t465 = (0x17 * extract<7:0>(v7250))
  t466 = (0x18 * extract<7:0>(v7250))
  t467 = (0x19 * extract<7:0>(v7250))
  t468 = (0x1a * extract<7:0>(v7250))
  t469 = (0x1b * extract<7:0>(v7250))
  t470 = (0x1c * extract<7:0>(v7250))
  t471 = (0x1d * extract<7:0>(v7250))
  t472 = (0x1e * extract<7:0>(v7250))
  t473 = (0x1f * extract<7:0>(v7250))
  t474 = (0x20 * extract<7:0>(v7250))
  t475 = (0x21 * extract<7:0>(v7250))
  t476 = (0x22 * extract<7:0>(v7250))
  t477 = (0x23 * extract<7:0>(v7250))
  t478 = (0x24 * extract<7:0>(v7250))
  t479 = (0x25 * extract<7:0>(v7250))
  t480 = (0x26 * extract<7:0>(v7250))
  t481 = (0x27 * extract<7:0>(v7250))
  t482 = (0x28 * extract<7:0>(v7250))
  t483 = (0x29 * extract<7:0>(v7250))
  t484 = (0x2a * extract<7:0>(v7250))
  t485 = (0x2b * extract<7:0>(v7250))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141584e33: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142060b15: mov rbp, rsp
    rbp = v2783;

    // 0x142060b1f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142060b27: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142060b30: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142060b39: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142060b48: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142060b50: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x142060b8f: mov rax, rcx
    rax = v2857;

    // 0x142060ba5: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142060bb1: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142060bb9: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x142060bc5: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x142060bd1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142060bdd: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x142060c57: mov rdi, rsi
    rdi = v3107;

    // 0x142060c74: mov rax, rdi
    rax = v3115;

    // 0x142060c77: mov r11, rdi
    r11 = v3115;

    // 0x142060c99: mov rsi, r8
    rsi = v2933;

    // 0x142060c9c: mov r9, r8
    r9 = v2933;

    // 0x142060d25: mov rdi, r9
    rdi = v3185;

    // 0x142060d42: mov rsi, qword ptr [rsi + rdx]
    rsi = v3138;

    // 0x142060d58: sub rdx, r8
    rdx = v3412;

    // 0x142060d75: add rax, r8
    rax = v3272;

    // 0x142060d7f: sub rdx, rsi
    rdx = v3455;

    // 0x142060d8f: add r8, rcx
    r8 = v3339;

    // 0x142060d92: add r8, rsi
    r8 = v3485;

    // 0x142060d99: add r8, rax
    r8 = v3493;

    // 0x142060dac: mov r11, r15
    r11 = v2939;

    // 0x142060dc0: mov r14, r10
    r14 = v3560;

    // 0x142060dd2: add r14, rax
    r14 = v3573;

    // 0x142060ddc: mov rdi, rsi
    rdi = v3596;

    // 0x142060de3: add rdi, r14
    rdi = v3588;

    // 0x142060ded: mov r12, r14
    r12 = v3588;

    // 0x142060e2e: mov r8, rcx
    r8 = v3639;

    // 0x142060e76: mov r11, qword ptr [rbp - 0x30]
    r11 = v2939;

    // 0x142060e7a: mov r9, r11
    r9 = v3832;

    // 0x142060ea3: mov rax, rcx
    rax = v3639;

    // 0x142060f24: mov rdx, rcx
    rdx = v4102;

    // 0x142060f34: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3296;

    // 0x142060f4d: mov rsi, rdx
    rsi = v4126;

    // 0x142060f5a: sub rax, rcx
    rax = v4174;

    // 0x142060f6a: add rcx, rsi
    rcx = v4161;

    // 0x142060f6d: mov r14, qword ptr [rbp - 0x40]
    r14 = v2892;

    // 0x142060f75: add rdx, rcx
    rdx = v4200;

    // 0x142060f89: mov rax, qword ptr [rbp - 0x58]
    rax = v2954;

    // 0x142060f8d: mov rsi, rax
    rsi = v4235;

    // 0x142060f90: xor rsi, rdx
    rsi = t1;

    // 0x142060f93: imul rsi, rdx
    rsi = t2;

    // 0x142060f97: mov rcx, rsi
    rcx = v4246;

    // 0x142060f9a: shr rcx, 0x3c
    rcx = t3;

    // 0x142060f9e: mov r9, rsi
    r9 = v4246;

    // 0x142060fa1: shr r9, 0x20
    r9 = t4;

    // 0x142060fa5: shr r9, cl
    r9 = t5;

    // 0x142060fb2: mov r8, rax
    r8 = v4235;

    // 0x142060fb5: mov r10, rax
    r10 = v4235;

    // 0x142060fb8: xor r8, rdi
    r8 = t6;

    // 0x142060fbb: imul r8, rdi
    r8 = t7;

    // 0x142060fbf: mov rcx, r8
    rcx = v4288;

    // 0x142060fc2: shr rcx, 0x3c
    rcx = t8;

    // 0x142060fc6: mov rax, r8
    rax = v4288;

    // 0x142060fc9: shr rax, 0x20
    rax = t9;

    // 0x142060fcd: shr rax, cl
    rax = t10;

    // 0x142060fd0: xor r9, rsi
    r9 = t11;

    // 0x142060fd3: imul r9, rdx
    r9 = t12;

    // 0x142060fd7: xor rax, r8
    rax = t13;

    // 0x142060fda: imul rax, rdi
    rax = t14;

    // 0x142060fe8: mov rdi, r10
    rdi = v4279;

    // 0x142060feb: xor rdi, rsi
    rdi = t15;

    // 0x142060fee: imul rdi, rsi
    rdi = t16;

    // 0x142060ff2: mov rcx, rdi
    rcx = v4350;

    // 0x142060ff5: shr rcx, 0x3c
    rcx = t17;

    // 0x142060ff9: mov rdx, rdi
    rdx = v4350;

    // 0x142060ffc: shr rdx, 0x20
    rdx = t18;

    // 0x142061000: shr rdx, cl
    rdx = t19;

    // 0x142061003: xor rdx, rdi
    rdx = t20;

    // 0x142061006: imul rdx, rsi
    rdx = t21;

    // 0x14206100a: xor rdx, rax
    rdx = t22;

    // 0x142061017: mov rdi, r10
    rdi = v4279;

    // 0x14206101a: xor rdi, rsi
    rdi = t23;

    // 0x14206101d: imul rdi, rsi
    rdi = t24;

    // 0x142061021: mov rcx, rdi
    rcx = v4408;

    // 0x142061024: shr rcx, 0x3c
    rcx = t25;

    // 0x142061028: mov r8, rdi
    r8 = v4408;

    // 0x14206102b: shr r8, 0x20
    r8 = t26;

    // 0x14206102f: shr r8, cl
    r8 = t27;

    // 0x14206103c: xor rcx, rdx
    rcx = t28;

    // 0x14206103f: xor r8, rdi
    r8 = t29;

    // 0x142061042: imul r8, rsi
    r8 = t30;

    // 0x142061046: xor r8, rax
    r8 = t31;

    // 0x142061053: xor rdi, r8
    rdi = t32;

    // 0x142061056: xor r9, rax
    r9 = t33;

    // 0x14206106a: add rdx, r9
    rdx = t34;

    // 0x14206106f: or rdi, rcx
    rdi = t35;

    // 0x142061072: sete sil
    rsi = t36;

    // 0x142061080: mov r8, r10
    r8 = v4279;

    // 0x142061083: xor r8, rdi
    r8 = t37;

    // 0x142061086: imul r8, rdi
    r8 = t38;

    // 0x14206108a: mov rcx, r8
    rcx = v4528;

    // 0x14206108d: shr rcx, 0x3c
    rcx = t39;

    // 0x142061091: mov r9, r8
    r9 = v4528;

    // 0x142061094: shr r9, 0x20
    r9 = t40;

    // 0x142061098: shr r9, cl
    r9 = t41;

    // 0x14206109b: xor r9, r8
    r9 = t42;

    // 0x14206109e: imul r9, rdi
    r9 = t43;

    // 0x1420610a2: xor r9, rax
    r9 = t44;

    // 0x1420610b4: sete cl
    rcx = t45;

    // 0x1420610b7: mov r10, rcx
    r10 = v4592;

    // 0x1420610c4: mov rdi, r11
    rdi = v3832;

    // 0x1420610c7: xor rdi, rax
    rdi = v4596;

    // 0x1420610ce: mov rcx, rdi
    rcx = v4607;

    // 0x1420610d5: mov r8, rdi
    r8 = v4607;

    // 0x1420610df: and r10d, esi
    r10 = t46;

    // 0x1420610f7: mov rsi, r11
    rsi = v3832;

    // 0x1420610fa: xor rsi, rax
    rsi = v4666;

    // 0x142061101: mov rcx, rsi
    rcx = v4677;

    // 0x142061108: mov rdi, rsi
    rdi = v4677;

    // 0x142061133: mov r8, r11
    r8 = v3832;

    // 0x142061136: xor r8, rsi
    r8 = v4733;

    // 0x14206113d: mov rcx, r8
    rcx = v4744;

    // 0x142061144: mov r9, r8
    r9 = v4744;

    // 0x142061165: imul rdx, r10
    rdx = t47;

    // 0x142061169: mov r8, rbx
    r8 = v4138;

    // 0x142061179: sub r9, rdx
    r9 = t48;

    // 0x14206119a: mov rbx, r11
    rbx = v3832;

    // 0x14206119d: mov r8, r11
    r8 = v3832;

    // 0x1420611a0: xor r8, rsi
    r8 = v4856;

    // 0x1420611a7: mov rcx, r8
    rcx = v4869;

    // 0x1420611ae: mov r10, r8
    r10 = v4869;

    // 0x1420611dc: mov r11, rcx
    r11 = v4932;

    // 0x1420611ed: mov rsi, rbx
    rsi = v4858;

    // 0x1420611f0: xor rsi, rax
    rsi = v4952;

    // 0x1420611f7: mov rcx, rsi
    rcx = v4963;

    // 0x1420611fe: mov r10, rsi
    r10 = v4963;

    // 0x142061205: shr r10, cl
    r10 = v4978;

    // 0x142061212: add r9, rdx
    r9 = v4800;

    // 0x142061215: sub r10, r9
    r10 = t49;

    // 0x142061222: add r8, r10
    r8 = t50;

    // 0x142061233: mov r12, qword ptr [rbp - 0x60]
    r12 = v2818;

    // 0x142061237: mov rsi, r12
    rsi = v5042;

    // 0x14206123a: xor rsi, rdx
    rsi = t51;

    // 0x14206123d: imul rsi, rdx
    rsi = t52;

    // 0x142061241: mov rcx, rsi
    rcx = v5053;

    // 0x142061244: shr rcx, 0x3c
    rcx = t53;

    // 0x142061248: mov rax, rsi
    rax = v5053;

    // 0x14206124b: shr rax, 0x20
    rax = t54;

    // 0x14206124f: shr rax, cl
    rax = t55;

    // 0x142061252: add r8, r9
    r8 = v5010;

    // 0x142061255: xor rax, rsi
    rax = t56;

    // 0x142061258: imul rax, rdx
    rax = t57;

    // 0x142061266: mov rsi, r12
    rsi = v5042;

    // 0x142061269: xor rsi, rdx
    rsi = t58;

    // 0x14206126c: imul rsi, rdx
    rsi = t59;

    // 0x142061270: mov rcx, rsi
    rcx = v5112;

    // 0x142061273: shr rcx, 0x3c
    rcx = t60;

    // 0x142061277: mov rdi, rsi
    rdi = v5112;

    // 0x14206127a: shr rdi, 0x20
    rdi = t61;

    // 0x14206127e: shr rdi, cl
    rdi = t62;

    // 0x142061281: xor rdi, rsi
    rdi = t63;

    // 0x142061284: imul rdi, rdx
    rdi = t64;

    // 0x142061288: xor rdi, rax
    rdi = t65;

    // 0x142061295: xor rdx, rdi
    rdx = t66;

    // 0x1420612a2: mov r9, r12
    r9 = v5042;

    // 0x1420612a5: xor r9, rdi
    r9 = t67;

    // 0x1420612a8: imul r9, rdi
    r9 = t68;

    // 0x1420612ac: mov rcx, r9
    rcx = v5179;

    // 0x1420612af: shr rcx, 0x3c
    rcx = t69;

    // 0x1420612b3: mov rsi, r9
    rsi = v5179;

    // 0x1420612b6: shr rsi, 0x20
    rsi = t70;

    // 0x1420612ba: shr rsi, cl
    rsi = t71;

    // 0x1420612bd: xor rsi, r9
    rsi = t72;

    // 0x1420612c0: imul rsi, rdi
    rsi = t73;

    // 0x1420612c4: xor rsi, rax
    rsi = t74;

    // 0x1420612d1: mov r9, r12
    r9 = v5042;

    // 0x1420612d4: xor r9, rdi
    r9 = t75;

    // 0x1420612d7: imul r9, rdi
    r9 = t76;

    // 0x1420612db: mov rcx, r9
    rcx = v5237;

    // 0x1420612de: shr rcx, 0x3c
    rcx = t77;

    // 0x1420612e2: mov r10, r9
    r10 = v5237;

    // 0x1420612e5: shr r10, 0x20
    r10 = t78;

    // 0x1420612e9: shr r10, cl
    r10 = t79;

    // 0x1420612f6: xor rcx, rsi
    rcx = t80;

    // 0x1420612f9: or rcx, rdx
    rcx = t81;

    // 0x1420612fc: xor r10, r9
    r10 = t82;

    // 0x1420612ff: imul r10, rdi
    r10 = t83;

    // 0x142061303: xor r10, rax
    r10 = t84;

    // 0x142061310: xor rdx, r10
    rdx = t85;

    // 0x142061313: mov r9, qword ptr [rbp - 0x10]
    r9 = v3399;

    // 0x14206131a: mov r11, r13
    r11 = v2859;

    // 0x142061331: sub r15, r8
    r15 = t86;

    // 0x142061342: or rdx, rcx
    rdx = t87;

    // 0x142061345: sete r13b
    r13 = t88;

    // 0x142061353: mov rdi, r12
    rdi = v5042;

    // 0x142061356: xor rdi, rdx
    rdi = t89;

    // 0x142061359: imul rdi, rdx
    rdi = t90;

    // 0x14206135d: mov rcx, rdi
    rcx = v5387;

    // 0x142061360: shr rcx, 0x3c
    rcx = t91;

    // 0x142061364: mov rsi, rdi
    rsi = v5387;

    // 0x142061367: shr rsi, 0x20
    rsi = t92;

    // 0x14206136b: shr rsi, cl
    rsi = t93;

    // 0x142061371: xor rsi, rdi
    rsi = t94;

    // 0x142061374: imul rsi, rdx
    rsi = t95;

    // 0x142061378: xor rsi, rax
    rsi = t96;

    // 0x14206137b: sub rsi, r8
    rsi = t97;

    // 0x14206137e: sub rsi, r15
    rsi = v5441;

    // 0x14206138b: mov r12, qword ptr [rbp - 0x98]
    r12 = v3386;

    // 0x142061392: mov r9, r12
    r9 = v5459;

    // 0x14206139c: mov rcx, r9
    rcx = v5470;

    // 0x1420613a3: mov rax, r9
    rax = v5470;

    // 0x1420613b7: add rdx, rsi
    rdx = t98;

    // 0x1420613cb: mov rdi, r12
    rdi = v5459;

    // 0x1420613d5: mov rcx, rdi
    rcx = v5531;

    // 0x1420613dc: mov r9, rdi
    r9 = v5531;

    // 0x142061407: mov r9, r12
    r9 = v5459;

    // 0x142061411: mov rcx, r9
    rcx = v5598;

    // 0x142061418: mov r10, r9
    r10 = v5598;

    // 0x142061447: add r11, r8
    r11 = v5082;

    // 0x142061454: sub rbx, r11
    rbx = t99;

    // 0x142061474: mov r9, r12
    r9 = v5459;

    // 0x14206147e: mov rcx, r9
    rcx = v5724;

    // 0x142061485: mov r10, r9
    r10 = v5724;

    // 0x1420614b8: mov r9, rdi
    r9 = v5794;

    // 0x1420614c5: mov rdi, r12
    rdi = v5459;

    // 0x1420614cf: mov rcx, rdi
    rcx = v5814;

    // 0x1420614d6: mov r10, rdi
    r10 = v5814;

    // 0x1420614ee: mov rax, r10
    rax = v5854;

    // 0x1420614f1: sub rax, r8
    rax = t100;

    // 0x1420614f4: sub rax, r15
    rax = v5874;

    // 0x1420614f7: sub rax, rdx
    rax = v5882;

    // 0x1420614fa: sub rax, rbx
    rax = v5890;

    // 0x142061507: add rcx, rax
    rcx = t101;

    // 0x14206150a: add r11, qword ptr [rbp - 0x78]
    r11 = t102;

    // 0x14206150e: add r11, rbx
    r11 = v5916;

    // 0x14206151b: add rax, r11
    rax = t103;

    // 0x14206151e: mov rdi, r9
    rdi = v5801;

    // 0x142061525: add rax, rcx
    rax = v5934;

    // 0x14206152f: or r13, qword ptr [rbp - 0x38]
    r13 = v5343;

    // 0x142061533: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x142061537: mov r9, rbx
    r9 = v5974;

    // 0x14206153a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2941;

    // 0x14206153e: sub r9, rsi
    r9 = t104;

    // 0x142061541: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4823;

    // 0x142061545: or rdx, qword ptr [rbp - 0x18]
    rdx = v4932;

    // 0x142061549: or rdx, r13
    rdx = v5967;

    // 0x142061550: or rdx, qword ptr [rbp - 0x28]
    rdx = v4637;

    // 0x142061554: mov rax, rdx
    rax = v6015;

    // 0x142061557: imul rax, r9
    rax = t105;

    // 0x14206155f: sub rcx, rsi
    rcx = t106;

    // 0x142061562: sub rcx, rax
    rcx = t107;

    // 0x142061565: sub r9, rax
    r9 = t108;

    // 0x142061568: add rax, rsi
    rax = t109;

    // 0x14206156b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5687;

    // 0x142061573: add rax, rcx
    rax = v6054;

    // 0x142061576: sub r9, rcx
    r9 = v6046;

    // 0x14206157d: mov r10, rdi
    r10 = v5942;

    // 0x142061580: add r9, rax
    r9 = v6068;

    // 0x14206158d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2859;

    // 0x1420615a7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2831;

    // 0x1420615ab: sub rcx, r12
    rcx = t110;

    // 0x1420615b4: or rdi, r10
    rdi = v6154;

    // 0x1420615b7: imul rcx, rdi
    rcx = v6144;

    // 0x1420615bb: add rcx, r12
    rcx = t111;

    // 0x1420615c2: mov rax, qword ptr [rbp - 0xd0]
    rax = v2844;

    // 0x1420615c9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2980;

    // 0x1420615d0: sub rcx, rax
    rcx = t112;

    // 0x1420615d7: mov r13, rbx
    r13 = v5974;

    // 0x1420615da: sub r13, rax
    r13 = t113;

    // 0x1420615dd: sub r13, rcx
    r13 = v6209;

    // 0x1420615e4: add r13, rcx
    r13 = v6203;

    // 0x1420615e7: add rax, r13
    rax = v6191;

    // 0x1420615f5: add r13, rax
    r13 = v6237;

    // 0x1420615f8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2939;

    // 0x1420615fc: mov rax, qword ptr [rbp - 0xa0]
    rax = v4126;

    // 0x142061606: imul rdx, rcx
    rdx = t114;

    // 0x14206160a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3115;

    // 0x142061614: add rax, rdx
    rax = t115;

    // 0x142061617: sub r8, rdx
    r8 = t116;

    // 0x14206161a: sub rcx, rdx
    rcx = t117;

    // 0x142061621: add rax, r8
    rax = v6302;

    // 0x142061624: sub rcx, r8
    rcx = v6318;

    // 0x14206162b: add rcx, rax
    rcx = v6330;

    // 0x142061632: mov eax, dword ptr [rbp - 0x70]
    rax = t118;

    // 0x142061635: mov rcx, rsi
    rcx = v5978;

    // 0x142061638: sub rcx, rax
    rcx = t119;

    // 0x14206163b: imul rcx, rdi
    rcx = v6374;

    // 0x14206163f: add rcx, rax
    rcx = t120;

    // 0x142061646: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2954;

    // 0x14206164a: sub rcx, r11
    rcx = t121;

    // 0x142061657: add rax, rcx
    rax = t122;

    // 0x142061667: imul rax, rdi
    rax = v6417;

    // 0x14206166b: add r8, rax
    r8 = t123;

    // 0x142061674: mov r10, rbx
    r10 = v5974;

    // 0x142061677: mov edx, r10d
    rdx = t124;

    // 0x14206167a: and edx, r15d
    rdx = t125;

    // 0x142061682: mov ecx, r10d
    rcx = t126;

    // 0x142061685: and ecx, eax
    rcx = t127;

    // 0x142061687: add ecx, ecx
    rcx = t128;

    // 0x142061689: add eax, r10d
    rax = t129;

    // 0x14206168c: and eax, r15d
    rax = t130;

    // 0x14206168f: neg ecx
    rcx = t131;

    // 0x142061691: lea esi, [rbx + rcx]
    rsi = t132;

    // 0x142061694: add esi, 0x6083b0
    rsi = t133;

    // 0x14206169a: and esi, r15d
    rsi = t134;

    // 0x14206169d: mov r11, rbx
    r11 = v5974;

    // 0x1420616a0: shr r11, 0x18
    r11 = t135;

    // 0x1420616a4: mov ebx, r11d
    rbx = t136;

    // 0x1420616a7: and ebx, r15d
    rbx = t137;

    // 0x1420616aa: mov r12, r10
    r12 = v6449;

    // 0x1420616ad: shr r12, 0x17
    r12 = t138;

    // 0x1420616b1: and r12d, 0x1349f4
    r12 = t139;

    // 0x1420616bc: seta cl
    rcx = t140;

    // 0x1420616c1: adc r11d, 0x9a4fa
    r11 = t141;

    // 0x1420616c8: mov edx, r11d
    rdx = t141;

    // 0x1420616cb: sub edx, r12d
    rdx = t142;

    // 0x1420616ce: sub edx, ecx
    rdx = t143;

    // 0x1420616d0: mov eax, edx
    rax = t143;

    // 0x1420616d2: shl rdx, 0x18
    rdx = t144;

    // 0x1420616d6: or rsi, rdx
    rsi = t145;

    // 0x1420616d9: and eax, r15d
    rax = t146;

    // 0x1420616dc: and r11d, r15d
    r11 = t147;

    // 0x1420616df: mov r15, r10
    r15 = v6449;

    // 0x1420616e2: shr r15, 0x30
    r15 = t148;

    // 0x1420616e6: shr r10, 0x2f
    r10 = t149;

    // 0x1420616ea: and r10d, 0x784e
    r10 = t150;

    // 0x1420616f3: or r12d, ecx
    r12 = t151;

    // 0x1420616f6: sete dl
    rdx = t152;

    // 0x1420616f9: and edx, ecx
    rdx = t153;

    // 0x142061700: seta cl
    rcx = t154;

    // 0x14206170d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3505;

    // 0x142061714: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4214;

    // 0x14206171f: or ecx, edx
    rcx = t155;

    // 0x142061721: or ecx, r10d
    rcx = t156;

    // 0x142061727: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x14206172e: mov r10, qword ptr [rbp - 0x90]
    r10 = v5948;

    // 0x14206173e: mov rax, qword ptr [rbp - 0x50]
    rax = v6172;

    // 0x14206174f: mov rax, qword ptr [rbp - 0x30]
    rax = v6350;

    // 0x14206175b: mov rax, qword ptr [rbp - 0x48]
    rax = v6386;

    // 0x142061767: adc r15w, 0
    r15 = t157;

    // 0x142061774: sub r15d, ecx
    r15 = t158;

    // 0x142061781: and rax, rsi
    rax = t159;

    // 0x142061784: add r15d, 0x3c27
    r15 = t160;

    // 0x14206178b: shl r15, 0x30
    r15 = t161;

    // 0x14206178f: or rax, r15
    rax = t162;

    // 0x142061792: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2967;

    // 0x142061796: sub rcx, rax
    rcx = t163;

    // 0x142061799: imul rcx, rdi
    rcx = v6898;

    // 0x14206179d: add rcx, rax
    rcx = t164;

    // 0x1420617b2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4473;

    // 0x1420617b9: sub rax, rcx
    rax = t165;

    // 0x1420617bc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4823;

    // 0x1420617c4: add rax, rcx
    rax = v6931;

    // 0x1420617c7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5854;

    // 0x1420617cb: sub rdx, rax
    rdx = t166;

    // 0x1420617d8: add rcx, rdx
    rcx = t167;

    // 0x1420617db: mov r11, qword ptr [rbp - 0x80]
    r11 = v6088;

    // 0x1420617e3: add rax, qword ptr [rbp - 0x78]
    rax = t168;

    // 0x1420617f1: add rdx, rax
    rdx = t169;

    // 0x1420617f4: add rdx, rcx
    rdx = v6991;

    // 0x142061809: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4637;

    // 0x14206180d: imul rax, rdx
    rax = t170;

    // 0x14206181b: imul rcx, rdx
    rcx = t171;

    // 0x142061829: lea rdx, [rcx + rdi]
    rdx = t172;

    // 0x142061831: sub rcx, rdx
    rcx = v7028;

    // 0x14206183e: add rsi, rcx
    rsi = t173;

    // 0x142061846: sub rcx, rsi
    rcx = v7040;

    // 0x142061853: add r8, rcx
    r8 = t174;

    // 0x14206185b: sub rcx, r8
    rcx = v7062;

    // 0x142061868: add r9, rcx
    r9 = t175;

    // 0x142061870: sub rcx, r9
    rcx = v7084;

    // 0x142061873: add rcx, rdi
    rcx = t176;

    // 0x14206187a: add rax, qword ptr [rbp - 0x68]
    rax = t177;

    // 0x14206187e: add rax, rdx
    rax = v7126;

    // 0x142061881: add rax, rsi
    rax = v7134;

    // 0x142061884: add rax, r8
    rax = v7142;

    // 0x142061887: add rax, r9
    rax = v7150;

    // 0x14206188a: add rax, rcx
    rax = v7158;

    // 0x142061897: add rcx, rax
    rcx = t178;

    // 0x14206189a: add rcx, r10
    rcx = t179;

    // 0x1420618a4: pop rbp
    rbp = v2057;

    // 0x14048a976: mov rsp, r12
    rsp = v6760;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6090;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6786;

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
    rsi = v6268;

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
    rax = v6810;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6823;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6439;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6910;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048a986: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t180;
    *(uint8_t*)0x7fff001fee4e = t181;
    *(uint8_t*)0x7fff001fee4d = t182;
    *(uint8_t*)0x7fff001fee4c = t183;
    *(uint8_t*)0x7fff001fee4b = t184;
    *(uint8_t*)0x7fff001fee4a = t185;
    *(uint8_t*)0x7fff001fee49 = t186;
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
    *(uint8_t*)0x7fff001fee77 = t187;
    *(uint8_t*)0x7fff001fee76 = t188;
    *(uint8_t*)0x7fff001fee75 = t189;
    *(uint8_t*)0x7fff001fee74 = t190;
    *(uint8_t*)0x7fff001fee73 = t191;
    *(uint8_t*)0x7fff001fee72 = t192;
    *(uint8_t*)0x7fff001fee71 = t193;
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
    *(uint8_t*)0x7fff001fee97 = t194;
    *(uint8_t*)0x7fff001fee96 = t195;
    *(uint8_t*)0x7fff001fee95 = t196;
    *(uint8_t*)0x7fff001fee94 = t197;
    *(uint8_t*)0x7fff001fee93 = t198;
    *(uint8_t*)0x7fff001fee92 = t199;
    *(uint8_t*)0x7fff001fee91 = t200;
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
    *(uint8_t*)0x7fff001feecf = t201;
    *(uint8_t*)0x7fff001feece = t202;
    *(uint8_t*)0x7fff001feecd = t203;
    *(uint8_t*)0x7fff001feecc = t204;
    *(uint8_t*)0x7fff001feecb = t205;
    *(uint8_t*)0x7fff001feeca = t206;
    *(uint8_t*)0x7fff001feec9 = t207;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t208;
    *(uint8_t*)0x7fff001fee26 = t209;
    *(uint8_t*)0x7fff001fee25 = t210;
    *(uint8_t*)0x7fff001fee24 = t211;
    *(uint8_t*)0x7fff001fee23 = t212;
    *(uint8_t*)0x7fff001fee22 = t213;
    *(uint8_t*)0x7fff001fee21 = t214;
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
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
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
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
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
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t250;
    *(uint8_t*)0x7fff001fef9e = t251;
    *(uint8_t*)0x7fff001fef9d = t252;
    *(uint8_t*)0x7fff001fef9c = t253;
    *(uint8_t*)0x7fff001fef9b = t254;
    *(uint8_t*)0x7fff001fef9a = t255;
    *(uint8_t*)0x7fff001fef99 = t256;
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
    *(uint8_t*)0x7fff001fefb7 = t257;
    *(uint8_t*)0x7fff001fefb6 = t258;
    *(uint8_t*)0x7fff001fefb5 = t259;
    *(uint8_t*)0x7fff001fefb4 = t260;
    *(uint8_t*)0x7fff001fefb3 = t261;
    *(uint8_t*)0x7fff001fefb2 = t262;
    *(uint8_t*)0x7fff001fefb1 = t263;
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

    // 0x14046372f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141584e44: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141584e52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141584e67: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x1a;
    *(uint8_t*)0x7fff001fefe6 = 0x37;
    *(uint8_t*)0x7fff001fefe5 = 0xd2;
    *(uint8_t*)0x7fff001fefe4 = 0x55;
    *(uint8_t*)0x7fff001fefe3 = 0xd1;
    *(uint8_t*)0x7fff001fefe2 = 0xf9;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142060b14: push rbp
    *(uint8_t*)0x7fff001fee37 = t236;
    *(uint8_t*)0x7fff001fee36 = t237;
    *(uint8_t*)0x7fff001fee35 = t238;
    *(uint8_t*)0x7fff001fee34 = t239;
    *(uint8_t*)0x7fff001fee33 = t240;
    *(uint8_t*)0x7fff001fee32 = t241;
    *(uint8_t*)0x7fff001fee31 = t242;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142060b23: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x8b;
    *(uint8_t*)0x7fff001fedbe = 0xf5;
    *(uint8_t*)0x7fff001fedbd = 0x59;
    *(uint8_t*)0x7fff001fedbc = 0xef;
    *(uint8_t*)0x7fff001fedbb = 0xd3;
    *(uint8_t*)0x7fff001fedba = 0xd3;
    *(uint8_t*)0x7fff001fedb9 = 0x8f;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x142060b2c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t264;
    *(uint8_t*)0x7fff001fedd6 = t265;
    *(uint8_t*)0x7fff001fedd5 = t266;
    *(uint8_t*)0x7fff001fedd4 = t267;
    *(uint8_t*)0x7fff001fedd3 = t268;
    *(uint8_t*)0x7fff001fedd2 = t269;
    *(uint8_t*)0x7fff001fedd1 = t270;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x142060b35: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t271;
    *(uint8_t*)0x7fff001fede6 = t272;
    *(uint8_t*)0x7fff001fede5 = t273;
    *(uint8_t*)0x7fff001fede4 = t274;
    *(uint8_t*)0x7fff001fede3 = t275;
    *(uint8_t*)0x7fff001fede2 = t276;
    *(uint8_t*)0x7fff001fede1 = t277;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x142060b41: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t278;
    *(uint8_t*)0x7fff001fed66 = t279;
    *(uint8_t*)0x7fff001fed65 = t280;
    *(uint8_t*)0x7fff001fed64 = t281;
    *(uint8_t*)0x7fff001fed63 = t282;
    *(uint8_t*)0x7fff001fed62 = t283;
    *(uint8_t*)0x7fff001fed61 = t284;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x142060b62: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2ebcd4ace0c311c5;

    // 0x142060b65: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142060b75: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2ebcd4ace0c311c6;

    // 0x142060bc1: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t285;
    *(uint8_t*)0x7fff001fedee = t286;
    *(uint8_t*)0x7fff001feded = t287;
    *(uint8_t*)0x7fff001fedec = t288;
    *(uint8_t*)0x7fff001fedeb = t289;
    *(uint8_t*)0x7fff001fedea = t290;
    *(uint8_t*)0x7fff001fede9 = t291;
    *(uint64_t*)0x7fff001fede8 = v2941;

    // 0x142060bcd: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t292;
    *(uint8_t*)0x7fff001fedde = t293;
    *(uint8_t*)0x7fff001feddd = t294;
    *(uint8_t*)0x7fff001feddc = t295;
    *(uint8_t*)0x7fff001feddb = t296;
    *(uint8_t*)0x7fff001fedda = t297;
    *(uint8_t*)0x7fff001fedd9 = t298;
    *(uint64_t*)0x7fff001fedd8 = v2954;

    // 0x142060bd9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t299;
    *(uint8_t*)0x7fff001fedc6 = t300;
    *(uint8_t*)0x7fff001fedc5 = t301;
    *(uint8_t*)0x7fff001fedc4 = t302;
    *(uint8_t*)0x7fff001fedc3 = t303;
    *(uint8_t*)0x7fff001fedc2 = t304;
    *(uint8_t*)0x7fff001fedc1 = t305;
    *(uint64_t*)0x7fff001fedc0 = v2967;

    // 0x142060be5: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x44;
    *(uint8_t*)0x7fff001fed5e = 0xbf;
    *(uint8_t*)0x7fff001fed5d = 0x85;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x11;
    *(uint8_t*)0x7fff001fed5a = 0xfa;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v2980;

    // 0x142060bec: mov qword ptr [rdi + rdx], r9
    *(uint8_t*)0x7fff001fed57 = t278;
    *(uint8_t*)0x7fff001fed56 = t279;
    *(uint8_t*)0x7fff001fed55 = t280;
    *(uint8_t*)0x7fff001fed54 = t281;
    *(uint8_t*)0x7fff001fed53 = t282;
    *(uint8_t*)0x7fff001fed52 = t283;
    *(uint8_t*)0x7fff001fed51 = t284;
    *(uint64_t*)0x7fff001fed50 = v2844;

    // 0x142060c11: mov qword ptr [rdi + rdx], r14
    *(uint8_t*)0x7fff001fed57 = t292;
    *(uint8_t*)0x7fff001fed56 = t293;
    *(uint8_t*)0x7fff001fed55 = t294;
    *(uint8_t*)0x7fff001fed54 = t295;
    *(uint8_t*)0x7fff001fed53 = t296;
    *(uint8_t*)0x7fff001fed52 = t297;
    *(uint8_t*)0x7fff001fed51 = t298;
    *(uint64_t*)0x7fff001fed50 = v2954;

    // 0x142060c36: mov qword ptr [rax + rdx], r11
    *(uint8_t*)0x7fff001fed57 = t285;
    *(uint8_t*)0x7fff001fed56 = t286;
    *(uint8_t*)0x7fff001fed55 = t287;
    *(uint8_t*)0x7fff001fed54 = t288;
    *(uint8_t*)0x7fff001fed53 = t289;
    *(uint8_t*)0x7fff001fed52 = t290;
    *(uint8_t*)0x7fff001fed51 = t291;
    *(uint64_t*)0x7fff001fed50 = v2941;

    // 0x142060c7a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x9a;
    *(uint8_t*)0x7fff001fed7e = 0x12;
    *(uint8_t*)0x7fff001fed7d = 0x16;
    *(uint8_t*)0x7fff001fed7c = 0xc4;
    *(uint8_t*)0x7fff001fed7b = 0xc2;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0x3;
    *(uint64_t*)0x7fff001fed78 = v3115;

    // 0x142060c88: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed50 = v3128;

    // 0x142060c9f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2933;

    // 0x142060cdb: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2892;

    // 0x142060cf9: cmp r13, r8
    *(bytes<0>*)<sym> = 0xd239c6e2e380928c;

    // 0x142060d00: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3296;

    // 0x142060d04: mov qword ptr [rdi + rdx], r11
    *(uint8_t*)0x7fff001fed57 = 0x9a;
    *(uint8_t*)0x7fff001fed56 = 0x12;
    *(uint8_t*)0x7fff001fed55 = 0x16;
    *(uint8_t*)0x7fff001fed54 = 0xc4;
    *(uint8_t*)0x7fff001fed53 = 0xc2;
    *(uint8_t*)0x7fff001fed52 = 0xab;
    *(uint8_t*)0x7fff001fed51 = 0x3;
    *(uint64_t*)0x7fff001fed50 = v3138;

    // 0x142060d3f: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8ec573141c27913c;

    // 0x142060d46: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x9a;
    *(uint8_t*)0x7fff001fed9e = 0x12;
    *(uint8_t*)0x7fff001fed9d = 0x16;
    *(uint8_t*)0x7fff001fed9c = 0xc4;
    *(uint8_t*)0x7fff001fed9b = 0xc2;
    *(uint8_t*)0x7fff001fed9a = 0xab;
    *(uint8_t*)0x7fff001fed99 = 0x3;
    *(uint64_t*)0x7fff001fed98 = v3386;

    // 0x142060d51: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3399;

    // 0x142060d9c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xce;
    *(uint8_t*)0x7fff001fed6e = 0xe8;
    *(uint8_t*)0x7fff001fed6d = 0x4;
    *(uint8_t*)0x7fff001fed6c = 0xa7;
    *(uint8_t*)0x7fff001fed6b = 0x8c;
    *(uint8_t*)0x7fff001fed6a = 0x4f;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v3505;

    // 0x142060da8: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2939;

    // 0x142060dce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3573;

    // 0x142060de6: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142060e3b: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142060e4a: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142060e50: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x1c8ba93;

    // 0x142060eac: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v3573;

    // 0x142060eb4: cmp rcx, r12
    *(bytes<0>*)<sym> = v3639;

    // 0x142060ed2: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142060edf: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142060ef1: cmp r8d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x1f73d63;

    // 0x142060f50: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0xc8;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint64_t*)0x7fff001fed90 = v4126;

    // 0x142060f78: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xb4;
    *(uint8_t*)0x7fff001fed86 = 0x73;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x7a;
    *(uint8_t*)0x7fff001fed83 = 0xc7;
    *(uint8_t*)0x7fff001fed82 = 0xc8;
    *(uint8_t*)0x7fff001fed81 = 0xba;
    *(uint64_t*)0x7fff001fed80 = v4214;

    // 0x142061059: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t306;
    *(uint8_t*)0x7fff001fed8e = t307;
    *(uint8_t*)0x7fff001fed8d = t308;
    *(uint8_t*)0x7fff001fed8c = t309;
    *(uint8_t*)0x7fff001fed8b = t310;
    *(uint8_t*)0x7fff001fed8a = t311;
    *(uint8_t*)0x7fff001fed89 = t312;
    *(uint64_t*)0x7fff001fed88 = v4473;

    // 0x1420610b1: cmp r9, rax
    *(bytes<0>*)<sym> = t313;

    // 0x1420610df: and r10d, esi
    *(bytes<0>*)<sym> = t314;

    // 0x1420610e2: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t315;
    *(uint8_t*)0x7fff001fee0e = t316;
    *(uint8_t*)0x7fff001fee0d = t317;
    *(uint8_t*)0x7fff001fee0c = t318;
    *(uint8_t*)0x7fff001fee0b = t319;
    *(uint8_t*)0x7fff001fee0a = t320;
    *(uint8_t*)0x7fff001fee09 = t321;
    *(uint64_t*)0x7fff001fee08 = v4637;

    // 0x14206117f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4823;

    // 0x1420611cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7dfe73f949d3c7db;

    // 0x1420611df: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4932;

    // 0x14206131d: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x1a;
    *(uint8_t*)0x7fff001fedae = 0x37;
    *(uint8_t*)0x7fff001fedad = 0xd2;
    *(uint8_t*)0x7fff001fedac = 0x55;
    *(uint8_t*)0x7fff001fedab = 0xd1;
    *(uint8_t*)0x7fff001fedaa = 0xf9;
    *(uint8_t*)0x7fff001feda9 = 0x34;
    *(uint64_t*)0x7fff001feda8 = v2859;

    // 0x142061337: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5343;

    // 0x14206145b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5687;

    // 0x1420614a6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa6ab8c58e4d7bfde;

    // 0x1420614ea: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x91;
    *(uint8_t*)0x7fff001fedf6 = 0xb;
    *(uint8_t*)0x7fff001fedf5 = 0x70;
    *(uint8_t*)0x7fff001fedf4 = 0x50;
    *(uint8_t*)0x7fff001fedf3 = 0x4;
    *(uint8_t*)0x7fff001fedf2 = 0x32;
    *(uint8_t*)0x7fff001fedf1 = 0xf4;
    *(uint64_t*)0x7fff001fedf0 = v5854;

    // 0x142061528: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t322;
    *(uint8_t*)0x7fff001feda6 = t323;
    *(uint8_t*)0x7fff001feda5 = t324;
    *(uint8_t*)0x7fff001feda4 = t325;
    *(uint8_t*)0x7fff001feda3 = t326;
    *(uint8_t*)0x7fff001feda2 = t327;
    *(uint8_t*)0x7fff001feda1 = t328;
    *(uint64_t*)0x7fff001feda0 = v5948;

    // 0x14206154c: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5967;

    // 0x1420615be: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t329;
    *(uint8_t*)0x7fff001fede6 = t330;
    *(uint8_t*)0x7fff001fede5 = t331;
    *(uint8_t*)0x7fff001fede4 = t332;
    *(uint8_t*)0x7fff001fede3 = t333;
    *(uint8_t*)0x7fff001fede2 = t334;
    *(uint8_t*)0x7fff001fede1 = t335;
    *(uint64_t*)0x7fff001fede0 = v6172;

    // 0x1420615f1: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6088;

    // 0x14206162e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v6350;

    // 0x142061632: mov eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t343;

    // 0x142061642: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v6386;

    // 0x142061677: mov edx, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x14206167a: and edx, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x142061682: mov ecx, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x142061685: and ecx, eax
    *(bytes<0>*)<sym> = t353;

    // 0x142061687: add ecx, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x142061689: add eax, r10d
    *(bytes<0>*)<sym> = t355;

    // 0x14206168c: and eax, r15d
    *(bytes<0>*)<sym> = t356;

    // 0x14206168f: neg ecx
    *(bytes<0>*)<sym> = t357;

    // 0x142061691: lea esi, [rbx + rcx]
    *(bytes<0>*)<sym> = t358;

    // 0x142061694: add esi, 0x6083b0
    *(bytes<0>*)<sym> = t359;

    // 0x14206169a: and esi, r15d
    *(bytes<0>*)<sym> = t360;

    // 0x1420616a4: mov ebx, r11d
    *(bytes<0>*)<sym> = t361;

    // 0x1420616a7: and ebx, r15d
    *(bytes<0>*)<sym> = t362;

    // 0x1420616b1: and r12d, 0x1349f4
    *(bytes<0>*)<sym> = t363;

    // 0x1420616ba: cmp esi, eax
    *(bytes<0>*)<sym> = t364;

    // 0x1420616bf: cmp eax, edx
    *(bytes<0>*)<sym> = t365;

    // 0x1420616c1: adc r11d, 0x9a4fa
    *(bytes<0>*)<sym> = t366;

    // 0x1420616cb: sub edx, r12d
    *(bytes<0>*)<sym> = t367;

    // 0x1420616ce: sub edx, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x1420616d9: and eax, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x1420616dc: and r11d, r15d
    *(bytes<0>*)<sym> = t370;

    // 0x1420616ea: and r10d, 0x784e
    *(bytes<0>*)<sym> = t371;

    // 0x1420616f3: or r12d, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1420616f9: and edx, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x1420616fd: cmp eax, r11d
    *(bytes<0>*)<sym> = t374;

    // 0x14206171b: mov qword ptr [rax + r12], r14
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6723;

    // 0x14206171f: or ecx, edx
    *(bytes<0>*)<sym> = t375;

    // 0x142061721: or ecx, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x142061724: cmp r11d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x142061735: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t378;
    *(uint8_t*)0x7fff001fee46 = t379;
    *(uint8_t*)0x7fff001fee45 = t380;
    *(uint8_t*)0x7fff001fee44 = t381;
    *(uint8_t*)0x7fff001fee43 = t382;
    *(uint8_t*)0x7fff001fee42 = t383;
    *(uint8_t*)0x7fff001fee41 = t384;
    *(uint64_t*)0x7fff001fee40 = v6762;

    // 0x142061739: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v6090;

    // 0x142061742: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v6786;

    // 0x142061747: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t399;
    *(uint8_t*)0x7fff001feece = t400;
    *(uint8_t*)0x7fff001feecd = t401;
    *(uint8_t*)0x7fff001feecc = t402;
    *(uint8_t*)0x7fff001feecb = t403;
    *(uint8_t*)0x7fff001feeca = t404;
    *(uint8_t*)0x7fff001feec9 = t405;
    *(uint64_t*)0x7fff001feec8 = v6268;

    // 0x142061753: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t406;
    *(uint8_t*)0x7fff001fef36 = t407;
    *(uint8_t*)0x7fff001fef35 = t408;
    *(uint8_t*)0x7fff001fef34 = t409;
    *(uint8_t*)0x7fff001fef33 = t410;
    *(uint8_t*)0x7fff001fef32 = t411;
    *(uint8_t*)0x7fff001fef31 = t412;
    *(uint64_t*)0x7fff001fef30 = v6810;

    // 0x14206175f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t413;
    *(uint8_t*)0x7fff001fef96 = t414;
    *(uint8_t*)0x7fff001fef95 = t415;
    *(uint8_t*)0x7fff001fef94 = t416;
    *(uint8_t*)0x7fff001fef93 = t417;
    *(uint8_t*)0x7fff001fef92 = t418;
    *(uint8_t*)0x7fff001fef91 = t419;
    *(uint64_t*)0x7fff001fef90 = v6823;

    // 0x14206176c: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t420;
    *(uint8_t*)0x7fff001fef9e = t421;
    *(uint8_t*)0x7fff001fef9d = t422;
    *(uint8_t*)0x7fff001fef9c = t423;
    *(uint8_t*)0x7fff001fef9b = t424;
    *(uint8_t*)0x7fff001fef9a = t425;
    *(uint8_t*)0x7fff001fef99 = t426;
    *(uint64_t*)0x7fff001fef98 = v6439;

    // 0x142061774: sub r15d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x142061784: add r15d, 0x3c27
    *(bytes<0>*)<sym> = t428;

    // 0x1420617a0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
    *(uint64_t*)0x7fff001fefb0 = v6910;

    // 0x1420617f7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t436;
    *(uint8_t*)0x7fff001fefde = t437;
    *(uint8_t*)0x7fff001fefdd = t438;
    *(uint8_t*)0x7fff001fefdc = t439;
    *(uint8_t*)0x7fff001fefdb = t440;
    *(uint8_t*)0x7fff001fefda = t441;
    *(uint8_t*)0x7fff001fefd9 = t442;
    *(uint64_t*)0x7fff001fefd8 = v6999;

    // 0x14048a979: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x14048a97e;

    // 0x14048a986: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x14048a98a;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t443;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t443;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t444;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t444;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t445;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t445;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t446;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t446;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t447;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t447;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t448;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t448;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t449;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t449;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t450;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t450;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t451;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t452;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t453;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t454;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t455;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t456;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t457;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t458;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t459;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t460;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t461;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t462;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t463;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t464;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t465;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t466;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t467;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t468;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t469;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t470;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t471;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t472;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t473;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t474;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t475;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t476;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t477;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t478;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t479;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t480;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t481;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t482;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t483;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t484;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t485;
```
