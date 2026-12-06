# Devirtualized pseudocode — chain bdll_1803c706d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c706d` |
| seed | `0xe322ef1b3ad740e4` |
| insns_emulated | `4000` |
| expected_insns | `1297` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681aef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1244 |
| raw mem_writes | 6842 |
| stmts after lifting | 3030 |
| constant-only writes before fold | 1853 |
| constant-only writes after fold  | 1853 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1123 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681af1
```

## CSE common sub-expressions

```
    t1 = (v2986 + v2967)
    t2 = zext<?>(v4077)
    t3 = (0x8 + v4758)
    t4 = (v4762 & v4760)
    t5 = (v4795 >> 0x29)
    t6 = zext<?>(v4812)
    t7 = (v4813 << 0x29)
    t8 = (v4821 | v4764)
    t9 = (v4837 + v4758)
   t10 = (v4846 - v4828)
   t11 = (v4862 + v4854)
   t12 = (v4906 - v4878)
   t13 = (v4899 - v4878)
   t14 = (v4964 + v4957)
   t15 = (v7066 ^ v7062)
   t16 = (v7068 * v7062)
   t17 = (v7079 >> 0x3c)
   t18 = (v7088 >> 0x20)
   t19 = (v7090 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
   t20 = (v7097 ^ v7075)
   t21 = (v7149 * v7062)
   t22 = (v7162 ^ v7160)
   t23 = (v7164 * v7160)
   t24 = (v7175 >> 0x3c)
   t25 = (v7184 >> 0x20)
   t26 = (v7186 >> (zext<64>(extract<7:0>(v7177)) & 0x3f))
   t27 = (v7193 ^ v7171)
   t28 = (v7200 * v7160)
   t29 = (v7156 ^ v7207)
   t30 = concat(0x0, ((v7261 == 1) ? 0x1 : 0x0))
   t31 = (v7280 ^ v7278)
   t32 = (v7282 * v7278)
   t33 = (v7293 >> 0x3c)
   t34 = (v7302 >> 0x20)
   t35 = (v7304 >> (zext<64>(extract<7:0>(v7295)) & 0x3f))
   t36 = (v7311 ^ v7289)
   t37 = (v7318 * v7278)
   t38 = (v7325 ^ v7207)
   t39 = concat(0x0, ((v7344 == 1) ? 0x1 : 0x0))
   t40 = (v7398 ^ v7396)
   t41 = (v7400 * v7396)
   t42 = (v7411 >> 0x3c)
   t43 = (v7420 >> 0x20)
   t44 = (v7422 >> (zext<64>(extract<7:0>(v7413)) & 0x3f))
   t45 = (v7429 ^ v7407)
   t46 = (v7453 * v7396)
   t47 = zext<?>(v7464)
   t48 = concat(extract<63:8>(v7465), (((v7261 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v7465), 0x0)
   t50 = (v7460 ^ v7207)
   t51 = concat(0x0, ((v7503 == 1) ? 0x1 : 0x0))
   t52 = (v7509 ^ v7507)
   t53 = (v7511 * v7507)
   t54 = (v7522 >> 0x3c)
   t55 = (v7531 >> 0x20)
   t56 = (v7533 >> (zext<64>(extract<7:0>(v7524)) & 0x3f))
   t57 = (v7540 ^ v7518)
   t58 = (v7547 * v7507)
   t59 = (v7554 ^ v7207)
   t60 = (v7610 + v7602)
   t61 = (v7725 - v7064)
   t62 = (v7741 - v7064)
   t63 = (v7897 + v7943)
   t64 = (v8035 - v8037)
   t65 = (v8074 - v8072)
   t66 = (v8106 - v8072)
   t67 = (v8158 - v7943)
   t68 = (v8359 - v8361)
   t69 = (v8394 - v8396)
   t70 = concat(0x0, (((v7503 == 1) ? 0x1 : 0x0) & ((v7344 == 1) ? 0x1 : 0x0)))
   t71 = -(v8522)
   t72 = -(v8538)
   t73 = -(v8840)
   t74 = (v9131 - v9129)
   t75 = (v9261 + v7558)
   t76 = (v9714 * v9712)
   t77 = (v9720 >> 0x20)
   t78 = (v9729 >> 0x3c)
   t79 = (v9722 >> (zext<64>(extract<7:0>(v9731)) & 0x3f))
   t80 = (v9716 ^ v9738)
   t81 = (v9776 * v9712)
   t82 = (v9783 ^ v9550)
   t83 = (v9838 * v9787)
   t84 = (v9844 ^ v9840)
   t85 = zext<?>(v9866)
   t86 = (v9876 * v9787)
   t87 = (v9882 ^ v9878)
   t88 = (((~(v9931) & ~(v9935)) == 1) ? v9884 : v9927)
   t89 = (v9939 * v9787)
   t90 = (v9945 ^ v9550)
   t91 = (v9958 ^ v9941)
   t92 = (v9972 * v9787)
   t93 = (v9978 - v9974)
   t94 = extract<63:56>(v2059)
   t95 = extract<55:48>(v2059)
   t96 = extract<47:40>(v2059)
   t97 = extract<39:32>(v2059)
   t98 = extract<31:24>(v2059)
   t99 = extract<23:16>(v2059)
  t100 = extract<15:8>(v2059)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2049)
  t123 = extract<55:48>(v2049)
  t124 = extract<47:40>(v2049)
  t125 = extract<39:32>(v2049)
  t126 = extract<31:24>(v2049)
  t127 = extract<23:16>(v2049)
  t128 = extract<15:8>(v2049)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2054)
  t137 = extract<55:48>(v2054)
  t138 = extract<47:40>(v2054)
  t139 = extract<39:32>(v2054)
  t140 = extract<31:24>(v2054)
  t141 = extract<23:16>(v2054)
  t142 = extract<15:8>(v2054)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2247)
  t151 = extract<55:48>(v2247)
  t152 = extract<47:40>(v2247)
  t153 = extract<39:32>(v2247)
  t154 = extract<31:24>(v2247)
  t155 = extract<23:16>(v2247)
  t156 = extract<15:8>(v2247)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2053)
  t165 = extract<55:48>(v2053)
  t166 = extract<47:40>(v2053)
  t167 = extract<39:32>(v2053)
  t168 = extract<31:24>(v2053)
  t169 = extract<23:16>(v2053)
  t170 = extract<15:8>(v2053)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2988)
  t179 = extract<55:48>(v2988)
  t180 = extract<47:40>(v2988)
  t181 = extract<39:32>(v2988)
  t182 = extract<31:24>(v2988)
  t183 = extract<23:16>(v2988)
  t184 = extract<15:8>(v2988)
  t185 = extract<63:56>(v3917)
  t186 = extract<55:48>(v3917)
  t187 = extract<47:40>(v3917)
  t188 = extract<39:32>(v3917)
  t189 = extract<31:24>(v3917)
  t190 = extract<23:16>(v3917)
  t191 = extract<15:8>(v3917)
  t192 = extract<63:56>(v3930)
  t193 = extract<55:48>(v3930)
  t194 = extract<47:40>(v3930)
  t195 = extract<39:32>(v3930)
  t196 = extract<31:24>(v3930)
  t197 = extract<23:16>(v3930)
  t198 = extract<15:8>(v3930)
  t199 = extract<63:56>(v3956)
  t200 = extract<55:48>(v3956)
  t201 = extract<47:40>(v3956)
  t202 = extract<39:32>(v3956)
  t203 = extract<31:24>(v3956)
  t204 = extract<23:16>(v3956)
  t205 = extract<15:8>(v3956)
  t206 = extract<63:56>(v3969)
  t207 = extract<55:48>(v3969)
  t208 = extract<47:40>(v3969)
  t209 = extract<39:32>(v3969)
  t210 = extract<31:24>(v3969)
  t211 = extract<23:16>(v3969)
  t212 = extract<15:8>(v3969)
  t213 = extract<63:56>(v3982)
  t214 = extract<55:48>(v3982)
  t215 = extract<47:40>(v3982)
  t216 = extract<39:32>(v3982)
  t217 = extract<31:24>(v3982)
  t218 = extract<23:16>(v3982)
  t219 = extract<15:8>(v3982)
  t220 = extract<63:56>(v3995)
  t221 = extract<55:48>(v3995)
  t222 = extract<47:40>(v3995)
  t223 = extract<39:32>(v3995)
  t224 = extract<31:24>(v3995)
  t225 = extract<23:16>(v3995)
  t226 = extract<15:8>(v3995)
  t227 = extract<63:56>(v4008)
  t228 = extract<55:48>(v4008)
  t229 = extract<47:40>(v4008)
  t230 = extract<39:32>(v4008)
  t231 = extract<31:24>(v4008)
  t232 = extract<23:16>(v4008)
  t233 = extract<15:8>(v4008)
  t234 = extract<63:56>(v4021)
  t235 = extract<55:48>(v4021)
  t236 = extract<47:40>(v4021)
  t237 = extract<39:32>(v4021)
  t238 = extract<31:24>(v4021)
  t239 = extract<23:16>(v4021)
  t240 = extract<15:8>(v4021)
  t241 = extract<63:56>(v4060)
  t242 = extract<55:48>(v4060)
  t243 = extract<47:40>(v4060)
  t244 = extract<39:32>(v4060)
  t245 = extract<31:24>(v4060)
  t246 = extract<23:16>(v4060)
  t247 = extract<15:8>(v4060)
  t248 = concat(v1159, v1157, v1155, v1153)
  t249 = extract<63:56>(v4078)
  t250 = extract<55:48>(v4078)
  t251 = extract<47:40>(v4078)
  t252 = extract<39:32>(v4078)
  t253 = (v4764 - 0x8)
  t254 = (extract<31:0>(v4797) + zext<?>(v4806))
  t255 = extract<63:56>(v4878)
  t256 = extract<55:48>(v4878)
  t257 = extract<47:40>(v4878)
  t258 = extract<39:32>(v4878)
  t259 = extract<31:24>(v4878)
  t260 = extract<23:16>(v4878)
  t261 = extract<15:8>(v4878)
  t262 = (v7239 - v7246)
  t263 = (v7329 - v7336)
  t264 = extract<31:0>(v7265)
  t265 = (v7481 - v7488)
  t266 = extract<63:56>(v7558)
  t267 = extract<55:48>(v7558)
  t268 = extract<47:40>(v7558)
  t269 = extract<39:32>(v7558)
  t270 = extract<31:24>(v7558)
  t271 = extract<23:16>(v7558)
  t272 = extract<15:8>(v7558)
  t273 = extract<63:56>(v7784)
  t274 = extract<55:48>(v7784)
  t275 = extract<47:40>(v7784)
  t276 = extract<39:32>(v7784)
  t277 = extract<31:24>(v7784)
  t278 = extract<23:16>(v7784)
  t279 = extract<15:8>(v7784)
  t280 = extract<63:56>(v8053)
  t281 = extract<55:48>(v8053)
  t282 = extract<47:40>(v8053)
  t283 = extract<39:32>(v8053)
  t284 = extract<31:24>(v8053)
  t285 = extract<23:16>(v8053)
  t286 = extract<15:8>(v8053)
  t287 = extract<63:56>(v8120)
  t288 = extract<55:48>(v8120)
  t289 = extract<47:40>(v8120)
  t290 = extract<39:32>(v8120)
  t291 = extract<31:24>(v8120)
  t292 = extract<23:16>(v8120)
  t293 = extract<15:8>(v8120)
  t294 = extract<63:56>(v8139)
  t295 = extract<55:48>(v8139)
  t296 = extract<47:40>(v8139)
  t297 = extract<39:32>(v8139)
  t298 = extract<31:24>(v8139)
  t299 = extract<23:16>(v8139)
  t300 = extract<15:8>(v8139)
  t301 = extract<63:56>(v8176)
  t302 = extract<55:48>(v8176)
  t303 = extract<47:40>(v8176)
  t304 = extract<39:32>(v8176)
  t305 = extract<31:24>(v8176)
  t306 = extract<23:16>(v8176)
  t307 = extract<15:8>(v8176)
  t308 = extract<63:56>(v8375)
  t309 = extract<55:48>(v8375)
  t310 = extract<47:40>(v8375)
  t311 = extract<39:32>(v8375)
  t312 = extract<31:24>(v8375)
  t313 = extract<23:16>(v8375)
  t314 = extract<15:8>(v8375)
  t315 = extract<63:56>(v8410)
  t316 = extract<55:48>(v8410)
  t317 = extract<47:40>(v8410)
  t318 = extract<39:32>(v8410)
  t319 = extract<31:24>(v8410)
  t320 = extract<23:16>(v8410)
  t321 = extract<15:8>(v8410)
  t322 = extract<63:56>(v8897)
  t323 = extract<55:48>(v8897)
  t324 = extract<47:40>(v8897)
  t325 = extract<39:32>(v8897)
  t326 = extract<31:24>(v8897)
  t327 = extract<23:16>(v8897)
  t328 = extract<15:8>(v8897)
  t329 = extract<63:56>(v8910)
  t330 = extract<55:48>(v8910)
  t331 = extract<47:40>(v8910)
  t332 = extract<39:32>(v8910)
  t333 = extract<31:24>(v8910)
  t334 = extract<23:16>(v8910)
  t335 = extract<15:8>(v8910)
  t336 = extract<63:56>(v8947)
  t337 = extract<55:48>(v8947)
  t338 = extract<47:40>(v8947)
  t339 = extract<39:32>(v8947)
  t340 = extract<31:24>(v8947)
  t341 = extract<23:16>(v8947)
  t342 = extract<15:8>(v8947)
  t343 = extract<63:56>(v8960)
  t344 = extract<55:48>(v8960)
  t345 = extract<47:40>(v8960)
  t346 = extract<39:32>(v8960)
  t347 = extract<31:24>(v8960)
  t348 = extract<23:16>(v8960)
  t349 = extract<15:8>(v8960)
  t350 = extract<63:56>(v8973)
  t351 = extract<55:48>(v8973)
  t352 = extract<47:40>(v8973)
  t353 = extract<39:32>(v8973)
  t354 = extract<31:24>(v8973)
  t355 = extract<23:16>(v8973)
  t356 = extract<15:8>(v8973)
  t357 = extract<63:56>(v8999)
  t358 = extract<55:48>(v8999)
  t359 = extract<47:40>(v8999)
  t360 = extract<39:32>(v8999)
  t361 = extract<31:24>(v8999)
  t362 = extract<23:16>(v8999)
  t363 = extract<15:8>(v8999)
  t364 = extract<63:56>(v9012)
  t365 = extract<55:48>(v9012)
  t366 = extract<47:40>(v9012)
  t367 = extract<39:32>(v9012)
  t368 = extract<31:24>(v9012)
  t369 = extract<23:16>(v9012)
  t370 = extract<15:8>(v9012)
  t371 = extract<63:56>(v9110)
  t372 = extract<55:48>(v9110)
  t373 = extract<47:40>(v9110)
  t374 = extract<39:32>(v9110)
  t375 = extract<63:56>(v9145)
  t376 = extract<55:48>(v9145)
  t377 = extract<47:40>(v9145)
  t378 = extract<39:32>(v9145)
  t379 = extract<31:24>(v9145)
  t380 = extract<23:16>(v9145)
  t381 = extract<15:8>(v9145)
  t382 = extract<63:56>(v9544)
  t383 = extract<55:48>(v9544)
  t384 = extract<47:40>(v9544)
  t385 = extract<39:32>(v9544)
  t386 = extract<31:24>(v9544)
  t387 = extract<23:16>(v9544)
  t388 = extract<15:8>(v9544)
  t389 = extract<63:56>(v9548)
  t390 = extract<55:48>(v9548)
  t391 = extract<47:40>(v9548)
  t392 = extract<39:32>(v9548)
  t393 = extract<31:24>(v9548)
  t394 = extract<23:16>(v9548)
  t395 = extract<15:8>(v9548)
  t396 = extract<63:56>(v9568)
  t397 = extract<55:48>(v9568)
  t398 = extract<47:40>(v9568)
  t399 = extract<39:32>(v9568)
  t400 = extract<31:24>(v9568)
  t401 = extract<23:16>(v9568)
  t402 = extract<15:8>(v9568)
  t403 = extract<63:56>(v9564)
  t404 = extract<55:48>(v9564)
  t405 = extract<47:40>(v9564)
  t406 = extract<39:32>(v9564)
  t407 = extract<31:24>(v9564)
  t408 = extract<23:16>(v9564)
  t409 = extract<15:8>(v9564)
  t410 = extract<63:56>(v9522)
  t411 = extract<55:48>(v9522)
  t412 = extract<47:40>(v9522)
  t413 = extract<39:32>(v9522)
  t414 = extract<31:24>(v9522)
  t415 = extract<23:16>(v9522)
  t416 = extract<15:8>(v9522)
  t417 = extract<63:56>(v9578)
  t418 = extract<55:48>(v9578)
  t419 = extract<47:40>(v9578)
  t420 = extract<39:32>(v9578)
  t421 = extract<31:24>(v9578)
  t422 = extract<23:16>(v9578)
  t423 = extract<15:8>(v9578)
  t424 = extract<63:56>(v9556)
  t425 = extract<55:48>(v9556)
  t426 = extract<47:40>(v9556)
  t427 = extract<39:32>(v9556)
  t428 = extract<31:24>(v9556)
  t429 = extract<23:16>(v9556)
  t430 = extract<15:8>(v9556)
  t431 = extract<63:56>(v9704)
  t432 = extract<55:48>(v9704)
  t433 = extract<47:40>(v9704)
  t434 = extract<39:32>(v9704)
  t435 = extract<31:24>(v9704)
  t436 = extract<23:16>(v9704)
  t437 = extract<15:8>(v9704)
  t438 = extract<31:0>(v9846)
  t439 = -(v9893)
  t440 = extract<63:56>(v9550)
  t441 = extract<55:48>(v9550)
  t442 = extract<47:40>(v9550)
  t443 = extract<39:32>(v9550)
  t444 = extract<31:24>(v9550)
  t445 = extract<23:16>(v9550)
  t446 = extract<15:8>(v9550)
  t447 = extract<7:0>(v9974)
  t448 = (0x2 * extract<7:0>(v9974))
  t449 = (0x3 * extract<7:0>(v9974))
  t450 = (0x4 * extract<7:0>(v9974))
  t451 = (0x5 * extract<7:0>(v9974))
  t452 = (0x6 * extract<7:0>(v9974))
  t453 = (0x7 * extract<7:0>(v9974))
  t454 = (0x8 * extract<7:0>(v9974))
  t455 = (0x9 * extract<7:0>(v9974))
  t456 = (0xa * extract<7:0>(v9974))
  t457 = (0xb * extract<7:0>(v9974))
  t458 = (0xc * extract<7:0>(v9974))
  t459 = (0xd * extract<7:0>(v9974))
  t460 = (0xe * extract<7:0>(v9974))
  t461 = (0xf * extract<7:0>(v9974))
  t462 = (0x10 * extract<7:0>(v9974))
  t463 = (0x11 * extract<7:0>(v9974))
  t464 = (0x12 * extract<7:0>(v9974))
  t465 = (0x13 * extract<7:0>(v9974))
  t466 = (0x14 * extract<7:0>(v9974))
  t467 = (0x15 * extract<7:0>(v9974))
  t468 = (0x16 * extract<7:0>(v9974))
  t469 = (0x17 * extract<7:0>(v9974))
  t470 = (0x18 * extract<7:0>(v9974))
  t471 = (0x19 * extract<7:0>(v9974))
  t472 = (0x1a * extract<7:0>(v9974))
  t473 = (0x1b * extract<7:0>(v9974))
  t474 = (0x1c * extract<7:0>(v9974))
  t475 = (0x1d * extract<7:0>(v9974))
  t476 = (0x1e * extract<7:0>(v9974))
  t477 = (0x1f * extract<7:0>(v9974))
  t478 = (0x20 * extract<7:0>(v9974))
  t479 = (0x21 * extract<7:0>(v9974))
  t480 = (0x22 * extract<7:0>(v9974))
  t481 = (0x23 * extract<7:0>(v9974))
  t482 = (0x24 * extract<7:0>(v9974))
  t483 = (0x25 * extract<7:0>(v9974))
  t484 = (0x26 * extract<7:0>(v9974))
  t485 = (0x27 * extract<7:0>(v9974))
  t486 = (0x28 * extract<7:0>(v9974))
  t487 = (0x29 * extract<7:0>(v9974))
  t488 = (0x2a * extract<7:0>(v9974))
  t489 = (0x2b * extract<7:0>(v9974))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18097b129: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806742bf: mov rbp, rsp
    rbp = v2770;

    // 0x1806742c9: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1806742e0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18067432c: mov rcx, rdx
    rcx = v2875;

    // 0x18067432f: mov r9, rdx
    r9 = v2875;

    // 0x18067434a: add rdx, rax
    rdx = v2867;

    // 0x18067436b: mov rcx, rax
    rcx = v2935;

    // 0x180674375: mov rdx, rsi
    rdx = v2944;

    // 0x180674382: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18067438a: add rax, rdx
    rax = t1;

    // 0x180674394: mov rax, r9
    rax = v2879;

    // 0x1806743df: mov rax, r10
    rax = v2792;

    // 0x1806743e5: mov rsi, rax
    rsi = v3114;

    // 0x1806743e8: mov rdx, r10
    rdx = v2792;

    // 0x180674504: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180674520: mov rsi, rax
    rsi = v3627;

    // 0x180674523: mov r8, rax
    r8 = v3627;

    // 0x180674526: xor rsi, rdx
    rsi = v3629;

    // 0x18067452d: mov rcx, rsi
    rcx = v3642;

    // 0x180674534: mov rax, rsi
    rax = v3642;

    // 0x18067454f: mov r12, r8
    r12 = v3633;

    // 0x180674552: mov r9, r8
    r9 = v3633;

    // 0x180674559: xor r12, rdi
    r12 = v3671;

    // 0x180674560: mov rcx, r12
    rcx = v3706;

    // 0x180674567: mov r8, r12
    r8 = v3706;

    // 0x18067456e: shr r8, cl
    r8 = v3721;

    // 0x180674582: mov rdx, r8
    rdx = v3753;

    // 0x1806745a0: mov rsi, r9
    rsi = v3686;

    // 0x1806745a3: xor rsi, rax
    rsi = v3786;

    // 0x1806745aa: mov rcx, rsi
    rcx = v3797;

    // 0x1806745b1: mov rdi, rsi
    rdi = v3797;

    // 0x1806745fe: or rcx, r8
    rcx = v3779;

    // 0x180674601: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x18067460f: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180674619: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x180674624: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x18067462f: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18067463a: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180674645: mov rcx, qword ptr [rax + 0xb8]
    rcx = v2054;

    // 0x180674653: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x180674661: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18067466f: mov rcx, qword ptr [rax + 0x120]
    rcx = v2058;

    // 0x18067467d: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x1806746a7: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x1806746bf: mov rax, qword ptr [rbp - 0x18]
    rax = v2914;

    // 0x1806746c3: mov ecx, dword ptr [rcx + rax]
    rcx = t2;

    // 0x1806746cd: mov rax, qword ptr [rbp - 0x70]
    rax = v3061;

    // 0x1806746d1: mov rdx, qword ptr [rbp - 8]
    rdx = v3036;

    // 0x1806746e6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3633;

    // 0x1806746ea: xor rdx, r8
    rdx = v4104;

    // 0x1806746f1: mov rcx, rdx
    rcx = v4115;

    // 0x1806746f8: mov rax, rdx
    rax = v4115;

    // 0x180674709: mov r15, qword ptr [rbp - 0x60]
    r15 = v3193;

    // 0x18067473d: imul rax, rdx
    rax = v4216;

    // 0x18067474b: mov r14, qword ptr [rbp - 0x38]
    r14 = v2807;

    // 0x18067476f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2835;

    // 0x180674776: or r8, rcx
    r8 = v4268;

    // 0x180674779: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3009;

    // 0x180674784: imul rdi, r8
    rdi = v4281;

    // 0x180674788: mov r15, qword ptr [rbp - 0x40]
    r15 = v2792;

    // 0x1806747a4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3125;

    // 0x1806747c7: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3108;

    // 0x1806747cf: add r12, rsi
    r12 = v4387;

    // 0x1806747d9: mov rax, qword ptr [rbp - 0x30]
    rax = v3331;

    // 0x1806747dd: mov rax, qword ptr [rax + rdx]
    rax = v4146;

    // 0x1806747e8: mov rax, qword ptr [rbp - 0x68]
    rax = v3398;

    // 0x1806747ec: mov rax, qword ptr [rax + rdx]
    rax = v4146;

    // 0x1806747f7: mov rax, qword ptr [r13 + rdx]
    rax = v4146;

    // 0x180674803: mov rax, qword ptr [r11 + rdx]
    rax = v4146;

    // 0x18067480b: mov rax, qword ptr [r10 + rdx]
    rax = v4146;

    // 0x18067481d: mov rax, qword ptr [rax + r12]
    rax = v4146;

    // 0x18067482f: mov r11, r14
    r11 = v4224;

    // 0x180674845: mov r14, qword ptr [rbp - 0x18]
    r14 = v4198;

    // 0x180674849: imul r9, r14
    r9 = v4516;

    // 0x180674854: imul rdi, r8
    rdi = v4532;

    // 0x18067486c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3121;

    // 0x180674873: mov r10, qword ptr [rbp - 0x10]
    r10 = v3125;

    // 0x18067489b: add rdx, rax
    rdx = v4638;

    // 0x1806748b2: mov rsi, r15
    rsi = v4293;

    // 0x1806748cf: imul rax, r14
    rax = v4700;

    // 0x1806748e1: mov rsi, r10
    rsi = v4723;

    // 0x1806748ea: imul rsi, r8
    rsi = v4735;

    // 0x1806748f2: mov rax, qword ptr [rbp - 0xb8]
    rax = v4008;

    // 0x1806748f9: lea rsi, [rax + 8]
    rsi = t3;

    // 0x180674907: and rdi, rsi
    rdi = t4;

    // 0x18067491f: mov rsi, rax
    rsi = v4758;

    // 0x180674922: shr rsi, 0x29
    rsi = t5;

    // 0x18067492a: adc esi, 0
    rsi = t6;

    // 0x18067492d: shl rsi, 0x29
    rsi = t7;

    // 0x180674931: or rsi, rdi
    rsi = t8;

    // 0x180674941: mov rbx, r11
    rbx = v4497;

    // 0x180674944: add rdi, rax
    rdi = t9;

    // 0x180674947: sub rdi, rsi
    rdi = t10;

    // 0x180674954: add rax, rdi
    rax = t11;

    // 0x180674957: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2865;

    // 0x18067495f: add rax, rsi
    rax = v4828;

    // 0x180674973: mov r13, r10
    r13 = v4723;

    // 0x180674976: sub r13, rax
    r13 = t12;

    // 0x180674979: mov r8, qword ptr [rbp - 8]
    r8 = v4255;

    // 0x180674981: mov r14, r13
    r14 = v4918;

    // 0x18067498e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3125;

    // 0x18067499f: mov r11, qword ptr [rsi + rdx]
    r11 = v4146;

    // 0x1806749a7: sub r9, rax
    r9 = t13;

    // 0x1806749aa: add r9, rcx
    r9 = t14;

    // 0x1806749ad: mov r10, r9
    r10 = v4972;

    // 0x1806749bd: mov r12, qword ptr [rbp - 0x20]
    r12 = v3009;

    // 0x1806749c1: mov rsi, r12
    rsi = v4991;

    // 0x1806749da: mov r9, qword ptr [rbp - 0x78]
    r9 = v3108;

    // 0x1806749e4: imul rax, rcx
    rax = v5005;

    // 0x180674a0d: mov r13, rbx
    r13 = v4844;

    // 0x180674a34: add rsi, rcx
    rsi = v5074;

    // 0x180674a58: mov rax, r12
    rax = v4991;

    // 0x180674a5e: sub rax, rdx
    rax = v5153;

    // 0x180674a71: add rsi, rdx
    rsi = v5179;

    // 0x180674a78: add rsi, rcx
    rsi = v5187;

    // 0x180674a82: sub r10, r14
    r10 = v4980;

    // 0x180674aa3: mov rcx, r11
    rcx = v4955;

    // 0x180674aae: mov r11, qword ptr [rbp - 0x30]
    r11 = v4482;

    // 0x180674ab8: mov rsi, r11
    rsi = v5265;

    // 0x180674ac1: mov r14, rcx
    r14 = v5252;

    // 0x180674ad2: mov rdi, rsi
    rdi = v5277;

    // 0x180674ad5: mov rax, rsi
    rax = v5277;

    // 0x180674b05: or rdx, r14
    rdx = v5400;

    // 0x180674b0e: mov r15, rax
    r15 = v5325;

    // 0x180674b63: or rsi, r8
    rsi = v5557;

    // 0x180674b7a: sub rax, rsi
    rax = v5584;

    // 0x180674b8a: mov rax, rsi
    rax = v5564;

    // 0x180674b9d: mov r15, qword ptr [rbp - 0x18]
    r15 = v4198;

    // 0x180674ba1: imul rdx, r15
    rdx = v5601;

    // 0x180674ba8: mov r14, qword ptr [rbp - 0x48]
    r14 = v2865;

    // 0x180674bc0: sub rax, rsi
    rax = v5658;

    // 0x180674bd0: add rsi, rbx
    rsi = v5243;

    // 0x180674be5: add rax, rdx
    rax = v5694;

    // 0x180674bf9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3614;

    // 0x180674c00: mov rax, rdx
    rax = v5727;

    // 0x180674c03: xor rax, rdi
    rax = v5725;

    // 0x180674c0a: mov rcx, rax
    rcx = v5738;

    // 0x180674c11: mov rsi, rax
    rsi = v5738;

    // 0x180674c28: mov r8, rdx
    r8 = v5727;

    // 0x180674c2b: mov r11, rdx
    r11 = v5727;

    // 0x180674c2e: xor r8, rax
    r8 = v5774;

    // 0x180674c35: mov rcx, r8
    rcx = v5787;

    // 0x180674c3c: mov rdx, r8
    rdx = v5787;

    // 0x180674c5e: mov rdi, r11
    rdi = v5778;

    // 0x180674c61: xor rdi, rax
    rdi = v5838;

    // 0x180674c68: mov rcx, rdi
    rcx = v5849;

    // 0x180674c6f: mov r8, rdi
    r8 = v5849;

    // 0x180674ca7: mov rdi, r11
    rdi = v5778;

    // 0x180674caa: xor rdi, rsi
    rdi = v5915;

    // 0x180674cb1: mov rcx, rdi
    rcx = v5926;

    // 0x180674cb8: mov r8, rdi
    r8 = v5926;

    // 0x180674ce5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4708;

    // 0x180674cfe: mov r8, r11
    r8 = v5778;

    // 0x180674d01: xor r8, rdi
    r8 = v6004;

    // 0x180674d08: mov rcx, r8
    rcx = v6015;

    // 0x180674d0f: mov r10, r8
    r10 = v6015;

    // 0x180674d1f: mov r9, qword ptr [rbp - 0x80]
    r9 = v4743;

    // 0x180674d44: mov r8, rcx
    r8 = v6088;

    // 0x180674d51: mov r9, qword ptr [rbp - 0x10]
    r9 = v5252;

    // 0x180674d55: mov rdx, r9
    rdx = v6094;

    // 0x180674d5f: mov rcx, rdx
    rcx = v6105;

    // 0x180674d66: mov rdi, rdx
    rdi = v6105;

    // 0x180674d8b: mov rsi, r9
    rsi = v6094;

    // 0x180674d95: mov rcx, rsi
    rcx = v6174;

    // 0x180674d9c: mov rax, rsi
    rax = v6174;

    // 0x180674dd4: mov rdi, r9
    rdi = v6094;

    // 0x180674dd7: mov r10, r9
    r10 = v6094;

    // 0x180674de1: mov rcx, rdi
    rcx = v6267;

    // 0x180674de8: mov r8, rdi
    r8 = v6267;

    // 0x180674e09: mov r9, rcx
    r9 = v6316;

    // 0x180674e1d: mov rdi, r10
    rdi = v6258;

    // 0x180674e27: mov rcx, rdi
    rcx = v6347;

    // 0x180674e2e: mov r8, rdi
    r8 = v6347;

    // 0x180674e61: mov rsi, rax
    rsi = v6435;

    // 0x180674e6e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3633;

    // 0x180674e72: xor rdi, rax
    rdi = v6439;

    // 0x180674e79: mov rcx, rdi
    rcx = v6450;

    // 0x180674e80: mov rdx, rdi
    rdx = v6450;

    // 0x180674e91: mov r9, r15
    r9 = v5629;

    // 0x180674eb4: sub rcx, r12
    rcx = v6535;

    // 0x180674ec6: sub rdx, r14
    rdx = v6528;

    // 0x180674ee0: mov rdi, r11
    rdi = v5778;

    // 0x180674ee3: xor rdi, rdx
    rdi = v6591;

    // 0x180674eea: mov rcx, rdi
    rcx = v6602;

    // 0x180674ef1: mov rsi, rdi
    rsi = v6602;

    // 0x180674f05: mov r10, r11
    r10 = v5778;

    // 0x180674f08: xor r10, r8
    r10 = v6631;

    // 0x180674f0f: mov rcx, r10
    rcx = v6642;

    // 0x180674f16: mov rax, r10
    rax = v6642;

    // 0x180674f48: mov rdi, r11
    rdi = v5778;

    // 0x180674f4b: xor rdi, rsi
    rdi = v6709;

    // 0x180674f52: mov rcx, rdi
    rcx = v6720;

    // 0x180674f59: mov r8, rdi
    r8 = v6720;

    // 0x180674f85: mov r15, qword ptr [rbp - 0x38]
    r15 = v2807;

    // 0x180674f8c: mov r9, qword ptr [rbp - 8]
    r9 = v4255;

    // 0x180674f97: add r14, rbx
    r14 = v6776;

    // 0x180674fa4: sub r12, r14
    r12 = v6823;

    // 0x180674fc2: mov rdi, r11
    rdi = v5778;

    // 0x180674fc5: xor rdi, rsi
    rdi = v6854;

    // 0x180674fcc: mov rcx, rdi
    rcx = v6865;

    // 0x180674fd3: mov r10, rdi
    r10 = v6865;

    // 0x180674fe4: mov rsi, r9
    rsi = v6795;

    // 0x180674fff: mov r9, rdx
    r9 = v6938;

    // 0x180675010: mov rdi, r11
    rdi = v5778;

    // 0x180675013: xor rdi, rsi
    rdi = v6944;

    // 0x18067501a: mov rcx, rdi
    rcx = v6955;

    // 0x180675021: mov r10, rdi
    r10 = v6955;

    // 0x180675043: mov rax, r10
    rax = v7013;

    // 0x180675046: mov rsi, r14
    rsi = v6815;

    // 0x180675050: sub rax, r14
    rax = v7031;

    // 0x180675053: sub rax, r12
    rax = v7046;

    // 0x180675060: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4008;

    // 0x180675067: mov r11, r14
    r11 = v7064;

    // 0x18067506a: xor r11, r10
    r11 = t15;

    // 0x18067506d: imul r11, r10
    r11 = t16;

    // 0x180675071: mov rcx, r11
    rcx = v7075;

    // 0x180675074: shr rcx, 0x3c
    rcx = t17;

    // 0x180675078: mov rdx, r11
    rdx = v7075;

    // 0x18067507b: shr rdx, 0x20
    rdx = t18;

    // 0x18067507f: shr rdx, cl
    rdx = t19;

    // 0x18067509e: add rax, rsi
    rax = v7033;

    // 0x1806750ab: sub r8, rax
    r8 = v7139;

    // 0x1806750ae: xor rdx, r11
    rdx = t20;

    // 0x1806750b1: imul rdx, r10
    rdx = t21;

    // 0x1806750bf: mov r11, r14
    r11 = v7064;

    // 0x1806750c2: xor r11, r10
    r11 = t22;

    // 0x1806750c5: imul r11, r10
    r11 = t23;

    // 0x1806750c9: mov rcx, r11
    rcx = v7171;

    // 0x1806750cc: shr rcx, 0x3c
    rcx = t24;

    // 0x1806750d0: mov rax, r11
    rax = v7171;

    // 0x1806750d3: shr rax, 0x20
    rax = t25;

    // 0x1806750d7: shr rax, cl
    rax = t26;

    // 0x1806750da: xor rax, r11
    rax = t27;

    // 0x1806750dd: imul rax, r10
    rax = t28;

    // 0x1806750e4: mov r9, qword ptr [rbp - 0x78]
    r9 = v3108;

    // 0x1806750f6: xor rdx, rax
    rdx = t29;

    // 0x180675108: sete sil
    rsi = t30;

    // 0x18067510c: mov r10, rsi
    r10 = v7263;

    // 0x180675120: mov r11, r14
    r11 = v7064;

    // 0x180675123: xor r11, rdx
    r11 = t31;

    // 0x180675126: imul r11, rdx
    r11 = t32;

    // 0x18067512a: mov rcx, r11
    rcx = v7289;

    // 0x18067512d: shr rcx, 0x3c
    rcx = t33;

    // 0x180675131: mov r15, r11
    r15 = v7289;

    // 0x180675134: shr r15, 0x20
    r15 = t34;

    // 0x180675138: shr r15, cl
    r15 = t35;

    // 0x18067513b: xor r15, r11
    r15 = t36;

    // 0x18067513e: imul r15, rdx
    r15 = t37;

    // 0x180675142: xor r15, rax
    r15 = t38;

    // 0x180675152: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4878;

    // 0x180675159: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4918;

    // 0x180675160: lea rcx, [rcx + rdx]
    rcx = v7346;

    // 0x180675164: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5226;

    // 0x180675173: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5026;

    // 0x18067517a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5051;

    // 0x180675182: sete sil
    rsi = t39;

    // 0x180675197: mov r11, r14
    r11 = v7064;

    // 0x18067519a: xor r11, rdx
    r11 = t40;

    // 0x18067519d: imul r11, rdx
    r11 = t41;

    // 0x1806751a1: mov rcx, r11
    rcx = v7407;

    // 0x1806751a4: shr rcx, 0x3c
    rcx = t42;

    // 0x1806751a8: mov r15, r11
    r15 = v7407;

    // 0x1806751ab: shr r15, 0x20
    r15 = t43;

    // 0x1806751af: shr r15, cl
    r15 = t44;

    // 0x1806751bc: mov r13, qword ptr [rbp - 0x160]
    r13 = v5199;

    // 0x1806751c3: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5706;

    // 0x1806751ce: xor r15, r11
    r15 = t45;

    // 0x1806751d1: imul r15, rdx
    r15 = t46;

    // 0x1806751d5: mov edx, r10d
    rdx = t47;

    // 0x1806751d8: and dl, sil
    rdx = t48;

    // 0x1806751db: and dl, r9b
    rdx = t49;

    // 0x1806751de: xor r15, rax
    r15 = t50;

    // 0x1806751f1: sete r10b
    r10 = t51;

    // 0x1806751ff: mov r15, r14
    r15 = v7064;

    // 0x180675202: xor r15, r11
    r15 = t52;

    // 0x180675205: imul r15, r11
    r15 = t53;

    // 0x180675209: mov rcx, r15
    rcx = v7518;

    // 0x18067520c: shr rcx, 0x3c
    rcx = t54;

    // 0x180675210: mov rbx, r15
    rbx = v7518;

    // 0x180675213: shr rbx, 0x20
    rbx = t55;

    // 0x180675217: shr rbx, cl
    rbx = t56;

    // 0x18067521a: xor rbx, r15
    rbx = t57;

    // 0x18067521d: imul rbx, r11
    rbx = t58;

    // 0x180675221: xor rbx, rax
    rbx = t59;

    // 0x18067522b: mov rax, rbx
    rax = v7558;

    // 0x18067522e: sub rax, qword ptr [rbp - 0x118]
    rax = v7576;

    // 0x180675235: sub rax, r12
    rax = v7578;

    // 0x180675238: sub rax, rdi
    rax = v7586;

    // 0x18067523b: sub rax, r8
    rax = v7594;

    // 0x180675248: add rcx, rax
    rcx = t60;

    // 0x18067524b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6214;

    // 0x18067524f: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3904;

    // 0x180675256: add rsi, qword ptr [rbp - 0x138]
    rsi = v7622;

    // 0x18067525d: add rsi, qword ptr [rbp - 0x128]
    rsi = v7630;

    // 0x180675264: add rsi, qword ptr [rbp - 0x120]
    rsi = v7638;

    // 0x18067526b: add rsi, r8
    rsi = v7646;

    // 0x18067527f: add rsi, rcx
    rsi = v7654;

    // 0x180675286: mov rdi, qword ptr [rbp - 8]
    rdi = v7222;

    // 0x18067528a: or rdi, rax
    rdi = v7664;

    // 0x180675291: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5051;

    // 0x180675295: sub rcx, r14
    rcx = t61;

    // 0x180675298: mov r9, qword ptr [rbp - 0x48]
    r9 = v6797;

    // 0x1806752a0: mov rax, qword ptr [rbp - 0xd0]
    rax = v3930;

    // 0x1806752a7: sub rax, r14
    rax = t62;

    // 0x1806752aa: sub rax, rcx
    rax = v7743;

    // 0x1806752ad: add rcx, r14
    rcx = v7064;

    // 0x1806752b0: mov rdx, rcx
    rdx = v7759;

    // 0x1806752b3: mov r14, qword ptr [rbp - 0x40]
    r14 = v6984;

    // 0x1806752b7: mov rcx, r14
    rcx = v7769;

    // 0x1806752ba: or rcx, rdi
    rcx = v7707;

    // 0x1806752c1: add rax, rdx
    rax = v7767;

    // 0x1806752e3: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v2794;

    // 0x1806752f0: mov rdx, rax
    rdx = v7824;

    // 0x1806752f3: mov r8, qword ptr [rbp - 0x58]
    r8 = v7354;

    // 0x1806752f7: sub rdx, r8
    rdx = v7832;

    // 0x1806752fe: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3956;

    // 0x180675305: sub rsi, r8
    rsi = v7848;

    // 0x180675308: sub rsi, rdx
    rsi = v7850;

    // 0x18067530b: add rdx, r8
    rdx = v7834;

    // 0x180675312: add rsi, rdx
    rsi = v7866;

    // 0x18067531c: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v2967;

    // 0x180675323: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4482;

    // 0x180675330: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2935;

    // 0x180675337: add rdx, rbx
    rdx = v7907;

    // 0x18067533a: mov r8, qword ptr [rbp - 0x168]
    r8 = v4660;

    // 0x180675351: mov r11, qword ptr [rbp - 0x18]
    r11 = v6499;

    // 0x180675359: mov r15, qword ptr [rbp - 0x170]
    r15 = v3995;

    // 0x180675360: add rdi, r15
    rdi = t63;

    // 0x180675363: sub rdi, rdx
    rdi = v7945;

    // 0x180675366: sub rdi, rbx
    rdi = v7953;

    // 0x18067536d: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v2988;

    // 0x180675374: sub r8, rdx
    r8 = v7973;

    // 0x180675377: sub r8, rbx
    r8 = v7975;

    // 0x18067537a: sub r8, rdi
    r8 = v7983;

    // 0x180675381: add rbx, qword ptr [rbp - 0x70]
    rbx = v3061;

    // 0x180675385: add rbx, rdx
    rbx = v8003;

    // 0x180675388: add rbx, rdi
    rbx = v8011;

    // 0x18067538b: add rbx, r8
    rbx = v8019;

    // 0x18067538e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5252;

    // 0x180675392: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3969;

    // 0x180675399: sub rcx, rdx
    rcx = t64;

    // 0x18067539c: mov rdi, qword ptr [rbp - 8]
    rdi = v7707;

    // 0x1806753a4: add rcx, rdx
    rcx = v8037;

    // 0x1806753ab: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3917;

    // 0x1806753b2: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3982;

    // 0x1806753b9: sub rcx, rdx
    rcx = t65;

    // 0x1806753bc: mov r12, r9
    r12 = v7735;

    // 0x1806753bf: mov r8, r14
    r8 = v7769;

    // 0x1806753c2: or r12, r14
    r12 = v7769;

    // 0x1806753c5: or r12, rdi
    r12 = v8047;

    // 0x1806753cc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4441;

    // 0x1806753d3: sub rcx, rdx
    rcx = t66;

    // 0x1806753da: add rcx, rdx
    rcx = v8072;

    // 0x1806753e4: add r12, rdx
    r12 = v8072;

    // 0x1806753eb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4413;

    // 0x1806753f2: mov rdx, r15
    rdx = v7943;

    // 0x1806753f5: sub rcx, r15
    rcx = t67;

    // 0x1806753fc: mov r15, rdi
    r15 = v8047;

    // 0x1806753ff: add rcx, rdx
    rcx = v8160;

    // 0x180675409: mov rdi, rsi
    rdi = v7899;

    // 0x180675411: mov rsi, qword ptr [rbp - 0x140]
    rsi = v6396;

    // 0x180675422: mov r14, qword ptr [rbp - 0x80]
    r14 = v6241;

    // 0x180675429: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2835;

    // 0x180675430: or rsi, r11
    rsi = v8232;

    // 0x180675433: or rsi, r14
    rsi = v8234;

    // 0x180675436: imul rsi, r13
    rsi = v8197;

    // 0x180675448: add rsi, rax
    rsi = v8248;

    // 0x18067544e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4467;

    // 0x180675455: add rcx, rax
    rcx = v8272;

    // 0x180675458: sub rsi, rax
    rsi = v8292;

    // 0x18067545f: add rcx, r13
    rcx = v8300;

    // 0x180675462: sub rsi, r13
    rsi = v8308;

    // 0x180675469: add rsi, rcx
    rsi = v8320;

    // 0x180675470: mov rax, qword ptr [rbp - 0x68]
    rax = v4454;

    // 0x180675474: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4008;

    // 0x18067547b: sub rax, rcx
    rax = t68;

    // 0x180675482: add rax, rcx
    rax = v8361;

    // 0x180675489: mov rax, rdi
    rax = v8195;

    // 0x18067548c: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4021;

    // 0x180675493: sub rax, rcx
    rax = t69;

    // 0x18067549a: add rax, rcx
    rax = v8396;

    // 0x1806754ab: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4034;

    // 0x1806754b2: sub r15, rdx
    r15 = v8431;

    // 0x1806754ba: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4047;

    // 0x1806754c1: sbb r14, rcx
    r14 = v8443;

    // 0x1806754c4: and r10b, byte ptr [rbp - 0x90]
    r10 = t70;

    // 0x1806754cb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3108;

    // 0x1806754d6: mov rdi, qword ptr [rbp - 0x130]
    rdi = v7263;

    // 0x1806754ee: add r15, rdx
    r15 = v8433;

    // 0x1806754f4: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4078;

    // 0x1806754fb: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5564;

    // 0x180675502: sub r12, rax
    r12 = t71;

    // 0x18067550a: add r12, rax
    r12 = v8522;

    // 0x18067550d: mov rax, r11
    rax = v7937;

    // 0x180675510: or rax, r9
    rax = v7735;

    // 0x18067551d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3614;

    // 0x180675536: sub rdi, r12
    rdi = t72;

    // 0x18067554b: mov r10, r9
    r10 = v8581;

    // 0x18067554e: xor r10, r13
    r10 = v8583;

    // 0x180675555: mov rcx, r10
    rcx = v8594;

    // 0x18067555c: mov rax, r10
    rax = v8594;

    // 0x180675573: mov r10, r9
    r10 = v8581;

    // 0x180675576: xor r10, r11
    r10 = v8630;

    // 0x18067557d: mov rcx, r10
    rcx = v8641;

    // 0x180675584: mov rdx, r10
    rdx = v8641;

    // 0x1806755a6: mov r11, r9
    r11 = v8581;

    // 0x1806755a9: xor r11, r10
    r11 = v8692;

    // 0x1806755b0: mov rcx, r11
    rcx = v8703;

    // 0x1806755b7: mov r13, r11
    r13 = v8703;

    // 0x1806755e5: or rax, rcx
    rax = v8734;

    // 0x1806755f2: xor r9, r10
    r9 = v8775;

    // 0x1806755f9: mov rcx, r9
    rcx = v8784;

    // 0x180675600: mov r11, r9
    r11 = v8784;

    // 0x180675621: mov r13, r12
    r13 = v8538;

    // 0x180675624: sub r8, r12
    r8 = t72;

    // 0x180675627: sub r8, rdi
    r8 = v8842;

    // 0x18067562a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6984;

    // 0x180675634: or rcx, rax
    rcx = v8768;

    // 0x180675641: mov rax, qword ptr [rbp - 0x20]
    rax = v7686;

    // 0x18067564d: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x180675658: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8120;

    // 0x180675664: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7784;

    // 0x180675670: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7878;

    // 0x180675684: mov r9, qword ptr [rbp - 0x10]
    r9 = v8053;

    // 0x180675690: mov r9, qword ptr [rbp - 0x70]
    r9 = v8139;

    // 0x18067569c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v8176;

    // 0x1806756ab: mov r9, qword ptr [rbp - 0x60]
    r9 = v8340;

    // 0x1806756b7: mov r9, qword ptr [rbp - 0x68]
    r9 = v8375;

    // 0x1806756c3: mov r9, qword ptr [rbp - 0x30]
    r9 = v8410;

    // 0x1806756e9: sub rsi, r13
    rsi = t73;

    // 0x1806756ec: add rsi, rdx
    rsi = v9056;

    // 0x1806756ef: sub rsi, rdi
    rsi = v9064;

    // 0x1806756f2: add rdi, r13
    rdi = v8840;

    // 0x1806756f5: sub rsi, r8
    rsi = v9072;

    // 0x1806756f8: add rdi, r8
    rdi = v9080;

    // 0x1806756fb: mov rbx, qword ptr [rbp - 8]
    rbx = v7707;

    // 0x180675703: add rdi, rsi
    rdi = v9096;

    // 0x18067570e: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4060;

    // 0x180675715: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v4428;

    // 0x18067571c: sub rdx, rax
    rdx = t74;

    // 0x180675723: add rdx, rax
    rdx = v9129;

    // 0x18067572e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3904;

    // 0x180675735: mov rax, qword ptr [rbp - 0x88]
    rax = v7013;

    // 0x18067573f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7354;

    // 0x180675746: mov rdi, rax
    rdi = v9168;

    // 0x180675767: add rdx, rax
    rdx = v9200;

    // 0x18067579f: add rax, qword ptr [rbp - 0xa0]
    rax = t75;

    // 0x1806757ae: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v3943;

    // 0x1806757c5: add rdx, rax
    rdx = v9287;

    // 0x1806757d0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6134;

    // 0x1806757d7: mov rax, r8
    rax = v9314;

    // 0x1806757f2: add rdx, r8
    rdx = v9324;

    // 0x1806757fa: sub r8, rdx
    r8 = v9320;

    // 0x180675807: add rsi, r8
    rsi = v9346;

    // 0x18067581d: sub r8, rsi
    r8 = v9338;

    // 0x180675820: add rdi, r8
    rdi = v9360;

    // 0x180675828: sub r8, rdi
    r8 = v9366;

    // 0x18067582b: add r10, r8
    r10 = v8878;

    // 0x180675832: sub r8, r10
    r8 = v9386;

    // 0x180675835: mov r11, r8
    r11 = v9406;

    // 0x180675842: add r8, r11
    r8 = v9416;

    // 0x180675849: add rax, r9
    rax = v9275;

    // 0x18067584c: add rax, rdx
    rax = v9430;

    // 0x18067584f: add rax, rsi
    rax = v9438;

    // 0x180675852: add rax, rdi
    rax = v9446;

    // 0x180675855: add rax, r10
    rax = v9454;

    // 0x180675858: add rax, r8
    rax = v9462;

    // 0x180675872: pop rbp
    rbp = v2057;

    // 0x1803c14b3: mov rsp, r12
    rsp = v8884;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8897;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8910;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8923;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8027;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8947;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8960;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8973;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8986;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8999;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9012;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9110;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9145;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v9528;

    // 0x180019c53: mov rbp, rdx
    rbp = v9538;

    // 0x180019c56: mov rsi, rcx
    rsi = v9536;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v7440;

    // 0x180019c6b: mov rdi, r9
    rdi = v9550;

    // 0x180019c6e: imul rdi, rdx
    rdi = t76;

    // 0x180019c72: mov r8, rdi
    r8 = v9716;

    // 0x180019c75: shr r8, 0x20
    r8 = t77;

    // 0x180019c79: mov rcx, rdi
    rcx = v9716;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t78;

    // 0x180019c80: shr r8, cl
    r8 = t79;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v9755;

    // 0x180019c97: sub rcx, r12
    rcx = v9757;

    // 0x180019ca3: xor rdi, r8
    rdi = t80;

    // 0x180019ca6: imul rdi, rdx
    rdi = t81;

    // 0x180019caa: xor rdi, r9
    rdi = t82;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v9753;

    // 0x180019cb8: sub rcx, r13
    rcx = v9807;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v9710;

    // 0x180019cc4: sub rax, r13
    rax = v9755;

    // 0x180019cd1: imul rcx, rdi
    rcx = t83;

    // 0x180019cdf: xor r15, rcx
    r15 = t84;

    // 0x180019ce7: mov rbp, rax
    rbp = v9830;

    // 0x180019cea: mov ecx, r15d
    rcx = t85;

    // 0x180019cfa: imul rcx, rdi
    rcx = t86;

    // 0x180019d08: xor rdx, rcx
    rdx = t87;

    // 0x180019d0b: mov rcx, rdx
    rcx = v9884;

    // 0x180019d0e: xor rcx, rbp
    rcx = v9891;

    // 0x180019d11: add rbp, rax
    rbp = v9830;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v9828;

    // 0x180019d23: cmova rbp, rdx
    rbp = t88;

    // 0x180019d31: imul rax, rdi
    rax = t89;

    // 0x180019d44: xor rcx, r9
    rcx = t90;

    // 0x180019d47: xor rcx, rax
    rcx = t91;

    // 0x180019d54: imul rax, rdi
    rax = t92;

    // 0x180019d5f: sub r8, rax
    r8 = t93;

    // 0x180019d62: mov rdx, rbp
    rdx = v9937;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t101;
    *(uint8_t*)0x7fff001fee7e = t102;
    *(uint8_t*)0x7fff001fee7d = t103;
    *(uint8_t*)0x7fff001fee7c = t104;
    *(uint8_t*)0x7fff001fee7b = t105;
    *(uint8_t*)0x7fff001fee7a = t106;
    *(uint8_t*)0x7fff001fee79 = t107;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t115;
    *(uint8_t*)0x7fff001feebe = t116;
    *(uint8_t*)0x7fff001feebd = t117;
    *(uint8_t*)0x7fff001feebc = t118;
    *(uint8_t*)0x7fff001feebb = t119;
    *(uint8_t*)0x7fff001feeba = t120;
    *(uint8_t*)0x7fff001feeb9 = t121;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t122;
    *(uint8_t*)0x7fff001feec6 = t123;
    *(uint8_t*)0x7fff001feec5 = t124;
    *(uint8_t*)0x7fff001feec4 = t125;
    *(uint8_t*)0x7fff001feec3 = t126;
    *(uint8_t*)0x7fff001feec2 = t127;
    *(uint8_t*)0x7fff001feec1 = t128;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t129;
    *(uint8_t*)0x7fff001feee6 = t130;
    *(uint8_t*)0x7fff001feee5 = t131;
    *(uint8_t*)0x7fff001feee4 = t132;
    *(uint8_t*)0x7fff001feee3 = t133;
    *(uint8_t*)0x7fff001feee2 = t134;
    *(uint8_t*)0x7fff001feee1 = t135;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t136;
    *(uint8_t*)0x7fff001feefe = t137;
    *(uint8_t*)0x7fff001feefd = t138;
    *(uint8_t*)0x7fff001feefc = t139;
    *(uint8_t*)0x7fff001feefb = t140;
    *(uint8_t*)0x7fff001feefa = t141;
    *(uint8_t*)0x7fff001feef9 = t142;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t143;
    *(uint8_t*)0x7fff001fef0e = t144;
    *(uint8_t*)0x7fff001fef0d = t145;
    *(uint8_t*)0x7fff001fef0c = t146;
    *(uint8_t*)0x7fff001fef0b = t147;
    *(uint8_t*)0x7fff001fef0a = t148;
    *(uint8_t*)0x7fff001fef09 = t149;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t150;
    *(uint8_t*)0x7fff001fef36 = t151;
    *(uint8_t*)0x7fff001fef35 = t152;
    *(uint8_t*)0x7fff001fef34 = t153;
    *(uint8_t*)0x7fff001fef33 = t154;
    *(uint8_t*)0x7fff001fef32 = t155;
    *(uint8_t*)0x7fff001fef31 = t156;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t164;
    *(uint8_t*)0x7fff001fef7e = t165;
    *(uint8_t*)0x7fff001fef7d = t166;
    *(uint8_t*)0x7fff001fef7c = t167;
    *(uint8_t*)0x7fff001fef7b = t168;
    *(uint8_t*)0x7fff001fef7a = t169;
    *(uint8_t*)0x7fff001fef79 = t170;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t171;
    *(uint8_t*)0x7fff001fefbe = t172;
    *(uint8_t*)0x7fff001fefbd = t173;
    *(uint8_t*)0x7fff001fefbc = t174;
    *(uint8_t*)0x7fff001fefbb = t175;
    *(uint8_t*)0x7fff001fefba = t176;
    *(uint8_t*)0x7fff001fefb9 = t177;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c7084: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18097b13a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18097b14b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806742be: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806742d9: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x60;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x4;
    *(uint64_t*)0x7fff001fec68 = v2794;

    // 0x180674301: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc6c5e55f3f2bad89;

    // 0x180674308: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2835;

    // 0x18067431b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc6c5e55f3f2bad8a;

    // 0x180674346: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x18067434d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2914;

    // 0x18067436e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x60;
    *(uint8_t*)0x7fff001fec7e = 0xdc;
    *(uint8_t*)0x7fff001fec7d = 0xe2;
    *(uint8_t*)0x7fff001fec7c = 0xcb;
    *(uint8_t*)0x7fff001fec7b = 0x2d;
    *(uint8_t*)0x7fff001fec7a = 0x82;
    *(uint8_t*)0x7fff001fec79 = 0x5f;
    *(uint64_t*)0x7fff001fec78 = v2935;

    // 0x18067437b: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xff;
    *(uint8_t*)0x7fff001fec76 = 0xff;
    *(uint8_t*)0x7fff001fec75 = 0x80;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0xff;
    *(uint8_t*)0x7fff001fec72 = 0xe0;
    *(uint8_t*)0x7fff001fec71 = 0xf;
    *(uint64_t*)0x7fff001fec70 = v2967;

    // 0x18067438d: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t178;
    *(uint8_t*)0x7fff001fec66 = t179;
    *(uint8_t*)0x7fff001fec65 = t180;
    *(uint8_t*)0x7fff001fec64 = t181;
    *(uint8_t*)0x7fff001fec63 = t182;
    *(uint8_t*)0x7fff001fec62 = t183;
    *(uint8_t*)0x7fff001fec61 = t184;
    *(uint64_t*)0x7fff001fec60 = v2988;

    // 0x18067439a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x1806743a5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3036;

    // 0x1806743b9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3061;

    // 0x1806743ca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x45e2f1324455f8a2;

    // 0x1806743cd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x1d;
    *(uint8_t*)0x7fff001fedfe = 0xa3;
    *(uint8_t*)0x7fff001fedfd = 0x7;
    *(uint8_t*)0x7fff001fedfc = 0x1f;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0xbc;
    *(uint8_t*)0x7fff001fedf9 = 0x43;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1806743f6: cmp r14, 0x78
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180674423: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3193;

    // 0x180674435: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x80;

    // 0x180674455: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x98;

    // 0x180674458: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3121;

    // 0x18067446f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3331;

    // 0x18067447f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x180674495: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3398;

    // 0x1806744a5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x1806744c2: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1806744c9: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xb0;

    // 0x1806744ce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3125;

    // 0x1806744e3: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3108;

    // 0x1806744f2: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3001ff000;

    // 0x18067450c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3614;

    // 0x180674548: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180674555: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3633;

    // 0x180674585: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3753;

    // 0x180674612: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x10;
    *(uint8_t*)0x7fff001fed46 = 0xd;
    *(uint8_t*)0x7fff001fed45 = 0xa4;
    *(uint8_t*)0x7fff001fed44 = 0x1b;
    *(uint8_t*)0x7fff001fed43 = 0xf6;
    *(uint8_t*)0x7fff001fed42 = 0x44;
    *(uint8_t*)0x7fff001fed41 = 0x59;
    *(uint64_t*)0x7fff001fed40 = v3904;

    // 0x18067461d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t185;
    *(uint8_t*)0x7fff001fecae = t186;
    *(uint8_t*)0x7fff001fecad = t187;
    *(uint8_t*)0x7fff001fecac = t188;
    *(uint8_t*)0x7fff001fecab = t189;
    *(uint8_t*)0x7fff001fecaa = t190;
    *(uint8_t*)0x7fff001feca9 = t191;
    *(uint64_t*)0x7fff001feca8 = v3917;

    // 0x180674628: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t192;
    *(uint8_t*)0x7fff001fed66 = t193;
    *(uint8_t*)0x7fff001fed65 = t194;
    *(uint8_t*)0x7fff001fed64 = t195;
    *(uint8_t*)0x7fff001fed63 = t196;
    *(uint8_t*)0x7fff001fed62 = t197;
    *(uint8_t*)0x7fff001fed61 = t198;
    *(uint64_t*)0x7fff001fed60 = v3930;

    // 0x180674633: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint8_t*)0x7fff001fec53 = 0x7f;
    *(uint8_t*)0x7fff001fec52 = 0xff;
    *(uint8_t*)0x7fff001fec51 = 0xb6;
    *(uint64_t*)0x7fff001fec50 = v3943;

    // 0x18067463e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t199;
    *(uint8_t*)0x7fff001fed5e = t200;
    *(uint8_t*)0x7fff001fed5d = t201;
    *(uint8_t*)0x7fff001fed5c = t202;
    *(uint8_t*)0x7fff001fed5b = t203;
    *(uint8_t*)0x7fff001fed5a = t204;
    *(uint8_t*)0x7fff001fed59 = t205;
    *(uint64_t*)0x7fff001fed58 = v3956;

    // 0x18067464c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t206;
    *(uint8_t*)0x7fff001fecbe = t207;
    *(uint8_t*)0x7fff001fecbd = t208;
    *(uint8_t*)0x7fff001fecbc = t209;
    *(uint8_t*)0x7fff001fecbb = t210;
    *(uint8_t*)0x7fff001fecba = t211;
    *(uint8_t*)0x7fff001fecb9 = t212;
    *(uint64_t*)0x7fff001fecb8 = v3969;

    // 0x18067465a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t213;
    *(uint8_t*)0x7fff001fecb6 = t214;
    *(uint8_t*)0x7fff001fecb5 = t215;
    *(uint8_t*)0x7fff001fecb4 = t216;
    *(uint8_t*)0x7fff001fecb3 = t217;
    *(uint8_t*)0x7fff001fecb2 = t218;
    *(uint8_t*)0x7fff001fecb1 = t219;
    *(uint64_t*)0x7fff001fecb0 = v3982;

    // 0x180674668: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t220;
    *(uint8_t*)0x7fff001fecc6 = t221;
    *(uint8_t*)0x7fff001fecc5 = t222;
    *(uint8_t*)0x7fff001fecc4 = t223;
    *(uint8_t*)0x7fff001fecc3 = t224;
    *(uint8_t*)0x7fff001fecc2 = t225;
    *(uint8_t*)0x7fff001fecc1 = t226;
    *(uint64_t*)0x7fff001fecc0 = v3995;

    // 0x180674676: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t227;
    *(uint8_t*)0x7fff001fed7e = t228;
    *(uint8_t*)0x7fff001fed7d = t229;
    *(uint8_t*)0x7fff001fed7c = t230;
    *(uint8_t*)0x7fff001fed7b = t231;
    *(uint8_t*)0x7fff001fed7a = t232;
    *(uint8_t*)0x7fff001fed79 = t233;
    *(uint64_t*)0x7fff001fed78 = v4008;

    // 0x180674684: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t234;
    *(uint8_t*)0x7fff001feca6 = t235;
    *(uint8_t*)0x7fff001feca5 = t236;
    *(uint8_t*)0x7fff001feca4 = t237;
    *(uint8_t*)0x7fff001feca3 = t238;
    *(uint8_t*)0x7fff001feca2 = t239;
    *(uint8_t*)0x7fff001feca1 = t240;
    *(uint64_t*)0x7fff001feca0 = v4021;

    // 0x180674692: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4034;

    // 0x1806746a0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4047;

    // 0x1806746ae: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t241;
    *(uint8_t*)0x7fff001fec5e = t242;
    *(uint8_t*)0x7fff001fec5d = t243;
    *(uint8_t*)0x7fff001fec5c = t244;
    *(uint8_t*)0x7fff001fec5b = t245;
    *(uint8_t*)0x7fff001fec5a = t246;
    *(uint8_t*)0x7fff001fec59 = t247;
    *(uint64_t*)0x7fff001fec58 = v4060;

    // 0x1806746c3: mov ecx, dword ptr [rcx + rax]
    *(bytes<0>*)<sym> = t248;

    // 0x1806746c6: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t249;
    *(uint8_t*)0x7fff001fec8e = t250;
    *(uint8_t*)0x7fff001fec8d = t251;
    *(uint8_t*)0x7fff001fec8c = t252;
    *(uint8_t*)0x7fff001fec8b = v1159;
    *(uint8_t*)0x7fff001fec8a = v1157;
    *(uint8_t*)0x7fff001fec89 = v1155;
    *(uint64_t*)0x7fff001fec88 = v4078;

    // 0x1806746d5: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff037 = v1159;
    *(uint8_t*)0x7fff001ff036 = v1157;
    *(uint8_t*)0x7fff001ff035 = v1155;
    *(uint8_t*)0x7fff001ff034 = v1153;
    *(uint32_t*)0x7fff001ff034 = v4077;

    // 0x18067470d: mov qword ptr [r14 + rcx], r15
    *(uint64_t*)0x7fff001fed20 = v4146;

    // 0x180674728: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180674735: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4198;

    // 0x18067474f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x83233886d6a2cca1;

    // 0x180674765: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x83233886d6a2cca2;

    // 0x18067476b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4255;

    // 0x1806747a0: cmp rdx, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1806747e1: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4413;

    // 0x1806747f0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x6c;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xd8;
    *(uint8_t*)0x7fff001fec84 = 0x5f;
    *(uint8_t*)0x7fff001fec83 = 0xcd;
    *(uint8_t*)0x7fff001fec82 = 0xf1;
    *(uint8_t*)0x7fff001fec81 = 0x87;
    *(uint64_t*)0x7fff001fec80 = v4428;

    // 0x1806747fc: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4441;

    // 0x180674807: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4454;

    // 0x18067480f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4467;

    // 0x180674821: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4482;

    // 0x180674870: cmp rsi, r12
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1806748ab: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xec;
    *(uint8_t*)0x7fff001fecce = 0xaa;
    *(uint8_t*)0x7fff001feccd = 0x94;
    *(uint8_t*)0x7fff001feccc = 0x75;
    *(uint8_t*)0x7fff001feccb = 0xb5;
    *(uint8_t*)0x7fff001fecca = 0x31;
    *(uint8_t*)0x7fff001fecc9 = 0xa1;
    *(uint64_t*)0x7fff001fecc8 = v4660;

    // 0x1806748d3: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4708;

    // 0x1806748ee: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4743;

    // 0x180674919: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x66436fb0;

    // 0x180674926: cmp rdi, 8
    *(bytes<0>*)<sym> = t253;

    // 0x18067492a: adc esi, 0
    *(bytes<0>*)<sym> = t254;

    // 0x180674962: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t255;
    *(uint8_t*)0x7fff001fed96 = t256;
    *(uint8_t*)0x7fff001fed95 = t257;
    *(uint8_t*)0x7fff001fed94 = t258;
    *(uint8_t*)0x7fff001fed93 = t259;
    *(uint8_t*)0x7fff001fed92 = t260;
    *(uint8_t*)0x7fff001fed91 = t261;
    *(uint64_t*)0x7fff001fed90 = v4878;

    // 0x180674984: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4918;

    // 0x18067498b: cmp r9, r12
    *(bytes<0>*)<sym> = 0xd0;

    // 0x1806749e8: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5026;

    // 0x1806749ff: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa9;
    *(uint8_t*)0x7fff001fede6 = 0x60;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xd1;
    *(uint8_t*)0x7fff001fede3 = 0x29;
    *(uint8_t*)0x7fff001fede2 = 0x8f;
    *(uint8_t*)0x7fff001fede1 = 0xce;
    *(uint64_t*)0x7fff001fede0 = v5051;

    // 0x180674a7b: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xbc;
    *(uint8_t*)0x7fff001fecd6 = 0xd2;
    *(uint8_t*)0x7fff001fecd5 = 0xb;
    *(uint8_t*)0x7fff001fecd4 = 0x6e;
    *(uint8_t*)0x7fff001fecd3 = 0xaf;
    *(uint8_t*)0x7fff001fecd2 = 0x21;
    *(uint8_t*)0x7fff001fecd1 = 0x2;
    *(uint64_t*)0x7fff001fecd0 = v5199;

    // 0x180674a89: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5226;

    // 0x180674ac4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5252;

    // 0x180674ade: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0xe7828;

    // 0x180674aec: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x7187d8;

    // 0x180674b17: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x30bf9b;

    // 0x180674b20: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x4f4065;

    // 0x180674b36: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x4f4064;

    // 0x180674b66: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5564;

    // 0x180674be8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5706;

    // 0x180674d23: mov word ptr [r9 + rax], cx
    *(uint16_t*)0x7fff001fed20 = 0x6fb0;

    // 0x180674d3e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3c0a13441d9b8c2c;

    // 0x180674d73: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6134;

    // 0x180674dc6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6241;

    // 0x180674e0c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xb7;
    *(uint8_t*)0x7fff001fecee = 0xd6;
    *(uint8_t*)0x7fff001feced = 0x4f;
    *(uint8_t*)0x7fff001fecec = 0xd6;
    *(uint8_t*)0x7fff001feceb = 0x1c;
    *(uint8_t*)0x7fff001fecea = 0xcd;
    *(uint8_t*)0x7fff001fece9 = 0x6e;
    *(uint64_t*)0x7fff001fece8 = v6316;

    // 0x180674e4f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x2d;
    *(uint8_t*)0x7fff001fecf6 = 0xfe;
    *(uint8_t*)0x7fff001fecf5 = 0x3c;
    *(uint8_t*)0x7fff001fecf4 = 0x2a;
    *(uint8_t*)0x7fff001fecf3 = 0x42;
    *(uint8_t*)0x7fff001fecf2 = 0xb3;
    *(uint8_t*)0x7fff001fecf1 = 0xc6;
    *(uint64_t*)0x7fff001fecf0 = v6396;

    // 0x180674e8d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6479;

    // 0x180674e97: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6499;

    // 0x180674eb0: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6214;

    // 0x180674ebb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6556;

    // 0x180674f7e: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6776;

    // 0x180674f93: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6797;

    // 0x180674ff9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x68c811127714179c;

    // 0x18067502e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6984;

    // 0x18067503c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x52;
    *(uint8_t*)0x7fff001fedad = 0xc3;
    *(uint8_t*)0x7fff001fedac = 0x67;
    *(uint8_t*)0x7fff001fedab = 0x54;
    *(uint8_t*)0x7fff001fedaa = 0x5d;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v7013;

    // 0x180675049: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6815;

    // 0x180675097: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7118;

    // 0x1806750ee: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7222;

    // 0x180675105: cmp rdx, rcx
    *(bytes<0>*)<sym> = t262;

    // 0x18067510f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7263;

    // 0x18067514f: cmp r15, rcx
    *(bytes<0>*)<sym> = t263;

    // 0x18067516f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7354;

    // 0x18067517e: movups xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x1806751ca: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7440;

    // 0x1806751d5: mov edx, r10d
    *(bytes<0>*)<sym> = t264;

    // 0x1806751ee: cmp r15, rcx
    *(bytes<0>*)<sym> = t265;

    // 0x180675224: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t266;
    *(uint8_t*)0x7fff001fed96 = t267;
    *(uint8_t*)0x7fff001fed95 = t268;
    *(uint8_t*)0x7fff001fed94 = t269;
    *(uint8_t*)0x7fff001fed93 = t270;
    *(uint8_t*)0x7fff001fed92 = t271;
    *(uint8_t*)0x7fff001fed91 = t272;
    *(uint64_t*)0x7fff001fed90 = v7558;

    // 0x180675278: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7664;

    // 0x180675282: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x10;
    *(uint8_t*)0x7fff001fee16 = 0xd;
    *(uint8_t*)0x7fff001fee15 = 0xa4;
    *(uint8_t*)0x7fff001fee14 = 0x1b;
    *(uint8_t*)0x7fff001fee13 = 0xf6;
    *(uint8_t*)0x7fff001fee12 = 0x44;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v7686;

    // 0x18067528d: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7707;

    // 0x1806752c4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t273;
    *(uint8_t*)0x7fff001fed66 = t274;
    *(uint8_t*)0x7fff001fed65 = t275;
    *(uint8_t*)0x7fff001fed64 = t276;
    *(uint8_t*)0x7fff001fed63 = t277;
    *(uint8_t*)0x7fff001fed62 = t278;
    *(uint8_t*)0x7fff001fed61 = t279;
    *(uint64_t*)0x7fff001fed60 = v7784;

    // 0x180675315: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7878;

    // 0x1806753a7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v8053;

    // 0x1806753dd: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t287;
    *(uint8_t*)0x7fff001fed76 = t288;
    *(uint8_t*)0x7fff001fed75 = t289;
    *(uint8_t*)0x7fff001fed74 = t290;
    *(uint8_t*)0x7fff001fed73 = t291;
    *(uint8_t*)0x7fff001fed72 = t292;
    *(uint8_t*)0x7fff001fed71 = t293;
    *(uint64_t*)0x7fff001fed70 = v8120;

    // 0x1806753e7: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t294;
    *(uint8_t*)0x7fff001fedc6 = t295;
    *(uint8_t*)0x7fff001fedc5 = t296;
    *(uint8_t*)0x7fff001fedc4 = t297;
    *(uint8_t*)0x7fff001fedc3 = t298;
    *(uint8_t*)0x7fff001fedc2 = t299;
    *(uint8_t*)0x7fff001fedc1 = t300;
    *(uint64_t*)0x7fff001fedc0 = v8139;

    // 0x180675402: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t301;
    *(uint8_t*)0x7fff001fed6e = t302;
    *(uint8_t*)0x7fff001fed6d = t303;
    *(uint8_t*)0x7fff001fed6c = t304;
    *(uint8_t*)0x7fff001fed6b = t305;
    *(uint8_t*)0x7fff001fed6a = t306;
    *(uint8_t*)0x7fff001fed69 = t307;
    *(uint64_t*)0x7fff001fed68 = v8176;

    // 0x18067546c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v8340;

    // 0x180675485: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t308;
    *(uint8_t*)0x7fff001fedce = t309;
    *(uint8_t*)0x7fff001fedcd = t310;
    *(uint8_t*)0x7fff001fedcc = t311;
    *(uint8_t*)0x7fff001fedcb = t312;
    *(uint8_t*)0x7fff001fedca = t313;
    *(uint8_t*)0x7fff001fedc9 = t314;
    *(uint64_t*)0x7fff001fedc8 = v8375;

    // 0x18067549d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t315;
    *(uint8_t*)0x7fff001fee06 = t316;
    *(uint8_t*)0x7fff001fee05 = t317;
    *(uint8_t*)0x7fff001fee04 = t318;
    *(uint8_t*)0x7fff001fee03 = t319;
    *(uint8_t*)0x7fff001fee02 = t320;
    *(uint8_t*)0x7fff001fee01 = t321;
    *(uint64_t*)0x7fff001fee00 = v8410;

    // 0x180675654: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2d;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0xe3;
    *(uint8_t*)0x7fff001fee44 = 0x4c;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0xe6;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v8882;

    // 0x18067565f: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v8897;

    // 0x18067566b: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t329;
    *(uint8_t*)0x7fff001fee7e = t330;
    *(uint8_t*)0x7fff001fee7d = t331;
    *(uint8_t*)0x7fff001fee7c = t332;
    *(uint8_t*)0x7fff001fee7b = t333;
    *(uint8_t*)0x7fff001fee7a = t334;
    *(uint8_t*)0x7fff001fee79 = t335;
    *(uint64_t*)0x7fff001fee78 = v8910;

    // 0x180675677: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8923;

    // 0x18067567c: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v8027;

    // 0x180675688: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t336;
    *(uint8_t*)0x7fff001feefe = t337;
    *(uint8_t*)0x7fff001feefd = t338;
    *(uint8_t*)0x7fff001feefc = t339;
    *(uint8_t*)0x7fff001feefb = t340;
    *(uint8_t*)0x7fff001feefa = t341;
    *(uint8_t*)0x7fff001feef9 = t342;
    *(uint64_t*)0x7fff001feef8 = v8947;

    // 0x180675694: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t343;
    *(uint8_t*)0x7fff001fef0e = t344;
    *(uint8_t*)0x7fff001fef0d = t345;
    *(uint8_t*)0x7fff001fef0c = t346;
    *(uint8_t*)0x7fff001fef0b = t347;
    *(uint8_t*)0x7fff001fef0a = t348;
    *(uint8_t*)0x7fff001fef09 = t349;
    *(uint64_t*)0x7fff001fef08 = v8960;

    // 0x1806756a3: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t350;
    *(uint8_t*)0x7fff001fef36 = t351;
    *(uint8_t*)0x7fff001fef35 = t352;
    *(uint8_t*)0x7fff001fef34 = t353;
    *(uint8_t*)0x7fff001fef33 = t354;
    *(uint8_t*)0x7fff001fef32 = t355;
    *(uint8_t*)0x7fff001fef31 = t356;
    *(uint64_t*)0x7fff001fef30 = v8973;

    // 0x1806756af: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8986;

    // 0x1806756bb: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
    *(uint64_t*)0x7fff001fef60 = v8999;

    // 0x1806756c7: mov qword ptr [r12 + 0x138], r9
    *(uint8_t*)0x7fff001fef7f = t364;
    *(uint8_t*)0x7fff001fef7e = t365;
    *(uint8_t*)0x7fff001fef7d = t366;
    *(uint8_t*)0x7fff001fef7c = t367;
    *(uint8_t*)0x7fff001fef7b = t368;
    *(uint8_t*)0x7fff001fef7a = t369;
    *(uint8_t*)0x7fff001fef79 = t370;
    *(uint64_t*)0x7fff001fef78 = v9012;

    // 0x1806756cf: mov qword ptr [r12 + 0x158], r14
    *(uint64_t*)0x7fff001fef98 = v8514;

    // 0x1806756d7: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8506;

    // 0x180675706: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = v1159;
    *(uint8_t*)0x7fff001fefb2 = v1157;
    *(uint8_t*)0x7fff001fefb1 = v1155;
    *(uint64_t*)0x7fff001fefb0 = v9110;

    // 0x180675726: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v9145;

    // 0x18067576a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9212;

    // 0x18067578d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9242;

    // 0x1806757c8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9295;

    // 0x1803c14b6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x1803c14bb;

    // 0x1803c14c3: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x1803c14c8;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t382;
    *(uint8_t*)0x7fff001feff6 = t383;
    *(uint8_t*)0x7fff001feff5 = t384;
    *(uint8_t*)0x7fff001feff4 = t385;
    *(uint8_t*)0x7fff001feff3 = t386;
    *(uint8_t*)0x7fff001feff2 = t387;
    *(uint8_t*)0x7fff001feff1 = t388;
    *(uint64_t*)0x7fff001feff0 = v9544;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t389;
    *(uint8_t*)0x7fff001fefee = t390;
    *(uint8_t*)0x7fff001fefed = t391;
    *(uint8_t*)0x7fff001fefec = t392;
    *(uint8_t*)0x7fff001fefeb = t393;
    *(uint8_t*)0x7fff001fefea = t394;
    *(uint8_t*)0x7fff001fefe9 = t395;
    *(uint64_t*)0x7fff001fefe8 = v9548;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t396;
    *(uint8_t*)0x7fff001fefe6 = t397;
    *(uint8_t*)0x7fff001fefe5 = t398;
    *(uint8_t*)0x7fff001fefe4 = t399;
    *(uint8_t*)0x7fff001fefe3 = t400;
    *(uint8_t*)0x7fff001fefe2 = t401;
    *(uint8_t*)0x7fff001fefe1 = t402;
    *(uint64_t*)0x7fff001fefe0 = v9568;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9558;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t403;
    *(uint8_t*)0x7fff001fefd6 = t404;
    *(uint8_t*)0x7fff001fefd5 = t405;
    *(uint8_t*)0x7fff001fefd4 = t406;
    *(uint8_t*)0x7fff001fefd3 = t407;
    *(uint8_t*)0x7fff001fefd2 = t408;
    *(uint8_t*)0x7fff001fefd1 = t409;
    *(uint64_t*)0x7fff001fefd0 = v9564;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t410;
    *(uint8_t*)0x7fff001fefce = t411;
    *(uint8_t*)0x7fff001fefcd = t412;
    *(uint8_t*)0x7fff001fefcc = t413;
    *(uint8_t*)0x7fff001fefcb = t414;
    *(uint8_t*)0x7fff001fefca = t415;
    *(uint8_t*)0x7fff001fefc9 = t416;
    *(uint64_t*)0x7fff001fefc8 = v9522;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t417;
    *(uint8_t*)0x7fff001fefc6 = t418;
    *(uint8_t*)0x7fff001fefc5 = t419;
    *(uint8_t*)0x7fff001fefc4 = t420;
    *(uint8_t*)0x7fff001fefc3 = t421;
    *(uint8_t*)0x7fff001fefc2 = t422;
    *(uint8_t*)0x7fff001fefc1 = t423;
    *(uint64_t*)0x7fff001fefc0 = v9578;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t424;
    *(uint8_t*)0x7fff001fefbe = t425;
    *(uint8_t*)0x7fff001fefbd = t426;
    *(uint8_t*)0x7fff001fefbc = t427;
    *(uint8_t*)0x7fff001fefbb = t428;
    *(uint8_t*)0x7fff001fefba = t429;
    *(uint8_t*)0x7fff001fefb9 = t430;
    *(uint64_t*)0x7fff001fefb8 = v9556;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9710;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v9710;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
    *(uint64_t*)0x7fff001fefb0 = v9704;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9809;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v9706;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t438;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9828;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t440;
    *(uint8_t*)0x7fff001fefa6 = t441;
    *(uint8_t*)0x7fff001fefa5 = t442;
    *(uint8_t*)0x7fff001fefa4 = t443;
    *(uint8_t*)0x7fff001fefa3 = t444;
    *(uint8_t*)0x7fff001fefa2 = t445;
    *(uint8_t*)0x7fff001fefa1 = t446;
    *(uint64_t*)0x7fff001fefa0 = v9550;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;
```
