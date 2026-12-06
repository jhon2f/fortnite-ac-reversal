# Devirtualized pseudocode — chain driver_140400a0c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140400a0c` |
| seed | `0x254136e919725b54` |
| insns_emulated | `4000` |
| expected_insns | `1466` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc0e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1379 |
| raw mem_writes | 6599 |
| stmts after lifting | 3188 |
| constant-only writes before fold | 1702 |
| constant-only writes after fold  | 1702 |
| byte-stores coalesced | 255 |
| stmts killed by DCE | 960 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc0e8
```

## CSE common sub-expressions

```
    t1 = (v3157 - v2887)
    t2 = (v3193 - v3167)
    t3 = (v3209 + v3201)
    t4 = (v3167 + v2887)
    t5 = (v3244 & v3242)
    t6 = (0x2a4 + v2934)
    t7 = (v3253 & v3242)
    t8 = (v3262 >> 0x29)
    t9 = zext<?>(v3279)
   t10 = (v3280 << 0x29)
   t11 = (v3255 - v2887)
   t12 = (v3295 + v3288)
   t13 = (v3372 >> 0x23)
   t14 = (v3359 + v3381)
   t15 = (v3383 & v3391)
   t16 = zext<?>(v3408)
   t17 = (v3409 << 0x23)
   t18 = (v3393 - v2887)
   t19 = (v3426 + v3419)
   t20 = (v3434 - v3311)
   t21 = (v3450 + v3311)
   t22 = (v3454 + v2782)
   t23 = (v3557 + 0xfffffffffffffe00)
   t24 = -(v3454)
   t25 = (v3033 - v2887)
   t26 = (v3853 + v3860)
   t27 = (v3876 + v3868)
   t28 = (v3860 + v3894)
   t29 = (v3901 - v3888)
   t30 = (v3917 + v3909)
   t31 = (v3936 - v3888)
   t32 = (v3888 + v2887)
   t33 = (v3952 + v3962)
   t34 = (v3944 - v3962)
   t35 = (v3993 + v3985)
   t36 = (v4014 - v3035)
   t37 = concat(extract<63:8>(v3985), 0x0)
   t38 = concat(extract<63:8>(v3985), v3239)
   t39 = (v4050 - v3061)
   t40 = (v5668 ^ v5664)
   t41 = (v5670 * v5664)
   t42 = (v5681 >> 0x3c)
   t43 = (v5690 >> 0x20)
   t44 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t45 = (v5708 ^ v5706)
   t46 = (v5712 * v5706)
   t47 = (v5723 >> 0x3c)
   t48 = (v5732 >> 0x20)
   t49 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t50 = (v5699 ^ v5677)
   t51 = (v5748 * v5664)
   t52 = (v5741 ^ v5719)
   t53 = (v5759 * v5706)
   t54 = (v5772 ^ v5770)
   t55 = (v5774 * v5770)
   t56 = (v5785 >> 0x3c)
   t57 = (v5794 >> 0x20)
   t58 = (v5796 >> (zext<64>(extract<7:0>(v5787)) & 0x3f))
   t59 = (v5803 ^ v5781)
   t60 = (v5810 * v5770)
   t61 = (v5817 ^ v5755)
   t62 = (v5830 ^ v5828)
   t63 = (v5832 * v5828)
   t64 = (v5843 >> 0x3c)
   t65 = (v5852 >> 0x20)
   t66 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t67 = (v5868 ^ v5821)
   t68 = (v5861 ^ v5839)
   t69 = (v5877 * v5828)
   t70 = (v5884 ^ v5755)
   t71 = (v5895 ^ v5888)
   t72 = (v5766 ^ v5755)
   t73 = (v5922 + v5904)
   t74 = (v5897 | v5870)
   t75 = concat(0x0, ((v5944 == 1) ? 0x1 : 0x0))
   t76 = (v5950 ^ v5948)
   t77 = (v5952 * v5948)
   t78 = (v5963 >> 0x3c)
   t79 = (v5972 >> 0x20)
   t80 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
   t81 = (v5981 ^ v5959)
   t82 = (v5988 * v5948)
   t83 = (v5995 ^ v5755)
   t84 = concat(0x0, ((v6014 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6020)
   t86 = (v6045 ^ v6041)
   t87 = (v6047 * v6041)
   t88 = (v6058 >> 0x3c)
   t89 = (v6067 >> 0x20)
   t90 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
   t91 = (v6085 ^ v6083)
   t92 = (v6087 * v6083)
   t93 = (v6098 >> 0x3c)
   t94 = (v6107 >> 0x20)
   t95 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
   t96 = (v6076 ^ v6054)
   t97 = (v6123 * v6041)
   t98 = (v6116 ^ v6094)
   t99 = (v6134 * v6083)
  t100 = (v5924 * v6028)
  t101 = (v6186 - v6145)
  t102 = (v6130 ^ v6141)
  t103 = (v6207 ^ v6200)
  t104 = concat(0x0, ((v6214 == 1) ? 0x1 : 0x0))
  t105 = (v6235 ^ v6233)
  t106 = (v6237 * v6233)
  t107 = (v6248 >> 0x3c)
  t108 = (v6257 >> 0x20)
  t109 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
  t110 = (v6266 ^ v6244)
  t111 = (v6313 * v6233)
  t112 = (v6320 ^ v6141)
  t113 = (v6331 ^ v6324)
  t114 = concat(0xa5eeb1d428b6fd, ((v6338 == 1) ? 0x1 : 0x0))
  t115 = (v6359 ^ v6357)
  t116 = (v6361 * v6357)
  t117 = (v6372 >> 0x3c)
  t118 = (v6381 >> 0x20)
  t119 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
  t120 = (v6390 ^ v6368)
  t121 = (v6418 * v6357)
  t122 = (v6425 ^ v6141)
  t123 = (v6436 ^ v6429)
  t124 = concat(extract<63:8>(v6368), ((v6443 == 1) ? 0x1 : 0x0))
  t125 = (v6043 ^ v6462)
  t126 = (v6464 * v6462)
  t127 = (v6475 >> 0x3c)
  t128 = (v6484 >> 0x20)
  t129 = (v6486 >> (zext<64>(extract<7:0>(v6477)) & 0x3f))
  t130 = (v6493 ^ v6471)
  t131 = (v6500 * v6462)
  t132 = (v6507 ^ v6141)
  t133 = (v6196 + v6145)
  t134 = (v6537 - v6529)
  t135 = (v6547 + v6539)
  t136 = zext<?>(v6557)
  t137 = concat(extract<63:8>(v6558), (((v6338 == 1) ? 0x1 : 0x0) & ((v6214 == 1) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v6558), ((((v6338 == 1) ? 0x1 : 0x0) & ((v6214 == 1) ? 0x1 : 0x0)) & ((v6443 == 1) ? 0x1 : 0x0)))
  t139 = zext<?>(v6575)
  t140 = zext<?>(v6578)
  t141 = (v6549 * v6579)
  t142 = (v6597 + v6529)
  t143 = -(v6726)
  t144 = (v6736 - v6601)
  t145 = (v7060 - v6763)
  t146 = (v7074 + v7064)
  t147 = (v6728 - v6763)
  t148 = (v7134 ^ v7130)
  t149 = (v7136 * v7130)
  t150 = (v7147 >> 0x3c)
  t151 = (v7156 >> 0x20)
  t152 = (v7158 >> (zext<64>(extract<7:0>(v7149)) & 0x3f))
  t153 = (v7172 + v7122)
  t154 = (v7165 ^ v7143)
  t155 = (v7182 * v7130)
  t156 = (v7195 ^ v7193)
  t157 = (v7197 * v7193)
  t158 = (v7208 >> 0x3c)
  t159 = (v7217 >> 0x20)
  t160 = (v7219 >> (zext<64>(extract<7:0>(v7210)) & 0x3f))
  t161 = (v7226 ^ v7204)
  t162 = (v7233 * v7193)
  t163 = (v7189 ^ v7240)
  t164 = (v7251 ^ v7244)
  t165 = (v7262 ^ v7260)
  t166 = (v7266 * v7260)
  t167 = (v7277 >> 0x3c)
  t168 = (v7286 >> 0x20)
  t169 = (v7288 >> (zext<64>(extract<7:0>(v7279)) & 0x3f))
  t170 = (v7295 ^ v7273)
  t171 = (v7302 * v7260)
  t172 = (v7309 ^ v7240)
  t173 = (v7320 ^ v7313)
  t174 = (v7322 | v7253)
  t175 = concat(0xca1fce, ((v7362 == 1) ? 0x1 : 0x0))
  t176 = (v7385 ^ v7383)
  t177 = (v7389 * v7383)
  t178 = (v7400 >> 0x3c)
  t179 = (v7409 >> 0x20)
  t180 = (v7411 >> (zext<64>(extract<7:0>(v7402)) & 0x3f))
  t181 = (v7418 ^ v7396)
  t182 = (v7442 * v7383)
  t183 = (v7449 ^ v7240)
  t184 = concat(0x0, ((v7475 == 1) ? 0x1 : 0x0))
  t185 = (v7387 ^ v7490)
  t186 = (v7492 * v7490)
  t187 = (v7503 >> 0x3c)
  t188 = (v7512 >> 0x20)
  t189 = (v7514 >> (zext<64>(extract<7:0>(v7505)) & 0x3f))
  t190 = (v7521 ^ v7499)
  t191 = (v7528 * v7490)
  t192 = (v7535 ^ v7240)
  t193 = (v7557 - v6601)
  t194 = (v7559 - v7062)
  t195 = (v7591 + v7583)
  t196 = (v6601 + v2792)
  t197 = (v7601 + v7062)
  t198 = (v7647 * v7649)
  t199 = (v7651 + v7655)
  t200 = (v7657 * v6021)
  t201 = (v7699 - v7665)
  t202 = (v7721 + v7649)
  t203 = (v7723 - v7665)
  t204 = (v7731 - v7717)
  t205 = (v7739 + v7747)
  t206 = (v7791 * v7649)
  t207 = (v7783 - v7717)
  t208 = (v7793 + v7655)
  t209 = (v7834 - v7665)
  t210 = (v7842 - v7717)
  t211 = (v7665 + v7807)
  t212 = (v7858 + v7717)
  t213 = (v7874 * v6579)
  t214 = (v7826 - v7876)
  t215 = (v7749 - v7876)
  t216 = (v7850 - v7876)
  t217 = (v7866 + v7876)
  t218 = (v7888 - v7912)
  t219 = (v7896 - v7912)
  t220 = (v7904 + v7912)
  t221 = (v7994 | v6333)
  t222 = concat(extract<63:8>(v7876), 0x0)
  t223 = concat(extract<63:8>(v7876), 0x2e)
  t224 = (v8034 - v8032)
  t225 = (v7996 | v6209)
  t226 = (0xfffffffffffade63 + (v8073 + v7639))
  t227 = concat(0x562f8b7b38c449, ((v8071 == 0) ? 0x1 : 0x0))
  t228 = zext<?>(v8122)
  t229 = zext<?>(v8127)
  t230 = (v8135 * v8036)
  t231 = (v8142 + v8032)
  t232 = -(v8213)
  t233 = (v8237 - v8235)
  t234 = (v8413 - v8404)
  t235 = (v8423 & v8425)
  t236 = (v8434 & v8425)
  t237 = (v8452 >> 0x29)
  t238 = zext<?>(v8463)
  t239 = zext<?>(v8479)
  t240 = (v8488 & v8415)
  t241 = zext<?>(v8505)
  t242 = (v8506 << 0x29)
  t243 = (v8514 | v8490)
  t244 = (v8528 - v8530)
  t245 = (v8530 + v8542)
  t246 = (v8554 * v8521)
  t247 = (v8556 - v8546)
  t248 = (v8560 * v6579)
  t249 = (v8411 & v8574)
  t250 = (v8597 >> 0x23)
  t251 = zext<?>(v8608)
  t252 = zext<?>(v8624)
  t253 = (v8415 & v8574)
  t254 = zext<?>(v8648)
  t255 = (v8649 << 0x23)
  t256 = (v8633 - v8546)
  t257 = (v8677 + v8670)
  t258 = (v8546 + v8568)
  t259 = (v8685 - v8568)
  t260 = (v8568 + v8542)
  t261 = (v8693 + v8713)
  t262 = (v8703 + v8713)
  t263 = -(v8725)
  t264 = (v8774 * v8782)
  t265 = (v8784 + v8772)
  t266 = -(v8788)
  t267 = (v8820 - v8810)
  t268 = (v8828 * v8836)
  t269 = (v8810 + v8838)
  t270 = (v8800 - v8842)
  t271 = (v8842 + v8788)
  t272 = (v8866 - v8810)
  t273 = (v8874 - v8810)
  t274 = (v8882 - v8838)
  t275 = (v8890 - v8838)
  t276 = (v8852 + v8916)
  t277 = (v8898 - v8916)
  t278 = (v8906 - v8916)
  t279 = (v8980 * v8521)
  t280 = (v8521 - v8402)
  t281 = (v8402 + v8994)
  t282 = (v8982 - v8998)
  t283 = (v9006 * v8836)
  t284 = (v8994 + v9016)
  t285 = -(v9031)
  t286 = -(v8998)
  t287 = (v8998 + v9016)
  t288 = (v9053 - v9016)
  t289 = (v9061 + v9047)
  t290 = (v9063 - v9047)
  t291 = (v9139 + v3805)
  t292 = (v9149 | v9014)
  t293 = (v9156 | v8782)
  t294 = (v9141 * v9181)
  t295 = (v9192 - v9188)
  t296 = (v9188 + v9120)
  t297 = (v9235 - v9233)
  t298 = (v9268 + v3061)
  t299 = (v9270 * v9181)
  t300 = (v9282 - v9278)
  t301 = (v9278 + v7807)
  t302 = concat(0x44e7a28d9c593a, ((v6443 == 1) ? 0x1 : 0x0))
  t303 = concat(0x44e7a28d9c593a, (((v6443 == 1) ? 0x1 : 0x0) & ((v6338 == 1) ? 0x1 : 0x0)))
  t304 = concat(0x44e7a28d9c593a, ((((v6443 == 1) ? 0x1 : 0x0) & ((v6338 == 1) ? 0x1 : 0x0)) & ((v6214 == 1) ? 0x1 : 0x0)))
  t305 = zext<?>(v9543)
  t306 = zext<?>(v9546)
  t307 = (v10050 + v10052)
  t308 = (v10064 * v10054)
  t309 = (v10052 - v10066)
  t310 = (v10080 * v9156)
  t311 = (v10054 - v10066)
  t312 = (v10092 - v10088)
  t313 = (v10066 + v9120)
  t314 = (v10112 + v10088)
  t315 = (v10149 - v10147)
  t316 = (v10159 + v10151)
  t317 = (v10161 * v10169)
  t318 = (v10171 + v10147)
  t319 = (v10183 - v10175)
  t320 = (v10193 + v10185)
  t321 = -(v10175)
  t322 = (v10219 - v10217)
  t323 = (v10235 + v10227)
  t324 = (v10175 + v10217)
  t325 = (v10261 + v10253)
  t326 = (v10326 + v7539)
  t327 = (v10368 * v10062)
  t328 = (v10387 + v10372)
  t329 = (v10372 - v10397)
  t330 = (v10409 + v10401)
  t331 = (v10411 * v10169)
  t332 = (v10401 - v10419)
  t333 = (v10431 + v10423)
  t334 = (v10370 * v10445)
  t335 = (v10423 - v10441)
  t336 = (v10445 + v10451)
  t337 = (v10481 + v10471)
  t338 = (v10447 + v10340)
  t339 = (v10495 + v10397)
  t340 = (v10503 + v10419)
  t341 = (v10511 + v10441)
  t342 = (v10543 + v10535)
  t343 = (v10545 + v8075)
  t344 = (v10727 * v10725)
  t345 = (v10733 >> 0x20)
  t346 = (v10742 >> 0x3c)
  t347 = (v10735 >> (zext<64>(extract<7:0>(v10744)) & 0x3f))
  t348 = (v10751 ^ v10729)
  t349 = (v10760 * v10725)
  t350 = (v10767 ^ v10721)
  t351 = (v10723 << 0x30)
  t352 = (v10778 | v10617)
  t353 = (v10792 * v10771)
  t354 = -(v10794)
  t355 = (v10810 * v10771)
  t356 = (v10816 ^ v10721)
  t357 = (v10818 ^ v10812)
  t358 = (v10832 * v10771)
  t359 = (v10838 - v10834)
  t360 = extract<63:56>(v2048)
  t361 = extract<55:48>(v2048)
  t362 = extract<47:40>(v2048)
  t363 = extract<39:32>(v2048)
  t364 = extract<31:24>(v2048)
  t365 = extract<23:16>(v2048)
  t366 = extract<15:8>(v2048)
  t367 = extract<63:56>(v2050)
  t368 = extract<55:48>(v2050)
  t369 = extract<47:40>(v2050)
  t370 = extract<39:32>(v2050)
  t371 = extract<31:24>(v2050)
  t372 = extract<23:16>(v2050)
  t373 = extract<15:8>(v2050)
  t374 = extract<63:56>(v2054)
  t375 = extract<55:48>(v2054)
  t376 = extract<47:40>(v2054)
  t377 = extract<39:32>(v2054)
  t378 = extract<31:24>(v2054)
  t379 = extract<23:16>(v2054)
  t380 = extract<15:8>(v2054)
  t381 = extract<63:56>(v2058)
  t382 = extract<55:48>(v2058)
  t383 = extract<47:40>(v2058)
  t384 = extract<39:32>(v2058)
  t385 = extract<31:24>(v2058)
  t386 = extract<23:16>(v2058)
  t387 = extract<15:8>(v2058)
  t388 = extract<63:56>(v2056)
  t389 = extract<55:48>(v2056)
  t390 = extract<47:40>(v2056)
  t391 = extract<39:32>(v2056)
  t392 = extract<31:24>(v2056)
  t393 = extract<23:16>(v2056)
  t394 = extract<15:8>(v2056)
  t395 = extract<63:56>(v2051)
  t396 = extract<55:48>(v2051)
  t397 = extract<47:40>(v2051)
  t398 = extract<39:32>(v2051)
  t399 = extract<31:24>(v2051)
  t400 = extract<23:16>(v2051)
  t401 = extract<15:8>(v2051)
  t402 = extract<63:56>(v2053)
  t403 = extract<55:48>(v2053)
  t404 = extract<47:40>(v2053)
  t405 = extract<39:32>(v2053)
  t406 = extract<31:24>(v2053)
  t407 = extract<23:16>(v2053)
  t408 = extract<15:8>(v2053)
  t409 = extract<63:56>(v2055)
  t410 = extract<55:48>(v2055)
  t411 = extract<47:40>(v2055)
  t412 = extract<39:32>(v2055)
  t413 = extract<31:24>(v2055)
  t414 = extract<23:16>(v2055)
  t415 = extract<15:8>(v2055)
  t416 = extract<63:56>(v2057)
  t417 = extract<55:48>(v2057)
  t418 = extract<47:40>(v2057)
  t419 = extract<39:32>(v2057)
  t420 = extract<31:24>(v2057)
  t421 = extract<23:16>(v2057)
  t422 = extract<15:8>(v2057)
  t423 = extract<63:56>(v2403)
  t424 = extract<55:48>(v2403)
  t425 = extract<47:40>(v2403)
  t426 = extract<39:32>(v2403)
  t427 = extract<31:24>(v2403)
  t428 = extract<23:16>(v2403)
  t429 = extract<15:8>(v2403)
  t430 = extract<63:56>(v2059)
  t431 = extract<55:48>(v2059)
  t432 = extract<47:40>(v2059)
  t433 = extract<39:32>(v2059)
  t434 = extract<31:24>(v2059)
  t435 = extract<23:16>(v2059)
  t436 = extract<15:8>(v2059)
  t437 = extract<63:56>(v2049)
  t438 = extract<55:48>(v2049)
  t439 = extract<47:40>(v2049)
  t440 = extract<39:32>(v2049)
  t441 = extract<31:24>(v2049)
  t442 = extract<23:16>(v2049)
  t443 = extract<15:8>(v2049)
  t444 = extract<63:56>(v2805)
  t445 = extract<55:48>(v2805)
  t446 = extract<47:40>(v2805)
  t447 = extract<39:32>(v2805)
  t448 = extract<31:24>(v2805)
  t449 = extract<23:16>(v2805)
  t450 = extract<15:8>(v2805)
  t451 = extract<63:56>(v2818)
  t452 = extract<55:48>(v2818)
  t453 = extract<47:40>(v2818)
  t454 = extract<39:32>(v2818)
  t455 = extract<31:24>(v2818)
  t456 = extract<23:16>(v2818)
  t457 = extract<15:8>(v2818)
  t458 = extract<63:56>(v2942)
  t459 = extract<55:48>(v2942)
  t460 = extract<47:40>(v2942)
  t461 = extract<39:32>(v2942)
  t462 = extract<31:24>(v2942)
  t463 = extract<23:16>(v2942)
  t464 = extract<15:8>(v2942)
  t465 = extract<63:56>(v2994)
  t466 = extract<55:48>(v2994)
  t467 = extract<47:40>(v2994)
  t468 = extract<39:32>(v2994)
  t469 = extract<31:24>(v2994)
  t470 = extract<23:16>(v2994)
  t471 = extract<15:8>(v2994)
  t472 = extract<63:56>(v3020)
  t473 = extract<55:48>(v3020)
  t474 = extract<47:40>(v3020)
  t475 = extract<39:32>(v3020)
  t476 = extract<31:24>(v3020)
  t477 = extract<23:16>(v3020)
  t478 = extract<15:8>(v3020)
  t479 = extract<63:56>(v3035)
  t480 = extract<55:48>(v3035)
  t481 = extract<47:40>(v3035)
  t482 = extract<39:32>(v3035)
  t483 = extract<31:24>(v3035)
  t484 = extract<23:16>(v3035)
  t485 = extract<15:8>(v3035)
  t486 = extract<63:56>(v3048)
  t487 = extract<55:48>(v3048)
  t488 = extract<47:40>(v3048)
  t489 = extract<39:32>(v3048)
  t490 = extract<31:24>(v3048)
  t491 = extract<23:16>(v3048)
  t492 = extract<15:8>(v3048)
  t493 = extract<63:56>(v3061)
  t494 = extract<55:48>(v3061)
  t495 = extract<47:40>(v3061)
  t496 = extract<39:32>(v3061)
  t497 = extract<31:24>(v3061)
  t498 = extract<23:16>(v3061)
  t499 = extract<15:8>(v3061)
  t500 = extract<63:56>(v3100)
  t501 = extract<55:48>(v3100)
  t502 = extract<47:40>(v3100)
  t503 = extract<39:32>(v3100)
  t504 = extract<31:24>(v3100)
  t505 = extract<23:16>(v3100)
  t506 = extract<15:8>(v3100)
  t507 = (v3255 - v3246)
  t508 = (extract<31:0>(v3264) + zext<?>(v3273))
  t509 = extract<63:56>(v2934)
  t510 = extract<55:48>(v2934)
  t511 = extract<47:40>(v2934)
  t512 = extract<39:32>(v2934)
  t513 = extract<31:24>(v2934)
  t514 = extract<23:16>(v2934)
  t515 = extract<15:8>(v2934)
  t516 = (v3393 - v3381)
  t517 = (extract<31:0>(v3374) + zext<?>(v3402))
  t518 = extract<63:56>(v3966)
  t519 = extract<55:48>(v3966)
  t520 = extract<47:40>(v3966)
  t521 = extract<39:32>(v3966)
  t522 = extract<31:24>(v3966)
  t523 = extract<23:16>(v3966)
  t524 = extract<15:8>(v3966)
  t525 = extract<63:56>(v3995)
  t526 = extract<55:48>(v3995)
  t527 = extract<47:40>(v3995)
  t528 = extract<39:32>(v3995)
  t529 = extract<31:24>(v3995)
  t530 = extract<23:16>(v3995)
  t531 = extract<15:8>(v3995)
  t532 = extract<63:56>(v5904)
  t533 = extract<55:48>(v5904)
  t534 = extract<47:40>(v5904)
  t535 = extract<39:32>(v5904)
  t536 = extract<31:24>(v5904)
  t537 = extract<23:16>(v5904)
  t538 = extract<15:8>(v5904)
  t539 = (v5999 - v6006)
  t540 = (extract<31:0>(v6018) & extract<31:0>(v5946))
  t541 = extract<63:56>(v6021)
  t542 = extract<55:48>(v6021)
  t543 = extract<47:40>(v6021)
  t544 = extract<39:32>(v6021)
  t545 = extract<31:24>(v6020)
  t546 = extract<23:16>(v6020)
  t547 = extract<15:8>(v6020)
  t548 = extract<63:56>(v6209)
  t549 = extract<55:48>(v6209)
  t550 = extract<47:40>(v6209)
  t551 = extract<39:32>(v6209)
  t552 = extract<31:24>(v6209)
  t553 = extract<23:16>(v6209)
  t554 = extract<15:8>(v6209)
  t555 = ((v6214 == 1) ? 0x1 : 0x0)
  t556 = extract<63:56>(v6333)
  t557 = extract<55:48>(v6333)
  t558 = extract<47:40>(v6333)
  t559 = extract<39:32>(v6333)
  t560 = extract<31:24>(v6333)
  t561 = extract<23:16>(v6333)
  t562 = extract<15:8>(v6333)
  t563 = ((v6338 == 1) ? 0x1 : 0x0)
  t564 = extract<63:56>(v6438)
  t565 = extract<55:48>(v6438)
  t566 = extract<47:40>(v6438)
  t567 = extract<39:32>(v6438)
  t568 = extract<31:24>(v6438)
  t569 = extract<23:16>(v6438)
  t570 = extract<15:8>(v6438)
  t571 = ((v6443 == 1) ? 0x1 : 0x0)
  t572 = extract<63:56>(v6511)
  t573 = extract<55:48>(v6511)
  t574 = extract<47:40>(v6511)
  t575 = extract<39:32>(v6511)
  t576 = extract<31:24>(v6511)
  t577 = extract<23:16>(v6511)
  t578 = extract<15:8>(v6511)
  t579 = extract<31:0>(v6351)
  t580 = ((((v6338 == 1) ? 0x1 : 0x0) & ((v6214 == 1) ? 0x1 : 0x0)) & ((v6443 == 1) ? 0x1 : 0x0))
  t581 = zext<?>(v6574)
  t582 = (v6575 & 0x1)
  t583 = extract<63:56>(v6579)
  t584 = extract<55:48>(v6579)
  t585 = extract<47:40>(v6579)
  t586 = extract<39:32>(v6579)
  t587 = extract<31:24>(v6578)
  t588 = extract<23:16>(v6578)
  t589 = extract<15:8>(v6578)
  t590 = (v7460 - v7467)
  t591 = extract<63:56>(v7539)
  t592 = extract<55:48>(v7539)
  t593 = extract<47:40>(v7539)
  t594 = extract<39:32>(v7539)
  t595 = extract<31:24>(v7539)
  t596 = extract<23:16>(v7539)
  t597 = extract<15:8>(v7539)
  t598 = extract<63:56>(v8075)
  t599 = extract<55:48>(v8075)
  t600 = extract<47:40>(v8075)
  t601 = extract<39:32>(v8075)
  t602 = extract<31:24>(v8075)
  t603 = extract<23:16>(v8075)
  t604 = extract<15:8>(v8075)
  t605 = extract<63:56>(v7986)
  t606 = extract<55:48>(v7986)
  t607 = extract<47:40>(v7986)
  t608 = extract<39:32>(v7986)
  t609 = extract<31:24>(v7986)
  t610 = extract<23:16>(v7986)
  t611 = extract<15:8>(v7986)
  t612 = ((v8071 == 0) ? 0x1 : 0x0)
  t613 = zext<?>(v8121)
  t614 = (0x2e & v8122)
  t615 = extract<63:56>(v8146)
  t616 = extract<55:48>(v8146)
  t617 = extract<47:40>(v8146)
  t618 = extract<39:32>(v8146)
  t619 = extract<31:24>(v8146)
  t620 = extract<23:16>(v8146)
  t621 = extract<15:8>(v8146)
  t622 = extract<63:56>(v8251)
  t623 = extract<55:48>(v8251)
  t624 = extract<47:40>(v8251)
  t625 = extract<39:32>(v8251)
  t626 = extract<31:24>(v8251)
  t627 = extract<23:16>(v8251)
  t628 = extract<15:8>(v8251)
  t629 = extract<63:56>(v8227)
  t630 = extract<55:48>(v8227)
  t631 = extract<47:40>(v8227)
  t632 = extract<39:32>(v8227)
  t633 = extract<31:24>(v8227)
  t634 = extract<23:16>(v8227)
  t635 = extract<15:8>(v8227)
  t636 = extract<31:0>(v8454)
  t637 = (v8436 - v8427)
  t638 = (extract<31:0>(v8454) + zext<?>(v8473))
  t639 = (v8436 - v8490)
  t640 = (v8479 - (v8463 + zext<?>(v8499)))
  t641 = extract<31:0>(v8599)
  t642 = (extract<31:0>(v8599) + zext<?>(v8618))
  t643 = (v8583 - v8633)
  t644 = (v8624 - (v8608 + zext<?>(v8642)))
  t645 = extract<63:56>(v8657)
  t646 = extract<55:48>(v8657)
  t647 = extract<47:40>(v8657)
  t648 = extract<39:32>(v8657)
  t649 = extract<31:24>(v8657)
  t650 = extract<23:16>(v8657)
  t651 = extract<15:8>(v8657)
  t652 = extract<63:56>(v8745)
  t653 = extract<55:48>(v8745)
  t654 = extract<47:40>(v8745)
  t655 = extract<39:32>(v8745)
  t656 = extract<31:24>(v8745)
  t657 = extract<23:16>(v8745)
  t658 = extract<15:8>(v8745)
  t659 = extract<63:56>(v9091)
  t660 = extract<55:48>(v9091)
  t661 = extract<47:40>(v9091)
  t662 = extract<39:32>(v9091)
  t663 = extract<31:24>(v9091)
  t664 = extract<23:16>(v9091)
  t665 = extract<15:8>(v9091)
  t666 = extract<63:56>(v9156)
  t667 = extract<55:48>(v9156)
  t668 = extract<47:40>(v9156)
  t669 = extract<39:32>(v9156)
  t670 = extract<31:24>(v9156)
  t671 = extract<23:16>(v9156)
  t672 = extract<15:8>(v9156)
  t673 = extract<63:56>(v9214)
  t674 = extract<55:48>(v9214)
  t675 = extract<47:40>(v9214)
  t676 = extract<39:32>(v9214)
  t677 = extract<31:24>(v9214)
  t678 = extract<23:16>(v9214)
  t679 = extract<15:8>(v9214)
  t680 = extract<63:56>(v9249)
  t681 = extract<55:48>(v9249)
  t682 = extract<47:40>(v9249)
  t683 = extract<39:32>(v9249)
  t684 = extract<31:24>(v9249)
  t685 = extract<23:16>(v9249)
  t686 = extract<15:8>(v9249)
  t687 = extract<63:56>(v9304)
  t688 = extract<55:48>(v9304)
  t689 = extract<47:40>(v9304)
  t690 = extract<39:32>(v9304)
  t691 = extract<31:24>(v9304)
  t692 = extract<23:16>(v9304)
  t693 = extract<15:8>(v9304)
  t694 = ((((v6443 == 1) ? 0x1 : 0x0) & ((v6338 == 1) ? 0x1 : 0x0)) & ((v6214 == 1) ? 0x1 : 0x0))
  t695 = zext<?>(v9542)
  t696 = (v9543 & 0x1)
  t697 = extract<63:56>(v9623)
  t698 = extract<55:48>(v9623)
  t699 = extract<47:40>(v9623)
  t700 = extract<39:32>(v9623)
  t701 = extract<31:24>(v9623)
  t702 = extract<23:16>(v9623)
  t703 = extract<15:8>(v9623)
  t704 = extract<63:56>(v8972)
  t705 = extract<55:48>(v8972)
  t706 = extract<47:40>(v8972)
  t707 = extract<39:32>(v8972)
  t708 = extract<31:24>(v8972)
  t709 = extract<23:16>(v8972)
  t710 = extract<15:8>(v8972)
  t711 = extract<63:56>(v9760)
  t712 = extract<55:48>(v9760)
  t713 = extract<47:40>(v9760)
  t714 = extract<39:32>(v9760)
  t715 = extract<31:24>(v9760)
  t716 = extract<23:16>(v9760)
  t717 = extract<15:8>(v9760)
  t718 = extract<63:56>(v9818)
  t719 = extract<55:48>(v9818)
  t720 = extract<47:40>(v9818)
  t721 = extract<39:32>(v9818)
  t722 = extract<31:24>(v9818)
  t723 = extract<23:16>(v9818)
  t724 = extract<15:8>(v9818)
  t725 = extract<63:56>(v9849)
  t726 = extract<55:48>(v9849)
  t727 = extract<47:40>(v9849)
  t728 = extract<39:32>(v9849)
  t729 = extract<31:24>(v9849)
  t730 = extract<23:16>(v9849)
  t731 = extract<15:8>(v9849)
  t732 = extract<63:56>(v9939)
  t733 = extract<55:48>(v9939)
  t734 = extract<47:40>(v9939)
  t735 = extract<39:32>(v9939)
  t736 = extract<31:24>(v9939)
  t737 = extract<23:16>(v9939)
  t738 = extract<15:8>(v9939)
  t739 = extract<63:56>(v10128)
  t740 = extract<55:48>(v10128)
  t741 = extract<47:40>(v10128)
  t742 = extract<39:32>(v10128)
  t743 = extract<31:24>(v10128)
  t744 = extract<23:16>(v10128)
  t745 = extract<15:8>(v10128)
  t746 = extract<63:56>(v10277)
  t747 = extract<55:48>(v10277)
  t748 = extract<47:40>(v10277)
  t749 = extract<39:32>(v10277)
  t750 = extract<31:24>(v10277)
  t751 = extract<23:16>(v10277)
  t752 = extract<15:8>(v10277)
  t753 = extract<63:56>(v10599)
  t754 = extract<55:48>(v10599)
  t755 = extract<47:40>(v10599)
  t756 = extract<39:32>(v10599)
  t757 = extract<31:24>(v10599)
  t758 = extract<23:16>(v10599)
  t759 = extract<15:8>(v10599)
  t760 = extract<63:56>(v10607)
  t761 = extract<55:48>(v10607)
  t762 = extract<47:40>(v10607)
  t763 = extract<39:32>(v10607)
  t764 = extract<31:24>(v10607)
  t765 = extract<23:16>(v10607)
  t766 = extract<15:8>(v10607)
  t767 = extract<63:56>(v10639)
  t768 = extract<55:48>(v10639)
  t769 = extract<47:40>(v10639)
  t770 = extract<39:32>(v10639)
  t771 = extract<31:24>(v10639)
  t772 = extract<23:16>(v10639)
  t773 = extract<15:8>(v10639)
  t774 = extract<63:56>(v10637)
  t775 = extract<55:48>(v10637)
  t776 = extract<47:40>(v10637)
  t777 = extract<39:32>(v10637)
  t778 = extract<31:24>(v10637)
  t779 = extract<23:16>(v10637)
  t780 = extract<15:8>(v10637)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14255c895: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f18b68: mov rbp, rsp
    rbp = v2770;

    // 0x141f18b72: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f18b7d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f18b89: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f18ba1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141f18bad: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141f18c0a: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141f18c1c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141f18c2b: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141f18c58: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141f18c67: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141f18c73: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141f18c82: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141f18c8a: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141f18c99: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141f18ca8: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141f18cd5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141f18d0c: mov rdx, r8
    rdx = v3035;

    // 0x141f18d0f: sub rdx, rbx
    rdx = t1;

    // 0x141f18d12: imul rdx, rsi
    rdx = v3159;

    // 0x141f18d16: mov rax, rsi
    rax = v3155;

    // 0x141f18d30: sub rsi, rdx
    rsi = t2;

    // 0x141f18d3d: add rdi, rsi
    rdi = t3;

    // 0x141f18d40: add rdx, rbx
    rdx = t4;

    // 0x141f18d55: mov rsi, r11
    rsi = v2934;

    // 0x141f18d58: and rsi, r9
    rsi = t5;

    // 0x141f18d5b: lea r8, [r11 + 0x2a4]
    r8 = t6;

    // 0x141f18d62: and r8, r9
    r8 = t7;

    // 0x141f18d65: mov r9, r11
    r9 = v2934;

    // 0x141f18d68: shr r9, 0x29
    r9 = t8;

    // 0x141f18d6f: adc r9d, 0
    r9 = t9;

    // 0x141f18d73: shl r9, 0x29
    r9 = t10;

    // 0x141f18d77: sub r8, rbx
    r8 = t11;

    // 0x141f18d7a: add r8, r9
    r8 = t12;

    // 0x141f18d7d: imul r8, rax
    r8 = v3303;

    // 0x141f18da8: mov rsi, r11
    rsi = v2934;

    // 0x141f18db2: mov r9, r11
    r9 = v2934;

    // 0x141f18db5: shr r9, 0x23
    r9 = t13;

    // 0x141f18dbf: add rsi, r11
    rsi = t14;

    // 0x141f18dcc: and rsi, r15
    rsi = t15;

    // 0x141f18dd2: adc r9d, 0
    r9 = t16;

    // 0x141f18ddb: shl r9, 0x23
    r9 = t17;

    // 0x141f18ddf: sub rsi, rbx
    rsi = t18;

    // 0x141f18de2: add rsi, r9
    rsi = t19;

    // 0x141f18de5: sub rsi, r8
    rsi = t20;

    // 0x141f18de8: imul rsi, rax
    rsi = v3442;

    // 0x141f18dec: add rsi, r8
    rsi = t21;

    // 0x141f18df9: mov rdx, rdi
    rdx = v3464;

    // 0x141f18dfc: mov r9, rdi
    r9 = v3464;

    // 0x141f18e1f: or rdx, rdi
    rdx = v3490;

    // 0x141f18e22: mov rdi, r8
    rdi = v3497;

    // 0x141f18e25: mov r11, r8
    r11 = v3497;

    // 0x141f18e40: or r8, rdx
    r8 = v3501;

    // 0x141f18e4a: lea rdx, [rsi + rbp]
    rdx = t22;

    // 0x141f18e4e: add rdx, -0x200
    rdx = t23;

    // 0x141f18e55: neg rsi
    rsi = t24;

    // 0x141f18e5c: mov rdi, r9
    rdi = v3468;

    // 0x141f18efa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2844;

    // 0x141f18f5a: sub r10, rbx
    r10 = t25;

    // 0x141f18f5d: add rdi, r10
    rdi = t26;

    // 0x141f18f6a: add r9, rdi
    r9 = t27;

    // 0x141f18f6d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3155;

    // 0x141f18f74: imul r9, r14
    r9 = v3878;

    // 0x141f18f85: add r10, rdi
    r10 = t28;

    // 0x141f18f88: sub r10, r9
    r10 = t29;

    // 0x141f18f95: add r11, r10
    r11 = t30;

    // 0x141f18fa8: sub rax, r9
    rax = t31;

    // 0x141f18fab: add r9, rbx
    r9 = t32;

    // 0x141f18fae: mov r8, qword ptr [rbp - 0x80]
    r8 = v3346;

    // 0x141f18fb2: imul r11, r8
    r11 = v3919;

    // 0x141f18fb6: add r9, r11
    r9 = t33;

    // 0x141f18fbd: sub rax, r11
    rax = t34;

    // 0x141f18fca: add r9, rax
    r9 = t35;

    // 0x141f18fd1: mov r9, rbx
    r9 = v2887;

    // 0x141f18fd4: sub r9, qword ptr [rbp - 0x88]
    r9 = t36;

    // 0x141f18fdb: mov al, byte ptr [rbp - 0x50]
    rax = t37;

    // 0x141f18fde: or al, byte ptr [rbp - 0x48]
    rax = t38;

    // 0x141f18fec: mov r9, rbx
    r9 = v2887;

    // 0x141f18fef: sub r9, qword ptr [rbp - 0xf8]
    r9 = t39;

    // 0x141f1900b: mov rax, qword ptr [rbp - 0x100]
    rax = v2955;

    // 0x141f19025: imul r11, r14
    r11 = v4104;

    // 0x141f19029: mov r10, r14
    r10 = v3886;

    // 0x141f19062: imul r14, r8
    r14 = v4145;

    // 0x141f190b1: mov r14, r10
    r14 = v4116;

    // 0x141f190b4: imul r11, r10
    r11 = v4257;

    // 0x141f190de: mov r10, r8
    r10 = v3960;

    // 0x141f190e1: imul rax, r8
    rax = v4298;

    // 0x141f190ff: mov r11, rax
    r11 = v4374;

    // 0x141f1910c: mov r8, rcx
    r8 = v2857;

    // 0x141f19136: imul rcx, r14
    rcx = v4425;

    // 0x141f1914d: mov r13, qword ptr [rbp - 0x48]
    r13 = v2876;

    // 0x141f19151: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3643;

    // 0x141f19159: mov rdi, qword ptr [rdi + rbx]
    rdi = v2926;

    // 0x141f19164: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3681;

    // 0x141f19174: mov r9, qword ptr [rdi + rbx]
    r9 = v2926;

    // 0x141f19178: mov rdi, qword ptr [r15 + rbx]
    rdi = v2926;

    // 0x141f1917c: mov rsi, qword ptr [rsi + rbx]
    rsi = v2926;

    // 0x141f19188: mov rdx, qword ptr [rdx + rbx]
    rdx = v2926;

    // 0x141f19193: imul rax, r10
    rax = v4455;

    // 0x141f1919a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2844;

    // 0x141f191bb: add rcx, rdx
    rcx = v4580;

    // 0x141f191ca: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3007;

    // 0x141f191ce: mov r15, rdx
    r15 = v4613;

    // 0x141f191ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3756;

    // 0x141f19223: mov rax, qword ptr [rbp - 0x18]
    rax = v3995;

    // 0x141f1922f: mov rax, qword ptr [rbp - 0x10]
    rax = v4219;

    // 0x141f19254: mov r9, r12
    r9 = v4798;

    // 0x141f19266: add r9, rax
    r9 = v4811;

    // 0x141f19270: mov r8, rsi
    r8 = v4834;

    // 0x141f19277: add r8, r9
    r8 = v4826;

    // 0x141f192b7: mov rcx, r8
    rcx = v4847;

    // 0x141f19303: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3007;

    // 0x141f19326: mov rdx, rbx
    rdx = v4864;

    // 0x141f193cf: mov r11, qword ptr [rbp - 0x98]
    r11 = v2857;

    // 0x141f19421: btr r12, 0x3f
    r12 = v5377;

    // 0x141f19433: mov r15, r11
    r15 = v5391;

    // 0x141f19446: mov rax, qword ptr [rbp - 0x100]
    rax = v2955;

    // 0x141f1946a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3155;

    // 0x141f19471: imul rcx, r11
    rcx = v5584;

    // 0x141f19485: imul rsi, qword ptr [rbp - 0x80]
    rsi = v5625;

    // 0x141f194a1: mov r10, qword ptr [rbp - 0x118]
    r10 = v3048;

    // 0x141f194a8: mov rsi, r10
    rsi = v5666;

    // 0x141f194ab: xor rsi, rax
    rsi = t40;

    // 0x141f194ae: imul rsi, rax
    rsi = t41;

    // 0x141f194b2: mov rcx, rsi
    rcx = v5677;

    // 0x141f194b5: shr rcx, 0x3c
    rcx = t42;

    // 0x141f194b9: mov rdx, rsi
    rdx = v5677;

    // 0x141f194bc: shr rdx, 0x20
    rdx = t43;

    // 0x141f194c0: shr rdx, cl
    rdx = t44;

    // 0x141f194cd: mov r9, r10
    r9 = v5666;

    // 0x141f194d0: mov rbx, r10
    rbx = v5666;

    // 0x141f194d3: xor r9, r8
    r9 = t45;

    // 0x141f194d6: imul r9, r8
    r9 = t46;

    // 0x141f194da: mov rcx, r9
    rcx = v5719;

    // 0x141f194dd: shr rcx, 0x3c
    rcx = t47;

    // 0x141f194e1: mov r10, r9
    r10 = v5719;

    // 0x141f194e4: shr r10, 0x20
    r10 = t48;

    // 0x141f194e8: shr r10, cl
    r10 = t49;

    // 0x141f194eb: xor rdx, rsi
    rdx = t50;

    // 0x141f194ee: imul rdx, rax
    rdx = t51;

    // 0x141f194f2: xor r10, r9
    r10 = t52;

    // 0x141f194f5: imul r10, r8
    r10 = t53;

    // 0x141f19503: mov r8, rbx
    r8 = v5710;

    // 0x141f19506: xor r8, rsi
    r8 = t54;

    // 0x141f19509: imul r8, rsi
    r8 = t55;

    // 0x141f1950d: mov rcx, r8
    rcx = v5781;

    // 0x141f19510: shr rcx, 0x3c
    rcx = t56;

    // 0x141f19514: mov rax, r8
    rax = v5781;

    // 0x141f19517: shr rax, 0x20
    rax = t57;

    // 0x141f1951b: shr rax, cl
    rax = t58;

    // 0x141f1951e: xor rax, r8
    rax = t59;

    // 0x141f19521: imul rax, rsi
    rax = t60;

    // 0x141f19525: xor rax, rdx
    rax = t61;

    // 0x141f19532: mov r8, rbx
    r8 = v5710;

    // 0x141f19535: xor r8, rsi
    r8 = t62;

    // 0x141f19538: imul r8, rsi
    r8 = t63;

    // 0x141f1953c: mov rcx, r8
    rcx = v5839;

    // 0x141f1953f: shr rcx, 0x3c
    rcx = t64;

    // 0x141f19543: mov r9, r8
    r9 = v5839;

    // 0x141f19546: shr r9, 0x20
    r9 = t65;

    // 0x141f1954a: shr r9, cl
    r9 = t66;

    // 0x141f19557: xor rcx, rax
    rcx = t67;

    // 0x141f1955a: xor r9, r8
    r9 = t68;

    // 0x141f1955d: imul r9, rsi
    r9 = t69;

    // 0x141f19561: xor r9, rdx
    r9 = t70;

    // 0x141f1956e: xor r8, r9
    r8 = t71;

    // 0x141f19571: xor r10, rdx
    r10 = t72;

    // 0x141f19585: add rsi, r10
    rsi = t73;

    // 0x141f1958a: or r8, rcx
    r8 = t74;

    // 0x141f1958d: sete al
    rax = t75;

    // 0x141f1959a: mov r9, rbx
    r9 = v5710;

    // 0x141f1959d: xor r9, r8
    r9 = t76;

    // 0x141f195a0: imul r9, r8
    r9 = t77;

    // 0x141f195a4: mov rcx, r9
    rcx = v5959;

    // 0x141f195a7: shr rcx, 0x3c
    rcx = t78;

    // 0x141f195ab: mov r10, r9
    r10 = v5959;

    // 0x141f195ae: shr r10, 0x20
    r10 = t79;

    // 0x141f195b2: shr r10, cl
    r10 = t80;

    // 0x141f195b5: xor r10, r9
    r10 = t81;

    // 0x141f195b8: imul r10, r8
    r10 = t82;

    // 0x141f195bc: xor r10, rdx
    r10 = t83;

    // 0x141f195d1: sete cl
    rcx = t84;

    // 0x141f195d4: and ecx, eax
    rcx = t85;

    // 0x141f195d6: mov rdi, rcx
    rdi = v6021;

    // 0x141f195e7: mov r13, qword ptr [rbp - 0x90]
    r13 = v2934;

    // 0x141f195ee: mov r8, r13
    r8 = v6043;

    // 0x141f195f1: xor r8, rdx
    r8 = t86;

    // 0x141f195f4: imul r8, rdx
    r8 = t87;

    // 0x141f195f8: mov rcx, r8
    rcx = v6054;

    // 0x141f195fb: shr rcx, 0x3c
    rcx = t88;

    // 0x141f195ff: mov rax, r8
    rax = v6054;

    // 0x141f19602: shr rax, 0x20
    rax = t89;

    // 0x141f19606: shr rax, cl
    rax = t90;

    // 0x141f19613: mov r10, r13
    r10 = v6043;

    // 0x141f19616: xor r10, r9
    r10 = t91;

    // 0x141f19619: imul r10, r9
    r10 = t92;

    // 0x141f1961d: mov rcx, r10
    rcx = v6094;

    // 0x141f19620: shr rcx, 0x3c
    rcx = t93;

    // 0x141f19624: mov r14, r10
    r14 = v6094;

    // 0x141f19627: shr r14, 0x20
    r14 = t94;

    // 0x141f1962b: shr r14, cl
    r14 = t95;

    // 0x141f1962e: xor rax, r8
    rax = t96;

    // 0x141f19631: imul rax, rdx
    rax = t97;

    // 0x141f19635: xor r14, r10
    r14 = t98;

    // 0x141f19638: imul r14, r9
    r14 = t99;

    // 0x141f1963c: imul rsi, rdi
    rsi = t100;

    // 0x141f19640: mov rcx, r15
    rcx = v5544;

    // 0x141f19654: mov rdi, r11
    rdi = v5609;

    // 0x141f19661: sub r8, rsi
    r8 = t101;

    // 0x141f19664: imul r8, rdx
    r8 = v6188;

    // 0x141f19668: xor rax, r14
    rax = t102;

    // 0x141f19675: xor rcx, rax
    rcx = t103;

    // 0x141f1967f: sete r11b
    r11 = t104;

    // 0x141f19691: mov rdx, r13
    rdx = v6043;

    // 0x141f19694: xor rdx, rax
    rdx = t105;

    // 0x141f19697: imul rdx, rax
    rdx = t106;

    // 0x141f1969b: mov rcx, rdx
    rcx = v6244;

    // 0x141f1969e: shr rcx, 0x3c
    rcx = t107;

    // 0x141f196a2: mov r9, rdx
    r9 = v6244;

    // 0x141f196a5: shr r9, 0x20
    r9 = t108;

    // 0x141f196a9: shr r9, cl
    r9 = t109;

    // 0x141f196ac: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3966;

    // 0x141f196b0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4740;

    // 0x141f196bc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3035;

    // 0x141f196c3: mov r10, qword ptr [rbp - 0x58]
    r10 = v4035;

    // 0x141f196cc: xor r9, rdx
    r9 = t110;

    // 0x141f196cf: imul r9, rax
    r9 = t111;

    // 0x141f196d3: xor r9, r14
    r9 = t112;

    // 0x141f196e0: xor rax, r9
    rax = t113;

    // 0x141f196ea: sete r12b
    r12 = t114;

    // 0x141f196fc: mov r9, r13
    r9 = v6043;

    // 0x141f196ff: xor r9, rax
    r9 = t115;

    // 0x141f19702: imul r9, rax
    r9 = t116;

    // 0x141f19706: mov rcx, r9
    rcx = v6368;

    // 0x141f19709: shr rcx, 0x3c
    rcx = t117;

    // 0x141f1970d: mov r10, r9
    r10 = v6368;

    // 0x141f19710: shr r10, 0x20
    r10 = t118;

    // 0x141f19714: shr r10, cl
    r10 = t119;

    // 0x141f19717: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3061;

    // 0x141f1971e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4060;

    // 0x141f19726: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4190;

    // 0x141f1972d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4757;

    // 0x141f19735: xor r10, r9
    r10 = t120;

    // 0x141f19738: imul r10, rax
    r10 = t121;

    // 0x141f1973c: xor r10, r14
    r10 = t122;

    // 0x141f19749: xor rax, r10
    rax = t123;

    // 0x141f19753: sete r9b
    r9 = t124;

    // 0x141f19765: xor r13, rax
    r13 = t125;

    // 0x141f19768: imul r13, rax
    r13 = t126;

    // 0x141f1976c: mov rcx, r13
    rcx = v6471;

    // 0x141f1976f: shr rcx, 0x3c
    rcx = t127;

    // 0x141f19773: mov rdx, r13
    rdx = v6471;

    // 0x141f19776: shr rdx, 0x20
    rdx = t128;

    // 0x141f1977a: shr rdx, cl
    rdx = t129;

    // 0x141f1977d: xor rdx, r13
    rdx = t130;

    // 0x141f19780: imul rdx, rax
    rdx = t131;

    // 0x141f19784: xor rdx, r14
    rdx = t132;

    // 0x141f1978e: add r8, rsi
    r8 = t133;

    // 0x141f19791: mov rcx, rdx
    rcx = v6511;

    // 0x141f19794: sub rcx, r8
    rcx = t134;

    // 0x141f197a1: add rbx, rcx
    rbx = t135;

    // 0x141f197a4: mov ecx, r12d
    rcx = t136;

    // 0x141f197a7: and cl, r11b
    rcx = t137;

    // 0x141f197aa: and cl, r9b
    rcx = t138;

    // 0x141f197ad: movzx eax, cl
    rax = t139;

    // 0x141f197b0: and eax, edi
    rax = t140;

    // 0x141f197b6: imul rbx, rax
    rbx = t141;

    // 0x141f197ba: add rbx, r8
    rbx = t142;

    // 0x141f197c7: mov r8, r15
    r8 = v6416;

    // 0x141f197ca: xor r8, rsi
    r8 = v6609;

    // 0x141f197d1: mov rcx, r8
    rcx = v6620;

    // 0x141f197d8: mov r10, r8
    r10 = v6620;

    // 0x141f197ef: mov r14, r15
    r14 = v6416;

    // 0x141f197f2: mov rdi, r15
    rdi = v6416;

    // 0x141f197f5: xor r14, r11
    r14 = v6656;

    // 0x141f197fc: mov rcx, r14
    rcx = v6669;

    // 0x141f19803: mov r8, r14
    r8 = v6669;

    // 0x141f19818: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2857;

    // 0x141f19821: mov r9, qword ptr [rbp - 0x80]
    r9 = v3346;

    // 0x141f19828: mov r15, rbx
    r15 = v6601;

    // 0x141f1982b: neg r15
    r15 = t143;

    // 0x141f19838: sub rsi, rbx
    rsi = t144;

    // 0x141f19842: imul rsi, rax
    rsi = v6738;

    // 0x141f19846: mov r12, rsi
    r12 = v6759;

    // 0x141f1986f: mov r11, rdi
    r11 = v6660;

    // 0x141f19872: mov rsi, rdi
    rsi = v6660;

    // 0x141f19875: xor r11, r10
    r11 = v6802;

    // 0x141f1987c: mov rcx, r11
    rcx = v6815;

    // 0x141f19883: mov r14, r11
    r14 = v6815;

    // 0x141f198b6: mov r11, rsi
    r11 = v6806;

    // 0x141f198c0: xor r11, r10
    r11 = v6878;

    // 0x141f198c7: mov rcx, r11
    rcx = v6900;

    // 0x141f198ce: mov r14, r11
    r14 = v6900;

    // 0x141f1990f: mov r14, rsi
    r14 = v6806;

    // 0x141f19912: xor r14, r11
    r14 = v6991;

    // 0x141f19919: mov rcx, r14
    rcx = v7002;

    // 0x141f19920: mov rax, r14
    rax = v7002;

    // 0x141f1993b: mov rcx, r15
    rcx = v6728;

    // 0x141f1993e: mov r9, r12
    r9 = v6763;

    // 0x141f19941: sub rcx, r12
    rcx = t145;

    // 0x141f19951: add r8, rcx
    r8 = t146;

    // 0x141f19962: sub r15, r12
    r15 = t147;

    // 0x141f19965: sub r15, r8
    r15 = v7114;

    // 0x141f19972: mov r13, qword ptr [rbp - 0x120]
    r13 = v3100;

    // 0x141f19979: mov r12, r13
    r12 = v7132;

    // 0x141f1997c: xor r12, r14
    r12 = t148;

    // 0x141f1997f: imul r12, r14
    r12 = t149;

    // 0x141f19983: mov rcx, r12
    rcx = v7143;

    // 0x141f19986: shr rcx, 0x3c
    rcx = t150;

    // 0x141f1998a: mov r10, r12
    r10 = v7143;

    // 0x141f1998d: shr r10, 0x20
    r10 = t151;

    // 0x141f19991: shr r10, cl
    r10 = t152;

    // 0x141f1999e: add r11, r15
    r11 = t153;

    // 0x141f199a1: xor r10, r12
    r10 = t154;

    // 0x141f199a4: imul r10, r14
    r10 = t155;

    // 0x141f199b2: mov r12, r13
    r12 = v7132;

    // 0x141f199b5: xor r12, r15
    r12 = t156;

    // 0x141f199b8: imul r12, r15
    r12 = t157;

    // 0x141f199bc: mov rcx, r12
    rcx = v7204;

    // 0x141f199bf: shr rcx, 0x3c
    rcx = t158;

    // 0x141f199c3: mov r14, r12
    r14 = v7204;

    // 0x141f199c6: shr r14, 0x20
    r14 = t159;

    // 0x141f199ca: shr r14, cl
    r14 = t160;

    // 0x141f199cd: xor r14, r12
    r14 = t161;

    // 0x141f199d0: imul r14, r15
    r14 = t162;

    // 0x141f199d4: xor r10, r14
    r10 = t163;

    // 0x141f199e1: xor rax, r10
    rax = t164;

    // 0x141f199ee: mov r12, r13
    r12 = v7132;

    // 0x141f199f1: mov rdi, r13
    rdi = v7132;

    // 0x141f199f4: xor r12, r10
    r12 = t165;

    // 0x141f199f7: imul r12, r10
    r12 = t166;

    // 0x141f199fb: mov rcx, r12
    rcx = v7273;

    // 0x141f199fe: shr rcx, 0x3c
    rcx = t167;

    // 0x141f19a02: mov r13, r12
    r13 = v7273;

    // 0x141f19a05: shr r13, 0x20
    r13 = t168;

    // 0x141f19a09: shr r13, cl
    r13 = t169;

    // 0x141f19a0c: xor r13, r12
    r13 = t170;

    // 0x141f19a0f: imul r13, r10
    r13 = t171;

    // 0x141f19a13: xor r13, r14
    r13 = t172;

    // 0x141f19a20: xor rcx, r13
    rcx = t173;

    // 0x141f19a26: mov r15, qword ptr [rbp - 0x48]
    r15 = v2876;

    // 0x141f19a39: or rcx, rax
    rcx = t174;

    // 0x141f19a3c: mov rax, qword ptr [rbp - 0xb0]
    rax = v4345;

    // 0x141f19a43: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4772;

    // 0x141f19a55: sete r10b
    r10 = t175;

    // 0x141f19a63: mov r12, rdi
    r12 = v7264;

    // 0x141f19a66: mov rdx, rdi
    rdx = v7264;

    // 0x141f19a69: xor r12, rax
    r12 = t176;

    // 0x141f19a6c: imul r12, rax
    r12 = t177;

    // 0x141f19a70: mov rcx, r12
    rcx = v7396;

    // 0x141f19a73: shr rcx, 0x3c
    rcx = t178;

    // 0x141f19a77: mov r13, r12
    r13 = v7396;

    // 0x141f19a7a: shr r13, 0x20
    r13 = t179;

    // 0x141f19a7e: shr r13, cl
    r13 = t180;

    // 0x141f19a8b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4592;

    // 0x141f19a92: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5645;

    // 0x141f19a9d: xor r13, r12
    r13 = t181;

    // 0x141f19aa0: imul r13, rax
    r13 = t182;

    // 0x141f19aa7: xor r13, r14
    r13 = t183;

    // 0x141f19abc: sete al
    rax = t184;

    // 0x141f19acf: xor rdx, rdi
    rdx = t185;

    // 0x141f19ad2: imul rdx, rdi
    rdx = t186;

    // 0x141f19ad6: mov rcx, rdx
    rcx = v7499;

    // 0x141f19ad9: shr rcx, 0x3c
    rcx = t187;

    // 0x141f19add: mov r12, rdx
    r12 = v7499;

    // 0x141f19ae0: shr r12, 0x20
    r12 = t188;

    // 0x141f19ae4: shr r12, cl
    r12 = t189;

    // 0x141f19ae7: xor r12, rdx
    r12 = t190;

    // 0x141f19aea: imul r12, rdi
    r12 = t191;

    // 0x141f19aee: xor r12, r14
    r12 = t192;

    // 0x141f19af8: mov rcx, r12
    rcx = v7539;

    // 0x141f19afb: sub rcx, rbx
    rcx = t193;

    // 0x141f19afe: sub rcx, r9
    rcx = t194;

    // 0x141f19b01: sub rcx, r11
    rcx = v7567;

    // 0x141f19b04: sub rcx, r8
    rcx = v7575;

    // 0x141f19b11: add rdi, rcx
    rdi = t195;

    // 0x141f19b14: add rbx, qword ptr [rbp - 0x138]
    rbx = t196;

    // 0x141f19b1b: add rbx, r9
    rbx = t197;

    // 0x141f19b1e: add rbx, r8
    rbx = v7609;

    // 0x141f19b21: add rbx, r11
    rbx = v7617;

    // 0x141f19b28: mov r12, rax
    r12 = v7483;

    // 0x141f19b2b: add rbx, rdi
    rbx = v7625;

    // 0x141f19b38: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2805;

    // 0x141f19b3f: imul rsi, r11
    rsi = t198;

    // 0x141f19b43: mov r13, qword ptr [rbp - 0x40]
    r13 = v4700;

    // 0x141f19b47: add rsi, r13
    rsi = t199;

    // 0x141f19b4a: imul rsi, qword ptr [rbp - 0x30]
    rsi = t200;

    // 0x141f19b4f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2857;

    // 0x141f19b5e: mov r15, qword ptr [rbp - 0x140]
    r15 = v6806;

    // 0x141f19b65: mov rdi, r15
    rdi = v7688;

    // 0x141f19b6b: mov r10, r13
    r10 = v7655;

    // 0x141f19b6e: sub r10, rsi
    r10 = t201;

    // 0x141f19b71: add rdi, r10
    rdi = v7701;

    // 0x141f19b74: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7709;

    // 0x141f19b79: mov r14, qword ptr [rbp - 0x38]
    r14 = v4660;

    // 0x141f19b7d: add r14, r11
    r14 = t202;

    // 0x141f19b80: sub r14, rsi
    r14 = t203;

    // 0x141f19b83: sub r14, rdi
    r14 = t204;

    // 0x141f19b90: add r14, rax
    r14 = t205;

    // 0x141f19b9b: mov r8, r15
    r8 = v7688;

    // 0x141f19ba1: add r8, r10
    r8 = v7701;

    // 0x141f19bae: imul r10, r11
    r10 = t206;

    // 0x141f19bce: sub r8, rdi
    r8 = t207;

    // 0x141f19bd1: add r10, r13
    r10 = t208;

    // 0x141f19bd4: sub r10, rsi
    r10 = t209;

    // 0x141f19bd7: sub r10, rdi
    r10 = t210;

    // 0x141f19bda: add rsi, rax
    rsi = t211;

    // 0x141f19bdd: add rsi, rdi
    rsi = t212;

    // 0x141f19be0: mov rdi, r14
    rdi = v7749;

    // 0x141f19be3: imul rdi, qword ptr [rbp - 0x18]
    rdi = t213;

    // 0x141f19be8: sub r8, rdi
    r8 = t214;

    // 0x141f19beb: sub r14, rdi
    r14 = t215;

    // 0x141f19bee: sub r10, rdi
    r10 = t216;

    // 0x141f19bf1: add rsi, rdi
    rsi = t217;

    // 0x141f19bf4: imul r8, qword ptr [rbp - 0x60]
    r8 = v7880;

    // 0x141f19bf9: sub r14, r8
    r14 = t218;

    // 0x141f19bfc: sub r10, r8
    r10 = t219;

    // 0x141f19bff: add rsi, r8
    rsi = t220;

    // 0x141f19c02: mov r11, qword ptr [rbp - 0x58]
    r11 = v7092;

    // 0x141f19c0a: sub r10, r14
    r10 = v7924;

    // 0x141f19c0d: add rsi, r14
    rsi = v7932;

    // 0x141f19c10: mov r9, qword ptr [rbp - 0x10]
    r9 = v7340;

    // 0x141f19c1b: or r9, r12
    r9 = v7637;

    // 0x141f19c22: add rsi, r10
    rsi = v7954;

    // 0x141f19c25: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6438;

    // 0x141f19c2c: or rcx, qword ptr [rbp - 0x150]
    rcx = t221;

    // 0x141f19c33: mov dil, byte ptr [rbp - 6]
    rdi = t222;

    // 0x141f19c3a: or dil, al
    rdi = t223;

    // 0x141f19c4a: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v2831;

    // 0x141f19c51: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2818;

    // 0x141f19c58: sub r8, rdi
    r8 = t224;

    // 0x141f19c5b: mov rax, r9
    rax = v7975;

    // 0x141f19c5e: or rax, r11
    rax = v7940;

    // 0x141f19c61: mov r13, rax
    r13 = v8046;

    // 0x141f19c68: or rcx, qword ptr [rbp - 0x160]
    rcx = t225;

    // 0x141f19c79: lea r11, [rax + rbx - 0x5219d]
    r11 = t226;

    // 0x141f19c88: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x141f19c96: setne al
    rax = t227;

    // 0x141f19c99: or al, r10b
    rax = t227;

    // 0x141f19c9c: movzx eax, al
    rax = t228;

    // 0x141f19ca3: and esi, eax
    rsi = t229;

    // 0x141f19ca5: or rsi, r13
    rsi = v8128;

    // 0x141f19ca8: imul rsi, r8
    rsi = t230;

    // 0x141f19cac: add rsi, rdi
    rsi = t231;

    // 0x141f19cb3: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4519;

    // 0x141f19cc5: add rsi, rdi
    rsi = v8032;

    // 0x141f19ccc: mov r8, rcx
    r8 = v8088;

    // 0x141f19ccf: mov rax, r15
    rax = v7688;

    // 0x141f19cd2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2934;

    // 0x141f19cd9: sub rax, rsi
    rax = t232;

    // 0x141f19ce0: add rax, rsi
    rax = v8213;

    // 0x141f19ce3: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v2942;

    // 0x141f19cea: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4502;

    // 0x141f19cee: sub rcx, rsi
    rcx = t233;

    // 0x141f19cf5: add rcx, rsi
    rcx = v8235;

    // 0x141f19cfc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3497;

    // 0x141f19d03: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v2968;

    // 0x141f19d0a: sub rsi, r10
    rsi = v8270;

    // 0x141f19d0d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3464;

    // 0x141f19d14: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2981;

    // 0x141f19d1b: sbb rdi, r9
    rdi = v8282;

    // 0x141f19d25: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2876;

    // 0x141f19d3a: add rsi, r10
    rsi = v8272;

    // 0x141f19d52: mov rcx, r8
    rcx = v8209;

    // 0x141f19d55: mov rdx, r15
    rdx = v7688;

    // 0x141f19d58: mov rax, r15
    rax = v7688;

    // 0x141f19d5b: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v3020;

    // 0x141f19d62: or rax, r15
    rax = v8402;

    // 0x141f19d65: lea rdi, [rdx + r15]
    rdi = v8402;

    // 0x141f19d69: mov rsi, rdi
    rsi = v8411;

    // 0x141f19d6c: sub rsi, rax
    rsi = t234;

    // 0x141f19d6f: mov r8, r15
    r8 = v8402;

    // 0x141f19d7c: and r8, r11
    r8 = t235;

    // 0x141f19d7f: mov r9, rdi
    r9 = v8411;

    // 0x141f19d82: and r9, r11
    r9 = t236;

    // 0x141f19d85: mov rax, rdx
    rax = v8398;

    // 0x141f19d8c: mov r10, r15
    r10 = v8402;

    // 0x141f19d8f: shr r10, 0x29
    r10 = t237;

    // 0x141f19d95: or ebx, r10d
    rbx = t238;

    // 0x141f19d9b: adc eax, r10d
    rax = t239;

    // 0x141f19d9e: mov r8, r11
    r8 = v8425;

    // 0x141f19da1: and r8, rsi
    r8 = t240;

    // 0x141f19da7: sbb eax, ebx
    rax = t241;

    // 0x141f19da9: shl rax, 0x29
    rax = t242;

    // 0x141f19dad: or rax, r8
    rax = t243;

    // 0x141f19db0: mov r8, rax
    r8 = v8521;

    // 0x141f19db3: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v2994;

    // 0x141f19dba: sub r8, r14
    r8 = t244;

    // 0x141f19dbd: mov r13, qword ptr [rbp - 0x68]
    r13 = v6166;

    // 0x141f19dc1: imul r8, r13
    r8 = v8532;

    // 0x141f19dc5: add r14, r8
    r14 = t245;

    // 0x141f19dd2: imul r9, rax
    r9 = t246;

    // 0x141f19dd6: sub r9, r14
    r9 = t247;

    // 0x141f19dd9: imul r9, qword ptr [rbp - 0x18]
    r9 = t248;

    // 0x141f19dde: mov r10, rdx
    r10 = v8398;

    // 0x141f19dee: and rdi, r12
    rdi = t249;

    // 0x141f19df5: mov r11, r15
    r11 = v8402;

    // 0x141f19df8: shr r11, 0x23
    r11 = t250;

    // 0x141f19dfe: or ebx, r11d
    rbx = t251;

    // 0x141f19e04: adc edx, r11d
    rdx = t252;

    // 0x141f19e07: and rsi, r12
    rsi = t253;

    // 0x141f19e0d: sbb edx, ebx
    rdx = t254;

    // 0x141f19e0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8251;

    // 0x141f19e1a: shl rdx, 0x23
    rdx = t255;

    // 0x141f19e1e: sub rsi, r14
    rsi = t256;

    // 0x141f19e21: add rsi, rdx
    rsi = t257;

    // 0x141f19e24: lea rdx, [r14 + r9]
    rdx = t258;

    // 0x141f19e28: sub rsi, r9
    rsi = t259;

    // 0x141f19e2b: add r9, r8
    r9 = t260;

    // 0x141f19e2e: mov r11, qword ptr [rbp - 0x60]
    r11 = v6746;

    // 0x141f19e32: imul rsi, r11
    rsi = v8695;

    // 0x141f19e36: add rdx, rsi
    rdx = t261;

    // 0x141f19e39: add r9, rsi
    r9 = t262;

    // 0x141f19e3c: neg r9
    r9 = t263;

    // 0x141f19e44: add r9, rdx
    r9 = v8717;

    // 0x141f19e55: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3007;

    // 0x141f19e5d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5535;

    // 0x141f19e67: mov r12, qword ptr [rbp - 0x30]
    r12 = v6021;

    // 0x141f19e6b: imul rsi, r12
    rsi = t264;

    // 0x141f19e6f: add rsi, rdx
    rsi = t265;

    // 0x141f19e72: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6277;

    // 0x141f19e76: mov rdx, rcx
    rdx = v8796;

    // 0x141f19e79: sub rdx, rsi
    rdx = t266;

    // 0x141f19e7c: mov r10, rdx
    r10 = v8800;

    // 0x141f19e7f: imul r10, r13
    r10 = v8808;

    // 0x141f19e91: sub r8, rsi
    r8 = t266;

    // 0x141f19e94: sub r8, r10
    r8 = t267;

    // 0x141f19e97: mov r9, qword ptr [rbp - 0x18]
    r9 = v6579;

    // 0x141f19e9b: imul r8, r9
    r8 = t268;

    // 0x141f19e9f: lea rdi, [r10 + r8]
    rdi = t269;

    // 0x141f19ea3: sub rdx, rdi
    rdx = t270;

    // 0x141f19ea6: add rdi, rsi
    rdi = t271;

    // 0x141f19eb7: sub rbx, rsi
    rbx = t266;

    // 0x141f19eba: sub r14, rsi
    r14 = t266;

    // 0x141f19ebd: sub rbx, r10
    rbx = t272;

    // 0x141f19ec0: sub r14, r10
    r14 = t273;

    // 0x141f19ec3: sub rbx, r8
    rbx = t274;

    // 0x141f19ec6: sub r14, r8
    r14 = t275;

    // 0x141f19ec9: mov r10, r11
    r10 = v8711;

    // 0x141f19ecc: imul rdx, r11
    rdx = v8844;

    // 0x141f19ed0: add rdi, rdx
    rdi = t276;

    // 0x141f19ed3: sub rbx, rdx
    rbx = t277;

    // 0x141f19ed6: sub r14, rdx
    r14 = t278;

    // 0x141f19ed9: mov r11, qword ptr [rbp - 0x58]
    r11 = v7092;

    // 0x141f19ee1: add rdi, rbx
    rdi = v8920;

    // 0x141f19ee4: sub r14, rbx
    r14 = v8936;

    // 0x141f19ee7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7975;

    // 0x141f19eef: add r14, rdi
    r14 = v8950;

    // 0x141f19efc: imul rdx, rax
    rdx = t279;

    // 0x141f19f00: sub rax, r15
    rax = t280;

    // 0x141f19f03: imul rax, r13
    rax = v8986;

    // 0x141f19f07: add r15, rax
    r15 = t281;

    // 0x141f19f0a: sub rdx, r15
    rdx = t282;

    // 0x141f19f0d: mov r8, r9
    r8 = v8836;

    // 0x141f19f10: imul rdx, r9
    rdx = t283;

    // 0x141f19f14: mov rsi, r11
    rsi = v8944;

    // 0x141f19f17: or rsi, r10
    rsi = v8914;

    // 0x141f19f1a: mov r9, r10
    r9 = v8914;

    // 0x141f19f1d: add rax, rdx
    rax = t284;

    // 0x141f19f20: neg rax
    rax = t285;

    // 0x141f19f23: imul rax, rsi
    rax = v9039;

    // 0x141f19f27: mov r10, rcx
    r10 = v8796;

    // 0x141f19f2a: sub r10, r15
    r10 = t286;

    // 0x141f19f2d: lea rsi, [r15 + rdx]
    rsi = t287;

    // 0x141f19f31: sub r10, rdx
    r10 = t288;

    // 0x141f19f34: add rsi, rax
    rsi = t289;

    // 0x141f19f37: sub r10, rax
    r10 = t290;

    // 0x141f19f3e: add r10, rsi
    r10 = v9071;

    // 0x141f19f5e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3035;

    // 0x141f19f65: add rdx, qword ptr [rbp - 0x108]
    rdx = t291;

    // 0x141f19f6f: or r13, r8
    r13 = t292;

    // 0x141f19f79: or r13, r12
    r13 = t293;

    // 0x141f19f7c: or r13, r11
    r13 = v9174;

    // 0x141f19f7f: imul rdx, r13
    rdx = t294;

    // 0x141f19f83: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4679;

    // 0x141f19f8a: sub rsi, rdx
    rsi = t295;

    // 0x141f19f91: add rdx, rax
    rdx = t296;

    // 0x141f19f94: add rdx, rsi
    rdx = v9206;

    // 0x141f19f9e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3048;

    // 0x141f19fa5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4471;

    // 0x141f19fac: sub rsi, rdx
    rsi = t297;

    // 0x141f19fb3: add rsi, rdx
    rsi = v9233;

    // 0x141f19fbd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4700;

    // 0x141f19fc1: add rdx, qword ptr [rbp - 0xf8]
    rdx = t298;

    // 0x141f19fc8: imul rdx, r13
    rdx = t299;

    // 0x141f19fcc: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4719;

    // 0x141f19fd3: sub rax, rdx
    rax = t300;

    // 0x141f19fd6: add rdx, qword ptr [rbp - 0xc0]
    rdx = t301;

    // 0x141f19fe1: add rdx, rax
    rdx = v9292;

    // 0x141f19fe8: mov rdi, r12
    rdi = v8782;

    // 0x141f19feb: mov r11, r12
    r11 = v8782;

    // 0x141f19fee: mov r10, qword ptr [rbp - 0x128]
    r10 = v3074;

    // 0x141f1a011: mov rax, rdi
    rax = v9329;

    // 0x141f1a017: mov r15, rax
    r15 = v9343;

    // 0x141f1a01a: add rdx, rcx
    rdx = v9335;

    // 0x141f1a01d: mov r9, qword ptr [rbp - 0x130]
    r9 = v3087;

    // 0x141f1a02c: add r8, rdx
    r8 = v9350;

    // 0x141f1a02f: add r15, r10
    r15 = v9327;

    // 0x141f1a04d: mov rax, rdi
    rax = v9329;

    // 0x141f1a053: mov r12, rax
    r12 = v9402;

    // 0x141f1a05a: add rdx, rcx
    rdx = v9394;

    // 0x141f1a061: add r11, rdx
    r11 = v9420;

    // 0x141f1a064: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8294;

    // 0x141f1a068: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3155;

    // 0x141f1a071: sub r12, r10
    r12 = v9407;

    // 0x141f1a074: mov r13, r11
    r13 = v9432;

    // 0x141f1a077: sbb r13, r9
    r13 = v9459;

    // 0x141f1a07a: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x141f1a081: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8366;

    // 0x141f1a08f: add r12, qword ptr [rbp - 0x1e0]
    r12 = v3539;

    // 0x141f1a09d: mov rdx, r13
    rdx = v9492;

    // 0x141f1a0a8: add r15, rbx
    r15 = v9506;

    // 0x141f1a0ae: mov sil, byte ptr [rbp - 3]
    rsi = t302;

    // 0x141f1a0b2: and sil, byte ptr [rbp - 4]
    rsi = t303;

    // 0x141f1a0b6: and sil, byte ptr [rbp - 5]
    rsi = t304;

    // 0x141f1a0ba: movzx r10d, sil
    r10 = t305;

    // 0x141f1a0be: and r10d, ecx
    r10 = t306;

    // 0x141f1a0c3: mov rcx, rbx
    rcx = v9506;

    // 0x141f1a0ce: sbb rsi, rdx
    rsi = v9571;

    // 0x141f1a0d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8347;

    // 0x141f1a0df: mov r9, qword ptr [rbp - 0x20]
    r9 = v9402;

    // 0x141f1a0e3: sub r9, rbx
    r9 = v9594;

    // 0x141f1a0ea: sbb r11, rdx
    r11 = v9432;

    // 0x141f1a0ed: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8745;

    // 0x141f1a0f8: mov rdx, rax
    rdx = v9469;

    // 0x141f1a0fb: mov rbx, r11
    rbx = v9615;

    // 0x141f1a106: add r15, r10
    r15 = v9644;

    // 0x141f1a10c: mov rax, qword ptr [rbp - 0x50]
    rax = v8294;

    // 0x141f1a113: mov r9, r10
    r9 = v9644;

    // 0x141f1a119: sbb rdi, rbx
    rdi = v9554;

    // 0x141f1a123: sub rcx, r10
    rcx = v9563;

    // 0x141f1a126: sbb rsi, rbx
    rsi = v9573;

    // 0x141f1a129: add rcx, r12
    rcx = v9484;

    // 0x141f1a137: add r15, rcx
    r15 = v9738;

    // 0x141f1a13d: mov r14, rdx
    r14 = v9636;

    // 0x141f1a140: mov rax, qword ptr [rbp - 0x70]
    rax = v9091;

    // 0x141f1a15a: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6789;

    // 0x141f1a163: sub r9, rcx
    r9 = v9675;

    // 0x141f1a166: sbb rdi, rsi
    rdi = v9683;

    // 0x141f1a169: mov rax, r14
    rax = v9758;

    // 0x141f1a16c: mov r14, qword ptr [rbp - 0x88]
    r14 = v9214;

    // 0x141f1a17a: mov r12, qword ptr [rbp - 0x20]
    r12 = v9596;

    // 0x141f1a17e: add r9, r12
    r9 = v9831;

    // 0x141f1a184: mov r14, qword ptr [rbp - 0xf0]
    r14 = v9249;

    // 0x141f1a19a: add r15, r9
    r15 = v9866;

    // 0x141f1a1aa: mov rax, qword ptr [rbp - 0x128]
    rax = v3074;

    // 0x141f1a1c2: add rdx, r14
    rdx = v9890;

    // 0x141f1a1c5: mov r14, qword ptr [rbp - 0x130]
    r14 = v3087;

    // 0x141f1a1d0: add r14, rdx
    r14 = v9901;

    // 0x141f1a1d3: add rax, r12
    rax = v9831;

    // 0x141f1a1d9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9304;

    // 0x141f1a1dd: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141f1a1ec: sub rax, r10
    rax = v9923;

    // 0x141f1a1ef: sbb r14, rbx
    r14 = v9931;

    // 0x141f1a1f2: sub rax, rcx
    rax = v9954;

    // 0x141f1a1f5: sbb r14, rsi
    r14 = v9962;

    // 0x141f1a1f8: sub rax, r9
    rax = v9970;

    // 0x141f1a1fb: sbb r14, rdi
    r14 = v9978;

    // 0x141f1a1fe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8321;

    // 0x141f1a20a: add rax, r15
    rax = v9870;

    // 0x141f1a220: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3100;

    // 0x141f1a227: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3805;

    // 0x141f1a22e: add rcx, rdx
    rcx = t307;

    // 0x141f1a231: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6021;

    // 0x141f1a235: mov rax, rbx
    rax = v10062;

    // 0x141f1a238: imul rax, rcx
    rax = t308;

    // 0x141f1a23c: sub rdx, rax
    rdx = t309;

    // 0x141f1a23f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7368;

    // 0x141f1a246: add rdx, rdi
    rdx = v10070;

    // 0x141f1a249: imul rdx, qword ptr [rbp - 0x90]
    rdx = t310;

    // 0x141f1a251: sub rcx, rax
    rcx = t311;

    // 0x141f1a254: sub rcx, rdx
    rcx = t312;

    // 0x141f1a25c: add rax, qword ptr [rbp - 0x78]
    rax = t313;

    // 0x141f1a260: add rax, rdx
    rax = t314;

    // 0x141f1a263: add rax, rcx
    rax = v10120;

    // 0x141f1a26e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5904;

    // 0x141f1a275: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6511;

    // 0x141f1a27c: sub rdx, rcx
    rdx = t315;

    // 0x141f1a289: add rax, rdx
    rax = t316;

    // 0x141f1a28c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6579;

    // 0x141f1a290: imul rax, r8
    rax = t317;

    // 0x141f1a294: add rax, rcx
    rax = t318;

    // 0x141f1a297: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7042;

    // 0x141f1a29e: sub rdx, rax
    rdx = t319;

    // 0x141f1a2ab: add rcx, rdx
    rcx = t320;

    // 0x141f1a2ae: mov r10, qword ptr [rbp - 0x58]
    r10 = v7092;

    // 0x141f1a2b6: sub rdi, rax
    rdi = t321;

    // 0x141f1a2b9: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2792;

    // 0x141f1a2c0: sub rdi, rcx
    rdi = v10209;

    // 0x141f1a2c3: sub rdi, rsi
    rdi = t322;

    // 0x141f1a2d0: add rdx, rdi
    rdx = t323;

    // 0x141f1a2d3: add rax, rsi
    rax = t324;

    // 0x141f1a2d6: add rax, rcx
    rax = v10245;

    // 0x141f1a2e3: add rcx, rax
    rcx = t325;

    // 0x141f1a2e6: mov r11, qword ptr [rbp - 0x10]
    r11 = v7975;

    // 0x141f1a2ee: add rcx, rdx
    rcx = v10263;

    // 0x141f1a329: add rax, qword ptr [rbp - 0xb0]
    rax = t326;

    // 0x141f1a338: mov r9, qword ptr [rbp - 0x100]
    r9 = v2955;

    // 0x141f1a34f: add rdx, rax
    rdx = v10352;

    // 0x141f1a35c: mov rsi, rbx
    rsi = v10062;

    // 0x141f1a35f: imul rcx, rbx
    rcx = t327;

    // 0x141f1a375: add rax, rcx
    rax = t328;

    // 0x141f1a378: imul rax, qword ptr [rbp - 0x68]
    rax = v10389;

    // 0x141f1a37d: sub rcx, rax
    rcx = t329;

    // 0x141f1a38a: add rdx, rcx
    rdx = t330;

    // 0x141f1a38d: imul rdx, r8
    rdx = t331;

    // 0x141f1a391: sub rcx, rdx
    rcx = t332;

    // 0x141f1a39e: add rdi, rcx
    rdi = t333;

    // 0x141f1a3a1: imul rdi, qword ptr [rbp - 0x60]
    rdi = v10433;

    // 0x141f1a3b0: imul rsi, r8
    rsi = t334;

    // 0x141f1a3b4: sub rcx, rdi
    rcx = t335;

    // 0x141f1a3b7: add r8, rcx
    r8 = t336;

    // 0x141f1a3be: sub rcx, r8
    rcx = v10451;

    // 0x141f1a3c1: mov r10, r8
    r10 = v10467;

    // 0x141f1a3ce: add r8, rcx
    r8 = t337;

    // 0x141f1a3d5: add rsi, r9
    rsi = t338;

    // 0x141f1a3d8: add rsi, rax
    rsi = t339;

    // 0x141f1a3db: add rsi, rdx
    rsi = t340;

    // 0x141f1a3de: add rsi, rdi
    rsi = t341;

    // 0x141f1a3e1: add rsi, r10
    rsi = v10519;

    // 0x141f1a3e4: add rsi, r8
    rsi = v10527;

    // 0x141f1a3f1: add rax, rsi
    rax = t342;

    // 0x141f1a3f4: add rax, qword ptr [rbp - 0xc8]
    rax = t343;

    // 0x141f1a402: pop rbp
    rbp = v2057;

    // 0x1403fdd29: mov rsp, r12
    rsp = v9941;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7986;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8146;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8190;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8227;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8657;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9623;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8972;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9760;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9818;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9849;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9939;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10128;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10593;

    // 0x14014ff7b: mov rax, rcx
    rax = v10587;

    // 0x14014ff88: mov r10, rsi
    r10 = v10721;

    // 0x14014ff8b: imul r10, r8
    r10 = t344;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10729;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t345;

    // 0x14014ff96: mov rcx, r10
    rcx = v10729;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t346;

    // 0x14014ff9d: shr rbx, cl
    rbx = t347;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10643;

    // 0x14014ffa3: xor rbx, r10
    rbx = t348;

    // 0x14014ffa6: imul rbx, r8
    rbx = t349;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t350;

    // 0x14014ffad: shl rax, 0x30
    rax = t351;

    // 0x14014ffb1: or rax, r9
    rax = t352;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t353;

    // 0x14014ffc9: neg rcx
    rcx = t354;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t355;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t356;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t357;

    // 0x14014fff8: imul rdx, rbx
    rdx = t358;

    // 0x140150003: sub r9, rdx
    r9 = t359;

    // 0x140150006: mov rdx, rax
    rdx = v10785;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t360;
    *(uint8_t*)0x7fff001fee4e = t361;
    *(uint8_t*)0x7fff001fee4d = t362;
    *(uint8_t*)0x7fff001fee4c = t363;
    *(uint8_t*)0x7fff001fee4b = t364;
    *(uint8_t*)0x7fff001fee4a = t365;
    *(uint8_t*)0x7fff001fee49 = t366;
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
    *(uint8_t*)0x7fff001fee77 = t367;
    *(uint8_t*)0x7fff001fee76 = t368;
    *(uint8_t*)0x7fff001fee75 = t369;
    *(uint8_t*)0x7fff001fee74 = t370;
    *(uint8_t*)0x7fff001fee73 = t371;
    *(uint8_t*)0x7fff001fee72 = t372;
    *(uint8_t*)0x7fff001fee71 = t373;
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
    *(uint8_t*)0x7fff001fee97 = t374;
    *(uint8_t*)0x7fff001fee96 = t375;
    *(uint8_t*)0x7fff001fee95 = t376;
    *(uint8_t*)0x7fff001fee94 = t377;
    *(uint8_t*)0x7fff001fee93 = t378;
    *(uint8_t*)0x7fff001fee92 = t379;
    *(uint8_t*)0x7fff001fee91 = t380;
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
    *(uint8_t*)0x7fff001feecf = t381;
    *(uint8_t*)0x7fff001feece = t382;
    *(uint8_t*)0x7fff001feecd = t383;
    *(uint8_t*)0x7fff001feecc = t384;
    *(uint8_t*)0x7fff001feecb = t385;
    *(uint8_t*)0x7fff001feeca = t386;
    *(uint8_t*)0x7fff001feec9 = t387;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t388;
    *(uint8_t*)0x7fff001fee26 = t389;
    *(uint8_t*)0x7fff001fee25 = t390;
    *(uint8_t*)0x7fff001fee24 = t391;
    *(uint8_t*)0x7fff001fee23 = t392;
    *(uint8_t*)0x7fff001fee22 = t393;
    *(uint8_t*)0x7fff001fee21 = t394;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t402;
    *(uint8_t*)0x7fff001fef3e = t403;
    *(uint8_t*)0x7fff001fef3d = t404;
    *(uint8_t*)0x7fff001fef3c = t405;
    *(uint8_t*)0x7fff001fef3b = t406;
    *(uint8_t*)0x7fff001fef3a = t407;
    *(uint8_t*)0x7fff001fef39 = t408;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t409;
    *(uint8_t*)0x7fff001fef46 = t410;
    *(uint8_t*)0x7fff001fef45 = t411;
    *(uint8_t*)0x7fff001fef44 = t412;
    *(uint8_t*)0x7fff001fef43 = t413;
    *(uint8_t*)0x7fff001fef42 = t414;
    *(uint8_t*)0x7fff001fef41 = t415;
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
    *(uint8_t*)0x7fff001fef67 = t416;
    *(uint8_t*)0x7fff001fef66 = t417;
    *(uint8_t*)0x7fff001fef65 = t418;
    *(uint8_t*)0x7fff001fef64 = t419;
    *(uint8_t*)0x7fff001fef63 = t420;
    *(uint8_t*)0x7fff001fef62 = t421;
    *(uint8_t*)0x7fff001fef61 = t422;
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
    *(uint8_t*)0x7fff001fef97 = t423;
    *(uint8_t*)0x7fff001fef96 = t424;
    *(uint8_t*)0x7fff001fef95 = t425;
    *(uint8_t*)0x7fff001fef94 = t426;
    *(uint8_t*)0x7fff001fef93 = t427;
    *(uint8_t*)0x7fff001fef92 = t428;
    *(uint8_t*)0x7fff001fef91 = t429;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t430;
    *(uint8_t*)0x7fff001fef9e = t431;
    *(uint8_t*)0x7fff001fef9d = t432;
    *(uint8_t*)0x7fff001fef9c = t433;
    *(uint8_t*)0x7fff001fef9b = t434;
    *(uint8_t*)0x7fff001fef9a = t435;
    *(uint8_t*)0x7fff001fef99 = t436;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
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

    // 0x140400a23: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14255c8a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14255c8b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f18b67: push rbp
    *(uint8_t*)0x7fff001fee37 = t416;
    *(uint8_t*)0x7fff001fee36 = t417;
    *(uint8_t*)0x7fff001fee35 = t418;
    *(uint8_t*)0x7fff001fee34 = t419;
    *(uint8_t*)0x7fff001fee33 = t420;
    *(uint8_t*)0x7fff001fee32 = t421;
    *(uint8_t*)0x7fff001fee31 = t422;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f18b76: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x43;
    *(uint8_t*)0x7fff001fecfe = 0x41;
    *(uint8_t*)0x7fff001fecfd = 0x79;
    *(uint8_t*)0x7fff001fecfc = 0x27;
    *(uint8_t*)0x7fff001fecfb = 0x38;
    *(uint8_t*)0x7fff001fecfa = 0x53;
    *(uint8_t*)0x7fff001fecf9 = 0xe2;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x141f18b82: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t444;
    *(uint8_t*)0x7fff001fed76 = t445;
    *(uint8_t*)0x7fff001fed75 = t446;
    *(uint8_t*)0x7fff001fed74 = t447;
    *(uint8_t*)0x7fff001fed73 = t448;
    *(uint8_t*)0x7fff001fed72 = t449;
    *(uint8_t*)0x7fff001fed71 = t450;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x141f18b8e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t451;
    *(uint8_t*)0x7fff001fed6e = t452;
    *(uint8_t*)0x7fff001fed6d = t453;
    *(uint8_t*)0x7fff001fed6c = t454;
    *(uint8_t*)0x7fff001fed6b = t455;
    *(uint8_t*)0x7fff001fed6a = t456;
    *(uint8_t*)0x7fff001fed69 = t457;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x141f18b9a: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v2831;

    // 0x141f18ba9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x141f18bc2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd71c268f17469758;

    // 0x141f18c24: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t458;
    *(uint8_t*)0x7fff001fec8e = t459;
    *(uint8_t*)0x7fff001fec8d = t460;
    *(uint8_t*)0x7fff001fec8c = t461;
    *(uint8_t*)0x7fff001fec8b = t462;
    *(uint8_t*)0x7fff001fec8a = t463;
    *(uint8_t*)0x7fff001fec89 = t464;
    *(uint64_t*)0x7fff001fec88 = v2942;

    // 0x141f18c33: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2955;

    // 0x141f18c42: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2968;

    // 0x141f18c51: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2981;

    // 0x141f18c60: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t465;
    *(uint8_t*)0x7fff001fec5e = t466;
    *(uint8_t*)0x7fff001fec5d = t467;
    *(uint8_t*)0x7fff001fec5c = t468;
    *(uint8_t*)0x7fff001fec5b = t469;
    *(uint8_t*)0x7fff001fec5a = t470;
    *(uint8_t*)0x7fff001fec59 = t471;
    *(uint64_t*)0x7fff001fec58 = v2994;

    // 0x141f18c6f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3007;

    // 0x141f18c7b: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t472;
    *(uint8_t*)0x7fff001fec6e = t473;
    *(uint8_t*)0x7fff001fec6d = t474;
    *(uint8_t*)0x7fff001fec6c = t475;
    *(uint8_t*)0x7fff001fec6b = t476;
    *(uint8_t*)0x7fff001fec6a = t477;
    *(uint8_t*)0x7fff001fec69 = t478;
    *(uint64_t*)0x7fff001fec68 = v3020;

    // 0x141f18c92: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t479;
    *(uint8_t*)0x7fff001fedae = t480;
    *(uint8_t*)0x7fff001fedad = t481;
    *(uint8_t*)0x7fff001fedac = t482;
    *(uint8_t*)0x7fff001fedab = t483;
    *(uint8_t*)0x7fff001fedaa = t484;
    *(uint8_t*)0x7fff001feda9 = t485;
    *(uint64_t*)0x7fff001feda8 = v3035;

    // 0x141f18ca1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t486;
    *(uint8_t*)0x7fff001fed1e = t487;
    *(uint8_t*)0x7fff001fed1d = t488;
    *(uint8_t*)0x7fff001fed1c = t489;
    *(uint8_t*)0x7fff001fed1b = t490;
    *(uint8_t*)0x7fff001fed1a = t491;
    *(uint8_t*)0x7fff001fed19 = t492;
    *(uint64_t*)0x7fff001fed18 = v3048;

    // 0x141f18cb0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t493;
    *(uint8_t*)0x7fff001fed3e = t494;
    *(uint8_t*)0x7fff001fed3d = t495;
    *(uint8_t*)0x7fff001fed3c = t496;
    *(uint8_t*)0x7fff001fed3b = t497;
    *(uint8_t*)0x7fff001fed3a = t498;
    *(uint8_t*)0x7fff001fed39 = t499;
    *(uint64_t*)0x7fff001fed38 = v3061;

    // 0x141f18cbf: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3074;

    // 0x141f18cce: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3087;

    // 0x141f18cdd: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t500;
    *(uint8_t*)0x7fff001fed16 = t501;
    *(uint8_t*)0x7fff001fed15 = t502;
    *(uint8_t*)0x7fff001fed14 = t503;
    *(uint8_t*)0x7fff001fed13 = t504;
    *(uint8_t*)0x7fff001fed12 = t505;
    *(uint8_t*)0x7fff001fed11 = t506;
    *(uint64_t*)0x7fff001fed10 = v3100;

    // 0x141f18ce4: mov qword ptr [rdx + rbx], rsi
    *(uint8_t*)0x7fff001fec37 = 0x34;
    *(uint8_t*)0x7fff001fec36 = 0xb1;
    *(uint8_t*)0x7fff001fec35 = 0xa;
    *(uint8_t*)0x7fff001fec34 = 0x82;
    *(uint8_t*)0x7fff001fec33 = 0xb0;
    *(uint8_t*)0x7fff001fec32 = 0x6b;
    *(uint8_t*)0x7fff001fec31 = 0x8;
    *(uint64_t*)0x7fff001fec30 = v2926;

    // 0x141f18cf2: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x74eb0abbbf2338b7;

    // 0x141f18d05: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x74eb0abbbf2338b8;

    // 0x141f18d19: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3155;

    // 0x141f18d47: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2876;

    // 0x141f18d6c: cmp r8, rsi
    *(bytes<0>*)<sym> = t507;

    // 0x141f18d6f: adc r9d, 0
    *(bytes<0>*)<sym> = t508;

    // 0x141f18d8b: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x9c57d9147f19245;

    // 0x141f18d8e: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141f18d9e: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x9c57d9147f19246;

    // 0x141f18da4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3346;

    // 0x141f18dab: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t509;
    *(uint8_t*)0x7fff001feda6 = t510;
    *(uint8_t*)0x7fff001feda5 = t511;
    *(uint8_t*)0x7fff001feda4 = t512;
    *(uint8_t*)0x7fff001feda3 = t513;
    *(uint8_t*)0x7fff001feda2 = t514;
    *(uint8_t*)0x7fff001feda1 = t515;
    *(uint64_t*)0x7fff001feda0 = v2934;

    // 0x141f18dcf: cmp rsi, r11
    *(bytes<0>*)<sym> = t516;

    // 0x141f18dd2: adc r9d, 0
    *(bytes<0>*)<sym> = t517;

    // 0x141f18dff: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3464;

    // 0x141f18e28: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v3497;

    // 0x141f18e43: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3539;

    // 0x141f18e64: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3581;

    // 0x141f18e79: movdqu xmmword ptr [rsi + rdx], xmm2
    *(uint8_t*)0x15b = 0x0;
    *(uint8_t*)0x15a = 0x0;
    *(uint8_t*)0x159 = 0x0;
    *(uint8_t*)0x158 = 0x0;
    *(uint8_t*)0x157 = 0x0;
    *(uint8_t*)0x156 = 0x0;
    *(uint8_t*)0x155 = 0x0;
    *(uint8_t*)0x154 = 0x0;
    *(uint8_t*)0x153 = 0x0;
    *(uint8_t*)0x152 = 0x0;
    *(uint8_t*)0x151 = 0x0;
    *(uint8_t*)0x150 = 0x0;
    *(uint8_t*)0x14f = 0x0;
    *(uint8_t*)0x14e = 0x0;
    *(uint8_t*)0x14d = 0x0;
    *(uint128_t*)0x14c = 0x0;

    // 0x141f18e9b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3643;

    // 0x141f18ebc: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3681;

    // 0x141f18f0e: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x78;
    *(uint8_t*)0x7fff001fec66 = 0x30;
    *(uint8_t*)0x7fff001fec65 = 0x2;
    *(uint8_t*)0x7fff001fec64 = 0x18;
    *(uint8_t*)0x7fff001fec63 = 0x5;
    *(uint8_t*)0x7fff001fec62 = 0xf0;
    *(uint8_t*)0x7fff001fec61 = 0xae;
    *(uint64_t*)0x7fff001fec60 = v3766;

    // 0x141f18f15: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3756;

    // 0x141f18f29: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x58;
    *(uint8_t*)0x7fff001fed2e = 0xf1;
    *(uint8_t*)0x7fff001fed2d = 0x94;
    *(uint8_t*)0x7fff001fed2c = 0xcb;
    *(uint8_t*)0x7fff001fed2b = 0x22;
    *(uint8_t*)0x7fff001fed2a = 0xc0;
    *(uint8_t*)0x7fff001fed29 = 0xa1;
    *(uint64_t*)0x7fff001fed28 = v3805;

    // 0x141f18fb9: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t518;
    *(uint8_t*)0x7fff001fedc6 = t519;
    *(uint8_t*)0x7fff001fedc5 = t520;
    *(uint8_t*)0x7fff001fedc4 = t521;
    *(uint8_t*)0x7fff001fedc3 = t522;
    *(uint8_t*)0x7fff001fedc2 = t523;
    *(uint8_t*)0x7fff001fedc1 = t524;
    *(uint64_t*)0x7fff001fedc0 = v3966;

    // 0x141f18fcd: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v3995;

    // 0x141f18fe8: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4035;

    // 0x141f18ffa: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4060;

    // 0x141f19069: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4190;

    // 0x141f19080: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4219;

    // 0x141f190e8: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4345;

    // 0x141f1911f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xa4;
    *(uint8_t*)0x7fff001fed9e = 0x6d;
    *(uint8_t*)0x7fff001fed9d = 0xf8;
    *(uint8_t*)0x7fff001fed9c = 0xf0;
    *(uint8_t*)0x7fff001fed9b = 0xca;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xce;
    *(uint64_t*)0x7fff001fed98 = v2857;

    // 0x141f1915d: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4471;

    // 0x141f19180: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4502;

    // 0x141f1918c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x34;
    *(uint8_t*)0x7fff001fecae = 0xb1;
    *(uint8_t*)0x7fff001fecad = 0xa;
    *(uint8_t*)0x7fff001fecac = 0x82;
    *(uint8_t*)0x7fff001fecab = 0xb0;
    *(uint8_t*)0x7fff001fecaa = 0x6b;
    *(uint8_t*)0x7fff001feca9 = 0x8;
    *(uint64_t*)0x7fff001feca8 = v4519;

    // 0x141f191be: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4592;

    // 0x141f191e8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x4;
    *(uint8_t*)0x7fff001fecb6 = 0xe1;
    *(uint8_t*)0x7fff001fecb5 = 0x8e;
    *(uint8_t*)0x7fff001fecb4 = 0x87;
    *(uint8_t*)0x7fff001fecb3 = 0x8e;
    *(uint8_t*)0x7fff001fecb2 = 0xd9;
    *(uint8_t*)0x7fff001fecb1 = 0x46;
    *(uint64_t*)0x7fff001fecb0 = v4640;

    // 0x141f191f6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4660;

    // 0x141f19201: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x8d;
    *(uint8_t*)0x7fff001fec9e = 0xa2;
    *(uint8_t*)0x7fff001fec9d = 0x9f;
    *(uint8_t*)0x7fff001fec9c = 0x4d;
    *(uint8_t*)0x7fff001fec9b = 0xd3;
    *(uint8_t*)0x7fff001fec9a = 0x2b;
    *(uint8_t*)0x7fff001fec99 = 0xaa;
    *(uint64_t*)0x7fff001fec98 = v4679;

    // 0x141f19215: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4700;

    // 0x141f1921c: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xdd;
    *(uint8_t*)0x7fff001fec96 = 0xc2;
    *(uint8_t*)0x7fff001fec95 = 0x96;
    *(uint8_t*)0x7fff001fec94 = 0x79;
    *(uint8_t*)0x7fff001fec93 = 0xc5;
    *(uint8_t*)0x7fff001fec92 = 0x6a;
    *(uint8_t*)0x7fff001fec91 = 0x79;
    *(uint64_t*)0x7fff001fec90 = v4719;

    // 0x141f1922b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4740;

    // 0x141f19237: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4757;

    // 0x141f1923f: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4772;

    // 0x141f19246: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141f19262: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4811;

    // 0x141f192cb: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f192d1: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141f192d7: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f19330: cmp qword ptr [rbp - 0x68], r9
    *(bytes<0>*)<sym> = v4811;

    // 0x141f19338: cmp rbx, r9
    *(bytes<0>*)<sym> = v4864;

    // 0x141f1934d: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f19355: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1937d: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1938b: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f193d9: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f193e7: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f193f8: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f1940a: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f19450: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0xa5;
    *(uint8_t*)0x7fff001fecbe = 0xee;
    *(uint8_t*)0x7fff001fecbd = 0xb1;
    *(uint8_t*)0x7fff001fecbc = 0xd4;
    *(uint8_t*)0x7fff001fecbb = 0x28;
    *(uint8_t*)0x7fff001fecba = 0xb6;
    *(uint8_t*)0x7fff001fecb9 = 0xfd;
    *(uint64_t*)0x7fff001fecb8 = v5535;

    // 0x141f19490: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v5645;

    // 0x141f19574: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t532;
    *(uint8_t*)0x7fff001feca6 = t533;
    *(uint8_t*)0x7fff001feca5 = t534;
    *(uint8_t*)0x7fff001feca4 = t535;
    *(uint8_t*)0x7fff001feca3 = t536;
    *(uint8_t*)0x7fff001feca2 = t537;
    *(uint8_t*)0x7fff001feca1 = t538;
    *(uint64_t*)0x7fff001feca0 = v5904;

    // 0x141f195c9: cmp r10, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x141f195d4: and ecx, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141f195d9: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v6021;

    // 0x141f19648: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x2e;

    // 0x141f19650: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6166;

    // 0x141f19678: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t548;
    *(uint8_t*)0x7fff001fecd6 = t549;
    *(uint8_t*)0x7fff001fecd5 = t550;
    *(uint8_t*)0x7fff001fecd4 = t551;
    *(uint8_t*)0x7fff001fecd3 = t552;
    *(uint8_t*)0x7fff001fecd2 = t553;
    *(uint8_t*)0x7fff001fecd1 = t554;
    *(uint64_t*)0x7fff001fecd0 = v6209;

    // 0x141f19683: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t555;
    *(uint8_t*)0x7fff001fee2b = t555;

    // 0x141f196b8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6277;

    // 0x141f196c7: movups xmmword ptr [r10 + rcx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x141f196e3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t556;
    *(uint8_t*)0x7fff001fece6 = t557;
    *(uint8_t*)0x7fff001fece5 = t558;
    *(uint8_t*)0x7fff001fece4 = t559;
    *(uint8_t*)0x7fff001fece3 = t560;
    *(uint8_t*)0x7fff001fece2 = t561;
    *(uint8_t*)0x7fff001fece1 = t562;
    *(uint64_t*)0x7fff001fece0 = v6333;

    // 0x141f196ee: mov byte ptr [rbp - 4], r12b
    *(uint8_t*)0x7fff001fee2c = t563;
    *(uint8_t*)0x7fff001fee2c = t563;

    // 0x141f19722: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v6277;

    // 0x141f1974c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t564;
    *(uint8_t*)0x7fff001fecee = t565;
    *(uint8_t*)0x7fff001feced = t566;
    *(uint8_t*)0x7fff001fecec = t567;
    *(uint8_t*)0x7fff001feceb = t568;
    *(uint8_t*)0x7fff001fecea = t569;
    *(uint8_t*)0x7fff001fece9 = t570;
    *(uint64_t*)0x7fff001fece8 = v6438;

    // 0x141f19757: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = t571;
    *(uint8_t*)0x7fff001fee2d = t571;

    // 0x141f19787: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t572;
    *(uint8_t*)0x7fff001fed7e = t573;
    *(uint8_t*)0x7fff001fed7d = t574;
    *(uint8_t*)0x7fff001fed7c = t575;
    *(uint8_t*)0x7fff001fed7b = t576;
    *(uint8_t*)0x7fff001fed7a = t577;
    *(uint8_t*)0x7fff001fed79 = t578;
    *(uint64_t*)0x7fff001fed78 = v6511;

    // 0x141f197a4: mov ecx, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x141f197ad: movzx eax, cl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x141f197b0: and eax, edi
    *(bytes<0>*)<sym> = t582;

    // 0x141f197b2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t583;
    *(uint8_t*)0x7fff001fee1e = t584;
    *(uint8_t*)0x7fff001fee1d = t585;
    *(uint8_t*)0x7fff001fee1c = t586;
    *(uint8_t*)0x7fff001fee1b = t587;
    *(uint8_t*)0x7fff001fee1a = t588;
    *(uint8_t*)0x7fff001fee19 = t589;
    *(uint64_t*)0x7fff001fee18 = v6579;

    // 0x141f1983e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6746;

    // 0x141f19858: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x17b82c4a80de2938;

    // 0x141f1985e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6789;

    // 0x141f198a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4691f4dbdf64362d;

    // 0x141f198a8: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f198b9: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6806;

    // 0x141f198f7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x351de754db4c1d9a;

    // 0x141f198ff: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141f19934: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x7f;
    *(uint8_t*)0x7fff001fecc6 = 0x19;
    *(uint8_t*)0x7fff001fecc5 = 0x3c;
    *(uint8_t*)0x7fff001fecc4 = 0x5c;
    *(uint8_t*)0x7fff001fecc3 = 0x4f;
    *(uint8_t*)0x7fff001fecc2 = 0xf2;
    *(uint8_t*)0x7fff001fecc1 = 0xc1;
    *(uint64_t*)0x7fff001fecc0 = v7042;

    // 0x141f1995a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7092;

    // 0x141f19a31: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7340;

    // 0x141f19a4e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7368;

    // 0x141f19a99: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7429;

    // 0x141f19ab4: cmp r13, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x141f19af1: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t591;
    *(uint8_t*)0x7fff001fed86 = t592;
    *(uint8_t*)0x7fff001fed85 = t593;
    *(uint8_t*)0x7fff001fed84 = t594;
    *(uint8_t*)0x7fff001fed83 = t595;
    *(uint8_t*)0x7fff001fed82 = t596;
    *(uint8_t*)0x7fff001fed81 = t597;
    *(uint64_t*)0x7fff001fed80 = v7539;

    // 0x141f19bc7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x56;
    *(uint8_t*)0x7fff001fed76 = 0xee;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0x8;
    *(uint8_t*)0x7fff001fed73 = 0xeb;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x8e;
    *(uint64_t*)0x7fff001fed70 = v7807;

    // 0x141f19c14: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7637;

    // 0x141f19c64: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8046;

    // 0x141f19c81: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t598;
    *(uint8_t*)0x7fff001fed6e = t599;
    *(uint8_t*)0x7fff001fed6d = t600;
    *(uint8_t*)0x7fff001fed6c = t601;
    *(uint8_t*)0x7fff001fed6b = t602;
    *(uint8_t*)0x7fff001fed6a = t603;
    *(uint8_t*)0x7fff001fed69 = t604;
    *(uint64_t*)0x7fff001fed68 = v8075;

    // 0x141f19c8f: mov qword ptr [rcx], r11
    *(uint8_t*)0x7fff001fee47 = t598;
    *(uint8_t*)0x7fff001fee46 = t599;
    *(uint8_t*)0x7fff001fee45 = t600;
    *(uint8_t*)0x7fff001fee44 = t601;
    *(uint8_t*)0x7fff001fee43 = t602;
    *(uint8_t*)0x7fff001fee42 = t603;
    *(uint8_t*)0x7fff001fee41 = t604;
    *(uint64_t*)0x7fff001fee40 = v8075;

    // 0x141f19c92: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v7986;

    // 0x141f19c9c: movzx eax, al
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x141f19ca3: and esi, eax
    *(bytes<0>*)<sym> = t614;

    // 0x141f19caf: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t615;
    *(uint8_t*)0x7fff001fee76 = t616;
    *(uint8_t*)0x7fff001fee75 = t617;
    *(uint8_t*)0x7fff001fee74 = t618;
    *(uint8_t*)0x7fff001fee73 = t619;
    *(uint8_t*)0x7fff001fee72 = t620;
    *(uint8_t*)0x7fff001fee71 = t621;
    *(uint64_t*)0x7fff001fee70 = v8146;

    // 0x141f19cbd: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7975;

    // 0x141f19cc8: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8190;

    // 0x141f19cf8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t622;
    *(uint8_t*)0x7fff001fee0e = t623;
    *(uint8_t*)0x7fff001fee0d = t624;
    *(uint8_t*)0x7fff001fee0c = t625;
    *(uint8_t*)0x7fff001fee0b = t626;
    *(uint8_t*)0x7fff001fee0a = t627;
    *(uint8_t*)0x7fff001fee09 = t628;
    *(uint64_t*)0x7fff001fee08 = v8251;

    // 0x141f19d21: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8294;

    // 0x141f19d2e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8321;

    // 0x141f19d3d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8347;

    // 0x141f19d47: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8366;

    // 0x141f19d4e: mov qword ptr [r8 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t629;
    *(uint8_t*)0x7fff001fee96 = t630;
    *(uint8_t*)0x7fff001fee95 = t631;
    *(uint8_t*)0x7fff001fee94 = t632;
    *(uint8_t*)0x7fff001fee93 = t633;
    *(uint8_t*)0x7fff001fee92 = t634;
    *(uint8_t*)0x7fff001fee91 = t635;
    *(uint64_t*)0x7fff001fee90 = v8227;

    // 0x141f19d95: or ebx, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x141f19d98: cmp r9, r8
    *(bytes<0>*)<sym> = t637;

    // 0x141f19d9b: adc eax, r10d
    *(bytes<0>*)<sym> = t638;

    // 0x141f19da4: cmp r9, r8
    *(bytes<0>*)<sym> = t639;

    // 0x141f19da7: sbb eax, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x141f19dfe: or ebx, r11d
    *(bytes<0>*)<sym> = t641;

    // 0x141f19e01: cmp rdi, r10
    *(bytes<0>*)<sym> = v8583;

    // 0x141f19e04: adc edx, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x141f19e0a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t643;

    // 0x141f19e0d: sbb edx, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x141f19e13: mov qword ptr [rcx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v8657;

    // 0x141f19e47: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t652;
    *(uint8_t*)0x7fff001fee0e = t653;
    *(uint8_t*)0x7fff001fee0d = t654;
    *(uint8_t*)0x7fff001fee0c = t655;
    *(uint8_t*)0x7fff001fee0b = t656;
    *(uint8_t*)0x7fff001fee0a = t657;
    *(uint8_t*)0x7fff001fee09 = t658;
    *(uint64_t*)0x7fff001fee08 = v8745;

    // 0x141f19f41: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t659;
    *(uint8_t*)0x7fff001fedc6 = t660;
    *(uint8_t*)0x7fff001fedc5 = t661;
    *(uint8_t*)0x7fff001fedc4 = t662;
    *(uint8_t*)0x7fff001fedc3 = t663;
    *(uint8_t*)0x7fff001fedc2 = t664;
    *(uint8_t*)0x7fff001fedc1 = t665;
    *(uint64_t*)0x7fff001fedc0 = v9091;

    // 0x141f19f5a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xa7;
    *(uint8_t*)0x7fff001fedbe = 0xe;
    *(uint8_t*)0x7fff001fedbd = 0x6b;
    *(uint8_t*)0x7fff001fedbc = 0x34;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0x3f;
    *(uint8_t*)0x7fff001fedb9 = 0x5e;
    *(uint64_t*)0x7fff001fedb8 = v9120;

    // 0x141f19f72: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t666;
    *(uint8_t*)0x7fff001feda6 = t667;
    *(uint8_t*)0x7fff001feda5 = t668;
    *(uint8_t*)0x7fff001feda4 = t669;
    *(uint8_t*)0x7fff001feda3 = t670;
    *(uint8_t*)0x7fff001feda2 = t671;
    *(uint8_t*)0x7fff001feda1 = t672;
    *(uint64_t*)0x7fff001feda0 = v9156;

    // 0x141f19f97: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t673;
    *(uint8_t*)0x7fff001fedae = t674;
    *(uint8_t*)0x7fff001fedad = t675;
    *(uint8_t*)0x7fff001fedac = t676;
    *(uint8_t*)0x7fff001fedab = t677;
    *(uint8_t*)0x7fff001fedaa = t678;
    *(uint8_t*)0x7fff001feda9 = t679;
    *(uint64_t*)0x7fff001feda8 = v9214;

    // 0x141f19fb6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t680;
    *(uint8_t*)0x7fff001fed46 = t681;
    *(uint8_t*)0x7fff001fed45 = t682;
    *(uint8_t*)0x7fff001fed44 = t683;
    *(uint8_t*)0x7fff001fed43 = t684;
    *(uint8_t*)0x7fff001fed42 = t685;
    *(uint8_t*)0x7fff001fed41 = t686;
    *(uint64_t*)0x7fff001fed40 = v9249;

    // 0x141f19fe4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t687;
    *(uint8_t*)0x7fff001fedf6 = t688;
    *(uint8_t*)0x7fff001fedf5 = t689;
    *(uint8_t*)0x7fff001fedf4 = t690;
    *(uint8_t*)0x7fff001fedf3 = t691;
    *(uint8_t*)0x7fff001fedf2 = t692;
    *(uint8_t*)0x7fff001fedf1 = t693;
    *(uint64_t*)0x7fff001fedf0 = v9304;

    // 0x141f1a056: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9402;

    // 0x141f1a088: mov qword ptr [rax + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9471;

    // 0x141f1a0ba: movzx r10d, sil
    *(bytes<0>*)<sym> = t694;
    *(bytes<0>*)<sym> = t695;

    // 0x141f1a0be: and r10d, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x141f1a0d8: mov qword ptr [rax + 0xd8], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9581;

    // 0x141f1a0e6: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9596;

    // 0x141f1a0f1: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t697;
    *(uint8_t*)0x7fff001fef2e = t698;
    *(uint8_t*)0x7fff001fef2d = t699;
    *(uint8_t*)0x7fff001fef2c = t700;
    *(uint8_t*)0x7fff001fef2b = t701;
    *(uint8_t*)0x7fff001fef2a = t702;
    *(uint8_t*)0x7fff001fef29 = t703;
    *(uint64_t*)0x7fff001fef28 = v9623;

    // 0x141f1a11c: mov qword ptr [rdx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t704;
    *(uint8_t*)0x7fff001fef36 = t705;
    *(uint8_t*)0x7fff001fef35 = t706;
    *(uint8_t*)0x7fff001fef34 = t707;
    *(uint8_t*)0x7fff001fef33 = t708;
    *(uint8_t*)0x7fff001fef32 = t709;
    *(uint8_t*)0x7fff001fef31 = t710;
    *(uint64_t*)0x7fff001fef30 = v8972;

    // 0x141f1a144: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t711;
    *(uint8_t*)0x7fff001fef3e = t712;
    *(uint8_t*)0x7fff001fef3d = t713;
    *(uint8_t*)0x7fff001fef3c = t714;
    *(uint8_t*)0x7fff001fef3b = t715;
    *(uint8_t*)0x7fff001fef3a = t716;
    *(uint8_t*)0x7fff001fef39 = t717;
    *(uint64_t*)0x7fff001fef38 = v9760;

    // 0x141f1a173: mov qword ptr [rax + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t718;
    *(uint8_t*)0x7fff001fef66 = t719;
    *(uint8_t*)0x7fff001fef65 = t720;
    *(uint8_t*)0x7fff001fef64 = t721;
    *(uint8_t*)0x7fff001fef63 = t722;
    *(uint8_t*)0x7fff001fef62 = t723;
    *(uint8_t*)0x7fff001fef61 = t724;
    *(uint64_t*)0x7fff001fef60 = v9818;

    // 0x141f1a18b: mov qword ptr [rax + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t725;
    *(uint8_t*)0x7fff001fef96 = t726;
    *(uint8_t*)0x7fff001fef95 = t727;
    *(uint8_t*)0x7fff001fef94 = t728;
    *(uint8_t*)0x7fff001fef93 = t729;
    *(uint8_t*)0x7fff001fef92 = t730;
    *(uint8_t*)0x7fff001fef91 = t731;
    *(uint64_t*)0x7fff001fef90 = v9849;

    // 0x141f1a1e4: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t732;
    *(uint8_t*)0x7fff001fef9e = t733;
    *(uint8_t*)0x7fff001fef9d = t734;
    *(uint8_t*)0x7fff001fef9c = t735;
    *(uint8_t*)0x7fff001fef9b = t736;
    *(uint8_t*)0x7fff001fef9a = t737;
    *(uint8_t*)0x7fff001fef99 = t738;
    *(uint64_t*)0x7fff001fef98 = v9939;

    // 0x141f1a210: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10012;

    // 0x141f1a218: mov qword ptr [r12 + 0x168], r14
    *(uint64_t*)0x7fff001fefa8 = v10020;

    // 0x141f1a266: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t739;
    *(uint8_t*)0x7fff001fefb6 = t740;
    *(uint8_t*)0x7fff001fefb5 = t741;
    *(uint8_t*)0x7fff001fefb4 = t742;
    *(uint8_t*)0x7fff001fefb3 = t743;
    *(uint8_t*)0x7fff001fefb2 = t744;
    *(uint8_t*)0x7fff001fefb1 = t745;
    *(uint64_t*)0x7fff001fefb0 = v10128;

    // 0x141f1a2f1: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t746;
    *(uint8_t*)0x7fff001fefde = t747;
    *(uint8_t*)0x7fff001fefdd = t748;
    *(uint8_t*)0x7fff001fefdc = t749;
    *(uint8_t*)0x7fff001fefdb = t750;
    *(uint8_t*)0x7fff001fefda = t751;
    *(uint8_t*)0x7fff001fefd9 = t752;
    *(uint64_t*)0x7fff001fefd8 = v10277;

    // 0x141f1a317: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10307;

    // 0x141f1a363: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10360;

    // 0x1403fdd2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1403fdd31;

    // 0x1403fdd39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1403fdd3d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t753;
    *(uint8_t*)0x7fff001feff6 = t754;
    *(uint8_t*)0x7fff001feff5 = t755;
    *(uint8_t*)0x7fff001feff4 = t756;
    *(uint8_t*)0x7fff001feff3 = t757;
    *(uint8_t*)0x7fff001feff2 = t758;
    *(uint8_t*)0x7fff001feff1 = t759;
    *(uint64_t*)0x7fff001feff0 = v10599;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t760;
    *(uint8_t*)0x7fff001fefee = t761;
    *(uint8_t*)0x7fff001fefed = t762;
    *(uint8_t*)0x7fff001fefec = t763;
    *(uint8_t*)0x7fff001fefeb = t764;
    *(uint8_t*)0x7fff001fefea = t765;
    *(uint8_t*)0x7fff001fefe9 = t766;
    *(uint64_t*)0x7fff001fefe8 = v10607;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t767;
    *(uint8_t*)0x7fff001fefe6 = t768;
    *(uint8_t*)0x7fff001fefe5 = t769;
    *(uint8_t*)0x7fff001fefe4 = t770;
    *(uint8_t*)0x7fff001fefe3 = t771;
    *(uint8_t*)0x7fff001fefe2 = t772;
    *(uint8_t*)0x7fff001fefe1 = t773;
    *(uint64_t*)0x7fff001fefe0 = v10639;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t774;
    *(uint8_t*)0x7fff001fefde = t775;
    *(uint8_t*)0x7fff001fefdd = t776;
    *(uint8_t*)0x7fff001fefdc = t777;
    *(uint8_t*)0x7fff001fefdb = t778;
    *(uint8_t*)0x7fff001fefda = t779;
    *(uint8_t*)0x7fff001fefd9 = t780;
    *(uint64_t*)0x7fff001fefd8 = v10637;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
