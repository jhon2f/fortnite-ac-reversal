# Devirtualized pseudocode — chain bdll_1803d4b26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d4b26` |
| seed | `0xd2f535b72741c6f8` |
| insns_emulated | `4000` |
| expected_insns | `737` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180670aae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3605 |
| raw mem_writes | 3529 |
| stmts after lifting | 7134 |
| constant-only writes before fold | 4362 |
| constant-only writes after fold  | 4362 |
| byte-stores coalesced | 379 |
| stmts killed by DCE | 3612 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fecd0
   rip = 0x180670ab6
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2794)
    t2 = (v2883 - v2818)
    t3 = (v2895 + v2887)
    t4 = (v2818 + v2873)
    t5 = (v2917 + v2905)
    t6 = (v3293 - v3258)
    t7 = (v3303 + v3295)
    t8 = (v3258 + v2919)
    t9 = (v3339 + v3324)
   t10 = (v2885 + v3368)
   t11 = (v3410 + v2919)
   t12 = (v3412 + v3357)
   t13 = (v3951 ^ v3949)
   t14 = (v3953 * v3949)
   t15 = (v3964 >> 0x3c)
   t16 = (v3973 >> 0x20)
   t17 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t18 = (v3982 ^ v3960)
   t19 = (v3997 * v3949)
   t20 = (v4010 ^ v4008)
   t21 = (v4012 * v4008)
   t22 = (v4023 >> 0x3c)
   t23 = (v4032 >> 0x20)
   t24 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t25 = (v4041 ^ v4019)
   t26 = (v4048 * v4008)
   t27 = (v4055 ^ v4004)
   t28 = concat(0x0, ((v4119 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4123)
   t30 = (v4135 ^ v4133)
   t31 = (v4137 * v4133)
   t32 = (v4148 >> 0x3c)
   t33 = (v4157 >> 0x20)
   t34 = (v4159 >> (zext<64>(extract<7:0>(v4150)) & 0x3f))
   t35 = (v4166 ^ v4144)
   t36 = (v4173 * v4133)
   t37 = (v4180 ^ v4004)
   t38 = concat(0x0, ((v4206 == 1) ? 0x1 : 0x0))
   t39 = (v4219 ^ v4217)
   t40 = (v4221 * v4217)
   t41 = (v4232 >> 0x3c)
   t42 = (v4241 >> 0x20)
   t43 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t44 = (v4250 ^ v4228)
   t45 = (v4257 * v4217)
   t46 = (v4264 ^ v4004)
   t47 = concat(0x0, ((v4283 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4296)
   t49 = concat(extract<63:8>(v4297), (((v4206 == 1) ? 0x1 : 0x0) & ((v4119 == 1) ? 0x1 : 0x0)))
   t50 = zext<?>(v4306)
   t51 = (v3947 ^ v4316)
   t52 = (v4318 * v4316)
   t53 = (v4329 >> 0x3c)
   t54 = (v4338 >> 0x20)
   t55 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
   t56 = zext<?>(v4355)
   t57 = zext<?>(v4358)
   t58 = (v4347 ^ v4325)
   t59 = (v4377 * v4316)
   t60 = (v4384 ^ v4004)
   t61 = (v4406 - v3989)
   t62 = (v4421 - v4093)
   t63 = (v4448 + v4440)
   t64 = (v4450 * v4359)
   t65 = (v4093 + v4462)
   t66 = (v4625 + v4408)
   t67 = (v4635 - v4627)
   t68 = (v5130 - v4458)
   t69 = (v5138 - v4658)
   t70 = (v5154 + v5146)
   t71 = (v4627 + v4690)
   t72 = (v5164 + v4658)
   t73 = (v5180 + v5172)
   t74 = (v5315 * v5323)
   t75 = (v5323 | v5288)
   t76 = (v5351 + v5371)
   t77 = (v5375 - v5373)
   t78 = (v5377 + v5407)
   t79 = (v5415 - v5373)
   t80 = (v5417 + v5438)
   t81 = (v5305 - v5325)
   t82 = (v5504 + v5496)
   t83 = (v5496 - v5516)
   t84 = (v5539 + v5531)
   t85 = (v5469 | v5340)
   t86 = (v5567 | v5340)
   t87 = (v5630 + v5371)
   t88 = (v5632 + v5623)
   t89 = (v5650 - v5648)
   t90 = (v5652 * v5560)
   t91 = zext<?>(v5681)
   t92 = (v5682 - v5648)
   t93 = (v5689 - v5660)
   t94 = (v5660 + v5648)
   t95 = (v5713 + v5705)
   t96 = (v5749 + v5438)
   t97 = (v5751 - v5759)
   t98 = (v5761 * v5583)
   t99 = (v5648 - v2919)
  t100 = (v5438 + v5775)
  t101 = (v5783 - v5351)
  t102 = (v5799 + v5373)
  t103 = (v5791 - v5759)
  t104 = (v5817 + v5759)
  t105 = (v5809 - v5773)
  t106 = (v5825 + v5773)
  t107 = (v5841 + v5849)
  t108 = (v5876 * v5560)
  t109 = (v5640 >> 0x7)
  t110 = (v5914 - v5884)
  t111 = (v5930 + v5884)
  t112 = (v5961 + v5963)
  t113 = (v5612 | v5560)
  t114 = (v5973 * v5965)
  t115 = (v5980 + v5801)
  t116 = (v5775 + v3368)
  t117 = (v6011 * v6003)
  t118 = (v6018 + v3420)
  t119 = zext<?>(v6061)
  t120 = zext<?>(v6064)
  t121 = zext<?>(v6081)
  t122 = zext<?>(v6084)
  t123 = zext<?>(v6092)
  t124 = (v6104 + v4388)
  t125 = zext<?>(v6142)
  t126 = zext<?>(v6145)
  t127 = zext<?>(v6154)
  t128 = zext<?>(v6159)
  t129 = zext<?>(v6188)
  t130 = (v6112 >> 0x20)
  t131 = zext<?>(v6252)
  t132 = zext<?>(v6261)
  t133 = zext<?>(v6266)
  t134 = zext<?>(v6277)
  t135 = (v6416 + v5325)
  t136 = (v6424 + v5516)
  t137 = (v6448 + v6440)
  t138 = (v6450 + v5194)
  t139 = (v6668 * v6666)
  t140 = (v6674 >> 0x20)
  t141 = (v6683 >> 0x3c)
  t142 = (v6676 >> (zext<64>(extract<7:0>(v6685)) & 0x3f))
  t143 = (v6662 << 0x7)
  t144 = (v6699 | v6498)
  t145 = (v7616 - v7559)
  t146 = (v7618 - v7565)
  t147 = (v7645 + v7637)
  t148 = (v7565 + v7559)
  t149 = (v8077 - v7559)
  t150 = (v8124 + v8098)
  t151 = (v8124 + v7618)
  t152 = (v8347 - v8343)
  t153 = (v8070 + v7559)
  t154 = (v8363 + v8343)
  t155 = (v9391 - v9384)
  t156 = (v9393 + v9401)
  t157 = (v9417 - v9413)
  t158 = (v9419 - v9384)
  t159 = (v9427 + v9401)
  t160 = (v9512 - v9514)
  t161 = (v9559 - v9413)
  t162 = (v9384 + v7559)
  t163 = (v9575 + v9413)
  t164 = (v11489 * v11491)
  t165 = (v11493 - v11481)
  t166 = (v11491 - v11481)
  t167 = (v11511 - v11507)
  t168 = (v11507 + v11481)
  t169 = (v11756 - v11749)
  t170 = (v11781 - v11749)
  t171 = (v11749 + v11777)
  t172 = (v11783 - v11777)
  t173 = (v11967 * v11969)
  t174 = (v11971 + v11977)
  t175 = (v11969 + v11977)
  t176 = (v11999 - v11993)
  t177 = (v12030 - v11993)
  t178 = (v12054 + v12046)
  t179 = (v12064 + v11993)
  t180 = (v12167 - v12139)
  t181 = (v12196 + v12177)
  t182 = (v12226 * v12228)
  t183 = (v12228 - v12234)
  t184 = (v12230 - v12234)
  t185 = (v12234 + v12262)
  t186 = (v12266 - v12262)
  t187 = (v12236 - v12262)
  t188 = (v12333 - v12331)
  t189 = (v12335 + v12115)
  t190 = (v12351 + v12343)
  t191 = (v13386 - v13320)
  t192 = (v13396 - v13326)
  t193 = (v13406 + v13398)
  t194 = (v13326 + v13320)
  t195 = (v13557 - v13550)
  t196 = (v13567 + v13559)
  t197 = (v13550 + v13320)
  t198 = (v13608 + v13604)
  t199 = (v13388 - v13854)
  t200 = (v13869 + v13861)
  t201 = (v13854 + v13320)
  t202 = (v13883 + v13879)
  t203 = (v15199 ^ v15195)
  t204 = (v15201 * v15195)
  t205 = (v15212 >> 0x3c)
  t206 = (v15221 >> 0x20)
  t207 = (v15223 >> (zext<64>(extract<7:0>(v15214)) & 0x3f))
  t208 = (v15230 ^ v15208)
  t209 = (v15246 ^ v15244)
  t210 = (v15248 * v15244)
  t211 = (v15259 >> 0x3c)
  t212 = (v15268 >> 0x20)
  t213 = (v15270 >> (zext<64>(extract<7:0>(v15261)) & 0x3f))
  t214 = (v15237 * v15195)
  t215 = (v15277 ^ v15255)
  t216 = (v15288 * v15244)
  t217 = (v15284 ^ v15295)
  t218 = (v15308 ^ v15306)
  t219 = (v15310 * v15306)
  t220 = (v15321 >> 0x3c)
  t221 = (v15330 >> 0x20)
  t222 = (v15332 >> (zext<64>(extract<7:0>(v15323)) & 0x3f))
  t223 = (v15346 ^ v15299)
  t224 = (v15339 ^ v15317)
  t225 = (v15355 * v15306)
  t226 = (v15362 ^ v15295)
  t227 = (v15373 ^ v15366)
  t228 = (v15375 | v15348)
  t229 = (v15391 ^ v15389)
  t230 = (v15393 * v15389)
  t231 = (v15404 >> 0x3c)
  t232 = (v15413 >> 0x20)
  t233 = (v15415 >> (zext<64>(extract<7:0>(v15406)) & 0x3f))
  t234 = (v15422 ^ v15400)
  t235 = (v15429 * v15389)
  t236 = (v15436 ^ v15295)
  t237 = (v15447 ^ v15440)
  t238 = (v15449 | v15382)
  t239 = concat(0x0, ((v15514 == 1) ? 0x1 : 0x0))
  t240 = (v15533 * v15531)
  t241 = (v15529 + v15535)
  t242 = (v15535 + v15197)
  t243 = (v15558 ^ v15579)
  t244 = (v15581 * v15579)
  t245 = (v15592 >> 0x3c)
  t246 = (v15601 >> 0x20)
  t247 = (v15603 >> (zext<64>(extract<7:0>(v15594)) & 0x3f))
  t248 = (v15610 ^ v15588)
  t249 = (v15617 * v15579)
  t250 = (v15624 ^ v15295)
  t251 = (v15669 + v15661)
  t252 = (v15730 * v15732)
  t253 = (v15762 * v15760)
  t254 = (v15772 + v15764)
  t255 = (v15793 + v15779)
  t256 = (v15873 + v15865)
  t257 = (v15905 * v15732)
  t258 = (v15994 - v15976)
  t259 = (v15996 + v16004)
  t260 = (v16029 - v16025)
  t261 = (v16031 - v15976)
  t262 = (v16039 + v16004)
  t263 = (v16097 * v13481)
  t264 = (v16025 + v15976)
  t265 = (v16332 + v16324)
  t266 = (v16401 * v13481)
  t267 = (v16483 - v16481)
  t268 = (v16485 - v16474)
  t269 = (v16503 + v16501)
  t270 = (v16474 + v16481)
  t271 = (v16539 + v16531)
  t272 = (v16541 + v16527)
  t273 = (v16908 - v16895)
  t274 = (v16940 - v16901)
  t275 = (v17011 + v16942)
  t276 = (v18027 - v17980)
  t277 = (v18043 + v18035)
  t278 = (v16901 + v16895)
  t279 = (v18053 + v17980)
  t280 = (v18261 - v18252)
  t281 = (v18271 + v18263)
  t282 = (v18290 - v18283)
  t283 = (v18300 + v18292)
  t284 = (v18749 - v18571)
  t285 = (v18765 + v18757)
  t286 = (v18767 + v18795)
  t287 = (v18252 + v16895)
  t288 = (v18807 + v18571)
  t289 = (v18993 + v18965)
  t290 = (v20087 - v20085)
  t291 = (v20089 + v19085)
  t292 = (v20097 - v20105)
  t293 = (v20107 + v20081)
  t294 = (v20123 + v20085)
  t295 = (v20125 + v20105)
  t296 = (v20179 - v20170)
  t297 = (v20189 + v20181)
  t298 = (v20177 - v20205)
  t299 = (v20220 + v20212)
  t300 = (v20230 - v20199)
  t301 = (v20246 + v20238)
  t302 = (v20248 + v20256)
  t303 = (v20170 + v20085)
  t304 = (v20268 + v20199)
  t305 = (v21525 * v21527)
  t306 = (v21527 * v21564)
  t307 = (v21860 + v21566)
  t308 = (v21867 + v21851)
  t309 = (v22003 + v22015)
  t310 = (v22136 - v22031)
  t311 = (v22258 * v18153)
  t312 = (v22269 - v22031)
  t313 = (v22250 - v22031)
  t314 = (v22299 + v22031)
  t315 = -(v22449)
  t316 = (v22473 - v22463)
  t317 = (v22488 + v22480)
  t318 = zext<?>(v22540)
  t319 = zext<?>(v22543)
  t320 = (v22551 >> 0x1d)
  t321 = concat(0x0, (((~(v22589) & ~(v22593)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v22597)
  t323 = zext<?>(v22614)
  t324 = (v22606 << 0x1d)
  t325 = (v22544 | v22622)
  t326 = (v22553 >> 0x3a)
  t327 = concat(0x0, extract<7:0>(v22636))
  t328 = concat(extract<63:8>(v22668), (((~(v22660) & ~(v22664)) == 1) ? 0x1 : 0x0))
  t329 = concat(extract<63:8>(v22598), ((v22679 == 1) ? 0x1 : 0x0))
  t330 = concat(0x0, ((((~(v22589) & ~(v22593)) == 1) ? 0x1 : 0x0) & ((v22679 == 1) ? 0x1 : 0x0)))
  t331 = concat(0x0, (((((~(v22589) & ~(v22593)) == 1) ? 0x1 : 0x0) & ((v22679 == 1) ? 0x1 : 0x0)) | (((~(v22660) & ~(v22664)) == 1) ? 0x1 : 0x0)))
  t332 = concat(0x0, ((((((~(v22589) & ~(v22593)) == 1) ? 0x1 : 0x0) & ((v22679 == 1) ? 0x1 : 0x0)) | (((~(v22660) & ~(v22664)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22636)))
  t333 = (v22629 & v22705)
  t334 = zext<?>(v22715)
  t335 = (v22716 << 0x3a)
  t336 = (v22707 | v22718)
  t337 = (v22779 - v22521)
  t338 = (v22897 - v22521)
  t339 = (v22914 - v22521)
  t340 = (v22521 + v22791)
  t341 = (v22918 - v22791)
  t342 = (v22926 - v22791)
  t343 = -(v22972)
  t344 = (v23056 * v23052)
  t345 = (v23074 + v23034)
  t346 = (v23098 + v23106)
  t347 = (v23157 * v23054)
  t348 = (v23163 + v23120)
  t349 = (v23228 * v23054)
  t350 = (v23074 - v23120)
  t351 = (v23235 - v23120)
  t352 = (v23220 + v23239)
  t353 = (v23284 + v23239)
  t354 = (v23239 + v23204)
  t355 = (v23406 * v23413)
  t356 = (v23423 * v23419)
  t357 = (v23471 * v23413)
  t358 = (v23477 + v22725)
  t359 = (v23413 * v23449)
  t360 = (v23457 + v23507)
  t361 = (v23497 - v23507)
  t362 = (v23577 * v23421)
  t363 = (v23583 * v23421)
  t364 = (v23652 - v23620)
  t365 = (v23594 + v23666)
  t366 = (v23602 - v23666)
  t367 = (v23703 - v23620)
  t368 = (v23711 - v23620)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2048)
  t391 = extract<55:48>(v2048)
  t392 = extract<47:40>(v2048)
  t393 = extract<39:32>(v2048)
  t394 = extract<31:24>(v2048)
  t395 = extract<23:16>(v2048)
  t396 = extract<15:8>(v2048)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2054)
  t412 = extract<55:48>(v2054)
  t413 = extract<47:40>(v2054)
  t414 = extract<39:32>(v2054)
  t415 = extract<31:24>(v2054)
  t416 = extract<23:16>(v2054)
  t417 = extract<15:8>(v2054)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2247)
  t426 = extract<55:48>(v2247)
  t427 = extract<47:40>(v2247)
  t428 = extract<39:32>(v2247)
  t429 = extract<31:24>(v2247)
  t430 = extract<23:16>(v2247)
  t431 = extract<15:8>(v2247)
  t432 = extract<63:56>(v2058)
  t433 = extract<55:48>(v2058)
  t434 = extract<47:40>(v2058)
  t435 = extract<39:32>(v2058)
  t436 = extract<31:24>(v2058)
  t437 = extract<23:16>(v2058)
  t438 = extract<15:8>(v2058)
  t439 = extract<63:56>(v2053)
  t440 = extract<55:48>(v2053)
  t441 = extract<47:40>(v2053)
  t442 = extract<39:32>(v2053)
  t443 = extract<31:24>(v2053)
  t444 = extract<23:16>(v2053)
  t445 = extract<15:8>(v2053)
  t446 = extract<63:56>(v2057)
  t447 = extract<55:48>(v2057)
  t448 = extract<47:40>(v2057)
  t449 = extract<39:32>(v2057)
  t450 = extract<31:24>(v2057)
  t451 = extract<23:16>(v2057)
  t452 = extract<15:8>(v2057)
  t453 = extract<63:56>(v2961)
  t454 = extract<55:48>(v2961)
  t455 = extract<47:40>(v2961)
  t456 = extract<39:32>(v2961)
  t457 = extract<31:24>(v2961)
  t458 = extract<23:16>(v2961)
  t459 = extract<15:8>(v2961)
  t460 = extract<63:56>(v2919)
  t461 = extract<55:48>(v2919)
  t462 = extract<47:40>(v2919)
  t463 = extract<39:32>(v2919)
  t464 = extract<31:24>(v2919)
  t465 = extract<23:16>(v2919)
  t466 = extract<15:8>(v2919)
  t467 = extract<63:56>(v3395)
  t468 = extract<55:48>(v3395)
  t469 = extract<47:40>(v3395)
  t470 = extract<39:32>(v3395)
  t471 = extract<31:24>(v3395)
  t472 = extract<23:16>(v3395)
  t473 = extract<15:8>(v3395)
  t474 = extract<63:56>(v3420)
  t475 = extract<55:48>(v3420)
  t476 = extract<47:40>(v3420)
  t477 = extract<39:32>(v3420)
  t478 = extract<31:24>(v3420)
  t479 = extract<23:16>(v3420)
  t480 = extract<15:8>(v3420)
  t481 = (v4097 - v4104)
  t482 = extract<31:0>(v4121)
  t483 = ((v4119 == 1) ? 0x1 : 0x0)
  t484 = (v4184 - v4191)
  t485 = extract<31:0>(v4208)
  t486 = (v4268 - v4275)
  t487 = ((v4283 == 1) ? 0x1 : 0x0)
  t488 = extract<31:0>(v4287)
  t489 = (extract<31:0>(v4287) & 0x1)
  t490 = (((v4206 == 1) ? 0x1 : 0x0) & ((v4119 == 1) ? 0x1 : 0x0))
  t491 = zext<?>(v4354)
  t492 = (v4306 & v4355)
  t493 = extract<63:56>(v4359)
  t494 = extract<55:48>(v4359)
  t495 = extract<47:40>(v4359)
  t496 = extract<39:32>(v4359)
  t497 = extract<31:24>(v4358)
  t498 = extract<23:16>(v4358)
  t499 = extract<15:8>(v4358)
  t500 = extract<63:56>(v4388)
  t501 = extract<55:48>(v4388)
  t502 = extract<47:40>(v4388)
  t503 = extract<39:32>(v4388)
  t504 = extract<31:24>(v4388)
  t505 = extract<23:16>(v4388)
  t506 = extract<15:8>(v4388)
  t507 = extract<63:56>(v4458)
  t508 = extract<55:48>(v4458)
  t509 = extract<47:40>(v4458)
  t510 = extract<39:32>(v4458)
  t511 = extract<31:24>(v4458)
  t512 = extract<23:16>(v4458)
  t513 = extract<15:8>(v4458)
  t514 = extract<63:56>(v4692)
  t515 = extract<55:48>(v4692)
  t516 = extract<47:40>(v4692)
  t517 = extract<39:32>(v4692)
  t518 = extract<31:24>(v4692)
  t519 = extract<23:16>(v4692)
  t520 = extract<15:8>(v4692)
  t521 = extract<63:56>(v4705)
  t522 = extract<55:48>(v4705)
  t523 = extract<47:40>(v4705)
  t524 = extract<39:32>(v4705)
  t525 = extract<31:24>(v4705)
  t526 = extract<23:16>(v4705)
  t527 = extract<15:8>(v4705)
  t528 = extract<63:56>(v4718)
  t529 = extract<55:48>(v4718)
  t530 = extract<47:40>(v4718)
  t531 = extract<39:32>(v4718)
  t532 = extract<31:24>(v4718)
  t533 = extract<23:16>(v4718)
  t534 = extract<15:8>(v4718)
  t535 = extract<63:56>(v4731)
  t536 = extract<55:48>(v4731)
  t537 = extract<47:40>(v4731)
  t538 = extract<39:32>(v4731)
  t539 = extract<31:24>(v4731)
  t540 = extract<23:16>(v4731)
  t541 = extract<15:8>(v4731)
  t542 = extract<63:56>(v4744)
  t543 = extract<55:48>(v4744)
  t544 = extract<47:40>(v4744)
  t545 = extract<39:32>(v4744)
  t546 = extract<31:24>(v4744)
  t547 = extract<23:16>(v4744)
  t548 = extract<15:8>(v4744)
  t549 = extract<63:56>(v5194)
  t550 = extract<55:48>(v5194)
  t551 = extract<47:40>(v5194)
  t552 = extract<39:32>(v5194)
  t553 = extract<31:24>(v5194)
  t554 = extract<23:16>(v5194)
  t555 = extract<15:8>(v5194)
  t556 = extract<63:56>(v5325)
  t557 = extract<55:48>(v5325)
  t558 = extract<47:40>(v5325)
  t559 = extract<39:32>(v5325)
  t560 = extract<31:24>(v5325)
  t561 = extract<23:16>(v5325)
  t562 = extract<15:8>(v5325)
  t563 = extract<63:56>(v5377)
  t564 = extract<55:48>(v5377)
  t565 = extract<47:40>(v5377)
  t566 = extract<39:32>(v5377)
  t567 = extract<31:24>(v5377)
  t568 = extract<23:16>(v5377)
  t569 = extract<15:8>(v5377)
  t570 = extract<63:56>(v5373)
  t571 = extract<55:48>(v5373)
  t572 = extract<47:40>(v5373)
  t573 = extract<39:32>(v5373)
  t574 = extract<31:24>(v5373)
  t575 = extract<23:16>(v5373)
  t576 = extract<15:8>(v5373)
  t577 = extract<63:56>(v5417)
  t578 = extract<55:48>(v5417)
  t579 = extract<47:40>(v5417)
  t580 = extract<39:32>(v5417)
  t581 = extract<31:24>(v5417)
  t582 = extract<23:16>(v5417)
  t583 = extract<15:8>(v5417)
  t584 = extract<63:56>(v5454)
  t585 = extract<55:48>(v5454)
  t586 = extract<47:40>(v5454)
  t587 = extract<39:32>(v5454)
  t588 = extract<31:24>(v5454)
  t589 = extract<23:16>(v5454)
  t590 = extract<15:8>(v5454)
  t591 = extract<63:56>(v5516)
  t592 = extract<55:48>(v5516)
  t593 = extract<47:40>(v5516)
  t594 = extract<39:32>(v5516)
  t595 = extract<31:24>(v5516)
  t596 = extract<23:16>(v5516)
  t597 = extract<15:8>(v5516)
  t598 = (0x7f & extract<31:0>(v5640))
  t599 = extract<63:56>(v5725)
  t600 = extract<55:48>(v5725)
  t601 = extract<47:40>(v5725)
  t602 = extract<39:32>(v5725)
  t603 = extract<31:24>(v5725)
  t604 = extract<23:16>(v5725)
  t605 = extract<15:8>(v5725)
  t606 = extract<63:56>(v5717)
  t607 = extract<55:48>(v5717)
  t608 = extract<47:40>(v5717)
  t609 = extract<39:32>(v5717)
  t610 = extract<31:24>(v5717)
  t611 = extract<23:16>(v5717)
  t612 = extract<15:8>(v5717)
  t613 = extract<63:56>(v5853)
  t614 = extract<55:48>(v5853)
  t615 = extract<47:40>(v5853)
  t616 = extract<39:32>(v5853)
  t617 = extract<31:24>(v5853)
  t618 = extract<23:16>(v5853)
  t619 = extract<15:8>(v5853)
  t620 = extract<63:56>(v5942)
  t621 = extract<55:48>(v5942)
  t622 = extract<47:40>(v5942)
  t623 = extract<39:32>(v5942)
  t624 = extract<31:24>(v5942)
  t625 = extract<23:16>(v5942)
  t626 = extract<15:8>(v5942)
  t627 = extract<63:56>(v5984)
  t628 = extract<55:48>(v5984)
  t629 = extract<47:40>(v5984)
  t630 = extract<39:32>(v5984)
  t631 = extract<31:24>(v5984)
  t632 = extract<23:16>(v5984)
  t633 = extract<15:8>(v5984)
  t634 = extract<63:56>(v6022)
  t635 = extract<55:48>(v6022)
  t636 = extract<47:40>(v6022)
  t637 = extract<39:32>(v6022)
  t638 = extract<31:24>(v6022)
  t639 = extract<23:16>(v6022)
  t640 = extract<15:8>(v6022)
  t641 = (v6061 & extract<31:0>(v4287))
  t642 = (v6081 & 0x1)
  t643 = (v6084 & v6064)
  t644 = extract<31:0>(v6112)
  t645 = (v6142 - 0xa1d831a)
  t646 = (v6145 * v6092)
  t647 = (v6154 + 0xa1d831a)
  t648 = (0xf171602c - v6159)
  t649 = extract<31:24>(v6159)
  t650 = extract<23:16>(v6159)
  t651 = extract<15:8>(v6159)
  t652 = (extract<31:0>(v6245) - 0x7bedf2b7)
  t653 = (v6252 * v6092)
  t654 = (v6261 + 0x7bedf2b7)
  t655 = (0x9699322c - v6266)
  t656 = extract<31:24>(v6266)
  t657 = extract<23:16>(v6266)
  t658 = extract<15:8>(v6266)
  t659 = extract<63:56>(v6514)
  t660 = extract<55:48>(v6514)
  t661 = extract<47:40>(v6514)
  t662 = extract<39:32>(v6514)
  t663 = extract<31:24>(v6514)
  t664 = extract<23:16>(v6514)
  t665 = extract<15:8>(v6514)
  t666 = extract<63:56>(v6518)
  t667 = extract<55:48>(v6518)
  t668 = extract<47:40>(v6518)
  t669 = extract<31:24>(v6518)
  t670 = extract<23:16>(v6518)
  t671 = extract<15:8>(v6518)
  t672 = extract<63:56>(v6538)
  t673 = extract<55:48>(v6538)
  t674 = extract<47:40>(v6538)
  t675 = extract<31:24>(v6538)
  t676 = extract<23:16>(v6538)
  t677 = extract<15:8>(v6538)
  t678 = extract<63:56>(v6534)
  t679 = extract<55:48>(v6534)
  t680 = extract<47:40>(v6534)
  t681 = extract<39:32>(v6534)
  t682 = extract<31:24>(v6534)
  t683 = extract<23:16>(v6534)
  t684 = extract<15:8>(v6534)
  t685 = extract<63:56>(v6492)
  t686 = extract<55:48>(v6492)
  t687 = extract<47:40>(v6492)
  t688 = extract<39:32>(v6492)
  t689 = extract<31:24>(v6492)
  t690 = extract<23:16>(v6492)
  t691 = extract<15:8>(v6492)
  t692 = extract<63:56>(v6526)
  t693 = extract<55:48>(v6526)
  t694 = extract<47:40>(v6526)
  t695 = extract<39:32>(v6526)
  t696 = extract<31:24>(v6526)
  t697 = extract<23:16>(v6526)
  t698 = extract<15:8>(v6526)
  t699 = extract<63:56>(v6735)
  t700 = extract<55:48>(v6735)
  t701 = extract<47:40>(v6735)
  t702 = extract<39:32>(v6735)
  t703 = extract<31:24>(v6735)
  t704 = extract<23:16>(v6735)
  t705 = extract<15:8>(v6735)
  t706 = extract<63:56>(v6498)
  t707 = extract<55:48>(v6498)
  t708 = extract<47:40>(v6498)
  t709 = extract<39:32>(v6498)
  t710 = extract<31:24>(v6498)
  t711 = extract<23:16>(v6498)
  t712 = extract<15:8>(v6498)
  t713 = extract<63:56>(v6732)
  t714 = extract<55:48>(v6732)
  t715 = extract<47:40>(v6732)
  t716 = extract<39:32>(v6732)
  t717 = extract<31:24>(v6732)
  t718 = extract<23:16>(v6732)
  t719 = extract<15:8>(v6732)
  t720 = extract<63:56>(v6685)
  t721 = extract<55:48>(v6685)
  t722 = extract<47:40>(v6685)
  t723 = extract<39:32>(v6685)
  t724 = extract<31:24>(v6685)
  t725 = extract<23:16>(v6685)
  t726 = extract<15:8>(v6685)
  t727 = extract<63:56>(v6692)
  t728 = extract<55:48>(v6692)
  t729 = extract<47:40>(v6692)
  t730 = extract<39:32>(v6692)
  t731 = extract<31:24>(v6692)
  t732 = extract<23:16>(v6692)
  t733 = extract<15:8>(v6692)
  t734 = extract<63:56>(v6750)
  t735 = extract<55:48>(v6750)
  t736 = extract<47:40>(v6750)
  t737 = extract<39:32>(v6750)
  t738 = extract<31:24>(v6750)
  t739 = extract<23:16>(v6750)
  t740 = extract<15:8>(v6750)
  t741 = extract<63:56>(v6747)
  t742 = extract<55:48>(v6747)
  t743 = extract<47:40>(v6747)
  t744 = extract<39:32>(v6747)
  t745 = extract<31:24>(v6747)
  t746 = extract<23:16>(v6747)
  t747 = extract<15:8>(v6747)
  t748 = extract<63:56>(v6520)
  t749 = extract<55:48>(v6520)
  t750 = extract<47:40>(v6520)
  t751 = extract<39:32>(v6520)
  t752 = extract<31:24>(v6520)
  t753 = extract<23:16>(v6520)
  t754 = extract<15:8>(v6520)
  t755 = extract<63:56>(v6942)
  t756 = extract<55:48>(v6942)
  t757 = extract<47:40>(v6942)
  t758 = extract<39:32>(v6942)
  t759 = extract<31:24>(v6942)
  t760 = extract<23:16>(v6942)
  t761 = extract<15:8>(v6942)
  t762 = extract<63:56>(v6738)
  t763 = extract<55:48>(v6738)
  t764 = extract<47:40>(v6738)
  t765 = extract<39:32>(v6738)
  t766 = extract<31:24>(v6738)
  t767 = extract<23:16>(v6738)
  t768 = extract<15:8>(v6738)
  t769 = extract<63:56>(v6744)
  t770 = extract<55:48>(v6744)
  t771 = extract<47:40>(v6744)
  t772 = extract<39:32>(v6744)
  t773 = extract<31:24>(v6744)
  t774 = extract<23:16>(v6744)
  t775 = extract<15:8>(v6744)
  t776 = extract<63:56>(v6548)
  t777 = extract<55:48>(v6548)
  t778 = extract<47:40>(v6548)
  t779 = extract<39:32>(v6548)
  t780 = extract<31:24>(v6548)
  t781 = extract<23:16>(v6548)
  t782 = extract<15:8>(v6548)
  t783 = extract<63:56>(v7533)
  t784 = extract<55:48>(v7533)
  t785 = extract<47:40>(v7533)
  t786 = extract<39:32>(v7533)
  t787 = extract<31:24>(v7533)
  t788 = extract<23:16>(v7533)
  t789 = extract<15:8>(v7533)
  t790 = extract<63:56>(v7546)
  t791 = extract<55:48>(v7546)
  t792 = extract<47:40>(v7546)
  t793 = extract<39:32>(v7546)
  t794 = extract<31:24>(v7546)
  t795 = extract<23:16>(v7546)
  t796 = extract<15:8>(v7546)
  t797 = extract<63:56>(v7618)
  t798 = extract<55:48>(v7618)
  t799 = extract<47:40>(v7618)
  t800 = extract<39:32>(v7618)
  t801 = extract<31:24>(v7618)
  t802 = extract<23:16>(v7618)
  t803 = extract<15:8>(v7618)
  t804 = extract<63:56>(v7688)
  t805 = extract<55:48>(v7688)
  t806 = extract<47:40>(v7688)
  t807 = extract<39:32>(v7688)
  t808 = extract<31:24>(v7688)
  t809 = extract<23:16>(v7688)
  t810 = extract<15:8>(v7688)
  t811 = extract<63:56>(v7701)
  t812 = extract<55:48>(v7701)
  t813 = extract<47:40>(v7701)
  t814 = extract<39:32>(v7701)
  t815 = extract<31:24>(v7701)
  t816 = extract<23:16>(v7701)
  t817 = extract<15:8>(v7701)
  t818 = extract<63:56>(v7714)
  t819 = extract<55:48>(v7714)
  t820 = extract<47:40>(v7714)
  t821 = extract<39:32>(v7714)
  t822 = extract<31:24>(v7714)
  t823 = extract<23:16>(v7714)
  t824 = extract<15:8>(v7714)
  t825 = extract<63:56>(v7727)
  t826 = extract<55:48>(v7727)
  t827 = extract<47:40>(v7727)
  t828 = extract<39:32>(v7727)
  t829 = extract<31:24>(v7727)
  t830 = extract<23:16>(v7727)
  t831 = extract<15:8>(v7727)
  t832 = extract<63:56>(v8090)
  t833 = extract<55:48>(v8090)
  t834 = extract<47:40>(v8090)
  t835 = extract<39:32>(v8090)
  t836 = extract<31:24>(v8090)
  t837 = extract<23:16>(v8090)
  t838 = extract<15:8>(v8090)
  t839 = extract<63:56>(v7559)
  t840 = extract<55:48>(v7559)
  t841 = extract<47:40>(v7559)
  t842 = extract<39:32>(v7559)
  t843 = extract<31:24>(v7559)
  t844 = extract<23:16>(v7559)
  t845 = extract<15:8>(v7559)
  t846 = extract<63:56>(v9603)
  t847 = extract<55:48>(v9603)
  t848 = extract<47:40>(v9603)
  t849 = extract<39:32>(v9603)
  t850 = extract<31:24>(v9603)
  t851 = extract<23:16>(v9603)
  t852 = extract<15:8>(v9603)
  t853 = extract<63:56>(v11584)
  t854 = extract<55:48>(v11584)
  t855 = extract<47:40>(v11584)
  t856 = extract<39:32>(v11584)
  t857 = extract<31:24>(v11584)
  t858 = extract<23:16>(v11584)
  t859 = extract<15:8>(v11584)
  t860 = extract<63:56>(v11822)
  t861 = extract<55:48>(v11822)
  t862 = extract<47:40>(v11822)
  t863 = extract<39:32>(v11822)
  t864 = extract<31:24>(v11822)
  t865 = extract<23:16>(v11822)
  t866 = extract<15:8>(v11822)
  t867 = extract<63:56>(v12092)
  t868 = extract<55:48>(v12092)
  t869 = extract<47:40>(v12092)
  t870 = extract<39:32>(v12092)
  t871 = extract<31:24>(v12092)
  t872 = extract<23:16>(v12092)
  t873 = extract<15:8>(v12092)
  t874 = extract<63:56>(v12200)
  t875 = extract<55:48>(v12200)
  t876 = extract<47:40>(v12200)
  t877 = extract<39:32>(v12200)
  t878 = extract<31:24>(v12200)
  t879 = extract<23:16>(v12200)
  t880 = extract<15:8>(v12200)
  t881 = extract<63:56>(v12304)
  t882 = extract<55:48>(v12304)
  t883 = extract<47:40>(v12304)
  t884 = extract<39:32>(v12304)
  t885 = extract<31:24>(v12304)
  t886 = extract<23:16>(v12304)
  t887 = extract<15:8>(v12304)
  t888 = extract<63:56>(v12772)
  t889 = extract<55:48>(v12772)
  t890 = extract<47:40>(v12772)
  t891 = extract<39:32>(v12772)
  t892 = extract<31:24>(v12772)
  t893 = extract<23:16>(v12772)
  t894 = extract<15:8>(v12772)
  t895 = extract<63:56>(v13254)
  t896 = extract<55:48>(v13254)
  t897 = extract<47:40>(v13254)
  t898 = extract<39:32>(v13254)
  t899 = extract<31:24>(v13254)
  t900 = extract<23:16>(v13254)
  t901 = extract<15:8>(v13254)
  t902 = extract<63:56>(v13294)
  t903 = extract<55:48>(v13294)
  t904 = extract<47:40>(v13294)
  t905 = extract<39:32>(v13294)
  t906 = extract<31:24>(v13294)
  t907 = extract<23:16>(v13294)
  t908 = extract<15:8>(v13294)
  t909 = extract<63:56>(v13307)
  t910 = extract<55:48>(v13307)
  t911 = extract<47:40>(v13307)
  t912 = extract<39:32>(v13307)
  t913 = extract<31:24>(v13307)
  t914 = extract<23:16>(v13307)
  t915 = extract<15:8>(v13307)
  t916 = extract<63:56>(v13468)
  t917 = extract<55:48>(v13468)
  t918 = extract<47:40>(v13468)
  t919 = extract<39:32>(v13468)
  t920 = extract<31:24>(v13468)
  t921 = extract<23:16>(v13468)
  t922 = extract<15:8>(v13468)
  t923 = extract<63:56>(v13481)
  t924 = extract<55:48>(v13481)
  t925 = extract<47:40>(v13481)
  t926 = extract<39:32>(v13481)
  t927 = extract<31:24>(v13481)
  t928 = extract<23:16>(v13481)
  t929 = extract<15:8>(v13481)
  t930 = extract<63:56>(v13494)
  t931 = extract<55:48>(v13494)
  t932 = extract<47:40>(v13494)
  t933 = extract<39:32>(v13494)
  t934 = extract<31:24>(v13494)
  t935 = extract<23:16>(v13494)
  t936 = extract<15:8>(v13494)
  t937 = extract<63:56>(v13507)
  t938 = extract<55:48>(v13507)
  t939 = extract<47:40>(v13507)
  t940 = extract<39:32>(v13507)
  t941 = extract<31:24>(v13507)
  t942 = extract<23:16>(v13507)
  t943 = extract<15:8>(v13507)
  t944 = extract<63:56>(v13320)
  t945 = extract<55:48>(v13320)
  t946 = extract<47:40>(v13320)
  t947 = extract<39:32>(v13320)
  t948 = extract<31:24>(v13320)
  t949 = extract<23:16>(v13320)
  t950 = extract<15:8>(v13320)
  t951 = extract<63:56>(v13891)
  t952 = extract<55:48>(v13891)
  t953 = extract<47:40>(v13891)
  t954 = extract<39:32>(v13891)
  t955 = extract<31:24>(v13891)
  t956 = extract<23:16>(v13891)
  t957 = extract<15:8>(v13891)
  t958 = extract<63:56>(v15539)
  t959 = extract<55:48>(v15539)
  t960 = extract<47:40>(v15539)
  t961 = extract<39:32>(v15539)
  t962 = extract<31:24>(v15539)
  t963 = extract<23:16>(v15539)
  t964 = extract<15:8>(v15539)
  t965 = extract<63:56>(v15560)
  t966 = extract<55:48>(v15560)
  t967 = extract<47:40>(v15560)
  t968 = extract<39:32>(v15560)
  t969 = extract<31:24>(v15560)
  t970 = extract<23:16>(v15560)
  t971 = extract<15:8>(v15560)
  t972 = extract<63:56>(v15938)
  t973 = extract<55:48>(v15938)
  t974 = extract<47:40>(v15938)
  t975 = extract<39:32>(v15938)
  t976 = extract<31:24>(v15938)
  t977 = extract<23:16>(v15938)
  t978 = extract<15:8>(v15938)
  t979 = extract<63:56>(v16264)
  t980 = extract<55:48>(v16264)
  t981 = extract<47:40>(v16264)
  t982 = extract<39:32>(v16264)
  t983 = extract<31:24>(v16264)
  t984 = extract<23:16>(v16264)
  t985 = extract<15:8>(v16264)
  t986 = extract<63:56>(v16382)
  t987 = extract<55:48>(v16382)
  t988 = extract<47:40>(v16382)
  t989 = extract<39:32>(v16382)
  t990 = extract<31:24>(v16382)
  t991 = extract<23:16>(v16382)
  t992 = extract<15:8>(v16382)
  t993 = extract<63:56>(v16453)
  t994 = extract<55:48>(v16453)
  t995 = extract<47:40>(v16453)
  t996 = extract<39:32>(v16453)
  t997 = extract<31:24>(v16453)
  t998 = extract<23:16>(v16453)
  t999 = extract<15:8>(v16453)
  t1000 = extract<63:56>(v16549)
  t1001 = extract<55:48>(v16549)
  t1002 = extract<47:40>(v16549)
  t1003 = extract<39:32>(v16549)
  t1004 = extract<31:24>(v16549)
  t1005 = extract<23:16>(v16549)
  t1006 = extract<15:8>(v16549)
  t1007 = extract<63:56>(v16855)
  t1008 = extract<55:48>(v16855)
  t1009 = extract<47:40>(v16855)
  t1010 = extract<39:32>(v16855)
  t1011 = extract<31:24>(v16855)
  t1012 = extract<23:16>(v16855)
  t1013 = extract<15:8>(v16855)
  t1014 = extract<63:56>(v16910)
  t1015 = extract<55:48>(v16910)
  t1016 = extract<47:40>(v16910)
  t1017 = extract<39:32>(v16910)
  t1018 = extract<31:24>(v16910)
  t1019 = extract<23:16>(v16910)
  t1020 = extract<15:8>(v16910)
  t1021 = extract<63:56>(v16895)
  t1022 = extract<55:48>(v16895)
  t1023 = extract<47:40>(v16895)
  t1024 = extract<39:32>(v16895)
  t1025 = extract<31:24>(v16895)
  t1026 = extract<23:16>(v16895)
  t1027 = extract<15:8>(v16895)
  t1028 = extract<63:56>(v18153)
  t1029 = extract<55:48>(v18153)
  t1030 = extract<47:40>(v18153)
  t1031 = extract<39:32>(v18153)
  t1032 = extract<31:24>(v18153)
  t1033 = extract<23:16>(v18153)
  t1034 = extract<15:8>(v18153)
  t1035 = extract<63:56>(v18166)
  t1036 = extract<55:48>(v18166)
  t1037 = extract<47:40>(v18166)
  t1038 = extract<39:32>(v18166)
  t1039 = extract<31:24>(v18166)
  t1040 = extract<23:16>(v18166)
  t1041 = extract<15:8>(v18166)
  t1042 = extract<63:56>(v18179)
  t1043 = extract<55:48>(v18179)
  t1044 = extract<47:40>(v18179)
  t1045 = extract<39:32>(v18179)
  t1046 = extract<31:24>(v18179)
  t1047 = extract<23:16>(v18179)
  t1048 = extract<15:8>(v18179)
  t1049 = extract<63:56>(v18192)
  t1050 = extract<55:48>(v18192)
  t1051 = extract<47:40>(v18192)
  t1052 = extract<39:32>(v18192)
  t1053 = extract<31:24>(v18192)
  t1054 = extract<23:16>(v18192)
  t1055 = extract<15:8>(v18192)
  t1056 = extract<63:56>(v18218)
  t1057 = extract<55:48>(v18218)
  t1058 = extract<47:40>(v18218)
  t1059 = extract<39:32>(v18218)
  t1060 = extract<31:24>(v18218)
  t1061 = extract<23:16>(v18218)
  t1062 = extract<15:8>(v18218)
  t1063 = extract<63:56>(v19003)
  t1064 = extract<55:48>(v19003)
  t1065 = extract<47:40>(v19003)
  t1066 = extract<39:32>(v19003)
  t1067 = extract<31:24>(v19003)
  t1068 = extract<23:16>(v19003)
  t1069 = extract<15:8>(v19003)
  t1070 = extract<63:56>(v20147)
  t1071 = extract<55:48>(v20147)
  t1072 = extract<47:40>(v20147)
  t1073 = extract<39:32>(v20147)
  t1074 = extract<31:24>(v20147)
  t1075 = extract<23:16>(v20147)
  t1076 = extract<15:8>(v20147)
  t1077 = extract<63:56>(v20288)
  t1078 = extract<55:48>(v20288)
  t1079 = extract<47:40>(v20288)
  t1080 = extract<39:32>(v20288)
  t1081 = extract<31:24>(v20288)
  t1082 = extract<23:16>(v20288)
  t1083 = extract<15:8>(v20288)
  t1084 = extract<63:56>(v21529)
  t1085 = extract<55:48>(v21529)
  t1086 = extract<47:40>(v21529)
  t1087 = extract<39:32>(v21529)
  t1088 = extract<31:24>(v21529)
  t1089 = extract<23:16>(v21529)
  t1090 = extract<15:8>(v21529)
  t1091 = extract<63:56>(v22407)
  t1092 = extract<55:48>(v22407)
  t1093 = extract<47:40>(v22407)
  t1094 = extract<39:32>(v22407)
  t1095 = extract<31:24>(v22407)
  t1096 = extract<23:16>(v22407)
  t1097 = extract<15:8>(v22407)
  t1098 = extract<31:0>((v22538 + v22509))
  t1099 = (v22540 & 0x1fffffff)
  t1100 = (0x350 - v22543)
  t1101 = (extract<31:0>(v22555) + extract<31:0>(v22595))
  t1102 = (0x1fffffff & v22597)
  t1103 = -(v22614)
  t1104 = (v22597 & 0x1fffffff)
  t1105 = ((((((~(v22589) & ~(v22593)) == 1) ? 0x1 : 0x0) & ((v22679 == 1) ? 0x1 : 0x0)) | (((~(v22660) & ~(v22664)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22636))
  t1106 = zext<?>(v22714)
  t1107 = extract<63:56>(v23558)
  t1108 = extract<55:48>(v23558)
  t1109 = extract<47:40>(v23558)
  t1110 = extract<39:32>(v23558)
  t1111 = extract<31:24>(v23558)
  t1112 = extract<23:16>(v23558)
  t1113 = extract<15:8>(v23558)
  t1114 = extract<63:56>(v23886)
  t1115 = extract<55:48>(v23886)
  t1116 = extract<47:40>(v23886)
  t1117 = extract<39:32>(v23886)
  t1118 = extract<31:24>(v23886)
  t1119 = extract<23:16>(v23886)
  t1120 = extract<15:8>(v23886)
  t1121 = extract<63:56>(v23024)
  t1122 = extract<55:48>(v23024)
  t1123 = extract<47:40>(v23024)
  t1124 = extract<39:32>(v23024)
  t1125 = extract<31:24>(v23024)
  t1126 = extract<23:16>(v23024)
  t1127 = extract<15:8>(v23024)
  t1128 = extract<63:56>(v23396)
  t1129 = extract<55:48>(v23396)
  t1130 = extract<47:40>(v23396)
  t1131 = extract<39:32>(v23396)
  t1132 = extract<31:24>(v23396)
  t1133 = extract<23:16>(v23396)
  t1134 = extract<15:8>(v23396)
  t1135 = extract<63:56>(v23921)
  t1136 = extract<55:48>(v23921)
  t1137 = extract<47:40>(v23921)
  t1138 = extract<39:32>(v23921)
  t1139 = extract<31:24>(v23921)
  t1140 = extract<23:16>(v23921)
  t1141 = extract<15:8>(v23921)
  t1142 = extract<63:56>(v23807)
  t1143 = extract<55:48>(v23807)
  t1144 = extract<47:40>(v23807)
  t1145 = extract<39:32>(v23807)
  t1146 = extract<31:24>(v23807)
  t1147 = extract<23:16>(v23807)
  t1148 = extract<15:8>(v23807)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180edc5c5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806299dd: mov rbp, rsp
    rbp = v2770;

    // 0x1806299e7: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1806299ef: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1806299f7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180629a10: mov rdi, rax
    rdi = v2811;

    // 0x180629a25: mov rbx, rcx
    rbx = v2837;

    // 0x180629a45: mov rdx, rsi
    rdx = v2794;

    // 0x180629a48: sub r8, rsi
    r8 = t1;

    // 0x180629a4b: mov rcx, r8
    rcx = v2875;

    // 0x180629a4e: mov r13, r8
    r13 = v2875;

    // 0x180629a51: sub rcx, rdi
    rcx = t2;

    // 0x180629a5e: add rsi, rcx
    rsi = t3;

    // 0x180629a61: imul rsi, rax
    rsi = v2897;

    // 0x180629a65: add rdi, rdx
    rdi = t4;

    // 0x180629a68: mov r9, rdi
    r9 = v2909;

    // 0x180629a6b: mov r11, rdx
    r11 = v2873;

    // 0x180629a78: mov r8, r14
    r8 = v2792;

    // 0x180629a7b: xor r8, rdi
    r8 = v2921;

    // 0x180629a82: mov rcx, r8
    rcx = v2932;

    // 0x180629a89: mov rdx, r8
    rdx = v2932;

    // 0x180629a93: add r9, rsi
    r9 = t5;

    // 0x180629aab: mov rdi, r14
    rdi = v2792;

    // 0x180629aae: xor rdi, rsi
    rdi = v2991;

    // 0x180629ab5: mov rcx, rdi
    rcx = v3002;

    // 0x180629abc: mov r8, rdi
    r8 = v3002;

    // 0x180629ac3: shr r8, cl
    r8 = v3017;

    // 0x180629ae7: mov r8, r14
    r8 = v2792;

    // 0x180629aea: xor r8, rsi
    r8 = v3058;

    // 0x180629af1: mov rcx, r8
    rcx = v3069;

    // 0x180629af8: mov r9, r8
    r9 = v3069;

    // 0x180629b2c: mov r8, r14
    r8 = v2792;

    // 0x180629b2f: xor r8, rdi
    r8 = v3141;

    // 0x180629b36: mov rcx, r8
    rcx = v3152;

    // 0x180629b3d: mov r9, r8
    r9 = v3152;

    // 0x180629b80: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180629bb1: mov rcx, r13
    rcx = v2885;

    // 0x180629bb4: sub rcx, r12
    rcx = t6;

    // 0x180629bc1: add rsi, rcx
    rsi = t7;

    // 0x180629bcc: imul rsi, rcx
    rsi = v3305;

    // 0x180629bd7: add r12, r11
    r12 = t8;

    // 0x180629bda: add r12, rsi
    r12 = t9;

    // 0x180629bea: mov r8, r10
    r8 = v2796;

    // 0x180629c01: add r13, rdi
    r13 = t10;

    // 0x180629c04: imul r13, rcx
    r13 = v3387;

    // 0x180629c16: add rcx, r11
    rcx = t11;

    // 0x180629c19: add rcx, rsi
    rcx = t12;

    // 0x180629c2d: mov rsi, r14
    rsi = v2792;

    // 0x180629c30: xor rsi, rdi
    rsi = v3439;

    // 0x180629c37: mov rcx, rsi
    rcx = v3450;

    // 0x180629c3e: mov r9, rsi
    r9 = v3450;

    // 0x180629c4b: mov r11, r9
    r11 = v3479;

    // 0x180629c58: mov r10, r14
    r10 = v2792;

    // 0x180629c5b: xor r10, r9
    r10 = v3488;

    // 0x180629c62: mov rcx, r10
    rcx = v3499;

    // 0x180629c69: mov rsi, r10
    rsi = v3499;

    // 0x180629c92: mov r9, r14
    r9 = v2792;

    // 0x180629c95: xor r9, rdi
    r9 = v3561;

    // 0x180629c9c: mov rcx, r9
    rcx = v3572;

    // 0x180629ca3: mov rdx, r9
    rdx = v3572;

    // 0x180629cc1: mov r9, r14
    r9 = v2792;

    // 0x180629cc4: xor r9, rdi
    r9 = v3619;

    // 0x180629ccb: mov rcx, r9
    rcx = v3630;

    // 0x180629cd2: mov r10, r9
    r10 = v3630;

    // 0x180629d11: mov r13, r8
    r13 = v3364;

    // 0x180629d2b: sub rsi, rdi
    rsi = v3731;

    // 0x180629d2e: imul rsi, r10
    rsi = v3733;

    // 0x180629d42: mov r10, r14
    r10 = v2792;

    // 0x180629d45: xor r10, r9
    r10 = v3754;

    // 0x180629d4c: mov rcx, r10
    rcx = v3765;

    // 0x180629d53: mov r11, r10
    r11 = v3765;

    // 0x180629d83: mov rbx, rcx
    rbx = v3835;

    // 0x180629d94: mov r9, r14
    r9 = v2792;

    // 0x180629d97: xor r9, rax
    r9 = v3855;

    // 0x180629d9e: mov rcx, r9
    rcx = v3866;

    // 0x180629da5: mov r11, r9
    r11 = v3866;

    // 0x180629dac: shr r11, cl
    r11 = v3881;

    // 0x180629db9: add rsi, rdi
    rsi = v3741;

    // 0x180629dd0: mov r8, rax
    r8 = v3939;

    // 0x180629dd3: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x180629dd7: mov rax, qword ptr [rax + 8]
    rax = v2059;

    // 0x180629de5: mov r9, rax
    r9 = v3947;

    // 0x180629de8: xor r9, rdi
    r9 = t13;

    // 0x180629deb: imul r9, rdi
    r9 = t14;

    // 0x180629def: mov rcx, r9
    rcx = v3960;

    // 0x180629df2: shr rcx, 0x3c
    rcx = t15;

    // 0x180629df6: mov rdx, r9
    rdx = v3960;

    // 0x180629df9: shr rdx, 0x20
    rdx = t16;

    // 0x180629dfd: shr rdx, cl
    rdx = t17;

    // 0x180629e00: add r8, rsi
    r8 = v3913;

    // 0x180629e03: xor rdx, r9
    rdx = t18;

    // 0x180629e06: imul rdx, rdi
    rdx = t19;

    // 0x180629e14: mov rdi, rax
    rdi = v3947;

    // 0x180629e17: xor rdi, rsi
    rdi = t20;

    // 0x180629e1a: imul rdi, rsi
    rdi = t21;

    // 0x180629e1e: mov rcx, rdi
    rcx = v4019;

    // 0x180629e21: shr rcx, 0x3c
    rcx = t22;

    // 0x180629e25: mov r9, rdi
    r9 = v4019;

    // 0x180629e28: shr r9, 0x20
    r9 = t23;

    // 0x180629e2c: shr r9, cl
    r9 = t24;

    // 0x180629e2f: xor r9, rdi
    r9 = t25;

    // 0x180629e32: imul r9, rsi
    r9 = t26;

    // 0x180629e54: imul r10, rcx
    r10 = v4072;

    // 0x180629e58: xor r9, rdx
    r9 = t27;

    // 0x180629e6a: sete sil
    rsi = t28;

    // 0x180629e6e: mov r11d, esi
    r11 = t29;

    // 0x180629e7e: mov rdi, rax
    rdi = v3947;

    // 0x180629e81: xor rdi, rsi
    rdi = t30;

    // 0x180629e84: imul rdi, rsi
    rdi = t31;

    // 0x180629e88: mov rcx, rdi
    rcx = v4144;

    // 0x180629e8b: shr rcx, 0x3c
    rcx = t32;

    // 0x180629e8f: mov r9, rdi
    r9 = v4144;

    // 0x180629e92: shr r9, 0x20
    r9 = t33;

    // 0x180629e96: shr r9, cl
    r9 = t34;

    // 0x180629e99: xor r9, rdi
    r9 = t35;

    // 0x180629e9c: imul r9, rsi
    r9 = t36;

    // 0x180629ea0: xor r9, rdx
    r9 = t37;

    // 0x180629eb2: sete sil
    rsi = t38;

    // 0x180629ec3: mov rdi, rax
    rdi = v3947;

    // 0x180629ec6: xor rdi, rbx
    rdi = t39;

    // 0x180629ec9: imul rdi, rbx
    rdi = t40;

    // 0x180629ecd: mov rcx, rdi
    rcx = v4228;

    // 0x180629ed0: shr rcx, 0x3c
    rcx = t41;

    // 0x180629ed4: mov r9, rdi
    r9 = v4228;

    // 0x180629ed7: shr r9, 0x20
    r9 = t42;

    // 0x180629edb: shr r9, cl
    r9 = t43;

    // 0x180629ede: xor r9, rdi
    r9 = t44;

    // 0x180629ee1: imul r9, rbx
    r9 = t45;

    // 0x180629ee5: xor r9, rdx
    r9 = t46;

    // 0x180629efa: sete cl
    rcx = t47;

    // 0x180629f00: mov ebx, esi
    rbx = t48;

    // 0x180629f02: and bl, r11b
    rbx = t49;

    // 0x180629f05: and ecx, r15d
    rcx = t50;

    // 0x180629f08: mov r9, rcx
    r9 = v4307;

    // 0x180629f15: xor rax, rsi
    rax = t51;

    // 0x180629f18: imul rax, rsi
    rax = t52;

    // 0x180629f1c: mov rcx, rax
    rcx = v4325;

    // 0x180629f1f: shr rcx, 0x3c
    rcx = t53;

    // 0x180629f23: mov rdi, rax
    rdi = v4325;

    // 0x180629f26: shr rdi, 0x20
    rdi = t54;

    // 0x180629f2a: shr rdi, cl
    rdi = t55;

    // 0x180629f2d: movzx ecx, bl
    rcx = t56;

    // 0x180629f30: and r9d, ecx
    r9 = t57;

    // 0x180629f37: xor rdi, rax
    rdi = t58;

    // 0x180629f3a: imul rdi, rsi
    rdi = t59;

    // 0x180629f3e: xor rdi, rdx
    rdi = t60;

    // 0x180629f48: mov rax, rdi
    rax = v4388;

    // 0x180629f4b: mov r11, r8
    r11 = v3989;

    // 0x180629f52: sub rax, r8
    rax = t61;

    // 0x180629f59: sub rax, r10
    rax = t62;

    // 0x180629f66: add rcx, rax
    rcx = t63;

    // 0x180629f69: imul rcx, r9
    rcx = t64;

    // 0x180629f6d: mov r9, rcx
    r9 = v4458;

    // 0x180629f9a: mov rsi, r14
    rsi = v2792;

    // 0x180629f9d: xor rsi, rdx
    rsi = v4507;

    // 0x180629fa4: mov rcx, rsi
    rcx = v4518;

    // 0x180629fab: mov r8, rsi
    r8 = v4518;

    // 0x180629fc6: mov rsi, r14
    rsi = v2792;

    // 0x180629fc9: xor rsi, rdx
    rsi = v4558;

    // 0x180629fd0: mov rcx, rsi
    rcx = v4569;

    // 0x180629fd7: mov rdi, rsi
    rdi = v4569;

    // 0x180629ff2: lea rsi, [r10 + r9]
    rsi = t65;

    // 0x180629ff6: add rsi, r11
    rsi = t66;

    // 0x18062a003: sub r11, rsi
    r11 = t67;

    // 0x18062a010: imul r11, rax
    r11 = v4637;

    // 0x18062a026: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x18062a02e: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x18062a031: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x18062a03c: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x18062a044: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x18062a052: mov rax, qword ptr [rcx + 0xa0]
    rax = v2055;

    // 0x18062a05d: mov rax, qword ptr [rcx + 0x120]
    rax = v2058;

    // 0x18062a075: mov rax, qword ptr [rbp - 0x10]
    rax = v2961;

    // 0x18062a091: mov rdi, r14
    rdi = v2792;

    // 0x18062a094: xor rdi, rax
    rdi = v4776;

    // 0x18062a09b: mov rcx, rdi
    rcx = v4787;

    // 0x18062a0a2: mov r9, rdi
    r9 = v4787;

    // 0x18062a0ec: mov rdi, r14
    rdi = v2792;

    // 0x18062a0ef: xor rdi, rdx
    rdi = v4887;

    // 0x18062a0f6: mov rcx, rdi
    rcx = v4898;

    // 0x18062a0fd: mov r9, rdi
    r9 = v4898;

    // 0x18062a120: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3420;

    // 0x18062a127: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3395;

    // 0x18062a14c: xor r14, rdi
    r14 = v5012;

    // 0x18062a153: mov rcx, r14
    rcx = v5021;

    // 0x18062a15a: mov rdx, r14
    rdx = v5021;

    // 0x18062a19a: sub rdx, qword ptr [rbp - 0x38]
    rdx = t68;

    // 0x18062a19e: sub rdx, r11
    rdx = t69;

    // 0x18062a1ab: add rax, rdx
    rax = t70;

    // 0x18062a1ae: add rsi, r10
    rsi = t71;

    // 0x18062a1b1: add rsi, r11
    rsi = t72;

    // 0x18062a1be: add rcx, rsi
    rcx = t73;

    // 0x18062a1c5: add rcx, rax
    rcx = v5182;

    // 0x18062a1d6: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3213;

    // 0x18062a1eb: add r14, rdx
    r14 = v5221;

    // 0x18062a1ee: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3713;

    // 0x18062a1f5: imul r14, r9
    r14 = v5223;

    // 0x18062a212: sub rdx, rax
    rdx = v5237;

    // 0x18062a222: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4080;

    // 0x18062a226: imul rax, rsi
    rax = v5280;

    // 0x18062a23e: mov r11, qword ptr [rbp - 0x40]
    r11 = v4359;

    // 0x18062a242: imul rbx, r11
    rbx = t74;

    // 0x18062a24a: or r11, rsi
    r11 = t75;

    // 0x18062a257: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3709;

    // 0x18062a265: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x18062a269: mov r15, qword ptr [rbp - 0x90]
    r15 = v2919;

    // 0x18062a270: lea rcx, [rax + r15]
    rcx = t76;

    // 0x18062a274: mov rax, qword ptr [rbp - 0x58]
    rax = v4705;

    // 0x18062a278: sub rax, rcx
    rax = t77;

    // 0x18062a28d: lea rsi, [rax + r10]
    rsi = t78;

    // 0x18062a295: mov rax, qword ptr [rbp - 0x60]
    rax = v4731;

    // 0x18062a299: sub rax, rcx
    rax = t79;

    // 0x18062a2a0: mov rcx, r10
    rcx = v5407;

    // 0x18062a2a3: sub rcx, rsi
    rcx = v5436;

    // 0x18062a2a6: add rax, rcx
    rax = t80;

    // 0x18062a2a9: imul rax, r9
    rax = v5446;

    // 0x18062a2b4: or r9, r8
    r9 = v5231;

    // 0x18062a2c5: or r10, qword ptr [rbp - 0x50]
    r10 = v2837;

    // 0x18062a2c9: sub rdx, rbx
    rdx = t81;

    // 0x18062a2d6: add rdi, rdx
    rdi = t82;

    // 0x18062a2d9: mov rax, qword ptr [rbp - 0xb8]
    rax = v4645;

    // 0x18062a2e0: imul rdi, rax
    rdi = v5506;

    // 0x18062a2e8: sub rdx, rdi
    rdx = t83;

    // 0x18062a2f5: add rdi, rdx
    rdi = t84;

    // 0x18062a2f8: mov rdx, rdi
    rdx = v5541;

    // 0x18062a2fb: or r9, r11
    r9 = t85;

    // 0x18062a2fe: mov r8, qword ptr [rbp - 0x18]
    r8 = v3835;

    // 0x18062a302: or r9, r8
    r9 = v5551;

    // 0x18062a305: or r10, rax
    r10 = v5514;

    // 0x18062a308: or r10, r11
    r10 = t86;

    // 0x18062a30b: mov rbx, r11
    rbx = v5340;

    // 0x18062a30e: or rbx, r8
    rbx = v5581;

    // 0x18062a311: or r8, r13
    r8 = v5057;

    // 0x18062a31c: or r13, rax
    r13 = v5514;

    // 0x18062a329: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3709;

    // 0x18062a33d: add rax, r15
    rax = t87;

    // 0x18062a340: add rax, rdx
    rax = t88;

    // 0x18062a343: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4744;

    // 0x18062a34a: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4692;

    // 0x18062a351: sub r15, r11
    r15 = t89;

    // 0x18062a354: imul r15, r9
    r15 = t90;

    // 0x18062a366: and edx, eax
    rdx = t91;

    // 0x18062a368: sub rdx, r11
    rdx = t92;

    // 0x18062a36b: sub rdx, r15
    rdx = t93;

    // 0x18062a36e: add r15, r11
    r15 = t94;

    // 0x18062a371: imul rdx, r13
    rdx = v5697;

    // 0x18062a375: add rdx, r15
    rdx = t95;

    // 0x18062a378: mov r15, qword ptr [rbp - 0x10]
    r15 = v5194;

    // 0x18062a385: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5377;

    // 0x18062a389: add rdx, rcx
    rdx = t96;

    // 0x18062a38c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5454;

    // 0x18062a393: sub rdx, r15
    rdx = t97;

    // 0x18062a396: imul rdx, rbx
    rdx = t98;

    // 0x18062a39a: mov rbx, rdx
    rbx = v5769;

    // 0x18062a39d: sub r11, qword ptr [rbp - 0x90]
    r11 = t99;

    // 0x18062a3a4: add rcx, r11
    rcx = t100;

    // 0x18062a3a7: sub rcx, qword ptr [rbp - 0x48]
    rcx = t101;

    // 0x18062a3b5: add rdx, qword ptr [rbp - 0x40]
    rdx = t102;

    // 0x18062a3b9: sub rcx, r15
    rcx = t103;

    // 0x18062a3bc: add rsi, rdx
    rsi = v5801;

    // 0x18062a3bf: add rsi, r15
    rsi = t104;

    // 0x18062a3c2: sub rcx, rbx
    rcx = t105;

    // 0x18062a3c5: add rsi, rbx
    rsi = t106;

    // 0x18062a3c8: imul rcx, r13
    rcx = v5833;

    // 0x18062a3cc: add rsi, rcx
    rsi = t107;

    // 0x18062a3d4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4718;

    // 0x18062a3db: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4761;

    // 0x18062a3e2: sub rsi, rbx
    rsi = v5872;

    // 0x18062a3e5: imul rsi, r9
    rsi = t108;

    // 0x18062a3e9: mov r15, rdi
    r15 = v5621;

    // 0x18062a3f5: shr rax, cl
    rax = t109;

    // 0x18062a3f8: sub rax, rbx
    rax = v5907;

    // 0x18062a3fb: sub rax, rsi
    rax = t110;

    // 0x18062a3fe: imul rax, r13
    rax = v5922;

    // 0x18062a402: add rax, rsi
    rax = t111;

    // 0x18062a405: add rax, rbx
    rax = v5934;

    // 0x18062a410: mov rax, qword ptr [rbp - 0x60]
    rax = v5417;

    // 0x18062a41e: add rax, rcx
    rax = t112;

    // 0x18062a421: or r13, r9
    r13 = t113;

    // 0x18062a424: imul r13, rax
    r13 = t114;

    // 0x18062a428: add r13, rdx
    r13 = t115;

    // 0x18062a433: add r11, qword ptr [rbp - 0x100]
    r11 = t116;

    // 0x18062a43a: or r8, r10
    r8 = v5574;

    // 0x18062a43d: imul r8, r11
    r8 = t117;

    // 0x18062a441: add r8, qword ptr [rbp - 0x98]
    r8 = t118;

    // 0x18062a45a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4690;

    // 0x18062a46b: mov edi, dword ptr [rbp - 0x78]
    rdi = t119;

    // 0x18062a46e: and edi, dword ptr [rbp - 0x74]
    rdi = t120;

    // 0x18062a477: mov edx, dword ptr [rbp - 0x7c]
    rdx = t121;

    // 0x18062a47a: and edx, eax
    rdx = t122;

    // 0x18062a47c: and edx, edi
    rdx = t123;

    // 0x18062a47e: mov ebx, edx
    rbx = t123;

    // 0x18062a48d: add rax, qword ptr [rbp - 0xe0]
    rax = t124;

    // 0x18062a4a1: mov esi, eax
    rsi = t125;

    // 0x18062a4a3: sub esi, edx
    rsi = t126;

    // 0x18062a4a5: imul esi, ebx
    rsi = t127;

    // 0x18062a4a8: add esi, edx
    rsi = t128;

    // 0x18062a4bc: sub edx, esi
    rdx = t129;

    // 0x18062a4c2: add edx, esi
    rdx = t128;

    // 0x18062a4dd: shr rax, 0x20
    rax = t130;

    // 0x18062a4e1: sub eax, edx
    rax = t131;

    // 0x18062a4e3: imul eax, ebx
    rax = t132;

    // 0x18062a4e6: add eax, edx
    rax = t133;

    // 0x18062a4ed: sub ecx, eax
    rcx = t134;

    // 0x18062a4f3: add ecx, eax
    rcx = t133;

    // 0x18062a544: mov rax, qword ptr [rbp - 0xb0]
    rax = v5103;

    // 0x18062a55a: add r14, qword ptr [rbp - 0x38]
    r14 = v6400;

    // 0x18062a562: add r14, qword ptr [rbp - 0x28]
    r14 = t135;

    // 0x18062a566: add r14, qword ptr [rbp - 0x50]
    r14 = t136;

    // 0x18062a56a: add r14, qword ptr [rbp - 0x18]
    r14 = v6432;

    // 0x18062a578: add rax, r14
    rax = t137;

    // 0x18062a57b: add rax, qword ptr [rbp - 0x10]
    rax = t138;

    // 0x18062a586: pop rbp
    rbp = v2057;

    // 0x1803db40e: mov rsp, r12
    rsp = v5369;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5717;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5853;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5942;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5984;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6022;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800102c9: mov rsi, rdx
    rsi = v6508;

    // 0x1800102cc: mov rdi, rcx
    rdi = v6506;

    // 0x1800102d9: mov r15, rcx
    r15 = v6506;

    // 0x1800102dc: imul r15, rax
    r15 = t139;

    // 0x1800102e0: mov rdx, r15
    rdx = v6670;

    // 0x1800102e3: shr rdx, 0x20
    rdx = t140;

    // 0x1800102e7: mov rcx, r15
    rcx = v6670;

    // 0x1800102ea: shr rcx, 0x3c
    rcx = t141;

    // 0x1800102ee: shr rdx, cl
    rdx = t142;

    // 0x1800102f1: shl rsi, 7
    rsi = t143;

    // 0x1800102f5: or rsi, r8
    rsi = t144;

    // 0x180010431: pop rbx
    rbx = v6526;

    // 0x180010432: pop rdi
    rdi = v6492;

    // 0x180010433: pop rsi
    rsi = v6534;

    // 0x180010434: pop r12
    r12 = v6528;

    // 0x180010436: pop r13
    r13 = v6538;

    // 0x180010438: pop r14
    r14 = v6518;

    // 0x18001043a: pop r15
    r15 = v6514;

    // 0x180390143: pop rax
    rax = v6666;

    // 0x18039025e: pop rbx
    rbx = v6732;

    // 0x18039025f: pop rax
    rax = v6818;

    // 0x1803901b4: pop rax
    rax = v6945;

    // 0x1800e146b: mov rax, qword ptr [r12]
    rax = v7372;

    // 0x180e4223a: mov rbp, rsp
    rbp = v7498;

    // 0x180e42244: mov rax, qword ptr [r12]
    rax = v7405;

    // 0x180e4224f: mov rax, qword ptr [r12 + 8]
    rax = v6735;

    // 0x180e42258: mov rax, qword ptr [r12 + 0x38]
    rax = v6498;

    // 0x180e42264: mov r10, qword ptr [r12 + 0x178]
    r10 = v6548;

    // 0x180e4226c: mov r11, qword ptr [r12 + 0x1ac]
    r11 = v7459;

    // 0x180e422b3: sub rcx, r10
    rcx = t145;

    // 0x180e422ba: sub rcx, rax
    rcx = t146;

    // 0x180e422c7: add rdx, rcx
    rdx = t147;

    // 0x180e422ca: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6929;

    // 0x180e422da: add rax, r10
    rax = t148;

    // 0x180e422dd: add rax, rdx
    rax = v7672;

    // 0x180e422e0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6685;

    // 0x180e422ec: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6692;

    // 0x180e422fb: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v6520;

    // 0x180e4230a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6738;

    // 0x180e42319: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7106;

    // 0x180e42334: mov rcx, qword ptr [r12 + 0x19c]
    rcx = v7431;

    // 0x180e42343: mov rcx, qword ptr [r12 + 0x1a4]
    rcx = v7444;

    // 0x180e42367: mov rsi, r9
    rsi = v7794;

    // 0x180e4236a: xor rsi, rax
    rsi = v7796;

    // 0x180e42371: mov rcx, rsi
    rcx = v7807;

    // 0x180e42378: mov rdx, rsi
    rdx = v7807;

    // 0x180e42393: mov rdi, r9
    rdi = v7794;

    // 0x180e42396: xor rdi, rsi
    rdi = v7847;

    // 0x180e4239d: mov rcx, rdi
    rcx = v7858;

    // 0x180e423a4: mov rax, rdi
    rax = v7858;

    // 0x180e423c2: mov rdi, r9
    rdi = v7794;

    // 0x180e423c5: xor rdi, rsi
    rdi = v7905;

    // 0x180e423cc: mov rcx, rdi
    rcx = v7916;

    // 0x180e423d3: mov r8, rdi
    r8 = v7916;

    // 0x180e423da: shr r8, cl
    r8 = v7931;

    // 0x180e4240e: mov rdi, r9
    rdi = v7794;

    // 0x180e42411: xor rdi, rsi
    rdi = v7988;

    // 0x180e42418: mov rcx, rdi
    rcx = v7999;

    // 0x180e4241f: mov r8, rdi
    r8 = v7999;

    // 0x180e4244a: mov rdi, r11
    rdi = v7561;

    // 0x180e42462: sub rdx, r10
    rdx = t149;

    // 0x180e42465: mov r12, rdx
    r12 = v8090;

    // 0x180e42483: mov rdx, r9
    rdx = v7794;

    // 0x180e42486: mov r14, r9
    r14 = v7794;

    // 0x180e4249a: mov rcx, r9
    rcx = v7794;

    // 0x180e424b3: sub r9, rdx
    r9 = v8180;

    // 0x180e424d2: mov r9, rdx
    r9 = v8141;

    // 0x180e424d5: mov r13, rdx
    r13 = v8141;

    // 0x180e42500: lea rax, [r8 + r12]
    rax = t150;

    // 0x180e42504: imul rax, rcx
    rax = v8341;

    // 0x180e42508: add r8, qword ptr [rbp - 0x10]
    r8 = t151;

    // 0x180e4250c: sub r8, rax
    r8 = t152;

    // 0x180e4250f: add rsi, r10
    rsi = t153;

    // 0x180e42512: add rsi, rax
    rsi = t154;

    // 0x180e4251a: add rsi, r8
    rsi = v8371;

    // 0x180e42527: mov rdi, qword ptr [rax + rsi]
    rdi = v3532;

    // 0x180e4252f: mov rax, rdi
    rax = v8393;

    // 0x180e4255c: mov r12, rdx
    r12 = v8141;

    // 0x180e42562: mov rsi, r12
    rsi = v8473;

    // 0x180e42569: mov r8, rsi
    r8 = v8482;

    // 0x180e4256c: sub r8, r12
    r8 = v8489;

    // 0x180e4256f: sub r8, r12
    r8 = v8491;

    // 0x180e42572: mov rdx, r11
    rdx = v8154;

    // 0x180e42579: mov rcx, r11
    rcx = v8154;

    // 0x180e4257c: sub rcx, rdx
    rcx = v8516;

    // 0x180e4257f: sub rcx, rdx
    rcx = v8518;

    // 0x180e42582: mov rax, rcx
    rax = v8526;

    // 0x180e42589: sub rsi, r12
    rsi = v8482;

    // 0x180e4258c: mov rbx, rsi
    rbx = v8543;

    // 0x180e42593: add rbx, r8
    rbx = v8499;

    // 0x180e42596: mov r15, rbx
    r15 = v8560;

    // 0x180e42599: add rbx, rax
    rbx = v8536;

    // 0x180e4259f: mov r9, r10
    r9 = v8578;

    // 0x180e425a6: sub r9, r10
    r9 = v8587;

    // 0x180e425a9: sub r9, r10
    r9 = v8594;

    // 0x180e425ac: sub r11, rdx
    r11 = v8154;

    // 0x180e425ba: sub rax, r14
    rax = v8629;

    // 0x180e425bd: add r11, rsi
    r11 = v8543;

    // 0x180e425c4: add r11, rsi
    r11 = v8647;

    // 0x180e425cb: add r11, rcx
    r11 = v8662;

    // 0x180e425ce: add r11, r9
    r11 = v8602;

    // 0x180e425d1: mov rcx, r13
    rcx = v8255;

    // 0x180e425de: sub r11, rcx
    r11 = v8677;

    // 0x180e425eb: mov r14, rdi
    r14 = v8462;

    // 0x180e42602: mov rcx, rbx
    rcx = v8570;

    // 0x180e4260e: add rbx, r9
    rbx = v8750;

    // 0x180e42631: mov rsi, rdx
    rsi = v8509;

    // 0x180e42646: add rsi, r12
    rsi = v8824;

    // 0x180e426a6: or r11, rcx
    r11 = v8743;

    // 0x180e426b3: mov r15, r11
    r15 = v9041;

    // 0x180e426b6: xor r15, rdi
    r15 = v9048;

    // 0x180e426bd: mov rcx, r15
    rcx = v9059;

    // 0x180e426c4: mov rax, r15
    rax = v9059;

    // 0x180e426cb: shr rax, cl
    rax = v9074;

    // 0x180e426d8: mov rdx, r11
    rdx = v9041;

    // 0x180e426db: xor rdx, r10
    rdx = v9088;

    // 0x180e426e2: mov rcx, rdx
    rcx = v9099;

    // 0x180e426e9: mov r8, rdx
    r8 = v9099;

    // 0x180e4271b: mov rdi, r11
    rdi = v9041;

    // 0x180e4271e: xor rdi, rax
    rdi = v9166;

    // 0x180e42725: mov rcx, rdi
    rcx = v9177;

    // 0x180e4272c: mov r10, rdi
    r10 = v9177;

    // 0x180e4275a: xor r11, rdx
    r11 = v9240;

    // 0x180e42761: mov rcx, r11
    rcx = v9249;

    // 0x180e42768: mov rdi, r11
    rdi = v9249;

    // 0x180e4276f: shr rdi, cl
    rdi = v9264;

    // 0x180e427a0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v8328;

    // 0x180e427af: imul rax, r13
    rax = v8711;

    // 0x180e427b3: mov rsi, rax
    rsi = v9363;

    // 0x180e427c4: mov r10, qword ptr [rbp - 0x20]
    r10 = v7561;

    // 0x180e427cb: mov r11, qword ptr [rbp - 0x18]
    r11 = v8090;

    // 0x180e427cf: sub r11, r8
    r11 = t155;

    // 0x180e427dc: add r11, rcx
    r11 = t156;

    // 0x180e427df: mov rax, r9
    rax = v9350;

    // 0x180e427e2: imul rax, r11
    rax = v9403;

    // 0x180e427e6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7618;

    // 0x180e427ea: sub rdi, rax
    rdi = t157;

    // 0x180e427ed: sub rdi, r8
    rdi = t158;

    // 0x180e427f0: add rdi, rcx
    rdi = t159;

    // 0x180e42800: mov rbx, qword ptr [rbp - 8]
    rbx = v7603;

    // 0x180e42827: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7533;

    // 0x180e42832: sub rcx, rdx
    rcx = t160;

    // 0x180e42835: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7753;

    // 0x180e42849: add rdx, r11
    rdx = v9403;

    // 0x180e4284c: sub rdx, rdi
    rdx = v9551;

    // 0x180e4284f: sub rdx, rax
    rdx = t161;

    // 0x180e42852: add r8, qword ptr [rbp - 0x58]
    r8 = t162;

    // 0x180e42856: add r8, rax
    r8 = t163;

    // 0x180e42859: add r8, rdi
    r8 = v9583;

    // 0x180e42860: add r8, rdx
    r8 = v9591;

    // 0x180e42871: mov r15, qword ptr [rbp - 0x40]
    r15 = v7779;

    // 0x180e42875: mov rsi, r15
    rsi = v9624;

    // 0x180e4287f: mov rcx, rsi
    rcx = v9635;

    // 0x180e42886: mov rax, rsi
    rax = v9635;

    // 0x180e4289a: mov r8, r15
    r8 = v9624;

    // 0x180e428a4: mov rcx, r8
    rcx = v9675;

    // 0x180e428ab: mov r14, r8
    r14 = v9675;

    // 0x180e428dd: mov rsi, r15
    rsi = v9624;

    // 0x180e428e7: mov rcx, rsi
    rcx = v9753;

    // 0x180e428ee: mov rdi, rsi
    rdi = v9753;

    // 0x180e42919: mov rdi, r15
    rdi = v9624;

    // 0x180e42923: mov rcx, rdi
    rcx = v9820;

    // 0x180e4292a: mov r8, rdi
    r8 = v9820;

    // 0x180e42958: mov rdi, r9
    rdi = v9350;

    // 0x180e4295b: mov r11, r9
    r11 = v9350;

    // 0x180e4295e: imul r11, rdx
    r11 = v9883;

    // 0x180e42983: imul r9, rdi
    r9 = v9928;

    // 0x180e42998: mov rdi, rdx
    rdi = v9944;

    // 0x180e429b2: mov rax, qword ptr [rbp - 0xe0]
    rax = v7740;

    // 0x180e429b9: mov rbx, rax
    rbx = v9972;

    // 0x180e429c3: mov rcx, rbx
    rcx = v9983;

    // 0x180e429ca: mov r10, rbx
    r10 = v9983;

    // 0x180e429d1: shr r10, cl
    r10 = v9998;

    // 0x180e429e5: mov r12, rax
    r12 = v9972;

    // 0x180e429ef: mov rcx, r12
    rcx = v10034;

    // 0x180e429f6: mov r8, r12
    r8 = v10034;

    // 0x180e42a21: mov r13, rax
    r13 = v9972;

    // 0x180e42a2b: mov rcx, r13
    rcx = v10101;

    // 0x180e42a32: mov r10, r13
    r10 = v10101;

    // 0x180e42a57: mov rcx, rax
    rcx = v10157;

    // 0x180e42a5e: mov r13, rax
    r13 = v10157;

    // 0x180e42a9d: mov rsi, rax
    rsi = v10247;

    // 0x180e42ab5: mov rcx, r15
    rcx = v10276;

    // 0x180e42abc: mov rdx, r15
    rdx = v10276;

    // 0x180e42acd: mov rax, qword ptr [rbp - 0xf0]
    rax = v7766;

    // 0x180e42ae6: mov r10, rax
    r10 = v10325;

    // 0x180e42ae9: mov r15, rax
    r15 = v10325;

    // 0x180e42af3: mov rcx, r10
    rcx = v10346;

    // 0x180e42afa: mov rax, r10
    rax = v10346;

    // 0x180e42b1c: mov r14, r15
    r14 = v10337;

    // 0x180e42b26: mov rcx, r14
    rcx = v10415;

    // 0x180e42b2d: mov r10, r14
    r10 = v10415;

    // 0x180e42b34: shr r10, cl
    r10 = v10430;

    // 0x180e42b58: mov r8, r15
    r8 = v10337;

    // 0x180e42b5b: mov r13, r15
    r13 = v10337;

    // 0x180e42b65: mov rcx, r8
    rcx = v10484;

    // 0x180e42b6c: mov r15, r8
    r15 = v10484;

    // 0x180e42b8d: sub r9, rdi
    r9 = v9930;

    // 0x180e42ba4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7561;

    // 0x180e42bab: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9499;

    // 0x180e42bb2: sub r9, rax
    r9 = v10540;

    // 0x180e42bdf: mov r12, r13
    r12 = v10475;

    // 0x180e42be2: mov rsi, r13
    rsi = v10475;

    // 0x180e42bf3: mov rcx, r12
    rcx = v10651;

    // 0x180e42bfa: mov r13, r12
    r13 = v10651;

    // 0x180e42c20: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8462;

    // 0x180e42c27: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9363;

    // 0x180e42c2f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9463;

    // 0x180e42c33: mov rdi, qword ptr [rdi + rcx]
    rdi = v3532;

    // 0x180e42c45: mov r15, qword ptr [rbp - 0x70]
    r15 = v9603;

    // 0x180e42c49: mov r13, qword ptr [rcx + r15]
    r13 = v3532;

    // 0x180e42c5a: mov r12, rsi
    r12 = v10631;

    // 0x180e42c64: mov rcx, r12
    rcx = v10762;

    // 0x180e42c6b: mov rsi, r12
    rsi = v10762;

    // 0x180e42c96: sub r9, r8
    r9 = v10583;

    // 0x180e42cad: mov rbx, rdx
    rbx = v10793;

    // 0x180e42cb4: sub r9, rcx
    r9 = v10838;

    // 0x180e42ccb: add r11, qword ptr [rbp - 0x100]
    r11 = v10899;

    // 0x180e42cd2: add r11, rax
    r11 = v10907;

    // 0x180e42cd5: add r11, r8
    r11 = v10915;

    // 0x180e42cd8: add r11, rcx
    r11 = v10923;

    // 0x180e42cf0: add rax, r10
    rax = v10941;

    // 0x180e42cf3: mov r9, rax
    r9 = v10955;

    // 0x180e42d04: mov rax, rdx
    rax = v10976;

    // 0x180e42d39: or rax, rsi
    rax = v11063;

    // 0x180e42d3f: mov rsi, rdx
    rsi = v11077;

    // 0x180e42d6b: or rdx, rdi
    rdx = v11160;

    // 0x180e42d78: mov rsi, r13
    rsi = v10747;

    // 0x180e42d82: mov rcx, rsi
    rcx = v11185;

    // 0x180e42d89: mov rdi, rsi
    rdi = v11185;

    // 0x180e42da0: mov r14, r13
    r14 = v10747;

    // 0x180e42daa: mov rcx, r14
    rcx = v11232;

    // 0x180e42db1: mov rsi, r14
    rsi = v11232;

    // 0x180e42dd3: mov r10, r13
    r10 = v10747;

    // 0x180e42ddd: mov rcx, r10
    rcx = v11294;

    // 0x180e42de4: mov r14, r10
    r14 = v11294;

    // 0x180e42e1f: mov r10, r13
    r10 = v10747;

    // 0x180e42e29: mov rcx, r10
    rcx = v11377;

    // 0x180e42e30: mov r14, r10
    r14 = v11377;

    // 0x180e42e6b: add rdx, rax
    rdx = v11070;

    // 0x180e42e78: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7546;

    // 0x180e42e7f: imul rax, rcx
    rax = t164;

    // 0x180e42e83: sub rax, rdx
    rax = t165;

    // 0x180e42e86: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8328;

    // 0x180e42e8d: imul rax, r11
    rax = v11497;

    // 0x180e42e91: sub rcx, rdx
    rcx = t166;

    // 0x180e42e94: sub rcx, rax
    rcx = t167;

    // 0x180e42e97: mov rsi, rcx
    rsi = v11519;

    // 0x180e42e9a: add rax, rdx
    rax = t168;

    // 0x180e42e9d: or rbx, qword ptr [rbp - 0x38]
    rbx = v10601;

    // 0x180e42ea8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9895;

    // 0x180e42eac: or rcx, qword ptr [rbp - 8]
    rcx = v10247;

    // 0x180e42eb0: or rcx, rbx
    rcx = v11537;

    // 0x180e42eb3: mov rdi, rcx
    rdi = v11564;

    // 0x180e42eb6: or rdi, r12
    rdi = v10949;

    // 0x180e42ebd: add rax, rsi
    rax = v11529;

    // 0x180e42ec0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7368;

    // 0x180e42ece: mov r9, rdx
    r9 = v11592;

    // 0x180e42ef9: mov r10, r8
    r10 = v11642;

    // 0x180e42f02: mov rdx, r13
    rdx = v10747;

    // 0x180e42f34: mov r8, qword ptr [rbp - 0x138]
    r8 = v7688;

    // 0x180e42f3b: sub r8, rdx
    r8 = t169;

    // 0x180e42f3e: mov r10, r11
    r10 = v11505;

    // 0x180e42f41: mov rsi, r11
    rsi = v11505;

    // 0x180e42f44: or rsi, rcx
    rsi = v11768;

    // 0x180e42f47: imul rsi, r8
    rsi = v11758;

    // 0x180e42f4b: mov r8, qword ptr [rbp - 0x60]
    r8 = v7533;

    // 0x180e42f4f: sub r8, rdx
    r8 = t170;

    // 0x180e42f52: add rdx, rsi
    rdx = t171;

    // 0x180e42f55: sub r8, rsi
    r8 = t172;

    // 0x180e42f60: add r8, rdx
    r8 = v11791;

    // 0x180e42f63: mov r11, r9
    r11 = v11616;

    // 0x180e42f6a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8834;

    // 0x180e42f71: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8824;

    // 0x180e42f78: add rdx, rsi
    rdx = v11845;

    // 0x180e42f89: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8913;

    // 0x180e42f9a: or rsi, rdx
    rsi = v11863;

    // 0x180e42f9d: mov r9, qword ptr [rbp - 0x120]
    r9 = v8985;

    // 0x180e42fa8: add r9, qword ptr [rbp - 0x128]
    r9 = v8888;

    // 0x180e42faf: mov r15, rsi
    r15 = v11895;

    // 0x180e42fbc: mov rbx, rsi
    rbx = v11895;

    // 0x180e42fc6: mov r14, qword ptr [rbp - 0x30]
    r14 = v11459;

    // 0x180e42fca: imul r9, r14
    r9 = v11940;

    // 0x180e42fd8: mov r8, qword ptr [rbp - 0x140]
    r8 = v7701;

    // 0x180e42fdf: imul rdx, r8
    rdx = t173;

    // 0x180e42fe3: mov rsi, r15
    rsi = v11921;

    // 0x180e42fe9: add rdx, rsi
    rdx = t174;

    // 0x180e42fec: imul rdx, r10
    rdx = v11985;

    // 0x180e42ff0: mov r15, r10
    r15 = v11766;

    // 0x180e42ff3: add r8, rsi
    r8 = t175;

    // 0x180e42ff6: sub r8, rdx
    r8 = t176;

    // 0x180e43007: mov r10, qword ptr [rbp - 0x20]
    r10 = v7561;

    // 0x180e43011: sub rcx, rdx
    rcx = t177;

    // 0x180e43014: sub rcx, r8
    rcx = v12038;

    // 0x180e43021: add rsi, rcx
    rsi = t178;

    // 0x180e43027: add r9, rdx
    r9 = t179;

    // 0x180e4302a: add r9, r8
    r9 = v12072;

    // 0x180e43031: add r9, rsi
    r9 = v12080;

    // 0x180e43045: mov rcx, r10
    rcx = v12021;

    // 0x180e43051: mov r9, qword ptr [rbp - 0x80]
    r9 = v10730;

    // 0x180e43058: mov r8, qword ptr [rbp - 0x48]
    r8 = v8393;

    // 0x180e43066: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7714;

    // 0x180e4306d: sub rsi, r9
    rsi = t180;

    // 0x180e43070: lea rcx, [r8 + r9]
    rcx = v12139;

    // 0x180e43074: sub rsi, r8
    rsi = v12169;

    // 0x180e43077: mov r9, r15
    r9 = v11997;

    // 0x180e4307a: or rdi, r15
    rdi = v11997;

    // 0x180e4307d: imul rsi, rdi
    rsi = v12179;

    // 0x180e43081: add rsi, rcx
    rsi = t181;

    // 0x180e4309b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7727;

    // 0x180e430a2: imul rsi, rcx
    rsi = t182;

    // 0x180e430a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7753;

    // 0x180e430aa: sub rcx, rdi
    rcx = t183;

    // 0x180e430b3: mov r12, qword ptr [rbp - 8]
    r12 = v10247;

    // 0x180e430b7: or rax, r12
    rax = v12246;

    // 0x180e430ba: imul rax, rcx
    rax = v12236;

    // 0x180e430be: sub rsi, rdi
    rsi = t184;

    // 0x180e430c1: add rdi, rax
    rdi = t185;

    // 0x180e430c4: sub rsi, rax
    rsi = t186;

    // 0x180e430c7: sub rcx, rax
    rcx = t187;

    // 0x180e430ca: mov r13, qword ptr [rbp - 0x38]
    r13 = v10601;

    // 0x180e430d2: add rdi, rsi
    rdi = v12274;

    // 0x180e430d9: sub rcx, rsi
    rcx = v12290;

    // 0x180e430dc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7520;

    // 0x180e430e3: mov rax, qword ptr [rbp - 0x58]
    rax = v7559;

    // 0x180e430e7: sub rax, rsi
    rax = t188;

    // 0x180e430ea: add rax, rdx
    rax = t189;

    // 0x180e430f7: add r11, rax
    r11 = t190;

    // 0x180e430fa: mov rax, rsi
    rax = v12331;

    // 0x180e43100: mov r8, qword ptr [rbp - 0x18]
    r8 = v9895;

    // 0x180e43108: mov rdx, rax
    rdx = v12363;

    // 0x180e4310b: sub rdx, r11
    rdx = v12377;

    // 0x180e4311f: mov rdi, rdx
    rdi = v12379;

    // 0x180e43122: sub rdi, rsi
    rdi = v12401;

    // 0x180e43125: mov r10, rsi
    r10 = v12397;

    // 0x180e43148: sub rdx, r10
    rdx = v12434;

    // 0x180e4314b: sub rdx, rsi
    rdx = v12457;

    // 0x180e4315b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7655;

    // 0x180e43176: sub rax, rdx
    rax = v12485;

    // 0x180e43179: add rsi, rdx
    rsi = v12483;

    // 0x180e43195: sub rax, rdx
    rax = v12507;

    // 0x180e431a5: mov rdi, rdx
    rdi = v12569;

    // 0x180e431a8: mov rax, qword ptr [rbp - 0x90]
    rax = v10811;

    // 0x180e431d2: imul rsi, r9
    rsi = v12603;

    // 0x180e431e7: sub rsi, r14
    rsi = v12611;

    // 0x180e431fb: sub rsi, rbx
    rsi = v12629;

    // 0x180e4320f: mov r12, qword ptr [rbp - 0x78]
    r12 = v10793;

    // 0x180e43246: sub rsi, r10
    rsi = v12651;

    // 0x180e4325a: mov r15, qword ptr [rbp - 0x68]
    r15 = v10949;

    // 0x180e4325e: or r12, r15
    r12 = v12759;

    // 0x180e43265: add rcx, qword ptr [rbp - 0x28]
    rcx = v12304;

    // 0x180e43269: mov rax, qword ptr [rbp - 0xc8]
    rax = v7368;

    // 0x180e43277: mov r13, qword ptr [rbp - 0x148]
    r13 = v8255;

    // 0x180e4327e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11895;

    // 0x180e43288: imul r13, qword ptr [rbp - 0x30]
    r13 = v12797;

    // 0x180e4328d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9915;

    // 0x180e43291: imul rcx, r9
    rcx = v12809;

    // 0x180e43299: mov rcx, r9
    rcx = v12187;

    // 0x180e4329c: or rcx, qword ptr [rbp - 0x18]
    rcx = v12826;

    // 0x180e432a0: mov r9, qword ptr [rbp - 0x60]
    r9 = v11921;

    // 0x180e432a7: mov rax, qword ptr [rbp - 0xe0]
    rax = v7740;

    // 0x180e432ae: add rax, r9
    rax = v12845;

    // 0x180e432b1: imul rcx, rax
    rcx = v12847;

    // 0x180e432b5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7766;

    // 0x180e432bc: add rdx, r9
    rdx = v12859;

    // 0x180e432ca: sub rax, rdx
    rax = v12881;

    // 0x180e432d5: add r9, qword ptr [rbp - 0x70]
    r9 = v10747;

    // 0x180e432e2: sub r9, rax
    r9 = v12909;

    // 0x180e432e5: sub r9, rdx
    r9 = v12933;

    // 0x180e432e8: add rcx, rdx
    rcx = v12925;

    // 0x180e432eb: add rcx, rax
    rcx = v12949;

    // 0x180e432f2: add rcx, r9
    rcx = v12957;

    // 0x180e432f5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7368;

    // 0x180e43304: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7520;

    // 0x180e4330b: add r11, rdi
    r11 = v12990;

    // 0x180e4330e: add r11, qword ptr [rbp - 0x20]
    r11 = v12992;

    // 0x180e43312: add r11, qword ptr [rbp - 0x58]
    r11 = v13000;

    // 0x180e43323: add rcx, qword ptr [rbp - 0xa0]
    rcx = v13018;

    // 0x180e43332: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12515;

    // 0x180e43339: add rcx, qword ptr [rbp - 0x48]
    rcx = v13047;

    // 0x180e4333d: mov rax, rcx
    rax = v13055;

    // 0x180e4334d: add rcx, qword ptr [rbp - 0xa8]
    rcx = v13067;

    // 0x180e43366: add rcx, qword ptr [rbp - 0xb0]
    rcx = v13094;

    // 0x180e43375: mov rax, qword ptr [rbp - 0x40]
    rax = v10375;

    // 0x180e43389: add rcx, qword ptr [rbp - 0x38]
    rcx = v13127;

    // 0x180e43395: sub rsi, r8
    rsi = v12737;

    // 0x180e433a9: mov rax, qword ptr [rbp - 0x10]
    rax = v12811;

    // 0x180e433b4: add rax, r14
    rax = v13178;

    // 0x180e433b7: add rax, rbx
    rax = v13186;

    // 0x180e433ba: add rax, r10
    rax = v13194;

    // 0x180e433bd: add rax, r8
    rax = v13202;

    // 0x180e433c0: add rax, rcx
    rax = v13210;

    // 0x180e433ca: mov rcx, rax
    rcx = v13226;

    // 0x180e433e1: pop rbp
    rbp = v6548;

    // 0x180c43297: mov rbp, rsp
    rbp = v13259;

    // 0x180c432a1: mov rax, qword ptr [r12]
    rax = v10963;

    // 0x180c432a9: mov rax, qword ptr [r12 + 8]
    rax = v6735;

    // 0x180c432b2: mov rax, qword ptr [r12 + 0x38]
    rax = v11584;

    // 0x180c432bb: mov r15, qword ptr [r12 + 0x178]
    r15 = v6548;

    // 0x180c432c3: mov r11, qword ptr [r12 + 0x198]
    r11 = v13026;

    // 0x180c432ea: mov rax, rcx
    rax = v13350;

    // 0x180c4330c: mov rcx, r8
    rcx = v13384;

    // 0x180c4330f: sub rcx, r15
    rcx = t191;

    // 0x180c43312: mov rsi, rcx
    rsi = v13388;

    // 0x180c43315: sub rsi, rdx
    rsi = t192;

    // 0x180c43322: add rdi, rsi
    rdi = t193;

    // 0x180c43325: mov rsi, qword ptr [r12 + 0x50]
    rsi = v6929;

    // 0x180c43335: add rdx, r15
    rdx = t194;

    // 0x180c43338: add rdx, rdi
    rdx = v13433;

    // 0x180c43345: mov rdi, r11
    rdi = v13322;

    // 0x180c43353: mov rsi, qword ptr [r12 + 0x78]
    rsi = v11822;

    // 0x180c4335c: mov rsi, qword ptr [r12 + 0x80]
    rsi = v12092;

    // 0x180c43368: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v12200;

    // 0x180c43377: mov rsi, qword ptr [r12 + 0x120]
    rsi = v12772;

    // 0x180c43383: mov rsi, qword ptr [r12 + 0x170]
    rsi = v12969;

    // 0x180c433ad: mov rsi, rcx
    rsi = v13388;

    // 0x180c433b0: sub rsi, rdx
    rsi = t195;

    // 0x180c433bd: add r11, rsi
    r11 = t196;

    // 0x180c433de: imul r11, r9
    r11 = v13569;

    // 0x180c433e2: add rdx, r15
    rdx = t197;

    // 0x180c433ec: add rdx, r11
    rdx = t198;

    // 0x180c433f9: mov rdx, qword ptr [rsi + rdx]
    rdx = v7655;

    // 0x180c4340d: imul rsi, r9
    rsi = v13649;

    // 0x180c43416: mov rax, rdi
    rax = v13451;

    // 0x180c4344a: mov r11, r8
    r11 = v13719;

    // 0x180c4345a: mov rbx, rdx
    rbx = v13637;

    // 0x180c43463: mov rdi, rdx
    rdi = v13637;

    // 0x180c4346a: mov r14, rdx
    r14 = v13637;

    // 0x180c434a5: sub rcx, rdi
    rcx = t199;

    // 0x180c434b2: add r8, rcx
    r8 = t200;

    // 0x180c434b5: imul r8, r9
    r8 = v13871;

    // 0x180c434b9: add rdi, r15
    rdi = t201;

    // 0x180c434bc: add rdi, r8
    rdi = t202;

    // 0x180c434cd: mov r15, qword ptr [rbp - 0x70]
    r15 = v13535;

    // 0x180c434d1: mov r10, r15
    r10 = v13912;

    // 0x180c434d4: xor r10, r8
    r10 = v13910;

    // 0x180c434db: mov rcx, r10
    rcx = v13923;

    // 0x180c434e2: mov rdi, r10
    rdi = v13923;

    // 0x180c434f9: mov r14, r15
    r14 = v13912;

    // 0x180c434fc: xor r14, r11
    r14 = v13959;

    // 0x180c43503: mov rcx, r14
    rcx = v13970;

    // 0x180c4350a: mov r10, r14
    r10 = v13970;

    // 0x180c4352c: mov r14, r15
    r14 = v13912;

    // 0x180c4352f: mov rax, r15
    rax = v13912;

    // 0x180c43532: xor r14, r11
    r14 = v14021;

    // 0x180c43539: mov rcx, r14
    rcx = v14034;

    // 0x180c43540: mov r15, r14
    r15 = v14034;

    // 0x180c43578: mov r14, rax
    r14 = v14025;

    // 0x180c4357b: xor r14, r10
    r14 = v14100;

    // 0x180c43582: mov rcx, r14
    rcx = v14111;

    // 0x180c43589: mov r15, r14
    r15 = v14111;

    // 0x180c435be: mov r14, rax
    r14 = v14025;

    // 0x180c435c1: xor r14, r11
    r14 = v14183;

    // 0x180c435c8: mov rcx, r14
    rcx = v14194;

    // 0x180c435cf: mov r15, r14
    r15 = v14194;

    // 0x180c43609: mov rdi, rdx
    rdi = v13637;

    // 0x180c43613: mov rcx, rdi
    rcx = v14284;

    // 0x180c4361a: mov r10, rdi
    r10 = v14284;

    // 0x180c43631: mov r15, rdx
    r15 = v13637;

    // 0x180c4363b: mov rcx, r15
    rcx = v14331;

    // 0x180c43642: mov rdi, r15
    rdi = v14331;

    // 0x180c43664: mov r14, rdx
    r14 = v13637;

    // 0x180c4366e: mov rcx, r14
    rcx = v14393;

    // 0x180c43675: mov r15, r14
    r15 = v14393;

    // 0x180c436a7: mov rax, qword ptr [rbp - 0x38]
    rax = v13451;

    // 0x180c436bc: sub r10, r8
    r10 = v14482;

    // 0x180c436d4: mov r15, rdx
    r15 = v13637;

    // 0x180c436de: mov rcx, r15
    rcx = v14516;

    // 0x180c436ec: mov r12, r15
    r12 = v14516;

    // 0x180c43700: mov rax, qword ptr [rbp - 0x80]
    rax = v13834;

    // 0x180c43727: mov r11, rax
    r11 = v14613;

    // 0x180c4373b: mov rcx, rdx
    rcx = v14626;

    // 0x180c43742: mov r9, rdx
    r9 = v14626;

    // 0x180c43768: add r10, r8
    r10 = v14458;

    // 0x180c4376b: mov rax, r9
    rax = v14686;

    // 0x180c4376e: sub rax, r10
    rax = v14712;

    // 0x180c43782: add rbx, r10
    rbx = v14704;

    // 0x180c4378f: mov rax, qword ptr [rbp - 0x60]
    rax = v13520;

    // 0x180c43793: mov rdi, rax
    rdi = v14746;

    // 0x180c4379d: mov rcx, rdi
    rcx = v14757;

    // 0x180c437a4: mov rdx, rdi
    rdx = v14757;

    // 0x180c437b8: mov r11, rax
    r11 = v14746;

    // 0x180c437bb: mov r9, rax
    r9 = v14746;

    // 0x180c437c5: mov rcx, r11
    rcx = v14799;

    // 0x180c437cc: mov rax, r11
    rax = v14799;

    // 0x180c437fe: mov rdi, r9
    rdi = v14790;

    // 0x180c43808: mov rcx, rdi
    rcx = v14877;

    // 0x180c4380f: mov r10, rdi
    r10 = v14877;

    // 0x180c43830: mov r14, qword ptr [rbp - 0x38]
    r14 = v13451;

    // 0x180c43848: sub r15, rbx
    r15 = v14946;

    // 0x180c43869: mov rdi, r9
    rdi = v14790;

    // 0x180c43873: mov rcx, rdi
    rcx = v14993;

    // 0x180c4387a: mov r10, rdi
    r10 = v14993;

    // 0x180c438a4: mov r12, rsi
    r12 = v15064;

    // 0x180c438b1: mov rdi, r9
    rdi = v14790;

    // 0x180c438bb: mov rcx, rdi
    rcx = v15079;

    // 0x180c438c2: mov r10, rdi
    r10 = v15079;

    // 0x180c438e3: sub r10, rbx
    r10 = v15139;

    // 0x180c438e6: sub r10, r15
    r10 = v15146;

    // 0x180c43918: mov r11, qword ptr [rbp - 0x18]
    r11 = v13294;

    // 0x180c4391c: mov rdx, r11
    rdx = v15197;

    // 0x180c4391f: xor rdx, rsi
    rdx = t203;

    // 0x180c43922: imul rdx, rsi
    rdx = t204;

    // 0x180c43926: mov rcx, rdx
    rcx = v15208;

    // 0x180c43929: shr rcx, 0x3c
    rcx = t205;

    // 0x180c4392d: mov rax, rdx
    rax = v15208;

    // 0x180c43930: shr rax, 0x20
    rax = t206;

    // 0x180c43934: shr rax, cl
    rax = t207;

    // 0x180c43937: xor rax, rdx
    rax = t208;

    // 0x180c43944: mov r10, r11
    r10 = v15197;

    // 0x180c43947: xor r10, rdi
    r10 = t209;

    // 0x180c4394a: imul r10, rdi
    r10 = t210;

    // 0x180c4394e: mov rcx, r10
    rcx = v15255;

    // 0x180c43951: shr rcx, 0x3c
    rcx = t211;

    // 0x180c43955: mov r8, r10
    r8 = v15255;

    // 0x180c43958: shr r8, 0x20
    r8 = t212;

    // 0x180c4395c: shr r8, cl
    r8 = t213;

    // 0x180c4395f: imul rax, rsi
    rax = t214;

    // 0x180c43963: xor r8, r10
    r8 = t215;

    // 0x180c43966: imul r8, rdi
    r8 = t216;

    // 0x180c4396a: xor rax, r8
    rax = t217;

    // 0x180c43977: mov rdi, r11
    rdi = v15197;

    // 0x180c4397a: xor rdi, rsi
    rdi = t218;

    // 0x180c4397d: imul rdi, rsi
    rdi = t219;

    // 0x180c43981: mov rcx, rdi
    rcx = v15317;

    // 0x180c43984: shr rcx, 0x3c
    rcx = t220;

    // 0x180c43988: mov r10, rdi
    r10 = v15317;

    // 0x180c4398b: shr r10, 0x20
    r10 = t221;

    // 0x180c4398f: shr r10, cl
    r10 = t222;

    // 0x180c4399c: xor rcx, rax
    rcx = t223;

    // 0x180c4399f: xor r10, rdi
    r10 = t224;

    // 0x180c439a2: imul r10, rsi
    r10 = t225;

    // 0x180c439a6: xor r10, r8
    r10 = t226;

    // 0x180c439b3: xor rax, r10
    rax = t227;

    // 0x180c439b6: or rax, rcx
    rax = t228;

    // 0x180c439c3: mov rdi, r11
    rdi = v15197;

    // 0x180c439c6: xor rdi, rsi
    rdi = t229;

    // 0x180c439c9: imul rdi, rsi
    rdi = t230;

    // 0x180c439cd: mov rcx, rdi
    rcx = v15400;

    // 0x180c439d0: shr rcx, 0x3c
    rcx = t231;

    // 0x180c439d4: mov r10, rdi
    r10 = v15400;

    // 0x180c439d7: shr r10, 0x20
    r10 = t232;

    // 0x180c439db: shr r10, cl
    r10 = t233;

    // 0x180c439de: xor r10, rdi
    r10 = t234;

    // 0x180c439e1: imul r10, rsi
    r10 = t235;

    // 0x180c439e5: xor r10, r8
    r10 = t236;

    // 0x180c439f2: xor rcx, r10
    rcx = t237;

    // 0x180c439ff: add rsi, rbx
    rsi = v14736;

    // 0x180c43a0c: sub rdi, rsi
    rdi = v15475;

    // 0x180c43a21: or rcx, rax
    rcx = t238;

    // 0x180c43a24: sete r10b
    r10 = t239;

    // 0x180c43a35: mov rcx, qword ptr [rbp - 8]
    rcx = v13891;

    // 0x180c43a39: mov rdx, qword ptr [rax + rcx]
    rdx = v14558;

    // 0x180c43a47: mov rax, qword ptr [rbp - 0x40]
    rax = v13481;

    // 0x180c43a4b: imul rax, rcx
    rax = t240;

    // 0x180c43a4f: add rdx, rax
    rdx = t241;

    // 0x180c43a56: mov r10, r11
    r10 = v15197;

    // 0x180c43a59: add rax, r11
    rax = t242;

    // 0x180c43a6a: xor r10, r11
    r10 = t243;

    // 0x180c43a6d: imul r10, r11
    r10 = t244;

    // 0x180c43a71: mov rcx, r10
    rcx = v15588;

    // 0x180c43a74: shr rcx, 0x3c
    rcx = t245;

    // 0x180c43a78: mov rax, r10
    rax = v15588;

    // 0x180c43a7b: shr rax, 0x20
    rax = t246;

    // 0x180c43a7f: shr rax, cl
    rax = t247;

    // 0x180c43a82: xor rax, r10
    rax = t248;

    // 0x180c43a85: imul rax, r11
    rax = t249;

    // 0x180c43a89: xor rax, r8
    rax = t250;

    // 0x180c43a8c: mov rcx, rax
    rcx = v15628;

    // 0x180c43a8f: sub rcx, rbx
    rcx = v15635;

    // 0x180c43a92: sub rcx, r15
    rcx = v15637;

    // 0x180c43a95: sub rcx, r9
    rcx = v15645;

    // 0x180c43a98: sub rcx, rdi
    rcx = v15653;

    // 0x180c43aa5: add rdx, rcx
    rdx = t251;

    // 0x180c43aa8: mov r9, qword ptr [rbp - 0x78]
    r9 = v13281;

    // 0x180c43aac: add rsi, r9
    rsi = v15679;

    // 0x180c43aaf: add rsi, rdi
    rsi = v15681;

    // 0x180c43ac3: add rcx, rdx
    rcx = v15699;

    // 0x180c43ad4: mov r12, qword ptr [rbp - 0x20]
    r12 = v13307;

    // 0x180c43ad8: imul rcx, r12
    rcx = t252;

    // 0x180c43adc: mov r10, qword ptr [rbp - 0x58]
    r10 = v14255;

    // 0x180c43ae0: mov rdx, r10
    rdx = v15738;

    // 0x180c43af5: add r8, rcx
    r8 = v15734;

    // 0x180c43b02: mov rcx, r12
    rcx = v15732;

    // 0x180c43b05: imul rcx, rdi
    rcx = t253;

    // 0x180c43b13: mov r11, r14
    r11 = v14933;

    // 0x180c43b19: add rsi, rcx
    rsi = t254;

    // 0x180c43b34: add r15, rsi
    r15 = t255;

    // 0x180c43b44: mov r14, qword ptr [rbp - 0x50]
    r14 = v14657;

    // 0x180c43b5d: sub rsi, rbx
    rsi = v15830;

    // 0x180c43b60: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15485;

    // 0x180c43b72: sub rax, rbx
    rax = v15628;

    // 0x180c43b75: sub rax, rsi
    rax = v15857;

    // 0x180c43b82: add rsi, rax
    rsi = t256;

    // 0x180c43b90: or r13, rdx
    r13 = v15840;

    // 0x180c43b96: imul rdi, r12
    rdi = t257;

    // 0x180c43b9a: add r15, rcx
    r15 = v15795;

    // 0x180c43b9d: add rdi, rcx
    rdi = v15912;

    // 0x180c43ba0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14464;

    // 0x180c43ba8: add r8, r15
    r8 = v15752;

    // 0x180c43baf: sub rdi, r15
    rdi = v15924;

    // 0x180c43bb2: mov r8, qword ptr [rbp - 0x28]
    r8 = v13350;

    // 0x180c43bb6: or r8, qword ptr [rbp - 0xc8]
    r8 = v15965;

    // 0x180c43bce: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13468;

    // 0x180c43bd2: sub rsi, r9
    rsi = t258;

    // 0x180c43bdf: add rsi, rcx
    rsi = t259;

    // 0x180c43be2: mov rax, r8
    rax = v15967;

    // 0x180c43be5: or rax, r14
    rax = v16014;

    // 0x180c43be8: mov rbx, r14
    rbx = v15813;

    // 0x180c43beb: imul rax, rsi
    rax = v16006;

    // 0x180c43bef: mov r11, qword ptr [rbp - 0x48]
    r11 = v13507;

    // 0x180c43bf3: sub r11, rax
    r11 = t260;

    // 0x180c43bf6: sub r11, r9
    r11 = t261;

    // 0x180c43bf9: add r11, rcx
    r11 = t262;

    // 0x180c43c0a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v14956;

    // 0x180c43c19: mov r10, qword ptr [rbp - 0x10]
    r10 = v15539;

    // 0x180c43c32: imul rcx, qword ptr [rbp - 0x40]
    rcx = t263;

    // 0x180c43c37: sub rcx, r10
    rcx = v16104;

    // 0x180c43c3a: mov r11, rbx
    r11 = v16023;

    // 0x180c43c41: mov r9, qword ptr [rbp - 8]
    r9 = v15560;

    // 0x180c43c45: sub r9, r10
    r9 = v16122;

    // 0x180c43c48: sub r9, r11
    r9 = v16124;

    // 0x180c43c4b: mov r12, r14
    r12 = v16061;

    // 0x180c43c56: or r8, r14
    r8 = v15967;

    // 0x180c43c63: add r10, r15
    r10 = v16164;

    // 0x180c43c6a: sub r15, r10
    r15 = v16057;

    // 0x180c43c77: add rdx, r15
    rdx = v16186;

    // 0x180c43c7a: mov r14, rbx
    r14 = v16023;

    // 0x180c43c85: sub r15, rdx
    r15 = v16178;

    // 0x180c43c92: add rbx, r15
    rbx = v16221;

    // 0x180c43c99: mov rdx, r12
    rdx = v16140;

    // 0x180c43c9c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v15110;

    // 0x180c43ca3: or rdx, r9
    rdx = v16237;

    // 0x180c43ca6: or rdx, r13
    rdx = v15898;

    // 0x180c43ca9: or rdx, r14
    rdx = v16196;

    // 0x180c43cb0: add rdi, qword ptr [rbp - 0x20]
    rdi = v15938;

    // 0x180c43cb4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v12977;

    // 0x180c43cbb: mov r14, qword ptr [rbp - 0x18]
    r14 = v15711;

    // 0x180c43cc8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16063;

    // 0x180c43ccc: sub rsi, rdi
    rsi = v16006;

    // 0x180c43cd2: add rax, qword ptr [rbp - 0x28]
    rax = t264;

    // 0x180c43cd6: add rax, rdi
    rax = v16316;

    // 0x180c43ce3: add rdi, rax
    rdi = t265;

    // 0x180c43ce6: or r8, r9
    r8 = v16157;

    // 0x180c43ce9: sub r15, rbx
    r15 = v16213;

    // 0x180c43cf6: add rax, r15
    rax = v16357;

    // 0x180c43cfd: or r9, r13
    r9 = v15898;

    // 0x180c43d04: add rdi, rsi
    rdi = v16334;

    // 0x180c43d16: imul rdi, qword ptr [rbp - 0x40]
    rdi = t266;

    // 0x180c43d1b: add rdi, qword ptr [rbp - 0x10]
    rdi = v16403;

    // 0x180c43d1f: add rdi, r11
    rdi = v16407;

    // 0x180c43d22: sub rcx, r11
    rcx = v16108;

    // 0x180c43d25: mov rsi, qword ptr [rbp - 8]
    rsi = v16142;

    // 0x180c43d29: add rdi, rsi
    rdi = v16415;

    // 0x180c43d2c: sub rcx, rsi
    rcx = v16423;

    // 0x180c43d33: add rcx, rdi
    rcx = v16433;

    // 0x180c43d4c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13320;

    // 0x180c43d53: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v13494;

    // 0x180c43d5a: sub rdi, r9
    rdi = t267;

    // 0x180c43d5d: sub rdi, rsi
    rdi = t268;

    // 0x180c43d60: mov r11, rdi
    r11 = v16493;

    // 0x180c43d6d: add rdi, r11
    rdi = t269;

    // 0x180c43d70: or r8, r13
    r8 = v16342;

    // 0x180c43d73: or r8, qword ptr [rbp - 0x50]
    r8 = v16513;

    // 0x180c43d77: imul r8, rdi
    r8 = v16505;

    // 0x180c43d7b: add rsi, r9
    rsi = t270;

    // 0x180c43d88: add rdi, rsi
    rdi = t271;

    // 0x180c43d8b: add rdi, r8
    rdi = t272;

    // 0x180c43da0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13535;

    // 0x180c43dc0: mov r11, qword ptr [rbp - 0x58]
    r11 = v14255;

    // 0x180c43dc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v13520;

    // 0x180c43dcc: add r8, r9
    r8 = v16590;

    // 0x180c43dd3: sub r9, r11
    r9 = v16578;

    // 0x180c43dd6: add r9, qword ptr [rbp - 0x80]
    r9 = v13834;

    // 0x180c43ddf: add rdi, r11
    rdi = v16600;

    // 0x180c43de2: sub r8, r11
    r8 = v16592;

    // 0x180c43de5: add rdi, r9
    rdi = v16620;

    // 0x180c43de8: sub r8, r9
    r8 = v16632;

    // 0x180c43def: add r8, rdi
    r8 = v16640;

    // 0x180c43dfa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v13281;

    // 0x180c43dfe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v15815;

    // 0x180c43e05: add rdx, rdi
    rdx = v16679;

    // 0x180c43e08: add rdx, qword ptr [rbp - 0x98]
    rdx = v16683;

    // 0x180c43e0f: mov r8, rdx
    r8 = v16691;

    // 0x180c43e1f: add rdx, qword ptr [rbp - 0x90]
    rdx = v16703;

    // 0x180c43e4a: add rsi, qword ptr [rbp - 0xe0]
    rsi = v13416;

    // 0x180c43e51: sub r15, rax
    r15 = v16349;

    // 0x180c43e5e: add rdx, r15
    rdx = v16775;

    // 0x180c43e65: add r10, rsi
    r10 = v16759;

    // 0x180c43e68: add r10, qword ptr [rbp - 0x30]
    r10 = v16789;

    // 0x180c43e6c: add r10, rbx
    r10 = v16797;

    // 0x180c43e6f: add r10, rax
    r10 = v16805;

    // 0x180c43e72: add r10, rdx
    r10 = v16813;

    // 0x180c43e8d: pop rbp
    rbp = v13254;

    // 0x18066f44a: mov rbp, rsp
    rbp = v16860;

    // 0x18066f44d: sub rsp, 0x160
    rsp = 0x7fff001fecd0;

    // 0x18066f454: mov rax, qword ptr [r12 + 0x170]
    rax = v16660;

    // 0x18066f463: mov r13, qword ptr [r12 + 0x178]
    r13 = v6548;

    // 0x18066f46b: mov r15, qword ptr [r12 + 0x198]
    r15 = v16711;

    // 0x18066f487: sub rcx, r13
    rcx = t273;

    // 0x18066f492: mov rdx, rcx
    rdx = v16910;

    // 0x18066f495: sub rdx, r10
    rdx = t274;

    // 0x18066f4b9: mov r8, rax
    r8 = v16967;

    // 0x18066f4bc: mov rbx, rax
    rbx = v16967;

    // 0x18066f4bf: xor r8, rdi
    r8 = v16969;

    // 0x18066f4c6: mov rcx, r8
    rcx = v16982;

    // 0x18066f4cd: mov rax, r8
    rax = v16982;

    // 0x18066f4e1: add r14, rdx
    r14 = t275;

    // 0x18066f4f5: mov rdi, rbx
    rdi = v16973;

    // 0x18066f4f8: xor rdi, rdx
    rdi = v17032;

    // 0x18066f4ff: mov rcx, rdi
    rcx = v17043;

    // 0x18066f506: mov r8, rdi
    r8 = v17043;

    // 0x18066f51a: mov r9, r8
    r9 = v17079;

    // 0x18066f534: mov rdi, rbx
    rdi = v16973;

    // 0x18066f537: xor rdi, rax
    rdi = v17101;

    // 0x18066f53e: mov rcx, rdi
    rcx = v17112;

    // 0x18066f545: mov r8, rdi
    r8 = v17112;

    // 0x18066f56f: or rcx, rdx
    rcx = v17094;

    // 0x18066f586: mov rdi, rbx
    rdi = v16973;

    // 0x18066f589: xor rdi, rdx
    rdi = v17206;

    // 0x18066f590: mov rcx, rdi
    rcx = v17217;

    // 0x18066f597: mov r8, rdi
    r8 = v17217;

    // 0x18066f5d0: mov rdi, rbx
    rdi = v16973;

    // 0x18066f5d3: xor rdi, rdx
    rdi = v17293;

    // 0x18066f5da: mov rcx, rdi
    rcx = v17304;

    // 0x18066f5e1: mov r9, rdi
    r9 = v17304;

    // 0x18066f603: mov rdx, rbx
    rdx = v16973;

    // 0x18066f606: xor rdx, rax
    rdx = v17362;

    // 0x18066f60d: mov rcx, rdx
    rcx = v17373;

    // 0x18066f614: mov rdi, rdx
    rdi = v17373;

    // 0x18066f628: mov rax, r9
    rax = v17358;

    // 0x18066f642: mov rdi, rbx
    rdi = v16973;

    // 0x18066f645: xor rdi, rdx
    rdi = v17431;

    // 0x18066f64c: mov rcx, rdi
    rcx = v17442;

    // 0x18066f653: mov r8, rdi
    r8 = v17442;

    // 0x18066f68e: mov r8, rbx
    r8 = v16973;

    // 0x18066f691: xor r8, rdi
    r8 = v17529;

    // 0x18066f698: mov rcx, r8
    rcx = v17540;

    // 0x18066f69f: mov r9, r8
    r9 = v17540;

    // 0x18066f6d2: mov r9, rcx
    r9 = v17628;

    // 0x18066f6e3: mov rdi, rbx
    rdi = v16973;

    // 0x18066f6e6: xor rdi, rdx
    rdi = v17643;

    // 0x18066f6ed: mov rcx, rdi
    rcx = v17654;

    // 0x18066f6f4: mov rax, rdi
    rax = v17654;

    // 0x18066f70f: mov rdi, rbx
    rdi = v16973;

    // 0x18066f712: xor rdi, rdx
    rdi = v17694;

    // 0x18066f719: mov rcx, rdi
    rcx = v17705;

    // 0x18066f720: mov rsi, rdi
    rsi = v17705;

    // 0x18066f73e: mov rdi, rbx
    rdi = v16973;

    // 0x18066f745: xor rdi, rdx
    rdi = v17752;

    // 0x18066f74c: mov rcx, rdi
    rcx = v17774;

    // 0x18066f753: mov r8, rdi
    r8 = v17774;

    // 0x18066f795: mov rdi, rbx
    rdi = v16973;

    // 0x18066f798: xor rdi, rdx
    rdi = v17857;

    // 0x18066f79f: mov rcx, rdi
    rcx = v17868;

    // 0x18066f7a6: mov r8, rdi
    r8 = v17868;

    // 0x18066f7e2: or rcx, r11
    rcx = v17944;

    // 0x18066f7e9: imul r14, rcx
    r14 = v17013;

    // 0x18066f7ff: mov rsi, rdx
    rsi = v18001;

    // 0x18066f813: mov r11, r15
    r11 = v16897;

    // 0x18066f819: sub rcx, r14
    rcx = t276;

    // 0x18066f826: add rdx, rcx
    rdx = t277;

    // 0x18066f829: add r10, r13
    r10 = t278;

    // 0x18066f82c: add r10, r14
    r10 = t279;

    // 0x18066f833: add r10, rdx
    r10 = v18061;

    // 0x18066f852: add rax, qword ptr [r12 + 0x50]
    rax = v6929;

    // 0x18066f85e: mov rax, qword ptr [r12]
    rax = v16274;

    // 0x18066f869: mov rax, qword ptr [r12 + 0x38]
    rax = v16264;

    // 0x18066f872: mov rax, qword ptr [r12 + 0x78]
    rax = v16382;

    // 0x18066f87e: mov rax, qword ptr [r12 + 0x80]
    rax = v16453;

    // 0x18066f88d: mov rax, qword ptr [r12 + 0xb8]
    rax = v6747;

    // 0x18066f89c: mov rax, qword ptr [r12 + 0xc0]
    rax = v7093;

    // 0x18066f8a8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v16549;

    // 0x18066f8b7: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6741;

    // 0x18066f8de: mov rax, r11
    rax = v18025;

    // 0x18066f8e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16910;

    // 0x18066f8e8: mov rcx, rdx
    rcx = v18259;

    // 0x18066f8eb: sub rcx, rsi
    rcx = t280;

    // 0x18066f8f8: add r9, rcx
    r9 = t281;

    // 0x18066f908: mov rcx, rdx
    rcx = v18259;

    // 0x18066f90b: sub rcx, r14
    rcx = t282;

    // 0x18066f918: add r10, rcx
    r10 = t283;

    // 0x18066f925: mov rdx, r15
    rdx = v18246;

    // 0x18066f928: xor rdx, r8
    rdx = v18310;

    // 0x18066f92f: mov rcx, rdx
    rcx = v18321;

    // 0x18066f936: mov rdi, rdx
    rdi = v18321;

    // 0x18066f94d: mov rbx, r15
    rbx = v18246;

    // 0x18066f950: xor rbx, r11
    rbx = v18357;

    // 0x18066f957: mov rcx, rbx
    rcx = v18368;

    // 0x18066f95e: mov rdx, rbx
    rdx = v18368;

    // 0x18066f980: mov r11, r15
    r11 = v18246;

    // 0x18066f983: xor r11, r8
    r11 = v18419;

    // 0x18066f98a: mov rcx, r11
    rcx = v18430;

    // 0x18066f991: mov rbx, r11
    rbx = v18430;

    // 0x18066f9cc: mov r11, r15
    r11 = v18246;

    // 0x18066f9cf: xor r11, r8
    r11 = v18502;

    // 0x18066f9d6: mov rcx, r11
    rcx = v18513;

    // 0x18066f9dd: mov rbx, r11
    rbx = v18513;

    // 0x18066f9fe: mov r13, qword ptr [rbp - 0x40]
    r13 = v17962;

    // 0x18066fa02: imul r9, r13
    r9 = v18273;

    // 0x18066fa0c: mov rdx, r15
    rdx = v18246;

    // 0x18066fa13: mov rdi, r15
    rdi = v18246;

    // 0x18066fa2c: sub r8, r15
    r8 = v18612;

    // 0x18066fa47: mov rdi, r15
    rdi = v18246;

    // 0x18066fa69: sub r14, r9
    r14 = t284;

    // 0x18066fa76: add rdx, r14
    rdx = t285;

    // 0x18066fa82: imul r10, rcx
    r10 = v18302;

    // 0x18066fa86: add rdx, r10
    rdx = t286;

    // 0x18066fa89: add rsi, qword ptr [rbp - 0x48]
    rsi = t287;

    // 0x18066fa8d: add rsi, r9
    rsi = t288;

    // 0x18066fa90: mov r9, qword ptr [rbp - 8]
    r9 = v18001;

    // 0x18066fa98: add rsi, rdx
    rsi = v18815;

    // 0x18066fab3: mov r10, qword ptr [rbp - 0x20]
    r10 = v18205;

    // 0x18066faec: imul rsi, r13
    rsi = v18887;

    // 0x18066fafa: add rcx, rdx
    rcx = v18923;

    // 0x18066fb22: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17628;

    // 0x18066fb2a: mov rax, qword ptr [rbp - 0x18]
    rax = v16910;

    // 0x18066fb2e: add rax, rsi
    rax = t289;

    // 0x18066fb31: imul rdx, rax
    rdx = v18995;

    // 0x18066fb40: mov rsi, rdi
    rsi = v18839;

    // 0x18066fb51: lea rdx, [rdi + rax]
    rdx = v19038;

    // 0x18066fb73: mov rdx, rsi
    rdx = v19085;

    // 0x18066fb92: mov rcx, rax
    rcx = v19118;

    // 0x18066fba6: mov rsi, r14
    rsi = v19147;

    // 0x18066fba9: mov rdi, rcx
    rdi = v19138;

    // 0x18066fbb3: sub r14, rcx
    r14 = v19147;

    // 0x18066fbb6: sub r14, rcx
    r14 = v19169;

    // 0x18066fbc3: mov rcx, r10
    rcx = v19187;

    // 0x18066fbca: mov r9, rcx
    r9 = v19196;

    // 0x18066fbcd: sub rcx, r10
    rcx = v19196;

    // 0x18066fbd0: sub rcx, r10
    rcx = v19205;

    // 0x18066fbda: sub r9, r10
    r9 = v19203;

    // 0x18066fbdd: sub rsi, rdi
    rsi = v19154;

    // 0x18066fbe0: mov r11, r9
    r11 = v19240;

    // 0x18066fbe7: mov r13, r15
    r13 = v18246;

    // 0x18066fbfc: mov rdi, r14
    rdi = v19177;

    // 0x18066fc03: mov rax, rsi
    rax = v19248;

    // 0x18066fc0a: mov r8, r9
    r8 = v19240;

    // 0x18066fc11: add r8, rcx
    r8 = v19213;

    // 0x18066fc1e: mov rdx, r8
    rdx = v19319;

    // 0x18066fc37: add r14, r8
    r14 = v19319;

    // 0x18066fc3a: add rsi, r9
    rsi = v19240;

    // 0x18066fc3d: add rsi, r12
    rsi = v19338;

    // 0x18066fc40: add rsi, r11
    rsi = v19258;

    // 0x18066fc43: add rax, rdi
    rax = v19294;

    // 0x18066fc46: add rax, rsi
    rax = v19390;

    // 0x18066fc54: sub rax, r15
    rax = v19406;

    // 0x18066fc5f: sub rax, rcx
    rax = v19428;

    // 0x18066fc96: mov rdi, rsi
    rdi = v19480;

    // 0x18066fca5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19118;

    // 0x18066fcb7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v19138;

    // 0x18066fcc2: or rdx, r10
    rdx = v19551;

    // 0x18066fd0a: mov rax, r9
    rax = v19623;

    // 0x18066fd3e: mov rdx, rsi
    rdx = v19480;

    // 0x18066fd41: xor rdx, rax
    rdx = v19770;

    // 0x18066fd48: mov rcx, rdx
    rcx = v19781;

    // 0x18066fd4f: mov r13, rdx
    r13 = v19781;

    // 0x18066fd63: mov r8, rsi
    r8 = v19480;

    // 0x18066fd66: xor r8, rdi
    r8 = v19810;

    // 0x18066fd6d: mov rcx, r8
    rcx = v19821;

    // 0x18066fd74: mov r9, r8
    r9 = v19821;

    // 0x18066fda6: mov rdi, rsi
    rdi = v19480;

    // 0x18066fda9: xor rdi, rdx
    rdi = v19888;

    // 0x18066fdb0: mov rcx, rdi
    rcx = v19899;

    // 0x18066fdb7: mov r8, rdi
    r8 = v19899;

    // 0x18066fde5: xor rsi, rax
    rsi = v19962;

    // 0x18066fdec: mov rcx, rsi
    rcx = v19971;

    // 0x18066fdf3: mov rdi, rsi
    rdi = v19971;

    // 0x18066fe30: mov r8, qword ptr [rbp - 0x30]
    r8 = v18782;

    // 0x18066fe3a: imul rax, qword ptr [rbp - 0x78]
    rax = v19221;

    // 0x18066fe3f: mov r12, qword ptr [rbp - 0x48]
    r12 = v16895;

    // 0x18066fe43: mov rcx, qword ptr [rbp - 0x88]
    rcx = v18965;

    // 0x18066fe4a: sub rcx, r12
    rcx = t290;

    // 0x18066fe4d: add rcx, qword ptr [rbp - 0x80]
    rcx = t291;

    // 0x18066fe51: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19003;

    // 0x18066fe55: sub rcx, rdx
    rcx = t292;

    // 0x18066fe58: add rcx, rax
    rcx = t293;

    // 0x18066fe5b: mov rax, qword ptr [rbp - 0x28]
    rax = v18945;

    // 0x18066fe5f: add rax, r12
    rax = t294;

    // 0x18066fe62: add rax, rdx
    rax = t295;

    // 0x18066fe65: mov r9, qword ptr [rbp - 8]
    r9 = v18001;

    // 0x18066fe6d: add rax, rcx
    rax = v20133;

    // 0x18066fe7e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v18250;

    // 0x18066fe88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16910;

    // 0x18066fe8c: mov rcx, rsi
    rcx = v20177;

    // 0x18066fe8f: sub rcx, rdi
    rcx = t296;

    // 0x18066fe9c: add rax, rcx
    rax = t297;

    // 0x18066fe9f: imul rax, qword ptr [rbp - 0x40]
    rax = v20191;

    // 0x18066feb1: sub rsi, rcx
    rsi = t298;

    // 0x18066febe: add rdx, rsi
    rdx = t299;

    // 0x18066fec4: sub rcx, rax
    rcx = t300;

    // 0x18066fed1: add rsi, rcx
    rsi = t301;

    // 0x18066fed4: imul rdx, r8
    rdx = v20222;

    // 0x18066fed8: add rsi, rdx
    rsi = t302;

    // 0x18066fedb: add rdi, r12
    rdi = t303;

    // 0x18066fede: add rdi, rax
    rdi = t304;

    // 0x18066fee5: add rdi, rsi
    rdi = v20276;

    // 0x18066fef9: mov r12, qword ptr [rbp - 0x60]
    r12 = v16973;

    // 0x18066fefd: mov rdx, r12
    rdx = v20309;

    // 0x18066ff00: xor rdx, rax
    rdx = v20307;

    // 0x18066ff07: mov rcx, rdx
    rcx = v20320;

    // 0x18066ff0e: mov rsi, rdx
    rsi = v20320;

    // 0x18066ff4f: mov rdi, r12
    rdi = v20309;

    // 0x18066ff52: xor rdi, rsi
    rdi = v20398;

    // 0x18066ff59: mov rcx, rdi
    rcx = v20409;

    // 0x18066ff60: mov r8, rdi
    r8 = v20409;

    // 0x18066ff6a: mov r15, qword ptr [rbp - 0x58]
    r15 = v17516;

    // 0x18066ff7f: sub r8, rax
    r8 = v20458;

    // 0x18066ff99: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v16952;

    // 0x18066ffa0: mov r8, rbx
    r8 = v20485;

    // 0x18066ffa3: xor r8, rdi
    r8 = v20483;

    // 0x18066ffaa: mov rcx, r8
    rcx = v20496;

    // 0x18066ffb1: mov rsi, r8
    rsi = v20496;

    // 0x18066ffc8: mov r11, rbx
    r11 = v20485;

    // 0x18066ffcb: xor r11, r9
    r11 = v20532;

    // 0x18066ffd2: mov rcx, r11
    rcx = v20543;

    // 0x18066ffd9: mov r8, r11
    r8 = v20543;

    // 0x18066fffb: mov r9, rbx
    r9 = v20485;

    // 0x18066fffe: xor r9, rdi
    r9 = v20594;

    // 0x180670005: mov rcx, r9
    rcx = v20605;

    // 0x18067000c: mov r11, r9
    r11 = v20605;

    // 0x18067005c: mov r9, rbx
    r9 = v20485;

    // 0x18067005f: xor r9, r8
    r9 = v20712;

    // 0x180670066: mov rcx, r9
    rcx = v20723;

    // 0x18067006d: mov r11, r9
    r11 = v20723;

    // 0x1806700a2: mov r9, rcx
    r9 = v20801;

    // 0x1806700b3: mov rdi, r12
    rdi = v20309;

    // 0x1806700b6: xor rdi, rsi
    rdi = v20821;

    // 0x1806700bd: mov rcx, rdi
    rcx = v20832;

    // 0x1806700c4: mov r8, rdi
    r8 = v20832;

    // 0x1806700dc: add rdx, rax
    rdx = v20377;

    // 0x1806700df: sub r8, rdx
    r8 = v20872;

    // 0x1806700ef: imul rax, r9
    rax = v20897;

    // 0x1806700f3: add rax, rdx
    rax = v20905;

    // 0x18067010d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v18839;

    // 0x180670114: mov r9, r14
    r9 = v20929;

    // 0x180670117: xor r9, r8
    r9 = v20927;

    // 0x18067011e: mov rcx, r9
    rcx = v20940;

    // 0x180670125: mov rdi, r9
    rdi = v20940;

    // 0x180670132: mov r13, qword ptr [rbp - 8]
    r13 = v18001;

    // 0x180670148: or rcx, rsi
    rcx = v20973;

    // 0x180670160: sub rsi, rdx
    rsi = v21035;

    // 0x180670174: mov r10, r14
    r10 = v20929;

    // 0x180670177: xor r10, r9
    r10 = v21062;

    // 0x18067017e: mov rcx, r10
    rcx = v21073;

    // 0x180670185: mov r8, r10
    r8 = v21073;

    // 0x1806701b0: mov r10, r14
    r10 = v20929;

    // 0x1806701b3: xor r10, rdi
    r10 = v21129;

    // 0x1806701ba: mov rcx, r10
    rcx = v21140;

    // 0x1806701c1: mov r11, r10
    r11 = v21140;

    // 0x1806701e2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v18782;

    // 0x180670208: mov r9, r14
    r9 = v20929;

    // 0x18067020b: xor r9, rdi
    r9 = v21238;

    // 0x180670212: mov rcx, r9
    rcx = v21249;

    // 0x180670219: mov r10, r9
    r10 = v21249;

    // 0x180670248: mov r11, rdi
    r11 = v21312;

    // 0x180670259: xor r14, rdi
    r14 = v21332;

    // 0x180670260: mov rcx, r14
    rcx = v21341;

    // 0x180670267: mov r10, r14
    r10 = v21341;

    // 0x180670282: mov rcx, r10
    rcx = v21381;

    // 0x180670288: sub rcx, rdx
    rcx = v21401;

    // 0x18067028b: sub rcx, rsi
    rcx = v21409;

    // 0x1806702a2: add rax, rdx
    rax = v21435;

    // 0x1806702a5: add rax, rsi
    rax = v21443;

    // 0x1806702b9: add rcx, rdi
    rcx = v21461;

    // 0x1806702c3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18246;

    // 0x1806702e9: mov r14, qword ptr [rbp - 0x70]
    r14 = v18153;

    // 0x1806702ed: imul rsi, r14
    rsi = t305;

    // 0x1806702f5: mov r13, r15
    r13 = v20440;

    // 0x1806702f8: or r13, qword ptr [rbp - 0x50]
    r13 = v18097;

    // 0x18067030a: imul r14, r8
    r14 = t306;

    // 0x180670314: mov rcx, rdx
    rcx = v21492;

    // 0x180670334: mov rax, rdx
    rax = v21492;

    // 0x180670340: mov r9, rdx
    r9 = v21492;

    // 0x180670343: mov rsi, rdx
    rsi = v21492;

    // 0x180670377: mov r11, rsi
    r11 = v21637;

    // 0x18067037a: mov r10, rsi
    r10 = v21637;

    // 0x1806703b0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20147;

    // 0x1806703b4: mov r12, qword ptr [rax + rcx]
    r12 = v18839;

    // 0x1806703d8: add rdi, r14
    rdi = t307;

    // 0x1806703e5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16973;

    // 0x1806703e9: mov r10, rsi
    r10 = v21877;

    // 0x1806703ec: xor r10, rax
    r10 = v21875;

    // 0x1806703f3: mov rcx, r10
    rcx = v21888;

    // 0x1806703fa: mov rdx, r10
    rdx = v21888;

    // 0x180670401: shr rdx, cl
    rdx = v21903;

    // 0x180670404: add rdi, r9
    rdi = t308;

    // 0x180670411: xor rsi, r11
    rsi = v21925;

    // 0x180670418: mov rcx, rsi
    rcx = v21934;

    // 0x18067041f: mov r9, rsi
    r9 = v21934;

    // 0x180670458: sub r14, rdi
    r14 = v21566;

    // 0x18067045b: add rsi, r14
    rsi = t309;

    // 0x18067045e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v22023;

    // 0x18067046b: mov r10, rdx
    r10 = v22035;

    // 0x18067046e: or r10, rcx
    r10 = v22037;

    // 0x180670474: add r10, rdx
    r10 = v22048;

    // 0x18067047e: add rdx, rcx
    rdx = v22037;

    // 0x1806704a3: or r10, r11
    r10 = v22113;

    // 0x1806704a6: mov rdx, r14
    rdx = v22015;

    // 0x1806704a9: sub rdx, rsi
    rdx = t310;

    // 0x1806704ac: lea r11, [rdx + r10]
    r11 = v22138;

    // 0x1806704bb: mov r13, rbx
    r13 = v22152;

    // 0x1806704be: or r13, rcx
    r13 = v22037;

    // 0x1806704c1: add rcx, rbx
    rcx = v22037;

    // 0x1806704c7: add r13, rbx
    r13 = v22171;

    // 0x1806704e2: add r13, r14
    r13 = v22015;

    // 0x1806704e9: add r13, rax
    r13 = v22235;

    // 0x1806704ef: imul r8, qword ptr [rbp - 0x70]
    r8 = t311;

    // 0x1806704f4: sub r8, rdi
    r8 = v22265;

    // 0x1806704f7: sub r8, rsi
    r8 = t312;

    // 0x180670508: add rax, rdx
    rax = v22138;

    // 0x18067050b: add rdi, qword ptr [rbp - 0x78]
    rdi = v21529;

    // 0x18067050f: sub r13, rsi
    r13 = t313;

    // 0x180670512: add rdi, rsi
    rdi = t314;

    // 0x180670515: sub r13, r11
    r13 = v22307;

    // 0x180670518: sub r8, r11
    r8 = v22277;

    // 0x18067051b: sub rax, r11
    rax = v22291;

    // 0x18067051e: add rdi, r11
    rdi = v22315;

    // 0x180670526: sub r8, r13
    r8 = v22331;

    // 0x180670529: sub rax, r13
    rax = v22339;

    // 0x18067052c: add rdi, r13
    rdi = v22347;

    // 0x180670534: sub rax, r8
    rax = v22367;

    // 0x180670537: add rdi, r8
    rdi = v22375;

    // 0x18067053f: add rdi, rax
    rdi = v22395;

    // 0x180670550: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v18250;

    // 0x180670567: mov rbx, rcx
    rbx = v22439;

    // 0x18067056a: mov r14, qword ptr [rbp - 0x108]
    r14 = v18166;

    // 0x180670571: sub rbx, r14
    rbx = t315;

    // 0x180670579: add r14, rbx
    r14 = v22449;

    // 0x180670589: sub rax, r14
    rax = t316;

    // 0x180670596: add r11, rax
    r11 = t317;

    // 0x1806705b8: add r14, r11
    r14 = v22463;

    // 0x1806705c0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16895;

    // 0x1806705c4: lea r12d, [rdx + rax]
    r12 = t318;

    // 0x1806705c8: and r12d, r15d
    r12 = t319;

    // 0x1806705cb: mov r10, rdx
    r10 = v22538;

    // 0x1806705ce: mov r8, rdx
    r8 = v22538;

    // 0x1806705d1: shr r10, 0x1d
    r10 = t320;

    // 0x1806705d5: mov rdi, rax
    rdi = v22509;

    // 0x1806705e7: seta dl
    rdx = t321;

    // 0x1806705ea: add r10d, edx
    r10 = t322;

    // 0x1806705ed: add edi, r10d
    rdi = t322;

    // 0x1806705f0: and r15d, edi
    r15 = t323;

    // 0x1806705f3: shl rdi, 0x1d
    rdi = t324;

    // 0x1806705f7: or r12, rdi
    r12 = t325;

    // 0x1806705fa: shr r8, 0x3a
    r8 = t326;

    // 0x180670602: add al, r8b
    rax = t327;

    // 0x180670612: mov rdi, qword ptr [rbp - 0x88]
    rdi = v20288;

    // 0x180670619: mov rsi, qword ptr [rsi + rdi]
    rsi = v18839;

    // 0x18067061d: seta dil
    rdi = t328;

    // 0x180670628: sete r10b
    r10 = t329;

    // 0x18067062c: and dl, r10b
    rdx = t330;

    // 0x18067062f: or dl, dil
    rdx = t331;

    // 0x180670632: add dl, al
    rdx = t332;

    // 0x18067063e: and r12, rax
    r12 = t333;

    // 0x180670641: movzx eax, dl
    rax = t334;

    // 0x180670644: shl rax, 0x3a
    rax = t335;

    // 0x180670648: or r12, rax
    r12 = t336;

    // 0x180670655: mov rax, rsi
    rax = v22670;

    // 0x18067065b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v21503;

    // 0x180670666: lea rdx, [rsi + r15]
    rdx = v22732;

    // 0x18067066a: mov r13, rsi
    r13 = v22670;

    // 0x180670671: mov rdi, rdx
    rdi = v22754;

    // 0x180670674: sub rdx, rax
    rdx = v22754;

    // 0x180670677: mov r8, r12
    r8 = v22725;

    // 0x18067067a: sub r8, r14
    r8 = t337;

    // 0x18067067d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v20801;

    // 0x180670681: imul r8, rsi
    r8 = v22781;

    // 0x180670692: mov r10, r13
    r10 = v22756;

    // 0x1806706ca: add r11, rbx
    r11 = v22459;

    // 0x1806706db: sub r10, r14
    r10 = t338;

    // 0x1806706de: sub r15, r14
    r15 = t339;

    // 0x1806706e1: lea rax, [r14 + r8]
    rax = t340;

    // 0x1806706e5: sub r10, r8
    r10 = t341;

    // 0x1806706e8: add r11, r8
    r11 = v22791;

    // 0x1806706eb: sub r15, r8
    r15 = t342;

    // 0x1806706f3: add rax, r10
    rax = v22934;

    // 0x1806706f6: add r11, r10
    r11 = v22944;

    // 0x1806706f9: sub r15, r10
    r15 = v22952;

    // 0x1806706fc: neg r11
    r11 = t343;

    // 0x1806706ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v21205;

    // 0x180670707: add rax, r11
    rax = v22964;

    // 0x18067070a: sub r15, r11
    r15 = v22980;

    // 0x18067070d: mov r14, qword ptr [rbp - 8]
    r14 = v21312;

    // 0x180670715: add r15, rax
    r15 = v23002;

    // 0x180670733: mov rdi, qword ptr [rbp - 0x110]
    rdi = v18179;

    // 0x18067073a: mov rax, rdi
    rax = v23054;

    // 0x18067073d: imul rax, rbx
    rax = t344;

    // 0x180670741: add rcx, rax
    rcx = v23058;

    // 0x180670749: sub rax, rcx
    rax = v23058;

    // 0x18067074c: mov r8, qword ptr [rbp - 0x28]
    r8 = v21820;

    // 0x180670750: add r8, rax
    r8 = v23074;

    // 0x180670758: lea r11, [rax + r10]
    r11 = t345;

    // 0x18067075c: sub r11, r8
    r11 = v23096;

    // 0x180670769: add r11, r9
    r11 = t346;

    // 0x18067076c: imul r11, rsi
    r11 = v23108;

    // 0x180670770: add r11, r8
    r11 = v23116;

    // 0x180670773: mov r8, qword ptr [rbp - 0xe8]
    r8 = v19625;

    // 0x18067077a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v19575;

    // 0x180670781: add r8, r9
    r8 = v23130;

    // 0x18067079f: imul r13, rdi
    r13 = t347;

    // 0x1806707a3: add r13, rcx
    r13 = v23159;

    // 0x1806707a6: add r13, r11
    r13 = t348;

    // 0x1806707b0: mov r9, qword ptr [rbp - 0x20]
    r9 = v19693;

    // 0x1806707bc: or r9, r8
    r9 = v23150;

    // 0x1806707bf: mov r8, qword ptr [rbp - 0xf8]
    r8 = v19719;

    // 0x1806707ca: add r8, qword ptr [rbp - 0x100]
    r8 = v19673;

    // 0x1806707d4: imul rbx, rdi
    rbx = t349;

    // 0x1806707d8: sub rax, r11
    rax = t350;

    // 0x1806707db: sub rbx, r11
    rbx = t351;

    // 0x1806707de: sub rbx, rcx
    rbx = v23247;

    // 0x1806707e1: add r8, rax
    r8 = t352;

    // 0x1806707f6: add r11, rax
    r11 = t353;

    // 0x1806707f9: add rax, r9
    rax = t354;

    // 0x180670801: add r13, rax
    r13 = v23171;

    // 0x180670804: sub r8, rax
    r8 = v23263;

    // 0x180670807: sub rbx, rax
    rbx = v23255;

    // 0x18067080a: sub r11, rax
    r11 = v23288;

    // 0x18067080d: mov rax, r8
    rax = v23316;

    // 0x180670810: mov r10, qword ptr [rbp - 0x38]
    r10 = v20998;

    // 0x180670818: add r13, rax
    r13 = v23308;

    // 0x18067081b: sub rbx, rax
    rbx = v23324;

    // 0x18067081e: sub r11, rax
    r11 = v23332;

    // 0x180670825: add r13, rbx
    r13 = v23348;

    // 0x180670828: sub r11, rbx
    r11 = v23364;

    // 0x18067082f: add r11, r13
    r11 = v23376;

    // 0x18067083f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v18192;

    // 0x180670846: imul rax, rdi
    rax = t355;

    // 0x180670854: mov rcx, qword ptr [rbp - 0x120]
    rcx = v18218;

    // 0x18067085b: mov r14, rcx
    r14 = v23421;

    // 0x18067085e: imul r14, rbx
    r14 = t356;

    // 0x180670862: mov rsi, qword ptr [rbp - 0x60]
    rsi = v22670;

    // 0x180670866: add rsi, r14
    rsi = v23425;

    // 0x180670869: mov r8, qword ptr [rbp - 0x68]
    r8 = v21546;

    // 0x18067087f: mov r13, r8
    r13 = v23445;

    // 0x180670886: add r13, rax
    r13 = v23415;

    // 0x18067089b: imul rax, rdi
    rax = t357;

    // 0x18067089f: add rax, r8
    rax = v23473;

    // 0x1806708a2: add rax, r12
    rax = t358;

    // 0x1806708a5: imul rdi, r9
    rdi = t359;

    // 0x1806708a9: add rdi, r8
    rdi = v23493;

    // 0x1806708ac: mov r12, qword ptr [rbp - 0x10]
    r12 = v20801;

    // 0x1806708b0: imul rax, r12
    rax = v23485;

    // 0x1806708b4: add r13, rax
    r13 = t360;

    // 0x1806708b7: sub rdi, rax
    rdi = t361;

    // 0x1806708ba: mov r8, rdx
    r8 = v22996;

    // 0x1806708bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v20973;

    // 0x1806708c1: or r8, rdx
    r8 = v23529;

    // 0x1806708c4: or r8, r10
    r8 = v23342;

    // 0x1806708c7: mov r10, qword ptr [rbp - 8]
    r10 = v21312;

    // 0x1806708cb: or r8, r10
    r8 = v23545;

    // 0x1806708d2: add rdi, r13
    rdi = v23511;

    // 0x1806708e6: imul rax, rcx
    rax = t362;

    // 0x1806708ed: imul rbx, rcx
    rbx = t363;

    // 0x1806708f1: add rax, rsi
    rax = v23579;

    // 0x1806708f4: sub rbx, rsi
    rbx = v23590;

    // 0x1806708f7: sub r14, rsi
    r14 = v23425;

    // 0x1806708fa: mov r9, rbx
    r9 = v23602;

    // 0x1806708fd: imul r9, r12
    r9 = v23618;

    // 0x180670901: mov r13, qword ptr [rbp - 0xb0]
    r13 = v18250;

    // 0x180670913: mov rdi, qword ptr [rbp - 0x28]
    rdi = v21820;

    // 0x18067091a: lea rsi, [r14 + rdi]
    rsi = v23610;

    // 0x18067091e: sub rsi, r9
    rsi = t364;

    // 0x180670925: lea rcx, [r9 + rsi]
    rcx = v23620;

    // 0x180670929: add rax, rcx
    rax = t365;

    // 0x18067092c: sub rbx, rcx
    rbx = t366;

    // 0x18067092f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v18839;

    // 0x180670936: mov r12, rdx
    r12 = v23684;

    // 0x18067094d: add r12, r14
    r12 = v23610;

    // 0x180670950: add rcx, r14
    rcx = v23610;

    // 0x180670953: sub r12, r9
    r12 = t367;

    // 0x180670956: sub rcx, r9
    rcx = t368;

    // 0x180670959: sub r12, rsi
    r12 = v23719;

    // 0x18067095c: sub rcx, rsi
    rcx = v23727;

    // 0x18067095f: mov r14, qword ptr [rbp - 0x38]
    r14 = v20998;

    // 0x180670967: add rax, r12
    rax = v23668;

    // 0x18067096a: sub rbx, r12
    rbx = v23676;

    // 0x18067096d: sub rcx, r12
    rcx = v23743;

    // 0x180670970: mov r13, qword ptr [rbp - 0x30]
    r13 = v21205;

    // 0x180670978: add rax, rbx
    rax = v23757;

    // 0x18067097b: sub rcx, rbx
    rcx = v23773;

    // 0x180670982: add rcx, rax
    rcx = v23787;

    // 0x180670985: mov rsi, qword ptr [rbp - 0x128]
    rsi = v18231;

    // 0x18067098c: mov r10, qword ptr [rbp - 0x48]
    r10 = v23034;

    // 0x1806709a2: mov r9, qword ptr [rbp - 0x98]
    r9 = v20772;

    // 0x1806709b7: mov rbx, qword ptr [rbp - 0x140]
    rbx = v17273;

    // 0x1806709be: or rbx, qword ptr [rbp - 0x148]
    rbx = v17186;

    // 0x1806709c5: mov r12, qword ptr [rbp - 0x118]
    r12 = v16272;

    // 0x1806709cc: mov rbx, qword ptr [rbp - 0x90]
    rbx = v21473;

    // 0x1806709d7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v22407;

    // 0x1806709ed: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v23558;

    // 0x180670a0b: or r9, r8
    r9 = v23547;

    // 0x180670a12: mov rax, r10
    rax = v23817;

    // 0x180670a22: add rax, r9
    rax = v23961;

    // 0x180670a2d: mov rax, qword ptr [rbp - 0xd8]
    rax = v16952;

    // 0x180670a34: mov rcx, rdx
    rcx = v23684;

    // 0x180670a37: sub rax, rdx
    rax = v23996;

    // 0x180670a3a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v17944;

    // 0x180670a41: mov r10, qword ptr [rbp - 0x10]
    r10 = v20801;

    // 0x180670a45: or rdx, r10
    rdx = v24008;

    // 0x180670a4c: add rdx, rcx
    rdx = v23998;

    // 0x180670a59: mov rcx, qword ptr [rbp - 0x20]
    rcx = v23204;

    // 0x180670a61: sub rcx, rdx
    rcx = v24033;

    // 0x180670a64: imul rcx, qword ptr [rbp - 0x18]
    rcx = 0x0;

    // 0x180670a69: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v18246;

    // 0x180670a70: sub rdi, rdx
    rdi = v24051;

    // 0x180670a73: sub rdi, rcx
    rdi = v24053;

    // 0x180670a76: imul rdi, r14
    rdi = 0x0;

    // 0x180670a7a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v16882;

    // 0x180670a81: sub rsi, rdx
    rsi = v24073;

    // 0x180670a84: sub rax, rdx
    rax = v24035;

    // 0x180670a87: add rdx, rcx
    rdx = v24047;

    // 0x180670a8a: sub rsi, rcx
    rsi = v24075;

    // 0x180670a8d: sub rax, rcx
    rax = v24083;

    // 0x180670a90: add rdx, rdi
    rdx = v24069;

    // 0x180670a93: sub rsi, rdi
    rsi = v24099;

    // 0x180670a96: sub rax, rdi
    rax = v24107;

    // 0x180670a99: imul rsi, r13
    rsi = 0x0;

    // 0x180670a9d: add rdx, rsi
    rdx = v24139;

    // 0x180670aa0: sub rax, rsi
    rax = v24131;

    // 0x180670aa3: mov r9, qword ptr [rbp - 8]
    r9 = v21312;

    // 0x180670aab: add rax, rdx
    rax = v24143;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t376;
    *(uint8_t*)0x7fff001fee7e = t377;
    *(uint8_t*)0x7fff001fee7d = t378;
    *(uint8_t*)0x7fff001fee7c = t379;
    *(uint8_t*)0x7fff001fee7b = t380;
    *(uint8_t*)0x7fff001fee7a = t381;
    *(uint8_t*)0x7fff001fee79 = t382;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t390;
    *(uint8_t*)0x7fff001feebe = t391;
    *(uint8_t*)0x7fff001feebd = t392;
    *(uint8_t*)0x7fff001feebc = t393;
    *(uint8_t*)0x7fff001feebb = t394;
    *(uint8_t*)0x7fff001feeba = t395;
    *(uint8_t*)0x7fff001feeb9 = t396;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t397;
    *(uint8_t*)0x7fff001feec6 = t398;
    *(uint8_t*)0x7fff001feec5 = t399;
    *(uint8_t*)0x7fff001feec4 = t400;
    *(uint8_t*)0x7fff001feec3 = t401;
    *(uint8_t*)0x7fff001feec2 = t402;
    *(uint8_t*)0x7fff001feec1 = t403;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t404;
    *(uint8_t*)0x7fff001feee6 = t405;
    *(uint8_t*)0x7fff001feee5 = t406;
    *(uint8_t*)0x7fff001feee4 = t407;
    *(uint8_t*)0x7fff001feee3 = t408;
    *(uint8_t*)0x7fff001feee2 = t409;
    *(uint8_t*)0x7fff001feee1 = t410;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t411;
    *(uint8_t*)0x7fff001feefe = t412;
    *(uint8_t*)0x7fff001feefd = t413;
    *(uint8_t*)0x7fff001feefc = t414;
    *(uint8_t*)0x7fff001feefb = t415;
    *(uint8_t*)0x7fff001feefa = t416;
    *(uint8_t*)0x7fff001feef9 = t417;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t418;
    *(uint8_t*)0x7fff001fef0e = t419;
    *(uint8_t*)0x7fff001fef0d = t420;
    *(uint8_t*)0x7fff001fef0c = t421;
    *(uint8_t*)0x7fff001fef0b = t422;
    *(uint8_t*)0x7fff001fef0a = t423;
    *(uint8_t*)0x7fff001fef09 = t424;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t425;
    *(uint8_t*)0x7fff001fef36 = t426;
    *(uint8_t*)0x7fff001fef35 = t427;
    *(uint8_t*)0x7fff001fef34 = t428;
    *(uint8_t*)0x7fff001fef33 = t429;
    *(uint8_t*)0x7fff001fef32 = t430;
    *(uint8_t*)0x7fff001fef31 = t431;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t439;
    *(uint8_t*)0x7fff001fef7e = t440;
    *(uint8_t*)0x7fff001fef7d = t441;
    *(uint8_t*)0x7fff001fef7c = t442;
    *(uint8_t*)0x7fff001fef7b = t443;
    *(uint8_t*)0x7fff001fef7a = t444;
    *(uint8_t*)0x7fff001fef79 = t445;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t446;
    *(uint8_t*)0x7fff001fefbe = t447;
    *(uint8_t*)0x7fff001fefbd = t448;
    *(uint8_t*)0x7fff001fefbc = t449;
    *(uint8_t*)0x7fff001fefbb = t450;
    *(uint8_t*)0x7fff001fefba = t451;
    *(uint8_t*)0x7fff001fefb9 = t452;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d4b3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180edc5d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180edc5e7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806299dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t446;
    *(uint8_t*)0x7fff001fee36 = t447;
    *(uint8_t*)0x7fff001fee35 = t448;
    *(uint8_t*)0x7fff001fee34 = t449;
    *(uint8_t*)0x7fff001fee33 = t450;
    *(uint8_t*)0x7fff001fee32 = t451;
    *(uint8_t*)0x7fff001fee31 = t452;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806299ff: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x180629a1f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcd33b6968cb087a1;

    // 0x180629a28: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2837;

    // 0x180629a38: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcd33b6968cb087a2;

    // 0x180629a96: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v2961;

    // 0x180629b5b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9a66bcc3bce6ef70;

    // 0x180629b79: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v3213;

    // 0x180629b85: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3237;

    // 0x180629ba5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2760cd93e2c846e4;

    // 0x180629bae: mov dword ptr [rbp - 4], esi
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x180629bd0: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t460;
    *(uint8_t*)0x7fff001feda6 = t461;
    *(uint8_t*)0x7fff001feda5 = t462;
    *(uint8_t*)0x7fff001feda4 = t463;
    *(uint8_t*)0x7fff001feda3 = t464;
    *(uint8_t*)0x7fff001feda2 = t465;
    *(uint8_t*)0x7fff001feda1 = t466;
    *(uint64_t*)0x7fff001feda0 = v2919;

    // 0x180629bfa: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3368;

    // 0x180629c08: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t467;
    *(uint8_t*)0x7fff001fee16 = t468;
    *(uint8_t*)0x7fff001fee15 = t469;
    *(uint8_t*)0x7fff001fee14 = t470;
    *(uint8_t*)0x7fff001fee13 = t471;
    *(uint8_t*)0x7fff001fee12 = t472;
    *(uint8_t*)0x7fff001fee11 = t473;
    *(uint64_t*)0x7fff001fee10 = v3395;

    // 0x180629c1c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t474;
    *(uint8_t*)0x7fff001fed9e = t475;
    *(uint8_t*)0x7fff001fed9d = t476;
    *(uint8_t*)0x7fff001fed9c = t477;
    *(uint8_t*)0x7fff001fed9b = t478;
    *(uint8_t*)0x7fff001fed9a = t479;
    *(uint8_t*)0x7fff001fed99 = t480;
    *(uint64_t*)0x7fff001fed98 = v3420;

    // 0x180629c7a: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3532;

    // 0x180629d1a: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v3713;

    // 0x180629d73: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfdad631c24f34a32;

    // 0x180629d86: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3835;

    // 0x180629e50: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4080;

    // 0x180629e67: cmp r9, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x180629e6e: mov r11d, esi
    *(bytes<0>*)<sym> = t482;

    // 0x180629e71: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb4 = t483;
    *(uint32_t*)0x7fff001fedb4 = t482;

    // 0x180629eaf: cmp r9, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x180629eb6: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = t485;

    // 0x180629ef2: cmp r9, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x180629efd: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint32_t*)0x7fff001fedbc = t488;

    // 0x180629f00: mov ebx, esi
    *(bytes<0>*)<sym> = t485;

    // 0x180629f05: and ecx, r15d
    *(bytes<0>*)<sym> = t489;

    // 0x180629f2d: movzx ecx, bl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x180629f30: and r9d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x180629f33: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t493;
    *(uint8_t*)0x7fff001fedf6 = t494;
    *(uint8_t*)0x7fff001fedf5 = t495;
    *(uint8_t*)0x7fff001fedf4 = t496;
    *(uint8_t*)0x7fff001fedf3 = t497;
    *(uint8_t*)0x7fff001fedf2 = t498;
    *(uint8_t*)0x7fff001fedf1 = t499;
    *(uint64_t*)0x7fff001fedf0 = v4359;

    // 0x180629f41: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t500;
    *(uint8_t*)0x7fff001fed56 = t501;
    *(uint8_t*)0x7fff001fed55 = t502;
    *(uint8_t*)0x7fff001fed54 = t503;
    *(uint8_t*)0x7fff001fed53 = t504;
    *(uint8_t*)0x7fff001fed52 = t505;
    *(uint8_t*)0x7fff001fed51 = t506;
    *(uint64_t*)0x7fff001fed50 = v4388;

    // 0x180629f4e: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3989;

    // 0x180629f55: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4093;

    // 0x180629f70: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t507;
    *(uint8_t*)0x7fff001fedfe = t508;
    *(uint8_t*)0x7fff001fedfd = t509;
    *(uint8_t*)0x7fff001fedfc = t510;
    *(uint8_t*)0x7fff001fedfb = t511;
    *(uint8_t*)0x7fff001fedfa = t512;
    *(uint8_t*)0x7fff001fedf9 = t513;
    *(uint64_t*)0x7fff001fedf8 = v4458;

    // 0x180629f80: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3709;

    // 0x180629f87: cmp r13, rax
    *(bytes<0>*)<sym> = 0xedf71d35eb823ac;

    // 0x180629feb: mov dword ptr [rbp - 0x70], r15d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x18062a009: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4645;

    // 0x18062a023: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x509f12775515cbae;

    // 0x18062a035: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t514;
    *(uint8_t*)0x7fff001fed6e = t515;
    *(uint8_t*)0x7fff001fed6d = t516;
    *(uint8_t*)0x7fff001fed6c = t517;
    *(uint8_t*)0x7fff001fed6b = t518;
    *(uint8_t*)0x7fff001fed6a = t519;
    *(uint8_t*)0x7fff001fed69 = t520;
    *(uint64_t*)0x7fff001fed68 = v4692;

    // 0x18062a040: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t521;
    *(uint8_t*)0x7fff001fedde = t522;
    *(uint8_t*)0x7fff001feddd = t523;
    *(uint8_t*)0x7fff001feddc = t524;
    *(uint8_t*)0x7fff001feddb = t525;
    *(uint8_t*)0x7fff001fedda = t526;
    *(uint8_t*)0x7fff001fedd9 = t527;
    *(uint64_t*)0x7fff001fedd8 = v4705;

    // 0x18062a04b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t528;
    *(uint8_t*)0x7fff001fed5e = t529;
    *(uint8_t*)0x7fff001fed5d = t530;
    *(uint8_t*)0x7fff001fed5c = t531;
    *(uint8_t*)0x7fff001fed5b = t532;
    *(uint8_t*)0x7fff001fed5a = t533;
    *(uint8_t*)0x7fff001fed59 = t534;
    *(uint64_t*)0x7fff001fed58 = v4718;

    // 0x18062a059: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t535;
    *(uint8_t*)0x7fff001fedd6 = t536;
    *(uint8_t*)0x7fff001fedd5 = t537;
    *(uint8_t*)0x7fff001fedd4 = t538;
    *(uint8_t*)0x7fff001fedd3 = t539;
    *(uint8_t*)0x7fff001fedd2 = t540;
    *(uint8_t*)0x7fff001fedd1 = t541;
    *(uint64_t*)0x7fff001fedd0 = v4731;

    // 0x18062a064: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t542;
    *(uint8_t*)0x7fff001fed76 = t543;
    *(uint8_t*)0x7fff001fed75 = t544;
    *(uint8_t*)0x7fff001fed74 = t545;
    *(uint8_t*)0x7fff001fed73 = t546;
    *(uint8_t*)0x7fff001fed72 = t547;
    *(uint8_t*)0x7fff001fed71 = t548;
    *(uint64_t*)0x7fff001fed70 = v4744;

    // 0x18062a07d: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4761;

    // 0x18062a0dc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x55ee0cdf91f26c34;

    // 0x18062a11d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x93abf9cd665fe17a;

    // 0x18062a12b: movups xmmword ptr [rdi + rcx], xmm0
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x18062a135: mov dword ptr [rbp - 0x6c], edx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x18062a13b: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18062a17e: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v4690;

    // 0x18062a18b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5103;

    // 0x18062a1c8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v5194;

    // 0x18062a20e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5255;

    // 0x18062a22a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5290;

    // 0x18062a246: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t556;
    *(uint8_t*)0x7fff001fee0e = t557;
    *(uint8_t*)0x7fff001fee0d = t558;
    *(uint8_t*)0x7fff001fee0c = t559;
    *(uint8_t*)0x7fff001fee0b = t560;
    *(uint8_t*)0x7fff001fee0a = t561;
    *(uint8_t*)0x7fff001fee09 = t562;
    *(uint64_t*)0x7fff001fee08 = v5325;

    // 0x18062a261: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5351;

    // 0x18062a27b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t563;
    *(uint8_t*)0x7fff001fedde = t564;
    *(uint8_t*)0x7fff001feddd = t565;
    *(uint8_t*)0x7fff001feddc = t566;
    *(uint8_t*)0x7fff001feddb = t567;
    *(uint8_t*)0x7fff001fedda = t568;
    *(uint8_t*)0x7fff001fedd9 = t569;
    *(uint64_t*)0x7fff001fedd8 = v5377;

    // 0x18062a27f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v5373;

    // 0x18062a29c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t577;
    *(uint8_t*)0x7fff001fedd6 = t578;
    *(uint8_t*)0x7fff001fedd5 = t579;
    *(uint8_t*)0x7fff001fedd4 = t580;
    *(uint8_t*)0x7fff001fedd3 = t581;
    *(uint8_t*)0x7fff001fedd2 = t582;
    *(uint8_t*)0x7fff001fedd1 = t583;
    *(uint64_t*)0x7fff001fedd0 = v5417;

    // 0x18062a2ad: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t584;
    *(uint8_t*)0x7fff001fed96 = t585;
    *(uint8_t*)0x7fff001fed95 = t586;
    *(uint8_t*)0x7fff001fed94 = t587;
    *(uint8_t*)0x7fff001fed93 = t588;
    *(uint8_t*)0x7fff001fed92 = t589;
    *(uint8_t*)0x7fff001fed91 = t590;
    *(uint64_t*)0x7fff001fed90 = v5454;

    // 0x18062a2e4: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t591;
    *(uint8_t*)0x7fff001fede6 = t592;
    *(uint8_t*)0x7fff001fede5 = t593;
    *(uint8_t*)0x7fff001fede4 = t594;
    *(uint8_t*)0x7fff001fede3 = t595;
    *(uint8_t*)0x7fff001fede2 = t596;
    *(uint8_t*)0x7fff001fede1 = t597;
    *(uint64_t*)0x7fff001fede0 = v5516;

    // 0x18062a318: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5597;

    // 0x18062a366: and edx, eax
    *(bytes<0>*)<sym> = t598;

    // 0x18062a37c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t599;
    *(uint8_t*)0x7fff001fee46 = t600;
    *(uint8_t*)0x7fff001fee45 = t601;
    *(uint8_t*)0x7fff001fee44 = t602;
    *(uint8_t*)0x7fff001fee43 = t603;
    *(uint8_t*)0x7fff001fee42 = t604;
    *(uint8_t*)0x7fff001fee41 = t605;
    *(uint64_t*)0x7fff001fee40 = v5725;

    // 0x18062a380: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t606;
    *(uint8_t*)0x7fff001fee7e = t607;
    *(uint8_t*)0x7fff001fee7d = t608;
    *(uint8_t*)0x7fff001fee7c = t609;
    *(uint8_t*)0x7fff001fee7b = t610;
    *(uint8_t*)0x7fff001fee7a = t611;
    *(uint8_t*)0x7fff001fee79 = t612;
    *(uint64_t*)0x7fff001fee78 = v5717;

    // 0x18062a3cf: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t613;
    *(uint8_t*)0x7fff001feebe = t614;
    *(uint8_t*)0x7fff001feebd = t615;
    *(uint8_t*)0x7fff001feebc = t616;
    *(uint8_t*)0x7fff001feebb = t617;
    *(uint8_t*)0x7fff001feeba = t618;
    *(uint8_t*)0x7fff001feeb9 = t619;
    *(uint64_t*)0x7fff001feeb8 = v5853;

    // 0x18062a408: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t620;
    *(uint8_t*)0x7fff001feec6 = t621;
    *(uint8_t*)0x7fff001feec5 = t622;
    *(uint8_t*)0x7fff001feec4 = t623;
    *(uint8_t*)0x7fff001feec3 = t624;
    *(uint8_t*)0x7fff001feec2 = t625;
    *(uint8_t*)0x7fff001feec1 = t626;
    *(uint64_t*)0x7fff001feec0 = v5942;

    // 0x18062a42b: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t627;
    *(uint8_t*)0x7fff001feee6 = t628;
    *(uint8_t*)0x7fff001feee5 = t629;
    *(uint8_t*)0x7fff001feee4 = t630;
    *(uint8_t*)0x7fff001feee3 = t631;
    *(uint8_t*)0x7fff001feee2 = t632;
    *(uint8_t*)0x7fff001feee1 = t633;
    *(uint64_t*)0x7fff001feee0 = v5984;

    // 0x18062a448: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t634;
    *(uint8_t*)0x7fff001fef66 = t635;
    *(uint8_t*)0x7fff001fef65 = t636;
    *(uint8_t*)0x7fff001fef64 = t637;
    *(uint8_t*)0x7fff001fef63 = t638;
    *(uint8_t*)0x7fff001fef62 = t639;
    *(uint8_t*)0x7fff001fef61 = t640;
    *(uint64_t*)0x7fff001fef60 = v6022;

    // 0x18062a46b: mov edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t485;

    // 0x18062a46e: and edi, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t641;

    // 0x18062a477: mov edx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t482;

    // 0x18062a47a: and edx, eax
    *(bytes<0>*)<sym> = t642;

    // 0x18062a47c: and edx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x18062a4a1: mov esi, eax
    *(bytes<0>*)<sym> = t644;

    // 0x18062a4a3: sub esi, edx
    *(bytes<0>*)<sym> = t645;

    // 0x18062a4a5: imul esi, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x18062a4a8: add esi, edx
    *(bytes<0>*)<sym> = t647;

    // 0x18062a4bc: sub edx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x18062a4c4: mov dword ptr [r12 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = t649;
    *(uint8_t*)0x7fff001fefda = t650;
    *(uint8_t*)0x7fff001fefd9 = t651;
    *(uint32_t*)0x7fff001fefd8 = v6159;

    // 0x18062a4e1: sub eax, edx
    *(bytes<0>*)<sym> = t652;

    // 0x18062a4e3: imul eax, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x18062a4e6: add eax, edx
    *(bytes<0>*)<sym> = t654;

    // 0x18062a4ed: sub ecx, eax
    *(bytes<0>*)<sym> = t655;

    // 0x18062a4f5: mov dword ptr [r12 + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint32_t*)0x7fff001fefdc = v6266;

    // 0x18062a517: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x728705f7;

    // 0x18062a530: mov dword ptr [r12 + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0xa3588a71;

    // 0x18062a538: mov dword ptr [r12 + 0x1a8], 0x7443a4e5
    *(uint32_t*)0x7fff001fefe8 = 0x7443a4e5;

    // 0x18062a54b: mov qword ptr [r12 + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v6387;

    // 0x1803db41e: call 0x1800102ba
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1803db423;

    // 0x1800102ba: push r15
    *(uint8_t*)0x7fff001feff7 = t659;
    *(uint8_t*)0x7fff001feff6 = t660;
    *(uint8_t*)0x7fff001feff5 = t661;
    *(uint8_t*)0x7fff001feff4 = t662;
    *(uint8_t*)0x7fff001feff3 = t663;
    *(uint8_t*)0x7fff001feff2 = t664;
    *(uint8_t*)0x7fff001feff1 = t665;
    *(uint64_t*)0x7fff001feff0 = v6514;

    // 0x1800102bc: push r14
    *(uint8_t*)0x7fff001fefef = t666;
    *(uint8_t*)0x7fff001fefee = t667;
    *(uint8_t*)0x7fff001fefed = t668;
    *(uint8_t*)0x7fff001fefeb = t669;
    *(uint8_t*)0x7fff001fefea = t670;
    *(uint8_t*)0x7fff001fefe9 = t671;
    *(uint64_t*)0x7fff001fefe8 = v6518;

    // 0x1800102be: push r13
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe3 = t675;
    *(uint8_t*)0x7fff001fefe2 = t676;
    *(uint8_t*)0x7fff001fefe1 = t677;
    *(uint64_t*)0x7fff001fefe0 = v6538;

    // 0x1800102c0: push r12
    *(uint64_t*)0x7fff001fefd8 = v6528;

    // 0x1800102c2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t678;
    *(uint8_t*)0x7fff001fefd6 = t679;
    *(uint8_t*)0x7fff001fefd5 = t680;
    *(uint8_t*)0x7fff001fefd4 = t681;
    *(uint8_t*)0x7fff001fefd3 = t682;
    *(uint8_t*)0x7fff001fefd2 = t683;
    *(uint8_t*)0x7fff001fefd1 = t684;
    *(uint64_t*)0x7fff001fefd0 = v6534;

    // 0x1800102c3: push rdi
    *(uint8_t*)0x7fff001fefcf = t685;
    *(uint8_t*)0x7fff001fefce = t686;
    *(uint8_t*)0x7fff001fefcd = t687;
    *(uint8_t*)0x7fff001fefcc = t688;
    *(uint8_t*)0x7fff001fefcb = t689;
    *(uint8_t*)0x7fff001fefca = t690;
    *(uint8_t*)0x7fff001fefc9 = t691;
    *(uint64_t*)0x7fff001fefc8 = v6492;

    // 0x1800102c4: push rbx
    *(uint8_t*)0x7fff001fefc7 = t692;
    *(uint8_t*)0x7fff001fefc6 = t693;
    *(uint8_t*)0x7fff001fefc5 = t694;
    *(uint8_t*)0x7fff001fefc4 = t695;
    *(uint8_t*)0x7fff001fefc3 = t696;
    *(uint8_t*)0x7fff001fefc2 = t697;
    *(uint8_t*)0x7fff001fefc1 = t698;
    *(uint64_t*)0x7fff001fefc0 = v6526;

    // 0x1800102fb: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803db42b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1803db430;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v6735;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6666;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6804;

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
    *(uint8_t*)0x7fff001fee7f = t706;
    *(uint8_t*)0x7fff001fee7e = t707;
    *(uint8_t*)0x7fff001fee7d = t708;
    *(uint8_t*)0x7fff001fee7c = t709;
    *(uint8_t*)0x7fff001fee7b = t710;
    *(uint8_t*)0x7fff001fee7a = t711;
    *(uint8_t*)0x7fff001fee79 = t712;
    *(uint64_t*)0x7fff001fee78 = v6498;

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
    *(uint64_t*)0x7fff001fee28 = v6818;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v6732;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6929;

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
    *(uint8_t*)0x7fff001feebf = t720;
    *(uint8_t*)0x7fff001feebe = t721;
    *(uint8_t*)0x7fff001feebd = t722;
    *(uint8_t*)0x7fff001feebc = t723;
    *(uint8_t*)0x7fff001feebb = t724;
    *(uint8_t*)0x7fff001feeba = t725;
    *(uint8_t*)0x7fff001feeb9 = t726;
    *(uint64_t*)0x7fff001feeb8 = v6685;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t727;
    *(uint8_t*)0x7fff001feec6 = t728;
    *(uint8_t*)0x7fff001feec5 = t729;
    *(uint8_t*)0x7fff001feec4 = t730;
    *(uint8_t*)0x7fff001feec3 = t731;
    *(uint8_t*)0x7fff001feec2 = t732;
    *(uint8_t*)0x7fff001feec1 = t733;
    *(uint64_t*)0x7fff001feec0 = v6692;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6510;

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
    *(uint8_t*)0x7fff001feee7 = t734;
    *(uint8_t*)0x7fff001feee6 = t735;
    *(uint8_t*)0x7fff001feee5 = t736;
    *(uint8_t*)0x7fff001feee4 = t737;
    *(uint8_t*)0x7fff001feee3 = t738;
    *(uint8_t*)0x7fff001feee2 = t739;
    *(uint8_t*)0x7fff001feee1 = t740;
    *(uint64_t*)0x7fff001feee0 = v6750;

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
    *(uint8_t*)0x7fff001feeff = t741;
    *(uint8_t*)0x7fff001feefe = t742;
    *(uint8_t*)0x7fff001feefd = t743;
    *(uint8_t*)0x7fff001feefc = t744;
    *(uint8_t*)0x7fff001feefb = t745;
    *(uint8_t*)0x7fff001feefa = t746;
    *(uint8_t*)0x7fff001feef9 = t747;
    *(uint64_t*)0x7fff001feef8 = v6747;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6945;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7093;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t748;
    *(uint8_t*)0x7fff001fef0e = t749;
    *(uint8_t*)0x7fff001fef0d = t750;
    *(uint8_t*)0x7fff001fef0c = t751;
    *(uint8_t*)0x7fff001fef0b = t752;
    *(uint8_t*)0x7fff001fef0a = t753;
    *(uint8_t*)0x7fff001fef09 = t754;
    *(uint64_t*)0x7fff001fef08 = v6520;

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
    *(uint8_t*)0x7fff001fef37 = t755;
    *(uint8_t*)0x7fff001fef36 = t756;
    *(uint8_t*)0x7fff001fef35 = t757;
    *(uint8_t*)0x7fff001fef34 = t758;
    *(uint8_t*)0x7fff001fef33 = t759;
    *(uint8_t*)0x7fff001fef32 = t760;
    *(uint8_t*)0x7fff001fef31 = t761;
    *(uint64_t*)0x7fff001fef30 = v6942;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6741;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t762;
    *(uint8_t*)0x7fff001fef66 = t763;
    *(uint8_t*)0x7fff001fef65 = t764;
    *(uint8_t*)0x7fff001fef64 = t765;
    *(uint8_t*)0x7fff001fef63 = t766;
    *(uint8_t*)0x7fff001fef62 = t767;
    *(uint8_t*)0x7fff001fef61 = t768;
    *(uint64_t*)0x7fff001fef60 = v6738;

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
    *(uint8_t*)0x7fff001fef7f = t769;
    *(uint8_t*)0x7fff001fef7e = t770;
    *(uint8_t*)0x7fff001fef7d = t771;
    *(uint8_t*)0x7fff001fef7c = t772;
    *(uint8_t*)0x7fff001fef7b = t773;
    *(uint8_t*)0x7fff001fef7a = t774;
    *(uint8_t*)0x7fff001fef79 = t775;
    *(uint64_t*)0x7fff001fef78 = v6744;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v7106;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t776;
    *(uint8_t*)0x7fff001fefbe = t777;
    *(uint8_t*)0x7fff001fefbd = t778;
    *(uint8_t*)0x7fff001fefbc = t779;
    *(uint8_t*)0x7fff001fefbb = t780;
    *(uint8_t*)0x7fff001fefba = t781;
    *(uint8_t*)0x7fff001fefb9 = t782;
    *(uint64_t*)0x7fff001fefb8 = v6548;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6552;

    // 0x1803db43a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7372;

    // 0x1800e147c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7405;

    // 0x1800e1480: mov dword ptr [r12 + 0x198], 0xf171602c
    *(uint32_t*)0x7fff001fefd8 = 0xf171602c;

    // 0x1800e1496: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v7431;

    // 0x1800e14a8: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v7444;

    // 0x1800e14bd: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v7459;

    // 0x180e42239: push rbp
    *(uint8_t*)0x7fff001fee37 = t776;
    *(uint8_t*)0x7fff001fee36 = t777;
    *(uint8_t*)0x7fff001fee35 = t778;
    *(uint8_t*)0x7fff001fee34 = t779;
    *(uint8_t*)0x7fff001fee33 = t780;
    *(uint8_t*)0x7fff001fee32 = t781;
    *(uint8_t*)0x7fff001fee31 = t782;
    *(uint64_t*)0x7fff001fee30 = v6548;

    // 0x180e42248: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v7520;

    // 0x180e42254: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t783;
    *(uint8_t*)0x7fff001fedd6 = t784;
    *(uint8_t*)0x7fff001fedd5 = t785;
    *(uint8_t*)0x7fff001fedd4 = t786;
    *(uint8_t*)0x7fff001fedd3 = t787;
    *(uint8_t*)0x7fff001fedd2 = t788;
    *(uint8_t*)0x7fff001fedd1 = t789;
    *(uint64_t*)0x7fff001fedd0 = v7533;

    // 0x180e4225d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t790;
    *(uint8_t*)0x7fff001fed9e = t791;
    *(uint8_t*)0x7fff001fed9d = t792;
    *(uint8_t*)0x7fff001fed9c = t793;
    *(uint8_t*)0x7fff001fed9b = t794;
    *(uint8_t*)0x7fff001fed9a = t795;
    *(uint8_t*)0x7fff001fed99 = t796;
    *(uint64_t*)0x7fff001fed98 = v7546;

    // 0x180e4228b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa79653c8bfa43b;

    // 0x180e422a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa79653c8bfa43c;

    // 0x180e422a8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v7603;

    // 0x180e422b6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t797;
    *(uint8_t*)0x7fff001fee26 = t798;
    *(uint8_t*)0x7fff001fee25 = t799;
    *(uint8_t*)0x7fff001fee24 = t800;
    *(uint8_t*)0x7fff001fee23 = t801;
    *(uint8_t*)0x7fff001fee22 = t802;
    *(uint8_t*)0x7fff001fee21 = t803;
    *(uint64_t*)0x7fff001fee20 = v7618;

    // 0x180e422cf: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v7655;

    // 0x180e422e5: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t804;
    *(uint8_t*)0x7fff001fecfe = t805;
    *(uint8_t*)0x7fff001fecfd = t806;
    *(uint8_t*)0x7fff001fecfc = t807;
    *(uint8_t*)0x7fff001fecfb = t808;
    *(uint8_t*)0x7fff001fecfa = t809;
    *(uint8_t*)0x7fff001fecf9 = t810;
    *(uint64_t*)0x7fff001fecf8 = v7688;

    // 0x180e422f4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t811;
    *(uint8_t*)0x7fff001fecf6 = t812;
    *(uint8_t*)0x7fff001fecf5 = t813;
    *(uint8_t*)0x7fff001fecf4 = t814;
    *(uint8_t*)0x7fff001fecf3 = t815;
    *(uint8_t*)0x7fff001fecf2 = t816;
    *(uint8_t*)0x7fff001fecf1 = t817;
    *(uint64_t*)0x7fff001fecf0 = v7701;

    // 0x180e42303: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t818;
    *(uint8_t*)0x7fff001fed96 = t819;
    *(uint8_t*)0x7fff001fed95 = t820;
    *(uint8_t*)0x7fff001fed94 = t821;
    *(uint8_t*)0x7fff001fed93 = t822;
    *(uint8_t*)0x7fff001fed92 = t823;
    *(uint8_t*)0x7fff001fed91 = t824;
    *(uint64_t*)0x7fff001fed90 = v7714;

    // 0x180e42312: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t825;
    *(uint8_t*)0x7fff001fed8e = t826;
    *(uint8_t*)0x7fff001fed8d = t827;
    *(uint8_t*)0x7fff001fed8c = t828;
    *(uint8_t*)0x7fff001fed8b = t829;
    *(uint8_t*)0x7fff001fed8a = t830;
    *(uint8_t*)0x7fff001fed89 = t831;
    *(uint64_t*)0x7fff001fed88 = v7727;

    // 0x180e42321: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v7740;

    // 0x180e42330: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7753;

    // 0x180e4233c: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v7766;

    // 0x180e4234b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7779;

    // 0x180e4244d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7561;

    // 0x180e4245b: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v7368;

    // 0x180e42468: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t832;
    *(uint8_t*)0x7fff001fee1e = t833;
    *(uint8_t*)0x7fff001fee1d = t834;
    *(uint8_t*)0x7fff001fee1c = t835;
    *(uint8_t*)0x7fff001fee1b = t836;
    *(uint8_t*)0x7fff001fee1a = t837;
    *(uint8_t*)0x7fff001fee19 = t838;
    *(uint64_t*)0x7fff001fee18 = v8090;

    // 0x180e4246c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t839;
    *(uint8_t*)0x7fff001fedde = t840;
    *(uint8_t*)0x7fff001feddd = t841;
    *(uint8_t*)0x7fff001feddc = t842;
    *(uint8_t*)0x7fff001feddb = t843;
    *(uint8_t*)0x7fff001fedda = t844;
    *(uint8_t*)0x7fff001fedd9 = t845;
    *(uint64_t*)0x7fff001fedd8 = v7559;

    // 0x180e424b9: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e424c3: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e424f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8328;

    // 0x180e4252b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v8393;

    // 0x180e42549: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180e425af: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v8255;

    // 0x180e425ee: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v8462;

    // 0x180e42618: cmp r15, r8
    *(bytes<0>*)<sym> = v8734;

    // 0x180e4261f: cmp rcx, r15
    *(bytes<0>*)<sym> = v8743;

    // 0x180e42625: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e42638: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v8834;

    // 0x180e4264d: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v8824;

    // 0x180e42657: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v8888;

    // 0x180e42665: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8913;

    // 0x180e42674: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v8854;

    // 0x180e4267b: cmp r12, r8
    *(bytes<0>*)<sym> = v8824;

    // 0x180e42682: mov dword ptr [rbp - 0xcc], edi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180e42688: cmp rsi, r8
    *(bytes<0>*)<sym> = v8888;

    // 0x180e4268f: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v8985;

    // 0x180e427b6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v9363;

    // 0x180e42808: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9463;

    // 0x180e4281c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5bcf571f038cdaac;

    // 0x180e42823: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v9499;

    // 0x180e4283c: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x3c5c580;

    // 0x180e42863: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t846;
    *(uint8_t*)0x7fff001fedc6 = t847;
    *(uint8_t*)0x7fff001fedc5 = t848;
    *(uint8_t*)0x7fff001fedc4 = t849;
    *(uint8_t*)0x7fff001fedc3 = t850;
    *(uint8_t*)0x7fff001fedc2 = t851;
    *(uint8_t*)0x7fff001fedc1 = t852;
    *(uint64_t*)0x7fff001fedc0 = v9603;

    // 0x180e42967: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9895;

    // 0x180e4297b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9915;

    // 0x180e4299b: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v9944;

    // 0x180e42aa0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10247;

    // 0x180e42b07: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10375;

    // 0x180e42bc6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10601;

    // 0x180e42be5: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v10475;

    // 0x180e42c1d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf889441b8f3cba8;

    // 0x180e42c37: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v10730;

    // 0x180e42c85: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10811;

    // 0x180e42cb0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10793;

    // 0x180e42cf6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10955;

    // 0x180e42d1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd2b91142;

    // 0x180e42d22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd2b911ff;

    // 0x180e42d4d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e42d5e: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xd2b911ff;

    // 0x180e42e63: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11459;

    // 0x180e42ea1: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v11537;

    // 0x180e42ec7: mov qword ptr [rdx], r9
    *(uint64_t*)0x7fff001fee40 = v10963;

    // 0x180e42eca: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t853;
    *(uint8_t*)0x7fff001fee7e = t854;
    *(uint8_t*)0x7fff001fee7d = t855;
    *(uint8_t*)0x7fff001fee7c = t856;
    *(uint8_t*)0x7fff001fee7b = t857;
    *(uint8_t*)0x7fff001fee7a = t858;
    *(uint8_t*)0x7fff001fee79 = t859;
    *(uint64_t*)0x7fff001fee78 = v11584;

    // 0x180e42f05: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v10747;

    // 0x180e42f18: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x4bd2b91142;

    // 0x180e42f21: cmp r10, r8
    *(bytes<0>*)<sym> = 0x87a0202204;

    // 0x180e42f58: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v10949;

    // 0x180e42f66: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t860;
    *(uint8_t*)0x7fff001feebe = t861;
    *(uint8_t*)0x7fff001feebd = t862;
    *(uint8_t*)0x7fff001feebc = t863;
    *(uint8_t*)0x7fff001feebb = t864;
    *(uint8_t*)0x7fff001feeba = t865;
    *(uint8_t*)0x7fff001feeb9 = t866;
    *(uint64_t*)0x7fff001feeb8 = v11822;

    // 0x180e42f82: cmp rdx, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = v11863;

    // 0x180e42fb5: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v11921;

    // 0x180e42fbf: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v11895;

    // 0x180e43034: mov qword ptr [r11 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t867;
    *(uint8_t*)0x7fff001feec6 = t868;
    *(uint8_t*)0x7fff001feec5 = t869;
    *(uint8_t*)0x7fff001feec4 = t870;
    *(uint8_t*)0x7fff001feec3 = t871;
    *(uint8_t*)0x7fff001feec2 = t872;
    *(uint8_t*)0x7fff001feec1 = t873;
    *(uint64_t*)0x7fff001feec0 = v12092;

    // 0x180e43084: mov qword ptr [r11 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t874;
    *(uint8_t*)0x7fff001fef0e = t875;
    *(uint8_t*)0x7fff001fef0d = t876;
    *(uint8_t*)0x7fff001fef0c = t877;
    *(uint8_t*)0x7fff001fef0b = t878;
    *(uint8_t*)0x7fff001fef0a = t879;
    *(uint8_t*)0x7fff001fef09 = t880;
    *(uint64_t*)0x7fff001fef08 = v12200;

    // 0x180e430d5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t881;
    *(uint8_t*)0x7fff001fee0e = t882;
    *(uint8_t*)0x7fff001fee0d = t883;
    *(uint8_t*)0x7fff001fee0c = t884;
    *(uint8_t*)0x7fff001fee0b = t885;
    *(uint8_t*)0x7fff001fee0a = t886;
    *(uint8_t*)0x7fff001fee09 = t887;
    *(uint64_t*)0x7fff001fee08 = v12304;

    // 0x180e43128: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12397;

    // 0x180e43144: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v12442;

    // 0x180e4317c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v12515;

    // 0x180e43191: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v12544;

    // 0x180e43217: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v12675;

    // 0x180e43222: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v12690;

    // 0x180e43237: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v12707;

    // 0x180e43242: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v12722;

    // 0x180e43270: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t888;
    *(uint8_t*)0x7fff001fef66 = t889;
    *(uint8_t*)0x7fff001fef65 = t890;
    *(uint8_t*)0x7fff001fef64 = t891;
    *(uint8_t*)0x7fff001fef63 = t892;
    *(uint8_t*)0x7fff001fef62 = t893;
    *(uint8_t*)0x7fff001fef61 = t894;
    *(uint64_t*)0x7fff001fef60 = v12772;

    // 0x180e43295: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12811;

    // 0x180e432fc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v12969;

    // 0x180e4332a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13026;

    // 0x180e43354: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13075;

    // 0x180e4336d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xe3;
    *(uint8_t*)0x7fff001fefee = 0xb7;
    *(uint8_t*)0x7fff001fefed = 0xb4;
    *(uint8_t*)0x7fff001fefeb = 0x24;
    *(uint8_t*)0x7fff001fefea = 0x2b;
    *(uint8_t*)0x7fff001fefe9 = 0x46;
    *(uint64_t*)0x7fff001fefe8 = v13096;

    // 0x180e4338d: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x5f;
    *(uint8_t*)0x7fff001feff6 = 0xcc;
    *(uint8_t*)0x7fff001feff5 = 0xcc;
    *(uint8_t*)0x7fff001feff4 = 0x23;
    *(uint8_t*)0x7fff001feff3 = 0x58;
    *(uint8_t*)0x7fff001feff2 = 0xe0;
    *(uint8_t*)0x7fff001feff1 = 0x11;
    *(uint64_t*)0x7fff001feff0 = v13135;

    // 0x180c43296: push rbp
    *(uint8_t*)0x7fff001fee37 = t895;
    *(uint8_t*)0x7fff001fee36 = t896;
    *(uint8_t*)0x7fff001fee35 = t897;
    *(uint8_t*)0x7fff001fee34 = t898;
    *(uint8_t*)0x7fff001fee33 = t899;
    *(uint8_t*)0x7fff001fee32 = t900;
    *(uint8_t*)0x7fff001fee31 = t901;
    *(uint64_t*)0x7fff001fee30 = v13254;

    // 0x180c432a5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13281;

    // 0x180c432ae: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t902;
    *(uint8_t*)0x7fff001fee1e = t903;
    *(uint8_t*)0x7fff001fee1d = t904;
    *(uint8_t*)0x7fff001fee1c = t905;
    *(uint8_t*)0x7fff001fee1b = t906;
    *(uint8_t*)0x7fff001fee1a = t907;
    *(uint8_t*)0x7fff001fee19 = t908;
    *(uint64_t*)0x7fff001fee18 = v13294;

    // 0x180c432b7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t909;
    *(uint8_t*)0x7fff001fee16 = t910;
    *(uint8_t*)0x7fff001fee15 = t911;
    *(uint8_t*)0x7fff001fee14 = t912;
    *(uint8_t*)0x7fff001fee13 = t913;
    *(uint8_t*)0x7fff001fee12 = t914;
    *(uint8_t*)0x7fff001fee11 = t915;
    *(uint64_t*)0x7fff001fee10 = v13307;

    // 0x180c432e4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbaf78d5abd98cd21;

    // 0x180c432ed: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13350;

    // 0x180c432fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbaf78d5abd98cd22;

    // 0x180c4332a: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v13416;

    // 0x180c43358: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t916;
    *(uint8_t*)0x7fff001fee06 = t917;
    *(uint8_t*)0x7fff001fee05 = t918;
    *(uint8_t*)0x7fff001fee04 = t919;
    *(uint8_t*)0x7fff001fee03 = t920;
    *(uint8_t*)0x7fff001fee02 = t921;
    *(uint8_t*)0x7fff001fee01 = t922;
    *(uint64_t*)0x7fff001fee00 = v13468;

    // 0x180c43364: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t923;
    *(uint8_t*)0x7fff001fedf6 = t924;
    *(uint8_t*)0x7fff001fedf5 = t925;
    *(uint8_t*)0x7fff001fedf4 = t926;
    *(uint8_t*)0x7fff001fedf3 = t927;
    *(uint8_t*)0x7fff001fedf2 = t928;
    *(uint8_t*)0x7fff001fedf1 = t929;
    *(uint64_t*)0x7fff001fedf0 = v13481;

    // 0x180c43370: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t930;
    *(uint8_t*)0x7fff001fed5e = t931;
    *(uint8_t*)0x7fff001fed5d = t932;
    *(uint8_t*)0x7fff001fed5c = t933;
    *(uint8_t*)0x7fff001fed5b = t934;
    *(uint8_t*)0x7fff001fed5a = t935;
    *(uint8_t*)0x7fff001fed59 = t936;
    *(uint64_t*)0x7fff001fed58 = v13494;

    // 0x180c4337f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t937;
    *(uint8_t*)0x7fff001fedee = t938;
    *(uint8_t*)0x7fff001feded = t939;
    *(uint8_t*)0x7fff001fedec = t940;
    *(uint8_t*)0x7fff001fedeb = t941;
    *(uint8_t*)0x7fff001fedea = t942;
    *(uint8_t*)0x7fff001fede9 = t943;
    *(uint64_t*)0x7fff001fede8 = v13507;

    // 0x180c4338b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v13520;

    // 0x180c4339c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v13535;

    // 0x180c433ca: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x78ccc7df4128cf60;

    // 0x180c433e5: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t944;
    *(uint8_t*)0x7fff001fed66 = t945;
    *(uint8_t*)0x7fff001fed65 = t946;
    *(uint8_t*)0x7fff001fed64 = t947;
    *(uint8_t*)0x7fff001fed63 = t948;
    *(uint8_t*)0x7fff001fed62 = t949;
    *(uint8_t*)0x7fff001fed61 = t950;
    *(uint64_t*)0x7fff001fed60 = v13320;

    // 0x180c43419: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v13451;

    // 0x180c43432: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v13697;

    // 0x180c43478: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x888a80a4a3;

    // 0x180c43481: cmp r11, r8
    *(bytes<0>*)<sym> = 0x15014842;

    // 0x180c43494: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v13834;

    // 0x180c434bf: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t951;
    *(uint8_t*)0x7fff001fee2e = t952;
    *(uint8_t*)0x7fff001fee2d = t953;
    *(uint8_t*)0x7fff001fee2c = t954;
    *(uint8_t*)0x7fff001fee2b = t955;
    *(uint8_t*)0x7fff001fee2a = t956;
    *(uint8_t*)0x7fff001fee29 = t957;
    *(uint64_t*)0x7fff001fee28 = v13891;

    // 0x180c435ed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9915274a0b640163;

    // 0x180c435fb: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14255;

    // 0x180c436ae: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v14464;

    // 0x180c436e5: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v12977;

    // 0x180c43704: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed48 = v14558;

    // 0x180c43721: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1bb775c398b88322;

    // 0x180c43753: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v14657;

    // 0x180c43761: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v14686;

    // 0x180c4384e: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v14956;

    // 0x180c4389d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd380d5ffb0c1ad5;

    // 0x180c438d2: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v15110;

    // 0x180c43907: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ba2027c76981d88;

    // 0x180c43a13: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v15485;

    // 0x180c43a52: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t958;
    *(uint8_t*)0x7fff001fee26 = t959;
    *(uint8_t*)0x7fff001fee25 = t960;
    *(uint8_t*)0x7fff001fee24 = t961;
    *(uint8_t*)0x7fff001fee23 = t962;
    *(uint8_t*)0x7fff001fee22 = t963;
    *(uint8_t*)0x7fff001fee21 = t964;
    *(uint64_t*)0x7fff001fee20 = v15539;

    // 0x180c43a5c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t965;
    *(uint8_t*)0x7fff001fee2e = t966;
    *(uint8_t*)0x7fff001fee2d = t967;
    *(uint8_t*)0x7fff001fee2c = t968;
    *(uint8_t*)0x7fff001fee2b = t969;
    *(uint8_t*)0x7fff001fee2a = t970;
    *(uint8_t*)0x7fff001fee29 = t971;
    *(uint64_t*)0x7fff001fee28 = v15560;

    // 0x180c43ac6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15711;

    // 0x180c43b4c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v15815;

    // 0x180c43b6b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v15842;

    // 0x180c43b89: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v15883;

    // 0x180c43bab: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t972;
    *(uint8_t*)0x7fff001fee16 = t973;
    *(uint8_t*)0x7fff001fee15 = t974;
    *(uint8_t*)0x7fff001fee14 = t975;
    *(uint8_t*)0x7fff001fee13 = t976;
    *(uint8_t*)0x7fff001fee12 = t977;
    *(uint8_t*)0x7fff001fee11 = t978;
    *(uint64_t*)0x7fff001fee10 = v15938;

    // 0x180c43bca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v15976;

    // 0x180c43c15: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v16063;

    // 0x180c43c21: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v16080;

    // 0x180c43c52: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v16142;

    // 0x180c43c81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v16198;

    // 0x180c43cbf: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v16274;

    // 0x180c43cc3: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t979;
    *(uint8_t*)0x7fff001fee7e = t980;
    *(uint8_t*)0x7fff001fee7d = t981;
    *(uint8_t*)0x7fff001fee7c = t982;
    *(uint8_t*)0x7fff001fee7b = t983;
    *(uint8_t*)0x7fff001fee7a = t984;
    *(uint8_t*)0x7fff001fee79 = t985;
    *(uint64_t*)0x7fff001fee78 = v16264;

    // 0x180c43d07: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t986;
    *(uint8_t*)0x7fff001feebe = t987;
    *(uint8_t*)0x7fff001feebd = t988;
    *(uint8_t*)0x7fff001feebc = t989;
    *(uint8_t*)0x7fff001feebb = t990;
    *(uint8_t*)0x7fff001feeba = t991;
    *(uint8_t*)0x7fff001feeb9 = t992;
    *(uint64_t*)0x7fff001feeb8 = v16382;

    // 0x180c43d36: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t993;
    *(uint8_t*)0x7fff001feec6 = t994;
    *(uint8_t*)0x7fff001feec5 = t995;
    *(uint8_t*)0x7fff001feec4 = t996;
    *(uint8_t*)0x7fff001feec3 = t997;
    *(uint8_t*)0x7fff001feec2 = t998;
    *(uint8_t*)0x7fff001feec1 = t999;
    *(uint64_t*)0x7fff001feec0 = v16453;

    // 0x180c43d8e: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t1000;
    *(uint8_t*)0x7fff001fef0e = t1001;
    *(uint8_t*)0x7fff001fef0d = t1002;
    *(uint8_t*)0x7fff001fef0c = t1003;
    *(uint8_t*)0x7fff001fef0b = t1004;
    *(uint8_t*)0x7fff001fef0a = t1005;
    *(uint8_t*)0x7fff001fef09 = t1006;
    *(uint64_t*)0x7fff001fef08 = v16549;

    // 0x180c43df2: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v16660;

    // 0x180c43e26: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x17;
    *(uint8_t*)0x7fff001fefdd = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0xd2;
    *(uint8_t*)0x7fff001fefda = 0x9a;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v16711;

    // 0x180c43e42: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x82;
    *(uint8_t*)0x7fff001fefe5 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0x7f;
    *(uint8_t*)0x7fff001fefe2 = 0xae;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v16740;

    // 0x18066f449: push rbp
    *(uint8_t*)0x7fff001fee37 = t1007;
    *(uint8_t*)0x7fff001fee36 = t1008;
    *(uint8_t*)0x7fff001fee35 = t1009;
    *(uint8_t*)0x7fff001fee34 = t1010;
    *(uint8_t*)0x7fff001fee33 = t1011;
    *(uint8_t*)0x7fff001fee32 = t1012;
    *(uint8_t*)0x7fff001fee31 = t1013;
    *(uint64_t*)0x7fff001fee30 = v16855;

    // 0x18066f45c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16882;

    // 0x18066f48a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1014;
    *(uint8_t*)0x7fff001fee1e = t1015;
    *(uint8_t*)0x7fff001fee1d = t1016;
    *(uint8_t*)0x7fff001fee1c = t1017;
    *(uint8_t*)0x7fff001fee1b = t1018;
    *(uint8_t*)0x7fff001fee1a = t1019;
    *(uint8_t*)0x7fff001fee19 = t1020;
    *(uint64_t*)0x7fff001fee18 = v16910;

    // 0x18066f48e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t1021;
    *(uint8_t*)0x7fff001fedee = t1022;
    *(uint8_t*)0x7fff001feded = t1023;
    *(uint8_t*)0x7fff001fedec = t1024;
    *(uint8_t*)0x7fff001fedeb = t1025;
    *(uint8_t*)0x7fff001fedea = t1026;
    *(uint8_t*)0x7fff001fede9 = t1027;
    *(uint64_t*)0x7fff001fede8 = v16895;

    // 0x18066f4a6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16952;

    // 0x18066f559: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v17090;

    // 0x18066f572: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17186;

    // 0x18066f5bb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17273;

    // 0x18066f5ee: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v17333;

    // 0x18066f667: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v17358;

    // 0x18066f680: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v17516;

    // 0x18066f6c3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v17596;

    // 0x18066f6d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17628;

    // 0x18066f741: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v16973;

    // 0x18066f774: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v17741;

    // 0x18066f7db: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17944;

    // 0x18066f7e5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v17962;

    // 0x18066f7f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5929de35d39b800;

    // 0x18066f802: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v18001;

    // 0x18066f838: test rax, rax
    *(bytes<0>*)<sym> = v17850;

    // 0x18066f840: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18097;

    // 0x18066f857: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v18121;

    // 0x18066f862: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x61;
    *(uint8_t*)0x7fff001fed56 = 0x98;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x81;
    *(uint8_t*)0x7fff001fed53 = 0xb5;
    *(uint8_t*)0x7fff001fed52 = 0xaf;
    *(uint8_t*)0x7fff001fed51 = 0xc6;
    *(uint64_t*)0x7fff001fed50 = v18140;

    // 0x18066f86e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t1028;
    *(uint8_t*)0x7fff001fedc6 = t1029;
    *(uint8_t*)0x7fff001fedc5 = t1030;
    *(uint8_t*)0x7fff001fedc4 = t1031;
    *(uint8_t*)0x7fff001fedc3 = t1032;
    *(uint8_t*)0x7fff001fedc2 = t1033;
    *(uint8_t*)0x7fff001fedc1 = t1034;
    *(uint64_t*)0x7fff001fedc0 = v18153;

    // 0x18066f877: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1035;
    *(uint8_t*)0x7fff001fed2e = t1036;
    *(uint8_t*)0x7fff001fed2d = t1037;
    *(uint8_t*)0x7fff001fed2c = t1038;
    *(uint8_t*)0x7fff001fed2b = t1039;
    *(uint8_t*)0x7fff001fed2a = t1040;
    *(uint8_t*)0x7fff001fed29 = t1041;
    *(uint64_t*)0x7fff001fed28 = v18166;

    // 0x18066f886: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1042;
    *(uint8_t*)0x7fff001fed26 = t1043;
    *(uint8_t*)0x7fff001fed25 = t1044;
    *(uint8_t*)0x7fff001fed24 = t1045;
    *(uint8_t*)0x7fff001fed23 = t1046;
    *(uint8_t*)0x7fff001fed22 = t1047;
    *(uint8_t*)0x7fff001fed21 = t1048;
    *(uint64_t*)0x7fff001fed20 = v18179;

    // 0x18066f895: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1049;
    *(uint8_t*)0x7fff001fed6e = t1050;
    *(uint8_t*)0x7fff001fed6d = t1051;
    *(uint8_t*)0x7fff001fed6c = t1052;
    *(uint8_t*)0x7fff001fed6b = t1053;
    *(uint8_t*)0x7fff001fed6a = t1054;
    *(uint8_t*)0x7fff001fed69 = t1055;
    *(uint64_t*)0x7fff001fed68 = v18192;

    // 0x18066f8a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18205;

    // 0x18066f8b0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1056;
    *(uint8_t*)0x7fff001fed16 = t1057;
    *(uint8_t*)0x7fff001fed15 = t1058;
    *(uint8_t*)0x7fff001fed14 = t1059;
    *(uint8_t*)0x7fff001fed13 = t1060;
    *(uint8_t*)0x7fff001fed12 = t1061;
    *(uint8_t*)0x7fff001fed11 = t1062;
    *(uint64_t*)0x7fff001fed10 = v18218;

    // 0x18066f8bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v18231;

    // 0x18066fa32: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18066fa39: cmp r8, rdi
    *(bytes<0>*)<sym> = v18622;

    // 0x18066fa7e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v18782;

    // 0x18066fad9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x6d;
    *(uint8_t*)0x7fff001fed86 = 0x17;
    *(uint8_t*)0x7fff001fed85 = 0x5f;
    *(uint8_t*)0x7fff001fed84 = 0x75;
    *(uint8_t*)0x7fff001fed83 = 0xd2;
    *(uint8_t*)0x7fff001fed82 = 0x9a;
    *(uint8_t*)0x7fff001fed81 = 0xd2;
    *(uint64_t*)0x7fff001fed80 = v18250;

    // 0x18066fb0a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18945;

    // 0x18066fb1b: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v18965;

    // 0x18066fb35: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1063;
    *(uint8_t*)0x7fff001fee26 = t1064;
    *(uint8_t*)0x7fff001fee25 = t1065;
    *(uint8_t*)0x7fff001fee24 = t1066;
    *(uint8_t*)0x7fff001fee23 = t1067;
    *(uint8_t*)0x7fff001fee22 = t1068;
    *(uint8_t*)0x7fff001fee21 = t1069;
    *(uint64_t*)0x7fff001fee20 = v19003;

    // 0x18066fb39: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18839;

    // 0x18066fb58: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18066fb68: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18839;

    // 0x18066fb76: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v19085;

    // 0x18066fb7a: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v16272;

    // 0x18066fb8e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19118;

    // 0x18066fbac: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v19138;

    // 0x18066fbd6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v19221;

    // 0x18066fbea: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18246;

    // 0x18066fc2d: cmp rcx, rdx
    *(bytes<0>*)<sym> = v19213;

    // 0x18066fc6f: cmp r14, rdx
    *(bytes<0>*)<sym> = v19448;

    // 0x18066fc9f: cmp rdx, rdi
    *(bytes<0>*)<sym> = v19510;

    // 0x18066fcc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19575;

    // 0x18066fcd5: cmp rdx, r10
    *(bytes<0>*)<sym> = v19575;

    // 0x18066fce3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19625;

    // 0x18066fcf1: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19645;

    // 0x18066fd03: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19673;

    // 0x18066fd0f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19693;

    // 0x18066fd13: cmp rdi, r10
    *(bytes<0>*)<sym> = v19673;

    // 0x18066fd19: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19719;

    // 0x18066fe70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1070;
    *(uint8_t*)0x7fff001fee0e = t1071;
    *(uint8_t*)0x7fff001fee0d = t1072;
    *(uint8_t*)0x7fff001fee0c = t1073;
    *(uint8_t*)0x7fff001fee0b = t1074;
    *(uint8_t*)0x7fff001fee0a = t1075;
    *(uint8_t*)0x7fff001fee09 = t1076;
    *(uint64_t*)0x7fff001fee08 = v20147;

    // 0x18066fee8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t1077;
    *(uint8_t*)0x7fff001fedae = t1078;
    *(uint8_t*)0x7fff001fedad = t1079;
    *(uint8_t*)0x7fff001fedac = t1080;
    *(uint8_t*)0x7fff001fedab = t1081;
    *(uint8_t*)0x7fff001fedaa = t1082;
    *(uint8_t*)0x7fff001feda9 = t1083;
    *(uint64_t*)0x7fff001feda8 = v20288;

    // 0x18066ff3a: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v17596;

    // 0x18067003e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20440;

    // 0x180670047: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xfb;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0xec;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0xfb;
    *(uint8_t*)0x7fff001fed91 = 0xde;
    *(uint64_t*)0x7fff001fed90 = v20692;

    // 0x18067008e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf2;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0x9;
    *(uint8_t*)0x7fff001fed9c = 0xd7;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0xe0;
    *(uint64_t*)0x7fff001fed98 = v20772;

    // 0x1806700a5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20801;

    // 0x180670139: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20973;

    // 0x180670144: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20998;

    // 0x18067014b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21011;

    // 0x1806701ed: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21205;

    // 0x180670237: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x653b514e5bd5772b;

    // 0x18067024b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v21312;

    // 0x18067027b: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x53;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0xf7;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0x22;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0xe8;
    *(uint64_t*)0x7fff001fed88 = v21381;

    // 0x1806702bc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0x6;
    *(uint8_t*)0x7fff001feda5 = 0xa7;
    *(uint8_t*)0x7fff001feda4 = 0xd1;
    *(uint8_t*)0x7fff001feda3 = 0x5c;
    *(uint8_t*)0x7fff001feda2 = 0x5a;
    *(uint8_t*)0x7fff001feda1 = 0xcf;
    *(uint64_t*)0x7fff001feda0 = v21473;

    // 0x1806702d5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21503;

    // 0x1806702f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t1084;
    *(uint8_t*)0x7fff001fedbe = t1085;
    *(uint8_t*)0x7fff001fedbd = t1086;
    *(uint8_t*)0x7fff001fedbc = t1087;
    *(uint8_t*)0x7fff001fedbb = t1088;
    *(uint8_t*)0x7fff001fedba = t1089;
    *(uint8_t*)0x7fff001fedb9 = t1090;
    *(uint64_t*)0x7fff001fedb8 = v21529;

    // 0x1806702fc: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21546;

    // 0x180670353: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180670359: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x159f540f;

    // 0x180670396: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806703a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x3686152;

    // 0x1806703b8: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21820;

    // 0x180670484: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067048b: cmp rdx, r10
    *(bytes<0>*)<sym> = v22072;

    // 0x1806704d3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806704d9: cmp rcx, r13
    *(bytes<0>*)<sym> = v22163;

    // 0x180670542: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t1091;
    *(uint8_t*)0x7fff001fedc6 = t1092;
    *(uint8_t*)0x7fff001fedc5 = t1093;
    *(uint8_t*)0x7fff001fedc4 = t1094;
    *(uint8_t*)0x7fff001fedc3 = t1095;
    *(uint8_t*)0x7fff001fedc2 = t1096;
    *(uint8_t*)0x7fff001fedc1 = t1097;
    *(uint64_t*)0x7fff001fedc0 = v22407;

    // 0x1806705c4: lea r12d, [rdx + rax]
    *(bytes<0>*)<sym> = t1098;

    // 0x1806705c8: and r12d, r15d
    *(bytes<0>*)<sym> = t1099;

    // 0x1806705e4: cmp esi, r12d
    *(bytes<0>*)<sym> = t1100;

    // 0x1806705ea: add r10d, edx
    *(bytes<0>*)<sym> = t1101;

    // 0x1806705f0: and r15d, edi
    *(bytes<0>*)<sym> = t1102;

    // 0x180670605: cmp r13d, r15d
    *(bytes<0>*)<sym> = t1103;

    // 0x180670621: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t1104;

    // 0x180670641: movzx eax, dl
    *(bytes<0>*)<sym> = t1105;
    *(bytes<0>*)<sym> = t1106;

    // 0x18067066d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22670;

    // 0x1806706a9: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806706b2: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180670725: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x77;
    *(uint8_t*)0x7fff001fedee = 0x28;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0x54;
    *(uint8_t*)0x7fff001fedeb = 0x9f;
    *(uint8_t*)0x7fff001fedea = 0xf9;
    *(uint8_t*)0x7fff001fede9 = 0x21;
    *(uint64_t*)0x7fff001fede8 = v23034;

    // 0x1806707a9: cmp r8, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v23150;

    // 0x1806707ee: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v23204;

    // 0x1806708d5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t1107;
    *(uint8_t*)0x7fff001fed6e = t1108;
    *(uint8_t*)0x7fff001fed6d = t1109;
    *(uint8_t*)0x7fff001fed6c = t1110;
    *(uint8_t*)0x7fff001fed6b = t1111;
    *(uint8_t*)0x7fff001fed6a = t1112;
    *(uint8_t*)0x7fff001fed69 = t1113;
    *(uint64_t*)0x7fff001fed68 = v23558;

    // 0x1806709d3: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0xa1;
    *(uint8_t*)0x7fff001fee46 = 0x6;
    *(uint8_t*)0x7fff001fee45 = 0xa7;
    *(uint8_t*)0x7fff001fee44 = 0xd1;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0x5a;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v23873;

    // 0x1806709db: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t1114;
    *(uint8_t*)0x7fff001fee7e = t1115;
    *(uint8_t*)0x7fff001fee7d = t1116;
    *(uint8_t*)0x7fff001fee7c = t1117;
    *(uint8_t*)0x7fff001fee7b = t1118;
    *(uint8_t*)0x7fff001fee7a = t1119;
    *(uint8_t*)0x7fff001fee79 = t1120;
    *(uint64_t*)0x7fff001fee78 = v23886;

    // 0x1806709e0: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t1121;
    *(uint8_t*)0x7fff001feebe = t1122;
    *(uint8_t*)0x7fff001feebd = t1123;
    *(uint8_t*)0x7fff001feebc = t1124;
    *(uint8_t*)0x7fff001feebb = t1125;
    *(uint8_t*)0x7fff001feeba = t1126;
    *(uint8_t*)0x7fff001feeb9 = t1127;
    *(uint64_t*)0x7fff001feeb8 = v23024;

    // 0x1806709e5: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t1128;
    *(uint8_t*)0x7fff001feec6 = t1129;
    *(uint8_t*)0x7fff001feec5 = t1130;
    *(uint8_t*)0x7fff001feec4 = t1131;
    *(uint8_t*)0x7fff001feec3 = t1132;
    *(uint8_t*)0x7fff001feec2 = t1133;
    *(uint8_t*)0x7fff001feec1 = t1134;
    *(uint64_t*)0x7fff001feec0 = v23396;

    // 0x1806709f4: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t1135;
    *(uint8_t*)0x7fff001feefe = t1136;
    *(uint8_t*)0x7fff001feefd = t1137;
    *(uint8_t*)0x7fff001feefc = t1138;
    *(uint8_t*)0x7fff001feefb = t1139;
    *(uint8_t*)0x7fff001feefa = t1140;
    *(uint8_t*)0x7fff001feef9 = t1141;
    *(uint64_t*)0x7fff001feef8 = v23921;

    // 0x1806709fc: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t1142;
    *(uint8_t*)0x7fff001fef0e = t1143;
    *(uint8_t*)0x7fff001fef0d = t1144;
    *(uint8_t*)0x7fff001fef0c = t1145;
    *(uint8_t*)0x7fff001fef0b = t1146;
    *(uint8_t*)0x7fff001fef0a = t1147;
    *(uint8_t*)0x7fff001fef09 = t1148;
    *(uint64_t*)0x7fff001fef08 = v23807;

    // 0x180670a25: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v23977;

    // 0x180670aae: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v24165;
```
