# Devirtualized pseudocode — chain driver_1403fad81

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fad81` |
| seed | `0xf2261fdee5944986` |
| insns_emulated | `1926` |
| expected_insns | `1739` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1744 |
| raw mem_writes | 1876 |
| stmts after lifting | 3620 |
| constant-only writes before fold | 1780 |
| constant-only writes after fold  | 1780 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 1374 |
| CSE duplicate RHS avoided | 30 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4241 * v3749)
    t2 = (v4249 ^ v4247)
    t3 = (v4251 * v4247)
    t4 = (v4262 >> 0x3c)
    t5 = (v4271 >> 0x20)
    t6 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
    t7 = (v4280 ^ v4258)
    t8 = (v4295 * v4247)
    t9 = (v4310 ^ v4308)
   t10 = (v4312 * v4308)
   t11 = (v4323 >> 0x3c)
   t12 = (v4332 >> 0x20)
   t13 = (v4334 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t14 = (v4341 ^ v4319)
   t15 = (v4357 ^ v4355)
   t16 = (v4359 * v4355)
   t17 = (v4370 >> 0x3c)
   t18 = (v4379 >> 0x20)
   t19 = (v4381 >> (zext<64>(extract<7:0>(v4372)) & 0x3f))
   t20 = (v4348 * v4308)
   t21 = (v4388 ^ v4366)
   t22 = (v4399 * v4355)
   t23 = (v4406 ^ v4395)
   t24 = (v4419 ^ v4417)
   t25 = (v4421 * v4417)
   t26 = (v4432 >> 0x3c)
   t27 = (v4441 >> 0x20)
   t28 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
   t29 = (v4457 ^ v4410)
   t30 = (v4450 ^ v4428)
   t31 = (v4466 * v4417)
   t32 = (v4473 ^ v4395)
   t33 = (v4484 ^ v4477)
   t34 = (v3829 + v4495)
   t35 = (v4306 ^ v4395)
   t36 = (v4551 + v4533)
   t37 = (v4486 | v4459)
   t38 = concat(0x0, ((v4573 == 1) ? 0x1 : 0x0))
   t39 = (v4243 ^ v4577)
   t40 = (v4579 * v4577)
   t41 = (v4590 >> 0x3c)
   t42 = (v4599 >> 0x20)
   t43 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t44 = (v4608 ^ v4586)
   t45 = (v4615 * v4577)
   t46 = (v4622 ^ v4395)
   t47 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4647)
   t49 = (v4553 * v4655)
   t50 = (v4687 - v4672)
   t51 = (v4710 + v4672)
   t52 = (v4872 - v4722)
   t53 = (v4922 + v4874)
   t54 = (v5513 - v4722)
   t55 = (v5531 + v5523)
   t56 = (v5601 - v5571)
   t57 = (v5724 - v4722)
   t58 = (v5760 + v5752)
   t59 = (v5826 - v5828)
   t60 = (v5828 + v5840)
   t61 = (v4865 - v5844)
   t62 = (v5865 + v5857)
   t63 = (v5886 - v5888)
   t64 = (v5890 - v5879)
   t65 = (v5972 * v4648)
   t66 = (v5974 + v5888)
   t67 = (v5888 - v5828)
   t68 = (v5986 - v5953)
   t69 = (v5994 + v5819)
   t70 = (v5819 - v4722)
   t71 = (v6076 + v6068)
   t72 = (v6086 + v3736)
   t73 = (v6128 * v6130)
   t74 = (v6132 - v6136)
   t75 = (v6130 - v6136)
   t76 = (v6136 + v6148)
   t77 = (v6152 - v6148)
   t78 = (v6138 - v6148)
   t79 = (v6338 + v6126)
   t80 = (v6340 + 0xded6b)
   t81 = (v6385 + v5898)
   t82 = (v6405 * v4648)
   t83 = (v6407 + v6338)
   t84 = (v6397 + v6455)
   t85 = (v6478 - v6242)
   t86 = (v6488 + v6480)
   t87 = (v6500 + v6508)
   t88 = (v6531 - v6251)
   t89 = (v6541 + v6533)
   t90 = (v6553 + v6561)
   t91 = (v6752 - v6754)
   t92 = (v6764 + v6756)
   t93 = (v6780 + v6774)
   t94 = (v6820 + v6687)
   t95 = (v6845 + v6847)
   t96 = (v6857 - v6849)
   t97 = (v6867 + v6859)
   t98 = (v6893 + v6885)
   t99 = (v6903 - v6849)
  t100 = (v6935 + v6927)
  t101 = (v6973 + v6965)
  t102 = (v6983 + v3736)
  t103 = (v7025 + v7017)
  t104 = (v6407 - v7058)
  t105 = (v7068 + v7060)
  t106 = (v7090 + v7082)
  t107 = (v7114 + v7104)
  t108 = (v7136 + v7128)
  t109 = (v7158 + v7150)
  t110 = (v5978 + v7058)
  t111 = (v7220 + v7212)
  t112 = (v7222 + v6342)
  t113 = (v7290 ^ v7288)
  t114 = concat(0x0, (((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0))
  t115 = (v7355 - v7292)
  t116 = (v7365 + v7357)
  t117 = (v7367 * v7332)
  t118 = (v7292 + v7273)
  t119 = (v7379 + v7375)
  t120 = (v7395 ^ v7288)
  t121 = (v7406 + v7399)
  t122 = (v7416 ^ v7288)
  t123 = concat(0x0, ((v7447 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (0x1 & (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0)))
  t126 = zext<?>(v8137)
  t127 = zext<?>(v8140)
  t128 = (v7618 | v7453)
  t129 = (v8159 | v7716)
  t130 = (v8166 | v7835)
  t131 = (v8173 | v8141)
  t132 = (v8187 * v8180)
  t133 = (v8193 + v8189)
  t134 = (v8328 ^ v7397)
  t135 = (v8337 - v8330)
  t136 = (v8347 + v8339)
  t137 = (v8349 * v8357)
  t138 = (v8330 + v8363)
  t139 = (v8365 + v8359)
  t140 = (v8381 + v8383)
  t141 = (v8419 ^ v7397)
  t142 = (v8428 - v8421)
  t143 = (v8438 + v8430)
  t144 = (v8440 * v8357)
  t145 = (v8421 + v8363)
  t146 = (v8452 + v8448)
  t147 = (v8481 ^ v7397)
  t148 = (v8490 - v8483)
  t149 = (v8500 + v8492)
  t150 = (v8502 * v8357)
  t151 = (v8483 + v8363)
  t152 = (v8514 + v8510)
  t153 = zext<?>(v8530)
  t154 = zext<?>(v8533)
  t155 = zext<?>(v8541)
  t156 = (v8559 ^ v7397)
  t157 = (v7347 - v8561)
  t158 = (v8576 + v8568)
  t159 = (v8561 + v8363)
  t160 = (v8578 * v8357)
  t161 = (v8586 + v8594)
  t162 = (v8606 ^ v7397)
  t163 = (v8628 + v8608)
  t164 = (v8657 ^ v7397)
  t165 = (v8679 - v8659)
  t166 = (v8695 + v8687)
  t167 = concat(extract<63:8>(v8687), ((v7303 == 1) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v8687), (((v7303 == 1) ? 0x1 : 0x0) | (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0)))
  t169 = zext<?>(v8715)
  t170 = (v8697 * v8716)
  t171 = (v8659 + v8272)
  t172 = (v8730 * v8233)
  t173 = (v8738 ^ v8736)
  t174 = (v8740 * v8736)
  t175 = (v8751 >> 0x3c)
  t176 = (v8760 >> 0x20)
  t177 = (v8762 >> (zext<64>(extract<7:0>(v8753)) & 0x3f))
  t178 = (v8722 + v8718)
  t179 = (v8769 ^ v8747)
  t180 = (v8784 * v8736)
  t181 = (v8799 ^ v8797)
  t182 = (v8801 * v8797)
  t183 = (v8812 >> 0x3c)
  t184 = (v8821 >> 0x20)
  t185 = (v8823 >> (zext<64>(extract<7:0>(v8814)) & 0x3f))
  t186 = (v8830 ^ v8808)
  t187 = (v8846 ^ v8844)
  t188 = (v8848 * v8844)
  t189 = (v8859 >> 0x3c)
  t190 = (v8868 >> 0x20)
  t191 = (v8870 >> (zext<64>(extract<7:0>(v8861)) & 0x3f))
  t192 = (v8837 * v8797)
  t193 = (v8877 ^ v8855)
  t194 = (v8888 * v8844)
  t195 = (v8895 ^ v8884)
  t196 = (v8908 ^ v8906)
  t197 = (v8910 * v8906)
  t198 = (v8921 >> 0x3c)
  t199 = (v8930 >> 0x20)
  t200 = (v8932 >> (zext<64>(extract<7:0>(v8923)) & 0x3f))
  t201 = (v8946 ^ v8899)
  t202 = (v8939 ^ v8917)
  t203 = (v8955 * v8906)
  t204 = (v8962 ^ v8884)
  t205 = (v8973 ^ v8966)
  t206 = (v8982 - v8383)
  t207 = (v8313 + v8984)
  t208 = (v8795 ^ v8884)
  t209 = (v9040 + v9022)
  t210 = (v8975 | v8948)
  t211 = concat(0x0, ((v9062 == 1) ? 0x1 : 0x0))
  t212 = (v8732 ^ v9066)
  t213 = (v9068 * v9066)
  t214 = (v9079 >> 0x3c)
  t215 = (v9088 >> 0x20)
  t216 = (v9090 >> (zext<64>(extract<7:0>(v9081)) & 0x3f))
  t217 = (v9097 ^ v9075)
  t218 = (v9104 * v9066)
  t219 = (v9111 ^ v8884)
  t220 = concat(0x0, ((v9130 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9136)
  t222 = (v9042 * v9144)
  t223 = zext<?>(v9165)
  t224 = concat(extract<63:8>(v9166), ((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9168)))
  t225 = (v9177 - v9161)
  t226 = zext<?>(v9188)
  t227 = (v9179 * v9189)
  t228 = (v9202 + v9161)
  t229 = (v9364 - v9214)
  t230 = (v9414 + v9366)
  t231 = (v10005 - v9214)
  t232 = (v10023 + v10015)
  t233 = zext<?>(v10037)
  t234 = concat(extract<63:8>(v10038), (extract<7:0>(v9168) & (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0)))
  t235 = (v10094 - v10064)
  t236 = zext<?>(v10105)
  t237 = (v10096 * v10106)
  t238 = (v10219 - v9214)
  t239 = (v10237 - v10119)
  t240 = (v10255 + v10247)
  t241 = (v10321 - v10323)
  t242 = (v10325 * v10333)
  t243 = (v10323 + v10335)
  t244 = (v9357 - v10339)
  t245 = (v10360 + v10352)
  t246 = (v10370 ^ v10040)
  t247 = (v10381 - v10383)
  t248 = (v10385 - v10374)
  t249 = (v10374 + v10383)
  t250 = (v10467 * v9137)
  t251 = (v10469 + v10383)
  t252 = (v10383 - v10323)
  t253 = (v10481 - v10448)
  t254 = (v10489 + v10314)
  t255 = (v10314 - v9214)
  t256 = (v10532 - v10119)
  t257 = (v10571 + v10563)
  t258 = (v10581 + v8220)
  t259 = (v10583 + v10119)
  t260 = (v10573 * v10607)
  t261 = (v10599 + v10609)
  t262 = (v10623 * v10625)
  t263 = (v10627 - v10631)
  t264 = (v10641 * v10633)
  t265 = (v10625 - v10631)
  t266 = (v10631 + v10643)
  t267 = (v10647 - v10643)
  t268 = (v10633 - v10643)
  t269 = (v10733 ^ v10372)
  t270 = (v10744 ^ v10372)
  t271 = (v10753 ^ v10372)
  t272 = (v10762 ^ v10372)
  t273 = concat(extract<63:8>(v10735), ~(extract<7:0>(v10735)))
  t274 = zext<?>(v10785)
  t275 = zext<?>(v10788)
  t276 = (v10789 | v7453)
  t277 = (v10796 | v10803)
  t278 = (v10803 | v10106)
  t279 = (v10731 * v10817)
  t280 = (v10824 + v10715)
  t281 = (v10836 + v10621)
  t282 = (v10838 + 0xded6b)
  t283 = (v10883 + v10393)
  t284 = (v10893 + v10412)
  t285 = (v10903 * v9137)
  t286 = (v10905 + v10836)
  t287 = (v10909 * v10911)
  t288 = (v10817 | v10930)
  t289 = (v10885 * v10946)
  t290 = (v10895 + v10953)
  t291 = (v10976 - v10737)
  t292 = (v10986 + v10978)
  t293 = (v10996 + v10737)
  t294 = (v10988 * v10810)
  t295 = (v10998 + v11006)
  t296 = (v11029 - v10746)
  t297 = (v11039 + v11031)
  t298 = (v11049 + v10746)
  t299 = (v11041 * v10946)
  t300 = (v11051 + v11059)
  t301 = (v11100 * v11092)
  t302 = (v11111 + v11107)
  t303 = (v10755 - v11113)
  t304 = (v11129 + v11121)
  t305 = (v11131 * v11147)
  t306 = (v11139 - v11149)
  t307 = (v11153 - v11107)
  t308 = (v11092 - v11149)
  t309 = (v11169 - v11107)
  t310 = (v11107 + v11185)
  t311 = (v11187 + v11149)
  t312 = (v11209 * v11225)
  t313 = (v11217 + v11227)
  t314 = (v11250 - v11252)
  t315 = (v11262 + v11254)
  t316 = (v11264 * v10810)
  t317 = (v11276 + v11252)
  t318 = (v11278 + v11272)
  t319 = (v10946 * v9003)
  t320 = (v11318 + v11185)
  t321 = (v11343 + v11345)
  t322 = (v11355 - v11347)
  t323 = (v11365 + v11357)
  t324 = (v11391 + v11383)
  t325 = (v11401 - v11347)
  t326 = (v11393 * v11147)
  t327 = (v11417 - v11413)
  t328 = (v11433 + v11425)
  t329 = (v11447 - v11413)
  t330 = (v11471 + v11463)
  t331 = (v11481 + v8220)
  t332 = (v11499 + v11413)
  t333 = (v11523 + v11515)
  t334 = (v11473 * v11225)
  t335 = (v11525 + v11533)
  t336 = (v10905 - v11556)
  t337 = (v11566 + v11558)
  t338 = (v11588 + v11580)
  t339 = (v11612 + v11602)
  t340 = (v11614 * v11411)
  t341 = (v11602 - v11622)
  t342 = (v11634 + v11626)
  t343 = (v11656 + v11648)
  t344 = (v11658 * v11225)
  t345 = (v10473 + v11556)
  t346 = (v11686 + v11622)
  t347 = (v11702 + v11666)
  t348 = (v11718 + v11710)
  t349 = (v11720 + v10840)
  t350 = (v11971 * v11969)
  t351 = (v11977 >> 0x20)
  t352 = (v11986 >> 0x3c)
  t353 = (v11979 >> (zext<64>(extract<7:0>(v11988)) & 0x3f))
  t354 = (v11995 ^ v11973)
  t355 = (v12002 * v11969)
  t356 = (v12009 ^ v11963)
  t357 = (v12020 * v12013)
  t358 = (v12026 ^ v12022)
  t359 = (v12028 * v11961)
  t360 = (v12039 * v12013)
  t361 = -(v12041)
  t362 = (v12057 * v12013)
  t363 = -(v12059)
  t364 = (v12075 * v12013)
  t365 = (v12081 ^ v11963)
  t366 = (v12083 ^ v12077)
  t367 = (v11965 * v12013)
  t368 = (v12117 - v12113)
  t369 = (v12203 * v12201)
  t370 = (v12209 >> 0x20)
  t371 = (v12218 >> 0x3c)
  t372 = (v12211 >> (zext<64>(extract<7:0>(v12220)) & 0x3f))
  t373 = (v12227 ^ v12205)
  t374 = (v12236 * v12201)
  t375 = (v12243 ^ v12197)
  t376 = (v12268 * v12247)
  t377 = -(v12270)
  t378 = (v12286 * v12247)
  t379 = (v12292 ^ v12197)
  t380 = (v12294 ^ v12288)
  t381 = (v12308 * v12247)
  t382 = (v12314 - v12310)
  t383 = (v12380 * v12378)
  t384 = (v12386 >> 0x20)
  t385 = (v12395 >> 0x3c)
  t386 = (v12388 >> (zext<64>(extract<7:0>(v12397)) & 0x3f))
  t387 = (v12404 ^ v12382)
  t388 = (v12411 * v12378)
  t389 = (v12418 ^ v12376)
  t390 = (v12429 * v12422)
  t391 = (v12435 ^ v12431)
  t392 = (v12444 * v12422)
  t393 = (v12450 ^ v12446)
  t394 = (v12459 * v12422)
  t395 = (v12465 ^ v12461)
  t396 = extract<63:56>(v2048)
  t397 = extract<55:48>(v2048)
  t398 = extract<47:40>(v2048)
  t399 = extract<39:32>(v2048)
  t400 = extract<31:24>(v2048)
  t401 = extract<23:16>(v2048)
  t402 = extract<15:8>(v2048)
  t403 = extract<63:56>(v2050)
  t404 = extract<55:48>(v2050)
  t405 = extract<47:40>(v2050)
  t406 = extract<39:32>(v2050)
  t407 = extract<31:24>(v2050)
  t408 = extract<23:16>(v2050)
  t409 = extract<15:8>(v2050)
  t410 = extract<63:56>(v2054)
  t411 = extract<55:48>(v2054)
  t412 = extract<47:40>(v2054)
  t413 = extract<39:32>(v2054)
  t414 = extract<31:24>(v2054)
  t415 = extract<23:16>(v2054)
  t416 = extract<15:8>(v2054)
  t417 = extract<63:56>(v2058)
  t418 = extract<55:48>(v2058)
  t419 = extract<47:40>(v2058)
  t420 = extract<39:32>(v2058)
  t421 = extract<31:24>(v2058)
  t422 = extract<23:16>(v2058)
  t423 = extract<15:8>(v2058)
  t424 = extract<63:56>(v2056)
  t425 = extract<55:48>(v2056)
  t426 = extract<47:40>(v2056)
  t427 = extract<39:32>(v2056)
  t428 = extract<31:24>(v2056)
  t429 = extract<23:16>(v2056)
  t430 = extract<15:8>(v2056)
  t431 = extract<63:56>(v2051)
  t432 = extract<55:48>(v2051)
  t433 = extract<47:40>(v2051)
  t434 = extract<39:32>(v2051)
  t435 = extract<31:24>(v2051)
  t436 = extract<23:16>(v2051)
  t437 = extract<15:8>(v2051)
  t438 = extract<63:56>(v2053)
  t439 = extract<55:48>(v2053)
  t440 = extract<47:40>(v2053)
  t441 = extract<39:32>(v2053)
  t442 = extract<31:24>(v2053)
  t443 = extract<23:16>(v2053)
  t444 = extract<15:8>(v2053)
  t445 = extract<63:56>(v2055)
  t446 = extract<55:48>(v2055)
  t447 = extract<47:40>(v2055)
  t448 = extract<39:32>(v2055)
  t449 = extract<31:24>(v2055)
  t450 = extract<23:16>(v2055)
  t451 = extract<15:8>(v2055)
  t452 = extract<63:56>(v2057)
  t453 = extract<55:48>(v2057)
  t454 = extract<47:40>(v2057)
  t455 = extract<39:32>(v2057)
  t456 = extract<31:24>(v2057)
  t457 = extract<23:16>(v2057)
  t458 = extract<15:8>(v2057)
  t459 = extract<63:56>(v2403)
  t460 = extract<55:48>(v2403)
  t461 = extract<47:40>(v2403)
  t462 = extract<39:32>(v2403)
  t463 = extract<31:24>(v2403)
  t464 = extract<23:16>(v2403)
  t465 = extract<15:8>(v2403)
  t466 = extract<63:56>(v2059)
  t467 = extract<55:48>(v2059)
  t468 = extract<47:40>(v2059)
  t469 = extract<39:32>(v2059)
  t470 = extract<31:24>(v2059)
  t471 = extract<23:16>(v2059)
  t472 = extract<15:8>(v2059)
  t473 = extract<63:56>(v2049)
  t474 = extract<55:48>(v2049)
  t475 = extract<47:40>(v2049)
  t476 = extract<39:32>(v2049)
  t477 = extract<31:24>(v2049)
  t478 = extract<23:16>(v2049)
  t479 = extract<15:8>(v2049)
  t480 = extract<63:56>(v3749)
  t481 = extract<55:48>(v3749)
  t482 = extract<47:40>(v3749)
  t483 = extract<39:32>(v3749)
  t484 = extract<31:24>(v3749)
  t485 = extract<23:16>(v3749)
  t486 = extract<15:8>(v3749)
  t487 = extract<63:56>(v3762)
  t488 = extract<55:48>(v3762)
  t489 = extract<47:40>(v3762)
  t490 = extract<39:32>(v3762)
  t491 = extract<31:24>(v3762)
  t492 = extract<23:16>(v3762)
  t493 = extract<15:8>(v3762)
  t494 = extract<63:56>(v3775)
  t495 = extract<55:48>(v3775)
  t496 = extract<47:40>(v3775)
  t497 = extract<39:32>(v3775)
  t498 = extract<31:24>(v3775)
  t499 = extract<23:16>(v3775)
  t500 = extract<15:8>(v3775)
  t501 = extract<63:56>(v3790)
  t502 = extract<55:48>(v3790)
  t503 = extract<47:40>(v3790)
  t504 = extract<39:32>(v3790)
  t505 = extract<31:24>(v3790)
  t506 = extract<23:16>(v3790)
  t507 = extract<15:8>(v3790)
  t508 = extract<63:56>(v3803)
  t509 = extract<55:48>(v3803)
  t510 = extract<47:40>(v3803)
  t511 = extract<39:32>(v3803)
  t512 = extract<31:24>(v3803)
  t513 = extract<23:16>(v3803)
  t514 = extract<15:8>(v3803)
  t515 = extract<63:56>(v3816)
  t516 = extract<55:48>(v3816)
  t517 = extract<47:40>(v3816)
  t518 = extract<39:32>(v3816)
  t519 = extract<31:24>(v3816)
  t520 = extract<23:16>(v3816)
  t521 = extract<15:8>(v3816)
  t522 = extract<63:56>(v4514)
  t523 = extract<55:48>(v4514)
  t524 = extract<47:40>(v4514)
  t525 = extract<39:32>(v4514)
  t526 = extract<31:24>(v4514)
  t527 = extract<23:16>(v4514)
  t528 = extract<15:8>(v4514)
  t529 = extract<63:56>(v4533)
  t530 = extract<55:48>(v4533)
  t531 = extract<47:40>(v4533)
  t532 = extract<39:32>(v4533)
  t533 = extract<31:24>(v4533)
  t534 = extract<23:16>(v4533)
  t535 = extract<15:8>(v4533)
  t536 = (v4626 - v4633)
  t537 = (extract<31:0>(v4645) & extract<31:0>(v4575))
  t538 = extract<63:56>(v4648)
  t539 = extract<55:48>(v4648)
  t540 = extract<47:40>(v4648)
  t541 = extract<39:32>(v4648)
  t542 = extract<31:24>(v4647)
  t543 = extract<23:16>(v4647)
  t544 = extract<15:8>(v4647)
  t545 = extract<63:56>(v5571)
  t546 = extract<55:48>(v5571)
  t547 = extract<47:40>(v5571)
  t548 = extract<39:32>(v5571)
  t549 = extract<31:24>(v5571)
  t550 = extract<23:16>(v5571)
  t551 = extract<15:8>(v5571)
  t552 = extract<63:56>(v4722)
  t553 = extract<55:48>(v4722)
  t554 = extract<47:40>(v4722)
  t555 = extract<39:32>(v4722)
  t556 = extract<31:24>(v4722)
  t557 = extract<23:16>(v4722)
  t558 = extract<15:8>(v4722)
  t559 = extract<63:56>(v5844)
  t560 = extract<55:48>(v5844)
  t561 = extract<47:40>(v5844)
  t562 = extract<39:32>(v5844)
  t563 = extract<31:24>(v5844)
  t564 = extract<23:16>(v5844)
  t565 = extract<15:8>(v5844)
  t566 = extract<63:56>(v5898)
  t567 = extract<55:48>(v5898)
  t568 = extract<47:40>(v5898)
  t569 = extract<39:32>(v5898)
  t570 = extract<31:24>(v5898)
  t571 = extract<23:16>(v5898)
  t572 = extract<15:8>(v5898)
  t573 = extract<63:56>(v5953)
  t574 = extract<55:48>(v5953)
  t575 = extract<47:40>(v5953)
  t576 = extract<39:32>(v5953)
  t577 = extract<31:24>(v5953)
  t578 = extract<23:16>(v5953)
  t579 = extract<15:8>(v5953)
  t580 = extract<63:56>(v5994)
  t581 = extract<55:48>(v5994)
  t582 = extract<47:40>(v5994)
  t583 = extract<39:32>(v5994)
  t584 = extract<31:24>(v5994)
  t585 = extract<23:16>(v5994)
  t586 = extract<15:8>(v5994)
  t587 = extract<63:56>(v6342)
  t588 = extract<55:48>(v6342)
  t589 = extract<47:40>(v6342)
  t590 = extract<39:32>(v6342)
  t591 = extract<31:24>(v6342)
  t592 = extract<23:16>(v6342)
  t593 = extract<15:8>(v6342)
  t594 = extract<63:56>(v6330)
  t595 = extract<55:48>(v6330)
  t596 = extract<47:40>(v6330)
  t597 = extract<39:32>(v6330)
  t598 = extract<31:24>(v6330)
  t599 = extract<23:16>(v6330)
  t600 = extract<15:8>(v6330)
  t601 = extract<63:56>(v6415)
  t602 = extract<55:48>(v6415)
  t603 = extract<47:40>(v6415)
  t604 = extract<39:32>(v6415)
  t605 = extract<31:24>(v6415)
  t606 = extract<23:16>(v6415)
  t607 = extract<15:8>(v6415)
  t608 = extract<63:56>(v6459)
  t609 = extract<55:48>(v6459)
  t610 = extract<47:40>(v6459)
  t611 = extract<39:32>(v6459)
  t612 = extract<31:24>(v6459)
  t613 = extract<23:16>(v6459)
  t614 = extract<15:8>(v6459)
  t615 = extract<63:56>(v6512)
  t616 = extract<55:48>(v6512)
  t617 = extract<47:40>(v6512)
  t618 = extract<39:32>(v6512)
  t619 = extract<31:24>(v6512)
  t620 = extract<23:16>(v6512)
  t621 = extract<15:8>(v6512)
  t622 = extract<63:56>(v6565)
  t623 = extract<55:48>(v6565)
  t624 = extract<47:40>(v6565)
  t625 = extract<39:32>(v6565)
  t626 = extract<31:24>(v6565)
  t627 = extract<23:16>(v6565)
  t628 = extract<15:8>(v6565)
  t629 = extract<63:56>(v6788)
  t630 = extract<55:48>(v6788)
  t631 = extract<47:40>(v6788)
  t632 = extract<39:32>(v6788)
  t633 = extract<31:24>(v6788)
  t634 = extract<23:16>(v6788)
  t635 = extract<15:8>(v6788)
  t636 = extract<63:56>(v6824)
  t637 = extract<55:48>(v6824)
  t638 = extract<47:40>(v6824)
  t639 = extract<39:32>(v6824)
  t640 = extract<31:24>(v6824)
  t641 = extract<23:16>(v6824)
  t642 = extract<15:8>(v6824)
  t643 = extract<63:56>(v7039)
  t644 = extract<55:48>(v7039)
  t645 = extract<47:40>(v7039)
  t646 = extract<39:32>(v7039)
  t647 = extract<31:24>(v7039)
  t648 = extract<23:16>(v7039)
  t649 = extract<15:8>(v7039)
  t650 = extract<63:56>(v7246)
  t651 = extract<55:48>(v7246)
  t652 = extract<47:40>(v7246)
  t653 = extract<39:32>(v7246)
  t654 = extract<31:24>(v7246)
  t655 = extract<23:16>(v7246)
  t656 = extract<15:8>(v7246)
  t657 = (v7288 - v7299)
  t658 = (v7288 - v7313)
  t659 = extract<63:56>(v7418)
  t660 = extract<55:48>(v7418)
  t661 = extract<47:40>(v7418)
  t662 = extract<39:32>(v7418)
  t663 = extract<31:24>(v7418)
  t664 = extract<23:16>(v7418)
  t665 = extract<15:8>(v7418)
  t666 = (v7288 - v7436)
  t667 = (v7288 - v7466)
  t668 = (0x1 & (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0))
  t669 = zext<?>(v8136)
  t670 = (0x1 & v8137)
  t671 = extract<63:56>(v8141)
  t672 = extract<55:48>(v8141)
  t673 = extract<47:40>(v8141)
  t674 = extract<39:32>(v8141)
  t675 = extract<31:24>(v8140)
  t676 = extract<23:16>(v8140)
  t677 = extract<15:8>(v8140)
  t678 = extract<63:56>(v8220)
  t679 = extract<55:48>(v8220)
  t680 = extract<47:40>(v8220)
  t681 = extract<39:32>(v8220)
  t682 = extract<31:24>(v8220)
  t683 = extract<23:16>(v8220)
  t684 = extract<15:8>(v8220)
  t685 = extract<63:56>(v8233)
  t686 = extract<55:48>(v8233)
  t687 = extract<47:40>(v8233)
  t688 = extract<39:32>(v8233)
  t689 = extract<31:24>(v8233)
  t690 = extract<23:16>(v8233)
  t691 = extract<15:8>(v8233)
  t692 = extract<63:56>(v8246)
  t693 = extract<55:48>(v8246)
  t694 = extract<47:40>(v8246)
  t695 = extract<39:32>(v8246)
  t696 = extract<31:24>(v8246)
  t697 = extract<23:16>(v8246)
  t698 = extract<15:8>(v8246)
  t699 = extract<63:56>(v8259)
  t700 = extract<55:48>(v8259)
  t701 = extract<47:40>(v8259)
  t702 = extract<39:32>(v8259)
  t703 = extract<31:24>(v8259)
  t704 = extract<23:16>(v8259)
  t705 = extract<15:8>(v8259)
  t706 = extract<63:56>(v8274)
  t707 = extract<55:48>(v8274)
  t708 = extract<47:40>(v8274)
  t709 = extract<39:32>(v8274)
  t710 = extract<31:24>(v8274)
  t711 = extract<23:16>(v8274)
  t712 = extract<15:8>(v8274)
  t713 = extract<63:56>(v8287)
  t714 = extract<55:48>(v8287)
  t715 = extract<47:40>(v8287)
  t716 = extract<39:32>(v8287)
  t717 = extract<31:24>(v8287)
  t718 = extract<23:16>(v8287)
  t719 = extract<15:8>(v8287)
  t720 = extract<63:56>(v8300)
  t721 = extract<55:48>(v8300)
  t722 = extract<47:40>(v8300)
  t723 = extract<39:32>(v8300)
  t724 = extract<31:24>(v8300)
  t725 = extract<23:16>(v8300)
  t726 = extract<15:8>(v8300)
  t727 = extract<63:56>(v7408)
  t728 = extract<55:48>(v7408)
  t729 = extract<47:40>(v7408)
  t730 = extract<39:32>(v7408)
  t731 = extract<31:24>(v7408)
  t732 = extract<23:16>(v7408)
  t733 = extract<15:8>(v7408)
  t734 = extract<63:56>(v8385)
  t735 = extract<55:48>(v8385)
  t736 = extract<47:40>(v8385)
  t737 = extract<39:32>(v8385)
  t738 = extract<31:24>(v8385)
  t739 = extract<23:16>(v8385)
  t740 = extract<15:8>(v8385)
  t741 = extract<63:56>(v8406)
  t742 = extract<55:48>(v8406)
  t743 = extract<47:40>(v8406)
  t744 = extract<39:32>(v8406)
  t745 = extract<31:24>(v8406)
  t746 = extract<23:16>(v8406)
  t747 = extract<15:8>(v8406)
  t748 = extract<31:0>(v7397)
  t749 = (v8530 ^ 0xe71dfcb7)
  t750 = (v8533 + 0xd3e8c2b8)
  t751 = extract<31:24>(v8541)
  t752 = extract<23:16>(v8541)
  t753 = extract<15:8>(v8541)
  t754 = extract<7:0>(v8541)
  t755 = extract<63:56>(v7397)
  t756 = extract<55:48>(v7397)
  t757 = extract<47:40>(v7397)
  t758 = extract<39:32>(v7397)
  t759 = extract<31:24>(v7397)
  t760 = extract<23:16>(v7397)
  t761 = extract<15:8>(v7397)
  t762 = extract<63:56>(v8636)
  t763 = extract<55:48>(v8636)
  t764 = extract<47:40>(v8636)
  t765 = extract<39:32>(v8636)
  t766 = extract<31:24>(v8636)
  t767 = extract<23:16>(v8636)
  t768 = extract<15:8>(v8636)
  t769 = (((v7303 == 1) ? 0x1 : 0x0) | (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0))
  t770 = zext<?>(v8714)
  t771 = extract<63:56>(v8984)
  t772 = extract<55:48>(v8984)
  t773 = extract<47:40>(v8984)
  t774 = extract<39:32>(v8984)
  t775 = extract<31:24>(v8984)
  t776 = extract<23:16>(v8984)
  t777 = extract<15:8>(v8984)
  t778 = extract<63:56>(v9003)
  t779 = extract<55:48>(v9003)
  t780 = extract<47:40>(v9003)
  t781 = extract<39:32>(v9003)
  t782 = extract<31:24>(v9003)
  t783 = extract<23:16>(v9003)
  t784 = extract<15:8>(v9003)
  t785 = extract<63:56>(v9022)
  t786 = extract<55:48>(v9022)
  t787 = extract<47:40>(v9022)
  t788 = extract<39:32>(v9022)
  t789 = extract<31:24>(v9022)
  t790 = extract<23:16>(v9022)
  t791 = extract<15:8>(v9022)
  t792 = (v9115 - v9122)
  t793 = (extract<31:0>(v9134) & extract<31:0>(v9064))
  t794 = extract<63:56>(v9137)
  t795 = extract<55:48>(v9137)
  t796 = extract<47:40>(v9137)
  t797 = extract<39:32>(v9137)
  t798 = extract<31:24>(v9136)
  t799 = extract<23:16>(v9136)
  t800 = extract<15:8>(v9136)
  t801 = extract<31:0>(v8357)
  t802 = ((((~(v7324) & ~(v7328)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9168))
  t803 = zext<?>(v9187)
  t804 = extract<63:56>(v9189)
  t805 = extract<55:48>(v9189)
  t806 = extract<47:40>(v9189)
  t807 = extract<39:32>(v9189)
  t808 = extract<31:24>(v9188)
  t809 = extract<23:16>(v9188)
  t810 = extract<15:8>(v9188)
  t811 = extract<31:0>(v9168)
  t812 = extract<63:56>(v10064)
  t813 = extract<55:48>(v10064)
  t814 = extract<47:40>(v10064)
  t815 = extract<39:32>(v10064)
  t816 = extract<31:24>(v10064)
  t817 = extract<23:16>(v10064)
  t818 = extract<15:8>(v10064)
  t819 = extract<63:56>(v9214)
  t820 = extract<55:48>(v9214)
  t821 = extract<47:40>(v9214)
  t822 = extract<39:32>(v9214)
  t823 = extract<31:24>(v9214)
  t824 = extract<23:16>(v9214)
  t825 = extract<15:8>(v9214)
  t826 = (extract<7:0>(v9168) & (((~(v7470) & ~(v7474)) == 1) ? 0x1 : 0x0))
  t827 = zext<?>(v10104)
  t828 = extract<63:56>(v10106)
  t829 = extract<55:48>(v10106)
  t830 = extract<47:40>(v10106)
  t831 = extract<39:32>(v10106)
  t832 = extract<31:24>(v10105)
  t833 = extract<23:16>(v10105)
  t834 = extract<15:8>(v10105)
  t835 = extract<63:56>(v10339)
  t836 = extract<55:48>(v10339)
  t837 = extract<47:40>(v10339)
  t838 = extract<39:32>(v10339)
  t839 = extract<31:24>(v10339)
  t840 = extract<23:16>(v10339)
  t841 = extract<15:8>(v10339)
  t842 = extract<63:56>(v10393)
  t843 = extract<55:48>(v10393)
  t844 = extract<47:40>(v10393)
  t845 = extract<39:32>(v10393)
  t846 = extract<31:24>(v10393)
  t847 = extract<23:16>(v10393)
  t848 = extract<15:8>(v10393)
  t849 = extract<63:56>(v10412)
  t850 = extract<55:48>(v10412)
  t851 = extract<47:40>(v10412)
  t852 = extract<39:32>(v10412)
  t853 = extract<31:24>(v10412)
  t854 = extract<23:16>(v10412)
  t855 = extract<15:8>(v10412)
  t856 = extract<63:56>(v10448)
  t857 = extract<55:48>(v10448)
  t858 = extract<47:40>(v10448)
  t859 = extract<39:32>(v10448)
  t860 = extract<31:24>(v10448)
  t861 = extract<23:16>(v10448)
  t862 = extract<15:8>(v10448)
  t863 = extract<63:56>(v10489)
  t864 = extract<55:48>(v10489)
  t865 = extract<47:40>(v10489)
  t866 = extract<39:32>(v10489)
  t867 = extract<31:24>(v10489)
  t868 = extract<23:16>(v10489)
  t869 = extract<15:8>(v10489)
  t870 = extract<63:56>(v10764)
  t871 = extract<55:48>(v10764)
  t872 = extract<47:40>(v10764)
  t873 = extract<39:32>(v10764)
  t874 = extract<31:24>(v10764)
  t875 = extract<23:16>(v10764)
  t876 = extract<15:8>(v10764)
  t877 = ~(extract<7:0>(v10735))
  t878 = zext<?>(v10784)
  t879 = (v10785 & 0x1)
  t880 = extract<63:56>(v10840)
  t881 = extract<55:48>(v10840)
  t882 = extract<47:40>(v10840)
  t883 = extract<39:32>(v10840)
  t884 = extract<31:24>(v10840)
  t885 = extract<23:16>(v10840)
  t886 = extract<15:8>(v10840)
  t887 = extract<63:56>(v10828)
  t888 = extract<55:48>(v10828)
  t889 = extract<47:40>(v10828)
  t890 = extract<39:32>(v10828)
  t891 = extract<31:24>(v10828)
  t892 = extract<23:16>(v10828)
  t893 = extract<15:8>(v10828)
  t894 = extract<63:56>(v10913)
  t895 = extract<55:48>(v10913)
  t896 = extract<47:40>(v10913)
  t897 = extract<39:32>(v10913)
  t898 = extract<31:24>(v10913)
  t899 = extract<23:16>(v10913)
  t900 = extract<15:8>(v10913)
  t901 = extract<63:56>(v10957)
  t902 = extract<55:48>(v10957)
  t903 = extract<47:40>(v10957)
  t904 = extract<39:32>(v10957)
  t905 = extract<31:24>(v10957)
  t906 = extract<23:16>(v10957)
  t907 = extract<15:8>(v10957)
  t908 = extract<63:56>(v11010)
  t909 = extract<55:48>(v11010)
  t910 = extract<47:40>(v11010)
  t911 = extract<39:32>(v11010)
  t912 = extract<31:24>(v11010)
  t913 = extract<23:16>(v11010)
  t914 = extract<15:8>(v11010)
  t915 = extract<63:56>(v11063)
  t916 = extract<55:48>(v11063)
  t917 = extract<47:40>(v11063)
  t918 = extract<39:32>(v11063)
  t919 = extract<31:24>(v11063)
  t920 = extract<23:16>(v11063)
  t921 = extract<15:8>(v11063)
  t922 = extract<63:56>(v11231)
  t923 = extract<55:48>(v11231)
  t924 = extract<47:40>(v11231)
  t925 = extract<39:32>(v11231)
  t926 = extract<31:24>(v11231)
  t927 = extract<23:16>(v11231)
  t928 = extract<15:8>(v11231)
  t929 = extract<63:56>(v11286)
  t930 = extract<55:48>(v11286)
  t931 = extract<47:40>(v11286)
  t932 = extract<39:32>(v11286)
  t933 = extract<31:24>(v11286)
  t934 = extract<23:16>(v11286)
  t935 = extract<15:8>(v11286)
  t936 = extract<63:56>(v11322)
  t937 = extract<55:48>(v11322)
  t938 = extract<47:40>(v11322)
  t939 = extract<39:32>(v11322)
  t940 = extract<31:24>(v11322)
  t941 = extract<23:16>(v11322)
  t942 = extract<15:8>(v11322)
  t943 = extract<63:56>(v11537)
  t944 = extract<55:48>(v11537)
  t945 = extract<47:40>(v11537)
  t946 = extract<39:32>(v11537)
  t947 = extract<31:24>(v11537)
  t948 = extract<23:16>(v11537)
  t949 = extract<15:8>(v11537)
  t950 = extract<63:56>(v11798)
  t951 = extract<55:48>(v11798)
  t952 = extract<47:40>(v11798)
  t953 = extract<39:32>(v11798)
  t954 = extract<31:24>(v11798)
  t955 = extract<23:16>(v11798)
  t956 = extract<15:8>(v11798)
  t957 = extract<63:56>(v11774)
  t958 = extract<55:48>(v11774)
  t959 = extract<47:40>(v11774)
  t960 = extract<39:32>(v11774)
  t961 = extract<31:24>(v11774)
  t962 = extract<23:16>(v11774)
  t963 = extract<15:8>(v11774)
  t964 = extract<63:56>(v11796)
  t965 = extract<55:48>(v11796)
  t966 = extract<47:40>(v11796)
  t967 = extract<39:32>(v11796)
  t968 = extract<31:24>(v11796)
  t969 = extract<23:16>(v11796)
  t970 = extract<15:8>(v11796)
  t971 = extract<63:56>(v11782)
  t972 = extract<55:48>(v11782)
  t973 = extract<47:40>(v11782)
  t974 = extract<39:32>(v11782)
  t975 = extract<31:24>(v11782)
  t976 = extract<23:16>(v11782)
  t977 = extract<15:8>(v11782)
  t978 = extract<63:56>(v11814)
  t979 = extract<55:48>(v11814)
  t980 = extract<47:40>(v11814)
  t981 = extract<39:32>(v11814)
  t982 = extract<31:24>(v11814)
  t983 = extract<23:16>(v11814)
  t984 = extract<15:8>(v11814)
  t985 = extract<63:56>(v11804)
  t986 = extract<55:48>(v11804)
  t987 = extract<47:40>(v11804)
  t988 = extract<39:32>(v11804)
  t989 = extract<31:24>(v11804)
  t990 = extract<23:16>(v11804)
  t991 = extract<15:8>(v11804)
  t992 = extract<63:56>(v11812)
  t993 = extract<55:48>(v11812)
  t994 = extract<47:40>(v11812)
  t995 = extract<39:32>(v11812)
  t996 = extract<31:24>(v11812)
  t997 = extract<23:16>(v11812)
  t998 = extract<15:8>(v11812)
  t999 = extract<63:56>(v11818)
  t1000 = extract<55:48>(v11818)
  t1001 = extract<47:40>(v11818)
  t1002 = extract<39:32>(v11818)
  t1003 = extract<31:24>(v11818)
  t1004 = extract<23:16>(v11818)
  t1005 = extract<15:8>(v11818)
  t1006 = extract<63:56>(v12035)
  t1007 = extract<55:48>(v12035)
  t1008 = extract<47:40>(v12035)
  t1009 = extract<39:32>(v12035)
  t1010 = extract<31:24>(v12035)
  t1011 = extract<23:16>(v12035)
  t1012 = extract<15:8>(v12035)
  t1013 = extract<63:56>(v11946)
  t1014 = extract<55:48>(v11946)
  t1015 = extract<47:40>(v11946)
  t1016 = extract<39:32>(v11946)
  t1017 = extract<31:24>(v11946)
  t1018 = extract<23:16>(v11946)
  t1019 = extract<15:8>(v11946)
  t1020 = extract<63:56>(v11944)
  t1021 = extract<55:48>(v11944)
  t1022 = extract<47:40>(v11944)
  t1023 = extract<39:32>(v11944)
  t1024 = extract<31:24>(v11944)
  t1025 = extract<23:16>(v11944)
  t1026 = extract<15:8>(v11944)
  t1027 = extract<63:56>(v11963)
  t1028 = extract<55:48>(v11963)
  t1029 = extract<47:40>(v11963)
  t1030 = extract<39:32>(v11963)
  t1031 = extract<31:24>(v11963)
  t1032 = extract<23:16>(v11963)
  t1033 = extract<15:8>(v11963)
  t1034 = extract<63:56>(v12197)
  t1035 = extract<55:48>(v12197)
  t1036 = extract<47:40>(v12197)
  t1037 = extract<39:32>(v12197)
  t1038 = extract<31:24>(v12197)
  t1039 = extract<23:16>(v12197)
  t1040 = extract<15:8>(v12197)
  t1041 = extract<63:56>(v12247)
  t1042 = extract<55:48>(v12247)
  t1043 = extract<47:40>(v12247)
  t1044 = extract<39:32>(v12247)
  t1045 = extract<31:24>(v12247)
  t1046 = extract<23:16>(v12247)
  t1047 = extract<15:8>(v12247)
  t1048 = (v12452 & v12437)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14269726e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa1190: mov rbp, rsp
    rbp = v2770;

    // 0x140aa119a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140aa11a6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140aa11ae: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140aa11e6: mov r10, rcx
    r10 = v2849;

    // 0x140aa11f7: mov rax, r8
    rax = v2866;

    // 0x140aa120a: imul rcx, r10
    rcx = v2886;

    // 0x140aa121e: mov r10, rdx
    r10 = v2807;

    // 0x140aa1276: mov rbx, rsi
    rbx = v2805;

    // 0x140aa1279: xor rbx, rax
    rbx = v2999;

    // 0x140aa1280: mov rcx, rbx
    rcx = v3010;

    // 0x140aa1287: mov rdx, rbx
    rdx = v3010;

    // 0x140aa129e: mov r14, rsi
    r14 = v2805;

    // 0x140aa12a1: xor r14, rbx
    r14 = v3046;

    // 0x140aa12a8: mov rcx, r14
    rcx = v3057;

    // 0x140aa12af: mov r15, r14
    r15 = v3057;

    // 0x140aa12c7: mov rax, rdx
    rax = v3086;

    // 0x140aa12ea: mov r14, rsi
    r14 = v2805;

    // 0x140aa12ed: xor r14, rbx
    r14 = v3139;

    // 0x140aa12f4: mov rcx, r14
    rcx = v3150;

    // 0x140aa12fb: mov r15, r14
    r15 = v3150;

    // 0x140aa1333: mov r15, rsi
    r15 = v2805;

    // 0x140aa133a: xor r15, r14
    r15 = v3237;

    // 0x140aa1341: mov rcx, r15
    rcx = v3259;

    // 0x140aa134f: mov r12, r15
    r12 = v3259;

    // 0x140aa138e: mov r12, rax
    r12 = v3356;

    // 0x140aa1391: mov r13, rax
    r13 = v3356;

    // 0x140aa1394: xor r12, r14
    r12 = v3358;

    // 0x140aa139b: mov rcx, r12
    rcx = v3371;

    // 0x140aa13a2: mov rdi, r12
    rdi = v3371;

    // 0x140aa13bd: xor rax, r12
    rax = v3411;

    // 0x140aa13c4: mov rcx, rax
    rcx = v3420;

    // 0x140aa13cb: mov r14, rax
    r14 = v3420;

    // 0x140aa13e9: mov rax, r13
    rax = v3362;

    // 0x140aa13f0: xor rax, rsi
    rax = v3467;

    // 0x140aa13f7: mov rcx, rax
    rcx = v3489;

    // 0x140aa13fe: mov r12, rax
    r12 = v3489;

    // 0x140aa1433: or rax, rcx
    rax = v3520;

    // 0x140aa1443: mov r14, r13
    r14 = v3362;

    // 0x140aa1446: xor r14, rsi
    r14 = v3574;

    // 0x140aa144d: mov rcx, r14
    rcx = v3585;

    // 0x140aa1454: mov r12, r14
    r12 = v3585;

    // 0x140aa1490: or rdx, qword ptr [rbp - 0x30]
    rdx = v3137;

    // 0x140aa1497: or rdx, r15
    rdx = v3682;

    // 0x140aa149a: or rdx, rcx
    rdx = v3689;

    // 0x140aa14a7: imul rax, rdx
    rax = v3703;

    // 0x140aa14b8: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140aa14ce: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140aa14d8: mov r15, qword ptr [rax + 8]
    r15 = v2048;

    // 0x140aa14e3: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140aa14eb: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140aa14f9: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x140aa1500: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140aa150e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140aa1519: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x140aa1527: mov rbx, qword ptr [rax + 0x170]
    rbx = v2049;

    // 0x140aa1549: mov rcx, r8
    rcx = v2866;

    // 0x140aa155c: mov r14, qword ptr [rbp - 0x20]
    r14 = v2849;

    // 0x140aa1560: imul rdx, r14
    rdx = v3865;

    // 0x140aa1564: mov r9, qword ptr [rbp - 0x28]
    r9 = v2792;

    // 0x140aa1578: mov r11, qword ptr [rbp - 0x90]
    r11 = v2937;

    // 0x140aa1590: mov rsi, rdx
    rsi = v3901;

    // 0x140aa15a7: mov rcx, r8
    rcx = v2866;

    // 0x140aa15ba: imul rdx, r14
    rdx = v3956;

    // 0x140aa15df: mov rcx, r8
    rcx = v2866;

    // 0x140aa15f2: imul rdx, r14
    rdx = v4018;

    // 0x140aa1638: imul rcx, r14
    rcx = v4091;

    // 0x140aa16b6: imul rdx, r15
    rdx = t1;

    // 0x140aa16c4: mov r8, rdx
    r8 = v4243;

    // 0x140aa16c7: xor r8, rdi
    r8 = t2;

    // 0x140aa16ca: imul r8, rdi
    r8 = t3;

    // 0x140aa16ce: mov rcx, r8
    rcx = v4258;

    // 0x140aa16d1: shr rcx, 0x3c
    rcx = t4;

    // 0x140aa16d5: mov r9, r8
    r9 = v4258;

    // 0x140aa16d8: shr r9, 0x20
    r9 = t5;

    // 0x140aa16dc: shr r9, cl
    r9 = t6;

    // 0x140aa16df: add rax, rsi
    rax = v4233;

    // 0x140aa16e2: xor r9, r8
    r9 = t7;

    // 0x140aa16e5: imul r9, rdi
    r9 = t8;

    // 0x140aa16e9: mov r15, r9
    r15 = v4302;

    // 0x140aa16f6: mov r8, rdx
    r8 = v4243;

    // 0x140aa16f9: xor r8, rdi
    r8 = t9;

    // 0x140aa16fc: imul r8, rdi
    r8 = t10;

    // 0x140aa1700: mov rcx, r8
    rcx = v4319;

    // 0x140aa1703: shr rcx, 0x3c
    rcx = t11;

    // 0x140aa1707: mov rsi, r8
    rsi = v4319;

    // 0x140aa170a: shr rsi, 0x20
    rsi = t12;

    // 0x140aa170e: shr rsi, cl
    rsi = t13;

    // 0x140aa1711: xor rsi, r8
    rsi = t14;

    // 0x140aa171e: mov r10, rdx
    r10 = v4243;

    // 0x140aa1721: xor r10, r9
    r10 = t15;

    // 0x140aa1724: imul r10, r9
    r10 = t16;

    // 0x140aa1728: mov rcx, r10
    rcx = v4366;

    // 0x140aa172b: shr rcx, 0x3c
    rcx = t17;

    // 0x140aa172f: mov r8, r10
    r8 = v4366;

    // 0x140aa1732: shr r8, 0x20
    r8 = t18;

    // 0x140aa1736: shr r8, cl
    r8 = t19;

    // 0x140aa1739: imul rsi, rdi
    rsi = t20;

    // 0x140aa173d: xor r8, r10
    r8 = t21;

    // 0x140aa1740: imul r8, r9
    r8 = t22;

    // 0x140aa1744: xor r8, rsi
    r8 = t23;

    // 0x140aa1751: mov r9, rdx
    r9 = v4243;

    // 0x140aa1754: xor r9, rdi
    r9 = t24;

    // 0x140aa1757: imul r9, rdi
    r9 = t25;

    // 0x140aa175b: mov rcx, r9
    rcx = v4428;

    // 0x140aa175e: shr rcx, 0x3c
    rcx = t26;

    // 0x140aa1762: mov r10, r9
    r10 = v4428;

    // 0x140aa1765: shr r10, 0x20
    r10 = t27;

    // 0x140aa1769: shr r10, cl
    r10 = t28;

    // 0x140aa1776: xor rcx, r8
    rcx = t29;

    // 0x140aa1779: xor r10, r9
    r10 = t30;

    // 0x140aa177c: imul r10, rdi
    r10 = t31;

    // 0x140aa1780: xor r10, rsi
    r10 = t32;

    // 0x140aa178d: xor r8, r10
    r8 = t33;

    // 0x140aa17a4: add rbx, rdi
    rbx = t34;

    // 0x140aa17ae: xor r15, rsi
    r15 = t35;

    // 0x140aa17c2: add rdi, r15
    rdi = t36;

    // 0x140aa17c7: or r8, rcx
    r8 = t37;

    // 0x140aa17ca: sete bl
    rbx = t38;

    // 0x140aa17d7: xor rdx, r8
    rdx = t39;

    // 0x140aa17da: imul rdx, r8
    rdx = t40;

    // 0x140aa17de: mov rcx, rdx
    rcx = v4586;

    // 0x140aa17e1: shr rcx, 0x3c
    rcx = t41;

    // 0x140aa17e5: mov r9, rdx
    r9 = v4586;

    // 0x140aa17e8: shr r9, 0x20
    r9 = t42;

    // 0x140aa17ec: shr r9, cl
    r9 = t43;

    // 0x140aa17ef: xor r9, rdx
    r9 = t44;

    // 0x140aa17f2: imul r9, r8
    r9 = t45;

    // 0x140aa17f6: xor r9, rsi
    r9 = t46;

    // 0x140aa180b: sete cl
    rcx = t47;

    // 0x140aa180e: and ecx, ebx
    rcx = t48;

    // 0x140aa1810: mov rdx, rcx
    rdx = v4648;

    // 0x140aa1825: imul rdi, rdx
    rdi = t49;

    // 0x140aa182c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2916;

    // 0x140aa1840: sub rdx, rdi
    rdx = t50;

    // 0x140aa184a: imul rdx, rcx
    rdx = v4689;

    // 0x140aa184e: add rdx, rdi
    rdx = t51;

    // 0x140aa1851: mov r15, rdx
    r15 = v4714;

    // 0x140aa185b: sub rax, rcx
    rax = v4670;

    // 0x140aa1877: mov rdi, rax
    rdi = v4761;

    // 0x140aa1881: mov rcx, rdi
    rcx = v4774;

    // 0x140aa1888: mov r8, rdi
    r8 = v4774;

    // 0x140aa189c: mov r10, rax
    r10 = v4761;

    // 0x140aa18a6: mov rcx, r10
    rcx = v4814;

    // 0x140aa18ad: mov rdx, r10
    rdx = v4814;

    // 0x140aa18c8: mov rdi, r8
    rdi = v4865;

    // 0x140aa18cb: sub rdi, r15
    rdi = t52;

    // 0x140aa18d8: mov r10, rax
    r10 = v4761;

    // 0x140aa18e2: mov rcx, r10
    rcx = v4893;

    // 0x140aa18e9: mov rsi, r10
    rsi = v4893;

    // 0x140aa18fd: add r11, rdi
    r11 = t53;

    // 0x140aa1914: mov r9, rax
    r9 = v4761;

    // 0x140aa191e: mov rcx, r9
    rcx = v4961;

    // 0x140aa1925: mov r10, r9
    r10 = v4961;

    // 0x140aa196a: mov rcx, rax
    rcx = v5044;

    // 0x140aa1971: mov rdi, rax
    rdi = v5044;

    // 0x140aa1988: mov r13, r14
    r13 = v3873;

    // 0x140aa19a5: mov rbx, rcx
    rbx = v5116;

    // 0x140aa19b6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x140aa19ba: mov r9, rdi
    r9 = v5138;

    // 0x140aa19bd: xor r9, rsi
    r9 = v5136;

    // 0x140aa19c4: mov rcx, r9
    rcx = v5149;

    // 0x140aa19cb: mov rax, r9
    rax = v5149;

    // 0x140aa19df: mov r10, rdi
    r10 = v5138;

    // 0x140aa19e2: xor r10, r14
    r10 = v5178;

    // 0x140aa19e9: mov rcx, r10
    rcx = v5189;

    // 0x140aa19f0: mov rdx, r10
    rdx = v5189;

    // 0x140aa1a22: mov r9, rdi
    r9 = v5138;

    // 0x140aa1a25: xor r9, rax
    r9 = v5256;

    // 0x140aa1a2c: mov rcx, r9
    rcx = v5267;

    // 0x140aa1a33: mov r10, r9
    r10 = v5267;

    // 0x140aa1a6b: mov r9, rdi
    r9 = v5138;

    // 0x140aa1a6e: mov rbx, rdi
    rbx = v5138;

    // 0x140aa1a71: xor r9, rsi
    r9 = v5343;

    // 0x140aa1a78: mov rcx, r9
    rcx = v5356;

    // 0x140aa1a7f: mov r10, r9
    r10 = v5356;

    // 0x140aa1aa6: mov rdi, rsi
    rdi = v5420;

    // 0x140aa1ab3: mov r9, rbx
    r9 = v5347;

    // 0x140aa1ab6: xor r9, rsi
    r9 = v5424;

    // 0x140aa1abd: mov rcx, r9
    rcx = v5435;

    // 0x140aa1ac4: mov r10, r9
    r10 = v5435;

    // 0x140aa1ae8: mov rax, r10
    rax = v5495;

    // 0x140aa1aeb: sub rax, r15
    rax = t54;

    // 0x140aa1aee: sub rax, r11
    rax = v5515;

    // 0x140aa1afb: add rsi, rax
    rsi = t55;

    // 0x140aa1b05: mov r13, r12
    r13 = v4678;

    // 0x140aa1b18: add rdx, r15
    rdx = v4722;

    // 0x140aa1b33: sub r9, rdx
    r9 = t56;

    // 0x140aa1b41: mov rax, qword ptr [rbp - 0x48]
    rax = v3217;

    // 0x140aa1b51: mov r10, qword ptr [rbp - 0x68]
    r10 = v3341;

    // 0x140aa1b62: xor rbx, rax
    rbx = v5657;

    // 0x140aa1b69: mov rcx, rbx
    rcx = v5666;

    // 0x140aa1b70: mov rdi, rbx
    rdi = v5666;

    // 0x140aa1b77: shr rdi, cl
    rdi = v5681;

    // 0x140aa1b89: mov rax, rdi
    rax = v5706;

    // 0x140aa1b8c: sub rax, r15
    rax = t57;

    // 0x140aa1b8f: sub rax, r11
    rax = v5726;

    // 0x140aa1b92: sub rax, rsi
    rax = v5734;

    // 0x140aa1b95: mov rbx, rsi
    rbx = v5541;

    // 0x140aa1b98: sub rax, r9
    rax = v5742;

    // 0x140aa1ba5: add r12, rax
    r12 = t58;

    // 0x140aa1ba8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3362;

    // 0x140aa1bac: xor rdx, r14
    rdx = v5178;

    // 0x140aa1bb3: mov rcx, rdx
    rcx = v5779;

    // 0x140aa1bba: mov rax, rdx
    rax = v5779;

    // 0x140aa1bdc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4533;

    // 0x140aa1be3: sub rdx, rsi
    rdx = t59;

    // 0x140aa1be6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4697;

    // 0x140aa1bea: imul rdx, rdi
    rdx = v5830;

    // 0x140aa1bee: lea rcx, [rsi + rdx]
    rcx = t60;

    // 0x140aa1bf6: sub r8, rcx
    r8 = t61;

    // 0x140aa1c03: add rcx, r8
    rcx = t62;

    // 0x140aa1c10: mov r8, r13
    r8 = v5547;

    // 0x140aa1c16: mov r14, qword ptr [rbp - 0x10]
    r14 = v3762;

    // 0x140aa1c1a: mov r13, qword ptr [rbp - 0x40]
    r13 = v3788;

    // 0x140aa1c1e: sub r14, r13
    r14 = t63;

    // 0x140aa1c21: sub r14, r11
    r14 = t64;

    // 0x140aa1c2f: mov r11, qword ptr [rbp - 8]
    r11 = v5116;

    // 0x140aa1c3b: add rdx, rcx
    rdx = v5840;

    // 0x140aa1c4c: imul r15, qword ptr [rbp - 0x28]
    r15 = t65;

    // 0x140aa1c51: add r15, r13
    r15 = t66;

    // 0x140aa1c54: sub r13, rsi
    r13 = t67;

    // 0x140aa1c57: sub r13, rdx
    r13 = t68;

    // 0x140aa1c5e: add r13, rax
    r13 = t69;

    // 0x140aa1c61: sub rax, qword ptr [rbp - 0xc8]
    rax = t70;

    // 0x140aa1c68: sub rax, qword ptr [rbp - 0xb0]
    rax = v6021;

    // 0x140aa1c6f: sub rax, rbx
    rax = v6029;

    // 0x140aa1c7a: sub rax, r9
    rax = v6037;

    // 0x140aa1c7d: sub rax, r12
    rax = v6060;

    // 0x140aa1c8a: add rcx, rax
    rcx = t71;

    // 0x140aa1c8d: mov rax, qword ptr [rbp - 0xc0]
    rax = v5571;

    // 0x140aa1c94: add rax, qword ptr [rbp - 0xa8]
    rax = t72;

    // 0x140aa1c9b: add rax, r9
    rax = v6088;

    // 0x140aa1c9e: add rax, r12
    rax = v6096;

    // 0x140aa1ca1: mov r12, qword ptr [rbp - 0x98]
    r12 = v3657;

    // 0x140aa1cac: add rax, rcx
    rax = v6104;

    // 0x140aa1caf: mov r9, rax
    r9 = v6118;

    // 0x140aa1cbc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3749;

    // 0x140aa1cc3: imul rcx, rsi
    rcx = t73;

    // 0x140aa1cc7: mov rax, qword ptr [rbp - 0x60]
    rax = v3803;

    // 0x140aa1ccb: sub rcx, rax
    rcx = t74;

    // 0x140aa1cce: mov rdx, rdi
    rdx = v5838;

    // 0x140aa1cd1: imul rdx, rcx
    rdx = v6138;

    // 0x140aa1cd5: sub rsi, rax
    rsi = t75;

    // 0x140aa1cd8: add rax, rdx
    rax = t76;

    // 0x140aa1cdb: sub rsi, rdx
    rsi = t77;

    // 0x140aa1cde: sub rcx, rdx
    rcx = t78;

    // 0x140aa1ce1: mov rdx, r11
    rdx = v5936;

    // 0x140aa1ce8: add rax, rdx
    rax = v6160;

    // 0x140aa1ceb: sub rcx, rdx
    rcx = v6176;

    // 0x140aa1cee: sub rsi, rdx
    rsi = v6168;

    // 0x140aa1cf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v5466;

    // 0x140aa1cf9: add rax, rcx
    rax = v6190;

    // 0x140aa1cfc: sub rsi, rcx
    rsi = v6206;

    // 0x140aa1cff: mov rdx, rsi
    rdx = v6228;

    // 0x140aa1d0c: mov rcx, r8
    rcx = v5877;

    // 0x140aa1d47: or r8, qword ptr [rbp - 0x30]
    r8 = v2972;

    // 0x140aa1d4b: or r12, r10
    r12 = v5650;

    // 0x140aa1d4e: or r8, r12
    r8 = v6298;

    // 0x140aa1d51: or r12, qword ptr [rbp - 0x20]
    r12 = v5611;

    // 0x140aa1d59: add rdx, rax
    rdx = v6220;

    // 0x140aa1d66: lea rax, [rsi + r9]
    rax = t79;

    // 0x140aa1d6a: add rax, 0xded6b
    rax = t80;

    // 0x140aa1d74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140aa1d8c: add rdx, qword ptr [rbp - 0x10]
    rdx = t81;

    // 0x140aa1da8: imul r9, qword ptr [rbp - 0x28]
    r9 = t82;

    // 0x140aa1dad: lea rax, [r9 + rsi]
    rax = t83;

    // 0x140aa1db1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4697;

    // 0x140aa1db5: imul rax, rsi
    rax = v6411;

    // 0x140aa1dbd: mov rax, rsi
    rax = v6413;

    // 0x140aa1dc0: or rax, r14
    rax = v6430;

    // 0x140aa1dc3: or r12, rax
    r12 = v6432;

    // 0x140aa1dc6: mov rsi, qword ptr [rbp - 8]
    rsi = v5116;

    // 0x140aa1dca: or r12, rsi
    r12 = v6439;

    // 0x140aa1dcd: imul rdx, r12
    rdx = v6387;

    // 0x140aa1dd1: add rcx, rdx
    rcx = t84;

    // 0x140aa1dd8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3775;

    // 0x140aa1ddf: sub rdx, rdi
    rdx = t85;

    // 0x140aa1dec: add rcx, rdx
    rcx = t86;

    // 0x140aa1dfc: imul rcx, r8
    rcx = v6490;

    // 0x140aa1e00: add rdx, rcx
    rdx = t87;

    // 0x140aa1e0a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3790;

    // 0x140aa1e11: sub rdx, rbx
    rdx = t88;

    // 0x140aa1e1e: add rcx, rdx
    rcx = t89;

    // 0x140aa1e2e: imul rcx, r12
    rcx = v6543;

    // 0x140aa1e32: add rdx, rcx
    rdx = t90;

    // 0x140aa1e46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x140aa1e4e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4495;

    // 0x140aa1e55: add rdx, rbx
    rdx = v6592;

    // 0x140aa1e58: or rax, rsi
    rax = v6432;

    // 0x140aa1e5b: imul rax, rdx
    rax = v6594;

    // 0x140aa1e5f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2937;

    // 0x140aa1e79: add rcx, rbx
    rcx = v6592;

    // 0x140aa1e7c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5611;

    // 0x140aa1e84: sub rcx, rdi
    rcx = v6641;

    // 0x140aa1e8a: sub rdx, rdi
    rdx = v6594;

    // 0x140aa1e90: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3901;

    // 0x140aa1e9a: add rax, rdi
    rax = v6651;

    // 0x140aa1e9d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5650;

    // 0x140aa1ea5: sub rdx, rcx
    rdx = v6679;

    // 0x140aa1ea8: add rax, rcx
    rax = v6707;

    // 0x140aa1eab: mov r11, qword ptr [rbp - 0x98]
    r11 = v3657;

    // 0x140aa1eb6: add rax, rdx
    rax = v6729;

    // 0x140aa1ec0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3816;

    // 0x140aa1ec7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6269;

    // 0x140aa1ecb: sub rcx, rdx
    rcx = t91;

    // 0x140aa1ed8: add rax, rcx
    rax = t92;

    // 0x140aa1edb: imul rax, r8
    rax = v6766;

    // 0x140aa1eec: add rcx, rax
    rcx = t93;

    // 0x140aa1ef6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3721;

    // 0x140aa1f04: imul r12, qword ptr [rbp - 0xf0]
    r12 = v4514;

    // 0x140aa1f0c: add r12, rbx
    r12 = t94;

    // 0x140aa1f16: mov r12, r10
    r12 = v6361;

    // 0x140aa1f19: mov rax, qword ptr [rbp - 0x88]
    rax = v4533;

    // 0x140aa1f20: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5953;

    // 0x140aa1f24: add rax, rcx
    rax = t95;

    // 0x140aa1f27: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5495;

    // 0x140aa1f2e: sub rdx, rax
    rdx = t96;

    // 0x140aa1f3b: add rcx, rdx
    rcx = t97;

    // 0x140aa1f3e: mov r10, qword ptr [rbp - 0x70]
    r10 = v5466;

    // 0x140aa1f46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5994;

    // 0x140aa1f4a: sub rsi, rcx
    rsi = v6883;

    // 0x140aa1f57: add rdx, rsi
    rdx = t98;

    // 0x140aa1f5a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5706;

    // 0x140aa1f5e: sub rsi, rax
    rsi = t99;

    // 0x140aa1f61: mov rbx, r14
    rbx = v6649;

    // 0x140aa1f68: sub rsi, rcx
    rsi = v6905;

    // 0x140aa1f6b: sub rsi, rdx
    rsi = v6919;

    // 0x140aa1f78: add rax, rsi
    rax = t100;

    // 0x140aa1f7f: sub r13, rcx
    r13 = v6013;

    // 0x140aa1f82: sub r13, rdx
    r13 = v6949;

    // 0x140aa1f85: sub r13, rax
    r13 = v6957;

    // 0x140aa1f92: add rsi, r13
    rsi = t101;

    // 0x140aa1f95: mov r14, qword ptr [rbp - 0x58]
    r14 = v5844;

    // 0x140aa1f99: add r14, qword ptr [rbp - 0xa8]
    r14 = t102;

    // 0x140aa1fa0: add r14, qword ptr [rbp - 0x50]
    r14 = v6985;

    // 0x140aa1fa4: add r14, rcx
    r14 = v6993;

    // 0x140aa1fa7: add r14, rdx
    r14 = v7001;

    // 0x140aa1faa: add r14, rax
    r14 = v7009;

    // 0x140aa1fb7: add rax, r14
    rax = t103;

    // 0x140aa1fbe: add rax, rsi
    rax = v7027;

    // 0x140aa1fc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v6415;

    // 0x140aa1fcd: sub r9, r14
    r9 = t104;

    // 0x140aa1fda: add rax, r9
    rax = t105;

    // 0x140aa1fe2: sub r9, rax
    r9 = v7060;

    // 0x140aa1fef: add rcx, r9
    rcx = t106;

    // 0x140aa1ff6: sub r9, rcx
    r9 = v7082;

    // 0x140aa1ff9: mov r10, rcx
    r10 = v7100;

    // 0x140aa2006: add rcx, r9
    rcx = t107;

    // 0x140aa200d: sub r9, rcx
    r9 = v7104;

    // 0x140aa201a: add rdx, r9
    rdx = t108;

    // 0x140aa2021: sub r9, rdx
    r9 = v7128;

    // 0x140aa202e: add rsi, r9
    rsi = t109;

    // 0x140aa2035: add r15, r14
    r15 = t110;

    // 0x140aa2038: add r15, rax
    r15 = v7172;

    // 0x140aa203b: add r15, r10
    r15 = v7180;

    // 0x140aa203e: add r15, rcx
    r15 = v7188;

    // 0x140aa2041: add r15, rdx
    r15 = v7196;

    // 0x140aa2044: add r15, rsi
    r15 = v7204;

    // 0x140aa2051: add rax, r15
    rax = t111;

    // 0x140aa2054: add rax, qword ptr [rbp - 0x30]
    rax = t112;

    // 0x140aa205f: pop rbp
    rbp = v2057;

    // 0x140aa1190: mov rbp, rsp
    rbp = v7251;

    // 0x140aa119a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140aa11a6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6733;

    // 0x140aa11ae: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7039;

    // 0x140aa11c0: xor r9, rdx
    r9 = t113;

    // 0x140aa11e3: seta cl
    rcx = t114;

    // 0x140aa11e6: mov r10, rcx
    r10 = v7330;

    // 0x140aa11f7: mov rax, r8
    rax = v7347;

    // 0x140aa11fa: sub rax, r9
    rax = t115;

    // 0x140aa1207: add rcx, rax
    rcx = t116;

    // 0x140aa120a: imul rcx, r10
    rcx = t117;

    // 0x140aa120e: add r9, rdi
    r9 = t118;

    // 0x140aa1211: add r9, rcx
    r9 = t119;

    // 0x140aa121e: mov r10, rdx
    r10 = v7288;

    // 0x140aa1221: xor rax, rdx
    rax = t120;

    // 0x140aa122e: add r11, rax
    r11 = t121;

    // 0x140aa123b: xor rax, rdx
    rax = t122;

    // 0x140aa1254: setb cl
    rcx = t123;

    // 0x140aa1276: mov rbx, rsi
    rbx = v7286;

    // 0x140aa1279: xor rbx, rax
    rbx = v7480;

    // 0x140aa1280: mov rcx, rbx
    rcx = v7491;

    // 0x140aa1287: mov rdx, rbx
    rdx = v7491;

    // 0x140aa129e: mov r14, rsi
    r14 = v7286;

    // 0x140aa12a1: xor r14, rbx
    r14 = v7527;

    // 0x140aa12a8: mov rcx, r14
    rcx = v7538;

    // 0x140aa12af: mov r15, r14
    r15 = v7538;

    // 0x140aa12c7: mov rax, rdx
    rax = v7567;

    // 0x140aa12ea: mov r14, rsi
    r14 = v7286;

    // 0x140aa12ed: xor r14, rbx
    r14 = v7620;

    // 0x140aa12f4: mov rcx, r14
    rcx = v7631;

    // 0x140aa12fb: mov r15, r14
    r15 = v7631;

    // 0x140aa1333: mov r15, rsi
    r15 = v7286;

    // 0x140aa133a: xor r15, r14
    r15 = v7718;

    // 0x140aa1341: mov rcx, r15
    rcx = v7740;

    // 0x140aa134f: mov r12, r15
    r12 = v7740;

    // 0x140aa138e: mov r12, rax
    r12 = v7837;

    // 0x140aa1391: mov r13, rax
    r13 = v7837;

    // 0x140aa1394: xor r12, r14
    r12 = v7839;

    // 0x140aa139b: mov rcx, r12
    rcx = v7852;

    // 0x140aa13a2: mov rdi, r12
    rdi = v7852;

    // 0x140aa13bd: xor rax, r12
    rax = v7892;

    // 0x140aa13c4: mov rcx, rax
    rcx = v7901;

    // 0x140aa13cb: mov r14, rax
    r14 = v7901;

    // 0x140aa13e9: mov rax, r13
    rax = v7843;

    // 0x140aa13f0: xor rax, rsi
    rax = v7948;

    // 0x140aa13f7: mov rcx, rax
    rcx = v7970;

    // 0x140aa13fe: mov r12, rax
    r12 = v7970;

    // 0x140aa1433: or rax, rcx
    rax = v8001;

    // 0x140aa1443: mov r14, r13
    r14 = v7843;

    // 0x140aa1446: xor r14, rsi
    r14 = v8055;

    // 0x140aa144d: mov rcx, r14
    rcx = v8066;

    // 0x140aa1454: mov r12, r14
    r12 = v8066;

    // 0x140aa1465: mov r13b, byte ptr [rbp - 0x18]
    r13 = t124;

    // 0x140aa1469: and al, r13b
    rax = t125;

    // 0x140aa1484: movzx eax, al
    rax = t126;

    // 0x140aa1487: and ecx, eax
    rcx = t127;

    // 0x140aa1490: or rdx, qword ptr [rbp - 0x30]
    rdx = t128;

    // 0x140aa1494: or rdx, rbx
    rdx = t129;

    // 0x140aa1497: or rdx, r15
    rdx = t130;

    // 0x140aa149a: or rdx, rcx
    rdx = t131;

    // 0x140aa14a7: imul rax, rdx
    rax = t132;

    // 0x140aa14b5: add rcx, rax
    rcx = t133;

    // 0x140aa14b8: mov rax, qword ptr [rbp - 0xa0]
    rax = v6843;

    // 0x140aa14ce: mov rcx, qword ptr [rax]
    rcx = v6342;

    // 0x140aa14d8: mov r15, qword ptr [rax + 8]
    r15 = v6330;

    // 0x140aa14e3: mov rcx, qword ptr [rax + 0x30]
    rcx = v6459;

    // 0x140aa14eb: mov rcx, qword ptr [rax + 0x88]
    rcx = v6512;

    // 0x140aa14f9: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x140aa1500: mov rcx, qword ptr [rax + 0xe8]
    rcx = v6565;

    // 0x140aa150e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140aa1519: mov rcx, qword ptr [rax + 0x100]
    rcx = v6788;

    // 0x140aa1527: mov rbx, qword ptr [rax + 0x170]
    rbx = v6824;

    // 0x140aa1546: xor rax, r10
    rax = t134;

    // 0x140aa1549: mov rcx, r8
    rcx = v7347;

    // 0x140aa154c: sub rcx, rax
    rcx = t135;

    // 0x140aa1559: add rdx, rcx
    rdx = t136;

    // 0x140aa155c: mov r14, qword ptr [rbp - 0x20]
    r14 = v7330;

    // 0x140aa1560: imul rdx, r14
    rdx = t137;

    // 0x140aa1564: mov r9, qword ptr [rbp - 0x28]
    r9 = v7273;

    // 0x140aa1568: add rax, r9
    rax = t138;

    // 0x140aa156b: add rax, rdx
    rax = t139;

    // 0x140aa1578: mov r11, qword ptr [rbp - 0x90]
    r11 = v7418;

    // 0x140aa157f: add rdx, r11
    rdx = t140;

    // 0x140aa1590: mov rsi, rdx
    rsi = v8385;

    // 0x140aa15a4: xor rax, r10
    rax = t141;

    // 0x140aa15a7: mov rcx, r8
    rcx = v7347;

    // 0x140aa15aa: sub rcx, rax
    rcx = t142;

    // 0x140aa15b7: add rdx, rcx
    rdx = t143;

    // 0x140aa15ba: imul rdx, r14
    rdx = t144;

    // 0x140aa15be: add rax, r9
    rax = t145;

    // 0x140aa15c1: add rax, rdx
    rax = t146;

    // 0x140aa15dc: xor rax, r10
    rax = t147;

    // 0x140aa15df: mov rcx, r8
    rcx = v7347;

    // 0x140aa15e2: sub rcx, rax
    rcx = t148;

    // 0x140aa15ef: add rdx, rcx
    rdx = t149;

    // 0x140aa15f2: imul rdx, r14
    rdx = t150;

    // 0x140aa15f6: add rax, r9
    rax = t151;

    // 0x140aa15f9: add rax, rdx
    rax = t152;

    // 0x140aa15fc: mov ecx, r10d
    rcx = t153;

    // 0x140aa15ff: xor ecx, 0xe71dfcb7
    rcx = t154;

    // 0x140aa1605: add ecx, 0xd3e8c2b8
    rcx = t155;

    // 0x140aa1622: xor rax, r10
    rax = t156;

    // 0x140aa1625: sub r8, rax
    r8 = t157;

    // 0x140aa1632: add rcx, r8
    rcx = t158;

    // 0x140aa1635: add rax, r9
    rax = t159;

    // 0x140aa1638: imul rcx, r14
    rcx = t160;

    // 0x140aa163c: add rax, rcx
    rax = t161;

    // 0x140aa1649: xor rcx, r10
    rcx = t162;

    // 0x140aa1660: add rdx, rcx
    rdx = t163;

    // 0x140aa167b: xor rax, r10
    rax = t164;

    // 0x140aa168c: sub rcx, rax
    rcx = t165;

    // 0x140aa1699: add rsi, rcx
    rsi = t166;

    // 0x140aa169c: mov cl, byte ptr [rbp - 8]
    rcx = t167;

    // 0x140aa169f: or cl, r13b
    rcx = t168;

    // 0x140aa16a2: movzx ecx, cl
    rcx = t169;

    // 0x140aa16a5: imul rsi, rcx
    rsi = t170;

    // 0x140aa16a9: add rax, r12
    rax = t171;

    // 0x140aa16b6: imul rdx, r15
    rdx = t172;

    // 0x140aa16c4: mov r8, rdx
    r8 = v8732;

    // 0x140aa16c7: xor r8, rdi
    r8 = t173;

    // 0x140aa16ca: imul r8, rdi
    r8 = t174;

    // 0x140aa16ce: mov rcx, r8
    rcx = v8747;

    // 0x140aa16d1: shr rcx, 0x3c
    rcx = t175;

    // 0x140aa16d5: mov r9, r8
    r9 = v8747;

    // 0x140aa16d8: shr r9, 0x20
    r9 = t176;

    // 0x140aa16dc: shr r9, cl
    r9 = t177;

    // 0x140aa16df: add rax, rsi
    rax = t178;

    // 0x140aa16e2: xor r9, r8
    r9 = t179;

    // 0x140aa16e5: imul r9, rdi
    r9 = t180;

    // 0x140aa16e9: mov r15, r9
    r15 = v8791;

    // 0x140aa16f6: mov r8, rdx
    r8 = v8732;

    // 0x140aa16f9: xor r8, rdi
    r8 = t181;

    // 0x140aa16fc: imul r8, rdi
    r8 = t182;

    // 0x140aa1700: mov rcx, r8
    rcx = v8808;

    // 0x140aa1703: shr rcx, 0x3c
    rcx = t183;

    // 0x140aa1707: mov rsi, r8
    rsi = v8808;

    // 0x140aa170a: shr rsi, 0x20
    rsi = t184;

    // 0x140aa170e: shr rsi, cl
    rsi = t185;

    // 0x140aa1711: xor rsi, r8
    rsi = t186;

    // 0x140aa171e: mov r10, rdx
    r10 = v8732;

    // 0x140aa1721: xor r10, r9
    r10 = t187;

    // 0x140aa1724: imul r10, r9
    r10 = t188;

    // 0x140aa1728: mov rcx, r10
    rcx = v8855;

    // 0x140aa172b: shr rcx, 0x3c
    rcx = t189;

    // 0x140aa172f: mov r8, r10
    r8 = v8855;

    // 0x140aa1732: shr r8, 0x20
    r8 = t190;

    // 0x140aa1736: shr r8, cl
    r8 = t191;

    // 0x140aa1739: imul rsi, rdi
    rsi = t192;

    // 0x140aa173d: xor r8, r10
    r8 = t193;

    // 0x140aa1740: imul r8, r9
    r8 = t194;

    // 0x140aa1744: xor r8, rsi
    r8 = t195;

    // 0x140aa1751: mov r9, rdx
    r9 = v8732;

    // 0x140aa1754: xor r9, rdi
    r9 = t196;

    // 0x140aa1757: imul r9, rdi
    r9 = t197;

    // 0x140aa175b: mov rcx, r9
    rcx = v8917;

    // 0x140aa175e: shr rcx, 0x3c
    rcx = t198;

    // 0x140aa1762: mov r10, r9
    r10 = v8917;

    // 0x140aa1765: shr r10, 0x20
    r10 = t199;

    // 0x140aa1769: shr r10, cl
    r10 = t200;

    // 0x140aa1776: xor rcx, r8
    rcx = t201;

    // 0x140aa1779: xor r10, r9
    r10 = t202;

    // 0x140aa177c: imul r10, rdi
    r10 = t203;

    // 0x140aa1780: xor r10, rsi
    r10 = t204;

    // 0x140aa178d: xor r8, r10
    r8 = t205;

    // 0x140aa179a: sub rdi, r11
    rdi = t206;

    // 0x140aa17a4: add rbx, rdi
    rbx = t207;

    // 0x140aa17ae: xor r15, rsi
    r15 = t208;

    // 0x140aa17c2: add rdi, r15
    rdi = t209;

    // 0x140aa17c7: or r8, rcx
    r8 = t210;

    // 0x140aa17ca: sete bl
    rbx = t211;

    // 0x140aa17d7: xor rdx, r8
    rdx = t212;

    // 0x140aa17da: imul rdx, r8
    rdx = t213;

    // 0x140aa17de: mov rcx, rdx
    rcx = v9075;

    // 0x140aa17e1: shr rcx, 0x3c
    rcx = t214;

    // 0x140aa17e5: mov r9, rdx
    r9 = v9075;

    // 0x140aa17e8: shr r9, 0x20
    r9 = t215;

    // 0x140aa17ec: shr r9, cl
    r9 = t216;

    // 0x140aa17ef: xor r9, rdx
    r9 = t217;

    // 0x140aa17f2: imul r9, r8
    r9 = t218;

    // 0x140aa17f6: xor r9, rsi
    r9 = t219;

    // 0x140aa180b: sete cl
    rcx = t220;

    // 0x140aa180e: and ecx, ebx
    rcx = t221;

    // 0x140aa1810: mov rdx, rcx
    rdx = v9137;

    // 0x140aa1825: imul rdi, rdx
    rdi = t222;

    // 0x140aa1829: mov ecx, r14d
    rcx = t223;

    // 0x140aa182c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v7397;

    // 0x140aa1833: and cl, r12b
    rcx = t224;

    // 0x140aa1840: sub rdx, rdi
    rdx = t225;

    // 0x140aa1843: movzx ecx, cl
    rcx = t226;

    // 0x140aa184a: imul rdx, rcx
    rdx = t227;

    // 0x140aa184e: add rdx, rdi
    rdx = t228;

    // 0x140aa1851: mov r15, rdx
    r15 = v9206;

    // 0x140aa1877: mov rdi, rax
    rdi = v9253;

    // 0x140aa1881: mov rcx, rdi
    rcx = v9266;

    // 0x140aa1888: mov r8, rdi
    r8 = v9266;

    // 0x140aa189c: mov r10, rax
    r10 = v9253;

    // 0x140aa18a6: mov rcx, r10
    rcx = v9306;

    // 0x140aa18ad: mov rdx, r10
    rdx = v9306;

    // 0x140aa18c8: mov rdi, r8
    rdi = v9357;

    // 0x140aa18cb: sub rdi, r15
    rdi = t229;

    // 0x140aa18d8: mov r10, rax
    r10 = v9253;

    // 0x140aa18e2: mov rcx, r10
    rcx = v9385;

    // 0x140aa18e9: mov rsi, r10
    rsi = v9385;

    // 0x140aa18fd: add r11, rdi
    r11 = t230;

    // 0x140aa1914: mov r9, rax
    r9 = v9253;

    // 0x140aa191e: mov rcx, r9
    rcx = v9453;

    // 0x140aa1925: mov r10, r9
    r10 = v9453;

    // 0x140aa196a: mov rcx, rax
    rcx = v9536;

    // 0x140aa1971: mov rdi, rax
    rdi = v9536;

    // 0x140aa1988: mov r13, r14
    r13 = v8357;

    // 0x140aa19a5: mov rbx, rcx
    rbx = v9608;

    // 0x140aa19b6: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7286;

    // 0x140aa19ba: mov r9, rdi
    r9 = v9630;

    // 0x140aa19bd: xor r9, rsi
    r9 = v9628;

    // 0x140aa19c4: mov rcx, r9
    rcx = v9641;

    // 0x140aa19cb: mov rax, r9
    rax = v9641;

    // 0x140aa19df: mov r10, rdi
    r10 = v9630;

    // 0x140aa19e2: xor r10, r14
    r10 = v9670;

    // 0x140aa19e9: mov rcx, r10
    rcx = v9681;

    // 0x140aa19f0: mov rdx, r10
    rdx = v9681;

    // 0x140aa1a22: mov r9, rdi
    r9 = v9630;

    // 0x140aa1a25: xor r9, rax
    r9 = v9748;

    // 0x140aa1a2c: mov rcx, r9
    rcx = v9759;

    // 0x140aa1a33: mov r10, r9
    r10 = v9759;

    // 0x140aa1a6b: mov r9, rdi
    r9 = v9630;

    // 0x140aa1a6e: mov rbx, rdi
    rbx = v9630;

    // 0x140aa1a71: xor r9, rsi
    r9 = v9835;

    // 0x140aa1a78: mov rcx, r9
    rcx = v9848;

    // 0x140aa1a7f: mov r10, r9
    r10 = v9848;

    // 0x140aa1aa6: mov rdi, rsi
    rdi = v9912;

    // 0x140aa1ab3: mov r9, rbx
    r9 = v9839;

    // 0x140aa1ab6: xor r9, rsi
    r9 = v9916;

    // 0x140aa1abd: mov rcx, r9
    rcx = v9927;

    // 0x140aa1ac4: mov r10, r9
    r10 = v9927;

    // 0x140aa1ae8: mov rax, r10
    rax = v9987;

    // 0x140aa1aeb: sub rax, r15
    rax = t231;

    // 0x140aa1aee: sub rax, r11
    rax = v10007;

    // 0x140aa1afb: add rsi, rax
    rsi = t232;

    // 0x140aa1b02: mov eax, r12d
    rax = t233;

    // 0x140aa1b05: mov r13, r12
    r13 = v9168;

    // 0x140aa1b08: mov cl, byte ptr [rbp - 0x18]
    rcx = t124;

    // 0x140aa1b0b: and al, cl
    rax = t234;

    // 0x140aa1b18: add rdx, r15
    rdx = v9214;

    // 0x140aa1b33: sub r9, rdx
    r9 = t235;

    // 0x140aa1b36: movzx eax, al
    rax = t236;

    // 0x140aa1b3d: imul r9, rax
    r9 = t237;

    // 0x140aa1b41: mov rax, qword ptr [rbp - 0x48]
    rax = v7698;

    // 0x140aa1b51: mov r10, qword ptr [rbp - 0x68]
    r10 = v7822;

    // 0x140aa1b62: xor rbx, rax
    rbx = v10152;

    // 0x140aa1b69: mov rcx, rbx
    rcx = v10161;

    // 0x140aa1b70: mov rdi, rbx
    rdi = v10161;

    // 0x140aa1b77: shr rdi, cl
    rdi = v10176;

    // 0x140aa1b89: mov rax, rdi
    rax = v10201;

    // 0x140aa1b8c: sub rax, r15
    rax = t238;

    // 0x140aa1b8f: sub rax, r11
    rax = v10221;

    // 0x140aa1b92: sub rax, rsi
    rax = v10229;

    // 0x140aa1b95: mov rbx, rsi
    rbx = v10033;

    // 0x140aa1b98: sub rax, r9
    rax = t239;

    // 0x140aa1ba5: add r12, rax
    r12 = t240;

    // 0x140aa1ba8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7843;

    // 0x140aa1bac: xor rdx, r14
    rdx = v9670;

    // 0x140aa1bb3: mov rcx, rdx
    rcx = v10274;

    // 0x140aa1bba: mov rax, rdx
    rax = v10274;

    // 0x140aa1bdc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9022;

    // 0x140aa1be3: sub rdx, rsi
    rdx = t241;

    // 0x140aa1be6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9189;

    // 0x140aa1bea: imul rdx, rdi
    rdx = t242;

    // 0x140aa1bee: lea rcx, [rsi + rdx]
    rcx = t243;

    // 0x140aa1bf6: sub r8, rcx
    r8 = t244;

    // 0x140aa1c03: add rcx, r8
    rcx = t245;

    // 0x140aa1c10: mov r8, r13
    r8 = v10040;

    // 0x140aa1c13: xor r11, r13
    r11 = t246;

    // 0x140aa1c16: mov r14, qword ptr [rbp - 0x10]
    r14 = v8246;

    // 0x140aa1c1a: mov r13, qword ptr [rbp - 0x40]
    r13 = v8272;

    // 0x140aa1c1e: sub r14, r13
    r14 = t247;

    // 0x140aa1c21: sub r14, r11
    r14 = t248;

    // 0x140aa1c28: add r11, r13
    r11 = t249;

    // 0x140aa1c2f: mov r11, qword ptr [rbp - 8]
    r11 = v9608;

    // 0x140aa1c3b: add rdx, rcx
    rdx = v10335;

    // 0x140aa1c4c: imul r15, qword ptr [rbp - 0x28]
    r15 = t250;

    // 0x140aa1c51: add r15, r13
    r15 = t251;

    // 0x140aa1c54: sub r13, rsi
    r13 = t252;

    // 0x140aa1c57: sub r13, rdx
    r13 = t253;

    // 0x140aa1c5e: add r13, rax
    r13 = t254;

    // 0x140aa1c61: sub rax, qword ptr [rbp - 0xc8]
    rax = t255;

    // 0x140aa1c68: sub rax, qword ptr [rbp - 0xb0]
    rax = v10516;

    // 0x140aa1c6f: sub rax, rbx
    rax = v10524;

    // 0x140aa1c7a: sub rax, r9
    rax = t256;

    // 0x140aa1c7d: sub rax, r12
    rax = v10555;

    // 0x140aa1c8a: add rcx, rax
    rcx = t257;

    // 0x140aa1c8d: mov rax, qword ptr [rbp - 0xc0]
    rax = v10064;

    // 0x140aa1c94: add rax, qword ptr [rbp - 0xa8]
    rax = t258;

    // 0x140aa1c9b: add rax, r9
    rax = t259;

    // 0x140aa1c9e: add rax, r12
    rax = v10591;

    // 0x140aa1ca1: mov r12, qword ptr [rbp - 0x98]
    r12 = v8141;

    // 0x140aa1ca8: imul rcx, r12
    rcx = t260;

    // 0x140aa1cac: add rax, rcx
    rax = t261;

    // 0x140aa1caf: mov r9, rax
    r9 = v10613;

    // 0x140aa1cbc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8233;

    // 0x140aa1cc3: imul rcx, rsi
    rcx = t262;

    // 0x140aa1cc7: mov rax, qword ptr [rbp - 0x60]
    rax = v8287;

    // 0x140aa1ccb: sub rcx, rax
    rcx = t263;

    // 0x140aa1cce: mov rdx, rdi
    rdx = v10333;

    // 0x140aa1cd1: imul rdx, rcx
    rdx = t264;

    // 0x140aa1cd5: sub rsi, rax
    rsi = t265;

    // 0x140aa1cd8: add rax, rdx
    rax = t266;

    // 0x140aa1cdb: sub rsi, rdx
    rsi = t267;

    // 0x140aa1cde: sub rcx, rdx
    rcx = t268;

    // 0x140aa1ce1: mov rdx, r11
    rdx = v10431;

    // 0x140aa1ce8: add rax, rdx
    rax = v10655;

    // 0x140aa1ceb: sub rcx, rdx
    rcx = v10671;

    // 0x140aa1cee: sub rsi, rdx
    rsi = v10663;

    // 0x140aa1cf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v9958;

    // 0x140aa1cf9: add rax, rcx
    rax = v10685;

    // 0x140aa1cfc: sub rsi, rcx
    rsi = v10701;

    // 0x140aa1cff: mov rdx, rsi
    rdx = v10723;

    // 0x140aa1d0c: mov rcx, r8
    rcx = v10372;

    // 0x140aa1d0f: xor rdi, r8
    rdi = t269;

    // 0x140aa1d1c: xor rbx, r8
    rbx = t270;

    // 0x140aa1d29: xor r11, r8
    r11 = t271;

    // 0x140aa1d36: xor rsi, r8
    rsi = t272;

    // 0x140aa1d3d: not cl
    rcx = t273;

    // 0x140aa1d3f: movzx r8d, cl
    r8 = t274;

    // 0x140aa1d43: and r8d, 1
    r8 = t275;

    // 0x140aa1d47: or r8, qword ptr [rbp - 0x30]
    r8 = t276;

    // 0x140aa1d4b: or r12, r10
    r12 = v10607;

    // 0x140aa1d4e: or r8, r12
    r8 = t277;

    // 0x140aa1d51: or r12, qword ptr [rbp - 0x20]
    r12 = t278;

    // 0x140aa1d55: imul rdx, r12
    rdx = t279;

    // 0x140aa1d59: add rdx, rax
    rdx = t280;

    // 0x140aa1d66: lea rax, [rsi + r9]
    rax = t281;

    // 0x140aa1d6a: add rax, 0xded6b
    rax = t282;

    // 0x140aa1d74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v6843;

    // 0x140aa1d8c: add rdx, qword ptr [rbp - 0x10]
    rdx = t283;

    // 0x140aa1d9a: add rcx, qword ptr [rbp - 0x48]
    rcx = t284;

    // 0x140aa1da8: imul r9, qword ptr [rbp - 0x28]
    r9 = t285;

    // 0x140aa1dad: lea rax, [r9 + rsi]
    rax = t286;

    // 0x140aa1db1: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9189;

    // 0x140aa1db5: imul rax, rsi
    rax = t287;

    // 0x140aa1dbd: mov rax, rsi
    rax = v10911;

    // 0x140aa1dc0: or rax, r14
    rax = v10928;

    // 0x140aa1dc3: or r12, rax
    r12 = t288;

    // 0x140aa1dc6: mov rsi, qword ptr [rbp - 8]
    rsi = v9608;

    // 0x140aa1dca: or r12, rsi
    r12 = v10937;

    // 0x140aa1dcd: imul rdx, r12
    rdx = t289;

    // 0x140aa1dd1: add rcx, rdx
    rcx = t290;

    // 0x140aa1dd8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8259;

    // 0x140aa1ddf: sub rdx, rdi
    rdx = t291;

    // 0x140aa1dec: add rcx, rdx
    rcx = t292;

    // 0x140aa1df9: add rdx, rdi
    rdx = t293;

    // 0x140aa1dfc: imul rcx, r8
    rcx = t294;

    // 0x140aa1e00: add rdx, rcx
    rdx = t295;

    // 0x140aa1e0a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8274;

    // 0x140aa1e11: sub rdx, rbx
    rdx = t296;

    // 0x140aa1e1e: add rcx, rdx
    rcx = t297;

    // 0x140aa1e2b: add rdx, rbx
    rdx = t298;

    // 0x140aa1e2e: imul rcx, r12
    rcx = t299;

    // 0x140aa1e32: add rdx, rcx
    rdx = t300;

    // 0x140aa1e46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7286;

    // 0x140aa1e4e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v8984;

    // 0x140aa1e55: add rdx, rbx
    rdx = v11090;

    // 0x140aa1e58: or rax, rsi
    rax = v10930;

    // 0x140aa1e5b: imul rax, rdx
    rax = t301;

    // 0x140aa1e5f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7418;

    // 0x140aa1e66: add rdi, rax
    rdi = t302;

    // 0x140aa1e69: sub r11, rdi
    r11 = t303;

    // 0x140aa1e76: add rdi, r11
    rdi = t304;

    // 0x140aa1e79: add rcx, rbx
    rcx = v11090;

    // 0x140aa1e7c: mov r14, qword ptr [rbp - 0x20]
    r14 = v10106;

    // 0x140aa1e80: imul rdi, r14
    rdi = t305;

    // 0x140aa1e84: sub rcx, rdi
    rcx = t306;

    // 0x140aa1e87: sub rcx, rax
    rcx = t307;

    // 0x140aa1e8a: sub rdx, rdi
    rdx = t308;

    // 0x140aa1e8d: sub rdx, rax
    rdx = t309;

    // 0x140aa1e90: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v8385;

    // 0x140aa1e97: add rax, rbx
    rax = t310;

    // 0x140aa1e9a: add rax, rdi
    rax = t311;

    // 0x140aa1e9d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10145;

    // 0x140aa1ea5: sub rdx, rcx
    rdx = v11177;

    // 0x140aa1ea8: add rax, rcx
    rax = v11195;

    // 0x140aa1eab: mov r11, qword ptr [rbp - 0x98]
    r11 = v8141;

    // 0x140aa1eb2: imul rdx, r11
    rdx = t312;

    // 0x140aa1eb6: add rax, rdx
    rax = t313;

    // 0x140aa1ec0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8300;

    // 0x140aa1ec7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10764;

    // 0x140aa1ecb: sub rcx, rdx
    rcx = t314;

    // 0x140aa1ed8: add rax, rcx
    rax = t315;

    // 0x140aa1edb: imul rax, r8
    rax = t316;

    // 0x140aa1ee9: add rcx, rdx
    rcx = t317;

    // 0x140aa1eec: add rcx, rax
    rcx = t318;

    // 0x140aa1ef6: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8205;

    // 0x140aa1f04: imul r12, qword ptr [rbp - 0xf0]
    r12 = t319;

    // 0x140aa1f0c: add r12, rbx
    r12 = t320;

    // 0x140aa1f16: mov r12, r10
    r12 = v10859;

    // 0x140aa1f19: mov rax, qword ptr [rbp - 0x88]
    rax = v9022;

    // 0x140aa1f20: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10448;

    // 0x140aa1f24: add rax, rcx
    rax = t321;

    // 0x140aa1f27: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9987;

    // 0x140aa1f2e: sub rdx, rax
    rdx = t322;

    // 0x140aa1f3b: add rcx, rdx
    rcx = t323;

    // 0x140aa1f3e: mov r10, qword ptr [rbp - 0x70]
    r10 = v9958;

    // 0x140aa1f46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10489;

    // 0x140aa1f4a: sub rsi, rcx
    rsi = v11381;

    // 0x140aa1f57: add rdx, rsi
    rdx = t324;

    // 0x140aa1f5a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10201;

    // 0x140aa1f5e: sub rsi, rax
    rsi = t325;

    // 0x140aa1f61: mov rbx, r14
    rbx = v11147;

    // 0x140aa1f64: imul rdx, r14
    rdx = t326;

    // 0x140aa1f68: sub rsi, rcx
    rsi = v11403;

    // 0x140aa1f6b: sub rsi, rdx
    rsi = t327;

    // 0x140aa1f78: add rax, rsi
    rax = t328;

    // 0x140aa1f7f: sub r13, rcx
    r13 = v10508;

    // 0x140aa1f82: sub r13, rdx
    r13 = t329;

    // 0x140aa1f85: sub r13, rax
    r13 = v11455;

    // 0x140aa1f92: add rsi, r13
    rsi = t330;

    // 0x140aa1f95: mov r14, qword ptr [rbp - 0x58]
    r14 = v10339;

    // 0x140aa1f99: add r14, qword ptr [rbp - 0xa8]
    r14 = t331;

    // 0x140aa1fa0: add r14, qword ptr [rbp - 0x50]
    r14 = v11483;

    // 0x140aa1fa4: add r14, rcx
    r14 = v11491;

    // 0x140aa1fa7: add r14, rdx
    r14 = t332;

    // 0x140aa1faa: add r14, rax
    r14 = v11507;

    // 0x140aa1fb7: add rax, r14
    rax = t333;

    // 0x140aa1fba: imul rsi, r11
    rsi = t334;

    // 0x140aa1fbe: add rax, rsi
    rax = t335;

    // 0x140aa1fc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v10913;

    // 0x140aa1fcd: sub r9, r14
    r9 = t336;

    // 0x140aa1fda: add rax, r9
    rax = t337;

    // 0x140aa1fe2: sub r9, rax
    r9 = v11558;

    // 0x140aa1fef: add rcx, r9
    rcx = t338;

    // 0x140aa1ff6: sub r9, rcx
    r9 = v11580;

    // 0x140aa1ff9: mov r10, rcx
    r10 = v11598;

    // 0x140aa2006: add rcx, r9
    rcx = t339;

    // 0x140aa2009: imul rcx, rbx
    rcx = t340;

    // 0x140aa200d: sub r9, rcx
    r9 = t341;

    // 0x140aa201a: add rdx, r9
    rdx = t342;

    // 0x140aa2021: sub r9, rdx
    r9 = v11626;

    // 0x140aa202e: add rsi, r9
    rsi = t343;

    // 0x140aa2031: imul rsi, r11
    rsi = t344;

    // 0x140aa2035: add r15, r14
    r15 = t345;

    // 0x140aa2038: add r15, rax
    r15 = v11670;

    // 0x140aa203b: add r15, r10
    r15 = v11678;

    // 0x140aa203e: add r15, rcx
    r15 = t346;

    // 0x140aa2041: add r15, rdx
    r15 = v11694;

    // 0x140aa2044: add r15, rsi
    r15 = t347;

    // 0x140aa2051: add rax, r15
    rax = t348;

    // 0x140aa2054: add rax, qword ptr [rbp - 0x30]
    rax = t349;

    // 0x140aa205f: pop rbp
    rbp = v7246;

    // 0x14049a893: mov rsp, r12
    rsp = v11341;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10828;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10957;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11010;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11063;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11231;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11286;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11305;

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
    rdx = v11322;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v11792;

    // 0x1401c07ec: mov rsi, r8
    rsi = v11768;

    // 0x1401c07f4: mov r15, rcx
    r15 = v11762;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t155;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7408;

    // 0x1401c0824: mov r8, rbx
    r8 = v11963;

    // 0x1401c0827: imul r8, rdx
    r8 = t350;

    // 0x1401c082b: mov r13, r8
    r13 = v11973;

    // 0x1401c082e: shr r13, 0x20
    r13 = t351;

    // 0x1401c0832: mov rcx, r8
    rcx = v11973;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t352;

    // 0x1401c0839: shr r13, cl
    r13 = t353;

    // 0x1401c083c: xor r13, r8
    r13 = t354;

    // 0x1401c083f: imul r13, rdx
    r13 = t355;

    // 0x1401c0843: xor r13, rbx
    r13 = t356;

    // 0x1401c0850: imul rcx, r13
    rcx = t357;

    // 0x1401c085e: xor r14, rcx
    r14 = t358;

    // 0x1401c0861: imul r14, rax
    r14 = t359;

    // 0x1401c086f: imul rax, r13
    rax = t360;

    // 0x1401c087a: neg rax
    rax = t361;

    // 0x1401c088b: imul rax, r13
    rax = t362;

    // 0x1401c0896: neg rax
    rax = t363;

    // 0x1401c08a7: imul rax, r13
    rax = t364;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t365;

    // 0x1401c08b8: xor rbp, rax
    rbp = t366;

    // 0x1401c08bb: mov r9, rcx
    r9 = v12055;

    // 0x1401c08c5: imul r12, r13
    r12 = t367;

    // 0x1401c08d0: sub rax, r12
    rax = t368;

    // 0x1401c08d3: mov r8, rbp
    r8 = v12090;

    // 0x14014ff78: mov rsi, r8
    rsi = v12127;

    // 0x14014ff7b: mov rax, rcx
    rax = v12106;

    // 0x14014ff88: mov r10, rsi
    r10 = v12197;

    // 0x14014ff8b: imul r10, r8
    r10 = t369;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12205;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t370;

    // 0x14014ff96: mov rcx, r10
    rcx = v12205;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t371;

    // 0x14014ff9d: shr rbx, cl
    rbx = t372;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12073;

    // 0x14014ffa3: xor rbx, r10
    rbx = t373;

    // 0x14014ffa6: imul rbx, r8
    rbx = t374;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t375;

    // 0x14014ffb1: or rax, r9
    rax = v12099;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t376;

    // 0x14014ffc9: neg rcx
    rcx = t377;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t378;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t379;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t380;

    // 0x14014fff8: imul rdx, rbx
    rdx = t381;

    // 0x140150003: sub r9, rdx
    r9 = t382;

    // 0x140150006: mov rdx, rax
    rdx = v12261;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v12324;

    // 0x140097d94: mov rax, rcx
    rax = v12301;

    // 0x140097da1: mov r10, rcx
    r10 = v12301;

    // 0x140097da4: imul r10, rdx
    r10 = t383;

    // 0x140097da8: mov rsi, r10
    rsi = v12382;

    // 0x140097dab: shr rsi, 0x20
    rsi = t384;

    // 0x140097daf: mov rcx, r10
    rcx = v12382;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t385;

    // 0x140097db6: shr rsi, cl
    rsi = t386;

    // 0x140097db9: xor rsi, r10
    rsi = t387;

    // 0x140097dbc: imul rsi, rdx
    rsi = t388;

    // 0x140097dc0: xor rsi, rax
    rsi = t389;

    // 0x140097dcd: imul rax, rsi
    rax = t390;

    // 0x140097ddb: xor rcx, rax
    rcx = t391;

    // 0x140097de8: imul rax, rsi
    rax = t392;

    // 0x140097df6: xor r11, rax
    r11 = t393;

    // 0x140097e03: imul rax, rsi
    rax = t394;

    // 0x140097e11: xor rsi, rax
    rsi = t395;

    // 0x140097e14: mov r10, rcx
    r10 = v12437;

    // 0x140097e1c: mov rax, r10
    rax = v12474;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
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
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t410;
    *(uint8_t*)0x7fff001fee96 = t411;
    *(uint8_t*)0x7fff001fee95 = t412;
    *(uint8_t*)0x7fff001fee94 = t413;
    *(uint8_t*)0x7fff001fee93 = t414;
    *(uint8_t*)0x7fff001fee92 = t415;
    *(uint8_t*)0x7fff001fee91 = t416;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t417;
    *(uint8_t*)0x7fff001feece = t418;
    *(uint8_t*)0x7fff001feecd = t419;
    *(uint8_t*)0x7fff001feecc = t420;
    *(uint8_t*)0x7fff001feecb = t421;
    *(uint8_t*)0x7fff001feeca = t422;
    *(uint8_t*)0x7fff001feec9 = t423;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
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
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t438;
    *(uint8_t*)0x7fff001fef3e = t439;
    *(uint8_t*)0x7fff001fef3d = t440;
    *(uint8_t*)0x7fff001fef3c = t441;
    *(uint8_t*)0x7fff001fef3b = t442;
    *(uint8_t*)0x7fff001fef3a = t443;
    *(uint8_t*)0x7fff001fef39 = t444;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t445;
    *(uint8_t*)0x7fff001fef46 = t446;
    *(uint8_t*)0x7fff001fef45 = t447;
    *(uint8_t*)0x7fff001fef44 = t448;
    *(uint8_t*)0x7fff001fef43 = t449;
    *(uint8_t*)0x7fff001fef42 = t450;
    *(uint8_t*)0x7fff001fef41 = t451;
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
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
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
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t466;
    *(uint8_t*)0x7fff001fef9e = t467;
    *(uint8_t*)0x7fff001fef9d = t468;
    *(uint8_t*)0x7fff001fef9c = t469;
    *(uint8_t*)0x7fff001fef9b = t470;
    *(uint8_t*)0x7fff001fef9a = t471;
    *(uint8_t*)0x7fff001fef99 = t472;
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
    *(uint8_t*)0x7fff001fefb7 = t473;
    *(uint8_t*)0x7fff001fefb6 = t474;
    *(uint8_t*)0x7fff001fefb5 = t475;
    *(uint8_t*)0x7fff001fefb4 = t476;
    *(uint8_t*)0x7fff001fefb3 = t477;
    *(uint8_t*)0x7fff001fefb2 = t478;
    *(uint8_t*)0x7fff001fefb1 = t479;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403fad98: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14269727f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142697290: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa118f: push rbp
    *(uint8_t*)0x7fff001fee37 = t452;
    *(uint8_t*)0x7fff001fee36 = t453;
    *(uint8_t*)0x7fff001fee35 = t454;
    *(uint8_t*)0x7fff001fee34 = t455;
    *(uint8_t*)0x7fff001fee33 = t456;
    *(uint8_t*)0x7fff001fee32 = t457;
    *(uint8_t*)0x7fff001fee31 = t458;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa11a2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140aa11cd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1a3498ae31fe24e3;

    // 0x140aa11e0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1a3498ae31fe24e4;

    // 0x140aa11e9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2849;

    // 0x140aa123e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2937;

    // 0x140aa1251: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe06b6c1cffcb6265;

    // 0x140aa1257: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x140aa1265: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe06b6c1cffcb6266;

    // 0x140aa12d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3119;

    // 0x140aa130f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3108;

    // 0x140aa1322: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3217;

    // 0x140aa1336: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140aa1348: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140aa1372: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe29f17fa20130614;

    // 0x140aa1378: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3341;

    // 0x140aa13ec: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3362;

    // 0x140aa141c: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3407;

    // 0x140aa1479: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa1489: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3657;

    // 0x140aa14c7: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3721;

    // 0x140aa14d1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3736;

    // 0x140aa14dc: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v3749;

    // 0x140aa14e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v3762;

    // 0x140aa14f2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t494;
    *(uint8_t*)0x7fff001fed36 = t495;
    *(uint8_t*)0x7fff001fed35 = t496;
    *(uint8_t*)0x7fff001fed34 = t497;
    *(uint8_t*)0x7fff001fed33 = t498;
    *(uint8_t*)0x7fff001fed32 = t499;
    *(uint8_t*)0x7fff001fed31 = t500;
    *(uint64_t*)0x7fff001fed30 = v3775;

    // 0x140aa1507: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t501;
    *(uint8_t*)0x7fff001fed2e = t502;
    *(uint8_t*)0x7fff001fed2d = t503;
    *(uint8_t*)0x7fff001fed2c = t504;
    *(uint8_t*)0x7fff001fed2b = t505;
    *(uint8_t*)0x7fff001fed2a = t506;
    *(uint8_t*)0x7fff001fed29 = t507;
    *(uint64_t*)0x7fff001fed28 = v3790;

    // 0x140aa1515: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t508;
    *(uint8_t*)0x7fff001fedd6 = t509;
    *(uint8_t*)0x7fff001fedd5 = t510;
    *(uint8_t*)0x7fff001fedd4 = t511;
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint64_t*)0x7fff001fedd0 = v3803;

    // 0x140aa1520: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t515;
    *(uint8_t*)0x7fff001fed26 = t516;
    *(uint8_t*)0x7fff001fed25 = t517;
    *(uint8_t*)0x7fff001fed24 = t518;
    *(uint8_t*)0x7fff001fed23 = t519;
    *(uint8_t*)0x7fff001fed22 = t520;
    *(uint8_t*)0x7fff001fed21 = t521;
    *(uint64_t*)0x7fff001fed20 = v3816;

    // 0x140aa1538: mov qword ptr [rax + r9], r11
    *(uint64_t*)0x7fff001fed10 = v2927;

    // 0x140aa158c: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed10 = v3901;

    // 0x140aa1593: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3901;

    // 0x140aa15ce: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed10 = v3922;

    // 0x140aa1615: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed10 = 0x3193d0fa;

    // 0x140aa164c: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v2916;

    // 0x140aa166d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed17 = 0xc7;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0x84;
    *(uint8_t*)0x7fff001fed14 = 0x63;
    *(uint8_t*)0x7fff001fed13 = 0x4e;
    *(uint8_t*)0x7fff001fed12 = 0xd7;
    *(uint8_t*)0x7fff001fed11 = 0xbb;
    *(uint64_t*)0x7fff001fed10 = v4149;

    // 0x140aa167e: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3788;

    // 0x140aa179d: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4495;

    // 0x140aa17a7: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t522;
    *(uint8_t*)0x7fff001fed46 = t523;
    *(uint8_t*)0x7fff001fed45 = t524;
    *(uint8_t*)0x7fff001fed44 = t525;
    *(uint8_t*)0x7fff001fed43 = t526;
    *(uint8_t*)0x7fff001fed42 = t527;
    *(uint8_t*)0x7fff001fed41 = t528;
    *(uint64_t*)0x7fff001fed40 = v4514;

    // 0x140aa17b1: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t529;
    *(uint8_t*)0x7fff001fedae = t530;
    *(uint8_t*)0x7fff001fedad = t531;
    *(uint8_t*)0x7fff001fedac = t532;
    *(uint8_t*)0x7fff001fedab = t533;
    *(uint8_t*)0x7fff001fedaa = t534;
    *(uint8_t*)0x7fff001feda9 = t535;
    *(uint64_t*)0x7fff001feda8 = v4533;

    // 0x140aa1803: cmp r9, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x140aa180e: and ecx, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x140aa1813: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t538;
    *(uint8_t*)0x7fff001fee0e = t539;
    *(uint8_t*)0x7fff001fee0d = t540;
    *(uint8_t*)0x7fff001fee0c = t541;
    *(uint8_t*)0x7fff001fee0b = t542;
    *(uint8_t*)0x7fff001fee0a = t543;
    *(uint8_t*)0x7fff001fee09 = t544;
    *(uint64_t*)0x7fff001fee08 = v4648;

    // 0x140aa1846: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4697;

    // 0x140aa1995: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6c9a1d1f6cebca68;

    // 0x140aa19a8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5116;

    // 0x140aa1a9f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x586649ca64c1251d;

    // 0x140aa1ad3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5466;

    // 0x140aa1ae1: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v5495;

    // 0x140aa1b11: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v5323;

    // 0x140aa1b1b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t545;
    *(uint8_t*)0x7fff001fed76 = t546;
    *(uint8_t*)0x7fff001fed75 = t547;
    *(uint8_t*)0x7fff001fed74 = t548;
    *(uint8_t*)0x7fff001fed73 = t549;
    *(uint8_t*)0x7fff001fed72 = t550;
    *(uint8_t*)0x7fff001fed71 = t551;
    *(uint64_t*)0x7fff001fed70 = v5571;

    // 0x140aa1b22: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t552;
    *(uint8_t*)0x7fff001fed6e = t553;
    *(uint8_t*)0x7fff001fed6d = t554;
    *(uint8_t*)0x7fff001fed6c = t555;
    *(uint8_t*)0x7fff001fed6b = t556;
    *(uint8_t*)0x7fff001fed6a = t557;
    *(uint8_t*)0x7fff001fed69 = t558;
    *(uint64_t*)0x7fff001fed68 = v4722;

    // 0x140aa1b39: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5611;

    // 0x140aa1b85: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5706;

    // 0x140aa1bf2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t559;
    *(uint8_t*)0x7fff001fedde = t560;
    *(uint8_t*)0x7fff001feddd = t561;
    *(uint8_t*)0x7fff001feddc = t562;
    *(uint8_t*)0x7fff001feddb = t563;
    *(uint8_t*)0x7fff001fedda = t564;
    *(uint8_t*)0x7fff001fedd9 = t565;
    *(uint64_t*)0x7fff001fedd8 = v5844;

    // 0x140aa1c24: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t566;
    *(uint8_t*)0x7fff001fee26 = t567;
    *(uint8_t*)0x7fff001fee25 = t568;
    *(uint8_t*)0x7fff001fee24 = t569;
    *(uint8_t*)0x7fff001fee23 = t570;
    *(uint8_t*)0x7fff001fee22 = t571;
    *(uint8_t*)0x7fff001fee21 = t572;
    *(uint64_t*)0x7fff001fee20 = v5898;

    // 0x140aa1c2b: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5917;

    // 0x140aa1c37: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5938;

    // 0x140aa1c3e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v5953;

    // 0x140aa1c5a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t580;
    *(uint8_t*)0x7fff001fedf6 = t581;
    *(uint8_t*)0x7fff001fedf5 = t582;
    *(uint8_t*)0x7fff001fedf4 = t583;
    *(uint8_t*)0x7fff001fedf3 = t584;
    *(uint8_t*)0x7fff001fedf2 = t585;
    *(uint8_t*)0x7fff001fedf1 = t586;
    *(uint64_t*)0x7fff001fedf0 = v5994;

    // 0x140aa1c72: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5650;

    // 0x140aa1d39: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6269;

    // 0x140aa1d70: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t587;
    *(uint8_t*)0x7fff001fee06 = t588;
    *(uint8_t*)0x7fff001fee05 = t589;
    *(uint8_t*)0x7fff001fee04 = t590;
    *(uint8_t*)0x7fff001fee03 = t591;
    *(uint8_t*)0x7fff001fee02 = t592;
    *(uint8_t*)0x7fff001fee01 = t593;
    *(uint64_t*)0x7fff001fee00 = v6342;

    // 0x140aa1d7b: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v6342;

    // 0x140aa1d7e: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v6330;

    // 0x140aa1db9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v6415;

    // 0x140aa1dd4: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t608;
    *(uint8_t*)0x7fff001fee76 = t609;
    *(uint8_t*)0x7fff001fee75 = t610;
    *(uint8_t*)0x7fff001fee74 = t611;
    *(uint8_t*)0x7fff001fee73 = t612;
    *(uint8_t*)0x7fff001fee72 = t613;
    *(uint8_t*)0x7fff001fee71 = t614;
    *(uint64_t*)0x7fff001fee70 = v6459;

    // 0x140aa1e03: mov qword ptr [r10 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t615;
    *(uint8_t*)0x7fff001feece = t616;
    *(uint8_t*)0x7fff001feecd = t617;
    *(uint8_t*)0x7fff001feecc = t618;
    *(uint8_t*)0x7fff001feecb = t619;
    *(uint8_t*)0x7fff001feeca = t620;
    *(uint8_t*)0x7fff001feec9 = t621;
    *(uint64_t*)0x7fff001feec8 = v6512;

    // 0x140aa1e35: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v6565;

    // 0x140aa1eb9: mov qword ptr [r10 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6733;

    // 0x140aa1eef: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t629;
    *(uint8_t*)0x7fff001fef46 = t630;
    *(uint8_t*)0x7fff001fef45 = t631;
    *(uint8_t*)0x7fff001fef44 = t632;
    *(uint8_t*)0x7fff001fef43 = t633;
    *(uint8_t*)0x7fff001fef42 = t634;
    *(uint8_t*)0x7fff001fef41 = t635;
    *(uint64_t*)0x7fff001fef40 = v6788;

    // 0x140aa1efd: mov qword ptr [r10 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v6807;

    // 0x140aa1f0f: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v6824;

    // 0x140aa1fc1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v7039;

    // 0x140aa118f: push rbp
    *(uint8_t*)0x7fff001fee37 = t650;
    *(uint8_t*)0x7fff001fee36 = t651;
    *(uint8_t*)0x7fff001fee35 = t652;
    *(uint8_t*)0x7fff001fee34 = t653;
    *(uint8_t*)0x7fff001fee33 = t654;
    *(uint8_t*)0x7fff001fee32 = t655;
    *(uint8_t*)0x7fff001fee31 = t656;
    *(uint64_t*)0x7fff001fee30 = v7246;

    // 0x140aa11a2: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7273;

    // 0x140aa11cd: cmp rdx, rax
    *(bytes<0>*)<sym> = t657;

    // 0x140aa11e0: cmp rdx, rax
    *(bytes<0>*)<sym> = t658;

    // 0x140aa11e9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7330;

    // 0x140aa123e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t659;
    *(uint8_t*)0x7fff001feda6 = t660;
    *(uint8_t*)0x7fff001feda5 = t661;
    *(uint8_t*)0x7fff001feda4 = t662;
    *(uint8_t*)0x7fff001feda3 = t663;
    *(uint8_t*)0x7fff001feda2 = t664;
    *(uint8_t*)0x7fff001feda1 = t665;
    *(uint64_t*)0x7fff001feda0 = v7418;

    // 0x140aa1251: cmp rdx, rax
    *(bytes<0>*)<sym> = t666;

    // 0x140aa1257: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7453;

    // 0x140aa1265: cmp rdx, rax
    *(bytes<0>*)<sym> = t667;

    // 0x140aa12d9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7600;

    // 0x140aa130f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7589;

    // 0x140aa1322: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7698;

    // 0x140aa1336: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7286;

    // 0x140aa1348: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v6843;

    // 0x140aa1372: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe29f17fa20130614;

    // 0x140aa1378: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7822;

    // 0x140aa13ec: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v7843;

    // 0x140aa141c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xa9;
    *(uint8_t*)0x7fff001fed5e = 0xf9;
    *(uint8_t*)0x7fff001fed5d = 0x8b;
    *(uint8_t*)0x7fff001fed5c = 0xa8;
    *(uint8_t*)0x7fff001fed5b = 0x91;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0x79;
    *(uint64_t*)0x7fff001fed58 = v7888;

    // 0x140aa1479: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa1484: movzx eax, al
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x140aa1487: and ecx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140aa1489: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t671;
    *(uint8_t*)0x7fff001fed9e = t672;
    *(uint8_t*)0x7fff001fed9d = t673;
    *(uint8_t*)0x7fff001fed9c = t674;
    *(uint8_t*)0x7fff001fed9b = t675;
    *(uint8_t*)0x7fff001fed9a = t676;
    *(uint8_t*)0x7fff001fed99 = t677;
    *(uint64_t*)0x7fff001fed98 = v8141;

    // 0x140aa14c7: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8205;

    // 0x140aa14d1: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t678;
    *(uint8_t*)0x7fff001fed8e = t679;
    *(uint8_t*)0x7fff001fed8d = t680;
    *(uint8_t*)0x7fff001fed8c = t681;
    *(uint8_t*)0x7fff001fed8b = t682;
    *(uint8_t*)0x7fff001fed8a = t683;
    *(uint8_t*)0x7fff001fed89 = t684;
    *(uint64_t*)0x7fff001fed88 = v8220;

    // 0x140aa14dc: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t685;
    *(uint8_t*)0x7fff001fed4e = t686;
    *(uint8_t*)0x7fff001fed4d = t687;
    *(uint8_t*)0x7fff001fed4c = t688;
    *(uint8_t*)0x7fff001fed4b = t689;
    *(uint8_t*)0x7fff001fed4a = t690;
    *(uint8_t*)0x7fff001fed49 = t691;
    *(uint64_t*)0x7fff001fed48 = v8233;

    // 0x140aa14e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t692;
    *(uint8_t*)0x7fff001fee26 = t693;
    *(uint8_t*)0x7fff001fee25 = t694;
    *(uint8_t*)0x7fff001fee24 = t695;
    *(uint8_t*)0x7fff001fee23 = t696;
    *(uint8_t*)0x7fff001fee22 = t697;
    *(uint8_t*)0x7fff001fee21 = t698;
    *(uint64_t*)0x7fff001fee20 = v8246;

    // 0x140aa14f2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t699;
    *(uint8_t*)0x7fff001fed36 = t700;
    *(uint8_t*)0x7fff001fed35 = t701;
    *(uint8_t*)0x7fff001fed34 = t702;
    *(uint8_t*)0x7fff001fed33 = t703;
    *(uint8_t*)0x7fff001fed32 = t704;
    *(uint8_t*)0x7fff001fed31 = t705;
    *(uint64_t*)0x7fff001fed30 = v8259;

    // 0x140aa1507: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t706;
    *(uint8_t*)0x7fff001fed2e = t707;
    *(uint8_t*)0x7fff001fed2d = t708;
    *(uint8_t*)0x7fff001fed2c = t709;
    *(uint8_t*)0x7fff001fed2b = t710;
    *(uint8_t*)0x7fff001fed2a = t711;
    *(uint8_t*)0x7fff001fed29 = t712;
    *(uint64_t*)0x7fff001fed28 = v8274;

    // 0x140aa1515: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t713;
    *(uint8_t*)0x7fff001fedd6 = t714;
    *(uint8_t*)0x7fff001fedd5 = t715;
    *(uint8_t*)0x7fff001fedd4 = t716;
    *(uint8_t*)0x7fff001fedd3 = t717;
    *(uint8_t*)0x7fff001fedd2 = t718;
    *(uint8_t*)0x7fff001fedd1 = t719;
    *(uint64_t*)0x7fff001fedd0 = v8287;

    // 0x140aa1520: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t720;
    *(uint8_t*)0x7fff001fed26 = t721;
    *(uint8_t*)0x7fff001fed25 = t722;
    *(uint8_t*)0x7fff001fed24 = t723;
    *(uint8_t*)0x7fff001fed23 = t724;
    *(uint8_t*)0x7fff001fed22 = t725;
    *(uint8_t*)0x7fff001fed21 = t726;
    *(uint64_t*)0x7fff001fed20 = v8300;

    // 0x140aa1538: mov qword ptr [rax + r9], r11
    *(uint8_t*)0x7fff001ff03f = t727;
    *(uint8_t*)0x7fff001ff03e = t728;
    *(uint8_t*)0x7fff001ff03d = t729;
    *(uint8_t*)0x7fff001ff03c = t730;
    *(uint8_t*)0x7fff001ff03b = t731;
    *(uint8_t*)0x7fff001ff03a = t732;
    *(uint8_t*)0x7fff001ff039 = t733;
    *(uint64_t*)0x7fff001ff038 = v7408;

    // 0x140aa158c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff02f = t734;
    *(uint8_t*)0x7fff001ff02e = t735;
    *(uint8_t*)0x7fff001ff02d = t736;
    *(uint8_t*)0x7fff001ff02c = t737;
    *(uint8_t*)0x7fff001ff02b = t738;
    *(uint8_t*)0x7fff001ff02a = t739;
    *(uint8_t*)0x7fff001ff029 = t740;
    *(uint64_t*)0x7fff001ff028 = v8385;

    // 0x140aa1593: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t734;
    *(uint8_t*)0x7fff001fed3e = t735;
    *(uint8_t*)0x7fff001fed3d = t736;
    *(uint8_t*)0x7fff001fed3c = t737;
    *(uint8_t*)0x7fff001fed3b = t738;
    *(uint8_t*)0x7fff001fed3a = t739;
    *(uint8_t*)0x7fff001fed39 = t740;
    *(uint64_t*)0x7fff001fed38 = v8385;

    // 0x140aa15ce: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff037 = t741;
    *(uint8_t*)0x7fff001ff036 = t742;
    *(uint8_t*)0x7fff001ff035 = t743;
    *(uint8_t*)0x7fff001ff034 = t744;
    *(uint8_t*)0x7fff001ff033 = t745;
    *(uint8_t*)0x7fff001ff032 = t746;
    *(uint8_t*)0x7fff001ff031 = t747;
    *(uint64_t*)0x7fff001ff030 = v8406;

    // 0x140aa15fc: mov ecx, r10d
    *(bytes<0>*)<sym> = t748;

    // 0x140aa15ff: xor ecx, 0xe71dfcb7
    *(bytes<0>*)<sym> = t749;

    // 0x140aa1605: add ecx, 0xd3e8c2b8
    *(bytes<0>*)<sym> = t750;

    // 0x140aa1615: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = t751;
    *(uint8_t*)0x7fff001ff022 = t752;
    *(uint8_t*)0x7fff001ff021 = t753;
    *(uint8_t*)0x7fff001ff020 = t754;
    *(uint32_t*)0x7fff001ff020 = v8541;

    // 0x140aa164c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t755;
    *(uint8_t*)0x7fff001fed7e = t756;
    *(uint8_t*)0x7fff001fed7d = t757;
    *(uint8_t*)0x7fff001fed7c = t758;
    *(uint8_t*)0x7fff001fed7b = t759;
    *(uint8_t*)0x7fff001fed7a = t760;
    *(uint8_t*)0x7fff001fed79 = t761;
    *(uint64_t*)0x7fff001fed78 = v7397;

    // 0x140aa166d: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t762;
    *(uint8_t*)0x7fff001ff00e = t763;
    *(uint8_t*)0x7fff001ff00d = t764;
    *(uint8_t*)0x7fff001ff00c = t765;
    *(uint8_t*)0x7fff001ff00b = t766;
    *(uint8_t*)0x7fff001ff00a = t767;
    *(uint8_t*)0x7fff001ff009 = t768;
    *(uint64_t*)0x7fff001ff008 = v8636;

    // 0x140aa167e: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8272;

    // 0x140aa16a2: movzx ecx, cl
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x140aa179d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t771;
    *(uint8_t*)0x7fff001fed56 = t772;
    *(uint8_t*)0x7fff001fed55 = t773;
    *(uint8_t*)0x7fff001fed54 = t774;
    *(uint8_t*)0x7fff001fed53 = t775;
    *(uint8_t*)0x7fff001fed52 = t776;
    *(uint8_t*)0x7fff001fed51 = t777;
    *(uint64_t*)0x7fff001fed50 = v8984;

    // 0x140aa17a7: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t778;
    *(uint8_t*)0x7fff001fed46 = t779;
    *(uint8_t*)0x7fff001fed45 = t780;
    *(uint8_t*)0x7fff001fed44 = t781;
    *(uint8_t*)0x7fff001fed43 = t782;
    *(uint8_t*)0x7fff001fed42 = t783;
    *(uint8_t*)0x7fff001fed41 = t784;
    *(uint64_t*)0x7fff001fed40 = v9003;

    // 0x140aa17b1: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t785;
    *(uint8_t*)0x7fff001fedae = t786;
    *(uint8_t*)0x7fff001fedad = t787;
    *(uint8_t*)0x7fff001fedac = t788;
    *(uint8_t*)0x7fff001fedab = t789;
    *(uint8_t*)0x7fff001fedaa = t790;
    *(uint8_t*)0x7fff001feda9 = t791;
    *(uint64_t*)0x7fff001feda8 = v9022;

    // 0x140aa1803: cmp r9, rcx
    *(bytes<0>*)<sym> = t792;

    // 0x140aa180e: and ecx, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x140aa1813: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t794;
    *(uint8_t*)0x7fff001fee0e = t795;
    *(uint8_t*)0x7fff001fee0d = t796;
    *(uint8_t*)0x7fff001fee0c = t797;
    *(uint8_t*)0x7fff001fee0b = t798;
    *(uint8_t*)0x7fff001fee0a = t799;
    *(uint8_t*)0x7fff001fee09 = t800;
    *(uint64_t*)0x7fff001fee08 = v9137;

    // 0x140aa1829: mov ecx, r14d
    *(bytes<0>*)<sym> = t801;

    // 0x140aa1843: movzx ecx, cl
    *(bytes<0>*)<sym> = t802;
    *(bytes<0>*)<sym> = t803;

    // 0x140aa1846: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t804;
    *(uint8_t*)0x7fff001fedb6 = t805;
    *(uint8_t*)0x7fff001fedb5 = t806;
    *(uint8_t*)0x7fff001fedb4 = t807;
    *(uint8_t*)0x7fff001fedb3 = t808;
    *(uint8_t*)0x7fff001fedb2 = t809;
    *(uint8_t*)0x7fff001fedb1 = t810;
    *(uint64_t*)0x7fff001fedb0 = v9189;

    // 0x140aa1995: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2e83f79c06a1b898;

    // 0x140aa19a8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9608;

    // 0x140aa1a9f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x586649ca64c1251d;

    // 0x140aa1ad3: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9958;

    // 0x140aa1ae1: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x1c;
    *(uint8_t*)0x7fff001fed66 = 0xa0;
    *(uint8_t*)0x7fff001fed65 = 0xeb;
    *(uint8_t*)0x7fff001fed64 = 0x1d;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0x56;
    *(uint64_t*)0x7fff001fed60 = v9987;

    // 0x140aa1b02: mov eax, r12d
    *(bytes<0>*)<sym> = t811;

    // 0x140aa1b11: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9815;

    // 0x140aa1b1b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t812;
    *(uint8_t*)0x7fff001fed76 = t813;
    *(uint8_t*)0x7fff001fed75 = t814;
    *(uint8_t*)0x7fff001fed74 = t815;
    *(uint8_t*)0x7fff001fed73 = t816;
    *(uint8_t*)0x7fff001fed72 = t817;
    *(uint8_t*)0x7fff001fed71 = t818;
    *(uint64_t*)0x7fff001fed70 = v10064;

    // 0x140aa1b22: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t819;
    *(uint8_t*)0x7fff001fed6e = t820;
    *(uint8_t*)0x7fff001fed6d = t821;
    *(uint8_t*)0x7fff001fed6c = t822;
    *(uint8_t*)0x7fff001fed6b = t823;
    *(uint8_t*)0x7fff001fed6a = t824;
    *(uint8_t*)0x7fff001fed69 = t825;
    *(uint64_t*)0x7fff001fed68 = v9214;

    // 0x140aa1b36: movzx eax, al
    *(bytes<0>*)<sym> = t826;
    *(bytes<0>*)<sym> = t827;

    // 0x140aa1b39: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t828;
    *(uint8_t*)0x7fff001fee16 = t829;
    *(uint8_t*)0x7fff001fee15 = t830;
    *(uint8_t*)0x7fff001fee14 = t831;
    *(uint8_t*)0x7fff001fee13 = t832;
    *(uint8_t*)0x7fff001fee12 = t833;
    *(uint8_t*)0x7fff001fee11 = t834;
    *(uint64_t*)0x7fff001fee10 = v10106;

    // 0x140aa1b85: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x7e;
    *(uint8_t*)0x7fff001fee1e = 0xe6;
    *(uint8_t*)0x7fff001fee1d = 0x7;
    *(uint8_t*)0x7fff001fee1c = 0x55;
    *(uint8_t*)0x7fff001fee1b = 0x28;
    *(uint8_t*)0x7fff001fee1a = 0x5c;
    *(uint8_t*)0x7fff001fee19 = 0xe0;
    *(uint64_t*)0x7fff001fee18 = v10201;

    // 0x140aa1bf2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t835;
    *(uint8_t*)0x7fff001fedde = t836;
    *(uint8_t*)0x7fff001feddd = t837;
    *(uint8_t*)0x7fff001feddc = t838;
    *(uint8_t*)0x7fff001feddb = t839;
    *(uint8_t*)0x7fff001fedda = t840;
    *(uint8_t*)0x7fff001fedd9 = t841;
    *(uint64_t*)0x7fff001fedd8 = v10339;

    // 0x140aa1c24: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t842;
    *(uint8_t*)0x7fff001fee26 = t843;
    *(uint8_t*)0x7fff001fee25 = t844;
    *(uint8_t*)0x7fff001fee24 = t845;
    *(uint8_t*)0x7fff001fee23 = t846;
    *(uint8_t*)0x7fff001fee22 = t847;
    *(uint8_t*)0x7fff001fee21 = t848;
    *(uint64_t*)0x7fff001fee20 = v10393;

    // 0x140aa1c2b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t849;
    *(uint8_t*)0x7fff001fedee = t850;
    *(uint8_t*)0x7fff001feded = t851;
    *(uint8_t*)0x7fff001fedec = t852;
    *(uint8_t*)0x7fff001fedeb = t853;
    *(uint8_t*)0x7fff001fedea = t854;
    *(uint8_t*)0x7fff001fede9 = t855;
    *(uint64_t*)0x7fff001fede8 = v10412;

    // 0x140aa1c37: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10433;

    // 0x140aa1c3e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t856;
    *(uint8_t*)0x7fff001fedfe = t857;
    *(uint8_t*)0x7fff001fedfd = t858;
    *(uint8_t*)0x7fff001fedfc = t859;
    *(uint8_t*)0x7fff001fedfb = t860;
    *(uint8_t*)0x7fff001fedfa = t861;
    *(uint8_t*)0x7fff001fedf9 = t862;
    *(uint64_t*)0x7fff001fedf8 = v10448;

    // 0x140aa1c5a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t863;
    *(uint8_t*)0x7fff001fedf6 = t864;
    *(uint8_t*)0x7fff001fedf5 = t865;
    *(uint8_t*)0x7fff001fedf4 = t866;
    *(uint8_t*)0x7fff001fedf3 = t867;
    *(uint8_t*)0x7fff001fedf2 = t868;
    *(uint8_t*)0x7fff001fedf1 = t869;
    *(uint64_t*)0x7fff001fedf0 = v10489;

    // 0x140aa1c72: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10145;

    // 0x140aa1d39: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t870;
    *(uint8_t*)0x7fff001fedd6 = t871;
    *(uint8_t*)0x7fff001fedd5 = t872;
    *(uint8_t*)0x7fff001fedd4 = t873;
    *(uint8_t*)0x7fff001fedd3 = t874;
    *(uint8_t*)0x7fff001fedd2 = t875;
    *(uint8_t*)0x7fff001fedd1 = t876;
    *(uint64_t*)0x7fff001fedd0 = v10764;

    // 0x140aa1d3f: movzx r8d, cl
    *(bytes<0>*)<sym> = t877;
    *(bytes<0>*)<sym> = t878;

    // 0x140aa1d43: and r8d, 1
    *(bytes<0>*)<sym> = t879;

    // 0x140aa1d70: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t880;
    *(uint8_t*)0x7fff001fee06 = t881;
    *(uint8_t*)0x7fff001fee05 = t882;
    *(uint8_t*)0x7fff001fee04 = t883;
    *(uint8_t*)0x7fff001fee03 = t884;
    *(uint8_t*)0x7fff001fee02 = t885;
    *(uint8_t*)0x7fff001fee01 = t886;
    *(uint64_t*)0x7fff001fee00 = v10840;

    // 0x140aa1d7b: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t880;
    *(uint8_t*)0x7fff001fee46 = t881;
    *(uint8_t*)0x7fff001fee45 = t882;
    *(uint8_t*)0x7fff001fee44 = t883;
    *(uint8_t*)0x7fff001fee43 = t884;
    *(uint8_t*)0x7fff001fee42 = t885;
    *(uint8_t*)0x7fff001fee41 = t886;
    *(uint64_t*)0x7fff001fee40 = v10840;

    // 0x140aa1d7e: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t887;
    *(uint8_t*)0x7fff001fee4e = t888;
    *(uint8_t*)0x7fff001fee4d = t889;
    *(uint8_t*)0x7fff001fee4c = t890;
    *(uint8_t*)0x7fff001fee4b = t891;
    *(uint8_t*)0x7fff001fee4a = t892;
    *(uint8_t*)0x7fff001fee49 = t893;
    *(uint64_t*)0x7fff001fee48 = v10828;

    // 0x140aa1db9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t894;
    *(uint8_t*)0x7fff001fee26 = t895;
    *(uint8_t*)0x7fff001fee25 = t896;
    *(uint8_t*)0x7fff001fee24 = t897;
    *(uint8_t*)0x7fff001fee23 = t898;
    *(uint8_t*)0x7fff001fee22 = t899;
    *(uint8_t*)0x7fff001fee21 = t900;
    *(uint64_t*)0x7fff001fee20 = v10913;

    // 0x140aa1dd4: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t901;
    *(uint8_t*)0x7fff001fee76 = t902;
    *(uint8_t*)0x7fff001fee75 = t903;
    *(uint8_t*)0x7fff001fee74 = t904;
    *(uint8_t*)0x7fff001fee73 = t905;
    *(uint8_t*)0x7fff001fee72 = t906;
    *(uint8_t*)0x7fff001fee71 = t907;
    *(uint64_t*)0x7fff001fee70 = v10957;

    // 0x140aa1e03: mov qword ptr [r10 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t908;
    *(uint8_t*)0x7fff001feece = t909;
    *(uint8_t*)0x7fff001feecd = t910;
    *(uint8_t*)0x7fff001feecc = t911;
    *(uint8_t*)0x7fff001feecb = t912;
    *(uint8_t*)0x7fff001feeca = t913;
    *(uint8_t*)0x7fff001feec9 = t914;
    *(uint64_t*)0x7fff001feec8 = v11010;

    // 0x140aa1e35: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t915;
    *(uint8_t*)0x7fff001fef2e = t916;
    *(uint8_t*)0x7fff001fef2d = t917;
    *(uint8_t*)0x7fff001fef2c = t918;
    *(uint8_t*)0x7fff001fef2b = t919;
    *(uint8_t*)0x7fff001fef2a = t920;
    *(uint8_t*)0x7fff001fef29 = t921;
    *(uint64_t*)0x7fff001fef28 = v11063;

    // 0x140aa1eb9: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t922;
    *(uint8_t*)0x7fff001fef36 = t923;
    *(uint8_t*)0x7fff001fef35 = t924;
    *(uint8_t*)0x7fff001fef34 = t925;
    *(uint8_t*)0x7fff001fef33 = t926;
    *(uint8_t*)0x7fff001fef32 = t927;
    *(uint8_t*)0x7fff001fef31 = t928;
    *(uint64_t*)0x7fff001fef30 = v11231;

    // 0x140aa1eef: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t929;
    *(uint8_t*)0x7fff001fef46 = t930;
    *(uint8_t*)0x7fff001fef45 = t931;
    *(uint8_t*)0x7fff001fef44 = t932;
    *(uint8_t*)0x7fff001fef43 = t933;
    *(uint8_t*)0x7fff001fef42 = t934;
    *(uint8_t*)0x7fff001fef41 = t935;
    *(uint64_t*)0x7fff001fef40 = v11286;

    // 0x140aa1efd: mov qword ptr [r10 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11305;

    // 0x140aa1f0f: mov qword ptr [r10 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t936;
    *(uint8_t*)0x7fff001fefb6 = t937;
    *(uint8_t*)0x7fff001fefb5 = t938;
    *(uint8_t*)0x7fff001fefb4 = t939;
    *(uint8_t*)0x7fff001fefb3 = t940;
    *(uint8_t*)0x7fff001fefb2 = t941;
    *(uint8_t*)0x7fff001fefb1 = t942;
    *(uint64_t*)0x7fff001fefb0 = v11322;

    // 0x140aa1fc1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t943;
    *(uint8_t*)0x7fff001fefde = t944;
    *(uint8_t*)0x7fff001fefdd = t945;
    *(uint8_t*)0x7fff001fefdc = t946;
    *(uint8_t*)0x7fff001fefdb = t947;
    *(uint8_t*)0x7fff001fefda = t948;
    *(uint8_t*)0x7fff001fefd9 = t949;
    *(uint64_t*)0x7fff001fefd8 = v11537;

    // 0x14049a896: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14049a89b;

    // 0x14049a8a3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14049a8a7;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t950;
    *(uint8_t*)0x7fff001feff6 = t951;
    *(uint8_t*)0x7fff001feff5 = t952;
    *(uint8_t*)0x7fff001feff4 = t953;
    *(uint8_t*)0x7fff001feff3 = t954;
    *(uint8_t*)0x7fff001feff2 = t955;
    *(uint8_t*)0x7fff001feff1 = t956;
    *(uint64_t*)0x7fff001feff0 = v11798;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t957;
    *(uint8_t*)0x7fff001fefee = t958;
    *(uint8_t*)0x7fff001fefed = t959;
    *(uint8_t*)0x7fff001fefec = t960;
    *(uint8_t*)0x7fff001fefeb = t961;
    *(uint8_t*)0x7fff001fefea = t962;
    *(uint8_t*)0x7fff001fefe9 = t963;
    *(uint64_t*)0x7fff001fefe8 = v11774;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t964;
    *(uint8_t*)0x7fff001fefe6 = t965;
    *(uint8_t*)0x7fff001fefe5 = t966;
    *(uint8_t*)0x7fff001fefe4 = t967;
    *(uint8_t*)0x7fff001fefe3 = t968;
    *(uint8_t*)0x7fff001fefe2 = t969;
    *(uint8_t*)0x7fff001fefe1 = t970;
    *(uint64_t*)0x7fff001fefe0 = v11796;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11772;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t971;
    *(uint8_t*)0x7fff001fefd6 = t972;
    *(uint8_t*)0x7fff001fefd5 = t973;
    *(uint8_t*)0x7fff001fefd4 = t974;
    *(uint8_t*)0x7fff001fefd3 = t975;
    *(uint8_t*)0x7fff001fefd2 = t976;
    *(uint8_t*)0x7fff001fefd1 = t977;
    *(uint64_t*)0x7fff001fefd0 = v11782;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t978;
    *(uint8_t*)0x7fff001fefce = t979;
    *(uint8_t*)0x7fff001fefcd = t980;
    *(uint8_t*)0x7fff001fefcc = t981;
    *(uint8_t*)0x7fff001fefcb = t982;
    *(uint8_t*)0x7fff001fefca = t983;
    *(uint8_t*)0x7fff001fefc9 = t984;
    *(uint64_t*)0x7fff001fefc8 = v11814;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t985;
    *(uint8_t*)0x7fff001fefc6 = t986;
    *(uint8_t*)0x7fff001fefc5 = t987;
    *(uint8_t*)0x7fff001fefc4 = t988;
    *(uint8_t*)0x7fff001fefc3 = t989;
    *(uint8_t*)0x7fff001fefc2 = t990;
    *(uint8_t*)0x7fff001fefc1 = t991;
    *(uint64_t*)0x7fff001fefc0 = v11804;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t992;
    *(uint8_t*)0x7fff001fefbe = t993;
    *(uint8_t*)0x7fff001fefbd = t994;
    *(uint8_t*)0x7fff001fefbc = t995;
    *(uint8_t*)0x7fff001fefbb = t996;
    *(uint8_t*)0x7fff001fefba = t997;
    *(uint8_t*)0x7fff001fefb9 = t998;
    *(uint64_t*)0x7fff001fefb8 = v11812;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t999;
    *(uint8_t*)0x7fff001fef16 = t1000;
    *(uint8_t*)0x7fff001fef15 = t1001;
    *(uint8_t*)0x7fff001fef14 = t1002;
    *(uint8_t*)0x7fff001fef13 = t1003;
    *(uint8_t*)0x7fff001fef12 = t1004;
    *(uint8_t*)0x7fff001fef11 = t1005;
    *(uint64_t*)0x7fff001fef10 = v11818;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = t1006;
    *(uint8_t*)0x7fff001feed6 = t1007;
    *(uint8_t*)0x7fff001feed5 = t1008;
    *(uint8_t*)0x7fff001feed4 = t1009;
    *(uint8_t*)0x7fff001feed3 = t1010;
    *(uint8_t*)0x7fff001feed2 = t1011;
    *(uint8_t*)0x7fff001feed1 = t1012;
    *(uint64_t*)0x7fff001feed0 = v12035;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t1013;
    *(uint8_t*)0x7fff001feece = t1014;
    *(uint8_t*)0x7fff001feecd = t1015;
    *(uint8_t*)0x7fff001feecc = t1016;
    *(uint8_t*)0x7fff001feecb = t1017;
    *(uint8_t*)0x7fff001feeca = t1018;
    *(uint8_t*)0x7fff001feec9 = t1019;
    *(uint64_t*)0x7fff001feec8 = v11946;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t1020;
    *(uint8_t*)0x7fff001feec6 = t1021;
    *(uint8_t*)0x7fff001feec5 = t1022;
    *(uint8_t*)0x7fff001feec4 = t1023;
    *(uint8_t*)0x7fff001feec3 = t1024;
    *(uint8_t*)0x7fff001feec2 = t1025;
    *(uint8_t*)0x7fff001feec1 = t1026;
    *(uint64_t*)0x7fff001feec0 = v11944;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = t1027;
    *(uint8_t*)0x7fff001feebe = t1028;
    *(uint8_t*)0x7fff001feebd = t1029;
    *(uint8_t*)0x7fff001feebc = t1030;
    *(uint8_t*)0x7fff001feebb = t1031;
    *(uint8_t*)0x7fff001feeba = t1032;
    *(uint8_t*)0x7fff001feeb9 = t1033;
    *(uint64_t*)0x7fff001feeb8 = v11963;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = t1034;
    *(uint8_t*)0x7fff001fee86 = t1035;
    *(uint8_t*)0x7fff001fee85 = t1036;
    *(uint8_t*)0x7fff001fee84 = t1037;
    *(uint8_t*)0x7fff001fee83 = t1038;
    *(uint8_t*)0x7fff001fee82 = t1039;
    *(uint8_t*)0x7fff001fee81 = t1040;
    *(uint64_t*)0x7fff001fee80 = v12197;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v12234;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = t1041;
    *(uint8_t*)0x7fff001fee76 = t1042;
    *(uint8_t*)0x7fff001fee75 = t1043;
    *(uint8_t*)0x7fff001fee74 = t1044;
    *(uint8_t*)0x7fff001fee73 = t1045;
    *(uint8_t*)0x7fff001fee72 = t1046;
    *(uint8_t*)0x7fff001fee71 = t1047;
    *(uint64_t*)0x7fff001fee70 = v12247;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1048;
```
