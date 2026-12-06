# Devirtualized pseudocode — chain bdll_1804002a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804002a6` |
| seed | `0xb7f826e1393e4e5e` |
| insns_emulated | `4000` |
| expected_insns | `3429` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181227a67` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3494 |
| raw mem_writes | 3979 |
| stmts after lifting | 7473 |
| constant-only writes before fold | 5082 |
| constant-only writes after fold  | 5082 |
| byte-stores coalesced | 420 |
| stmts killed by DCE | 4009 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xe526d6cc759ab98f
   rcx = 0x5
   rdx = 0x59d10288191e6e08
   r12 = 0x7fff001fee40
   r13 = 0xad30a451349a5304
   rsp = 0x7fff001feca0
   rip = 0x181227a6a
```

## CSE common sub-expressions

```
    t1 = (v2833 * v2805)
    t2 = concat(extract<63:8>(v2054), 0x1)
    t3 = (v2952 * v2805)
    t4 = (v2954 + v2795)
    t5 = (v2966 + 0xfffffffffffffe98)
    t6 = (v2968 - v2958)
    t7 = (v2984 + v2976)
    t8 = zext<?>(v3169)
    t9 = concat(extract<63:8>(v3170), 0x1)
   t10 = (v3486 ^ v3484)
   t11 = (v3488 * v3484)
   t12 = (v3499 >> 0x3c)
   t13 = (v3508 >> 0x20)
   t14 = (v3510 >> (zext<64>(extract<7:0>(v3501)) & 0x3f))
   t15 = (v3517 ^ v3495)
   t16 = (v3524 * v3484)
   t17 = (v3537 ^ v3535)
   t18 = (v3539 * v3535)
   t19 = (v3550 >> 0x3c)
   t20 = (v3559 >> 0x20)
   t21 = (v3561 >> (zext<64>(extract<7:0>(v3552)) & 0x3f))
   t22 = (v3568 ^ v3546)
   t23 = (v3575 * v3535)
   t24 = (v3531 ^ v3582)
   t25 = (v3606 ^ v3593)
   t26 = (v3608 * v3593)
   t27 = (v3619 >> 0x3c)
   t28 = (v3628 >> 0x20)
   t29 = (v3630 >> (zext<64>(extract<7:0>(v3621)) & 0x3f))
   t30 = (v3644 ^ v3586)
   t31 = (v3637 ^ v3615)
   t32 = (v3653 * v3593)
   t33 = (v3660 ^ v3582)
   t34 = (v3684 ^ v3664)
   t35 = (v3686 | v3646)
   t36 = (v3702 ^ v3700)
   t37 = (v3704 * v3700)
   t38 = (v3715 >> 0x3c)
   t39 = (v3724 >> 0x20)
   t40 = (v3726 >> (zext<64>(extract<7:0>(v3717)) & 0x3f))
   t41 = (v3733 ^ v3711)
   t42 = (v3784 * v3700)
   t43 = (v3791 ^ v3671)
   t44 = (v3902 ^ v3857)
   t45 = concat(0x0, ((v3916 == 1) ? 0x1 : 0x0))
   t46 = (v4113 ^ v4111)
   t47 = (v4115 * v4111)
   t48 = (v4126 >> 0x3c)
   t49 = (v4135 >> 0x20)
   t50 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t51 = (v4153 ^ v4151)
   t52 = (v4155 * v4151)
   t53 = (v4166 >> 0x3c)
   t54 = (v4175 >> 0x20)
   t55 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t56 = (v4144 ^ v4122)
   t57 = (v4191 * v4111)
   t58 = (v4184 ^ v4162)
   t59 = (v4202 * v4151)
   t60 = (v4198 ^ v4209)
   t61 = (v4220 ^ v4213)
   t62 = (v4242 ^ v4229)
   t63 = (v4244 * v4229)
   t64 = (v4255 >> 0x3c)
   t65 = (v4264 >> 0x20)
   t66 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t67 = (v4273 ^ v4251)
   t68 = (v4280 * v4229)
   t69 = (v4287 ^ v4209)
   t70 = (v4309 ^ v4291)
   t71 = (v4311 | v4222)
   t72 = concat(0xeb5a55d6ba4652, ((v4336 == 1) ? 0x1 : 0x0))
   t73 = (v4109 ^ v4340)
   t74 = (v4342 * v4340)
   t75 = (v4353 >> 0x3c)
   t76 = (v4362 >> 0x20)
   t77 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t78 = (v4371 ^ v4349)
   t79 = (v4378 * v4340)
   t80 = (v4385 ^ v4209)
   t81 = concat(0x0, ((v4411 == 1) ? 0x1 : 0x0))
   t82 = (v4481 ^ v4468)
   t83 = concat(extract<63:8>(v4468), 0x1)
   t84 = (v3911 | v3693)
   t85 = concat(0x0, ((v4531 == 0) ? 0x1 : 0x0))
   t86 = concat(0x0, (((v4531 == 0) ? 0x1 : 0x0) | 0x1))
   t87 = zext<?>(v4545)
   t88 = zext<?>(v4548)
   t89 = (v4563 * v4556)
   t90 = (v4569 + v4565)
   t91 = (v4696 + v4698)
   t92 = concat(0x0, ((v4772 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4778)
   t94 = (v4799 ^ v4797)
   t95 = (v4801 * v4797)
   t96 = (v4812 >> 0x3c)
   t97 = (v4821 >> 0x20)
   t98 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t99 = (v4830 ^ v4808)
  t100 = (v4698 ^ v4844)
  t101 = (v4846 * v4844)
  t102 = (v4857 >> 0x3c)
  t103 = (v4866 >> 0x20)
  t104 = (v4868 >> (zext<64>(extract<7:0>(v4859)) & 0x3f))
  t105 = (v4837 * v4797)
  t106 = (v4875 ^ v4853)
  t107 = (v4886 * v4844)
  t108 = zext<?>(v4897)
  t109 = zext<?>(v4900)
  t110 = (v4893 ^ v4882)
  t111 = (v4915 ^ v4908)
  t112 = (v4924 + v4917)
  t113 = zext<?>(v4936)
  t114 = zext<?>(v4946)
  t115 = zext<?>(v4988)
  t116 = (v5031 * v4779)
  t117 = (v5041 - v5033)
  t118 = (v5033 + v4719)
  t119 = zext<?>(v5102)
  t120 = zext<?>(v5114)
  t121 = zext<?>(v5130)
  t122 = zext<?>(v5133)
  t123 = zext<?>(v5141)
  t124 = zext<?>(v5152)
  t125 = (v4926 >> 0x1a)
  t126 = zext<?>(v5237)
  t127 = zext<?>(v5267)
  t128 = zext<?>(v5275)
  t129 = zext<?>(v5299)
  t130 = zext<?>(v5391)
  t131 = concat(extract<63:16>(v5300), (extract<15:0>(v5299) + zext<?>(v5401)))
  t132 = zext<?>(v5415)
  t133 = zext<?>(v5418)
  t134 = zext<?>(v5430)
  t135 = concat(0x0, zext<?>(v5442))
  t136 = concat(extract<63:16>(v5300), ((extract<15:0>(v5299) + zext<?>(v5401)) + zext<?>(v5458)))
  t137 = zext<?>(v5472)
  t138 = zext<?>(v5481)
  t139 = zext<?>(v5490)
  t140 = zext<?>(v5498)
  t141 = (v5550 * v5558)
  t142 = (v5564 - v5560)
  t143 = (v5560 + v5530)
  t144 = concat(0x0, 0x0, 0x0, 0x0, v5511, v5512, v5513, v5514)
  t145 = (v5646 * v5558)
  t146 = (v5706 + v5714)
  t147 = (v5776 - v5778)
  t148 = (v6622 ^ v6620)
  t149 = (v6624 * v6620)
  t150 = (v6635 >> 0x3c)
  t151 = (v6644 >> 0x20)
  t152 = (v6646 >> (zext<64>(extract<7:0>(v6637)) & 0x3f))
  t153 = (v6653 ^ v6631)
  t154 = (v6660 * v6620)
  t155 = (v6667 ^ v3582)
  t156 = (v6671 - v6612)
  t157 = (v6721 + v6713)
  t158 = (v6908 ^ v6906)
  t159 = (v6910 * v6906)
  t160 = (v6921 >> 0x3c)
  t161 = (v6930 >> 0x20)
  t162 = (v6932 >> (zext<64>(extract<7:0>(v6923)) & 0x3f))
  t163 = (v6939 ^ v6917)
  t164 = (v6956 * v6906)
  t165 = (v6963 ^ v4209)
  t166 = (v6967 - v6612)
  t167 = (v7052 + v7044)
  t168 = (v7135 - v7117)
  t169 = (v7158 + v7137)
  t170 = (v7137 - v7168)
  t171 = (v7261 + v7242)
  t172 = (v7608 - v7581)
  t173 = (v7650 - v7633)
  t174 = (v7633 + v7581)
  t175 = (v7538 - v7681)
  t176 = (v7716 + v7708)
  t177 = (v7757 - v7755)
  t178 = (v7528 ^ v4468)
  t179 = (v7789 * v7782)
  t180 = (v7755 + v7778)
  t181 = (v7795 - v7797)
  t182 = (v7791 - v7797)
  t183 = (v8001 - v7997)
  t184 = (v8017 + v8009)
  t185 = (v7989 - v7997)
  t186 = (v8111 - v8103)
  t187 = (v8172 - v8180)
  t188 = (v8200 + v8192)
  t189 = (v8224 + v8232)
  t190 = (v8180 + v8170)
  t191 = (v8266 + v8258)
  t192 = (v8301 - v8299)
  t193 = (v8340 - v8299)
  t194 = (v8299 + v8336)
  t195 = (v8342 - v8336)
  t196 = (v8409 - v8401)
  t197 = (v9169 + v9743)
  t198 = (v16363 - v16365)
  t199 = (v16375 + v16367)
  t200 = (v16632 ^ v16659)
  t201 = (v16661 >> 0x30)
  t202 = (v16675 - v16668)
  t203 = (v16747 - v16668)
  t204 = (v16668 + v16743)
  t205 = (v16749 - v16743)
  t206 = (v16677 - v16743)
  t207 = (v16757 + v16783)
  t208 = (v16795 - v16783)
  t209 = (v16838 + v16787)
  t210 = zext<?>(v16899)
  t211 = (v16900 ^ v16891)
  t212 = (v16902 & v16872)
  t213 = (v16916 - v16909)
  t214 = -(v16909)
  t215 = (v16932 - v16926)
  t216 = (v16948 + v16926)
  t217 = (v16909 + v16954)
  t218 = (v16918 - v16954)
  t219 = (v17217 - v16995)
  t220 = (v17240 + v16995)
  t221 = (v17265 - v17295)
  t222 = (v17295 + v17313)
  t223 = (v17325 - v17317)
  t224 = (v17335 + v17327)
  t225 = (v17303 - v17313)
  t226 = zext<?>(v17376)
  t227 = zext<?>(v17384)
  t228 = zext<?>(v17393)
  t229 = zext<?>(v17400)
  t230 = (v17409 >> 0x18)
  t231 = zext<?>(v17429)
  t232 = (v17345 - v17437)
  t233 = zext<?>(v17475)
  t234 = zext<?>(v17483)
  t235 = (v17493 >> 0x19)
  t236 = zext<?>(v17522)
  t237 = concat(0x0, (((~(v17540) & ~(v17544)) == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, (((~(v17557) & ~(v17561)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v17565)
  t240 = zext<?>(v17576)
  t241 = zext<?>(v17584)
  t242 = zext<?>(v17593)
  t243 = zext<?>(v17602)
  t244 = (v17594 << 0x19)
  t245 = (v17484 | v17610)
  t246 = (v17495 >> 0x31)
  t247 = zext<?>(v17642)
  t248 = (v17650 >> 0x32)
  t249 = concat(0x0, (((~(v17675) & ~(v17679)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v17683)
  t251 = concat(0x0, ((v17704 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v17708)
  t253 = zext<?>(v17716)
  t254 = concat(0x0, (((~(v17733) & ~(v17737)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v17741)
  t256 = zext<?>(v17750)
  t257 = concat(0x0, ((v17771 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v17775)
  t259 = zext<?>(v17783)
  t260 = zext<?>(v17791)
  t261 = zext<?>(v17800)
  t262 = zext<?>(v17809)
  t263 = zext<?>(v17818)
  t264 = (v17617 & v17827)
  t265 = (v17437 + v17317)
  t266 = (v17829 - v17844)
  t267 = (v17852 + v17860)
  t268 = (v17819 << 0x32)
  t269 = (v17862 + v17870)
  t270 = (v17885 + v17844)
  t271 = (v17887 + v17897)
  t272 = (v17931 ^ v9063)
  t273 = (v17946 - v17939)
  t274 = (v17971 - v17939)
  t275 = (v17965 + v17939)
  t276 = (v17981 + v17939)
  t277 = (v21389 * v21387)
  t278 = (v21395 >> 0x20)
  t279 = (v21404 >> 0x3c)
  t280 = (v21397 >> (zext<64>(extract<7:0>(v21406)) & 0x3f))
  t281 = concat(extract<63:8>(v21454), 0x1)
  t282 = (v22326 ^ v22324)
  t283 = (v22330 * v22324)
  t284 = (v22341 >> 0x3c)
  t285 = (v22350 >> 0x20)
  t286 = (v22352 >> (zext<64>(extract<7:0>(v22343)) & 0x3f))
  t287 = (v22359 ^ v22337)
  t288 = (v22400 ^ v22398)
  t289 = (v22404 * v22398)
  t290 = (v22415 >> 0x3c)
  t291 = (v22424 >> 0x20)
  t292 = (v22426 >> (zext<64>(extract<7:0>(v22417)) & 0x3f))
  t293 = (v22391 * v22324)
  t294 = (v22435 ^ v22411)
  t295 = (v22455 * v22398)
  t296 = (v22451 ^ v22462)
  t297 = (v22473 ^ v22466)
  t298 = (v22484 ^ v22482)
  t299 = (v22497 * v22482)
  t300 = (v22508 >> 0x3c)
  t301 = (v22517 >> 0x20)
  t302 = (v22519 >> (zext<64>(extract<7:0>(v22510)) & 0x3f))
  t303 = (v22539 ^ v22504)
  t304 = (v22553 * v22482)
  t305 = (v22560 ^ v22462)
  t306 = (v22582 ^ v22564)
  t307 = (v22584 | v22475)
  t308 = (v22600 ^ v22598)
  t309 = (v22602 * v22598)
  t310 = (v22613 >> 0x3c)
  t311 = (v22622 >> 0x20)
  t312 = (v22624 >> (zext<64>(extract<7:0>(v22615)) & 0x3f))
  t313 = (v22631 ^ v22609)
  t314 = (v22638 * v22598)
  t315 = (v22658 ^ v22462)
  t316 = (v22669 ^ v22662)
  t317 = (v22671 | v22591)
  t318 = concat(0x0, ((v22683 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v23859)
  t320 = zext<?>(v23864)
  t321 = zext<?>(v23900)
  t322 = zext<?>(v23903)
  t323 = zext<?>(v23912)
  t324 = (v23920 >> 0x19)
  t325 = zext<?>(v23942)
  t326 = zext<?>(v23958)
  t327 = concat(0x0, (((~(v24022) & ~(v24026)) == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v24048)
  t329 = zext<?>(v24051)
  t330 = zext<?>(v24060)
  t331 = (v24061 << 0x19)
  t332 = (v23913 | v24065)
  t333 = zext<?>(v24087)
  t334 = (v24095 >> 0x32)
  t335 = concat(0x0, (((~(v24142) & ~(v24146)) == 1) ? 0x1 : 0x0))
  t336 = concat(0x0, ((v24162 == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v24166)
  t338 = zext<?>(v24174)
  t339 = zext<?>(v24229)
  t340 = zext<?>(v24232)
  t341 = zext<?>(v24241)
  t342 = (v24242 << 0x32)
  t343 = (v24072 & v24257)
  t344 = (v24259 | v24250)
  t345 = (v24275 ^ v24273)
  t346 = (v24277 * v24273)
  t347 = (v24288 >> 0x3c)
  t348 = (v24297 >> 0x20)
  t349 = (v24299 >> (zext<64>(extract<7:0>(v24290)) & 0x3f))
  t350 = (v24306 ^ v24284)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2050)
  t359 = extract<55:48>(v2050)
  t360 = extract<47:40>(v2050)
  t361 = extract<39:32>(v2050)
  t362 = extract<31:24>(v2050)
  t363 = extract<23:16>(v2050)
  t364 = extract<15:8>(v2050)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2247)
  t408 = extract<55:48>(v2247)
  t409 = extract<47:40>(v2247)
  t410 = extract<39:32>(v2247)
  t411 = extract<31:24>(v2247)
  t412 = extract<23:16>(v2247)
  t413 = extract<15:8>(v2247)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v2805)
  t436 = extract<55:48>(v2805)
  t437 = extract<47:40>(v2805)
  t438 = extract<39:32>(v2805)
  t439 = extract<31:24>(v2805)
  t440 = extract<23:16>(v2805)
  t441 = extract<15:8>(v2805)
  t442 = extract<31:0>(v2946)
  t443 = extract<63:56>(v3192)
  t444 = extract<55:48>(v3192)
  t445 = extract<47:40>(v3192)
  t446 = extract<39:32>(v3192)
  t447 = extract<31:24>(v3192)
  t448 = extract<23:16>(v3192)
  t449 = extract<15:8>(v3192)
  t450 = extract<63:56>(v2839)
  t451 = extract<55:48>(v2839)
  t452 = extract<47:40>(v2839)
  t453 = extract<39:32>(v2839)
  t454 = extract<31:24>(v2839)
  t455 = extract<23:16>(v2839)
  t456 = extract<15:8>(v2839)
  t457 = extract<63:56>(v3582)
  t458 = extract<55:48>(v3582)
  t459 = extract<47:40>(v3582)
  t460 = extract<39:32>(v3582)
  t461 = extract<31:24>(v3582)
  t462 = extract<23:16>(v3582)
  t463 = extract<15:8>(v3582)
  t464 = extract<63:56>(v4109)
  t465 = extract<55:48>(v4109)
  t466 = extract<47:40>(v4109)
  t467 = extract<39:32>(v4109)
  t468 = extract<31:24>(v4109)
  t469 = extract<23:16>(v4109)
  t470 = extract<15:8>(v4109)
  t471 = extract<63:56>(v4209)
  t472 = extract<55:48>(v4209)
  t473 = extract<47:40>(v4209)
  t474 = extract<39:32>(v4209)
  t475 = extract<31:24>(v4209)
  t476 = extract<23:16>(v4209)
  t477 = extract<15:8>(v4209)
  t478 = (v4396 - v4403)
  t479 = extract<63:56>(v4468)
  t480 = extract<55:48>(v4468)
  t481 = extract<47:40>(v4468)
  t482 = extract<39:32>(v4468)
  t483 = extract<31:24>(v4468)
  t484 = extract<23:16>(v4468)
  t485 = extract<15:8>(v4468)
  t486 = extract<63:56>(v4483)
  t487 = extract<55:48>(v4483)
  t488 = extract<47:40>(v4483)
  t489 = extract<39:32>(v4483)
  t490 = extract<31:24>(v4483)
  t491 = extract<23:16>(v4483)
  t492 = extract<15:8>(v4483)
  t493 = (((v4531 == 0) ? 0x1 : 0x0) | 0x1)
  t494 = zext<?>(v4544)
  t495 = (v4545 & 0x1)
  t496 = extract<63:56>(v4618)
  t497 = extract<55:48>(v4618)
  t498 = extract<47:40>(v4618)
  t499 = extract<39:32>(v4618)
  t500 = extract<31:24>(v4618)
  t501 = extract<23:16>(v4618)
  t502 = extract<15:8>(v4618)
  t503 = extract<63:56>(v4644)
  t504 = extract<55:48>(v4644)
  t505 = extract<47:40>(v4644)
  t506 = extract<39:32>(v4644)
  t507 = extract<31:24>(v4644)
  t508 = extract<23:16>(v4644)
  t509 = extract<15:8>(v4644)
  t510 = extract<63:56>(v4657)
  t511 = extract<55:48>(v4657)
  t512 = extract<47:40>(v4657)
  t513 = extract<39:32>(v4657)
  t514 = extract<31:24>(v4657)
  t515 = extract<23:16>(v4657)
  t516 = extract<15:8>(v4657)
  t517 = extract<63:56>(v4670)
  t518 = extract<55:48>(v4670)
  t519 = extract<47:40>(v4670)
  t520 = extract<39:32>(v4670)
  t521 = extract<31:24>(v4670)
  t522 = extract<23:16>(v4670)
  t523 = extract<15:8>(v4670)
  t524 = (extract<31:0>(v4776) & extract<31:0>(v4774))
  t525 = extract<63:56>(v4779)
  t526 = extract<55:48>(v4779)
  t527 = extract<47:40>(v4779)
  t528 = extract<39:32>(v4779)
  t529 = extract<31:24>(v4778)
  t530 = extract<23:16>(v4778)
  t531 = extract<15:8>(v4778)
  t532 = extract<31:0>(v4893)
  t533 = (v4897 ^ extract<31:0>(v4882))
  t534 = (0x3ffe000 & extract<31:0>(v4926))
  t535 = (0x1fff & extract<31:0>(v4926))
  t536 = (v4936 >> 0xd)
  t537 = extract<63:56>(v5068)
  t538 = extract<55:48>(v5068)
  t539 = extract<47:40>(v5068)
  t540 = extract<39:32>(v5068)
  t541 = extract<31:24>(v5068)
  t542 = extract<23:16>(v5068)
  t543 = extract<15:8>(v5068)
  t544 = extract<63:56>(v5087)
  t545 = extract<55:48>(v5087)
  t546 = extract<47:40>(v5087)
  t547 = extract<39:32>(v5087)
  t548 = extract<31:24>(v5087)
  t549 = extract<23:16>(v5087)
  t550 = extract<15:8>(v5087)
  t551 = (v4900 ^ 0x5ccac98f)
  t552 = (v5102 + 0x4a950753)
  t553 = extract<31:24>(v5114)
  t554 = extract<23:16>(v5114)
  t555 = extract<15:8>(v5114)
  t556 = extract<31:0>((v5115 + v5110))
  t557 = (v5114 & 0x92)
  t558 = (v5133 + v5133)
  t559 = (v5130 - v5141)
  t560 = extract<31:0>((0x4a950753 + v5103))
  t561 = (v5114 & 0x3ffff)
  t562 = (v5130 & 0x3ffff)
  t563 = extract<31:24>(v5275)
  t564 = extract<23:16>(v5275)
  t565 = extract<15:8>(v5275)
  t566 = (v5237 >> 0x12)
  t567 = (v5267 >> 0x11)
  t568 = extract<31:0>(v5407)
  t569 = extract<31:0>((v5392 + (v5416 * 0x2)))
  t570 = (v5152 & 0x3ffff)
  t571 = (v5275 - v5430)
  t572 = (v5275 - 0x92)
  t573 = extract<31:0>(v5464)
  t574 = (v5472 - extract<31:0>(v5448))
  t575 = (v5481 << 0x12)
  t576 = (v5490 | v5430)
  t577 = extract<31:24>(v5498)
  t578 = extract<23:16>(v5498)
  t579 = extract<15:8>(v5498)
  t580 = extract<63:56>(v5792)
  t581 = extract<55:48>(v5792)
  t582 = extract<47:40>(v5792)
  t583 = extract<39:32>(v5792)
  t584 = extract<31:24>(v5792)
  t585 = extract<23:16>(v5792)
  t586 = extract<15:8>(v5792)
  t587 = extract<63:56>(v7168)
  t588 = extract<55:48>(v7168)
  t589 = extract<47:40>(v7168)
  t590 = extract<39:32>(v7168)
  t591 = extract<31:24>(v7168)
  t592 = extract<23:16>(v7168)
  t593 = extract<15:8>(v7168)
  t594 = extract<63:56>(v7242)
  t595 = extract<55:48>(v7242)
  t596 = extract<47:40>(v7242)
  t597 = extract<39:32>(v7242)
  t598 = extract<31:24>(v7242)
  t599 = extract<23:16>(v7242)
  t600 = extract<15:8>(v7242)
  t601 = extract<63:56>(v7610)
  t602 = extract<55:48>(v7610)
  t603 = extract<47:40>(v7610)
  t604 = extract<39:32>(v7610)
  t605 = extract<31:24>(v7610)
  t606 = extract<23:16>(v7610)
  t607 = extract<15:8>(v7610)
  t608 = extract<63:56>(v7633)
  t609 = extract<55:48>(v7633)
  t610 = extract<47:40>(v7633)
  t611 = extract<39:32>(v7633)
  t612 = extract<31:24>(v7633)
  t613 = extract<23:16>(v7633)
  t614 = extract<15:8>(v7633)
  t615 = extract<63:56>(v7681)
  t616 = extract<55:48>(v7681)
  t617 = extract<47:40>(v7681)
  t618 = extract<39:32>(v7681)
  t619 = extract<31:24>(v7681)
  t620 = extract<23:16>(v7681)
  t621 = extract<15:8>(v7681)
  t622 = extract<63:56>(v7718)
  t623 = extract<55:48>(v7718)
  t624 = extract<47:40>(v7718)
  t625 = extract<39:32>(v7718)
  t626 = extract<31:24>(v7718)
  t627 = extract<23:16>(v7718)
  t628 = extract<15:8>(v7718)
  t629 = extract<63:56>(v7759)
  t630 = extract<55:48>(v7759)
  t631 = extract<47:40>(v7759)
  t632 = extract<39:32>(v7759)
  t633 = extract<31:24>(v7759)
  t634 = extract<23:16>(v7759)
  t635 = extract<15:8>(v7759)
  t636 = extract<63:56>(v8069)
  t637 = extract<55:48>(v8069)
  t638 = extract<47:40>(v8069)
  t639 = extract<39:32>(v8069)
  t640 = extract<31:24>(v8069)
  t641 = extract<23:16>(v8069)
  t642 = extract<15:8>(v8069)
  t643 = extract<63:56>(v8151)
  t644 = extract<55:48>(v8151)
  t645 = extract<47:40>(v8151)
  t646 = extract<39:32>(v8151)
  t647 = extract<31:24>(v8151)
  t648 = extract<23:16>(v8151)
  t649 = extract<15:8>(v8151)
  t650 = extract<63:56>(v8280)
  t651 = extract<55:48>(v8280)
  t652 = extract<47:40>(v8280)
  t653 = extract<39:32>(v8280)
  t654 = extract<31:24>(v8280)
  t655 = extract<23:16>(v8280)
  t656 = extract<15:8>(v8280)
  t657 = extract<63:56>(v8370)
  t658 = extract<55:48>(v8370)
  t659 = extract<47:40>(v8370)
  t660 = extract<39:32>(v8370)
  t661 = extract<31:24>(v8370)
  t662 = extract<23:16>(v8370)
  t663 = extract<15:8>(v8370)
  t664 = extract<63:56>(v8441)
  t665 = extract<55:48>(v8441)
  t666 = extract<47:40>(v8441)
  t667 = extract<39:32>(v8441)
  t668 = extract<31:24>(v8441)
  t669 = extract<23:16>(v8441)
  t670 = extract<15:8>(v8441)
  t671 = extract<63:56>(v8845)
  t672 = extract<55:48>(v8845)
  t673 = extract<47:40>(v8845)
  t674 = extract<39:32>(v8845)
  t675 = extract<31:24>(v8845)
  t676 = extract<23:16>(v8845)
  t677 = extract<15:8>(v8845)
  t678 = extract<63:56>(v8885)
  t679 = extract<55:48>(v8885)
  t680 = extract<47:40>(v8885)
  t681 = extract<39:32>(v8885)
  t682 = extract<31:24>(v8885)
  t683 = extract<23:16>(v8885)
  t684 = extract<15:8>(v8885)
  t685 = extract<63:56>(v8898)
  t686 = extract<55:48>(v8898)
  t687 = extract<47:40>(v8898)
  t688 = extract<39:32>(v8898)
  t689 = extract<31:24>(v8898)
  t690 = extract<23:16>(v8898)
  t691 = extract<15:8>(v8898)
  t692 = extract<63:56>(v9038)
  t693 = extract<55:48>(v9038)
  t694 = extract<47:40>(v9038)
  t695 = extract<39:32>(v9038)
  t696 = extract<31:24>(v9038)
  t697 = extract<23:16>(v9038)
  t698 = extract<15:8>(v9038)
  t699 = extract<63:56>(v9063)
  t700 = extract<55:48>(v9063)
  t701 = extract<47:40>(v9063)
  t702 = extract<39:32>(v9063)
  t703 = extract<31:24>(v9063)
  t704 = extract<23:16>(v9063)
  t705 = extract<15:8>(v9063)
  t706 = extract<63:56>(v9076)
  t707 = extract<55:48>(v9076)
  t708 = extract<47:40>(v9076)
  t709 = extract<39:32>(v9076)
  t710 = extract<31:24>(v9076)
  t711 = extract<23:16>(v9076)
  t712 = extract<15:8>(v9076)
  t713 = extract<63:56>(v9091)
  t714 = extract<55:48>(v9091)
  t715 = extract<47:40>(v9091)
  t716 = extract<39:32>(v9091)
  t717 = extract<31:24>(v9091)
  t718 = extract<23:16>(v9091)
  t719 = extract<15:8>(v9091)
  t720 = extract<63:56>(v9745)
  t721 = extract<55:48>(v9745)
  t722 = extract<47:40>(v9745)
  t723 = extract<39:32>(v9745)
  t724 = extract<31:24>(v9745)
  t725 = extract<23:16>(v9745)
  t726 = extract<15:8>(v9745)
  t727 = extract<63:56>(v16842)
  t728 = extract<55:48>(v16842)
  t729 = extract<47:40>(v16842)
  t730 = extract<39:32>(v16842)
  t731 = extract<31:24>(v16842)
  t732 = extract<23:16>(v16842)
  t733 = extract<15:8>(v16842)
  t734 = extract<31:0>(v16659)
  t735 = extract<63:56>(v17244)
  t736 = extract<55:48>(v17244)
  t737 = extract<47:40>(v17244)
  t738 = extract<39:32>(v17244)
  t739 = extract<31:24>(v17244)
  t740 = extract<23:16>(v17244)
  t741 = extract<15:8>(v17244)
  t742 = (0x7498c514 & extract<31:0>(v17374))
  t743 = (v17376 + v17376)
  t744 = extract<31:0>((v17364 + v17374))
  t745 = (v17393 - v17384)
  t746 = (extract<31:0>(v17413) & 0x27b7d074)
  t747 = (v17393 & 0x1ffffff)
  t748 = (v17400 & 0x1ffffff)
  t749 = (0x93dbe83a + extract<31:0>(v17497))
  t750 = (0x98c514 - v17475)
  t751 = (v17483 - v17475)
  t752 = (v17522 + extract<31:0>(v17546))
  t753 = (v17565 & 0x1ffffff)
  t754 = (v17565 - v17429)
  t755 = (v17584 - extract<31:0>(v17563))
  t756 = (0x1ffffff & v17593)
  t757 = (extract<31:0>(v17626) & 0x2793)
  t758 = (0x1dbe83a - v17576)
  t759 = (extract<31:0>(v17497) + extract<31:0>(v17546))
  t760 = (v17683 & 0x1ffffff)
  t761 = (extract<31:0>(v17706) & extract<31:0>(v17546))
  t762 = (v17708 | extract<31:0>(v17681))
  t763 = (v17602 - v17576)
  t764 = (v17429 + extract<31:0>(v17563))
  t765 = -(v17741)
  t766 = (v17750 & 0x1ffffff)
  t767 = (extract<31:0>(v17773) & extract<31:0>(v17563))
  t768 = (v17775 | extract<31:0>(v17739))
  t769 = (v17783 + v17642)
  t770 = (0x13c9 + extract<31:0>(v17652))
  t771 = (v17800 + v17716)
  t772 = (v17809 - v17791)
  t773 = extract<63:56>(v17901)
  t774 = extract<55:48>(v17901)
  t775 = extract<47:40>(v17901)
  t776 = extract<39:32>(v17901)
  t777 = extract<31:24>(v17901)
  t778 = extract<23:16>(v17901)
  t779 = extract<15:8>(v17901)
  t780 = extract<63:56>(v17985)
  t781 = extract<55:48>(v17985)
  t782 = extract<47:40>(v17985)
  t783 = extract<39:32>(v17985)
  t784 = extract<31:24>(v17985)
  t785 = extract<23:16>(v17985)
  t786 = extract<15:8>(v17985)
  t787 = extract<63:56>(v18004)
  t788 = extract<55:48>(v18004)
  t789 = extract<47:40>(v18004)
  t790 = extract<39:32>(v18004)
  t791 = extract<31:24>(v18004)
  t792 = extract<23:16>(v18004)
  t793 = extract<15:8>(v18004)
  t794 = extract<63:56>(v20202)
  t795 = extract<55:48>(v20202)
  t796 = extract<47:40>(v20202)
  t797 = extract<39:32>(v20202)
  t798 = extract<31:24>(v20202)
  t799 = extract<23:16>(v20202)
  t800 = extract<15:8>(v20202)
  t801 = extract<63:56>(v20597)
  t802 = extract<55:48>(v20597)
  t803 = extract<47:40>(v20597)
  t804 = extract<39:32>(v20597)
  t805 = extract<31:24>(v20597)
  t806 = extract<23:16>(v20597)
  t807 = extract<15:8>(v20597)
  t808 = extract<63:56>(v20610)
  t809 = extract<55:48>(v20610)
  t810 = extract<47:40>(v20610)
  t811 = extract<39:32>(v20610)
  t812 = extract<31:24>(v20610)
  t813 = extract<23:16>(v20610)
  t814 = extract<15:8>(v20610)
  t815 = extract<63:56>(v20623)
  t816 = extract<55:48>(v20623)
  t817 = extract<47:40>(v20623)
  t818 = extract<39:32>(v20623)
  t819 = extract<31:24>(v20623)
  t820 = extract<23:16>(v20623)
  t821 = extract<15:8>(v20623)
  t822 = extract<63:56>(v20636)
  t823 = extract<55:48>(v20636)
  t824 = extract<47:40>(v20636)
  t825 = extract<39:32>(v20636)
  t826 = extract<31:24>(v20636)
  t827 = extract<23:16>(v20636)
  t828 = extract<15:8>(v20636)
  t829 = extract<63:56>(v20649)
  t830 = extract<55:48>(v20649)
  t831 = extract<47:40>(v20649)
  t832 = extract<39:32>(v20649)
  t833 = extract<31:24>(v20649)
  t834 = extract<23:16>(v20649)
  t835 = extract<15:8>(v20649)
  t836 = extract<63:56>(v21235)
  t837 = extract<55:48>(v21235)
  t838 = extract<47:40>(v21235)
  t839 = extract<39:32>(v21235)
  t840 = extract<31:24>(v21235)
  t841 = extract<23:16>(v21235)
  t842 = extract<15:8>(v21235)
  t843 = extract<63:56>(v21239)
  t844 = extract<55:48>(v21239)
  t845 = extract<47:40>(v21239)
  t846 = extract<39:32>(v21239)
  t847 = extract<31:24>(v21239)
  t848 = extract<23:16>(v21239)
  t849 = extract<15:8>(v21239)
  t850 = extract<63:56>(v21259)
  t851 = extract<55:48>(v21259)
  t852 = extract<47:40>(v21259)
  t853 = extract<39:32>(v21259)
  t854 = extract<31:24>(v21259)
  t855 = extract<23:16>(v21259)
  t856 = extract<15:8>(v21259)
  t857 = extract<63:56>(v21255)
  t858 = extract<55:48>(v21255)
  t859 = extract<47:40>(v21255)
  t860 = extract<39:32>(v21255)
  t861 = extract<31:24>(v21255)
  t862 = extract<23:16>(v21255)
  t863 = extract<15:8>(v21255)
  t864 = extract<63:56>(v21247)
  t865 = extract<55:48>(v21247)
  t866 = extract<47:40>(v21247)
  t867 = extract<39:32>(v21247)
  t868 = extract<31:24>(v21247)
  t869 = extract<23:16>(v21247)
  t870 = extract<15:8>(v21247)
  t871 = extract<63:56>(v21219)
  t872 = extract<55:48>(v21219)
  t873 = extract<47:40>(v21219)
  t874 = extract<39:32>(v21219)
  t875 = extract<31:24>(v21219)
  t876 = extract<23:16>(v21219)
  t877 = extract<15:8>(v21219)
  t878 = extract<63:56>(v21439)
  t879 = extract<55:48>(v21439)
  t880 = extract<47:40>(v21439)
  t881 = extract<39:32>(v21439)
  t882 = extract<31:24>(v21439)
  t883 = extract<23:16>(v21439)
  t884 = extract<15:8>(v21439)
  t885 = extract<63:56>(v21406)
  t886 = extract<55:48>(v21406)
  t887 = extract<47:40>(v21406)
  t888 = extract<39:32>(v21406)
  t889 = extract<31:24>(v21406)
  t890 = extract<23:16>(v21406)
  t891 = extract<15:8>(v21406)
  t892 = extract<63:56>(v21413)
  t893 = extract<55:48>(v21413)
  t894 = extract<47:40>(v21413)
  t895 = extract<39:32>(v21413)
  t896 = extract<31:24>(v21413)
  t897 = extract<23:16>(v21413)
  t898 = extract<15:8>(v21413)
  t899 = extract<63:56>(v21457)
  t900 = extract<55:48>(v21457)
  t901 = extract<47:40>(v21457)
  t902 = extract<39:32>(v21457)
  t903 = extract<31:24>(v21457)
  t904 = extract<23:16>(v21457)
  t905 = extract<15:8>(v21457)
  t906 = extract<63:56>(v21454)
  t907 = extract<55:48>(v21454)
  t908 = extract<47:40>(v21454)
  t909 = extract<39:32>(v21454)
  t910 = extract<31:24>(v21454)
  t911 = extract<23:16>(v21454)
  t912 = extract<15:8>(v21454)
  t913 = extract<63:56>(v21241)
  t914 = extract<55:48>(v21241)
  t915 = extract<47:40>(v21241)
  t916 = extract<39:32>(v21241)
  t917 = extract<31:24>(v21241)
  t918 = extract<23:16>(v21241)
  t919 = extract<15:8>(v21241)
  t920 = extract<63:56>(v21649)
  t921 = extract<55:48>(v21649)
  t922 = extract<47:40>(v21649)
  t923 = extract<39:32>(v21649)
  t924 = extract<31:24>(v21649)
  t925 = extract<23:16>(v21649)
  t926 = extract<15:8>(v21649)
  t927 = extract<63:56>(v21445)
  t928 = extract<55:48>(v21445)
  t929 = extract<47:40>(v21445)
  t930 = extract<39:32>(v21445)
  t931 = extract<31:24>(v21445)
  t932 = extract<23:16>(v21445)
  t933 = extract<15:8>(v21445)
  t934 = extract<63:56>(v21451)
  t935 = extract<55:48>(v21451)
  t936 = extract<47:40>(v21451)
  t937 = extract<39:32>(v21451)
  t938 = extract<31:24>(v21451)
  t939 = extract<23:16>(v21451)
  t940 = extract<15:8>(v21451)
  t941 = extract<63:56>(v21269)
  t942 = extract<55:48>(v21269)
  t943 = extract<47:40>(v21269)
  t944 = extract<39:32>(v21269)
  t945 = extract<31:24>(v21269)
  t946 = extract<23:16>(v21269)
  t947 = extract<15:8>(v21269)
  t948 = extract<63:56>(v22402)
  t949 = extract<55:48>(v22402)
  t950 = extract<47:40>(v22402)
  t951 = extract<39:32>(v22402)
  t952 = extract<31:24>(v22402)
  t953 = extract<23:16>(v22402)
  t954 = extract<15:8>(v22402)
  t955 = extract<63:56>(v22462)
  t956 = extract<55:48>(v22462)
  t957 = extract<47:40>(v22462)
  t958 = extract<39:32>(v22462)
  t959 = extract<31:24>(v22462)
  t960 = extract<23:16>(v22462)
  t961 = extract<15:8>(v22462)
  t962 = extract<63:56>(v22840)
  t963 = extract<55:48>(v22840)
  t964 = extract<47:40>(v22840)
  t965 = extract<39:32>(v22840)
  t966 = extract<31:24>(v22840)
  t967 = extract<23:16>(v22840)
  t968 = extract<15:8>(v22840)
  t969 = extract<63:56>(v22866)
  t970 = extract<55:48>(v22866)
  t971 = extract<47:40>(v22866)
  t972 = extract<39:32>(v22866)
  t973 = extract<31:24>(v22866)
  t974 = extract<23:16>(v22866)
  t975 = extract<15:8>(v22866)
  t976 = extract<63:56>(v22879)
  t977 = extract<55:48>(v22879)
  t978 = extract<47:40>(v22879)
  t979 = extract<39:32>(v22879)
  t980 = extract<31:24>(v22879)
  t981 = extract<23:16>(v22879)
  t982 = extract<15:8>(v22879)
  t983 = extract<63:56>(v22892)
  t984 = extract<55:48>(v22892)
  t985 = extract<47:40>(v22892)
  t986 = extract<39:32>(v22892)
  t987 = extract<31:24>(v22892)
  t988 = extract<23:16>(v22892)
  t989 = extract<15:8>(v22892)
  t990 = extract<63:56>(v22905)
  t991 = extract<55:48>(v22905)
  t992 = extract<47:40>(v22905)
  t993 = extract<39:32>(v22905)
  t994 = extract<31:24>(v22905)
  t995 = extract<23:16>(v22905)
  t996 = extract<15:8>(v22905)
  t997 = extract<63:56>(v22918)
  t998 = extract<55:48>(v22918)
  t999 = extract<47:40>(v22918)
  t1000 = extract<39:32>(v22918)
  t1001 = extract<31:24>(v22918)
  t1002 = extract<23:16>(v22918)
  t1003 = extract<15:8>(v22918)
  t1004 = extract<63:56>(v22931)
  t1005 = extract<55:48>(v22931)
  t1006 = extract<47:40>(v22931)
  t1007 = extract<39:32>(v22931)
  t1008 = extract<31:24>(v22931)
  t1009 = extract<23:16>(v22931)
  t1010 = extract<15:8>(v22931)
  t1011 = extract<31:0>(v23820)
  t1012 = (v23859 & 0x1ffffff)
  t1013 = (v23900 - 0x77941455)
  t1014 = (v23903 & 0x1ffffff)
  t1015 = extract<63:56>(v23820)
  t1016 = extract<55:48>(v23820)
  t1017 = extract<47:40>(v23820)
  t1018 = extract<39:32>(v23820)
  t1019 = extract<31:24>(v23820)
  t1020 = extract<23:16>(v23820)
  t1021 = extract<15:8>(v23820)
  t1022 = extract<31:0>(v23935)
  t1023 = extract<63:56>(v23935)
  t1024 = extract<55:48>(v23935)
  t1025 = extract<47:40>(v23935)
  t1026 = extract<39:32>(v23935)
  t1027 = extract<31:24>(v23935)
  t1028 = extract<23:16>(v23935)
  t1029 = extract<15:8>(v23935)
  t1030 = (v23942 & 0x1ffffff)
  t1031 = (v23864 - v23912)
  t1032 = extract<31:0>(v24028)
  t1033 = (v24048 - 0x8de2b63c)
  t1034 = extract<31:0>((v24052 + v23945))
  t1035 = (v24060 & 0x1ffffff)
  t1036 = extract<63:56>(v24097)
  t1037 = extract<55:48>(v24097)
  t1038 = extract<47:40>(v24097)
  t1039 = extract<39:32>(v24097)
  t1040 = extract<31:24>(v24097)
  t1041 = extract<23:16>(v24097)
  t1042 = extract<15:8>(v24097)
  t1043 = (v23958 - v24087)
  t1044 = (v24051 & 0x1ffffff)
  t1045 = (extract<31:0>(v24164) & extract<31:0>(v24028))
  t1046 = (v24166 | extract<31:0>(v24148))
  t1047 = extract<31:0>(v24097)
  t1048 = (v24229 - 0x35c7)
  t1049 = (v24232 + v24174)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181472a2a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809e11dc: mov rbp, rsp
    rbp = v2783;

    // 0x1809e11e6: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1809e11ee: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1809e11fa: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x1809e1210: imul rcx, rdi
    rcx = t1;

    // 0x1809e1214: mov r11, rcx
    r11 = v2835;

    // 0x1809e123f: mov r15, r8
    r15 = v2878;

    // 0x1809e1246: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1809e127a: setb r14b
    r14 = t2;

    // 0x1809e128c: imul rax, rdi
    rax = t3;

    // 0x1809e1293: lea rdx, [rax + rbp]
    rdx = t4;

    // 0x1809e1297: add rdx, -0x168
    rdx = t5;

    // 0x1809e129e: sub rdx, rcx
    rdx = t6;

    // 0x1809e12ab: add rax, rdx
    rax = t7;

    // 0x1809e12ae: mov r10, rax
    r10 = v2986;

    // 0x1809e132b: mov edx, r14d
    rdx = t8;

    // 0x1809e132e: or dl, r15b
    rdx = t9;

    // 0x1809e1338: imul r10, rax
    r10 = v2994;

    // 0x1809e13ea: mov rdi, r11
    rdi = v2839;

    // 0x1809e13ed: xor rdi, rsi
    rdi = t10;

    // 0x1809e13f0: imul rdi, rsi
    rdi = t11;

    // 0x1809e13f4: mov rcx, rdi
    rcx = v3495;

    // 0x1809e13f7: shr rcx, 0x3c
    rcx = t12;

    // 0x1809e13fb: mov rdx, rdi
    rdx = v3495;

    // 0x1809e13fe: shr rdx, 0x20
    rdx = t13;

    // 0x1809e1402: shr rdx, cl
    rdx = t14;

    // 0x1809e1405: xor rdx, rdi
    rdx = t15;

    // 0x1809e1408: imul rdx, rsi
    rdx = t16;

    // 0x1809e1416: mov rdi, r11
    rdi = v2839;

    // 0x1809e1419: xor rdi, rsi
    rdi = t17;

    // 0x1809e141c: imul rdi, rsi
    rdi = t18;

    // 0x1809e1420: mov rcx, rdi
    rcx = v3546;

    // 0x1809e1423: shr rcx, 0x3c
    rcx = t19;

    // 0x1809e1427: mov rax, rdi
    rax = v3546;

    // 0x1809e142a: shr rax, 0x20
    rax = t20;

    // 0x1809e142e: shr rax, cl
    rax = t21;

    // 0x1809e1431: xor rax, rdi
    rax = t22;

    // 0x1809e1434: imul rax, rsi
    rax = t23;

    // 0x1809e1438: xor rdx, rax
    rdx = t24;

    // 0x1809e1449: mov rdi, r11
    rdi = v2839;

    // 0x1809e144c: xor rdi, rsi
    rdi = t25;

    // 0x1809e144f: imul rdi, rsi
    rdi = t26;

    // 0x1809e1453: mov rcx, rdi
    rcx = v3615;

    // 0x1809e1456: shr rcx, 0x3c
    rcx = t27;

    // 0x1809e145a: mov r8, rdi
    r8 = v3615;

    // 0x1809e145d: shr r8, 0x20
    r8 = t28;

    // 0x1809e1461: shr r8, cl
    r8 = t29;

    // 0x1809e146e: xor rcx, rdx
    rcx = t30;

    // 0x1809e1471: xor r8, rdi
    r8 = t31;

    // 0x1809e1474: imul r8, rsi
    r8 = t32;

    // 0x1809e1478: xor r8, rax
    r8 = t33;

    // 0x1809e147b: mov rdx, rax
    rdx = v3582;

    // 0x1809e148f: xor r15, r8
    r15 = t34;

    // 0x1809e1492: or r15, rcx
    r15 = t35;

    // 0x1809e149f: mov r8, r11
    r8 = v2839;

    // 0x1809e14a2: xor r8, rsi
    r8 = t36;

    // 0x1809e14a5: imul r8, rsi
    r8 = t37;

    // 0x1809e14a9: mov rcx, r8
    rcx = v3711;

    // 0x1809e14ac: shr rcx, 0x3c
    rcx = t38;

    // 0x1809e14b0: mov rdi, r8
    rdi = v3711;

    // 0x1809e14b3: shr rdi, 0x20
    rdi = t39;

    // 0x1809e14b7: shr rdi, cl
    rdi = t40;

    // 0x1809e14cc: mov r11, rcx
    r11 = v3740;

    // 0x1809e14cf: mov rbx, rcx
    rbx = v3740;

    // 0x1809e14d9: mov rcx, r11
    rcx = v3755;

    // 0x1809e14e0: mov rax, r11
    rax = v3755;

    // 0x1809e14ea: xor rdi, r8
    rdi = t41;

    // 0x1809e14ed: imul rdi, rsi
    rdi = t42;

    // 0x1809e1502: mov r8, rbx
    r8 = v3746;

    // 0x1809e150c: mov rcx, r8
    rcx = v3817;

    // 0x1809e1513: mov r10, r8
    r10 = v3817;

    // 0x1809e1524: xor rdi, rdx
    rdi = t43;

    // 0x1809e1543: mov r13, r12
    r13 = v2673;

    // 0x1809e1552: xor r12, rdi
    r12 = t44;

    // 0x1809e1555: sete cl
    rcx = t45;

    // 0x1809e1566: mov r10, rbx
    r10 = v3746;

    // 0x1809e1574: mov rcx, r10
    rcx = v3953;

    // 0x1809e157b: mov rdi, r10
    rdi = v3953;

    // 0x1809e15a0: mov r10, rbx
    r10 = v3746;

    // 0x1809e15aa: mov rcx, r10
    rcx = v4022;

    // 0x1809e15b1: mov r11, r10
    r11 = v4022;

    // 0x1809e15e7: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2247;

    // 0x1809e15f8: mov r10, rdx
    r10 = v4109;

    // 0x1809e15fb: xor r10, r8
    r10 = t46;

    // 0x1809e15fe: imul r10, r8
    r10 = t47;

    // 0x1809e1602: mov rcx, r10
    rcx = v4122;

    // 0x1809e1605: shr rcx, 0x3c
    rcx = t48;

    // 0x1809e1609: mov rdi, r10
    rdi = v4122;

    // 0x1809e160c: shr rdi, 0x20
    rdi = t49;

    // 0x1809e1610: shr rdi, cl
    rdi = t50;

    // 0x1809e161d: mov rbx, rdx
    rbx = v4109;

    // 0x1809e1620: xor rbx, r11
    rbx = t51;

    // 0x1809e1623: imul rbx, r11
    rbx = t52;

    // 0x1809e1627: mov rcx, rbx
    rcx = v4162;

    // 0x1809e162a: shr rcx, 0x3c
    rcx = t53;

    // 0x1809e162e: mov rsi, rbx
    rsi = v4162;

    // 0x1809e1631: shr rsi, 0x20
    rsi = t54;

    // 0x1809e1635: shr rsi, cl
    rsi = t55;

    // 0x1809e1638: xor rdi, r10
    rdi = t56;

    // 0x1809e163b: imul rdi, r8
    rdi = t57;

    // 0x1809e163f: xor rsi, rbx
    rsi = t58;

    // 0x1809e1642: imul rsi, r11
    rsi = t59;

    // 0x1809e1646: xor rdi, rsi
    rdi = t60;

    // 0x1809e1653: xor r8, rdi
    r8 = t61;

    // 0x1809e1667: mov r10, rdx
    r10 = v4109;

    // 0x1809e166a: xor r10, rdi
    r10 = t62;

    // 0x1809e166d: imul r10, rdi
    r10 = t63;

    // 0x1809e1671: mov rcx, r10
    rcx = v4251;

    // 0x1809e1674: shr rcx, 0x3c
    rcx = t64;

    // 0x1809e1678: mov r11, r10
    r11 = v4251;

    // 0x1809e167b: shr r11, 0x20
    r11 = t65;

    // 0x1809e167f: shr r11, cl
    r11 = t66;

    // 0x1809e1682: xor r11, r10
    r11 = t67;

    // 0x1809e1685: imul r11, rdi
    r11 = t68;

    // 0x1809e1689: xor r11, rsi
    r11 = t69;

    // 0x1809e169d: xor rcx, r11
    rcx = t70;

    // 0x1809e16a0: mov rax, qword ptr [rbp - 0x20]
    rax = v2878;

    // 0x1809e16a6: mov r9, qword ptr [rbp - 0x10]
    r9 = v2820;

    // 0x1809e16ad: or rcx, r8
    rcx = t71;

    // 0x1809e16b0: sete dil
    rdi = t72;

    // 0x1809e16be: xor rdx, r8
    rdx = t73;

    // 0x1809e16c1: imul rdx, r8
    rdx = t74;

    // 0x1809e16c5: mov rcx, rdx
    rcx = v4349;

    // 0x1809e16c8: shr rcx, 0x3c
    rcx = t75;

    // 0x1809e16cc: mov r11, rdx
    r11 = v4349;

    // 0x1809e16cf: shr r11, 0x20
    r11 = t76;

    // 0x1809e16d3: shr r11, cl
    r11 = t77;

    // 0x1809e16d6: xor r11, rdx
    r11 = t78;

    // 0x1809e16d9: imul r11, r8
    r11 = t79;

    // 0x1809e16e0: xor r11, rsi
    r11 = t80;

    // 0x1809e16f6: sete r8b
    r8 = t81;

    // 0x1809e1712: or r8, rax
    r8 = v4437;

    // 0x1809e171c: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x1809e172a: mov rdi, qword ptr [r13 + 0xb8]
    rdi = v2054;

    // 0x1809e1731: xor rdi, rcx
    rdi = t82;

    // 0x1809e1743: setne cl
    rcx = t83;

    // 0x1809e1749: or cl, al
    rcx = t83;

    // 0x1809e174b: or r12, r15
    r12 = t84;

    // 0x1809e174e: setne bl
    rbx = t85;

    // 0x1809e1751: or bl, al
    rbx = t86;

    // 0x1809e1756: movzx esi, bl
    rsi = t87;

    // 0x1809e1759: and esi, ecx
    rsi = t88;

    // 0x1809e175b: or rsi, r8
    rsi = v4549;

    // 0x1809e1768: imul rcx, rsi
    rcx = t89;

    // 0x1809e1776: add rsi, rcx
    rsi = t90;

    // 0x1809e178f: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1809e179a: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1809e17a5: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1809e17b0: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x1809e17b8: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x1809e17c6: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x1809e17d4: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x1809e17e2: mov rax, qword ptr [rbp - 0x80]
    rax = v2998;

    // 0x1809e17e6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2839;

    // 0x1809e17ea: lea rcx, [rax + rdi]
    rcx = t91;

    // 0x1809e17ee: mov rax, qword ptr [rbp - 0x30]
    rax = v3192;

    // 0x1809e180c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2807;

    // 0x1809e182c: sete al
    rax = t92;

    // 0x1809e182f: mov r11, qword ptr [rbp - 0x18]
    r11 = v3918;

    // 0x1809e1833: and r11d, eax
    r11 = t93;

    // 0x1809e1844: mov rsi, rdi
    rsi = v4698;

    // 0x1809e1847: xor rsi, rdx
    rsi = t94;

    // 0x1809e184a: imul rsi, rdx
    rsi = t95;

    // 0x1809e184e: mov rcx, rsi
    rcx = v4808;

    // 0x1809e1851: shr rcx, 0x3c
    rcx = t96;

    // 0x1809e1855: mov rax, rsi
    rax = v4808;

    // 0x1809e1858: shr rax, 0x20
    rax = t97;

    // 0x1809e185c: shr rax, cl
    rax = t98;

    // 0x1809e185f: xor rax, rsi
    rax = t99;

    // 0x1809e186c: xor rdi, rsi
    rdi = t100;

    // 0x1809e186f: imul rdi, rsi
    rdi = t101;

    // 0x1809e1873: mov rcx, rdi
    rcx = v4853;

    // 0x1809e1876: shr rcx, 0x3c
    rcx = t102;

    // 0x1809e187a: mov r10, rdi
    r10 = v4853;

    // 0x1809e187d: shr r10, 0x20
    r10 = t103;

    // 0x1809e1881: shr r10, cl
    r10 = t104;

    // 0x1809e1884: imul rax, rdx
    rax = t105;

    // 0x1809e1888: xor r10, rdi
    r10 = t106;

    // 0x1809e188b: imul r10, rsi
    r10 = t107;

    // 0x1809e188f: mov r9d, r10d
    r9 = t108;

    // 0x1809e1892: xor r9d, eax
    r9 = t109;

    // 0x1809e1895: xor r10, rax
    r10 = t110;

    // 0x1809e18a2: xor rcx, r10
    rcx = t111;

    // 0x1809e18af: add rdx, rcx
    rdx = t112;

    // 0x1809e18b7: and eax, edx
    rax = t113;

    // 0x1809e18bf: and r14d, edx
    r14 = t114;

    // 0x1809e18c2: mov ecx, r14d
    rcx = t114;

    // 0x1809e18d6: mov ebx, r14d
    rbx = t114;

    // 0x1809e18d9: mov r15d, r14d
    r15 = t114;

    // 0x1809e18e5: shr eax, 0xd
    rax = t115;

    // 0x1809e18e8: mov esi, eax
    rsi = t115;

    // 0x1809e18ea: mov ecx, eax
    rcx = t115;

    // 0x1809e1900: mov rax, r12
    rax = v4752;

    // 0x1809e1903: imul rax, r11
    rax = t116;

    // 0x1809e190e: mov rdi, r12
    rdi = v5037;

    // 0x1809e191b: sub rdi, rax
    rdi = t117;

    // 0x1809e191e: add rax, r13
    rax = t118;

    // 0x1809e1928: imul rdi, qword ptr [rbp - 0x38]
    rdi = v5060;

    // 0x1809e1931: xor r9d, 0x5ccac98f
    r9 = t119;

    // 0x1809e193c: lea eax, [r9 + r8]
    rax = t119;

    // 0x1809e1940: add eax, 0x4a950753
    rax = t120;

    // 0x1809e194b: lea r11d, [rax + r10]
    r11 = t121;

    // 0x1809e194f: and eax, r10d
    rax = t122;

    // 0x1809e1952: add eax, eax
    rax = t123;

    // 0x1809e1954: mov r13d, r11d
    r13 = t121;

    // 0x1809e1957: sub r11d, eax
    r11 = t124;

    // 0x1809e1966: shr rdx, 0x1a
    rdx = t125;

    // 0x1809e1988: lea eax, [r9 + 0x4a950753]
    rax = t126;

    // 0x1809e19a1: mov edi, dword ptr [rbp - 0x88]
    rdi = t120;

    // 0x1809e19a7: and edi, ecx
    rdi = t127;

    // 0x1809e19a9: and r13d, ecx
    r13 = t128;

    // 0x1809e19b7: shr eax, 0x12
    rax = t129;

    // 0x1809e19e4: mov ecx, edi
    rcx = t127;

    // 0x1809e19e6: shr ecx, 0x11
    rcx = t130;

    // 0x1809e19ec: adc ax, 0
    rax = t131;

    // 0x1809e19f0: lea edx, [rax + rsi]
    rdx = t132;

    // 0x1809e19f3: lea ecx, [rcx + rdx*2]
    rcx = t133;

    // 0x1809e19fe: and r11d, edx
    r11 = t134;

    // 0x1809e1a01: mov edx, dword ptr [rbp - 8]
    rdx = t128;

    // 0x1809e1a07: adc cx, 0
    rcx = t135;

    // 0x1809e1a0e: adc ax, r14w
    rax = t136;

    // 0x1809e1a12: add eax, esi
    rax = t137;

    // 0x1809e1a14: sub eax, ecx
    rax = t138;

    // 0x1809e1a16: shl eax, 0x12
    rax = t139;

    // 0x1809e1a19: or eax, r11d
    rax = t140;

    // 0x1809e1a1c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5087;

    // 0x1809e1a20: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5068;

    // 0x1809e1a34: mov r13, qword ptr [rbp - 0x10]
    r13 = v2820;

    // 0x1809e1a3b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4631;

    // 0x1809e1a5c: mov r9, qword ptr [rbp - 0x18]
    r9 = v4779;

    // 0x1809e1a60: imul rax, r9
    rax = t141;

    // 0x1809e1a64: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5041;

    // 0x1809e1a6b: sub rcx, rax
    rcx = t142;

    // 0x1809e1a6e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5566;

    // 0x1809e1a73: add rax, rbx
    rax = t143;

    // 0x1809e1a76: mov r8, qword ptr [rcx + rax]
    r8 = t144;

    // 0x1809e1abd: mov r15, qword ptr [rbp - 0x78]
    r15 = v3746;

    // 0x1809e1ad4: mov rdx, r11
    rdx = v5625;

    // 0x1809e1ad7: imul rdx, r12
    rdx = v5674;

    // 0x1809e1adb: mov rax, rbx
    rax = v5530;

    // 0x1809e1ae7: imul rsi, r9
    rsi = t145;

    // 0x1809e1aeb: add rax, rsi
    rax = t146;

    // 0x1809e1aee: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2923;

    // 0x1809e1af9: sub r12, rax
    r12 = v5732;

    // 0x1809e1b04: add rdx, rax
    rdx = v5752;

    // 0x1809e1b07: add rdx, r12
    rdx = v5760;

    // 0x1809e1b0a: mov rcx, r8
    rcx = v5586;

    // 0x1809e1b0d: mov rax, qword ptr [rbp - 0xa8]
    rax = v4670;

    // 0x1809e1b14: sub rcx, rax
    rcx = t147;

    // 0x1809e1b1b: add rcx, rax
    rcx = v5778;

    // 0x1809e1b36: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2893;

    // 0x1809e1b3d: mov rsi, r9
    rsi = v5815;

    // 0x1809e1b40: xor rsi, rdx
    rsi = v5813;

    // 0x1809e1b47: mov rcx, rsi
    rcx = v5826;

    // 0x1809e1b4e: mov rdi, rsi
    rdi = v5826;

    // 0x1809e1b5b: mov rax, rdi
    rax = v5855;

    // 0x1809e1b68: mov r8, r9
    r8 = v5815;

    // 0x1809e1b6b: xor r8, rdi
    r8 = v5864;

    // 0x1809e1b72: mov rcx, r8
    rcx = v5875;

    // 0x1809e1b79: mov rsi, r8
    rsi = v5875;

    // 0x1809e1b98: mov rdi, r9
    rdi = v5815;

    // 0x1809e1b9b: mov r10, r9
    r10 = v5815;

    // 0x1809e1b9e: xor rdi, rdx
    rdi = v5919;

    // 0x1809e1ba5: mov rcx, rdi
    rcx = v5932;

    // 0x1809e1bac: mov r9, rdi
    r9 = v5932;

    // 0x1809e1bd7: mov rdi, r10
    rdi = v5923;

    // 0x1809e1bda: xor rdi, rdx
    rdi = v5988;

    // 0x1809e1be1: mov rcx, rdi
    rcx = v5999;

    // 0x1809e1be8: mov r9, rdi
    r9 = v5999;

    // 0x1809e1c30: mov r9, r10
    r9 = v5923;

    // 0x1809e1c33: mov rax, r10
    rax = v5923;

    // 0x1809e1c36: xor r9, r8
    r9 = v6099;

    // 0x1809e1c3d: mov rcx, r9
    rcx = v6112;

    // 0x1809e1c44: mov r10, r9
    r10 = v6112;

    // 0x1809e1c6f: mov r14, rcx
    r14 = v6173;

    // 0x1809e1c80: mov r8, rax
    r8 = v6103;

    // 0x1809e1c83: xor r8, rdi
    r8 = v6193;

    // 0x1809e1c8a: mov rcx, r8
    rcx = v6204;

    // 0x1809e1c91: mov rsi, r8
    rsi = v6204;

    // 0x1809e1ca8: mov r10, rax
    r10 = v6103;

    // 0x1809e1cab: xor r10, r9
    r10 = v6240;

    // 0x1809e1cb2: mov rcx, r10
    rcx = v6251;

    // 0x1809e1cb9: mov r8, r10
    r8 = v6251;

    // 0x1809e1cdb: mov r9, rax
    r9 = v6103;

    // 0x1809e1cde: xor r9, rdi
    r9 = v6302;

    // 0x1809e1ce5: mov rcx, r9
    rcx = v6313;

    // 0x1809e1cec: mov r10, r9
    r10 = v6313;

    // 0x1809e1d2e: sub rdi, rdx
    rdi = v6391;

    // 0x1809e1d39: imul rdi, r9
    rdi = v6393;

    // 0x1809e1d4d: mov r9, rax
    r9 = v6103;

    // 0x1809e1d50: mov r14, rax
    r14 = v6103;

    // 0x1809e1d53: xor r9, r8
    r9 = v6427;

    // 0x1809e1d5a: mov rcx, r9
    rcx = v6440;

    // 0x1809e1d61: mov r10, r9
    r10 = v6440;

    // 0x1809e1d68: shr r10, cl
    r10 = v6455;

    // 0x1809e1d96: mov r8, r14
    r8 = v6431;

    // 0x1809e1d99: xor r8, rax
    r8 = v6513;

    // 0x1809e1da0: mov rcx, r8
    rcx = v6524;

    // 0x1809e1da7: mov r14, r8
    r14 = v6524;

    // 0x1809e1dc1: add rdi, rdx
    rdi = v6414;

    // 0x1809e1dc4: mov rax, r14
    rax = v6573;

    // 0x1809e1ddb: add rdx, rdi
    rdx = v6580;

    // 0x1809e1de8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2839;

    // 0x1809e1dec: xor rsi, rax
    rsi = t148;

    // 0x1809e1def: imul rsi, rax
    rsi = t149;

    // 0x1809e1df3: mov rcx, rsi
    rcx = v6631;

    // 0x1809e1df6: shr rcx, 0x3c
    rcx = t150;

    // 0x1809e1dfa: mov r8, rsi
    r8 = v6631;

    // 0x1809e1dfd: shr r8, 0x20
    r8 = t151;

    // 0x1809e1e01: shr r8, cl
    r8 = t152;

    // 0x1809e1e04: xor r8, rsi
    r8 = t153;

    // 0x1809e1e07: imul r8, rax
    r8 = t154;

    // 0x1809e1e0b: xor r8, qword ptr [rbp - 0xc0]
    r8 = t155;

    // 0x1809e1e12: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2923;

    // 0x1809e1e30: sub r8, rdx
    r8 = t156;

    // 0x1809e1e33: sub r8, rdi
    r8 = v6705;

    // 0x1809e1e40: add rsi, r8
    rsi = t157;

    // 0x1809e1e43: mov rax, qword ptr [rbp - 0x18]
    rax = v4779;

    // 0x1809e1e51: mov rax, qword ptr [rbp - 0x68]
    rax = v4091;

    // 0x1809e1e61: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3887;

    // 0x1809e1e83: mov rcx, r15
    rcx = v6804;

    // 0x1809e1e8a: mov rax, r15
    rax = v6804;

    // 0x1809e1eac: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4605;

    // 0x1809e1ec0: sub rax, rdi
    rax = v6882;

    // 0x1809e1ec3: sub rax, rsi
    rax = v6890;

    // 0x1809e1ed0: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4109;

    // 0x1809e1ed7: xor r11, r8
    r11 = t158;

    // 0x1809e1eda: imul r11, r8
    r11 = t159;

    // 0x1809e1ede: mov rcx, r11
    rcx = v6917;

    // 0x1809e1ee1: shr rcx, 0x3c
    rcx = t160;

    // 0x1809e1ee5: mov r9, r11
    r9 = v6917;

    // 0x1809e1ee8: shr r9, 0x20
    r9 = t161;

    // 0x1809e1eec: shr r9, cl
    r9 = t162;

    // 0x1809e1efc: xor r9, r11
    r9 = t163;

    // 0x1809e1eff: imul r9, r8
    r9 = t164;

    // 0x1809e1f03: xor r9, qword ptr [rbp - 0xc8]
    r9 = t165;

    // 0x1809e1f0e: add r8, rdx
    r8 = v6612;

    // 0x1809e1f11: sub r9, rdx
    r9 = t166;

    // 0x1809e1f14: sub r9, rdi
    r9 = v6984;

    // 0x1809e1f17: sub r9, rsi
    r9 = v6992;

    // 0x1809e1f1e: add r8, rcx
    r8 = v6976;

    // 0x1809e1f21: sub r9, rcx
    r9 = v7000;

    // 0x1809e1f31: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4437;

    // 0x1809e1f3c: sub r9, rax
    r9 = v7020;

    // 0x1809e1f49: add rcx, r9
    rcx = t167;

    // 0x1809e1f4c: mov rsi, rbx
    rsi = v6853;

    // 0x1809e1f52: add r8, rax
    r8 = v7064;

    // 0x1809e1f6a: add r8, rcx
    r8 = v7086;

    // 0x1809e1f7b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2820;

    // 0x1809e1f89: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2805;

    // 0x1809e1f90: sub rdx, rcx
    rdx = t168;

    // 0x1809e1f93: mov r8, r12
    r8 = v6555;

    // 0x1809e1f96: mov rax, r12
    rax = v6555;

    // 0x1809e1f99: mov r11, qword ptr [rbp - 0x20]
    r11 = v6401;

    // 0x1809e1f9d: or rax, r11
    rax = v7149;

    // 0x1809e1faa: add rcx, rdx
    rcx = t169;

    // 0x1809e1fad: imul rax, rcx
    rax = v7160;

    // 0x1809e1fd4: mov r10, qword ptr [rbp - 8]
    r10 = v6055;

    // 0x1809e1fdb: imul rcx, r11
    rcx = v7193;

    // 0x1809e1ff6: sub rdx, rax
    rdx = t170;

    // 0x1809e200a: add rax, rdx
    rax = t171;

    // 0x1809e2015: mov rcx, rdi
    rcx = v7038;

    // 0x1809e2018: or rcx, r11
    rcx = v7149;

    // 0x1809e201b: mov rdx, r11
    rdx = v7149;

    // 0x1809e201e: or rcx, r13
    rcx = v7288;

    // 0x1809e2028: sub r12, qword ptr [rbp - 0xe0]
    r12 = v7185;

    // 0x1809e2048: add r10, rbx
    r10 = v7353;

    // 0x1809e205c: mov rdi, rcx
    rdi = v7379;

    // 0x1809e207c: add rcx, r14
    rcx = v7402;

    // 0x1809e207f: imul rcx, r11
    rcx = v7404;

    // 0x1809e209e: mov r12, r8
    r12 = v7145;

    // 0x1809e20af: sub r14, rcx
    r14 = v7427;

    // 0x1809e20c4: mov r11, r13
    r11 = v6699;

    // 0x1809e20c7: or r11, rdx
    r11 = v7295;

    // 0x1809e20d4: mov rdx, r9
    rdx = v7115;

    // 0x1809e2100: mov rcx, rdx
    rcx = v7517;

    // 0x1809e211b: mov r8, qword ptr [rbp - 0x78]
    r8 = v3746;

    // 0x1809e2129: mov rdx, r12
    rdx = v7449;

    // 0x1809e212c: or rdx, r11
    rdx = v7508;

    // 0x1809e212f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4657;

    // 0x1809e2136: sub rcx, r8
    rcx = t172;

    // 0x1809e2140: mov r12, rdx
    r12 = v7601;

    // 0x1809e2143: mov r13, rdx
    r13 = v7601;

    // 0x1809e2146: imul rdx, rcx
    rdx = v7610;

    // 0x1809e2151: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2998;

    // 0x1809e2158: sub rcx, rdx
    rcx = t173;

    // 0x1809e2164: add rdx, r8
    rdx = t174;

    // 0x1809e216e: sub r9, rdx
    r9 = t175;

    // 0x1809e2171: sub r9, rcx
    r9 = v7700;

    // 0x1809e217e: add rcx, r9
    rcx = t176;

    // 0x1809e2185: add r10, rdi
    r10 = v7361;

    // 0x1809e2195: mov r9, qword ptr [rbp - 0x110]
    r9 = v4483;

    // 0x1809e219c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4644;

    // 0x1809e21a0: sub rcx, r9
    rcx = t177;

    // 0x1809e21a7: imul r13, rcx
    r13 = v7759;

    // 0x1809e21ab: xor rax, qword ptr [rbp - 0x118]
    rax = t178;

    // 0x1809e21bc: imul rdi, rax
    rdi = t179;

    // 0x1809e21c0: mov rdx, rax
    rdx = v7782;

    // 0x1809e21c3: lea r10, [r9 + r13]
    r10 = t180;

    // 0x1809e21c7: sub rdx, r10
    rdx = t181;

    // 0x1809e21ca: mov rax, qword ptr [rbp - 0x18]
    rax = v6733;

    // 0x1809e21d2: sub rdi, r10
    rdi = t182;

    // 0x1809e21d5: sub rdi, rdx
    rdi = v7813;

    // 0x1809e21d8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6777;

    // 0x1809e21e3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7718;

    // 0x1809e2213: sub r14, qword ptr [rbp - 0x48]
    r14 = v7473;

    // 0x1809e222c: sub r14, rcx
    r14 = v7892;

    // 0x1809e2247: or r9, rax
    r9 = v7807;

    // 0x1809e2259: mov rax, qword ptr [rbp - 0x138]
    rax = v4618;

    // 0x1809e2260: sub rax, rsi
    rax = v7987;

    // 0x1809e2263: imul r12, rax
    r12 = v7989;

    // 0x1809e2267: sub r15, rsi
    r15 = v7546;

    // 0x1809e226a: sub r15, r12
    r15 = t183;

    // 0x1809e2277: add rcx, r15
    rcx = t184;

    // 0x1809e227a: add rsi, r12
    rsi = v7997;

    // 0x1809e227d: sub rax, r12
    rax = t185;

    // 0x1809e2284: add rsi, rcx
    rsi = v8027;

    // 0x1809e2287: sub rax, rcx
    rax = v8035;

    // 0x1809e228a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4450;

    // 0x1809e2295: add rax, rsi
    rax = v8047;

    // 0x1809e2298: mov r12, qword ptr [rbp - 0x140]
    r12 = v3900;

    // 0x1809e229f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7094;

    // 0x1809e22ac: add r13, rdx
    r13 = v7778;

    // 0x1809e22af: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7759;

    // 0x1809e22b3: sub rsi, r13
    rsi = t186;

    // 0x1809e22b6: add rdx, r10
    rdx = v7797;

    // 0x1809e22b9: sub rsi, rdi
    rsi = v8113;

    // 0x1809e22bc: add rdx, rdi
    rdx = v8121;

    // 0x1809e22c3: mov r10, rcx
    r10 = v8063;

    // 0x1809e22c6: add rdx, rsi
    rdx = v8137;

    // 0x1809e22ce: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7117;

    // 0x1809e22d8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7168;

    // 0x1809e22df: sub rbx, rdx
    rbx = t187;

    // 0x1809e22e2: mov r8, qword ptr [rbp - 0x30]
    r8 = v7271;

    // 0x1809e22e6: sub rbx, r8
    rbx = v8182;

    // 0x1809e22f3: add rax, rbx
    rax = t188;

    // 0x1809e22fa: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7242;

    // 0x1809e2301: sub rcx, r8
    rcx = v8214;

    // 0x1809e2304: sub rcx, rax
    rcx = v8216;

    // 0x1809e2311: add rcx, rdi
    rcx = t189;

    // 0x1809e2314: add rdx, rsi
    rdx = t190;

    // 0x1809e2317: add rdx, r8
    rdx = v8242;

    // 0x1809e231a: add rdx, rax
    rdx = v8250;

    // 0x1809e2327: add rax, rdx
    rax = t191;

    // 0x1809e232e: add rax, rcx
    rax = v8268;

    // 0x1809e2339: mov rax, qword ptr [rbp - 0x110]
    rax = v4483;

    // 0x1809e2340: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4468;

    // 0x1809e2347: sub rcx, rax
    rcx = t192;

    // 0x1809e234a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6173;

    // 0x1809e234e: or r11, rdi
    r11 = v7508;

    // 0x1809e2351: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7145;

    // 0x1809e2358: or r11, rsi
    r11 = v8313;

    // 0x1809e235b: or r11, r9
    r11 = v8322;

    // 0x1809e235e: imul r11, rcx
    r11 = v8303;

    // 0x1809e2362: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4683;

    // 0x1809e2369: sub rcx, rax
    rcx = t193;

    // 0x1809e236c: add rax, r11
    rax = t194;

    // 0x1809e236f: sub rcx, r11
    rcx = t195;

    // 0x1809e2376: add rcx, rax
    rcx = v8350;

    // 0x1809e2381: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7681;

    // 0x1809e2388: mov r8, qword ptr [rbp - 0x80]
    r8 = v7666;

    // 0x1809e238c: add rcx, r8
    rcx = v8389;

    // 0x1809e238f: add r8, qword ptr [rbp - 0x90]
    r8 = v7633;

    // 0x1809e2396: mov rax, qword ptr [rbp - 0x100]
    rax = v7610;

    // 0x1809e239d: sub rax, r8
    rax = t196;

    // 0x1809e23a0: mov r8, qword ptr [rbp - 0x10]
    r8 = v7837;

    // 0x1809e23a4: add rcx, r8
    rcx = v8393;

    // 0x1809e23a7: sub rax, r8
    rax = v8411;

    // 0x1809e23ae: add rax, rcx
    rax = v8421;

    // 0x1809e23b9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7297;

    // 0x1809e23c0: or rcx, qword ptr [rbp - 0x120]
    rcx = v8460;

    // 0x1809e23c7: or rcx, rdi
    rcx = v8462;

    // 0x1809e23ca: or rcx, rsi
    rcx = v8469;

    // 0x1809e23cd: mov rax, qword ptr [rbp - 0x78]
    rax = v3746;

    // 0x1809e23d1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7581;

    // 0x1809e23db: or rcx, r9
    rcx = v8476;

    // 0x1809e23de: imul rcx, rax
    rcx = v8487;

    // 0x1809e23ed: mov rax, qword ptr [rbp - 0xe0]
    rax = v2893;

    // 0x1809e23f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5586;

    // 0x1809e23f8: sub rcx, rax
    rcx = v8527;

    // 0x1809e23fb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7323;

    // 0x1809e2402: sub rcx, rsi
    rcx = v8529;

    // 0x1809e2409: add rcx, rsi
    rcx = v8537;

    // 0x1809e240c: add rax, rcx
    rax = v8551;

    // 0x1809e2416: add rcx, rax
    rcx = v8559;

    // 0x1809e2421: mov rax, qword ptr [rbp - 0x158]
    rax = v4590;

    // 0x1809e2430: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4605;

    // 0x1809e2437: mov rax, qword ptr [rbp - 8]
    rax = v6055;

    // 0x1809e2442: add rax, qword ptr [rbp - 0xc8]
    rax = v8623;

    // 0x1809e2449: add rax, qword ptr [rbp - 0x28]
    rax = v8631;

    // 0x1809e244d: mov rsi, rax
    rsi = v8639;

    // 0x1809e245d: add rax, qword ptr [rbp - 0xa8]
    rax = v8651;

    // 0x1809e2479: add rax, qword ptr [rbp - 0x20]
    rax = v8680;

    // 0x1809e2497: mov rax, qword ptr [rbp - 0x68]
    rax = v6863;

    // 0x1809e24b1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7943;

    // 0x1809e24b8: sub r14, rsi
    r14 = v7925;

    // 0x1809e24cc: add rax, qword ptr [rbp - 0x128]
    rax = v4631;

    // 0x1809e24da: add rax, qword ptr [rbp - 0xd0]
    rax = v8771;

    // 0x1809e24e1: add rax, qword ptr [rbp - 0x48]
    rax = v8779;

    // 0x1809e24e5: add rax, qword ptr [rbp - 0x70]
    rax = v8787;

    // 0x1809e24e9: add rax, rsi
    rax = v8795;

    // 0x1809e24ec: add rax, rcx
    rax = v8803;

    // 0x1809e2507: pop rbp
    rbp = v2057;

    // 0x1811cb16b: mov rbp, rsp
    rbp = v8850;

    // 0x1811cb175: mov rax, qword ptr [r12]
    rax = v8079;

    // 0x1811cb180: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1811cb18c: mov rax, qword ptr [r12 + 0x38]
    rax = v8069;

    // 0x1811cb198: mov r14, qword ptr [r12 + 0x198]
    r14 = v8659;

    // 0x1811cb1f3: mov r9, rdx
    r9 = v8988;

    // 0x1811cb1f6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811cb216: mov rcx, rdx
    rcx = v9014;

    // 0x1811cb219: mov r11, rdx
    r11 = v9014;

    // 0x1811cb22c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8151;

    // 0x1811cb238: imul rdx, r9
    rdx = v9030;

    // 0x1811cb23f: mov rax, qword ptr [r12 + 0xa0]
    rax = v8370;

    // 0x1811cb24e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1811cb25d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811cb265: mov rax, qword ptr [r12 + 0xc8]
    rax = v8441;

    // 0x1811cb274: mov rax, qword ptr [r12 + 0xf8]
    rax = v8506;

    // 0x1811cb280: mov rax, qword ptr [r12 + 0x170]
    rax = v8579;

    // 0x1811cb2aa: mov rax, qword ptr [r12 + 0x190]
    rax = v8598;

    // 0x1811cb2b9: mov r13, qword ptr [r12 + 0x80]
    r13 = v8280;

    // 0x1811cb2db: mov rcx, r11
    rcx = v9018;

    // 0x1811cb2ee: imul rdx, r9
    rdx = v9196;

    // 0x1811cb310: mov rcx, r11
    rcx = v9018;

    // 0x1811cb323: imul rbx, r9
    rbx = v9241;

    // 0x1811cb33b: mov rcx, r11
    rcx = v9018;

    // 0x1811cb34e: imul rbx, r9
    rbx = v9293;

    // 0x1811cb369: mov rcx, r11
    rcx = v9018;

    // 0x1811cb37c: imul rbx, r9
    rbx = v9345;

    // 0x1811cb397: mov rcx, r11
    rcx = v9018;

    // 0x1811cb3aa: imul rbx, r9
    rbx = v9397;

    // 0x1811cb3c8: mov rcx, r11
    rcx = v9437;

    // 0x1811cb3db: mov r15, rbx
    r15 = v9457;

    // 0x1811cb421: mov rax, r11
    rax = v9437;

    // 0x1811cb434: imul rcx, r9
    rcx = v9558;

    // 0x1811cb450: mov rbx, r14
    rbx = v8911;

    // 0x1811cb45a: mov rax, r11
    rax = v9437;

    // 0x1811cb46d: imul rcx, r9
    rcx = v9642;

    // 0x1811cb492: mov rdx, rdi
    rdx = v9173;

    // 0x1811cb4ae: add r13, rax
    r13 = t197;

    // 0x1811cb4b5: imul r15, r9
    r15 = v9465;

    // 0x1811cb5cb: mov rax, qword ptr [rbp - 0xe8]
    rax = v9218;

    // 0x1811cb5e0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v9714;

    // 0x1811cb659: mov rax, qword ptr [rbp - 0x28]
    rax = v9253;

    // 0x1811cb66b: mov rax, qword ptr [rbp - 0xc8]
    rax = v9305;

    // 0x1811cb683: mov rax, qword ptr [rbp - 0xd8]
    rax = v9357;

    // 0x1811cb69e: mov rax, qword ptr [rbp - 0x110]
    rax = v9409;

    // 0x1811cb6b0: mov r15, qword ptr [rbp - 0x60]
    r15 = v9477;

    // 0x1811cb6b4: mov rax, qword ptr [rbp - 0x68]
    rax = v9507;

    // 0x1811cb6b8: mov r13, qword ptr [rbp - 0x58]
    r13 = v9764;

    // 0x1811cb721: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8911;

    // 0x1811cb728: mov rax, qword ptr [rbp - 0x18]
    rax = v9437;

    // 0x1811cb73c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v10618;

    // 0x1811cb766: mov rax, r15
    rax = v10421;

    // 0x1811cb773: mov rcx, rax
    rcx = v10687;

    // 0x1811cb778: mov r12, r9
    r12 = v10366;

    // 0x1811cb782: mov r15, rax
    r15 = v10687;

    // 0x1811cb852: mov rax, r12
    rax = v10695;

    // 0x1811cb863: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10687;

    // 0x1811cb910: mov r9, qword ptr [rbp - 0x30]
    r9 = v9589;

    // 0x1811cb949: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9673;

    // 0x1811cb975: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10638;

    // 0x1811cb98a: mov rax, qword ptr [rbp - 0x18]
    rax = v9437;

    // 0x1811cb99e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v11462;

    // 0x1811cb9ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v10389;

    // 0x1811cb9b7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10372;

    // 0x1811cb9c0: mov r8, rax
    r8 = v11501;

    // 0x1811cb9cc: mov r15, rdi
    r15 = v11505;

    // 0x1811cba4c: mov rbx, r11
    rbx = v11727;

    // 0x1811cbabb: mov rax, qword ptr [rbp - 0x48]
    rax = v10372;

    // 0x1811cbac4: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10389;

    // 0x1811cbb3b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11727;

    // 0x1811cbba8: mov rcx, qword ptr [rbp - 8]
    rcx = v11482;

    // 0x1811cbbb9: mov r13, qword ptr [rbp - 0x50]
    r13 = v8911;

    // 0x1811cbbc0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9437;

    // 0x1811cbbd4: imul rcx, qword ptr [rbp - 0x40]
    rcx = v12312;

    // 0x1811cbbd9: mov r12, qword ptr [rbp - 0x20]
    r12 = v9089;

    // 0x1811cbbe8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10406;

    // 0x1811cbc14: mov r14, rdi
    r14 = v12344;

    // 0x1811cbcc7: mov rax, r12
    rax = v12324;

    // 0x1811cbcde: mov r9, r13
    r9 = v12291;

    // 0x1811cbd30: mov r8, rax
    r8 = v12786;

    // 0x1811cbd43: mov rdx, qword ptr [rbp - 0x170]
    rdx = v8958;

    // 0x1811cbd4a: imul rcx, rdx
    rcx = v12740;

    // 0x1811cbd52: imul rsi, rdx
    rsi = v12767;

    // 0x1811cbd5a: mov rsi, r8
    rsi = v12831;

    // 0x1811cbd73: mov r14, rsi
    r14 = v12839;

    // 0x1811cbd81: mov r10, rcx
    r10 = v12837;

    // 0x1811cbdaf: or rax, r8
    rax = v12967;

    // 0x1811cbdb5: mov r8, rsi
    r8 = v12839;

    // 0x1811cbe18: or rax, r12
    rax = v13137;

    // 0x1811cbe25: mov r11, rax
    r11 = v13153;

    // 0x1811cbe28: xor r11, r8
    r11 = v13160;

    // 0x1811cbe2f: mov rcx, r11
    rcx = v13171;

    // 0x1811cbe36: mov rsi, r11
    rsi = v13171;

    // 0x1811cbe4d: mov r14, rax
    r14 = v13153;

    // 0x1811cbe50: xor r14, r11
    r14 = v13207;

    // 0x1811cbe57: mov rcx, r14
    rcx = v13218;

    // 0x1811cbe5e: mov r15, r14
    r15 = v13218;

    // 0x1811cbe76: mov r10, rsi
    r10 = v13247;

    // 0x1811cbe9c: mov r11, rax
    r11 = v13153;

    // 0x1811cbea6: xor r11, r8
    r11 = v13297;

    // 0x1811cbead: mov rcx, r11
    rcx = v13319;

    // 0x1811cbeb4: mov r14, r11
    r14 = v13319;

    // 0x1811cbee3: mov r15, r8
    r15 = v13394;

    // 0x1811cbef7: xor rax, r8
    rax = v13409;

    // 0x1811cbefe: mov rcx, rax
    rcx = v13418;

    // 0x1811cbf05: mov r14, rax
    r14 = v13418;

    // 0x1811cbf0c: shr r14, cl
    r14 = v13433;

    // 0x1811cbf38: mov r15, qword ptr [rbp - 0x30]
    r15 = v12700;

    // 0x1811cbf51: imul rbx, rcx
    rbx = v12817;

    // 0x1811cbf55: mov rsi, rcx
    rsi = v13522;

    // 0x1811cbf5b: mov r14, rax
    r14 = v13535;

    // 0x1811cbf6b: mov r13, qword ptr [rbp - 8]
    r13 = v12786;

    // 0x1811cbf6f: mov rdi, r13
    rdi = v13554;

    // 0x1811cbf8c: mov r10, qword ptr [rbp - 0x20]
    r10 = v9089;

    // 0x1811cbf9d: imul r8, rsi
    r8 = v13568;

    // 0x1811cbfa1: mov rbx, rsi
    rbx = v13533;

    // 0x1811cbfb1: imul r14, rdx
    r14 = v13543;

    // 0x1811cbfbc: imul rax, rdx
    rax = v13623;

    // 0x1811cbfd1: mov r12, r9
    r12 = v12710;

    // 0x1811cc006: mov rdx, r13
    rdx = v13554;

    // 0x1811cc009: mov rdi, r13
    rdi = v13554;

    // 0x1811cc02c: imul r8, rbx
    r8 = v13753;

    // 0x1811cc040: mov rcx, r13
    rcx = v13554;

    // 0x1811cc05d: mov rcx, rax
    rcx = v13820;

    // 0x1811cc070: imul rdi, rbx
    rdi = v13812;

    // 0x1811cc07b: mov r13, rsi
    r13 = v13874;

    // 0x1811cc08b: mov rdi, rdx
    rdi = v13739;

    // 0x1811cc0ae: imul r8, rbx
    r8 = v13905;

    // 0x1811cc0b5: mov rsi, rax
    rsi = v13935;

    // 0x1811cc0b8: mov rax, r10
    rax = v13578;

    // 0x1811cc0ec: mov rax, qword ptr [rbp - 0x70]
    rax = v9117;

    // 0x1811cc0f0: mov r11, rax
    r11 = v13986;

    // 0x1811cc0f3: xor r11, r8
    r11 = v13984;

    // 0x1811cc0fa: mov rcx, r11
    rcx = v13997;

    // 0x1811cc101: mov rdi, r11
    rdi = v13997;

    // 0x1811cc115: mov r15, rax
    r15 = v13986;

    // 0x1811cc118: mov r10, rax
    r10 = v13986;

    // 0x1811cc11b: xor r15, r14
    r15 = v14026;

    // 0x1811cc122: mov rcx, r15
    rcx = v14039;

    // 0x1811cc129: mov rax, r15
    rax = v14039;

    // 0x1811cc130: shr rax, cl
    rax = v14054;

    // 0x1811cc151: mov rbx, rcx
    rbx = v14099;

    // 0x1811cc165: mov r15, r10
    r15 = v14030;

    // 0x1811cc168: mov r8, r10
    r8 = v14030;

    // 0x1811cc16b: xor r8, rdi
    r8 = v14119;

    // 0x1811cc172: mov rcx, r8
    rcx = v14132;

    // 0x1811cc179: mov r11, r8
    r11 = v14132;

    // 0x1811cc19a: mov r11, rcx
    r11 = v14181;

    // 0x1811cc1a4: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8958;

    // 0x1811cc1ab: imul r9, rcx
    r9 = v13783;

    // 0x1811cc1db: imul r13, rcx
    r13 = v13882;

    // 0x1811cc1f5: imul rsi, rcx
    rsi = v13943;

    // 0x1811cc200: mov rdi, rcx
    rdi = v14201;

    // 0x1811cc210: mov r10, r12
    r10 = v13663;

    // 0x1811cc216: mov rcx, r11
    rcx = v14188;

    // 0x1811cc219: or rcx, rbx
    rcx = v14106;

    // 0x1811cc22a: mov r14, r15
    r14 = v14121;

    // 0x1811cc22d: mov rbx, r15
    rbx = v14121;

    // 0x1811cc230: xor r14, r11
    r14 = v14341;

    // 0x1811cc237: mov rcx, r14
    rcx = v14354;

    // 0x1811cc23e: mov r15, r14
    r15 = v14354;

    // 0x1811cc270: mov r9, qword ptr [rbp - 8]
    r9 = v12786;

    // 0x1811cc274: mov r8, r9
    r8 = v14437;

    // 0x1811cc287: imul rdx, r13
    rdx = v13976;

    // 0x1811cc2ab: mov r12, qword ptr [rbp - 0x40]
    r12 = v8990;

    // 0x1811cc2af: imul rcx, r12
    rcx = v14463;

    // 0x1811cc2c6: imul r8, qword ptr [rbp - 0x18]
    r8 = v14490;

    // 0x1811cc2d5: imul r9, rdi
    r9 = v14534;

    // 0x1811cc2f0: mov rdx, rbx
    rdx = v14345;

    // 0x1811cc303: imul r8, r12
    r8 = v14602;

    // 0x1811cc337: imul r9, rdi
    r9 = v14310;

    // 0x1811cc33b: add rcx, r9
    rcx = v14667;

    // 0x1811cc34f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10406;

    // 0x1811cc353: mov r9, rdx
    r9 = v14692;

    // 0x1811cc356: xor r9, r8
    r9 = v14690;

    // 0x1811cc35d: mov rcx, r9
    rcx = v14703;

    // 0x1811cc364: mov rsi, r9
    rsi = v14703;

    // 0x1811cc378: mov r14, rdx
    r14 = v14692;

    // 0x1811cc37b: mov rbx, rdx
    rbx = v14692;

    // 0x1811cc37e: xor r14, r11
    r14 = v14732;

    // 0x1811cc385: mov rcx, r14
    rcx = v14745;

    // 0x1811cc38c: mov rdx, r14
    rdx = v14745;

    // 0x1811cc3ae: mov r11, rbx
    r11 = v14736;

    // 0x1811cc3b1: xor r11, r9
    r11 = v14796;

    // 0x1811cc3b8: mov rcx, r11
    rcx = v14807;

    // 0x1811cc3bf: mov r8, r11
    r8 = v14807;

    // 0x1811cc3dd: mov r11, rbx
    r11 = v14736;

    // 0x1811cc3e0: xor r11, r9
    r11 = v14854;

    // 0x1811cc3e7: mov rcx, r11
    rcx = v14865;

    // 0x1811cc3ee: mov r14, r11
    r14 = v14865;

    // 0x1811cc447: mov r14, rbx
    r14 = v14736;

    // 0x1811cc44a: xor r14, r8
    r14 = v14974;

    // 0x1811cc451: mov rcx, r14
    rcx = v14985;

    // 0x1811cc458: mov r15, r14
    r15 = v14985;

    // 0x1811cc489: mov r15, qword ptr [rbp - 0x70]
    r15 = v9117;

    // 0x1811cc48d: mov r8, r15
    r8 = v15053;

    // 0x1811cc490: xor r8, rdx
    r8 = v15051;

    // 0x1811cc497: mov rcx, r8
    rcx = v15064;

    // 0x1811cc49e: mov r14, r8
    r14 = v15064;

    // 0x1811cc4bc: mov rcx, r14
    rcx = v15122;

    // 0x1811cc4cd: mov rdx, r10
    rdx = v14321;

    // 0x1811cc4e1: sub rsi, r9
    rsi = v15168;

    // 0x1811cc4e4: imul rsi, rax
    rsi = v15170;

    // 0x1811cc4e8: add rsi, r9
    rsi = v15178;

    // 0x1811cc4fb: mov rbx, rax
    rbx = v15200;

    // 0x1811cc508: mov r10, r15
    r10 = v15053;

    // 0x1811cc50b: mov r9, r15
    r9 = v15053;

    // 0x1811cc50e: xor r9, r11
    r9 = v15210;

    // 0x1811cc515: mov rcx, r9
    rcx = v15223;

    // 0x1811cc51c: mov r8, r9
    r8 = v15223;

    // 0x1811cc533: xor r15, r14
    r15 = v15259;

    // 0x1811cc53a: mov rcx, r15
    rcx = v15268;

    // 0x1811cc541: mov r9, r15
    r9 = v15268;

    // 0x1811cc563: mov r14, r10
    r14 = v15212;

    // 0x1811cc566: xor r14, r11
    r14 = v15319;

    // 0x1811cc56d: mov rcx, r14
    rcx = v15330;

    // 0x1811cc574: mov r15, r14
    r15 = v15330;

    // 0x1811cc5ac: imul rbx, r13
    rbx = v15208;

    // 0x1811cc5c1: mov r14, r10
    r14 = v15212;

    // 0x1811cc5c4: xor r14, r11
    r14 = v15426;

    // 0x1811cc5cb: mov rcx, r14
    rcx = v15437;

    // 0x1811cc5d2: mov r15, r14
    r15 = v15437;

    // 0x1811cc5e3: mov rax, r12
    rax = v14498;

    // 0x1811cc600: mov r12, r8
    r12 = v15510;

    // 0x1811cc611: mov r14, r10
    r14 = v15212;

    // 0x1811cc614: xor r14, r11
    r14 = v15516;

    // 0x1811cc61b: mov rcx, r14
    rcx = v15527;

    // 0x1811cc622: mov r15, r14
    r15 = v15527;

    // 0x1811cc64a: mov r10, rbx
    r10 = v15413;

    // 0x1811cc66e: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v12839;

    // 0x1811cc675: mov r15, rbx
    r15 = v15644;

    // 0x1811cc678: xor r15, r11
    r15 = v15642;

    // 0x1811cc67f: mov rcx, r15
    rcx = v15655;

    // 0x1811cc686: mov r8, r15
    r8 = v15655;

    // 0x1811cc68d: shr r8, cl
    r8 = v15670;

    // 0x1811cc69a: mov r14, rbx
    r14 = v15644;

    // 0x1811cc69d: xor r14, r13
    r14 = v15684;

    // 0x1811cc6a4: mov rcx, r14
    rcx = v15695;

    // 0x1811cc6ab: mov rax, r14
    rax = v15695;

    // 0x1811cc6d1: mov r12, rdi
    r12 = v14310;

    // 0x1811cc6d7: lea r15, [r10 + r9]
    r15 = v15611;

    // 0x1811cc6f2: imul r10, rcx
    r10 = v15786;

    // 0x1811cc71d: mov r14, rbx
    r14 = v15644;

    // 0x1811cc720: xor r14, r8
    r14 = v15848;

    // 0x1811cc727: mov rcx, r14
    rcx = v15859;

    // 0x1811cc72e: mov r13, r14
    r13 = v15859;

    // 0x1811cc767: mov r13, rbx
    r13 = v15644;

    // 0x1811cc76a: xor r13, rdx
    r13 = v15932;

    // 0x1811cc771: mov rcx, r13
    rcx = v15943;

    // 0x1811cc778: mov r14, r13
    r14 = v15943;

    // 0x1811cc7a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9104;

    // 0x1811cc7b0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v13631;

    // 0x1811cc7dd: xor rbx, r8
    rbx = v16055;

    // 0x1811cc7e4: mov rcx, rbx
    rcx = v16064;

    // 0x1811cc7eb: mov rdi, rbx
    rdi = v16064;

    // 0x1811cc7f5: mov rcx, rsi
    rcx = v16025;

    // 0x1811cc7f8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13646;

    // 0x1811cc803: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14240;

    // 0x1811cc807: mov rsi, qword ptr [rbp - 0x138]
    rsi = v14203;

    // 0x1811cc823: mov rcx, rdi
    rcx = v16142;

    // 0x1811cc834: sub rcx, r9
    rcx = v16170;

    // 0x1811cc851: mov rbx, qword ptr [rbp - 0x150]
    rbx = v13153;

    // 0x1811cc858: mov rsi, rbx
    rsi = v16206;

    // 0x1811cc85b: xor rsi, rdx
    rsi = v16204;

    // 0x1811cc862: mov rcx, rsi
    rcx = v16217;

    // 0x1811cc869: mov r8, rsi
    r8 = v16217;

    // 0x1811cc88f: mov rdi, rcx
    rdi = v16274;

    // 0x1811cc892: add r10, rax
    r10 = v16264;

    // 0x1811cc8a5: mov r14, qword ptr [rbp - 0x18]
    r14 = v13611;

    // 0x1811cc8ac: imul rax, r14
    rax = v16305;

    // 0x1811cc8ce: mov rax, qword ptr [rbp - 0xa8]
    rax = v8885;

    // 0x1811cc8d5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v14220;

    // 0x1811cc8dc: sub rax, r11
    rax = t198;

    // 0x1811cc8e9: add r9, rax
    r9 = t199;

    // 0x1811cc8f6: mov rdx, rbx
    rdx = v16206;

    // 0x1811cc8f9: xor rdx, rax
    rdx = v16385;

    // 0x1811cc900: mov rcx, rdx
    rcx = v16396;

    // 0x1811cc907: mov r8, rdx
    r8 = v16396;

    // 0x1811cc91e: mov rdx, rbx
    rdx = v16206;

    // 0x1811cc921: xor rdx, rsi
    rdx = v16432;

    // 0x1811cc928: mov rcx, rdx
    rcx = v16443;

    // 0x1811cc92b: mov r10, rdx
    r10 = v16443;

    // 0x1811cc936: shr rdx, cl
    rdx = v16458;

    // 0x1811cc961: mov r10, rdi
    r10 = v16285;

    // 0x1811cc964: or rax, rdi
    rax = v16285;

    // 0x1811cc97f: mov rcx, r11
    rcx = v16365;

    // 0x1811cc982: add rcx, r9
    rcx = v16558;

    // 0x1811cc995: imul rcx, r14
    rcx = v16578;

    // 0x1811cc999: mov rbx, qword ptr [rbp - 0x78]
    rbx = v14240;

    // 0x1811cc99d: add r9, rbx
    r9 = v16590;

    // 0x1811cc9a0: add r9, rcx
    r9 = v16586;

    // 0x1811cc9b4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8911;

    // 0x1811cc9ca: mov r15, rsi
    r15 = v16621;

    // 0x1811cc9d3: mov r9, qword ptr [rbp - 0x118]
    r9 = v9063;

    // 0x1811cc9da: xor rax, r9
    rax = t200;

    // 0x1811cc9dd: shr rax, cl
    rax = t201;

    // 0x1811cc9e0: mov r8, qword ptr [rbp - 0x178]
    r8 = v8898;

    // 0x1811cc9e7: sub r8, rax
    r8 = t202;

    // 0x1811cca00: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v15395;

    // 0x1811cca07: or rsi, qword ptr [rbp - 0x90]
    rsi = v16714;

    // 0x1811cca12: or rcx, rsi
    rcx = v16716;

    // 0x1811cca15: mov rsi, rcx
    rsi = v16734;

    // 0x1811cca18: imul rsi, r8
    rsi = v16677;

    // 0x1811cca1c: mov r11, qword ptr [rbp - 0x130]
    r11 = v13588;

    // 0x1811cca23: sub r11, rax
    r11 = t203;

    // 0x1811cca26: add rax, rsi
    rax = t204;

    // 0x1811cca29: sub r11, rsi
    r11 = t205;

    // 0x1811cca2c: sub r8, rsi
    r8 = t206;

    // 0x1811cca2f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15794;

    // 0x1811cca33: imul r11, rdi
    r11 = v16765;

    // 0x1811cca37: add rax, r11
    rax = t207;

    // 0x1811cca3a: mov rsi, r8
    rsi = v16773;

    // 0x1811cca3d: sub rsi, r11
    rsi = t208;

    // 0x1811cca40: mov r8, r14
    r8 = v16315;

    // 0x1811cca47: or r8, r10
    r8 = v16805;

    // 0x1811cca51: mov r11, r10
    r11 = v16525;

    // 0x1811cca54: imul rsi, r8
    rsi = v16797;

    // 0x1811cca58: add rsi, rax
    rsi = t209;

    // 0x1811cca96: mov eax, r9d
    rax = t210;

    // 0x1811cca99: xor rax, r8
    rax = t211;

    // 0x1811cca9c: and rax, rsi
    rax = t212;

    // 0x1811cca9f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9038;

    // 0x1811ccaa6: sub r10, rax
    r10 = t213;

    // 0x1811ccaa9: imul rcx, r10
    rcx = v16918;

    // 0x1811ccaad: mov rsi, rbx
    rsi = v16590;

    // 0x1811ccab0: sub rsi, rax
    rsi = t214;

    // 0x1811ccab3: sub rsi, rcx
    rsi = t215;

    // 0x1811ccab6: imul rsi, rdi
    rsi = v16940;

    // 0x1811ccaba: mov r15, rdi
    r15 = v16781;

    // 0x1811ccabd: add rsi, rcx
    rsi = t216;

    // 0x1811ccac0: add rax, rsi
    rax = t217;

    // 0x1811ccac3: sub r10, rsi
    r10 = t218;

    // 0x1811ccaca: mov r13, r11
    r13 = v16836;

    // 0x1811ccad4: add r10, rax
    r10 = v16962;

    // 0x1811ccaf1: mov rax, qword ptr [rbp - 0x20]
    rax = v9089;

    // 0x1811ccb05: mov r8, rax
    r8 = v17022;

    // 0x1811ccb08: mov r11, rax
    r11 = v17022;

    // 0x1811ccb1a: mov rsi, rcx
    rsi = v17014;

    // 0x1811ccb73: sub r12, r10
    r12 = t219;

    // 0x1811ccb76: add r12, rdi
    r12 = v17224;

    // 0x1811ccb79: imul r12, r14
    r12 = v17232;

    // 0x1811ccb7d: add r12, r10
    r12 = t220;

    // 0x1811ccb87: mov rax, qword ptr [rbp - 0x98]
    rax = v15093;

    // 0x1811ccb8e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9745;

    // 0x1811ccb96: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9117;

    // 0x1811ccb9a: sub rsi, rax
    rsi = v17271;

    // 0x1811ccba7: add rsi, rdi
    rsi = v17281;

    // 0x1811ccbaa: imul rsi, qword ptr [rbp - 0x30]
    rsi = v17283;

    // 0x1811ccbaf: add rsi, rax
    rsi = v17291;

    // 0x1811ccbb2: sub rcx, rsi
    rcx = t221;

    // 0x1811ccbb5: mov rax, rcx
    rax = v17303;

    // 0x1811ccbb8: imul rax, qword ptr [rbp - 8]
    rax = v17311;

    // 0x1811ccbbd: add rsi, rax
    rsi = t222;

    // 0x1811ccbc0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v13820;

    // 0x1811ccbc7: sub rdi, rsi
    rdi = t223;

    // 0x1811ccbd4: add r12, rdi
    r12 = t224;

    // 0x1811ccbd7: sub rcx, rax
    rcx = t225;

    // 0x1811ccbf6: mov rax, qword ptr [rbp - 0x118]
    rax = v9063;

    // 0x1811ccbfd: and ebx, eax
    rbx = t226;

    // 0x1811ccbff: add ebx, ebx
    rbx = t227;

    // 0x1811ccc01: lea edx, [rdi + rax]
    rdx = t228;

    // 0x1811ccc04: mov r8, rax
    r8 = v17374;

    // 0x1811ccc07: mov eax, edx
    rax = t228;

    // 0x1811ccc09: sub edx, ebx
    rdx = t229;

    // 0x1811ccc0b: mov r9, r8
    r9 = v17396;

    // 0x1811ccc0e: mov r10, r8
    r10 = v17396;

    // 0x1811ccc11: shr r9, 0x18
    r9 = t230;

    // 0x1811ccc15: mov r8, rdi
    r8 = v17364;

    // 0x1811ccc1c: and r9d, r8d
    r9 = t231;

    // 0x1811ccc1f: imul r12, r15
    r12 = v17337;

    // 0x1811ccc23: sub rcx, r12
    rcx = t232;

    // 0x1811ccc37: and eax, ecx
    rax = t233;

    // 0x1811ccc39: and edx, ecx
    rdx = t234;

    // 0x1811ccc41: mov r11, r10
    r11 = v17411;

    // 0x1811ccc44: mov rcx, r10
    rcx = v17411;

    // 0x1811ccc47: shr r11, 0x19
    r11 = t235;

    // 0x1811ccc4b: mov r10, rdi
    r10 = v17364;

    // 0x1811ccc58: add r10d, r11d
    r10 = t236;

    // 0x1811ccc60: seta r14b
    r14 = t237;

    // 0x1811ccc68: seta bl
    rbx = t238;

    // 0x1811ccc6b: add r10d, r14d
    r10 = t239;

    // 0x1811ccc6e: mov r13d, r10d
    r13 = t239;

    // 0x1811ccc71: and r13d, r15d
    r13 = t240;

    // 0x1811ccc74: sub r10d, r9d
    r10 = t241;

    // 0x1811ccc77: sub r10d, ebx
    r10 = t242;

    // 0x1811ccc7a: and r15d, r10d
    r15 = t243;

    // 0x1811ccc7d: shl r10, 0x19
    r10 = t244;

    // 0x1811ccc81: or rdx, r10
    rdx = t245;

    // 0x1811ccc84: mov rax, rcx
    rax = v17495;

    // 0x1811ccc87: shr rcx, 0x31
    rcx = t246;

    // 0x1811ccc8b: mov r10, rdi
    r10 = v17364;

    // 0x1811ccc92: and ecx, edi
    rcx = t247;

    // 0x1811ccc94: mov rdi, rax
    rdi = v17624;

    // 0x1811ccc97: shr rdi, 0x32
    rdi = t248;

    // 0x1811ccca4: seta al
    rax = t249;

    // 0x1811ccca7: add r11d, r14d
    r11 = t250;

    // 0x1811cccb4: sete r8b
    r8 = t251;

    // 0x1811cccb8: and r8d, r14d
    r8 = t252;

    // 0x1811cccbb: or r8d, eax
    r8 = t253;

    // 0x1811cccc3: seta al
    rax = t254;

    // 0x1811cccc6: add r9d, ebx
    r9 = t255;

    // 0x1811cccc9: neg r9d
    r9 = t256;

    // 0x1811cccd6: sete r11b
    r11 = t257;

    // 0x1811cccda: and r11d, ebx
    r11 = t258;

    // 0x1811cccdd: or r11d, eax
    r11 = t259;

    // 0x1811ccce0: add r11d, ecx
    r11 = t260;

    // 0x1811ccce3: add r10d, edi
    r10 = t261;

    // 0x1811ccce6: add r10d, r8d
    r10 = t262;

    // 0x1811ccce9: sub r10d, r11d
    r10 = t263;

    // 0x1811cccf6: and rdx, rax
    rdx = t264;

    // 0x1811cccf9: add r12, rsi
    r12 = t265;

    // 0x1811cccfc: add r12, qword ptr [rbp - 0x38]
    r12 = v17836;

    // 0x1811ccd00: sub rdx, r12
    rdx = t266;

    // 0x1811ccd0d: add rdx, rax
    rdx = t267;

    // 0x1811ccd10: shl r10, 0x32
    r10 = t268;

    // 0x1811ccd14: add rdx, r10
    rdx = t269;

    // 0x1811ccd21: add rax, r12
    rax = t270;

    // 0x1811ccd24: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16315;

    // 0x1811ccd28: imul rdx, rsi
    rdx = v17877;

    // 0x1811ccd2c: add rax, rdx
    rax = t271;

    // 0x1811ccd51: xor rcx, qword ptr [rbp - 0x118]
    rcx = t272;

    // 0x1811ccd58: mov rax, qword ptr [rbp - 0x180]
    rax = v9076;

    // 0x1811ccd5f: sub rax, rcx
    rax = t273;

    // 0x1811ccd62: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v16527;

    // 0x1811ccd69: or rdx, rsi
    rdx = v17895;

    // 0x1811ccd6c: imul rax, rdx
    rax = v17948;

    // 0x1811ccd70: mov rsi, rdx
    rsi = v17958;

    // 0x1811ccd73: mov rdx, qword ptr [rbp - 0x188]
    rdx = v9091;

    // 0x1811ccd7a: sub rdx, rcx
    rdx = t274;

    // 0x1811ccd7d: imul rdx, rsi
    rdx = v17973;

    // 0x1811ccd81: add rax, rcx
    rax = t275;

    // 0x1811ccd8b: add rdx, rcx
    rdx = t276;

    // 0x1811ccd95: mov rax, qword ptr [rbp - 0x148]
    rax = v14410;

    // 0x1811ccd9c: or rax, qword ptr [rbp - 0x158]
    rax = v14181;

    // 0x1811ccda3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9104;

    // 0x1811ccda7: sub rcx, qword ptr [rbp - 0x70]
    rcx = v18032;

    // 0x1811ccdab: or rax, qword ptr [rbp - 0x160]
    rax = v14099;

    // 0x1811ccdbb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16694;

    // 0x1811ccdc7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15794;

    // 0x1811ccdcb: or rdx, qword ptr [rbp - 0x90]
    rdx = v18069;

    // 0x1811ccdd2: or rdx, rax
    rdx = v18071;

    // 0x1811ccddc: imul rdx, rcx
    rdx = v18034;

    // 0x1811ccde4: mov r11, qword ptr [rbp - 0x28]
    r11 = v10406;

    // 0x1811ccdeb: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9714;

    // 0x1811ccdf6: mov r10, qword ptr [rbp - 0x48]
    r10 = v10372;

    // 0x1811cce0f: mov rax, qword ptr [rbp - 0x108]
    rax = v10695;

    // 0x1811cce3e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10389;

    // 0x1811cce6b: mov r14, qword ptr [rbp - 0xe8]
    r14 = v9218;

    // 0x1811cce86: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10687;

    // 0x1811ccec1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18092;

    // 0x1811ccec5: add rcx, qword ptr [rbp - 0x70]
    rcx = v18457;

    // 0x1811ccedd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9714;

    // 0x1811ccf1c: mov r13, qword ptr [rbp - 0x38]
    r13 = v18243;

    // 0x1811ccf84: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10406;

    // 0x1811ccf9d: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v18551;

    // 0x1811ccfbc: mov rax, qword ptr [rbp - 0x1d8]
    rax = v10251;

    // 0x1811ccfc3: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v10231;

    // 0x1811ccfd5: mov rax, qword ptr [rbp - 0x110]
    rax = v11080;

    // 0x1811ccfde: mov r12, qword ptr [rbp - 0x240]
    r12 = v11945;

    // 0x1811ccff0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12531;

    // 0x1811ccffd: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v11098;

    // 0x1811cd00f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v18580;

    // 0x1811cd03f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10372;

    // 0x1811cd0a3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10695;

    // 0x1811cd0e6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v18610;

    // 0x1811cd0fd: mov r10, qword ptr [rbp - 0x28]
    r10 = v18801;

    // 0x1811cd12d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9218;

    // 0x1811cd142: mov r8, qword ptr [rbp - 0x80]
    r8 = v18686;

    // 0x1811cd17b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v18642;

    // 0x1811cd1ad: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10389;

    // 0x1811cd1c9: mov r12, qword ptr [rbp - 0x200]
    r12 = v14259;

    // 0x1811cd200: mov rax, qword ptr [rbp - 0x80]
    rax = v18686;

    // 0x1811cd20a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10687;

    // 0x1811cd230: mov rdx, qword ptr [rbp - 0x128]
    rdx = v18732;

    // 0x1811cd241: mov rsi, rdx
    rsi = v19819;

    // 0x1811cd251: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9117;

    // 0x1811cd265: or rsi, rax
    rsi = v19873;

    // 0x1811cd284: add rdx, rdi
    rdx = v19895;

    // 0x1811cd287: add rdi, qword ptr [rbp - 0x1c8]
    rdi = v19895;

    // 0x1811cd28e: mov rsi, qword ptr [rbp - 8]
    rsi = v16716;

    // 0x1811cd296: or rsi, qword ptr [rbp - 0x98]
    rsi = v19917;

    // 0x1811cd2a1: mov rcx, rdx
    rcx = v19899;

    // 0x1811cd2a4: imul rcx, rsi
    rcx = v19942;

    // 0x1811cd2b1: mov rcx, rdi
    rcx = v19956;

    // 0x1811cd2b9: add rax, rcx
    rax = v19974;

    // 0x1811cd2bc: sub rdx, rcx
    rdx = v19964;

    // 0x1811cd2bf: sub rdi, rcx
    rdi = v19956;

    // 0x1811cd2c2: mov rcx, rdx
    rcx = v19986;

    // 0x1811cd2cd: add rax, rcx
    rax = v20004;

    // 0x1811cd2d0: sub rdi, rcx
    rdi = v19994;

    // 0x1811cd2d8: add rdi, rax
    rdi = v20008;

    // 0x1811cd2db: mov rdx, qword ptr [rbp - 0x250]
    rdx = v9143;

    // 0x1811cd2f3: mov r8, qword ptr [rbp - 0x258]
    r8 = v9130;

    // 0x1811cd30d: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v15835;

    // 0x1811cd31a: mov rax, qword ptr [rbp - 0x170]
    rax = v8958;

    // 0x1811cd32b: or rdx, qword ptr [rbp - 0x138]
    rdx = v16507;

    // 0x1811cd332: mov rsi, rdx
    rsi = v20103;

    // 0x1811cd33d: mov rax, qword ptr [rbp - 0x238]
    rax = v13394;

    // 0x1811cd34c: or rax, rsi
    rax = v20130;

    // 0x1811cd356: or rdx, r8
    rdx = v20144;

    // 0x1811cd359: add rax, qword ptr [rbp - 0x68]
    rax = v13692;

    // 0x1811cd369: mov rcx, qword ptr [rbp - 0x220]
    rcx = v14295;

    // 0x1811cd377: mov r8, qword ptr [rbp - 0x118]
    r8 = v9063;

    // 0x1811cd387: mov r9, qword ptr [rbp - 0x248]
    r9 = v9735;

    // 0x1811cd39a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v19409;

    // 0x1811cd3eb: mov rax, qword ptr [rbp - 0x88]
    rax = v18868;

    // 0x1811cd41f: or rcx, r10
    rcx = v20291;

    // 0x1811cd439: mov r13, qword ptr [rbp - 0x218]
    r13 = v14562;

    // 0x1811cd440: mov rsi, qword ptr [rbp - 0x210]
    rsi = v14671;

    // 0x1811cd44e: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v10251;

    // 0x1811cd487: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v8077;

    // 0x1811cd48e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v16344;

    // 0x1811cd499: mov rsi, qword ptr [rbp - 0x150]
    rsi = v16600;

    // 0x1811cd4a5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v16842;

    // 0x1811cd4b1: mov rsi, qword ptr [rbp - 0x130]
    rsi = v17244;

    // 0x1811cd4bd: mov rsi, qword ptr [rbp - 0x140]
    rsi = v17901;

    // 0x1811cd4cc: mov rsi, qword ptr [rbp - 0x180]
    rsi = v17985;

    // 0x1811cd4db: mov rsi, qword ptr [rbp - 0x188]
    rsi = v18004;

    // 0x1811cd4ea: mov rsi, qword ptr [rbp - 0x20]
    rsi = v18459;

    // 0x1811cd4fe: mov rax, qword ptr [rbp - 0x28]
    rax = v20179;

    // 0x1811cd50a: mov rax, qword ptr [rbp - 0x70]
    rax = v20160;

    // 0x1811cd52f: or rcx, r10
    rcx = v20730;

    // 0x1811cd54e: add rdx, qword ptr [rbp - 0x260]
    rdx = v20759;

    // 0x1811cd55f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v15093;

    // 0x1811cd574: add rcx, rsi
    rcx = v20779;

    // 0x1811cd577: imul rcx, qword ptr [rbp - 0x30]
    rcx = v20781;

    // 0x1811cd594: mov r15, qword ptr [rbp - 0xc0]
    r15 = v15395;

    // 0x1811cd59b: imul r14, r15
    r14 = v20805;

    // 0x1811cd5b7: sub rsi, r8
    rsi = v20819;

    // 0x1811cd5c7: mov r10, qword ptr [rbp - 0x40]
    r10 = v15794;

    // 0x1811cd5cb: imul r9, r10
    r9 = v20851;

    // 0x1811cd5cf: mov rdi, qword ptr [rbp - 0x100]
    rdi = v16836;

    // 0x1811cd5d6: or r10, rdi
    r10 = v20859;

    // 0x1811cd5dd: mov r13, qword ptr [rbp - 0x18]
    r13 = v16315;

    // 0x1811cd5e4: imul r10, rdx
    r10 = v20763;

    // 0x1811cd5fd: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v8872;

    // 0x1811cd623: mov r12, rbx
    r12 = v20773;

    // 0x1811cd633: sub r11, rax
    r11 = v20915;

    // 0x1811cd639: imul rdx, r15
    rdx = v20967;

    // 0x1811cd654: add rdx, rax
    rdx = v20975;

    // 0x1811cd664: mov r11, rdi
    r11 = v20865;

    // 0x1811cd66b: add rax, rbx
    rax = v21015;

    // 0x1811cd66e: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v8077;

    // 0x1811cd691: add rax, qword ptr [rbp - 0x268]
    rax = v8992;

    // 0x1811cd6ac: sub rsi, rdx
    rsi = v21075;

    // 0x1811cd6bc: imul r10, r13
    r10 = v21107;

    // 0x1811cd6c6: add rcx, r8
    rcx = v21127;

    // 0x1811cd6cc: add rcx, rdx
    rcx = v21143;

    // 0x1811cd6e6: mov r12, rdi
    r12 = v21037;

    // 0x1811cd6f0: pop rbp
    rbp = v8845;

    // 0x1803f2472: mov rsp, r12
    rsp = v21185;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v20584;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v20597;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v20610;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20623;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8370;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v20636;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20649;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v20662;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20028;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v20894;

    // 0x180018aa3: mov rdi, rdx
    rdi = v21229;

    // 0x180018aa6: mov rsi, rcx
    rsi = v21227;

    // 0x180018ab3: mov r15, rdx
    r15 = v21229;

    // 0x180018ab6: imul r15, rax
    r15 = t277;

    // 0x180018aba: mov rdx, r15
    rdx = v21391;

    // 0x180018abd: shr rdx, 0x20
    rdx = t278;

    // 0x180018ac1: mov rcx, r15
    rcx = v21391;

    // 0x180018ac4: shr rcx, 0x3c
    rcx = t279;

    // 0x180018ac8: shr rdx, cl
    rdx = t280;

    // 0x180018c07: pop rbx
    rbx = v21247;

    // 0x180018c08: pop rdi
    rdi = v21213;

    // 0x180018c09: pop rsi
    rsi = v21255;

    // 0x180018c0a: pop r12
    r12 = v21249;

    // 0x180018c0c: pop r13
    r13 = v21259;

    // 0x180018c0e: pop r14
    r14 = v21239;

    // 0x180018c10: pop r15
    r15 = v21235;

    // 0x180390143: pop rax
    rax = v21387;

    // 0x18039025e: pop rbx
    rbx = v21439;

    // 0x18039025f: pop rax
    rax = v21525;

    // 0x1803901b4: pop rax
    rax = v21652;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x180a2c49c: mov rax, qword ptr [r12]
    rax = v22079;

    // 0x1812273b0: mov rbp, rsp
    rbp = v22211;

    // 0x1812273b3: sub rsp, 0x190
    rsp = 0x7fff001feca0;

    // 0x1812273ba: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v22172;

    // 0x1812273e0: setb r14b
    r14 = t281;

    // 0x1812273fb: mov r11, rsi
    r11 = v22288;

    // 0x1812273fe: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v21454;

    // 0x181227415: mov rcx, rdi
    rcx = v22302;

    // 0x181227432: mov r9, rsi
    r9 = v22292;

    // 0x181227435: mov r10, rsi
    r10 = v22292;

    // 0x181227438: xor r9, r8
    r9 = t282;

    // 0x18122743b: imul r9, r8
    r9 = t283;

    // 0x18122743f: mov rcx, r9
    rcx = v22337;

    // 0x181227442: shr rcx, 0x3c
    rcx = t284;

    // 0x181227446: mov rsi, r9
    rsi = v22337;

    // 0x181227449: shr rsi, 0x20
    rsi = t285;

    // 0x18122744d: shr rsi, cl
    rsi = t286;

    // 0x181227454: mov r13, r11
    r13 = v22290;

    // 0x18122745b: add rax, rdx
    rax = v22294;

    // 0x18122745e: xor rsi, r9
    rsi = t287;

    // 0x18122746b: mov r9, r10
    r9 = v22328;

    // 0x18122746e: mov rbx, r10
    rbx = v22328;

    // 0x181227471: xor r9, rdx
    r9 = t288;

    // 0x181227474: imul r9, rdx
    r9 = t289;

    // 0x181227478: mov rcx, r9
    rcx = v22411;

    // 0x18122747b: shr rcx, 0x3c
    rcx = t290;

    // 0x18122747f: mov r15, r9
    r15 = v22411;

    // 0x181227482: shr r15, 0x20
    r15 = t291;

    // 0x18122748e: shr r15, cl
    r15 = t292;

    // 0x181227495: mov r11, r10
    r11 = v22442;

    // 0x181227498: imul rsi, r8
    rsi = t293;

    // 0x18122749c: xor r15, r9
    r15 = t294;

    // 0x18122749f: imul r15, rdx
    r15 = t295;

    // 0x1812274a3: xor rsi, r15
    rsi = t296;

    // 0x1812274b0: xor r8, rsi
    r8 = t297;

    // 0x1812274bd: mov r9, rbx
    r9 = v22402;

    // 0x1812274c4: xor r9, rsi
    r9 = t298;

    // 0x1812274c7: imul r9, rsi
    r9 = t299;

    // 0x1812274cb: mov rcx, r9
    rcx = v22504;

    // 0x1812274ce: shr rcx, 0x3c
    rcx = t300;

    // 0x1812274d2: mov r10, r9
    r10 = v22504;

    // 0x1812274d5: shr r10, 0x20
    r10 = t301;

    // 0x1812274e0: shr r10, cl
    r10 = t302;

    // 0x1812274e6: xor r10, r9
    r10 = t303;

    // 0x1812274e9: imul r10, rsi
    r10 = t304;

    // 0x1812274ed: xor r10, r15
    r10 = t305;

    // 0x1812274fe: xor rsi, r10
    rsi = t306;

    // 0x181227501: or rsi, r8
    rsi = t307;

    // 0x18122750e: mov r9, rbx
    r9 = v22402;

    // 0x181227511: xor r9, r8
    r9 = t308;

    // 0x181227514: imul r9, r8
    r9 = t309;

    // 0x181227518: mov rcx, r9
    rcx = v22609;

    // 0x18122751b: shr rcx, 0x3c
    rcx = t310;

    // 0x18122751f: mov r10, r9
    r10 = v22609;

    // 0x181227522: shr r10, 0x20
    r10 = t311;

    // 0x181227526: shr r10, cl
    r10 = t312;

    // 0x181227529: xor r10, r9
    r10 = t313;

    // 0x181227533: imul r10, r8
    r10 = t314;

    // 0x181227537: xor r10, r15
    r10 = t315;

    // 0x181227544: xor rcx, r10
    rcx = t316;

    // 0x181227547: or rcx, rsi
    rcx = t317;

    // 0x18122754f: sete cl
    rcx = t318;

    // 0x181227554: mov rsi, rcx
    rsi = v22689;

    // 0x18122756e: or rdx, rsi
    rdx = v22738;

    // 0x18122757b: imul rcx, rdx
    rcx = v22752;

    // 0x18122759d: imul rcx, rdx
    rcx = v22779;

    // 0x1812275ce: mov rcx, qword ptr [r12]
    rcx = v22112;

    // 0x1812275d9: mov rbx, qword ptr [r12 + 8]
    rbx = v21442;

    // 0x1812275de: mov rcx, qword ptr [r12 + 0x38]
    rcx = v21219;

    // 0x1812275e7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v21636;

    // 0x1812275f3: mov rcx, qword ptr [r12 + 0x78]
    rcx = v21406;

    // 0x1812275ff: mov rcx, qword ptr [r12 + 0x80]
    rcx = v21413;

    // 0x18122760e: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v21457;

    // 0x18122761d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v21241;

    // 0x18122762c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v21649;

    // 0x181227638: mov rcx, qword ptr [r12 + 0x120]
    rcx = v21445;

    // 0x181227647: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21813;

    // 0x181227656: mov rcx, qword ptr [r12 + 0x198]
    rcx = v22131;

    // 0x181227665: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v22144;

    // 0x181227693: mov rax, rdx
    rax = v22985;

    // 0x181227696: mov r11, rdx
    r11 = v22985;

    // 0x1812276af: mov rax, rdx
    rax = v23053;

    // 0x1812276b6: or rsi, rax
    rsi = v23007;

    // 0x1812276b9: mov r8, r11
    r8 = v23016;

    // 0x1812276eb: mov r8, r11
    r8 = v23016;

    // 0x1812276ee: xor r8, rdx
    r8 = v23127;

    // 0x1812276f5: mov rcx, r8
    rcx = v23138;

    // 0x1812276fc: mov r13, r8
    r13 = v23138;

    // 0x181227706: or rsi, rax
    rsi = v23120;

    // 0x18122770c: imul r13, rdx
    r13 = 0xad30a451349a5304;

    // 0x18122771a: mov rdx, r11
    rdx = v23016;

    // 0x18122771d: xor rdx, rax
    rdx = v23185;

    // 0x181227724: mov rcx, rdx
    rcx = v23196;

    // 0x18122772b: mov r8, rdx
    r8 = v23196;

    // 0x181227756: mov r8, r11
    r8 = v23016;

    // 0x181227759: xor r8, rdx
    r8 = v23252;

    // 0x181227760: mov rcx, r8
    rcx = v23263;

    // 0x181227767: mov r9, r8
    r9 = v23263;

    // 0x18122776e: shr r9, cl
    r9 = v23278;

    // 0x18122778a: or rcx, rax
    rcx = v23245;

    // 0x18122779a: mov r8, r11
    r8 = v23016;

    // 0x18122779d: xor r8, rax
    r8 = v23335;

    // 0x1812277a4: mov rcx, r8
    rcx = v23346;

    // 0x1812277ab: mov r9, r8
    r9 = v23346;

    // 0x1812277d1: mov r10, rcx
    r10 = v23410;

    // 0x1812277de: mov r9, r11
    r9 = v23016;

    // 0x1812277e1: xor r9, r8
    r9 = v23414;

    // 0x1812277e8: mov rcx, r9
    rcx = v23425;

    // 0x1812277ef: mov rax, r9
    rax = v23425;

    // 0x1812277fc: mov r15, r10
    r15 = v23454;

    // 0x181227814: mov r8, r11
    r8 = v23016;

    // 0x181227817: xor r8, rdx
    r8 = v23485;

    // 0x18122781e: mov rcx, r8
    rcx = v23496;

    // 0x181227825: mov r9, r8
    r9 = v23496;

    // 0x181227843: mov r14, r11
    r14 = v23016;

    // 0x181227846: xor r14, r10
    r14 = v23543;

    // 0x18122784d: mov rcx, r14
    rcx = v23554;

    // 0x181227854: mov rdx, r14
    rdx = v23554;

    // 0x18122785b: shr rdx, cl
    rdx = v23569;

    // 0x18122786b: mov r8, rcx
    r8 = v23585;

    // 0x181227882: mov r10, r11
    r10 = v23016;

    // 0x181227889: xor r10, r9
    r10 = v23613;

    // 0x181227890: mov rcx, r10
    rcx = v23635;

    // 0x181227897: mov r14, r10
    r14 = v23635;

    // 0x1812278cf: imul r9, r15
    r9 = v23702;

    // 0x1812278f0: mov r14, r11
    r14 = v23016;

    // 0x1812278f3: xor r14, r10
    r14 = v23750;

    // 0x1812278fa: mov rcx, r14
    rcx = v23761;

    // 0x181227901: mov r15, r14
    r15 = v23761;

    // 0x181227926: mov r9, qword ptr [rdi + rax]
    r9 = v18004;

    // 0x181227943: mov eax, r9d
    rax = t319;

    // 0x18122794b: and eax, edi
    rax = t320;

    // 0x18122794d: mov r8, rbx
    r8 = v22838;

    // 0x181227960: mov r11d, r9d
    r11 = t321;

    // 0x181227963: sub r11d, r8d
    r11 = t322;

    // 0x181227966: and r11d, edi
    r11 = t323;

    // 0x181227969: mov rcx, r9
    rcx = v23820;

    // 0x18122796c: mov r15, r9
    r15 = v23820;

    // 0x181227976: shr rcx, 0x19
    rcx = t324;

    // 0x18122797a: mov edx, ecx
    rdx = t325;

    // 0x18122797c: mov rbx, rcx
    rbx = v23935;

    // 0x181227986: and edx, edi
    rdx = t326;

    // 0x181227988: mov r9, r8
    r9 = v23872;

    // 0x1812279ad: seta cl
    rcx = t327;

    // 0x1812279bf: mov r9d, ecx
    r9 = t328;

    // 0x1812279c2: sub r9d, esi
    r9 = t329;

    // 0x1812279c5: lea r10d, [r9 + rbx]
    r10 = t330;

    // 0x1812279c9: mov r14d, r10d
    r14 = t330;

    // 0x1812279cc: shl r10, 0x19
    r10 = t331;

    // 0x1812279d0: or r11, r10
    r11 = t332;

    // 0x1812279d5: and r14d, edi
    r14 = t333;

    // 0x1812279d8: mov rdi, r15
    rdi = v23922;

    // 0x1812279db: shr rdi, 0x32
    rdi = t334;

    // 0x1812279e6: shr r8, 0x32
    r8 = 0x35c6;

    // 0x1812279f7: seta r10b
    r10 = t335;

    // 0x181227a04: sete dl
    rdx = t336;

    // 0x181227a07: and edx, ecx
    rdx = t337;

    // 0x181227a09: or edx, r10d
    rdx = t338;

    // 0x181227a24: add r9d, r8d
    r9 = 0x35c7;

    // 0x181227a27: mov eax, edi
    rax = t339;

    // 0x181227a29: sub eax, r9d
    rax = t340;

    // 0x181227a2c: add eax, edx
    rax = t341;

    // 0x181227a2e: shl rax, 0x32
    rax = t342;

    // 0x181227a3c: and r11, rcx
    r11 = t343;

    // 0x181227a3f: or r11, rax
    r11 = t344;

    // 0x181227a42: movabs rax, 0xe526d6cc759ab98f
    rax = 0xe526d6cc759ab98f;

    // 0x181227a4c: mov rsi, r11
    rsi = v24266;

    // 0x181227a4f: xor rsi, rax
    rsi = t345;

    // 0x181227a52: imul rsi, rax
    rsi = t346;

    // 0x181227a56: mov rcx, rsi
    rcx = v24284;

    // 0x181227a59: shr rcx, 0x3c
    rcx = t347;

    // 0x181227a5d: mov rdx, rsi
    rdx = v24284;

    // 0x181227a60: shr rdx, 0x20
    rdx = t348;

    // 0x181227a64: shr rdx, cl
    rdx = t349;

    // 0x181227a67: xor rdx, rsi
    rdx = t350;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t358;
    *(uint8_t*)0x7fff001fee7e = t359;
    *(uint8_t*)0x7fff001fee7d = t360;
    *(uint8_t*)0x7fff001fee7c = t361;
    *(uint8_t*)0x7fff001fee7b = t362;
    *(uint8_t*)0x7fff001fee7a = t363;
    *(uint8_t*)0x7fff001fee79 = t364;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t372;
    *(uint8_t*)0x7fff001feebe = t373;
    *(uint8_t*)0x7fff001feebd = t374;
    *(uint8_t*)0x7fff001feebc = t375;
    *(uint8_t*)0x7fff001feebb = t376;
    *(uint8_t*)0x7fff001feeba = t377;
    *(uint8_t*)0x7fff001feeb9 = t378;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t379;
    *(uint8_t*)0x7fff001feec6 = t380;
    *(uint8_t*)0x7fff001feec5 = t381;
    *(uint8_t*)0x7fff001feec4 = t382;
    *(uint8_t*)0x7fff001feec3 = t383;
    *(uint8_t*)0x7fff001feec2 = t384;
    *(uint8_t*)0x7fff001feec1 = t385;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t386;
    *(uint8_t*)0x7fff001feee6 = t387;
    *(uint8_t*)0x7fff001feee5 = t388;
    *(uint8_t*)0x7fff001feee4 = t389;
    *(uint8_t*)0x7fff001feee3 = t390;
    *(uint8_t*)0x7fff001feee2 = t391;
    *(uint8_t*)0x7fff001feee1 = t392;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t393;
    *(uint8_t*)0x7fff001feefe = t394;
    *(uint8_t*)0x7fff001feefd = t395;
    *(uint8_t*)0x7fff001feefc = t396;
    *(uint8_t*)0x7fff001feefb = t397;
    *(uint8_t*)0x7fff001feefa = t398;
    *(uint8_t*)0x7fff001feef9 = t399;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t400;
    *(uint8_t*)0x7fff001fef0e = t401;
    *(uint8_t*)0x7fff001fef0d = t402;
    *(uint8_t*)0x7fff001fef0c = t403;
    *(uint8_t*)0x7fff001fef0b = t404;
    *(uint8_t*)0x7fff001fef0a = t405;
    *(uint8_t*)0x7fff001fef09 = t406;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t407;
    *(uint8_t*)0x7fff001fef36 = t408;
    *(uint8_t*)0x7fff001fef35 = t409;
    *(uint8_t*)0x7fff001fef34 = t410;
    *(uint8_t*)0x7fff001fef33 = t411;
    *(uint8_t*)0x7fff001fef32 = t412;
    *(uint8_t*)0x7fff001fef31 = t413;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t421;
    *(uint8_t*)0x7fff001fef7e = t422;
    *(uint8_t*)0x7fff001fef7d = t423;
    *(uint8_t*)0x7fff001fef7c = t424;
    *(uint8_t*)0x7fff001fef7b = t425;
    *(uint8_t*)0x7fff001fef7a = t426;
    *(uint8_t*)0x7fff001fef79 = t427;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1804002bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181472a3b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181472a49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181472a5e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1809e11db: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809e11f6: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1809e1202: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x1809e1217: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t435;
    *(uint8_t*)0x7fff001fed2e = t436;
    *(uint8_t*)0x7fff001fed2d = t437;
    *(uint8_t*)0x7fff001fed2c = t438;
    *(uint8_t*)0x7fff001fed2b = t439;
    *(uint8_t*)0x7fff001fed2a = t440;
    *(uint8_t*)0x7fff001fed29 = t441;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1809e1238: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe111f52e358cf222;

    // 0x1809e1242: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x1809e124e: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v2893;

    // 0x1809e1262: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffc13eeb3083cdbc;

    // 0x1809e1269: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2923;

    // 0x1809e1277: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffc13eeb3083cdbb;

    // 0x1809e12be: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2998;

    // 0x1809e131b: mov dword ptr [rbp - 0xb0], ebx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1809e132b: mov edx, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x1809e1334: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3179;

    // 0x1809e133c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v3192;

    // 0x1809e1382: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e138d: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e1399: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xaa33;

    // 0x1809e13c0: cmp sil, 5
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809e13d2: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3450;

    // 0x1809e13dd: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x27a92;

    // 0x1809e1445: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t450;
    *(uint8_t*)0x7fff001fedd6 = t451;
    *(uint8_t*)0x7fff001fedd5 = t452;
    *(uint8_t*)0x7fff001fedd4 = t453;
    *(uint8_t*)0x7fff001fedd3 = t454;
    *(uint8_t*)0x7fff001fedd2 = t455;
    *(uint8_t*)0x7fff001fedd1 = t456;
    *(uint64_t*)0x7fff001fedd0 = v2839;

    // 0x1809e147e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t457;
    *(uint8_t*)0x7fff001fed76 = t458;
    *(uint8_t*)0x7fff001fed75 = t459;
    *(uint8_t*)0x7fff001fed74 = t460;
    *(uint8_t*)0x7fff001fed73 = t461;
    *(uint8_t*)0x7fff001fed72 = t462;
    *(uint8_t*)0x7fff001fed71 = t463;
    *(uint64_t*)0x7fff001fed70 = v3582;

    // 0x1809e153c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3887;

    // 0x1809e1558: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3918;

    // 0x1809e1569: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3746;

    // 0x1809e158f: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3802;

    // 0x1809e15c8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x1809e15e3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4091;

    // 0x1809e1660: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t464;
    *(uint8_t*)0x7fff001fed66 = t465;
    *(uint8_t*)0x7fff001fed65 = t466;
    *(uint8_t*)0x7fff001fed64 = t467;
    *(uint8_t*)0x7fff001fed63 = t468;
    *(uint8_t*)0x7fff001fed62 = t469;
    *(uint8_t*)0x7fff001fed61 = t470;
    *(uint64_t*)0x7fff001fed60 = v4109;

    // 0x1809e168c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t471;
    *(uint8_t*)0x7fff001fed6e = t472;
    *(uint8_t*)0x7fff001fed6d = t473;
    *(uint8_t*)0x7fff001fed6c = t474;
    *(uint8_t*)0x7fff001fed6b = t475;
    *(uint8_t*)0x7fff001fed6a = t476;
    *(uint8_t*)0x7fff001fed69 = t477;
    *(uint64_t*)0x7fff001fed68 = v4209;

    // 0x1809e16ed: cmp r11, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x1809e1701: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v4419;

    // 0x1809e170b: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4437;

    // 0x1809e1715: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v4450;

    // 0x1809e1723: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t479;
    *(uint8_t*)0x7fff001fed1e = t480;
    *(uint8_t*)0x7fff001fed1d = t481;
    *(uint8_t*)0x7fff001fed1c = t482;
    *(uint8_t*)0x7fff001fed1b = t483;
    *(uint8_t*)0x7fff001fed1a = t484;
    *(uint8_t*)0x7fff001fed19 = t485;
    *(uint64_t*)0x7fff001fed18 = v4468;

    // 0x1809e1734: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t486;
    *(uint8_t*)0x7fff001fed26 = t487;
    *(uint8_t*)0x7fff001fed25 = t488;
    *(uint8_t*)0x7fff001fed24 = t489;
    *(uint8_t*)0x7fff001fed23 = t490;
    *(uint8_t*)0x7fff001fed22 = t491;
    *(uint8_t*)0x7fff001fed21 = t492;
    *(uint64_t*)0x7fff001fed20 = v4483;

    // 0x1809e1756: movzx esi, bl
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x1809e1759: and esi, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1809e1779: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v3900;

    // 0x1809e1788: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4590;

    // 0x1809e1793: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4605;

    // 0x1809e179e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t496;
    *(uint8_t*)0x7fff001fecfe = t497;
    *(uint8_t*)0x7fff001fecfd = t498;
    *(uint8_t*)0x7fff001fecfc = t499;
    *(uint8_t*)0x7fff001fecfb = t500;
    *(uint8_t*)0x7fff001fecfa = t501;
    *(uint8_t*)0x7fff001fecf9 = t502;
    *(uint64_t*)0x7fff001fecf8 = v4618;

    // 0x1809e17a9: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4631;

    // 0x1809e17b4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t503;
    *(uint8_t*)0x7fff001fede6 = t504;
    *(uint8_t*)0x7fff001fede5 = t505;
    *(uint8_t*)0x7fff001fede4 = t506;
    *(uint8_t*)0x7fff001fede3 = t507;
    *(uint8_t*)0x7fff001fede2 = t508;
    *(uint8_t*)0x7fff001fede1 = t509;
    *(uint64_t*)0x7fff001fede0 = v4644;

    // 0x1809e17bf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t510;
    *(uint8_t*)0x7fff001fed36 = t511;
    *(uint8_t*)0x7fff001fed35 = t512;
    *(uint8_t*)0x7fff001fed34 = t513;
    *(uint8_t*)0x7fff001fed33 = t514;
    *(uint8_t*)0x7fff001fed32 = t515;
    *(uint8_t*)0x7fff001fed31 = t516;
    *(uint64_t*)0x7fff001fed30 = v4657;

    // 0x1809e17cd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t517;
    *(uint8_t*)0x7fff001fed8e = t518;
    *(uint8_t*)0x7fff001fed8d = t519;
    *(uint8_t*)0x7fff001fed8c = t520;
    *(uint8_t*)0x7fff001fed8b = t521;
    *(uint8_t*)0x7fff001fed8a = t522;
    *(uint8_t*)0x7fff001fed89 = t523;
    *(uint64_t*)0x7fff001fed88 = v4670;

    // 0x1809e17db: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4683;

    // 0x1809e1813: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4723;

    // 0x1809e1829: test r15, r15
    *(bytes<0>*)<sym> = v3693;

    // 0x1809e1833: and r11d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1809e1836: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v4779;

    // 0x1809e188f: mov r9d, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x1809e1892: xor r9d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1809e18b7: and eax, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1809e18bf: and r14d, edx
    *(bytes<0>*)<sym> = t535;

    // 0x1809e18d0: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1809e18e5: shr eax, 0xd
    *(bytes<0>*)<sym> = t536;

    // 0x1809e1914: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5041;

    // 0x1809e1921: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t537;
    *(uint8_t*)0x7fff001fed96 = t538;
    *(uint8_t*)0x7fff001fed95 = t539;
    *(uint8_t*)0x7fff001fed94 = t540;
    *(uint8_t*)0x7fff001fed93 = t541;
    *(uint8_t*)0x7fff001fed92 = t542;
    *(uint8_t*)0x7fff001fed91 = t543;
    *(uint64_t*)0x7fff001fed90 = v5068;

    // 0x1809e192d: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t544;
    *(uint8_t*)0x7fff001fee0e = t545;
    *(uint8_t*)0x7fff001fee0d = t546;
    *(uint8_t*)0x7fff001fee0c = t547;
    *(uint8_t*)0x7fff001fee0b = t548;
    *(uint8_t*)0x7fff001fee0a = t549;
    *(uint8_t*)0x7fff001fee09 = t550;
    *(uint64_t*)0x7fff001fee08 = v5087;

    // 0x1809e1931: xor r9d, 0x5ccac98f
    *(bytes<0>*)<sym> = t551;

    // 0x1809e1940: add eax, 0x4a950753
    *(bytes<0>*)<sym> = t552;

    // 0x1809e1945: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = t553;
    *(uint8_t*)0x7fff001fedaa = t554;
    *(uint8_t*)0x7fff001feda9 = t555;
    *(uint32_t*)0x7fff001feda8 = v5114;

    // 0x1809e194b: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t556;

    // 0x1809e194f: and eax, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x1809e1952: add eax, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1809e1957: sub r11d, eax
    *(bytes<0>*)<sym> = t559;

    // 0x1809e1988: lea eax, [r9 + 0x4a950753]
    *(bytes<0>*)<sym> = t560;

    // 0x1809e19a7: and edi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1809e19a9: and r13d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1809e19ac: mov dword ptr [rbp - 8], r13d
    *(uint8_t*)0x7fff001fee2b = t563;
    *(uint8_t*)0x7fff001fee2a = t564;
    *(uint8_t*)0x7fff001fee29 = t565;
    *(uint32_t*)0x7fff001fee28 = v5275;

    // 0x1809e19b7: shr eax, 0x12
    *(bytes<0>*)<sym> = t566;

    // 0x1809e19c2: cmp dword ptr [rbp - 0x98], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e19d2: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809e19e6: shr ecx, 0x11
    *(bytes<0>*)<sym> = t567;

    // 0x1809e19e9: cmp edi, r8d
    *(bytes<0>*)<sym> = v5267;

    // 0x1809e19f0: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t568;

    // 0x1809e19f3: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t569;

    // 0x1809e19fe: and r11d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1809e1a04: cmp edx, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x1809e1a0b: cmp edx, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x1809e1a12: add eax, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1809e1a14: sub eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1809e1a16: shl eax, 0x12
    *(bytes<0>*)<sym> = t575;

    // 0x1809e1a19: or eax, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x1809e1a27: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001feccb = t577;
    *(uint8_t*)0x7fff001fecca = t578;
    *(uint8_t*)0x7fff001fecc9 = t579;
    *(uint32_t*)0x7fff001fecc8 = v5498;

    // 0x1809e1a7a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddb = v5511;
    *(uint8_t*)0x7fff001fedda = v5512;
    *(uint8_t*)0x7fff001fedd9 = v5513;
    *(uint64_t*)0x7fff001fedd8 = v5586;

    // 0x1809e1a98: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7c160313e217bd0;

    // 0x1809e1b28: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001feccf = t580;
    *(uint8_t*)0x7fff001fecce = t581;
    *(uint8_t*)0x7fff001feccd = t582;
    *(uint8_t*)0x7fff001feccc = t583;
    *(uint8_t*)0x7fff001feccb = t584;
    *(uint8_t*)0x7fff001fecca = t585;
    *(uint8_t*)0x7fff001fecc9 = t586;
    *(uint64_t*)0x7fff001fecc8 = v5792;

    // 0x1809e1c0c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6055;

    // 0x1809e1c62: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xba14c1d1162783c2;

    // 0x1809e1c72: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6173;

    // 0x1809e1d35: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6401;

    // 0x1809e1d85: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa36f31d1386d5124;

    // 0x1809e1e49: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6733;

    // 0x1809e1e6b: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v6777;

    // 0x1809e1eb9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6863;

    // 0x1809e1f6d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7094;

    // 0x1809e1f82: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7117;

    // 0x1809e1fb1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t587;
    *(uint8_t*)0x7fff001fed86 = t588;
    *(uint8_t*)0x7fff001fed85 = t589;
    *(uint8_t*)0x7fff001fed84 = t590;
    *(uint8_t*)0x7fff001fed83 = t591;
    *(uint8_t*)0x7fff001fed82 = t592;
    *(uint8_t*)0x7fff001fed81 = t593;
    *(uint64_t*)0x7fff001fed80 = v7168;

    // 0x1809e1fdf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7201;

    // 0x1809e1ff9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t594;
    *(uint8_t*)0x7fff001fed2e = t595;
    *(uint8_t*)0x7fff001fed2d = t596;
    *(uint8_t*)0x7fff001fed2c = t597;
    *(uint8_t*)0x7fff001fed2b = t598;
    *(uint8_t*)0x7fff001fed2a = t599;
    *(uint8_t*)0x7fff001fed29 = t600;
    *(uint64_t*)0x7fff001fed28 = v7242;

    // 0x1809e2011: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7271;

    // 0x1809e2021: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v7297;

    // 0x1809e2033: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v7323;

    // 0x1809e203e: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v7338;

    // 0x1809e205f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7379;

    // 0x1809e2083: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v7412;

    // 0x1809e20a1: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v7145;

    // 0x1809e20a8: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7445;

    // 0x1809e20c0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7491;

    // 0x1809e2122: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7581;

    // 0x1809e2139: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t601;
    *(uint8_t*)0x7fff001fed36 = t602;
    *(uint8_t*)0x7fff001fed35 = t603;
    *(uint8_t*)0x7fff001fed34 = t604;
    *(uint8_t*)0x7fff001fed33 = t605;
    *(uint8_t*)0x7fff001fed32 = t606;
    *(uint8_t*)0x7fff001fed31 = t607;
    *(uint64_t*)0x7fff001fed30 = v7610;

    // 0x1809e214a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t608;
    *(uint8_t*)0x7fff001feda6 = t609;
    *(uint8_t*)0x7fff001feda5 = t610;
    *(uint8_t*)0x7fff001feda4 = t611;
    *(uint8_t*)0x7fff001feda3 = t612;
    *(uint8_t*)0x7fff001feda2 = t613;
    *(uint8_t*)0x7fff001feda1 = t614;
    *(uint64_t*)0x7fff001feda0 = v7633;

    // 0x1809e2160: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7666;

    // 0x1809e2167: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t615;
    *(uint8_t*)0x7fff001fed06 = t616;
    *(uint8_t*)0x7fff001fed05 = t617;
    *(uint8_t*)0x7fff001fed04 = t618;
    *(uint8_t*)0x7fff001fed03 = t619;
    *(uint8_t*)0x7fff001fed02 = t620;
    *(uint8_t*)0x7fff001fed01 = t621;
    *(uint64_t*)0x7fff001fed00 = v7681;

    // 0x1809e2181: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v7718;

    // 0x1809e21a3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t629;
    *(uint8_t*)0x7fff001fede6 = t630;
    *(uint8_t*)0x7fff001fede5 = t631;
    *(uint8_t*)0x7fff001fede4 = t632;
    *(uint8_t*)0x7fff001fede3 = t633;
    *(uint8_t*)0x7fff001fede2 = t634;
    *(uint8_t*)0x7fff001fede1 = t635;
    *(uint64_t*)0x7fff001fede0 = v7759;

    // 0x1809e21eb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7837;

    // 0x1809e21f3: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v7852;

    // 0x1809e220f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7877;

    // 0x1809e2228: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7910;

    // 0x1809e2240: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7943;

    // 0x1809e22a3: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v8079;

    // 0x1809e22a7: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t636;
    *(uint8_t*)0x7fff001fee7e = t637;
    *(uint8_t*)0x7fff001fee7d = t638;
    *(uint8_t*)0x7fff001fee7c = t639;
    *(uint8_t*)0x7fff001fee7b = t640;
    *(uint8_t*)0x7fff001fee7a = t641;
    *(uint8_t*)0x7fff001fee79 = t642;
    *(uint64_t*)0x7fff001fee78 = v8069;

    // 0x1809e22c9: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t643;
    *(uint8_t*)0x7fff001feebe = t644;
    *(uint8_t*)0x7fff001feebd = t645;
    *(uint8_t*)0x7fff001feebc = t646;
    *(uint8_t*)0x7fff001feebb = t647;
    *(uint8_t*)0x7fff001feeba = t648;
    *(uint8_t*)0x7fff001feeb9 = t649;
    *(uint64_t*)0x7fff001feeb8 = v8151;

    // 0x1809e2331: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t650;
    *(uint8_t*)0x7fff001feec6 = t651;
    *(uint8_t*)0x7fff001feec5 = t652;
    *(uint8_t*)0x7fff001feec4 = t653;
    *(uint8_t*)0x7fff001feec3 = t654;
    *(uint8_t*)0x7fff001feec2 = t655;
    *(uint8_t*)0x7fff001feec1 = t656;
    *(uint64_t*)0x7fff001feec0 = v8280;

    // 0x1809e2379: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t657;
    *(uint8_t*)0x7fff001feee6 = t658;
    *(uint8_t*)0x7fff001feee5 = t659;
    *(uint8_t*)0x7fff001feee4 = t660;
    *(uint8_t*)0x7fff001feee3 = t661;
    *(uint8_t*)0x7fff001feee2 = t662;
    *(uint8_t*)0x7fff001feee1 = t663;
    *(uint64_t*)0x7fff001feee0 = v8370;

    // 0x1809e23b1: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t664;
    *(uint8_t*)0x7fff001fef0e = t665;
    *(uint8_t*)0x7fff001fef0d = t666;
    *(uint8_t*)0x7fff001fef0c = t667;
    *(uint8_t*)0x7fff001fef0b = t668;
    *(uint8_t*)0x7fff001fef0a = t669;
    *(uint8_t*)0x7fff001fef09 = t670;
    *(uint64_t*)0x7fff001fef08 = v8441;

    // 0x1809e23e5: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v8506;

    // 0x1809e2419: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8579;

    // 0x1809e2428: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8598;

    // 0x1809e2464: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8659;

    // 0x1809e247d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8688;

    // 0x1809e248f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8707;

    // 0x1809e249b: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8720;

    // 0x1811cb16a: push rbp
    *(uint8_t*)0x7fff001fee37 = t671;
    *(uint8_t*)0x7fff001fee36 = t672;
    *(uint8_t*)0x7fff001fee35 = t673;
    *(uint8_t*)0x7fff001fee34 = t674;
    *(uint8_t*)0x7fff001fee33 = t675;
    *(uint8_t*)0x7fff001fee32 = t676;
    *(uint8_t*)0x7fff001fee31 = t677;
    *(uint64_t*)0x7fff001fee30 = v8845;

    // 0x1811cb179: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x89;
    *(uint8_t*)0x7fff001fec4e = 0xb8;
    *(uint8_t*)0x7fff001fec4d = 0xb7;
    *(uint8_t*)0x7fff001fec4c = 0xf;
    *(uint8_t*)0x7fff001fec4b = 0x93;
    *(uint8_t*)0x7fff001fec4a = 0xf7;
    *(uint8_t*)0x7fff001fec49 = 0x35;
    *(uint64_t*)0x7fff001fec48 = v8872;

    // 0x1811cb185: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t678;
    *(uint8_t*)0x7fff001fed8e = t679;
    *(uint8_t*)0x7fff001fed8d = t680;
    *(uint8_t*)0x7fff001fed8c = t681;
    *(uint8_t*)0x7fff001fed8b = t682;
    *(uint8_t*)0x7fff001fed8a = t683;
    *(uint8_t*)0x7fff001fed89 = t684;
    *(uint64_t*)0x7fff001fed88 = v8885;

    // 0x1811cb191: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t685;
    *(uint8_t*)0x7fff001fecbe = t686;
    *(uint8_t*)0x7fff001fecbd = t687;
    *(uint8_t*)0x7fff001fecbc = t688;
    *(uint8_t*)0x7fff001fecbb = t689;
    *(uint8_t*)0x7fff001fecba = t690;
    *(uint8_t*)0x7fff001fecb9 = t691;
    *(uint64_t*)0x7fff001fecb8 = v8898;

    // 0x1811cb1aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51104affbff29a87;

    // 0x1811cb1be: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe739ee7f6ade96d;

    // 0x1811cb1d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe739ee7f6ade96e;

    // 0x1811cb1da: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v8958;

    // 0x1811cb1ed: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51104affbff29a88;

    // 0x1811cb1fb: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x7f;
    *(uint8_t*)0x7fff001febca = 0xff;
    *(uint8_t*)0x7fff001febc9 = 0xb6;
    *(uint64_t*)0x7fff001febc8 = v8992;

    // 0x1811cb231: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t692;
    *(uint8_t*)0x7fff001fed3e = t693;
    *(uint8_t*)0x7fff001fed3d = t694;
    *(uint8_t*)0x7fff001fed3c = t695;
    *(uint8_t*)0x7fff001fed3b = t696;
    *(uint8_t*)0x7fff001fed3a = t697;
    *(uint8_t*)0x7fff001fed39 = t698;
    *(uint64_t*)0x7fff001fed38 = v9038;

    // 0x1811cb247: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t699;
    *(uint8_t*)0x7fff001fed1e = t700;
    *(uint8_t*)0x7fff001fed1d = t701;
    *(uint8_t*)0x7fff001fed1c = t702;
    *(uint8_t*)0x7fff001fed1b = t703;
    *(uint8_t*)0x7fff001fed1a = t704;
    *(uint8_t*)0x7fff001fed19 = t705;
    *(uint64_t*)0x7fff001fed18 = v9063;

    // 0x1811cb256: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t706;
    *(uint8_t*)0x7fff001fecb6 = t707;
    *(uint8_t*)0x7fff001fecb5 = t708;
    *(uint8_t*)0x7fff001fecb4 = t709;
    *(uint8_t*)0x7fff001fecb3 = t710;
    *(uint8_t*)0x7fff001fecb2 = t711;
    *(uint8_t*)0x7fff001fecb1 = t712;
    *(uint64_t*)0x7fff001fecb0 = v9076;

    // 0x1811cb26d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t713;
    *(uint8_t*)0x7fff001fecae = t714;
    *(uint8_t*)0x7fff001fecad = t715;
    *(uint8_t*)0x7fff001fecac = t716;
    *(uint8_t*)0x7fff001fecab = t717;
    *(uint8_t*)0x7fff001fecaa = t718;
    *(uint8_t*)0x7fff001feca9 = t719;
    *(uint64_t*)0x7fff001feca8 = v9091;

    // 0x1811cb27c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9104;

    // 0x1811cb288: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9117;

    // 0x1811cb294: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9130;

    // 0x1811cb2a3: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9143;

    // 0x1811cb2b2: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v9156;

    // 0x1811cb32a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v9253;

    // 0x1811cb355: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v9305;

    // 0x1811cb383: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v9357;

    // 0x1811cb3b1: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v9409;

    // 0x1811cb3ee: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9477;

    // 0x1811cb40c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9507;

    // 0x1811cb41d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v9437;

    // 0x1811cb438: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9089;

    // 0x1811cb442: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v9589;

    // 0x1811cb453: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v8911;

    // 0x1811cb471: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8990;

    // 0x1811cb47b: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v9673;

    // 0x1811cb48b: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v9218;

    // 0x1811cb4b1: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t720;
    *(uint8_t*)0x7fff001fedfe = t721;
    *(uint8_t*)0x7fff001fedfd = t722;
    *(uint8_t*)0x7fff001fedfc = t723;
    *(uint8_t*)0x7fff001fedfb = t724;
    *(uint8_t*)0x7fff001fedfa = t725;
    *(uint8_t*)0x7fff001fedf9 = t726;
    *(uint64_t*)0x7fff001fedf8 = v9745;

    // 0x1811cb4b9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v9764;

    // 0x1811cb4cf: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v8077;

    // 0x1811cb4de: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v9714;

    // 0x1811cb4fc: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9735;

    // 0x1811cb549: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb560: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb569: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb57c: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v10065;

    // 0x1811cb597: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb5c4: mov dword ptr [rbp - 0xb8], r11d
    *(uint32_t*)0x7fff001fed78 = 0x380;

    // 0x1811cb5f5: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10231;

    // 0x1811cb603: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10251;

    // 0x1811cb610: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb61a: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb630: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb637: test dword ptr [rbp - 0x108], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb64b: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb675: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10372;

    // 0x1811cb68d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10389;

    // 0x1811cb6a8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10406;

    // 0x1811cb6bc: mov qword ptr [r13 + r15], rax
    *(uint8_t*)0x7fff001fec77 = 0x8;
    *(uint8_t*)0x7fff001fec76 = 0xd8;
    *(uint8_t*)0x7fff001fec75 = 0xe0;
    *(uint8_t*)0x7fff001fec74 = 0xec;
    *(uint64_t*)0x7fff001fec70 = v10423;

    // 0x1811cb6c5: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb6df: cmp word ptr [rbp - 0xb8], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb714: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0xe02b3a;

    // 0x1811cb748: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10638;

    // 0x1811cb785: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0xe5;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0x68;
    *(uint8_t*)0x7fff001fed5b = 0xd5;
    *(uint8_t*)0x7fff001fed5a = 0x59;
    *(uint8_t*)0x7fff001fed59 = 0x15;
    *(uint64_t*)0x7fff001fed58 = v10687;

    // 0x1811cb7e8: cmp di, dx
    *(bytes<0>*)<sym> = 0xea2b;

    // 0x1811cb7f1: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb811: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x1564;

    // 0x1811cb814: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xefda;

    // 0x1811cb831: cmp si, ax
    *(bytes<0>*)<sym> = 0x3460;

    // 0x1811cb847: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x36c5a;

    // 0x1811cb855: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v10695;

    // 0x1811cb878: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v11080;

    // 0x1811cb883: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v11098;

    // 0x1811cb8ae: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xea9c;

    // 0x1811cb8b9: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x1564;

    // 0x1811cb8d0: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8dc: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8fe: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x1db7;

    // 0x1811cb924: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x1db7;

    // 0x1811cb938: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0xf93f;

    // 0x1811cb9aa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v11482;

    // 0x1811cba2d: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba3d: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1811cba45: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba4f: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v11727;

    // 0x1811cba59: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba66: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1811cba73: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11790;

    // 0x1811cba84: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1811cba91: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbab5: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x3730;

    // 0x1811cbad5: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11945;

    // 0x1811cbaed: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbaf8: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb09: cmp word ptr [rbp - 0x58], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb15: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb31: test dword ptr [rbp - 0x60], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb49: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb6b: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb77: cmp word ptr [rbp - 0x90], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc22: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc2b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc64: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v12531;

    // 0x1811cbc6b: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc79: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc83: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc8f: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbcc4: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fec73 = 0xf5;
    *(uint8_t*)0x7fff001fec72 = 0x2a;
    *(uint8_t*)0x7fff001fec71 = 0x6;
    *(uint32_t*)0x7fff001fec70 = 0xf52a0684;

    // 0x1811cbce7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12700;

    // 0x1811cbd2c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12786;

    // 0x1811cbd76: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v12839;

    // 0x1811cbd8b: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbd95: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbdcc: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbdd6: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbded: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbe85: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbe8c: mov dword ptr [rbp - 0x1ac], esi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x1811cbe9f: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v13153;

    // 0x1811cbec8: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v13269;

    // 0x1811cbedc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbee6: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v13394;

    // 0x1811cbf2b: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbf32: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x1;
    *(uint32_t*)0x7fff001fec88 = 0x1;

    // 0x1811cbf96: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v13588;

    // 0x1811cbfb5: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v13631;

    // 0x1811cbfc0: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v13646;

    // 0x1811cbfd7: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0xb3;
    *(uint8_t*)0x7fff001fec06 = 0xdb;
    *(uint8_t*)0x7fff001fec05 = 0xd4;
    *(uint8_t*)0x7fff001fec04 = 0xfb;
    *(uint8_t*)0x7fff001fec03 = 0xf2;
    *(uint8_t*)0x7fff001fec02 = 0x95;
    *(uint8_t*)0x7fff001fec01 = 0x1b;
    *(uint64_t*)0x7fff001fec00 = v13665;

    // 0x1811cbfed: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v13692;

    // 0x1811cbff5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13711;

    // 0x1811cc056: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v13820;

    // 0x1811cc074: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v13611;

    // 0x1811cc154: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v14099;

    // 0x1811cc19d: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v14181;

    // 0x1811cc1af: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v14203;

    // 0x1811cc1c3: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v14220;

    // 0x1811cc1d7: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v14240;

    // 0x1811cc1df: mov qword ptr [rbp - 0x200], r13
    *(uint8_t*)0x7fff001fec37 = 0xff;
    *(uint8_t*)0x7fff001fec36 = 0xff;
    *(uint8_t*)0x7fff001fec35 = 0xff;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xff;
    *(uint64_t*)0x7fff001fec30 = v14259;

    // 0x1811cc1f9: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0xff;
    *(uint8_t*)0x7fff001fec16 = 0xff;
    *(uint8_t*)0x7fff001fec15 = 0xff;
    *(uint8_t*)0x7fff001fec14 = 0xff;
    *(uint8_t*)0x7fff001fec13 = 0xff;
    *(uint8_t*)0x7fff001fec12 = 0xff;
    *(uint8_t*)0x7fff001fec11 = 0xff;
    *(uint64_t*)0x7fff001fec10 = v14295;

    // 0x1811cc262: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v14410;

    // 0x1811cc2dc: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0xbf;
    *(uint8_t*)0x7fff001fec1e = 0x32;
    *(uint8_t*)0x7fff001fec1d = 0x97;
    *(uint8_t*)0x7fff001fec1c = 0xa2;
    *(uint8_t*)0x7fff001fec1b = 0x2a;
    *(uint8_t*)0x7fff001fec1a = 0x8;
    *(uint8_t*)0x7fff001fec19 = 0xa7;
    *(uint64_t*)0x7fff001fec18 = v14562;

    // 0x1811cc33e: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v14671;

    // 0x1811cc41f: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x54;
    *(uint8_t*)0x7fff001fec0e = 0x68;
    *(uint8_t*)0x7fff001fec0d = 0x1b;
    *(uint8_t*)0x7fff001fec0c = 0xc;
    *(uint8_t*)0x7fff001fec0b = 0x43;
    *(uint8_t*)0x7fff001fec0a = 0xf2;
    *(uint8_t*)0x7fff001fec09 = 0x8f;
    *(uint64_t*)0x7fff001fec08 = v14930;

    // 0x1811cc478: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf84453028ad82a4c;

    // 0x1811cc4ab: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15093;

    // 0x1811cc4bf: mov qword ptr [rbp - 0x208], r14
    *(uint8_t*)0x7fff001fec2f = 0x96;
    *(uint8_t*)0x7fff001fec2e = 0x76;
    *(uint8_t*)0x7fff001fec2d = 0x1e;
    *(uint8_t*)0x7fff001fec2c = 0x91;
    *(uint8_t*)0x7fff001fec2b = 0xe3;
    *(uint8_t*)0x7fff001fec2a = 0xfb;
    *(uint8_t*)0x7fff001fec29 = 0x12;
    *(uint64_t*)0x7fff001fec28 = v15122;

    // 0x1811cc4d3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15150;

    // 0x1811cc5a5: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v15395;

    // 0x1811cc5f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaab1b5b11feaafaf;

    // 0x1811cc62f: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v15556;

    // 0x1811cc640: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xe5;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x6a;
    *(uint8_t*)0x7fff001fed14 = 0x1e;
    *(uint64_t*)0x7fff001fed10 = v15182;

    // 0x1811cc64d: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v15413;

    // 0x1811cc6ee: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v15794;

    // 0x1811cc705: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa89fa36fef334238;

    // 0x1811cc70c: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v15835;

    // 0x1811cc74f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x90a08f9cf7a24184;

    // 0x1811cc756: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1811cc7a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaffda53924782341;

    // 0x1811cc7b7: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001febb0 = v16023;

    // 0x1811cc7cc: mov dword ptr [rbp - 0x1a0], r11d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1811cc7ff: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint128_t*)0x7fff001febb0 = 0x0;

    // 0x1811cc80e: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001febb0 = v16116;

    // 0x1811cc81c: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v16142;

    // 0x1811cc8c7: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x91;
    *(uint8_t*)0x7fff001fed7e = 0x2e;
    *(uint8_t*)0x7fff001fed7d = 0xd7;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0x48;
    *(uint8_t*)0x7fff001fed7a = 0x43;
    *(uint8_t*)0x7fff001fed79 = 0xe7;
    *(uint64_t*)0x7fff001fed78 = v16344;

    // 0x1811cc95a: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v16507;

    // 0x1811cc967: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v16527;

    // 0x1811cc9a3: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v16600;

    // 0x1811cc9f6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16694;

    // 0x1811cca0e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v16716;

    // 0x1811cca43: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v16315;

    // 0x1811cca4a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16818;

    // 0x1811cca5b: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t727;
    *(uint8_t*)0x7fff001fecbe = t728;
    *(uint8_t*)0x7fff001fecbd = t729;
    *(uint8_t*)0x7fff001fecbc = t730;
    *(uint8_t*)0x7fff001fecbb = t731;
    *(uint8_t*)0x7fff001fecba = t732;
    *(uint8_t*)0x7fff001fecb9 = t733;
    *(uint64_t*)0x7fff001fecb8 = v16842;

    // 0x1811cca96: mov eax, r9d
    *(bytes<0>*)<sym> = t734;

    // 0x1811ccacd: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16836;

    // 0x1811ccb23: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xffffff70;

    // 0x1811ccb49: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccb51: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccb80: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t735;
    *(uint8_t*)0x7fff001fed06 = t736;
    *(uint8_t*)0x7fff001fed05 = t737;
    *(uint8_t*)0x7fff001fed04 = t738;
    *(uint8_t*)0x7fff001fed03 = t739;
    *(uint8_t*)0x7fff001fed02 = t740;
    *(uint8_t*)0x7fff001fed01 = t741;
    *(uint64_t*)0x7fff001fed00 = v17244;

    // 0x1811ccbfd: and ebx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1811ccbff: add ebx, ebx
    *(bytes<0>*)<sym> = t743;

    // 0x1811ccc01: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t744;

    // 0x1811ccc09: sub edx, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x1811ccc1c: and r9d, r8d
    *(bytes<0>*)<sym> = t746;

    // 0x1811ccc2a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v17449;

    // 0x1811ccc37: and eax, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x1811ccc39: and edx, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x1811ccc58: add r10d, r11d
    *(bytes<0>*)<sym> = t749;

    // 0x1811ccc5e: cmp ebx, eax
    *(bytes<0>*)<sym> = t750;

    // 0x1811ccc66: cmp edx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x1811ccc6b: add r10d, r14d
    *(bytes<0>*)<sym> = t752;

    // 0x1811ccc71: and r13d, r15d
    *(bytes<0>*)<sym> = t753;

    // 0x1811ccc74: sub r10d, r9d
    *(bytes<0>*)<sym> = t754;

    // 0x1811ccc77: sub r10d, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x1811ccc7a: and r15d, r10d
    *(bytes<0>*)<sym> = t756;

    // 0x1811ccc92: and ecx, edi
    *(bytes<0>*)<sym> = t757;

    // 0x1811ccca1: cmp r8d, r13d
    *(bytes<0>*)<sym> = t758;

    // 0x1811ccca7: add r11d, r14d
    *(bytes<0>*)<sym> = t759;

    // 0x1811cccad: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t760;

    // 0x1811cccb8: and r8d, r14d
    *(bytes<0>*)<sym> = t761;

    // 0x1811cccbb: or r8d, eax
    *(bytes<0>*)<sym> = t762;

    // 0x1811cccc0: cmp r15d, r13d
    *(bytes<0>*)<sym> = t763;

    // 0x1811cccc6: add r9d, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x1811cccc9: neg r9d
    *(bytes<0>*)<sym> = t765;

    // 0x1811ccccf: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t766;

    // 0x1811cccda: and r11d, ebx
    *(bytes<0>*)<sym> = t767;

    // 0x1811cccdd: or r11d, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1811ccce0: add r11d, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x1811ccce3: add r10d, edi
    *(bytes<0>*)<sym> = t770;

    // 0x1811ccce6: add r10d, r8d
    *(bytes<0>*)<sym> = t771;

    // 0x1811ccce9: sub r10d, r11d
    *(bytes<0>*)<sym> = t772;

    // 0x1811ccd2f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t773;
    *(uint8_t*)0x7fff001fecf6 = t774;
    *(uint8_t*)0x7fff001fecf5 = t775;
    *(uint8_t*)0x7fff001fecf4 = t776;
    *(uint8_t*)0x7fff001fecf3 = t777;
    *(uint8_t*)0x7fff001fecf2 = t778;
    *(uint8_t*)0x7fff001fecf1 = t779;
    *(uint64_t*)0x7fff001fecf0 = v17901;

    // 0x1811ccd84: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t780;
    *(uint8_t*)0x7fff001fecb6 = t781;
    *(uint8_t*)0x7fff001fecb5 = t782;
    *(uint8_t*)0x7fff001fecb4 = t783;
    *(uint8_t*)0x7fff001fecb3 = t784;
    *(uint8_t*)0x7fff001fecb2 = t785;
    *(uint8_t*)0x7fff001fecb1 = t786;
    *(uint64_t*)0x7fff001fecb0 = v17985;

    // 0x1811ccd8e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t787;
    *(uint8_t*)0x7fff001fecae = t788;
    *(uint8_t*)0x7fff001fecad = t789;
    *(uint8_t*)0x7fff001fecac = t790;
    *(uint8_t*)0x7fff001fecab = t791;
    *(uint8_t*)0x7fff001fecaa = t792;
    *(uint8_t*)0x7fff001feca9 = t793;
    *(uint64_t*)0x7fff001feca8 = v18004;

    // 0x1811ccde0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v18092;

    // 0x1811cce34: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1811cce4f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v18243;

    // 0x1811ccec9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v18459;

    // 0x1811cced7: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1811ccee8: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1811cceee: and dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1811ccefa: mov dword ptr [rbp - 0x120], r14d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1811ccf0e: mov qword ptr [rbp - 0x1f0], r13
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v18551;

    // 0x1811ccf23: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18580;

    // 0x1811ccf2d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18610;

    // 0x1811ccf37: mov dword ptr [rbp - 0x194], r10d
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1811ccf41: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v18642;

    // 0x1811ccf4a: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x5;
    *(uint8_t*)0x7fff001fed62 = 0x59;
    *(uint8_t*)0x7fff001fed61 = 0x15;
    *(uint32_t*)0x7fff001fed60 = 0x55915d5;

    // 0x1811ccf50: and dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1811ccf55: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v18686;

    // 0x1811ccf5c: mov dword ptr [rbp - 0x148], r8d
    *(uint32_t*)0x7fff001fece8 = 0x55915d5;

    // 0x1811ccf65: mov dword ptr [rbp - 0x158], edx
    *(uint32_t*)0x7fff001fecd8 = 0x2b0fb32;

    // 0x1811ccf6e: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v18732;

    // 0x1811ccf77: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccf7e: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1811ccf8e: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v18783;

    // 0x1811ccf97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18801;

    // 0x1811ccfa4: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccfac: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1811ccfb5: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccfce: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v18868;

    // 0x1811cd013: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd019: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1811cd024: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd049: mov dword ptr [rbp - 0x190], r11d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1811cd05f: cmp dword ptr [rbp - 0x198], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd069: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1811cd074: cmp dword ptr [rbp - 0xb0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd092: mov dword ptr [rbp - 0x18c], r13d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1811cd0b0: mov dword ptr [rbp - 0x78], r14d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811cd0bd: cmp dword ptr [rbp - 0x120], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd0cb: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1811cd0d2: cmp dword ptr [rbp - 0xf8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd137: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v19409;

    // 0x1811cd14d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x55915d5;

    // 0x1811cd155: cmp r8d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd1c3: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd22b: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfd57e55d;

    // 0x1811cd237: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2a20aaa;

    // 0x1811cd29d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v19924;

    // 0x1811cd35d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v20160;

    // 0x1811cd365: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20179;

    // 0x1811cd37e: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001febb7 = t794;
    *(uint8_t*)0x7fff001febb6 = t795;
    *(uint8_t*)0x7fff001febb5 = t796;
    *(uint8_t*)0x7fff001febb4 = t797;
    *(uint8_t*)0x7fff001febb3 = t798;
    *(uint8_t*)0x7fff001febb2 = t799;
    *(uint8_t*)0x7fff001febb1 = t800;
    *(uint64_t*)0x7fff001febb0 = v20202;

    // 0x1811cd3d6: cmp dword ptr [rbp - 0x160], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd3e4: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd3fe: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xe02b3a;

    // 0x1811cd40e: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd425: cmp dword ptr [rbp - 0x1d0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd447: mov qword ptr [r10 + r13], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v20451;

    // 0x1811cd465: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd47c: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd484: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd495: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v20571;

    // 0x1811cd4a0: mov qword ptr [r12 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v20584;

    // 0x1811cd4ac: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t801;
    *(uint8_t*)0x7fff001fee7e = t802;
    *(uint8_t*)0x7fff001fee7d = t803;
    *(uint8_t*)0x7fff001fee7c = t804;
    *(uint8_t*)0x7fff001fee7b = t805;
    *(uint8_t*)0x7fff001fee7a = t806;
    *(uint8_t*)0x7fff001fee79 = t807;
    *(uint64_t*)0x7fff001fee78 = v20597;

    // 0x1811cd4b8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t808;
    *(uint8_t*)0x7fff001feebe = t809;
    *(uint8_t*)0x7fff001feebd = t810;
    *(uint8_t*)0x7fff001feebc = t811;
    *(uint8_t*)0x7fff001feebb = t812;
    *(uint8_t*)0x7fff001feeba = t813;
    *(uint8_t*)0x7fff001feeb9 = t814;
    *(uint64_t*)0x7fff001feeb8 = v20610;

    // 0x1811cd4c4: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t815;
    *(uint8_t*)0x7fff001feec6 = t816;
    *(uint8_t*)0x7fff001feec5 = t817;
    *(uint8_t*)0x7fff001feec4 = t818;
    *(uint8_t*)0x7fff001feec3 = t819;
    *(uint8_t*)0x7fff001feec2 = t820;
    *(uint8_t*)0x7fff001feec1 = t821;
    *(uint64_t*)0x7fff001feec0 = v20623;

    // 0x1811cd4d3: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t822;
    *(uint8_t*)0x7fff001feefe = t823;
    *(uint8_t*)0x7fff001feefd = t824;
    *(uint8_t*)0x7fff001feefc = t825;
    *(uint8_t*)0x7fff001feefb = t826;
    *(uint8_t*)0x7fff001feefa = t827;
    *(uint8_t*)0x7fff001feef9 = t828;
    *(uint64_t*)0x7fff001feef8 = v20636;

    // 0x1811cd4e2: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t829;
    *(uint8_t*)0x7fff001fef0e = t830;
    *(uint8_t*)0x7fff001fef0d = t831;
    *(uint8_t*)0x7fff001fef0c = t832;
    *(uint8_t*)0x7fff001fef0b = t833;
    *(uint8_t*)0x7fff001fef0a = t834;
    *(uint8_t*)0x7fff001fef09 = t835;
    *(uint64_t*)0x7fff001fef08 = v20649;

    // 0x1811cd4ee: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v20662;

    // 0x1811cd4f6: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v20028;

    // 0x1811cd502: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v20686;

    // 0x1811cd50e: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v20699;

    // 0x1811cd5eb: mov qword ptr [r12 + 0x190], r10
    *(uint64_t*)0x7fff001fefd0 = v20894;

    // 0x1811cd675: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v21029;

    // 0x1811cd67c: mov qword ptr [rdi + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v20951;

    // 0x1803f2482: call 0x180018a94
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1803f2487;

    // 0x180018a94: push r15
    *(uint8_t*)0x7fff001feff7 = t836;
    *(uint8_t*)0x7fff001feff6 = t837;
    *(uint8_t*)0x7fff001feff5 = t838;
    *(uint8_t*)0x7fff001feff4 = t839;
    *(uint8_t*)0x7fff001feff3 = t840;
    *(uint8_t*)0x7fff001feff2 = t841;
    *(uint8_t*)0x7fff001feff1 = t842;
    *(uint64_t*)0x7fff001feff0 = v21235;

    // 0x180018a96: push r14
    *(uint8_t*)0x7fff001fefef = t843;
    *(uint8_t*)0x7fff001fefee = t844;
    *(uint8_t*)0x7fff001fefed = t845;
    *(uint8_t*)0x7fff001fefec = t846;
    *(uint8_t*)0x7fff001fefeb = t847;
    *(uint8_t*)0x7fff001fefea = t848;
    *(uint8_t*)0x7fff001fefe9 = t849;
    *(uint64_t*)0x7fff001fefe8 = v21239;

    // 0x180018a98: push r13
    *(uint8_t*)0x7fff001fefe7 = t850;
    *(uint8_t*)0x7fff001fefe6 = t851;
    *(uint8_t*)0x7fff001fefe5 = t852;
    *(uint8_t*)0x7fff001fefe4 = t853;
    *(uint8_t*)0x7fff001fefe3 = t854;
    *(uint8_t*)0x7fff001fefe2 = t855;
    *(uint8_t*)0x7fff001fefe1 = t856;
    *(uint64_t*)0x7fff001fefe0 = v21259;

    // 0x180018a9a: push r12
    *(uint64_t*)0x7fff001fefd8 = v21249;

    // 0x180018a9c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t857;
    *(uint8_t*)0x7fff001fefd6 = t858;
    *(uint8_t*)0x7fff001fefd5 = t859;
    *(uint8_t*)0x7fff001fefd4 = t860;
    *(uint8_t*)0x7fff001fefd3 = t861;
    *(uint8_t*)0x7fff001fefd2 = t862;
    *(uint8_t*)0x7fff001fefd1 = t863;
    *(uint64_t*)0x7fff001fefd0 = v21255;

    // 0x180018a9d: push rdi
    *(uint64_t*)0x7fff001fefc8 = v21213;

    // 0x180018a9e: push rbx
    *(uint8_t*)0x7fff001fefc7 = t864;
    *(uint8_t*)0x7fff001fefc6 = t865;
    *(uint8_t*)0x7fff001fefc5 = t866;
    *(uint8_t*)0x7fff001fefc4 = t867;
    *(uint8_t*)0x7fff001fefc3 = t868;
    *(uint8_t*)0x7fff001fefc2 = t869;
    *(uint8_t*)0x7fff001fefc1 = t870;
    *(uint64_t*)0x7fff001fefc0 = v21247;

    // 0x180018ace: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803f248f: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1803f2494;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = 0xd7;
    *(uint8_t*)0x7fff001fee4e = 0x1b;
    *(uint8_t*)0x7fff001fee4d = 0xc5;
    *(uint8_t*)0x7fff001fee4c = 0x6c;
    *(uint8_t*)0x7fff001fee4b = 0x77;
    *(uint8_t*)0x7fff001fee4a = 0x94;
    *(uint8_t*)0x7fff001fee49 = 0x14;
    *(uint64_t*)0x7fff001fee48 = v21442;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v21387;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21511;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t871;
    *(uint8_t*)0x7fff001fee7e = t872;
    *(uint8_t*)0x7fff001fee7d = t873;
    *(uint8_t*)0x7fff001fee7c = t874;
    *(uint8_t*)0x7fff001fee7b = t875;
    *(uint8_t*)0x7fff001fee7a = t876;
    *(uint8_t*)0x7fff001fee79 = t877;
    *(uint64_t*)0x7fff001fee78 = v21219;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v21525;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t878;
    *(uint8_t*)0x7fff001fee26 = t879;
    *(uint8_t*)0x7fff001fee25 = t880;
    *(uint8_t*)0x7fff001fee24 = t881;
    *(uint8_t*)0x7fff001fee23 = t882;
    *(uint8_t*)0x7fff001fee22 = t883;
    *(uint8_t*)0x7fff001fee21 = t884;
    *(uint64_t*)0x7fff001fee20 = v21439;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v21636;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t885;
    *(uint8_t*)0x7fff001feebe = t886;
    *(uint8_t*)0x7fff001feebd = t887;
    *(uint8_t*)0x7fff001feebc = t888;
    *(uint8_t*)0x7fff001feebb = t889;
    *(uint8_t*)0x7fff001feeba = t890;
    *(uint8_t*)0x7fff001feeb9 = t891;
    *(uint64_t*)0x7fff001feeb8 = v21406;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t892;
    *(uint8_t*)0x7fff001feec6 = t893;
    *(uint8_t*)0x7fff001feec5 = t894;
    *(uint8_t*)0x7fff001feec4 = t895;
    *(uint8_t*)0x7fff001feec3 = t896;
    *(uint8_t*)0x7fff001feec2 = t897;
    *(uint8_t*)0x7fff001feec1 = t898;
    *(uint64_t*)0x7fff001feec0 = v21413;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v21231;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t899;
    *(uint8_t*)0x7fff001feee6 = t900;
    *(uint8_t*)0x7fff001feee5 = t901;
    *(uint8_t*)0x7fff001feee4 = t902;
    *(uint8_t*)0x7fff001feee3 = t903;
    *(uint8_t*)0x7fff001feee2 = t904;
    *(uint8_t*)0x7fff001feee1 = t905;
    *(uint64_t*)0x7fff001feee0 = v21457;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t906;
    *(uint8_t*)0x7fff001feefe = t907;
    *(uint8_t*)0x7fff001feefd = t908;
    *(uint8_t*)0x7fff001feefc = t909;
    *(uint8_t*)0x7fff001feefb = t910;
    *(uint8_t*)0x7fff001feefa = t911;
    *(uint8_t*)0x7fff001feef9 = t912;
    *(uint64_t*)0x7fff001feef8 = v21454;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v21652;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v21800;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t913;
    *(uint8_t*)0x7fff001fef0e = t914;
    *(uint8_t*)0x7fff001fef0d = t915;
    *(uint8_t*)0x7fff001fef0c = t916;
    *(uint8_t*)0x7fff001fef0b = t917;
    *(uint8_t*)0x7fff001fef0a = t918;
    *(uint8_t*)0x7fff001fef09 = t919;
    *(uint64_t*)0x7fff001fef08 = v21241;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t920;
    *(uint8_t*)0x7fff001fef36 = t921;
    *(uint8_t*)0x7fff001fef35 = t922;
    *(uint8_t*)0x7fff001fef34 = t923;
    *(uint8_t*)0x7fff001fef33 = t924;
    *(uint8_t*)0x7fff001fef32 = t925;
    *(uint8_t*)0x7fff001fef31 = t926;
    *(uint64_t*)0x7fff001fef30 = v21649;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v21448;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t927;
    *(uint8_t*)0x7fff001fef66 = t928;
    *(uint8_t*)0x7fff001fef65 = t929;
    *(uint8_t*)0x7fff001fef64 = t930;
    *(uint8_t*)0x7fff001fef63 = t931;
    *(uint8_t*)0x7fff001fef62 = t932;
    *(uint8_t*)0x7fff001fef61 = t933;
    *(uint64_t*)0x7fff001fef60 = v21445;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t934;
    *(uint8_t*)0x7fff001fef7e = t935;
    *(uint8_t*)0x7fff001fef7d = t936;
    *(uint8_t*)0x7fff001fef7c = t937;
    *(uint8_t*)0x7fff001fef7b = t938;
    *(uint8_t*)0x7fff001fef7a = t939;
    *(uint8_t*)0x7fff001fef79 = t940;
    *(uint64_t*)0x7fff001fef78 = v21451;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x94;
    *(uint8_t*)0x7fff001fefb6 = 0xd0;
    *(uint8_t*)0x7fff001fefb5 = 0x49;
    *(uint8_t*)0x7fff001fefb4 = 0xbb;
    *(uint8_t*)0x7fff001fefb3 = 0x13;
    *(uint8_t*)0x7fff001fefb2 = 0x31;
    *(uint8_t*)0x7fff001fefb1 = 0x11;
    *(uint64_t*)0x7fff001fefb0 = v21813;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t941;
    *(uint8_t*)0x7fff001fefbe = t942;
    *(uint8_t*)0x7fff001fefbd = t943;
    *(uint8_t*)0x7fff001fefbc = t944;
    *(uint8_t*)0x7fff001fefbb = t945;
    *(uint8_t*)0x7fff001fefba = t946;
    *(uint8_t*)0x7fff001fefb9 = t947;
    *(uint64_t*)0x7fff001fefb8 = v21269;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v21273;

    // 0x1803f249e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v22079;

    // 0x180a2c4ad: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe9;
    *(uint8_t*)0x7fff001fee46 = 0x8e;
    *(uint8_t*)0x7fff001fee45 = 0x68;
    *(uint8_t*)0x7fff001fee44 = 0xe2;
    *(uint8_t*)0x7fff001fee43 = 0x81;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v22112;

    // 0x180a2c4bb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb1;
    *(uint8_t*)0x7fff001fefde = 0xa1;
    *(uint8_t*)0x7fff001fefdd = 0x87;
    *(uint8_t*)0x7fff001fefdc = 0xdb;
    *(uint8_t*)0x7fff001fefdb = 0x36;
    *(uint8_t*)0x7fff001fefda = 0x17;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v22131;

    // 0x180a2c4cd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xca;
    *(uint8_t*)0x7fff001fefe6 = 0x9a;
    *(uint8_t*)0x7fff001fefe5 = 0xd4;
    *(uint8_t*)0x7fff001fefe4 = 0x7b;
    *(uint8_t*)0x7fff001fefe3 = 0x10;
    *(uint8_t*)0x7fff001fefe2 = 0x7e;
    *(uint8_t*)0x7fff001fefe1 = 0x39;
    *(uint64_t*)0x7fff001fefe0 = v22144;

    // 0x180a2c4df: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xd1;
    *(uint8_t*)0x7fff001fefee = 0x1a;
    *(uint8_t*)0x7fff001fefed = 0x6b;
    *(uint8_t*)0x7fff001fefec = 0x32;
    *(uint8_t*)0x7fff001fefeb = 0xcc;
    *(uint8_t*)0x7fff001fefea = 0xa6;
    *(uint8_t*)0x7fff001fefe9 = 0x39;
    *(uint64_t*)0x7fff001fefe8 = v22157;

    // 0x180a2c4f4: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x8e;
    *(uint8_t*)0x7fff001feff6 = 0x6c;
    *(uint8_t*)0x7fff001feff5 = 0x48;
    *(uint8_t*)0x7fff001feff4 = 0x63;
    *(uint8_t*)0x7fff001feff3 = 0x1c;
    *(uint8_t*)0x7fff001feff2 = 0x4c;
    *(uint8_t*)0x7fff001feff1 = 0x9a;
    *(uint64_t*)0x7fff001feff0 = v22172;

    // 0x1812273af: push rbp
    *(uint8_t*)0x7fff001fee37 = t941;
    *(uint8_t*)0x7fff001fee36 = t942;
    *(uint8_t*)0x7fff001fee35 = t943;
    *(uint8_t*)0x7fff001fee34 = t944;
    *(uint8_t*)0x7fff001fee33 = t945;
    *(uint8_t*)0x7fff001fee32 = t946;
    *(uint8_t*)0x7fff001fee31 = t947;
    *(uint64_t*)0x7fff001fee30 = v21269;

    // 0x1812273c2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x8e;
    *(uint8_t*)0x7fff001fee16 = 0x6c;
    *(uint8_t*)0x7fff001fee15 = 0x48;
    *(uint8_t*)0x7fff001fee14 = 0x63;
    *(uint8_t*)0x7fff001fee13 = 0x1c;
    *(uint8_t*)0x7fff001fee12 = 0x4c;
    *(uint8_t*)0x7fff001fee11 = 0x9a;
    *(uint64_t*)0x7fff001fee10 = v22233;

    // 0x1812273dd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfd44597c07119701;

    // 0x1812273f4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfd44597c07119702;

    // 0x181227457: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22290;

    // 0x1812274c0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t948;
    *(uint8_t*)0x7fff001fedbe = t949;
    *(uint8_t*)0x7fff001fedbd = t950;
    *(uint8_t*)0x7fff001fedbc = t951;
    *(uint8_t*)0x7fff001fedbb = t952;
    *(uint8_t*)0x7fff001fedba = t953;
    *(uint8_t*)0x7fff001fedb9 = t954;
    *(uint64_t*)0x7fff001fedb8 = v22402;

    // 0x1812274dc: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0x32;
    *(uint8_t*)0x7fff001fedb1 = 0x98;
    *(uint64_t*)0x7fff001fedb0 = v22449;

    // 0x1812274f0: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t955;
    *(uint8_t*)0x7fff001fedf6 = t956;
    *(uint8_t*)0x7fff001fedf5 = t957;
    *(uint8_t*)0x7fff001fedf4 = t958;
    *(uint8_t*)0x7fff001fedf3 = t959;
    *(uint8_t*)0x7fff001fedf2 = t960;
    *(uint8_t*)0x7fff001fedf1 = t961;
    *(uint64_t*)0x7fff001fedf0 = v22462;

    // 0x18122752f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22645;

    // 0x181227557: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22689;

    // 0x181227567: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22725;

    // 0x18122757f: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v22745;

    // 0x1812275b7: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v22795;

    // 0x1812275c7: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v22810;

    // 0x1812275d2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xe9;
    *(uint8_t*)0x7fff001fed76 = 0x8e;
    *(uint8_t*)0x7fff001fed75 = 0x68;
    *(uint8_t*)0x7fff001fed74 = 0xe2;
    *(uint8_t*)0x7fff001fed73 = 0x81;
    *(uint8_t*)0x7fff001fed72 = 0x8c;
    *(uint8_t*)0x7fff001fed71 = 0x93;
    *(uint64_t*)0x7fff001fed70 = v22825;

    // 0x1812275e3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t962;
    *(uint8_t*)0x7fff001fede6 = t963;
    *(uint8_t*)0x7fff001fede5 = t964;
    *(uint8_t*)0x7fff001fede4 = t965;
    *(uint8_t*)0x7fff001fede3 = t966;
    *(uint8_t*)0x7fff001fede2 = t967;
    *(uint8_t*)0x7fff001fede1 = t968;
    *(uint64_t*)0x7fff001fede0 = v22840;

    // 0x1812275ec: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v22853;

    // 0x1812275f8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t969;
    *(uint8_t*)0x7fff001fed0e = t970;
    *(uint8_t*)0x7fff001fed0d = t971;
    *(uint8_t*)0x7fff001fed0c = t972;
    *(uint8_t*)0x7fff001fed0b = t973;
    *(uint8_t*)0x7fff001fed0a = t974;
    *(uint8_t*)0x7fff001fed09 = t975;
    *(uint64_t*)0x7fff001fed08 = v22866;

    // 0x181227607: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t976;
    *(uint8_t*)0x7fff001fecf6 = t977;
    *(uint8_t*)0x7fff001fecf5 = t978;
    *(uint8_t*)0x7fff001fecf4 = t979;
    *(uint8_t*)0x7fff001fecf3 = t980;
    *(uint8_t*)0x7fff001fecf2 = t981;
    *(uint8_t*)0x7fff001fecf1 = t982;
    *(uint64_t*)0x7fff001fecf0 = v22879;

    // 0x181227616: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t983;
    *(uint8_t*)0x7fff001fed1e = t984;
    *(uint8_t*)0x7fff001fed1d = t985;
    *(uint8_t*)0x7fff001fed1c = t986;
    *(uint8_t*)0x7fff001fed1b = t987;
    *(uint8_t*)0x7fff001fed1a = t988;
    *(uint8_t*)0x7fff001fed19 = t989;
    *(uint64_t*)0x7fff001fed18 = v22892;

    // 0x181227625: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t990;
    *(uint8_t*)0x7fff001fece6 = t991;
    *(uint8_t*)0x7fff001fece5 = t992;
    *(uint8_t*)0x7fff001fece4 = t993;
    *(uint8_t*)0x7fff001fece3 = t994;
    *(uint8_t*)0x7fff001fece2 = t995;
    *(uint8_t*)0x7fff001fece1 = t996;
    *(uint64_t*)0x7fff001fece0 = v22905;

    // 0x181227634: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t997;
    *(uint8_t*)0x7fff001fee1e = t998;
    *(uint8_t*)0x7fff001fee1d = t999;
    *(uint8_t*)0x7fff001fee1c = t1000;
    *(uint8_t*)0x7fff001fee1b = t1001;
    *(uint8_t*)0x7fff001fee1a = t1002;
    *(uint8_t*)0x7fff001fee19 = t1003;
    *(uint64_t*)0x7fff001fee18 = v22918;

    // 0x181227640: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t1004;
    *(uint8_t*)0x7fff001fecd6 = t1005;
    *(uint8_t*)0x7fff001fecd5 = t1006;
    *(uint8_t*)0x7fff001fecd4 = t1007;
    *(uint8_t*)0x7fff001fecd3 = t1008;
    *(uint8_t*)0x7fff001fecd2 = t1009;
    *(uint8_t*)0x7fff001fecd1 = t1010;
    *(uint64_t*)0x7fff001fecd0 = v22931;

    // 0x18122764f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x94;
    *(uint8_t*)0x7fff001fecce = 0xd0;
    *(uint8_t*)0x7fff001feccd = 0x49;
    *(uint8_t*)0x7fff001feccc = 0xbb;
    *(uint8_t*)0x7fff001feccb = 0x13;
    *(uint8_t*)0x7fff001fecca = 0x31;
    *(uint8_t*)0x7fff001fecc9 = 0x11;
    *(uint64_t*)0x7fff001fecc8 = v22944;

    // 0x18122765e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xb1;
    *(uint8_t*)0x7fff001fecc6 = 0xa1;
    *(uint8_t*)0x7fff001fecc5 = 0x87;
    *(uint8_t*)0x7fff001fecc4 = 0xdb;
    *(uint8_t*)0x7fff001fecc3 = 0x36;
    *(uint8_t*)0x7fff001fecc2 = 0x17;
    *(uint8_t*)0x7fff001fecc1 = 0xc2;
    *(uint64_t*)0x7fff001fecc0 = v22957;

    // 0x18122766d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xca;
    *(uint8_t*)0x7fff001fecfe = 0x9a;
    *(uint8_t*)0x7fff001fecfd = 0xd4;
    *(uint8_t*)0x7fff001fecfc = 0x7b;
    *(uint8_t*)0x7fff001fecfb = 0x10;
    *(uint8_t*)0x7fff001fecfa = 0x7e;
    *(uint8_t*)0x7fff001fecf9 = 0x39;
    *(uint64_t*)0x7fff001fecf8 = v22970;

    // 0x18122768b: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18122769d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23018;

    // 0x1812276a6: cmp esi, 0x58
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812276c2: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812277cb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812277ff: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v23454;

    // 0x181227885: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v23016;

    // 0x18122791f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5ff6686a88680b16;

    // 0x181227934: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23826;

    // 0x18122793f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23844;

    // 0x181227943: mov eax, r9d
    *(bytes<0>*)<sym> = t1011;

    // 0x18122794b: and eax, edi
    *(bytes<0>*)<sym> = t1012;

    // 0x181227955: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x1;
    *(uint8_t*)0x7fff001fedae = 0x94;
    *(uint8_t*)0x7fff001fedad = 0x14;
    *(uint8_t*)0x7fff001fedac = 0x55;
    *(uint32_t*)0x7fff001fedac = 0x1941455;

    // 0x181227960: mov r11d, r9d
    *(bytes<0>*)<sym> = t1011;

    // 0x181227963: sub r11d, r8d
    *(bytes<0>*)<sym> = t1013;

    // 0x181227966: and r11d, edi
    *(bytes<0>*)<sym> = t1014;

    // 0x18122796f: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t1015;
    *(uint8_t*)0x7fff001fed56 = t1016;
    *(uint8_t*)0x7fff001fed55 = t1017;
    *(uint8_t*)0x7fff001fed54 = t1018;
    *(uint8_t*)0x7fff001fed53 = t1019;
    *(uint8_t*)0x7fff001fed52 = t1020;
    *(uint8_t*)0x7fff001fed51 = t1021;
    *(uint64_t*)0x7fff001fed50 = v23820;

    // 0x18122797a: mov edx, ecx
    *(bytes<0>*)<sym> = t1022;

    // 0x18122797f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1023;
    *(uint8_t*)0x7fff001fed46 = t1024;
    *(uint8_t*)0x7fff001fed45 = t1025;
    *(uint8_t*)0x7fff001fed44 = t1026;
    *(uint8_t*)0x7fff001fed43 = t1027;
    *(uint8_t*)0x7fff001fed42 = t1028;
    *(uint8_t*)0x7fff001fed41 = t1029;
    *(uint64_t*)0x7fff001fed40 = v23935;

    // 0x181227986: and edx, edi
    *(bytes<0>*)<sym> = t1030;

    // 0x18122798b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xd7;
    *(uint8_t*)0x7fff001feda6 = 0x1b;
    *(uint8_t*)0x7fff001feda5 = 0xc5;
    *(uint8_t*)0x7fff001feda4 = 0x6c;
    *(uint8_t*)0x7fff001feda3 = 0x77;
    *(uint8_t*)0x7fff001feda2 = 0x94;
    *(uint8_t*)0x7fff001feda1 = 0x14;
    *(uint64_t*)0x7fff001feda0 = v23872;

    // 0x181227999: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x6b;
    *(uint8_t*)0x7fff001fed3b = 0x8d;
    *(uint8_t*)0x7fff001fed3a = 0xe2;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v23979;

    // 0x1812279a2: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0xe2;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint32_t*)0x7fff001feda8 = 0x1e2b63b;

    // 0x1812279aa: cmp eax, r11d
    *(bytes<0>*)<sym> = t1031;

    // 0x1812279b2: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x6bebab;

    // 0x1812279bf: mov r9d, ecx
    *(bytes<0>*)<sym> = t1032;

    // 0x1812279c2: sub r9d, esi
    *(bytes<0>*)<sym> = t1033;

    // 0x1812279c5: lea r10d, [r9 + rbx]
    *(bytes<0>*)<sym> = t1034;

    // 0x1812279d5: and r14d, edi
    *(bytes<0>*)<sym> = t1035;

    // 0x1812279df: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t1036;
    *(uint8_t*)0x7fff001fed2e = t1037;
    *(uint8_t*)0x7fff001fed2d = t1038;
    *(uint8_t*)0x7fff001fed2c = t1039;
    *(uint8_t*)0x7fff001fed2b = t1040;
    *(uint8_t*)0x7fff001fed2a = t1041;
    *(uint8_t*)0x7fff001fed29 = t1042;
    *(uint64_t*)0x7fff001fed28 = v24097;

    // 0x1812279ea: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x35;
    *(uint64_t*)0x7fff001fed20 = v24115;

    // 0x1812279f4: cmp edx, r14d
    *(bytes<0>*)<sym> = t1043;

    // 0x1812279fd: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t1044;

    // 0x181227a07: and edx, ecx
    *(bytes<0>*)<sym> = t1045;

    // 0x181227a09: or edx, r10d
    *(bytes<0>*)<sym> = t1046;

    // 0x181227a11: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1d49c4;

    // 0x181227a27: mov eax, edi
    *(bytes<0>*)<sym> = t1047;

    // 0x181227a29: sub eax, r9d
    *(bytes<0>*)<sym> = t1048;

    // 0x181227a2c: add eax, edx
    *(bytes<0>*)<sym> = t1049;
```
