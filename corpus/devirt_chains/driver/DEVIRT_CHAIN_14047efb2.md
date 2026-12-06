# Devirtualized pseudocode — chain driver_14047efb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047efb2` |
| seed | `0x3050438da40af31d` |
| insns_emulated | `3766` |
| expected_insns | `1093` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f95735514` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1030 |
| raw mem_writes | 6370 |
| stmts after lifting | 2262 |
| constant-only writes before fold | 1215 |
| constant-only writes after fold  | 1215 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 682 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f95735516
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
   t15 = (v4500 - v4477)
   t16 = (v4516 + v4508)
   t17 = (v4477 + v4441)
   t18 = zext<?>(v4552)
   t19 = zext<?>(v4555)
   t20 = zext<?>(v4563)
   t21 = zext<?>(v4566)
   t22 = (v4574 >> 0x1c)
   t23 = zext<?>(v4596)
   t24 = zext<?>(v4599)
   t25 = zext<?>(v4615)
   t26 = zext<?>(v4624)
   t27 = (v4616 << 0x1c)
   t28 = (v4567 | v4632)
   t29 = (v4646 >> 0x38)
   t30 = concat(extract<63:8>(v4648), (extract<7:0>(v4648) + zext<?>(v4657)))
   t31 = (v4671 & v4639)
   t32 = zext<?>(v4681)
   t33 = (v4682 << 0x38)
   t34 = (v4673 | v4684)
   t35 = (v4819 - v4698)
   t36 = (v5724 ^ v5722)
   t37 = (v5726 * v5722)
   t38 = (v5737 >> 0x3c)
   t39 = (v5746 >> 0x20)
   t40 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t41 = (v5755 ^ v5733)
   t42 = (v5774 * v5722)
   t43 = (v5787 ^ v5785)
   t44 = (v5789 * v5785)
   t45 = (v5800 >> 0x3c)
   t46 = (v5809 >> 0x20)
   t47 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t48 = (v5818 ^ v5796)
   t49 = (v5825 * v5785)
   t50 = (v5781 ^ v5832)
   t51 = (v5845 ^ v5843)
   t52 = (v5847 * v5843)
   t53 = (v5858 >> 0x3c)
   t54 = (v5867 >> 0x20)
   t55 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
   t56 = (v5883 ^ v5836)
   t57 = (v5876 ^ v5854)
   t58 = (v5892 * v5843)
   t59 = (v5899 ^ v5832)
   t60 = (v5910 ^ v5903)
   t61 = (v5912 | v5885)
   t62 = concat(0x0, ((v5975 == 1) ? 0x1 : 0x0))
   t63 = (v5981 ^ v5979)
   t64 = (v5983 * v5979)
   t65 = (v5994 >> 0x3c)
   t66 = (v6003 >> 0x20)
   t67 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
   t68 = concat(0x0, (((v5975 == 1) ? 0x1 : 0x0) & 0x1))
   t69 = (v6012 ^ v5990)
   t70 = (v6026 * v5979)
   t71 = (v6033 ^ v5832)
   t72 = concat(0x0, ((v6059 == 1) ? 0x1 : 0x0))
   t73 = (v6067 ^ v6065)
   t74 = (v6069 * v6065)
   t75 = (v6080 >> 0x3c)
   t76 = (v6089 >> 0x20)
   t77 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
   t78 = zext<?>(v6106)
   t79 = zext<?>(v6109)
   t80 = (v6098 ^ v6076)
   t81 = (v6117 * v6065)
   t82 = (v6124 ^ v5832)
   t83 = (v6128 - v5766)
   t84 = (v6135 - v5966)
   t85 = (v6153 ^ v6151)
   t86 = (v6155 * v6151)
   t87 = (v6166 >> 0x3c)
   t88 = (v6175 >> 0x20)
   t89 = (v6177 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
   t90 = (v6191 + v6143)
   t91 = (v6184 ^ v6162)
   t92 = (v6201 * v6151)
   t93 = (v6214 ^ v6212)
   t94 = (v6216 * v6212)
   t95 = (v6227 >> 0x3c)
   t96 = (v6236 >> 0x20)
   t97 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
   t98 = (v6245 ^ v6223)
   t99 = (v6252 * v6212)
  t100 = (v6259 ^ v6208)
  t101 = (v6270 ^ v6263)
  t102 = (v6281 ^ v6279)
  t103 = (v6283 * v6279)
  t104 = (v6294 >> 0x3c)
  t105 = (v6303 >> 0x20)
  t106 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
  t107 = (v6312 ^ v6290)
  t108 = (v6319 * v6279)
  t109 = (v6326 ^ v6208)
  t110 = (v6337 ^ v6330)
  t111 = (v6193 * v6110)
  t112 = (v5966 + v6346)
  t113 = (v6361 + v5766)
  t114 = (v6371 - v6363)
  t115 = (v6339 | v6272)
  t116 = concat(0xd761bd, ((v6403 == 1) ? 0x1 : 0x0))
  t117 = (v6409 ^ v6407)
  t118 = (v6411 * v6407)
  t119 = (v6422 >> 0x3c)
  t120 = (v6431 >> 0x20)
  t121 = (v6433 >> (zext<64>(extract<7:0>(v6424)) & 0x3f))
  t122 = (v6440 ^ v6418)
  t123 = (v6454 * v6407)
  t124 = (v6461 ^ v6208)
  t125 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
  t126 = (v4804 ^ v6493)
  t127 = (v6495 * v6493)
  t128 = (v6506 >> 0x3c)
  t129 = (v6515 >> 0x20)
  t130 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
  t131 = (v6524 ^ v6502)
  t132 = (v6540 * v6493)
  t133 = (v6547 ^ v6208)
  t134 = (v6569 - v5766)
  t135 = (v6571 - v5966)
  t136 = (v6579 - v6346)
  t137 = (v6603 + v6595)
  t138 = (v6363 + v4711)
  t139 = (v6629 + v6621)
  t140 = (v6693 - v6695)
  t141 = (v6718 * v6697)
  t142 = -(v6695)
  t143 = (v6725 + v6695)
  t144 = (v6755 - v6725)
  t145 = (v6697 - v6725)
  t146 = (v6839 - v6841)
  t147 = concat(extract<63:8>(v6820), 0x1)
  t148 = concat(extract<63:8>(v6820), 0x59)
  t149 = (v6889 + v6841)
  t150 = (v6928 * v6935)
  t151 = (v6948 | v6110)
  t152 = (v6962 * v6935)
  t153 = (v6970 * v6968)
  t154 = (v6972 + v6937)
  t155 = (v6984 * v6935)
  t156 = (v6964 * v7144)
  t157 = (v6986 + v7146)
  t158 = (v7190 * v7192)
  t159 = (v7194 + v7146)
  t160 = (v7270 & 0xffffffffffffff00)
  t161 = (v7279 | v7272)
  t162 = (v7288 * v7281)
  t163 = (v7296 * v7281)
  t164 = zext<?>(v7308)
  t165 = zext<?>(v7316)
  t166 = (v7329 + v7298)
  t167 = (v6955 * v7331)
  t168 = (v7294 + v7350)
  t169 = zext<?>(v7373)
  t170 = zext<?>(v7378)
  t171 = zext<?>(v7386)
  t172 = (v7412 >> 0x17)
  t173 = zext<?>(v7421)
  t174 = zext<?>(v7424)
  t175 = zext<?>(v7432)
  t176 = zext<?>(v7435)
  t177 = concat(0x0, (((~(v7469) & ~(v7473)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7487)
  t179 = zext<?>(v7503)
  t180 = zext<?>(v7512)
  t181 = (v7504 << 0x17)
  t182 = (v7306 >> 0x2e)
  t183 = zext<?>(v7550)
  t184 = concat(0x0, (((~(v7622) & ~(v7626)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7690)
  t186 = zext<?>(v7699)
  t187 = concat(0x0, ((v7720 == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7724)
  t189 = zext<?>(v7732)
  t190 = zext<?>(v7740)
  t191 = zext<?>(v7749)
  t192 = zext<?>(v7766)
  t193 = (v7527 & v7775)
  t194 = (v7298 - v7350)
  t195 = (v7784 + v7777)
  t196 = (v7767 << 0x2e)
  t197 = (v7792 + v7800)
  t198 = (v7815 - v7350)
  t199 = -(v7886)
  t200 = (v7886 + v7898)
  t201 = -(v7902)
  t202 = (v7936 - v7928)
  t203 = (v7910 - v7952)
  t204 = (v7952 + v7918)
  t205 = (v7972 - v7918)
  t206 = (v7982 - v7954)
  t207 = (v7998 * v8000)
  t208 = (v7964 + v8002)
  t209 = (v7990 - v8002)
  t210 = (v7956 - v8002)
  t211 = (v8110 + v6551)
  t212 = (v8235 * v8000)
  t213 = (v8225 - v8243)
  t214 = (v8255 + v8247)
  t215 = (v8277 + v8269)
  t216 = (v8315 + v8243)
  t217 = (v8347 + v8339)
  t218 = (v8349 + v6643)
  t219 = extract<63:56>(v2048)
  t220 = extract<55:48>(v2048)
  t221 = extract<47:40>(v2048)
  t222 = extract<39:32>(v2048)
  t223 = extract<31:24>(v2048)
  t224 = extract<23:16>(v2048)
  t225 = extract<15:8>(v2048)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2057)
  t276 = extract<55:48>(v2057)
  t277 = extract<47:40>(v2057)
  t278 = extract<39:32>(v2057)
  t279 = extract<31:24>(v2057)
  t280 = extract<23:16>(v2057)
  t281 = extract<15:8>(v2057)
  t282 = extract<63:56>(v2403)
  t283 = extract<55:48>(v2403)
  t284 = extract<47:40>(v2403)
  t285 = extract<39:32>(v2403)
  t286 = extract<31:24>(v2403)
  t287 = extract<23:16>(v2403)
  t288 = extract<15:8>(v2403)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v3986)
  t304 = extract<55:48>(v3986)
  t305 = extract<47:40>(v3986)
  t306 = extract<39:32>(v3986)
  t307 = extract<31:24>(v3986)
  t308 = extract<23:16>(v3986)
  t309 = extract<15:8>(v3986)
  t310 = (extract<31:0>(v4006) + zext<?>(v4149))
  t311 = (v4145 - v4174)
  t312 = (v4155 - zext<?>(v4183))
  t313 = extract<63:56>(v4205)
  t314 = extract<55:48>(v4205)
  t315 = extract<47:40>(v4205)
  t316 = extract<39:32>(v4205)
  t317 = extract<31:24>(v4205)
  t318 = extract<23:16>(v4205)
  t319 = extract<15:8>(v4205)
  t320 = extract<63:56>(v4454)
  t321 = extract<55:48>(v4454)
  t322 = extract<47:40>(v4454)
  t323 = extract<39:32>(v4454)
  t324 = extract<31:24>(v4454)
  t325 = extract<23:16>(v4454)
  t326 = extract<15:8>(v4454)
  t327 = extract<31:0>(v4548)
  t328 = (v4552 & 0xfffffff)
  t329 = extract<31:0>((0x28 + v4548))
  t330 = (v4563 & 0xfffffff)
  t331 = extract<63:56>(v4548)
  t332 = extract<55:48>(v4548)
  t333 = extract<47:40>(v4548)
  t334 = extract<39:32>(v4548)
  t335 = extract<31:24>(v4548)
  t336 = extract<23:16>(v4548)
  t337 = extract<15:8>(v4548)
  t338 = extract<31:0>(v4589)
  t339 = (v4596 & 0xfffffff)
  t340 = (v4566 - v4555)
  t341 = (extract<31:0>(v4589) + zext<?>(v4609))
  t342 = (0xfffffff & v4615)
  t343 = (v4624 - v4599)
  t344 = (extract<7:0>(v4648) + zext<?>(v4657))
  t345 = zext<?>(v4680)
  t346 = extract<63:56>(v4691)
  t347 = extract<55:48>(v4691)
  t348 = extract<47:40>(v4691)
  t349 = extract<39:32>(v4691)
  t350 = extract<31:24>(v4691)
  t351 = extract<23:16>(v4691)
  t352 = extract<15:8>(v4691)
  t353 = extract<63:56>(v4724)
  t354 = extract<55:48>(v4724)
  t355 = extract<47:40>(v4724)
  t356 = extract<39:32>(v4724)
  t357 = extract<31:24>(v4724)
  t358 = extract<23:16>(v4724)
  t359 = extract<15:8>(v4724)
  t360 = extract<63:56>(v4737)
  t361 = extract<55:48>(v4737)
  t362 = extract<47:40>(v4737)
  t363 = extract<39:32>(v4737)
  t364 = extract<31:24>(v4737)
  t365 = extract<23:16>(v4737)
  t366 = extract<15:8>(v4737)
  t367 = extract<63:56>(v4752)
  t368 = extract<55:48>(v4752)
  t369 = extract<47:40>(v4752)
  t370 = extract<39:32>(v4752)
  t371 = extract<31:24>(v4752)
  t372 = extract<23:16>(v4752)
  t373 = extract<15:8>(v4752)
  t374 = extract<63:56>(v4765)
  t375 = extract<55:48>(v4765)
  t376 = extract<47:40>(v4765)
  t377 = extract<39:32>(v4765)
  t378 = extract<31:24>(v4765)
  t379 = extract<23:16>(v4765)
  t380 = extract<15:8>(v4765)
  t381 = extract<63:56>(v4778)
  t382 = extract<55:48>(v4778)
  t383 = extract<47:40>(v4778)
  t384 = extract<39:32>(v4778)
  t385 = extract<31:24>(v4778)
  t386 = extract<23:16>(v4778)
  t387 = extract<15:8>(v4778)
  t388 = extract<63:56>(v4791)
  t389 = extract<55:48>(v4791)
  t390 = extract<47:40>(v4791)
  t391 = extract<39:32>(v4791)
  t392 = extract<31:24>(v4791)
  t393 = extract<23:16>(v4791)
  t394 = extract<15:8>(v4791)
  t395 = extract<63:56>(v4806)
  t396 = extract<55:48>(v4806)
  t397 = extract<47:40>(v4806)
  t398 = extract<39:32>(v4806)
  t399 = extract<31:24>(v4806)
  t400 = extract<23:16>(v4806)
  t401 = extract<15:8>(v4806)
  t402 = extract<63:56>(v4940)
  t403 = extract<55:48>(v4940)
  t404 = extract<47:40>(v4940)
  t405 = extract<39:32>(v4940)
  t406 = extract<31:24>(v4940)
  t407 = extract<23:16>(v4940)
  t408 = extract<15:8>(v4940)
  t409 = extract<63:56>(v4538)
  t410 = extract<55:48>(v4538)
  t411 = extract<47:40>(v4538)
  t412 = extract<39:32>(v4538)
  t413 = extract<31:24>(v4538)
  t414 = extract<23:16>(v4538)
  t415 = extract<15:8>(v4538)
  t416 = (v6037 - v6044)
  t417 = (((v5975 == 1) ? 0x1 : 0x0) & 0x1)
  t418 = zext<?>(v6105)
  t419 = (extract<31:0>(v6063) & v6106)
  t420 = (v6465 - v6472)
  t421 = extract<63:56>(v6551)
  t422 = extract<55:48>(v6551)
  t423 = extract<47:40>(v6551)
  t424 = extract<39:32>(v6551)
  t425 = extract<31:24>(v6551)
  t426 = extract<23:16>(v6551)
  t427 = extract<15:8>(v6551)
  t428 = extract<63:56>(v6643)
  t429 = extract<55:48>(v6643)
  t430 = extract<47:40>(v6643)
  t431 = extract<39:32>(v6643)
  t432 = extract<31:24>(v6643)
  t433 = extract<23:16>(v6643)
  t434 = extract<15:8>(v6643)
  t435 = extract<63:56>(v6110)
  t436 = extract<55:48>(v6110)
  t437 = extract<47:40>(v6110)
  t438 = extract<39:32>(v6110)
  t439 = extract<31:24>(v6109)
  t440 = extract<23:16>(v6109)
  t441 = extract<15:8>(v6109)
  t442 = extract<63:56>(v6820)
  t443 = extract<55:48>(v6820)
  t444 = extract<47:40>(v6820)
  t445 = extract<39:32>(v6820)
  t446 = extract<31:24>(v6820)
  t447 = extract<23:16>(v6820)
  t448 = extract<15:8>(v6820)
  t449 = extract<63:56>(v6893)
  t450 = extract<55:48>(v6893)
  t451 = extract<47:40>(v6893)
  t452 = extract<39:32>(v6893)
  t453 = extract<31:24>(v6893)
  t454 = extract<23:16>(v6893)
  t455 = extract<15:8>(v6893)
  t456 = extract<63:56>(v7230)
  t457 = extract<55:48>(v7230)
  t458 = extract<47:40>(v7230)
  t459 = extract<39:32>(v7230)
  t460 = extract<31:24>(v7230)
  t461 = extract<23:16>(v7230)
  t462 = extract<15:8>(v7230)
  t463 = extract<31:0>(v7306)
  t464 = extract<63:56>(v7331)
  t465 = extract<55:48>(v7331)
  t466 = extract<47:40>(v7331)
  t467 = extract<39:32>(v7331)
  t468 = extract<31:24>(v7331)
  t469 = extract<23:16>(v7331)
  t470 = extract<15:8>(v7331)
  t471 = extract<63:56>(v7354)
  t472 = extract<55:48>(v7354)
  t473 = extract<47:40>(v7354)
  t474 = extract<39:32>(v7354)
  t475 = extract<31:24>(v7354)
  t476 = extract<23:16>(v7354)
  t477 = extract<15:8>(v7354)
  t478 = (v7373 & 0x7fffff)
  t479 = (v7316 & 0x7fffff)
  t480 = extract<31:0>(v7414)
  t481 = (v7421 & 0x7fffff)
  t482 = -(v7386)
  t483 = (v7432 & 0x7fffff)
  t484 = -(extract<31:0>(v7475))
  t485 = (0x7fffff & v7503)
  t486 = extract<31:0>(v7541)
  t487 = (v7512 - v7487)
  t488 = extract<63:56>(v7636)
  t489 = extract<55:48>(v7636)
  t490 = extract<47:40>(v7636)
  t491 = extract<39:32>(v7636)
  t492 = extract<31:24>(v7636)
  t493 = extract<23:16>(v7636)
  t494 = extract<15:8>(v7636)
  t495 = extract<63:56>(v7649)
  t496 = extract<55:48>(v7649)
  t497 = extract<47:40>(v7649)
  t498 = extract<39:32>(v7649)
  t499 = extract<31:24>(v7649)
  t500 = extract<23:16>(v7649)
  t501 = extract<15:8>(v7649)
  t502 = extract<63:56>(v7662)
  t503 = extract<55:48>(v7662)
  t504 = extract<47:40>(v7662)
  t505 = extract<39:32>(v7662)
  t506 = extract<31:24>(v7662)
  t507 = extract<23:16>(v7662)
  t508 = extract<15:8>(v7662)
  t509 = extract<63:56>(v7675)
  t510 = extract<55:48>(v7675)
  t511 = extract<47:40>(v7675)
  t512 = extract<39:32>(v7675)
  t513 = extract<31:24>(v7675)
  t514 = extract<23:16>(v7675)
  t515 = extract<15:8>(v7675)
  t516 = (v7435 + extract<31:0>(v7475))
  t517 = -(v7690)
  t518 = (v7699 & 0x7fffff)
  t519 = (extract<31:0>(v7722) & extract<31:0>(v7475))
  t520 = (v7724 | extract<31:0>(v7688))
  t521 = (v7732 + v7550)
  t522 = (v7749 - v7740)
  t523 = extract<63:56>(v7855)
  t524 = extract<55:48>(v7855)
  t525 = extract<47:40>(v7855)
  t526 = extract<39:32>(v7855)
  t527 = extract<31:24>(v7855)
  t528 = extract<23:16>(v7855)
  t529 = extract<15:8>(v7855)
  t530 = extract<63:56>(v8056)
  t531 = extract<55:48>(v8056)
  t532 = extract<47:40>(v8056)
  t533 = extract<39:32>(v8056)
  t534 = extract<31:24>(v8056)
  t535 = extract<23:16>(v8056)
  t536 = extract<15:8>(v8056)
  t537 = extract<63:56>(v8091)
  t538 = extract<55:48>(v8091)
  t539 = extract<47:40>(v8091)
  t540 = extract<39:32>(v8091)
  t541 = extract<31:24>(v8091)
  t542 = extract<23:16>(v8091)
  t543 = extract<15:8>(v8091)
  t544 = extract<7:0>(v8423)
  t545 = (0x2 * extract<7:0>(v8423))
  t546 = (0x3 * extract<7:0>(v8423))
  t547 = (0x4 * extract<7:0>(v8423))
  t548 = (0x5 * extract<7:0>(v8423))
  t549 = (0x6 * extract<7:0>(v8423))
  t550 = (0x7 * extract<7:0>(v8423))
  t551 = (0x8 * extract<7:0>(v8423))
  t552 = (0x9 * extract<7:0>(v8423))
  t553 = (0xa * extract<7:0>(v8423))
  t554 = (0xb * extract<7:0>(v8423))
  t555 = (0xc * extract<7:0>(v8423))
  t556 = (0xd * extract<7:0>(v8423))
  t557 = (0xe * extract<7:0>(v8423))
  t558 = (0xf * extract<7:0>(v8423))
  t559 = (0x10 * extract<7:0>(v8423))
  t560 = (0x11 * extract<7:0>(v8423))
  t561 = (0x12 * extract<7:0>(v8423))
  t562 = (0x13 * extract<7:0>(v8423))
  t563 = (0x14 * extract<7:0>(v8423))
  t564 = (0x15 * extract<7:0>(v8423))
  t565 = (0x16 * extract<7:0>(v8423))
  t566 = (0x17 * extract<7:0>(v8423))
  t567 = (0x18 * extract<7:0>(v8423))
  t568 = (0x19 * extract<7:0>(v8423))
  t569 = (0x1a * extract<7:0>(v8423))
  t570 = (0x1b * extract<7:0>(v8423))
  t571 = (0x1c * extract<7:0>(v8423))
  t572 = (0x1d * extract<7:0>(v8423))
  t573 = (0x1e * extract<7:0>(v8423))
  t574 = (0x1f * extract<7:0>(v8423))
  t575 = (0x20 * extract<7:0>(v8423))
  t576 = (0x21 * extract<7:0>(v8423))
  t577 = (0x22 * extract<7:0>(v8423))
  t578 = (0x23 * extract<7:0>(v8423))
  t579 = (0x24 * extract<7:0>(v8423))
  t580 = (0x25 * extract<7:0>(v8423))
  t581 = (0x26 * extract<7:0>(v8423))
  t582 = (0x27 * extract<7:0>(v8423))
  t583 = (0x28 * extract<7:0>(v8423))
  t584 = (0x29 * extract<7:0>(v8423))
  t585 = (0x2a * extract<7:0>(v8423))
  t586 = (0x2b * extract<7:0>(v8423))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428392c0: mov rax, qword ptr [r12]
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

    // 0x142bc1297: imul rsi, rdx
    rsi = v3594;

    // 0x142bc12e2: imul rcx, rdx
    rcx = v3677;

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

    // 0x142bc1503: imul rax, r11
    rax = v4462;

    // 0x142bc1511: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x142bc151f: sub rcx, rbx
    rcx = t14;

    // 0x142bc1522: sub rcx, rax
    rcx = t15;

    // 0x142bc152f: add rbx, rcx
    rbx = t16;

    // 0x142bc1532: add rax, r9
    rax = t17;

    // 0x142bc153a: add rbx, rax
    rbx = v4526;

    // 0x142bc153d: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x142bc1544: mov rdi, qword ptr [r9 + 0x88]
    rdi = v2058;

    // 0x142bc1550: mov edx, edi
    rdx = t18;

    // 0x142bc1552: and edx, ecx
    rdx = t19;

    // 0x142bc1554: lea eax, [rdi + 0x28]
    rax = t20;

    // 0x142bc1557: and eax, ecx
    rax = t21;

    // 0x142bc1559: mov rsi, rdi
    rsi = v4548;

    // 0x142bc155c: mov r8, rdi
    r8 = v4548;

    // 0x142bc1563: shr rsi, 0x1c
    rsi = t22;

    // 0x142bc1567: mov edi, esi
    rdi = t23;

    // 0x142bc1569: and edi, ecx
    rdi = t24;

    // 0x142bc156d: adc esi, 0
    rsi = t25;

    // 0x142bc1570: and ecx, esi
    rcx = t26;

    // 0x142bc1572: shl rsi, 0x1c
    rsi = t27;

    // 0x142bc1576: or rax, rsi
    rax = t28;

    // 0x142bc1579: mov rdx, r8
    rdx = v4576;

    // 0x142bc157c: shr rdx, 0x38
    rdx = t29;

    // 0x142bc1582: adc dl, 0
    rdx = t30;

    // 0x142bc158f: and rcx, rax
    rcx = t31;

    // 0x142bc1592: movzx eax, dl
    rax = t32;

    // 0x142bc1595: shl rax, 0x38
    rax = t33;

    // 0x142bc1599: or rcx, rax
    rcx = t34;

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
    rdx = v4475;

    // 0x142bc1654: sub rax, rsi
    rax = t35;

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

    // 0x142bc1871: imul rax, rsi
    rax = v5498;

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
    rax = v5519;

    // 0x142bc1919: mov rdi, r12
    rdi = v4804;

    // 0x142bc191c: xor rdi, rsi
    rdi = t36;

    // 0x142bc191f: imul rdi, rsi
    rdi = t37;

    // 0x142bc1923: mov rcx, rdi
    rcx = v5733;

    // 0x142bc1926: shr rcx, 0x3c
    rcx = t38;

    // 0x142bc192a: mov rdx, rdi
    rdx = v5733;

    // 0x142bc192d: shr rdx, 0x20
    rdx = t39;

    // 0x142bc1931: shr rdx, cl
    rdx = t40;

    // 0x142bc1938: add r14, rax
    r14 = v5696;

    // 0x142bc193b: xor rdx, rdi
    rdx = t41;

    // 0x142bc193e: imul rdx, rsi
    rdx = t42;

    // 0x142bc194c: mov rdi, r12
    rdi = v4804;

    // 0x142bc194f: xor rdi, rsi
    rdi = t43;

    // 0x142bc1952: imul rdi, rsi
    rdi = t44;

    // 0x142bc1956: mov rcx, rdi
    rcx = v5796;

    // 0x142bc1959: shr rcx, 0x3c
    rcx = t45;

    // 0x142bc195d: mov rax, rdi
    rax = v5796;

    // 0x142bc1960: shr rax, 0x20
    rax = t46;

    // 0x142bc1964: shr rax, cl
    rax = t47;

    // 0x142bc1967: xor rax, rdi
    rax = t48;

    // 0x142bc196a: imul rax, rsi
    rax = t49;

    // 0x142bc196e: xor rdx, rax
    rdx = t50;

    // 0x142bc197b: mov rdi, r12
    rdi = v4804;

    // 0x142bc197e: xor rdi, rsi
    rdi = t51;

    // 0x142bc1981: imul rdi, rsi
    rdi = t52;

    // 0x142bc1985: mov rcx, rdi
    rcx = v5854;

    // 0x142bc1988: shr rcx, 0x3c
    rcx = t53;

    // 0x142bc198c: mov r8, rdi
    r8 = v5854;

    // 0x142bc198f: shr r8, 0x20
    r8 = t54;

    // 0x142bc1993: shr r8, cl
    r8 = t55;

    // 0x142bc19a0: xor rcx, rdx
    rcx = t56;

    // 0x142bc19a3: xor r8, rdi
    r8 = t57;

    // 0x142bc19a6: imul r8, rsi
    r8 = t58;

    // 0x142bc19aa: xor r8, rax
    r8 = t59;

    // 0x142bc19b7: xor rdx, r8
    rdx = t60;

    // 0x142bc19c6: mov r9, qword ptr [rbp - 0x18]
    r9 = v3637;

    // 0x142bc19e1: imul r15, rsi
    r15 = v5945;

    // 0x142bc19e5: or rdx, rcx
    rdx = t61;

    // 0x142bc19e8: sete sil
    rsi = t62;

    // 0x142bc19f6: mov rdi, r12
    rdi = v4804;

    // 0x142bc19f9: xor rdi, rdx
    rdi = t63;

    // 0x142bc19fc: imul rdi, rdx
    rdi = t64;

    // 0x142bc1a00: mov rcx, rdi
    rcx = v5990;

    // 0x142bc1a03: shr rcx, 0x3c
    rcx = t65;

    // 0x142bc1a07: mov r8, rdi
    r8 = v5990;

    // 0x142bc1a0a: shr r8, 0x20
    r8 = t66;

    // 0x142bc1a0e: shr r8, cl
    r8 = t67;

    // 0x142bc1a11: and sil, r9b
    rsi = t68;

    // 0x142bc1a14: xor r8, rdi
    r8 = t69;

    // 0x142bc1a17: imul r8, rdx
    r8 = t70;

    // 0x142bc1a1b: xor r8, rax
    r8 = t71;

    // 0x142bc1a2d: sete dl
    rdx = t72;

    // 0x142bc1a30: mov r9, rdx
    r9 = v6061;

    // 0x142bc1a3d: mov r8, r12
    r8 = v4804;

    // 0x142bc1a40: xor r8, rdi
    r8 = t73;

    // 0x142bc1a43: imul r8, rdi
    r8 = t74;

    // 0x142bc1a47: mov rcx, r8
    rcx = v6076;

    // 0x142bc1a4a: shr rcx, 0x3c
    rcx = t75;

    // 0x142bc1a4e: mov rdx, r8
    rdx = v6076;

    // 0x142bc1a51: shr rdx, 0x20
    rdx = t76;

    // 0x142bc1a55: shr rdx, cl
    rdx = t77;

    // 0x142bc1a58: movzx ecx, sil
    rcx = t78;

    // 0x142bc1a5c: and r9d, ecx
    r9 = t79;

    // 0x142bc1a5f: xor rdx, r8
    rdx = t80;

    // 0x142bc1a62: imul rdx, rdi
    rdx = t81;

    // 0x142bc1a66: xor rdx, rax
    rdx = t82;

    // 0x142bc1a69: sub rdx, r14
    rdx = t83;

    // 0x142bc1a6c: sub rdx, r15
    rdx = t84;

    // 0x142bc1a79: mov rdi, r12
    rdi = v4804;

    // 0x142bc1a7c: xor rdi, rsi
    rdi = t85;

    // 0x142bc1a7f: imul rdi, rsi
    rdi = t86;

    // 0x142bc1a83: mov rcx, rdi
    rcx = v6162;

    // 0x142bc1a86: shr rcx, 0x3c
    rcx = t87;

    // 0x142bc1a8a: mov rax, rdi
    rax = v6162;

    // 0x142bc1a8d: shr rax, 0x20
    rax = t88;

    // 0x142bc1a91: shr rax, cl
    rax = t89;

    // 0x142bc1a9e: add r10, rdx
    r10 = t90;

    // 0x142bc1aa1: xor rax, rdi
    rax = t91;

    // 0x142bc1aa4: imul rax, rsi
    rax = t92;

    // 0x142bc1ab2: mov rsi, r12
    rsi = v4804;

    // 0x142bc1ab5: xor rsi, rdx
    rsi = t93;

    // 0x142bc1ab8: imul rsi, rdx
    rsi = t94;

    // 0x142bc1abc: mov rcx, rsi
    rcx = v6223;

    // 0x142bc1abf: shr rcx, 0x3c
    rcx = t95;

    // 0x142bc1ac3: mov r8, rsi
    r8 = v6223;

    // 0x142bc1ac6: shr r8, 0x20
    r8 = t96;

    // 0x142bc1aca: shr r8, cl
    r8 = t97;

    // 0x142bc1acd: xor r8, rsi
    r8 = t98;

    // 0x142bc1ad0: imul r8, rdx
    r8 = t99;

    // 0x142bc1ad4: xor r8, rax
    r8 = t100;

    // 0x142bc1ae1: xor rdi, r8
    rdi = t101;

    // 0x142bc1aee: mov rsi, r12
    rsi = v4804;

    // 0x142bc1af1: xor rsi, rdx
    rsi = t102;

    // 0x142bc1af4: imul rsi, rdx
    rsi = t103;

    // 0x142bc1af8: mov rcx, rsi
    rcx = v6290;

    // 0x142bc1afb: shr rcx, 0x3c
    rcx = t104;

    // 0x142bc1aff: mov r8, rsi
    r8 = v6290;

    // 0x142bc1b02: shr r8, 0x20
    r8 = t105;

    // 0x142bc1b06: shr r8, cl
    r8 = t106;

    // 0x142bc1b09: xor r8, rsi
    r8 = t107;

    // 0x142bc1b0c: imul r8, rdx
    r8 = t108;

    // 0x142bc1b10: xor r8, rax
    r8 = t109;

    // 0x142bc1b1d: xor rcx, r8
    rcx = t110;

    // 0x142bc1b20: imul r10, r9
    r10 = t111;

    // 0x142bc1b27: mov r13, qword ptr [rbp - 0x20]
    r13 = v2838;

    // 0x142bc1b2e: lea rdx, [r15 + r10]
    rdx = t112;

    // 0x142bc1b32: add rdx, r14
    rdx = t113;

    // 0x142bc1b3f: sub rsi, rdx
    rsi = t114;

    // 0x142bc1b4e: or rcx, rdi
    rcx = t115;

    // 0x142bc1b51: sete bl
    rbx = t116;

    // 0x142bc1b5e: mov r8, r12
    r8 = v4804;

    // 0x142bc1b61: xor r8, rdi
    r8 = t117;

    // 0x142bc1b64: imul r8, rdi
    r8 = t118;

    // 0x142bc1b68: mov rcx, r8
    rcx = v6418;

    // 0x142bc1b6b: shr rcx, 0x3c
    rcx = t119;

    // 0x142bc1b6f: mov r11, r8
    r11 = v6418;

    // 0x142bc1b72: shr r11, 0x20
    r11 = t120;

    // 0x142bc1b76: shr r11, cl
    r11 = t121;

    // 0x142bc1b7c: xor r11, r8
    r11 = t122;

    // 0x142bc1b7f: imul r11, rdi
    r11 = t123;

    // 0x142bc1b83: xor r11, rax
    r11 = t124;

    // 0x142bc1b95: sete dil
    rdi = t125;

    // 0x142bc1b99: mov r11, rdi
    r11 = v6489;

    // 0x142bc1ba6: xor r12, rdi
    r12 = t126;

    // 0x142bc1ba9: imul r12, rdi
    r12 = t127;

    // 0x142bc1bad: mov rcx, r12
    rcx = v6502;

    // 0x142bc1bb0: shr rcx, 0x3c
    rcx = t128;

    // 0x142bc1bb4: mov r8, r12
    r8 = v6502;

    // 0x142bc1bb7: shr r8, 0x20
    r8 = t129;

    // 0x142bc1bbb: shr r8, cl
    r8 = t130;

    // 0x142bc1bc4: xor r8, r12
    r8 = t131;

    // 0x142bc1bc7: imul r8, rdi
    r8 = t132;

    // 0x142bc1bcb: xor r8, rax
    r8 = t133;

    // 0x142bc1bd5: mov rax, r8
    rax = v6551;

    // 0x142bc1bd8: sub rax, r14
    rax = t134;

    // 0x142bc1bdb: sub rax, r15
    rax = t135;

    // 0x142bc1bde: sub rax, r10
    rax = t136;

    // 0x142bc1be1: sub rax, rsi
    rax = v6587;

    // 0x142bc1bee: add rcx, rax
    rcx = t137;

    // 0x142bc1bf1: add rdx, qword ptr [rbp - 0x90]
    rdx = t138;

    // 0x142bc1bf8: add rdx, rsi
    rdx = v6613;

    // 0x142bc1c05: add rax, rdx
    rax = t139;

    // 0x142bc1c0c: add rax, rcx
    rax = v6631;

    // 0x142bc1c1e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5660;

    // 0x142bc1c2c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4724;

    // 0x142bc1c30: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4778;

    // 0x142bc1c37: sub rdi, r8
    rdi = t140;

    // 0x142bc1c44: or eax, r9d
    rax = t79;

    // 0x142bc1c47: imul rax, rdi
    rax = t141;

    // 0x142bc1c4b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x142bc1c55: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4853;

    // 0x142bc1c5c: sub rdx, r8
    rdx = t142;

    // 0x142bc1c5f: lea rcx, [rax + r8]
    rcx = t143;

    // 0x142bc1c63: sub rdx, rax
    rdx = t144;

    // 0x142bc1c66: sub rdi, rax
    rdi = t145;

    // 0x142bc1c69: mov r15, qword ptr [rbp - 0x38]
    r15 = v6381;

    // 0x142bc1c71: add rcx, rdx
    rcx = v6763;

    // 0x142bc1c74: mov rax, rdi
    rax = v6773;

    // 0x142bc1c77: sub rax, rdx
    rax = v6795;

    // 0x142bc1c82: add rax, rcx
    rax = v6787;

    // 0x142bc1c89: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4737;

    // 0x142bc1c8d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4791;

    // 0x142bc1c94: sub rcx, rdx
    rcx = t146;

    // 0x142bc1c97: mov al, byte ptr [rbp - 0x68]
    rax = t147;

    // 0x142bc1c9a: or al, r14b
    rax = t148;

    // 0x142bc1ca3: or rdi, r11
    rdi = v6862;

    // 0x142bc1caa: mov rax, rcx
    rax = v6843;

    // 0x142bc1cad: imul rax, rdi
    rax = v6887;

    // 0x142bc1cb1: add rax, rdx
    rax = t149;

    // 0x142bc1cbc: or r14, qword ptr [rbp - 0x98]
    r14 = v3518;

    // 0x142bc1cd0: mov r13, qword ptr [rbp - 0x30]
    r13 = v4548;

    // 0x142bc1cd4: imul rax, r13
    rax = t150;

    // 0x142bc1cd8: or r14, qword ptr [rbp - 0x48]
    r14 = v5953;

    // 0x142bc1cdc: or r14, rsi
    r14 = v6941;

    // 0x142bc1cdf: or r14, r9
    r14 = t151;

    // 0x142bc1ce2: mov rbx, r14
    rbx = v6955;

    // 0x142bc1ce5: imul rbx, r13
    rbx = t152;

    // 0x142bc1cf3: mov r10, rbx
    r10 = v6964;

    // 0x142bc1cf6: imul r10, rcx
    r10 = t153;

    // 0x142bc1cfa: add r10, rax
    r10 = t154;

    // 0x142bc1d01: imul rdx, r13
    rdx = t155;

    // 0x142bc1d05: mov rax, qword ptr [rbp - 0xd0]
    rax = v4823;

    // 0x142bc1d15: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4838;

    // 0x142bc1d29: mov rcx, r8
    rcx = v7003;

    // 0x142bc1d48: or r12, rdi
    r12 = v7061;

    // 0x142bc1d7b: imul rbx, rax
    rbx = t156;

    // 0x142bc1d8c: add rdx, rbx
    rdx = t157;

    // 0x142bc1d8f: add rdx, r12
    rdx = v7159;

    // 0x142bc1d96: add rdx, r11
    rdx = v7167;

    // 0x142bc1d99: mov rax, r13
    rax = v6935;

    // 0x142bc1da6: imul rax, rcx
    rax = t158;

    // 0x142bc1daa: add rax, rbx
    rax = t159;

    // 0x142bc1db1: add r10, rdx
    r10 = v6976;

    // 0x142bc1db4: sub rax, rdx
    rax = v7198;

    // 0x142bc1dbc: add rax, r10
    rax = v7210;

    // 0x142bc1dc3: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x142bc1dcb: mov rcx, rax
    rcx = v7258;

    // 0x142bc1dce: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4752;

    // 0x142bc1dd2: mov rax, rdx
    rax = v7268;

    // 0x142bc1dd5: and rax, 0xffffffffffffff00
    rax = t160;

    // 0x142bc1dde: or rcx, rax
    rcx = t161;

    // 0x142bc1deb: imul rax, rcx
    rax = t162;

    // 0x142bc1def: mov rdi, rax
    rdi = v7290;

    // 0x142bc1dfc: imul rbx, rcx
    rbx = t163;

    // 0x142bc1e00: mov r13, qword ptr [rbp - 0x58]
    r13 = v4853;

    // 0x142bc1e07: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4765;

    // 0x142bc1e0e: or ecx, r11d
    rcx = t164;

    // 0x142bc1e11: lea r10d, [r11 + r13]
    r10 = t165;

    // 0x142bc1e15: mov esi, r10d
    rsi = t165;

    // 0x142bc1e1b: mov rax, rdx
    rax = v7268;

    // 0x142bc1e1e: add rax, rbx
    rax = t166;

    // 0x142bc1e25: imul r14, rax
    r14 = t167;

    // 0x142bc1e29: add rdi, r14
    rdi = t168;

    // 0x142bc1e30: mov ecx, r11d
    rcx = t169;

    // 0x142bc1e38: and ecx, eax
    rcx = t170;

    // 0x142bc1e3a: and esi, eax
    rsi = t171;

    // 0x142bc1e45: mov r15, r13
    r15 = v7302;

    // 0x142bc1e4c: mov rdx, r11
    rdx = v7306;

    // 0x142bc1e4f: shr rdx, 0x17
    rdx = t172;

    // 0x142bc1e53: mov edi, edx
    rdi = t173;

    // 0x142bc1e55: and edi, r8d
    rdi = t174;

    // 0x142bc1e58: lea eax, [r15 + rdx]
    rax = t175;

    // 0x142bc1e5c: or edx, r15d
    rdx = t176;

    // 0x142bc1e6e: seta r9b
    r9 = t177;

    // 0x142bc1e72: add eax, r12d
    rax = t175;

    // 0x142bc1e75: mov ecx, eax
    rcx = t175;

    // 0x142bc1e77: and ecx, r8d
    rcx = t178;

    // 0x142bc1e7c: sub eax, r9d
    rax = t179;

    // 0x142bc1e7f: and r8d, eax
    r8 = t180;

    // 0x142bc1e82: shl rax, 0x17
    rax = t181;

    // 0x142bc1e86: or r10, rax
    r10 = v7520;

    // 0x142bc1e8d: shr r11, 0x2e
    r11 = t182;

    // 0x142bc1e94: or eax, r11d
    rax = t183;

    // 0x142bc1eb9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4691;

    // 0x142bc1ec0: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4940;

    // 0x142bc1ecb: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x142bc1ed2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6643;

    // 0x142bc1eda: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6820;

    // 0x142bc1ee3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6893;

    // 0x142bc1eec: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7230;

    // 0x142bc1ef8: seta sil
    rsi = t184;

    // 0x142bc1efc: add edx, r9d
    rdx = t185;

    // 0x142bc1eff: neg edx
    rdx = t186;

    // 0x142bc1f09: sete cl
    rcx = t187;

    // 0x142bc1f0c: and ecx, r9d
    rcx = t188;

    // 0x142bc1f0f: or ecx, esi
    rcx = t189;

    // 0x142bc1f11: add ecx, eax
    rcx = t190;

    // 0x142bc1f13: add r13d, r11d
    r13 = t191;

    // 0x142bc1f16: add r13d, edi
    r13 = t191;

    // 0x142bc1f19: sub r13d, ecx
    r13 = t192;

    // 0x142bc1f26: and r10, rax
    r10 = t193;

    // 0x142bc1f29: sub rbx, r14
    rbx = t194;

    // 0x142bc1f2c: add rbx, r10
    rbx = t195;

    // 0x142bc1f2f: shl r13, 0x2e
    r13 = t196;

    // 0x142bc1f33: add rbx, r13
    rbx = t197;

    // 0x142bc1f36: mov rax, qword ptr [rbp - 0x10]
    rax = v7331;

    // 0x142bc1f3a: sub rax, r14
    rax = t198;

    // 0x142bc1f3d: mov r11, qword ptr [rbp - 0x38]
    r11 = v6381;

    // 0x142bc1f45: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7354;

    // 0x142bc1f49: add rcx, rbx
    rcx = v7831;

    // 0x142bc1f4c: sub rax, rbx
    rax = v7817;

    // 0x142bc1f4f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6533;

    // 0x142bc1f57: add rax, rcx
    rax = v7833;

    // 0x142bc1f62: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2840;

    // 0x142bc1f66: mov rax, rsi
    rax = v7874;

    // 0x142bc1f7a: mov rax, qword ptr [rbp - 0x108]
    rax = v4205;

    // 0x142bc1f81: sub rcx, rax
    rcx = t199;

    // 0x142bc1f84: mov r9, qword ptr [rbp - 0x50]
    r9 = v5506;

    // 0x142bc1f88: imul rcx, r9
    rcx = v7888;

    // 0x142bc1f8c: add rax, rcx
    rax = t200;

    // 0x142bc1f8f: sub rsi, rax
    rsi = t201;

    // 0x142bc1f92: mov r8, rax
    r8 = v7902;

    // 0x142bc1f95: mov rdx, rsi
    rdx = v7910;

    // 0x142bc1f98: mov r15, qword ptr [rbp - 0x40]
    r15 = v5660;

    // 0x142bc1fa0: add rcx, rdx
    rcx = v7898;

    // 0x142bc1fa3: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4454;

    // 0x142bc1faa: sub rdi, rcx
    rdi = t202;

    // 0x142bc1fad: mov r10, qword ptr [rbp - 0x48]
    r10 = v5953;

    // 0x142bc1fb1: imul rdi, r10
    rdi = v7938;

    // 0x142bc1fb5: lea rax, [rdx + rdi]
    rax = v7948;

    // 0x142bc1fb9: mov rcx, rdi
    rcx = v7948;

    // 0x142bc1fbc: sub rsi, rax
    rsi = t203;

    // 0x142bc1fbf: add rax, r8
    rax = t204;

    // 0x142bc1fc2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3346;

    // 0x142bc1fc9: sub rdi, r8
    rdi = t205;

    // 0x142bc1fcc: sub rdi, rdx
    rdi = v7974;

    // 0x142bc1fcf: sub rdi, rcx
    rdi = t206;

    // 0x142bc1fd2: mov rcx, rsi
    rcx = v7956;

    // 0x142bc1fd5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6110;

    // 0x142bc1fdc: imul rcx, r14
    rcx = t207;

    // 0x142bc1fe0: add rax, rcx
    rax = t208;

    // 0x142bc1fe3: sub rdi, rcx
    rdi = t209;

    // 0x142bc1fe6: sub rsi, rcx
    rsi = t210;

    // 0x142bc1fed: add rax, rdi
    rax = v8006;

    // 0x142bc1ff0: mov rcx, rsi
    rcx = v8022;

    // 0x142bc1ff3: sub rcx, rdi
    rcx = v8042;

    // 0x142bc1ffa: add rcx, rax
    rcx = v8034;

    // 0x142bc2005: mov rax, qword ptr [rbp - 0x100]
    rax = v4806;

    // 0x142bc200c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4868;

    // 0x142bc2010: sub rax, rcx
    rax = v8075;

    // 0x142bc2013: imul rax, qword ptr [rbp - 0x68]
    rax = v8079;

    // 0x142bc2018: add rax, rcx
    rax = v8087;

    // 0x142bc202d: add rax, qword ptr [rbp - 0xb8]
    rax = t211;

    // 0x142bc2049: add rcx, rax
    rcx = v8122;

    // 0x142bc205e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5316;

    // 0x142bc2081: add rdx, rax
    rdx = v8167;

    // 0x142bc2084: imul rdx, r9
    rdx = v8169;

    // 0x142bc209c: sub rax, rsi
    rax = v8181;

    // 0x142bc20ac: imul rdi, r10
    rdi = v8213;

    // 0x142bc20c0: imul r8, r14
    r8 = t212;

    // 0x142bc20c4: sub rax, r8
    rax = t213;

    // 0x142bc20d1: add r9, rax
    r9 = t214;

    // 0x142bc20d8: sub rax, r9
    rax = v8247;

    // 0x142bc20e5: add r10, rax
    r10 = t215;

    // 0x142bc20ec: add rcx, qword ptr [rbp - 0xa0]
    rcx = v3293;

    // 0x142bc20f6: add rcx, rsi
    rcx = v8299;

    // 0x142bc20fc: add rcx, r8
    rcx = t216;

    // 0x142bc20ff: add rcx, r9
    rcx = v8323;

    // 0x142bc2102: add rcx, r10
    rcx = v8331;

    // 0x142bc210f: add rax, rcx
    rax = t217;

    // 0x142bc2112: add rax, qword ptr [rbp - 0x20]
    rax = t218;

    // 0x142bc211d: pop rbp
    rbp = v2057;

    // 0x140426c45: mov rsp, r12
    rsp = v7634;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7649;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7662;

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
    rsi = v7675;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7855;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8056;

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
    rdx = v8091;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140426c55: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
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
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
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
    *(uint8_t*)0x7fff001feecf = t240;
    *(uint8_t*)0x7fff001feece = t241;
    *(uint8_t*)0x7fff001feecd = t242;
    *(uint8_t*)0x7fff001feecc = t243;
    *(uint8_t*)0x7fff001feecb = t244;
    *(uint8_t*)0x7fff001feeca = t245;
    *(uint8_t*)0x7fff001feec9 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t261;
    *(uint8_t*)0x7fff001fef3e = t262;
    *(uint8_t*)0x7fff001fef3d = t263;
    *(uint8_t*)0x7fff001fef3c = t264;
    *(uint8_t*)0x7fff001fef3b = t265;
    *(uint8_t*)0x7fff001fef3a = t266;
    *(uint8_t*)0x7fff001fef39 = t267;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t289;
    *(uint8_t*)0x7fff001fef9e = t290;
    *(uint8_t*)0x7fff001fef9d = t291;
    *(uint8_t*)0x7fff001fef9c = t292;
    *(uint8_t*)0x7fff001fef9b = t293;
    *(uint8_t*)0x7fff001fef9a = t294;
    *(uint8_t*)0x7fff001fef99 = t295;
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
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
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

    // 0x14047efc9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428392d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428392e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bc101d: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bc1030: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142bc1046: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb5e4c17738e9017;

    // 0x142bc105a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeb5e4c17738e9018;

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
    *(bytes<0>*)<sym> = 0x151a024af8d2efc3;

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
    *(bytes<0>*)<sym> = 0x151a024af8d2efc4;

    // 0x142bc1272: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142bc1279: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3559;

    // 0x142bc12a5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58a970ecee4ac9f;

    // 0x142bc12a8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142bc12b8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x58a970ecee4aca0;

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
    *(uint8_t*)0x7fff001fee07 = t303;
    *(uint8_t*)0x7fff001fee06 = t304;
    *(uint8_t*)0x7fff001fee05 = t305;
    *(uint8_t*)0x7fff001fee04 = t306;
    *(uint8_t*)0x7fff001fee03 = t307;
    *(uint8_t*)0x7fff001fee02 = t308;
    *(uint8_t*)0x7fff001fee01 = t309;
    *(uint64_t*)0x7fff001fee00 = v3986;

    // 0x142bc13e7: cmp r8, r14
    *(bytes<0>*)<sym> = v3841;

    // 0x142bc13f9: cmp r9, r14
    *(bytes<0>*)<sym> = v3959;

    // 0x142bc1418: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v4145;

    // 0x142bc141c: adc ebx, r11d
    *(bytes<0>*)<sym> = t310;

    // 0x142bc142e: cmp rax, rdi
    *(bytes<0>*)<sym> = t311;

    // 0x142bc1431: sbb ebx, r9d
    *(bytes<0>*)<sym> = t312;

    // 0x142bc14ca: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc14d3: cmp r8, rdi
    *(bytes<0>*)<sym> = v4343;

    // 0x142bc14eb: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t313;
    *(uint8_t*)0x7fff001fed2e = t314;
    *(uint8_t*)0x7fff001fed2d = t315;
    *(uint8_t*)0x7fff001fed2c = t316;
    *(uint8_t*)0x7fff001fed2b = t317;
    *(uint8_t*)0x7fff001fed2a = t318;
    *(uint8_t*)0x7fff001fed29 = t319;
    *(uint64_t*)0x7fff001fed28 = v4205;

    // 0x142bc14f8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t320;
    *(uint8_t*)0x7fff001fed26 = t321;
    *(uint8_t*)0x7fff001fed25 = t322;
    *(uint8_t*)0x7fff001fed24 = t323;
    *(uint8_t*)0x7fff001fed23 = t324;
    *(uint8_t*)0x7fff001fed22 = t325;
    *(uint8_t*)0x7fff001fed21 = t326;
    *(uint64_t*)0x7fff001fed20 = v4454;

    // 0x142bc1550: mov edx, edi
    *(bytes<0>*)<sym> = t327;

    // 0x142bc1552: and edx, ecx
    *(bytes<0>*)<sym> = t328;

    // 0x142bc1554: lea eax, [rdi + 0x28]
    *(bytes<0>*)<sym> = t329;

    // 0x142bc1557: and eax, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x142bc155f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v4548;

    // 0x142bc1567: mov edi, esi
    *(bytes<0>*)<sym> = t338;

    // 0x142bc1569: and edi, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x142bc156b: cmp eax, edx
    *(bytes<0>*)<sym> = t340;

    // 0x142bc156d: adc esi, 0
    *(bytes<0>*)<sym> = t341;

    // 0x142bc1570: and ecx, esi
    *(bytes<0>*)<sym> = t342;

    // 0x142bc1580: cmp ecx, edi
    *(bytes<0>*)<sym> = t343;

    // 0x142bc1592: movzx eax, dl
    *(bytes<0>*)<sym> = t344;
    *(bytes<0>*)<sym> = t345;

    // 0x142bc159f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t346;
    *(uint8_t*)0x7fff001fed3e = t347;
    *(uint8_t*)0x7fff001fed3d = t348;
    *(uint8_t*)0x7fff001fed3c = t349;
    *(uint8_t*)0x7fff001fed3b = t350;
    *(uint8_t*)0x7fff001fed3a = t351;
    *(uint8_t*)0x7fff001fed39 = t352;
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
    *(uint8_t*)0x7fff001fedc7 = t353;
    *(uint8_t*)0x7fff001fedc6 = t354;
    *(uint8_t*)0x7fff001fedc5 = t355;
    *(uint8_t*)0x7fff001fedc4 = t356;
    *(uint8_t*)0x7fff001fedc3 = t357;
    *(uint8_t*)0x7fff001fedc2 = t358;
    *(uint8_t*)0x7fff001fedc1 = t359;
    *(uint64_t*)0x7fff001fedc0 = v4724;

    // 0x142bc15bc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t360;
    *(uint8_t*)0x7fff001fedbe = t361;
    *(uint8_t*)0x7fff001fedbd = t362;
    *(uint8_t*)0x7fff001fedbc = t363;
    *(uint8_t*)0x7fff001fedbb = t364;
    *(uint8_t*)0x7fff001fedba = t365;
    *(uint8_t*)0x7fff001fedb9 = t366;
    *(uint64_t*)0x7fff001fedb8 = v4737;

    // 0x142bc15cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
    *(uint64_t*)0x7fff001fee20 = v4752;

    // 0x142bc15d6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t374;
    *(uint8_t*)0x7fff001fed4e = t375;
    *(uint8_t*)0x7fff001fed4d = t376;
    *(uint8_t*)0x7fff001fed4c = t377;
    *(uint8_t*)0x7fff001fed4b = t378;
    *(uint8_t*)0x7fff001fed4a = t379;
    *(uint8_t*)0x7fff001fed49 = t380;
    *(uint64_t*)0x7fff001fed48 = v4765;

    // 0x142bc15e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t381;
    *(uint8_t*)0x7fff001fed76 = t382;
    *(uint8_t*)0x7fff001fed75 = t383;
    *(uint8_t*)0x7fff001fed74 = t384;
    *(uint8_t*)0x7fff001fed73 = t385;
    *(uint8_t*)0x7fff001fed72 = t386;
    *(uint8_t*)0x7fff001fed71 = t387;
    *(uint64_t*)0x7fff001fed70 = v4778;

    // 0x142bc15f2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t388;
    *(uint8_t*)0x7fff001fed6e = t389;
    *(uint8_t*)0x7fff001fed6d = t390;
    *(uint8_t*)0x7fff001fed6c = t391;
    *(uint8_t*)0x7fff001fed6b = t392;
    *(uint8_t*)0x7fff001fed6a = t393;
    *(uint8_t*)0x7fff001fed69 = t394;
    *(uint64_t*)0x7fff001fed68 = v4791;

    // 0x142bc1607: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t395;
    *(uint8_t*)0x7fff001fed36 = t396;
    *(uint8_t*)0x7fff001fed35 = t397;
    *(uint8_t*)0x7fff001fed34 = t398;
    *(uint8_t*)0x7fff001fed33 = t399;
    *(uint8_t*)0x7fff001fed32 = t400;
    *(uint8_t*)0x7fff001fed31 = t401;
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
    *(uint8_t*)0x7fff001fed47 = t402;
    *(uint8_t*)0x7fff001fed46 = t403;
    *(uint8_t*)0x7fff001fed45 = t404;
    *(uint8_t*)0x7fff001fed44 = t405;
    *(uint8_t*)0x7fff001fed43 = t406;
    *(uint8_t*)0x7fff001fed42 = t407;
    *(uint8_t*)0x7fff001fed41 = t408;
    *(uint64_t*)0x7fff001fed40 = v4940;

    // 0x142bc1785: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x53049640c50bd5e3;

    // 0x142bc17c1: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x7fff001ff00f = t409;
    *(uint8_t*)0x7fff001ff00e = t410;
    *(uint8_t*)0x7fff001ff00d = t411;
    *(uint8_t*)0x7fff001ff00c = t412;
    *(uint8_t*)0x7fff001ff00b = t413;
    *(uint8_t*)0x7fff001ff00a = t414;
    *(uint8_t*)0x7fff001ff009 = t415;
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
    *(uint8_t*)0x7fff001fee2f = 0x58;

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
    *(bytes<0>*)<sym> = t416;

    // 0x142bc1a58: movzx ecx, sil
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x142bc1a5c: and r9d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x142bc1b46: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6381;

    // 0x142bc1b92: cmp r11, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x142bc1bce: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t421;
    *(uint8_t*)0x7fff001fed7e = t422;
    *(uint8_t*)0x7fff001fed7d = t423;
    *(uint8_t*)0x7fff001fed7c = t424;
    *(uint8_t*)0x7fff001fed7b = t425;
    *(uint8_t*)0x7fff001fed7a = t426;
    *(uint8_t*)0x7fff001fed79 = t427;
    *(uint64_t*)0x7fff001fed78 = v6551;

    // 0x142bc1c0f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t428;
    *(uint8_t*)0x7fff001fee16 = t429;
    *(uint8_t*)0x7fff001fee15 = t430;
    *(uint8_t*)0x7fff001fee14 = t431;
    *(uint8_t*)0x7fff001fee13 = t432;
    *(uint8_t*)0x7fff001fee12 = t433;
    *(uint8_t*)0x7fff001fee11 = t434;
    *(uint64_t*)0x7fff001fee10 = v6643;

    // 0x142bc1c3d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t435;
    *(uint8_t*)0x7fff001fed86 = t436;
    *(uint8_t*)0x7fff001fed85 = t437;
    *(uint8_t*)0x7fff001fed84 = t438;
    *(uint8_t*)0x7fff001fed83 = t439;
    *(uint8_t*)0x7fff001fed82 = t440;
    *(uint8_t*)0x7fff001fed81 = t441;
    *(uint64_t*)0x7fff001fed80 = v6110;

    // 0x142bc1c7a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6533;

    // 0x142bc1c85: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t442;
    *(uint8_t*)0x7fff001fedc6 = t443;
    *(uint8_t*)0x7fff001fedc5 = t444;
    *(uint8_t*)0x7fff001fedc4 = t445;
    *(uint8_t*)0x7fff001fedc3 = t446;
    *(uint8_t*)0x7fff001fedc2 = t447;
    *(uint8_t*)0x7fff001fedc1 = t448;
    *(uint64_t*)0x7fff001fedc0 = v6820;

    // 0x142bc1ca6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6869;

    // 0x142bc1cb4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t449;
    *(uint8_t*)0x7fff001fedbe = t450;
    *(uint8_t*)0x7fff001fedbd = t451;
    *(uint8_t*)0x7fff001fedbc = t452;
    *(uint8_t*)0x7fff001fedbb = t453;
    *(uint8_t*)0x7fff001fedba = t454;
    *(uint8_t*)0x7fff001fedb9 = t455;
    *(uint64_t*)0x7fff001fedb8 = v6893;

    // 0x142bc1d35: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1d54: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1d5e: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1dbf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t456;
    *(uint8_t*)0x7fff001fee06 = t457;
    *(uint8_t*)0x7fff001fee05 = t458;
    *(uint8_t*)0x7fff001fee04 = t459;
    *(uint8_t*)0x7fff001fee03 = t460;
    *(uint8_t*)0x7fff001fee02 = t461;
    *(uint8_t*)0x7fff001fee01 = t462;
    *(uint64_t*)0x7fff001fee00 = v7230;

    // 0x142bc1e0e: or ecx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x142bc1e11: lea r10d, [r11 + r13]
    *(bytes<0>*)<sym> = t463;

    // 0x142bc1e21: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v7331;

    // 0x142bc1e2c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t471;
    *(uint8_t*)0x7fff001fee0e = t472;
    *(uint8_t*)0x7fff001fee0d = t473;
    *(uint8_t*)0x7fff001fee0c = t474;
    *(uint8_t*)0x7fff001fee0b = t475;
    *(uint8_t*)0x7fff001fee0a = t476;
    *(uint8_t*)0x7fff001fee09 = t477;
    *(uint64_t*)0x7fff001fee08 = v7354;

    // 0x142bc1e30: mov ecx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x142bc1e38: and ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x142bc1e3a: and esi, eax
    *(bytes<0>*)<sym> = t479;

    // 0x142bc1e53: mov edi, edx
    *(bytes<0>*)<sym> = t480;

    // 0x142bc1e55: and edi, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x142bc1e58: lea eax, [r15 + rdx]
    *(bytes<0>*)<sym> = t480;

    // 0x142bc1e5c: or edx, r15d
    *(bytes<0>*)<sym> = t480;

    // 0x142bc1e62: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1e6b: cmp r10d, esi
    *(bytes<0>*)<sym> = t482;

    // 0x142bc1e77: and ecx, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x142bc1e7c: sub eax, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x142bc1e7f: and r8d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x142bc1e94: or eax, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x142bc1e99: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1ea4: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bc1eb6: cmp r8d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x142bc1ed6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t488;
    *(uint8_t*)0x7fff001fee46 = t489;
    *(uint8_t*)0x7fff001fee45 = t490;
    *(uint8_t*)0x7fff001fee44 = t491;
    *(uint8_t*)0x7fff001fee43 = t492;
    *(uint8_t*)0x7fff001fee42 = t493;
    *(uint8_t*)0x7fff001fee41 = t494;
    *(uint64_t*)0x7fff001fee40 = v7636;

    // 0x142bc1ede: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t495;
    *(uint8_t*)0x7fff001fee4e = t496;
    *(uint8_t*)0x7fff001fee4d = t497;
    *(uint8_t*)0x7fff001fee4c = t498;
    *(uint8_t*)0x7fff001fee4b = t499;
    *(uint8_t*)0x7fff001fee4a = t500;
    *(uint8_t*)0x7fff001fee49 = t501;
    *(uint64_t*)0x7fff001fee48 = v7649;

    // 0x142bc1ee7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t502;
    *(uint8_t*)0x7fff001fee76 = t503;
    *(uint8_t*)0x7fff001fee75 = t504;
    *(uint8_t*)0x7fff001fee74 = t505;
    *(uint8_t*)0x7fff001fee73 = t506;
    *(uint8_t*)0x7fff001fee72 = t507;
    *(uint8_t*)0x7fff001fee71 = t508;
    *(uint64_t*)0x7fff001fee70 = v7662;

    // 0x142bc1ef0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t509;
    *(uint8_t*)0x7fff001feece = t510;
    *(uint8_t*)0x7fff001feecd = t511;
    *(uint8_t*)0x7fff001feecc = t512;
    *(uint8_t*)0x7fff001feecb = t513;
    *(uint8_t*)0x7fff001feeca = t514;
    *(uint8_t*)0x7fff001feec9 = t515;
    *(uint64_t*)0x7fff001feec8 = v7675;

    // 0x142bc1efc: add edx, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x142bc1eff: neg edx
    *(bytes<0>*)<sym> = t517;

    // 0x142bc1f03: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t518;

    // 0x142bc1f0c: and ecx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x142bc1f0f: or ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x142bc1f11: add ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x142bc1f13: add r13d, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x142bc1f19: sub r13d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x142bc1f5a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v7855;

    // 0x142bc1ffd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v8056;

    // 0x142bc201b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t537;
    *(uint8_t*)0x7fff001fefb6 = t538;
    *(uint8_t*)0x7fff001fefb5 = t539;
    *(uint8_t*)0x7fff001fefb4 = t540;
    *(uint8_t*)0x7fff001fefb3 = t541;
    *(uint8_t*)0x7fff001fefb2 = t542;
    *(uint8_t*)0x7fff001fefb1 = t543;
    *(uint64_t*)0x7fff001fefb0 = v8091;

    // 0x142bc204c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x60;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0x3d;
    *(uint8_t*)0x7fff001fefdc = 0xc1;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x32;
    *(uint8_t*)0x7fff001fefd9 = 0xcb;
    *(uint64_t*)0x7fff001fefd8 = v8134;

    // 0x140426c48: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x140426c4d;

    // 0x140426c55: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x140426c59;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t544;
    *(uint8_t*)0xe5ed4c0f957340ae = t544;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t545;
    *(uint8_t*)0xe5ed4c0f957340ae = t545;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t546;
    *(uint8_t*)0xe5ed4c0f957340ae = t546;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t547;
    *(uint8_t*)0xe5ed4c0f957340ae = t547;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t548;
    *(uint8_t*)0xe5ed4c0f957340ae = t548;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t549;
    *(uint8_t*)0xe5ed4c0f957340ae = t549;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t550;
    *(uint8_t*)0xe5ed4c0f957340ae = t550;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t551;
    *(uint8_t*)0xe5ed4c0f957340ae = t551;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t552;
    *(uint8_t*)0xe5ed4c0f957340ae = t552;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t553;
    *(uint8_t*)0xe5ed4c0f957340ae = t553;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t554;
    *(uint8_t*)0xe5ed4c0f957340ae = t554;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t555;
    *(uint8_t*)0xe5ed4c0f957340ae = t555;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t556;
    *(uint8_t*)0xe5ed4c0f957340ae = t556;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t557;
    *(uint8_t*)0xe5ed4c0f957340ae = t557;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t558;
    *(uint8_t*)0xe5ed4c0f957340ae = t558;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t559;
    *(uint8_t*)0xe5ed4c0f957340ae = t559;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t560;
    *(uint8_t*)0xe5ed4c0f957340ae = t560;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t561;
    *(uint8_t*)0xe5ed4c0f957340ae = t561;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t562;
    *(uint8_t*)0xe5ed4c0f957340ae = t562;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t563;
    *(uint8_t*)0xe5ed4c0f957340ae = t563;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t564;
    *(uint8_t*)0xe5ed4c0f957340ae = t564;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t565;
    *(uint8_t*)0xe5ed4c0f957340ae = t565;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t566;
    *(uint8_t*)0xe5ed4c0f957340ae = t566;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t567;
    *(uint8_t*)0xe5ed4c0f957340ae = t567;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t568;
    *(uint8_t*)0xe5ed4c0f957340ae = t568;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t569;
    *(uint8_t*)0xe5ed4c0f957340ae = t569;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t570;
    *(uint8_t*)0xe5ed4c0f957340ae = t570;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t571;
    *(uint8_t*)0xe5ed4c0f957340ae = t571;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t572;
    *(uint8_t*)0xe5ed4c0f957340ae = t572;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t573;
    *(uint8_t*)0xe5ed4c0f957340ae = t573;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t574;
    *(uint8_t*)0xe5ed4c0f957340ae = t574;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t575;
    *(uint8_t*)0xe5ed4c0f957340ae = t575;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t576;
    *(uint8_t*)0xe5ed4c0f957340ae = t576;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t577;
    *(uint8_t*)0xe5ed4c0f957340ae = t577;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t578;
    *(uint8_t*)0xe5ed4c0f957340ae = t578;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t579;
    *(uint8_t*)0xe5ed4c0f957340ae = t579;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t580;
    *(uint8_t*)0xe5ed4c0f957340ae = t580;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t581;
    *(uint8_t*)0xe5ed4c0f957340ae = t581;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t582;
    *(uint8_t*)0xe5ed4c0f957340ae = t582;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t583;
    *(uint8_t*)0xe5ed4c0f957340ae = t583;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t584;
    *(uint8_t*)0xe5ed4c0f957340ae = t584;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t585;
    *(uint8_t*)0xe5ed4c0f957340ae = t585;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t586;
    *(uint8_t*)0xe5ed4c0f957340ae = t586;
```
