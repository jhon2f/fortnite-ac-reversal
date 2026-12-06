# Devirtualized pseudocode — chain driver_14044c44b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c44b` |
| seed | `0x50e12e64b02ba9e9` |
| insns_emulated | `4000` |
| expected_insns | `1875` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1728 |
| raw mem_writes | 5985 |
| stmts after lifting | 3741 |
| constant-only writes before fold | 2338 |
| constant-only writes after fold  | 2338 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1546 |
| CSE duplicate RHS avoided | 107 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255e8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x1)
    t2 = zext<?>(v4100)
    t3 = (v4060 * v4101)
    t4 = (v4090 + v4108)
    t5 = (v4153 * v4101)
    t6 = (v4179 + v4187)
    t7 = (v4218 * v4101)
    t8 = (v4236 + v4244)
    t9 = (v4328 * v4101)
   t10 = (v4340 + v4336)
   t11 = (v4348 - v4356)
   t12 = (v4368 + v4360)
   t13 = (v4386 + v4394)
   t14 = (v4426 - v4419)
   t15 = (v4436 + v4428)
   t16 = (v4448 + v4456)
   t17 = (v4530 * v3131)
   t18 = (v4532 + v4557)
   t19 = (v5616 >> 0x2)
   t20 = zext<?>(v5625)
   t21 = zext<?>(v5718)
   t22 = zext<?>(v5726)
   t23 = zext<?>(v5738)
   t24 = zext<?>(v5746)
   t25 = zext<?>(v5755)
   t26 = zext<?>(v5764)
   t27 = zext<?>(v5767)
   t28 = zext<?>(v5776)
   t29 = zext<?>(v5783)
   t30 = zext<?>(v5791)
   t31 = zext<?>(v5799)
   t32 = zext<?>(v5816)
   t33 = zext<?>(v5826)
   t34 = zext<?>(v5870)
   t35 = concat(0x0, ((v5902 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v5937)
   t37 = zext<?>(v5945)
   t38 = zext<?>(v5959)
   t39 = zext<?>(v5968)
   t40 = concat(0x0, (((~(v5985) & ~(v5989)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5995)
   t42 = zext<?>(v6006)
   t43 = zext<?>(v6015)
   t44 = zext<?>(v6026)
   t45 = zext<?>(v6034)
   t46 = zext<?>(v6066)
   t47 = zext<?>(v6099)
   t48 = zext<?>(v6107)
   t49 = concat(0x0, ((v6194 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6198)
   t51 = concat(0x0, ((v6217 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v6225)
   t53 = zext<?>(v6304)
   t54 = zext<?>(v6312)
   t55 = zext<?>(v6315)
   t56 = concat(0x0, (((~(v6332) & ~(v6336)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v6357)
   t58 = zext<?>(v6365)
   t59 = concat(0x0, ((v6386 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6390)
   t61 = zext<?>(v6398)
   t62 = zext<?>(v6406)
   t63 = zext<?>(v6415)
   t64 = zext<?>(v6424)
   t65 = zext<?>(v6558)
   t66 = zext<?>(v6581)
   t67 = zext<?>(v7646)
   t68 = (v7857 * v4101)
   t69 = (v7869 + v7865)
   t70 = (v7899 + v7891)
   t71 = (v7919 + v7927)
   t72 = concat(extract<63:8>(v9127), (extract<7:0>(v4100) & v2968))
   t73 = zext<?>(v9236)
   t74 = (v9177 * v9237)
   t75 = (v9227 + v9239)
   t76 = (v9262 - v9264)
   t77 = -(v9264)
   t78 = (v9336 + v9362)
   t79 = (v9374 - v9362)
   t80 = (v9376 * v9384)
   t81 = (v9391 + v9366)
   t82 = (v9425 - v9416)
   t83 = (v9427 + v9435)
   t84 = (v9453 - v9416)
   t85 = (v9461 + v9435)
   t86 = (v9437 - v9477)
   t87 = (v9497 + v9477)
   t88 = (v9513 + v9505)
   t89 = (v9489 * v9384)
   t90 = (v9515 + v9523)
   t91 = (v9557 * v9559)
   t92 = (v9561 * v9237)
   t93 = (v9576 + v9559)
   t94 = (v9603 * v9237)
   t95 = (v9607 + v9601)
   t96 = (v9662 - v9655)
   t97 = (v9664 + v9672)
   t98 = (v9688 & v9686)
   t99 = (v9643 & v9686)
  t100 = (v9632 >> 0x29)
  t101 = zext<?>(v9720)
  t102 = zext<?>(v9736)
  t103 = zext<?>(v9760)
  t104 = (v9761 << 0x29)
  t105 = (v9769 + v9672)
  t106 = (v9776 + v9792)
  t107 = (v9808 - v9818)
  t108 = (v9818 + v9784)
  t109 = (v9838 + v9830)
  t110 = (v9822 * v9384)
  t111 = (v9840 + v9848)
  t112 = zext<?>(v10324)
  t113 = zext<?>(v10334)
  t114 = zext<?>(v10343)
  t115 = zext<?>(v10354)
  t116 = zext<?>(v10428)
  t117 = zext<?>(v10565)
  t118 = zext<?>(v10610)
  t119 = zext<?>(v10625)
  t120 = zext<?>(v10640)
  t121 = zext<?>(v10881)
  t122 = zext<?>(v11764)
  t123 = concat(0x0, (((~(v11792) & ~(v11796)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v11845)
  t125 = zext<?>(v11941)
  t126 = zext<?>(v11944)
  t127 = zext<?>(v11953)
  t128 = zext<?>(v11962)
  t129 = (v11963 << 0x18)
  t130 = (v11978 | v11971)
  t131 = (v11987 & v11980)
  t132 = (v12014 * v12007)
  t133 = (v12076 - v12068)
  t134 = (v12078 + v12099)
  t135 = (v12232 | v9237)
  t136 = (v12343 >> 0x22)
  t137 = (v12352 * v12345)
  t138 = (v12358 * v12345)
  t139 = (v12360 + v12341)
  t140 = (v12300 | v3586)
  t141 = (v12372 * v12364)
  t142 = (v12379 + v12354)
  t143 = (v12434 * v12424)
  t144 = (v12474 - v12482)
  t145 = (v12484 * v12432)
  t146 = (v12603 * v12629)
  t147 = (v12621 + v12631)
  t148 = (v12703 * v12629)
  t149 = (v12747 + v12711)
  t150 = (v12755 + v9243)
  t151 = (v12771 + v12763)
  t152 = (v12949 * v12947)
  t153 = (v12955 >> 0x20)
  t154 = (v12964 >> 0x3c)
  t155 = (v12957 >> (zext<64>(extract<7:0>(v12966)) & 0x3f))
  t156 = (v12973 ^ v12951)
  t157 = (v12982 * v12947)
  t158 = (v12989 ^ v12943)
  t159 = (v12945 << 0x30)
  t160 = (v13000 | v12839)
  t161 = (v13014 * v12993)
  t162 = -(v13016)
  t163 = (v13032 * v12993)
  t164 = (v13038 ^ v12943)
  t165 = (v13040 ^ v13034)
  t166 = (v13054 * v12993)
  t167 = (v13060 - v13056)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2050)
  t176 = extract<55:48>(v2050)
  t177 = extract<47:40>(v2050)
  t178 = extract<39:32>(v2050)
  t179 = extract<31:24>(v2050)
  t180 = extract<23:16>(v2050)
  t181 = extract<15:8>(v2050)
  t182 = extract<63:56>(v2054)
  t183 = extract<55:48>(v2054)
  t184 = extract<47:40>(v2054)
  t185 = extract<39:32>(v2054)
  t186 = extract<31:24>(v2054)
  t187 = extract<23:16>(v2054)
  t188 = extract<15:8>(v2054)
  t189 = extract<63:56>(v2058)
  t190 = extract<55:48>(v2058)
  t191 = extract<47:40>(v2058)
  t192 = extract<39:32>(v2058)
  t193 = extract<31:24>(v2058)
  t194 = extract<23:16>(v2058)
  t195 = extract<15:8>(v2058)
  t196 = extract<63:56>(v2056)
  t197 = extract<55:48>(v2056)
  t198 = extract<47:40>(v2056)
  t199 = extract<39:32>(v2056)
  t200 = extract<31:24>(v2056)
  t201 = extract<23:16>(v2056)
  t202 = extract<15:8>(v2056)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2055)
  t218 = extract<55:48>(v2055)
  t219 = extract<47:40>(v2055)
  t220 = extract<39:32>(v2055)
  t221 = extract<31:24>(v2055)
  t222 = extract<23:16>(v2055)
  t223 = extract<15:8>(v2055)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = extract<63:56>(v2403)
  t232 = extract<55:48>(v2403)
  t233 = extract<47:40>(v2403)
  t234 = extract<39:32>(v2403)
  t235 = extract<31:24>(v2403)
  t236 = extract<23:16>(v2403)
  t237 = extract<15:8>(v2403)
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2049)
  t246 = extract<55:48>(v2049)
  t247 = extract<47:40>(v2049)
  t248 = extract<39:32>(v2049)
  t249 = extract<31:24>(v2049)
  t250 = extract<23:16>(v2049)
  t251 = extract<15:8>(v2049)
  t252 = extract<63:56>(v2807)
  t253 = extract<55:48>(v2807)
  t254 = extract<47:40>(v2807)
  t255 = extract<39:32>(v2807)
  t256 = extract<31:24>(v2807)
  t257 = extract<23:16>(v2807)
  t258 = extract<15:8>(v2807)
  t259 = extract<63:56>(v3001)
  t260 = extract<55:48>(v3001)
  t261 = extract<47:40>(v3001)
  t262 = extract<39:32>(v3001)
  t263 = extract<31:24>(v3001)
  t264 = extract<23:16>(v3001)
  t265 = extract<15:8>(v3001)
  t266 = extract<63:56>(v3027)
  t267 = extract<55:48>(v3027)
  t268 = extract<47:40>(v3027)
  t269 = extract<39:32>(v3027)
  t270 = extract<31:24>(v3027)
  t271 = extract<23:16>(v3027)
  t272 = extract<15:8>(v3027)
  t273 = extract<63:56>(v3053)
  t274 = extract<55:48>(v3053)
  t275 = extract<47:40>(v3053)
  t276 = extract<39:32>(v3053)
  t277 = extract<31:24>(v3053)
  t278 = extract<23:16>(v3053)
  t279 = extract<15:8>(v3053)
  t280 = extract<63:56>(v3066)
  t281 = extract<55:48>(v3066)
  t282 = extract<47:40>(v3066)
  t283 = extract<39:32>(v3066)
  t284 = extract<31:24>(v3066)
  t285 = extract<23:16>(v3066)
  t286 = extract<15:8>(v3066)
  t287 = extract<63:56>(v3079)
  t288 = extract<55:48>(v3079)
  t289 = extract<47:40>(v3079)
  t290 = extract<39:32>(v3079)
  t291 = extract<31:24>(v3079)
  t292 = extract<23:16>(v3079)
  t293 = extract<15:8>(v3079)
  t294 = extract<63:56>(v3092)
  t295 = extract<55:48>(v3092)
  t296 = extract<47:40>(v3092)
  t297 = extract<39:32>(v3092)
  t298 = extract<31:24>(v3092)
  t299 = extract<23:16>(v3092)
  t300 = extract<15:8>(v3092)
  t301 = extract<63:56>(v3105)
  t302 = extract<55:48>(v3105)
  t303 = extract<47:40>(v3105)
  t304 = extract<39:32>(v3105)
  t305 = extract<31:24>(v3105)
  t306 = extract<23:16>(v3105)
  t307 = extract<15:8>(v3105)
  t308 = extract<63:56>(v3118)
  t309 = extract<55:48>(v3118)
  t310 = extract<47:40>(v3118)
  t311 = extract<39:32>(v3118)
  t312 = extract<31:24>(v3118)
  t313 = extract<23:16>(v3118)
  t314 = extract<15:8>(v3118)
  t315 = extract<63:56>(v3131)
  t316 = extract<55:48>(v3131)
  t317 = extract<47:40>(v3131)
  t318 = extract<39:32>(v3131)
  t319 = extract<31:24>(v3131)
  t320 = extract<23:16>(v3131)
  t321 = extract<15:8>(v3131)
  t322 = (extract<31:0>(v4098) >> 0x1f)
  t323 = extract<63:56>(v4101)
  t324 = extract<55:48>(v4101)
  t325 = extract<47:40>(v4101)
  t326 = extract<39:32>(v4101)
  t327 = extract<31:24>(v4100)
  t328 = extract<23:16>(v4100)
  t329 = extract<15:8>(v4100)
  t330 = extract<63:56>(v4398)
  t331 = extract<55:48>(v4398)
  t332 = extract<47:40>(v4398)
  t333 = extract<39:32>(v4398)
  t334 = extract<31:24>(v4398)
  t335 = extract<23:16>(v4398)
  t336 = extract<15:8>(v4398)
  t337 = extract<63:56>(v4460)
  t338 = extract<55:48>(v4460)
  t339 = extract<47:40>(v4460)
  t340 = extract<39:32>(v4460)
  t341 = extract<31:24>(v4460)
  t342 = extract<23:16>(v4460)
  t343 = extract<15:8>(v4460)
  t344 = (extract<31:0>(v5618) * 0x3e2a6a07)
  t345 = extract<63:56>(v5626)
  t346 = extract<55:48>(v5626)
  t347 = extract<47:40>(v5626)
  t348 = extract<39:32>(v5626)
  t349 = extract<31:24>(v5625)
  t350 = extract<23:16>(v5625)
  t351 = extract<15:8>(v5625)
  t352 = (v5625 & 0x7ff)
  t353 = (v5625 & 0x1f5)
  t354 = (v5738 + v5738)
  t355 = -(v5746)
  t356 = extract<31:0>((v5655 + v5756))
  t357 = (v5764 + 0x1f5)
  t358 = extract<31:0>((v5655 + v5734))
  t359 = (v5776 & 0x7ff)
  t360 = (v5767 & 0x7ff)
  t361 = (v5625 >> 0xb)
  t362 = (v5816 & 0x7ff)
  t363 = extract<31:24>(v5870)
  t364 = extract<23:16>(v5870)
  t365 = extract<15:8>(v5870)
  t366 = (v5791 - 0x1f5)
  t367 = extract<31:0>((v5927 + v5908))
  t368 = extract<63:56>(v5946)
  t369 = extract<55:48>(v5946)
  t370 = extract<47:40>(v5946)
  t371 = extract<39:32>(v5946)
  t372 = extract<31:24>((v5927 + v5908))
  t373 = extract<23:16>((v5927 + v5908))
  t374 = extract<15:8>((v5927 + v5908))
  t375 = (v5816 + v5816)
  t376 = (v5959 & 0x46e)
  t377 = (extract<15:0>(v5799) - extract<15:0>(v5791))
  t378 = (0x637 + v5945)
  t379 = (v5995 - extract<31:0>(v5991))
  t380 = (v6006 - v5968)
  t381 = (v6015 << 0xb)
  t382 = (v6026 | v5799)
  t383 = extract<63:56>(v6035)
  t384 = extract<55:48>(v6035)
  t385 = extract<47:40>(v6035)
  t386 = extract<39:32>(v6035)
  t387 = extract<31:24>(v6034)
  t388 = extract<23:16>(v6034)
  t389 = extract<15:8>(v6034)
  t390 = (v5625 >> 0x16)
  t391 = (v5995 & 0x7ff)
  t392 = (v6015 & 0x7ff)
  t393 = (extract<31:0>((v5927 + v5908)) & 0x7ff)
  t394 = (extract<31:0>(v6196) & extract<31:0>(v5908))
  t395 = (v6099 - 0x637)
  t396 = (extract<31:0>(v6223) | v6198)
  t397 = (v5937 >> 0xa)
  t398 = extract<31:0>((v6305 + (v6296 * 0x2)))
  t399 = (v6312 & 0xb7)
  t400 = (extract<15:0>(v6107) - extract<15:0>(v6099))
  t401 = extract<63:56>(v6344)
  t402 = extract<55:48>(v6344)
  t403 = extract<47:40>(v6344)
  t404 = extract<39:32>(v6344)
  t405 = extract<31:24>(v6344)
  t406 = extract<23:16>(v6344)
  t407 = extract<15:8>(v6344)
  t408 = (v5968 | extract<31:0>(v5991))
  t409 = -(v6357)
  t410 = (v6365 & 0x7ff)
  t411 = (extract<31:0>(v6388) & extract<31:0>(v5991))
  t412 = (v6390 | extract<31:0>(v6338))
  t413 = (v6398 + v6315)
  t414 = (v6066 + v6225)
  t415 = (v6415 - v6406)
  t416 = (v6424 << 0x16)
  t417 = extract<63:56>(v6559)
  t418 = extract<55:48>(v6559)
  t419 = extract<47:40>(v6559)
  t420 = extract<39:32>(v6559)
  t421 = extract<31:24>(v6558)
  t422 = extract<23:16>(v6558)
  t423 = extract<15:8>(v6558)
  t424 = (v6034 & 0x3fffff)
  t425 = extract<63:56>(v6582)
  t426 = extract<55:48>(v6582)
  t427 = extract<47:40>(v6582)
  t428 = extract<39:32>(v6582)
  t429 = extract<31:24>(v6581)
  t430 = extract<23:16>(v6581)
  t431 = extract<15:8>(v6581)
  t432 = extract<31:0>((0xffffffff96c00000 + (v7644 + v7642)))
  t433 = extract<31:24>((0xffffffff96c00000 + (v7644 + v7642)))
  t434 = extract<23:16>((0xffffffff96c00000 + (v7644 + v7642)))
  t435 = extract<15:8>((0xffffffff96c00000 + (v7644 + v7642)))
  t436 = extract<7:0>((0xffffffff96c00000 + (v7644 + v7642)))
  t437 = extract<63:56>(v7931)
  t438 = extract<55:48>(v7931)
  t439 = extract<47:40>(v7931)
  t440 = extract<39:32>(v7931)
  t441 = extract<31:24>(v7931)
  t442 = extract<23:16>(v7931)
  t443 = extract<15:8>(v7931)
  t444 = (extract<7:0>(v4100) & v2968)
  t445 = zext<?>(v9235)
  t446 = extract<63:56>(v9243)
  t447 = extract<55:48>(v9243)
  t448 = extract<47:40>(v9243)
  t449 = extract<39:32>(v9243)
  t450 = extract<31:24>(v9243)
  t451 = extract<23:16>(v9243)
  t452 = extract<15:8>(v9243)
  t453 = extract<63:56>(v9395)
  t454 = extract<55:48>(v9395)
  t455 = extract<47:40>(v9395)
  t456 = extract<39:32>(v9395)
  t457 = extract<31:24>(v9395)
  t458 = extract<23:16>(v9395)
  t459 = extract<15:8>(v9395)
  t460 = extract<63:56>(v9384)
  t461 = extract<55:48>(v9384)
  t462 = extract<47:40>(v9384)
  t463 = extract<39:32>(v9384)
  t464 = extract<31:24>(v9236)
  t465 = extract<23:16>(v9236)
  t466 = extract<15:8>(v9236)
  t467 = extract<63:56>(v9538)
  t468 = extract<55:48>(v9538)
  t469 = extract<47:40>(v9538)
  t470 = extract<39:32>(v9538)
  t471 = extract<31:24>(v9538)
  t472 = extract<23:16>(v9538)
  t473 = extract<15:8>(v9538)
  t474 = extract<63:56>(v9237)
  t475 = extract<55:48>(v9237)
  t476 = extract<47:40>(v9237)
  t477 = extract<39:32>(v9237)
  t478 = extract<63:56>(v9580)
  t479 = extract<55:48>(v9580)
  t480 = extract<47:40>(v9580)
  t481 = extract<39:32>(v9580)
  t482 = extract<31:24>(v9580)
  t483 = extract<23:16>(v9580)
  t484 = extract<15:8>(v9580)
  t485 = extract<63:56>(v9611)
  t486 = extract<55:48>(v9611)
  t487 = extract<47:40>(v9611)
  t488 = extract<39:32>(v9611)
  t489 = extract<31:24>(v9611)
  t490 = extract<23:16>(v9611)
  t491 = extract<15:8>(v9611)
  t492 = extract<31:0>(v9704)
  t493 = (v9697 - v9690)
  t494 = (extract<31:0>(v9704) + zext<?>(v9730))
  t495 = (v9736 - (v9720 + zext<?>(v9754)))
  t496 = extract<63:56>(v9852)
  t497 = extract<55:48>(v9852)
  t498 = extract<47:40>(v9852)
  t499 = extract<39:32>(v9852)
  t500 = extract<31:24>(v9852)
  t501 = extract<23:16>(v9852)
  t502 = extract<15:8>(v9852)
  t503 = (v5625 & 0x46e162)
  t504 = (v5625 + 0x46e162)
  t505 = (v10324 + v10324)
  t506 = (v10334 - v10343)
  t507 = (v5625 & 0xffffff)
  t508 = extract<31:24>(v10428)
  t509 = extract<23:16>(v10428)
  t510 = extract<15:8>(v10428)
  t511 = extract<7:0>(v10428)
  t512 = extract<31:24>(v10565)
  t513 = extract<23:16>(v10565)
  t514 = extract<15:8>(v10565)
  t515 = extract<7:0>(v10565)
  t516 = extract<31:24>(v10610)
  t517 = extract<23:16>(v10610)
  t518 = extract<15:8>(v10610)
  t519 = extract<7:0>(v10610)
  t520 = (v10334 & 0xffffff)
  t521 = extract<31:24>(v10625)
  t522 = extract<23:16>(v10625)
  t523 = extract<15:8>(v10625)
  t524 = extract<7:0>(v10625)
  t525 = (v10354 & 0xffffff)
  t526 = extract<63:56>(v10641)
  t527 = extract<55:48>(v10641)
  t528 = extract<47:40>(v10641)
  t529 = extract<39:32>(v10641)
  t530 = extract<31:24>(v10640)
  t531 = extract<23:16>(v10640)
  t532 = extract<15:8>(v10640)
  t533 = (v5625 >> 0x18)
  t534 = (v5625 >> 0x17)
  t535 = (v10640 - v10625)
  t536 = (v10881 & 0xb3)
  t537 = (v10625 - v10610)
  t538 = extract<63:56>(v11863)
  t539 = extract<55:48>(v11863)
  t540 = extract<47:40>(v11863)
  t541 = extract<39:32>(v11863)
  t542 = extract<31:24>(v11863)
  t543 = extract<23:16>(v11863)
  t544 = extract<15:8>(v11863)
  t545 = extract<63:56>(v11876)
  t546 = extract<55:48>(v11876)
  t547 = extract<47:40>(v11876)
  t548 = extract<39:32>(v11876)
  t549 = extract<31:24>(v11876)
  t550 = extract<23:16>(v11876)
  t551 = extract<15:8>(v11876)
  t552 = extract<63:56>(v11889)
  t553 = extract<55:48>(v11889)
  t554 = extract<47:40>(v11889)
  t555 = extract<39:32>(v11889)
  t556 = extract<31:24>(v11889)
  t557 = extract<23:16>(v11889)
  t558 = extract<15:8>(v11889)
  t559 = extract<63:56>(v11902)
  t560 = extract<55:48>(v11902)
  t561 = extract<47:40>(v11902)
  t562 = extract<39:32>(v11902)
  t563 = extract<31:24>(v11902)
  t564 = extract<23:16>(v11902)
  t565 = extract<15:8>(v11902)
  t566 = extract<63:56>(v11915)
  t567 = extract<55:48>(v11915)
  t568 = extract<47:40>(v11915)
  t569 = extract<39:32>(v11915)
  t570 = extract<31:24>(v11915)
  t571 = extract<23:16>(v11915)
  t572 = extract<15:8>(v11915)
  t573 = extract<63:56>(v11928)
  t574 = extract<55:48>(v11928)
  t575 = extract<47:40>(v11928)
  t576 = extract<39:32>(v11928)
  t577 = extract<31:24>(v11928)
  t578 = extract<23:16>(v11928)
  t579 = extract<15:8>(v11928)
  t580 = extract<31:0>((v11798 + (v11846 * 0x2)))
  t581 = (v10881 + zext<?>(v11855))
  t582 = (v11944 - v11941)
  t583 = (v11953 + 0xb3)
  t584 = extract<63:56>(v12101)
  t585 = extract<55:48>(v12101)
  t586 = extract<47:40>(v12101)
  t587 = extract<39:32>(v12101)
  t588 = extract<31:24>(v12101)
  t589 = extract<23:16>(v12101)
  t590 = extract<15:8>(v12101)
  t591 = extract<63:56>(v12383)
  t592 = extract<55:48>(v12383)
  t593 = extract<47:40>(v12383)
  t594 = extract<39:32>(v12383)
  t595 = extract<31:24>(v12383)
  t596 = extract<23:16>(v12383)
  t597 = extract<15:8>(v12383)
  t598 = extract<63:56>(v12445)
  t599 = extract<55:48>(v12445)
  t600 = extract<47:40>(v12445)
  t601 = extract<39:32>(v12445)
  t602 = extract<31:24>(v12445)
  t603 = extract<23:16>(v12445)
  t604 = extract<15:8>(v12445)
  t605 = extract<63:56>(v12532)
  t606 = extract<55:48>(v12532)
  t607 = extract<47:40>(v12532)
  t608 = extract<39:32>(v12532)
  t609 = extract<31:24>(v12532)
  t610 = extract<23:16>(v12532)
  t611 = extract<15:8>(v12532)
  t612 = extract<63:56>(v12635)
  t613 = extract<55:48>(v12635)
  t614 = extract<47:40>(v12635)
  t615 = extract<39:32>(v12635)
  t616 = extract<31:24>(v12635)
  t617 = extract<23:16>(v12635)
  t618 = extract<15:8>(v12635)
  t619 = extract<63:56>(v12821)
  t620 = extract<55:48>(v12821)
  t621 = extract<47:40>(v12821)
  t622 = extract<39:32>(v12821)
  t623 = extract<31:24>(v12821)
  t624 = extract<23:16>(v12821)
  t625 = extract<15:8>(v12821)
  t626 = extract<63:56>(v12829)
  t627 = extract<55:48>(v12829)
  t628 = extract<47:40>(v12829)
  t629 = extract<39:32>(v12829)
  t630 = extract<31:24>(v12829)
  t631 = extract<23:16>(v12829)
  t632 = extract<15:8>(v12829)
  t633 = extract<63:56>(v12861)
  t634 = extract<55:48>(v12861)
  t635 = extract<47:40>(v12861)
  t636 = extract<39:32>(v12861)
  t637 = extract<31:24>(v12861)
  t638 = extract<23:16>(v12861)
  t639 = extract<15:8>(v12861)
  t640 = extract<63:56>(v12859)
  t641 = extract<55:48>(v12859)
  t642 = extract<47:40>(v12859)
  t643 = extract<39:32>(v12859)
  t644 = extract<31:24>(v12859)
  t645 = extract<23:16>(v12859)
  t646 = extract<15:8>(v12859)
  t647 = extract<7:0>(v13007)
  t648 = (0x2 * extract<7:0>(v13007))
  t649 = (0x3 * extract<7:0>(v13007))
  t650 = (0x4 * extract<7:0>(v13007))
  t651 = (0x5 * extract<7:0>(v13007))
  t652 = (0x6 * extract<7:0>(v13007))
  t653 = (0x7 * extract<7:0>(v13007))
  t654 = (0x8 * extract<7:0>(v13007))
  t655 = (0x9 * extract<7:0>(v13007))
  t656 = (0xa * extract<7:0>(v13007))
  t657 = (0xb * extract<7:0>(v13007))
  t658 = (0xc * extract<7:0>(v13007))
  t659 = (0xd * extract<7:0>(v13007))
  t660 = (0xe * extract<7:0>(v13007))
  t661 = (0xf * extract<7:0>(v13007))
  t662 = (0x10 * extract<7:0>(v13007))
  t663 = (0x11 * extract<7:0>(v13007))
  t664 = (0x12 * extract<7:0>(v13007))
  t665 = (0x13 * extract<7:0>(v13007))
  t666 = (0x14 * extract<7:0>(v13007))
  t667 = (0x15 * extract<7:0>(v13007))
  t668 = (0x16 * extract<7:0>(v13007))
  t669 = (0x17 * extract<7:0>(v13007))
  t670 = (0x18 * extract<7:0>(v13007))
  t671 = (0x19 * extract<7:0>(v13007))
  t672 = (0x1a * extract<7:0>(v13007))
  t673 = (0x1b * extract<7:0>(v13007))
  t674 = (0x1c * extract<7:0>(v13007))
  t675 = (0x1d * extract<7:0>(v13007))
  t676 = (0x1e * extract<7:0>(v13007))
  t677 = (0x1f * extract<7:0>(v13007))
  t678 = (0x20 * extract<7:0>(v13007))
  t679 = (0x21 * extract<7:0>(v13007))
  t680 = (0x22 * extract<7:0>(v13007))
  t681 = (0x23 * extract<7:0>(v13007))
  t682 = (0x24 * extract<7:0>(v13007))
  t683 = (0x25 * extract<7:0>(v13007))
  t684 = (0x26 * extract<7:0>(v13007))
  t685 = (0x27 * extract<7:0>(v13007))
  t686 = (0x28 * extract<7:0>(v13007))
  t687 = (0x29 * extract<7:0>(v13007))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141afc3b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d3ec9b: mov rbp, rsp
    rbp = v2770;

    // 0x141d3eca5: mov r13, r12
    r13 = v2673;

    // 0x141d3eca8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d3ecb3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d3ecbf: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141d3ecce: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141d3ecdd: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141d3ece8: mov rdx, rax
    rdx = v2848;

    // 0x141d3ed16: mov r9, rdx
    r9 = v2855;

    // 0x141d3ed59: sub rcx, rax
    rcx = v2973;

    // 0x141d3ed5c: add rax, rsi
    rax = v2866;

    // 0x141d3ed5f: imul rcx, rdx
    rcx = v2981;

    // 0x141d3ed63: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x141d3ed76: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x141d3ed81: mov rdx, qword ptr [r13 + 0xa8]
    rdx = v2315;

    // 0x141d3ed8c: mov rdx, qword ptr [r13 + 0xe8]
    rdx = v2051;

    // 0x141d3ed9a: mov rdx, qword ptr [r13 + 0xf8]
    rdx = v2053;

    // 0x141d3eda8: mov rdx, qword ptr [r13 + 0x100]
    rdx = v2055;

    // 0x141d3edb3: mov rdx, qword ptr [r13 + 0x120]
    rdx = v2057;

    // 0x141d3edc1: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141d3edcc: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141d3edda: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141d3edf6: mov rsi, rcx
    rsi = v3144;

    // 0x141d3edf9: mov r8, rcx
    r8 = v3144;

    // 0x141d3edfc: xor rsi, rax
    rsi = v3146;

    // 0x141d3ee03: mov rdx, rsi
    rdx = v3159;

    // 0x141d3ee15: mov rdi, rsi
    rdi = v3159;

    // 0x141d3ee1b: shr rdi, cl
    rdi = v3189;

    // 0x141d3ee34: mov rsi, r8
    rsi = v3150;

    // 0x141d3ee37: mov r10, r8
    r10 = v3150;

    // 0x141d3ee3a: xor rsi, rax
    rsi = v3220;

    // 0x141d3ee41: mov rdx, rsi
    rdx = v3233;

    // 0x141d3ee48: mov r8, rsi
    r8 = v3233;

    // 0x141d3ee4e: shr r8, cl
    r8 = v3246;

    // 0x141d3ee96: setne r15b
    r15 = t1;

    // 0x141d3eea4: mov r9, r10
    r9 = v3224;

    // 0x141d3eea7: mov rdi, r10
    rdi = v3224;

    // 0x141d3eeb1: xor r9, rsi
    r9 = v3344;

    // 0x141d3eeb8: mov rdx, r9
    rdx = v3368;

    // 0x141d3eebf: mov r10, r9
    r10 = v3368;

    // 0x141d3eecc: shr r10, cl
    r10 = v3381;

    // 0x141d3eeed: mov rsi, r8
    rsi = v3273;

    // 0x141d3ef0b: setne r15b
    r15 = t1;

    // 0x141d3ef19: xor rdi, r8
    rdi = v3480;

    // 0x141d3ef20: mov rdx, rdi
    rdx = v3489;

    // 0x141d3ef27: mov r10, rdi
    r10 = v3489;

    // 0x141d3ef2d: shr r10, cl
    r10 = v3502;

    // 0x141d3ef69: imul rcx, rdx
    rcx = v3580;

    // 0x141d3ef6d: mov r10, rdx
    r10 = v3576;

    // 0x141d3ef80: mov r11, qword ptr [rbp - 0x18]
    r11 = v2958;

    // 0x141d3ef84: imul rax, r11
    rax = v3598;

    // 0x141d3efbd: imul rdx, r10
    rdx = v3662;

    // 0x141d3efca: imul rcx, r11
    rcx = v3676;

    // 0x141d3f003: imul rdx, r10
    rdx = v3738;

    // 0x141d3f010: imul rcx, r11
    rcx = v3752;

    // 0x141d3f046: imul rdx, r10
    rdx = v3814;

    // 0x141d3f053: imul rcx, r11
    rcx = v3828;

    // 0x141d3f089: imul rdx, r10
    rdx = v3890;

    // 0x141d3f096: imul rcx, r11
    rcx = v3904;

    // 0x141d3f0cc: imul rdx, r10
    rdx = v3966;

    // 0x141d3f0d9: imul rcx, r11
    rcx = v3980;

    // 0x141d3f101: mov rdx, rsi
    rdx = v3578;

    // 0x141d3f104: mov rdi, rsi
    rdi = v3578;

    // 0x141d3f107: mov rbx, qword ptr [rbp - 8]
    rbx = v3040;

    // 0x141d3f10e: mov rcx, rdx
    rcx = v4038;

    // 0x141d3f111: mov r9, rdx
    r9 = v4038;

    // 0x141d3f124: mov rcx, rbx
    rcx = v4036;

    // 0x141d3f12a: mov r14, r8
    r14 = v3588;

    // 0x141d3f13d: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v3092;

    // 0x141d3f144: shr r15d, 0x1f
    r15 = t2;

    // 0x141d3f148: imul rdx, r15
    rdx = t3;

    // 0x141d3f14c: add rax, rdx
    rax = t4;

    // 0x141d3f15c: mov rdx, rdi
    rdx = v4034;

    // 0x141d3f15f: mov r8, qword ptr [rbp - 0x158]
    r8 = v2820;

    // 0x141d3f169: mov rcx, rdx
    rcx = v4133;

    // 0x141d3f18f: imul rdi, r15
    rdi = t5;

    // 0x141d3f193: add rcx, rdi
    rcx = t6;

    // 0x141d3f1c3: imul rdi, r15
    rdi = t7;

    // 0x141d3f1ce: add rdx, rdi
    rdx = t8;

    // 0x141d3f1de: mov r8, r9
    r8 = v4048;

    // 0x141d3f1e5: mov rdi, r9
    rdi = v4048;

    // 0x141d3f215: imul r9, r15
    r9 = t9;

    // 0x141d3f21c: add rdi, r9
    rdi = t10;

    // 0x141d3f21f: imul rsi, r10
    rsi = v4301;

    // 0x141d3f223: sub rdi, rsi
    rdi = t11;

    // 0x141d3f230: add r8, rdi
    r8 = t12;

    // 0x141d3f239: imul r8, r11
    r8 = v4370;

    // 0x141d3f23d: add r14, r8
    r14 = t13;

    // 0x141d3f254: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3105;

    // 0x141d3f258: sub rdi, rsi
    rdi = t14;

    // 0x141d3f265: add r8, rdi
    r8 = t15;

    // 0x141d3f275: imul r8, r11
    r8 = v4438;

    // 0x141d3f279: add rdi, r8
    rdi = t16;

    // 0x141d3f283: imul rax, r11
    rax = v4112;

    // 0x141d3f299: imul rcx, r11
    rcx = v4191;

    // 0x141d3f2a8: imul rdx, r11
    rdx = v4259;

    // 0x141d3f2ac: mov r14, r11
    r14 = v3614;

    // 0x141d3f2c6: imul rax, qword ptr [rbp - 0x100]
    rax = t17;

    // 0x141d3f2e5: add rax, rcx
    rax = t18;

    // 0x141d3f2f7: sub rcx, rax
    rcx = v4557;

    // 0x141d3f2fa: add rcx, qword ptr [rdx + rdi]
    rcx = v4588;

    // 0x141d3f31f: mov r11, qword ptr [rbp - 0x30]
    r11 = v4048;

    // 0x141d3f32e: imul rcx, r10
    rcx = v4636;

    // 0x141d3f345: imul rax, r14
    rax = v4680;

    // 0x141d3f375: imul rcx, r10
    rcx = v4757;

    // 0x141d3f385: imul rax, r14
    rax = v4771;

    // 0x141d3f393: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3782;

    // 0x141d3f399: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3706;

    // 0x141d3f3a5: mov r9, rdx
    r9 = v4818;

    // 0x141d3f406: mov r13, r9
    r13 = v4833;

    // 0x141d3f489: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3706;

    // 0x141d3f52b: mov rdi, rax
    rdi = v5499;

    // 0x141d3f538: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2846;

    // 0x141d3f54f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4048;

    // 0x141d3f556: imul rcx, qword ptr [rbp - 0x108]
    rcx = v5532;

    // 0x141d3f56c: imul rax, qword ptr [rbp - 0x18]
    rax = v5552;

    // 0x141d3f587: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3066;

    // 0x141d3f58e: shr rdx, 2
    rdx = t19;

    // 0x141d3f592: imul edx, eax
    rdx = t20;

    // 0x141d3f595: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3858;

    // 0x141d3f59f: lea eax, [rcx + rdx]
    rax = t20;

    // 0x141d3f5a2: mov r10, rcx
    r10 = v5630;

    // 0x141d3f5a5: mov r9d, eax
    r9 = t20;

    // 0x141d3f5a8: sub eax, r8d
    rax = t20;

    // 0x141d3f5ab: sub eax, r8d
    rax = t20;

    // 0x141d3f5bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5182;

    // 0x141d3f5c7: mov ebx, edx
    rbx = t20;

    // 0x141d3f5c9: mov r11, rdx
    r11 = v5626;

    // 0x141d3f5d0: and ebx, r15d
    rbx = t21;

    // 0x141d3f5d3: and r9d, r15d
    r9 = t22;

    // 0x141d3f5db: mov ecx, eax
    rcx = t20;

    // 0x141d3f5dd: and ecx, esi
    rcx = t23;

    // 0x141d3f5df: add ecx, ecx
    rcx = t24;

    // 0x141d3f5e1: neg ecx
    rcx = t25;

    // 0x141d3f5e3: lea r15d, [rax + rcx]
    r15 = t26;

    // 0x141d3f5e7: add r15d, 0x1f5
    r15 = t27;

    // 0x141d3f5ee: lea edi, [rax + rsi]
    rdi = t28;

    // 0x141d3f5f1: mov r14d, eax
    r14 = t20;

    // 0x141d3f5f9: and r14d, eax
    r14 = t29;

    // 0x141d3f5fc: and edi, eax
    rdi = t30;

    // 0x141d3f5fe: and r15d, eax
    r15 = t31;

    // 0x141d3f607: shr r11d, 0xb
    r11 = t32;

    // 0x141d3f60b: lea r12d, [rcx + r11]
    r12 = t32;

    // 0x141d3f60f: and r11d, eax
    r11 = t33;

    // 0x141d3f622: add r12d, edx
    r12 = t32;

    // 0x141d3f625: mov ebx, r12d
    rbx = t32;

    // 0x141d3f628: and ebx, eax
    rbx = t34;

    // 0x141d3f62d: sub r12d, r13d
    r12 = t32;

    // 0x141d3f635: setb r10b
    r10 = t35;

    // 0x141d3f642: sub r12d, ebx
    r12 = t32;

    // 0x141d3f645: mov esi, r12d
    rsi = t32;

    // 0x141d3f648: and esi, eax
    rsi = t36;

    // 0x141d3f64a: lea r9d, [r12 + r10]
    r9 = t37;

    // 0x141d3f655: add r12d, r12d
    r12 = t38;

    // 0x141d3f658: and r12d, 0x46e
    r12 = t39;

    // 0x141d3f666: seta r14b
    r14 = t40;

    // 0x141d3f66f: add eax, r9d
    rax = t41;

    // 0x141d3f672: mov r9d, eax
    r9 = t41;

    // 0x141d3f675: sub eax, r14d
    rax = t42;

    // 0x141d3f678: sub eax, r12d
    rax = t43;

    // 0x141d3f67b: mov edi, eax
    rdi = t43;

    // 0x141d3f67d: shl eax, 0xb
    rax = t44;

    // 0x141d3f680: or eax, r15d
    rax = t45;

    // 0x141d3f687: mov rax, qword ptr [rbp - 0x78]
    rax = v3858;

    // 0x141d3f692: mov rax, qword ptr [rbp - 0x80]
    rax = v5626;

    // 0x141d3f696: shr eax, 0x16
    rax = t46;

    // 0x141d3f699: add eax, r15d
    rax = t46;

    // 0x141d3f6a0: sub eax, r8d
    rax = t46;

    // 0x141d3f6a9: and r9d, r8d
    r9 = t47;

    // 0x141d3f6ac: and edi, r8d
    rdi = t48;

    // 0x141d3f6af: mov r15d, edi
    r15 = t48;

    // 0x141d3f6b5: mov edi, dword ptr [rbp - 0x38]
    rdi = t34;

    // 0x141d3f6d5: add r11d, eax
    r11 = t46;

    // 0x141d3f6e4: sete cl
    rcx = t49;

    // 0x141d3f6e7: and ecx, r10d
    rcx = t50;

    // 0x141d3f6f4: setb al
    rax = t51;

    // 0x141d3f6f7: or eax, ecx
    rax = t52;

    // 0x141d3f717: sub r11d, edx
    r11 = t46;

    // 0x141d3f71a: shr esi, 0xa
    rsi = t53;

    // 0x141d3f71d: lea ecx, [rsi + r11*2]
    rcx = t54;

    // 0x141d3f721: and ecx, 0xb7
    rcx = t55;

    // 0x141d3f72d: seta dl
    rdx = t56;

    // 0x141d3f73a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4398;

    // 0x141d3f741: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4460;

    // 0x141d3f74c: or r12d, r14d
    r12 = t57;

    // 0x141d3f74f: neg r12d
    r12 = t58;

    // 0x141d3f75b: sete sil
    rsi = t59;

    // 0x141d3f75f: and esi, r14d
    rsi = t60;

    // 0x141d3f762: or esi, edx
    rsi = t61;

    // 0x141d3f764: add esi, ecx
    rsi = t62;

    // 0x141d3f766: add r11d, eax
    r11 = t63;

    // 0x141d3f769: sub r11d, esi
    r11 = t64;

    // 0x141d3f78a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4048;

    // 0x141d3f791: imul rcx, qword ptr [rbp - 0x108]
    rcx = v6454;

    // 0x141d3f7a7: imul rax, qword ptr [rbp - 0x18]
    rax = v6474;

    // 0x141d3f7b6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3934;

    // 0x141d3f7bc: mov rax, qword ptr [rbp - 0x88]
    rax = v3630;

    // 0x141d3f7c9: mov rdx, rcx
    rdx = v6521;

    // 0x141d3f7cc: mov rdi, rax
    rdi = v6525;

    // 0x141d3f7d8: shl r11d, 0x16
    r11 = t65;

    // 0x141d3f7e3: mov rax, qword ptr [rbp - 0x68]
    rax = v6035;

    // 0x141d3f7ec: and eax, ebx
    rax = t66;

    // 0x141d3f7f5: mov rbx, rdi
    rbx = v6538;

    // 0x141d3f88b: mov r12, qword ptr [rbp - 0x20]
    r12 = v4708;

    // 0x141d3f8ce: mov rax, qword ptr [rbp - 0x88]
    rax = v3630;

    // 0x141d3f8dc: mov rax, qword ptr [rbp - 0x70]
    rax = v3934;

    // 0x141d3f975: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2846;

    // 0x141d3f98c: mov r15, qword ptr [rbp - 0x30]
    r15 = v4048;

    // 0x141d3f998: imul rcx, qword ptr [rbp - 0x108]
    rcx = v7226;

    // 0x141d3f9a3: mov r12, qword ptr [rbp - 8]
    r12 = v3040;

    // 0x141d3f9ad: mov r14, qword ptr [rbp - 0x18]
    r14 = v2958;

    // 0x141d3f9b1: imul rax, r14
    rax = v7240;

    // 0x141d3f9c6: mov rax, qword ptr [rbp - 0x20]
    rax = v6903;

    // 0x141d3f9d5: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4010;

    // 0x141d3fa19: mov r10, rdi
    r10 = v7331;

    // 0x141d3fa33: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5685;

    // 0x141d3fa37: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5663;

    // 0x141d3faa0: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4799;

    // 0x141d3fab4: mov rax, qword ptr [rbp - 0x68]
    rax = v6582;

    // 0x141d3fab8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6559;

    // 0x141d3fabf: lea eax, [rcx + rax - 0x69400000]
    rax = t67;

    // 0x141d3fad5: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5580;

    // 0x141d3faf0: mov rdi, r12
    rdi = v7248;

    // 0x141d3faf3: mov rax, r12
    rax = v7248;

    // 0x141d3fb0a: mov r12, r13
    r12 = v7205;

    // 0x141d3fb3a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3542;

    // 0x141d3fb4b: mov r10, qword ptr [rbp - 0x50]
    r10 = v3329;

    // 0x141d3fb56: mov rsi, r15
    rsi = v7224;

    // 0x141d3fb59: mov rdx, r15
    rdx = v7224;

    // 0x141d3fb70: add rax, rcx
    rax = v7818;

    // 0x141d3fb90: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t68;

    // 0x141d3fb9b: add rcx, rdx
    rcx = t69;

    // 0x141d3fb9e: mov r11, qword ptr [rbp - 0x90]
    r11 = v2855;

    // 0x141d3fba9: sub rcx, rax
    rcx = v7877;

    // 0x141d3fbb6: add rdx, rcx
    rdx = t70;

    // 0x141d3fbb9: mov rcx, r9
    rcx = v7759;

    // 0x141d3fbbf: add rcx, rax
    rcx = v7911;

    // 0x141d3fbc2: imul rdx, r14
    rdx = v7901;

    // 0x141d3fbc6: add rcx, rdx
    rcx = t71;

    // 0x141d3fbea: mov r8, qword ptr [rbp - 0x158]
    r8 = v2820;

    // 0x141d3fc18: sub rcx, rdx
    rcx = v8009;

    // 0x141d3fc2b: add rax, rdx
    rax = v8035;

    // 0x141d3fc3b: imul rdi, r14
    rdi = v8027;

    // 0x141d3fc53: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3630;

    // 0x141d3fc5a: mov r8, rsi
    r8 = v8086;

    // 0x141d3fc5d: xor r8, rdi
    r8 = v8084;

    // 0x141d3fc64: mov rdx, r8
    rdx = v8097;

    // 0x141d3fc6b: mov rax, r8
    rax = v8097;

    // 0x141d3fc78: shr rax, cl
    rax = v8110;

    // 0x141d3fc91: mov r8, rsi
    r8 = v8086;

    // 0x141d3fc94: xor r8, rdi
    r8 = v8143;

    // 0x141d3fc9b: mov rdx, r8
    rdx = v8154;

    // 0x141d3fca2: mov r9, r8
    r9 = v8154;

    // 0x141d3fca8: shr r9, cl
    r9 = v8167;

    // 0x141d3fcb3: mov rbx, r9
    rbx = v8187;

    // 0x141d3fcc0: mov r10, rsi
    r10 = v8086;

    // 0x141d3fcc3: xor r10, r9
    r10 = v8196;

    // 0x141d3fcca: mov rdx, r10
    rdx = v8207;

    // 0x141d3fcd1: mov r8, r10
    r8 = v8207;

    // 0x141d3fcd7: shr r8, cl
    r8 = v8220;

    // 0x141d3fcf7: mov r9, rsi
    r9 = v8086;

    // 0x141d3fcfa: xor r9, rdi
    r9 = v8262;

    // 0x141d3fd01: mov rdx, r9
    rdx = v8273;

    // 0x141d3fd08: mov r10, r9
    r10 = v8273;

    // 0x141d3fd0e: shr r10, cl
    r10 = v8286;

    // 0x141d3fd44: mov r9, r11
    r9 = v7885;

    // 0x141d3fd77: add rdi, r14
    rdi = v8378;

    // 0x141d3fd93: mov r8, rsi
    r8 = v8086;

    // 0x141d3fd96: xor r8, rdi
    r8 = v8423;

    // 0x141d3fd9d: mov rdx, r8
    rdx = v8434;

    // 0x141d3fda4: mov r11, r8
    r11 = v8434;

    // 0x141d3fdaa: shr r11, cl
    r11 = v8447;

    // 0x141d3fdaf: shr r11, cl
    r11 = v8451;

    // 0x141d3fdb9: xor r11, rax
    r11 = v8139;

    // 0x141d3fdce: mov rsi, rcx
    rsi = v8502;

    // 0x141d3fddb: mov rax, qword ptr [rbp - 0x148]
    rax = v3224;

    // 0x141d3fde2: xor rax, rdi
    rax = v8506;

    // 0x141d3fde9: mov rdx, rax
    rdx = v8517;

    // 0x141d3fdf0: mov r8, rax
    r8 = v8517;

    // 0x141d3fdf6: shr r8, cl
    r8 = v8530;

    // 0x141d3fe07: mov rax, r8
    rax = v8568;

    // 0x141d3fe14: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3014;

    // 0x141d3fe1b: mov rbx, r13
    rbx = v8579;

    // 0x141d3fe25: mov rdx, rbx
    rdx = v8590;

    // 0x141d3fe37: mov r11, rbx
    r11 = v8590;

    // 0x141d3fe67: mov r8, r13
    r8 = v8579;

    // 0x141d3fe71: mov rdx, r8
    rdx = v8684;

    // 0x141d3fe78: mov r15, r8
    r15 = v8684;

    // 0x141d3fea6: mov r8, r13
    r8 = v8579;

    // 0x141d3feb0: mov rdx, r8
    rdx = v8755;

    // 0x141d3feb7: mov r15, r8
    r15 = v8755;

    // 0x141d3fedb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8388;

    // 0x141d3fee8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7786;

    // 0x141d3fef6: sub r14, rdi
    r14 = v8356;

    // 0x141d3ff06: add rdi, r14
    rdi = v8862;

    // 0x141d3ff0d: mov rax, qword ptr [rbp - 0x18]
    rax = v2958;

    // 0x141d3ff16: sub r14, rdi
    r14 = v8852;

    // 0x141d3ff23: add r8, r14
    r8 = v8901;

    // 0x141d3ff30: imul r8, rdx
    r8 = v8903;

    // 0x141d3ff37: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7313;

    // 0x141d3ff3b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7291;

    // 0x141d3ff54: mov r12, r13
    r12 = v8579;

    // 0x141d3ff5e: mov rdx, r12
    rdx = v8954;

    // 0x141d3ff65: mov r13, r12
    r13 = v8954;

    // 0x141d3ff7c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6502;

    // 0x141d3ffa5: mov r13, rdx
    r13 = v9040;

    // 0x141d3ffb2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3014;

    // 0x141d3ffc0: mov rdx, rcx
    rdx = v9055;

    // 0x141d3ffc7: mov r15, rcx
    r15 = v9055;

    // 0x141d3ffca: mov r12, rcx
    r12 = v9055;

    // 0x141d3fff4: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4101;

    // 0x141d3fffb: and dl, byte ptr [rbp - 0x18]
    rdx = t72;

    // 0x141d4000f: sub r14, rax
    r14 = v9136;

    // 0x141d4001f: add r9, qword ptr [rbp - 0x180]
    r9 = v2794;

    // 0x141d40026: add r9, qword ptr [rbp - 0x10]
    r9 = v9185;

    // 0x141d4002a: add r9, rdi
    r9 = v9193;

    // 0x141d40030: add r9, rax
    r9 = v9209;

    // 0x141d40040: movzx r10d, dl
    r10 = t73;

    // 0x141d40044: imul rcx, r10
    rcx = t74;

    // 0x141d40048: add rax, rcx
    rax = t75;

    // 0x141d4004f: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2807;

    // 0x141d40056: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3079;

    // 0x141d4005a: sub rdi, rsi
    rdi = t76;

    // 0x141d4005d: mov rax, qword ptr [rbp - 0x90]
    rax = v2855;

    // 0x141d40064: or rax, qword ptr [rbp - 0x50]
    rax = v8834;

    // 0x141d40068: mov r15, qword ptr [rbp - 0x30]
    r15 = v8550;

    // 0x141d4006c: or rax, r15
    rax = v9283;

    // 0x141d4006f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2846;

    // 0x141d4007f: mov r14, qword ptr [rbp - 0x140]
    r14 = v4502;

    // 0x141d40086: mov rdx, r14
    rdx = v9311;

    // 0x141d4008c: mov rcx, rax
    rcx = v9285;

    // 0x141d40093: sub rdx, rsi
    rdx = t77;

    // 0x141d40096: add rsi, rcx
    rsi = v9264;

    // 0x141d40099: sub rdx, rcx
    rdx = v9328;

    // 0x141d4009c: sub rdi, rcx
    rdi = v9266;

    // 0x141d4009f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8911;

    // 0x141d400a6: imul rdx, r12
    rdx = v9344;

    // 0x141d400aa: add rsi, rdx
    rsi = t78;

    // 0x141d400ad: mov rcx, rdi
    rcx = v9352;

    // 0x141d400b0: sub rcx, rdx
    rcx = t79;

    // 0x141d400b3: or r13, r10
    r13 = v9237;

    // 0x141d400b6: imul rcx, r13
    rcx = t80;

    // 0x141d400ba: add rcx, rsi
    rcx = t81;

    // 0x141d400d1: mov rbx, r8
    rbx = v9292;

    // 0x141d400d4: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3001;

    // 0x141d400d8: sub rdi, rcx
    rdi = t82;

    // 0x141d400e5: add rdi, rdx
    rdi = t83;

    // 0x141d400e8: mov rsi, rax
    rsi = v9285;

    // 0x141d400ef: mov r8, qword ptr [rbp - 0x40]
    r8 = v3105;

    // 0x141d400f3: sub r8, rsi
    r8 = v9451;

    // 0x141d400f6: sub r8, rcx
    r8 = t84;

    // 0x141d400f9: add r8, rdx
    r8 = t85;

    // 0x141d400fc: imul r8, r12
    r8 = v9469;

    // 0x141d40100: sub rdi, r8
    rdi = t86;

    // 0x141d40103: sub rdi, rsi
    rdi = v9481;

    // 0x141d40106: add rsi, rcx
    rsi = v9416;

    // 0x141d40109: add rsi, r8
    rsi = t87;

    // 0x141d40116: add rcx, rsi
    rcx = t88;

    // 0x141d40119: imul rdi, r13
    rdi = t89;

    // 0x141d40124: add rcx, rdi
    rcx = t90;

    // 0x141d40138: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3027;

    // 0x141d4013f: imul rdx, rcx
    rdx = t91;

    // 0x141d4014a: imul rdx, r10
    rdx = t92;

    // 0x141d4014e: add rdx, rcx
    rdx = t93;

    // 0x141d4015f: mov rcx, qword ptr [rbp - 8]
    rcx = v3040;

    // 0x141d40167: imul rdx, r10
    rdx = t94;

    // 0x141d4016b: add rdx, rcx
    rdx = t95;

    // 0x141d40175: mov rcx, r14
    rcx = v9311;

    // 0x141d40178: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3118;

    // 0x141d4017f: or rcx, r11
    rcx = v9632;

    // 0x141d40182: lea rdx, [r14 + r11]
    rdx = v9632;

    // 0x141d40186: mov rdi, rdx
    rdi = v9641;

    // 0x141d40199: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3053;

    // 0x141d401a0: sub r10, rcx
    r10 = t96;

    // 0x141d401ad: add r10, rsi
    r10 = t97;

    // 0x141d401be: mov r9, r11
    r9 = v9632;

    // 0x141d401c1: and r9, r8
    r9 = t98;

    // 0x141d401c4: and rdi, r8
    rdi = t99;

    // 0x141d401c7: shr r11, 0x29
    r11 = t100;

    // 0x141d401d2: or ebx, r11d
    rbx = t101;

    // 0x141d401d8: adc r14d, r11d
    r14 = t102;

    // 0x141d401e1: sbb r14d, ebx
    r14 = t103;

    // 0x141d401e4: shl r14, 0x29
    r14 = t104;

    // 0x141d401e8: add r14, rsi
    r14 = t105;

    // 0x141d401eb: add rcx, rax
    rcx = v9655;

    // 0x141d401f1: add r14, rdx
    r14 = t106;

    // 0x141d401f4: sub r10, rax
    r10 = v9674;

    // 0x141d401f7: mov rax, r14
    rax = v9800;

    // 0x141d401fa: imul rax, r12
    rax = v9816;

    // 0x141d401fe: sub r10, rax
    r10 = t107;

    // 0x141d40201: add rax, rcx
    rax = t108;

    // 0x141d4020e: add rcx, rax
    rcx = t109;

    // 0x141d40211: imul r10, r13
    r10 = t110;

    // 0x141d40215: add rcx, r10
    rcx = t111;

    // 0x141d4022d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2833;

    // 0x141d40238: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3416;

    // 0x141d4023f: or rsi, r15
    rsi = v9881;

    // 0x141d40250: mov rdx, rsi
    rdx = v9890;

    // 0x141d40257: add rdx, rcx
    rdx = v9877;

    // 0x141d4026c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3782;

    // 0x141d40272: mov r12, qword ptr [rbp - 0x88]
    r12 = v3630;

    // 0x141d4027f: mov rbx, rsi
    rbx = v9942;

    // 0x141d40294: mov r8, qword ptr [rbp - 0x78]
    r8 = v3858;

    // 0x141d4029c: mov r14, qword ptr [rbp - 0x150]
    r14 = v4010;

    // 0x141d402a6: mov r15, qword ptr [rbp - 0x70]
    r15 = v3934;

    // 0x141d402ad: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3706;

    // 0x141d402c4: mov r11, r15
    r11 = v10005;

    // 0x141d402ea: mov rbx, r8
    rbx = v9991;

    // 0x141d40316: mov rdx, r14
    rdx = v9995;

    // 0x141d4031d: mov r8, qword ptr [rbp - 0x80]
    r8 = v5626;

    // 0x141d40321: lea r10d, [rax + r8]
    r10 = t20;

    // 0x141d40325: sub r10d, esi
    r10 = t20;

    // 0x141d40338: mov edi, r10d
    rdi = t20;

    // 0x141d4033b: sub r10d, eax
    r10 = t20;

    // 0x141d40343: mov ecx, r10d
    rcx = t20;

    // 0x141d40346: and ecx, eax
    rcx = t112;

    // 0x141d40348: mov esi, r10d
    rsi = t20;

    // 0x141d4034b: add r10d, eax
    r10 = t113;

    // 0x141d4034e: add ecx, ecx
    rcx = t114;

    // 0x141d40350: mov eax, r10d
    rax = t113;

    // 0x141d40353: sub r10d, ecx
    r10 = t115;

    // 0x141d40356: mov r14, r10
    r14 = v10355;

    // 0x141d4037b: mov r9, rbx
    r9 = v10144;

    // 0x141d4038a: mov r13d, r8d
    r13 = t20;

    // 0x141d4038d: and r13d, ecx
    r13 = t116;

    // 0x141d4039e: mov r8, qword ptr [rbp - 8]
    r8 = v10027;

    // 0x141d403b0: mov r10, qword ptr [rbp - 0x28]
    r10 = v10124;

    // 0x141d403c1: mov r10, qword ptr [rbp - 0x10]
    r10 = v10185;

    // 0x141d403d2: mov r10, qword ptr [rbp - 0x18]
    r10 = v10236;

    // 0x141d403dd: and edi, ecx
    rdi = t117;

    // 0x141d403f2: and esi, ecx
    rsi = t118;

    // 0x141d403fa: and eax, ecx
    rax = t119;

    // 0x141d40402: and r14d, ecx
    r14 = t120;

    // 0x141d40421: add rcx, qword ptr [rbp - 0xf8]
    rcx = v9921;

    // 0x141d40434: mov r15, qword ptr [rbp - 0x48]
    r15 = v3782;

    // 0x141d40452: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3706;

    // 0x141d4045c: mov r9, rdx
    r9 = v10738;

    // 0x141d40471: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9942;

    // 0x141d40481: mov rsi, rdi
    rsi = v10800;

    // 0x141d4049d: mov rsi, rdx
    rsi = v10778;

    // 0x141d404ac: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5626;

    // 0x141d404b0: shr ecx, 0x18
    rcx = t121;

    // 0x141d404c5: mov r8, qword ptr [rbp - 8]
    r8 = v10454;

    // 0x141d404ed: mov r9, qword ptr [rbp - 0x28]
    r9 = v10483;

    // 0x141d404fa: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7678;

    // 0x141d40501: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7739;

    // 0x141d4052b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3934;

    // 0x141d40538: mov r13, qword ptr [rbp - 0x10]
    r13 = v10515;

    // 0x141d4055d: mov r8, r9
    r8 = v10969;

    // 0x141d40583: mov r11, qword ptr [rbp - 0x78]
    r11 = v3858;

    // 0x141d405e6: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3706;

    // 0x141d40608: mov r15, qword ptr [rbp - 0x120]
    r15 = v7272;

    // 0x141d4061a: mov r13, qword ptr [rbp - 0x88]
    r13 = v10758;

    // 0x141d40636: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10547;

    // 0x141d40670: mov r15, qword ptr [rbp - 0x150]
    r15 = v4010;

    // 0x141d4067e: add ecx, edx
    rcx = t121;

    // 0x141d40680: sub ecx, eax
    rcx = t121;

    // 0x141d40689: add ecx, r15d
    rcx = t121;

    // 0x141d4068f: add ecx, eax
    rcx = t121;

    // 0x141d40694: sub ecx, ebx
    rcx = t121;

    // 0x141d40696: sub ecx, r14d
    rcx = t121;

    // 0x141d40699: add ecx, r9d
    rcx = t121;

    // 0x141d4069c: sub ecx, r11d
    rcx = t121;

    // 0x141d4069f: sub ecx, r10d
    rcx = t121;

    // 0x141d406a6: add ecx, r14d
    rcx = t121;

    // 0x141d406a9: sub ecx, edi
    rcx = t121;

    // 0x141d406ad: sub ecx, r8d
    rcx = t121;

    // 0x141d406b0: mov edi, dword ptr [rbp - 0x194]
    rdi = t117;

    // 0x141d406bc: adc ecx, 0
    rcx = t121;

    // 0x141d406de: sub ecx, r12d
    rcx = t121;

    // 0x141d406e4: mov rax, qword ptr [rbp - 0x40]
    rax = v10592;

    // 0x141d406f0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5626;

    // 0x141d406f4: shr edx, 0x17
    rdx = t122;

    // 0x141d406fb: mov r10d, dword ptr [rbp - 0x19c]
    r10 = t119;

    // 0x141d40702: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v10641;

    // 0x141d4070c: seta dl
    rdx = t123;

    // 0x141d4070f: mov ebx, dword ptr [rbp - 0x1a0]
    rbx = t118;

    // 0x141d40717: sbb ecx, esi
    rcx = t121;

    // 0x141d40723: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7931;

    // 0x141d4072a: mov r9, qword ptr [rbp - 0x118]
    r9 = v8065;

    // 0x141d40735: sub ecx, eax
    rcx = t121;

    // 0x141d40737: mov eax, ecx
    rax = t121;

    // 0x141d40739: and eax, 0xb3
    rax = t124;

    // 0x141d40741: mov r15, qword ptr [rbp - 0x1e8]
    r15 = v2792;

    // 0x141d40748: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9243;

    // 0x141d4074f: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9395;

    // 0x141d4075a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9538;

    // 0x141d40765: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9580;

    // 0x141d4076d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9611;

    // 0x141d4077b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9852;

    // 0x141d40789: lea eax, [rdx + rax*2]
    rax = t125;

    // 0x141d4078c: adc ecx, 0
    rcx = t126;

    // 0x141d4078f: sub ecx, eax
    rcx = t127;

    // 0x141d40791: add ecx, 0xb3
    rcx = t128;

    // 0x141d40797: shl rcx, 0x18
    rcx = t129;

    // 0x141d4079b: mov rdx, r8
    rdx = v11788;

    // 0x141d4079e: or rdx, rcx
    rdx = t130;

    // 0x141d407ab: and rax, rdx
    rax = t131;

    // 0x141d407b8: mov r11, qword ptr [rbp - 0x168]
    r11 = v2833;

    // 0x141d407c2: or rax, rcx
    rax = v11989;

    // 0x141d407cf: imul rcx, rax
    rcx = t132;

    // 0x141d407d3: add rcx, qword ptr [rbp - 0x1e0]
    rcx = v12016;

    // 0x141d407e8: add r11, qword ptr [rbp - 0xf8]
    r11 = v9921;

    // 0x141d407ef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8834;

    // 0x141d407f7: mov rbx, qword ptr [rbp - 0x140]
    rbx = v9902;

    // 0x141d407fe: add rbx, rcx
    rbx = v12044;

    // 0x141d40801: sub r11, rcx
    r11 = v12034;

    // 0x141d40804: mov rax, qword ptr [rbp - 0x170]
    rax = v4573;

    // 0x141d4080b: add rax, qword ptr [rbp - 0x1f0]
    rax = v4536;

    // 0x141d40812: mov r12, qword ptr [rbp - 0x100]
    r12 = v3131;

    // 0x141d40819: sub r12, rax
    r12 = t133;

    // 0x141d4081c: mov rdi, rax
    rdi = v12068;

    // 0x141d40830: add r12, rax
    r12 = t134;

    // 0x141d40833: mov r9, r12
    r9 = v12101;

    // 0x141d40867: mov r8, qword ptr [rbp - 0x30]
    r8 = v8550;

    // 0x141d40881: add r12, rdx
    r12 = v12162;

    // 0x141d4088c: mov rcx, rdi
    rcx = v12086;

    // 0x141d40892: sub rcx, r8
    rcx = v12182;

    // 0x141d408a2: mov rcx, rsi
    rcx = v12042;

    // 0x141d408a9: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4596;

    // 0x141d408b0: sub rsi, r8
    rsi = v12214;

    // 0x141d408b3: sub rsi, r9
    rsi = v12216;

    // 0x141d408b6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8911;

    // 0x141d408bd: imul rsi, r10
    rsi = v12224;

    // 0x141d408c8: sub rdx, r12
    rdx = v12158;

    // 0x141d408d5: add rsi, rdx
    rsi = v12257;

    // 0x141d408dc: sub rdx, rsi
    rdx = v12249;

    // 0x141d408e9: add rdi, rdx
    rdi = v12279;

    // 0x141d408ec: imul rdi, r10
    rdi = v12281;

    // 0x141d408f0: or r10, qword ptr [rbp - 0xb8]
    r10 = t135;

    // 0x141d408f7: or r10, qword ptr [rbp - 0xc0]
    r10 = v12293;

    // 0x141d40902: add r11, rbx
    r11 = v12050;

    // 0x141d4090c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2846;

    // 0x141d4091b: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v3066;

    // 0x141d40922: mov r11, r13
    r11 = v12341;

    // 0x141d40925: shr r11, cl
    r11 = t136;

    // 0x141d40932: imul rcx, r11
    rcx = t137;

    // 0x141d40940: imul rbx, r11
    rbx = t138;

    // 0x141d40944: add rbx, r13
    rbx = t139;

    // 0x141d40947: or r10, qword ptr [rbp - 0x108]
    r10 = t140;

    // 0x141d4094e: imul r10, rbx
    r10 = t141;

    // 0x141d40952: add r10, rcx
    r10 = t142;

    // 0x141d40963: mov r10, qword ptr [rbp - 0x200]
    r10 = v2928;

    // 0x141d4096a: or r10, rcx
    r10 = v12404;

    // 0x141d4096d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3092;

    // 0x141d40974: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v4485;

    // 0x141d4097b: sub rcx, r11
    rcx = v12420;

    // 0x141d4097e: mov rbx, qword ptr [rbp - 0x138]
    rbx = v9384;

    // 0x141d40985: or r10, rbx
    r10 = v12432;

    // 0x141d40988: imul r10, rcx
    r10 = t143;

    // 0x141d4098c: add r10, r11
    r10 = v12441;

    // 0x141d40996: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12101;

    // 0x141d4099d: sub rcx, r8
    rcx = v12464;

    // 0x141d409a0: sub rcx, r9
    rcx = v12466;

    // 0x141d409a3: mov r14, qword ptr [rbp - 0x178]
    r14 = v12234;

    // 0x141d409aa: sub rcx, r14
    rcx = t144;

    // 0x141d409ad: imul rcx, rbx
    rcx = t145;

    // 0x141d409b1: mov r10, rcx
    r10 = v12492;

    // 0x141d409b4: add r8, qword ptr [rbp - 0x170]
    r8 = v12068;

    // 0x141d409bb: add r8, r9
    r8 = v12498;

    // 0x141d409ce: add rcx, r10
    rcx = v12496;

    // 0x141d409f3: mov r9, qword ptr [rbp - 0x180]
    r9 = v2794;

    // 0x141d409fd: sub r9, rax
    r9 = v12563;

    // 0x141d40a08: sub r9, rcx
    r9 = v12573;

    // 0x141d40a18: add rcx, rax
    rcx = v12154;

    // 0x141d40a25: add rax, rcx
    rax = v12619;

    // 0x141d40a28: mov r9, qword ptr [rbp - 0xb8]
    r9 = v9237;

    // 0x141d40a2f: imul r10, r9
    r10 = t146;

    // 0x141d40a33: add rax, r10
    rax = t147;

    // 0x141d40a6e: sub rdx, rax
    rdx = v12671;

    // 0x141d40a7e: imul rcx, r9
    rcx = t148;

    // 0x141d40a82: add r8, qword ptr [rbp - 0x158]
    r8 = v2820;

    // 0x141d40a89: add r8, r12
    r8 = v12715;

    // 0x141d40a8c: add r8, rsi
    r8 = v12723;

    // 0x141d40a92: add r8, rax
    r8 = v12739;

    // 0x141d40a95: add r8, rcx
    r8 = t149;

    // 0x141d40a98: add r8, qword ptr [rbp - 0x68]
    r8 = t150;

    // 0x141d40aa6: add rax, r8
    rax = t151;

    // 0x141d40aa9: mov r12, r15
    r12 = v11861;

    // 0x141d40ab3: pop rbp
    rbp = v2057;

    // 0x140454458: mov rsp, r12
    rsp = v12781;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11876;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11889;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11902;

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
    r9 = v11928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12311;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12383;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12445;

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
    rdx = v12532;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12815;

    // 0x14014ff7b: mov rax, rcx
    rax = v12809;

    // 0x14014ff88: mov r10, rsi
    r10 = v12943;

    // 0x14014ff8b: imul r10, r8
    r10 = t152;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12951;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t153;

    // 0x14014ff96: mov rcx, r10
    rcx = v12951;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t154;

    // 0x14014ff9d: shr rbx, cl
    rbx = t155;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12865;

    // 0x14014ffa3: xor rbx, r10
    rbx = t156;

    // 0x14014ffa6: imul rbx, r8
    rbx = t157;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t158;

    // 0x14014ffad: shl rax, 0x30
    rax = t159;

    // 0x14014ffb1: or rax, r9
    rax = t160;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t161;

    // 0x14014ffc9: neg rcx
    rcx = t162;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t163;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t164;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t165;

    // 0x14014fff8: imul rdx, rbx
    rdx = t166;

    // 0x140150003: sub r9, rdx
    r9 = t167;

    // 0x140150006: mov rdx, rax
    rdx = v13007;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t168;
    *(uint8_t*)0x7fff001fee4e = t169;
    *(uint8_t*)0x7fff001fee4d = t170;
    *(uint8_t*)0x7fff001fee4c = t171;
    *(uint8_t*)0x7fff001fee4b = t172;
    *(uint8_t*)0x7fff001fee4a = t173;
    *(uint8_t*)0x7fff001fee49 = t174;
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
    *(uint8_t*)0x7fff001fee77 = t175;
    *(uint8_t*)0x7fff001fee76 = t176;
    *(uint8_t*)0x7fff001fee75 = t177;
    *(uint8_t*)0x7fff001fee74 = t178;
    *(uint8_t*)0x7fff001fee73 = t179;
    *(uint8_t*)0x7fff001fee72 = t180;
    *(uint8_t*)0x7fff001fee71 = t181;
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
    *(uint8_t*)0x7fff001fee97 = t182;
    *(uint8_t*)0x7fff001fee96 = t183;
    *(uint8_t*)0x7fff001fee95 = t184;
    *(uint8_t*)0x7fff001fee94 = t185;
    *(uint8_t*)0x7fff001fee93 = t186;
    *(uint8_t*)0x7fff001fee92 = t187;
    *(uint8_t*)0x7fff001fee91 = t188;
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
    *(uint8_t*)0x7fff001feecf = t189;
    *(uint8_t*)0x7fff001feece = t190;
    *(uint8_t*)0x7fff001feecd = t191;
    *(uint8_t*)0x7fff001feecc = t192;
    *(uint8_t*)0x7fff001feecb = t193;
    *(uint8_t*)0x7fff001feeca = t194;
    *(uint8_t*)0x7fff001feec9 = t195;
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
    *(uint8_t*)0x7fff001fee27 = t196;
    *(uint8_t*)0x7fff001fee26 = t197;
    *(uint8_t*)0x7fff001fee25 = t198;
    *(uint8_t*)0x7fff001fee24 = t199;
    *(uint8_t*)0x7fff001fee23 = t200;
    *(uint8_t*)0x7fff001fee22 = t201;
    *(uint8_t*)0x7fff001fee21 = t202;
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
    *(uint8_t*)0x7fff001fef2f = t203;
    *(uint8_t*)0x7fff001fef2e = t204;
    *(uint8_t*)0x7fff001fef2d = t205;
    *(uint8_t*)0x7fff001fef2c = t206;
    *(uint8_t*)0x7fff001fef2b = t207;
    *(uint8_t*)0x7fff001fef2a = t208;
    *(uint8_t*)0x7fff001fef29 = t209;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t210;
    *(uint8_t*)0x7fff001fef3e = t211;
    *(uint8_t*)0x7fff001fef3d = t212;
    *(uint8_t*)0x7fff001fef3c = t213;
    *(uint8_t*)0x7fff001fef3b = t214;
    *(uint8_t*)0x7fff001fef3a = t215;
    *(uint8_t*)0x7fff001fef39 = t216;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t217;
    *(uint8_t*)0x7fff001fef46 = t218;
    *(uint8_t*)0x7fff001fef45 = t219;
    *(uint8_t*)0x7fff001fef44 = t220;
    *(uint8_t*)0x7fff001fef43 = t221;
    *(uint8_t*)0x7fff001fef42 = t222;
    *(uint8_t*)0x7fff001fef41 = t223;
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
    *(uint8_t*)0x7fff001fef67 = t224;
    *(uint8_t*)0x7fff001fef66 = t225;
    *(uint8_t*)0x7fff001fef65 = t226;
    *(uint8_t*)0x7fff001fef64 = t227;
    *(uint8_t*)0x7fff001fef63 = t228;
    *(uint8_t*)0x7fff001fef62 = t229;
    *(uint8_t*)0x7fff001fef61 = t230;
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
    *(uint8_t*)0x7fff001fef97 = t231;
    *(uint8_t*)0x7fff001fef96 = t232;
    *(uint8_t*)0x7fff001fef95 = t233;
    *(uint8_t*)0x7fff001fef94 = t234;
    *(uint8_t*)0x7fff001fef93 = t235;
    *(uint8_t*)0x7fff001fef92 = t236;
    *(uint8_t*)0x7fff001fef91 = t237;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t238;
    *(uint8_t*)0x7fff001fef9e = t239;
    *(uint8_t*)0x7fff001fef9d = t240;
    *(uint8_t*)0x7fff001fef9c = t241;
    *(uint8_t*)0x7fff001fef9b = t242;
    *(uint8_t*)0x7fff001fef9a = t243;
    *(uint8_t*)0x7fff001fef99 = t244;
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
    *(uint8_t*)0x7fff001fefb7 = t245;
    *(uint8_t*)0x7fff001fefb6 = t246;
    *(uint8_t*)0x7fff001fefb5 = t247;
    *(uint8_t*)0x7fff001fefb4 = t248;
    *(uint8_t*)0x7fff001fefb3 = t249;
    *(uint8_t*)0x7fff001fefb2 = t250;
    *(uint8_t*)0x7fff001fefb1 = t251;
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

    // 0x14044c462: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141afc3c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141afc3d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d3ec9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d3ecac: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x4e;
    *(uint8_t*)0x7fff001fecb6 = 0x65;
    *(uint8_t*)0x7fff001fecb5 = 0x8;
    *(uint8_t*)0x7fff001fecb4 = 0x2d;
    *(uint8_t*)0x7fff001fecb3 = 0x33;
    *(uint8_t*)0x7fff001fecb2 = 0x22;
    *(uint8_t*)0x7fff001fecb1 = 0x1f;
    *(uint64_t*)0x7fff001fecb0 = v2794;

    // 0x141d3ecb8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t252;
    *(uint8_t*)0x7fff001fecd6 = t253;
    *(uint8_t*)0x7fff001fecd5 = t254;
    *(uint8_t*)0x7fff001fecd4 = t255;
    *(uint8_t*)0x7fff001fecd3 = t256;
    *(uint8_t*)0x7fff001fecd2 = t257;
    *(uint8_t*)0x7fff001fecd1 = t258;
    *(uint64_t*)0x7fff001fecd0 = v2807;

    // 0x141d3ecc7: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v2820;

    // 0x141d3ecd6: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2833;

    // 0x141d3ed19: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2855;

    // 0x141d3ed2c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd012ed2bd38e8bd;

    // 0x141d3ed32: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v2928;

    // 0x141d3ed45: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd012ed2bd38e8be;

    // 0x141d3ed4b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x141d3ed67: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t259;
    *(uint8_t*)0x7fff001fedd6 = t260;
    *(uint8_t*)0x7fff001fedd5 = t261;
    *(uint8_t*)0x7fff001fedd4 = t262;
    *(uint8_t*)0x7fff001fedd3 = t263;
    *(uint8_t*)0x7fff001fedd2 = t264;
    *(uint8_t*)0x7fff001fedd1 = t265;
    *(uint64_t*)0x7fff001fedd0 = v3001;

    // 0x141d3ed6f: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x141d3ed7a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t266;
    *(uint8_t*)0x7fff001fed5e = t267;
    *(uint8_t*)0x7fff001fed5d = t268;
    *(uint8_t*)0x7fff001fed5c = t269;
    *(uint8_t*)0x7fff001fed5b = t270;
    *(uint8_t*)0x7fff001fed5a = t271;
    *(uint8_t*)0x7fff001fed59 = t272;
    *(uint64_t*)0x7fff001fed58 = v3027;

    // 0x141d3ed88: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3040;

    // 0x141d3ed93: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t273;
    *(uint8_t*)0x7fff001fed4e = t274;
    *(uint8_t*)0x7fff001fed4d = t275;
    *(uint8_t*)0x7fff001fed4c = t276;
    *(uint8_t*)0x7fff001fed4b = t277;
    *(uint8_t*)0x7fff001fed4a = t278;
    *(uint8_t*)0x7fff001fed49 = t279;
    *(uint64_t*)0x7fff001fed48 = v3053;

    // 0x141d3eda1: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t280;
    *(uint8_t*)0x7fff001fec86 = t281;
    *(uint8_t*)0x7fff001fec85 = t282;
    *(uint8_t*)0x7fff001fec84 = t283;
    *(uint8_t*)0x7fff001fec83 = t284;
    *(uint8_t*)0x7fff001fec82 = t285;
    *(uint8_t*)0x7fff001fec81 = t286;
    *(uint64_t*)0x7fff001fec80 = v3066;

    // 0x141d3edaf: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v3079;

    // 0x141d3edba: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t294;
    *(uint8_t*)0x7fff001fec8e = t295;
    *(uint8_t*)0x7fff001fec8d = t296;
    *(uint8_t*)0x7fff001fec8c = t297;
    *(uint8_t*)0x7fff001fec8b = t298;
    *(uint8_t*)0x7fff001fec8a = t299;
    *(uint8_t*)0x7fff001fec89 = t300;
    *(uint64_t*)0x7fff001fec88 = v3092;

    // 0x141d3edc8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t301;
    *(uint8_t*)0x7fff001fedf6 = t302;
    *(uint8_t*)0x7fff001fedf5 = t303;
    *(uint8_t*)0x7fff001fedf4 = t304;
    *(uint8_t*)0x7fff001fedf3 = t305;
    *(uint8_t*)0x7fff001fedf2 = t306;
    *(uint8_t*)0x7fff001fedf1 = t307;
    *(uint64_t*)0x7fff001fedf0 = v3105;

    // 0x141d3edd3: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t308;
    *(uint8_t*)0x7fff001fed56 = t309;
    *(uint8_t*)0x7fff001fed55 = t310;
    *(uint8_t*)0x7fff001fed54 = t311;
    *(uint8_t*)0x7fff001fed53 = t312;
    *(uint8_t*)0x7fff001fed52 = t313;
    *(uint8_t*)0x7fff001fed51 = t314;
    *(uint64_t*)0x7fff001fed50 = v3118;

    // 0x141d3ede1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t315;
    *(uint8_t*)0x7fff001fed36 = t316;
    *(uint8_t*)0x7fff001fed35 = t317;
    *(uint8_t*)0x7fff001fed34 = t318;
    *(uint8_t*)0x7fff001fed33 = t319;
    *(uint8_t*)0x7fff001fed32 = t320;
    *(uint8_t*)0x7fff001fed31 = t321;
    *(uint64_t*)0x7fff001fed30 = v3131;

    // 0x141d3ee8c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9b050aa3861aac4a;

    // 0x141d3ee92: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3329;

    // 0x141d3eeaa: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v3224;

    // 0x141d3eede: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3416;

    // 0x141d3eef0: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v3273;

    // 0x141d3ef04: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3460;

    // 0x141d3ef4c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3542;

    // 0x141d3ef98: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3630;

    // 0x141d3efde: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3706;

    // 0x141d3f024: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3782;

    // 0x141d3f067: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3858;

    // 0x141d3f0aa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3934;

    // 0x141d3f0ed: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4010;

    // 0x141d3f144: shr r15d, 0x1f
    *(bytes<0>*)<sym> = t322;

    // 0x141d3f1c7: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t323;
    *(uint8_t*)0x7fff001fed7e = t324;
    *(uint8_t*)0x7fff001fed7d = t325;
    *(uint8_t*)0x7fff001fed7c = t326;
    *(uint8_t*)0x7fff001fed7b = t327;
    *(uint8_t*)0x7fff001fed7a = t328;
    *(uint8_t*)0x7fff001fed79 = t329;
    *(uint64_t*)0x7fff001fed78 = v4101;

    // 0x141d3f1e1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4048;

    // 0x141d3f240: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t330;
    *(uint8_t*)0x7fff001fed8e = t331;
    *(uint8_t*)0x7fff001fed8d = t332;
    *(uint8_t*)0x7fff001fed8c = t333;
    *(uint8_t*)0x7fff001fed8b = t334;
    *(uint8_t*)0x7fff001fed8a = t335;
    *(uint8_t*)0x7fff001fed89 = t336;
    *(uint64_t*)0x7fff001fed88 = v4398;

    // 0x141d3f27c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v4460;

    // 0x141d3f292: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4485;

    // 0x141d3f2a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4502;

    // 0x141d3f2d1: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x40;
    *(uint8_t*)0x7fff001fec46 = 0x2d;
    *(uint8_t*)0x7fff001fec45 = 0xf8;
    *(uint8_t*)0x7fff001fec44 = 0x4;
    *(uint8_t*)0x7fff001fec43 = 0x15;
    *(uint8_t*)0x7fff001fec42 = 0xc4;
    *(uint8_t*)0x7fff001fec41 = 0x45;
    *(uint64_t*)0x7fff001fec40 = v4536;

    // 0x141d3f2f0: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v4573;

    // 0x141d3f2fe: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4596;

    // 0x141d3f327: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3586;

    // 0x141d3f338: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4653;

    // 0x141d3f34c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4708;

    // 0x141d3f35d: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0xad;
    *(uint8_t*)0x7fff001fed6d = 0x81;
    *(uint8_t*)0x7fff001fed6c = 0xa9;
    *(uint8_t*)0x7fff001fed6b = 0xf5;
    *(uint8_t*)0x7fff001fed6a = 0x21;
    *(uint8_t*)0x7fff001fed69 = 0xa9;
    *(uint64_t*)0x7fff001fed68 = v2846;

    // 0x141d3f38c: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4799;

    // 0x141d3f3bd: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0xa959b12c;

    // 0x141d3f3eb: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2792;

    // 0x141d3f422: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f42b: cmp r12w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f446: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141d3f449: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x106;

    // 0x141d3f460: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f47e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5182;

    // 0x141d3f4b0: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f4bc: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f4d3: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f4e1: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f502: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f511: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f521: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x6b7;

    // 0x141d3f574: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5580;

    // 0x141d3f592: imul edx, eax
    *(bytes<0>*)<sym> = t344;

    // 0x141d3f5b1: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v5663;

    // 0x141d3f5c3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5685;

    // 0x141d3f5cc: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t345;
    *(uint8_t*)0x7fff001fedb6 = t346;
    *(uint8_t*)0x7fff001fedb5 = t347;
    *(uint8_t*)0x7fff001fedb4 = t348;
    *(uint8_t*)0x7fff001fedb3 = t349;
    *(uint8_t*)0x7fff001fedb2 = t350;
    *(uint8_t*)0x7fff001fedb1 = t351;
    *(uint64_t*)0x7fff001fedb0 = v5626;

    // 0x141d3f5d0: and ebx, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x141d3f5d3: and r9d, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x141d3f5dd: and ecx, esi
    *(bytes<0>*)<sym> = t353;

    // 0x141d3f5df: add ecx, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x141d3f5e1: neg ecx
    *(bytes<0>*)<sym> = t355;

    // 0x141d3f5e3: lea r15d, [rax + rcx]
    *(bytes<0>*)<sym> = t356;

    // 0x141d3f5e7: add r15d, 0x1f5
    *(bytes<0>*)<sym> = t357;

    // 0x141d3f5ee: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t358;

    // 0x141d3f5f9: and r14d, eax
    *(bytes<0>*)<sym> = t352;

    // 0x141d3f5fc: and edi, eax
    *(bytes<0>*)<sym> = t359;

    // 0x141d3f5fe: and r15d, eax
    *(bytes<0>*)<sym> = t360;

    // 0x141d3f607: shr r11d, 0xb
    *(bytes<0>*)<sym> = t361;

    // 0x141d3f60f: and r11d, eax
    *(bytes<0>*)<sym> = t362;

    // 0x141d3f61b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f628: and ebx, eax
    *(bytes<0>*)<sym> = t362;

    // 0x141d3f62a: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t363;
    *(uint8_t*)0x7fff001fedfa = t364;
    *(uint8_t*)0x7fff001fedf9 = t365;
    *(uint32_t*)0x7fff001fedf8 = v5870;

    // 0x141d3f633: cmp edi, esi
    *(bytes<0>*)<sym> = t366;

    // 0x141d3f63b: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f648: and esi, eax
    *(bytes<0>*)<sym> = t362;

    // 0x141d3f64a: lea r9d, [r12 + r10]
    *(bytes<0>*)<sym> = t367;

    // 0x141d3f64e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t368;
    *(uint8_t*)0x7fff001fed9e = t369;
    *(uint8_t*)0x7fff001fed9d = t370;
    *(uint8_t*)0x7fff001fed9c = t371;
    *(uint8_t*)0x7fff001fed9b = t372;
    *(uint8_t*)0x7fff001fed9a = t373;
    *(uint8_t*)0x7fff001fed99 = t374;
    *(uint64_t*)0x7fff001fed98 = v5946;

    // 0x141d3f655: add r12d, r12d
    *(bytes<0>*)<sym> = t375;

    // 0x141d3f658: and r12d, 0x46e
    *(bytes<0>*)<sym> = t376;

    // 0x141d3f662: cmp r15w, di
    *(bytes<0>*)<sym> = t377;

    // 0x141d3f66f: add eax, r9d
    *(bytes<0>*)<sym> = t378;

    // 0x141d3f675: sub eax, r14d
    *(bytes<0>*)<sym> = t379;

    // 0x141d3f678: sub eax, r12d
    *(bytes<0>*)<sym> = t380;

    // 0x141d3f67d: shl eax, 0xb
    *(bytes<0>*)<sym> = t381;

    // 0x141d3f680: or eax, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x141d3f683: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t383;
    *(uint8_t*)0x7fff001fedce = t384;
    *(uint8_t*)0x7fff001fedcd = t385;
    *(uint8_t*)0x7fff001fedcc = t386;
    *(uint8_t*)0x7fff001fedcb = t387;
    *(uint8_t*)0x7fff001fedca = t388;
    *(uint8_t*)0x7fff001fedc9 = t389;
    *(uint64_t*)0x7fff001fedc8 = v6035;

    // 0x141d3f696: shr eax, 0x16
    *(bytes<0>*)<sym> = t390;

    // 0x141d3f6a9: and r9d, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x141d3f6ac: and edi, r8d
    *(bytes<0>*)<sym> = t392;

    // 0x141d3f6b8: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f6c5: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f6da: test dword ptr [rbp - 0x98], 0x7ff
    *(bytes<0>*)<sym> = t393;

    // 0x141d3f6e7: and ecx, r10d
    *(bytes<0>*)<sym> = t394;

    // 0x141d3f6f1: cmp r9d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x141d3f6f7: or eax, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x141d3f6fb: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f709: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f71a: shr esi, 0xa
    *(bytes<0>*)<sym> = t397;

    // 0x141d3f71d: lea ecx, [rsi + r11*2]
    *(bytes<0>*)<sym> = t398;

    // 0x141d3f721: and ecx, 0xb7
    *(bytes<0>*)<sym> = t399;

    // 0x141d3f729: cmp r15w, r9w
    *(bytes<0>*)<sym> = t400;

    // 0x141d3f748: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff067 = t401;
    *(uint8_t*)0x7fff001ff066 = t402;
    *(uint8_t*)0x7fff001ff065 = t403;
    *(uint8_t*)0x7fff001ff064 = t404;
    *(uint8_t*)0x7fff001ff063 = t405;
    *(uint8_t*)0x7fff001ff062 = t406;
    *(uint8_t*)0x7fff001ff061 = t407;
    *(uint64_t*)0x7fff001ff060 = v6344;

    // 0x141d3f74c: or r12d, r14d
    *(bytes<0>*)<sym> = t408;

    // 0x141d3f74f: neg r12d
    *(bytes<0>*)<sym> = t409;

    // 0x141d3f754: test r12d, 0x7ff
    *(bytes<0>*)<sym> = t410;

    // 0x141d3f75f: and esi, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x141d3f762: or esi, edx
    *(bytes<0>*)<sym> = t412;

    // 0x141d3f764: add esi, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x141d3f766: add r11d, eax
    *(bytes<0>*)<sym> = t414;

    // 0x141d3f769: sub r11d, esi
    *(bytes<0>*)<sym> = t415;

    // 0x141d3f7af: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v6502;

    // 0x141d3f7d8: shl r11d, 0x16
    *(bytes<0>*)<sym> = t416;

    // 0x141d3f7dc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v6559;

    // 0x141d3f7ec: and eax, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x141d3f7ee: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t425;
    *(uint8_t*)0x7fff001fedce = t426;
    *(uint8_t*)0x7fff001fedcd = t427;
    *(uint8_t*)0x7fff001fedcc = t428;
    *(uint8_t*)0x7fff001fedcb = t429;
    *(uint8_t*)0x7fff001fedca = t430;
    *(uint8_t*)0x7fff001fedc9 = t431;
    *(uint64_t*)0x7fff001fedc8 = v6582;

    // 0x141d3f844: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f84f: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f857: mov dword ptr [rbp - 0x38], r9d
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141d3f86f: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x141d3f876: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x645;

    // 0x141d3f8ad: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f8ca: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6903;

    // 0x141d3f8f9: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f905: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f91f: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f92e: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f955: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3f95e: cmp r10w, di
    *(bytes<0>*)<sym> = 0x62;

    // 0x141d3f9b8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x16;
    *(uint8_t*)0x7fff001fed16 = 0xa6;
    *(uint8_t*)0x7fff001fed15 = 0x4c;
    *(uint8_t*)0x7fff001fed14 = 0x29;
    *(uint8_t*)0x7fff001fed13 = 0xf0;
    *(uint8_t*)0x7fff001fed12 = 0x49;
    *(uint8_t*)0x7fff001fed11 = 0xb1;
    *(uint64_t*)0x7fff001fed10 = v7272;

    // 0x141d3f9c2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7291;

    // 0x141d3f9d1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7313;

    // 0x141d3fa27: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3fa2f: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x6b0;

    // 0x141d3fa7f: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3fa8e: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3fab1: cmp ax, cx
    *(bytes<0>*)<sym> = 0x16b;

    // 0x141d3fabf: lea eax, [rcx + rax - 0x69400000]
    *(bytes<0>*)<sym> = t432;

    // 0x141d3fadc: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fec73 = t433;
    *(uint8_t*)0x7fff001fec72 = t434;
    *(uint8_t*)0x7fff001fec71 = t435;
    *(uint8_t*)0x7fff001fec70 = t436;
    *(uint32_t*)0x7fff001fec70 = v7646;

    // 0x141d3fae9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7678;

    // 0x141d3fb24: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7739;

    // 0x141d3fb52: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7786;

    // 0x141d3fbc9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t437;
    *(uint8_t*)0x7fff001fed0e = t438;
    *(uint8_t*)0x7fff001fed0d = t439;
    *(uint8_t*)0x7fff001fed0c = t440;
    *(uint8_t*)0x7fff001fed0b = t441;
    *(uint8_t*)0x7fff001fed0a = t442;
    *(uint8_t*)0x7fff001fed09 = t443;
    *(uint64_t*)0x7fff001fed08 = v7931;

    // 0x141d3fc42: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v8065;

    // 0x141d3fd66: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x2e;
    *(uint8_t*)0x7fff001fed06 = 0x42;
    *(uint8_t*)0x7fff001fed05 = 0x53;
    *(uint8_t*)0x7fff001fed04 = 0x32;
    *(uint8_t*)0x7fff001fed03 = 0xeb;
    *(uint8_t*)0x7fff001fed02 = 0x1e;
    *(uint8_t*)0x7fff001fed01 = 0x83;
    *(uint64_t*)0x7fff001fed00 = v8360;

    // 0x141d3fd7d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8388;

    // 0x141d3fdc8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x35827c22a7e6458c;

    // 0x141d3fe00: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8550;

    // 0x141d3fe4f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xbd;
    *(uint8_t*)0x7fff001fecee = 0xdb;
    *(uint8_t*)0x7fff001feced = 0x8e;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xe;
    *(uint8_t*)0x7fff001fecea = 0x98;
    *(uint8_t*)0x7fff001fece9 = 0xf1;
    *(uint64_t*)0x7fff001fece8 = v8644;

    // 0x141d3fee4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8817;

    // 0x141d3fef2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8834;

    // 0x141d3ff29: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8911;

    // 0x141d3ff9f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf8ec89de7f86abfd;

    // 0x141d40008: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9092;

    // 0x141d40040: movzx r10d, dl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x141d4004b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v9243;

    // 0x141d400bd: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t453;
    *(uint8_t*)0x7fff001fecd6 = t454;
    *(uint8_t*)0x7fff001fecd5 = t455;
    *(uint8_t*)0x7fff001fecd4 = t456;
    *(uint8_t*)0x7fff001fecd3 = t457;
    *(uint8_t*)0x7fff001fecd2 = t458;
    *(uint8_t*)0x7fff001fecd1 = t459;
    *(uint64_t*)0x7fff001fecd0 = v9395;

    // 0x141d4011d: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t460;
    *(uint8_t*)0x7fff001fecfe = t461;
    *(uint8_t*)0x7fff001fecfd = t462;
    *(uint8_t*)0x7fff001fecfc = t463;
    *(uint8_t*)0x7fff001fecfb = t464;
    *(uint8_t*)0x7fff001fecfa = t465;
    *(uint8_t*)0x7fff001fecf9 = t466;
    *(uint64_t*)0x7fff001fecf8 = v9384;

    // 0x141d40127: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t467;
    *(uint8_t*)0x7fff001fed96 = t468;
    *(uint8_t*)0x7fff001fed95 = t469;
    *(uint8_t*)0x7fff001fed94 = t470;
    *(uint8_t*)0x7fff001fed93 = t471;
    *(uint8_t*)0x7fff001fed92 = t472;
    *(uint8_t*)0x7fff001fed91 = t473;
    *(uint64_t*)0x7fff001fed90 = v9538;

    // 0x141d40143: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t464;
    *(uint8_t*)0x7fff001fed7a = t465;
    *(uint8_t*)0x7fff001fed79 = t466;
    *(uint64_t*)0x7fff001fed78 = v9237;

    // 0x141d40151: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t478;
    *(uint8_t*)0x7fff001fedfe = t479;
    *(uint8_t*)0x7fff001fedfd = t480;
    *(uint8_t*)0x7fff001fedfc = t481;
    *(uint8_t*)0x7fff001fedfb = t482;
    *(uint8_t*)0x7fff001fedfa = t483;
    *(uint8_t*)0x7fff001fedf9 = t484;
    *(uint64_t*)0x7fff001fedf8 = v9580;

    // 0x141d4016e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t485;
    *(uint8_t*)0x7fff001fed26 = t486;
    *(uint8_t*)0x7fff001fed25 = t487;
    *(uint8_t*)0x7fff001fed24 = t488;
    *(uint8_t*)0x7fff001fed23 = t489;
    *(uint8_t*)0x7fff001fed22 = t490;
    *(uint8_t*)0x7fff001fed21 = t491;
    *(uint64_t*)0x7fff001fed20 = v9611;

    // 0x141d401d2: or ebx, r11d
    *(bytes<0>*)<sym> = t492;

    // 0x141d401d5: cmp rdi, r9
    *(bytes<0>*)<sym> = t493;

    // 0x141d401d8: adc r14d, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x141d401de: cmp rdi, rdx
    *(bytes<0>*)<sym> = v9697;

    // 0x141d401e1: sbb r14d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x141d40218: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t496;
    *(uint8_t*)0x7fff001fed9e = t497;
    *(uint8_t*)0x7fff001fed9d = t498;
    *(uint8_t*)0x7fff001fed9c = t499;
    *(uint8_t*)0x7fff001fed9b = t500;
    *(uint8_t*)0x7fff001fed9a = t501;
    *(uint8_t*)0x7fff001fed99 = t502;
    *(uint64_t*)0x7fff001fed98 = v9852;

    // 0x141d4025a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9902;

    // 0x141d40265: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9921;

    // 0x141d40282: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9942;

    // 0x141d4028a: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141d402bd: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v10027;

    // 0x141d402e3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10124;

    // 0x141d402fd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10185;

    // 0x141d40312: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10236;

    // 0x141d40346: and ecx, eax
    *(bytes<0>*)<sym> = t503;

    // 0x141d4034b: add r10d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x141d4034e: add ecx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x141d40353: sub r10d, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x141d40364: mov dword ptr [rbp - 0x188], r9d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141d40371: mov dword ptr [rbp - 0x190], r10d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x141d4038d: and r13d, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x141d40390: mov dword ptr [rbp - 0x198], r13d
    *(uint8_t*)0x7fff001fec9b = t508;
    *(uint8_t*)0x7fff001fec9a = t509;
    *(uint8_t*)0x7fff001fec99 = t510;
    *(uint8_t*)0x7fff001fec98 = t511;
    *(uint32_t*)0x7fff001fec98 = v10428;

    // 0x141d403a5: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10454;

    // 0x141d403b7: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10483;

    // 0x141d403bb: and dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141d403c8: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10515;

    // 0x141d403cc: and dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x141d403d9: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10547;

    // 0x141d403dd: and edi, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x141d403df: mov dword ptr [rbp - 0x194], edi
    *(uint8_t*)0x7fff001fec9f = t512;
    *(uint8_t*)0x7fff001fec9e = t513;
    *(uint8_t*)0x7fff001fec9d = t514;
    *(uint8_t*)0x7fff001fec9c = t515;
    *(uint32_t*)0x7fff001fec9c = v10565;

    // 0x141d403e5: and dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141d403ee: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10592;

    // 0x141d403f2: and esi, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x141d403f4: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = t516;
    *(uint8_t*)0x7fff001fec92 = t517;
    *(uint8_t*)0x7fff001fec91 = t518;
    *(uint8_t*)0x7fff001fec90 = t519;
    *(uint32_t*)0x7fff001fec90 = v10610;

    // 0x141d403fa: and eax, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x141d403fc: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = t521;
    *(uint8_t*)0x7fff001fec96 = t522;
    *(uint8_t*)0x7fff001fec95 = t523;
    *(uint8_t*)0x7fff001fec94 = t524;
    *(uint32_t*)0x7fff001fec94 = v10625;

    // 0x141d40402: and r14d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141d40405: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = t526;
    *(uint8_t*)0x7fff001fec5e = t527;
    *(uint8_t*)0x7fff001fec5d = t528;
    *(uint8_t*)0x7fff001fec5c = t529;
    *(uint8_t*)0x7fff001fec5b = t530;
    *(uint8_t*)0x7fff001fec5a = t531;
    *(uint8_t*)0x7fff001fec59 = t532;
    *(uint64_t*)0x7fff001fec58 = v10641;

    // 0x141d40428: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10672;

    // 0x141d4044c: mov dword ptr [rbp - 0x18c], edx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x141d4045f: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10738;

    // 0x141d4046a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10758;

    // 0x141d4047a: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40484: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10800;

    // 0x141d404a0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10778;

    // 0x141d404a6: mov dword ptr [rbp - 0x184], edi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x141d404b0: shr ecx, 0x18
    *(bytes<0>*)<sym> = t533;

    // 0x141d404b8: cmp dword ptr [rbp - 0x188], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404c9: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404d3: mov dword ptr [rbp - 0x48], r9d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141d404e0: cmp dword ptr [rbp - 0x58], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404e7: mov dword ptr [rbp - 0x60], r9d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141d404f1: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d404f7: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141d40513: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x1d;
    *(uint8_t*)0x7fff001fed82 = 0xb;
    *(uint8_t*)0x7fff001fed81 = 0x5e;
    *(uint32_t*)0x7fff001fed80 = 0x1d0b5eb0;

    // 0x141d40543: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4054a: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141d40550: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d4057b: mov dword ptr [rbp - 8], r10d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141d4059a: cmp dword ptr [rbp - 0x190], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d405a4: mov dword ptr [rbp - 0x78], r8d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141d405ab: cmp dword ptr [rbp - 0x18], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d405b3: mov dword ptr [rbp - 0x28], r8d
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141d405f7: cmp dword ptr [rbp - 0x40], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40615: mov dword ptr [r13 + r15], eax
    *(uint8_t*)0x7fff001fec73 = 0x1d;
    *(uint8_t*)0x7fff001fec72 = 0xb;
    *(uint8_t*)0x7fff001fec71 = 0x5e;
    *(uint8_t*)0x7fff001fec70 = 0xb0;
    *(uint32_t*)0x7fff001fec70 = 0x1d0b5eb0;

    // 0x141d406b6: cmp edi, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d406f4: shr edx, 0x17
    *(bytes<0>*)<sym> = t534;

    // 0x141d40709: cmp r8d, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x141d40715: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d40731: mov qword ptr [rsi + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11822;

    // 0x141d40739: and eax, 0xb3
    *(bytes<0>*)<sym> = t536;

    // 0x141d4073e: cmp r10d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x141d4074c: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t538;
    *(uint8_t*)0x7fff001fee46 = t539;
    *(uint8_t*)0x7fff001fee45 = t540;
    *(uint8_t*)0x7fff001fee44 = t541;
    *(uint8_t*)0x7fff001fee43 = t542;
    *(uint8_t*)0x7fff001fee42 = t543;
    *(uint8_t*)0x7fff001fee41 = t544;
    *(uint64_t*)0x7fff001fee40 = v11863;

    // 0x141d40756: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v11876;

    // 0x141d40761: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t552;
    *(uint8_t*)0x7fff001fee76 = t553;
    *(uint8_t*)0x7fff001fee75 = t554;
    *(uint8_t*)0x7fff001fee74 = t555;
    *(uint8_t*)0x7fff001fee73 = t556;
    *(uint8_t*)0x7fff001fee72 = t557;
    *(uint8_t*)0x7fff001fee71 = t558;
    *(uint64_t*)0x7fff001fee70 = v11889;

    // 0x141d40769: mov qword ptr [r15 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v11902;

    // 0x141d40774: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t566;
    *(uint8_t*)0x7fff001feeee = t567;
    *(uint8_t*)0x7fff001feeed = t568;
    *(uint8_t*)0x7fff001feeec = t569;
    *(uint8_t*)0x7fff001feeeb = t570;
    *(uint8_t*)0x7fff001feeea = t571;
    *(uint8_t*)0x7fff001feee9 = t572;
    *(uint64_t*)0x7fff001feee8 = v11915;

    // 0x141d40782: mov qword ptr [r15 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t573;
    *(uint8_t*)0x7fff001fef2e = t574;
    *(uint8_t*)0x7fff001fef2d = t575;
    *(uint8_t*)0x7fff001fef2c = t576;
    *(uint8_t*)0x7fff001fef2b = t577;
    *(uint8_t*)0x7fff001fef2a = t578;
    *(uint8_t*)0x7fff001fef29 = t579;
    *(uint64_t*)0x7fff001fef28 = v11928;

    // 0x141d40789: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t580;

    // 0x141d4078c: adc ecx, 0
    *(bytes<0>*)<sym> = t581;

    // 0x141d4078f: sub ecx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x141d40791: add ecx, 0xb3
    *(bytes<0>*)<sym> = t583;

    // 0x141d4081f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x40;
    *(uint8_t*)0x7fff001fecc6 = 0x2d;
    *(uint8_t*)0x7fff001fecc5 = 0xf8;
    *(uint8_t*)0x7fff001fecc4 = 0x4;
    *(uint8_t*)0x7fff001fecc3 = 0x15;
    *(uint8_t*)0x7fff001fecc2 = 0xc4;
    *(uint8_t*)0x7fff001fecc1 = 0x45;
    *(uint64_t*)0x7fff001fecc0 = v12068;

    // 0x141d40836: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t584;
    *(uint8_t*)0x7fff001fed36 = t585;
    *(uint8_t*)0x7fff001fed35 = t586;
    *(uint8_t*)0x7fff001fed34 = t587;
    *(uint8_t*)0x7fff001fed33 = t588;
    *(uint8_t*)0x7fff001fed32 = t589;
    *(uint8_t*)0x7fff001fed31 = t590;
    *(uint64_t*)0x7fff001fed30 = v12101;

    // 0x141d408c1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xd0;
    *(uint8_t*)0x7fff001fecbe = 0x68;
    *(uint8_t*)0x7fff001fecbd = 0x66;
    *(uint8_t*)0x7fff001fecbc = 0x2b;
    *(uint8_t*)0x7fff001fecbb = 0x90;
    *(uint8_t*)0x7fff001fecba = 0x8d;
    *(uint8_t*)0x7fff001fecb9 = 0x58;
    *(uint64_t*)0x7fff001fecb8 = v12234;

    // 0x141d40905: mov qword ptr [r15 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12311;

    // 0x141d40955: mov qword ptr [r15 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t591;
    *(uint8_t*)0x7fff001fef3e = t592;
    *(uint8_t*)0x7fff001fef3d = t593;
    *(uint8_t*)0x7fff001fef3c = t594;
    *(uint8_t*)0x7fff001fef3b = t595;
    *(uint8_t*)0x7fff001fef3a = t596;
    *(uint8_t*)0x7fff001fef39 = t597;
    *(uint64_t*)0x7fff001fef38 = v12383;

    // 0x141d4098f: mov qword ptr [r15 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t598;
    *(uint8_t*)0x7fff001fef66 = t599;
    *(uint8_t*)0x7fff001fef65 = t600;
    *(uint8_t*)0x7fff001fef64 = t601;
    *(uint8_t*)0x7fff001fef63 = t602;
    *(uint8_t*)0x7fff001fef62 = t603;
    *(uint8_t*)0x7fff001fef61 = t604;
    *(uint64_t*)0x7fff001fef60 = v12445;

    // 0x141d409d1: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v12532;

    // 0x141d40a36: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t612;
    *(uint8_t*)0x7fff001fefde = t613;
    *(uint8_t*)0x7fff001fefdd = t614;
    *(uint8_t*)0x7fff001fefdc = t615;
    *(uint8_t*)0x7fff001fefdb = t616;
    *(uint8_t*)0x7fff001fefda = t617;
    *(uint8_t*)0x7fff001fefd9 = t618;
    *(uint64_t*)0x7fff001fefd8 = v12635;

    // 0x141d40a3d: mov qword ptr [r15 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v12565;

    // 0x14045445b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x140454460;

    // 0x140454468: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x14045446c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t619;
    *(uint8_t*)0x7fff001feff6 = t620;
    *(uint8_t*)0x7fff001feff5 = t621;
    *(uint8_t*)0x7fff001feff4 = t622;
    *(uint8_t*)0x7fff001feff3 = t623;
    *(uint8_t*)0x7fff001feff2 = t624;
    *(uint8_t*)0x7fff001feff1 = t625;
    *(uint64_t*)0x7fff001feff0 = v12821;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v12829;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t633;
    *(uint8_t*)0x7fff001fefe6 = t634;
    *(uint8_t*)0x7fff001fefe5 = t635;
    *(uint8_t*)0x7fff001fefe4 = t636;
    *(uint8_t*)0x7fff001fefe3 = t637;
    *(uint8_t*)0x7fff001fefe2 = t638;
    *(uint8_t*)0x7fff001fefe1 = t639;
    *(uint64_t*)0x7fff001fefe0 = v12861;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t640;
    *(uint8_t*)0x7fff001fefde = t641;
    *(uint8_t*)0x7fff001fefdd = t642;
    *(uint8_t*)0x7fff001fefdc = t643;
    *(uint8_t*)0x7fff001fefdb = t644;
    *(uint8_t*)0x7fff001fefda = t645;
    *(uint8_t*)0x7fff001fefd9 = t646;
    *(uint64_t*)0x7fff001fefd8 = v12859;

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
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;
```
