# Devirtualized pseudocode — chain driver_1403f0058

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f0058` |
| seed | `0x118bd2b50f2a18ea` |
| insns_emulated | `3552` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x682be9533f97f1a1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 934 |
| raw mem_writes | 6190 |
| stmts after lifting | 2200 |
| constant-only writes before fold | 1201 |
| constant-only writes after fold  | 1201 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 618 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x682be9533f97de11
   rcx = 0xd3aa9fc96763524c
   rdx = 0xf6e0c82d27db6bdb
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x682be9533f97f1a3
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3270 * v3221)
    t3 = (v3278 ^ v3276)
    t4 = (v3280 * v3276)
    t5 = (v3291 >> 0x3c)
    t6 = (v3300 >> 0x20)
    t7 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
    t8 = (v3318 ^ v3316)
    t9 = (v3320 * v3316)
   t10 = (v3331 >> 0x3c)
   t11 = (v3340 >> 0x20)
   t12 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t13 = (v3309 ^ v3287)
   t14 = (v3356 * v3276)
   t15 = (v3349 ^ v3327)
   t16 = (v3367 * v3316)
   t17 = (v3374 ^ v3363)
   t18 = (v3385 ^ v3378)
   t19 = (v3418 ^ v3405)
   t20 = (v3420 * v3405)
   t21 = (v3431 >> 0x3c)
   t22 = (v3440 >> 0x20)
   t23 = (v3442 >> (zext<64>(extract<7:0>(v3433)) & 0x3f))
   t24 = (v3449 ^ v3427)
   t25 = (v3456 * v3405)
   t26 = (v3463 ^ v3363)
   t27 = (v3485 ^ v3478)
   t28 = (v3496 ^ v3494)
   t29 = (v3498 * v3494)
   t30 = (v3509 >> 0x3c)
   t31 = (v3518 >> 0x20)
   t32 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t33 = (v3527 ^ v3505)
   t34 = (v3534 * v3494)
   t35 = (v3541 ^ v3363)
   t36 = (v3552 ^ v3545)
   t37 = concat(0x0, ((v3566 == 1) ? 0x1 : 0x0))
   t38 = (v3487 | v3387)
   t39 = (v3962 + v3952)
   t40 = concat(extract<63:8>(v3964), 0x1)
   t41 = (v3561 | v3900)
   t42 = concat(0x0, ((v4041 == 0) ? 0x1 : 0x0))
   t43 = concat(0x0, (((v4041 == 0) ? 0x1 : 0x0) | 0x1))
   t44 = concat(0x0, ((((v4041 == 0) ? 0x1 : 0x0) | 0x1) & 0x75))
   t45 = zext<?>(v4060)
   t46 = (v4070 * v4063)
   t47 = (v4076 + v4072)
   t48 = (v4086 * v4063)
   t49 = (v4078 * 0x600000000400)
   t50 = (v4107 + v4088)
   t51 = (v4109 * v2053)
   t52 = concat(0x0, ((v5135 == 1) ? 0x1 : 0x0))
   t53 = (v5159 ^ v5157)
   t54 = (v5161 * v5157)
   t55 = (v5172 >> 0x3c)
   t56 = (v5181 >> 0x20)
   t57 = (v5183 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t58 = (v5190 ^ v5168)
   t59 = (v5197 * v5157)
   t60 = (v5204 ^ v3363)
   t61 = (v5271 + v5223)
   t62 = zext<?>(v5442)
   t63 = zext<?>(v5445)
   t64 = (v5446 + v5446)
   t65 = (v5440 + v5461)
   t66 = (v5463 - v5453)
   t67 = (v5467 & v5528)
   t68 = (v5537 >> 0x21)
   t69 = (v5546 >> 0x20)
   t70 = zext<?>(v5555)
   t71 = zext<?>(v5571)
   t72 = (v5469 & v5528)
   t73 = zext<?>(v5595)
   t74 = zext<?>(v5604)
   t75 = (v5605 << 0x21)
   t76 = (v5580 + v3952)
   t77 = (v5620 + v5613)
   t78 = (v4210 >> 0x25)
   t79 = zext<?>(v5763)
   t80 = zext<?>(v5766)
   t81 = (v5738 & v5774)
   t82 = zext<?>(v5844)
   t83 = (v5857 >> 0x15)
   t84 = zext<?>(v5889)
   t85 = zext<?>(v5897)
   t86 = (v5905 >> 0x16)
   t87 = zext<?>(v5923)
   t88 = zext<?>(v5926)
   t89 = (v5986 << 0x16)
   t90 = (v5898 | v5996)
   t91 = (v5761 >> 0x2b)
   t92 = zext<?>(v6056)
   t93 = zext<?>(v6064)
   t94 = (v6033 >> 0x2c)
   t95 = concat(0x0, (((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6127)
   t97 = zext<?>(v6206)
   t98 = zext<?>(v6215)
   t99 = (v6224 << 0x2c)
  t100 = (v6003 & v6239)
  t101 = (v6241 | v6232)
  t102 = (v6346 - v6270)
  t103 = (v6520 - v6270)
  t104 = -(v6270)
  t105 = (v6606 * v6608)
  t106 = (v6608 + v6614)
  t107 = (v6610 + v6614)
  t108 = zext<?>(v6698)
  t109 = zext<?>(v6701)
  t110 = zext<?>(v6709)
  t111 = zext<?>(v6718)
  t112 = zext<?>(v6721)
  t113 = zext<?>(v6729)
  t114 = zext<?>(v6738)
  t115 = zext<?>(v6747)
  t116 = zext<?>(v6756)
  t117 = (v6764 >> 0x16)
  t118 = (v6773 >> 0x15)
  t119 = zext<?>(v6782)
  t120 = concat(0x0, ((v6799 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (((~(v6816) & ~(v6820)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6824)
  t123 = zext<?>(v6835)
  t124 = zext<?>(v6840)
  t125 = zext<?>(v6848)
  t126 = zext<?>(v6857)
  t127 = zext<?>(v6866)
  t128 = (v6858 << 0x16)
  t129 = (v6757 | v6874)
  t130 = (v6888 >> 0x2c)
  t131 = (v6696 >> 0x2b)
  t132 = zext<?>(v6904)
  t133 = concat(0x0, ((v6921 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, ((v6941 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6945)
  t136 = zext<?>(v6953)
  t137 = zext<?>(v6968)
  t138 = concat(0x0, ((v6974 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6978)
  t140 = concat(0x0, (((~(v6995) & ~(v6999)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7092)
  t142 = zext<?>(v7100)
  t143 = zext<?>(v7109)
  t144 = zext<?>(v7118)
  t145 = (v6881 & v7127)
  t146 = zext<?>(v7136)
  t147 = (v7137 << 0x2c)
  t148 = (v7129 | v7145)
  t149 = (v7159 * v7161)
  t150 = (v7163 - v7152)
  t151 = (v7161 - v7181)
  t152 = (v7205 - v7181)
  t153 = (v7313 - v7315)
  t154 = (v7348 - v7152)
  t155 = (v7305 - v7152)
  t156 = (v7895 * v7893)
  t157 = (v7901 >> 0x20)
  t158 = (v7910 >> 0x3c)
  t159 = (v7903 >> (zext<64>(extract<7:0>(v7912)) & 0x3f))
  t160 = (v7919 ^ v7897)
  t161 = (v7926 * v7893)
  t162 = (v7933 ^ v7811)
  t163 = (v7957 * v7937)
  t164 = (v7963 ^ v7811)
  t165 = (v7965 ^ v7959)
  t166 = (v7937 * v7891)
  t167 = (v7983 - v7979)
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
  t252 = extract<63:56>(v3221)
  t253 = extract<55:48>(v3221)
  t254 = extract<47:40>(v3221)
  t255 = extract<39:32>(v3221)
  t256 = extract<31:24>(v3221)
  t257 = extract<23:16>(v3221)
  t258 = extract<15:8>(v3221)
  t259 = extract<63:56>(v3387)
  t260 = extract<55:48>(v3387)
  t261 = extract<47:40>(v3387)
  t262 = extract<39:32>(v3387)
  t263 = extract<31:24>(v3387)
  t264 = extract<23:16>(v3387)
  t265 = extract<15:8>(v3387)
  t266 = extract<63:56>(v3272)
  t267 = extract<55:48>(v3272)
  t268 = extract<47:40>(v3272)
  t269 = extract<39:32>(v3272)
  t270 = extract<31:24>(v3272)
  t271 = extract<23:16>(v3272)
  t272 = extract<15:8>(v3272)
  t273 = extract<63:56>(v3363)
  t274 = extract<55:48>(v3363)
  t275 = extract<47:40>(v3363)
  t276 = extract<39:32>(v3363)
  t277 = extract<31:24>(v3363)
  t278 = extract<23:16>(v3363)
  t279 = extract<15:8>(v3363)
  t280 = extract<63:56>(v3964)
  t281 = extract<55:48>(v3964)
  t282 = extract<47:40>(v3964)
  t283 = extract<39:32>(v3964)
  t284 = extract<31:24>(v3964)
  t285 = extract<23:16>(v3964)
  t286 = extract<15:8>(v3964)
  t287 = ((((v4041 == 0) ? 0x1 : 0x0) | 0x1) & 0x75)
  t288 = zext<?>(v4059)
  t289 = extract<63:56>(v4092)
  t290 = extract<55:48>(v4092)
  t291 = extract<47:40>(v4092)
  t292 = extract<39:32>(v4092)
  t293 = extract<31:24>(v4092)
  t294 = extract<23:16>(v4092)
  t295 = extract<15:8>(v4092)
  t296 = extract<63:56>(v4117)
  t297 = extract<55:48>(v4117)
  t298 = extract<47:40>(v4117)
  t299 = extract<39:32>(v4117)
  t300 = extract<31:24>(v4117)
  t301 = extract<23:16>(v4117)
  t302 = extract<15:8>(v4117)
  t303 = extract<63:56>(v4145)
  t304 = extract<55:48>(v4145)
  t305 = extract<47:40>(v4145)
  t306 = extract<39:32>(v4145)
  t307 = extract<31:24>(v4145)
  t308 = extract<23:16>(v4145)
  t309 = extract<15:8>(v4145)
  t310 = extract<63:56>(v4158)
  t311 = extract<55:48>(v4158)
  t312 = extract<47:40>(v4158)
  t313 = extract<39:32>(v4158)
  t314 = extract<31:24>(v4158)
  t315 = extract<23:16>(v4158)
  t316 = extract<15:8>(v4158)
  t317 = extract<63:56>(v4171)
  t318 = extract<55:48>(v4171)
  t319 = extract<47:40>(v4171)
  t320 = extract<39:32>(v4171)
  t321 = extract<31:24>(v4171)
  t322 = extract<23:16>(v4171)
  t323 = extract<15:8>(v4171)
  t324 = extract<63:56>(v4184)
  t325 = extract<55:48>(v4184)
  t326 = extract<47:40>(v4184)
  t327 = extract<39:32>(v4184)
  t328 = extract<31:24>(v4184)
  t329 = extract<23:16>(v4184)
  t330 = extract<15:8>(v4184)
  t331 = extract<63:56>(v4197)
  t332 = extract<55:48>(v4197)
  t333 = extract<47:40>(v4197)
  t334 = extract<39:32>(v4197)
  t335 = extract<31:24>(v4197)
  t336 = extract<23:16>(v4197)
  t337 = extract<15:8>(v4197)
  t338 = extract<63:56>(v4212)
  t339 = extract<55:48>(v4212)
  t340 = extract<47:40>(v4212)
  t341 = extract<39:32>(v4212)
  t342 = extract<31:24>(v4212)
  t343 = extract<23:16>(v4212)
  t344 = extract<15:8>(v4212)
  t345 = extract<31:0>(v5440)
  t346 = (v5442 & 0x2d56adf6)
  t347 = (extract<31:0>(v5548) & 0x24ec8a67)
  t348 = (v5530 - v5461)
  t349 = (extract<31:0>(v5539) + zext<?>(v5565))
  t350 = (v5530 - v5580)
  t351 = (v5571 - (v5555 + zext<?>(v5589)))
  t352 = (v5595 + 0x12764533)
  t353 = extract<31:0>(v5761)
  t354 = (v5763 & 0x3fffff)
  t355 = (v5844 & 0x3fffff)
  t356 = extract<31:0>(v5907)
  t357 = (extract<31:0>(v5907) & 0x3fffff)
  t358 = (v5923 & 0x3fffff)
  t359 = (v5926 - v6056)
  t360 = extract<31:0>(v6094)
  t361 = extract<31:0>(v6072)
  t362 = (v6206 + v6127)
  t363 = extract<63:56>(v6587)
  t364 = extract<55:48>(v6587)
  t365 = extract<47:40>(v6587)
  t366 = extract<39:32>(v6587)
  t367 = extract<31:24>(v6587)
  t368 = extract<23:16>(v6587)
  t369 = extract<15:8>(v6587)
  t370 = extract<31:0>(v6696)
  t371 = (v6698 & 0x1b6bdb)
  t372 = (v6701 + v6701)
  t373 = extract<31:0>((v6696 + v6694))
  t374 = (v6718 & 0x3fffff)
  t375 = -(v6709)
  t376 = (v6729 + extract<31:0>(v6696))
  t377 = (v6738 + 0x1b6bdb)
  t378 = (v6747 & 0x3fffff)
  t379 = (extract<31:0>(v6775) & 0x1693e)
  t380 = (v6721 - 0x1b6bdb)
  t381 = (v6756 - v6721)
  t382 = (extract<31:0>(v6766) + extract<31:0>(v6805))
  t383 = extract<31:0>((v6825 + v6833))
  t384 = (v6835 & 0x3fffff)
  t385 = (v6835 - v6782)
  t386 = (v6848 - extract<31:0>(v6822))
  t387 = (0x3fffff & v6857)
  t388 = (extract<31:0>(v6897) & 0xedc19)
  t389 = (v6840 - 0x20b49f)
  t390 = (v6824 & 0x3fffff)
  t391 = (extract<31:0>(v6943) & extract<31:0>(v6805))
  t392 = (v6945 | extract<31:0>(v6927))
  t393 = (v6782 | extract<31:0>(v6822))
  t394 = (extract<31:0>(v6976) & extract<31:0>(v6822))
  t395 = (v6866 - v6840)
  t396 = extract<63:56>(v6551)
  t397 = extract<55:48>(v6551)
  t398 = extract<47:40>(v6551)
  t399 = extract<39:32>(v6551)
  t400 = extract<31:24>(v6551)
  t401 = extract<23:16>(v6551)
  t402 = extract<15:8>(v6551)
  t403 = extract<63:56>(v7040)
  t404 = extract<55:48>(v7040)
  t405 = extract<47:40>(v7040)
  t406 = extract<39:32>(v7040)
  t407 = extract<31:24>(v7040)
  t408 = extract<23:16>(v7040)
  t409 = extract<15:8>(v7040)
  t410 = extract<63:56>(v7053)
  t411 = extract<55:48>(v7053)
  t412 = extract<47:40>(v7053)
  t413 = extract<39:32>(v7053)
  t414 = extract<31:24>(v7053)
  t415 = extract<23:16>(v7053)
  t416 = extract<15:8>(v7053)
  t417 = extract<63:56>(v7066)
  t418 = extract<55:48>(v7066)
  t419 = extract<47:40>(v7066)
  t420 = extract<39:32>(v7066)
  t421 = extract<31:24>(v7066)
  t422 = extract<23:16>(v7066)
  t423 = extract<15:8>(v7066)
  t424 = (extract<31:0>(v7090) | v6978)
  t425 = (v7092 + v6904)
  t426 = (v6953 + extract<31:0>(v6890))
  t427 = (v7109 - v7100)
  t428 = (v7118 + 0xf6e0c)
  t429 = extract<63:56>(v7267)
  t430 = extract<55:48>(v7267)
  t431 = extract<47:40>(v7267)
  t432 = extract<39:32>(v7267)
  t433 = extract<31:24>(v7267)
  t434 = extract<23:16>(v7267)
  t435 = extract<15:8>(v7267)
  t436 = extract<63:56>(v7329)
  t437 = extract<55:48>(v7329)
  t438 = extract<47:40>(v7329)
  t439 = extract<39:32>(v7329)
  t440 = extract<31:24>(v7329)
  t441 = extract<23:16>(v7329)
  t442 = extract<15:8>(v7329)
  t443 = extract<63:56>(v7390)
  t444 = extract<55:48>(v7390)
  t445 = extract<47:40>(v7390)
  t446 = extract<39:32>(v7390)
  t447 = extract<31:24>(v7390)
  t448 = extract<23:16>(v7390)
  t449 = extract<15:8>(v7390)
  t450 = extract<63:56>(v7767)
  t451 = extract<55:48>(v7767)
  t452 = extract<47:40>(v7767)
  t453 = extract<39:32>(v7767)
  t454 = extract<31:24>(v7767)
  t455 = extract<23:16>(v7767)
  t456 = extract<15:8>(v7767)
  t457 = extract<63:56>(v7775)
  t458 = extract<55:48>(v7775)
  t459 = extract<47:40>(v7775)
  t460 = extract<39:32>(v7775)
  t461 = extract<31:24>(v7775)
  t462 = extract<23:16>(v7775)
  t463 = extract<15:8>(v7775)
  t464 = extract<63:56>(v7807)
  t465 = extract<55:48>(v7807)
  t466 = extract<47:40>(v7807)
  t467 = extract<39:32>(v7807)
  t468 = extract<31:24>(v7807)
  t469 = extract<23:16>(v7807)
  t470 = extract<15:8>(v7807)
  t471 = extract<63:56>(v7805)
  t472 = extract<55:48>(v7805)
  t473 = extract<47:40>(v7805)
  t474 = extract<39:32>(v7805)
  t475 = extract<31:24>(v7805)
  t476 = extract<23:16>(v7805)
  t477 = extract<15:8>(v7805)
  t478 = extract<63:56>(v7761)
  t479 = extract<55:48>(v7761)
  t480 = extract<47:40>(v7761)
  t481 = extract<39:32>(v7761)
  t482 = extract<31:24>(v7761)
  t483 = extract<23:16>(v7761)
  t484 = extract<15:8>(v7761)
  t485 = extract<7:0>(v7985)
  t486 = (0x2 * extract<7:0>(v7985))
  t487 = (0x3 * extract<7:0>(v7985))
  t488 = (0x4 * extract<7:0>(v7985))
  t489 = (0x5 * extract<7:0>(v7985))
  t490 = (0x6 * extract<7:0>(v7985))
  t491 = (0x7 * extract<7:0>(v7985))
  t492 = (0x8 * extract<7:0>(v7985))
  t493 = (0x9 * extract<7:0>(v7985))
  t494 = (0xa * extract<7:0>(v7985))
  t495 = (0xb * extract<7:0>(v7985))
  t496 = (0xc * extract<7:0>(v7985))
  t497 = (0xd * extract<7:0>(v7985))
  t498 = (0xe * extract<7:0>(v7985))
  t499 = (0xf * extract<7:0>(v7985))
  t500 = (0x10 * extract<7:0>(v7985))
  t501 = (0x11 * extract<7:0>(v7985))
  t502 = (0x12 * extract<7:0>(v7985))
  t503 = (0x13 * extract<7:0>(v7985))
  t504 = (0x14 * extract<7:0>(v7985))
  t505 = (0x15 * extract<7:0>(v7985))
  t506 = (0x16 * extract<7:0>(v7985))
  t507 = (0x17 * extract<7:0>(v7985))
  t508 = (0x18 * extract<7:0>(v7985))
  t509 = (0x19 * extract<7:0>(v7985))
  t510 = (0x1a * extract<7:0>(v7985))
  t511 = (0x1b * extract<7:0>(v7985))
  t512 = (0x1c * extract<7:0>(v7985))
  t513 = (0x1d * extract<7:0>(v7985))
  t514 = (0x1e * extract<7:0>(v7985))
  t515 = (0x1f * extract<7:0>(v7985))
  t516 = (0x20 * extract<7:0>(v7985))
  t517 = (0x21 * extract<7:0>(v7985))
  t518 = (0x22 * extract<7:0>(v7985))
  t519 = (0x23 * extract<7:0>(v7985))
  t520 = (0x24 * extract<7:0>(v7985))
  t521 = (0x25 * extract<7:0>(v7985))
  t522 = (0x26 * extract<7:0>(v7985))
  t523 = (0x27 * extract<7:0>(v7985))
  t524 = (0x28 * extract<7:0>(v7985))
  t525 = (0x29 * extract<7:0>(v7985))
  t526 = (0x2a * extract<7:0>(v7985))
  t527 = (0x2b * extract<7:0>(v7985))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424eebca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140712fed: mov rbp, rsp
    rbp = v2770;

    // 0x140712ff7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140712fff: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140713007: mov r11, r12
    r11 = v2673;

    // 0x140713021: mov rdx, rcx
    rdx = v2809;

    // 0x14071305c: mov r9, r8
    r9 = v2873;

    // 0x14071306c: setb bl
    rbx = t1;

    // 0x140713072: or bl, r15b
    rbx = t1;

    // 0x140713079: imul r8, rsi
    r8 = v2829;

    // 0x1407130ce: add r10, rsi
    r10 = v2935;

    // 0x1407130f9: sub rcx, rsi
    rcx = v3053;

    // 0x140713110: add r10, rsi
    r10 = v3083;

    // 0x140713113: add r10, r8
    r10 = v3091;

    // 0x140713154: sub rsi, r8
    rsi = v3156;

    // 0x140713164: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x140713175: add rcx, r8
    rcx = v3195;

    // 0x140713185: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x14071318c: mov r13, r11
    r13 = v2796;

    // 0x14071319e: add rax, r9
    rax = v3213;

    // 0x1407131af: imul rax, rcx
    rax = t2;

    // 0x1407131bd: mov r9, rax
    r9 = v3272;

    // 0x1407131c0: xor r9, rsi
    r9 = t3;

    // 0x1407131c3: imul r9, rsi
    r9 = t4;

    // 0x1407131c7: mov rcx, r9
    rcx = v3287;

    // 0x1407131ca: shr rcx, 0x3c
    rcx = t5;

    // 0x1407131ce: mov rdx, r9
    rdx = v3287;

    // 0x1407131d1: shr rdx, 0x20
    rdx = t6;

    // 0x1407131d5: shr rdx, cl
    rdx = t7;

    // 0x1407131e2: mov rbx, rax
    rbx = v3272;

    // 0x1407131e5: xor rbx, r11
    rbx = t8;

    // 0x1407131e8: imul rbx, r11
    rbx = t9;

    // 0x1407131ec: mov rcx, rbx
    rcx = v3327;

    // 0x1407131ef: shr rcx, 0x3c
    rcx = t10;

    // 0x1407131f3: mov r14, rbx
    r14 = v3327;

    // 0x1407131f6: shr r14, 0x20
    r14 = t11;

    // 0x1407131fa: shr r14, cl
    r14 = t12;

    // 0x1407131fd: xor rdx, r9
    rdx = t13;

    // 0x140713200: imul rdx, rsi
    rdx = t14;

    // 0x140713204: xor r14, rbx
    r14 = t15;

    // 0x140713207: imul r14, r11
    r14 = t16;

    // 0x14071320b: xor r14, rdx
    r14 = t17;

    // 0x140713218: xor rcx, r14
    rcx = t18;

    // 0x140713230: mov r9, rax
    r9 = v3272;

    // 0x140713233: xor r9, rsi
    r9 = t19;

    // 0x140713236: imul r9, rsi
    r9 = t20;

    // 0x14071323a: mov rcx, r9
    rcx = v3427;

    // 0x14071323d: shr rcx, 0x3c
    rcx = t21;

    // 0x140713241: mov r11, r9
    r11 = v3427;

    // 0x140713244: shr r11, 0x20
    r11 = t22;

    // 0x140713248: shr r11, cl
    r11 = t23;

    // 0x14071324b: xor r11, r9
    r11 = t24;

    // 0x14071324e: imul r11, rsi
    r11 = t25;

    // 0x140713256: xor r11, rdx
    r11 = t26;

    // 0x140713263: xor r9, r11
    r9 = t27;

    // 0x140713270: mov r11, rax
    r11 = v3272;

    // 0x140713273: xor r11, rsi
    r11 = t28;

    // 0x140713276: imul r11, rsi
    r11 = t29;

    // 0x14071327a: mov rcx, r11
    rcx = v3505;

    // 0x14071327d: shr rcx, 0x3c
    rcx = t30;

    // 0x140713281: mov r14, r11
    r14 = v3505;

    // 0x140713284: shr r14, 0x20
    r14 = t31;

    // 0x140713288: shr r14, cl
    r14 = t32;

    // 0x14071328b: xor r14, r11
    r14 = t33;

    // 0x14071328e: imul r14, rsi
    r14 = t34;

    // 0x140713292: xor r14, rdx
    r14 = t35;

    // 0x1407132a1: xor rbx, r14
    rbx = t36;

    // 0x1407132a4: sete al
    rax = t37;

    // 0x1407132ab: mov r8, qword ptr [r13 + 0xf0]
    r8 = v2406;

    // 0x1407132bc: mov r13, r8
    r13 = v3581;

    // 0x1407132bf: xor r13, r14
    r13 = v3583;

    // 0x1407132c6: mov rcx, r13
    rcx = v3594;

    // 0x1407132cd: mov r11, r13
    r11 = v3594;

    // 0x1407132e1: mov rax, r8
    rax = v3581;

    // 0x1407132e4: xor rax, rdx
    rax = v3623;

    // 0x1407132eb: mov rcx, rax
    rcx = v3634;

    // 0x1407132f2: mov rsi, rax
    rsi = v3634;

    // 0x14071330d: mov rdx, rsi
    rdx = v3681;

    // 0x140713327: mov r11, r8
    r11 = v3581;

    // 0x14071332a: xor r11, rsi
    r11 = v3703;

    // 0x140713331: mov rcx, r11
    rcx = v3714;

    // 0x140713338: mov r14, r11
    r14 = v3714;

    // 0x140713373: mov r14, r8
    r14 = v3581;

    // 0x140713376: xor r14, rsi
    r14 = v3799;

    // 0x14071337d: mov rcx, r14
    rcx = v3810;

    // 0x140713384: mov r13, r14
    r13 = v3810;

    // 0x1407133b5: mov rsi, rcx
    rsi = v3880;

    // 0x1407133bf: or r9, qword ptr [rbp - 8]
    r9 = t38;

    // 0x1407133f0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2796;

    // 0x1407133f4: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x1407133f8: add rdx, rcx
    rdx = t39;

    // 0x1407133ff: mov r13, rcx
    r13 = v3952;

    // 0x140713411: or rsi, rcx
    rsi = v3996;

    // 0x140713418: mov dl, byte ptr [rbp - 0x18]
    rdx = t40;

    // 0x14071341d: or rbx, r9
    rbx = t41;

    // 0x140713420: setne cl
    rcx = t42;

    // 0x140713423: or cl, dl
    rcx = t43;

    // 0x140713425: and cl, al
    rcx = t44;

    // 0x140713427: movzx eax, cl
    rax = t45;

    // 0x14071342a: or rax, rsi
    rax = v4061;

    // 0x140713437: imul rcx, rax
    rcx = t46;

    // 0x140713445: add rdx, rcx
    rdx = t47;

    // 0x140713452: imul rcx, rax
    rcx = t48;

    // 0x140713456: imul rdx, qword ptr [rdi + 0x48]
    rdx = t49;

    // 0x14071346c: add rdx, rcx
    rdx = t50;

    // 0x14071346f: imul rdx, qword ptr [rdi + 0xf8]
    rdx = t51;

    // 0x14071347e: mov r15, qword ptr [rdi]
    r15 = v2710;

    // 0x140713488: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x140713493: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2054;

    // 0x14071349b: mov rcx, qword ptr [rdi + 0x88]
    rcx = v2058;

    // 0x1407134a6: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x1407134b4: mov rcx, qword ptr [rdi + 0x150]
    rcx = v2403;

    // 0x1407134c2: mov r14, qword ptr [rdi + 0x158]
    r14 = v2059;

    // 0x1407134c9: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x1407134ef: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3251;

    // 0x140713501: mov rax, r8
    rax = v3581;

    // 0x140713504: xor rax, rdx
    rax = v4244;

    // 0x14071350b: mov rcx, rax
    rcx = v4255;

    // 0x140713512: mov rsi, rax
    rsi = v4255;

    // 0x14071351f: mov rdi, rsi
    rdi = v4284;

    // 0x14071352c: mov r10, r8
    r10 = v3581;

    // 0x14071352f: mov rbx, r8
    rbx = v3581;

    // 0x140713532: xor r10, rsi
    r10 = v4293;

    // 0x140713539: mov rcx, r10
    rcx = v4306;

    // 0x140713540: mov rax, r10
    rax = v4306;

    // 0x14071355f: mov rsi, r8
    rsi = v3581;

    // 0x140713562: xor rsi, rdx
    rsi = v4350;

    // 0x140713569: mov rcx, rsi
    rcx = v4361;

    // 0x140713570: mov r10, rsi
    r10 = v4361;

    // 0x14071359b: mov rsi, r8
    rsi = v3581;

    // 0x14071359e: xor rsi, rdx
    rsi = v4417;

    // 0x1407135a5: mov rcx, rsi
    rcx = v4428;

    // 0x1407135ac: mov r10, rsi
    r10 = v4428;

    // 0x1407135cd: add r12, r13
    r12 = v3983;

    // 0x1407135fd: mov r11, r8
    r11 = v3581;

    // 0x140713600: xor r11, rsi
    r11 = v4547;

    // 0x140713607: mov rcx, r11
    rcx = v4558;

    // 0x14071360e: mov r12, r11
    r12 = v4558;

    // 0x140713639: mov rdi, rax
    rdi = v4619;

    // 0x14071364d: mov r11, r8
    r11 = v3581;

    // 0x140713650: xor r11, rdx
    r11 = v4639;

    // 0x140713657: mov rcx, r11
    rcx = v4650;

    // 0x14071365e: mov rax, r11
    rax = v4650;

    // 0x140713672: mov r12, r8
    r12 = v3581;

    // 0x140713675: xor r12, rsi
    r12 = v4679;

    // 0x14071367c: mov rcx, r12
    rcx = v4690;

    // 0x140713683: mov r13, r12
    r13 = v4690;

    // 0x1407136b5: mov rsi, r8
    rsi = v3581;

    // 0x1407136b8: xor rsi, rdx
    rsi = v4757;

    // 0x1407136bf: mov rcx, rsi
    rcx = v4768;

    // 0x1407136c6: mov r12, rsi
    r12 = v4768;

    // 0x1407136cd: shr r12, cl
    r12 = v4783;

    // 0x1407136eb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2794;

    // 0x1407136f1: mov r8, qword ptr [rbp - 0x10]
    r8 = v2959;

    // 0x140713706: sub rdx, r10
    rdx = v4852;

    // 0x14071371e: mov r12, rbx
    r12 = v4297;

    // 0x140713721: xor r12, r11
    r12 = v4875;

    // 0x140713728: mov rcx, r12
    rcx = v4886;

    // 0x14071372f: mov r13, r12
    r13 = v4886;

    // 0x140713759: mov r12, rsi
    r12 = v4957;

    // 0x140713766: mov r11, rbx
    r11 = v4297;

    // 0x140713769: xor r11, rsi
    r11 = v4961;

    // 0x140713770: mov rcx, r11
    rcx = v4972;

    // 0x140713777: mov r13, r11
    r13 = v4972;

    // 0x140713799: add rdx, r10
    rdx = v4824;

    // 0x14071379c: mov rcx, r13
    rcx = v5021;

    // 0x14071379f: sub rcx, rdx
    rcx = v5047;

    // 0x1407137ba: add rax, rdx
    rax = v5039;

    // 0x1407137bf: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2875;

    // 0x1407137d0: sub rdx, rax
    rdx = v5101;

    // 0x1407137da: mov rdi, rcx
    rdi = v5111;

    // 0x1407137e4: sete cl
    rcx = t52;

    // 0x1407137ed: mov r11, qword ptr [rbp - 0x20]
    r11 = v3568;

    // 0x1407137fe: mov r10, qword ptr [rbp - 0x98]
    r10 = v3272;

    // 0x140713805: xor r10, rsi
    r10 = t53;

    // 0x140713808: imul r10, rsi
    r10 = t54;

    // 0x14071380c: mov rcx, r10
    rcx = v5168;

    // 0x14071380f: shr rcx, 0x3c
    rcx = t55;

    // 0x140713813: mov r9, r10
    r9 = v5168;

    // 0x140713816: shr r9, 0x20
    r9 = t56;

    // 0x14071381a: shr r9, cl
    r9 = t57;

    // 0x14071381d: xor r9, r10
    r9 = t58;

    // 0x140713820: imul r9, rsi
    r9 = t59;

    // 0x140713824: xor r9, qword ptr [rbp - 0x40]
    r9 = t60;

    // 0x140713828: sub r9, rax
    r9 = v5208;

    // 0x14071382b: sub r9, rdx
    r9 = v5215;

    // 0x140713838: mov r10, rbx
    r10 = v4297;

    // 0x14071383b: xor r10, rsi
    r10 = v5231;

    // 0x140713842: mov rcx, r10
    rcx = v5242;

    // 0x140713849: mov r8, r10
    r8 = v5242;

    // 0x14071385d: add rcx, r9
    rcx = t61;

    // 0x14071387b: add rsi, rax
    rsi = v5082;

    // 0x14071387e: sub r8, rax
    r8 = v5292;

    // 0x140713881: sub r8, rdx
    r8 = v5335;

    // 0x140713884: sub r8, rcx
    r8 = v5343;

    // 0x140713891: sub rax, rsi
    rax = v5359;

    // 0x14071389c: sub r8, rax
    r8 = v5351;

    // 0x1407138ac: add rsi, r15
    rsi = v4132;

    // 0x1407138af: add rsi, rax
    rsi = v5391;

    // 0x1407138c7: add rax, rcx
    rax = v5409;

    // 0x1407138ce: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4171;

    // 0x1407138d2: mov ecx, esi
    rcx = t62;

    // 0x1407138d4: and ecx, 0x2d56adf6
    rcx = t63;

    // 0x1407138da: add rcx, rcx
    rcx = t64;

    // 0x1407138e7: lea rax, [rsi + rdx]
    rax = t65;

    // 0x1407138eb: mov r10, rsi
    r10 = v5440;

    // 0x1407138ee: mov rsi, rax
    rsi = v5463;

    // 0x1407138f1: sub rax, rcx
    rax = t66;

    // 0x1407138f4: mov r15, r12
    r15 = v5003;

    // 0x1407138f7: or r15, qword ptr [rbp - 0x18]
    r15 = v4834;

    // 0x1407138fb: mov r8, qword ptr [rbp - 0x60]
    r8 = v3964;

    // 0x140713903: mov rcx, r11
    rcx = v5150;

    // 0x140713906: or rcx, rdi
    rcx = v5117;

    // 0x14071390d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4484;

    // 0x140713914: sub r9, r8
    r9 = v5512;

    // 0x140713917: mov rdi, r8
    rdi = v5488;

    // 0x140713928: and rsi, r11
    rsi = t67;

    // 0x14071392b: mov rcx, r10
    rcx = v5465;

    // 0x14071392e: shr rcx, 0x21
    rcx = t68;

    // 0x140713932: mov r8, r10
    r8 = v5465;

    // 0x140713935: shr r8, 0x20
    r8 = t69;

    // 0x140713939: and r8d, 0x24ec8a67
    r8 = t70;

    // 0x140713943: adc ecx, 0
    rcx = t71;

    // 0x140713946: and rax, r11
    rax = t72;

    // 0x14071394c: sbb ecx, r8d
    rcx = t73;

    // 0x14071394f: add ecx, 0x12764533
    rcx = t74;

    // 0x140713955: shl rcx, 0x21
    rcx = t75;

    // 0x140713959: add rax, qword ptr [rbp - 0x78]
    rax = t76;

    // 0x14071395d: add rax, rcx
    rax = t77;

    // 0x140713972: mov rcx, rdi
    rcx = v5522;

    // 0x140713975: sub rax, rdi
    rax = v5628;

    // 0x140713978: sub rax, r9
    rax = v5659;

    // 0x14071397b: add rcx, rdx
    rcx = v5638;

    // 0x14071397e: add rcx, r9
    rcx = v5675;

    // 0x140713986: add rcx, rax
    rcx = v5683;

    // 0x140713991: mov rcx, rbx
    rcx = v4297;

    // 0x14071399c: mov rax, r14
    rax = v4210;

    // 0x14071399f: shr r14, 0x25
    r14 = t78;

    // 0x1407139a7: add r14, rcx
    r14 = v5734;

    // 0x1407139b0: mov r13, qword ptr [rbp - 0x30]
    r13 = v4158;

    // 0x1407139b4: mov esi, r13d
    rsi = t79;

    // 0x1407139b7: and esi, r12d
    rsi = t80;

    // 0x1407139c4: and rax, rcx
    rax = t81;

    // 0x1407139cd: mov r8, r14
    r8 = v5751;

    // 0x1407139d8: add r8, rax
    r8 = v5790;

    // 0x1407139e6: lea r9d, [r8 + r13]
    r9 = t82;

    // 0x1407139ea: mov r10d, r9d
    r10 = t82;

    // 0x1407139ed: sub r9d, eax
    r9 = t82;

    // 0x1407139f0: mov rcx, r13
    rcx = v5761;

    // 0x1407139f3: shr rcx, 0x15
    rcx = t83;

    // 0x1407139f7: mov rax, r8
    rax = v5811;

    // 0x140713a07: and r10d, r12d
    r10 = t84;

    // 0x140713a0a: and r9d, r12d
    r9 = t85;

    // 0x140713a0d: mov rcx, r13
    rcx = v5761;

    // 0x140713a10: shr rcx, 0x16
    rcx = t86;

    // 0x140713a14: mov rdx, r8
    rdx = v5811;

    // 0x140713a1b: lea r11d, [rdx + rcx]
    r11 = t87;

    // 0x140713a1f: and ecx, r12d
    rcx = t88;

    // 0x140713a33: add r11d, ebx
    r11 = t87;

    // 0x140713a36: mov esi, r11d
    rsi = t87;

    // 0x140713a39: sub r11d, eax
    r11 = t87;

    // 0x140713a3c: sub r11d, edi
    r11 = t87;

    // 0x140713a3f: mov r10d, r11d
    r10 = t87;

    // 0x140713a42: shl r11, 0x16
    r11 = t89;

    // 0x140713a46: or r9, r11
    r9 = t90;

    // 0x140713a49: mov r11, r8
    r11 = v5811;

    // 0x140713a57: mov r11, r13
    r11 = v5761;

    // 0x140713a5a: shr r13, 0x2b
    r13 = t91;

    // 0x140713a65: and esi, r12d
    rsi = t92;

    // 0x140713a68: and r10d, r12d
    r10 = t93;

    // 0x140713a6b: shr r11, 0x2c
    r11 = t94;

    // 0x140713a74: seta r13b
    r13 = t95;

    // 0x140713a87: or ecx, r13d
    rcx = t96;

    // 0x140713aa8: add r14d, r11d
    r14 = t97;

    // 0x140713aab: add r14d, ecx
    r14 = t98;

    // 0x140713aae: sub r14d, esi
    r14 = t98;

    // 0x140713ab1: shl r14, 0x2c
    r14 = t99;

    // 0x140713abf: and r9, rax
    r9 = t100;

    // 0x140713ac2: mov r13, qword ptr [rbp - 0x58]
    r13 = v4297;

    // 0x140713ac6: mov rsi, r13
    rsi = v6248;

    // 0x140713ad7: mov rax, rsi
    rax = v6252;

    // 0x140713add: mov r8, rax
    r8 = v6263;

    // 0x140713ae0: or r9, r14
    r9 = t101;

    // 0x140713ae8: mov rax, r13
    rax = v6248;

    // 0x140713b0c: mov rbx, r15
    rbx = v5479;

    // 0x140713b0f: or rbx, qword ptr [rbp - 0x10]
    rbx = v5111;

    // 0x140713b13: mov rdi, rbx
    rdi = v6317;

    // 0x140713b16: mov r10, qword ptr [rbp - 0x20]
    r10 = v5150;

    // 0x140713b1a: or rdi, r10
    rdi = v6326;

    // 0x140713b21: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4145;

    // 0x140713b28: sub rsi, r9
    rsi = t102;

    // 0x140713b2f: add rax, r8
    rax = v6268;

    // 0x140713b46: add rcx, rax
    rcx = v6385;

    // 0x140713b49: add rdi, rdi
    rdi = v6378;

    // 0x140713b4c: mov r8, rcx
    r8 = v6387;

    // 0x140713b4f: sub rcx, rdi
    rcx = v6387;

    // 0x140713b55: mov rdi, rax
    rdi = v6360;

    // 0x140713b6a: mov rdx, r8
    rdx = v6436;

    // 0x140713b8f: sub rdi, r9
    rdi = t103;

    // 0x140713b92: sub rdi, rsi
    rdi = v6527;

    // 0x140713b95: lea rax, [rsi + r9]
    rax = v6270;

    // 0x140713b99: mov rsi, qword ptr [rbp - 8]
    rsi = v4009;

    // 0x140713ba1: add rdi, rax
    rdi = v6543;

    // 0x140713ba4: or rbx, rsi
    rbx = v6545;

    // 0x140713ba7: or rbx, r10
    rbx = v6326;

    // 0x140713baa: mov rax, r13
    rax = v6248;

    // 0x140713bad: sub rax, r9
    rax = t104;

    // 0x140713bb4: add rax, r9
    rax = v6270;

    // 0x140713bc5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4184;

    // 0x140713bcc: imul rax, rcx
    rax = t105;

    // 0x140713bd0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3952;

    // 0x140713bd4: add rcx, rdx
    rcx = t106;

    // 0x140713bd7: add rax, rdx
    rax = t107;

    // 0x140713bde: sub rax, r15
    rax = v6624;

    // 0x140713be1: sub rcx, r15
    rcx = v6616;

    // 0x140713be4: add r15, qword ptr [rbp - 0x38]
    r15 = v5638;

    // 0x140713be8: mov r13, qword ptr [rbp - 0x28]
    r13 = v5494;

    // 0x140713bf0: sub rcx, rax
    rcx = v6644;

    // 0x140713bf3: add r15, rax
    r15 = v6652;

    // 0x140713bfa: add r15, rcx
    r15 = v6674;

    // 0x140713c02: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4171;

    // 0x140713c06: mov eax, esi
    rax = t108;

    // 0x140713c08: and eax, edx
    rax = t109;

    // 0x140713c0a: add eax, eax
    rax = t110;

    // 0x140713c0c: lea r9d, [rsi + rdx]
    r9 = t111;

    // 0x140713c10: and r9d, r12d
    r9 = t112;

    // 0x140713c13: neg eax
    rax = t113;

    // 0x140713c15: add eax, esi
    rax = t114;

    // 0x140713c17: add eax, 0x1b6bdb
    rax = t115;

    // 0x140713c1c: and eax, r12d
    rax = t116;

    // 0x140713c1f: mov r8, rsi
    r8 = v6696;

    // 0x140713c22: shr r8, 0x16
    r8 = t117;

    // 0x140713c26: mov rcx, rsi
    rcx = v6696;

    // 0x140713c29: shr rcx, 0x15
    rcx = t118;

    // 0x140713c2d: and ecx, 0x1693e
    rcx = t119;

    // 0x140713c38: setb bl
    rbx = t120;

    // 0x140713c40: seta dl
    rdx = t121;

    // 0x140713c43: add r8d, ebx
    r8 = t122;

    // 0x140713c4c: lea r9d, [r8 + r10]
    r9 = t123;

    // 0x140713c50: mov r11d, r9d
    r11 = t123;

    // 0x140713c53: and r11d, r12d
    r11 = t124;

    // 0x140713c56: sub r9d, ecx
    r9 = t125;

    // 0x140713c59: sub r9d, edx
    r9 = t126;

    // 0x140713c5c: and r12d, r9d
    r12 = t127;

    // 0x140713c5f: shl r9, 0x16
    r9 = t128;

    // 0x140713c63: or rax, r9
    rax = t129;

    // 0x140713c66: mov r9, rsi
    r9 = v6696;

    // 0x140713c69: shr r9, 0x2c
    r9 = t130;

    // 0x140713c6d: shr rsi, 0x2b
    rsi = t131;

    // 0x140713c71: and esi, 0xedc19
    rsi = t132;

    // 0x140713c7d: setb r14b
    r14 = t133;

    // 0x140713c8b: sete r10b
    r10 = t134;

    // 0x140713c8f: and r10d, ebx
    r10 = t135;

    // 0x140713c92: or r10d, r14d
    r10 = t136;

    // 0x140713c97: or ecx, edx
    rcx = t137;

    // 0x140713c99: sete bl
    rbx = t138;

    // 0x140713c9c: and ebx, edx
    rbx = t139;

    // 0x140713ca3: mov r12, qword ptr [rbp - 0x80]
    r12 = v2796;

    // 0x140713ca7: mov r11, qword ptr [rbp - 0x40]
    r11 = v5421;

    // 0x140713caf: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5695;

    // 0x140713cbd: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4092;

    // 0x140713cc9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6587;

    // 0x140713cd5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4117;

    // 0x140713cec: seta cl
    rcx = t140;

    // 0x140713cef: or ecx, ebx
    rcx = t141;

    // 0x140713cf1: add ecx, esi
    rcx = t142;

    // 0x140713cf3: add r10d, r9d
    r10 = t143;

    // 0x140713cf6: sub r10d, ecx
    r10 = t144;

    // 0x140713d03: and rax, rcx
    rax = t145;

    // 0x140713d06: add r10d, 0xf6e0c
    r10 = t146;

    // 0x140713d0d: shl r10, 0x2c
    r10 = t147;

    // 0x140713d11: or rax, r10
    rax = t148;

    // 0x140713d1e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3221;

    // 0x140713d25: imul rcx, rdi
    rcx = t149;

    // 0x140713d29: sub rcx, rax
    rcx = t150;

    // 0x140713d2c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4834;

    // 0x140713d34: add rcx, rax
    rcx = v7152;

    // 0x140713d37: sub rdi, rcx
    rdi = t151;

    // 0x140713d3a: mov rdx, rdi
    rdx = v7189;

    // 0x140713d3d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5003;

    // 0x140713d48: mov r8, qword ptr [rbp - 0x98]
    r8 = v3272;

    // 0x140713d4f: sub r8, rcx
    r8 = t152;

    // 0x140713d52: sub r8, rdx
    r8 = v7207;

    // 0x140713d59: add rcx, rdx
    rcx = v7181;

    // 0x140713d5c: sub rdi, rdx
    rdi = v7189;

    // 0x140713d5f: add rcx, r8
    rcx = v7227;

    // 0x140713d62: mov rdx, rdi
    rdx = v7235;

    // 0x140713d65: sub rdx, r8
    rdx = v7251;

    // 0x140713d68: mov r8, qword ptr [rbp - 8]
    r8 = v4009;

    // 0x140713d70: add rdx, rcx
    rdx = v7243;

    // 0x140713d9d: mov rcx, rdx
    rcx = v7305;

    // 0x140713da0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4197;

    // 0x140713da7: sub rcx, rdi
    rcx = t153;

    // 0x140713dae: add rcx, rdi
    rcx = v7315;

    // 0x140713db9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4212;

    // 0x140713dc0: sub rcx, rax
    rcx = t154;

    // 0x140713dc8: sub rdx, rax
    rdx = t155;

    // 0x140713dcb: add rax, rcx
    rax = v7152;

    // 0x140713dce: sub rdx, rcx
    rdx = v7362;

    // 0x140713dd5: add rdx, rax
    rdx = v7370;

    // 0x140713dea: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4503;

    // 0x140713df5: add rax, rcx
    rax = v7411;

    // 0x140713df8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5021;

    // 0x140713e13: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5292;

    // 0x140713e1a: sub rdx, rcx
    rdx = v7459;

    // 0x140713e1d: mov r8, rdx
    r8 = v7467;

    // 0x140713e34: add rax, rcx
    rax = v7487;

    // 0x140713e44: mov r10, qword ptr [rbp - 0x90]
    r10 = v3880;

    // 0x140713e4f: add rcx, rdx
    rcx = v7505;

    // 0x140713e64: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4619;

    // 0x140713e87: add rcx, rdx
    rcx = v7552;

    // 0x140713e8e: sub rdx, rcx
    rdx = v7548;

    // 0x140713e9b: add rsi, rdx
    rsi = v7574;

    // 0x140713ea2: sub rdx, rsi
    rdx = v7566;

    // 0x140713eaf: add rdi, rdx
    rdi = v7596;

    // 0x140713eb7: mov r9, qword ptr [rbp - 0x20]
    r9 = v5150;

    // 0x140713ebb: or r9, qword ptr [rbp - 0x88]
    r9 = v3996;

    // 0x140713ec2: sub rdx, rdi
    rdx = v7588;

    // 0x140713ecf: add r8, rdx
    r8 = v7627;

    // 0x140713ed6: sub rdx, r8
    rdx = v7619;

    // 0x140713ee3: add r9, rdx
    r9 = v7649;

    // 0x140713eea: add rax, qword ptr [rbp - 0x108]
    rax = v3182;

    // 0x140713ef1: add rax, rcx
    rax = v7663;

    // 0x140713ef4: add rax, rsi
    rax = v7671;

    // 0x140713ef7: add rax, rdi
    rax = v7679;

    // 0x140713efa: add rax, r8
    rax = v7687;

    // 0x140713efd: add rax, r9
    rax = v7695;

    // 0x140713f17: pop rbp
    rbp = v2057;

    // 0x1403ecb1b: mov rsp, r12
    rsp = v7001;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7016;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6551;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7040;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7053;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7066;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6686;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7267;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7329;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7390;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401deea9: mov rsi, rcx
    rsi = v7755;

    // 0x1401deeb6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1401deec0: mov r10, rdx
    r10 = v7811;

    // 0x1401deec3: imul r10, r9
    r10 = t156;

    // 0x1401deec7: mov rbx, r10
    rbx = v7897;

    // 0x1401deeca: shr rbx, 0x20
    rbx = t157;

    // 0x1401deece: mov rcx, r10
    rcx = v7897;

    // 0x1401deed1: shr rcx, 0x3c
    rcx = t158;

    // 0x1401deed5: shr rbx, cl
    rbx = t159;

    // 0x1401deed8: xor rbx, r10
    rbx = t160;

    // 0x1401deedb: imul rbx, r9
    rbx = t161;

    // 0x1401deedf: xor rbx, rdx
    rbx = t162;

    // 0x1401deee5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1401deef8: imul rcx, rbx
    rcx = t163;

    // 0x1401def06: xor rdi, rdx
    rdi = t164;

    // 0x1401def09: xor rdi, rcx
    rdi = t165;

    // 0x1401def0c: imul rbx, rax
    rbx = t166;

    // 0x1401def17: sub rax, rbx
    rax = t167;

    // 0x1401def1a: mov rcx, rdi
    rcx = v7972;

    // 0x1401def1d: call rax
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

    // 0x1403f006f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424eebdb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424eebec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140712fec: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140713041: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x8f0a69e4a69ea582;

    // 0x140713055: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xba3a3086b8713f54;

    // 0x140713069: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xba3a3086b8713f53;

    // 0x140713080: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1407130a3: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xe5285e57de04500c;

    // 0x1407130a9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2959;

    // 0x1407130e1: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2875;

    // 0x14071316b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3182;

    // 0x14071318f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140713193: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t252;
    *(uint8_t*)0x7fff001fed36 = t253;
    *(uint8_t*)0x7fff001fed35 = t254;
    *(uint8_t*)0x7fff001fed34 = t255;
    *(uint8_t*)0x7fff001fed33 = t256;
    *(uint8_t*)0x7fff001fed32 = t257;
    *(uint8_t*)0x7fff001fed31 = t258;
    *(uint64_t*)0x7fff001fed30 = v3221;

    // 0x1407131a1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3251;

    // 0x14071321b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t259;
    *(uint8_t*)0x7fff001fee2e = t260;
    *(uint8_t*)0x7fff001fee2d = t261;
    *(uint8_t*)0x7fff001fee2c = t262;
    *(uint8_t*)0x7fff001fee2b = t263;
    *(uint8_t*)0x7fff001fee2a = t264;
    *(uint8_t*)0x7fff001fee29 = t265;
    *(uint64_t*)0x7fff001fee28 = v3387;

    // 0x140713229: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t266;
    *(uint8_t*)0x7fff001fed9e = t267;
    *(uint8_t*)0x7fff001fed9d = t268;
    *(uint8_t*)0x7fff001fed9c = t269;
    *(uint8_t*)0x7fff001fed9b = t270;
    *(uint8_t*)0x7fff001fed9a = t271;
    *(uint8_t*)0x7fff001fed99 = t272;
    *(uint64_t*)0x7fff001fed98 = v3272;

    // 0x140713252: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t273;
    *(uint8_t*)0x7fff001fedf6 = t274;
    *(uint8_t*)0x7fff001fedf5 = t275;
    *(uint8_t*)0x7fff001fedf4 = t276;
    *(uint8_t*)0x7fff001fedf3 = t277;
    *(uint8_t*)0x7fff001fedf2 = t278;
    *(uint8_t*)0x7fff001fedf1 = t279;
    *(uint64_t*)0x7fff001fedf0 = v3363;

    // 0x1407132a7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3568;

    // 0x14071334c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3692;

    // 0x1407133a5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x925afce139c046f8;

    // 0x1407133b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3880;

    // 0x1407133c3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x61;
    *(uint8_t*)0x7fff001fedc6 = 0xa4;
    *(uint8_t*)0x7fff001fedc5 = 0x36;
    *(uint8_t*)0x7fff001fedc4 = 0x93;
    *(uint8_t*)0x7fff001fedc3 = 0x23;
    *(uint8_t*)0x7fff001fedc2 = 0x60;
    *(uint8_t*)0x7fff001fedc1 = 0x7c;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1407133df: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3931;

    // 0x1407133fb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t280;
    *(uint8_t*)0x7fff001fedd6 = t281;
    *(uint8_t*)0x7fff001fedd5 = t282;
    *(uint8_t*)0x7fff001fedd4 = t283;
    *(uint8_t*)0x7fff001fedd3 = t284;
    *(uint8_t*)0x7fff001fedd2 = t285;
    *(uint8_t*)0x7fff001fedd1 = t286;
    *(uint64_t*)0x7fff001fedd0 = v3964;

    // 0x140713402: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0x80;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xe0;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v3952;

    // 0x14071340a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3996;

    // 0x140713414: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4009;

    // 0x140713427: movzx eax, cl
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x14071345b: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t289;
    *(uint8_t*)0x7fff001fed4e = t290;
    *(uint8_t*)0x7fff001fed4d = t291;
    *(uint8_t*)0x7fff001fed4c = t292;
    *(uint8_t*)0x7fff001fed4b = t293;
    *(uint8_t*)0x7fff001fed4a = t294;
    *(uint8_t*)0x7fff001fed49 = t295;
    *(uint64_t*)0x7fff001fed48 = v4092;

    // 0x140713477: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t296;
    *(uint8_t*)0x7fff001fed56 = t297;
    *(uint8_t*)0x7fff001fed55 = t298;
    *(uint8_t*)0x7fff001fed54 = t299;
    *(uint8_t*)0x7fff001fed53 = t300;
    *(uint8_t*)0x7fff001fed52 = t301;
    *(uint8_t*)0x7fff001fed51 = t302;
    *(uint64_t*)0x7fff001fed50 = v4117;

    // 0x140713481: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xa3;
    *(uint8_t*)0x7fff001fed7e = 0x99;
    *(uint8_t*)0x7fff001fed7d = 0x16;
    *(uint8_t*)0x7fff001fed7c = 0xec;
    *(uint8_t*)0x7fff001fed7b = 0x2d;
    *(uint8_t*)0x7fff001fed7a = 0x48;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v4132;

    // 0x14071348c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t303;
    *(uint8_t*)0x7fff001fed76 = t304;
    *(uint8_t*)0x7fff001fed75 = t305;
    *(uint8_t*)0x7fff001fed74 = t306;
    *(uint8_t*)0x7fff001fed73 = t307;
    *(uint8_t*)0x7fff001fed72 = t308;
    *(uint8_t*)0x7fff001fed71 = t309;
    *(uint64_t*)0x7fff001fed70 = v4145;

    // 0x140713497: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t310;
    *(uint8_t*)0x7fff001fee06 = t311;
    *(uint8_t*)0x7fff001fee05 = t312;
    *(uint8_t*)0x7fff001fee04 = t313;
    *(uint8_t*)0x7fff001fee03 = t314;
    *(uint8_t*)0x7fff001fee02 = t315;
    *(uint8_t*)0x7fff001fee01 = t316;
    *(uint64_t*)0x7fff001fee00 = v4158;

    // 0x1407134a2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t317;
    *(uint8_t*)0x7fff001fedce = t318;
    *(uint8_t*)0x7fff001fedcd = t319;
    *(uint8_t*)0x7fff001fedcc = t320;
    *(uint8_t*)0x7fff001fedcb = t321;
    *(uint8_t*)0x7fff001fedca = t322;
    *(uint8_t*)0x7fff001fedc9 = t323;
    *(uint64_t*)0x7fff001fedc8 = v4171;

    // 0x1407134ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t324;
    *(uint8_t*)0x7fff001fed66 = t325;
    *(uint8_t*)0x7fff001fed65 = t326;
    *(uint8_t*)0x7fff001fed64 = t327;
    *(uint8_t*)0x7fff001fed63 = t328;
    *(uint8_t*)0x7fff001fed62 = t329;
    *(uint8_t*)0x7fff001fed61 = t330;
    *(uint64_t*)0x7fff001fed60 = v4184;

    // 0x1407134bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t331;
    *(uint8_t*)0x7fff001fed46 = t332;
    *(uint8_t*)0x7fff001fed45 = t333;
    *(uint8_t*)0x7fff001fed44 = t334;
    *(uint8_t*)0x7fff001fed43 = t335;
    *(uint8_t*)0x7fff001fed42 = t336;
    *(uint8_t*)0x7fff001fed41 = t337;
    *(uint64_t*)0x7fff001fed40 = v4197;

    // 0x1407134d0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t338;
    *(uint8_t*)0x7fff001fed3e = t339;
    *(uint8_t*)0x7fff001fed3d = t340;
    *(uint8_t*)0x7fff001fed3c = t341;
    *(uint8_t*)0x7fff001fed3b = t342;
    *(uint8_t*)0x7fff001fed3a = t343;
    *(uint8_t*)0x7fff001fed39 = t344;
    *(uint64_t*)0x7fff001fed38 = v4212;

    // 0x1407134f3: mov qword ptr [rax + r10], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xee;
    *(uint64_t*)0x7fff001ff008 = v4231;

    // 0x1407135d0: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0xf;
    *(uint64_t*)0x7fff001fed88 = v4484;

    // 0x1407135da: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x7c;
    *(uint8_t*)0x7fff001fede6 = 0xd9;
    *(uint8_t*)0x7fff001fede5 = 0xd;
    *(uint8_t*)0x7fff001fede4 = 0x93;
    *(uint8_t*)0x7fff001fede3 = 0xd0;
    *(uint8_t*)0x7fff001fede2 = 0xe6;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v4503;

    // 0x14071362c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x389e40d047d2a364;

    // 0x14071363c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4619;

    // 0x1407136f8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4834;

    // 0x140713752: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2e73a6617bfc63bf;

    // 0x140713792: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x23;
    *(uint8_t*)0x7fff001fed6e = 0xaa;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0x19;
    *(uint8_t*)0x7fff001fed6b = 0x16;
    *(uint8_t*)0x7fff001fed6a = 0xe7;
    *(uint8_t*)0x7fff001fed69 = 0xc9;
    *(uint64_t*)0x7fff001fed68 = v5021;

    // 0x1407137b3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5003;

    // 0x1407137dd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5111;

    // 0x1407137e1: test r9, r9
    *(bytes<0>*)<sym> = v3900;

    // 0x14071386b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xc1;
    *(uint8_t*)0x7fff001fedee = 0x9a;
    *(uint8_t*)0x7fff001feded = 0xa0;
    *(uint8_t*)0x7fff001fedec = 0xed;
    *(uint8_t*)0x7fff001fedeb = 0xb7;
    *(uint8_t*)0x7fff001fedea = 0xe6;
    *(uint8_t*)0x7fff001fede9 = 0x21;
    *(uint64_t*)0x7fff001fede8 = v5292;

    // 0x14071386f: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5150;

    // 0x1407138ca: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x28;
    *(uint8_t*)0x7fff001fedf6 = 0x47;
    *(uint8_t*)0x7fff001fedf5 = 0xc6;
    *(uint8_t*)0x7fff001fedf4 = 0x81;
    *(uint8_t*)0x7fff001fedf3 = 0x5;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xfd;
    *(uint64_t*)0x7fff001fedf0 = v5421;

    // 0x1407138d2: mov ecx, esi
    *(bytes<0>*)<sym> = t345;

    // 0x1407138d4: and ecx, 0x2d56adf6
    *(bytes<0>*)<sym> = t346;

    // 0x140713909: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5494;

    // 0x140713939: and r8d, 0x24ec8a67
    *(bytes<0>*)<sym> = t347;

    // 0x140713940: cmp rsi, rdx
    *(bytes<0>*)<sym> = t348;

    // 0x140713943: adc ecx, 0
    *(bytes<0>*)<sym> = t349;

    // 0x140713949: cmp rsi, rax
    *(bytes<0>*)<sym> = t350;

    // 0x14071394c: sbb ecx, r8d
    *(bytes<0>*)<sym> = t351;

    // 0x14071394f: add ecx, 0x12764533
    *(bytes<0>*)<sym> = t352;

    // 0x14071396e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v5638;

    // 0x140713989: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v5695;

    // 0x14071398d: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4297;

    // 0x1407139b4: mov esi, r13d
    *(bytes<0>*)<sym> = t353;

    // 0x1407139b7: and esi, r12d
    *(bytes<0>*)<sym> = t354;

    // 0x1407139e6: lea r9d, [r8 + r13]
    *(bytes<0>*)<sym> = t353;

    // 0x140713a07: and r10d, r12d
    *(bytes<0>*)<sym> = t355;

    // 0x140713a0a: and r9d, r12d
    *(bytes<0>*)<sym> = t355;

    // 0x140713a1b: lea r11d, [rdx + rcx]
    *(bytes<0>*)<sym> = t356;

    // 0x140713a1f: and ecx, r12d
    *(bytes<0>*)<sym> = t357;

    // 0x140713a24: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a2c: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a65: and esi, r12d
    *(bytes<0>*)<sym> = t358;

    // 0x140713a68: and r10d, r12d
    *(bytes<0>*)<sym> = t358;

    // 0x140713a72: cmp ecx, esi
    *(bytes<0>*)<sym> = t359;

    // 0x140713a7c: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a87: or ecx, r13d
    *(bytes<0>*)<sym> = t360;

    // 0x140713a8c: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713a98: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713aa8: add r14d, r11d
    *(bytes<0>*)<sym> = t361;

    // 0x140713aab: add r14d, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x140713b1d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6328;

    // 0x140713b71: cmp edx, 0x7cbbf913
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713b7d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140713bb7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t363;
    *(uint8_t*)0x7fff001fedde = t364;
    *(uint8_t*)0x7fff001feddd = t365;
    *(uint8_t*)0x7fff001feddc = t366;
    *(uint8_t*)0x7fff001feddb = t367;
    *(uint8_t*)0x7fff001fedda = t368;
    *(uint8_t*)0x7fff001fedd9 = t369;
    *(uint64_t*)0x7fff001fedd8 = v6587;

    // 0x140713c06: mov eax, esi
    *(bytes<0>*)<sym> = t370;

    // 0x140713c08: and eax, edx
    *(bytes<0>*)<sym> = t371;

    // 0x140713c0a: add eax, eax
    *(bytes<0>*)<sym> = t372;

    // 0x140713c0c: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t373;

    // 0x140713c10: and r9d, r12d
    *(bytes<0>*)<sym> = t374;

    // 0x140713c13: neg eax
    *(bytes<0>*)<sym> = t375;

    // 0x140713c15: add eax, esi
    *(bytes<0>*)<sym> = t376;

    // 0x140713c17: add eax, 0x1b6bdb
    *(bytes<0>*)<sym> = t377;

    // 0x140713c1c: and eax, r12d
    *(bytes<0>*)<sym> = t378;

    // 0x140713c2d: and ecx, 0x1693e
    *(bytes<0>*)<sym> = t379;

    // 0x140713c35: cmp r9d, edx
    *(bytes<0>*)<sym> = t380;

    // 0x140713c3d: cmp eax, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x140713c43: add r8d, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x140713c4c: lea r9d, [r8 + r10]
    *(bytes<0>*)<sym> = t383;

    // 0x140713c53: and r11d, r12d
    *(bytes<0>*)<sym> = t384;

    // 0x140713c56: sub r9d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x140713c59: sub r9d, edx
    *(bytes<0>*)<sym> = t386;

    // 0x140713c5c: and r12d, r9d
    *(bytes<0>*)<sym> = t387;

    // 0x140713c71: and esi, 0xedc19
    *(bytes<0>*)<sym> = t388;

    // 0x140713c7a: cmp r11d, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x140713c84: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t390;

    // 0x140713c8f: and r10d, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x140713c92: or r10d, r14d
    *(bytes<0>*)<sym> = t392;

    // 0x140713c97: or ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x140713c9c: and ebx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x140713ca0: cmp r12d, r11d
    *(bytes<0>*)<sym> = t395;

    // 0x140713cab: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0x47;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0x5;
    *(uint8_t*)0x7fff001fee42 = 0x7e;
    *(uint8_t*)0x7fff001fee41 = 0xfd;
    *(uint64_t*)0x7fff001fee40 = v7003;

    // 0x140713cb3: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v7016;

    // 0x140713cb8: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
    *(uint64_t*)0x7fff001fee70 = v6551;

    // 0x140713cc4: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t403;
    *(uint8_t*)0x7fff001fee8e = t404;
    *(uint8_t*)0x7fff001fee8d = t405;
    *(uint8_t*)0x7fff001fee8c = t406;
    *(uint8_t*)0x7fff001fee8b = t407;
    *(uint8_t*)0x7fff001fee8a = t408;
    *(uint8_t*)0x7fff001fee89 = t409;
    *(uint64_t*)0x7fff001fee88 = v7040;

    // 0x140713ccd: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t410;
    *(uint8_t*)0x7fff001fef36 = t411;
    *(uint8_t*)0x7fff001fef35 = t412;
    *(uint8_t*)0x7fff001fef34 = t413;
    *(uint8_t*)0x7fff001fef33 = t414;
    *(uint8_t*)0x7fff001fef32 = t415;
    *(uint8_t*)0x7fff001fef31 = t416;
    *(uint64_t*)0x7fff001fef30 = v7053;

    // 0x140713cdc: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t417;
    *(uint8_t*)0x7fff001fef3e = t418;
    *(uint8_t*)0x7fff001fef3d = t419;
    *(uint8_t*)0x7fff001fef3c = t420;
    *(uint8_t*)0x7fff001fef3b = t421;
    *(uint8_t*)0x7fff001fef3a = t422;
    *(uint8_t*)0x7fff001fef39 = t423;
    *(uint64_t*)0x7fff001fef38 = v7066;

    // 0x140713ce4: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v6686;

    // 0x140713cef: or ecx, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x140713cf1: add ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140713cf3: add r10d, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x140713cf6: sub r10d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x140713d06: add r10d, 0xf6e0c
    *(bytes<0>*)<sym> = t428;

    // 0x140713d73: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t429;
    *(uint8_t*)0x7fff001fef66 = t430;
    *(uint8_t*)0x7fff001fef65 = t431;
    *(uint8_t*)0x7fff001fef64 = t432;
    *(uint8_t*)0x7fff001fef63 = t433;
    *(uint8_t*)0x7fff001fef62 = t434;
    *(uint8_t*)0x7fff001fef61 = t435;
    *(uint64_t*)0x7fff001fef60 = v7267;

    // 0x140713db1: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v7329;

    // 0x140713dd8: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v7390;

    // 0x140713e52: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7519;

    // 0x1403ecb1e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1403ecb23;

    // 0x1403ecb2b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1403ecb2f;

    // 0x1401deea0: push r14
    *(uint8_t*)0x7fff001feff7 = t450;
    *(uint8_t*)0x7fff001feff6 = t451;
    *(uint8_t*)0x7fff001feff5 = t452;
    *(uint8_t*)0x7fff001feff4 = t453;
    *(uint8_t*)0x7fff001feff3 = t454;
    *(uint8_t*)0x7fff001feff2 = t455;
    *(uint8_t*)0x7fff001feff1 = t456;
    *(uint64_t*)0x7fff001feff0 = v7767;

    // 0x1401deea2: push rsi
    *(uint8_t*)0x7fff001fefef = t457;
    *(uint8_t*)0x7fff001fefee = t458;
    *(uint8_t*)0x7fff001fefed = t459;
    *(uint8_t*)0x7fff001fefec = t460;
    *(uint8_t*)0x7fff001fefeb = t461;
    *(uint8_t*)0x7fff001fefea = t462;
    *(uint8_t*)0x7fff001fefe9 = t463;
    *(uint64_t*)0x7fff001fefe8 = v7775;

    // 0x1401deea3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t464;
    *(uint8_t*)0x7fff001fefe6 = t465;
    *(uint8_t*)0x7fff001fefe5 = t466;
    *(uint8_t*)0x7fff001fefe4 = t467;
    *(uint8_t*)0x7fff001fefe3 = t468;
    *(uint8_t*)0x7fff001fefe2 = t469;
    *(uint8_t*)0x7fff001fefe1 = t470;
    *(uint64_t*)0x7fff001fefe0 = v7807;

    // 0x1401deea4: push rbx
    *(uint8_t*)0x7fff001fefdf = t471;
    *(uint8_t*)0x7fff001fefde = t472;
    *(uint8_t*)0x7fff001fefdd = t473;
    *(uint8_t*)0x7fff001fefdc = t474;
    *(uint8_t*)0x7fff001fefdb = t475;
    *(uint8_t*)0x7fff001fefda = t476;
    *(uint8_t*)0x7fff001fefd9 = t477;
    *(uint64_t*)0x7fff001fefd8 = v7805;

    // 0x1401deee2: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff05f = t478;
    *(uint8_t*)0x7fff001ff05e = t479;
    *(uint8_t*)0x7fff001ff05d = t480;
    *(uint8_t*)0x7fff001ff05c = t481;
    *(uint8_t*)0x7fff001ff05b = t482;
    *(uint8_t*)0x7fff001ff05a = t483;
    *(uint8_t*)0x7fff001ff059 = t484;
    *(uint64_t*)0x7fff001ff058 = v7761;

    // 0x1401def1d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1d;
    *(uint8_t*)0x7fff001fefa9 = 0xef;
    *(uint64_t*)0x7fff001fefa8 = 0x1401def1f;

    // 0x682be9533f97de11: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t485;
    *(uint8_t*)0x682be9533f97de11 = t485;

    // 0x682be9533f97de13: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t486;
    *(uint8_t*)0x682be9533f97de11 = t486;

    // 0x682be9533f97de15: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t487;
    *(uint8_t*)0x682be9533f97de11 = t487;

    // 0x682be9533f97de17: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t488;
    *(uint8_t*)0x682be9533f97de11 = t488;

    // 0x682be9533f97de19: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t489;
    *(uint8_t*)0x682be9533f97de11 = t489;

    // 0x682be9533f97de1b: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t490;
    *(uint8_t*)0x682be9533f97de11 = t490;

    // 0x682be9533f97de1d: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t491;
    *(uint8_t*)0x682be9533f97de11 = t491;

    // 0x682be9533f97de1f: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t492;
    *(uint8_t*)0x682be9533f97de11 = t492;

    // 0x682be9533f97de21: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t493;
    *(uint8_t*)0x682be9533f97de11 = t493;

    // 0x682be9533f97de23: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t494;
    *(uint8_t*)0x682be9533f97de11 = t494;

    // 0x682be9533f97de25: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t495;
    *(uint8_t*)0x682be9533f97de11 = t495;

    // 0x682be9533f97de27: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t496;
    *(uint8_t*)0x682be9533f97de11 = t496;

    // 0x682be9533f97de29: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t497;
    *(uint8_t*)0x682be9533f97de11 = t497;

    // 0x682be9533f97de2b: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t498;
    *(uint8_t*)0x682be9533f97de11 = t498;

    // 0x682be9533f97de2d: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t499;
    *(uint8_t*)0x682be9533f97de11 = t499;

    // 0x682be9533f97de2f: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t500;
    *(uint8_t*)0x682be9533f97de11 = t500;

    // 0x682be9533f97de31: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t501;
    *(uint8_t*)0x682be9533f97de11 = t501;

    // 0x682be9533f97de33: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t502;
    *(uint8_t*)0x682be9533f97de11 = t502;

    // 0x682be9533f97de35: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t503;
    *(uint8_t*)0x682be9533f97de11 = t503;

    // 0x682be9533f97de37: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t504;
    *(uint8_t*)0x682be9533f97de11 = t504;

    // 0x682be9533f97de39: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t505;
    *(uint8_t*)0x682be9533f97de11 = t505;

    // 0x682be9533f97de3b: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t506;
    *(uint8_t*)0x682be9533f97de11 = t506;

    // 0x682be9533f97de3d: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t507;
    *(uint8_t*)0x682be9533f97de11 = t507;

    // 0x682be9533f97de3f: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t508;
    *(uint8_t*)0x682be9533f97de11 = t508;

    // 0x682be9533f97de41: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t509;
    *(uint8_t*)0x682be9533f97de11 = t509;

    // 0x682be9533f97de43: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t510;
    *(uint8_t*)0x682be9533f97de11 = t510;

    // 0x682be9533f97de45: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t511;
    *(uint8_t*)0x682be9533f97de11 = t511;

    // 0x682be9533f97de47: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t512;
    *(uint8_t*)0x682be9533f97de11 = t512;

    // 0x682be9533f97de49: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t513;
    *(uint8_t*)0x682be9533f97de11 = t513;

    // 0x682be9533f97de4b: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t514;
    *(uint8_t*)0x682be9533f97de11 = t514;

    // 0x682be9533f97de4d: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t515;
    *(uint8_t*)0x682be9533f97de11 = t515;

    // 0x682be9533f97de4f: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t516;
    *(uint8_t*)0x682be9533f97de11 = t516;

    // 0x682be9533f97de51: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t517;
    *(uint8_t*)0x682be9533f97de11 = t517;

    // 0x682be9533f97de53: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t518;
    *(uint8_t*)0x682be9533f97de11 = t518;

    // 0x682be9533f97de55: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t519;
    *(uint8_t*)0x682be9533f97de11 = t519;

    // 0x682be9533f97de57: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t520;
    *(uint8_t*)0x682be9533f97de11 = t520;

    // 0x682be9533f97de59: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t521;
    *(uint8_t*)0x682be9533f97de11 = t521;

    // 0x682be9533f97de5b: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t522;
    *(uint8_t*)0x682be9533f97de11 = t522;

    // 0x682be9533f97de5d: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t523;
    *(uint8_t*)0x682be9533f97de11 = t523;

    // 0x682be9533f97de5f: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t524;
    *(uint8_t*)0x682be9533f97de11 = t524;

    // 0x682be9533f97de61: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t525;
    *(uint8_t*)0x682be9533f97de11 = t525;

    // 0x682be9533f97de63: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t526;
    *(uint8_t*)0x682be9533f97de11 = t526;

    // 0x682be9533f97de65: add byte ptr [rax], al
    *(uint8_t*)0x682be9533f97de11 = t527;
    *(uint8_t*)0x682be9533f97de11 = t527;
```
