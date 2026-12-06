# Devirtualized pseudocode — chain driver_140498671

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498671` |
| seed | `0xc4e0fa1891024dae` |
| insns_emulated | `3718` |
| expected_insns | `815` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25bfa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 813 |
| raw mem_writes | 6673 |
| stmts after lifting | 1962 |
| constant-only writes before fold | 1080 |
| constant-only writes after fold  | 1080 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 548 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25bfc
```

## CSE common sub-expressions

```
    t1 = (v2929 + v2910)
    t2 = (v4768 ^ v4764)
    t3 = (v4770 * v4764)
    t4 = (v4781 >> 0x3c)
    t5 = (v4790 >> 0x20)
    t6 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
    t7 = (v4799 ^ v4777)
    t8 = (v4814 * v4764)
    t9 = (v4827 ^ v4825)
   t10 = (v4831 * v4825)
   t11 = (v4842 >> 0x3c)
   t12 = (v4851 >> 0x20)
   t13 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t14 = (v4860 ^ v4838)
   t15 = (v4867 * v4825)
   t16 = (v4821 ^ v4874)
   t17 = (v4885 ^ v4878)
   t18 = (v4909 ^ v4907)
   t19 = (v4911 * v4907)
   t20 = (v4922 >> 0x3c)
   t21 = (v4931 >> 0x20)
   t22 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t23 = (v4940 ^ v4918)
   t24 = (v4947 * v4907)
   t25 = (v4954 ^ v4874)
   t26 = (v4965 ^ v4958)
   t27 = (v5038 | v4967)
   t28 = concat(extract<63:8>(v4958), ((v5045 == 1) ? 0x1 : 0x0))
   t29 = (v5051 ^ v5049)
   t30 = (v5055 * v5049)
   t31 = (v5066 >> 0x3c)
   t32 = (v5075 >> 0x20)
   t33 = (v5077 >> (zext<64>(extract<7:0>(v5068)) & 0x3f))
   t34 = concat(extract<63:8>(v4958), (((v5045 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v5084 ^ v5062)
   t36 = (v5098 * v5049)
   t37 = (v5105 ^ v4874)
   t38 = (v5116 ^ v5109)
   t39 = concat(0x0, ((v5130 == 1) ? 0x1 : 0x0))
   t40 = (v5147 ^ v5145)
   t41 = (v5149 * v5145)
   t42 = (v5160 >> 0x3c)
   t43 = (v5169 >> 0x20)
   t44 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
   t45 = zext<?>(v5186)
   t46 = zext<?>(v5189)
   t47 = (v5178 ^ v5156)
   t48 = (v5197 * v5145)
   t49 = (v5204 ^ v4874)
   t50 = (v5208 - v4806)
   t51 = (v5215 - v5034)
   t52 = (v5273 + v5223)
   t53 = (v5275 * v5190)
   t54 = (v5034 + v5428)
   t55 = (v5443 + v4806)
   t56 = (v5453 - v5445)
   t57 = (v5650 - v5428)
   t58 = (v5658 - v5476)
   t59 = (v5674 + v5666)
   t60 = (v5445 + v3106)
   t61 = (v5684 + v5476)
   t62 = (v5700 + v5692)
   t63 = (v5190 | v5021)
   t64 = (v5755 - v5753)
   t65 = (v5765 | v4512)
   t66 = (v5757 * v5774)
   t67 = (v5781 + v5753)
   t68 = -(v5813)
   t69 = (v5843 - v5839)
   t70 = (v5839 + v5813)
   t71 = (v5879 * v5774)
   t72 = (v5898 + v3162)
   t73 = (v5900 - v5881)
   t74 = (v5881 + v2890)
   t75 = (v5926 + v5924)
   t76 = (v5928 + v5956)
   t77 = (v5989 & v5999)
   t78 = (v5972 >> 0x28)
   t79 = zext<?>(v6033)
   t80 = zext<?>(v6049)
   t81 = zext<?>(v6073)
   t82 = (v6074 << 0x28)
   t83 = (v6098 * v6089)
   t84 = (v6096 - v6104)
   t85 = (v6100 - v6104)
   t86 = (v6118 - v6114)
   t87 = (v6138 + v6104)
   t88 = (v5885 | v5837)
   t89 = (v6173 * v6154)
   t90 = (v6185 - v6181)
   t91 = (v6205 + v6171)
   t92 = (v6231 | v6161)
   t93 = (v6247 * v6223)
   t94 = (v6258 | v4887)
   t95 = (v6275 - v6277)
   t96 = (v6260 | v4967)
   t97 = concat(extract<63:8>(v5960), ((v6312 == 0) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v5960), (((v6312 == 0) ? 0x1 : 0x0) & 0x66))
   t99 = zext<?>(v6401)
  t100 = (v6402 | v6404)
  t101 = (v6406 * v6279)
  t102 = (v6413 + v6277)
  t103 = (v6447 | v6454)
  t104 = (v6481 * v6479)
  t105 = (v6487 + v6483)
  t106 = (v6489 * v3188)
  t107 = (v6514 - v6512)
  t108 = (v6516 * v5774)
  t109 = -(v6512)
  t110 = (v6530 - v6524)
  t111 = (v6546 + v6524)
  t112 = (v6550 + v6512)
  t113 = (v6710 * v6454)
  t114 = (v6700 - v6718)
  t115 = (v6730 + v6722)
  t116 = (v6722 - v6740)
  t117 = (v6752 + v6744)
  t118 = (v6782 + v6718)
  t119 = (v6790 + v6740)
  t120 = (v6814 + v6806)
  t121 = (v6816 + v5716)
  t122 = (v7000 * v6998)
  t123 = (v7006 >> 0x20)
  t124 = (v7015 >> 0x3c)
  t125 = (v7008 >> (zext<64>(extract<7:0>(v7017)) & 0x3f))
  t126 = (v7024 ^ v7002)
  t127 = (v7033 * v6998)
  t128 = (v7040 ^ v6994)
  t129 = (v6996 << 0x30)
  t130 = (v7051 | v6890)
  t131 = (v7065 * v7044)
  t132 = -(v7067)
  t133 = (v7083 * v7044)
  t134 = (v7089 ^ v6994)
  t135 = (v7091 ^ v7085)
  t136 = (v7105 * v7044)
  t137 = (v7111 - v7107)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2403)
  t202 = extract<55:48>(v2403)
  t203 = extract<47:40>(v2403)
  t204 = extract<39:32>(v2403)
  t205 = extract<31:24>(v2403)
  t206 = extract<23:16>(v2403)
  t207 = extract<15:8>(v2403)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2931)
  t223 = extract<55:48>(v2931)
  t224 = extract<47:40>(v2931)
  t225 = extract<39:32>(v2931)
  t226 = extract<31:24>(v2931)
  t227 = extract<23:16>(v2931)
  t228 = extract<15:8>(v2931)
  t229 = extract<63:56>(v3119)
  t230 = extract<55:48>(v3119)
  t231 = extract<47:40>(v3119)
  t232 = extract<39:32>(v3119)
  t233 = extract<31:24>(v3119)
  t234 = extract<23:16>(v3119)
  t235 = extract<15:8>(v3119)
  t236 = extract<63:56>(v3134)
  t237 = extract<55:48>(v3134)
  t238 = extract<47:40>(v3134)
  t239 = extract<39:32>(v3134)
  t240 = extract<31:24>(v3134)
  t241 = extract<23:16>(v3134)
  t242 = extract<15:8>(v3134)
  t243 = extract<63:56>(v3149)
  t244 = extract<55:48>(v3149)
  t245 = extract<47:40>(v3149)
  t246 = extract<39:32>(v3149)
  t247 = extract<31:24>(v3149)
  t248 = extract<23:16>(v3149)
  t249 = extract<15:8>(v3149)
  t250 = extract<63:56>(v3162)
  t251 = extract<55:48>(v3162)
  t252 = extract<47:40>(v3162)
  t253 = extract<39:32>(v3162)
  t254 = extract<31:24>(v3162)
  t255 = extract<23:16>(v3162)
  t256 = extract<15:8>(v3162)
  t257 = extract<63:56>(v3175)
  t258 = extract<55:48>(v3175)
  t259 = extract<47:40>(v3175)
  t260 = extract<39:32>(v3175)
  t261 = extract<31:24>(v3175)
  t262 = extract<23:16>(v3175)
  t263 = extract<15:8>(v3175)
  t264 = extract<63:56>(v3188)
  t265 = extract<55:48>(v3188)
  t266 = extract<47:40>(v3188)
  t267 = extract<39:32>(v3188)
  t268 = extract<31:24>(v3188)
  t269 = extract<23:16>(v3188)
  t270 = extract<15:8>(v3188)
  t271 = extract<63:56>(v3201)
  t272 = extract<55:48>(v3201)
  t273 = extract<47:40>(v3201)
  t274 = extract<39:32>(v3201)
  t275 = extract<31:24>(v3201)
  t276 = extract<23:16>(v3201)
  t277 = extract<15:8>(v3201)
  t278 = extract<63:56>(v3214)
  t279 = extract<55:48>(v3214)
  t280 = extract<47:40>(v3214)
  t281 = extract<39:32>(v3214)
  t282 = extract<31:24>(v3214)
  t283 = extract<23:16>(v3214)
  t284 = extract<15:8>(v3214)
  t285 = extract<63:56>(v4887)
  t286 = extract<55:48>(v4887)
  t287 = extract<47:40>(v4887)
  t288 = extract<39:32>(v4887)
  t289 = extract<31:24>(v4887)
  t290 = extract<23:16>(v4887)
  t291 = extract<15:8>(v4887)
  t292 = extract<63:56>(v4967)
  t293 = extract<55:48>(v4967)
  t294 = extract<47:40>(v4967)
  t295 = extract<39:32>(v4967)
  t296 = extract<31:24>(v4967)
  t297 = extract<23:16>(v4967)
  t298 = extract<15:8>(v4967)
  t299 = extract<63:56>(v5125)
  t300 = extract<55:48>(v5125)
  t301 = extract<47:40>(v5125)
  t302 = extract<39:32>(v5125)
  t303 = extract<31:24>(v5125)
  t304 = extract<23:16>(v5125)
  t305 = extract<15:8>(v5125)
  t306 = (((v5045 == 1) ? 0x1 : 0x0) & 0x1)
  t307 = zext<?>(v5185)
  t308 = (extract<31:0>(v5143) & v5186)
  t309 = extract<63:56>(v5716)
  t310 = extract<55:48>(v5716)
  t311 = extract<47:40>(v5716)
  t312 = extract<39:32>(v5716)
  t313 = extract<31:24>(v5716)
  t314 = extract<23:16>(v5716)
  t315 = extract<15:8>(v5716)
  t316 = extract<63:56>(v5735)
  t317 = extract<55:48>(v5735)
  t318 = extract<47:40>(v5735)
  t319 = extract<39:32>(v5735)
  t320 = extract<31:24>(v5735)
  t321 = extract<23:16>(v5735)
  t322 = extract<15:8>(v5735)
  t323 = extract<63:56>(v5774)
  t324 = extract<55:48>(v5774)
  t325 = extract<47:40>(v5774)
  t326 = extract<39:32>(v5774)
  t327 = extract<31:24>(v5774)
  t328 = extract<23:16>(v5774)
  t329 = extract<15:8>(v5774)
  t330 = extract<31:0>(v6024)
  t331 = (extract<31:0>(v6024) + zext<?>(v6043))
  t332 = (v6049 - (v6033 + zext<?>(v6067)))
  t333 = extract<63:56>(v6316)
  t334 = extract<55:48>(v6316)
  t335 = extract<47:40>(v6316)
  t336 = extract<39:32>(v6316)
  t337 = extract<31:24>(v6316)
  t338 = extract<23:16>(v6316)
  t339 = extract<15:8>(v6316)
  t340 = extract<63:56>(v5871)
  t341 = extract<55:48>(v5871)
  t342 = extract<47:40>(v5871)
  t343 = extract<39:32>(v5871)
  t344 = extract<31:24>(v5871)
  t345 = extract<23:16>(v5871)
  t346 = extract<15:8>(v5871)
  t347 = extract<63:56>(v5960)
  t348 = extract<55:48>(v5960)
  t349 = extract<47:40>(v5960)
  t350 = extract<39:32>(v5960)
  t351 = extract<31:24>(v5960)
  t352 = extract<23:16>(v5960)
  t353 = extract<15:8>(v5960)
  t354 = extract<63:56>(v6146)
  t355 = extract<55:48>(v6146)
  t356 = extract<47:40>(v6146)
  t357 = extract<39:32>(v6146)
  t358 = extract<31:24>(v6146)
  t359 = extract<23:16>(v6146)
  t360 = extract<15:8>(v6146)
  t361 = extract<63:56>(v6213)
  t362 = extract<55:48>(v6213)
  t363 = extract<47:40>(v6213)
  t364 = extract<39:32>(v6213)
  t365 = extract<31:24>(v6213)
  t366 = extract<23:16>(v6213)
  t367 = extract<15:8>(v6213)
  t368 = extract<63:56>(v6267)
  t369 = extract<55:48>(v6267)
  t370 = extract<47:40>(v6267)
  t371 = extract<39:32>(v6267)
  t372 = extract<31:24>(v6267)
  t373 = extract<23:16>(v6267)
  t374 = extract<15:8>(v6267)
  t375 = (((v6312 == 0) ? 0x1 : 0x0) & 0x66)
  t376 = zext<?>(v6400)
  t377 = extract<63:56>(v6417)
  t378 = extract<55:48>(v6417)
  t379 = extract<47:40>(v6417)
  t380 = extract<39:32>(v6417)
  t381 = extract<31:24>(v6417)
  t382 = extract<23:16>(v6417)
  t383 = extract<15:8>(v6417)
  t384 = extract<63:56>(v6497)
  t385 = extract<55:48>(v6497)
  t386 = extract<47:40>(v6497)
  t387 = extract<39:32>(v6497)
  t388 = extract<31:24>(v6497)
  t389 = extract<23:16>(v6497)
  t390 = extract<15:8>(v6497)
  t391 = extract<63:56>(v6558)
  t392 = extract<55:48>(v6558)
  t393 = extract<47:40>(v6558)
  t394 = extract<39:32>(v6558)
  t395 = extract<31:24>(v6558)
  t396 = extract<23:16>(v6558)
  t397 = extract<15:8>(v6558)
  t398 = extract<63:56>(v6872)
  t399 = extract<55:48>(v6872)
  t400 = extract<47:40>(v6872)
  t401 = extract<39:32>(v6872)
  t402 = extract<31:24>(v6872)
  t403 = extract<23:16>(v6872)
  t404 = extract<15:8>(v6872)
  t405 = extract<63:56>(v6880)
  t406 = extract<55:48>(v6880)
  t407 = extract<47:40>(v6880)
  t408 = extract<39:32>(v6880)
  t409 = extract<31:24>(v6880)
  t410 = extract<23:16>(v6880)
  t411 = extract<15:8>(v6880)
  t412 = extract<63:56>(v6912)
  t413 = extract<55:48>(v6912)
  t414 = extract<47:40>(v6912)
  t415 = extract<39:32>(v6912)
  t416 = extract<31:24>(v6912)
  t417 = extract<23:16>(v6912)
  t418 = extract<15:8>(v6912)
  t419 = extract<63:56>(v6910)
  t420 = extract<55:48>(v6910)
  t421 = extract<47:40>(v6910)
  t422 = extract<39:32>(v6910)
  t423 = extract<31:24>(v6910)
  t424 = extract<23:16>(v6910)
  t425 = extract<15:8>(v6910)
  t426 = extract<7:0>(v7058)
  t427 = (0x2 * extract<7:0>(v7058))
  t428 = (0x3 * extract<7:0>(v7058))
  t429 = (0x4 * extract<7:0>(v7058))
  t430 = (0x5 * extract<7:0>(v7058))
  t431 = (0x6 * extract<7:0>(v7058))
  t432 = (0x7 * extract<7:0>(v7058))
  t433 = (0x8 * extract<7:0>(v7058))
  t434 = (0x9 * extract<7:0>(v7058))
  t435 = (0xa * extract<7:0>(v7058))
  t436 = (0xb * extract<7:0>(v7058))
  t437 = (0xc * extract<7:0>(v7058))
  t438 = (0xd * extract<7:0>(v7058))
  t439 = (0xe * extract<7:0>(v7058))
  t440 = (0xf * extract<7:0>(v7058))
  t441 = (0x10 * extract<7:0>(v7058))
  t442 = (0x11 * extract<7:0>(v7058))
  t443 = (0x12 * extract<7:0>(v7058))
  t444 = (0x13 * extract<7:0>(v7058))
  t445 = (0x14 * extract<7:0>(v7058))
  t446 = (0x15 * extract<7:0>(v7058))
  t447 = (0x16 * extract<7:0>(v7058))
  t448 = (0x17 * extract<7:0>(v7058))
  t449 = (0x18 * extract<7:0>(v7058))
  t450 = (0x19 * extract<7:0>(v7058))
  t451 = (0x1a * extract<7:0>(v7058))
  t452 = (0x1b * extract<7:0>(v7058))
  t453 = (0x1c * extract<7:0>(v7058))
  t454 = (0x1d * extract<7:0>(v7058))
  t455 = (0x1e * extract<7:0>(v7058))
  t456 = (0x1f * extract<7:0>(v7058))
  t457 = (0x20 * extract<7:0>(v7058))
  t458 = (0x21 * extract<7:0>(v7058))
  t459 = (0x22 * extract<7:0>(v7058))
  t460 = (0x23 * extract<7:0>(v7058))
  t461 = (0x24 * extract<7:0>(v7058))
  t462 = (0x25 * extract<7:0>(v7058))
  t463 = (0x26 * extract<7:0>(v7058))
  t464 = (0x27 * extract<7:0>(v7058))
  t465 = (0x28 * extract<7:0>(v7058))
  t466 = (0x29 * extract<7:0>(v7058))
  t467 = (0x2a * extract<7:0>(v7058))
  t468 = (0x2b * extract<7:0>(v7058))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023bcef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410cd5d8: mov rbp, rsp
    rbp = v2783;

    // 0x1410cd5e2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1410cd5ea: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1410cd604: mov rdi, rcx
    rdi = v2826;

    // 0x1410cd61b: mov rdx, rsi
    rdx = v2805;

    // 0x1410cd61e: mov r8, rsi
    r8 = v2805;

    // 0x1410cd638: imul rsi, rdi
    rsi = v2874;

    // 0x1410cd63c: mov r9, rdi
    r9 = v2828;

    // 0x1410cd667: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410cd66c: add rax, rdx
    rax = t1;

    // 0x1410cd6b0: mov r11, rdi
    r11 = v3006;

    // 0x1410cd6d0: imul rdi, r11
    rdi = v3029;

    // 0x1410cd6d4: mov r14, r11
    r14 = v3008;

    // 0x1410cd707: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410cd70f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410cd718: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410cd720: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410cd72f: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1410cd737: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1410cd746: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1410cd752: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1410cd761: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1410cd770: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1410cd77c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1410cd78b: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1410cd7a5: mov rax, rcx
    rax = v3253;

    // 0x1410cd7ce: imul rsi, r11
    rsi = v3273;

    // 0x1410cd7e8: mov r8, r9
    r8 = v2886;

    // 0x1410cd7ef: imul rax, r9
    rax = v3328;

    // 0x1410cd817: imul rax, r14
    rax = v3407;

    // 0x1410cd841: imul rsi, r8
    rsi = v3446;

    // 0x1410cd84d: mov r14, r10
    r14 = v3147;

    // 0x1410cd850: mov rdx, r10
    rdx = v3147;

    // 0x1410cd856: mov rax, r10
    rax = v3147;

    // 0x1410cd86e: mov r15, r8
    r15 = v3515;

    // 0x1410cd875: add r15, r11
    r15 = v3511;

    // 0x1410cd886: mov rcx, r12
    rcx = v3547;

    // 0x1410cd88d: add rcx, r15
    rcx = v3528;

    // 0x1410cd8aa: mov r10, rcx
    r10 = v3560;

    // 0x1410cd8b0: add r10, r10
    r10 = v3588;

    // 0x1410cd8b3: add rcx, rsi
    rcx = v3584;

    // 0x1410cd8b6: mov rbx, rcx
    rbx = v3603;

    // 0x1410cd8b9: sub rcx, r10
    rcx = v3603;

    // 0x1410cd8d6: mov r10, r14
    r10 = v3484;

    // 0x1410cd905: mov r10, rdx
    r10 = v3577;

    // 0x1410cd95c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2807;

    // 0x1410cd96a: mov r15, r10
    r15 = v3848;

    // 0x1410cd97e: mov r8, r14
    r8 = v3484;

    // 0x1410cd981: xor r8, rsi
    r8 = v3895;

    // 0x1410cd988: mov rcx, r8
    rcx = v3906;

    // 0x1410cd98f: mov rax, r8
    rax = v3906;

    // 0x1410cd9b7: mov r8, r14
    r8 = v3484;

    // 0x1410cd9ba: xor r8, rdx
    r8 = v3956;

    // 0x1410cd9c1: mov rcx, r8
    rcx = v3967;

    // 0x1410cd9c8: mov rsi, r8
    rsi = v3967;

    // 0x1410cd9f3: mov r10, r14
    r10 = v3484;

    // 0x1410cd9f6: xor r10, r8
    r10 = v4024;

    // 0x1410cd9fd: mov rcx, r10
    rcx = v4035;

    // 0x1410cda04: mov rax, r10
    rax = v4035;

    // 0x1410cda22: mov r10, r14
    r10 = v3484;

    // 0x1410cda2c: xor r10, r8
    r10 = v4082;

    // 0x1410cda33: mov rcx, r10
    rcx = v4104;

    // 0x1410cda3a: mov rbx, r10
    rbx = v4104;

    // 0x1410cda68: imul r11, qword ptr [rbp - 0x10]
    r11 = v3937;

    // 0x1410cda82: xor r14, rax
    r14 = v4197;

    // 0x1410cda89: mov rcx, r14
    rcx = v4206;

    // 0x1410cda90: mov r10, r14
    r10 = v4206;

    // 0x1410cdac4: mov r8, rcx
    r8 = v4274;

    // 0x1410cdad1: mov rsi, rdi
    rsi = v4272;

    // 0x1410cdad4: mov r10, rdi
    r10 = v4272;

    // 0x1410cdad7: xor rsi, rax
    rsi = v4278;

    // 0x1410cdade: mov rcx, rsi
    rcx = v4291;

    // 0x1410cdae5: mov rdi, rsi
    rdi = v4291;

    // 0x1410cdaf2: mov rbx, r8
    rbx = v4320;

    // 0x1410cdb0d: mov r8, r10
    r8 = v4282;

    // 0x1410cdb10: xor r8, rsi
    r8 = v4351;

    // 0x1410cdb17: mov rcx, r8
    rcx = v4362;

    // 0x1410cdb1e: mov rax, r8
    rax = v4362;

    // 0x1410cdb3c: mov r8, r10
    r8 = v4282;

    // 0x1410cdb3f: mov r14, r10
    r14 = v4282;

    // 0x1410cdb42: xor r8, rsi
    r8 = v4409;

    // 0x1410cdb49: mov rcx, r8
    rcx = v4422;

    // 0x1410cdb50: mov r10, r8
    r10 = v4422;

    // 0x1410cdb82: mov r13, qword ptr [rbp - 0x18]
    r13 = v3008;

    // 0x1410cdb96: sub rsi, rdx
    rsi = v4502;

    // 0x1410cdba1: imul rsi, r8
    rsi = v4504;

    // 0x1410cdbb5: mov r10, r14
    r10 = v4413;

    // 0x1410cdbbc: xor r10, r8
    r10 = v4538;

    // 0x1410cdbc3: mov rcx, r10
    rcx = v4560;

    // 0x1410cdbca: mov rbx, r10
    rbx = v4560;

    // 0x1410cdc09: mov r11, rcx
    r11 = v4643;

    // 0x1410cdc1a: mov r8, r14
    r8 = v4413;

    // 0x1410cdc1d: xor r8, rax
    r8 = v4663;

    // 0x1410cdc24: mov rcx, r8
    rcx = v4674;

    // 0x1410cdc2b: mov r9, r8
    r9 = v4674;

    // 0x1410cdc46: add rsi, rdx
    rsi = v4525;

    // 0x1410cdc49: mov rax, r9
    rax = v4714;

    // 0x1410cdc6a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3201;

    // 0x1410cdc6e: mov rdi, r8
    rdi = v4766;

    // 0x1410cdc71: xor rdi, rax
    rdi = t2;

    // 0x1410cdc74: imul rdi, rax
    rdi = t3;

    // 0x1410cdc78: mov rcx, rdi
    rcx = v4777;

    // 0x1410cdc7b: shr rcx, 0x3c
    rcx = t4;

    // 0x1410cdc7f: mov rdx, rdi
    rdx = v4777;

    // 0x1410cdc82: shr rdx, 0x20
    rdx = t5;

    // 0x1410cdc86: shr rdx, cl
    rdx = t6;

    // 0x1410cdc89: add r10, rsi
    r10 = v4732;

    // 0x1410cdc8c: xor rdx, rdi
    rdx = t7;

    // 0x1410cdc8f: imul rdx, rax
    rdx = t8;

    // 0x1410cdc9d: mov rdi, r8
    rdi = v4766;

    // 0x1410cdca0: mov r9, r8
    r9 = v4766;

    // 0x1410cdca3: xor rdi, rsi
    rdi = t9;

    // 0x1410cdca6: imul rdi, rsi
    rdi = t10;

    // 0x1410cdcaa: mov rcx, rdi
    rcx = v4838;

    // 0x1410cdcad: shr rcx, 0x3c
    rcx = t11;

    // 0x1410cdcb1: mov rax, rdi
    rax = v4838;

    // 0x1410cdcb4: shr rax, 0x20
    rax = t12;

    // 0x1410cdcb8: shr rax, cl
    rax = t13;

    // 0x1410cdcbb: xor rax, rdi
    rax = t14;

    // 0x1410cdcbe: imul rax, rsi
    rax = t15;

    // 0x1410cdcc2: xor rdx, rax
    rdx = t16;

    // 0x1410cdccf: xor rcx, rdx
    rcx = t17;

    // 0x1410cdcd2: mov r8, rcx
    r8 = v4887;

    // 0x1410cdce6: mov rsi, r9
    rsi = v4829;

    // 0x1410cdce9: xor rsi, rdx
    rsi = t18;

    // 0x1410cdcec: imul rsi, rdx
    rsi = t19;

    // 0x1410cdcf0: mov rcx, rsi
    rcx = v4918;

    // 0x1410cdcf3: shr rcx, 0x3c
    rcx = t20;

    // 0x1410cdcf7: mov rdi, rsi
    rdi = v4918;

    // 0x1410cdcfa: shr rdi, 0x20
    rdi = t21;

    // 0x1410cdcfe: shr rdi, cl
    rdi = t22;

    // 0x1410cdd01: xor rdi, rsi
    rdi = t23;

    // 0x1410cdd04: imul rdi, rdx
    rdi = t24;

    // 0x1410cdd08: xor rdi, rax
    rdi = t25;

    // 0x1410cdd15: xor rdx, rdi
    rdx = t26;

    // 0x1410cdd2b: mov r13, r12
    r13 = v3857;

    // 0x1410cdd2e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3085;

    // 0x1410cdd49: imul r14, rcx
    r14 = v5013;

    // 0x1410cdd4d: mov rcx, r8
    rcx = v4894;

    // 0x1410cdd50: or rcx, rdx
    rcx = t27;

    // 0x1410cdd53: sete dil
    rdi = t28;

    // 0x1410cdd61: mov r8, r9
    r8 = v4829;

    // 0x1410cdd64: mov r11, r9
    r11 = v4829;

    // 0x1410cdd67: xor r8, rdx
    r8 = t29;

    // 0x1410cdd6a: imul r8, rdx
    r8 = t30;

    // 0x1410cdd6e: mov rcx, r8
    rcx = v5062;

    // 0x1410cdd71: shr rcx, 0x3c
    rcx = t31;

    // 0x1410cdd75: mov r9, r8
    r9 = v5062;

    // 0x1410cdd78: shr r9, 0x20
    r9 = t32;

    // 0x1410cdd7c: shr r9, cl
    r9 = t33;

    // 0x1410cdd7f: and dil, sil
    rdi = t34;

    // 0x1410cdd82: xor r9, r8
    r9 = t35;

    // 0x1410cdd85: imul r9, rdx
    r9 = t36;

    // 0x1410cdd89: xor r9, rax
    r9 = t37;

    // 0x1410cdd99: xor rcx, r9
    rcx = t38;

    // 0x1410cdda0: sete r15b
    r15 = t39;

    // 0x1410cddae: mov r9, r11
    r9 = v5053;

    // 0x1410cddb1: xor r9, r8
    r9 = t40;

    // 0x1410cddb4: imul r9, r8
    r9 = t41;

    // 0x1410cddb8: mov rcx, r9
    rcx = v5156;

    // 0x1410cddbb: shr rcx, 0x3c
    rcx = t42;

    // 0x1410cddbf: mov rdx, r9
    rdx = v5156;

    // 0x1410cddc2: shr rdx, 0x20
    rdx = t43;

    // 0x1410cddc6: shr rdx, cl
    rdx = t44;

    // 0x1410cddc9: movzx ecx, dil
    rcx = t45;

    // 0x1410cddcd: and r15d, ecx
    r15 = t46;

    // 0x1410cddd0: xor rdx, r9
    rdx = t47;

    // 0x1410cddd3: imul rdx, r8
    rdx = t48;

    // 0x1410cddd7: xor rdx, rax
    rdx = t49;

    // 0x1410cddda: sub rdx, r10
    rdx = t50;

    // 0x1410cdddd: sub rdx, r14
    rdx = t51;

    // 0x1410cddea: mov r12, qword ptr [rbp - 0x50]
    r12 = v3240;

    // 0x1410cddee: mov rdi, r12
    rdi = v5233;

    // 0x1410cddf1: xor rdi, rax
    rdi = v5231;

    // 0x1410cddf8: mov rcx, rdi
    rcx = v5244;

    // 0x1410cddff: mov r9, rdi
    r9 = v5244;

    // 0x1410cde13: add rsi, rdx
    rsi = t52;

    // 0x1410cde27: mov rdi, r12
    rdi = v5233;

    // 0x1410cde2a: xor rdi, rdx
    rdi = v5294;

    // 0x1410cde31: mov rcx, rdi
    rcx = v5305;

    // 0x1410cde38: mov rax, rdi
    rax = v5305;

    // 0x1410cde63: mov r9, r12
    r9 = v5233;

    // 0x1410cde66: xor r9, rdx
    r9 = v5361;

    // 0x1410cde6d: mov rcx, r9
    rcx = v5372;

    // 0x1410cde74: mov rbx, r9
    rbx = v5372;

    // 0x1410cde95: imul rsi, r15
    rsi = t53;

    // 0x1410cde9c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2886;

    // 0x1410cdea3: lea r13, [r14 + rsi]
    r13 = t54;

    // 0x1410cdea7: add r13, r10
    r13 = t55;

    // 0x1410cdeb4: sub rdx, r13
    rdx = t56;

    // 0x1410cdebf: imul rdx, r9
    rdx = v5455;

    // 0x1410cded3: mov r11, r12
    r11 = v5233;

    // 0x1410cded6: xor r11, rdi
    r11 = v5489;

    // 0x1410cdedd: mov rcx, r11
    rcx = v5500;

    // 0x1410cdee4: mov r9, r11
    r9 = v5500;

    // 0x1410cdf0e: mov r8, rdi
    r8 = v5571;

    // 0x1410cdf1b: xor r12, r9
    r12 = v5575;

    // 0x1410cdf22: mov rcx, r12
    rcx = v5584;

    // 0x1410cdf29: mov r11, r12
    r11 = v5584;

    // 0x1410cdf43: mov rax, r11
    rax = v5633;

    // 0x1410cdf4c: sub rax, rsi
    rax = t57;

    // 0x1410cdf4f: sub rax, rdx
    rax = t58;

    // 0x1410cdf5c: add rcx, rax
    rcx = t59;

    // 0x1410cdf5f: add r13, qword ptr [rbp - 0x70]
    r13 = t60;

    // 0x1410cdf63: add r13, rdx
    r13 = t61;

    // 0x1410cdf70: add rax, r13
    rax = t62;

    // 0x1410cdf77: mov r12, r8
    r12 = v5615;

    // 0x1410cdf7a: add rax, rcx
    rax = v5702;

    // 0x1410cdf81: or r15, qword ptr [rbp - 0x78]
    r15 = t63;

    // 0x1410cdf89: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3149;

    // 0x1410cdf90: mov rax, qword ptr [rbp - 0x30]
    rax = v3119;

    // 0x1410cdf94: sub rax, r8
    rax = t64;

    // 0x1410cdf97: mov rdx, r15
    rdx = v5735;

    // 0x1410cdf9a: or rdx, qword ptr [rbp - 0x58]
    rdx = t65;

    // 0x1410cdf9e: or rdx, qword ptr [rbp - 0x18]
    rdx = v5767;

    // 0x1410cdfa2: imul rax, rdx
    rax = t66;

    // 0x1410cdfa6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x1410cdfb0: mov r9, qword ptr [rbp - 0x50]
    r9 = v3240;

    // 0x1410cdfb4: mov rdi, r9
    rdi = v5802;

    // 0x1410cdfba: add rax, r8
    rax = t67;

    // 0x1410cdfbd: mov r15, r8
    r15 = v5753;

    // 0x1410cdfce: sub rdi, rax
    rdi = t68;

    // 0x1410cdfd1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5463;

    // 0x1410cdfd5: imul rdi, rsi
    rdi = v5829;

    // 0x1410cdfd9: sub rcx, rax
    rcx = t68;

    // 0x1410cdfdc: sub rcx, rdi
    rcx = t69;

    // 0x1410cdfdf: add rdi, rax
    rdi = t70;

    // 0x1410cdfe6: add rdi, rcx
    rdi = v5859;

    // 0x1410cdfe9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2931;

    // 0x1410cdff0: imul rcx, rdx
    rcx = t71;

    // 0x1410cdff4: mov r8, rdx
    r8 = v5774;

    // 0x1410cdffb: mov rax, qword ptr [rbp - 0xd0]
    rax = v2910;

    // 0x1410ce002: add rax, qword ptr [rbp - 0x60]
    rax = t72;

    // 0x1410ce006: sub rax, rcx
    rax = t73;

    // 0x1410ce009: add rcx, qword ptr [rbp - 0xd8]
    rcx = t74;

    // 0x1410ce010: mov rdx, rcx
    rdx = v5916;

    // 0x1410ce01d: add rcx, rdx
    rcx = t75;

    // 0x1410ce020: mov rdx, r12
    rdx = v5714;

    // 0x1410ce023: or rdx, rsi
    rdx = v5837;

    // 0x1410ce02a: imul rax, rdx
    rax = v5908;

    // 0x1410ce02e: add rcx, rax
    rcx = t76;

    // 0x1410ce031: mov rax, r9
    rax = v5802;

    // 0x1410ce034: mov rdx, r9
    rdx = v5802;

    // 0x1410ce037: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3201;

    // 0x1410ce03b: or rdx, rbx
    rdx = v5972;

    // 0x1410ce03e: add r9, rbx
    r9 = v5972;

    // 0x1410ce041: mov r10, r9
    r10 = v5981;

    // 0x1410ce051: mov r14, rax
    r14 = v5968;

    // 0x1410ce057: and r10, rdx
    r10 = t77;

    // 0x1410ce05e: shr rbx, 0x28
    rbx = t78;

    // 0x1410ce065: or r13d, ebx
    r13 = t79;

    // 0x1410ce06b: adc eax, ebx
    rax = t80;

    // 0x1410ce073: sbb eax, r13d
    rax = t81;

    // 0x1410ce076: shl rax, 0x28
    rax = t82;

    // 0x1410ce07a: or rax, r9
    rax = v6082;

    // 0x1410ce07d: mov r9, rax
    r9 = v6089;

    // 0x1410ce08a: imul rdx, rax
    rdx = t83;

    // 0x1410ce08e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3134;

    // 0x1410ce095: sub r9, rax
    r9 = t84;

    // 0x1410ce098: imul r9, rsi
    r9 = v6106;

    // 0x1410ce09c: sub rdx, rax
    rdx = t85;

    // 0x1410ce09f: sub rdx, r9
    rdx = t86;

    // 0x1410ce0a6: add rdx, r9
    rdx = v6114;

    // 0x1410ce0a9: add rdx, rax
    rdx = t87;

    // 0x1410ce0ac: or r8, rsi
    r8 = t88;

    // 0x1410ce0af: mov rbx, rsi
    rbx = v5837;

    // 0x1410ce0bc: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3484;

    // 0x1410ce0c7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3848;

    // 0x1410ce0d1: imul r14, r8
    r14 = t89;

    // 0x1410ce0d8: sub rax, r14
    rax = t90;

    // 0x1410ce0df: add rax, r14
    rax = v6181;

    // 0x1410ce0e2: add rax, r10
    rax = t91;

    // 0x1410ce0e5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4413;

    // 0x1410ce0e9: sub r15, rsi
    r15 = v5821;

    // 0x1410ce0ec: mov r14, qword ptr [rbp - 0x28]
    r14 = v5735;

    // 0x1410ce0f0: or r14, rbx
    r14 = t92;

    // 0x1410ce0f3: or r14, r12
    r14 = v6233;

    // 0x1410ce0f6: or r14, qword ptr [rbp - 0x18]
    r14 = v6240;

    // 0x1410ce0fa: imul r14, r15
    r14 = t93;

    // 0x1410ce0fe: mov r10, qword ptr [rbp - 0x80]
    r10 = v5125;

    // 0x1410ce102: or r10, qword ptr [rbp - 0x88]
    r10 = t94;

    // 0x1410ce109: add r14, rsi
    r14 = v6254;

    // 0x1410ce10c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3162;

    // 0x1410ce110: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3227;

    // 0x1410ce117: sub rsi, r8
    rsi = t95;

    // 0x1410ce12c: or r10, qword ptr [rbp - 0x90]
    r10 = t96;

    // 0x1410ce133: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2673;

    // 0x1410ce13a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5716;

    // 0x1410ce15e: setne cl
    rcx = t97;

    // 0x1410ce161: or cl, bl
    rcx = t97;

    // 0x1410ce163: and cl, r9b
    rcx = t98;

    // 0x1410ce166: movzx ecx, cl
    rcx = t99;

    // 0x1410ce169: mov r9, qword ptr [rbp - 0x20]
    r9 = v5938;

    // 0x1410ce16d: or rcx, r9
    rcx = t100;

    // 0x1410ce170: imul rcx, rsi
    rcx = t101;

    // 0x1410ce174: add rcx, r8
    rcx = t102;

    // 0x1410ce17e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2976;

    // 0x1410ce185: or rcx, r13
    rcx = v6291;

    // 0x1410ce188: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5463;

    // 0x1410ce18c: or rcx, rbx
    rcx = v6445;

    // 0x1410ce18f: mov r8, qword ptr [rbp - 0x28]
    r8 = v5735;

    // 0x1410ce193: or rcx, r8
    rcx = t103;

    // 0x1410ce196: or rcx, r12
    rcx = v6456;

    // 0x1410ce199: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4643;

    // 0x1410ce19d: or rcx, rdi
    rcx = v6463;

    // 0x1410ce1a0: mov rdx, rcx
    rdx = v6472;

    // 0x1410ce1ad: imul rcx, rdx
    rcx = t104;

    // 0x1410ce1bb: add rdx, rcx
    rdx = t105;

    // 0x1410ce1be: imul rdx, qword ptr [rbp - 0xf0]
    rdx = t106;

    // 0x1410ce1cd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3175;

    // 0x1410ce1d4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3214;

    // 0x1410ce1db: sub rdx, rcx
    rdx = t107;

    // 0x1410ce1de: imul rdx, qword ptr [rbp - 0x30]
    rdx = t108;

    // 0x1410ce1e3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4413;

    // 0x1410ce1e7: sub rsi, rcx
    rsi = t109;

    // 0x1410ce1ea: sub rsi, rdx
    rsi = t110;

    // 0x1410ce1ed: imul rsi, r9
    rsi = v6538;

    // 0x1410ce1f1: add rsi, rdx
    rsi = t111;

    // 0x1410ce1f4: add rsi, rcx
    rsi = t112;

    // 0x1410ce213: sub r11, rax
    r11 = v5633;

    // 0x1410ce223: add rax, qword ptr [rbp - 0x70]
    rax = v3106;

    // 0x1410ce238: add rdx, rcx
    rdx = v6619;

    // 0x1410ce24c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4320;

    // 0x1410ce26f: add rcx, rdx
    rcx = v6664;

    // 0x1410ce272: imul rcx, qword ptr [rbp - 0x58]
    rcx = v6666;

    // 0x1410ce28b: sub rdx, rsi
    rdx = v6678;

    // 0x1410ce29b: imul rdi, r8
    rdi = t113;

    // 0x1410ce29f: sub rdx, rdi
    rdx = t114;

    // 0x1410ce2ac: add r8, rdx
    r8 = t115;

    // 0x1410ce2af: imul r8, rbx
    r8 = v6732;

    // 0x1410ce2b3: sub rdx, r8
    rdx = t116;

    // 0x1410ce2c0: add r9, rdx
    r9 = t117;

    // 0x1410ce2c7: add rax, qword ptr [rbp - 0x68]
    rax = v2805;

    // 0x1410ce2ce: add rax, rsi
    rax = v6774;

    // 0x1410ce2d1: add rax, rdi
    rax = t118;

    // 0x1410ce2d4: add rax, r8
    rax = t119;

    // 0x1410ce2d7: add rax, r9
    rax = v6798;

    // 0x1410ce2e4: add rcx, rax
    rcx = t120;

    // 0x1410ce2e7: add rcx, qword ptr [rbp - 0x10]
    rcx = t121;

    // 0x1410ce2eb: mov r12, r10
    r12 = v6314;

    // 0x1410ce2f5: pop rbp
    rbp = v2057;

    // 0x1403b3253: mov rsp, r12
    rsp = v6832;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5871;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5960;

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
    r9 = v6146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6213;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6267;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6417;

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
    rbx = v6497;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6558;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6866;

    // 0x14014ff7b: mov rax, rcx
    rax = v6860;

    // 0x14014ff88: mov r10, rsi
    r10 = v6994;

    // 0x14014ff8b: imul r10, r8
    r10 = t122;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7002;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t123;

    // 0x14014ff96: mov rcx, r10
    rcx = v7002;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t124;

    // 0x14014ff9d: shr rbx, cl
    rbx = t125;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6916;

    // 0x14014ffa3: xor rbx, r10
    rbx = t126;

    // 0x14014ffa6: imul rbx, r8
    rbx = t127;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t128;

    // 0x14014ffad: shl rax, 0x30
    rax = t129;

    // 0x14014ffb1: or rax, r9
    rax = t130;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t131;

    // 0x14014ffc9: neg rcx
    rcx = t132;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t133;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t134;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t135;

    // 0x14014fff8: imul rdx, rbx
    rdx = t136;

    // 0x140150003: sub r9, rdx
    r9 = t137;

    // 0x140150006: mov rdx, rax
    rdx = v7058;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee77 = t145;
    *(uint8_t*)0x7fff001fee76 = t146;
    *(uint8_t*)0x7fff001fee75 = t147;
    *(uint8_t*)0x7fff001fee74 = t148;
    *(uint8_t*)0x7fff001fee73 = t149;
    *(uint8_t*)0x7fff001fee72 = t150;
    *(uint8_t*)0x7fff001fee71 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feecf = t159;
    *(uint8_t*)0x7fff001feece = t160;
    *(uint8_t*)0x7fff001feecd = t161;
    *(uint8_t*)0x7fff001feecc = t162;
    *(uint8_t*)0x7fff001feecb = t163;
    *(uint8_t*)0x7fff001feeca = t164;
    *(uint8_t*)0x7fff001feec9 = t165;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001fef2f = t173;
    *(uint8_t*)0x7fff001fef2e = t174;
    *(uint8_t*)0x7fff001fef2d = t175;
    *(uint8_t*)0x7fff001fef2c = t176;
    *(uint8_t*)0x7fff001fef2b = t177;
    *(uint8_t*)0x7fff001fef2a = t178;
    *(uint8_t*)0x7fff001fef29 = t179;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t180;
    *(uint8_t*)0x7fff001fef3e = t181;
    *(uint8_t*)0x7fff001fef3d = t182;
    *(uint8_t*)0x7fff001fef3c = t183;
    *(uint8_t*)0x7fff001fef3b = t184;
    *(uint8_t*)0x7fff001fef3a = t185;
    *(uint8_t*)0x7fff001fef39 = t186;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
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
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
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
    *(uint8_t*)0x7fff001fef97 = t201;
    *(uint8_t*)0x7fff001fef96 = t202;
    *(uint8_t*)0x7fff001fef95 = t203;
    *(uint8_t*)0x7fff001fef94 = t204;
    *(uint8_t*)0x7fff001fef93 = t205;
    *(uint8_t*)0x7fff001fef92 = t206;
    *(uint8_t*)0x7fff001fef91 = t207;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t208;
    *(uint8_t*)0x7fff001fef9e = t209;
    *(uint8_t*)0x7fff001fef9d = t210;
    *(uint8_t*)0x7fff001fef9c = t211;
    *(uint8_t*)0x7fff001fef9b = t212;
    *(uint8_t*)0x7fff001fef9a = t213;
    *(uint8_t*)0x7fff001fef99 = t214;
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
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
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

    // 0x140498688: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023bd00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023bd0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14023bd23: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410cd5d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410cd5fe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9a0af8217921bd8;

    // 0x1410cd621: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1410cd64c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x65;
    *(uint8_t*)0x7fff001fed5e = 0xa5;
    *(uint8_t*)0x7fff001fed5d = 0x87;
    *(uint8_t*)0x7fff001fed5c = 0xfe;
    *(uint8_t*)0x7fff001fed5b = 0xb0;
    *(uint8_t*)0x7fff001fed5a = 0xe2;
    *(uint8_t*)0x7fff001fed59 = 0x20;
    *(uint64_t*)0x7fff001fed58 = v2890;

    // 0x1410cd660: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0x85;
    *(uint8_t*)0x7fff001fed65 = 0x6d;
    *(uint8_t*)0x7fff001fed64 = 0x67;
    *(uint8_t*)0x7fff001fed63 = 0xd6;
    *(uint8_t*)0x7fff001fed62 = 0x25;
    *(uint8_t*)0x7fff001fed61 = 0xa5;
    *(uint64_t*)0x7fff001fed60 = v2910;

    // 0x1410cd66f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t222;
    *(uint8_t*)0x7fff001fed6e = t223;
    *(uint8_t*)0x7fff001fed6d = t224;
    *(uint8_t*)0x7fff001fed6c = t225;
    *(uint8_t*)0x7fff001fed6b = t226;
    *(uint8_t*)0x7fff001fed6a = t227;
    *(uint8_t*)0x7fff001fed69 = t228;
    *(uint64_t*)0x7fff001fed68 = v2931;

    // 0x1410cd68f: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xa461ba14ff1cba47;

    // 0x1410cd696: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2976;

    // 0x1410cd6a9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xa461ba14ff1cba48;

    // 0x1410cd6d7: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3008;

    // 0x1410cd6e5: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x54339042643a8029;

    // 0x1410cd6e8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1410cd6f9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x54339042643a802a;

    // 0x1410cd700: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3085;

    // 0x1410cd70b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa7;
    *(uint8_t*)0x7fff001fedc6 = 0x74;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0xd2;
    *(uint8_t*)0x7fff001fedc3 = 0xa8;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0xde;
    *(uint64_t*)0x7fff001fedc0 = v3106;

    // 0x1410cd714: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t229;
    *(uint8_t*)0x7fff001fee06 = t230;
    *(uint8_t*)0x7fff001fee05 = t231;
    *(uint8_t*)0x7fff001fee04 = t232;
    *(uint8_t*)0x7fff001fee03 = t233;
    *(uint8_t*)0x7fff001fee02 = t234;
    *(uint8_t*)0x7fff001fee01 = t235;
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x1410cd728: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t236;
    *(uint8_t*)0x7fff001fed56 = t237;
    *(uint8_t*)0x7fff001fed55 = t238;
    *(uint8_t*)0x7fff001fed54 = t239;
    *(uint8_t*)0x7fff001fed53 = t240;
    *(uint8_t*)0x7fff001fed52 = t241;
    *(uint8_t*)0x7fff001fed51 = t242;
    *(uint64_t*)0x7fff001fed50 = v3134;

    // 0x1410cd73f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t243;
    *(uint8_t*)0x7fff001fed7e = t244;
    *(uint8_t*)0x7fff001fed7d = t245;
    *(uint8_t*)0x7fff001fed7c = t246;
    *(uint8_t*)0x7fff001fed7b = t247;
    *(uint8_t*)0x7fff001fed7a = t248;
    *(uint8_t*)0x7fff001fed79 = t249;
    *(uint64_t*)0x7fff001fed78 = v3149;

    // 0x1410cd74e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t250;
    *(uint8_t*)0x7fff001fedd6 = t251;
    *(uint8_t*)0x7fff001fedd5 = t252;
    *(uint8_t*)0x7fff001fedd4 = t253;
    *(uint8_t*)0x7fff001fedd3 = t254;
    *(uint8_t*)0x7fff001fedd2 = t255;
    *(uint8_t*)0x7fff001fedd1 = t256;
    *(uint64_t*)0x7fff001fedd0 = v3162;

    // 0x1410cd75a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t257;
    *(uint8_t*)0x7fff001fed36 = t258;
    *(uint8_t*)0x7fff001fed35 = t259;
    *(uint8_t*)0x7fff001fed34 = t260;
    *(uint8_t*)0x7fff001fed33 = t261;
    *(uint8_t*)0x7fff001fed32 = t262;
    *(uint8_t*)0x7fff001fed31 = t263;
    *(uint64_t*)0x7fff001fed30 = v3175;

    // 0x1410cd769: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t264;
    *(uint8_t*)0x7fff001fed46 = t265;
    *(uint8_t*)0x7fff001fed45 = t266;
    *(uint8_t*)0x7fff001fed44 = t267;
    *(uint8_t*)0x7fff001fed43 = t268;
    *(uint8_t*)0x7fff001fed42 = t269;
    *(uint8_t*)0x7fff001fed41 = t270;
    *(uint64_t*)0x7fff001fed40 = v3188;

    // 0x1410cd778: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v3201;

    // 0x1410cd784: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t278;
    *(uint8_t*)0x7fff001fed3e = t279;
    *(uint8_t*)0x7fff001fed3d = t280;
    *(uint8_t*)0x7fff001fed3c = t281;
    *(uint8_t*)0x7fff001fed3b = t282;
    *(uint8_t*)0x7fff001fed3a = t283;
    *(uint8_t*)0x7fff001fed39 = t284;
    *(uint64_t*)0x7fff001fed38 = v3214;

    // 0x1410cd793: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc0;
    *(uint8_t*)0x7fff001fed4e = 0x6b;
    *(uint8_t*)0x7fff001fed4d = 0xcc;
    *(uint8_t*)0x7fff001fed4c = 0x96;
    *(uint8_t*)0x7fff001fed4b = 0x6;
    *(uint8_t*)0x7fff001fed4a = 0xd0;
    *(uint8_t*)0x7fff001fed49 = 0x74;
    *(uint64_t*)0x7fff001fed48 = v3227;

    // 0x1410cd79e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3240;

    // 0x1410cd7eb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2886;

    // 0x1410cd800: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x1410cd878: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1410cd8cf: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410cd90e: cmp r11, r15
    *(bytes<0>*)<sym> = v3511;

    // 0x1410cd914: cmp rdx, r15
    *(bytes<0>*)<sym> = v3577;

    // 0x1410cd93b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410cd96d: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x42;
    *(uint8_t*)0x7fff001fed8e = 0x87;
    *(uint8_t*)0x7fff001fed8d = 0x21;
    *(uint8_t*)0x7fff001fed8c = 0x64;
    *(uint8_t*)0x7fff001fed8b = 0xab;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0x8f;
    *(uint64_t*)0x7fff001fed88 = v3848;

    // 0x1410cda25: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3484;

    // 0x1410cdab0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8adff2a75a5e88a8;

    // 0x1410cdaf5: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4320;

    // 0x1410cdb9d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x1410cdbb8: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4413;

    // 0x1410cdbde: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4173;

    // 0x1410cdbf9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe7ea705d9dd75665;

    // 0x1410cdc0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4643;

    // 0x1410cdc3f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xac;
    *(uint8_t*)0x7fff001fed9e = 0x31;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0xdb;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0x63;
    *(uint8_t*)0x7fff001fed99 = 0x9b;
    *(uint64_t*)0x7fff001fed98 = v4714;

    // 0x1410cdcd5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t285;
    *(uint8_t*)0x7fff001fedae = t286;
    *(uint8_t*)0x7fff001fedad = t287;
    *(uint8_t*)0x7fff001fedac = t288;
    *(uint8_t*)0x7fff001fedab = t289;
    *(uint8_t*)0x7fff001fedaa = t290;
    *(uint8_t*)0x7fff001feda9 = t291;
    *(uint64_t*)0x7fff001feda8 = v4887;

    // 0x1410cdd18: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t292;
    *(uint8_t*)0x7fff001feda6 = t293;
    *(uint8_t*)0x7fff001feda5 = t294;
    *(uint8_t*)0x7fff001feda4 = t295;
    *(uint8_t*)0x7fff001feda3 = t296;
    *(uint8_t*)0x7fff001feda2 = t297;
    *(uint8_t*)0x7fff001feda1 = t298;
    *(uint64_t*)0x7fff001feda0 = v4967;

    // 0x1410cdd25: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x66;

    // 0x1410cdd45: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5021;

    // 0x1410cdd9c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t299;
    *(uint8_t*)0x7fff001fedb6 = t300;
    *(uint8_t*)0x7fff001fedb5 = t301;
    *(uint8_t*)0x7fff001fedb4 = t302;
    *(uint8_t*)0x7fff001fedb3 = t303;
    *(uint8_t*)0x7fff001fedb2 = t304;
    *(uint8_t*)0x7fff001fedb1 = t305;
    *(uint64_t*)0x7fff001fedb0 = v5125;

    // 0x1410cddc9: movzx ecx, dil
    *(bytes<0>*)<sym> = t306;
    *(bytes<0>*)<sym> = t307;

    // 0x1410cddcd: and r15d, ecx
    *(bytes<0>*)<sym> = t308;

    // 0x1410cdebb: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5463;

    // 0x1410cdf07: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x83cc5ba5ee6356df;

    // 0x1410cdf7d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
    *(uint64_t*)0x7fff001fee20 = v5716;

    // 0x1410cdf85: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t316;
    *(uint8_t*)0x7fff001fee0e = t317;
    *(uint8_t*)0x7fff001fee0d = t318;
    *(uint8_t*)0x7fff001fee0c = t319;
    *(uint8_t*)0x7fff001fee0b = t320;
    *(uint8_t*)0x7fff001fee0a = t321;
    *(uint8_t*)0x7fff001fee09 = t322;
    *(uint64_t*)0x7fff001fee08 = v5735;

    // 0x1410cdff7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t323;
    *(uint8_t*)0x7fff001fee06 = t324;
    *(uint8_t*)0x7fff001fee05 = t325;
    *(uint8_t*)0x7fff001fee04 = t326;
    *(uint8_t*)0x7fff001fee03 = t327;
    *(uint8_t*)0x7fff001fee02 = t328;
    *(uint8_t*)0x7fff001fee01 = t329;
    *(uint64_t*)0x7fff001fee00 = v5774;

    // 0x1410ce026: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5938;

    // 0x1410ce065: or r13d, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x1410ce068: cmp r10, r14
    *(bytes<0>*)<sym> = v6010;

    // 0x1410ce06b: adc eax, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x1410ce070: cmp r10, r9
    *(bytes<0>*)<sym> = v6010;

    // 0x1410ce073: sbb eax, r13d
    *(bytes<0>*)<sym> = t332;

    // 0x1410ce13e: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t333;
    *(uint8_t*)0x7fff001fee46 = t334;
    *(uint8_t*)0x7fff001fee45 = t335;
    *(uint8_t*)0x7fff001fee44 = t336;
    *(uint8_t*)0x7fff001fee43 = t337;
    *(uint8_t*)0x7fff001fee42 = t338;
    *(uint8_t*)0x7fff001fee41 = t339;
    *(uint64_t*)0x7fff001fee40 = v6316;

    // 0x1410ce141: mov qword ptr [r10 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v5871;

    // 0x1410ce145: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
    *(uint64_t*)0x7fff001fee70 = v5960;

    // 0x1410ce149: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v6146;

    // 0x1410ce150: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
    *(uint64_t*)0x7fff001fef30 = v6213;

    // 0x1410ce157: mov qword ptr [r10 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v6267;

    // 0x1410ce166: movzx ecx, cl
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x1410ce177: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t377;
    *(uint8_t*)0x7fff001fef46 = t378;
    *(uint8_t*)0x7fff001fef45 = t379;
    *(uint8_t*)0x7fff001fef44 = t380;
    *(uint8_t*)0x7fff001fef43 = t381;
    *(uint8_t*)0x7fff001fef42 = t382;
    *(uint8_t*)0x7fff001fef41 = t383;
    *(uint64_t*)0x7fff001fef40 = v6417;

    // 0x1410ce1c6: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t384;
    *(uint8_t*)0x7fff001fef96 = t385;
    *(uint8_t*)0x7fff001fef95 = t386;
    *(uint8_t*)0x7fff001fef94 = t387;
    *(uint8_t*)0x7fff001fef93 = t388;
    *(uint8_t*)0x7fff001fef92 = t389;
    *(uint8_t*)0x7fff001fef91 = t390;
    *(uint64_t*)0x7fff001fef90 = v6497;

    // 0x1410ce1f7: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
    *(uint64_t*)0x7fff001fefb0 = v6558;

    // 0x1410ce23b: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6631;

    // 0x1403b3256: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403b325b;

    // 0x1403b3263: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403b3267;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t398;
    *(uint8_t*)0x7fff001feff6 = t399;
    *(uint8_t*)0x7fff001feff5 = t400;
    *(uint8_t*)0x7fff001feff4 = t401;
    *(uint8_t*)0x7fff001feff3 = t402;
    *(uint8_t*)0x7fff001feff2 = t403;
    *(uint8_t*)0x7fff001feff1 = t404;
    *(uint64_t*)0x7fff001feff0 = v6872;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t405;
    *(uint8_t*)0x7fff001fefee = t406;
    *(uint8_t*)0x7fff001fefed = t407;
    *(uint8_t*)0x7fff001fefec = t408;
    *(uint8_t*)0x7fff001fefeb = t409;
    *(uint8_t*)0x7fff001fefea = t410;
    *(uint8_t*)0x7fff001fefe9 = t411;
    *(uint64_t*)0x7fff001fefe8 = v6880;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t412;
    *(uint8_t*)0x7fff001fefe6 = t413;
    *(uint8_t*)0x7fff001fefe5 = t414;
    *(uint8_t*)0x7fff001fefe4 = t415;
    *(uint8_t*)0x7fff001fefe3 = t416;
    *(uint8_t*)0x7fff001fefe2 = t417;
    *(uint8_t*)0x7fff001fefe1 = t418;
    *(uint64_t*)0x7fff001fefe0 = v6912;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t419;
    *(uint8_t*)0x7fff001fefde = t420;
    *(uint8_t*)0x7fff001fefdd = t421;
    *(uint8_t*)0x7fff001fefdc = t422;
    *(uint8_t*)0x7fff001fefdb = t423;
    *(uint8_t*)0x7fff001fefda = t424;
    *(uint8_t*)0x7fff001fefd9 = t425;
    *(uint64_t*)0x7fff001fefd8 = v6910;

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
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;
```
