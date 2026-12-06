# Devirtualized pseudocode — chain driver_1403da0b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403da0b6` |
| seed | `0x8ad31abc8a05e8b` |
| insns_emulated | `3332` |
| expected_insns | `950` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801dd040c471c351` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 887 |
| raw mem_writes | 5896 |
| stmts after lifting | 2227 |
| constant-only writes before fold | 1216 |
| constant-only writes after fold  | 1216 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 655 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.80 |

## Final register state (meta.final_regs)

```
   rax = 0x801dd040c471b131
   rcx = 0x0
   rdx = 0x200
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x801dd040c471c353
```

## CSE common sub-expressions

```
    t1 = -(v3537)
    t2 = (v3614 + v3595)
    t3 = (v3639 * v3637)
    t4 = (v3652 + v2729)
    t5 = (v3732 - v3635)
    t6 = (v3747 + v3739)
    t7 = (v4653 ^ v4651)
    t8 = (v4655 * v4651)
    t9 = (v4666 >> 0x3c)
   t10 = (v4675 >> 0x20)
   t11 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t12 = (v4684 ^ v4662)
   t13 = (v4711 * v4651)
   t14 = (v4724 ^ v4722)
   t15 = (v4726 * v4722)
   t16 = (v4737 >> 0x3c)
   t17 = (v4746 >> 0x20)
   t18 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t19 = (v4755 ^ v4733)
   t20 = (v4762 * v4722)
   t21 = (v4769 ^ v4718)
   t22 = (v4780 ^ v4773)
   t23 = (v4804 ^ v4802)
   t24 = (v4806 * v4802)
   t25 = (v4817 >> 0x3c)
   t26 = (v4826 >> 0x20)
   t27 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t28 = (v4835 ^ v4813)
   t29 = (v4842 * v4802)
   t30 = (v4849 ^ v4718)
   t31 = (v4860 ^ v4853)
   t32 = (v4934 | v4869)
   t33 = concat(0x0, ((v4941 == 1) ? 0x1 : 0x0))
   t34 = (v4947 ^ v4945)
   t35 = (v4949 * v4945)
   t36 = (v4960 >> 0x3c)
   t37 = (v4969 >> 0x20)
   t38 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t39 = (v4978 ^ v4956)
   t40 = (v4985 * v4945)
   t41 = concat(0x0, (0x1 & ((v4941 == 1) ? 0x1 : 0x0)))
   t42 = (v4992 ^ v4718)
   t43 = (v5012 ^ v5005)
   t44 = concat(0x0, ((v5026 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5044)
   t46 = (v4387 ^ v5047)
   t47 = (v5049 * v5047)
   t48 = (v5060 >> 0x3c)
   t49 = (v5069 >> 0x20)
   t50 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t51 = zext<?>(v5085)
   t52 = (v5078 ^ v5056)
   t53 = (v5093 * v5047)
   t54 = (v5100 ^ v4718)
   t55 = (v5130 - v5122)
   t56 = (v5140 + v5132)
   t57 = (v5142 * v5086)
   t58 = (v5150 + v5122)
   t59 = (v5360 - v5154)
   t60 = (v5535 - v5154)
   t61 = (v5558 + v5550)
   t62 = (v5572 ^ v5568)
   t63 = (v5574 * v5568)
   t64 = (v5585 >> 0x3c)
   t65 = (v5594 >> 0x20)
   t66 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
   t67 = (v5603 ^ v5581)
   t68 = (v5619 ^ v5617)
   t69 = (v5621 * v5617)
   t70 = (v5632 >> 0x3c)
   t71 = (v5641 >> 0x20)
   t72 = (v5643 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
   t73 = (v5610 * v5568)
   t74 = (v5650 ^ v5628)
   t75 = (v5661 * v5617)
   t76 = (v5668 ^ v5657)
   t77 = (v5681 ^ v5679)
   t78 = (v5685 * v5679)
   t79 = (v5696 >> 0x3c)
   t80 = (v5705 >> 0x20)
   t81 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t82 = (v5721 ^ v5672)
   t83 = (v5714 ^ v5692)
   t84 = (v5730 * v5679)
   t85 = (v5737 ^ v5657)
   t86 = (v5748 ^ v5741)
   t87 = (v5795 - v5787)
   t88 = (v5750 | v5723)
   t89 = concat(0xb40d7e, ((v5827 == 1) ? 0x1 : 0x0))
   t90 = (v5840 ^ v5838)
   t91 = (v5842 * v5838)
   t92 = (v5853 >> 0x3c)
   t93 = (v5862 >> 0x20)
   t94 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
   t95 = (v5871 ^ v5849)
   t96 = (v5878 * v5838)
   t97 = (v5885 ^ v5657)
   t98 = concat(0x0, ((v5904 == 1) ? 0x1 : 0x0))
   t99 = (v5923 ^ v5921)
  t100 = (v5925 * v5921)
  t101 = (v5936 >> 0x3c)
  t102 = (v5945 >> 0x20)
  t103 = (v5947 >> (zext<64>(extract<7:0>(v5938)) & 0x3f))
  t104 = (v5954 ^ v5932)
  t105 = (v5961 * v5921)
  t106 = (v5968 ^ v5657)
  t107 = (v5972 - v5154)
  t108 = (v6011 + v6003)
  t109 = (v5787 + v4322)
  t110 = (v6037 + v6029)
  t111 = (v6095 + v4348)
  t112 = -(v6107)
  t113 = (v6121 - v6107)
  t114 = (v6087 + v6107)
  t115 = (v6150 * v6113)
  t116 = (v6123 - v6152)
  t117 = (v6113 - v6152)
  t118 = (v6131 + v6152)
  t119 = -(v6262)
  t120 = (v6272 | v6105)
  t121 = (v6264 * v6274)
  t122 = (v6327 - v6262)
  t123 = (v6329 - v6292)
  t124 = (v6262 + v6351)
  t125 = -(v6351)
  t126 = (v6420 | v4862)
  t127 = (v6422 | v4782)
  t128 = concat(extract<63:8>(v6471), ((v6476 == 0) ? 0x1 : 0x0))
  t129 = concat(0x0, ((v6476 == 0) ? 0x1 : 0x0))
  t130 = zext<?>(v6527)
  t131 = (v6571 - v6309)
  t132 = (v6573 - v6298)
  t133 = (v6591 + v6589)
  t134 = (v6624 + v6319)
  t135 = (v6651 - v6658)
  t136 = (v6668 + v6660)
  t137 = (v6670 * v6274)
  t138 = (v6684 - v6658)
  t139 = (v6691 - v6678)
  t140 = (v6707 + v6699)
  t141 = (v6726 - v6719)
  t142 = (v6749 + v6728)
  t143 = (v6772 * v6751)
  t144 = (v6794 - v6779)
  t145 = (v6810 + v6802)
  t146 = (v6875 * v6770)
  t147 = (v6865 - v6883)
  t148 = (v6895 + v6887)
  t149 = (v6916 | v6770)
  t150 = (v6929 | v6920)
  t151 = (v6936 | v6943)
  t152 = (v6952 | v6909)
  t153 = (v6984 | v6770)
  t154 = (v7005 * v6998)
  t155 = (v7011 + v7007)
  t156 = (v7013 * v3086)
  t157 = (v6658 + v7038)
  t158 = -(v7038)
  t159 = (v7156 * v6274)
  t160 = -(v7164)
  t161 = (v7105 | v7219)
  t162 = (v7235 * v7228)
  t163 = (v7241 + v7237)
  t164 = (v7243 * v4374)
  t165 = (v7268 * v7270)
  t166 = (v7280 * v7270)
  t167 = (v7293 * v7287)
  t168 = (v7300 + v7272)
  t169 = (v7287 * v7266)
  t170 = (v7321 + v3656)
  t171 = (v6751 - v7356)
  t172 = (v7356 + v6719)
  t173 = (v7398 + v7396)
  t174 = (v7437 + v7429)
  t175 = (v7439 * v7219)
  t176 = (v7461 + v7447)
  t177 = (v7496 + v7488)
  t178 = (v7518 + v7510)
  t179 = (v7532 + v6883)
  t180 = (v7572 + v7564)
  t181 = (v7574 + v6062)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v3537)
  t267 = extract<55:48>(v3537)
  t268 = extract<47:40>(v3537)
  t269 = extract<39:32>(v3537)
  t270 = extract<31:24>(v3537)
  t271 = extract<23:16>(v3537)
  t272 = extract<15:8>(v3537)
  t273 = extract<63:56>(v3595)
  t274 = extract<55:48>(v3595)
  t275 = extract<47:40>(v3595)
  t276 = extract<39:32>(v3595)
  t277 = extract<31:24>(v3595)
  t278 = extract<23:16>(v3595)
  t279 = extract<15:8>(v3595)
  t280 = extract<63:56>(v3616)
  t281 = extract<55:48>(v3616)
  t282 = extract<47:40>(v3616)
  t283 = extract<39:32>(v3616)
  t284 = extract<31:24>(v3616)
  t285 = extract<23:16>(v3616)
  t286 = extract<15:8>(v3616)
  t287 = extract<63:56>(v3635)
  t288 = extract<55:48>(v3635)
  t289 = extract<47:40>(v3635)
  t290 = extract<39:32>(v3635)
  t291 = extract<31:24>(v3635)
  t292 = extract<23:16>(v3635)
  t293 = extract<15:8>(v3635)
  t294 = extract<63:56>(v3656)
  t295 = extract<55:48>(v3656)
  t296 = extract<47:40>(v3656)
  t297 = extract<39:32>(v3656)
  t298 = extract<31:24>(v3656)
  t299 = extract<23:16>(v3656)
  t300 = extract<15:8>(v3656)
  t301 = extract<63:56>(v4189)
  t302 = extract<55:48>(v4189)
  t303 = extract<47:40>(v4189)
  t304 = extract<39:32>(v4189)
  t305 = extract<31:24>(v4189)
  t306 = extract<23:16>(v4189)
  t307 = extract<15:8>(v4189)
  t308 = extract<63:56>(v4335)
  t309 = extract<55:48>(v4335)
  t310 = extract<47:40>(v4335)
  t311 = extract<39:32>(v4335)
  t312 = extract<31:24>(v4335)
  t313 = extract<23:16>(v4335)
  t314 = extract<15:8>(v4335)
  t315 = extract<63:56>(v4348)
  t316 = extract<55:48>(v4348)
  t317 = extract<47:40>(v4348)
  t318 = extract<39:32>(v4348)
  t319 = extract<31:24>(v4348)
  t320 = extract<23:16>(v4348)
  t321 = extract<15:8>(v4348)
  t322 = extract<63:56>(v4361)
  t323 = extract<55:48>(v4361)
  t324 = extract<47:40>(v4361)
  t325 = extract<39:32>(v4361)
  t326 = extract<31:24>(v4361)
  t327 = extract<23:16>(v4361)
  t328 = extract<15:8>(v4361)
  t329 = extract<63:56>(v4374)
  t330 = extract<55:48>(v4374)
  t331 = extract<47:40>(v4374)
  t332 = extract<39:32>(v4374)
  t333 = extract<31:24>(v4374)
  t334 = extract<23:16>(v4374)
  t335 = extract<15:8>(v4374)
  t336 = extract<63:56>(v4389)
  t337 = extract<55:48>(v4389)
  t338 = extract<47:40>(v4389)
  t339 = extract<39:32>(v4389)
  t340 = extract<31:24>(v4389)
  t341 = extract<23:16>(v4389)
  t342 = extract<15:8>(v4389)
  t343 = extract<63:56>(v4437)
  t344 = extract<55:48>(v4437)
  t345 = extract<47:40>(v4437)
  t346 = extract<39:32>(v4437)
  t347 = extract<31:24>(v4437)
  t348 = extract<23:16>(v4437)
  t349 = extract<15:8>(v4437)
  t350 = extract<63:56>(v4782)
  t351 = extract<55:48>(v4782)
  t352 = extract<47:40>(v4782)
  t353 = extract<39:32>(v4782)
  t354 = extract<31:24>(v4782)
  t355 = extract<23:16>(v4782)
  t356 = extract<15:8>(v4782)
  t357 = extract<63:56>(v4862)
  t358 = extract<55:48>(v4862)
  t359 = extract<47:40>(v4862)
  t360 = extract<39:32>(v4862)
  t361 = extract<31:24>(v4862)
  t362 = extract<23:16>(v4862)
  t363 = extract<15:8>(v4862)
  t364 = extract<63:56>(v5021)
  t365 = extract<55:48>(v5021)
  t366 = extract<47:40>(v5021)
  t367 = extract<39:32>(v5021)
  t368 = extract<31:24>(v5021)
  t369 = extract<23:16>(v5021)
  t370 = extract<15:8>(v5021)
  t371 = (0x1 & ((v4941 == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v5043)
  t373 = (extract<31:0>(v5041) & v5044)
  t374 = extract<63:56>(v5104)
  t375 = extract<55:48>(v5104)
  t376 = extract<47:40>(v5104)
  t377 = extract<39:32>(v5104)
  t378 = extract<31:24>(v5104)
  t379 = extract<23:16>(v5104)
  t380 = extract<15:8>(v5104)
  t381 = (v5889 - v5896)
  t382 = extract<63:56>(v6062)
  t383 = extract<55:48>(v6062)
  t384 = extract<47:40>(v6062)
  t385 = extract<39:32>(v6062)
  t386 = extract<31:24>(v6062)
  t387 = extract<23:16>(v6062)
  t388 = extract<15:8>(v6062)
  t389 = extract<63:56>(v5086)
  t390 = extract<55:48>(v5086)
  t391 = extract<47:40>(v5086)
  t392 = extract<39:32>(v5086)
  t393 = extract<31:24>(v5085)
  t394 = extract<23:16>(v5085)
  t395 = extract<15:8>(v5085)
  t396 = extract<63:56>(v6274)
  t397 = extract<55:48>(v6274)
  t398 = extract<47:40>(v6274)
  t399 = extract<39:32>(v6274)
  t400 = extract<31:24>(v6274)
  t401 = extract<23:16>(v6274)
  t402 = extract<15:8>(v6274)
  t403 = extract<63:56>(v6480)
  t404 = extract<55:48>(v6480)
  t405 = extract<47:40>(v6480)
  t406 = extract<39:32>(v6480)
  t407 = extract<31:24>(v6480)
  t408 = extract<23:16>(v6480)
  t409 = extract<15:8>(v6480)
  t410 = extract<63:56>(v6231)
  t411 = extract<55:48>(v6231)
  t412 = extract<47:40>(v6231)
  t413 = extract<39:32>(v6231)
  t414 = extract<31:24>(v6231)
  t415 = extract<23:16>(v6231)
  t416 = extract<15:8>(v6231)
  t417 = extract<63:56>(v6392)
  t418 = extract<55:48>(v6392)
  t419 = extract<47:40>(v6392)
  t420 = extract<39:32>(v6392)
  t421 = extract<31:24>(v6392)
  t422 = extract<23:16>(v6392)
  t423 = extract<15:8>(v6392)
  t424 = ((v6476 == 0) ? 0x1 : 0x0)
  t425 = zext<?>(v6526)
  t426 = extract<63:56>(v6628)
  t427 = extract<55:48>(v6628)
  t428 = extract<47:40>(v6628)
  t429 = extract<39:32>(v6628)
  t430 = extract<31:24>(v6628)
  t431 = extract<23:16>(v6628)
  t432 = extract<15:8>(v6628)
  t433 = extract<63:56>(v6779)
  t434 = extract<55:48>(v6779)
  t435 = extract<47:40>(v6779)
  t436 = extract<39:32>(v6779)
  t437 = extract<31:24>(v6779)
  t438 = extract<23:16>(v6779)
  t439 = extract<15:8>(v6779)
  t440 = extract<63:56>(v6959)
  t441 = extract<55:48>(v6959)
  t442 = extract<47:40>(v6959)
  t443 = extract<39:32>(v6959)
  t444 = extract<31:24>(v6959)
  t445 = extract<23:16>(v6959)
  t446 = extract<15:8>(v6959)
  t447 = extract<63:56>(v7021)
  t448 = extract<55:48>(v7021)
  t449 = extract<47:40>(v7021)
  t450 = extract<39:32>(v7021)
  t451 = extract<31:24>(v7021)
  t452 = extract<23:16>(v7021)
  t453 = extract<15:8>(v7021)
  t454 = extract<63:56>(v7066)
  t455 = extract<55:48>(v7066)
  t456 = extract<47:40>(v7066)
  t457 = extract<39:32>(v7066)
  t458 = extract<31:24>(v7066)
  t459 = extract<23:16>(v7066)
  t460 = extract<15:8>(v7066)
  t461 = extract<63:56>(v7200)
  t462 = extract<55:48>(v7200)
  t463 = extract<47:40>(v7200)
  t464 = extract<39:32>(v7200)
  t465 = extract<31:24>(v7200)
  t466 = extract<23:16>(v7200)
  t467 = extract<15:8>(v7200)
  t468 = extract<63:56>(v7251)
  t469 = extract<55:48>(v7251)
  t470 = extract<47:40>(v7251)
  t471 = extract<39:32>(v7251)
  t472 = extract<31:24>(v7251)
  t473 = extract<23:16>(v7251)
  t474 = extract<15:8>(v7251)
  t475 = extract<63:56>(v7337)
  t476 = extract<55:48>(v7337)
  t477 = extract<47:40>(v7337)
  t478 = extract<39:32>(v7337)
  t479 = extract<31:24>(v7337)
  t480 = extract<23:16>(v7337)
  t481 = extract<15:8>(v7337)
  t482 = extract<63:56>(v7408)
  t483 = extract<55:48>(v7408)
  t484 = extract<47:40>(v7408)
  t485 = extract<39:32>(v7408)
  t486 = extract<31:24>(v7408)
  t487 = extract<23:16>(v7408)
  t488 = extract<15:8>(v7408)
  t489 = extract<63:56>(v7469)
  t490 = extract<55:48>(v7469)
  t491 = extract<47:40>(v7469)
  t492 = extract<39:32>(v7469)
  t493 = extract<31:24>(v7469)
  t494 = extract<23:16>(v7469)
  t495 = extract<15:8>(v7469)
  t496 = extract<7:0>(v7650)
  t497 = (0x2 * extract<7:0>(v7650))
  t498 = (0x3 * extract<7:0>(v7650))
  t499 = (0x4 * extract<7:0>(v7650))
  t500 = (0x5 * extract<7:0>(v7650))
  t501 = (0x6 * extract<7:0>(v7650))
  t502 = (0x7 * extract<7:0>(v7650))
  t503 = (0x8 * extract<7:0>(v7650))
  t504 = (0x9 * extract<7:0>(v7650))
  t505 = (0xa * extract<7:0>(v7650))
  t506 = (0xb * extract<7:0>(v7650))
  t507 = (0xc * extract<7:0>(v7650))
  t508 = (0xd * extract<7:0>(v7650))
  t509 = (0xe * extract<7:0>(v7650))
  t510 = (0xf * extract<7:0>(v7650))
  t511 = (0x10 * extract<7:0>(v7650))
  t512 = (0x11 * extract<7:0>(v7650))
  t513 = (0x12 * extract<7:0>(v7650))
  t514 = (0x13 * extract<7:0>(v7650))
  t515 = (0x14 * extract<7:0>(v7650))
  t516 = (0x15 * extract<7:0>(v7650))
  t517 = (0x16 * extract<7:0>(v7650))
  t518 = (0x17 * extract<7:0>(v7650))
  t519 = (0x18 * extract<7:0>(v7650))
  t520 = (0x19 * extract<7:0>(v7650))
  t521 = (0x1a * extract<7:0>(v7650))
  t522 = (0x1b * extract<7:0>(v7650))
  t523 = (0x1c * extract<7:0>(v7650))
  t524 = (0x1d * extract<7:0>(v7650))
  t525 = (0x1e * extract<7:0>(v7650))
  t526 = (0x1f * extract<7:0>(v7650))
  t527 = (0x20 * extract<7:0>(v7650))
  t528 = (0x21 * extract<7:0>(v7650))
  t529 = (0x22 * extract<7:0>(v7650))
  t530 = (0x23 * extract<7:0>(v7650))
  t531 = (0x24 * extract<7:0>(v7650))
  t532 = (0x25 * extract<7:0>(v7650))
  t533 = (0x26 * extract<7:0>(v7650))
  t534 = (0x27 * extract<7:0>(v7650))
  t535 = (0x28 * extract<7:0>(v7650))
  t536 = (0x29 * extract<7:0>(v7650))
  t537 = (0x2a * extract<7:0>(v7650))
  t538 = (0x2b * extract<7:0>(v7650))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015b16b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fcd614: mov rbp, rsp
    rbp = v2783;

    // 0x140fcd61e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140fcd626: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x140fcd665: mov rdi, rsi
    rdi = v2865;

    // 0x140fcd683: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140fcd69e: mov r14, rsi
    r14 = v2929;

    // 0x140fcd6af: mov r15, r11
    r15 = v2944;

    // 0x140fcd6b5: mov rax, r15
    rax = v2948;

    // 0x140fcd6c8: or r14, rdi
    r14 = v2867;

    // 0x140fcd6d6: mov rdi, rdx
    rdi = v2805;

    // 0x140fcd6d9: add r8, rcx
    r8 = v2998;

    // 0x140fcd6f7: mov rsi, r13
    rsi = v2910;

    // 0x140fcd6fa: xor rsi, rdx
    rsi = v3036;

    // 0x140fcd701: mov rcx, rsi
    rcx = v3047;

    // 0x140fcd708: mov r14, rsi
    r14 = v3047;

    // 0x140fcd71f: mov rbx, rdi
    rbx = v3006;

    // 0x140fcd73a: mov rdi, r13
    rdi = v2910;

    // 0x140fcd73d: xor rdi, rsi
    rdi = v3118;

    // 0x140fcd744: mov rcx, rdi
    rcx = v3129;

    // 0x140fcd74b: mov rax, rdi
    rax = v3129;

    // 0x140fcd75f: mov r9, r13
    r9 = v2910;

    // 0x140fcd769: xor r9, r8
    r9 = v3158;

    // 0x140fcd770: mov rcx, r9
    rcx = v3180;

    // 0x140fcd777: mov rdx, r9
    rdx = v3180;

    // 0x140fcd799: mov rdi, r13
    rdi = v2910;

    // 0x140fcd79c: xor rdi, rsi
    rdi = v3231;

    // 0x140fcd7a3: mov rcx, rdi
    rcx = v3242;

    // 0x140fcd7aa: mov r8, rdi
    r8 = v3242;

    // 0x140fcd826: mov rdi, rbx
    rdi = v3086;

    // 0x140fcd850: mov r8, qword ptr [rbp - 8]
    r8 = v2897;

    // 0x140fcd854: imul rcx, r8
    rcx = v3474;

    // 0x140fcd878: mov r9, qword ptr [rbp - 0x28]
    r9 = v2865;

    // 0x140fcd880: add r14, rcx
    r14 = v3484;

    // 0x140fcd883: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fcd896: mov rdx, rsi
    rdx = v3427;

    // 0x140fcd8b6: sub rcx, rax
    rcx = t1;

    // 0x140fcd8c0: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140fcd8c8: add rax, rcx
    rax = t2;

    // 0x140fcd8cf: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fcd8e1: mov rax, rcx
    rax = v3635;

    // 0x140fcd8eb: imul rax, rdx
    rax = t3;

    // 0x140fcd8ef: add rax, qword ptr [r12 + 0x198]
    rax = t4;

    // 0x140fcd90c: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140fcd93e: sub rax, rcx
    rax = t5;

    // 0x140fcd94b: add r13, rax
    r13 = t6;

    // 0x140fcd97e: add rcx, rax
    rcx = v3810;

    // 0x140fcd994: mov rax, qword ptr [rbp - 0x68]
    rax = v2835;

    // 0x140fcd998: or rax, rdx
    rax = v3858;

    // 0x140fcd99b: imul rax, r11
    rax = v3850;

    // 0x140fcd9d3: imul rcx, r8
    rcx = v3901;

    // 0x140fcd9eb: mov r12, r9
    r12 = v3523;

    // 0x140fcd9ee: add r15, rcx
    r15 = v3926;

    // 0x140fcd9f6: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2910;

    // 0x140fcd9fd: mov rax, r11
    rax = v3964;

    // 0x140fcda03: mov rcx, r11
    rcx = v3964;

    // 0x140fcda14: mov rsi, rdx
    rsi = v3991;

    // 0x140fcda26: add rsi, rdi
    rsi = v4004;

    // 0x140fcda30: mov rdi, r10
    rdi = v4027;

    // 0x140fcda37: add rdi, rsi
    rdi = v4019;

    // 0x140fcda42: add rbx, rbx
    rbx = v4050;

    // 0x140fcda4f: lea r9, [rdi + r8]
    r9 = v4065;

    // 0x140fcda53: mov r8, r9
    r8 = v4067;

    // 0x140fcda56: sub r9, rbx
    r9 = v4067;

    // 0x140fcda91: mov rax, qword ptr [rbp - 0x18]
    rax = v3717;

    // 0x140fcda9d: add r13, qword ptr [rbp - 0xd0]
    r13 = v3635;

    // 0x140fcdaa8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x140fcdaec: mov r8, rbx
    r8 = v4267;

    // 0x140fcdafc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x140fcdb03: mov r11, qword ptr [rdx]
    r11 = v2710;

    // 0x140fcdb0a: mov r11, qword ptr [rdx + 0x30]
    r11 = v2050;

    // 0x140fcdb15: mov r11, qword ptr [rdx + 0x50]
    r11 = v2054;

    // 0x140fcdb1d: mov r11, qword ptr [rdx + 0xe8]
    r11 = v2051;

    // 0x140fcdb2b: mov r11, qword ptr [rdx + 0xf8]
    r11 = v2053;

    // 0x140fcdb39: mov r11, qword ptr [rdx + 0x158]
    r11 = v2059;

    // 0x140fcdb40: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x140fcdb58: mov r13, qword ptr [rbp - 0x30]
    r13 = v3008;

    // 0x140fcdb5c: mov r12, qword ptr [rbp - 0x38]
    r12 = v3088;

    // 0x140fcdb6a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4152;

    // 0x140fcdb6e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4189;

    // 0x140fcdb83: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4276;

    // 0x140fcdbb4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3818;

    // 0x140fcdbcc: mov rax, qword ptr [rbp - 0x60]
    rax = v3837;

    // 0x140fcdbd0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3867;

    // 0x140fcdbdb: mov rax, r13
    rax = v4550;

    // 0x140fcdbe8: mov r12, qword ptr [rbp - 0x28]
    r12 = v2865;

    // 0x140fcdbfa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2910;

    // 0x140fcdc01: xor rsi, rdx
    rsi = v4579;

    // 0x140fcdc08: mov rcx, rsi
    rcx = v4590;

    // 0x140fcdc0f: mov rdi, rsi
    rdi = v4590;

    // 0x140fcdc19: add rax, r8
    rax = v4539;

    // 0x140fcdc1c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4227;

    // 0x140fcdc38: mov rsi, r11
    rsi = v4387;

    // 0x140fcdc3b: xor rsi, rdx
    rsi = t7;

    // 0x140fcdc3e: imul rsi, rdx
    rsi = t8;

    // 0x140fcdc42: mov rcx, rsi
    rcx = v4662;

    // 0x140fcdc45: shr rcx, 0x3c
    rcx = t9;

    // 0x140fcdc49: mov rax, rsi
    rax = v4662;

    // 0x140fcdc4c: shr rax, 0x20
    rax = t10;

    // 0x140fcdc50: shr rax, cl
    rax = t11;

    // 0x140fcdc57: mov r8, rdi
    r8 = v4691;

    // 0x140fcdc61: xor rax, rsi
    rax = t12;

    // 0x140fcdc64: imul rax, rdx
    rax = t13;

    // 0x140fcdc72: mov rsi, r11
    rsi = v4387;

    // 0x140fcdc75: xor rsi, rdx
    rsi = t14;

    // 0x140fcdc78: imul rsi, rdx
    rsi = t15;

    // 0x140fcdc7c: mov rcx, rsi
    rcx = v4733;

    // 0x140fcdc7f: shr rcx, 0x3c
    rcx = t16;

    // 0x140fcdc83: mov rdi, rsi
    rdi = v4733;

    // 0x140fcdc86: shr rdi, 0x20
    rdi = t17;

    // 0x140fcdc8a: shr rdi, cl
    rdi = t18;

    // 0x140fcdc8d: xor rdi, rsi
    rdi = t19;

    // 0x140fcdc90: imul rdi, rdx
    rdi = t20;

    // 0x140fcdc94: xor rdi, rax
    rdi = t21;

    // 0x140fcdca1: xor rcx, rdi
    rcx = t22;

    // 0x140fcdca4: mov r9, rcx
    r9 = v4782;

    // 0x140fcdcb5: mov rsi, r11
    rsi = v4387;

    // 0x140fcdcb8: xor rsi, rdx
    rsi = t23;

    // 0x140fcdcbb: imul rsi, rdx
    rsi = t24;

    // 0x140fcdcbf: mov rcx, rsi
    rcx = v4813;

    // 0x140fcdcc2: shr rcx, 0x3c
    rcx = t25;

    // 0x140fcdcc6: mov rdi, rsi
    rdi = v4813;

    // 0x140fcdcc9: shr rdi, 0x20
    rdi = t26;

    // 0x140fcdccd: shr rdi, cl
    rdi = t27;

    // 0x140fcdcd0: xor rdi, rsi
    rdi = t28;

    // 0x140fcdcd3: imul rdi, rdx
    rdi = t29;

    // 0x140fcdcd7: xor rdi, rax
    rdi = t30;

    // 0x140fcdce4: xor rcx, rdi
    rcx = t31;

    // 0x140fcdce7: mov rdi, rcx
    rdi = v4862;

    // 0x140fcdd03: mov r10, qword ptr [rbp - 0x20]
    r10 = v2807;

    // 0x140fcdd0a: mov r14, qword ptr [rbp - 8]
    r14 = v2897;

    // 0x140fcdd1f: sub rdx, rsi
    rdx = v4920;

    // 0x140fcdd22: imul rdx, rcx
    rdx = v4922;

    // 0x140fcdd26: mov rcx, r9
    rcx = v4789;

    // 0x140fcdd29: or rcx, rdi
    rcx = t32;

    // 0x140fcdd2c: sete bl
    rbx = t33;

    // 0x140fcdd39: mov r8, r11
    r8 = v4387;

    // 0x140fcdd3c: xor r8, rdi
    r8 = t34;

    // 0x140fcdd3f: imul r8, rdi
    r8 = t35;

    // 0x140fcdd43: mov rcx, r8
    rcx = v4956;

    // 0x140fcdd46: shr rcx, 0x3c
    rcx = t36;

    // 0x140fcdd4a: mov r9, r8
    r9 = v4956;

    // 0x140fcdd4d: shr r9, 0x20
    r9 = t37;

    // 0x140fcdd51: shr r9, cl
    r9 = t38;

    // 0x140fcdd54: xor r9, r8
    r9 = t39;

    // 0x140fcdd57: imul r9, rdi
    r9 = t40;

    // 0x140fcdd5b: mov rdi, r14
    rdi = v4900;

    // 0x140fcdd5e: and dil, bl
    rdi = t41;

    // 0x140fcdd61: xor r9, rax
    r9 = t42;

    // 0x140fcdd70: xor r8, r9
    r8 = t43;

    // 0x140fcdd77: sete cl
    rcx = t44;

    // 0x140fcdd7a: mov r15, rcx
    r15 = v5039;

    // 0x140fcdd7d: movzx edi, dil
    rdi = t45;

    // 0x140fcdd8b: xor r11, r8
    r11 = t46;

    // 0x140fcdd8e: imul r11, r8
    r11 = t47;

    // 0x140fcdd92: mov rcx, r11
    rcx = v5056;

    // 0x140fcdd95: shr rcx, 0x3c
    rcx = t48;

    // 0x140fcdd99: mov r9, r11
    r9 = v5056;

    // 0x140fcdd9c: shr r9, 0x20
    r9 = t49;

    // 0x140fcdda0: shr r9, cl
    r9 = t50;

    // 0x140fcdda3: and r15d, edi
    r15 = t51;

    // 0x140fcdda6: xor r9, r11
    r9 = t52;

    // 0x140fcdda9: imul r9, r8
    r9 = t53;

    // 0x140fcddad: xor r9, rax
    r9 = t54;

    // 0x140fcddb7: add rdx, rsi
    rdx = v4930;

    // 0x140fcddba: mov rcx, r9
    rcx = v5104;

    // 0x140fcddbd: sub rcx, rdx
    rcx = t55;

    // 0x140fcddca: add rax, rcx
    rax = t56;

    // 0x140fcddcd: imul rax, r15
    rax = t57;

    // 0x140fcddd1: add rax, rdx
    rax = t58;

    // 0x140fcddde: mov rdi, r13
    rdi = v4550;

    // 0x140fcdde1: xor rdi, rdx
    rdi = v5162;

    // 0x140fcdde8: mov rcx, rdi
    rcx = v5173;

    // 0x140fcddef: mov rsi, rdi
    rsi = v5173;

    // 0x140fcde06: mov r9, r13
    r9 = v4550;

    // 0x140fcde09: xor r9, r8
    r9 = v5209;

    // 0x140fcde10: mov rcx, r9
    rcx = v5220;

    // 0x140fcde17: mov rdi, r9
    rdi = v5220;

    // 0x140fcde39: mov r8, r13
    r8 = v4550;

    // 0x140fcde3c: xor r8, rdx
    r8 = v5271;

    // 0x140fcde43: mov rcx, r8
    rcx = v5282;

    // 0x140fcde4a: mov r9, r8
    r9 = v5282;

    // 0x140fcde7b: mov r14, r10
    r14 = v4896;

    // 0x140fcde7e: mov r8, r12
    r8 = v4573;

    // 0x140fcde8e: sub rdx, rax
    rdx = t59;

    // 0x140fcdeb0: mov r8, r13
    r8 = v4550;

    // 0x140fcdeb3: xor r8, rdi
    r8 = v5403;

    // 0x140fcdeba: mov rcx, r8
    rcx = v5414;

    // 0x140fcdec1: mov r9, r8
    r9 = v5414;

    // 0x140fcdef0: mov rbx, rdi
    rbx = v5477;

    // 0x140fcdefd: xor r13, rdi
    r13 = v5486;

    // 0x140fcdf04: mov rcx, r13
    rcx = v5495;

    // 0x140fcdf0b: mov r8, r13
    r8 = v5495;

    // 0x140fcdf1f: sub r8, rax
    r8 = t60;

    // 0x140fcdf22: sub r8, rdx
    r8 = v5542;

    // 0x140fcdf2f: add rsi, r8
    rsi = t61;

    // 0x140fcdf3c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4389;

    // 0x140fcdf43: mov r9, r13
    r9 = v5570;

    // 0x140fcdf46: xor r9, rdi
    r9 = t62;

    // 0x140fcdf49: imul r9, rdi
    r9 = t63;

    // 0x140fcdf4d: mov rcx, r9
    rcx = v5581;

    // 0x140fcdf50: shr rcx, 0x3c
    rcx = t64;

    // 0x140fcdf54: mov r8, r9
    r8 = v5581;

    // 0x140fcdf57: shr r8, 0x20
    r8 = t65;

    // 0x140fcdf5b: shr r8, cl
    r8 = t66;

    // 0x140fcdf5e: xor r8, r9
    r8 = t67;

    // 0x140fcdf6b: mov r11, r13
    r11 = v5570;

    // 0x140fcdf6e: xor r11, r10
    r11 = t68;

    // 0x140fcdf71: imul r11, r10
    r11 = t69;

    // 0x140fcdf75: mov rcx, r11
    rcx = v5628;

    // 0x140fcdf78: shr rcx, 0x3c
    rcx = t70;

    // 0x140fcdf7c: mov r9, r11
    r9 = v5628;

    // 0x140fcdf7f: shr r9, 0x20
    r9 = t71;

    // 0x140fcdf83: shr r9, cl
    r9 = t72;

    // 0x140fcdf86: imul r8, rdi
    r8 = t73;

    // 0x140fcdf8a: xor r9, r11
    r9 = t74;

    // 0x140fcdf8d: imul r9, r10
    r9 = t75;

    // 0x140fcdf91: xor r9, r8
    r9 = t76;

    // 0x140fcdf9e: mov r10, r13
    r10 = v5570;

    // 0x140fcdfa1: mov r12, r13
    r12 = v5570;

    // 0x140fcdfa4: xor r10, rdi
    r10 = t77;

    // 0x140fcdfa7: imul r10, rdi
    r10 = t78;

    // 0x140fcdfab: mov rcx, r10
    rcx = v5692;

    // 0x140fcdfae: shr rcx, 0x3c
    rcx = t79;

    // 0x140fcdfb2: mov r11, r10
    r11 = v5692;

    // 0x140fcdfb5: shr r11, 0x20
    r11 = t80;

    // 0x140fcdfb9: shr r11, cl
    r11 = t81;

    // 0x140fcdfc6: xor rcx, r9
    rcx = t82;

    // 0x140fcdfc9: xor r11, r10
    r11 = t83;

    // 0x140fcdfcc: imul r11, rdi
    r11 = t84;

    // 0x140fcdfd0: xor r11, r8
    r11 = t85;

    // 0x140fcdfdd: xor r10, r11
    r10 = t86;

    // 0x140fcdfe4: mov r13, rbx
    r13 = v5484;

    // 0x140fcdff1: mov r14, qword ptr [rbp - 0x18]
    r14 = v3717;

    // 0x140fcdffc: add rdi, rax
    rdi = v5154;

    // 0x140fce009: sub r9, rdi
    r9 = t87;

    // 0x140fce018: or r10, rcx
    r10 = t88;

    // 0x140fce01b: sete bl
    rbx = t89;

    // 0x140fce02b: mov r11, r12
    r11 = v5683;

    // 0x140fce02e: xor r11, r10
    r11 = t90;

    // 0x140fce031: imul r11, r10
    r11 = t91;

    // 0x140fce035: mov rcx, r11
    rcx = v5849;

    // 0x140fce038: shr rcx, 0x3c
    rcx = t92;

    // 0x140fce03c: mov r14, r11
    r14 = v5849;

    // 0x140fce03f: shr r14, 0x20
    r14 = t93;

    // 0x140fce043: shr r14, cl
    r14 = t94;

    // 0x140fce046: xor r14, r11
    r14 = t95;

    // 0x140fce049: imul r14, r10
    r14 = t96;

    // 0x140fce04d: xor r14, r8
    r14 = t97;

    // 0x140fce063: sete r10b
    r10 = t98;

    // 0x140fce06d: mov r14, r10
    r14 = v5912;

    // 0x140fce07a: mov r11, r12
    r11 = v5683;

    // 0x140fce07d: xor r11, r10
    r11 = t99;

    // 0x140fce080: imul r11, r10
    r11 = t100;

    // 0x140fce084: mov rcx, r11
    rcx = v5932;

    // 0x140fce087: shr rcx, 0x3c
    rcx = t101;

    // 0x140fce08b: mov rbx, r11
    rbx = v5932;

    // 0x140fce08e: shr rbx, 0x20
    rbx = t102;

    // 0x140fce092: shr rbx, cl
    rbx = t103;

    // 0x140fce095: xor rbx, r11
    rbx = t104;

    // 0x140fce098: imul rbx, r10
    rbx = t105;

    // 0x140fce09c: xor rbx, r8
    rbx = t106;

    // 0x140fce09f: sub rbx, rax
    rbx = t107;

    // 0x140fce0a2: sub rbx, rdx
    rbx = v5979;

    // 0x140fce0a5: sub rbx, rsi
    rbx = v5987;

    // 0x140fce0a8: sub rbx, r9
    rbx = v5995;

    // 0x140fce0b5: add rax, rbx
    rax = t108;

    // 0x140fce0b8: add rdi, qword ptr [rbp - 0x10]
    rdi = t109;

    // 0x140fce0bc: add rdi, r9
    rdi = v6021;

    // 0x140fce0c9: add rcx, rdi
    rcx = t110;

    // 0x140fce0d7: add rcx, rax
    rcx = v6039;

    // 0x140fce0f0: add r8, qword ptr [rbp - 0x110]
    r8 = v3537;

    // 0x140fce0f7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3595;

    // 0x140fce0fe: add rcx, qword ptr [rbp - 0x58]
    rcx = t111;

    // 0x140fce102: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4902;

    // 0x140fce106: imul rcx, rdi
    rcx = v6097;

    // 0x140fce10a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3580;

    // 0x140fce10e: sub rdx, rcx
    rdx = t112;

    // 0x140fce111: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3616;

    // 0x140fce115: sub rsi, rcx
    rsi = t113;

    // 0x140fce118: add r8, rcx
    r8 = t114;

    // 0x140fce11f: mov rcx, r15
    rcx = v5086;

    // 0x140fce122: imul rcx, rdx
    rcx = t115;

    // 0x140fce126: sub rsi, rcx
    rsi = t116;

    // 0x140fce129: sub rdx, rcx
    rdx = t117;

    // 0x140fce12c: add r8, rcx
    r8 = t118;

    // 0x140fce134: sub rdx, rsi
    rdx = v6164;

    // 0x140fce137: add r8, rsi
    r8 = v6172;

    // 0x140fce13a: or r13, r14
    r13 = v5919;

    // 0x140fce141: or r13, qword ptr [rbp - 8]
    r13 = v5805;

    // 0x140fce149: mov rbx, r13
    rbx = v6218;

    // 0x140fce14c: add r8, rdx
    r8 = v6192;

    // 0x140fce159: mov r14, qword ptr [rbp - 0x20]
    r14 = v2807;

    // 0x140fce16d: mov r9, r13
    r9 = v6252;

    // 0x140fce170: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4335;

    // 0x140fce177: sub r9, r10
    r9 = t119;

    // 0x140fce17a: mov rcx, r15
    rcx = v5086;

    // 0x140fce17d: or rcx, rdi
    rcx = t120;

    // 0x140fce184: imul r9, rcx
    r9 = t121;

    // 0x140fce195: mov rcx, r14
    rcx = v6241;

    // 0x140fce1a2: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3086;

    // 0x140fce1af: mov rdi, rsi
    rdi = v6319;

    // 0x140fce1b2: sub rdi, r10
    rdi = t122;

    // 0x140fce1b5: sub rdi, r9
    rdi = t123;

    // 0x140fce1b8: mov r15, qword ptr [rbp - 0x30]
    r15 = v5370;

    // 0x140fce1c0: add rdi, r9
    rdi = v6292;

    // 0x140fce1c3: add r10, rdi
    r10 = t124;

    // 0x140fce1c6: neg rdi
    rdi = t125;

    // 0x140fce1cd: mov rdx, rbx
    rdx = v6229;

    // 0x140fce1d4: add rdi, r10
    rdi = v6359;

    // 0x140fce1d7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3837;

    // 0x140fce1eb: mov rax, qword ptr [rbp - 0x70]
    rax = v5021;

    // 0x140fce1ef: or rax, qword ptr [rbp - 0x78]
    rax = t126;

    // 0x140fce1f7: or rdx, r15
    rdx = v6345;

    // 0x140fce206: mov r9, qword ptr [rbp - 0x120]
    r9 = v2929;

    // 0x140fce20d: mov rcx, r9
    rcx = v6460;

    // 0x140fce210: or rcx, r10
    rcx = v6453;

    // 0x140fce213: or rax, qword ptr [rbp - 0x80]
    rax = t127;

    // 0x140fce217: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2673;

    // 0x140fce21e: mov r15, qword ptr [rbp - 0x28]
    r15 = v6062;

    // 0x140fce22d: setne al
    rax = t128;

    // 0x140fce230: mov rdi, r9
    rdi = v6460;

    // 0x140fce233: or dil, al
    rdi = t129;

    // 0x140fce236: movzx eax, dil
    rax = t130;

    // 0x140fce23c: mov r8, rcx
    r8 = v6464;

    // 0x140fce241: or rdi, rdx
    rdi = v6433;

    // 0x140fce248: add rdi, r13
    rdi = v6252;

    // 0x140fce24f: mov rax, qword ptr [rbp - 0x58]
    rax = v4348;

    // 0x140fce253: sub rax, r14
    rax = t131;

    // 0x140fce256: sub rax, r12
    rax = t132;

    // 0x140fce259: mov rdx, rax
    rdx = v6581;

    // 0x140fce266: add rax, rdx
    rax = t133;

    // 0x140fce269: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2835;

    // 0x140fce26d: or rdx, r10
    rdx = v6601;

    // 0x140fce270: or rdx, qword ptr [rbp - 8]
    rdx = v6603;

    // 0x140fce274: or rdx, qword ptr [rbp - 0x18]
    rdx = v6610;

    // 0x140fce278: imul rdx, rax
    rdx = v6593;

    // 0x140fce27c: add rdx, rsi
    rdx = t134;

    // 0x140fce28d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x140fce294: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4361;

    // 0x140fce29b: sub rax, rbx
    rax = t135;

    // 0x140fce2a8: add r15, rax
    r15 = t136;

    // 0x140fce2ab: imul r15, qword ptr [rbp - 0x48]
    r15 = t137;

    // 0x140fce2bd: sub rax, rbx
    rax = t138;

    // 0x140fce2c0: sub rax, r15
    rax = t139;

    // 0x140fce2cd: add rsi, rax
    rsi = t140;

    // 0x140fce2dd: mov rax, qword ptr [rbp - 0xb8]
    rax = v4389;

    // 0x140fce2e4: sub rax, rdx
    rax = t141;

    // 0x140fce2e7: mov r9, rdx
    r9 = v6719;

    // 0x140fce2f8: add rdi, rax
    rdi = t142;

    // 0x140fce308: mov rcx, r8
    rcx = v6532;

    // 0x140fce30b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5086;

    // 0x140fce30f: or rcx, rdx
    rcx = v6770;

    // 0x140fce312: imul rcx, rdi
    rcx = t143;

    // 0x140fce31d: sub rax, rcx
    rax = t144;

    // 0x140fce32a: add rcx, rax
    rcx = t145;

    // 0x140fce32d: mov r14, qword ptr [rbp - 0x30]
    r14 = v5370;

    // 0x140fce347: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3427;

    // 0x140fce35c: add r10, r9
    r10 = v6849;

    // 0x140fce35f: mov rax, qword ptr [rbp - 0x50]
    rax = v4902;

    // 0x140fce363: imul r10, rax
    r10 = v6851;

    // 0x140fce377: imul r13, rdx
    r13 = t146;

    // 0x140fce37b: sub r9, r13
    r9 = t147;

    // 0x140fce388: add r11, r9
    r11 = t148;

    // 0x140fce38f: or r14, rax
    r14 = v6859;

    // 0x140fce392: mov rax, qword ptr [rbp - 0xb0]
    rax = v3398;

    // 0x140fce399: mov r12, rax
    r12 = v6916;

    // 0x140fce39c: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3369;

    // 0x140fce3a6: or rax, rdx
    rax = t149;

    // 0x140fce3a9: or rax, rcx
    rax = t150;

    // 0x140fce3ac: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3338;

    // 0x140fce3b6: or rax, rcx
    rax = t151;

    // 0x140fce3b9: or rax, r14
    rax = t152;

    // 0x140fce3c3: or r14, qword ptr [rbp - 8]
    r14 = v6909;

    // 0x140fce3ca: or r12, rdx
    r12 = t153;

    // 0x140fce3cd: or r12, qword ptr [rbp - 0x18]
    r12 = v6991;

    // 0x140fce3db: imul rax, r12
    rax = t154;

    // 0x140fce3e9: add r12, rax
    r12 = t155;

    // 0x140fce3ec: imul r12, qword ptr [rbp - 0xc0]
    r12 = t156;

    // 0x140fce3f4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x140fce402: add rsi, r15
    rsi = v6678;

    // 0x140fce405: add rbx, rsi
    rbx = t157;

    // 0x140fce408: neg rsi
    rsi = t158;

    // 0x140fce410: add rsi, rbx
    rsi = v7046;

    // 0x140fce439: mov rax, qword ptr [rbp - 0xa8]
    rax = v2910;

    // 0x140fce444: or r14, r8
    r14 = v6977;

    // 0x140fce44b: mov r12, r8
    r12 = v6843;

    // 0x140fce45c: mov rcx, r12
    rcx = v7118;

    // 0x140fce463: add rcx, r15
    rcx = v7101;

    // 0x140fce472: add rbx, qword ptr [rbp - 0x98]
    rbx = v4539;

    // 0x140fce479: add rbx, r12
    rbx = v7148;

    // 0x140fce47c: imul rbx, qword ptr [rbp - 0x48]
    rbx = t159;

    // 0x140fce485: add rax, r12
    rax = v7138;

    // 0x140fce488: add rcx, rbx
    rcx = v7164;

    // 0x140fce48b: sub rax, rbx
    rax = t160;

    // 0x140fce493: add rax, rcx
    rax = v7180;

    // 0x140fce49d: mov r15, qword ptr [rbp - 0x38]
    r15 = v5086;

    // 0x140fce4a1: or r14, r15
    r14 = t161;

    // 0x140fce4a4: or r14, qword ptr [rbp - 0x18]
    r14 = v7221;

    // 0x140fce4b2: imul rax, r14
    rax = t162;

    // 0x140fce4c0: add r8, rax
    r8 = t163;

    // 0x140fce4c3: imul r8, qword ptr [rbp - 0x118]
    r8 = t164;

    // 0x140fce4e0: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3635;

    // 0x140fce4e7: imul r8, rbx
    r8 = t165;

    // 0x140fce4eb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6959;

    // 0x140fce4f2: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5484;

    // 0x140fce4f9: or rcx, r14
    rcx = v7276;

    // 0x140fce4fc: imul rcx, rbx
    rcx = t166;

    // 0x140fce50d: imul rbx, rcx
    rbx = t167;

    // 0x140fce511: add rbx, r8
    rbx = t168;

    // 0x140fce514: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5919;

    // 0x140fce51b: or r8, qword ptr [rbp - 8]
    r8 = v5805;

    // 0x140fce51f: imul rcx, rax
    rcx = t169;

    // 0x140fce523: add rcx, qword ptr [rbp - 0x128]
    rcx = t170;

    // 0x140fce52e: add rcx, rbx
    rcx = v7304;

    // 0x140fce538: mov rax, qword ptr [rbp - 0x20]
    rax = v6779;

    // 0x140fce53c: sub rdi, rax
    rdi = t171;

    // 0x140fce53f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6826;

    // 0x140fce543: sub rdi, rcx
    rdi = v7358;

    // 0x140fce54b: add rax, qword ptr [rbp - 0x68]
    rax = t172;

    // 0x140fce54f: add rax, rcx
    rax = v7380;

    // 0x140fce552: mov rcx, rax
    rcx = v7388;

    // 0x140fce55f: add rax, rcx
    rax = t173;

    // 0x140fce562: add rax, rdi
    rax = v7400;

    // 0x140fce56c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5104;

    // 0x140fce573: sub rcx, rsi
    rcx = v7427;

    // 0x140fce580: add rax, rcx
    rax = t174;

    // 0x140fce583: imul rax, r15
    rax = t175;

    // 0x140fce587: add rsi, qword ptr [rbp - 0x10]
    rsi = v4322;

    // 0x140fce598: add rdi, rax
    rdi = t176;

    // 0x140fce5a2: sub r9, r11
    r9 = v6887;

    // 0x140fce5af: add rax, r9
    rax = t177;

    // 0x140fce5b6: sub r9, rax
    r9 = v7488;

    // 0x140fce5c3: add rsi, r9
    rsi = t178;

    // 0x140fce5d1: add r10, r13
    r10 = t179;

    // 0x140fce5d4: add r10, r11
    r10 = v7540;

    // 0x140fce5d7: add r10, rax
    r10 = v7548;

    // 0x140fce5da: add r10, rsi
    r10 = v7556;

    // 0x140fce5e7: add rax, r10
    rax = t180;

    // 0x140fce5ea: add rax, qword ptr [rbp - 0x28]
    rax = t181;

    // 0x140fce5ee: mov r12, rdx
    r12 = v7025;

    // 0x140fce5f8: pop rbp
    rbp = v2057;

    // 0x1403ec9d3: mov rsp, r12
    rsp = v7590;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6231;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6392;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6552;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6628;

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
    r9 = v7066;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7200;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7251;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7337;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7408;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ec9e3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x1403da0cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015b17c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015b18a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14015b19f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6e;
    *(uint8_t*)0x7fff001fefe6 = 0x49;
    *(uint8_t*)0x7fff001fefe5 = 0x65;
    *(uint8_t*)0x7fff001fefe4 = 0x28;
    *(uint8_t*)0x7fff001fefe3 = 0xb4;
    *(uint8_t*)0x7fff001fefe2 = 0xd;
    *(uint8_t*)0x7fff001fefe1 = 0x7e;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140fcd613: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fcd647: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf8ab94be223e543d;

    // 0x140fcd64e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2835;

    // 0x140fcd65e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf8ab94be223e543e;

    // 0x140fcd668: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2865;

    // 0x140fcd678: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1982cce83fa31cea;

    // 0x140fcd67f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x140fcd697: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1982cce83fa31ce9;

    // 0x140fcd6a1: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2929;

    // 0x140fcd6cb: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2976;

    // 0x140fcd6dc: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x140fcd725: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3088;

    // 0x140fcd762: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2910;

    // 0x140fcd7bb: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3114;

    // 0x140fcd7d6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd10280c29b84b621;

    // 0x140fcd7dd: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3338;

    // 0x140fcd7fb: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3369;

    // 0x140fcd815: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3398;

    // 0x140fcd829: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3086;

    // 0x140fcd888: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t266;
    *(uint8_t*)0x7fff001fed26 = t267;
    *(uint8_t*)0x7fff001fed25 = t268;
    *(uint8_t*)0x7fff001fed24 = t269;
    *(uint8_t*)0x7fff001fed23 = t270;
    *(uint8_t*)0x7fff001fed22 = t271;
    *(uint8_t*)0x7fff001fed21 = t272;
    *(uint64_t*)0x7fff001fed20 = v3537;

    // 0x140fcd88f: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3427;

    // 0x140fcd89d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3563;

    // 0x140fcd8b2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3580;

    // 0x140fcd8b9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t273;
    *(uint8_t*)0x7fff001fed2e = t274;
    *(uint8_t*)0x7fff001fed2d = t275;
    *(uint8_t*)0x7fff001fed2c = t276;
    *(uint8_t*)0x7fff001fed2b = t277;
    *(uint8_t*)0x7fff001fed2a = t278;
    *(uint8_t*)0x7fff001fed29 = t279;
    *(uint64_t*)0x7fff001fed28 = v3595;

    // 0x140fcd8cb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t280;
    *(uint8_t*)0x7fff001fedf6 = t281;
    *(uint8_t*)0x7fff001fedf5 = t282;
    *(uint8_t*)0x7fff001fedf4 = t283;
    *(uint8_t*)0x7fff001fedf3 = t284;
    *(uint8_t*)0x7fff001fedf2 = t285;
    *(uint8_t*)0x7fff001fedf1 = t286;
    *(uint64_t*)0x7fff001fedf0 = v3616;

    // 0x140fcd8e4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t287;
    *(uint8_t*)0x7fff001fed66 = t288;
    *(uint8_t*)0x7fff001fed65 = t289;
    *(uint8_t*)0x7fff001fed64 = t290;
    *(uint8_t*)0x7fff001fed63 = t291;
    *(uint8_t*)0x7fff001fed62 = t292;
    *(uint8_t*)0x7fff001fed61 = t293;
    *(uint64_t*)0x7fff001fed60 = v3635;

    // 0x140fcd8f7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t294;
    *(uint8_t*)0x7fff001fed0e = t295;
    *(uint8_t*)0x7fff001fed0d = t296;
    *(uint8_t*)0x7fff001fed0c = t297;
    *(uint8_t*)0x7fff001fed0b = t298;
    *(uint8_t*)0x7fff001fed0a = t299;
    *(uint8_t*)0x7fff001fed09 = t300;
    *(uint64_t*)0x7fff001fed08 = v3656;

    // 0x140fcd914: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v3681;

    // 0x140fcd927: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa352b016c6521c9e;

    // 0x140fcd92d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3717;

    // 0x140fcd94e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140fcd962: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x140fcd981: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3818;

    // 0x140fcd98d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3837;

    // 0x140fcd99f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3867;

    // 0x140fcda22: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4004;

    // 0x140fcda8a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4152;

    // 0x140fcdaa4: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t301;
    *(uint8_t*)0x7fff001fedbe = t302;
    *(uint8_t*)0x7fff001fedbd = t303;
    *(uint8_t*)0x7fff001fedbc = t304;
    *(uint8_t*)0x7fff001fedbb = t305;
    *(uint8_t*)0x7fff001fedba = t306;
    *(uint8_t*)0x7fff001fedb9 = t307;
    *(uint64_t*)0x7fff001fedb8 = v4189;

    // 0x140fcdabd: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4227;

    // 0x140fcdae8: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4276;

    // 0x140fcdaf5: cmp qword ptr [rbp - 0x10], rsi
    *(bytes<0>*)<sym> = v4004;

    // 0x140fcdb06: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x55;
    *(uint8_t*)0x7fff001fee26 = 0xf9;
    *(uint8_t*)0x7fff001fee25 = 0xbf;
    *(uint8_t*)0x7fff001fee24 = 0x5a;
    *(uint8_t*)0x7fff001fee23 = 0x3c;
    *(uint8_t*)0x7fff001fee22 = 0x75;
    *(uint8_t*)0x7fff001fee21 = 0x64;
    *(uint64_t*)0x7fff001fee20 = v4322;

    // 0x140fcdb0e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t308;
    *(uint8_t*)0x7fff001fed46 = t309;
    *(uint8_t*)0x7fff001fed45 = t310;
    *(uint8_t*)0x7fff001fed44 = t311;
    *(uint8_t*)0x7fff001fed43 = t312;
    *(uint8_t*)0x7fff001fed42 = t313;
    *(uint8_t*)0x7fff001fed41 = t314;
    *(uint64_t*)0x7fff001fed40 = v4335;

    // 0x140fcdb19: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t315;
    *(uint8_t*)0x7fff001fedde = t316;
    *(uint8_t*)0x7fff001feddd = t317;
    *(uint8_t*)0x7fff001feddc = t318;
    *(uint8_t*)0x7fff001feddb = t319;
    *(uint8_t*)0x7fff001fedda = t320;
    *(uint8_t*)0x7fff001fedd9 = t321;
    *(uint64_t*)0x7fff001fedd8 = v4348;

    // 0x140fcdb24: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t322;
    *(uint8_t*)0x7fff001fed3e = t323;
    *(uint8_t*)0x7fff001fed3d = t324;
    *(uint8_t*)0x7fff001fed3c = t325;
    *(uint8_t*)0x7fff001fed3b = t326;
    *(uint8_t*)0x7fff001fed3a = t327;
    *(uint8_t*)0x7fff001fed39 = t328;
    *(uint64_t*)0x7fff001fed38 = v4361;

    // 0x140fcdb32: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t329;
    *(uint8_t*)0x7fff001fed1e = t330;
    *(uint8_t*)0x7fff001fed1d = t331;
    *(uint8_t*)0x7fff001fed1c = t332;
    *(uint8_t*)0x7fff001fed1b = t333;
    *(uint8_t*)0x7fff001fed1a = t334;
    *(uint8_t*)0x7fff001fed19 = t335;
    *(uint64_t*)0x7fff001fed18 = v4374;

    // 0x140fcdb47: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v4389;

    // 0x140fcdb60: mov qword ptr [rdx + r13], r12
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v4406;

    // 0x140fcdb64: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4267;

    // 0x140fcdb72: mov qword ptr [r14 + rdx], rsi
    *(uint8_t*)0x7fff001ff027 = t343;
    *(uint8_t*)0x7fff001ff026 = t344;
    *(uint8_t*)0x7fff001ff025 = t345;
    *(uint8_t*)0x7fff001ff024 = t346;
    *(uint8_t*)0x7fff001ff023 = t347;
    *(uint8_t*)0x7fff001ff022 = t348;
    *(uint8_t*)0x7fff001ff021 = t349;
    *(uint64_t*)0x7fff001ff020 = v4437;

    // 0x140fcdb91: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcdba4: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcdbbb: mov byte ptr [rax + rdx], cl
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x140fcdbe1: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x80;
    *(uint8_t*)0x7fff001fed9e = 0x1d;
    *(uint8_t*)0x7fff001fed9d = 0xd0;
    *(uint8_t*)0x7fff001fed9c = 0x40;
    *(uint8_t*)0x7fff001fed9b = 0xc4;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0xb1;
    *(uint64_t*)0x7fff001fed98 = v4539;

    // 0x140fcdc23: mov qword ptr [r15 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x80;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xd0;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x71;
    *(uint8_t*)0x7fff001ff009 = 0xb1;
    *(uint64_t*)0x7fff001ff008 = v4619;

    // 0x140fcdc5a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x8b;
    *(uint8_t*)0x7fff001feda6 = 0x3c;
    *(uint8_t*)0x7fff001feda5 = 0x9a;
    *(uint8_t*)0x7fff001feda4 = 0x32;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0xf9;
    *(uint64_t*)0x7fff001feda0 = v4691;

    // 0x140fcdca7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t350;
    *(uint8_t*)0x7fff001fedb6 = t351;
    *(uint8_t*)0x7fff001fedb5 = t352;
    *(uint8_t*)0x7fff001fedb4 = t353;
    *(uint8_t*)0x7fff001fedb3 = t354;
    *(uint8_t*)0x7fff001fedb2 = t355;
    *(uint8_t*)0x7fff001fedb1 = t356;
    *(uint64_t*)0x7fff001fedb0 = v4782;

    // 0x140fcdcea: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t357;
    *(uint8_t*)0x7fff001fedbe = t358;
    *(uint8_t*)0x7fff001fedbd = t359;
    *(uint8_t*)0x7fff001fedbc = t360;
    *(uint8_t*)0x7fff001fedbb = t361;
    *(uint8_t*)0x7fff001fedba = t362;
    *(uint8_t*)0x7fff001fedb9 = t363;
    *(uint64_t*)0x7fff001fedb8 = v4862;

    // 0x140fcdd11: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4902;

    // 0x140fcdd73: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t364;
    *(uint8_t*)0x7fff001fedc6 = t365;
    *(uint8_t*)0x7fff001fedc5 = t366;
    *(uint8_t*)0x7fff001fedc4 = t367;
    *(uint8_t*)0x7fff001fedc3 = t368;
    *(uint8_t*)0x7fff001fedc2 = t369;
    *(uint8_t*)0x7fff001fedc1 = t370;
    *(uint64_t*)0x7fff001fedc0 = v5021;

    // 0x140fcdd7d: movzx edi, dil
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x140fcdda3: and r15d, edi
    *(bytes<0>*)<sym> = t373;

    // 0x140fcddb0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t374;
    *(uint8_t*)0x7fff001fedae = t375;
    *(uint8_t*)0x7fff001fedad = t376;
    *(uint8_t*)0x7fff001fedac = t377;
    *(uint8_t*)0x7fff001fedab = t378;
    *(uint8_t*)0x7fff001fedaa = t379;
    *(uint8_t*)0x7fff001feda9 = t380;
    *(uint64_t*)0x7fff001feda8 = v5104;

    // 0x140fcde95: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5370;

    // 0x140fcdedf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb5733d87f3810720;

    // 0x140fcdfe7: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5484;

    // 0x140fce010: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5805;

    // 0x140fce05a: cmp r14, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x140fce0cc: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5919;

    // 0x140fce0da: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t382;
    *(uint8_t*)0x7fff001fee0e = t383;
    *(uint8_t*)0x7fff001fee0d = t384;
    *(uint8_t*)0x7fff001fee0c = t385;
    *(uint8_t*)0x7fff001fee0b = t386;
    *(uint8_t*)0x7fff001fee0a = t387;
    *(uint8_t*)0x7fff001fee09 = t388;
    *(uint64_t*)0x7fff001fee08 = v6062;

    // 0x140fce11b: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v5086;

    // 0x140fce13d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6200;

    // 0x140fce180: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t396;
    *(uint8_t*)0x7fff001fedee = t397;
    *(uint8_t*)0x7fff001feded = t398;
    *(uint8_t*)0x7fff001fedec = t399;
    *(uint8_t*)0x7fff001fedeb = t400;
    *(uint8_t*)0x7fff001fedea = t401;
    *(uint8_t*)0x7fff001fede9 = t402;
    *(uint64_t*)0x7fff001fede8 = v6274;

    // 0x140fce1d0: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6229;

    // 0x140fce1fa: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6433;

    // 0x140fce222: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v6480;

    // 0x140fce225: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v6231;

    // 0x140fce229: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t417;
    *(uint8_t*)0x7fff001fee76 = t418;
    *(uint8_t*)0x7fff001fee75 = t419;
    *(uint8_t*)0x7fff001fee74 = t420;
    *(uint8_t*)0x7fff001fee73 = t421;
    *(uint8_t*)0x7fff001fee72 = t422;
    *(uint8_t*)0x7fff001fee71 = t423;
    *(uint64_t*)0x7fff001fee70 = v6392;

    // 0x140fce236: movzx eax, dil
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x140fce24b: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v6552;

    // 0x140fce27f: mov qword ptr [rbx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t426;
    *(uint8_t*)0x7fff001fee96 = t427;
    *(uint8_t*)0x7fff001fee95 = t428;
    *(uint8_t*)0x7fff001fee94 = t429;
    *(uint8_t*)0x7fff001fee93 = t430;
    *(uint8_t*)0x7fff001fee92 = t431;
    *(uint8_t*)0x7fff001fee91 = t432;
    *(uint64_t*)0x7fff001fee90 = v6628;

    // 0x140fce2ea: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x76;
    *(uint8_t*)0x7fff001fedce = 0xb0;
    *(uint8_t*)0x7fff001fedcd = 0x4;
    *(uint8_t*)0x7fff001fedcc = 0xfa;
    *(uint8_t*)0x7fff001fedcb = 0xe7;
    *(uint8_t*)0x7fff001fedca = 0x2;
    *(uint8_t*)0x7fff001fedc9 = 0xca;
    *(uint64_t*)0x7fff001fedc8 = v6719;

    // 0x140fce316: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t433;
    *(uint8_t*)0x7fff001fee16 = t434;
    *(uint8_t*)0x7fff001fee15 = t435;
    *(uint8_t*)0x7fff001fee14 = t436;
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint64_t*)0x7fff001fee10 = v6779;

    // 0x140fce339: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6826;

    // 0x140fce3bc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v6959;

    // 0x140fce3fb: mov qword ptr [rdx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t447;
    *(uint8_t*)0x7fff001feeee = t448;
    *(uint8_t*)0x7fff001feeed = t449;
    *(uint8_t*)0x7fff001feeec = t450;
    *(uint8_t*)0x7fff001feeeb = t451;
    *(uint8_t*)0x7fff001feeea = t452;
    *(uint8_t*)0x7fff001feee9 = t453;
    *(uint64_t*)0x7fff001feee8 = v7021;

    // 0x140fce413: mov qword ptr [rdx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t454;
    *(uint8_t*)0x7fff001fef2e = t455;
    *(uint8_t*)0x7fff001fef2d = t456;
    *(uint8_t*)0x7fff001fef2c = t457;
    *(uint8_t*)0x7fff001fef2b = t458;
    *(uint8_t*)0x7fff001fef2a = t459;
    *(uint8_t*)0x7fff001fef29 = t460;
    *(uint64_t*)0x7fff001fef28 = v7066;

    // 0x140fce496: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t461;
    *(uint8_t*)0x7fff001fef36 = t462;
    *(uint8_t*)0x7fff001fef35 = t463;
    *(uint8_t*)0x7fff001fef34 = t464;
    *(uint8_t*)0x7fff001fef33 = t465;
    *(uint8_t*)0x7fff001fef32 = t466;
    *(uint8_t*)0x7fff001fef31 = t467;
    *(uint64_t*)0x7fff001fef30 = v7200;

    // 0x140fce4cb: mov qword ptr [rdx + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v7251;

    // 0x140fce531: mov qword ptr [rdx + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t475;
    *(uint8_t*)0x7fff001fef46 = t476;
    *(uint8_t*)0x7fff001fef45 = t477;
    *(uint8_t*)0x7fff001fef44 = t478;
    *(uint8_t*)0x7fff001fef43 = t479;
    *(uint8_t*)0x7fff001fef42 = t480;
    *(uint8_t*)0x7fff001fef41 = t481;
    *(uint64_t*)0x7fff001fef40 = v7337;

    // 0x140fce565: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
    *(uint64_t*)0x7fff001fefb0 = v7408;

    // 0x140fce59b: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t489;
    *(uint8_t*)0x7fff001fefde = t490;
    *(uint8_t*)0x7fff001fefdd = t491;
    *(uint8_t*)0x7fff001fefdc = t492;
    *(uint8_t*)0x7fff001fefdb = t493;
    *(uint8_t*)0x7fff001fefda = t494;
    *(uint8_t*)0x7fff001fefd9 = t495;
    *(uint64_t*)0x7fff001fefd8 = v7469;

    // 0x1403ec9d6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ec9db;

    // 0x1403ec9e3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ec9e7;

    // 0x801dd040c471b131: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t496;
    *(uint8_t*)0x801dd040c471b131 = t496;

    // 0x801dd040c471b133: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t497;
    *(uint8_t*)0x801dd040c471b131 = t497;

    // 0x801dd040c471b135: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t498;
    *(uint8_t*)0x801dd040c471b131 = t498;

    // 0x801dd040c471b137: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t499;
    *(uint8_t*)0x801dd040c471b131 = t499;

    // 0x801dd040c471b139: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t500;
    *(uint8_t*)0x801dd040c471b131 = t500;

    // 0x801dd040c471b13b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t501;
    *(uint8_t*)0x801dd040c471b131 = t501;

    // 0x801dd040c471b13d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t502;
    *(uint8_t*)0x801dd040c471b131 = t502;

    // 0x801dd040c471b13f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t503;
    *(uint8_t*)0x801dd040c471b131 = t503;

    // 0x801dd040c471b141: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t504;
    *(uint8_t*)0x801dd040c471b131 = t504;

    // 0x801dd040c471b143: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t505;
    *(uint8_t*)0x801dd040c471b131 = t505;

    // 0x801dd040c471b145: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t506;
    *(uint8_t*)0x801dd040c471b131 = t506;

    // 0x801dd040c471b147: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t507;
    *(uint8_t*)0x801dd040c471b131 = t507;

    // 0x801dd040c471b149: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t508;
    *(uint8_t*)0x801dd040c471b131 = t508;

    // 0x801dd040c471b14b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t509;
    *(uint8_t*)0x801dd040c471b131 = t509;

    // 0x801dd040c471b14d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t510;
    *(uint8_t*)0x801dd040c471b131 = t510;

    // 0x801dd040c471b14f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t511;
    *(uint8_t*)0x801dd040c471b131 = t511;

    // 0x801dd040c471b151: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t512;
    *(uint8_t*)0x801dd040c471b131 = t512;

    // 0x801dd040c471b153: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t513;
    *(uint8_t*)0x801dd040c471b131 = t513;

    // 0x801dd040c471b155: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t514;
    *(uint8_t*)0x801dd040c471b131 = t514;

    // 0x801dd040c471b157: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t515;
    *(uint8_t*)0x801dd040c471b131 = t515;

    // 0x801dd040c471b159: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t516;
    *(uint8_t*)0x801dd040c471b131 = t516;

    // 0x801dd040c471b15b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t517;
    *(uint8_t*)0x801dd040c471b131 = t517;

    // 0x801dd040c471b15d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t518;
    *(uint8_t*)0x801dd040c471b131 = t518;

    // 0x801dd040c471b15f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t519;
    *(uint8_t*)0x801dd040c471b131 = t519;

    // 0x801dd040c471b161: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t520;
    *(uint8_t*)0x801dd040c471b131 = t520;

    // 0x801dd040c471b163: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t521;
    *(uint8_t*)0x801dd040c471b131 = t521;

    // 0x801dd040c471b165: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t522;
    *(uint8_t*)0x801dd040c471b131 = t522;

    // 0x801dd040c471b167: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t523;
    *(uint8_t*)0x801dd040c471b131 = t523;

    // 0x801dd040c471b169: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t524;
    *(uint8_t*)0x801dd040c471b131 = t524;

    // 0x801dd040c471b16b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t525;
    *(uint8_t*)0x801dd040c471b131 = t525;

    // 0x801dd040c471b16d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t526;
    *(uint8_t*)0x801dd040c471b131 = t526;

    // 0x801dd040c471b16f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t527;
    *(uint8_t*)0x801dd040c471b131 = t527;

    // 0x801dd040c471b171: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t528;
    *(uint8_t*)0x801dd040c471b131 = t528;

    // 0x801dd040c471b173: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t529;
    *(uint8_t*)0x801dd040c471b131 = t529;

    // 0x801dd040c471b175: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t530;
    *(uint8_t*)0x801dd040c471b131 = t530;

    // 0x801dd040c471b177: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t531;
    *(uint8_t*)0x801dd040c471b131 = t531;

    // 0x801dd040c471b179: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t532;
    *(uint8_t*)0x801dd040c471b131 = t532;

    // 0x801dd040c471b17b: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t533;
    *(uint8_t*)0x801dd040c471b131 = t533;

    // 0x801dd040c471b17d: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t534;
    *(uint8_t*)0x801dd040c471b131 = t534;

    // 0x801dd040c471b17f: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t535;
    *(uint8_t*)0x801dd040c471b131 = t535;

    // 0x801dd040c471b181: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t536;
    *(uint8_t*)0x801dd040c471b131 = t536;

    // 0x801dd040c471b183: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t537;
    *(uint8_t*)0x801dd040c471b131 = t537;

    // 0x801dd040c471b185: add byte ptr [rax], al
    *(uint8_t*)0x801dd040c471b131 = t538;
    *(uint8_t*)0x801dd040c471b131 = t538;
```
