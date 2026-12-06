# Devirtualized pseudocode — chain driver_14048747d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048747d` |
| seed | `0x61eea1aec477ca6` |
| insns_emulated | `4000` |
| expected_insns | `2003` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x576313b8e4c859a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1882 |
| raw mem_writes | 5527 |
| stmts after lifting | 3671 |
| constant-only writes before fold | 2080 |
| constant-only writes after fold  | 2080 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 1369 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

## Final register state (meta.final_regs)

```
   rax = 0x380d309fc144906c
   rcx = 0x499f57b4609b6e02
   rdx = 0x0
   r12 = 0x7fff001ff020
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x576313b8e4c859a6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3094)
    t2 = (v3458 ^ v3456)
    t3 = (v3460 * v3456)
    t4 = (v3471 >> 0x3c)
    t5 = (v3480 >> 0x20)
    t6 = (v3482 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
    t7 = (v3489 ^ v3467)
    t8 = (v3505 ^ v3503)
    t9 = (v3507 * v3503)
   t10 = (v3518 >> 0x3c)
   t11 = (v3527 >> 0x20)
   t12 = (v3529 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t13 = (v3496 * v3456)
   t14 = (v3536 ^ v3514)
   t15 = (v3547 * v3503)
   t16 = (v3554 ^ v3543)
   t17 = (v3567 ^ v3565)
   t18 = (v3580 * v3565)
   t19 = (v3591 >> 0x3c)
   t20 = (v3600 >> 0x20)
   t21 = (v3602 >> (zext<64>(extract<7:0>(v3593)) & 0x3f))
   t22 = (v3616 ^ v3558)
   t23 = (v3609 ^ v3587)
   t24 = (v3636 * v3565)
   t25 = (v3643 ^ v3543)
   t26 = (v3665 ^ v3647)
   t27 = (v3667 | v3618)
   t28 = concat(0x0, ((v3704 == 1) ? 0x1 : 0x0))
   t29 = (v3095 ^ v3708)
   t30 = (v3710 * v3708)
   t31 = (v3721 >> 0x3c)
   t32 = (v3730 >> 0x20)
   t33 = (v3732 >> (zext<64>(extract<7:0>(v3723)) & 0x3f))
   t34 = (v3739 ^ v3717)
   t35 = (v3746 * v3708)
   t36 = (v3753 ^ v3543)
   t37 = (v3764 ^ v3757)
   t38 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3788)
   t40 = (v3448 * v3796)
   t41 = (v3831 + v3839)
   t42 = (v6947 & v6949)
   t43 = (v7277 * v6951)
   t44 = extract<127:64>((0x400 * zext<?>(v6951)))
   t45 = (v7293 >> 0x25)
   t46 = (v7302 * v7295)
   t47 = extract<127:64>((0x600000000400 * zext<?>(v7295)))
   t48 = (v7320 * v6945)
   t49 = extract<127:64>((0x300 * zext<?>(v6945)))
   t50 = (v7322 + v7309)
   t51 = ((v7323 + v7311) + zext<?>(v7329))
   t52 = (v7327 << 0x25)
   t53 = (v7350 + v7289)
   t54 = ((v7343 + v7291) + zext<?>(v7359))
   t55 = zext<?>(v7373)
   t56 = zext<?>(v7376)
   t57 = zext<?>(v7386)
   t58 = zext<?>(v7389)
   t59 = (v7397 >> 0x1f)
   t60 = (v7408 >> 0x1f)
   t61 = zext<?>(v7417)
   t62 = zext<?>(v7420)
   t63 = concat(0x0, (((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v7445)
   t65 = zext<?>(v7454)
   t66 = (v7455 << 0x1f)
   t67 = (v7390 | v7465)
   t68 = (v7357 >> 0x3e)
   t69 = zext<?>(v7497)
   t70 = (v7399 >> 0x3e)
   t71 = concat(extract<63:8>(v7498), (extract<7:0>((v7490 + (v7365 * 0x4))) + extract<7:0>(v7500)))
   t72 = zext<?>(v7515)
   t73 = concat(extract<63:8>(v7365), (((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0))
   t74 = concat(extract<63:8>(v7516), ((v7538 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0) & ((v7538 == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, (((((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0) & ((v7538 == 1) ? 0x1 : 0x0)) | (((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0)))
   t77 = concat(0x0, ((((((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0) & ((v7538 == 1) ? 0x1 : 0x0)) | (((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7490 + (v7365 * 0x4))) + extract<7:0>(v7500))))
   t78 = zext<?>(v7565)
   t79 = (v7566 << 0x3e)
   t80 = (v7575 & v7259)
   t81 = (v7577 | v7568)
   t82 = (v7591 >> 0x25)
   t83 = (v7624 * v7626)
   t84 = extract<127:64>((zext<?>(v7624) * 0xc05fbee000000000))
   t85 = (v7606 * 0x365)
   t86 = (v7635 + v7629)
   t87 = (v7647 & v6949)
   t88 = (v7667 << 0xa)
   t89 = (v7669 - v7649)
   t90 = (v7649 * v7684)
   t91 = extract<127:64>((zext<?>(v7649) * 0xd9325ffb2e02fdf7))
   t92 = (v7687 + v7676)
   t93 = (v7686 + v7633)
   t94 = ((v7691 + v7639) + zext<?>(v7701))
   t95 = zext<?>(v7715)
   t96 = zext<?>(v7718)
   t97 = zext<?>(v7728)
   t98 = zext<?>(v7739)
   t99 = zext<?>(v7749)
  t100 = zext<?>(v7757)
  t101 = zext<?>(v7768)
  t102 = zext<?>(v7771)
  t103 = zext<?>(v7780)
  t104 = zext<?>(v7789)
  t105 = (v7797 >> 0x1f)
  t106 = zext<?>(v7806)
  t107 = zext<?>(v7809)
  t108 = zext<?>(v7817)
  t109 = zext<?>(v7820)
  t110 = zext<?>(v7831)
  t111 = concat(0x0, (((~(v7848) & ~(v7852)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7856)
  t113 = zext<?>(v7861)
  t114 = zext<?>(v7877)
  t115 = zext<?>(v7888)
  t116 = zext<?>(v7891)
  t117 = zext<?>(v7894)
  t118 = zext<?>(v7902)
  t119 = zext<?>(v7913)
  t120 = zext<?>(v7923)
  t121 = concat(0x0, (((~(v7951) & ~(v7955)) == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v7978)
  t124 = zext<?>(v7981)
  t125 = zext<?>(v7990)
  t126 = zext<?>(v7999)
  t127 = zext<?>(v8008)
  t128 = zext<?>(v8017)
  t129 = (v8018 << 0x1f)
  t130 = (v7790 | v8028)
  t131 = zext<?>(v8051)
  t132 = concat(0xc0, (((~(v8061) & ~(v8065)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v8082)
  t134 = zext<?>(v8091)
  t135 = zext<?>(v8102)
  t136 = zext<?>(v8124)
  t137 = concat(0x4970fb, (((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v8142)
  t139 = concat(0x7fffff, ((v8156 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v8160)
  t141 = zext<?>(v8175)
  t142 = zext<?>(v8189)
  t143 = concat(extract<63:8>(v8161), (extract<7:0>(v8160) | extract<7:0>((v8176 + v8176))))
  t144 = concat(extract<63:8>(v8161), 0x0)
  t145 = zext<?>(v8213)
  t146 = concat(extract<63:8>(v7857), ((((~(v7848) & ~(v7852)) == 1) ? 0x1 : 0x0) & ((v8156 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v7857), (((((~(v7848) & ~(v7852)) == 1) ? 0x1 : 0x0) & ((v8156 == 1) ? 0x1 : 0x0)) | (((~(v8134) & ~(v8138)) == 1) ? 0x1 : 0x0)))
  t148 = concat(0x4970fb, ((v8250 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, ((((~(v7951) & ~(v7955)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0)))
  t150 = zext<?>(v8261)
  t151 = zext<?>(v8272)
  t152 = zext<?>(v8292)
  t153 = zext<?>(v8305)
  t154 = concat(0xc0, (((~(v8315) & ~(v8319)) == 1) ? 0x1 : 0x0))
  t155 = concat(0xc0, ((((~(v8315) & ~(v8319)) == 1) ? 0x1 : 0x0) | ((((~(v7951) & ~(v7955)) == 1) ? 0x1 : 0x0) & ((v8250 == 1) ? 0x1 : 0x0))))
  t156 = concat(extract<63:8>(v8125), (((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0))
  t157 = concat(extract<63:8>(v8293), ((v8358 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0) & ((v8358 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v7968) & ~(v7972)) == 1) ? 0x1 : 0x0) & ((v8358 == 1) ? 0x1 : 0x0)) | (((~(v8332) & ~(v8336)) == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v8440)
  t161 = (v8441 << 0x3e)
  t162 = (v8035 & v8450)
  t163 = (v8452 | v8443)
  t164 = (v8468 ^ v8466)
  t165 = (v8470 * v8466)
  t166 = (v8481 >> 0x3c)
  t167 = (v8490 >> 0x20)
  t168 = (v8492 >> (zext<64>(extract<7:0>(v8483)) & 0x3f))
  t169 = (v8508 ^ v8506)
  t170 = (v8510 * v8506)
  t171 = (v8521 >> 0x3c)
  t172 = (v8530 >> 0x20)
  t173 = (v8532 >> (zext<64>(extract<7:0>(v8523)) & 0x3f))
  t174 = (v8499 ^ v8477)
  t175 = (v8546 * v8466)
  t176 = (v8539 ^ v8517)
  t177 = (v8557 * v8506)
  t178 = (v8564 ^ v8553)
  t179 = (v8575 ^ v8568)
  t180 = (v8597 ^ v8584)
  t181 = (v8599 * v8584)
  t182 = (v8610 >> 0x3c)
  t183 = (v8619 >> 0x20)
  t184 = (v8621 >> (zext<64>(extract<7:0>(v8612)) & 0x3f))
  t185 = (v8628 ^ v8606)
  t186 = (v8635 * v8584)
  t187 = (v8642 ^ v8553)
  t188 = (v8664 ^ v8657)
  t189 = (v8666 | v8577)
  t190 = concat(0x0, ((v8685 == 1) ? 0x1 : 0x0))
  t191 = (v8459 ^ v8689)
  t192 = (v8691 * v8689)
  t193 = (v8702 >> 0x3c)
  t194 = (v8711 >> 0x20)
  t195 = (v8713 >> (zext<64>(extract<7:0>(v8704)) & 0x3f))
  t196 = (v8720 ^ v8698)
  t197 = (v8727 * v8689)
  t198 = (v8734 ^ v8553)
  t199 = concat(0x0, ((v8753 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v8776)
  t201 = (v8784 * v8777)
  t202 = (v8802 * v8836)
  t203 = (v8828 + v8838)
  t204 = (v8935 * v8790)
  t205 = (v8974 * v8836)
  t206 = (v9006 + v9014)
  t207 = (v9070 * v8790)
  t208 = (v9096 * v8836)
  t209 = (v9114 + v9122)
  t210 = (v9726 ^ v9724)
  t211 = (v9728 * v9724)
  t212 = (v9739 >> 0x3c)
  t213 = (v9748 >> 0x20)
  t214 = (v9750 >> (zext<64>(extract<7:0>(v9741)) & 0x3f))
  t215 = (v9757 ^ v9735)
  t216 = (v9774 * v9724)
  t217 = (v9785 ^ v3543)
  t218 = zext<?>(v10018)
  t219 = (v10037 - v9710)
  t220 = (v10055 + v10047)
  t221 = (v10057 * v10019)
  t222 = (v10235 ^ v10233)
  t223 = (v10237 * v10233)
  t224 = (v10248 >> 0x3c)
  t225 = (v10257 >> 0x20)
  t226 = (v10259 >> (zext<64>(extract<7:0>(v10250)) & 0x3f))
  t227 = (v10266 ^ v10244)
  t228 = (v10291 * v10233)
  t229 = (v10298 ^ v8553)
  t230 = (v10325 - v10065)
  t231 = (v10375 + v10333)
  t232 = (v10047 - v10065)
  t233 = (v10405 + v10360)
  t234 = (v10407 + v10397)
  t235 = zext<?>(v10425)
  t236 = (v10472 + v10065)
  t237 = (v10415 * v10433)
  t238 = (v10488 + v10500)
  t239 = (v10502 + v10496)
  t240 = (v10531 * v10538)
  t241 = (v10598 * v10538)
  t242 = (v10936 + v10943)
  t243 = (v10951 + v10927)
  t244 = (v10943 - v11158)
  t245 = (v11172 + v11162)
  t246 = (v10959 - v11158)
  t247 = (v10538 * v11204)
  t248 = -(v11158)
  t249 = (v11220 ^ v10967)
  t250 = (v11222 * v10967)
  t251 = (v11233 >> 0x3c)
  t252 = (v11242 >> 0x20)
  t253 = (v11244 >> (zext<64>(extract<7:0>(v11235)) & 0x3f))
  t254 = (v11210 + v11206)
  t255 = (v11251 ^ v11229)
  t256 = (v11218 ^ v11016)
  t257 = (v11273 * v11016)
  t258 = (v11284 >> 0x3c)
  t259 = (v11293 >> 0x20)
  t260 = (v11295 >> (zext<64>(extract<7:0>(v11286)) & 0x3f))
  t261 = (v11266 * v10967)
  t262 = (v11302 ^ v11280)
  t263 = (v11313 * v11016)
  t264 = (v11320 ^ v11309)
  t265 = (v11324 ^ v11331)
  t266 = (v11333 + v11340)
  t267 = (v11350 & v11342)
  t268 = (v11352 * v7649)
  t269 = zext<?>(v11365)
  t270 = (v11342 >> 0x25)
  t271 = zext<?>(v11379)
  t272 = zext<?>(v11384)
  t273 = (v11385 << 0x25)
  t274 = (v11393 + v11359)
  t275 = (v11400 * v11408)
  t276 = (v11196 * v11414)
  t277 = (v11420 - v11416)
  t278 = (v11258 - v11416)
  t279 = (v11458 + v11410)
  t280 = (v11158 + v10540)
  t281 = (v11490 + v11416)
  t282 = (v11466 * v11514)
  t283 = (v11506 + v11516)
  t284 = (v11538 + v2975)
  t285 = (v11559 | v11414)
  t286 = (v11570 | v11552)
  t287 = (v11597 * v11542)
  t288 = (v11604 + v11532)
  t289 = (v11661 | v3667)
  t290 = (v11663 | v3618)
  t291 = concat(0x0, ((v11675 == 0) ? 0x1 : 0x0))
  t292 = concat(extract<63:8>(v11679), 0x0)
  t293 = zext<?>(v11771)
  t294 = (v11653 * v11781)
  t295 = (v11788 + v11726)
  t296 = (v11817 * v11781)
  t297 = (v11918 * v11910)
  t298 = (v11920 + v11948)
  t299 = (v11964 - v11976)
  t300 = (v12106 * v10426)
  t301 = (v12114 + v12122)
  t302 = (v12330 * v11577)
  t303 = (v12342 + v12338)
  t304 = (v12452 << 0x1f)
  t305 = (v12461 | v12454)
  t306 = concat(extract<63:8>(v12470), extract<7:0>((v8168 + v8067)))
  t307 = concat(extract<63:8>(v12470), (extract<7:0>((v8168 + v8067)) + v8242))
  t308 = concat(extract<63:8>(v12470), ((extract<7:0>((v8168 + v8067)) + v8242) - v8404))
  t309 = (v12463 & v12434)
  t310 = (v12513 - v12450)
  t311 = zext<?>(v12538)
  t312 = (v12539 << 0x3e)
  t313 = (v12506 - v12535)
  t314 = (v12548 + v12541)
  t315 = (v12556 * v12574)
  t316 = (v12535 + v12576)
  t317 = (v12566 - v12576)
  t318 = (v12588 * v12596)
  t319 = (v12598 + v12580)
  t320 = (v12692 * v12694)
  t321 = (v12746 - v12774)
  t322 = (v12822 * v12596)
  t323 = (v12858 + v12830)
  t324 = (v13005 + v12997)
  t325 = (v13007 + v10360)
  t326 = (v13015 * v13071)
  t327 = (v13063 + v13073)
  t328 = (v13214 * v13071)
  t329 = (v13268 + v13222)
  t330 = (v13276 + v10510)
  t331 = (v13292 + v13284)
  t332 = (v13458 * v13456)
  t333 = (v13464 >> 0x20)
  t334 = (v13473 >> 0x3c)
  t335 = (v13466 >> (zext<64>(extract<7:0>(v13475)) & 0x3f))
  t336 = (v13482 ^ v13460)
  t337 = (v13489 * v13456)
  t338 = (v13496 ^ v13454)
  t339 = (v13507 * v13500)
  t340 = (v13513 ^ v13454)
  t341 = (v13515 ^ v13509)
  t342 = (v13529 * v13500)
  t343 = (v13535 ^ v13531)
  t344 = (v13544 * v13500)
  t345 = (v13550 - v13546)
  t346 = extract<63:56>(v2048)
  t347 = extract<55:48>(v2048)
  t348 = extract<47:40>(v2048)
  t349 = extract<39:32>(v2048)
  t350 = extract<31:24>(v2048)
  t351 = extract<23:16>(v2048)
  t352 = extract<15:8>(v2048)
  t353 = extract<63:56>(v2050)
  t354 = extract<55:48>(v2050)
  t355 = extract<47:40>(v2050)
  t356 = extract<39:32>(v2050)
  t357 = extract<31:24>(v2050)
  t358 = extract<23:16>(v2050)
  t359 = extract<15:8>(v2050)
  t360 = extract<63:56>(v2054)
  t361 = extract<55:48>(v2054)
  t362 = extract<47:40>(v2054)
  t363 = extract<39:32>(v2054)
  t364 = extract<31:24>(v2054)
  t365 = extract<23:16>(v2054)
  t366 = extract<15:8>(v2054)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2056)
  t375 = extract<55:48>(v2056)
  t376 = extract<47:40>(v2056)
  t377 = extract<39:32>(v2056)
  t378 = extract<31:24>(v2056)
  t379 = extract<23:16>(v2056)
  t380 = extract<15:8>(v2056)
  t381 = extract<63:56>(v2051)
  t382 = extract<55:48>(v2051)
  t383 = extract<47:40>(v2051)
  t384 = extract<39:32>(v2051)
  t385 = extract<31:24>(v2051)
  t386 = extract<23:16>(v2051)
  t387 = extract<15:8>(v2051)
  t388 = extract<63:56>(v2053)
  t389 = extract<55:48>(v2053)
  t390 = extract<47:40>(v2053)
  t391 = extract<39:32>(v2053)
  t392 = extract<31:24>(v2053)
  t393 = extract<23:16>(v2053)
  t394 = extract<15:8>(v2053)
  t395 = extract<63:56>(v2055)
  t396 = extract<55:48>(v2055)
  t397 = extract<47:40>(v2055)
  t398 = extract<39:32>(v2055)
  t399 = extract<31:24>(v2055)
  t400 = extract<23:16>(v2055)
  t401 = extract<15:8>(v2055)
  t402 = extract<63:56>(v2057)
  t403 = extract<55:48>(v2057)
  t404 = extract<47:40>(v2057)
  t405 = extract<39:32>(v2057)
  t406 = extract<31:24>(v2057)
  t407 = extract<23:16>(v2057)
  t408 = extract<15:8>(v2057)
  t409 = extract<63:56>(v2403)
  t410 = extract<55:48>(v2403)
  t411 = extract<47:40>(v2403)
  t412 = extract<39:32>(v2403)
  t413 = extract<31:24>(v2403)
  t414 = extract<23:16>(v2403)
  t415 = extract<15:8>(v2403)
  t416 = extract<63:56>(v2059)
  t417 = extract<55:48>(v2059)
  t418 = extract<47:40>(v2059)
  t419 = extract<39:32>(v2059)
  t420 = extract<31:24>(v2059)
  t421 = extract<23:16>(v2059)
  t422 = extract<15:8>(v2059)
  t423 = extract<63:56>(v2049)
  t424 = extract<55:48>(v2049)
  t425 = extract<47:40>(v2049)
  t426 = extract<39:32>(v2049)
  t427 = extract<31:24>(v2049)
  t428 = extract<23:16>(v2049)
  t429 = extract<15:8>(v2049)
  t430 = extract<63:56>(v2962)
  t431 = extract<55:48>(v2962)
  t432 = extract<47:40>(v2962)
  t433 = extract<39:32>(v2962)
  t434 = extract<31:24>(v2962)
  t435 = extract<23:16>(v2962)
  t436 = extract<15:8>(v2962)
  t437 = extract<63:56>(v2975)
  t438 = extract<55:48>(v2975)
  t439 = extract<47:40>(v2975)
  t440 = extract<39:32>(v2975)
  t441 = extract<31:24>(v2975)
  t442 = extract<23:16>(v2975)
  t443 = extract<15:8>(v2975)
  t444 = extract<63:56>(v3001)
  t445 = extract<55:48>(v3001)
  t446 = extract<47:40>(v3001)
  t447 = extract<39:32>(v3001)
  t448 = extract<31:24>(v3001)
  t449 = extract<23:16>(v3001)
  t450 = extract<15:8>(v3001)
  t451 = extract<63:56>(v3014)
  t452 = extract<55:48>(v3014)
  t453 = extract<47:40>(v3014)
  t454 = extract<39:32>(v3014)
  t455 = extract<31:24>(v3014)
  t456 = extract<23:16>(v3014)
  t457 = extract<15:8>(v3014)
  t458 = extract<63:56>(v3042)
  t459 = extract<55:48>(v3042)
  t460 = extract<47:40>(v3042)
  t461 = extract<39:32>(v3042)
  t462 = extract<31:24>(v3042)
  t463 = extract<23:16>(v3042)
  t464 = extract<15:8>(v3042)
  t465 = extract<63:56>(v3081)
  t466 = extract<55:48>(v3081)
  t467 = extract<47:40>(v3081)
  t468 = extract<39:32>(v3081)
  t469 = extract<31:24>(v3081)
  t470 = extract<23:16>(v3081)
  t471 = extract<15:8>(v3081)
  t472 = extract<31:0>(v2059)
  t473 = extract<63:56>(v3097)
  t474 = extract<55:48>(v3097)
  t475 = extract<47:40>(v3097)
  t476 = extract<39:32>(v3097)
  t477 = extract<31:24>(v3097)
  t478 = extract<23:16>(v3097)
  t479 = extract<15:8>(v3097)
  t480 = extract<63:56>(v3095)
  t481 = extract<55:48>(v3095)
  t482 = extract<47:40>(v3095)
  t483 = extract<39:32>(v3095)
  t484 = extract<63:56>(v3618)
  t485 = extract<55:48>(v3618)
  t486 = extract<47:40>(v3618)
  t487 = extract<39:32>(v3618)
  t488 = extract<31:24>(v3618)
  t489 = extract<23:16>(v3618)
  t490 = extract<15:8>(v3618)
  t491 = extract<63:56>(v3543)
  t492 = extract<55:48>(v3543)
  t493 = extract<47:40>(v3543)
  t494 = extract<39:32>(v3543)
  t495 = extract<31:24>(v3543)
  t496 = extract<23:16>(v3543)
  t497 = extract<15:8>(v3543)
  t498 = extract<63:56>(v3667)
  t499 = extract<55:48>(v3667)
  t500 = extract<47:40>(v3667)
  t501 = extract<39:32>(v3667)
  t502 = extract<31:24>(v3667)
  t503 = extract<23:16>(v3667)
  t504 = extract<15:8>(v3667)
  t505 = extract<63:56>(v3766)
  t506 = extract<55:48>(v3766)
  t507 = extract<47:40>(v3766)
  t508 = extract<39:32>(v3766)
  t509 = extract<31:24>(v3766)
  t510 = extract<23:16>(v3766)
  t511 = extract<15:8>(v3766)
  t512 = (extract<31:0>(v3786) & extract<31:0>(v3706))
  t513 = extract<63:56>(v3789)
  t514 = extract<55:48>(v3789)
  t515 = extract<47:40>(v3789)
  t516 = extract<39:32>(v3789)
  t517 = extract<31:24>(v3788)
  t518 = extract<23:16>(v3788)
  t519 = extract<15:8>(v3788)
  t520 = extract<31:0>(v7357)
  t521 = (v7373 & 0x7fffffff)
  t522 = extract<31:0>((v7384 + v7357))
  t523 = (v7386 & 0x7fffffff)
  t524 = extract<31:0>(v7410)
  t525 = (v7417 & 0x7fffffff)
  t526 = (v7376 - v7389)
  t527 = (extract<31:0>(v7401) + extract<31:0>(v7443))
  t528 = (extract<31:0>(v7410) + v7445)
  t529 = extract<63:56>(v7472)
  t530 = extract<55:48>(v7472)
  t531 = extract<47:40>(v7472)
  t532 = extract<39:32>(v7472)
  t533 = extract<31:24>(v7472)
  t534 = extract<23:16>(v7472)
  t535 = extract<15:8>(v7472)
  t536 = extract<31:0>((v7490 + (v7365 * 0x4)))
  t537 = (v7454 & 0x7fffffff)
  t538 = (v7420 - v7515)
  t539 = (v7445 & 0x7fffffff)
  t540 = ((((((~(v7437) & ~(v7441)) == 1) ? 0x1 : 0x0) & ((v7538 == 1) ? 0x1 : 0x0)) | (((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7490 + (v7365 * 0x4))) + extract<7:0>(v7500)))
  t541 = zext<?>(v7564)
  t542 = extract<63:56>(v7584)
  t543 = extract<55:48>(v7584)
  t544 = extract<47:40>(v7584)
  t545 = extract<39:32>(v7584)
  t546 = extract<31:24>(v7584)
  t547 = extract<23:16>(v7584)
  t548 = extract<15:8>(v7584)
  t549 = extract<63:56>(v7606)
  t550 = extract<55:48>(v7606)
  t551 = extract<47:40>(v7606)
  t552 = extract<39:32>(v7606)
  t553 = extract<31:24>(v7606)
  t554 = extract<23:16>(v7606)
  t555 = extract<15:8>(v7606)
  t556 = extract<63:56>(v7649)
  t557 = extract<55:48>(v7649)
  t558 = extract<47:40>(v7649)
  t559 = extract<39:32>(v7649)
  t560 = extract<31:24>(v7649)
  t561 = extract<23:16>(v7649)
  t562 = extract<15:8>(v7649)
  t563 = extract<31:0>(v7699)
  t564 = (v7715 & 0x7fffffff)
  t565 = (0x507842bf + extract<31:0>(v7699))
  t566 = (v7728 & 0x7fffffff)
  t567 = (v7728 & 0x400)
  t568 = (v7749 + v7749)
  t569 = extract<31:0>((v7766 + v7699))
  t570 = (v7768 + 0x507842bf)
  t571 = (v7771 - v7757)
  t572 = (v7780 & 0x7fffffff)
  t573 = extract<31:0>(v7799)
  t574 = (v7806 & 0x7fffffff)
  t575 = extract<31:0>((v7699 + v7747))
  t576 = (v7817 + 0x507842bf)
  t577 = (v7820 & 0x7fffffff)
  t578 = (v7739 - v7831)
  t579 = extract<31:0>(v7854)
  t580 = (v7739 >> 0x1e)
  t581 = (v7739 - v7718)
  t582 = (extract<31:0>(v7799) + zext<?>(v7871))
  t583 = extract<31:0>((v7878 + v7886))
  t584 = extract<31:0>((v7862 + (v7889 * 0x2)))
  t585 = (v7891 & 0x18000)
  t586 = (v7820 - v7757)
  t587 = (v7888 & 0x7fffffff)
  t588 = (v7902 & 0x7fffffff)
  t589 = extract<63:56>(v7924)
  t590 = extract<55:48>(v7924)
  t591 = extract<47:40>(v7924)
  t592 = extract<39:32>(v7924)
  t593 = extract<31:24>(v7923)
  t594 = extract<23:16>(v7923)
  t595 = extract<15:8>(v7923)
  t596 = (v7923 - v7789)
  t597 = (v7923 - v7831)
  t598 = extract<31:0>((v7878 + v7976))
  t599 = (v7978 + 0x4970fbd3)
  t600 = (v7981 + v7856)
  t601 = (v7990 + extract<31:0>(v7957))
  t602 = (v7999 - extract<31:0>(v7974))
  t603 = (v8008 - v7894)
  t604 = (v8017 & 0x7fffffff)
  t605 = (v7809 - v7913)
  t606 = (v7877 + 0xc000)
  t607 = (v8082 + v7856)
  t608 = (v8091 + 0x4970fbd3)
  t609 = extract<63:56>(v8103)
  t610 = extract<55:48>(v8103)
  t611 = extract<47:40>(v8103)
  t612 = extract<39:32>(v8103)
  t613 = extract<31:24>(v8102)
  t614 = extract<23:16>(v8102)
  t615 = extract<15:8>(v8102)
  t616 = (v8102 & 0x7fffffff)
  t617 = (v7913 - v8124)
  t618 = (0xc000 + v7856)
  t619 = (v8142 & 0x7fffffff)
  t620 = (v7913 >> 0x1e)
  t621 = extract<31:0>((v8168 + v8067))
  t622 = extract<63:56>(v8176)
  t623 = extract<55:48>(v8176)
  t624 = extract<47:40>(v8176)
  t625 = extract<39:32>(v8176)
  t626 = extract<31:24>((v8168 + v8067))
  t627 = extract<23:16>((v8168 + v8067))
  t628 = extract<15:8>((v8168 + v8067))
  t629 = extract<31:0>((v8176 + v8176))
  t630 = extract<31:24>(v8160)
  t631 = extract<23:16>(v8160)
  t632 = extract<15:8>(v8160)
  t633 = extract<31:0>(v8199)
  t634 = extract<31:0>(v7957)
  t635 = extract<31:0>(v8231)
  t636 = (v8213 & 0x7fffffff)
  t637 = (v7894 + extract<31:0>(v7974))
  t638 = (v8102 - v8261)
  t639 = extract<63:56>(v8273)
  t640 = extract<55:48>(v8273)
  t641 = extract<47:40>(v8273)
  t642 = extract<39:32>(v8273)
  t643 = extract<31:24>(v8272)
  t644 = extract<23:16>(v8272)
  t645 = extract<15:8>(v8272)
  t646 = -(v8261)
  t647 = (v8272 & 0x7fffffff)
  t648 = (v8305 - v8051)
  t649 = (v8305 - v8124)
  t650 = (v8292 & 0x7fffffff)
  t651 = extract<31:0>(v8393)
  t652 = zext<?>(v8439)
  t653 = extract<63:56>(v8459)
  t654 = extract<55:48>(v8459)
  t655 = extract<47:40>(v8459)
  t656 = extract<39:32>(v8459)
  t657 = extract<31:24>(v8459)
  t658 = extract<23:16>(v8459)
  t659 = extract<15:8>(v8459)
  t660 = extract<63:56>(v8553)
  t661 = extract<55:48>(v8553)
  t662 = extract<47:40>(v8553)
  t663 = extract<39:32>(v8553)
  t664 = extract<31:24>(v8553)
  t665 = extract<23:16>(v8553)
  t666 = extract<15:8>(v8553)
  t667 = (v8738 - v8745)
  t668 = (extract<31:0>(v8774) & extract<31:0>(v8687))
  t669 = extract<63:56>(v8790)
  t670 = extract<55:48>(v8790)
  t671 = extract<47:40>(v8790)
  t672 = extract<39:32>(v8790)
  t673 = extract<31:24>(v8776)
  t674 = extract<23:16>(v8776)
  t675 = extract<15:8>(v8776)
  t676 = extract<63:56>(v9829)
  t677 = extract<55:48>(v9829)
  t678 = extract<47:40>(v9829)
  t679 = extract<39:32>(v9829)
  t680 = extract<31:24>(v9829)
  t681 = extract<23:16>(v9829)
  t682 = extract<15:8>(v9829)
  t683 = (v3788 & 0x1)
  t684 = extract<63:56>(v10019)
  t685 = extract<55:48>(v10019)
  t686 = extract<47:40>(v10019)
  t687 = extract<39:32>(v10019)
  t688 = extract<31:24>(v10018)
  t689 = extract<23:16>(v10018)
  t690 = extract<15:8>(v10018)
  t691 = extract<63:56>(v10360)
  t692 = extract<55:48>(v10360)
  t693 = extract<47:40>(v10360)
  t694 = extract<39:32>(v10360)
  t695 = extract<31:24>(v10360)
  t696 = extract<23:16>(v10360)
  t697 = extract<15:8>(v10360)
  t698 = (v10018 & v8776)
  t699 = extract<63:56>(v10426)
  t700 = extract<55:48>(v10426)
  t701 = extract<47:40>(v10426)
  t702 = extract<39:32>(v10426)
  t703 = extract<31:24>(v10425)
  t704 = extract<23:16>(v10425)
  t705 = extract<15:8>(v10425)
  t706 = extract<63:56>(v10510)
  t707 = extract<55:48>(v10510)
  t708 = extract<47:40>(v10510)
  t709 = extract<39:32>(v10510)
  t710 = extract<31:24>(v10510)
  t711 = extract<23:16>(v10510)
  t712 = extract<15:8>(v10510)
  t713 = extract<63:56>(v10540)
  t714 = extract<55:48>(v10540)
  t715 = extract<47:40>(v10540)
  t716 = extract<39:32>(v10540)
  t717 = extract<31:24>(v10540)
  t718 = extract<23:16>(v10540)
  t719 = extract<15:8>(v10540)
  t720 = (extract<31:0>(v11363) * extract<31:0>(v11342))
  t721 = (extract<31:0>(v11377) * extract<31:0>(v11370))
  t722 = (v11365 + v11379)
  t723 = extract<63:56>(v11552)
  t724 = extract<55:48>(v11552)
  t725 = extract<47:40>(v11552)
  t726 = extract<39:32>(v11552)
  t727 = extract<63:56>(v11679)
  t728 = extract<55:48>(v11679)
  t729 = extract<47:40>(v11679)
  t730 = extract<39:32>(v11679)
  t731 = extract<31:24>(v11679)
  t732 = extract<23:16>(v11679)
  t733 = extract<15:8>(v11679)
  t734 = extract<63:56>(v11520)
  t735 = extract<55:48>(v11520)
  t736 = extract<47:40>(v11520)
  t737 = extract<39:32>(v11520)
  t738 = extract<31:24>(v11520)
  t739 = extract<23:16>(v11520)
  t740 = extract<15:8>(v11520)
  t741 = extract<63:56>(v11616)
  t742 = extract<55:48>(v11616)
  t743 = extract<47:40>(v11616)
  t744 = extract<39:32>(v11616)
  t745 = extract<31:24>(v11616)
  t746 = extract<23:16>(v11616)
  t747 = extract<15:8>(v11616)
  t748 = ((v11675 == 0) ? 0x1 : 0x0)
  t749 = zext<?>(v11770)
  t750 = extract<63:56>(v11792)
  t751 = extract<55:48>(v11792)
  t752 = extract<47:40>(v11792)
  t753 = extract<39:32>(v11792)
  t754 = extract<31:24>(v11792)
  t755 = extract<23:16>(v11792)
  t756 = extract<15:8>(v11792)
  t757 = extract<63:56>(v11829)
  t758 = extract<55:48>(v11829)
  t759 = extract<47:40>(v11829)
  t760 = extract<39:32>(v11829)
  t761 = extract<31:24>(v11829)
  t762 = extract<23:16>(v11829)
  t763 = extract<15:8>(v11829)
  t764 = extract<63:56>(v12126)
  t765 = extract<55:48>(v12126)
  t766 = extract<47:40>(v12126)
  t767 = extract<39:32>(v12126)
  t768 = extract<31:24>(v12126)
  t769 = extract<23:16>(v12126)
  t770 = extract<15:8>(v12126)
  t771 = extract<63:56>(v12350)
  t772 = extract<55:48>(v12350)
  t773 = extract<47:40>(v12350)
  t774 = extract<39:32>(v12350)
  t775 = extract<31:24>(v12350)
  t776 = extract<23:16>(v12350)
  t777 = extract<15:8>(v12350)
  t778 = ((extract<7:0>((v8168 + v8067)) + v8242) - v8404)
  t779 = zext<?>(v12537)
  t780 = extract<63:56>(v12602)
  t781 = extract<55:48>(v12602)
  t782 = extract<47:40>(v12602)
  t783 = extract<39:32>(v12602)
  t784 = extract<31:24>(v12602)
  t785 = extract<23:16>(v12602)
  t786 = extract<15:8>(v12602)
  t787 = extract<63:56>(v12866)
  t788 = extract<55:48>(v12866)
  t789 = extract<47:40>(v12866)
  t790 = extract<39:32>(v12866)
  t791 = extract<31:24>(v12866)
  t792 = extract<23:16>(v12866)
  t793 = extract<15:8>(v12866)
  t794 = extract<63:56>(v13077)
  t795 = extract<55:48>(v13077)
  t796 = extract<47:40>(v13077)
  t797 = extract<39:32>(v13077)
  t798 = extract<31:24>(v13077)
  t799 = extract<23:16>(v13077)
  t800 = extract<15:8>(v13077)
  t801 = extract<63:56>(v13350)
  t802 = extract<55:48>(v13350)
  t803 = extract<47:40>(v13350)
  t804 = extract<39:32>(v13350)
  t805 = extract<31:24>(v13350)
  t806 = extract<23:16>(v13350)
  t807 = extract<15:8>(v13350)
  t808 = extract<63:56>(v13382)
  t809 = extract<55:48>(v13382)
  t810 = extract<47:40>(v13382)
  t811 = extract<39:32>(v13382)
  t812 = extract<31:24>(v13382)
  t813 = extract<23:16>(v13382)
  t814 = extract<15:8>(v13382)
  t815 = extract<63:56>(v13380)
  t816 = extract<55:48>(v13380)
  t817 = extract<47:40>(v13380)
  t818 = extract<39:32>(v13380)
  t819 = extract<31:24>(v13380)
  t820 = extract<23:16>(v13380)
  t821 = extract<15:8>(v13380)
  t822 = extract<7:0>(v13546)
  t823 = (0x2 * extract<7:0>(v13546))
  t824 = (0x3 * extract<7:0>(v13546))
  t825 = (0x4 * extract<7:0>(v13546))
  t826 = (0x5 * extract<7:0>(v13546))
  t827 = (0x6 * extract<7:0>(v13546))
  t828 = (0x7 * extract<7:0>(v13546))
  t829 = (0x8 * extract<7:0>(v13546))
  t830 = (0x9 * extract<7:0>(v13546))
  t831 = (0xa * extract<7:0>(v13546))
  t832 = (0xb * extract<7:0>(v13546))
  t833 = (0xc * extract<7:0>(v13546))
  t834 = (0xd * extract<7:0>(v13546))
  t835 = (0xe * extract<7:0>(v13546))
  t836 = (0xf * extract<7:0>(v13546))
  t837 = (0x10 * extract<7:0>(v13546))
  t838 = (0x11 * extract<7:0>(v13546))
  t839 = (0x12 * extract<7:0>(v13546))
  t840 = (0x13 * extract<7:0>(v13546))
  t841 = (0x14 * extract<7:0>(v13546))
  t842 = (0x15 * extract<7:0>(v13546))
  t843 = (0x16 * extract<7:0>(v13546))
  t844 = (0x17 * extract<7:0>(v13546))
  t845 = (0x18 * extract<7:0>(v13546))
  t846 = (0x19 * extract<7:0>(v13546))
  t847 = (0x1a * extract<7:0>(v13546))
  t848 = (0x1b * extract<7:0>(v13546))
  t849 = (0x1c * extract<7:0>(v13546))
  t850 = (0x1d * extract<7:0>(v13546))
  t851 = (0x1e * extract<7:0>(v13546))
  t852 = (0x1f * extract<7:0>(v13546))
  t853 = (0x20 * extract<7:0>(v13546))
  t854 = (0x21 * extract<7:0>(v13546))
  t855 = (0x22 * extract<7:0>(v13546))
  t856 = (0x23 * extract<7:0>(v13546))
  t857 = (0x24 * extract<7:0>(v13546))
  t858 = (0x25 * extract<7:0>(v13546))
  t859 = (0x26 * extract<7:0>(v13546))
  t860 = (0x27 * extract<7:0>(v13546))
  t861 = (0x28 * extract<7:0>(v13546))
  t862 = (0x29 * extract<7:0>(v13546))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141770bb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413da6cd: mov rbp, rsp
    rbp = v2770;

    // 0x1413da6d7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413da6e2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1413da6f7: mov rdi, rax
    rdi = v2809;

    // 0x1413da721: mov r8, rdx
    r8 = v2860;

    // 0x1413da728: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1413da745: mov rcx, rdx
    rcx = v2890;

    // 0x1413da75c: imul rcx, r8
    rcx = v2921;

    // 0x1413da770: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413da77c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1413da794: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1413da7a0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413da7af: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1413da7b7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1413da7c6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1413da7f0: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1413da7ff: mov r13d, dword ptr [r12 + 0x158]
    r13 = t1;

    // 0x1413da807: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1413da8ef: mov rdx, rdi
    rdx = v3027;

    // 0x1413da920: mov rax, r13
    rax = v3095;

    // 0x1413da923: xor rax, r14
    rax = t2;

    // 0x1413da926: imul rax, r14
    rax = t3;

    // 0x1413da92a: mov rcx, rax
    rcx = v3467;

    // 0x1413da92d: shr rcx, 0x3c
    rcx = t4;

    // 0x1413da931: mov rdi, rax
    rdi = v3467;

    // 0x1413da934: shr rdi, 0x20
    rdi = t5;

    // 0x1413da938: shr rdi, cl
    rdi = t6;

    // 0x1413da93b: xor rdi, rax
    rdi = t7;

    // 0x1413da948: mov r12, r13
    r12 = v3095;

    // 0x1413da94b: xor r12, rax
    r12 = t8;

    // 0x1413da94e: imul r12, rax
    r12 = t9;

    // 0x1413da952: mov rcx, r12
    rcx = v3514;

    // 0x1413da955: shr rcx, 0x3c
    rcx = t10;

    // 0x1413da959: mov r15, r12
    r15 = v3514;

    // 0x1413da95c: shr r15, 0x20
    r15 = t11;

    // 0x1413da960: shr r15, cl
    r15 = t12;

    // 0x1413da963: imul rdi, r14
    rdi = t13;

    // 0x1413da967: xor r15, r12
    r15 = t14;

    // 0x1413da96a: imul r15, rax
    r15 = t15;

    // 0x1413da96e: xor r15, rdi
    r15 = t16;

    // 0x1413da97b: mov r14, r13
    r14 = v3095;

    // 0x1413da985: xor r14, rax
    r14 = t17;

    // 0x1413da988: imul r14, rax
    r14 = t18;

    // 0x1413da98c: mov rcx, r14
    rcx = v3587;

    // 0x1413da98f: shr rcx, 0x3c
    rcx = t19;

    // 0x1413da993: mov r12, r14
    r12 = v3587;

    // 0x1413da996: shr r12, 0x20
    r12 = t20;

    // 0x1413da99a: shr r12, cl
    r12 = t21;

    // 0x1413da9a7: xor rcx, r15
    rcx = t22;

    // 0x1413da9b1: xor r12, r14
    r12 = t23;

    // 0x1413da9b4: imul r12, rax
    r12 = t24;

    // 0x1413da9b8: xor r12, rdi
    r12 = t25;

    // 0x1413da9cc: xor rax, r12
    rax = t26;

    // 0x1413da9e0: or rax, rcx
    rax = t27;

    // 0x1413da9e3: sete r14b
    r14 = t28;

    // 0x1413da9f1: xor r13, rax
    r13 = t29;

    // 0x1413da9f4: imul r13, rax
    r13 = t30;

    // 0x1413da9f8: mov rcx, r13
    rcx = v3717;

    // 0x1413da9fb: shr rcx, 0x3c
    rcx = t31;

    // 0x1413da9ff: mov r12, r13
    r12 = v3717;

    // 0x1413daa02: shr r12, 0x20
    r12 = t32;

    // 0x1413daa06: shr r12, cl
    r12 = t33;

    // 0x1413daa09: xor r12, r13
    r12 = t34;

    // 0x1413daa0c: imul r12, rax
    r12 = t35;

    // 0x1413daa10: xor r12, rdi
    r12 = t36;

    // 0x1413daa1d: xor rax, r12
    rax = t37;

    // 0x1413daa2c: sete al
    rax = t38;

    // 0x1413daa2f: and eax, r14d
    rax = t39;

    // 0x1413daa32: mov rdi, rax
    rdi = v3789;

    // 0x1413daa39: mov rax, rdx
    rax = v3407;

    // 0x1413daa56: imul r11, rdi
    r11 = t40;

    // 0x1413daa5a: add rcx, r11
    rcx = t41;

    // 0x1413daa92: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2860;

    // 0x1413daa96: imul rcx, rsi
    rcx = v3843;

    // 0x1413daaa5: imul r10, rsi
    r10 = v3901;

    // 0x1413daaec: mov r13, rdi
    r13 = v3961;

    // 0x1413dab00: mov r15, rcx
    r15 = v3976;

    // 0x1413dab1e: or r14, r13
    r14 = v4062;

    // 0x1413dab21: mov r13, rdi
    r13 = v3961;

    // 0x1413dab61: or r14, rax
    r14 = v4162;

    // 0x1413dab64: mov r15, rdx
    r15 = v3811;

    // 0x1413dab67: sub r15, r14
    r15 = v4185;

    // 0x1413dab6a: imul r15, rsi
    r15 = v4187;

    // 0x1413dabff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2890;

    // 0x1413dac13: imul rax, rsi
    rax = v4462;

    // 0x1413dac17: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2875;

    // 0x1413dac5e: mov rax, r8
    rax = v4559;

    // 0x1413dac98: mov r8, rdx
    r8 = v4616;

    // 0x1413dac9f: mov r14, rdx
    r14 = v4616;

    // 0x1413daca9: mov rdi, rax
    rdi = v4566;

    // 0x1413dad49: mov r9, rsi
    r9 = v4913;

    // 0x1413dad53: mov rcx, r9
    rcx = v4961;

    // 0x1413dad5a: mov rdi, r9
    rdi = v4961;

    // 0x1413dad79: mov r9, rsi
    r9 = v4913;

    // 0x1413dad83: mov rcx, r9
    rcx = v5026;

    // 0x1413dad8a: mov rax, r9
    rax = v5026;

    // 0x1413dada8: mov r10, rsi
    r10 = v4913;

    // 0x1413dadb2: mov rcx, r10
    rcx = v5084;

    // 0x1413dadb9: mov r8, r10
    r8 = v5084;

    // 0x1413dadeb: mov rcx, rsi
    rcx = v5149;

    // 0x1413dadf2: mov r9, rsi
    r9 = v5149;

    // 0x1413dadf9: shr r9, cl
    r9 = v5164;

    // 0x1413dae43: mov r10, qword ptr [rbp - 0x30]
    r10 = v2921;

    // 0x1413dae47: sub r10, r13
    r10 = v5279;

    // 0x1413dae4a: add r13, qword ptr [rbp - 0x10]
    r13 = v2954;

    // 0x1413dae67: mov rax, qword ptr [rbp - 0x58]
    rax = v4570;

    // 0x1413dae82: mov r9, qword ptr [rbp - 0x128]
    r9 = v3915;

    // 0x1413dae89: mov rsi, r9
    rsi = v5359;

    // 0x1413daea1: mov rax, rsi
    rax = v5363;

    // 0x1413daea7: mov rcx, rax
    rcx = v5385;

    // 0x1413daec8: mov rdi, r9
    rdi = v5406;

    // 0x1413daed9: mov rax, r9
    rax = v5406;

    // 0x1413daedf: mov r15, rax
    r15 = v5437;

    // 0x1413daee8: imul r10, qword ptr [rbp - 0x38]
    r10 = v5281;

    // 0x1413daef1: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2875;

    // 0x1413daf0f: mov rax, qword ptr [rbp - 0xc0]
    rax = v2988;

    // 0x1413daf23: mov r12, rax
    r12 = v5500;

    // 0x1413daf26: mov rax, qword ptr [rbp - 0xb8]
    rax = v3961;

    // 0x1413daf2f: mov r10, rdi
    r10 = v5524;

    // 0x1413daf3b: mov r9, rax
    r9 = v5522;

    // 0x1413daf6e: mov rcx, r12
    rcx = v5520;

    // 0x1413daf77: mov r10, rcx
    r10 = v5635;

    // 0x1413daf87: mov rsi, r9
    rsi = v5547;

    // 0x1413dafb2: mov rsi, r15
    rsi = v5564;

    // 0x1413dafc3: mov r9, r12
    r9 = v5520;

    // 0x1413dafec: mov rcx, r8
    rcx = v5626;

    // 0x1413daffd: mov rax, r9
    rax = v5791;

    // 0x1413db000: mov rbx, r9
    rbx = v5791;

    // 0x1413db088: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3961;

    // 0x1413db0df: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5635;

    // 0x1413db12f: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2988;

    // 0x1413db136: mov rax, r15
    rax = v6325;

    // 0x1413db1c9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6049;

    // 0x1413db1d0: or rsi, rax
    rsi = v6560;

    // 0x1413db1dd: mov rdx, rsi
    rdx = v6567;

    // 0x1413db1e7: mov rcx, rdx
    rcx = v6585;

    // 0x1413db1ee: mov rdi, rdx
    rdi = v6585;

    // 0x1413db1ff: mov r8, rdi
    r8 = v6621;

    // 0x1413db20c: mov rdx, rsi
    rdx = v6567;

    // 0x1413db20f: mov rdi, rsi
    rdi = v6567;

    // 0x1413db219: mov rcx, rdx
    rcx = v6640;

    // 0x1413db220: mov rsi, rdx
    rsi = v6640;

    // 0x1413db234: mov r9, r8
    r9 = v6625;

    // 0x1413db24e: mov rsi, rdi
    rsi = v6631;

    // 0x1413db251: mov r8, rdi
    r8 = v6631;

    // 0x1413db25f: mov rcx, rsi
    rcx = v6722;

    // 0x1413db266: mov rdi, rsi
    rdi = v6722;

    // 0x1413db26d: shr rdi, cl
    rdi = v6737;

    // 0x1413db2a0: mov rsi, r8
    rsi = v6702;

    // 0x1413db2aa: mov rcx, rsi
    rcx = v6816;

    // 0x1413db2b1: mov rdi, rsi
    rdi = v6816;

    // 0x1413db2dc: mov rdi, rcx
    rdi = v6877;

    // 0x1413db2e3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3029;

    // 0x1413db2f5: mov rsi, rdx
    rsi = v6897;

    // 0x1413db30b: mov r14, qword ptr [rbp - 0x78]
    r14 = v3042;

    // 0x1413db30f: mov rdx, r14
    rdx = v6945;

    // 0x1413db31c: and rdx, r12
    rdx = t42;

    // 0x1413db328: mov r8, rsi
    r8 = v6918;

    // 0x1413db32f: mov rdi, rsi
    rdi = v6918;

    // 0x1413db332: mov r10, rsi
    r10 = v6918;

    // 0x1413db352: mov r9, qword ptr [rbp - 0x28]
    r9 = v5635;

    // 0x1413db381: mov r9, r10
    r9 = v6985;

    // 0x1413db3f0: or rcx, rax
    rcx = v7261;

    // 0x1413db3f3: mov rax, rcx
    rax = v7268;

    // 0x1413db3f9: mul rdx
    rax = t43;
    rdx = t44;

    // 0x1413db3fc: mov r9, rax
    r9 = v7284;

    // 0x1413db3ff: mov r8, rdx
    r8 = v7285;

    // 0x1413db402: mov rdx, r14
    rdx = v6945;

    // 0x1413db405: shr rdx, 0x25
    rdx = t45;

    // 0x1413db409: mov rax, rcx
    rax = v7268;

    // 0x1413db40c: mul rdx
    rax = t46;
    rdx = t47;

    // 0x1413db40f: mov r10, rax
    r10 = v7304;

    // 0x1413db412: mov r11, rdx
    r11 = v7305;

    // 0x1413db419: mov rax, rcx
    rax = v7313;

    // 0x1413db41c: mul r14
    rax = t48;
    rdx = t49;

    // 0x1413db41f: add rax, r10
    rax = t50;

    // 0x1413db422: adc rdx, r11
    rdx = t51;

    // 0x1413db42a: shl rax, 0x25
    rax = t52;

    // 0x1413db42e: add rax, r9
    rax = t53;

    // 0x1413db431: adc rdx, r8
    rdx = t54;

    // 0x1413db434: mov ebx, eax
    rbx = t55;

    // 0x1413db436: and ebx, r13d
    rbx = t56;

    // 0x1413db439: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3014;

    // 0x1413db440: lea r10d, [rcx + rax]
    r10 = t57;

    // 0x1413db444: and r10d, r13d
    r10 = t58;

    // 0x1413db447: mov rsi, rcx
    rsi = v7384;

    // 0x1413db44a: mov r9, rcx
    r9 = v7384;

    // 0x1413db44d: shr rsi, 0x1f
    rsi = t59;

    // 0x1413db451: mov r8, rax
    r8 = v7357;

    // 0x1413db454: shr r8, 0x1f
    r8 = t60;

    // 0x1413db458: mov edi, r8d
    rdi = t61;

    // 0x1413db45b: and edi, r13d
    rdi = t62;

    // 0x1413db463: seta cl
    rcx = t63;

    // 0x1413db466: add esi, ecx
    rsi = t64;

    // 0x1413db468: add r8d, esi
    r8 = t65;

    // 0x1413db46b: mov ebx, r8d
    rbx = t65;

    // 0x1413db46e: shl r8, 0x1f
    r8 = t66;

    // 0x1413db472: or r10, r8
    r10 = t67;

    // 0x1413db47c: shr rax, 0x3e
    rax = t68;

    // 0x1413db480: lea eax, [rax + rdx*4]
    rax = t69;

    // 0x1413db483: shr r9, 0x3e
    r9 = t70;

    // 0x1413db487: add al, r9b
    rax = t71;

    // 0x1413db48a: and ebx, r13d
    rbx = t72;

    // 0x1413db48f: seta dl
    rdx = t73;

    // 0x1413db498: sete bl
    rbx = t74;

    // 0x1413db49b: and cl, bl
    rcx = t75;

    // 0x1413db49d: or cl, dl
    rcx = t76;

    // 0x1413db49f: add cl, al
    rcx = t77;

    // 0x1413db4a1: movzx eax, cl
    rax = t78;

    // 0x1413db4a4: shl rax, 0x3e
    rax = t79;

    // 0x1413db4a8: mov rcx, r10
    rcx = v7472;

    // 0x1413db4ab: and rcx, r15
    rcx = t80;

    // 0x1413db4ae: or rcx, rax
    rcx = t81;

    // 0x1413db4b1: mov rsi, rcx
    rsi = v7584;

    // 0x1413db4b4: mov rdi, rcx
    rdi = v7584;

    // 0x1413db4be: shr rsi, 0x25
    rsi = t82;

    // 0x1413db4c9: mov rax, rsi
    rax = v7606;

    // 0x1413db4d6: mul rcx
    rax = t83;
    rdx = t84;

    // 0x1413db4d9: mov rcx, rax
    rcx = v7628;

    // 0x1413db4dc: imul rsi, rsi, 0x365
    rsi = t85;

    // 0x1413db4e3: add rsi, rdx
    rsi = t86;

    // 0x1413db4e6: mov rax, rdi
    rax = v7593;

    // 0x1413db4e9: and rax, r12
    rax = t87;

    // 0x1413db4f3: mov rdi, rax
    rdi = v7649;

    // 0x1413db4f6: shl rdi, 0xa
    rdi = t88;

    // 0x1413db4fa: sub rdi, rax
    rdi = t89;

    // 0x1413db507: mul rdx
    rax = t90;
    rdx = t91;

    // 0x1413db50a: add rdx, rdi
    rdx = t92;

    // 0x1413db50d: add rax, rcx
    rax = t93;

    // 0x1413db510: adc rdx, rsi
    rdx = t94;

    // 0x1413db513: mov ecx, eax
    rcx = t95;

    // 0x1413db515: and ecx, r13d
    rcx = t96;

    // 0x1413db51e: add r14d, eax
    r14 = t97;

    // 0x1413db521: mov esi, r14d
    rsi = t97;

    // 0x1413db524: and esi, r13d
    rsi = t98;

    // 0x1413db527: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2988;

    // 0x1413db52e: and r14d, edi
    r14 = t99;

    // 0x1413db531: add r14d, r14d
    r14 = t100;

    // 0x1413db534: mov r8, qword ptr [rbp - 0x178]
    r8 = v5524;

    // 0x1413db53b: lea r12d, [r8 + rax]
    r12 = t101;

    // 0x1413db53f: add r12d, 0x507842bf
    r12 = t102;

    // 0x1413db546: sub r12d, r14d
    r12 = t103;

    // 0x1413db549: and r12d, r13d
    r12 = t104;

    // 0x1413db54c: mov r10, rax
    r10 = v7699;

    // 0x1413db54f: shr r10, 0x1f
    r10 = t105;

    // 0x1413db553: mov ebx, r10d
    rbx = t106;

    // 0x1413db556: and ebx, r13d
    rbx = t107;

    // 0x1413db559: lea r9d, [rax + rdi]
    r9 = t108;

    // 0x1413db55d: add r9d, 0x507842bf
    r9 = t109;

    // 0x1413db564: mov edi, r9d
    rdi = t109;

    // 0x1413db567: and edi, r13d
    rdi = t110;

    // 0x1413db56f: seta r8b
    r8 = t111;

    // 0x1413db573: mov r11d, r8d
    r11 = t112;

    // 0x1413db576: mov r8d, esi
    r8 = t98;

    // 0x1413db579: shr r8d, 0x1e
    r8 = t113;

    // 0x1413db57f: adc r10d, 0
    r10 = t114;

    // 0x1413db588: lea esi, [r10 + rcx]
    rsi = t115;

    // 0x1413db58c: lea ecx, [r8 + rsi*2]
    rcx = t116;

    // 0x1413db590: and ecx, dword ptr [rbp - 0xb0]
    rcx = t117;

    // 0x1413db596: sub r9d, r14d
    r9 = t118;

    // 0x1413db59f: and esi, r8d
    rsi = t119;

    // 0x1413db5a2: mov r15d, esi
    r15 = t119;

    // 0x1413db5a5: and r9d, r8d
    r9 = t120;

    // 0x1413db5b4: seta sil
    rsi = t121;

    // 0x1413db5be: seta r13b
    r13 = t122;

    // 0x1413db5c2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5746;

    // 0x1413db5c6: lea r8d, [r10 + rdi]
    r8 = t123;

    // 0x1413db5ca: add r8d, 0x4970fbd3
    r8 = t124;

    // 0x1413db5d1: add r8d, r11d
    r8 = t125;

    // 0x1413db5d4: add r8d, esi
    r8 = t126;

    // 0x1413db5d7: sub r8d, r13d
    r8 = t127;

    // 0x1413db5da: sub r8d, ecx
    r8 = t128;

    // 0x1413db5dd: mov r9d, r8d
    r9 = t128;

    // 0x1413db5e0: shl r8, 0x1f
    r8 = t129;

    // 0x1413db5e4: or r12, r8
    r12 = t130;

    // 0x1413db5f2: and r9d, r14d
    r9 = t131;

    // 0x1413db5f8: seta dil
    rdi = t132;

    // 0x1413db600: mov rax, qword ptr [rbp - 0x28]
    rax = v5635;

    // 0x1413db604: add r10d, eax
    r10 = t133;

    // 0x1413db607: add r10d, r11d
    r10 = t134;

    // 0x1413db610: add r10d, r8d
    r10 = t135;

    // 0x1413db617: mov ebx, r10d
    rbx = t135;

    // 0x1413db61a: and ebx, r14d
    rbx = t136;

    // 0x1413db620: seta r8b
    r8 = t137;

    // 0x1413db624: add eax, r11d
    rax = t138;

    // 0x1413db62c: sete r14b
    r14 = t139;

    // 0x1413db630: shr r15d, 0x1e
    r15 = t140;

    // 0x1413db636: lea eax, [rdx + rdi]
    rax = t141;

    // 0x1413db640: lea r10d, [rax + rax]
    r10 = t142;

    // 0x1413db644: or r15b, r10b
    r15 = t143;

    // 0x1413db647: and r15b, byte ptr [rbp - 0x98]
    r15 = t144;

    // 0x1413db655: mov r10d, esi
    r10 = t145;

    // 0x1413db658: sub r10d, dword ptr [rbp - 0xd0]
    r10 = t145;

    // 0x1413db65f: and r11b, r14b
    r11 = t146;

    // 0x1413db662: or r11b, r8b
    r11 = t147;

    // 0x1413db673: sete r8b
    r8 = t148;

    // 0x1413db677: and sil, r8b
    rsi = t149;

    // 0x1413db67a: add ecx, r13d
    rcx = t150;

    // 0x1413db67d: mov r14, qword ptr [rbp - 0x60]
    r14 = v8103;

    // 0x1413db681: sub r14d, ecx
    r14 = t151;

    // 0x1413db688: neg ecx
    rcx = t152;

    // 0x1413db68a: mov r8d, r14d
    r8 = t151;

    // 0x1413db692: and r8d, eax
    r8 = t153;

    // 0x1413db698: seta dil
    rdi = t154;

    // 0x1413db69c: or dil, sil
    rdi = t155;

    // 0x1413db6a2: seta bl
    rbx = t156;

    // 0x1413db6a5: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4566;

    // 0x1413db6b6: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4484;

    // 0x1413db6c7: sete cl
    rcx = t157;

    // 0x1413db6d3: and r13b, cl
    r13 = t158;

    // 0x1413db6d6: or r13b, bl
    r13 = t159;

    // 0x1413db6e9: movzx eax, dl
    rax = t160;

    // 0x1413db6ec: shl rax, 0x3e
    rax = t161;

    // 0x1413db6fa: and r12, rdx
    r12 = t162;

    // 0x1413db6fd: or r12, rax
    r12 = t163;

    // 0x1413db70a: mov rdx, r12
    rdx = v8459;

    // 0x1413db70d: xor rdx, rax
    rdx = t164;

    // 0x1413db710: imul rdx, rax
    rdx = t165;

    // 0x1413db714: mov rcx, rdx
    rcx = v8477;

    // 0x1413db717: shr rcx, 0x3c
    rcx = t166;

    // 0x1413db71b: mov r10, rdx
    r10 = v8477;

    // 0x1413db71e: shr r10, 0x20
    r10 = t167;

    // 0x1413db722: shr r10, cl
    r10 = t168;

    // 0x1413db72f: mov rdi, r12
    rdi = v8459;

    // 0x1413db732: xor rdi, rsi
    rdi = t169;

    // 0x1413db735: imul rdi, rsi
    rdi = t170;

    // 0x1413db739: mov rcx, rdi
    rcx = v8517;

    // 0x1413db73c: shr rcx, 0x3c
    rcx = t171;

    // 0x1413db740: mov r8, rdi
    r8 = v8517;

    // 0x1413db743: shr r8, 0x20
    r8 = t172;

    // 0x1413db747: shr r8, cl
    r8 = t173;

    // 0x1413db74a: xor r10, rdx
    r10 = t174;

    // 0x1413db74d: imul r10, rax
    r10 = t175;

    // 0x1413db751: xor r8, rdi
    r8 = t176;

    // 0x1413db754: imul r8, rsi
    r8 = t177;

    // 0x1413db758: xor r8, r10
    r8 = t178;

    // 0x1413db765: xor rdx, r8
    rdx = t179;

    // 0x1413db776: mov rsi, r12
    rsi = v8459;

    // 0x1413db779: xor rsi, rax
    rsi = t180;

    // 0x1413db77c: imul rsi, rax
    rsi = t181;

    // 0x1413db780: mov rcx, rsi
    rcx = v8606;

    // 0x1413db783: shr rcx, 0x3c
    rcx = t182;

    // 0x1413db787: mov rdi, rsi
    rdi = v8606;

    // 0x1413db78a: shr rdi, 0x20
    rdi = t183;

    // 0x1413db78e: shr rdi, cl
    rdi = t184;

    // 0x1413db791: xor rdi, rsi
    rdi = t185;

    // 0x1413db794: imul rdi, rax
    rdi = t186;

    // 0x1413db79f: xor rdi, r10
    rdi = t187;

    // 0x1413db7ac: xor rcx, rdi
    rcx = t188;

    // 0x1413db7b1: or rcx, rdx
    rcx = t189;

    // 0x1413db7b4: sete al
    rax = t190;

    // 0x1413db7c1: xor r12, rdx
    r12 = t191;

    // 0x1413db7c4: imul r12, rdx
    r12 = t192;

    // 0x1413db7c8: mov rcx, r12
    rcx = v8698;

    // 0x1413db7cb: shr rcx, 0x3c
    rcx = t193;

    // 0x1413db7cf: mov rdi, r12
    rdi = v8698;

    // 0x1413db7d2: shr rdi, 0x20
    rdi = t194;

    // 0x1413db7d6: shr rdi, cl
    rdi = t195;

    // 0x1413db7d9: xor rdi, r12
    rdi = t196;

    // 0x1413db7dc: imul rdi, rdx
    rdi = t197;

    // 0x1413db7e0: xor rdi, r10
    rdi = t198;

    // 0x1413db7f0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5289;

    // 0x1413db7f4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5460;

    // 0x1413db807: sete cl
    rcx = t199;

    // 0x1413db80a: and ecx, eax
    rcx = t200;

    // 0x1413db80c: mov rax, qword ptr [rbp - 0x88]
    rax = v5340;

    // 0x1413db813: imul rax, rcx
    rax = t201;

    // 0x1413db817: mov r12, rcx
    r12 = v8777;

    // 0x1413db81a: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6930;

    // 0x1413db821: sub rax, rcx
    rax = v8786;

    // 0x1413db824: mov rdx, rax
    rdx = v8794;

    // 0x1413db827: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5479;

    // 0x1413db82e: mov rax, qword ptr [rbp - 0xe8]
    rax = v5310;

    // 0x1413db838: add rax, rcx
    rax = v8808;

    // 0x1413db83b: mov rcx, rax
    rcx = v8816;

    // 0x1413db84b: mov r13, qword ptr [rbp - 0x40]
    r13 = v3789;

    // 0x1413db84f: imul rdx, r13
    rdx = t202;

    // 0x1413db853: add rax, rdx
    rax = t203;

    // 0x1413db860: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2805;

    // 0x1413db874: mov r8, qword ptr [rbp - 0x38]
    r8 = v2860;

    // 0x1413db878: imul rax, r8
    rax = v8842;

    // 0x1413db887: mov r10, qword ptr [rbp - 0x58]
    r10 = v4570;

    // 0x1413db88b: mov rcx, r10
    rcx = v8890;

    // 0x1413db88e: mov r9, qword ptr [rbp - 0x100]
    r9 = v3864;

    // 0x1413db8b2: mov rdx, r10
    rdx = v8890;

    // 0x1413db8c8: mov r15, qword ptr [rbp - 0x10]
    r15 = v6877;

    // 0x1413db8cc: mov rdx, r15
    rdx = v8951;

    // 0x1413db8d7: imul rsi, r12
    rsi = t204;

    // 0x1413db8db: sub rsi, rdx
    rsi = v8970;

    // 0x1413db8de: add rcx, rdx
    rcx = v8943;

    // 0x1413db8e1: mov r9, qword ptr [rbp - 0x120]
    r9 = v5262;

    // 0x1413db8ec: sub rcx, rax
    rcx = v8982;

    // 0x1413db8fc: imul rsi, r13
    rsi = t205;

    // 0x1413db900: add rdx, rsi
    rdx = t206;

    // 0x1413db903: add rax, qword ptr [rbp - 0x108]
    rax = v3942;

    // 0x1413db90a: imul rdx, r8
    rdx = v9018;

    // 0x1413db939: mov rdx, r15
    rdx = v8951;

    // 0x1413db940: imul rcx, r12
    rcx = t207;

    // 0x1413db944: sub rcx, rdx
    rcx = v9092;

    // 0x1413db947: add rax, rdx
    rax = v9078;

    // 0x1413db957: imul rcx, r13
    rcx = t208;

    // 0x1413db95b: add rdx, rcx
    rdx = t209;

    // 0x1413db96b: mov r14, rbx
    r14 = v8852;

    // 0x1413db982: imul rdx, r8
    rdx = v9126;

    // 0x1413db986: mov r15, r8
    r15 = v8871;

    // 0x1413db993: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3961;

    // 0x1413db99a: mov r8, r10
    r8 = v9171;

    // 0x1413db99d: xor r8, rdi
    r8 = v9169;

    // 0x1413db9a4: mov rcx, r8
    rcx = v9182;

    // 0x1413db9ab: mov rax, r8
    rax = v9182;

    // 0x1413db9ca: mov rsi, r10
    rsi = v9171;

    // 0x1413db9cd: xor rsi, rdx
    rsi = v9233;

    // 0x1413db9d4: mov rcx, rsi
    rcx = v9244;

    // 0x1413db9db: mov rdi, rsi
    rdi = v9244;

    // 0x1413dba06: mov rdi, r10
    rdi = v9171;

    // 0x1413dba09: xor rdi, rdx
    rdi = v9300;

    // 0x1413dba10: mov rcx, rdi
    rcx = v9311;

    // 0x1413dba17: mov r8, rdi
    r8 = v9311;

    // 0x1413dba52: mov rbx, r9
    rbx = v8990;

    // 0x1413dba67: mov rdi, r10
    rdi = v9171;

    // 0x1413dba6a: xor rdi, rsi
    rdi = v9412;

    // 0x1413dba71: mov rcx, rdi
    rcx = v9423;

    // 0x1413dba78: mov r8, rdi
    r8 = v9423;

    // 0x1413dbaa3: mov r8, rcx
    r8 = v9484;

    // 0x1413dbab4: mov rsi, r10
    rsi = v9171;

    // 0x1413dbab7: xor rsi, rdx
    rsi = v9504;

    // 0x1413dbabe: mov rcx, rsi
    rcx = v9515;

    // 0x1413dbac5: mov rdi, rsi
    rdi = v9515;

    // 0x1413dbaea: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6631;

    // 0x1413dbaf5: mov rcx, rdx
    rcx = v9584;

    // 0x1413dbafc: mov rsi, rdx
    rsi = v9584;

    // 0x1413dbb36: add r12, rbx
    r12 = v9650;

    // 0x1413dbb40: mov r9, r15
    r9 = v9167;

    // 0x1413dbb4a: sub rbx, r12
    rbx = v9644;

    // 0x1413dbb57: add r15, rbx
    r15 = v9700;

    // 0x1413dbb5a: imul r15, rax
    r15 = v9702;

    // 0x1413dbb5e: lea rax, [rbx + rsi]
    rax = v9624;

    // 0x1413dbb6f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3095;

    // 0x1413dbb76: xor rsi, rdx
    rsi = t210;

    // 0x1413dbb79: imul rsi, rdx
    rsi = t211;

    // 0x1413dbb7d: mov rcx, rsi
    rcx = v9735;

    // 0x1413dbb80: shr rcx, 0x3c
    rcx = t212;

    // 0x1413dbb84: mov rdi, rsi
    rdi = v9735;

    // 0x1413dbb87: shr rdi, 0x20
    rdi = t213;

    // 0x1413dbb8b: shr rdi, cl
    rdi = t214;

    // 0x1413dbb9b: xor rdi, rsi
    rdi = t215;

    // 0x1413dbb9e: imul rdi, rdx
    rdi = t216;

    // 0x1413dbba2: mov rdx, rdi
    rdx = v9781;

    // 0x1413dbbaf: mov r14, r10
    r14 = v9171;

    // 0x1413dbbb2: mov rsi, r10
    rsi = v9171;

    // 0x1413dbbb5: xor rsi, rax
    rsi = v9787;

    // 0x1413dbbbc: mov rcx, rsi
    rcx = v9800;

    // 0x1413dbbc3: mov rdi, rsi
    rdi = v9800;

    // 0x1413dbbcd: xor rdx, qword ptr [rbp - 0x118]
    rdx = t217;

    // 0x1413dbbec: mov rsi, r10
    rsi = v9171;

    // 0x1413dbbef: xor rsi, rax
    rsi = v9858;

    // 0x1413dbbf6: mov rcx, rsi
    rcx = v9869;

    // 0x1413dbbfd: mov r10, rsi
    r10 = v9869;

    // 0x1413dbc28: mov rsi, r14
    rsi = v9789;

    // 0x1413dbc2b: xor rsi, rax
    rsi = v9925;

    // 0x1413dbc32: mov rcx, rsi
    rcx = v9936;

    // 0x1413dbc39: mov r10, rsi
    r10 = v9936;

    // 0x1413dbc5a: mov rax, qword ptr [rbp - 0x10]
    rax = v6877;

    // 0x1413dbc69: mov rax, qword ptr [rbp - 0x40]
    rax = v3789;

    // 0x1413dbc6d: and eax, r9d
    rax = t218;

    // 0x1413dbc74: lea rsi, [rbx + rdx]
    rsi = v9829;

    // 0x1413dbc78: sub rsi, r15
    rsi = t219;

    // 0x1413dbc7b: sub rsi, r13
    rsi = v10039;

    // 0x1413dbc88: add r8, rsi
    r8 = t220;

    // 0x1413dbc8b: imul r8, rax
    r8 = t221;

    // 0x1413dbca0: mov rdx, r14
    rdx = v9789;

    // 0x1413dbca3: xor rdx, r11
    rdx = v10078;

    // 0x1413dbcaa: mov rcx, rdx
    rcx = v10089;

    // 0x1413dbcb1: mov rax, rdx
    rax = v10089;

    // 0x1413dbcda: mov r11, rdx
    r11 = v10160;

    // 0x1413dbce7: xor r14, rax
    r14 = v10164;

    // 0x1413dbcee: mov rcx, r14
    rcx = v10173;

    // 0x1413dbcf5: mov r10, r14
    r10 = v10173;

    // 0x1413dbd1b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8459;

    // 0x1413dbd1f: xor rdx, rax
    rdx = t222;

    // 0x1413dbd22: imul rdx, rax
    rdx = t223;

    // 0x1413dbd26: mov rcx, rdx
    rcx = v10244;

    // 0x1413dbd29: shr rcx, 0x3c
    rcx = t224;

    // 0x1413dbd2d: mov r9, rdx
    r9 = v10244;

    // 0x1413dbd30: shr r9, 0x20
    r9 = t225;

    // 0x1413dbd34: shr r9, cl
    r9 = t226;

    // 0x1413dbd41: xor r9, rdx
    r9 = t227;

    // 0x1413dbd44: imul r9, rax
    r9 = t228;

    // 0x1413dbd48: xor r9, qword ptr [rbp - 0xd0]
    r9 = t229;

    // 0x1413dbd4f: add rbx, r10
    rbx = v10273;

    // 0x1413dbd55: sub rbx, r13
    rbx = v10317;

    // 0x1413dbd58: sub rbx, r8
    rbx = t230;

    // 0x1413dbd5b: mov rax, qword ptr [rbp - 0x68]
    rax = v2805;

    // 0x1413dbd7e: add rax, rbx
    rax = t231;

    // 0x1413dbd85: sub rsi, r8
    rsi = t232;

    // 0x1413dbd88: sub rsi, rax
    rsi = v10389;

    // 0x1413dbd95: add rcx, r9
    rcx = t233;

    // 0x1413dbd98: add rcx, rsi
    rcx = t234;

    // 0x1413dbd9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10019;

    // 0x1413dbd9f: and edx, dword ptr [rbp - 0x70]
    rdx = t235;

    // 0x1413dbda2: mov rsi, rdx
    rsi = v10426;

    // 0x1413dbda9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9379;

    // 0x1413dbdad: add rdx, qword ptr [rbp - 0x150]
    rdx = v2792;

    // 0x1413dbdb4: add rdx, r12
    rdx = v10448;

    // 0x1413dbdba: add rdx, r13
    rdx = v10464;

    // 0x1413dbdbd: add rdx, r8
    rdx = t236;

    // 0x1413dbdc0: add rdx, rax
    rdx = v10480;

    // 0x1413dbdc3: imul rcx, rsi
    rcx = t237;

    // 0x1413dbdd1: add rdx, rax
    rdx = t238;

    // 0x1413dbdd4: add rdx, rcx
    rdx = t239;

    // 0x1413dbde8: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v2962;

    // 0x1413dbdef: imul rax, r13
    rax = t240;

    // 0x1413dbdfa: mov r15, qword ptr [rbp - 0x120]
    r15 = v5262;

    // 0x1413dbe01: or r15, qword ptr [rbp - 0x30]
    r15 = v9484;

    // 0x1413dbe17: mov rax, r15
    rax = v10575;

    // 0x1413dbe29: imul r10, r13
    r10 = t241;

    // 0x1413dbe2d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9038;

    // 0x1413dbe64: mov r8, rsi
    r8 = v10604;

    // 0x1413dbe6b: mov rdi, rsi
    rdi = v10604;

    // 0x1413dbe6e: mov rdx, rsi
    rdx = v10604;

    // 0x1413dbeac: mov r14, rdx
    r14 = v10674;

    // 0x1413dbeaf: mov rcx, rdx
    rcx = v10674;

    // 0x1413dbf1e: add r10, r15
    r10 = v10600;

    // 0x1413dbf21: add r9, r10
    r9 = t242;

    // 0x1413dbf24: add r9, rax
    r9 = t243;

    // 0x1413dbf31: mov r11, qword ptr [rbp - 0x20]
    r11 = v6631;

    // 0x1413dbf35: mov rax, r11
    rax = v10969;

    // 0x1413dbf3f: mov rcx, rax
    rcx = v10980;

    // 0x1413dbf46: mov rdi, rax
    rdi = v10980;

    // 0x1413dbf5d: mov rax, r11
    rax = v10969;

    // 0x1413dbf67: mov rcx, rax
    rcx = v11027;

    // 0x1413dbf6a: mov r11, rax
    r11 = v11027;

    // 0x1413dbfa0: mov rcx, rax
    rcx = v11089;

    // 0x1413dbfb8: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v5363;

    // 0x1413dbfc6: mov r14, qword ptr [rbp - 0x128]
    r14 = v3915;

    // 0x1413dbfdb: mov rdi, r9
    rdi = v10959;

    // 0x1413dbfde: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9674;

    // 0x1413dbfe2: imul rdi, rbx
    rdi = v11154;

    // 0x1413dbfe6: sub r10, rdi
    r10 = t244;

    // 0x1413dbff7: add r14, r10
    r14 = t245;

    // 0x1413dbfff: sub r9, rdi
    r9 = t246;

    // 0x1413dc002: sub r9, r14
    r9 = v11188;

    // 0x1413dc00f: imul r13, rax
    r13 = t247;

    // 0x1413dc013: sub r15, rdi
    r15 = t248;

    // 0x1413dc016: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8459;

    // 0x1413dc01a: mov rax, rdx
    rax = v11218;

    // 0x1413dc01d: xor rax, r8
    rax = t249;

    // 0x1413dc020: imul rax, r8
    rax = t250;

    // 0x1413dc024: mov rcx, rax
    rcx = v11229;

    // 0x1413dc027: shr rcx, 0x3c
    rcx = t251;

    // 0x1413dc02b: mov r11, rax
    r11 = v11229;

    // 0x1413dc02e: shr r11, 0x20
    r11 = t252;

    // 0x1413dc032: shr r11, cl
    r11 = t253;

    // 0x1413dc035: add r15, r13
    r15 = t254;

    // 0x1413dc038: xor r11, rax
    r11 = t255;

    // 0x1413dc03b: xor rdx, rsi
    rdx = t256;

    // 0x1413dc03e: imul rdx, rsi
    rdx = t257;

    // 0x1413dc042: mov rcx, rdx
    rcx = v11280;

    // 0x1413dc045: shr rcx, 0x3c
    rcx = t258;

    // 0x1413dc049: mov rax, rdx
    rax = v11280;

    // 0x1413dc04c: shr rax, 0x20
    rax = t259;

    // 0x1413dc050: shr rax, cl
    rax = t260;

    // 0x1413dc053: imul r11, r8
    r11 = t261;

    // 0x1413dc057: xor rax, rdx
    rax = t262;

    // 0x1413dc05a: imul rax, rsi
    rax = t263;

    // 0x1413dc05e: xor rax, r11
    rax = t264;

    // 0x1413dc06b: xor rax, rcx
    rax = t265;

    // 0x1413dc078: add rax, rcx
    rax = t266;

    // 0x1413dc07b: mov rcx, r12
    rcx = v11099;

    // 0x1413dc07e: and rcx, rax
    rcx = t267;

    // 0x1413dc081: imul rcx, qword ptr [rbp - 0x180]
    rcx = t268;

    // 0x1413dc089: mov r8, qword ptr [rbp - 0x188]
    r8 = v7606;

    // 0x1413dc090: imul r8d, eax
    r8 = t269;

    // 0x1413dc094: shr rax, 0x25
    rax = t270;

    // 0x1413dc098: mov rsi, qword ptr [rbp - 0x190]
    rsi = v7472;

    // 0x1413dc09f: imul esi, eax
    rsi = t271;

    // 0x1413dc0a2: add r8d, esi
    r8 = t272;

    // 0x1413dc0a5: shl r8, 0x25
    r8 = t273;

    // 0x1413dc0a9: add r8, rcx
    r8 = t274;

    // 0x1413dc0b6: imul r8, rax
    r8 = t275;

    // 0x1413dc0ba: mov r11, qword ptr [rbp - 0x40]
    r11 = v10019;

    // 0x1413dc0be: imul r9, r11
    r9 = t276;

    // 0x1413dc0c2: sub r10, r14
    r10 = v11162;

    // 0x1413dc0c5: sub r10, r9
    r10 = t277;

    // 0x1413dc0c8: sub r15, r9
    r15 = t278;

    // 0x1413dc0cb: sub r15, r14
    r15 = v11436;

    // 0x1413dc0ce: mov r12, qword ptr [rbp - 0x28]
    r12 = v10204;

    // 0x1413dc0d6: sub r10, r15
    r10 = v11428;

    // 0x1413dc0d9: add r10, r8
    r10 = t279;

    // 0x1413dc0dc: add rdi, qword ptr [rbp - 0xe0]
    rdi = t280;

    // 0x1413dc0e3: add rdi, qword ptr [rbp - 0xd8]
    rdi = v11474;

    // 0x1413dc0ea: add rdi, r14
    rdi = v11482;

    // 0x1413dc0ed: add rdi, r9
    rdi = t281;

    // 0x1413dc0f0: add rdi, r15
    rdi = v11498;

    // 0x1413dc0f3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10426;

    // 0x1413dc0f7: imul r10, rdx
    r10 = t282;

    // 0x1413dc0fb: add rdi, r10
    rdi = t283;

    // 0x1413dc108: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8759;

    // 0x1413dc121: add rcx, qword ptr [rbp - 0x1d8]
    rcx = t284;

    // 0x1413dc128: mov rsi, rdx
    rsi = v11514;

    // 0x1413dc12b: or rsi, r12
    rsi = v11550;

    // 0x1413dc12e: mov rdx, rbx
    rdx = v11156;

    // 0x1413dc131: or rdx, r11
    rdx = t285;

    // 0x1413dc134: mov r14, qword ptr [rbp - 0x10]
    r14 = v9994;

    // 0x1413dc138: or rdx, r14
    rdx = v11561;

    // 0x1413dc13b: or rdx, rsi
    rdx = t286;

    // 0x1413dc142: mov r8, qword ptr [rbp - 0x70]
    r8 = v10557;

    // 0x1413dc146: or r8, rdx
    r8 = v11577;

    // 0x1413dc149: imul r8, rcx
    r8 = t287;

    // 0x1413dc14d: add r8, rax
    r8 = t288;

    // 0x1413dc150: mov r10, r8
    r10 = v11608;

    // 0x1413dc15d: mov r11, qword ptr [rbp - 0x68]
    r11 = v2805;

    // 0x1413dc164: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2875;

    // 0x1413dc16b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2988;

    // 0x1413dc178: mov r8, rcx
    r8 = v11641;

    // 0x1413dc188: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3766;

    // 0x1413dc18f: or r8, qword ptr [rbp - 0x1c8]
    r8 = t289;

    // 0x1413dc196: or r8, qword ptr [rbp - 0x1d0]
    r8 = t290;

    // 0x1413dc19d: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v2673;

    // 0x1413dc1a4: mov r8, qword ptr [rbp - 0x18]
    r8 = v10510;

    // 0x1413dc1b6: setne bl
    rbx = t291;

    // 0x1413dc1ce: mov r8b, byte ptr [rbp - 1]
    r8 = t292;

    // 0x1413dc1d2: or bl, r8b
    rbx = t291;

    // 0x1413dc1de: or rax, r14
    rax = v11568;

    // 0x1413dc1e1: movzx r8d, bl
    r8 = t293;

    // 0x1413dc1e8: or r8, rsi
    r8 = v11552;

    // 0x1413dc1eb: imul rcx, r8
    rcx = t294;

    // 0x1413dc1ef: add rcx, rdi
    rcx = t295;

    // 0x1413dc1f2: mov rsi, r12
    rsi = v11677;

    // 0x1413dc1fa: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v3001;

    // 0x1413dc201: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3961;

    // 0x1413dc208: sub rcx, r9
    rcx = v11813;

    // 0x1413dc20b: imul rcx, r8
    rcx = t296;

    // 0x1413dc20f: add rcx, r9
    rcx = v11825;

    // 0x1413dc221: mov r14, qword ptr [rbp - 0x148]
    r14 = v4566;

    // 0x1413dc236: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3029;

    // 0x1413dc241: lea r9, [rbx + rcx]
    r9 = v11852;

    // 0x1413dc245: mov r12, qword ptr [rbp - 0x120]
    r12 = v5262;

    // 0x1413dc24c: mov r8, r12
    r8 = v11866;

    // 0x1413dc253: sub rbx, r8
    rbx = v11852;

    // 0x1413dc256: add r10, rbx
    r10 = v11874;

    // 0x1413dc25e: sub r9, r8
    r9 = v11864;

    // 0x1413dc261: sub r9, r10
    r9 = v11894;

    // 0x1413dc26e: mov r15, qword ptr [rbp - 0x128]
    r15 = v3915;

    // 0x1413dc279: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7584;

    // 0x1413dc280: imul r13, rcx
    r13 = t297;

    // 0x1413dc28f: sub rbx, r10
    rbx = v11874;

    // 0x1413dc295: add r13, rbx
    r13 = t298;

    // 0x1413dc29c: mov r11, rcx
    r11 = v11972;

    // 0x1413dc29f: imul r11, qword ptr [rbp - 0x58]
    r11 = v11974;

    // 0x1413dc2a4: mov rbx, r15
    rbx = v11956;

    // 0x1413dc2b2: sub r13, r11
    r13 = t299;

    // 0x1413dc2b5: add r11, rbx
    r11 = v11976;

    // 0x1413dc2b8: sub r9, rbx
    r9 = v11994;

    // 0x1413dc2bb: sub r13, rbx
    r13 = v12002;

    // 0x1413dc2cc: add r8, rbx
    r8 = v12036;

    // 0x1413dc2cf: add r8, r10
    r8 = v12040;

    // 0x1413dc2dd: sub r9, rcx
    r9 = v12018;

    // 0x1413dc2e0: mov r10, r13
    r10 = v12026;

    // 0x1413dc2e3: sub r10, rcx
    r10 = v12084;

    // 0x1413dc2e6: add r8, rcx
    r8 = v12064;

    // 0x1413dc2ee: sub r10, r9
    r10 = v12086;

    // 0x1413dc2f1: add r8, r9
    r8 = v12094;

    // 0x1413dc2f4: imul r10, qword ptr [rbp - 0x38]
    r10 = t300;

    // 0x1413dc2f9: add r8, r10
    r8 = t301;

    // 0x1413dc311: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3055;

    // 0x1413dc31c: mov r10, r12
    r10 = v11866;

    // 0x1413dc32d: mov rcx, r10
    rcx = v12157;

    // 0x1413dc334: add rcx, r9
    rcx = v12151;

    // 0x1413dc34d: add r8, r10
    r8 = v12177;

    // 0x1413dc350: add rbx, r10
    rbx = v12177;

    // 0x1413dc353: mov r13, qword ptr [rbp - 0x30]
    r13 = v9484;

    // 0x1413dc35b: add rcx, r8
    rcx = v12209;

    // 0x1413dc35e: sub rbx, r8
    rbx = v12199;

    // 0x1413dc365: add rbx, rcx
    rbx = v12213;

    // 0x1413dc37d: mov r9, r12
    r9 = v11866;

    // 0x1413dc380: mov r11, r12
    r11 = v11866;

    // 0x1413dc395: add rcx, r8
    rcx = v12254;

    // 0x1413dc3b4: add r10, r8
    r10 = v12282;

    // 0x1413dc3c1: mov r9, qword ptr [rbp - 0x160]
    r9 = v3068;

    // 0x1413dc3cc: add r8, r10
    r8 = v12292;

    // 0x1413dc3cf: add r10, r9
    r10 = v12292;

    // 0x1413dc3d6: mov r14, r13
    r14 = v12207;

    // 0x1413dc3d9: sub r10, r8
    r10 = v12316;

    // 0x1413dc3dc: imul r10, rdx
    r10 = t302;

    // 0x1413dc3e0: add r8, rcx
    r8 = v12272;

    // 0x1413dc3e3: add r8, r10
    r8 = t303;

    // 0x1413dc3e6: mov r13, rsi
    r13 = v11800;

    // 0x1413dc3f0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6435;

    // 0x1413dc3fb: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v5938;

    // 0x1413dc405: mov r8, qword ptr [rbp - 0x140]
    r8 = v6074;

    // 0x1413dc40c: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6280;

    // 0x1413dc433: or rdx, rcx
    rdx = v12436;

    // 0x1413dc436: mov rcx, rdx
    rcx = v12443;

    // 0x1413dc439: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8273;

    // 0x1413dc43d: shl rdx, 0x1f
    rdx = t304;

    // 0x1413dc441: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7924;

    // 0x1413dc448: or r10, rdx
    r10 = t305;

    // 0x1413dc44b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8176;

    // 0x1413dc452: add dl, r8b
    rdx = t306;

    // 0x1413dc455: add dl, byte ptr [rbp - 0xf8]
    rdx = t307;

    // 0x1413dc45b: sub dl, byte ptr [rbp - 0x98]
    rdx = t307;

    // 0x1413dc461: sub dl, byte ptr [rbp - 0x78]
    rdx = t308;

    // 0x1413dc464: mov rbx, rdx
    rbx = v12496;

    // 0x1413dc467: and r10, r9
    r10 = t309;

    // 0x1413dc46a: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3081;

    // 0x1413dc471: sub rdx, rcx
    rdx = t310;

    // 0x1413dc478: add rcx, rax
    rcx = v12450;

    // 0x1413dc47b: mov r8, rcx
    r8 = v12527;

    // 0x1413dc47e: movzx ecx, bl
    rcx = t311;

    // 0x1413dc481: shl rcx, 0x3e
    rcx = t312;

    // 0x1413dc485: sub r10, r8
    r10 = t313;

    // 0x1413dc488: add r10, rcx
    r10 = t314;

    // 0x1413dc48b: mov rcx, rdx
    rcx = v12515;

    // 0x1413dc48e: sub rcx, rax
    rcx = v12564;

    // 0x1413dc491: mov r12, qword ptr [rbp - 0x40]
    r12 = v10019;

    // 0x1413dc495: imul r10, r12
    r10 = t315;

    // 0x1413dc499: add r8, r10
    r8 = t316;

    // 0x1413dc49c: sub rcx, r10
    rcx = t317;

    // 0x1413dc49f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11552;

    // 0x1413dc4a3: imul rcx, rsi
    rcx = t318;

    // 0x1413dc4a7: add rcx, r8
    rcx = t319;

    // 0x1413dc4bb: mov r8, qword ptr [rbp - 0x68]
    r8 = v2805;

    // 0x1413dc4fe: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3097;

    // 0x1413dc505: imul rax, rcx
    rax = t320;

    // 0x1413dc509: mov r10, qword ptr [rbp - 0x88]
    r10 = v9038;

    // 0x1413dc510: sub rcx, r10
    rcx = v12694;

    // 0x1413dc513: mov r9, r11
    r9 = v12260;

    // 0x1413dc516: mov rdx, r11
    rdx = v12260;

    // 0x1413dc51d: add r10, rdx
    r10 = v12714;

    // 0x1413dc520: sub rax, r10
    rax = v12696;

    // 0x1413dc527: add rdx, rax
    rdx = v12734;

    // 0x1413dc52a: sub rcx, rdx
    rcx = v12702;

    // 0x1413dc52d: sub r8, r10
    r8 = v12685;

    // 0x1413dc530: sub r8, rax
    r8 = v12754;

    // 0x1413dc533: mov rdx, r8
    rdx = v12762;

    // 0x1413dc536: mov r11, qword ptr [rbp - 0x58]
    r11 = v9674;

    // 0x1413dc53a: imul rdx, r11
    rdx = v12770;

    // 0x1413dc53e: sub rcx, rdx
    rcx = t321;

    // 0x1413dc541: mov rdi, rcx
    rdi = v12778;

    // 0x1413dc544: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9994;

    // 0x1413dc54f: sub r8, rdi
    r8 = v12794;

    // 0x1413dc556: sub rcx, rdi
    rcx = v12778;

    // 0x1413dc559: sub rcx, r8
    rcx = v12814;

    // 0x1413dc55c: imul rcx, rsi
    rcx = t322;

    // 0x1413dc560: add rax, r10
    rax = v12718;

    // 0x1413dc563: add rax, rdx
    rax = v12774;

    // 0x1413dc566: add rax, rdi
    rax = v12842;

    // 0x1413dc569: add rax, r8
    rax = v12850;

    // 0x1413dc56c: add rax, rcx
    rax = t323;

    // 0x1413dc595: add rax, rdx
    rax = v12887;

    // 0x1413dc59c: sub rdx, rax
    rdx = v12897;

    // 0x1413dc5a9: add rcx, rdx
    rcx = v12921;

    // 0x1413dc5b7: mov r8, rbx
    r8 = v12788;

    // 0x1413dc5ba: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10273;

    // 0x1413dc5c1: add rsi, rdx
    rsi = v12945;

    // 0x1413dc5c4: sub rsi, rcx
    rsi = v12947;

    // 0x1413dc5c7: mov rdi, rsi
    rdi = v12955;

    // 0x1413dc5d7: add rdx, qword ptr [rbp - 0x118]
    rdx = v9829;

    // 0x1413dc5de: mov r15, qword ptr [rbp - 0x28]
    r15 = v10204;

    // 0x1413dc5e6: sub rdx, rcx
    rdx = v12975;

    // 0x1413dc5e9: sub rdx, rsi
    rdx = v12989;

    // 0x1413dc5f6: add rdi, rdx
    rdi = t324;

    // 0x1413dc5f9: add rdi, qword ptr [rbp - 0x110]
    rdi = t325;

    // 0x1413dc60e: add rdx, qword ptr [rbp - 0x150]
    rdx = v2792;

    // 0x1413dc615: add rdx, rax
    rdx = v13029;

    // 0x1413dc618: add rdx, rcx
    rdx = v13037;

    // 0x1413dc61b: add rdx, rsi
    rdx = v13045;

    // 0x1413dc62b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10426;

    // 0x1413dc62f: imul rdi, rbx
    rdi = t326;

    // 0x1413dc633: add rax, rdi
    rax = t327;

    // 0x1413dc66b: add rax, r9
    rax = v13118;

    // 0x1413dc672: sub r9, rax
    r9 = v13114;

    // 0x1413dc67f: lea rdx, [r9 + rcx]
    rdx = v13140;

    // 0x1413dc683: imul rdx, r11
    rdx = v13142;

    // 0x1413dc69c: sub r9, rsi
    r9 = v13148;

    // 0x1413dc6a6: sub r9, rcx
    r9 = v13164;

    // 0x1413dc6ba: sub r9, r8
    r9 = v13184;

    // 0x1413dc6c0: imul r9, rbx
    r9 = t328;

    // 0x1413dc6c4: mov rdi, r10
    rdi = v13108;

    // 0x1413dc6c7: add rdi, qword ptr [rbp - 0x168]
    rdi = v3027;

    // 0x1413dc6ce: add rdi, rax
    rdi = v13228;

    // 0x1413dc6d4: add rdi, rsi
    rdi = v13244;

    // 0x1413dc6d7: add rdi, rcx
    rdi = v13252;

    // 0x1413dc6da: add rdi, r8
    rdi = v13260;

    // 0x1413dc6dd: add rdi, r9
    rdi = t329;

    // 0x1413dc6e0: add rdi, qword ptr [rbp - 0x18]
    rdi = t330;

    // 0x1413dc6ee: add rax, rdi
    rax = t331;

    // 0x1413dc6f1: mov r12, r13
    r12 = v12358;

    // 0x1413dc6fb: pop rbp
    rbp = v2057;

    // 0x14046be5f: mov rsp, r12
    rsp = v13302;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11520;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11616;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11792;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11829;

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
    rax = v12126;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12233;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12350;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12602;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12866;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13386;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13330;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13330;

    // 0x1401b0898: imul rdx, rax
    rdx = t332;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13460;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t333;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13460;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t334;

    // 0x1401b08aa: shr rbx, cl
    rbx = t335;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t336;

    // 0x1401b08b0: imul rbx, rax
    rbx = t337;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t338;

    // 0x1401b08c1: imul rax, rbx
    rax = t339;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t340;

    // 0x1401b08d2: xor rcx, rax
    rcx = t341;

    // 0x1401b08df: imul rax, rbx
    rax = t342;

    // 0x1401b08ed: xor r8, rax
    r8 = t343;

    // 0x1401b08fa: imul rax, rbx
    rax = t344;

    // 0x1401b0905: sub r9, rax
    r9 = t345;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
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
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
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
    *(uint8_t*)0x7fff001fee97 = t360;
    *(uint8_t*)0x7fff001fee96 = t361;
    *(uint8_t*)0x7fff001fee95 = t362;
    *(uint8_t*)0x7fff001fee94 = t363;
    *(uint8_t*)0x7fff001fee93 = t364;
    *(uint8_t*)0x7fff001fee92 = t365;
    *(uint8_t*)0x7fff001fee91 = t366;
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
    *(uint8_t*)0x7fff001feecf = t367;
    *(uint8_t*)0x7fff001feece = t368;
    *(uint8_t*)0x7fff001feecd = t369;
    *(uint8_t*)0x7fff001feecc = t370;
    *(uint8_t*)0x7fff001feecb = t371;
    *(uint8_t*)0x7fff001feeca = t372;
    *(uint8_t*)0x7fff001feec9 = t373;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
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
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t388;
    *(uint8_t*)0x7fff001fef3e = t389;
    *(uint8_t*)0x7fff001fef3d = t390;
    *(uint8_t*)0x7fff001fef3c = t391;
    *(uint8_t*)0x7fff001fef3b = t392;
    *(uint8_t*)0x7fff001fef3a = t393;
    *(uint8_t*)0x7fff001fef39 = t394;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t395;
    *(uint8_t*)0x7fff001fef46 = t396;
    *(uint8_t*)0x7fff001fef45 = t397;
    *(uint8_t*)0x7fff001fef44 = t398;
    *(uint8_t*)0x7fff001fef43 = t399;
    *(uint8_t*)0x7fff001fef42 = t400;
    *(uint8_t*)0x7fff001fef41 = t401;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t409;
    *(uint8_t*)0x7fff001fef96 = t410;
    *(uint8_t*)0x7fff001fef95 = t411;
    *(uint8_t*)0x7fff001fef94 = t412;
    *(uint8_t*)0x7fff001fef93 = t413;
    *(uint8_t*)0x7fff001fef92 = t414;
    *(uint8_t*)0x7fff001fef91 = t415;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t416;
    *(uint8_t*)0x7fff001fef9e = t417;
    *(uint8_t*)0x7fff001fef9d = t418;
    *(uint8_t*)0x7fff001fef9c = t419;
    *(uint8_t*)0x7fff001fef9b = t420;
    *(uint8_t*)0x7fff001fef9a = t421;
    *(uint8_t*)0x7fff001fef99 = t422;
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
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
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

    // 0x140487494: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141770bc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141770bd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413da6cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t402;
    *(uint8_t*)0x7fff001fee36 = t403;
    *(uint8_t*)0x7fff001fee35 = t404;
    *(uint8_t*)0x7fff001fee34 = t405;
    *(uint8_t*)0x7fff001fee33 = t406;
    *(uint8_t*)0x7fff001fee32 = t407;
    *(uint8_t*)0x7fff001fee31 = t408;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413da6db: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xa2;
    *(uint8_t*)0x7fff001fece6 = 0xd5;
    *(uint8_t*)0x7fff001fece5 = 0xcc;
    *(uint8_t*)0x7fff001fece4 = 0x50;
    *(uint8_t*)0x7fff001fece3 = 0x44;
    *(uint8_t*)0x7fff001fece2 = 0x76;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x1413da6fa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2809;

    // 0x1413da708: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2b81a59de42a883b;

    // 0x1413da70b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1413da71b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x2b81a59de42a883c;

    // 0x1413da724: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2860;

    // 0x1413da730: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2875;

    // 0x1413da741: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2890;

    // 0x1413da758: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2921;

    // 0x1413da775: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t430;
    *(uint8_t*)0x7fff001fec7e = t431;
    *(uint8_t*)0x7fff001fec7d = t432;
    *(uint8_t*)0x7fff001fec7c = t433;
    *(uint8_t*)0x7fff001fec7b = t434;
    *(uint8_t*)0x7fff001fec7a = t435;
    *(uint8_t*)0x7fff001fec79 = t436;
    *(uint64_t*)0x7fff001fec78 = v2962;

    // 0x1413da781: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t437;
    *(uint8_t*)0x7fff001fec5e = t438;
    *(uint8_t*)0x7fff001fec5d = t439;
    *(uint8_t*)0x7fff001fec5c = t440;
    *(uint8_t*)0x7fff001fec5b = t441;
    *(uint8_t*)0x7fff001fec5a = t442;
    *(uint8_t*)0x7fff001fec59 = t443;
    *(uint64_t*)0x7fff001fec58 = v2975;

    // 0x1413da78d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2988;

    // 0x1413da799: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t444;
    *(uint8_t*)0x7fff001fec4e = t445;
    *(uint8_t*)0x7fff001fec4d = t446;
    *(uint8_t*)0x7fff001fec4c = t447;
    *(uint8_t*)0x7fff001fec4b = t448;
    *(uint8_t*)0x7fff001fec4a = t449;
    *(uint8_t*)0x7fff001fec49 = t450;
    *(uint64_t*)0x7fff001fec48 = v3001;

    // 0x1413da7a8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t451;
    *(uint8_t*)0x7fff001fed3e = t452;
    *(uint8_t*)0x7fff001fed3d = t453;
    *(uint8_t*)0x7fff001fed3c = t454;
    *(uint8_t*)0x7fff001fed3b = t455;
    *(uint8_t*)0x7fff001fed3a = t456;
    *(uint8_t*)0x7fff001fed39 = t457;
    *(uint64_t*)0x7fff001fed38 = v3014;

    // 0x1413da7bf: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3029;

    // 0x1413da7ce: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t458;
    *(uint8_t*)0x7fff001fedbe = t459;
    *(uint8_t*)0x7fff001fedbd = t460;
    *(uint8_t*)0x7fff001fedbc = t461;
    *(uint8_t*)0x7fff001fedbb = t462;
    *(uint8_t*)0x7fff001fedba = t463;
    *(uint8_t*)0x7fff001fedb9 = t464;
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x1413da7da: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3055;

    // 0x1413da7e9: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3068;

    // 0x1413da7f8: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t465;
    *(uint8_t*)0x7fff001fec46 = t466;
    *(uint8_t*)0x7fff001fec45 = t467;
    *(uint8_t*)0x7fff001fec44 = t468;
    *(uint8_t*)0x7fff001fec43 = t469;
    *(uint8_t*)0x7fff001fec42 = t470;
    *(uint8_t*)0x7fff001fec41 = t471;
    *(uint64_t*)0x7fff001fec40 = v3081;

    // 0x1413da7ff: mov r13d, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t472;

    // 0x1413da80f: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t473;
    *(uint8_t*)0x7fff001fec3e = t474;
    *(uint8_t*)0x7fff001fec3d = t475;
    *(uint8_t*)0x7fff001fec3c = t476;
    *(uint8_t*)0x7fff001fec3b = t477;
    *(uint8_t*)0x7fff001fec3a = t478;
    *(uint8_t*)0x7fff001fec39 = t479;
    *(uint64_t*)0x7fff001fec38 = v3097;

    // 0x1413da819: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2954;

    // 0x1413da835: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v2673;

    // 0x1413da8ac: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413da8b3: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413da8c1: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413da8f2: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v3027;

    // 0x1413da97e: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t480;
    *(uint8_t*)0x7fff001fed26 = t481;
    *(uint8_t*)0x7fff001fed25 = t482;
    *(uint8_t*)0x7fff001fed24 = t483;
    *(uint8_t*)0x7fff001fed23 = t420;
    *(uint8_t*)0x7fff001fed22 = t421;
    *(uint8_t*)0x7fff001fed21 = t422;
    *(uint64_t*)0x7fff001fed20 = v3095;

    // 0x1413da9aa: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t484;
    *(uint8_t*)0x7fff001fec66 = t485;
    *(uint8_t*)0x7fff001fec65 = t486;
    *(uint8_t*)0x7fff001fec64 = t487;
    *(uint8_t*)0x7fff001fec63 = t488;
    *(uint8_t*)0x7fff001fec62 = t489;
    *(uint8_t*)0x7fff001fec61 = t490;
    *(uint64_t*)0x7fff001fec60 = v3618;

    // 0x1413da9bb: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t491;
    *(uint8_t*)0x7fff001fed1e = t492;
    *(uint8_t*)0x7fff001fed1d = t493;
    *(uint8_t*)0x7fff001fed1c = t494;
    *(uint8_t*)0x7fff001fed1b = t495;
    *(uint8_t*)0x7fff001fed1a = t496;
    *(uint8_t*)0x7fff001fed19 = t497;
    *(uint64_t*)0x7fff001fed18 = v3543;

    // 0x1413da9cf: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t498;
    *(uint8_t*)0x7fff001fec6e = t499;
    *(uint8_t*)0x7fff001fec6d = t500;
    *(uint8_t*)0x7fff001fec6c = t501;
    *(uint8_t*)0x7fff001fec6b = t502;
    *(uint8_t*)0x7fff001fec6a = t503;
    *(uint8_t*)0x7fff001fec69 = t504;
    *(uint64_t*)0x7fff001fec68 = v3667;

    // 0x1413daa20: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t505;
    *(uint8_t*)0x7fff001fec76 = t506;
    *(uint8_t*)0x7fff001fec75 = t507;
    *(uint8_t*)0x7fff001fec74 = t508;
    *(uint8_t*)0x7fff001fec73 = t509;
    *(uint8_t*)0x7fff001fec72 = t510;
    *(uint8_t*)0x7fff001fec71 = t511;
    *(uint64_t*)0x7fff001fec70 = v3766;

    // 0x1413daa2f: and eax, r14d
    *(bytes<0>*)<sym> = t512;

    // 0x1413daa35: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v3789;

    // 0x1413daa67: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xb1;
    *(uint8_t*)0x7fff001fedce = 0x9c;
    *(uint8_t*)0x7fff001fedcd = 0x10;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0x24;
    *(uint8_t*)0x7fff001fedca = 0x75;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1413daa7e: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3864;

    // 0x1413daa9e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xca;
    *(uint8_t*)0x7fff001fed0e = 0x11;
    *(uint8_t*)0x7fff001fed0d = 0x97;
    *(uint8_t*)0x7fff001fed0c = 0x50;
    *(uint8_t*)0x7fff001fed0b = 0x95;
    *(uint8_t*)0x7fff001fed0a = 0x85;
    *(uint8_t*)0x7fff001fed09 = 0xd3;
    *(uint64_t*)0x7fff001fed08 = v3915;

    // 0x1413daabd: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3942;

    // 0x1413daaef: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3961;

    // 0x1413dab0a: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dab35: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dab3e: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dab8d: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1413dab93: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x5;

    // 0x1413dab99: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413dabb9: cmp al, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413dabbf: test r9b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413dabcc: cmp r13b, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x1413dabd6: cmp dl, al
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1413dac24: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4484;

    // 0x1413dac4d: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413dac6b: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4570;

    // 0x1413dacac: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x12;
    *(uint8_t*)0x7fff001fecea = 0x8f;
    *(uint8_t*)0x7fff001fece9 = 0xc;
    *(uint64_t*)0x7fff001fece8 = v4566;

    // 0x1413dacc2: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dacca: test eax, eax
    *(bytes<0>*)<sym> = 0x70f3cf;

    // 0x1413dace8: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dacf2: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dad0b: test ecx, ecx
    *(bytes<0>*)<sym> = 0xffffffda;

    // 0x1413dae38: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5262;

    // 0x1413dae4e: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v5289;

    // 0x1413dae60: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5310;

    // 0x1413dae7b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5340;

    // 0x1413dae90: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x6;
    *(uint8_t*)0x7fff001fec92 = 0x50;
    *(uint8_t*)0x7fff001fec91 = 0x8c;
    *(uint64_t*)0x7fff001fec90 = v5363;

    // 0x1413daec1: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x10;
    *(uint8_t*)0x7fff001fec9b = 0x95;
    *(uint8_t*)0x7fff001fec9a = 0x85;
    *(uint8_t*)0x7fff001fec99 = 0xd3;
    *(uint64_t*)0x7fff001fec98 = v5406;

    // 0x1413daeed: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5460;

    // 0x1413daf02: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5479;

    // 0x1413daf1b: mov dword ptr [rbp - 0xa0], edi
    *(uint32_t*)0x7fff001fed90 = 0x400;

    // 0x1413daf32: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v5524;

    // 0x1413daf7a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5635;

    // 0x1413daf81: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0xc000;

    // 0x1413daf90: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413daf9a: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v5703;

    // 0x1413dafa8: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1413dafae: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5746;

    // 0x1413dafbc: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x255c0ea;

    // 0x1413dafd9: cmp dword ptr [rbp - 0xa0], r12d
    *(bytes<0>*)<sym> = 0xad31fc57;

    // 0x1413dafe9: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xad31f857;

    // 0x1413daff3: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1413db007: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5874;

    // 0x1413db037: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x52;
    *(uint8_t*)0x7fff001fec82 = 0xce;
    *(uint8_t*)0x7fff001fec81 = 0x7;
    *(uint64_t*)0x7fff001fec80 = v5938;

    // 0x1413db040: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db052: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x49;
    *(uint8_t*)0x7fff001fedee = 0x6f;
    *(uint8_t*)0x7fff001feded = 0x7b;
    *(uint32_t*)0x7fff001fedec = 0x496f7bd3;

    // 0x1413db074: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6049;

    // 0x1413db081: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6074;

    // 0x1413db0a5: cmp dword ptr [rbp - 0x10], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db0ba: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1413db0bd: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3f8fec4d;

    // 0x1413db0d5: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xbf8fec4d;

    // 0x1413db0ef: cmp dword ptr [rbp - 0xa8], r8d
    *(bytes<0>*)<sym> = 0xf6ff17e0;

    // 0x1413db105: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x900e820;

    // 0x1413db114: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x1f;
    *(uint8_t*)0x7fff001fec8a = 0xe0;
    *(uint8_t*)0x7fff001fec89 = 0x68;
    *(uint64_t*)0x7fff001fec88 = v6280;

    // 0x1413db12b: mov dword ptr [rbp - 0x4c], r9d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1413db13d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6329;

    // 0x1413db147: mov dword ptr [rbp - 0x48], r14d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1413db14b: cmp dword ptr [rbp - 0x10], r12d
    *(bytes<0>*)<sym> = 0xf6ffd7e0;

    // 0x1413db170: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x9002820;

    // 0x1413db17c: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x18000;

    // 0x1413db189: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x28;
    *(uint64_t*)0x7fff001feda0 = v6435;

    // 0x1413db198: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x1413db1a1: mov byte ptr [rbp - 0x44], al
    *(uint8_t*)0x7fff001fedec = 0x0;

    // 0x1413db254: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6631;

    // 0x1413db27a: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v6687;

    // 0x1413db2cf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcd6dd2819ac1a125;

    // 0x1413db2df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6877;

    // 0x1413db304: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6930;

    // 0x1413db341: cmp dword ptr [rbp - 0xa0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db34c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db393: cmp dword ptr [rbp - 0xa8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db3a0: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db3b1: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db3bb: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413db434: mov ebx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1413db436: and ebx, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x1413db440: lea r10d, [rcx + rax]
    *(bytes<0>*)<sym> = t522;

    // 0x1413db444: and r10d, r13d
    *(bytes<0>*)<sym> = t523;

    // 0x1413db458: mov edi, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x1413db45b: and edi, r13d
    *(bytes<0>*)<sym> = t525;

    // 0x1413db460: cmp ebx, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x1413db466: add esi, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1413db468: add r8d, esi
    *(bytes<0>*)<sym> = t528;

    // 0x1413db475: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t529;
    *(uint8_t*)0x7fff001feca6 = t530;
    *(uint8_t*)0x7fff001feca5 = t531;
    *(uint8_t*)0x7fff001feca4 = t532;
    *(uint8_t*)0x7fff001feca3 = t533;
    *(uint8_t*)0x7fff001feca2 = t534;
    *(uint8_t*)0x7fff001feca1 = t535;
    *(uint64_t*)0x7fff001feca0 = v7472;

    // 0x1413db480: lea eax, [rax + rdx*4]
    *(bytes<0>*)<sym> = t536;

    // 0x1413db48a: and ebx, r13d
    *(bytes<0>*)<sym> = t537;

    // 0x1413db48d: cmp edi, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x1413db492: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t539;

    // 0x1413db4a1: movzx eax, cl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x1413db4b7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t542;
    *(uint8_t*)0x7fff001fed96 = t543;
    *(uint8_t*)0x7fff001fed95 = t544;
    *(uint8_t*)0x7fff001fed94 = t545;
    *(uint8_t*)0x7fff001fed93 = t546;
    *(uint8_t*)0x7fff001fed92 = t547;
    *(uint8_t*)0x7fff001fed91 = t548;
    *(uint64_t*)0x7fff001fed90 = v7584;

    // 0x1413db4c2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t549;
    *(uint8_t*)0x7fff001fecae = t550;
    *(uint8_t*)0x7fff001fecad = t551;
    *(uint8_t*)0x7fff001fecac = t552;
    *(uint8_t*)0x7fff001fecab = t553;
    *(uint8_t*)0x7fff001fecaa = t554;
    *(uint8_t*)0x7fff001feca9 = t555;
    *(uint64_t*)0x7fff001feca8 = v7606;

    // 0x1413db4ec: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t556;
    *(uint8_t*)0x7fff001fecb6 = t557;
    *(uint8_t*)0x7fff001fecb5 = t558;
    *(uint8_t*)0x7fff001fecb4 = t559;
    *(uint8_t*)0x7fff001fecb3 = t560;
    *(uint8_t*)0x7fff001fecb2 = t561;
    *(uint8_t*)0x7fff001fecb1 = t562;
    *(uint64_t*)0x7fff001fecb0 = v7649;

    // 0x1413db513: mov ecx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1413db515: and ecx, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x1413db51e: add r14d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x1413db524: and esi, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x1413db52e: and r14d, edi
    *(bytes<0>*)<sym> = t567;

    // 0x1413db531: add r14d, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x1413db53b: lea r12d, [r8 + rax]
    *(bytes<0>*)<sym> = t569;

    // 0x1413db53f: add r12d, 0x507842bf
    *(bytes<0>*)<sym> = t570;

    // 0x1413db546: sub r12d, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x1413db549: and r12d, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x1413db553: mov ebx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x1413db556: and ebx, r13d
    *(bytes<0>*)<sym> = t574;

    // 0x1413db559: lea r9d, [rax + rdi]
    *(bytes<0>*)<sym> = t575;

    // 0x1413db55d: add r9d, 0x507842bf
    *(bytes<0>*)<sym> = t576;

    // 0x1413db567: and edi, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x1413db56d: cmp esi, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1413db573: mov r11d, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x1413db579: shr r8d, 0x1e
    *(bytes<0>*)<sym> = t580;

    // 0x1413db57d: cmp esi, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1413db57f: adc r10d, 0
    *(bytes<0>*)<sym> = t582;

    // 0x1413db588: lea esi, [r10 + rcx]
    *(bytes<0>*)<sym> = t583;

    // 0x1413db58c: lea ecx, [r8 + rsi*2]
    *(bytes<0>*)<sym> = t584;

    // 0x1413db590: and ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t585;

    // 0x1413db596: sub r9d, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x1413db59f: and esi, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1413db5a5: and r9d, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x1413db5a8: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t589;
    *(uint8_t*)0x7fff001fed86 = t590;
    *(uint8_t*)0x7fff001fed85 = t591;
    *(uint8_t*)0x7fff001fed84 = t592;
    *(uint8_t*)0x7fff001fed83 = t593;
    *(uint8_t*)0x7fff001fed82 = t594;
    *(uint8_t*)0x7fff001fed81 = t595;
    *(uint64_t*)0x7fff001fed80 = v7924;

    // 0x1413db5b1: cmp r9d, r12d
    *(bytes<0>*)<sym> = t596;

    // 0x1413db5bb: cmp r9d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1413db5c6: lea r8d, [r10 + rdi]
    *(bytes<0>*)<sym> = t598;

    // 0x1413db5ca: add r8d, 0x4970fbd3
    *(bytes<0>*)<sym> = t599;

    // 0x1413db5d1: add r8d, r11d
    *(bytes<0>*)<sym> = t600;

    // 0x1413db5d4: add r8d, esi
    *(bytes<0>*)<sym> = t601;

    // 0x1413db5d7: sub r8d, r13d
    *(bytes<0>*)<sym> = t602;

    // 0x1413db5da: sub r8d, ecx
    *(bytes<0>*)<sym> = t603;

    // 0x1413db5f2: and r9d, r14d
    *(bytes<0>*)<sym> = t604;

    // 0x1413db5f5: cmp ebx, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x1413db5fc: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8067;

    // 0x1413db604: add r10d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x1413db607: add r10d, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x1413db610: add r10d, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x1413db613: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t609;
    *(uint8_t*)0x7fff001fedd6 = t610;
    *(uint8_t*)0x7fff001fedd5 = t611;
    *(uint8_t*)0x7fff001fedd4 = t612;
    *(uint8_t*)0x7fff001fedd3 = t613;
    *(uint8_t*)0x7fff001fedd2 = t614;
    *(uint8_t*)0x7fff001fedd1 = t615;
    *(uint64_t*)0x7fff001fedd0 = v8103;

    // 0x1413db61a: and ebx, r14d
    *(bytes<0>*)<sym> = t616;

    // 0x1413db61d: cmp r15d, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x1413db624: add eax, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x1413db627: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t619;

    // 0x1413db630: shr r15d, 0x1e
    *(bytes<0>*)<sym> = t620;

    // 0x1413db636: lea eax, [rdx + rdi]
    *(bytes<0>*)<sym> = t621;

    // 0x1413db639: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t622;
    *(uint8_t*)0x7fff001fed8e = t623;
    *(uint8_t*)0x7fff001fed8d = t624;
    *(uint8_t*)0x7fff001fed8c = t625;
    *(uint8_t*)0x7fff001fed8b = t626;
    *(uint8_t*)0x7fff001fed8a = t627;
    *(uint8_t*)0x7fff001fed89 = t628;
    *(uint64_t*)0x7fff001fed88 = v8176;

    // 0x1413db640: lea r10d, [rax + rax]
    *(bytes<0>*)<sym> = t629;

    // 0x1413db64e: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = t630;
    *(uint8_t*)0x7fff001fed9a = t631;
    *(uint8_t*)0x7fff001fed99 = t632;
    *(uint32_t*)0x7fff001fed98 = t633;

    // 0x1413db655: mov r10d, esi
    *(bytes<0>*)<sym> = t634;

    // 0x1413db665: mov dword ptr [rbp - 0xf8], r11d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = t635;

    // 0x1413db66c: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t636;

    // 0x1413db67a: add ecx, r13d
    *(bytes<0>*)<sym> = t637;

    // 0x1413db681: sub r14d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x1413db684: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t639;
    *(uint8_t*)0x7fff001fedd6 = t640;
    *(uint8_t*)0x7fff001fedd5 = t641;
    *(uint8_t*)0x7fff001fedd4 = t642;
    *(uint8_t*)0x7fff001fedd3 = t643;
    *(uint8_t*)0x7fff001fedd2 = t644;
    *(uint8_t*)0x7fff001fedd1 = t645;
    *(uint64_t*)0x7fff001fedd0 = v8273;

    // 0x1413db688: neg ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1413db692: and r8d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x1413db695: cmp r8d, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x1413db69f: cmp r8d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x1413db6bd: mov dword ptr [rax + r8], esi
    *(uint8_t*)0x7fff001fed03 = 0x12;
    *(uint8_t*)0x7fff001fed02 = 0x8f;
    *(uint8_t*)0x7fff001fed01 = 0xc;
    *(uint8_t*)0x7fff001fed00 = 0x31;
    *(uint32_t*)0x7fff001fed00 = 0x128f0c31;

    // 0x1413db6c1: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t650;

    // 0x1413db6d9: mov dword ptr [rbp - 0x78], r13d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t651;

    // 0x1413db6e9: movzx eax, dl
    *(bytes<0>*)<sym> = t652;

    // 0x1413db772: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t653;
    *(uint8_t*)0x7fff001fedb6 = t654;
    *(uint8_t*)0x7fff001fedb5 = t655;
    *(uint8_t*)0x7fff001fedb4 = t656;
    *(uint8_t*)0x7fff001fedb3 = t657;
    *(uint8_t*)0x7fff001fedb2 = t658;
    *(uint8_t*)0x7fff001fedb1 = t659;
    *(uint64_t*)0x7fff001fedb0 = v8459;

    // 0x1413db798: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t660;
    *(uint8_t*)0x7fff001fed66 = t661;
    *(uint8_t*)0x7fff001fed65 = t662;
    *(uint8_t*)0x7fff001fed64 = t663;
    *(uint8_t*)0x7fff001fed63 = t664;
    *(uint8_t*)0x7fff001fed62 = t665;
    *(uint8_t*)0x7fff001fed61 = t666;
    *(uint64_t*)0x7fff001fed60 = v8553;

    // 0x1413db7ed: cmp rdi, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x1413db7fb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x12;
    *(uint8_t*)0x7fff001fed42 = 0x8f;
    *(uint8_t*)0x7fff001fed41 = 0xc;
    *(uint64_t*)0x7fff001fed40 = v8759;

    // 0x1413db80a: and ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1413db883: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v8863;

    // 0x1413db8d3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t669;
    *(uint8_t*)0x7fff001fedc6 = t670;
    *(uint8_t*)0x7fff001fedc5 = t671;
    *(uint8_t*)0x7fff001fedc4 = t672;
    *(uint8_t*)0x7fff001fedc3 = t673;
    *(uint8_t*)0x7fff001fedc2 = t674;
    *(uint8_t*)0x7fff001fedc1 = t675;
    *(uint64_t*)0x7fff001fedc0 = v8790;

    // 0x1413db912: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9038;

    // 0x1413db9b5: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9155;

    // 0x1413dba4e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9379;

    // 0x1413dba96: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbf360e06f4e6d5b6;

    // 0x1413dbaa6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9484;

    // 0x1413dbad9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x22;
    *(uint8_t*)0x7fff001fed36 = 0x37;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0x59;
    *(uint8_t*)0x7fff001fed33 = 0x76;
    *(uint8_t*)0x7fff001fed32 = 0x3a;
    *(uint8_t*)0x7fff001fed31 = 0x86;
    *(uint64_t*)0x7fff001fed30 = v9555;

    // 0x1413dbb14: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x44;
    *(uint8_t*)0x7fff001fed2e = 0x7e;
    *(uint8_t*)0x7fff001fed2d = 0xf9;
    *(uint8_t*)0x7fff001fed2c = 0xdb;
    *(uint8_t*)0x7fff001fed2b = 0x2e;
    *(uint8_t*)0x7fff001fed2a = 0xb9;
    *(uint8_t*)0x7fff001fed29 = 0x5d;
    *(uint64_t*)0x7fff001fed28 = v9624;

    // 0x1413dbb46: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9674;

    // 0x1413dbbd4: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t676;
    *(uint8_t*)0x7fff001fed1e = t677;
    *(uint8_t*)0x7fff001fed1d = t678;
    *(uint8_t*)0x7fff001fed1c = t679;
    *(uint8_t*)0x7fff001fed1b = t680;
    *(uint8_t*)0x7fff001fed1a = t681;
    *(uint8_t*)0x7fff001fed19 = t682;
    *(uint64_t*)0x7fff001fed18 = v9829;

    // 0x1413dbc61: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9994;

    // 0x1413dbc6d: and eax, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x1413dbc70: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t684;
    *(uint8_t*)0x7fff001fedf6 = t685;
    *(uint8_t*)0x7fff001fedf5 = t686;
    *(uint8_t*)0x7fff001fedf4 = t687;
    *(uint8_t*)0x7fff001fedf3 = t688;
    *(uint8_t*)0x7fff001fedf2 = t689;
    *(uint8_t*)0x7fff001fedf1 = t690;
    *(uint64_t*)0x7fff001fedf0 = v10019;

    // 0x1413dbcd4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfa802cb8a29f36c7;

    // 0x1413dbd06: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10204;

    // 0x1413dbd3a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xc3;
    *(uint8_t*)0x7fff001fed4e = 0x90;
    *(uint8_t*)0x7fff001fed4d = 0xcf;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0x86;
    *(uint64_t*)0x7fff001fed48 = v10273;

    // 0x1413dbd6d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t691;
    *(uint8_t*)0x7fff001fed26 = t692;
    *(uint8_t*)0x7fff001fed25 = t693;
    *(uint8_t*)0x7fff001fed24 = t694;
    *(uint8_t*)0x7fff001fed23 = t695;
    *(uint8_t*)0x7fff001fed22 = t696;
    *(uint8_t*)0x7fff001fed21 = t697;
    *(uint64_t*)0x7fff001fed20 = v10360;

    // 0x1413dbd9f: and edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t698;

    // 0x1413dbda5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t699;
    *(uint8_t*)0x7fff001fedfe = t700;
    *(uint8_t*)0x7fff001fedfd = t701;
    *(uint8_t*)0x7fff001fedfc = t702;
    *(uint8_t*)0x7fff001fedfb = t703;
    *(uint8_t*)0x7fff001fedfa = t704;
    *(uint8_t*)0x7fff001fedf9 = t705;
    *(uint64_t*)0x7fff001fedf8 = v10426;

    // 0x1413dbdd7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t706;
    *(uint8_t*)0x7fff001fee1e = t707;
    *(uint8_t*)0x7fff001fee1d = t708;
    *(uint8_t*)0x7fff001fee1c = t709;
    *(uint8_t*)0x7fff001fee1b = t710;
    *(uint8_t*)0x7fff001fee1a = t711;
    *(uint8_t*)0x7fff001fee19 = t712;
    *(uint64_t*)0x7fff001fee18 = v10510;

    // 0x1413dbdf3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t713;
    *(uint8_t*)0x7fff001fed56 = t714;
    *(uint8_t*)0x7fff001fed55 = t715;
    *(uint8_t*)0x7fff001fed54 = t716;
    *(uint8_t*)0x7fff001fed53 = t717;
    *(uint8_t*)0x7fff001fed52 = t718;
    *(uint8_t*)0x7fff001fed51 = t719;
    *(uint64_t*)0x7fff001fed50 = v10540;

    // 0x1413dbe05: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10557;

    // 0x1413dbe1e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10583;

    // 0x1413dbe7d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dbe85: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dbebe: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dbecc: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dbed6: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dbee0: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413dc090: imul r8d, eax
    *(bytes<0>*)<sym> = t720;

    // 0x1413dc09f: imul esi, eax
    *(bytes<0>*)<sym> = t721;

    // 0x1413dc0a2: add r8d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1413dc13e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t723;
    *(uint8_t*)0x7fff001fee16 = t724;
    *(uint8_t*)0x7fff001fee15 = t725;
    *(uint8_t*)0x7fff001fee14 = t726;
    *(uint8_t*)0x7fff001fee13 = t703;
    *(uint8_t*)0x7fff001fee12 = t704;
    *(uint8_t*)0x7fff001fee11 = t705;
    *(uint64_t*)0x7fff001fee10 = v11552;

    // 0x1413dc1a8: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t727;
    *(uint8_t*)0x7fff001fee46 = t728;
    *(uint8_t*)0x7fff001fee45 = t729;
    *(uint8_t*)0x7fff001fee44 = t730;
    *(uint8_t*)0x7fff001fee43 = t731;
    *(uint8_t*)0x7fff001fee42 = t732;
    *(uint8_t*)0x7fff001fee41 = t733;
    *(uint64_t*)0x7fff001fee40 = v11679;

    // 0x1413dc1ac: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t734;
    *(uint8_t*)0x7fff001fee4e = t735;
    *(uint8_t*)0x7fff001fee4d = t736;
    *(uint8_t*)0x7fff001fee4c = t737;
    *(uint8_t*)0x7fff001fee4b = t738;
    *(uint8_t*)0x7fff001fee4a = t739;
    *(uint8_t*)0x7fff001fee49 = t740;
    *(uint64_t*)0x7fff001fee48 = v11520;

    // 0x1413dc1b1: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t741;
    *(uint8_t*)0x7fff001fee76 = t742;
    *(uint8_t*)0x7fff001fee75 = t743;
    *(uint8_t*)0x7fff001fee74 = t744;
    *(uint8_t*)0x7fff001fee73 = t745;
    *(uint8_t*)0x7fff001fee72 = t746;
    *(uint8_t*)0x7fff001fee71 = t747;
    *(uint64_t*)0x7fff001fee70 = v11616;

    // 0x1413dc1e1: movzx r8d, bl
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x1413dc1f5: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t750;
    *(uint8_t*)0x7fff001fee8e = t751;
    *(uint8_t*)0x7fff001fee8d = t752;
    *(uint8_t*)0x7fff001fee8c = t753;
    *(uint8_t*)0x7fff001fee8b = t754;
    *(uint8_t*)0x7fff001fee8a = t755;
    *(uint8_t*)0x7fff001fee89 = t756;
    *(uint64_t*)0x7fff001fee88 = v11792;

    // 0x1413dc212: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t757;
    *(uint8_t*)0x7fff001fee96 = t758;
    *(uint8_t*)0x7fff001fee95 = t759;
    *(uint8_t*)0x7fff001fee94 = t760;
    *(uint8_t*)0x7fff001fee93 = t761;
    *(uint8_t*)0x7fff001fee92 = t762;
    *(uint8_t*)0x7fff001fee91 = t763;
    *(uint64_t*)0x7fff001fee90 = v11829;

    // 0x1413dc2fc: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t764;
    *(uint8_t*)0x7fff001fef36 = t765;
    *(uint8_t*)0x7fff001fef35 = t766;
    *(uint8_t*)0x7fff001fef34 = t767;
    *(uint8_t*)0x7fff001fef33 = t768;
    *(uint8_t*)0x7fff001fef32 = t769;
    *(uint8_t*)0x7fff001fef31 = t770;
    *(uint64_t*)0x7fff001fef30 = v12126;

    // 0x1413dc368: mov qword ptr [rsi + 0x108], rbx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12233;

    // 0x1413dc3e9: mov qword ptr [rsi + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = t771;
    *(uint8_t*)0x7fff001fef6e = t772;
    *(uint8_t*)0x7fff001fef6d = t773;
    *(uint8_t*)0x7fff001fef6c = t774;
    *(uint8_t*)0x7fff001fef6b = t775;
    *(uint8_t*)0x7fff001fef6a = t776;
    *(uint8_t*)0x7fff001fef69 = t777;
    *(uint64_t*)0x7fff001fef68 = v12350;

    // 0x1413dc47e: movzx ecx, bl
    *(bytes<0>*)<sym> = t778;
    *(bytes<0>*)<sym> = t779;

    // 0x1413dc4aa: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t780;
    *(uint8_t*)0x7fff001fef96 = t781;
    *(uint8_t*)0x7fff001fef95 = t782;
    *(uint8_t*)0x7fff001fef94 = t783;
    *(uint8_t*)0x7fff001fef93 = t784;
    *(uint8_t*)0x7fff001fef92 = t785;
    *(uint8_t*)0x7fff001fef91 = t786;
    *(uint64_t*)0x7fff001fef90 = v12602;

    // 0x1413dc56f: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t787;
    *(uint8_t*)0x7fff001fefb6 = t788;
    *(uint8_t*)0x7fff001fefb5 = t789;
    *(uint8_t*)0x7fff001fefb4 = t790;
    *(uint8_t*)0x7fff001fefb3 = t791;
    *(uint8_t*)0x7fff001fefb2 = t792;
    *(uint8_t*)0x7fff001fefb1 = t793;
    *(uint64_t*)0x7fff001fefb0 = v12866;

    // 0x1413dc636: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t794;
    *(uint8_t*)0x7fff001fefde = t795;
    *(uint8_t*)0x7fff001fefdd = t796;
    *(uint8_t*)0x7fff001fefdc = t797;
    *(uint8_t*)0x7fff001fefdb = t798;
    *(uint8_t*)0x7fff001fefda = t799;
    *(uint8_t*)0x7fff001fefd9 = t800;
    *(uint64_t*)0x7fff001fefd8 = v13077;

    // 0x14046be62: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x14046be67;

    // 0x14046be6f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x14046be73;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t801;
    *(uint8_t*)0x7fff001feff6 = t802;
    *(uint8_t*)0x7fff001feff5 = t803;
    *(uint8_t*)0x7fff001feff4 = t804;
    *(uint8_t*)0x7fff001feff3 = t805;
    *(uint8_t*)0x7fff001feff2 = t806;
    *(uint8_t*)0x7fff001feff1 = t807;
    *(uint64_t*)0x7fff001feff0 = v13350;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t808;
    *(uint8_t*)0x7fff001fefee = t809;
    *(uint8_t*)0x7fff001fefed = t810;
    *(uint8_t*)0x7fff001fefec = t811;
    *(uint8_t*)0x7fff001fefeb = t812;
    *(uint8_t*)0x7fff001fefea = t813;
    *(uint8_t*)0x7fff001fefe9 = t814;
    *(uint64_t*)0x7fff001fefe8 = v13382;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t815;
    *(uint8_t*)0x7fff001fefe6 = t816;
    *(uint8_t*)0x7fff001fefe5 = t817;
    *(uint8_t*)0x7fff001fefe4 = t818;
    *(uint8_t*)0x7fff001fefe3 = t819;
    *(uint8_t*)0x7fff001fefe2 = t820;
    *(uint8_t*)0x7fff001fefe1 = t821;
    *(uint64_t*)0x7fff001fefe0 = v13380;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x576313b8e4c84ac6: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t822;
    *(uint8_t*)0x380d309fc144906c = t822;

    // 0x576313b8e4c84ac8: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t823;
    *(uint8_t*)0x380d309fc144906c = t823;

    // 0x576313b8e4c84aca: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t824;
    *(uint8_t*)0x380d309fc144906c = t824;

    // 0x576313b8e4c84acc: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t825;
    *(uint8_t*)0x380d309fc144906c = t825;

    // 0x576313b8e4c84ace: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t826;
    *(uint8_t*)0x380d309fc144906c = t826;

    // 0x576313b8e4c84ad0: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t827;
    *(uint8_t*)0x380d309fc144906c = t827;

    // 0x576313b8e4c84ad2: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t828;
    *(uint8_t*)0x380d309fc144906c = t828;

    // 0x576313b8e4c84ad4: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t829;
    *(uint8_t*)0x380d309fc144906c = t829;

    // 0x576313b8e4c84ad6: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t830;
    *(uint8_t*)0x380d309fc144906c = t830;

    // 0x576313b8e4c84ad8: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t831;
    *(uint8_t*)0x380d309fc144906c = t831;

    // 0x576313b8e4c84ada: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t832;
    *(uint8_t*)0x380d309fc144906c = t832;

    // 0x576313b8e4c84adc: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t833;
    *(uint8_t*)0x380d309fc144906c = t833;

    // 0x576313b8e4c84ade: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t834;
    *(uint8_t*)0x380d309fc144906c = t834;

    // 0x576313b8e4c84ae0: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t835;
    *(uint8_t*)0x380d309fc144906c = t835;

    // 0x576313b8e4c84ae2: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t836;
    *(uint8_t*)0x380d309fc144906c = t836;

    // 0x576313b8e4c84ae4: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t837;
    *(uint8_t*)0x380d309fc144906c = t837;

    // 0x576313b8e4c84ae6: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t838;
    *(uint8_t*)0x380d309fc144906c = t838;

    // 0x576313b8e4c84ae8: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t839;
    *(uint8_t*)0x380d309fc144906c = t839;

    // 0x576313b8e4c84aea: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t840;
    *(uint8_t*)0x380d309fc144906c = t840;

    // 0x576313b8e4c84aec: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t841;
    *(uint8_t*)0x380d309fc144906c = t841;

    // 0x576313b8e4c84aee: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t842;
    *(uint8_t*)0x380d309fc144906c = t842;

    // 0x576313b8e4c84af0: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t843;
    *(uint8_t*)0x380d309fc144906c = t843;

    // 0x576313b8e4c84af2: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t844;
    *(uint8_t*)0x380d309fc144906c = t844;

    // 0x576313b8e4c84af4: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t845;
    *(uint8_t*)0x380d309fc144906c = t845;

    // 0x576313b8e4c84af6: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t846;
    *(uint8_t*)0x380d309fc144906c = t846;

    // 0x576313b8e4c84af8: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t847;
    *(uint8_t*)0x380d309fc144906c = t847;

    // 0x576313b8e4c84afa: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t848;
    *(uint8_t*)0x380d309fc144906c = t848;

    // 0x576313b8e4c84afc: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t849;
    *(uint8_t*)0x380d309fc144906c = t849;

    // 0x576313b8e4c84afe: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t850;
    *(uint8_t*)0x380d309fc144906c = t850;

    // 0x576313b8e4c84b00: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t851;
    *(uint8_t*)0x380d309fc144906c = t851;

    // 0x576313b8e4c84b02: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t852;
    *(uint8_t*)0x380d309fc144906c = t852;

    // 0x576313b8e4c84b04: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t853;
    *(uint8_t*)0x380d309fc144906c = t853;

    // 0x576313b8e4c84b06: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t854;
    *(uint8_t*)0x380d309fc144906c = t854;

    // 0x576313b8e4c84b08: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t855;
    *(uint8_t*)0x380d309fc144906c = t855;

    // 0x576313b8e4c84b0a: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t856;
    *(uint8_t*)0x380d309fc144906c = t856;

    // 0x576313b8e4c84b0c: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t857;
    *(uint8_t*)0x380d309fc144906c = t857;

    // 0x576313b8e4c84b0e: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t858;
    *(uint8_t*)0x380d309fc144906c = t858;

    // 0x576313b8e4c84b10: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t859;
    *(uint8_t*)0x380d309fc144906c = t859;

    // 0x576313b8e4c84b12: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t860;
    *(uint8_t*)0x380d309fc144906c = t860;

    // 0x576313b8e4c84b14: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t861;
    *(uint8_t*)0x380d309fc144906c = t861;

    // 0x576313b8e4c84b16: add byte ptr [rax], al
    *(uint8_t*)0x380d309fc144906c = t862;
    *(uint8_t*)0x380d309fc144906c = t862;
```
