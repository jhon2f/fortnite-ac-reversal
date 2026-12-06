# Devirtualized pseudocode — chain driver_140452fb5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140452fb5` |
| seed | `0xffa147523030fde9` |
| insns_emulated | `1200` |
| expected_insns | `1059` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1070 |
| raw mem_writes | 1422 |
| stmts after lifting | 2492 |
| constant-only writes before fold | 1453 |
| constant-only writes after fold  | 1453 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 831 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2915 - v3090)
    t2 = (v3274 * v3144)
    t3 = (v3287 + v3266)
    t4 = (v3299 * v3144)
    t5 = (v3301 + v3090)
    t6 = (v3890 ^ v3886)
    t7 = (v3892 * v3886)
    t8 = (v3903 >> 0x3c)
    t9 = (v3912 >> 0x20)
   t10 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t11 = (v3921 ^ v3899)
   t12 = (v3940 * v3886)
   t13 = (v3953 ^ v3951)
   t14 = (v3955 * v3951)
   t15 = (v3966 >> 0x3c)
   t16 = (v3975 >> 0x20)
   t17 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t18 = (v3313 ^ v3991)
   t19 = (v3993 * v3991)
   t20 = (v4004 >> 0x3c)
   t21 = (v4024 >> 0x20)
   t22 = (v4026 >> (zext<64>(extract<7:0>(v4006)) & 0x3f))
   t23 = (v4040 ^ v3962)
   t24 = (v4042 * v3951)
   t25 = (v4033 ^ v4000)
   t26 = (v4053 * v3991)
   t27 = (v4049 ^ v3947)
   t28 = (v4082 + v4064)
   t29 = (v4060 ^ v3947)
   t30 = (v4099 ^ v4092)
   t31 = concat(0x0, ((v4113 == 0) ? 0x1 : 0x0))
   t32 = (v4130 ^ v4128)
   t33 = (v4143 * v4128)
   t34 = (v4154 >> 0x3c)
   t35 = (v4163 >> 0x20)
   t36 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t37 = (v4172 ^ v4150)
   t38 = (v4179 * v4128)
   t39 = (v4186 ^ v3947)
   t40 = (v4197 ^ v4190)
   t41 = concat(0x0, ((v4211 == 0) ? 0x1 : 0x0))
   t42 = (v4206 | v4108)
   t43 = concat(0x0, ((v4238 == 1) ? 0x1 : 0x0))
   t44 = (v3888 ^ v4242)
   t45 = (v4244 * v4242)
   t46 = (v4255 >> 0x3c)
   t47 = (v4264 >> 0x20)
   t48 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t49 = (v4273 ^ v4251)
   t50 = (v4293 * v4242)
   t51 = (v4300 ^ v3947)
   t52 = concat(0x0, ((v4326 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v4326 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4345)
   t55 = (v4084 * v4353)
   t56 = (v4668 - v4627)
   t57 = (v4795 - v4787)
   t58 = (v4805 + v4797)
   t59 = (v5051 - v4819)
   t60 = (v5276 - v4819)
   t61 = (v5334 + v5286)
   t62 = (v5588 - v5580)
   t63 = (v5705 - v4819)
   t64 = (v5739 + v5731)
   t65 = (v5580 + v2792)
   t66 = (v5757 + v5769)
   t67 = (v5822 & v3146)
   t68 = (v5837 - v5830)
   t69 = (v5847 * v5849)
   t70 = (v5830 + v5851)
   t71 = (v5865 - v5855)
   t72 = (v5880 + v5872)
   t73 = (v5839 - v5896)
   t74 = (v5920 - v5855)
   t75 = -(v5855)
   t76 = (v6097 * v5849)
   t77 = (v6105 - v6103)
   t78 = (v6089 - v6119)
   t79 = (v6148 - v6103)
   t80 = (v6150 + v6139)
   t81 = (v6204 + v6196)
   t82 = (v6216 - v6103)
   t83 = (v6280 + v6272)
   t84 = concat(extract<63:8>(v6264), 0x1)
   t85 = concat(extract<63:8>(v6305), 0x1)
   t86 = (v6521 * v6523)
   t87 = (v6525 - v6504)
   t88 = (v6529 * v5849)
   t89 = (v6539 + v6504)
   t90 = (v6572 - v6543)
   t91 = (v6564 + v6574)
   t92 = (v6596 * v6523)
   t93 = (v6523 - v6543)
   t94 = (v6598 - v6543)
   t95 = (v6679 | v4115)
   t96 = (v6688 | v6681)
   t97 = (v6748 * v6750)
   t98 = (v6728 * v6750)
   t99 = (v6786 >> 0x21)
  t100 = (v6795 * v6750)
  t101 = (v6803 - v6788)
  t102 = (v6813 * v6537)
  t103 = (v6788 + v6817)
  t104 = (v6797 - v6821)
  t105 = (v6805 - v6841)
  t106 = (v6872 - v4064)
  t107 = (v6882 + v6874)
  t108 = (v6913 * v6815)
  t109 = (v6921 + v6917)
  t110 = (v6954 + v6946)
  t111 = (v7006 * v6915)
  t112 = (v7018 - v7014)
  t113 = (v7038 - v7014)
  t114 = (v7080 - v7014)
  t115 = (v7088 - v7014)
  t116 = (v7014 + v6699)
  t117 = (v7188 + v7180)
  t118 = (v7227 * v7229)
  t119 = (v7237 * v7229)
  t120 = (v7243 * v7239)
  t121 = (v7245 + v7231)
  t122 = (v7257 * v7229)
  t123 = (v7239 * v7225)
  t124 = (v7263 + v7259)
  t125 = (v7300 * v6767)
  t126 = (v7302 + v6752)
  t127 = (v6767 * v7314)
  t128 = (v7316 + v6799)
  t129 = (v7565 - v7567)
  t130 = (v7595 + v7567)
  t131 = -(v6821)
  t132 = (v7674 - v6821)
  t133 = (v7759 - v7755)
  t134 = (v7761 - v7757)
  t135 = (v7777 - v7755)
  t136 = (v7799 + v7791)
  t137 = (v7751 + v7757)
  t138 = (v7833 + v7825)
  t139 = (v7897 * v4346)
  t140 = (v7919 + v7911)
  t141 = (v7941 + v7933)
  t142 = (v7963 + v7955)
  t143 = (v7985 + v7977)
  t144 = (v7905 + v3051)
  t145 = (v8055 + v8047)
  t146 = (v8057 + v5779)
  t147 = (v8107 * v8279)
  t148 = (v8285 >> 0x20)
  t149 = (v8294 >> 0x3c)
  t150 = (v8287 >> (zext<64>(extract<7:0>(v8296)) & 0x3f))
  t151 = (v8303 ^ v8281)
  t152 = (v8310 * v8279)
  t153 = (v8317 ^ v8273)
  t154 = (v8275 << 0x21)
  t155 = (v8328 | v8277)
  t156 = (v8342 * v8321)
  t157 = (v8348 ^ v8344)
  t158 = concat(extract<63:8>(v8368), 0x0)
  t159 = concat(extract<63:8>(v8368), 0x8)
  t160 = extract<63:56>(v2048)
  t161 = extract<55:48>(v2048)
  t162 = extract<47:40>(v2048)
  t163 = extract<39:32>(v2048)
  t164 = extract<31:24>(v2048)
  t165 = extract<23:16>(v2048)
  t166 = extract<15:8>(v2048)
  t167 = extract<63:56>(v2050)
  t168 = extract<55:48>(v2050)
  t169 = extract<47:40>(v2050)
  t170 = extract<39:32>(v2050)
  t171 = extract<31:24>(v2050)
  t172 = extract<23:16>(v2050)
  t173 = extract<15:8>(v2050)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2058)
  t182 = extract<55:48>(v2058)
  t183 = extract<47:40>(v2058)
  t184 = extract<39:32>(v2058)
  t185 = extract<31:24>(v2058)
  t186 = extract<23:16>(v2058)
  t187 = extract<15:8>(v2058)
  t188 = extract<63:56>(v2056)
  t189 = extract<55:48>(v2056)
  t190 = extract<47:40>(v2056)
  t191 = extract<39:32>(v2056)
  t192 = extract<31:24>(v2056)
  t193 = extract<23:16>(v2056)
  t194 = extract<15:8>(v2056)
  t195 = extract<63:56>(v2051)
  t196 = extract<55:48>(v2051)
  t197 = extract<47:40>(v2051)
  t198 = extract<39:32>(v2051)
  t199 = extract<31:24>(v2051)
  t200 = extract<23:16>(v2051)
  t201 = extract<15:8>(v2051)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2055)
  t210 = extract<55:48>(v2055)
  t211 = extract<47:40>(v2055)
  t212 = extract<39:32>(v2055)
  t213 = extract<31:24>(v2055)
  t214 = extract<23:16>(v2055)
  t215 = extract<15:8>(v2055)
  t216 = extract<63:56>(v2057)
  t217 = extract<55:48>(v2057)
  t218 = extract<47:40>(v2057)
  t219 = extract<39:32>(v2057)
  t220 = extract<31:24>(v2057)
  t221 = extract<23:16>(v2057)
  t222 = extract<15:8>(v2057)
  t223 = extract<63:56>(v2403)
  t224 = extract<55:48>(v2403)
  t225 = extract<47:40>(v2403)
  t226 = extract<39:32>(v2403)
  t227 = extract<31:24>(v2403)
  t228 = extract<23:16>(v2403)
  t229 = extract<15:8>(v2403)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2049)
  t238 = extract<55:48>(v2049)
  t239 = extract<47:40>(v2049)
  t240 = extract<39:32>(v2049)
  t241 = extract<31:24>(v2049)
  t242 = extract<23:16>(v2049)
  t243 = extract<15:8>(v2049)
  t244 = extract<63:56>(v2999)
  t245 = extract<55:48>(v2999)
  t246 = extract<47:40>(v2999)
  t247 = extract<39:32>(v2999)
  t248 = extract<31:24>(v2999)
  t249 = extract<23:16>(v2999)
  t250 = extract<15:8>(v2999)
  t251 = extract<63:56>(v3012)
  t252 = extract<55:48>(v3012)
  t253 = extract<47:40>(v3012)
  t254 = extract<39:32>(v3012)
  t255 = extract<31:24>(v3012)
  t256 = extract<23:16>(v3012)
  t257 = extract<15:8>(v3012)
  t258 = extract<63:56>(v3038)
  t259 = extract<55:48>(v3038)
  t260 = extract<47:40>(v3038)
  t261 = extract<39:32>(v3038)
  t262 = extract<31:24>(v3038)
  t263 = extract<23:16>(v3038)
  t264 = extract<15:8>(v3038)
  t265 = extract<63:56>(v3064)
  t266 = extract<55:48>(v3064)
  t267 = extract<47:40>(v3064)
  t268 = extract<39:32>(v3064)
  t269 = extract<31:24>(v3064)
  t270 = extract<23:16>(v3064)
  t271 = extract<15:8>(v3064)
  t272 = extract<63:56>(v3092)
  t273 = extract<55:48>(v3092)
  t274 = extract<47:40>(v3092)
  t275 = extract<39:32>(v3092)
  t276 = extract<31:24>(v3092)
  t277 = extract<23:16>(v3092)
  t278 = extract<15:8>(v3092)
  t279 = extract<63:56>(v3118)
  t280 = extract<55:48>(v3118)
  t281 = extract<47:40>(v3118)
  t282 = extract<39:32>(v3118)
  t283 = extract<31:24>(v3118)
  t284 = extract<23:16>(v3118)
  t285 = extract<15:8>(v3118)
  t286 = extract<63:56>(v3146)
  t287 = extract<55:48>(v3146)
  t288 = extract<47:40>(v3146)
  t289 = extract<39:32>(v3146)
  t290 = extract<31:24>(v3146)
  t291 = extract<23:16>(v3146)
  t292 = extract<15:8>(v3146)
  t293 = extract<63:56>(v3159)
  t294 = extract<55:48>(v3159)
  t295 = extract<47:40>(v3159)
  t296 = extract<39:32>(v3159)
  t297 = extract<31:24>(v3159)
  t298 = extract<23:16>(v3159)
  t299 = extract<15:8>(v3159)
  t300 = extract<63:56>(v3144)
  t301 = extract<55:48>(v3144)
  t302 = extract<47:40>(v3144)
  t303 = extract<39:32>(v3144)
  t304 = extract<31:24>(v3144)
  t305 = extract<23:16>(v3144)
  t306 = extract<15:8>(v3144)
  t307 = extract<63:56>(v4064)
  t308 = extract<55:48>(v4064)
  t309 = extract<47:40>(v4064)
  t310 = extract<39:32>(v4064)
  t311 = extract<31:24>(v4064)
  t312 = extract<23:16>(v4064)
  t313 = extract<15:8>(v4064)
  t314 = extract<63:56>(v3888)
  t315 = extract<55:48>(v3888)
  t316 = extract<47:40>(v3888)
  t317 = extract<39:32>(v3888)
  t318 = extract<31:24>(v3888)
  t319 = extract<23:16>(v3888)
  t320 = extract<15:8>(v3888)
  t321 = (v4304 - v4311)
  t322 = (extract<31:0>(v4343) & extract<31:0>(v4240))
  t323 = extract<63:56>(v4346)
  t324 = extract<55:48>(v4346)
  t325 = extract<47:40>(v4346)
  t326 = extract<39:32>(v4346)
  t327 = extract<31:24>(v4345)
  t328 = extract<23:16>(v4345)
  t329 = extract<15:8>(v4345)
  t330 = extract<63:56>(v5779)
  t331 = extract<55:48>(v5779)
  t332 = extract<47:40>(v5779)
  t333 = extract<39:32>(v5779)
  t334 = extract<31:24>(v5779)
  t335 = extract<23:16>(v5779)
  t336 = extract<15:8>(v5779)
  t337 = extract<63:56>(v6068)
  t338 = extract<55:48>(v6068)
  t339 = extract<47:40>(v6068)
  t340 = extract<39:32>(v6068)
  t341 = extract<31:24>(v6068)
  t342 = extract<23:16>(v6068)
  t343 = extract<15:8>(v6068)
  t344 = extract<63:56>(v6371)
  t345 = extract<55:48>(v6371)
  t346 = extract<47:40>(v6371)
  t347 = extract<39:32>(v6371)
  t348 = extract<31:24>(v6371)
  t349 = extract<23:16>(v6371)
  t350 = extract<15:8>(v6371)
  t351 = extract<63:56>(v6384)
  t352 = extract<55:48>(v6384)
  t353 = extract<47:40>(v6384)
  t354 = extract<39:32>(v6384)
  t355 = extract<31:24>(v6384)
  t356 = extract<23:16>(v6384)
  t357 = extract<15:8>(v6384)
  t358 = extract<63:56>(v6305)
  t359 = extract<55:48>(v6305)
  t360 = extract<47:40>(v6305)
  t361 = extract<39:32>(v6305)
  t362 = extract<31:24>(v6305)
  t363 = extract<23:16>(v6305)
  t364 = extract<15:8>(v6305)
  t365 = extract<63:56>(v6506)
  t366 = extract<55:48>(v6506)
  t367 = extract<47:40>(v6506)
  t368 = extract<39:32>(v6506)
  t369 = extract<31:24>(v6506)
  t370 = extract<23:16>(v6506)
  t371 = extract<15:8>(v6506)
  t372 = extract<63:56>(v6660)
  t373 = extract<55:48>(v6660)
  t374 = extract<47:40>(v6660)
  t375 = extract<39:32>(v6660)
  t376 = extract<31:24>(v6660)
  t377 = extract<23:16>(v6660)
  t378 = extract<15:8>(v6660)
  t379 = extract<63:56>(v6728)
  t380 = extract<55:48>(v6728)
  t381 = extract<47:40>(v6728)
  t382 = extract<39:32>(v6728)
  t383 = extract<31:24>(v6728)
  t384 = extract<23:16>(v6728)
  t385 = extract<15:8>(v6728)
  t386 = extract<63:56>(v6752)
  t387 = extract<55:48>(v6752)
  t388 = extract<47:40>(v6752)
  t389 = extract<39:32>(v6752)
  t390 = extract<31:24>(v6752)
  t391 = extract<23:16>(v6752)
  t392 = extract<15:8>(v6752)
  t393 = extract<63:56>(v6851)
  t394 = extract<55:48>(v6851)
  t395 = extract<47:40>(v6851)
  t396 = extract<39:32>(v6851)
  t397 = extract<31:24>(v6851)
  t398 = extract<23:16>(v6851)
  t399 = extract<15:8>(v6851)
  t400 = extract<63:56>(v7204)
  t401 = extract<55:48>(v7204)
  t402 = extract<47:40>(v7204)
  t403 = extract<39:32>(v7204)
  t404 = extract<31:24>(v7204)
  t405 = extract<23:16>(v7204)
  t406 = extract<15:8>(v7204)
  t407 = extract<63:56>(v7281)
  t408 = extract<55:48>(v7281)
  t409 = extract<47:40>(v7281)
  t410 = extract<39:32>(v7281)
  t411 = extract<31:24>(v7281)
  t412 = extract<23:16>(v7281)
  t413 = extract<15:8>(v7281)
  t414 = extract<63:56>(v7332)
  t415 = extract<55:48>(v7332)
  t416 = extract<47:40>(v7332)
  t417 = extract<39:32>(v7332)
  t418 = extract<31:24>(v7332)
  t419 = extract<23:16>(v7332)
  t420 = extract<15:8>(v7332)
  t421 = extract<63:56>(v7444)
  t422 = extract<55:48>(v7444)
  t423 = extract<47:40>(v7444)
  t424 = extract<39:32>(v7444)
  t425 = extract<31:24>(v7444)
  t426 = extract<23:16>(v7444)
  t427 = extract<15:8>(v7444)
  t428 = extract<63:56>(v7548)
  t429 = extract<55:48>(v7548)
  t430 = extract<47:40>(v7548)
  t431 = extract<39:32>(v7548)
  t432 = extract<31:24>(v7548)
  t433 = extract<23:16>(v7548)
  t434 = extract<15:8>(v7548)
  t435 = extract<63:56>(v7599)
  t436 = extract<55:48>(v7599)
  t437 = extract<47:40>(v7599)
  t438 = extract<39:32>(v7599)
  t439 = extract<31:24>(v7599)
  t440 = extract<23:16>(v7599)
  t441 = extract<15:8>(v7599)
  t442 = extract<63:56>(v7732)
  t443 = extract<55:48>(v7732)
  t444 = extract<47:40>(v7732)
  t445 = extract<39:32>(v7732)
  t446 = extract<31:24>(v7732)
  t447 = extract<23:16>(v7732)
  t448 = extract<15:8>(v7732)
  t449 = extract<63:56>(v7847)
  t450 = extract<55:48>(v7847)
  t451 = extract<47:40>(v7847)
  t452 = extract<39:32>(v7847)
  t453 = extract<31:24>(v7847)
  t454 = extract<23:16>(v7847)
  t455 = extract<15:8>(v7847)
  t456 = extract<63:56>(v8137)
  t457 = extract<55:48>(v8137)
  t458 = extract<47:40>(v8137)
  t459 = extract<39:32>(v8137)
  t460 = extract<31:24>(v8137)
  t461 = extract<23:16>(v8137)
  t462 = extract<15:8>(v8137)
  t463 = extract<63:56>(v8113)
  t464 = extract<55:48>(v8113)
  t465 = extract<47:40>(v8113)
  t466 = extract<39:32>(v8113)
  t467 = extract<31:24>(v8113)
  t468 = extract<23:16>(v8113)
  t469 = extract<15:8>(v8113)
  t470 = extract<63:56>(v8121)
  t471 = extract<55:48>(v8121)
  t472 = extract<47:40>(v8121)
  t473 = extract<39:32>(v8121)
  t474 = extract<31:24>(v8121)
  t475 = extract<23:16>(v8121)
  t476 = extract<15:8>(v8121)
  t477 = extract<63:56>(v8153)
  t478 = extract<55:48>(v8153)
  t479 = extract<47:40>(v8153)
  t480 = extract<39:32>(v8153)
  t481 = extract<31:24>(v8153)
  t482 = extract<23:16>(v8153)
  t483 = extract<15:8>(v8153)
  t484 = extract<63:56>(v8143)
  t485 = extract<55:48>(v8143)
  t486 = extract<47:40>(v8143)
  t487 = extract<39:32>(v8143)
  t488 = extract<31:24>(v8143)
  t489 = extract<23:16>(v8143)
  t490 = extract<15:8>(v8143)
  t491 = extract<63:56>(v8151)
  t492 = extract<55:48>(v8151)
  t493 = extract<47:40>(v8151)
  t494 = extract<39:32>(v8151)
  t495 = extract<31:24>(v8151)
  t496 = extract<23:16>(v8151)
  t497 = extract<15:8>(v8151)
  t498 = (v8368 - 0x40)
  t499 = (v8368 - 0x320)
  t500 = extract<63:56>(v8273)
  t501 = extract<55:48>(v8273)
  t502 = extract<47:40>(v8273)
  t503 = extract<39:32>(v8273)
  t504 = extract<31:24>(v8273)
  t505 = extract<23:16>(v8273)
  t506 = extract<15:8>(v8273)
  t507 = extract<63:56>(v8368)
  t508 = extract<55:48>(v8368)
  t509 = extract<47:40>(v8368)
  t510 = extract<39:32>(v8368)
  t511 = extract<31:24>(v8368)
  t512 = extract<23:16>(v8368)
  t513 = extract<15:8>(v8368)
  t514 = extract<63:56>(v8335)
  t515 = extract<55:48>(v8335)
  t516 = extract<47:40>(v8335)
  t517 = extract<39:32>(v8335)
  t518 = extract<31:24>(v8335)
  t519 = extract<23:16>(v8335)
  t520 = extract<15:8>(v8335)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400833d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14230eb38: mov rbp, rsp
    rbp = v2770;

    // 0x14230eb42: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14230eb4d: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14230eb85: mov rdi, rdx
    rdi = v2847;

    // 0x14230eba2: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14230ebc8: mov rax, rcx
    rax = v2915;

    // 0x14230ebce: mov r9, rax
    r9 = v2919;

    // 0x14230ebe1: imul r11, r10
    r11 = v2939;

    // 0x14230ec05: mov rbx, rdx
    rbx = v2978;

    // 0x14230ec0c: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14230ec15: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14230ec27: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14230ec36: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14230ec45: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14230ec51: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14230ec60: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x14230ec68: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14230ec83: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14230eca1: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x14230eca9: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14230ecb5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14230ecdc: mov r11, rax
    r11 = v2919;

    // 0x14230ecef: imul rbx, r10
    rbx = v3206;

    // 0x14230ed21: sub rcx, r13
    rcx = t1;

    // 0x14230ed35: imul rsi, r15
    rsi = t2;

    // 0x14230ed39: add rsi, rcx
    rsi = t3;

    // 0x14230ed46: imul rcx, r15
    rcx = t4;

    // 0x14230ed4a: add rcx, r13
    rcx = t5;

    // 0x14230ed4d: mov r15, r13
    r15 = v3090;

    // 0x14230ed6b: imul rsi, r10
    rsi = v3291;

    // 0x14230ed6f: mov rcx, qword ptr [rsi + rcx]
    rcx = v3245;

    // 0x14230ed97: imul rsi, r10
    rsi = v3381;

    // 0x14230edab: mov rax, qword ptr [rax + rcx]
    rax = v3245;

    // 0x14230ede0: mov r9, qword ptr [rbp - 0x28]
    r9 = v2879;

    // 0x14230ede8: add rax, rcx
    rax = v3426;

    // 0x14230ee08: mov r13, qword ptr [rbp - 0x10]
    r13 = v2847;

    // 0x14230ee20: sub rcx, rsi
    rcx = v3516;

    // 0x14230ee3a: add rax, rsi
    rax = v3542;

    // 0x14230ee3d: mov rdi, rdx
    rdi = v3332;

    // 0x14230ee44: add rax, r10
    rax = v3561;

    // 0x14230ee8a: add rsi, rax
    rsi = v3600;

    // 0x14230eebe: sub rax, rcx
    rax = v3686;

    // 0x14230eed1: add rsi, rcx
    rsi = v3712;

    // 0x14230eedc: add rsi, r10
    rsi = v3720;

    // 0x14230eeec: mov rax, qword ptr [rbp - 0xb8]
    rax = v3051;

    // 0x14230ef18: add r10, rax
    r10 = v3753;

    // 0x14230ef3f: sub r11, r14
    r11 = v3830;

    // 0x14230ef4f: add rax, rcx
    rax = v3762;

    // 0x14230ef52: add rax, r14
    rax = v3860;

    // 0x14230ef6c: mov rdx, r15
    rdx = v3313;

    // 0x14230ef6f: mov r14, r15
    r14 = v3313;

    // 0x14230ef72: xor r14, rax
    r14 = t6;

    // 0x14230ef75: imul r14, rax
    r14 = t7;

    // 0x14230ef79: mov rcx, r14
    rcx = v3899;

    // 0x14230ef7c: shr rcx, 0x3c
    rcx = t8;

    // 0x14230ef80: mov r11, r14
    r11 = v3899;

    // 0x14230ef83: shr r11, 0x20
    r11 = t9;

    // 0x14230ef87: shr r11, cl
    r11 = t10;

    // 0x14230ef8e: add r10, rbx
    r10 = v3878;

    // 0x14230ef91: xor r11, r14
    r11 = t11;

    // 0x14230ef94: imul r11, rax
    r11 = t12;

    // 0x14230efa2: mov rbx, r15
    rbx = v3313;

    // 0x14230efa5: xor rbx, rdi
    rbx = t13;

    // 0x14230efa8: imul rbx, rdi
    rbx = t14;

    // 0x14230efac: mov rcx, rbx
    rcx = v3962;

    // 0x14230efaf: shr rcx, 0x3c
    rcx = t15;

    // 0x14230efb3: mov rax, rbx
    rax = v3962;

    // 0x14230efb6: shr rax, 0x20
    rax = t16;

    // 0x14230efba: shr rax, cl
    rax = t17;

    // 0x14230efc7: xor r15, r14
    r15 = t18;

    // 0x14230efca: imul r15, r14
    r15 = t19;

    // 0x14230efce: mov rcx, r15
    rcx = v4000;

    // 0x14230efd1: shr rcx, 0x3c
    rcx = t20;

    // 0x14230efdc: mov r12, r15
    r12 = v4000;

    // 0x14230efdf: shr r12, 0x20
    r12 = t21;

    // 0x14230efe3: shr r12, cl
    r12 = t22;

    // 0x14230efe6: mov rcx, rax
    rcx = v3984;

    // 0x14230efe9: xor rcx, rbx
    rcx = t23;

    // 0x14230efec: imul rcx, rdi
    rcx = t24;

    // 0x14230eff0: xor r12, r15
    r12 = t25;

    // 0x14230eff3: imul r12, r14
    r12 = t26;

    // 0x14230eff7: xor rcx, r11
    rcx = t27;

    // 0x14230f00b: add rax, rcx
    rax = t28;

    // 0x14230f00e: xor r12, r11
    r12 = t29;

    // 0x14230f01d: xor r14, r12
    r14 = t30;

    // 0x14230f020: setne cl
    rcx = t31;

    // 0x14230f034: mov r15, rdx
    r15 = v3888;

    // 0x14230f03e: xor r15, rbx
    r15 = t32;

    // 0x14230f041: imul r15, rbx
    r15 = t33;

    // 0x14230f045: mov rcx, r15
    rcx = v4150;

    // 0x14230f048: shr rcx, 0x3c
    rcx = t34;

    // 0x14230f04c: mov r12, r15
    r12 = v4150;

    // 0x14230f04f: shr r12, 0x20
    r12 = t35;

    // 0x14230f053: shr r12, cl
    r12 = t36;

    // 0x14230f056: xor r12, r15
    r12 = t37;

    // 0x14230f059: imul r12, rbx
    r12 = t38;

    // 0x14230f05d: xor r12, r11
    r12 = t39;

    // 0x14230f06c: xor rcx, r12
    rcx = t40;

    // 0x14230f06f: setne dil
    rdi = t41;

    // 0x14230f07c: or rcx, r14
    rcx = t42;

    // 0x14230f07f: sete bl
    rbx = t43;

    // 0x14230f08c: xor rdx, r14
    rdx = t44;

    // 0x14230f08f: imul rdx, r14
    rdx = t45;

    // 0x14230f093: mov rcx, rdx
    rcx = v4251;

    // 0x14230f096: shr rcx, 0x3c
    rcx = t46;

    // 0x14230f09a: mov r15, rdx
    r15 = v4251;

    // 0x14230f09d: shr r15, 0x20
    r15 = t47;

    // 0x14230f0a1: shr r15, cl
    r15 = t48;

    // 0x14230f0b2: xor r15, rdx
    r15 = t49;

    // 0x14230f0b5: imul r15, r14
    r15 = t50;

    // 0x14230f0b9: xor r15, r11
    r15 = t51;

    // 0x14230f0cb: setne dl
    rdx = t52;

    // 0x14230f0d7: sete cl
    rcx = t53;

    // 0x14230f0da: and ecx, ebx
    rcx = t54;

    // 0x14230f0dc: mov rdi, rcx
    rdi = v4346;

    // 0x14230f0ed: mov r12, qword ptr [rbp - 0x20]
    r12 = v3025;

    // 0x14230f0f1: mov r11, r12
    r11 = v4368;

    // 0x14230f0fb: mov rcx, r11
    rcx = v4379;

    // 0x14230f102: mov rsi, r11
    rsi = v4379;

    // 0x14230f119: mov r14, r12
    r14 = v4368;

    // 0x14230f123: mov rcx, r14
    rcx = v4426;

    // 0x14230f12a: mov r11, r14
    r11 = v4426;

    // 0x14230f14c: mov rbx, r12
    rbx = v4368;

    // 0x14230f156: mov rcx, rbx
    rcx = v4488;

    // 0x14230f15d: mov r14, rbx
    r14 = v4488;

    // 0x14230f198: mov rbx, r12
    rbx = v4368;

    // 0x14230f1a2: mov rcx, rbx
    rcx = v4571;

    // 0x14230f1a9: mov r14, rbx
    r14 = v4571;

    // 0x14230f1ca: imul rax, rdi
    rax = t55;

    // 0x14230f1ce: mov r13, r8
    r13 = v2805;

    // 0x14230f1dd: mov r8, r9
    r8 = v3460;

    // 0x14230f1f4: sub rbx, rax
    rbx = t56;

    // 0x14230f203: mov rdi, rdx
    rdi = v4696;

    // 0x14230f210: mov r14, r12
    r14 = v4368;

    // 0x14230f21a: mov rcx, r14
    rcx = v4711;

    // 0x14230f221: mov rdx, r14
    rdx = v4711;

    // 0x14230f243: add rbx, rax
    rbx = v4627;

    // 0x14230f246: mov rcx, rdx
    rcx = v4769;

    // 0x14230f249: sub rcx, rbx
    rcx = t57;

    // 0x14230f256: add r11, rcx
    r11 = t58;

    // 0x14230f25d: add r11, rbx
    r11 = v4787;

    // 0x14230f26a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3349;

    // 0x14230f271: mov r8, r15
    r8 = v4829;

    // 0x14230f27b: mov rcx, r8
    rcx = v4840;

    // 0x14230f282: mov rsi, r8
    rsi = v4840;

    // 0x14230f299: mov r14, r15
    r14 = v4829;

    // 0x14230f2a3: mov rcx, r14
    rcx = v4887;

    // 0x14230f2aa: mov r8, r14
    r8 = v4887;

    // 0x14230f2cc: mov rbx, r15
    rbx = v4829;

    // 0x14230f2d6: mov rcx, rbx
    rcx = v4949;

    // 0x14230f2dd: mov r14, rbx
    r14 = v4949;

    // 0x14230f2f4: mov rsi, rax
    rsi = v4980;

    // 0x14230f31c: mov rax, qword ptr [rbp - 0x10]
    rax = v2847;

    // 0x14230f322: mov r9, r13
    r9 = v4631;

    // 0x14230f332: sub rbx, r11
    rbx = t59;

    // 0x14230f340: mov rcx, rsi
    rcx = v4987;

    // 0x14230f354: mov r10, r15
    r10 = v4829;

    // 0x14230f357: mov r13, r15
    r13 = v4829;

    // 0x14230f361: mov rcx, r10
    rcx = v5102;

    // 0x14230f368: mov r15, r10
    r15 = v5102;

    // 0x14230f398: mov rax, rcx
    rax = v5183;

    // 0x14230f3a5: mov r10, r13
    r10 = v5093;

    // 0x14230f3af: mov rcx, r10
    rcx = v5198;

    // 0x14230f3b6: mov r15, r10
    r15 = v5198;

    // 0x14230f3de: mov r14, r15
    r14 = v5258;

    // 0x14230f3e1: sub r14, r11
    r14 = t60;

    // 0x14230f3e4: sub r14, rbx
    r14 = v5278;

    // 0x14230f3f1: mov r15, r12
    r15 = v4368;

    // 0x14230f3fb: mov rcx, r15
    rcx = v5305;

    // 0x14230f402: mov r8, r15
    r8 = v5305;

    // 0x14230f416: add rdi, r14
    rdi = t61;

    // 0x14230f42a: mov r15, r12
    r15 = v4368;

    // 0x14230f434: mov rcx, r15
    rcx = v5366;

    // 0x14230f43b: mov r10, r15
    r10 = v5366;

    // 0x14230f459: mov r13, r12
    r13 = v4368;

    // 0x14230f463: mov rcx, r13
    rcx = v5424;

    // 0x14230f46a: mov r15, r13
    r15 = v5424;

    // 0x14230f4a5: mov r15, r12
    r15 = v4368;

    // 0x14230f4af: mov rcx, r15
    rcx = v5507;

    // 0x14230f4b6: mov r13, r15
    r13 = v5507;

    // 0x14230f4db: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3332;

    // 0x14230f4e9: add rdx, r11
    rdx = v4819;

    // 0x14230f4f6: sub r15, rdx
    r15 = t62;

    // 0x14230f520: mov rcx, r12
    rcx = v5640;

    // 0x14230f527: mov rax, r12
    rax = v5640;

    // 0x14230f545: mov rcx, rax
    rcx = v5687;

    // 0x14230f548: sub rcx, r11
    rcx = t63;

    // 0x14230f54b: sub rcx, rbx
    rcx = v5707;

    // 0x14230f54e: sub rcx, rdi
    rcx = v5715;

    // 0x14230f551: sub rcx, r15
    rcx = v5723;

    // 0x14230f55e: add rax, rcx
    rax = t64;

    // 0x14230f561: add rdx, qword ptr [rbp - 0xc0]
    rdx = t65;

    // 0x14230f568: add rdx, r15
    rdx = v5749;

    // 0x14230f579: add rdx, rcx
    rdx = t66;

    // 0x14230f57c: add rdx, rax
    rdx = v5771;

    // 0x14230f58d: mov rdx, r9
    rdx = v5042;

    // 0x14230f5a7: and rax, qword ptr [rbp - 0x68]
    rax = t67;

    // 0x14230f5ab: mov r9, qword ptr [rbp - 0x18]
    r9 = v2999;

    // 0x14230f5af: sub r9, rax
    r9 = t68;

    // 0x14230f5b2: mov rcx, r9
    rcx = v5839;

    // 0x14230f5b5: mov r12, qword ptr [rbp - 0x80]
    r12 = v4346;

    // 0x14230f5b9: imul rcx, r12
    rcx = t69;

    // 0x14230f5bd: add rax, rcx
    rax = t70;

    // 0x14230f5cd: sub r8, rax
    r8 = t71;

    // 0x14230f5da: add rdi, r8
    rdi = t72;

    // 0x14230f5dd: mov r10, qword ptr [rbp - 0x88]
    r10 = v4650;

    // 0x14230f5e8: add rcx, rdi
    rcx = v5851;

    // 0x14230f5eb: sub r9, rcx
    r9 = t73;

    // 0x14230f5ee: mov r8, r9
    r8 = v5904;

    // 0x14230f5f1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4740;

    // 0x14230f5f9: mov r14, qword ptr [rbp - 0x100]
    r14 = v3411;

    // 0x14230f600: sub r14, rax
    r14 = t74;

    // 0x14230f603: sub r14, rdi
    r14 = v5922;

    // 0x14230f606: sub r14, r8
    r14 = v5930;

    // 0x14230f609: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5061;

    // 0x14230f611: lea rcx, [rax + rdi]
    rcx = v5855;

    // 0x14230f619: add rcx, rbx
    rcx = v5952;

    // 0x14230f61c: sub r9, rbx
    r9 = v5904;

    // 0x14230f61f: mov r15, qword ptr [rbp - 0x98]
    r15 = v3585;

    // 0x14230f626: mov rbx, r15
    rbx = v5972;

    // 0x14230f629: sub rbx, rax
    rbx = t75;

    // 0x14230f62c: sub rbx, rdi
    rbx = v5976;

    // 0x14230f62f: sub rbx, r8
    rbx = v5984;

    // 0x14230f632: sub rbx, r14
    rbx = v5992;

    // 0x14230f635: mov r8, qword ptr [rbp - 0x90]
    r8 = v5229;

    // 0x14230f63c: mov rax, r8
    rax = v6008;

    // 0x14230f63f: mov rdi, r9
    rdi = v5964;

    // 0x14230f646: add rcx, rax
    rcx = v5956;

    // 0x14230f649: sub rbx, rax
    rbx = v6000;

    // 0x14230f64c: sub rdi, rax
    rdi = v6012;

    // 0x14230f64f: mov r11, qword ptr [rbp - 0x10]
    r11 = v5598;

    // 0x14230f657: add rcx, rbx
    rcx = v6018;

    // 0x14230f65a: sub rdi, rbx
    rdi = v6034;

    // 0x14230f661: add rdi, rcx
    rdi = v6048;

    // 0x14230f668: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3012;

    // 0x14230f66c: sub rcx, r15
    rcx = v6087;

    // 0x14230f66f: mov rax, rcx
    rax = v6089;

    // 0x14230f672: imul rax, r12
    rax = t76;

    // 0x14230f676: lea rbx, [rax + r15]
    rbx = v6099;

    // 0x14230f67a: mov r15, qword ptr [rbp - 0x40]
    r15 = v2978;

    // 0x14230f67e: sub r15, rbx
    r15 = t77;

    // 0x14230f685: add rax, r15
    rax = v6099;

    // 0x14230f688: sub rcx, rax
    rcx = t78;

    // 0x14230f695: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5042;

    // 0x14230f69f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v2892;

    // 0x14230f6a6: mov rdi, r14
    rdi = v6146;

    // 0x14230f6a9: sub rdi, rbx
    rdi = t79;

    // 0x14230f6ac: add rdi, rax
    rdi = t80;

    // 0x14230f6af: or r8, rdx
    r8 = v5946;

    // 0x14230f6b2: mov rax, r8
    rax = v6166;

    // 0x14230f6b5: mov r10, r8
    r10 = v6166;

    // 0x14230f6b8: or rax, rsi
    rax = v5914;

    // 0x14230f6bf: sub rdi, r15
    rdi = v6158;

    // 0x14230f6c2: sub rdi, rcx
    rdi = v6188;

    // 0x14230f6cf: add r8, rdi
    r8 = t81;

    // 0x14230f6e0: sub rdi, rbx
    rdi = t82;

    // 0x14230f6e3: add rbx, r15
    rbx = v6103;

    // 0x14230f6e6: sub rdi, r15
    rdi = v6220;

    // 0x14230f6e9: add rbx, rcx
    rbx = v6228;

    // 0x14230f6ec: sub rdi, rcx
    rdi = v6236;

    // 0x14230f6f3: add rbx, r8
    rbx = v6244;

    // 0x14230f6f6: sub rdi, r8
    rdi = v6252;

    // 0x14230f703: add rcx, rdi
    rcx = t83;

    // 0x14230f711: add rcx, rbx
    rcx = v6264;

    // 0x14230f714: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5165;

    // 0x14230f722: or r13, r11
    r13 = v6042;

    // 0x14230f725: mov bl, byte ptr [rbp - 0x38]
    rbx = t84;

    // 0x14230f740: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x14230f747: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5779;

    // 0x14230f74e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6068;

    // 0x14230f75a: setne cl
    rcx = t85;

    // 0x14230f75d: or cl, bl
    rcx = t85;

    // 0x14230f766: or rdx, r13
    rdx = v6424;

    // 0x14230f769: mov rbx, r13
    rbx = v6322;

    // 0x14230f77a: imul rcx, rdx
    rcx = v6446;

    // 0x14230f78f: imul rsi, qword ptr [rbp - 0x20]
    rsi = v3025;

    // 0x14230f7a2: imul rcx, rdx
    rcx = v6488;

    // 0x14230f7b3: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3038;

    // 0x14230f7ba: imul rsi, rdi
    rsi = v6504;

    // 0x14230f7cf: mov r8, qword ptr [rbp - 0x50]
    r8 = v3064;

    // 0x14230f7d3: imul rcx, r8
    rcx = t86;

    // 0x14230f7d7: sub rcx, rdi
    rcx = t87;

    // 0x14230f7da: mov r15, r12
    r15 = v5849;

    // 0x14230f7dd: imul rcx, r12
    rcx = t88;

    // 0x14230f7e1: add rcx, rdi
    rcx = t89;

    // 0x14230f7ee: mov r13, r9
    r13 = v6137;

    // 0x14230f801: mov rsi, r14
    rsi = v6146;

    // 0x14230f804: sub rsi, rcx
    rsi = t90;

    // 0x14230f807: add rdi, rsi
    rdi = t91;

    // 0x14230f80a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4650;

    // 0x14230f81f: imul rsi, r8
    rsi = t92;

    // 0x14230f823: sub r8, rcx
    r8 = t93;

    // 0x14230f826: sub r8, rdi
    r8 = v6602;

    // 0x14230f82d: sub rsi, rcx
    rsi = t94;

    // 0x14230f830: lea rax, [rcx + rdi]
    rax = v6543;

    // 0x14230f834: sub rsi, rdi
    rsi = v6622;

    // 0x14230f837: add rax, r8
    rax = v6630;

    // 0x14230f83a: sub rsi, r8
    rsi = v6632;

    // 0x14230f841: add rsi, rax
    rsi = v6640;

    // 0x14230f84b: mov rax, qword ptr [rbp - 0x108]
    rax = v4213;

    // 0x14230f852: or rax, qword ptr [rbp - 0x118]
    rax = t95;

    // 0x14230f859: mov r12, qword ptr [rbp - 0x60]
    r12 = v4328;

    // 0x14230f85d: or r12, rax
    r12 = t96;

    // 0x14230f86d: mov rcx, r13
    rcx = v6553;

    // 0x14230f870: or r12, rdx
    r12 = v6690;

    // 0x14230f873: mov rdi, rdx
    rdi = v6590;

    // 0x14230f876: mov r11, qword ptr [rbp - 0x78]
    r11 = v4740;

    // 0x14230f87a: or r12, r11
    r12 = v6708;

    // 0x14230f87d: mov r8, r10
    r8 = v6175;

    // 0x14230f880: or r12, r10
    r12 = v6719;

    // 0x14230f895: mov rax, qword ptr [rbp - 0x58]
    rax = v3092;

    // 0x14230f899: imul rsi, rax
    rsi = t97;

    // 0x14230f8a1: imul r12, rax
    r12 = t98;

    // 0x14230f8ab: mov r14, qword ptr [rbp - 0x68]
    r14 = v3146;

    // 0x14230f8af: shr r14, cl
    r14 = t99;

    // 0x14230f8bc: mov rcx, rax
    rcx = v6750;

    // 0x14230f8bf: imul r10, rax
    r10 = t100;

    // 0x14230f8c3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3159;

    // 0x14230f8c7: sub rdx, r14
    rdx = t101;

    // 0x14230f8ca: mov rax, rdx
    rax = v6805;

    // 0x14230f8cd: mov rsi, r15
    rsi = v6537;

    // 0x14230f8d0: imul rax, r15
    rax = t102;

    // 0x14230f8d4: add r14, rax
    r14 = t103;

    // 0x14230f8d7: sub rcx, r14
    rcx = t104;

    // 0x14230f8de: add rax, rcx
    rax = v6817;

    // 0x14230f8e1: mov rbx, rcx
    rbx = v6837;

    // 0x14230f8e4: sub rdx, rax
    rdx = t105;

    // 0x14230f8e7: mov r15, rdx
    r15 = v6851;

    // 0x14230f8ee: mov rax, qword ptr [rbp - 0x110]
    rax = v4769;

    // 0x14230f8f5: sub rax, qword ptr [rbp - 0xb0]
    rax = t106;

    // 0x14230f906: add rcx, rax
    rcx = t107;

    // 0x14230f909: mov rdx, r11
    rdx = v6717;

    // 0x14230f922: mov rcx, rsi
    rcx = v6815;

    // 0x14230f925: imul r11, rsi
    r11 = t108;

    // 0x14230f933: add rsi, r11
    rsi = t109;

    // 0x14230f93e: sub r11, rsi
    r11 = v6917;

    // 0x14230f94b: add rsi, r11
    rsi = t110;

    // 0x14230f956: mov r13, rdx
    r13 = v6892;

    // 0x14230f959: or r13, rdi
    r13 = v6715;

    // 0x14230f966: mov rax, qword ptr [rbp - 0x138]
    rax = v3077;

    // 0x14230f97e: add rdx, rdi
    rdx = v6998;

    // 0x14230f981: imul rdx, rcx
    rdx = t111;

    // 0x14230f985: lea rsi, [rdi + rax]
    rsi = v6998;

    // 0x14230f989: sub rsi, rdx
    rsi = t112;

    // 0x14230f99e: add r13, rdi
    r13 = v6998;

    // 0x14230f9a1: sub r13, rdx
    r13 = t113;

    // 0x14230f9a4: sub r13, rsi
    r13 = v7046;

    // 0x14230f9b9: mov r8, rax
    r8 = v6990;

    // 0x14230f9ca: add rcx, rdi
    rcx = v6998;

    // 0x14230f9cd: add rax, rdi
    rax = v6998;

    // 0x14230f9d0: sub rcx, rdx
    rcx = t114;

    // 0x14230f9d3: sub rax, rdx
    rax = t115;

    // 0x14230f9d6: add rdx, r9
    rdx = t116;

    // 0x14230f9d9: sub rcx, rsi
    rcx = v7096;

    // 0x14230f9dc: sub rax, rsi
    rax = v7104;

    // 0x14230f9df: add rdx, rsi
    rdx = v7112;

    // 0x14230f9e2: sub rcx, r13
    rcx = v7120;

    // 0x14230f9e5: sub rax, r13
    rax = v7128;

    // 0x14230f9e8: add rdx, r13
    rdx = v7136;

    // 0x14230f9f0: sub rax, rcx
    rax = v7152;

    // 0x14230f9f3: add rdx, rcx
    rdx = v7160;

    // 0x14230fa00: add rcx, rdx
    rcx = t117;

    // 0x14230fa03: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5669;

    // 0x14230fa0e: add rcx, rax
    rcx = v7190;

    // 0x14230fa11: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x14230fa2d: mov r9, qword ptr [rbp - 0x130]
    r9 = v3888;

    // 0x14230fa34: imul rcx, r9
    rcx = t118;

    // 0x14230fa38: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6728;

    // 0x14230fa3c: mov rdx, rdi
    rdx = v7235;

    // 0x14230fa3f: imul rdx, r9
    rdx = t119;

    // 0x14230fa4d: imul rsi, rdx
    rsi = t120;

    // 0x14230fa51: add rsi, rcx
    rsi = t121;

    // 0x14230fa5e: imul rcx, r9
    rcx = t122;

    // 0x14230fa62: imul rdx, rax
    rdx = t123;

    // 0x14230fa66: add rdx, rcx
    rdx = t124;

    // 0x14230fa69: mov r9, qword ptr [rbp - 0x48]
    r9 = v6322;

    // 0x14230fa71: add rdx, rsi
    rdx = v7249;

    // 0x14230fa85: imul rax, r12
    rax = t125;

    // 0x14230fa89: add rax, qword ptr [rbp - 0x38]
    rax = t126;

    // 0x14230fa97: imul r12, rcx
    r12 = t127;

    // 0x14230fa9b: add r12, r10
    r12 = t128;

    // 0x14230faa2: add r12, rax
    r12 = v7306;

    // 0x14230faba: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3105;

    // 0x14230fac5: mov rdx, rdi
    rdx = v7235;

    // 0x14230fac8: mov r10, rdi
    r10 = v7235;

    // 0x14230facf: mov rdi, rsi
    rdi = v7355;

    // 0x14230fae0: add rsi, rcx
    rsi = v7357;

    // 0x14230faf5: add rdx, rcx
    rdx = v7387;

    // 0x14230fafc: add rdx, rsi
    rdx = v7377;

    // 0x14230fb10: mov r12, qword ptr [rbp - 0x18]
    r12 = v6426;

    // 0x14230fb14: imul rax, r12
    rax = v7426;

    // 0x14230fb25: imul rcx, qword ptr [rbp - 0x150]
    rcx = v3118;

    // 0x14230fb42: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3131;

    // 0x14230fb4d: mov rdi, r10
    rdi = v7363;

    // 0x14230fb62: add rdx, rcx
    rdx = v7465;

    // 0x14230fb77: add rdi, rcx
    rdi = v7491;

    // 0x14230fb7e: add rdi, rdx
    rdi = v7481;

    // 0x14230fb81: mov r10, r8
    r10 = v7212;

    // 0x14230fb95: imul rax, r12
    rax = v7532;

    // 0x14230fba6: imul rcx, qword ptr [rbp - 0x140]
    rcx = v3144;

    // 0x14230fbb5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3146;

    // 0x14230fbb9: mov rax, rsi
    rax = v7563;

    // 0x14230fbbc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3349;

    // 0x14230fbc3: sub rax, rcx
    rax = t129;

    // 0x14230fbc6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6344;

    // 0x14230fbca: or rdx, r9
    rdx = v7577;

    // 0x14230fbcd: mov r12, qword ptr [rbp - 0x90]
    r12 = v5229;

    // 0x14230fbd4: or rdx, r12
    rdx = v7579;

    // 0x14230fbd7: imul rdx, rax
    rdx = v7569;

    // 0x14230fbdb: add rdx, rcx
    rdx = t130;

    // 0x14230fbe5: mov r8, qword ptr [rbp - 0x98]
    r8 = v3585;

    // 0x14230fbec: sub r8, r14
    r8 = t131;

    // 0x14230fbef: mov rdi, rbx
    rdi = v6849;

    // 0x14230fbf2: sub r8, rbx
    r8 = v7620;

    // 0x14230fbf5: sub r8, r15
    r8 = v7630;

    // 0x14230fbf8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5061;

    // 0x14230fc00: lea rax, [r14 + rdi]
    rax = v6821;

    // 0x14230fc08: add rax, rcx
    rax = v7652;

    // 0x14230fc0b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6851;

    // 0x14230fc0f: sub rdx, rcx
    rdx = v7664;

    // 0x14230fc12: mov rcx, rsi
    rcx = v7563;

    // 0x14230fc15: sub rcx, r14
    rcx = t132;

    // 0x14230fc18: sub rcx, rdi
    rcx = v7676;

    // 0x14230fc1b: sub rcx, r15
    rcx = v7684;

    // 0x14230fc1e: sub rcx, r8
    rcx = v7692;

    // 0x14230fc25: add rax, rdx
    rax = v7656;

    // 0x14230fc28: sub rcx, rdx
    rcx = v7700;

    // 0x14230fc2f: add rcx, rax
    rcx = v7712;

    // 0x14230fc39: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4064;

    // 0x14230fc40: mov r8, qword ptr [rbp - 0x58]
    r8 = v6898;

    // 0x14230fc44: lea rax, [rdi + r8]
    rax = v7751;

    // 0x14230fc48: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x14230fc59: sub rdx, rax
    rdx = t133;

    // 0x14230fc5c: sub rdx, rsi
    rdx = t134;

    // 0x14230fc5f: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5687;

    // 0x14230fc66: sub rcx, rax
    rcx = t135;

    // 0x14230fc6d: sub rcx, rdx
    rcx = v7779;

    // 0x14230fc7a: add rax, rcx
    rax = t136;

    // 0x14230fc7d: add rdi, rsi
    rdi = t137;

    // 0x14230fc80: add rdi, r8
    rdi = v7809;

    // 0x14230fc83: add rdi, rdx
    rdi = v7817;

    // 0x14230fc90: add rcx, rdi
    rcx = t138;

    // 0x14230fc97: add rcx, rax
    rcx = v7835;

    // 0x14230fccd: imul rdi, qword ptr [rbp - 0x80]
    rdi = t139;

    // 0x14230fcd2: mov r8, qword ptr [rbp - 0x50]
    r8 = v6964;

    // 0x14230fcd6: sub r11, r8
    r11 = v6946;

    // 0x14230fce3: add rax, r11
    rax = t140;

    // 0x14230fcea: sub r11, rax
    r11 = v7911;

    // 0x14230fcf7: add rcx, r11
    rcx = t141;

    // 0x14230fcfe: sub r11, rcx
    r11 = v7933;

    // 0x14230fd0b: add rdx, r11
    rdx = t142;

    // 0x14230fd13: sub r11, rdx
    r11 = v7955;

    // 0x14230fd20: add rsi, r11
    rsi = t143;

    // 0x14230fd27: add rdi, qword ptr [rbp - 0xb8]
    rdi = t144;

    // 0x14230fd2e: add rdi, qword ptr [rbp - 0x20]
    rdi = v7999;

    // 0x14230fd32: add rdi, r8
    rdi = v8007;

    // 0x14230fd35: add rdi, rax
    rdi = v8015;

    // 0x14230fd38: add rdi, rcx
    rdi = v8023;

    // 0x14230fd3b: add rdi, rdx
    rdi = v8031;

    // 0x14230fd3e: add rdi, rsi
    rdi = v8039;

    // 0x14230fd4b: add rax, rdi
    rax = t145;

    // 0x14230fd4e: add rax, qword ptr [rbp - 0x30]
    rax = t146;

    // 0x14230fd52: mov r12, r10
    r12 = v7519;

    // 0x14230fd5c: pop rbp
    rbp = v2057;

    // 0x140446f27: mov rsp, r12
    rsp = v8073;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6384;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6305;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6473;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6506;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6660;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7204;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7281;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7332;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7407;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7444;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7511;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7548;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7599;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7732;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023aa32: mov rsi, r9
    rsi = v8131;

    // 0x14023aa35: mov rdi, r8
    rdi = v8107;

    // 0x14023aa38: mov rbx, rdx
    rbx = v8157;

    // 0x14023aa3b: mov rax, rcx
    rax = v8101;

    // 0x14023aa48: imul r8, rdx
    r8 = t147;

    // 0x14023aa4c: mov r12, r8
    r12 = v8281;

    // 0x14023aa4f: shr r12, 0x20
    r12 = t148;

    // 0x14023aa53: mov rcx, r8
    rcx = v8281;

    // 0x14023aa56: shr rcx, 0x3c
    rcx = t149;

    // 0x14023aa5a: shr r12, cl
    r12 = t150;

    // 0x14023aa5d: xor r12, r8
    r12 = t151;

    // 0x14023aa60: imul r12, rdx
    r12 = t152;

    // 0x14023aa64: xor r12, rdi
    r12 = t153;

    // 0x14023aa67: shl rbx, 0x21
    rbx = t154;

    // 0x14023aa6b: or rbx, rax
    rbx = t155;

    // 0x14023aa78: imul rax, r12
    rax = t156;

    // 0x14023aa86: xor r14, rax
    r14 = t157;

    // 0x14023aa89: lea r15, [rsp + 0x20]
    r15 = 0x7fff001fefb0;

    // 0x14023aa8e: mov rcx, r15
    rcx = v8357;

    // 0x14023aa93: mov r8, r14
    r8 = v8350;

    // 0x14027c200: mov rax, rcx
    rax = v8359;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t158;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t159;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t160;
    *(uint8_t*)0x7fff001fee4e = t161;
    *(uint8_t*)0x7fff001fee4d = t162;
    *(uint8_t*)0x7fff001fee4c = t163;
    *(uint8_t*)0x7fff001fee4b = t164;
    *(uint8_t*)0x7fff001fee4a = t165;
    *(uint8_t*)0x7fff001fee49 = t166;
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
    *(uint8_t*)0x7fff001fee77 = t167;
    *(uint8_t*)0x7fff001fee76 = t168;
    *(uint8_t*)0x7fff001fee75 = t169;
    *(uint8_t*)0x7fff001fee74 = t170;
    *(uint8_t*)0x7fff001fee73 = t171;
    *(uint8_t*)0x7fff001fee72 = t172;
    *(uint8_t*)0x7fff001fee71 = t173;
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
    *(uint8_t*)0x7fff001fee97 = t174;
    *(uint8_t*)0x7fff001fee96 = t175;
    *(uint8_t*)0x7fff001fee95 = t176;
    *(uint8_t*)0x7fff001fee94 = t177;
    *(uint8_t*)0x7fff001fee93 = t178;
    *(uint8_t*)0x7fff001fee92 = t179;
    *(uint8_t*)0x7fff001fee91 = t180;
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
    *(uint8_t*)0x7fff001feecf = t181;
    *(uint8_t*)0x7fff001feece = t182;
    *(uint8_t*)0x7fff001feecd = t183;
    *(uint8_t*)0x7fff001feecc = t184;
    *(uint8_t*)0x7fff001feecb = t185;
    *(uint8_t*)0x7fff001feeca = t186;
    *(uint8_t*)0x7fff001feec9 = t187;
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
    *(uint8_t*)0x7fff001fee27 = t188;
    *(uint8_t*)0x7fff001fee26 = t189;
    *(uint8_t*)0x7fff001fee25 = t190;
    *(uint8_t*)0x7fff001fee24 = t191;
    *(uint8_t*)0x7fff001fee23 = t192;
    *(uint8_t*)0x7fff001fee22 = t193;
    *(uint8_t*)0x7fff001fee21 = t194;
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
    *(uint8_t*)0x7fff001fef2f = t195;
    *(uint8_t*)0x7fff001fef2e = t196;
    *(uint8_t*)0x7fff001fef2d = t197;
    *(uint8_t*)0x7fff001fef2c = t198;
    *(uint8_t*)0x7fff001fef2b = t199;
    *(uint8_t*)0x7fff001fef2a = t200;
    *(uint8_t*)0x7fff001fef29 = t201;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t202;
    *(uint8_t*)0x7fff001fef3e = t203;
    *(uint8_t*)0x7fff001fef3d = t204;
    *(uint8_t*)0x7fff001fef3c = t205;
    *(uint8_t*)0x7fff001fef3b = t206;
    *(uint8_t*)0x7fff001fef3a = t207;
    *(uint8_t*)0x7fff001fef39 = t208;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t209;
    *(uint8_t*)0x7fff001fef46 = t210;
    *(uint8_t*)0x7fff001fef45 = t211;
    *(uint8_t*)0x7fff001fef44 = t212;
    *(uint8_t*)0x7fff001fef43 = t213;
    *(uint8_t*)0x7fff001fef42 = t214;
    *(uint8_t*)0x7fff001fef41 = t215;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t223;
    *(uint8_t*)0x7fff001fef96 = t224;
    *(uint8_t*)0x7fff001fef95 = t225;
    *(uint8_t*)0x7fff001fef94 = t226;
    *(uint8_t*)0x7fff001fef93 = t227;
    *(uint8_t*)0x7fff001fef92 = t228;
    *(uint8_t*)0x7fff001fef91 = t229;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t230;
    *(uint8_t*)0x7fff001fef9e = t231;
    *(uint8_t*)0x7fff001fef9d = t232;
    *(uint8_t*)0x7fff001fef9c = t233;
    *(uint8_t*)0x7fff001fef9b = t234;
    *(uint8_t*)0x7fff001fef9a = t235;
    *(uint8_t*)0x7fff001fef99 = t236;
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
    *(uint8_t*)0x7fff001fefb7 = t237;
    *(uint8_t*)0x7fff001fefb6 = t238;
    *(uint8_t*)0x7fff001fefb5 = t239;
    *(uint8_t*)0x7fff001fefb4 = t240;
    *(uint8_t*)0x7fff001fefb3 = t241;
    *(uint8_t*)0x7fff001fefb2 = t242;
    *(uint8_t*)0x7fff001fefb1 = t243;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140452fcc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400833e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400833f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14230eb37: push rbp
    *(uint8_t*)0x7fff001fee37 = t216;
    *(uint8_t*)0x7fff001fee36 = t217;
    *(uint8_t*)0x7fff001fee35 = t218;
    *(uint8_t*)0x7fff001fee34 = t219;
    *(uint8_t*)0x7fff001fee33 = t220;
    *(uint8_t*)0x7fff001fee32 = t221;
    *(uint8_t*)0x7fff001fee31 = t222;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14230eb46: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x76;
    *(uint8_t*)0x7fff001fed76 = 0x8c;
    *(uint8_t*)0x7fff001fed75 = 0xba;
    *(uint8_t*)0x7fff001fed74 = 0xcb;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0x90;
    *(uint8_t*)0x7fff001fed71 = 0x9d;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x14230eb6c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7b3c4e8d89a7f309;

    // 0x14230eb7f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7b3c4e8d89a7f30a;

    // 0x14230eb88: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2847;

    // 0x14230eb98: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbd02047106fefbba;

    // 0x14230eb9e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x14230ebb4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbd02047106fefbb9;

    // 0x14230ec08: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2978;

    // 0x14230ec11: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t244;
    *(uint8_t*)0x7fff001fee1e = t245;
    *(uint8_t*)0x7fff001fee1d = t246;
    *(uint8_t*)0x7fff001fee1c = t247;
    *(uint8_t*)0x7fff001fee1b = t248;
    *(uint8_t*)0x7fff001fee1a = t249;
    *(uint8_t*)0x7fff001fee19 = t250;
    *(uint64_t*)0x7fff001fee18 = v2999;

    // 0x14230ec1a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t251;
    *(uint8_t*)0x7fff001fedee = t252;
    *(uint8_t*)0x7fff001feded = t253;
    *(uint8_t*)0x7fff001fedec = t254;
    *(uint8_t*)0x7fff001fedeb = t255;
    *(uint8_t*)0x7fff001fedea = t256;
    *(uint8_t*)0x7fff001fede9 = t257;
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x14230ec23: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3025;

    // 0x14230ec2f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t258;
    *(uint8_t*)0x7fff001fed0e = t259;
    *(uint8_t*)0x7fff001fed0d = t260;
    *(uint8_t*)0x7fff001fed0c = t261;
    *(uint8_t*)0x7fff001fed0b = t262;
    *(uint8_t*)0x7fff001fed0a = t263;
    *(uint8_t*)0x7fff001fed09 = t264;
    *(uint64_t*)0x7fff001fed08 = v3038;

    // 0x14230ec3e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3051;

    // 0x14230ec4d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t265;
    *(uint8_t*)0x7fff001fede6 = t266;
    *(uint8_t*)0x7fff001fede5 = t267;
    *(uint8_t*)0x7fff001fede4 = t268;
    *(uint8_t*)0x7fff001fede3 = t269;
    *(uint8_t*)0x7fff001fede2 = t270;
    *(uint8_t*)0x7fff001fede1 = t271;
    *(uint64_t*)0x7fff001fede0 = v3064;

    // 0x14230ec59: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3077;

    // 0x14230ec70: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t272;
    *(uint8_t*)0x7fff001fedde = t273;
    *(uint8_t*)0x7fff001feddd = t274;
    *(uint8_t*)0x7fff001feddc = t275;
    *(uint8_t*)0x7fff001feddb = t276;
    *(uint8_t*)0x7fff001fedda = t277;
    *(uint8_t*)0x7fff001fedd9 = t278;
    *(uint64_t*)0x7fff001fedd8 = v3092;

    // 0x14230ec7c: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3105;

    // 0x14230ec8b: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t279;
    *(uint8_t*)0x7fff001fece6 = t280;
    *(uint8_t*)0x7fff001fece5 = t281;
    *(uint8_t*)0x7fff001fece4 = t282;
    *(uint8_t*)0x7fff001fece3 = t283;
    *(uint8_t*)0x7fff001fece2 = t284;
    *(uint8_t*)0x7fff001fece1 = t285;
    *(uint64_t*)0x7fff001fece0 = v3118;

    // 0x14230ec9a: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3131;

    // 0x14230ecb1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t286;
    *(uint8_t*)0x7fff001fedce = t287;
    *(uint8_t*)0x7fff001fedcd = t288;
    *(uint8_t*)0x7fff001fedcc = t289;
    *(uint8_t*)0x7fff001fedcb = t290;
    *(uint8_t*)0x7fff001fedca = t291;
    *(uint8_t*)0x7fff001fedc9 = t292;
    *(uint64_t*)0x7fff001fedc8 = v3146;

    // 0x14230ecbd: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t293;
    *(uint8_t*)0x7fff001fedc6 = t294;
    *(uint8_t*)0x7fff001fedc5 = t295;
    *(uint8_t*)0x7fff001fedc4 = t296;
    *(uint8_t*)0x7fff001fedc3 = t297;
    *(uint8_t*)0x7fff001fedc2 = t298;
    *(uint8_t*)0x7fff001fedc1 = t299;
    *(uint64_t*)0x7fff001fedc0 = v3159;

    // 0x14230eccb: mov qword ptr [r11 + rsi], rbx
    *(uint64_t*)0x7fff001fecd0 = v2986;

    // 0x14230ed1d: mov qword ptr [r10 + rsi], r11
    *(uint8_t*)0x7fff001fecd7 = 0x91;
    *(uint8_t*)0x7fff001fecd6 = 0xd;
    *(uint8_t*)0x7fff001fecd5 = 0xa;
    *(uint8_t*)0x7fff001fecd4 = 0x2e;
    *(uint8_t*)0x7fff001fecd3 = 0xf0;
    *(uint8_t*)0x7fff001fecd2 = 0x33;
    *(uint8_t*)0x7fff001fecd1 = 0x3;
    *(uint64_t*)0x7fff001fecd0 = v3245;

    // 0x14230ed2e: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t300;
    *(uint8_t*)0x7fff001fecf6 = t301;
    *(uint8_t*)0x7fff001fecf5 = t302;
    *(uint8_t*)0x7fff001fecf4 = t303;
    *(uint8_t*)0x7fff001fecf3 = t304;
    *(uint8_t*)0x7fff001fecf2 = t305;
    *(uint8_t*)0x7fff001fecf1 = t306;
    *(uint64_t*)0x7fff001fecf0 = v3144;

    // 0x14230ed5c: cmp r8, r10
    *(bytes<0>*)<sym> = 0x47aca335619feb60;

    // 0x14230ed73: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0xd;
    *(uint8_t*)0x7fff001fed8d = 0xa;
    *(uint8_t*)0x7fff001fed8c = 0x2e;
    *(uint8_t*)0x7fff001fed8b = 0xf0;
    *(uint8_t*)0x7fff001fed8a = 0x33;
    *(uint8_t*)0x7fff001fed89 = 0x3;
    *(uint64_t*)0x7fff001fed88 = v3349;

    // 0x14230edaf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x91;
    *(uint8_t*)0x7fff001fed36 = 0xd;
    *(uint8_t*)0x7fff001fed35 = 0xa;
    *(uint8_t*)0x7fff001fed34 = 0x2e;
    *(uint8_t*)0x7fff001fed33 = 0xf0;
    *(uint8_t*)0x7fff001fed32 = 0x33;
    *(uint8_t*)0x7fff001fed31 = 0x3;
    *(uint64_t*)0x7fff001fed30 = v3411;

    // 0x14230ee33: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2892;

    // 0x14230ee55: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3585;

    // 0x14230eed8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3332;

    // 0x14230efd5: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14230effa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v4064;

    // 0x14230f023: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4115;

    // 0x14230f037: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t314;
    *(uint8_t*)0x7fff001fed06 = t315;
    *(uint8_t*)0x7fff001fed05 = t316;
    *(uint8_t*)0x7fff001fed04 = t317;
    *(uint8_t*)0x7fff001fed03 = t318;
    *(uint8_t*)0x7fff001fed02 = t319;
    *(uint8_t*)0x7fff001fed01 = t320;
    *(uint64_t*)0x7fff001fed00 = v3888;

    // 0x14230f073: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4213;

    // 0x14230f0ae: mov qword ptr [rcx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v3932;

    // 0x14230f0c8: cmp r15, rcx
    *(bytes<0>*)<sym> = t321;

    // 0x14230f0ce: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4328;

    // 0x14230f0da: and ecx, ebx
    *(bytes<0>*)<sym> = t322;

    // 0x14230f0df: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t323;
    *(uint8_t*)0x7fff001fedb6 = t324;
    *(uint8_t*)0x7fff001fedb5 = t325;
    *(uint8_t*)0x7fff001fedb4 = t326;
    *(uint8_t*)0x7fff001fedb3 = t327;
    *(uint8_t*)0x7fff001fedb2 = t328;
    *(uint8_t*)0x7fff001fedb1 = t329;
    *(uint64_t*)0x7fff001fedb0 = v4346;

    // 0x14230f1d7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x7a;

    // 0x14230f1e3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4650;

    // 0x14230f22e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4740;

    // 0x14230f23c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x2;
    *(uint8_t*)0x7fff001fed26 = 0x1e;
    *(uint8_t*)0x7fff001fed25 = 0x11;
    *(uint8_t*)0x7fff001fed24 = 0xf5;
    *(uint8_t*)0x7fff001fed23 = 0xd9;
    *(uint8_t*)0x7fff001fed22 = 0xe1;
    *(uint8_t*)0x7fff001fed21 = 0xf2;
    *(uint64_t*)0x7fff001fed20 = v4769;

    // 0x14230f2f7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x80;
    *(uint8_t*)0x7fff001fed5e = 0x13;
    *(uint8_t*)0x7fff001fed5d = 0x11;
    *(uint8_t*)0x7fff001fed5c = 0xfa;
    *(uint8_t*)0x7fff001fed5b = 0x96;
    *(uint8_t*)0x7fff001fed5a = 0x4c;
    *(uint8_t*)0x7fff001fed59 = 0x8e;
    *(uint64_t*)0x7fff001fed58 = v4980;

    // 0x14230f315: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x56;
    *(uint8_t*)0x7fff001fed56 = 0xb0;
    *(uint8_t*)0x7fff001fed55 = 0x4e;
    *(uint8_t*)0x7fff001fed54 = 0xa0;
    *(uint8_t*)0x7fff001fed53 = 0xb4;
    *(uint8_t*)0x7fff001fed52 = 0xa5;
    *(uint8_t*)0x7fff001fed51 = 0xd4;
    *(uint64_t*)0x7fff001fed50 = v5020;

    // 0x14230f338: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5061;

    // 0x14230f38e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5a;
    *(uint8_t*)0x7fff001fed66 = 0x71;
    *(uint8_t*)0x7fff001fed65 = 0xb0;
    *(uint8_t*)0x7fff001fed64 = 0x50;
    *(uint8_t*)0x7fff001fed63 = 0x9d;
    *(uint8_t*)0x7fff001fed62 = 0x4b;
    *(uint8_t*)0x7fff001fed61 = 0x6b;
    *(uint64_t*)0x7fff001fed60 = v5165;

    // 0x14230f3c6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5229;

    // 0x14230f3d7: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x1d;
    *(uint8_t*)0x7fff001fed16 = 0x3e;
    *(uint8_t*)0x7fff001fed15 = 0xde;
    *(uint8_t*)0x7fff001fed14 = 0xfc;
    *(uint8_t*)0x7fff001fed13 = 0x5b;
    *(uint8_t*)0x7fff001fed12 = 0xa8;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v5258;

    // 0x14230f4fd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5598;

    // 0x14230f53e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd4;
    *(uint8_t*)0x7fff001fed46 = 0x70;
    *(uint8_t*)0x7fff001fed45 = 0x9f;
    *(uint8_t*)0x7fff001fed44 = 0x74;
    *(uint8_t*)0x7fff001fed43 = 0x34;
    *(uint8_t*)0x7fff001fed42 = 0x61;
    *(uint8_t*)0x7fff001fed41 = 0xac;
    *(uint64_t*)0x7fff001fed40 = v5687;

    // 0x14230f57f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t330;
    *(uint8_t*)0x7fff001fee06 = t331;
    *(uint8_t*)0x7fff001fee05 = t332;
    *(uint8_t*)0x7fff001fee04 = t333;
    *(uint8_t*)0x7fff001fee03 = t334;
    *(uint8_t*)0x7fff001fee02 = t335;
    *(uint8_t*)0x7fff001fee01 = t336;
    *(uint64_t*)0x7fff001fee00 = v5779;

    // 0x14230f590: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x24;
    *(uint8_t*)0x7fff001fed6e = 0xcc;
    *(uint8_t*)0x7fff001fed6d = 0xe3;
    *(uint8_t*)0x7fff001fed6c = 0x3e;
    *(uint8_t*)0x7fff001fed6b = 0x35;
    *(uint8_t*)0x7fff001fed6a = 0x84;
    *(uint8_t*)0x7fff001fed69 = 0xf4;
    *(uint64_t*)0x7fff001fed68 = v5042;

    // 0x14230f664: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t337;
    *(uint8_t*)0x7fff001fee1e = t338;
    *(uint8_t*)0x7fff001fee1d = t339;
    *(uint8_t*)0x7fff001fee1c = t340;
    *(uint8_t*)0x7fff001fee1b = t341;
    *(uint8_t*)0x7fff001fee1a = t342;
    *(uint8_t*)0x7fff001fee19 = t343;
    *(uint64_t*)0x7fff001fee18 = v6068;

    // 0x14230f706: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5669;

    // 0x14230f735: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6344;

    // 0x14230f74b: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t344;
    *(uint8_t*)0x7fff001fee46 = t345;
    *(uint8_t*)0x7fff001fee45 = t346;
    *(uint8_t*)0x7fff001fee44 = t347;
    *(uint8_t*)0x7fff001fee43 = t348;
    *(uint8_t*)0x7fff001fee42 = t349;
    *(uint8_t*)0x7fff001fee41 = t350;
    *(uint64_t*)0x7fff001fee40 = v6371;

    // 0x14230f752: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v6384;

    // 0x14230f756: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v6305;

    // 0x14230f76c: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6322;

    // 0x14230f77e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6426;

    // 0x14230f794: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6473;

    // 0x14230f7be: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
    *(uint64_t*)0x7fff001feec8 = v6506;

    // 0x14230f844: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v6660;

    // 0x14230f883: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t379;
    *(uint8_t*)0x7fff001fedd6 = t380;
    *(uint8_t*)0x7fff001fedd5 = t381;
    *(uint8_t*)0x7fff001fedd4 = t382;
    *(uint8_t*)0x7fff001fedd3 = t383;
    *(uint8_t*)0x7fff001fedd2 = t384;
    *(uint8_t*)0x7fff001fedd1 = t385;
    *(uint64_t*)0x7fff001fedd0 = v6728;

    // 0x14230f89d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v6752;

    // 0x14230f8ea: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t393;
    *(uint8_t*)0x7fff001fedc6 = t394;
    *(uint8_t*)0x7fff001fedc5 = t395;
    *(uint8_t*)0x7fff001fedc4 = t396;
    *(uint8_t*)0x7fff001fedc3 = t397;
    *(uint8_t*)0x7fff001fedc2 = t398;
    *(uint8_t*)0x7fff001fedc1 = t399;
    *(uint64_t*)0x7fff001fedc0 = v6851;

    // 0x14230f914: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6898;

    // 0x14230f93a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6931;

    // 0x14230f952: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6964;

    // 0x14230fa18: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t400;
    *(uint8_t*)0x7fff001fef36 = t401;
    *(uint8_t*)0x7fff001fef35 = t402;
    *(uint8_t*)0x7fff001fef34 = t403;
    *(uint8_t*)0x7fff001fef33 = t404;
    *(uint8_t*)0x7fff001fef32 = t405;
    *(uint8_t*)0x7fff001fef31 = t406;
    *(uint64_t*)0x7fff001fef30 = v7204;

    // 0x14230fa74: mov qword ptr [r8 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v7281;

    // 0x14230faa5: mov qword ptr [r8 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
    *(uint64_t*)0x7fff001fef40 = v7332;

    // 0x14230faff: mov qword ptr [r8 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v7407;

    // 0x14230fb2d: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v7444;

    // 0x14230fb84: mov qword ptr [r8 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v7511;

    // 0x14230fbae: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v7548;

    // 0x14230fbde: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v7599;

    // 0x14230fc32: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v7732;

    // 0x14230fc9a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v7847;

    // 0x14230fcb5: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7876;

    // 0x140446f2a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x140446f2f;

    // 0x140446f37: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x140446f3b;

    // 0x14023aa24: push r15
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v8137;

    // 0x14023aa26: push r14
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v8113;

    // 0x14023aa28: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8111;

    // 0x14023aa2a: push rsi
    *(uint8_t*)0x7fff001fefdf = t470;
    *(uint8_t*)0x7fff001fefde = t471;
    *(uint8_t*)0x7fff001fefdd = t472;
    *(uint8_t*)0x7fff001fefdc = t473;
    *(uint8_t*)0x7fff001fefdb = t474;
    *(uint8_t*)0x7fff001fefda = t475;
    *(uint8_t*)0x7fff001fefd9 = t476;
    *(uint64_t*)0x7fff001fefd8 = v8121;

    // 0x14023aa2b: push rdi
    *(uint8_t*)0x7fff001fefd7 = t477;
    *(uint8_t*)0x7fff001fefd6 = t478;
    *(uint8_t*)0x7fff001fefd5 = t479;
    *(uint8_t*)0x7fff001fefd4 = t480;
    *(uint8_t*)0x7fff001fefd3 = t481;
    *(uint8_t*)0x7fff001fefd2 = t482;
    *(uint8_t*)0x7fff001fefd1 = t483;
    *(uint64_t*)0x7fff001fefd0 = v8153;

    // 0x14023aa2c: push rbp
    *(uint8_t*)0x7fff001fefcf = t484;
    *(uint8_t*)0x7fff001fefce = t485;
    *(uint8_t*)0x7fff001fefcd = t486;
    *(uint8_t*)0x7fff001fefcc = t487;
    *(uint8_t*)0x7fff001fefcb = t488;
    *(uint8_t*)0x7fff001fefca = t489;
    *(uint8_t*)0x7fff001fefc9 = t490;
    *(uint64_t*)0x7fff001fefc8 = v8143;

    // 0x14023aa2d: push rbx
    *(uint8_t*)0x7fff001fefc7 = t491;
    *(uint8_t*)0x7fff001fefc6 = t492;
    *(uint8_t*)0x7fff001fefc5 = t493;
    *(uint8_t*)0x7fff001fefc4 = t494;
    *(uint8_t*)0x7fff001fefc3 = t495;
    *(uint8_t*)0x7fff001fefc2 = t496;
    *(uint8_t*)0x7fff001fefc1 = t497;
    *(uint64_t*)0x7fff001fefc0 = v8151;

    // 0x14023aa96: call 0x14027c200
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x23;
    *(uint8_t*)0x7fff001fef89 = 0xaa;
    *(uint64_t*)0x7fff001fef88 = 0x14023aa9b;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t498;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t499;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fef87 = t500;
    *(uint8_t*)0x7fff001fef86 = t501;
    *(uint8_t*)0x7fff001fef85 = t502;
    *(uint8_t*)0x7fff001fef84 = t503;
    *(uint8_t*)0x7fff001fef83 = t504;
    *(uint8_t*)0x7fff001fef82 = t505;
    *(uint8_t*)0x7fff001fef81 = t506;
    *(uint64_t*)0x7fff001fef80 = v8273;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x27;
    *(uint8_t*)0x7fff001fef79 = 0xc3;
    *(uint64_t*)0x7fff001fef78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef77 = 0x1;
    *(uint8_t*)0x7fff001fef76 = 0x1;
    *(uint8_t*)0x7fff001fef75 = 0x1;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x1;
    *(uint8_t*)0x7fff001fef72 = 0x1;
    *(uint8_t*)0x7fff001fef71 = 0x1;
    *(uint64_t*)0x7fff001fef70 = v8386;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef6f = t507;
    *(uint8_t*)0x7fff001fef6e = t508;
    *(uint8_t*)0x7fff001fef6d = t509;
    *(uint8_t*)0x7fff001fef6c = t510;
    *(uint8_t*)0x7fff001fef6b = t511;
    *(uint8_t*)0x7fff001fef6a = t512;
    *(uint8_t*)0x7fff001fef69 = t513;
    *(uint64_t*)0x7fff001fef68 = v8368;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8388;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x7f;
    *(uint8_t*)0x7fff001fef5c = 0xff;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xef;
    *(uint64_t*)0x7fff001fef58 = v8359;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x7f;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x1f;
    *(uint8_t*)0x7fff001fef51 = 0xef;
    *(uint64_t*)0x7fff001fef50 = v8382;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x27;
    *(uint8_t*)0x7fff001fef19 = 0xc3;
    *(uint64_t*)0x7fff001fef18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef17 = t514;
    *(uint8_t*)0x7fff001fef16 = t515;
    *(uint8_t*)0x7fff001fef15 = t516;
    *(uint8_t*)0x7fff001fef14 = t517;
    *(uint8_t*)0x7fff001fef13 = t518;
    *(uint8_t*)0x7fff001fef12 = t519;
    *(uint8_t*)0x7fff001fef11 = t520;
    *(uint64_t*)0x7fff001fef10 = v8335;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x3;
    *(uint8_t*)0x7fff001fef01 = 0x6;
    *(uint32_t*)0x7fff001fef00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef07 = 0x2;
    *(uint8_t*)0x7fff001fef06 = 0x10;
    *(uint8_t*)0x7fff001fef05 = 0x8;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint32_t*)0x7fff001fef04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef0b = 0x7f;
    *(uint8_t*)0x7fff001fef0a = 0xba;
    *(uint8_t*)0x7fff001fef09 = 0xe3;
    *(uint32_t*)0x7fff001fef08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef0f = 0xbf;
    *(uint8_t*)0x7fff001fef0e = 0xeb;
    *(uint8_t*)0x7fff001fef0d = 0xfb;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint32_t*)0x7fff001fef0c = 0xbfebfbff;
```
