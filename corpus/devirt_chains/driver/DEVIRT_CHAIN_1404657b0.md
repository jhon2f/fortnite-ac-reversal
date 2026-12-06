# Devirtualized pseudocode — chain driver_1404657b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404657b0` |
| seed | `0x164e0008b6522ee1` |
| insns_emulated | `4000` |
| expected_insns | `1478` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe81fe9064f576f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1432 |
| raw mem_writes | 6158 |
| stmts after lifting | 2815 |
| constant-only writes before fold | 1578 |
| constant-only writes after fold  | 1578 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 962 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xfe81fe9064f56402
   rcx = 0xc70c50908a4c1af9
   rdx = 0xc0a6f6ca6fb5a260
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xfe81fe9064f576fa
```

## CSE common sub-expressions

```
    t1 = (v3714 * v2805)
    t2 = zext<?>(v3720)
    t3 = zext<?>(v3723)
    t4 = zext<?>(v3731)
    t5 = zext<?>(v3734)
    t6 = zext<?>(v3742)
    t7 = (v3750 >> 0x7)
    t8 = zext<?>(v3759)
    t9 = zext<?>(v3767)
   t10 = zext<?>(v3770)
   t11 = zext<?>(v3778)
   t12 = zext<?>(v3781)
   t13 = zext<?>(v3789)
   t14 = zext<?>(v3792)
   t15 = zext<?>(v3802)
   t16 = zext<?>(v3810)
   t17 = zext<?>(v3813)
   t18 = zext<?>(v3821)
   t19 = zext<?>(v3824)
   t20 = (v3832 >> 0x10)
   t21 = zext<?>(v3843)
   t22 = concat(extract<63:8>(v3844), (extract<7:0>(v3836) ^ extract<7:0>(v3813)))
   t23 = zext<?>(v3853)
   t24 = zext<?>(v3861)
   t25 = zext<?>(v3869)
   t26 = zext<?>(v3877)
   t27 = zext<?>(v3885)
   t28 = concat(extract<63:8>(v3886), (0x2 * extract<7:0>(v3834)))
   t29 = zext<?>(v3897)
   t30 = zext<?>(v3900)
   t31 = zext<?>(v3908)
   t32 = zext<?>(v3916)
   t33 = zext<?>(v3924)
   t34 = zext<?>(v3933)
   t35 = zext<?>(v3936)
   t36 = zext<?>(v3944)
   t37 = zext<?>(v3952)
   t38 = zext<?>(v3960)
   t39 = zext<?>(v3968)
   t40 = zext<?>(v3971)
   t41 = zext<?>(v3979)
   t42 = zext<?>(v3982)
   t43 = zext<?>(v3990)
   t44 = zext<?>(v3998)
   t45 = zext<?>(v4001)
   t46 = zext<?>(v4009)
   t47 = zext<?>(v4012)
   t48 = zext<?>(v4020)
   t49 = zext<?>(v4030)
   t50 = zext<?>(v4038)
   t51 = zext<?>(v4046)
   t52 = zext<?>(v4082)
   t53 = zext<?>(v4085)
   t54 = zext<?>(v4093)
   t55 = zext<?>(v4101)
   t56 = zext<?>(v4104)
   t57 = zext<?>(v4112)
   t58 = zext<?>(v4120)
   t59 = zext<?>(v4134)
   t60 = zext<?>(v4142)
   t61 = zext<?>(v4150)
   t62 = zext<?>(v4158)
   t63 = zext<?>(v4167)
   t64 = zext<?>(v4193)
   t65 = zext<?>(v4196)
   t66 = zext<?>(v4205)
   t67 = zext<?>(v4208)
   t68 = zext<?>(v4216)
   t69 = zext<?>(v4224)
   t70 = zext<?>(v4227)
   t71 = zext<?>(v4235)
   t72 = zext<?>(v4252)
   t73 = zext<?>(v4260)
   t74 = concat(extract<63:16>(v4236), (extract<15:0>(v4235) + zext<?>(v4297)))
   t75 = zext<?>(v4311)
   t76 = zext<?>(v4320)
   t77 = zext<?>(v4328)
   t78 = (v4384 ^ v4380)
   t79 = (v4386 * v4380)
   t80 = (v4397 >> 0x3c)
   t81 = (v4406 >> 0x20)
   t82 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t83 = (v4415 ^ v4393)
   t84 = (v4445 * v4380)
   t85 = (v4458 ^ v4456)
   t86 = (v4460 * v4456)
   t87 = (v4471 >> 0x3c)
   t88 = (v4480 >> 0x20)
   t89 = (v4482 >> (zext<64>(extract<7:0>(v4473)) & 0x3f))
   t90 = (v4489 ^ v4467)
   t91 = (v4496 * v4456)
   t92 = (v4452 ^ v4503)
   t93 = (v4514 ^ v4507)
   t94 = (v4525 ^ v4523)
   t95 = (v4527 * v4523)
   t96 = (v4538 >> 0x3c)
   t97 = (v4547 >> 0x20)
   t98 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
   t99 = (v4556 ^ v4534)
  t100 = (v4563 * v4523)
  t101 = (v4570 ^ v4503)
  t102 = (v4592 ^ v4574)
  t103 = (v4594 | v4516)
  t104 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
  t105 = (v4619 ^ v4617)
  t106 = (v4621 * v4617)
  t107 = (v4632 >> 0x3c)
  t108 = (v4641 >> 0x20)
  t109 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
  t110 = (v4650 ^ v4628)
  t111 = (v4657 * v4617)
  t112 = (v4664 ^ v4503)
  t113 = concat(0x0, ((v4683 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4689)
  t115 = (v4690 * v4432)
  t116 = (v4792 - v4708)
  t117 = (v4808 + v4800)
  t118 = (v5186 - v4708)
  t119 = (v5204 + v4708)
  t120 = (v5194 - v5070)
  t121 = (v5212 + v5070)
  t122 = (v5281 * v5271)
  t123 = (v5296 - v5283)
  t124 = (v5312 + v5304)
  t125 = (v5353 - v5283)
  t126 = (v5369 + v5283)
  t127 = (v5361 - v5387)
  t128 = (v5377 + v5387)
  t129 = (v5947 ^ v5945)
  t130 = (v5949 * v5945)
  t131 = (v5960 >> 0x3c)
  t132 = (v5969 >> 0x20)
  t133 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t134 = (v5978 ^ v5956)
  t135 = (v6007 * v5945)
  t136 = (v6014 ^ v4503)
  t137 = (v6050 + v6042)
  t138 = (v6052 * v5279)
  t139 = (v6270 - v6064)
  t140 = concat(extract<63:8>(v5279), 0x0)
  t141 = (v6492 - v6064)
  t142 = (v6494 - v6293)
  t143 = (v6510 + v6502)
  t144 = (v6524 + v6064)
  t145 = (v6545 - v6537)
  t146 = (v6606 - v6064)
  t147 = (v6641 - v6293)
  t148 = (v6673 + v6665)
  t149 = (v6687 ^ v6683)
  t150 = (v6689 * v6683)
  t151 = (v6700 >> 0x3c)
  t152 = (v6709 >> 0x20)
  t153 = (v6711 >> (zext<64>(extract<7:0>(v6702)) & 0x3f))
  t154 = (v6727 ^ v6725)
  t155 = (v6729 * v6725)
  t156 = (v6740 >> 0x3c)
  t157 = (v6749 >> 0x20)
  t158 = (v6751 >> (zext<64>(extract<7:0>(v6742)) & 0x3f))
  t159 = (v6718 ^ v6696)
  t160 = (v6765 * v6683)
  t161 = (v6758 ^ v6736)
  t162 = (v6776 * v6725)
  t163 = (v6772 ^ v6783)
  t164 = (v6794 ^ v6787)
  t165 = (v6805 ^ v6803)
  t166 = (v6807 * v6803)
  t167 = (v6818 >> 0x3c)
  t168 = (v6827 >> 0x20)
  t169 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t170 = (v6836 ^ v6814)
  t171 = (v6843 * v6803)
  t172 = (v6850 ^ v6783)
  t173 = (v6861 ^ v6854)
  t174 = (v6872 ^ v6870)
  t175 = (v6874 * v6870)
  t176 = (v6885 >> 0x3c)
  t177 = (v6894 >> 0x20)
  t178 = (v6896 >> (zext<64>(extract<7:0>(v6887)) & 0x3f))
  t179 = (v6863 | v6796)
  t180 = (v6903 ^ v6881)
  t181 = (v6917 * v6870)
  t182 = (v6924 ^ v6783)
  t183 = (v6935 ^ v6928)
  t184 = (v6937 | v6910)
  t185 = concat(0x0, ((v6973 == 1) ? 0x1 : 0x0))
  t186 = (v7001 ^ v6999)
  t187 = (v7003 * v6999)
  t188 = (v7014 >> 0x3c)
  t189 = (v7023 >> 0x20)
  t190 = (v7025 >> (zext<64>(extract<7:0>(v7016)) & 0x3f))
  t191 = (v7032 ^ v7010)
  t192 = (v7039 * v6999)
  t193 = (v7046 ^ v6783)
  t194 = (v7050 - v6064)
  t195 = (v7057 - v6293)
  t196 = (v7097 + v7089)
  t197 = (v6064 + v2792)
  t198 = (v7107 + v6524)
  t199 = (v7162 * v7164)
  t200 = (v7172 * v4690)
  t201 = zext<?>(v7515)
  t202 = zext<?>(v7518)
  t203 = zext<?>(v7526)
  t204 = zext<?>(v7547)
  t205 = zext<?>(v7571)
  t206 = (v7596 - v7184)
  t207 = zext<?>(v7632)
  t208 = (v7603 + v7587)
  t209 = zext<?>(v7648)
  t210 = (v7665 - v7184)
  t211 = (v7667 + v7658)
  t212 = (v7164 - v7184)
  t213 = (v7687 - v7683)
  t214 = (v7683 + v7184)
  t215 = zext<?>(v7721)
  t216 = (v7726 * v7722)
  t217 = (v7728 - v7711)
  t218 = (v7675 - v7683)
  t219 = (v7770 + v7762)
  t220 = (v7722 - v7184)
  t221 = (v7780 - v7683)
  t222 = (v8420 - v8341)
  t223 = (v8519 * v8521)
  t224 = (v8527 * v8521)
  t225 = (v8533 * v8529)
  t226 = (v8535 + v8523)
  t227 = (v8547 * v8529)
  t228 = (v8576 * v8574)
  t229 = (v8582 * v8521)
  t230 = (v8578 + v8436)
  t231 = (v8566 + v8593)
  t232 = (v8593 + v8385)
  t233 = (v8601 + v8549)
  t234 = (v8603 + v8549)
  t235 = (v8549 - v8619)
  t236 = (v8631 + v8589)
  t237 = (v8539 + v8619)
  t238 = (v8623 - v8619)
  t239 = (v8770 - v8763)
  t240 = (0x377b4 + (v9315 + v9317))
  t241 = (v9550 * v9558)
  t242 = (v9527 + v9560)
  t243 = (v9583 - v9564)
  t244 = (v9593 + v9585)
  t245 = (v9628 * v9558)
  t246 = -(v9636)
  t247 = (v9659 + v9651)
  t248 = (v9651 - v9671)
  t249 = (v9683 + v9675)
  t250 = (v10021 * v10023)
  t251 = (v10025 - v10029)
  t252 = (v10031 * v4690)
  t253 = (v10063 + v10029)
  t254 = (v10056 - v10067)
  t255 = (v10087 - v10067)
  t256 = (v10089 + v10014)
  t257 = (v10023 - v10067)
  t258 = (v10105 - v10083)
  t259 = (v10097 - v10083)
  t260 = (v10143 + v10135)
  t261 = (v10083 + v10067)
  t262 = (v10232 - v10224)
  t263 = (v9560 + v9529)
  t264 = (v10258 + v10250)
  t265 = (v10295 + v6018)
  t266 = (v10336 + v10328)
  t267 = (v10360 + v10350)
  t268 = (v10382 + v10374)
  t269 = (v10396 + v9636)
  t270 = (v10404 + v9671)
  t271 = (v10452 + v10444)
  t272 = (v10454 + v9319)
  t273 = (v10638 * v10636)
  t274 = (v10644 >> 0x20)
  t275 = (v10653 >> 0x3c)
  t276 = (v10646 >> (zext<64>(extract<7:0>(v10655)) & 0x3f))
  t277 = (v10662 ^ v10640)
  t278 = (v10671 * v10636)
  t279 = (v10678 ^ v10634)
  t280 = (v10632 << 0x24)
  t281 = (v10689 | v10528)
  t282 = (v10716 * v10682)
  t283 = (v10722 ^ v10634)
  t284 = (v10724 ^ v10718)
  t285 = (v10682 * v10669)
  t286 = (v10742 - v10738)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v2805)
  t372 = extract<55:48>(v2805)
  t373 = extract<47:40>(v2805)
  t374 = extract<39:32>(v2805)
  t375 = extract<31:24>(v2805)
  t376 = extract<23:16>(v2805)
  t377 = extract<15:8>(v2805)
  t378 = extract<63:56>(v2818)
  t379 = extract<55:48>(v2818)
  t380 = extract<47:40>(v2818)
  t381 = extract<39:32>(v2818)
  t382 = extract<31:24>(v2818)
  t383 = extract<23:16>(v2818)
  t384 = extract<15:8>(v2818)
  t385 = extract<63:56>(v2831)
  t386 = extract<55:48>(v2831)
  t387 = extract<47:40>(v2831)
  t388 = extract<39:32>(v2831)
  t389 = extract<31:24>(v2831)
  t390 = extract<23:16>(v2831)
  t391 = extract<15:8>(v2831)
  t392 = extract<63:56>(v2844)
  t393 = extract<55:48>(v2844)
  t394 = extract<47:40>(v2844)
  t395 = extract<39:32>(v2844)
  t396 = extract<31:24>(v2844)
  t397 = extract<23:16>(v2844)
  t398 = extract<15:8>(v2844)
  t399 = extract<63:56>(v2980)
  t400 = extract<55:48>(v2980)
  t401 = extract<47:40>(v2980)
  t402 = extract<39:32>(v2980)
  t403 = extract<31:24>(v2980)
  t404 = extract<23:16>(v2980)
  t405 = extract<15:8>(v2980)
  t406 = extract<63:56>(v3006)
  t407 = extract<55:48>(v3006)
  t408 = extract<47:40>(v3006)
  t409 = extract<39:32>(v3006)
  t410 = extract<31:24>(v3006)
  t411 = extract<23:16>(v3006)
  t412 = extract<15:8>(v3006)
  t413 = extract<63:56>(v3019)
  t414 = extract<55:48>(v3019)
  t415 = extract<47:40>(v3019)
  t416 = extract<39:32>(v3019)
  t417 = extract<31:24>(v3019)
  t418 = extract<23:16>(v3019)
  t419 = extract<15:8>(v3019)
  t420 = extract<31:0>(v3716)
  t421 = (v3720 << 0x10)
  t422 = (v3731 << 0x9)
  t423 = (v3734 ^ v3723)
  t424 = (extract<31:0>(v3752) ^ extract<31:0>(v3716))
  t425 = extract<31:0>((v3760 * 0x8))
  t426 = (v3742 ^ v3767)
  t427 = (v3778 >> 0xc)
  t428 = (v3789 >> 0x1d)
  t429 = (v3792 ^ v3781)
  t430 = (v3810 >> 0x13)
  t431 = (v3821 >> 0x6)
  t432 = extract<31:0>(v3836)
  t433 = (v3813 ^ v3824)
  t434 = (v3853 ^ v3802)
  t435 = (v3861 ^ extract<31:0>(v3836))
  t436 = (v3869 & 0x7)
  t437 = extract<31:0>(v3834)
  t438 = (0x2 * extract<7:0>(v3834))
  t439 = zext<?>(v3896)
  t440 = (v3897 & 0x6)
  t441 = (v3877 ^ v3900)
  t442 = (v3908 | v3770)
  t443 = (v3824 ^ v3781)
  t444 = (extract<7:0>(v3836) ^ extract<7:0>(v3813))
  t445 = zext<?>(v3932)
  t446 = (v3924 ^ v3933)
  t447 = (v3900 ^ v3792)
  t448 = (v3936 & 0x7)
  t449 = (v3944 ^ v3952)
  t450 = (v3968 >> 0x11)
  t451 = (v3979 >> 0x4)
  t452 = (v3982 ^ v3971)
  t453 = (v3998 << 0xd)
  t454 = (v4009 << 0x6)
  t455 = (v3990 ^ v3759)
  t456 = (v3759 ^ v4012)
  t457 = (v4001 ^ v4030)
  t458 = extract<31:0>((v3961 + (v4039 * 0x8)))
  t459 = (v4082 >> 0x3)
  t460 = (v4085 ^ extract<31:0>(v3836))
  t461 = (v4101 >> 0x17)
  t462 = (v4104 ^ v4093)
  t463 = extract<63:56>(v3834)
  t464 = extract<55:48>(v3834)
  t465 = extract<47:40>(v3834)
  t466 = extract<39:32>(v3834)
  t467 = extract<31:24>(v3834)
  t468 = extract<23:16>(v3834)
  t469 = extract<15:8>(v3834)
  t470 = (v4120 >> 0xa)
  t471 = (v4134 & 0x1ff)
  t472 = (v4142 ^ v4112)
  t473 = (v4030 + v4030)
  t474 = (v4158 ^ v4150)
  t475 = (v4193 >> 0xb)
  t476 = extract<7:0>(v4196)
  t477 = zext<?>(v4204)
  t478 = (v4205 ^ v4012)
  t479 = (v4208 ^ v4020)
  t480 = (v4224 >> 0x18)
  t481 = (v4216 ^ v4227)
  t482 = (v3916 & 0xfffff)
  t483 = extract<31:0>(v4303)
  t484 = (v4311 << 0x14)
  t485 = (v4320 | v4260)
  t486 = extract<63:56>(v4503)
  t487 = extract<55:48>(v4503)
  t488 = extract<47:40>(v4503)
  t489 = extract<39:32>(v4503)
  t490 = extract<31:24>(v4503)
  t491 = extract<23:16>(v4503)
  t492 = extract<15:8>(v4503)
  t493 = (v4668 - v4675)
  t494 = (extract<31:0>(v4687) & extract<31:0>(v4615))
  t495 = extract<63:56>(v4690)
  t496 = extract<55:48>(v4690)
  t497 = extract<47:40>(v4690)
  t498 = extract<39:32>(v4690)
  t499 = extract<31:24>(v4689)
  t500 = extract<23:16>(v4689)
  t501 = extract<15:8>(v4689)
  t502 = extract<31:24>(v4328)
  t503 = extract<23:16>(v4328)
  t504 = extract<15:8>(v4328)
  t505 = extract<7:0>(v4328)
  t506 = extract<63:56>(v5411)
  t507 = extract<55:48>(v5411)
  t508 = extract<47:40>(v5411)
  t509 = extract<39:32>(v5411)
  t510 = extract<31:24>(v5411)
  t511 = extract<23:16>(v5411)
  t512 = extract<15:8>(v5411)
  t513 = extract<63:56>(v6018)
  t514 = extract<55:48>(v6018)
  t515 = extract<47:40>(v6018)
  t516 = extract<39:32>(v6018)
  t517 = extract<31:24>(v6018)
  t518 = extract<23:16>(v6018)
  t519 = extract<15:8>(v6018)
  t520 = extract<63:56>(v6524)
  t521 = extract<55:48>(v6524)
  t522 = extract<47:40>(v6524)
  t523 = extract<39:32>(v6524)
  t524 = extract<31:24>(v6524)
  t525 = extract<23:16>(v6524)
  t526 = extract<15:8>(v6524)
  t527 = extract<63:56>(v7143)
  t528 = extract<55:48>(v7143)
  t529 = extract<47:40>(v7143)
  t530 = extract<39:32>(v7143)
  t531 = extract<31:24>(v7143)
  t532 = extract<23:16>(v7143)
  t533 = extract<15:8>(v7143)
  t534 = extract<31:0>(v7513)
  t535 = (v7515 << 0x7)
  t536 = (v7518 ^ extract<31:0>(v7513))
  t537 = (v7526 >> 0x9)
  t538 = (v7547 ^ v7526)
  t539 = (v7571 << 0x1b)
  t540 = (v7632 ^ v7571)
  t541 = extract<63:56>(v7844)
  t542 = extract<55:48>(v7844)
  t543 = extract<47:40>(v7844)
  t544 = extract<39:32>(v7844)
  t545 = extract<31:24>(v7844)
  t546 = extract<23:16>(v7844)
  t547 = extract<15:8>(v7844)
  t548 = extract<63:56>(v8772)
  t549 = extract<55:48>(v8772)
  t550 = extract<47:40>(v8772)
  t551 = extract<39:32>(v8772)
  t552 = extract<31:24>(v8772)
  t553 = extract<23:16>(v8772)
  t554 = extract<15:8>(v8772)
  t555 = extract<63:56>(v9319)
  t556 = extract<55:48>(v9319)
  t557 = extract<47:40>(v9319)
  t558 = extract<39:32>(v9319)
  t559 = extract<31:24>(v9319)
  t560 = extract<23:16>(v9319)
  t561 = extract<15:8>(v9319)
  t562 = extract<63:56>(v9345)
  t563 = extract<55:48>(v9345)
  t564 = extract<47:40>(v9345)
  t565 = extract<39:32>(v9345)
  t566 = extract<31:24>(v9345)
  t567 = extract<23:16>(v9345)
  t568 = extract<15:8>(v9345)
  t569 = extract<63:56>(v8717)
  t570 = extract<55:48>(v8717)
  t571 = extract<47:40>(v8717)
  t572 = extract<39:32>(v8717)
  t573 = extract<31:24>(v8717)
  t574 = extract<23:16>(v8717)
  t575 = extract<15:8>(v8717)
  t576 = extract<63:56>(v9564)
  t577 = extract<55:48>(v9564)
  t578 = extract<47:40>(v9564)
  t579 = extract<39:32>(v9564)
  t580 = extract<31:24>(v9564)
  t581 = extract<23:16>(v9564)
  t582 = extract<15:8>(v9564)
  t583 = extract<63:56>(v9636)
  t584 = extract<55:48>(v9636)
  t585 = extract<47:40>(v9636)
  t586 = extract<39:32>(v9636)
  t587 = extract<31:24>(v9636)
  t588 = extract<23:16>(v9636)
  t589 = extract<15:8>(v9636)
  t590 = extract<63:56>(v10201)
  t591 = extract<55:48>(v10201)
  t592 = extract<47:40>(v10201)
  t593 = extract<39:32>(v10201)
  t594 = extract<31:24>(v10201)
  t595 = extract<23:16>(v10201)
  t596 = extract<15:8>(v10201)
  t597 = extract<63:56>(v10274)
  t598 = extract<55:48>(v10274)
  t599 = extract<47:40>(v10274)
  t600 = extract<39:32>(v10274)
  t601 = extract<31:24>(v10274)
  t602 = extract<23:16>(v10274)
  t603 = extract<15:8>(v10274)
  t604 = extract<63:56>(v10303)
  t605 = extract<55:48>(v10303)
  t606 = extract<47:40>(v10303)
  t607 = extract<39:32>(v10303)
  t608 = extract<31:24>(v10303)
  t609 = extract<23:16>(v10303)
  t610 = extract<15:8>(v10303)
  t611 = extract<63:56>(v10510)
  t612 = extract<55:48>(v10510)
  t613 = extract<47:40>(v10510)
  t614 = extract<39:32>(v10510)
  t615 = extract<31:24>(v10510)
  t616 = extract<23:16>(v10510)
  t617 = extract<15:8>(v10510)
  t618 = extract<63:56>(v10518)
  t619 = extract<55:48>(v10518)
  t620 = extract<47:40>(v10518)
  t621 = extract<39:32>(v10518)
  t622 = extract<31:24>(v10518)
  t623 = extract<23:16>(v10518)
  t624 = extract<15:8>(v10518)
  t625 = extract<63:56>(v10550)
  t626 = extract<55:48>(v10550)
  t627 = extract<47:40>(v10550)
  t628 = extract<39:32>(v10550)
  t629 = extract<31:24>(v10550)
  t630 = extract<23:16>(v10550)
  t631 = extract<15:8>(v10550)
  t632 = extract<63:56>(v10548)
  t633 = extract<55:48>(v10548)
  t634 = extract<47:40>(v10548)
  t635 = extract<39:32>(v10548)
  t636 = extract<31:24>(v10548)
  t637 = extract<23:16>(v10548)
  t638 = extract<15:8>(v10548)
  t639 = extract<7:0>(v10744)
  t640 = (0x2 * extract<7:0>(v10744))
  t641 = (0x3 * extract<7:0>(v10744))
  t642 = (0x4 * extract<7:0>(v10744))
  t643 = (0x5 * extract<7:0>(v10744))
  t644 = (0x6 * extract<7:0>(v10744))
  t645 = (0x7 * extract<7:0>(v10744))
  t646 = (0x8 * extract<7:0>(v10744))
  t647 = (0x9 * extract<7:0>(v10744))
  t648 = (0xa * extract<7:0>(v10744))
  t649 = (0xb * extract<7:0>(v10744))
  t650 = (0xc * extract<7:0>(v10744))
  t651 = (0xd * extract<7:0>(v10744))
  t652 = (0xe * extract<7:0>(v10744))
  t653 = (0xf * extract<7:0>(v10744))
  t654 = (0x10 * extract<7:0>(v10744))
  t655 = (0x11 * extract<7:0>(v10744))
  t656 = (0x12 * extract<7:0>(v10744))
  t657 = (0x13 * extract<7:0>(v10744))
  t658 = (0x14 * extract<7:0>(v10744))
  t659 = (0x15 * extract<7:0>(v10744))
  t660 = (0x16 * extract<7:0>(v10744))
  t661 = (0x17 * extract<7:0>(v10744))
  t662 = (0x18 * extract<7:0>(v10744))
  t663 = (0x19 * extract<7:0>(v10744))
  t664 = (0x1a * extract<7:0>(v10744))
  t665 = (0x1b * extract<7:0>(v10744))
  t666 = (0x1c * extract<7:0>(v10744))
  t667 = (0x1d * extract<7:0>(v10744))
  t668 = (0x1e * extract<7:0>(v10744))
  t669 = (0x1f * extract<7:0>(v10744))
  t670 = (0x20 * extract<7:0>(v10744))
  t671 = (0x21 * extract<7:0>(v10744))
  t672 = (0x22 * extract<7:0>(v10744))
  t673 = (0x23 * extract<7:0>(v10744))
  t674 = (0x24 * extract<7:0>(v10744))
  t675 = (0x25 * extract<7:0>(v10744))
  t676 = (0x26 * extract<7:0>(v10744))
  t677 = (0x27 * extract<7:0>(v10744))
  t678 = (0x28 * extract<7:0>(v10744))
  t679 = (0x29 * extract<7:0>(v10744))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401afe71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422a36d7: mov rbp, rsp
    rbp = v2770;

    // 0x1422a36e1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422a36ec: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422a36f5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1422a36fe: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1422a370a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1422a3719: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1422a3725: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1422a3743: mov rsi, rdx
    rsi = v2900;

    // 0x1422a3775: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1422a3788: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1422a3794: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1422a37a0: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1422a37af: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1422a37e9: mov r11, rcx
    r11 = v3032;

    // 0x1422a37f0: mov r8, r9
    r8 = v3036;

    // 0x1422a3814: or r10, rax
    r10 = v3125;

    // 0x1422a381f: mov r14, rcx
    r14 = v3032;

    // 0x1422a3826: mov rdx, r9
    rdx = v3036;

    // 0x1422a3877: or r10, r11
    r10 = v3254;

    // 0x1422a3886: mov r11, r9
    r11 = v3036;

    // 0x1422a38b4: btr r10, 0x3f
    r10 = v3270;

    // 0x1422a38c3: add r10, rax
    r10 = v3377;

    // 0x1422a38e5: mov rax, qword ptr [rbp - 0x10]
    rax = v2900;

    // 0x1422a3905: mov r15, r14
    r15 = v3432;

    // 0x1422a3924: or r10, r8
    r10 = v3489;

    // 0x1422a392f: mov r8, r14
    r8 = v3432;

    // 0x1422a3968: or r10, rdx
    r10 = v3588;

    // 0x1422a3997: btr r10, 0x3f
    r10 = v3604;

    // 0x1422a399f: add r10, rax
    r10 = v3698;

    // 0x1422a39ac: imul rdi, qword ptr [rbp - 0x68]
    rdi = t1;

    // 0x1422a39b1: mov eax, edi
    rax = t2;

    // 0x1422a39b3: shl eax, 0x10
    rax = t3;

    // 0x1422a39b6: mov ebx, edi
    rbx = t4;

    // 0x1422a39b8: shl ebx, 9
    rbx = t5;

    // 0x1422a39bb: xor ebx, eax
    rbx = t6;

    // 0x1422a39bd: mov rdx, rdi
    rdx = v3716;

    // 0x1422a39c0: shr rdx, 7
    rdx = t7;

    // 0x1422a39c4: xor edx, edi
    rdx = t8;

    // 0x1422a39c6: lea eax, [rdx*8]
    rax = t9;

    // 0x1422a39cd: xor ebx, eax
    rbx = t10;

    // 0x1422a39cf: mov r15d, edi
    r15 = t11;

    // 0x1422a39d2: shr r15d, 0xc
    r15 = t12;

    // 0x1422a39d6: mov r9d, edi
    r9 = t13;

    // 0x1422a39d9: shr r9d, 0x1d
    r9 = t14;

    // 0x1422a39dd: mov r8d, r9d
    r8 = t14;

    // 0x1422a39e0: xor r8d, r15d
    r8 = t15;

    // 0x1422a39e3: mov eax, edi
    rax = t16;

    // 0x1422a39e5: shr eax, 0x13
    rax = t17;

    // 0x1422a39e8: mov r14d, edi
    r14 = t18;

    // 0x1422a39eb: shr r14d, 6
    r14 = t19;

    // 0x1422a39ef: mov rsi, rdi
    rsi = v3716;

    // 0x1422a39f2: mov r11, rdi
    r11 = v3716;

    // 0x1422a39f5: shr rsi, 0x10
    rsi = t20;

    // 0x1422a39f9: mov edi, esi
    rdi = t21;

    // 0x1422a39fb: xor dil, al
    rdi = t22;

    // 0x1422a39fe: xor eax, r14d
    rax = t23;

    // 0x1422a3a01: xor eax, r8d
    rax = t24;

    // 0x1422a3a04: xor eax, esi
    rax = t25;

    // 0x1422a3a06: and eax, 7
    rax = t26;

    // 0x1422a3a09: mov r8d, r11d
    r8 = t27;

    // 0x1422a3a0c: add r8b, r11b
    r8 = t28;

    // 0x1422a3a0f: movzx r8d, r8b
    r8 = t29;

    // 0x1422a3a13: and r8d, 6
    r8 = t30;

    // 0x1422a3a17: xor eax, r8d
    rax = t31;

    // 0x1422a3a1a: or eax, ebx
    rax = t32;

    // 0x1422a3a1c: xor r14d, r15d
    r14 = t33;

    // 0x1422a3a1f: movzx edi, dil
    rdi = t34;

    // 0x1422a3a23: xor r14d, edi
    r14 = t35;

    // 0x1422a3a26: xor r8d, r9d
    r8 = t36;

    // 0x1422a3a29: and r14d, 7
    r14 = t37;

    // 0x1422a3a2d: xor r8d, r14d
    r8 = t38;

    // 0x1422a3a30: mov edi, r11d
    rdi = t39;

    // 0x1422a3a33: shr edi, 0x11
    rdi = t40;

    // 0x1422a3a36: mov r9d, r11d
    r9 = t41;

    // 0x1422a3a39: shr r9d, 4
    r9 = t42;

    // 0x1422a3a3d: xor r9d, edi
    r9 = t43;

    // 0x1422a3a40: mov edi, r11d
    rdi = t44;

    // 0x1422a3a43: shl edi, 0xd
    rdi = t45;

    // 0x1422a3a46: mov r14d, r11d
    r14 = t46;

    // 0x1422a3a49: shl r14d, 6
    r14 = t47;

    // 0x1422a3a4d: xor r9d, edx
    r9 = t48;

    // 0x1422a3a50: mov ebx, edx
    rbx = t8;

    // 0x1422a3a52: xor ebx, r14d
    rbx = t49;

    // 0x1422a3a55: xor edi, ebx
    rdi = t50;

    // 0x1422a3a57: lea edx, [r8 + rdi*8]
    rdx = t51;

    // 0x1422a3a5b: add eax, ecx
    rax = t32;

    // 0x1422a3a61: mov r8d, eax
    r8 = t32;

    // 0x1422a3a64: sub eax, edx
    rax = t32;

    // 0x1422a3a66: mov edx, r11d
    rdx = t52;

    // 0x1422a3a69: shr edx, 3
    rdx = t53;

    // 0x1422a3a6c: xor edx, esi
    rdx = t54;

    // 0x1422a3a6e: mov esi, r11d
    rsi = t55;

    // 0x1422a3a71: shr esi, 0x17
    rsi = t56;

    // 0x1422a3a74: xor esi, edx
    rsi = t57;

    // 0x1422a3a76: mov edx, r11d
    rdx = t58;

    // 0x1422a3a80: shr edx, 0xa
    rdx = t59;

    // 0x1422a3a83: and edx, 0x1ff
    rdx = t60;

    // 0x1422a3a89: xor edx, esi
    rdx = t61;

    // 0x1422a3a8b: add ebx, ebx
    rbx = t62;

    // 0x1422a3a8d: xor ebx, edx
    rbx = t63;

    // 0x1422a3a98: mov ecx, r11d
    rcx = t64;

    // 0x1422a3a9b: shr ecx, 0xb
    rcx = t65;

    // 0x1422a3a9e: movzx edx, cl
    rdx = t66;

    // 0x1422a3aa1: xor edx, r14d
    rdx = t67;

    // 0x1422a3aa4: xor edx, r9d
    rdx = t68;

    // 0x1422a3aa7: mov ecx, r11d
    rcx = t69;

    // 0x1422a3aaa: shr ecx, 0x18
    rcx = t70;

    // 0x1422a3aad: xor edx, ecx
    rdx = t71;

    // 0x1422a3ab6: and r8d, ecx
    r8 = t72;

    // 0x1422a3ab9: and eax, ecx
    rax = t73;

    // 0x1422a3acd: adc dx, di
    rdx = t74;

    // 0x1422a3ad0: sub edx, ebx
    rdx = t75;

    // 0x1422a3ad2: shl edx, 0x14
    rdx = t76;

    // 0x1422a3ad5: or edx, eax
    rdx = t77;

    // 0x1422a3ae1: mov r11, qword ptr [rbp - 0x30]
    r11 = v2870;

    // 0x1422a3aef: mov rdi, rsi
    rdi = v4347;

    // 0x1422a3af2: mov r12, qword ptr [rbp - 0x58]
    r12 = v2857;

    // 0x1422a3b0a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3006;

    // 0x1422a3b11: mov rbx, r8
    rbx = v4382;

    // 0x1422a3b14: xor rbx, r9
    rbx = t78;

    // 0x1422a3b17: imul rbx, r9
    rbx = t79;

    // 0x1422a3b1b: mov rcx, rbx
    rcx = v4393;

    // 0x1422a3b1e: shr rcx, 0x3c
    rcx = t80;

    // 0x1422a3b22: mov rax, rbx
    rax = v4393;

    // 0x1422a3b25: shr rax, 0x20
    rax = t81;

    // 0x1422a3b29: shr rax, cl
    rax = t82;

    // 0x1422a3b39: mov r15, rcx
    r15 = v4424;

    // 0x1422a3b40: xor rax, rbx
    rax = t83;

    // 0x1422a3b43: imul rax, r9
    rax = t84;

    // 0x1422a3b51: mov rbx, r8
    rbx = v4382;

    // 0x1422a3b54: xor rbx, rdi
    rbx = t85;

    // 0x1422a3b57: imul rbx, rdi
    rbx = t86;

    // 0x1422a3b5b: mov rcx, rbx
    rcx = v4467;

    // 0x1422a3b5e: shr rcx, 0x3c
    rcx = t87;

    // 0x1422a3b62: mov r9, rbx
    r9 = v4467;

    // 0x1422a3b65: shr r9, 0x20
    r9 = t88;

    // 0x1422a3b69: shr r9, cl
    r9 = t89;

    // 0x1422a3b6c: xor r9, rbx
    r9 = t90;

    // 0x1422a3b6f: imul r9, rdi
    r9 = t91;

    // 0x1422a3b73: xor rax, r9
    rax = t92;

    // 0x1422a3b80: xor rdi, rax
    rdi = t93;

    // 0x1422a3b8d: mov rbx, r8
    rbx = v4382;

    // 0x1422a3b90: xor rbx, rax
    rbx = t94;

    // 0x1422a3b93: imul rbx, rax
    rbx = t95;

    // 0x1422a3b97: mov rcx, rbx
    rcx = v4534;

    // 0x1422a3b9a: shr rcx, 0x3c
    rcx = t96;

    // 0x1422a3b9e: mov r14, rbx
    r14 = v4534;

    // 0x1422a3ba1: shr r14, 0x20
    r14 = t97;

    // 0x1422a3ba5: shr r14, cl
    r14 = t98;

    // 0x1422a3ba8: xor r14, rbx
    r14 = t99;

    // 0x1422a3bab: imul r14, rax
    r14 = t100;

    // 0x1422a3baf: xor r14, r9
    r14 = t101;

    // 0x1422a3bc0: xor rcx, r14
    rcx = t102;

    // 0x1422a3bc5: or rcx, rdi
    rcx = t103;

    // 0x1422a3bc8: sete al
    rax = t104;

    // 0x1422a3bd5: mov rbx, r8
    rbx = v4382;

    // 0x1422a3bd8: xor rbx, rdi
    rbx = t105;

    // 0x1422a3bdb: imul rbx, rdi
    rbx = t106;

    // 0x1422a3bdf: mov rcx, rbx
    rcx = v4628;

    // 0x1422a3be2: shr rcx, 0x3c
    rcx = t107;

    // 0x1422a3be6: mov r14, rbx
    r14 = v4628;

    // 0x1422a3be9: shr r14, 0x20
    r14 = t108;

    // 0x1422a3bed: shr r14, cl
    r14 = t109;

    // 0x1422a3bf0: xor r14, rbx
    r14 = t110;

    // 0x1422a3bf3: imul r14, rdi
    r14 = t111;

    // 0x1422a3bf7: xor r14, r9
    r14 = t112;

    // 0x1422a3c0c: sete bl
    rbx = t113;

    // 0x1422a3c0f: and ebx, eax
    rbx = t114;

    // 0x1422a3c15: imul rbx, r15
    rbx = t115;

    // 0x1422a3c25: mov r15, r11
    r15 = v4338;

    // 0x1422a3c63: sub rcx, rbx
    rcx = t116;

    // 0x1422a3c70: add r9, rcx
    r9 = t117;

    // 0x1422a3c73: mov r14, r12
    r14 = v4351;

    // 0x1422a3caf: mov r12, rdi
    r12 = v4857;

    // 0x1422a3cb2: xor r12, r10
    r12 = v4861;

    // 0x1422a3cb9: mov rcx, r12
    rcx = v4872;

    // 0x1422a3cc0: mov rsi, r12
    rsi = v4872;

    // 0x1422a3cd4: mov rdx, rdi
    rdx = v4857;

    // 0x1422a3cd7: xor rdx, r11
    rdx = v4901;

    // 0x1422a3cde: mov rcx, rdx
    rcx = v4912;

    // 0x1422a3ce5: mov rax, rdx
    rax = v4912;

    // 0x1422a3d00: mov r11, rsi
    r11 = v4948;

    // 0x1422a3d1a: mov rsi, rdi
    rsi = v4857;

    // 0x1422a3d24: xor rdi, rax
    rdi = v4981;

    // 0x1422a3d2b: mov rcx, rdi
    rcx = v5003;

    // 0x1422a3d32: mov r10, rdi
    r10 = v5003;

    // 0x1422a3d39: shr r10, cl
    r10 = v5018;

    // 0x1422a3d5a: imul r9, qword ptr [rbp - 0x28]
    r9 = v4810;

    // 0x1422a3d73: mov rdx, rsi
    rdx = v4983;

    // 0x1422a3d76: xor rdx, rax
    rdx = v5090;

    // 0x1422a3d7d: mov rcx, rdx
    rcx = v5101;

    // 0x1422a3d84: mov rdi, rdx
    rdi = v5101;

    // 0x1422a3db4: mov r12, rax
    r12 = v5162;

    // 0x1422a3dbb: add r8, qword ptr [rbp - 0x70]
    r8 = v4424;

    // 0x1422a3dbf: sub r8, rbx
    r8 = t118;

    // 0x1422a3dc2: mov r10, qword ptr [rbp - 0x58]
    r10 = v2857;

    // 0x1422a3dc9: add r13, rbx
    r13 = t119;

    // 0x1422a3dcc: sub r8, r9
    r8 = t120;

    // 0x1422a3dcf: add r13, r9
    r13 = t121;

    // 0x1422a3dd2: mov r11, qword ptr [rbp - 0x10]
    r11 = v2900;

    // 0x1422a3dda: add r13, r8
    r13 = v5228;

    // 0x1422a3dea: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4353;

    // 0x1422a3dfe: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4690;

    // 0x1422a3e02: mov rcx, rbx
    rcx = v5279;

    // 0x1422a3e05: imul rcx, rax
    rcx = t122;

    // 0x1422a3e19: sub rdx, rcx
    rdx = t123;

    // 0x1422a3e26: add rsi, rdx
    rsi = t124;

    // 0x1422a3e4a: add rdi, rax
    rdi = v5271;

    // 0x1422a3e4d: sub rdi, rcx
    rdi = t125;

    // 0x1422a3e53: add r9, rcx
    r9 = t126;

    // 0x1422a3e56: mov r10, qword ptr [rbp - 0x28]
    r10 = v4761;

    // 0x1422a3e5a: imul rsi, r10
    rsi = v5314;

    // 0x1422a3e5e: sub rdi, rsi
    rdi = t127;

    // 0x1422a3e61: add r9, rsi
    r9 = t128;

    // 0x1422a3e68: add r9, rdi
    r9 = v5399;

    // 0x1422a3e8c: mov rsi, r15
    rsi = v4721;

    // 0x1422a3e9f: imul rdx, r10
    rdx = v5460;

    // 0x1422a3ea3: mov r15, r10
    r15 = v5385;

    // 0x1422a3eb3: mov r14, rsi
    r14 = v5448;

    // 0x1422a3ee4: mov r12, r11
    r12 = v5236;

    // 0x1422a3ee7: add rax, rsi
    rax = v5529;

    // 0x1422a3f0a: mov rdi, rax
    rdi = v5571;

    // 0x1422a3f0d: mov r11, rax
    r11 = v5571;

    // 0x1422a3f10: xor rdi, rsi
    rdi = v5575;

    // 0x1422a3f17: mov rcx, rdi
    rcx = v5588;

    // 0x1422a3f1e: mov r9, rdi
    r9 = v5588;

    // 0x1422a3f32: mov r8, r11
    r8 = v5579;

    // 0x1422a3f35: xor r8, rax
    r8 = v5617;

    // 0x1422a3f3c: mov rcx, r8
    rcx = v5628;

    // 0x1422a3f43: mov rdx, r8
    rdx = v5628;

    // 0x1422a3f65: mov rdi, r11
    rdi = v5579;

    // 0x1422a3f68: xor rdi, rax
    rdi = v5679;

    // 0x1422a3f6f: mov rcx, rdi
    rcx = v5690;

    // 0x1422a3f76: mov rsi, rdi
    rsi = v5690;

    // 0x1422a3f7d: shr rsi, cl
    rsi = v5705;

    // 0x1422a3f94: mov rdi, r11
    rdi = v5579;

    // 0x1422a3f9e: xor rdi, rax
    rdi = v5737;

    // 0x1422a3fa5: mov rcx, rdi
    rcx = v5759;

    // 0x1422a3fac: mov r8, rdi
    r8 = v5759;

    // 0x1422a4001: mov r8, r11
    r8 = v5579;

    // 0x1422a4004: xor r8, rax
    r8 = v5868;

    // 0x1422a400b: mov rcx, r8
    rcx = v5879;

    // 0x1422a4012: mov r9, r8
    r9 = v5879;

    // 0x1422a4044: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3006;

    // 0x1422a404b: xor rdx, rax
    rdx = t129;

    // 0x1422a404e: imul rdx, rax
    rdx = t130;

    // 0x1422a4052: mov rcx, rdx
    rcx = v5956;

    // 0x1422a4055: shr rcx, 0x3c
    rcx = t131;

    // 0x1422a4059: mov r9, rdx
    r9 = v5956;

    // 0x1422a405c: shr r9, 0x20
    r9 = t132;

    // 0x1422a4060: shr r9, cl
    r9 = t133;

    // 0x1422a4078: xor r9, rdx
    r9 = t134;

    // 0x1422a407b: imul r9, rax
    r9 = t135;

    // 0x1422a407f: xor r9, qword ptr [rbp - 8]
    r9 = t136;

    // 0x1422a408e: mov rax, r9
    rax = v6018;

    // 0x1422a4091: sub rax, rsi
    rax = v6040;

    // 0x1422a409e: add r10, rax
    r10 = t137;

    // 0x1422a40a1: imul r10, rbx
    r10 = t138;

    // 0x1422a40a5: add r10, rsi
    r10 = v6060;

    // 0x1422a40b2: mov r9, rcx
    r9 = v5987;

    // 0x1422a40b5: mov rdi, rcx
    rdi = v5987;

    // 0x1422a40b8: xor rdi, rsi
    rdi = v6072;

    // 0x1422a40bf: mov rcx, rdi
    rcx = v6085;

    // 0x1422a40c6: mov rdx, rdi
    rdx = v6085;

    // 0x1422a40da: mov r8, r9
    r8 = v6074;

    // 0x1422a40dd: mov r11, r9
    r11 = v6074;

    // 0x1422a40e0: xor r8, rax
    r8 = v6114;

    // 0x1422a40e7: mov rcx, r8
    rcx = v6127;

    // 0x1422a40ee: mov r9, r8
    r9 = v6127;

    // 0x1422a4120: mov rdi, r11
    rdi = v6118;

    // 0x1422a4123: xor rdi, rax
    rdi = v6194;

    // 0x1422a412a: mov rcx, rdi
    rcx = v6205;

    // 0x1422a4131: mov r8, rdi
    r8 = v6205;

    // 0x1422a4162: sub rdi, r10
    rdi = t139;

    // 0x1422a416c: imul rdi, rcx
    rdi = v6272;

    // 0x1422a4173: sete bl
    rbx = t140;

    // 0x1422a4180: mov rsi, r11
    rsi = v6118;

    // 0x1422a4187: xor rsi, rax
    rsi = v6306;

    // 0x1422a418e: mov rcx, rsi
    rcx = v6328;

    // 0x1422a4195: mov r8, rsi
    r8 = v6328;

    // 0x1422a419f: and bl, r15b
    rbx = t140;

    // 0x1422a41be: mov r8, rcx
    r8 = v6399;

    // 0x1422a41cb: mov rsi, r11
    rsi = v6118;

    // 0x1422a41ce: xor rsi, rax
    rsi = v6403;

    // 0x1422a41d5: mov rcx, rsi
    rcx = v6414;

    // 0x1422a41dc: mov r9, rsi
    r9 = v6414;

    // 0x1422a4204: mov rax, r9
    rax = v6474;

    // 0x1422a4207: sub rax, r10
    rax = t141;

    // 0x1422a420a: sub rax, rdi
    rax = t142;

    // 0x1422a4217: add rdx, rax
    rdx = t143;

    // 0x1422a421e: lea rax, [rdi + rdx]
    rax = v6293;

    // 0x1422a4229: add rax, r10
    rax = t144;

    // 0x1422a4236: sub rsi, rax
    rsi = t145;

    // 0x1422a4243: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4857;

    // 0x1422a424a: xor r8, rax
    r8 = v6555;

    // 0x1422a4251: mov rcx, r8
    rcx = v6566;

    // 0x1422a4258: mov r9, r8
    r9 = v6566;

    // 0x1422a4270: mov r13, r12
    r13 = v5541;

    // 0x1422a4284: sub r9, r10
    r9 = t146;

    // 0x1422a4287: sub r9, rdi
    r9 = t147;

    // 0x1422a428a: sub r9, rdx
    r9 = v6649;

    // 0x1422a428d: sub r9, rsi
    r9 = v6657;

    // 0x1422a429a: add rax, r9
    rax = t148;

    // 0x1422a42a7: mov r12, qword ptr [rbp - 0x98]
    r12 = v2831;

    // 0x1422a42ae: mov r14, r12
    r14 = v6685;

    // 0x1422a42b1: xor r14, r9
    r14 = t149;

    // 0x1422a42b4: imul r14, r9
    r14 = t150;

    // 0x1422a42b8: mov rcx, r14
    rcx = v6696;

    // 0x1422a42bb: shr rcx, 0x3c
    rcx = t151;

    // 0x1422a42bf: mov rbx, r14
    rbx = v6696;

    // 0x1422a42c2: shr rbx, 0x20
    rbx = t152;

    // 0x1422a42c6: shr rbx, cl
    rbx = t153;

    // 0x1422a42d3: mov r15, r12
    r15 = v6685;

    // 0x1422a42d6: xor r15, r11
    r15 = t154;

    // 0x1422a42d9: imul r15, r11
    r15 = t155;

    // 0x1422a42dd: mov rcx, r15
    rcx = v6736;

    // 0x1422a42e0: shr rcx, 0x3c
    rcx = t156;

    // 0x1422a42e4: mov r8, r15
    r8 = v6736;

    // 0x1422a42e7: shr r8, 0x20
    r8 = t157;

    // 0x1422a42eb: shr r8, cl
    r8 = t158;

    // 0x1422a42ee: xor rbx, r14
    rbx = t159;

    // 0x1422a42f1: imul rbx, r9
    rbx = t160;

    // 0x1422a42f5: xor r8, r15
    r8 = t161;

    // 0x1422a42f8: imul r8, r11
    r8 = t162;

    // 0x1422a42fc: xor rbx, r8
    rbx = t163;

    // 0x1422a4309: xor r9, rbx
    r9 = t164;

    // 0x1422a4316: mov rbx, r12
    rbx = v6685;

    // 0x1422a4319: xor rbx, r11
    rbx = t165;

    // 0x1422a431c: imul rbx, r11
    rbx = t166;

    // 0x1422a4320: mov rcx, rbx
    rcx = v6814;

    // 0x1422a4323: shr rcx, 0x3c
    rcx = t167;

    // 0x1422a4327: mov r14, rbx
    r14 = v6814;

    // 0x1422a432a: shr r14, 0x20
    r14 = t168;

    // 0x1422a432e: shr r14, cl
    r14 = t169;

    // 0x1422a4331: xor r14, rbx
    r14 = t170;

    // 0x1422a4334: imul r14, r11
    r14 = t171;

    // 0x1422a4338: xor r14, r8
    r14 = t172;

    // 0x1422a4345: xor rbx, r14
    rbx = t173;

    // 0x1422a4352: mov r14, r12
    r14 = v6685;

    // 0x1422a4355: xor r14, r11
    r14 = t174;

    // 0x1422a4358: imul r14, r11
    r14 = t175;

    // 0x1422a435c: mov rcx, r14
    rcx = v6881;

    // 0x1422a435f: shr rcx, 0x3c
    rcx = t176;

    // 0x1422a4363: mov r15, r14
    r15 = v6881;

    // 0x1422a4366: shr r15, 0x20
    r15 = t177;

    // 0x1422a436a: shr r15, cl
    r15 = t178;

    // 0x1422a436d: or rbx, r9
    rbx = t179;

    // 0x1422a4370: xor r15, r14
    r15 = t180;

    // 0x1422a4373: imul r15, r11
    r15 = t181;

    // 0x1422a4377: xor r15, r8
    r15 = t182;

    // 0x1422a4384: xor rcx, r15
    rcx = t183;

    // 0x1422a4387: mov r9, qword ptr [rbp - 0x18]
    r9 = v5162;

    // 0x1422a4396: or rcx, rbx
    rcx = t184;

    // 0x1422a439e: sete cl
    rcx = t185;

    // 0x1422a43a4: mov r14, rcx
    r14 = v6979;

    // 0x1422a43b5: mov rbx, r12
    rbx = v6685;

    // 0x1422a43b8: xor rbx, r9
    rbx = t186;

    // 0x1422a43bb: imul rbx, r9
    rbx = t187;

    // 0x1422a43bf: mov rcx, rbx
    rcx = v7010;

    // 0x1422a43c2: shr rcx, 0x3c
    rcx = t188;

    // 0x1422a43c6: mov r11, rbx
    r11 = v7010;

    // 0x1422a43c9: shr r11, 0x20
    r11 = t189;

    // 0x1422a43cd: shr r11, cl
    r11 = t190;

    // 0x1422a43d0: xor r11, rbx
    r11 = t191;

    // 0x1422a43d3: imul r11, r9
    r11 = t192;

    // 0x1422a43d7: xor r11, r8
    r11 = t193;

    // 0x1422a43da: sub r11, r10
    r11 = t194;

    // 0x1422a43dd: sub r11, rdi
    r11 = t195;

    // 0x1422a43e0: sub r11, rdx
    r11 = v7065;

    // 0x1422a43e3: sub r11, rsi
    r11 = v7073;

    // 0x1422a43e6: sub r11, rax
    r11 = v7081;

    // 0x1422a43f3: add rcx, r11
    rcx = t196;

    // 0x1422a43f6: add r10, qword ptr [rbp - 0xb0]
    r10 = t197;

    // 0x1422a43fd: add r10, qword ptr [rbp - 0xe0]
    r10 = t198;

    // 0x1422a4404: add r10, rsi
    r10 = v7115;

    // 0x1422a4407: add r10, rax
    r10 = v7123;

    // 0x1422a440e: add r10, rcx
    r10 = v7131;

    // 0x1422a4422: mov r13, qword ptr [rbp - 0x68]
    r13 = v2805;

    // 0x1422a4426: imul rdx, r13
    rdx = t199;

    // 0x1422a442a: mov r10, qword ptr [rbp - 0x60]
    r10 = v6118;

    // 0x1422a442e: sub rdx, r10
    rdx = v7166;

    // 0x1422a4431: imul rdx, qword ptr [rbp - 0x20]
    rdx = t200;

    // 0x1422a4436: add rdx, r10
    rdx = v7180;

    // 0x1422a445f: mov rax, r10
    rax = v7170;

    // 0x1422a4466: mov rcx, r10
    rcx = v7170;

    // 0x1422a44ae: mov r12, r10
    r12 = v7170;

    // 0x1422a44b1: mov rdi, r10
    rdi = v7170;

    // 0x1422a44f7: mov r9, qword ptr [rbp - 0x30]
    r9 = v2870;

    // 0x1422a4504: mov r10, qword ptr [rbp - 0x90]
    r10 = v3834;

    // 0x1422a450b: mov r8d, r10d
    r8 = t201;

    // 0x1422a450e: shl r8d, cl
    r8 = t202;

    // 0x1422a4511: xor r8d, r10d
    r8 = t203;

    // 0x1422a4517: mov r10, r9
    r10 = v7494;

    // 0x1422a451d: mov r9d, r8d
    r9 = t203;

    // 0x1422a4520: shr r9d, cl
    r9 = t204;

    // 0x1422a4527: xor r9d, r8d
    r9 = t205;

    // 0x1422a4540: sub rsi, rdx
    rsi = t206;

    // 0x1422a4543: mov rdi, r10
    rdi = v7536;

    // 0x1422a454e: mov r10d, r9d
    r10 = t205;

    // 0x1422a4551: shl r10d, cl
    r10 = t207;

    // 0x1422a4554: add rsi, rax
    rsi = t208;

    // 0x1422a4557: xor r10d, r9d
    r10 = t209;

    // 0x1422a4567: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2857;

    // 0x1422a456b: sub rcx, rdx
    rcx = t210;

    // 0x1422a456e: add rcx, rax
    rcx = t211;

    // 0x1422a4571: imul rsi, qword ptr [rbp - 8]
    rsi = v7640;

    // 0x1422a4576: sub r13, rdx
    r13 = t212;

    // 0x1422a4579: sub r13, rsi
    r13 = t213;

    // 0x1422a457c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6445;

    // 0x1422a4587: lea rax, [rsi + rdx]
    rax = t214;

    // 0x1422a458b: add rax, r13
    rax = v7709;

    // 0x1422a458e: mov r9, r13
    r9 = v7705;

    // 0x1422a4591: rol r10d, 3
    r10 = t215;

    // 0x1422a459f: imul rdi, r10
    rdi = t216;

    // 0x1422a45a3: sub rdi, rax
    rdi = t217;

    // 0x1422a45a6: mov r13, qword ptr [rbp - 0x28]
    r13 = v6624;

    // 0x1422a45ae: sub rcx, rsi
    rcx = t218;

    // 0x1422a45b1: sub rcx, r9
    rcx = v7746;

    // 0x1422a45b4: sub rcx, rdi
    rcx = v7754;

    // 0x1422a45c1: add r8, rcx
    r8 = t219;

    // 0x1422a45c4: sub r10, rdx
    r10 = t220;

    // 0x1422a45c7: sub r10, rsi
    r10 = t221;

    // 0x1422a45ca: sub r10, r9
    r10 = v7788;

    // 0x1422a45cd: add rax, rdi
    rax = v7711;

    // 0x1422a45d0: sub r10, rdi
    r10 = v7796;

    // 0x1422a45d8: add rax, r8
    rax = v7804;

    // 0x1422a45db: sub r10, r8
    r10 = v7812;

    // 0x1422a45e3: add r10, rax
    r10 = v7824;

    // 0x1422a45ed: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2993;

    // 0x1422a45f1: mov rsi, rdi
    rsi = v7863;

    // 0x1422a4602: mov rax, rsi
    rax = v7867;

    // 0x1422a4608: mov rcx, rax
    rcx = v7878;

    // 0x1422a4620: mov r8, rdi
    r8 = v7863;

    // 0x1422a4638: add rax, rcx
    rax = v7883;

    // 0x1422a4647: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5411;

    // 0x1422a464e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5543;

    // 0x1422a4683: mov r8, rax
    r8 = v7938;

    // 0x1422a468a: mov rsi, rax
    rsi = v7938;

    // 0x1422a46cf: mov r9, rax
    r9 = v7938;

    // 0x1422a4740: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2870;

    // 0x1422a474e: mov r9, qword ptr [rbp - 0x38]
    r9 = v4731;

    // 0x1422a4752: or r9, rax
    r9 = v8356;

    // 0x1422a4762: mov r15, rsi
    r15 = v8348;

    // 0x1422a4772: or r12, r13
    r12 = v7740;

    // 0x1422a4775: or r9, r12
    r9 = v8393;

    // 0x1422a4778: mov r14, r12
    r14 = v8393;

    // 0x1422a477f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2818;

    // 0x1422a4783: sub rdi, rcx
    rdi = t222;

    // 0x1422a4786: mov rdx, rdi
    rdx = v8422;

    // 0x1422a478d: mov r8, qword ptr [rbp - 0x58]
    r8 = v2857;

    // 0x1422a4798: add rcx, rdx
    rcx = v8341;

    // 0x1422a479b: sub rsi, rdx
    rsi = v8440;

    // 0x1422a479e: sub rdi, rdx
    rdi = v8422;

    // 0x1422a47a1: mov r11, qword ptr [rbp - 0x18]
    r11 = v6946;

    // 0x1422a47a9: add rcx, rsi
    rcx = v8448;

    // 0x1422a47ac: sub rdi, rsi
    rdi = v8464;

    // 0x1422a47af: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6979;

    // 0x1422a47b7: add rdi, rcx
    rdi = v8478;

    // 0x1422a47c8: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2844;

    // 0x1422a47cf: imul rdx, rdi
    rdx = t223;

    // 0x1422a47d3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4690;

    // 0x1422a47d7: imul rsi, rdi
    rsi = t224;

    // 0x1422a47e5: imul rcx, rsi
    rcx = t225;

    // 0x1422a47e9: add rcx, rdx
    rcx = t226;

    // 0x1422a47f6: imul r10, rsi
    r10 = t227;

    // 0x1422a4807: mov r12, r15
    r12 = v8381;

    // 0x1422a4821: mov rdx, rdi
    rdx = v8521;

    // 0x1422a4824: imul rdx, rsi
    rdx = t228;

    // 0x1422a482b: imul rsi, rdi
    rsi = t229;

    // 0x1422a482f: add rdx, r8
    rdx = t230;

    // 0x1422a4832: lea rdi, [r15 + rdx]
    rdi = t231;

    // 0x1422a4836: add rdx, rax
    rdx = t232;

    // 0x1422a4839: add rdi, r10
    rdi = t233;

    // 0x1422a483c: imul rdi, qword ptr [rbp - 8]
    rdi = v8611;

    // 0x1422a4841: add rdx, r10
    rdx = t234;

    // 0x1422a4844: sub r10, rdi
    r10 = t235;

    // 0x1422a4847: add r10, rsi
    r10 = t236;

    // 0x1422a484a: add rcx, rdi
    rcx = t237;

    // 0x1422a484d: sub rdx, rdi
    rdx = t238;

    // 0x1422a4850: mov rax, r14
    rax = v8407;

    // 0x1422a4857: add rcx, rax
    rcx = v8647;

    // 0x1422a485a: sub rdx, rax
    rdx = v8655;

    // 0x1422a485d: sub r10, rax
    r10 = v8639;

    // 0x1422a4864: add rcx, rdx
    rcx = v8669;

    // 0x1422a4867: sub r10, rdx
    r10 = v8685;

    // 0x1422a486e: add r10, rcx
    r10 = v8697;

    // 0x1422a4898: mov rax, qword ptr [rbp - 0x50]
    rax = v2980;

    // 0x1422a489c: sub rax, r12
    rax = t239;

    // 0x1422a48a3: mov rcx, r9
    rcx = v8400;

    // 0x1422a48ae: add r12, rcx
    r12 = v8763;

    // 0x1422a48b6: mov r14, qword ptr [rbp - 0x60]
    r14 = v6118;

    // 0x1422a48dc: mov rcx, r14
    rcx = v8818;

    // 0x1422a48e3: mov rax, r14
    rax = v8818;

    // 0x1422a492b: mov r8, r14
    r8 = v8818;

    // 0x1422a4932: mov r15, r14
    r15 = v8818;

    // 0x1422a49b8: mov r9, r14
    r9 = v8818;

    // 0x1422a49f8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7143;

    // 0x1422a49ff: lea rsi, [rsi + rdx + 0x377b4]
    rsi = t240;

    // 0x1422a4a0b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2673;

    // 0x1422a4a15: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7844;

    // 0x1422a4a20: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8500;

    // 0x1422a4a58: btr r13, 0x3f
    r13 = v9214;

    // 0x1422a4a63: mov rax, qword ptr [rbp - 0x50]
    rax = v8772;

    // 0x1422a4a67: sub rax, qword ptr [rbp - 0x38]
    rax = v9472;

    // 0x1422a4a70: add r12, r13
    r12 = v8808;

    // 0x1422a4a73: sub rax, r13
    rax = v9474;

    // 0x1422a4a7b: add rax, r12
    rax = v9486;

    // 0x1422a4a85: mov rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x1422a4a8c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5824;

    // 0x1422a4aa4: mov rax, qword ptr [rbp - 0x20]
    rax = v4690;

    // 0x1422a4aa8: imul rdi, rax
    rdi = t241;

    // 0x1422a4aac: add rcx, rdi
    rcx = t242;

    // 0x1422a4ab3: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6474;

    // 0x1422a4aba: sub rdx, rcx
    rdx = t243;

    // 0x1422a4ac7: add rcx, rdx
    rcx = t244;

    // 0x1422a4aca: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6445;

    // 0x1422a4af2: add rcx, rbx
    rcx = v9626;

    // 0x1422a4af5: imul rcx, rax
    rcx = t245;

    // 0x1422a4afd: sub rbx, rcx
    rbx = t246;

    // 0x1422a4b0a: add r13, rbx
    r13 = t247;

    // 0x1422a4b0d: mov rax, qword ptr [rbp - 8]
    rax = v6280;

    // 0x1422a4b11: imul r13, rax
    r13 = v9661;

    // 0x1422a4b15: sub rbx, r13
    rbx = t248;

    // 0x1422a4b22: add r11, rbx
    r11 = t249;

    // 0x1422a4b29: or r14, rax
    r14 = v9669;

    // 0x1422a4b2c: mov r10, qword ptr [rbp - 0x78]
    r10 = v2993;

    // 0x1422a4b3e: mov rsi, r14
    rsi = v9706;

    // 0x1422a4b45: add rsi, qword ptr [rbp - 0xf8]
    rsi = v5579;

    // 0x1422a4b68: add r9, rcx
    r9 = v9736;

    // 0x1422a4b75: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4857;

    // 0x1422a4b7c: mov rax, r15
    rax = v9748;

    // 0x1422a4b7f: xor rax, r8
    rax = v9746;

    // 0x1422a4b86: mov rcx, rax
    rcx = v9759;

    // 0x1422a4b8d: mov r12, rax
    r12 = v9759;

    // 0x1422a4bb6: xor r15, r8
    r15 = v9805;

    // 0x1422a4bbd: mov rax, r15
    rax = v9814;

    // 0x1422a4bc0: mov rcx, r15
    rcx = v9814;

    // 0x1422a4be5: add r9, r14
    r9 = v9738;

    // 0x1422a4be8: add rdx, r14
    rdx = v9728;

    // 0x1422a4bf0: add rax, rdx
    rax = v9863;

    // 0x1422a4bf3: sub rax, r9
    rax = v9890;

    // 0x1422a4c0d: mov r12, qword ptr [rbp - 0x30]
    r12 = v2870;

    // 0x1422a4c14: add rax, rdx
    rax = v9920;

    // 0x1422a4c17: add rsi, r9
    rsi = v9886;

    // 0x1422a4c1a: sub rax, r9
    rax = v9927;

    // 0x1422a4c1d: mov r14, qword ptr [rbp - 0x18]
    r14 = v6946;

    // 0x1422a4c25: add rsi, rcx
    rsi = v9953;

    // 0x1422a4c28: sub rax, rcx
    rax = v9943;

    // 0x1422a4c38: mov r15, qword ptr [rbp - 0x10]
    r15 = v6979;

    // 0x1422a4c40: add rcx, rsi
    rcx = v9957;

    // 0x1422a4c43: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2673;

    // 0x1422a4c5b: mov rcx, r12
    rcx = v9918;

    // 0x1422a4c6b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3019;

    // 0x1422a4c72: imul rdx, rsi
    rdx = t250;

    // 0x1422a4c76: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3006;

    // 0x1422a4c7d: sub rdx, r9
    rdx = t251;

    // 0x1422a4c86: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8744;

    // 0x1422a4c90: imul rdx, qword ptr [rbp - 0x20]
    rdx = t252;

    // 0x1422a4c95: add rdx, r9
    rdx = t253;

    // 0x1422a4c98: sub r10, rdx
    r10 = t254;

    // 0x1422a4c9b: imul r10, qword ptr [rbp - 8]
    r10 = v10075;

    // 0x1422a4ca0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2857;

    // 0x1422a4ca4: sub rcx, rdx
    rcx = t255;

    // 0x1422a4ca7: add rcx, rax
    rcx = t256;

    // 0x1422a4caa: sub rsi, rdx
    rsi = t257;

    // 0x1422a4cad: sub rsi, r10
    rsi = t258;

    // 0x1422a4cb0: mov r9, qword ptr [rbp - 0x68]
    r9 = v8393;

    // 0x1422a4cb8: sub rcx, r10
    rcx = t259;

    // 0x1422a4cbb: sub rcx, r9
    rcx = v10127;

    // 0x1422a4cc8: add rax, rcx
    rax = t260;

    // 0x1422a4ccb: add r10, rdx
    r10 = t261;

    // 0x1422a4cce: sub rsi, r9
    rsi = v10113;

    // 0x1422a4cd1: add r10, r9
    r10 = v10153;

    // 0x1422a4cd8: sub rsi, rax
    rsi = v10161;

    // 0x1422a4cdb: add r10, rax
    r10 = v10169;

    // 0x1422a4ce2: add r10, rsi
    r10 = v10189;

    // 0x1422a4cec: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9564;

    // 0x1422a4cf0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9605;

    // 0x1422a4cf4: add rcx, rdx
    rcx = v10220;

    // 0x1422a4d01: sub rax, rcx
    rax = t262;

    // 0x1422a4d04: add rdi, qword ptr [rbp - 0x50]
    rdi = t263;

    // 0x1422a4d08: add rdi, rdx
    rdi = v10242;

    // 0x1422a4d15: add rcx, rdi
    rcx = t264;

    // 0x1422a4d18: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6624;

    // 0x1422a4d20: add rcx, rax
    rcx = v10260;

    // 0x1422a4d3b: add rax, qword ptr [rbp - 0x100]
    rax = t265;

    // 0x1422a4d58: sub rbx, r11
    rbx = v9675;

    // 0x1422a4d65: add rax, rbx
    rax = t266;

    // 0x1422a4d6c: sub rbx, rax
    rbx = v10328;

    // 0x1422a4d6f: mov rsi, rax
    rsi = v10346;

    // 0x1422a4d7c: add rax, rbx
    rax = t267;

    // 0x1422a4d83: sub rbx, rax
    rbx = v10350;

    // 0x1422a4d90: add rdx, rbx
    rdx = t268;

    // 0x1422a4d97: add rcx, qword ptr [rbp - 0xd0]
    rcx = v2963;

    // 0x1422a4d9e: add rcx, qword ptr [rbp - 0x48]
    rcx = t269;

    // 0x1422a4da2: add rcx, r13
    rcx = t270;

    // 0x1422a4da5: add rcx, r11
    rcx = v10412;

    // 0x1422a4da8: add rcx, rsi
    rcx = v10420;

    // 0x1422a4dab: add rcx, rax
    rcx = v10428;

    // 0x1422a4dae: add rcx, rdx
    rcx = v10436;

    // 0x1422a4dbb: add rax, rcx
    rax = t271;

    // 0x1422a4dbe: add rax, qword ptr [rbp - 0x60]
    rax = t272;

    // 0x1422a4dc2: mov r12, r8
    r12 = v9997;

    // 0x1422a4dcc: pop rbp
    rbp = v2057;

    // 0x14041a6d8: mov rsp, r12
    rsp = v10470;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9358;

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
    rsi = v8717;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9506;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9989;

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
    rdx = v10201;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v10554;

    // 0x140023598: mov rax, rcx
    rax = v10498;

    // 0x1400235a5: mov r10, rcx
    r10 = v10498;

    // 0x1400235a8: imul r10, rdx
    r10 = t273;

    // 0x1400235ac: mov rbx, r10
    rbx = v10640;

    // 0x1400235af: shr rbx, 0x20
    rbx = t274;

    // 0x1400235b3: mov rcx, r10
    rcx = v10640;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t275;

    // 0x1400235ba: shr rbx, cl
    rbx = t276;

    // 0x1400235c7: xor rbx, r10
    rbx = t277;

    // 0x1400235ca: imul rbx, rdx
    rbx = t278;

    // 0x1400235ce: xor rbx, rax
    rbx = t279;

    // 0x1400235d1: shl rsi, 0x24
    rsi = t280;

    // 0x1400235d5: or rsi, r9
    rsi = t281;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t282;

    // 0x1400235fc: xor rdi, rax
    rdi = t283;

    // 0x1400235ff: xor rdi, rdx
    rdi = t284;

    // 0x140023602: imul rbx, rcx
    rbx = t285;

    // 0x14002360d: sub rax, rbx
    rax = t286;

    // 0x140023610: mov rcx, rdi
    rcx = v10731;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x1404657c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401afe82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401afe93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422a36d6: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422a36e5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0x62;
    *(uint8_t*)0x7fff001fed85 = 0x30;
    *(uint8_t*)0x7fff001fed84 = 0x19;
    *(uint8_t*)0x7fff001fed83 = 0x5b;
    *(uint8_t*)0x7fff001fed82 = 0x74;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1422a36f1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1422a36fa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t378;
    *(uint8_t*)0x7fff001fedee = t379;
    *(uint8_t*)0x7fff001feded = t380;
    *(uint8_t*)0x7fff001fedec = t381;
    *(uint8_t*)0x7fff001fedeb = t382;
    *(uint8_t*)0x7fff001fedea = t383;
    *(uint8_t*)0x7fff001fede9 = t384;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x1422a3703: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t385;
    *(uint8_t*)0x7fff001fed9e = t386;
    *(uint8_t*)0x7fff001fed9d = t387;
    *(uint8_t*)0x7fff001fed9c = t388;
    *(uint8_t*)0x7fff001fed9b = t389;
    *(uint8_t*)0x7fff001fed9a = t390;
    *(uint8_t*)0x7fff001fed99 = t391;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1422a3712: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x1422a3721: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2857;

    // 0x1422a372d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x95;
    *(uint8_t*)0x7fff001fee06 = 0xab;
    *(uint8_t*)0x7fff001fee05 = 0x62;
    *(uint8_t*)0x7fff001fee04 = 0x90;
    *(uint8_t*)0x7fff001fee03 = 0xc3;
    *(uint8_t*)0x7fff001fee02 = 0x6c;
    *(uint8_t*)0x7fff001fee01 = 0x20;
    *(uint64_t*)0x7fff001fee00 = v2870;

    // 0x1422a373d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa634ac7173f6d48;

    // 0x1422a3746: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x1422a3754: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x1422a377d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2963;

    // 0x1422a3790: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t399;
    *(uint8_t*)0x7fff001fede6 = t400;
    *(uint8_t*)0x7fff001fede5 = t401;
    *(uint8_t*)0x7fff001fede4 = t402;
    *(uint8_t*)0x7fff001fede3 = t403;
    *(uint8_t*)0x7fff001fede2 = t404;
    *(uint8_t*)0x7fff001fede1 = t405;
    *(uint64_t*)0x7fff001fede0 = v2980;

    // 0x1422a379c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2993;

    // 0x1422a37a8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x1422a37b7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t413;
    *(uint8_t*)0x7fff001fed2e = t414;
    *(uint8_t*)0x7fff001fed2d = t415;
    *(uint8_t*)0x7fff001fed2c = t416;
    *(uint8_t*)0x7fff001fed2b = t417;
    *(uint8_t*)0x7fff001fed2a = t418;
    *(uint8_t*)0x7fff001fed29 = t419;
    *(uint64_t*)0x7fff001fed28 = v3019;

    // 0x1422a37da: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1422a37ff: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3831: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1422a3834: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1422a383e: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3848: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3890: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a389d: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a390f: cmp dword ptr [rbp - 0x20], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3938: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a393f: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3975: cmp dword ptr [rbp - 8], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3980: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a39b1: mov eax, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422a39b3: shl eax, 0x10
    *(bytes<0>*)<sym> = t421;

    // 0x1422a39b6: mov ebx, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422a39b8: shl ebx, 9
    *(bytes<0>*)<sym> = t422;

    // 0x1422a39bb: xor ebx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x1422a39c4: xor edx, edi
    *(bytes<0>*)<sym> = t424;

    // 0x1422a39c6: lea eax, [rdx*8]
    *(bytes<0>*)<sym> = t425;

    // 0x1422a39cd: xor ebx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1422a39cf: mov r15d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422a39d2: shr r15d, 0xc
    *(bytes<0>*)<sym> = t427;

    // 0x1422a39d6: mov r9d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422a39d9: shr r9d, 0x1d
    *(bytes<0>*)<sym> = t428;

    // 0x1422a39e0: xor r8d, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x1422a39e3: mov eax, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422a39e5: shr eax, 0x13
    *(bytes<0>*)<sym> = t430;

    // 0x1422a39e8: mov r14d, edi
    *(bytes<0>*)<sym> = t420;

    // 0x1422a39eb: shr r14d, 6
    *(bytes<0>*)<sym> = t431;

    // 0x1422a39f9: mov edi, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1422a39fe: xor eax, r14d
    *(bytes<0>*)<sym> = t433;

    // 0x1422a3a01: xor eax, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x1422a3a04: xor eax, esi
    *(bytes<0>*)<sym> = t435;

    // 0x1422a3a06: and eax, 7
    *(bytes<0>*)<sym> = t436;

    // 0x1422a3a09: mov r8d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a0f: movzx r8d, r8b
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x1422a3a13: and r8d, 6
    *(bytes<0>*)<sym> = t440;

    // 0x1422a3a17: xor eax, r8d
    *(bytes<0>*)<sym> = t441;

    // 0x1422a3a1a: or eax, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1422a3a1c: xor r14d, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x1422a3a1f: movzx edi, dil
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1422a3a23: xor r14d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x1422a3a26: xor r8d, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x1422a3a29: and r14d, 7
    *(bytes<0>*)<sym> = t448;

    // 0x1422a3a2d: xor r8d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x1422a3a30: mov edi, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a33: shr edi, 0x11
    *(bytes<0>*)<sym> = t450;

    // 0x1422a3a36: mov r9d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a39: shr r9d, 4
    *(bytes<0>*)<sym> = t451;

    // 0x1422a3a3d: xor r9d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x1422a3a40: mov edi, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a43: shl edi, 0xd
    *(bytes<0>*)<sym> = t453;

    // 0x1422a3a46: mov r14d, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a49: shl r14d, 6
    *(bytes<0>*)<sym> = t454;

    // 0x1422a3a4d: xor r9d, edx
    *(bytes<0>*)<sym> = t455;

    // 0x1422a3a52: xor ebx, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x1422a3a55: xor edi, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x1422a3a57: lea edx, [r8 + rdi*8]
    *(bytes<0>*)<sym> = t458;

    // 0x1422a3a66: mov edx, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a69: shr edx, 3
    *(bytes<0>*)<sym> = t459;

    // 0x1422a3a6c: xor edx, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1422a3a6e: mov esi, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a71: shr esi, 0x17
    *(bytes<0>*)<sym> = t461;

    // 0x1422a3a74: xor esi, edx
    *(bytes<0>*)<sym> = t462;

    // 0x1422a3a76: mov edx, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a79: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t463;
    *(uint8_t*)0x7fff001feda6 = t464;
    *(uint8_t*)0x7fff001feda5 = t465;
    *(uint8_t*)0x7fff001feda4 = t466;
    *(uint8_t*)0x7fff001feda3 = t467;
    *(uint8_t*)0x7fff001feda2 = t468;
    *(uint8_t*)0x7fff001feda1 = t469;
    *(uint64_t*)0x7fff001feda0 = v3834;

    // 0x1422a3a80: shr edx, 0xa
    *(bytes<0>*)<sym> = t470;

    // 0x1422a3a83: and edx, 0x1ff
    *(bytes<0>*)<sym> = t471;

    // 0x1422a3a89: xor edx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x1422a3a8b: add ebx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1422a3a8d: xor ebx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x1422a3a98: mov ecx, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3a9b: shr ecx, 0xb
    *(bytes<0>*)<sym> = t475;

    // 0x1422a3a9e: movzx edx, cl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x1422a3aa1: xor edx, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x1422a3aa4: xor edx, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x1422a3aa7: mov ecx, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1422a3aaa: shr ecx, 0x18
    *(bytes<0>*)<sym> = t480;

    // 0x1422a3aad: xor edx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1422a3ab6: and r8d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1422a3ab9: and eax, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1422a3ac3: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3aca: cmp r8d, esi
    *(bytes<0>*)<sym> = v4252;

    // 0x1422a3ad0: sub edx, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1422a3ad2: shl edx, 0x14
    *(bytes<0>*)<sym> = t484;

    // 0x1422a3ad5: or edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1422a3af9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4353;

    // 0x1422a3b3c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4424;

    // 0x1422a3bb2: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t486;
    *(uint8_t*)0x7fff001fee2e = t487;
    *(uint8_t*)0x7fff001fee2d = t488;
    *(uint8_t*)0x7fff001fee2c = t489;
    *(uint8_t*)0x7fff001fee2b = t490;
    *(uint8_t*)0x7fff001fee2a = t491;
    *(uint8_t*)0x7fff001fee29 = t492;
    *(uint64_t*)0x7fff001fee28 = v4503;

    // 0x1422a3c04: cmp r14, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x1422a3c0f: and ebx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1422a3c11: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t495;
    *(uint8_t*)0x7fff001fee16 = t496;
    *(uint8_t*)0x7fff001fee15 = t497;
    *(uint8_t*)0x7fff001fee14 = t498;
    *(uint8_t*)0x7fff001fee13 = t499;
    *(uint8_t*)0x7fff001fee12 = t500;
    *(uint8_t*)0x7fff001fee11 = t501;
    *(uint64_t*)0x7fff001fee10 = v4690;

    // 0x1422a3c28: cmp r11, rax
    *(bytes<0>*)<sym> = 0x91396b1f3016f43;

    // 0x1422a3c2e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4731;

    // 0x1422a3c3e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x91396b1f3016f44;

    // 0x1422a3c44: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4761;

    // 0x1422a3c4f: mov dword ptr [r10 + rax], edx
    *(uint8_t*)0x7fff001fed5b = t502;
    *(uint8_t*)0x7fff001fed5a = t503;
    *(uint8_t*)0x7fff001fed59 = t504;
    *(uint8_t*)0x7fff001fed58 = t505;
    *(uint32_t*)0x7fff001fed58 = v4328;

    // 0x1422a3d1d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4857;

    // 0x1422a3d46: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xe3;
    *(uint8_t*)0x7fff001fed4e = 0x3c;
    *(uint8_t*)0x7fff001fed4d = 0xcf;
    *(uint8_t*)0x7fff001fed4c = 0xd1;
    *(uint8_t*)0x7fff001fed4b = 0xcb;
    *(uint8_t*)0x7fff001fed4a = 0x15;
    *(uint8_t*)0x7fff001fed49 = 0x2f;
    *(uint64_t*)0x7fff001fed48 = v4970;

    // 0x1422a3da2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2cb5c7bad0d657c5;

    // 0x1422a3db7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5162;

    // 0x1422a3e6b: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t506;
    *(uint8_t*)0x7fff001fedae = t507;
    *(uint8_t*)0x7fff001fedad = t508;
    *(uint8_t*)0x7fff001fedac = t509;
    *(uint8_t*)0x7fff001fedab = t510;
    *(uint8_t*)0x7fff001fedaa = t511;
    *(uint8_t*)0x7fff001feda9 = t512;
    *(uint64_t*)0x7fff001feda8 = v5411;

    // 0x1422a3eea: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v5543;

    // 0x1422a3f97: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5579;

    // 0x1422a3fdd: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5824;

    // 0x1422a4033: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe0084b6b0eb0c867;

    // 0x1422a4074: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5989;

    // 0x1422a4083: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t513;
    *(uint8_t*)0x7fff001fed36 = t514;
    *(uint8_t*)0x7fff001fed35 = t515;
    *(uint8_t*)0x7fff001fed34 = t516;
    *(uint8_t*)0x7fff001fed33 = t517;
    *(uint8_t*)0x7fff001fed32 = t518;
    *(uint8_t*)0x7fff001fed31 = t519;
    *(uint64_t*)0x7fff001fed30 = v6018;

    // 0x1422a4168: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6280;

    // 0x1422a4183: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6118;

    // 0x1422a41b8: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd5654fede1f32e6f;

    // 0x1422a41ec: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6445;

    // 0x1422a41fd: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xd8;
    *(uint8_t*)0x7fff001fed46 = 0x5b;
    *(uint8_t*)0x7fff001fed45 = 0xec;
    *(uint8_t*)0x7fff001fed44 = 0xee;
    *(uint8_t*)0x7fff001fed43 = 0xf4;
    *(uint8_t*)0x7fff001fed42 = 0x3a;
    *(uint8_t*)0x7fff001fed41 = 0x5c;
    *(uint64_t*)0x7fff001fed40 = v6474;

    // 0x1422a4222: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t520;
    *(uint8_t*)0x7fff001fed56 = t521;
    *(uint8_t*)0x7fff001fed55 = t522;
    *(uint8_t*)0x7fff001fed54 = t523;
    *(uint8_t*)0x7fff001fed53 = t524;
    *(uint8_t*)0x7fff001fed52 = t525;
    *(uint8_t*)0x7fff001fed51 = t526;
    *(uint64_t*)0x7fff001fed50 = v6524;

    // 0x1422a427c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x1422a438e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6946;

    // 0x1422a43a7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6979;

    // 0x1422a4411: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t527;
    *(uint8_t*)0x7fff001fed9e = t528;
    *(uint8_t*)0x7fff001fed9d = t529;
    *(uint8_t*)0x7fff001fed9c = t530;
    *(uint8_t*)0x7fff001fed9b = t531;
    *(uint8_t*)0x7fff001fed9a = t532;
    *(uint8_t*)0x7fff001fed99 = t533;
    *(uint64_t*)0x7fff001fed98 = v7143;

    // 0x1422a4476: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a447f: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a44c6: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a44d4: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a44eb: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a450b: mov r8d, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x1422a450e: shl r8d, cl
    *(bytes<0>*)<sym> = t535;

    // 0x1422a4511: xor r8d, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x1422a4520: shr r9d, cl
    *(bytes<0>*)<sym> = t537;

    // 0x1422a4527: xor r9d, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x1422a4551: shl r10d, cl
    *(bytes<0>*)<sym> = t539;

    // 0x1422a4557: xor r10d, r9d
    *(bytes<0>*)<sym> = t540;

    // 0x1422a45e6: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t541;
    *(uint8_t*)0x7fff001feda6 = t542;
    *(uint8_t*)0x7fff001feda5 = t543;
    *(uint8_t*)0x7fff001feda4 = t544;
    *(uint8_t*)0x7fff001feda3 = t545;
    *(uint8_t*)0x7fff001feda2 = t546;
    *(uint8_t*)0x7fff001feda1 = t547;
    *(uint64_t*)0x7fff001feda0 = v7844;

    // 0x1422a4652: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v7958;

    // 0x1422a4699: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a46a1: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a46e5: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a46f5: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a4700: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a470d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a477b: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8393;

    // 0x1422a47ba: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8500;

    // 0x1422a488e: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v8744;

    // 0x1422a489f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t548;
    *(uint8_t*)0x7fff001fede6 = t549;
    *(uint8_t*)0x7fff001fede5 = t550;
    *(uint8_t*)0x7fff001fede4 = t551;
    *(uint8_t*)0x7fff001fede3 = t552;
    *(uint8_t*)0x7fff001fede2 = t553;
    *(uint8_t*)0x7fff001fede1 = t554;
    *(uint64_t*)0x7fff001fede0 = v8772;

    // 0x1422a48aa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8793;

    // 0x1422a48f1: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a48f9: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a4906: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1422a4942: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a494a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a495d: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1422a4969: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a4979: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a49d0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a49e1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a49eb: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a4a07: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t555;
    *(uint8_t*)0x7fff001fedd6 = t556;
    *(uint8_t*)0x7fff001fedd5 = t557;
    *(uint8_t*)0x7fff001fedd4 = t558;
    *(uint8_t*)0x7fff001fedd3 = t559;
    *(uint8_t*)0x7fff001fedd2 = t560;
    *(uint8_t*)0x7fff001fedd1 = t561;
    *(uint64_t*)0x7fff001fedd0 = v9319;

    // 0x1422a4a12: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t555;
    *(uint8_t*)0x7fff001fee46 = t556;
    *(uint8_t*)0x7fff001fee45 = t557;
    *(uint8_t*)0x7fff001fee44 = t558;
    *(uint8_t*)0x7fff001fee43 = t559;
    *(uint8_t*)0x7fff001fee42 = t560;
    *(uint8_t*)0x7fff001fee41 = t561;
    *(uint64_t*)0x7fff001fee40 = v9319;

    // 0x1422a4a1c: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t562;
    *(uint8_t*)0x7fff001fee4e = t563;
    *(uint8_t*)0x7fff001fee4d = t564;
    *(uint8_t*)0x7fff001fee4c = t565;
    *(uint8_t*)0x7fff001fee4b = t566;
    *(uint8_t*)0x7fff001fee4a = t567;
    *(uint8_t*)0x7fff001fee49 = t568;
    *(uint64_t*)0x7fff001fee48 = v9345;

    // 0x1422a4a24: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0xb0;
    *(uint8_t*)0x7fff001fee76 = 0xf;
    *(uint8_t*)0x7fff001fee75 = 0x82;
    *(uint8_t*)0x7fff001fee74 = 0xe5;
    *(uint8_t*)0x7fff001fee73 = 0xf1;
    *(uint8_t*)0x7fff001fee72 = 0x25;
    *(uint8_t*)0x7fff001fee71 = 0xd3;
    *(uint64_t*)0x7fff001fee70 = v9358;

    // 0x1422a4a28: mov qword ptr [rdx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t569;
    *(uint8_t*)0x7fff001feece = t570;
    *(uint8_t*)0x7fff001feecd = t571;
    *(uint8_t*)0x7fff001feecc = t572;
    *(uint8_t*)0x7fff001feecb = t573;
    *(uint8_t*)0x7fff001feeca = t574;
    *(uint8_t*)0x7fff001feec9 = t575;
    *(uint64_t*)0x7fff001feec8 = v8717;

    // 0x1422a4a41: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a4a7e: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0xf;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v9506;

    // 0x1422a4a93: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xfc;
    *(uint8_t*)0x7fff001fede6 = 0xa5;
    *(uint8_t*)0x7fff001fede5 = 0x92;
    *(uint8_t*)0x7fff001fede4 = 0x79;
    *(uint8_t*)0x7fff001fede3 = 0x38;
    *(uint8_t*)0x7fff001fede2 = 0x24;
    *(uint8_t*)0x7fff001fede1 = 0xb;
    *(uint64_t*)0x7fff001fede0 = v9529;

    // 0x1422a4aaf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v9564;

    // 0x1422a4ad5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9605;

    // 0x1422a4af9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t583;
    *(uint8_t*)0x7fff001fedee = t584;
    *(uint8_t*)0x7fff001feded = t585;
    *(uint8_t*)0x7fff001fedec = t586;
    *(uint8_t*)0x7fff001fedeb = t587;
    *(uint8_t*)0x7fff001fedea = t588;
    *(uint8_t*)0x7fff001fede9 = t589;
    *(uint64_t*)0x7fff001fede8 = v9636;

    // 0x1422a4c4a: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9989;

    // 0x1422a4ce5: mov qword ptr [r8 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint64_t*)0x7fff001fefb0 = v10201;

    // 0x1422a4d23: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v10274;

    // 0x1422a4d42: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t604;
    *(uint8_t*)0x7fff001fefe6 = t605;
    *(uint8_t*)0x7fff001fefe5 = t606;
    *(uint8_t*)0x7fff001fefe4 = t607;
    *(uint8_t*)0x7fff001fefe3 = t608;
    *(uint8_t*)0x7fff001fefe2 = t609;
    *(uint8_t*)0x7fff001fefe1 = t610;
    *(uint64_t*)0x7fff001fefe0 = v10303;

    // 0x14041a6db: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x14041a6e0;

    // 0x14041a6e8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x14041a6ec;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t611;
    *(uint8_t*)0x7fff001feff6 = t612;
    *(uint8_t*)0x7fff001feff5 = t613;
    *(uint8_t*)0x7fff001feff4 = t614;
    *(uint8_t*)0x7fff001feff3 = t615;
    *(uint8_t*)0x7fff001feff2 = t616;
    *(uint8_t*)0x7fff001feff1 = t617;
    *(uint64_t*)0x7fff001feff0 = v10510;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t618;
    *(uint8_t*)0x7fff001fefee = t619;
    *(uint8_t*)0x7fff001fefed = t620;
    *(uint8_t*)0x7fff001fefec = t621;
    *(uint8_t*)0x7fff001fefeb = t622;
    *(uint8_t*)0x7fff001fefea = t623;
    *(uint8_t*)0x7fff001fefe9 = t624;
    *(uint64_t*)0x7fff001fefe8 = v10518;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t625;
    *(uint8_t*)0x7fff001fefe6 = t626;
    *(uint8_t*)0x7fff001fefe5 = t627;
    *(uint8_t*)0x7fff001fefe4 = t628;
    *(uint8_t*)0x7fff001fefe3 = t629;
    *(uint8_t*)0x7fff001fefe2 = t630;
    *(uint8_t*)0x7fff001fefe1 = t631;
    *(uint64_t*)0x7fff001fefe0 = v10550;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t632;
    *(uint8_t*)0x7fff001fefde = t633;
    *(uint8_t*)0x7fff001fefdd = t634;
    *(uint8_t*)0x7fff001fefdc = t635;
    *(uint8_t*)0x7fff001fefdb = t636;
    *(uint8_t*)0x7fff001fefda = t637;
    *(uint8_t*)0x7fff001fefd9 = t638;
    *(uint64_t*)0x7fff001fefd8 = v10548;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = 0xb0;
    *(uint8_t*)0x7fff001ff0c6 = 0xf;
    *(uint8_t*)0x7fff001ff0c5 = 0x82;
    *(uint8_t*)0x7fff001ff0c4 = 0xe5;
    *(uint8_t*)0x7fff001ff0c3 = 0xf1;
    *(uint8_t*)0x7fff001ff0c2 = 0x25;
    *(uint8_t*)0x7fff001ff0c1 = 0xd3;
    *(uint64_t*)0x7fff001ff0c0 = v10504;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0xfe81fe9064f56402: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t639;
    *(uint8_t*)0xfe81fe9064f56402 = t639;

    // 0xfe81fe9064f56404: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t640;
    *(uint8_t*)0xfe81fe9064f56402 = t640;

    // 0xfe81fe9064f56406: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t641;
    *(uint8_t*)0xfe81fe9064f56402 = t641;

    // 0xfe81fe9064f56408: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t642;
    *(uint8_t*)0xfe81fe9064f56402 = t642;

    // 0xfe81fe9064f5640a: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t643;
    *(uint8_t*)0xfe81fe9064f56402 = t643;

    // 0xfe81fe9064f5640c: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t644;
    *(uint8_t*)0xfe81fe9064f56402 = t644;

    // 0xfe81fe9064f5640e: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t645;
    *(uint8_t*)0xfe81fe9064f56402 = t645;

    // 0xfe81fe9064f56410: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t646;
    *(uint8_t*)0xfe81fe9064f56402 = t646;

    // 0xfe81fe9064f56412: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t647;
    *(uint8_t*)0xfe81fe9064f56402 = t647;

    // 0xfe81fe9064f56414: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t648;
    *(uint8_t*)0xfe81fe9064f56402 = t648;

    // 0xfe81fe9064f56416: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t649;
    *(uint8_t*)0xfe81fe9064f56402 = t649;

    // 0xfe81fe9064f56418: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t650;
    *(uint8_t*)0xfe81fe9064f56402 = t650;

    // 0xfe81fe9064f5641a: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t651;
    *(uint8_t*)0xfe81fe9064f56402 = t651;

    // 0xfe81fe9064f5641c: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t652;
    *(uint8_t*)0xfe81fe9064f56402 = t652;

    // 0xfe81fe9064f5641e: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t653;
    *(uint8_t*)0xfe81fe9064f56402 = t653;

    // 0xfe81fe9064f56420: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t654;
    *(uint8_t*)0xfe81fe9064f56402 = t654;

    // 0xfe81fe9064f56422: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t655;
    *(uint8_t*)0xfe81fe9064f56402 = t655;

    // 0xfe81fe9064f56424: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t656;
    *(uint8_t*)0xfe81fe9064f56402 = t656;

    // 0xfe81fe9064f56426: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t657;
    *(uint8_t*)0xfe81fe9064f56402 = t657;

    // 0xfe81fe9064f56428: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t658;
    *(uint8_t*)0xfe81fe9064f56402 = t658;

    // 0xfe81fe9064f5642a: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t659;
    *(uint8_t*)0xfe81fe9064f56402 = t659;

    // 0xfe81fe9064f5642c: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t660;
    *(uint8_t*)0xfe81fe9064f56402 = t660;

    // 0xfe81fe9064f5642e: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t661;
    *(uint8_t*)0xfe81fe9064f56402 = t661;

    // 0xfe81fe9064f56430: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t662;
    *(uint8_t*)0xfe81fe9064f56402 = t662;

    // 0xfe81fe9064f56432: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t663;
    *(uint8_t*)0xfe81fe9064f56402 = t663;

    // 0xfe81fe9064f56434: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t664;
    *(uint8_t*)0xfe81fe9064f56402 = t664;

    // 0xfe81fe9064f56436: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t665;
    *(uint8_t*)0xfe81fe9064f56402 = t665;

    // 0xfe81fe9064f56438: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t666;
    *(uint8_t*)0xfe81fe9064f56402 = t666;

    // 0xfe81fe9064f5643a: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t667;
    *(uint8_t*)0xfe81fe9064f56402 = t667;

    // 0xfe81fe9064f5643c: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t668;
    *(uint8_t*)0xfe81fe9064f56402 = t668;

    // 0xfe81fe9064f5643e: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t669;
    *(uint8_t*)0xfe81fe9064f56402 = t669;

    // 0xfe81fe9064f56440: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t670;
    *(uint8_t*)0xfe81fe9064f56402 = t670;

    // 0xfe81fe9064f56442: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t671;
    *(uint8_t*)0xfe81fe9064f56402 = t671;

    // 0xfe81fe9064f56444: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t672;
    *(uint8_t*)0xfe81fe9064f56402 = t672;

    // 0xfe81fe9064f56446: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t673;
    *(uint8_t*)0xfe81fe9064f56402 = t673;

    // 0xfe81fe9064f56448: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t674;
    *(uint8_t*)0xfe81fe9064f56402 = t674;

    // 0xfe81fe9064f5644a: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t675;
    *(uint8_t*)0xfe81fe9064f56402 = t675;

    // 0xfe81fe9064f5644c: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t676;
    *(uint8_t*)0xfe81fe9064f56402 = t676;

    // 0xfe81fe9064f5644e: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t677;
    *(uint8_t*)0xfe81fe9064f56402 = t677;

    // 0xfe81fe9064f56450: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t678;
    *(uint8_t*)0xfe81fe9064f56402 = t678;

    // 0xfe81fe9064f56452: add byte ptr [rax], al
    *(uint8_t*)0xfe81fe9064f56402 = t679;
    *(uint8_t*)0xfe81fe9064f56402 = t679;
```
