# Devirtualized pseudocode — chain driver_140412a8f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140412a8f` |
| seed | `0x68718b57c0e250bf` |
| insns_emulated | `3718` |
| expected_insns | `1016` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe588459fae1242d8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 6483 |
| stmts after lifting | 2339 |
| constant-only writes before fold | 1292 |
| constant-only writes after fold  | 1292 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 679 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xa9e7feb8f7faacba
   rcx = 0x6aa9a20323bdbbc3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xe588459fae1242da
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4472)
    t2 = zext<?>(v4475)
    t3 = (v4462 * v4476)
    t4 = (v4487 + v4483)
    t5 = (v4495 - v4439)
    t6 = (v4511 + v4503)
    t7 = (v4529 + v4537)
    t8 = (v4943 ^ v4939)
    t9 = (v4945 * v4939)
   t10 = (v4956 >> 0x3c)
   t11 = (v4965 >> 0x20)
   t12 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t13 = (v4974 ^ v4952)
   t14 = (v4990 ^ v4988)
   t15 = (v4992 * v4988)
   t16 = (v5003 >> 0x3c)
   t17 = (v5012 >> 0x20)
   t18 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t19 = (v4981 * v4939)
   t20 = (v5021 ^ v4999)
   t21 = (v5032 * v4988)
   t22 = (v5039 ^ v5028)
   t23 = (v5073 ^ v5066)
   t24 = concat(extract<63:8>(v5066), ((v5080 == 1) ? 0x1 : 0x0))
   t25 = (v5101 ^ v5099)
   t26 = (v5103 * v5099)
   t27 = (v5114 >> 0x3c)
   t28 = (v5123 >> 0x20)
   t29 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t30 = (v5132 ^ v5110)
   t31 = (v5152 * v5099)
   t32 = (v5159 ^ v5028)
   t33 = (v5170 ^ v5163)
   t34 = concat(extract<63:8>(v5163), ((v5177 == 1) ? 0x1 : 0x0))
   t35 = (v5198 ^ v5196)
   t36 = (v5200 * v5196)
   t37 = (v5211 >> 0x3c)
   t38 = (v5220 >> 0x20)
   t39 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
   t40 = (v5229 ^ v5207)
   t41 = (v5236 * v5196)
   t42 = (v5243 ^ v5028)
   t43 = zext<?>(v5254)
   t44 = concat(extract<63:8>(v5255), (((v5177 == 1) ? 0x1 : 0x0) & ((v5080 == 1) ? 0x1 : 0x0)))
   t45 = (v5264 ^ v5247)
   t46 = concat(0x0, ((v5271 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5296)
   t48 = zext<?>(v5299)
   t49 = zext<?>(v5307)
   t50 = concat(0x0, (0x1 & extract<7:0>(v4475)))
   t51 = (v5532 * v5308)
   t52 = -(v5540)
   t53 = (v5544 + v5552)
   t54 = (v5590 + v5582)
   t55 = (v5582 - v5600)
   t56 = (v5604 + v5552)
   t57 = zext<?>(v5621)
   t58 = (v5612 * v5622)
   t59 = (v5544 + v5946)
   t60 = (v5961 - v5600)
   t61 = (v5969 - v5635)
   t62 = (v5985 + v5977)
   t63 = (v5995 + v5540)
   t64 = (v6011 + v5600)
   t65 = (v6019 + v5635)
   t66 = (v6035 + v6027)
   t67 = (v6228 * v6205)
   t68 = (v6252 - v6246)
   t69 = (v6205 - v6246)
   t70 = (v6276 + v6286)
   t71 = (v6268 - v6286)
   t72 = (v6298 * v6310)
   t73 = (v6328 + v6290)
   t74 = (v6284 | v6365)
   t75 = (v6390 | v6213)
   t76 = (v6404 * v6355)
   t77 = (v6473 * v6480)
   t78 = (v6556 - v6568)
   t79 = (v6548 - v6568)
   t80 = (v6580 * v6596)
   t81 = (v6572 + v6598)
   t82 = (v6588 - v6598)
   t83 = (v6630 * v6632)
   t84 = (v6678 * v6502)
   t85 = (v6670 - v6680)
   t86 = (v6662 - v6680)
   t87 = (v6714 + v6742)
   t88 = (v6730 - v6742)
   t89 = (v6740 - v6742)
   t90 = (v6754 * v6596)
   t91 = (v6746 + v6770)
   t92 = (v6784 - v6770)
   t93 = (v6849 * v6856)
   t94 = (v6886 * v6862)
   t95 = (v6870 - v6888)
   t96 = (v6862 - v6888)
   t97 = (v6932 - v6952)
   t98 = (v6924 - v6952)
   t99 = (v6940 + v6952)
  t100 = (v6956 * v6774)
  t101 = (v6964 - v6980)
  t102 = (v6972 + v6980)
  t103 = (v7051 * v7058)
  t104 = (v7088 * v7064)
  t105 = (v7072 - v7090)
  t106 = (v7064 - v7090)
  t107 = (v7132 - v7150)
  t108 = (v7124 - v7150)
  t109 = (v7140 + v7150)
  t110 = (v7154 * v6774)
  t111 = (v7162 - v7180)
  t112 = (v7170 + v7180)
  t113 = (v7277 | v7178)
  t114 = zext<?>(v7304)
  t115 = concat(extract<63:8>(v7305), (((v5271 == 1) ? 0x1 : 0x0) & ((v5080 == 1) ? 0x1 : 0x0)))
  t116 = concat(extract<63:8>(v7305), ((((v5271 == 1) ? 0x1 : 0x0) & ((v5080 == 1) ? 0x1 : 0x0)) & ((v5177 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, (0x1 | ((((v5271 == 1) ? 0x1 : 0x0) & ((v5080 == 1) ? 0x1 : 0x0)) & ((v5177 == 1) ? 0x1 : 0x0))))
  t118 = zext<?>(v7328)
  t119 = (v7355 | v7288)
  t120 = (v7244 * v7362)
  t121 = (v7362 * v7236)
  t122 = extract<127:64>((zext<?>(v7362) * 0x272108b4566f528e))
  t123 = (v7374 + v7369)
  t124 = (v7373 + v4841)
  t125 = (v7378 + zext<?>(v7388))
  t126 = (v7446 * v7438)
  t127 = (v7452 - v7448)
  t128 = (v7468 + v7460)
  t129 = (v7438 - v7448)
  t130 = (v7478 + v7488)
  t131 = (v7480 - v7488)
  t132 = (v7500 * v6310)
  t133 = (v7508 + v7492)
  t134 = (v7520 | v5172)
  t135 = (v7522 | v5075)
  t136 = concat(extract<63:8>(v7386), ((v7550 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v7386), 0x0)
  t138 = (v7681 * v7537)
  t139 = (v7692 - v7688)
  t140 = (v7708 + v7700)
  t141 = (v7688 + v7533)
  t142 = (v7726 + v7718)
  t143 = (v7802 * v5308)
  t144 = -(v7810)
  t145 = (v7814 + v7822)
  t146 = (v7838 + v7830)
  t147 = (v7830 - v7848)
  t148 = (v7822 + v7856)
  t149 = (v7864 * v5622)
  t150 = (v7856 - v7872)
  t151 = (v7886 + v7884)
  t152 = (v7900 + v7810)
  t153 = (v7916 + v7848)
  t154 = (v7924 + v7872)
  t155 = (v7940 + v6060)
  t156 = (v7956 + v7948)
  t157 = zext<?>(v8046)
  t158 = (v8121 * v8119)
  t159 = (v8127 >> 0x20)
  t160 = (v8136 >> 0x3c)
  t161 = (v8129 >> (zext<64>(extract<7:0>(v8138)) & 0x3f))
  t162 = (v8145 ^ v8123)
  t163 = (v8152 * v8119)
  t164 = (v8159 ^ v8117)
  t165 = (v8170 * v8163)
  t166 = (v8176 ^ v8117)
  t167 = (v8178 ^ v8172)
  t168 = (v8192 * v8163)
  t169 = (v8198 ^ v8194)
  t170 = (v8207 * v8163)
  t171 = (v8213 - v8209)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2050)
  t180 = extract<55:48>(v2050)
  t181 = extract<47:40>(v2050)
  t182 = extract<39:32>(v2050)
  t183 = extract<31:24>(v2050)
  t184 = extract<23:16>(v2050)
  t185 = extract<15:8>(v2050)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2058)
  t194 = extract<55:48>(v2058)
  t195 = extract<47:40>(v2058)
  t196 = extract<39:32>(v2058)
  t197 = extract<31:24>(v2058)
  t198 = extract<23:16>(v2058)
  t199 = extract<15:8>(v2058)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2051)
  t208 = extract<55:48>(v2051)
  t209 = extract<47:40>(v2051)
  t210 = extract<39:32>(v2051)
  t211 = extract<31:24>(v2051)
  t212 = extract<23:16>(v2051)
  t213 = extract<15:8>(v2051)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2403)
  t236 = extract<55:48>(v2403)
  t237 = extract<47:40>(v2403)
  t238 = extract<39:32>(v2403)
  t239 = extract<31:24>(v2403)
  t240 = extract<23:16>(v2403)
  t241 = extract<15:8>(v2403)
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v2976)
  t257 = extract<55:48>(v2976)
  t258 = extract<47:40>(v2976)
  t259 = extract<39:32>(v2976)
  t260 = extract<31:24>(v2976)
  t261 = extract<23:16>(v2976)
  t262 = extract<15:8>(v2976)
  t263 = extract<63:56>(v2989)
  t264 = extract<55:48>(v2989)
  t265 = extract<47:40>(v2989)
  t266 = extract<39:32>(v2989)
  t267 = extract<31:24>(v2989)
  t268 = extract<23:16>(v2989)
  t269 = extract<15:8>(v2989)
  t270 = extract<63:56>(v3015)
  t271 = extract<55:48>(v3015)
  t272 = extract<47:40>(v3015)
  t273 = extract<39:32>(v3015)
  t274 = extract<31:24>(v3015)
  t275 = extract<23:16>(v3015)
  t276 = extract<15:8>(v3015)
  t277 = extract<63:56>(v3041)
  t278 = extract<55:48>(v3041)
  t279 = extract<47:40>(v3041)
  t280 = extract<39:32>(v3041)
  t281 = extract<31:24>(v3041)
  t282 = extract<23:16>(v3041)
  t283 = extract<15:8>(v3041)
  t284 = extract<63:56>(v3054)
  t285 = extract<55:48>(v3054)
  t286 = extract<47:40>(v3054)
  t287 = extract<39:32>(v3054)
  t288 = extract<31:24>(v3054)
  t289 = extract<23:16>(v3054)
  t290 = extract<15:8>(v3054)
  t291 = extract<63:56>(v3067)
  t292 = extract<55:48>(v3067)
  t293 = extract<47:40>(v3067)
  t294 = extract<39:32>(v3067)
  t295 = extract<31:24>(v3067)
  t296 = extract<23:16>(v3067)
  t297 = extract<15:8>(v3067)
  t298 = extract<63:56>(v3106)
  t299 = extract<55:48>(v3106)
  t300 = extract<47:40>(v3106)
  t301 = extract<39:32>(v3106)
  t302 = extract<31:24>(v3106)
  t303 = extract<23:16>(v3106)
  t304 = extract<15:8>(v3106)
  t305 = extract<31:0>(v4470)
  t306 = (v4472 >> 0x1f)
  t307 = extract<63:56>(v5075)
  t308 = extract<55:48>(v5075)
  t309 = extract<47:40>(v5075)
  t310 = extract<39:32>(v5075)
  t311 = extract<31:24>(v5075)
  t312 = extract<23:16>(v5075)
  t313 = extract<15:8>(v5075)
  t314 = ((v5080 == 1) ? 0x1 : 0x0)
  t315 = extract<63:56>(v5172)
  t316 = extract<55:48>(v5172)
  t317 = extract<47:40>(v5172)
  t318 = extract<39:32>(v5172)
  t319 = extract<31:24>(v5172)
  t320 = extract<23:16>(v5172)
  t321 = extract<15:8>(v5172)
  t322 = ((v5177 == 1) ? 0x1 : 0x0)
  t323 = extract<31:0>(v5190)
  t324 = extract<63:56>(v5266)
  t325 = extract<55:48>(v5266)
  t326 = extract<47:40>(v5266)
  t327 = extract<39:32>(v5266)
  t328 = extract<31:24>(v5266)
  t329 = extract<23:16>(v5266)
  t330 = extract<15:8>(v5266)
  t331 = ((v5271 == 1) ? 0x1 : 0x0)
  t332 = extract<31:0>(v5286)
  t333 = (((v5177 == 1) ? 0x1 : 0x0) & ((v5080 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v5295)
  t335 = (v5296 & extract<31:0>(v5286))
  t336 = (v5299 | 0x1)
  t337 = extract<63:56>(v5308)
  t338 = extract<55:48>(v5308)
  t339 = extract<47:40>(v5308)
  t340 = extract<39:32>(v5308)
  t341 = extract<31:24>(v5307)
  t342 = extract<23:16>(v5307)
  t343 = extract<15:8>(v5307)
  t344 = (0x1 & extract<7:0>(v4475))
  t345 = zext<?>(v5620)
  t346 = extract<63:56>(v5622)
  t347 = extract<55:48>(v5622)
  t348 = extract<47:40>(v5622)
  t349 = extract<39:32>(v5622)
  t350 = extract<31:24>(v5621)
  t351 = extract<23:16>(v5621)
  t352 = extract<15:8>(v5621)
  t353 = extract<63:56>(v6060)
  t354 = extract<55:48>(v6060)
  t355 = extract<47:40>(v6060)
  t356 = extract<39:32>(v6060)
  t357 = extract<31:24>(v6060)
  t358 = extract<23:16>(v6060)
  t359 = extract<15:8>(v6060)
  t360 = extract<63:56>(v6228)
  t361 = extract<55:48>(v6228)
  t362 = extract<47:40>(v6228)
  t363 = extract<39:32>(v6228)
  t364 = extract<63:56>(v6310)
  t365 = extract<55:48>(v6310)
  t366 = extract<47:40>(v6310)
  t367 = extract<39:32>(v6310)
  t368 = extract<63:56>(v6332)
  t369 = extract<55:48>(v6332)
  t370 = extract<47:40>(v6332)
  t371 = extract<39:32>(v6332)
  t372 = extract<31:24>(v6332)
  t373 = extract<23:16>(v6332)
  t374 = extract<15:8>(v6332)
  t375 = extract<63:56>(v6365)
  t376 = extract<55:48>(v6365)
  t377 = extract<47:40>(v6365)
  t378 = extract<39:32>(v6365)
  t379 = extract<63:56>(v6800)
  t380 = extract<55:48>(v6800)
  t381 = extract<47:40>(v6800)
  t382 = extract<39:32>(v6800)
  t383 = extract<31:24>(v6800)
  t384 = extract<23:16>(v6800)
  t385 = extract<15:8>(v6800)
  t386 = extract<31:0>(v7321)
  t387 = extract<63:56>(v7554)
  t388 = extract<55:48>(v7554)
  t389 = extract<47:40>(v7554)
  t390 = extract<39:32>(v7554)
  t391 = extract<31:24>(v7554)
  t392 = extract<23:16>(v7554)
  t393 = extract<15:8>(v7554)
  t394 = extract<63:56>(v7567)
  t395 = extract<55:48>(v7567)
  t396 = extract<47:40>(v7567)
  t397 = extract<39:32>(v7567)
  t398 = extract<31:24>(v7567)
  t399 = extract<23:16>(v7567)
  t400 = extract<15:8>(v7567)
  t401 = extract<63:56>(v6415)
  t402 = extract<55:48>(v6415)
  t403 = extract<47:40>(v6415)
  t404 = extract<39:32>(v6415)
  t405 = extract<31:24>(v6415)
  t406 = extract<23:16>(v6415)
  t407 = extract<15:8>(v6415)
  t408 = extract<63:56>(v6622)
  t409 = extract<55:48>(v6622)
  t410 = extract<47:40>(v6622)
  t411 = extract<39:32>(v6622)
  t412 = extract<31:24>(v6622)
  t413 = extract<23:16>(v6622)
  t414 = extract<15:8>(v6622)
  t415 = extract<63:56>(v7602)
  t416 = extract<55:48>(v7602)
  t417 = extract<47:40>(v7602)
  t418 = extract<39:32>(v7602)
  t419 = extract<31:24>(v7602)
  t420 = extract<23:16>(v7602)
  t421 = extract<15:8>(v7602)
  t422 = extract<63:56>(v7015)
  t423 = extract<55:48>(v7015)
  t424 = extract<47:40>(v7015)
  t425 = extract<39:32>(v7015)
  t426 = extract<31:24>(v7015)
  t427 = extract<23:16>(v7015)
  t428 = extract<15:8>(v7015)
  t429 = extract<63:56>(v7204)
  t430 = extract<55:48>(v7204)
  t431 = extract<47:40>(v7204)
  t432 = extract<39:32>(v7204)
  t433 = extract<31:24>(v7204)
  t434 = extract<23:16>(v7204)
  t435 = extract<15:8>(v7204)
  t436 = extract<63:56>(v7394)
  t437 = extract<55:48>(v7394)
  t438 = extract<47:40>(v7394)
  t439 = extract<39:32>(v7394)
  t440 = extract<31:24>(v7394)
  t441 = extract<23:16>(v7394)
  t442 = extract<15:8>(v7394)
  t443 = extract<63:56>(v7386)
  t444 = extract<55:48>(v7386)
  t445 = extract<47:40>(v7386)
  t446 = extract<39:32>(v7386)
  t447 = extract<31:24>(v7386)
  t448 = extract<23:16>(v7386)
  t449 = extract<15:8>(v7386)
  t450 = extract<63:56>(v7512)
  t451 = extract<55:48>(v7512)
  t452 = extract<47:40>(v7512)
  t453 = extract<39:32>(v7512)
  t454 = extract<31:24>(v7512)
  t455 = extract<23:16>(v7512)
  t456 = extract<15:8>(v7512)
  t457 = extract<63:56>(v7742)
  t458 = extract<55:48>(v7742)
  t459 = extract<47:40>(v7742)
  t460 = extract<39:32>(v7742)
  t461 = extract<31:24>(v7742)
  t462 = extract<23:16>(v7742)
  t463 = extract<15:8>(v7742)
  t464 = concat(v7638, v7639, v7640, v7641, v7642, v7643, v7644, v7645, v7649, v7650, v7651, v7652, v7653, v7654, v7655, v7656)
  t465 = extract<63:56>(v8012)
  t466 = extract<55:48>(v8012)
  t467 = extract<47:40>(v8012)
  t468 = extract<39:32>(v8012)
  t469 = extract<31:24>(v8012)
  t470 = extract<23:16>(v8012)
  t471 = extract<15:8>(v8012)
  t472 = extract<63:56>(v8044)
  t473 = extract<55:48>(v8044)
  t474 = extract<47:40>(v8044)
  t475 = extract<39:32>(v8044)
  t476 = extract<31:24>(v8044)
  t477 = extract<23:16>(v8044)
  t478 = extract<15:8>(v8044)
  t479 = extract<63:56>(v8042)
  t480 = extract<55:48>(v8042)
  t481 = extract<47:40>(v8042)
  t482 = extract<39:32>(v8042)
  t483 = extract<31:24>(v8042)
  t484 = extract<23:16>(v8042)
  t485 = extract<15:8>(v8042)
  t486 = extract<7:0>(v8209)
  t487 = (0x2 * extract<7:0>(v8209))
  t488 = (0x3 * extract<7:0>(v8209))
  t489 = (0x4 * extract<7:0>(v8209))
  t490 = (0x5 * extract<7:0>(v8209))
  t491 = (0x6 * extract<7:0>(v8209))
  t492 = (0x7 * extract<7:0>(v8209))
  t493 = (0x8 * extract<7:0>(v8209))
  t494 = (0x9 * extract<7:0>(v8209))
  t495 = (0xa * extract<7:0>(v8209))
  t496 = (0xb * extract<7:0>(v8209))
  t497 = (0xc * extract<7:0>(v8209))
  t498 = (0xd * extract<7:0>(v8209))
  t499 = (0xe * extract<7:0>(v8209))
  t500 = (0xf * extract<7:0>(v8209))
  t501 = (0x10 * extract<7:0>(v8209))
  t502 = (0x11 * extract<7:0>(v8209))
  t503 = (0x12 * extract<7:0>(v8209))
  t504 = (0x13 * extract<7:0>(v8209))
  t505 = (0x14 * extract<7:0>(v8209))
  t506 = (0x15 * extract<7:0>(v8209))
  t507 = (0x16 * extract<7:0>(v8209))
  t508 = (0x17 * extract<7:0>(v8209))
  t509 = (0x18 * extract<7:0>(v8209))
  t510 = (0x19 * extract<7:0>(v8209))
  t511 = (0x1a * extract<7:0>(v8209))
  t512 = (0x1b * extract<7:0>(v8209))
  t513 = (0x1c * extract<7:0>(v8209))
  t514 = (0x1d * extract<7:0>(v8209))
  t515 = (0x1e * extract<7:0>(v8209))
  t516 = (0x1f * extract<7:0>(v8209))
  t517 = (0x20 * extract<7:0>(v8209))
  t518 = (0x21 * extract<7:0>(v8209))
  t519 = (0x22 * extract<7:0>(v8209))
  t520 = (0x23 * extract<7:0>(v8209))
  t521 = (0x24 * extract<7:0>(v8209))
  t522 = (0x25 * extract<7:0>(v8209))
  t523 = (0x26 * extract<7:0>(v8209))
  t524 = (0x27 * extract<7:0>(v8209))
  t525 = (0x28 * extract<7:0>(v8209))
  t526 = (0x29 * extract<7:0>(v8209))
  t527 = (0x2a * extract<7:0>(v8209))
  t528 = (0x2b * extract<7:0>(v8209))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426efeec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a71547: mov rbp, rsp
    rbp = v2770;

    // 0x142a71551: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142a71559: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142a71565: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142a7157d: mov rsi, rcx
    rsi = v2818;

    // 0x142a7159f: mov r15, rsi
    r15 = v2825;

    // 0x142a715ce: mov r14, rsi
    r14 = v2909;

    // 0x142a715d1: sub rcx, rdx
    rcx = v2917;

    // 0x142a715d7: add rax, rdx
    rax = v2935;

    // 0x142a715da: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142a715e5: imul rcx, rdi
    rcx = v2927;

    // 0x142a715ec: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a715f8: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a7160d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142a71619: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a71628: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a71637: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a71646: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a71673: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a7169a: mov rdx, rcx
    rdx = v3121;

    // 0x142a7169d: mov r11, rcx
    r11 = v3121;

    // 0x142a716a0: xor rdx, rax
    rdx = v3123;

    // 0x142a716a7: mov rcx, rdx
    rcx = v3136;

    // 0x142a716ae: mov r8, rdx
    r8 = v3136;

    // 0x142a716c2: mov rdi, r11
    rdi = v3127;

    // 0x142a716c5: mov rbx, r11
    rbx = v3127;

    // 0x142a716c8: xor rdi, rsi
    rdi = v3165;

    // 0x142a716cf: mov rcx, rdi
    rcx = v3178;

    // 0x142a716d6: mov r11, rdi
    r11 = v3178;

    // 0x142a716fe: mov rdi, rax
    rdi = v3238;

    // 0x142a7170f: mov r11, rbx
    r11 = v3169;

    // 0x142a71712: mov rdx, rbx
    rdx = v3169;

    // 0x142a71715: xor rdx, rax
    rdx = v3258;

    // 0x142a7171c: mov rcx, rdx
    rcx = v3271;

    // 0x142a71723: mov rsi, rdx
    rsi = v3271;

    // 0x142a7172a: shr rsi, cl
    rsi = v3286;

    // 0x142a71768: or rcx, rdi
    rcx = v3245;

    // 0x142a71780: mov rdi, r11
    rdi = v3260;

    // 0x142a71783: mov r13, r11
    r13 = v3260;

    // 0x142a7178d: xor rdi, rdx
    rdi = v3393;

    // 0x142a71794: mov rcx, rdi
    rcx = v3417;

    // 0x142a7179b: mov r11, rdi
    r11 = v3417;

    // 0x142a717da: imul rcx, r15
    rcx = v3516;

    // 0x142a717e8: mov r8, qword ptr [rbp - 0x10]
    r8 = v2792;

    // 0x142a717f2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2883;

    // 0x142a717f6: imul rsi, rdi
    rsi = v3541;

    // 0x142a7182d: imul rdx, r15
    rdx = v3615;

    // 0x142a7183d: imul rcx, rdi
    rcx = v3629;

    // 0x142a71912: mov rsi, rdx
    rsi = v3985;

    // 0x142a71915: xor rsi, rax
    rsi = v3992;

    // 0x142a7191c: mov rcx, rsi
    rcx = v4003;

    // 0x142a71923: mov r12, rsi
    r12 = v4003;

    // 0x142a7193e: mov rsi, rdx
    rsi = v3985;

    // 0x142a71941: xor rsi, rax
    rsi = v4043;

    // 0x142a71948: mov rcx, rsi
    rcx = v4054;

    // 0x142a7194f: mov rdi, rsi
    rdi = v4054;

    // 0x142a7197a: mov rdi, rdx
    rdi = v3985;

    // 0x142a7197d: xor rdi, rsi
    rdi = v4110;

    // 0x142a71984: mov rcx, rdi
    rcx = v4121;

    // 0x142a7198b: mov rbx, rdi
    rbx = v4121;

    // 0x142a71992: shr rbx, cl
    rbx = v4136;

    // 0x142a719b6: xor rdx, rdi
    rdx = v4177;

    // 0x142a719bd: mov rcx, rdx
    rcx = v4186;

    // 0x142a719c4: mov rbx, rdx
    rbx = v4186;

    // 0x142a719ce: or rsi, rax
    rsi = v4103;

    // 0x142a719ec: or rax, rsi
    rax = v4215;

    // 0x142a719fb: or r15, rax
    r15 = v3509;

    // 0x142a719fe: mov rbx, rax
    rbx = v4274;

    // 0x142a71a05: imul rax, r15
    rax = v4285;

    // 0x142a71a09: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2925;

    // 0x142a71a13: mov r12, qword ptr [rbp - 0x10]
    r12 = v2792;

    // 0x142a71a1d: mov r11, qword ptr [rbp - 0x50]
    r11 = v2883;

    // 0x142a71a21: imul r8, r11
    r8 = v4301;

    // 0x142a71a49: imul rdx, r15
    rdx = v4360;

    // 0x142a71a56: imul rax, r11
    rax = v4374;

    // 0x142a71a6a: mov rsi, r9
    rsi = v2829;

    // 0x142a71a7d: imul rdx, r15
    rdx = v4431;

    // 0x142a71a9e: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3054;

    // 0x142a71aa5: mov r13d, esi
    r13 = t1;

    // 0x142a71aa8: shr r13d, 0x1f
    r13 = t2;

    // 0x142a71aac: imul r8, r13
    r8 = t3;

    // 0x142a71ab3: add rdi, r8
    rdi = t4;

    // 0x142a71ab6: sub rdi, rdx
    rdi = t5;

    // 0x142a71ac3: add r8, rdi
    r8 = t6;

    // 0x142a71acc: imul r8, r11
    r8 = v4513;

    // 0x142a71ad0: add rax, r8
    rax = t7;

    // 0x142a71b11: imul r8, r11
    r8 = v4577;

    // 0x142a71b25: mov rsi, r12
    rsi = v4309;

    // 0x142a71b42: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3466;

    // 0x142a71b46: or rdx, qword ptr [rbp - 0x40]
    rdx = v3238;

    // 0x142a71b4a: or rdx, qword ptr [rbp - 0x48]
    rdx = v3331;

    // 0x142a71b7d: mov r12, rbx
    r12 = v4283;

    // 0x142a71b90: mov rdx, rdi
    rdx = v4626;

    // 0x142a71b9d: mov rbx, rdi
    rbx = v4745;

    // 0x142a71ba0: mov r8, rdi
    r8 = v4745;

    // 0x142a71ba3: sub rbx, r9
    rbx = v4753;

    // 0x142a71ba6: add r9, rdx
    r9 = v4741;

    // 0x142a71bad: mov r9, rdx
    r9 = v4741;

    // 0x142a71bb0: imul rbx, r11
    rbx = v4757;

    // 0x142a71c0f: add r9, rdi
    r9 = v4784;

    // 0x142a71c19: sub r8, rdi
    r8 = v4755;

    // 0x142a71c1c: mov r14, r8
    r14 = v4929;

    // 0x142a71c29: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3067;

    // 0x142a71c30: mov r8, r10
    r8 = v4941;

    // 0x142a71c33: xor r8, rdi
    r8 = t8;

    // 0x142a71c36: imul r8, rdi
    r8 = t9;

    // 0x142a71c3a: mov rcx, r8
    rcx = v4952;

    // 0x142a71c3d: shr rcx, 0x3c
    rcx = t10;

    // 0x142a71c41: mov rdx, r8
    rdx = v4952;

    // 0x142a71c44: shr rdx, 0x20
    rdx = t11;

    // 0x142a71c48: shr rdx, cl
    rdx = t12;

    // 0x142a71c4b: xor rdx, r8
    rdx = t13;

    // 0x142a71c58: mov r9, r10
    r9 = v4941;

    // 0x142a71c5b: xor r9, r8
    r9 = t14;

    // 0x142a71c5e: imul r9, r8
    r9 = t15;

    // 0x142a71c62: mov rcx, r9
    rcx = v4999;

    // 0x142a71c65: shr rcx, 0x3c
    rcx = t16;

    // 0x142a71c69: mov rbx, r9
    rbx = v4999;

    // 0x142a71c6c: shr rbx, 0x20
    rbx = t17;

    // 0x142a71c70: shr rbx, cl
    rbx = t18;

    // 0x142a71c73: imul rdx, rdi
    rdx = t19;

    // 0x142a71c77: xor rbx, r9
    rbx = t20;

    // 0x142a71c7a: imul rbx, r8
    rbx = t21;

    // 0x142a71c7e: imul r14, r11
    r14 = v4937;

    // 0x142a71c93: mov r14, r12
    r14 = v4708;

    // 0x142a71c9a: xor rbx, rdx
    rbx = t22;

    // 0x142a71ca7: xor rcx, rbx
    rcx = t23;

    // 0x142a71cb1: sete bl
    rbx = t24;

    // 0x142a71cc1: mov r8, r10
    r8 = v4941;

    // 0x142a71cc4: xor r8, rdi
    r8 = t25;

    // 0x142a71cc7: imul r8, rdi
    r8 = t26;

    // 0x142a71ccb: mov rcx, r8
    rcx = v5110;

    // 0x142a71cce: shr rcx, 0x3c
    rcx = t27;

    // 0x142a71cd2: mov r9, r8
    r9 = v5110;

    // 0x142a71cd5: shr r9, 0x20
    r9 = t28;

    // 0x142a71cd9: shr r9, cl
    r9 = t29;

    // 0x142a71cea: xor r9, r8
    r9 = t30;

    // 0x142a71ced: imul r9, rdi
    r9 = t31;

    // 0x142a71cf1: xor r9, rdx
    r9 = t32;

    // 0x142a71cfe: xor rax, r9
    rax = t33;

    // 0x142a71d08: sete r9b
    r9 = t34;

    // 0x142a71d1a: mov rdi, r10
    rdi = v4941;

    // 0x142a71d1d: xor rdi, rax
    rdi = t35;

    // 0x142a71d20: imul rdi, rax
    rdi = t36;

    // 0x142a71d24: mov rcx, rdi
    rcx = v5207;

    // 0x142a71d27: shr rcx, 0x3c
    rcx = t37;

    // 0x142a71d2b: mov r8, rdi
    r8 = v5207;

    // 0x142a71d2e: shr r8, 0x20
    r8 = t38;

    // 0x142a71d32: shr r8, cl
    r8 = t39;

    // 0x142a71d35: xor r8, rdi
    r8 = t40;

    // 0x142a71d38: imul r8, rax
    r8 = t41;

    // 0x142a71d3c: xor r8, rdx
    r8 = t42;

    // 0x142a71d3f: mov eax, r9d
    rax = t43;

    // 0x142a71d42: and al, bl
    rax = t44;

    // 0x142a71d4e: xor rcx, r8
    rcx = t45;

    // 0x142a71d5d: sete cl
    rcx = t46;

    // 0x142a71d66: movzx r12d, al
    r12 = t47;

    // 0x142a71d6a: and r12d, ecx
    r12 = t48;

    // 0x142a71d6d: or r12d, dword ptr [rbp - 0x38]
    r12 = t49;

    // 0x142a71d7f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3260;

    // 0x142a71d86: xor rdx, rax
    rdx = v5326;

    // 0x142a71d8d: mov rcx, rdx
    rcx = v5337;

    // 0x142a71d94: mov r10, rdx
    r10 = v5337;

    // 0x142a71db0: mov rbx, r11
    rbx = v4327;

    // 0x142a71db6: and r15b, r13b
    r15 = t50;

    // 0x142a71dc3: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x142a71dc7: mov rsi, r9
    rsi = v5408;

    // 0x142a71dca: xor rsi, rax
    rsi = v5406;

    // 0x142a71dd1: mov rcx, rsi
    rcx = v5419;

    // 0x142a71dd8: mov rdi, rsi
    rdi = v5419;

    // 0x142a71dec: mov r8, r9
    r8 = v5408;

    // 0x142a71def: mov r11, r9
    r11 = v5408;

    // 0x142a71df2: xor r8, rdx
    r8 = v5448;

    // 0x142a71df9: mov rcx, r8
    rcx = v5461;

    // 0x142a71e00: mov r13, r8
    r13 = v5461;

    // 0x142a71e3f: add rsi, r9
    rsi = v5524;

    // 0x142a71e42: imul rsi, r12
    rsi = t51;

    // 0x142a71e46: sub r9, rsi
    r9 = t52;

    // 0x142a71e53: lea r12, [r9 + rax]
    r12 = t53;

    // 0x142a71e5c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2807;

    // 0x142a71e69: mov rdx, r9
    rdx = v5544;

    // 0x142a71e6c: sub rdx, r12
    rdx = v5580;

    // 0x142a71e79: add r8, rdx
    r8 = t54;

    // 0x142a71e7c: imul r8, rcx
    r8 = v5592;

    // 0x142a71e80: sub rdx, r8
    rdx = t55;

    // 0x142a71e83: add rdx, rax
    rdx = t56;

    // 0x142a71e86: movzx eax, r15b
    rax = t57;

    // 0x142a71e8e: imul rdx, rax
    rdx = t58;

    // 0x142a71ea7: mov r15, rax
    r15 = v5663;

    // 0x142a71ebb: mov rax, r11
    rax = v5452;

    // 0x142a71ebe: xor rax, rbx
    rax = v5678;

    // 0x142a71ec5: mov rcx, rax
    rcx = v5689;

    // 0x142a71ecc: mov r13, rax
    r13 = v5689;

    // 0x142a71f0e: mov rbx, r11
    rbx = v5452;

    // 0x142a71f11: xor rbx, r10
    rbx = v5768;

    // 0x142a71f18: mov rcx, rbx
    rcx = v5779;

    // 0x142a71f1f: mov r13, rbx
    r13 = v5779;

    // 0x142a71f26: shr r13, cl
    r13 = v5794;

    // 0x142a71f2c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4786;

    // 0x142a71f30: mov r11, qword ptr [rbp - 0x58]
    r11 = v4765;

    // 0x142a71f6f: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x142a71f73: xor r13, rax
    r13 = v5895;

    // 0x142a71f7a: mov rcx, r13
    rcx = v5906;

    // 0x142a71f81: mov rbx, r13
    rbx = v5906;

    // 0x142a71f95: add r9, rbx
    r9 = t59;

    // 0x142a71f98: sub r9, r12
    r9 = v5953;

    // 0x142a71f9b: sub r9, r8
    r9 = t60;

    // 0x142a71f9e: sub r9, rdx
    r9 = t61;

    // 0x142a71fab: add rax, r9
    rax = t62;

    // 0x142a71fae: add r14, qword ptr [rbp - 0xd0]
    r14 = v2951;

    // 0x142a71fb5: add r14, rsi
    r14 = t63;

    // 0x142a71fb8: add r14, r12
    r14 = v6003;

    // 0x142a71fbb: add r14, r8
    r14 = t64;

    // 0x142a71fbe: add r14, rdx
    r14 = t65;

    // 0x142a71fcb: add rcx, r14
    rcx = t66;

    // 0x142a71fd9: mov r11, rdx
    r11 = v6047;

    // 0x142a71fdc: add rcx, rax
    rcx = v6037;

    // 0x142a71fe8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3583;

    // 0x142a71fec: mov rcx, rdx
    rcx = v6081;

    // 0x142a71fef: or rcx, rax
    rcx = v6079;

    // 0x142a71ff2: add rax, rdx
    rax = v6079;

    // 0x142a71ff5: mov rsi, rdx
    rsi = v6081;

    // 0x142a71ff8: mov rdx, rax
    rdx = v6092;

    // 0x142a71ffe: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4672;

    // 0x142a7201e: mov rdi, rdx
    rdi = v6104;

    // 0x142a72039: or r12, rcx
    r12 = v6166;

    // 0x142a7203c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2976;

    // 0x142a72043: sub rcx, r12
    rcx = v6203;

    // 0x142a72046: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5308;

    // 0x142a7204a: mov rax, rdi
    rax = v6213;

    // 0x142a7204d: mov r15, qword ptr [rbp - 0x30]
    r15 = v2825;

    // 0x142a72051: or rax, r15
    rax = v6215;

    // 0x142a72054: mov r13, qword ptr [rbp - 0x28]
    r13 = v4283;

    // 0x142a72058: or rax, r13
    rax = v6219;

    // 0x142a7205f: imul rax, rcx
    rax = t67;

    // 0x142a72063: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3002;

    // 0x142a72067: sub rdx, r12
    rdx = v6250;

    // 0x142a7206a: sub rdx, rax
    rdx = t68;

    // 0x142a7206d: sub rcx, rax
    rcx = t69;

    // 0x142a72070: add rax, r12
    rax = v6246;

    // 0x142a72073: mov r14, qword ptr [rbp - 0x10]
    r14 = v5562;

    // 0x142a72077: imul rdx, r14
    rdx = v6260;

    // 0x142a7207b: add rax, rdx
    rax = t70;

    // 0x142a7207e: sub rcx, rdx
    rcx = t71;

    // 0x142a72081: mov rsi, r11
    rsi = v6058;

    // 0x142a72084: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5622;

    // 0x142a72088: or rsi, rdx
    rsi = v6308;

    // 0x142a7208f: imul rcx, rsi
    rcx = t72;

    // 0x142a72093: add rcx, rax
    rcx = t73;

    // 0x142a7209d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3260;

    // 0x142a720a4: mov rax, qword ptr [rbp - 0x88]
    rax = v2989;

    // 0x142a720ab: sub rax, rsi
    rax = v6353;

    // 0x142a720ae: mov rcx, rdx
    rcx = v6308;

    // 0x142a720b1: or rcx, r15
    rcx = v6363;

    // 0x142a720bb: or r14, rcx
    r14 = t74;

    // 0x142a720be: or r14, r11
    r14 = v6383;

    // 0x142a720c1: or r14, rdi
    r14 = t75;

    // 0x142a720c4: or r14, r13
    r14 = v6397;

    // 0x142a720c7: imul r14, rax
    r14 = t76;

    // 0x142a720cb: add r14, rsi
    r14 = v6411;

    // 0x142a720ce: mov rax, r13
    rax = v6226;

    // 0x142a720d1: mov r9, r13
    r9 = v6226;

    // 0x142a720f4: add rax, rsi
    rax = v6351;

    // 0x142a72105: add rdx, r8
    rdx = v6433;

    // 0x142a72108: sub r8, rsi
    r8 = v6433;

    // 0x142a7210e: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3015;

    // 0x142a72115: imul rcx, rsi
    rcx = t77;

    // 0x142a72119: add rcx, r8
    rcx = v6482;

    // 0x142a7211c: add r8, rsi
    r8 = v6480;

    // 0x142a7211f: mov r13, rdi
    r13 = v6213;

    // 0x142a72126: add rax, rdx
    rax = v6504;

    // 0x142a72129: sub rcx, rdx
    rcx = v6486;

    // 0x142a7212c: sub r8, rdx
    r8 = v6494;

    // 0x142a7212f: mov rdx, rcx
    rdx = v6516;

    // 0x142a72132: mov r10, r15
    r10 = v6217;

    // 0x142a72139: add rax, rdx
    rax = v6536;

    // 0x142a7213c: sub r8, rdx
    r8 = v6524;

    // 0x142a7213f: sub rcx, rdx
    rcx = v6516;

    // 0x142a72142: mov rdx, r8
    rdx = v6548;

    // 0x142a72145: mov r15, qword ptr [rbp - 0x10]
    r15 = v5562;

    // 0x142a72149: imul rdx, r15
    rdx = v6564;

    // 0x142a7214d: add rax, rdx
    rax = v6568;

    // 0x142a72150: sub rcx, rdx
    rcx = t78;

    // 0x142a72153: sub r8, rdx
    r8 = t79;

    // 0x142a72156: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5622;

    // 0x142a7215a: imul rcx, rdi
    rcx = t80;

    // 0x142a7215e: add rax, rcx
    rax = t81;

    // 0x142a72161: sub r8, rcx
    r8 = t82;

    // 0x142a72168: add r8, rax
    r8 = v6602;

    // 0x142a72175: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3041;

    // 0x142a7217c: imul rax, rsi
    rax = t83;

    // 0x142a72180: sub rax, r12
    rax = v6634;

    // 0x142a72183: mov rdx, r9
    rdx = v6425;

    // 0x142a7218a: sub rsi, r12
    rsi = v6632;

    // 0x142a72191: sub rsi, rdx
    rsi = v6652;

    // 0x142a72194: sub rax, rdx
    rax = v6638;

    // 0x142a72197: mov rdx, rsi
    rdx = v6662;

    // 0x142a7219a: imul rdx, r13
    rdx = t84;

    // 0x142a7219e: add rcx, rdx
    rcx = v6680;

    // 0x142a721a1: sub rax, rdx
    rax = t85;

    // 0x142a721a4: sub rsi, rdx
    rsi = t86;

    // 0x142a721a7: mov rdx, rax
    rdx = v6692;

    // 0x142a721ae: add rcx, rdx
    rcx = v6684;

    // 0x142a721b1: sub rsi, rdx
    rsi = v6700;

    // 0x142a721b4: sub rax, rdx
    rax = v6692;

    // 0x142a721b7: mov rdx, rsi
    rdx = v6722;

    // 0x142a721ba: mov r12, rsi
    r12 = v6722;

    // 0x142a721bd: imul rdx, r15
    rdx = v6738;

    // 0x142a721c1: add rcx, rdx
    rcx = t87;

    // 0x142a721c4: sub rax, rdx
    rax = t88;

    // 0x142a721c7: sub r12, rdx
    r12 = t89;

    // 0x142a721ca: imul rax, rdi
    rax = t90;

    // 0x142a721ce: mov r9, rdi
    r9 = v6596;

    // 0x142a721d1: add rcx, rax
    rcx = t91;

    // 0x142a721d4: mov rdx, r12
    rdx = v6762;

    // 0x142a721d7: sub rdx, rax
    rdx = t92;

    // 0x142a721de: mov r15, r11
    r15 = v6058;

    // 0x142a721e1: add rdx, rcx
    rdx = v6776;

    // 0x142a721eb: mov r11, qword ptr [rbp - 0x28]
    r11 = v4283;

    // 0x142a721ef: mov rdi, r11
    rdi = v6819;

    // 0x142a721f2: mov r10, qword ptr [rbp - 0x128]
    r10 = v3667;

    // 0x142a72219: sub rdx, r10
    rdx = v6831;

    // 0x142a7221f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3054;

    // 0x142a72226: imul rax, rcx
    rax = t93;

    // 0x142a7222a: add rcx, rdx
    rcx = v6856;

    // 0x142a7222d: add rax, rdx
    rax = v6858;

    // 0x142a72230: add rdi, r10
    rdi = v6823;

    // 0x142a72233: mov rdx, r13
    rdx = v6502;

    // 0x142a72236: imul rdx, rcx
    rdx = t94;

    // 0x142a7223a: sub rax, rdx
    rax = t95;

    // 0x142a7223d: sub rcx, rdx
    rcx = t96;

    // 0x142a72240: add rdi, rdx
    rdi = v6888;

    // 0x142a72243: mov rdx, rax
    rdx = v6892;

    // 0x142a72246: mov r12, qword ptr [rbp - 0x30]
    r12 = v2825;

    // 0x142a7224e: sub rcx, rdx
    rcx = v6900;

    // 0x142a72251: sub rax, rdx
    rax = v6892;

    // 0x142a72254: add rdi, rdx
    rdi = v6908;

    // 0x142a72257: mov rdx, rcx
    rdx = v6924;

    // 0x142a7225a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5562;

    // 0x142a7225e: imul rdx, rsi
    rdx = v6948;

    // 0x142a72262: sub rax, rdx
    rax = t97;

    // 0x142a72265: sub rcx, rdx
    rcx = t98;

    // 0x142a72268: add rdi, rdx
    rdi = t99;

    // 0x142a7226b: imul rax, r9
    rax = t100;

    // 0x142a7226f: sub rcx, rax
    rcx = t101;

    // 0x142a72272: add rdi, rax
    rdi = t102;

    // 0x142a7227d: add rdi, rcx
    rdi = v6992;

    // 0x142a72280: mov rcx, r11
    rcx = v6819;

    // 0x142a72283: mov r11, qword ptr [rbp - 0x138]
    r11 = v3697;

    // 0x142a722aa: sub r10, r11
    r10 = v7033;

    // 0x142a722b0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3067;

    // 0x142a722b7: imul rax, rdx
    rax = t103;

    // 0x142a722bb: add rdx, r10
    rdx = v7058;

    // 0x142a722be: add rax, r10
    rax = v7060;

    // 0x142a722c1: add rcx, r11
    rcx = v7025;

    // 0x142a722c4: mov r10, r13
    r10 = v6502;

    // 0x142a722c7: imul r10, rdx
    r10 = t104;

    // 0x142a722cb: sub rax, r10
    rax = t105;

    // 0x142a722ce: sub rdx, r10
    rdx = t106;

    // 0x142a722d1: add rcx, r10
    rcx = v7090;

    // 0x142a722d4: mov r10, rax
    r10 = v7094;

    // 0x142a722db: sub rdx, r10
    rdx = v7102;

    // 0x142a722de: sub rax, r10
    rax = v7094;

    // 0x142a722e1: add rcx, r10
    rcx = v7110;

    // 0x142a722e4: mov r10, rdx
    r10 = v7124;

    // 0x142a722e7: imul r10, rsi
    r10 = v7148;

    // 0x142a722eb: sub rax, r10
    rax = t107;

    // 0x142a722ee: sub rdx, r10
    rdx = t108;

    // 0x142a722f1: add rcx, r10
    rcx = t109;

    // 0x142a722f4: mov r13, r9
    r13 = v6774;

    // 0x142a722f7: imul rax, r9
    rax = t110;

    // 0x142a722fb: sub rdx, rax
    rdx = t111;

    // 0x142a722fe: add rcx, rax
    rcx = t112;

    // 0x142a72305: add rcx, rdx
    rcx = v7192;

    // 0x142a72308: mov r10, qword ptr [rbp - 0x148]
    r10 = v3093;

    // 0x142a72320: mov r11, qword ptr [rbp - 0x150]
    r11 = v3080;

    // 0x142a72340: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5663;

    // 0x142a72351: mov rax, rsi
    rax = v6950;

    // 0x142a72354: mov r9, rsi
    r9 = v6950;

    // 0x142a72357: or rax, r13
    rax = t113;

    // 0x142a7235a: or r15, rax
    r15 = v7281;

    // 0x142a72369: mov esi, dword ptr [rbp - 0xa0]
    rsi = t114;

    // 0x142a7236f: and sil, byte ptr [rbp - 1]
    rsi = t115;

    // 0x142a72373: and sil, byte ptr [rbp - 2]
    rsi = t116;

    // 0x142a72377: or al, sil
    rax = t117;

    // 0x142a7237a: mov r10d, eax
    r10 = t118;

    // 0x142a7237d: mov rax, qword ptr [rbp - 0x28]
    rax = v4283;

    // 0x142a72395: or rax, r15
    rax = t119;

    // 0x142a72398: imul r11, rax
    r11 = t120;

    // 0x142a7239c: mul rdx
    rax = t121;
    rdx = t122;

    // 0x142a7239f: add rdx, r11
    rdx = t123;

    // 0x142a723a2: add rax, qword ptr [rbp - 0x48]
    rax = t124;

    // 0x142a723a6: adc rdx, qword ptr [rbp - 0x40]
    rdx = t125;

    // 0x142a723aa: mov r10, qword ptr [rbp - 0x120]
    r10 = v4910;

    // 0x142a723b1: mov r11, qword ptr [rbp - 0x108]
    r11 = v5043;

    // 0x142a723ce: mov r15, qword ptr [rbp - 0x158]
    r15 = v3106;

    // 0x142a723d5: mov r12, qword ptr [rbp - 0x70]
    r12 = v4687;

    // 0x142a723d9: sub r15, r12
    r15 = v7434;

    // 0x142a723dc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6228;

    // 0x142a723e0: imul rsi, r15
    rsi = t126;

    // 0x142a723e4: sub r10, r12
    r10 = v7427;

    // 0x142a723e7: sub r10, rsi
    r10 = t127;

    // 0x142a723f4: add r11, r10
    r11 = t128;

    // 0x142a723f7: lea r10, [rsi + r12]
    r10 = v7448;

    // 0x142a723fb: sub r15, rsi
    r15 = t129;

    // 0x142a723fe: imul r11, r9
    r11 = v7470;

    // 0x142a72402: add r10, r11
    r10 = t130;

    // 0x142a72405: sub r15, r11
    r15 = t131;

    // 0x142a72408: imul r15, qword ptr [rbp - 0x80]
    r15 = t132;

    // 0x142a7240d: add r15, r10
    r15 = t133;

    // 0x142a72410: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5266;

    // 0x142a72417: or r12, qword ptr [rbp - 0x110]
    r12 = t134;

    // 0x142a7241e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2951;

    // 0x142a72425: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5377;

    // 0x142a7243d: or r12, qword ptr [rbp - 0x118]
    r12 = t135;

    // 0x142a72444: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x142a7244b: mov r13, qword ptr [rbp - 0x18]
    r13 = v6060;

    // 0x142a72453: mov r13, qword ptr [rbp - 0x90]
    r13 = v6332;

    // 0x142a72469: mov r8, qword ptr [rbp - 0x98]
    r8 = v6800;

    // 0x142a724a0: setne al
    rax = t136;

    // 0x142a724a3: and al, byte ptr [rbp - 0x78]
    rax = t137;

    // 0x142a724a9: or rax, qword ptr [rbp - 0x88]
    rax = v6365;

    // 0x142a724b0: imul rax, r10
    rax = t138;

    // 0x142a724b7: sub rbx, rax
    rbx = t139;

    // 0x142a724c4: add rcx, rbx
    rcx = t140;

    // 0x142a724c7: add rax, r9
    rax = t141;

    // 0x142a724d4: add rdx, rax
    rdx = t142;

    // 0x142a724d7: mov r10, qword ptr [rbp - 0x58]
    r10 = v6798;

    // 0x142a724df: add rdx, rcx
    rdx = v7728;

    // 0x142a72513: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4283;

    // 0x142a72525: add rax, rdi
    rax = v7800;

    // 0x142a72528: imul rax, qword ptr [rbp - 0x38]
    rax = t143;

    // 0x142a7252d: sub rdi, rax
    rdi = t144;

    // 0x142a7253a: lea rdx, [rdi + r8]
    rdx = t145;

    // 0x142a72543: sub rdi, rdx
    rdi = v7814;

    // 0x142a72550: add rsi, rdi
    rsi = t146;

    // 0x142a72553: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7840;

    // 0x142a7255c: sub rdi, rsi
    rdi = t147;

    // 0x142a7255f: add r8, rdi
    r8 = t148;

    // 0x142a72562: imul r8, qword ptr [rbp - 0x20]
    r8 = t149;

    // 0x142a72567: sub rdi, r8
    rdi = t150;

    // 0x142a7256a: mov r9, rdi
    r9 = v7876;

    // 0x142a72577: add rdi, r9
    rdi = t151;

    // 0x142a7257e: add rcx, qword ptr [rbp - 0xd8]
    rcx = v3028;

    // 0x142a72585: add rcx, rax
    rcx = t152;

    // 0x142a72588: add rcx, rdx
    rcx = v7908;

    // 0x142a7258b: add rcx, rsi
    rcx = t153;

    // 0x142a7258e: add rcx, r8
    rcx = t154;

    // 0x142a72591: add rcx, rdi
    rcx = v7932;

    // 0x142a72594: add rcx, qword ptr [rbp - 0x18]
    rcx = t155;

    // 0x142a725a2: add rax, rcx
    rax = t156;

    // 0x142a725ac: pop rbp
    rbp = v2057;

    // 0x1403c9e52: mov rsp, r12
    rsp = v7552;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7567;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6415;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6622;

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
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7602;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7015;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7204;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t157;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7512;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8049;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7992;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7992;

    // 0x1401b0898: imul rdx, rax
    rdx = t158;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8123;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t159;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8123;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t160;

    // 0x1401b08aa: shr rbx, cl
    rbx = t161;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t162;

    // 0x1401b08b0: imul rbx, rax
    rbx = t163;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t164;

    // 0x1401b08c1: imul rax, rbx
    rax = t165;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t166;

    // 0x1401b08d2: xor rcx, rax
    rcx = t167;

    // 0x1401b08df: imul rax, rbx
    rax = t168;

    // 0x1401b08ed: xor r8, rax
    r8 = t169;

    // 0x1401b08fa: imul rax, rbx
    rax = t170;

    // 0x1401b0905: sub r9, rax
    r9 = t171;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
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
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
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
    *(uint8_t*)0x7fff001fee97 = t186;
    *(uint8_t*)0x7fff001fee96 = t187;
    *(uint8_t*)0x7fff001fee95 = t188;
    *(uint8_t*)0x7fff001fee94 = t189;
    *(uint8_t*)0x7fff001fee93 = t190;
    *(uint8_t*)0x7fff001fee92 = t191;
    *(uint8_t*)0x7fff001fee91 = t192;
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
    *(uint8_t*)0x7fff001feecf = t193;
    *(uint8_t*)0x7fff001feece = t194;
    *(uint8_t*)0x7fff001feecd = t195;
    *(uint8_t*)0x7fff001feecc = t196;
    *(uint8_t*)0x7fff001feecb = t197;
    *(uint8_t*)0x7fff001feeca = t198;
    *(uint8_t*)0x7fff001feec9 = t199;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001fef2f = t207;
    *(uint8_t*)0x7fff001fef2e = t208;
    *(uint8_t*)0x7fff001fef2d = t209;
    *(uint8_t*)0x7fff001fef2c = t210;
    *(uint8_t*)0x7fff001fef2b = t211;
    *(uint8_t*)0x7fff001fef2a = t212;
    *(uint8_t*)0x7fff001fef29 = t213;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t214;
    *(uint8_t*)0x7fff001fef3e = t215;
    *(uint8_t*)0x7fff001fef3d = t216;
    *(uint8_t*)0x7fff001fef3c = t217;
    *(uint8_t*)0x7fff001fef3b = t218;
    *(uint8_t*)0x7fff001fef3a = t219;
    *(uint8_t*)0x7fff001fef39 = t220;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t221;
    *(uint8_t*)0x7fff001fef46 = t222;
    *(uint8_t*)0x7fff001fef45 = t223;
    *(uint8_t*)0x7fff001fef44 = t224;
    *(uint8_t*)0x7fff001fef43 = t225;
    *(uint8_t*)0x7fff001fef42 = t226;
    *(uint8_t*)0x7fff001fef41 = t227;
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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef97 = t235;
    *(uint8_t*)0x7fff001fef96 = t236;
    *(uint8_t*)0x7fff001fef95 = t237;
    *(uint8_t*)0x7fff001fef94 = t238;
    *(uint8_t*)0x7fff001fef93 = t239;
    *(uint8_t*)0x7fff001fef92 = t240;
    *(uint8_t*)0x7fff001fef91 = t241;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t242;
    *(uint8_t*)0x7fff001fef9e = t243;
    *(uint8_t*)0x7fff001fef9d = t244;
    *(uint8_t*)0x7fff001fef9c = t245;
    *(uint8_t*)0x7fff001fef9b = t246;
    *(uint8_t*)0x7fff001fef9a = t247;
    *(uint8_t*)0x7fff001fef99 = t248;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t249;
    *(uint8_t*)0x7fff001fefb6 = t250;
    *(uint8_t*)0x7fff001fefb5 = t251;
    *(uint8_t*)0x7fff001fefb4 = t252;
    *(uint8_t*)0x7fff001fefb3 = t253;
    *(uint8_t*)0x7fff001fefb2 = t254;
    *(uint8_t*)0x7fff001fefb1 = t255;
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

    // 0x140412aa6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426efefd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426eff0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a71546: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a71561: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x142a715a2: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2825;

    // 0x142a715b2: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x52031b94eb817d24;

    // 0x142a715b9: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2883;

    // 0x142a715c4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142a715de: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xfd;
    *(uint8_t*)0x7fff001fed66 = 0x4b;
    *(uint8_t*)0x7fff001fed65 = 0x56;
    *(uint8_t*)0x7fff001fed64 = 0x5f;
    *(uint8_t*)0x7fff001fed63 = 0xa7;
    *(uint8_t*)0x7fff001fed62 = 0x1a;
    *(uint8_t*)0x7fff001fed61 = 0xdf;
    *(uint64_t*)0x7fff001fed60 = v2951;

    // 0x142a715f1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t256;
    *(uint8_t*)0x7fff001feda6 = t257;
    *(uint8_t*)0x7fff001feda5 = t258;
    *(uint8_t*)0x7fff001feda4 = t259;
    *(uint8_t*)0x7fff001feda3 = t260;
    *(uint8_t*)0x7fff001feda2 = t261;
    *(uint8_t*)0x7fff001feda1 = t262;
    *(uint64_t*)0x7fff001feda0 = v2976;

    // 0x142a715fd: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t263;
    *(uint8_t*)0x7fff001fedae = t264;
    *(uint8_t*)0x7fff001fedad = t265;
    *(uint8_t*)0x7fff001fedac = t266;
    *(uint8_t*)0x7fff001fedab = t267;
    *(uint8_t*)0x7fff001fedaa = t268;
    *(uint8_t*)0x7fff001feda9 = t269;
    *(uint64_t*)0x7fff001feda8 = v2989;

    // 0x142a71609: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3002;

    // 0x142a71612: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t270;
    *(uint8_t*)0x7fff001fed06 = t271;
    *(uint8_t*)0x7fff001fed05 = t272;
    *(uint8_t*)0x7fff001fed04 = t273;
    *(uint8_t*)0x7fff001fed03 = t274;
    *(uint8_t*)0x7fff001fed02 = t275;
    *(uint8_t*)0x7fff001fed01 = t276;
    *(uint64_t*)0x7fff001fed00 = v3015;

    // 0x142a71621: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3028;

    // 0x142a71630: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t277;
    *(uint8_t*)0x7fff001fed9e = t278;
    *(uint8_t*)0x7fff001fed9d = t279;
    *(uint8_t*)0x7fff001fed9c = t280;
    *(uint8_t*)0x7fff001fed9b = t281;
    *(uint8_t*)0x7fff001fed9a = t282;
    *(uint8_t*)0x7fff001fed99 = t283;
    *(uint64_t*)0x7fff001fed98 = v3041;

    // 0x142a7163f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t284;
    *(uint8_t*)0x7fff001fed6e = t285;
    *(uint8_t*)0x7fff001fed6d = t286;
    *(uint8_t*)0x7fff001fed6c = t287;
    *(uint8_t*)0x7fff001fed6b = t288;
    *(uint8_t*)0x7fff001fed6a = t289;
    *(uint8_t*)0x7fff001fed69 = t290;
    *(uint64_t*)0x7fff001fed68 = v3054;

    // 0x142a7164e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t291;
    *(uint8_t*)0x7fff001fed86 = t292;
    *(uint8_t*)0x7fff001fed85 = t293;
    *(uint8_t*)0x7fff001fed84 = t294;
    *(uint8_t*)0x7fff001fed83 = t295;
    *(uint8_t*)0x7fff001fed82 = t296;
    *(uint8_t*)0x7fff001fed81 = t297;
    *(uint64_t*)0x7fff001fed80 = v3067;

    // 0x142a7165d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3080;

    // 0x142a7166c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3093;

    // 0x142a7167b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t298;
    *(uint8_t*)0x7fff001fecde = t299;
    *(uint8_t*)0x7fff001fecdd = t300;
    *(uint8_t*)0x7fff001fecdc = t301;
    *(uint8_t*)0x7fff001fecdb = t302;
    *(uint8_t*)0x7fff001fecda = t303;
    *(uint8_t*)0x7fff001fecd9 = t304;
    *(uint64_t*)0x7fff001fecd8 = v3106;

    // 0x142a71701: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3238;

    // 0x142a71737: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3214;

    // 0x142a71748: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3331;

    // 0x142a71770: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x142a71786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3260;

    // 0x142a717bc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3466;

    // 0x142a717c8: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x142a717d0: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x142a717de: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2925;

    // 0x142a7180b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3583;

    // 0x142a71875: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3697;

    // 0x142a71885: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3667;

    // 0x142a71895: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x142a718a9: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a718cc: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a718d5: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a718e3: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a71aa5: mov r13d, esi
    *(bytes<0>*)<sym> = t305;

    // 0x142a71aa8: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t306;

    // 0x142a71b5c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4672;

    // 0x142a71b71: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4687;

    // 0x142a71b80: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4283;

    // 0x142a71ba9: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4765;

    // 0x142a71bb4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v4786;

    // 0x142a71bc2: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0xd0;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0xc6;
    *(uint8_t*)0x7fff001fed74 = 0x3;
    *(uint8_t*)0x7fff001fed73 = 0x36;
    *(uint8_t*)0x7fff001fed72 = 0x65;
    *(uint8_t*)0x7fff001fed71 = 0xb4;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x142a71bcc: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xf3;
    *(uint8_t*)0x7fff001fed36 = 0x69;
    *(uint8_t*)0x7fff001fed35 = 0xc5;
    *(uint8_t*)0x7fff001fed34 = 0xe5;
    *(uint8_t*)0x7fff001fed33 = 0xd2;
    *(uint8_t*)0x7fff001fed32 = 0xe1;
    *(uint8_t*)0x7fff001fed31 = 0xf4;
    *(uint64_t*)0x7fff001fed30 = v4814;

    // 0x142a71be2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xd8;
    *(uint8_t*)0x7fff001fedee = 0xde;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0x4b;
    *(uint8_t*)0x7fff001fedeb = 0xa9;
    *(uint8_t*)0x7fff001fedea = 0x90;
    *(uint8_t*)0x7fff001fede9 = 0xad;
    *(uint64_t*)0x7fff001fede8 = v4841;

    // 0x142a71bea: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4860;

    // 0x142a71c12: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xec;
    *(uint64_t*)0x7fff001fed10 = v4910;

    // 0x142a71c82: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5043;

    // 0x142a71caa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t307;
    *(uint8_t*)0x7fff001fed1e = t308;
    *(uint8_t*)0x7fff001fed1d = t309;
    *(uint8_t*)0x7fff001fed1c = t310;
    *(uint8_t*)0x7fff001fed1b = t311;
    *(uint8_t*)0x7fff001fed1a = t312;
    *(uint8_t*)0x7fff001fed19 = t313;
    *(uint64_t*)0x7fff001fed18 = v5075;

    // 0x142a71cb4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t314;
    *(uint8_t*)0x7fff001fee2f = t314;

    // 0x142a71ce6: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4607;

    // 0x142a71d01: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t315;
    *(uint8_t*)0x7fff001fed26 = t316;
    *(uint8_t*)0x7fff001fed25 = t317;
    *(uint8_t*)0x7fff001fed24 = t318;
    *(uint8_t*)0x7fff001fed23 = t319;
    *(uint8_t*)0x7fff001fed22 = t320;
    *(uint8_t*)0x7fff001fed21 = t321;
    *(uint64_t*)0x7fff001fed20 = v5172;

    // 0x142a71d0c: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t322;
    *(uint8_t*)0x7fff001fee2e = t322;

    // 0x142a71d3f: mov eax, r9d
    *(bytes<0>*)<sym> = t323;

    // 0x142a71d51: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t324;
    *(uint8_t*)0x7fff001fed3e = t325;
    *(uint8_t*)0x7fff001fed3d = t326;
    *(uint8_t*)0x7fff001fed3c = t327;
    *(uint8_t*)0x7fff001fed3b = t328;
    *(uint8_t*)0x7fff001fed3a = t329;
    *(uint8_t*)0x7fff001fed39 = t330;
    *(uint64_t*)0x7fff001fed38 = v5266;

    // 0x142a71d60: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t331;
    *(uint32_t*)0x7fff001fed90 = t332;

    // 0x142a71d66: movzx r12d, al
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x142a71d6a: and r12d, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x142a71d6d: or r12d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t336;

    // 0x142a71d71: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t337;
    *(uint8_t*)0x7fff001fedfe = t338;
    *(uint8_t*)0x7fff001fedfd = t339;
    *(uint8_t*)0x7fff001fedfc = t340;
    *(uint8_t*)0x7fff001fedfb = t341;
    *(uint8_t*)0x7fff001fedfa = t342;
    *(uint8_t*)0x7fff001fedf9 = t343;
    *(uint64_t*)0x7fff001fedf8 = v5308;

    // 0x142a71da9: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x6d;
    *(uint8_t*)0x7fff001fed46 = 0x15;
    *(uint8_t*)0x7fff001fed45 = 0xbc;
    *(uint8_t*)0x7fff001fed44 = 0x4a;
    *(uint8_t*)0x7fff001fed43 = 0x21;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0xda;
    *(uint64_t*)0x7fff001fed40 = v5377;

    // 0x142a71e65: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5562;

    // 0x142a71e86: movzx eax, r15b
    *(bytes<0>*)<sym> = t344;
    *(bytes<0>*)<sym> = t345;

    // 0x142a71e8a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t346;
    *(uint8_t*)0x7fff001fee16 = t347;
    *(uint8_t*)0x7fff001fee15 = t348;
    *(uint8_t*)0x7fff001fee14 = t349;
    *(uint8_t*)0x7fff001fee13 = t350;
    *(uint8_t*)0x7fff001fee12 = t351;
    *(uint8_t*)0x7fff001fee11 = t352;
    *(uint64_t*)0x7fff001fee10 = v5622;

    // 0x142a71ea1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa63aae7080dfcd55;

    // 0x142a71eaa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5663;

    // 0x142a71eec: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33f3329c28808470;

    // 0x142a71efe: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142a71f59: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfe1d53661ee57830;

    // 0x142a71f62: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142a71fdf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t353;
    *(uint8_t*)0x7fff001fee1e = t354;
    *(uint8_t*)0x7fff001fee1d = t355;
    *(uint8_t*)0x7fff001fee1c = t356;
    *(uint8_t*)0x7fff001fee1b = t357;
    *(uint8_t*)0x7fff001fee1a = t358;
    *(uint8_t*)0x7fff001fee19 = t359;
    *(uint64_t*)0x7fff001fee18 = v6060;

    // 0x142a7200d: cmp rax, rsi
    *(bytes<0>*)<sym> = v6092;

    // 0x142a72024: cmp rax, rdx
    *(bytes<0>*)<sym> = v6092;

    // 0x142a7202e: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6166;

    // 0x142a7205b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t341;
    *(uint8_t*)0x7fff001fedca = t342;
    *(uint8_t*)0x7fff001fedc9 = t343;
    *(uint64_t*)0x7fff001fedc8 = v6228;

    // 0x142a7208b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t364;
    *(uint8_t*)0x7fff001fedb6 = t365;
    *(uint8_t*)0x7fff001fedb5 = t366;
    *(uint8_t*)0x7fff001fedb4 = t367;
    *(uint8_t*)0x7fff001fedb3 = t350;
    *(uint8_t*)0x7fff001fedb2 = t351;
    *(uint8_t*)0x7fff001fedb1 = t352;
    *(uint64_t*)0x7fff001fedb0 = v6310;

    // 0x142a72096: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v6332;

    // 0x142a720b4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t375;
    *(uint8_t*)0x7fff001fedae = t376;
    *(uint8_t*)0x7fff001fedad = t377;
    *(uint8_t*)0x7fff001fedac = t378;
    *(uint8_t*)0x7fff001fedab = t350;
    *(uint8_t*)0x7fff001fedaa = t351;
    *(uint8_t*)0x7fff001feda9 = t352;
    *(uint64_t*)0x7fff001feda8 = v6365;

    // 0x142a721e4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t379;
    *(uint8_t*)0x7fff001fed9e = t380;
    *(uint8_t*)0x7fff001fed9d = t381;
    *(uint8_t*)0x7fff001fed9c = t382;
    *(uint8_t*)0x7fff001fed9b = t383;
    *(uint8_t*)0x7fff001fed9a = t384;
    *(uint8_t*)0x7fff001fed99 = t385;
    *(uint64_t*)0x7fff001fed98 = v6800;

    // 0x142a72275: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6798;

    // 0x142a72369: mov esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t332;

    // 0x142a7237a: mov r10d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x142a723b8: movups xmmword ptr [r11 + r10], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0xd8;
    *(uint8_t*)0x7fff001fecb6 = 0xde;
    *(uint8_t*)0x7fff001fecb5 = 0xf7;
    *(uint8_t*)0x7fff001fecb4 = 0x4b;
    *(uint8_t*)0x7fff001fecb3 = 0xa9;
    *(uint8_t*)0x7fff001fecb2 = 0x90;
    *(uint8_t*)0x7fff001fecb1 = 0xad;
    *(uint128_t*)0x7fff001fecb0 = 0xd8def74ba990ad72;

    // 0x142a7244f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v7554;

    // 0x142a7245a: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v7567;

    // 0x142a7245f: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v6415;

    // 0x142a72464: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v6622;

    // 0x142a72470: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
    *(uint64_t*)0x7fff001fef40 = v7602;

    // 0x142a72478: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
    *(uint64_t*)0x7fff001fef60 = v7015;

    // 0x142a72480: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t429;
    *(uint8_t*)0x7fff001fef9e = t430;
    *(uint8_t*)0x7fff001fef9d = t431;
    *(uint8_t*)0x7fff001fef9c = t432;
    *(uint8_t*)0x7fff001fef9b = t433;
    *(uint8_t*)0x7fff001fef9a = t434;
    *(uint8_t*)0x7fff001fef99 = t435;
    *(uint64_t*)0x7fff001fef98 = v7204;

    // 0x142a72488: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t436;
    *(uint8_t*)0x7fff001fefae = t437;
    *(uint8_t*)0x7fff001fefad = t438;
    *(uint8_t*)0x7fff001fefac = t439;
    *(uint8_t*)0x7fff001fefab = t440;
    *(uint8_t*)0x7fff001fefaa = t441;
    *(uint8_t*)0x7fff001fefa9 = t442;
    *(uint64_t*)0x7fff001fefa8 = v7394;

    // 0x142a72490: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t443;
    *(uint8_t*)0x7fff001fefa6 = t444;
    *(uint8_t*)0x7fff001fefa5 = t445;
    *(uint8_t*)0x7fff001fefa4 = t446;
    *(uint8_t*)0x7fff001fefa3 = t447;
    *(uint8_t*)0x7fff001fefa2 = t448;
    *(uint8_t*)0x7fff001fefa1 = t449;
    *(uint64_t*)0x7fff001fefa0 = v7386;

    // 0x142a72498: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t450;
    *(uint8_t*)0x7fff001fefb6 = t451;
    *(uint8_t*)0x7fff001fefb5 = t452;
    *(uint8_t*)0x7fff001fefb4 = t453;
    *(uint8_t*)0x7fff001fefb3 = t454;
    *(uint8_t*)0x7fff001fefb2 = t455;
    *(uint8_t*)0x7fff001fefb1 = t456;
    *(uint64_t*)0x7fff001fefb0 = v7512;

    // 0x142a724e2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v7742;

    // 0x142a724f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7763;

    // 0x1403c9e55: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c9e5a;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t464;

    // 0x1403c9e62: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9e66;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t465;
    *(uint8_t*)0x7fff001feff6 = t466;
    *(uint8_t*)0x7fff001feff5 = t467;
    *(uint8_t*)0x7fff001feff4 = t468;
    *(uint8_t*)0x7fff001feff3 = t469;
    *(uint8_t*)0x7fff001feff2 = t470;
    *(uint8_t*)0x7fff001feff1 = t471;
    *(uint64_t*)0x7fff001feff0 = v8012;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t472;
    *(uint8_t*)0x7fff001fefee = t473;
    *(uint8_t*)0x7fff001fefed = t474;
    *(uint8_t*)0x7fff001fefec = t475;
    *(uint8_t*)0x7fff001fefeb = t476;
    *(uint8_t*)0x7fff001fefea = t477;
    *(uint8_t*)0x7fff001fefe9 = t478;
    *(uint64_t*)0x7fff001fefe8 = v8044;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t479;
    *(uint8_t*)0x7fff001fefe6 = t480;
    *(uint8_t*)0x7fff001fefe5 = t481;
    *(uint8_t*)0x7fff001fefe4 = t482;
    *(uint8_t*)0x7fff001fefe3 = t483;
    *(uint8_t*)0x7fff001fefe2 = t484;
    *(uint8_t*)0x7fff001fefe1 = t485;
    *(uint64_t*)0x7fff001fefe0 = v8042;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xe588459fae122e78: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t486;
    *(uint8_t*)0xa9e7feb8f7faacba = t486;

    // 0xe588459fae122e7a: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t487;
    *(uint8_t*)0xa9e7feb8f7faacba = t487;

    // 0xe588459fae122e7c: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t488;
    *(uint8_t*)0xa9e7feb8f7faacba = t488;

    // 0xe588459fae122e7e: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t489;
    *(uint8_t*)0xa9e7feb8f7faacba = t489;

    // 0xe588459fae122e80: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t490;
    *(uint8_t*)0xa9e7feb8f7faacba = t490;

    // 0xe588459fae122e82: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t491;
    *(uint8_t*)0xa9e7feb8f7faacba = t491;

    // 0xe588459fae122e84: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t492;
    *(uint8_t*)0xa9e7feb8f7faacba = t492;

    // 0xe588459fae122e86: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t493;
    *(uint8_t*)0xa9e7feb8f7faacba = t493;

    // 0xe588459fae122e88: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t494;
    *(uint8_t*)0xa9e7feb8f7faacba = t494;

    // 0xe588459fae122e8a: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t495;
    *(uint8_t*)0xa9e7feb8f7faacba = t495;

    // 0xe588459fae122e8c: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t496;
    *(uint8_t*)0xa9e7feb8f7faacba = t496;

    // 0xe588459fae122e8e: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t497;
    *(uint8_t*)0xa9e7feb8f7faacba = t497;

    // 0xe588459fae122e90: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t498;
    *(uint8_t*)0xa9e7feb8f7faacba = t498;

    // 0xe588459fae122e92: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t499;
    *(uint8_t*)0xa9e7feb8f7faacba = t499;

    // 0xe588459fae122e94: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t500;
    *(uint8_t*)0xa9e7feb8f7faacba = t500;

    // 0xe588459fae122e96: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t501;
    *(uint8_t*)0xa9e7feb8f7faacba = t501;

    // 0xe588459fae122e98: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t502;
    *(uint8_t*)0xa9e7feb8f7faacba = t502;

    // 0xe588459fae122e9a: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t503;
    *(uint8_t*)0xa9e7feb8f7faacba = t503;

    // 0xe588459fae122e9c: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t504;
    *(uint8_t*)0xa9e7feb8f7faacba = t504;

    // 0xe588459fae122e9e: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t505;
    *(uint8_t*)0xa9e7feb8f7faacba = t505;

    // 0xe588459fae122ea0: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t506;
    *(uint8_t*)0xa9e7feb8f7faacba = t506;

    // 0xe588459fae122ea2: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t507;
    *(uint8_t*)0xa9e7feb8f7faacba = t507;

    // 0xe588459fae122ea4: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t508;
    *(uint8_t*)0xa9e7feb8f7faacba = t508;

    // 0xe588459fae122ea6: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t509;
    *(uint8_t*)0xa9e7feb8f7faacba = t509;

    // 0xe588459fae122ea8: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t510;
    *(uint8_t*)0xa9e7feb8f7faacba = t510;

    // 0xe588459fae122eaa: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t511;
    *(uint8_t*)0xa9e7feb8f7faacba = t511;

    // 0xe588459fae122eac: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t512;
    *(uint8_t*)0xa9e7feb8f7faacba = t512;

    // 0xe588459fae122eae: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t513;
    *(uint8_t*)0xa9e7feb8f7faacba = t513;

    // 0xe588459fae122eb0: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t514;
    *(uint8_t*)0xa9e7feb8f7faacba = t514;

    // 0xe588459fae122eb2: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t515;
    *(uint8_t*)0xa9e7feb8f7faacba = t515;

    // 0xe588459fae122eb4: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t516;
    *(uint8_t*)0xa9e7feb8f7faacba = t516;

    // 0xe588459fae122eb6: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t517;
    *(uint8_t*)0xa9e7feb8f7faacba = t517;

    // 0xe588459fae122eb8: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t518;
    *(uint8_t*)0xa9e7feb8f7faacba = t518;

    // 0xe588459fae122eba: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t519;
    *(uint8_t*)0xa9e7feb8f7faacba = t519;

    // 0xe588459fae122ebc: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t520;
    *(uint8_t*)0xa9e7feb8f7faacba = t520;

    // 0xe588459fae122ebe: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t521;
    *(uint8_t*)0xa9e7feb8f7faacba = t521;

    // 0xe588459fae122ec0: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t522;
    *(uint8_t*)0xa9e7feb8f7faacba = t522;

    // 0xe588459fae122ec2: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t523;
    *(uint8_t*)0xa9e7feb8f7faacba = t523;

    // 0xe588459fae122ec4: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t524;
    *(uint8_t*)0xa9e7feb8f7faacba = t524;

    // 0xe588459fae122ec6: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t525;
    *(uint8_t*)0xa9e7feb8f7faacba = t525;

    // 0xe588459fae122ec8: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t526;
    *(uint8_t*)0xa9e7feb8f7faacba = t526;

    // 0xe588459fae122eca: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t527;
    *(uint8_t*)0xa9e7feb8f7faacba = t527;

    // 0xe588459fae122ecc: add byte ptr [rax], al
    *(uint8_t*)0xa9e7feb8f7faacba = t528;
    *(uint8_t*)0xa9e7feb8f7faacba = t528;
```
