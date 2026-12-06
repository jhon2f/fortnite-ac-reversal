# Devirtualized pseudocode — chain driver_14046f2ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f2ef` |
| seed | `0x6e3e7d5dc5ad01c` |
| insns_emulated | `3946` |
| expected_insns | `1225` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb96b3b70878a6872` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6606 |
| stmts after lifting | 2638 |
| constant-only writes before fold | 1451 |
| constant-only writes after fold  | 1451 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 824 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xb96b3b70878a5402
   rcx = 0x5a9ca08d4d9729ba
   rdx = 0x0
   r12 = 0x5e9662adb4cc76bb
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xb96b3b70878a6874
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2833)
    t2 = (v2911 - v2901)
    t3 = (v2923 + v2915)
    t4 = (v2946 + v2901)
    t5 = (v3101 >> 0x25)
    t6 = (0x1c + v2818)
    t7 = (v3110 & v3112)
    t8 = zext<?>(v3129)
    t9 = (v3130 << 0x25)
   t10 = (v3138 | v3114)
   t11 = (v2913 - v3145)
   t12 = (v3888 - v3890)
   t13 = (v3968 & v3970)
   t14 = (0x8 + v3890)
   t15 = (v3979 & v3970)
   t16 = (v3988 >> 0x25)
   t17 = zext<?>(v4005)
   t18 = (v4006 << 0x25)
   t19 = (v4014 | v3981)
   t20 = (v4215 - v4021)
   t21 = (v4370 - v4021)
   t22 = (v4380 - v4349)
   t23 = (v4422 + v2833)
   t24 = (v4441 - v4433)
   t25 = (v4457 + v4449)
   t26 = (v4477 + v4498)
   t27 = (v4519 - v4527)
   t28 = (v4539 + v4531)
   t29 = (v4560 + v4527)
   t30 = (v4564 + v2782)
   t31 = (v4997 + 0xffffffffffffff30)
   t32 = -(v4564)
   t33 = (v5151 ^ v5147)
   t34 = (v5153 * v5147)
   t35 = (v5164 >> 0x3c)
   t36 = (v5173 >> 0x20)
   t37 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
   t38 = (v5191 ^ v5189)
   t39 = (v5193 * v5189)
   t40 = (v5204 >> 0x3c)
   t41 = (v5213 >> 0x20)
   t42 = (v5215 >> (zext<64>(extract<7:0>(v5206)) & 0x3f))
   t43 = (v5182 ^ v5160)
   t44 = (v5229 * v5147)
   t45 = (v5222 ^ v5200)
   t46 = (v5240 * v5189)
   t47 = (v5236 ^ v5247)
   t48 = concat(0x0, ((v5317 == 1) ? 0x1 : 0x0))
   t49 = (v5330 ^ v5328)
   t50 = (v5332 * v5328)
   t51 = (v5343 >> 0x3c)
   t52 = (v5352 >> 0x20)
   t53 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t54 = (v5361 ^ v5339)
   t55 = (v5368 * v5328)
   t56 = (v5375 ^ v5247)
   t57 = concat(0x0, ((v5401 == 1) ? 0x1 : 0x0))
   t58 = (v5149 ^ v5412)
   t59 = (v5414 * v5412)
   t60 = (v5425 >> 0x3c)
   t61 = (v5434 >> 0x20)
   t62 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
   t63 = (v5443 ^ v5421)
   t64 = (v5450 * v5412)
   t65 = (v5457 ^ v5247)
   t66 = zext<?>(v5468)
   t67 = concat(extract<63:8>(v5469), (((v5401 == 1) ? 0x1 : 0x0) & ((v5317 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, ((v5486 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5500)
   t70 = zext<?>(v5503)
   t71 = zext<?>(v5511)
   t72 = zext<?>(v5614)
   t73 = (v5606 * v5622)
   t74 = (v5677 + v5588)
   t75 = (v5762 - v5681)
   t76 = (v6158 - v5772)
   t77 = (v6173 - v5791)
   t78 = (v6242 + v6194)
   t79 = (v6488 + v6160)
   t80 = (v6498 - v6490)
   t81 = (v6541 + v6539)
   t82 = (v6646 - v5772)
   t83 = (v6648 - v5791)
   t84 = (v6680 + v6672)
   t85 = (v6490 + v2792)
   t86 = (v6706 + v6698)
   t87 = zext<?>(v6801)
   t88 = zext<?>(v6804)
   t89 = (v6814 * v6767)
   t90 = (v6835 - v6827)
   t91 = (v6821 + v6847)
   t92 = (v6825 - v6851)
   t93 = (v6867 * v6805)
   t94 = (v6869 - v6827)
   t95 = (v6873 - v6847)
   t96 = (v6847 + v6827)
   t97 = (v6812 | v5278)
   t98 = (v6949 * v6951)
   t99 = (v6957 * v6953)
  t100 = (v6963 * v6953)
  t101 = (v6969 - v6951)
  t102 = (v6959 + v6951)
  t103 = (v6987 * v6989)
  t104 = (v6991 + v6971)
  t105 = (v6971 + v6989)
  t106 = (v6995 - v7011)
  t107 = (v6965 - v7011)
  t108 = (v6979 + v7011)
  t109 = (v7075 * v6805)
  t110 = (v6805 - v6799)
  t111 = (v7077 - v6799)
  t112 = (v7095 - v7091)
  t113 = (v7081 + v7115)
  t114 = -(v7115)
  t115 = (v7155 & v7151)
  t116 = (v7157 + v7157)
  t117 = (v7151 + v7153)
  t118 = (v7172 - v7164)
  t119 = (v7192 & v7190)
  t120 = (v7180 & v7190)
  t121 = (v7182 & v7190)
  t122 = (v7215 * v7217)
  t123 = (v7223 * v7219)
  t124 = (v7229 >> 0x29)
  t125 = (v7153 >> 0x28)
  t126 = zext<?>(v7245)
  t127 = concat(0x0, (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7270)
  t129 = zext<?>(v7334)
  t130 = zext<?>(v7343)
  t131 = zext<?>(v7352)
  t132 = (v7353 << 0x29)
  t133 = (v7361 | v7208)
  t134 = (v7375 * v7219)
  t135 = (v7381 - v7217)
  t136 = (v7391 * v7368)
  t137 = (v7383 + v7368)
  t138 = (v7393 + v7383)
  t139 = (v7225 + v7217)
  t140 = (v7399 - v7417)
  t141 = (v7377 - v7417)
  t142 = (v7407 + v7417)
  t143 = (v7691 * v7671)
  t144 = (v7763 + v7765)
  t145 = (v7775 - v7777)
  t146 = (v7779 + v7756)
  t147 = (v7799 * v7765)
  t148 = (v7801 - v7777)
  t149 = (v7805 - v7795)
  t150 = (v7821 + v7813)
  t151 = (v7777 + v7835)
  t152 = -(v7835)
  t153 = (v7958 * v7960)
  t154 = (v7988 & v7990)
  t155 = (v7992 + v7992)
  t156 = (v7990 + v8007)
  t157 = (v8009 - v7999)
  t158 = (v8021 * v7960)
  t159 = (v8011 & v8027)
  t160 = (v8036 >> 0x25)
  t161 = (v7990 >> 0x24)
  t162 = zext<?>(v8052)
  t163 = zext<?>(v8068)
  t164 = (v8013 & v8027)
  t165 = zext<?>(v8092)
  t166 = zext<?>(v8105)
  t167 = (v8106 << 0x25)
  t168 = (v8114 + v8077)
  t169 = (v7960 * v7972)
  t170 = (v8121 + v8133)
  t171 = -(v8151)
  t172 = (v8155 + v8129)
  t173 = (v7767 + v7756)
  t174 = (v8179 * v2833)
  t175 = (v8171 + v8133)
  t176 = (v8181 + v8133)
  t177 = (v7980 + v8151)
  t178 = (v8185 - v8151)
  t179 = (v8193 - v8151)
  t180 = (v8266 * v8274)
  t181 = (v8274 * v8163)
  t182 = (v8209 - v8291)
  t183 = (v8217 - v8291)
  t184 = (v8291 + v8303)
  t185 = (v8307 - v8303)
  t186 = (v8331 + v8323)
  t187 = (v8201 + v8315)
  t188 = (v8163 - v8315)
  t189 = zext<?>(v8402)
  t190 = zext<?>(v8405)
  t191 = zext<?>(v8413)
  t192 = zext<?>(v8416)
  t193 = zext<?>(v8435)
  t194 = zext<?>(v8443)
  t195 = zext<?>(v8549)
  t196 = zext<?>(v8554)
  t197 = zext<?>(v8565)
  t198 = zext<?>(v8580)
  t199 = zext<?>(v8607)
  t200 = zext<?>(v8704)
  t201 = zext<?>(v8709)
  t202 = zext<?>(v8725)
  t203 = zext<?>(v8745)
  t204 = zext<?>(v8766)
  t205 = (v8256 - v8899)
  t206 = (v8909 + v8901)
  t207 = (v8901 - v8919)
  t208 = (v8931 + v8923)
  t209 = (v8953 + v8945)
  t210 = (v8975 + v8967)
  t211 = (v8997 + v8899)
  t212 = (v9005 + v8919)
  t213 = (v9045 + v9037)
  t214 = (v9047 + v6733)
  t215 = (v9279 * v9277)
  t216 = (v9285 >> 0x20)
  t217 = (v9294 >> 0x3c)
  t218 = (v9287 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t219 = (v9303 ^ v9281)
  t220 = (v9312 * v9277)
  t221 = (v9319 ^ v9119)
  t222 = (v9345 * v9323)
  t223 = (v9351 ^ v9347)
  t224 = (v9353 * v9275)
  t225 = (v9364 * v9323)
  t226 = (v9370 ^ v9119)
  t227 = (v9372 ^ v9366)
  t228 = (v9310 * v9323)
  t229 = (v9390 - v9386)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v2805)
  t315 = extract<55:48>(v2805)
  t316 = extract<47:40>(v2805)
  t317 = extract<39:32>(v2805)
  t318 = extract<31:24>(v2805)
  t319 = extract<23:16>(v2805)
  t320 = extract<15:8>(v2805)
  t321 = extract<63:56>(v2833)
  t322 = extract<55:48>(v2833)
  t323 = extract<47:40>(v2833)
  t324 = extract<39:32>(v2833)
  t325 = extract<31:24>(v2833)
  t326 = extract<23:16>(v2833)
  t327 = extract<15:8>(v2833)
  t328 = extract<63:56>(v2933)
  t329 = extract<55:48>(v2933)
  t330 = extract<47:40>(v2933)
  t331 = extract<39:32>(v2933)
  t332 = extract<31:24>(v2933)
  t333 = extract<23:16>(v2933)
  t334 = extract<15:8>(v2933)
  t335 = extract<63:56>(v2969)
  t336 = extract<55:48>(v2969)
  t337 = extract<47:40>(v2969)
  t338 = extract<39:32>(v2969)
  t339 = extract<31:24>(v2969)
  t340 = extract<23:16>(v2969)
  t341 = extract<15:8>(v2969)
  t342 = extract<63:56>(v3008)
  t343 = extract<55:48>(v3008)
  t344 = extract<47:40>(v3008)
  t345 = extract<39:32>(v3008)
  t346 = extract<31:24>(v3008)
  t347 = extract<23:16>(v3008)
  t348 = extract<15:8>(v3008)
  t349 = extract<63:56>(v3034)
  t350 = extract<55:48>(v3034)
  t351 = extract<47:40>(v3034)
  t352 = extract<39:32>(v3034)
  t353 = extract<31:24>(v3034)
  t354 = extract<23:16>(v3034)
  t355 = extract<15:8>(v3034)
  t356 = extract<63:56>(v3047)
  t357 = extract<55:48>(v3047)
  t358 = extract<47:40>(v3047)
  t359 = extract<39:32>(v3047)
  t360 = extract<31:24>(v3047)
  t361 = extract<23:16>(v3047)
  t362 = extract<15:8>(v3047)
  t363 = extract<63:56>(v3060)
  t364 = extract<55:48>(v3060)
  t365 = extract<47:40>(v3060)
  t366 = extract<39:32>(v3060)
  t367 = extract<31:24>(v3060)
  t368 = extract<23:16>(v3060)
  t369 = extract<15:8>(v3060)
  t370 = extract<63:56>(v3073)
  t371 = extract<55:48>(v3073)
  t372 = extract<47:40>(v3073)
  t373 = extract<39:32>(v3073)
  t374 = extract<31:24>(v3073)
  t375 = extract<23:16>(v3073)
  t376 = extract<15:8>(v3073)
  t377 = extract<63:56>(v2818)
  t378 = extract<55:48>(v2818)
  t379 = extract<47:40>(v2818)
  t380 = extract<39:32>(v2818)
  t381 = extract<31:24>(v2818)
  t382 = extract<23:16>(v2818)
  t383 = extract<15:8>(v2818)
  t384 = (v3114 - 0x1c)
  t385 = (extract<31:0>(v3103) + zext<?>(v3123))
  t386 = extract<63:56>(v3145)
  t387 = extract<55:48>(v3145)
  t388 = extract<47:40>(v3145)
  t389 = extract<39:32>(v3145)
  t390 = extract<31:24>(v3145)
  t391 = extract<23:16>(v3145)
  t392 = extract<15:8>(v3145)
  t393 = extract<63:56>(v3171)
  t394 = extract<55:48>(v3171)
  t395 = extract<47:40>(v3171)
  t396 = extract<39:32>(v3171)
  t397 = extract<31:24>(v3171)
  t398 = extract<23:16>(v3171)
  t399 = extract<15:8>(v3171)
  t400 = (v3981 - v3972)
  t401 = (extract<31:0>(v3990) + zext<?>(v3999))
  t402 = extract<63:56>(v4021)
  t403 = extract<55:48>(v4021)
  t404 = extract<47:40>(v4021)
  t405 = extract<39:32>(v4021)
  t406 = extract<31:24>(v4021)
  t407 = extract<23:16>(v4021)
  t408 = extract<15:8>(v4021)
  t409 = extract<63:56>(v4349)
  t410 = extract<55:48>(v4349)
  t411 = extract<47:40>(v4349)
  t412 = extract<39:32>(v4349)
  t413 = extract<31:24>(v4349)
  t414 = extract<23:16>(v4349)
  t415 = extract<15:8>(v4349)
  t416 = extract<63:56>(v4396)
  t417 = extract<55:48>(v4396)
  t418 = extract<47:40>(v4396)
  t419 = extract<39:32>(v4396)
  t420 = extract<31:24>(v4396)
  t421 = extract<23:16>(v4396)
  t422 = extract<15:8>(v4396)
  t423 = extract<63:56>(v4999)
  t424 = extract<55:48>(v4999)
  t425 = extract<47:40>(v4999)
  t426 = extract<39:32>(v4999)
  t427 = extract<31:24>(v4999)
  t428 = extract<23:16>(v4999)
  t429 = extract<15:8>(v4999)
  t430 = (v5295 - v5302)
  t431 = ((v5317 == 1) ? 0x1 : 0x0)
  t432 = extract<31:0>(v5319)
  t433 = (v5379 - v5386)
  t434 = ((v5401 == 1) ? 0x1 : 0x0)
  t435 = extract<31:0>(v5403)
  t436 = (v5461 - v5478)
  t437 = ((v5486 == 1) ? 0x1 : 0x0)
  t438 = extract<31:0>(v5490)
  t439 = (((v5401 == 1) ? 0x1 : 0x0) & ((v5317 == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v5499)
  t441 = (v5500 & extract<31:0>(v5490))
  t442 = (v5503 | 0x1)
  t443 = (v5511 & 0x1)
  t444 = extract<63:56>(v5615)
  t445 = extract<55:48>(v5615)
  t446 = extract<47:40>(v5615)
  t447 = extract<39:32>(v5615)
  t448 = extract<31:24>(v5614)
  t449 = extract<23:16>(v5614)
  t450 = extract<15:8>(v5614)
  t451 = extract<63:56>(v5772)
  t452 = extract<55:48>(v5772)
  t453 = extract<47:40>(v5772)
  t454 = extract<39:32>(v5772)
  t455 = extract<31:24>(v5772)
  t456 = extract<23:16>(v5772)
  t457 = extract<15:8>(v5772)
  t458 = extract<63:56>(v5791)
  t459 = extract<55:48>(v5791)
  t460 = extract<47:40>(v5791)
  t461 = extract<39:32>(v5791)
  t462 = extract<31:24>(v5791)
  t463 = extract<23:16>(v5791)
  t464 = extract<15:8>(v5791)
  t465 = extract<63:56>(v6733)
  t466 = extract<55:48>(v6733)
  t467 = extract<47:40>(v6733)
  t468 = extract<39:32>(v6733)
  t469 = extract<31:24>(v6733)
  t470 = extract<23:16>(v6733)
  t471 = extract<15:8>(v6733)
  t472 = extract<31:0>(v6799)
  t473 = (v6801 >> 0x1)
  t474 = (extract<31:0>(v7238) & 0x5d8856)
  t475 = (v7208 - v7201)
  t476 = (extract<31:0>(v7268) | v7245)
  t477 = (v7201 - v7194)
  t478 = extract<63:56>(v7288)
  t479 = extract<55:48>(v7288)
  t480 = extract<47:40>(v7288)
  t481 = extract<39:32>(v7288)
  t482 = extract<31:24>(v7288)
  t483 = extract<23:16>(v7288)
  t484 = extract<15:8>(v7288)
  t485 = extract<63:56>(v6934)
  t486 = extract<55:48>(v6934)
  t487 = extract<47:40>(v6934)
  t488 = extract<39:32>(v6934)
  t489 = extract<31:24>(v6934)
  t490 = extract<23:16>(v6934)
  t491 = extract<15:8>(v6934)
  t492 = extract<63:56>(v7067)
  t493 = extract<55:48>(v7067)
  t494 = extract<47:40>(v7067)
  t495 = extract<39:32>(v7067)
  t496 = extract<31:24>(v7067)
  t497 = extract<23:16>(v7067)
  t498 = extract<15:8>(v7067)
  t499 = extract<63:56>(v7143)
  t500 = extract<55:48>(v7143)
  t501 = extract<47:40>(v7143)
  t502 = extract<39:32>(v7143)
  t503 = extract<31:24>(v7143)
  t504 = extract<23:16>(v7143)
  t505 = extract<15:8>(v7143)
  t506 = (extract<31:0>(v7231) + zext<?>(v7280))
  t507 = (v7334 - v7270)
  t508 = (v7343 + 0x2ec42b)
  t509 = extract<63:56>(v7471)
  t510 = extract<55:48>(v7471)
  t511 = extract<47:40>(v7471)
  t512 = extract<39:32>(v7471)
  t513 = extract<31:24>(v7471)
  t514 = extract<23:16>(v7471)
  t515 = extract<15:8>(v7471)
  t516 = extract<63:56>(v7735)
  t517 = extract<55:48>(v7735)
  t518 = extract<47:40>(v7735)
  t519 = extract<39:32>(v7735)
  t520 = extract<31:24>(v7735)
  t521 = extract<23:16>(v7735)
  t522 = extract<15:8>(v7735)
  t523 = extract<63:56>(v7874)
  t524 = extract<55:48>(v7874)
  t525 = extract<47:40>(v7874)
  t526 = extract<39:32>(v7874)
  t527 = extract<31:24>(v7874)
  t528 = extract<23:16>(v7874)
  t529 = extract<15:8>(v7874)
  t530 = extract<63:56>(v7941)
  t531 = extract<55:48>(v7941)
  t532 = extract<47:40>(v7941)
  t533 = extract<39:32>(v7941)
  t534 = extract<31:24>(v7941)
  t535 = extract<23:16>(v7941)
  t536 = extract<15:8>(v7941)
  t537 = (extract<31:0>(v8045) & 0x56b0703)
  t538 = (v8029 - v8007)
  t539 = (extract<31:0>(v8038) + zext<?>(v8062))
  t540 = (v8029 - v8077)
  t541 = (v8068 - (v8052 + zext<?>(v8086)))
  t542 = (v8092 + 0x6b58381)
  t543 = extract<63:56>(v8276)
  t544 = extract<55:48>(v8276)
  t545 = extract<47:40>(v8276)
  t546 = extract<39:32>(v8276)
  t547 = extract<31:24>(v8276)
  t548 = extract<23:16>(v8276)
  t549 = extract<15:8>(v8276)
  t550 = extract<63:56>(v8381)
  t551 = extract<55:48>(v8381)
  t552 = extract<47:40>(v8381)
  t553 = extract<39:32>(v8381)
  t554 = extract<31:24>(v8381)
  t555 = extract<23:16>(v8381)
  t556 = extract<15:8>(v8381)
  t557 = (v8402 & extract<31:0>(v5490))
  t558 = (v8413 & v8405)
  t559 = (0x1 | v8416)
  t560 = (v8435 & 0x1)
  t561 = (0x491ffa83 * v8443)
  t562 = (v8549 + 0xde05fc89)
  t563 = (0x1501b0b4 - v8554)
  t564 = (0x2043463f - v8554)
  t565 = (0x2b85d0d8 - v8554)
  t566 = extract<31:24>(v8554)
  t567 = extract<23:16>(v8554)
  t568 = extract<15:8>(v8554)
  t569 = (0x566f1ae1 * v8443)
  t570 = (v8704 + 0xe9cce954)
  t571 = (0x1edcb2d4 - v8709)
  t572 = (0xeaf136bd - v8709)
  t573 = (0xc058d92f - v8709)
  t574 = extract<31:24>(v8709)
  t575 = extract<23:16>(v8709)
  t576 = extract<15:8>(v8709)
  t577 = extract<7:0>(v8709)
  t578 = extract<63:56>(v9125)
  t579 = extract<55:48>(v9125)
  t580 = extract<47:40>(v9125)
  t581 = extract<39:32>(v9125)
  t582 = extract<31:24>(v9125)
  t583 = extract<23:16>(v9125)
  t584 = extract<15:8>(v9125)
  t585 = extract<63:56>(v9101)
  t586 = extract<55:48>(v9101)
  t587 = extract<47:40>(v9101)
  t588 = extract<39:32>(v9101)
  t589 = extract<31:24>(v9101)
  t590 = extract<23:16>(v9101)
  t591 = extract<15:8>(v9101)
  t592 = extract<63:56>(v9123)
  t593 = extract<55:48>(v9123)
  t594 = extract<47:40>(v9123)
  t595 = extract<39:32>(v9123)
  t596 = extract<31:24>(v9123)
  t597 = extract<23:16>(v9123)
  t598 = extract<15:8>(v9123)
  t599 = extract<63:56>(v9109)
  t600 = extract<55:48>(v9109)
  t601 = extract<47:40>(v9109)
  t602 = extract<39:32>(v9109)
  t603 = extract<31:24>(v9109)
  t604 = extract<23:16>(v9109)
  t605 = extract<15:8>(v9109)
  t606 = extract<63:56>(v9141)
  t607 = extract<55:48>(v9141)
  t608 = extract<47:40>(v9141)
  t609 = extract<39:32>(v9141)
  t610 = extract<31:24>(v9141)
  t611 = extract<23:16>(v9141)
  t612 = extract<15:8>(v9141)
  t613 = extract<63:56>(v9131)
  t614 = extract<55:48>(v9131)
  t615 = extract<47:40>(v9131)
  t616 = extract<39:32>(v9131)
  t617 = extract<31:24>(v9131)
  t618 = extract<23:16>(v9131)
  t619 = extract<15:8>(v9131)
  t620 = extract<63:56>(v9139)
  t621 = extract<55:48>(v9139)
  t622 = extract<47:40>(v9139)
  t623 = extract<39:32>(v9139)
  t624 = extract<31:24>(v9139)
  t625 = extract<23:16>(v9139)
  t626 = extract<15:8>(v9139)
  t627 = extract<7:0>(v9392)
  t628 = (0x2 * extract<7:0>(v9392))
  t629 = (0x3 * extract<7:0>(v9392))
  t630 = (0x4 * extract<7:0>(v9392))
  t631 = (0x5 * extract<7:0>(v9392))
  t632 = (0x6 * extract<7:0>(v9392))
  t633 = (0x7 * extract<7:0>(v9392))
  t634 = (0x8 * extract<7:0>(v9392))
  t635 = (0x9 * extract<7:0>(v9392))
  t636 = (0xa * extract<7:0>(v9392))
  t637 = (0xb * extract<7:0>(v9392))
  t638 = (0xc * extract<7:0>(v9392))
  t639 = (0xd * extract<7:0>(v9392))
  t640 = (0xe * extract<7:0>(v9392))
  t641 = (0xf * extract<7:0>(v9392))
  t642 = (0x10 * extract<7:0>(v9392))
  t643 = (0x11 * extract<7:0>(v9392))
  t644 = (0x12 * extract<7:0>(v9392))
  t645 = (0x13 * extract<7:0>(v9392))
  t646 = (0x14 * extract<7:0>(v9392))
  t647 = (0x15 * extract<7:0>(v9392))
  t648 = (0x16 * extract<7:0>(v9392))
  t649 = (0x17 * extract<7:0>(v9392))
  t650 = (0x18 * extract<7:0>(v9392))
  t651 = (0x19 * extract<7:0>(v9392))
  t652 = (0x1a * extract<7:0>(v9392))
  t653 = (0x1b * extract<7:0>(v9392))
  t654 = (0x1c * extract<7:0>(v9392))
  t655 = (0x1d * extract<7:0>(v9392))
  t656 = (0x1e * extract<7:0>(v9392))
  t657 = (0x1f * extract<7:0>(v9392))
  t658 = (0x20 * extract<7:0>(v9392))
  t659 = (0x21 * extract<7:0>(v9392))
  t660 = (0x22 * extract<7:0>(v9392))
  t661 = (0x23 * extract<7:0>(v9392))
  t662 = (0x24 * extract<7:0>(v9392))
  t663 = (0x25 * extract<7:0>(v9392))
  t664 = (0x26 * extract<7:0>(v9392))
  t665 = (0x27 * extract<7:0>(v9392))
  t666 = (0x28 * extract<7:0>(v9392))
  t667 = (0x29 * extract<7:0>(v9392))
  t668 = (0x2a * extract<7:0>(v9392))
  t669 = (0x2b * extract<7:0>(v9392))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402317a2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141faa702: mov rbp, rsp
    rbp = v2770;

    // 0x141faa70c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141faa717: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141faa723: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141faa731: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141faa73d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141faa77a: add rax, rdi
    rax = t1;

    // 0x141faa784: mov rcx, rdx
    rcx = v2909;

    // 0x141faa787: mov rdi, rdx
    rdi = v2909;

    // 0x141faa78a: sub rcx, rax
    rcx = t2;

    // 0x141faa797: add rdx, rcx
    rdx = t3;

    // 0x141faa79a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141faa7a6: imul rdx, rsi
    rdx = v2925;

    // 0x141faa7ae: add rdx, rax
    rdx = t4;

    // 0x141faa7b1: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141faa7c0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141faa7cc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141faa7db: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141faa7ea: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141faa7f9: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141faa808: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141faa817: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141faa823: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141faa846: mov r9, r8
    r9 = v2818;

    // 0x141faa849: shr r9, 0x25
    r9 = t5;

    // 0x141faa84d: lea rax, [r8 + 0x1c]
    rax = t6;

    // 0x141faa85b: and rax, rcx
    rax = t7;

    // 0x141faa862: adc r9d, 0
    r9 = t8;

    // 0x141faa866: shl r9, 0x25
    r9 = t9;

    // 0x141faa86a: or r9, rax
    r9 = t10;

    // 0x141faa871: sub rdi, r9
    rdi = t11;

    // 0x141faa874: imul rdi, rsi
    rdi = v3163;

    // 0x141faa890: mov r9, rdx
    r9 = v3088;

    // 0x141faa895: mov r11, rsi
    r11 = v3201;

    // 0x141faa982: mov r14, qword ptr [rbp - 0x58]
    r14 = v3088;

    // 0x141faa98e: mov rax, qword ptr [rbp - 8]
    rax = v3214;

    // 0x141faa9f7: mov rax, qword ptr [rbp - 0x30]
    rax = v3171;

    // 0x141faa9fb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3145;

    // 0x141faaa09: mov rcx, r15
    rcx = v3886;

    // 0x141faaa0c: mov r8, qword ptr [rbp - 0x40]
    r8 = v3060;

    // 0x141faaa10: sub rcx, r8
    rcx = t12;

    // 0x141faaa1f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2846;

    // 0x141faaa47: mov r14, rdx
    r14 = v3949;

    // 0x141faaa4d: imul rcx, rax
    rcx = v3892;

    // 0x141faaa51: mov rdx, r8
    rdx = v3890;

    // 0x141faaa5e: and rdx, rdi
    rdx = t13;

    // 0x141faaa61: lea rsi, [r8 + 8]
    rsi = t14;

    // 0x141faaa65: and rsi, rdi
    rsi = t15;

    // 0x141faaa68: mov rdi, r8
    rdi = v3890;

    // 0x141faaa6b: shr rdi, 0x25
    rdi = t16;

    // 0x141faaa72: adc edi, 0
    rdi = t17;

    // 0x141faaa75: shl rdi, 0x25
    rdi = t18;

    // 0x141faaa79: or rdi, rsi
    rdi = t19;

    // 0x141faaa8b: mov rsi, r13
    rsi = v4028;

    // 0x141faaa8e: xor rsi, rdx
    rsi = v4030;

    // 0x141faaa95: mov rcx, rsi
    rcx = v4041;

    // 0x141faaa9c: mov r9, rsi
    r9 = v4041;

    // 0x141faaab3: mov r10, r13
    r10 = v4028;

    // 0x141faaab6: xor r10, r8
    r10 = v4077;

    // 0x141faaabd: mov rcx, r10
    rcx = v4088;

    // 0x141faaac4: mov rsi, r10
    rsi = v4088;

    // 0x141faaae6: mov r8, r13
    r8 = v4028;

    // 0x141faaae9: xor r8, rdx
    r8 = v4139;

    // 0x141faaaf0: mov rcx, r8
    rcx = v4150;

    // 0x141faaaf7: mov r10, r8
    r10 = v4150;

    // 0x141faab2c: sub r11, rdi
    r11 = t20;

    // 0x141faab35: or rdx, rcx
    rdx = v4181;

    // 0x141faab4c: mov rsi, r13
    rsi = v4028;

    // 0x141faab4f: xor rsi, rdx
    rsi = v4261;

    // 0x141faab56: mov rcx, rsi
    rcx = v4272;

    // 0x141faab5d: mov r8, rsi
    r8 = v4272;

    // 0x141faab91: imul r11, rdx
    r11 = v4217;

    // 0x141faab95: mov r10, rdx
    r10 = v4342;

    // 0x141faab9c: mov r8, qword ptr [rbp - 0x38]
    r8 = v2982;

    // 0x141faaba0: mov rcx, r8
    rcx = v4366;

    // 0x141faaba3: mov rdx, r15
    rdx = v3886;

    // 0x141faaba9: sub rdx, rdi
    rdx = t21;

    // 0x141faabac: sub rdx, r11
    rdx = t22;

    // 0x141faabaf: imul rdx, rax
    rdx = v4388;

    // 0x141faabd4: mov r11, rbx
    r11 = v3909;

    // 0x141faabd7: mov rsi, r8
    rsi = v4366;

    // 0x141faabdd: add rdx, qword ptr [rbp - 0x48]
    rdx = t23;

    // 0x141faabe1: sub rdx, rsi
    rdx = t24;

    // 0x141faabee: add rsi, rdx
    rsi = t25;

    // 0x141faac01: mov rdi, r10
    rdi = v4353;

    // 0x141faac08: imul rsi, r10
    rsi = v4459;

    // 0x141faac0c: add rdx, rsi
    rdx = t26;

    // 0x141faac1f: imul rdx, qword ptr [rbp - 0x80]
    rdx = v4502;

    // 0x141faac24: sub rax, rdx
    rax = t27;

    // 0x141faac31: add rbx, rax
    rbx = t28;

    // 0x141faac38: imul rbx, r14
    rbx = v4541;

    // 0x141faac3c: add rbx, rdx
    rbx = t29;

    // 0x141faac51: mov r10, rcx
    r10 = v4589;

    // 0x141faac75: mov rdx, r11
    rdx = v4429;

    // 0x141faac78: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2995;

    // 0x141faac92: imul rsi, rdi
    rsi = v4644;

    // 0x141faacc9: mov r8, rcx
    r8 = v4709;

    // 0x141faaccc: imul rdx, r14
    rdx = v4683;

    // 0x141faacda: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2820;

    // 0x141faacde: mov r11, rdi
    r11 = v4725;

    // 0x141faace8: mov rcx, r11
    rcx = v4736;

    // 0x141faacef: mov rsi, r11
    rsi = v4736;

    // 0x141faad14: mov r11, rdi
    r11 = v4725;

    // 0x141faad1e: mov rcx, r11
    rcx = v4806;

    // 0x141faad25: mov rdx, r11
    rdx = v4806;

    // 0x141faad50: mov r14, rdi
    r14 = v4725;

    // 0x141faad5a: mov rcx, r14
    rcx = v4874;

    // 0x141faad61: mov rsi, r14
    rsi = v4874;

    // 0x141faad7f: mov r14, rdi
    r14 = v4725;

    // 0x141faad89: mov rcx, r14
    rcx = v4932;

    // 0x141faad90: mov r15, r14
    r15 = v4932;

    // 0x141faadbe: lea rax, [rbx + rbp]
    rax = t30;

    // 0x141faadc2: add rax, -0xd0
    rax = t31;

    // 0x141faadcf: neg rbx
    rbx = t32;

    // 0x141faadf0: mov r14, rdi
    r14 = v4725;

    // 0x141faadfa: mov rcx, r14
    rcx = v5068;

    // 0x141faae01: mov r15, r14
    r15 = v5068;

    // 0x141faae3a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3073;

    // 0x141faae41: mov r14, rdi
    r14 = v5149;

    // 0x141faae44: xor r14, rdx
    r14 = t33;

    // 0x141faae47: imul r14, rdx
    r14 = t34;

    // 0x141faae4b: mov rcx, r14
    rcx = v5160;

    // 0x141faae4e: shr rcx, 0x3c
    rcx = t35;

    // 0x141faae52: mov r11, r14
    r11 = v5160;

    // 0x141faae55: shr r11, 0x20
    r11 = t36;

    // 0x141faae59: shr r11, cl
    r11 = t37;

    // 0x141faae66: mov r12, rdi
    r12 = v5149;

    // 0x141faae69: xor r12, r15
    r12 = t38;

    // 0x141faae6c: imul r12, r15
    r12 = t39;

    // 0x141faae70: mov rcx, r12
    rcx = v5200;

    // 0x141faae73: shr rcx, 0x3c
    rcx = t40;

    // 0x141faae77: mov rsi, r12
    rsi = v5200;

    // 0x141faae7a: shr rsi, 0x20
    rsi = t41;

    // 0x141faae7e: shr rsi, cl
    rsi = t42;

    // 0x141faae81: xor r11, r14
    r11 = t43;

    // 0x141faae84: imul r11, rdx
    r11 = t44;

    // 0x141faae88: xor rsi, r12
    rsi = t45;

    // 0x141faae8b: imul rsi, r15
    rsi = t46;

    // 0x141faae93: mov r12, qword ptr [rbp - 0x80]
    r12 = v2899;

    // 0x141faae9a: mov r10, qword ptr [rbp - 0x50]
    r10 = v2846;

    // 0x141faaeab: sub rdx, r8
    rdx = v5268;

    // 0x141faaeb5: imul rdx, rax
    rdx = v5270;

    // 0x141faaeb9: xor r11, rsi
    r11 = t47;

    // 0x141faaecb: sete bl
    rbx = t48;

    // 0x141faaede: mov r14, rdi
    r14 = v5149;

    // 0x141faaee1: xor r14, r11
    r14 = t49;

    // 0x141faaee4: imul r14, r11
    r14 = t50;

    // 0x141faaee8: mov rcx, r14
    rcx = v5339;

    // 0x141faaeeb: shr rcx, 0x3c
    rcx = t51;

    // 0x141faaeef: mov r15, r14
    r15 = v5339;

    // 0x141faaef2: shr r15, 0x20
    r15 = t52;

    // 0x141faaef6: shr r15, cl
    r15 = t53;

    // 0x141faaef9: xor r15, r14
    r15 = t54;

    // 0x141faaefc: imul r15, r11
    r15 = t55;

    // 0x141faaf00: xor r15, rsi
    r15 = t56;

    // 0x141faaf13: sete r11b
    r11 = t57;

    // 0x141faaf28: xor rdi, rax
    rdi = t58;

    // 0x141faaf2b: imul rdi, rax
    rdi = t59;

    // 0x141faaf2f: mov rcx, rdi
    rcx = v5421;

    // 0x141faaf32: shr rcx, 0x3c
    rcx = t60;

    // 0x141faaf36: mov r15, rdi
    r15 = v5421;

    // 0x141faaf39: shr r15, 0x20
    r15 = t61;

    // 0x141faaf3d: shr r15, cl
    r15 = t62;

    // 0x141faaf40: xor r15, rdi
    r15 = t63;

    // 0x141faaf43: imul r15, rax
    r15 = t64;

    // 0x141faaf47: xor r15, rsi
    r15 = t65;

    // 0x141faaf4a: mov ecx, r11d
    rcx = t66;

    // 0x141faaf4d: and cl, bl
    rcx = t67;

    // 0x141faaf61: sete al
    rax = t68;

    // 0x141faaf6a: movzx ecx, cl
    rcx = t69;

    // 0x141faaf6d: and ecx, eax
    rcx = t70;

    // 0x141faaf6f: or ecx, dword ptr [rbp - 8]
    rcx = t71;

    // 0x141faaf72: mov rdi, rcx
    rdi = v5512;

    // 0x141faaf7f: xor r13, rsi
    r13 = v5521;

    // 0x141faaf86: mov rcx, r13
    rcx = v5530;

    // 0x141faaf8d: mov rax, r13
    rax = v5530;

    // 0x141faafa8: add rdx, r8
    rdx = v5291;

    // 0x141faafbb: and edi, r12d
    rdi = t72;

    // 0x141faafbe: mov r8, rdi
    r8 = v5615;

    // 0x141faafcf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2820;

    // 0x141faafd3: mov r9, rsi
    r9 = v5637;

    // 0x141faafdd: mov rcx, r9
    rcx = v5648;

    // 0x141faafe4: mov rdi, r9
    rdi = v5648;

    // 0x141faafee: imul r11, r8
    r11 = t73;

    // 0x141faaff2: add r11, rdx
    r11 = t74;

    // 0x141fab006: mov r9, rsi
    r9 = v5637;

    // 0x141fab010: mov rcx, r9
    rcx = v5711;

    // 0x141fab017: mov rax, r9
    rax = v5711;

    // 0x141fab02b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3960;

    // 0x141fab03c: sub rdx, r11
    rdx = t75;

    // 0x141fab03f: mov r15, r11
    r15 = v5681;

    // 0x141fab049: imul rdx, rcx
    rdx = v5764;

    // 0x141fab04d: mov r14, rdx
    r14 = v5787;

    // 0x141fab083: mov r9, rsi
    r9 = v5637;

    // 0x141fab08d: mov rcx, r9
    rcx = v5857;

    // 0x141fab094: mov r10, r9
    r10 = v5857;

    // 0x141fab0dc: mov r9, rsi
    r9 = v5637;

    // 0x141fab0e6: mov rcx, r9
    rcx = v5963;

    // 0x141fab0ed: mov r11, r9
    r11 = v5963;

    // 0x141fab131: mov rdx, rcx
    rdx = v6060;

    // 0x141fab13e: mov r11, rsi
    r11 = v5637;

    // 0x141fab148: mov rcx, r11
    rcx = v6080;

    // 0x141fab14f: mov r8, r11
    r8 = v6080;

    // 0x141fab174: mov r9, r8
    r9 = v6140;

    // 0x141fab177: mov r10, r15
    r10 = v5772;

    // 0x141fab181: sub r9, r15
    r9 = t76;

    // 0x141fab184: mov r8, r14
    r8 = v5791;

    // 0x141fab18e: sub r9, r14
    r9 = t77;

    // 0x141fab19b: mov r11, rsi
    r11 = v5637;

    // 0x141fab1a5: mov rcx, r11
    rcx = v6213;

    // 0x141fab1ac: mov rax, r11
    rax = v6213;

    // 0x141fab1c0: add r14, r9
    r14 = t78;

    // 0x141fab1d4: mov r9, rsi
    r9 = v5637;

    // 0x141fab1de: mov rcx, r9
    rcx = v6274;

    // 0x141fab1e5: mov r11, r9
    r11 = v6274;

    // 0x141fab210: mov r15, rsi
    r15 = v5637;

    // 0x141fab21a: mov rcx, r15
    rcx = v6341;

    // 0x141fab221: mov r11, r15
    r11 = v6341;

    // 0x141fab23f: mov r15, rsi
    r15 = v5637;

    // 0x141fab249: mov rcx, r15
    rcx = v6399;

    // 0x141fab250: mov r12, r15
    r12 = v6399;

    // 0x141fab285: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4589;

    // 0x141fab28f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2846;

    // 0x141fab296: lea r11, [r8 + r14]
    r11 = v6181;

    // 0x141fab29a: add r11, r10
    r11 = t79;

    // 0x141fab2a7: sub r15, r11
    r15 = t80;

    // 0x141fab2bc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4021;

    // 0x141fab2c0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4349;

    // 0x141fab2c4: lea rcx, [rdi + rcx]
    rcx = t81;

    // 0x141fab2c8: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4396;

    // 0x141fab2d7: mov r9, r8
    r9 = v6549;

    // 0x141fab2eb: mov rcx, rsi
    rcx = v6562;

    // 0x141fab2f2: mov r12, rsi
    r12 = v6562;

    // 0x141fab2f5: mov r8, rsi
    r8 = v6562;

    // 0x141fab2ff: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4765;

    // 0x141fab306: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4999;

    // 0x141fab30d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5026;

    // 0x141fab329: mov rax, r12
    rax = v6628;

    // 0x141fab32c: sub rax, qword ptr [rbp - 0xd8]
    rax = t82;

    // 0x141fab333: sub rax, qword ptr [rbp - 0xe0]
    rax = t83;

    // 0x141fab33a: sub rax, r14
    rax = v6656;

    // 0x141fab33d: sub rax, r15
    rax = v6664;

    // 0x141fab34a: add rcx, rax
    rcx = t84;

    // 0x141fab34d: add r11, qword ptr [rbp - 0xc8]
    r11 = t85;

    // 0x141fab354: add r11, r15
    r11 = v6690;

    // 0x141fab361: add rax, r11
    rax = t86;

    // 0x141fab368: mov r11, r9
    r11 = v6610;

    // 0x141fab36f: add rax, rcx
    rax = v6708;

    // 0x141fab376: mov rcx, r13
    rcx = v6479;

    // 0x141fab380: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2805;

    // 0x141fab387: sub rsi, rbx
    rsi = v6765;

    // 0x141fab396: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2933;

    // 0x141fab39d: mov r8d, edi
    r8 = t87;

    // 0x141fab3a0: shr r8d, cl
    r8 = t88;

    // 0x141fab3a3: mov r10, qword ptr [rbp - 0x58]
    r10 = v5615;

    // 0x141fab3a7: or rax, r10
    rax = v6812;

    // 0x141fab3aa: imul rax, rsi
    rax = t89;

    // 0x141fab3ae: mov rcx, rsi
    rcx = v6767;

    // 0x141fab3b1: add rbx, rax
    rbx = v6821;

    // 0x141fab3b4: mov r9, r8
    r9 = v6805;

    // 0x141fab3b7: sub r9, rbx
    r9 = t90;

    // 0x141fab3ba: mov r15, qword ptr [rbp - 8]
    r15 = v5774;

    // 0x141fab3be: imul r9, r15
    r9 = v6837;

    // 0x141fab3c2: add rax, r9
    rax = t91;

    // 0x141fab3c5: sub rcx, rax
    rcx = t92;

    // 0x141fab3d2: imul rax, r8
    rax = t93;

    // 0x141fab3d6: sub rax, rbx
    rax = t94;

    // 0x141fab3d9: sub rax, r9
    rax = t95;

    // 0x141fab3dc: add r9, rbx
    r9 = t96;

    // 0x141fab3df: mov r14, qword ptr [rbp - 0x10]
    r14 = v6111;

    // 0x141fab3e7: sub rcx, rax
    rcx = v6859;

    // 0x141fab3ea: add r9, rax
    r9 = v6889;

    // 0x141fab3ed: or r11, qword ptr [rbp - 0x30]
    r11 = v6508;

    // 0x141fab3f1: mov rax, rcx
    rax = v6903;

    // 0x141fab3f8: mov r12, r11
    r12 = v6919;

    // 0x141fab3fb: add r9, rax
    r9 = v6911;

    // 0x141fab3fe: or r10, qword ptr [rbp - 0x60]
    r10 = t97;

    // 0x141fab402: mov rdx, r10
    rdx = v6942;

    // 0x141fab405: mov rax, qword ptr [rbp - 0x148]
    rax = v2818;

    // 0x141fab40c: imul rdx, rax
    rdx = t98;

    // 0x141fab41a: imul rsi, rdx
    rsi = t99;

    // 0x141fab428: imul rcx, rdx
    rcx = t100;

    // 0x141fab42c: mov rdx, rcx
    rdx = v6965;

    // 0x141fab42f: sub rdx, rax
    rdx = t101;

    // 0x141fab432: add rsi, rax
    rsi = t102;

    // 0x141fab43f: mov rax, qword ptr [rbp - 0x40]
    rax = v3060;

    // 0x141fab443: imul r11, rax
    r11 = t103;

    // 0x141fab447: add r11, rdx
    r11 = t104;

    // 0x141fab44a: add rdx, rax
    rdx = t105;

    // 0x141fab44d: imul rdx, r15
    rdx = v7003;

    // 0x141fab451: sub r11, rdx
    r11 = t106;

    // 0x141fab454: sub rcx, rdx
    rcx = t107;

    // 0x141fab457: add rsi, rdx
    rsi = t108;

    // 0x141fab45a: mov rdx, r14
    rdx = v6897;

    // 0x141fab461: sub rcx, r11
    rcx = v7023;

    // 0x141fab464: add rsi, r11
    rsi = v7031;

    // 0x141fab467: mov r14, r12
    r14 = v6932;

    // 0x141fab46e: add rsi, rcx
    rsi = v7053;

    // 0x141fab47b: imul rcx, r8
    rcx = t109;

    // 0x141fab47f: mov rax, rdi
    rax = v6799;

    // 0x141fab482: sub r8, rdi
    r8 = t110;

    // 0x141fab485: imul r8, r15
    r8 = v7083;

    // 0x141fab489: sub rcx, rdi
    rcx = t111;

    // 0x141fab48c: sub rcx, r8
    rcx = t112;

    // 0x141fab493: add rcx, r8
    rcx = v7091;

    // 0x141fab496: add rax, rcx
    rax = t113;

    // 0x141fab499: neg rcx
    rcx = t114;

    // 0x141fab4a0: add rcx, rax
    rcx = v7123;

    // 0x141fab4ad: mov rax, qword ptr [rbp - 0xb0]
    rax = v2969;

    // 0x141fab4b4: mov rdx, rax
    rdx = v7153;

    // 0x141fab4b7: and rdx, r11
    rdx = t115;

    // 0x141fab4ba: add rdx, rdx
    rdx = t116;

    // 0x141fab4bd: add r11, rax
    r11 = t117;

    // 0x141fab4c0: mov r12, r11
    r12 = v7172;

    // 0x141fab4c3: sub r11, rdx
    r11 = t118;

    // 0x141fab4d0: mov rdi, rax
    rdi = v7153;

    // 0x141fab4d3: and rdi, r8
    rdi = t119;

    // 0x141fab4d6: and r12, r8
    r12 = t120;

    // 0x141fab4d9: and r11, r8
    r11 = t121;

    // 0x141fab4dc: mov r15, r10
    r15 = v6942;

    // 0x141fab4df: mov r13, qword ptr [rbp - 0x158]
    r13 = v3008;

    // 0x141fab4e6: imul r15, r13
    r15 = t122;

    // 0x141fab4f4: imul r8, r15
    r8 = t123;

    // 0x141fab4f8: mov rbx, rax
    rbx = v7153;

    // 0x141fab4fb: shr rbx, 0x29
    rbx = t124;

    // 0x141fab4ff: shr rax, 0x28
    rax = t125;

    // 0x141fab503: and eax, 0x5d8856
    rax = t126;

    // 0x141fab50d: seta dl
    rdx = t127;

    // 0x141fab510: or edx, eax
    rdx = t128;

    // 0x141fab515: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x141fab51c: mov rax, qword ptr [rbp - 0x28]
    rax = v6733;

    // 0x141fab533: adc ebx, 0
    rbx = t129;

    // 0x141fab536: sub ebx, edx
    rbx = t130;

    // 0x141fab538: add ebx, 0x2ec42b
    rbx = t131;

    // 0x141fab53e: shl rbx, 0x29
    rbx = t132;

    // 0x141fab542: or rbx, r11
    rbx = t133;

    // 0x141fab54f: imul rax, r15
    rax = t134;

    // 0x141fab553: mov rcx, rax
    rcx = v7377;

    // 0x141fab556: sub rcx, r13
    rcx = t135;

    // 0x141fab563: imul rdx, rbx
    rdx = t136;

    // 0x141fab567: lea rsi, [rcx + rbx]
    rsi = t137;

    // 0x141fab56b: add rdx, rcx
    rdx = t138;

    // 0x141fab56e: add r8, r13
    r8 = t139;

    // 0x141fab571: mov r9, qword ptr [rbp - 8]
    r9 = v5774;

    // 0x141fab575: imul rsi, r9
    rsi = v7397;

    // 0x141fab579: sub rdx, rsi
    rdx = t140;

    // 0x141fab57c: sub rax, rsi
    rax = t141;

    // 0x141fab57f: add r8, rsi
    r8 = t142;

    // 0x141fab582: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6111;

    // 0x141fab58a: sub rax, rdx
    rax = v7429;

    // 0x141fab58d: add r8, rdx
    r8 = v7437;

    // 0x141fab594: add r8, rax
    r8 = v7459;

    // 0x141fab5a9: mov r8, qword ptr [rbp - 0x160]
    r8 = v3021;

    // 0x141fab5b4: mov r11, qword ptr [rbp - 0x38]
    r11 = v5129;

    // 0x141fab5b8: mov rdx, r11
    rdx = v7498;

    // 0x141fab5cd: add rcx, rax
    rcx = v7494;

    // 0x141fab5ec: add rax, rsi
    rax = v7522;

    // 0x141fab60f: sub rsi, rax
    rsi = v7522;

    // 0x141fab612: add rdx, rsi
    rdx = v7556;

    // 0x141fab615: add rdi, rsi
    rdi = v7556;

    // 0x141fab618: add rax, rcx
    rax = v7512;

    // 0x141fab61b: mov rcx, rdx
    rcx = v7564;

    // 0x141fab61e: mov r8, r9
    r8 = v7415;

    // 0x141fab625: sub rdi, rcx
    rdi = v7572;

    // 0x141fab628: sub rdx, rcx
    rdx = v7564;

    // 0x141fab62b: add rax, rcx
    rax = v7592;

    // 0x141fab62e: mov rcx, rbx
    rcx = v7445;

    // 0x141fab635: sub rdx, rdi
    rdx = v7604;

    // 0x141fab638: add rax, rdi
    rax = v7622;

    // 0x141fab63f: mov rbx, r14
    rbx = v7061;

    // 0x141fab642: add rax, rdx
    rax = v7642;

    // 0x141fab64d: mov rax, rcx
    rax = v7620;

    // 0x141fab650: mov r10, rcx
    r10 = v7620;

    // 0x141fab653: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3034;

    // 0x141fab66c: add rcx, rsi
    rcx = v7671;

    // 0x141fab679: imul rdx, rsi
    rdx = t143;

    // 0x141fab68b: add rdx, rsi
    rdx = v7693;

    // 0x141fab693: add rcx, rdx
    rcx = v7683;

    // 0x141fab696: sub rsi, rdx
    rsi = v7699;

    // 0x141fab69e: add rsi, rcx
    rsi = v7715;

    // 0x141fab6c1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2833;

    // 0x141fab6c5: add r9, rsi
    r9 = t144;

    // 0x141fab6c8: mov rax, r9
    rax = v7767;

    // 0x141fab6cb: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3047;

    // 0x141fab6d2: sub rax, rdx
    rax = t145;

    // 0x141fab6d5: add rax, r14
    rax = t146;

    // 0x141fab6d8: imul rax, r8
    rax = v7787;

    // 0x141fab6e6: imul rcx, rsi
    rcx = t147;

    // 0x141fab6ea: sub rcx, rdx
    rcx = t148;

    // 0x141fab6ed: sub rcx, rax
    rcx = t149;

    // 0x141fab6fa: add rdi, rcx
    rdi = t150;

    // 0x141fab701: add rdi, rax
    rdi = v7795;

    // 0x141fab704: add rdx, rdi
    rdx = t151;

    // 0x141fab707: neg rdi
    rdi = t152;

    // 0x141fab712: add rdi, rdx
    rdi = v7843;

    // 0x141fab71d: mov rax, qword ptr [rbp - 0x120]
    rax = v5824;

    // 0x141fab72b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6027;

    // 0x141fab735: or rdx, qword ptr [rbp - 0x150]
    rdx = v7904;

    // 0x141fab73c: or rdx, rbx
    rdx = v7911;

    // 0x141fab749: imul rax, rdx
    rax = v7925;

    // 0x141fab75a: imul rcx, qword ptr [rbp - 0x40]
    rcx = v3060;

    // 0x141fab775: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3073;

    // 0x141fab77c: imul rax, rsi
    rax = t153;

    // 0x141fab780: mov rdi, r11
    rdi = v7498;

    // 0x141fab791: mov r11, rdi
    r11 = v7968;

    // 0x141fab798: add r11, rax
    r11 = v7962;

    // 0x141fab7a5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2969;

    // 0x141fab7ac: and rax, rcx
    rax = t154;

    // 0x141fab7af: add rax, rax
    rax = t155;

    // 0x141fab7bc: lea r15, [rcx + rbx]
    r15 = t156;

    // 0x141fab7c0: mov r10, r15
    r10 = v8009;

    // 0x141fab7c3: sub r15, rax
    r15 = t157;

    // 0x141fab7cb: imul rdx, rsi
    rdx = t158;

    // 0x141fab7d9: and r10, r8
    r10 = t159;

    // 0x141fab7dc: mov rax, rcx
    rax = v7990;

    // 0x141fab7df: shr rax, 0x25
    rax = t160;

    // 0x141fab7e3: shr rcx, 0x24
    rcx = t161;

    // 0x141fab7e7: and ecx, 0x56b0703
    rcx = t162;

    // 0x141fab7f0: adc eax, 0
    rax = t163;

    // 0x141fab7f3: and r15, r8
    r15 = t164;

    // 0x141fab7f9: sbb eax, ecx
    rax = t165;

    // 0x141fab7ff: add eax, 0x6b58381
    rax = t166;

    // 0x141fab804: shl rax, 0x25
    rax = t167;

    // 0x141fab808: add rax, r15
    rax = t168;

    // 0x141fab80b: imul rsi, r12
    rsi = t169;

    // 0x141fab80f: add rdx, rdi
    rdx = v8023;

    // 0x141fab812: add rax, rdx
    rax = t170;

    // 0x141fab815: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5278;

    // 0x141fab819: imul rax, rcx
    rax = v8141;

    // 0x141fab81d: sub rdi, rax
    rdi = t171;

    // 0x141fab820: add rdi, rsi
    rdi = t172;

    // 0x141fab823: add r9, r14
    r9 = t173;

    // 0x141fab830: imul rsi, qword ptr [rbp - 0x48]
    rsi = t174;

    // 0x141fab835: add r9, rdx
    r9 = t175;

    // 0x141fab838: add rsi, rdx
    rsi = t176;

    // 0x141fab83b: add r11, rax
    r11 = t177;

    // 0x141fab83e: sub r9, rax
    r9 = t178;

    // 0x141fab841: sub rsi, rax
    rsi = t179;

    // 0x141fab85d: add rdx, rax
    rdx = v8231;

    // 0x141fab860: imul rdx, rcx
    rdx = v8233;

    // 0x141fab878: mov r8, qword ptr [rbp - 0x58]
    r8 = v5615;

    // 0x141fab87c: imul rcx, r8
    rcx = t180;

    // 0x141fab884: imul r8, rdi
    r8 = t181;

    // 0x141fab888: sub r9, r8
    r9 = t182;

    // 0x141fab88b: imul r9, qword ptr [rbp - 8]
    r9 = v8295;

    // 0x141fab890: sub rsi, r8
    rsi = t183;

    // 0x141fab893: add r8, r9
    r8 = t184;

    // 0x141fab896: sub rsi, r9
    rsi = t185;

    // 0x141fab8a3: add rdx, rsi
    rdx = t186;

    // 0x141fab8a6: add r11, r8
    r11 = t187;

    // 0x141fab8a9: sub rdi, r8
    rdi = t188;

    // 0x141fab8b1: add r11, rdx
    r11 = v8341;

    // 0x141fab8b4: sub rdi, rdx
    rdi = v8349;

    // 0x141fab8bc: add rdi, r11
    rdi = v8361;

    // 0x141fab8bf: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x141fab8ce: mov edx, dword ptr [rbp - 0x94]
    rdx = t189;

    // 0x141fab8d4: and edx, dword ptr [rbp - 0x90]
    rdx = t190;

    // 0x141fab8da: mov esi, dword ptr [rbp - 0x98]
    rsi = t191;

    // 0x141fab8e0: and esi, edx
    rsi = t192;

    // 0x141fab8ee: or edi, esi
    rdi = t193;

    // 0x141fab8f0: and edi, dword ptr [rbp - 0x80]
    rdi = t194;

    // 0x141fab917: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2792;

    // 0x141fab946: mov r11, qword ptr [rbp - 0x50]
    r11 = v2846;

    // 0x141fab95b: imul r11d, edi
    r11 = t195;

    // 0x141fab95f: add r11d, r8d
    r11 = t196;

    // 0x141fab965: sub r9d, r11d
    r9 = t197;

    // 0x141fab96f: sub r10d, r11d
    r10 = t198;

    // 0x141fab972: add r11d, r9d
    r11 = t196;

    // 0x141fab975: sub r10d, r9d
    r10 = t198;

    // 0x141fab97e: sub r9d, r11d
    r9 = t199;

    // 0x141fab981: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6508;

    // 0x141fab989: sub r10d, r9d
    r10 = t198;

    // 0x141fab98c: add r9d, r11d
    r9 = t196;

    // 0x141fab98f: mov r13, qword ptr [rbp - 0x20]
    r13 = v6610;

    // 0x141fab997: add r9d, r10d
    r9 = t196;

    // 0x141fab9a2: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2995;

    // 0x141fab9ca: imul r9d, edi
    r9 = t200;

    // 0x141fab9ce: add r9d, r8d
    r9 = t201;

    // 0x141fab9d5: sub esi, r9d
    rsi = t202;

    // 0x141fab9e0: sub edx, r9d
    rdx = t203;

    // 0x141fab9e3: lea edi, [r9 + rsi]
    rdi = t201;

    // 0x141fab9e7: sub edx, esi
    rdx = t203;

    // 0x141fab9ee: sub esi, edi
    rsi = t204;

    // 0x141fab9f3: sub edx, esi
    rdx = t203;

    // 0x141fab9f5: add esi, edi
    rsi = t201;

    // 0x141fab9fb: add esi, edx
    rsi = t201;

    // 0x141faba14: mov r9, rcx
    r9 = v8616;

    // 0x141faba64: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8276;

    // 0x141faba68: sub rax, rcx
    rax = t205;

    // 0x141faba75: add rsi, rax
    rsi = t206;

    // 0x141faba78: imul rsi, qword ptr [rbp - 8]
    rsi = v8911;

    // 0x141faba7d: sub rax, rsi
    rax = t207;

    // 0x141faba8a: add rdi, rax
    rdi = t208;

    // 0x141faba92: sub rax, rdi
    rax = v8923;

    // 0x141faba9f: add r8, rax
    r8 = t209;

    // 0x141fabaa6: sub rax, r8
    rax = v8945;

    // 0x141fabab3: add r9, rax
    r9 = t210;

    // 0x141fababa: add rdx, r11
    rdx = v8659;

    // 0x141fabac1: add rdx, rcx
    rdx = t211;

    // 0x141fabac4: add rdx, rsi
    rdx = t212;

    // 0x141fabac7: add rdx, rdi
    rdx = v9013;

    // 0x141fabaca: add rdx, r8
    rdx = v9021;

    // 0x141fabacd: add rdx, r9
    rdx = v9029;

    // 0x141fabada: add rax, rdx
    rax = t213;

    // 0x141fabadd: add rax, qword ptr [rbp - 0x28]
    rax = t214;

    // 0x141fabae8: pop rbp
    rbp = v2057;

    // 0x140488995: mov rsp, r12
    rsp = v8389;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6934;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7067;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7143;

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
    r9 = v7471;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7648;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7735;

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
    rbx = v7874;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7941;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8381;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v9095;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v9145;

    // 0x14003c5c5: mov r15, rcx
    r15 = v9089;

    // 0x14003c5d2: mov rdx, r9
    rdx = v9119;

    // 0x14003c5d5: imul rdx, rax
    rdx = t215;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v9281;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t216;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v9281;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t217;

    // 0x14003c5e7: shr rdi, cl
    rdi = t218;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t219;

    // 0x14003c5f7: imul rdi, rax
    rdi = t220;

    // 0x14003c5fb: xor rdi, r9
    rdi = t221;

    // 0x14003c60f: imul rax, rdi
    rax = t222;

    // 0x14003c61d: xor rdx, rax
    rdx = t223;

    // 0x14003c620: imul rdx, r15
    rdx = t224;

    // 0x14003c62e: imul rax, rdi
    rax = t225;

    // 0x14003c63c: xor rbp, r9
    rbp = t226;

    // 0x14003c63f: xor rbp, rax
    rbp = t227;

    // 0x14003c642: imul r12, rdi
    r12 = t228;

    // 0x14003c64d: sub rax, r12
    rax = t229;

    // 0x14003c650: mov rcx, rbp
    rcx = v9379;

    // 0x14003c653: mov r8, rsi
    r8 = v9273;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046f306: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402317b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402317c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141faa701: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141faa710: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x9c;
    *(uint8_t*)0x7fff001fed6e = 0x1e;
    *(uint8_t*)0x7fff001fed6d = 0x6c;
    *(uint8_t*)0x7fff001fed6c = 0x6c;
    *(uint8_t*)0x7fff001fed6b = 0xfe;
    *(uint8_t*)0x7fff001fed6a = 0x23;
    *(uint8_t*)0x7fff001fed69 = 0xa;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141faa71c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t314;
    *(uint8_t*)0x7fff001fecf6 = t315;
    *(uint8_t*)0x7fff001fecf5 = t316;
    *(uint8_t*)0x7fff001fecf4 = t317;
    *(uint8_t*)0x7fff001fecf3 = t318;
    *(uint8_t*)0x7fff001fecf2 = t319;
    *(uint8_t*)0x7fff001fecf1 = t320;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x141faa72d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x141faa739: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x141faa745: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xce;
    *(uint8_t*)0x7fff001fede6 = 0xb4;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0xbf;
    *(uint8_t*)0x7fff001fede3 = 0x6;
    *(uint8_t*)0x7fff001fede2 = 0x7d;
    *(uint8_t*)0x7fff001fede1 = 0x1f;
    *(uint64_t*)0x7fff001fede0 = v2846;

    // 0x141faa760: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x48a81628ac012f31;

    // 0x141faa773: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x48a81628ac012f32;

    // 0x141faa79f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t328;
    *(uint8_t*)0x7fff001fecfe = t329;
    *(uint8_t*)0x7fff001fecfd = t330;
    *(uint8_t*)0x7fff001fecfc = t331;
    *(uint8_t*)0x7fff001fecfb = t332;
    *(uint8_t*)0x7fff001fecfa = t333;
    *(uint8_t*)0x7fff001fecf9 = t334;
    *(uint64_t*)0x7fff001fecf8 = v2933;

    // 0x141faa7aa: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2899;

    // 0x141faa7b9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t335;
    *(uint8_t*)0x7fff001fed86 = t336;
    *(uint8_t*)0x7fff001fed85 = t337;
    *(uint8_t*)0x7fff001fed84 = t338;
    *(uint8_t*)0x7fff001fed83 = t339;
    *(uint8_t*)0x7fff001fed82 = t340;
    *(uint8_t*)0x7fff001fed81 = t341;
    *(uint64_t*)0x7fff001fed80 = v2969;

    // 0x141faa7c8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2982;

    // 0x141faa7d4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x141faa7e3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t342;
    *(uint8_t*)0x7fff001fecde = t343;
    *(uint8_t*)0x7fff001fecdd = t344;
    *(uint8_t*)0x7fff001fecdc = t345;
    *(uint8_t*)0x7fff001fecdb = t346;
    *(uint8_t*)0x7fff001fecda = t347;
    *(uint8_t*)0x7fff001fecd9 = t348;
    *(uint64_t*)0x7fff001fecd8 = v3008;

    // 0x141faa7f2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3021;

    // 0x141faa801: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t349;
    *(uint8_t*)0x7fff001fecce = t350;
    *(uint8_t*)0x7fff001feccd = t351;
    *(uint8_t*)0x7fff001feccc = t352;
    *(uint8_t*)0x7fff001feccb = t353;
    *(uint8_t*)0x7fff001fecca = t354;
    *(uint8_t*)0x7fff001fecc9 = t355;
    *(uint64_t*)0x7fff001fecc8 = v3034;

    // 0x141faa810: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t356;
    *(uint8_t*)0x7fff001fecc6 = t357;
    *(uint8_t*)0x7fff001fecc5 = t358;
    *(uint8_t*)0x7fff001fecc4 = t359;
    *(uint8_t*)0x7fff001fecc3 = t360;
    *(uint8_t*)0x7fff001fecc2 = t361;
    *(uint8_t*)0x7fff001fecc1 = t362;
    *(uint64_t*)0x7fff001fecc0 = v3047;

    // 0x141faa81f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t363;
    *(uint8_t*)0x7fff001fedf6 = t364;
    *(uint8_t*)0x7fff001fedf5 = t365;
    *(uint8_t*)0x7fff001fedf4 = t366;
    *(uint8_t*)0x7fff001fedf3 = t367;
    *(uint8_t*)0x7fff001fedf2 = t368;
    *(uint8_t*)0x7fff001fedf1 = t369;
    *(uint64_t*)0x7fff001fedf0 = v3060;

    // 0x141faa82b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v3073;

    // 0x141faa83f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t377;
    *(uint8_t*)0x7fff001fecee = t378;
    *(uint8_t*)0x7fff001feced = t379;
    *(uint8_t*)0x7fff001fecec = t380;
    *(uint8_t*)0x7fff001feceb = t381;
    *(uint8_t*)0x7fff001fecea = t382;
    *(uint8_t*)0x7fff001fece9 = t383;
    *(uint64_t*)0x7fff001fece8 = v2818;

    // 0x141faa85e: cmp rax, 0x1c
    *(bytes<0>*)<sym> = t384;

    // 0x141faa862: adc r9d, 0
    *(bytes<0>*)<sym> = t385;

    // 0x141faa86d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v3145;

    // 0x141faa878: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t393;
    *(uint8_t*)0x7fff001fee06 = t394;
    *(uint8_t*)0x7fff001fee05 = t395;
    *(uint8_t*)0x7fff001fee04 = t396;
    *(uint8_t*)0x7fff001fee03 = t397;
    *(uint8_t*)0x7fff001fee02 = t398;
    *(uint8_t*)0x7fff001fee01 = t399;
    *(uint64_t*)0x7fff001fee00 = v3171;

    // 0x141faa87c: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141faa8ae: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3088;

    // 0x141faa8c5: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3214;

    // 0x141faa8cf: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa8da: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa900: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141faa90f: mov dword ptr [rbp - 0x20], r9d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141faa91b: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141faa921: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa92e: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa943: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa956: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa995: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3684;

    // 0x141faa999: cmp word ptr [rbp - 0x20], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa9ab: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa9ba: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa9cd: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faa9ff: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141faaa23: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe17c6552e810b41;

    // 0x141faaa29: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3919;

    // 0x141faaa3c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe17c6552e810b42;

    // 0x141faaa6f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t400;

    // 0x141faaa72: adc edi, 0
    *(bytes<0>*)<sym> = t401;

    // 0x141faab2f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v4021;

    // 0x141faab3f: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x141faab7b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141faab86: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x141faab98: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t409;
    *(uint8_t*)0x7fff001fedbe = t410;
    *(uint8_t*)0x7fff001fedbd = t411;
    *(uint8_t*)0x7fff001fedbc = t412;
    *(uint8_t*)0x7fff001fedbb = t413;
    *(uint8_t*)0x7fff001fedba = t414;
    *(uint8_t*)0x7fff001fedb9 = t415;
    *(uint64_t*)0x7fff001fedb8 = v4349;

    // 0x141faabb3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t416;
    *(uint8_t*)0x7fff001fed1e = t417;
    *(uint8_t*)0x7fff001fed1d = t418;
    *(uint8_t*)0x7fff001fed1c = t419;
    *(uint8_t*)0x7fff001fed1b = t420;
    *(uint8_t*)0x7fff001fed1a = t421;
    *(uint8_t*)0x7fff001fed19 = t422;
    *(uint64_t*)0x7fff001fed18 = v4396;

    // 0x141faac04: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4353;

    // 0x141faac34: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3960;

    // 0x141faac4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf36bb267bb7cf39e;

    // 0x141faac54: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4589;

    // 0x141faacfc: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x3;
    *(uint8_t*)0x7fff001fed31 = 0xc5;
    *(uint64_t*)0x7fff001fed30 = v4765;

    // 0x141faadc8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t423;
    *(uint8_t*)0x7fff001fed3e = t424;
    *(uint8_t*)0x7fff001fed3d = t425;
    *(uint8_t*)0x7fff001fed3c = t426;
    *(uint8_t*)0x7fff001fed3b = t427;
    *(uint8_t*)0x7fff001fed3a = t428;
    *(uint8_t*)0x7fff001fed39 = t429;
    *(uint64_t*)0x7fff001fed38 = v4999;

    // 0x141faadd6: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5026;

    // 0x141faae1f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x361ffbbd7b1f2357;

    // 0x141faae2c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5129;

    // 0x141faaeb1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5278;

    // 0x141faaec8: cmp r11, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x141faaece: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t431;
    *(uint32_t*)0x7fff001fed98 = t432;

    // 0x141faaf10: cmp r15, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x141faaf17: mov dword ptr [rbp - 0x94], r11d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t434;
    *(uint32_t*)0x7fff001fed9c = t435;

    // 0x141faaf4a: mov ecx, r11d
    *(bytes<0>*)<sym> = t435;

    // 0x141faaf59: cmp r15, rsi
    *(bytes<0>*)<sym> = t436;

    // 0x141faaf64: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t437;
    *(uint32_t*)0x7fff001feda0 = t438;

    // 0x141faaf6a: movzx ecx, cl
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x141faaf6d: and ecx, eax
    *(bytes<0>*)<sym> = t441;

    // 0x141faaf6f: or ecx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t442;

    // 0x141faafa1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x68;
    *(uint8_t*)0x7fff001fed06 = 0x56;
    *(uint8_t*)0x7fff001fed05 = 0x4;
    *(uint8_t*)0x7fff001fed04 = 0xe2;
    *(uint8_t*)0x7fff001fed03 = 0x37;
    *(uint8_t*)0x7fff001fed02 = 0xb2;
    *(uint8_t*)0x7fff001fed01 = 0xcb;
    *(uint64_t*)0x7fff001fed00 = v5570;

    // 0x141faafbb: and edi, r12d
    *(bytes<0>*)<sym> = t443;

    // 0x141faafc1: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t444;
    *(uint8_t*)0x7fff001fedde = t445;
    *(uint8_t*)0x7fff001feddd = t446;
    *(uint8_t*)0x7fff001feddc = t447;
    *(uint8_t*)0x7fff001feddb = t448;
    *(uint8_t*)0x7fff001fedda = t449;
    *(uint8_t*)0x7fff001fedd9 = t450;
    *(uint64_t*)0x7fff001fedd8 = v5615;

    // 0x141fab045: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5774;

    // 0x141fab062: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xadb1f79b18e7a129;

    // 0x141fab069: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5824;

    // 0x141fab073: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141fab0b7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe1762b2782581647;

    // 0x141fab0be: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5928;

    // 0x141fab0cc: mov dword ptr [rbp - 0x8c], edi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141fab10d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeec05137a05ac87f;

    // 0x141fab113: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6027;

    // 0x141fab122: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x141fab15f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6111;

    // 0x141fab16d: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xea;
    *(uint8_t*)0x7fff001fed0e = 0xc4;
    *(uint8_t*)0x7fff001fed0d = 0x9b;
    *(uint8_t*)0x7fff001fed0c = 0x35;
    *(uint8_t*)0x7fff001fed0b = 0x3;
    *(uint8_t*)0x7fff001fed0a = 0xe3;
    *(uint8_t*)0x7fff001fed09 = 0xf8;
    *(uint64_t*)0x7fff001fed08 = v6140;

    // 0x141fab17a: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t451;
    *(uint8_t*)0x7fff001fed5e = t452;
    *(uint8_t*)0x7fff001fed5d = t453;
    *(uint8_t*)0x7fff001fed5c = t454;
    *(uint8_t*)0x7fff001fed5b = t455;
    *(uint8_t*)0x7fff001fed5a = t456;
    *(uint8_t*)0x7fff001fed59 = t457;
    *(uint64_t*)0x7fff001fed58 = v5772;

    // 0x141fab187: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t458;
    *(uint8_t*)0x7fff001fed56 = t459;
    *(uint8_t*)0x7fff001fed55 = t460;
    *(uint8_t*)0x7fff001fed54 = t461;
    *(uint8_t*)0x7fff001fed53 = t462;
    *(uint8_t*)0x7fff001fed52 = t463;
    *(uint8_t*)0x7fff001fed51 = t464;
    *(uint64_t*)0x7fff001fed50 = v5791;

    // 0x141fab2ae: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6508;

    // 0x141fab314: mov qword ptr [r10 + rsi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v6593;

    // 0x141fab325: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0xf3;
    *(uint8_t*)0x7fff001fedbe = 0x2a;
    *(uint8_t*)0x7fff001fedbd = 0x2;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0x20;
    *(uint8_t*)0x7fff001fedba = 0xc8;
    *(uint8_t*)0x7fff001fedb9 = 0x70;
    *(uint64_t*)0x7fff001fedb8 = v6628;

    // 0x141fab36b: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6610;

    // 0x141fab372: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t465;
    *(uint8_t*)0x7fff001fee0e = t466;
    *(uint8_t*)0x7fff001fee0d = t467;
    *(uint8_t*)0x7fff001fee0c = t468;
    *(uint8_t*)0x7fff001fee0b = t469;
    *(uint8_t*)0x7fff001fee0a = t470;
    *(uint8_t*)0x7fff001fee09 = t471;
    *(uint64_t*)0x7fff001fee08 = v6733;

    // 0x141fab39d: mov r8d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x141fab3a0: shr r8d, cl
    *(bytes<0>*)<sym> = t473;

    // 0x141fab503: and eax, 0x5d8856
    *(bytes<0>*)<sym> = t474;

    // 0x141fab50a: cmp r11, r12
    *(bytes<0>*)<sym> = t475;

    // 0x141fab510: or edx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x141fab512: cmp r12, rdi
    *(bytes<0>*)<sym> = t477;

    // 0x141fab520: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t478;
    *(uint8_t*)0x7fff001fee46 = t479;
    *(uint8_t*)0x7fff001fee45 = t480;
    *(uint8_t*)0x7fff001fee44 = t481;
    *(uint8_t*)0x7fff001fee43 = t482;
    *(uint8_t*)0x7fff001fee42 = t483;
    *(uint8_t*)0x7fff001fee41 = t484;
    *(uint64_t*)0x7fff001fee40 = v7288;

    // 0x141fab524: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v6934;

    // 0x141fab529: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v7067;

    // 0x141fab52e: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t499;
    *(uint8_t*)0x7fff001fee96 = t500;
    *(uint8_t*)0x7fff001fee95 = t501;
    *(uint8_t*)0x7fff001fee94 = t502;
    *(uint8_t*)0x7fff001fee93 = t503;
    *(uint8_t*)0x7fff001fee92 = t504;
    *(uint8_t*)0x7fff001fee91 = t505;
    *(uint64_t*)0x7fff001fee90 = v7143;

    // 0x141fab533: adc ebx, 0
    *(bytes<0>*)<sym> = t506;

    // 0x141fab536: sub ebx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x141fab538: add ebx, 0x2ec42b
    *(bytes<0>*)<sym> = t508;

    // 0x141fab597: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t509;
    *(uint8_t*)0x7fff001fef2e = t510;
    *(uint8_t*)0x7fff001fef2d = t511;
    *(uint8_t*)0x7fff001fef2c = t512;
    *(uint8_t*)0x7fff001fef2b = t513;
    *(uint8_t*)0x7fff001fef2a = t514;
    *(uint8_t*)0x7fff001fef29 = t515;
    *(uint64_t*)0x7fff001fef28 = v7471;

    // 0x141fab645: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7648;

    // 0x141fab6a1: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
    *(uint64_t*)0x7fff001fef40 = v7735;

    // 0x141fab70a: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7646;

    // 0x141fab715: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t523;
    *(uint8_t*)0x7fff001fef96 = t524;
    *(uint8_t*)0x7fff001fef95 = t525;
    *(uint8_t*)0x7fff001fef94 = t526;
    *(uint8_t*)0x7fff001fef93 = t527;
    *(uint8_t*)0x7fff001fef92 = t528;
    *(uint8_t*)0x7fff001fef91 = t529;
    *(uint64_t*)0x7fff001fef90 = v7874;

    // 0x141fab75f: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t530;
    *(uint8_t*)0x7fff001fef9e = t531;
    *(uint8_t*)0x7fff001fef9d = t532;
    *(uint8_t*)0x7fff001fef9c = t533;
    *(uint8_t*)0x7fff001fef9b = t534;
    *(uint8_t*)0x7fff001fef9a = t535;
    *(uint8_t*)0x7fff001fef99 = t536;
    *(uint64_t*)0x7fff001fef98 = v7941;

    // 0x141fab7e7: and ecx, 0x56b0703
    *(bytes<0>*)<sym> = t537;

    // 0x141fab7ed: cmp r10, rbx
    *(bytes<0>*)<sym> = t538;

    // 0x141fab7f0: adc eax, 0
    *(bytes<0>*)<sym> = t539;

    // 0x141fab7f6: cmp r10, r15
    *(bytes<0>*)<sym> = t540;

    // 0x141fab7f9: sbb eax, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x141fab7ff: add eax, 0x6b58381
    *(bytes<0>*)<sym> = t542;

    // 0x141fab864: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x51;
    *(uint8_t*)0x7fff001fedee = 0x2a;
    *(uint8_t*)0x7fff001feded = 0x3f;
    *(uint8_t*)0x7fff001fedec = 0xc0;
    *(uint8_t*)0x7fff001fedeb = 0xf2;
    *(uint8_t*)0x7fff001fedea = 0x65;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v8241;

    // 0x141fab880: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t543;
    *(uint8_t*)0x7fff001fedf6 = t544;
    *(uint8_t*)0x7fff001fedf5 = t545;
    *(uint8_t*)0x7fff001fedf4 = t546;
    *(uint8_t*)0x7fff001fedf3 = t547;
    *(uint8_t*)0x7fff001fedf2 = t548;
    *(uint8_t*)0x7fff001fedf1 = t549;
    *(uint64_t*)0x7fff001fedf0 = v8276;

    // 0x141fab8c6: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint64_t*)0x7fff001fefb0 = v8381;

    // 0x141fab8ce: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t435;

    // 0x141fab8d4: and edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t557;

    // 0x141fab8da: mov esi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t432;

    // 0x141fab8e0: and esi, edx
    *(bytes<0>*)<sym> = t558;

    // 0x141fab8ee: or edi, esi
    *(bytes<0>*)<sym> = t559;

    // 0x141fab8f0: and edi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t560;

    // 0x141fab95b: imul r11d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x141fab95f: add r11d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x141fab965: sub r9d, r11d
    *(bytes<0>*)<sym> = t563;

    // 0x141fab96f: sub r10d, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x141fab97e: sub r9d, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x141fab99a: mov dword ptr [r12 + 0x198], r9d
    *(uint8_t*)0x7fff001fefdb = t566;
    *(uint8_t*)0x7fff001fefda = t567;
    *(uint8_t*)0x7fff001fefd9 = t568;
    *(uint32_t*)0x7fff001fefd8 = v8554;

    // 0x141fab9ca: imul r9d, edi
    *(bytes<0>*)<sym> = t569;

    // 0x141fab9ce: add r9d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141fab9d5: sub esi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x141fab9e0: sub edx, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x141fab9ee: sub esi, edi
    *(bytes<0>*)<sym> = t573;

    // 0x141fab9fd: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t574;
    *(uint8_t*)0x7fff001fefde = t575;
    *(uint8_t*)0x7fff001fefdd = t576;
    *(uint8_t*)0x7fff001fefdc = t577;
    *(uint32_t*)0x7fff001fefdc = v8709;

    // 0x141faba1a: mov dword ptr [r12 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0x1;

    // 0x141faba22: mov dword ptr [r12 + 0x1a4], 0x8e2c84d0
    *(uint32_t*)0x7fff001fefe4 = 0x8e2c84d0;

    // 0x141faba38: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8859;

    // 0x141faba4d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8874;

    // 0x140488998: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x89;
    *(uint64_t*)0x7fff001fee38 = 0x14048899d;

    // 0x1404889a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x89;
    *(uint64_t*)0x7fff001feff8 = 0x1404889a9;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t578;
    *(uint8_t*)0x7fff001feff6 = t579;
    *(uint8_t*)0x7fff001feff5 = t580;
    *(uint8_t*)0x7fff001feff4 = t581;
    *(uint8_t*)0x7fff001feff3 = t582;
    *(uint8_t*)0x7fff001feff2 = t583;
    *(uint8_t*)0x7fff001feff1 = t584;
    *(uint64_t*)0x7fff001feff0 = v9125;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t585;
    *(uint8_t*)0x7fff001fefee = t586;
    *(uint8_t*)0x7fff001fefed = t587;
    *(uint8_t*)0x7fff001fefec = t588;
    *(uint8_t*)0x7fff001fefeb = t589;
    *(uint8_t*)0x7fff001fefea = t590;
    *(uint8_t*)0x7fff001fefe9 = t591;
    *(uint64_t*)0x7fff001fefe8 = v9101;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v9123;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9099;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t599;
    *(uint8_t*)0x7fff001fefd6 = t600;
    *(uint8_t*)0x7fff001fefd5 = t601;
    *(uint8_t*)0x7fff001fefd4 = t602;
    *(uint8_t*)0x7fff001fefd3 = t603;
    *(uint8_t*)0x7fff001fefd2 = t604;
    *(uint8_t*)0x7fff001fefd1 = t605;
    *(uint64_t*)0x7fff001fefd0 = v9109;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t606;
    *(uint8_t*)0x7fff001fefce = t607;
    *(uint8_t*)0x7fff001fefcd = t608;
    *(uint8_t*)0x7fff001fefcc = t609;
    *(uint8_t*)0x7fff001fefcb = t610;
    *(uint8_t*)0x7fff001fefca = t611;
    *(uint8_t*)0x7fff001fefc9 = t612;
    *(uint64_t*)0x7fff001fefc8 = v9141;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t613;
    *(uint8_t*)0x7fff001fefc6 = t614;
    *(uint8_t*)0x7fff001fefc5 = t615;
    *(uint8_t*)0x7fff001fefc4 = t616;
    *(uint8_t*)0x7fff001fefc3 = t617;
    *(uint8_t*)0x7fff001fefc2 = t618;
    *(uint8_t*)0x7fff001fefc1 = t619;
    *(uint64_t*)0x7fff001fefc0 = v9131;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t620;
    *(uint8_t*)0x7fff001fefbe = t621;
    *(uint8_t*)0x7fff001fefbd = t622;
    *(uint8_t*)0x7fff001fefbc = t623;
    *(uint8_t*)0x7fff001fefbb = t624;
    *(uint8_t*)0x7fff001fefba = t625;
    *(uint8_t*)0x7fff001fefb9 = t626;
    *(uint64_t*)0x7fff001fefb8 = v9139;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x2e8 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x307 = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0xb96b3b70878a5402: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t627;
    *(uint8_t*)0xb96b3b70878a5402 = t627;

    // 0xb96b3b70878a5404: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t628;
    *(uint8_t*)0xb96b3b70878a5402 = t628;

    // 0xb96b3b70878a5406: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t629;
    *(uint8_t*)0xb96b3b70878a5402 = t629;

    // 0xb96b3b70878a5408: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t630;
    *(uint8_t*)0xb96b3b70878a5402 = t630;

    // 0xb96b3b70878a540a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t631;
    *(uint8_t*)0xb96b3b70878a5402 = t631;

    // 0xb96b3b70878a540c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t632;
    *(uint8_t*)0xb96b3b70878a5402 = t632;

    // 0xb96b3b70878a540e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t633;
    *(uint8_t*)0xb96b3b70878a5402 = t633;

    // 0xb96b3b70878a5410: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t634;
    *(uint8_t*)0xb96b3b70878a5402 = t634;

    // 0xb96b3b70878a5412: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t635;
    *(uint8_t*)0xb96b3b70878a5402 = t635;

    // 0xb96b3b70878a5414: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t636;
    *(uint8_t*)0xb96b3b70878a5402 = t636;

    // 0xb96b3b70878a5416: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t637;
    *(uint8_t*)0xb96b3b70878a5402 = t637;

    // 0xb96b3b70878a5418: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t638;
    *(uint8_t*)0xb96b3b70878a5402 = t638;

    // 0xb96b3b70878a541a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t639;
    *(uint8_t*)0xb96b3b70878a5402 = t639;

    // 0xb96b3b70878a541c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t640;
    *(uint8_t*)0xb96b3b70878a5402 = t640;

    // 0xb96b3b70878a541e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t641;
    *(uint8_t*)0xb96b3b70878a5402 = t641;

    // 0xb96b3b70878a5420: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t642;
    *(uint8_t*)0xb96b3b70878a5402 = t642;

    // 0xb96b3b70878a5422: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t643;
    *(uint8_t*)0xb96b3b70878a5402 = t643;

    // 0xb96b3b70878a5424: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t644;
    *(uint8_t*)0xb96b3b70878a5402 = t644;

    // 0xb96b3b70878a5426: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t645;
    *(uint8_t*)0xb96b3b70878a5402 = t645;

    // 0xb96b3b70878a5428: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t646;
    *(uint8_t*)0xb96b3b70878a5402 = t646;

    // 0xb96b3b70878a542a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t647;
    *(uint8_t*)0xb96b3b70878a5402 = t647;

    // 0xb96b3b70878a542c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t648;
    *(uint8_t*)0xb96b3b70878a5402 = t648;

    // 0xb96b3b70878a542e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t649;
    *(uint8_t*)0xb96b3b70878a5402 = t649;

    // 0xb96b3b70878a5430: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t650;
    *(uint8_t*)0xb96b3b70878a5402 = t650;

    // 0xb96b3b70878a5432: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t651;
    *(uint8_t*)0xb96b3b70878a5402 = t651;

    // 0xb96b3b70878a5434: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t652;
    *(uint8_t*)0xb96b3b70878a5402 = t652;

    // 0xb96b3b70878a5436: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t653;
    *(uint8_t*)0xb96b3b70878a5402 = t653;

    // 0xb96b3b70878a5438: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t654;
    *(uint8_t*)0xb96b3b70878a5402 = t654;

    // 0xb96b3b70878a543a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t655;
    *(uint8_t*)0xb96b3b70878a5402 = t655;

    // 0xb96b3b70878a543c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t656;
    *(uint8_t*)0xb96b3b70878a5402 = t656;

    // 0xb96b3b70878a543e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t657;
    *(uint8_t*)0xb96b3b70878a5402 = t657;

    // 0xb96b3b70878a5440: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t658;
    *(uint8_t*)0xb96b3b70878a5402 = t658;

    // 0xb96b3b70878a5442: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t659;
    *(uint8_t*)0xb96b3b70878a5402 = t659;

    // 0xb96b3b70878a5444: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t660;
    *(uint8_t*)0xb96b3b70878a5402 = t660;

    // 0xb96b3b70878a5446: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t661;
    *(uint8_t*)0xb96b3b70878a5402 = t661;

    // 0xb96b3b70878a5448: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t662;
    *(uint8_t*)0xb96b3b70878a5402 = t662;

    // 0xb96b3b70878a544a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t663;
    *(uint8_t*)0xb96b3b70878a5402 = t663;

    // 0xb96b3b70878a544c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t664;
    *(uint8_t*)0xb96b3b70878a5402 = t664;

    // 0xb96b3b70878a544e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t665;
    *(uint8_t*)0xb96b3b70878a5402 = t665;

    // 0xb96b3b70878a5450: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t666;
    *(uint8_t*)0xb96b3b70878a5402 = t666;

    // 0xb96b3b70878a5452: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t667;
    *(uint8_t*)0xb96b3b70878a5402 = t667;

    // 0xb96b3b70878a5454: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t668;
    *(uint8_t*)0xb96b3b70878a5402 = t668;

    // 0xb96b3b70878a5456: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t669;
    *(uint8_t*)0xb96b3b70878a5402 = t669;
```
