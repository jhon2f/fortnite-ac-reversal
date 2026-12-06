# Devirtualized pseudocode — chain driver_14046ab45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046ab45` |
| seed | `0xbddca0231fc1914f` |
| insns_emulated | `3763` |
| expected_insns | `1093` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1460` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1030 |
| raw mem_writes | 6361 |
| stmts after lifting | 2259 |
| constant-only writes before fold | 1250 |
| constant-only writes after fold  | 1250 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 693 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1462
```

## CSE common sub-expressions

```
    t1 = (v3767 & v3765)
    t2 = (v3796 >> 0x17)
    t3 = (v3798 & v3765)
    t4 = (v3763 >> 0x2e)
    t5 = (v3923 & v3966)
    t6 = (v4004 >> 0x24)
    t7 = (v3900 >> 0x23)
    t8 = zext<?>(v4155)
    t9 = (v3925 & v4172)
   t10 = zext<?>(v4189)
   t11 = (v4190 << 0x24)
   t12 = (v4198 | v4174)
   t13 = (v4434 - v4205)
   t14 = (v4492 - v4205)
   t15 = (v4516 + v4508)
   t16 = zext<?>(v4552)
   t17 = zext<?>(v4555)
   t18 = zext<?>(v4563)
   t19 = zext<?>(v4566)
   t20 = (v4574 >> 0x1c)
   t21 = zext<?>(v4596)
   t22 = zext<?>(v4599)
   t23 = zext<?>(v4615)
   t24 = zext<?>(v4624)
   t25 = (v4616 << 0x1c)
   t26 = (v4567 | v4632)
   t27 = (v4646 >> 0x38)
   t28 = concat(extract<63:8>(v4648), (extract<7:0>(v4648) + zext<?>(v4657)))
   t29 = (v4671 & v4639)
   t30 = zext<?>(v4681)
   t31 = (v4682 << 0x38)
   t32 = (v4673 | v4684)
   t33 = (v4819 - v4698)
   t34 = (v5724 ^ v5722)
   t35 = (v5726 * v5722)
   t36 = (v5737 >> 0x3c)
   t37 = (v5746 >> 0x20)
   t38 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t39 = (v5755 ^ v5733)
   t40 = (v5774 * v5722)
   t41 = (v5787 ^ v5785)
   t42 = (v5789 * v5785)
   t43 = (v5800 >> 0x3c)
   t44 = (v5809 >> 0x20)
   t45 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t46 = (v5818 ^ v5796)
   t47 = (v5825 * v5785)
   t48 = (v5781 ^ v5832)
   t49 = (v5845 ^ v5843)
   t50 = (v5847 * v5843)
   t51 = (v5858 >> 0x3c)
   t52 = (v5867 >> 0x20)
   t53 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
   t54 = (v5883 ^ v5836)
   t55 = (v5876 ^ v5854)
   t56 = (v5892 * v5843)
   t57 = (v5899 ^ v5832)
   t58 = (v5910 ^ v5903)
   t59 = (v5912 | v5885)
   t60 = concat(0x0, ((v5975 == 1) ? 0x1 : 0x0))
   t61 = (v5981 ^ v5979)
   t62 = (v5983 * v5979)
   t63 = (v5994 >> 0x3c)
   t64 = (v6003 >> 0x20)
   t65 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
   t66 = (v6012 ^ v5990)
   t67 = (v6026 * v5979)
   t68 = (v6033 ^ v5832)
   t69 = concat(0x0, ((v6059 == 1) ? 0x1 : 0x0))
   t70 = (v6067 ^ v6065)
   t71 = (v6069 * v6065)
   t72 = (v6080 >> 0x3c)
   t73 = (v6089 >> 0x20)
   t74 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
   t75 = (v6098 ^ v6076)
   t76 = (v6114 * v6065)
   t77 = (v6121 ^ v5832)
   t78 = (v6150 ^ v6148)
   t79 = (v6152 * v6148)
   t80 = (v6163 >> 0x3c)
   t81 = (v6172 >> 0x20)
   t82 = (v6174 >> (zext<64>(extract<7:0>(v6165)) & 0x3f))
   t83 = (v6188 + v6140)
   t84 = (v6181 ^ v6159)
   t85 = (v6198 * v6148)
   t86 = (v6211 ^ v6209)
   t87 = (v6213 * v6209)
   t88 = (v6224 >> 0x3c)
   t89 = (v6233 >> 0x20)
   t90 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
   t91 = (v6242 ^ v6220)
   t92 = (v6249 * v6209)
   t93 = (v6256 ^ v6205)
   t94 = (v6267 ^ v6260)
   t95 = (v6278 ^ v6276)
   t96 = (v6280 * v6276)
   t97 = (v6291 >> 0x3c)
   t98 = (v6300 >> 0x20)
   t99 = (v6302 >> (zext<64>(extract<7:0>(v6293)) & 0x3f))
  t100 = (v6309 ^ v6287)
  t101 = (v6316 * v6276)
  t102 = (v6323 ^ v6205)
  t103 = (v6334 ^ v6327)
  t104 = (v6336 | v6269)
  t105 = concat(0xd4dffc, ((v6400 == 1) ? 0x1 : 0x0))
  t106 = (v6406 ^ v6404)
  t107 = (v6408 * v6404)
  t108 = (v6419 >> 0x3c)
  t109 = (v6428 >> 0x20)
  t110 = (v6430 >> (zext<64>(extract<7:0>(v6421)) & 0x3f))
  t111 = (v6437 ^ v6415)
  t112 = (v6451 * v6404)
  t113 = (v6458 ^ v6205)
  t114 = concat(0x0, ((v6484 == 1) ? 0x1 : 0x0))
  t115 = (v4804 ^ v6490)
  t116 = (v6492 * v6490)
  t117 = (v6503 >> 0x3c)
  t118 = (v6512 >> 0x20)
  t119 = (v6514 >> (zext<64>(extract<7:0>(v6505)) & 0x3f))
  t120 = (v6521 ^ v6499)
  t121 = (v6537 * v6490)
  t122 = (v6544 ^ v6205)
  t123 = (v6600 + v6592)
  t124 = (v6690 - v6692)
  t125 = -(v6692)
  t126 = (v6836 - v6838)
  t127 = concat(extract<63:8>(v6817), 0x1)
  t128 = concat(extract<63:8>(v6817), 0x17)
  t129 = (v6886 + v6838)
  t130 = (v6925 * v6932)
  t131 = (v6967 * v6965)
  t132 = (v6969 + v6934)
  t133 = (v6981 * v6932)
  t134 = (v6961 * v7141)
  t135 = (v6983 + v7143)
  t136 = (v7187 * v7189)
  t137 = (v7191 + v7143)
  t138 = (v7267 & 0xffffffffffffff00)
  t139 = (v7276 | v7269)
  t140 = (v7285 * v7278)
  t141 = (v7293 * v7278)
  t142 = zext<?>(v7305)
  t143 = zext<?>(v7313)
  t144 = (v7326 + v7295)
  t145 = (v7291 + v7347)
  t146 = zext<?>(v7370)
  t147 = zext<?>(v7375)
  t148 = zext<?>(v7383)
  t149 = (v7409 >> 0x17)
  t150 = zext<?>(v7418)
  t151 = zext<?>(v7421)
  t152 = zext<?>(v7429)
  t153 = zext<?>(v7432)
  t154 = concat(0x0, (((~(v7466) & ~(v7470)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7484)
  t156 = zext<?>(v7500)
  t157 = zext<?>(v7509)
  t158 = (v7501 << 0x17)
  t159 = (v7303 >> 0x2e)
  t160 = zext<?>(v7547)
  t161 = concat(0x0, (((~(v7619) & ~(v7623)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v7687)
  t163 = zext<?>(v7696)
  t164 = concat(0x0, ((v7717 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7721)
  t166 = zext<?>(v7729)
  t167 = zext<?>(v7737)
  t168 = zext<?>(v7746)
  t169 = zext<?>(v7763)
  t170 = (v7524 & v7772)
  t171 = (v7295 - v7347)
  t172 = (v7781 + v7774)
  t173 = (v7764 << 0x2e)
  t174 = (v7789 + v7797)
  t175 = -(v7883)
  t176 = -(v7899)
  t177 = (v7969 - v7915)
  t178 = (v8107 + v6548)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v3986)
  t264 = extract<55:48>(v3986)
  t265 = extract<47:40>(v3986)
  t266 = extract<39:32>(v3986)
  t267 = extract<31:24>(v3986)
  t268 = extract<23:16>(v3986)
  t269 = extract<15:8>(v3986)
  t270 = (extract<31:0>(v4006) + zext<?>(v4149))
  t271 = (v4145 - v4174)
  t272 = (v4155 - zext<?>(v4183))
  t273 = extract<63:56>(v4205)
  t274 = extract<55:48>(v4205)
  t275 = extract<47:40>(v4205)
  t276 = extract<39:32>(v4205)
  t277 = extract<31:24>(v4205)
  t278 = extract<23:16>(v4205)
  t279 = extract<15:8>(v4205)
  t280 = extract<63:56>(v4454)
  t281 = extract<55:48>(v4454)
  t282 = extract<47:40>(v4454)
  t283 = extract<39:32>(v4454)
  t284 = extract<31:24>(v4454)
  t285 = extract<23:16>(v4454)
  t286 = extract<15:8>(v4454)
  t287 = extract<31:0>(v4548)
  t288 = (v4552 & 0xfffffff)
  t289 = extract<31:0>((0x28 + v4548))
  t290 = (v4563 & 0xfffffff)
  t291 = extract<63:56>(v4548)
  t292 = extract<55:48>(v4548)
  t293 = extract<47:40>(v4548)
  t294 = extract<39:32>(v4548)
  t295 = extract<31:24>(v4548)
  t296 = extract<23:16>(v4548)
  t297 = extract<15:8>(v4548)
  t298 = extract<31:0>(v4589)
  t299 = (v4596 & 0xfffffff)
  t300 = (v4566 - v4555)
  t301 = (extract<31:0>(v4589) + zext<?>(v4609))
  t302 = (0xfffffff & v4615)
  t303 = (v4624 - v4599)
  t304 = (extract<7:0>(v4648) + zext<?>(v4657))
  t305 = zext<?>(v4680)
  t306 = extract<63:56>(v4691)
  t307 = extract<55:48>(v4691)
  t308 = extract<47:40>(v4691)
  t309 = extract<39:32>(v4691)
  t310 = extract<31:24>(v4691)
  t311 = extract<23:16>(v4691)
  t312 = extract<15:8>(v4691)
  t313 = extract<63:56>(v4724)
  t314 = extract<55:48>(v4724)
  t315 = extract<47:40>(v4724)
  t316 = extract<39:32>(v4724)
  t317 = extract<31:24>(v4724)
  t318 = extract<23:16>(v4724)
  t319 = extract<15:8>(v4724)
  t320 = extract<63:56>(v4737)
  t321 = extract<55:48>(v4737)
  t322 = extract<47:40>(v4737)
  t323 = extract<39:32>(v4737)
  t324 = extract<31:24>(v4737)
  t325 = extract<23:16>(v4737)
  t326 = extract<15:8>(v4737)
  t327 = extract<63:56>(v4752)
  t328 = extract<55:48>(v4752)
  t329 = extract<47:40>(v4752)
  t330 = extract<39:32>(v4752)
  t331 = extract<31:24>(v4752)
  t332 = extract<23:16>(v4752)
  t333 = extract<15:8>(v4752)
  t334 = extract<63:56>(v4765)
  t335 = extract<55:48>(v4765)
  t336 = extract<47:40>(v4765)
  t337 = extract<39:32>(v4765)
  t338 = extract<31:24>(v4765)
  t339 = extract<23:16>(v4765)
  t340 = extract<15:8>(v4765)
  t341 = extract<63:56>(v4778)
  t342 = extract<55:48>(v4778)
  t343 = extract<47:40>(v4778)
  t344 = extract<39:32>(v4778)
  t345 = extract<31:24>(v4778)
  t346 = extract<23:16>(v4778)
  t347 = extract<15:8>(v4778)
  t348 = extract<63:56>(v4791)
  t349 = extract<55:48>(v4791)
  t350 = extract<47:40>(v4791)
  t351 = extract<39:32>(v4791)
  t352 = extract<31:24>(v4791)
  t353 = extract<23:16>(v4791)
  t354 = extract<15:8>(v4791)
  t355 = extract<63:56>(v4806)
  t356 = extract<55:48>(v4806)
  t357 = extract<47:40>(v4806)
  t358 = extract<39:32>(v4806)
  t359 = extract<31:24>(v4806)
  t360 = extract<23:16>(v4806)
  t361 = extract<15:8>(v4806)
  t362 = extract<63:56>(v4940)
  t363 = extract<55:48>(v4940)
  t364 = extract<47:40>(v4940)
  t365 = extract<39:32>(v4940)
  t366 = extract<31:24>(v4940)
  t367 = extract<23:16>(v4940)
  t368 = extract<15:8>(v4940)
  t369 = extract<63:56>(v4538)
  t370 = extract<55:48>(v4538)
  t371 = extract<47:40>(v4538)
  t372 = extract<39:32>(v4538)
  t373 = extract<31:24>(v4538)
  t374 = extract<23:16>(v4538)
  t375 = extract<15:8>(v4538)
  t376 = (v6037 - v6044)
  t377 = (v6462 - v6469)
  t378 = extract<63:56>(v6548)
  t379 = extract<55:48>(v6548)
  t380 = extract<47:40>(v6548)
  t381 = extract<39:32>(v6548)
  t382 = extract<31:24>(v6548)
  t383 = extract<23:16>(v6548)
  t384 = extract<15:8>(v6548)
  t385 = extract<63:56>(v6817)
  t386 = extract<55:48>(v6817)
  t387 = extract<47:40>(v6817)
  t388 = extract<39:32>(v6817)
  t389 = extract<31:24>(v6817)
  t390 = extract<23:16>(v6817)
  t391 = extract<15:8>(v6817)
  t392 = extract<63:56>(v6890)
  t393 = extract<55:48>(v6890)
  t394 = extract<47:40>(v6890)
  t395 = extract<39:32>(v6890)
  t396 = extract<31:24>(v6890)
  t397 = extract<23:16>(v6890)
  t398 = extract<15:8>(v6890)
  t399 = extract<63:56>(v7227)
  t400 = extract<55:48>(v7227)
  t401 = extract<47:40>(v7227)
  t402 = extract<39:32>(v7227)
  t403 = extract<31:24>(v7227)
  t404 = extract<23:16>(v7227)
  t405 = extract<15:8>(v7227)
  t406 = extract<31:0>(v7303)
  t407 = extract<63:56>(v7328)
  t408 = extract<55:48>(v7328)
  t409 = extract<47:40>(v7328)
  t410 = extract<39:32>(v7328)
  t411 = extract<31:24>(v7328)
  t412 = extract<23:16>(v7328)
  t413 = extract<15:8>(v7328)
  t414 = extract<63:56>(v7351)
  t415 = extract<55:48>(v7351)
  t416 = extract<47:40>(v7351)
  t417 = extract<39:32>(v7351)
  t418 = extract<31:24>(v7351)
  t419 = extract<23:16>(v7351)
  t420 = extract<15:8>(v7351)
  t421 = (v7370 & 0x7fffff)
  t422 = (v7313 & 0x7fffff)
  t423 = extract<31:0>(v7411)
  t424 = (v7418 & 0x7fffff)
  t425 = -(v7383)
  t426 = (v7429 & 0x7fffff)
  t427 = -(extract<31:0>(v7472))
  t428 = (0x7fffff & v7500)
  t429 = extract<31:0>(v7538)
  t430 = (v7509 - v7484)
  t431 = extract<63:56>(v7646)
  t432 = extract<55:48>(v7646)
  t433 = extract<47:40>(v7646)
  t434 = extract<39:32>(v7646)
  t435 = extract<31:24>(v7646)
  t436 = extract<23:16>(v7646)
  t437 = extract<15:8>(v7646)
  t438 = extract<63:56>(v7659)
  t439 = extract<55:48>(v7659)
  t440 = extract<47:40>(v7659)
  t441 = extract<39:32>(v7659)
  t442 = extract<31:24>(v7659)
  t443 = extract<23:16>(v7659)
  t444 = extract<15:8>(v7659)
  t445 = extract<63:56>(v7672)
  t446 = extract<55:48>(v7672)
  t447 = extract<47:40>(v7672)
  t448 = extract<39:32>(v7672)
  t449 = extract<31:24>(v7672)
  t450 = extract<23:16>(v7672)
  t451 = extract<15:8>(v7672)
  t452 = (v7432 + extract<31:0>(v7472))
  t453 = -(v7687)
  t454 = (v7696 & 0x7fffff)
  t455 = (extract<31:0>(v7719) & extract<31:0>(v7472))
  t456 = (v7721 | extract<31:0>(v7685))
  t457 = (v7729 + v7547)
  t458 = (v7746 - v7737)
  t459 = extract<63:56>(v7852)
  t460 = extract<55:48>(v7852)
  t461 = extract<47:40>(v7852)
  t462 = extract<39:32>(v7852)
  t463 = extract<31:24>(v7852)
  t464 = extract<23:16>(v7852)
  t465 = extract<15:8>(v7852)
  t466 = extract<63:56>(v8053)
  t467 = extract<55:48>(v8053)
  t468 = extract<47:40>(v8053)
  t469 = extract<39:32>(v8053)
  t470 = extract<31:24>(v8053)
  t471 = extract<23:16>(v8053)
  t472 = extract<15:8>(v8053)
  t473 = extract<63:56>(v8088)
  t474 = extract<55:48>(v8088)
  t475 = extract<47:40>(v8088)
  t476 = extract<39:32>(v8088)
  t477 = extract<31:24>(v8088)
  t478 = extract<23:16>(v8088)
  t479 = extract<15:8>(v8088)
  t480 = extract<7:0>(v8420)
  t481 = (0x2 * extract<7:0>(v8420))
  t482 = (0x3 * extract<7:0>(v8420))
  t483 = (0x4 * extract<7:0>(v8420))
  t484 = (0x5 * extract<7:0>(v8420))
  t485 = (0x6 * extract<7:0>(v8420))
  t486 = (0x7 * extract<7:0>(v8420))
  t487 = (0x8 * extract<7:0>(v8420))
  t488 = (0x9 * extract<7:0>(v8420))
  t489 = (0xa * extract<7:0>(v8420))
  t490 = (0xb * extract<7:0>(v8420))
  t491 = (0xc * extract<7:0>(v8420))
  t492 = (0xd * extract<7:0>(v8420))
  t493 = (0xe * extract<7:0>(v8420))
  t494 = (0xf * extract<7:0>(v8420))
  t495 = (0x10 * extract<7:0>(v8420))
  t496 = (0x11 * extract<7:0>(v8420))
  t497 = (0x12 * extract<7:0>(v8420))
  t498 = (0x13 * extract<7:0>(v8420))
  t499 = (0x14 * extract<7:0>(v8420))
  t500 = (0x15 * extract<7:0>(v8420))
  t501 = (0x16 * extract<7:0>(v8420))
  t502 = (0x17 * extract<7:0>(v8420))
  t503 = (0x18 * extract<7:0>(v8420))
  t504 = (0x19 * extract<7:0>(v8420))
  t505 = (0x1a * extract<7:0>(v8420))
  t506 = (0x1b * extract<7:0>(v8420))
  t507 = (0x1c * extract<7:0>(v8420))
  t508 = (0x1d * extract<7:0>(v8420))
  t509 = (0x1e * extract<7:0>(v8420))
  t510 = (0x1f * extract<7:0>(v8420))
  t511 = (0x20 * extract<7:0>(v8420))
  t512 = (0x21 * extract<7:0>(v8420))
  t513 = (0x22 * extract<7:0>(v8420))
  t514 = (0x23 * extract<7:0>(v8420))
  t515 = (0x24 * extract<7:0>(v8420))
  t516 = (0x25 * extract<7:0>(v8420))
  t517 = (0x26 * extract<7:0>(v8420))
  t518 = (0x27 * extract<7:0>(v8420))
  t519 = (0x28 * extract<7:0>(v8420))
  t520 = (0x29 * extract<7:0>(v8420))
  t521 = (0x2a * extract<7:0>(v8420))
  t522 = (0x2b * extract<7:0>(v8420))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008d6e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bc101e: mov rbp, rsp
    rbp = v2770;

    // 0x142bc1028: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142bc1034: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142bc1061: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142bc10a5: mov rdi, rbx
    rdi = v2840;

    // 0x142bc10b6: mov rax, rdi
    rax = v2905;

    // 0x142bc10bc: mov rcx, rax
    rcx = v2916;

    // 0x142bc10d8: mov rax, rsi
    rax = v2896;

    // 0x142bc10e4: add rax, rcx
    rax = v2921;

    // 0x142bc111d: mov rcx, rax
    rcx = v2969;

    // 0x142bc112f: mov r8, rax
    r8 = v2969;

    // 0x142bc1165: mov rdi, rax
    rdi = v2969;

    // 0x142bc11a4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142bc127d: mov rcx, rdi
    rcx = v3373;

    // 0x142bc1280: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x142bc12c2: add rsi, rax
    rsi = v3494;

    // 0x142bc12f6: sub rax, rcx
    rax = v3698;

    // 0x142bc1309: add rsi, rcx
    rsi = v3724;

    // 0x142bc1310: add rsi, rdx
    rsi = v3732;

    // 0x142bc1317: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x142bc1321: mov r11, r10
    r11 = v3763;

    // 0x142bc1324: and r11, rdx
    r11 = t1;

    // 0x142bc132b: mov r8, rbx
    r8 = v2840;

    // 0x142bc1331: mov rax, r10
    rax = v3763;

    // 0x142bc1334: shr rax, 0x17
    rax = t2;

    // 0x142bc1338: and rax, rdx
    rax = t3;

    // 0x142bc133b: mov rsi, rbx
    rsi = v2840;

    // 0x142bc1345: shr r10, 0x2e
    r10 = t4;

    // 0x142bc134d: mov r13, r8
    r13 = v3789;

    // 0x142bc1358: mov r14, r13
    r14 = v3845;

    // 0x142bc135f: add r14, r8
    r14 = v3841;

    // 0x142bc1362: mov rdx, rsi
    rdx = v3821;

    // 0x142bc1369: mov r15, rdx
    r15 = v3868;

    // 0x142bc1370: add r15, r14
    r15 = v3858;

    // 0x142bc137a: mov r12, qword ptr [r12 + 0x120]
    r12 = v2057;

    // 0x142bc1382: mov r9, r15
    r9 = v3881;

    // 0x142bc1385: mov rcx, r15
    rcx = v3881;

    // 0x142bc1388: lea rdi, [r15 + r12]
    rdi = v3900;

    // 0x142bc138f: add r15, r15
    r15 = v3908;

    // 0x142bc1392: mov rbx, rdi
    rbx = v3906;

    // 0x142bc1395: sub rdi, r15
    rdi = v3906;

    // 0x142bc139b: mov r15, qword ptr [rbp - 0x80]
    r15 = v2840;

    // 0x142bc13c8: and rbx, rax
    rbx = t5;

    // 0x142bc13cf: mov r11, r12
    r11 = v3900;

    // 0x142bc13d2: shr r11, 0x24
    r11 = t6;

    // 0x142bc13d6: mov rbx, r9
    rbx = v3959;

    // 0x142bc140a: shr r12, 0x23
    r12 = t7;

    // 0x142bc1414: mov rax, qword ptr [rbp - 0x30]
    rax = v3986;

    // 0x142bc141c: adc ebx, r11d
    rbx = t8;

    // 0x142bc141f: add ebx, ecx
    rbx = t8;

    // 0x142bc142b: and rdi, rcx
    rdi = t9;

    // 0x142bc1431: sbb ebx, r9d
    rbx = t10;

    // 0x142bc1434: shl rbx, 0x24
    rbx = t11;

    // 0x142bc1438: or rbx, rdi
    rbx = t12;

    // 0x142bc143b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2840;

    // 0x142bc143f: mov rcx, rdi
    rcx = v4212;

    // 0x142bc1450: mov rax, rcx
    rax = v4216;

    // 0x142bc1456: mov rsi, rax
    rsi = v4227;

    // 0x142bc146e: mov r10, rdi
    r10 = v4212;

    // 0x142bc147e: add rax, rsi
    rax = v4232;

    // 0x142bc148d: lea rcx, [rax + rsi]
    rcx = v4280;

    // 0x142bc1494: add rsi, rsi
    rsi = v4284;

    // 0x142bc1497: mov r8, rcx
    r8 = v4282;

    // 0x142bc149a: sub rcx, rsi
    rcx = v4282;

    // 0x142bc149d: mov rsi, rax
    rsi = v4264;

    // 0x142bc14b3: mov rdi, rax
    rdi = v4264;

    // 0x142bc14e8: mov r9, rbx
    r9 = v4205;

    // 0x142bc14f2: sub rdx, rbx
    rdx = t13;

    // 0x142bc14f5: mov rax, rdx
    rax = v4454;

    // 0x142bc14ff: mov r11, qword ptr [rbp - 0x18]
    r11 = v3637;

    // 0x142bc1511: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x142bc151f: sub rcx, rbx
    rcx = t14;

    // 0x142bc1522: sub rcx, rax
    rcx = v4500;

    // 0x142bc152f: add rbx, rcx
    rbx = t15;

    // 0x142bc1532: add rax, r9
    rax = v4441;

    // 0x142bc153a: add rbx, rax
    rbx = v4526;

    // 0x142bc153d: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x142bc1544: mov rdi, qword ptr [r9 + 0x88]
    rdi = v2058;

    // 0x142bc1550: mov edx, edi
    rdx = t16;

    // 0x142bc1552: and edx, ecx
    rdx = t17;

    // 0x142bc1554: lea eax, [rdi + 0x28]
    rax = t18;

    // 0x142bc1557: and eax, ecx
    rax = t19;

    // 0x142bc1559: mov rsi, rdi
    rsi = v4548;

    // 0x142bc155c: mov r8, rdi
    r8 = v4548;

    // 0x142bc1563: shr rsi, 0x1c
    rsi = t20;

    // 0x142bc1567: mov edi, esi
    rdi = t21;

    // 0x142bc1569: and edi, ecx
    rdi = t22;

    // 0x142bc156d: adc esi, 0
    rsi = t23;

    // 0x142bc1570: and ecx, esi
    rcx = t24;

    // 0x142bc1572: shl rsi, 0x1c
    rsi = t25;

    // 0x142bc1576: or rax, rsi
    rax = t26;

    // 0x142bc1579: mov rdx, r8
    rdx = v4576;

    // 0x142bc157c: shr rdx, 0x38
    rdx = t27;

    // 0x142bc1582: adc dl, 0
    rdx = t28;

    // 0x142bc158f: and rcx, rax
    rcx = t29;

    // 0x142bc1592: movzx eax, dl
    rax = t30;

    // 0x142bc1595: shl rax, 0x38
    rax = t31;

    // 0x142bc1599: or rcx, rax
    rcx = t32;

    // 0x142bc159c: mov rsi, rcx
    rsi = v4691;

    // 0x142bc15a6: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x142bc15b0: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x142bc15b8: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x142bc15c4: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x142bc15cf: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x142bc15dd: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x142bc15eb: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x142bc15f9: mov r12, qword ptr [r9 + 0x158]
    r12 = v2059;

    // 0x142bc1600: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x142bc1615: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2879;

    // 0x142bc1623: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3436;

    // 0x142bc1632: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3451;

    // 0x142bc163e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3466;

    // 0x142bc164a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3518;

    // 0x142bc1651: or rdx, r11
    rdx = v4881;

    // 0x142bc1654: sub rax, rsi
    rax = t33;

    // 0x142bc1657: mov r8, rax
    r8 = v4890;

    // 0x142bc1664: mov rdi, r15
    rdi = v4750;

    // 0x142bc166e: mov rcx, rdi
    rcx = v4911;

    // 0x142bc1675: mov rax, rdi
    rax = v4911;

    // 0x142bc167f: imul r8, rdx
    r8 = v4898;

    // 0x142bc169b: mov rsi, r15
    rsi = v4750;

    // 0x142bc16a5: mov rcx, rsi
    rcx = v4977;

    // 0x142bc16ac: mov rdi, rsi
    rdi = v4977;

    // 0x142bc16d7: mov rdi, r15
    rdi = v4750;

    // 0x142bc16e1: mov rcx, rdi
    rcx = v5045;

    // 0x142bc16e8: mov rdx, rdi
    rdx = v5045;

    // 0x142bc1706: mov rdi, r15
    rdi = v4750;

    // 0x142bc1710: mov rcx, rdi
    rcx = v5103;

    // 0x142bc1717: mov r8, rdi
    r8 = v5103;

    // 0x142bc175e: mov rcx, r15
    rcx = v5193;

    // 0x142bc1765: mov rdi, r15
    rdi = v5193;

    // 0x142bc178b: mov rdi, rcx
    rdi = v5257;

    // 0x142bc1798: mov rsi, r10
    rsi = v4255;

    // 0x142bc179b: xor rsi, rax
    rsi = v5261;

    // 0x142bc17a2: mov rcx, rsi
    rcx = v5272;

    // 0x142bc17a9: mov r15, rsi
    r15 = v5272;

    // 0x142bc17bd: mov r8, qword ptr [rbp - 0x50]
    r8 = v3744;

    // 0x142bc17c7: mov r8, rdi
    r8 = v5316;

    // 0x142bc17e2: mov rsi, r10
    rsi = v4255;

    // 0x142bc17e5: xor rsi, rdx
    rsi = v5347;

    // 0x142bc17ec: mov rcx, rsi
    rcx = v5358;

    // 0x142bc17f3: mov rax, rsi
    rax = v5358;

    // 0x142bc1811: mov rsi, r10
    rsi = v4255;

    // 0x142bc1814: xor rsi, rdx
    rsi = v5405;

    // 0x142bc181b: mov rcx, rsi
    rcx = v5416;

    // 0x142bc1822: mov rdi, rsi
    rdi = v5416;

    // 0x142bc1854: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3559;

    // 0x142bc1867: sub rax, r14
    rax = v5496;

    // 0x142bc1888: mov rdi, r10
    rdi = v4255;

    // 0x142bc188b: xor rdi, rsi
    rdi = v5539;

    // 0x142bc1892: mov rcx, rdi
    rcx = v5550;

    // 0x142bc1899: mov r8, rdi
    r8 = v5550;

    // 0x142bc18c0: mov r9, rsi
    r9 = v5614;

    // 0x142bc18cd: mov rdi, r10
    rdi = v4255;

    // 0x142bc18d0: xor rdi, rsi
    rdi = v5618;

    // 0x142bc18d7: mov rcx, rdi
    rcx = v5629;

    // 0x142bc18de: mov r8, rdi
    r8 = v5629;

    // 0x142bc18fc: add rax, r14
    rax = v5481;

    // 0x142bc18ff: sub r8, rax
    r8 = v5689;

    // 0x142bc1919: mov rdi, r12
    rdi = v4804;

    // 0x142bc191c: xor rdi, rsi
    rdi = t34;

    // 0x142bc191f: imul rdi, rsi
    rdi = t35;

    // 0x142bc1923: mov rcx, rdi
    rcx = v5733;

    // 0x142bc1926: shr rcx, 0x3c
    rcx = t36;

    // 0x142bc192a: mov rdx, rdi
    rdx = v5733;

    // 0x142bc192d: shr rdx, 0x20
    rdx = t37;

    // 0x142bc1931: shr rdx, cl
    rdx = t38;

    // 0x142bc1938: add r14, rax
    r14 = v5696;

    // 0x142bc193b: xor rdx, rdi
    rdx = t39;

    // 0x142bc193e: imul rdx, rsi
    rdx = t40;

    // 0x142bc194c: mov rdi, r12
    rdi = v4804;

    // 0x142bc194f: xor rdi, rsi
    rdi = t41;

    // 0x142bc1952: imul rdi, rsi
    rdi = t42;

    // 0x142bc1956: mov rcx, rdi
    rcx = v5796;

    // 0x142bc1959: shr rcx, 0x3c
    rcx = t43;

    // 0x142bc195d: mov rax, rdi
    rax = v5796;

    // 0x142bc1960: shr rax, 0x20
    rax = t44;

    // 0x142bc1964: shr rax, cl
    rax = t45;

    // 0x142bc1967: xor rax, rdi
    rax = t46;

    // 0x142bc196a: imul rax, rsi
    rax = t47;

    // 0x142bc196e: xor rdx, rax
    rdx = t48;

    // 0x142bc197b: mov rdi, r12
    rdi = v4804;

    // 0x142bc197e: xor rdi, rsi
    rdi = t49;

    // 0x142bc1981: imul rdi, rsi
    rdi = t50;

    // 0x142bc1985: mov rcx, rdi
    rcx = v5854;

    // 0x142bc1988: shr rcx, 0x3c
    rcx = t51;

    // 0x142bc198c: mov r8, rdi
    r8 = v5854;

    // 0x142bc198f: shr r8, 0x20
    r8 = t52;

    // 0x142bc1993: shr r8, cl
    r8 = t53;

    // 0x142bc19a0: xor rcx, rdx
    rcx = t54;

    // 0x142bc19a3: xor r8, rdi
    r8 = t55;

    // 0x142bc19a6: imul r8, rsi
    r8 = t56;

    // 0x142bc19aa: xor r8, rax
    r8 = t57;

    // 0x142bc19b7: xor rdx, r8
    rdx = t58;

    // 0x142bc19c6: mov r9, qword ptr [rbp - 0x18]
    r9 = v3637;

    // 0x142bc19d7: sub r15, r14
    r15 = v5943;

    // 0x142bc19e5: or rdx, rcx
    rdx = t59;

    // 0x142bc19e8: sete sil
    rsi = t60;

    // 0x142bc19f6: mov rdi, r12
    rdi = v4804;

    // 0x142bc19f9: xor rdi, rdx
    rdi = t61;

    // 0x142bc19fc: imul rdi, rdx
    rdi = t62;

    // 0x142bc1a00: mov rcx, rdi
    rcx = v5990;

    // 0x142bc1a03: shr rcx, 0x3c
    rcx = t63;

    // 0x142bc1a07: mov r8, rdi
    r8 = v5990;

    // 0x142bc1a0a: shr r8, 0x20
    r8 = t64;

    // 0x142bc1a0e: shr r8, cl
    r8 = t65;

    // 0x142bc1a14: xor r8, rdi
    r8 = t66;

    // 0x142bc1a17: imul r8, rdx
    r8 = t67;

    // 0x142bc1a1b: xor r8, rax
    r8 = t68;

    // 0x142bc1a2d: sete dl
    rdx = t69;

    // 0x142bc1a30: mov r9, rdx
    r9 = v6061;

    // 0x142bc1a3d: mov r8, r12
    r8 = v4804;

    // 0x142bc1a40: xor r8, rdi
    r8 = t70;

    // 0x142bc1a43: imul r8, rdi
    r8 = t71;

    // 0x142bc1a47: mov rcx, r8
    rcx = v6076;

    // 0x142bc1a4a: shr rcx, 0x3c
    rcx = t72;

    // 0x142bc1a4e: mov rdx, r8
    rdx = v6076;

    // 0x142bc1a51: shr rdx, 0x20
    rdx = t73;

    // 0x142bc1a55: shr rdx, cl
    rdx = t74;

    // 0x142bc1a5f: xor rdx, r8
    rdx = t75;

    // 0x142bc1a62: imul rdx, rdi
    rdx = t76;

    // 0x142bc1a66: xor rdx, rax
    rdx = t77;

    // 0x142bc1a69: sub rdx, r14
    rdx = v6125;

    // 0x142bc1a6c: sub rdx, r15
    rdx = v6132;

    // 0x142bc1a79: mov rdi, r12
    rdi = v4804;

    // 0x142bc1a7c: xor rdi, rsi
    rdi = t78;

    // 0x142bc1a7f: imul rdi, rsi
    rdi = t79;

    // 0x142bc1a83: mov rcx, rdi
    rcx = v6159;

    // 0x142bc1a86: shr rcx, 0x3c
    rcx = t80;

    // 0x142bc1a8a: mov rax, rdi
    rax = v6159;

    // 0x142bc1a8d: shr rax, 0x20
    rax = t81;

    // 0x142bc1a91: shr rax, cl
    rax = t82;

    // 0x142bc1a9e: add r10, rdx
    r10 = t83;

    // 0x142bc1aa1: xor rax, rdi
    rax = t84;

    // 0x142bc1aa4: imul rax, rsi
    rax = t85;

    // 0x142bc1ab2: mov rsi, r12
    rsi = v4804;

    // 0x142bc1ab5: xor rsi, rdx
    rsi = t86;

    // 0x142bc1ab8: imul rsi, rdx
    rsi = t87;

    // 0x142bc1abc: mov rcx, rsi
    rcx = v6220;

    // 0x142bc1abf: shr rcx, 0x3c
    rcx = t88;

    // 0x142bc1ac3: mov r8, rsi
    r8 = v6220;

    // 0x142bc1ac6: shr r8, 0x20
    r8 = t89;

    // 0x142bc1aca: shr r8, cl
    r8 = t90;

    // 0x142bc1acd: xor r8, rsi
    r8 = t91;

    // 0x142bc1ad0: imul r8, rdx
    r8 = t92;

    // 0x142bc1ad4: xor r8, rax
    r8 = t93;

    // 0x142bc1ae1: xor rdi, r8
    rdi = t94;

    // 0x142bc1aee: mov rsi, r12
    rsi = v4804;

    // 0x142bc1af1: xor rsi, rdx
    rsi = t95;

    // 0x142bc1af4: imul rsi, rdx
    rsi = t96;

    // 0x142bc1af8: mov rcx, rsi
    rcx = v6287;

    // 0x142bc1afb: shr rcx, 0x3c
    rcx = t97;

    // 0x142bc1aff: mov r8, rsi
    r8 = v6287;

    // 0x142bc1b02: shr r8, 0x20
    r8 = t98;

    // 0x142bc1b06: shr r8, cl
    r8 = t99;

    // 0x142bc1b09: xor r8, rsi
    r8 = t100;

    // 0x142bc1b0c: imul r8, rdx
    r8 = t101;

    // 0x142bc1b10: xor r8, rax
    r8 = t102;

    // 0x142bc1b1d: xor rcx, r8
    rcx = t103;

    // 0x142bc1b27: mov r13, qword ptr [rbp - 0x20]
    r13 = v2838;

    // 0x142bc1b32: add rdx, r14
    rdx = v5766;

    // 0x142bc1b3f: sub rsi, rdx
    rsi = v6368;

    // 0x142bc1b4e: or rcx, rdi
    rcx = t104;

    // 0x142bc1b51: sete bl
    rbx = t105;

    // 0x142bc1b5e: mov r8, r12
    r8 = v4804;

    // 0x142bc1b61: xor r8, rdi
    r8 = t106;

    // 0x142bc1b64: imul r8, rdi
    r8 = t107;

    // 0x142bc1b68: mov rcx, r8
    rcx = v6415;

    // 0x142bc1b6b: shr rcx, 0x3c
    rcx = t108;

    // 0x142bc1b6f: mov r11, r8
    r11 = v6415;

    // 0x142bc1b72: shr r11, 0x20
    r11 = t109;

    // 0x142bc1b76: shr r11, cl
    r11 = t110;

    // 0x142bc1b7c: xor r11, r8
    r11 = t111;

    // 0x142bc1b7f: imul r11, rdi
    r11 = t112;

    // 0x142bc1b83: xor r11, rax
    r11 = t113;

    // 0x142bc1b95: sete dil
    rdi = t114;

    // 0x142bc1b99: mov r11, rdi
    r11 = v6486;

    // 0x142bc1ba6: xor r12, rdi
    r12 = t115;

    // 0x142bc1ba9: imul r12, rdi
    r12 = t116;

    // 0x142bc1bad: mov rcx, r12
    rcx = v6499;

    // 0x142bc1bb0: shr rcx, 0x3c
    rcx = t117;

    // 0x142bc1bb4: mov r8, r12
    r8 = v6499;

    // 0x142bc1bb7: shr r8, 0x20
    r8 = t118;

    // 0x142bc1bbb: shr r8, cl
    r8 = t119;

    // 0x142bc1bc4: xor r8, r12
    r8 = t120;

    // 0x142bc1bc7: imul r8, rdi
    r8 = t121;

    // 0x142bc1bcb: xor r8, rax
    r8 = t122;

    // 0x142bc1bd5: mov rax, r8
    rax = v6548;

    // 0x142bc1bd8: sub rax, r14
    rax = v6566;

    // 0x142bc1bdb: sub rax, r15
    rax = v6568;

    // 0x142bc1bde: sub rax, r10
    rax = v6576;

    // 0x142bc1be1: sub rax, rsi
    rax = v6584;

    // 0x142bc1bee: add rcx, rax
    rcx = t123;

    // 0x142bc1bf1: add rdx, qword ptr [rbp - 0x90]
    rdx = v4711;

    // 0x142bc1bf8: add rdx, rsi
    rdx = v6610;

    // 0x142bc1c0c: add rax, rcx
    rax = v6628;

    // 0x142bc1c1e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5660;

    // 0x142bc1c2c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4724;

    // 0x142bc1c30: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4778;

    // 0x142bc1c37: sub rdi, r8
    rdi = t124;

    // 0x142bc1c4b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x142bc1c55: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4853;

    // 0x142bc1c5c: sub rdx, r8
    rdx = t125;

    // 0x142bc1c5f: lea rcx, [rax + r8]
    rcx = v6692;

    // 0x142bc1c63: sub rdx, rax
    rdx = v6752;

    // 0x142bc1c66: sub rdi, rax
    rdi = v6694;

    // 0x142bc1c69: mov r15, qword ptr [rbp - 0x38]
    r15 = v6378;

    // 0x142bc1c71: add rcx, rdx
    rcx = v6760;

    // 0x142bc1c74: mov rax, rdi
    rax = v6770;

    // 0x142bc1c77: sub rax, rdx
    rax = v6792;

    // 0x142bc1c82: add rax, rcx
    rax = v6784;

    // 0x142bc1c89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4737;

    // 0x142bc1c8d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4791;

    // 0x142bc1c94: sub rcx, rdx
    rcx = t126;

    // 0x142bc1c97: mov al, byte ptr [rbp - 0x68]
    rax = t127;

    // 0x142bc1c9a: or al, r14b
    rax = t128;

    // 0x142bc1ca3: or rdi, r11
    rdi = v6859;

    // 0x142bc1caa: mov rax, rcx
    rax = v6840;

    // 0x142bc1cad: imul rax, rdi
    rax = v6884;

    // 0x142bc1cb1: add rax, rdx
    rax = t129;

    // 0x142bc1cbc: or r14, qword ptr [rbp - 0x98]
    r14 = v3518;

    // 0x142bc1cd0: mov r13, qword ptr [rbp - 0x30]
    r13 = v4548;

    // 0x142bc1cd4: imul rax, r13
    rax = t130;

    // 0x142bc1cd8: or r14, qword ptr [rbp - 0x48]
    r14 = v6916;

    // 0x142bc1cdc: or r14, rsi
    r14 = v6938;

    // 0x142bc1cdf: or r14, r9
    r14 = v6945;

    // 0x142bc1ce2: mov rbx, r14
    rbx = v6952;

    // 0x142bc1ce5: imul rbx, r13
    rbx = v6932;

    // 0x142bc1cf3: mov r10, rbx
    r10 = v6961;

    // 0x142bc1cf6: imul r10, rcx
    r10 = t131;

    // 0x142bc1cfa: add r10, rax
    r10 = t132;

    // 0x142bc1d01: imul rdx, r13
    rdx = t133;

    // 0x142bc1d05: mov rax, qword ptr [rbp - 0xd0]
    rax = v4823;

    // 0x142bc1d15: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4838;

    // 0x142bc1d29: mov rcx, r8
    rcx = v7000;

    // 0x142bc1d48: or r12, rdi
    r12 = v7058;

    // 0x142bc1d7b: imul rbx, rax
    rbx = t134;

    // 0x142bc1d8c: add rdx, rbx
    rdx = t135;

    // 0x142bc1d8f: add rdx, r12
    rdx = v7156;

    // 0x142bc1d96: add rdx, r11
    rdx = v7164;

    // 0x142bc1d99: mov rax, r13
    rax = v6932;

    // 0x142bc1da6: imul rax, rcx
    rax = t136;

    // 0x142bc1daa: add rax, rbx
    rax = t137;

    // 0x142bc1db1: add r10, rdx
    r10 = v6973;

    // 0x142bc1db4: sub rax, rdx
    rax = v7195;

    // 0x142bc1dbc: add rax, r10
    rax = v7207;

    // 0x142bc1dc3: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x142bc1dcb: mov rcx, rax
    rcx = v7255;

    // 0x142bc1dce: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4752;

    // 0x142bc1dd2: mov rax, rdx
    rax = v7265;

    // 0x142bc1dd5: and rax, 0xffffffffffffff00
    rax = t138;

    // 0x142bc1dde: or rcx, rax
    rcx = t139;

    // 0x142bc1deb: imul rax, rcx
    rax = t140;

    // 0x142bc1def: mov rdi, rax
    rdi = v7287;

    // 0x142bc1dfc: imul rbx, rcx
    rbx = t141;

    // 0x142bc1e00: mov r13, qword ptr [rbp - 0x58]
    r13 = v4853;

    // 0x142bc1e07: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4765;

    // 0x142bc1e0e: or ecx, r11d
    rcx = t142;

    // 0x142bc1e11: lea r10d, [r11 + r13]
    r10 = t143;

    // 0x142bc1e15: mov esi, r10d
    rsi = t143;

    // 0x142bc1e1b: mov rax, rdx
    rax = v7265;

    // 0x142bc1e1e: add rax, rbx
    rax = t144;

    // 0x142bc1e25: imul r14, rax
    r14 = v7328;

    // 0x142bc1e29: add rdi, r14
    rdi = t145;

    // 0x142bc1e30: mov ecx, r11d
    rcx = t146;

    // 0x142bc1e38: and ecx, eax
    rcx = t147;

    // 0x142bc1e3a: and esi, eax
    rsi = t148;

    // 0x142bc1e45: mov r15, r13
    r15 = v7299;

    // 0x142bc1e4c: mov rdx, r11
    rdx = v7303;

    // 0x142bc1e4f: shr rdx, 0x17
    rdx = t149;

    // 0x142bc1e53: mov edi, edx
    rdi = t150;

    // 0x142bc1e55: and edi, r8d
    rdi = t151;

    // 0x142bc1e58: lea eax, [r15 + rdx]
    rax = t152;

    // 0x142bc1e5c: or edx, r15d
    rdx = t153;

    // 0x142bc1e6e: seta r9b
    r9 = t154;

    // 0x142bc1e72: add eax, r12d
    rax = t152;

    // 0x142bc1e75: mov ecx, eax
    rcx = t152;

    // 0x142bc1e77: and ecx, r8d
    rcx = t155;

    // 0x142bc1e7c: sub eax, r9d
    rax = t156;

    // 0x142bc1e7f: and r8d, eax
    r8 = t157;

    // 0x142bc1e82: shl rax, 0x17
    rax = t158;

    // 0x142bc1e86: or r10, rax
    r10 = v7517;

    // 0x142bc1e8d: shr r11, 0x2e
    r11 = t159;

    // 0x142bc1e94: or eax, r11d
    rax = t160;

    // 0x142bc1eb9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4691;

    // 0x142bc1ec0: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4940;

    // 0x142bc1ecb: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142bc1ed2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6640;

    // 0x142bc1eda: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6817;

    // 0x142bc1ee3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6890;

    // 0x142bc1eec: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7227;

    // 0x142bc1ef8: seta sil
    rsi = t161;

    // 0x142bc1efc: add edx, r9d
    rdx = t162;

    // 0x142bc1eff: neg edx
    rdx = t163;

    // 0x142bc1f09: sete cl
    rcx = t164;

    // 0x142bc1f0c: and ecx, r9d
    rcx = t165;

    // 0x142bc1f0f: or ecx, esi
    rcx = t166;

    // 0x142bc1f11: add ecx, eax
    rcx = t167;

    // 0x142bc1f13: add r13d, r11d
    r13 = t168;

    // 0x142bc1f16: add r13d, edi
    r13 = t168;

    // 0x142bc1f19: sub r13d, ecx
    r13 = t169;

    // 0x142bc1f26: and r10, rax
    r10 = t170;

    // 0x142bc1f29: sub rbx, r14
    rbx = t171;

    // 0x142bc1f2c: add rbx, r10
    rbx = t172;

    // 0x142bc1f2f: shl r13, 0x2e
    r13 = t173;

    // 0x142bc1f33: add rbx, r13
    rbx = t174;

    // 0x142bc1f36: mov rax, qword ptr [rbp - 0x10]
    rax = v7328;

    // 0x142bc1f3d: mov r11, qword ptr [rbp - 0x38]
    r11 = v6378;

    // 0x142bc1f45: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7351;

    // 0x142bc1f49: add rcx, rbx
    rcx = v7828;

    // 0x142bc1f4c: sub rax, rbx
    rax = v7814;

    // 0x142bc1f4f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6530;

    // 0x142bc1f57: add rax, rcx
    rax = v7830;

    // 0x142bc1f62: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2840;

    // 0x142bc1f66: mov rax, rsi
    rax = v7871;

    // 0x142bc1f7a: mov rax, qword ptr [rbp - 0x108]
    rax = v4205;

    // 0x142bc1f81: sub rcx, rax
    rcx = t175;

    // 0x142bc1f84: mov r9, qword ptr [rbp - 0x50]
    r9 = v5506;

    // 0x142bc1f8c: add rax, rcx
    rax = v7883;

    // 0x142bc1f8f: sub rsi, rax
    rsi = t176;

    // 0x142bc1f92: mov r8, rax
    r8 = v7899;

    // 0x142bc1f95: mov rdx, rsi
    rdx = v7907;

    // 0x142bc1f98: mov r15, qword ptr [rbp - 0x40]
    r15 = v5660;

    // 0x142bc1fa0: add rcx, rdx
    rcx = v7921;

    // 0x142bc1fa3: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4454;

    // 0x142bc1faa: sub rdi, rcx
    rdi = v7933;

    // 0x142bc1fad: mov r10, qword ptr [rbp - 0x48]
    r10 = v5953;

    // 0x142bc1fb9: mov rcx, rdi
    rcx = v7945;

    // 0x142bc1fbc: sub rsi, rax
    rsi = v7907;

    // 0x142bc1fbf: add rax, r8
    rax = v7915;

    // 0x142bc1fc2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3346;

    // 0x142bc1fc9: sub rdi, r8
    rdi = t177;

    // 0x142bc1fcc: sub rdi, rdx
    rdi = v7971;

    // 0x142bc1fcf: sub rdi, rcx
    rdi = v7979;

    // 0x142bc1fd2: mov rcx, rsi
    rcx = v7953;

    // 0x142bc1fd5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6107;

    // 0x142bc1fe0: add rax, rcx
    rax = v7961;

    // 0x142bc1fe3: sub rdi, rcx
    rdi = v7987;

    // 0x142bc1fe6: sub rsi, rcx
    rsi = v7953;

    // 0x142bc1fed: add rax, rdi
    rax = v8003;

    // 0x142bc1ff0: mov rcx, rsi
    rcx = v8019;

    // 0x142bc1ff3: sub rcx, rdi
    rcx = v8039;

    // 0x142bc1ffa: add rcx, rax
    rcx = v8031;

    // 0x142bc2005: mov rax, qword ptr [rbp - 0x100]
    rax = v4806;

    // 0x142bc200c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4868;

    // 0x142bc2010: sub rax, rcx
    rax = v8072;

    // 0x142bc2013: imul rax, qword ptr [rbp - 0x68]
    rax = v8076;

    // 0x142bc2018: add rax, rcx
    rax = v8084;

    // 0x142bc202d: add rax, qword ptr [rbp - 0xb8]
    rax = t178;

    // 0x142bc2049: add rcx, rax
    rcx = v8119;

    // 0x142bc205e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5316;

    // 0x142bc2081: add rdx, rax
    rdx = v8164;

    // 0x142bc2088: sub rax, rdx
    rax = v8160;

    // 0x142bc2095: add rsi, rax
    rsi = v8186;

    // 0x142bc209c: sub rax, rsi
    rax = v8178;

    // 0x142bc20a9: add rdi, rax
    rdi = v8208;

    // 0x142bc20b0: sub rax, rdi
    rax = v8200;

    // 0x142bc20bd: add r8, rax
    r8 = v8230;

    // 0x142bc20c4: sub rax, r8
    rax = v8222;

    // 0x142bc20d1: add r9, rax
    r9 = v8252;

    // 0x142bc20d8: sub rax, r9
    rax = v8244;

    // 0x142bc20e5: add r10, rax
    r10 = v8274;

    // 0x142bc20ec: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3293;

    // 0x142bc20f3: add rcx, rdx
    rcx = v8288;

    // 0x142bc20f6: add rcx, rsi
    rcx = v8296;

    // 0x142bc20f9: add rcx, rdi
    rcx = v8304;

    // 0x142bc20fc: add rcx, r8
    rcx = v8312;

    // 0x142bc20ff: add rcx, r9
    rcx = v8320;

    // 0x142bc2102: add rcx, r10
    rcx = v8328;

    // 0x142bc211d: pop rbp
    rbp = v2057;

    // 0x140469c8a: mov rsp, r12
    rsp = v7631;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7646;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7659;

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
    rsi = v7672;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7852;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8088;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140469c9a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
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
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x14046ab5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008d6f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008d707: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bc101d: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bc1030: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142bc1046: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8c0e99fc710cced5;

    // 0x142bc105a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8c0e99fc710cced6;

    // 0x142bc1094: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2879;

    // 0x142bc1140: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1147: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x2c1f0;

    // 0x142bc1185: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1195: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc11a2: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x160f53;

    // 0x142bc11ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3293;

    // 0x142bc11d3: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x14;
    *(uint8_t*)0x7fff001fed1e = 0xa;
    *(uint8_t*)0x7fff001fed1d = 0x4b;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xa9;
    *(uint8_t*)0x7fff001fed1a = 0x82;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v3346;

    // 0x142bc1225: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3436;

    // 0x142bc122d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3451;

    // 0x142bc1235: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3466;

    // 0x142bc1239: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2838;

    // 0x142bc1256: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb5ca502ff6512e81;

    // 0x142bc125c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3518;

    // 0x142bc126f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb5ca502ff6512e82;

    // 0x142bc1272: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142bc1279: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3559;

    // 0x142bc12a5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa63ae4f3cc62eb5d;

    // 0x142bc12a8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142bc12b8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa63ae4f3cc62eb5e;

    // 0x142bc12be: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3637;

    // 0x142bc1313: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3744;

    // 0x142bc1327: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2840;

    // 0x142bc1373: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142bc13c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3968;

    // 0x142bc13cb: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t263;
    *(uint8_t*)0x7fff001fee06 = t264;
    *(uint8_t*)0x7fff001fee05 = t265;
    *(uint8_t*)0x7fff001fee04 = t266;
    *(uint8_t*)0x7fff001fee03 = t267;
    *(uint8_t*)0x7fff001fee02 = t268;
    *(uint8_t*)0x7fff001fee01 = t269;
    *(uint64_t*)0x7fff001fee00 = v3986;

    // 0x142bc13e7: cmp r8, r14
    *(bytes<0>*)<sym> = v3841;

    // 0x142bc13f9: cmp r9, r14
    *(bytes<0>*)<sym> = v3959;

    // 0x142bc1418: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4145;

    // 0x142bc141c: adc ebx, r11d
    *(bytes<0>*)<sym> = t270;

    // 0x142bc142e: cmp rax, rdi
    *(bytes<0>*)<sym> = t271;

    // 0x142bc1431: sbb ebx, r9d
    *(bytes<0>*)<sym> = t272;

    // 0x142bc14ca: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc14d3: cmp r8, rdi
    *(bytes<0>*)<sym> = v4343;

    // 0x142bc14eb: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t273;
    *(uint8_t*)0x7fff001fed2e = t274;
    *(uint8_t*)0x7fff001fed2d = t275;
    *(uint8_t*)0x7fff001fed2c = t276;
    *(uint8_t*)0x7fff001fed2b = t277;
    *(uint8_t*)0x7fff001fed2a = t278;
    *(uint8_t*)0x7fff001fed29 = t279;
    *(uint64_t*)0x7fff001fed28 = v4205;

    // 0x142bc14f8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t280;
    *(uint8_t*)0x7fff001fed26 = t281;
    *(uint8_t*)0x7fff001fed25 = t282;
    *(uint8_t*)0x7fff001fed24 = t283;
    *(uint8_t*)0x7fff001fed23 = t284;
    *(uint8_t*)0x7fff001fed22 = t285;
    *(uint8_t*)0x7fff001fed21 = t286;
    *(uint64_t*)0x7fff001fed20 = v4454;

    // 0x142bc1550: mov edx, edi
    *(bytes<0>*)<sym> = t287;

    // 0x142bc1552: and edx, ecx
    *(bytes<0>*)<sym> = t288;

    // 0x142bc1554: lea eax, [rdi + 0x28]
    *(bytes<0>*)<sym> = t289;

    // 0x142bc1557: and eax, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x142bc155f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t291;
    *(uint8_t*)0x7fff001fee06 = t292;
    *(uint8_t*)0x7fff001fee05 = t293;
    *(uint8_t*)0x7fff001fee04 = t294;
    *(uint8_t*)0x7fff001fee03 = t295;
    *(uint8_t*)0x7fff001fee02 = t296;
    *(uint8_t*)0x7fff001fee01 = t297;
    *(uint64_t*)0x7fff001fee00 = v4548;

    // 0x142bc1567: mov edi, esi
    *(bytes<0>*)<sym> = t298;

    // 0x142bc1569: and edi, ecx
    *(bytes<0>*)<sym> = t299;

    // 0x142bc156b: cmp eax, edx
    *(bytes<0>*)<sym> = t300;

    // 0x142bc156d: adc esi, 0
    *(bytes<0>*)<sym> = t301;

    // 0x142bc1570: and ecx, esi
    *(bytes<0>*)<sym> = t302;

    // 0x142bc1580: cmp ecx, edi
    *(bytes<0>*)<sym> = t303;

    // 0x142bc1592: movzx eax, dl
    *(bytes<0>*)<sym> = t304;
    *(bytes<0>*)<sym> = t305;

    // 0x142bc159f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t306;
    *(uint8_t*)0x7fff001fed3e = t307;
    *(uint8_t*)0x7fff001fed3d = t308;
    *(uint8_t*)0x7fff001fed3c = t309;
    *(uint8_t*)0x7fff001fed3b = t310;
    *(uint8_t*)0x7fff001fed3a = t311;
    *(uint8_t*)0x7fff001fed39 = t312;
    *(uint64_t*)0x7fff001fed38 = v4691;

    // 0x142bc15a9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x2f;
    *(uint8_t*)0x7fff001feda6 = 0xd5;
    *(uint8_t*)0x7fff001feda5 = 0x41;
    *(uint8_t*)0x7fff001feda4 = 0x6b;
    *(uint8_t*)0x7fff001feda3 = 0x9a;
    *(uint8_t*)0x7fff001feda2 = 0x9c;
    *(uint8_t*)0x7fff001feda1 = 0xe2;
    *(uint64_t*)0x7fff001feda0 = v4711;

    // 0x142bc15b4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v4724;

    // 0x142bc15bc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t320;
    *(uint8_t*)0x7fff001fedbe = t321;
    *(uint8_t*)0x7fff001fedbd = t322;
    *(uint8_t*)0x7fff001fedbc = t323;
    *(uint8_t*)0x7fff001fedbb = t324;
    *(uint8_t*)0x7fff001fedba = t325;
    *(uint8_t*)0x7fff001fedb9 = t326;
    *(uint64_t*)0x7fff001fedb8 = v4737;

    // 0x142bc15cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
    *(uint64_t*)0x7fff001fee20 = v4752;

    // 0x142bc15d6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t334;
    *(uint8_t*)0x7fff001fed4e = t335;
    *(uint8_t*)0x7fff001fed4d = t336;
    *(uint8_t*)0x7fff001fed4c = t337;
    *(uint8_t*)0x7fff001fed4b = t338;
    *(uint8_t*)0x7fff001fed4a = t339;
    *(uint8_t*)0x7fff001fed49 = t340;
    *(uint64_t*)0x7fff001fed48 = v4765;

    // 0x142bc15e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t341;
    *(uint8_t*)0x7fff001fed76 = t342;
    *(uint8_t*)0x7fff001fed75 = t343;
    *(uint8_t*)0x7fff001fed74 = t344;
    *(uint8_t*)0x7fff001fed73 = t345;
    *(uint8_t*)0x7fff001fed72 = t346;
    *(uint8_t*)0x7fff001fed71 = t347;
    *(uint64_t*)0x7fff001fed70 = v4778;

    // 0x142bc15f2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t348;
    *(uint8_t*)0x7fff001fed6e = t349;
    *(uint8_t*)0x7fff001fed6d = t350;
    *(uint8_t*)0x7fff001fed6c = t351;
    *(uint8_t*)0x7fff001fed6b = t352;
    *(uint8_t*)0x7fff001fed6a = t353;
    *(uint8_t*)0x7fff001fed69 = t354;
    *(uint64_t*)0x7fff001fed68 = v4791;

    // 0x142bc1607: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t355;
    *(uint8_t*)0x7fff001fed36 = t356;
    *(uint8_t*)0x7fff001fed35 = t357;
    *(uint8_t*)0x7fff001fed34 = t358;
    *(uint8_t*)0x7fff001fed33 = t359;
    *(uint8_t*)0x7fff001fed32 = t360;
    *(uint8_t*)0x7fff001fed31 = t361;
    *(uint64_t*)0x7fff001fed30 = v4806;

    // 0x142bc161c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4823;

    // 0x142bc162b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4838;

    // 0x142bc163a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4853;

    // 0x142bc1646: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4868;

    // 0x142bc1683: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t362;
    *(uint8_t*)0x7fff001fed46 = t363;
    *(uint8_t*)0x7fff001fed45 = t364;
    *(uint8_t*)0x7fff001fed44 = t365;
    *(uint8_t*)0x7fff001fed43 = t366;
    *(uint8_t*)0x7fff001fed42 = t367;
    *(uint8_t*)0x7fff001fed41 = t368;
    *(uint64_t*)0x7fff001fed40 = v4940;

    // 0x142bc1785: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x53049640c50bd5e3;

    // 0x142bc17c1: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x7fff001ff00f = t369;
    *(uint8_t*)0x7fff001ff00e = t370;
    *(uint8_t*)0x7fff001ff00d = t371;
    *(uint8_t*)0x7fff001ff00c = t372;
    *(uint8_t*)0x7fff001ff00b = t373;
    *(uint8_t*)0x7fff001ff00a = t374;
    *(uint8_t*)0x7fff001ff009 = t375;
    *(uint64_t*)0x7fff001ff008 = v4538;

    // 0x142bc17ca: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5316;

    // 0x142bc186d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5506;

    // 0x142bc18b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd481a2803b22c964;

    // 0x142bc18ee: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x142bc19c0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x16;

    // 0x142bc19dd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5953;

    // 0x142bc1a2a: cmp r8, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x142bc1b46: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6378;

    // 0x142bc1b92: cmp r11, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x142bc1bce: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v6548;

    // 0x142bc1c0f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xfe;
    *(uint8_t*)0x7fff001fee16 = 0x97;
    *(uint8_t*)0x7fff001fee15 = 0x18;
    *(uint8_t*)0x7fff001fee14 = 0x7e;
    *(uint8_t*)0x7fff001fee13 = 0x94;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0xcd;
    *(uint64_t*)0x7fff001fee10 = v6640;

    // 0x142bc1c3d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6107;

    // 0x142bc1c7a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6530;

    // 0x142bc1c85: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t385;
    *(uint8_t*)0x7fff001fedc6 = t386;
    *(uint8_t*)0x7fff001fedc5 = t387;
    *(uint8_t*)0x7fff001fedc4 = t388;
    *(uint8_t*)0x7fff001fedc3 = t389;
    *(uint8_t*)0x7fff001fedc2 = t390;
    *(uint8_t*)0x7fff001fedc1 = t391;
    *(uint64_t*)0x7fff001fedc0 = v6817;

    // 0x142bc1ca6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6866;

    // 0x142bc1cb4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t392;
    *(uint8_t*)0x7fff001fedbe = t393;
    *(uint8_t*)0x7fff001fedbd = t394;
    *(uint8_t*)0x7fff001fedbc = t395;
    *(uint8_t*)0x7fff001fedbb = t396;
    *(uint8_t*)0x7fff001fedba = t397;
    *(uint8_t*)0x7fff001fedb9 = t398;
    *(uint64_t*)0x7fff001fedb8 = v6890;

    // 0x142bc1d35: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1d54: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1d5e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1dbf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t403;
    *(uint8_t*)0x7fff001fee02 = t404;
    *(uint8_t*)0x7fff001fee01 = t405;
    *(uint64_t*)0x7fff001fee00 = v7227;

    // 0x142bc1e0e: or ecx, r11d
    *(bytes<0>*)<sym> = t406;

    // 0x142bc1e11: lea r10d, [r11 + r13]
    *(bytes<0>*)<sym> = t406;

    // 0x142bc1e21: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v7328;

    // 0x142bc1e2c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v7351;

    // 0x142bc1e30: mov ecx, r11d
    *(bytes<0>*)<sym> = t406;

    // 0x142bc1e38: and ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x142bc1e3a: and esi, eax
    *(bytes<0>*)<sym> = t422;

    // 0x142bc1e53: mov edi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x142bc1e55: and edi, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x142bc1e58: lea eax, [r15 + rdx]
    *(bytes<0>*)<sym> = t423;

    // 0x142bc1e5c: or edx, r15d
    *(bytes<0>*)<sym> = t423;

    // 0x142bc1e62: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1e6b: cmp r10d, esi
    *(bytes<0>*)<sym> = t425;

    // 0x142bc1e77: and ecx, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x142bc1e7c: sub eax, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x142bc1e7f: and r8d, eax
    *(bytes<0>*)<sym> = t428;

    // 0x142bc1e94: or eax, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x142bc1e99: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1ea4: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1eb6: cmp r8d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x142bc1ed6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xfe;
    *(uint8_t*)0x7fff001fee46 = 0x97;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0x7e;
    *(uint8_t*)0x7fff001fee43 = 0x94;
    *(uint8_t*)0x7fff001fee42 = 0xf3;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v7633;

    // 0x142bc1ede: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v7646;

    // 0x142bc1ee7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v7659;

    // 0x142bc1ef0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t445;
    *(uint8_t*)0x7fff001feece = t446;
    *(uint8_t*)0x7fff001feecd = t447;
    *(uint8_t*)0x7fff001feecc = t448;
    *(uint8_t*)0x7fff001feecb = t449;
    *(uint8_t*)0x7fff001feeca = t450;
    *(uint8_t*)0x7fff001feec9 = t451;
    *(uint64_t*)0x7fff001feec8 = v7672;

    // 0x142bc1efc: add edx, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x142bc1eff: neg edx
    *(bytes<0>*)<sym> = t453;

    // 0x142bc1f03: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t454;

    // 0x142bc1f0c: and ecx, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x142bc1f0f: or ecx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x142bc1f11: add ecx, eax
    *(bytes<0>*)<sym> = t457;

    // 0x142bc1f13: add r13d, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x142bc1f19: sub r13d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x142bc1f5a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t459;
    *(uint8_t*)0x7fff001fef2e = t460;
    *(uint8_t*)0x7fff001fef2d = t461;
    *(uint8_t*)0x7fff001fef2c = t462;
    *(uint8_t*)0x7fff001fef2b = t463;
    *(uint8_t*)0x7fff001fef2a = t464;
    *(uint8_t*)0x7fff001fef29 = t465;
    *(uint64_t*)0x7fff001fef28 = v7852;

    // 0x142bc1ffd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t466;
    *(uint8_t*)0x7fff001fef36 = t467;
    *(uint8_t*)0x7fff001fef35 = t468;
    *(uint8_t*)0x7fff001fef34 = t469;
    *(uint8_t*)0x7fff001fef33 = t470;
    *(uint8_t*)0x7fff001fef32 = t471;
    *(uint8_t*)0x7fff001fef31 = t472;
    *(uint64_t*)0x7fff001fef30 = v8053;

    // 0x142bc201b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v8088;

    // 0x142bc204c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0x3d;
    *(uint8_t*)0x7fff001fefdc = 0xc1;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xcb;
    *(uint64_t*)0x7fff001fefd8 = v8131;

    // 0x140469c8d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140469c92;

    // 0x140469c9a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140469c9e;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;
```
