# Devirtualized pseudocode — chain driver_1403cace4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cace4` |
| seed | `0xd9602d1f40d30966` |
| insns_emulated | `3558` |
| expected_insns | `1019` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25922` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 983 |
| raw mem_writes | 6102 |
| stmts after lifting | 2289 |
| constant-only writes before fold | 1382 |
| constant-only writes after fold  | 1382 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25924
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2879)
    t2 = zext<?>(v2882)
    t3 = (v2914 * v2890)
    t4 = (v2959 + v2922)
    t5 = (v2994 * v2890)
    t6 = (v3040 + v3015)
    t7 = (v3093 * v2890)
    t8 = (v3123 + v3101)
    t9 = (v5231 ^ v5227)
   t10 = (v5233 * v5227)
   t11 = (v5244 >> 0x3c)
   t12 = (v5272 >> 0x20)
   t13 = zext<?>(v5283)
   t14 = (v5276 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
   t15 = (v5229 ^ v5312)
   t16 = (v5314 * v5312)
   t17 = (v5325 >> 0x3c)
   t18 = (v5334 >> 0x20)
   t19 = zext<?>(v5345)
   t20 = (v5338 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
   t21 = (v5286 ^ v5240)
   t22 = (v5355 * v5227)
   t23 = (v5348 ^ v5321)
   t24 = (v5366 * v5312)
   t25 = concat(extract<63:8>(v5449), (extract<7:0>(v2882) & 0x1))
   t26 = (v5373 ^ v5362)
   t27 = (v5487 ^ v5483)
   t28 = (v5489 * v5483)
   t29 = (v5500 >> 0x3c)
   t30 = (v5509 >> 0x20)
   t31 = zext<?>(v5520)
   t32 = (v5513 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
   t33 = (v5523 ^ v5496)
   t34 = (v5530 * v5483)
   t35 = (v5537 ^ v5362)
   t36 = concat(0x0, ((v5556 == 0) ? 0x1 : 0x0))
   t37 = (v5671 ^ v5669)
   t38 = (v5673 * v5669)
   t39 = (v5684 >> 0x3c)
   t40 = (v5693 >> 0x20)
   t41 = zext<?>(v5704)
   t42 = (v5697 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
   t43 = (v5707 ^ v5680)
   t44 = (v5731 * v5669)
   t45 = (v5738 ^ v5362)
   t46 = concat(extract<63:8>(v5716), ((v5757 == 0) ? 0x1 : 0x0))
   t47 = concat(0x8cc4934351ed08, ((v5477 == 0) ? 0x1 : 0x0))
   t48 = concat(0x8cc4934351ed08, (((v5477 == 0) ? 0x1 : 0x0) | ((v5556 == 0) ? 0x1 : 0x0)))
   t49 = concat(0x8cc4934351ed08, ((((v5477 == 0) ? 0x1 : 0x0) | ((v5556 == 0) ? 0x1 : 0x0)) | ((v5757 == 0) ? 0x1 : 0x0)))
   t50 = zext<?>(v5838)
   t51 = zext<?>(v5849)
   t52 = zext<?>(v5852)
   t53 = (v5775 * v5853)
   t54 = (v5819 + v5860)
   t55 = -(v5573)
   t56 = (v5899 + v5959)
   t57 = -(v5959)
   t58 = (v5971 * v5864)
   t59 = (v5979 + v5963)
   t60 = (v6000 - v6002)
   t61 = (v6004 * v6021)
   t62 = (v6041 + v6002)
   t63 = (v6075 & v6085)
   t64 = (v5627 >> 0x2a)
   t65 = zext<?>(v6119)
   t66 = zext<?>(v6135)
   t67 = zext<?>(v6159)
   t68 = (v6160 << 0x2a)
   t69 = (v6182 - v6175)
   t70 = (v6184 * v6021)
   t71 = (v6192 + v6175)
   t72 = (v6333 * v6021)
   t73 = zext<?>(v6553)
   t74 = zext<?>(v6563)
   t75 = zext<?>(v6588)
   t76 = zext<?>(v6593)
   t77 = (0x774f9 + (v6774 + v6776))
   t78 = concat(0x9258335d92, ((v5757 == 0) ? 0x1 : 0x0))
   t79 = concat(0x9258335d92, (((v5757 == 0) ? 0x1 : 0x0) | ((v5477 == 0) ? 0x1 : 0x0)))
   t80 = concat(0x9258335d92, ((((v5757 == 0) ? 0x1 : 0x0) | ((v5477 == 0) ? 0x1 : 0x0)) | ((v5556 == 0) ? 0x1 : 0x0)))
   t81 = zext<?>(v6943)
   t82 = zext<?>(v6946)
   t83 = (v6998 * v6947)
   t84 = (v7010 >> 0x20)
   t85 = zext<?>(v7153)
   t86 = zext<?>(v7158)
   t87 = (v7279 * v6947)
   t88 = (v7287 + v7261)
   t89 = (v7291 >> 0x20)
   t90 = zext<?>(v7378)
   t91 = zext<?>(v7391)
   t92 = (v7467 * v6947)
   t93 = (v7475 + v7459)
   t94 = (v7479 >> 0x20)
   t95 = (v7642 * v5864)
   t96 = (v7694 + v7650)
   t97 = (v7710 + v7702)
   t98 = (v7712 + v6778)
   t99 = (v7896 * v7894)
  t100 = (v7902 >> 0x20)
  t101 = (v7911 >> 0x3c)
  t102 = (v7904 >> (zext<64>(extract<7:0>(v7913)) & 0x3f))
  t103 = (v7920 ^ v7898)
  t104 = (v7929 * v7894)
  t105 = (v7936 ^ v7890)
  t106 = (v7892 << 0x30)
  t107 = (v7947 | v7786)
  t108 = (v7961 * v7940)
  t109 = -(v7963)
  t110 = (v7979 * v7940)
  t111 = (v7985 ^ v7890)
  t112 = (v7987 ^ v7981)
  t113 = (v8001 * v7940)
  t114 = (v8007 - v8003)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2050)
  t123 = extract<55:48>(v2050)
  t124 = extract<47:40>(v2050)
  t125 = extract<39:32>(v2050)
  t126 = extract<31:24>(v2050)
  t127 = extract<23:16>(v2050)
  t128 = extract<15:8>(v2050)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2058)
  t137 = extract<55:48>(v2058)
  t138 = extract<47:40>(v2058)
  t139 = extract<39:32>(v2058)
  t140 = extract<31:24>(v2058)
  t141 = extract<23:16>(v2058)
  t142 = extract<15:8>(v2058)
  t143 = extract<63:56>(v2056)
  t144 = extract<55:48>(v2056)
  t145 = extract<47:40>(v2056)
  t146 = extract<39:32>(v2056)
  t147 = extract<31:24>(v2056)
  t148 = extract<23:16>(v2056)
  t149 = extract<15:8>(v2056)
  t150 = extract<63:56>(v2051)
  t151 = extract<55:48>(v2051)
  t152 = extract<47:40>(v2051)
  t153 = extract<39:32>(v2051)
  t154 = extract<31:24>(v2051)
  t155 = extract<23:16>(v2051)
  t156 = extract<15:8>(v2051)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2055)
  t165 = extract<55:48>(v2055)
  t166 = extract<47:40>(v2055)
  t167 = extract<39:32>(v2055)
  t168 = extract<31:24>(v2055)
  t169 = extract<23:16>(v2055)
  t170 = extract<15:8>(v2055)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2403)
  t179 = extract<55:48>(v2403)
  t180 = extract<47:40>(v2403)
  t181 = extract<39:32>(v2403)
  t182 = extract<31:24>(v2403)
  t183 = extract<23:16>(v2403)
  t184 = extract<15:8>(v2403)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2049)
  t193 = extract<55:48>(v2049)
  t194 = extract<47:40>(v2049)
  t195 = extract<39:32>(v2049)
  t196 = extract<31:24>(v2049)
  t197 = extract<23:16>(v2049)
  t198 = extract<15:8>(v2049)
  t199 = extract<63:56>(v2818)
  t200 = extract<55:48>(v2818)
  t201 = extract<47:40>(v2818)
  t202 = extract<39:32>(v2818)
  t203 = extract<31:24>(v2818)
  t204 = extract<23:16>(v2818)
  t205 = extract<15:8>(v2818)
  t206 = extract<31:0>(v2818)
  t207 = (v2879 >> 0x1f)
  t208 = extract<63:56>(v2890)
  t209 = extract<55:48>(v2890)
  t210 = extract<47:40>(v2890)
  t211 = extract<39:32>(v2890)
  t212 = extract<31:24>(v2882)
  t213 = extract<23:16>(v2882)
  t214 = extract<15:8>(v2882)
  t215 = extract<63:56>(v3487)
  t216 = extract<55:48>(v3487)
  t217 = extract<47:40>(v3487)
  t218 = extract<39:32>(v3487)
  t219 = extract<31:24>(v3487)
  t220 = extract<23:16>(v3487)
  t221 = extract<15:8>(v3487)
  t222 = extract<63:56>(v3502)
  t223 = extract<55:48>(v3502)
  t224 = extract<47:40>(v3502)
  t225 = extract<39:32>(v3502)
  t226 = extract<31:24>(v3502)
  t227 = extract<23:16>(v3502)
  t228 = extract<15:8>(v3502)
  t229 = extract<63:56>(v3517)
  t230 = extract<55:48>(v3517)
  t231 = extract<47:40>(v3517)
  t232 = extract<39:32>(v3517)
  t233 = extract<31:24>(v3517)
  t234 = extract<23:16>(v3517)
  t235 = extract<15:8>(v3517)
  t236 = extract<31:0>(v5246)
  t237 = extract<31:0>(v5327)
  t238 = (extract<7:0>(v2882) & 0x1)
  t239 = (v5462 - v5469)
  t240 = ((v5477 == 0) ? 0x1 : 0x0)
  t241 = extract<31:0>(v5502)
  t242 = (v5541 - v5548)
  t243 = extract<63:56>(v5575)
  t244 = extract<55:48>(v5575)
  t245 = extract<47:40>(v5575)
  t246 = extract<39:32>(v5575)
  t247 = extract<31:24>(v5575)
  t248 = extract<23:16>(v5575)
  t249 = extract<15:8>(v5575)
  t250 = extract<63:56>(v5588)
  t251 = extract<55:48>(v5588)
  t252 = extract<47:40>(v5588)
  t253 = extract<39:32>(v5588)
  t254 = extract<31:24>(v5588)
  t255 = extract<23:16>(v5588)
  t256 = extract<15:8>(v5588)
  t257 = extract<63:56>(v5601)
  t258 = extract<55:48>(v5601)
  t259 = extract<47:40>(v5601)
  t260 = extract<39:32>(v5601)
  t261 = extract<31:24>(v5601)
  t262 = extract<23:16>(v5601)
  t263 = extract<15:8>(v5601)
  t264 = extract<63:56>(v5629)
  t265 = extract<55:48>(v5629)
  t266 = extract<47:40>(v5629)
  t267 = extract<39:32>(v5629)
  t268 = extract<31:24>(v5629)
  t269 = extract<23:16>(v5629)
  t270 = extract<15:8>(v5629)
  t271 = extract<31:0>(v5686)
  t272 = (v5742 - v5749)
  t273 = ((((v5477 == 0) ? 0x1 : 0x0) | ((v5556 == 0) ? 0x1 : 0x0)) | ((v5757 == 0) ? 0x1 : 0x0))
  t274 = zext<?>(v5837)
  t275 = extract<31:24>(v5838)
  t276 = extract<23:16>(v5838)
  t277 = extract<15:8>(v5838)
  t278 = zext<?>(v5848)
  t279 = (v5849 & v5838)
  t280 = extract<63:56>(v5866)
  t281 = extract<55:48>(v5866)
  t282 = extract<47:40>(v5866)
  t283 = extract<39:32>(v5866)
  t284 = extract<31:24>(v5866)
  t285 = extract<23:16>(v5866)
  t286 = extract<15:8>(v5866)
  t287 = extract<63:56>(v5864)
  t288 = extract<55:48>(v5864)
  t289 = extract<47:40>(v5864)
  t290 = extract<39:32>(v5864)
  t291 = extract<31:24>(v5852)
  t292 = extract<23:16>(v5852)
  t293 = extract<15:8>(v5852)
  t294 = extract<63:56>(v6045)
  t295 = extract<55:48>(v6045)
  t296 = extract<47:40>(v6045)
  t297 = extract<39:32>(v6045)
  t298 = extract<31:24>(v6045)
  t299 = extract<23:16>(v6045)
  t300 = extract<15:8>(v6045)
  t301 = extract<31:0>(v6110)
  t302 = (extract<31:0>(v6110) + zext<?>(v6129))
  t303 = (v6135 - (v6119 + zext<?>(v6153)))
  t304 = extract<63:56>(v6196)
  t305 = extract<55:48>(v6196)
  t306 = extract<47:40>(v6196)
  t307 = extract<39:32>(v6196)
  t308 = extract<31:24>(v6196)
  t309 = extract<23:16>(v6196)
  t310 = extract<15:8>(v6196)
  t311 = extract<63:56>(v6345)
  t312 = extract<55:48>(v6345)
  t313 = extract<47:40>(v6345)
  t314 = extract<39:32>(v6345)
  t315 = extract<31:24>(v6345)
  t316 = extract<23:16>(v6345)
  t317 = extract<15:8>(v6345)
  t318 = (v2882 & 0x1)
  t319 = (v5838 & v6553)
  t320 = extract<31:24>(v6563)
  t321 = extract<23:16>(v6563)
  t322 = extract<15:8>(v6563)
  t323 = (0xffffdbc1 * v6563)
  t324 = (v6588 + 0x4)
  t325 = extract<63:56>(v6778)
  t326 = extract<55:48>(v6778)
  t327 = extract<47:40>(v6778)
  t328 = extract<39:32>(v6778)
  t329 = extract<31:24>(v6778)
  t330 = extract<23:16>(v6778)
  t331 = extract<15:8>(v6778)
  t332 = extract<63:56>(v5983)
  t333 = extract<55:48>(v5983)
  t334 = extract<47:40>(v5983)
  t335 = extract<39:32>(v5983)
  t336 = extract<31:24>(v5983)
  t337 = extract<23:16>(v5983)
  t338 = extract<15:8>(v5983)
  t339 = extract<63:56>(v6815)
  t340 = extract<55:48>(v6815)
  t341 = extract<47:40>(v6815)
  t342 = extract<39:32>(v6815)
  t343 = extract<31:24>(v6815)
  t344 = extract<23:16>(v6815)
  t345 = extract<15:8>(v6815)
  t346 = extract<63:56>(v6828)
  t347 = extract<55:48>(v6828)
  t348 = extract<47:40>(v6828)
  t349 = extract<39:32>(v6828)
  t350 = extract<31:24>(v6828)
  t351 = extract<23:16>(v6828)
  t352 = extract<15:8>(v6828)
  t353 = extract<63:56>(v6852)
  t354 = extract<55:48>(v6852)
  t355 = extract<47:40>(v6852)
  t356 = extract<39:32>(v6852)
  t357 = extract<31:24>(v6852)
  t358 = extract<23:16>(v6852)
  t359 = extract<15:8>(v6852)
  t360 = extract<15:8>(v6593)
  t361 = extract<15:0>(v6593)
  t362 = ((((v5757 == 0) ? 0x1 : 0x0) | ((v5477 == 0) ? 0x1 : 0x0)) | ((v5556 == 0) ? 0x1 : 0x0))
  t363 = zext<?>(v6942)
  t364 = (v6943 & v6553)
  t365 = extract<31:24>(v7010)
  t366 = extract<23:16>(v7010)
  t367 = extract<15:8>(v7010)
  t368 = extract<7:0>(v7010)
  t369 = extract<31:0>(v7010)
  t370 = extract<15:8>(v7025)
  t371 = extract<7:0>(v7025)
  t372 = extract<15:0>(v7025)
  t373 = (0xbfc70b83 * v6563)
  t374 = (v7153 + 0x40395151)
  t375 = extract<15:8>(v7158)
  t376 = extract<15:0>(v7158)
  t377 = extract<31:24>(v7291)
  t378 = extract<23:16>(v7291)
  t379 = extract<15:8>(v7291)
  t380 = extract<7:0>(v7291)
  t381 = extract<31:0>(v7291)
  t382 = extract<15:8>(v7306)
  t383 = extract<7:0>(v7306)
  t384 = extract<15:0>(v7306)
  t385 = (0x55878b96 * v6563)
  t386 = (v7378 + 0x2dd5d405)
  t387 = extract<15:8>(v7391)
  t388 = extract<15:0>(v7391)
  t389 = extract<31:24>(v7479)
  t390 = extract<23:16>(v7479)
  t391 = extract<15:8>(v7479)
  t392 = extract<7:0>(v7479)
  t393 = extract<31:0>(v7479)
  t394 = extract<15:8>(v7494)
  t395 = extract<7:0>(v7494)
  t396 = extract<15:0>(v7494)
  t397 = extract<63:56>(v7768)
  t398 = extract<55:48>(v7768)
  t399 = extract<47:40>(v7768)
  t400 = extract<39:32>(v7768)
  t401 = extract<31:24>(v7768)
  t402 = extract<23:16>(v7768)
  t403 = extract<15:8>(v7768)
  t404 = extract<63:56>(v7776)
  t405 = extract<55:48>(v7776)
  t406 = extract<47:40>(v7776)
  t407 = extract<39:32>(v7776)
  t408 = extract<31:24>(v7776)
  t409 = extract<23:16>(v7776)
  t410 = extract<15:8>(v7776)
  t411 = extract<63:56>(v7808)
  t412 = extract<55:48>(v7808)
  t413 = extract<47:40>(v7808)
  t414 = extract<39:32>(v7808)
  t415 = extract<31:24>(v7808)
  t416 = extract<23:16>(v7808)
  t417 = extract<15:8>(v7808)
  t418 = extract<63:56>(v7806)
  t419 = extract<55:48>(v7806)
  t420 = extract<47:40>(v7806)
  t421 = extract<39:32>(v7806)
  t422 = extract<31:24>(v7806)
  t423 = extract<23:16>(v7806)
  t424 = extract<15:8>(v7806)
  t425 = extract<7:0>(v7954)
  t426 = (0x2 * extract<7:0>(v7954))
  t427 = (0x3 * extract<7:0>(v7954))
  t428 = (0x4 * extract<7:0>(v7954))
  t429 = (0x5 * extract<7:0>(v7954))
  t430 = (0x6 * extract<7:0>(v7954))
  t431 = (0x7 * extract<7:0>(v7954))
  t432 = (0x8 * extract<7:0>(v7954))
  t433 = (0x9 * extract<7:0>(v7954))
  t434 = (0xa * extract<7:0>(v7954))
  t435 = (0xb * extract<7:0>(v7954))
  t436 = (0xc * extract<7:0>(v7954))
  t437 = (0xd * extract<7:0>(v7954))
  t438 = (0xe * extract<7:0>(v7954))
  t439 = (0xf * extract<7:0>(v7954))
  t440 = (0x10 * extract<7:0>(v7954))
  t441 = (0x11 * extract<7:0>(v7954))
  t442 = (0x12 * extract<7:0>(v7954))
  t443 = (0x13 * extract<7:0>(v7954))
  t444 = (0x14 * extract<7:0>(v7954))
  t445 = (0x15 * extract<7:0>(v7954))
  t446 = (0x16 * extract<7:0>(v7954))
  t447 = (0x17 * extract<7:0>(v7954))
  t448 = (0x18 * extract<7:0>(v7954))
  t449 = (0x19 * extract<7:0>(v7954))
  t450 = (0x1a * extract<7:0>(v7954))
  t451 = (0x1b * extract<7:0>(v7954))
  t452 = (0x1c * extract<7:0>(v7954))
  t453 = (0x1d * extract<7:0>(v7954))
  t454 = (0x1e * extract<7:0>(v7954))
  t455 = (0x1f * extract<7:0>(v7954))
  t456 = (0x20 * extract<7:0>(v7954))
  t457 = (0x21 * extract<7:0>(v7954))
  t458 = (0x22 * extract<7:0>(v7954))
  t459 = (0x23 * extract<7:0>(v7954))
  t460 = (0x24 * extract<7:0>(v7954))
  t461 = (0x25 * extract<7:0>(v7954))
  t462 = (0x26 * extract<7:0>(v7954))
  t463 = (0x27 * extract<7:0>(v7954))
  t464 = (0x28 * extract<7:0>(v7954))
  t465 = (0x29 * extract<7:0>(v7954))
  t466 = (0x2a * extract<7:0>(v7954))
  t467 = (0x2b * extract<7:0>(v7954))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400951b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ffe70d: mov rbp, rsp
    rbp = v2796;

    // 0x140ffe717: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140ffe723: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140ffe72b: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x140ffe733: mov r11, r12
    r11 = v2673;

    // 0x140ffe766: mov eax, esi
    rax = t1;

    // 0x140ffe768: shr eax, 0x1f
    rax = t2;

    // 0x140ffe76b: mov r8, rax
    r8 = v2883;

    // 0x140ffe778: mov rdx, rax
    rdx = v2894;

    // 0x140ffe78b: imul rsi, r8
    rsi = t3;

    // 0x140ffe796: mov rdx, rdi
    rdx = v2831;

    // 0x140ffe7b3: add r12, rsi
    r12 = t4;

    // 0x140ffe7d3: mov rax, qword ptr [r11 + 0xa8]
    rax = v2315;

    // 0x140ffe7de: imul rsi, r8
    rsi = t5;

    // 0x140ffe7f9: add r13, rsi
    r13 = t6;

    // 0x140ffe827: imul rsi, r8
    rsi = t7;

    // 0x140ffe83e: add r15, rsi
    r15 = t8;

    // 0x140ffe85f: mov r10, rax
    r10 = v3161;

    // 0x140ffe862: mov rcx, qword ptr [r11 + 0x198]
    rcx = v2729;

    // 0x140ffe873: mov rdi, rcx
    rdi = v3171;

    // 0x140ffe876: mov r11, rcx
    r11 = v3171;

    // 0x140ffe880: mov rsi, rdi
    rsi = v3186;

    // 0x140ffe890: mov r8, rdi
    r8 = v3186;

    // 0x140ffe8ae: mov r10, r11
    r10 = v3177;

    // 0x140ffe8b1: mov r14, r11
    r14 = v3177;

    // 0x140ffe8bb: mov rsi, r10
    rsi = v3268;

    // 0x140ffe8c2: mov r11, r10
    r11 = v3268;

    // 0x140ffe8e7: mov rdi, r14
    rdi = v3259;

    // 0x140ffe8f1: mov rsi, rdi
    rsi = v3334;

    // 0x140ffe8f8: mov r10, rdi
    r10 = v3334;

    // 0x140ffe926: mov rdi, r14
    rdi = v3259;

    // 0x140ffe937: mov rsi, rdi
    rsi = v3416;

    // 0x140ffe93e: mov r10, rdi
    r10 = v3416;

    // 0x140ffe969: imul r12, rbx
    r12 = v2967;

    // 0x140ffe971: imul r13, rbx
    r13 = v3048;

    // 0x140ffe979: imul r15, rbx
    r15 = v3131;

    // 0x140ffe9b1: mov rsi, r14
    rsi = v3585;

    // 0x140ffe9b8: mov r11, r14
    r11 = v3585;

    // 0x140ffe9e2: mov r11, rsi
    r11 = v3653;

    // 0x140ffe9e5: mov r13, qword ptr [rbp - 0x70]
    r13 = v2835;

    // 0x140ffe9e9: mov rbx, qword ptr [r13 + 0x1a0]
    rbx = v2742;

    // 0x140ffe9fa: mov r10, rbx
    r10 = v3659;

    // 0x140ffea04: mov rsi, r10
    rsi = v3672;

    // 0x140ffea0b: mov r8, r10
    r8 = v3672;

    // 0x140ffea33: mov r9, rbx
    r9 = v3659;

    // 0x140ffea3d: mov rsi, r9
    rsi = v3745;

    // 0x140ffea44: mov r10, r9
    r10 = v3745;

    // 0x140ffea7e: mov r11, rcx
    r11 = v3837;

    // 0x140ffea92: mov r9, rbx
    r9 = v3659;

    // 0x140ffea9c: mov rsi, r9
    rsi = v3863;

    // 0x140ffeaa3: mov r10, r9
    r10 = v3863;

    // 0x140ffeae5: mov r9, rbx
    r9 = v3659;

    // 0x140ffeaef: mov rsi, r9
    rsi = v3961;

    // 0x140ffeaf6: mov r10, r9
    r10 = v3961;

    // 0x140ffeb47: mov r10, rbx
    r10 = v3659;

    // 0x140ffeb51: mov rsi, r10
    rsi = v4080;

    // 0x140ffeb58: mov r14, r10
    r14 = v4080;

    // 0x140ffeb76: mov rcx, r14
    rcx = v4124;

    // 0x140ffeb79: sub rcx, rdi
    rcx = v4142;

    // 0x140ffeba6: mov r15, qword ptr [rbp - 0x20]
    r15 = v2833;

    // 0x140ffebb3: add rdx, rdi
    rdx = v3789;

    // 0x140ffebb6: mov r12, rdx
    r12 = v4209;

    // 0x140ffebc7: mov r9, r8
    r9 = v4219;

    // 0x140ffebd1: mov rsi, r9
    rsi = v4232;

    // 0x140ffebe1: mov rax, r9
    rax = v4232;

    // 0x140ffebfb: mov r11, r8
    r11 = v4219;

    // 0x140ffec05: mov rsi, r11
    rsi = v4300;

    // 0x140ffec0c: mov r9, r11
    r9 = v4300;

    // 0x140ffec2e: sub rdi, r12
    rdi = v4348;

    // 0x140ffec31: mov r13, r12
    r13 = v4217;

    // 0x140ffec45: imul rdi, rcx
    rdi = v4350;

    // 0x140ffec5f: mov r14, rsi
    r14 = v4421;

    // 0x140ffec70: mov r10, r8
    r10 = v4219;

    // 0x140ffec7a: mov rsi, r10
    rsi = v4447;

    // 0x140ffec81: mov r11, r10
    r11 = v4447;

    // 0x140ffecbd: mov r10, r8
    r10 = v4219;

    // 0x140ffecc7: mov rsi, r10
    rsi = v4537;

    // 0x140ffecce: mov r11, r10
    r11 = v4537;

    // 0x140ffed22: mov rsi, r8
    rsi = v4648;

    // 0x140ffed29: mov r11, r8
    r11 = v4648;

    // 0x140ffed33: shr r11, cl
    r11 = v4665;

    // 0x140ffed47: mov r9, r11
    r9 = v4692;

    // 0x140ffed4a: sub r9, r13
    r9 = v4710;

    // 0x140ffed5a: mov r11, rbx
    r11 = v3659;

    // 0x140ffed64: mov rsi, rbx
    rsi = v4739;

    // 0x140ffed6b: mov r8, rbx
    r8 = v4739;

    // 0x140ffed96: mov r10, r11
    r10 = v4730;

    // 0x140ffeda0: mov rsi, r10
    rsi = v4804;

    // 0x140ffeda7: mov rbx, r10
    rbx = v4804;

    // 0x140ffedf3: mov r9, r11
    r9 = v4730;

    // 0x140ffedfd: mov rsi, r9
    rsi = v4918;

    // 0x140ffee04: mov r10, r9
    r10 = v4918;

    // 0x140ffee2d: mov r14, rcx
    r14 = v4986;

    // 0x140ffee3e: mov r9, r11
    r9 = v4730;

    // 0x140ffee4f: mov rsi, r9
    rsi = v5023;

    // 0x140ffee56: mov r10, r9
    r10 = v5023;

    // 0x140ffee92: mov r9, r11
    r9 = v4730;

    // 0x140ffee9c: mov rsi, r9
    rsi = v5125;

    // 0x140ffeea3: mov r10, r9
    r10 = v5125;

    // 0x140ffeec1: mov rax, r10
    rax = v5169;

    // 0x140ffeec4: mov r12, qword ptr [rbp - 0x18]
    r12 = v4217;

    // 0x140ffeec8: sub rax, r12
    rax = v5187;

    // 0x140ffeece: mov r8, r13
    r8 = v4868;

    // 0x140ffeed1: sub rax, r13
    rax = v5199;

    // 0x140ffeeeb: mov r15, qword ptr [rbp - 0x10]
    r15 = v2818;

    // 0x140ffeeef: mov r9, r15
    r9 = v5229;

    // 0x140ffeef2: xor r9, r13
    r9 = t9;

    // 0x140ffeef5: imul r9, r13
    r9 = t10;

    // 0x140ffeef9: mov rsi, r9
    rsi = v5240;

    // 0x140ffeefc: shr rsi, 0x3c
    rsi = t11;

    // 0x140ffef00: mov r14, qword ptr [rbp - 0x20]
    r14 = v2833;

    // 0x140ffef0d: mov rax, r9
    rax = v5240;

    // 0x140ffef12: shr rax, cl
    rax = t12;

    // 0x140ffef15: mov ecx, esi
    rcx = t13;

    // 0x140ffef17: shr rax, cl
    rax = t14;

    // 0x140ffef1a: add r8, rdi
    r8 = v4393;

    // 0x140ffef2e: xor r15, rdi
    r15 = t15;

    // 0x140ffef31: imul r15, rdi
    r15 = t16;

    // 0x140ffef35: mov rsi, r15
    rsi = v5321;

    // 0x140ffef38: shr rsi, 0x3c
    rsi = t17;

    // 0x140ffef3c: mov r10, r15
    r10 = v5321;

    // 0x140ffef41: shr r10, cl
    r10 = t18;

    // 0x140ffef44: mov ecx, esi
    rcx = t19;

    // 0x140ffef46: shr r10, cl
    r10 = t20;

    // 0x140ffef49: xor rax, r9
    rax = t21;

    // 0x140ffef4c: imul rax, r13
    rax = t22;

    // 0x140ffef50: xor r10, r15
    r10 = t23;

    // 0x140ffef53: imul r10, rdi
    r10 = t24;

    // 0x140ffef68: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2868;

    // 0x140ffef74: lea r13, [r8 + r12]
    r13 = v5293;

    // 0x140ffef78: add r13, r11
    r13 = v5412;

    // 0x140ffef92: imul r8, rcx
    r8 = v5424;

    // 0x140ffef96: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2890;

    // 0x140ffef9d: and cl, sil
    rcx = t25;

    // 0x140ffefa3: xor r10, rax
    r10 = t26;

    // 0x140ffefc1: mov r15, qword ptr [rbp - 0x10]
    r15 = v2818;

    // 0x140ffefc5: mov r9, r15
    r9 = v5485;

    // 0x140ffefc8: xor r9, rdi
    r9 = t27;

    // 0x140ffefcb: imul r9, rdi
    r9 = t28;

    // 0x140ffefcf: mov rsi, r9
    rsi = v5496;

    // 0x140ffefd2: shr rsi, 0x3c
    rsi = t29;

    // 0x140ffefd6: mov r10, r9
    r10 = v5496;

    // 0x140ffefdb: shr r10, cl
    r10 = t30;

    // 0x140ffefde: mov ecx, esi
    rcx = t31;

    // 0x140ffefe0: shr r10, cl
    r10 = t32;

    // 0x140ffefe3: xor r10, r9
    r10 = t33;

    // 0x140ffefe6: imul r10, rdi
    r10 = t34;

    // 0x140ffefea: xor r10, rax
    r10 = t35;

    // 0x140ffeffa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2835;

    // 0x140ffeffe: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x140fff008: mov r12, qword ptr [rcx + 8]
    r12 = v2048;

    // 0x140fff00c: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x140fff014: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x140fff01f: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x140fff02a: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v2406;

    // 0x140fff038: mov r14, qword ptr [rcx + 0xf8]
    r14 = v2053;

    // 0x140fff03f: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140fff051: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3487;

    // 0x140fff059: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3502;

    // 0x140fff065: setne bl
    rbx = t36;

    // 0x140fff075: mov rdi, r15
    rdi = v5485;

    // 0x140fff078: xor rdi, r9
    rdi = t37;

    // 0x140fff07b: imul rdi, r9
    rdi = t38;

    // 0x140fff07f: mov rsi, rdi
    rsi = v5680;

    // 0x140fff082: shr rsi, 0x3c
    rsi = t39;

    // 0x140fff086: mov r15, rdi
    r15 = v5680;

    // 0x140fff08b: shr r15, cl
    r15 = t40;

    // 0x140fff08e: mov ecx, esi
    rcx = t41;

    // 0x140fff090: shr r15, cl
    r15 = t42;

    // 0x140fff093: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3236;

    // 0x140fff097: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3517;

    // 0x140fff0a6: xor r15, rdi
    r15 = t43;

    // 0x140fff0a9: imul r15, r9
    r15 = t44;

    // 0x140fff0ad: xor r15, rax
    r15 = t45;

    // 0x140fff0bd: setne dl
    rdx = t46;

    // 0x140fff0d3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4217;

    // 0x140fff0d7: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5560;

    // 0x140fff0de: add rcx, r15
    rcx = v5785;

    // 0x140fff0e8: add rcx, r11
    rcx = v5795;

    // 0x140fff0ee: mov rdi, rcx
    rdi = v5811;

    // 0x140fff0f1: mov cl, byte ptr [rbp - 1]
    rcx = t47;

    // 0x140fff0f4: or cl, bl
    rcx = t48;

    // 0x140fff0f6: or cl, dl
    rcx = t49;

    // 0x140fff0f8: movzx edx, cl
    rdx = t50;

    // 0x140fff0fe: movzx ecx, byte ptr [rbp - 2]
    rcx = t51;

    // 0x140fff102: and ecx, edx
    rcx = t52;

    // 0x140fff104: imul rax, rcx
    rax = t53;

    // 0x140fff108: mov rsi, rcx
    rsi = v5853;

    // 0x140fff10b: add rdi, rax
    rdi = t54;

    // 0x140fff112: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5379;

    // 0x140fff119: mov r8, r9
    r8 = v5885;

    // 0x140fff12e: add rdi, r12
    rdi = v5573;

    // 0x140fff131: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2833;

    // 0x140fff13d: mov rbx, r10
    rbx = v5646;

    // 0x140fff143: sub rbx, r12
    rbx = t55;

    // 0x140fff154: add rbx, r13
    rbx = v5935;

    // 0x140fff157: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5432;

    // 0x140fff15e: imul rbx, rdx
    rbx = v5949;

    // 0x140fff162: add rdi, rbx
    rdi = t56;

    // 0x140fff165: sub r13, rbx
    r13 = t57;

    // 0x140fff168: imul r13, rsi
    r13 = t58;

    // 0x140fff16c: add r13, rdi
    r13 = t59;

    // 0x140fff174: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5575;

    // 0x140fff178: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5588;

    // 0x140fff17f: sub rcx, rdi
    rcx = t60;

    // 0x140fff188: or rax, rsi
    rax = v5864;

    // 0x140fff18b: mov r12, rsi
    r12 = v5864;

    // 0x140fff192: imul rcx, rax
    rcx = t61;

    // 0x140fff196: add rcx, rdi
    rcx = t62;

    // 0x140fff19d: mov rcx, r10
    rcx = v5646;

    // 0x140fff1a0: or rcx, r14
    rcx = v5627;

    // 0x140fff1a3: lea rdi, [r10 + r14]
    rdi = v5627;

    // 0x140fff1a7: mov r8, rdi
    r8 = v6073;

    // 0x140fff1b7: mov r11, r10
    r11 = v5646;

    // 0x140fff1bd: and r8, rcx
    r8 = t63;

    // 0x140fff1c4: shr r14, 0x2a
    r14 = t64;

    // 0x140fff1cb: or ebx, r14d
    rbx = t65;

    // 0x140fff1d1: adc r10d, r14d
    r10 = t66;

    // 0x140fff1da: sbb r10d, ebx
    r10 = t67;

    // 0x140fff1dd: shl r10, 0x2a
    r10 = t68;

    // 0x140fff1e1: or r10, rdi
    r10 = v6168;

    // 0x140fff1e4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5601;

    // 0x140fff1e8: sub rcx, r10
    rcx = t69;

    // 0x140fff1eb: imul rcx, rax
    rcx = t70;

    // 0x140fff1ef: add rcx, r10
    rcx = t71;

    // 0x140fff1f6: mov r8, qword ptr [rbp - 0x80]
    r8 = v4375;

    // 0x140fff1fa: mov rcx, r8
    rcx = v6215;

    // 0x140fff200: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4045;

    // 0x140fff20a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3824;

    // 0x140fff218: or rdx, rdi
    rdx = v6237;

    // 0x140fff225: mov r11, qword ptr [rbp - 0x130]
    r11 = v3259;

    // 0x140fff230: or rdx, r9
    rdx = v6244;

    // 0x140fff233: or rdx, qword ptr [rbp - 0xc0]
    rdx = v6259;

    // 0x140fff23a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5614;

    // 0x140fff241: lea rdi, [rcx + rsi]
    rdi = v6255;

    // 0x140fff245: imul rdx, rdi
    rdx = v6275;

    // 0x140fff257: add r10, rcx
    r10 = v6255;

    // 0x140fff272: add r10, rcx
    r10 = v6301;

    // 0x140fff275: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5629;

    // 0x140fff279: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5650;

    // 0x140fff27d: sub rcx, rdx
    rcx = v6329;

    // 0x140fff280: imul rcx, rax
    rcx = t72;

    // 0x140fff284: add rcx, rdx
    rcx = v6341;

    // 0x140fff2ab: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3837;

    // 0x140fff2b4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4421;

    // 0x140fff2fa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4986;

    // 0x140fff31e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2890;

    // 0x140fff325: and r12d, dword ptr [rbp - 0xb8]
    r12 = t73;

    // 0x140fff32c: mov r8d, dword ptr [rbp - 0x10]
    r8 = t50;

    // 0x140fff330: and r8d, r12d
    r8 = t74;

    // 0x140fff33e: imul edi, r8d
    rdi = t75;

    // 0x140fff342: add edi, ebx
    rdi = t76;

    // 0x140fff353: add rdx, r11
    rdx = v6602;

    // 0x140fff359: mov r11, qword ptr [rbp - 0x30]
    r11 = v4421;

    // 0x140fff374: or r11, qword ptr [rbp - 0x80]
    r11 = v4375;

    // 0x140fff37d: mov r14, rsi
    r14 = v6273;

    // 0x140fff398: or rbx, r14
    rbx = v6745;

    // 0x140fff3ac: mov rax, qword ptr [rbp - 0x18]
    rax = v5866;

    // 0x140fff3b0: lea rax, [rcx + rax + 0x774f9]
    rax = t77;

    // 0x140fff3bc: mov r8, qword ptr [rbp - 0x70]
    r8 = v2835;

    // 0x140fff3c7: mov r9, qword ptr [rbp - 0x68]
    r9 = v6045;

    // 0x140fff3cf: mov rax, qword ptr [rbp - 0x58]
    rax = v6196;

    // 0x140fff3e1: mov rax, qword ptr [rbp - 0x60]
    rax = v6345;

    // 0x140fff3f4: mov r13, r8
    r13 = v6791;

    // 0x140fff413: add rdi, r8
    rdi = v6898;

    // 0x140fff416: imul rdi, r11
    rdi = v6906;

    // 0x140fff41d: mov dl, byte ptr [rbp - 0x48]
    rdx = t78;

    // 0x140fff420: or dl, byte ptr [rbp - 1]
    rdx = t79;

    // 0x140fff423: or dl, byte ptr [rbp - 0x40]
    rdx = t80;

    // 0x140fff426: movzx edx, dl
    rdx = t81;

    // 0x140fff429: and edx, r12d
    rdx = t82;

    // 0x140fff42c: mov r8, rdi
    r8 = v6918;

    // 0x140fff43c: sub r10, rdi
    r10 = v6964;

    // 0x140fff43f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6511;

    // 0x140fff447: add rdi, r10
    rdi = v6976;

    // 0x140fff44a: sub r8, r10
    r8 = v6956;

    // 0x140fff457: add r10, r8
    r10 = v6996;

    // 0x140fff45a: imul r10, rdx
    r10 = t83;

    // 0x140fff45e: add r10, rdi
    r10 = v7006;

    // 0x140fff468: shr r10, 0x20
    r10 = t84;

    // 0x140fff474: mov r14, qword ptr [rbp - 0x150]
    r14 = v2831;

    // 0x140fff47b: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5560;

    // 0x140fff4aa: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4730;

    // 0x140fff4b4: mov r15, qword ptr [rbp - 0x80]
    r15 = v4375;

    // 0x140fff4e4: mov eax, dword ptr [rbp - 0x10]
    rax = t74;

    // 0x140fff4e7: imul r9d, eax
    r9 = t85;

    // 0x140fff4eb: add r9d, ebx
    r9 = t86;

    // 0x140fff501: imul r8, r15
    r8 = v7186;

    // 0x140fff505: mov r10, r15
    r10 = v7083;

    // 0x140fff517: add rdi, r8
    rdi = v7200;

    // 0x140fff51a: mov r8, rdi
    r8 = v7227;

    // 0x140fff52d: mov r15, rsi
    r15 = v6974;

    // 0x140fff534: add rdi, r9
    rdi = v7227;

    // 0x140fff537: sub r8, r9
    r8 = v7237;

    // 0x140fff547: imul r9, rdx
    r9 = t87;

    // 0x140fff54b: add r9, rdi
    r9 = t88;

    // 0x140fff555: shr r9, 0x20
    r9 = t89;

    // 0x140fff597: imul ebx, eax
    rbx = t90;

    // 0x140fff59a: add ebx, r9d
    rbx = t90;

    // 0x140fff59d: add ebx, edi
    rbx = t91;

    // 0x140fff5bf: mov r9, rsi
    r9 = v7415;

    // 0x140fff5d0: add rdi, r9
    rdi = v7423;

    // 0x140fff5d3: sub r8, r9
    r8 = v7451;

    // 0x140fff5d6: imul r8, rdx
    r8 = t92;

    // 0x140fff5da: add r8, rdi
    r8 = t93;

    // 0x140fff5e4: shr r8, 0x20
    r8 = t94;

    // 0x140fff5fc: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3705;

    // 0x140fff61f: add rdx, rsi
    rdx = v7530;

    // 0x140fff62a: sub rsi, rdx
    rsi = v7526;

    // 0x140fff637: add rdi, rsi
    rdi = v7552;

    // 0x140fff63a: imul rdi, r10
    rdi = v7554;

    // 0x140fff656: sub rsi, r8
    rsi = v7566;

    // 0x140fff66e: sub rsi, r9
    rsi = v7588;

    // 0x140fff67e: imul r10, qword ptr [rbp - 0xb0]
    r10 = v7620;

    // 0x140fff696: imul r11, qword ptr [rbp - 0x50]
    r11 = t95;

    // 0x140fff69b: add rcx, r14
    rcx = v7037;

    // 0x140fff69e: add rcx, rdx
    rcx = v7654;

    // 0x140fff6a4: add rcx, r8
    rcx = v7670;

    // 0x140fff6a7: add rcx, r9
    rcx = v7678;

    // 0x140fff6ad: add rcx, r11
    rcx = t96;

    // 0x140fff6ba: add rdx, rcx
    rdx = t97;

    // 0x140fff6bd: add rdx, qword ptr [rbp - 0x18]
    rdx = t98;

    // 0x140fff6c1: mov r12, r13
    r12 = v6870;

    // 0x140fff6cb: pop rbp
    rbp = v2057;

    // 0x14046e6b0: mov rsp, r12
    rsp = v7728;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5983;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6815;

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
    r9 = v6828;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6321;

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
    rdx = v6852;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7762;

    // 0x14014ff7b: mov rax, rcx
    rax = v7756;

    // 0x14014ff88: mov r10, rsi
    r10 = v7890;

    // 0x14014ff8b: imul r10, r8
    r10 = t99;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7898;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t100;

    // 0x14014ff96: mov rcx, r10
    rcx = v7898;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t101;

    // 0x14014ff9d: shr rbx, cl
    rbx = t102;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7812;

    // 0x14014ffa3: xor rbx, r10
    rbx = t103;

    // 0x14014ffa6: imul rbx, r8
    rbx = t104;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t105;

    // 0x14014ffad: shl rax, 0x30
    rax = t106;

    // 0x14014ffb1: or rax, r9
    rax = t107;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t108;

    // 0x14014ffc9: neg rcx
    rcx = t109;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t110;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t111;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t112;

    // 0x14014fff8: imul rdx, rbx
    rdx = t113;

    // 0x140150003: sub r9, rdx
    r9 = t114;

    // 0x140150006: mov rdx, rax
    rdx = v7954;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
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
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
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
    *(uint8_t*)0x7fff001fee97 = t129;
    *(uint8_t*)0x7fff001fee96 = t130;
    *(uint8_t*)0x7fff001fee95 = t131;
    *(uint8_t*)0x7fff001fee94 = t132;
    *(uint8_t*)0x7fff001fee93 = t133;
    *(uint8_t*)0x7fff001fee92 = t134;
    *(uint8_t*)0x7fff001fee91 = t135;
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
    *(uint8_t*)0x7fff001feecf = t136;
    *(uint8_t*)0x7fff001feece = t137;
    *(uint8_t*)0x7fff001feecd = t138;
    *(uint8_t*)0x7fff001feecc = t139;
    *(uint8_t*)0x7fff001feecb = t140;
    *(uint8_t*)0x7fff001feeca = t141;
    *(uint8_t*)0x7fff001feec9 = t142;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t143;
    *(uint8_t*)0x7fff001fee26 = t144;
    *(uint8_t*)0x7fff001fee25 = t145;
    *(uint8_t*)0x7fff001fee24 = t146;
    *(uint8_t*)0x7fff001fee23 = t147;
    *(uint8_t*)0x7fff001fee22 = t148;
    *(uint8_t*)0x7fff001fee21 = t149;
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
    *(uint8_t*)0x7fff001fef2f = t150;
    *(uint8_t*)0x7fff001fef2e = t151;
    *(uint8_t*)0x7fff001fef2d = t152;
    *(uint8_t*)0x7fff001fef2c = t153;
    *(uint8_t*)0x7fff001fef2b = t154;
    *(uint8_t*)0x7fff001fef2a = t155;
    *(uint8_t*)0x7fff001fef29 = t156;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t157;
    *(uint8_t*)0x7fff001fef3e = t158;
    *(uint8_t*)0x7fff001fef3d = t159;
    *(uint8_t*)0x7fff001fef3c = t160;
    *(uint8_t*)0x7fff001fef3b = t161;
    *(uint8_t*)0x7fff001fef3a = t162;
    *(uint8_t*)0x7fff001fef39 = t163;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t164;
    *(uint8_t*)0x7fff001fef46 = t165;
    *(uint8_t*)0x7fff001fef45 = t166;
    *(uint8_t*)0x7fff001fef44 = t167;
    *(uint8_t*)0x7fff001fef43 = t168;
    *(uint8_t*)0x7fff001fef42 = t169;
    *(uint8_t*)0x7fff001fef41 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef97 = t178;
    *(uint8_t*)0x7fff001fef96 = t179;
    *(uint8_t*)0x7fff001fef95 = t180;
    *(uint8_t*)0x7fff001fef94 = t181;
    *(uint8_t*)0x7fff001fef93 = t182;
    *(uint8_t*)0x7fff001fef92 = t183;
    *(uint8_t*)0x7fff001fef91 = t184;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t185;
    *(uint8_t*)0x7fff001fef9e = t186;
    *(uint8_t*)0x7fff001fef9d = t187;
    *(uint8_t*)0x7fff001fef9c = t188;
    *(uint8_t*)0x7fff001fef9b = t189;
    *(uint8_t*)0x7fff001fef9a = t190;
    *(uint8_t*)0x7fff001fef99 = t191;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t192;
    *(uint8_t*)0x7fff001fefb6 = t193;
    *(uint8_t*)0x7fff001fefb5 = t194;
    *(uint8_t*)0x7fff001fefb4 = t195;
    *(uint8_t*)0x7fff001fefb3 = t196;
    *(uint8_t*)0x7fff001fefb2 = t197;
    *(uint8_t*)0x7fff001fefb1 = t198;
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

    // 0x1403cacfb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400951c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400951d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400951e2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400951f7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140ffe70c: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ffe71f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x140ffe740: cmp r14, rax
    *(bytes<0>*)<sym> = 0x866e1576c1b6df7;

    // 0x140ffe743: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ffe753: cmp r14, rax
    *(bytes<0>*)<sym> = 0x866e1576c1b6df8;

    // 0x140ffe766: mov eax, esi
    *(bytes<0>*)<sym> = t206;

    // 0x140ffe768: shr eax, 0x1f
    *(bytes<0>*)<sym> = t207;

    // 0x140ffe799: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v2831;

    // 0x140ffe7da: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x140ffe7e2: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t208;
    *(uint8_t*)0x7fff001fed6e = t209;
    *(uint8_t*)0x7fff001fed6d = t210;
    *(uint8_t*)0x7fff001fed6c = t211;
    *(uint8_t*)0x7fff001fed6b = t212;
    *(uint8_t*)0x7fff001fed6a = t213;
    *(uint8_t*)0x7fff001fed69 = t214;
    *(uint64_t*)0x7fff001fed68 = v2890;

    // 0x140ffe84b: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xca;
    *(uint8_t*)0x7fff001fee16 = 0xaf;
    *(uint8_t*)0x7fff001fee15 = 0x89;
    *(uint8_t*)0x7fff001fee14 = 0x27;
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x140ffe8a0: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3236;

    // 0x140ffe929: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x92;
    *(uint8_t*)0x7fff001fed06 = 0x58;
    *(uint8_t*)0x7fff001fed05 = 0x33;
    *(uint8_t*)0x7fff001fed04 = 0x5d;
    *(uint8_t*)0x7fff001fed03 = 0x92;
    *(uint8_t*)0x7fff001fed02 = 0x69;
    *(uint8_t*)0x7fff001fed01 = 0x15;
    *(uint64_t*)0x7fff001fed00 = v3259;

    // 0x140ffe962: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2868;

    // 0x140ffe96d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t215;
    *(uint8_t*)0x7fff001fedf6 = t216;
    *(uint8_t*)0x7fff001fedf5 = t217;
    *(uint8_t*)0x7fff001fedf4 = t218;
    *(uint8_t*)0x7fff001fedf3 = t219;
    *(uint8_t*)0x7fff001fedf2 = t220;
    *(uint8_t*)0x7fff001fedf1 = t221;
    *(uint64_t*)0x7fff001fedf0 = v3487;

    // 0x140ffe975: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t222;
    *(uint8_t*)0x7fff001fedfe = t223;
    *(uint8_t*)0x7fff001fedfd = t224;
    *(uint8_t*)0x7fff001fedfc = t225;
    *(uint8_t*)0x7fff001fedfb = t226;
    *(uint8_t*)0x7fff001fedfa = t227;
    *(uint8_t*)0x7fff001fedf9 = t228;
    *(uint64_t*)0x7fff001fedf8 = v3502;

    // 0x140ffe97d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t229;
    *(uint8_t*)0x7fff001fedee = t230;
    *(uint8_t*)0x7fff001feded = t231;
    *(uint8_t*)0x7fff001fedec = t232;
    *(uint8_t*)0x7fff001fedeb = t233;
    *(uint8_t*)0x7fff001fedea = t234;
    *(uint8_t*)0x7fff001fede9 = t235;
    *(uint64_t*)0x7fff001fede8 = v3517;

    // 0x140ffe984: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x55;
    *(uint8_t*)0x7fff001fecee = 0x56;
    *(uint8_t*)0x7fff001feced = 0x48;
    *(uint8_t*)0x7fff001fecec = 0x4;
    *(uint8_t*)0x7fff001feceb = 0x5e;
    *(uint8_t*)0x7fff001fecea = 0xf9;
    *(uint8_t*)0x7fff001fece9 = 0x52;
    *(uint64_t*)0x7fff001fece8 = v3532;

    // 0x140ffe9db: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x75f12d968a43feea;

    // 0x140ffea1b: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3705;

    // 0x140ffea6d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc496627e3dc50ef;

    // 0x140ffea74: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3824;

    // 0x140ffea81: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3837;

    // 0x140ffeac6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5df6244a8cea2a39;

    // 0x140ffeacc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3931;

    // 0x140ffead7: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ffeb22: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdb44d8604e2cdc9d;

    // 0x140ffeb29: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4045;

    // 0x140ffeb37: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x140ffeb6f: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x23;
    *(uint8_t*)0x7fff001fed36 = 0x15;
    *(uint8_t*)0x7fff001fed35 = 0xef;
    *(uint8_t*)0x7fff001fed34 = 0xc8;
    *(uint8_t*)0x7fff001fed33 = 0x33;
    *(uint8_t*)0x7fff001fed32 = 0xe1;
    *(uint8_t*)0x7fff001fed31 = 0x2e;
    *(uint64_t*)0x7fff001fed30 = v4124;

    // 0x140ffeb8f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4164;

    // 0x140ffebaa: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4025975a9eadc818;

    // 0x140ffec34: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4217;

    // 0x140ffec41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4375;

    // 0x140ffec58: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xbb8f2f654a274fe0;

    // 0x140ffec62: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4421;

    // 0x140ffeca4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x21e27b6a2fb9ccd4;

    // 0x140ffecad: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140ffeceb: mov dword ptr [rbp - 0x84], r15d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x140ffed01: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf242faf7a53f972c;

    // 0x140ffed0b: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x140ffed40: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x12;
    *(uint8_t*)0x7fff001fed1e = 0x2;
    *(uint8_t*)0x7fff001fed1d = 0x56;
    *(uint8_t*)0x7fff001fed1c = 0x93;
    *(uint8_t*)0x7fff001fed1b = 0xbb;
    *(uint8_t*)0x7fff001fed1a = 0x68;
    *(uint8_t*)0x7fff001fed19 = 0xe2;
    *(uint64_t*)0x7fff001fed18 = v4692;

    // 0x140ffedc1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4850;

    // 0x140ffeddb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdfa0f1f0059ff437;

    // 0x140ffede3: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140ffee27: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9599c81c032ec495;

    // 0x140ffee30: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4986;

    // 0x140ffee41: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x9c;
    *(uint8_t*)0x7fff001fed46 = 0x53;
    *(uint8_t*)0x7fff001fed45 = 0x5d;
    *(uint8_t*)0x7fff001fed44 = 0xa4;
    *(uint8_t*)0x7fff001fed43 = 0x1b;
    *(uint8_t*)0x7fff001fed42 = 0xd0;
    *(uint8_t*)0x7fff001fed41 = 0x78;
    *(uint64_t*)0x7fff001fed40 = v4730;

    // 0x140ffee7f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf428025f332985e5;

    // 0x140ffee85: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x140ffeeba: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x18;
    *(uint8_t*)0x7fff001fed2e = 0xa9;
    *(uint8_t*)0x7fff001fed2d = 0x91;
    *(uint8_t*)0x7fff001fed2c = 0x28;
    *(uint8_t*)0x7fff001fed2b = 0xf0;
    *(uint8_t*)0x7fff001fed2a = 0xc8;
    *(uint8_t*)0x7fff001fed29 = 0xd2;
    *(uint64_t*)0x7fff001fed28 = v5169;

    // 0x140ffef15: mov ecx, esi
    *(bytes<0>*)<sym> = t236;

    // 0x140ffef1d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xa1;
    *(uint8_t*)0x7fff001fed5e = 0xbd;
    *(uint8_t*)0x7fff001fed5d = 0xe3;
    *(uint8_t*)0x7fff001fed5c = 0x12;
    *(uint8_t*)0x7fff001fed5b = 0xfa;
    *(uint8_t*)0x7fff001fed5a = 0x2c;
    *(uint8_t*)0x7fff001fed59 = 0x1c;
    *(uint64_t*)0x7fff001fed58 = v5293;

    // 0x140ffef44: mov ecx, esi
    *(bytes<0>*)<sym> = t237;

    // 0x140ffef5d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5379;

    // 0x140ffef8b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5432;

    // 0x140ffefa0: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = t238;
    *(uint8_t*)0x7fff001fee2e = t238;

    // 0x140ffefb0: cmp r10, rcx
    *(bytes<0>*)<sym> = t239;

    // 0x140ffefb3: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t240;
    *(uint8_t*)0x7fff001fee2f = t240;

    // 0x140ffefde: mov ecx, esi
    *(bytes<0>*)<sym> = t241;

    // 0x140ffeff7: cmp r10, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x140fff001: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xbd;
    *(uint8_t*)0x7fff001fed96 = 0x3a;
    *(uint8_t*)0x7fff001fed95 = 0xc7;
    *(uint8_t*)0x7fff001fed94 = 0x17;
    *(uint8_t*)0x7fff001fed93 = 0x36;
    *(uint8_t*)0x7fff001fed92 = 0x90;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v5560;

    // 0x140fff010: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t243;
    *(uint8_t*)0x7fff001fedce = t244;
    *(uint8_t*)0x7fff001fedcd = t245;
    *(uint8_t*)0x7fff001fedcc = t246;
    *(uint8_t*)0x7fff001fedcb = t247;
    *(uint8_t*)0x7fff001fedca = t248;
    *(uint8_t*)0x7fff001fedc9 = t249;
    *(uint64_t*)0x7fff001fedc8 = v5575;

    // 0x140fff018: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t250;
    *(uint8_t*)0x7fff001fed56 = t251;
    *(uint8_t*)0x7fff001fed55 = t252;
    *(uint8_t*)0x7fff001fed54 = t253;
    *(uint8_t*)0x7fff001fed53 = t254;
    *(uint8_t*)0x7fff001fed52 = t255;
    *(uint8_t*)0x7fff001fed51 = t256;
    *(uint64_t*)0x7fff001fed50 = v5588;

    // 0x140fff026: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t257;
    *(uint8_t*)0x7fff001fedde = t258;
    *(uint8_t*)0x7fff001feddd = t259;
    *(uint8_t*)0x7fff001feddc = t260;
    *(uint8_t*)0x7fff001feddb = t261;
    *(uint8_t*)0x7fff001fedda = t262;
    *(uint8_t*)0x7fff001fedd9 = t263;
    *(uint64_t*)0x7fff001fedd8 = v5601;

    // 0x140fff031: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5614;

    // 0x140fff046: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t264;
    *(uint8_t*)0x7fff001fedd6 = t265;
    *(uint8_t*)0x7fff001fedd5 = t266;
    *(uint8_t*)0x7fff001fedd4 = t267;
    *(uint8_t*)0x7fff001fedd3 = t268;
    *(uint8_t*)0x7fff001fedd2 = t269;
    *(uint8_t*)0x7fff001fedd1 = t270;
    *(uint64_t*)0x7fff001fedd0 = v5629;

    // 0x140fff061: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5650;

    // 0x140fff08e: mov ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x140fff0a2: mov qword ptr [rdx + rsi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5714;

    // 0x140fff0ba: cmp r15, rax
    *(bytes<0>*)<sym> = t272;

    // 0x140fff0f8: movzx edx, cl
    *(bytes<0>*)<sym> = t273;
    *(bytes<0>*)<sym> = t274;

    // 0x140fff0fb: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
    *(uint32_t*)0x7fff001fee20 = v5838;

    // 0x140fff0fe: movzx ecx, byte ptr [rbp - 2]
    *(bytes<0>*)<sym> = t238;
    *(bytes<0>*)<sym> = t278;

    // 0x140fff102: and ecx, edx
    *(bytes<0>*)<sym> = t279;

    // 0x140fff10e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t280;
    *(uint8_t*)0x7fff001fee1e = t281;
    *(uint8_t*)0x7fff001fee1d = t282;
    *(uint8_t*)0x7fff001fee1c = t283;
    *(uint8_t*)0x7fff001fee1b = t284;
    *(uint8_t*)0x7fff001fee1a = t285;
    *(uint8_t*)0x7fff001fee19 = t286;
    *(uint64_t*)0x7fff001fee18 = v5866;

    // 0x140fff18e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t287;
    *(uint8_t*)0x7fff001fede6 = t288;
    *(uint8_t*)0x7fff001fede5 = t289;
    *(uint8_t*)0x7fff001fede4 = t290;
    *(uint8_t*)0x7fff001fede3 = t291;
    *(uint8_t*)0x7fff001fede2 = t292;
    *(uint8_t*)0x7fff001fede1 = t293;
    *(uint64_t*)0x7fff001fede0 = v5864;

    // 0x140fff199: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t298;
    *(uint8_t*)0x7fff001fedca = t299;
    *(uint8_t*)0x7fff001fedc9 = t300;
    *(uint64_t*)0x7fff001fedc8 = v6045;

    // 0x140fff1cb: or ebx, r14d
    *(bytes<0>*)<sym> = t301;

    // 0x140fff1ce: cmp r8, r11
    *(bytes<0>*)<sym> = v6096;

    // 0x140fff1d1: adc r10d, r14d
    *(bytes<0>*)<sym> = t302;

    // 0x140fff1d7: cmp r8, rdi
    *(bytes<0>*)<sym> = v6096;

    // 0x140fff1da: sbb r10d, ebx
    *(bytes<0>*)<sym> = t303;

    // 0x140fff1f2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t304;
    *(uint8_t*)0x7fff001fedde = t305;
    *(uint8_t*)0x7fff001feddd = t306;
    *(uint8_t*)0x7fff001feddc = t307;
    *(uint8_t*)0x7fff001feddb = t308;
    *(uint8_t*)0x7fff001fedda = t309;
    *(uint8_t*)0x7fff001fedd9 = t310;
    *(uint64_t*)0x7fff001fedd8 = v6196;

    // 0x140fff287: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t311;
    *(uint8_t*)0x7fff001fedd6 = t312;
    *(uint8_t*)0x7fff001fedd5 = t313;
    *(uint8_t*)0x7fff001fedd4 = t314;
    *(uint8_t*)0x7fff001fedd3 = t315;
    *(uint8_t*)0x7fff001fedd2 = t316;
    *(uint8_t*)0x7fff001fedd1 = t317;
    *(uint64_t*)0x7fff001fedd0 = v6345;

    // 0x140fff2d8: mov dword ptr [rbp - 0x20], ebx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140fff30c: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6511;

    // 0x140fff325: and r12d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t318;

    // 0x140fff330: and r8d, r12d
    *(bytes<0>*)<sym> = t319;

    // 0x140fff333: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint32_t*)0x7fff001fee20 = v6563;

    // 0x140fff33e: imul edi, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x140fff342: add edi, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x140fff363: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6652;

    // 0x140fff38a: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x4;

    // 0x140fff39f: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fff3b8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t325;
    *(uint8_t*)0x7fff001fee1e = t326;
    *(uint8_t*)0x7fff001fee1d = t327;
    *(uint8_t*)0x7fff001fee1c = t328;
    *(uint8_t*)0x7fff001fee1b = t329;
    *(uint8_t*)0x7fff001fee1a = t330;
    *(uint8_t*)0x7fff001fee19 = t331;
    *(uint64_t*)0x7fff001fee18 = v6778;

    // 0x140fff3c0: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v6778;

    // 0x140fff3c3: mov qword ptr [r8 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t332;
    *(uint8_t*)0x7fff001fee4e = t333;
    *(uint8_t*)0x7fff001fee4d = t334;
    *(uint8_t*)0x7fff001fee4c = t335;
    *(uint8_t*)0x7fff001fee4b = t336;
    *(uint8_t*)0x7fff001fee4a = t337;
    *(uint8_t*)0x7fff001fee49 = t338;
    *(uint64_t*)0x7fff001fee48 = v5983;

    // 0x140fff3cb: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t339;
    *(uint8_t*)0x7fff001fee76 = t340;
    *(uint8_t*)0x7fff001fee75 = t341;
    *(uint8_t*)0x7fff001fee74 = t342;
    *(uint8_t*)0x7fff001fee73 = t343;
    *(uint8_t*)0x7fff001fee72 = t344;
    *(uint8_t*)0x7fff001fee71 = t345;
    *(uint64_t*)0x7fff001fee70 = v6815;

    // 0x140fff3d3: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v6828;

    // 0x140fff3da: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6321;

    // 0x140fff3e5: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t353;
    *(uint8_t*)0x7fff001fefb6 = t354;
    *(uint8_t*)0x7fff001fefb5 = t355;
    *(uint8_t*)0x7fff001fefb4 = t356;
    *(uint8_t*)0x7fff001fefb3 = t357;
    *(uint8_t*)0x7fff001fefb2 = t358;
    *(uint8_t*)0x7fff001fefb1 = t359;
    *(uint64_t*)0x7fff001fefb0 = v6852;

    // 0x140fff3ec: mov word ptr [r8 + 0x198], di
    *(uint8_t*)0x7fff001fefd9 = t360;
    *(uint16_t*)0x7fff001fefd8 = t361;

    // 0x140fff426: movzx edx, dl
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x140fff429: and edx, r12d
    *(bytes<0>*)<sym> = t364;

    // 0x140fff461: mov dword ptr [r13 + 0x19a], r10d
    *(uint8_t*)0x7fff001fefdd = t365;
    *(uint8_t*)0x7fff001fefdc = t366;
    *(uint8_t*)0x7fff001fefdb = t367;
    *(uint8_t*)0x7fff001fefda = t368;
    *(uint32_t*)0x7fff001fefda = t369;

    // 0x140fff46c: mov word ptr [r13 + 0x19e], r10w
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint16_t*)0x7fff001fefde = t372;

    // 0x140fff4e7: imul r9d, eax
    *(bytes<0>*)<sym> = t373;

    // 0x140fff4eb: add r9d, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x140fff4ee: mov word ptr [r13 + 0x1a0], r9w
    *(uint8_t*)0x7fff001fefe1 = t375;
    *(uint16_t*)0x7fff001fefe0 = t376;

    // 0x140fff54e: mov dword ptr [r13 + 0x1a2], r9d
    *(uint8_t*)0x7fff001fefe5 = t377;
    *(uint8_t*)0x7fff001fefe4 = t378;
    *(uint8_t*)0x7fff001fefe3 = t379;
    *(uint8_t*)0x7fff001fefe2 = t380;
    *(uint32_t*)0x7fff001fefe2 = t381;

    // 0x140fff559: mov word ptr [r13 + 0x1a6], r9w
    *(uint8_t*)0x7fff001fefe7 = t382;
    *(uint8_t*)0x7fff001fefe6 = t383;
    *(uint16_t*)0x7fff001fefe6 = t384;

    // 0x140fff597: imul ebx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x140fff59d: add ebx, edi
    *(bytes<0>*)<sym> = t386;

    // 0x140fff59f: mov word ptr [r13 + 0x1a8], bx
    *(uint8_t*)0x7fff001fefe9 = t387;
    *(uint16_t*)0x7fff001fefe8 = t388;

    // 0x140fff5dd: mov dword ptr [r13 + 0x1aa], r8d
    *(uint8_t*)0x7fff001fefed = t389;
    *(uint8_t*)0x7fff001fefec = t390;
    *(uint8_t*)0x7fff001fefeb = t391;
    *(uint8_t*)0x7fff001fefea = t392;
    *(uint32_t*)0x7fff001fefea = t393;

    // 0x140fff5e8: mov word ptr [r13 + 0x1ae], r8w
    *(uint8_t*)0x7fff001fefef = t394;
    *(uint8_t*)0x7fff001fefee = t395;
    *(uint16_t*)0x7fff001fefee = t396;

    // 0x140fff5f4: mov word ptr [r13 + 0x1b0], si
    *(uint16_t*)0x7fff001feff0 = 0x3368;

    // 0x14046e6b3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14046e6b8;

    // 0x14046e6c0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14046e6c4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t397;
    *(uint8_t*)0x7fff001feff6 = t398;
    *(uint8_t*)0x7fff001feff5 = t399;
    *(uint8_t*)0x7fff001feff4 = t400;
    *(uint8_t*)0x7fff001feff3 = t401;
    *(uint8_t*)0x7fff001feff2 = t402;
    *(uint8_t*)0x7fff001feff1 = t403;
    *(uint64_t*)0x7fff001feff0 = v7768;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t404;
    *(uint8_t*)0x7fff001fefee = t405;
    *(uint8_t*)0x7fff001fefed = t406;
    *(uint8_t*)0x7fff001fefec = t407;
    *(uint8_t*)0x7fff001fefeb = t408;
    *(uint8_t*)0x7fff001fefea = t409;
    *(uint8_t*)0x7fff001fefe9 = t410;
    *(uint64_t*)0x7fff001fefe8 = v7776;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t411;
    *(uint8_t*)0x7fff001fefe6 = t412;
    *(uint8_t*)0x7fff001fefe5 = t413;
    *(uint8_t*)0x7fff001fefe4 = t414;
    *(uint8_t*)0x7fff001fefe3 = t415;
    *(uint8_t*)0x7fff001fefe2 = t416;
    *(uint8_t*)0x7fff001fefe1 = t417;
    *(uint64_t*)0x7fff001fefe0 = v7808;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t418;
    *(uint8_t*)0x7fff001fefde = t419;
    *(uint8_t*)0x7fff001fefdd = t420;
    *(uint8_t*)0x7fff001fefdc = t421;
    *(uint8_t*)0x7fff001fefdb = t422;
    *(uint8_t*)0x7fff001fefda = t423;
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint64_t*)0x7fff001fefd8 = v7806;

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
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;
```
