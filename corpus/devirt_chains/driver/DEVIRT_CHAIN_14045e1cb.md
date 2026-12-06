# Devirtualized pseudocode — chain driver_14045e1cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e1cb` |
| seed | `0xd4a4d1c012f58f9d` |
| insns_emulated | `4000` |
| expected_insns | `1551` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2586e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1478 |
| raw mem_writes | 6252 |
| stmts after lifting | 3110 |
| constant-only writes before fold | 1580 |
| constant-only writes after fold  | 1580 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1064 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25870
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3466)
    t2 = (v5626 ^ v5622)
    t3 = (v5628 * v5622)
    t4 = (v5639 >> 0x3c)
    t5 = (v5648 >> 0x20)
    t6 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
    t7 = (v5657 ^ v5635)
    t8 = (v5673 ^ v5671)
    t9 = (v5675 * v5671)
   t10 = (v5686 >> 0x3c)
   t11 = (v5695 >> 0x20)
   t12 = (v5697 >> (zext<64>(extract<7:0>(v5688)) & 0x3f))
   t13 = (v5664 * v5622)
   t14 = (v5704 ^ v5682)
   t15 = (v5715 * v5671)
   t16 = (v5711 ^ v5722)
   t17 = (v5735 ^ v5733)
   t18 = (v5737 * v5733)
   t19 = (v5748 >> 0x3c)
   t20 = (v5757 >> 0x20)
   t21 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
   t22 = (v5773 ^ v5726)
   t23 = (v5766 ^ v5744)
   t24 = (v5782 * v5733)
   t25 = (v5789 ^ v5722)
   t26 = (v5800 ^ v5793)
   t27 = (v5802 | v5775)
   t28 = concat(0x0, ((v5852 == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, (((v5852 == 1) ? 0x1 : 0x0) & 0x1))
   t30 = (v5865 ^ v5863)
   t31 = (v5867 * v5863)
   t32 = (v5878 >> 0x3c)
   t33 = (v5887 >> 0x20)
   t34 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t35 = (v5896 ^ v5874)
   t36 = (v5903 * v5863)
   t37 = (v5910 ^ v5722)
   t38 = concat(0x0, ((v5929 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5942)
   t40 = zext<?>(v5945)
   t41 = (v5968 ^ v5966)
   t42 = (v5970 * v5966)
   t43 = (v5981 >> 0x3c)
   t44 = (v5990 >> 0x20)
   t45 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t46 = (v5999 ^ v5977)
   t47 = (v6006 * v5966)
   t48 = (v6013 ^ v5722)
   t49 = (v6017 - v5614)
   t50 = (v6024 - v5843)
   t51 = (v6080 + v6032)
   t52 = (v6082 * v5953)
   t53 = (v5843 + v6154)
   t54 = (v6449 + v5614)
   t55 = (v6469 - v6154)
   t56 = (v6485 - v6451)
   t57 = (v6477 - v6495)
   t58 = (v6518 + v6510)
   t59 = (v6451 + v3386)
   t60 = (v6528 + v6495)
   t61 = (v6544 + v6536)
   t62 = (v6546 + v6554)
   t63 = (v6661 - v6679)
   t64 = (v6702 + v6694)
   t65 = (v6616 - v6712)
   t66 = -(v6679)
   t67 = (v6780 | v5830)
   t68 = (v6704 * v6782)
   t69 = (v6764 - v6789)
   t70 = (v6814 - v6789)
   t71 = (v6772 + v6789)
   t72 = (v6816 - v6832)
   t73 = (v6824 + v6832)
   t74 = (v6844 + v6854)
   t75 = (v6866 - v6868)
   t76 = (v6579 | v6793)
   t77 = (v6949 + v6868)
   t78 = zext<?>(v6978)
   t79 = zext<?>(v6986)
   t80 = zext<?>(v7019)
   t81 = zext<?>(v7022)
   t82 = zext<?>(v7032)
   t83 = (v7056 >> 0x1c)
   t84 = zext<?>(v7065)
   t85 = zext<?>(v7068)
   t86 = zext<?>(v7076)
   t87 = zext<?>(v7079)
   t88 = concat(0x0, (((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v7148)
   t90 = zext<?>(v7164)
   t91 = zext<?>(v7173)
   t92 = (v7165 << 0x1c)
   t93 = (v7195 >> 0x38)
   t94 = concat(0x0, extract<7:0>(v7197))
   t95 = concat(extract<63:8>(v7069), 0x0)
   t96 = concat(extract<63:8>(v7149), (((~(v7265) & ~(v7269)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v7273)
   t98 = zext<?>(v7282)
   t99 = concat(extract<63:8>(v7174), ((v7296 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7296 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, (((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7296 == 1) ? 0x1 : 0x0)) | (((~(v7265) & ~(v7269)) == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, ((((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7296 == 1) ? 0x1 : 0x0)) | (((~(v7265) & ~(v7269)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7197)))
  t103 = concat(0x0, (extract<7:0>(v7197) - ((((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7296 == 1) ? 0x1 : 0x0)) | (((~(v7265) & ~(v7269)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7197))))
  t104 = (v7346 & v7188)
  t105 = zext<?>(v7356)
  t106 = (v7357 << 0x38)
  t107 = (v7348 | v7359)
  t108 = (v7373 - v7366)
  t109 = (v7394 * v7375)
  t110 = zext<?>(v7426)
  t111 = (v7445 >> 0x1a)
  t112 = zext<?>(v7472)
  t113 = zext<?>(v7475)
  t114 = concat(0x0, (((~(v7492) & ~(v7496)) == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((~(v7513) & ~(v7517)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v7521)
  t117 = zext<?>(v7532)
  t118 = zext<?>(v7540)
  t119 = zext<?>(v7549)
  t120 = zext<?>(v7558)
  t121 = (v7550 << 0x1a)
  t122 = (v7591 >> 0x34)
  t123 = zext<?>(v7611)
  t124 = concat(0x0, (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v7638)
  t126 = concat(0x0, ((v7659 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7663)
  t128 = zext<?>(v7671)
  t129 = concat(0x0, (((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v7735)
  t131 = zext<?>(v7744)
  t132 = concat(0x0, ((v7765 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v7769)
  t134 = zext<?>(v7777)
  t135 = zext<?>(v7785)
  t136 = zext<?>(v7794)
  t137 = zext<?>(v7803)
  t138 = zext<?>(v7812)
  t139 = (v7821 & v7573)
  t140 = (v7813 << 0x34)
  t141 = (v7823 | v7830)
  t142 = (v7837 - v7366)
  t143 = (v7852 + v7366)
  t144 = (v7844 - v7852)
  t145 = (v7864 - v7852)
  t146 = (v7854 + v7876)
  t147 = (v7866 - v7876)
  t148 = (v7898 + v7880)
  t149 = (v7949 * v7957)
  t150 = (v7959 + v7935)
  t151 = -(v7963)
  t152 = -(v7971)
  t153 = (v7979 + v8003)
  t154 = (v7987 - v8003)
  t155 = (v8023 + v8007)
  t156 = (v8166 - v8170)
  t157 = (v8180 + v8172)
  t158 = (v8190 + v8170)
  t159 = (v8262 - v8256)
  t160 = (v8270 * v7957)
  t161 = (v8278 + v8256)
  t162 = (v8298 - v8282)
  t163 = -(v8282)
  t164 = (v8290 + v8316)
  t165 = (v8300 - v8316)
  t166 = (v8336 + v8320)
  t167 = (v8426 * v5946)
  t168 = (v8416 - v8434)
  t169 = (v8446 + v8438)
  t170 = (v8438 - v8456)
  t171 = (v8468 + v8460)
  t172 = (v8498 + v8434)
  t173 = (v8506 + v8456)
  t174 = (v8514 + v8478)
  t175 = (v8530 + v8522)
  t176 = (v8532 + v7696)
  t177 = (v8896 ^ v8894)
  t178 = (v8898 * v8894)
  t179 = (v8909 >> 0x3c)
  t180 = (v8918 >> 0x20)
  t181 = (v8920 >> (zext<64>(extract<7:0>(v8911)) & 0x3f))
  t182 = (v8936 ^ v8934)
  t183 = (v8938 * v8934)
  t184 = (v8949 >> 0x3c)
  t185 = (v8958 >> 0x20)
  t186 = (v8960 >> (zext<64>(extract<7:0>(v8951)) & 0x3f))
  t187 = (v8927 ^ v8905)
  t188 = (v8974 * v8894)
  t189 = (v8967 ^ v8945)
  t190 = (v8985 * v8934)
  t191 = (v9002 ^ v8998)
  t192 = (v9004 * v8998)
  t193 = (v9015 >> 0x3c)
  t194 = (v9024 >> 0x20)
  t195 = (v9026 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t196 = (v9033 ^ v9011)
  t197 = (v9040 * v8998)
  t198 = (v9047 ^ v8981)
  t199 = (v9060 ^ v9058)
  t200 = (v9075 * v9058)
  t201 = (v9086 >> 0x3c)
  t202 = (v9095 >> 0x20)
  t203 = (v9097 >> (zext<64>(extract<7:0>(v9088)) & 0x3f))
  t204 = (v9111 ^ v9051)
  t205 = (v9104 ^ v9082)
  t206 = (v9120 * v9058)
  t207 = (v9127 ^ v8981)
  t208 = (v9138 ^ v9131)
  t209 = (v8700 ^ v2403)
  t210 = (v8996 ^ v8981)
  t211 = (v9204 + v9184)
  t212 = (v9140 | v9113)
  t213 = concat(0x0, ((v9226 == 1) ? 0x1 : 0x0))
  t214 = (v9062 ^ v9230)
  t215 = (v9232 * v9230)
  t216 = (v9243 >> 0x3c)
  t217 = (v9252 >> 0x20)
  t218 = (v9254 >> (zext<64>(extract<7:0>(v9245)) & 0x3f))
  t219 = (v9261 ^ v9239)
  t220 = (v9268 * v9230)
  t221 = (v9275 ^ v8981)
  t222 = concat(0x0, ((v9294 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v9436)
  t224 = (v9206 * v9444)
  t225 = (v9574 - v9559)
  t226 = (v9908 - v9559)
  t227 = (v9910 - v9597)
  t228 = (v9926 + v9918)
  t229 = (v9559 + v9307)
  t230 = (v9936 + v9597)
  t231 = (v9952 + v9944)
  t232 = (v9320 - v9985)
  t233 = (v9987 * v9437)
  t234 = (v10021 + v9985)
  t235 = -(v10025)
  t236 = (v10025 + v10049)
  t237 = (v10053 - v10049)
  t238 = (v10113 - v10115)
  t239 = (v10134 + v10115)
  t240 = (v10171 & v10169)
  t241 = (v10159 & v10169)
  t242 = (v10187 >> 0x24)
  t243 = zext<?>(v10205)
  t244 = zext<?>(v10221)
  t245 = zext<?>(v10245)
  t246 = (v10246 << 0x24)
  t247 = (v10148 - v10272)
  t248 = (v10368 * v10272)
  t249 = (v10272 - v10374)
  t250 = (v10370 - v10374)
  t251 = (v10374 + v10384)
  t252 = (v10388 - v10384)
  t253 = (v10435 * v10437)
  t254 = (v10443 + v10437)
  t255 = (v10466 * v10468)
  t256 = (v10474 + v10470)
  t257 = (v10496 * v10492)
  t258 = (v10498 + v10490)
  t259 = (v10510 * v10490)
  t260 = (v10516 * v10492)
  t261 = (v10518 + v10512)
  t262 = zext<?>(v10553)
  t263 = (v10556 - v10554)
  t264 = (v10566 + v10554)
  t265 = (v10591 - v10589)
  t266 = (v10593 * v10468)
  t267 = -(v10589)
  t268 = (v10589 + v10601)
  t269 = (v10607 - v10601)
  t270 = (v10631 + v10615)
  t271 = (v10654 + v10656)
  t272 = (v10658 + v9184)
  t273 = zext<?>(v10701)
  t274 = zext<?>(v10714)
  t275 = (v10666 >> 0x20)
  t276 = zext<?>(v10739)
  t277 = zext<?>(v10752)
  t278 = (v10781 + v10656)
  t279 = (v10783 + v9901)
  t280 = (v10810 * v10468)
  t281 = (v10470 - v10484)
  t282 = (v10824 + v10816)
  t283 = (v10812 + v8598)
  t284 = (v10838 + v10484)
  t285 = (v10854 + v9966)
  t286 = (v10870 + v10862)
  t287 = (v11046 * v11044)
  t288 = (v11052 >> 0x20)
  t289 = (v11061 >> 0x3c)
  t290 = (v11054 >> (zext<64>(extract<7:0>(v11063)) & 0x3f))
  t291 = (v11070 ^ v11048)
  t292 = (v11079 * v11044)
  t293 = (v11086 ^ v11040)
  t294 = (v11042 << 0x30)
  t295 = (v11097 | v10936)
  t296 = (v11111 * v11090)
  t297 = -(v11113)
  t298 = (v11129 * v11090)
  t299 = (v11135 ^ v11040)
  t300 = (v11137 ^ v11131)
  t301 = (v11151 * v11090)
  t302 = (v11157 - v11153)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2050)
  t311 = extract<55:48>(v2050)
  t312 = extract<47:40>(v2050)
  t313 = extract<39:32>(v2050)
  t314 = extract<31:24>(v2050)
  t315 = extract<23:16>(v2050)
  t316 = extract<15:8>(v2050)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2051)
  t339 = extract<55:48>(v2051)
  t340 = extract<47:40>(v2051)
  t341 = extract<39:32>(v2051)
  t342 = extract<31:24>(v2051)
  t343 = extract<23:16>(v2051)
  t344 = extract<15:8>(v2051)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2057)
  t360 = extract<55:48>(v2057)
  t361 = extract<47:40>(v2057)
  t362 = extract<39:32>(v2057)
  t363 = extract<31:24>(v2057)
  t364 = extract<23:16>(v2057)
  t365 = extract<15:8>(v2057)
  t366 = extract<63:56>(v2403)
  t367 = extract<55:48>(v2403)
  t368 = extract<47:40>(v2403)
  t369 = extract<39:32>(v2403)
  t370 = extract<31:24>(v2403)
  t371 = extract<23:16>(v2403)
  t372 = extract<15:8>(v2403)
  t373 = extract<63:56>(v2059)
  t374 = extract<55:48>(v2059)
  t375 = extract<47:40>(v2059)
  t376 = extract<39:32>(v2059)
  t377 = extract<31:24>(v2059)
  t378 = extract<23:16>(v2059)
  t379 = extract<15:8>(v2059)
  t380 = extract<63:56>(v2049)
  t381 = extract<55:48>(v2049)
  t382 = extract<47:40>(v2049)
  t383 = extract<39:32>(v2049)
  t384 = extract<31:24>(v2049)
  t385 = extract<23:16>(v2049)
  t386 = extract<15:8>(v2049)
  t387 = extract<63:56>(v3399)
  t388 = extract<55:48>(v3399)
  t389 = extract<47:40>(v3399)
  t390 = extract<39:32>(v3399)
  t391 = extract<31:24>(v3399)
  t392 = extract<23:16>(v3399)
  t393 = extract<15:8>(v3399)
  t394 = extract<63:56>(v3412)
  t395 = extract<55:48>(v3412)
  t396 = extract<47:40>(v3412)
  t397 = extract<39:32>(v3412)
  t398 = extract<31:24>(v3412)
  t399 = extract<23:16>(v3412)
  t400 = extract<15:8>(v3412)
  t401 = extract<63:56>(v3425)
  t402 = extract<55:48>(v3425)
  t403 = extract<47:40>(v3425)
  t404 = extract<39:32>(v3425)
  t405 = extract<31:24>(v3425)
  t406 = extract<23:16>(v3425)
  t407 = extract<15:8>(v3425)
  t408 = extract<63:56>(v3440)
  t409 = extract<55:48>(v3440)
  t410 = extract<47:40>(v3440)
  t411 = extract<39:32>(v3440)
  t412 = extract<31:24>(v3440)
  t413 = extract<23:16>(v3440)
  t414 = extract<15:8>(v3440)
  t415 = extract<63:56>(v3453)
  t416 = extract<55:48>(v3453)
  t417 = extract<47:40>(v3453)
  t418 = extract<39:32>(v3453)
  t419 = extract<31:24>(v3453)
  t420 = extract<23:16>(v3453)
  t421 = extract<15:8>(v3453)
  t422 = extract<31:0>(v2057)
  t423 = extract<63:56>(v3467)
  t424 = extract<55:48>(v3467)
  t425 = extract<47:40>(v3467)
  t426 = extract<39:32>(v3467)
  t427 = extract<63:56>(v3480)
  t428 = extract<55:48>(v3480)
  t429 = extract<47:40>(v3480)
  t430 = extract<39:32>(v3480)
  t431 = extract<31:24>(v3480)
  t432 = extract<23:16>(v3480)
  t433 = extract<15:8>(v3480)
  t434 = extract<63:56>(v3493)
  t435 = extract<55:48>(v3493)
  t436 = extract<47:40>(v3493)
  t437 = extract<39:32>(v3493)
  t438 = extract<31:24>(v3493)
  t439 = extract<23:16>(v3493)
  t440 = extract<15:8>(v3493)
  t441 = (v5914 - v5921)
  t442 = (((v5852 == 1) ? 0x1 : 0x0) & 0x1)
  t443 = zext<?>(v5941)
  t444 = (extract<31:0>(v5939) & v5942)
  t445 = extract<63:56>(v5946)
  t446 = extract<55:48>(v5946)
  t447 = extract<47:40>(v5946)
  t448 = extract<39:32>(v5946)
  t449 = extract<31:24>(v5945)
  t450 = extract<23:16>(v5945)
  t451 = extract<15:8>(v5945)
  t452 = extract<63:56>(v6558)
  t453 = extract<55:48>(v6558)
  t454 = extract<47:40>(v6558)
  t455 = extract<39:32>(v6558)
  t456 = extract<31:24>(v6558)
  t457 = extract<23:16>(v6558)
  t458 = extract<15:8>(v6558)
  t459 = extract<63:56>(v6782)
  t460 = extract<55:48>(v6782)
  t461 = extract<47:40>(v6782)
  t462 = extract<39:32>(v6782)
  t463 = extract<31:24>(v6782)
  t464 = extract<23:16>(v6782)
  t465 = extract<15:8>(v6782)
  t466 = extract<63:56>(v6917)
  t467 = extract<55:48>(v6917)
  t468 = extract<47:40>(v6917)
  t469 = extract<39:32>(v6917)
  t470 = extract<31:24>(v6917)
  t471 = extract<23:16>(v6917)
  t472 = extract<15:8>(v6917)
  t473 = extract<63:56>(v6953)
  t474 = extract<55:48>(v6953)
  t475 = extract<47:40>(v6953)
  t476 = extract<39:32>(v6953)
  t477 = extract<31:24>(v6953)
  t478 = extract<23:16>(v6953)
  t479 = extract<15:8>(v6953)
  t480 = extract<31:0>(v6976)
  t481 = extract<31:24>(v6976)
  t482 = extract<23:16>(v6976)
  t483 = extract<15:8>(v6976)
  t484 = (v7019 & 0xfffffff)
  t485 = (v6986 & 0xfffffff)
  t486 = extract<31:0>(v7058)
  t487 = (v7065 & 0xfffffff)
  t488 = -(v7032)
  t489 = (v7076 & 0xfffffff)
  t490 = -(extract<31:0>(v7119))
  t491 = (0xfffffff & v7164)
  t492 = (v7173 - v7148)
  t493 = (v7079 + extract<31:0>(v7119))
  t494 = -(v7273)
  t495 = (v7282 & 0xfffffff)
  t496 = (extract<7:0>(v7197) - ((((((~(v7113) & ~(v7117)) == 1) ? 0x1 : 0x0) & ((v7296 == 1) ? 0x1 : 0x0)) | (((~(v7265) & ~(v7269)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7197)))
  t497 = zext<?>(v7355)
  t498 = extract<63:56>(v7375)
  t499 = extract<55:48>(v7375)
  t500 = extract<47:40>(v7375)
  t501 = extract<39:32>(v7375)
  t502 = extract<31:24>(v7375)
  t503 = extract<23:16>(v7375)
  t504 = extract<15:8>(v7375)
  t505 = extract<63:56>(v7396)
  t506 = extract<55:48>(v7396)
  t507 = extract<47:40>(v7396)
  t508 = extract<39:32>(v7396)
  t509 = extract<31:24>(v7396)
  t510 = extract<23:16>(v7396)
  t511 = extract<15:8>(v7396)
  t512 = (v6986 & 0x3ffffff)
  t513 = extract<31:0>(v7447)
  t514 = -(v7426)
  t515 = (v7472 + extract<31:0>(v7500))
  t516 = (v7521 & 0x3ffffff)
  t517 = (v7521 - v7475)
  t518 = (v7540 - extract<31:0>(v7519))
  t519 = (0x3ffffff & v7549)
  t520 = extract<63:56>(v7573)
  t521 = extract<55:48>(v7573)
  t522 = extract<47:40>(v7573)
  t523 = extract<39:32>(v7573)
  t524 = extract<31:24>(v7573)
  t525 = extract<23:16>(v7573)
  t526 = extract<15:8>(v7573)
  t527 = extract<31:0>(v7593)
  t528 = -(v7532)
  t529 = (extract<31:0>(v7447) + extract<31:0>(v7500))
  t530 = (v7638 & 0x3ffffff)
  t531 = (extract<31:0>(v7661) & extract<31:0>(v7500))
  t532 = (v7663 | extract<31:0>(v7636))
  t533 = (v7558 - v7532)
  t534 = extract<63:56>(v7696)
  t535 = extract<55:48>(v7696)
  t536 = extract<47:40>(v7696)
  t537 = extract<39:32>(v7696)
  t538 = extract<31:24>(v7696)
  t539 = extract<23:16>(v7696)
  t540 = extract<15:8>(v7696)
  t541 = extract<63:56>(v6858)
  t542 = extract<55:48>(v6858)
  t543 = extract<47:40>(v6858)
  t544 = extract<39:32>(v6858)
  t545 = extract<31:24>(v6858)
  t546 = extract<23:16>(v6858)
  t547 = extract<15:8>(v6858)
  t548 = extract<63:56>(v7722)
  t549 = extract<55:48>(v7722)
  t550 = extract<47:40>(v7722)
  t551 = extract<39:32>(v7722)
  t552 = extract<31:24>(v7722)
  t553 = extract<23:16>(v7722)
  t554 = extract<15:8>(v7722)
  t555 = (v7475 + extract<31:0>(v7519))
  t556 = -(v7735)
  t557 = (v7744 & 0x3ffffff)
  t558 = (extract<31:0>(v7767) & extract<31:0>(v7519))
  t559 = (v7769 | extract<31:0>(v7720))
  t560 = (v7777 + v7611)
  t561 = extract<31:0>(v7619)
  t562 = (v7794 + v7671)
  t563 = (v7803 - v7785)
  t564 = extract<63:56>(v7902)
  t565 = extract<55:48>(v7902)
  t566 = extract<47:40>(v7902)
  t567 = extract<39:32>(v7902)
  t568 = extract<31:24>(v7902)
  t569 = extract<23:16>(v7902)
  t570 = extract<15:8>(v7902)
  t571 = extract<63:56>(v8027)
  t572 = extract<55:48>(v8027)
  t573 = extract<47:40>(v8027)
  t574 = extract<39:32>(v8027)
  t575 = extract<31:24>(v8027)
  t576 = extract<23:16>(v8027)
  t577 = extract<15:8>(v8027)
  t578 = extract<63:56>(v8194)
  t579 = extract<55:48>(v8194)
  t580 = extract<47:40>(v8194)
  t581 = extract<39:32>(v8194)
  t582 = extract<31:24>(v8194)
  t583 = extract<23:16>(v8194)
  t584 = extract<15:8>(v8194)
  t585 = extract<63:56>(v8340)
  t586 = extract<55:48>(v8340)
  t587 = extract<47:40>(v8340)
  t588 = extract<39:32>(v8340)
  t589 = extract<31:24>(v8340)
  t590 = extract<23:16>(v8340)
  t591 = extract<15:8>(v8340)
  t592 = extract<63:56>(v8558)
  t593 = extract<55:48>(v8558)
  t594 = extract<47:40>(v8558)
  t595 = extract<39:32>(v8558)
  t596 = extract<31:24>(v8558)
  t597 = extract<23:16>(v8558)
  t598 = extract<15:8>(v8558)
  t599 = extract<63:56>(v9000)
  t600 = extract<55:48>(v9000)
  t601 = extract<47:40>(v9000)
  t602 = extract<39:32>(v9000)
  t603 = extract<31:24>(v9000)
  t604 = extract<23:16>(v9000)
  t605 = extract<15:8>(v9000)
  t606 = extract<63:56>(v9147)
  t607 = extract<55:48>(v9147)
  t608 = extract<47:40>(v9147)
  t609 = extract<39:32>(v9147)
  t610 = extract<31:24>(v9147)
  t611 = extract<23:16>(v9147)
  t612 = extract<15:8>(v9147)
  t613 = extract<63:56>(v9184)
  t614 = extract<55:48>(v9184)
  t615 = extract<47:40>(v9184)
  t616 = extract<39:32>(v9184)
  t617 = extract<31:24>(v9184)
  t618 = extract<23:16>(v9184)
  t619 = extract<15:8>(v9184)
  t620 = (v9279 - v9286)
  t621 = extract<63:56>(v9307)
  t622 = extract<55:48>(v9307)
  t623 = extract<47:40>(v9307)
  t624 = extract<39:32>(v9307)
  t625 = extract<31:24>(v9307)
  t626 = extract<23:16>(v9307)
  t627 = extract<15:8>(v9307)
  t628 = extract<63:56>(v9322)
  t629 = extract<55:48>(v9322)
  t630 = extract<47:40>(v9322)
  t631 = extract<39:32>(v9322)
  t632 = extract<31:24>(v9322)
  t633 = extract<23:16>(v9322)
  t634 = extract<15:8>(v9322)
  t635 = extract<63:56>(v9335)
  t636 = extract<55:48>(v9335)
  t637 = extract<47:40>(v9335)
  t638 = extract<39:32>(v9335)
  t639 = extract<31:24>(v9335)
  t640 = extract<23:16>(v9335)
  t641 = extract<15:8>(v9335)
  t642 = extract<63:56>(v9348)
  t643 = extract<55:48>(v9348)
  t644 = extract<47:40>(v9348)
  t645 = extract<39:32>(v9348)
  t646 = extract<31:24>(v9348)
  t647 = extract<23:16>(v9348)
  t648 = extract<15:8>(v9348)
  t649 = extract<63:56>(v9361)
  t650 = extract<55:48>(v9361)
  t651 = extract<47:40>(v9361)
  t652 = extract<39:32>(v9361)
  t653 = extract<31:24>(v9361)
  t654 = extract<23:16>(v9361)
  t655 = extract<15:8>(v9361)
  t656 = extract<63:56>(v9374)
  t657 = extract<55:48>(v9374)
  t658 = extract<47:40>(v9374)
  t659 = extract<39:32>(v9374)
  t660 = extract<31:24>(v9374)
  t661 = extract<23:16>(v9374)
  t662 = extract<15:8>(v9374)
  t663 = extract<63:56>(v9387)
  t664 = extract<55:48>(v9387)
  t665 = extract<47:40>(v9387)
  t666 = extract<39:32>(v9387)
  t667 = extract<31:24>(v9387)
  t668 = extract<23:16>(v9387)
  t669 = extract<15:8>(v9387)
  t670 = extract<63:56>(v9400)
  t671 = extract<55:48>(v9400)
  t672 = extract<47:40>(v9400)
  t673 = extract<39:32>(v9400)
  t674 = extract<31:24>(v9400)
  t675 = extract<23:16>(v9400)
  t676 = extract<15:8>(v9400)
  t677 = extract<63:56>(v9413)
  t678 = extract<55:48>(v9413)
  t679 = extract<47:40>(v9413)
  t680 = extract<39:32>(v9413)
  t681 = extract<31:24>(v9413)
  t682 = extract<23:16>(v9413)
  t683 = extract<15:8>(v9413)
  t684 = (extract<31:0>(v9434) & extract<31:0>(v9228))
  t685 = extract<63:56>(v9437)
  t686 = extract<55:48>(v9437)
  t687 = extract<47:40>(v9437)
  t688 = extract<39:32>(v9437)
  t689 = extract<31:24>(v9436)
  t690 = extract<23:16>(v9436)
  t691 = extract<15:8>(v9436)
  t692 = extract<63:56>(v9966)
  t693 = extract<55:48>(v9966)
  t694 = extract<47:40>(v9966)
  t695 = extract<39:32>(v9966)
  t696 = extract<31:24>(v9966)
  t697 = extract<23:16>(v9966)
  t698 = extract<15:8>(v9966)
  t699 = extract<63:56>(v10081)
  t700 = extract<55:48>(v10081)
  t701 = extract<47:40>(v10081)
  t702 = extract<39:32>(v10081)
  t703 = extract<31:24>(v10081)
  t704 = extract<23:16>(v10081)
  t705 = extract<15:8>(v10081)
  t706 = extract<31:0>(v10189)
  t707 = (v10180 - v10173)
  t708 = (extract<31:0>(v10189) + zext<?>(v10215))
  t709 = (v10221 - (v10205 + zext<?>(v10239)))
  t710 = extract<63:56>(v10138)
  t711 = extract<55:48>(v10138)
  t712 = extract<47:40>(v10138)
  t713 = extract<39:32>(v10138)
  t714 = extract<31:24>(v10138)
  t715 = extract<23:16>(v10138)
  t716 = extract<15:8>(v10138)
  t717 = extract<63:56>(v10318)
  t718 = extract<55:48>(v10318)
  t719 = extract<47:40>(v10318)
  t720 = extract<39:32>(v10318)
  t721 = extract<31:24>(v10318)
  t722 = extract<23:16>(v10318)
  t723 = extract<15:8>(v10318)
  t724 = extract<63:56>(v10416)
  t725 = extract<55:48>(v10416)
  t726 = extract<47:40>(v10416)
  t727 = extract<39:32>(v10416)
  t728 = extract<31:24>(v10416)
  t729 = extract<23:16>(v10416)
  t730 = extract<15:8>(v10416)
  t731 = extract<63:56>(v10447)
  t732 = extract<55:48>(v10447)
  t733 = extract<47:40>(v10447)
  t734 = extract<39:32>(v10447)
  t735 = extract<31:24>(v10447)
  t736 = extract<23:16>(v10447)
  t737 = extract<15:8>(v10447)
  t738 = extract<63:56>(v10534)
  t739 = extract<55:48>(v10534)
  t740 = extract<47:40>(v10534)
  t741 = extract<39:32>(v10534)
  t742 = extract<31:24>(v10534)
  t743 = extract<23:16>(v10534)
  t744 = extract<15:8>(v10534)
  t745 = extract<31:0>(v10437)
  t746 = extract<63:56>(v10570)
  t747 = extract<55:48>(v10570)
  t748 = extract<47:40>(v10570)
  t749 = extract<39:32>(v10570)
  t750 = extract<31:24>(v10570)
  t751 = extract<23:16>(v10570)
  t752 = extract<15:8>(v10570)
  t753 = extract<63:56>(v10635)
  t754 = extract<55:48>(v10635)
  t755 = extract<47:40>(v10635)
  t756 = extract<39:32>(v10635)
  t757 = extract<31:24>(v10635)
  t758 = extract<23:16>(v10635)
  t759 = extract<15:8>(v10635)
  t760 = (0x77239018 - extract<31:0>(v10666))
  t761 = extract<31:0>(v10666)
  t762 = extract<31:24>(v10666)
  t763 = extract<23:16>(v10666)
  t764 = extract<15:8>(v10666)
  t765 = (0xa30d88cf - extract<31:0>(v10730))
  t766 = extract<31:0>(v10730)
  t767 = extract<31:24>(v10730)
  t768 = extract<23:16>(v10730)
  t769 = extract<15:8>(v10730)
  t770 = extract<7:0>(v10730)
  t771 = extract<63:56>(v10791)
  t772 = extract<55:48>(v10791)
  t773 = extract<47:40>(v10791)
  t774 = extract<39:32>(v10791)
  t775 = extract<31:24>(v10791)
  t776 = extract<23:16>(v10791)
  t777 = extract<15:8>(v10791)
  t778 = extract<63:56>(v10918)
  t779 = extract<55:48>(v10918)
  t780 = extract<47:40>(v10918)
  t781 = extract<39:32>(v10918)
  t782 = extract<31:24>(v10918)
  t783 = extract<23:16>(v10918)
  t784 = extract<15:8>(v10918)
  t785 = extract<63:56>(v10926)
  t786 = extract<55:48>(v10926)
  t787 = extract<47:40>(v10926)
  t788 = extract<39:32>(v10926)
  t789 = extract<31:24>(v10926)
  t790 = extract<23:16>(v10926)
  t791 = extract<15:8>(v10926)
  t792 = extract<63:56>(v10958)
  t793 = extract<55:48>(v10958)
  t794 = extract<47:40>(v10958)
  t795 = extract<39:32>(v10958)
  t796 = extract<31:24>(v10958)
  t797 = extract<23:16>(v10958)
  t798 = extract<15:8>(v10958)
  t799 = extract<63:56>(v10956)
  t800 = extract<55:48>(v10956)
  t801 = extract<47:40>(v10956)
  t802 = extract<39:32>(v10956)
  t803 = extract<31:24>(v10956)
  t804 = extract<23:16>(v10956)
  t805 = extract<15:8>(v10956)
  t806 = extract<7:0>(v11104)
  t807 = (0x2 * extract<7:0>(v11104))
  t808 = (0x3 * extract<7:0>(v11104))
  t809 = (0x4 * extract<7:0>(v11104))
  t810 = (0x5 * extract<7:0>(v11104))
  t811 = (0x6 * extract<7:0>(v11104))
  t812 = (0x7 * extract<7:0>(v11104))
  t813 = (0x8 * extract<7:0>(v11104))
  t814 = (0x9 * extract<7:0>(v11104))
  t815 = (0xa * extract<7:0>(v11104))
  t816 = (0xb * extract<7:0>(v11104))
  t817 = (0xc * extract<7:0>(v11104))
  t818 = (0xd * extract<7:0>(v11104))
  t819 = (0xe * extract<7:0>(v11104))
  t820 = (0xf * extract<7:0>(v11104))
  t821 = (0x10 * extract<7:0>(v11104))
  t822 = (0x11 * extract<7:0>(v11104))
  t823 = (0x12 * extract<7:0>(v11104))
  t824 = (0x13 * extract<7:0>(v11104))
  t825 = (0x14 * extract<7:0>(v11104))
  t826 = (0x15 * extract<7:0>(v11104))
  t827 = (0x16 * extract<7:0>(v11104))
  t828 = (0x17 * extract<7:0>(v11104))
  t829 = (0x18 * extract<7:0>(v11104))
  t830 = (0x19 * extract<7:0>(v11104))
  t831 = (0x1a * extract<7:0>(v11104))
  t832 = (0x1b * extract<7:0>(v11104))
  t833 = (0x1c * extract<7:0>(v11104))
  t834 = (0x1d * extract<7:0>(v11104))
  t835 = (0x1e * extract<7:0>(v11104))
  t836 = (0x1f * extract<7:0>(v11104))
  t837 = (0x20 * extract<7:0>(v11104))
  t838 = (0x21 * extract<7:0>(v11104))
  t839 = (0x22 * extract<7:0>(v11104))
  t840 = (0x23 * extract<7:0>(v11104))
  t841 = (0x24 * extract<7:0>(v11104))
  t842 = (0x25 * extract<7:0>(v11104))
  t843 = (0x26 * extract<7:0>(v11104))
  t844 = (0x27 * extract<7:0>(v11104))
  t845 = (0x28 * extract<7:0>(v11104))
  t846 = (0x29 * extract<7:0>(v11104))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427da351: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142655f84: mov rbp, rsp
    rbp = v2770;

    // 0x142655f95: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142655f9d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x142655fa9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142655ff2: imul r8, rdx
    r8 = v2890;

    // 0x14265603a: mov r11, r12
    r11 = v2973;

    // 0x14265604e: mov r14, rsi
    r14 = v2991;

    // 0x142656051: xor r14, rbx
    r14 = v2993;

    // 0x142656058: mov rcx, r14
    rcx = v3004;

    // 0x14265605f: mov rax, r14
    rax = v3004;

    // 0x142656087: mov rbx, rsi
    rbx = v2991;

    // 0x14265608a: xor rbx, r11
    rbx = v3054;

    // 0x142656091: mov rcx, rbx
    rcx = v3065;

    // 0x142656098: mov rdx, rbx
    rdx = v3065;

    // 0x1426560c3: mov rbx, rsi
    rbx = v2991;

    // 0x1426560cd: xor rbx, rax
    rbx = v3121;

    // 0x1426560d4: mov rcx, rbx
    rcx = v3143;

    // 0x1426560db: mov r14, rbx
    r14 = v3143;

    // 0x142656102: or rcx, r11
    rcx = v3114;

    // 0x142656112: xor rsi, r11
    rsi = v3226;

    // 0x142656119: mov rcx, rsi
    rcx = v3235;

    // 0x142656120: mov r14, rsi
    r14 = v3235;

    // 0x14265615e: imul r10, rcx
    r10 = v3035;

    // 0x142656162: mov r9, rcx
    r9 = v3296;

    // 0x142656172: mov r8, qword ptr [rbp - 0x10]
    r8 = v2949;

    // 0x142656176: imul rax, r8
    rax = v3335;

    // 0x14265617d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x142656184: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x14265618e: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x142656196: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x14265619e: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1426561ac: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x1426561b3: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x1426561be: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1426561cc: mov eax, dword ptr [rdx + 0x120]
    rax = t1;

    // 0x1426561d9: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x1426561e4: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x142656211: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2861;

    // 0x142656242: mov r11, qword ptr [rbp - 8]
    r11 = v2846;

    // 0x142656246: imul rax, r11
    rax = v3542;

    // 0x142656261: imul rsi, r9
    rsi = v3569;

    // 0x142656268: mov rdx, r10
    rdx = v3523;

    // 0x142656271: imul rdi, r8
    rdi = v3624;

    // 0x142656275: mov r10, r8
    r10 = v3370;

    // 0x1426562a9: imul r8, r11
    r8 = v3703;

    // 0x1426562c0: mov r11, rsi
    r11 = v3732;

    // 0x142656319: imul rax, r11
    rax = v3774;

    // 0x142656330: imul rdi, r9
    rdi = v3830;

    // 0x14265633d: imul rsi, r10
    rsi = v3872;

    // 0x142656350: mov r12, qword ptr [rbp - 0x80]
    r12 = v2805;

    // 0x142656354: mov r10, r12
    r10 = v3921;

    // 0x14265635a: mov rbx, r12
    rbx = v3921;

    // 0x14265636b: mov r9, r11
    r9 = v3948;

    // 0x142656379: add r9, r8
    r9 = v3961;

    // 0x142656383: mov rdx, rcx
    rdx = v3973;

    // 0x14265638a: add rdx, r9
    rdx = v3965;

    // 0x1426563aa: add r14, r14
    r14 = v4012;

    // 0x1426563b7: add rdx, rdi
    rdx = v4027;

    // 0x1426563ba: mov rax, rdx
    rax = v4029;

    // 0x1426563bd: sub rdx, r14
    rdx = v4029;

    // 0x1426563d4: mov rbx, r12
    rbx = v3921;

    // 0x14265640b: mov r11, rsi
    r11 = v4003;

    // 0x14265645c: mov rcx, r12
    rcx = v3921;

    // 0x142656462: mov rax, r12
    rax = v3921;

    // 0x142656473: mov r10, r8
    r10 = v4321;

    // 0x142656481: add r10, r13
    r10 = v4334;

    // 0x14265648b: mov rdx, r9
    rdx = v4346;

    // 0x142656492: add rdx, r10
    rdx = v4338;

    // 0x1426564af: mov rdi, rdx
    rdi = v4359;

    // 0x1426564b5: add rdx, rsi
    rdx = v4383;

    // 0x1426564b8: add rdi, rdi
    rdi = v4387;

    // 0x1426564bb: mov r14, rdx
    r14 = v4394;

    // 0x1426564be: sub rdx, rdi
    rdx = v4394;

    // 0x1426564d1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2803;

    // 0x1426564ed: imul rsi, qword ptr [rbp - 8]
    rsi = v4467;

    // 0x1426564f2: mov r15, r14
    r15 = v4422;

    // 0x14265651c: mov rax, r12
    rax = v3921;

    // 0x14265651f: mov r14, r12
    r14 = v3921;

    // 0x142656532: mov r8, rbx
    r8 = v4376;

    // 0x142656589: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2818;

    // 0x14265659d: imul rdi, qword ptr [rbp - 0x28]
    rdi = v4738;

    // 0x1426565c9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4768;

    // 0x1426565e2: mov r12, qword ptr [rbp - 0x78]
    r12 = v3508;

    // 0x1426565e6: mov rdi, r12
    rdi = v4827;

    // 0x1426565e9: xor rdi, rsi
    rdi = v4825;

    // 0x1426565f0: mov rcx, rdi
    rcx = v4838;

    // 0x1426565f7: mov rax, rdi
    rax = v4838;

    // 0x14265660b: mov r9, r12
    r9 = v4827;

    // 0x14265660e: xor r9, r8
    r9 = v4867;

    // 0x142656615: mov rcx, r9
    rcx = v4878;

    // 0x14265661c: mov rdx, r9
    rdx = v4878;

    // 0x14265664e: mov rdi, r12
    rdi = v4827;

    // 0x142656651: xor rdi, rax
    rdi = v4946;

    // 0x142656658: mov rcx, rdi
    rcx = v4957;

    // 0x14265665f: mov r8, rdi
    r8 = v4957;

    // 0x14265668a: mov r8, r12
    r8 = v4827;

    // 0x14265668d: xor r8, rax
    r8 = v5013;

    // 0x142656694: mov rcx, r8
    rcx = v5024;

    // 0x14265669b: mov r9, r8
    r9 = v5024;

    // 0x1426566ce: mov r8, r12
    r8 = v4827;

    // 0x1426566d1: xor r8, rdi
    r8 = v5096;

    // 0x1426566d8: mov rcx, r8
    rcx = v5107;

    // 0x1426566df: mov r9, r8
    r9 = v5107;

    // 0x14265670a: mov rbx, rcx
    rbx = v5168;

    // 0x14265671b: mov rdi, r14
    rdi = v4539;

    // 0x14265671e: xor rdi, rax
    rdi = v5188;

    // 0x142656725: mov rcx, rdi
    rcx = v5199;

    // 0x14265672c: mov rdx, rdi
    rdx = v5199;

    // 0x142656740: mov r9, r14
    r9 = v4539;

    // 0x142656743: xor r9, r8
    r9 = v5228;

    // 0x14265674a: mov rcx, r9
    rcx = v5239;

    // 0x142656751: mov r10, r9
    r10 = v5239;

    // 0x142656783: mov r8, r14
    r8 = v4539;

    // 0x142656786: xor r8, rdi
    r8 = v5306;

    // 0x14265678d: mov rcx, r8
    rcx = v5317;

    // 0x142656794: mov r9, r8
    r9 = v5317;

    // 0x1426567bc: mov r11, qword ptr [rbp - 8]
    r11 = v2846;

    // 0x1426567d4: sub rdi, rsi
    rdi = v5399;

    // 0x1426567d7: imul rdi, r8
    rdi = v5401;

    // 0x1426567eb: mov r9, r14
    r9 = v4539;

    // 0x1426567ee: xor r9, r8
    r9 = v5422;

    // 0x1426567f5: mov rcx, r9
    rcx = v5433;

    // 0x1426567fc: mov r10, r9
    r10 = v5433;

    // 0x142656825: mov r10, rcx
    r10 = v5504;

    // 0x142656832: xor r14, rax
    r14 = v5508;

    // 0x142656839: mov rcx, r14
    rcx = v5517;

    // 0x142656840: mov r9, r14
    r9 = v5517;

    // 0x14265685f: add rdi, rsi
    rdi = v5409;

    // 0x142656876: add rdx, rdi
    rdx = v5584;

    // 0x142656883: mov r13, qword ptr [rbp - 0x20]
    r13 = v3480;

    // 0x142656887: mov rax, r13
    rax = v5624;

    // 0x14265688a: xor rax, rdi
    rax = t2;

    // 0x14265688d: imul rax, rdi
    rax = t3;

    // 0x142656891: mov rcx, rax
    rcx = v5635;

    // 0x142656894: shr rcx, 0x3c
    rcx = t4;

    // 0x142656898: mov rsi, rax
    rsi = v5635;

    // 0x14265689b: shr rsi, 0x20
    rsi = t5;

    // 0x14265689f: shr rsi, cl
    rsi = t6;

    // 0x1426568a2: xor rsi, rax
    rsi = t7;

    // 0x1426568af: mov r9, r13
    r9 = v5624;

    // 0x1426568b2: xor r9, r8
    r9 = t8;

    // 0x1426568b5: imul r9, r8
    r9 = t9;

    // 0x1426568b9: mov rcx, r9
    rcx = v5682;

    // 0x1426568bc: shr rcx, 0x3c
    rcx = t10;

    // 0x1426568c0: mov rax, r9
    rax = v5682;

    // 0x1426568c3: shr rax, 0x20
    rax = t11;

    // 0x1426568c7: shr rax, cl
    rax = t12;

    // 0x1426568ca: imul rsi, rdi
    rsi = t13;

    // 0x1426568ce: xor rax, r9
    rax = t14;

    // 0x1426568d1: imul rax, r8
    rax = t15;

    // 0x1426568d5: xor rsi, rax
    rsi = t16;

    // 0x1426568e2: mov r8, r13
    r8 = v5624;

    // 0x1426568e5: xor r8, rdi
    r8 = t17;

    // 0x1426568e8: imul r8, rdi
    r8 = t18;

    // 0x1426568ec: mov rcx, r8
    rcx = v5744;

    // 0x1426568ef: shr rcx, 0x3c
    rcx = t19;

    // 0x1426568f3: mov r9, r8
    r9 = v5744;

    // 0x1426568f6: shr r9, 0x20
    r9 = t20;

    // 0x1426568fa: shr r9, cl
    r9 = t21;

    // 0x142656907: xor rcx, rsi
    rcx = t22;

    // 0x14265690a: xor r9, r8
    r9 = t23;

    // 0x14265690d: imul r9, rdi
    r9 = t24;

    // 0x142656911: xor r9, rax
    r9 = t25;

    // 0x14265691e: xor rdi, r9
    rdi = t26;

    // 0x142656921: mov r9, qword ptr [rbp - 0x28]
    r9 = v3732;

    // 0x142656940: imul rsi, r8
    rsi = v5822;

    // 0x142656944: or rdi, rcx
    rdi = t27;

    // 0x142656947: sete bl
    rbx = t28;

    // 0x14265694a: and bl, r9b
    rbx = t29;

    // 0x142656957: mov r8, r13
    r8 = v5624;

    // 0x14265695a: xor r8, rdi
    r8 = t30;

    // 0x14265695d: imul r8, rdi
    r8 = t31;

    // 0x142656961: mov rcx, r8
    rcx = v5874;

    // 0x142656964: shr rcx, 0x3c
    rcx = t32;

    // 0x142656968: mov r9, r8
    r9 = v5874;

    // 0x14265696b: shr r9, 0x20
    r9 = t33;

    // 0x14265696f: shr r9, cl
    r9 = t34;

    // 0x142656972: xor r9, r8
    r9 = t35;

    // 0x142656975: imul r9, rdi
    r9 = t36;

    // 0x142656979: xor r9, rax
    r9 = t37;

    // 0x142656993: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3656;

    // 0x1426569a0: sete dil
    rdi = t38;

    // 0x1426569a4: movzx ecx, bl
    rcx = t39;

    // 0x1426569a7: and edi, ecx
    rdi = t40;

    // 0x1426569a9: mov rbx, rdi
    rbx = v5946;

    // 0x1426569ba: mov r9, r13
    r9 = v5624;

    // 0x1426569bd: xor r9, rdi
    r9 = t41;

    // 0x1426569c0: imul r9, rdi
    r9 = t42;

    // 0x1426569c4: mov rcx, r9
    rcx = v5977;

    // 0x1426569c7: shr rcx, 0x3c
    rcx = t43;

    // 0x1426569cb: mov r8, r9
    r8 = v5977;

    // 0x1426569ce: shr r8, 0x20
    r8 = t44;

    // 0x1426569d2: shr r8, cl
    r8 = t45;

    // 0x1426569d5: xor r8, r9
    r8 = t46;

    // 0x1426569d8: imul r8, rdi
    r8 = t47;

    // 0x1426569dc: xor r8, rax
    r8 = t48;

    // 0x1426569df: sub r8, rdx
    r8 = t49;

    // 0x1426569e2: sub r8, rsi
    r8 = t50;

    // 0x1426569ef: mov r10, r11
    r10 = v5935;

    // 0x1426569f2: xor r10, r9
    r10 = v6040;

    // 0x1426569f9: mov rcx, r10
    rcx = v6051;

    // 0x142656a00: mov rdi, r10
    rdi = v6051;

    // 0x142656a14: add rax, r8
    rax = t51;

    // 0x142656a28: mov r9, r11
    r9 = v5935;

    // 0x142656a2b: mov r14, r11
    r14 = v5935;

    // 0x142656a2e: xor r9, r8
    r9 = v6101;

    // 0x142656a35: mov rcx, r9
    rcx = v6114;

    // 0x142656a3c: mov r11, r9
    r11 = v6114;

    // 0x142656a4d: imul rax, rbx
    rax = t52;

    // 0x142656a70: mov r9, r14
    r9 = v6105;

    // 0x142656a77: xor r9, r8
    r9 = v6183;

    // 0x142656a7e: mov rcx, r9
    rcx = v6205;

    // 0x142656a85: mov r11, r9
    r11 = v6205;

    // 0x142656ab0: mov r11, r14
    r11 = v6105;

    // 0x142656ab3: xor r11, r8
    r11 = v6261;

    // 0x142656aba: mov rcx, r11
    rcx = v6272;

    // 0x142656ac1: mov r14, r11
    r14 = v6272;

    // 0x142656af9: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2991;

    // 0x142656b00: xor r10, r8
    r10 = v6351;

    // 0x142656b07: mov rcx, r10
    rcx = v6362;

    // 0x142656b0e: mov rdi, r10
    rdi = v6362;

    // 0x142656b18: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2949;

    // 0x142656b1f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3333;

    // 0x142656b39: lea rcx, [rsi + rax]
    rcx = t53;

    // 0x142656b3d: add rcx, rdx
    rcx = t54;

    // 0x142656b40: mov r8, rdi
    r8 = v6431;

    // 0x142656b49: sub r8, rax
    r8 = t55;

    // 0x142656b56: sub rax, rcx
    rax = t56;

    // 0x142656b59: imul rax, r12
    rax = v6487;

    // 0x142656b64: sub r8, rax
    r8 = t57;

    // 0x142656b71: add rdx, r8
    rdx = t58;

    // 0x142656b74: add rcx, qword ptr [rbp - 0xa8]
    rcx = t59;

    // 0x142656b7b: add rcx, rax
    rcx = t60;

    // 0x142656b88: add rax, rcx
    rax = t61;

    // 0x142656b8b: imul rdx, r11
    rdx = v6520;

    // 0x142656b8f: add rax, rdx
    rax = t62;

    // 0x142656b99: mov rdi, qword ptr [rbp - 8]
    rdi = v5548;

    // 0x142656b9d: or rdi, qword ptr [rbp - 0xc8]
    rdi = v5381;

    // 0x142656bad: mov r8, qword ptr [rbp - 0x78]
    r8 = v3508;

    // 0x142656bb1: mov rax, r8
    rax = v6603;

    // 0x142656bb7: mov r10, qword ptr [rbp - 0x50]
    r10 = v3399;

    // 0x142656bbb: sub r10, rax
    r10 = v6614;

    // 0x142656bbe: mov r11, qword ptr [rbp - 0x30]
    r11 = v5168;

    // 0x142656bc2: mov rcx, r11
    rcx = v6624;

    // 0x142656bc9: add rax, rcx
    rax = v6628;

    // 0x142656bd9: mov r14, r15
    r14 = v4713;

    // 0x142656bdc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2803;

    // 0x142656be0: sub rsi, rax
    rsi = v6651;

    // 0x142656be6: mov r15, qword ptr [rbp - 0x98]
    r15 = v3453;

    // 0x142656bed: sub r15, rax
    r15 = v6669;

    // 0x142656bf0: imul r15, rdi
    r15 = v6671;

    // 0x142656bf8: sub rsi, r15
    rsi = t63;

    // 0x142656c05: add rdx, rsi
    rdx = t64;

    // 0x142656c08: add rcx, r15
    rcx = v6679;

    // 0x142656c0b: sub r10, rcx
    r10 = t65;

    // 0x142656c0e: mov rcx, r14
    rcx = v6649;

    // 0x142656c17: mov rsi, r8
    rsi = v6603;

    // 0x142656c1a: mov r14, r8
    r14 = v6603;

    // 0x142656c20: sub rsi, rax
    rsi = v6749;

    // 0x142656c23: sub rsi, r15
    rsi = t66;

    // 0x142656c26: add r15, rax
    r15 = v6679;

    // 0x142656c29: mov rax, qword ptr [rbp - 0x28]
    rax = v5946;

    // 0x142656c2d: or rax, qword ptr [rbp - 0x18]
    rax = t67;

    // 0x142656c31: imul rdx, rax
    rdx = t68;

    // 0x142656c35: mov r8, rax
    r8 = v6782;

    // 0x142656c3c: sub rsi, rdx
    rsi = t69;

    // 0x142656c3f: mov rax, r10
    rax = v6720;

    // 0x142656c42: sub rax, rdx
    rax = t70;

    // 0x142656c45: add r15, rdx
    r15 = t71;

    // 0x142656c48: imul rsi, r12
    rsi = v6806;

    // 0x142656c4c: sub rax, rsi
    rax = t72;

    // 0x142656c4f: add r15, rsi
    r15 = t73;

    // 0x142656c52: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6402;

    // 0x142656c56: imul rax, rcx
    rax = v6836;

    // 0x142656c5a: add r15, rax
    r15 = t74;

    // 0x142656c5d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3412;

    // 0x142656c61: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3480;

    // 0x142656c65: sub rdx, rsi
    rdx = t75;

    // 0x142656c72: mov rax, qword ptr [rbp - 0x68]
    rax = v2919;

    // 0x142656c78: or rdi, r8
    rdi = t76;

    // 0x142656c7b: or rdi, r11
    rdi = v6910;

    // 0x142656c86: imul rax, rdx
    rax = v6870;

    // 0x142656c8a: add rax, rsi
    rax = t77;

    // 0x142656c91: mov r12, r14
    r12 = v6747;

    // 0x142656c97: mov r10, qword ptr [rbp - 0x90]
    r10 = v3425;

    // 0x142656c9e: or eax, r10d
    rax = t78;

    // 0x142656ca1: lea esi, [r14 + r10]
    rsi = t79;

    // 0x142656ca8: mov r9d, esi
    r9 = t79;

    // 0x142656cb7: mov ecx, r10d
    rcx = t80;

    // 0x142656cba: and ecx, edi
    rcx = t81;

    // 0x142656cbc: mov edx, esi
    rdx = t79;

    // 0x142656cbe: and edx, edi
    rdx = t82;

    // 0x142656cc3: mov r13, r14
    r13 = v6747;

    // 0x142656cca: mov r11, r10
    r11 = v6976;

    // 0x142656ccd: shr r11, 0x1c
    r11 = t83;

    // 0x142656cd1: mov r8d, r11d
    r8 = t84;

    // 0x142656cd4: and r8d, edi
    r8 = t85;

    // 0x142656cd7: lea eax, [r11 + r13]
    rax = t86;

    // 0x142656cdb: or r11d, r13d
    r11 = t87;

    // 0x142656ceb: seta r14b
    r14 = t88;

    // 0x142656cf9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3900;

    // 0x142656d00: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4806;

    // 0x142656d0b: add eax, ebx
    rax = t86;

    // 0x142656d0d: mov ecx, eax
    rcx = t86;

    // 0x142656d0f: and ecx, edi
    rcx = t89;

    // 0x142656d14: sub eax, r14d
    rax = t90;

    // 0x142656d17: and edi, eax
    rdi = t91;

    // 0x142656d19: shl rax, 0x1c
    rax = t92;

    // 0x142656d1d: or r9, rax
    r9 = v7181;

    // 0x142656d20: mov rdx, r10
    rdx = v6976;

    // 0x142656d23: shr rdx, 0x38
    rdx = t93;

    // 0x142656d27: mov rax, r12
    rax = v6972;

    // 0x142656d30: or sil, dl
    rsi = t94;

    // 0x142656d36: seta r8b
    r8 = t95;

    // 0x142656d50: seta cl
    rcx = t96;

    // 0x142656d53: add r11d, r14d
    r11 = t97;

    // 0x142656d56: neg r11d
    r11 = t98;

    // 0x142656d60: sete dil
    rdi = t99;

    // 0x142656d64: add al, dl
    rax = t94;

    // 0x142656d66: add al, bl
    rax = t94;

    // 0x142656d68: and r14b, dil
    r14 = t100;

    // 0x142656d6b: or r14b, cl
    r14 = t101;

    // 0x142656d6e: add r14b, sil
    r14 = t102;

    // 0x142656d71: sub al, r14b
    rax = t103;

    // 0x142656d7e: and rdi, r9
    rdi = t104;

    // 0x142656d81: movzx eax, al
    rax = t105;

    // 0x142656d84: shl rax, 0x38
    rax = t106;

    // 0x142656d88: or rdi, rax
    rdi = t107;

    // 0x142656d8b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3440;

    // 0x142656d8f: sub rcx, rdi
    rcx = t108;

    // 0x142656d96: mov rax, qword ptr [rbp - 0x10]
    rax = v6917;

    // 0x142656d9a: imul rax, rcx
    rax = t109;

    // 0x142656da7: mov r8, r12
    r8 = v6972;

    // 0x142656daf: mov r11d, dword ptr [rbp - 0x58]
    r11 = t79;

    // 0x142656db3: and r11d, ebx
    r11 = t110;

    // 0x142656db6: mov r10, qword ptr [rbp - 0x20]
    r10 = v6998;

    // 0x142656dbd: mov r12, qword ptr [rbp - 0x90]
    r12 = v3425;

    // 0x142656dc4: mov r14, r12
    r14 = v7443;

    // 0x142656dc7: shr r14, 0x1a
    r14 = t111;

    // 0x142656dcb: mov r9, r8
    r9 = v7413;

    // 0x142656dd7: lea esi, [r9 + r14]
    rsi = t112;

    // 0x142656ddb: or r9d, r14d
    r9 = t113;

    // 0x142656de3: mov r13d, r11d
    r13 = t110;

    // 0x142656de6: seta al
    rax = t114;

    // 0x142656dec: mov rdx, r10
    rdx = v7436;

    // 0x142656df2: seta r11b
    r11 = t115;

    // 0x142656df6: add esi, eax
    rsi = t116;

    // 0x142656df8: mov r13d, esi
    r13 = t116;

    // 0x142656dfb: and r13d, ebx
    r13 = t117;

    // 0x142656dfe: sub esi, r9d
    rsi = t118;

    // 0x142656e01: sub esi, r11d
    rsi = t119;

    // 0x142656e04: and ebx, esi
    rbx = t120;

    // 0x142656e06: shl rsi, 0x1a
    rsi = t121;

    // 0x142656e0a: or rdx, rsi
    rdx = v7566;

    // 0x142656e11: mov rsi, r12
    rsi = v7443;

    // 0x142656e14: shr rsi, 0x34
    rsi = t122;

    // 0x142656e18: mov r12, r8
    r12 = v7413;

    // 0x142656e22: or edx, esi
    rdx = t123;

    // 0x142656e24: mov r8, rsi
    r8 = v7593;

    // 0x142656e2c: seta sil
    rsi = t124;

    // 0x142656e30: add r14d, eax
    r14 = t125;

    // 0x142656e3c: sete cl
    rcx = t126;

    // 0x142656e3f: and ecx, eax
    rcx = t127;

    // 0x142656e41: or ecx, esi
    rcx = t128;

    // 0x142656e48: mov r10, qword ptr [rbp - 0x88]
    r10 = v2673;

    // 0x142656e4f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6558;

    // 0x142656e5d: seta al
    rax = t129;

    // 0x142656e60: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6953;

    // 0x142656e68: add r9d, r11d
    r9 = t130;

    // 0x142656e6b: neg r9d
    r9 = t131;

    // 0x142656e77: sete sil
    rsi = t132;

    // 0x142656e7b: and esi, r11d
    rsi = t133;

    // 0x142656e7e: or esi, eax
    rsi = t134;

    // 0x142656e80: add esi, edx
    rsi = t135;

    // 0x142656e82: add r12d, r8d
    r12 = t136;

    // 0x142656e85: add r12d, ecx
    r12 = t137;

    // 0x142656e88: sub r12d, esi
    r12 = t138;

    // 0x142656e95: and rax, qword ptr [rbp - 0x20]
    rax = t139;

    // 0x142656e99: shl r12, 0x34
    r12 = t140;

    // 0x142656e9d: or rax, r12
    rax = t141;

    // 0x142656ea0: sub rax, rdi
    rax = t142;

    // 0x142656ea3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7396;

    // 0x142656ea7: lea rcx, [rsi + rdi]
    rcx = t143;

    // 0x142656eab: sub rax, rsi
    rax = t144;

    // 0x142656eae: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7375;

    // 0x142656eb2: sub rdx, rsi
    rdx = t145;

    // 0x142656eb5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v6393;

    // 0x142656ebc: imul rax, r11
    rax = v7856;

    // 0x142656ec0: add rcx, rax
    rcx = t146;

    // 0x142656ec3: sub rdx, rax
    rdx = t147;

    // 0x142656ec6: mov r15, qword ptr [rbp - 0x38]
    r15 = v6402;

    // 0x142656eca: imul rdx, r15
    rdx = v7888;

    // 0x142656ece: add rdx, rcx
    rdx = t148;

    // 0x142656ed8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2805;

    // 0x142656edc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4276;

    // 0x142656ee3: sub rdx, rcx
    rdx = v7923;

    // 0x142656ee6: mov r14, qword ptr [rbp - 8]
    r14 = v6579;

    // 0x142656eea: imul rdx, r14
    rdx = v7925;

    // 0x142656eee: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4693;

    // 0x142656ef5: sub rsi, rcx
    rsi = v7939;

    // 0x142656efb: mov r12, qword ptr [rbp - 0x50]
    r12 = v6782;

    // 0x142656eff: imul rsi, r12
    rsi = t149;

    // 0x142656f03: add rsi, rdx
    rsi = t150;

    // 0x142656f06: mov rdx, rsi
    rdx = v7963;

    // 0x142656f17: add rcx, rsi
    rcx = v7963;

    // 0x142656f1a: sub rax, rsi
    rax = t151;

    // 0x142656f1d: neg rdx
    rdx = t152;

    // 0x142656f20: imul rdx, r11
    rdx = v7995;

    // 0x142656f24: add rcx, rdx
    rcx = t153;

    // 0x142656f27: sub rax, rdx
    rax = t154;

    // 0x142656f2a: imul rax, r15
    rax = v8015;

    // 0x142656f2e: add rax, rcx
    rax = t155;

    // 0x142656f42: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2991;

    // 0x142656f49: mov rsi, r8
    rsi = v8048;

    // 0x142656f4c: xor rsi, rax
    rsi = v8046;

    // 0x142656f53: mov rcx, rsi
    rcx = v8059;

    // 0x142656f5a: mov rdx, rsi
    rdx = v8059;

    // 0x142656f71: xor r8, rsi
    r8 = v8095;

    // 0x142656f78: mov rcx, r8
    rcx = v8104;

    // 0x142656f7f: mov rdi, r8
    rdi = v8104;

    // 0x142656fb2: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3453;

    // 0x142656fb9: sub rcx, rdx
    rcx = t156;

    // 0x142656fc6: add rax, rcx
    rax = t157;

    // 0x142656fc9: imul rax, r15
    rax = v8182;

    // 0x142656fcd: add rax, rdx
    rax = t158;

    // 0x142656fd7: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3493;

    // 0x142656fde: mov r9, qword ptr [rbp - 0x40]
    r9 = v6105;

    // 0x142656fe2: sub rdi, r9
    rdi = v8213;

    // 0x142656fef: mov r8, qword ptr [rbp - 0x30]
    r8 = v5168;

    // 0x142657001: add rcx, rdx
    rcx = v8233;

    // 0x142657004: mov rax, r14
    rax = v7933;

    // 0x142657007: imul rcx, r14
    rcx = v8235;

    // 0x14265700b: or rax, r8
    rax = v8243;

    // 0x14265700e: imul rax, rdi
    rax = v8217;

    // 0x142657012: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3467;

    // 0x142657019: sub rsi, r9
    rsi = v8260;

    // 0x14265701c: sub rsi, rax
    rsi = t159;

    // 0x14265701f: imul rsi, r12
    rsi = t160;

    // 0x142657023: add rsi, rax
    rsi = t161;

    // 0x142657026: add r9, rsi
    r9 = v8282;

    // 0x142657029: mov rax, rdi
    rax = v8217;

    // 0x14265702c: sub rax, rsi
    rax = t162;

    // 0x14265702f: neg rsi
    rsi = t163;

    // 0x142657032: imul rsi, r11
    rsi = v8308;

    // 0x142657036: add r9, rsi
    r9 = t164;

    // 0x142657039: sub rax, rsi
    rax = t165;

    // 0x14265703c: imul rax, r15
    rax = v8328;

    // 0x142657040: add rax, r9
    rax = t166;

    // 0x142657084: imul rsi, qword ptr [rbp - 0x18]
    rsi = v8404;

    // 0x142657099: imul rdi, qword ptr [rbp - 0x28]
    rdi = t167;

    // 0x14265709e: sub rdx, rdi
    rdx = t168;

    // 0x1426570ab: add r8, rdx
    r8 = t169;

    // 0x1426570ae: imul r8, r11
    r8 = v8448;

    // 0x1426570b2: sub rdx, r8
    rdx = t170;

    // 0x1426570bf: add r9, rdx
    r9 = t171;

    // 0x1426570c2: imul r9, r15
    r9 = v8470;

    // 0x1426570c6: add rax, qword ptr [rbp - 0x70]
    rax = v2803;

    // 0x1426570d0: add rax, rdi
    rax = t172;

    // 0x1426570d3: add rax, r8
    rax = t173;

    // 0x1426570d6: add rax, r9
    rax = t174;

    // 0x1426570e3: add rcx, rax
    rcx = t175;

    // 0x1426570e6: add rcx, rbx
    rcx = t176;

    // 0x1426570e9: mov r12, r10
    r12 = v7694;

    // 0x1426570f3: pop rbp
    rbp = v2057;

    // 0x140232148: mov rbp, rsp
    rbp = v8563;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140232169: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8369;

    // 0x1402321a3: mov rax, rdx
    rax = v8600;

    // 0x1402321ad: mov rdx, rsi
    rdx = v8598;

    // 0x1402321b0: mov rdi, rsi
    rdi = v8598;

    // 0x14023222e: imul rdx, r13
    rdx = v8763;

    // 0x140232256: mov r11, rax
    r11 = v8644;

    // 0x14023227d: imul rsi, r13
    rsi = v8843;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8027;

    // 0x14023229a: mov rdi, rdx
    rdi = v8892;

    // 0x14023229d: xor rdi, r9
    rdi = t177;

    // 0x1402322a0: imul rdi, r9
    rdi = t178;

    // 0x1402322a4: mov rcx, rdi
    rcx = v8905;

    // 0x1402322a7: shr rcx, 0x3c
    rcx = t179;

    // 0x1402322ab: mov rsi, rdi
    rsi = v8905;

    // 0x1402322ae: shr rsi, 0x20
    rsi = t180;

    // 0x1402322b2: shr rsi, cl
    rsi = t181;

    // 0x1402322bf: mov rax, rdx
    rax = v8892;

    // 0x1402322c2: xor rax, r8
    rax = t182;

    // 0x1402322c5: imul rax, r8
    rax = t183;

    // 0x1402322c9: mov rcx, rax
    rcx = v8945;

    // 0x1402322cc: shr rcx, 0x3c
    rcx = t184;

    // 0x1402322d0: mov r14, rax
    r14 = v8945;

    // 0x1402322d3: shr r14, 0x20
    r14 = t185;

    // 0x1402322d7: shr r14, cl
    r14 = t186;

    // 0x1402322da: xor rsi, rdi
    rsi = t187;

    // 0x1402322dd: imul rsi, r9
    rsi = t188;

    // 0x1402322e1: xor r14, rax
    r14 = t189;

    // 0x1402322e4: imul r14, r8
    r14 = t190;

    // 0x1402322e8: mov rax, r14
    rax = v8992;

    // 0x1402322f5: mov r14, rdx
    r14 = v8892;

    // 0x1402322f8: mov r8, rdx
    r8 = v8892;

    // 0x1402322fb: xor r8, rdi
    r8 = t191;

    // 0x1402322fe: imul r8, rdi
    r8 = t192;

    // 0x140232302: mov rcx, r8
    rcx = v9011;

    // 0x140232305: shr rcx, 0x3c
    rcx = t193;

    // 0x140232309: mov rdx, r8
    rdx = v9011;

    // 0x14023230c: shr rdx, 0x20
    rdx = t194;

    // 0x140232310: shr rdx, cl
    rdx = t195;

    // 0x140232313: xor rdx, r8
    rdx = t196;

    // 0x140232316: imul rdx, rdi
    rdx = t197;

    // 0x14023231a: xor rdx, rsi
    rdx = t198;

    // 0x140232327: mov r8, r14
    r8 = v9000;

    // 0x14023232a: mov rdi, r14
    rdi = v9000;

    // 0x140232334: xor r8, r9
    r8 = t199;

    // 0x140232337: imul r8, r9
    r8 = t200;

    // 0x14023233b: mov rcx, r8
    rcx = v9082;

    // 0x14023233e: shr rcx, 0x3c
    rcx = t201;

    // 0x140232342: mov r14, r8
    r14 = v9082;

    // 0x140232345: shr r14, 0x20
    r14 = t202;

    // 0x140232349: shr r14, cl
    r14 = t203;

    // 0x140232356: xor rcx, rdx
    rcx = t204;

    // 0x140232359: xor r14, r8
    r14 = t205;

    // 0x14023235c: imul r14, r9
    r14 = t206;

    // 0x140232360: xor r14, rsi
    r14 = t207;

    // 0x14023236d: xor r8, r14
    r8 = t208;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t209;

    // 0x140232383: imul r10, r13
    r10 = v8681;

    // 0x140232387: imul r15, r13
    r15 = v8727;

    // 0x14023238b: xor rax, rsi
    rax = t210;

    // 0x140232395: mov r9, r12
    r9 = v8548;

    // 0x1402323a2: add r12, rax
    r12 = t211;

    // 0x1402323a7: or r8, rcx
    r8 = t212;

    // 0x1402323aa: sete dl
    rdx = t213;

    // 0x1402323b7: xor rdi, r8
    rdi = t214;

    // 0x1402323ba: imul rdi, r8
    rdi = t215;

    // 0x1402323be: mov rcx, rdi
    rcx = v9239;

    // 0x1402323c1: shr rcx, 0x3c
    rcx = t216;

    // 0x1402323c5: mov r13, rdi
    r13 = v9239;

    // 0x1402323c8: shr r13, 0x20
    r13 = t217;

    // 0x1402323cc: shr r13, cl
    r13 = t218;

    // 0x1402323cf: xor r13, rdi
    r13 = t219;

    // 0x1402323d2: imul r13, r8
    r13 = t220;

    // 0x1402323d6: xor r13, rsi
    r13 = t221;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v7696;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v6858;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v7722;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v7902;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v8194;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v2057;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v8340;

    // 0x140232467: sete cl
    rcx = t222;

    // 0x14023246a: and ecx, edx
    rcx = t223;

    // 0x14023246c: mov r10, rcx
    r10 = v9437;

    // 0x14023247d: mov rsi, rdi
    rsi = v9430;

    // 0x140232480: xor rsi, rdx
    rsi = v9457;

    // 0x140232487: mov rcx, rsi
    rcx = v9468;

    // 0x14023248e: mov r13, rsi
    r13 = v9468;

    // 0x1402324a2: mov r14, rdi
    r14 = v9430;

    // 0x1402324a5: xor r14, rbx
    r14 = v9497;

    // 0x1402324ac: mov rcx, r14
    rcx = v9508;

    // 0x1402324b3: mov r15, r14
    r15 = v9508;

    // 0x1402324cb: imul r12, r10
    r12 = t224;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v8633;

    // 0x1402324e3: sub rdx, r12
    rdx = t225;

    // 0x1402324ed: imul rdx, rax
    rdx = v9576;

    // 0x140232514: mov r15, rdi
    r15 = v9430;

    // 0x140232517: mov rbx, rdi
    rbx = v9430;

    // 0x14023251a: xor rbx, r11
    rbx = v9634;

    // 0x140232521: mov rcx, rbx
    rcx = v9647;

    // 0x140232528: mov r14, rbx
    r14 = v9647;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v8783;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8873;

    // 0x140232577: mov r10, r15
    r10 = v9636;

    // 0x14023257e: xor r10, rbx
    r10 = v9746;

    // 0x140232585: mov rcx, r10
    rcx = v9768;

    // 0x14023258c: mov r14, r10
    r14 = v9768;

    // 0x1402325c6: xor r15, r14
    r15 = v9845;

    // 0x1402325cd: mov rcx, r15
    rcx = v9854;

    // 0x1402325d4: mov r10, r15
    r10 = v9854;

    // 0x1402325ea: mov rcx, r10
    rcx = v9901;

    // 0x1402325ed: sub rcx, r12
    rcx = t226;

    // 0x1402325f0: sub rcx, rdx
    rcx = t227;

    // 0x1402325fd: add rsi, rcx
    rsi = t228;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = t229;

    // 0x140232604: add r12, rdx
    r12 = t230;

    // 0x140232611: add rax, r12
    rax = t231;

    // 0x140232618: add rax, rsi
    rax = v9954;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9335;

    // 0x140232623: sub r8, rsi
    r8 = t232;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8644;

    // 0x140232630: mov rdx, r9
    rdx = v9428;

    // 0x140232636: imul r8, qword ptr [rbp - 0x38]
    r8 = t233;

    // 0x14023263b: add r8, rsi
    r8 = t234;

    // 0x14023264c: sub rdx, r8
    rdx = t235;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v9584;

    // 0x140232653: imul rdx, r11
    rdx = v10039;

    // 0x140232657: sub rcx, r8
    rcx = t235;

    // 0x14023265a: add r8, rdx
    r8 = t236;

    // 0x14023265d: sub rcx, rdx
    rcx = t237;

    // 0x140232664: add rcx, r8
    rcx = v10061;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v9202;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9400;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v9322;

    // 0x14023267c: sub rcx, rax
    rcx = t238;

    // 0x14023267f: mov r13, rbx
    r13 = v9883;

    // 0x140232682: or r13, r11
    r13 = v10047;

    // 0x140232685: imul rcx, r13
    rcx = v10117;

    // 0x140232689: add rcx, rax
    rcx = t239;

    // 0x14023268c: mov rsi, r9
    rsi = v9428;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v9348;

    // 0x140232693: or rsi, rax
    rsi = v10148;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v10148;

    // 0x14023269a: mov rdi, rdx
    rdi = v10157;

    // 0x1402326aa: mov r8, rax
    r8 = v10148;

    // 0x1402326ad: and r8, rsi
    r8 = t240;

    // 0x1402326b0: and rdi, rsi
    rdi = t241;

    // 0x1402326b3: mov r14, rax
    r14 = v10148;

    // 0x1402326b6: shr r14, 0x24
    r14 = t242;

    // 0x1402326c1: or r15d, r14d
    r15 = t243;

    // 0x1402326c7: adc r9d, r14d
    r9 = t244;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t245;

    // 0x1402326d8: shl r9, 0x24
    r9 = t246;

    // 0x1402326dc: or r9, rdx
    r9 = v10265;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8644;

    // 0x1402326e8: sub rax, r9
    rax = t247;

    // 0x1402326f1: or rdx, rbx
    rdx = v9883;

    // 0x1402326f8: add rdx, r9
    rdx = v10272;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8585;

    // 0x14023271c: add rdx, rsi
    rdx = v10339;

    // 0x140232731: imul rdx, r9
    rdx = t248;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9361;

    // 0x14023273c: sub r9, rsi
    r9 = t249;

    // 0x14023273f: imul r9, r11
    r9 = v10376;

    // 0x140232743: sub rdx, rsi
    rdx = t250;

    // 0x140232746: add rsi, r9
    rsi = t251;

    // 0x140232749: sub rdx, r9
    rdx = t252;

    // 0x140232750: add rdx, rsi
    rdx = v10396;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v9000;

    // 0x14023276c: imul rax, r14
    rax = t253;

    // 0x140232770: imul rax, r13
    rax = v10439;

    // 0x140232774: add rax, r14
    rax = t254;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v9437;

    // 0x14023278d: imul rdx, r15
    rdx = t255;

    // 0x14023279b: add rax, rdx
    rax = t256;

    // 0x14023279e: imul rax, r11
    rax = v10476;

    // 0x1402327a2: mov rsi, r11
    rsi = v10047;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v9374;

    // 0x1402327ac: imul rsi, r11
    rsi = v10490;

    // 0x1402327ba: imul rdi, rsi
    rdi = t257;

    // 0x1402327be: add rdi, r11
    rdi = t258;

    // 0x1402327cb: imul r8, r11
    r8 = t259;

    // 0x1402327d9: imul r11, rsi
    r11 = t260;

    // 0x1402327dd: add r11, r8
    r11 = t261;

    // 0x1402327e4: add r11, rdi
    r11 = v10502;

    // 0x1402327ef: mov esi, r14d
    rsi = t262;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9387;

    // 0x1402327f9: sub rdi, rsi
    rdi = t263;

    // 0x1402327fc: imul rdi, r13
    rdi = v10558;

    // 0x140232800: add rdi, rsi
    rdi = t264;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9147;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9413;

    // 0x140232819: sub r11, rsi
    r11 = t265;

    // 0x14023281c: imul r11, r15
    r11 = t266;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9636;

    // 0x140232824: sub rdi, rsi
    rdi = t267;

    // 0x140232827: add rsi, r11
    rsi = t268;

    // 0x14023282a: sub rdi, r11
    rdi = t269;

    // 0x14023282d: imul rdi, r13
    rdi = v10623;

    // 0x140232831: add rdi, rsi
    rdi = t270;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9307;

    // 0x14023284a: add rcx, rdi
    rcx = t271;

    // 0x14023284d: add rcx, qword ptr [rbp - 0xc0]
    rcx = t272;

    // 0x14023286a: sub esi, ecx
    rsi = t273;

    // 0x140232870: add esi, ecx
    rsi = t274;

    // 0x14023287a: shr rcx, 0x20
    rcx = t275;

    // 0x140232883: sub esi, ecx
    rsi = t276;

    // 0x140232889: add esi, ecx
    rsi = t277;

    // 0x1402328af: add rcx, rdi
    rcx = t278;

    // 0x1402328b2: add rcx, r10
    rcx = t279;

    // 0x1402328c7: imul rcx, r15
    rcx = t280;

    // 0x1402328cb: sub rdx, rax
    rdx = t281;

    // 0x1402328d8: add rsi, rdx
    rsi = t282;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = t283;

    // 0x1402328e6: add rcx, rax
    rcx = t284;

    // 0x1402328e9: add rcx, rsi
    rcx = v10846;

    // 0x1402328ec: add rcx, qword ptr [rbp - 0x78]
    rcx = t285;

    // 0x1402328fa: add rax, rcx
    rax = t286;

    // 0x140232904: pop rbp
    rbp = v8558;

    // 0x140464527: mov rsp, r12
    rsp = v10089;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10081;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10138;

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
    rsi = v10318;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10416;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10447;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10534;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10570;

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
    rdx = v10635;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10912;

    // 0x14014ff7b: mov rax, rcx
    rax = v10906;

    // 0x14014ff88: mov r10, rsi
    r10 = v11040;

    // 0x14014ff8b: imul r10, r8
    r10 = t287;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11048;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t288;

    // 0x14014ff96: mov rcx, r10
    rcx = v11048;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t289;

    // 0x14014ff9d: shr rbx, cl
    rbx = t290;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10962;

    // 0x14014ffa3: xor rbx, r10
    rbx = t291;

    // 0x14014ffa6: imul rbx, r8
    rbx = t292;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t293;

    // 0x14014ffad: shl rax, 0x30
    rax = t294;

    // 0x14014ffb1: or rax, r9
    rax = t295;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t296;

    // 0x14014ffc9: neg rcx
    rcx = t297;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t298;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t299;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t300;

    // 0x14014fff8: imul rdx, rbx
    rdx = t301;

    // 0x140150003: sub r9, rdx
    r9 = t302;

    // 0x140150006: mov rdx, rax
    rdx = v11104;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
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
    *(uint8_t*)0x7fff001fee77 = t310;
    *(uint8_t*)0x7fff001fee76 = t311;
    *(uint8_t*)0x7fff001fee75 = t312;
    *(uint8_t*)0x7fff001fee74 = t313;
    *(uint8_t*)0x7fff001fee73 = t314;
    *(uint8_t*)0x7fff001fee72 = t315;
    *(uint8_t*)0x7fff001fee71 = t316;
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
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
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
    *(uint8_t*)0x7fff001feecf = t324;
    *(uint8_t*)0x7fff001feece = t325;
    *(uint8_t*)0x7fff001feecd = t326;
    *(uint8_t*)0x7fff001feecc = t327;
    *(uint8_t*)0x7fff001feecb = t328;
    *(uint8_t*)0x7fff001feeca = t329;
    *(uint8_t*)0x7fff001feec9 = t330;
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
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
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
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t345;
    *(uint8_t*)0x7fff001fef3e = t346;
    *(uint8_t*)0x7fff001fef3d = t347;
    *(uint8_t*)0x7fff001fef3c = t348;
    *(uint8_t*)0x7fff001fef3b = t349;
    *(uint8_t*)0x7fff001fef3a = t350;
    *(uint8_t*)0x7fff001fef39 = t351;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t352;
    *(uint8_t*)0x7fff001fef46 = t353;
    *(uint8_t*)0x7fff001fef45 = t354;
    *(uint8_t*)0x7fff001fef44 = t355;
    *(uint8_t*)0x7fff001fef43 = t356;
    *(uint8_t*)0x7fff001fef42 = t357;
    *(uint8_t*)0x7fff001fef41 = t358;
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
    *(uint8_t*)0x7fff001fef67 = t359;
    *(uint8_t*)0x7fff001fef66 = t360;
    *(uint8_t*)0x7fff001fef65 = t361;
    *(uint8_t*)0x7fff001fef64 = t362;
    *(uint8_t*)0x7fff001fef63 = t363;
    *(uint8_t*)0x7fff001fef62 = t364;
    *(uint8_t*)0x7fff001fef61 = t365;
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
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t373;
    *(uint8_t*)0x7fff001fef9e = t374;
    *(uint8_t*)0x7fff001fef9d = t375;
    *(uint8_t*)0x7fff001fef9c = t376;
    *(uint8_t*)0x7fff001fef9b = t377;
    *(uint8_t*)0x7fff001fef9a = t378;
    *(uint8_t*)0x7fff001fef99 = t379;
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
    *(uint8_t*)0x7fff001fefb7 = t380;
    *(uint8_t*)0x7fff001fefb6 = t381;
    *(uint8_t*)0x7fff001fefb5 = t382;
    *(uint8_t*)0x7fff001fefb4 = t383;
    *(uint8_t*)0x7fff001fefb3 = t384;
    *(uint8_t*)0x7fff001fefb2 = t385;
    *(uint8_t*)0x7fff001fefb1 = t386;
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

    // 0x14045e1e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427da362: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427da373: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142655f83: push rbp
    *(uint8_t*)0x7fff001fee37 = t359;
    *(uint8_t*)0x7fff001fee36 = t360;
    *(uint8_t*)0x7fff001fee35 = t361;
    *(uint8_t*)0x7fff001fee34 = t362;
    *(uint8_t*)0x7fff001fee33 = t363;
    *(uint8_t*)0x7fff001fee32 = t364;
    *(uint8_t*)0x7fff001fee31 = t365;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142655f8e: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142655fa5: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x142655fca: cmp r13, rax
    *(bytes<0>*)<sym> = 0x8a84909334afc1b8;

    // 0x142655fd0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2846;

    // 0x142655fde: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2861;

    // 0x142656002: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2cdfc353eda906db;

    // 0x142656009: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2919;

    // 0x142656019: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2cdfc353eda906dc;

    // 0x14265601f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2949;

    // 0x1426560c6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2991;

    // 0x1426560ef: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x14265613e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656168: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x142656187: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3386;

    // 0x142656192: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v3399;

    // 0x14265619a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t394;
    *(uint8_t*)0x7fff001fedde = t395;
    *(uint8_t*)0x7fff001feddd = t396;
    *(uint8_t*)0x7fff001feddc = t397;
    *(uint8_t*)0x7fff001feddb = t398;
    *(uint8_t*)0x7fff001fedda = t399;
    *(uint8_t*)0x7fff001fedd9 = t400;
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x1426561a5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t401;
    *(uint8_t*)0x7fff001feda6 = t402;
    *(uint8_t*)0x7fff001feda5 = t403;
    *(uint8_t*)0x7fff001feda4 = t404;
    *(uint8_t*)0x7fff001feda3 = t405;
    *(uint8_t*)0x7fff001feda2 = t406;
    *(uint8_t*)0x7fff001feda1 = t407;
    *(uint64_t*)0x7fff001feda0 = v3425;

    // 0x1426561ba: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t408;
    *(uint8_t*)0x7fff001fedd6 = t409;
    *(uint8_t*)0x7fff001fedd5 = t410;
    *(uint8_t*)0x7fff001fedd4 = t411;
    *(uint8_t*)0x7fff001fedd3 = t412;
    *(uint8_t*)0x7fff001fedd2 = t413;
    *(uint8_t*)0x7fff001fedd1 = t414;
    *(uint64_t*)0x7fff001fedd0 = v3440;

    // 0x1426561c5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t415;
    *(uint8_t*)0x7fff001fed9e = t416;
    *(uint8_t*)0x7fff001fed9d = t417;
    *(uint8_t*)0x7fff001fed9c = t418;
    *(uint8_t*)0x7fff001fed9b = t419;
    *(uint8_t*)0x7fff001fed9a = t420;
    *(uint8_t*)0x7fff001fed99 = t421;
    *(uint64_t*)0x7fff001fed98 = v3453;

    // 0x1426561cc: mov eax, dword ptr [rdx + 0x120]
    *(bytes<0>*)<sym> = t422;

    // 0x1426561d2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t423;
    *(uint8_t*)0x7fff001fed3e = t424;
    *(uint8_t*)0x7fff001fed3d = t425;
    *(uint8_t*)0x7fff001fed3c = t426;
    *(uint8_t*)0x7fff001fed3b = t363;
    *(uint8_t*)0x7fff001fed3a = t364;
    *(uint8_t*)0x7fff001fed39 = t365;
    *(uint64_t*)0x7fff001fed38 = v3467;

    // 0x1426561e0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v3480;

    // 0x1426561eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t434;
    *(uint8_t*)0x7fff001fed46 = t435;
    *(uint8_t*)0x7fff001fed45 = t436;
    *(uint8_t*)0x7fff001fed44 = t437;
    *(uint8_t*)0x7fff001fed43 = t438;
    *(uint8_t*)0x7fff001fed42 = t439;
    *(uint8_t*)0x7fff001fed41 = t440;
    *(uint64_t*)0x7fff001fed40 = v3493;

    // 0x142656200: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3508;

    // 0x14265625d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3333;

    // 0x14265627b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3656;

    // 0x1426562b9: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x51ba49db08ec1a94;

    // 0x1426562c3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3732;

    // 0x1426562f4: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x142656344: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0xa2;
    *(uint8_t*)0x7fff001fed56 = 0x94;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x51;
    *(uint8_t*)0x7fff001fed53 = 0xbf;
    *(uint8_t*)0x7fff001fed52 = 0x45;
    *(uint8_t*)0x7fff001fed51 = 0xca;
    *(uint64_t*)0x7fff001fed50 = v3900;

    // 0x1426563fa: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4116;

    // 0x142656414: cmp r8, r9
    *(bytes<0>*)<sym> = v3961;

    // 0x14265641a: cmp rsi, r9
    *(bytes<0>*)<sym> = v4003;

    // 0x142656433: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265643c: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656450: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x15;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0xb5;
    *(uint64_t*)0x7fff001fed48 = v4276;

    // 0x1426564d8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4438;

    // 0x1426564fc: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14265653b: cmp r13, r10
    *(bytes<0>*)<sym> = v4334;

    // 0x142656541: cmp rbx, r10
    *(bytes<0>*)<sym> = v4376;

    // 0x14265655d: cmp r15d, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656578: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x95;
    *(uint8_t*)0x7fff001fed5e = 0x37;
    *(uint8_t*)0x7fff001fed5d = 0x66;
    *(uint8_t*)0x7fff001fed5c = 0x91;
    *(uint8_t*)0x7fff001fed5b = 0xa7;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0xd9;
    *(uint64_t*)0x7fff001fed58 = v4693;

    // 0x1426565d1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4806;

    // 0x1426566fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92705ffeda1a798a;

    // 0x14265670d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5168;

    // 0x1426567c3: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5381;

    // 0x14265681f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7db1f97bda7dedde;

    // 0x142656851: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5548;

    // 0x14265693c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5830;

    // 0x142656986: cmp r9, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x1426569a4: movzx ecx, bl
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x1426569a7: and edi, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x1426569ac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v5946;

    // 0x142656a73: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v6105;

    // 0x142656b26: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6402;

    // 0x142656b35: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6431;

    // 0x142656b5d: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v6393;

    // 0x142656b92: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t452;
    *(uint8_t*)0x7fff001fed76 = t453;
    *(uint8_t*)0x7fff001fed75 = t454;
    *(uint8_t*)0x7fff001fed74 = t455;
    *(uint8_t*)0x7fff001fed73 = t456;
    *(uint8_t*)0x7fff001fed72 = t457;
    *(uint8_t*)0x7fff001fed71 = t458;
    *(uint64_t*)0x7fff001fed70 = v6558;

    // 0x142656bf4: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6579;

    // 0x142656c38: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t459;
    *(uint8_t*)0x7fff001fede6 = t460;
    *(uint8_t*)0x7fff001fede5 = t461;
    *(uint8_t*)0x7fff001fede4 = t462;
    *(uint8_t*)0x7fff001fede3 = t463;
    *(uint8_t*)0x7fff001fede2 = t464;
    *(uint8_t*)0x7fff001fede1 = t465;
    *(uint64_t*)0x7fff001fede0 = v6782;

    // 0x142656c7e: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v6917;

    // 0x142656c8d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t473;
    *(uint8_t*)0x7fff001fedce = t474;
    *(uint8_t*)0x7fff001fedcd = t475;
    *(uint8_t*)0x7fff001fedcc = t476;
    *(uint8_t*)0x7fff001fedcb = t477;
    *(uint8_t*)0x7fff001fedca = t478;
    *(uint8_t*)0x7fff001fedc9 = t479;
    *(uint64_t*)0x7fff001fedc8 = v6953;

    // 0x142656c9e: or eax, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x142656ca1: lea esi, [r14 + r10]
    *(bytes<0>*)<sym> = t480;

    // 0x142656ca5: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t481;
    *(uint8_t*)0x7fff001fedda = t482;
    *(uint8_t*)0x7fff001fedd9 = t483;
    *(uint32_t*)0x7fff001fedd8 = v6986;

    // 0x142656cae: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6998;

    // 0x142656cb7: mov ecx, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x142656cba: and ecx, edi
    *(bytes<0>*)<sym> = t484;

    // 0x142656cbe: and edx, edi
    *(bytes<0>*)<sym> = t485;

    // 0x142656cd1: mov r8d, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x142656cd4: and r8d, edi
    *(bytes<0>*)<sym> = t487;

    // 0x142656cd7: lea eax, [r11 + r13]
    *(bytes<0>*)<sym> = t486;

    // 0x142656cdb: or r11d, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x142656ce0: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656ce8: cmp r9d, edx
    *(bytes<0>*)<sym> = t488;

    // 0x142656d07: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v7125;

    // 0x142656d0f: and ecx, edi
    *(bytes<0>*)<sym> = t489;

    // 0x142656d14: sub eax, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x142656d17: and edi, eax
    *(bytes<0>*)<sym> = t491;

    // 0x142656d33: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656d3d: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142656d4e: cmp edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x142656d53: add r11d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x142656d56: neg r11d
    *(bytes<0>*)<sym> = t494;

    // 0x142656d59: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t495;

    // 0x142656d81: movzx eax, al
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x142656d92: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t498;
    *(uint8_t*)0x7fff001fedd6 = t499;
    *(uint8_t*)0x7fff001fedd5 = t500;
    *(uint8_t*)0x7fff001fedd4 = t501;
    *(uint8_t*)0x7fff001fedd3 = t502;
    *(uint8_t*)0x7fff001fedd2 = t503;
    *(uint8_t*)0x7fff001fedd1 = t504;
    *(uint64_t*)0x7fff001fedd0 = v7375;

    // 0x142656d9e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
    *(uint64_t*)0x7fff001fee20 = v7396;

    // 0x142656db3: and r11d, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x142656dd7: lea esi, [r9 + r14]
    *(bytes<0>*)<sym> = t513;

    // 0x142656ddb: or r9d, r14d
    *(bytes<0>*)<sym> = t513;

    // 0x142656de0: cmp edx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x142656def: cmp edx, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x142656df6: add esi, eax
    *(bytes<0>*)<sym> = t515;

    // 0x142656dfb: and r13d, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x142656dfe: sub esi, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x142656e01: sub esi, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x142656e04: and ebx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x142656e0d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t520;
    *(uint8_t*)0x7fff001fee16 = t521;
    *(uint8_t*)0x7fff001fee15 = t522;
    *(uint8_t*)0x7fff001fee14 = t523;
    *(uint8_t*)0x7fff001fee13 = t524;
    *(uint8_t*)0x7fff001fee12 = t525;
    *(uint8_t*)0x7fff001fee11 = t526;
    *(uint64_t*)0x7fff001fee10 = v7573;

    // 0x142656e22: or edx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x142656e29: cmp ecx, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x142656e30: add r14d, eax
    *(bytes<0>*)<sym> = t529;

    // 0x142656e35: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t530;

    // 0x142656e3f: and ecx, eax
    *(bytes<0>*)<sym> = t531;

    // 0x142656e41: or ecx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x142656e45: cmp ebx, r13d
    *(bytes<0>*)<sym> = t533;

    // 0x142656e56: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t534;
    *(uint8_t*)0x7fff001fee46 = t535;
    *(uint8_t*)0x7fff001fee45 = t536;
    *(uint8_t*)0x7fff001fee44 = t537;
    *(uint8_t*)0x7fff001fee43 = t538;
    *(uint8_t*)0x7fff001fee42 = t539;
    *(uint8_t*)0x7fff001fee41 = t540;
    *(uint64_t*)0x7fff001fee40 = v7696;

    // 0x142656e59: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v6858;

    // 0x142656e64: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t548;
    *(uint8_t*)0x7fff001fee76 = t549;
    *(uint8_t*)0x7fff001fee75 = t550;
    *(uint8_t*)0x7fff001fee74 = t551;
    *(uint8_t*)0x7fff001fee73 = t552;
    *(uint8_t*)0x7fff001fee72 = t553;
    *(uint8_t*)0x7fff001fee71 = t554;
    *(uint64_t*)0x7fff001fee70 = v7722;

    // 0x142656e68: add r9d, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x142656e6b: neg r9d
    *(bytes<0>*)<sym> = t556;

    // 0x142656e70: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t557;

    // 0x142656e7b: and esi, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x142656e7e: or esi, eax
    *(bytes<0>*)<sym> = t559;

    // 0x142656e80: add esi, edx
    *(bytes<0>*)<sym> = t560;

    // 0x142656e82: add r12d, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x142656e85: add r12d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x142656e88: sub r12d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x142656ed1: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t564;
    *(uint8_t*)0x7fff001fef2e = t565;
    *(uint8_t*)0x7fff001fef2d = t566;
    *(uint8_t*)0x7fff001fef2c = t567;
    *(uint8_t*)0x7fff001fef2b = t568;
    *(uint8_t*)0x7fff001fef2a = t569;
    *(uint8_t*)0x7fff001fef29 = t570;
    *(uint64_t*)0x7fff001fef28 = v7902;

    // 0x142656f31: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t571;
    *(uint8_t*)0x7fff001fef36 = t572;
    *(uint8_t*)0x7fff001fef35 = t573;
    *(uint8_t*)0x7fff001fef34 = t574;
    *(uint8_t*)0x7fff001fef33 = t575;
    *(uint8_t*)0x7fff001fef32 = t576;
    *(uint8_t*)0x7fff001fef31 = t577;
    *(uint64_t*)0x7fff001fef30 = v8027;

    // 0x142656fd0: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t578;
    *(uint8_t*)0x7fff001fef46 = t579;
    *(uint8_t*)0x7fff001fef45 = t580;
    *(uint8_t*)0x7fff001fef44 = t581;
    *(uint8_t*)0x7fff001fef43 = t582;
    *(uint8_t*)0x7fff001fef42 = t583;
    *(uint8_t*)0x7fff001fef41 = t584;
    *(uint64_t*)0x7fff001fef40 = v8194;

    // 0x142657043: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v8340;

    // 0x14265705f: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8369;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t592;
    *(uint8_t*)0x7fff001fee36 = t593;
    *(uint8_t*)0x7fff001fee35 = t594;
    *(uint8_t*)0x7fff001fee34 = t595;
    *(uint8_t*)0x7fff001fee33 = t596;
    *(uint8_t*)0x7fff001fee32 = t597;
    *(uint8_t*)0x7fff001fee31 = t598;
    *(uint64_t*)0x7fff001fee30 = v8558;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v8585;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce561;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce562;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v8598;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x6d;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v8783;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x89;
    *(uint8_t*)0x7fff001fee0d = 0xa3;
    *(uint8_t*)0x7fff001fee0c = 0x6c;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x44;
    *(uint64_t*)0x7fff001fee08 = v8644;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v8873;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t599;
    *(uint8_t*)0x7fff001feda6 = t600;
    *(uint8_t*)0x7fff001feda5 = t601;
    *(uint8_t*)0x7fff001feda4 = t602;
    *(uint8_t*)0x7fff001feda3 = t603;
    *(uint8_t*)0x7fff001feda2 = t604;
    *(uint8_t*)0x7fff001feda1 = t605;
    *(uint64_t*)0x7fff001feda0 = v9000;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t606;
    *(uint8_t*)0x7fff001fed7e = t607;
    *(uint8_t*)0x7fff001fed7d = t608;
    *(uint8_t*)0x7fff001fed7c = t609;
    *(uint8_t*)0x7fff001fed7b = t610;
    *(uint8_t*)0x7fff001fed7a = t611;
    *(uint8_t*)0x7fff001fed79 = t612;
    *(uint64_t*)0x7fff001fed78 = v9147;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8633;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t613;
    *(uint8_t*)0x7fff001fed76 = t614;
    *(uint8_t*)0x7fff001fed75 = t615;
    *(uint8_t*)0x7fff001fed74 = t616;
    *(uint8_t*)0x7fff001fed73 = t617;
    *(uint8_t*)0x7fff001fed72 = t618;
    *(uint8_t*)0x7fff001fed71 = t619;
    *(uint64_t*)0x7fff001fed70 = v9184;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v9202;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t621;
    *(uint8_t*)0x7fff001fedf6 = t622;
    *(uint8_t*)0x7fff001fedf5 = t623;
    *(uint8_t*)0x7fff001fedf4 = t624;
    *(uint8_t*)0x7fff001fedf3 = t625;
    *(uint8_t*)0x7fff001fedf2 = t626;
    *(uint8_t*)0x7fff001fedf1 = t627;
    *(uint64_t*)0x7fff001fedf0 = v9307;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t628;
    *(uint8_t*)0x7fff001fedce = t629;
    *(uint8_t*)0x7fff001fedcd = t630;
    *(uint8_t*)0x7fff001fedcc = t631;
    *(uint8_t*)0x7fff001fedcb = t632;
    *(uint8_t*)0x7fff001fedca = t633;
    *(uint8_t*)0x7fff001fedc9 = t634;
    *(uint64_t*)0x7fff001fedc8 = v9322;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t635;
    *(uint8_t*)0x7fff001fede6 = t636;
    *(uint8_t*)0x7fff001fede5 = t637;
    *(uint8_t*)0x7fff001fede4 = t638;
    *(uint8_t*)0x7fff001fede3 = t639;
    *(uint8_t*)0x7fff001fede2 = t640;
    *(uint8_t*)0x7fff001fede1 = t641;
    *(uint64_t*)0x7fff001fede0 = v9335;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t642;
    *(uint8_t*)0x7fff001fedc6 = t643;
    *(uint8_t*)0x7fff001fedc5 = t644;
    *(uint8_t*)0x7fff001fedc4 = t645;
    *(uint8_t*)0x7fff001fedc3 = t646;
    *(uint8_t*)0x7fff001fedc2 = t647;
    *(uint8_t*)0x7fff001fedc1 = t648;
    *(uint64_t*)0x7fff001fedc0 = v9348;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t649;
    *(uint8_t*)0x7fff001fedae = t650;
    *(uint8_t*)0x7fff001fedad = t651;
    *(uint8_t*)0x7fff001fedac = t652;
    *(uint8_t*)0x7fff001fedab = t653;
    *(uint8_t*)0x7fff001fedaa = t654;
    *(uint8_t*)0x7fff001feda9 = t655;
    *(uint64_t*)0x7fff001feda8 = v9361;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t656;
    *(uint8_t*)0x7fff001fed9e = t657;
    *(uint8_t*)0x7fff001fed9d = t658;
    *(uint8_t*)0x7fff001fed9c = t659;
    *(uint8_t*)0x7fff001fed9b = t660;
    *(uint8_t*)0x7fff001fed9a = t661;
    *(uint8_t*)0x7fff001fed99 = t662;
    *(uint64_t*)0x7fff001fed98 = v9374;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t663;
    *(uint8_t*)0x7fff001fed96 = t664;
    *(uint8_t*)0x7fff001fed95 = t665;
    *(uint8_t*)0x7fff001fed94 = t666;
    *(uint8_t*)0x7fff001fed93 = t667;
    *(uint8_t*)0x7fff001fed92 = t668;
    *(uint8_t*)0x7fff001fed91 = t669;
    *(uint64_t*)0x7fff001fed90 = v9387;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t670;
    *(uint8_t*)0x7fff001fedd6 = t671;
    *(uint8_t*)0x7fff001fedd5 = t672;
    *(uint8_t*)0x7fff001fedd4 = t673;
    *(uint8_t*)0x7fff001fedd3 = t674;
    *(uint8_t*)0x7fff001fedd2 = t675;
    *(uint8_t*)0x7fff001fedd1 = t676;
    *(uint64_t*)0x7fff001fedd0 = v9400;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t677;
    *(uint8_t*)0x7fff001fed8e = t678;
    *(uint8_t*)0x7fff001fed8d = t679;
    *(uint8_t*)0x7fff001fed8c = t680;
    *(uint8_t*)0x7fff001fed8b = t681;
    *(uint8_t*)0x7fff001fed8a = t682;
    *(uint8_t*)0x7fff001fed89 = t683;
    *(uint64_t*)0x7fff001fed88 = v9413;

    // 0x14023246a: and ecx, edx
    *(bytes<0>*)<sym> = t684;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t685;
    *(uint8_t*)0x7fff001fedfe = t686;
    *(uint8_t*)0x7fff001fedfd = t687;
    *(uint8_t*)0x7fff001fedfc = t688;
    *(uint8_t*)0x7fff001fedfb = t689;
    *(uint8_t*)0x7fff001fedfa = t690;
    *(uint8_t*)0x7fff001fedf9 = t691;
    *(uint64_t*)0x7fff001fedf8 = v9437;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9584;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9680;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9636;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t692;
    *(uint8_t*)0x7fff001fedbe = t693;
    *(uint8_t*)0x7fff001fedbd = t694;
    *(uint8_t*)0x7fff001fedbc = t695;
    *(uint8_t*)0x7fff001fedbb = t696;
    *(uint8_t*)0x7fff001fedba = t697;
    *(uint8_t*)0x7fff001fedb9 = t698;
    *(uint64_t*)0x7fff001fedb8 = v9966;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v9966;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v10081;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t706;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t707;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t708;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v10180;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t709;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t710;
    *(uint8_t*)0x7fff001fee76 = t711;
    *(uint8_t*)0x7fff001fee75 = t712;
    *(uint8_t*)0x7fff001fee74 = t713;
    *(uint8_t*)0x7fff001fee73 = t714;
    *(uint8_t*)0x7fff001fee72 = t715;
    *(uint8_t*)0x7fff001fee71 = t716;
    *(uint64_t*)0x7fff001fee70 = v10138;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t717;
    *(uint8_t*)0x7fff001feece = t718;
    *(uint8_t*)0x7fff001feecd = t719;
    *(uint8_t*)0x7fff001feecc = t720;
    *(uint8_t*)0x7fff001feecb = t721;
    *(uint8_t*)0x7fff001feeca = t722;
    *(uint8_t*)0x7fff001feec9 = t723;
    *(uint64_t*)0x7fff001feec8 = v10318;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10349;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t724;
    *(uint8_t*)0x7fff001fef2e = t725;
    *(uint8_t*)0x7fff001fef2d = t726;
    *(uint8_t*)0x7fff001fef2c = t727;
    *(uint8_t*)0x7fff001fef2b = t728;
    *(uint8_t*)0x7fff001fef2a = t729;
    *(uint8_t*)0x7fff001fef29 = t730;
    *(uint64_t*)0x7fff001fef28 = v10416;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t731;
    *(uint8_t*)0x7fff001fef36 = t732;
    *(uint8_t*)0x7fff001fef35 = t733;
    *(uint8_t*)0x7fff001fef34 = t734;
    *(uint8_t*)0x7fff001fef33 = t735;
    *(uint8_t*)0x7fff001fef32 = t736;
    *(uint8_t*)0x7fff001fef31 = t737;
    *(uint64_t*)0x7fff001fef30 = v10447;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t738;
    *(uint8_t*)0x7fff001fef46 = t739;
    *(uint8_t*)0x7fff001fef45 = t740;
    *(uint8_t*)0x7fff001fef44 = t741;
    *(uint8_t*)0x7fff001fef43 = t742;
    *(uint8_t*)0x7fff001fef42 = t743;
    *(uint8_t*)0x7fff001fef41 = t744;
    *(uint64_t*)0x7fff001fef40 = v10534;

    // 0x1402327ef: mov esi, r14d
    *(bytes<0>*)<sym> = t745;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t746;
    *(uint8_t*)0x7fff001fef66 = t747;
    *(uint8_t*)0x7fff001fef65 = t748;
    *(uint8_t*)0x7fff001fef64 = t749;
    *(uint8_t*)0x7fff001fef63 = t750;
    *(uint8_t*)0x7fff001fef62 = t751;
    *(uint8_t*)0x7fff001fef61 = t752;
    *(uint64_t*)0x7fff001fef60 = v10570;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t753;
    *(uint8_t*)0x7fff001fefb6 = t754;
    *(uint8_t*)0x7fff001fefb5 = t755;
    *(uint8_t*)0x7fff001fefb4 = t756;
    *(uint8_t*)0x7fff001fefb3 = t757;
    *(uint8_t*)0x7fff001fefb2 = t758;
    *(uint8_t*)0x7fff001fefb1 = t759;
    *(uint64_t*)0x7fff001fefb0 = v10635;

    // 0x14023286a: sub esi, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x140232870: add esi, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = t762;
    *(uint8_t*)0x7fff001fefda = t763;
    *(uint8_t*)0x7fff001fefd9 = t764;
    *(uint32_t*)0x7fff001fefd8 = v10714;

    // 0x140232883: sub esi, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x140232889: add esi, ecx
    *(bytes<0>*)<sym> = t766;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t767;
    *(uint8_t*)0x7fff001fefde = t768;
    *(uint8_t*)0x7fff001fefdd = t769;
    *(uint8_t*)0x7fff001fefdc = t770;
    *(uint32_t*)0x7fff001fefdc = v10752;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10768;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t771;
    *(uint8_t*)0x7fff001fefee = t772;
    *(uint8_t*)0x7fff001fefed = t773;
    *(uint8_t*)0x7fff001fefec = t774;
    *(uint8_t*)0x7fff001fefeb = t775;
    *(uint8_t*)0x7fff001fefea = t776;
    *(uint8_t*)0x7fff001fefe9 = t777;
    *(uint64_t*)0x7fff001fefe8 = v10791;

    // 0x14046452a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14046452f;

    // 0x140464537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14046453b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t778;
    *(uint8_t*)0x7fff001feff6 = t779;
    *(uint8_t*)0x7fff001feff5 = t780;
    *(uint8_t*)0x7fff001feff4 = t781;
    *(uint8_t*)0x7fff001feff3 = t782;
    *(uint8_t*)0x7fff001feff2 = t783;
    *(uint8_t*)0x7fff001feff1 = t784;
    *(uint64_t*)0x7fff001feff0 = v10918;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t785;
    *(uint8_t*)0x7fff001fefee = t786;
    *(uint8_t*)0x7fff001fefed = t787;
    *(uint8_t*)0x7fff001fefec = t788;
    *(uint8_t*)0x7fff001fefeb = t789;
    *(uint8_t*)0x7fff001fefea = t790;
    *(uint8_t*)0x7fff001fefe9 = t791;
    *(uint64_t*)0x7fff001fefe8 = v10926;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t792;
    *(uint8_t*)0x7fff001fefe6 = t793;
    *(uint8_t*)0x7fff001fefe5 = t794;
    *(uint8_t*)0x7fff001fefe4 = t795;
    *(uint8_t*)0x7fff001fefe3 = t796;
    *(uint8_t*)0x7fff001fefe2 = t797;
    *(uint8_t*)0x7fff001fefe1 = t798;
    *(uint64_t*)0x7fff001fefe0 = v10958;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v10956;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;
```
