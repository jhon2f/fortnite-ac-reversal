# Devirtualized pseudocode — chain driver_140487bf4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487bf4` |
| seed | `0x20676b178bb343b5` |
| insns_emulated | `4000` |
| expected_insns | `1114` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1610` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1043 |
| raw mem_writes | 6946 |
| stmts after lifting | 7989 |
| constant-only writes before fold | 7006 |
| constant-only writes after fold  | 7006 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 6376 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x40110000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1612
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
   t86 = concat(extract<63:8>(v5662), (((v5721 == 1) ? 0x1 : 0x0) & 0x1))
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
   t97 = zext<?>(v5879)
   t98 = zext<?>(v5882)
   t99 = (v5871 ^ v5844)
  t100 = (v5901 * v5835)
  t101 = (v5908 ^ v5528)
  t102 = (v5930 - v5519)
  t103 = (v5945 - v5712)
  t104 = (v5974 + v5953)
  t105 = (v5976 * v5883)
  t106 = (v5961 + v6115)
  t107 = (v6130 + v5932)
  t108 = (v6140 - v6132)
  t109 = (v6442 - v5519)
  t110 = (v6444 - v5712)
  t111 = (v6452 - v6115)
  t112 = (v6460 - v6163)
  t113 = (v6476 + v6468)
  t114 = (v6132 + v2792)
  t115 = (v6486 + v6163)
  t116 = (v6502 + v6494)
  t117 = (v6535 - v6537)
  t118 = (v6547 * v6539)
  t119 = (v6537 + v6549)
  t120 = (v6555 - v6562)
  t121 = (v6578 + v6570)
  t122 = (v6549 + v6588)
  t123 = (v6539 - v6592)
  t124 = (v6608 - v6562)
  t125 = (v6610 - v6588)
  t126 = (v6588 + v6562)
  t127 = (v6636 | v6638)
  t128 = (v6665 * v6647)
  t129 = (v6618 - v6667)
  t130 = (v6600 - v6667)
  t131 = (v6626 + v6667)
  t132 = (v6679 - v6699)
  t133 = (v6687 + v6699)
  t134 = (v6769 * v6771)
  t135 = (v6798 * v6796)
  t136 = (v6800 + v6773)
  t137 = (v6792 * v6767)
  t138 = (v6816 * v6771)
  t139 = (v6818 + v6812)
  t140 = (v6822 * v6634)
  t141 = (v6804 + v6830)
  t142 = (v6812 - v6830)
  t143 = (v6852 * v6771)
  t144 = (v6771 * v6796)
  t145 = (v6854 + v6862)
  t146 = (v6864 + v6844)
  t147 = (v6858 + v6844)
  t148 = (v6836 + v6888)
  t149 = (v6880 - v6888)
  t150 = (v6929 | v6834)
  t151 = (v6954 * v6947)
  t152 = (v6960 + v6956)
  t153 = (v6983 - v6981)
  t154 = (v6962 * v6862)
  t155 = (v7083 | v4731)
  t156 = concat(0x0, ((v7090 == 0) ? 0x1 : 0x0))
  t157 = zext<?>(v7151)
  t158 = (v7202 * v6981)
  t159 = (v7313 * v7315)
  t160 = (v7321 + v7317)
  t161 = (v7317 - v7333)
  t162 = (v7356 + v7348)
  t163 = (v7389 + v7381)
  t164 = (v7421 | v7152)
  t165 = (v7473 * v7315)
  t166 = (v7315 * v7465)
  t167 = (v7502 - v7483)
  t168 = (v7479 + v7512)
  t169 = (v7465 - v7527)
  t170 = (v7563 * v7535)
  t171 = (v7556 - v7483)
  t172 = (v7580 - v7512)
  t173 = (v7588 - v7565)
  t174 = (v7604 + v7596)
  t175 = (v7614 - v7194)
  t176 = (v7616 - v7624)
  t177 = (v7634 + v7626)
  t178 = (v7636 * v7644)
  t179 = (v7660 - v7646)
  t180 = (v7676 + v7668)
  t181 = (v7381 - v7399)
  t182 = (v7694 + v7686)
  t183 = (v7696 * v7644)
  t184 = (v7686 - v7704)
  t185 = (v7727 + v7719)
  t186 = (v7719 - v7739)
  t187 = (v7751 + v7743)
  t188 = (v7765 - v7565)
  t189 = (v7767 - v7761)
  t190 = (v7830 | v7644)
  t191 = (v8036 - v8044)
  t192 = (v8054 * v8017)
  t193 = (v8062 + v8046)
  t194 = (v8085 + v7483)
  t195 = (v8087 + v7565)
  t196 = (v8095 + v7761)
  t197 = (v8138 + v7646)
  t198 = (v8154 + v8146)
  t199 = (v7475 + v2986)
  t200 = (v8183 + v7333)
  t201 = (v8199 + v7399)
  t202 = (v8207 + v7704)
  t203 = (v8215 + v7739)
  t204 = (v8239 + v8231)
  t205 = (v8241 + v6516)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v2805)
  t291 = extract<55:48>(v2805)
  t292 = extract<47:40>(v2805)
  t293 = extract<39:32>(v2805)
  t294 = extract<31:24>(v2805)
  t295 = extract<23:16>(v2805)
  t296 = extract<15:8>(v2805)
  t297 = extract<63:56>(v2818)
  t298 = extract<55:48>(v2818)
  t299 = extract<47:40>(v2818)
  t300 = extract<39:32>(v2818)
  t301 = extract<31:24>(v2818)
  t302 = extract<23:16>(v2818)
  t303 = extract<15:8>(v2818)
  t304 = extract<63:56>(v2973)
  t305 = extract<55:48>(v2973)
  t306 = extract<47:40>(v2973)
  t307 = extract<39:32>(v2973)
  t308 = extract<31:24>(v2973)
  t309 = extract<23:16>(v2973)
  t310 = extract<15:8>(v2973)
  t311 = extract<63:56>(v2999)
  t312 = extract<55:48>(v2999)
  t313 = extract<47:40>(v2999)
  t314 = extract<39:32>(v2999)
  t315 = extract<31:24>(v2999)
  t316 = extract<23:16>(v2999)
  t317 = extract<15:8>(v2999)
  t318 = extract<63:56>(v3025)
  t319 = extract<55:48>(v3025)
  t320 = extract<47:40>(v3025)
  t321 = extract<39:32>(v3025)
  t322 = extract<31:24>(v3025)
  t323 = extract<23:16>(v3025)
  t324 = extract<15:8>(v3025)
  t325 = extract<63:56>(v3038)
  t326 = extract<55:48>(v3038)
  t327 = extract<47:40>(v3038)
  t328 = extract<39:32>(v3038)
  t329 = extract<31:24>(v3038)
  t330 = extract<23:16>(v3038)
  t331 = extract<15:8>(v3038)
  t332 = extract<63:56>(v3064)
  t333 = extract<55:48>(v3064)
  t334 = extract<47:40>(v3064)
  t335 = extract<39:32>(v3064)
  t336 = extract<31:24>(v3064)
  t337 = extract<23:16>(v3064)
  t338 = extract<15:8>(v3064)
  t339 = extract<63:56>(v3077)
  t340 = extract<55:48>(v3077)
  t341 = extract<47:40>(v3077)
  t342 = extract<39:32>(v3077)
  t343 = extract<31:24>(v3077)
  t344 = extract<23:16>(v3077)
  t345 = extract<15:8>(v3077)
  t346 = extract<31:0>(v4455)
  t347 = extract<31:0>(v4533)
  t348 = extract<31:0>(v4607)
  t349 = extract<63:56>(v4731)
  t350 = extract<55:48>(v4731)
  t351 = extract<47:40>(v4731)
  t352 = extract<39:32>(v4731)
  t353 = extract<31:24>(v4731)
  t354 = extract<23:16>(v4731)
  t355 = extract<15:8>(v4731)
  t356 = extract<31:0>(v4768)
  t357 = extract<63:56>(v4823)
  t358 = extract<55:48>(v4823)
  t359 = extract<47:40>(v4823)
  t360 = extract<39:32>(v4823)
  t361 = extract<31:24>(v4823)
  t362 = extract<23:16>(v4823)
  t363 = extract<15:8>(v4823)
  t364 = (extract<31:0>(v4843) & extract<31:0>(v4749))
  t365 = extract<63:56>(v4853)
  t366 = extract<55:48>(v4853)
  t367 = extract<47:40>(v4853)
  t368 = extract<39:32>(v4853)
  t369 = extract<31:24>(v4845)
  t370 = extract<23:16>(v4845)
  t371 = extract<15:8>(v4845)
  t372 = extract<31:0>(v5460)
  t373 = extract<31:0>(v5549)
  t374 = extract<31:0>(v5623)
  t375 = extract<31:0>(v5748)
  t376 = (v5807 - v5814)
  t377 = extract<31:0>(v5850)
  t378 = (((v5721 == 1) ? 0x1 : 0x0) & 0x1)
  t379 = zext<?>(v5878)
  t380 = (extract<31:0>(v5833) & v5879)
  t381 = extract<63:56>(v5883)
  t382 = extract<55:48>(v5883)
  t383 = extract<47:40>(v5883)
  t384 = extract<39:32>(v5883)
  t385 = extract<31:24>(v5882)
  t386 = extract<23:16>(v5882)
  t387 = extract<15:8>(v5882)
  t388 = extract<63:56>(v5912)
  t389 = extract<55:48>(v5912)
  t390 = extract<47:40>(v5912)
  t391 = extract<39:32>(v5912)
  t392 = extract<31:24>(v5912)
  t393 = extract<23:16>(v5912)
  t394 = extract<15:8>(v5912)
  t395 = extract<63:56>(v5519)
  t396 = extract<55:48>(v5519)
  t397 = extract<47:40>(v5519)
  t398 = extract<39:32>(v5519)
  t399 = extract<31:24>(v5519)
  t400 = extract<23:16>(v5519)
  t401 = extract<15:8>(v5519)
  t402 = extract<63:56>(v5712)
  t403 = extract<55:48>(v5712)
  t404 = extract<47:40>(v5712)
  t405 = extract<39:32>(v5712)
  t406 = extract<31:24>(v5712)
  t407 = extract<23:16>(v5712)
  t408 = extract<15:8>(v5712)
  t409 = extract<63:56>(v6516)
  t410 = extract<55:48>(v6516)
  t411 = extract<47:40>(v6516)
  t412 = extract<39:32>(v6516)
  t413 = extract<31:24>(v6516)
  t414 = extract<23:16>(v6516)
  t415 = extract<15:8>(v6516)
  t416 = extract<63:56>(v6647)
  t417 = extract<55:48>(v6647)
  t418 = extract<47:40>(v6647)
  t419 = extract<39:32>(v6647)
  t420 = extract<31:24>(v6647)
  t421 = extract<23:16>(v6647)
  t422 = extract<15:8>(v6647)
  t423 = extract<63:56>(v6723)
  t424 = extract<55:48>(v6723)
  t425 = extract<47:40>(v6723)
  t426 = extract<39:32>(v6723)
  t427 = extract<31:24>(v6723)
  t428 = extract<23:16>(v6723)
  t429 = extract<15:8>(v6723)
  t430 = extract<63:56>(v6912)
  t431 = extract<55:48>(v6912)
  t432 = extract<47:40>(v6912)
  t433 = extract<39:32>(v6912)
  t434 = extract<31:24>(v6912)
  t435 = extract<23:16>(v6912)
  t436 = extract<15:8>(v6912)
  t437 = extract<63:56>(v7013)
  t438 = extract<55:48>(v7013)
  t439 = extract<47:40>(v7013)
  t440 = extract<39:32>(v7013)
  t441 = extract<31:24>(v7013)
  t442 = extract<23:16>(v7013)
  t443 = extract<15:8>(v7013)
  t444 = extract<63:56>(v7024)
  t445 = extract<55:48>(v7024)
  t446 = extract<47:40>(v7024)
  t447 = extract<39:32>(v7024)
  t448 = extract<31:24>(v7024)
  t449 = extract<23:16>(v7024)
  t450 = extract<15:8>(v7024)
  t451 = (extract<31:0>(v7149) & 0x1)
  t452 = extract<63:56>(v7273)
  t453 = extract<55:48>(v7273)
  t454 = extract<47:40>(v7273)
  t455 = extract<39:32>(v7273)
  t456 = extract<31:24>(v7273)
  t457 = extract<23:16>(v7273)
  t458 = extract<15:8>(v7273)
  t459 = extract<63:56>(v7333)
  t460 = extract<55:48>(v7333)
  t461 = extract<47:40>(v7333)
  t462 = extract<39:32>(v7333)
  t463 = extract<31:24>(v7333)
  t464 = extract<23:16>(v7333)
  t465 = extract<15:8>(v7333)
  t466 = extract<63:56>(v7399)
  t467 = extract<55:48>(v7399)
  t468 = extract<47:40>(v7399)
  t469 = extract<39:32>(v7399)
  t470 = extract<31:24>(v7399)
  t471 = extract<23:16>(v7399)
  t472 = extract<15:8>(v7399)
  t473 = extract<63:56>(v7483)
  t474 = extract<55:48>(v7483)
  t475 = extract<47:40>(v7483)
  t476 = extract<39:32>(v7483)
  t477 = extract<31:24>(v7483)
  t478 = extract<23:16>(v7483)
  t479 = extract<15:8>(v7483)
  t480 = extract<63:56>(v7512)
  t481 = extract<55:48>(v7512)
  t482 = extract<47:40>(v7512)
  t483 = extract<39:32>(v7512)
  t484 = extract<31:24>(v7512)
  t485 = extract<23:16>(v7512)
  t486 = extract<15:8>(v7512)
  t487 = extract<63:56>(v7535)
  t488 = extract<55:48>(v7535)
  t489 = extract<47:40>(v7535)
  t490 = extract<39:32>(v7535)
  t491 = extract<31:24>(v7535)
  t492 = extract<23:16>(v7535)
  t493 = extract<15:8>(v7535)
  t494 = extract<63:56>(v7565)
  t495 = extract<55:48>(v7565)
  t496 = extract<47:40>(v7565)
  t497 = extract<39:32>(v7565)
  t498 = extract<31:24>(v7565)
  t499 = extract<23:16>(v7565)
  t500 = extract<15:8>(v7565)
  t501 = extract<63:56>(v7704)
  t502 = extract<55:48>(v7704)
  t503 = extract<47:40>(v7704)
  t504 = extract<39:32>(v7704)
  t505 = extract<31:24>(v7704)
  t506 = extract<23:16>(v7704)
  t507 = extract<15:8>(v7704)
  t508 = extract<63:56>(v8066)
  t509 = extract<55:48>(v8066)
  t510 = extract<47:40>(v8066)
  t511 = extract<39:32>(v8066)
  t512 = extract<31:24>(v8066)
  t513 = extract<23:16>(v8066)
  t514 = extract<15:8>(v8066)
  t515 = extract<63:56>(v8111)
  t516 = extract<55:48>(v8111)
  t517 = extract<47:40>(v8111)
  t518 = extract<39:32>(v8111)
  t519 = extract<31:24>(v8111)
  t520 = extract<23:16>(v8111)
  t521 = extract<15:8>(v8111)
  t522 = extract<63:56>(v8164)
  t523 = extract<55:48>(v8164)
  t524 = extract<47:40>(v8164)
  t525 = extract<39:32>(v8164)
  t526 = extract<31:24>(v8164)
  t527 = extract<23:16>(v8164)
  t528 = extract<15:8>(v8164)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140198ecd: mov rax, qword ptr [r12]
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

    // 0x141316c63: imul rcx, rdx
    rcx = v3193;

    // 0x141316c88: imul rcx, rdx
    rcx = v3231;

    // 0x141316c90: mov r9, rsi
    r9 = v2910;

    // 0x141316cb0: imul rbx, rdx
    rbx = v3275;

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

    // 0x141316e81: imul rdi, rsi
    rdi = v3794;

    // 0x141316e85: mov rcx, rsi
    rcx = v3772;

    // 0x141316e9f: mov r11, qword ptr [rbp - 0x98]
    r11 = v2831;

    // 0x141316ea9: add r8, r12
    r8 = v3864;

    // 0x141316eb2: mov r9, qword ptr [rbp - 0x30]
    r9 = v3125;

    // 0x141316eb6: imul rax, r9
    rax = v3854;

    // 0x141316ed7: mov r13, r10
    r13 = v2833;

    // 0x141316eea: imul rdi, r14
    rdi = v3940;

    // 0x141316ef1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2986;

    // 0x141316f1e: imul rdx, r9
    rdx = v3980;

    // 0x141316f40: mov r10, qword ptr [rbp - 0x70]
    r10 = v3153;

    // 0x141316f54: imul rdx, r9
    rdx = v4060;

    // 0x141316f8d: imul rdx, r9
    rdx = v4117;

    // 0x141316fbf: imul rax, rcx
    rax = v4172;

    // 0x14131700c: mov rdi, r9
    rdi = v3896;

    // 0x14131700f: imul rsi, r9
    rsi = v4211;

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

    // 0x141317182: imul rsi, rcx
    rsi = v4685;

    // 0x141317186: imul r12, rcx
    r12 = v4373;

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

    // 0x1413174c2: imul r12, rdx
    r12 = v5691;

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

    // 0x141317554: movzx eax, bl
    rax = t97;

    // 0x141317557: and r8d, eax
    r8 = t98;

    // 0x14131755e: xor r10, rsi
    r10 = t99;

    // 0x141317561: imul r10, r11
    r10 = t100;

    // 0x141317565: xor r10, rdi
    r10 = t101;

    // 0x14131756f: mov rax, r10
    rax = v5912;

    // 0x141317572: mov r15, r13
    r15 = v5519;

    // 0x14131757c: sub rax, r13
    rax = t102;

    // 0x14131757f: sub rax, r12
    rax = t103;

    // 0x141317582: mov r14, r12
    r14 = v5712;

    // 0x141317596: add r13, rax
    r13 = t104;

    // 0x1413175a3: mov r10, qword ptr [rbp - 0x78]
    r10 = v3012;

    // 0x1413175a7: mov rdi, r10
    rdi = v5986;

    // 0x1413175aa: xor rdi, rsi
    rdi = v5984;

    // 0x1413175b1: mov rdx, rdi
    rdx = v5997;

    // 0x1413175b8: mov r8, qword ptr [rbp - 0x40]
    r8 = v3928;

    // 0x1413175c3: mov r9, rdi
    r9 = v5997;

    // 0x1413175dd: mov rbx, r10
    rbx = v5986;

    // 0x1413175e0: xor rbx, rdi
    rbx = v6056;

    // 0x1413175e7: mov rdx, rbx
    rdx = v6067;

    // 0x1413175ee: mov r12, rbx
    r12 = v6067;

    // 0x141317606: imul r13, qword ptr [rbp - 0x48]
    r13 = t105;

    // 0x14131760e: mov r11, qword ptr [rbp - 0x30]
    r11 = v3125;

    // 0x141317615: lea rsi, [r14 + r13]
    rsi = t106;

    // 0x141317619: add rsi, r15
    rsi = t107;

    // 0x141317626: sub rdi, rsi
    rdi = t108;

    // 0x141317630: imul rdi, rcx
    rdi = v6142;

    // 0x141317653: mov rdx, r10
    rdx = v5986;

    // 0x141317656: xor rdx, r8
    rdx = v6193;

    // 0x14131765d: mov r9, rdx
    r9 = v6204;

    // 0x141317664: mov r15, rdx
    r15 = v6204;

    // 0x14131769d: mov rdx, r10
    rdx = v5986;

    // 0x1413176a0: xor rdx, r14
    rdx = v6281;

    // 0x1413176a7: mov r8, rdx
    r8 = v6292;

    // 0x1413176ae: mov r15, rdx
    r15 = v6292;

    // 0x1413176ed: xor r10, r8
    r10 = v6371;

    // 0x1413176f4: mov rdx, r10
    rdx = v6380;

    // 0x1413176fb: mov rbx, r10
    rbx = v6380;

    // 0x141317719: mov rax, rbx
    rax = v6424;

    // 0x14131771c: sub rax, qword ptr [rbp - 0xf0]
    rax = t109;

    // 0x141317723: sub rax, qword ptr [rbp - 0x88]
    rax = t110;

    // 0x14131772a: sub rax, r13
    rax = t111;

    // 0x14131772d: sub rax, rdi
    rax = t112;

    // 0x14131773a: add rcx, rax
    rcx = t113;

    // 0x14131773d: add rsi, qword ptr [rbp - 0xe8]
    rsi = t114;

    // 0x141317744: add rsi, rdi
    rsi = t115;

    // 0x141317751: add rbx, rsi
    rbx = t116;

    // 0x141317758: add rbx, rcx
    rbx = v6504;

    // 0x141317762: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2805;

    // 0x141317769: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3038;

    // 0x14131776d: sub rdx, rsi
    rdx = t117;

    // 0x141317770: mov rax, qword ptr [rbp - 0x20]
    rax = v4853;

    // 0x141317774: imul rax, rdx
    rax = t118;

    // 0x141317786: add rsi, rax
    rsi = t119;

    // 0x141317789: sub rcx, rsi
    rcx = t120;

    // 0x141317796: add r8, rcx
    r8 = t121;

    // 0x141317799: imul r8, qword ptr [rbp - 0x18]
    r8 = v6580;

    // 0x14131779e: add rax, r8
    rax = t122;

    // 0x1413177a1: sub rdx, rax
    rdx = t123;

    // 0x1413177a4: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3025;

    // 0x1413177ab: sub rcx, rsi
    rcx = t124;

    // 0x1413177ae: sub rcx, r8
    rcx = t125;

    // 0x1413177b1: add r8, rsi
    r8 = t126;

    // 0x1413177b4: mov r11, qword ptr [rbp - 0x48]
    r11 = v5883;

    // 0x1413177b8: mov rsi, r11
    rsi = v6634;

    // 0x1413177bb: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5699;

    // 0x1413177bf: or rsi, rdi
    rsi = t127;

    // 0x1413177c2: or rsi, qword ptr [rbp - 0x70]
    rsi = v6640;

    // 0x1413177ca: mov rax, rdx
    rax = v6600;

    // 0x1413177cd: imul rax, rsi
    rax = t128;

    // 0x1413177d1: sub rcx, rax
    rcx = t129;

    // 0x1413177d4: sub rdx, rax
    rdx = t130;

    // 0x1413177d7: add r8, rax
    r8 = t131;

    // 0x1413177da: mov rax, rcx
    rax = v6671;

    // 0x1413177dd: mov r9, qword ptr [rbp - 0x28]
    r9 = v6150;

    // 0x1413177e1: imul rax, r9
    rax = v6695;

    // 0x1413177e5: sub rdx, rax
    rdx = t132;

    // 0x1413177e8: add r8, rax
    r8 = t133;

    // 0x1413177ef: add r8, rdx
    r8 = v6711;

    // 0x1413177f2: mov rax, rdi
    rax = v6638;

    // 0x1413177f5: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2861;

    // 0x1413177fc: or rax, r13
    rax = v6731;

    // 0x1413177ff: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5301;

    // 0x141317809: mov rax, qword ptr [rbp - 0x38]
    rax = v5091;

    // 0x141317814: or rax, rcx
    rax = v6753;

    // 0x141317825: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2818;

    // 0x14131782c: imul rdi, r10
    rdi = t134;

    // 0x141317830: mov rcx, rax
    rcx = v6760;

    // 0x141317833: mov r14, rax
    r14 = v6760;

    // 0x14131783a: imul rcx, r10
    rcx = v6771;

    // 0x141317848: mov rax, rcx
    rax = v6792;

    // 0x14131784b: imul rax, rdx
    rax = t135;

    // 0x14131784f: add rax, rdi
    rax = t136;

    // 0x141317852: imul rcx, rsi
    rcx = t137;

    // 0x141317860: imul rsi, r10
    rsi = t138;

    // 0x141317864: add rsi, rcx
    rsi = t139;

    // 0x141317867: imul rsi, r11
    rsi = t140;

    // 0x14131786b: mov r12, r11
    r12 = v6634;

    // 0x14131786e: add rax, rsi
    rax = t141;

    // 0x141317871: sub rcx, rsi
    rcx = t142;

    // 0x141317878: imul rsi, r10
    rsi = t143;

    // 0x14131787c: imul r10, rdx
    r10 = t144;

    // 0x141317880: mov r11, qword ptr [rbp - 0x50]
    r11 = v2973;

    // 0x141317884: add rsi, r11
    rsi = t145;

    // 0x141317887: add rsi, rcx
    rsi = t146;

    // 0x14131788a: add r10, rcx
    r10 = t147;

    // 0x14131788d: imul rsi, r9
    rsi = v6872;

    // 0x141317891: add rax, rsi
    rax = t148;

    // 0x141317894: sub r10, rsi
    r10 = t149;

    // 0x14131789b: add r10, rax
    r10 = v6892;

    // 0x14131789e: mov rax, r14
    rax = v6779;

    // 0x1413178a4: or rax, r15
    rax = v6922;

    // 0x1413178ae: or rax, r12
    rax = t150;

    // 0x1413178bb: imul rcx, rax
    rcx = t151;

    // 0x1413178c9: add rax, rcx
    rax = t152;

    // 0x1413178d8: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3064;

    // 0x1413178df: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2999;

    // 0x1413178e3: sub rdx, r14
    rdx = t153;

    // 0x1413178ec: or rcx, r15
    rcx = v6364;

    // 0x1413178f3: imul rax, r11
    rax = t154;

    // 0x1413178fa: add rcx, r14
    rcx = v6981;

    // 0x14131790a: mov r11, qword ptr [rbp - 0x78]
    r11 = v3012;

    // 0x14131791b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3662;

    // 0x14131792f: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4823;

    // 0x141317936: or rsi, qword ptr [rbp - 0x128]
    rsi = t155;

    // 0x14131793d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2673;

    // 0x14131795d: setne r12b
    r12 = t156;

    // 0x141317961: and r12d, edx
    r12 = t157;

    // 0x141317964: or rdi, r13
    rdi = v6733;

    // 0x141317967: mov rax, qword ptr [rbp - 0x98]
    rax = v4487;

    // 0x14131796e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5395;

    // 0x141317985: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5364;

    // 0x14131798d: add r9, rax
    r9 = v7166;

    // 0x14131799a: mov r13, r14
    r13 = v6981;

    // 0x14131799d: imul rax, r14
    rax = t158;

    // 0x1413179a1: mov r8, r11
    r8 = v7041;

    // 0x1413179ae: sub r13, rcx
    r13 = v7204;

    // 0x1413179b1: or rdi, rsi
    rdi = v7188;

    // 0x1413179bf: sub rax, rcx
    rax = v7206;

    // 0x1413179c2: sub rax, rdi
    rax = v7255;

    // 0x1413179c5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5699;

    // 0x1413179c9: imul rax, rcx
    rax = v7263;

    // 0x1413179e1: imul rax, rcx
    rax = v7290;

    // 0x1413179f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4853;

    // 0x1413179f7: imul rax, rdi
    rax = t159;

    // 0x141317a05: add r10, rax
    r10 = t160;

    // 0x141317a08: mov r11, qword ptr [rbp - 0x18]
    r11 = v5036;

    // 0x141317a0c: imul r10, r11
    r10 = v7323;

    // 0x141317a17: sub rax, r10
    rax = t161;

    // 0x141317a24: add r10, rax
    r10 = t162;

    // 0x141317a32: sub rax, r10
    rax = v7348;

    // 0x141317a3f: add r10, rax
    r10 = t163;

    // 0x141317a42: imul r10, rcx
    r10 = v7391;

    // 0x141317a4a: or rcx, r11
    rcx = v7271;

    // 0x141317a4d: or rcx, rsi
    rcx = v7414;

    // 0x141317a50: or rcx, r12
    rcx = t164;

    // 0x141317a61: mov r8, rcx
    r8 = v7435;

    // 0x141317a68: add r8, qword ptr [rbp - 0xc0]
    r8 = v7043;

    // 0x141317a7d: mov r10, qword ptr [rbp - 0x80]
    r10 = v3092;

    // 0x141317a81: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3077;

    // 0x141317a85: sub rbx, r10
    rbx = v7463;

    // 0x141317a92: imul r12, rdi
    r12 = t165;

    // 0x141317a96: imul rdi, rbx
    rdi = t166;

    // 0x141317a9a: add r10, rdi
    r10 = v7479;

    // 0x141317aa1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2973;

    // 0x141317aa5: sub rsi, r10
    rsi = t167;

    // 0x141317aa8: imul rsi, r11
    rsi = v7504;

    // 0x141317ab0: add rdi, rsi
    rdi = t168;

    // 0x141317ab3: sub rbx, rdi
    rbx = t169;

    // 0x141317ac8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6647;

    // 0x141317acc: imul rdi, rbx
    rdi = t170;

    // 0x141317ad4: sub r11, r10
    r11 = t171;

    // 0x141317ad7: sub r11, rsi
    r11 = t172;

    // 0x141317ada: sub r11, rdi
    r11 = t173;

    // 0x141317ae7: add rbx, r11
    rbx = t174;

    // 0x141317aea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5912;

    // 0x141317af1: sub rsi, r9
    rsi = t175;

    // 0x141317af4: mov r10, qword ptr [rbp - 0x60]
    r10 = v7298;

    // 0x141317af8: sub rsi, r10
    rsi = t176;

    // 0x141317b05: add r15, rsi
    r15 = t177;

    // 0x141317b08: mov r11, qword ptr [rbp - 0x48]
    r11 = v5883;

    // 0x141317b0c: imul r15, r11
    r15 = t178;

    // 0x141317b10: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6424;

    // 0x141317b1d: sub rdi, r15
    rdi = t179;

    // 0x141317b2a: add r10, rdi
    r10 = t180;

    // 0x141317b2d: sub rax, qword ptr [rbp - 0x30]
    rax = t181;

    // 0x141317b3b: add rdi, rax
    rdi = t182;

    // 0x141317b3e: imul rdi, r11
    rdi = t183;

    // 0x141317b46: sub rax, rdi
    rax = t184;

    // 0x141317b53: add r14, rax
    r14 = t185;

    // 0x141317b56: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6150;

    // 0x141317b5a: imul r14, rsi
    r14 = v7729;

    // 0x141317b5e: sub rax, r14
    rax = t186;

    // 0x141317b6b: add rdi, rax
    rdi = t187;

    // 0x141317b6e: imul rbx, rsi
    rbx = v7606;

    // 0x141317b72: mov rax, qword ptr [rbp - 0x58]
    rax = v7535;

    // 0x141317b76: sub rax, qword ptr [rbp - 0x10]
    rax = t188;

    // 0x141317b7a: sub rax, rbx
    rax = t189;

    // 0x141317b7d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6364;

    // 0x141317b9c: or rsi, qword ptr [rbp - 0x28]
    rsi = v6150;

    // 0x141317baa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3012;

    // 0x141317bb6: add rax, rcx
    rax = v7457;

    // 0x141317bb9: add rdx, rcx
    rdx = v7457;

    // 0x141317bc0: add r8, rax
    r8 = v7865;

    // 0x141317bc3: sub rdx, rax
    rdx = v7857;

    // 0x141317bca: add rdx, r8
    rdx = v7869;

    // 0x141317bcd: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2673;

    // 0x141317be9: mov rax, qword ptr [rbp - 0x140]
    rax = v3051;

    // 0x141317bf4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6760;

    // 0x141317c06: mov r8, rdi
    r8 = v7922;

    // 0x141317c0d: add r8, rcx
    r8 = v7916;

    // 0x141317c30: add rcx, rdi
    rcx = v7944;

    // 0x141317c33: add rax, rdi
    rax = v7944;

    // 0x141317c3a: add r8, rcx
    r8 = v7974;

    // 0x141317c3d: sub rax, rcx
    rax = v7966;

    // 0x141317c44: add rax, r8
    rax = v7978;

    // 0x141317c4e: or rsi, r11
    rsi = t190;

    // 0x141317c51: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7240;

    // 0x141317c58: mov rax, qword ptr [rbp - 0xc8]
    rax = v7212;

    // 0x141317c5f: add rax, rdx
    rax = v8024;

    // 0x141317c62: sub r13, rdx
    r13 = v7225;

    // 0x141317c65: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7273;

    // 0x141317c6c: add rax, rdx
    rax = v8044;

    // 0x141317c6f: sub r13, rdx
    r13 = t191;

    // 0x141317c72: imul r13, rsi
    r13 = t192;

    // 0x141317c76: add r13, rax
    r13 = t193;

    // 0x141317c80: mov rax, qword ptr [rbp - 0x50]
    rax = v7512;

    // 0x141317c84: add rax, qword ptr [rbp - 0x80]
    rax = t194;

    // 0x141317c88: add rax, qword ptr [rbp - 0x10]
    rax = t195;

    // 0x141317c8c: add rax, rbx
    rax = t196;

    // 0x141317c8f: add rax, qword ptr [rbp - 0x58]
    rax = v8103;

    // 0x141317ca5: add r9, r15
    r9 = t197;

    // 0x141317cb2: add rax, r9
    rax = t198;

    // 0x141317cb5: add rax, qword ptr [rbp - 0x20]
    rax = v8156;

    // 0x141317cc0: add r12, qword ptr [rbp - 0xe0]
    r12 = t199;

    // 0x141317cc7: add r12, qword ptr [rbp - 0xa8]
    r12 = t200;

    // 0x141317cce: add r12, qword ptr [rbp - 0xa0]
    r12 = v8191;

    // 0x141317cd5: add r12, qword ptr [rbp - 0x30]
    r12 = t201;

    // 0x141317cd9: add r12, qword ptr [rbp - 0x18]
    r12 = t202;

    // 0x141317cdd: add r12, r14
    r12 = t203;

    // 0x141317ce0: add r12, qword ptr [rbp - 0x40]
    r12 = v8223;

    // 0x141317cee: add rax, r12
    rax = t204;

    // 0x141317cf1: add rax, qword ptr [rbp - 0x88]
    rax = t205;

    // 0x141317cf8: mov r12, r10
    r12 = v7897;

    // 0x141317d02: pop rbp
    rbp = v2057;

    // 0x140412ed4: mov rsp, r12
    rsp = v8257;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6723;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6912;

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
    rsi = v7013;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7024;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7889;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7998;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8066;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8111;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140412ee4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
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
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x140487c0b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140198ede: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140198eef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141316aca: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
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
    *(uint8_t*)0x7fff001fed8f = t290;
    *(uint8_t*)0x7fff001fed8e = t291;
    *(uint8_t*)0x7fff001fed8d = t292;
    *(uint8_t*)0x7fff001fed8c = t293;
    *(uint8_t*)0x7fff001fed8b = t294;
    *(uint8_t*)0x7fff001fed8a = t295;
    *(uint8_t*)0x7fff001fed89 = t296;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141316af1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t297;
    *(uint8_t*)0x7fff001fed7e = t298;
    *(uint8_t*)0x7fff001fed7d = t299;
    *(uint8_t*)0x7fff001fed7c = t300;
    *(uint8_t*)0x7fff001fed7b = t301;
    *(uint8_t*)0x7fff001fed7a = t302;
    *(uint8_t*)0x7fff001fed79 = t303;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141316b21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb6462b7d0febe88d;

    // 0x141316b28: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2861;

    // 0x141316b3b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb6462b7d0febe88e;

    // 0x141316b45: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2891;

    // 0x141316b59: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x141316b87: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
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
    *(uint8_t*)0x7fff001fedd7 = t311;
    *(uint8_t*)0x7fff001fedd6 = t312;
    *(uint8_t*)0x7fff001fedd5 = t313;
    *(uint8_t*)0x7fff001fedd4 = t314;
    *(uint8_t*)0x7fff001fedd3 = t315;
    *(uint8_t*)0x7fff001fedd2 = t316;
    *(uint8_t*)0x7fff001fedd1 = t317;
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
    *(uint8_t*)0x7fff001fecff = t318;
    *(uint8_t*)0x7fff001fecfe = t319;
    *(uint8_t*)0x7fff001fecfd = t320;
    *(uint8_t*)0x7fff001fecfc = t321;
    *(uint8_t*)0x7fff001fecfb = t322;
    *(uint8_t*)0x7fff001fecfa = t323;
    *(uint8_t*)0x7fff001fecf9 = t324;
    *(uint64_t*)0x7fff001fecf8 = v3025;

    // 0x141316bc9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fed6f = t332;
    *(uint8_t*)0x7fff001fed6e = t333;
    *(uint8_t*)0x7fff001fed6d = t334;
    *(uint8_t*)0x7fff001fed6c = t335;
    *(uint8_t*)0x7fff001fed6b = t336;
    *(uint8_t*)0x7fff001fed6a = t337;
    *(uint8_t*)0x7fff001fed69 = t338;
    *(uint64_t*)0x7fff001fed68 = v3064;

    // 0x141316bf3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t339;
    *(uint8_t*)0x7fff001fedde = t340;
    *(uint8_t*)0x7fff001feddd = t341;
    *(uint8_t*)0x7fff001feddc = t342;
    *(uint8_t*)0x7fff001feddb = t343;
    *(uint8_t*)0x7fff001fedda = t344;
    *(uint8_t*)0x7fff001fedd9 = t345;
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x141316c0f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5611634239680c9f;

    // 0x141316c25: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5611634239680ca0;

    // 0x141316c2e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3125;

    // 0x141316c35: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x141316c52: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3153;

    // 0x141316c67: mov dword ptr [rcx + rsi], r15d
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x4;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x400;

    // 0x141316c8c: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x60;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x4;
    *(uint64_t*)0x7fff001ff048 = v2951;

    // 0x141316cbe: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141316cee: mov dword ptr [rbx + r9], r15d
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x4;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x400;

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
    *(bytes<0>*)<sym> = 0x621c804f3ff130bb;

    // 0x141316e53: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x621c804f3ff130bc;

    // 0x141316e88: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3772;

    // 0x141316f2f: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x60;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x4;
    *(uint64_t*)0x7fff001ff020 = v4018;

    // 0x141316f6c: mov dword ptr [rdx + r8], eax
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x10;
    *(uint8_t*)0x7fff001ff040 = 0x22;
    *(uint32_t*)0x7fff001ff040 = 0x1022;

    // 0x141316f9e: mov dword ptr [rdx + r8], eax
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x2;
    *(uint32_t*)0x7fff001ff038 = 0x2;

    // 0x141317013: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x80;
    *(uint32_t*)0x7fff001ff028 = 0x80;

    // 0x1413170c3: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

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
    *(bytes<0>*)<sym> = t347;

    // 0x141317144: mov ecx, edx
    *(bytes<0>*)<sym> = t348;

    // 0x14131718a: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v4699;

    // 0x1413171a4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t349;
    *(uint8_t*)0x7fff001fed0e = t350;
    *(uint8_t*)0x7fff001fed0d = t351;
    *(uint8_t*)0x7fff001fed0c = t352;
    *(uint8_t*)0x7fff001fed0b = t353;
    *(uint8_t*)0x7fff001fed0a = t354;
    *(uint8_t*)0x7fff001fed09 = t355;
    *(uint64_t*)0x7fff001fed08 = v4731;

    // 0x1413171d3: mov ecx, edx
    *(bytes<0>*)<sym> = t356;

    // 0x1413171e2: mov word ptr [rcx + r8], ax
    *(uint8_t*)0x7fff001fed61 = 0x81;
    *(uint8_t*)0x7fff001fed60 = 0xae;
    *(uint16_t*)0x7fff001fed60 = 0x81ae;

    // 0x1413171fe: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t357;
    *(uint8_t*)0x7fff001fed16 = t358;
    *(uint8_t*)0x7fff001fed15 = t359;
    *(uint8_t*)0x7fff001fed14 = t360;
    *(uint8_t*)0x7fff001fed13 = t361;
    *(uint8_t*)0x7fff001fed12 = t362;
    *(uint8_t*)0x7fff001fed11 = t363;
    *(uint64_t*)0x7fff001fed10 = v4823;

    // 0x14131720d: and eax, r12d
    *(bytes<0>*)<sym> = t364;

    // 0x141317216: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t365;
    *(uint8_t*)0x7fff001fee16 = t366;
    *(uint8_t*)0x7fff001fee15 = t367;
    *(uint8_t*)0x7fff001fee14 = t368;
    *(uint8_t*)0x7fff001fee13 = t369;
    *(uint8_t*)0x7fff001fee12 = t370;
    *(uint8_t*)0x7fff001fee11 = t371;
    *(uint64_t*)0x7fff001fee10 = v4853;

    // 0x14131728a: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3928;

    // 0x141317294: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x96;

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
    *(bytes<0>*)<sym> = t372;

    // 0x141317446: mov ecx, edx
    *(bytes<0>*)<sym> = t373;

    // 0x141317488: mov ecx, edx
    *(bytes<0>*)<sym> = t374;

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
    *(bytes<0>*)<sym> = t375;

    // 0x141317509: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5725;

    // 0x141317526: cmp r15, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x14131754f: mov ecx, edx
    *(bytes<0>*)<sym> = t377;

    // 0x141317554: movzx eax, bl
    *(bytes<0>*)<sym> = t378;
    *(bytes<0>*)<sym> = t379;

    // 0x141317557: and r8d, eax
    *(bytes<0>*)<sym> = t380;

    // 0x14131755a: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t381;
    *(uint8_t*)0x7fff001fedee = t382;
    *(uint8_t*)0x7fff001feded = t383;
    *(uint8_t*)0x7fff001fedec = t384;
    *(uint8_t*)0x7fff001fedeb = t385;
    *(uint8_t*)0x7fff001fedea = t386;
    *(uint8_t*)0x7fff001fede9 = t387;
    *(uint64_t*)0x7fff001fede8 = v5883;

    // 0x141317568: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t388;
    *(uint8_t*)0x7fff001feda6 = t389;
    *(uint8_t*)0x7fff001feda5 = t390;
    *(uint8_t*)0x7fff001feda4 = t391;
    *(uint8_t*)0x7fff001feda3 = t392;
    *(uint8_t*)0x7fff001feda2 = t393;
    *(uint8_t*)0x7fff001feda1 = t394;
    *(uint64_t*)0x7fff001feda0 = v5912;

    // 0x141317575: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t395;
    *(uint8_t*)0x7fff001fed46 = t396;
    *(uint8_t*)0x7fff001fed45 = t397;
    *(uint8_t*)0x7fff001fed44 = t398;
    *(uint8_t*)0x7fff001fed43 = t399;
    *(uint8_t*)0x7fff001fed42 = t400;
    *(uint8_t*)0x7fff001fed41 = t401;
    *(uint64_t*)0x7fff001fed40 = v5519;

    // 0x141317585: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t402;
    *(uint8_t*)0x7fff001fedae = t403;
    *(uint8_t*)0x7fff001fedad = t404;
    *(uint8_t*)0x7fff001fedac = t405;
    *(uint8_t*)0x7fff001fedab = t406;
    *(uint8_t*)0x7fff001fedaa = t407;
    *(uint8_t*)0x7fff001feda9 = t408;
    *(uint64_t*)0x7fff001feda8 = v5712;

    // 0x14131762c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6150;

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
    *(uint64_t*)0x7fff001fed28 = v6424;

    // 0x14131775b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t409;
    *(uint8_t*)0x7fff001fedae = t410;
    *(uint8_t*)0x7fff001fedad = t411;
    *(uint8_t*)0x7fff001fedac = t412;
    *(uint8_t*)0x7fff001fedab = t413;
    *(uint8_t*)0x7fff001fedaa = t414;
    *(uint8_t*)0x7fff001feda9 = t415;
    *(uint64_t*)0x7fff001feda8 = v6516;

    // 0x1413177c6: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v6647;

    // 0x141317836: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6760;

    // 0x1413178a7: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6364;

    // 0x141317912: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7043;

    // 0x141317944: mov qword ptr [rsi], rbx
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v6516;

    // 0x141317947: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v6723;

    // 0x14131794b: mov qword ptr [rsi + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v6912;

    // 0x14131794f: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
    *(uint64_t*)0x7fff001feec8 = v7013;

    // 0x141317956: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v7024;

    // 0x141317961: and r12d, edx
    *(bytes<0>*)<sym> = t451;

    // 0x1413179a7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7212;

    // 0x1413179b8: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7240;

    // 0x1413179cd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t452;
    *(uint8_t*)0x7fff001fed7e = t453;
    *(uint8_t*)0x7fff001fed7d = t454;
    *(uint8_t*)0x7fff001fed7c = t455;
    *(uint8_t*)0x7fff001fed7b = t456;
    *(uint8_t*)0x7fff001fed7a = t457;
    *(uint8_t*)0x7fff001fed79 = t458;
    *(uint64_t*)0x7fff001fed78 = v7273;

    // 0x1413179e5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x5e;
    *(uint8_t*)0x7fff001fedd6 = 0x48;
    *(uint8_t*)0x7fff001fedd5 = 0xf2;
    *(uint8_t*)0x7fff001fedd4 = 0x59;
    *(uint8_t*)0x7fff001fedd3 = 0x6b;
    *(uint8_t*)0x7fff001fedd2 = 0xf6;
    *(uint8_t*)0x7fff001fedd1 = 0xcc;
    *(uint64_t*)0x7fff001fedd0 = v7298;

    // 0x141317a10: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t459;
    *(uint8_t*)0x7fff001fed8e = t460;
    *(uint8_t*)0x7fff001fed8d = t461;
    *(uint8_t*)0x7fff001fed8c = t462;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v7333;

    // 0x141317a2b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7366;

    // 0x141317a46: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t466;
    *(uint8_t*)0x7fff001fee06 = t467;
    *(uint8_t*)0x7fff001fee05 = t468;
    *(uint8_t*)0x7fff001fee04 = t469;
    *(uint8_t*)0x7fff001fee03 = t470;
    *(uint8_t*)0x7fff001fee02 = t471;
    *(uint8_t*)0x7fff001fee01 = t472;
    *(uint64_t*)0x7fff001fee00 = v7399;

    // 0x141317a9d: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v7483;

    // 0x141317aac: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t480;
    *(uint8_t*)0x7fff001fede6 = t481;
    *(uint8_t*)0x7fff001fede5 = t482;
    *(uint8_t*)0x7fff001fede4 = t483;
    *(uint8_t*)0x7fff001fede3 = t484;
    *(uint8_t*)0x7fff001fede2 = t485;
    *(uint8_t*)0x7fff001fede1 = t486;
    *(uint64_t*)0x7fff001fede0 = v7512;

    // 0x141317ab6: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t487;
    *(uint8_t*)0x7fff001fedde = t488;
    *(uint8_t*)0x7fff001feddd = t489;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint8_t*)0x7fff001feddb = t491;
    *(uint8_t*)0x7fff001fedda = t492;
    *(uint8_t*)0x7fff001fedd9 = t493;
    *(uint64_t*)0x7fff001fedd8 = v7535;

    // 0x141317ad0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t494;
    *(uint8_t*)0x7fff001fee26 = t495;
    *(uint8_t*)0x7fff001fee25 = t496;
    *(uint8_t*)0x7fff001fee24 = t497;
    *(uint8_t*)0x7fff001fee23 = t498;
    *(uint8_t*)0x7fff001fee22 = t499;
    *(uint8_t*)0x7fff001fee21 = t500;
    *(uint64_t*)0x7fff001fee20 = v7565;

    // 0x141317b42: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t501;
    *(uint8_t*)0x7fff001fee1e = t502;
    *(uint8_t*)0x7fff001fee1d = t503;
    *(uint8_t*)0x7fff001fee1c = t504;
    *(uint8_t*)0x7fff001fee1b = t505;
    *(uint8_t*)0x7fff001fee1a = t506;
    *(uint8_t*)0x7fff001fee19 = t507;
    *(uint64_t*)0x7fff001fee18 = v7704;

    // 0x141317b88: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7785;

    // 0x141317b90: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7800;

    // 0x141317b98: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7815;

    // 0x141317bd4: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7889;

    // 0x141317c47: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7998;

    // 0x141317c79: mov qword ptr [r10 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t508;
    *(uint8_t*)0x7fff001fef96 = t509;
    *(uint8_t*)0x7fff001fef95 = t510;
    *(uint8_t*)0x7fff001fef94 = t511;
    *(uint8_t*)0x7fff001fef93 = t512;
    *(uint8_t*)0x7fff001fef92 = t513;
    *(uint8_t*)0x7fff001fef91 = t514;
    *(uint64_t*)0x7fff001fef90 = v8066;

    // 0x141317c93: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
    *(uint64_t*)0x7fff001fefb0 = v8111;

    // 0x141317cb9: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t522;
    *(uint8_t*)0x7fff001fefde = t523;
    *(uint8_t*)0x7fff001fefdd = t524;
    *(uint8_t*)0x7fff001fefdc = t525;
    *(uint8_t*)0x7fff001fefdb = t526;
    *(uint8_t*)0x7fff001fefda = t527;
    *(uint8_t*)0x7fff001fefd9 = t528;
    *(uint64_t*)0x7fff001fefd8 = v8164;

    // 0x140412ed7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x140412edc;

    // 0x140412ee4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x140412ee8;

    // 0x1610: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
