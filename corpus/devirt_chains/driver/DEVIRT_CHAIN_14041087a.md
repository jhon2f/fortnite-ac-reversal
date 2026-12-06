# Devirtualized pseudocode — chain driver_14041087a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041087a` |
| seed | `0x53c09ebcd02eae77` |
| insns_emulated | `3642` |
| expected_insns | `922` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x221f21ff83def2ed` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 910 |
| raw mem_writes | 6452 |
| stmts after lifting | 2232 |
| constant-only writes before fold | 1232 |
| constant-only writes after fold  | 1232 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 590 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x4b583bfe24c76d45
   rcx = 0x10
   rdx = 0x7fff001fefc0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0x221f21ff83def2ef
```

## CSE common sub-expressions

```
    t1 = (v3415 + v3396)
    t2 = (v3475 + v3456)
    t3 = (v3935 ^ v3933)
    t4 = (v3937 * v3933)
    t5 = (v3948 >> 0x3c)
    t6 = (v3957 >> 0x20)
    t7 = (v3959 >> (zext<64>(extract<7:0>(v3950)) & 0x3f))
    t8 = (v3966 ^ v3944)
    t9 = (v3996 * v3933)
   t10 = (v4009 ^ v4007)
   t11 = (v4011 * v4007)
   t12 = (v4022 >> 0x3c)
   t13 = (v4031 >> 0x20)
   t14 = (v4033 >> (zext<64>(extract<7:0>(v4024)) & 0x3f))
   t15 = (v4040 ^ v4018)
   t16 = (v4047 * v4007)
   t17 = (v4003 ^ v4054)
   t18 = (v4067 ^ v4065)
   t19 = (v4069 * v4065)
   t20 = (v4080 >> 0x3c)
   t21 = (v4089 >> 0x20)
   t22 = (v4091 >> (zext<64>(extract<7:0>(v4082)) & 0x3f))
   t23 = (v4105 + v4058)
   t24 = (v4098 ^ v4076)
   t25 = (v4115 * v4065)
   t26 = (v4122 ^ v4054)
   t27 = (v4135 ^ v4133)
   t28 = (v4148 * v4133)
   t29 = (v4159 >> 0x3c)
   t30 = (v4168 >> 0x20)
   t31 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t32 = (v4184 ^ v4126)
   t33 = (v4177 ^ v4155)
   t34 = (v4193 * v4133)
   t35 = (v4200 ^ v4054)
   t36 = (v4211 ^ v4204)
   t37 = (v4213 | v4186)
   t38 = concat(0x0, ((v4249 == 1) ? 0x1 : 0x0))
   t39 = (v4255 ^ v4253)
   t40 = (v4257 * v4253)
   t41 = (v4268 >> 0x3c)
   t42 = (v4277 >> 0x20)
   t43 = (v4279 >> (zext<64>(extract<7:0>(v4270)) & 0x3f))
   t44 = (v4286 ^ v4264)
   t45 = (v4293 * v4253)
   t46 = (v4300 ^ v4054)
   t47 = concat(0x0, ((v4326 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4330)
   t49 = (v4331 * v4107)
   t50 = (v4377 - v4338)
   t51 = (v4387 + v4338)
   t52 = (v4671 - v4399)
   t53 = (v4800 - v4399)
   t54 = (v4818 + v4810)
   t55 = (v4935 - v4927)
   t56 = (v4962 - v4399)
   t57 = (v5038 + v4988)
   t58 = (v5405 - v4399)
   t59 = (v5447 + v5439)
   t60 = (v4927 + v3662)
   t61 = (v5481 + v5473)
   t62 = zext<?>(v5529)
   t63 = zext<?>(v5534)
   t64 = (v5542 >> 0x17)
   t65 = concat(0x0, ((v5562 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5570)
   t67 = (v5579 << 0x17)
   t68 = (v5581 | v5535)
   t69 = (v5544 >> 0x2e)
   t70 = concat(0x0, ((v5614 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5618)
   t72 = zext<?>(v5626)
   t73 = (v5627 << 0x2e)
   t74 = (v5588 & v5642)
   t75 = (v5644 | v5635)
   t76 = (v5662 & v5658)
   t77 = (v5664 + v5664)
   t78 = (v5658 + v5660)
   t79 = (v5679 - v5671)
   t80 = (v5699 & v5697)
   t81 = (v5687 & v5697)
   t82 = (v5689 & v5697)
   t83 = (v5728 - v5651)
   t84 = (v5813 >> 0x2a)
   t85 = (v5822 >> 0x29)
   t86 = zext<?>(v5831)
   t87 = concat(0x0, (((~(v5848) & ~(v5852)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5856)
   t89 = zext<?>(v5872)
   t90 = zext<?>(v5881)
   t91 = zext<?>(v5890)
   t92 = (v5891 << 0x2a)
   t93 = (v5899 | v5715)
   t94 = (v5906 - v5651)
   t95 = (v5997 + v5995)
   t96 = zext<?>(v6105)
   t97 = zext<?>(v6108)
   t98 = zext<?>(v6116)
   t99 = zext<?>(v6119)
  t100 = zext<?>(v6127)
  t101 = zext<?>(v6136)
  t102 = zext<?>(v6139)
  t103 = zext<?>(v6147)
  t104 = zext<?>(v6156)
  t105 = zext<?>(v6165)
  t106 = zext<?>(v6174)
  t107 = (v6182 >> 0x17)
  t108 = zext<?>(v6191)
  t109 = zext<?>(v6194)
  t110 = (v6202 >> 0x16)
  t111 = zext<?>(v6211)
  t112 = concat(0x0, (((~(v6228) & ~(v6232)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6244)
  t114 = zext<?>(v6255)
  t115 = zext<?>(v6264)
  t116 = (v6265 << 0x17)
  t117 = (v6275 | v6175)
  t118 = zext<?>(v6289)
  t119 = zext<?>(v6297)
  t120 = (v6305 >> 0x2e)
  t121 = (v5660 >> 0x2d)
  t122 = zext<?>(v6321)
  t123 = concat(0x0, (((~(v6338) & ~(v6342)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6363)
  t125 = zext<?>(v6372)
  t126 = concat(0x0, ((v6393 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6397)
  t128 = zext<?>(v6405)
  t129 = zext<?>(v6413)
  t130 = zext<?>(v6471)
  t131 = zext<?>(v6480)
  t132 = (v6282 & v6489)
  t133 = zext<?>(v6498)
  t134 = (v6499 << 0x2e)
  t135 = (v6491 | v6507)
  t136 = (v6579 - v6514)
  t137 = (v6637 - v6639)
  t138 = (v6639 + v6691)
  t139 = (v6707 - v6691)
  t140 = (v6641 - v6691)
  t141 = concat(extract<63:8>(v6731), 0x1)
  t142 = (v6826 * v6822)
  t143 = (v6843 * v6839)
  t144 = (v6839 * v6849)
  t145 = (v6851 + v6828)
  t146 = (v6974 - v6824)
  t147 = (v6983 * v6822)
  t148 = (v6995 + v6991)
  t149 = (v6981 * v7005)
  t150 = (v6997 + v6845)
  t151 = (v7007 + v6845)
  t152 = (v7122 + v7120)
  t153 = (v7454 + v5508)
  t154 = (v7652 * v7650)
  t155 = (v7658 >> 0x20)
  t156 = (v7667 >> 0x3c)
  t157 = (v7660 >> (zext<64>(extract<7:0>(v7669)) & 0x3f))
  t158 = (v7676 ^ v7654)
  t159 = (v7683 * v7650)
  t160 = (v7690 ^ v7526)
  t161 = (0xffffffffffffffff + v7648)
  t162 = (0x1 + v7720)
  t163 = zext<?>(v7733)
  t164 = zext<?>(v7742)
  t165 = zext<?>(v7747)
  t166 = zext<?>(v7755)
  t167 = (v7777 * v7694)
  t168 = (v7783 ^ v7642)
  t169 = (v7785 ^ v7779)
  t170 = (v7819 * v7694)
  t171 = (v7825 - v7821)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2050)
  t180 = extract<55:48>(v2050)
  t181 = extract<47:40>(v2050)
  t182 = extract<39:32>(v2050)
  t183 = extract<31:24>(v2050)
  t184 = extract<23:16>(v2050)
  t185 = extract<15:8>(v2050)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2058)
  t194 = extract<55:48>(v2058)
  t195 = extract<47:40>(v2058)
  t196 = extract<39:32>(v2058)
  t197 = extract<31:24>(v2058)
  t198 = extract<23:16>(v2058)
  t199 = extract<15:8>(v2058)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2051)
  t208 = extract<55:48>(v2051)
  t209 = extract<47:40>(v2051)
  t210 = extract<39:32>(v2051)
  t211 = extract<31:24>(v2051)
  t212 = extract<23:16>(v2051)
  t213 = extract<15:8>(v2051)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2403)
  t236 = extract<55:48>(v2403)
  t237 = extract<47:40>(v2403)
  t238 = extract<39:32>(v2403)
  t239 = extract<31:24>(v2403)
  t240 = extract<23:16>(v2403)
  t241 = extract<15:8>(v2403)
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v3417)
  t257 = extract<55:48>(v3417)
  t258 = extract<47:40>(v3417)
  t259 = extract<39:32>(v3417)
  t260 = extract<31:24>(v3417)
  t261 = extract<23:16>(v3417)
  t262 = extract<15:8>(v3417)
  t263 = extract<63:56>(v3477)
  t264 = extract<55:48>(v3477)
  t265 = extract<47:40>(v3477)
  t266 = extract<39:32>(v3477)
  t267 = extract<31:24>(v3477)
  t268 = extract<23:16>(v3477)
  t269 = extract<15:8>(v3477)
  t270 = extract<63:56>(v3675)
  t271 = extract<55:48>(v3675)
  t272 = extract<47:40>(v3675)
  t273 = extract<39:32>(v3675)
  t274 = extract<31:24>(v3675)
  t275 = extract<23:16>(v3675)
  t276 = extract<15:8>(v3675)
  t277 = extract<63:56>(v3690)
  t278 = extract<55:48>(v3690)
  t279 = extract<47:40>(v3690)
  t280 = extract<39:32>(v3690)
  t281 = extract<31:24>(v3690)
  t282 = extract<23:16>(v3690)
  t283 = extract<15:8>(v3690)
  t284 = extract<63:56>(v3714)
  t285 = extract<55:48>(v3714)
  t286 = extract<47:40>(v3714)
  t287 = extract<39:32>(v3714)
  t288 = extract<31:24>(v3714)
  t289 = extract<23:16>(v3714)
  t290 = extract<15:8>(v3714)
  t291 = extract<63:56>(v3740)
  t292 = extract<55:48>(v3740)
  t293 = extract<47:40>(v3740)
  t294 = extract<39:32>(v3740)
  t295 = extract<31:24>(v3740)
  t296 = extract<23:16>(v3740)
  t297 = extract<15:8>(v3740)
  t298 = extract<63:56>(v3753)
  t299 = extract<55:48>(v3753)
  t300 = extract<47:40>(v3753)
  t301 = extract<39:32>(v3753)
  t302 = extract<31:24>(v3753)
  t303 = extract<23:16>(v3753)
  t304 = extract<15:8>(v3753)
  t305 = extract<63:56>(v3768)
  t306 = extract<55:48>(v3768)
  t307 = extract<47:40>(v3768)
  t308 = extract<39:32>(v3768)
  t309 = extract<31:24>(v3768)
  t310 = extract<23:16>(v3768)
  t311 = extract<15:8>(v3768)
  t312 = extract<63:56>(v3766)
  t313 = extract<55:48>(v3766)
  t314 = extract<47:40>(v3766)
  t315 = extract<39:32>(v3766)
  t316 = extract<31:24>(v3766)
  t317 = extract<23:16>(v3766)
  t318 = extract<15:8>(v3766)
  t319 = (v4304 - v4311)
  t320 = (extract<31:0>(v4328) & extract<31:0>(v4251))
  t321 = extract<63:56>(v4399)
  t322 = extract<55:48>(v4399)
  t323 = extract<47:40>(v4399)
  t324 = extract<39:32>(v4399)
  t325 = extract<31:24>(v4399)
  t326 = extract<23:16>(v4399)
  t327 = extract<15:8>(v4399)
  t328 = extract<63:56>(v5508)
  t329 = extract<55:48>(v5508)
  t330 = extract<47:40>(v5508)
  t331 = extract<39:32>(v5508)
  t332 = extract<31:24>(v5508)
  t333 = extract<23:16>(v5508)
  t334 = extract<15:8>(v5508)
  t335 = extract<31:0>((0x28 + v5527))
  t336 = (v5529 & 0x7fffff)
  t337 = (v5534 - 0x28)
  t338 = (extract<31:0>(v5546) + extract<31:0>(v5568))
  t339 = (v5570 & 0x7fffff)
  t340 = (extract<31:0>(v5616) & extract<31:0>(v5568))
  t341 = (v5618 + extract<31:0>(v5595))
  t342 = (extract<31:0>(v5824) & 0x242cee)
  t343 = (v5715 - v5708)
  t344 = (extract<31:0>(v5854) | v5831)
  t345 = (v5708 - v5701)
  t346 = (extract<31:0>(v5815) + zext<?>(v5866))
  t347 = (v5872 - v5856)
  t348 = (v5881 + 0x321677)
  t349 = extract<63:56>(v5976)
  t350 = extract<55:48>(v5976)
  t351 = extract<47:40>(v5976)
  t352 = extract<39:32>(v5976)
  t353 = extract<31:24>(v5976)
  t354 = extract<23:16>(v5976)
  t355 = extract<15:8>(v5976)
  t356 = extract<31:0>(v5660)
  t357 = (v6105 & 0x7fffff)
  t358 = (v6116 & 0x2096ae)
  t359 = (v6119 + v6119)
  t360 = extract<31:0>((0x6096ae + v5660))
  t361 = (v6136 & 0x7fffff)
  t362 = -(v6127)
  t363 = (v6147 + extract<31:0>(v5660))
  t364 = (v6156 + 0x6096ae)
  t365 = (v6165 & 0x7fffff)
  t366 = extract<31:0>(v6184)
  t367 = (v6191 & 0x7fffff)
  t368 = (extract<31:0>(v6204) & 0x437339)
  t369 = (v6174 - v6139)
  t370 = (v6139 - v6108)
  t371 = ((extract<31:0>(v6184) + 0x61b99c) + zext<?>(v6238))
  t372 = (v6244 - v6211)
  t373 = (v6255 - extract<31:0>(v6234))
  t374 = (v6264 & 0x7fffff)
  t375 = (v6244 & 0x7fffff)
  t376 = (extract<31:0>(v6314) & 0x3b733)
  t377 = (v6289 - v6297)
  t378 = (v6211 + extract<31:0>(v6234))
  t379 = -(v6363)
  t380 = (v6372 & 0x7fffff)
  t381 = (extract<31:0>(v6395) & extract<31:0>(v6234))
  t382 = (v6397 | extract<31:0>(v6344))
  t383 = (v6405 + v6321)
  t384 = (v6297 - v6194)
  t385 = extract<63:56>(v6432)
  t386 = extract<55:48>(v6432)
  t387 = extract<47:40>(v6432)
  t388 = extract<39:32>(v6432)
  t389 = extract<31:24>(v6432)
  t390 = extract<23:16>(v6432)
  t391 = extract<15:8>(v6432)
  t392 = extract<63:56>(v6445)
  t393 = extract<55:48>(v6445)
  t394 = extract<47:40>(v6445)
  t395 = extract<39:32>(v6445)
  t396 = extract<31:24>(v6445)
  t397 = extract<23:16>(v6445)
  t398 = extract<15:8>(v6445)
  t399 = (extract<31:0>(v6307) + zext<?>(v6424))
  t400 = (v6471 - v6413)
  t401 = (v6480 + 0x3db99)
  t402 = extract<63:56>(v6593)
  t403 = extract<55:48>(v6593)
  t404 = extract<47:40>(v6593)
  t405 = extract<39:32>(v6593)
  t406 = extract<31:24>(v6593)
  t407 = extract<23:16>(v6593)
  t408 = extract<15:8>(v6593)
  t409 = extract<63:56>(v6765)
  t410 = extract<55:48>(v6765)
  t411 = extract<47:40>(v6765)
  t412 = extract<39:32>(v6765)
  t413 = extract<31:24>(v6765)
  t414 = extract<23:16>(v6765)
  t415 = extract<15:8>(v6765)
  t416 = extract<63:56>(v7055)
  t417 = extract<55:48>(v7055)
  t418 = extract<47:40>(v7055)
  t419 = extract<39:32>(v7055)
  t420 = extract<31:24>(v7055)
  t421 = extract<23:16>(v7055)
  t422 = extract<15:8>(v7055)
  t423 = extract<63:56>(v7101)
  t424 = extract<55:48>(v7101)
  t425 = extract<47:40>(v7101)
  t426 = extract<39:32>(v7101)
  t427 = extract<31:24>(v7101)
  t428 = extract<23:16>(v7101)
  t429 = extract<15:8>(v7101)
  t430 = extract<63:56>(v7532)
  t431 = extract<55:48>(v7532)
  t432 = extract<47:40>(v7532)
  t433 = extract<39:32>(v7532)
  t434 = extract<31:24>(v7532)
  t435 = extract<23:16>(v7532)
  t436 = extract<15:8>(v7532)
  t437 = extract<63:56>(v7508)
  t438 = extract<55:48>(v7508)
  t439 = extract<47:40>(v7508)
  t440 = extract<39:32>(v7508)
  t441 = extract<31:24>(v7508)
  t442 = extract<23:16>(v7508)
  t443 = extract<15:8>(v7508)
  t444 = extract<63:56>(v7516)
  t445 = extract<55:48>(v7516)
  t446 = extract<47:40>(v7516)
  t447 = extract<39:32>(v7516)
  t448 = extract<31:24>(v7516)
  t449 = extract<23:16>(v7516)
  t450 = extract<15:8>(v7516)
  t451 = extract<63:56>(v7548)
  t452 = extract<55:48>(v7548)
  t453 = extract<47:40>(v7548)
  t454 = extract<39:32>(v7548)
  t455 = extract<31:24>(v7548)
  t456 = extract<23:16>(v7548)
  t457 = extract<15:8>(v7548)
  t458 = extract<63:56>(v7546)
  t459 = extract<55:48>(v7546)
  t460 = extract<47:40>(v7546)
  t461 = extract<39:32>(v7546)
  t462 = extract<31:24>(v7546)
  t463 = extract<23:16>(v7546)
  t464 = extract<15:8>(v7546)
  t465 = extract<63:56>(v7648)
  t466 = extract<55:48>(v7648)
  t467 = extract<47:40>(v7648)
  t468 = extract<39:32>(v7648)
  t469 = extract<31:24>(v7648)
  t470 = extract<23:16>(v7648)
  t471 = extract<15:8>(v7648)
  t472 = (extract<31:0>(v7730) - extract<31:0>(v7648))
  t473 = (extract<31:0>(v7694) * 0x2aaa)
  t474 = (v7742 ^ 0x6419)
  t475 = (v7747 + v7733)
  t476 = extract<15:8>(v7733)
  t477 = extract<7:0>(v7733)
  t478 = extract<15:0>(v7733)
  t479 = extract<15:8>(v7755)
  t480 = extract<7:0>(v7755)
  t481 = extract<15:0>(v7755)
  t482 = extract<7:0>(v7821)
  t483 = (0x2 * extract<7:0>(v7821))
  t484 = (0x3 * extract<7:0>(v7821))
  t485 = (0x4 * extract<7:0>(v7821))
  t486 = (0x5 * extract<7:0>(v7821))
  t487 = (0x6 * extract<7:0>(v7821))
  t488 = (0x7 * extract<7:0>(v7821))
  t489 = (0x8 * extract<7:0>(v7821))
  t490 = (0x9 * extract<7:0>(v7821))
  t491 = (0xa * extract<7:0>(v7821))
  t492 = (0xb * extract<7:0>(v7821))
  t493 = (0xc * extract<7:0>(v7821))
  t494 = (0xd * extract<7:0>(v7821))
  t495 = (0xe * extract<7:0>(v7821))
  t496 = (0xf * extract<7:0>(v7821))
  t497 = (0x10 * extract<7:0>(v7821))
  t498 = (0x11 * extract<7:0>(v7821))
  t499 = (0x12 * extract<7:0>(v7821))
  t500 = (0x13 * extract<7:0>(v7821))
  t501 = (0x14 * extract<7:0>(v7821))
  t502 = (0x15 * extract<7:0>(v7821))
  t503 = (0x16 * extract<7:0>(v7821))
  t504 = (0x17 * extract<7:0>(v7821))
  t505 = (0x18 * extract<7:0>(v7821))
  t506 = (0x19 * extract<7:0>(v7821))
  t507 = (0x1a * extract<7:0>(v7821))
  t508 = (0x1b * extract<7:0>(v7821))
  t509 = (0x1c * extract<7:0>(v7821))
  t510 = (0x1d * extract<7:0>(v7821))
  t511 = (0x1e * extract<7:0>(v7821))
  t512 = (0x1f * extract<7:0>(v7821))
  t513 = (0x20 * extract<7:0>(v7821))
  t514 = (0x21 * extract<7:0>(v7821))
  t515 = (0x22 * extract<7:0>(v7821))
  t516 = (0x23 * extract<7:0>(v7821))
  t517 = (0x24 * extract<7:0>(v7821))
  t518 = (0x25 * extract<7:0>(v7821))
  t519 = (0x26 * extract<7:0>(v7821))
  t520 = (0x27 * extract<7:0>(v7821))
  t521 = (0x28 * extract<7:0>(v7821))
  t522 = (0x29 * extract<7:0>(v7821))
  t523 = (0x2a * extract<7:0>(v7821))
  t524 = (0x2b * extract<7:0>(v7821))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142494a07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140564543: mov rbp, rsp
    rbp = v2783;

    // 0x14056454d: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140564555: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140564561: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1405645af: mov rcx, rax
    rcx = v2893;

    // 0x1405645d0: mov r9, rcx
    r9 = v2921;

    // 0x1405645d3: mov r10, rcx
    r10 = v2921;

    // 0x1405645d6: xor r9, r8
    r9 = v2923;

    // 0x1405645dd: mov rcx, r9
    rcx = v2936;

    // 0x1405645e4: mov rsi, r9
    rsi = v2936;

    // 0x1405645fb: mov r11, r10
    r11 = v2927;

    // 0x1405645fe: mov r15, r10
    r15 = v2927;

    // 0x140564601: xor r11, r9
    r11 = v2972;

    // 0x140564608: mov rcx, r11
    rcx = v2985;

    // 0x14056460f: mov r10, r11
    r10 = v2985;

    // 0x140564631: mov r9, r15
    r9 = v2976;

    // 0x140564634: mov r13, r15
    r13 = v2976;

    // 0x14056463b: xor r9, r8
    r9 = v3036;

    // 0x140564642: mov rcx, r9
    rcx = v3060;

    // 0x140564649: mov r11, r9
    r11 = v3060;

    // 0x140564689: mov rsi, rbx
    rsi = v2805;

    // 0x14056468f: mov r15, rbx
    r15 = v2805;

    // 0x140564697: or r8, rcx
    r8 = v3091;

    // 0x1405646a7: mov r9, r13
    r9 = v3040;

    // 0x1405646aa: xor r9, r8
    r9 = v3185;

    // 0x1405646b1: mov rcx, r9
    rcx = v3196;

    // 0x1405646b8: mov r11, r9
    r11 = v3196;

    // 0x1405646e3: mov r8, rcx
    r8 = v3257;

    // 0x1405646f6: imul rdi, r8
    rdi = v2913;

    // 0x1405646fa: mov r9, r8
    r9 = v3264;

    // 0x140564711: mov rdi, rax
    rdi = v2893;

    // 0x140564734: imul r8, r9
    r8 = v3330;

    // 0x14056473b: mov r9, qword ptr [rbp - 0x50]
    r9 = v2869;

    // 0x140564757: mov r8, r15
    r8 = v3161;

    // 0x140564764: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140564769: add rdx, r8
    rdx = t1;

    // 0x140564791: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140564799: add rdx, r15
    rdx = t2;

    // 0x1405647a7: mov r15, r9
    r15 = v3368;

    // 0x1405647b4: mov r10, r14
    r10 = v2820;

    // 0x1405647e1: mov r8, rax
    r8 = v2893;

    // 0x140564804: mov r9, qword ptr [rbp - 0x38]
    r9 = v2807;

    // 0x140564814: add r8, r11
    r8 = v3587;

    // 0x140564837: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14056483f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14056484d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14056485a: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140564869: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140564878: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140564887: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140564896: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x14056489e: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1405648ad: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1405648d5: imul r8, rdx
    r8 = v3619;

    // 0x1405648f3: imul rbx, qword ptr [rbp - 0x20]
    rbx = v3646;

    // 0x140564915: mov rdx, r10
    rdx = v3504;

    // 0x140564938: mov rbx, rcx
    rbx = v3923;

    // 0x140564945: mov r8, r13
    r8 = v3766;

    // 0x140564948: xor r8, rax
    r8 = t3;

    // 0x14056494b: imul r8, rax
    r8 = t4;

    // 0x14056494f: mov rcx, r8
    rcx = v3944;

    // 0x140564952: shr rcx, 0x3c
    rcx = t5;

    // 0x140564956: mov rdi, r8
    rdi = v3944;

    // 0x140564959: shr rdi, 0x20
    rdi = t6;

    // 0x14056495d: shr rdi, cl
    rdi = t7;

    // 0x140564964: add rbx, rsi
    rbx = v3931;

    // 0x14056496e: xor rdi, r8
    rdi = t8;

    // 0x140564971: imul rdi, rax
    rdi = t9;

    // 0x14056497f: mov r8, r13
    r8 = v3766;

    // 0x140564982: xor r8, rsi
    r8 = t10;

    // 0x140564985: imul r8, rsi
    r8 = t11;

    // 0x140564989: mov rcx, r8
    rcx = v4018;

    // 0x14056498c: shr rcx, 0x3c
    rcx = t12;

    // 0x140564990: mov rax, r8
    rax = v4018;

    // 0x140564993: shr rax, 0x20
    rax = t13;

    // 0x140564997: shr rax, cl
    rax = t14;

    // 0x14056499a: xor rax, r8
    rax = t15;

    // 0x14056499d: imul rax, rsi
    rax = t16;

    // 0x1405649a1: xor rdi, rax
    rdi = t17;

    // 0x1405649ae: mov rbx, r13
    rbx = v3766;

    // 0x1405649b1: xor rbx, r9
    rbx = t18;

    // 0x1405649b4: imul rbx, r9
    rbx = t19;

    // 0x1405649b8: mov rcx, rbx
    rcx = v4076;

    // 0x1405649bb: shr rcx, 0x3c
    rcx = t20;

    // 0x1405649bf: mov r8, rbx
    r8 = v4076;

    // 0x1405649c2: shr r8, 0x20
    r8 = t21;

    // 0x1405649c6: shr r8, cl
    r8 = t22;

    // 0x1405649d3: add rsi, rdi
    rsi = t23;

    // 0x1405649d6: xor r8, rbx
    r8 = t24;

    // 0x1405649d9: imul r8, r9
    r8 = t25;

    // 0x1405649dd: xor r8, rax
    r8 = t26;

    // 0x1405649ea: mov r9, r13
    r9 = v3766;

    // 0x1405649f4: xor r9, rdi
    r9 = t27;

    // 0x1405649f7: imul r9, rdi
    r9 = t28;

    // 0x1405649fb: mov rcx, r9
    rcx = v4155;

    // 0x1405649fe: shr rcx, 0x3c
    rcx = t29;

    // 0x140564a02: mov rbx, r9
    rbx = v4155;

    // 0x140564a05: shr rbx, 0x20
    rbx = t30;

    // 0x140564a09: shr rbx, cl
    rbx = t31;

    // 0x140564a16: xor rcx, r8
    rcx = t32;

    // 0x140564a19: xor rbx, r9
    rbx = t33;

    // 0x140564a1c: imul rbx, rdi
    rbx = t34;

    // 0x140564a20: xor rbx, rax
    rbx = t35;

    // 0x140564a2d: xor r8, rbx
    r8 = t36;

    // 0x140564a34: mov r10, r15
    r10 = v3500;

    // 0x140564a40: or r8, rcx
    r8 = t37;

    // 0x140564a43: sete dil
    rdi = t38;

    // 0x140564a51: mov r9, r13
    r9 = v3766;

    // 0x140564a54: xor r9, r8
    r9 = t39;

    // 0x140564a57: imul r9, r8
    r9 = t40;

    // 0x140564a5b: mov rcx, r9
    rcx = v4264;

    // 0x140564a5e: shr rcx, 0x3c
    rcx = t41;

    // 0x140564a62: mov rbx, r9
    rbx = v4264;

    // 0x140564a65: shr rbx, 0x20
    rbx = t42;

    // 0x140564a69: shr rbx, cl
    rbx = t43;

    // 0x140564a6c: xor rbx, r9
    rbx = t44;

    // 0x140564a6f: imul rbx, r8
    rbx = t45;

    // 0x140564a73: xor rbx, rax
    rbx = t46;

    // 0x140564a85: sete al
    rax = t47;

    // 0x140564a88: and eax, edi
    rax = t48;

    // 0x140564a8a: imul rax, rsi
    rax = t49;

    // 0x140564a8e: mov r14, rdx
    r14 = v3893;

    // 0x140564a98: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3535;

    // 0x140564aac: sub r13, rax
    r13 = t50;

    // 0x140564aaf: imul r13, rcx
    r13 = v4379;

    // 0x140564ab3: add r13, rax
    r13 = t51;

    // 0x140564ab6: mov r15, r13
    r15 = v4391;

    // 0x140564ac3: mov rax, r11
    rax = v3688;

    // 0x140564acd: mov rcx, rax
    rcx = v4412;

    // 0x140564ad4: mov rsi, rax
    rsi = v4412;

    // 0x140564aeb: mov r9, r11
    r9 = v3688;

    // 0x140564af5: mov rcx, r9
    rcx = v4459;

    // 0x140564afc: mov rax, r9
    rax = v4459;

    // 0x140564b1e: mov r8, r11
    r8 = v3688;

    // 0x140564b28: mov rcx, r8
    rcx = v4521;

    // 0x140564b2f: mov r9, r8
    r9 = v4521;

    // 0x140564b6a: mov rdi, r11
    rdi = v3688;

    // 0x140564b74: mov rcx, rdi
    rcx = v4604;

    // 0x140564b7b: mov r8, rdi
    r8 = v4604;

    // 0x140564b9c: mov r8, rdx
    r8 = v4357;

    // 0x140564bb0: sub r13, r15
    r13 = t52;

    // 0x140564bd1: mov rdi, rcx
    rdi = v4713;

    // 0x140564be9: mov rcx, r11
    rcx = v4742;

    // 0x140564bf0: mov rsi, r11
    rsi = v4742;

    // 0x140564c0b: mov rax, rsi
    rax = v4782;

    // 0x140564c0e: sub rax, r15
    rax = t53;

    // 0x140564c11: sub rax, r13
    rax = v4802;

    // 0x140564c1e: add r12, rax
    r12 = t54;

    // 0x140564c2b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2976;

    // 0x140564c2f: xor rdx, rax
    rdx = v4828;

    // 0x140564c36: mov rcx, rdx
    rcx = v4839;

    // 0x140564c3d: mov rsi, rdx
    rsi = v4839;

    // 0x140564c52: mov rcx, rsi
    rcx = v4879;

    // 0x140564c60: mov rsi, r10
    rsi = v4224;

    // 0x140564c70: add rdi, r15
    rdi = v4399;

    // 0x140564c7d: sub r11, rdi
    r11 = t55;

    // 0x140564c8e: mov rax, rcx
    rax = v4886;

    // 0x140564c91: sub rax, r15
    rax = t56;

    // 0x140564c94: sub rax, r13
    rax = v4964;

    // 0x140564c97: sub rax, r12
    rax = v4972;

    // 0x140564c9a: sub rax, r11
    rax = v4980;

    // 0x140564ca7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3809;

    // 0x140564cab: mov r14, rdx
    r14 = v4998;

    // 0x140564cae: xor r14, r10
    r14 = v4996;

    // 0x140564cb5: mov rcx, r14
    rcx = v5009;

    // 0x140564cbc: mov r9, r14
    r9 = v5009;

    // 0x140564cd0: add r8, rax
    r8 = t57;

    // 0x140564cda: mov r10, rdx
    r10 = v4998;

    // 0x140564cdd: mov r14, rdx
    r14 = v4998;

    // 0x140564ce0: xor r10, rbx
    r10 = v4593;

    // 0x140564ce7: mov rcx, r10
    rcx = v5070;

    // 0x140564cee: mov rdx, r10
    rdx = v5070;

    // 0x140564cff: mov rax, qword ptr [rbp - 0x20]
    rax = v3264;

    // 0x140564d05: mov r15, rsi
    r15 = v4903;

    // 0x140564d2f: mov r10, r14
    r10 = v5061;

    // 0x140564d32: mov rsi, r14
    rsi = v5061;

    // 0x140564d35: xor r10, r9
    r10 = v5162;

    // 0x140564d3c: mov rcx, r10
    rcx = v5175;

    // 0x140564d43: mov r14, r10
    r14 = v5175;

    // 0x140564d78: mov rax, rsi
    rax = v5166;

    // 0x140564d7b: xor rax, r10
    rax = v5248;

    // 0x140564d82: mov rcx, rax
    rcx = v5259;

    // 0x140564d89: mov r14, rax
    r14 = v5259;

    // 0x140564db5: mov r10, rax
    r10 = v5320;

    // 0x140564dc2: mov r9, rsi
    r9 = v5166;

    // 0x140564dc5: xor r9, rax
    r9 = v5329;

    // 0x140564dcc: mov rcx, r9
    rcx = v5340;

    // 0x140564dd3: mov rsi, r9
    rsi = v5340;

    // 0x140564dee: mov rax, rsi
    rax = v5387;

    // 0x140564df1: sub rax, qword ptr [rbp - 0x40]
    rax = t58;

    // 0x140564df5: sub rax, r13
    rax = v5407;

    // 0x140564df8: sub rax, r12
    rax = v5415;

    // 0x140564dfb: sub rax, r11
    rax = v5423;

    // 0x140564dfe: sub rax, r8
    rax = v5431;

    // 0x140564e0b: add rcx, rax
    rcx = t59;

    // 0x140564e0e: add rdi, qword ptr [rbp - 0x78]
    rdi = t60;

    // 0x140564e12: add rdi, r11
    rdi = v5457;

    // 0x140564e15: add rdi, r8
    rdi = v5465;

    // 0x140564e22: add rax, rdi
    rax = t61;

    // 0x140564e29: mov r11, r10
    r11 = v5369;

    // 0x140564e33: add rax, rcx
    rax = v5483;

    // 0x140564e3a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3690;

    // 0x140564e3e: lea eax, [rdx + 0x28]
    rax = t62;

    // 0x140564e47: and eax, r14d
    rax = t63;

    // 0x140564e4a: mov rsi, rdx
    rsi = v5527;

    // 0x140564e4d: mov r8, rdx
    r8 = v5527;

    // 0x140564e50: shr rsi, 0x17
    rsi = t64;

    // 0x140564e59: setb dil
    rdi = t65;

    // 0x140564e5d: add esi, edi
    rsi = t66;

    // 0x140564e5f: mov rdx, rsi
    rdx = v5571;

    // 0x140564e62: shl rdx, 0x17
    rdx = t67;

    // 0x140564e66: or rdx, rax
    rdx = t68;

    // 0x140564e69: shr r8, 0x2e
    r8 = t69;

    // 0x140564e75: sete al
    rax = t70;

    // 0x140564e78: and eax, edi
    rax = t71;

    // 0x140564e7a: add eax, r8d
    rax = t72;

    // 0x140564e7d: shl rax, 0x2e
    rax = t73;

    // 0x140564e8b: and rdx, rcx
    rdx = t74;

    // 0x140564e8e: or rdx, rax
    rdx = t75;

    // 0x140564e9b: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3714;

    // 0x140564ea2: mov rdi, r12
    rdi = v5660;

    // 0x140564ea5: and rdi, rsi
    rdi = t76;

    // 0x140564ea8: add rdi, rdi
    rdi = t77;

    // 0x140564eab: add rsi, r12
    rsi = t78;

    // 0x140564eae: mov rax, rsi
    rax = v5679;

    // 0x140564eb1: sub rsi, rdi
    rsi = t79;

    // 0x140564ebe: mov rbx, r12
    rbx = v5660;

    // 0x140564ec1: and rbx, rdi
    rbx = t80;

    // 0x140564ec4: and rax, rdi
    rax = t81;

    // 0x140564ec7: and rsi, rdi
    rsi = t82;

    // 0x140564eca: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3893;

    // 0x140564ed3: mov r10, qword ptr [rbp - 0x18]
    r10 = v3675;

    // 0x140564ed7: sub r10, rdx
    r10 = t83;

    // 0x140564eda: mov r8, qword ptr [rbp - 0x60]
    r8 = v4681;

    // 0x140564ef5: or rdi, rcx
    rdi = v5749;

    // 0x140564ef8: or rdi, qword ptr [rbp - 0x28]
    rdi = v4713;

    // 0x140564efc: mov r9, rdi
    r9 = v5787;

    // 0x140564eff: mov rcx, rdi
    rcx = v5787;

    // 0x140564f0a: mov rdi, r12
    rdi = v5660;

    // 0x140564f0d: shr rdi, 0x2a
    rdi = t84;

    // 0x140564f11: mov r8, r12
    r8 = v5660;

    // 0x140564f14: shr r8, 0x29
    r8 = t85;

    // 0x140564f18: and r8d, 0x242cee
    r8 = t86;

    // 0x140564f25: seta r15b
    r15 = t87;

    // 0x140564f29: or r15d, r8d
    r15 = t88;

    // 0x140564f2f: adc edi, 0
    rdi = t89;

    // 0x140564f32: sub edi, r15d
    rdi = t90;

    // 0x140564f35: add edi, 0x321677
    rdi = t91;

    // 0x140564f3b: shl rdi, 0x2a
    rdi = t92;

    // 0x140564f3f: or rdi, rsi
    rdi = t93;

    // 0x140564f42: sub rdi, rdx
    rdi = t94;

    // 0x140564f45: lea rax, [r9 + rdx]
    rax = v5651;

    // 0x140564f49: sub rdi, r9
    rdi = v5913;

    // 0x140564f4c: mov rsi, r10
    rsi = v5730;

    // 0x140564f4f: sub rsi, r9
    rsi = v5931;

    // 0x140564f52: mov r13, qword ptr [rbp - 0x98]
    r13 = v4945;

    // 0x140564f5d: add rax, rdi
    rax = v5921;

    // 0x140564f60: sub rsi, rdi
    rsi = v5933;

    // 0x140564f63: mov r10, r11
    r10 = v5495;

    // 0x140564f66: or r10, qword ptr [rbp - 0x20]
    r10 = v5112;

    // 0x140564f6e: add rsi, rax
    rsi = v5947;

    // 0x140564f7f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3417;

    // 0x140564f86: add rsi, rax
    rsi = t95;

    // 0x140564f8d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3396;

    // 0x140564f94: add rdi, qword ptr [rbp - 0x58]
    rdi = v6011;

    // 0x140564f98: sub rdi, rcx
    rdi = v6013;

    // 0x140564f9e: sub rsi, rcx
    rsi = v5999;

    // 0x140564fa1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3376;

    // 0x140564faf: add rax, rcx
    rax = v6047;

    // 0x140564fb6: sub rsi, rdi
    rsi = v6037;

    // 0x140564fb9: add rax, rdi
    rax = v6055;

    // 0x140564fcd: add r8, rsi
    r8 = v6085;

    // 0x140564fd0: mov esi, r12d
    rsi = t96;

    // 0x140564fd3: and esi, r14d
    rsi = t97;

    // 0x140564fd6: mov eax, r12d
    rax = t98;

    // 0x140564fd9: and eax, 0x2096ae
    rax = t99;

    // 0x140564fde: add eax, eax
    rax = t100;

    // 0x140564fe0: lea r15d, [r12 + 0x6096ae]
    r15 = t101;

    // 0x140564fe8: and r15d, r14d
    r15 = t102;

    // 0x140564feb: neg eax
    rax = t103;

    // 0x140564fed: add eax, r12d
    rax = t104;

    // 0x140564ff0: add eax, 0x6096ae
    rax = t105;

    // 0x140564ff5: and eax, r14d
    rax = t106;

    // 0x140564ff8: mov rdi, r12
    rdi = v5660;

    // 0x140564ffb: shr rdi, 0x17
    rdi = t107;

    // 0x140564fff: mov ebx, edi
    rbx = t108;

    // 0x140565001: and ebx, r14d
    rbx = t109;

    // 0x140565004: mov r9, r12
    r9 = v5660;

    // 0x140565007: shr r9, 0x16
    r9 = t110;

    // 0x14056500b: and r9d, 0x437339
    r9 = t111;

    // 0x140565017: seta dl
    rdx = t112;

    // 0x14056501d: adc edi, 0x61b99c
    rdi = t113;

    // 0x140565023: mov esi, edi
    rsi = t113;

    // 0x140565025: sub esi, r9d
    rsi = t114;

    // 0x140565028: sub esi, edx
    rsi = t115;

    // 0x14056502a: mov r15d, esi
    r15 = t115;

    // 0x14056502d: shl rsi, 0x17
    rsi = t116;

    // 0x140565031: or rsi, rax
    rsi = t117;

    // 0x140565034: and r15d, r14d
    r15 = t118;

    // 0x140565037: and edi, r14d
    rdi = t119;

    // 0x14056503a: mov rcx, r12
    rcx = v5660;

    // 0x14056503d: shr rcx, 0x2e
    rcx = t120;

    // 0x140565041: shr r12, 0x2d
    r12 = t121;

    // 0x140565045: and r12d, 0x3b733
    r12 = t122;

    // 0x140565051: seta al
    rax = t123;

    // 0x140565054: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3826;

    // 0x14056505b: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3977;

    // 0x140565062: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4220;

    // 0x14056506d: add r9d, edx
    r9 = t124;

    // 0x140565070: neg r9d
    r9 = t125;

    // 0x14056507d: sete r15b
    r15 = t126;

    // 0x140565081: and r15d, edx
    r15 = t127;

    // 0x140565084: or r15d, eax
    r15 = t128;

    // 0x140565087: add r15d, r12d
    r15 = t129;

    // 0x14056508c: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x140565090: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5508;

    // 0x140565097: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5976;

    // 0x1405650a3: mov rdx, rax
    rdx = v6430;

    // 0x1405650a6: adc ecx, 0
    rcx = t130;

    // 0x1405650a9: sub ecx, r15d
    rcx = t131;

    // 0x1405650b6: and rsi, rax
    rsi = t132;

    // 0x1405650b9: add ecx, 0x3db99
    rcx = t133;

    // 0x1405650bf: shl rcx, 0x2e
    rcx = t134;

    // 0x1405650c3: or rsi, rcx
    rsi = t135;

    // 0x1405650c6: mov rax, qword ptr [rbp - 0x10]
    rax = v5749;

    // 0x1405650ca: mov r11, r10
    r11 = v5965;

    // 0x1405650d4: or rax, r10
    rax = v5965;

    // 0x1405650db: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5767;

    // 0x1405650df: or rdi, r13
    rdi = v5941;

    // 0x1405650e2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4713;

    // 0x1405650e6: or rdi, rcx
    rdi = v6563;

    // 0x1405650e9: or rdi, rax
    rdi = v6536;

    // 0x1405650ec: mov rax, qword ptr [rbp - 0xf0]
    rax = v3740;

    // 0x1405650f3: sub rax, rsi
    rax = t136;

    // 0x1405650fa: add rax, rsi
    rax = v6514;

    // 0x140565104: mov rbx, rdx
    rbx = v6469;

    // 0x140565118: mov rax, rcx
    rax = v6563;

    // 0x14056511f: or rax, qword ptr [rbp - 0x60]
    rax = v4681;

    // 0x140565123: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3753;

    // 0x14056512a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3781;

    // 0x140565131: sub rdx, r8
    rdx = t137;

    // 0x140565145: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4359;

    // 0x140565149: imul r9, rcx
    r9 = v6651;

    // 0x140565163: or rax, rcx
    rax = v6659;

    // 0x140565166: imul rax, rdx
    rax = v6641;

    // 0x14056516a: mov r10, qword ptr [rbp - 0x118]
    r10 = v3456;

    // 0x140565171: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3796;

    // 0x140565178: add r10, rcx
    r10 = v6695;

    // 0x14056517e: add r8, rax
    r8 = t138;

    // 0x140565181: sub rcx, rax
    rcx = t139;

    // 0x140565184: sub rdx, rax
    rdx = t140;

    // 0x140565187: mov rax, rdx
    rax = v6731;

    // 0x14056518e: add r8, rcx
    r8 = v6715;

    // 0x140565191: sub rax, rcx
    rax = v6739;

    // 0x140565198: add rax, r8
    rax = v6745;

    // 0x1405651a2: mov rax, qword ptr [rbp - 0x38]
    rax = v3597;

    // 0x1405651ad: mov dl, byte ptr [rbp - 2]
    rdx = t141;

    // 0x1405651b0: or dl, cl
    rdx = t141;

    // 0x1405651c4: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3766;

    // 0x1405651cb: mov rcx, r8
    rcx = v6824;

    // 0x1405651ce: imul rcx, rbx
    rcx = t142;

    // 0x1405651d2: or rax, r13
    rax = v6815;

    // 0x1405651d5: imul rax, r8
    rax = v6824;

    // 0x1405651dd: imul r9, rax
    r9 = t143;

    // 0x1405651eb: imul rax, rdx
    rax = t144;

    // 0x1405651ef: add rax, rcx
    rax = t145;

    // 0x1405651fc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2976;

    // 0x140565200: mov r15, rdx
    r15 = v6865;

    // 0x140565203: xor r15, r11
    r15 = v6863;

    // 0x14056520a: mov rcx, r15
    rcx = v6876;

    // 0x140565211: mov r12, r15
    r12 = v6876;

    // 0x14056522c: xor rdx, r11
    rdx = v6916;

    // 0x140565233: mov rcx, rdx
    rcx = v6925;

    // 0x14056523a: mov r15, rdx
    r15 = v6925;

    // 0x14056525b: mov rdx, r8
    rdx = v6824;

    // 0x14056525e: sub rcx, r8
    rcx = t146;

    // 0x140565261: imul rcx, rbx
    rcx = t147;

    // 0x14056526f: add r8, rcx
    r8 = t148;

    // 0x14056527c: imul rdx, rcx
    rdx = t149;

    // 0x140565280: add r8, r9
    r8 = t150;

    // 0x140565283: add rdx, r9
    rdx = t151;

    // 0x140565286: mov r9, qword ptr [rbp - 0x20]
    r9 = v5112;

    // 0x14056528e: add rax, r8
    rax = v6855;

    // 0x140565291: sub rdx, r8
    rdx = v7019;

    // 0x140565294: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5369;

    // 0x14056529f: add rdx, rax
    rdx = v7033;

    // 0x1405652a2: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x1405652ae: mov rax, qword ptr [rbp - 0x140]
    rax = v2839;

    // 0x1405652b5: or rax, qword ptr [rbp - 0x10]
    rax = v7076;

    // 0x1405652b9: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3768;

    // 0x1405652c0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3809;

    // 0x1405652c4: sub rcx, rdx
    rcx = v7085;

    // 0x1405652c7: imul rax, rcx
    rax = v7089;

    // 0x1405652cb: add rax, rdx
    rax = v7097;

    // 0x1405652e0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3477;

    // 0x1405652e7: add rdx, rax
    rdx = t152;

    // 0x1405652ea: mov r11, qword ptr [rbp - 0x48]
    r11 = v5787;

    // 0x1405652f2: sub r10, r11
    r10 = v6699;

    // 0x1405652fc: sub rdx, r11
    rdx = v7124;

    // 0x1405652ff: sub rdx, r10
    rdx = v7158;

    // 0x14056530a: mov rax, qword ptr [rbp - 0x138]
    rax = v3438;

    // 0x140565318: add rax, r11
    rax = v7180;

    // 0x14056531b: add rax, r10
    rax = v7188;

    // 0x14056531e: mov rcx, rax
    rcx = v7196;

    // 0x14056532e: add rax, rdx
    rax = v7208;

    // 0x140565339: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4879;

    // 0x140565340: sub rcx, rsi
    rcx = v7235;

    // 0x140565354: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5387;

    // 0x140565358: sub rcx, rsi
    rcx = v7259;

    // 0x14056535b: sub rcx, rax
    rcx = v7261;

    // 0x14056535e: mov rdx, rcx
    rdx = v7269;

    // 0x14056536e: add rsi, qword ptr [rbp - 0x78]
    rsi = v3662;

    // 0x140565372: add rsi, rax
    rsi = v7289;

    // 0x140565386: add rax, rcx
    rax = v7307;

    // 0x14056539b: imul rax, qword ptr [rbp - 0x70]
    rax = v7338;

    // 0x1405653a0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6661;

    // 0x1405653a4: sub rdx, r14
    rdx = v7344;

    // 0x1405653b8: sub rdx, rcx
    rdx = v7346;

    // 0x1405653c2: sub rdx, rdi
    rdx = v7368;

    // 0x1405653c5: mov rsi, rdx
    rsi = v7388;

    // 0x1405653e0: add rax, r14
    rax = v7412;

    // 0x1405653e3: add rax, rcx
    rax = v7420;

    // 0x1405653e6: add rax, rdi
    rax = v7428;

    // 0x1405653e9: add rax, rdx
    rax = v7436;

    // 0x1405653f9: add rcx, qword ptr [rbp - 0x30]
    rcx = t153;

    // 0x140565404: pop rbp
    rbp = v2057;

    // 0x140445505: mov rsp, r12
    rsp = v7063;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6445;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6097;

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
    r9 = v6593;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6765;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7055;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7101;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7216;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140024392: mov rsi, r9
    rsi = v7526;

    // 0x140024395: mov rdi, r8
    rdi = v7502;

    // 0x140024398: mov rbx, rdx
    rbx = v7552;

    // 0x14002439b: mov rax, rcx
    rax = v7496;

    // 0x1400243a8: mov r8, r9
    r8 = v7526;

    // 0x1400243ab: imul r8, rdx
    r8 = t154;

    // 0x1400243af: mov r14, r8
    r14 = v7654;

    // 0x1400243b2: shr r14, 0x20
    r14 = t155;

    // 0x1400243b6: mov rcx, r8
    rcx = v7654;

    // 0x1400243b9: shr rcx, 0x3c
    rcx = t156;

    // 0x1400243bd: shr r14, cl
    r14 = t157;

    // 0x1400243c0: xor r14, r8
    r14 = t158;

    // 0x1400243c3: imul r14, rdx
    r14 = t159;

    // 0x1400243c7: xor r14, r9
    r14 = t160;

    // 0x1400243d4: lea rcx, [rax - 1]
    rcx = t161;

    // 0x1400243dc: lea rcx, [rcx + 1]
    rcx = t162;

    // 0x1400243e2: sub ecx, eax
    rcx = t163;

    // 0x1400243e4: imul eax, r14d, 0x2aaa
    rax = t164;

    // 0x1400243eb: xor eax, 0x6419
    rax = t165;

    // 0x1400243f0: add eax, ecx
    rax = t166;

    // 0x1400243f8: lea rdx, [rsp + 0x40]
    rdx = 0x7fff001fefc0;

    // 0x14002440e: imul rax, r14
    rax = t167;

    // 0x14002441c: xor r8, rsi
    r8 = t168;

    // 0x14002441f: xor r8, rax
    r8 = t169;

    // 0x140024422: lea r15, [rsp + 0x30]
    r15 = 0x7fff001fefb0;

    // 0x140024427: mov r9, r15
    r9 = v7799;

    // 0x14002442d: and ecx, 0x1f
    rcx = 0x10;

    // 0x140024430: shr r9, 5
    r9 = 0x3fff800ff7d;

    // 0x14002443e: imul rax, r14
    rax = t170;

    // 0x140024449: sub r10, rax
    r10 = t171;

    // 0x14002444c: call r10
    rsp = 0x7fff001fef78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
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
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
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
    *(uint8_t*)0x7fff001fee97 = t186;
    *(uint8_t*)0x7fff001fee96 = t187;
    *(uint8_t*)0x7fff001fee95 = t188;
    *(uint8_t*)0x7fff001fee94 = t189;
    *(uint8_t*)0x7fff001fee93 = t190;
    *(uint8_t*)0x7fff001fee92 = t191;
    *(uint8_t*)0x7fff001fee91 = t192;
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
    *(uint8_t*)0x7fff001feecf = t193;
    *(uint8_t*)0x7fff001feece = t194;
    *(uint8_t*)0x7fff001feecd = t195;
    *(uint8_t*)0x7fff001feecc = t196;
    *(uint8_t*)0x7fff001feecb = t197;
    *(uint8_t*)0x7fff001feeca = t198;
    *(uint8_t*)0x7fff001feec9 = t199;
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
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001fef2f = t207;
    *(uint8_t*)0x7fff001fef2e = t208;
    *(uint8_t*)0x7fff001fef2d = t209;
    *(uint8_t*)0x7fff001fef2c = t210;
    *(uint8_t*)0x7fff001fef2b = t211;
    *(uint8_t*)0x7fff001fef2a = t212;
    *(uint8_t*)0x7fff001fef29 = t213;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t214;
    *(uint8_t*)0x7fff001fef3e = t215;
    *(uint8_t*)0x7fff001fef3d = t216;
    *(uint8_t*)0x7fff001fef3c = t217;
    *(uint8_t*)0x7fff001fef3b = t218;
    *(uint8_t*)0x7fff001fef3a = t219;
    *(uint8_t*)0x7fff001fef39 = t220;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t221;
    *(uint8_t*)0x7fff001fef46 = t222;
    *(uint8_t*)0x7fff001fef45 = t223;
    *(uint8_t*)0x7fff001fef44 = t224;
    *(uint8_t*)0x7fff001fef43 = t225;
    *(uint8_t*)0x7fff001fef42 = t226;
    *(uint8_t*)0x7fff001fef41 = t227;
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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef97 = t235;
    *(uint8_t*)0x7fff001fef96 = t236;
    *(uint8_t*)0x7fff001fef95 = t237;
    *(uint8_t*)0x7fff001fef94 = t238;
    *(uint8_t*)0x7fff001fef93 = t239;
    *(uint8_t*)0x7fff001fef92 = t240;
    *(uint8_t*)0x7fff001fef91 = t241;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t242;
    *(uint8_t*)0x7fff001fef9e = t243;
    *(uint8_t*)0x7fff001fef9d = t244;
    *(uint8_t*)0x7fff001fef9c = t245;
    *(uint8_t*)0x7fff001fef9b = t246;
    *(uint8_t*)0x7fff001fef9a = t247;
    *(uint8_t*)0x7fff001fef99 = t248;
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
    *(uint8_t*)0x7fff001fefb7 = t249;
    *(uint8_t*)0x7fff001fefb6 = t250;
    *(uint8_t*)0x7fff001fefb5 = t251;
    *(uint8_t*)0x7fff001fefb4 = t252;
    *(uint8_t*)0x7fff001fefb3 = t253;
    *(uint8_t*)0x7fff001fefb2 = t254;
    *(uint8_t*)0x7fff001fefb1 = t255;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140410891: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142494a18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142494a26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142494a3b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140564542: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14056455d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140564575: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf21a6abe95330b03;

    // 0x14056457b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2839;

    // 0x14056458e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf21a6abe95330b04;

    // 0x140564594: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2869;

    // 0x140564637: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2976;

    // 0x14056466a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3025;

    // 0x140564682: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1405646d6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405646fd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3264;

    // 0x140564750: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x5a;
    *(uint8_t*)0x7fff001fed56 = 0xaa;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xf8;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v3376;

    // 0x14056475d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xa5;
    *(uint8_t*)0x7fff001fed66 = 0x54;
    *(uint8_t*)0x7fff001fed65 = 0x93;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7;
    *(uint8_t*)0x7fff001fed62 = 0x9d;
    *(uint8_t*)0x7fff001fed61 = 0xa;
    *(uint64_t*)0x7fff001fed60 = v3396;

    // 0x14056476c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t256;
    *(uint8_t*)0x7fff001fed6e = t257;
    *(uint8_t*)0x7fff001fed6d = t258;
    *(uint8_t*)0x7fff001fed6c = t259;
    *(uint8_t*)0x7fff001fed6b = t260;
    *(uint8_t*)0x7fff001fed6a = t261;
    *(uint8_t*)0x7fff001fed69 = t262;
    *(uint64_t*)0x7fff001fed68 = v3417;

    // 0x140564780: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x20;
    *(uint8_t*)0x7fff001fecfe = 0x7e;
    *(uint8_t*)0x7fff001fecfd = 0x3e;
    *(uint8_t*)0x7fff001fecfc = 0xe;
    *(uint8_t*)0x7fff001fecfb = 0x42;
    *(uint8_t*)0x7fff001fecfa = 0x78;
    *(uint8_t*)0x7fff001fecf9 = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v3438;

    // 0x14056478a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xdf;
    *(uint8_t*)0x7fff001fed1e = 0x81;
    *(uint8_t*)0x7fff001fed1d = 0x41;
    *(uint8_t*)0x7fff001fed1c = 0xf2;
    *(uint8_t*)0x7fff001fed1b = 0xbd;
    *(uint8_t*)0x7fff001fed1a = 0x68;
    *(uint8_t*)0x7fff001fed19 = 0xe;
    *(uint64_t*)0x7fff001fed18 = v3456;

    // 0x14056479c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t263;
    *(uint8_t*)0x7fff001fed06 = t264;
    *(uint8_t*)0x7fff001fed05 = t265;
    *(uint8_t*)0x7fff001fed04 = t266;
    *(uint8_t*)0x7fff001fed03 = t267;
    *(uint8_t*)0x7fff001fed02 = t268;
    *(uint8_t*)0x7fff001fed01 = t269;
    *(uint64_t*)0x7fff001fed00 = v3477;

    // 0x1405647b7: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x432251f51da97c15;

    // 0x1405647ba: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1405647ca: cmp r14, r8
    *(bytes<0>*)<sym> = 0x432251f51da97c16;

    // 0x1405647d0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3535;

    // 0x14056480c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3597;

    // 0x14056483b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0x1a;
    *(uint8_t*)0x7fff001fedbd = 0xb2;
    *(uint8_t*)0x7fff001fedbc = 0x42;
    *(uint8_t*)0x7fff001fedbb = 0x45;
    *(uint8_t*)0x7fff001fedba = 0x79;
    *(uint8_t*)0x7fff001fedb9 = 0x20;
    *(uint64_t*)0x7fff001fedb8 = v3662;

    // 0x140564844: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t270;
    *(uint8_t*)0x7fff001fee1e = t271;
    *(uint8_t*)0x7fff001fee1d = t272;
    *(uint8_t*)0x7fff001fee1c = t273;
    *(uint8_t*)0x7fff001fee1b = t274;
    *(uint8_t*)0x7fff001fee1a = t275;
    *(uint8_t*)0x7fff001fee19 = t276;
    *(uint64_t*)0x7fff001fee18 = v3675;

    // 0x140564852: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v3690;

    // 0x140564856: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140564862: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t284;
    *(uint8_t*)0x7fff001fed8e = t285;
    *(uint8_t*)0x7fff001fed8d = t286;
    *(uint8_t*)0x7fff001fed8c = t287;
    *(uint8_t*)0x7fff001fed8b = t288;
    *(uint8_t*)0x7fff001fed8a = t289;
    *(uint8_t*)0x7fff001fed89 = t290;
    *(uint64_t*)0x7fff001fed88 = v3714;

    // 0x140564871: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3727;

    // 0x140564880: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t291;
    *(uint8_t*)0x7fff001fed46 = t292;
    *(uint8_t*)0x7fff001fed45 = t293;
    *(uint8_t*)0x7fff001fed44 = t294;
    *(uint8_t*)0x7fff001fed43 = t295;
    *(uint8_t*)0x7fff001fed42 = t296;
    *(uint8_t*)0x7fff001fed41 = t297;
    *(uint64_t*)0x7fff001fed40 = v3740;

    // 0x14056488f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t298;
    *(uint8_t*)0x7fff001fed2e = t299;
    *(uint8_t*)0x7fff001fed2d = t300;
    *(uint8_t*)0x7fff001fed2c = t301;
    *(uint8_t*)0x7fff001fed2b = t302;
    *(uint8_t*)0x7fff001fed2a = t303;
    *(uint8_t*)0x7fff001fed29 = t304;
    *(uint64_t*)0x7fff001fed28 = v3753;

    // 0x1405648a6: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t305;
    *(uint8_t*)0x7fff001fed16 = t306;
    *(uint8_t*)0x7fff001fed15 = t307;
    *(uint8_t*)0x7fff001fed14 = t308;
    *(uint8_t*)0x7fff001fed13 = t309;
    *(uint8_t*)0x7fff001fed12 = t310;
    *(uint8_t*)0x7fff001fed11 = t311;
    *(uint64_t*)0x7fff001fed10 = v3768;

    // 0x1405648b5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x75;
    *(uint8_t*)0x7fff001fed36 = 0x80;
    *(uint8_t*)0x7fff001fed35 = 0x55;
    *(uint8_t*)0x7fff001fed34 = 0x3a;
    *(uint8_t*)0x7fff001fed33 = 0xb7;
    *(uint8_t*)0x7fff001fed32 = 0xf1;
    *(uint8_t*)0x7fff001fed31 = 0xa5;
    *(uint64_t*)0x7fff001fed30 = v3781;

    // 0x1405648c6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3796;

    // 0x1405648d1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3809;

    // 0x1405648dc: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3826;

    // 0x140564967: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x2;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v3977;

    // 0x1405649ed: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t312;
    *(uint8_t*)0x7fff001fed3e = t313;
    *(uint8_t*)0x7fff001fed3d = t314;
    *(uint8_t*)0x7fff001fed3c = t315;
    *(uint8_t*)0x7fff001fed3b = t316;
    *(uint8_t*)0x7fff001fed3a = t317;
    *(uint8_t*)0x7fff001fed39 = t318;
    *(uint64_t*)0x7fff001fed38 = v3766;

    // 0x140564a37: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4220;

    // 0x140564a82: cmp rbx, rcx
    *(bytes<0>*)<sym> = t319;

    // 0x140564a88: and eax, edi
    *(bytes<0>*)<sym> = t320;

    // 0x140564a91: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3893;

    // 0x140564a9e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4359;

    // 0x140564bb7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4681;

    // 0x140564bca: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140564bd4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4713;

    // 0x140564c04: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x33;
    *(uint8_t*)0x7fff001fed7e = 0x6b;
    *(uint8_t*)0x7fff001fed7d = 0xd;
    *(uint8_t*)0x7fff001fed7c = 0xf5;
    *(uint8_t*)0x7fff001fed7b = 0x1a;
    *(uint8_t*)0x7fff001fed7a = 0x53;
    *(uint8_t*)0x7fff001fed79 = 0x4b;
    *(uint64_t*)0x7fff001fed78 = v4782;

    // 0x140564c55: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x7d;
    *(uint8_t*)0x7fff001fed5e = 0x56;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0xf5;
    *(uint8_t*)0x7fff001fed5b = 0xd2;
    *(uint8_t*)0x7fff001fed5a = 0x9e;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v4879;

    // 0x140564c6c: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t321;
    *(uint8_t*)0x7fff001fedf6 = t322;
    *(uint8_t*)0x7fff001fedf5 = t323;
    *(uint8_t*)0x7fff001fedf4 = t324;
    *(uint8_t*)0x7fff001fedf3 = t325;
    *(uint8_t*)0x7fff001fedf2 = t326;
    *(uint8_t*)0x7fff001fedf1 = t327;
    *(uint64_t*)0x7fff001fedf0 = v4399;

    // 0x140564c83: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4945;

    // 0x140564d08: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5112;

    // 0x140564d1f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf4735d400a348ab;

    // 0x140564d67: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x542918c980f2c8a5;

    // 0x140564da7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xba228b95fa5336fe;

    // 0x140564dea: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x5a;
    *(uint8_t*)0x7fff001fede6 = 0xda;
    *(uint8_t*)0x7fff001fede5 = 0xfe;
    *(uint8_t*)0x7fff001fede4 = 0xae;
    *(uint8_t*)0x7fff001fede3 = 0xb0;
    *(uint8_t*)0x7fff001fede2 = 0x6b;
    *(uint8_t*)0x7fff001fede1 = 0x80;
    *(uint64_t*)0x7fff001fede0 = v5387;

    // 0x140564e2c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5369;

    // 0x140564e36: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t328;
    *(uint8_t*)0x7fff001fee06 = t329;
    *(uint8_t*)0x7fff001fee05 = t330;
    *(uint8_t*)0x7fff001fee04 = t331;
    *(uint8_t*)0x7fff001fee03 = t332;
    *(uint8_t*)0x7fff001fee02 = t333;
    *(uint8_t*)0x7fff001fee01 = t334;
    *(uint64_t*)0x7fff001fee00 = v5508;

    // 0x140564e3e: lea eax, [rdx + 0x28]
    *(bytes<0>*)<sym> = t335;

    // 0x140564e47: and eax, r14d
    *(bytes<0>*)<sym> = t336;

    // 0x140564e56: cmp eax, 0x28
    *(bytes<0>*)<sym> = t337;

    // 0x140564e5d: add esi, edi
    *(bytes<0>*)<sym> = t338;

    // 0x140564e6f: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t339;

    // 0x140564e78: and eax, edi
    *(bytes<0>*)<sym> = t340;

    // 0x140564e7a: add eax, r8d
    *(bytes<0>*)<sym> = t341;

    // 0x140564ee9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5749;

    // 0x140564ef1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5767;

    // 0x140564f02: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5787;

    // 0x140564f18: and r8d, 0x242cee
    *(bytes<0>*)<sym> = t342;

    // 0x140564f22: cmp rsi, rax
    *(bytes<0>*)<sym> = t343;

    // 0x140564f29: or r15d, r8d
    *(bytes<0>*)<sym> = t344;

    // 0x140564f2c: cmp rax, rbx
    *(bytes<0>*)<sym> = t345;

    // 0x140564f2f: adc edi, 0
    *(bytes<0>*)<sym> = t346;

    // 0x140564f32: sub edi, r15d
    *(bytes<0>*)<sym> = t347;

    // 0x140564f35: add edi, 0x321677
    *(bytes<0>*)<sym> = t348;

    // 0x140564f71: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v5976;

    // 0x140564fd0: mov esi, r12d
    *(bytes<0>*)<sym> = t356;

    // 0x140564fd3: and esi, r14d
    *(bytes<0>*)<sym> = t357;

    // 0x140564fd6: mov eax, r12d
    *(bytes<0>*)<sym> = t356;

    // 0x140564fd9: and eax, 0x2096ae
    *(bytes<0>*)<sym> = t358;

    // 0x140564fde: add eax, eax
    *(bytes<0>*)<sym> = t359;

    // 0x140564fe0: lea r15d, [r12 + 0x6096ae]
    *(bytes<0>*)<sym> = t360;

    // 0x140564fe8: and r15d, r14d
    *(bytes<0>*)<sym> = t361;

    // 0x140564feb: neg eax
    *(bytes<0>*)<sym> = t362;

    // 0x140564fed: add eax, r12d
    *(bytes<0>*)<sym> = t363;

    // 0x140564ff0: add eax, 0x6096ae
    *(bytes<0>*)<sym> = t364;

    // 0x140564ff5: and eax, r14d
    *(bytes<0>*)<sym> = t365;

    // 0x140564fff: mov ebx, edi
    *(bytes<0>*)<sym> = t366;

    // 0x140565001: and ebx, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x14056500b: and r9d, 0x437339
    *(bytes<0>*)<sym> = t368;

    // 0x140565014: cmp eax, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x14056501a: cmp r15d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x14056501d: adc edi, 0x61b99c
    *(bytes<0>*)<sym> = t371;

    // 0x140565025: sub esi, r9d
    *(bytes<0>*)<sym> = t372;

    // 0x140565028: sub esi, edx
    *(bytes<0>*)<sym> = t373;

    // 0x140565034: and r15d, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x140565037: and edi, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x140565045: and r12d, 0x3b733
    *(bytes<0>*)<sym> = t376;

    // 0x14056504e: cmp r15d, edi
    *(bytes<0>*)<sym> = t377;

    // 0x140565069: mov qword ptr [r11 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x43;
    *(uint64_t*)0x7fff001ff008 = v6348;

    // 0x14056506d: add r9d, edx
    *(bytes<0>*)<sym> = t378;

    // 0x140565070: neg r9d
    *(bytes<0>*)<sym> = t379;

    // 0x140565076: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t380;

    // 0x140565081: and r15d, edx
    *(bytes<0>*)<sym> = t381;

    // 0x140565084: or r15d, eax
    *(bytes<0>*)<sym> = t382;

    // 0x140565087: add r15d, r12d
    *(bytes<0>*)<sym> = t383;

    // 0x14056508a: cmp edi, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x140565094: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t385;
    *(uint8_t*)0x7fff001fee46 = t386;
    *(uint8_t*)0x7fff001fee45 = t387;
    *(uint8_t*)0x7fff001fee44 = t388;
    *(uint8_t*)0x7fff001fee43 = t389;
    *(uint8_t*)0x7fff001fee42 = t390;
    *(uint8_t*)0x7fff001fee41 = t391;
    *(uint64_t*)0x7fff001fee40 = v6432;

    // 0x14056509b: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
    *(uint64_t*)0x7fff001fee48 = v6445;

    // 0x14056509f: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6097;

    // 0x1405650a6: adc ecx, 0
    *(bytes<0>*)<sym> = t399;

    // 0x1405650a9: sub ecx, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x1405650b9: add ecx, 0x3db99
    *(bytes<0>*)<sym> = t401;

    // 0x1405650cd: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5965;

    // 0x1405650d7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6536;

    // 0x1405650fd: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v6593;

    // 0x14056514d: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xf3;
    *(uint8_t*)0x7fff001fee1e = 0x21;
    *(uint8_t*)0x7fff001fee1d = 0x2b;
    *(uint8_t*)0x7fff001fee1c = 0xf;
    *(uint8_t*)0x7fff001fee1b = 0x28;
    *(uint8_t*)0x7fff001fee1a = 0xe0;
    *(uint8_t*)0x7fff001fee19 = 0xd8;
    *(uint64_t*)0x7fff001fee18 = v6661;

    // 0x14056519b: mov qword ptr [rbx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t409;
    *(uint8_t*)0x7fff001fef46 = t410;
    *(uint8_t*)0x7fff001fef45 = t411;
    *(uint8_t*)0x7fff001fef44 = t412;
    *(uint8_t*)0x7fff001fef43 = t413;
    *(uint8_t*)0x7fff001fef42 = t414;
    *(uint8_t*)0x7fff001fef41 = t415;
    *(uint64_t*)0x7fff001fef40 = v6765;

    // 0x1405652a6: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t416;
    *(uint8_t*)0x7fff001fef66 = t417;
    *(uint8_t*)0x7fff001fef65 = t418;
    *(uint8_t*)0x7fff001fef64 = t419;
    *(uint8_t*)0x7fff001fef63 = t420;
    *(uint8_t*)0x7fff001fef62 = t421;
    *(uint8_t*)0x7fff001fef61 = t422;
    *(uint64_t*)0x7fff001fef60 = v7055;

    // 0x1405652ce: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t423;
    *(uint8_t*)0x7fff001fef9e = t424;
    *(uint8_t*)0x7fff001fef9d = t425;
    *(uint8_t*)0x7fff001fef9c = t426;
    *(uint8_t*)0x7fff001fef9b = t427;
    *(uint8_t*)0x7fff001fef9a = t428;
    *(uint8_t*)0x7fff001fef99 = t429;
    *(uint64_t*)0x7fff001fef98 = v7101;

    // 0x140565331: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v7216;

    // 0x140565389: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7319;

    // 0x140445508: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x14044550d;

    // 0x140445515: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x140445519;

    // 0x140024387: push r15
    *(uint8_t*)0x7fff001feff7 = t430;
    *(uint8_t*)0x7fff001feff6 = t431;
    *(uint8_t*)0x7fff001feff5 = t432;
    *(uint8_t*)0x7fff001feff4 = t433;
    *(uint8_t*)0x7fff001feff3 = t434;
    *(uint8_t*)0x7fff001feff2 = t435;
    *(uint8_t*)0x7fff001feff1 = t436;
    *(uint64_t*)0x7fff001feff0 = v7532;

    // 0x140024389: push r14
    *(uint8_t*)0x7fff001fefef = t437;
    *(uint8_t*)0x7fff001fefee = t438;
    *(uint8_t*)0x7fff001fefed = t439;
    *(uint8_t*)0x7fff001fefec = t440;
    *(uint8_t*)0x7fff001fefeb = t441;
    *(uint8_t*)0x7fff001fefea = t442;
    *(uint8_t*)0x7fff001fefe9 = t443;
    *(uint64_t*)0x7fff001fefe8 = v7508;

    // 0x14002438b: push rsi
    *(uint8_t*)0x7fff001fefe7 = t444;
    *(uint8_t*)0x7fff001fefe6 = t445;
    *(uint8_t*)0x7fff001fefe5 = t446;
    *(uint8_t*)0x7fff001fefe4 = t447;
    *(uint8_t*)0x7fff001fefe3 = t448;
    *(uint8_t*)0x7fff001fefe2 = t449;
    *(uint8_t*)0x7fff001fefe1 = t450;
    *(uint64_t*)0x7fff001fefe0 = v7516;

    // 0x14002438c: push rdi
    *(uint8_t*)0x7fff001fefdf = t451;
    *(uint8_t*)0x7fff001fefde = t452;
    *(uint8_t*)0x7fff001fefdd = t453;
    *(uint8_t*)0x7fff001fefdc = t454;
    *(uint8_t*)0x7fff001fefdb = t455;
    *(uint8_t*)0x7fff001fefda = t456;
    *(uint8_t*)0x7fff001fefd9 = t457;
    *(uint64_t*)0x7fff001fefd8 = v7548;

    // 0x14002438d: push rbx
    *(uint8_t*)0x7fff001fefd7 = t458;
    *(uint8_t*)0x7fff001fefd6 = t459;
    *(uint8_t*)0x7fff001fefd5 = t460;
    *(uint8_t*)0x7fff001fefd4 = t461;
    *(uint8_t*)0x7fff001fefd3 = t462;
    *(uint8_t*)0x7fff001fefd2 = t463;
    *(uint8_t*)0x7fff001fefd1 = t464;
    *(uint64_t*)0x7fff001fefd0 = v7546;

    // 0x1400243ca: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fefcf = t465;
    *(uint8_t*)0x7fff001fefce = t466;
    *(uint8_t*)0x7fff001fefcd = t467;
    *(uint8_t*)0x7fff001fefcc = t468;
    *(uint8_t*)0x7fff001fefcb = t469;
    *(uint8_t*)0x7fff001fefca = t470;
    *(uint8_t*)0x7fff001fefc9 = t471;
    *(uint64_t*)0x7fff001fefc8 = v7648;

    // 0x1400243cf: test rax, rax
    *(bytes<0>*)<sym> = v7648;

    // 0x1400243d8: cmp byte ptr [rcx + 1], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400243e2: sub ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x1400243e4: imul eax, r14d, 0x2aaa
    *(bytes<0>*)<sym> = t473;

    // 0x1400243eb: xor eax, 0x6419
    *(bytes<0>*)<sym> = t474;

    // 0x1400243f0: add eax, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1400243fd: mov word ptr [rdx], cx
    *(uint8_t*)0x7fff001fefc1 = t476;
    *(uint8_t*)0x7fff001fefc0 = t477;
    *(uint16_t*)0x7fff001fefc0 = t478;

    // 0x140024400: mov word ptr [rdx + 2], ax
    *(uint8_t*)0x7fff001fefc3 = t479;
    *(uint8_t*)0x7fff001fefc2 = t480;
    *(uint16_t*)0x7fff001fefc2 = t481;

    // 0x14002444c: call r10
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x2;
    *(uint8_t*)0x7fff001fef79 = 0x44;
    *(uint64_t*)0x7fff001fef78 = 0x14002444f;

    // 0x221f21ff83dede8f: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t482;
    *(uint8_t*)0x4b583bfe24c76d45 = t482;

    // 0x221f21ff83dede91: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t483;
    *(uint8_t*)0x4b583bfe24c76d45 = t483;

    // 0x221f21ff83dede93: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t484;
    *(uint8_t*)0x4b583bfe24c76d45 = t484;

    // 0x221f21ff83dede95: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t485;
    *(uint8_t*)0x4b583bfe24c76d45 = t485;

    // 0x221f21ff83dede97: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t486;
    *(uint8_t*)0x4b583bfe24c76d45 = t486;

    // 0x221f21ff83dede99: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t487;
    *(uint8_t*)0x4b583bfe24c76d45 = t487;

    // 0x221f21ff83dede9b: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t488;
    *(uint8_t*)0x4b583bfe24c76d45 = t488;

    // 0x221f21ff83dede9d: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t489;
    *(uint8_t*)0x4b583bfe24c76d45 = t489;

    // 0x221f21ff83dede9f: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t490;
    *(uint8_t*)0x4b583bfe24c76d45 = t490;

    // 0x221f21ff83dedea1: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t491;
    *(uint8_t*)0x4b583bfe24c76d45 = t491;

    // 0x221f21ff83dedea3: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t492;
    *(uint8_t*)0x4b583bfe24c76d45 = t492;

    // 0x221f21ff83dedea5: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t493;
    *(uint8_t*)0x4b583bfe24c76d45 = t493;

    // 0x221f21ff83dedea7: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t494;
    *(uint8_t*)0x4b583bfe24c76d45 = t494;

    // 0x221f21ff83dedea9: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t495;
    *(uint8_t*)0x4b583bfe24c76d45 = t495;

    // 0x221f21ff83dedeab: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t496;
    *(uint8_t*)0x4b583bfe24c76d45 = t496;

    // 0x221f21ff83dedead: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t497;
    *(uint8_t*)0x4b583bfe24c76d45 = t497;

    // 0x221f21ff83dedeaf: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t498;
    *(uint8_t*)0x4b583bfe24c76d45 = t498;

    // 0x221f21ff83dedeb1: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t499;
    *(uint8_t*)0x4b583bfe24c76d45 = t499;

    // 0x221f21ff83dedeb3: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t500;
    *(uint8_t*)0x4b583bfe24c76d45 = t500;

    // 0x221f21ff83dedeb5: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t501;
    *(uint8_t*)0x4b583bfe24c76d45 = t501;

    // 0x221f21ff83dedeb7: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t502;
    *(uint8_t*)0x4b583bfe24c76d45 = t502;

    // 0x221f21ff83dedeb9: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t503;
    *(uint8_t*)0x4b583bfe24c76d45 = t503;

    // 0x221f21ff83dedebb: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t504;
    *(uint8_t*)0x4b583bfe24c76d45 = t504;

    // 0x221f21ff83dedebd: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t505;
    *(uint8_t*)0x4b583bfe24c76d45 = t505;

    // 0x221f21ff83dedebf: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t506;
    *(uint8_t*)0x4b583bfe24c76d45 = t506;

    // 0x221f21ff83dedec1: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t507;
    *(uint8_t*)0x4b583bfe24c76d45 = t507;

    // 0x221f21ff83dedec3: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t508;
    *(uint8_t*)0x4b583bfe24c76d45 = t508;

    // 0x221f21ff83dedec5: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t509;
    *(uint8_t*)0x4b583bfe24c76d45 = t509;

    // 0x221f21ff83dedec7: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t510;
    *(uint8_t*)0x4b583bfe24c76d45 = t510;

    // 0x221f21ff83dedec9: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t511;
    *(uint8_t*)0x4b583bfe24c76d45 = t511;

    // 0x221f21ff83dedecb: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t512;
    *(uint8_t*)0x4b583bfe24c76d45 = t512;

    // 0x221f21ff83dedecd: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t513;
    *(uint8_t*)0x4b583bfe24c76d45 = t513;

    // 0x221f21ff83dedecf: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t514;
    *(uint8_t*)0x4b583bfe24c76d45 = t514;

    // 0x221f21ff83deded1: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t515;
    *(uint8_t*)0x4b583bfe24c76d45 = t515;

    // 0x221f21ff83deded3: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t516;
    *(uint8_t*)0x4b583bfe24c76d45 = t516;

    // 0x221f21ff83deded5: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t517;
    *(uint8_t*)0x4b583bfe24c76d45 = t517;

    // 0x221f21ff83deded7: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t518;
    *(uint8_t*)0x4b583bfe24c76d45 = t518;

    // 0x221f21ff83deded9: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t519;
    *(uint8_t*)0x4b583bfe24c76d45 = t519;

    // 0x221f21ff83dededb: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t520;
    *(uint8_t*)0x4b583bfe24c76d45 = t520;

    // 0x221f21ff83dededd: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t521;
    *(uint8_t*)0x4b583bfe24c76d45 = t521;

    // 0x221f21ff83dededf: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t522;
    *(uint8_t*)0x4b583bfe24c76d45 = t522;

    // 0x221f21ff83dedee1: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t523;
    *(uint8_t*)0x4b583bfe24c76d45 = t523;

    // 0x221f21ff83dedee3: add byte ptr [rax], al
    *(uint8_t*)0x4b583bfe24c76d45 = t524;
    *(uint8_t*)0x4b583bfe24c76d45 = t524;
```
