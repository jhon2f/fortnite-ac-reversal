# Devirtualized pseudocode — chain driver_1403fc001

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fc001` |
| seed | `0xa5025e379b7c05ce` |
| insns_emulated | `3737` |
| expected_insns | `1102` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe3b36e3835aa52a9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1019 |
| raw mem_writes | 6509 |
| stmts after lifting | 2466 |
| constant-only writes before fold | 1441 |
| constant-only writes after fold  | 1441 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 762 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xe3b36e3835aa3e8f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe3b36e3835aa52ab
```

## CSE common sub-expressions

```
    t1 = (v3982 - v4542)
    t2 = (v4581 + v4572)
    t3 = (v4620 + v4612)
    t4 = (v4710 ^ v4708)
    t5 = (v4712 * v4708)
    t6 = (v4723 >> 0x3c)
    t7 = (v4732 >> 0x20)
    t8 = (v4734 >> (zext<64>(extract<7:0>(v4725)) & 0x3f))
    t9 = (v4750 ^ v4748)
   t10 = (v4752 * v4748)
   t11 = (v4763 >> 0x3c)
   t12 = (v4772 >> 0x20)
   t13 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t14 = (v4741 ^ v4719)
   t15 = (v4788 * v4708)
   t16 = (v4781 ^ v4759)
   t17 = (v4799 * v4748)
   t18 = (v4812 ^ v4810)
   t19 = (v4814 * v4810)
   t20 = (v4825 >> 0x3c)
   t21 = (v4834 >> 0x20)
   t22 = (v4836 >> (zext<64>(extract<7:0>(v4827)) & 0x3f))
   t23 = (v4843 ^ v4821)
   t24 = (v4850 * v4810)
   t25 = (v4857 ^ v4806)
   t26 = (v4870 ^ v4868)
   t27 = (v4883 * v4868)
   t28 = (v4894 >> 0x3c)
   t29 = (v4903 >> 0x20)
   t30 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t31 = (v4919 ^ v4861)
   t32 = (v4912 ^ v4890)
   t33 = (v4928 * v4868)
   t34 = (v4935 ^ v4806)
   t35 = (v4946 ^ v4939)
   t36 = (v4795 ^ v4806)
   t37 = (v5026 + v5008)
   t38 = (v4948 | v4921)
   t39 = concat(0x0, ((v5048 == 1) ? 0x1 : 0x0))
   t40 = (v4579 ^ v5052)
   t41 = (v5054 * v5052)
   t42 = (v5065 >> 0x3c)
   t43 = (v5074 >> 0x20)
   t44 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t45 = (v5083 ^ v5061)
   t46 = (v5094 * v5052)
   t47 = (v5101 ^ v4806)
   t48 = concat(0x0, ((v5127 == 1) ? 0x1 : 0x0))
   t49 = (v5137 ^ v5133)
   t50 = (v5139 * v5133)
   t51 = (v5150 >> 0x3c)
   t52 = (v5159 >> 0x20)
   t53 = (v5161 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
   t54 = zext<?>(v5175)
   t55 = (v5168 ^ v5146)
   t56 = (v5196 * v5133)
   t57 = (v5209 ^ v5207)
   t58 = (v5213 * v5207)
   t59 = (v5224 >> 0x3c)
   t60 = (v5233 >> 0x20)
   t61 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t62 = (v5242 ^ v5220)
   t63 = (v5249 * v5207)
   t64 = (v5256 ^ v5203)
   t65 = (v5267 ^ v5260)
   t66 = (v5278 ^ v5276)
   t67 = (v5282 * v5276)
   t68 = (v5293 >> 0x3c)
   t69 = (v5302 >> 0x20)
   t70 = (v5304 >> (zext<64>(extract<7:0>(v5295)) & 0x3f))
   t71 = (v5311 ^ v5289)
   t72 = (v5318 * v5276)
   t73 = (v5325 ^ v5203)
   t74 = (v5336 ^ v5329)
   t75 = (v5028 * v5183)
   t76 = (v5386 - v5345)
   t77 = (v5338 | v5269)
   t78 = concat(0x60e3d01da40a57, ((v5405 == 1) ? 0x1 : 0x0))
   t79 = (v5411 ^ v5409)
   t80 = (v5413 * v5409)
   t81 = (v5424 >> 0x3c)
   t82 = (v5433 >> 0x20)
   t83 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
   t84 = (v5442 ^ v5420)
   t85 = (v5449 * v5409)
   t86 = concat(0x0, (0x1 & ((v5405 == 1) ? 0x1 : 0x0)))
   t87 = (v5456 ^ v5203)
   t88 = concat(0x0, ((v5482 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5557)
   t90 = zext<?>(v5560)
   t91 = (v5583 ^ v5581)
   t92 = (v5585 * v5581)
   t93 = (v5596 >> 0x3c)
   t94 = (v5605 >> 0x20)
   t95 = (v5607 >> (zext<64>(extract<7:0>(v5598)) & 0x3f))
   t96 = (v5614 ^ v5592)
   t97 = (v5621 * v5581)
   t98 = (v5628 ^ v5203)
   t99 = (v5396 + v5345)
  t100 = (v5658 - v5650)
  t101 = (v5668 + v5660)
  t102 = (v5670 * v5568)
  t103 = (v5682 + v5650)
  t104 = (v5807 - v5724)
  t105 = (v6157 - v5724)
  t106 = (v6197 + v6178)
  t107 = (v6334 - v6326)
  t108 = concat(extract<63:8>(v5724), 0x0)
  t109 = (v6653 - v5724)
  t110 = (v6692 + v6684)
  t111 = (v6326 + v3826)
  t112 = (v6710 + v6742)
  t113 = (v6794 - v6786)
  t114 = (v6796 + v6804)
  t115 = (v6816 * v6806)
  t116 = (v6822 - v6786)
  t117 = (v6824 - v6818)
  t118 = (v6832 + v6804)
  t119 = (v6777 + v6818)
  t120 = (v6850 - v6857)
  t121 = (v6908 - v6818)
  t122 = (v6910 - v6875)
  t123 = (v6918 * v6901)
  t124 = (v6865 - v6875)
  t125 = (v6941 - v6926)
  t126 = (v6959 + v6949)
  t127 = (v6818 + v6786)
  t128 = (v6969 + v6875)
  t129 = (v6977 + v6957)
  t130 = (v6993 + v6985)
  t131 = (v7048 - v7046)
  t132 = (v7058 * v7050)
  t133 = (v7046 + v7060)
  t134 = (v7066 - v7084)
  t135 = (v7094 + v7086)
  t136 = (v7060 + v7104)
  t137 = (v7050 - v7108)
  t138 = (v7116 * v6901)
  t139 = (v7130 - v7084)
  t140 = (v7137 - v7104)
  t141 = (v7145 - v7124)
  t142 = (v7161 + v7153)
  t143 = (v7104 + v7084)
  t144 = (v7171 + v7124)
  t145 = concat(extract<63:8>(v6901), 0x1)
  t146 = zext<?>(v7223)
  t147 = concat(extract<63:8>(v7224), 0x1)
  t148 = (v7702 * v7691)
  t149 = (v7710 + v7700)
  t150 = (v7902 - v7885)
  t151 = (v7904 + v7912)
  t152 = (v7924 * v7932)
  t153 = (v7938 * v7932)
  t154 = (v7932 * v7914)
  t155 = (v7948 - v7944)
  t156 = (v7875 + v7950)
  t157 = (v7914 - v7968)
  t158 = (v7972 - v7944)
  t159 = (v7980 * v6901)
  t160 = (v7894 - v7968)
  t161 = (v7992 - v7944)
  t162 = (v8010 - v7988)
  t163 = (v8018 + v7912)
  t164 = (v7944 + v7885)
  t165 = (v8038 + v7968)
  t166 = (v8046 + v7988)
  t167 = (v8062 + v8054)
  t168 = (v8093 - v8091)
  t169 = (v8103 + v8095)
  t170 = (v8105 * v7673)
  t171 = -(v8091)
  t172 = (v8119 - v8113)
  t173 = (v8129 - v8127)
  t174 = (v8145 + v8137)
  t175 = (v8091 + v8127)
  t176 = (v8155 + v8113)
  t177 = (v8171 + v8163)
  t178 = (v8287 + v7940)
  t179 = (v7940 - v8297)
  t180 = (v8309 + v8301)
  t181 = (v8311 * v7673)
  t182 = (v8301 - v8319)
  t183 = (v8331 + v8323)
  t184 = (v8353 + v8345)
  t185 = (v8375 + v8367)
  t186 = (v8389 + v8248)
  t187 = (v8391 + v8297)
  t188 = (v8399 + v8319)
  t189 = (v8439 + v8431)
  t190 = (v8441 + v6752)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2058)
  t213 = extract<55:48>(v2058)
  t214 = extract<47:40>(v2058)
  t215 = extract<39:32>(v2058)
  t216 = extract<31:24>(v2058)
  t217 = extract<23:16>(v2058)
  t218 = extract<15:8>(v2058)
  t219 = extract<63:56>(v2056)
  t220 = extract<55:48>(v2056)
  t221 = extract<47:40>(v2056)
  t222 = extract<39:32>(v2056)
  t223 = extract<31:24>(v2056)
  t224 = extract<23:16>(v2056)
  t225 = extract<15:8>(v2056)
  t226 = extract<63:56>(v2051)
  t227 = extract<55:48>(v2051)
  t228 = extract<47:40>(v2051)
  t229 = extract<39:32>(v2051)
  t230 = extract<31:24>(v2051)
  t231 = extract<23:16>(v2051)
  t232 = extract<15:8>(v2051)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2055)
  t241 = extract<55:48>(v2055)
  t242 = extract<47:40>(v2055)
  t243 = extract<39:32>(v2055)
  t244 = extract<31:24>(v2055)
  t245 = extract<23:16>(v2055)
  t246 = extract<15:8>(v2055)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v2403)
  t255 = extract<55:48>(v2403)
  t256 = extract<47:40>(v2403)
  t257 = extract<39:32>(v2403)
  t258 = extract<31:24>(v2403)
  t259 = extract<23:16>(v2403)
  t260 = extract<15:8>(v2403)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2049)
  t269 = extract<55:48>(v2049)
  t270 = extract<47:40>(v2049)
  t271 = extract<39:32>(v2049)
  t272 = extract<31:24>(v2049)
  t273 = extract<23:16>(v2049)
  t274 = extract<15:8>(v2049)
  t275 = extract<63:56>(v3839)
  t276 = extract<55:48>(v3839)
  t277 = extract<47:40>(v3839)
  t278 = extract<39:32>(v3839)
  t279 = extract<31:24>(v3839)
  t280 = extract<23:16>(v3839)
  t281 = extract<15:8>(v3839)
  t282 = extract<63:56>(v3852)
  t283 = extract<55:48>(v3852)
  t284 = extract<47:40>(v3852)
  t285 = extract<39:32>(v3852)
  t286 = extract<31:24>(v3852)
  t287 = extract<23:16>(v3852)
  t288 = extract<15:8>(v3852)
  t289 = extract<63:56>(v3878)
  t290 = extract<55:48>(v3878)
  t291 = extract<47:40>(v3878)
  t292 = extract<39:32>(v3878)
  t293 = extract<31:24>(v3878)
  t294 = extract<23:16>(v3878)
  t295 = extract<15:8>(v3878)
  t296 = extract<63:56>(v3891)
  t297 = extract<55:48>(v3891)
  t298 = extract<47:40>(v3891)
  t299 = extract<39:32>(v3891)
  t300 = extract<31:24>(v3891)
  t301 = extract<23:16>(v3891)
  t302 = extract<15:8>(v3891)
  t303 = extract<63:56>(v3956)
  t304 = extract<55:48>(v3956)
  t305 = extract<47:40>(v3956)
  t306 = extract<39:32>(v3956)
  t307 = extract<31:24>(v3956)
  t308 = extract<23:16>(v3956)
  t309 = extract<15:8>(v3956)
  t310 = extract<63:56>(v3969)
  t311 = extract<55:48>(v3969)
  t312 = extract<47:40>(v3969)
  t313 = extract<39:32>(v3969)
  t314 = extract<31:24>(v3969)
  t315 = extract<23:16>(v3969)
  t316 = extract<15:8>(v3969)
  t317 = extract<63:56>(v3984)
  t318 = extract<55:48>(v3984)
  t319 = extract<47:40>(v3984)
  t320 = extract<39:32>(v3984)
  t321 = extract<31:24>(v3984)
  t322 = extract<23:16>(v3984)
  t323 = extract<15:8>(v3984)
  t324 = extract<63:56>(v3997)
  t325 = extract<55:48>(v3997)
  t326 = extract<47:40>(v3997)
  t327 = extract<39:32>(v3997)
  t328 = extract<31:24>(v3997)
  t329 = extract<23:16>(v3997)
  t330 = extract<15:8>(v3997)
  t331 = extract<63:56>(v4622)
  t332 = extract<55:48>(v4622)
  t333 = extract<47:40>(v4622)
  t334 = extract<39:32>(v4622)
  t335 = extract<31:24>(v4622)
  t336 = extract<23:16>(v4622)
  t337 = extract<15:8>(v4622)
  t338 = extract<63:56>(v4579)
  t339 = extract<55:48>(v4579)
  t340 = extract<47:40>(v4579)
  t341 = extract<39:32>(v4579)
  t342 = extract<31:24>(v4579)
  t343 = extract<23:16>(v4579)
  t344 = extract<15:8>(v4579)
  t345 = extract<63:56>(v5008)
  t346 = extract<55:48>(v5008)
  t347 = extract<47:40>(v5008)
  t348 = extract<39:32>(v5008)
  t349 = extract<31:24>(v5008)
  t350 = extract<23:16>(v5008)
  t351 = extract<15:8>(v5008)
  t352 = (v5105 - v5112)
  t353 = (extract<31:0>(v5131) & extract<31:0>(v5050))
  t354 = extract<63:56>(v5176)
  t355 = extract<55:48>(v5176)
  t356 = extract<47:40>(v5176)
  t357 = extract<39:32>(v5176)
  t358 = extract<31:24>(v5175)
  t359 = extract<23:16>(v5175)
  t360 = extract<15:8>(v5175)
  t361 = (v5467 - v5474)
  t362 = (0x1 & ((v5405 == 1) ? 0x1 : 0x0))
  t363 = zext<?>(v5556)
  t364 = (extract<31:0>(v5554) & v5557)
  t365 = extract<63:56>(v5561)
  t366 = extract<55:48>(v5561)
  t367 = extract<47:40>(v5561)
  t368 = extract<39:32>(v5561)
  t369 = extract<31:24>(v5560)
  t370 = extract<23:16>(v5560)
  t371 = extract<15:8>(v5560)
  t372 = extract<63:56>(v5632)
  t373 = extract<55:48>(v5632)
  t374 = extract<47:40>(v5632)
  t375 = extract<39:32>(v5632)
  t376 = extract<31:24>(v5632)
  t377 = extract<23:16>(v5632)
  t378 = extract<15:8>(v5632)
  t379 = extract<63:56>(v5724)
  t380 = extract<55:48>(v5724)
  t381 = extract<47:40>(v5724)
  t382 = extract<39:32>(v5724)
  t383 = extract<31:24>(v5724)
  t384 = extract<23:16>(v5724)
  t385 = extract<15:8>(v5724)
  t386 = extract<63:56>(v6752)
  t387 = extract<55:48>(v6752)
  t388 = extract<47:40>(v6752)
  t389 = extract<39:32>(v6752)
  t390 = extract<31:24>(v6752)
  t391 = extract<23:16>(v6752)
  t392 = extract<15:8>(v6752)
  t393 = extract<63:56>(v6901)
  t394 = extract<55:48>(v6901)
  t395 = extract<47:40>(v6901)
  t396 = extract<39:32>(v6901)
  t397 = extract<63:56>(v6760)
  t398 = extract<55:48>(v6760)
  t399 = extract<47:40>(v6760)
  t400 = extract<39:32>(v6760)
  t401 = extract<31:24>(v6760)
  t402 = extract<23:16>(v6760)
  t403 = extract<15:8>(v6760)
  t404 = extract<63:56>(v7014)
  t405 = extract<55:48>(v7014)
  t406 = extract<47:40>(v7014)
  t407 = extract<39:32>(v7014)
  t408 = extract<31:24>(v7014)
  t409 = extract<23:16>(v7014)
  t410 = extract<15:8>(v7014)
  t411 = extract<63:56>(v7202)
  t412 = extract<55:48>(v7202)
  t413 = extract<47:40>(v7202)
  t414 = extract<39:32>(v7202)
  t415 = extract<31:24>(v7202)
  t416 = extract<23:16>(v7202)
  t417 = extract<15:8>(v7202)
  t418 = extract<31:0>(v7221)
  t419 = extract<63:56>(v7333)
  t420 = extract<55:48>(v7333)
  t421 = extract<47:40>(v7333)
  t422 = extract<39:32>(v7333)
  t423 = extract<31:24>(v7333)
  t424 = extract<23:16>(v7333)
  t425 = extract<15:8>(v7333)
  t426 = extract<63:56>(v7368)
  t427 = extract<55:48>(v7368)
  t428 = extract<47:40>(v7368)
  t429 = extract<39:32>(v7368)
  t430 = extract<31:24>(v7368)
  t431 = extract<23:16>(v7368)
  t432 = extract<15:8>(v7368)
  t433 = extract<63:56>(v7714)
  t434 = extract<55:48>(v7714)
  t435 = extract<47:40>(v7714)
  t436 = extract<39:32>(v7714)
  t437 = extract<31:24>(v7714)
  t438 = extract<23:16>(v7714)
  t439 = extract<15:8>(v7714)
  t440 = extract<63:56>(v7749)
  t441 = extract<55:48>(v7749)
  t442 = extract<47:40>(v7749)
  t443 = extract<39:32>(v7749)
  t444 = extract<31:24>(v7749)
  t445 = extract<23:16>(v7749)
  t446 = extract<15:8>(v7749)
  t447 = extract<63:56>(v7784)
  t448 = extract<55:48>(v7784)
  t449 = extract<47:40>(v7784)
  t450 = extract<39:32>(v7784)
  t451 = extract<31:24>(v7784)
  t452 = extract<23:16>(v7784)
  t453 = extract<15:8>(v7784)
  t454 = extract<63:56>(v7819)
  t455 = extract<55:48>(v7819)
  t456 = extract<47:40>(v7819)
  t457 = extract<39:32>(v7819)
  t458 = extract<31:24>(v7819)
  t459 = extract<23:16>(v7819)
  t460 = extract<15:8>(v7819)
  t461 = extract<63:56>(v7854)
  t462 = extract<55:48>(v7854)
  t463 = extract<47:40>(v7854)
  t464 = extract<39:32>(v7854)
  t465 = extract<31:24>(v7854)
  t466 = extract<23:16>(v7854)
  t467 = extract<15:8>(v7854)
  t468 = extract<63:56>(v8072)
  t469 = extract<55:48>(v8072)
  t470 = extract<47:40>(v8072)
  t471 = extract<39:32>(v8072)
  t472 = extract<31:24>(v8072)
  t473 = extract<23:16>(v8072)
  t474 = extract<15:8>(v8072)
  t475 = extract<63:56>(v8185)
  t476 = extract<55:48>(v8185)
  t477 = extract<47:40>(v8185)
  t478 = extract<39:32>(v8185)
  t479 = extract<31:24>(v8185)
  t480 = extract<23:16>(v8185)
  t481 = extract<15:8>(v8185)
  t482 = extract<7:0>(v8515)
  t483 = (0x2 * extract<7:0>(v8515))
  t484 = (0x3 * extract<7:0>(v8515))
  t485 = (0x4 * extract<7:0>(v8515))
  t486 = (0x5 * extract<7:0>(v8515))
  t487 = (0x6 * extract<7:0>(v8515))
  t488 = (0x7 * extract<7:0>(v8515))
  t489 = (0x8 * extract<7:0>(v8515))
  t490 = (0x9 * extract<7:0>(v8515))
  t491 = (0xa * extract<7:0>(v8515))
  t492 = (0xb * extract<7:0>(v8515))
  t493 = (0xc * extract<7:0>(v8515))
  t494 = (0xd * extract<7:0>(v8515))
  t495 = (0xe * extract<7:0>(v8515))
  t496 = (0xf * extract<7:0>(v8515))
  t497 = (0x10 * extract<7:0>(v8515))
  t498 = (0x11 * extract<7:0>(v8515))
  t499 = (0x12 * extract<7:0>(v8515))
  t500 = (0x13 * extract<7:0>(v8515))
  t501 = (0x14 * extract<7:0>(v8515))
  t502 = (0x15 * extract<7:0>(v8515))
  t503 = (0x16 * extract<7:0>(v8515))
  t504 = (0x17 * extract<7:0>(v8515))
  t505 = (0x18 * extract<7:0>(v8515))
  t506 = (0x19 * extract<7:0>(v8515))
  t507 = (0x1a * extract<7:0>(v8515))
  t508 = (0x1b * extract<7:0>(v8515))
  t509 = (0x1c * extract<7:0>(v8515))
  t510 = (0x1d * extract<7:0>(v8515))
  t511 = (0x1e * extract<7:0>(v8515))
  t512 = (0x1f * extract<7:0>(v8515))
  t513 = (0x20 * extract<7:0>(v8515))
  t514 = (0x21 * extract<7:0>(v8515))
  t515 = (0x22 * extract<7:0>(v8515))
  t516 = (0x23 * extract<7:0>(v8515))
  t517 = (0x24 * extract<7:0>(v8515))
  t518 = (0x25 * extract<7:0>(v8515))
  t519 = (0x26 * extract<7:0>(v8515))
  t520 = (0x27 * extract<7:0>(v8515))
  t521 = (0x28 * extract<7:0>(v8515))
  t522 = (0x29 * extract<7:0>(v8515))
  t523 = (0x2a * extract<7:0>(v8515))
  t524 = (0x2b * extract<7:0>(v8515))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c5ecd6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14280f7ea: mov rbp, rsp
    rbp = v2770;

    // 0x14280f7f4: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14280f83a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14280f85f: imul r10, rsi
    r10 = v2884;

    // 0x14280f8c5: mov rsi, rdx
    rsi = v3007;

    // 0x14280f8e8: sub rcx, rax
    rcx = v3065;

    // 0x14280f8fb: add r10, rax
    r10 = v3091;

    // 0x14280f8fe: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14280f911: add r10, rdx
    r10 = v3099;

    // 0x14280f919: mov rdx, rcx
    rdx = v3107;

    // 0x14280f945: mov r13, rdx
    r13 = v3181;

    // 0x14280f94c: add r13, rax
    r13 = v3166;

    // 0x14280f956: mov rdi, r11
    rdi = v3202;

    // 0x14280f95d: add rdi, r13
    rdi = v3194;

    // 0x14280f99f: mov r9, rdi
    r9 = v3215;

    // 0x14280f9f0: mov rax, qword ptr [rbp - 0xc0]
    rax = v3107;

    // 0x14280fa11: mov rax, rsi
    rax = v3232;

    // 0x14280fa88: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x14280fa8f: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x14280faa0: mov rax, rcx
    rax = v3692;

    // 0x14280fab3: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3745;

    // 0x14280fac2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x14280faec: mov r14, qword ptr [rbp - 0x28]
    r14 = v2927;

    // 0x14280faf4: add rax, rdx
    rax = v3804;

    // 0x14280faf7: mov rdx, qword ptr [rdi]
    rdx = v2710;

    // 0x14280fafe: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x14280fb09: mov rdx, qword ptr [rdi + 0x30]
    rdx = v2050;

    // 0x14280fb1f: mov rdx, qword ptr [rdi + 0x50]
    rdx = v2054;

    // 0x14280fb27: mov rdx, qword ptr [rdi + 0x88]
    rdx = v2058;

    // 0x14280fb6d: mov rdx, qword ptr [rdi + 0xf8]
    rdx = v2053;

    // 0x14280fb7b: mov rdx, qword ptr [rdi + 0x120]
    rdx = v2057;

    // 0x14280fb89: mov rbx, qword ptr [rdi + 0x150]
    rbx = v2403;

    // 0x14280fb90: mov rdx, qword ptr [rdi + 0x158]
    rdx = v2059;

    // 0x14280fb9e: mov rdx, qword ptr [rdi + 0x170]
    rdx = v2049;

    // 0x14280fbc7: mov r12, qword ptr [rbp - 0x18]
    r12 = v3046;

    // 0x14280fbcb: mov rcx, r12
    rcx = v4032;

    // 0x14280fbe7: imul rdx, rdi
    rdx = v4046;

    // 0x14280fbeb: mov r9, qword ptr [rbp - 0x40]
    r9 = v2863;

    // 0x14280fc11: mov rcx, r12
    rcx = v4032;

    // 0x14280fc24: imul rdx, rdi
    rdx = v4112;

    // 0x14280fc3b: mov rcx, r12
    rcx = v4032;

    // 0x14280fc4e: imul rdx, rdi
    rdx = v4161;

    // 0x14280fc69: mov rcx, r12
    rcx = v4032;

    // 0x14280fc7c: imul rdx, rdi
    rdx = v4221;

    // 0x14280fc97: mov rcx, r12
    rcx = v4032;

    // 0x14280fcaa: imul rdx, rdi
    rdx = v4281;

    // 0x14280fcc1: mov rcx, r12
    rcx = v4032;

    // 0x14280fcd4: imul rdx, rdi
    rdx = v4330;

    // 0x14280fceb: mov rcx, r12
    rcx = v4032;

    // 0x14280fcfe: imul r8, rdi
    r8 = v4379;

    // 0x14280fd15: mov rcx, r12
    rcx = v4032;

    // 0x14280fd28: imul r8, rdi
    r8 = v4428;

    // 0x14280fd43: mov rax, r12
    rax = v4032;

    // 0x14280fd56: imul rcx, rdi
    rcx = v4488;

    // 0x14280fd5a: mov rax, r9
    rax = v4069;

    // 0x14280fd74: mov rdi, rsi
    rdi = v3759;

    // 0x14280fd77: mov rcx, rax
    rcx = v4500;

    // 0x14280fda1: mov rsi, rbx
    rsi = v3982;

    // 0x14280fda4: sub rbx, rdx
    rbx = t1;

    // 0x14280fda7: add rbx, r9
    rbx = t2;

    // 0x14280fdb2: sub rbx, r8
    rbx = v4589;

    // 0x14280fdbf: add rdx, rbx
    rdx = t3;

    // 0x14280fdd0: mov rdx, rdi
    rdx = v4538;

    // 0x14280fe15: mov r14, rsi
    r14 = v4579;

    // 0x14280fe18: xor r14, r9
    r14 = t4;

    // 0x14280fe1b: imul r14, r9
    r14 = t5;

    // 0x14280fe1f: mov rcx, r14
    rcx = v4719;

    // 0x14280fe22: shr rcx, 0x3c
    rcx = t6;

    // 0x14280fe26: mov r8, r14
    r8 = v4719;

    // 0x14280fe29: shr r8, 0x20
    r8 = t7;

    // 0x14280fe2d: shr r8, cl
    r8 = t8;

    // 0x14280fe3a: mov rbx, rsi
    rbx = v4579;

    // 0x14280fe3d: xor rbx, r12
    rbx = t9;

    // 0x14280fe40: imul rbx, r12
    rbx = t10;

    // 0x14280fe44: mov rcx, rbx
    rcx = v4759;

    // 0x14280fe47: shr rcx, 0x3c
    rcx = t11;

    // 0x14280fe4b: mov rdx, rbx
    rdx = v4759;

    // 0x14280fe4e: shr rdx, 0x20
    rdx = t12;

    // 0x14280fe52: shr rdx, cl
    rdx = t13;

    // 0x14280fe55: xor r8, r14
    r8 = t14;

    // 0x14280fe58: imul r8, r9
    r8 = t15;

    // 0x14280fe5c: xor rdx, rbx
    rdx = t16;

    // 0x14280fe5f: imul rdx, r12
    rdx = t17;

    // 0x14280fe6d: mov r14, rsi
    r14 = v4579;

    // 0x14280fe70: xor r14, rbx
    r14 = t18;

    // 0x14280fe73: imul r14, rbx
    r14 = t19;

    // 0x14280fe77: mov rcx, r14
    rcx = v4821;

    // 0x14280fe7a: shr rcx, 0x3c
    rcx = t20;

    // 0x14280fe7e: mov r9, r14
    r9 = v4821;

    // 0x14280fe81: shr r9, 0x20
    r9 = t21;

    // 0x14280fe85: shr r9, cl
    r9 = t22;

    // 0x14280fe88: xor r9, r14
    r9 = t23;

    // 0x14280fe8b: imul r9, rbx
    r9 = t24;

    // 0x14280fe8f: xor r9, rdx
    r9 = t25;

    // 0x14280fe9c: mov r14, rsi
    r14 = v4579;

    // 0x14280fea6: xor r14, rbx
    r14 = t26;

    // 0x14280fea9: imul r14, rbx
    r14 = t27;

    // 0x14280fead: mov rcx, r14
    rcx = v4890;

    // 0x14280feb0: shr rcx, 0x3c
    rcx = t28;

    // 0x14280feb4: mov r12, r14
    r12 = v4890;

    // 0x14280feb7: shr r12, 0x20
    r12 = t29;

    // 0x14280febb: shr r12, cl
    r12 = t30;

    // 0x14280fec8: xor rcx, r9
    rcx = t31;

    // 0x14280fecb: xor r12, r14
    r12 = t32;

    // 0x14280fece: imul r12, rbx
    r12 = t33;

    // 0x14280fed2: xor r12, rdx
    r12 = t34;

    // 0x14280fedf: xor rbx, r12
    rbx = t35;

    // 0x14280feed: mov rax, qword ptr [rbp - 0x58]
    rax = v3007;

    // 0x14280fef1: mov r9, qword ptr [rbp - 0x10]
    r9 = v4622;

    // 0x14280ff05: xor r8, rdx
    r8 = t36;

    // 0x14280ff19: add r9, r8
    r9 = t37;

    // 0x14280ff1f: or rbx, rcx
    rbx = t38;

    // 0x14280ff22: sete r14b
    r14 = t39;

    // 0x14280ff30: xor rsi, rbx
    rsi = t40;

    // 0x14280ff33: imul rsi, rbx
    rsi = t41;

    // 0x14280ff37: mov rcx, rsi
    rcx = v5061;

    // 0x14280ff3a: shr rcx, 0x3c
    rcx = t42;

    // 0x14280ff3e: mov r12, rsi
    r12 = v5061;

    // 0x14280ff41: shr r12, 0x20
    r12 = t43;

    // 0x14280ff45: shr r12, cl
    r12 = t44;

    // 0x14280ff58: xor r12, rsi
    r12 = t45;

    // 0x14280ff5b: imul r12, rbx
    r12 = t46;

    // 0x14280ff5f: xor r12, rdx
    r12 = t47;

    // 0x14280ff71: sete cl
    rcx = t48;

    // 0x14280ff74: mov rdi, rcx
    rdi = v5129;

    // 0x14280ff81: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3984;

    // 0x14280ff88: mov rsi, rbx
    rsi = v5135;

    // 0x14280ff8b: xor rsi, rdx
    rsi = t49;

    // 0x14280ff8e: imul rsi, rdx
    rsi = t50;

    // 0x14280ff92: mov rcx, rsi
    rcx = v5146;

    // 0x14280ff95: shr rcx, 0x3c
    rcx = t51;

    // 0x14280ff99: mov rax, rsi
    rax = v5146;

    // 0x14280ff9c: shr rax, 0x20
    rax = t52;

    // 0x14280ffa0: shr rax, cl
    rax = t53;

    // 0x14280ffa3: and edi, r14d
    rdi = t54;

    // 0x14280ffa6: mov r8, rdi
    r8 = v5176;

    // 0x14280ffb0: xor rax, rsi
    rax = t55;

    // 0x14280ffb3: imul rax, rdx
    rax = t56;

    // 0x14280ffc1: mov rsi, rbx
    rsi = v5135;

    // 0x14280ffc4: mov rdi, rbx
    rdi = v5135;

    // 0x14280ffc7: xor rsi, rdx
    rsi = t57;

    // 0x14280ffca: imul rsi, rdx
    rsi = t58;

    // 0x14280ffce: mov rcx, rsi
    rcx = v5220;

    // 0x14280ffd1: shr rcx, 0x3c
    rcx = t59;

    // 0x14280ffd5: mov rbx, rsi
    rbx = v5220;

    // 0x14280ffd8: shr rbx, 0x20
    rbx = t60;

    // 0x14280ffdc: shr rbx, cl
    rbx = t61;

    // 0x14280ffdf: xor rbx, rsi
    rbx = t62;

    // 0x14280ffe2: imul rbx, rdx
    rbx = t63;

    // 0x14280ffe6: xor rbx, rax
    rbx = t64;

    // 0x14280fff3: xor r14, rbx
    r14 = t65;

    // 0x142810000: mov rsi, rdi
    rsi = v5211;

    // 0x142810003: mov r10, rdi
    r10 = v5211;

    // 0x142810006: xor rsi, rdx
    rsi = t66;

    // 0x142810009: imul rsi, rdx
    rsi = t67;

    // 0x14281000d: mov rcx, rsi
    rcx = v5289;

    // 0x142810010: shr rcx, 0x3c
    rcx = t68;

    // 0x142810014: mov rbx, rsi
    rbx = v5289;

    // 0x142810017: shr rbx, 0x20
    rbx = t69;

    // 0x14281001b: shr rbx, cl
    rbx = t70;

    // 0x14281001e: xor rbx, rsi
    rbx = t71;

    // 0x142810021: imul rbx, rdx
    rbx = t72;

    // 0x142810025: xor rbx, rax
    rbx = t73;

    // 0x142810032: xor rcx, rbx
    rcx = t74;

    // 0x142810035: imul r9, r8
    r9 = t75;

    // 0x142810039: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x142810047: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2850;

    // 0x14281005e: sub rbx, r9
    rbx = t76;

    // 0x142810061: imul rbx, rsi
    rbx = v5388;

    // 0x142810065: or rcx, r14
    rcx = t77;

    // 0x142810068: sete dl
    rdx = t78;

    // 0x142810075: mov r14, r10
    r14 = v5280;

    // 0x142810078: xor r14, rsi
    r14 = t79;

    // 0x14281007b: imul r14, rsi
    r14 = t80;

    // 0x14281007f: mov rcx, r14
    rcx = v5420;

    // 0x142810082: shr rcx, 0x3c
    rcx = t81;

    // 0x142810086: mov r12, r14
    r12 = v5420;

    // 0x142810089: shr r12, 0x20
    r12 = t82;

    // 0x14281008d: shr r12, cl
    r12 = t83;

    // 0x142810090: xor r12, r14
    r12 = t84;

    // 0x142810093: imul r12, rsi
    r12 = t85;

    // 0x142810097: and dil, dl
    rdi = t86;

    // 0x14281009a: xor r12, rax
    r12 = t87;

    // 0x1428100b4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4181;

    // 0x1428100cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4241;

    // 0x142810119: sete dl
    rdx = t88;

    // 0x14281011c: movzx ecx, dil
    rcx = t89;

    // 0x142810120: and edx, ecx
    rdx = t90;

    // 0x142810122: mov rdi, rdx
    rdi = v5561;

    // 0x142810133: mov rsi, r10
    rsi = v5280;

    // 0x142810136: xor rsi, rdx
    rsi = t91;

    // 0x142810139: imul rsi, rdx
    rsi = t92;

    // 0x14281013d: mov rcx, rsi
    rcx = v5592;

    // 0x142810140: shr rcx, 0x3c
    rcx = t93;

    // 0x142810144: mov r10, rsi
    r10 = v5592;

    // 0x142810147: shr r10, 0x20
    r10 = t94;

    // 0x14281014b: shr r10, cl
    r10 = t95;

    // 0x14281014e: xor r10, rsi
    r10 = t96;

    // 0x142810151: imul r10, rdx
    r10 = t97;

    // 0x142810155: xor r10, rax
    r10 = t98;

    // 0x14281015c: add rbx, r9
    rbx = t99;

    // 0x14281015f: mov rax, r10
    rax = v5632;

    // 0x142810162: sub rax, rbx
    rax = t100;

    // 0x14281016f: add rcx, rax
    rcx = t101;

    // 0x142810172: imul rcx, rdi
    rcx = t102;

    // 0x142810176: mov rsi, rcx
    rsi = v5678;

    // 0x142810183: mov rdx, r8
    rdx = v5550;

    // 0x142810186: xor rdx, rax
    rdx = v5684;

    // 0x14281018d: mov rcx, rdx
    rcx = v5695;

    // 0x142810194: mov r9, rdx
    r9 = v5695;

    // 0x14281019b: shr r9, cl
    r9 = v5710;

    // 0x14281019e: add rsi, rbx
    rsi = t103;

    // 0x1428101b2: mov r10, r8
    r10 = v5550;

    // 0x1428101b5: xor r10, rdx
    r10 = v5743;

    // 0x1428101bc: mov rcx, r10
    rcx = v5754;

    // 0x1428101c3: mov rax, r10
    rax = v5754;

    // 0x1428101d4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x1428101db: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2927;

    // 0x1428101ec: sub rdx, rsi
    rdx = t104;

    // 0x142810218: mov r11, r8
    r11 = v5550;

    // 0x14281021b: xor r11, r9
    r11 = v5854;

    // 0x142810222: mov rcx, r11
    rcx = v5865;

    // 0x142810229: mov rbx, r11
    rbx = v5865;

    // 0x142810261: mov r10, r8
    r10 = v5550;

    // 0x14281026b: xor r10, r9
    r10 = v5941;

    // 0x142810272: mov rcx, r10
    rcx = v5963;

    // 0x142810279: mov r11, r10
    r11 = v5963;

    // 0x1428102a4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4448;

    // 0x1428102bd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4510;

    // 0x1428102cc: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4955;

    // 0x1428102d0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4978;

    // 0x1428102ea: mov rbx, rdi
    rbx = v6070;

    // 0x1428102fb: xor r8, rdi
    r8 = v6090;

    // 0x142810302: mov rcx, r8
    rcx = v6099;

    // 0x142810309: mov r9, r8
    r9 = v6099;

    // 0x142810321: mov rax, r9
    rax = v6139;

    // 0x142810324: sub rax, rsi
    rax = t105;

    // 0x14281032e: sub rax, rdx
    rax = v6159;

    // 0x142810342: add r11, rax
    r11 = t106;

    // 0x14281034f: mov r8, r15
    r8 = v6058;

    // 0x142810352: xor r8, rax
    r8 = v6207;

    // 0x142810359: mov rcx, r8
    rcx = v6218;

    // 0x142810360: mov rdi, r8
    rdi = v6218;

    // 0x142810377: mov r9, r15
    r9 = v6058;

    // 0x14281037a: xor r9, r8
    r9 = v6254;

    // 0x142810381: mov rcx, r9
    rcx = v6265;

    // 0x142810388: mov r10, r9
    r10 = v6265;

    // 0x1428103a4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3007;

    // 0x1428103ae: add r14, rsi
    r14 = v5724;

    // 0x1428103bb: sub r8, r14
    r8 = t107;

    // 0x1428103d9: sete sil
    rsi = t108;

    // 0x1428103eb: mov r9, r15
    r9 = v6058;

    // 0x1428103ee: xor r9, rax
    r9 = v6384;

    // 0x1428103f5: mov rcx, r9
    rcx = v6395;

    // 0x1428103fc: mov r10, r9
    r10 = v6395;

    // 0x142810422: mov rax, rcx
    rax = v6459;

    // 0x14281043a: mov r10, r15
    r10 = v6058;

    // 0x14281043d: xor r10, rdx
    r10 = v6474;

    // 0x142810444: mov rcx, r10
    rcx = v6496;

    // 0x14281044b: mov r12, r10
    r12 = v6496;

    // 0x14281045c: mov r9, qword ptr [rbp - 0x70]
    r9 = v4689;

    // 0x142810460: mov r13, qword ptr [rbp - 0x60]
    r13 = v4993;

    // 0x142810470: and sil, al
    rsi = t108;

    // 0x142810473: and sil, bl
    rsi = t108;

    // 0x14281049a: mov rax, r15
    rax = v6058;

    // 0x14281049d: xor rax, r12
    rax = v6602;

    // 0x1428104a4: mov rcx, rax
    rcx = v6613;

    // 0x1428104ab: mov r13, rax
    r13 = v6613;

    // 0x1428104bf: sub r13, qword ptr [rbp - 0xd8]
    r13 = t109;

    // 0x1428104c6: sub r13, qword ptr [rbp - 0xe0]
    r13 = v6660;

    // 0x1428104cd: sub r13, r11
    r13 = v6668;

    // 0x1428104d0: sub r13, r8
    r13 = v6676;

    // 0x1428104dd: add rax, r13
    rax = t110;

    // 0x1428104e0: add r14, qword ptr [rbp - 0x50]
    r14 = t111;

    // 0x1428104e4: add r14, r8
    r14 = v6702;

    // 0x142810500: add r14, rcx
    r14 = t112;

    // 0x142810503: add r14, rax
    r14 = v6744;

    // 0x142810506: mov r11, r14
    r11 = v6752;

    // 0x142810517: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x14281051e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2863;

    // 0x142810525: mov r8, qword ptr [rbp - 0x88]
    r8 = v3839;

    // 0x14281052c: sub r8, rdi
    r8 = t113;

    // 0x142810539: add r8, rax
    r8 = t114;

    // 0x14281053c: mov r14, qword ptr [rbp - 0x98]
    r14 = v5176;

    // 0x142810543: mov rcx, r14
    rcx = v6814;

    // 0x142810546: imul rcx, r8
    rcx = t115;

    // 0x14281054a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3878;

    // 0x14281054e: sub rdx, rdi
    rdx = t116;

    // 0x142810551: sub rdx, rcx
    rdx = t117;

    // 0x142810554: add rdx, rax
    rdx = t118;

    // 0x142810564: add rsi, rcx
    rsi = t119;

    // 0x142810567: sub rax, rsi
    rax = t120;

    // 0x14281056a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5368;

    // 0x142810571: imul rdx, r9
    rdx = v6840;

    // 0x142810575: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5817;

    // 0x142810579: or rsi, qword ptr [rbp - 0x18]
    rsi = v6070;

    // 0x142810581: mov r13, rsi
    r13 = v6881;

    // 0x142810584: or r13, qword ptr [rbp - 0x38]
    r13 = v5561;

    // 0x142810588: mov rsi, r8
    rsi = v6806;

    // 0x14281058b: sub rsi, rcx
    rsi = t121;

    // 0x14281058e: sub rsi, rdx
    rsi = t122;

    // 0x142810591: imul rsi, r13
    rsi = t123;

    // 0x142810599: sub rax, rdx
    rax = t124;

    // 0x14281059c: sub rax, rsi
    rax = t125;

    // 0x14281059f: mov r8, rsi
    r8 = v6926;

    // 0x1428105ac: add rsi, rax
    rsi = t126;

    // 0x1428105af: add rcx, rdi
    rcx = t127;

    // 0x1428105b2: add rcx, rdx
    rcx = t128;

    // 0x1428105b5: add rcx, r8
    rcx = t129;

    // 0x1428105c2: add rax, rcx
    rax = t130;

    // 0x1428105c5: or r10, qword ptr [rbp - 0x10]
    r10 = v6344;

    // 0x1428105cd: add rax, rsi
    rax = v6995;

    // 0x1428105d0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1428105e0: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3865;

    // 0x1428105e7: mov r8, qword ptr [rbp - 0x90]
    r8 = v3852;

    // 0x1428105ee: sub r8, rdi
    r8 = t131;

    // 0x1428105f1: mov rax, r14
    rax = v6814;

    // 0x1428105f4: imul rax, r8
    rax = t132;

    // 0x14281060c: lea rdx, [rdi + rax]
    rdx = t133;

    // 0x142810610: sub rsi, rdx
    rsi = t134;

    // 0x14281061d: add rcx, rsi
    rcx = t135;

    // 0x142810620: imul rcx, r9
    rcx = v7096;

    // 0x142810624: add rax, rcx
    rax = t136;

    // 0x142810627: sub r8, rax
    r8 = t137;

    // 0x14281062a: imul r8, r13
    r8 = t138;

    // 0x14281063b: sub rax, rdx
    rax = t139;

    // 0x14281063e: sub rax, rcx
    rax = t140;

    // 0x142810641: sub rax, r8
    rax = t141;

    // 0x14281064e: add rsi, rax
    rsi = t142;

    // 0x142810651: add rcx, rdx
    rcx = t143;

    // 0x142810654: add rcx, r8
    rcx = t144;

    // 0x142810662: add rcx, rsi
    rcx = v7179;

    // 0x14281066a: mov r13b, byte ptr [rbp - 5]
    r13 = t145;

    // 0x14281066e: mov eax, r13d
    rax = t146;

    // 0x142810674: or al, bl
    rax = t147;

    // 0x142810686: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5550;

    // 0x14281068d: sub rdi, rcx
    rdi = v7046;

    // 0x1428106a2: or r8, r10
    r8 = v7283;

    // 0x1428106a5: mov rax, rdi
    rax = v7257;

    // 0x1428106a8: imul rax, r8
    rax = v7292;

    // 0x1428106ac: add rax, rcx
    rax = v7294;

    // 0x1428106b4: mov rax, qword ptr [rbp - 0x48]
    rax = v3878;

    // 0x1428106b8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6041;

    // 0x1428106bf: sub rax, rcx
    rax = v7317;

    // 0x1428106c2: imul rax, r8
    rax = v7321;

    // 0x1428106c6: add rax, rcx
    rax = v7329;

    // 0x1428106ce: mov rax, qword ptr [rbp - 0x140]
    rax = v3891;

    // 0x1428106d5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5535;

    // 0x1428106dc: sub rax, rcx
    rax = v7352;

    // 0x1428106df: imul rax, r8
    rax = v7356;

    // 0x1428106e3: add rax, rcx
    rax = v7364;

    // 0x1428106ff: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3917;

    // 0x142810706: sub rdi, r11
    rdi = v7409;

    // 0x14281070e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3904;

    // 0x142810715: sbb rdx, r10
    rdx = v7421;

    // 0x14281071e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3007;

    // 0x142810727: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6459;

    // 0x14281073e: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x142810749: or rcx, rax
    rcx = v7499;

    // 0x14281074c: or rcx, rsi
    rcx = v7501;

    // 0x142810753: mov r9, rdx
    r9 = v7515;

    // 0x142810756: mov rax, rcx
    rax = v7508;

    // 0x14281075c: or rdx, r9
    rdx = v7519;

    // 0x14281075f: add rax, r11
    rax = v7407;

    // 0x14281077f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3943;

    // 0x142810786: sub rdx, r9
    rdx = v7577;

    // 0x14281078e: mov rax, qword ptr [rbp - 0x160]
    rax = v3930;

    // 0x142810795: sbb rax, r10
    rax = v7589;

    // 0x14281079c: mov rdi, rax
    rdi = v7599;

    // 0x14281079f: mov rax, rcx
    rax = v7508;

    // 0x1428107a5: or rdx, rdi
    rdx = v7603;

    // 0x1428107a8: add rax, r9
    rax = v7575;

    // 0x1428107be: mov rax, qword ptr [rbp - 0x188]
    rax = v2820;

    // 0x1428107c5: or rax, qword ptr [rbp - 0x48]
    rax = v7389;

    // 0x1428107c9: or rax, qword ptr [rbp - 0x10]
    rax = v6344;

    // 0x1428107cd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5561;

    // 0x1428107d1: or rax, rbx
    rax = v7673;

    // 0x1428107d4: mov r13, qword ptr [rbp - 0x20]
    r13 = v6881;

    // 0x1428107d8: or rax, r13
    rax = v7675;

    // 0x1428107db: or rax, qword ptr [rbp - 0x28]
    rax = v7684;

    // 0x1428107df: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3107;

    // 0x1428107e6: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3692;

    // 0x1428107f0: imul rcx, rax
    rcx = t148;

    // 0x1428107f4: add rcx, rdx
    rcx = t149;

    // 0x1428107ff: mov rax, qword ptr [rbp - 0x168]
    rax = v3956;

    // 0x142810806: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6024;

    // 0x14281080d: sub rax, rcx
    rax = v7733;

    // 0x142810810: imul rax, r8
    rax = v7737;

    // 0x142810814: add rax, rcx
    rax = v7745;

    // 0x14281081f: mov rax, qword ptr [rbp - 0x170]
    rax = v3969;

    // 0x142810826: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5505;

    // 0x14281082d: sub rax, rcx
    rax = v7768;

    // 0x142810830: imul rax, r8
    rax = v7772;

    // 0x142810834: add rax, rcx
    rax = v7780;

    // 0x14281083f: mov rax, qword ptr [rbp - 0x128]
    rax = v4579;

    // 0x142810846: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5488;

    // 0x14281084d: sub rax, rcx
    rax = v7803;

    // 0x142810850: imul rax, r8
    rax = v7807;

    // 0x142810854: add rax, rcx
    rax = v7815;

    // 0x14281085f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3984;

    // 0x142810866: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5520;

    // 0x14281086d: sub rax, rcx
    rax = v7838;

    // 0x142810870: imul rax, r8
    rax = v7842;

    // 0x142810874: add rax, rcx
    rax = v7850;

    // 0x14281089d: mov rcx, rdx
    rcx = v7885;

    // 0x1428108a3: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3997;

    // 0x1428108aa: sub rdi, rdx
    rdi = t150;

    // 0x1428108b7: add rdi, rsi
    rdi = t151;

    // 0x1428108cb: mov r9, qword ptr [rbp - 0x98]
    r9 = v5176;

    // 0x1428108d2: imul r15, r9
    r15 = t152;

    // 0x1428108e0: imul r8, r9
    r8 = t153;

    // 0x1428108e4: imul r9, rdi
    r9 = t154;

    // 0x1428108e8: mov r10, rcx
    r10 = v7894;

    // 0x1428108eb: sub r10, r9
    r10 = t155;

    // 0x1428108ee: add rax, r10
    rax = t156;

    // 0x1428108f1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5368;

    // 0x1428108f8: imul rax, r11
    rax = v7958;

    // 0x1428108fc: sub rdi, rax
    rdi = t157;

    // 0x1428108ff: sub rdi, r9
    rdi = t158;

    // 0x142810902: imul rdi, qword ptr [rbp - 0x40]
    rdi = t159;

    // 0x142810907: sub rcx, rax
    rcx = t160;

    // 0x14281090a: sub rcx, r9
    rcx = t161;

    // 0x14281090d: mov r10, qword ptr [rbp - 0x68]
    r10 = v6058;

    // 0x142810911: add rcx, r10
    rcx = v8000;

    // 0x142810914: sub rcx, rdi
    rcx = t162;

    // 0x142810917: add rcx, rsi
    rcx = t163;

    // 0x142810922: add r9, rdx
    r9 = t164;

    // 0x142810925: add r9, rax
    r9 = t165;

    // 0x142810928: add r9, rdi
    r9 = t166;

    // 0x142810935: add rax, r9
    rax = t167;

    // 0x142810938: add rax, rcx
    rax = v8064;

    // 0x142810943: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5008;

    // 0x14281094a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5632;

    // 0x14281094e: sub rcx, rsi
    rcx = t168;

    // 0x14281095b: add rax, rcx
    rax = t169;

    // 0x14281095e: imul rax, rbx
    rax = t170;

    // 0x142810962: mov r9, r10
    r9 = v8008;

    // 0x142810965: sub r9, rsi
    r9 = t171;

    // 0x142810968: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3826;

    // 0x14281096c: sub r9, rax
    r9 = t172;

    // 0x14281096f: sub r9, rdx
    r9 = t173;

    // 0x14281097c: add rcx, r9
    rcx = t174;

    // 0x14281097f: add rsi, rdx
    rsi = t175;

    // 0x142810982: add rsi, rax
    rsi = t176;

    // 0x14281098f: add rax, rsi
    rax = t177;

    // 0x142810996: add rax, rcx
    rax = v8173;

    // 0x1428109d6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3712;

    // 0x1428109ed: add rcx, rax
    rcx = v8260;

    // 0x142810a02: add rax, r8
    rax = t178;

    // 0x142810a05: imul rax, r11
    rax = v8289;

    // 0x142810a09: sub r8, rax
    r8 = t179;

    // 0x142810a16: add rcx, r8
    rcx = t180;

    // 0x142810a19: imul rcx, rbx
    rcx = t181;

    // 0x142810a1d: sub r8, rcx
    r8 = t182;

    // 0x142810a2a: add rdx, r8
    rdx = t183;

    // 0x142810a31: sub r8, rdx
    r8 = v8323;

    // 0x142810a3e: add rsi, r8
    rsi = t184;

    // 0x142810a46: sub r8, rsi
    r8 = v8345;

    // 0x142810a53: add r9, r8
    r9 = t185;

    // 0x142810a5b: mov rdi, r15
    rdi = v7934;

    // 0x142810a5e: add rdi, r10
    rdi = t186;

    // 0x142810a61: add rdi, rax
    rdi = t187;

    // 0x142810a64: add rdi, rcx
    rdi = t188;

    // 0x142810a67: add rdi, rdx
    rdi = v8407;

    // 0x142810a6a: add rdi, rsi
    rdi = v8415;

    // 0x142810a6d: add rdi, r9
    rdi = v8423;

    // 0x142810a7a: add rax, rdi
    rax = t189;

    // 0x142810a7d: add rax, qword ptr [rbp - 0x70]
    rax = t190;

    // 0x142810a88: pop rbp
    rbp = v2057;

    // 0x14048d813: mov rsp, r12
    rsp = v7022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7014;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7202;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7298;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7333;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7368;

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
    rax = v7714;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7749;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7784;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7819;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7854;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8072;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048d823: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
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
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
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
    *(uint8_t*)0x7fff001fee97 = t205;
    *(uint8_t*)0x7fff001fee96 = t206;
    *(uint8_t*)0x7fff001fee95 = t207;
    *(uint8_t*)0x7fff001fee94 = t208;
    *(uint8_t*)0x7fff001fee93 = t209;
    *(uint8_t*)0x7fff001fee92 = t210;
    *(uint8_t*)0x7fff001fee91 = t211;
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
    *(uint8_t*)0x7fff001feecf = t212;
    *(uint8_t*)0x7fff001feece = t213;
    *(uint8_t*)0x7fff001feecd = t214;
    *(uint8_t*)0x7fff001feecc = t215;
    *(uint8_t*)0x7fff001feecb = t216;
    *(uint8_t*)0x7fff001feeca = t217;
    *(uint8_t*)0x7fff001feec9 = t218;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t219;
    *(uint8_t*)0x7fff001fee26 = t220;
    *(uint8_t*)0x7fff001fee25 = t221;
    *(uint8_t*)0x7fff001fee24 = t222;
    *(uint8_t*)0x7fff001fee23 = t223;
    *(uint8_t*)0x7fff001fee22 = t224;
    *(uint8_t*)0x7fff001fee21 = t225;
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
    *(uint8_t*)0x7fff001fef2f = t226;
    *(uint8_t*)0x7fff001fef2e = t227;
    *(uint8_t*)0x7fff001fef2d = t228;
    *(uint8_t*)0x7fff001fef2c = t229;
    *(uint8_t*)0x7fff001fef2b = t230;
    *(uint8_t*)0x7fff001fef2a = t231;
    *(uint8_t*)0x7fff001fef29 = t232;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t233;
    *(uint8_t*)0x7fff001fef3e = t234;
    *(uint8_t*)0x7fff001fef3d = t235;
    *(uint8_t*)0x7fff001fef3c = t236;
    *(uint8_t*)0x7fff001fef3b = t237;
    *(uint8_t*)0x7fff001fef3a = t238;
    *(uint8_t*)0x7fff001fef39 = t239;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t240;
    *(uint8_t*)0x7fff001fef46 = t241;
    *(uint8_t*)0x7fff001fef45 = t242;
    *(uint8_t*)0x7fff001fef44 = t243;
    *(uint8_t*)0x7fff001fef43 = t244;
    *(uint8_t*)0x7fff001fef42 = t245;
    *(uint8_t*)0x7fff001fef41 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef97 = t254;
    *(uint8_t*)0x7fff001fef96 = t255;
    *(uint8_t*)0x7fff001fef95 = t256;
    *(uint8_t*)0x7fff001fef94 = t257;
    *(uint8_t*)0x7fff001fef93 = t258;
    *(uint8_t*)0x7fff001fef92 = t259;
    *(uint8_t*)0x7fff001fef91 = t260;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t261;
    *(uint8_t*)0x7fff001fef9e = t262;
    *(uint8_t*)0x7fff001fef9d = t263;
    *(uint8_t*)0x7fff001fef9c = t264;
    *(uint8_t*)0x7fff001fef9b = t265;
    *(uint8_t*)0x7fff001fef9a = t266;
    *(uint8_t*)0x7fff001fef99 = t267;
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
    *(uint8_t*)0x7fff001fefb7 = t268;
    *(uint8_t*)0x7fff001fefb6 = t269;
    *(uint8_t*)0x7fff001fefb5 = t270;
    *(uint8_t*)0x7fff001fefb4 = t271;
    *(uint8_t*)0x7fff001fefb3 = t272;
    *(uint8_t*)0x7fff001fefb2 = t273;
    *(uint8_t*)0x7fff001fefb1 = t274;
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

    // 0x1403fc018: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c5ece7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c5ecf8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14280f7e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14280f815: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x21c071ba980935d7;

    // 0x14280f81c: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2820;

    // 0x14280f82f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x21c071ba980935d8;

    // 0x14280f836: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2850;

    // 0x14280f86d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfdb8824e48d50f33;

    // 0x14280f870: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14280f880: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfdb8824e48d50f34;

    // 0x14280f887: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x14280f8bb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x77298d2095d65d00;

    // 0x14280f8be: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x60;
    *(uint8_t*)0x7fff001fee06 = 0xe3;
    *(uint8_t*)0x7fff001fee05 = 0xd0;
    *(uint8_t*)0x7fff001fee04 = 0x1d;
    *(uint8_t*)0x7fff001fee03 = 0xa4;
    *(uint8_t*)0x7fff001fee02 = 0xa;
    *(uint8_t*)0x7fff001fee01 = 0x57;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x14280f8c8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3007;

    // 0x14280f8d3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14280f8da: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x14280f8e1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3046;

    // 0x14280f906: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3107;

    // 0x14280f93a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3166;

    // 0x14280f9b2: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14280f9c3: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280f9ca: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x2a3e8f;

    // 0x14280fa1a: cmp qword ptr [rbp - 0x50], r13
    *(bytes<0>*)<sym> = v3166;

    // 0x14280fa21: cmp rsi, r13
    *(bytes<0>*)<sym> = v3232;

    // 0x14280fa40: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280fa4d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14280fa5f: cmp r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x5c706b;

    // 0x14280fa81: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xe3;
    *(uint8_t*)0x7fff001fecbe = 0xb3;
    *(uint8_t*)0x7fff001fecbd = 0x6e;
    *(uint8_t*)0x7fff001fecbc = 0x38;
    *(uint8_t*)0x7fff001fecbb = 0x35;
    *(uint8_t*)0x7fff001fecba = 0xaa;
    *(uint8_t*)0x7fff001fecb9 = 0x3e;
    *(uint64_t*)0x7fff001fecb8 = v3692;

    // 0x14280fa96: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3712;

    // 0x14280fafa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xcf;
    *(uint8_t*)0x7fff001fede6 = 0x79;
    *(uint8_t*)0x7fff001fede5 = 0xae;
    *(uint8_t*)0x7fff001fede4 = 0xd6;
    *(uint8_t*)0x7fff001fede3 = 0x75;
    *(uint8_t*)0x7fff001fede2 = 0xe4;
    *(uint8_t*)0x7fff001fede1 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v3826;

    // 0x14280fb02: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t275;
    *(uint8_t*)0x7fff001fedae = t276;
    *(uint8_t*)0x7fff001fedad = t277;
    *(uint8_t*)0x7fff001fedac = t278;
    *(uint8_t*)0x7fff001fedab = t279;
    *(uint8_t*)0x7fff001fedaa = t280;
    *(uint8_t*)0x7fff001feda9 = t281;
    *(uint64_t*)0x7fff001feda8 = v3839;

    // 0x14280fb0d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t282;
    *(uint8_t*)0x7fff001feda6 = t283;
    *(uint8_t*)0x7fff001feda5 = t284;
    *(uint8_t*)0x7fff001feda4 = t285;
    *(uint8_t*)0x7fff001feda3 = t286;
    *(uint8_t*)0x7fff001feda2 = t287;
    *(uint8_t*)0x7fff001feda1 = t288;
    *(uint64_t*)0x7fff001feda0 = v3852;

    // 0x14280fb18: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3865;

    // 0x14280fb23: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t289;
    *(uint8_t*)0x7fff001fedee = t290;
    *(uint8_t*)0x7fff001feded = t291;
    *(uint8_t*)0x7fff001fedec = t292;
    *(uint8_t*)0x7fff001fedeb = t293;
    *(uint8_t*)0x7fff001fedea = t294;
    *(uint8_t*)0x7fff001fede9 = t295;
    *(uint64_t*)0x7fff001fede8 = v3878;

    // 0x14280fb2e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t296;
    *(uint8_t*)0x7fff001fecf6 = t297;
    *(uint8_t*)0x7fff001fecf5 = t298;
    *(uint8_t*)0x7fff001fecf4 = t299;
    *(uint8_t*)0x7fff001fecf3 = t300;
    *(uint8_t*)0x7fff001fecf2 = t301;
    *(uint8_t*)0x7fff001fecf1 = t302;
    *(uint64_t*)0x7fff001fecf0 = v3891;

    // 0x14280fb3c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3904;

    // 0x14280fb4a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3917;

    // 0x14280fb58: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3930;

    // 0x14280fb66: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3943;

    // 0x14280fb74: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t303;
    *(uint8_t*)0x7fff001fecce = t304;
    *(uint8_t*)0x7fff001feccd = t305;
    *(uint8_t*)0x7fff001feccc = t306;
    *(uint8_t*)0x7fff001feccb = t307;
    *(uint8_t*)0x7fff001fecca = t308;
    *(uint8_t*)0x7fff001fecc9 = t309;
    *(uint64_t*)0x7fff001fecc8 = v3956;

    // 0x14280fb82: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t310;
    *(uint8_t*)0x7fff001fecc6 = t311;
    *(uint8_t*)0x7fff001fecc5 = t312;
    *(uint8_t*)0x7fff001fecc4 = t313;
    *(uint8_t*)0x7fff001fecc3 = t314;
    *(uint8_t*)0x7fff001fecc2 = t315;
    *(uint8_t*)0x7fff001fecc1 = t316;
    *(uint64_t*)0x7fff001fecc0 = v3969;

    // 0x14280fb97: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t317;
    *(uint8_t*)0x7fff001fed8e = t318;
    *(uint8_t*)0x7fff001fed8d = t319;
    *(uint8_t*)0x7fff001fed8c = t320;
    *(uint8_t*)0x7fff001fed8b = t321;
    *(uint8_t*)0x7fff001fed8a = t322;
    *(uint8_t*)0x7fff001fed89 = t323;
    *(uint64_t*)0x7fff001fed88 = v3984;

    // 0x14280fba5: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t324;
    *(uint8_t*)0x7fff001fecb6 = t325;
    *(uint8_t*)0x7fff001fecb5 = t326;
    *(uint8_t*)0x7fff001fecb4 = t327;
    *(uint8_t*)0x7fff001fecb3 = t328;
    *(uint8_t*)0x7fff001fecb2 = t329;
    *(uint8_t*)0x7fff001fecb1 = t330;
    *(uint64_t*)0x7fff001fecb0 = v3997;

    // 0x14280fbb6: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0xe3;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0x6e;
    *(uint8_t*)0x7fff001ff00c = 0x38;
    *(uint8_t*)0x7fff001ff00b = 0x35;
    *(uint8_t*)0x7fff001ff00a = 0xaa;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v3818;

    // 0x14280fc58: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4181;

    // 0x14280fc86: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4241;

    // 0x14280fd32: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4448;

    // 0x14280fd63: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4510;

    // 0x14280fdae: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4597;

    // 0x14280fdc2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v4622;

    // 0x14280fe07: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4689;

    // 0x14280fe9f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t338;
    *(uint8_t*)0x7fff001fed0e = t339;
    *(uint8_t*)0x7fff001fed0d = t340;
    *(uint8_t*)0x7fff001fed0c = t341;
    *(uint8_t*)0x7fff001fed0b = t342;
    *(uint8_t*)0x7fff001fed0a = t343;
    *(uint8_t*)0x7fff001fed09 = t344;
    *(uint64_t*)0x7fff001fed08 = v4579;

    // 0x14280fee9: add qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4955;

    // 0x14280fef9: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4978;

    // 0x14280ff01: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4993;

    // 0x14280ff08: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t345;
    *(uint8_t*)0x7fff001fecfe = t346;
    *(uint8_t*)0x7fff001fecfd = t347;
    *(uint8_t*)0x7fff001fecfc = t348;
    *(uint8_t*)0x7fff001fecfb = t349;
    *(uint8_t*)0x7fff001fecfa = t350;
    *(uint8_t*)0x7fff001fecf9 = t351;
    *(uint64_t*)0x7fff001fecf8 = v5008;

    // 0x14280ff6e: cmp r12, rax
    *(bytes<0>*)<sym> = t352;

    // 0x14280ffa3: and edi, r14d
    *(bytes<0>*)<sym> = t353;

    // 0x14280ffa9: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t354;
    *(uint8_t*)0x7fff001fed9e = t355;
    *(uint8_t*)0x7fff001fed9d = t356;
    *(uint8_t*)0x7fff001fed9c = t357;
    *(uint8_t*)0x7fff001fed9b = t358;
    *(uint8_t*)0x7fff001fed9a = t359;
    *(uint8_t*)0x7fff001fed99 = t360;
    *(uint64_t*)0x7fff001fed98 = v5176;

    // 0x142810042: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x4;

    // 0x14281004d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5368;

    // 0x1428100a7: cmp r12, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1428100bc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5488;

    // 0x1428100d5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5505;

    // 0x1428100ea: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5520;

    // 0x1428100ff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5535;

    // 0x14281011c: movzx ecx, dil
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x142810120: and edx, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x142810125: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t365;
    *(uint8_t*)0x7fff001fedfe = t366;
    *(uint8_t*)0x7fff001fedfd = t367;
    *(uint8_t*)0x7fff001fedfc = t368;
    *(uint8_t*)0x7fff001fedfb = t369;
    *(uint8_t*)0x7fff001fedfa = t370;
    *(uint8_t*)0x7fff001fedf9 = t371;
    *(uint64_t*)0x7fff001fedf8 = v5561;

    // 0x142810158: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t372;
    *(uint8_t*)0x7fff001fedb6 = t373;
    *(uint8_t*)0x7fff001fedb5 = t374;
    *(uint8_t*)0x7fff001fedb4 = t375;
    *(uint8_t*)0x7fff001fedb3 = t376;
    *(uint8_t*)0x7fff001fedb2 = t377;
    *(uint8_t*)0x7fff001fedb1 = t378;
    *(uint64_t*)0x7fff001fedb0 = v5632;

    // 0x1428101f2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5817;

    // 0x14281020a: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14281024a: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x142810264: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5550;

    // 0x142810297: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x21724afbcd060dc8;

    // 0x1428102ac: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6024;

    // 0x1428102c5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6041;

    // 0x1428102e1: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1428102ed: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6070;

    // 0x14281031d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x47;
    *(uint8_t*)0x7fff001fedbe = 0x2a;
    *(uint8_t*)0x7fff001fedbd = 0x91;
    *(uint8_t*)0x7fff001fedbc = 0x37;
    *(uint8_t*)0x7fff001fedbb = 0xdb;
    *(uint8_t*)0x7fff001fedba = 0x37;
    *(uint8_t*)0x7fff001fedb9 = 0x39;
    *(uint64_t*)0x7fff001fedb8 = v6139;

    // 0x142810327: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t379;
    *(uint8_t*)0x7fff001fed5e = t380;
    *(uint8_t*)0x7fff001fed5d = t381;
    *(uint8_t*)0x7fff001fed5c = t382;
    *(uint8_t*)0x7fff001fed5b = t383;
    *(uint8_t*)0x7fff001fed5a = t384;
    *(uint8_t*)0x7fff001fed59 = t385;
    *(uint64_t*)0x7fff001fed58 = v5724;

    // 0x142810331: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5830;

    // 0x1428103c1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6344;

    // 0x1428103d6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9cbbc09dca5f8a3c;

    // 0x1428103dd: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14281041c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3a01f6a7f97b0c53;

    // 0x142810425: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6459;

    // 0x142810436: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6058;

    // 0x142810464: mov qword ptr [r13 + rcx], r9
    *(uint8_t*)0x7fff001fed67 = 0x87;
    *(uint8_t*)0x7fff001fed66 = 0x97;
    *(uint8_t*)0x7fff001fed65 = 0x8;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0x69;
    *(uint8_t*)0x7fff001fed62 = 0xf;
    *(uint8_t*)0x7fff001fed61 = 0xd4;
    *(uint64_t*)0x7fff001fed60 = v6527;

    // 0x142810485: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbcf501f4cff8874b;

    // 0x14281048d: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1428104f2: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6720;

    // 0x142810509: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t386;
    *(uint8_t*)0x7fff001fedc6 = t387;
    *(uint8_t*)0x7fff001fedc5 = t388;
    *(uint8_t*)0x7fff001fedc4 = t389;
    *(uint8_t*)0x7fff001fedc3 = t390;
    *(uint8_t*)0x7fff001fedc2 = t391;
    *(uint8_t*)0x7fff001fedc1 = t392;
    *(uint64_t*)0x7fff001fedc0 = v6752;

    // 0x14281057d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6881;

    // 0x142810595: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t393;
    *(uint8_t*)0x7fff001fedf6 = t394;
    *(uint8_t*)0x7fff001fedf5 = t395;
    *(uint8_t*)0x7fff001fedf4 = t396;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v6901;

    // 0x1428105d7: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t397;
    *(uint8_t*)0x7fff001fee46 = t398;
    *(uint8_t*)0x7fff001fee45 = t399;
    *(uint8_t*)0x7fff001fee44 = t400;
    *(uint8_t*)0x7fff001fee43 = t401;
    *(uint8_t*)0x7fff001fee42 = t402;
    *(uint8_t*)0x7fff001fee41 = t403;
    *(uint64_t*)0x7fff001fee40 = v6760;

    // 0x1428105db: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v7014;

    // 0x142810605: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x73;
    *(uint8_t*)0x7fff001feda6 = 0xd1;
    *(uint8_t*)0x7fff001feda5 = 0x18;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0xc2;
    *(uint8_t*)0x7fff001feda2 = 0x40;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v7066;

    // 0x142810657: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7003;

    // 0x142810665: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
    *(uint64_t*)0x7fff001fee70 = v7202;

    // 0x14281066e: mov eax, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x1428106af: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7298;

    // 0x1428106c9: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
    *(uint64_t*)0x7fff001fee90 = v7333;

    // 0x1428106e6: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
    *(uint64_t*)0x7fff001feec8 = v7368;

    // 0x1428106f6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7389;

    // 0x142810765: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v7535;

    // 0x14281076d: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7543;

    // 0x1428107ae: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7619;

    // 0x1428107b6: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7627;

    // 0x1428107f7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
    *(uint64_t*)0x7fff001fef30 = v7714;

    // 0x142810817: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v7749;

    // 0x142810837: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
    *(uint64_t*)0x7fff001fef60 = v7784;

    // 0x142810857: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t454;
    *(uint8_t*)0x7fff001fef96 = t455;
    *(uint8_t*)0x7fff001fef95 = t456;
    *(uint8_t*)0x7fff001fef94 = t457;
    *(uint8_t*)0x7fff001fef93 = t458;
    *(uint8_t*)0x7fff001fef92 = t459;
    *(uint8_t*)0x7fff001fef91 = t460;
    *(uint64_t*)0x7fff001fef90 = v7819;

    // 0x142810877: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v7854;

    // 0x14281093b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
    *(uint64_t*)0x7fff001fefb0 = v8072;

    // 0x142810999: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t475;
    *(uint8_t*)0x7fff001fefde = t476;
    *(uint8_t*)0x7fff001fefdd = t477;
    *(uint8_t*)0x7fff001fefdc = t478;
    *(uint8_t*)0x7fff001fefdb = t479;
    *(uint8_t*)0x7fff001fefda = t480;
    *(uint8_t*)0x7fff001fefd9 = t481;
    *(uint64_t*)0x7fff001fefd8 = v8185;

    // 0x1428109bb: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x63;
    *(uint8_t*)0x7fff001fefe6 = 0x48;
    *(uint8_t*)0x7fff001fefe5 = 0xc7;
    *(uint8_t*)0x7fff001fefe4 = 0x78;
    *(uint8_t*)0x7fff001fefe3 = 0x78;
    *(uint8_t*)0x7fff001fefe2 = 0xb6;
    *(uint8_t*)0x7fff001fefe1 = 0x69;
    *(uint64_t*)0x7fff001fefe0 = v8215;

    // 0x1428109f0: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0x93;
    *(uint64_t*)0x7fff001fefe8 = v8268;

    // 0x14048d816: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x14048d81b;

    // 0x14048d823: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x14048d827;

    // 0xe3b36e3835aa3e8f: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t482;
    *(uint8_t*)0xe3b36e3835aa3e8f = t482;

    // 0xe3b36e3835aa3e91: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t483;
    *(uint8_t*)0xe3b36e3835aa3e8f = t483;

    // 0xe3b36e3835aa3e93: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t484;
    *(uint8_t*)0xe3b36e3835aa3e8f = t484;

    // 0xe3b36e3835aa3e95: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t485;
    *(uint8_t*)0xe3b36e3835aa3e8f = t485;

    // 0xe3b36e3835aa3e97: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t486;
    *(uint8_t*)0xe3b36e3835aa3e8f = t486;

    // 0xe3b36e3835aa3e99: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t487;
    *(uint8_t*)0xe3b36e3835aa3e8f = t487;

    // 0xe3b36e3835aa3e9b: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t488;
    *(uint8_t*)0xe3b36e3835aa3e8f = t488;

    // 0xe3b36e3835aa3e9d: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t489;
    *(uint8_t*)0xe3b36e3835aa3e8f = t489;

    // 0xe3b36e3835aa3e9f: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t490;
    *(uint8_t*)0xe3b36e3835aa3e8f = t490;

    // 0xe3b36e3835aa3ea1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t491;
    *(uint8_t*)0xe3b36e3835aa3e8f = t491;

    // 0xe3b36e3835aa3ea3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t492;
    *(uint8_t*)0xe3b36e3835aa3e8f = t492;

    // 0xe3b36e3835aa3ea5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t493;
    *(uint8_t*)0xe3b36e3835aa3e8f = t493;

    // 0xe3b36e3835aa3ea7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t494;
    *(uint8_t*)0xe3b36e3835aa3e8f = t494;

    // 0xe3b36e3835aa3ea9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t495;
    *(uint8_t*)0xe3b36e3835aa3e8f = t495;

    // 0xe3b36e3835aa3eab: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t496;
    *(uint8_t*)0xe3b36e3835aa3e8f = t496;

    // 0xe3b36e3835aa3ead: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t497;
    *(uint8_t*)0xe3b36e3835aa3e8f = t497;

    // 0xe3b36e3835aa3eaf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t498;
    *(uint8_t*)0xe3b36e3835aa3e8f = t498;

    // 0xe3b36e3835aa3eb1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t499;
    *(uint8_t*)0xe3b36e3835aa3e8f = t499;

    // 0xe3b36e3835aa3eb3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t500;
    *(uint8_t*)0xe3b36e3835aa3e8f = t500;

    // 0xe3b36e3835aa3eb5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t501;
    *(uint8_t*)0xe3b36e3835aa3e8f = t501;

    // 0xe3b36e3835aa3eb7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t502;
    *(uint8_t*)0xe3b36e3835aa3e8f = t502;

    // 0xe3b36e3835aa3eb9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t503;
    *(uint8_t*)0xe3b36e3835aa3e8f = t503;

    // 0xe3b36e3835aa3ebb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t504;
    *(uint8_t*)0xe3b36e3835aa3e8f = t504;

    // 0xe3b36e3835aa3ebd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t505;
    *(uint8_t*)0xe3b36e3835aa3e8f = t505;

    // 0xe3b36e3835aa3ebf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t506;
    *(uint8_t*)0xe3b36e3835aa3e8f = t506;

    // 0xe3b36e3835aa3ec1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t507;
    *(uint8_t*)0xe3b36e3835aa3e8f = t507;

    // 0xe3b36e3835aa3ec3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t508;
    *(uint8_t*)0xe3b36e3835aa3e8f = t508;

    // 0xe3b36e3835aa3ec5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t509;
    *(uint8_t*)0xe3b36e3835aa3e8f = t509;

    // 0xe3b36e3835aa3ec7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t510;
    *(uint8_t*)0xe3b36e3835aa3e8f = t510;

    // 0xe3b36e3835aa3ec9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t511;
    *(uint8_t*)0xe3b36e3835aa3e8f = t511;

    // 0xe3b36e3835aa3ecb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t512;
    *(uint8_t*)0xe3b36e3835aa3e8f = t512;

    // 0xe3b36e3835aa3ecd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t513;
    *(uint8_t*)0xe3b36e3835aa3e8f = t513;

    // 0xe3b36e3835aa3ecf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t514;
    *(uint8_t*)0xe3b36e3835aa3e8f = t514;

    // 0xe3b36e3835aa3ed1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t515;
    *(uint8_t*)0xe3b36e3835aa3e8f = t515;

    // 0xe3b36e3835aa3ed3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t516;
    *(uint8_t*)0xe3b36e3835aa3e8f = t516;

    // 0xe3b36e3835aa3ed5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t517;
    *(uint8_t*)0xe3b36e3835aa3e8f = t517;

    // 0xe3b36e3835aa3ed7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t518;
    *(uint8_t*)0xe3b36e3835aa3e8f = t518;

    // 0xe3b36e3835aa3ed9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t519;
    *(uint8_t*)0xe3b36e3835aa3e8f = t519;

    // 0xe3b36e3835aa3edb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t520;
    *(uint8_t*)0xe3b36e3835aa3e8f = t520;

    // 0xe3b36e3835aa3edd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t521;
    *(uint8_t*)0xe3b36e3835aa3e8f = t521;

    // 0xe3b36e3835aa3edf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t522;
    *(uint8_t*)0xe3b36e3835aa3e8f = t522;

    // 0xe3b36e3835aa3ee1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t523;
    *(uint8_t*)0xe3b36e3835aa3e8f = t523;

    // 0xe3b36e3835aa3ee3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t524;
    *(uint8_t*)0xe3b36e3835aa3e8f = t524;
```
