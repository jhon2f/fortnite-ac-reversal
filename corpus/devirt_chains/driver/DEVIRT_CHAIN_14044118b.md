# Devirtualized pseudocode — chain driver_14044118b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044118b` |
| seed | `0xcc549cc69d74f6c9` |
| insns_emulated | `1326` |
| expected_insns | `1114` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1193 |
| raw mem_writes | 1477 |
| stmts after lifting | 2670 |
| constant-only writes before fold | 1586 |
| constant-only writes after fold  | 1586 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 986 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4440 ^ v4436)
    t2 = (v4442 * v4436)
    t3 = (v4453 >> 0x3c)
    t4 = (v4462 >> 0x6)
    t5 = zext<?>(v4473)
    t6 = (v4466 >> (zext<64>(extract<7:0>(v4455)) & 0x3f))
    t7 = (v4476 ^ v4449)
    t8 = (v4505 * v4436)
    t9 = (v4518 ^ v4516)
   t10 = (v4520 * v4516)
   t11 = (v4531 >> 0x3c)
   t12 = (v4540 >> 0x6)
   t13 = zext<?>(v4551)
   t14 = (v4544 >> (zext<64>(extract<7:0>(v4533)) & 0x3f))
   t15 = (v4554 ^ v4527)
   t16 = (v4561 * v4516)
   t17 = (v4512 ^ v4568)
   t18 = (v4579 ^ v4572)
   t19 = (v4590 ^ v4588)
   t20 = (v4594 * v4588)
   t21 = (v4605 >> 0x3c)
   t22 = (v4614 >> 0x6)
   t23 = zext<?>(v4625)
   t24 = (v4618 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t25 = (v4628 ^ v4601)
   t26 = (v4635 * v4588)
   t27 = (v4642 ^ v4568)
   t28 = (v4653 ^ v4646)
   t29 = (v4681 - v4683)
   t30 = (v4662 | v4581)
   t31 = concat(0x0, ((v4736 == 1) ? 0x1 : 0x0))
   t32 = (v4753 ^ v4751)
   t33 = (v4755 * v4751)
   t34 = (v4766 >> 0x3c)
   t35 = (v4775 >> 0x6)
   t36 = zext<?>(v4786)
   t37 = (v4779 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t38 = (v4789 ^ v4762)
   t39 = (v4803 * v4751)
   t40 = (v4810 ^ v4568)
   t41 = (v4821 ^ v4814)
   t42 = concat(0x0, ((v4828 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4845)
   t44 = (v4716 * v4860)
   t45 = (v5054 - v5004)
   t46 = (v5064 + v5004)
   t47 = (v5421 - v5413)
   t48 = (v5431 + v5423)
   t49 = (v5445 ^ v5441)
   t50 = (v5447 * v5441)
   t51 = (v5458 >> 0x3c)
   t52 = (v5486 >> 0x12)
   t53 = zext<?>(v5497)
   t54 = (v5490 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
   t55 = (v5500 ^ v5454)
   t56 = (v5521 * v5441)
   t57 = (v5534 ^ v5532)
   t58 = (v5536 * v5532)
   t59 = (v5547 >> 0x3c)
   t60 = (v5556 >> 0x12)
   t61 = zext<?>(v5567)
   t62 = (v5560 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t63 = (v5570 ^ v5543)
   t64 = (v5577 * v5532)
   t65 = (v5584 ^ v5528)
   t66 = (v5595 ^ v5588)
   t67 = (v5606 ^ v5604)
   t68 = (v5610 * v5604)
   t69 = (v5621 >> 0x3c)
   t70 = (v5630 >> 0x12)
   t71 = zext<?>(v5641)
   t72 = (v5634 >> (zext<64>(extract<7:0>(v5623)) & 0x3f))
   t73 = (v5644 ^ v5617)
   t74 = (v5651 * v5604)
   t75 = (v5658 ^ v5528)
   t76 = (v5669 ^ v5662)
   t77 = (v5689 - v5519)
   t78 = (v5671 | v5597)
   t79 = concat(extract<63:8>(v5662), ((v5721 == 1) ? 0x1 : 0x0))
   t80 = (v5733 ^ v5729)
   t81 = (v5735 * v5729)
   t82 = (v5746 >> 0x3c)
   t83 = (v5755 >> 0x12)
   t84 = zext<?>(v5766)
   t85 = (v5759 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
   t86 = concat(extract<63:8>(v5662), 0x0)
   t87 = (v5769 ^ v5742)
   t88 = (v5796 * v5729)
   t89 = (v5803 ^ v5528)
   t90 = concat(0x0, ((v5829 == 1) ? 0x1 : 0x0))
   t91 = (v5731 ^ v5835)
   t92 = (v5837 * v5835)
   t93 = (v5848 >> 0x3c)
   t94 = (v5857 >> 0x12)
   t95 = zext<?>(v5868)
   t96 = (v5861 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
   t97 = (v5871 ^ v5844)
   t98 = (v5898 * v5835)
   t99 = (v5905 ^ v5528)
  t100 = (v5927 - v5519)
  t101 = (v5971 + v5950)
  t102 = (v6137 - v6129)
  t103 = (v6439 - v5519)
  t104 = (v6473 + v6465)
  t105 = (v6129 + v2792)
  t106 = (v6499 + v6491)
  t107 = (v6532 - v6534)
  t108 = (v6544 * v6536)
  t109 = (v6534 + v6546)
  t110 = (v6552 - v6559)
  t111 = (v6575 + v6567)
  t112 = (v6546 + v6585)
  t113 = (v6536 - v6589)
  t114 = (v6605 - v6559)
  t115 = (v6607 - v6585)
  t116 = (v6585 + v6559)
  t117 = (v6766 * v6768)
  t118 = (v6795 * v6793)
  t119 = (v6797 + v6770)
  t120 = (v6789 * v6764)
  t121 = (v6813 * v6768)
  t122 = (v6815 + v6809)
  t123 = (v6849 * v6768)
  t124 = (v6768 * v6793)
  t125 = (v6851 + v6859)
  t126 = (v6861 + v6841)
  t127 = (v6855 + v6841)
  t128 = (v6980 - v6978)
  t129 = (v7006 + v6978)
  t130 = (v7080 | v4731)
  t131 = concat(0x0, ((v7087 == 0) ? 0x1 : 0x0))
  t132 = zext<?>(v7148)
  t133 = (v7199 * v6978)
  t134 = (v7310 * v7312)
  t135 = (v7318 + v7314)
  t136 = (v7314 - v7330)
  t137 = (v7353 + v7345)
  t138 = (v7386 + v7378)
  t139 = (v7418 | v7149)
  t140 = (v7470 * v7312)
  t141 = (v7312 * v7462)
  t142 = (v7499 - v7480)
  t143 = (v7476 + v7509)
  t144 = (v7462 - v7524)
  t145 = (v7553 - v7480)
  t146 = (v7577 - v7509)
  t147 = (v7601 + v7593)
  t148 = (v7611 - v7191)
  t149 = (v7631 + v7623)
  t150 = (v7691 + v7683)
  t151 = (v7724 + v7716)
  t152 = (v7748 + v7740)
  t153 = (v8082 + v7480)
  t154 = (v7472 + v2986)
  t155 = (v8180 + v7330)
  t156 = (v8236 + v8228)
  t157 = (v8238 + v6513)
  t158 = (v8396 * v8394)
  t159 = (v8402 >> 0x20)
  t160 = (v8411 >> 0x3c)
  t161 = (v8404 >> (zext<64>(extract<7:0>(v8413)) & 0x3f))
  t162 = (v8420 ^ v8398)
  t163 = (v8427 * v8394)
  t164 = (v8434 ^ v8392)
  t165 = (v8449 * v8438)
  t166 = (v8455 ^ v8392)
  t167 = (v8457 ^ v8451)
  t168 = (v8471 * v8438)
  t169 = (v8477 - v8473)
  t170 = (v8607 * v8605)
  t171 = (v8613 >> 0x20)
  t172 = (v8622 >> 0x3c)
  t173 = (v8615 >> (zext<64>(extract<7:0>(v8624)) & 0x3f))
  t174 = (v8631 ^ v8609)
  t175 = (v8640 * v8605)
  t176 = (v8647 ^ v8603)
  t177 = (v8638 * v8651)
  t178 = -(v8658)
  t179 = zext<?>(v8674)
  t180 = zext<?>(v8681)
  t181 = (v8698 * v8651)
  t182 = -(v8700)
  t183 = (v8716 * v8651)
  t184 = -(v8718)
  t185 = (v8734 * v8651)
  t186 = (v8740 ^ v8603)
  t187 = (v8742 ^ v8736)
  t188 = (v8772 * v8651)
  t189 = (v8778 - v8774)
  t190 = (v8862 * v8860)
  t191 = (v8868 >> 0x20)
  t192 = (v8877 >> 0x3c)
  t193 = (v8870 >> (zext<64>(extract<7:0>(v8879)) & 0x3f))
  t194 = (v8886 ^ v8864)
  t195 = (v8895 * v8860)
  t196 = (v8902 ^ v8856)
  t197 = (v8927 * v8906)
  t198 = -(v8929)
  t199 = (v8945 * v8906)
  t200 = (v8951 ^ v8856)
  t201 = (v8953 ^ v8947)
  t202 = (v8967 * v8906)
  t203 = (v8973 - v8969)
  t204 = (v9039 * v9037)
  t205 = (v9045 >> 0x20)
  t206 = (v9054 >> 0x3c)
  t207 = (v9047 >> (zext<64>(extract<7:0>(v9056)) & 0x3f))
  t208 = (v9063 ^ v9041)
  t209 = (v9070 * v9037)
  t210 = (v9077 ^ v9035)
  t211 = (v9088 * v9081)
  t212 = (v9094 ^ v9090)
  t213 = (v9103 * v9081)
  t214 = (v9109 ^ v9105)
  t215 = (v9118 * v9081)
  t216 = (v9124 ^ v9120)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2805)
  t302 = extract<55:48>(v2805)
  t303 = extract<47:40>(v2805)
  t304 = extract<39:32>(v2805)
  t305 = extract<31:24>(v2805)
  t306 = extract<23:16>(v2805)
  t307 = extract<15:8>(v2805)
  t308 = extract<63:56>(v2818)
  t309 = extract<55:48>(v2818)
  t310 = extract<47:40>(v2818)
  t311 = extract<39:32>(v2818)
  t312 = extract<31:24>(v2818)
  t313 = extract<23:16>(v2818)
  t314 = extract<15:8>(v2818)
  t315 = extract<63:56>(v2973)
  t316 = extract<55:48>(v2973)
  t317 = extract<47:40>(v2973)
  t318 = extract<39:32>(v2973)
  t319 = extract<31:24>(v2973)
  t320 = extract<23:16>(v2973)
  t321 = extract<15:8>(v2973)
  t322 = extract<63:56>(v2999)
  t323 = extract<55:48>(v2999)
  t324 = extract<47:40>(v2999)
  t325 = extract<39:32>(v2999)
  t326 = extract<31:24>(v2999)
  t327 = extract<23:16>(v2999)
  t328 = extract<15:8>(v2999)
  t329 = extract<63:56>(v3025)
  t330 = extract<55:48>(v3025)
  t331 = extract<47:40>(v3025)
  t332 = extract<39:32>(v3025)
  t333 = extract<31:24>(v3025)
  t334 = extract<23:16>(v3025)
  t335 = extract<15:8>(v3025)
  t336 = extract<63:56>(v3038)
  t337 = extract<55:48>(v3038)
  t338 = extract<47:40>(v3038)
  t339 = extract<39:32>(v3038)
  t340 = extract<31:24>(v3038)
  t341 = extract<23:16>(v3038)
  t342 = extract<15:8>(v3038)
  t343 = extract<63:56>(v3064)
  t344 = extract<55:48>(v3064)
  t345 = extract<47:40>(v3064)
  t346 = extract<39:32>(v3064)
  t347 = extract<31:24>(v3064)
  t348 = extract<23:16>(v3064)
  t349 = extract<15:8>(v3064)
  t350 = extract<63:56>(v3077)
  t351 = extract<55:48>(v3077)
  t352 = extract<47:40>(v3077)
  t353 = extract<39:32>(v3077)
  t354 = extract<31:24>(v3077)
  t355 = extract<23:16>(v3077)
  t356 = extract<15:8>(v3077)
  t357 = extract<31:0>(v4455)
  t358 = extract<31:0>(v4533)
  t359 = extract<31:0>(v4607)
  t360 = extract<63:56>(v4731)
  t361 = extract<55:48>(v4731)
  t362 = extract<47:40>(v4731)
  t363 = extract<39:32>(v4731)
  t364 = extract<31:24>(v4731)
  t365 = extract<23:16>(v4731)
  t366 = extract<15:8>(v4731)
  t367 = extract<31:0>(v4768)
  t368 = extract<63:56>(v4823)
  t369 = extract<55:48>(v4823)
  t370 = extract<47:40>(v4823)
  t371 = extract<39:32>(v4823)
  t372 = extract<31:24>(v4823)
  t373 = extract<23:16>(v4823)
  t374 = extract<15:8>(v4823)
  t375 = (extract<31:0>(v4843) & extract<31:0>(v4749))
  t376 = extract<63:56>(v4853)
  t377 = extract<55:48>(v4853)
  t378 = extract<47:40>(v4853)
  t379 = extract<39:32>(v4853)
  t380 = extract<31:24>(v4845)
  t381 = extract<23:16>(v4845)
  t382 = extract<15:8>(v4845)
  t383 = extract<31:0>(v5460)
  t384 = extract<31:0>(v5549)
  t385 = extract<31:0>(v5623)
  t386 = extract<31:0>(v5748)
  t387 = (v5807 - v5814)
  t388 = extract<31:0>(v5850)
  t389 = extract<63:56>(v5909)
  t390 = extract<55:48>(v5909)
  t391 = extract<47:40>(v5909)
  t392 = extract<39:32>(v5909)
  t393 = extract<31:24>(v5909)
  t394 = extract<23:16>(v5909)
  t395 = extract<15:8>(v5909)
  t396 = extract<63:56>(v5519)
  t397 = extract<55:48>(v5519)
  t398 = extract<47:40>(v5519)
  t399 = extract<39:32>(v5519)
  t400 = extract<31:24>(v5519)
  t401 = extract<23:16>(v5519)
  t402 = extract<15:8>(v5519)
  t403 = extract<63:56>(v6513)
  t404 = extract<55:48>(v6513)
  t405 = extract<47:40>(v6513)
  t406 = extract<39:32>(v6513)
  t407 = extract<31:24>(v6513)
  t408 = extract<23:16>(v6513)
  t409 = extract<15:8>(v6513)
  t410 = extract<63:56>(v6720)
  t411 = extract<55:48>(v6720)
  t412 = extract<47:40>(v6720)
  t413 = extract<39:32>(v6720)
  t414 = extract<31:24>(v6720)
  t415 = extract<23:16>(v6720)
  t416 = extract<15:8>(v6720)
  t417 = extract<63:56>(v6909)
  t418 = extract<55:48>(v6909)
  t419 = extract<47:40>(v6909)
  t420 = extract<39:32>(v6909)
  t421 = extract<31:24>(v6909)
  t422 = extract<23:16>(v6909)
  t423 = extract<15:8>(v6909)
  t424 = extract<63:56>(v7010)
  t425 = extract<55:48>(v7010)
  t426 = extract<47:40>(v7010)
  t427 = extract<39:32>(v7010)
  t428 = extract<31:24>(v7010)
  t429 = extract<23:16>(v7010)
  t430 = extract<15:8>(v7010)
  t431 = extract<63:56>(v7021)
  t432 = extract<55:48>(v7021)
  t433 = extract<47:40>(v7021)
  t434 = extract<39:32>(v7021)
  t435 = extract<31:24>(v7021)
  t436 = extract<23:16>(v7021)
  t437 = extract<15:8>(v7021)
  t438 = (extract<31:0>(v7146) & 0x1)
  t439 = extract<63:56>(v7330)
  t440 = extract<55:48>(v7330)
  t441 = extract<47:40>(v7330)
  t442 = extract<39:32>(v7330)
  t443 = extract<31:24>(v7330)
  t444 = extract<23:16>(v7330)
  t445 = extract<15:8>(v7330)
  t446 = extract<63:56>(v7480)
  t447 = extract<55:48>(v7480)
  t448 = extract<47:40>(v7480)
  t449 = extract<39:32>(v7480)
  t450 = extract<31:24>(v7480)
  t451 = extract<23:16>(v7480)
  t452 = extract<15:8>(v7480)
  t453 = extract<63:56>(v7509)
  t454 = extract<55:48>(v7509)
  t455 = extract<47:40>(v7509)
  t456 = extract<39:32>(v7509)
  t457 = extract<31:24>(v7509)
  t458 = extract<23:16>(v7509)
  t459 = extract<15:8>(v7509)
  t460 = extract<63:56>(v7532)
  t461 = extract<55:48>(v7532)
  t462 = extract<47:40>(v7532)
  t463 = extract<39:32>(v7532)
  t464 = extract<31:24>(v7532)
  t465 = extract<23:16>(v7532)
  t466 = extract<15:8>(v7532)
  t467 = extract<63:56>(v8108)
  t468 = extract<55:48>(v8108)
  t469 = extract<47:40>(v8108)
  t470 = extract<39:32>(v8108)
  t471 = extract<31:24>(v8108)
  t472 = extract<23:16>(v8108)
  t473 = extract<15:8>(v8108)
  t474 = extract<63:56>(v8302)
  t475 = extract<55:48>(v8302)
  t476 = extract<47:40>(v8302)
  t477 = extract<39:32>(v8302)
  t478 = extract<31:24>(v8302)
  t479 = extract<23:16>(v8302)
  t480 = extract<15:8>(v8302)
  t481 = extract<63:56>(v8318)
  t482 = extract<55:48>(v8318)
  t483 = extract<47:40>(v8318)
  t484 = extract<39:32>(v8318)
  t485 = extract<31:24>(v8318)
  t486 = extract<23:16>(v8318)
  t487 = extract<15:8>(v8318)
  t488 = extract<63:56>(v8294)
  t489 = extract<55:48>(v8294)
  t490 = extract<47:40>(v8294)
  t491 = extract<39:32>(v8294)
  t492 = extract<31:24>(v8294)
  t493 = extract<23:16>(v8294)
  t494 = extract<15:8>(v8294)
  t495 = extract<63:56>(v8316)
  t496 = extract<55:48>(v8316)
  t497 = extract<47:40>(v8316)
  t498 = extract<39:32>(v8316)
  t499 = extract<31:24>(v8316)
  t500 = extract<23:16>(v8316)
  t501 = extract<15:8>(v8316)
  t502 = extract<63:56>(v8334)
  t503 = extract<55:48>(v8334)
  t504 = extract<47:40>(v8334)
  t505 = extract<39:32>(v8334)
  t506 = extract<31:24>(v8334)
  t507 = extract<23:16>(v8334)
  t508 = extract<15:8>(v8334)
  t509 = extract<63:56>(v8324)
  t510 = extract<55:48>(v8324)
  t511 = extract<47:40>(v8324)
  t512 = extract<39:32>(v8324)
  t513 = extract<31:24>(v8324)
  t514 = extract<23:16>(v8324)
  t515 = extract<15:8>(v8324)
  t516 = (extract<31:0>(v8651) * 0xcdddc476)
  t517 = (v8674 ^ 0xffffffff)
  t518 = (v8681 - 0xe2eaae55)
  t519 = extract<63:56>(v8664)
  t520 = extract<55:48>(v8664)
  t521 = extract<47:40>(v8664)
  t522 = extract<39:32>(v8664)
  t523 = extract<31:24>(v8664)
  t524 = extract<23:16>(v8664)
  t525 = extract<15:8>(v8664)
  t526 = extract<63:56>(v8603)
  t527 = extract<55:48>(v8603)
  t528 = extract<47:40>(v8603)
  t529 = extract<39:32>(v8603)
  t530 = extract<31:24>(v8603)
  t531 = extract<23:16>(v8603)
  t532 = extract<15:8>(v8603)
  t533 = extract<63:56>(v8675)
  t534 = extract<55:48>(v8675)
  t535 = extract<47:40>(v8675)
  t536 = extract<39:32>(v8675)
  t537 = extract<31:24>(v8674)
  t538 = extract<23:16>(v8674)
  t539 = extract<15:8>(v8674)
  t540 = extract<63:56>(v8856)
  t541 = extract<55:48>(v8856)
  t542 = extract<47:40>(v8856)
  t543 = extract<39:32>(v8856)
  t544 = extract<31:24>(v8856)
  t545 = extract<23:16>(v8856)
  t546 = extract<15:8>(v8856)
  t547 = extract<63:56>(v8906)
  t548 = extract<55:48>(v8906)
  t549 = extract<47:40>(v8906)
  t550 = extract<39:32>(v8906)
  t551 = extract<31:24>(v8906)
  t552 = extract<23:16>(v8906)
  t553 = extract<15:8>(v8906)
  t554 = (v9111 & v9096)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141592135: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141316acb: mov rbp, rsp
    rbp = v2770;

    // 0x141316ad5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141316ae0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141316aec: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141316af8: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141316b00: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141316b42: mov rdi, rsi
    rdi = v2891;

    // 0x141316b50: mov rdx, rcx
    rdx = v2906;

    // 0x141316b53: mov rsi, rcx
    rsi = v2906;

    // 0x141316b5d: mov rcx, rdx
    rcx = v2912;

    // 0x141316b75: imul rdx, rdi
    rdx = v2943;

    // 0x141316b7f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141316b8b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141316b9a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141316ba6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141316bb2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141316bc1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141316bdc: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141316beb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141316c2b: mov rdx, rcx
    rdx = v3125;

    // 0x141316c32: mov rcx, r14
    rcx = v2831;

    // 0x141316c4f: mov r8, rcx
    r8 = v3153;

    // 0x141316c90: mov r9, rsi
    r9 = v2910;

    // 0x141316cc5: mov r12, r13
    r12 = v3092;

    // 0x141316cc8: xor r12, r11
    r12 = v3287;

    // 0x141316ccf: mov rdx, r12
    rdx = v3309;

    // 0x141316ce1: mov r8, r12
    r8 = v3309;

    // 0x141316cfc: mov rdi, r13
    rdi = v3092;

    // 0x141316cff: xor rdi, rax
    rdi = v3366;

    // 0x141316d06: mov rdx, rdi
    rdx = v3377;

    // 0x141316d0d: mov rbx, rdi
    rbx = v3377;

    // 0x141316d35: mov rdi, r13
    rdi = v3092;

    // 0x141316d3c: xor rdi, rax
    rdi = v3439;

    // 0x141316d43: mov rdx, rdi
    rdx = v3461;

    // 0x141316d4a: mov r11, rdi
    r11 = v3461;

    // 0x141316d7f: mov rdx, rax
    rdx = v3527;

    // 0x141316dc2: xor r13, r9
    r13 = v3600;

    // 0x141316dc9: mov rdi, r13
    rdi = v3609;

    // 0x141316dd0: mov r11, r13
    r11 = v3609;

    // 0x141316e1a: lea rax, [r8 + r12]
    rax = v3538;

    // 0x141316e2e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2891;

    // 0x141316e32: imul rdx, r14
    rdx = v3727;

    // 0x141316e5a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2912;

    // 0x141316e85: mov rcx, rsi
    rcx = v3772;

    // 0x141316e8f: sub r11, rdi
    r11 = v3836;

    // 0x141316e9f: mov r11, qword ptr [rbp - 0x98]
    r11 = v2831;

    // 0x141316ea9: add r8, r12
    r8 = v3864;

    // 0x141316eaf: add r8, rdi
    r8 = v3880;

    // 0x141316eb2: mov r9, qword ptr [rbp - 0x30]
    r9 = v3125;

    // 0x141316eba: add r8, rax
    r8 = v3888;

    // 0x141316ed7: mov r13, r10
    r13 = v2833;

    // 0x141316eea: imul rdi, r14
    rdi = v3940;

    // 0x141316ef1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2986;

    // 0x141316f22: add rsi, rdx
    rsi = v4006;

    // 0x141316f40: mov r10, qword ptr [rbp - 0x70]
    r10 = v3153;

    // 0x141316fd3: sub rdx, rax
    rdx = v4193;

    // 0x141317009: add rax, r8
    rax = v4089;

    // 0x14131700c: mov rdi, r9
    rdi = v3896;

    // 0x141317023: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2912;

    // 0x141317040: imul rcx, rax
    rcx = v4315;

    // 0x141317071: mov rax, qword ptr [rbp - 0x80]
    rax = v3092;

    // 0x141317075: xor rax, rsi
    rax = v4381;

    // 0x14131707c: mov rdx, rax
    rdx = v4392;

    // 0x141317083: mov rdi, rax
    rdi = v4392;

    // 0x141317098: mov r14, rdi
    r14 = v4427;

    // 0x1413170a5: mov r11, qword ptr [rbp - 0x50]
    r11 = v2973;

    // 0x1413170a9: mov r10, r11
    r10 = v4438;

    // 0x1413170ac: xor r10, rax
    r10 = t1;

    // 0x1413170af: imul r10, rax
    r10 = t2;

    // 0x1413170b3: mov rdx, r10
    rdx = v4449;

    // 0x1413170b6: shr rdx, 0x3c
    rdx = t3;

    // 0x1413170ba: mov rdi, r10
    rdi = v4449;

    // 0x1413170c0: shr rdi, cl
    rdi = t4;

    // 0x1413170c3: mov ecx, edx
    rcx = t5;

    // 0x1413170c5: shr rdi, cl
    rdi = t6;

    // 0x1413170d6: xor rdi, r10
    rdi = t7;

    // 0x1413170d9: imul rdi, rax
    rdi = t8;

    // 0x1413170e7: mov rsi, r11
    rsi = v4438;

    // 0x1413170ea: xor rsi, rax
    rsi = t9;

    // 0x1413170ed: imul rsi, rax
    rsi = t10;

    // 0x1413170f1: mov rdx, rsi
    rdx = v4527;

    // 0x1413170f4: shr rdx, 0x3c
    rdx = t11;

    // 0x1413170f8: mov r10, rsi
    r10 = v4527;

    // 0x1413170fe: shr r10, cl
    r10 = t12;

    // 0x141317101: mov ecx, edx
    rcx = t13;

    // 0x141317103: shr r10, cl
    r10 = t14;

    // 0x141317106: xor r10, rsi
    r10 = t15;

    // 0x141317109: imul r10, rax
    r10 = t16;

    // 0x14131710d: xor rdi, r10
    rdi = t17;

    // 0x14131711a: xor rbx, rdi
    rbx = t18;

    // 0x141317127: mov rsi, r11
    rsi = v4438;

    // 0x14131712a: mov r15, r11
    r15 = v4438;

    // 0x14131712d: xor rsi, rax
    rsi = t19;

    // 0x141317130: imul rsi, rax
    rsi = t20;

    // 0x141317134: mov rdx, rsi
    rdx = v4601;

    // 0x141317137: shr rdx, 0x3c
    rdx = t21;

    // 0x14131713b: mov rdi, rsi
    rdi = v4601;

    // 0x141317141: shr rdi, cl
    rdi = t22;

    // 0x141317144: mov ecx, edx
    rcx = t23;

    // 0x141317146: shr rdi, cl
    rdi = t24;

    // 0x141317149: xor rdi, rsi
    rdi = t25;

    // 0x14131714c: imul rdi, rax
    rdi = t26;

    // 0x141317150: xor rdi, r10
    rdi = t27;

    // 0x14131715d: xor rax, rdi
    rax = t28;

    // 0x141317160: mov rdx, rax
    rdx = v4655;

    // 0x141317170: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3038;

    // 0x14131717b: sub rsi, rcx
    rsi = t29;

    // 0x14131717e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3125;

    // 0x1413171a1: or rdx, rbx
    rdx = t30;

    // 0x1413171ab: sete r12b
    r12 = t31;

    // 0x1413171b9: mov rbx, r15
    rbx = v4592;

    // 0x1413171bc: xor rbx, r11
    rbx = t32;

    // 0x1413171bf: imul rbx, r11
    rbx = t33;

    // 0x1413171c3: mov rdx, rbx
    rdx = v4762;

    // 0x1413171c6: shr rdx, 0x3c
    rdx = t34;

    // 0x1413171ca: mov r15, rbx
    r15 = v4762;

    // 0x1413171d0: shr r15, cl
    r15 = t35;

    // 0x1413171d3: mov ecx, edx
    rcx = t36;

    // 0x1413171d5: shr r15, cl
    r15 = t37;

    // 0x1413171e7: xor r15, rbx
    r15 = t38;

    // 0x1413171ea: imul r15, r11
    r15 = t39;

    // 0x1413171ee: xor r15, r10
    r15 = t40;

    // 0x1413171fb: xor rax, r15
    rax = t41;

    // 0x14131720a: sete al
    rax = t42;

    // 0x14131720d: and eax, r12d
    rax = t43;

    // 0x141317210: or eax, dword ptr [rbp - 0x20]
    rax = t43;

    // 0x141317213: mov r14, rax
    r14 = v4853;

    // 0x141317224: mov r11, qword ptr [rbp - 0x78]
    r11 = v3012;

    // 0x141317228: mov r9, r11
    r9 = v4875;

    // 0x14131722b: xor r9, r8
    r9 = v4873;

    // 0x141317232: mov rdx, r9
    rdx = v4886;

    // 0x141317240: mov r10, r9
    r10 = v4886;

    // 0x14131725a: mov rbx, r11
    rbx = v4875;

    // 0x14131725d: mov r15, r11
    r15 = v4875;

    // 0x141317260: xor rbx, r9
    rbx = v4943;

    // 0x141317267: mov rdx, rbx
    rdx = v4956;

    // 0x14131726e: mov r11, rbx
    r11 = v4956;

    // 0x141317286: imul rdi, r14
    rdi = t44;

    // 0x14131729a: mov r14, qword ptr [rbp - 0x28]
    r14 = v2891;

    // 0x1413172af: sub r8, rdi
    r8 = t45;

    // 0x1413172b2: imul r8, rdx
    r8 = v5056;

    // 0x1413172d9: mov rbx, r15
    rbx = v4947;

    // 0x1413172dc: mov r12, r15
    r12 = v4947;

    // 0x1413172df: xor rbx, r10
    rbx = v5104;

    // 0x1413172e6: mov rdx, rbx
    rdx = v5117;

    // 0x1413172ed: mov r15, rbx
    r15 = v5117;

    // 0x14131732d: mov r10, r12
    r10 = v5108;

    // 0x141317330: xor r10, r9
    r10 = v5206;

    // 0x141317337: mov rdx, r10
    rdx = v5217;

    // 0x14131733e: mov r15, r10
    r15 = v5217;

    // 0x141317355: mov r13, r14
    r13 = v5261;

    // 0x14131737b: mov r10, rdx
    r10 = v5314;

    // 0x141317388: mov rbx, r12
    rbx = v5108;

    // 0x14131738b: xor rbx, r9
    rbx = v5318;

    // 0x141317392: mov rdx, rbx
    rdx = v5329;

    // 0x141317399: mov r14, rbx
    r14 = v5329;

    // 0x1413173ad: mov r15, r10
    r15 = v5364;

    // 0x1413173c5: add r8, rdi
    r8 = t46;

    // 0x1413173c8: mov rax, r14
    rax = v5395;

    // 0x1413173cb: sub rax, r8
    rax = t47;

    // 0x1413173d8: add rbx, rax
    rbx = t48;

    // 0x1413173e5: mov r10, qword ptr [rbp - 0x10]
    r10 = v3038;

    // 0x1413173e9: mov r11, r10
    r11 = v5443;

    // 0x1413173ec: xor r11, r9
    r11 = t49;

    // 0x1413173ef: imul r11, r9
    r11 = t50;

    // 0x1413173f3: mov rdx, r11
    rdx = v5454;

    // 0x1413173f6: shr rdx, 0x3c
    rdx = t51;

    // 0x1413173fa: mov r14, qword ptr [rbp - 0x40]
    r14 = v3928;

    // 0x141317405: mov rdi, r11
    rdi = v5454;

    // 0x14131740a: shr rdi, cl
    rdi = t52;

    // 0x14131740d: mov ecx, edx
    rcx = t53;

    // 0x14131740f: shr rdi, cl
    rdi = t54;

    // 0x141317416: add rbx, r8
    rbx = v5413;

    // 0x141317419: mov r13, rbx
    r13 = v5511;

    // 0x14131741c: xor rdi, r11
    rdi = t55;

    // 0x14131741f: imul rdi, r9
    rdi = t56;

    // 0x14131742d: mov r9, r10
    r9 = v5443;

    // 0x141317430: xor r9, r8
    r9 = t57;

    // 0x141317433: imul r9, r8
    r9 = t58;

    // 0x141317437: mov rdx, r9
    rdx = v5543;

    // 0x14131743a: shr rdx, 0x3c
    rdx = t59;

    // 0x14131743e: mov r11, r9
    r11 = v5543;

    // 0x141317443: shr r11, cl
    r11 = t60;

    // 0x141317446: mov ecx, edx
    rcx = t61;

    // 0x141317448: shr r11, cl
    r11 = t62;

    // 0x14131744b: xor r11, r9
    r11 = t63;

    // 0x14131744e: imul r11, r8
    r11 = t64;

    // 0x141317452: xor r11, rdi
    r11 = t65;

    // 0x14131745f: xor r9, r11
    r9 = t66;

    // 0x14131746c: mov r11, r10
    r11 = v5443;

    // 0x14131746f: mov r15, r10
    r15 = v5443;

    // 0x141317472: xor r11, r8
    r11 = t67;

    // 0x141317475: imul r11, r8
    r11 = t68;

    // 0x141317479: mov rdx, r11
    rdx = v5617;

    // 0x14131747c: shr rdx, 0x3c
    rdx = t69;

    // 0x141317480: mov rbx, r11
    rbx = v5617;

    // 0x141317485: shr rbx, cl
    rbx = t70;

    // 0x141317488: mov ecx, edx
    rcx = t71;

    // 0x14131748a: shr rbx, cl
    rbx = t72;

    // 0x14131748d: xor rbx, r11
    rbx = t73;

    // 0x141317490: imul rbx, r8
    rbx = t74;

    // 0x141317494: xor rbx, rdi
    rbx = t75;

    // 0x1413174a1: xor rcx, rbx
    rcx = t76;

    // 0x1413174a7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3772;

    // 0x1413174b8: sub r12, r13
    r12 = t77;

    // 0x1413174c6: or rcx, r9
    rcx = t78;

    // 0x1413174d4: sete bl
    rbx = t79;

    // 0x1413174e1: mov rsi, r15
    rsi = v5608;

    // 0x1413174e4: mov r11, r15
    r11 = v5608;

    // 0x1413174e7: xor r11, r10
    r11 = t80;

    // 0x1413174ea: imul r11, r10
    r11 = t81;

    // 0x1413174ee: mov rdx, r11
    rdx = v5742;

    // 0x1413174f1: shr rdx, 0x3c
    rdx = t82;

    // 0x1413174f5: mov r15, r11
    r15 = v5742;

    // 0x1413174fa: shr r15, cl
    r15 = t83;

    // 0x1413174fd: mov ecx, edx
    rcx = t84;

    // 0x1413174ff: shr r15, cl
    r15 = t85;

    // 0x141317502: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4699;

    // 0x14131750d: and bl, r8b
    rbx = t86;

    // 0x141317510: xor r15, r11
    r15 = t87;

    // 0x141317513: imul r15, r10
    r15 = t88;

    // 0x141317517: xor r15, rdi
    r15 = t89;

    // 0x141317529: sete dl
    rdx = t90;

    // 0x14131752c: mov r8, rdx
    r8 = v5831;

    // 0x141317539: xor rsi, r11
    rsi = t91;

    // 0x14131753c: imul rsi, r11
    rsi = t92;

    // 0x141317540: mov rdx, rsi
    rdx = v5844;

    // 0x141317543: shr rdx, 0x3c
    rdx = t93;

    // 0x141317547: mov r10, rsi
    r10 = v5844;

    // 0x14131754c: shr r10, cl
    r10 = t94;

    // 0x14131754f: mov ecx, edx
    rcx = t95;

    // 0x141317551: shr r10, cl
    r10 = t96;

    // 0x14131755e: xor r10, rsi
    r10 = t97;

    // 0x141317561: imul r10, r11
    r10 = t98;

    // 0x141317565: xor r10, rdi
    r10 = t99;

    // 0x14131756f: mov rax, r10
    rax = v5909;

    // 0x141317572: mov r15, r13
    r15 = v5519;

    // 0x14131757c: sub rax, r13
    rax = t100;

    // 0x14131757f: sub rax, r12
    rax = v5942;

    // 0x141317582: mov r14, r12
    r14 = v5712;

    // 0x141317596: add r13, rax
    r13 = t101;

    // 0x1413175a3: mov r10, qword ptr [rbp - 0x78]
    r10 = v3012;

    // 0x1413175a7: mov rdi, r10
    rdi = v5983;

    // 0x1413175aa: xor rdi, rsi
    rdi = v5981;

    // 0x1413175b1: mov rdx, rdi
    rdx = v5994;

    // 0x1413175b8: mov r8, qword ptr [rbp - 0x40]
    r8 = v3928;

    // 0x1413175c3: mov r9, rdi
    r9 = v5994;

    // 0x1413175dd: mov rbx, r10
    rbx = v5983;

    // 0x1413175e0: xor rbx, rdi
    rbx = v6053;

    // 0x1413175e7: mov rdx, rbx
    rdx = v6064;

    // 0x1413175ee: mov r12, rbx
    r12 = v6064;

    // 0x14131760e: mov r11, qword ptr [rbp - 0x30]
    r11 = v3125;

    // 0x141317619: add rsi, r15
    rsi = v5929;

    // 0x141317626: sub rdi, rsi
    rdi = t102;

    // 0x141317653: mov rdx, r10
    rdx = v5983;

    // 0x141317656: xor rdx, r8
    rdx = v6190;

    // 0x14131765d: mov r9, rdx
    r9 = v6201;

    // 0x141317664: mov r15, rdx
    r15 = v6201;

    // 0x14131769d: mov rdx, r10
    rdx = v5983;

    // 0x1413176a0: xor rdx, r14
    rdx = v6278;

    // 0x1413176a7: mov r8, rdx
    r8 = v6289;

    // 0x1413176ae: mov r15, rdx
    r15 = v6289;

    // 0x1413176ed: xor r10, r8
    r10 = v6368;

    // 0x1413176f4: mov rdx, r10
    rdx = v6377;

    // 0x1413176fb: mov rbx, r10
    rbx = v6377;

    // 0x141317719: mov rax, rbx
    rax = v6421;

    // 0x14131771c: sub rax, qword ptr [rbp - 0xf0]
    rax = t103;

    // 0x141317723: sub rax, qword ptr [rbp - 0x88]
    rax = v6441;

    // 0x14131772a: sub rax, r13
    rax = v6449;

    // 0x14131772d: sub rax, rdi
    rax = v6457;

    // 0x14131773a: add rcx, rax
    rcx = t104;

    // 0x14131773d: add rsi, qword ptr [rbp - 0xe8]
    rsi = t105;

    // 0x141317744: add rsi, rdi
    rsi = v6483;

    // 0x141317751: add rbx, rsi
    rbx = t106;

    // 0x141317758: add rbx, rcx
    rbx = v6501;

    // 0x141317762: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2805;

    // 0x141317769: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3038;

    // 0x14131776d: sub rdx, rsi
    rdx = t107;

    // 0x141317770: mov rax, qword ptr [rbp - 0x20]
    rax = v4853;

    // 0x141317774: imul rax, rdx
    rax = t108;

    // 0x141317786: add rsi, rax
    rsi = t109;

    // 0x141317789: sub rcx, rsi
    rcx = t110;

    // 0x141317796: add r8, rcx
    r8 = t111;

    // 0x141317799: imul r8, qword ptr [rbp - 0x18]
    r8 = v6577;

    // 0x14131779e: add rax, r8
    rax = t112;

    // 0x1413177a1: sub rdx, rax
    rdx = t113;

    // 0x1413177a4: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3025;

    // 0x1413177ab: sub rcx, rsi
    rcx = t114;

    // 0x1413177ae: sub rcx, r8
    rcx = t115;

    // 0x1413177b1: add r8, rsi
    r8 = t116;

    // 0x1413177b4: mov r11, qword ptr [rbp - 0x48]
    r11 = v5880;

    // 0x1413177b8: mov rsi, r11
    rsi = v6631;

    // 0x1413177bb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5699;

    // 0x1413177bf: or rsi, rdi
    rsi = v6635;

    // 0x1413177c2: or rsi, qword ptr [rbp - 0x70]
    rsi = v5364;

    // 0x1413177ca: mov rax, rdx
    rax = v6597;

    // 0x1413177d1: sub rcx, rax
    rcx = v6615;

    // 0x1413177d4: sub rdx, rax
    rdx = v6597;

    // 0x1413177d7: add r8, rax
    r8 = v6623;

    // 0x1413177da: mov rax, rcx
    rax = v6668;

    // 0x1413177dd: mov r9, qword ptr [rbp - 0x28]
    r9 = v6147;

    // 0x1413177e5: sub rdx, rax
    rdx = v6676;

    // 0x1413177e8: add r8, rax
    r8 = v6684;

    // 0x1413177ef: add r8, rdx
    r8 = v6708;

    // 0x1413177f2: mov rax, rdi
    rax = v6635;

    // 0x1413177f5: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2861;

    // 0x1413177fc: or rax, r13
    rax = v6730;

    // 0x1413177ff: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5301;

    // 0x141317806: or rcx, rax
    rcx = v6739;

    // 0x141317809: mov rax, qword ptr [rbp - 0x38]
    rax = v5091;

    // 0x141317825: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2818;

    // 0x14131782c: imul rdi, r10
    rdi = t117;

    // 0x141317830: mov rcx, rax
    rcx = v6757;

    // 0x141317833: mov r14, rax
    r14 = v6757;

    // 0x14131783a: imul rcx, r10
    rcx = v6768;

    // 0x141317848: mov rax, rcx
    rax = v6789;

    // 0x14131784b: imul rax, rdx
    rax = t118;

    // 0x14131784f: add rax, rdi
    rax = t119;

    // 0x141317852: imul rcx, rsi
    rcx = t120;

    // 0x141317860: imul rsi, r10
    rsi = t121;

    // 0x141317864: add rsi, rcx
    rsi = t122;

    // 0x14131786b: mov r12, r11
    r12 = v6631;

    // 0x14131786e: add rax, rsi
    rax = v6801;

    // 0x141317871: sub rcx, rsi
    rcx = v6809;

    // 0x141317878: imul rsi, r10
    rsi = t123;

    // 0x14131787c: imul r10, rdx
    r10 = t124;

    // 0x141317880: mov r11, qword ptr [rbp - 0x50]
    r11 = v2973;

    // 0x141317884: add rsi, r11
    rsi = t125;

    // 0x141317887: add rsi, rcx
    rsi = t126;

    // 0x14131788a: add r10, rcx
    r10 = t127;

    // 0x141317891: add rax, rsi
    rax = v6833;

    // 0x141317894: sub r10, rsi
    r10 = v6877;

    // 0x14131789b: add r10, rax
    r10 = v6889;

    // 0x14131789e: mov rax, r14
    rax = v6776;

    // 0x1413178a1: or rax, r9
    rax = v6917;

    // 0x1413178a4: or rax, r15
    rax = v6919;

    // 0x1413178ae: or rax, r12
    rax = v6926;

    // 0x1413178bb: imul rcx, rax
    rcx = v6951;

    // 0x1413178d8: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3064;

    // 0x1413178df: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2999;

    // 0x1413178e3: sub rdx, r14
    rdx = t128;

    // 0x1413178ec: or rcx, r15
    rcx = v6992;

    // 0x1413178ef: imul rcx, rdx
    rcx = v6982;

    // 0x1413178f3: imul rax, r11
    rax = v6859;

    // 0x1413178fa: add rcx, r14
    rcx = t129;

    // 0x14131790a: mov r11, qword ptr [rbp - 0x78]
    r11 = v3012;

    // 0x14131791b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3662;

    // 0x14131792f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4823;

    // 0x141317936: or rsi, qword ptr [rbp - 0x128]
    rsi = t130;

    // 0x14131793d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2673;

    // 0x14131795d: setne r12b
    r12 = t131;

    // 0x141317961: and r12d, edx
    r12 = t132;

    // 0x141317964: or rdi, r13
    rdi = v6730;

    // 0x141317967: mov rax, qword ptr [rbp - 0x98]
    rax = v4487;

    // 0x14131796e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5395;

    // 0x141317985: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5364;

    // 0x14131798d: add r9, rax
    r9 = v7163;

    // 0x14131799a: mov r13, r14
    r13 = v6978;

    // 0x14131799d: imul rax, r14
    rax = t133;

    // 0x1413179a1: mov r8, r11
    r8 = v7038;

    // 0x1413179ae: sub r13, rcx
    r13 = v7201;

    // 0x1413179b1: or rdi, rsi
    rdi = v7185;

    // 0x1413179bf: sub rax, rcx
    rax = v7203;

    // 0x1413179c2: sub rax, rdi
    rax = v7252;

    // 0x1413179c5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5699;

    // 0x1413179f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4853;

    // 0x1413179f7: imul rax, rdi
    rax = t134;

    // 0x141317a05: add r10, rax
    r10 = t135;

    // 0x141317a08: mov r11, qword ptr [rbp - 0x18]
    r11 = v5036;

    // 0x141317a0c: imul r10, r11
    r10 = v7320;

    // 0x141317a17: sub rax, r10
    rax = t136;

    // 0x141317a24: add r10, rax
    r10 = t137;

    // 0x141317a32: sub rax, r10
    rax = v7345;

    // 0x141317a3f: add r10, rax
    r10 = t138;

    // 0x141317a4a: or rcx, r11
    rcx = v7328;

    // 0x141317a4d: or rcx, rsi
    rcx = v7411;

    // 0x141317a50: or rcx, r12
    rcx = t139;

    // 0x141317a61: mov r8, rcx
    r8 = v7432;

    // 0x141317a68: add r8, qword ptr [rbp - 0xc0]
    r8 = v7040;

    // 0x141317a7d: mov r10, qword ptr [rbp - 0x80]
    r10 = v3092;

    // 0x141317a81: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3077;

    // 0x141317a85: sub rbx, r10
    rbx = v7460;

    // 0x141317a92: imul r12, rdi
    r12 = t140;

    // 0x141317a96: imul rdi, rbx
    rdi = t141;

    // 0x141317a9a: add r10, rdi
    r10 = v7476;

    // 0x141317aa1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2973;

    // 0x141317aa5: sub rsi, r10
    rsi = t142;

    // 0x141317aa8: imul rsi, r11
    rsi = v7501;

    // 0x141317ab0: add rdi, rsi
    rdi = t143;

    // 0x141317ab3: sub rbx, rdi
    rbx = t144;

    // 0x141317ac8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6644;

    // 0x141317ad4: sub r11, r10
    r11 = t145;

    // 0x141317ad7: sub r11, rsi
    r11 = t146;

    // 0x141317ada: sub r11, rdi
    r11 = v7585;

    // 0x141317ae7: add rbx, r11
    rbx = t147;

    // 0x141317aea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5909;

    // 0x141317af1: sub rsi, r9
    rsi = t148;

    // 0x141317af4: mov r10, qword ptr [rbp - 0x60]
    r10 = v7295;

    // 0x141317af8: sub rsi, r10
    rsi = v7613;

    // 0x141317b05: add r15, rsi
    r15 = t149;

    // 0x141317b08: mov r11, qword ptr [rbp - 0x48]
    r11 = v5880;

    // 0x141317b10: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6421;

    // 0x141317b1a: sub rdi, r10
    rdi = v7649;

    // 0x141317b1d: sub rdi, r15
    rdi = v7657;

    // 0x141317b2d: sub rax, qword ptr [rbp - 0x30]
    rax = v7378;

    // 0x141317b3b: add rdi, rax
    rdi = t150;

    // 0x141317b46: sub rax, rdi
    rax = v7683;

    // 0x141317b53: add r14, rax
    r14 = t151;

    // 0x141317b56: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6147;

    // 0x141317b5e: sub rax, r14
    rax = v7716;

    // 0x141317b6b: add rdi, rax
    rdi = t152;

    // 0x141317b72: mov rax, qword ptr [rbp - 0x58]
    rax = v7532;

    // 0x141317b76: sub rax, qword ptr [rbp - 0x10]
    rax = v7762;

    // 0x141317b7a: sub rax, rbx
    rax = v7764;

    // 0x141317b7d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6361;

    // 0x141317b9c: or rsi, qword ptr [rbp - 0x28]
    rsi = v6147;

    // 0x141317baa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3012;

    // 0x141317bb6: add rax, rcx
    rax = v7454;

    // 0x141317bb9: add rdx, rcx
    rdx = v7454;

    // 0x141317bc0: add r8, rax
    r8 = v7862;

    // 0x141317bc3: sub rdx, rax
    rdx = v7854;

    // 0x141317bca: add rdx, r8
    rdx = v7866;

    // 0x141317bcd: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x141317be9: mov rax, qword ptr [rbp - 0x140]
    rax = v3051;

    // 0x141317bf4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6757;

    // 0x141317c06: mov r8, rdi
    r8 = v7919;

    // 0x141317c0d: add r8, rcx
    r8 = v7913;

    // 0x141317c30: add rcx, rdi
    rcx = v7941;

    // 0x141317c33: add rax, rdi
    rax = v7941;

    // 0x141317c3a: add r8, rcx
    r8 = v7971;

    // 0x141317c3d: sub rax, rcx
    rax = v7963;

    // 0x141317c44: add rax, r8
    rax = v7975;

    // 0x141317c4e: or rsi, r11
    rsi = v7641;

    // 0x141317c51: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7237;

    // 0x141317c58: mov rax, qword ptr [rbp - 0xc8]
    rax = v7209;

    // 0x141317c5f: add rax, rdx
    rax = v8021;

    // 0x141317c62: sub r13, rdx
    r13 = v7222;

    // 0x141317c65: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7270;

    // 0x141317c6c: add rax, rdx
    rax = v8041;

    // 0x141317c6f: sub r13, rdx
    r13 = v8033;

    // 0x141317c76: add r13, rax
    r13 = v8043;

    // 0x141317c80: mov rax, qword ptr [rbp - 0x50]
    rax = v7509;

    // 0x141317c84: add rax, qword ptr [rbp - 0x80]
    rax = t153;

    // 0x141317c88: add rax, qword ptr [rbp - 0x10]
    rax = v8084;

    // 0x141317c8c: add rax, rbx
    rax = v8092;

    // 0x141317c8f: add rax, qword ptr [rbp - 0x58]
    rax = v8100;

    // 0x141317ca1: add r9, qword ptr [rbp - 0x60]
    r9 = v8127;

    // 0x141317ca5: add r9, r15
    r9 = v8135;

    // 0x141317cb5: add rax, qword ptr [rbp - 0x20]
    rax = v8153;

    // 0x141317cc0: add r12, qword ptr [rbp - 0xe0]
    r12 = t154;

    // 0x141317cc7: add r12, qword ptr [rbp - 0xa8]
    r12 = t155;

    // 0x141317cce: add r12, qword ptr [rbp - 0xa0]
    r12 = v8188;

    // 0x141317cd5: add r12, qword ptr [rbp - 0x30]
    r12 = v8196;

    // 0x141317cd9: add r12, qword ptr [rbp - 0x18]
    r12 = v8204;

    // 0x141317cdd: add r12, r14
    r12 = v8212;

    // 0x141317ce0: add r12, qword ptr [rbp - 0x40]
    r12 = v8220;

    // 0x141317cee: add rax, r12
    rax = t156;

    // 0x141317cf1: add rax, qword ptr [rbp - 0x88]
    rax = t157;

    // 0x141317cf8: mov r12, r10
    r12 = v7894;

    // 0x141317d02: pop rbp
    rbp = v2057;

    // 0x14047baed: mov rsp, r12
    rsp = v8254;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6720;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6909;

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
    rsi = v7010;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7021;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7886;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7995;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8063;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8108;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023ca2: mov rax, rcx
    rax = v8282;

    // 0x140023caf: mov r9, rcx
    r9 = v8282;

    // 0x140023cb2: imul r9, r8
    r9 = t158;

    // 0x140023cb6: mov r10, r9
    r10 = v8398;

    // 0x140023cb9: shr r10, 0x20
    r10 = t159;

    // 0x140023cbd: mov rcx, r9
    rcx = v8398;

    // 0x140023cc0: shr rcx, 0x3c
    rcx = t160;

    // 0x140023cc4: shr r10, cl
    r10 = t161;

    // 0x140023cc7: xor r10, r9
    r10 = t162;

    // 0x140023cca: imul r10, r8
    r10 = t163;

    // 0x140023cce: xor r10, rax
    r10 = t164;

    // 0x140023ce7: imul rdx, r10
    rdx = t165;

    // 0x140023cf5: xor rcx, rax
    rcx = t166;

    // 0x140023cf8: xor rcx, rdx
    rcx = t167;

    // 0x140023d05: imul rax, r10
    rax = t168;

    // 0x140023d10: sub rdx, rax
    rdx = t169;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8464;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8464;

    // 0x1400bd978: imul rdx, rax
    rdx = t170;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8609;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t171;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8609;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t172;

    // 0x1400bd98a: shr r15, cl
    r15 = t173;

    // 0x1400bd997: xor r15, rdx
    r15 = t174;

    // 0x1400bd99a: imul r15, rax
    r15 = t175;

    // 0x1400bd99e: xor r15, rsi
    r15 = t176;

    // 0x1400bd9a1: imul r14, r15
    r14 = t177;

    // 0x1400bd9ac: neg r14
    r14 = t178;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t179;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t179;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t180;

    // 0x1400bd9d4: imul rax, r15
    rax = t181;

    // 0x1400bd9df: neg rax
    rax = t182;

    // 0x1400bd9f0: imul rax, r15
    rax = t183;

    // 0x1400bd9fb: neg rax
    rax = t184;

    // 0x1400bda0c: imul rax, r15
    rax = t185;

    // 0x1400bda1a: xor r8, rsi
    r8 = t186;

    // 0x1400bda1d: xor r8, rax
    r8 = t187;

    // 0x1400bda3b: imul rax, r15
    rax = t188;

    // 0x1400bda46: sub r10, rax
    r10 = t189;

    // 0x14014ff78: mov rsi, r8
    rsi = v8749;

    // 0x14014ff7b: mov rax, rcx
    rax = v8765;

    // 0x14014ff88: mov r10, rsi
    r10 = v8856;

    // 0x14014ff8b: imul r10, r8
    r10 = t190;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8864;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t191;

    // 0x14014ff96: mov rcx, r10
    rcx = v8864;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t192;

    // 0x14014ff9d: shr rbx, cl
    rbx = t193;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8732;

    // 0x14014ffa3: xor rbx, r10
    rbx = t194;

    // 0x14014ffa6: imul rbx, r8
    rbx = t195;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t196;

    // 0x14014ffb1: or rax, r9
    rax = v8758;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t197;

    // 0x14014ffc9: neg rcx
    rcx = t198;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t199;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t200;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t201;

    // 0x14014fff8: imul rdx, rbx
    rdx = t202;

    // 0x140150003: sub r9, rdx
    r9 = t203;

    // 0x140150006: mov rdx, rax
    rdx = v8920;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8983;

    // 0x140097d94: mov rax, rcx
    rax = v8960;

    // 0x140097da1: mov r10, rcx
    r10 = v8960;

    // 0x140097da4: imul r10, rdx
    r10 = t204;

    // 0x140097da8: mov rsi, r10
    rsi = v9041;

    // 0x140097dab: shr rsi, 0x20
    rsi = t205;

    // 0x140097daf: mov rcx, r10
    rcx = v9041;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t206;

    // 0x140097db6: shr rsi, cl
    rsi = t207;

    // 0x140097db9: xor rsi, r10
    rsi = t208;

    // 0x140097dbc: imul rsi, rdx
    rsi = t209;

    // 0x140097dc0: xor rsi, rax
    rsi = t210;

    // 0x140097dcd: imul rax, rsi
    rax = t211;

    // 0x140097ddb: xor rcx, rax
    rcx = t212;

    // 0x140097de8: imul rax, rsi
    rax = t213;

    // 0x140097df6: xor r11, rax
    r11 = t214;

    // 0x140097e03: imul rax, rsi
    rax = t215;

    // 0x140097e11: xor rsi, rax
    rsi = t216;

    // 0x140097e14: mov r10, rcx
    r10 = v9096;

    // 0x140097e1c: mov rax, r10
    rax = v9133;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x1404411a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141592146: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141592157: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141316aca: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141316ad9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x43;
    *(uint8_t*)0x7fff001fed4e = 0xd8;
    *(uint8_t*)0x7fff001fed4d = 0xa6;
    *(uint8_t*)0x7fff001fed4c = 0x1f;
    *(uint8_t*)0x7fff001fed4b = 0xb1;
    *(uint8_t*)0x7fff001fed4a = 0x49;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141316ae5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t301;
    *(uint8_t*)0x7fff001fed8e = t302;
    *(uint8_t*)0x7fff001fed8d = t303;
    *(uint8_t*)0x7fff001fed8c = t304;
    *(uint8_t*)0x7fff001fed8b = t305;
    *(uint8_t*)0x7fff001fed8a = t306;
    *(uint8_t*)0x7fff001fed89 = t307;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141316af1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t308;
    *(uint8_t*)0x7fff001fed7e = t309;
    *(uint8_t*)0x7fff001fed7d = t310;
    *(uint8_t*)0x7fff001fed7c = t311;
    *(uint8_t*)0x7fff001fed7b = t312;
    *(uint8_t*)0x7fff001fed7a = t313;
    *(uint8_t*)0x7fff001fed79 = t314;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141316b21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43f4e2faaad59c4d;

    // 0x141316b28: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2861;

    // 0x141316b3b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x43f4e2faaad59c4e;

    // 0x141316b45: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2891;

    // 0x141316b59: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x141316b87: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t315;
    *(uint8_t*)0x7fff001fede6 = t316;
    *(uint8_t*)0x7fff001fede5 = t317;
    *(uint8_t*)0x7fff001fede4 = t318;
    *(uint8_t*)0x7fff001fede3 = t319;
    *(uint8_t*)0x7fff001fede2 = t320;
    *(uint8_t*)0x7fff001fede1 = t321;
    *(uint64_t*)0x7fff001fede0 = v2973;

    // 0x141316b93: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v2986;

    // 0x141316ba2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t322;
    *(uint8_t*)0x7fff001fedd6 = t323;
    *(uint8_t*)0x7fff001fedd5 = t324;
    *(uint8_t*)0x7fff001fedd4 = t325;
    *(uint8_t*)0x7fff001fedd3 = t326;
    *(uint8_t*)0x7fff001fedd2 = t327;
    *(uint8_t*)0x7fff001fedd1 = t328;
    *(uint64_t*)0x7fff001fedd0 = v2999;

    // 0x141316bae: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3012;

    // 0x141316bba: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t329;
    *(uint8_t*)0x7fff001fecfe = t330;
    *(uint8_t*)0x7fff001fecfd = t331;
    *(uint8_t*)0x7fff001fecfc = t332;
    *(uint8_t*)0x7fff001fecfb = t333;
    *(uint8_t*)0x7fff001fecfa = t334;
    *(uint8_t*)0x7fff001fecf9 = t335;
    *(uint64_t*)0x7fff001fecf8 = v3025;

    // 0x141316bc9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x141316bd5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3051;

    // 0x141316be4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t343;
    *(uint8_t*)0x7fff001fed6e = t344;
    *(uint8_t*)0x7fff001fed6d = t345;
    *(uint8_t*)0x7fff001fed6c = t346;
    *(uint8_t*)0x7fff001fed6b = t347;
    *(uint8_t*)0x7fff001fed6a = t348;
    *(uint8_t*)0x7fff001fed69 = t349;
    *(uint64_t*)0x7fff001fed68 = v3064;

    // 0x141316bf3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t350;
    *(uint8_t*)0x7fff001fedde = t351;
    *(uint8_t*)0x7fff001feddd = t352;
    *(uint8_t*)0x7fff001feddc = t353;
    *(uint8_t*)0x7fff001feddb = t354;
    *(uint8_t*)0x7fff001fedda = t355;
    *(uint8_t*)0x7fff001fedd9 = t356;
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x141316c0f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe3c01abfd451c05f;

    // 0x141316c25: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe3c01abfd451c060;

    // 0x141316c2e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3125;

    // 0x141316c35: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x141316c52: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3153;

    // 0x141316c8c: mov qword ptr [rcx + rsi], r15
    *(uint64_t*)0x7fff001fed60 = v2951;

    // 0x141316cbe: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141316d38: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3092;

    // 0x141316dae: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3580;

    // 0x141316df4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x87;
    *(uint8_t*)0x7fff001fed06 = 0x8;
    *(uint8_t*)0x7fff001fed05 = 0x66;
    *(uint8_t*)0x7fff001fed04 = 0x9e;
    *(uint8_t*)0x7fff001fed03 = 0xad;
    *(uint8_t*)0x7fff001fed02 = 0x3b;
    *(uint8_t*)0x7fff001fed01 = 0xe0;
    *(uint64_t*)0x7fff001fed00 = v3662;

    // 0x141316e05: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3684;

    // 0x141316e40: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xefcb37ccdadae47b;

    // 0x141316e53: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xefcb37ccdadae47c;

    // 0x141316e88: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3772;

    // 0x141316f2f: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x3c;
    *(uint64_t*)0x7fff001ff008 = v4018;

    // 0x141317013: mov dword ptr [rsi + rax], edx
    *(uint32_t*)0x7fff001fed60 = 0x31bccaae;

    // 0x1413170c3: mov ecx, edx
    *(bytes<0>*)<sym> = t357;

    // 0x1413170cf: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xc2;
    *(uint8_t*)0x7fff001fed9e = 0x8c;
    *(uint8_t*)0x7fff001fed9d = 0x71;
    *(uint8_t*)0x7fff001fed9c = 0x1a;
    *(uint8_t*)0x7fff001fed9b = 0x42;
    *(uint8_t*)0x7fff001fed9a = 0xd7;
    *(uint8_t*)0x7fff001fed99 = 0xfa;
    *(uint64_t*)0x7fff001fed98 = v4487;

    // 0x141317101: mov ecx, edx
    *(bytes<0>*)<sym> = t358;

    // 0x141317144: mov ecx, edx
    *(bytes<0>*)<sym> = t359;

    // 0x14131718a: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v4699;

    // 0x1413171a4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t360;
    *(uint8_t*)0x7fff001fed0e = t361;
    *(uint8_t*)0x7fff001fed0d = t362;
    *(uint8_t*)0x7fff001fed0c = t363;
    *(uint8_t*)0x7fff001fed0b = t364;
    *(uint8_t*)0x7fff001fed0a = t365;
    *(uint8_t*)0x7fff001fed09 = t366;
    *(uint64_t*)0x7fff001fed08 = v4731;

    // 0x1413171d3: mov ecx, edx
    *(bytes<0>*)<sym> = t367;

    // 0x1413171e2: mov word ptr [rcx + r8], ax
    *(uint16_t*)0x7fff001fed60 = 0x256e;

    // 0x1413171fe: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t368;
    *(uint8_t*)0x7fff001fed16 = t369;
    *(uint8_t*)0x7fff001fed15 = t370;
    *(uint8_t*)0x7fff001fed14 = t371;
    *(uint8_t*)0x7fff001fed13 = t372;
    *(uint8_t*)0x7fff001fed12 = t373;
    *(uint8_t*)0x7fff001fed11 = t374;
    *(uint64_t*)0x7fff001fed10 = v4823;

    // 0x14131720d: and eax, r12d
    *(bytes<0>*)<sym> = t375;

    // 0x141317216: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t376;
    *(uint8_t*)0x7fff001fee16 = t377;
    *(uint8_t*)0x7fff001fee15 = t378;
    *(uint8_t*)0x7fff001fee14 = t379;
    *(uint8_t*)0x7fff001fee13 = t380;
    *(uint8_t*)0x7fff001fee12 = t381;
    *(uint8_t*)0x7fff001fee11 = t382;
    *(uint64_t*)0x7fff001fee10 = v4853;

    // 0x14131728a: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3928;

    // 0x141317294: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x1413172a1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5036;

    // 0x1413172cb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5091;

    // 0x141317316: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5184;

    // 0x14131736a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaef3b36486a05baf;

    // 0x141317371: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5301;

    // 0x1413173b0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5364;

    // 0x1413173be: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x36;
    *(uint8_t*)0x7fff001fed1e = 0x43;
    *(uint8_t*)0x7fff001fed1d = 0xca;
    *(uint8_t*)0x7fff001fed1c = 0x55;
    *(uint8_t*)0x7fff001fed1b = 0x92;
    *(uint8_t*)0x7fff001fed1a = 0xdd;
    *(uint8_t*)0x7fff001fed19 = 0xf;
    *(uint64_t*)0x7fff001fed18 = v5395;

    // 0x14131740d: mov ecx, edx
    *(bytes<0>*)<sym> = t383;

    // 0x141317446: mov ecx, edx
    *(bytes<0>*)<sym> = t384;

    // 0x141317488: mov ecx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x1413174be: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5699;

    // 0x1413174fd: mov ecx, edx
    *(bytes<0>*)<sym> = t386;

    // 0x141317509: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x31;
    *(uint8_t*)0x7fff001fed62 = 0xbc;
    *(uint8_t*)0x7fff001fed61 = 0x25;
    *(uint64_t*)0x7fff001fed60 = v5725;

    // 0x141317526: cmp r15, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x14131754f: mov ecx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x14131755a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5880;

    // 0x141317568: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t389;
    *(uint8_t*)0x7fff001feda6 = t390;
    *(uint8_t*)0x7fff001feda5 = t391;
    *(uint8_t*)0x7fff001feda4 = t392;
    *(uint8_t*)0x7fff001feda3 = t393;
    *(uint8_t*)0x7fff001feda2 = t394;
    *(uint8_t*)0x7fff001feda1 = t395;
    *(uint64_t*)0x7fff001feda0 = v5909;

    // 0x141317575: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t396;
    *(uint8_t*)0x7fff001fed46 = t397;
    *(uint8_t*)0x7fff001fed45 = t398;
    *(uint8_t*)0x7fff001fed44 = t399;
    *(uint8_t*)0x7fff001fed43 = t400;
    *(uint8_t*)0x7fff001fed42 = t401;
    *(uint8_t*)0x7fff001fed41 = t402;
    *(uint64_t*)0x7fff001fed40 = v5519;

    // 0x141317585: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5712;

    // 0x14131762c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6147;

    // 0x141317643: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfabeb3502052550f;

    // 0x14131768c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf7b2d33c004a0ff;

    // 0x1413176d0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd3bbaf83b0457dd0;

    // 0x141317712: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x7a;
    *(uint8_t*)0x7fff001fed2e = 0xf;
    *(uint8_t*)0x7fff001fed2d = 0x47;
    *(uint8_t*)0x7fff001fed2c = 0x44;
    *(uint8_t*)0x7fff001fed2b = 0x51;
    *(uint8_t*)0x7fff001fed2a = 0x95;
    *(uint8_t*)0x7fff001fed29 = 0x18;
    *(uint64_t*)0x7fff001fed28 = v6421;

    // 0x14131775b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t403;
    *(uint8_t*)0x7fff001fedae = t404;
    *(uint8_t*)0x7fff001fedad = t405;
    *(uint8_t*)0x7fff001fedac = t406;
    *(uint8_t*)0x7fff001fedab = t407;
    *(uint8_t*)0x7fff001fedaa = t408;
    *(uint8_t*)0x7fff001feda9 = t409;
    *(uint64_t*)0x7fff001feda8 = v6513;

    // 0x1413177c6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6644;

    // 0x141317836: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6757;

    // 0x1413178a7: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6361;

    // 0x141317912: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7040;

    // 0x141317944: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v6513;

    // 0x141317947: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v6720;

    // 0x14131794b: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t417;
    *(uint8_t*)0x7fff001fee76 = t418;
    *(uint8_t*)0x7fff001fee75 = t419;
    *(uint8_t*)0x7fff001fee74 = t420;
    *(uint8_t*)0x7fff001fee73 = t421;
    *(uint8_t*)0x7fff001fee72 = t422;
    *(uint8_t*)0x7fff001fee71 = t423;
    *(uint64_t*)0x7fff001fee70 = v6909;

    // 0x14131794f: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t424;
    *(uint8_t*)0x7fff001feece = t425;
    *(uint8_t*)0x7fff001feecd = t426;
    *(uint8_t*)0x7fff001feecc = t427;
    *(uint8_t*)0x7fff001feecb = t428;
    *(uint8_t*)0x7fff001feeca = t429;
    *(uint8_t*)0x7fff001feec9 = t430;
    *(uint64_t*)0x7fff001feec8 = v7010;

    // 0x141317956: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v7021;

    // 0x141317961: and r12d, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1413179a7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7209;

    // 0x1413179b8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7237;

    // 0x1413179cd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7270;

    // 0x1413179e5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7295;

    // 0x141317a10: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t439;
    *(uint8_t*)0x7fff001fed8e = t440;
    *(uint8_t*)0x7fff001fed8d = t441;
    *(uint8_t*)0x7fff001fed8c = t442;
    *(uint8_t*)0x7fff001fed8b = t443;
    *(uint8_t*)0x7fff001fed8a = t444;
    *(uint8_t*)0x7fff001fed89 = t445;
    *(uint64_t*)0x7fff001fed88 = v7330;

    // 0x141317a2b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7363;

    // 0x141317a46: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7396;

    // 0x141317a9d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t446;
    *(uint8_t*)0x7fff001fedb6 = t447;
    *(uint8_t*)0x7fff001fedb5 = t448;
    *(uint8_t*)0x7fff001fedb4 = t449;
    *(uint8_t*)0x7fff001fedb3 = t450;
    *(uint8_t*)0x7fff001fedb2 = t451;
    *(uint8_t*)0x7fff001fedb1 = t452;
    *(uint64_t*)0x7fff001fedb0 = v7480;

    // 0x141317aac: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t453;
    *(uint8_t*)0x7fff001fede6 = t454;
    *(uint8_t*)0x7fff001fede5 = t455;
    *(uint8_t*)0x7fff001fede4 = t456;
    *(uint8_t*)0x7fff001fede3 = t457;
    *(uint8_t*)0x7fff001fede2 = t458;
    *(uint8_t*)0x7fff001fede1 = t459;
    *(uint64_t*)0x7fff001fede0 = v7509;

    // 0x141317ab6: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v7532;

    // 0x141317ad0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7562;

    // 0x141317b42: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7701;

    // 0x141317b88: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7782;

    // 0x141317b90: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7797;

    // 0x141317b98: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7812;

    // 0x141317bd4: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7886;

    // 0x141317c47: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7995;

    // 0x141317c79: mov qword ptr [r10 + 0x150], r13
    *(uint64_t*)0x7fff001fef90 = v8063;

    // 0x141317c93: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
    *(uint64_t*)0x7fff001fefb0 = v8108;

    // 0x141317cb9: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x39;
    *(uint8_t*)0x7fff001fefde = 0x72;
    *(uint8_t*)0x7fff001fefdd = 0x3e;
    *(uint8_t*)0x7fff001fefdc = 0x76;
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0x52;
    *(uint8_t*)0x7fff001fefd9 = 0xd8;
    *(uint64_t*)0x7fff001fefd8 = v8161;

    // 0x14047baf0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14047baf5;

    // 0x14047bafd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14047bb01;

    // 0x140023c9c: push rsi
    *(uint8_t*)0x7fff001feff7 = t474;
    *(uint8_t*)0x7fff001feff6 = t475;
    *(uint8_t*)0x7fff001feff5 = t476;
    *(uint8_t*)0x7fff001feff4 = t477;
    *(uint8_t*)0x7fff001feff3 = t478;
    *(uint8_t*)0x7fff001feff2 = t479;
    *(uint8_t*)0x7fff001feff1 = t480;
    *(uint64_t*)0x7fff001feff0 = v8302;

    // 0x140023c9d: push rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8332;

    // 0x140023d13: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x3d;
    *(uint64_t*)0x7fff001fefb8 = 0x140023d15;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
    *(uint64_t*)0x7fff001fefb0 = v8318;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t488;
    *(uint8_t*)0x7fff001fefae = t489;
    *(uint8_t*)0x7fff001fefad = t490;
    *(uint8_t*)0x7fff001fefac = t491;
    *(uint8_t*)0x7fff001fefab = t492;
    *(uint8_t*)0x7fff001fefaa = t493;
    *(uint8_t*)0x7fff001fefa9 = t494;
    *(uint64_t*)0x7fff001fefa8 = v8294;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t495;
    *(uint8_t*)0x7fff001fefa6 = t496;
    *(uint8_t*)0x7fff001fefa5 = t497;
    *(uint8_t*)0x7fff001fefa4 = t498;
    *(uint8_t*)0x7fff001fefa3 = t499;
    *(uint8_t*)0x7fff001fefa2 = t500;
    *(uint8_t*)0x7fff001fefa1 = t501;
    *(uint64_t*)0x7fff001fefa0 = v8316;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v8292;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8447;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t502;
    *(uint8_t*)0x7fff001fef8e = t503;
    *(uint8_t*)0x7fff001fef8d = t504;
    *(uint8_t*)0x7fff001fef8c = t505;
    *(uint8_t*)0x7fff001fef8b = t506;
    *(uint8_t*)0x7fff001fef8a = t507;
    *(uint8_t*)0x7fff001fef89 = t508;
    *(uint64_t*)0x7fff001fef88 = v8334;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t509;
    *(uint8_t*)0x7fff001fef86 = t510;
    *(uint8_t*)0x7fff001fef85 = t511;
    *(uint8_t*)0x7fff001fef84 = t512;
    *(uint8_t*)0x7fff001fef83 = t513;
    *(uint8_t*)0x7fff001fef82 = t514;
    *(uint8_t*)0x7fff001fef81 = t515;
    *(uint64_t*)0x7fff001fef80 = v8324;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v8445;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t516;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t518;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = t519;
    *(uint8_t*)0x7fff001fef16 = t520;
    *(uint8_t*)0x7fff001fef15 = t521;
    *(uint8_t*)0x7fff001fef14 = t522;
    *(uint8_t*)0x7fff001fef13 = t523;
    *(uint8_t*)0x7fff001fef12 = t524;
    *(uint8_t*)0x7fff001fef11 = t525;
    *(uint64_t*)0x7fff001fef10 = v8664;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = t526;
    *(uint8_t*)0x7fff001fef0e = t527;
    *(uint8_t*)0x7fff001fef0d = t528;
    *(uint8_t*)0x7fff001fef0c = t529;
    *(uint8_t*)0x7fff001fef0b = t530;
    *(uint8_t*)0x7fff001fef0a = t531;
    *(uint8_t*)0x7fff001fef09 = t532;
    *(uint64_t*)0x7fff001fef08 = v8603;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t502;
    *(uint8_t*)0x7fff001fef06 = t503;
    *(uint8_t*)0x7fff001fef05 = t504;
    *(uint8_t*)0x7fff001fef04 = t505;
    *(uint8_t*)0x7fff001fef03 = t506;
    *(uint8_t*)0x7fff001fef02 = t507;
    *(uint8_t*)0x7fff001fef01 = t508;
    *(uint64_t*)0x7fff001fef00 = v8334;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = t533;
    *(uint8_t*)0x7fff001feefe = t534;
    *(uint8_t*)0x7fff001feefd = t535;
    *(uint8_t*)0x7fff001feefc = t536;
    *(uint8_t*)0x7fff001feefb = t537;
    *(uint8_t*)0x7fff001feefa = t538;
    *(uint8_t*)0x7fff001feef9 = t539;
    *(uint64_t*)0x7fff001feef8 = v8675;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = t540;
    *(uint8_t*)0x7fff001feec6 = t541;
    *(uint8_t*)0x7fff001feec5 = t542;
    *(uint8_t*)0x7fff001feec4 = t543;
    *(uint8_t*)0x7fff001feec3 = t544;
    *(uint8_t*)0x7fff001feec2 = t545;
    *(uint8_t*)0x7fff001feec1 = t546;
    *(uint64_t*)0x7fff001feec0 = v8856;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8893;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = t547;
    *(uint8_t*)0x7fff001feeb6 = t548;
    *(uint8_t*)0x7fff001feeb5 = t549;
    *(uint8_t*)0x7fff001feeb4 = t550;
    *(uint8_t*)0x7fff001feeb3 = t551;
    *(uint8_t*)0x7fff001feeb2 = t552;
    *(uint8_t*)0x7fff001feeb1 = t553;
    *(uint64_t*)0x7fff001feeb0 = v8906;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t554;
```
