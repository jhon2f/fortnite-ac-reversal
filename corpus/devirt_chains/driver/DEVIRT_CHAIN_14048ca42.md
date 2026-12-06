# Devirtualized pseudocode — chain driver_14048ca42

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048ca42` |
| seed | `0x64fb543c9fb7eabc` |
| insns_emulated | `4000` |
| expected_insns | `1783` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2569e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1666 |
| raw mem_writes | 6134 |
| stmts after lifting | 3644 |
| constant-only writes before fold | 1925 |
| constant-only writes after fold  | 1925 |
| byte-stores coalesced | 190 |
| stmts killed by DCE | 1310 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256a0
```

## CSE common sub-expressions

```
    t1 = (v3538 ^ v3536)
    t2 = (v3542 * v3536)
    t3 = (v3553 >> 0x3c)
    t4 = (v3562 >> 0x20)
    t5 = (v3564 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
    t6 = (v3580 ^ v3578)
    t7 = (v3582 * v3578)
    t8 = (v3593 >> 0x3c)
    t9 = (v3602 >> 0x20)
   t10 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t11 = (v3571 ^ v3549)
   t12 = (v3618 * v3536)
   t13 = (v3611 ^ v3589)
   t14 = (v3629 * v3578)
   t15 = (v3636 ^ v3625)
   t16 = (v3674 ^ v3661)
   t17 = (v3676 * v3661)
   t18 = (v3687 >> 0x3c)
   t19 = (v3696 >> 0x20)
   t20 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t21 = (v3705 ^ v3683)
   t22 = (v3712 * v3661)
   t23 = (v3719 ^ v3625)
   t24 = (v3757 ^ v3755)
   t25 = (v3759 * v3755)
   t26 = (v3770 >> 0x3c)
   t27 = (v3779 >> 0x20)
   t28 = (v3781 >> (zext<64>(extract<7:0>(v3772)) & 0x3f))
   t29 = (v3788 ^ v3766)
   t30 = (v3795 * v3755)
   t31 = (v3802 ^ v3625)
   t32 = concat(0x0, ((v3821 == 1) ? 0x1 : 0x0))
   t33 = concat(extract<63:8>(v3540), 0x0)
   t34 = (v4486 + v4478)
   t35 = (v4478 + v2055)
   t36 = concat(0x0, (((v3821 == 1) ? 0x1 : 0x0) & ((v3749 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, ((((v3821 == 1) ? 0x1 : 0x0) & ((v3749 == 1) ? 0x1 : 0x0)) & ((v3655 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v4583)
   t39 = zext<?>(v4586)
   t40 = (v4658 | v4587)
   t41 = (v4679 * v4672)
   t42 = (v4672 * v4685)
   t43 = extract<127:64>((zext<?>(v4672) * 0x12216e26df8860a2))
   t44 = (v4688 + v4681)
   t45 = (v4687 + v4700)
   t46 = ((v4721 + v4692) + zext<?>(v4704))
   t47 = (v5548 ^ v5546)
   t48 = (v5550 * v5546)
   t49 = (v5561 >> 0x3c)
   t50 = (v5570 >> 0x20)
   t51 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t52 = (v5579 ^ v5557)
   t53 = (v5619 * v5546)
   t54 = (v5626 ^ v3625)
   t55 = concat(0x0, ((v3749 == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, (((v3749 == 1) ? 0x1 : 0x0) & ((v3655 == 1) ? 0x1 : 0x0)))
   t57 = concat(0x0, ((((v3749 == 1) ? 0x1 : 0x0) & ((v3655 == 1) ? 0x1 : 0x0)) & ((v3821 == 1) ? 0x1 : 0x0)))
   t58 = zext<?>(v5665)
   t59 = zext<?>(v5670)
   t60 = (v5737 - v5729)
   t61 = (v5747 + v5739)
   t62 = (v5749 * v5671)
   t63 = (v5757 + v5729)
   t64 = (v5885 - v5761)
   t65 = (v5825 - v5761)
   t66 = (v5912 - v5908)
   t67 = (v5968 + v5920)
   t68 = (v6000 + v5761)
   t69 = (v5989 - v5761)
   t70 = (v6010 - v5908)
   t71 = (v6056 - v6002)
   t72 = (v6026 - v6066)
   t73 = (v6078 + v6070)
   t74 = (v6002 + v4875)
   t75 = (v6088 + v6066)
   t76 = (v6104 + v6096)
   t77 = (v6353 - v6346)
   t78 = (v6388 | v5671)
   t79 = (v6355 * v6402)
   t80 = (v6409 + v6423)
   t81 = (v6630 - v6623)
   t82 = (v6632 * v6402)
   t83 = (v6640 + v6623)
   t84 = concat(extract<63:8>(v6652), 0x1)
   t85 = concat(extract<63:8>(v6652), 0x0)
   t86 = (v6794 - v6697)
   t87 = (v6804 + v6697)
   t88 = (v6827 - v6829)
   t89 = (v6839 + v6829)
   t90 = (v6922 - v6346)
   t91 = (v6924 * v6402)
   t92 = (v6932 + v6423)
   t93 = (v6955 - v6957)
   t94 = (v6967 + v6957)
   t95 = (v7003 ^ v7011)
   t96 = (v7011 - v7020)
   t97 = (v7030 + v7020)
   t98 = (v7055 - v7053)
   t99 = (v7080 * v7053)
  t100 = (v7082 - v7076)
  t101 = (v7096 + v7076)
  t102 = (v7053 + v7100)
  t103 = -(v7100)
  t104 = (v7202 - v7013)
  t105 = (v7204 * v6402)
  t106 = (v7212 + v7013)
  t107 = (v7270 | v7272)
  t108 = (v7262 * v7274)
  t109 = (v7285 - v7281)
  t110 = (v7301 + v7293)
  t111 = (v7248 + v7281)
  t112 = (v7315 + v7311)
  t113 = (v7333 - v7331)
  t114 = (v7281 + v7250)
  t115 = (v7343 + v7311)
  t116 = (v7359 + v7351)
  t117 = (v7361 + v7369)
  t118 = (v7392 + v5630)
  t119 = (v7394 * v7272)
  t120 = (v7427 - v7402)
  t121 = (v7445 + v7437)
  t122 = (v7402 + v7435)
  t123 = (v7459 + v7455)
  t124 = (v7467 + v7475)
  t125 = (v7477 + 0x40795)
  t126 = (v7561 * v7274)
  t127 = -(v7569)
  t128 = (v7581 + v7573)
  t129 = (v7573 - v7591)
  t130 = (v7603 + v7595)
  t131 = (v7595 - v7613)
  t132 = (v7625 + v7617)
  t133 = (v7639 + v7569)
  t134 = (v7647 + v7591)
  t135 = (v7655 + v7613)
  t136 = (v7679 + v7671)
  t137 = (v7681 + v6120)
  t138 = concat(0x0, ((v7758 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((~(v7788) & ~(v7792)) == 1) ? 0x1 : 0x0))
  t140 = (v7828 ^ v7745)
  t141 = (v7830 + v7809)
  t142 = (v7845 + v7837)
  t143 = (v7847 * v7794)
  t144 = concat(0x0, (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0))
  t145 = (v7893 ^ v7868)
  t146 = (v7895 + v7913)
  t147 = (v7921 - v7855)
  t148 = (v7937 + v7929)
  t149 = (v7947 ^ v7868)
  t150 = (v7956 + v7949)
  t151 = (v7855 + v7807)
  t152 = (v7958 ^ v7034)
  t153 = (v7939 * v7878)
  t154 = (v8349 | v7878)
  t155 = (v8373 * v8362)
  t156 = (v8398 ^ v8400)
  t157 = (v8402 + v7809)
  t158 = (v8417 + v8409)
  t159 = (v8427 ^ v8400)
  t160 = (v8429 + v7913)
  t161 = (v8419 * v7794)
  t162 = (v8436 - v8444)
  t163 = (v8456 + v8448)
  t164 = (v8444 + v8369)
  t165 = (v8458 * v7878)
  t166 = zext<?>(v8619)
  t167 = concat(extract<63:8>(v8620), (extract<7:0>(v8400) ^ 0x66))
  t168 = concat(extract<63:8>(v8620), ((extract<7:0>(v8400) ^ 0x66) + 0xa8))
  t169 = zext<?>(v8637)
  t170 = zext<?>(v8644)
  t171 = zext<?>(v8669)
  t172 = zext<?>(v8679)
  t173 = concat(extract<63:8>(v8680), (extract<7:0>(v8400) ^ 0x98))
  t174 = concat(extract<63:8>(v8680), ((extract<7:0>(v8400) ^ 0x98) + 0x76))
  t175 = zext<?>(v8699)
  t176 = zext<?>(v8721)
  t177 = zext<?>(v8729)
  t178 = concat(extract<63:8>(v8730), (extract<7:0>(v8400) ^ 0x5c))
  t179 = concat(extract<63:8>(v8730), ((extract<7:0>(v8400) ^ 0x5c) + 0xa6))
  t180 = zext<?>(v8749)
  t181 = (v8757 * v8362)
  t182 = zext<?>(v8769)
  t183 = zext<?>(v8777)
  t184 = zext<?>(v8780)
  t185 = zext<?>(v8788)
  t186 = zext<?>(v8797)
  t187 = zext<?>(v8844)
  t188 = zext<?>(v8852)
  t189 = zext<?>(v8884)
  t190 = concat(0x0, (((~(v8919) & ~(v8923)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8944)
  t192 = zext<?>(v8955)
  t193 = zext<?>(v8979)
  t194 = zext<?>(v8987)
  t195 = zext<?>(v8995)
  t196 = zext<?>(v9012)
  t197 = concat(0x0, (((~(v9036) & ~(v9040)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v9044)
  t199 = concat(0x0, ((v9065 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9069)
  t201 = zext<?>(v9077)
  t202 = zext<?>(v9164)
  t203 = zext<?>(v9181)
  t204 = zext<?>(v9189)
  t205 = zext<?>(v9197)
  t206 = (v9212 ^ v9214)
  t207 = (v9227 + v9216)
  t208 = (v9243 + v9235)
  t209 = (v9687 ^ v9214)
  t210 = (v9691 + v7809)
  t211 = (v9679 * v7794)
  t212 = (v9372 + v9706)
  t213 = (v9698 - v9706)
  t214 = (v9737 + v9729)
  t215 = (v9747 ^ v9214)
  t216 = (v9756 ^ v9214)
  t217 = (v9758 - v9749)
  t218 = (v9773 + v9765)
  t219 = (v9749 + v7880)
  t220 = (v9791 + v9783)
  t221 = (v9775 * v9843)
  t222 = (v9801 + v9845)
  t223 = (v9739 * v9843)
  t224 = zext<?>(v10277)
  t225 = concat(extract<63:8>(v10278), ((((~(v7788) & ~(v7792)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9689)))
  t226 = zext<?>(v10298)
  t227 = (v10289 * v10299)
  t228 = (v10264 - v10316)
  t229 = (v10332 + v10324)
  t230 = (v10406 - v10316)
  t231 = zext<?>(v10571)
  t232 = concat(extract<63:8>(v10572), ((((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9689)))
  t233 = zext<?>(v10584)
  t234 = (v10416 * v10585)
  t235 = (v10776 - v10316)
  t236 = (v10786 - v10598)
  t237 = (v10802 + v10794)
  t238 = (v10316 + v7996)
  t239 = (v10820 + v10598)
  t240 = (v10859 * v8813)
  t241 = (v10861 - v10865)
  t242 = (v10867 * v10299)
  t243 = (v10875 + v10865)
  t244 = (v10887 - v10879)
  t245 = zext<?>(v10905)
  t246 = concat(extract<63:8>(v10906), (extract<7:0>(v10581) ^ 0x1a))
  t247 = concat(extract<63:8>(v10906), ((extract<7:0>(v10581) ^ 0x1a) + 0xe3))
  t248 = -(v10879)
  t249 = (v10940 * v10958)
  t250 = (v10948 + v10965)
  t251 = (v10977 + v10851)
  t252 = (v10979 + 0x1a2b6)
  t253 = -(v11032)
  t254 = (v11050 * v8087)
  t255 = (v11052 - v11032)
  t256 = (v11072 * v10958)
  t257 = (v11080 + v11064)
  t258 = (v11118 & v11148)
  t259 = (v11107 >> 0x29)
  t260 = zext<?>(v11182)
  t261 = zext<?>(v11198)
  t262 = zext<?>(v11222)
  t263 = -(v11128)
  t264 = (v11223 << 0x29)
  t265 = (v11237 + v11245)
  t266 = (v11260 * v10958)
  t267 = (v11268 + v11140)
  t268 = (v11291 * v11293)
  t269 = (v11433 * v11293)
  t270 = (v11449 + v11441)
  t271 = (v11451 + v11426)
  t272 = (v11481 * v10958)
  t273 = (v11489 + v11473)
  t274 = (v11512 ^ v11514)
  t275 = (v11516 + v7732)
  t276 = (v11531 - v11523)
  t277 = (v11541 + v11533)
  t278 = (v11551 | v7764)
  t279 = (v11553 | v9532)
  t280 = (v11560 | v9640)
  t281 = (v11567 | v10958)
  t282 = (v11574 * v11543)
  t283 = (v11585 + v11523)
  t284 = (v11581 + v11587)
  t285 = (v11048 * v11614)
  t286 = (v11616 * v10958)
  t287 = (v11620 + v11614)
  t288 = concat(0x0, ((((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0) | (((~(v7788) & ~(v7792)) == 1) ? 0x1 : 0x0)))
  t289 = zext<?>(v11644)
  t290 = zext<?>(v11647)
  t291 = (v11705 * v11698)
  t292 = (v11711 * v11713)
  t293 = extract<127:64>((zext<?>(v11711) * 0x12216e26df8860a2))
  t294 = (v11716 + v11707)
  t295 = (v11715 + v11728)
  t296 = ((v11738 + v11720) + zext<?>(v11732))
  t297 = (v11587 - v11814)
  t298 = -(v11814)
  t299 = (v11846 * v10958)
  t300 = (v11854 + v11838)
  t301 = (v11895 * v11439)
  t302 = (v11907 - v11903)
  t303 = (v11923 + v11915)
  t304 = (v11933 + v11903)
  t305 = (v11949 + v11941)
  t306 = (v11996 * v11439)
  t307 = -(v12004)
  t308 = (v12018 + v12008)
  t309 = (v12040 + v12032)
  t310 = (v12042 * v10585)
  t311 = (v12032 - v12050)
  t312 = (v12062 + v12054)
  t313 = (v12076 + v12016)
  t314 = (v12092 + v12050)
  t315 = (v12116 + v12108)
  t316 = (v12118 + v10987)
  t317 = (v12302 * v12300)
  t318 = (v12308 >> 0x20)
  t319 = (v12317 >> 0x3c)
  t320 = (v12310 >> (zext<64>(extract<7:0>(v12319)) & 0x3f))
  t321 = (v12326 ^ v12304)
  t322 = (v12335 * v12300)
  t323 = (v12342 ^ v12296)
  t324 = (v12298 << 0x30)
  t325 = (v12353 | v12192)
  t326 = (v12367 * v12346)
  t327 = -(v12369)
  t328 = (v12385 * v12346)
  t329 = (v12391 ^ v12296)
  t330 = (v12393 ^ v12387)
  t331 = (v12407 * v12346)
  t332 = (v12413 - v12409)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = (v3640 - v3647)
  t418 = extract<63:56>(v3540)
  t419 = extract<55:48>(v3540)
  t420 = extract<47:40>(v3540)
  t421 = extract<39:32>(v3540)
  t422 = extract<31:24>(v3540)
  t423 = extract<23:16>(v3540)
  t424 = extract<15:8>(v3540)
  t425 = extract<63:56>(v3625)
  t426 = extract<55:48>(v3625)
  t427 = extract<47:40>(v3625)
  t428 = extract<39:32>(v3625)
  t429 = extract<31:24>(v3625)
  t430 = extract<23:16>(v3625)
  t431 = extract<15:8>(v3625)
  t432 = (v3734 - v3741)
  t433 = (v3806 - v3813)
  t434 = ((v3821 == 1) ? 0x1 : 0x0)
  t435 = extract<63:56>(v4488)
  t436 = extract<55:48>(v4488)
  t437 = extract<47:40>(v4488)
  t438 = extract<39:32>(v4488)
  t439 = extract<31:24>(v4488)
  t440 = extract<23:16>(v4488)
  t441 = extract<15:8>(v4488)
  t442 = extract<63:56>(v4507)
  t443 = extract<55:48>(v4507)
  t444 = extract<47:40>(v4507)
  t445 = extract<39:32>(v4507)
  t446 = extract<31:24>(v4507)
  t447 = extract<23:16>(v4507)
  t448 = extract<15:8>(v4507)
  t449 = ((((v3821 == 1) ? 0x1 : 0x0) & ((v3749 == 1) ? 0x1 : 0x0)) & ((v3655 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v4582)
  t451 = (v4583 & 0x1)
  t452 = extract<63:56>(v4702)
  t453 = extract<55:48>(v4702)
  t454 = extract<47:40>(v4702)
  t455 = extract<39:32>(v4702)
  t456 = extract<31:24>(v4702)
  t457 = extract<23:16>(v4702)
  t458 = extract<15:8>(v4702)
  t459 = extract<63:56>(v4723)
  t460 = extract<55:48>(v4723)
  t461 = extract<47:40>(v4723)
  t462 = extract<39:32>(v4723)
  t463 = extract<31:24>(v4723)
  t464 = extract<23:16>(v4723)
  t465 = extract<15:8>(v4723)
  t466 = extract<63:56>(v4888)
  t467 = extract<55:48>(v4888)
  t468 = extract<47:40>(v4888)
  t469 = extract<39:32>(v4888)
  t470 = extract<31:24>(v4888)
  t471 = extract<23:16>(v4888)
  t472 = extract<15:8>(v4888)
  t473 = extract<63:56>(v4914)
  t474 = extract<55:48>(v4914)
  t475 = extract<47:40>(v4914)
  t476 = extract<39:32>(v4914)
  t477 = extract<31:24>(v4914)
  t478 = extract<23:16>(v4914)
  t479 = extract<15:8>(v4914)
  t480 = extract<63:56>(v4927)
  t481 = extract<55:48>(v4927)
  t482 = extract<47:40>(v4927)
  t483 = extract<39:32>(v4927)
  t484 = extract<31:24>(v4927)
  t485 = extract<23:16>(v4927)
  t486 = extract<15:8>(v4927)
  t487 = extract<63:56>(v4940)
  t488 = extract<55:48>(v4940)
  t489 = extract<47:40>(v4940)
  t490 = extract<39:32>(v4940)
  t491 = extract<31:24>(v4940)
  t492 = extract<23:16>(v4940)
  t493 = extract<15:8>(v4940)
  t494 = extract<63:56>(v4953)
  t495 = extract<55:48>(v4953)
  t496 = extract<47:40>(v4953)
  t497 = extract<39:32>(v4953)
  t498 = extract<31:24>(v4953)
  t499 = extract<23:16>(v4953)
  t500 = extract<15:8>(v4953)
  t501 = extract<63:56>(v4966)
  t502 = extract<55:48>(v4966)
  t503 = extract<47:40>(v4966)
  t504 = extract<39:32>(v4966)
  t505 = extract<31:24>(v4966)
  t506 = extract<23:16>(v4966)
  t507 = extract<15:8>(v4966)
  t508 = extract<63:56>(v4992)
  t509 = extract<55:48>(v4992)
  t510 = extract<47:40>(v4992)
  t511 = extract<39:32>(v4992)
  t512 = extract<31:24>(v4992)
  t513 = extract<23:16>(v4992)
  t514 = extract<15:8>(v4992)
  t515 = extract<63:56>(v5630)
  t516 = extract<55:48>(v5630)
  t517 = extract<47:40>(v5630)
  t518 = extract<39:32>(v5630)
  t519 = extract<31:24>(v5630)
  t520 = extract<23:16>(v5630)
  t521 = extract<15:8>(v5630)
  t522 = ((((v3749 == 1) ? 0x1 : 0x0) & ((v3655 == 1) ? 0x1 : 0x0)) & ((v3821 == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v5664)
  t524 = (v5665 & 0x1)
  t525 = extract<63:56>(v5671)
  t526 = extract<55:48>(v5671)
  t527 = extract<47:40>(v5671)
  t528 = extract<39:32>(v5671)
  t529 = extract<31:24>(v5670)
  t530 = extract<23:16>(v5670)
  t531 = extract<15:8>(v5670)
  t532 = extract<63:56>(v6120)
  t533 = extract<55:48>(v6120)
  t534 = extract<47:40>(v6120)
  t535 = extract<39:32>(v6120)
  t536 = extract<31:24>(v6120)
  t537 = extract<23:16>(v6120)
  t538 = extract<15:8>(v6120)
  t539 = extract<63:56>(v6431)
  t540 = extract<55:48>(v6431)
  t541 = extract<47:40>(v6431)
  t542 = extract<39:32>(v6431)
  t543 = extract<31:24>(v6431)
  t544 = extract<23:16>(v6431)
  t545 = extract<15:8>(v6431)
  t546 = extract<63:56>(v6707)
  t547 = extract<55:48>(v6707)
  t548 = extract<47:40>(v6707)
  t549 = extract<39:32>(v6707)
  t550 = extract<31:24>(v6707)
  t551 = extract<23:16>(v6707)
  t552 = extract<15:8>(v6707)
  t553 = extract<63:56>(v6720)
  t554 = extract<55:48>(v6720)
  t555 = extract<47:40>(v6720)
  t556 = extract<39:32>(v6720)
  t557 = extract<31:24>(v6720)
  t558 = extract<23:16>(v6720)
  t559 = extract<15:8>(v6720)
  t560 = extract<63:56>(v6652)
  t561 = extract<55:48>(v6652)
  t562 = extract<47:40>(v6652)
  t563 = extract<39:32>(v6652)
  t564 = extract<31:24>(v6652)
  t565 = extract<23:16>(v6652)
  t566 = extract<15:8>(v6652)
  t567 = extract<63:56>(v6808)
  t568 = extract<55:48>(v6808)
  t569 = extract<47:40>(v6808)
  t570 = extract<39:32>(v6808)
  t571 = extract<31:24>(v6808)
  t572 = extract<23:16>(v6808)
  t573 = extract<15:8>(v6808)
  t574 = extract<63:56>(v6843)
  t575 = extract<55:48>(v6843)
  t576 = extract<47:40>(v6843)
  t577 = extract<39:32>(v6843)
  t578 = extract<31:24>(v6843)
  t579 = extract<23:16>(v6843)
  t580 = extract<15:8>(v6843)
  t581 = extract<63:56>(v6936)
  t582 = extract<55:48>(v6936)
  t583 = extract<47:40>(v6936)
  t584 = extract<39:32>(v6936)
  t585 = extract<31:24>(v6936)
  t586 = extract<23:16>(v6936)
  t587 = extract<15:8>(v6936)
  t588 = extract<63:56>(v6971)
  t589 = extract<55:48>(v6971)
  t590 = extract<47:40>(v6971)
  t591 = extract<39:32>(v6971)
  t592 = extract<31:24>(v6971)
  t593 = extract<23:16>(v6971)
  t594 = extract<15:8>(v6971)
  t595 = extract<63:56>(v7034)
  t596 = extract<55:48>(v7034)
  t597 = extract<47:40>(v7034)
  t598 = extract<39:32>(v7034)
  t599 = extract<31:24>(v7034)
  t600 = extract<23:16>(v7034)
  t601 = extract<15:8>(v7034)
  t602 = extract<63:56>(v7130)
  t603 = extract<55:48>(v7130)
  t604 = extract<47:40>(v7130)
  t605 = extract<39:32>(v7130)
  t606 = extract<31:24>(v7130)
  t607 = extract<23:16>(v7130)
  t608 = extract<15:8>(v7130)
  t609 = extract<63:56>(v7216)
  t610 = extract<55:48>(v7216)
  t611 = extract<47:40>(v7216)
  t612 = extract<39:32>(v7216)
  t613 = extract<31:24>(v7216)
  t614 = extract<23:16>(v7216)
  t615 = extract<15:8>(v7216)
  t616 = extract<63:56>(v7373)
  t617 = extract<55:48>(v7373)
  t618 = extract<47:40>(v7373)
  t619 = extract<39:32>(v7373)
  t620 = extract<31:24>(v7373)
  t621 = extract<23:16>(v7373)
  t622 = extract<15:8>(v7373)
  t623 = extract<63:56>(v7485)
  t624 = extract<55:48>(v7485)
  t625 = extract<47:40>(v7485)
  t626 = extract<39:32>(v7485)
  t627 = extract<31:24>(v7485)
  t628 = extract<23:16>(v7485)
  t629 = extract<15:8>(v7485)
  t630 = extract<63:56>(v7705)
  t631 = extract<55:48>(v7705)
  t632 = extract<47:40>(v7705)
  t633 = extract<39:32>(v7705)
  t634 = extract<31:24>(v7705)
  t635 = extract<23:16>(v7705)
  t636 = extract<15:8>(v7705)
  t637 = (v7745 - v7747)
  t638 = (v7745 - v7777)
  t639 = (v7745 - v7859)
  t640 = extract<63:56>(v7868)
  t641 = extract<55:48>(v7868)
  t642 = extract<47:40>(v7868)
  t643 = extract<39:32>(v7868)
  t644 = extract<31:24>(v7868)
  t645 = extract<23:16>(v7868)
  t646 = extract<15:8>(v7868)
  t647 = extract<63:56>(v7974)
  t648 = extract<55:48>(v7974)
  t649 = extract<47:40>(v7974)
  t650 = extract<39:32>(v7974)
  t651 = extract<31:24>(v7974)
  t652 = extract<23:16>(v7974)
  t653 = extract<15:8>(v7974)
  t654 = extract<63:56>(v7996)
  t655 = extract<55:48>(v7996)
  t656 = extract<47:40>(v7996)
  t657 = extract<39:32>(v7996)
  t658 = extract<31:24>(v7996)
  t659 = extract<23:16>(v7996)
  t660 = extract<15:8>(v7996)
  t661 = extract<63:56>(v8009)
  t662 = extract<55:48>(v8009)
  t663 = extract<47:40>(v8009)
  t664 = extract<39:32>(v8009)
  t665 = extract<31:24>(v8009)
  t666 = extract<23:16>(v8009)
  t667 = extract<15:8>(v8009)
  t668 = extract<63:56>(v8022)
  t669 = extract<55:48>(v8022)
  t670 = extract<47:40>(v8022)
  t671 = extract<39:32>(v8022)
  t672 = extract<31:24>(v8022)
  t673 = extract<23:16>(v8022)
  t674 = extract<15:8>(v8022)
  t675 = extract<63:56>(v8035)
  t676 = extract<55:48>(v8035)
  t677 = extract<47:40>(v8035)
  t678 = extract<39:32>(v8035)
  t679 = extract<31:24>(v8035)
  t680 = extract<23:16>(v8035)
  t681 = extract<15:8>(v8035)
  t682 = extract<63:56>(v8048)
  t683 = extract<55:48>(v8048)
  t684 = extract<47:40>(v8048)
  t685 = extract<39:32>(v8048)
  t686 = extract<31:24>(v8048)
  t687 = extract<23:16>(v8048)
  t688 = extract<15:8>(v8048)
  t689 = extract<63:56>(v8074)
  t690 = extract<55:48>(v8074)
  t691 = extract<47:40>(v8074)
  t692 = extract<39:32>(v8074)
  t693 = extract<31:24>(v8074)
  t694 = extract<23:16>(v8074)
  t695 = extract<15:8>(v8074)
  t696 = extract<63:56>(v8087)
  t697 = extract<55:48>(v8087)
  t698 = extract<47:40>(v8087)
  t699 = extract<39:32>(v8087)
  t700 = extract<31:24>(v8087)
  t701 = extract<23:16>(v8087)
  t702 = extract<15:8>(v8087)
  t703 = extract<63:56>(v8126)
  t704 = extract<55:48>(v8126)
  t705 = extract<47:40>(v8126)
  t706 = extract<39:32>(v8126)
  t707 = extract<31:24>(v8126)
  t708 = extract<23:16>(v8126)
  t709 = extract<15:8>(v8126)
  t710 = extract<31:0>(v8400)
  t711 = (extract<31:0>(v8009) * 0xa4a28a9)
  t712 = (v8637 << (zext<32>(((extract<7:0>(v8400) ^ 0x66) + 0xa8)) & 0x1f))
  t713 = (v8644 ^ v8637)
  t714 = (v8669 >> (zext<32>(((extract<7:0>(v8400) ^ 0x98) + 0x76)) & 0x1f))
  t715 = (v8699 ^ v8669)
  t716 = (v8721 << (zext<32>(((extract<7:0>(v8400) ^ 0x5c) + 0xa6)) & 0x1f))
  t717 = (v8749 ^ v8721)
  t718 = (v8777 ^ 0x4d1a712)
  t719 = (v8780 + 0x701094ee)
  t720 = (v8769 * v8788)
  t721 = (v8797 & 0x7ff)
  t722 = extract<63:56>(v8813)
  t723 = extract<55:48>(v8813)
  t724 = extract<47:40>(v8813)
  t725 = extract<39:32>(v8813)
  t726 = extract<31:24>(v8797)
  t727 = extract<23:16>(v8797)
  t728 = extract<15:8>(v8797)
  t729 = (v8797 >> 0xb)
  t730 = -(extract<15:0>(v8844))
  t731 = (v8884 + extract<31:0>(v8925))
  t732 = (v8944 & 0x7ff)
  t733 = (0x7ff & v8944)
  t734 = (v8944 << 0xb)
  t735 = (v8987 | v8852)
  t736 = (v8797 >> 0x16)
  t737 = -(extract<15:0>(v8955))
  t738 = (v9044 & 0x7ff)
  t739 = (extract<31:0>(v9067) & extract<31:0>(v8925))
  t740 = (v9069 | extract<31:0>(v9042))
  t741 = (v9012 + v9077)
  t742 = (v9164 << 0x16)
  t743 = (v8995 & 0x3fffff)
  t744 = (v9189 | v9181)
  t745 = extract<31:24>(v9197)
  t746 = extract<23:16>(v9197)
  t747 = extract<15:8>(v9197)
  t748 = extract<63:56>(v9710)
  t749 = extract<55:48>(v9710)
  t750 = extract<47:40>(v9710)
  t751 = extract<39:32>(v9710)
  t752 = extract<31:24>(v9710)
  t753 = extract<23:16>(v9710)
  t754 = extract<15:8>(v9710)
  t755 = extract<63:56>(v9849)
  t756 = extract<55:48>(v9849)
  t757 = extract<47:40>(v9849)
  t758 = extract<39:32>(v9849)
  t759 = extract<31:24>(v9849)
  t760 = extract<23:16>(v9849)
  t761 = extract<15:8>(v9849)
  t762 = extract<63:56>(v10064)
  t763 = extract<55:48>(v10064)
  t764 = extract<47:40>(v10064)
  t765 = extract<39:32>(v10064)
  t766 = extract<31:24>(v10064)
  t767 = extract<23:16>(v10064)
  t768 = extract<15:8>(v10064)
  t769 = extract<31:0>(v10275)
  t770 = ((((~(v7788) & ~(v7792)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9689))
  t771 = zext<?>(v10297)
  t772 = extract<63:56>(v10299)
  t773 = extract<55:48>(v10299)
  t774 = extract<47:40>(v10299)
  t775 = extract<39:32>(v10299)
  t776 = extract<31:24>(v10298)
  t777 = extract<23:16>(v10298)
  t778 = extract<15:8>(v10298)
  t779 = extract<31:0>(v10569)
  t780 = ((((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9689))
  t781 = zext<?>(v10583)
  t782 = extract<63:56>(v10585)
  t783 = extract<55:48>(v10585)
  t784 = extract<47:40>(v10585)
  t785 = extract<39:32>(v10585)
  t786 = extract<31:24>(v10584)
  t787 = extract<23:16>(v10584)
  t788 = extract<15:8>(v10584)
  t789 = extract<63:56>(v10655)
  t790 = extract<55:48>(v10655)
  t791 = extract<47:40>(v10655)
  t792 = extract<39:32>(v10655)
  t793 = extract<31:24>(v10655)
  t794 = extract<23:16>(v10655)
  t795 = extract<15:8>(v10655)
  t796 = extract<31:0>(v10581)
  t797 = extract<63:56>(v10987)
  t798 = extract<55:48>(v10987)
  t799 = extract<47:40>(v10987)
  t800 = extract<39:32>(v10987)
  t801 = extract<31:24>(v10987)
  t802 = extract<23:16>(v10987)
  t803 = extract<15:8>(v10987)
  t804 = extract<63:56>(v10969)
  t805 = extract<55:48>(v10969)
  t806 = extract<47:40>(v10969)
  t807 = extract<39:32>(v10969)
  t808 = extract<31:24>(v10969)
  t809 = extract<23:16>(v10969)
  t810 = extract<15:8>(v10969)
  t811 = extract<63:56>(v11084)
  t812 = extract<55:48>(v11084)
  t813 = extract<47:40>(v11084)
  t814 = extract<39:32>(v11084)
  t815 = extract<31:24>(v11084)
  t816 = extract<23:16>(v11084)
  t817 = extract<15:8>(v11084)
  t818 = extract<31:0>(v11166)
  t819 = (extract<31:0>(v11166) + zext<?>(v11192))
  t820 = (v11198 - (v11182 + zext<?>(v11216)))
  t821 = extract<63:56>(v11272)
  t822 = extract<55:48>(v11272)
  t823 = extract<47:40>(v11272)
  t824 = extract<39:32>(v11272)
  t825 = extract<31:24>(v11272)
  t826 = extract<23:16>(v11272)
  t827 = extract<15:8>(v11272)
  t828 = extract<63:56>(v11493)
  t829 = extract<55:48>(v11493)
  t830 = extract<47:40>(v11493)
  t831 = extract<39:32>(v11493)
  t832 = extract<31:24>(v11493)
  t833 = extract<23:16>(v11493)
  t834 = extract<15:8>(v11493)
  t835 = extract<63:56>(v11595)
  t836 = extract<55:48>(v11595)
  t837 = extract<47:40>(v11595)
  t838 = extract<39:32>(v11595)
  t839 = extract<31:24>(v11595)
  t840 = extract<23:16>(v11595)
  t841 = extract<15:8>(v11595)
  t842 = ((((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0) | (((~(v7788) & ~(v7792)) == 1) ? 0x1 : 0x0))
  t843 = zext<?>(v11643)
  t844 = (v11644 & extract<31:0>(v11514))
  t845 = extract<63:56>(v11624)
  t846 = extract<55:48>(v11624)
  t847 = extract<47:40>(v11624)
  t848 = extract<39:32>(v11624)
  t849 = extract<31:24>(v11624)
  t850 = extract<23:16>(v11624)
  t851 = extract<15:8>(v11624)
  t852 = extract<63:56>(v11858)
  t853 = extract<55:48>(v11858)
  t854 = extract<47:40>(v11858)
  t855 = extract<39:32>(v11858)
  t856 = extract<31:24>(v11858)
  t857 = extract<23:16>(v11858)
  t858 = extract<15:8>(v11858)
  t859 = extract<63:56>(v11963)
  t860 = extract<55:48>(v11963)
  t861 = extract<47:40>(v11963)
  t862 = extract<39:32>(v11963)
  t863 = extract<31:24>(v11963)
  t864 = extract<23:16>(v11963)
  t865 = extract<15:8>(v11963)
  t866 = extract<63:56>(v12174)
  t867 = extract<55:48>(v12174)
  t868 = extract<47:40>(v12174)
  t869 = extract<39:32>(v12174)
  t870 = extract<31:24>(v12174)
  t871 = extract<23:16>(v12174)
  t872 = extract<15:8>(v12174)
  t873 = extract<63:56>(v12182)
  t874 = extract<55:48>(v12182)
  t875 = extract<47:40>(v12182)
  t876 = extract<39:32>(v12182)
  t877 = extract<31:24>(v12182)
  t878 = extract<23:16>(v12182)
  t879 = extract<15:8>(v12182)
  t880 = extract<63:56>(v12214)
  t881 = extract<55:48>(v12214)
  t882 = extract<47:40>(v12214)
  t883 = extract<39:32>(v12214)
  t884 = extract<31:24>(v12214)
  t885 = extract<23:16>(v12214)
  t886 = extract<15:8>(v12214)
  t887 = extract<63:56>(v12212)
  t888 = extract<55:48>(v12212)
  t889 = extract<47:40>(v12212)
  t890 = extract<39:32>(v12212)
  t891 = extract<31:24>(v12212)
  t892 = extract<23:16>(v12212)
  t893 = extract<15:8>(v12212)
  t894 = extract<7:0>(v12360)
  t895 = (0x2 * extract<7:0>(v12360))
  t896 = (0x3 * extract<7:0>(v12360))
  t897 = (0x4 * extract<7:0>(v12360))
  t898 = (0x5 * extract<7:0>(v12360))
  t899 = (0x6 * extract<7:0>(v12360))
  t900 = (0x7 * extract<7:0>(v12360))
  t901 = (0x8 * extract<7:0>(v12360))
  t902 = (0x9 * extract<7:0>(v12360))
  t903 = (0xa * extract<7:0>(v12360))
  t904 = (0xb * extract<7:0>(v12360))
  t905 = (0xc * extract<7:0>(v12360))
  t906 = (0xd * extract<7:0>(v12360))
  t907 = (0xe * extract<7:0>(v12360))
  t908 = (0xf * extract<7:0>(v12360))
  t909 = (0x10 * extract<7:0>(v12360))
  t910 = (0x11 * extract<7:0>(v12360))
  t911 = (0x12 * extract<7:0>(v12360))
  t912 = (0x13 * extract<7:0>(v12360))
  t913 = (0x14 * extract<7:0>(v12360))
  t914 = (0x15 * extract<7:0>(v12360))
  t915 = (0x16 * extract<7:0>(v12360))
  t916 = (0x17 * extract<7:0>(v12360))
  t917 = (0x18 * extract<7:0>(v12360))
  t918 = (0x19 * extract<7:0>(v12360))
  t919 = (0x1a * extract<7:0>(v12360))
  t920 = (0x1b * extract<7:0>(v12360))
  t921 = (0x1c * extract<7:0>(v12360))
  t922 = (0x1d * extract<7:0>(v12360))
  t923 = (0x1e * extract<7:0>(v12360))
  t924 = (0x1f * extract<7:0>(v12360))
  t925 = (0x20 * extract<7:0>(v12360))
  t926 = (0x21 * extract<7:0>(v12360))
  t927 = (0x22 * extract<7:0>(v12360))
  t928 = (0x23 * extract<7:0>(v12360))
  t929 = (0x24 * extract<7:0>(v12360))
  t930 = (0x25 * extract<7:0>(v12360))
  t931 = (0x26 * extract<7:0>(v12360))
  t932 = (0x27 * extract<7:0>(v12360))
  t933 = (0x28 * extract<7:0>(v12360))
  t934 = (0x29 * extract<7:0>(v12360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401c7cef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141382852: mov rbp, rsp
    rbp = v2770;

    // 0x14138285c: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141382864: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1413828b1: imul rsi, rcx
    rsi = v2866;

    // 0x1413828da: mov r15, r9
    r15 = v2909;

    // 0x1413828f5: mov rdi, r9
    rdi = v2915;

    // 0x1413828ff: mov r11, r9
    r11 = v2915;

    // 0x141382914: mov rbx, r9
    rbx = v2915;

    // 0x141382938: imul rdi, r15
    rdi = v3023;

    // 0x141382960: imul rcx, r8
    rcx = v3092;

    // 0x141382981: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1413829b3: imul rdx, r15
    rdx = v3169;

    // 0x1413829be: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1413829d0: mov rdx, r13
    rdx = v3218;

    // 0x1413829d3: xor rdx, rax
    rdx = v3220;

    // 0x1413829da: mov rcx, rdx
    rcx = v3231;

    // 0x1413829e1: mov rdi, rdx
    rdi = v3231;

    // 0x1413829e8: shr rdi, cl
    rdi = v3246;

    // 0x1413829ee: mov r9, rdi
    r9 = v3260;

    // 0x1413829fb: mov r8, r13
    r8 = v3218;

    // 0x1413829fe: xor r8, rdi
    r8 = v3269;

    // 0x141382a05: mov rcx, r8
    rcx = v3280;

    // 0x141382a0c: mov rdx, r8
    rdx = v3280;

    // 0x141382a2e: mov rdi, r13
    rdi = v3218;

    // 0x141382a31: xor rdi, rax
    rdi = v3331;

    // 0x141382a38: mov rcx, rdi
    rcx = v3342;

    // 0x141382a3f: mov r8, rdi
    r8 = v3342;

    // 0x141382a82: mov rdx, r13
    rdx = v3218;

    // 0x141382a85: xor rdx, rax
    rdx = v3436;

    // 0x141382a8c: mov rcx, rdx
    rcx = v3447;

    // 0x141382a93: mov rdi, rdx
    rdi = v3447;

    // 0x141382ac1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141382ad3: mov rdi, rcx
    rdi = v3534;

    // 0x141382ad6: mov r11, rcx
    r11 = v3534;

    // 0x141382ad9: xor rdi, rax
    rdi = t1;

    // 0x141382adc: imul rdi, rax
    rdi = t2;

    // 0x141382ae0: mov rcx, rdi
    rcx = v3549;

    // 0x141382ae3: shr rcx, 0x3c
    rcx = t3;

    // 0x141382ae7: mov rdx, rdi
    rdx = v3549;

    // 0x141382aea: shr rdx, 0x20
    rdx = t4;

    // 0x141382aee: shr rdx, cl
    rdx = t5;

    // 0x141382afb: mov r9, r11
    r9 = v3540;

    // 0x141382afe: xor r9, r8
    r9 = t6;

    // 0x141382b01: imul r9, r8
    r9 = t7;

    // 0x141382b05: mov rcx, r9
    rcx = v3589;

    // 0x141382b08: shr rcx, 0x3c
    rcx = t8;

    // 0x141382b0c: mov r10, r9
    r10 = v3589;

    // 0x141382b0f: shr r10, 0x20
    r10 = t9;

    // 0x141382b13: shr r10, cl
    r10 = t10;

    // 0x141382b16: xor rdx, rdi
    rdx = t11;

    // 0x141382b19: imul rdx, rax
    rdx = t12;

    // 0x141382b1d: xor r10, r9
    r10 = t13;

    // 0x141382b20: imul r10, r8
    r10 = t14;

    // 0x141382b24: xor r10, rdx
    r10 = t15;

    // 0x141382b46: mov rdi, r11
    rdi = v3540;

    // 0x141382b49: xor rdi, rax
    rdi = t16;

    // 0x141382b4c: imul rdi, rax
    rdi = t17;

    // 0x141382b50: mov rcx, rdi
    rcx = v3683;

    // 0x141382b53: shr rcx, 0x3c
    rcx = t18;

    // 0x141382b57: mov r8, rdi
    r8 = v3683;

    // 0x141382b5a: shr r8, 0x20
    r8 = t19;

    // 0x141382b5e: shr r8, cl
    r8 = t20;

    // 0x141382b61: xor r8, rdi
    r8 = t21;

    // 0x141382b64: imul r8, rax
    r8 = t22;

    // 0x141382b6c: xor r8, rdx
    r8 = t23;

    // 0x141382b8a: mov rdi, r11
    rdi = v3540;

    // 0x141382b8d: xor rdi, rax
    rdi = t24;

    // 0x141382b90: imul rdi, rax
    rdi = t25;

    // 0x141382b94: mov rcx, rdi
    rcx = v3766;

    // 0x141382b97: shr rcx, 0x3c
    rcx = t26;

    // 0x141382b9b: mov r8, rdi
    r8 = v3766;

    // 0x141382b9e: shr r8, 0x20
    r8 = t27;

    // 0x141382ba2: shr r8, cl
    r8 = t28;

    // 0x141382ba5: xor r8, rdi
    r8 = t29;

    // 0x141382ba8: imul r8, rax
    r8 = t30;

    // 0x141382bac: xor r8, rdx
    r8 = t31;

    // 0x141382bbc: sete r15b
    r15 = t32;

    // 0x141382bce: mov r8, rbx
    r8 = v2965;

    // 0x141382bd1: mov r9, rbx
    r9 = v2965;

    // 0x141382bdb: mov rcx, r9
    rcx = v3842;

    // 0x141382be2: mov rax, r9
    rax = v3842;

    // 0x141382bfd: mov rcx, rbx
    rcx = v3880;

    // 0x141382c04: mov rdx, rbx
    rdx = v3880;

    // 0x141382c33: sete r11b
    r11 = t33;

    // 0x141382c45: mov r10, r8
    r10 = v3831;

    // 0x141382c4f: mov rdi, r8
    rdi = v3831;

    // 0x141382c59: mov rcx, rdi
    rcx = v3988;

    // 0x141382c60: mov r9, rdi
    r9 = v3988;

    // 0x141382ca1: mov rdi, r10
    rdi = v3966;

    // 0x141382cab: mov rcx, rdi
    rcx = v4083;

    // 0x141382cb2: mov r9, rdi
    r9 = v4083;

    // 0x141382cea: mov rdi, r13
    rdi = v3218;

    // 0x141382ced: xor rdi, rax
    rdi = v4156;

    // 0x141382cf4: mov rcx, rdi
    rcx = v4167;

    // 0x141382cfb: mov rdx, rdi
    rdx = v4167;

    // 0x141382d16: mov rdi, r13
    rdi = v3218;

    // 0x141382d19: xor rdi, rax
    rdi = v4207;

    // 0x141382d20: mov rcx, rdi
    rcx = v4218;

    // 0x141382d27: mov r9, rdi
    r9 = v4218;

    // 0x141382d52: mov r9, r13
    r9 = v3218;

    // 0x141382d5c: xor r9, rdi
    r9 = v4274;

    // 0x141382d63: mov rcx, r9
    rcx = v4296;

    // 0x141382d6a: mov r10, r9
    r10 = v4296;

    // 0x141382da2: xor r13, rdi
    r13 = v4372;

    // 0x141382da9: mov rcx, r13
    rcx = v4381;

    // 0x141382db0: mov r10, r13
    r10 = v4381;

    // 0x141382dc1: mov r13, qword ptr [rbp - 0x40]
    r13 = v3063;

    // 0x141382dfa: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141382dff: add rcx, rax
    rcx = t34;

    // 0x141382e06: add rax, qword ptr [r12 + 0x100]
    rax = t35;

    // 0x141382e15: mov rdi, r14
    rdi = v2794;

    // 0x141382e21: mov r10, qword ptr [rbp - 0x20]
    r10 = v2822;

    // 0x141382e2d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x141382e34: and r15b, byte ptr [rbp - 0x18]
    r15 = t36;

    // 0x141382e38: and r15b, byte ptr [rbp - 0x28]
    r15 = t37;

    // 0x141382e3c: movzx r9d, r15b
    r9 = t38;

    // 0x141382e40: and r9d, r10d
    r9 = t39;

    // 0x141382e56: mov r8, qword ptr [rbp - 0x48]
    r8 = v3503;

    // 0x141382e62: or rax, rcx
    rax = v4552;

    // 0x141382e68: or rax, r14
    rax = v4644;

    // 0x141382e6b: or rax, rdx
    rax = v4651;

    // 0x141382e6e: or rax, r9
    rax = t40;

    // 0x141382e71: or rax, r10
    rax = v4665;

    // 0x141382e7e: imul rcx, rax
    rcx = t41;

    // 0x141382e8c: mul rdx
    rax = t42;
    rdx = t43;

    // 0x141382e8f: add rdx, rcx
    rdx = t44;

    // 0x141382e9c: add rax, rcx
    rax = t45;

    // 0x141382eb0: adc rcx, rdx
    rcx = t46;

    // 0x141382ecd: mov r14, qword ptr [rbp - 0x98]
    r14 = v3831;

    // 0x141382ee8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2923;

    // 0x141382eef: mov r8, qword ptr [rbp - 0x78]
    r8 = v2943;

    // 0x141382f0e: mov rdi, r15
    rdi = v4817;

    // 0x141382f18: imul rdi, r11
    rdi = v4821;

    // 0x141382f26: mov r13, rcx
    r13 = v4763;

    // 0x141382f39: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x141382f41: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141382f59: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141382f65: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141382f74: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141382f83: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141382f92: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141382fb0: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141382fc9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3199;

    // 0x141382fd8: mov rax, r15
    rax = v4817;

    // 0x141382fde: imul rax, r11
    rax = v5036;

    // 0x141382fe9: mov rdx, r14
    rdx = v4759;

    // 0x141382fef: mov r12, r13
    r12 = v4844;

    // 0x141383003: mov r13, r15
    r13 = v4817;

    // 0x141383009: imul r13, r11
    r13 = v5095;

    // 0x141383021: mov rdi, qword ptr [rdi + r10]
    rdi = v5007;

    // 0x141383030: mov r12, r15
    r12 = v4817;

    // 0x141383036: imul r12, r11
    r12 = v5171;

    // 0x141383065: mov r10, r15
    r10 = v4817;

    // 0x14138306b: imul r10, r11
    r10 = v5239;

    // 0x141383083: mov rbx, rdi
    rbx = v5185;

    // 0x14138308f: mov rax, qword ptr [rax + rcx]
    rax = v5007;

    // 0x1413830a8: mov rax, r15
    rax = v4817;

    // 0x1413830ae: imul rax, r11
    rax = v5333;

    // 0x1413830c2: mov r14, rdx
    r14 = v5050;

    // 0x1413830cb: mov rax, r8
    rax = v4782;

    // 0x1413830d1: mov r8, qword ptr [r13 + r9]
    r8 = v5007;

    // 0x1413830f5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3218;

    // 0x1413830fc: mov r9, rbx
    r9 = v5435;

    // 0x1413830ff: xor r9, rax
    r9 = v5433;

    // 0x141383106: mov rcx, r9
    rcx = v5446;

    // 0x14138310d: mov rdi, r9
    rdi = v5446;

    // 0x141383114: shr rdi, cl
    rdi = v5461;

    // 0x141383117: imul r15, r11
    r15 = v5425;

    // 0x141383155: mov r8, qword ptr [rbp - 0x58]
    r8 = v3540;

    // 0x141383159: xor r8, r9
    r8 = t47;

    // 0x14138315c: imul r8, r9
    r8 = t48;

    // 0x141383160: mov rcx, r8
    rcx = v5557;

    // 0x141383163: shr rcx, 0x3c
    rcx = t49;

    // 0x141383167: mov r10, r8
    r10 = v5557;

    // 0x14138316a: shr r10, 0x20
    r10 = t50;

    // 0x14138316e: shr r10, cl
    r10 = t51;

    // 0x141383171: mov rcx, qword ptr [r12 + rsi]
    rcx = v5007;

    // 0x141383179: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3521;

    // 0x141383183: xor r10, r8
    r10 = t52;

    // 0x141383186: imul r10, r9
    r10 = t53;

    // 0x14138318a: xor r10, qword ptr [rbp - 0x60]
    r10 = t54;

    // 0x141383192: mov al, byte ptr [rbp - 0x18]
    rax = t55;

    // 0x141383195: and al, byte ptr [rbp - 0x28]
    rax = t56;

    // 0x141383198: and al, byte ptr [rbp - 2]
    rax = t57;

    // 0x14138319b: movzx esi, al
    rsi = t58;

    // 0x14138319e: mov rax, qword ptr [rbp - 0x20]
    rax = v2822;

    // 0x1413831a2: and esi, eax
    rsi = t59;

    // 0x1413831ac: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2794;

    // 0x1413831c0: sub rcx, rdx
    rcx = v5702;

    // 0x1413831ca: imul rcx, rax
    rcx = v5704;

    // 0x1413831ce: add rcx, rdx
    rcx = v5725;

    // 0x1413831d1: mov rdx, r10
    rdx = v5630;

    // 0x1413831d4: sub rdx, rcx
    rdx = t60;

    // 0x1413831e1: add rax, rdx
    rax = t61;

    // 0x1413831e4: imul rax, rsi
    rax = t62;

    // 0x1413831e8: add rax, rcx
    rax = t63;

    // 0x1413831fc: mov rcx, r14
    rcx = v5778;

    // 0x141383203: mov r8, r14
    r8 = v5778;

    // 0x14138321b: mov rsi, r8
    rsi = v5818;

    // 0x14138322e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2911;

    // 0x141383234: mov r11, rdx
    r11 = v5858;

    // 0x141383248: sub rdx, rax
    rdx = t64;

    // 0x141383252: imul rdx, rcx
    rdx = v5887;

    // 0x141383256: sub rsi, rax
    rsi = t65;

    // 0x141383259: sub rsi, rdx
    rsi = t66;

    // 0x141383266: mov r9, rbx
    r9 = v5435;

    // 0x141383269: xor r9, r8
    r9 = v5928;

    // 0x141383270: mov rcx, r9
    rcx = v5939;

    // 0x141383277: mov rdi, r9
    rdi = v5939;

    // 0x14138328b: add rcx, rsi
    rcx = t67;

    // 0x1413832a0: lea rsi, [rdx + rcx]
    rsi = v5908;

    // 0x1413832a4: add rsi, rax
    rsi = t68;

    // 0x1413832a7: sub rdi, rax
    rdi = t69;

    // 0x1413832aa: sub rdi, rdx
    rdi = t70;

    // 0x1413832ad: sub rdi, rcx
    rdi = v6018;

    // 0x1413832b0: mov rax, qword ptr [rbp - 0x40]
    rax = v3063;

    // 0x1413832c8: sub rax, rsi
    rax = t71;

    // 0x1413832cb: imul rax, rcx
    rax = v6058;

    // 0x1413832cf: sub rdi, rax
    rdi = t72;

    // 0x1413832dc: add rcx, rdi
    rcx = t73;

    // 0x1413832df: add rsi, qword ptr [rbp - 0x48]
    rsi = t74;

    // 0x1413832e3: add rsi, rax
    rsi = t75;

    // 0x1413832f0: add rax, rsi
    rax = t76;

    // 0x1413832f3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4458;

    // 0x1413832fe: add rax, rcx
    rax = v6106;

    // 0x14138330a: mov r8, rbx
    r8 = v5435;

    // 0x141383310: mov r9, rbx
    r9 = v5435;

    // 0x141383313: mov rsi, rbx
    rsi = v5435;

    // 0x141383324: mov rcx, r10
    rcx = v6168;

    // 0x141383332: mov rax, rdi
    rax = v6181;

    // 0x141383344: add rax, rdx
    rax = v6194;

    // 0x141383347: mov r11, rax
    r11 = v6209;

    // 0x14138334a: add rax, rcx
    rax = v6174;

    // 0x14138335a: add rcx, rcx
    rcx = v6229;

    // 0x141383367: add rbx, rax
    rbx = v6244;

    // 0x14138336a: mov r14, rbx
    r14 = v6246;

    // 0x14138336d: sub rbx, rcx
    rbx = v6246;

    // 0x14138338d: mov rcx, rsi
    rcx = v6152;

    // 0x1413833ac: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4488;

    // 0x1413833b0: sub rcx, r13
    rcx = t77;

    // 0x1413833b3: mov r10, r12
    r10 = v6114;

    // 0x1413833b6: or r10, qword ptr [rbp - 0x10]
    r10 = v6043;

    // 0x1413833ba: mov r8, qword ptr [rbp - 0x30]
    r8 = v5712;

    // 0x1413833c2: or r8, qword ptr [rbp - 0x50]
    r8 = v6374;

    // 0x1413833c6: or r8, r10
    r8 = v6381;

    // 0x1413833c9: or r8, qword ptr [rbp - 0x28]
    r8 = t78;

    // 0x1413833cd: or r8, qword ptr [rbp - 0x38]
    r8 = v6395;

    // 0x1413833d1: imul rcx, r8
    rcx = t79;

    // 0x1413833e9: add rcx, r9
    rcx = t80;

    // 0x141383400: mov rdi, rax
    rdi = v6219;

    // 0x141383413: mov rcx, rdx
    rcx = v6459;

    // 0x141383448: mov rax, qword ptr [rbp - 0xd0]
    rax = v5219;

    // 0x14138344f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5247;

    // 0x141383456: mov rdx, qword ptr [rdx + rax]
    rdx = v5007;

    // 0x141383467: mov rax, qword ptr [rbp - 0x100]
    rax = v4888;

    // 0x14138346e: sub rax, rcx
    rax = t81;

    // 0x141383471: imul rax, r8
    rax = t82;

    // 0x141383475: add rax, rcx
    rax = t83;

    // 0x141383478: mov rbx, rax
    rbx = v6644;

    // 0x14138347b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4132;

    // 0x14138348e: mov r11, qword ptr [rbp - 0x108]
    r11 = v4901;

    // 0x1413834a6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5313;

    // 0x1413834ad: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5341;

    // 0x1413834b4: mov rcx, qword ptr [rdi + rcx]
    rcx = v5007;

    // 0x1413834b8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5407;

    // 0x1413834bc: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5475;

    // 0x1413834c3: mov rdi, qword ptr [r14 + rdi]
    rdi = v5007;

    // 0x1413834c7: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1413834ce: mov r14, qword ptr [rbp - 0x20]
    r14 = v6120;

    // 0x1413834d6: mov r14, qword ptr [rbp - 0x80]
    r14 = v6431;

    // 0x1413834e4: setne bl
    rbx = t84;

    // 0x1413834e7: or bl, sil
    rbx = t84;

    // 0x1413834ea: and bl, al
    rbx = t85;

    // 0x1413834ef: or rbx, r10
    rbx = v6365;

    // 0x1413834f2: mov rax, r11
    rax = v6669;

    // 0x1413834f5: imul rax, rbx
    rax = v6769;

    // 0x141383501: mov rax, qword ptr [rbp - 0x110]
    rax = v4914;

    // 0x141383508: sub rax, rcx
    rax = t86;

    // 0x14138350b: imul rax, rbx
    rax = v6796;

    // 0x14138350f: add rax, rcx
    rax = t87;

    // 0x141383517: mov rax, qword ptr [rbp - 0x118]
    rax = v4927;

    // 0x14138351e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5586;

    // 0x141383522: sub rax, rcx
    rax = t88;

    // 0x141383525: imul rax, rbx
    rax = v6831;

    // 0x141383529: add rax, rcx
    rax = t89;

    // 0x141383546: imul rax, rbx
    rax = v6864;

    // 0x141383563: imul rax, rbx
    rax = v6891;

    // 0x141383584: mov rax, qword ptr [rbp - 0x150]
    rax = v4507;

    // 0x14138358b: sub rax, r13
    rax = t90;

    // 0x14138358e: imul rax, r8
    rax = t91;

    // 0x141383592: add rax, r9
    rax = t92;

    // 0x14138359d: mov rax, qword ptr [rbp - 0x128]
    rax = v4940;

    // 0x1413835a4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5293;

    // 0x1413835ab: sub rax, rcx
    rax = t93;

    // 0x1413835ae: imul rax, rbx
    rax = v6959;

    // 0x1413835b2: add rax, rcx
    rax = t94;

    // 0x1413835c7: mov rcx, r15
    rcx = v5693;

    // 0x1413835da: mov rax, qword ptr [rbp - 0x130]
    rax = v4953;

    // 0x1413835e1: xor rsi, rax
    rsi = t95;

    // 0x1413835e4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5142;

    // 0x1413835e8: sub rax, rdx
    rax = t96;

    // 0x1413835eb: imul rax, rbx
    rax = v7022;

    // 0x1413835ef: add rax, rdx
    rax = t97;

    // 0x1413835fa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4966;

    // 0x141383601: mov r9, qword ptr [rbp - 0x120]
    r9 = v5387;

    // 0x141383608: sub r9, rdx
    r9 = t98;

    // 0x14138360b: mov r14, qword ptr [rbp - 0x18]
    r14 = v5895;

    // 0x14138360f: mov r10, qword ptr [rbp - 0x38]
    r10 = v5858;

    // 0x141383613: or r14, r10
    r14 = v7065;

    // 0x141383616: imul r9, r14
    r9 = v7057;

    // 0x141383624: imul rax, rdx
    rax = t99;

    // 0x141383628: sub rax, r9
    rax = t100;

    // 0x14138362b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6043;

    // 0x14138362f: imul rax, r15
    rax = v7086;

    // 0x141383633: add rax, r9
    rax = t101;

    // 0x141383636: add rdx, rax
    rdx = t102;

    // 0x141383639: neg rax
    rax = t103;

    // 0x14138363c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4458;

    // 0x141383647: add rax, rdx
    rax = v7108;

    // 0x141383652: mov r9, qword ptr [rbp - 0x160]
    r9 = v4723;

    // 0x141383659: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4979;

    // 0x141383664: mov rax, qword ptr [rbp - 0x158]
    rax = v4702;

    // 0x14138366e: add rdx, r9
    rdx = v7153;

    // 0x141383671: add rdx, qword ptr [rbp - 0x168]
    rdx = v4744;

    // 0x141383688: mov rax, qword ptr [rbp - 0x148]
    rax = v4992;

    // 0x14138368f: sub rax, rsi
    rax = t104;

    // 0x141383692: imul rax, r8
    rax = t105;

    // 0x141383696: add rax, rsi
    rax = t106;

    // 0x1413836ae: mov r8, rcx
    r8 = v6992;

    // 0x1413836b1: mov r11, qword ptr [rbp - 0x48]
    r11 = v4875;

    // 0x1413836b5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5501;

    // 0x1413836d0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5712;

    // 0x1413836d4: mov r9, qword ptr [rbp - 0x28]
    r9 = v5671;

    // 0x1413836d8: or rbx, r9
    rbx = t107;

    // 0x1413836db: imul rax, rbx
    rax = t108;

    // 0x1413836e2: sub rdi, rax
    rdi = t109;

    // 0x1413836ef: add rdx, rdi
    rdx = t110;

    // 0x1413836f2: imul rdx, r14
    rdx = v7303;

    // 0x1413836f6: add rsi, rax
    rsi = t111;

    // 0x1413836f9: add rsi, rdx
    rsi = t112;

    // 0x1413836fc: mov rdi, rsi
    rdi = v7323;

    // 0x141383709: sub rsi, rdi
    rsi = t113;

    // 0x14138370c: add rax, rcx
    rax = t114;

    // 0x14138370f: add rax, rdx
    rax = t115;

    // 0x14138371c: add rcx, rax
    rcx = t116;

    // 0x14138371f: imul rsi, r15
    rsi = v7335;

    // 0x141383723: add rcx, rsi
    rcx = t117;

    // 0x141383738: add rax, qword ptr [rbp - 0x68]
    rax = t118;

    // 0x14138373c: imul rax, r9
    rax = t119;

    // 0x14138374d: mov r9, qword ptr [rbp - 0x188]
    r9 = v3138;

    // 0x141383754: mov rdx, r11
    rdx = v7246;

    // 0x14138375d: mov rsi, rdx
    rsi = v7419;

    // 0x141383760: sub rcx, rax
    rcx = t120;

    // 0x14138376d: add rdx, rcx
    rdx = t121;

    // 0x141383770: imul rdx, r14
    rdx = v7447;

    // 0x141383774: add rax, rsi
    rax = t122;

    // 0x141383777: add rax, rdx
    rax = t123;

    // 0x141383784: add rax, rcx
    rax = t124;

    // 0x141383787: add rax, 0x40795
    rax = t125;

    // 0x1413837aa: add rsi, rax
    rsi = v7518;

    // 0x1413837bf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5601;

    // 0x1413837df: add rcx, rdx
    rcx = v7559;

    // 0x1413837e2: imul rcx, rbx
    rcx = t126;

    // 0x1413837e6: sub rdx, rcx
    rdx = t127;

    // 0x1413837f3: add rsi, rdx
    rsi = t128;

    // 0x1413837f6: imul rsi, r14
    rsi = v7583;

    // 0x1413837fa: sub rdx, rsi
    rdx = t129;

    // 0x141383807: add rdi, rdx
    rdi = t130;

    // 0x14138380a: imul rdi, r15
    rdi = v7605;

    // 0x14138380e: sub rdx, rdi
    rdx = t131;

    // 0x14138381b: add r8, rdx
    r8 = t132;

    // 0x141383822: add rax, r9
    rax = v7415;

    // 0x141383825: add rax, rcx
    rax = t133;

    // 0x141383828: add rax, rsi
    rax = t134;

    // 0x14138382b: add rax, rdi
    rax = t135;

    // 0x14138382e: add rax, r8
    rax = v7663;

    // 0x14138383b: add rcx, rax
    rcx = t136;

    // 0x14138383e: add rcx, qword ptr [rbp - 0x20]
    rcx = t137;

    // 0x141383849: pop rbp
    rbp = v2057;

    // 0x141b995fb: mov rbp, rsp
    rbp = v7710;

    // 0x141b99605: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v6872;

    // 0x141b99611: mov rdi, qword ptr [r12 + 0x198]
    rdi = v7373;

    // 0x141b99628: setb dl
    rdx = t138;

    // 0x141b9963e: seta dl
    rdx = t139;

    // 0x141b9965d: xor rcx, rdi
    rcx = t140;

    // 0x141b99660: add rcx, rsi
    rcx = t141;

    // 0x141b9966d: add rax, rcx
    rax = t142;

    // 0x141b99670: imul rax, rdx
    rax = t143;

    // 0x141b99681: mov rsi, rdi
    rsi = v7745;

    // 0x141b99687: seta r13b
    r13 = t144;

    // 0x141b9968b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141b996a4: xor rcx, rsi
    rcx = t145;

    // 0x141b996ae: add rcx, rdi
    rcx = t146;

    // 0x141b996b1: sub rcx, rax
    rcx = t147;

    // 0x141b996be: add rdx, rcx
    rdx = t148;

    // 0x141b996cb: xor rcx, rsi
    rcx = t149;

    // 0x141b996d8: add rsi, rcx
    rsi = t150;

    // 0x141b996db: add rax, r8
    rax = t151;

    // 0x141b996de: xor rsi, qword ptr [r12 + 0x150]
    rsi = t152;

    // 0x141b996ed: imul rdx, r13
    rdx = t153;

    // 0x141b996f1: mov rcx, qword ptr [r12]
    rcx = v6707;

    // 0x141b996f9: mov rcx, qword ptr [r12 + 8]
    rcx = v6720;

    // 0x141b99702: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6652;

    // 0x141b9970e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6843;

    // 0x141b9971d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141b9972c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6907;

    // 0x141b99738: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6936;

    // 0x141b99747: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7130;

    // 0x141b99753: mov rcx, qword ptr [r12 + 0x168]
    rcx = v7172;

    // 0x141b99762: mov rcx, qword ptr [r12 + 0x160]
    rcx = v7159;

    // 0x141b99771: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7216;

    // 0x141b997a7: mov rsi, rax
    rsi = v8139;

    // 0x141b997aa: mov r15, rax
    r15 = v8139;

    // 0x141b997b8: mov r11, r8
    r11 = v8143;

    // 0x141b997d9: or rdx, r9
    rdx = v8236;

    // 0x141b997df: mov r9, r15
    r9 = v8169;

    // 0x141b997e6: mov r15, r8
    r15 = v8143;

    // 0x141b9981e: or rdx, rax
    rdx = v8326;

    // 0x141b99821: mov rax, qword ptr [rbp - 0x78]
    rax = v7764;

    // 0x141b99829: or rax, r13
    rax = t154;

    // 0x141b99833: mov rsi, r9
    rsi = v8369;

    // 0x141b99836: sub rsi, rdx
    rsi = v8371;

    // 0x141b99839: imul rsi, rax
    rsi = t155;

    // 0x141b99852: mov r10, qword ptr [rbp - 0x28]
    r10 = v7868;

    // 0x141b99856: xor rdx, r10
    rdx = t156;

    // 0x141b99859: add rdx, qword ptr [rbp - 8]
    rdx = t157;

    // 0x141b99867: add rsi, rdx
    rsi = t158;

    // 0x141b99874: xor rdx, r10
    rdx = t159;

    // 0x141b99877: add rdx, rdi
    rdx = t160;

    // 0x141b9987a: imul rsi, qword ptr [rbp - 0x18]
    rsi = t161;

    // 0x141b9987f: sub rdx, rsi
    rdx = t162;

    // 0x141b9988c: add rdi, rdx
    rdi = t163;

    // 0x141b9988f: add rsi, r9
    rsi = t164;

    // 0x141b99892: imul rdi, r13
    rdi = t165;

    // 0x141b998a0: mov rdx, rsi
    rdx = v8478;

    // 0x141b998c0: or r8, r11
    r8 = v8555;

    // 0x141b998c3: mov r11, rsi
    r11 = v8478;

    // 0x141b998e1: mov ecx, r10d
    rcx = t166;

    // 0x141b998e4: xor cl, 0x66
    rcx = t167;

    // 0x141b998e7: add cl, 0xa8
    rcx = t168;

    // 0x141b998ea: imul edx, dword ptr [rbp - 0x10], 0xa4a28a9
    rdx = t169;

    // 0x141b998f1: mov esi, edx
    rsi = t169;

    // 0x141b998f3: shl esi, cl
    rsi = t170;

    // 0x141b99905: xor esi, edx
    rsi = t171;

    // 0x141b9990b: mov ecx, r10d
    rcx = t172;

    // 0x141b9990e: xor cl, 0x98
    rcx = t173;

    // 0x141b99911: add cl, 0x76
    rcx = t174;

    // 0x141b99914: mov edi, esi
    rdi = t171;

    // 0x141b99916: shr edi, cl
    rdi = t175;

    // 0x141b9991c: or r8, rdx
    r8 = v8707;

    // 0x141b9991f: xor edi, esi
    rdi = t176;

    // 0x141b99921: mov ecx, r10d
    rcx = t177;

    // 0x141b99924: xor cl, 0x5c
    rcx = t178;

    // 0x141b99927: add cl, 0xa6
    rcx = t179;

    // 0x141b9992a: mov edx, edi
    rdx = t176;

    // 0x141b9992c: shl edx, cl
    rdx = t180;

    // 0x141b9992e: sub r9, r8
    r9 = v8369;

    // 0x141b99931: imul r9, rax
    r9 = t181;

    // 0x141b99935: xor edx, edi
    rdx = t182;

    // 0x141b99937: mov eax, r10d
    rax = t183;

    // 0x141b9993a: xor eax, 0x4d1a712
    rax = t184;

    // 0x141b9993f: add eax, 0x701094ee
    rax = t185;

    // 0x141b99944: imul edx, eax
    rdx = t186;

    // 0x141b99947: mov r15d, edx
    r15 = t186;

    // 0x141b9994d: lea r14d, [rdx + r12]
    r14 = t186;

    // 0x141b99951: mov rsi, rdx
    rsi = v8798;

    // 0x141b99954: mov ecx, r14d
    rcx = t186;

    // 0x141b99957: sub r14d, r15d
    r14 = t186;

    // 0x141b9995a: sub r14d, r15d
    r14 = t186;

    // 0x141b99968: and ecx, ebx
    rcx = t187;

    // 0x141b9996a: and r14d, ebx
    r14 = t188;

    // 0x141b99973: mov r13d, esi
    r13 = t186;

    // 0x141b99976: mov rax, rsi
    rax = v8813;

    // 0x141b99980: shr r13d, 0xb
    r13 = t189;

    // 0x141b99984: lea edi, [rdx + r13]
    rdi = t189;

    // 0x141b99997: seta sil
    rsi = t190;

    // 0x141b999a6: add edi, esi
    rdi = t191;

    // 0x141b999a8: mov ecx, edi
    rcx = t191;

    // 0x141b999aa: and ecx, ebx
    rcx = t192;

    // 0x141b999ac: sub edi, r10d
    rdi = t191;

    // 0x141b999af: sub edi, r11d
    rdi = t191;

    // 0x141b999b2: and ebx, edi
    rbx = t193;

    // 0x141b999b4: shl edi, 0xb
    rdi = t194;

    // 0x141b999b7: or edi, r14d
    rdi = t195;

    // 0x141b999be: mov r14d, eax
    r14 = t186;

    // 0x141b999c1: shr r14d, 0x16
    r14 = t196;

    // 0x141b999ce: seta al
    rax = t197;

    // 0x141b999d1: add r13d, esi
    r13 = t198;

    // 0x141b999dd: sete dl
    rdx = t199;

    // 0x141b999e0: and edx, esi
    rdx = t200;

    // 0x141b999e2: or edx, eax
    rdx = t201;

    // 0x141b99a06: add r14d, r12d
    r14 = t196;

    // 0x141b99a09: add r14d, edx
    r14 = t202;

    // 0x141b99a0c: sub r14d, ecx
    r14 = t202;

    // 0x141b99a0f: shl r14d, 0x16
    r14 = t203;

    // 0x141b99a13: and edi, 0x3fffff
    rdi = t204;

    // 0x141b99a19: or edi, r14d
    rdi = t205;

    // 0x141b99a2a: mov r12, qword ptr [rbp - 0x28]
    r12 = v7868;

    // 0x141b99a2e: xor rax, r12
    rax = t206;

    // 0x141b99a38: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7732;

    // 0x141b99a3f: add rcx, rax
    rcx = t207;

    // 0x141b99a4c: add rax, rcx
    rax = t208;

    // 0x141b99a5c: mov r15, qword ptr [rbp - 0x48]
    r15 = v8061;

    // 0x141b99a6e: mov rdi, rcx
    rdi = v9264;

    // 0x141b99a71: mov r10, rcx
    r10 = v9264;

    // 0x141b99a74: xor rdi, rsi
    rdi = v9268;

    // 0x141b99a7b: mov rcx, rdi
    rcx = v9281;

    // 0x141b99a82: mov r14, rdi
    r14 = v9281;

    // 0x141b99a99: mov r9, r10
    r9 = v9272;

    // 0x141b99a9c: xor r9, rdi
    r9 = v9317;

    // 0x141b99aa3: mov rcx, r9
    rcx = v9328;

    // 0x141b99aaa: mov rbx, r9
    rbx = v9328;

    // 0x141b99afb: mov rdi, r10
    rdi = v9272;

    // 0x141b99afe: mov r11, r10
    r11 = v9272;

    // 0x141b99b05: xor rdi, rsi
    rdi = v9437;

    // 0x141b99b0c: mov rcx, rdi
    rcx = v9461;

    // 0x141b99b13: mov r9, rdi
    r9 = v9461;

    // 0x141b99b57: mov rdi, r11
    rdi = v9441;

    // 0x141b99b5a: xor rdi, rsi
    rdi = v9556;

    // 0x141b99b61: mov rcx, rdi
    rcx = v9567;

    // 0x141b99b68: mov r9, rdi
    r9 = v9567;

    // 0x141b99bb2: add rax, rdx
    rax = v9374;

    // 0x141b99bbf: mov rbx, r12
    rbx = v9214;

    // 0x141b99bc2: xor rcx, r12
    rcx = t209;

    // 0x141b99bc5: add rcx, qword ptr [rbp - 8]
    rcx = t210;

    // 0x141b99bc9: imul rax, qword ptr [rbp - 0x18]
    rax = t211;

    // 0x141b99bce: add r8, rax
    r8 = t212;

    // 0x141b99bd5: sub rcx, rax
    rcx = t213;

    // 0x141b99be2: add r10, rcx
    r10 = t214;

    // 0x141b99bef: xor rax, r12
    rax = t215;

    // 0x141b99bfc: xor rcx, r12
    rcx = t216;

    // 0x141b99bff: sub rcx, rax
    rcx = t217;

    // 0x141b99c0c: add rdx, rcx
    rdx = t218;

    // 0x141b99c0f: add rax, qword ptr [rbp - 0x88]
    rax = t219;

    // 0x141b99c20: add rcx, rax
    rcx = t220;

    // 0x141b99c23: mov r8, rcx
    r8 = v9793;

    // 0x141b99c30: mov r9, r15
    r9 = v9262;

    // 0x141b99c33: xor r9, rdi
    r9 = v9803;

    // 0x141b99c3a: mov rcx, r9
    rcx = v9814;

    // 0x141b99c41: mov rax, r9
    rax = v9814;

    // 0x141b99c4b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7878;

    // 0x141b99c4f: imul rdx, r13
    rdx = t221;

    // 0x141b99c53: add r8, rdx
    r8 = t222;

    // 0x141b99c6e: mov rdi, r15
    rdi = v9262;

    // 0x141b99c71: mov r8, r15
    r8 = v9262;

    // 0x141b99c74: xor rdi, rdx
    rdi = v9879;

    // 0x141b99c7b: mov rcx, rdi
    rcx = v9892;

    // 0x141b99c82: mov rsi, rdi
    rsi = v9892;

    // 0x141b99c96: xor r15, r9
    r15 = v9921;

    // 0x141b99c9d: mov rcx, r15
    rcx = v9930;

    // 0x141b99ca4: mov r12, r15
    r12 = v9930;

    // 0x141b99cd6: mov rdi, r8
    rdi = v9883;

    // 0x141b99cd9: xor rdi, rdx
    rdi = v9997;

    // 0x141b99ce0: mov rcx, rdi
    rcx = v10008;

    // 0x141b99ce7: mov r15, rdi
    r15 = v10008;

    // 0x141b99d08: imul r10, r13
    r10 = t223;

    // 0x141b99d3d: xor r8, r9
    r8 = v10123;

    // 0x141b99d44: mov rcx, r8
    rcx = v10132;

    // 0x141b99d4b: mov r12, r8
    r12 = v10132;

    // 0x141b99d76: mov rsi, rax
    rsi = v10193;

    // 0x141b99d8a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9272;

    // 0x141b99d8e: xor rdi, rax
    rdi = v10213;

    // 0x141b99d95: mov rcx, rdi
    rcx = v10224;

    // 0x141b99d9c: mov r9, rdi
    r9 = v10224;

    // 0x141b99da3: shr r9, cl
    r9 = v10239;

    // 0x141b99db4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7794;

    // 0x141b99db8: mov eax, ecx
    rax = t224;

    // 0x141b99dba: and al, bl
    rax = t225;

    // 0x141b99dc6: sub rdi, rdx
    rdi = v10287;

    // 0x141b99dc9: movzx eax, al
    rax = t226;

    // 0x141b99dd0: imul rdi, rax
    rdi = t227;

    // 0x141b99dd4: add rdi, rdx
    rdi = v10312;

    // 0x141b99dd7: sub r9, rdi
    r9 = t228;

    // 0x141b99de4: add r8, r9
    r8 = t229;

    // 0x141b99dfc: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8139;

    // 0x141b99e03: mov r15, r11
    r15 = v10366;

    // 0x141b99e06: xor r15, r9
    r15 = v10364;

    // 0x141b99e0d: mov rcx, r15
    rcx = v10377;

    // 0x141b99e14: mov rdx, r15
    rdx = v10377;

    // 0x141b99e28: sub rsi, rdi
    rsi = t230;

    // 0x141b99e2b: sub rsi, r8
    rsi = v10408;

    // 0x141b99e3f: mov r12, r11
    r12 = v10366;

    // 0x141b99e42: xor r12, r15
    r12 = v10435;

    // 0x141b99e49: mov rcx, r12
    rcx = v10446;

    // 0x141b99e50: mov r9, r12
    r9 = v10446;

    // 0x141b99e6e: mov rax, r11
    rax = v10366;

    // 0x141b99e71: xor rax, r15
    rax = v10493;

    // 0x141b99e78: mov rcx, rax
    rcx = v10504;

    // 0x141b99e7f: mov r12, rax
    r12 = v10504;

    // 0x141b99ead: mov r10, r13
    r10 = v9843;

    // 0x141b99eb0: mov r9d, r10d
    r9 = t231;

    // 0x141b99eb3: and r9b, bl
    r9 = t232;

    // 0x141b99eb6: mov r14, rbx
    r14 = v9689;

    // 0x141b99eb9: movzx r9d, r9b
    r9 = t233;

    // 0x141b99ec1: imul rsi, r9
    rsi = t234;

    // 0x141b99ed5: mov r15, r11
    r15 = v10366;

    // 0x141b99ed8: xor r15, r9
    r15 = v10611;

    // 0x141b99edf: mov rcx, r15
    rcx = v10622;

    // 0x141b99ee6: mov r12, r15
    r12 = v10622;

    // 0x141b99ef0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9710;

    // 0x141b99ef4: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10064;

    // 0x141b99efb: mov r13, qword ptr [rbp - 0x98]
    r13 = v9849;

    // 0x141b99f2d: mov r10, rcx
    r10 = v10709;

    // 0x141b99f3a: mov r9, r11
    r9 = v10366;

    // 0x141b99f3d: xor r9, rax
    r9 = v10718;

    // 0x141b99f44: mov rcx, r9
    rcx = v10729;

    // 0x141b99f4b: mov r15, r9
    r15 = v10729;

    // 0x141b99f5f: mov rax, r15
    rax = v10769;

    // 0x141b99f62: sub rax, rdi
    rax = t235;

    // 0x141b99f65: sub rax, r8
    rax = v10778;

    // 0x141b99f68: sub rax, rsi
    rax = t236;

    // 0x141b99f75: add rcx, rax
    rcx = t237;

    // 0x141b99f78: add rdi, qword ptr [rbp - 0x80]
    rdi = t238;

    // 0x141b99f7c: add rdi, r8
    rdi = v10812;

    // 0x141b99f7f: add rdi, rsi
    rdi = t239;

    // 0x141b99f8a: add rdi, rcx
    rdi = v10828;

    // 0x141b99f97: imul rax, qword ptr [rbp - 0xb8]
    rax = t240;

    // 0x141b99f9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8009;

    // 0x141b99fa3: sub rax, rcx
    rax = t241;

    // 0x141b99fa6: imul rax, qword ptr [rbp - 0x40]
    rax = t242;

    // 0x141b99fab: add rax, rcx
    rax = t243;

    // 0x141b99fae: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7974;

    // 0x141b99fb5: sub rcx, rax
    rcx = t244;

    // 0x141b99fb8: mov r8, qword ptr [rbp - 0x38]
    r8 = v10342;

    // 0x141b99fc0: mov rsi, rcx
    rsi = v10899;

    // 0x141b99fc3: mov ecx, r14d
    rcx = t245;

    // 0x141b99fc6: xor cl, 0x1a
    rcx = t246;

    // 0x141b99fc9: add cl, 0xe3
    rcx = t247;

    // 0x141b99fcc: mov rdx, r11
    rdx = v10366;

    // 0x141b99fd2: sub rdx, rax
    rdx = t248;

    // 0x141b99fd5: sub rdx, rsi
    rdx = v10932;

    // 0x141b99fd8: add rsi, rax
    rsi = v10879;

    // 0x141b99fdb: mov r14, r10
    r14 = v10716;

    // 0x141b99fde: or r14, qword ptr [rbp - 8]
    r14 = v10585;

    // 0x141b99fe2: imul rdx, r14
    rdx = t249;

    // 0x141b99fe6: add rsi, rdx
    rsi = t250;

    // 0x141b99ff3: add rax, rdi
    rax = t251;

    // 0x141b99ff6: add rax, 0x1a2b6
    rax = t252;

    // 0x141b9a000: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6705;

    // 0x141b9a00f: mov rax, qword ptr [rbp - 0x60]
    rax = v8478;

    // 0x141b9a013: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8022;

    // 0x141b9a01a: sub rax, rdx
    rax = t253;

    // 0x141b9a021: mov r10, r8
    r10 = v10897;

    // 0x141b9a032: imul rcx, qword ptr [rbp - 0x68]
    rcx = t254;

    // 0x141b9a037: sub rcx, rdx
    rcx = t255;

    // 0x141b9a03a: add rdx, rax
    rdx = v11032;

    // 0x141b9a03d: sub rcx, rax
    rcx = v11056;

    // 0x141b9a040: imul rcx, r14
    rcx = t256;

    // 0x141b9a044: add rcx, rdx
    rcx = t257;

    // 0x141b9a04b: mov rdx, r11
    rdx = v10366;

    // 0x141b9a04e: mov rcx, r11
    rcx = v10366;

    // 0x141b9a051: mov rdi, qword ptr [rbp - 0x100]
    rdi = v8035;

    // 0x141b9a058: or rcx, rdi
    rcx = v11107;

    // 0x141b9a05b: lea rax, [r11 + rdi]
    rax = v11107;

    // 0x141b9a05f: mov r9, rax
    r9 = v11116;

    // 0x141b9a065: mov r11, qword ptr [rbp - 0x108]
    r11 = v8048;

    // 0x141b9a07e: add r8, r11
    r8 = v11128;

    // 0x141b9a08b: mov rsi, rdx
    rsi = v11103;

    // 0x141b9a091: and r9, r12
    r9 = t258;

    // 0x141b9a094: shr rdi, 0x29
    rdi = t259;

    // 0x141b9a09e: or ecx, edi
    rcx = t260;

    // 0x141b9a0a3: adc edx, edi
    rdx = t261;

    // 0x141b9a0ab: sbb edx, ecx
    rdx = t262;

    // 0x141b9a0bb: sub rax, r11
    rax = t263;

    // 0x141b9a0be: shl rdx, 0x29
    rdx = t264;

    // 0x141b9a0c2: add rax, rdx
    rax = t265;

    // 0x141b9a0c5: add rax, rcx
    rax = v11252;

    // 0x141b9a0c8: imul rax, r14
    rax = t266;

    // 0x141b9a0cc: add rax, r8
    rax = t267;

    // 0x141b9a0e0: mov r11, qword ptr [rbp - 0x40]
    r11 = v10299;

    // 0x141b9a0e4: imul rax, r11
    rax = t268;

    // 0x141b9a0e8: mov r8, qword ptr [rbp - 0x48]
    r8 = v8061;

    // 0x141b9a0ec: add rax, r8
    rax = v11295;

    // 0x141b9a0f9: mov r10, qword ptr [rbp - 0x58]
    r10 = v9272;

    // 0x141b9a0fd: mov r12, r10
    r12 = v11311;

    // 0x141b9a100: xor r12, rdx
    r12 = v11309;

    // 0x141b9a107: mov rcx, r12
    rcx = v11322;

    // 0x141b9a10e: mov r9, r12
    r9 = v11322;

    // 0x141b9a130: xor r10, rsi
    r10 = v11357;

    // 0x141b9a137: mov rcx, r10
    rcx = v11366;

    // 0x141b9a13e: mov rdi, r10
    rdi = v11366;

    // 0x141b9a170: imul rdx, r11
    rdx = t269;

    // 0x141b9a174: mov r9, r11
    r9 = v11293;

    // 0x141b9a177: add r8, rdx
    r8 = v11435;

    // 0x141b9a184: add rsi, r8
    rsi = t270;

    // 0x141b9a187: add rsi, rcx
    rsi = t271;

    // 0x141b9a18a: mov r11, qword ptr [rbp - 0x38]
    r11 = v10342;

    // 0x141b9a192: add rax, rsi
    rax = v11301;

    // 0x141b9a195: sub rdx, rsi
    rdx = v11435;

    // 0x141b9a198: imul rdx, r14
    rdx = t272;

    // 0x141b9a19c: add rdx, rax
    rdx = t273;

    // 0x141b9a1b0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7868;

    // 0x141b9a1b4: xor rax, rsi
    rax = t274;

    // 0x141b9a1b7: add rax, qword ptr [rbp - 0x70]
    rax = t275;

    // 0x141b9a1bb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8074;

    // 0x141b9a1c2: sub rdx, rax
    rdx = t276;

    // 0x141b9a1cf: add rcx, rdx
    rcx = t277;

    // 0x141b9a1d2: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9413;

    // 0x141b9a1d9: or rdx, qword ptr [rbp - 0x78]
    rdx = t278;

    // 0x141b9a1dd: or rdx, qword ptr [rbp - 0xd0]
    rdx = t279;

    // 0x141b9a1e4: or rdx, qword ptr [rbp - 0xc0]
    rdx = t280;

    // 0x141b9a1eb: or rdx, r14
    rdx = t281;

    // 0x141b9a1ee: imul rdx, rcx
    rdx = t282;

    // 0x141b9a1fc: add rcx, rax
    rcx = t283;

    // 0x141b9a1ff: add rdx, rcx
    rdx = t284;

    // 0x141b9a209: mov rax, qword ptr [rbp - 0x68]
    rax = v8087;

    // 0x141b9a20d: imul rbx, rax
    rbx = t285;

    // 0x141b9a211: imul rbx, r14
    rbx = t286;

    // 0x141b9a215: add rbx, rax
    rbx = t287;

    // 0x141b9a218: mov rax, qword ptr [rbp - 0x50]
    rax = v7878;

    // 0x141b9a21c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7794;

    // 0x141b9a220: or al, dil
    rax = t288;

    // 0x141b9a223: movzx eax, al
    rax = t289;

    // 0x141b9a226: and eax, esi
    rax = t290;

    // 0x141b9a22d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9655;

    // 0x141b9a239: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10193;

    // 0x141b9a240: or eax, r8d
    rax = t290;

    // 0x141b9a243: or edi, eax
    rdi = t290;

    // 0x141b9a245: mov r10, qword ptr [rbp - 0x20]
    r10 = v10716;

    // 0x141b9a249: or edi, r10d
    rdi = t290;

    // 0x141b9a256: imul rsi, rdi
    rsi = t291;

    // 0x141b9a25a: mov rax, rdi
    rax = v11698;

    // 0x141b9a267: mul rdx
    rax = t292;
    rdx = t293;

    // 0x141b9a26a: add rdx, rsi
    rdx = t294;

    // 0x141b9a277: add rax, rsi
    rax = t295;

    // 0x141b9a284: adc rsi, rdx
    rsi = t296;

    // 0x141b9a28e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8113;

    // 0x141b9a299: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8100;

    // 0x141b9a2a7: add rdx, rdi
    rdx = v11767;

    // 0x141b9a2aa: add rdx, rsi
    rdx = v11761;

    // 0x141b9a2bb: mov rax, qword ptr [rbp - 0x128]
    rax = v8126;

    // 0x141b9a2c2: sub rcx, rax
    rcx = t297;

    // 0x141b9a2c9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8478;

    // 0x141b9a2cd: sub rdx, rax
    rdx = t298;

    // 0x141b9a2d0: add rax, rcx
    rax = v11814;

    // 0x141b9a2d3: sub rdx, rcx
    rdx = v11830;

    // 0x141b9a2d6: imul rdx, r14
    rdx = t299;

    // 0x141b9a2da: add rdx, rax
    rdx = t300;

    // 0x141b9a2f5: mov rsi, r8
    rsi = v11680;

    // 0x141b9a306: sub rcx, rax
    rcx = v11893;

    // 0x141b9a309: imul rcx, r9
    rcx = t301;

    // 0x141b9a30d: sub r15, rax
    r15 = v10769;

    // 0x141b9a310: sub r15, rcx
    r15 = t302;

    // 0x141b9a31d: add rdx, r15
    rdx = t303;

    // 0x141b9a320: add rax, qword ptr [rbp - 0x80]
    rax = v7996;

    // 0x141b9a324: add rax, rcx
    rax = t304;

    // 0x141b9a331: add rcx, rax
    rcx = t305;

    // 0x141b9a338: add rcx, rdx
    rcx = v11951;

    // 0x141b9a368: add rdx, rcx
    rdx = v11994;

    // 0x141b9a36b: imul rdx, r9
    rdx = t306;

    // 0x141b9a36f: sub rcx, rdx
    rcx = t307;

    // 0x141b9a372: mov r9, rdx
    r9 = v12004;

    // 0x141b9a37f: add rdx, rcx
    rdx = t308;

    // 0x141b9a386: sub rcx, rdx
    rcx = v12008;

    // 0x141b9a393: add rsi, rcx
    rsi = t309;

    // 0x141b9a396: imul rsi, qword ptr [rbp - 8]
    rsi = t310;

    // 0x141b9a39b: sub rcx, rsi
    rcx = t311;

    // 0x141b9a3a8: add rdi, rcx
    rdi = t312;

    // 0x141b9a3af: add rax, qword ptr [rbp - 0x88]
    rax = v7880;

    // 0x141b9a3b6: add rax, r9
    rax = t313;

    // 0x141b9a3b9: add rax, rdx
    rax = v12084;

    // 0x141b9a3bc: add rax, rsi
    rax = t314;

    // 0x141b9a3bf: add rax, rdi
    rax = v12100;

    // 0x141b9a3cc: add rcx, rax
    rcx = t315;

    // 0x141b9a3cf: add rcx, qword ptr [rbp - 0x10]
    rcx = t316;

    // 0x141b9a3d3: mov r12, r13
    r12 = v11006;

    // 0x141b9a3dd: pop rbp
    rbp = v7705;

    // 0x140478c82: mov rsp, r12
    rsp = v12134;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10969;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11084;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6775;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6808;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6843;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11272;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11493;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11595;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6971;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7034;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11624;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11858;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12168;

    // 0x14014ff7b: mov rax, rcx
    rax = v12162;

    // 0x14014ff88: mov r10, rsi
    r10 = v12296;

    // 0x14014ff8b: imul r10, r8
    r10 = t317;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12304;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t318;

    // 0x14014ff96: mov rcx, r10
    rcx = v12304;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t319;

    // 0x14014ff9d: shr rbx, cl
    rbx = t320;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12218;

    // 0x14014ffa3: xor rbx, r10
    rbx = t321;

    // 0x14014ffa6: imul rbx, r8
    rbx = t322;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t323;

    // 0x14014ffad: shl rax, 0x30
    rax = t324;

    // 0x14014ffb1: or rax, r9
    rax = t325;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t326;

    // 0x14014ffc9: neg rcx
    rcx = t327;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t328;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t329;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t330;

    // 0x14014fff8: imul rdx, rbx
    rdx = t331;

    // 0x140150003: sub r9, rdx
    r9 = t332;

    // 0x140150006: mov rdx, rax
    rdx = v12360;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x14048ca59: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401c7d00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401c7d11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141382851: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141382885: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbafd7cee15a411dc;

    // 0x14138288c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141382893: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1413828bf: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x75a9357aaf590be1;

    // 0x1413828d3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x75a9357aaf590be2;

    // 0x1413828fb: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2923;

    // 0x141382906: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2943;

    // 0x14138291a: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x141382934: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x141382949: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x24ac402f0167632;

    // 0x141382950: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3063;

    // 0x141382989: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3138;

    // 0x1413829ba: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3199;

    // 0x141382a60: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3309;

    // 0x141382a74: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3418;

    // 0x141382ab6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3503;

    // 0x141382abd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3521;

    // 0x141382b31: cmp r10, rax
    *(bytes<0>*)<sym> = t417;

    // 0x141382b42: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t418;
    *(uint8_t*)0x7fff001fedde = t419;
    *(uint8_t*)0x7fff001feddd = t420;
    *(uint8_t*)0x7fff001feddc = t421;
    *(uint8_t*)0x7fff001feddb = t422;
    *(uint8_t*)0x7fff001fedda = t423;
    *(uint8_t*)0x7fff001fedd9 = t424;
    *(uint64_t*)0x7fff001fedd8 = v3540;

    // 0x141382b68: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t425;
    *(uint8_t*)0x7fff001fedd6 = t426;
    *(uint8_t*)0x7fff001fedd5 = t427;
    *(uint8_t*)0x7fff001fedd4 = t428;
    *(uint8_t*)0x7fff001fedd3 = t429;
    *(uint8_t*)0x7fff001fedd2 = t430;
    *(uint8_t*)0x7fff001fedd1 = t431;
    *(uint64_t*)0x7fff001fedd0 = v3625;

    // 0x141382b79: cmp r8, rax
    *(bytes<0>*)<sym> = t432;

    // 0x141382bb9: cmp r8, rax
    *(bytes<0>*)<sym> = t433;

    // 0x141382bc0: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t434;
    *(uint8_t*)0x7fff001fee2e = t434;

    // 0x141382c2c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xdb;
    *(uint8_t*)0x7fff001fecb6 = 0xa6;
    *(uint8_t*)0x7fff001fecb5 = 0xd7;
    *(uint8_t*)0x7fff001fecb4 = 0x42;
    *(uint8_t*)0x7fff001fecb3 = 0x2e;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0xed;
    *(uint64_t*)0x7fff001fecb0 = v3940;

    // 0x141382c48: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3831;

    // 0x141382c74: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3927;

    // 0x141382c88: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xb4;
    *(uint8_t*)0x7fff001fecbe = 0x66;
    *(uint8_t*)0x7fff001fecbd = 0xa4;
    *(uint8_t*)0x7fff001fecbc = 0xb0;
    *(uint8_t*)0x7fff001fecbb = 0x5b;
    *(uint8_t*)0x7fff001fecba = 0x27;
    *(uint8_t*)0x7fff001fecb9 = 0x9f;
    *(uint64_t*)0x7fff001fecb8 = v4048;

    // 0x141382cd3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x6b;
    *(uint8_t*)0x7fff001fecc6 = 0x17;
    *(uint8_t*)0x7fff001fecc5 = 0xd2;
    *(uint8_t*)0x7fff001fecc4 = 0x3d;
    *(uint8_t*)0x7fff001fecc3 = 0xa9;
    *(uint8_t*)0x7fff001fecc2 = 0x97;
    *(uint8_t*)0x7fff001fecc1 = 0xac;
    *(uint64_t*)0x7fff001fecc0 = v4132;

    // 0x141382d55: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3218;

    // 0x141382d7e: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4203;

    // 0x141382dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb4c696812be0824;

    // 0x141382de2: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4458;

    // 0x141382e02: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t435;
    *(uint8_t*)0x7fff001fedb6 = t436;
    *(uint8_t*)0x7fff001fedb5 = t437;
    *(uint8_t*)0x7fff001fedb4 = t438;
    *(uint8_t*)0x7fff001fedb3 = t439;
    *(uint8_t*)0x7fff001fedb2 = t440;
    *(uint8_t*)0x7fff001fedb1 = t441;
    *(uint64_t*)0x7fff001fedb0 = v4488;

    // 0x141382e0e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t442;
    *(uint8_t*)0x7fff001fece6 = t443;
    *(uint8_t*)0x7fff001fece5 = t444;
    *(uint8_t*)0x7fff001fece4 = t445;
    *(uint8_t*)0x7fff001fece3 = t446;
    *(uint8_t*)0x7fff001fece2 = t447;
    *(uint8_t*)0x7fff001fece1 = t448;
    *(uint64_t*)0x7fff001fece0 = v4507;

    // 0x141382e18: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141382e3c: movzx r9d, r15b
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x141382e40: and r9d, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x141382e9f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t452;
    *(uint8_t*)0x7fff001fecde = t453;
    *(uint8_t*)0x7fff001fecdd = t454;
    *(uint8_t*)0x7fff001fecdc = t455;
    *(uint8_t*)0x7fff001fecdb = t456;
    *(uint8_t*)0x7fff001fecda = t457;
    *(uint8_t*)0x7fff001fecd9 = t458;
    *(uint64_t*)0x7fff001fecd8 = v4702;

    // 0x141382eb3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t459;
    *(uint8_t*)0x7fff001fecd6 = t460;
    *(uint8_t*)0x7fff001fecd5 = t461;
    *(uint8_t*)0x7fff001fecd4 = t462;
    *(uint8_t*)0x7fff001fecd3 = t463;
    *(uint8_t*)0x7fff001fecd2 = t464;
    *(uint8_t*)0x7fff001fecd1 = t465;
    *(uint64_t*)0x7fff001fecd0 = v4723;

    // 0x141382ec6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4744;

    // 0x141382eec: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141382f29: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141382f32: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141382f3d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4875;

    // 0x141382f46: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t466;
    *(uint8_t*)0x7fff001fed36 = t467;
    *(uint8_t*)0x7fff001fed35 = t468;
    *(uint8_t*)0x7fff001fed34 = t469;
    *(uint8_t*)0x7fff001fed33 = t470;
    *(uint8_t*)0x7fff001fed32 = t471;
    *(uint8_t*)0x7fff001fed31 = t472;
    *(uint64_t*)0x7fff001fed30 = v4888;

    // 0x141382f52: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v4901;

    // 0x141382f5e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t473;
    *(uint8_t*)0x7fff001fed26 = t474;
    *(uint8_t*)0x7fff001fed25 = t475;
    *(uint8_t*)0x7fff001fed24 = t476;
    *(uint8_t*)0x7fff001fed23 = t477;
    *(uint8_t*)0x7fff001fed22 = t478;
    *(uint8_t*)0x7fff001fed21 = t479;
    *(uint64_t*)0x7fff001fed20 = v4914;

    // 0x141382f6d: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t480;
    *(uint8_t*)0x7fff001fed1e = t481;
    *(uint8_t*)0x7fff001fed1d = t482;
    *(uint8_t*)0x7fff001fed1c = t483;
    *(uint8_t*)0x7fff001fed1b = t484;
    *(uint8_t*)0x7fff001fed1a = t485;
    *(uint8_t*)0x7fff001fed19 = t486;
    *(uint64_t*)0x7fff001fed18 = v4927;

    // 0x141382f7c: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t487;
    *(uint8_t*)0x7fff001fed0e = t488;
    *(uint8_t*)0x7fff001fed0d = t489;
    *(uint8_t*)0x7fff001fed0c = t490;
    *(uint8_t*)0x7fff001fed0b = t491;
    *(uint8_t*)0x7fff001fed0a = t492;
    *(uint8_t*)0x7fff001fed09 = t493;
    *(uint64_t*)0x7fff001fed08 = v4940;

    // 0x141382f8b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t494;
    *(uint8_t*)0x7fff001fed06 = t495;
    *(uint8_t*)0x7fff001fed05 = t496;
    *(uint8_t*)0x7fff001fed04 = t497;
    *(uint8_t*)0x7fff001fed03 = t498;
    *(uint8_t*)0x7fff001fed02 = t499;
    *(uint8_t*)0x7fff001fed01 = t500;
    *(uint64_t*)0x7fff001fed00 = v4953;

    // 0x141382f9a: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t501;
    *(uint8_t*)0x7fff001fecfe = t502;
    *(uint8_t*)0x7fff001fecfd = t503;
    *(uint8_t*)0x7fff001fecfc = t504;
    *(uint8_t*)0x7fff001fecfb = t505;
    *(uint8_t*)0x7fff001fecfa = t506;
    *(uint8_t*)0x7fff001fecf9 = t507;
    *(uint64_t*)0x7fff001fecf8 = v4966;

    // 0x141382fa9: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4979;

    // 0x141382fb8: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t508;
    *(uint8_t*)0x7fff001fecee = t509;
    *(uint8_t*)0x7fff001feced = t510;
    *(uint8_t*)0x7fff001fecec = t511;
    *(uint8_t*)0x7fff001feceb = t512;
    *(uint8_t*)0x7fff001fecea = t513;
    *(uint8_t*)0x7fff001fece9 = t514;
    *(uint64_t*)0x7fff001fece8 = v4992;

    // 0x141382fcd: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001feca7 = 0xfc;
    *(uint8_t*)0x7fff001feca6 = 0x59;
    *(uint8_t*)0x7fff001feca5 = 0x91;
    *(uint8_t*)0x7fff001feca4 = 0xf5;
    *(uint8_t*)0x7fff001feca3 = 0x19;
    *(uint8_t*)0x7fff001feca2 = 0xb4;
    *(uint8_t*)0x7fff001feca1 = 0xc9;
    *(uint64_t*)0x7fff001feca0 = v5007;

    // 0x141382ff2: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141383018: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x141383025: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5142;

    // 0x14138304e: cmp r10, rbx
    *(bytes<0>*)<sym> = 0xd0;

    // 0x14138305e: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v5219;

    // 0x14138306f: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v5247;

    // 0x141383086: cmp r14, r10
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x141383093: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5293;

    // 0x1413830a1: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5313;

    // 0x1413830b2: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5341;

    // 0x1413830c8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x1413830d6: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v5387;

    // 0x1413830e4: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5407;

    // 0x14138311b: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v5475;

    // 0x14138312d: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5501;

    // 0x141383143: cmp qword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = v3418;

    // 0x141383175: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5586;

    // 0x14138317f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5601;

    // 0x14138318e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t515;
    *(uint8_t*)0x7fff001fedce = t516;
    *(uint8_t*)0x7fff001fedcd = t517;
    *(uint8_t*)0x7fff001fedcc = t518;
    *(uint8_t*)0x7fff001fedcb = t519;
    *(uint8_t*)0x7fff001fedca = t520;
    *(uint8_t*)0x7fff001fedc9 = t521;
    *(uint64_t*)0x7fff001fedc8 = v5630;

    // 0x14138319b: movzx esi, al
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x1413831a2: and esi, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1413831a4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t525;
    *(uint8_t*)0x7fff001fee0e = t526;
    *(uint8_t*)0x7fff001fee0d = t527;
    *(uint8_t*)0x7fff001fee0c = t528;
    *(uint8_t*)0x7fff001fee0b = t529;
    *(uint8_t*)0x7fff001fee0a = t530;
    *(uint8_t*)0x7fff001fee09 = t531;
    *(uint64_t*)0x7fff001fee08 = v5671;

    // 0x1413831c6: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5712;

    // 0x14138321e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5818;

    // 0x141383237: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5858;

    // 0x14138324e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5895;

    // 0x1413832ba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6043;

    // 0x141383301: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t532;
    *(uint8_t*)0x7fff001fee16 = t533;
    *(uint8_t*)0x7fff001fee15 = t534;
    *(uint8_t*)0x7fff001fee14 = t535;
    *(uint8_t*)0x7fff001fee13 = t536;
    *(uint8_t*)0x7fff001fee12 = t537;
    *(uint8_t*)0x7fff001fee11 = t538;
    *(uint64_t*)0x7fff001fee10 = v6120;

    // 0x141383340: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6194;

    // 0x1413833ec: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t539;
    *(uint8_t*)0x7fff001fedb6 = t540;
    *(uint8_t*)0x7fff001fedb5 = t541;
    *(uint8_t*)0x7fff001fedb4 = t542;
    *(uint8_t*)0x7fff001fedb3 = t543;
    *(uint8_t*)0x7fff001fedb2 = t544;
    *(uint8_t*)0x7fff001fedb1 = t545;
    *(uint64_t*)0x7fff001fedb0 = v6431;

    // 0x14138341c: cmp qword ptr [rbp - 0x40], r11
    *(bytes<0>*)<sym> = v6194;

    // 0x141383423: cmp rdx, r11
    *(bytes<0>*)<sym> = v6459;

    // 0x14138343b: cmp r14, rdi
    *(bytes<0>*)<sym> = v6477;

    // 0x141383443: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413834d2: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v6707;

    // 0x1413834da: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v6720;

    // 0x1413834df: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v6652;

    // 0x1413834fc: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6775;

    // 0x141383512: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t567;
    *(uint8_t*)0x7fff001fee96 = t568;
    *(uint8_t*)0x7fff001fee95 = t569;
    *(uint8_t*)0x7fff001fee94 = t570;
    *(uint8_t*)0x7fff001fee93 = t571;
    *(uint8_t*)0x7fff001fee92 = t572;
    *(uint8_t*)0x7fff001fee91 = t573;
    *(uint64_t*)0x7fff001fee90 = v6808;

    // 0x14138352c: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t574;
    *(uint8_t*)0x7fff001feece = t575;
    *(uint8_t*)0x7fff001feecd = t576;
    *(uint8_t*)0x7fff001feecc = t577;
    *(uint8_t*)0x7fff001feecb = t578;
    *(uint8_t*)0x7fff001feeca = t579;
    *(uint8_t*)0x7fff001feec9 = t580;
    *(uint64_t*)0x7fff001feec8 = v6843;

    // 0x141383551: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6872;

    // 0x14138357c: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6907;

    // 0x141383595: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t581;
    *(uint8_t*)0x7fff001fef46 = t582;
    *(uint8_t*)0x7fff001fef45 = t583;
    *(uint8_t*)0x7fff001fef44 = t584;
    *(uint8_t*)0x7fff001fef43 = t585;
    *(uint8_t*)0x7fff001fef42 = t586;
    *(uint8_t*)0x7fff001fef41 = t587;
    *(uint64_t*)0x7fff001fef40 = v6936;

    // 0x1413835b5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t588;
    *(uint8_t*)0x7fff001fef66 = t589;
    *(uint8_t*)0x7fff001fef65 = t590;
    *(uint8_t*)0x7fff001fef64 = t591;
    *(uint8_t*)0x7fff001fef63 = t592;
    *(uint8_t*)0x7fff001fef62 = t593;
    *(uint8_t*)0x7fff001fef61 = t594;
    *(uint64_t*)0x7fff001fef60 = v6971;

    // 0x1413835f2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t595;
    *(uint8_t*)0x7fff001fef96 = t596;
    *(uint8_t*)0x7fff001fef95 = t597;
    *(uint8_t*)0x7fff001fef94 = t598;
    *(uint8_t*)0x7fff001fef93 = t599;
    *(uint8_t*)0x7fff001fef92 = t600;
    *(uint8_t*)0x7fff001fef91 = t601;
    *(uint64_t*)0x7fff001fef90 = v7034;

    // 0x14138364a: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t602;
    *(uint8_t*)0x7fff001fef9e = t603;
    *(uint8_t*)0x7fff001fef9d = t604;
    *(uint8_t*)0x7fff001fef9c = t605;
    *(uint8_t*)0x7fff001fef9b = t606;
    *(uint8_t*)0x7fff001fef9a = t607;
    *(uint8_t*)0x7fff001fef99 = t608;
    *(uint64_t*)0x7fff001fef98 = v7130;

    // 0x141383678: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7172;

    // 0x141383680: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7159;

    // 0x141383699: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v7216;

    // 0x141383726: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v7373;

    // 0x14138378d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t623;
    *(uint8_t*)0x7fff001fefe6 = t624;
    *(uint8_t*)0x7fff001fefe5 = t625;
    *(uint8_t*)0x7fff001fefe4 = t626;
    *(uint8_t*)0x7fff001fefe3 = t627;
    *(uint8_t*)0x7fff001fefe2 = t628;
    *(uint8_t*)0x7fff001fefe1 = t629;
    *(uint64_t*)0x7fff001fefe0 = v7485;

    // 0x1413837ad: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7526;

    // 0x141b995fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t630;
    *(uint8_t*)0x7fff001fee36 = t631;
    *(uint8_t*)0x7fff001fee35 = t632;
    *(uint8_t*)0x7fff001fee34 = t633;
    *(uint8_t*)0x7fff001fee33 = t634;
    *(uint8_t*)0x7fff001fee32 = t635;
    *(uint8_t*)0x7fff001fee31 = t636;
    *(uint64_t*)0x7fff001fee30 = v7705;

    // 0x141b9960d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v7732;

    // 0x141b99625: cmp rdi, rax
    *(bytes<0>*)<sym> = t637;

    // 0x141b9962b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7764;

    // 0x141b9963b: cmp rdi, rax
    *(bytes<0>*)<sym> = t638;

    // 0x141b99641: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7794;

    // 0x141b9964f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7809;

    // 0x141b99684: cmp rdi, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x141b99693: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v7880;

    // 0x141b996a7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t640;
    *(uint8_t*)0x7fff001fee0e = t641;
    *(uint8_t*)0x7fff001fee0d = t642;
    *(uint8_t*)0x7fff001fee0c = t643;
    *(uint8_t*)0x7fff001fee0b = t644;
    *(uint8_t*)0x7fff001fee0a = t645;
    *(uint8_t*)0x7fff001fee09 = t646;
    *(uint64_t*)0x7fff001fee08 = v7868;

    // 0x141b996e6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t647;
    *(uint8_t*)0x7fff001fed46 = t648;
    *(uint8_t*)0x7fff001fed45 = t649;
    *(uint8_t*)0x7fff001fed44 = t650;
    *(uint8_t*)0x7fff001fed43 = t651;
    *(uint8_t*)0x7fff001fed42 = t652;
    *(uint8_t*)0x7fff001fed41 = t653;
    *(uint64_t*)0x7fff001fed40 = v7974;

    // 0x141b996f5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t654;
    *(uint8_t*)0x7fff001fedb6 = t655;
    *(uint8_t*)0x7fff001fedb5 = t656;
    *(uint8_t*)0x7fff001fedb4 = t657;
    *(uint8_t*)0x7fff001fedb3 = t658;
    *(uint8_t*)0x7fff001fedb2 = t659;
    *(uint8_t*)0x7fff001fedb1 = t660;
    *(uint64_t*)0x7fff001fedb0 = v7996;

    // 0x141b996fe: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t661;
    *(uint8_t*)0x7fff001fee26 = t662;
    *(uint8_t*)0x7fff001fee25 = t663;
    *(uint8_t*)0x7fff001fee24 = t664;
    *(uint8_t*)0x7fff001fee23 = t665;
    *(uint8_t*)0x7fff001fee22 = t666;
    *(uint8_t*)0x7fff001fee21 = t667;
    *(uint64_t*)0x7fff001fee20 = v8009;

    // 0x141b99707: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t668;
    *(uint8_t*)0x7fff001fed3e = t669;
    *(uint8_t*)0x7fff001fed3d = t670;
    *(uint8_t*)0x7fff001fed3c = t671;
    *(uint8_t*)0x7fff001fed3b = t672;
    *(uint8_t*)0x7fff001fed3a = t673;
    *(uint8_t*)0x7fff001fed39 = t674;
    *(uint64_t*)0x7fff001fed38 = v8022;

    // 0x141b99716: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t675;
    *(uint8_t*)0x7fff001fed36 = t676;
    *(uint8_t*)0x7fff001fed35 = t677;
    *(uint8_t*)0x7fff001fed34 = t678;
    *(uint8_t*)0x7fff001fed33 = t679;
    *(uint8_t*)0x7fff001fed32 = t680;
    *(uint8_t*)0x7fff001fed31 = t681;
    *(uint64_t*)0x7fff001fed30 = v8035;

    // 0x141b99725: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t682;
    *(uint8_t*)0x7fff001fed2e = t683;
    *(uint8_t*)0x7fff001fed2d = t684;
    *(uint8_t*)0x7fff001fed2c = t685;
    *(uint8_t*)0x7fff001fed2b = t686;
    *(uint8_t*)0x7fff001fed2a = t687;
    *(uint8_t*)0x7fff001fed29 = t688;
    *(uint64_t*)0x7fff001fed28 = v8048;

    // 0x141b99734: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8061;

    // 0x141b99740: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t689;
    *(uint8_t*)0x7fff001fed26 = t690;
    *(uint8_t*)0x7fff001fed25 = t691;
    *(uint8_t*)0x7fff001fed24 = t692;
    *(uint8_t*)0x7fff001fed23 = t693;
    *(uint8_t*)0x7fff001fed22 = t694;
    *(uint8_t*)0x7fff001fed21 = t695;
    *(uint64_t*)0x7fff001fed20 = v8074;

    // 0x141b9974f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t696;
    *(uint8_t*)0x7fff001fedce = t697;
    *(uint8_t*)0x7fff001fedcd = t698;
    *(uint8_t*)0x7fff001fedcc = t699;
    *(uint8_t*)0x7fff001fedcb = t700;
    *(uint8_t*)0x7fff001fedca = t701;
    *(uint8_t*)0x7fff001fedc9 = t702;
    *(uint64_t*)0x7fff001fedc8 = v8087;

    // 0x141b9975b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8100;

    // 0x141b9976a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8113;

    // 0x141b99779: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t703;
    *(uint8_t*)0x7fff001fed0e = t704;
    *(uint8_t*)0x7fff001fed0d = t705;
    *(uint8_t*)0x7fff001fed0c = t706;
    *(uint8_t*)0x7fff001fed0b = t707;
    *(uint8_t*)0x7fff001fed0a = t708;
    *(uint8_t*)0x7fff001fed09 = t709;
    *(uint64_t*)0x7fff001fed08 = v8126;

    // 0x141b997ad: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8139;

    // 0x141b997c6: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b997f0: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b997f7: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b99825: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7878;

    // 0x141b9983d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v6705;

    // 0x141b998a3: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8478;

    // 0x141b998ad: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b998cd: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b998d2: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b998e1: mov ecx, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x141b998ea: imul edx, dword ptr [rbp - 0x10], 0xa4a28a9
    *(bytes<0>*)<sym> = t711;

    // 0x141b998f3: shl esi, cl
    *(bytes<0>*)<sym> = t712;

    // 0x141b99905: xor esi, edx
    *(bytes<0>*)<sym> = t713;

    // 0x141b9990b: mov ecx, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x141b99916: shr edi, cl
    *(bytes<0>*)<sym> = t714;

    // 0x141b9991f: xor edi, esi
    *(bytes<0>*)<sym> = t715;

    // 0x141b99921: mov ecx, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x141b9992c: shl edx, cl
    *(bytes<0>*)<sym> = t716;

    // 0x141b99935: xor edx, edi
    *(bytes<0>*)<sym> = t717;

    // 0x141b99937: mov eax, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x141b9993a: xor eax, 0x4d1a712
    *(bytes<0>*)<sym> = t718;

    // 0x141b9993f: add eax, 0x701094ee
    *(bytes<0>*)<sym> = t719;

    // 0x141b99944: imul edx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x141b99968: and ecx, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x141b9996a: and r14d, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x141b99979: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t722;
    *(uint8_t*)0x7fff001fed7e = t723;
    *(uint8_t*)0x7fff001fed7d = t724;
    *(uint8_t*)0x7fff001fed7c = t725;
    *(uint8_t*)0x7fff001fed7b = t726;
    *(uint8_t*)0x7fff001fed7a = t727;
    *(uint8_t*)0x7fff001fed79 = t728;
    *(uint64_t*)0x7fff001fed78 = v8813;

    // 0x141b99980: shr r13d, 0xb
    *(bytes<0>*)<sym> = t729;

    // 0x141b99993: cmp r11w, cx
    *(bytes<0>*)<sym> = t730;

    // 0x141b9999e: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b999a6: add edi, esi
    *(bytes<0>*)<sym> = t731;

    // 0x141b999aa: and ecx, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x141b999b2: and ebx, edi
    *(bytes<0>*)<sym> = t733;

    // 0x141b999b4: shl edi, 0xb
    *(bytes<0>*)<sym> = t734;

    // 0x141b999b7: or edi, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x141b999c1: shr r14d, 0x16
    *(bytes<0>*)<sym> = t736;

    // 0x141b999cb: cmp dx, cx
    *(bytes<0>*)<sym> = t737;

    // 0x141b999d1: add r13d, esi
    *(bytes<0>*)<sym> = t731;

    // 0x141b999d6: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t738;

    // 0x141b999e0: and edx, esi
    *(bytes<0>*)<sym> = t739;

    // 0x141b999e2: or edx, eax
    *(bytes<0>*)<sym> = t740;

    // 0x141b999e6: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b999f4: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b99a09: add r14d, edx
    *(bytes<0>*)<sym> = t741;

    // 0x141b99a0f: shl r14d, 0x16
    *(bytes<0>*)<sym> = t742;

    // 0x141b99a13: and edi, 0x3fffff
    *(bytes<0>*)<sym> = t743;

    // 0x141b99a19: or edi, r14d
    *(bytes<0>*)<sym> = t744;

    // 0x141b99a1c: mov dword ptr [r9 + r8], edi
    *(uint8_t*)0x7fff001feda3 = t745;
    *(uint8_t*)0x7fff001feda2 = t746;
    *(uint8_t*)0x7fff001feda1 = t747;
    *(uint32_t*)0x7fff001feda0 = v9197;

    // 0x141b99ada: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3f2714d716b675ab;

    // 0x141b99ae1: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9413;

    // 0x141b99aee: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141b99b01: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9272;

    // 0x141b99b35: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf73466a84fb2e8d3;

    // 0x141b99b3c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9532;

    // 0x141b99b4a: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x141b99b8e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x834cdeef42adde59;

    // 0x141b99b95: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9640;

    // 0x141b99ba4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9655;

    // 0x141b99bd1: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t748;
    *(uint8_t*)0x7fff001fee16 = t749;
    *(uint8_t*)0x7fff001fee15 = t750;
    *(uint8_t*)0x7fff001fee14 = t751;
    *(uint8_t*)0x7fff001fee13 = t752;
    *(uint8_t*)0x7fff001fee12 = t753;
    *(uint8_t*)0x7fff001fee11 = t754;
    *(uint64_t*)0x7fff001fee10 = v9710;

    // 0x141b99c56: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t755;
    *(uint8_t*)0x7fff001fed9e = t756;
    *(uint8_t*)0x7fff001fed9d = t757;
    *(uint8_t*)0x7fff001fed9c = t758;
    *(uint8_t*)0x7fff001fed9b = t759;
    *(uint8_t*)0x7fff001fed9a = t760;
    *(uint8_t*)0x7fff001fed99 = t761;
    *(uint64_t*)0x7fff001fed98 = v9849;

    // 0x141b99d0c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t762;
    *(uint8_t*)0x7fff001fed96 = t763;
    *(uint8_t*)0x7fff001fed95 = t764;
    *(uint8_t*)0x7fff001fed94 = t765;
    *(uint8_t*)0x7fff001fed93 = t766;
    *(uint8_t*)0x7fff001fed92 = t767;
    *(uint8_t*)0x7fff001fed91 = t768;
    *(uint64_t*)0x7fff001fed90 = v10064;

    // 0x141b99d16: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x6b;
    *(uint8_t*)0x7fff001fed86 = 0xd8;
    *(uint8_t*)0x7fff001fed85 = 0x36;
    *(uint8_t*)0x7fff001fed84 = 0x3f;
    *(uint8_t*)0x7fff001fed83 = 0x78;
    *(uint8_t*)0x7fff001fed82 = 0xfc;
    *(uint8_t*)0x7fff001fed81 = 0x27;
    *(uint64_t*)0x7fff001fed80 = v10079;

    // 0x141b99d69: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4243cccbe12e3ed2;

    // 0x141b99d79: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10193;

    // 0x141b99db8: mov eax, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x141b99dc9: movzx eax, al
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x141b99dcc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t772;
    *(uint8_t*)0x7fff001fedf6 = t773;
    *(uint8_t*)0x7fff001fedf5 = t774;
    *(uint8_t*)0x7fff001fedf4 = t775;
    *(uint8_t*)0x7fff001fedf3 = t776;
    *(uint8_t*)0x7fff001fedf2 = t777;
    *(uint8_t*)0x7fff001fedf1 = t778;
    *(uint64_t*)0x7fff001fedf0 = v10299;

    // 0x141b99dea: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10342;

    // 0x141b99eb0: mov r9d, r10d
    *(bytes<0>*)<sym> = t779;

    // 0x141b99eb9: movzx r9d, r9b
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x141b99ebd: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t782;
    *(uint8_t*)0x7fff001fee2e = t783;
    *(uint8_t*)0x7fff001fee2d = t784;
    *(uint8_t*)0x7fff001fee2c = t785;
    *(uint8_t*)0x7fff001fee2b = t786;
    *(uint8_t*)0x7fff001fee2a = t787;
    *(uint8_t*)0x7fff001fee29 = t788;
    *(uint64_t*)0x7fff001fee28 = v10585;

    // 0x141b99f02: mov qword ptr [rbx + rcx], r13
    *(uint8_t*)0x7fff001ff00f = t789;
    *(uint8_t*)0x7fff001ff00e = t790;
    *(uint8_t*)0x7fff001ff00d = t791;
    *(uint8_t*)0x7fff001ff00c = t792;
    *(uint8_t*)0x7fff001ff00b = t793;
    *(uint8_t*)0x7fff001ff00a = t794;
    *(uint8_t*)0x7fff001ff009 = t795;
    *(uint64_t*)0x7fff001ff008 = v10655;

    // 0x141b99f1d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x34345c19b5c0e898;

    // 0x141b99f82: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10716;

    // 0x141b99fc3: mov ecx, r14d
    *(bytes<0>*)<sym> = t796;

    // 0x141b99ffc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t797;
    *(uint8_t*)0x7fff001fee26 = t798;
    *(uint8_t*)0x7fff001fee25 = t799;
    *(uint8_t*)0x7fff001fee24 = t800;
    *(uint8_t*)0x7fff001fee23 = t801;
    *(uint8_t*)0x7fff001fee22 = t802;
    *(uint8_t*)0x7fff001fee21 = t803;
    *(uint64_t*)0x7fff001fee20 = v10987;

    // 0x141b9a007: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t797;
    *(uint8_t*)0x7fff001fee46 = t798;
    *(uint8_t*)0x7fff001fee45 = t799;
    *(uint8_t*)0x7fff001fee44 = t800;
    *(uint8_t*)0x7fff001fee43 = t801;
    *(uint8_t*)0x7fff001fee42 = t802;
    *(uint8_t*)0x7fff001fee41 = t803;
    *(uint64_t*)0x7fff001fee40 = v10987;

    // 0x141b9a00b: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t804;
    *(uint8_t*)0x7fff001fee4e = t805;
    *(uint8_t*)0x7fff001fee4d = t806;
    *(uint8_t*)0x7fff001fee4c = t807;
    *(uint8_t*)0x7fff001fee4b = t808;
    *(uint8_t*)0x7fff001fee4a = t809;
    *(uint8_t*)0x7fff001fee49 = t810;
    *(uint64_t*)0x7fff001fee48 = v10969;

    // 0x141b9a047: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t811;
    *(uint8_t*)0x7fff001fee76 = t812;
    *(uint8_t*)0x7fff001fee75 = t813;
    *(uint8_t*)0x7fff001fee74 = t814;
    *(uint8_t*)0x7fff001fee73 = t815;
    *(uint8_t*)0x7fff001fee72 = t816;
    *(uint8_t*)0x7fff001fee71 = t817;
    *(uint64_t*)0x7fff001fee70 = v11084;

    // 0x141b9a09e: or ecx, edi
    *(bytes<0>*)<sym> = t818;

    // 0x141b9a0a0: cmp r9, rsi
    *(bytes<0>*)<sym> = v11159;

    // 0x141b9a0a3: adc edx, edi
    *(bytes<0>*)<sym> = t819;

    // 0x141b9a0a8: cmp r9, rax
    *(bytes<0>*)<sym> = v11159;

    // 0x141b9a0ab: sbb edx, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x141b9a0cf: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t821;
    *(uint8_t*)0x7fff001fef2e = t822;
    *(uint8_t*)0x7fff001fef2d = t823;
    *(uint8_t*)0x7fff001fef2c = t824;
    *(uint8_t*)0x7fff001fef2b = t825;
    *(uint8_t*)0x7fff001fef2a = t826;
    *(uint8_t*)0x7fff001fef29 = t827;
    *(uint64_t*)0x7fff001fef28 = v11272;

    // 0x141b9a19f: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t828;
    *(uint8_t*)0x7fff001fef36 = t829;
    *(uint8_t*)0x7fff001fef35 = t830;
    *(uint8_t*)0x7fff001fef34 = t831;
    *(uint8_t*)0x7fff001fef33 = t832;
    *(uint8_t*)0x7fff001fef32 = t833;
    *(uint8_t*)0x7fff001fef31 = t834;
    *(uint64_t*)0x7fff001fef30 = v11493;

    // 0x141b9a202: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t835;
    *(uint8_t*)0x7fff001fef46 = t836;
    *(uint8_t*)0x7fff001fef45 = t837;
    *(uint8_t*)0x7fff001fef44 = t838;
    *(uint8_t*)0x7fff001fef43 = t839;
    *(uint8_t*)0x7fff001fef42 = t840;
    *(uint8_t*)0x7fff001fef41 = t841;
    *(uint64_t*)0x7fff001fef40 = v11595;

    // 0x141b9a223: movzx eax, al
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x141b9a226: and eax, esi
    *(bytes<0>*)<sym> = t844;

    // 0x141b9a287: mov qword ptr [r13 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t845;
    *(uint8_t*)0x7fff001fef9e = t846;
    *(uint8_t*)0x7fff001fef9d = t847;
    *(uint8_t*)0x7fff001fef9c = t848;
    *(uint8_t*)0x7fff001fef9b = t849;
    *(uint8_t*)0x7fff001fef9a = t850;
    *(uint8_t*)0x7fff001fef99 = t851;
    *(uint64_t*)0x7fff001fef98 = v11624;

    // 0x141b9a2ad: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11784;

    // 0x141b9a2b4: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11771;

    // 0x141b9a2dd: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t852;
    *(uint8_t*)0x7fff001fefb6 = t853;
    *(uint8_t*)0x7fff001fefb5 = t854;
    *(uint8_t*)0x7fff001fefb4 = t855;
    *(uint8_t*)0x7fff001fefb3 = t856;
    *(uint8_t*)0x7fff001fefb2 = t857;
    *(uint8_t*)0x7fff001fefb1 = t858;
    *(uint64_t*)0x7fff001fefb0 = v11858;

    // 0x141b9a33b: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t859;
    *(uint8_t*)0x7fff001fefde = t860;
    *(uint8_t*)0x7fff001fefdd = t861;
    *(uint8_t*)0x7fff001fefdc = t862;
    *(uint8_t*)0x7fff001fefdb = t863;
    *(uint8_t*)0x7fff001fefda = t864;
    *(uint8_t*)0x7fff001fefd9 = t865;
    *(uint64_t*)0x7fff001fefd8 = v11963;

    // 0x140478c85: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x8c;
    *(uint64_t*)0x7fff001fee38 = 0x140478c8a;

    // 0x140478c92: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x8c;
    *(uint64_t*)0x7fff001feff8 = 0x140478c96;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t866;
    *(uint8_t*)0x7fff001feff6 = t867;
    *(uint8_t*)0x7fff001feff5 = t868;
    *(uint8_t*)0x7fff001feff4 = t869;
    *(uint8_t*)0x7fff001feff3 = t870;
    *(uint8_t*)0x7fff001feff2 = t871;
    *(uint8_t*)0x7fff001feff1 = t872;
    *(uint64_t*)0x7fff001feff0 = v12174;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t873;
    *(uint8_t*)0x7fff001fefee = t874;
    *(uint8_t*)0x7fff001fefed = t875;
    *(uint8_t*)0x7fff001fefec = t876;
    *(uint8_t*)0x7fff001fefeb = t877;
    *(uint8_t*)0x7fff001fefea = t878;
    *(uint8_t*)0x7fff001fefe9 = t879;
    *(uint64_t*)0x7fff001fefe8 = v12182;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t880;
    *(uint8_t*)0x7fff001fefe6 = t881;
    *(uint8_t*)0x7fff001fefe5 = t882;
    *(uint8_t*)0x7fff001fefe4 = t883;
    *(uint8_t*)0x7fff001fefe3 = t884;
    *(uint8_t*)0x7fff001fefe2 = t885;
    *(uint8_t*)0x7fff001fefe1 = t886;
    *(uint64_t*)0x7fff001fefe0 = v12214;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t887;
    *(uint8_t*)0x7fff001fefde = t888;
    *(uint8_t*)0x7fff001fefdd = t889;
    *(uint8_t*)0x7fff001fefdc = t890;
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint64_t*)0x7fff001fefd8 = v12212;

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
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;
```
