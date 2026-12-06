# Devirtualized pseudocode — chain driver_140477d4b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477d4b` |
| seed | `0xd863fbd9561bfd32` |
| insns_emulated | `4000` |
| expected_insns | `1115` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1414848c9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3622 |
| raw mem_writes | 3042 |
| stmts after lifting | 6664 |
| constant-only writes before fold | 4282 |
| constant-only writes after fold  | 4282 |
| byte-stores coalesced | 307 |
| stmts killed by DCE | 3359 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x610d25ca67f295f0
   rcx = 0xc8fd1472f2640aa9
   rdx = 0x0
   r12 = 0x0
   r13 = 0x1a6d881a45364e8e
   rsp = 0x7fff001febf8
   rip = 0x1414848d0
```

## CSE common sub-expressions

```
    t1 = (v3478 ^ v3488)
    t2 = (v3514 << 0x1)
    t3 = (v3490 >> 0x3f)
    t4 = (v3544 | v3516)
    t5 = (v3579 * v3488)
    t6 = (v3586 + v3603)
    t7 = (v3621 + v3629)
    t8 = (v3631 + v3570)
    t9 = (v3793 * v3488)
   t10 = (v3815 + v3800)
   t11 = (v3872 & v3870)
   t12 = (0xd8 + v3868)
   t13 = (v3881 & v3870)
   t14 = (v3868 >> 0x2a)
   t15 = zext<?>(v3905)
   t16 = (v3906 << 0x2a)
   t17 = (v3883 - v3846)
   t18 = (v3921 + v3914)
   t19 = (v3939 + v3860)
   t20 = (v3951 + v3842)
   t21 = (v4336 - v4326)
   t22 = (v4349 - v4322)
   t23 = (v4365 + v4357)
   t24 = (v4433 ^ v4429)
   t25 = (v4435 * v4429)
   t26 = (v4446 >> 0x3c)
   t27 = (v4455 >> 0x20)
   t28 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t29 = (v4473 ^ v4471)
   t30 = (v4475 * v4471)
   t31 = (v4486 >> 0x3c)
   t32 = (v4495 >> 0x20)
   t33 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t34 = (v4464 ^ v4442)
   t35 = (v4511 * v4429)
   t36 = (v4504 ^ v4482)
   t37 = (v4522 * v4471)
   t38 = (v4529 ^ v4518)
   t39 = (v4540 + v4533)
   t40 = (v4552 ^ v4550)
   t41 = (v4554 * v4550)
   t42 = (v4565 >> 0x3c)
   t43 = (v4574 >> 0x20)
   t44 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
   t45 = (v4583 ^ v4561)
   t46 = (v4590 * v4550)
   t47 = (v4597 ^ v4518)
   t48 = (v4608 ^ v4601)
   t49 = (v4619 ^ v4617)
   t50 = (v4621 * v4617)
   t51 = (v4632 >> 0x3c)
   t52 = (v4641 >> 0x20)
   t53 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t54 = (v4650 ^ v4628)
   t55 = (v4657 * v4617)
   t56 = (v4664 ^ v4518)
   t57 = (v4675 ^ v4668)
   t58 = (v3955 + v2782)
   t59 = (v4684 + 0xffffffffffffff30)
   t60 = -(v3955)
   t61 = (v4677 | v4610)
   t62 = concat(0x0, ((v4718 == 1) ? 0x1 : 0x0))
   t63 = (v4431 ^ v4722)
   t64 = (v4724 * v4722)
   t65 = (v4735 >> 0x3c)
   t66 = (v4744 >> 0x20)
   t67 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t68 = (v4753 ^ v4731)
   t69 = (v4881 * v4722)
   t70 = (v4888 ^ v4518)
   t71 = concat(0x0, ((v4914 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4996)
   t73 = (v4542 * v4997)
   t74 = (v5214 - v5186)
   t75 = (v5216 + 0xe2c58)
   t76 = concat(extract<63:8>(v4997), 0x0)
   t77 = (v5232 + v5186)
   t78 = (v5452 - v5444)
   t79 = (v5462 + v5454)
   t80 = (v5573 - v5476)
   t81 = (v5566 - v5476)
   t82 = (v5600 - v5596)
   t83 = (v5658 + v5608)
   t84 = (v5596 + v5889)
   t85 = (v5904 + v5476)
   t86 = (v5914 - v5906)
   t87 = (v6015 - v5476)
   t88 = (v6022 - v5596)
   t89 = (v6030 - v5889)
   t90 = (v6054 + v6046)
   t91 = (v5906 + v4760)
   t92 = (v6080 + v6072)
   t93 = -(v6152)
   t94 = (v6164 + v6152)
   t95 = (v6176 - v6168)
   t96 = (v6207 - v6168)
   t97 = (v6214 - v6201)
   t98 = (v6230 + v6222)
   t99 = (v6168 + v6201)
  t100 = (v6240 + v6260)
  t101 = -(v6260)
  t102 = (v6321 * v6323)
  t103 = (v6329 - v6312)
  t104 = (v6344 + v6352)
  t105 = (v6362 + v6312)
  t106 = (v6374 - v6366)
  t107 = (v6376 + v6352)
  t108 = (v6392 - v6366)
  t109 = (v6394 + v2967)
  t110 = (v6402 - v6425)
  t111 = (v6439 + v6437)
  t112 = (v6384 - v6425)
  t113 = (v6425 + v6366)
  t114 = (v6449 - v6467)
  t115 = (v6457 + v6467)
  t116 = (v6487 + v6479)
  t117 = (v6537 * v6535)
  t118 = (v6539 + v6543)
  t119 = (v6657 + v6331)
  t120 = -(v6994)
  t121 = (v7027 & v7016)
  t122 = (v7036 + v6994)
  t123 = (v7048 - v7040)
  t124 = (v7071 >> 0x2a)
  t125 = zext<?>(v7088)
  t126 = (v7089 << 0x2a)
  t127 = (v7029 - v7040)
  t128 = (v7104 - v7060)
  t129 = (v7112 + v7097)
  t130 = (v7050 - v7060)
  t131 = (v7060 + v7040)
  t132 = (v7128 - v7146)
  t133 = (v7136 + v7146)
  t134 = (v7779 * v4838)
  t135 = (v7790 + v6325)
  t136 = (v7850 | v7844)
  t137 = (v7865 * v7867)
  t138 = (v7869 + v3800)
  t139 = (v7861 * v7881)
  t140 = (v7887 * v7859)
  t141 = (v7889 + v7883)
  t142 = (v7923 * v7859)
  t143 = (v7859 * v7867)
  t144 = (v7925 + v7915)
  t145 = (v7941 + v7915)
  t146 = (v7929 + v7915)
  t147 = (v7907 + v7961)
  t148 = (v7943 - v7961)
  t149 = (v7951 - v7961)
  t150 = (v7965 + v7991)
  t151 = (v7981 - v7991)
  t152 = (v8044 - v8036)
  t153 = (v8046 + v8054)
  t154 = (v8079 - v8075)
  t155 = (v8095 + v8087)
  t156 = (v8056 - v8075)
  t157 = (v8109 - v8105)
  t158 = (v8075 + v8036)
  t159 = (v8129 + v8105)
  t160 = (v8145 + v8137)
  t161 = (v8276 * v7852)
  t162 = (v8278 * v8284)
  t163 = (v8286 + v8290)
  t164 = (v8306 + v8298)
  t165 = (v8298 - v8316)
  t166 = (v8328 + v8320)
  t167 = (v8320 - v8338)
  t168 = (v8290 + v8342)
  t169 = (v8370 + v8362)
  t170 = (v8280 + v3669)
  t171 = (v8392 + v8316)
  t172 = (v8400 + v8338)
  t173 = (v8432 + v8424)
  t174 = (v8434 + v6107)
  t175 = zext<?>(v8660)
  t176 = (v8665 * v8663)
  t177 = (v8671 >> 0x20)
  t178 = (v8680 >> 0x3c)
  t179 = (v8673 >> (zext<64>(extract<7:0>(v8682)) & 0x3f))
  t180 = zext<?>(v9518)
  t181 = zext<?>(v9521)
  t182 = zext<?>(v9529)
  t183 = zext<?>(v9532)
  t184 = (v9540 >> 0x1d)
  t185 = zext<?>(v9562)
  t186 = zext<?>(v9565)
  t187 = zext<?>(v9581)
  t188 = zext<?>(v9605)
  t189 = (v9582 << 0x1d)
  t190 = (v9533 | v9613)
  t191 = (v9627 >> 0x3a)
  t192 = concat(extract<63:8>(v9629), (extract<7:0>(v9629) + zext<?>(v9638)))
  t193 = zext<?>(v9653)
  t194 = (v9654 << 0x3a)
  t195 = (v9620 & v9663)
  t196 = (v9665 - v9672)
  t197 = (v9674 + v9656)
  t198 = (v15030 ^ v15026)
  t199 = (v15032 * v15026)
  t200 = (v15043 >> 0x3c)
  t201 = (v15052 >> 0x20)
  t202 = (v15054 >> (zext<64>(extract<7:0>(v15045)) & 0x3f))
  t203 = (v15070 ^ v15068)
  t204 = (v15072 * v15068)
  t205 = (v15083 >> 0x3c)
  t206 = (v15092 >> 0x20)
  t207 = (v15094 >> (zext<64>(extract<7:0>(v15085)) & 0x3f))
  t208 = (v15061 ^ v15039)
  t209 = (v15108 * v15026)
  t210 = (v15101 ^ v15079)
  t211 = (v15119 * v15068)
  t212 = (v15126 ^ v15115)
  t213 = (v15137 + v15130)
  t214 = (v15149 ^ v15147)
  t215 = (v15151 * v15147)
  t216 = (v15162 >> 0x3c)
  t217 = (v15171 >> 0x20)
  t218 = (v15173 >> (zext<64>(extract<7:0>(v15164)) & 0x3f))
  t219 = (v15180 ^ v15158)
  t220 = (v15187 * v15147)
  t221 = (v15194 ^ v15115)
  t222 = (v15205 ^ v15198)
  t223 = (v15216 ^ v15214)
  t224 = (v15218 * v15214)
  t225 = (v15229 >> 0x3c)
  t226 = (v15238 >> 0x20)
  t227 = (v15240 >> (zext<64>(extract<7:0>(v15231)) & 0x3f))
  t228 = (v15247 ^ v15225)
  t229 = (v15254 * v15214)
  t230 = (v15261 ^ v15115)
  t231 = (v15272 ^ v15265)
  t232 = (v15274 | v15207)
  t233 = concat(0x0, ((v15299 == 1) ? 0x1 : 0x0))
  t234 = (v15028 ^ v15303)
  t235 = (v15305 * v15303)
  t236 = (v15316 >> 0x3c)
  t237 = (v15325 >> 0x20)
  t238 = (v15327 >> (zext<64>(extract<7:0>(v15318)) & 0x3f))
  t239 = (v15334 ^ v15312)
  t240 = (v15341 * v15303)
  t241 = (v15348 ^ v15115)
  t242 = concat(0x0, ((v15374 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v15420)
  t244 = (v15139 * v15421)
  t245 = (v15496 - v15468)
  t246 = (v15518 - v15510)
  t247 = (v15528 + v15520)
  t248 = -(v15670)
  t249 = (v15693 - v15572)
  t250 = (v15714 + v15695)
  t251 = (v17460 + v15773)
  t252 = (v17462 + v17517)
  t253 = (v18169 - v18171)
  t254 = (v18173 + v18154)
  t255 = (v18207 + v18199)
  t256 = (v18610 - v18171)
  t257 = (v18644 + v18636)
  t258 = (v18797 + v18755)
  t259 = (v19160 + v19140)
  t260 = (v19200 + v19192)
  t261 = (v19313 - v19315)
  t262 = (v19317 + v18154)
  t263 = (v19398 + v19390)
  t264 = (v19408 + v9590)
  t265 = (v19460 + v19458)
  t266 = -(v19549)
  t267 = (v19860 * v19856)
  t268 = (v19901 * v19895)
  t269 = (v19895 * v19907)
  t270 = (v19909 + v19862)
  t271 = (v19957 * v19899)
  t272 = (v19959 + v19903)
  t273 = (v20194 + v19963)
  t274 = (v20196 + v20190)
  t275 = (v19907 * v19899)
  t276 = (v20254 + v20258)
  t277 = (v19899 & v20325)
  t278 = (v20334 | v20327)
  t279 = (v20336 * v20343)
  t280 = (v20357 + v20345)
  t281 = (v20453 - v20446)
  t282 = (v20463 + v20455)
  t283 = (v20446 + v20482)
  t284 = (v20488 - v20492)
  t285 = (v20502 + v20494)
  t286 = (v20465 - v20516)
  t287 = -(v20516)
  t288 = (v20654 - v20446)
  t289 = (v20686 + v20664)
  t290 = (v20756 + v20706)
  t291 = (v20846 + v20664)
  t292 = (v20886 + v20878)
  t293 = (v20928 + v20920)
  t294 = concat(extract<63:8>(v20942), 0x1)
  t295 = zext<?>(v20977)
  t296 = -(v21512)
  t297 = -(v21526)
  t298 = -(v21952)
  t299 = (v22275 - v22285)
  t300 = (v22279 - v22301)
  t301 = (v22281 - v22301)
  t302 = (v22463 * v22465)
  t303 = (v22480 * v22465)
  t304 = (v22493 * v22491)
  t305 = (v22495 + v22467)
  t306 = (v22487 * v22461)
  t307 = (v22539 * v22465)
  t308 = (v22541 + v22507)
  t309 = (v22669 + v22545)
  t310 = (v22676 + v22660)
  t311 = (v22465 * v22491)
  t312 = (v22692 + v22507)
  t313 = concat(extract<63:8>(v22962), 0x0)
  t314 = (v23021 + v22545)
  t315 = (v23028 + v23038)
  t316 = (v23216 - v23187)
  t317 = (v23263 + v23187)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2050)
  t326 = extract<55:48>(v2050)
  t327 = extract<47:40>(v2050)
  t328 = extract<39:32>(v2050)
  t329 = extract<31:24>(v2050)
  t330 = extract<23:16>(v2050)
  t331 = extract<15:8>(v2050)
  t332 = extract<63:56>(v2054)
  t333 = extract<55:48>(v2054)
  t334 = extract<47:40>(v2054)
  t335 = extract<39:32>(v2054)
  t336 = extract<31:24>(v2054)
  t337 = extract<23:16>(v2054)
  t338 = extract<15:8>(v2054)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2056)
  t347 = extract<55:48>(v2056)
  t348 = extract<47:40>(v2056)
  t349 = extract<39:32>(v2056)
  t350 = extract<31:24>(v2056)
  t351 = extract<23:16>(v2056)
  t352 = extract<15:8>(v2056)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2053)
  t361 = extract<55:48>(v2053)
  t362 = extract<47:40>(v2053)
  t363 = extract<39:32>(v2053)
  t364 = extract<31:24>(v2053)
  t365 = extract<23:16>(v2053)
  t366 = extract<15:8>(v2053)
  t367 = extract<63:56>(v2055)
  t368 = extract<55:48>(v2055)
  t369 = extract<47:40>(v2055)
  t370 = extract<39:32>(v2055)
  t371 = extract<31:24>(v2055)
  t372 = extract<23:16>(v2055)
  t373 = extract<15:8>(v2055)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<63:56>(v2403)
  t382 = extract<55:48>(v2403)
  t383 = extract<47:40>(v2403)
  t384 = extract<39:32>(v2403)
  t385 = extract<31:24>(v2403)
  t386 = extract<23:16>(v2403)
  t387 = extract<15:8>(v2403)
  t388 = extract<63:56>(v2059)
  t389 = extract<55:48>(v2059)
  t390 = extract<47:40>(v2059)
  t391 = extract<39:32>(v2059)
  t392 = extract<31:24>(v2059)
  t393 = extract<23:16>(v2059)
  t394 = extract<15:8>(v2059)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v3488)
  t403 = extract<55:48>(v3488)
  t404 = extract<47:40>(v3488)
  t405 = extract<39:32>(v3488)
  t406 = extract<31:24>(v3488)
  t407 = extract<23:16>(v3488)
  t408 = extract<15:8>(v3488)
  t409 = extract<63:56>(v3639)
  t410 = extract<55:48>(v3639)
  t411 = extract<47:40>(v3639)
  t412 = extract<39:32>(v3639)
  t413 = extract<31:24>(v3639)
  t414 = extract<23:16>(v3639)
  t415 = extract<15:8>(v3639)
  t416 = extract<63:56>(v3800)
  t417 = extract<55:48>(v3800)
  t418 = extract<47:40>(v3800)
  t419 = extract<39:32>(v3800)
  t420 = extract<31:24>(v3800)
  t421 = extract<23:16>(v3800)
  t422 = extract<15:8>(v3800)
  t423 = extract<63:56>(v3821)
  t424 = extract<55:48>(v3821)
  t425 = extract<47:40>(v3821)
  t426 = extract<39:32>(v3821)
  t427 = extract<31:24>(v3821)
  t428 = extract<23:16>(v3821)
  t429 = extract<15:8>(v3821)
  t430 = (v3883 - v3874)
  t431 = (extract<31:0>(v3890) + zext<?>(v3899))
  t432 = extract<63:56>(v4336)
  t433 = extract<55:48>(v4336)
  t434 = extract<47:40>(v4336)
  t435 = extract<39:32>(v4336)
  t436 = extract<31:24>(v4336)
  t437 = extract<23:16>(v4336)
  t438 = extract<15:8>(v4336)
  t439 = extract<63:56>(v4773)
  t440 = extract<55:48>(v4773)
  t441 = extract<47:40>(v4773)
  t442 = extract<39:32>(v4773)
  t443 = extract<31:24>(v4773)
  t444 = extract<23:16>(v4773)
  t445 = extract<15:8>(v4773)
  t446 = extract<63:56>(v4786)
  t447 = extract<55:48>(v4786)
  t448 = extract<47:40>(v4786)
  t449 = extract<39:32>(v4786)
  t450 = extract<31:24>(v4786)
  t451 = extract<23:16>(v4786)
  t452 = extract<15:8>(v4786)
  t453 = extract<63:56>(v4812)
  t454 = extract<55:48>(v4812)
  t455 = extract<47:40>(v4812)
  t456 = extract<39:32>(v4812)
  t457 = extract<31:24>(v4812)
  t458 = extract<23:16>(v4812)
  t459 = extract<15:8>(v4812)
  t460 = extract<63:56>(v4825)
  t461 = extract<55:48>(v4825)
  t462 = extract<47:40>(v4825)
  t463 = extract<39:32>(v4825)
  t464 = extract<31:24>(v4825)
  t465 = extract<23:16>(v4825)
  t466 = extract<15:8>(v4825)
  t467 = extract<63:56>(v4838)
  t468 = extract<55:48>(v4838)
  t469 = extract<47:40>(v4838)
  t470 = extract<39:32>(v4838)
  t471 = extract<31:24>(v4838)
  t472 = extract<23:16>(v4838)
  t473 = extract<15:8>(v4838)
  t474 = extract<63:56>(v4851)
  t475 = extract<55:48>(v4851)
  t476 = extract<47:40>(v4851)
  t477 = extract<39:32>(v4851)
  t478 = extract<31:24>(v4851)
  t479 = extract<23:16>(v4851)
  t480 = extract<15:8>(v4851)
  t481 = extract<63:56>(v4868)
  t482 = extract<55:48>(v4868)
  t483 = extract<47:40>(v4868)
  t484 = extract<39:32>(v4868)
  t485 = extract<31:24>(v4868)
  t486 = extract<23:16>(v4868)
  t487 = extract<15:8>(v4868)
  t488 = (v4892 - v4899)
  t489 = (extract<31:0>(v4952) & extract<31:0>(v4720))
  t490 = extract<63:56>(v4997)
  t491 = extract<55:48>(v4997)
  t492 = extract<47:40>(v4997)
  t493 = extract<39:32>(v4997)
  t494 = extract<31:24>(v4996)
  t495 = extract<23:16>(v4996)
  t496 = extract<15:8>(v4996)
  t497 = extract<63:56>(v6107)
  t498 = extract<55:48>(v6107)
  t499 = extract<47:40>(v6107)
  t500 = extract<39:32>(v6107)
  t501 = extract<31:24>(v6107)
  t502 = extract<23:16>(v6107)
  t503 = extract<15:8>(v6107)
  t504 = extract<63:56>(v6291)
  t505 = extract<55:48>(v6291)
  t506 = extract<47:40>(v6291)
  t507 = extract<39:32>(v6291)
  t508 = extract<31:24>(v6291)
  t509 = extract<23:16>(v6291)
  t510 = extract<15:8>(v6291)
  t511 = extract<63:56>(v6325)
  t512 = extract<55:48>(v6325)
  t513 = extract<47:40>(v6325)
  t514 = extract<39:32>(v6325)
  t515 = extract<31:24>(v6325)
  t516 = extract<23:16>(v6325)
  t517 = extract<15:8>(v6325)
  t518 = extract<63:56>(v6503)
  t519 = extract<55:48>(v6503)
  t520 = extract<47:40>(v6503)
  t521 = extract<39:32>(v6503)
  t522 = extract<31:24>(v6503)
  t523 = extract<23:16>(v6503)
  t524 = extract<15:8>(v6503)
  t525 = extract<63:56>(v6661)
  t526 = extract<55:48>(v6661)
  t527 = extract<47:40>(v6661)
  t528 = extract<39:32>(v6661)
  t529 = extract<31:24>(v6661)
  t530 = extract<23:16>(v6661)
  t531 = extract<15:8>(v6661)
  t532 = (extract<31:0>(v7073) + zext<?>(v7082))
  t533 = extract<63:56>(v7545)
  t534 = extract<55:48>(v7545)
  t535 = extract<47:40>(v7545)
  t536 = extract<39:32>(v7545)
  t537 = extract<31:24>(v7545)
  t538 = extract<23:16>(v7545)
  t539 = extract<15:8>(v7545)
  t540 = extract<63:56>(v7558)
  t541 = extract<55:48>(v7558)
  t542 = extract<47:40>(v7558)
  t543 = extract<39:32>(v7558)
  t544 = extract<31:24>(v7558)
  t545 = extract<23:16>(v7558)
  t546 = extract<15:8>(v7558)
  t547 = extract<63:56>(v7571)
  t548 = extract<55:48>(v7571)
  t549 = extract<47:40>(v7571)
  t550 = extract<39:32>(v7571)
  t551 = extract<31:24>(v7571)
  t552 = extract<23:16>(v7571)
  t553 = extract<15:8>(v7571)
  t554 = extract<63:56>(v7584)
  t555 = extract<55:48>(v7584)
  t556 = extract<47:40>(v7584)
  t557 = extract<39:32>(v7584)
  t558 = extract<31:24>(v7584)
  t559 = extract<23:16>(v7584)
  t560 = extract<15:8>(v7584)
  t561 = extract<63:56>(v7170)
  t562 = extract<55:48>(v7170)
  t563 = extract<47:40>(v7170)
  t564 = extract<39:32>(v7170)
  t565 = extract<31:24>(v7170)
  t566 = extract<23:16>(v7170)
  t567 = extract<15:8>(v7170)
  t568 = extract<63:56>(v7731)
  t569 = extract<55:48>(v7731)
  t570 = extract<47:40>(v7731)
  t571 = extract<39:32>(v7731)
  t572 = extract<31:24>(v7731)
  t573 = extract<23:16>(v7731)
  t574 = extract<15:8>(v7731)
  t575 = extract<63:56>(v7762)
  t576 = extract<55:48>(v7762)
  t577 = extract<47:40>(v7762)
  t578 = extract<39:32>(v7762)
  t579 = extract<31:24>(v7762)
  t580 = extract<23:16>(v7762)
  t581 = extract<15:8>(v7762)
  t582 = extract<63:56>(v7794)
  t583 = extract<55:48>(v7794)
  t584 = extract<47:40>(v7794)
  t585 = extract<39:32>(v7794)
  t586 = extract<31:24>(v7794)
  t587 = extract<23:16>(v7794)
  t588 = extract<15:8>(v7794)
  t589 = extract<63:56>(v8017)
  t590 = extract<55:48>(v8017)
  t591 = extract<47:40>(v8017)
  t592 = extract<39:32>(v8017)
  t593 = extract<31:24>(v8017)
  t594 = extract<23:16>(v8017)
  t595 = extract<15:8>(v8017)
  t596 = extract<63:56>(v8155)
  t597 = extract<55:48>(v8155)
  t598 = extract<47:40>(v8155)
  t599 = extract<39:32>(v8155)
  t600 = extract<31:24>(v8155)
  t601 = extract<23:16>(v8155)
  t602 = extract<15:8>(v8155)
  t603 = extract<63:56>(v8512)
  t604 = extract<55:48>(v8512)
  t605 = extract<47:40>(v8512)
  t606 = extract<39:32>(v8512)
  t607 = extract<31:24>(v8512)
  t608 = extract<23:16>(v8512)
  t609 = extract<15:8>(v8512)
  t610 = extract<63:56>(v8488)
  t611 = extract<55:48>(v8488)
  t612 = extract<47:40>(v8488)
  t613 = extract<39:32>(v8488)
  t614 = extract<31:24>(v8488)
  t615 = extract<23:16>(v8488)
  t616 = extract<15:8>(v8488)
  t617 = extract<63:56>(v8510)
  t618 = extract<55:48>(v8510)
  t619 = extract<47:40>(v8510)
  t620 = extract<39:32>(v8510)
  t621 = extract<31:24>(v8510)
  t622 = extract<23:16>(v8510)
  t623 = extract<15:8>(v8510)
  t624 = extract<63:56>(v8486)
  t625 = extract<55:48>(v8486)
  t626 = extract<47:40>(v8486)
  t627 = extract<39:32>(v8486)
  t628 = extract<31:24>(v8486)
  t629 = extract<23:16>(v8486)
  t630 = extract<15:8>(v8486)
  t631 = extract<63:56>(v8496)
  t632 = extract<55:48>(v8496)
  t633 = extract<47:40>(v8496)
  t634 = extract<39:32>(v8496)
  t635 = extract<31:24>(v8496)
  t636 = extract<23:16>(v8496)
  t637 = extract<15:8>(v8496)
  t638 = extract<63:56>(v8528)
  t639 = extract<55:48>(v8528)
  t640 = extract<47:40>(v8528)
  t641 = extract<39:32>(v8528)
  t642 = extract<31:24>(v8528)
  t643 = extract<23:16>(v8528)
  t644 = extract<15:8>(v8528)
  t645 = extract<63:56>(v8518)
  t646 = extract<55:48>(v8518)
  t647 = extract<47:40>(v8518)
  t648 = extract<39:32>(v8518)
  t649 = extract<31:24>(v8518)
  t650 = extract<23:16>(v8518)
  t651 = extract<15:8>(v8518)
  t652 = extract<63:56>(v8526)
  t653 = extract<55:48>(v8526)
  t654 = extract<47:40>(v8526)
  t655 = extract<39:32>(v8526)
  t656 = extract<31:24>(v8526)
  t657 = extract<23:16>(v8526)
  t658 = extract<15:8>(v8526)
  t659 = extract<31:0>(v8476)
  t660 = extract<63:56>(v8682)
  t661 = extract<55:48>(v8682)
  t662 = extract<47:40>(v8682)
  t663 = extract<39:32>(v8682)
  t664 = extract<31:24>(v8682)
  t665 = extract<23:16>(v8682)
  t666 = extract<15:8>(v8682)
  t667 = extract<63:56>(v8482)
  t668 = extract<55:48>(v8482)
  t669 = extract<47:40>(v8482)
  t670 = extract<39:32>(v8482)
  t671 = extract<31:24>(v8482)
  t672 = extract<23:16>(v8482)
  t673 = extract<15:8>(v8482)
  t674 = extract<63:56>(v8733)
  t675 = extract<55:48>(v8733)
  t676 = extract<47:40>(v8733)
  t677 = extract<39:32>(v8733)
  t678 = extract<31:24>(v8733)
  t679 = extract<23:16>(v8733)
  t680 = extract<15:8>(v8733)
  t681 = extract<63:56>(v8739)
  t682 = extract<55:48>(v8739)
  t683 = extract<47:40>(v8739)
  t684 = extract<39:32>(v8739)
  t685 = extract<31:24>(v8739)
  t686 = extract<23:16>(v8739)
  t687 = extract<15:8>(v8739)
  t688 = extract<63:56>(v8730)
  t689 = extract<55:48>(v8730)
  t690 = extract<47:40>(v8730)
  t691 = extract<39:32>(v8730)
  t692 = extract<31:24>(v8730)
  t693 = extract<23:16>(v8730)
  t694 = extract<15:8>(v8730)
  t695 = extract<63:56>(v8721)
  t696 = extract<55:48>(v8721)
  t697 = extract<47:40>(v8721)
  t698 = extract<39:32>(v8721)
  t699 = extract<31:24>(v8721)
  t700 = extract<23:16>(v8721)
  t701 = extract<15:8>(v8721)
  t702 = extract<63:56>(v8506)
  t703 = extract<55:48>(v8506)
  t704 = extract<47:40>(v8506)
  t705 = extract<39:32>(v8506)
  t706 = extract<31:24>(v8506)
  t707 = extract<23:16>(v8506)
  t708 = extract<15:8>(v8506)
  t709 = extract<63:56>(v8736)
  t710 = extract<55:48>(v8736)
  t711 = extract<47:40>(v8736)
  t712 = extract<39:32>(v8736)
  t713 = extract<31:24>(v8736)
  t714 = extract<23:16>(v8736)
  t715 = extract<15:8>(v8736)
  t716 = extract<63:56>(v8742)
  t717 = extract<55:48>(v8742)
  t718 = extract<47:40>(v8742)
  t719 = extract<39:32>(v8742)
  t720 = extract<31:24>(v8742)
  t721 = extract<23:16>(v8742)
  t722 = extract<15:8>(v8742)
  t723 = extract<63:56>(v8724)
  t724 = extract<55:48>(v8724)
  t725 = extract<47:40>(v8724)
  t726 = extract<39:32>(v8724)
  t727 = extract<31:24>(v8724)
  t728 = extract<23:16>(v8724)
  t729 = extract<15:8>(v8724)
  t730 = extract<63:56>(v9090)
  t731 = extract<55:48>(v9090)
  t732 = extract<47:40>(v9090)
  t733 = extract<39:32>(v9090)
  t734 = extract<31:24>(v9090)
  t735 = extract<23:16>(v9090)
  t736 = extract<15:8>(v9090)
  t737 = extract<63:56>(v8727)
  t738 = extract<55:48>(v8727)
  t739 = extract<47:40>(v8727)
  t740 = extract<39:32>(v8727)
  t741 = extract<31:24>(v8727)
  t742 = extract<23:16>(v8727)
  t743 = extract<15:8>(v8727)
  t744 = extract<63:56>(v8689)
  t745 = extract<55:48>(v8689)
  t746 = extract<47:40>(v8689)
  t747 = extract<39:32>(v8689)
  t748 = extract<31:24>(v8689)
  t749 = extract<23:16>(v8689)
  t750 = extract<15:8>(v8689)
  t751 = extract<31:0>(v9479)
  t752 = (v9518 & 0x1fffffff)
  t753 = extract<31:0>((0x101 + v9479))
  t754 = (v9529 & 0x1fffffff)
  t755 = extract<63:56>(v9479)
  t756 = extract<55:48>(v9479)
  t757 = extract<47:40>(v9479)
  t758 = extract<39:32>(v9479)
  t759 = extract<31:24>(v9479)
  t760 = extract<23:16>(v9479)
  t761 = extract<15:8>(v9479)
  t762 = extract<31:0>(v9555)
  t763 = (v9562 & 0x1fffffff)
  t764 = (v9532 - v9521)
  t765 = (extract<31:0>(v9555) + zext<?>(v9575))
  t766 = (v9581 & 0x1fffffff)
  t767 = (v9605 - v9565)
  t768 = (extract<7:0>(v9629) + zext<?>(v9638))
  t769 = zext<?>(v9652)
  t770 = extract<63:56>(v9719)
  t771 = extract<55:48>(v9719)
  t772 = extract<47:40>(v9719)
  t773 = extract<39:32>(v9719)
  t774 = extract<31:24>(v9719)
  t775 = extract<23:16>(v9719)
  t776 = extract<15:8>(v9719)
  t777 = extract<63:56>(v9736)
  t778 = extract<55:48>(v9736)
  t779 = extract<47:40>(v9736)
  t780 = extract<39:32>(v9736)
  t781 = extract<31:24>(v9736)
  t782 = extract<23:16>(v9736)
  t783 = extract<15:8>(v9736)
  t784 = extract<63:56>(v9749)
  t785 = extract<55:48>(v9749)
  t786 = extract<47:40>(v9749)
  t787 = extract<39:32>(v9749)
  t788 = extract<31:24>(v9749)
  t789 = extract<23:16>(v9749)
  t790 = extract<15:8>(v9749)
  t791 = extract<63:56>(v9801)
  t792 = extract<55:48>(v9801)
  t793 = extract<47:40>(v9801)
  t794 = extract<39:32>(v9801)
  t795 = extract<31:24>(v9801)
  t796 = extract<23:16>(v9801)
  t797 = extract<15:8>(v9801)
  t798 = extract<63:56>(v9814)
  t799 = extract<55:48>(v9814)
  t800 = extract<47:40>(v9814)
  t801 = extract<39:32>(v9814)
  t802 = extract<31:24>(v9814)
  t803 = extract<23:16>(v9814)
  t804 = extract<15:8>(v9814)
  t805 = extract<63:56>(v9827)
  t806 = extract<55:48>(v9827)
  t807 = extract<47:40>(v9827)
  t808 = extract<39:32>(v9827)
  t809 = extract<31:24>(v9827)
  t810 = extract<23:16>(v9827)
  t811 = extract<15:8>(v9827)
  t812 = extract<63:56>(v9840)
  t813 = extract<55:48>(v9840)
  t814 = extract<47:40>(v9840)
  t815 = extract<39:32>(v9840)
  t816 = extract<31:24>(v9840)
  t817 = extract<23:16>(v9840)
  t818 = extract<15:8>(v9840)
  t819 = (v15352 - v15359)
  t820 = (extract<31:0>(v15376) & extract<31:0>(v15301))
  t821 = extract<63:56>(v15421)
  t822 = extract<55:48>(v15421)
  t823 = extract<47:40>(v15421)
  t824 = extract<39:32>(v15421)
  t825 = extract<31:24>(v15420)
  t826 = extract<23:16>(v15420)
  t827 = extract<15:8>(v15420)
  t828 = extract<63:56>(v15572)
  t829 = extract<55:48>(v15572)
  t830 = extract<47:40>(v15572)
  t831 = extract<39:32>(v15572)
  t832 = extract<31:24>(v15572)
  t833 = extract<23:16>(v15572)
  t834 = extract<15:8>(v15572)
  t835 = extract<63:56>(v15672)
  t836 = extract<55:48>(v15672)
  t837 = extract<47:40>(v15672)
  t838 = extract<39:32>(v15672)
  t839 = extract<31:24>(v15672)
  t840 = extract<23:16>(v15672)
  t841 = extract<15:8>(v15672)
  t842 = extract<63:56>(v15695)
  t843 = extract<55:48>(v15695)
  t844 = extract<47:40>(v15695)
  t845 = extract<39:32>(v15695)
  t846 = extract<31:24>(v15695)
  t847 = extract<23:16>(v15695)
  t848 = extract<15:8>(v15695)
  t849 = extract<63:56>(v15773)
  t850 = extract<55:48>(v15773)
  t851 = extract<47:40>(v15773)
  t852 = extract<39:32>(v15773)
  t853 = extract<31:24>(v15773)
  t854 = extract<23:16>(v15773)
  t855 = extract<15:8>(v15773)
  t856 = extract<63:56>(v19485)
  t857 = extract<55:48>(v19485)
  t858 = extract<47:40>(v19485)
  t859 = extract<39:32>(v19485)
  t860 = extract<31:24>(v19485)
  t861 = extract<23:16>(v19485)
  t862 = extract<15:8>(v19485)
  t863 = extract<63:56>(v19837)
  t864 = extract<55:48>(v19837)
  t865 = extract<47:40>(v19837)
  t866 = extract<39:32>(v19837)
  t867 = extract<31:24>(v19837)
  t868 = extract<23:16>(v19837)
  t869 = extract<15:8>(v19837)
  t870 = extract<63:56>(v20423)
  t871 = extract<55:48>(v20423)
  t872 = extract<47:40>(v20423)
  t873 = extract<39:32>(v20423)
  t874 = extract<31:24>(v20423)
  t875 = extract<23:16>(v20423)
  t876 = extract<15:8>(v20423)
  t877 = extract<63:56>(v20942)
  t878 = extract<55:48>(v20942)
  t879 = extract<47:40>(v20942)
  t880 = extract<39:32>(v20942)
  t881 = extract<31:24>(v20942)
  t882 = extract<23:16>(v20942)
  t883 = extract<15:8>(v20942)
  t884 = extract<31:0>(v20970)
  t885 = extract<63:56>(v22110)
  t886 = extract<55:48>(v22110)
  t887 = extract<47:40>(v22110)
  t888 = extract<39:32>(v22110)
  t889 = extract<31:24>(v22110)
  t890 = extract<23:16>(v22110)
  t891 = extract<15:8>(v22110)
  t892 = extract<63:56>(v22735)
  t893 = extract<55:48>(v22735)
  t894 = extract<47:40>(v22735)
  t895 = extract<39:32>(v22735)
  t896 = extract<31:24>(v22735)
  t897 = extract<23:16>(v22735)
  t898 = extract<15:8>(v22735)
  t899 = extract<63:56>(v22897)
  t900 = extract<55:48>(v22897)
  t901 = extract<47:40>(v22897)
  t902 = extract<39:32>(v22897)
  t903 = extract<31:24>(v22897)
  t904 = extract<23:16>(v22897)
  t905 = extract<15:8>(v22897)
  t906 = extract<63:56>(v22910)
  t907 = extract<55:48>(v22910)
  t908 = extract<47:40>(v22910)
  t909 = extract<39:32>(v22910)
  t910 = extract<31:24>(v22910)
  t911 = extract<23:16>(v22910)
  t912 = extract<15:8>(v22910)
  t913 = extract<63:56>(v22923)
  t914 = extract<55:48>(v22923)
  t915 = extract<47:40>(v22923)
  t916 = extract<39:32>(v22923)
  t917 = extract<31:24>(v22923)
  t918 = extract<23:16>(v22923)
  t919 = extract<15:8>(v22923)
  t920 = extract<63:56>(v22936)
  t921 = extract<55:48>(v22936)
  t922 = extract<47:40>(v22936)
  t923 = extract<39:32>(v22936)
  t924 = extract<31:24>(v22936)
  t925 = extract<23:16>(v22936)
  t926 = extract<15:8>(v22936)
  t927 = extract<63:56>(v22962)
  t928 = extract<55:48>(v22962)
  t929 = extract<47:40>(v22962)
  t930 = extract<39:32>(v22962)
  t931 = extract<31:24>(v22962)
  t932 = extract<23:16>(v22962)
  t933 = extract<15:8>(v22962)
  t934 = extract<63:56>(v22453)
  t935 = extract<55:48>(v22453)
  t936 = extract<47:40>(v22453)
  t937 = extract<39:32>(v22453)
  t938 = extract<31:24>(v22453)
  t939 = extract<23:16>(v22453)
  t940 = extract<15:8>(v22453)
  t941 = extract<63:56>(v23125)
  t942 = extract<55:48>(v23125)
  t943 = extract<47:40>(v23125)
  t944 = extract<39:32>(v23125)
  t945 = extract<31:24>(v23125)
  t946 = extract<23:16>(v23125)
  t947 = extract<15:8>(v23125)
  t948 = extract<63:56>(v23267)
  t949 = extract<55:48>(v23267)
  t950 = extract<47:40>(v23267)
  t951 = extract<39:32>(v23267)
  t952 = extract<31:24>(v23267)
  t953 = extract<23:16>(v23267)
  t954 = extract<15:8>(v23267)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14278da2f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a07dc1: mov rbp, rsp
    rbp = v2770;

    // 0x141a07dcb: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141a07dd3: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141a07ddb: mov r9, r12
    r9 = v2673;

    // 0x141a07e34: mov r11, r8
    r11 = v2882;

    // 0x141a07e37: imul r11, rsi
    r11 = v2890;

    // 0x141a07e69: mov rsi, rdx
    rsi = v2792;

    // 0x141a07e6c: mov r14, rdx
    r14 = v2792;

    // 0x141a07e97: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x141a07eb2: mov rdi, rsi
    rdi = v3016;

    // 0x141a07eb5: xor rdi, rdx
    rdi = v3018;

    // 0x141a07ebc: mov rcx, rdi
    rcx = v3029;

    // 0x141a07ec3: mov r9, rdi
    r9 = v3029;

    // 0x141a07ed0: mov r15, r9
    r15 = v3058;

    // 0x141a07edd: mov r10, rsi
    r10 = v3016;

    // 0x141a07ee0: xor r10, r9
    r10 = v3067;

    // 0x141a07ee7: mov rcx, r10
    rcx = v3078;

    // 0x141a07eee: mov rdi, r10
    rdi = v3078;

    // 0x141a07f10: mov r9, rsi
    r9 = v3016;

    // 0x141a07f17: xor r9, rdx
    r9 = v3129;

    // 0x141a07f1e: mov rcx, r9
    rcx = v3151;

    // 0x141a07f25: mov r10, r9
    r10 = v3151;

    // 0x141a07f43: mov rax, r15
    rax = v3107;

    // 0x141a07f68: mov r15, r14
    r15 = v2944;

    // 0x141a07f71: or r9, rcx
    r9 = v3182;

    // 0x141a07f81: xor rsi, r9
    rsi = v3279;

    // 0x141a07f88: mov rcx, rsi
    rcx = v3288;

    // 0x141a07f8f: mov r14, rsi
    r14 = v3288;

    // 0x141a07fba: mov rdx, rcx
    rdx = v3349;

    // 0x141a07fbd: mov rcx, rdi
    rcx = v3231;

    // 0x141a07fd3: imul r13, rdx
    r13 = v2995;

    // 0x141a07fd7: mov r10, rdx
    r10 = v3356;

    // 0x141a07fdd: mov rdi, qword ptr [rbp - 8]
    rdi = v2927;

    // 0x141a07fe1: imul rcx, rdi
    rcx = v3392;

    // 0x141a08008: mov rax, r12
    rax = v3457;

    // 0x141a08025: mov r13, qword ptr [rbp - 0x88]
    r13 = v2673;

    // 0x141a0802c: mov r9, qword ptr [r13 + 0x158]
    r9 = v2059;

    // 0x141a08033: xor rdx, r9
    rdx = t1;

    // 0x141a0803e: mov rsi, rdx
    rsi = v3490;

    // 0x141a08041: shl rsi, cl
    rsi = t2;

    // 0x141a08050: shr rdx, cl
    rdx = t3;

    // 0x141a08053: add rax, r8
    rax = v3465;

    // 0x141a0805a: or rdx, rsi
    rdx = t4;

    // 0x141a0806a: imul rax, r9
    rax = t5;

    // 0x141a08089: add rax, rcx
    rax = t6;

    // 0x141a08096: add rax, rcx
    rax = t7;

    // 0x141a08099: add rax, rdx
    rax = t8;

    // 0x141a0809c: mov rsi, rax
    rsi = v3639;

    // 0x141a080b3: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2390;

    // 0x141a080c1: mov rax, r15
    rax = v3671;

    // 0x141a080e7: imul rax, rcx
    rax = v3704;

    // 0x141a08102: mov rcx, rdx
    rcx = v3669;

    // 0x141a08125: imul rcx, r9
    rcx = t9;

    // 0x141a08130: imul rsi, rdi
    rsi = v3647;

    // 0x141a08134: mov r12, rdi
    r12 = v3400;

    // 0x141a08137: add rsi, rcx
    rsi = t10;

    // 0x141a0813e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2849;

    // 0x141a08142: imul rax, rdx
    rax = v3783;

    // 0x141a0814d: mov rcx, r8
    rcx = v3846;

    // 0x141a08153: mov rdi, r15
    rdi = v3671;

    // 0x141a08159: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141a0816a: mov r11, rsi
    r11 = v3868;

    // 0x141a0816d: and r11, r15
    r11 = t11;

    // 0x141a08170: lea r9, [rsi + 0xd8]
    r9 = t12;

    // 0x141a08177: and r9, r15
    r9 = t13;

    // 0x141a0817a: shr rsi, 0x2a
    rsi = t14;

    // 0x141a08181: adc esi, 0
    rsi = t15;

    // 0x141a08184: shl rsi, 0x2a
    rsi = t16;

    // 0x141a08188: sub r9, r8
    r9 = t17;

    // 0x141a0818b: mov r11, r8
    r11 = v3846;

    // 0x141a0818e: add r9, rsi
    r9 = t18;

    // 0x141a08191: imul r9, r10
    r9 = v3931;

    // 0x141a08195: add r9, rcx
    r9 = t19;

    // 0x141a08198: imul r9, r12
    r9 = v3943;

    // 0x141a0819c: add r9, rax
    r9 = t20;

    // 0x141a081ac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2946;

    // 0x141a081c0: imul r13, r10
    r13 = v3984;

    // 0x141a081c4: mov r8, r10
    r8 = v3390;

    // 0x141a08229: imul r10, rdx
    r10 = v4079;

    // 0x141a08230: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3231;

    // 0x141a08244: imul rsi, r8
    rsi = v4106;

    // 0x141a0824b: imul rax, r12
    rax = v4150;

    // 0x141a0827a: add r10, rsi
    r10 = v4205;

    // 0x141a082b5: imul rax, rdx
    rax = v4275;

    // 0x141a082d9: imul rsi, r12
    rsi = v4314;

    // 0x141a082e4: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x141a082eb: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x141a082f9: sub rcx, rax
    rcx = t21;

    // 0x141a082fc: sub rcx, rsi
    rcx = t22;

    // 0x141a08309: add rdi, rcx
    rdi = t23;

    // 0x141a08320: mov rbx, r14
    rbx = v3423;

    // 0x141a08327: add rcx, rdi
    rcx = v4385;

    // 0x141a0833b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3800;

    // 0x141a08342: mov rdi, rdx
    rdi = v4431;

    // 0x141a08345: xor rdi, rax
    rdi = t24;

    // 0x141a08348: imul rdi, rax
    rdi = t25;

    // 0x141a0834c: mov rcx, rdi
    rcx = v4442;

    // 0x141a0834f: shr rcx, 0x3c
    rcx = t26;

    // 0x141a08353: mov rsi, rdi
    rsi = v4442;

    // 0x141a08356: shr rsi, 0x20
    rsi = t27;

    // 0x141a0835a: shr rsi, cl
    rsi = t28;

    // 0x141a08367: mov r11, rdx
    r11 = v4431;

    // 0x141a0836a: xor r11, r8
    r11 = t29;

    // 0x141a0836d: imul r11, r8
    r11 = t30;

    // 0x141a08371: mov rcx, r11
    rcx = v4482;

    // 0x141a08374: shr rcx, 0x3c
    rcx = t31;

    // 0x141a08378: mov r14, r11
    r14 = v4482;

    // 0x141a0837b: shr r14, 0x20
    r14 = t32;

    // 0x141a0837f: shr r14, cl
    r14 = t33;

    // 0x141a08382: xor rsi, rdi
    rsi = t34;

    // 0x141a08385: imul rsi, rax
    rsi = t35;

    // 0x141a08389: xor r14, r11
    r14 = t36;

    // 0x141a0838c: imul r14, r8
    r14 = t37;

    // 0x141a08390: xor r14, rsi
    r14 = t38;

    // 0x141a0839d: add r10, r14
    r10 = t39;

    // 0x141a083aa: mov r8, rdx
    r8 = v4431;

    // 0x141a083ad: xor r8, rax
    r8 = t40;

    // 0x141a083b0: imul r8, rax
    r8 = t41;

    // 0x141a083b4: mov rcx, r8
    rcx = v4561;

    // 0x141a083b7: shr rcx, 0x3c
    rcx = t42;

    // 0x141a083bb: mov r11, r8
    r11 = v4561;

    // 0x141a083be: shr r11, 0x20
    r11 = t43;

    // 0x141a083c2: shr r11, cl
    r11 = t44;

    // 0x141a083c5: xor r11, r8
    r11 = t45;

    // 0x141a083c8: imul r11, rax
    r11 = t46;

    // 0x141a083cc: xor r11, rsi
    r11 = t47;

    // 0x141a083d9: xor r8, r11
    r8 = t48;

    // 0x141a083e6: mov r11, rdx
    r11 = v4431;

    // 0x141a083e9: xor r11, rdi
    r11 = t49;

    // 0x141a083ec: imul r11, rdi
    r11 = t50;

    // 0x141a083f0: mov rcx, r11
    rcx = v4628;

    // 0x141a083f3: shr rcx, 0x3c
    rcx = t51;

    // 0x141a083f7: mov r14, r11
    r14 = v4628;

    // 0x141a083fa: shr r14, 0x20
    r14 = t52;

    // 0x141a083fe: shr r14, cl
    r14 = t53;

    // 0x141a08401: xor r14, r11
    r14 = t54;

    // 0x141a08404: imul r14, rdi
    r14 = t55;

    // 0x141a08408: xor r14, rsi
    r14 = t56;

    // 0x141a08415: xor rcx, r14
    rcx = t57;

    // 0x141a08418: lea r14, [r9 + rbp]
    r14 = t58;

    // 0x141a0841c: add r14, -0xd0
    r14 = t59;

    // 0x141a08423: neg r9
    r9 = t60;

    // 0x141a0842c: or rcx, r8
    rcx = t61;

    // 0x141a0842f: sete dil
    rdi = t62;

    // 0x141a0843d: xor rdx, r12
    rdx = t63;

    // 0x141a08440: imul rdx, r12
    rdx = t64;

    // 0x141a08444: mov rcx, rdx
    rcx = v4731;

    // 0x141a08447: shr rcx, 0x3c
    rcx = t65;

    // 0x141a0844b: mov rax, rdx
    rax = v4731;

    // 0x141a0844e: shr rax, 0x20
    rax = t66;

    // 0x141a08452: shr rax, cl
    rax = t67;

    // 0x141a08455: mov r8, qword ptr [r15]
    r8 = v2710;

    // 0x141a0845f: mov r8, qword ptr [r15 + 8]
    r8 = v2048;

    // 0x141a08467: mov r8, qword ptr [r15 + 0x30]
    r8 = v2050;

    // 0x141a0847a: mov rbx, qword ptr [r15 + 0xe8]
    rbx = v2051;

    // 0x141a08488: mov rbx, qword ptr [r15 + 0x120]
    rbx = v2057;

    // 0x141a08496: mov r8, qword ptr [r15 + 0x150]
    r8 = v2403;

    // 0x141a084a1: mov r15, qword ptr [r15 + 0x170]
    r15 = v2049;

    // 0x141a084b9: mov r8, qword ptr [rbp - 0x30]
    r8 = v3551;

    // 0x141a084bd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3821;

    // 0x141a084c5: xor rax, rdx
    rax = t68;

    // 0x141a084c8: imul rax, r12
    rax = t69;

    // 0x141a084cc: xor rax, rsi
    rax = t70;

    // 0x141a084e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3735;

    // 0x141a08508: sete dl
    rdx = t71;

    // 0x141a0850b: mov rbx, rdx
    rbx = v4950;

    // 0x141a08518: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3003;

    // 0x141a0851f: mov rsi, r13
    rsi = v4956;

    // 0x141a08522: xor rsi, rdx
    rsi = v4954;

    // 0x141a08529: mov rcx, rsi
    rcx = v4967;

    // 0x141a08530: mov r9, rsi
    r9 = v4967;

    // 0x141a08537: shr r9, cl
    r9 = v4982;

    // 0x141a0853a: and ebx, edi
    rbx = t72;

    // 0x141a08554: mov rdi, r13
    rdi = v4956;

    // 0x141a08557: xor rdi, rsi
    rdi = v5026;

    // 0x141a0855e: mov rcx, rdi
    rcx = v5037;

    // 0x141a08565: mov rdx, rdi
    rdx = v5037;

    // 0x141a08586: mov r8, rcx
    r8 = v5086;

    // 0x141a0859a: mov rdi, r13
    rdi = v4956;

    // 0x141a0859d: xor rdi, rsi
    rdi = v5106;

    // 0x141a085a4: mov rcx, rdi
    rcx = v5117;

    // 0x141a085ab: mov r9, rdi
    r9 = v5117;

    // 0x141a085cc: mov rsi, rcx
    rsi = v5166;

    // 0x141a085d6: imul r10, rbx
    r10 = t73;

    // 0x141a085da: mov r11, qword ptr [rbp - 0x98]
    r11 = v2794;

    // 0x141a085e4: mov r15, qword ptr [rbp - 0x10]
    r15 = v2849;

    // 0x141a085f9: sub r9, r10
    r9 = t74;

    // 0x141a085fc: add r9, 0xe2c58
    r9 = t75;

    // 0x141a08603: imul r9, rcx
    r9 = v5224;

    // 0x141a08607: mov rcx, r8
    rcx = v5093;

    // 0x141a0860d: sete bl
    rbx = t76;

    // 0x141a0861a: mov rdi, r13
    rdi = v4956;

    // 0x141a0861d: xor rdi, rsi
    rdi = v5247;

    // 0x141a08624: mov rcx, rdi
    rcx = v5258;

    // 0x141a0862b: mov r14, rdi
    r14 = v5258;

    // 0x141a08635: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4036;

    // 0x141a08639: mov r8, qword ptr [rbp - 0x18]
    r8 = v4799;

    // 0x141a08648: mov rax, r15
    rax = v5194;

    // 0x141a08671: mov rsi, rcx
    rsi = v5355;

    // 0x141a08682: mov rdi, r13
    rdi = v4956;

    // 0x141a08685: xor rdi, rax
    rdi = v5375;

    // 0x141a0868c: mov rcx, rdi
    rcx = v5386;

    // 0x141a08693: mov r14, rdi
    r14 = v5386;

    // 0x141a086ab: add r9, r10
    r9 = t77;

    // 0x141a086ae: mov rcx, r14
    rcx = v5426;

    // 0x141a086b1: sub rcx, r9
    rcx = t78;

    // 0x141a086be: add r8, rcx
    r8 = t79;

    // 0x141a086c5: add r8, r9
    r8 = v5444;

    // 0x141a086cb: mov rcx, qword ptr [rbp - 8]
    rcx = v2927;

    // 0x141a086d2: mov r13, qword ptr [rbp - 0x38]
    r13 = v3390;

    // 0x141a086e7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3016;

    // 0x141a086eb: xor rsi, rdx
    rsi = v5515;

    // 0x141a086f2: mov rcx, rsi
    rcx = v5526;

    // 0x141a086f9: mov rdi, rsi
    rdi = v5526;

    // 0x141a08718: sub rsi, r8
    rsi = t80;

    // 0x141a08723: imul rsi, rax
    rsi = v5575;

    // 0x141a08727: sub rdi, r8
    rdi = t81;

    // 0x141a0872a: sub rdi, rsi
    rdi = t82;

    // 0x141a08737: mov rax, qword ptr [rbp - 0x18]
    rax = v4799;

    // 0x141a0873b: mov r14, rax
    r14 = v5618;

    // 0x141a08745: mov rcx, r14
    rcx = v5629;

    // 0x141a0874c: mov rbx, r14
    rbx = v5629;

    // 0x141a08760: add r9, rdi
    r9 = t83;

    // 0x141a08774: mov r14, rax
    r14 = v5618;

    // 0x141a0877e: mov rcx, r14
    rcx = v5690;

    // 0x141a08785: mov rdi, r14
    rdi = v5690;

    // 0x141a087a3: mov r14, rax
    r14 = v5618;

    // 0x141a087ad: mov rcx, r14
    rcx = v5748;

    // 0x141a087b4: mov r12, r14
    r12 = v5748;

    // 0x141a087ef: mov r12, rax
    r12 = v5618;

    // 0x141a087f2: mov r10, rax
    r10 = v5618;

    // 0x141a087fc: mov rcx, r10
    rcx = v5833;

    // 0x141a08803: mov r14, r10
    r14 = v5833;

    // 0x141a08824: imul r9, r13
    r9 = v5660;

    // 0x141a0882b: mov rax, qword ptr [rbp - 0x70]
    rax = v3423;

    // 0x141a08832: lea rdi, [rsi + r9]
    rdi = t84;

    // 0x141a08836: add rdi, r8
    rdi = t85;

    // 0x141a08843: sub r14, rdi
    r14 = t86;

    // 0x141a08867: mov r15, r12
    r15 = v5822;

    // 0x141a08871: mov rcx, r15
    rcx = v5968;

    // 0x141a08878: mov r12, r15
    r12 = v5968;

    // 0x141a0888e: sub r12, r8
    r12 = t87;

    // 0x141a08891: sub r12, rsi
    r12 = t88;

    // 0x141a08894: sub r12, r9
    r12 = t89;

    // 0x141a08897: sub r12, r14
    r12 = v6038;

    // 0x141a088a4: add rax, r12
    rax = t90;

    // 0x141a088a7: add rdi, qword ptr [rbp - 0xc0]
    rdi = t91;

    // 0x141a088ae: add rdi, r14
    rdi = v6064;

    // 0x141a088bb: add rcx, rdi
    rcx = t92;

    // 0x141a088c2: mov rsi, rdx
    rsi = v5997;

    // 0x141a088c9: add rcx, rax
    rcx = v6082;

    // 0x141a088d9: mov rax, qword ptr [rbp - 0x48]
    rax = v4920;

    // 0x141a088e0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4336;

    // 0x141a088e7: sub rax, rcx
    rax = t93;

    // 0x141a088ea: mov r9, qword ptr [rbp - 0x30]
    r9 = v5196;

    // 0x141a088ee: imul rax, r9
    rax = v6154;

    // 0x141a088f2: add rax, rcx
    rax = t94;

    // 0x141a088f5: mov r8, qword ptr [rbp - 0x20]
    r8 = v4773;

    // 0x141a088f9: sub r8, rax
    r8 = t95;

    // 0x141a088fc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5355;

    // 0x141a08900: mov r10, qword ptr [rbp - 0x40]
    r10 = v5583;

    // 0x141a08904: or rdx, r10
    rdx = v6188;

    // 0x141a08907: mov rcx, rdx
    rcx = v6190;

    // 0x141a0890a: mov r14, rdx
    r14 = v6190;

    // 0x141a0890d: imul rcx, r8
    rcx = v6178;

    // 0x141a0891e: sub rdx, rax
    rdx = t96;

    // 0x141a08921: sub rdx, rcx
    rdx = t97;

    // 0x141a0892e: add rdi, rdx
    rdi = t98;

    // 0x141a08931: add rax, rcx
    rax = t99;

    // 0x141a08934: mov rdx, r8
    rdx = v6178;

    // 0x141a0893a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5497;

    // 0x141a0893e: imul rdi, rbx
    rdi = v6232;

    // 0x141a08942: add rax, rdi
    rax = t100;

    // 0x141a08945: sub rdx, rdi
    rdx = t101;

    // 0x141a08948: or rsi, r13
    rsi = v5924;

    // 0x141a0894f: add rdx, rax
    rdx = v6264;

    // 0x141a08963: mov r12, r11
    r12 = v5190;

    // 0x141a08970: mov r11, qword ptr [rbp - 0x28]
    r11 = v4838;

    // 0x141a08974: imul rdx, r11
    rdx = t102;

    // 0x141a08978: mov rax, rdx
    rax = v6325;

    // 0x141a0897b: mov r8, rdx
    r8 = v6325;

    // 0x141a08985: sub rax, rcx
    rax = t103;

    // 0x141a08992: add rax, rdx
    rax = t104;

    // 0x141a08995: imul rax, r9
    rax = v6354;

    // 0x141a08999: add rax, rcx
    rax = t105;

    // 0x141a0899c: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4786;

    // 0x141a089a3: sub r9, rax
    r9 = t106;

    // 0x141a089a6: add r9, rdx
    r9 = t107;

    // 0x141a089a9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2944;

    // 0x141a089ad: sub rdx, rax
    rdx = t108;

    // 0x141a089b0: add rdx, qword ptr [rbp - 0x80]
    rdx = t109;

    // 0x141a089b4: mov rcx, r14
    rcx = v6199;

    // 0x141a089b7: mov r13, r14
    r13 = v6199;

    // 0x141a089be: imul rcx, r9
    rcx = v6384;

    // 0x141a089c2: sub rdx, rcx
    rdx = t110;

    // 0x141a089c5: mov rdi, rdx
    rdi = v6429;

    // 0x141a089d2: add rdx, rdi
    rdx = t111;

    // 0x141a089d5: sub r9, rcx
    r9 = t112;

    // 0x141a089d8: add rcx, rax
    rcx = t113;

    // 0x141a089db: mov rdi, rbx
    rdi = v6258;

    // 0x141a089de: imul rdx, rbx
    rdx = v6441;

    // 0x141a089e2: sub r9, rdx
    r9 = t114;

    // 0x141a089e5: add rcx, rdx
    rcx = t115;

    // 0x141a089f2: add rax, rcx
    rax = t116;

    // 0x141a089f5: mov r15, rsi
    r15 = v6280;

    // 0x141a089fc: add rax, r9
    rax = v6489;

    // 0x141a08a03: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5331;

    // 0x141a08a20: mov r9, r11
    r9 = v6323;

    // 0x141a08a23: imul r9, rdx
    r9 = t117;

    // 0x141a08a27: mov r11, qword ptr [rbp - 0x18]
    r11 = v4799;

    // 0x141a08a2b: add r9, r11
    r9 = t118;

    // 0x141a08a2e: mov rbx, r9
    rbx = v6545;

    // 0x141a08a44: mov rax, rsi
    rax = v6280;

    // 0x141a08a4e: or rax, r10
    rax = v6188;

    // 0x141a08a54: or rcx, rdi
    rcx = v6465;

    // 0x141a08a5e: mov r12, qword ptr [rbp - 0x48]
    r12 = v4920;

    // 0x141a08a71: imul rbx, rcx
    rbx = v6553;

    // 0x141a08a75: add rbx, r8
    rbx = t119;

    // 0x141a08a8b: mov r8, r12
    r8 = v6634;

    // 0x141a08a92: mov rdi, r11
    rdi = v6543;

    // 0x141a08aca: or rsi, r10
    rsi = v6815;

    // 0x141a08b07: mov rdi, r12
    rdi = v6836;

    // 0x141a08b2f: mov r8, qword ptr [rbp - 0x28]
    r8 = v4838;

    // 0x141a08b33: sub rax, r8
    rax = t120;

    // 0x141a08b36: add rax, rcx
    rax = v6996;

    // 0x141a08b39: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4933;

    // 0x141a08b3d: mov rdx, rdi
    rdx = v7012;

    // 0x141a08b4d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4825;

    // 0x141a08b54: lea rcx, [rdi + r9]
    rcx = v7025;

    // 0x141a08b58: and rcx, rsi
    rcx = t121;

    // 0x141a08b5b: imul rax, qword ptr [rbp - 0x30]
    rax = v7004;

    // 0x141a08b60: add rax, r8
    rax = t122;

    // 0x141a08b63: mov r10, qword ptr [rbp - 0x110]
    r10 = v4812;

    // 0x141a08b6a: sub r10, rax
    r10 = t123;

    // 0x141a08b6d: mov rsi, r13
    rsi = v6412;

    // 0x141a08b70: imul rsi, r10
    rsi = v7050;

    // 0x141a08b78: mov r8, r9
    r8 = v7025;

    // 0x141a08b7b: shr r8, 0x2a
    r8 = t124;

    // 0x141a08b82: adc r8d, edi
    r8 = t125;

    // 0x141a08b85: shl r8, 0x2a
    r8 = t126;

    // 0x141a08b89: sub rcx, rax
    rcx = t127;

    // 0x141a08b8c: sub rcx, rsi
    rcx = t128;

    // 0x141a08b8f: add rcx, r8
    rcx = t129;

    // 0x141a08b92: sub r10, rsi
    r10 = t130;

    // 0x141a08b95: add rsi, rax
    rsi = t131;

    // 0x141a08b98: mov r12, qword ptr [rbp - 0x38]
    r12 = v5497;

    // 0x141a08b9c: imul rcx, r12
    rcx = v7120;

    // 0x141a08ba0: sub r10, rcx
    r10 = t132;

    // 0x141a08ba3: add rsi, rcx
    rsi = t133;

    // 0x141a08baa: add rsi, r10
    rsi = v7158;

    // 0x141a08bad: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3003;

    // 0x141a08bb4: mov r15, qword ptr [rbp - 0x138]
    r15 = v3603;

    // 0x141a08bbb: sub r15, r13
    r15 = v7180;

    // 0x141a08bd0: mov r11, r13
    r11 = v7178;

    // 0x141a08bd6: mov rcx, r13
    rcx = v7178;

    // 0x141a08be7: mov r9, rdx
    r9 = v7227;

    // 0x141a08bf5: add r9, r14
    r9 = v7240;

    // 0x141a08bff: mov rdi, rax
    rdi = v7252;

    // 0x141a08c06: add rdi, r9
    rdi = v7244;

    // 0x141a08c23: mov rbx, rdi
    rbx = v7265;

    // 0x141a08c29: add rbx, rbx
    rbx = v7293;

    // 0x141a08c2c: add rdi, r10
    rdi = v7289;

    // 0x141a08c2f: mov r10, rdi
    r10 = v7308;

    // 0x141a08c32: sub rdi, rbx
    rdi = v7308;

    // 0x141a08c45: imul r15, r12
    r15 = v7192;

    // 0x141a08c68: lea r11, [r15 + r13]
    r11 = v7342;

    // 0x141a08c7f: mov rcx, r8
    rcx = v7282;

    // 0x141a08c98: mov r13, qword ptr [rbp - 0x128]
    r13 = v4217;

    // 0x141a08c9f: mov r12, qword ptr [rbp - 0x120]
    r12 = v4410;

    // 0x141a08cd5: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x141a08cdc: mov r9, qword ptr [rbp - 8]
    r9 = v6107;

    // 0x141a08ce4: mov r9, qword ptr [rbp - 0x20]
    r9 = v6291;

    // 0x141a08ced: mov r9, qword ptr [rbp - 0x60]
    r9 = v6503;

    // 0x141a08cf6: mov r9, qword ptr [rbp - 0x80]
    r9 = v6661;

    // 0x141a08d2a: mov r13, qword ptr [rbp - 0x108]
    r13 = v5924;

    // 0x141a08d35: add r11, rax
    r11 = v7394;

    // 0x141a08d38: add rax, r15
    rax = v7342;

    // 0x141a08d43: add rax, r11
    rax = v7666;

    // 0x141a08d58: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6616;

    // 0x141a08d5c: imul rax, rdx
    rax = v7713;

    // 0x141a08d6d: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v4336;

    // 0x141a08d87: imul rax, rdx
    rax = v7746;

    // 0x141a08d98: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4825;

    // 0x141a08db5: imul rax, qword ptr [rbp - 0x28]
    rax = t134;

    // 0x141a08dba: imul rax, rdx
    rax = v7786;

    // 0x141a08dbe: add rax, qword ptr [rbp - 0xe8]
    rax = t135;

    // 0x141a08dd7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2794;

    // 0x141a08de1: mov r11, qword ptr [rbp - 0x58]
    r11 = v4933;

    // 0x141a08df5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5196;

    // 0x141a08df9: imul r11, rdx
    r11 = v7836;

    // 0x141a08dfd: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4997;

    // 0x141a08e04: or rbx, rdx
    rbx = t136;

    // 0x141a08e07: mov r9, qword ptr [rbp - 0x140]
    r9 = v3488;

    // 0x141a08e0e: imul rdx, r9
    rdx = v7859;

    // 0x141a08e12: mov rsi, rdx
    rsi = v7861;

    // 0x141a08e1f: imul rsi, r8
    rsi = t137;

    // 0x141a08e23: add rsi, qword ptr [rbp - 0xb8]
    rsi = t138;

    // 0x141a08e34: imul rdx, rdi
    rdx = t139;

    // 0x141a08e42: imul rdi, r9
    rdi = t140;

    // 0x141a08e46: add rdi, rdx
    rdi = t141;

    // 0x141a08e49: mov r14, qword ptr [rbp - 0x10]
    r14 = v5355;

    // 0x141a08e51: add rsi, rdi
    rsi = v7873;

    // 0x141a08e54: sub rdx, rdi
    rdx = v7883;

    // 0x141a08e61: imul rdi, r9
    rdi = t142;

    // 0x141a08e65: imul r9, r8
    r9 = t143;

    // 0x141a08e69: add rdi, rdx
    rdi = t144;

    // 0x141a08e6c: mov r10, qword ptr [rbp - 0x148]
    r10 = v3639;

    // 0x141a08e73: add r10, rdx
    r10 = t145;

    // 0x141a08e76: add r9, rdx
    r9 = t146;

    // 0x141a08e79: mov r15, qword ptr [rbp - 0x40]
    r15 = v5583;

    // 0x141a08e7d: imul rdi, r15
    rdi = v7933;

    // 0x141a08e81: add rsi, rdi
    rsi = t147;

    // 0x141a08e84: sub r10, rdi
    r10 = t148;

    // 0x141a08e87: sub r9, rdi
    r9 = t149;

    // 0x141a08e8a: mov r8, qword ptr [rbp - 0x38]
    r8 = v5497;

    // 0x141a08e8e: imul r10, r8
    r10 = v7973;

    // 0x141a08e92: add rsi, r10
    rsi = t150;

    // 0x141a08e95: sub r9, r10
    r9 = t151;

    // 0x141a08e98: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6280;

    // 0x141a08ea3: add r9, rsi
    r9 = v7995;

    // 0x141a08eb1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4851;

    // 0x141a08eb8: sub rdx, r11
    rdx = t152;

    // 0x141a08ec5: add rdx, rax
    rdx = t153;

    // 0x141a08ed5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6199;

    // 0x141a08ed9: imul rsi, rdx
    rsi = v8056;

    // 0x141a08ee0: sub rax, rsi
    rax = t154;

    // 0x141a08eed: add rcx, rax
    rcx = t155;

    // 0x141a08ef0: imul rcx, r8
    rcx = v8097;

    // 0x141a08ef4: sub rdx, rsi
    rdx = t156;

    // 0x141a08ef7: sub rdx, rcx
    rdx = t157;

    // 0x141a08efe: add rsi, r11
    rsi = t158;

    // 0x141a08f01: add rsi, rcx
    rsi = t159;

    // 0x141a08f0e: add rax, rsi
    rax = t160;

    // 0x141a08f11: add rax, rdx
    rax = v8147;

    // 0x141a08f1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4760;

    // 0x141a08f23: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5426;

    // 0x141a08f38: imul rcx, r15
    rcx = v8182;

    // 0x141a08f3f: mov rdi, rdx
    rdi = v8194;

    // 0x141a08f63: add rax, rdx
    rax = v8224;

    // 0x141a08f8d: mov r9, rbx
    r9 = v7852;

    // 0x141a08f90: imul rax, rbx
    rax = t161;

    // 0x141a08f9e: imul r9, rcx
    r9 = t162;

    // 0x141a08fac: lea rdx, [r9 + rcx]
    rdx = t163;

    // 0x141a08fb4: sub r9, rdx
    r9 = v8286;

    // 0x141a08fc1: add rsi, r9
    rsi = t164;

    // 0x141a08fc4: imul rsi, r15
    rsi = v8308;

    // 0x141a08fc8: sub r9, rsi
    r9 = t165;

    // 0x141a08fd5: add rdi, r9
    rdi = t166;

    // 0x141a08fd8: imul rdi, r8
    rdi = v8330;

    // 0x141a08fdc: sub r9, rdi
    r9 = t167;

    // 0x141a08fdf: add rcx, r9
    rcx = t168;

    // 0x141a08fe6: sub r9, rcx
    r9 = v8342;

    // 0x141a08ff3: add r8, r9
    r8 = t169;

    // 0x141a08ffb: add rax, qword ptr [rbp - 0xc8]
    rax = t170;

    // 0x141a09002: add rax, rdx
    rax = v8384;

    // 0x141a09005: add rax, rsi
    rax = t171;

    // 0x141a09008: add rax, rdi
    rax = t172;

    // 0x141a0900b: add rax, rcx
    rax = v8408;

    // 0x141a0900e: add rax, r8
    rax = v8416;

    // 0x141a0901b: add rcx, rax
    rcx = t173;

    // 0x141a0901e: add rcx, qword ptr [rbp - 8]
    rcx = t174;

    // 0x141a09029: pop rbp
    rbp = v2057;

    // 0x1403ab706: mov rsp, r12
    rsp = v7543;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7558;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7571;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7584;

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
    r9 = v7170;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7694;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7731;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7762;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7794;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8017;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8155;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c7c0: mov rdi, rdx
    rdi = v8532;

    // 0x14023c7c3: mov ebp, ecx
    rbp = t175;

    // 0x14023c7cf: mov r13, rdx
    r13 = v8532;

    // 0x14023c7d2: imul r13, rax
    r13 = t176;

    // 0x14023c7d6: mov rdx, r13
    rdx = v8667;

    // 0x14023c7d9: shr rdx, 0x20
    rdx = t177;

    // 0x14023c7dd: mov rcx, r13
    rcx = v8667;

    // 0x14023c7e0: shr rcx, 0x3c
    rcx = t178;

    // 0x14023c7e4: shr rdx, cl
    rdx = t179;

    // 0x14023cb0e: pop rbx
    rbx = v8526;

    // 0x14023cb0f: pop rbp
    rbp = v8518;

    // 0x14023cb10: pop rdi
    rdi = v8528;

    // 0x14023cb11: pop rsi
    rsi = v8496;

    // 0x14023cb12: pop r12
    r12 = v8486;

    // 0x14023cb14: pop r13
    r13 = v8510;

    // 0x14023cb16: pop r14
    r14 = v8488;

    // 0x14023cb18: pop r15
    r15 = v8512;

    // 0x14038d0ae: pop rax
    rax = v8711;

    // 0x14038d0c9: pop rax
    rax = v8968;

    // 0x14038d18b: pop rbx
    rbx = v8721;

    // 0x14038d18c: pop rax
    rax = v9015;

    // 0x14023bc64: mov rax, qword ptr [r12]
    rax = v9364;

    // 0x141481d4b: mov rbp, rsp
    rbp = v9457;

    // 0x141481d4e: sub rsp, 0x238
    rsp = 0x7fff001febf8;

    // 0x141481d55: mov rsi, qword ptr [r12 + 0x88]
    rsi = v8730;

    // 0x141481d5d: mov r13, qword ptr [r12 + 0x198]
    r13 = v9418;

    // 0x141481d90: mov eax, esi
    rax = t180;

    // 0x141481d92: and eax, r8d
    rax = t181;

    // 0x141481d95: lea ecx, [rsi + 0x101]
    rcx = t182;

    // 0x141481d9b: and ecx, r8d
    rcx = t183;

    // 0x141481d9e: mov rdx, rsi
    rdx = v9479;

    // 0x141481da1: mov rdi, rsi
    rdi = v9479;

    // 0x141481dab: shr rdx, 0x1d
    rdx = t184;

    // 0x141481daf: mov esi, edx
    rsi = t185;

    // 0x141481db1: and esi, r8d
    rsi = t186;

    // 0x141481db6: adc edx, 0
    rdx = t187;

    // 0x141481db9: mov rax, qword ptr [r12]
    rax = v9397;

    // 0x141481dc4: mov eax, edx
    rax = t187;

    // 0x141481dc6: and eax, r8d
    rax = t188;

    // 0x141481dc9: shl rdx, 0x1d
    rdx = t189;

    // 0x141481dcd: or rcx, rdx
    rcx = t190;

    // 0x141481dd0: mov rdx, rdi
    rdx = v9542;

    // 0x141481dd3: shr rdx, 0x3a
    rdx = t191;

    // 0x141481dd9: adc dl, 0
    rdx = t192;

    // 0x141481ddc: movzx eax, dl
    rax = t193;

    // 0x141481ddf: shl rax, 0x3a
    rax = t194;

    // 0x141481ded: and rcx, rdx
    rcx = t195;

    // 0x141481df7: sub rcx, rbx
    rcx = t196;

    // 0x141481dfa: add rcx, rax
    rcx = t197;

    // 0x141481e21: mov rsi, qword ptr [r12 + 8]
    rsi = v8682;

    // 0x141481e31: mov rsi, qword ptr [r12 + 0x30]
    rsi = v8482;

    // 0x141481e3d: mov rsi, qword ptr [r12 + 0x48]
    rsi = v8733;

    // 0x141481e49: mov r11, qword ptr [r12 + 0xa8]
    r11 = v9002;

    // 0x141481e55: mov r15, qword ptr [r12 + 0xc0]
    r15 = v9077;

    // 0x141481e64: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v9093;

    // 0x141481e73: mov rsi, qword ptr [r12 + 0x100]
    rsi = v8742;

    // 0x141481e82: mov rsi, qword ptr [r12 + 0x150]
    rsi = v9090;

    // 0x141481e91: mov rsi, qword ptr [r12 + 0x158]
    rsi = v8727;

    // 0x141481ea0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8689;

    // 0x141481ebd: mov rdi, rcx
    rdi = v9853;

    // 0x141481ec0: mov r10, rcx
    r10 = v9853;

    // 0x141481ec3: xor rdi, rsi
    rdi = v9855;

    // 0x141481eca: mov rcx, rdi
    rcx = v9868;

    // 0x141481ed1: mov r8, rdi
    r8 = v9868;

    // 0x141481ee8: mov r9, r10
    r9 = v9859;

    // 0x141481eeb: xor r9, rdx
    r9 = v9904;

    // 0x141481ef2: mov rcx, r9
    rcx = v9915;

    // 0x141481ef9: mov rdi, r9
    rdi = v9915;

    // 0x141481f11: mov rdx, r8
    rdx = v9944;

    // 0x141481f1e: mov r8, r10
    r8 = v9859;

    // 0x141481f25: xor r8, rsi
    r8 = v9968;

    // 0x141481f2c: mov rcx, r8
    rcx = v9990;

    // 0x141481f33: mov r9, r8
    r9 = v9990;

    // 0x141481f8c: mov r9, r10
    r9 = v9859;

    // 0x141481f8f: xor r9, r8
    r9 = v10103;

    // 0x141481f96: mov rcx, r9
    rcx = v10114;

    // 0x141481f9d: mov r10, r9
    r10 = v10114;

    // 0x141482007: mov r8, r15
    r8 = v9775;

    // 0x14148200d: mov r15, rdx
    r15 = v10217;

    // 0x141482028: add rax, rsi
    rax = v10068;

    // 0x14148202f: add rcx, rsi
    rcx = v10068;

    // 0x141482036: add rdi, rsi
    rdi = v10068;

    // 0x141482074: mov rsi, r10
    rsi = v10371;

    // 0x14148208e: mov rdi, rcx
    rdi = v10435;

    // 0x141482095: or r14, rdi
    r14 = v10386;

    // 0x141482098: mov rdi, r10
    rdi = v10371;

    // 0x1414820cf: mov r11, rdx
    r11 = v10365;

    // 0x1414820d2: xor r11, r8
    r11 = v10515;

    // 0x1414820d9: mov rcx, r11
    rcx = v10526;

    // 0x1414820e0: mov rax, r11
    rax = v10526;

    // 0x1414820e7: shr rax, cl
    rax = v10541;

    // 0x1414820ea: or r14, rdi
    r14 = v10508;

    // 0x1414820fe: mov r8, rdx
    r8 = v10365;

    // 0x141482101: xor r8, rdi
    r8 = v10573;

    // 0x141482108: mov rcx, r8
    rcx = v10584;

    // 0x14148210f: mov r11, r8
    r11 = v10584;

    // 0x141482120: mov r8, r15
    r8 = v10264;

    // 0x14148214b: mov r11, rdx
    r11 = v10365;

    // 0x141482155: xor r11, rdi
    r11 = v10665;

    // 0x14148215c: mov rcx, r11
    rcx = v10687;

    // 0x141482163: mov r15, r11
    r15 = v10687;

    // 0x141482196: mov r11, rdx
    r11 = v10365;

    // 0x141482199: xor r11, rdi
    r11 = v10750;

    // 0x1414821a0: mov rcx, r11
    rcx = v10761;

    // 0x1414821a7: mov r15, r11
    r15 = v10761;

    // 0x1414821e0: mov r15, r10
    r15 = v10371;

    // 0x1414821e3: xor r15, rax
    r15 = v10833;

    // 0x1414821ea: mov rcx, r15
    rcx = v10844;

    // 0x1414821f1: mov r11, r15
    r11 = v10844;

    // 0x141482213: mov r12, r10
    r12 = v10371;

    // 0x141482216: xor r12, rax
    r12 = v10884;

    // 0x14148221d: mov rcx, r12
    rcx = v10906;

    // 0x141482224: mov r15, r12
    r15 = v10906;

    // 0x14148224d: mov rdx, rax
    rdx = v10977;

    // 0x14148225e: mov r13, r10
    r13 = v10371;

    // 0x141482261: xor r13, r11
    r13 = v10992;

    // 0x141482268: mov rcx, r13
    rcx = v11003;

    // 0x14148226f: mov r12, r13
    r12 = v11003;

    // 0x1414822a5: mov rax, r10
    rax = v10371;

    // 0x1414822af: xor rax, r11
    rax = v11078;

    // 0x1414822b6: mov rcx, rax
    rcx = v11100;

    // 0x1414822bd: mov r12, rax
    r12 = v11100;

    // 0x141482317: mov r11, qword ptr [rbp - 0x30]
    r11 = v9859;

    // 0x141482344: mov r11, rcx
    r11 = v11289;

    // 0x141482347: mov r15, rcx
    r15 = v11289;

    // 0x14148234a: xor r11, rdi
    r11 = v11291;

    // 0x141482351: mov rcx, r11
    rcx = v11304;

    // 0x141482358: mov rdx, r11
    rdx = v11304;

    // 0x141482373: mov r11, r15
    r11 = v11295;

    // 0x141482376: mov r12, r15
    r12 = v11295;

    // 0x141482379: xor r11, rdi
    r11 = v11344;

    // 0x141482380: mov rcx, r11
    rcx = v11357;

    // 0x141482387: mov r15, r11
    r15 = v11357;

    // 0x1414823ba: mov r15, r12
    r15 = v11348;

    // 0x1414823bd: mov r13, r12
    r13 = v11348;

    // 0x1414823c4: xor r15, r11
    r15 = v11429;

    // 0x1414823cb: mov rcx, r15
    rcx = v11453;

    // 0x1414823d2: mov r12, r15
    r12 = v11453;

    // 0x141482417: mov r11, r13
    r11 = v11433;

    // 0x14148241a: xor r11, rdi
    r11 = v11549;

    // 0x141482421: mov rcx, r11
    rcx = v11560;

    // 0x141482428: mov r15, r11
    r15 = v11560;

    // 0x14148246a: imul r8, r9
    r8 = v10626;

    // 0x141482471: mov rdi, qword ptr [rbp - 0x50]
    rdi = v9514;

    // 0x141482491: or r14, rsi
    r14 = v11679;

    // 0x141482499: mov rax, qword ptr [rbp - 0x28]
    rax = v10455;

    // 0x1414824c9: mov r11, rbx
    r11 = v11745;

    // 0x1414824cc: xor r11, r10
    r11 = v11765;

    // 0x1414824d3: mov rcx, r11
    rcx = v11776;

    // 0x1414824da: mov rsi, r11
    rsi = v11776;

    // 0x1414824e4: or r14, r8
    r14 = v11758;

    // 0x1414824f8: mov r10, rbx
    r10 = v11745;

    // 0x1414824fb: xor r10, r8
    r10 = v11823;

    // 0x141482502: mov rcx, r10
    rcx = v11834;

    // 0x141482509: mov r11, r10
    r11 = v11834;

    // 0x141482552: mov r8, rbx
    r8 = v11745;

    // 0x141482555: xor r8, rsi
    r8 = v11927;

    // 0x14148255c: mov rcx, r8
    rcx = v11938;

    // 0x141482563: mov r10, r8
    r10 = v11938;

    // 0x14148256a: shr r10, cl
    r10 = v11953;

    // 0x141482591: mov r13, rsi
    r13 = v12013;

    // 0x1414825a5: mov r8, rbx
    r8 = v11745;

    // 0x1414825a8: xor r8, rsi
    r8 = v12028;

    // 0x1414825af: mov rcx, r8
    rcx = v12039;

    // 0x1414825b6: mov r10, r8
    r10 = v12039;

    // 0x1414825f1: or rcx, r9
    rcx = v12118;

    // 0x1414825fb: imul rax, rcx
    rax = v11876;

    // 0x14148261f: mov rax, qword ptr [rbp - 0x38]
    rax = v9762;

    // 0x14148263e: mov r8, r10
    r8 = v12159;

    // 0x141482641: xor r8, rdi
    r8 = v12209;

    // 0x141482648: mov rcx, r8
    rcx = v12220;

    // 0x14148264f: mov rsi, r8
    rsi = v12220;

    // 0x14148267e: mov r8, r10
    r8 = v12159;

    // 0x141482681: xor r8, rdi
    r8 = v12281;

    // 0x141482688: mov rcx, r8
    rcx = v12292;

    // 0x14148268f: mov rdx, r8
    rdx = v12292;

    // 0x1414826ba: mov r8, r10
    r8 = v12159;

    // 0x1414826bd: mov rax, r10
    rax = v12159;

    // 0x1414826c7: xor r8, rsi
    r8 = v12348;

    // 0x1414826ce: mov rcx, r8
    rcx = v12372;

    // 0x1414826d5: mov r10, r8
    r10 = v12372;

    // 0x1414826f8: or rcx, rdi
    rcx = v12341;

    // 0x141482709: mov r8, rax
    r8 = v12352;

    // 0x14148270c: xor r8, rdi
    r8 = v12444;

    // 0x141482713: mov rcx, r8
    rcx = v12455;

    // 0x14148271a: mov r10, r8
    r10 = v12455;

    // 0x14148274c: mov rax, rbx
    rax = v11745;

    // 0x141482757: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10365;

    // 0x14148275e: mov rdx, rcx
    rdx = v12554;

    // 0x141482771: mov r8, rbx
    r8 = v11745;

    // 0x14148278f: mov rdx, rcx
    rdx = v12554;

    // 0x1414827a3: mov rdi, rdx
    rdi = v12626;

    // 0x1414827cd: mov r9, r8
    r9 = v12719;

    // 0x1414827d7: mov rdx, rbx
    rdx = v11745;

    // 0x14148283d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10977;

    // 0x141482854: mov r9, rsi
    r9 = v12905;

    // 0x141482870: mov rdi, rcx
    rdi = v12992;

    // 0x141482879: or rsi, rdi
    rsi = v13002;

    // 0x141482883: sbb rax, rax
    rax = v13031;

    // 0x14148288d: or rsi, rax
    rsi = v13041;

    // 0x14148289a: mov rdi, rsi
    rdi = v13055;

    // 0x14148289d: xor rdi, rax
    rdi = v13062;

    // 0x1414828a4: mov rcx, rdi
    rcx = v13073;

    // 0x1414828ab: mov r9, rdi
    r9 = v13073;

    // 0x1414828c6: xor rsi, rax
    rsi = v13113;

    // 0x1414828cd: mov rcx, rsi
    rcx = v13122;

    // 0x1414828d4: mov rdi, rsi
    rdi = v13122;

    // 0x141482909: mov rax, r12
    rax = v13191;

    // 0x14148294b: mov rsi, r12
    rsi = v13191;

    // 0x141482967: mov r9, rax
    r9 = v13347;

    // 0x1414829a8: mov rcx, r9
    rcx = v13456;

    // 0x1414829b5: mov r9, qword ptr [rbp - 0x48]
    r9 = v13201;

    // 0x1414829ca: mov r13, qword ptr [rbp - 0x28]
    r13 = v11745;

    // 0x1414829d2: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10365;

    // 0x1414829ef: mov rcx, qword ptr [rbp - 0x180]
    rcx = v12626;

    // 0x141482a1b: mov rcx, qword ptr [rbp - 0x188]
    rcx = v12558;

    // 0x141482a28: mov rsi, r10
    rsi = v13661;

    // 0x141482a5b: mov r10, r11
    r10 = v13714;

    // 0x141482a65: mov rcx, r10
    rcx = v13732;

    // 0x141482a6c: mov r8, r10
    r8 = v13732;

    // 0x141482a80: mov rbx, r11
    rbx = v13714;

    // 0x141482a8a: mov rcx, rbx
    rcx = v13772;

    // 0x141482a91: mov r15, rbx
    r15 = v13772;

    // 0x141482ac3: mov r10, r11
    r10 = v13714;

    // 0x141482acd: mov rcx, r10
    rcx = v13850;

    // 0x141482ad4: mov rbx, r10
    rbx = v13850;

    // 0x141482b09: mov rcx, r11
    rcx = v13922;

    // 0x141482b10: mov r10, r11
    r10 = v13922;

    // 0x141482b69: mov rax, qword ptr [rbp - 0xb8]
    rax = v12159;

    // 0x141482b75: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11745;

    // 0x141482ba0: mov rax, qword ptr [rbp - 0xa0]
    rax = v12588;

    // 0x141482bb2: mov rsi, rax
    rsi = v14168;

    // 0x141482bdf: mov r15, r9
    r15 = v14145;

    // 0x141482cc5: mov r9, rdx
    r9 = v14541;

    // 0x141482ccf: mov rcx, r9
    rcx = v14559;

    // 0x141482cd6: mov rax, r9
    rax = v14559;

    // 0x141482cf1: mov r10, rdx
    r10 = v14541;

    // 0x141482cfb: mov rcx, r10
    rcx = v14610;

    // 0x141482d02: mov rsi, r10
    rsi = v14610;

    // 0x141482d20: mov r11, rdx
    r11 = v14541;

    // 0x141482d2a: mov rcx, r11
    rcx = v14668;

    // 0x141482d31: mov r9, r11
    r9 = v14668;

    // 0x141482d63: mov rcx, rdx
    rcx = v14733;

    // 0x141482d6a: mov r10, rdx
    r10 = v14733;

    // 0x141482da3: mov r12, qword ptr [rbp - 0x10]
    r12 = v12536;

    // 0x141482ddd: or rcx, qword ptr [rbp - 0xe8]
    rcx = v12125;

    // 0x141482e04: or rcx, rax
    rcx = v14916;

    // 0x141482e07: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v12251;

    // 0x141482e0f: mov rax, qword ptr [rbp - 0x38]
    rax = v9762;

    // 0x141482e24: mov rdx, rax
    rdx = v14998;

    // 0x141482e41: mov r8, qword ptr [rbp - 0x100]
    r8 = v9479;

    // 0x141482e48: mov rdi, r8
    rdi = v15028;

    // 0x141482e4b: xor rdi, rdx
    rdi = t198;

    // 0x141482e4e: imul rdi, rdx
    rdi = t199;

    // 0x141482e52: mov rcx, rdi
    rcx = v15039;

    // 0x141482e55: shr rcx, 0x3c
    rcx = t200;

    // 0x141482e59: mov rsi, rdi
    rsi = v15039;

    // 0x141482e5c: shr rsi, 0x20
    rsi = t201;

    // 0x141482e60: shr rsi, cl
    rsi = t202;

    // 0x141482e6d: mov r10, r8
    r10 = v15028;

    // 0x141482e70: xor r10, r9
    r10 = t203;

    // 0x141482e73: imul r10, r9
    r10 = t204;

    // 0x141482e77: mov rcx, r10
    rcx = v15079;

    // 0x141482e7a: shr rcx, 0x3c
    rcx = t205;

    // 0x141482e7e: mov r11, r10
    r11 = v15079;

    // 0x141482e81: shr r11, 0x20
    r11 = t206;

    // 0x141482e85: shr r11, cl
    r11 = t207;

    // 0x141482e88: xor rsi, rdi
    rsi = t208;

    // 0x141482e8b: imul rsi, rdx
    rsi = t209;

    // 0x141482e8f: xor r11, r10
    r11 = t210;

    // 0x141482e92: imul r11, r9
    r11 = t211;

    // 0x141482e96: xor r11, rsi
    r11 = t212;

    // 0x141482ea3: add rdx, r11
    rdx = t213;

    // 0x141482eb0: mov r9, r8
    r9 = v15028;

    // 0x141482eb3: xor r9, rdi
    r9 = t214;

    // 0x141482eb6: imul r9, rdi
    r9 = t215;

    // 0x141482eba: mov rcx, r9
    rcx = v15158;

    // 0x141482ebd: shr rcx, 0x3c
    rcx = t216;

    // 0x141482ec1: mov r10, r9
    r10 = v15158;

    // 0x141482ec4: shr r10, 0x20
    r10 = t217;

    // 0x141482ec8: shr r10, cl
    r10 = t218;

    // 0x141482ecb: xor r10, r9
    r10 = t219;

    // 0x141482ece: imul r10, rdi
    r10 = t220;

    // 0x141482ed2: xor r10, rsi
    r10 = t221;

    // 0x141482edf: xor r9, r10
    r9 = t222;

    // 0x141482eec: mov r10, r8
    r10 = v15028;

    // 0x141482eef: xor r10, rdi
    r10 = t223;

    // 0x141482ef2: imul r10, rdi
    r10 = t224;

    // 0x141482ef6: mov rcx, r10
    rcx = v15225;

    // 0x141482ef9: shr rcx, 0x3c
    rcx = t225;

    // 0x141482efd: mov r11, r10
    r11 = v15225;

    // 0x141482f00: shr r11, 0x20
    r11 = t226;

    // 0x141482f04: shr r11, cl
    r11 = t227;

    // 0x141482f07: xor r11, r10
    r11 = t228;

    // 0x141482f0a: imul r11, rdi
    r11 = t229;

    // 0x141482f0e: xor r11, rsi
    r11 = t230;

    // 0x141482f1b: xor rcx, r11
    rcx = t231;

    // 0x141482f1e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9514;

    // 0x141482f28: or rcx, r9
    rcx = t232;

    // 0x141482f2b: sete dil
    rdi = t233;

    // 0x141482f39: xor r8, r9
    r8 = t234;

    // 0x141482f3c: imul r8, r9
    r8 = t235;

    // 0x141482f40: mov rcx, r8
    rcx = v15312;

    // 0x141482f43: shr rcx, 0x3c
    rcx = t236;

    // 0x141482f47: mov r10, r8
    r10 = v15312;

    // 0x141482f4a: shr r10, 0x20
    r10 = t237;

    // 0x141482f4e: shr r10, cl
    r10 = t238;

    // 0x141482f51: xor r10, r8
    r10 = t239;

    // 0x141482f54: imul r10, r9
    r10 = t240;

    // 0x141482f58: xor r10, rsi
    r10 = t241;

    // 0x141482f6b: sete r8b
    r8 = t242;

    // 0x141482f79: mov r9, qword ptr [rbp - 0x30]
    r9 = v9859;

    // 0x141482f7d: xor r9, rsi
    r9 = v15378;

    // 0x141482f84: mov rcx, r9
    rcx = v15389;

    // 0x141482f8b: mov r10, r9
    r10 = v15389;

    // 0x141482f99: and r8d, edi
    r8 = t243;

    // 0x141482fb8: imul rdx, r8
    rdx = t244;

    // 0x141482fbc: mov rax, qword ptr [rbp - 0x40]
    rax = v9481;

    // 0x141482fc2: mov rsi, rbx
    rsi = v15281;

    // 0x141482fd5: sub rax, rdx
    rax = t245;

    // 0x141482fdc: add rax, rdx
    rax = v15468;

    // 0x141482fdf: mov rcx, r10
    rcx = v15450;

    // 0x141482fe2: sub rcx, rax
    rcx = t246;

    // 0x141482fef: add rdx, rcx
    rdx = t247;

    // 0x141482ff2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10190;

    // 0x141482ffc: mov r8, rbx
    r8 = v15281;

    // 0x141483003: add rdx, rax
    rdx = v15510;

    // 0x141483006: mov rdi, rdx
    rdi = v15564;

    // 0x141483013: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11348;

    // 0x141483017: xor rdx, rax
    rdx = v15574;

    // 0x14148301e: mov rcx, rdx
    rcx = v15585;

    // 0x141483025: mov rsi, rdx
    rsi = v15585;

    // 0x141483057: mov rax, rdi
    rax = v15572;

    // 0x14148305a: neg rax
    rax = t248;

    // 0x14148305d: mov rcx, rax
    rcx = v15672;

    // 0x141483067: mov rax, rsi
    rax = v15625;

    // 0x14148306a: sub rax, rdi
    rax = t249;

    // 0x14148307e: add rsi, rax
    rsi = t250;

    // 0x14148309b: sub rcx, rsi
    rcx = v15680;

    // 0x1414830a5: mov rcx, r11
    rcx = v15418;

    // 0x1414830a8: mov r15, r11
    r15 = v15418;

    // 0x1414830b6: mov r9, r11
    r9 = v15418;

    // 0x141483103: mov rax, qword ptr [rbp - 0x20]
    rax = v14149;

    // 0x14148315e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15803;

    // 0x141483169: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v14251;

    // 0x141483184: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15938;

    // 0x14148319c: mov rdx, rdi
    rdx = v16078;

    // 0x1414831ac: mov rsi, rdx
    rsi = v16176;

    // 0x1414831af: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v15418;

    // 0x1414831f7: mov r13, qword ptr [rbp - 0xa8]
    r13 = v14839;

    // 0x141483211: or r11, r14
    r11 = v16320;

    // 0x141483228: or r11, rax
    r11 = v16336;

    // 0x141483235: mov rsi, r11
    rsi = v16352;

    // 0x141483238: xor rsi, rax
    rsi = v16359;

    // 0x14148323f: mov rcx, rsi
    rcx = v16370;

    // 0x141483246: mov r14, rsi
    r14 = v16370;

    // 0x14148325a: mov r9, r11
    r9 = v16352;

    // 0x14148325d: xor r9, rdi
    r9 = v16399;

    // 0x141483264: mov rcx, r9
    rcx = v16410;

    // 0x14148326b: mov r15, r9
    r15 = v16410;

    // 0x14148329d: mov rdi, r11
    rdi = v16352;

    // 0x1414832a0: xor rdi, rsi
    rdi = v16477;

    // 0x1414832a7: mov rcx, rdi
    rcx = v16488;

    // 0x1414832ae: mov r9, rdi
    r9 = v16488;

    // 0x1414832dc: xor r11, rax
    r11 = v16551;

    // 0x1414832e3: mov rcx, r11
    rcx = v16560;

    // 0x1414832ea: mov rdi, r11
    rdi = v16560;

    // 0x141483317: mov rcx, r13
    rcx = v16288;

    // 0x141483321: mov r14, rcx
    r14 = v16650;

    // 0x141483324: mov rax, qword ptr [rbp - 0x28]
    rax = v11745;

    // 0x14148332a: mov r13, rbx
    r13 = v16185;

    // 0x141483354: mov r10, qword ptr [rbp - 0xa0]
    r10 = v12588;

    // 0x14148336a: mov rax, r10
    rax = v16719;

    // 0x14148337b: mov r9, rax
    r9 = v16767;

    // 0x141483399: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16057;

    // 0x1414833a5: or r8, rdi
    r8 = v16829;

    // 0x1414833b5: or r8, rcx
    r8 = v16853;

    // 0x1414833c2: mov rdi, r8
    rdi = v16867;

    // 0x1414833c5: xor rdi, rsi
    rdi = v16874;

    // 0x1414833cc: mov rcx, rdi
    rcx = v16885;

    // 0x1414833d3: mov r10, rdi
    r10 = v16885;

    // 0x1414833ea: mov r11, r8
    r11 = v16867;

    // 0x1414833ed: xor r11, r9
    r11 = v16921;

    // 0x1414833f4: mov rcx, r11
    rcx = v16932;

    // 0x1414833fb: mov rdi, r11
    rdi = v16932;

    // 0x14148341d: mov r9, r8
    r9 = v16867;

    // 0x141483420: xor r9, rsi
    r9 = v16983;

    // 0x141483427: mov rcx, r9
    rcx = v16994;

    // 0x14148342e: mov r11, r9
    r11 = v16994;

    // 0x141483469: xor r8, r9
    r8 = v17066;

    // 0x141483470: mov rcx, r8
    rcx = v17075;

    // 0x141483477: mov r10, r8
    r10 = v17075;

    // 0x14148349f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13528;

    // 0x1414834bb: mov rcx, rdi
    rcx = v17152;

    // 0x141483515: mov rsi, rdx
    rsi = v17349;

    // 0x141483518: xor rsi, rax
    rsi = v17356;

    // 0x14148351f: mov rcx, rsi
    rcx = v17367;

    // 0x141483526: mov rdi, rsi
    rdi = v17367;

    // 0x141483541: mov rsi, rdx
    rsi = v17349;

    // 0x141483544: xor rsi, rax
    rsi = v17407;

    // 0x14148354b: mov rcx, rsi
    rcx = v17418;

    // 0x141483552: mov r8, rsi
    r8 = v17418;

    // 0x141483563: mov r9, r8
    r9 = v17454;

    // 0x141483570: add rax, qword ptr [rbp - 0x88]
    rax = t251;

    // 0x141483581: mov rsi, rdx
    rsi = v17349;

    // 0x141483584: xor rsi, r10
    rsi = v17470;

    // 0x14148358b: mov rcx, rsi
    rcx = v17481;

    // 0x141483592: mov r8, rsi
    r8 = v17481;

    // 0x1414835a9: add rax, r9
    rax = t252;

    // 0x1414835cf: mov r8, rdx
    r8 = v17349;

    // 0x1414835d2: xor r8, rsi
    r8 = v17573;

    // 0x1414835d9: mov rcx, r8
    rcx = v17584;

    // 0x1414835e0: mov r9, r8
    r9 = v17584;

    // 0x1414835f1: mov r15, qword ptr [rbp - 0x50]
    r15 = v9514;

    // 0x141483619: xor rdx, rsi
    rdx = v17659;

    // 0x141483620: mov rcx, rdx
    rcx = v17668;

    // 0x141483627: mov r9, rdx
    r9 = v17668;

    // 0x141483659: mov rdi, r13
    rdi = v16669;

    // 0x14148365c: xor rdi, rsi
    rdi = v17734;

    // 0x141483663: mov rcx, rdi
    rcx = v17745;

    // 0x14148366a: mov rdx, rdi
    rdx = v17745;

    // 0x14148368f: mov rdi, r13
    rdi = v16669;

    // 0x141483692: xor rdi, rsi
    rdi = v17810;

    // 0x141483699: mov rcx, rdi
    rcx = v17821;

    // 0x1414836a0: mov r8, rdi
    r8 = v17821;

    // 0x1414836d5: mov r8, r13
    r8 = v16669;

    // 0x1414836d8: xor r8, rsi
    r8 = v17891;

    // 0x1414836df: mov rcx, r8
    rcx = v17902;

    // 0x1414836e6: mov r9, r8
    r9 = v17902;

    // 0x141483717: mov r9, r13
    r9 = v16669;

    // 0x14148371a: xor r9, r8
    r9 = v17968;

    // 0x141483721: mov rcx, r9
    rcx = v17979;

    // 0x141483728: mov r10, r9
    r10 = v17979;

    // 0x141483760: mov r8, r13
    r8 = v16669;

    // 0x141483763: xor r8, rsi
    r8 = v18059;

    // 0x14148376a: mov rcx, r8
    rcx = v18070;

    // 0x141483771: mov r9, r8
    r9 = v18070;

    // 0x14148378f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9481;

    // 0x14148379c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15625;

    // 0x1414837ad: mov rcx, r9
    rcx = v18117;

    // 0x1414837b0: mov r14, qword ptr [rbp - 0xd0]
    r14 = v15572;

    // 0x1414837b7: sub rcx, r14
    rcx = t253;

    // 0x1414837ba: add rcx, rdx
    rcx = t254;

    // 0x1414837bd: mov r12, qword ptr [rbp - 0xc8]
    r12 = v15758;

    // 0x1414837c4: sub rcx, r12
    rcx = v18181;

    // 0x1414837c7: sub rcx, rax
    rcx = v18191;

    // 0x1414837d4: add rdx, rcx
    rdx = t255;

    // 0x1414837e1: mov r13, qword ptr [rbp - 0x178]
    r13 = v9788;

    // 0x1414837e8: mov rdi, r13
    rdi = v18219;

    // 0x1414837eb: xor rdi, rsi
    rdi = v18217;

    // 0x1414837f2: mov rcx, rdi
    rcx = v18230;

    // 0x1414837f9: mov r8, rdi
    r8 = v18230;

    // 0x141483810: mov r10, r13
    r10 = v18219;

    // 0x141483813: xor r10, r9
    r10 = v18266;

    // 0x14148381a: mov rcx, r10
    rcx = v18277;

    // 0x141483821: mov rdi, r10
    rdi = v18277;

    // 0x141483843: mov r9, r13
    r9 = v18219;

    // 0x141483846: xor r9, rsi
    r9 = v18328;

    // 0x14148384d: mov rcx, r9
    rcx = v18339;

    // 0x141483854: mov r10, r9
    r10 = v18339;

    // 0x14148389e: mov rdi, r13
    rdi = v18219;

    // 0x1414838a1: xor rdi, rsi
    rdi = v18435;

    // 0x1414838a8: mov rcx, rdi
    rcx = v18446;

    // 0x1414838af: mov r9, rdi
    r9 = v18446;

    // 0x1414838d9: mov r10, rsi
    r10 = v18517;

    // 0x1414838e6: mov rdi, r13
    rdi = v18219;

    // 0x1414838e9: xor rdi, rsi
    rdi = v18521;

    // 0x1414838f0: mov rcx, rdi
    rcx = v18532;

    // 0x1414838f7: mov r9, rdi
    r9 = v18532;

    // 0x14148391c: mov rcx, r9
    rcx = v18592;

    // 0x14148391f: sub rcx, r14
    rcx = t256;

    // 0x141483922: sub rcx, r12
    rcx = v18612;

    // 0x141483925: sub rcx, rax
    rcx = v18620;

    // 0x141483928: sub rcx, rdx
    rcx = v18628;

    // 0x141483935: add r8, rcx
    r8 = t257;

    // 0x141483938: mov r13, qword ptr [rbp - 0xb8]
    r13 = v12159;

    // 0x14148393f: mov rcx, r13
    rcx = v18654;

    // 0x141483946: add rcx, qword ptr [rbp - 0x30]
    rcx = v9859;

    // 0x14148394a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v11203;

    // 0x141483955: or rsi, rcx
    rsi = v18665;

    // 0x141483965: mov rsi, qword ptr [rbp - 0x148]
    rsi = v11255;

    // 0x141483970: or rcx, rsi
    rcx = v18700;

    // 0x141483988: mov rcx, qword ptr [rbp - 0x118]
    rcx = v15695;

    // 0x14148398f: sub rcx, r10
    rcx = v18729;

    // 0x141483992: sub rcx, rdx
    rcx = v18731;

    // 0x141483995: sub rcx, r8
    rcx = v18739;

    // 0x141483998: mov r9, rcx
    r9 = v18747;

    // 0x1414839a5: mov rdi, rbx
    rdi = v18716;

    // 0x1414839a8: xor rdi, rsi
    rdi = v18757;

    // 0x1414839af: mov rcx, rdi
    rcx = v18768;

    // 0x1414839b6: mov r14, rdi
    r14 = v18768;

    // 0x1414839ca: add r11, r9
    r11 = t258;

    // 0x1414839de: mov rdi, rbx
    rdi = v18716;

    // 0x1414839e1: xor rdi, rsi
    rdi = v18818;

    // 0x1414839e8: mov rcx, rdi
    rcx = v18829;

    // 0x1414839ef: mov r9, rdi
    r9 = v18829;

    // 0x141483a1a: mov r9, rbx
    r9 = v18716;

    // 0x141483a1d: xor r9, rdi
    r9 = v18885;

    // 0x141483a24: mov rcx, r9
    rcx = v18896;

    // 0x141483a2b: mov r15, r9
    r15 = v18896;

    // 0x141483a4c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14962;

    // 0x141483a5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v15740;

    // 0x141483a7e: mov r9, rbx
    r9 = v18716;

    // 0x141483a81: xor r9, rsi
    r9 = v18996;

    // 0x141483a88: mov rcx, r9
    rcx = v19007;

    // 0x141483a8f: mov r15, r9
    r15 = v19007;

    // 0x141483aba: mov r9, rsi
    r9 = v19078;

    // 0x141483ac7: xor rbx, rsi
    rbx = v19082;

    // 0x141483ace: mov rcx, rbx
    rcx = v19091;

    // 0x141483ad5: mov r15, rbx
    r15 = v19091;

    // 0x141483af7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v15672;

    // 0x141483afe: sub rcx, r10
    rcx = v19158;

    // 0x141483b01: add rcx, r15
    rcx = t259;

    // 0x141483b04: sub rcx, rdx
    rcx = v19168;

    // 0x141483b07: sub rcx, r8
    rcx = v19176;

    // 0x141483b0a: sub rcx, r11
    rcx = v19184;

    // 0x141483b17: add rbx, rcx
    rbx = t260;

    // 0x141483b23: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12013;

    // 0x141483b35: mov r14, rcx
    r14 = v19235;

    // 0x141483b42: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11745;

    // 0x141483b46: xor rdi, rsi
    rdi = v19244;

    // 0x141483b4d: mov rcx, rdi
    rcx = v19255;

    // 0x141483b54: mov r15, rdi
    r15 = v19255;

    // 0x141483b73: mov rcx, r15
    rcx = v19295;

    // 0x141483b76: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15572;

    // 0x141483b7d: sub rcx, rsi
    rcx = t261;

    // 0x141483b80: add rcx, qword ptr [rbp - 0x98]
    rcx = t262;

    // 0x141483b87: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v19325;

    // 0x141483b8e: sub rcx, rax
    rcx = v19333;

    // 0x141483b95: mov r15, r9
    r15 = v19122;

    // 0x141483b9c: sub rcx, rdx
    rcx = v19341;

    // 0x141483b9f: sub rcx, r8
    rcx = v19366;

    // 0x141483ba2: sub rcx, r11
    rcx = v19374;

    // 0x141483ba5: sub rcx, rbx
    rcx = v19382;

    // 0x141483bb2: add rax, rcx
    rax = t263;

    // 0x141483bb5: mov rcx, rsi
    rcx = v19315;

    // 0x141483bb8: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t264;

    // 0x141483bbf: add rcx, r10
    rcx = v19410;

    // 0x141483bc2: add rcx, rdx
    rcx = v19418;

    // 0x141483bc5: add rcx, r8
    rcx = v19426;

    // 0x141483bc8: add rcx, r11
    rcx = v19434;

    // 0x141483bcb: add rcx, rbx
    rcx = v19442;

    // 0x141483bce: mov rdx, rcx
    rdx = v19450;

    // 0x141483bdb: add rcx, rdx
    rcx = t265;

    // 0x141483be9: add rcx, rax
    rcx = v19462;

    // 0x141483bf3: mov rax, qword ptr [rbp - 0x1b8]
    rax = v14168;

    // 0x141483bfe: mov r9, qword ptr [rbp - 0x80]
    r9 = v14112;

    // 0x141483c02: or r9, rax
    r9 = v19506;

    // 0x141483c1a: or r9, rax
    r9 = v19524;

    // 0x141483c1d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v15540;

    // 0x141483c21: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v9719;

    // 0x141483c4c: add rcx, rsi
    rcx = v19549;

    // 0x141483c4f: mov r10, rax
    r10 = v19565;

    // 0x141483c52: sub r10, rsi
    r10 = t266;

    // 0x141483c55: lea rdx, [r10 + r9]
    rdx = v19579;

    // 0x141483c59: mov rdi, r12
    rdi = v18963;

    // 0x141483c64: add r9, r10
    r9 = v19579;

    // 0x141483c67: sub r9, rdi
    r9 = v19599;

    // 0x141483c6f: mov rbx, r9
    rbx = v19615;

    // 0x141483c72: sub rdx, rdi
    rdx = v19587;

    // 0x141483c75: sub rdx, r9
    rdx = v19621;

    // 0x141483c78: mov rsi, r13
    rsi = v18654;

    // 0x141483c7f: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v10371;

    // 0x141483c8a: add rsi, r10
    rsi = v19579;

    // 0x141483c8d: add r9, r10
    r9 = v19579;

    // 0x141483c90: add rcx, rdi
    rcx = v19569;

    // 0x141483c93: sub rax, rdi
    rax = v19565;

    // 0x141483c96: sub rsi, rdi
    rsi = v19649;

    // 0x141483c99: sub r9, rdi
    r9 = v19657;

    // 0x141483ca1: sub rax, rdx
    rax = v19673;

    // 0x141483ca4: sub rax, rbx
    rax = v19701;

    // 0x141483ca7: sub rsi, rdx
    rsi = v19681;

    // 0x141483caa: sub rsi, rbx
    rsi = v19717;

    // 0x141483cad: sub r9, rdx
    r9 = v19689;

    // 0x141483cb0: sub r9, rbx
    r9 = v19733;

    // 0x141483cb3: add rbx, rcx
    rbx = v19665;

    // 0x141483cb6: add rbx, rdx
    rbx = v19749;

    // 0x141483cb9: mov r13, qword ptr [rbp - 0x68]
    r13 = v18563;

    // 0x141483cc1: sub rsi, rax
    rsi = v19725;

    // 0x141483cc4: sub r9, rax
    r9 = v19741;

    // 0x141483cc7: add rbx, rax
    rbx = v19757;

    // 0x141483ccf: sub r9, rsi
    r9 = v19779;

    // 0x141483cd2: add rbx, rsi
    rbx = v19787;

    // 0x141483cd5: or r14, r15
    r14 = v19353;

    // 0x141483ce0: add rbx, r9
    rbx = v19807;

    // 0x141483cf1: mov rdx, qword ptr [rbp - 0x208]
    rdx = v9736;

    // 0x141483cf8: mov rcx, rdx
    rcx = v19858;

    // 0x141483cfb: imul rcx, rsi
    rcx = t267;

    // 0x141483cff: mov rax, qword ptr [rbp - 0x1f0]
    rax = v10170;

    // 0x141483d17: or r10, r12
    r10 = v19884;

    // 0x141483d1a: mov rbx, r10
    rbx = v19886;

    // 0x141483d1d: imul rbx, rdx
    rbx = v19858;

    // 0x141483d21: mov r12, rdx
    r12 = v19858;

    // 0x141483d28: imul r8, rbx
    r8 = t268;

    // 0x141483d36: imul rbx, r11
    rbx = t269;

    // 0x141483d3a: add rbx, rcx
    rbx = t270;

    // 0x141483d5e: imul r9, r12
    r9 = t271;

    // 0x141483d62: add r9, r8
    r9 = t272;

    // 0x141483d74: mov rdi, rcx
    rdi = v19998;

    // 0x141483d84: or rdx, rdi
    rdx = v20008;

    // 0x141483d8e: sbb rcx, rcx
    rcx = v20039;

    // 0x141483da2: or rdx, rcx
    rdx = v20049;

    // 0x141483daf: mov r14, rdx
    r14 = v20065;

    // 0x141483db2: xor r14, rsi
    r14 = v20072;

    // 0x141483db9: mov rcx, r14
    rcx = v20083;

    // 0x141483dc0: mov rdi, r14
    rdi = v20083;

    // 0x141483dd7: xor rdx, r15
    rdx = v20119;

    // 0x141483dde: mov rcx, rdx
    rcx = v20128;

    // 0x141483de5: mov r14, rdx
    r14 = v20128;

    // 0x141483e22: add rax, r9
    rax = t273;

    // 0x141483e25: add rax, rcx
    rax = t274;

    // 0x141483e28: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14894;

    // 0x141483e2f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v14962;

    // 0x141483e3c: mov r15, rsi
    r15 = v20218;

    // 0x141483e3f: mov rdi, rcx
    rdi = v20212;

    // 0x141483e47: mov r15, qword ptr [rbp - 0x10]
    r15 = v17781;

    // 0x141483e4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18404;

    // 0x141483e53: or rcx, r13
    rcx = v19765;

    // 0x141483e56: imul r11, r12
    r11 = t275;

    // 0x141483e5a: sub r8, rax
    r8 = v19903;

    // 0x141483e5d: add r11, r8
    r11 = t276;

    // 0x141483e84: and r12, rdx
    r12 = t277;

    // 0x141483e8b: or rsi, r12
    rsi = t278;

    // 0x141483e98: imul rsi, rdi
    rsi = t279;

    // 0x141483e9c: sub r9, rax
    r9 = v19963;

    // 0x141483e9f: sub r9, r11
    r9 = v20349;

    // 0x141483ea2: add r9, rsi
    r9 = t280;

    // 0x141483ea5: add rax, rbx
    rax = v19913;

    // 0x141483ea8: sub r8, r11
    r8 = v20258;

    // 0x141483eab: add rax, r11
    rax = v20373;

    // 0x141483eae: mov r11, qword ptr [rbp - 0x30]
    r11 = v18965;

    // 0x141483eb6: sub r8, r9
    r8 = v20381;

    // 0x141483eb9: add rax, r9
    rax = v20389;

    // 0x141483ec1: add rax, r8
    rax = v20411;

    // 0x141483ed5: mov r12, qword ptr [rbp - 0x40]
    r12 = v9481;

    // 0x141483edc: mov rax, qword ptr [rbp - 0x210]
    rax = v9749;

    // 0x141483ee3: sub rax, rbx
    rax = t281;

    // 0x141483ef0: add r8, rax
    r8 = t282;

    // 0x141483f00: imul r10, r8
    r10 = v20465;

    // 0x141483f12: lea r13, [rbx + r10]
    r13 = t283;

    // 0x141483f16: sub rsi, r13
    rsi = t284;

    // 0x141483f23: add r9, rsi
    r9 = t285;

    // 0x141483f2a: add r10, r9
    r10 = v20482;

    // 0x141483f2d: sub r8, r10
    r8 = t286;

    // 0x141483f3e: mov rax, qword ptr [rbp - 0xb8]
    rax = v12159;

    // 0x141483f45: mov r14, rax
    r14 = v20538;

    // 0x141483f48: xor r14, r15
    r14 = v20536;

    // 0x141483f4f: mov rcx, r14
    rcx = v20549;

    // 0x141483f56: mov rdi, r14
    rdi = v20549;

    // 0x141483f6d: xor rax, r14
    rax = v20585;

    // 0x141483f74: mov rcx, rax
    rcx = v20594;

    // 0x141483f7b: mov rsi, rax
    rsi = v20594;

    // 0x141483f82: shr rsi, cl
    rsi = v20609;

    // 0x141483fa0: neg r10
    r10 = t287;

    // 0x141483fa3: mov r14, r10
    r14 = v20654;

    // 0x141483fa6: sub r10, rbx
    r10 = t288;

    // 0x141483fa9: sub r14, r8
    r14 = v20662;

    // 0x141483fbe: add r15, r10
    r15 = t289;

    // 0x141483fc1: sub r15, r8
    r15 = v20690;

    // 0x141483fc4: sub r15, r14
    r15 = v20698;

    // 0x141483fd1: mov r11, qword ptr [rbp - 0x28]
    r11 = v11745;

    // 0x141483fd5: mov rdi, r11
    rdi = v20716;

    // 0x141483fd8: xor rdi, rbx
    rdi = v20714;

    // 0x141483fdf: mov rcx, rdi
    rcx = v20727;

    // 0x141483fe6: mov rax, rdi
    rax = v20727;

    // 0x141483ffa: add rsi, r15
    rsi = t290;

    // 0x14148400e: mov rbx, r11
    rbx = v20716;

    // 0x141484011: xor rbx, rdi
    rbx = v20777;

    // 0x141484018: mov rcx, rbx
    rcx = v20788;

    // 0x14148401f: mov r15, rbx
    r15 = v20788;

    // 0x14148404e: add rax, r10
    rax = t291;

    // 0x141484056: sub rax, r8
    rax = v20850;

    // 0x141484059: sub rax, r14
    rax = v20862;

    // 0x14148405c: sub rax, rsi
    rax = v20870;

    // 0x141484069: add rcx, rax
    rcx = t292;

    // 0x14148406c: add r9, r13
    r9 = v20492;

    // 0x14148406f: add r9, r8
    r9 = v20896;

    // 0x141484072: add r9, r14
    r9 = v20904;

    // 0x141484075: add r9, rsi
    r9 = v20912;

    // 0x141484082: add rax, r9
    rax = t293;

    // 0x14148408d: add rax, rcx
    rax = v20930;

    // 0x141484097: mov al, byte ptr [rbp - 2]
    rax = t294;

    // 0x14148409a: or al, byte ptr [rbp - 1]
    rax = t294;

    // 0x14148409d: or al, byte ptr [rbp - 3]
    rax = t294;

    // 0x1414840a0: mov ecx, eax
    rcx = t295;

    // 0x1414840db: mov r10, qword ptr [rbp - 0x58]
    r10 = v19921;

    // 0x1414840df: or r10, rdx
    r10 = v21032;

    // 0x1414840e2: mov rdi, qword ptr [rbp - 0x178]
    rdi = v9788;

    // 0x1414840e9: sub rax, rdi
    rax = v21017;

    // 0x1414840ec: mov r12, qword ptr [rbp - 0x70]
    r12 = v15540;

    // 0x1414840f4: add rdi, rax
    rdi = v21053;

    // 0x1414840f7: mov rdx, r11
    rdx = v20716;

    // 0x1414840fa: sub rdx, rdi
    rdx = v21065;

    // 0x1414840fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15740;

    // 0x141484105: imul r10, rcx
    r10 = v21005;

    // 0x141484109: sub r10, rdi
    r10 = v21081;

    // 0x14148410c: mov r8, rdi
    r8 = v21057;

    // 0x14148410f: sub r10, rsi
    r10 = v21085;

    // 0x141484117: sub rdx, rsi
    rdx = v21067;

    // 0x14148411a: sub rdx, r10
    rdx = v21107;

    // 0x141484121: sub r11, r8
    r11 = v21123;

    // 0x141484128: add rax, rsi
    rax = v21077;

    // 0x14148412b: sub r11, rsi
    r11 = v21127;

    // 0x141484133: add rax, r10
    rax = v21103;

    // 0x141484136: sub r11, rdx
    r11 = v21145;

    // 0x141484139: sub r11, r10
    r11 = v21165;

    // 0x14148413c: add r10, rcx
    r10 = v21135;

    // 0x14148413f: add rax, rdx
    rax = v21153;

    // 0x141484142: add r10, rdx
    r10 = v21153;

    // 0x14148414d: sub r11, rax
    r11 = v21173;

    // 0x141484150: add r10, rax
    r10 = v21213;

    // 0x141484153: mov rax, qword ptr [rbp - 0x30]
    rax = v18965;

    // 0x141484157: or rax, qword ptr [rbp - 0x60]
    rax = v19815;

    // 0x141484163: add r10, r11
    r10 = v21253;

    // 0x141484174: mov rsi, qword ptr [rbp - 0x218]
    rsi = v10348;

    // 0x14148417b: mov rcx, rsi
    rcx = v21278;

    // 0x14148418b: mov rax, rcx
    rax = v21282;

    // 0x141484198: mov rbx, r8
    rbx = v21298;

    // 0x14148419f: mov r11, r8
    r11 = v21298;

    // 0x1414841ae: mov r13, rsi
    r13 = v21320;

    // 0x1414841b1: mov r9, r10
    r9 = v21327;

    // 0x1414841b8: mov rsi, r10
    rsi = v21327;

    // 0x1414841bf: add rsi, rax
    rsi = v21293;

    // 0x1414841cb: mov r14, r9
    r14 = v21359;

    // 0x1414841d1: add r11, rsi
    r11 = v21351;

    // 0x1414841e2: add r10, rbx
    r10 = v21401;

    // 0x1414841e9: add r8, r10
    r8 = v21405;

    // 0x1414841f2: mov rax, r14
    rax = v21371;

    // 0x1414841f5: sbb rax, rdx
    rax = v21443;

    // 0x1414841fe: mov rdx, r9
    rdx = v21428;

    // 0x141484201: sbb rdx, r14
    rdx = v21463;

    // 0x14148420e: or rbx, r9
    rbx = v21428;

    // 0x141484230: mov r10, qword ptr [rbp - 0x220]
    r10 = v9801;

    // 0x141484237: sub rbx, r10
    rbx = t296;

    // 0x14148423e: add r10, rbx
    r10 = v21512;

    // 0x141484241: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9481;

    // 0x14148426c: mov rax, rdi
    rax = v21582;

    // 0x141484272: mov r9, rax
    r9 = v21591;

    // 0x141484275: mov r14, rdx
    r14 = v21592;

    // 0x14148427c: mov r15, r13
    r15 = v21331;

    // 0x14148427f: mov rsi, rdi
    rsi = v21600;

    // 0x141484286: mov r8, rdi
    r8 = v21600;

    // 0x14148428d: add r8, rax
    r8 = v21591;

    // 0x141484297: mov rax, r12
    rax = v21574;

    // 0x1414842a0: mov r11, rax
    r11 = v21656;

    // 0x1414842a6: mov rcx, rsi
    rcx = v21632;

    // 0x1414842b2: mov r13, rdx
    r13 = v21666;

    // 0x1414842c3: add rax, r8
    rax = v21624;

    // 0x1414842d7: mov rsi, rcx
    rsi = v21674;

    // 0x1414842da: sbb rsi, r14
    rsi = v21746;

    // 0x1414842e1: add rdi, r11
    rdi = v21727;

    // 0x1414842e4: add rdi, rdx
    rdi = v21690;

    // 0x1414842ea: mov rax, r13
    rax = v21720;

    // 0x1414842ed: sbb rax, rcx
    rax = v21782;

    // 0x1414842f7: mov r12, rdi
    r12 = v21794;

    // 0x1414842fe: or r12, r13
    r12 = v21720;

    // 0x141484301: mov r9, r12
    r9 = v21811;

    // 0x141484304: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21543;

    // 0x141484315: mov rax, qword ptr [rbp - 0xe0]
    rax = v15418;

    // 0x14148431c: mov rdx, rax
    rdx = v21831;

    // 0x14148431f: xor rdx, rsi
    rdx = v21829;

    // 0x141484326: mov rcx, rdx
    rcx = v21842;

    // 0x14148432d: mov r8, rdx
    r8 = v21842;

    // 0x141484344: xor rax, rdx
    rax = v21878;

    // 0x14148434b: mov rcx, rax
    rcx = v21887;

    // 0x141484352: mov r15, rax
    r15 = v21887;

    // 0x14148436a: sub r9, r10
    r9 = t297;

    // 0x14148436d: mov r14, qword ptr [rbp - 0x38]
    r14 = v15740;

    // 0x141484375: add r10, r9
    r10 = v21526;

    // 0x141484378: add r9, rbx
    r9 = v21522;

    // 0x141484389: sub rax, r10
    rax = t298;

    // 0x14148438c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v17781;

    // 0x1414843a0: mov rcx, r12
    rcx = v22005;

    // 0x1414843a3: sub rcx, r10
    rcx = t298;

    // 0x1414843a6: sub rcx, rsi
    rcx = v22014;

    // 0x1414843a9: mov r11, qword ptr [rbp - 0x20]
    r11 = v18404;

    // 0x1414843b1: add r9, rsi
    r9 = v21984;

    // 0x1414843b4: add rsi, rcx
    rsi = v22032;

    // 0x1414843b7: add r9, rcx
    r9 = v22032;

    // 0x1414843ba: add r10, rsi
    r10 = v21952;

    // 0x1414843bd: sub rax, rsi
    rax = v21974;

    // 0x1414843c3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v18563;

    // 0x1414843cb: add r10, r9
    r10 = v22060;

    // 0x1414843ce: sub rax, r9
    rax = v22068;

    // 0x1414843d6: add rax, r10
    rax = v22090;

    // 0x1414843dd: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10365;

    // 0x1414843f7: mov rax, qword ptr [rbp - 0x180]
    rax = v12626;

    // 0x141484414: mov rax, qword ptr [rbp - 0x188]
    rax = v12558;

    // 0x141484434: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v13590;

    // 0x14148443f: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v13545;

    // 0x141484468: mov r8, rdx
    r8 = v22266;

    // 0x14148446f: mov rax, qword ptr [rbp - 0x230]
    rax = v9814;

    // 0x141484476: sub rsi, rax
    rsi = t299;

    // 0x141484479: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15540;

    // 0x141484481: add rax, rsi
    rax = v22285;

    // 0x141484484: sub r8, rax
    r8 = t300;

    // 0x141484487: mov r9, r8
    r9 = v22309;

    // 0x14148448e: sub rdx, rax
    rdx = t301;

    // 0x141484491: add rax, r9
    rax = v22301;

    // 0x141484494: sub rdx, r9
    rdx = v22323;

    // 0x141484497: mov r14, qword ptr [rbp - 0x10]
    r14 = v17781;

    // 0x14148449f: add r9, r14
    r9 = v22349;

    // 0x1414844a2: sub r8, r9
    r8 = v22309;

    // 0x1414844a5: add r9, rsi
    r9 = v22297;

    // 0x1414844ac: sub rdx, r14
    rdx = v22339;

    // 0x1414844af: sub rdx, r8
    rdx = v22381;

    // 0x1414844b2: add r14, rax
    r14 = v22331;

    // 0x1414844b5: add r9, r8
    r9 = v22377;

    // 0x1414844b8: add r14, r8
    r14 = v22397;

    // 0x1414844c2: sub rdx, r9
    rdx = v22389;

    // 0x1414844c5: add r14, r9
    r14 = v22413;

    // 0x1414844cd: add r14, rdx
    r14 = v22441;

    // 0x1414844de: mov r11, qword ptr [rbp - 0x158]
    r11 = v9827;

    // 0x1414844e5: imul r8, r11
    r8 = t302;

    // 0x1414844e9: mov rbx, qword ptr [rbp - 0x100]
    rbx = v15421;

    // 0x1414844f0: or rbx, qword ptr [rbp - 0x48]
    rbx = v22471;

    // 0x1414844f4: or rbx, rcx
    rbx = v22473;

    // 0x1414844f7: imul rbx, r11
    rbx = t303;

    // 0x141484505: mov r9, rbx
    r9 = v22487;

    // 0x141484508: imul r9, rcx
    r9 = t304;

    // 0x14148450c: add r9, r8
    r9 = t305;

    // 0x14148450f: imul rbx, rsi
    rbx = t306;

    // 0x14148452f: imul r13, r11
    r13 = t307;

    // 0x141484533: add r13, rbx
    r13 = t308;

    // 0x141484546: mov rsi, rdi
    rsi = v21794;

    // 0x14148458b: add r10, r13
    r10 = t309;

    // 0x14148458e: add r10, rax
    r10 = t310;

    // 0x141484591: imul r11, rcx
    r11 = t311;

    // 0x141484595: add r11, rbx
    r11 = t312;

    // 0x1414845b7: add r9, r10
    r9 = v22499;

    // 0x1414845ba: sub r11, r10
    r11 = v22696;

    // 0x1414845c9: add r9, r11
    r9 = v22727;

    // 0x1414845d8: mov r15, rbx
    r15 = v22715;

    // 0x1414845df: mov rdi, r12
    rdi = v22005;

    // 0x14148460f: mov rdx, qword ptr [rbp - 0x190]
    rdx = v9360;

    // 0x141484616: mov rax, qword ptr [rbp - 0xa0]
    rax = v19485;

    // 0x141484620: mov rax, qword ptr [rbp - 0x80]
    rax = v19837;

    // 0x141484628: mov rax, qword ptr [rbp - 0xb0]
    rax = v20423;

    // 0x141484633: mov rax, qword ptr [rbp - 0xb8]
    rax = v20942;

    // 0x14148463e: mov rax, qword ptr [rbp - 0x58]
    rax = v21257;

    // 0x141484649: mov rax, qword ptr [rbp - 0x40]
    rax = v22110;

    // 0x141484654: seta al
    rax = t313;

    // 0x14148467e: add r8, r13
    r8 = t314;

    // 0x141484689: add r8, rax
    r8 = t315;

    // 0x14148468c: sub r8, r10
    r8 = v23045;

    // 0x14148468f: sub r8, r11
    r8 = v23053;

    // 0x141484692: mov rax, qword ptr [rbp - 0x158]
    rax = v22735;

    // 0x141484699: sub rax, r11
    rax = v23069;

    // 0x14148469c: mov r12, qword ptr [rbp - 0x20]
    r12 = v18404;

    // 0x1414846a4: add r9, r8
    r9 = v22758;

    // 0x1414846a7: sub rax, r8
    rax = v23071;

    // 0x1414846aa: mov rdi, qword ptr [rbp - 0x68]
    rdi = v18563;

    // 0x1414846ae: mov rcx, qword ptr [rbp - 0x60]
    rcx = v19815;

    // 0x1414846b2: or rcx, rdi
    rcx = v23101;

    // 0x1414846b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v18965;

    // 0x1414846b9: or rcx, r8
    rcx = v23112;

    // 0x1414846c0: add rax, r9
    rax = v23085;

    // 0x1414846c3: mov r9, rdx
    r9 = v22895;

    // 0x1414846cd: mov rax, qword ptr [rbp - 0x128]
    rax = v16215;

    // 0x1414846d8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v16189;

    // 0x1414846f0: or rcx, rax
    rcx = v23164;

    // 0x1414846f3: mov rdx, rcx
    rdx = v23180;

    // 0x1414846fc: mov rcx, qword ptr [rbp - 0x228]
    rcx = v11635;

    // 0x141484703: or rcx, rdi
    rcx = v23198;

    // 0x14148470c: mov rax, qword ptr [rbp - 0x238]
    rax = v9840;

    // 0x141484713: sub rax, rdx
    rax = t316;

    // 0x141484716: or rcx, qword ptr [rbp - 0xc0]
    rcx = v23209;

    // 0x14148471d: or rcx, qword ptr [rbp - 0x50]
    rcx = v23226;

    // 0x141484721: or rcx, r12
    rcx = v23233;

    // 0x141484724: or rcx, r8
    rcx = v23240;

    // 0x141484727: mov rbx, qword ptr [rbp - 0x10]
    rbx = v17781;

    // 0x14148472b: or rcx, rbx
    rcx = v23247;

    // 0x14148472e: imul rcx, rax
    rcx = v23218;

    // 0x141484732: add rcx, rdx
    rcx = t317;

    // 0x141484746: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v9590;

    // 0x141484750: imul r15, qword ptr [rbp - 0x48]
    r15 = 0x0;

    // 0x14148475f: add rcx, rsi
    rcx = 0xc8fd1472f2640aa9;

    // 0x141484762: sub rsi, r15
    rsi = v23288;

    // 0x14148477e: mov rax, qword ptr [rbp - 0x198]
    rax = v9775;

    // 0x141484789: mov rdi, r11
    rdi = v23344;

    // 0x14148478c: sub rdi, rdx
    rdi = v23346;

    // 0x14148479c: mov r14, qword ptr [rbp - 0xf8]
    r14 = v15625;

    // 0x1414847a6: imul r8, qword ptr [rbp - 0x38]
    r8 = 0x0;

    // 0x1414847ab: mov r10, rsi
    r10 = v23312;

    // 0x1414847ae: sub r10, rdx
    r10 = v23380;

    // 0x1414847b1: mov r9, r10
    r9 = v23382;

    // 0x1414847b4: sub r9, r8
    r9 = v23390;

    // 0x1414847cb: imul rdi, rbx
    rdi = 0x0;

    // 0x1414847d3: sub r11, rbx
    r11 = v23344;

    // 0x1414847dd: sub r11, rdx
    r11 = v23432;

    // 0x1414847ea: mov r13, qword ptr [rbp - 0x98]
    r13 = v18154;

    // 0x1414847f7: imul r9, r12
    r9 = 0x0;

    // 0x1414847fb: mov rax, qword ptr [rbp - 0x88]
    rax = v18592;

    // 0x141484802: sub rax, rbx
    rax = v23472;

    // 0x141484808: sub rax, rdx
    rax = v23482;

    // 0x14148480b: sub rax, r9
    rax = v23490;

    // 0x14148481b: sub r10, rbx
    r10 = v23382;

    // 0x14148481e: mov r12, qword ptr [rbp - 0x68]
    r12 = v18563;

    // 0x141484822: imul r11, r12
    r11 = 0x0;

    // 0x141484826: mov rbx, r14
    rbx = v23366;

    // 0x14148482c: sub rbx, r9
    rbx = v23532;

    // 0x14148482f: sub rbx, r11
    rbx = v23540;

    // 0x141484832: mov r14, rbx
    r14 = v23548;

    // 0x14148484e: sub r10, r9
    r10 = v23572;

    // 0x141484851: sub r10, r11
    r10 = v23580;

    // 0x141484854: sub r10, rbx
    r10 = v23588;

    // 0x141484864: imul r14, qword ptr [rbp - 0x50]
    r14 = 0x0;

    // 0x141484870: sub rsi, rdx
    rsi = v23618;

    // 0x141484876: sub rsi, r8
    rsi = v23634;

    // 0x141484879: sub rsi, r9
    rsi = v23642;

    // 0x14148487c: sub rsi, rdi
    rsi = v23650;

    // 0x14148487f: sub rsi, r11
    rsi = v23658;

    // 0x141484882: sub rsi, rbx
    rsi = v23666;

    // 0x141484885: sub rsi, r14
    rsi = v23674;

    // 0x141484895: imul r10, qword ptr [rbp - 0xc0]
    r10 = 0x0;

    // 0x14148489d: add rdx, r15
    rdx = v23298;

    // 0x1414848a0: add rdx, r8
    rdx = v23376;

    // 0x1414848a3: add rdx, rdi
    rdx = v23418;

    // 0x1414848a6: add rdx, r9
    rdx = v23468;

    // 0x1414848a9: add rdx, r11
    rdx = v23526;

    // 0x1414848ac: add rdx, rbx
    rdx = v23568;

    // 0x1414848af: add rdx, r14
    rdx = v23614;

    // 0x1414848bc: add rax, rdx
    rax = v23760;

    // 0x1414848bf: add rax, r10
    rax = v23762;

    // 0x1414848c2: mov rbx, qword ptr [rbp - 0x190]
    rbx = v9360;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t318;
    *(uint8_t*)0x7fff001fee4e = t319;
    *(uint8_t*)0x7fff001fee4d = t320;
    *(uint8_t*)0x7fff001fee4c = t321;
    *(uint8_t*)0x7fff001fee4b = t322;
    *(uint8_t*)0x7fff001fee4a = t323;
    *(uint8_t*)0x7fff001fee49 = t324;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t325;
    *(uint8_t*)0x7fff001fee76 = t326;
    *(uint8_t*)0x7fff001fee75 = t327;
    *(uint8_t*)0x7fff001fee74 = t328;
    *(uint8_t*)0x7fff001fee73 = t329;
    *(uint8_t*)0x7fff001fee72 = t330;
    *(uint8_t*)0x7fff001fee71 = t331;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t332;
    *(uint8_t*)0x7fff001fee96 = t333;
    *(uint8_t*)0x7fff001fee95 = t334;
    *(uint8_t*)0x7fff001fee94 = t335;
    *(uint8_t*)0x7fff001fee93 = t336;
    *(uint8_t*)0x7fff001fee92 = t337;
    *(uint8_t*)0x7fff001fee91 = t338;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t339;
    *(uint8_t*)0x7fff001feece = t340;
    *(uint8_t*)0x7fff001feecd = t341;
    *(uint8_t*)0x7fff001feecc = t342;
    *(uint8_t*)0x7fff001feecb = t343;
    *(uint8_t*)0x7fff001feeca = t344;
    *(uint8_t*)0x7fff001feec9 = t345;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t367;
    *(uint8_t*)0x7fff001fef46 = t368;
    *(uint8_t*)0x7fff001fef45 = t369;
    *(uint8_t*)0x7fff001fef44 = t370;
    *(uint8_t*)0x7fff001fef43 = t371;
    *(uint8_t*)0x7fff001fef42 = t372;
    *(uint8_t*)0x7fff001fef41 = t373;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t374;
    *(uint8_t*)0x7fff001fef66 = t375;
    *(uint8_t*)0x7fff001fef65 = t376;
    *(uint8_t*)0x7fff001fef64 = t377;
    *(uint8_t*)0x7fff001fef63 = t378;
    *(uint8_t*)0x7fff001fef62 = t379;
    *(uint8_t*)0x7fff001fef61 = t380;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t381;
    *(uint8_t*)0x7fff001fef96 = t382;
    *(uint8_t*)0x7fff001fef95 = t383;
    *(uint8_t*)0x7fff001fef94 = t384;
    *(uint8_t*)0x7fff001fef93 = t385;
    *(uint8_t*)0x7fff001fef92 = t386;
    *(uint8_t*)0x7fff001fef91 = t387;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t388;
    *(uint8_t*)0x7fff001fef9e = t389;
    *(uint8_t*)0x7fff001fef9d = t390;
    *(uint8_t*)0x7fff001fef9c = t391;
    *(uint8_t*)0x7fff001fef9b = t392;
    *(uint8_t*)0x7fff001fef9a = t393;
    *(uint8_t*)0x7fff001fef99 = t394;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t395;
    *(uint8_t*)0x7fff001fefb6 = t396;
    *(uint8_t*)0x7fff001fefb5 = t397;
    *(uint8_t*)0x7fff001fefb4 = t398;
    *(uint8_t*)0x7fff001fefb3 = t399;
    *(uint8_t*)0x7fff001fefb2 = t400;
    *(uint8_t*)0x7fff001fefb1 = t401;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140477d62: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14278da40: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14278da51: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a07dc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a07dde: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141a07dfc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1e6883956be89bd3;

    // 0x141a07e0f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1e6883956be89bd4;

    // 0x141a07e16: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x141a07e45: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x10d59a3861c7d267;

    // 0x141a07e58: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x10d59a3861c7d268;

    // 0x141a07e5e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2927;

    // 0x141a07e72: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2946;

    // 0x141a07e83: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2967;

    // 0x141a07e9e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3003;

    // 0x141a07f13: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3016;

    // 0x141a07f46: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3107;

    // 0x141a07f64: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3231;

    // 0x141a07f6b: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2944;

    // 0x141a07fad: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a07ff2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf5c1af12f94f3d26;

    // 0x141a08056: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3551;

    // 0x141a0806e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t402;
    *(uint8_t*)0x7fff001fecf6 = t403;
    *(uint8_t*)0x7fff001fecf5 = t404;
    *(uint8_t*)0x7fff001fecf4 = t405;
    *(uint8_t*)0x7fff001fecf3 = t406;
    *(uint8_t*)0x7fff001fecf2 = t407;
    *(uint8_t*)0x7fff001fecf1 = t408;
    *(uint64_t*)0x7fff001fecf0 = v3488;

    // 0x141a08082: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3603;

    // 0x141a0809f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t409;
    *(uint8_t*)0x7fff001fecee = t410;
    *(uint8_t*)0x7fff001feced = t411;
    *(uint8_t*)0x7fff001fecec = t412;
    *(uint8_t*)0x7fff001feceb = t413;
    *(uint8_t*)0x7fff001fecea = t414;
    *(uint8_t*)0x7fff001fece9 = t415;
    *(uint64_t*)0x7fff001fece8 = v3639;

    // 0x141a080c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3669;

    // 0x141a080f1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3735;

    // 0x141a08129: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t416;
    *(uint8_t*)0x7fff001fed7e = t417;
    *(uint8_t*)0x7fff001fed7d = t418;
    *(uint8_t*)0x7fff001fed7c = t419;
    *(uint8_t*)0x7fff001fed7b = t420;
    *(uint8_t*)0x7fff001fed7a = t421;
    *(uint8_t*)0x7fff001fed79 = t422;
    *(uint64_t*)0x7fff001fed78 = v3800;

    // 0x141a0813a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t423;
    *(uint8_t*)0x7fff001fedee = t424;
    *(uint8_t*)0x7fff001feded = t425;
    *(uint8_t*)0x7fff001fedec = t426;
    *(uint8_t*)0x7fff001fedeb = t427;
    *(uint8_t*)0x7fff001fedea = t428;
    *(uint8_t*)0x7fff001fede9 = t429;
    *(uint64_t*)0x7fff001fede8 = v3821;

    // 0x141a0817e: cmp r9, r11
    *(bytes<0>*)<sym> = t430;

    // 0x141a08181: adc esi, 0
    *(bytes<0>*)<sym> = t431;

    // 0x141a081c7: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3390;

    // 0x141a081de: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4036;

    // 0x141a0827d: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v4217;

    // 0x141a0829e: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x141a082f2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t432;
    *(uint8_t*)0x7fff001fed96 = t433;
    *(uint8_t*)0x7fff001fed95 = t434;
    *(uint8_t*)0x7fff001fed94 = t435;
    *(uint8_t*)0x7fff001fed93 = t436;
    *(uint8_t*)0x7fff001fed92 = t437;
    *(uint8_t*)0x7fff001fed91 = t438;
    *(uint64_t*)0x7fff001fed90 = v4336;

    // 0x141a08323: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3423;

    // 0x141a0832a: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4410;

    // 0x141a08458: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4760;

    // 0x141a08463: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t439;
    *(uint8_t*)0x7fff001fee16 = t440;
    *(uint8_t*)0x7fff001fee15 = t441;
    *(uint8_t*)0x7fff001fee14 = t442;
    *(uint8_t*)0x7fff001fee13 = t443;
    *(uint8_t*)0x7fff001fee12 = t444;
    *(uint8_t*)0x7fff001fee11 = t445;
    *(uint64_t*)0x7fff001fee10 = v4773;

    // 0x141a0846b: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v4786;

    // 0x141a08476: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v4799;

    // 0x141a08481: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t453;
    *(uint8_t*)0x7fff001fed26 = t454;
    *(uint8_t*)0x7fff001fed25 = t455;
    *(uint8_t*)0x7fff001fed24 = t456;
    *(uint8_t*)0x7fff001fed23 = t457;
    *(uint8_t*)0x7fff001fed22 = t458;
    *(uint8_t*)0x7fff001fed21 = t459;
    *(uint64_t*)0x7fff001fed20 = v4812;

    // 0x141a0848f: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
    *(uint64_t*)0x7fff001fed80 = v4825;

    // 0x141a0849d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t467;
    *(uint8_t*)0x7fff001fee0e = t468;
    *(uint8_t*)0x7fff001fee0d = t469;
    *(uint8_t*)0x7fff001fee0c = t470;
    *(uint8_t*)0x7fff001fee0b = t471;
    *(uint8_t*)0x7fff001fee0a = t472;
    *(uint8_t*)0x7fff001fee09 = t473;
    *(uint64_t*)0x7fff001fee08 = v4838;

    // 0x141a084a8: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t474;
    *(uint8_t*)0x7fff001fed06 = t475;
    *(uint8_t*)0x7fff001fed05 = t476;
    *(uint8_t*)0x7fff001fed04 = t477;
    *(uint8_t*)0x7fff001fed03 = t478;
    *(uint8_t*)0x7fff001fed02 = t479;
    *(uint8_t*)0x7fff001fed01 = t480;
    *(uint64_t*)0x7fff001fed00 = v4851;

    // 0x141a084c1: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x7fff001ff07f = t481;
    *(uint8_t*)0x7fff001ff07e = t482;
    *(uint8_t*)0x7fff001ff07d = t483;
    *(uint8_t*)0x7fff001ff07c = t484;
    *(uint8_t*)0x7fff001ff07b = t485;
    *(uint8_t*)0x7fff001ff07a = t486;
    *(uint8_t*)0x7fff001ff079 = t487;
    *(uint64_t*)0x7fff001ff078 = v4868;

    // 0x141a084db: cmp rax, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x141a084f0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4920;

    // 0x141a084f8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4933;

    // 0x141a0853a: and ebx, edi
    *(bytes<0>*)<sym> = t489;

    // 0x141a0853c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t490;
    *(uint8_t*)0x7fff001fed1e = t491;
    *(uint8_t*)0x7fff001fed1d = t492;
    *(uint8_t*)0x7fff001fed1c = t493;
    *(uint8_t*)0x7fff001fed1b = t494;
    *(uint8_t*)0x7fff001fed1a = t495;
    *(uint8_t*)0x7fff001fed19 = t496;
    *(uint64_t*)0x7fff001fed18 = v4997;

    // 0x141a08589: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5086;

    // 0x141a085cf: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5166;

    // 0x141a085eb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5196;

    // 0x141a0863d: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v5289;

    // 0x141a0865d: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5331;

    // 0x141a08674: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5355;

    // 0x141a086a7: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbb = 0xa1;
    *(uint8_t*)0x7fff001fedba = 0x46;
    *(uint8_t*)0x7fff001fedb9 = 0xf6;
    *(uint64_t*)0x7fff001fedb8 = v5426;

    // 0x141a086d9: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v5497;

    // 0x141a0871f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5583;

    // 0x141a0884e: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v5924;

    // 0x141a088c5: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5997;

    // 0x141a088cc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t497;
    *(uint8_t*)0x7fff001fee2e = t498;
    *(uint8_t*)0x7fff001fee2d = t499;
    *(uint8_t*)0x7fff001fee2c = t500;
    *(uint8_t*)0x7fff001fee2b = t501;
    *(uint8_t*)0x7fff001fee2a = t502;
    *(uint8_t*)0x7fff001fee29 = t503;
    *(uint64_t*)0x7fff001fee28 = v6107;

    // 0x141a08952: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v6291;

    // 0x141a0897e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t511;
    *(uint8_t*)0x7fff001fed4e = t512;
    *(uint8_t*)0x7fff001fed4d = t513;
    *(uint8_t*)0x7fff001fed4c = t514;
    *(uint8_t*)0x7fff001fed4b = t515;
    *(uint8_t*)0x7fff001fed4a = t516;
    *(uint8_t*)0x7fff001fed49 = t517;
    *(uint64_t*)0x7fff001fed48 = v6325;

    // 0x141a089ba: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v6199;

    // 0x141a089ff: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t518;
    *(uint8_t*)0x7fff001fedd6 = t519;
    *(uint8_t*)0x7fff001fedd5 = t520;
    *(uint8_t*)0x7fff001fedd4 = t521;
    *(uint8_t*)0x7fff001fedd3 = t522;
    *(uint8_t*)0x7fff001fedd2 = t523;
    *(uint8_t*)0x7fff001fedd1 = t524;
    *(uint64_t*)0x7fff001fedd0 = v6503;

    // 0x141a08a47: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v6280;

    // 0x141a08a5a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6616;

    // 0x141a08a78: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t525;
    *(uint8_t*)0x7fff001fedb6 = t526;
    *(uint8_t*)0x7fff001fedb5 = t527;
    *(uint8_t*)0x7fff001fedb4 = t528;
    *(uint8_t*)0x7fff001fedb3 = t529;
    *(uint8_t*)0x7fff001fedb2 = t530;
    *(uint8_t*)0x7fff001fedb1 = t531;
    *(uint64_t*)0x7fff001fedb0 = v6661;

    // 0x141a08aa6: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08aae: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141a08adb: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08ae4: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08af4: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x141a08afe: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffd0000;

    // 0x141a08b7f: cmp rcx, rdx
    *(bytes<0>*)<sym> = v7029;

    // 0x141a08b82: adc r8d, edi
    *(bytes<0>*)<sym> = t532;

    // 0x141a08c4b: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08c88: cmp r14, r9
    *(bytes<0>*)<sym> = v7240;

    // 0x141a08ca6: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc7;
    *(uint64_t*)0x7fff001ff008 = v7460;

    // 0x141a08caa: cmp r8, r9
    *(bytes<0>*)<sym> = v7282;

    // 0x141a08cd2: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08ce0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v7545;

    // 0x141a08ce8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v7558;

    // 0x141a08cf1: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t547;
    *(uint8_t*)0x7fff001fee76 = t548;
    *(uint8_t*)0x7fff001fee75 = t549;
    *(uint8_t*)0x7fff001fee74 = t550;
    *(uint8_t*)0x7fff001fee73 = t551;
    *(uint8_t*)0x7fff001fee72 = t552;
    *(uint8_t*)0x7fff001fee71 = t553;
    *(uint64_t*)0x7fff001fee70 = v7571;

    // 0x141a08cfa: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t554;
    *(uint8_t*)0x7fff001fee8e = t555;
    *(uint8_t*)0x7fff001fee8d = t556;
    *(uint8_t*)0x7fff001fee8c = t557;
    *(uint8_t*)0x7fff001fee8b = t558;
    *(uint8_t*)0x7fff001fee8a = t559;
    *(uint8_t*)0x7fff001fee89 = t560;
    *(uint64_t*)0x7fff001fee88 = v7584;

    // 0x141a08cff: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t561;
    *(uint8_t*)0x7fff001fef2e = t562;
    *(uint8_t*)0x7fff001fef2d = t563;
    *(uint8_t*)0x7fff001fef2c = t564;
    *(uint8_t*)0x7fff001fef2b = t565;
    *(uint8_t*)0x7fff001fef2a = t566;
    *(uint8_t*)0x7fff001fef29 = t567;
    *(uint64_t*)0x7fff001fef28 = v7170;

    // 0x141a08d46: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7694;

    // 0x141a08d75: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t568;
    *(uint8_t*)0x7fff001fef46 = t569;
    *(uint8_t*)0x7fff001fef45 = t570;
    *(uint8_t*)0x7fff001fef44 = t571;
    *(uint8_t*)0x7fff001fef43 = t572;
    *(uint8_t*)0x7fff001fef42 = t573;
    *(uint8_t*)0x7fff001fef41 = t574;
    *(uint64_t*)0x7fff001fef40 = v7731;

    // 0x141a08da0: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t575;
    *(uint8_t*)0x7fff001fef66 = t576;
    *(uint8_t*)0x7fff001fef65 = t577;
    *(uint8_t*)0x7fff001fef64 = t578;
    *(uint8_t*)0x7fff001fef63 = t579;
    *(uint8_t*)0x7fff001fef62 = t580;
    *(uint8_t*)0x7fff001fef61 = t581;
    *(uint64_t*)0x7fff001fef60 = v7762;

    // 0x141a08dc5: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t582;
    *(uint8_t*)0x7fff001fef96 = t583;
    *(uint8_t*)0x7fff001fef95 = t584;
    *(uint8_t*)0x7fff001fef94 = t585;
    *(uint8_t*)0x7fff001fef93 = t586;
    *(uint8_t*)0x7fff001fef92 = t587;
    *(uint8_t*)0x7fff001fef91 = t588;
    *(uint64_t*)0x7fff001fef90 = v7794;

    // 0x141a08ea6: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t589;
    *(uint8_t*)0x7fff001fef9e = t590;
    *(uint8_t*)0x7fff001fef9d = t591;
    *(uint8_t*)0x7fff001fef9c = t592;
    *(uint8_t*)0x7fff001fef9b = t593;
    *(uint8_t*)0x7fff001fef9a = t594;
    *(uint8_t*)0x7fff001fef99 = t595;
    *(uint64_t*)0x7fff001fef98 = v8017;

    // 0x141a08f14: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v8155;

    // 0x141a08f66: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8236;

    // 0x141a08f7b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8257;

    // 0x1403ab716: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab71a;

    // 0x14023c7b0: push r15
    *(uint8_t*)0x7fff001feff7 = t603;
    *(uint8_t*)0x7fff001feff6 = t604;
    *(uint8_t*)0x7fff001feff5 = t605;
    *(uint8_t*)0x7fff001feff4 = t606;
    *(uint8_t*)0x7fff001feff3 = t607;
    *(uint8_t*)0x7fff001feff2 = t608;
    *(uint8_t*)0x7fff001feff1 = t609;
    *(uint64_t*)0x7fff001feff0 = v8512;

    // 0x14023c7b2: push r14
    *(uint8_t*)0x7fff001fefef = t610;
    *(uint8_t*)0x7fff001fefee = t611;
    *(uint8_t*)0x7fff001fefed = t612;
    *(uint8_t*)0x7fff001fefec = t613;
    *(uint8_t*)0x7fff001fefeb = t614;
    *(uint8_t*)0x7fff001fefea = t615;
    *(uint8_t*)0x7fff001fefe9 = t616;
    *(uint64_t*)0x7fff001fefe8 = v8488;

    // 0x14023c7b4: push r13
    *(uint8_t*)0x7fff001fefe7 = t617;
    *(uint8_t*)0x7fff001fefe6 = t618;
    *(uint8_t*)0x7fff001fefe5 = t619;
    *(uint8_t*)0x7fff001fefe4 = t620;
    *(uint8_t*)0x7fff001fefe3 = t621;
    *(uint8_t*)0x7fff001fefe2 = t622;
    *(uint8_t*)0x7fff001fefe1 = t623;
    *(uint64_t*)0x7fff001fefe0 = v8510;

    // 0x14023c7b6: push r12
    *(uint8_t*)0x7fff001fefdf = t624;
    *(uint8_t*)0x7fff001fefde = t625;
    *(uint8_t*)0x7fff001fefdd = t626;
    *(uint8_t*)0x7fff001fefdc = t627;
    *(uint8_t*)0x7fff001fefdb = t628;
    *(uint8_t*)0x7fff001fefda = t629;
    *(uint8_t*)0x7fff001fefd9 = t630;
    *(uint64_t*)0x7fff001fefd8 = v8486;

    // 0x14023c7b8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t631;
    *(uint8_t*)0x7fff001fefd6 = t632;
    *(uint8_t*)0x7fff001fefd5 = t633;
    *(uint8_t*)0x7fff001fefd4 = t634;
    *(uint8_t*)0x7fff001fefd3 = t635;
    *(uint8_t*)0x7fff001fefd2 = t636;
    *(uint8_t*)0x7fff001fefd1 = t637;
    *(uint64_t*)0x7fff001fefd0 = v8496;

    // 0x14023c7b9: push rdi
    *(uint8_t*)0x7fff001fefcf = t638;
    *(uint8_t*)0x7fff001fefce = t639;
    *(uint8_t*)0x7fff001fefcd = t640;
    *(uint8_t*)0x7fff001fefcc = t641;
    *(uint8_t*)0x7fff001fefcb = t642;
    *(uint8_t*)0x7fff001fefca = t643;
    *(uint8_t*)0x7fff001fefc9 = t644;
    *(uint64_t*)0x7fff001fefc8 = v8528;

    // 0x14023c7ba: push rbp
    *(uint8_t*)0x7fff001fefc7 = t645;
    *(uint8_t*)0x7fff001fefc6 = t646;
    *(uint8_t*)0x7fff001fefc5 = t647;
    *(uint8_t*)0x7fff001fefc4 = t648;
    *(uint8_t*)0x7fff001fefc3 = t649;
    *(uint8_t*)0x7fff001fefc2 = t650;
    *(uint8_t*)0x7fff001fefc1 = t651;
    *(uint64_t*)0x7fff001fefc0 = v8518;

    // 0x14023c7bb: push rbx
    *(uint8_t*)0x7fff001fefbf = t652;
    *(uint8_t*)0x7fff001fefbe = t653;
    *(uint8_t*)0x7fff001fefbd = t654;
    *(uint8_t*)0x7fff001fefbc = t655;
    *(uint8_t*)0x7fff001fefbb = t656;
    *(uint8_t*)0x7fff001fefba = t657;
    *(uint8_t*)0x7fff001fefb9 = t658;
    *(uint64_t*)0x7fff001fefb8 = v8526;

    // 0x14023c7c3: mov ebp, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x14023c7e7: test r9, r9
    *(bytes<0>*)<sym> = v8506;

    // 0x1403ab722: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab727;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t660;
    *(uint8_t*)0x7fff001fee4e = t661;
    *(uint8_t*)0x7fff001fee4d = t662;
    *(uint8_t*)0x7fff001fee4c = t663;
    *(uint8_t*)0x7fff001fee4b = t664;
    *(uint8_t*)0x7fff001fee4a = t665;
    *(uint8_t*)0x7fff001fee49 = t666;
    *(uint64_t*)0x7fff001fee48 = v8682;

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
    *(uint8_t*)0x7fff001fee77 = t667;
    *(uint8_t*)0x7fff001fee76 = t668;
    *(uint8_t*)0x7fff001fee75 = t669;
    *(uint8_t*)0x7fff001fee74 = t670;
    *(uint8_t*)0x7fff001fee73 = t671;
    *(uint8_t*)0x7fff001fee72 = t672;
    *(uint8_t*)0x7fff001fee71 = t673;
    *(uint64_t*)0x7fff001fee70 = v8482;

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
    *(uint8_t*)0x7fff001fee8f = t674;
    *(uint8_t*)0x7fff001fee8e = t675;
    *(uint8_t*)0x7fff001fee8d = t676;
    *(uint8_t*)0x7fff001fee8c = t677;
    *(uint8_t*)0x7fff001fee8b = t678;
    *(uint8_t*)0x7fff001fee8a = t679;
    *(uint8_t*)0x7fff001fee89 = t680;
    *(uint64_t*)0x7fff001fee88 = v8733;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t681;
    *(uint8_t*)0x7fff001fee96 = t682;
    *(uint8_t*)0x7fff001fee95 = t683;
    *(uint8_t*)0x7fff001fee94 = t684;
    *(uint8_t*)0x7fff001fee93 = t685;
    *(uint8_t*)0x7fff001fee92 = t686;
    *(uint8_t*)0x7fff001fee91 = t687;
    *(uint64_t*)0x7fff001fee90 = v8739;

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
    *(uint8_t*)0x7fff001feecf = t688;
    *(uint8_t*)0x7fff001feece = t689;
    *(uint8_t*)0x7fff001feecd = t690;
    *(uint8_t*)0x7fff001feecc = t691;
    *(uint8_t*)0x7fff001feecb = t692;
    *(uint8_t*)0x7fff001feeca = t693;
    *(uint8_t*)0x7fff001feec9 = t694;
    *(uint64_t*)0x7fff001feec8 = v8730;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8711;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8954;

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
    *(uint64_t*)0x7fff001fee30 = v8968;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9002;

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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9015;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t695;
    *(uint8_t*)0x7fff001fee26 = t696;
    *(uint8_t*)0x7fff001fee25 = t697;
    *(uint8_t*)0x7fff001fee24 = t698;
    *(uint8_t*)0x7fff001fee23 = t699;
    *(uint8_t*)0x7fff001fee22 = t700;
    *(uint8_t*)0x7fff001fee21 = t701;
    *(uint64_t*)0x7fff001fee20 = v8721;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v9077;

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
    *(uint8_t*)0x7fff001fef2f = t702;
    *(uint8_t*)0x7fff001fef2e = t703;
    *(uint8_t*)0x7fff001fef2d = t704;
    *(uint8_t*)0x7fff001fef2c = t705;
    *(uint8_t*)0x7fff001fef2b = t706;
    *(uint8_t*)0x7fff001fef2a = t707;
    *(uint8_t*)0x7fff001fef29 = t708;
    *(uint64_t*)0x7fff001fef28 = v8506;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v9093;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t709;
    *(uint8_t*)0x7fff001fef3e = t710;
    *(uint8_t*)0x7fff001fef3d = t711;
    *(uint8_t*)0x7fff001fef3c = t712;
    *(uint8_t*)0x7fff001fef3b = t713;
    *(uint8_t*)0x7fff001fef3a = t714;
    *(uint8_t*)0x7fff001fef39 = t715;
    *(uint64_t*)0x7fff001fef38 = v8736;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t716;
    *(uint8_t*)0x7fff001fef46 = t717;
    *(uint8_t*)0x7fff001fef45 = t718;
    *(uint8_t*)0x7fff001fef44 = t719;
    *(uint8_t*)0x7fff001fef43 = t720;
    *(uint8_t*)0x7fff001fef42 = t721;
    *(uint8_t*)0x7fff001fef41 = t722;
    *(uint64_t*)0x7fff001fef40 = v8742;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8514;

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
    *(uint8_t*)0x7fff001fef67 = t723;
    *(uint8_t*)0x7fff001fef66 = t724;
    *(uint8_t*)0x7fff001fef65 = t725;
    *(uint8_t*)0x7fff001fef64 = t726;
    *(uint8_t*)0x7fff001fef63 = t727;
    *(uint8_t*)0x7fff001fef62 = t728;
    *(uint8_t*)0x7fff001fef61 = t729;
    *(uint64_t*)0x7fff001fef60 = v8724;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8520;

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
    *(uint8_t*)0x7fff001fef97 = t730;
    *(uint8_t*)0x7fff001fef96 = t731;
    *(uint8_t*)0x7fff001fef95 = t732;
    *(uint8_t*)0x7fff001fef94 = t733;
    *(uint8_t*)0x7fff001fef93 = t734;
    *(uint8_t*)0x7fff001fef92 = t735;
    *(uint8_t*)0x7fff001fef91 = t736;
    *(uint64_t*)0x7fff001fef90 = v9090;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t737;
    *(uint8_t*)0x7fff001fef9e = t738;
    *(uint8_t*)0x7fff001fef9d = t739;
    *(uint8_t*)0x7fff001fef9c = t740;
    *(uint8_t*)0x7fff001fef9b = t741;
    *(uint8_t*)0x7fff001fef9a = t742;
    *(uint8_t*)0x7fff001fef99 = t743;
    *(uint64_t*)0x7fff001fef98 = v8727;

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
    *(uint8_t*)0x7fff001fefb7 = t744;
    *(uint8_t*)0x7fff001fefb6 = t745;
    *(uint8_t*)0x7fff001fefb5 = t746;
    *(uint8_t*)0x7fff001fefb4 = t747;
    *(uint8_t*)0x7fff001fefb3 = t748;
    *(uint8_t*)0x7fff001fefb2 = t749;
    *(uint8_t*)0x7fff001fefb1 = t750;
    *(uint64_t*)0x7fff001fefb0 = v8689;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ab731: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9364;

    // 0x14023bc75: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9397;

    // 0x14023bc86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9418;

    // 0x141481d4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t723;
    *(uint8_t*)0x7fff001fee36 = t724;
    *(uint8_t*)0x7fff001fee35 = t725;
    *(uint8_t*)0x7fff001fee34 = t726;
    *(uint8_t*)0x7fff001fee33 = t727;
    *(uint8_t*)0x7fff001fee32 = t728;
    *(uint8_t*)0x7fff001fee31 = t729;
    *(uint64_t*)0x7fff001fee30 = v8724;

    // 0x141481d6f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe0b5d2f762b7a363;

    // 0x141481d72: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141481d83: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe0b5d2f762b7a364;

    // 0x141481d90: mov eax, esi
    *(bytes<0>*)<sym> = t751;

    // 0x141481d92: and eax, r8d
    *(bytes<0>*)<sym> = t752;

    // 0x141481d95: lea ecx, [rsi + 0x101]
    *(bytes<0>*)<sym> = t753;

    // 0x141481d9b: and ecx, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x141481da4: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t755;
    *(uint8_t*)0x7fff001fed36 = t756;
    *(uint8_t*)0x7fff001fed35 = t757;
    *(uint8_t*)0x7fff001fed34 = t758;
    *(uint8_t*)0x7fff001fed33 = t759;
    *(uint8_t*)0x7fff001fed32 = t760;
    *(uint8_t*)0x7fff001fed31 = t761;
    *(uint64_t*)0x7fff001fed30 = v9479;

    // 0x141481daf: mov esi, edx
    *(bytes<0>*)<sym> = t762;

    // 0x141481db1: and esi, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x141481db4: cmp ecx, eax
    *(bytes<0>*)<sym> = t764;

    // 0x141481db6: adc edx, 0
    *(bytes<0>*)<sym> = t765;

    // 0x141481dbd: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x29;
    *(uint8_t*)0x7fff001fec96 = 0xde;
    *(uint8_t*)0x7fff001fec95 = 0xf5;
    *(uint8_t*)0x7fff001fec94 = 0x4c;
    *(uint8_t*)0x7fff001fec93 = 0xf2;
    *(uint8_t*)0x7fff001fec92 = 0xbf;
    *(uint8_t*)0x7fff001fec91 = 0xd9;
    *(uint64_t*)0x7fff001fec90 = v9590;

    // 0x141481dc6: and eax, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x141481dd7: cmp eax, esi
    *(bytes<0>*)<sym> = t767;

    // 0x141481ddc: movzx eax, dl
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x141481e26: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t770;
    *(uint8_t*)0x7fff001fec3e = t771;
    *(uint8_t*)0x7fff001fec3d = t772;
    *(uint8_t*)0x7fff001fec3c = t773;
    *(uint8_t*)0x7fff001fec3b = t774;
    *(uint8_t*)0x7fff001fec3a = t775;
    *(uint8_t*)0x7fff001fec39 = t776;
    *(uint64_t*)0x7fff001fec38 = v9719;

    // 0x141481e36: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t777;
    *(uint8_t*)0x7fff001fec2e = t778;
    *(uint8_t*)0x7fff001fec2d = t779;
    *(uint8_t*)0x7fff001fec2c = t780;
    *(uint8_t*)0x7fff001fec2b = t781;
    *(uint8_t*)0x7fff001fec2a = t782;
    *(uint8_t*)0x7fff001fec29 = t783;
    *(uint64_t*)0x7fff001fec28 = v9736;

    // 0x141481e42: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t784;
    *(uint8_t*)0x7fff001fec26 = t785;
    *(uint8_t*)0x7fff001fec25 = t786;
    *(uint8_t*)0x7fff001fec24 = t787;
    *(uint8_t*)0x7fff001fec23 = t788;
    *(uint8_t*)0x7fff001fec22 = t789;
    *(uint8_t*)0x7fff001fec21 = t790;
    *(uint64_t*)0x7fff001fec20 = v9749;

    // 0x141481e51: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9762;

    // 0x141481e5d: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v9775;

    // 0x141481e6c: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9788;

    // 0x141481e7b: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t791;
    *(uint8_t*)0x7fff001fec16 = t792;
    *(uint8_t*)0x7fff001fec15 = t793;
    *(uint8_t*)0x7fff001fec14 = t794;
    *(uint8_t*)0x7fff001fec13 = t795;
    *(uint8_t*)0x7fff001fec12 = t796;
    *(uint8_t*)0x7fff001fec11 = t797;
    *(uint64_t*)0x7fff001fec10 = v9801;

    // 0x141481e8a: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = t798;
    *(uint8_t*)0x7fff001fec06 = t799;
    *(uint8_t*)0x7fff001fec05 = t800;
    *(uint8_t*)0x7fff001fec04 = t801;
    *(uint8_t*)0x7fff001fec03 = t802;
    *(uint8_t*)0x7fff001fec02 = t803;
    *(uint8_t*)0x7fff001fec01 = t804;
    *(uint64_t*)0x7fff001fec00 = v9814;

    // 0x141481e99: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t805;
    *(uint8_t*)0x7fff001fecde = t806;
    *(uint8_t*)0x7fff001fecdd = t807;
    *(uint8_t*)0x7fff001fecdc = t808;
    *(uint8_t*)0x7fff001fecdb = t809;
    *(uint8_t*)0x7fff001fecda = t810;
    *(uint8_t*)0x7fff001fecd9 = t811;
    *(uint64_t*)0x7fff001fecd8 = v9827;

    // 0x141481ea8: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = t812;
    *(uint8_t*)0x7fff001febfe = t813;
    *(uint8_t*)0x7fff001febfd = t814;
    *(uint8_t*)0x7fff001febfc = t815;
    *(uint8_t*)0x7fff001febfb = t816;
    *(uint8_t*)0x7fff001febfa = t817;
    *(uint8_t*)0x7fff001febf9 = t818;
    *(uint64_t*)0x7fff001febf8 = v9840;

    // 0x141481f21: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9859;

    // 0x141481f54: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v9966;

    // 0x141481f77: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0xde;
    *(uint8_t*)0x7fff001fec36 = 0x4f;
    *(uint8_t*)0x7fff001fec35 = 0xf8;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0xff;
    *(uint8_t*)0x7fff001fec32 = 0xde;
    *(uint8_t*)0x7fff001fec31 = 0xc;
    *(uint64_t*)0x7fff001fec30 = v10083;

    // 0x141481fc1: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0xf0;
    *(uint8_t*)0x7fff001fec46 = 0x83;
    *(uint8_t*)0x7fff001fec45 = 0xcc;
    *(uint8_t*)0x7fff001fec44 = 0x4;
    *(uint8_t*)0x7fff001fec43 = 0x7d;
    *(uint8_t*)0x7fff001fec42 = 0x9b;
    *(uint8_t*)0x7fff001fec41 = 0x79;
    *(uint64_t*)0x7fff001fec40 = v10170;

    // 0x141481fd9: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v9481;

    // 0x141482020: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v10190;

    // 0x141482039: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v9514;

    // 0x14148204c: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10348;

    // 0x14148207f: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141482084: cmp r14d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148209f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10455;

    // 0x1414820a3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482136: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee77a8b44c952e97;

    // 0x14148213d: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14148214e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10365;

    // 0x141482181: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6b94b7ffd54888b7;

    // 0x141482188: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414821cb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x621da815517c05e3;

    // 0x1414821d2: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14148220c: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v9360;

    // 0x141482247: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482250: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10977;

    // 0x14148228f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482298: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1414822a8: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v10371;

    // 0x1414822e0: cmp r12, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414822eb: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141482301: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v11203;

    // 0x14148230e: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xff;

    // 0x141482314: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141482325: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v11255;

    // 0x1414823c0: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v11348;

    // 0x1414823e3: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v11340;

    // 0x141482409: mov byte ptr [rbp - 0x12], r12b
    *(uint8_t*)0x7fff001fee1e = 0x1;

    // 0x141482448: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc95e34c7e42b78fb;

    // 0x14148244e: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14148245c: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v11635;

    // 0x141482485: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x20;

    // 0x141482496: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482537: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482541: mov dword ptr [rbp - 0x168], r8d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x1;
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x141482577: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x6a;
    *(uint8_t*)0x7fff001fec76 = 0xd2;
    *(uint8_t*)0x7fff001fec75 = 0xf8;
    *(uint8_t*)0x7fff001fec74 = 0xfd;
    *(uint8_t*)0x7fff001fec73 = 0xa2;
    *(uint8_t*)0x7fff001fec72 = 0x94;
    *(uint8_t*)0x7fff001fec71 = 0x8f;
    *(uint64_t*)0x7fff001fec70 = v11870;

    // 0x14148258a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482594: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v12013;

    // 0x1414825da: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414825e6: mov dword ptr [rbp - 0x164], esi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint32_t*)0x7fff001feccc = 0x1;

    // 0x1414825f4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v12125;

    // 0x141482618: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v12163;

    // 0x141482666: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v12251;

    // 0x1414826c0: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v12159;

    // 0x141482738: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482745: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v12516;

    // 0x141482753: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12536;

    // 0x141482765: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12558;

    // 0x141482778: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v12588;

    // 0x141482789: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14148279a: mov dword ptr [rbp - 0x170], edi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1414827a6: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12626;

    // 0x1414827b1: mov dword ptr [rbp - 0x16c], edx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint32_t*)0x7fff001fecc4 = 0x0;

    // 0x1414827c0: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1414827d0: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v12719;

    // 0x1414827da: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v11745;

    // 0x1414827e0: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1414827f9: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482808: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148281a: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141482820: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148282f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482863: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141482869: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14148287c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414828e8: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x2e;
    *(uint8_t*)0x7fff001fec66 = 0x14;
    *(uint8_t*)0x7fff001fec65 = 0xe8;
    *(uint8_t*)0x7fff001fec64 = 0xb9;
    *(uint8_t*)0x7fff001fec63 = 0x21;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0x29;
    *(uint64_t*)0x7fff001fec60 = v13162;

    // 0x141482910: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13201;

    // 0x14148291e: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x17783f9b;

    // 0x141482930: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148293d: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148295f: test ecx, ecx
    *(bytes<0>*)<sym> = 0x887c065;

    // 0x14148296a: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x3440dd69;

    // 0x14148297a: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = 0xbbf2297;

    // 0x14148298a: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482992: test ecx, ecx
    *(bytes<0>*)<sym> = 0xbbf2297;

    // 0x14148299e: mov byte ptr [rbp - 0x11], r13b
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x1414829ab: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13456;

    // 0x1414829de: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x17;
    *(uint8_t*)0x7fff001fec4a = 0x78;
    *(uint8_t*)0x7fff001fec49 = 0x3f;
    *(uint64_t*)0x7fff001fec48 = v13545;

    // 0x1414829e8: cmp dword ptr [rbp - 0x20], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414829fb: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x34;
    *(uint8_t*)0x7fff001fec52 = 0x40;
    *(uint8_t*)0x7fff001fec51 = 0xdd;
    *(uint64_t*)0x7fff001fec50 = v13590;

    // 0x141482a06: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482a0c: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482a2b: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13661;

    // 0x141482b41: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v13528;

    // 0x141482b8f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14112;

    // 0x141482b96: cmp dword ptr [rbp - 0x98], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482ba9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14149;

    // 0x141482bb5: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v14168;

    // 0x141482bc5: mov dword ptr [rbp - 0x130], edx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x141482bcb: cmp dword ptr [rbp - 0xd8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482be2: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v14145;

    // 0x141482c00: cmp dword ptr [rbp - 0xa8], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c1b: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c2a: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c44: cmp dword ptr [rbp - 0x74], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c5e: cmp dword ptr [rbp - 0x118], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c69: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141482c7b: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v14251;

    // 0x141482dab: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x141482dbd: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v14839;

    // 0x141482dd3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14894;

    // 0x141482dfd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14962;

    // 0x141482f68: cmp r10, rcx
    *(bytes<0>*)<sym> = t819;

    // 0x141482f99: and r8d, edi
    *(bytes<0>*)<sym> = t820;

    // 0x141482f9c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t821;
    *(uint8_t*)0x7fff001fed36 = t822;
    *(uint8_t*)0x7fff001fed35 = t823;
    *(uint8_t*)0x7fff001fed34 = t824;
    *(uint8_t*)0x7fff001fed33 = t825;
    *(uint8_t*)0x7fff001fed32 = t826;
    *(uint8_t*)0x7fff001fed31 = t827;
    *(uint64_t*)0x7fff001fed30 = v15421;

    // 0x141482fb1: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x63;
    *(uint8_t*)0x7fff001fece6 = 0x8b;
    *(uint8_t*)0x7fff001fece5 = 0x82;
    *(uint8_t*)0x7fff001fece4 = 0xd;
    *(uint8_t*)0x7fff001fece3 = 0x2;
    *(uint8_t*)0x7fff001fece2 = 0xd7;
    *(uint8_t*)0x7fff001fece1 = 0x39;
    *(uint64_t*)0x7fff001fece0 = v15450;

    // 0x141482fc7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15478;

    // 0x141482ff8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15540;

    // 0x14148303d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xc9;
    *(uint8_t*)0x7fff001fed3e = 0xd1;
    *(uint8_t*)0x7fff001fed3d = 0xc3;
    *(uint8_t*)0x7fff001fed3c = 0x4d;
    *(uint8_t*)0x7fff001fed3b = 0xb1;
    *(uint8_t*)0x7fff001fed3a = 0x3;
    *(uint8_t*)0x7fff001fed39 = 0x48;
    *(uint64_t*)0x7fff001fed38 = v15625;

    // 0x14148304d: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141483050: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t828;
    *(uint8_t*)0x7fff001fed66 = t829;
    *(uint8_t*)0x7fff001fed65 = t830;
    *(uint8_t*)0x7fff001fed64 = t831;
    *(uint8_t*)0x7fff001fed63 = t832;
    *(uint8_t*)0x7fff001fed62 = t833;
    *(uint8_t*)0x7fff001fed61 = t834;
    *(uint64_t*)0x7fff001fed60 = v15572;

    // 0x141483060: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t835;
    *(uint8_t*)0x7fff001fed16 = t836;
    *(uint8_t*)0x7fff001fed15 = t837;
    *(uint8_t*)0x7fff001fed14 = t838;
    *(uint8_t*)0x7fff001fed13 = t839;
    *(uint8_t*)0x7fff001fed12 = t840;
    *(uint8_t*)0x7fff001fed11 = t841;
    *(uint64_t*)0x7fff001fed10 = v15672;

    // 0x14148306d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t842;
    *(uint8_t*)0x7fff001fed1e = t843;
    *(uint8_t*)0x7fff001fed1d = t844;
    *(uint8_t*)0x7fff001fed1c = t845;
    *(uint8_t*)0x7fff001fed1b = t846;
    *(uint8_t*)0x7fff001fed1a = t847;
    *(uint8_t*)0x7fff001fed19 = t848;
    *(uint64_t*)0x7fff001fed18 = v15695;

    // 0x141483087: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14148308c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15740;

    // 0x141483094: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15758;

    // 0x14148309e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t849;
    *(uint8_t*)0x7fff001fedae = t850;
    *(uint8_t*)0x7fff001fedad = t851;
    *(uint8_t*)0x7fff001fedac = t852;
    *(uint8_t*)0x7fff001fedab = t853;
    *(uint8_t*)0x7fff001fedaa = t854;
    *(uint8_t*)0x7fff001feda9 = t855;
    *(uint64_t*)0x7fff001feda8 = v15773;

    // 0x1414830b2: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v15803;

    // 0x1414830d5: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15418;

    // 0x1414830e0: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414830f8: cmp dword ptr [rbp - 0x80], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14148310f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15938;

    // 0x141483116: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141483129: cmp dword ptr [rbp - 0x130], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483138: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483149: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483165: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v16057;

    // 0x141483181: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x1ef6b57c;

    // 0x141483199: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x1ee0d038;

    // 0x1414831bf: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x1;
    *(uint8_t*)0x7fff001fecfa = 0x9;
    *(uint8_t*)0x7fff001fecf9 = 0x4a;
    *(uint64_t*)0x7fff001fecf8 = v16189;

    // 0x1414831c6: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1094a84;

    // 0x1414831d0: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x1;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0x2f;
    *(uint64_t*)0x7fff001fed08 = v16215;

    // 0x1414831dd: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x11f2fc7;

    // 0x1414831e4: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16251;

    // 0x14148333b: cmp dword ptr [rbp - 0x98], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483367: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x1ef6b57c;

    // 0x14148337e: cmp dword ptr [rbp - 0xd8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483387: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483396: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x1ee0d038;

    // 0x1414834c7: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v17225;

    // 0x1414834d6: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16657;

    // 0x1414834ec: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414834f2: cmp cl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414835a2: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xd0;
    *(uint8_t*)0x7fff001fed5e = 0x74;
    *(uint8_t*)0x7fff001fed5d = 0x6;
    *(uint8_t*)0x7fff001fed5c = 0xe;
    *(uint8_t*)0x7fff001fed5b = 0x6;
    *(uint8_t*)0x7fff001fed5a = 0xe8;
    *(uint8_t*)0x7fff001fed59 = 0x97;
    *(uint64_t*)0x7fff001fed58 = v17517;

    // 0x1414835bf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbfcb7ec183f21982;

    // 0x141483608: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe093f7552286ecca;

    // 0x141483648: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27ceca8dfa9a70ba;

    // 0x14148367a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17781;

    // 0x1414836c4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9f6c0ee3f4704a7d;

    // 0x141483706: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x301a582ba6893f29;

    // 0x141483749: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc8710f5b0e521acd;

    // 0x141483788: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x22;
    *(uint8_t*)0x7fff001feda6 = 0x5a;
    *(uint8_t*)0x7fff001feda5 = 0x6c;
    *(uint8_t*)0x7fff001feda4 = 0x38;
    *(uint8_t*)0x7fff001feda3 = 0x3a;
    *(uint8_t*)0x7fff001feda2 = 0x1d;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v18117;

    // 0x1414837a6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0x6d;
    *(uint8_t*)0x7fff001fed9d = 0x88;
    *(uint8_t*)0x7fff001fed9c = 0x1a;
    *(uint8_t*)0x7fff001fed9b = 0x45;
    *(uint8_t*)0x7fff001fed9a = 0x36;
    *(uint8_t*)0x7fff001fed99 = 0x4e;
    *(uint64_t*)0x7fff001fed98 = v18154;

    // 0x141483886: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18404;

    // 0x1414838d2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x622f680cdd41f185;

    // 0x141483907: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18563;

    // 0x141483915: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0xfc;
    *(uint8_t*)0x7fff001fedae = 0xdb;
    *(uint8_t*)0x7fff001fedad = 0xdf;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint8_t*)0x7fff001fedab = 0x6a;
    *(uint8_t*)0x7fff001fedaa = 0x72;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18592;

    // 0x141483a65: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18965;

    // 0x141483ab3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66b8a478e647c3fc;

    // 0x141483af0: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0xb8;
    *(uint8_t*)0x7fff001fecee = 0x10;
    *(uint8_t*)0x7fff001feced = 0x33;
    *(uint8_t*)0x7fff001fecec = 0x72;
    *(uint8_t*)0x7fff001feceb = 0x3d;
    *(uint8_t*)0x7fff001fecea = 0x4e;
    *(uint8_t*)0x7fff001fece9 = 0xde;
    *(uint64_t*)0x7fff001fece8 = v19140;

    // 0x141483b6c: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x1f;
    *(uint8_t*)0x7fff001fecf6 = 0x3e;
    *(uint8_t*)0x7fff001fecf5 = 0xc2;
    *(uint8_t*)0x7fff001fecf4 = 0x82;
    *(uint8_t*)0x7fff001fecf3 = 0x56;
    *(uint8_t*)0x7fff001fecf2 = 0xe2;
    *(uint8_t*)0x7fff001fecf1 = 0x79;
    *(uint64_t*)0x7fff001fecf0 = v19295;

    // 0x141483b98: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19122;

    // 0x141483be2: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19242;

    // 0x141483bec: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t856;
    *(uint8_t*)0x7fff001fed96 = t857;
    *(uint8_t*)0x7fff001fed95 = t858;
    *(uint8_t*)0x7fff001fed94 = t859;
    *(uint8_t*)0x7fff001fed93 = t860;
    *(uint8_t*)0x7fff001fed92 = t861;
    *(uint8_t*)0x7fff001fed91 = t862;
    *(uint64_t*)0x7fff001fed90 = v19485;

    // 0x141483cd8: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19815;

    // 0x141483ce3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t863;
    *(uint8_t*)0x7fff001fedb6 = t864;
    *(uint8_t*)0x7fff001fedb5 = t865;
    *(uint8_t*)0x7fff001fedb4 = t866;
    *(uint8_t*)0x7fff001fedb3 = t867;
    *(uint8_t*)0x7fff001fedb2 = t868;
    *(uint8_t*)0x7fff001fedb1 = t869;
    *(uint64_t*)0x7fff001fedb0 = v19837;

    // 0x141483d44: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v19921;

    // 0x141483d67: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141483d6d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141483d87: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483e64: cmp dil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141483e6b: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141483ec4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t870;
    *(uint8_t*)0x7fff001fed86 = t871;
    *(uint8_t*)0x7fff001fed85 = t872;
    *(uint8_t*)0x7fff001fed84 = t873;
    *(uint8_t*)0x7fff001fed83 = t874;
    *(uint8_t*)0x7fff001fed82 = t875;
    *(uint8_t*)0x7fff001fed81 = t876;
    *(uint64_t*)0x7fff001fed80 = v20423;

    // 0x141484090: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t877;
    *(uint8_t*)0x7fff001fed7e = t878;
    *(uint8_t*)0x7fff001fed7d = t879;
    *(uint8_t*)0x7fff001fed7c = t880;
    *(uint8_t*)0x7fff001fed7b = t881;
    *(uint8_t*)0x7fff001fed7a = t882;
    *(uint8_t*)0x7fff001fed79 = t883;
    *(uint64_t*)0x7fff001fed78 = v20942;

    // 0x1414840a0: mov ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x14148415b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21235;

    // 0x141484166: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21257;

    // 0x1414841ef: cmp rsi, rax
    *(bytes<0>*)<sym> = v21351;

    // 0x1414841fb: cmp r11, rsi
    *(bytes<0>*)<sym> = v21378;

    // 0x14148424b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v21543;

    // 0x1414842d4: cmp r8, r9
    *(bytes<0>*)<sym> = v21624;

    // 0x1414842e7: cmp rax, r8
    *(bytes<0>*)<sym> = v21704;

    // 0x1414843d9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t885;
    *(uint8_t*)0x7fff001fedf6 = t886;
    *(uint8_t*)0x7fff001fedf5 = t887;
    *(uint8_t*)0x7fff001fedf4 = t888;
    *(uint8_t*)0x7fff001fedf3 = t889;
    *(uint8_t*)0x7fff001fedf2 = t890;
    *(uint8_t*)0x7fff001fedf1 = t891;
    *(uint64_t*)0x7fff001fedf0 = v22110;

    // 0x1414843f1: cmp esi, dword ptr [rbp - 0x16c]
    *(bytes<0>*)<sym> = 0x1fa50ea3;

    // 0x14148440e: cmp ecx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x1118606c;

    // 0x141484551: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x1779c000;

    // 0x14148456f: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1eb50b4d;

    // 0x1414845bd: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t892;
    *(uint8_t*)0x7fff001fecde = t893;
    *(uint8_t*)0x7fff001fecdd = t894;
    *(uint8_t*)0x7fff001fecdc = t895;
    *(uint8_t*)0x7fff001fecdb = t896;
    *(uint8_t*)0x7fff001fecda = t897;
    *(uint8_t*)0x7fff001fecd9 = t898;
    *(uint64_t*)0x7fff001fecd8 = v22735;

    // 0x1414845ec: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xf0a304ce;

    // 0x14148460d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xe8188a29;

    // 0x14148461d: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t899;
    *(uint8_t*)0x7fff001fee46 = t900;
    *(uint8_t*)0x7fff001fee45 = t901;
    *(uint8_t*)0x7fff001fee44 = t902;
    *(uint8_t*)0x7fff001fee43 = t903;
    *(uint8_t*)0x7fff001fee42 = t904;
    *(uint8_t*)0x7fff001fee41 = t905;
    *(uint64_t*)0x7fff001fee40 = v22897;

    // 0x141484624: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t906;
    *(uint8_t*)0x7fff001fee4e = t907;
    *(uint8_t*)0x7fff001fee4d = t908;
    *(uint8_t*)0x7fff001fee4c = t909;
    *(uint8_t*)0x7fff001fee4b = t910;
    *(uint8_t*)0x7fff001fee4a = t911;
    *(uint8_t*)0x7fff001fee49 = t912;
    *(uint64_t*)0x7fff001fee48 = v22910;

    // 0x14148462f: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t913;
    *(uint8_t*)0x7fff001fee76 = t914;
    *(uint8_t*)0x7fff001fee75 = t915;
    *(uint8_t*)0x7fff001fee74 = t916;
    *(uint8_t*)0x7fff001fee73 = t917;
    *(uint8_t*)0x7fff001fee72 = t918;
    *(uint8_t*)0x7fff001fee71 = t919;
    *(uint64_t*)0x7fff001fee70 = v22923;

    // 0x14148463a: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t920;
    *(uint8_t*)0x7fff001fee8e = t921;
    *(uint8_t*)0x7fff001fee8d = t922;
    *(uint8_t*)0x7fff001fee8c = t923;
    *(uint8_t*)0x7fff001fee8b = t924;
    *(uint8_t*)0x7fff001fee8a = t925;
    *(uint8_t*)0x7fff001fee89 = t926;
    *(uint64_t*)0x7fff001fee88 = v22936;

    // 0x141484642: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v22949;

    // 0x14148464d: mov qword ptr [rdx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t927;
    *(uint8_t*)0x7fff001fef46 = t928;
    *(uint8_t*)0x7fff001fef45 = t929;
    *(uint8_t*)0x7fff001fef44 = t930;
    *(uint8_t*)0x7fff001fef43 = t931;
    *(uint8_t*)0x7fff001fef42 = t932;
    *(uint8_t*)0x7fff001fef41 = t933;
    *(uint64_t*)0x7fff001fef40 = v22962;

    // 0x141484657: mov qword ptr [rdx + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t934;
    *(uint8_t*)0x7fff001fef96 = t935;
    *(uint8_t*)0x7fff001fef95 = t936;
    *(uint8_t*)0x7fff001fef94 = t937;
    *(uint8_t*)0x7fff001fef93 = t938;
    *(uint8_t*)0x7fff001fef92 = t939;
    *(uint8_t*)0x7fff001fef91 = t940;
    *(uint64_t*)0x7fff001fef90 = v22453;

    // 0x14148465e: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x17e775d7;

    // 0x1414846c6: mov qword ptr [rdx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t941;
    *(uint8_t*)0x7fff001fef9e = t942;
    *(uint8_t*)0x7fff001fef9d = t943;
    *(uint8_t*)0x7fff001fef9c = t944;
    *(uint8_t*)0x7fff001fef9b = t945;
    *(uint8_t*)0x7fff001fef9a = t946;
    *(uint8_t*)0x7fff001fef99 = t947;
    *(uint64_t*)0x7fff001fef98 = v23125;

    // 0x141484735: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t948;
    *(uint8_t*)0x7fff001fefb6 = t949;
    *(uint8_t*)0x7fff001fefb5 = t950;
    *(uint8_t*)0x7fff001fefb4 = t951;
    *(uint8_t*)0x7fff001fefb3 = t952;
    *(uint8_t*)0x7fff001fefb2 = t953;
    *(uint8_t*)0x7fff001fefb1 = t954;
    *(uint64_t*)0x7fff001fefb0 = v23267;

    // 0x1414848c9: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x61;
    *(uint8_t*)0x7fff001fefde = 0xd;
    *(uint8_t*)0x7fff001fefdd = 0x25;
    *(uint8_t*)0x7fff001fefdc = 0xca;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0xf2;
    *(uint8_t*)0x7fff001fefd9 = 0x95;
    *(uint64_t*)0x7fff001fefd8 = v23770;
```
