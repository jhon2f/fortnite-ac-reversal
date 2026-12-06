# Devirtualized pseudocode — chain driver_1403c94f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c94f5` |
| seed | `0x130896b0b95967e8` |
| insns_emulated | `4000` |
| expected_insns | `2169` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922950` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1908 |
| raw mem_writes | 5838 |
| stmts after lifting | 7746 |
| constant-only writes before fold | 6555 |
| constant-only writes after fold  | 6555 |
| byte-stores coalesced | 238 |
| stmts killed by DCE | 5449 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x140014d81
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922952
```

## CSE common sub-expressions

```
    t1 = (v4095 + v4076)
    t2 = (v6452 - v6173)
    t3 = (v6454 - v6379)
    t4 = (v6472 + v6464)
    t5 = (v6482 - v6450)
    t6 = zext<?>(v7491)
    t7 = (v7531 >> 0x1b)
    t8 = zext<?>(v7605)
    t9 = zext<?>(v7613)
   t10 = (v7621 >> 0x1c)
   t11 = zext<?>(v7648)
   t12 = concat(0x0, (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v7691)
   t14 = (v7710 << 0x1c)
   t15 = (v7614 | v7720)
   t16 = zext<?>(v7734)
   t17 = zext<?>(v7742)
   t18 = (v7750 >> 0x38)
   t19 = concat(0x0, (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v7782)
   t21 = concat(extract<63:8>(v7754), ((v7796 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, ((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, (((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)))
   t24 = (v7988 >> 0x37)
   t25 = concat(extract<63:8>(v7735), 0x0)
   t26 = concat(0x0, v7769)
   t27 = concat(0x0, (v7769 + (((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0))))
   t28 = zext<?>(v8101)
   t29 = (v8102 << 0x38)
   t30 = (v7727 & v8111)
   t31 = (v8113 | v8104)
   t32 = (v8120 - v7227)
   t33 = (v8539 ^ v8535)
   t34 = (v8541 * v8535)
   t35 = (v8552 >> 0x3c)
   t36 = (v8561 >> 0x20)
   t37 = (v8563 >> (zext<64>(extract<7:0>(v8554)) & 0x3f))
   t38 = (v8579 ^ v8577)
   t39 = (v8581 * v8577)
   t40 = (v8592 >> 0x3c)
   t41 = (v8601 >> 0x20)
   t42 = (v8603 >> (zext<64>(extract<7:0>(v8594)) & 0x3f))
   t43 = (v8570 ^ v8548)
   t44 = (v8617 * v8535)
   t45 = (v8610 ^ v8588)
   t46 = (v8628 * v8577)
   t47 = (v8635 ^ v8624)
   t48 = (v8646 ^ v8639)
   t49 = (v8657 ^ v8655)
   t50 = (v8659 * v8655)
   t51 = (v8670 >> 0x3c)
   t52 = (v8679 >> 0x20)
   t53 = (v8681 >> (zext<64>(extract<7:0>(v8672)) & 0x3f))
   t54 = (v8688 ^ v8666)
   t55 = (v8695 * v8655)
   t56 = (v8702 ^ v8624)
   t57 = (v8713 ^ v8706)
   t58 = (v8715 | v8648)
   t59 = (v8731 ^ v8729)
   t60 = (v8733 * v8729)
   t61 = (v8744 >> 0x3c)
   t62 = (v8753 >> 0x20)
   t63 = (v8755 >> (zext<64>(extract<7:0>(v8746)) & 0x3f))
   t64 = (v8762 ^ v8740)
   t65 = (v8769 * v8729)
   t66 = (v8776 ^ v8624)
   t67 = (v8787 ^ v8780)
   t68 = (v8789 | v8722)
   t69 = concat(0x0, ((v8856 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v8862)
   t71 = zext<?>(v9310)
   t72 = zext<?>(v9315)
   t73 = zext<?>(v9338)
   t74 = zext<?>(v9346)
   t75 = zext<?>(v9349)
   t76 = zext<?>(v9358)
   t77 = zext<?>(v9371)
   t78 = zext<?>(v9393)
   t79 = zext<?>(v9401)
   t80 = zext<?>(v9411)
   t81 = (v9422 + v9420)
   t82 = zext<?>(v9460)
   t83 = zext<?>(v9463)
   t84 = zext<?>(v9471)
   t85 = zext<?>(v9479)
   t86 = zext<?>(v9487)
   t87 = zext<?>(v9495)
   t88 = (v9510 >> 0x17)
   t89 = zext<?>(v9519)
   t90 = zext<?>(v9522)
   t91 = (v9537 >> 0x17)
   t92 = zext<?>(v9546)
   t93 = zext<?>(v9565)
   t94 = concat(0x0, (((~(v9582) & ~(v9586)) == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((~(v9606) & ~(v9610)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v9621)
   t97 = zext<?>(v9630)
   t98 = zext<?>(v9641)
   t99 = zext<?>(v9656)
  t100 = zext<?>(v9665)
  t101 = zext<?>(v9676)
  t102 = concat(0x0, (((~(v9714) & ~(v9718)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v9747)
  t104 = zext<?>(v9761)
  t105 = zext<?>(v9772)
  t106 = zext<?>(v9787)
  t107 = concat(0x0, (((~(v9804) & ~(v9808)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v9819)
  t109 = zext<?>(v9828)
  t110 = zext<?>(v9837)
  t111 = (v9829 << 0x17)
  t112 = (v9496 | v9845)
  t113 = (v9868 >> 0x2e)
  t114 = zext<?>(v9877)
  t115 = (v9898 >> 0x2e)
  t116 = zext<?>(v9909)
  t117 = concat(0x0, (((~(v9935) & ~(v9939)) == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((v9955 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v9959)
  t120 = zext<?>(v9967)
  t121 = concat(0x0, ((v9987 == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v9991)
  t123 = concat(0x0, (((~(v10010) & ~(v10014)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v10018)
  t125 = concat(0x0, (((~(v10035) & ~(v10039)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v10043)
  t127 = zext<?>(v10046)
  t128 = zext<?>(v10055)
  t129 = concat(0x0, ((v10076 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v10080)
  t131 = zext<?>(v10088)
  t132 = concat(0x0, (((~(v10105) & ~(v10109)) == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, ((v10125 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v10129)
  t135 = zext<?>(v10137)
  t136 = zext<?>(v10145)
  t137 = zext<?>(v10154)
  t138 = zext<?>(v10163)
  t139 = zext<?>(v10172)
  t140 = zext<?>(v10181)
  t141 = zext<?>(v10190)
  t142 = (v10199 & v9852)
  t143 = (v10231 + v10201)
  t144 = (v10239 + v10247)
  t145 = (v10191 << 0x2e)
  t146 = (v10249 + v10257)
  t147 = (v10466 - v10454)
  t148 = (v10553 + v10454)
  t149 = (v13834 - v13836)
  t150 = (v13846 + v13836)
  t151 = (v13869 - v13873)
  t152 = (v13871 - v13889)
  t153 = (v13873 - v13917)
  t154 = (v14101 - v14085)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v4097)
  t240 = extract<55:48>(v4097)
  t241 = extract<47:40>(v4097)
  t242 = extract<39:32>(v4097)
  t243 = extract<31:24>(v4097)
  t244 = extract<23:16>(v4097)
  t245 = extract<15:8>(v4097)
  t246 = extract<63:56>(v4240)
  t247 = extract<55:48>(v4240)
  t248 = extract<47:40>(v4240)
  t249 = extract<39:32>(v4240)
  t250 = extract<31:24>(v4240)
  t251 = extract<23:16>(v4240)
  t252 = extract<15:8>(v4240)
  t253 = extract<63:56>(v4268)
  t254 = extract<55:48>(v4268)
  t255 = extract<47:40>(v4268)
  t256 = extract<39:32>(v4268)
  t257 = extract<31:24>(v4268)
  t258 = extract<23:16>(v4268)
  t259 = extract<15:8>(v4268)
  t260 = extract<63:56>(v4281)
  t261 = extract<55:48>(v4281)
  t262 = extract<47:40>(v4281)
  t263 = extract<39:32>(v4281)
  t264 = extract<31:24>(v4281)
  t265 = extract<23:16>(v4281)
  t266 = extract<15:8>(v4281)
  t267 = extract<63:56>(v4296)
  t268 = extract<55:48>(v4296)
  t269 = extract<47:40>(v4296)
  t270 = extract<39:32>(v4296)
  t271 = extract<31:24>(v4296)
  t272 = extract<23:16>(v4296)
  t273 = extract<15:8>(v4296)
  t274 = extract<63:56>(v4322)
  t275 = extract<55:48>(v4322)
  t276 = extract<47:40>(v4322)
  t277 = extract<39:32>(v4322)
  t278 = extract<31:24>(v4322)
  t279 = extract<23:16>(v4322)
  t280 = extract<15:8>(v4322)
  t281 = extract<63:56>(v4335)
  t282 = extract<55:48>(v4335)
  t283 = extract<47:40>(v4335)
  t284 = extract<39:32>(v4335)
  t285 = extract<31:24>(v4335)
  t286 = extract<23:16>(v4335)
  t287 = extract<15:8>(v4335)
  t288 = extract<63:56>(v4348)
  t289 = extract<55:48>(v4348)
  t290 = extract<47:40>(v4348)
  t291 = extract<39:32>(v4348)
  t292 = extract<31:24>(v4348)
  t293 = extract<23:16>(v4348)
  t294 = extract<15:8>(v4348)
  t295 = extract<31:0>(v7474)
  t296 = (v7491 & 0xfffffff)
  t297 = extract<31:0>(v7625)
  t298 = -(v7605)
  t299 = (v7648 + extract<31:0>(v7672))
  t300 = (v7691 & 0xfffffff)
  t301 = extract<63:56>(v7754)
  t302 = extract<55:48>(v7754)
  t303 = extract<47:40>(v7754)
  t304 = extract<39:32>(v7754)
  t305 = extract<31:24>(v7754)
  t306 = extract<23:16>(v7754)
  t307 = extract<15:8>(v7754)
  t308 = -(v7734)
  t309 = (extract<31:0>(v7625) + extract<31:0>(v7672))
  t310 = (v7782 & 0xfffffff)
  t311 = (v7769 + (((((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0) & ((v7796 == 1) ? 0x1 : 0x0)) | (((~(v7774) & ~(v7778)) == 1) ? 0x1 : 0x0)))
  t312 = zext<?>(v8100)
  t313 = extract<63:56>(v8127)
  t314 = extract<55:48>(v8127)
  t315 = extract<47:40>(v8127)
  t316 = extract<39:32>(v8127)
  t317 = extract<31:24>(v8127)
  t318 = extract<23:16>(v8127)
  t319 = extract<15:8>(v8127)
  t320 = (extract<31:0>(v8860) | 0x1c81906)
  t321 = extract<31:0>(v9308)
  t322 = (v9310 - 0xacca535c)
  t323 = (0xacca535c | extract<31:0>(v9336))
  t324 = extract<31:0>((v9336 + 0x15994a6b8))
  t325 = (v9346 - v9338)
  t326 = (0xacca535c + extract<31:0>(v9336))
  t327 = (v9358 - v9338)
  t328 = (v9371 & 0xacca535d)
  t329 = (v9349 + 0x1)
  t330 = (v9401 - v9393)
  t331 = extract<63:56>(v9424)
  t332 = extract<55:48>(v9424)
  t333 = extract<47:40>(v9424)
  t334 = extract<39:32>(v9424)
  t335 = extract<31:24>(v9424)
  t336 = extract<23:16>(v9424)
  t337 = extract<15:8>(v9424)
  t338 = extract<31:0>(v9367)
  t339 = (v9460 & 0x7fffff)
  t340 = (v9358 & 0x7fffff)
  t341 = (v9371 & 0x7fffff)
  t342 = (v9401 & 0x7fffff)
  t343 = (v9411 & 0x7fffff)
  t344 = extract<31:0>(v9512)
  t345 = (v9519 & 0x7fffff)
  t346 = extract<31:24>(v9522)
  t347 = extract<23:16>(v9522)
  t348 = extract<15:8>(v9522)
  t349 = (extract<31:0>(v9539) - 0x2b585959)
  t350 = (0x2b585959 | extract<31:0>(v9512))
  t351 = (v9463 - v9471)
  t352 = extract<31:0>(v9588)
  t353 = (v9479 - v9471)
  t354 = extract<31:0>(v9612)
  t355 = (0x2b585959 + extract<31:0>(v9588))
  t356 = (extract<31:0>(v9512) + v9621)
  t357 = (v9630 & 0x7fffff)
  t358 = extract<31:24>(v9641)
  t359 = extract<23:16>(v9641)
  t360 = extract<15:8>(v9641)
  t361 = (v9630 - v9565)
  t362 = (v9656 - extract<31:0>(v9612))
  t363 = (v9665 & 0x7fffff)
  t364 = extract<31:24>(v9676)
  t365 = extract<23:16>(v9676)
  t366 = extract<15:8>(v9676)
  t367 = (0x4a535d - v9487)
  t368 = extract<31:0>((v9666 + v9720))
  t369 = extract<63:56>(v9748)
  t370 = extract<55:48>(v9748)
  t371 = extract<47:40>(v9748)
  t372 = extract<39:32>(v9748)
  t373 = extract<31:24>((v9666 + v9720))
  t374 = extract<23:16>((v9666 + v9720))
  t375 = extract<15:8>((v9666 + v9720))
  t376 = (v9747 + 0x159)
  t377 = (v9761 & 0x7fffff)
  t378 = extract<31:24>(v9772)
  t379 = extract<23:16>(v9772)
  t380 = extract<15:8>(v9772)
  t381 = (v9665 & 0x159)
  t382 = (v9495 - v9487)
  t383 = extract<31:0>(v9810)
  t384 = (v9787 + extract<31:0>(v9810))
  t385 = (v9761 - v9819)
  t386 = (0x7fffff & v9828)
  t387 = (extract<31:0>(v9870) - 0x32a56)
  t388 = (0x32a56 | extract<31:0>(v9900))
  t389 = extract<31:24>(v9909)
  t390 = extract<23:16>(v9909)
  t391 = extract<15:8>(v9909)
  t392 = (v9522 - v9641)
  t393 = (v9621 & 0x7fffff)
  t394 = (extract<31:0>(v9957) & extract<31:0>(v9588))
  t395 = (v9959 | extract<31:0>(v9941))
  t396 = (extract<31:0>((v9666 + v9720)) & 0x7fffff)
  t397 = (extract<31:0>(v9989) & extract<31:0>(v9720))
  t398 = (0x159 - v9772)
  t399 = (extract<31:0>(v10016) | v9991)
  t400 = (v9676 - v9641)
  t401 = (v9565 + v10043)
  t402 = -(v10046)
  t403 = (v10055 & 0x7fffff)
  t404 = (extract<31:0>(v10078) & v10043)
  t405 = (v10080 | extract<31:0>(v10041))
  t406 = (v9837 - v9772)
  t407 = (extract<31:0>(v10127) & extract<31:0>(v9810))
  t408 = (v10129 | extract<31:0>(v10111))
  t409 = (v10088 + v9909)
  t410 = (v10145 + v10137)
  t411 = (0x32a56 + extract<31:0>(v9900))
  t412 = (v10163 + v9967)
  t413 = (v10172 + v10018)
  t414 = (v10181 - v10154)
  t415 = extract<63:56>(v10557)
  t416 = extract<55:48>(v10557)
  t417 = extract<47:40>(v10557)
  t418 = extract<39:32>(v10557)
  t419 = extract<31:24>(v10557)
  t420 = extract<23:16>(v10557)
  t421 = extract<15:8>(v10557)
  t422 = extract<63:56>(v13460)
  t423 = extract<55:48>(v13460)
  t424 = extract<47:40>(v13460)
  t425 = extract<39:32>(v13460)
  t426 = extract<31:24>(v13460)
  t427 = extract<23:16>(v13460)
  t428 = extract<15:8>(v13460)
  t429 = extract<63:56>(v13762)
  t430 = extract<55:48>(v13762)
  t431 = extract<47:40>(v13762)
  t432 = extract<39:32>(v13762)
  t433 = extract<31:24>(v13762)
  t434 = extract<23:16>(v13762)
  t435 = extract<15:8>(v13762)
  t436 = extract<63:56>(v13850)
  t437 = extract<55:48>(v13850)
  t438 = extract<47:40>(v13850)
  t439 = extract<39:32>(v13850)
  t440 = extract<31:24>(v13850)
  t441 = extract<23:16>(v13850)
  t442 = extract<15:8>(v13850)
  t443 = extract<63:56>(v14146)
  t444 = extract<55:48>(v14146)
  t445 = extract<47:40>(v14146)
  t446 = extract<39:32>(v14146)
  t447 = extract<31:24>(v14146)
  t448 = extract<23:16>(v14146)
  t449 = extract<15:8>(v14146)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425ad771: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425b7c56: mov rbp, rsp
    rbp = v2809;

    // 0x1425b7c60: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1425b7c68: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1425b7c77: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x1425b7ca7: mov rsi, rcx
    rsi = v2898;

    // 0x1425b7caa: mov rdi, rcx
    rdi = v2898;

    // 0x1425b7cad: xor rsi, rdx
    rsi = v2906;

    // 0x1425b7cb4: mov rcx, rsi
    rcx = v2919;

    // 0x1425b7cbb: mov rax, rsi
    rax = v2919;

    // 0x1425b7cc5: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x1425b7cde: mov rsi, rdi
    rsi = v2910;

    // 0x1425b7ce1: mov r8, rdi
    r8 = v2910;

    // 0x1425b7ce4: xor rsi, rdx
    rsi = v2961;

    // 0x1425b7ceb: mov rcx, rsi
    rcx = v2974;

    // 0x1425b7cf2: mov rdi, rsi
    rdi = v2974;

    // 0x1425b7d06: mov r9, rdi
    r9 = v3010;

    // 0x1425b7d20: mov rsi, r8
    rsi = v2965;

    // 0x1425b7d23: mov r11, r8
    r11 = v2965;

    // 0x1425b7d2d: xor rsi, rax
    rsi = v3032;

    // 0x1425b7d34: mov rcx, rsi
    rcx = v3056;

    // 0x1425b7d3b: mov r8, rsi
    r8 = v3056;

    // 0x1425b7d69: mov rbx, r9
    rbx = v3021;

    // 0x1425b7d82: or rcx, rdi
    rcx = v3025;

    // 0x1425b7d96: mov r8, r11
    r8 = v3036;

    // 0x1425b7d99: xor r8, rdi
    r8 = v3171;

    // 0x1425b7da0: mov rcx, r8
    rcx = v3182;

    // 0x1425b7da7: mov r9, r8
    r9 = v3182;

    // 0x1425b7de5: imul rdi, rcx
    rdi = v3273;

    // 0x1425b7df5: mov r9, r14
    r9 = v2948;

    // 0x1425b7e39: mov rax, r8
    rax = v3347;

    // 0x1425b7e3c: or rax, rsi
    rax = v3375;

    // 0x1425b7e4d: mov r14, r13
    r14 = v2831;

    // 0x1425b7e50: xor r14, rbx
    r14 = v3395;

    // 0x1425b7e57: mov rcx, r14
    rcx = v3406;

    // 0x1425b7e5e: mov r11, r14
    r11 = v3406;

    // 0x1425b7e68: imul r10, rax
    r10 = v3359;

    // 0x1425b7e80: mov r14, r13
    r14 = v2831;

    // 0x1425b7e83: xor r14, r10
    r14 = v3458;

    // 0x1425b7e8a: mov rcx, r14
    rcx = v3469;

    // 0x1425b7e91: mov rbx, r14
    rbx = v3469;

    // 0x1425b7eaf: mov r15, r13
    r15 = v2831;

    // 0x1425b7eb2: xor r15, r14
    r15 = v3516;

    // 0x1425b7eb9: mov rcx, r15
    rcx = v3527;

    // 0x1425b7ec0: mov r10, r15
    r10 = v3527;

    // 0x1425b7eef: mov r14, r13
    r14 = v2831;

    // 0x1425b7ef2: xor r14, rbx
    r14 = v3594;

    // 0x1425b7ef9: mov rcx, r14
    rcx = v3605;

    // 0x1425b7f00: mov r15, r14
    r15 = v3605;

    // 0x1425b7f32: mov r15, rax
    r15 = v3674;

    // 0x1425b7f46: mov rbx, r13
    rbx = v2831;

    // 0x1425b7f49: xor rbx, r11
    rbx = v3694;

    // 0x1425b7f50: mov rcx, rbx
    rcx = v3705;

    // 0x1425b7f57: mov r10, rbx
    r10 = v3705;

    // 0x1425b7f6e: mov r14, r13
    r14 = v2831;

    // 0x1425b7f71: xor r14, rbx
    r14 = v3741;

    // 0x1425b7f78: mov rcx, r14
    rcx = v3752;

    // 0x1425b7f7f: mov rax, r14
    rax = v3752;

    // 0x1425b7fa1: mov rbx, r13
    rbx = v2831;

    // 0x1425b7fa8: xor rbx, r11
    rbx = v3803;

    // 0x1425b7faf: mov rcx, rbx
    rcx = v3825;

    // 0x1425b7fb6: mov r14, rbx
    r14 = v3825;

    // 0x1425b7ff8: xor r13, r11
    r13 = v3908;

    // 0x1425b7fff: mov rcx, r13
    rcx = v3917;

    // 0x1425b8006: mov r14, r13
    r14 = v3917;

    // 0x1425b803d: mov rdx, rax
    rdx = v4004;

    // 0x1425b8058: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425b8078: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425b807d: add rcx, rax
    rcx = t1;

    // 0x1425b808e: or r8, rax
    r8 = v3347;

    // 0x1425b8098: mov rcx, rdx
    rcx = v4011;

    // 0x1425b809b: or rcx, r8
    rcx = v4129;

    // 0x1425b809e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3636;

    // 0x1425b80b1: mov rax, qword ptr [rbp - 0x60]
    rax = v3231;

    // 0x1425b80b5: or rax, qword ptr [rbp - 0x20]
    rax = v3151;

    // 0x1425b80c0: or r10, rcx
    r10 = v4149;

    // 0x1425b80cd: imul rcx, r10
    rcx = v4213;

    // 0x1425b80e5: imul rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1425b80f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425b8100: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425b810c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1425b8118: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1425b8120: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1425b813e: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1425b814d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1425b815c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1425b81af: mov r15, qword ptr [rbp - 0x18]
    r15 = v3253;

    // 0x1425b81b3: imul r8, r15
    r8 = v4406;

    // 0x1425b81c7: mov r12, qword ptr [rbp - 0x38]
    r12 = v3377;

    // 0x1425b81cb: imul rdi, r12
    rdi = v4424;

    // 0x1425b8205: imul r8, r15
    r8 = v4488;

    // 0x1425b8212: imul rdi, r12
    rdi = v4502;

    // 0x1425b8249: imul r8, r15
    r8 = v4564;

    // 0x1425b8256: imul rdi, r12
    rdi = v4578;

    // 0x1425b8290: imul r8, r15
    r8 = v4640;

    // 0x1425b829d: imul rdi, r12
    rdi = v4654;

    // 0x1425b82c6: mov rdx, rax
    rdx = v4404;

    // 0x1425b82dd: imul r10, r15
    r10 = v4726;

    // 0x1425b8318: imul r8, r12
    r8 = v4779;

    // 0x1425b8331: imul r14, r15
    r14 = v4751;

    // 0x1425b833b: imul rbx, r12
    rbx = v4834;

    // 0x1425b8375: imul r10, r15
    r10 = v4896;

    // 0x1425b8379: mov rbx, r15
    rbx = v4408;

    // 0x1425b8388: imul r8, r12
    r8 = v4912;

    // 0x1425b83ea: imul r8, rbx
    r8 = v5021;

    // 0x1425b83fe: imul rsi, r12
    rsi = v5046;

    // 0x1425b8423: imul r10, rbx
    r10 = v5112;

    // 0x1425b8433: imul rsi, r12
    rsi = v5126;

    // 0x1425b843a: mov rax, qword ptr [rbp - 0x20]
    rax = v4532;

    // 0x1425b8440: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4456;

    // 0x1425b8526: mov r10, r9
    r10 = v3288;

    // 0x1425b8539: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4708;

    // 0x1425b8544: mov r8, qword ptr [rbp - 0x18]
    r8 = v3253;

    // 0x1425b8548: imul rdx, r8
    rdx = v5498;

    // 0x1425b8552: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4294;

    // 0x1425b855c: mov r9, qword ptr [rbp - 0x38]
    r9 = v3377;

    // 0x1425b8560: imul rcx, r9
    rcx = v5514;

    // 0x1425b8582: mov r12, r10
    r12 = v5477;

    // 0x1425b859d: imul rcx, r8
    rcx = v5590;

    // 0x1425b85a1: mov r10, r8
    r10 = v5500;

    // 0x1425b85b0: imul rax, r9
    rax = v5606;

    // 0x1425b85c1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4608;

    // 0x1425b862f: imul rcx, r10
    rcx = v5814;

    // 0x1425b863f: imul rax, r9
    rax = v5828;

    // 0x1425b864d: mov rax, qword ptr [rbp - 0xf0]
    rax = v4684;

    // 0x1425b8657: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4372;

    // 0x1425b8665: mov rdx, rax
    rdx = v5875;

    // 0x1425b86c9: mov r8, rcx
    r8 = v6040;

    // 0x1425b86ef: mov r10, r8
    r10 = v6112;

    // 0x1425b86fc: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5477;

    // 0x1425b8713: mov rbx, r13
    rbx = v5496;

    // 0x1425b871d: mov r13, qword ptr [rbp - 0x18]
    r13 = v3253;

    // 0x1425b8721: imul rcx, r13
    rcx = v6145;

    // 0x1425b8728: imul rax, r9
    rax = v6161;

    // 0x1425b872c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4294;

    // 0x1425b8740: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4864;

    // 0x1425b87de: mov r10, r11
    r10 = v6124;

    // 0x1425b87e5: mov r9, rsi
    r9 = v6435;

    // 0x1425b87ec: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4296;

    // 0x1425b87f3: mov rax, rcx
    rax = v6450;

    // 0x1425b87f6: sub rax, rdi
    rax = t2;

    // 0x1425b87f9: mov r11, rdi
    r11 = v6173;

    // 0x1425b87fc: sub rax, rdx
    rax = t3;

    // 0x1425b8809: add rsi, rax
    rsi = t4;

    // 0x1425b8813: sub r8, rcx
    r8 = t5;

    // 0x1425b882d: add rsi, r8
    rsi = v6474;

    // 0x1425b883d: mov rdi, rbx
    rdi = v6143;

    // 0x1425b8854: add rsi, rdx
    rsi = v6379;

    // 0x1425b8867: imul rcx, r13
    rcx = v6559;

    // 0x1425b8883: sub rax, rdx
    rax = v6622;

    // 0x1425b8896: add rsi, rdx
    rsi = v6648;

    // 0x1425b889e: add rsi, rcx
    rsi = v6656;

    // 0x1425b88ad: mov r14, qword ptr [rbp - 0x10]
    r14 = v2831;

    // 0x1425b88b1: mov r8, r14
    r8 = v6689;

    // 0x1425b88c5: mov rdi, rdx
    rdi = v6714;

    // 0x1425b88d7: add rdi, rax
    rdi = v6727;

    // 0x1425b88e1: mov rcx, r10
    rcx = v6750;

    // 0x1425b88e8: add rcx, rdi
    rcx = v6742;

    // 0x1425b88f8: mov r11, rcx
    r11 = v6763;

    // 0x1425b8925: mov r15, r11
    r15 = v6782;

    // 0x1425b896d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2831;

    // 0x1425b8a0d: mov r11, qword ptr [rbp - 0x10]
    r11 = v2831;

    // 0x1425b8a11: mov rcx, r11
    rcx = v7234;

    // 0x1425b8a14: mov rax, qword ptr [rbp - 0x1e0]
    rax = v2833;

    // 0x1425b8a25: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6508;

    // 0x1425b8a30: add rdx, rax
    rdx = v7238;

    // 0x1425b8a3a: mov rax, rdx
    rax = v7265;

    // 0x1425b8a44: mov rcx, rax
    rcx = v7286;

    // 0x1425b8a60: mov r8, r9
    r8 = v7227;

    // 0x1425b8a67: sub rax, rcx
    rax = v7320;

    // 0x1425b8a6a: mov r12, rcx
    r12 = v7307;

    // 0x1425b8a86: mov r13, r11
    r13 = v7234;

    // 0x1425b8ab3: add r14, rax
    r14 = v7419;

    // 0x1425b8ac8: add rsi, r14
    rsi = v7434;

    // 0x1425b8acd: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4296;

    // 0x1425b8ad8: lea r15d, [rsi + rcx]
    r15 = t6;

    // 0x1425b8adc: mov edx, r15d
    rdx = t6;

    // 0x1425b8adf: sub r15d, eax
    r15 = t6;

    // 0x1425b8af9: mov rax, rcx
    rax = v7474;

    // 0x1425b8afc: mov rdi, rcx
    rdi = v7474;

    // 0x1425b8aff: shr rax, 0x1b
    rax = t7;

    // 0x1425b8b05: mov rbx, rsi
    rbx = v7464;

    // 0x1425b8b1a: lea rax, [r12 + r8]
    rax = v7328;

    // 0x1425b8b1e: add rax, r10
    rax = v7575;

    // 0x1425b8b31: and edx, r8d
    rdx = t8;

    // 0x1425b8b34: and r15d, r8d
    r15 = t9;

    // 0x1425b8b37: mov rax, rdi
    rax = v7533;

    // 0x1425b8b3a: mov r10, rdi
    r10 = v7533;

    // 0x1425b8b3d: shr rax, 0x1c
    rax = t10;

    // 0x1425b8b4b: add ebx, eax
    rbx = t11;

    // 0x1425b8b51: seta dil
    rdi = t12;

    // 0x1425b8b5d: add ebx, edi
    rbx = t13;

    // 0x1425b8b5f: mov edx, ebx
    rdx = t13;

    // 0x1425b8b61: sub ebx, esi
    rbx = t13;

    // 0x1425b8b63: sub ebx, ecx
    rbx = t13;

    // 0x1425b8b65: mov r14d, ebx
    r14 = t13;

    // 0x1425b8b68: shl rbx, 0x1c
    rbx = t14;

    // 0x1425b8b6c: or r15, rbx
    r15 = t15;

    // 0x1425b8b6f: and edx, r8d
    rdx = t16;

    // 0x1425b8b72: and r14d, r8d
    r14 = t17;

    // 0x1425b8b75: mov rbx, r10
    rbx = v7623;

    // 0x1425b8b78: mov r8, r10
    r8 = v7623;

    // 0x1425b8b7b: shr rbx, 0x38
    rbx = t18;

    // 0x1425b8b89: seta r12b
    r12 = t19;

    // 0x1425b8b8d: add eax, edi
    rax = t20;

    // 0x1425b8b94: sete bl
    rbx = t21;

    // 0x1425b8ba0: mov r13, qword ptr [rbp - 0x10]
    r13 = v2831;

    // 0x1425b8ba4: mov r10, r13
    r10 = v7817;

    // 0x1425b8bbf: mov rax, qword ptr [rbp - 0x98]
    rax = v7397;

    // 0x1425b8bcd: mov r10, rax
    r10 = v7861;

    // 0x1425b8bd0: mov rax, qword ptr [rbp - 0xa0]
    rax = v7442;

    // 0x1425b8bde: mov r11, rax
    r11 = v7880;

    // 0x1425b8be1: and dil, bl
    rdi = t22;

    // 0x1425b8be4: or dil, r12b
    rdi = t23;

    // 0x1425b8be7: mov r10, r9
    r10 = v7524;

    // 0x1425b8bf0: mov r12, qword ptr [rbp - 0x100]
    r12 = v7506;

    // 0x1425b8c1a: mov r11, r8
    r11 = v7752;

    // 0x1425b8c1d: shr r11, 0x37
    r11 = t24;

    // 0x1425b8c2a: seta dl
    rdx = t25;

    // 0x1425b8c41: add r10b, byte ptr [rbp - 0x90]
    r10 = t26;

    // 0x1425b8c48: add r10b, al
    r10 = t26;

    // 0x1425b8c4b: add r10b, dil
    r10 = t27;

    // 0x1425b8c4e: sub r10b, cl
    r10 = t27;

    // 0x1425b8c51: movzx eax, r10b
    rax = t28;

    // 0x1425b8c55: shl rax, 0x38
    rax = t29;

    // 0x1425b8c63: and r15, rcx
    r15 = t30;

    // 0x1425b8c66: or r15, rax
    r15 = t31;

    // 0x1425b8c69: sub r15, qword ptr [rbp - 0x38]
    r15 = t32;

    // 0x1425b8c74: sub r15, qword ptr [rbp - 0xb0]
    r15 = v8127;

    // 0x1425b8c7b: sub r15, qword ptr [rbp - 0x120]
    r15 = v8146;

    // 0x1425b8c87: add r15, qword ptr [rbp - 0xc8]
    r15 = v7577;

    // 0x1425b8c9f: mov rsi, r13
    rsi = v7817;

    // 0x1425b8ca2: xor rsi, rax
    rsi = v8185;

    // 0x1425b8ca9: mov rcx, rsi
    rcx = v8196;

    // 0x1425b8cb0: mov rdx, rsi
    rdx = v8196;

    // 0x1425b8cc4: mov r8, r13
    r8 = v7817;

    // 0x1425b8cc7: xor r8, rdi
    r8 = v8225;

    // 0x1425b8cce: mov rcx, r8
    rcx = v8236;

    // 0x1425b8cd5: mov r9, r8
    r9 = v8236;

    // 0x1425b8cdc: shr r9, cl
    r9 = v8251;

    // 0x1425b8d07: mov rdi, r13
    rdi = v7817;

    // 0x1425b8d0a: xor rdi, rsi
    rdi = v8304;

    // 0x1425b8d11: mov rcx, rdi
    rcx = v8315;

    // 0x1425b8d18: mov r8, rdi
    r8 = v8315;

    // 0x1425b8d43: mov r8, r13
    r8 = v7817;

    // 0x1425b8d46: xor r8, rsi
    r8 = v8371;

    // 0x1425b8d4d: mov rcx, r8
    rcx = v8382;

    // 0x1425b8d54: mov r9, r8
    r9 = v8382;

    // 0x1425b8d88: mov r8, r13
    r8 = v7817;

    // 0x1425b8d8b: xor r8, rdi
    r8 = v8454;

    // 0x1425b8d92: mov rcx, r8
    rcx = v8465;

    // 0x1425b8d99: mov r9, r8
    r9 = v8465;

    // 0x1425b8dc4: mov r11, rcx
    r11 = v8526;

    // 0x1425b8dd1: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4335;

    // 0x1425b8dd8: mov rdi, rbx
    rdi = v8537;

    // 0x1425b8ddb: xor rdi, rsi
    rdi = t33;

    // 0x1425b8dde: imul rdi, rsi
    rdi = t34;

    // 0x1425b8de2: mov rcx, rdi
    rcx = v8548;

    // 0x1425b8de5: shr rcx, 0x3c
    rcx = t35;

    // 0x1425b8de9: mov rdx, rdi
    rdx = v8548;

    // 0x1425b8dec: shr rdx, 0x20
    rdx = t36;

    // 0x1425b8df0: shr rdx, cl
    rdx = t37;

    // 0x1425b8dfd: mov r9, rbx
    r9 = v8537;

    // 0x1425b8e00: xor r9, r8
    r9 = t38;

    // 0x1425b8e03: imul r9, r8
    r9 = t39;

    // 0x1425b8e07: mov rcx, r9
    rcx = v8588;

    // 0x1425b8e0a: shr rcx, 0x3c
    rcx = t40;

    // 0x1425b8e0e: mov r10, r9
    r10 = v8588;

    // 0x1425b8e11: shr r10, 0x20
    r10 = t41;

    // 0x1425b8e15: shr r10, cl
    r10 = t42;

    // 0x1425b8e18: xor rdx, rdi
    rdx = t43;

    // 0x1425b8e1b: imul rdx, rsi
    rdx = t44;

    // 0x1425b8e1f: xor r10, r9
    r10 = t45;

    // 0x1425b8e22: imul r10, r8
    r10 = t46;

    // 0x1425b8e26: xor r10, rdx
    r10 = t47;

    // 0x1425b8e33: xor rsi, r10
    rsi = t48;

    // 0x1425b8e40: mov r8, rbx
    r8 = v8537;

    // 0x1425b8e43: xor r8, rdi
    r8 = t49;

    // 0x1425b8e46: imul r8, rdi
    r8 = t50;

    // 0x1425b8e4a: mov rcx, r8
    rcx = v8666;

    // 0x1425b8e4d: shr rcx, 0x3c
    rcx = t51;

    // 0x1425b8e51: mov r9, r8
    r9 = v8666;

    // 0x1425b8e54: shr r9, 0x20
    r9 = t52;

    // 0x1425b8e58: shr r9, cl
    r9 = t53;

    // 0x1425b8e5b: xor r9, r8
    r9 = t54;

    // 0x1425b8e5e: imul r9, rdi
    r9 = t55;

    // 0x1425b8e62: xor r9, rdx
    r9 = t56;

    // 0x1425b8e6f: xor rdi, r9
    rdi = t57;

    // 0x1425b8e72: or rdi, rsi
    rdi = t58;

    // 0x1425b8e7f: mov r9, rbx
    r9 = v8537;

    // 0x1425b8e82: xor r9, rsi
    r9 = t59;

    // 0x1425b8e85: imul r9, rsi
    r9 = t60;

    // 0x1425b8e89: mov rcx, r9
    rcx = v8740;

    // 0x1425b8e8c: shr rcx, 0x3c
    rcx = t61;

    // 0x1425b8e90: mov r8, r9
    r8 = v8740;

    // 0x1425b8e93: shr r8, 0x20
    r8 = t62;

    // 0x1425b8e97: shr r8, cl
    r8 = t63;

    // 0x1425b8e9a: xor r8, r9
    r8 = t64;

    // 0x1425b8e9d: imul r8, rsi
    r8 = t65;

    // 0x1425b8ea1: xor r8, rdx
    r8 = t66;

    // 0x1425b8eae: xor rcx, r8
    rcx = t67;

    // 0x1425b8eb5: mov r14, r11
    r14 = v8533;

    // 0x1425b8ebf: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5477;

    // 0x1425b8ec9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6435;

    // 0x1425b8ee1: sub rsi, rax
    rsi = v8837;

    // 0x1425b8ee8: or rcx, rdi
    rcx = t68;

    // 0x1425b8ef0: sete cl
    rcx = t69;

    // 0x1425b8ef3: or ecx, dword ptr [rbp - 0x70]
    rcx = t70;

    // 0x1425b8efd: add rsi, rax
    rsi = v8796;

    // 0x1425b8f00: mov r9, qword ptr [rbp - 0x58]
    r9 = v3636;

    // 0x1425b8f12: sub rax, rsi
    rax = v8905;

    // 0x1425b8f19: mov r11, qword ptr [rbp - 8]
    r11 = v3317;

    // 0x1425b8f26: mov rdi, r8
    rdi = v8930;

    // 0x1425b8f36: sub rdx, r8
    rdx = v8942;

    // 0x1425b8f5d: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2965;

    // 0x1425b8f64: xor r10, r9
    r10 = v8985;

    // 0x1425b8f6b: mov rcx, r10
    rcx = v8996;

    // 0x1425b8f72: mov r15, r10
    r15 = v8996;

    // 0x1425b8f9e: mov rcx, r15
    rcx = v9061;

    // 0x1425b8fa1: sub rcx, r8
    rcx = v9079;

    // 0x1425b8fa4: sub rcx, rdx
    rcx = v9081;

    // 0x1425b8fbc: sub rdi, r8
    rdi = v8934;

    // 0x1425b8fc9: add r9, rdi
    r9 = v9121;

    // 0x1425b8fd6: mov r11, r13
    r11 = v7817;

    // 0x1425b8fd9: xor r11, rdi
    r11 = v9131;

    // 0x1425b8fe0: mov rcx, r11
    rcx = v9142;

    // 0x1425b8fe7: mov rbx, r11
    rbx = v9142;

    // 0x1425b8fff: sub rbx, rsi
    rbx = v9182;

    // 0x1425b9002: sub rbx, rax
    rbx = v9189;

    // 0x1425b9005: sub rbx, rdx
    rbx = v9197;

    // 0x1425b9008: sub rbx, r10
    rbx = v9205;

    // 0x1425b9013: sub rbx, r9
    rbx = v9213;

    // 0x1425b9023: add rsi, qword ptr [rbp - 0x1d0]
    rsi = v4255;

    // 0x1425b902a: add rsi, rax
    rsi = v9243;

    // 0x1425b902d: add rsi, r8
    rsi = v9251;

    // 0x1425b9030: add rsi, r9
    rsi = v9259;

    // 0x1425b9048: add rax, rcx
    rax = v9277;

    // 0x1425b9052: mov r10, qword ptr [rbp - 0x198]
    r10 = v4348;

    // 0x1425b9059: mov eax, r10d
    rax = t71;

    // 0x1425b905c: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v2846;

    // 0x1425b9063: sub eax, ecx
    rax = t72;

    // 0x1425b9065: mov r11, qword ptr [rbp - 0x188]
    r11 = v6508;

    // 0x1425b9073: mov r8, rcx
    r8 = v9313;

    // 0x1425b9078: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4281;

    // 0x1425b907f: or esi, ecx
    rsi = t73;

    // 0x1425b9081: lea edi, [rcx + rdx*2]
    rdi = t74;

    // 0x1425b9084: sub edi, esi
    rdi = t75;

    // 0x1425b9086: add edx, ecx
    rdx = t76;

    // 0x1425b9088: mov r12, rcx
    r12 = v9336;

    // 0x1425b908b: mov ecx, edx
    rcx = t76;

    // 0x1425b908d: sub edx, esi
    rdx = t77;

    // 0x1425b908f: mov rsi, r8
    rsi = v9332;

    // 0x1425b9099: mov r15d, edx
    r15 = t77;

    // 0x1425b909c: and edx, r13d
    rdx = t78;

    // 0x1425b909f: inc edi
    rdi = t79;

    // 0x1425b90a1: mov r9d, edi
    r9 = t79;

    // 0x1425b90a4: sub edi, edx
    rdi = t80;

    // 0x1425b90b0: mov rax, qword ptr [rbp - 0x78]
    rax = v4097;

    // 0x1425b90b4: add rax, rdx
    rax = t81;

    // 0x1425b90c8: mov r14d, r12d
    r14 = t82;

    // 0x1425b90cb: and r14d, ebx
    r14 = t83;

    // 0x1425b90ce: and ecx, ebx
    rcx = t84;

    // 0x1425b90d0: and r15d, ebx
    r15 = t85;

    // 0x1425b90d3: and r9d, ebx
    r9 = t86;

    // 0x1425b90d6: and edi, ebx
    rdi = t87;

    // 0x1425b90dc: mov r8, r12
    r8 = v9367;

    // 0x1425b90df: shr r8, 0x17
    r8 = t88;

    // 0x1425b90e3: mov edx, r8d
    rdx = t89;

    // 0x1425b90e6: and edx, ebx
    rdx = t90;

    // 0x1425b90eb: mov r12, r10
    r12 = v9308;

    // 0x1425b90ee: shr r12, 0x17
    r12 = t91;

    // 0x1425b90f2: sub r12d, esi
    r12 = t92;

    // 0x1425b90f9: mov rdx, r11
    rdx = v9324;

    // 0x1425b9103: or r10d, r8d
    r10 = t93;

    // 0x1425b910b: seta al
    rax = t94;

    // 0x1425b911a: seta r14b
    r14 = t95;

    // 0x1425b9122: add r11d, eax
    r11 = t96;

    // 0x1425b9125: add r8d, r11d
    r8 = t97;

    // 0x1425b9128: mov eax, r8d
    rax = t97;

    // 0x1425b912b: and eax, ebx
    rax = t98;

    // 0x1425b9133: sub r8d, r10d
    r8 = t99;

    // 0x1425b9136: sub r8d, r14d
    r8 = t100;

    // 0x1425b9139: mov eax, r8d
    rax = t100;

    // 0x1425b913c: and eax, ebx
    rax = t101;

    // 0x1425b914e: seta r15b
    r15 = t102;

    // 0x1425b9162: lea eax, [r8 + r15]
    rax = t103;

    // 0x1425b916d: add eax, ecx
    rax = t104;

    // 0x1425b916f: mov esi, eax
    rsi = t104;

    // 0x1425b9171: and esi, ebx
    rsi = t105;

    // 0x1425b9179: and r8d, ecx
    r8 = t106;

    // 0x1425b9181: seta sil
    rsi = t107;

    // 0x1425b9188: add r8d, esi
    r8 = t108;

    // 0x1425b918b: sub eax, r8d
    rax = t109;

    // 0x1425b918e: and ebx, eax
    rbx = t110;

    // 0x1425b9190: shl rax, 0x17
    rax = t111;

    // 0x1425b9194: or rdi, rax
    rdi = t112;

    // 0x1425b9197: mov rax, qword ptr [rbp - 0x1c8]
    rax = v2846;

    // 0x1425b91a2: mov r9, qword ptr [rbp - 0x198]
    r9 = v4348;

    // 0x1425b91a9: shr r9, 0x2e
    r9 = t113;

    // 0x1425b91ad: sub r9d, eax
    r9 = t114;

    // 0x1425b91b7: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v4281;

    // 0x1425b91be: shr r13, 0x2e
    r13 = t115;

    // 0x1425b91c5: or eax, r13d
    rax = t116;

    // 0x1425b91d0: mov r14d, dword ptr [rbp - 0xb8]
    r14 = t98;

    // 0x1425b91db: seta al
    rax = t117;

    // 0x1425b91e7: sete dl
    rdx = t118;

    // 0x1425b91ea: and edx, dword ptr [rbp - 0xc0]
    rdx = t119;

    // 0x1425b91f0: or edx, eax
    rdx = t120;

    // 0x1425b91fe: sete al
    rax = t121;

    // 0x1425b9201: and eax, r15d
    rax = t122;

    // 0x1425b9207: mov esi, dword ptr [rbp - 0xa8]
    rsi = t105;

    // 0x1425b920f: seta r11b
    r11 = t123;

    // 0x1425b9213: or r11d, eax
    r11 = t124;

    // 0x1425b921c: seta al
    rax = t125;

    // 0x1425b921f: mov r15d, dword ptr [rbp - 0x58]
    r15 = t126;

    // 0x1425b9223: add r10d, r15d
    r10 = t127;

    // 0x1425b9226: neg r10d
    r10 = t128;

    // 0x1425b9232: sete cl
    rcx = t129;

    // 0x1425b9235: and ecx, r15d
    rcx = t130;

    // 0x1425b9238: or ecx, eax
    rcx = t131;

    // 0x1425b923e: seta al
    rax = t132;

    // 0x1425b9246: sete bl
    rbx = t133;

    // 0x1425b9249: and ebx, dword ptr [rbp - 0x28]
    rbx = t134;

    // 0x1425b924c: or ebx, eax
    rbx = t135;

    // 0x1425b924e: add ecx, dword ptr [rbp - 0xb0]
    rcx = t136;

    // 0x1425b9254: add ecx, ebx
    rcx = t137;

    // 0x1425b9256: add r9d, r13d
    r9 = t138;

    // 0x1425b9259: add r9d, edx
    r9 = t139;

    // 0x1425b925c: add r9d, r11d
    r9 = t140;

    // 0x1425b925f: sub r9d, ecx
    r9 = t141;

    // 0x1425b926c: and rax, rdi
    rax = t142;

    // 0x1425b9279: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5477;

    // 0x1425b9283: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4076;

    // 0x1425b928a: mov r14, qword ptr [rbp - 0x18]
    r14 = v9443;

    // 0x1425b928e: sub rcx, r14
    rcx = v10219;

    // 0x1425b9291: add rcx, rax
    rcx = t143;

    // 0x1425b929e: add rcx, rax
    rcx = t144;

    // 0x1425b92a1: shl r9, 0x2e
    r9 = t145;

    // 0x1425b92a5: add rcx, r9
    rcx = t146;

    // 0x1425b92a8: mov r8, qword ptr [rbp - 0x128]
    r8 = v8819;

    // 0x1425b92b3: mov r10, qword ptr [rbp - 0x70]
    r10 = v8870;

    // 0x1425b92b7: mov rax, r10
    rax = v10278;

    // 0x1425b92ba: mov r9, qword ptr [rbp - 0x120]
    r9 = v8952;

    // 0x1425b92c1: or rax, r9
    rax = v10282;

    // 0x1425b92c4: mov rbx, qword ptr [rbp - 0x118]
    rbx = v9032;

    // 0x1425b92cb: or rax, rbx
    rax = v10291;

    // 0x1425b92ce: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9424;

    // 0x1425b92d2: sub rdi, r14
    rdi = v10300;

    // 0x1425b92d5: sub rdi, rcx
    rdi = v10302;

    // 0x1425b92dc: sub rdx, r14
    rdx = v10221;

    // 0x1425b92df: sub rdx, rcx
    rdx = v10322;

    // 0x1425b92e2: sub rdx, rdi
    rdx = v10330;

    // 0x1425b92f2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4026;

    // 0x1425b92fd: add rdx, r14
    rdx = v10358;

    // 0x1425b9300: add rdx, rcx
    rdx = v10366;

    // 0x1425b9303: add rdx, rdi
    rdx = v10374;

    // 0x1425b9313: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4004;

    // 0x1425b931a: mov rdi, rcx
    rdi = v10400;

    // 0x1425b931d: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4116;

    // 0x1425b9324: or rdi, rdx
    rdi = v10404;

    // 0x1425b9332: add r14, rax
    r14 = v10392;

    // 0x1425b9349: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4268;

    // 0x1425b9350: sub rdi, r12
    rdi = t147;

    // 0x1425b9359: or rax, rcx
    rax = v10400;

    // 0x1425b9363: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6403;

    // 0x1425b936a: or rcx, rdx
    rcx = v10503;

    // 0x1425b936d: or rcx, r9
    rcx = v10505;

    // 0x1425b9370: or rcx, rax
    rcx = v10512;

    // 0x1425b9373: or rcx, r10
    rcx = v10519;

    // 0x1425b9376: or rcx, rbx
    rcx = v10526;

    // 0x1425b9380: mov rax, rdi
    rax = v10468;

    // 0x1425b9383: imul rax, rcx
    rax = v10551;

    // 0x1425b9387: add rax, r12
    rax = t148;

    // 0x1425b93a7: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x1425b93ab: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7227;

    // 0x1425b93ba: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7286;

    // 0x1425b93be: sub rcx, rax
    rcx = v10609;

    // 0x1425b93c5: lea rsi, [rax + rdx]
    rsi = v10595;

    // 0x1425b93c9: add rsi, rcx
    rsi = v10623;

    // 0x1425b93d3: add rcx, rax
    rcx = v10605;

    // 0x1425b93da: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4372;

    // 0x1425b93e1: mov rax, qword ptr [rbp - 0xe0]
    rax = v4864;

    // 0x1425b93f3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4817;

    // 0x1425b93f9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4532;

    // 0x1425b9408: mov r15, rsi
    r15 = v10677;

    // 0x1425b941a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4608;

    // 0x1425b943f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4456;

    // 0x1425b945b: mov rdi, r9
    rdi = v10811;

    // 0x1425b9494: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4684;

    // 0x1425b94ae: mov rdx, r12
    rdx = v10985;

    // 0x1425b94d7: mov r9, rcx
    r9 = v11067;

    // 0x1425b94da: mov r14, qword ptr [rbp - 0x38]
    r14 = v7227;

    // 0x1425b94de: add r14, qword ptr [rbp - 0x80]
    r14 = v11077;

    // 0x1425b94e6: mov rax, qword ptr [rbp - 0x78]
    rax = v10578;

    // 0x1425b9508: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4532;

    // 0x1425b9526: mov r13, qword ptr [rbp - 8]
    r13 = v10766;

    // 0x1425b9534: mov r13, qword ptr [rbp - 0x48]
    r13 = v10845;

    // 0x1425b9542: mov r13, qword ptr [rbp - 0x28]
    r13 = v10906;

    // 0x1425b9553: mov r13, qword ptr [rbp - 0x68]
    r13 = v10957;

    // 0x1425b9593: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4372;

    // 0x1425b95b3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4608;

    // 0x1425b95c4: mov rax, qword ptr [rbp - 0xe0]
    rax = v4864;

    // 0x1425b95e4: mov rdi, rcx
    rdi = v11501;

    // 0x1425b95e7: mov r10, qword ptr [rbp - 0x60]
    r10 = v4817;

    // 0x1425b9602: mov r14, qword ptr [rbp - 0x30]
    r14 = v10683;

    // 0x1425b960c: mov r9, qword ptr [rbp - 8]
    r9 = v11189;

    // 0x1425b9639: mov r11, qword ptr [rbp - 0x48]
    r11 = v11221;

    // 0x1425b964e: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5634;

    // 0x1425b9655: mov r15, qword ptr [rbp - 0x160]
    r15 = v5777;

    // 0x1425b9660: mov rsi, r8
    rsi = v11399;

    // 0x1425b9678: mov rbx, rdi
    rbx = v11508;

    // 0x1425b9686: mov r10, r14
    r10 = v11562;

    // 0x1425b968d: mov rdi, rax
    rdi = v11612;

    // 0x1425b96b8: mov r14, qword ptr [rbp - 0x28]
    r14 = v11253;

    // 0x1425b96dc: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6059;

    // 0x1425b96e3: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6276;

    // 0x1425b96f8: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4456;

    // 0x1425b9703: mov rax, r11
    rax = v11647;

    // 0x1425b9709: mov r15, qword ptr [rbp - 0xa0]
    r15 = v11403;

    // 0x1425b9721: mov r11, rdi
    r11 = v11738;

    // 0x1425b975a: mov r13, qword ptr [rbp - 0x68]
    r13 = v11285;

    // 0x1425b9785: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5856;

    // 0x1425b9796: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11512;

    // 0x1425b979c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11483;

    // 0x1425b97b7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4864;

    // 0x1425b97cc: mov r11, qword ptr [rbp - 8]
    r11 = v11844;

    // 0x1425b9811: mov r14, qword ptr [rbp - 0x140]
    r14 = v11331;

    // 0x1425b9825: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11463;

    // 0x1425b982c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11816;

    // 0x1425b983d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4608;

    // 0x1425b984b: mov r8, qword ptr [rbp - 0x48]
    r8 = v12055;

    // 0x1425b986a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11443;

    // 0x1425b9871: mov r10, qword ptr [rbp - 0xd8]
    r10 = v12027;

    // 0x1425b98a0: mov rax, qword ptr [rbp - 0x110]
    rax = v11423;

    // 0x1425b98da: mov r8, rcx
    r8 = v12522;

    // 0x1425b98e6: mov r15, qword ptr [rbp - 0x148]
    r15 = v11349;

    // 0x1425b98fc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4684;

    // 0x1425b9943: mov r9, qword ptr [rbp - 0x58]
    r9 = v11381;

    // 0x1425b994e: mov rax, qword ptr [rbp - 0x180]
    rax = v6258;

    // 0x1425b9955: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6359;

    // 0x1425b9963: mov rcx, r15
    rcx = v12544;

    // 0x1425b99aa: mov rdx, qword ptr [rbp - 0x210]
    rdx = v11701;

    // 0x1425b99c1: mov r13, qword ptr [rbp - 0x250]
    r13 = v6191;

    // 0x1425b99d6: mov r8, qword ptr [rbp - 0x18]
    r8 = v11547;

    // 0x1425b99ea: mov rax, qword ptr [rbp - 0xa0]
    rax = v11403;

    // 0x1425b9a20: mov r13, qword ptr [rbp - 0x248]
    r13 = v6668;

    // 0x1425b9a27: mov r15, qword ptr [rbp - 0x228]
    r15 = v8166;

    // 0x1425b9a3a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11738;

    // 0x1425b9a4e: mov r15, qword ptr [rbp - 0x208]
    r15 = v11657;

    // 0x1425b9a89: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11463;

    // 0x1425b9a90: mov rax, qword ptr [rbp - 0xd0]
    rax = v11816;

    // 0x1425b9ac9: mov rax, qword ptr [rbp - 8]
    rax = v11844;

    // 0x1425b9ad7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11443;

    // 0x1425b9ade: mov rax, qword ptr [rbp - 0xd8]
    rax = v12027;

    // 0x1425b9b15: mov r15, qword ptr [rbp - 0x48]
    r15 = v12055;

    // 0x1425b9b2c: mov rax, qword ptr [rbp - 0x28]
    rax = v12262;

    // 0x1425b9b42: mov r13, rax
    r13 = v13282;

    // 0x1425b9b7f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v12522;

    // 0x1425b9bbb: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v2673;

    // 0x1425b9bc2: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9289;

    // 0x1425b9bcd: mov rdi, qword ptr [rbp - 0x218]
    rdi = v10428;

    // 0x1425b9bd9: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v10557;

    // 0x1425b9c15: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12801;

    // 0x1425b9c2c: or rdi, rax
    rdi = v13566;

    // 0x1425b9c3d: mov rcx, qword ptr [rbp - 0x290]
    rcx = v2876;

    // 0x1425b9c44: imul rcx, qword ptr [rbp - 0x240]
    rcx = v7240;

    // 0x1425b9c53: mov rdx, rcx
    rdx = v13625;

    // 0x1425b9c64: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11079;

    // 0x1425b9c68: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11108;

    // 0x1425b9c6c: add rdx, rsi
    rdx = v13641;

    // 0x1425b9c75: mov rdx, qword ptr [rbp - 0x238]
    rdx = v8127;

    // 0x1425b9c7c: sub rdx, qword ptr [rbp - 0x80]
    rdx = v13669;

    // 0x1425b9c80: sub rdx, rsi
    rdx = v13671;

    // 0x1425b9c83: mov r15, qword ptr [rbp - 0x120]
    r15 = v8952;

    // 0x1425b9c8e: sub rcx, rax
    rcx = v13661;

    // 0x1425b9c91: mov r14, qword ptr [rbp - 0x118]
    r14 = v9032;

    // 0x1425b9c9c: sub rdx, rcx
    rdx = v13679;

    // 0x1425b9c9f: sub rdx, rax
    rdx = v13707;

    // 0x1425b9ca2: add rax, qword ptr [rbp - 0xb8]
    rax = v10625;

    // 0x1425b9ca9: add rax, rcx
    rax = v13723;

    // 0x1425b9cb4: add rax, rdx
    rax = v13731;

    // 0x1425b9cbf: mov rax, qword ptr [rbp - 0x270]
    rax = v4240;

    // 0x1425b9cce: mov rcx, qword ptr [rbp - 0x268]
    rcx = v4309;

    // 0x1425b9ce9: mov rcx, qword ptr [rbp - 0x220]
    rcx = v10485;

    // 0x1425b9cf0: or rcx, qword ptr [rbp - 0x280]
    rcx = v4129;

    // 0x1425b9cf7: or rcx, r14
    rcx = v13797;

    // 0x1425b9cfa: imul rcx, rax
    rcx = v13787;

    // 0x1425b9d0d: mov rax, qword ptr [rbp - 0x278]
    rax = v4322;

    // 0x1425b9d14: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4296;

    // 0x1425b9d1b: sub rax, rcx
    rax = t149;

    // 0x1425b9d1e: imul rax, qword ptr [rbp - 0x190]
    rax = v13838;

    // 0x1425b9d26: add rax, rcx
    rax = t150;

    // 0x1425b9d31: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4348;

    // 0x1425b9d38: mov r8, rcx
    r8 = v13869;

    // 0x1425b9d3b: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v2846;

    // 0x1425b9d42: sub rcx, rdi
    rcx = t151;

    // 0x1425b9d4d: mov rax, rcx
    rax = v13883;

    // 0x1425b9d50: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v4281;

    // 0x1425b9d57: sub r8, r9
    r8 = t152;

    // 0x1425b9d64: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8533;

    // 0x1425b9d81: add r9, rsi
    r9 = v13889;

    // 0x1425b9d84: sub rdi, r9
    rdi = t153;

    // 0x1425b9d87: add rdi, rax
    rdi = v13925;

    // 0x1425b9d8a: mov r11, qword ptr [rbp - 0x128]
    r11 = v8819;

    // 0x1425b9d95: add r9, rdi
    r9 = v13917;

    // 0x1425b9d98: mov rax, r9
    rax = v13947;

    // 0x1425b9d9b: add rdi, rsi
    rdi = v13913;

    // 0x1425b9d9e: sub r8, rdi
    r8 = v13891;

    // 0x1425b9db2: mov rsi, qword ptr [rbp - 0x288]
    rsi = v4057;

    // 0x1425b9db9: mov r10, rsi
    r10 = v13982;

    // 0x1425b9dbc: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v4255;

    // 0x1425b9ddd: add rsi, rdx
    rsi = v14006;

    // 0x1425b9df8: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8870;

    // 0x1425b9e04: sub rdx, rsi
    rdx = v13909;

    // 0x1425b9e11: add r13, rdx
    r13 = v14067;

    // 0x1425b9e1c: add rax, rbx
    rax = v13955;

    // 0x1425b9e1f: sub r8, rbx
    r8 = v13965;

    // 0x1425b9e2c: sub rbx, rax
    rbx = t154;

    // 0x1425b9e33: add rax, rbx
    rax = v14085;

    // 0x1425b9e36: sub r8, rbx
    r8 = v14093;

    // 0x1425b9e39: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10406;

    // 0x1425b9e40: mov rsi, r14
    rsi = v13701;

    // 0x1425b9e43: or rbx, r14
    rbx = v13701;

    // 0x1425b9e4a: add r8, rax
    r8 = v14115;

    // 0x1425b9e4d: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v2673;

    // 0x1425b9e5e: sub r10, r11
    r10 = v14167;

    // 0x1425b9e79: sub r10, rax
    r10 = v14193;

    // 0x1425b9e89: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v4044;

    // 0x1425b9e93: add r9, r11
    r9 = v14225;

    // 0x1425b9e96: add r9, rax
    r9 = v14233;

    // 0x1425b9eaa: add rax, rbx
    rax = v14251;

    // 0x1425b9eb4: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v4255;

    // 0x1425b9ebb: mov r11, r10
    r11 = v14223;

    // 0x1425b9ece: add r9, rdi
    r9 = v14296;

    // 0x1425b9efd: sub rdx, r13
    rdx = v14059;

    // 0x1425b9f0a: add rax, rdx
    rax = v14365;

    // 0x1425b9f11: sub rdx, rax
    rdx = v14357;

    // 0x1425b9f1e: add r8, rdx
    r8 = v14387;

    // 0x1425b9f25: sub rdx, r8
    rdx = v14379;

    // 0x1425b9f32: add r9, rdx
    r9 = v14409;

    // 0x1425b9f3d: sub rdx, r9
    rdx = v14401;

    // 0x1425b9f4a: add r10, rdx
    r10 = v14431;

    // 0x1425b9f55: add rcx, r11
    rcx = v14284;

    // 0x1425b9f58: add rcx, qword ptr [rbp - 0x20]
    rcx = v14445;

    // 0x1425b9f5c: add rcx, r13
    rcx = v14453;

    // 0x1425b9f5f: add rcx, rax
    rcx = v14461;

    // 0x1425b9f62: add rcx, r8
    rcx = v14469;

    // 0x1425b9f65: add rcx, r9
    rcx = v14477;

    // 0x1425b9f68: add rcx, r10
    rcx = v14485;

    // 0x1425b9f7f: mov r12, r14
    r12 = v14154;

    // 0x1425b9f89: pop rbp
    rbp = v2057;

    // 0x140459e83: mov rsp, r12
    rsp = v14519;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13447;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13460;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13743;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13762;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13815;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13850;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14146;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140459e93: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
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
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x1403c950c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425ad782: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425ad790: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1425ad7a2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1425ad7b4: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1425ad7c9: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1425b7c55: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425b7c70: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0xf;
    *(uint8_t*)0x7fff001fec56 = 0xe5;
    *(uint8_t*)0x7fff001fec55 = 0x9a;
    *(uint8_t*)0x7fff001fec54 = 0x89;
    *(uint8_t*)0x7fff001fec53 = 0x1c;
    *(uint8_t*)0x7fff001fec52 = 0x6f;
    *(uint8_t*)0x7fff001fec51 = 0xa2;
    *(uint64_t*)0x7fff001fec50 = v2833;

    // 0x1425b7c7f: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xca;
    *(uint8_t*)0x7fff001fec6e = 0x95;
    *(uint8_t*)0x7fff001fec6d = 0xac;
    *(uint8_t*)0x7fff001fec6c = 0x2c;
    *(uint8_t*)0x7fff001fec6b = 0xac;
    *(uint8_t*)0x7fff001fec6a = 0xca;
    *(uint8_t*)0x7fff001fec69 = 0x53;
    *(uint64_t*)0x7fff001fec68 = v2846;

    // 0x1425b7c91: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v2876;

    // 0x1425b7d26: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v2965;

    // 0x1425b7d6c: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3021;

    // 0x1425b7d85: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3151;

    // 0x1425b7dc8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3231;

    // 0x1425b7dd6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3253;

    // 0x1425b7df8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1922173bb72bbc24;

    // 0x1425b7e0b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb1fc268c08d547ca;

    // 0x1425b7e11: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3317;

    // 0x1425b7e22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb1fc268c08d547c9;

    // 0x1425b7e3f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3377;

    // 0x1425b7ed7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3558;

    // 0x1425b7f17: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3636;

    // 0x1425b7f35: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3674;

    // 0x1425b7fa4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1425b7fd7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3792;

    // 0x1425b8027: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3298;

    // 0x1425b8040: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4004;

    // 0x1425b8054: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4026;

    // 0x1425b8060: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x40;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x3d;
    *(uint64_t*)0x7fff001fec40 = v4044;

    // 0x1425b806a: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0xff;
    *(uint8_t*)0x7fff001febae = 0xff;
    *(uint8_t*)0x7fff001febad = 0xff;
    *(uint8_t*)0x7fff001febac = 0xfe;
    *(uint8_t*)0x7fff001febab = 0xbf;
    *(uint8_t*)0x7fff001febaa = 0xff;
    *(uint8_t*)0x7fff001feba9 = 0xc2;
    *(uint64_t*)0x7fff001feba8 = v4057;

    // 0x1425b8074: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4076;

    // 0x1425b8080: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t239;
    *(uint8_t*)0x7fff001fedbe = t240;
    *(uint8_t*)0x7fff001fedbd = t241;
    *(uint8_t*)0x7fff001fedbc = t242;
    *(uint8_t*)0x7fff001fedbb = t243;
    *(uint8_t*)0x7fff001fedba = t244;
    *(uint8_t*)0x7fff001fedb9 = t245;
    *(uint64_t*)0x7fff001fedb8 = v4097;

    // 0x1425b8087: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4116;

    // 0x1425b8091: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v4129;

    // 0x1425b80de: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x1425b80ee: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t246;
    *(uint8_t*)0x7fff001febc6 = t247;
    *(uint8_t*)0x7fff001febc5 = t248;
    *(uint8_t*)0x7fff001febc4 = t249;
    *(uint8_t*)0x7fff001febc3 = t250;
    *(uint8_t*)0x7fff001febc2 = t251;
    *(uint8_t*)0x7fff001febc1 = t252;
    *(uint64_t*)0x7fff001febc0 = v4240;

    // 0x1425b80f9: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x53;
    *(uint8_t*)0x7fff001fec66 = 0x94;
    *(uint8_t*)0x7fff001fec65 = 0xe4;
    *(uint8_t*)0x7fff001fec64 = 0xce;
    *(uint8_t*)0x7fff001fec63 = 0xf3;
    *(uint8_t*)0x7fff001fec62 = 0x20;
    *(uint8_t*)0x7fff001fec61 = 0x98;
    *(uint64_t*)0x7fff001fec60 = v4255;

    // 0x1425b8105: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t253;
    *(uint8_t*)0x7fff001fec86 = t254;
    *(uint8_t*)0x7fff001fec85 = t255;
    *(uint8_t*)0x7fff001fec84 = t256;
    *(uint8_t*)0x7fff001fec83 = t257;
    *(uint8_t*)0x7fff001fec82 = t258;
    *(uint8_t*)0x7fff001fec81 = t259;
    *(uint64_t*)0x7fff001fec80 = v4268;

    // 0x1425b8111: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t260;
    *(uint8_t*)0x7fff001fec8e = t261;
    *(uint8_t*)0x7fff001fec8d = t262;
    *(uint8_t*)0x7fff001fec8c = t263;
    *(uint8_t*)0x7fff001fec8b = t264;
    *(uint8_t*)0x7fff001fec8a = t265;
    *(uint8_t*)0x7fff001fec89 = t266;
    *(uint64_t*)0x7fff001fec88 = v4281;

    // 0x1425b8128: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t267;
    *(uint8_t*)0x7fff001fec96 = t268;
    *(uint8_t*)0x7fff001fec95 = t269;
    *(uint8_t*)0x7fff001fec94 = t270;
    *(uint8_t*)0x7fff001fec93 = t271;
    *(uint8_t*)0x7fff001fec92 = t272;
    *(uint8_t*)0x7fff001fec91 = t273;
    *(uint64_t*)0x7fff001fec90 = v4296;

    // 0x1425b8137: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v4309;

    // 0x1425b8146: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t274;
    *(uint8_t*)0x7fff001febbe = t275;
    *(uint8_t*)0x7fff001febbd = t276;
    *(uint8_t*)0x7fff001febbc = t277;
    *(uint8_t*)0x7fff001febbb = t278;
    *(uint8_t*)0x7fff001febba = t279;
    *(uint8_t*)0x7fff001febb9 = t280;
    *(uint64_t*)0x7fff001febb8 = v4322;

    // 0x1425b8155: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t281;
    *(uint8_t*)0x7fff001fed0e = t282;
    *(uint8_t*)0x7fff001fed0d = t283;
    *(uint8_t*)0x7fff001fed0c = t284;
    *(uint8_t*)0x7fff001fed0b = t285;
    *(uint8_t*)0x7fff001fed0a = t286;
    *(uint8_t*)0x7fff001fed09 = t287;
    *(uint64_t*)0x7fff001fed08 = v4335;

    // 0x1425b8164: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t288;
    *(uint8_t*)0x7fff001fec9e = t289;
    *(uint8_t*)0x7fff001fec9d = t290;
    *(uint8_t*)0x7fff001fec9c = t291;
    *(uint8_t*)0x7fff001fec9b = t292;
    *(uint8_t*)0x7fff001fec9a = t293;
    *(uint8_t*)0x7fff001fec99 = t294;
    *(uint64_t*)0x7fff001fec98 = v4348;

    // 0x1425b8183: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4372;

    // 0x1425b81e0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4456;

    // 0x1425b8227: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4532;

    // 0x1425b826b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4608;

    // 0x1425b82b2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4684;

    // 0x1425b832d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4817;

    // 0x1425b8350: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4864;

    // 0x1425b839c: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0xdc;
    *(uint8_t*)0x7fff001febde = 0xd7;
    *(uint8_t*)0x7fff001febdd = 0x32;
    *(uint8_t*)0x7fff001febdc = 0x93;
    *(uint8_t*)0x7fff001febdb = 0x11;
    *(uint8_t*)0x7fff001febda = 0x89;
    *(uint8_t*)0x7fff001febd9 = 0x68;
    *(uint64_t*)0x7fff001febd8 = v4950;

    // 0x1425b83b0: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0xbd;
    *(uint8_t*)0x7fff001febd6 = 0x43;
    *(uint8_t*)0x7fff001febd5 = 0x9b;
    *(uint8_t*)0x7fff001febd4 = 0x6f;
    *(uint8_t*)0x7fff001febd3 = 0x91;
    *(uint8_t*)0x7fff001febd2 = 0x6f;
    *(uint8_t*)0x7fff001febd1 = 0x5b;
    *(uint64_t*)0x7fff001febd0 = v4970;

    // 0x1425b83c1: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec37 = 0xbd;
    *(uint8_t*)0x7fff001fec36 = 0x43;
    *(uint8_t*)0x7fff001fec35 = 0x9b;
    *(uint8_t*)0x7fff001fec34 = 0x6f;
    *(uint64_t*)0x7fff001fec30 = v4970;

    // 0x1425b83e3: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4708;

    // 0x1425b83f7: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v4294;

    // 0x1425b8450: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1425b84b5: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b84c4: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b84e2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b84f7: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8585: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x13;
    *(uint8_t*)0x7fff001fed3e = 0x6b;
    *(uint8_t*)0x7fff001fed3d = 0x6f;
    *(uint8_t*)0x7fff001fed3c = 0xae;
    *(uint8_t*)0x7fff001fed3b = 0x61;
    *(uint8_t*)0x7fff001fed3a = 0x57;
    *(uint8_t*)0x7fff001fed39 = 0x19;
    *(uint64_t*)0x7fff001fed38 = v5477;

    // 0x1425b85b7: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v5634;

    // 0x1425b85f3: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b85fa: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x140a86;

    // 0x1425b860a: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v5777;

    // 0x1425b8646: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xef;
    *(uint8_t*)0x7fff001fecc6 = 0x10;
    *(uint8_t*)0x7fff001fecc5 = 0x87;
    *(uint8_t*)0x7fff001fecc4 = 0xe0;
    *(uint64_t*)0x7fff001fecc0 = v5856;

    // 0x1425b86ae: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b86b6: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b86d3: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6059;

    // 0x1425b86dc: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b86e1: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xa81f6;

    // 0x1425b8739: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x8e;
    *(uint8_t*)0x7fff001febe6 = 0x21;
    *(uint8_t*)0x7fff001febe5 = 0x78;
    *(uint8_t*)0x7fff001febe4 = 0xc8;
    *(uint8_t*)0x7fff001febe3 = 0x5;
    *(uint8_t*)0x7fff001febe2 = 0x92;
    *(uint8_t*)0x7fff001febe1 = 0x63;
    *(uint64_t*)0x7fff001febe0 = v6191;

    // 0x1425b876c: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6258;

    // 0x1425b8777: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6276;

    // 0x1425b878f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8796: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b87a1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6359;

    // 0x1425b87c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd793c1a168931a73;

    // 0x1425b87c8: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v6403;

    // 0x1425b87db: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd793c1a168931a74;

    // 0x1425b87e8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6435;

    // 0x1425b881c: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1c81906;

    // 0x1425b8822: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6508;

    // 0x1425b88a1: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0xe2;
    *(uint8_t*)0x7fff001febee = 0x9f;
    *(uint8_t*)0x7fff001febed = 0xb9;
    *(uint8_t*)0x7fff001febec = 0x71;
    *(uint8_t*)0x7fff001febeb = 0x13;
    *(uint8_t*)0x7fff001febea = 0x1c;
    *(uint8_t*)0x7fff001febe9 = 0x7a;
    *(uint64_t*)0x7fff001febe8 = v6668;

    // 0x1425b88d3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6727;

    // 0x1425b8939: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8942: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b899a: cmp qword ptr [rbp - 0x38], rdi
    *(bytes<0>*)<sym> = v6727;

    // 0x1425b89a2: cmp r11, rdi
    *(bytes<0>*)<sym> = v6782;

    // 0x1425b89af: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b89b7: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b89d1: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b89de: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8a1e: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0xf0;
    *(uint8_t*)0x7fff001febf6 = 0x1a;
    *(uint8_t*)0x7fff001febf5 = 0x65;
    *(uint8_t*)0x7fff001febf4 = 0x76;
    *(uint8_t*)0x7fff001febf3 = 0xe3;
    *(uint8_t*)0x7fff001febf2 = 0x90;
    *(uint8_t*)0x7fff001febf1 = 0x5d;
    *(uint64_t*)0x7fff001febf0 = v7240;

    // 0x1425b8a33: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v7265;

    // 0x1425b8a40: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7286;

    // 0x1425b8a63: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7227;

    // 0x1425b8a6d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7307;

    // 0x1425b8a9a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7397;

    // 0x1425b8aac: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7419;

    // 0x1425b8abd: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7442;

    // 0x1425b8ad8: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t295;

    // 0x1425b8aef: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7506;

    // 0x1425b8b13: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7560;

    // 0x1425b8b21: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7577;

    // 0x1425b8b31: and edx, r8d
    *(bytes<0>*)<sym> = t296;

    // 0x1425b8b34: and r15d, r8d
    *(bytes<0>*)<sym> = t296;

    // 0x1425b8b4b: add ebx, eax
    *(bytes<0>*)<sym> = t297;

    // 0x1425b8b4f: cmp ecx, edx
    *(bytes<0>*)<sym> = t298;

    // 0x1425b8b57: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8b5d: add ebx, edi
    *(bytes<0>*)<sym> = t299;

    // 0x1425b8b6f: and edx, r8d
    *(bytes<0>*)<sym> = t300;

    // 0x1425b8b72: and r14d, r8d
    *(bytes<0>*)<sym> = t300;

    // 0x1425b8b7f: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v7754;

    // 0x1425b8b86: cmp r12d, edx
    *(bytes<0>*)<sym> = t308;

    // 0x1425b8b8d: add eax, edi
    *(bytes<0>*)<sym> = t309;

    // 0x1425b8b8f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t310;

    // 0x1425b8bf7: cmp qword ptr [rbp - 0xa8], r12
    *(bytes<0>*)<sym> = v7419;

    // 0x1425b8c06: cmp r12, r9
    *(bytes<0>*)<sym> = v7920;

    // 0x1425b8c27: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8c31: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b8c51: movzx eax, r10b
    *(bytes<0>*)<sym> = t311;
    *(bytes<0>*)<sym> = t312;

    // 0x1425b8c6d: mov qword ptr [rbp - 0x238], r15
    *(uint8_t*)0x7fff001febff = t313;
    *(uint8_t*)0x7fff001febfe = t314;
    *(uint8_t*)0x7fff001febfd = t315;
    *(uint8_t*)0x7fff001febfc = t316;
    *(uint8_t*)0x7fff001febfb = t317;
    *(uint8_t*)0x7fff001febfa = t318;
    *(uint8_t*)0x7fff001febf9 = t319;
    *(uint64_t*)0x7fff001febf8 = v8127;

    // 0x1425b8c8e: mov qword ptr [rbp - 0x228], r15
    *(uint8_t*)0x7fff001fec0f = 0x46;
    *(uint8_t*)0x7fff001fec0e = 0x50;
    *(uint8_t*)0x7fff001fec0d = 0x54;
    *(uint8_t*)0x7fff001fec0c = 0x5b;
    *(uint8_t*)0x7fff001fec0b = 0x62;
    *(uint8_t*)0x7fff001fec0a = 0x92;
    *(uint8_t*)0x7fff001fec09 = 0x1b;
    *(uint64_t*)0x7fff001fec08 = v8166;

    // 0x1425b8db7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa3aa36a396f2a947;

    // 0x1425b8eb8: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8533;

    // 0x1425b8ed0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8819;

    // 0x1425b8ef3: or ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t320;

    // 0x1425b8ef9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8870;

    // 0x1425b8f3c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8952;

    // 0x1425b8f82: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9032;

    // 0x1425b8f97: mov qword ptr [rbp - 0x230], r15
    *(uint8_t*)0x7fff001fec07 = 0x72;
    *(uint8_t*)0x7fff001fec06 = 0x5a;
    *(uint8_t*)0x7fff001fec05 = 0xce;
    *(uint8_t*)0x7fff001fec04 = 0x93;
    *(uint8_t*)0x7fff001fec03 = 0x34;
    *(uint8_t*)0x7fff001fec02 = 0x8e;
    *(uint8_t*)0x7fff001fec01 = 0x8f;
    *(uint64_t*)0x7fff001fec00 = v9061;

    // 0x1425b904b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x4b;
    *(uint8_t*)0x7fff001fed06 = 0x13;
    *(uint8_t*)0x7fff001fed05 = 0x93;
    *(uint8_t*)0x7fff001fed04 = 0x5b;
    *(uint8_t*)0x7fff001fed03 = 0x9a;
    *(uint8_t*)0x7fff001fed02 = 0x9a;
    *(uint8_t*)0x7fff001fed01 = 0xc;
    *(uint64_t*)0x7fff001fed00 = v9289;

    // 0x1425b9059: mov eax, r10d
    *(bytes<0>*)<sym> = t321;

    // 0x1425b9063: sub eax, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x1425b907f: or esi, ecx
    *(bytes<0>*)<sym> = t323;

    // 0x1425b9081: lea edi, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t324;

    // 0x1425b9084: sub edi, esi
    *(bytes<0>*)<sym> = t325;

    // 0x1425b9086: add edx, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x1425b908d: sub edx, esi
    *(bytes<0>*)<sym> = t327;

    // 0x1425b909c: and edx, r13d
    *(bytes<0>*)<sym> = t328;

    // 0x1425b909f: inc edi
    *(bytes<0>*)<sym> = t329;

    // 0x1425b90a4: sub edi, edx
    *(bytes<0>*)<sym> = t330;

    // 0x1425b90b7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t331;
    *(uint8_t*)0x7fff001fedbe = t332;
    *(uint8_t*)0x7fff001fedbd = t333;
    *(uint8_t*)0x7fff001fedbc = t334;
    *(uint8_t*)0x7fff001fedbb = t335;
    *(uint8_t*)0x7fff001fedba = t336;
    *(uint8_t*)0x7fff001fedb9 = t337;
    *(uint64_t*)0x7fff001fedb8 = v9424;

    // 0x1425b90bf: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9443;

    // 0x1425b90c8: mov r14d, r12d
    *(bytes<0>*)<sym> = t338;

    // 0x1425b90cb: and r14d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x1425b90ce: and ecx, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x1425b90d0: and r15d, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x1425b90d3: and r9d, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x1425b90d6: and edi, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x1425b90e3: mov edx, r8d
    *(bytes<0>*)<sym> = t344;

    // 0x1425b90e6: and edx, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x1425b90e8: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t346;
    *(uint8_t*)0x7fff001fede2 = t347;
    *(uint8_t*)0x7fff001fede1 = t348;
    *(uint32_t*)0x7fff001fede0 = v9522;

    // 0x1425b90f2: sub r12d, esi
    *(bytes<0>*)<sym> = t349;

    // 0x1425b9103: or r10d, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x1425b9108: cmp r14d, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x1425b910e: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = t352;

    // 0x1425b9117: cmp r15d, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x1425b911e: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = t354;

    // 0x1425b9122: add r11d, eax
    *(bytes<0>*)<sym> = t355;

    // 0x1425b9125: add r8d, r11d
    *(bytes<0>*)<sym> = t356;

    // 0x1425b912b: and eax, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x1425b912d: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint32_t*)0x7fff001fed78 = v9641;

    // 0x1425b9133: sub r8d, r10d
    *(bytes<0>*)<sym> = t361;

    // 0x1425b9136: sub r8d, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x1425b913c: and eax, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x1425b913e: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint32_t*)0x7fff001fee00 = v9676;

    // 0x1425b9144: mov dword ptr [rbp - 8], r13d
    *(uint32_t*)0x7fff001fee28 = 0x4a535d;

    // 0x1425b914b: cmp r13d, r9d
    *(bytes<0>*)<sym> = t367;

    // 0x1425b9152: cmp r13d, 1
    *(bytes<0>*)<sym> = 0x4a535c;

    // 0x1425b9162: lea eax, [r8 + r15]
    *(bytes<0>*)<sym> = t368;

    // 0x1425b9166: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t369;
    *(uint8_t*)0x7fff001fed96 = t370;
    *(uint8_t*)0x7fff001fed95 = t371;
    *(uint8_t*)0x7fff001fed94 = t372;
    *(uint8_t*)0x7fff001fed93 = t373;
    *(uint8_t*)0x7fff001fed92 = t374;
    *(uint8_t*)0x7fff001fed91 = t375;
    *(uint64_t*)0x7fff001fed90 = v9748;

    // 0x1425b916d: add eax, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1425b9171: and esi, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x1425b9173: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = t378;
    *(uint8_t*)0x7fff001fed8a = t379;
    *(uint8_t*)0x7fff001fed89 = t380;
    *(uint32_t*)0x7fff001fed88 = v9772;

    // 0x1425b9179: and r8d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x1425b917e: cmp edi, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x1425b9185: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = t383;

    // 0x1425b9188: add r8d, esi
    *(bytes<0>*)<sym> = t384;

    // 0x1425b918b: sub eax, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x1425b918e: and ebx, eax
    *(bytes<0>*)<sym> = t386;

    // 0x1425b91ad: sub r9d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1425b91c5: or eax, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x1425b91c8: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint32_t*)0x7fff001fed80 = v9909;

    // 0x1425b91d7: cmp dword ptr [rbp - 0x50], r14d
    *(bytes<0>*)<sym> = t392;

    // 0x1425b91e0: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t393;

    // 0x1425b91ea: and edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t394;

    // 0x1425b91f0: or edx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1425b91f4: test dword ptr [rbp - 0xa0], 0x7fffff
    *(bytes<0>*)<sym> = t396;

    // 0x1425b9201: and eax, r15d
    *(bytes<0>*)<sym> = t397;

    // 0x1425b920d: cmp ecx, esi
    *(bytes<0>*)<sym> = t398;

    // 0x1425b9213: or r11d, eax
    *(bytes<0>*)<sym> = t399;

    // 0x1425b9218: cmp dword ptr [rbp - 0x30], r14d
    *(bytes<0>*)<sym> = t400;

    // 0x1425b921f: mov r15d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t354;

    // 0x1425b9223: add r10d, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x1425b9226: neg r10d
    *(bytes<0>*)<sym> = t402;

    // 0x1425b922b: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t403;

    // 0x1425b9235: and ecx, r15d
    *(bytes<0>*)<sym> = t404;

    // 0x1425b9238: or ecx, eax
    *(bytes<0>*)<sym> = t405;

    // 0x1425b923c: cmp ebx, esi
    *(bytes<0>*)<sym> = t406;

    // 0x1425b9243: test r8d, r8d
    *(bytes<0>*)<sym> = v9819;

    // 0x1425b9249: and ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t407;

    // 0x1425b924c: or ebx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x1425b924e: add ecx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t409;

    // 0x1425b9254: add ecx, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1425b9256: add r9d, r13d
    *(bytes<0>*)<sym> = t411;

    // 0x1425b9259: add r9d, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1425b925c: add r9d, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x1425b925f: sub r9d, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x1425b9327: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10406;

    // 0x1425b9335: mov qword ptr [rbp - 0x218], r14
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x40;
    *(uint8_t*)0x7fff001fec1a = 0x1;
    *(uint8_t*)0x7fff001fec19 = 0x4d;
    *(uint64_t*)0x7fff001fec18 = v10428;

    // 0x1425b935c: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10485;

    // 0x1425b9379: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10533;

    // 0x1425b938a: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t415;
    *(uint8_t*)0x7fff001fec86 = t416;
    *(uint8_t*)0x7fff001fec85 = t417;
    *(uint8_t*)0x7fff001fec84 = t418;
    *(uint8_t*)0x7fff001fec83 = t419;
    *(uint8_t*)0x7fff001fec82 = t420;
    *(uint8_t*)0x7fff001fec81 = t421;
    *(uint64_t*)0x7fff001fec80 = v10557;

    // 0x1425b93a3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10578;

    // 0x1425b93cc: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v10625;

    // 0x1425b93d6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10644;

    // 0x1425b93ff: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10683;

    // 0x1425b942d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10766;

    // 0x1425b9454: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10845;

    // 0x1425b9470: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10906;

    // 0x1425b948a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10957;

    // 0x1425b94e2: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x46;
    *(uint8_t*)0x7fff001fedfe = 0x50;
    *(uint8_t*)0x7fff001fedfd = 0x54;
    *(uint8_t*)0x7fff001fedfc = 0x5b;
    *(uint8_t*)0x7fff001fedfb = 0x62;
    *(uint8_t*)0x7fff001fedfa = 0x92;
    *(uint8_t*)0x7fff001fedf9 = 0x1b;
    *(uint64_t*)0x7fff001fedf8 = v11079;

    // 0x1425b94f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11108;

    // 0x1425b94f6: add qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x46;
    *(uint8_t*)0x7fff001fed7e = 0x50;
    *(uint8_t*)0x7fff001fed7d = 0x54;
    *(uint8_t*)0x7fff001fed7c = 0x5b;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0x92;
    *(uint8_t*)0x7fff001fed79 = 0x1b;
    *(uint64_t*)0x7fff001fed78 = v10625;

    // 0x1425b952d: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v11189;

    // 0x1425b953b: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v11221;

    // 0x1425b9549: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v11253;

    // 0x1425b955a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11285;

    // 0x1425b9573: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11331;

    // 0x1425b957d: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11349;

    // 0x1425b9586: mov dword ptr [rbp - 0x1d4], esi
    *(uint8_t*)0x7fff001fec5f = 0xb;
    *(uint8_t*)0x7fff001fec5e = 0x4d;
    *(uint8_t*)0x7fff001fec5d = 0x13;
    *(uint8_t*)0x7fff001fec5c = 0x39;
    *(uint32_t*)0x7fff001fec5c = 0xb4d1339;

    // 0x1425b958f: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v11381;

    // 0x1425b95a0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11403;

    // 0x1425b95ac: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11423;

    // 0x1425b95bd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11443;

    // 0x1425b95ce: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11463;

    // 0x1425b95da: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11483;

    // 0x1425b95ef: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11512;

    // 0x1425b95f8: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b95fe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11547;

    // 0x1425b9613: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9619: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1425b9621: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b962d: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b963d: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b966e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11688;

    // 0x1425b967b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11508;

    // 0x1425b9683: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1425b9689: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11562;

    // 0x1425b9692: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11701;

    // 0x1425b969b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v11753;

    // 0x1425b96b0: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1425b96c3: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b96c9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11816;

    // 0x1425b96d2: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b96d8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11844;

    // 0x1425b96f2: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0xb56a81f6;

    // 0x1425b9724: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v11738;

    // 0x1425b972a: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11657;

    // 0x1425b9735: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1425b9748: mov dword ptr [rbp - 0x150], edx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1425b9752: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1425b975e: cmp r13d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9768: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12027;

    // 0x1425b9771: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9777: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12055;

    // 0x1425b97d4: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1425b97eb: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1425b97f2: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1425b9801: cmp dword ptr [rbp - 0x88], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b980b: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12262;

    // 0x1425b9818: cmp r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9853: mov dword ptr [rbp - 0xe8], r10d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1425b988a: mov dword ptr [rbp - 0x88], r12d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1425b989a: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1425b98b1: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1425b98c3: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1425b98d4: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b98dd: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12522;

    // 0x1425b98ed: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b98f6: mov dword ptr [rbp - 0x170], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1425b991f: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1425b9929: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1425b993a: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1425b9947: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b998a: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x3;

    // 0x1425b9999: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x3;

    // 0x1425b99a6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x3b;
    *(uint8_t*)0x7fff001fedda = 0x4d;
    *(uint8_t*)0x7fff001fedd9 = 0x13;
    *(uint64_t*)0x7fff001fedd8 = v12801;

    // 0x1425b99b1: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b99c8: mov dword ptr [r12 + r13], eax
    *(uint8_t*)0x7fff001fec33 = 0x6a;
    *(uint8_t*)0x7fff001fec32 = 0x1e;
    *(uint8_t*)0x7fff001fec31 = 0x55;
    *(uint32_t*)0x7fff001fec30 = 0x6a1e5583;

    // 0x1425b99cc: cmp dword ptr [rbp - 0x160], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b99e0: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12861;

    // 0x1425b9a00: cmp dword ptr [rbp - 0x1d8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a0d: cmp dword ptr [rbp - 0x168], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a2e: mov qword ptr [r12 + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v12935;

    // 0x1425b9a32: cmp dword ptr [rbp - 0x3c], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a43: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12967;

    // 0x1425b9a47: cmp dword ptr [rbp - 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a58: cmp dword ptr [rbp - 0x158], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a67: cmp dword ptr [rbp - 0xa8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a76: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9a86: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1425b9aad: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9abb: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9ac1: cmp dword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9ad3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13148;

    // 0x1425b9afa: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b03: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b0a: cmp dword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b22: cmp dword ptr [rbp - 0x110], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b32: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b45: cmp dword ptr [rbp - 0x140], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b4f: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b62: cmp dword ptr [rbp - 0xf0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b6c: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b8a: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9b9d: cmp r10d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9ba7: add dword ptr [rbp - 0x178], r14d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1425b9bb4: cmp dword ptr [rbp - 0x180], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425b9bc9: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x4b;
    *(uint8_t*)0x7fff001fee46 = 0x13;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0x9a;
    *(uint8_t*)0x7fff001fee42 = 0x9a;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v13434;

    // 0x1425b9bd4: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1;
    *(uint8_t*)0x7fff001fee49 = 0x4d;
    *(uint64_t*)0x7fff001fee48 = v13447;

    // 0x1425b9be0: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t422;
    *(uint8_t*)0x7fff001fee76 = t423;
    *(uint8_t*)0x7fff001fee75 = t424;
    *(uint8_t*)0x7fff001fee74 = t425;
    *(uint8_t*)0x7fff001fee73 = t426;
    *(uint8_t*)0x7fff001fee72 = t427;
    *(uint8_t*)0x7fff001fee71 = t428;
    *(uint64_t*)0x7fff001fee70 = v13460;

    // 0x1425b9cb7: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x46;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x54;
    *(uint8_t*)0x7fff001fef34 = 0x5b;
    *(uint8_t*)0x7fff001fef33 = 0x62;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x1b;
    *(uint64_t*)0x7fff001fef30 = v13743;

    // 0x1425b9cc6: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v13762;

    // 0x1425b9d05: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13815;

    // 0x1425b9d29: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t436;
    *(uint8_t*)0x7fff001fef96 = t437;
    *(uint8_t*)0x7fff001fef95 = t438;
    *(uint8_t*)0x7fff001fef94 = t439;
    *(uint8_t*)0x7fff001fef93 = t440;
    *(uint8_t*)0x7fff001fef92 = t441;
    *(uint8_t*)0x7fff001fef91 = t442;
    *(uint64_t*)0x7fff001fef90 = v13850;

    // 0x1425b9de4: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14016;

    // 0x1425b9e54: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v14146;

    // 0x1425b9ead: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x48;
    *(uint8_t*)0x7fff001fefde = 0x62;
    *(uint8_t*)0x7fff001fefdd = 0xf5;
    *(uint8_t*)0x7fff001fefdc = 0x20;
    *(uint8_t*)0x7fff001fefdb = 0x70;
    *(uint8_t*)0x7fff001fefda = 0x11;
    *(uint8_t*)0x7fff001fefd9 = 0x5;
    *(uint64_t*)0x7fff001fefd8 = v14263;

    // 0x1425b9ed1: mov qword ptr [r14 + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0xb7;
    *(uint64_t*)0x7fff001fefe0 = v14304;

    // 0x1425b9ee2: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x5d;
    *(uint8_t*)0x7fff001fefee = 0x95;
    *(uint8_t*)0x7fff001fefed = 0x6d;
    *(uint8_t*)0x7fff001fefec = 0x22;
    *(uint8_t*)0x7fff001fefeb = 0x81;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x88;
    *(uint64_t*)0x7fff001fefe8 = v14323;

    // 0x1425b9ef6: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x7d;
    *(uint8_t*)0x7fff001feff6 = 0xc2;
    *(uint8_t*)0x7fff001feff5 = 0x86;
    *(uint8_t*)0x7fff001feff4 = 0x5d;
    *(uint8_t*)0x7fff001feff3 = 0x3;
    *(uint8_t*)0x7fff001feff2 = 0x94;
    *(uint8_t*)0x7fff001feff1 = 0x20;
    *(uint64_t*)0x7fff001feff0 = v14338;

    // 0x140459e86: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x140459e8b;

    // 0x140459e93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x140459e97;

    // 0x4650545b62922950: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = 0x2c;
```
