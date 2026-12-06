# Devirtualized pseudocode — chain driver_1403dffe1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dffe1` |
| seed | `0x491467d422c2c1f9` |
| insns_emulated | `3873` |
| expected_insns | `1301` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df851b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1205 |
| raw mem_writes | 6509 |
| stmts after lifting | 2778 |
| constant-only writes before fold | 1422 |
| constant-only writes after fold  | 1422 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 795 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x14032df90
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df851d
```

## CSE common sub-expressions

```
    t1 = (v3915 ^ v3911)
    t2 = (v3917 * v3911)
    t3 = (v3928 >> 0x3c)
    t4 = (v3937 >> 0x20)
    t5 = (v3939 >> (zext<64>(extract<7:0>(v3930)) & 0x3f))
    t6 = (v3955 ^ v3953)
    t7 = (v3957 * v3953)
    t8 = (v3968 >> 0x3c)
    t9 = (v3977 >> 0x20)
   t10 = (v3979 >> (zext<64>(extract<7:0>(v3970)) & 0x3f))
   t11 = (v3946 ^ v3924)
   t12 = (v3993 * v3911)
   t13 = (v3986 ^ v3964)
   t14 = (v4004 * v3953)
   t15 = (v4011 ^ v4000)
   t16 = (v4022 ^ v4015)
   t17 = (v4033 ^ v4031)
   t18 = (v4035 * v4031)
   t19 = (v4046 >> 0x3c)
   t20 = (v4055 >> 0x20)
   t21 = (v4057 >> (zext<64>(extract<7:0>(v4048)) & 0x3f))
   t22 = (v4064 ^ v4042)
   t23 = (v4071 * v4031)
   t24 = (v4078 ^ v4000)
   t25 = (v4100 ^ v4093)
   t26 = (v4102 | v4024)
   t27 = concat(0x0, ((v4121 == 1) ? 0x1 : 0x0))
   t28 = (v3913 ^ v4125)
   t29 = (v4127 * v4125)
   t30 = (v4138 >> 0x3c)
   t31 = (v4147 >> 0x20)
   t32 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t33 = (v4156 ^ v4134)
   t34 = (v4163 * v4125)
   t35 = (v4170 ^ v4000)
   t36 = concat(0x0, ((v4189 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4210)
   t38 = (v4427 - v4409)
   t39 = (v4429 + v4448)
   t40 = (v4450 * v4218)
   t41 = (v4448 - v4458)
   t42 = (v4473 - v4409)
   t43 = (v4233 + v4492)
   t44 = (v5656 ^ v5654)
   t45 = (v5658 * v5654)
   t46 = (v5669 >> 0x3c)
   t47 = (v5678 >> 0x20)
   t48 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
   t49 = (v5687 ^ v5665)
   t50 = (v5713 * v5654)
   t51 = (v5720 ^ v4000)
   t52 = (v5771 + v5724)
   t53 = (v5773 * v4211)
   t54 = (v5969 - v5952)
   t55 = (v5992 + v5952)
   t56 = (v6211 - v6203)
   t57 = (v6221 + v6213)
   t58 = (v6247 ^ v6243)
   t59 = (v6249 * v6243)
   t60 = (v6260 >> 0x3c)
   t61 = (v6269 >> 0x20)
   t62 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t63 = (v6287 ^ v6285)
   t64 = (v6289 * v6285)
   t65 = (v6300 >> 0x3c)
   t66 = (v6309 >> 0x20)
   t67 = (v6311 >> (zext<64>(extract<7:0>(v6302)) & 0x3f))
   t68 = (v6278 ^ v6256)
   t69 = (v6325 * v6243)
   t70 = (v6318 ^ v6296)
   t71 = (v6336 * v6285)
   t72 = (v6332 ^ v6343)
   t73 = (v6354 ^ v6347)
   t74 = (v6365 ^ v6363)
   t75 = (v6367 * v6363)
   t76 = (v6378 >> 0x3c)
   t77 = (v6387 >> 0x20)
   t78 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
   t79 = (v6396 ^ v6374)
   t80 = (v6403 * v6363)
   t81 = (v6410 ^ v6343)
   t82 = (v6421 ^ v6414)
   t83 = (v6432 ^ v6430)
   t84 = (v6434 * v6430)
   t85 = (v6445 >> 0x3c)
   t86 = (v6454 >> 0x20)
   t87 = (v6456 >> (zext<64>(extract<7:0>(v6447)) & 0x3f))
   t88 = (v6423 | v6356)
   t89 = (v6463 ^ v6441)
   t90 = (v6477 * v6430)
   t91 = (v6484 ^ v6343)
   t92 = (v6495 ^ v6488)
   t93 = (v6515 - v6235)
   t94 = (v6497 | v6470)
   t95 = concat(0x0, ((v6547 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6553)
   t97 = (v6576 ^ v6574)
   t98 = (v6578 * v6574)
   t99 = (v6589 >> 0x3c)
  t100 = (v6598 >> 0x20)
  t101 = (v6600 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t102 = (v6607 ^ v6585)
  t103 = (v6614 * v6574)
  t104 = (v6621 ^ v6343)
  t105 = (v6625 - v6235)
  t106 = (v6632 - v6538)
  t107 = (v6648 + v6640)
  t108 = (v6650 * v6561)
  t109 = (v6538 + v6847)
  t110 = (v6864 + v6235)
  t111 = (v6874 - v6866)
  t112 = (v6876 + 0x4efd6)
  t113 = (v7094 - v6235)
  t114 = (v7096 - v6538)
  t115 = (v7104 - v6847)
  t116 = (v7112 - v6905)
  t117 = (v7128 + v7120)
  t118 = (v6866 + v2805)
  t119 = (v7138 + v6905)
  t120 = (v7154 + v7146)
  t121 = (v7215 - v7208)
  t122 = (v7229 | v7247)
  t123 = (v7256 * v7249)
  t124 = (v7258 + v7208)
  t125 = (v7292 - v7299)
  t126 = (v7217 - v7258)
  t127 = (v7315 - v7311)
  t128 = (v7360 - v7258)
  t129 = (v7299 + v7311)
  t130 = (v7368 - v7311)
  t131 = (v7392 * v7394)
  t132 = (v7376 + v7396)
  t133 = (v7384 - v7396)
  t134 = (v7323 - v7396)
  t135 = (v7400 + v7426)
  t136 = (v7416 - v7426)
  t137 = zext<?>(v7482)
  t138 = zext<?>(v7485)
  t139 = (v7486 + v7486)
  t140 = (v7501 + v7480)
  t141 = (v7503 - v7493)
  t142 = (v7523 & v7521)
  t143 = (v7511 & v7521)
  t144 = (v7539 >> 0x22)
  t145 = (v7480 >> 0x21)
  t146 = zext<?>(v7555)
  t147 = zext<?>(v7571)
  t148 = (v7513 & v7521)
  t149 = zext<?>(v7595)
  t150 = zext<?>(v7604)
  t151 = (v7605 << 0x22)
  t152 = (v7613 | v7580)
  t153 = (v7627 - v7620)
  t154 = (v7637 * v7262)
  t155 = (v7643 - v7620)
  t156 = (v7653 - v7639)
  t157 = (v7629 - v7639)
  t158 = (v7639 + v7620)
  t159 = (v7671 + v7679)
  t160 = (v7663 - v7679)
  t161 = (v7701 | v7394)
  t162 = (v7691 * v7721)
  t163 = (v7728 + v7683)
  t164 = (v7794 * v7786)
  t165 = (v7784 - v7796)
  t166 = (v7776 + v7800)
  t167 = (v7786 - v7796)
  t168 = (v7796 + v3452)
  t169 = (v7818 - v7843)
  t170 = (v7826 + v7843)
  t171 = (v7721 | v7309)
  t172 = (v7858 * v7876)
  t173 = (v7866 + v7883)
  t174 = (v7915 - v7917)
  t175 = (v7927 | v7874)
  t176 = concat(extract<63:8>(v7808), 0x0)
  t177 = zext<?>(v7966)
  t178 = concat(extract<63:8>(v7967), 0x98)
  t179 = (v8018 * v7919)
  t180 = (v8029 - v8025)
  t181 = (v8025 + v7917)
  t182 = (v8055 + v8045)
  t183 = (v8078 * v4211)
  t184 = (v8084 - v7620)
  t185 = (v7620 + v8080)
  t186 = (v8086 - v8080)
  t187 = (v7645 - v8080)
  t188 = (v8094 + v8118)
  t189 = (v8110 - v8118)
  t190 = (v8130 * v7876)
  t191 = (v8138 + v8122)
  t192 = zext<?>(v8228)
  t193 = zext<?>(v8236)
  t194 = zext<?>(v8243)
  t195 = (v8252 - v8220)
  t196 = (v8254 * v7249)
  t197 = (v8220 + v8273)
  t198 = zext<?>(v8307)
  t199 = zext<?>(v8312)
  t200 = zext<?>(v8320)
  t201 = zext<?>(v8328)
  t202 = (v8336 >> 0x16)
  t203 = zext<?>(v8345)
  t204 = zext<?>(v8348)
  t205 = zext<?>(v8367)
  t206 = zext<?>(v8370)
  t207 = concat(0x0, (((~(v8387) & ~(v8391)) == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((~(v8404) & ~(v8408)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v8412)
  t210 = zext<?>(v8423)
  t211 = zext<?>(v8431)
  t212 = zext<?>(v8440)
  t213 = zext<?>(v8449)
  t214 = (v8441 << 0x16)
  t215 = (v8329 | v8457)
  t216 = (v8226 >> 0x2c)
  t217 = zext<?>(v8500)
  t218 = concat(0x0, (((~(v8517) & ~(v8521)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v8542)
  t220 = concat(0x0, ((v8563 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v8567)
  t222 = zext<?>(v8575)
  t223 = concat(0x0, (((~(v8592) & ~(v8596)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v8678)
  t225 = zext<?>(v8687)
  t226 = concat(0x0, ((v8708 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v8712)
  t228 = zext<?>(v8720)
  t229 = zext<?>(v8728)
  t230 = zext<?>(v8739)
  t231 = zext<?>(v8748)
  t232 = zext<?>(v8757)
  t233 = (v8464 & v8766)
  t234 = (v8758 << 0x2c)
  t235 = (v8768 | v8775)
  t236 = (v8789 - v8273)
  t237 = (v8807 - v8803)
  t238 = (v8809 + v8782)
  t239 = (v8782 - v8825)
  t240 = (v8825 + v8837)
  t241 = (v8851 - v8837)
  t242 = (v8853 * v8861)
  t243 = (v8863 + v8849)
  t244 = (v8926 | v8930)
  t245 = (v8932 | v7229)
  t246 = (v8939 * v8948)
  t247 = (v8909 - v8956)
  t248 = (v8960 + v5586)
  t249 = (v8976 + v8956)
  t250 = (v8992 + v8984)
  t251 = (v8994 + v9004)
  t252 = (v9029 | v9027)
  t253 = (v9031 | v8930)
  t254 = (v9038 | v9002)
  t255 = (v9052 - v9054)
  t256 = (v9066 * v9056)
  t257 = (v9073 + v9054)
  t258 = (v9098 - v9096)
  t259 = (v9108 * v9100)
  t260 = (v9096 + v9110)
  t261 = (v9100 - v9110)
  t262 = (v9130 - v9114)
  t263 = (v9114 + v9140)
  t264 = (v9122 - v9140)
  t265 = (v9152 * v7876)
  t266 = (v9160 + v9144)
  t267 = (v9187 + v4429)
  t268 = (v9197 + v4409)
  t269 = (v9189 - v8803)
  t270 = (v9199 + v8803)
  t271 = (v9207 - v9183)
  t272 = (v9215 + v9183)
  t273 = (v9241 + v9239)
  t274 = (v9223 * v8861)
  t275 = (v9243 + v9251)
  t276 = concat(extract<63:8>(v9255), 0x98)
  t277 = zext<?>(v9285)
  t278 = zext<?>(v9293)
  t279 = (v9294 | v8861)
  t280 = (v9054 - v9308)
  t281 = (v9301 * v9310)
  t282 = (v9318 + v9308)
  t283 = (v9503 * v9507)
  t284 = (v9513 + v9509)
  t285 = (v9509 - v9523)
  t286 = (v9535 + v9527)
  t287 = (v9537 * v7929)
  t288 = (v9505 * v9551)
  t289 = (v9545 - v9547)
  t290 = (v9551 + v9557)
  t291 = (v9557 - v9573)
  t292 = (v9585 + v9577)
  t293 = (v9553 + v9464)
  t294 = (v9599 + v9523)
  t295 = (v9607 + v9547)
  t296 = (v9615 + v9573)
  t297 = (v9639 + v9631)
  t298 = (v9641 + v8600)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v2818)
  t384 = extract<55:48>(v2818)
  t385 = extract<47:40>(v2818)
  t386 = extract<39:32>(v2818)
  t387 = extract<31:24>(v2818)
  t388 = extract<23:16>(v2818)
  t389 = extract<15:8>(v2818)
  t390 = extract<63:56>(v2831)
  t391 = extract<55:48>(v2831)
  t392 = extract<47:40>(v2831)
  t393 = extract<39:32>(v2831)
  t394 = extract<31:24>(v2831)
  t395 = extract<23:16>(v2831)
  t396 = extract<15:8>(v2831)
  t397 = extract<63:56>(v2946)
  t398 = extract<55:48>(v2946)
  t399 = extract<47:40>(v2946)
  t400 = extract<39:32>(v2946)
  t401 = extract<31:24>(v2946)
  t402 = extract<23:16>(v2946)
  t403 = extract<15:8>(v2946)
  t404 = extract<63:56>(v2959)
  t405 = extract<55:48>(v2959)
  t406 = extract<47:40>(v2959)
  t407 = extract<39:32>(v2959)
  t408 = extract<31:24>(v2959)
  t409 = extract<23:16>(v2959)
  t410 = extract<15:8>(v2959)
  t411 = extract<63:56>(v2974)
  t412 = extract<55:48>(v2974)
  t413 = extract<47:40>(v2974)
  t414 = extract<39:32>(v2974)
  t415 = extract<31:24>(v2974)
  t416 = extract<23:16>(v2974)
  t417 = extract<15:8>(v2974)
  t418 = extract<63:56>(v3002)
  t419 = extract<55:48>(v3002)
  t420 = extract<47:40>(v3002)
  t421 = extract<39:32>(v3002)
  t422 = extract<31:24>(v3002)
  t423 = extract<23:16>(v3002)
  t424 = extract<15:8>(v3002)
  t425 = extract<63:56>(v3015)
  t426 = extract<55:48>(v3015)
  t427 = extract<47:40>(v3015)
  t428 = extract<39:32>(v3015)
  t429 = extract<31:24>(v3015)
  t430 = extract<23:16>(v3015)
  t431 = extract<15:8>(v3015)
  t432 = extract<63:56>(v3028)
  t433 = extract<55:48>(v3028)
  t434 = extract<47:40>(v3028)
  t435 = extract<39:32>(v3028)
  t436 = extract<31:24>(v3028)
  t437 = extract<23:16>(v3028)
  t438 = extract<15:8>(v3028)
  t439 = extract<63:56>(v3041)
  t440 = extract<55:48>(v3041)
  t441 = extract<47:40>(v3041)
  t442 = extract<39:32>(v3041)
  t443 = extract<31:24>(v3041)
  t444 = extract<23:16>(v3041)
  t445 = extract<15:8>(v3041)
  t446 = extract<63:56>(v4000)
  t447 = extract<55:48>(v4000)
  t448 = extract<47:40>(v4000)
  t449 = extract<39:32>(v4000)
  t450 = extract<31:24>(v4000)
  t451 = extract<23:16>(v4000)
  t452 = extract<15:8>(v4000)
  t453 = (v4174 - v4181)
  t454 = (extract<31:0>(v4208) & extract<31:0>(v4123))
  t455 = extract<63:56>(v4211)
  t456 = extract<55:48>(v4211)
  t457 = extract<47:40>(v4211)
  t458 = extract<39:32>(v4211)
  t459 = extract<31:24>(v4210)
  t460 = extract<23:16>(v4210)
  t461 = extract<15:8>(v4210)
  t462 = extract<63:56>(v4429)
  t463 = extract<55:48>(v4429)
  t464 = extract<47:40>(v4429)
  t465 = extract<39:32>(v4429)
  t466 = extract<31:24>(v4429)
  t467 = extract<23:16>(v4429)
  t468 = extract<15:8>(v4429)
  t469 = extract<63:56>(v4458)
  t470 = extract<55:48>(v4458)
  t471 = extract<47:40>(v4458)
  t472 = extract<39:32>(v4458)
  t473 = extract<31:24>(v4458)
  t474 = extract<23:16>(v4458)
  t475 = extract<15:8>(v4458)
  t476 = extract<63:56>(v4473)
  t477 = extract<55:48>(v4473)
  t478 = extract<47:40>(v4473)
  t479 = extract<39:32>(v4473)
  t480 = extract<31:24>(v4473)
  t481 = extract<23:16>(v4473)
  t482 = extract<15:8>(v4473)
  t483 = extract<63:56>(v4492)
  t484 = extract<55:48>(v4492)
  t485 = extract<47:40>(v4492)
  t486 = extract<39:32>(v4492)
  t487 = extract<31:24>(v4492)
  t488 = extract<23:16>(v4492)
  t489 = extract<15:8>(v4492)
  t490 = extract<63:56>(v4511)
  t491 = extract<55:48>(v4511)
  t492 = extract<47:40>(v4511)
  t493 = extract<39:32>(v4511)
  t494 = extract<31:24>(v4511)
  t495 = extract<23:16>(v4511)
  t496 = extract<15:8>(v4511)
  t497 = (extract<31:0>(v6551) & 0x1)
  t498 = extract<63:56>(v6554)
  t499 = extract<55:48>(v6554)
  t500 = extract<47:40>(v6554)
  t501 = extract<39:32>(v6554)
  t502 = extract<31:24>(v6553)
  t503 = extract<23:16>(v6553)
  t504 = extract<15:8>(v6553)
  t505 = extract<63:56>(v7168)
  t506 = extract<55:48>(v7168)
  t507 = extract<47:40>(v7168)
  t508 = extract<39:32>(v7168)
  t509 = extract<31:24>(v7168)
  t510 = extract<23:16>(v7168)
  t511 = extract<15:8>(v7168)
  t512 = extract<63:56>(v7229)
  t513 = extract<55:48>(v7229)
  t514 = extract<47:40>(v7229)
  t515 = extract<39:32>(v7229)
  t516 = extract<63:56>(v7249)
  t517 = extract<55:48>(v7249)
  t518 = extract<47:40>(v7249)
  t519 = extract<39:32>(v7249)
  t520 = extract<31:24>(v7249)
  t521 = extract<23:16>(v7249)
  t522 = extract<15:8>(v7249)
  t523 = extract<63:56>(v7461)
  t524 = extract<55:48>(v7461)
  t525 = extract<47:40>(v7461)
  t526 = extract<39:32>(v7461)
  t527 = extract<31:24>(v7461)
  t528 = extract<23:16>(v7461)
  t529 = extract<15:8>(v7461)
  t530 = extract<31:0>(v7480)
  t531 = (v7482 & 0xf1970c9e)
  t532 = (extract<31:0>(v7548) & 0xa11e565)
  t533 = (v7532 - v7525)
  t534 = (extract<31:0>(v7541) + zext<?>(v7565))
  t535 = (v7532 - v7580)
  t536 = (v7571 - (v7555 + zext<?>(v7589)))
  t537 = (v7595 + 0x508f2b2)
  t538 = extract<63:56>(v7721)
  t539 = extract<55:48>(v7721)
  t540 = extract<47:40>(v7721)
  t541 = extract<39:32>(v7721)
  t542 = extract<31:24>(v7721)
  t543 = extract<23:16>(v7721)
  t544 = extract<15:8>(v7721)
  t545 = extract<63:56>(v7743)
  t546 = extract<55:48>(v7743)
  t547 = extract<47:40>(v7743)
  t548 = extract<39:32>(v7743)
  t549 = extract<31:24>(v7743)
  t550 = extract<23:16>(v7743)
  t551 = extract<15:8>(v7743)
  t552 = extract<63:56>(v7876)
  t553 = extract<55:48>(v7876)
  t554 = extract<47:40>(v7876)
  t555 = extract<39:32>(v7876)
  t556 = extract<31:24>(v7876)
  t557 = extract<23:16>(v7876)
  t558 = extract<15:8>(v7876)
  t559 = extract<63:56>(v7929)
  t560 = extract<55:48>(v7929)
  t561 = extract<47:40>(v7929)
  t562 = extract<39:32>(v7929)
  t563 = extract<31:24>(v7929)
  t564 = extract<23:16>(v7929)
  t565 = extract<15:8>(v7929)
  t566 = extract<31:0>(v7964)
  t567 = extract<63:56>(v8059)
  t568 = extract<55:48>(v8059)
  t569 = extract<47:40>(v8059)
  t570 = extract<39:32>(v8059)
  t571 = extract<31:24>(v8059)
  t572 = extract<23:16>(v8059)
  t573 = extract<15:8>(v8059)
  t574 = extract<63:56>(v8142)
  t575 = extract<55:48>(v8142)
  t576 = extract<47:40>(v8142)
  t577 = extract<39:32>(v8142)
  t578 = extract<31:24>(v8142)
  t579 = extract<23:16>(v8142)
  t580 = extract<15:8>(v8142)
  t581 = (0x7a0ce964 | extract<31:0>(v8226))
  t582 = extract<31:0>((v8053 + v8226))
  t583 = (v8236 - v8228)
  t584 = extract<63:56>(v8254)
  t585 = extract<55:48>(v8254)
  t586 = extract<47:40>(v8254)
  t587 = extract<39:32>(v8254)
  t588 = extract<31:24>(v8254)
  t589 = extract<23:16>(v8254)
  t590 = extract<15:8>(v8254)
  t591 = extract<63:56>(v8273)
  t592 = extract<55:48>(v8273)
  t593 = extract<47:40>(v8273)
  t594 = extract<39:32>(v8273)
  t595 = extract<31:24>(v8273)
  t596 = extract<23:16>(v8273)
  t597 = extract<15:8>(v8273)
  t598 = extract<63:56>(v8288)
  t599 = extract<55:48>(v8288)
  t600 = extract<47:40>(v8288)
  t601 = extract<39:32>(v8288)
  t602 = extract<31:24>(v8288)
  t603 = extract<23:16>(v8288)
  t604 = extract<15:8>(v8288)
  t605 = extract<31:0>(v8226)
  t606 = (v8307 & 0x3fffff)
  t607 = (v8236 & 0x3fffff)
  t608 = (v8243 & 0x3fffff)
  t609 = extract<31:0>(v8338)
  t610 = (v8345 & 0x3fffff)
  t611 = extract<31:0>((v8360 + v8338))
  t612 = (extract<31:0>(v8338) | 0x9fa605e8)
  t613 = (v8312 - v8320)
  t614 = (v8328 - v8320)
  t615 = (v8367 + extract<31:0>(v8393))
  t616 = (v8412 & 0x3fffff)
  t617 = (v8412 - v8370)
  t618 = (v8431 - extract<31:0>(v8410))
  t619 = (0x3fffff & v8440)
  t620 = (0x7ce7e | extract<31:0>(v8471))
  t621 = (v8348 - v8423)
  t622 = (0x9fa605e8 + extract<31:0>(v8393))
  t623 = (v8542 & 0x3fffff)
  t624 = (extract<31:0>(v8565) & extract<31:0>(v8393))
  t625 = (v8567 | extract<31:0>(v8523))
  t626 = (v8449 - v8423)
  t627 = extract<63:56>(v8600)
  t628 = extract<55:48>(v8600)
  t629 = extract<47:40>(v8600)
  t630 = extract<39:32>(v8600)
  t631 = extract<31:24>(v8600)
  t632 = extract<23:16>(v8600)
  t633 = extract<15:8>(v8600)
  t634 = extract<63:56>(v8613)
  t635 = extract<55:48>(v8613)
  t636 = extract<47:40>(v8613)
  t637 = extract<39:32>(v8613)
  t638 = extract<31:24>(v8613)
  t639 = extract<23:16>(v8613)
  t640 = extract<15:8>(v8613)
  t641 = extract<63:56>(v8626)
  t642 = extract<55:48>(v8626)
  t643 = extract<47:40>(v8626)
  t644 = extract<39:32>(v8626)
  t645 = extract<31:24>(v8626)
  t646 = extract<23:16>(v8626)
  t647 = extract<15:8>(v8626)
  t648 = extract<63:56>(v7898)
  t649 = extract<55:48>(v7898)
  t650 = extract<47:40>(v7898)
  t651 = extract<39:32>(v7898)
  t652 = extract<31:24>(v7898)
  t653 = extract<23:16>(v7898)
  t654 = extract<15:8>(v7898)
  t655 = extract<63:56>(v8650)
  t656 = extract<55:48>(v8650)
  t657 = extract<47:40>(v8650)
  t658 = extract<39:32>(v8650)
  t659 = extract<31:24>(v8650)
  t660 = extract<23:16>(v8650)
  t661 = extract<15:8>(v8650)
  t662 = extract<63:56>(v8665)
  t663 = extract<55:48>(v8665)
  t664 = extract<47:40>(v8665)
  t665 = extract<39:32>(v8665)
  t666 = extract<31:24>(v8665)
  t667 = extract<23:16>(v8665)
  t668 = extract<15:8>(v8665)
  t669 = (v8370 + extract<31:0>(v8410))
  t670 = -(v8678)
  t671 = (v8687 & 0x3fffff)
  t672 = (extract<31:0>(v8710) & extract<31:0>(v8410))
  t673 = (v8712 | extract<31:0>(v8663))
  t674 = (v8720 + v8500)
  t675 = (0x7ce7e + extract<31:0>(v8471))
  t676 = (v8739 + v8575)
  t677 = (v8748 - v8728)
  t678 = extract<63:56>(v8867)
  t679 = extract<55:48>(v8867)
  t680 = extract<47:40>(v8867)
  t681 = extract<39:32>(v8867)
  t682 = extract<31:24>(v8867)
  t683 = extract<23:16>(v8867)
  t684 = extract<15:8>(v8867)
  t685 = extract<63:56>(v9008)
  t686 = extract<55:48>(v9008)
  t687 = extract<47:40>(v9008)
  t688 = extract<39:32>(v9008)
  t689 = extract<31:24>(v9008)
  t690 = extract<23:16>(v9008)
  t691 = extract<15:8>(v9008)
  t692 = extract<63:56>(v9077)
  t693 = extract<55:48>(v9077)
  t694 = extract<47:40>(v9077)
  t695 = extract<39:32>(v9077)
  t696 = extract<31:24>(v9077)
  t697 = extract<23:16>(v9077)
  t698 = extract<15:8>(v9077)
  t699 = extract<63:56>(v9164)
  t700 = extract<55:48>(v9164)
  t701 = extract<47:40>(v9164)
  t702 = extract<39:32>(v9164)
  t703 = extract<31:24>(v9164)
  t704 = extract<23:16>(v9164)
  t705 = extract<15:8>(v9164)
  t706 = extract<63:56>(v9255)
  t707 = extract<55:48>(v9255)
  t708 = extract<47:40>(v9255)
  t709 = extract<39:32>(v9255)
  t710 = extract<31:24>(v9255)
  t711 = extract<23:16>(v9255)
  t712 = extract<15:8>(v9255)
  t713 = (0x98 & extract<31:0>(v7249))
  t714 = (v9285 & 0x1)
  t715 = extract<63:56>(v9322)
  t716 = extract<55:48>(v9322)
  t717 = extract<47:40>(v9322)
  t718 = extract<39:32>(v9322)
  t719 = extract<31:24>(v9322)
  t720 = extract<23:16>(v9322)
  t721 = extract<15:8>(v9322)
  t722 = extract<7:0>(v9717)
  t723 = (0x2 * extract<7:0>(v9717))
  t724 = (0x3 * extract<7:0>(v9717))
  t725 = (0x4 * extract<7:0>(v9717))
  t726 = (0x5 * extract<7:0>(v9717))
  t727 = (0x6 * extract<7:0>(v9717))
  t728 = (0x7 * extract<7:0>(v9717))
  t729 = (0x8 * extract<7:0>(v9717))
  t730 = (0x9 * extract<7:0>(v9717))
  t731 = (0xa * extract<7:0>(v9717))
  t732 = (0xb * extract<7:0>(v9717))
  t733 = (0xc * extract<7:0>(v9717))
  t734 = (0xd * extract<7:0>(v9717))
  t735 = (0xe * extract<7:0>(v9717))
  t736 = (0xf * extract<7:0>(v9717))
  t737 = (0x10 * extract<7:0>(v9717))
  t738 = (0x11 * extract<7:0>(v9717))
  t739 = (0x12 * extract<7:0>(v9717))
  t740 = (0x13 * extract<7:0>(v9717))
  t741 = (0x14 * extract<7:0>(v9717))
  t742 = (0x15 * extract<7:0>(v9717))
  t743 = (0x16 * extract<7:0>(v9717))
  t744 = (0x17 * extract<7:0>(v9717))
  t745 = (0x18 * extract<7:0>(v9717))
  t746 = (0x19 * extract<7:0>(v9717))
  t747 = (0x1a * extract<7:0>(v9717))
  t748 = (0x1b * extract<7:0>(v9717))
  t749 = (0x1c * extract<7:0>(v9717))
  t750 = (0x1d * extract<7:0>(v9717))
  t751 = (0x1e * extract<7:0>(v9717))
  t752 = (0x1f * extract<7:0>(v9717))
  t753 = (0x20 * extract<7:0>(v9717))
  t754 = (0x21 * extract<7:0>(v9717))
  t755 = (0x22 * extract<7:0>(v9717))
  t756 = (0x23 * extract<7:0>(v9717))
  t757 = (0x24 * extract<7:0>(v9717))
  t758 = (0x25 * extract<7:0>(v9717))
  t759 = (0x26 * extract<7:0>(v9717))
  t760 = (0x27 * extract<7:0>(v9717))
  t761 = (0x28 * extract<7:0>(v9717))
  t762 = (0x29 * extract<7:0>(v9717))
  t763 = (0x2a * extract<7:0>(v9717))
  t764 = (0x2b * extract<7:0>(v9717))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414db3a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f90a55: mov rbp, rsp
    rbp = v2770;

    // 0x140f90a5f: mov rdi, r12
    rdi = v2673;

    // 0x140f90a69: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140f90a74: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140f90a7d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f90a89: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140f90a91: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140f90ad1: mov r12, r13
    r12 = v2890;

    // 0x140f90ad7: mov rcx, r12
    rcx = v2894;

    // 0x140f90aee: imul rdx, rsi
    rdx = v2914;

    // 0x140f90af8: mov rdx, rdi
    rdx = v2792;

    // 0x140f90afb: mov r10, qword ptr [rdi + 0x50]
    r10 = v2054;

    // 0x140f90b06: mov rdi, qword ptr [rdi + 0x88]
    rdi = v2058;

    // 0x140f90b11: mov rbx, qword ptr [rdx + 0xc0]
    rbx = v2390;

    // 0x140f90b18: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x140f90b26: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x140f90b31: mov rcx, rdx
    rcx = v2944;

    // 0x140f90b34: mov rdx, qword ptr [rdx + 0x100]
    rdx = v2055;

    // 0x140f90b42: mov r9, qword ptr [rcx + 0x150]
    r9 = v2403;

    // 0x140f90b50: mov r8, qword ptr [rcx + 0x158]
    r8 = v2059;

    // 0x140f90b5e: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140f90b87: mov rcx, r12
    rcx = v2894;

    // 0x140f90b9a: imul rdx, rsi
    rdx = v3088;

    // 0x140f90bbf: mov rcx, r12
    rcx = v2894;

    // 0x140f90bd2: imul rdx, rsi
    rdx = v3150;

    // 0x140f90bfe: mov rcx, r12
    rcx = v2894;

    // 0x140f90c11: imul rdx, rsi
    rdx = v3223;

    // 0x140f90c36: mov rcx, r12
    rcx = v2894;

    // 0x140f90c49: imul rdx, rsi
    rdx = v3285;

    // 0x140f90c6e: mov rcx, r12
    rcx = v2894;

    // 0x140f90c81: imul rdx, rsi
    rdx = v3347;

    // 0x140f90c85: mov r8, rsi
    r8 = v2888;

    // 0x140f90cc3: mov rdx, r12
    rdx = v2894;

    // 0x140f90cd6: imul rdx, r8
    rdx = v3430;

    // 0x140f90cf5: mov rcx, r11
    rcx = v2844;

    // 0x140f90cfb: mov r10, rcx
    r10 = v3484;

    // 0x140f90d26: imul rsi, r8
    rsi = v3526;

    // 0x140f90d2a: mov r9, r8
    r9 = v3359;

    // 0x140f90d5a: mov r8, r13
    r8 = v2890;

    // 0x140f90d70: imul rdx, r14
    rdx = v3624;

    // 0x140f90da2: imul rdx, r9
    rdx = v3709;

    // 0x140f90dc4: mov rax, r12
    rax = v2894;

    // 0x140f90de1: imul rcx, r13
    rcx = v3763;

    // 0x140f90df8: mov rax, r12
    rax = v2894;

    // 0x140f90e0b: imul rcx, r13
    rcx = v3823;

    // 0x140f90e22: mov rax, r12
    rax = v2894;

    // 0x140f90e35: imul rcx, r13
    rcx = v3872;

    // 0x140f90e4d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2818;

    // 0x140f90e51: mov rsi, rdx
    rsi = v3913;

    // 0x140f90e54: xor rsi, rax
    rsi = t1;

    // 0x140f90e57: imul rsi, rax
    rsi = t2;

    // 0x140f90e5b: mov rcx, rsi
    rcx = v3924;

    // 0x140f90e5e: shr rcx, 0x3c
    rcx = t3;

    // 0x140f90e62: mov rdi, rsi
    rdi = v3924;

    // 0x140f90e65: shr rdi, 0x20
    rdi = t4;

    // 0x140f90e69: shr rdi, cl
    rdi = t5;

    // 0x140f90e76: mov rbx, rdx
    rbx = v3913;

    // 0x140f90e79: xor rbx, r8
    rbx = t6;

    // 0x140f90e7c: imul rbx, r8
    rbx = t7;

    // 0x140f90e80: mov rcx, rbx
    rcx = v3964;

    // 0x140f90e83: shr rcx, 0x3c
    rcx = t8;

    // 0x140f90e87: mov r14, rbx
    r14 = v3964;

    // 0x140f90e8a: shr r14, 0x20
    r14 = t9;

    // 0x140f90e8e: shr r14, cl
    r14 = t10;

    // 0x140f90e91: xor rdi, rsi
    rdi = t11;

    // 0x140f90e94: imul rdi, rax
    rdi = t12;

    // 0x140f90e98: xor r14, rbx
    r14 = t13;

    // 0x140f90e9b: imul r14, r8
    r14 = t14;

    // 0x140f90e9f: xor r14, rdi
    r14 = t15;

    // 0x140f90eac: xor rsi, r14
    rsi = t16;

    // 0x140f90eb9: mov r8, rdx
    r8 = v3913;

    // 0x140f90ebc: xor r8, rax
    r8 = t17;

    // 0x140f90ebf: imul r8, rax
    r8 = t18;

    // 0x140f90ec3: mov rcx, r8
    rcx = v4042;

    // 0x140f90ec6: shr rcx, 0x3c
    rcx = t19;

    // 0x140f90eca: mov rbx, r8
    rbx = v4042;

    // 0x140f90ecd: shr rbx, 0x20
    rbx = t20;

    // 0x140f90ed1: shr rbx, cl
    rbx = t21;

    // 0x140f90ed4: xor rbx, r8
    rbx = t22;

    // 0x140f90ed7: imul rbx, rax
    rbx = t23;

    // 0x140f90edf: xor rbx, rdi
    rbx = t24;

    // 0x140f90eec: xor rcx, rbx
    rcx = t25;

    // 0x140f90ef1: or rcx, rsi
    rcx = t26;

    // 0x140f90ef4: sete al
    rax = t27;

    // 0x140f90f01: xor rdx, rsi
    rdx = t28;

    // 0x140f90f04: imul rdx, rsi
    rdx = t29;

    // 0x140f90f08: mov rcx, rdx
    rcx = v4134;

    // 0x140f90f0b: shr rcx, 0x3c
    rcx = t30;

    // 0x140f90f0f: mov rbx, rdx
    rbx = v4134;

    // 0x140f90f12: shr rbx, 0x20
    rbx = t31;

    // 0x140f90f16: shr rbx, cl
    rbx = t32;

    // 0x140f90f19: xor rbx, rdx
    rbx = t33;

    // 0x140f90f1c: imul rbx, rsi
    rbx = t34;

    // 0x140f90f20: xor rbx, rdi
    rbx = t35;

    // 0x140f90f3a: mov rcx, qword ptr [rcx + r9]
    rcx = v3721;

    // 0x140f90f4a: sete cl
    rcx = t36;

    // 0x140f90f4d: and ecx, eax
    rcx = t37;

    // 0x140f90f4f: mov r8, rcx
    r8 = v4211;

    // 0x140f90f60: mov r9, qword ptr [rax + r10]
    r9 = v3721;

    // 0x140f90f71: mov rax, r12
    rax = v2894;

    // 0x140f90f84: imul rcx, r13
    rcx = v4256;

    // 0x140f90fac: mov rax, r11
    rax = v2844;

    // 0x140f90faf: mov r10, r11
    r10 = v2844;

    // 0x140f90fb9: mov r13, qword ptr [rbp - 0x80]
    r13 = v2972;

    // 0x140f90fd3: mov r14, qword ptr [rbp - 0x20]
    r14 = v3359;

    // 0x140f90fd7: imul rsi, r14
    rsi = v4356;

    // 0x140f90fee: mov r11, rsi
    r11 = v4370;

    // 0x140f91012: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3028;

    // 0x140f91019: sub rdi, rsi
    rdi = t38;

    // 0x140f9102d: add rdi, rdx
    rdi = t39;

    // 0x140f91030: imul rdi, r8
    rdi = t40;

    // 0x140f9103b: sub rdx, rdi
    rdx = t41;

    // 0x140f91045: sub rdx, rsi
    rdx = t42;

    // 0x140f9104f: add r9, rdx
    r9 = t43;

    // 0x140f91059: mov r8, qword ptr [rbp - 0x28]
    r8 = v3582;

    // 0x140f9105d: imul rcx, r8
    rcx = v4399;

    // 0x140f91074: mov rdi, rsi
    rdi = v4553;

    // 0x140f91077: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3597;

    // 0x140f9107b: mov rdx, rbx
    rdx = v4557;

    // 0x140f91097: imul rsi, rdi
    rsi = v4579;

    // 0x140f910cf: imul rsi, r14
    rsi = v4662;

    // 0x140f910f3: imul rcx, r8
    rcx = v4701;

    // 0x140f910f7: mov rax, rbx
    rax = v4557;

    // 0x140f91100: mov r11, rax
    r11 = v4723;

    // 0x140f9111a: imul rax, rdi
    rax = v4735;

    // 0x140f91145: imul rsi, r14
    rsi = v4812;

    // 0x140f91169: imul rcx, r8
    rcx = v4851;

    // 0x140f91193: imul rdx, rdi
    rdx = v4890;

    // 0x140f911cf: mov rdi, rcx
    rdi = v4976;

    // 0x140f911d7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2987;

    // 0x140f911db: mov rsi, rcx
    rsi = v4988;

    // 0x140f911ef: mov rax, rdx
    rax = v5013;

    // 0x140f911fd: mov r10, r15
    r10 = v5026;

    // 0x140f91212: add r10, r9
    r10 = v5039;

    // 0x140f91215: mov r12, r10
    r12 = v5054;

    // 0x140f91218: add r10, rax
    r10 = v5019;

    // 0x140f9121b: imul rdi, r8
    rdi = v4984;

    // 0x140f91264: mov r8, r11
    r8 = v5096;

    // 0x140f912bc: mov rax, qword ptr [rbp - 0x68]
    rax = v2987;

    // 0x140f912d5: mov rax, r11
    rax = v5096;

    // 0x140f91338: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3892;

    // 0x140f9133c: mov rcx, qword ptr [rcx + rdx]
    rcx = v3721;

    // 0x140f91354: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4276;

    // 0x140f91358: mov r10, qword ptr [rcx + rdx]
    r10 = v3721;

    // 0x140f913a3: mov r8, rax
    r8 = v5640;

    // 0x140f913a6: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5630;

    // 0x140f913b5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2818;

    // 0x140f913b9: xor rdi, rax
    rdi = t44;

    // 0x140f913bc: imul rdi, rax
    rdi = t45;

    // 0x140f913c0: mov rcx, rdi
    rcx = v5665;

    // 0x140f913c3: shr rcx, 0x3c
    rcx = t46;

    // 0x140f913c7: mov rdx, rdi
    rdx = v5665;

    // 0x140f913ca: shr rdx, 0x20
    rdx = t47;

    // 0x140f913ce: shr rdx, cl
    rdx = t48;

    // 0x140f913db: xor rdx, rdi
    rdx = t49;

    // 0x140f913de: imul rdx, rax
    rdx = t50;

    // 0x140f913e2: xor rdx, qword ptr [rbp - 0x40]
    rdx = t51;

    // 0x140f913f0: mov r8, r10
    r8 = v5552;

    // 0x140f913fa: mov rcx, r8
    rcx = v5742;

    // 0x140f91401: mov rax, r8
    rax = v5742;

    // 0x140f91415: add rdi, rdx
    rdi = t52;

    // 0x140f91429: mov r8, r10
    r8 = v5552;

    // 0x140f91433: mov rcx, r8
    rcx = v5803;

    // 0x140f9143a: mov rdx, r8
    rdx = v5803;

    // 0x140f91458: mov r8, r10
    r8 = v5552;

    // 0x140f9145b: mov r14, r10
    r14 = v5552;

    // 0x140f91465: mov rcx, r8
    rcx = v5863;

    // 0x140f9146c: mov r9, r8
    r9 = v5863;

    // 0x140f91483: mov rbx, rcx
    rbx = v5894;

    // 0x140f914ab: imul rdi, qword ptr [rbp - 0x70]
    rdi = t53;

    // 0x140f914b0: mov r10, qword ptr [rbp - 0x20]
    r10 = v3359;

    // 0x140f914b7: mov r11, qword ptr [rbp - 0x58]
    r11 = v2846;

    // 0x140f914c8: sub rdx, rdi
    rdx = t54;

    // 0x140f914d2: imul rdx, rcx
    rdx = v5971;

    // 0x140f914d6: mov rcx, rbx
    rcx = v5901;

    // 0x140f914e9: mov r8, r14
    r8 = v5854;

    // 0x140f914fa: mov rcx, r8
    rcx = v6029;

    // 0x140f91501: mov r9, r8
    r9 = v6029;

    // 0x140f91531: mov r9, rcx
    r9 = v6110;

    // 0x140f9153e: mov r8, r14
    r8 = v5854;

    // 0x140f91548: mov rcx, r8
    rcx = v6125;

    // 0x140f9154f: mov r10, r8
    r10 = v6125;

    // 0x140f91574: add rdx, rdi
    rdx = t55;

    // 0x140f91577: mov rax, r10
    rax = v6185;

    // 0x140f9157a: sub rax, rdx
    rax = t56;

    // 0x140f91587: add r12, rax
    r12 = t57;

    // 0x140f9158e: add r12, rdx
    r12 = v6203;

    // 0x140f9159b: mov r13, qword ptr [rbp - 0x78]
    r13 = v2959;

    // 0x140f9159f: mov r8, r13
    r8 = v6245;

    // 0x140f915a2: xor r8, rax
    r8 = t58;

    // 0x140f915a5: imul r8, rax
    r8 = t59;

    // 0x140f915a9: mov rcx, r8
    rcx = v6256;

    // 0x140f915ac: shr rcx, 0x3c
    rcx = t60;

    // 0x140f915b0: mov rdx, r8
    rdx = v6256;

    // 0x140f915b3: shr rdx, 0x20
    rdx = t61;

    // 0x140f915b7: shr rdx, cl
    rdx = t62;

    // 0x140f915c4: mov r10, r13
    r10 = v6245;

    // 0x140f915c7: xor r10, r9
    r10 = t63;

    // 0x140f915ca: imul r10, r9
    r10 = t64;

    // 0x140f915ce: mov rcx, r10
    rcx = v6296;

    // 0x140f915d1: shr rcx, 0x3c
    rcx = t65;

    // 0x140f915d5: mov rdi, r10
    rdi = v6296;

    // 0x140f915d8: shr rdi, 0x20
    rdi = t66;

    // 0x140f915dc: shr rdi, cl
    rdi = t67;

    // 0x140f915df: xor rdx, r8
    rdx = t68;

    // 0x140f915e2: imul rdx, rax
    rdx = t69;

    // 0x140f915e6: xor rdi, r10
    rdi = t70;

    // 0x140f915e9: imul rdi, r9
    rdi = t71;

    // 0x140f915ed: xor rdx, rdi
    rdx = t72;

    // 0x140f915fa: xor rax, rdx
    rax = t73;

    // 0x140f91607: mov r8, r13
    r8 = v6245;

    // 0x140f9160a: xor r8, rdx
    r8 = t74;

    // 0x140f9160d: imul r8, rdx
    r8 = t75;

    // 0x140f91611: mov rcx, r8
    rcx = v6374;

    // 0x140f91614: shr rcx, 0x3c
    rcx = t76;

    // 0x140f91618: mov r9, r8
    r9 = v6374;

    // 0x140f9161b: shr r9, 0x20
    r9 = t77;

    // 0x140f9161f: shr r9, cl
    r9 = t78;

    // 0x140f91622: xor r9, r8
    r9 = t79;

    // 0x140f91625: imul r9, rdx
    r9 = t80;

    // 0x140f91629: xor r9, rdi
    r9 = t81;

    // 0x140f91636: xor rdx, r9
    rdx = t82;

    // 0x140f91643: mov r9, r13
    r9 = v6245;

    // 0x140f91646: xor r9, r8
    r9 = t83;

    // 0x140f91649: imul r9, r8
    r9 = t84;

    // 0x140f9164d: mov rcx, r9
    rcx = v6441;

    // 0x140f91650: shr rcx, 0x3c
    rcx = t85;

    // 0x140f91654: mov r10, r9
    r10 = v6441;

    // 0x140f91657: shr r10, 0x20
    r10 = t86;

    // 0x140f9165b: shr r10, cl
    r10 = t87;

    // 0x140f9165e: or rdx, rax
    rdx = t88;

    // 0x140f91661: xor r10, r9
    r10 = t89;

    // 0x140f91664: imul r10, r8
    r10 = t90;

    // 0x140f91668: xor r10, rdi
    r10 = t91;

    // 0x140f91675: xor rcx, r10
    rcx = t92;

    // 0x140f9167b: mov r8, qword ptr [rbp - 0x28]
    r8 = v3582;

    // 0x140f9168c: sub r14, r12
    r14 = t93;

    // 0x140f91696: imul r14, rax
    r14 = v6517;

    // 0x140f9169a: or rcx, rdx
    rcx = t94;

    // 0x140f916a2: sete cl
    rcx = t95;

    // 0x140f916a5: and ecx, r8d
    rcx = t96;

    // 0x140f916a8: mov rax, rcx
    rax = v6554;

    // 0x140f916b9: mov r8, r13
    r8 = v6245;

    // 0x140f916bc: xor r8, rdx
    r8 = t97;

    // 0x140f916bf: imul r8, rdx
    r8 = t98;

    // 0x140f916c3: mov rcx, r8
    rcx = v6585;

    // 0x140f916c6: shr rcx, 0x3c
    rcx = t99;

    // 0x140f916ca: mov r9, r8
    r9 = v6585;

    // 0x140f916cd: shr r9, 0x20
    r9 = t100;

    // 0x140f916d1: shr r9, cl
    r9 = t101;

    // 0x140f916d4: xor r9, r8
    r9 = t102;

    // 0x140f916d7: imul r9, rdx
    r9 = t103;

    // 0x140f916db: xor r9, rdi
    r9 = t104;

    // 0x140f916de: sub r9, r12
    r9 = t105;

    // 0x140f916e1: sub r9, r14
    r9 = t106;

    // 0x140f916ee: add rsi, r9
    rsi = t107;

    // 0x140f916fb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2987;

    // 0x140f916ff: mov r8, rbx
    r8 = v6660;

    // 0x140f91702: xor r8, rdi
    r8 = v6658;

    // 0x140f91709: mov rcx, r8
    rcx = v6671;

    // 0x140f91710: mov r11, r8
    r11 = v6671;

    // 0x140f91727: mov r10, rbx
    r10 = v6660;

    // 0x140f9172a: xor r10, r9
    r10 = v6707;

    // 0x140f91731: mov rcx, r10
    rcx = v6718;

    // 0x140f91738: mov r8, r10
    r8 = v6718;

    // 0x140f9175a: mov r9, rbx
    r9 = v6660;

    // 0x140f9175d: mov r15, rbx
    r15 = v6660;

    // 0x140f91760: xor r9, rdi
    r9 = v6769;

    // 0x140f91767: mov rcx, r9
    rcx = v6782;

    // 0x140f9176e: mov r10, r9
    r10 = v6782;

    // 0x140f9179c: imul rsi, rax
    rsi = t108;

    // 0x140f917a0: mov rax, qword ptr [rbp - 0x10]
    rax = v4555;

    // 0x140f917a7: mov r13, qword ptr [rbp - 0x58]
    r13 = v2846;

    // 0x140f917ae: lea r8, [r14 + rsi]
    r8 = t109;

    // 0x140f917b2: add r8, r12
    r8 = t110;

    // 0x140f917bf: sub rbx, r8
    rbx = t111;

    // 0x140f917c2: add rbx, 0x4efd6
    rbx = t112;

    // 0x140f917d1: imul rbx, rdx
    rbx = v6884;

    // 0x140f917e6: mov r10, r15
    r10 = v6773;

    // 0x140f917e9: mov rdx, r15
    rdx = v6773;

    // 0x140f917ec: xor r10, r9
    r10 = v6918;

    // 0x140f917f3: mov rcx, r10
    rcx = v6931;

    // 0x140f917fa: mov r15, r10
    r15 = v6931;

    // 0x140f91828: mov r9, qword ptr [rbp - 0x48]
    r9 = v4607;

    // 0x140f9182c: mov rax, qword ptr [rcx + r9]
    rax = v3721;

    // 0x140f91845: mov r15, r9
    r15 = v7018;

    // 0x140f91852: xor rdx, rdi
    rdx = v7027;

    // 0x140f91859: mov rcx, rdx
    rcx = v7036;

    // 0x140f91860: mov r9, rdx
    r9 = v7036;

    // 0x140f9187b: mov rcx, r9
    rcx = v7076;

    // 0x140f9187e: sub rcx, r12
    rcx = t113;

    // 0x140f91881: sub rcx, r14
    rcx = t114;

    // 0x140f91884: sub rcx, rsi
    rcx = t115;

    // 0x140f91887: sub rcx, rbx
    rcx = t116;

    // 0x140f91894: add rax, rcx
    rax = t117;

    // 0x140f91897: add r8, qword ptr [rbp - 0xf0]
    r8 = t118;

    // 0x140f9189e: add r8, rbx
    r8 = t119;

    // 0x140f918ab: add rcx, r8
    rcx = t120;

    // 0x140f918b2: add rcx, rax
    rcx = v7156;

    // 0x140f918c5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6999;

    // 0x140f918c9: mov rdx, rdi
    rdx = v7204;

    // 0x140f918cf: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x140f918d3: sub rbx, rdx
    rbx = t121;

    // 0x140f918d6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6156;

    // 0x140f918da: mov r10, qword ptr [rbp - 0x70]
    r10 = v4211;

    // 0x140f918de: or rcx, r10
    rcx = v7227;

    // 0x140f918e8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5979;

    // 0x140f918ec: or rcx, rsi
    rcx = t122;

    // 0x140f918ef: mov rsi, rbx
    rsi = v7217;

    // 0x140f918f2: imul rsi, rcx
    rsi = t123;

    // 0x140f918f6: mov r11, rcx
    r11 = v7249;

    // 0x140f91909: lea rax, [rsi + rdx]
    rax = t124;

    // 0x140f9190d: sub rdi, rax
    rdi = t125;

    // 0x140f91910: mov r9, qword ptr [rbp - 0x18]
    r9 = v6525;

    // 0x140f91914: imul rdi, r9
    rdi = v7301;

    // 0x140f91918: sub rbx, rsi
    rbx = t126;

    // 0x140f9191b: sub rbx, rdi
    rbx = t127;

    // 0x140f9193c: mov rcx, r12
    rcx = v7350;

    // 0x140f91942: sub rcx, rsi
    rcx = t128;

    // 0x140f91945: add rax, rdi
    rax = t129;

    // 0x140f91948: sub rcx, rdi
    rcx = t130;

    // 0x140f9194b: mov rdx, rbx
    rdx = v7323;

    // 0x140f9194e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6554;

    // 0x140f91952: imul rdx, r8
    rdx = t131;

    // 0x140f91956: add rax, rdx
    rax = t132;

    // 0x140f91959: sub rcx, rdx
    rcx = t133;

    // 0x140f9195c: sub rbx, rdx
    rbx = t134;

    // 0x140f9195f: mov r14, qword ptr [rbp - 0x28]
    r14 = v6892;

    // 0x140f91963: imul rcx, r14
    rcx = v7408;

    // 0x140f91967: add rax, rcx
    rax = t135;

    // 0x140f9196a: sub rbx, rcx
    rbx = t136;

    // 0x140f91978: add rbx, rax
    rbx = v7430;

    // 0x140f91982: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3041;

    // 0x140f91989: mov eax, edi
    rax = t137;

    // 0x140f9198b: and eax, 0xf1970c9e
    rax = t138;

    // 0x140f91990: add rax, rax
    rax = t139;

    // 0x140f9199d: add rcx, rdi
    rcx = t140;

    // 0x140f919a0: mov rdx, rcx
    rdx = v7503;

    // 0x140f919a3: sub rcx, rax
    rcx = t141;

    // 0x140f919b0: mov rsi, rdi
    rsi = v7480;

    // 0x140f919b3: and rsi, rbx
    rsi = t142;

    // 0x140f919b6: and rdx, rbx
    rdx = t143;

    // 0x140f919b9: mov rax, rdi
    rax = v7480;

    // 0x140f919bc: shr rax, 0x22
    rax = t144;

    // 0x140f919c0: shr rdi, 0x21
    rdi = t145;

    // 0x140f919c4: and edi, 0xa11e565
    rdi = t146;

    // 0x140f919cd: adc eax, 0
    rax = t147;

    // 0x140f919d0: and rcx, rbx
    rcx = t148;

    // 0x140f919d6: sbb eax, edi
    rax = t149;

    // 0x140f919d8: add eax, 0x508f2b2
    rax = t150;

    // 0x140f919dd: shl rax, 0x22
    rax = t151;

    // 0x140f919e1: or rax, rcx
    rax = t152;

    // 0x140f919e4: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2831;

    // 0x140f919eb: sub rsi, rax
    rsi = t153;

    // 0x140f919ee: mov rcx, rsi
    rcx = v7629;

    // 0x140f919f1: imul rcx, r11
    rcx = t154;

    // 0x140f919f5: mov r13, qword ptr [rbp - 0x78]
    r13 = v2959;

    // 0x140f919f9: sub r13, rax
    r13 = t155;

    // 0x140f919fc: mov rdx, r13
    rdx = v7645;

    // 0x140f919ff: sub rdx, rcx
    rdx = t156;

    // 0x140f91a02: sub rsi, rcx
    rsi = t157;

    // 0x140f91a05: add rcx, rax
    rcx = t158;

    // 0x140f91a08: imul rdx, r9
    rdx = v7655;

    // 0x140f91a0c: add rcx, rdx
    rcx = t159;

    // 0x140f91a0f: sub rsi, rdx
    rsi = t160;

    // 0x140f91a12: mov rbx, r15
    rbx = v7025;

    // 0x140f91a15: or rbx, r14
    rbx = v7424;

    // 0x140f91a1c: mov r11, r8
    r11 = v7394;

    // 0x140f91a1f: or rbx, r8
    rbx = t161;

    // 0x140f91a22: imul rsi, rbx
    rsi = t162;

    // 0x140f91a2d: add rsi, rcx
    rsi = t163;

    // 0x140f91a37: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2922;

    // 0x140f91a4b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5854;

    // 0x140f91a55: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3671;

    // 0x140f91a5f: mov r15, r10
    r15 = v7227;

    // 0x140f91a62: imul r15, rcx
    r15 = t164;

    // 0x140f91a66: sub rdx, r15
    rdx = t165;

    // 0x140f91a69: add rsi, rdx
    rsi = t166;

    // 0x140f91a6c: mov rdx, rsi
    rdx = v7808;

    // 0x140f91a6f: sub rcx, r15
    rcx = t167;

    // 0x140f91a72: add r15, qword ptr [rbp - 0xb8]
    r15 = t168;

    // 0x140f91a79: mov r14, qword ptr [rbp - 0x20]
    r14 = v6156;

    // 0x140f91a7d: or r14, qword ptr [rbp - 0x30]
    r14 = v5979;

    // 0x140f91a81: imul rdx, r14
    rdx = v7816;

    // 0x140f91a8c: sub rcx, rdx
    rcx = t169;

    // 0x140f91a8f: add r15, rdx
    r15 = t170;

    // 0x140f91a92: mov rdx, r9
    rdx = v7309;

    // 0x140f91a95: or rbx, r9
    rbx = t171;

    // 0x140f91a98: imul rcx, rbx
    rcx = t172;

    // 0x140f91aa3: add r15, rcx
    r15 = t173;

    // 0x140f91aa6: mov r9, qword ptr [rbp - 0x120]
    r9 = v6092;

    // 0x140f91ab4: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2946;

    // 0x140f91abb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6999;

    // 0x140f91abf: sub r8, rdi
    r8 = t174;

    // 0x140f91ac2: mov rcx, r11
    rcx = v7719;

    // 0x140f91ac5: or rcx, rdx
    rcx = t175;

    // 0x140f91ac8: mov r10, rcx
    r10 = v7929;

    // 0x140f91ad2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2846;

    // 0x140f91ae1: mov sil, byte ptr [rbp - 0x50]
    rsi = t176;

    // 0x140f91ae5: mov ecx, esi
    rcx = t177;

    // 0x140f91ae7: or cl, dl
    rcx = t178;

    // 0x140f91afa: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4774;

    // 0x140f91b01: mov rdx, qword ptr [rdx + r9]
    rdx = v3721;

    // 0x140f91b17: or rcx, r10
    rcx = v7936;

    // 0x140f91b1a: imul rcx, r8
    rcx = t179;

    // 0x140f91b21: sub r12, rcx
    r12 = t180;

    // 0x140f91b24: add rcx, rdi
    rcx = t181;

    // 0x140f91b27: mov rsi, rdi
    rsi = v7917;

    // 0x140f91b2a: imul r12, qword ptr [rbp - 0x40]
    r12 = v8037;

    // 0x140f91b2f: add r12, rcx
    r12 = t182;

    // 0x140f91b39: mov rcx, r13
    rcx = v7645;

    // 0x140f91b3c: imul rcx, qword ptr [rbp - 0x70]
    rcx = t183;

    // 0x140f91b41: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5527;

    // 0x140f91b48: sub rdx, rax
    rdx = t184;

    // 0x140f91b4b: add rax, rcx
    rax = t185;

    // 0x140f91b4e: sub rdx, rcx
    rdx = t186;

    // 0x140f91b51: sub r13, rcx
    r13 = t187;

    // 0x140f91b54: imul rdx, r14
    rdx = v8102;

    // 0x140f91b58: add rax, rdx
    rax = t188;

    // 0x140f91b5b: sub r13, rdx
    r13 = t189;

    // 0x140f91b5e: imul r13, rbx
    r13 = t190;

    // 0x140f91b62: add r13, rax
    r13 = t191;

    // 0x140f91b69: mov rax, rdi
    rax = v7917;

    // 0x140f91b91: mov rdi, rcx
    rdi = v8213;

    // 0x140f91b94: mov r13, rsi
    r13 = v8053;

    // 0x140f91b9a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3028;

    // 0x140f91ba1: or eax, r10d
    rax = t192;

    // 0x140f91ba4: lea r8d, [rsi + r10]
    r8 = t193;

    // 0x140f91ba8: mov r11, rsi
    r11 = v8053;

    // 0x140f91bab: mov ecx, r8d
    rcx = t193;

    // 0x140f91bae: sub r8d, eax
    r8 = t194;

    // 0x140f91bb1: mov rax, qword ptr [rbp - 0xd8]
    rax = v2974;

    // 0x140f91bb8: sub rax, rdi
    rax = t195;

    // 0x140f91bc2: imul rax, qword ptr [rbp - 0x48]
    rax = t196;

    // 0x140f91bce: add rdi, rax
    rdi = t197;

    // 0x140f91bd5: mov esi, r10d
    rsi = t198;

    // 0x140f91bdd: and esi, eax
    rsi = t199;

    // 0x140f91bdf: and ecx, eax
    rcx = t200;

    // 0x140f91be1: and r8d, eax
    r8 = t201;

    // 0x140f91be4: mov r12, r10
    r12 = v8226;

    // 0x140f91be7: shr r12, 0x16
    r12 = t202;

    // 0x140f91beb: mov edi, r12d
    rdi = t203;

    // 0x140f91bee: and edi, eax
    rdi = t204;

    // 0x140f91bf6: mov r14, r11
    r14 = v8239;

    // 0x140f91bfd: lea eax, [r14 + r12]
    rax = t205;

    // 0x140f91c01: or r12d, r14d
    r12 = t206;

    // 0x140f91c08: seta dl
    rdx = t207;

    // 0x140f91c11: seta r13b
    r13 = t208;

    // 0x140f91c15: add eax, edx
    rax = t209;

    // 0x140f91c17: mov ecx, eax
    rcx = t209;

    // 0x140f91c19: and ecx, r9d
    rcx = t210;

    // 0x140f91c1c: sub eax, r12d
    rax = t211;

    // 0x140f91c1f: sub eax, r13d
    rax = t212;

    // 0x140f91c22: and r9d, eax
    r9 = t213;

    // 0x140f91c25: shl rax, 0x16
    rax = t214;

    // 0x140f91c29: or r8, rax
    r8 = t215;

    // 0x140f91c2c: shr r10, 0x2c
    r10 = t216;

    // 0x140f91c30: mov rax, r11
    rax = v8239;

    // 0x140f91c3d: or esi, r10d
    rsi = t217;

    // 0x140f91c44: seta al
    rax = t218;

    // 0x140f91c51: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4918;

    // 0x140f91c58: mov r11, qword ptr [rbp - 0x140]
    r11 = v5694;

    // 0x140f91c63: add r14d, edx
    r14 = t219;

    // 0x140f91c6f: sete dil
    rdi = t220;

    // 0x140f91c73: and edi, edx
    rdi = t221;

    // 0x140f91c75: or edi, eax
    rdi = t222;

    // 0x140f91c7c: mov r11, qword ptr [rbp - 0x148]
    r11 = v2673;

    // 0x140f91c83: mov r14, qword ptr [rbp - 0x108]
    r14 = v7168;

    // 0x140f91c8d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7461;

    // 0x140f91c98: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7743;

    // 0x140f91ca7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8059;

    // 0x140f91cb2: seta al
    rax = t223;

    // 0x140f91cb5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8142;

    // 0x140f91cc0: add r12d, r13d
    r12 = t224;

    // 0x140f91cc3: neg r12d
    r12 = t225;

    // 0x140f91ccf: sete cl
    rcx = t226;

    // 0x140f91cd2: and ecx, r13d
    rcx = t227;

    // 0x140f91cd5: or ecx, eax
    rcx = t228;

    // 0x140f91cd7: add ecx, esi
    rcx = t229;

    // 0x140f91cd9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8480;

    // 0x140f91cdd: add edx, r10d
    rdx = t230;

    // 0x140f91ce0: add edx, edi
    rdx = t231;

    // 0x140f91ce2: sub edx, ecx
    rdx = t232;

    // 0x140f91cee: and r8, rax
    r8 = t233;

    // 0x140f91cf1: shl rdx, 0x2c
    rdx = t234;

    // 0x140f91cf5: or r8, rdx
    r8 = t235;

    // 0x140f91cf8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8254;

    // 0x140f91cff: sub rdx, qword ptr [rbp - 0x90]
    rdx = t236;

    // 0x140f91d06: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4511;

    // 0x140f91d0d: mov r12, qword ptr [rbp - 0x88]
    r12 = v7836;

    // 0x140f91d14: imul rsi, r12
    rsi = v8799;

    // 0x140f91d18: mov r9, qword ptr [rbp - 0x168]
    r9 = v4492;

    // 0x140f91d1f: sub r9, rsi
    r9 = t237;

    // 0x140f91d22: add r9, r8
    r9 = t238;

    // 0x140f91d25: mov rax, qword ptr [rbp - 0x50]
    rax = v8288;

    // 0x140f91d29: sub r8, rax
    r8 = t239;

    // 0x140f91d2c: mov r10, qword ptr [rbp - 0x18]
    r10 = v6525;

    // 0x140f91d30: imul r8, r10
    r8 = v8827;

    // 0x140f91d34: add rax, r8
    rax = t240;

    // 0x140f91d37: mov rcx, rax
    rcx = v8841;

    // 0x140f91d3a: mov rax, rdx
    rax = v8791;

    // 0x140f91d3d: sub rax, r8
    rax = t241;

    // 0x140f91d40: mov r13, qword ptr [rbp - 0x100]
    r13 = v7721;

    // 0x140f91d47: imul rax, r13
    rax = t242;

    // 0x140f91d4b: add rax, rcx
    rax = t243;

    // 0x140f91d5f: mov r15, qword ptr [rbp - 0x58]
    r15 = v2846;

    // 0x140f91d66: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3484;

    // 0x140f91d7d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5979;

    // 0x140f91d81: or rdi, r10
    rdi = v8917;

    // 0x140f91d84: mov rdx, rdi
    rdx = v8919;

    // 0x140f91d87: mov r8, rdi
    r8 = v8919;

    // 0x140f91d8a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6554;

    // 0x140f91d8e: or rdx, rbx
    rdx = t244;

    // 0x140f91d91: or rdx, qword ptr [rbp - 0x118]
    rdx = t245;

    // 0x140f91d98: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2987;

    // 0x140f91d9c: add rdi, rcx
    rdi = v8909;

    // 0x140f91d9f: imul rdx, rdi
    rdx = t246;

    // 0x140f91da3: sub rcx, rdx
    rcx = t247;

    // 0x140f91da6: add rcx, qword ptr [rbp - 0xa8]
    rcx = t248;

    // 0x140f91db4: add rax, rdx
    rax = t249;

    // 0x140f91dc1: add rdx, rax
    rdx = t250;

    // 0x140f91dc4: mov rax, qword ptr [rbp - 0x40]
    rax = v7701;

    // 0x140f91dc8: imul rcx, rax
    rcx = v8968;

    // 0x140f91dcc: add rdx, rcx
    rdx = t251;

    // 0x140f91dd6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4211;

    // 0x140f91dda: mov rcx, r8
    rcx = v8928;

    // 0x140f91ddd: or rcx, rdi
    rcx = t252;

    // 0x140f91de0: or rcx, rbx
    rcx = t253;

    // 0x140f91de3: or rcx, rax
    rcx = t254;

    // 0x140f91de6: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3002;

    // 0x140f91ded: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3041;

    // 0x140f91df4: sub rax, rbx
    rax = t255;

    // 0x140f91df7: mov r8, qword ptr [rbp - 0x20]
    r8 = v6156;

    // 0x140f91dfb: or rcx, r8
    rcx = v9045;

    // 0x140f91dfe: imul rcx, rax
    rcx = t256;

    // 0x140f91e02: add rcx, rbx
    rcx = t257;

    // 0x140f91e0c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2818;

    // 0x140f91e10: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3015;

    // 0x140f91e17: sub rdx, rcx
    rdx = t258;

    // 0x140f91e1a: mov rax, rdi
    rax = v9027;

    // 0x140f91e1d: imul rax, rdx
    rax = t259;

    // 0x140f91e21: add rcx, rax
    rcx = t260;

    // 0x140f91e24: sub rdx, rax
    rdx = t261;

    // 0x140f91e27: mov rax, qword ptr [rbp - 0x190]
    rax = v4193;

    // 0x140f91e2e: sub rax, rcx
    rax = t262;

    // 0x140f91e31: imul rax, r12
    rax = v9132;

    // 0x140f91e35: add rcx, rax
    rcx = t263;

    // 0x140f91e38: sub rdx, rax
    rdx = t264;

    // 0x140f91e3b: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t265;

    // 0x140f91e43: add rdx, rcx
    rdx = t266;

    // 0x140f91e4d: imul r9, r10
    r9 = v8817;

    // 0x140f91e51: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4473;

    // 0x140f91e58: add rdx, qword ptr [rbp - 0x178]
    rdx = t267;

    // 0x140f91e5f: mov rax, qword ptr [rbp - 0x188]
    rax = v4458;

    // 0x140f91e66: add rax, qword ptr [rbp - 0x180]
    rax = t268;

    // 0x140f91e6d: sub rdx, rsi
    rdx = t269;

    // 0x140f91e70: add rax, rsi
    rax = t270;

    // 0x140f91e73: sub rdx, r9
    rdx = t271;

    // 0x140f91e76: add rax, r9
    rax = t272;

    // 0x140f91e79: mov rcx, rax
    rcx = v9231;

    // 0x140f91e86: add rax, rcx
    rax = t273;

    // 0x140f91e89: imul rdx, r13
    rdx = t274;

    // 0x140f91e8d: add rax, rdx
    rax = t275;

    // 0x140f91e97: mov al, byte ptr [rbp - 0xb8]
    rax = t276;

    // 0x140f91e9d: or al, byte ptr [rbp - 1]
    rax = t276;

    // 0x140f91ea3: and eax, dword ptr [rbp - 0x48]
    rax = t277;

    // 0x140f91ea6: and eax, 1
    rax = t278;

    // 0x140f91ea9: or rax, r13
    rax = t279;

    // 0x140f91eac: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7987;

    // 0x140f91eb3: sub rbx, rcx
    rbx = t280;

    // 0x140f91eb6: imul rax, rbx
    rax = t281;

    // 0x140f91eba: add rax, rcx
    rax = t282;

    // 0x140f91ed1: mov r10, qword ptr [rbp - 0x110]
    r10 = v7025;

    // 0x140f91edc: add rax, rcx
    rax = v9308;

    // 0x140f91ef3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2805;

    // 0x140f91efa: mov rcx, rsi
    rcx = v9385;

    // 0x140f91f25: add rcx, rdx
    rcx = v9417;

    // 0x140f91f44: mov rdx, rsi
    rdx = v9385;

    // 0x140f91f47: mov r9, qword ptr [rbp - 0x80]
    r9 = v2972;

    // 0x140f91f5b: add rcx, rax
    rcx = v9476;

    // 0x140f91f65: mov rsi, rdi
    rsi = v9027;

    // 0x140f91f68: mov rax, rdi
    rax = v9027;

    // 0x140f91f75: imul rsi, rcx
    rsi = t283;

    // 0x140f91f83: add rcx, rsi
    rcx = t284;

    // 0x140f91f86: imul rcx, r12
    rcx = v9515;

    // 0x140f91f8a: sub rsi, rcx
    rsi = t285;

    // 0x140f91f97: add rdx, rsi
    rdx = t286;

    // 0x140f91f9a: mov r8, rsi
    r8 = v9527;

    // 0x140f91f9d: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t287;

    // 0x140f91faf: imul rax, rsi
    rax = t288;

    // 0x140f91fb3: sub r8, rdx
    r8 = t289;

    // 0x140f91fb6: add rsi, r8
    rsi = t290;

    // 0x140f91fb9: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9565;

    // 0x140f91fbe: sub r8, rsi
    r8 = t291;

    // 0x140f91fcb: add rdi, r8
    rdi = t292;

    // 0x140f91fd2: add rax, r9
    rax = t293;

    // 0x140f91fd5: add rax, rcx
    rax = t294;

    // 0x140f91fd8: add rax, rdx
    rax = t295;

    // 0x140f91fdb: add rax, rsi
    rax = t296;

    // 0x140f91fde: add rax, rdi
    rax = v9623;

    // 0x140f91feb: add rcx, rax
    rcx = t297;

    // 0x140f91fee: add rcx, r14
    rcx = t298;

    // 0x140f91ff1: mov r12, r11
    r12 = v8598;

    // 0x140f91ffb: pop rbp
    rbp = v2057;

    // 0x14042efa3: mov rsp, r12
    rsp = v9657;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8613;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8626;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7898;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8650;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8665;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8867;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9008;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9077;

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
    rbx = v9164;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9255;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9322;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042efb3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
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
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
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
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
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
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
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
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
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
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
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
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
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

    // 0x1403dfff8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414db3b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414db3c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f90a54: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f90a62: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x140f90a6d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe1;
    *(uint8_t*)0x7fff001fed46 = 0xc1;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0x68;
    *(uint8_t*)0x7fff001fed43 = 0xa7;
    *(uint8_t*)0x7fff001fed42 = 0x7b;
    *(uint8_t*)0x7fff001fed41 = 0xa5;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140f90a79: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t383;
    *(uint8_t*)0x7fff001fedd6 = t384;
    *(uint8_t*)0x7fff001fedd5 = t385;
    *(uint8_t*)0x7fff001fedd4 = t386;
    *(uint8_t*)0x7fff001fedd3 = t387;
    *(uint8_t*)0x7fff001fedd2 = t388;
    *(uint8_t*)0x7fff001fedd1 = t389;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140f90a82: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t390;
    *(uint8_t*)0x7fff001fed66 = t391;
    *(uint8_t*)0x7fff001fed65 = t392;
    *(uint8_t*)0x7fff001fed64 = t393;
    *(uint8_t*)0x7fff001fed63 = t394;
    *(uint8_t*)0x7fff001fed62 = t395;
    *(uint8_t*)0x7fff001fed61 = t396;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x140f90ab0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x866e8a6bac91ae85;

    // 0x140f90ac3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x866e8a6bac91ae86;

    // 0x140f90aff: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t397;
    *(uint8_t*)0x7fff001fed6e = t398;
    *(uint8_t*)0x7fff001fed6d = t399;
    *(uint8_t*)0x7fff001fed6c = t400;
    *(uint8_t*)0x7fff001fed6b = t401;
    *(uint8_t*)0x7fff001fed6a = t402;
    *(uint8_t*)0x7fff001fed69 = t403;
    *(uint64_t*)0x7fff001fed68 = v2946;

    // 0x140f90b0d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t404;
    *(uint8_t*)0x7fff001fedbe = t405;
    *(uint8_t*)0x7fff001fedbd = t406;
    *(uint8_t*)0x7fff001fedbc = t407;
    *(uint8_t*)0x7fff001fedbb = t408;
    *(uint8_t*)0x7fff001fedba = t409;
    *(uint8_t*)0x7fff001fedb9 = t410;
    *(uint64_t*)0x7fff001fedb8 = v2959;

    // 0x140f90b1f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t411;
    *(uint8_t*)0x7fff001fed5e = t412;
    *(uint8_t*)0x7fff001fed5d = t413;
    *(uint8_t*)0x7fff001fed5c = t414;
    *(uint8_t*)0x7fff001fed5b = t415;
    *(uint8_t*)0x7fff001fed5a = t416;
    *(uint8_t*)0x7fff001fed59 = t417;
    *(uint64_t*)0x7fff001fed58 = v2974;

    // 0x140f90b2d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2987;

    // 0x140f90b3b: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t418;
    *(uint8_t*)0x7fff001fec8e = t419;
    *(uint8_t*)0x7fff001fec8d = t420;
    *(uint8_t*)0x7fff001fec8c = t421;
    *(uint8_t*)0x7fff001fec8b = t422;
    *(uint8_t*)0x7fff001fec8a = t423;
    *(uint8_t*)0x7fff001fec89 = t424;
    *(uint64_t*)0x7fff001fec88 = v3002;

    // 0x140f90b49: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t425;
    *(uint8_t*)0x7fff001fec96 = t426;
    *(uint8_t*)0x7fff001fec95 = t427;
    *(uint8_t*)0x7fff001fec94 = t428;
    *(uint8_t*)0x7fff001fec93 = t429;
    *(uint8_t*)0x7fff001fec92 = t430;
    *(uint8_t*)0x7fff001fec91 = t431;
    *(uint64_t*)0x7fff001fec90 = v3015;

    // 0x140f90b57: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t432;
    *(uint8_t*)0x7fff001fed4e = t433;
    *(uint8_t*)0x7fff001fed4d = t434;
    *(uint8_t*)0x7fff001fed4c = t435;
    *(uint8_t*)0x7fff001fed4b = t436;
    *(uint8_t*)0x7fff001fed4a = t437;
    *(uint8_t*)0x7fff001fed49 = t438;
    *(uint64_t*)0x7fff001fed48 = v3028;

    // 0x140f90b65: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t439;
    *(uint8_t*)0x7fff001fed56 = t440;
    *(uint8_t*)0x7fff001fed55 = t441;
    *(uint8_t*)0x7fff001fed54 = t442;
    *(uint8_t*)0x7fff001fed53 = t443;
    *(uint8_t*)0x7fff001fed52 = t444;
    *(uint8_t*)0x7fff001fed51 = t445;
    *(uint64_t*)0x7fff001fed50 = v3041;

    // 0x140f90b76: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t418;
    *(uint8_t*)0x7fff001fec86 = t419;
    *(uint8_t*)0x7fff001fec85 = t420;
    *(uint8_t*)0x7fff001fec84 = t421;
    *(uint8_t*)0x7fff001fec83 = t422;
    *(uint8_t*)0x7fff001fec82 = t423;
    *(uint8_t*)0x7fff001fec81 = t424;
    *(uint64_t*)0x7fff001fec80 = v3002;

    // 0x140f90bae: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fec87 = t397;
    *(uint8_t*)0x7fff001fec86 = t398;
    *(uint8_t*)0x7fff001fec85 = t399;
    *(uint8_t*)0x7fff001fec84 = t400;
    *(uint8_t*)0x7fff001fec83 = t401;
    *(uint8_t*)0x7fff001fec82 = t402;
    *(uint8_t*)0x7fff001fec81 = t403;
    *(uint64_t*)0x7fff001fec80 = v2946;

    // 0x140f90be6: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fec80 = v2922;

    // 0x140f90bea: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v2922;

    // 0x140f90c25: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fec87 = t404;
    *(uint8_t*)0x7fff001fec86 = t405;
    *(uint8_t*)0x7fff001fec85 = t406;
    *(uint8_t*)0x7fff001fec84 = t407;
    *(uint8_t*)0x7fff001fec83 = t408;
    *(uint8_t*)0x7fff001fec82 = t409;
    *(uint8_t*)0x7fff001fec81 = t410;
    *(uint64_t*)0x7fff001fec80 = v2959;

    // 0x140f90c5d: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fec87 = t432;
    *(uint8_t*)0x7fff001fec86 = t433;
    *(uint8_t*)0x7fff001fec85 = t434;
    *(uint8_t*)0x7fff001fec84 = t435;
    *(uint8_t*)0x7fff001fec83 = t436;
    *(uint8_t*)0x7fff001fec82 = t437;
    *(uint8_t*)0x7fff001fec81 = t438;
    *(uint64_t*)0x7fff001fec80 = v3028;

    // 0x140f90c98: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fec87 = t425;
    *(uint8_t*)0x7fff001fec86 = t426;
    *(uint8_t*)0x7fff001fec85 = t427;
    *(uint8_t*)0x7fff001fec84 = t428;
    *(uint8_t*)0x7fff001fec83 = t429;
    *(uint8_t*)0x7fff001fec82 = t430;
    *(uint8_t*)0x7fff001fec81 = t431;
    *(uint64_t*)0x7fff001fec80 = v3015;

    // 0x140f90cea: mov qword ptr [rdx + rdi], rcx
    *(uint64_t*)0x7fff001fec80 = v3401;

    // 0x140f90cee: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x90;
    *(uint8_t*)0x7fff001fed7e = 0xc1;
    *(uint8_t*)0x7fff001fed7d = 0x75;
    *(uint8_t*)0x7fff001fed7c = 0x72;
    *(uint8_t*)0x7fff001fed7b = 0xb9;
    *(uint8_t*)0x7fff001fed7a = 0xbf;
    *(uint8_t*)0x7fff001fed79 = 0xd;
    *(uint64_t*)0x7fff001fed78 = v3452;

    // 0x140f90cfe: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0x80;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xe0;
    *(uint8_t*)0x7fff001fec99 = 0x10;
    *(uint64_t*)0x7fff001fec98 = v3484;

    // 0x140f90d2d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3359;

    // 0x140f90d3b: cmp r15, r8
    *(bytes<0>*)<sym> = 0x22fe95061d88f2d7;

    // 0x140f90d3e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140f90d4f: cmp r15, r8
    *(bytes<0>*)<sym> = 0x22fe95061d88f2d8;

    // 0x140f90d56: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2972;

    // 0x140f90d60: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3597;

    // 0x140f90d74: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3582;

    // 0x140f90d7e: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3671;

    // 0x140f90db3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fec87 = 0x7c;
    *(uint8_t*)0x7fff001fec86 = 0xe7;
    *(uint8_t*)0x7fff001fec85 = 0xe9;
    *(uint8_t*)0x7fff001fec84 = 0x81;
    *(uint8_t*)0x7fff001fec83 = 0x7a;
    *(uint8_t*)0x7fff001fec82 = 0xc;
    *(uint8_t*)0x7fff001fec81 = 0xe9;
    *(uint64_t*)0x7fff001fec80 = v3721;

    // 0x140f90e3f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3892;

    // 0x140f90edb: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t446;
    *(uint8_t*)0x7fff001fedf6 = t447;
    *(uint8_t*)0x7fff001fedf5 = t448;
    *(uint8_t*)0x7fff001fedf4 = t449;
    *(uint8_t*)0x7fff001fedf3 = t450;
    *(uint8_t*)0x7fff001fedf2 = t451;
    *(uint8_t*)0x7fff001fedf1 = t452;
    *(uint64_t*)0x7fff001fedf0 = v4000;

    // 0x140f90f2d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x140f90f3e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x7c;
    *(uint8_t*)0x7fff001feca6 = 0xe7;
    *(uint8_t*)0x7fff001feca5 = 0xe9;
    *(uint8_t*)0x7fff001feca4 = 0x81;
    *(uint8_t*)0x7fff001feca3 = 0x7a;
    *(uint8_t*)0x7fff001feca2 = 0xc;
    *(uint8_t*)0x7fff001feca1 = 0xe9;
    *(uint64_t*)0x7fff001feca0 = v4193;

    // 0x140f90f4d: and ecx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x140f90f52: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t455;
    *(uint8_t*)0x7fff001fedc6 = t456;
    *(uint8_t*)0x7fff001fedc5 = t457;
    *(uint8_t*)0x7fff001fedc4 = t458;
    *(uint8_t*)0x7fff001fedc3 = t459;
    *(uint8_t*)0x7fff001fedc2 = t460;
    *(uint8_t*)0x7fff001fedc1 = t461;
    *(uint64_t*)0x7fff001fedc0 = v4211;

    // 0x140f90f8e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4276;

    // 0x140f90fb2: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v2844;

    // 0x140f9100b: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xc3;
    *(uint8_t*)0x7fff001fecb6 = 0xe4;
    *(uint8_t*)0x7fff001fecb5 = 0x49;
    *(uint8_t*)0x7fff001fecb4 = 0x4c;
    *(uint8_t*)0x7fff001fecb3 = 0xaf;
    *(uint8_t*)0x7fff001fecb2 = 0xa7;
    *(uint8_t*)0x7fff001fecb1 = 0xfe;
    *(uint64_t*)0x7fff001fecb0 = v4409;

    // 0x140f9101c: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t462;
    *(uint8_t*)0x7fff001fecbe = t463;
    *(uint8_t*)0x7fff001fecbd = t464;
    *(uint8_t*)0x7fff001fecbc = t465;
    *(uint8_t*)0x7fff001fecbb = t466;
    *(uint8_t*)0x7fff001fecba = t467;
    *(uint8_t*)0x7fff001fecb9 = t468;
    *(uint64_t*)0x7fff001fecb8 = v4429;

    // 0x140f91034: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t469;
    *(uint8_t*)0x7fff001fecae = t470;
    *(uint8_t*)0x7fff001fecad = t471;
    *(uint8_t*)0x7fff001fecac = t472;
    *(uint8_t*)0x7fff001fecab = t473;
    *(uint8_t*)0x7fff001fecaa = t474;
    *(uint8_t*)0x7fff001feca9 = t475;
    *(uint64_t*)0x7fff001feca8 = v4458;

    // 0x140f9103e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t476;
    *(uint8_t*)0x7fff001fecc6 = t477;
    *(uint8_t*)0x7fff001fecc5 = t478;
    *(uint8_t*)0x7fff001fecc4 = t479;
    *(uint8_t*)0x7fff001fecc3 = t480;
    *(uint8_t*)0x7fff001fecc2 = t481;
    *(uint8_t*)0x7fff001fecc1 = t482;
    *(uint64_t*)0x7fff001fecc0 = v4473;

    // 0x140f91048: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t483;
    *(uint8_t*)0x7fff001fecce = t484;
    *(uint8_t*)0x7fff001feccd = t485;
    *(uint8_t*)0x7fff001feccc = t486;
    *(uint8_t*)0x7fff001feccb = t487;
    *(uint8_t*)0x7fff001fecca = t488;
    *(uint8_t*)0x7fff001fecc9 = t489;
    *(uint64_t*)0x7fff001fecc8 = v4492;

    // 0x140f91052: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t490;
    *(uint8_t*)0x7fff001fecd6 = t491;
    *(uint8_t*)0x7fff001fecd5 = t492;
    *(uint8_t*)0x7fff001fecd4 = t493;
    *(uint8_t*)0x7fff001fecd3 = t494;
    *(uint8_t*)0x7fff001fecd2 = t495;
    *(uint8_t*)0x7fff001fecd1 = t496;
    *(uint64_t*)0x7fff001fecd0 = v4511;

    // 0x140f9106d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x362629f8753aca0;

    // 0x140f9109e: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4607;

    // 0x140f91116: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4555;

    // 0x140f91121: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4774;

    // 0x140f9119a: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xa5;
    *(uint8_t*)0x7fff001fece6 = 0x6c;
    *(uint8_t*)0x7fff001fece5 = 0x83;
    *(uint8_t*)0x7fff001fece4 = 0x7c;
    *(uint8_t*)0x7fff001fece3 = 0x42;
    *(uint8_t*)0x7fff001fece2 = 0x26;
    *(uint8_t*)0x7fff001fece1 = 0xcc;
    *(uint64_t*)0x7fff001fece0 = v4918;

    // 0x140f911ab: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xb9;
    *(uint8_t*)0x7fff001fedde = 0xca;
    *(uint8_t*)0x7fff001feddd = 0xca;
    *(uint8_t*)0x7fff001feddc = 0x9f;
    *(uint8_t*)0x7fff001feddb = 0xda;
    *(uint8_t*)0x7fff001fedda = 0x65;
    *(uint8_t*)0x7fff001fedd9 = 0x88;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x140f9120b: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v5039;

    // 0x140f9121f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5072;

    // 0x140f91271: mov dword ptr [rbp - 0xa8], ebx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140f91284: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f9128a: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x140f912de: cmp qword ptr [rbp - 0x98], r12
    *(bytes<0>*)<sym> = v5039;

    // 0x140f912e8: cmp r11, r12
    *(bytes<0>*)<sym> = v5096;

    // 0x140f91305: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f91313: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f91327: cmp r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0xcfd47;

    // 0x140f91340: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5527;

    // 0x140f91377: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xfe;
    *(uint8_t*)0x7fff001fed8e = 0x35;
    *(uint8_t*)0x7fff001fed8d = 0x73;
    *(uint8_t*)0x7fff001fed8c = 0x3f;
    *(uint8_t*)0x7fff001fed8b = 0x51;
    *(uint8_t*)0x7fff001fed8a = 0xdf;
    *(uint8_t*)0x7fff001fed89 = 0x71;
    *(uint64_t*)0x7fff001fed88 = v5586;

    // 0x140f913d4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xfe;
    *(uint8_t*)0x7fff001fecf6 = 0x35;
    *(uint8_t*)0x7fff001fecf5 = 0x73;
    *(uint8_t*)0x7fff001fecf4 = 0x3f;
    *(uint8_t*)0x7fff001fecf3 = 0x51;
    *(uint8_t*)0x7fff001fecf2 = 0xdf;
    *(uint8_t*)0x7fff001fecf1 = 0x71;
    *(uint64_t*)0x7fff001fecf0 = v5694;

    // 0x140f91486: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x47;
    *(uint8_t*)0x7fff001fed0e = 0xe0;
    *(uint8_t*)0x7fff001fed0d = 0x95;
    *(uint8_t*)0x7fff001fed0c = 0xb1;
    *(uint8_t*)0x7fff001fed0b = 0x6e;
    *(uint8_t*)0x7fff001fed0a = 0x5f;
    *(uint8_t*)0x7fff001fed09 = 0xeb;
    *(uint64_t*)0x7fff001fed08 = v5894;

    // 0x140f914a4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x6b;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0x3e;
    *(uint8_t*)0x7fff001fed04 = 0xef;
    *(uint8_t*)0x7fff001fed03 = 0x57;
    *(uint8_t*)0x7fff001fed02 = 0xe2;
    *(uint8_t*)0x7fff001fed01 = 0xe;
    *(uint64_t*)0x7fff001fed00 = v5934;

    // 0x140f914ce: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5979;

    // 0x140f914ec: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5854;

    // 0x140f91527: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xf6;
    *(uint8_t*)0x7fff001fed16 = 0xc4;
    *(uint8_t*)0x7fff001fed15 = 0x46;
    *(uint8_t*)0x7fff001fed14 = 0x10;
    *(uint8_t*)0x7fff001fed13 = 0xec;
    *(uint8_t*)0x7fff001fed12 = 0x9e;
    *(uint8_t*)0x7fff001fed11 = 0x64;
    *(uint64_t*)0x7fff001fed10 = v6092;

    // 0x140f9155f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6156;

    // 0x140f9156d: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x7;
    *(uint8_t*)0x7fff001fed9e = 0x8;
    *(uint8_t*)0x7fff001fed9d = 0x4f;
    *(uint8_t*)0x7fff001fed9c = 0xc4;
    *(uint8_t*)0x7fff001fed9b = 0xd8;
    *(uint8_t*)0x7fff001fed9a = 0x42;
    *(uint8_t*)0x7fff001fed99 = 0xab;
    *(uint64_t*)0x7fff001fed98 = v6185;

    // 0x140f91692: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6525;

    // 0x140f916a5: and ecx, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x140f916ab: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v6554;

    // 0x140f917cd: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6892;

    // 0x140f9181b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f8a9a897fe64d6b;

    // 0x140f91830: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6999;

    // 0x140f91874: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x74;
    *(uint8_t*)0x7fff001fecfe = 0x5a;
    *(uint8_t*)0x7fff001fecfd = 0xbb;
    *(uint8_t*)0x7fff001fecfc = 0x3d;
    *(uint8_t*)0x7fff001fecfb = 0xc1;
    *(uint8_t*)0x7fff001fecfa = 0x1b;
    *(uint8_t*)0x7fff001fecf9 = 0x77;
    *(uint64_t*)0x7fff001fecf8 = v7076;

    // 0x140f918b5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t505;
    *(uint8_t*)0x7fff001fed2e = t506;
    *(uint8_t*)0x7fff001fed2d = t507;
    *(uint8_t*)0x7fff001fed2c = t508;
    *(uint8_t*)0x7fff001fed2b = t509;
    *(uint8_t*)0x7fff001fed2a = t510;
    *(uint8_t*)0x7fff001fed29 = t511;
    *(uint64_t*)0x7fff001fed28 = v7168;

    // 0x140f918e1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t512;
    *(uint8_t*)0x7fff001fed1e = t513;
    *(uint8_t*)0x7fff001fed1d = t514;
    *(uint8_t*)0x7fff001fed1c = t515;
    *(uint8_t*)0x7fff001fed1b = t459;
    *(uint8_t*)0x7fff001fed1a = t460;
    *(uint8_t*)0x7fff001fed19 = t461;
    *(uint64_t*)0x7fff001fed18 = v7229;

    // 0x140f918f9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t516;
    *(uint8_t*)0x7fff001fedee = t517;
    *(uint8_t*)0x7fff001feded = t518;
    *(uint8_t*)0x7fff001fedec = t519;
    *(uint8_t*)0x7fff001fedeb = t520;
    *(uint8_t*)0x7fff001fedea = t521;
    *(uint8_t*)0x7fff001fede9 = t522;
    *(uint64_t*)0x7fff001fede8 = v7249;

    // 0x140f91971: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7025;

    // 0x140f9197b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t523;
    *(uint8_t*)0x7fff001fed3e = t524;
    *(uint8_t*)0x7fff001fed3d = t525;
    *(uint8_t*)0x7fff001fed3c = t526;
    *(uint8_t*)0x7fff001fed3b = t527;
    *(uint8_t*)0x7fff001fed3a = t528;
    *(uint8_t*)0x7fff001fed39 = t529;
    *(uint64_t*)0x7fff001fed38 = v7461;

    // 0x140f91989: mov eax, edi
    *(bytes<0>*)<sym> = t530;

    // 0x140f9198b: and eax, 0xf1970c9e
    *(bytes<0>*)<sym> = t531;

    // 0x140f919c4: and edi, 0xa11e565
    *(bytes<0>*)<sym> = t532;

    // 0x140f919ca: cmp rdx, rsi
    *(bytes<0>*)<sym> = t533;

    // 0x140f919cd: adc eax, 0
    *(bytes<0>*)<sym> = t534;

    // 0x140f919d3: cmp rdx, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x140f919d6: sbb eax, edi
    *(bytes<0>*)<sym> = t536;

    // 0x140f919d8: add eax, 0x508f2b2
    *(bytes<0>*)<sym> = t537;

    // 0x140f91a18: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7701;

    // 0x140f91a26: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t538;
    *(uint8_t*)0x7fff001fed36 = t539;
    *(uint8_t*)0x7fff001fed35 = t540;
    *(uint8_t*)0x7fff001fed34 = t541;
    *(uint8_t*)0x7fff001fed33 = t542;
    *(uint8_t*)0x7fff001fed32 = t543;
    *(uint8_t*)0x7fff001fed31 = t544;
    *(uint64_t*)0x7fff001fed30 = v7721;

    // 0x140f91a30: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t545;
    *(uint8_t*)0x7fff001fed66 = t546;
    *(uint8_t*)0x7fff001fed65 = t547;
    *(uint8_t*)0x7fff001fed64 = t548;
    *(uint8_t*)0x7fff001fed63 = t549;
    *(uint8_t*)0x7fff001fed62 = t550;
    *(uint8_t*)0x7fff001fed61 = t551;
    *(uint64_t*)0x7fff001fed60 = v7743;

    // 0x140f91a85: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7836;

    // 0x140f91a9c: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t552;
    *(uint8_t*)0x7fff001fed86 = t553;
    *(uint8_t*)0x7fff001fed85 = t554;
    *(uint8_t*)0x7fff001fed84 = t555;
    *(uint8_t*)0x7fff001fed83 = t556;
    *(uint8_t*)0x7fff001fed82 = t557;
    *(uint8_t*)0x7fff001fed81 = t558;
    *(uint64_t*)0x7fff001fed80 = v7876;

    // 0x140f91acb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t559;
    *(uint8_t*)0x7fff001fed6e = t560;
    *(uint8_t*)0x7fff001fed6d = t561;
    *(uint8_t*)0x7fff001fed6c = t562;
    *(uint8_t*)0x7fff001fed6b = t563;
    *(uint8_t*)0x7fff001fed6a = t564;
    *(uint8_t*)0x7fff001fed69 = t565;
    *(uint64_t*)0x7fff001fed68 = v7929;

    // 0x140f91ae5: mov ecx, esi
    *(bytes<0>*)<sym> = t566;

    // 0x140f91b05: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x7c;
    *(uint8_t*)0x7fff001fed76 = 0xe7;
    *(uint8_t*)0x7fff001fed75 = 0xe9;
    *(uint8_t*)0x7fff001fed74 = 0x81;
    *(uint8_t*)0x7fff001fed73 = 0x7a;
    *(uint8_t*)0x7fff001fed72 = 0xc;
    *(uint8_t*)0x7fff001fed71 = 0xe9;
    *(uint64_t*)0x7fff001fed70 = v7987;

    // 0x140f91b32: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t567;
    *(uint8_t*)0x7fff001fed96 = t568;
    *(uint8_t*)0x7fff001fed95 = t569;
    *(uint8_t*)0x7fff001fed94 = t570;
    *(uint8_t*)0x7fff001fed93 = t571;
    *(uint8_t*)0x7fff001fed92 = t572;
    *(uint8_t*)0x7fff001fed91 = t573;
    *(uint64_t*)0x7fff001fed90 = v8059;

    // 0x140f91b65: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t574;
    *(uint8_t*)0x7fff001fedbe = t575;
    *(uint8_t*)0x7fff001fedbd = t576;
    *(uint8_t*)0x7fff001fedbc = t577;
    *(uint8_t*)0x7fff001fedbb = t578;
    *(uint8_t*)0x7fff001fedba = t579;
    *(uint8_t*)0x7fff001fedb9 = t580;
    *(uint64_t*)0x7fff001fedb8 = v8142;

    // 0x140f91ba1: or eax, r10d
    *(bytes<0>*)<sym> = t581;

    // 0x140f91ba4: lea r8d, [rsi + r10]
    *(bytes<0>*)<sym> = t582;

    // 0x140f91bae: sub r8d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x140f91bbb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t584;
    *(uint8_t*)0x7fff001fed5e = t585;
    *(uint8_t*)0x7fff001fed5d = t586;
    *(uint8_t*)0x7fff001fed5c = t587;
    *(uint8_t*)0x7fff001fed5b = t588;
    *(uint8_t*)0x7fff001fed5a = t589;
    *(uint8_t*)0x7fff001fed59 = t590;
    *(uint64_t*)0x7fff001fed58 = v8254;

    // 0x140f91bc7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t591;
    *(uint8_t*)0x7fff001feda6 = t592;
    *(uint8_t*)0x7fff001feda5 = t593;
    *(uint8_t*)0x7fff001feda4 = t594;
    *(uint8_t*)0x7fff001feda3 = t595;
    *(uint8_t*)0x7fff001feda2 = t596;
    *(uint8_t*)0x7fff001feda1 = t597;
    *(uint64_t*)0x7fff001feda0 = v8273;

    // 0x140f91bd1: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t598;
    *(uint8_t*)0x7fff001fede6 = t599;
    *(uint8_t*)0x7fff001fede5 = t600;
    *(uint8_t*)0x7fff001fede4 = t601;
    *(uint8_t*)0x7fff001fede3 = t602;
    *(uint8_t*)0x7fff001fede2 = t603;
    *(uint8_t*)0x7fff001fede1 = t604;
    *(uint64_t*)0x7fff001fede0 = v8288;

    // 0x140f91bd5: mov esi, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x140f91bdd: and esi, eax
    *(bytes<0>*)<sym> = t606;

    // 0x140f91bdf: and ecx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x140f91be1: and r8d, eax
    *(bytes<0>*)<sym> = t608;

    // 0x140f91beb: mov edi, r12d
    *(bytes<0>*)<sym> = t609;

    // 0x140f91bee: and edi, eax
    *(bytes<0>*)<sym> = t610;

    // 0x140f91bfd: lea eax, [r14 + r12]
    *(bytes<0>*)<sym> = t611;

    // 0x140f91c01: or r12d, r14d
    *(bytes<0>*)<sym> = t612;

    // 0x140f91c06: cmp esi, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140f91c0e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x140f91c15: add eax, edx
    *(bytes<0>*)<sym> = t615;

    // 0x140f91c19: and ecx, r9d
    *(bytes<0>*)<sym> = t616;

    // 0x140f91c1c: sub eax, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x140f91c1f: sub eax, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x140f91c22: and r9d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x140f91c37: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x7;
    *(uint8_t*)0x7fff001fee21 = 0xce;
    *(uint64_t*)0x7fff001fee20 = v8480;

    // 0x140f91c3d: or esi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x140f91c42: cmp edi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x140f91c5f: mov qword ptr [rdi + rbx], r11
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v8529;

    // 0x140f91c63: add r14d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x140f91c68: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t623;

    // 0x140f91c73: and edi, edx
    *(bytes<0>*)<sym> = t624;

    // 0x140f91c75: or edi, eax
    *(bytes<0>*)<sym> = t625;

    // 0x140f91c79: cmp r9d, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x140f91c8a: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t627;
    *(uint8_t*)0x7fff001fee46 = t628;
    *(uint8_t*)0x7fff001fee45 = t629;
    *(uint8_t*)0x7fff001fee44 = t630;
    *(uint8_t*)0x7fff001fee43 = t631;
    *(uint8_t*)0x7fff001fee42 = t632;
    *(uint8_t*)0x7fff001fee41 = t633;
    *(uint64_t*)0x7fff001fee40 = v8600;

    // 0x140f91c94: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t634;
    *(uint8_t*)0x7fff001fee4e = t635;
    *(uint8_t*)0x7fff001fee4d = t636;
    *(uint8_t*)0x7fff001fee4c = t637;
    *(uint8_t*)0x7fff001fee4b = t638;
    *(uint8_t*)0x7fff001fee4a = t639;
    *(uint8_t*)0x7fff001fee49 = t640;
    *(uint64_t*)0x7fff001fee48 = v8613;

    // 0x140f91c9f: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t641;
    *(uint8_t*)0x7fff001fee76 = t642;
    *(uint8_t*)0x7fff001fee75 = t643;
    *(uint8_t*)0x7fff001fee74 = t644;
    *(uint8_t*)0x7fff001fee73 = t645;
    *(uint8_t*)0x7fff001fee72 = t646;
    *(uint8_t*)0x7fff001fee71 = t647;
    *(uint64_t*)0x7fff001fee70 = v8626;

    // 0x140f91ca3: mov qword ptr [r11 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t648;
    *(uint8_t*)0x7fff001fee8e = t649;
    *(uint8_t*)0x7fff001fee8d = t650;
    *(uint8_t*)0x7fff001fee8c = t651;
    *(uint8_t*)0x7fff001fee8b = t652;
    *(uint8_t*)0x7fff001fee8a = t653;
    *(uint8_t*)0x7fff001fee89 = t654;
    *(uint64_t*)0x7fff001fee88 = v7898;

    // 0x140f91cae: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t655;
    *(uint8_t*)0x7fff001fee96 = t656;
    *(uint8_t*)0x7fff001fee95 = t657;
    *(uint8_t*)0x7fff001fee94 = t658;
    *(uint8_t*)0x7fff001fee93 = t659;
    *(uint8_t*)0x7fff001fee92 = t660;
    *(uint8_t*)0x7fff001fee91 = t661;
    *(uint64_t*)0x7fff001fee90 = v8650;

    // 0x140f91cb9: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t662;
    *(uint8_t*)0x7fff001feece = t663;
    *(uint8_t*)0x7fff001feecd = t664;
    *(uint8_t*)0x7fff001feecc = t665;
    *(uint8_t*)0x7fff001feecb = t666;
    *(uint8_t*)0x7fff001feeca = t667;
    *(uint8_t*)0x7fff001feec9 = t668;
    *(uint64_t*)0x7fff001feec8 = v8665;

    // 0x140f91cc0: add r12d, r13d
    *(bytes<0>*)<sym> = t669;

    // 0x140f91cc3: neg r12d
    *(bytes<0>*)<sym> = t670;

    // 0x140f91cc8: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t671;

    // 0x140f91cd2: and ecx, r13d
    *(bytes<0>*)<sym> = t672;

    // 0x140f91cd5: or ecx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x140f91cd7: add ecx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x140f91cdd: add edx, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x140f91ce0: add edx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x140f91ce2: sub edx, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x140f91d4e: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t678;
    *(uint8_t*)0x7fff001fef2e = t679;
    *(uint8_t*)0x7fff001fef2d = t680;
    *(uint8_t*)0x7fff001fef2c = t681;
    *(uint8_t*)0x7fff001fef2b = t682;
    *(uint8_t*)0x7fff001fef2a = t683;
    *(uint8_t*)0x7fff001fef29 = t684;
    *(uint64_t*)0x7fff001fef28 = v8867;

    // 0x140f91dcf: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t685;
    *(uint8_t*)0x7fff001fef36 = t686;
    *(uint8_t*)0x7fff001fef35 = t687;
    *(uint8_t*)0x7fff001fef34 = t688;
    *(uint8_t*)0x7fff001fef33 = t689;
    *(uint8_t*)0x7fff001fef32 = t690;
    *(uint8_t*)0x7fff001fef31 = t691;
    *(uint64_t*)0x7fff001fef30 = v9008;

    // 0x140f91e05: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t692;
    *(uint8_t*)0x7fff001fef46 = t693;
    *(uint8_t*)0x7fff001fef45 = t694;
    *(uint8_t*)0x7fff001fef44 = t695;
    *(uint8_t*)0x7fff001fef43 = t696;
    *(uint8_t*)0x7fff001fef42 = t697;
    *(uint8_t*)0x7fff001fef41 = t698;
    *(uint64_t*)0x7fff001fef40 = v9077;

    // 0x140f91e46: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t699;
    *(uint8_t*)0x7fff001fef96 = t700;
    *(uint8_t*)0x7fff001fef95 = t701;
    *(uint8_t*)0x7fff001fef94 = t702;
    *(uint8_t*)0x7fff001fef93 = t703;
    *(uint8_t*)0x7fff001fef92 = t704;
    *(uint8_t*)0x7fff001fef91 = t705;
    *(uint64_t*)0x7fff001fef90 = v9164;

    // 0x140f91e90: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t706;
    *(uint8_t*)0x7fff001fef9e = t707;
    *(uint8_t*)0x7fff001fef9d = t708;
    *(uint8_t*)0x7fff001fef9c = t709;
    *(uint8_t*)0x7fff001fef9b = t710;
    *(uint8_t*)0x7fff001fef9a = t711;
    *(uint8_t*)0x7fff001fef99 = t712;
    *(uint64_t*)0x7fff001fef98 = v9255;

    // 0x140f91ea3: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t713;

    // 0x140f91ea6: and eax, 1
    *(bytes<0>*)<sym> = t714;

    // 0x140f91ebd: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t715;
    *(uint8_t*)0x7fff001fefb6 = t716;
    *(uint8_t*)0x7fff001fefb5 = t717;
    *(uint8_t*)0x7fff001fefb4 = t718;
    *(uint8_t*)0x7fff001fefb3 = t719;
    *(uint8_t*)0x7fff001fefb2 = t720;
    *(uint8_t*)0x7fff001fefb1 = t721;
    *(uint64_t*)0x7fff001fefb0 = v9322;

    // 0x140f91edf: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x7c;
    *(uint8_t*)0x7fff001fefde = 0xe7;
    *(uint8_t*)0x7fff001fefdd = 0xe9;
    *(uint8_t*)0x7fff001fefdc = 0x81;
    *(uint8_t*)0x7fff001fefdb = 0x7a;
    *(uint8_t*)0x7fff001fefda = 0xc;
    *(uint8_t*)0x7fff001fefd9 = 0xe9;
    *(uint64_t*)0x7fff001fefd8 = v9357;

    // 0x140f91f28: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x7c;
    *(uint8_t*)0x7fff001fefe6 = 0xd7;
    *(uint8_t*)0x7fff001fefe5 = 0xfd;
    *(uint8_t*)0x7fff001fefe4 = 0x81;
    *(uint8_t*)0x7fff001fefe3 = 0x7e;
    *(uint8_t*)0x7fff001fefe2 = 0x4;
    *(uint8_t*)0x7fff001fefe1 = 0x7a;
    *(uint64_t*)0x7fff001fefe0 = v9429;

    // 0x140f91f5e: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x4f;
    *(uint64_t*)0x7fff001fefe8 = v9484;

    // 0x14042efa6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xef;
    *(uint64_t*)0x7fff001fee38 = 0x14042efab;

    // 0x14042efb3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xef;
    *(uint64_t*)0x7fff001feff8 = 0x14042efb7;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t722;
    *(uint8_t*)0xfe35733f51df717f = t722;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t723;
    *(uint8_t*)0xfe35733f51df717f = t723;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t724;
    *(uint8_t*)0xfe35733f51df717f = t724;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t725;
    *(uint8_t*)0xfe35733f51df717f = t725;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t726;
    *(uint8_t*)0xfe35733f51df717f = t726;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t727;
    *(uint8_t*)0xfe35733f51df717f = t727;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t728;
    *(uint8_t*)0xfe35733f51df717f = t728;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t729;
    *(uint8_t*)0xfe35733f51df717f = t729;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t730;
    *(uint8_t*)0xfe35733f51df717f = t730;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t731;
    *(uint8_t*)0xfe35733f51df717f = t731;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t732;
    *(uint8_t*)0xfe35733f51df717f = t732;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t733;
    *(uint8_t*)0xfe35733f51df717f = t733;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t734;
    *(uint8_t*)0xfe35733f51df717f = t734;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t735;
    *(uint8_t*)0xfe35733f51df717f = t735;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t736;
    *(uint8_t*)0xfe35733f51df717f = t736;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t737;
    *(uint8_t*)0xfe35733f51df717f = t737;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t738;
    *(uint8_t*)0xfe35733f51df717f = t738;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t739;
    *(uint8_t*)0xfe35733f51df717f = t739;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t740;
    *(uint8_t*)0xfe35733f51df717f = t740;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t741;
    *(uint8_t*)0xfe35733f51df717f = t741;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t742;
    *(uint8_t*)0xfe35733f51df717f = t742;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t743;
    *(uint8_t*)0xfe35733f51df717f = t743;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t744;
    *(uint8_t*)0xfe35733f51df717f = t744;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t745;
    *(uint8_t*)0xfe35733f51df717f = t745;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t746;
    *(uint8_t*)0xfe35733f51df717f = t746;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t747;
    *(uint8_t*)0xfe35733f51df717f = t747;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t748;
    *(uint8_t*)0xfe35733f51df717f = t748;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t749;
    *(uint8_t*)0xfe35733f51df717f = t749;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t750;
    *(uint8_t*)0xfe35733f51df717f = t750;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t751;
    *(uint8_t*)0xfe35733f51df717f = t751;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t752;
    *(uint8_t*)0xfe35733f51df717f = t752;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t753;
    *(uint8_t*)0xfe35733f51df717f = t753;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t754;
    *(uint8_t*)0xfe35733f51df717f = t754;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t755;
    *(uint8_t*)0xfe35733f51df717f = t755;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t756;
    *(uint8_t*)0xfe35733f51df717f = t756;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t757;
    *(uint8_t*)0xfe35733f51df717f = t757;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t758;
    *(uint8_t*)0xfe35733f51df717f = t758;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t759;
    *(uint8_t*)0xfe35733f51df717f = t759;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t760;
    *(uint8_t*)0xfe35733f51df717f = t760;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t761;
    *(uint8_t*)0xfe35733f51df717f = t761;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t762;
    *(uint8_t*)0xfe35733f51df717f = t762;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t763;
    *(uint8_t*)0xfe35733f51df717f = t763;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t764;
    *(uint8_t*)0xfe35733f51df717f = t764;
```
