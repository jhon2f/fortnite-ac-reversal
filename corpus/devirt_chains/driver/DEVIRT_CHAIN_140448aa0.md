# Devirtualized pseudocode — chain driver_140448aa0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140448aa0` |
| seed | `0xccae3aaa5b41a06d` |
| insns_emulated | `4000` |
| expected_insns | `1409` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22177b3c0d7d675e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1322 |
| raw mem_writes | 6535 |
| stmts after lifting | 2945 |
| constant-only writes before fold | 1748 |
| constant-only writes after fold  | 1748 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 901 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x22177b3c0d7d53de
   rcx = 0x3901c84437163c13
   rdx = 0xff51afd7ed558ccd
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x22177b3c0d7d6760
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2820)
    t2 = (v2845 - v2826)
    t3 = (v2855 + v2847)
    t4 = (v2826 + v2820)
    t5 = (v2955 + v2951)
    t6 = (v3157 - v3150)
    t7 = (v3167 + v3159)
    t8 = (v3150 + v2820)
    t9 = (v3181 + v3177)
   t10 = (v3219 - v3212)
   t11 = (v3229 + v3221)
   t12 = (v3212 + v2820)
   t13 = (v3247 + v3239)
   t14 = (v3362 - v3355)
   t15 = (v3372 + v3364)
   t16 = (v3355 + v2820)
   t17 = (v3386 + v3382)
   t18 = (v2837 - v3430)
   t19 = (v3445 + v3437)
   t20 = (v3480 * v2820)
   t21 = (v3499 + v3482)
   t22 = (v3506 - v3430)
   t23 = (v3514 - v3455)
   t24 = (v3530 + v3522)
   t25 = (v3430 + v2820)
   t26 = (v3540 + v3455)
   t27 = (v3066 - v2833)
   t28 = (v3825 - v3036)
   t29 = (v3829 + v3818)
   t30 = (v3837 - v3847)
   t31 = (v3862 + v3854)
   t32 = (v3239 - v4062)
   t33 = (v4072 + v4064)
   t34 = (v4603 ^ v4599)
   t35 = (v4605 * v4599)
   t36 = (v4616 >> 0x3c)
   t37 = (v4642 >> 0x1a)
   t38 = zext<?>(v4653)
   t39 = (v4646 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t40 = (v4656 ^ v4612)
   t41 = (v4681 * v4599)
   t42 = (v4694 ^ v4692)
   t43 = (v4696 * v4692)
   t44 = (v4707 >> 0x3c)
   t45 = (v4716 >> 0x1a)
   t46 = zext<?>(v4727)
   t47 = (v4720 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t48 = (v4730 ^ v4703)
   t49 = (v4737 * v4692)
   t50 = (v4744 ^ v4688)
   t51 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t52 = (v4835 ^ v4833)
   t53 = (v4837 * v4833)
   t54 = (v4848 >> 0x3c)
   t55 = (v4857 >> 0x1a)
   t56 = zext<?>(v4868)
   t57 = (v4861 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t58 = (v4871 ^ v4844)
   t59 = (v4878 * v4833)
   t60 = (v4885 ^ v4688)
   t61 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t62 = (v4930 ^ v4928)
   t63 = (v4932 * v4928)
   t64 = (v4943 >> 0x3c)
   t65 = (v4952 >> 0x1a)
   t66 = zext<?>(v4963)
   t67 = (v4956 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t68 = (v4966 ^ v4939)
   t69 = (v4973 * v4928)
   t70 = concat(0x0, (((v4825 == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)))
   t71 = (v4980 ^ v4688)
   t72 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v5024)
   t74 = (v4601 ^ v5034)
   t75 = (v5036 * v5034)
   t76 = (v5047 >> 0x3c)
   t77 = (v5056 >> 0x1a)
   t78 = zext<?>(v5067)
   t79 = (v5060 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t80 = (v5070 ^ v5043)
   t81 = (v5077 * v5034)
   t82 = (v5084 ^ v4688)
   t83 = (v5111 + v5103)
   t84 = (v5159 ^ v5155)
   t85 = (v5161 * v5155)
   t86 = (v5172 >> 0x3c)
   t87 = (v5200 >> 0x1a)
   t88 = zext<?>(v5211)
   t89 = (v5204 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t90 = (v5214 ^ v5168)
   t91 = (v5230 ^ v5228)
   t92 = (v5234 * v5228)
   t93 = (v5245 >> 0x3c)
   t94 = (v5254 >> 0x1a)
   t95 = zext<?>(v5265)
   t96 = (v5258 >> (zext<64>(extract<7:0>(v5247)) & 0x3f))
   t97 = (v5221 * v5155)
   t98 = (v5268 ^ v5241)
   t99 = (v5279 * v5228)
  t100 = (v5286 ^ v5275)
  t101 = concat(0x0, ((v5349 == 1) ? 0x1 : 0x0))
  t102 = (v5359 ^ v5357)
  t103 = (v5361 * v5357)
  t104 = (v5372 >> 0x3c)
  t105 = (v5381 >> 0x1a)
  t106 = zext<?>(v5392)
  t107 = (v5385 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
  t108 = (v5395 ^ v5368)
  t109 = (v5402 * v5357)
  t110 = (v5409 ^ v5275)
  t111 = concat(0x0, ((v5435 == 1) ? 0x1 : 0x0))
  t112 = (v5454 ^ v5452)
  t113 = (v5456 * v5452)
  t114 = (v5467 >> 0x3c)
  t115 = (v5476 >> 0x1a)
  t116 = zext<?>(v5487)
  t117 = (v5480 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
  t118 = (v5490 ^ v5463)
  t119 = (v5497 * v5452)
  t120 = concat(0x0, (((v5349 == 1) ? 0x1 : 0x0) & ((v5435 == 1) ? 0x1 : 0x0)))
  t121 = (v5504 ^ v5275)
  t122 = concat(0x0, ((v5544 == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5548)
  t124 = (v5560 ^ v5558)
  t125 = (v5562 * v5558)
  t126 = (v5573 >> 0x3c)
  t127 = (v5582 >> 0x1a)
  t128 = zext<?>(v5593)
  t129 = (v5586 >> (zext<64>(extract<7:0>(v5575)) & 0x3f))
  t130 = (v5596 ^ v5569)
  t131 = (v5603 * v5558)
  t132 = (v5610 ^ v5275)
  t133 = (v5735 + v5653)
  t134 = (v7179 - v7172)
  t135 = (v7275 - v7195)
  t136 = zext<?>(v7428)
  t137 = zext<?>(v7433)
  t138 = zext<?>(v7441)
  t139 = zext<?>(v7444)
  t140 = zext<?>(v7452)
  t141 = zext<?>(v7461)
  t142 = zext<?>(v7464)
  t143 = zext<?>(v7472)
  t144 = zext<?>(v7481)
  t145 = zext<?>(v7490)
  t146 = zext<?>(v7499)
  t147 = (v7507 >> 0x15)
  t148 = zext<?>(v7516)
  t149 = zext<?>(v7519)
  t150 = (v7527 >> 0x14)
  t151 = zext<?>(v7536)
  t152 = concat(0x0, (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7569)
  t154 = zext<?>(v7580)
  t155 = zext<?>(v7589)
  t156 = (v7590 << 0x15)
  t157 = (v7500 | v7600)
  t158 = zext<?>(v7616)
  t159 = (v7624 >> 0x2a)
  t160 = zext<?>(v7633)
  t161 = zext<?>(v7636)
  t162 = (v7644 >> 0x29)
  t163 = zext<?>(v7653)
  t164 = zext<?>(v7661)
  t165 = concat(0x0, (((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7686)
  t167 = zext<?>(v7695)
  t168 = concat(0x0, ((v7716 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7720)
  t170 = zext<?>(v7723)
  t171 = zext<?>(v7731)
  t172 = zext<?>(v7747)
  t173 = (v7607 & v7756)
  t174 = zext<?>(v7767)
  t175 = zext<?>(v7776)
  t176 = (v7777 << 0x2a)
  t177 = (v7758 | v7787)
  t178 = zext<?>(v7803)
  t179 = (v7811 >> 0x3f)
  t180 = zext<?>(v7820)
  t181 = zext<?>(v7828)
  t182 = concat(extract<63:8>(v7637), (((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v7637), ((((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7820)))
  t184 = concat(extract<63:8>(v7821), (((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((v7716 == 1) ? 0x1 : 0x0) & (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, ((((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0) | (((v7716 == 1) ? 0x1 : 0x0) & (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0))))
  t187 = zext<?>(v7877)
  t188 = zext<?>(v7886)
  t189 = concat(0x0, ((v7900 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((v7900 == 1) ? 0x1 : 0x0) & ((((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0) | (((v7716 == 1) ? 0x1 : 0x0) & (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0)))))
  t191 = concat(0x0, ((((v7900 == 1) ? 0x1 : 0x0) & ((((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0) | (((v7716 == 1) ? 0x1 : 0x0) & (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0)))) | (((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0)))
  t192 = concat(0x0, (((((v7900 == 1) ? 0x1 : 0x0) & ((((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0) | (((v7716 == 1) ? 0x1 : 0x0) & (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0)))) | (((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7820))))
  t193 = zext<?>(v7926)
  t194 = (v7927 << 0x3f)
  t195 = ((extract<0:0>((v7794 >> 0x3f)) == 0) ? v7794 : (v7794 & (v7794 - 0x8000000000000000)))
  t196 = (v7937 | v7929)
  t197 = (v7946 - v7939)
  t198 = (v7970 - v7962)
  t199 = zext<?>(v8036)
  t200 = zext<?>(v8039)
  t201 = zext<?>(v8047)
  t202 = zext<?>(v8050)
  t203 = zext<?>(v8058)
  t204 = zext<?>(v8067)
  t205 = zext<?>(v8070)
  t206 = zext<?>(v8078)
  t207 = zext<?>(v8087)
  t208 = zext<?>(v8090)
  t209 = zext<?>(v8099)
  t210 = (v8107 >> 0x19)
  t211 = zext<?>(v8116)
  t212 = zext<?>(v8119)
  t213 = (v8127 >> 0x18)
  t214 = zext<?>(v8136)
  t215 = concat(0x0, (((~(v8153) & ~(v8157)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v8169)
  t217 = zext<?>(v8180)
  t218 = zext<?>(v8189)
  t219 = (v8190 << 0x19)
  t220 = (v8100 | v8200)
  t221 = zext<?>(v8214)
  t222 = (v8222 >> 0x32)
  t223 = (v7426 >> 0x31)
  t224 = zext<?>(v8238)
  t225 = zext<?>(v8246)
  t226 = zext<?>(v8254)
  t227 = zext<?>(v8263)
  t228 = concat(0x0, ((v8284 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v8288)
  t230 = concat(0x0, (((~(v8305) & ~(v8309)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v8313)
  t232 = zext<?>(v8321)
  t233 = concat(extract<63:16>(v8224), (extract<15:0>(v8224) + zext<?>(v8332)))
  t234 = zext<?>(v8346)
  t235 = zext<?>(v8355)
  t236 = (v8356 << 0x32)
  t237 = (v8207 & v8371)
  t238 = (v8373 | v8364)
  t239 = (v8387 - v7962)
  t240 = (v8472 - v8470)
  t241 = (v8482 + v8474)
  t242 = (v8785 - v8744)
  t243 = (v9234 * v9236)
  t244 = (v9242 + v9238)
  t245 = (v9310 * v9236)
  t246 = (v9302 - v9292)
  t247 = (v9292 + v9312)
  t248 = (v9332 + v9324)
  t249 = (v8380 - v9390)
  t250 = zext<?>(v9492)
  t251 = concat(extract<63:8>(v9493), (((v5020 == 1) ? 0x1 : 0x0) & ((v4825 == 1) ? 0x1 : 0x0)))
  t252 = concat(extract<63:8>(v9493), 0x0)
  t253 = zext<?>(v9520)
  t254 = concat(extract<63:8>(v9521), (((v5544 == 1) ? 0x1 : 0x0) & ((v5349 == 1) ? 0x1 : 0x0)))
  t255 = concat(extract<63:8>(v9521), 0x0)
  t256 = (v9690 - v9692)
  t257 = (v9683 - v9720)
  t258 = (v9738 + v9728)
  t259 = (v9784 - v9776)
  t260 = (v9837 + v5614)
  t261 = (v10278 * v10276)
  t262 = (v10284 >> 0x20)
  t263 = (v10293 >> 0x3c)
  t264 = (v10286 >> (zext<64>(extract<7:0>(v10295)) & 0x3f))
  t265 = (v10302 ^ v10280)
  t266 = (v10311 * v10276)
  t267 = (v10318 ^ v10144)
  t268 = (v10356 * v10322)
  t269 = (v10362 ^ v10144)
  t270 = (v10364 ^ v10358)
  t271 = (v10322 * v10309)
  t272 = (v10382 - v10378)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2807)
  t358 = extract<55:48>(v2807)
  t359 = extract<47:40>(v2807)
  t360 = extract<39:32>(v2807)
  t361 = extract<31:24>(v2807)
  t362 = extract<23:16>(v2807)
  t363 = extract<15:8>(v2807)
  t364 = extract<63:56>(v2984)
  t365 = extract<55:48>(v2984)
  t366 = extract<47:40>(v2984)
  t367 = extract<39:32>(v2984)
  t368 = extract<31:24>(v2984)
  t369 = extract<23:16>(v2984)
  t370 = extract<15:8>(v2984)
  t371 = extract<63:56>(v3010)
  t372 = extract<55:48>(v3010)
  t373 = extract<47:40>(v3010)
  t374 = extract<39:32>(v3010)
  t375 = extract<31:24>(v3010)
  t376 = extract<23:16>(v3010)
  t377 = extract<15:8>(v3010)
  t378 = extract<63:56>(v3023)
  t379 = extract<55:48>(v3023)
  t380 = extract<47:40>(v3023)
  t381 = extract<39:32>(v3023)
  t382 = extract<31:24>(v3023)
  t383 = extract<23:16>(v3023)
  t384 = extract<15:8>(v3023)
  t385 = extract<63:56>(v3040)
  t386 = extract<55:48>(v3040)
  t387 = extract<47:40>(v3040)
  t388 = extract<39:32>(v3040)
  t389 = extract<31:24>(v3040)
  t390 = extract<23:16>(v3040)
  t391 = extract<15:8>(v3040)
  t392 = extract<63:56>(v3068)
  t393 = extract<55:48>(v3068)
  t394 = extract<47:40>(v3068)
  t395 = extract<39:32>(v3068)
  t396 = extract<31:24>(v3068)
  t397 = extract<23:16>(v3068)
  t398 = extract<15:8>(v3068)
  t399 = extract<63:56>(v3083)
  t400 = extract<55:48>(v3083)
  t401 = extract<47:40>(v3083)
  t402 = extract<39:32>(v3083)
  t403 = extract<31:24>(v3083)
  t404 = extract<23:16>(v3083)
  t405 = extract<15:8>(v3083)
  t406 = extract<63:56>(v3122)
  t407 = extract<55:48>(v3122)
  t408 = extract<47:40>(v3122)
  t409 = extract<39:32>(v3122)
  t410 = extract<31:24>(v3122)
  t411 = extract<23:16>(v3122)
  t412 = extract<15:8>(v3122)
  t413 = extract<63:56>(v3081)
  t414 = extract<55:48>(v3081)
  t415 = extract<47:40>(v3081)
  t416 = extract<39:32>(v3081)
  t417 = extract<31:24>(v3081)
  t418 = extract<23:16>(v3081)
  t419 = extract<15:8>(v3081)
  t420 = extract<63:56>(v3482)
  t421 = extract<55:48>(v3482)
  t422 = extract<47:40>(v3482)
  t423 = extract<39:32>(v3482)
  t424 = extract<31:24>(v3482)
  t425 = extract<23:16>(v3482)
  t426 = extract<15:8>(v3482)
  t427 = extract<63:56>(v2820)
  t428 = extract<55:48>(v2820)
  t429 = extract<47:40>(v2820)
  t430 = extract<39:32>(v2820)
  t431 = extract<31:24>(v2820)
  t432 = extract<23:16>(v2820)
  t433 = extract<15:8>(v2820)
  t434 = extract<31:0>(v4618)
  t435 = extract<31:0>(v4709)
  t436 = (v4810 - v4817)
  t437 = ((v4825 == 1) ? 0x1 : 0x0)
  t438 = extract<31:0>(v4850)
  t439 = (v4889 - v4896)
  t440 = extract<31:0>(v4945)
  t441 = (v4998 - v5005)
  t442 = extract<31:0>(v5022)
  t443 = ((v5020 == 1) ? 0x1 : 0x0)
  t444 = extract<31:0>(v5049)
  t445 = extract<31:0>(v5174)
  t446 = extract<31:0>(v5247)
  t447 = (v5334 - v5341)
  t448 = ((v5349 == 1) ? 0x1 : 0x0)
  t449 = extract<31:0>(v5374)
  t450 = (v5413 - v5420)
  t451 = extract<31:0>(v5469)
  t452 = (v5522 - v5529)
  t453 = extract<31:0>(v5546)
  t454 = ((v5544 == 1) ? 0x1 : 0x0)
  t455 = extract<31:0>(v5575)
  t456 = extract<63:56>(v5614)
  t457 = extract<55:48>(v5614)
  t458 = extract<47:40>(v5614)
  t459 = extract<39:32>(v5614)
  t460 = extract<31:24>(v5614)
  t461 = extract<23:16>(v5614)
  t462 = extract<15:8>(v5614)
  t463 = extract<31:0>(v7426)
  t464 = (v7428 & 0x1fffff)
  t465 = (v7441 & 0x3d5c7)
  t466 = (v7444 + v7444)
  t467 = extract<31:0>((0x13d5c7 + v7426))
  t468 = (v7461 & 0x1fffff)
  t469 = -(v7452)
  t470 = (v7472 + extract<31:0>(v7426))
  t471 = (v7481 + 0x13d5c7)
  t472 = (v7490 & 0x1fffff)
  t473 = extract<31:0>(v7509)
  t474 = (v7516 & 0x1fffff)
  t475 = (extract<31:0>(v7529) & 0x106fdb)
  t476 = (v7499 - v7464)
  t477 = (v7464 - v7433)
  t478 = ((extract<31:0>(v7509) + 0x1837ed) + zext<?>(v7563))
  t479 = (v7569 - v7536)
  t480 = (v7580 - extract<31:0>(v7559))
  t481 = (v7589 & 0x1fffff)
  t482 = extract<31:0>(v7626)
  t483 = (v7633 & 0x1fffff)
  t484 = (extract<31:0>(v7646) & 0xf9445)
  t485 = (v7569 & 0x1fffff)
  t486 = (v7616 - v7661)
  t487 = (v7536 + extract<31:0>(v7559))
  t488 = -(v7686)
  t489 = (v7695 & 0x1fffff)
  t490 = extract<31:0>(v7718)
  t491 = (v7720 & extract<31:0>(v7559))
  t492 = (v7723 | extract<31:0>(v7684))
  t493 = (v7661 - v7519)
  t494 = ((extract<31:0>(v7626) + 0x7ca22) + zext<?>(v7741))
  t495 = (v7747 - v7653)
  t496 = (v7767 - v7731)
  t497 = (v7776 & 0x1fffff)
  t498 = (extract<31:0>(v7813) ^ 0x7561dfe3)
  t499 = (v7747 & 0x1fffff)
  t500 = (v7636 - v7828)
  t501 = (v7803 - v7828)
  t502 = (v7731 + v7653)
  t503 = -(v7877)
  t504 = (v7886 & 0x1fffff)
  t505 = (((((v7900 == 1) ? 0x1 : 0x0) & ((((~(v7678) & ~(v7682)) == 1) ? 0x1 : 0x0) | (((v7716 == 1) ? 0x1 : 0x0) & (((~(v7553) & ~(v7557)) == 1) ? 0x1 : 0x0)))) | (((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7820)))
  t506 = zext<?>(v7925)
  t507 = (v8036 & 0x1ffffff)
  t508 = (v8047 & 0x24414c)
  t509 = (v8050 + v8050)
  t510 = extract<31:0>((0x124414c + v7426))
  t511 = (v8067 & 0x1ffffff)
  t512 = -(v8058)
  t513 = extract<31:0>((v7426 + v8079))
  t514 = (v8087 + 0x124414c)
  t515 = (v8090 & 0x1ffffff)
  t516 = extract<31:0>(v8109)
  t517 = (v8116 & 0x1ffffff)
  t518 = (extract<31:0>(v8129) & 0x18e8bdf)
  t519 = (v8099 - v8070)
  t520 = (v8070 - v8039)
  t521 = ((extract<31:0>(v8109) + 0x1c745ef) + zext<?>(v8163))
  t522 = (v8169 - v8136)
  t523 = (v8180 - extract<31:0>(v8159))
  t524 = (v8189 & 0x1ffffff)
  t525 = (extract<31:0>(v8231) & 0x1cd)
  t526 = (v8169 & 0x1ffffff)
  t527 = (v8136 + extract<31:0>(v8159))
  t528 = -(v8254)
  t529 = (v8263 & 0x1ffffff)
  t530 = (extract<31:0>(v8286) & extract<31:0>(v8159))
  t531 = (v8214 - v8246)
  t532 = (extract<31:0>(v8311) | v8288)
  t533 = (v8313 + v8238)
  t534 = (v8246 - v8119)
  t535 = (extract<31:0>(v8338) - v8321)
  t536 = (v8346 + 0xe6)
  t537 = extract<63:56>(v8419)
  t538 = extract<55:48>(v8419)
  t539 = extract<47:40>(v8419)
  t540 = extract<39:32>(v8419)
  t541 = extract<31:24>(v8419)
  t542 = extract<23:16>(v8419)
  t543 = extract<15:8>(v8419)
  t544 = extract<63:56>(v8556)
  t545 = extract<55:48>(v8556)
  t546 = extract<47:40>(v8556)
  t547 = extract<39:32>(v8556)
  t548 = extract<31:24>(v8556)
  t549 = extract<23:16>(v8556)
  t550 = extract<15:8>(v8556)
  t551 = extract<63:56>(v9346)
  t552 = extract<55:48>(v9346)
  t553 = extract<47:40>(v9346)
  t554 = extract<39:32>(v9346)
  t555 = extract<31:24>(v9346)
  t556 = extract<23:16>(v9346)
  t557 = extract<15:8>(v9346)
  t558 = extract<63:56>(v9371)
  t559 = extract<55:48>(v9371)
  t560 = extract<47:40>(v9371)
  t561 = extract<39:32>(v9371)
  t562 = extract<31:24>(v9371)
  t563 = extract<23:16>(v9371)
  t564 = extract<15:8>(v9371)
  t565 = extract<63:56>(v9404)
  t566 = extract<55:48>(v9404)
  t567 = extract<47:40>(v9404)
  t568 = extract<39:32>(v9404)
  t569 = extract<31:24>(v9404)
  t570 = extract<23:16>(v9404)
  t571 = extract<15:8>(v9404)
  t572 = extract<63:56>(v9814)
  t573 = extract<55:48>(v9814)
  t574 = extract<47:40>(v9814)
  t575 = extract<39:32>(v9814)
  t576 = extract<31:24>(v9814)
  t577 = extract<23:16>(v9814)
  t578 = extract<15:8>(v9814)
  t579 = extract<63:56>(v10150)
  t580 = extract<55:48>(v10150)
  t581 = extract<47:40>(v10150)
  t582 = extract<39:32>(v10150)
  t583 = extract<31:24>(v10150)
  t584 = extract<23:16>(v10150)
  t585 = extract<15:8>(v10150)
  t586 = extract<63:56>(v10158)
  t587 = extract<55:48>(v10158)
  t588 = extract<47:40>(v10158)
  t589 = extract<39:32>(v10158)
  t590 = extract<31:24>(v10158)
  t591 = extract<23:16>(v10158)
  t592 = extract<15:8>(v10158)
  t593 = extract<63:56>(v10190)
  t594 = extract<55:48>(v10190)
  t595 = extract<47:40>(v10190)
  t596 = extract<39:32>(v10190)
  t597 = extract<31:24>(v10190)
  t598 = extract<23:16>(v10190)
  t599 = extract<15:8>(v10190)
  t600 = extract<63:56>(v10188)
  t601 = extract<55:48>(v10188)
  t602 = extract<47:40>(v10188)
  t603 = extract<39:32>(v10188)
  t604 = extract<31:24>(v10188)
  t605 = extract<23:16>(v10188)
  t606 = extract<15:8>(v10188)
  t607 = extract<7:0>(v10384)
  t608 = (0x2 * extract<7:0>(v10384))
  t609 = (0x3 * extract<7:0>(v10384))
  t610 = (0x4 * extract<7:0>(v10384))
  t611 = (0x5 * extract<7:0>(v10384))
  t612 = (0x6 * extract<7:0>(v10384))
  t613 = (0x7 * extract<7:0>(v10384))
  t614 = (0x8 * extract<7:0>(v10384))
  t615 = (0x9 * extract<7:0>(v10384))
  t616 = (0xa * extract<7:0>(v10384))
  t617 = (0xb * extract<7:0>(v10384))
  t618 = (0xc * extract<7:0>(v10384))
  t619 = (0xd * extract<7:0>(v10384))
  t620 = (0xe * extract<7:0>(v10384))
  t621 = (0xf * extract<7:0>(v10384))
  t622 = (0x10 * extract<7:0>(v10384))
  t623 = (0x11 * extract<7:0>(v10384))
  t624 = (0x12 * extract<7:0>(v10384))
  t625 = (0x13 * extract<7:0>(v10384))
  t626 = (0x14 * extract<7:0>(v10384))
  t627 = (0x15 * extract<7:0>(v10384))
  t628 = (0x16 * extract<7:0>(v10384))
  t629 = (0x17 * extract<7:0>(v10384))
  t630 = (0x18 * extract<7:0>(v10384))
  t631 = (0x19 * extract<7:0>(v10384))
  t632 = (0x1a * extract<7:0>(v10384))
  t633 = (0x1b * extract<7:0>(v10384))
  t634 = (0x1c * extract<7:0>(v10384))
  t635 = (0x1d * extract<7:0>(v10384))
  t636 = (0x1e * extract<7:0>(v10384))
  t637 = (0x1f * extract<7:0>(v10384))
  t638 = (0x20 * extract<7:0>(v10384))
  t639 = (0x21 * extract<7:0>(v10384))
  t640 = (0x22 * extract<7:0>(v10384))
  t641 = (0x23 * extract<7:0>(v10384))
  t642 = (0x24 * extract<7:0>(v10384))
  t643 = (0x25 * extract<7:0>(v10384))
  t644 = (0x26 * extract<7:0>(v10384))
  t645 = (0x27 * extract<7:0>(v10384))
  t646 = (0x28 * extract<7:0>(v10384))
  t647 = (0x29 * extract<7:0>(v10384))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009bfd6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142638b75: mov rbp, rsp
    rbp = v2770;

    // 0x142638b7f: mov r9, r12
    r9 = v2673;

    // 0x142638b82: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142638b8d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142638b96: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142638b9e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142638bba: mov rsi, r12
    rsi = v2833;

    // 0x142638bbd: sub rsi, rcx
    rsi = t1;

    // 0x142638bc0: mov rdx, rsi
    rdx = v2837;

    // 0x142638bc3: sub rdx, rax
    rdx = t2;

    // 0x142638bd0: add r8, rdx
    r8 = t3;

    // 0x142638c1b: or rdi, r14
    rdi = v2931;

    // 0x142638c1e: imul r8, rdi
    r8 = v2857;

    // 0x142638c22: add rax, rcx
    rax = t4;

    // 0x142638c25: add rax, r8
    rax = t5;

    // 0x142638c28: mov r10, r9
    r10 = v2792;

    // 0x142638c32: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x142638c45: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2054;

    // 0x142638c4d: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x142638c5b: mov r13, qword ptr [r9 + 0xa8]
    r13 = v2315;

    // 0x142638c62: mov r11, qword ptr [r9 + 0xc0]
    r11 = v2390;

    // 0x142638c69: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x142638c77: mov rbx, qword ptr [r9 + 0xf0]
    rbx = v2406;

    // 0x142638c82: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v2053;

    // 0x142638c89: mov r8, qword ptr [r9 + 0x100]
    r8 = v2055;

    // 0x142638c94: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x142638c9b: mov r9, qword ptr [r9 + 0x158]
    r9 = v2059;

    // 0x142638cc5: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x142638cee: mov r8, rsi
    r8 = v2837;

    // 0x142638cf1: sub r8, rax
    r8 = t6;

    // 0x142638cfe: add r9, r8
    r9 = t7;

    // 0x142638d01: imul r9, rdi
    r9 = v3169;

    // 0x142638d05: add rax, rcx
    rax = t8;

    // 0x142638d08: add rax, r9
    rax = t9;

    // 0x142638d26: mov r8, rsi
    r8 = v2837;

    // 0x142638d29: sub r8, rax
    r8 = t10;

    // 0x142638d36: add r9, r8
    r9 = t11;

    // 0x142638d39: add rax, rcx
    rax = t12;

    // 0x142638d3c: imul r9, rdi
    r9 = v3231;

    // 0x142638d40: add r9, rax
    r9 = t13;

    // 0x142638da4: mov r9, rsi
    r9 = v2837;

    // 0x142638da7: sub r9, r8
    r9 = t14;

    // 0x142638db4: add r10, r9
    r10 = t15;

    // 0x142638db7: imul r10, rdi
    r10 = v3374;

    // 0x142638dbb: add r8, rcx
    r8 = t16;

    // 0x142638dbe: add r8, r10
    r8 = t17;

    // 0x142638deb: sub rsi, r8
    rsi = t18;

    // 0x142638df8: add r9, rsi
    r9 = t19;

    // 0x142638dfb: imul r9, rdi
    r9 = v3447;

    // 0x142638e12: mov r10, rdi
    r10 = v3476;

    // 0x142638e1f: imul rdi, rcx
    rdi = t20;

    // 0x142638e37: add rsi, rdi
    rsi = t21;

    // 0x142638e3a: sub rsi, r8
    rsi = t22;

    // 0x142638e3d: sub rsi, r9
    rsi = t23;

    // 0x142638e4a: add rdi, rsi
    rdi = t24;

    // 0x142638e4d: add r8, rcx
    r8 = t25;

    // 0x142638e50: mov rbx, rcx
    rbx = v2820;

    // 0x142638e5a: add r8, r9
    r8 = t26;

    // 0x142638e61: add r8, rdi
    r8 = v3561;

    // 0x142638eac: add rdi, r9
    rdi = v3646;

    // 0x142638eca: mov rdi, r11
    rdi = v3038;

    // 0x142638efb: mov rcx, qword ptr [r8 + r12]
    rcx = v3658;

    // 0x142638f03: sub rdx, r12
    rdx = t27;

    // 0x142638f0a: add r12, rdx
    r12 = v2833;

    // 0x142638f0d: sub rsi, rdx
    rsi = v3736;

    // 0x142638f21: mov rdi, qword ptr [rdx + r12]
    rdi = v3658;

    // 0x142638f39: mov rdx, rbx
    rdx = v3548;

    // 0x142638f3c: mov rsi, r13
    rsi = v3036;

    // 0x142638f3f: sub rdx, r13
    rdx = t28;

    // 0x142638f42: add rdx, rcx
    rdx = t29;

    // 0x142638f52: sub rdx, rcx
    rdx = t30;

    // 0x142638f5f: add r8, rdx
    r8 = t31;

    // 0x142638f62: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2901;

    // 0x142638f6d: add r8, rcx
    r8 = v3847;

    // 0x142638fa2: mov r9, rsi
    r9 = v3827;

    // 0x142638fb9: mov rsi, rbx
    rsi = v3915;

    // 0x142638fcd: sub rsi, rdx
    rsi = v3962;

    // 0x142638fe0: add r8, rdx
    r8 = v4003;

    // 0x142638fee: add r8, rcx
    r8 = v4011;

    // 0x142639009: sub rax, rdx
    rax = t32;

    // 0x142639016: add rcx, rax
    rcx = t33;

    // 0x14263901d: mov rax, rdi
    rax = v3803;

    // 0x142639023: sub rax, rcx
    rax = v4088;

    // 0x142639040: add rsi, rcx
    rsi = v4055;

    // 0x14263904a: sub rax, rdi
    rax = v4131;

    // 0x14263905a: add rcx, rdx
    rcx = v4062;

    // 0x14263905d: add rcx, rdi
    rcx = v4161;

    // 0x142639071: add rax, rsi
    rax = v4179;

    // 0x142639085: mov r10, qword ptr [rbp - 0x50]
    r10 = v3053;

    // 0x142639089: mov rdi, r10
    rdi = v4212;

    // 0x14263908c: xor rdi, rsi
    rdi = v4210;

    // 0x142639093: mov rdx, rdi
    rdx = v4223;

    // 0x1426390a1: mov r8, rdi
    r8 = v4223;

    // 0x1426390ab: shr r8, cl
    r8 = v4257;

    // 0x1426390bf: mov r9, r10
    r9 = v4212;

    // 0x1426390c2: xor r9, rsi
    r9 = v4284;

    // 0x1426390c9: mov rdx, r9
    rdx = v4295;

    // 0x1426390d0: mov rdi, r9
    rdi = v4295;

    // 0x1426390fe: mov r9, r10
    r9 = v4212;

    // 0x142639101: mov rsi, r10
    rsi = v4212;

    // 0x142639104: xor r9, r8
    r9 = v4356;

    // 0x14263910b: mov rdx, r9
    rdx = v4369;

    // 0x142639112: mov r10, r9
    r10 = v4369;

    // 0x14263911c: shr r10, cl
    r10 = v4386;

    // 0x142639140: mov r10, rsi
    r10 = v4360;

    // 0x142639143: xor r10, r9
    r10 = v4429;

    // 0x14263914a: mov rdx, r10
    rdx = v4440;

    // 0x142639151: mov r11, r10
    r11 = v4440;

    // 0x142639187: mov r9, rsi
    r9 = v4360;

    // 0x14263918a: xor r9, r8
    r9 = v4516;

    // 0x142639191: mov rdx, r9
    rdx = v4527;

    // 0x142639198: mov r10, r9
    r10 = v4527;

    // 0x1426391c1: mov r11, rcx
    r11 = v4595;

    // 0x1426391ce: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3010;

    // 0x1426391d2: mov r9, rsi
    r9 = v4601;

    // 0x1426391d5: xor r9, r8
    r9 = t34;

    // 0x1426391d8: imul r9, r8
    r9 = t35;

    // 0x1426391dc: mov rdx, r9
    rdx = v4612;

    // 0x1426391df: shr rdx, 0x3c
    rdx = t36;

    // 0x1426391ea: mov rdi, r9
    rdi = v4612;

    // 0x1426391ef: shr rdi, cl
    rdi = t37;

    // 0x1426391f2: mov ecx, edx
    rcx = t38;

    // 0x1426391f4: shr rdi, cl
    rdi = t39;

    // 0x1426391fe: xor rdi, r9
    rdi = t40;

    // 0x142639201: imul rdi, r8
    rdi = t41;

    // 0x14263920f: mov r9, rsi
    r9 = v4601;

    // 0x142639212: xor r9, r8
    r9 = t42;

    // 0x142639215: imul r9, r8
    r9 = t43;

    // 0x142639219: mov rdx, r9
    rdx = v4703;

    // 0x14263921c: shr rdx, 0x3c
    rdx = t44;

    // 0x142639220: mov r10, r9
    r10 = v4703;

    // 0x142639225: shr r10, cl
    r10 = t45;

    // 0x142639228: mov ecx, edx
    rcx = t46;

    // 0x14263922a: shr r10, cl
    r10 = t47;

    // 0x14263922d: xor r10, r9
    r10 = t48;

    // 0x142639230: imul r10, r8
    r10 = t49;

    // 0x142639259: sub r8, r12
    r8 = v4796;

    // 0x142639260: xor r10, rdi
    r10 = t50;

    // 0x142639270: sete r14b
    r14 = t51;

    // 0x142639282: mov r10, rsi
    r10 = v4601;

    // 0x142639285: xor r10, r9
    r10 = t52;

    // 0x142639288: imul r10, r9
    r10 = t53;

    // 0x14263928c: mov rdx, r10
    rdx = v4844;

    // 0x14263928f: shr rdx, 0x3c
    rdx = t54;

    // 0x142639293: mov r11, r10
    r11 = v4844;

    // 0x142639298: shr r11, cl
    r11 = t55;

    // 0x14263929b: mov ecx, edx
    rcx = t56;

    // 0x14263929d: shr r11, cl
    r11 = t57;

    // 0x1426392a0: xor r11, r10
    r11 = t58;

    // 0x1426392a3: imul r11, r9
    r11 = t59;

    // 0x1426392a7: xor r11, rdi
    r11 = t60;

    // 0x1426392b9: sete dl
    rdx = t61;

    // 0x1426392bc: mov r15, rdx
    r15 = v4913;

    // 0x1426392d0: mov r10, rsi
    r10 = v4601;

    // 0x1426392d3: xor r10, r9
    r10 = t62;

    // 0x1426392d6: imul r10, r9
    r10 = t63;

    // 0x1426392da: mov rdx, r10
    rdx = v4939;

    // 0x1426392dd: shr rdx, 0x3c
    rdx = t64;

    // 0x1426392e1: mov r11, r10
    r11 = v4939;

    // 0x1426392e6: shr r11, cl
    r11 = t65;

    // 0x1426392e9: mov ecx, edx
    rcx = t66;

    // 0x1426392eb: shr r11, cl
    r11 = t67;

    // 0x1426392ee: xor r11, r10
    r11 = t68;

    // 0x1426392f1: imul r11, r9
    r11 = t69;

    // 0x1426392f5: and r14b, r15b
    r14 = t70;

    // 0x1426392fb: xor r11, rdi
    r11 = t71;

    // 0x14263930d: sete dl
    rdx = t72;

    // 0x142639310: mov r15d, edx
    r15 = t73;

    // 0x142639323: xor rsi, r9
    rsi = t74;

    // 0x142639326: imul rsi, r9
    rsi = t75;

    // 0x14263932a: mov rdx, rsi
    rdx = v5043;

    // 0x14263932d: shr rdx, 0x3c
    rdx = t76;

    // 0x142639331: mov r11, rsi
    r11 = v5043;

    // 0x142639336: shr r11, cl
    r11 = t77;

    // 0x142639339: mov ecx, edx
    rcx = t78;

    // 0x14263933b: shr r11, cl
    r11 = t79;

    // 0x14263933e: xor r11, rsi
    r11 = t80;

    // 0x142639341: imul r11, r9
    r11 = t81;

    // 0x142639345: xor r11, rdi
    r11 = t82;

    // 0x142639348: add r8, r12
    r8 = v4748;

    // 0x14263934b: sub r11, r8
    r11 = v5088;

    // 0x142639358: add rcx, r11
    rcx = t83;

    // 0x14263936a: add rcx, r8
    rcx = v5095;

    // 0x14263936d: mov rbx, rcx
    rbx = v5145;

    // 0x14263937a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3023;

    // 0x142639381: mov r9, r11
    r9 = v5157;

    // 0x142639384: xor r9, rdi
    r9 = t84;

    // 0x142639387: imul r9, rdi
    r9 = t85;

    // 0x14263938b: mov rdx, r9
    rdx = v5168;

    // 0x14263938e: shr rdx, 0x3c
    rdx = t86;

    // 0x142639392: mov r12, qword ptr [rbp - 0x38]
    r12 = v2822;

    // 0x14263939d: mov r8, r9
    r8 = v5168;

    // 0x1426393a2: shr r8, cl
    r8 = t87;

    // 0x1426393a5: mov ecx, edx
    rcx = t88;

    // 0x1426393a7: shr r8, cl
    r8 = t89;

    // 0x1426393aa: xor r8, r9
    r8 = t90;

    // 0x1426393b7: mov r10, r11
    r10 = v5157;

    // 0x1426393ba: mov r15, r11
    r15 = v5157;

    // 0x1426393bd: xor r10, r9
    r10 = t91;

    // 0x1426393c0: imul r10, r9
    r10 = t92;

    // 0x1426393c4: mov rdx, r10
    rdx = v5241;

    // 0x1426393c7: shr rdx, 0x3c
    rdx = t93;

    // 0x1426393cb: mov r11, r10
    r11 = v5241;

    // 0x1426393d0: shr r11, cl
    r11 = t94;

    // 0x1426393d3: mov ecx, edx
    rcx = t95;

    // 0x1426393d5: shr r11, cl
    r11 = t96;

    // 0x1426393d8: imul r8, rdi
    r8 = t97;

    // 0x1426393dc: xor r11, r10
    r11 = t98;

    // 0x1426393df: imul r11, r9
    r11 = t99;

    // 0x1426393e6: mov rsi, r12
    rsi = v5181;

    // 0x1426393e9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2882;

    // 0x1426393fd: sub rdx, rbx
    rdx = v5303;

    // 0x142639400: mov r13, rbx
    r13 = v5153;

    // 0x142639411: mov rdi, rdx
    rdi = v5328;

    // 0x142639414: xor r11, r8
    r11 = t100;

    // 0x142639424: sete bl
    rbx = t101;

    // 0x142639434: mov r10, r15
    r10 = v5232;

    // 0x142639437: xor r10, r9
    r10 = t102;

    // 0x14263943a: imul r10, r9
    r10 = t103;

    // 0x14263943e: mov rdx, r10
    rdx = v5368;

    // 0x142639441: shr rdx, 0x3c
    rdx = t104;

    // 0x142639445: mov r11, r10
    r11 = v5368;

    // 0x14263944a: shr r11, cl
    r11 = t105;

    // 0x14263944d: mov ecx, edx
    rcx = t106;

    // 0x14263944f: shr r11, cl
    r11 = t107;

    // 0x142639452: xor r11, r10
    r11 = t108;

    // 0x142639455: imul r11, r9
    r11 = t109;

    // 0x142639459: xor r11, r8
    r11 = t110;

    // 0x14263946b: sete dl
    rdx = t111;

    // 0x14263946e: mov r12, rdx
    r12 = v5437;

    // 0x142639482: mov r10, r15
    r10 = v5232;

    // 0x142639485: xor r10, r9
    r10 = t112;

    // 0x142639488: imul r10, r9
    r10 = t113;

    // 0x14263948c: mov rdx, r10
    rdx = v5463;

    // 0x14263948f: shr rdx, 0x3c
    rdx = t114;

    // 0x142639493: mov r11, r10
    r11 = v5463;

    // 0x142639498: shr r11, cl
    r11 = t115;

    // 0x14263949b: mov ecx, edx
    rcx = t116;

    // 0x14263949d: shr r11, cl
    r11 = t117;

    // 0x1426394a0: xor r11, r10
    r11 = t118;

    // 0x1426394a3: imul r11, r9
    r11 = t119;

    // 0x1426394a7: and bl, r12b
    rbx = t120;

    // 0x1426394ad: xor r11, r8
    r11 = t121;

    // 0x1426394bf: sete dl
    rdx = t122;

    // 0x1426394c2: mov r12d, edx
    r12 = t123;

    // 0x1426394d5: mov r10, r15
    r10 = v5232;

    // 0x1426394d8: xor r10, r9
    r10 = t124;

    // 0x1426394db: imul r10, r9
    r10 = t125;

    // 0x1426394df: mov rdx, r10
    rdx = v5569;

    // 0x1426394e2: shr rdx, 0x3c
    rdx = t126;

    // 0x1426394e6: mov r11, r10
    r11 = v5569;

    // 0x1426394eb: shr r11, cl
    r11 = t127;

    // 0x1426394ee: mov ecx, edx
    rcx = t128;

    // 0x1426394f0: shr r11, cl
    r11 = t129;

    // 0x1426394f3: xor r11, r10
    r11 = t130;

    // 0x1426394f6: imul r11, r9
    r11 = t131;

    // 0x1426394fa: xor r11, r8
    r11 = t132;

    // 0x142639504: mov r9, r11
    r9 = v5614;

    // 0x142639507: sub r9, r13
    r9 = v5632;

    // 0x14263950e: sub r9, rdi
    r9 = v5634;

    // 0x14263951f: mov r15, qword ptr [rbp - 0x78]
    r15 = v3748;

    // 0x142639523: mov r11, r15
    r11 = v5674;

    // 0x14263952d: mov rdx, r11
    rdx = v5685;

    // 0x14263953a: mov r14, r11
    r14 = v5685;

    // 0x142639551: add r8, r9
    r8 = t133;

    // 0x142639565: mov r11, r15
    r11 = v5674;

    // 0x14263956f: mov rdx, r11
    rdx = v5767;

    // 0x142639576: mov r10, r11
    r10 = v5767;

    // 0x14263959b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3478;

    // 0x1426395ac: add r9, r13
    r9 = v5313;

    // 0x1426395b9: sub r11, r9
    r11 = v5856;

    // 0x1426395df: mov r13, rdx
    r13 = v5907;

    // 0x1426395f3: mov r14, r15
    r14 = v5674;

    // 0x1426395f6: mov rdi, r15
    rdi = v5674;

    // 0x142639600: mov rdx, r14
    rdx = v5935;

    // 0x142639607: mov r15, r14
    r15 = v5935;

    // 0x14263963d: mov r14, rdi
    r14 = v5926;

    // 0x142639647: mov rdx, r14
    rdx = v6013;

    // 0x14263964e: mov r15, r14
    r15 = v6013;

    // 0x142639699: mov rdx, rdi
    rdx = v6117;

    // 0x1426396a0: mov r12, rdi
    r12 = v6117;

    // 0x1426396b7: sub r12, qword ptr [rbp - 0x30]
    r12 = v6161;

    // 0x1426396bb: sub r12, qword ptr [rbp - 0x10]
    r12 = v6168;

    // 0x1426396bf: sub r12, r8
    r12 = v6176;

    // 0x1426396c2: sub r12, r11
    r12 = v6184;

    // 0x1426396d2: add r9, qword ptr [rbp - 0x108]
    r9 = v2794;

    // 0x1426396d9: add r9, r11
    r9 = v6210;

    // 0x1426396f6: add rcx, rax
    rcx = v6228;

    // 0x142639705: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3053;

    // 0x142639709: mov r14, rbx
    r14 = v6281;

    // 0x14263972c: mov rsi, r10
    rsi = v6328;

    // 0x14263973e: add rsi, rcx
    rsi = v6341;

    // 0x142639741: mov rcx, rsi
    rcx = v6356;

    // 0x142639744: add rsi, rax
    rsi = v6321;

    // 0x14263977a: mov rcx, r9
    rcx = v6394;

    // 0x142639781: mov rdi, rsi
    rdi = v6366;

    // 0x142639849: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6306;

    // 0x142639851: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3053;

    // 0x142639867: mov r10, r9
    r10 = v6394;

    // 0x142639870: mov r11, qword ptr [rbp - 0x58]
    r11 = v6376;

    // 0x14263988e: mov rdx, r10
    rdx = v6871;

    // 0x1426398f1: mov rdi, rdx
    rdi = v6933;

    // 0x142639948: or rdx, r9
    rdx = v7154;

    // 0x14263994b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2807;

    // 0x14263994f: sub rdi, rdx
    rdi = t134;

    // 0x142639952: mov rax, rdi
    rax = v7181;

    // 0x14263995a: add rdx, rax
    rdx = v7172;

    // 0x142639984: add rax, rsi
    rax = v7227;

    // 0x142639987: mov r11, qword ptr [rbp - 0x38]
    r11 = v2822;

    // 0x142639994: mov r9, qword ptr [rbp - 0x78]
    r9 = v3748;

    // 0x14263999b: sub rdi, rax
    rdi = v7181;

    // 0x14263999e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3068;

    // 0x1426399a2: sub r8, rdx
    r8 = t135;

    // 0x1426399a8: lea rax, [rdx + rsi]
    rax = v7195;

    // 0x1426399ac: sub r8, rsi
    r8 = v7277;

    // 0x1426399af: sub r9, rsi
    r9 = v7285;

    // 0x1426399b2: mov rcx, rdi
    rcx = v7267;

    // 0x1426399b5: mov r12, qword ptr [rbp - 0x70]
    r12 = v5123;

    // 0x1426399bd: add rax, rcx
    rax = v7293;

    // 0x1426399c0: sub r8, rcx
    r8 = v7295;

    // 0x1426399c3: sub r9, rcx
    r9 = v7303;

    // 0x1426399c6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5813;

    // 0x1426399cd: or rcx, qword ptr [rbp - 0xf8]
    rcx = v5315;

    // 0x1426399dc: add rax, r8
    rax = v7319;

    // 0x1426399df: sub r9, r8
    r9 = v7335;

    // 0x1426399e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6238;

    // 0x1426399e6: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5866;

    // 0x1426399f5: add r9, rax
    r9 = v7367;

    // 0x1426399ff: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3023;

    // 0x142639a06: mov eax, r10d
    rax = t136;

    // 0x142639a0e: and eax, edx
    rax = t137;

    // 0x142639a10: mov ecx, r10d
    rcx = t138;

    // 0x142639a13: and ecx, 0x3d5c7
    rcx = t139;

    // 0x142639a19: add ecx, ecx
    rcx = t140;

    // 0x142639a1b: lea esi, [r10 + 0x13d5c7]
    rsi = t141;

    // 0x142639a22: and esi, edx
    rsi = t142;

    // 0x142639a24: neg ecx
    rcx = t143;

    // 0x142639a26: add ecx, r10d
    rcx = t144;

    // 0x142639a29: add ecx, 0x13d5c7
    rcx = t145;

    // 0x142639a2f: and ecx, edx
    rcx = t146;

    // 0x142639a31: mov r13, r10
    r13 = v7426;

    // 0x142639a34: shr r13, 0x15
    r13 = t147;

    // 0x142639a38: mov r8d, r13d
    r8 = t148;

    // 0x142639a3b: and r8d, edx
    r8 = t149;

    // 0x142639a3e: mov r14, r10
    r14 = v7426;

    // 0x142639a41: shr r14, 0x14
    r14 = t150;

    // 0x142639a45: and r14d, 0x106fdb
    r14 = t151;

    // 0x142639a50: seta dl
    rdx = t152;

    // 0x142639a55: adc r13d, 0x1837ed
    r13 = t153;

    // 0x142639a5c: mov eax, r13d
    rax = t153;

    // 0x142639a5f: sub eax, r14d
    rax = t154;

    // 0x142639a62: sub eax, edx
    rax = t155;

    // 0x142639a64: mov r9d, eax
    r9 = t155;

    // 0x142639a67: shl rax, 0x15
    rax = t156;

    // 0x142639a6b: or rcx, rax
    rcx = t157;

    // 0x142639a73: and r9d, eax
    r9 = t158;

    // 0x142639a76: mov r15, r10
    r15 = v7426;

    // 0x142639a79: shr r15, 0x2a
    r15 = t159;

    // 0x142639a7d: mov ebx, r15d
    rbx = t160;

    // 0x142639a80: and ebx, eax
    rbx = t161;

    // 0x142639a82: mov rsi, r10
    rsi = v7426;

    // 0x142639a85: shr rsi, 0x29
    rsi = t162;

    // 0x142639a89: and esi, 0xf9445
    rsi = t163;

    // 0x142639a8f: and r13d, eax
    r13 = t164;

    // 0x142639a97: seta dil
    rdi = t165;

    // 0x142639a9b: add r14d, edx
    r14 = t166;

    // 0x142639a9e: neg r14d
    r14 = t167;

    // 0x142639aaa: sete al
    rax = t168;

    // 0x142639aad: mov r14d, eax
    r14 = t169;

    // 0x142639ab0: and r14d, edx
    r14 = t170;

    // 0x142639ab3: or r14d, edi
    r14 = t171;

    // 0x142639ab9: adc r15d, 0x7ca22
    r15 = t172;

    // 0x142639aca: and rcx, r8
    rcx = t173;

    // 0x142639acd: mov r8d, r15d
    r8 = t172;

    // 0x142639ad0: sub r8d, esi
    r8 = t174;

    // 0x142639ad3: sub r8d, r14d
    r8 = t175;

    // 0x142639ad6: mov r9d, r8d
    r9 = t175;

    // 0x142639ad9: shl r8, 0x2a
    r8 = t176;

    // 0x142639add: or rcx, r8
    rcx = t177;

    // 0x142639ae6: and r9d, r13d
    r9 = t178;

    // 0x142639ae9: mov r8, r10
    r8 = v7426;

    // 0x142639aec: shr r8, 0x3f
    r8 = t179;

    // 0x142639af0: xor r8d, r11d
    r8 = t180;

    // 0x142639af3: and r15d, r13d
    r15 = t181;

    // 0x142639af9: seta bl
    rbx = t182;

    // 0x142639afc: xor bl, r8b
    rbx = t183;

    // 0x142639b02: seta r8b
    r8 = t184;

    // 0x142639b06: and al, dl
    rax = t185;

    // 0x142639b08: or dil, al
    rdi = t186;

    // 0x142639b0b: add r14d, esi
    r14 = t187;

    // 0x142639b0e: neg r14d
    r14 = t188;

    // 0x142639b18: sete al
    rax = t189;

    // 0x142639b1b: and al, dil
    rax = t190;

    // 0x142639b1e: or al, r8b
    rax = t191;

    // 0x142639b21: xor al, bl
    rax = t192;

    // 0x142639b23: movzx eax, al
    rax = t193;

    // 0x142639b26: shl rax, 0x3f
    rax = t194;

    // 0x142639b2a: btr rcx, 0x3f
    rcx = t195;

    // 0x142639b2f: or rcx, rax
    rcx = t196;

    // 0x142639b32: mov r9, qword ptr [rbp - 0x68]
    r9 = v2984;

    // 0x142639b36: sub r9, rcx
    r9 = t197;

    // 0x142639b39: mov rax, qword ptr [rbp - 0x40]
    rax = v4663;

    // 0x142639b41: add rcx, rax
    rcx = v7939;

    // 0x142639b4e: sub rdi, rcx
    rdi = t198;

    // 0x142639b56: add rax, rdi
    rax = v7980;

    // 0x142639b59: sub r9, rax
    r9 = v7948;

    // 0x142639b5c: mov rax, qword ptr [rbp - 0x18]
    rax = v7345;

    // 0x142639b60: or rax, r12
    rax = v7313;

    // 0x142639b6b: lea r11, [rcx + rdi]
    r11 = v7962;

    // 0x142639b6f: add r11, r9
    r11 = v8024;

    // 0x142639b78: mov eax, r10d
    rax = t199;

    // 0x142639b7b: and eax, r12d
    rax = t200;

    // 0x142639b7e: mov edx, r10d
    rdx = t201;

    // 0x142639b81: and edx, 0x24414c
    rdx = t202;

    // 0x142639b87: add edx, edx
    rdx = t203;

    // 0x142639b89: lea r8d, [r10 + 0x124414c]
    r8 = t204;

    // 0x142639b90: and r8d, r12d
    r8 = t205;

    // 0x142639b93: neg edx
    rdx = t206;

    // 0x142639b95: lea r13d, [r10 + rdx]
    r13 = t207;

    // 0x142639b99: add r13d, 0x124414c
    r13 = t208;

    // 0x142639ba0: and r13d, r12d
    r13 = t209;

    // 0x142639ba3: mov rdx, r10
    rdx = v7426;

    // 0x142639ba6: shr rdx, 0x19
    rdx = t210;

    // 0x142639baa: mov r15d, edx
    r15 = t211;

    // 0x142639bad: and r15d, r12d
    r15 = t212;

    // 0x142639bb0: mov rbx, r10
    rbx = v7426;

    // 0x142639bb3: shr rbx, 0x18
    rbx = t213;

    // 0x142639bb7: and ebx, 0x18e8bdf
    rbx = t214;

    // 0x142639bc3: seta r14b
    r14 = t215;

    // 0x142639bca: adc edx, 0x1c745ef
    rdx = t216;

    // 0x142639bd0: mov r8d, edx
    r8 = t216;

    // 0x142639bd3: sub r8d, ebx
    r8 = t217;

    // 0x142639bd6: sub r8d, r14d
    r8 = t218;

    // 0x142639bd9: mov esi, r8d
    rsi = t218;

    // 0x142639bdc: shl r8, 0x19
    r8 = t219;

    // 0x142639be0: or r13, r8
    r13 = t220;

    // 0x142639be3: and esi, r12d
    rsi = t221;

    // 0x142639be6: mov r8, r10
    r8 = v7426;

    // 0x142639be9: shr r8, 0x32
    r8 = t222;

    // 0x142639bed: shr r10, 0x31
    r10 = t223;

    // 0x142639bf1: and r10d, 0x1cd
    r10 = t224;

    // 0x142639bf8: and edx, r12d
    rdx = t225;

    // 0x142639bfb: add ebx, r14d
    rbx = t226;

    // 0x142639bfe: neg ebx
    rbx = t227;

    // 0x142639c08: sete al
    rax = t228;

    // 0x142639c0b: and eax, r14d
    rax = t229;

    // 0x142639c12: seta bl
    rbx = t230;

    // 0x142639c15: or ebx, eax
    rbx = t231;

    // 0x142639c17: add ebx, r10d
    rbx = t232;

    // 0x142639c1d: adc r8w, 0
    r8 = t233;

    // 0x142639c22: sub r8d, ebx
    r8 = t234;

    // 0x142639c25: add r8d, 0xe6
    r8 = t235;

    // 0x142639c2c: shl r8, 0x32
    r8 = t236;

    // 0x142639c3a: and r13, rax
    r13 = t237;

    // 0x142639c3d: or r13, r8
    r13 = t238;

    // 0x142639c40: mov r10, r13
    r10 = v8380;

    // 0x142639c43: sub r10, rcx
    r10 = t239;

    // 0x142639c46: sub r10, rdi
    r10 = v8389;

    // 0x142639c49: sub r10, r9
    r10 = v8397;

    // 0x142639c4c: mov r8, qword ptr [rbp - 0x28]
    r8 = v7385;

    // 0x142639c54: add r10, r11
    r10 = v8026;

    // 0x142639c61: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2822;

    // 0x142639c68: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2997;

    // 0x142639c83: add rdi, rcx
    rdi = v8438;

    // 0x142639c86: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3010;

    // 0x142639c8a: mov rax, qword ptr [rbp - 0x160]
    rax = v3592;

    // 0x142639c91: sub rax, rcx
    rax = t240;

    // 0x142639c9e: add r9, rax
    r9 = t241;

    // 0x142639ca1: mov rax, qword ptr [rbp - 0x88]
    rax = v3915;

    // 0x142639cac: add rax, qword ptr [rbp - 0x150]
    rax = v3827;

    // 0x142639cba: mov r11, qword ptr [rbp - 0x10]
    r11 = v7074;

    // 0x142639ce2: add r9, rcx
    r9 = v8470;

    // 0x142639ce5: mov rax, rdx
    rax = v8429;

    // 0x142639cfb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6871;

    // 0x142639d5f: mov rdx, r11
    rdx = v8526;

    // 0x142639d62: btr rdx, 0x3f
    rdx = v8732;

    // 0x142639d71: mov rax, qword ptr [rbp - 0x48]
    rax = v4778;

    // 0x142639d75: or rax, qword ptr [rbp - 0x40]
    rax = v4663;

    // 0x142639d79: or rax, qword ptr [rbp - 0x70]
    rax = v5123;

    // 0x142639d7d: or rax, qword ptr [rbp - 0x18]
    rax = v7345;

    // 0x142639d81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3040;

    // 0x142639d88: sub rcx, rdx
    rcx = t242;

    // 0x142639d96: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3748;

    // 0x142639d9f: mov r8, rdx
    r8 = v8810;

    // 0x142639dd3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4034;

    // 0x142639dda: mov r14, qword ptr [rbp - 0x158]
    r14 = v4191;

    // 0x142639e27: mov r12, qword ptr [rbp - 0x128]
    r12 = v2792;

    // 0x142639e2e: mov rax, qword ptr [rbp - 0xc8]
    rax = v6260;

    // 0x142639e39: mov rax, qword ptr [rbp - 0x118]
    rax = v7407;

    // 0x142639e58: mov rax, qword ptr [rbp - 0x88]
    rax = v8498;

    // 0x142639e7d: mov rcx, rdx
    rcx = v8957;

    // 0x142639e91: or rcx, r14
    rcx = v9160;

    // 0x142639e94: mov rax, qword ptr [rbp - 0x10]
    rax = v8744;

    // 0x142639e9b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8795;

    // 0x142639ea2: add rax, rdx
    rax = v9181;

    // 0x142639ea5: sub rcx, rdx
    rcx = v9183;

    // 0x142639ea8: mov r15, qword ptr [rbp - 0x28]
    r15 = v7385;

    // 0x142639eb0: add rcx, rax
    rcx = v9193;

    // 0x142639ec5: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2820;

    // 0x142639ecc: imul rax, rdi
    rax = t243;

    // 0x142639eda: add rcx, rax
    rcx = t244;

    // 0x142639ee6: mov r9, qword ptr [rbp - 0x198]
    r9 = v2931;

    // 0x142639eed: or rdx, r9
    rdx = v9263;

    // 0x142639ef0: mov r11, qword ptr [rbp - 0x70]
    r11 = v5123;

    // 0x142639ef4: or rdx, r11
    rdx = v9265;

    // 0x142639ef7: or rdx, qword ptr [rbp - 0x18]
    rdx = v9274;

    // 0x142639efb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3053;

    // 0x142639eff: lea rsi, [rcx + r8]
    rsi = v9244;

    // 0x142639f03: imul rdx, rsi
    rdx = v9290;

    // 0x142639f15: add rsi, rcx
    rsi = v9244;

    // 0x142639f22: imul rcx, rdi
    rcx = t245;

    // 0x142639f26: sub rsi, rdx
    rsi = t246;

    // 0x142639f29: add rdx, rcx
    rdx = t247;

    // 0x142639f36: add rcx, rdx
    rcx = t248;

    // 0x142639f3d: add rcx, rsi
    rcx = v9334;

    // 0x142639f48: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3482;

    // 0x142639f53: add rcx, rdi
    rcx = v9236;

    // 0x142639f5e: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3083;

    // 0x142639f65: sub r13, rcx
    r13 = t249;

    // 0x142639f6c: add r13, rcx
    r13 = v9390;

    // 0x142639f6f: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3109;

    // 0x142639f87: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3096;

    // 0x142639fb2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3478;

    // 0x142639fbf: mov r14, qword ptr [rbp - 0x130]
    r14 = v5907;

    // 0x142639fc9: mov edx, dword ptr [rbp - 0xb8]
    rdx = t250;

    // 0x142639fcf: and dl, byte ptr [rbp - 4]
    rdx = t251;

    // 0x142639fd2: and dl, byte ptr [rbp - 0xf0]
    rdx = t252;

    // 0x142639fdb: mov r10, qword ptr [rbp - 0x148]
    r10 = v4913;

    // 0x142639fe5: mov ebx, dword ptr [rbp - 0xb4]
    rbx = t253;

    // 0x142639feb: and bl, byte ptr [rbp - 2]
    rbx = t254;

    // 0x142639fee: mov r13, qword ptr [rbp - 0x38]
    r13 = v2822;

    // 0x142639ffa: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2882;

    // 0x14263a003: and bl, dil
    rbx = t255;

    // 0x14263a009: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5437;

    // 0x14263a01b: or rax, rsi
    rax = v9584;

    // 0x14263a01e: or rax, rdx
    rax = v9591;

    // 0x14263a021: or rax, r10
    rax = v9598;

    // 0x14263a024: or rax, rbx
    rax = v9605;

    // 0x14263a027: or rax, r14
    rax = v9612;

    // 0x14263a02a: imul r8, rax
    r8 = v9444;

    // 0x14263a02e: mul rcx
    rax = v9436;

    // 0x14263a031: add rdx, r8
    rdx = v9626;

    // 0x14263a05f: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3122;

    // 0x14263a066: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3010;

    // 0x14263a06a: sub r8, rdi
    r8 = t256;

    // 0x14263a077: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4663;

    // 0x14263a091: add rdi, rsi
    rdi = v9692;

    // 0x14263a094: sub rdx, rdi
    rdx = t257;

    // 0x14263a097: mov r9, rdi
    r9 = v9720;

    // 0x14263a0a4: add rdi, rdx
    rdi = t258;

    // 0x14263a0a7: mov r10, qword ptr [rbp - 0x48]
    r10 = v4778;

    // 0x14263a0af: add rsi, rdi
    rsi = v9750;

    // 0x14263a0b2: sub r8, rsi
    r8 = v9694;

    // 0x14263a0b5: mov rdx, r8
    rdx = v9762;

    // 0x14263a0bd: add rdi, r9
    rdi = v9736;

    // 0x14263a0c0: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3803;

    // 0x14263a0c7: sub rsi, rdi
    rsi = t259;

    // 0x14263a0ca: sub rsi, rdx
    rsi = v9786;

    // 0x14263a0d1: add rdi, rdx
    rdi = v9776;

    // 0x14263a0d4: add rdi, rsi
    rdi = v9806;

    // 0x14263a0e9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2794;

    // 0x14263a0f3: add rdx, qword ptr [rbp - 0x140]
    rdx = t260;

    // 0x14263a0fa: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5813;

    // 0x14263a10f: add rsi, rdx
    rsi = v9859;

    // 0x14263a14b: add rdx, rcx
    rdx = v9914;

    // 0x14263a152: sub rcx, rdx
    rcx = v9712;

    // 0x14263a15f: add rsi, rcx
    rsi = v9936;

    // 0x14263a166: sub rcx, rsi
    rcx = v9928;

    // 0x14263a173: add rdi, rcx
    rdi = v9958;

    // 0x14263a17e: sub rcx, rdi
    rcx = v9950;

    // 0x14263a18b: add r8, rcx
    r8 = v9980;

    // 0x14263a192: sub rcx, r8
    rcx = v9972;

    // 0x14263a19f: add r9, rcx
    r9 = v10002;

    // 0x14263a1aa: sub rcx, r9
    rcx = v9994;

    // 0x14263a1b7: add r10, rcx
    r10 = v10024;

    // 0x14263a1bf: add rax, qword ptr [rbp - 0x100]
    rax = v3038;

    // 0x14263a1c6: add rax, rdx
    rax = v10038;

    // 0x14263a1c9: add rax, rsi
    rax = v10046;

    // 0x14263a1cc: add rax, rdi
    rax = v10054;

    // 0x14263a1cf: add rax, r8
    rax = v10062;

    // 0x14263a1d2: add rax, r9
    rax = v10070;

    // 0x14263a1d5: add rax, r10
    rax = v10078;

    // 0x14263a1f3: pop rbp
    rbp = v2057;

    // 0x1403aabe0: mov rsp, r12
    rsp = v9026;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9041;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8419;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8462;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8556;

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
    r9 = v9215;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9346;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9371;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9404;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9814;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002553f: mov rsi, rdx
    rsi = v10194;

    // 0x140025542: mov rax, rcx
    rax = v10138;

    // 0x140025545: movabs rdx, 0xff51afd7ed558ccd
    rdx = 0xff51afd7ed558ccd;

    // 0x14002554f: mov r10, r8
    r10 = v10144;

    // 0x140025552: imul r10, rdx
    r10 = t261;

    // 0x140025556: mov rbx, r10
    rbx = v10280;

    // 0x140025559: shr rbx, 0x20
    rbx = t262;

    // 0x14002555d: mov rcx, r10
    rcx = v10280;

    // 0x140025560: shr rcx, 0x3c
    rcx = t263;

    // 0x140025564: shr rbx, cl
    rbx = t264;

    // 0x140025571: xor rbx, r10
    rbx = t265;

    // 0x140025574: imul rbx, rdx
    rbx = t266;

    // 0x140025578: xor rbx, r8
    rbx = t267;

    // 0x14002557f: or r9, rax
    r9 = 0x8c9efab386cae5b3;

    // 0x140025585: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025598: imul rax, rbx
    rax = t268;

    // 0x1400255a6: xor rdi, r8
    rdi = t269;

    // 0x1400255a9: xor rdi, rax
    rdi = t270;

    // 0x1400255ac: imul rbx, rcx
    rbx = t271;

    // 0x1400255b7: sub rax, rbx
    rax = t272;

    // 0x1400255ba: mov rcx, rdi
    rcx = v10371;

    // 0x1400255bd: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x140448ab7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009bfe7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009bff8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142638b74: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142638b86: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xc3;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0x83;
    *(uint8_t*)0x7fff001fed2a = 0xef;
    *(uint8_t*)0x7fff001fed29 = 0xf5;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x142638b92: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x142638be0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x6ac0371dc7de9f38;

    // 0x142638bf3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe0be95401ba7a17c;

    // 0x142638bfa: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2901;

    // 0x142638c0d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe0be95401ba7a17b;

    // 0x142638c14: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2931;

    // 0x142638c2b: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x142638c36: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t364;
    *(uint8_t*)0x7fff001fedce = t365;
    *(uint8_t*)0x7fff001fedcd = t366;
    *(uint8_t*)0x7fff001fedcc = t367;
    *(uint8_t*)0x7fff001fedcb = t368;
    *(uint8_t*)0x7fff001fedca = t369;
    *(uint8_t*)0x7fff001fedc9 = t370;
    *(uint64_t*)0x7fff001fedc8 = v2984;

    // 0x142638c3e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v2997;

    // 0x142638c49: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v3010;

    // 0x142638c54: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t378;
    *(uint8_t*)0x7fff001fed76 = t379;
    *(uint8_t*)0x7fff001fed75 = t380;
    *(uint8_t*)0x7fff001fed74 = t381;
    *(uint8_t*)0x7fff001fed73 = t382;
    *(uint8_t*)0x7fff001fed72 = t383;
    *(uint8_t*)0x7fff001fed71 = t384;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x142638c70: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t385;
    *(uint8_t*)0x7fff001feda6 = t386;
    *(uint8_t*)0x7fff001feda5 = t387;
    *(uint8_t*)0x7fff001feda4 = t388;
    *(uint8_t*)0x7fff001feda3 = t389;
    *(uint8_t*)0x7fff001feda2 = t390;
    *(uint8_t*)0x7fff001feda1 = t391;
    *(uint64_t*)0x7fff001feda0 = v3040;

    // 0x142638c7e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x142638c90: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v3068;

    // 0x142638ca2: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t399;
    *(uint8_t*)0x7fff001fec96 = t400;
    *(uint8_t*)0x7fff001fec95 = t401;
    *(uint8_t*)0x7fff001fec94 = t402;
    *(uint8_t*)0x7fff001fec93 = t403;
    *(uint8_t*)0x7fff001fec92 = t404;
    *(uint8_t*)0x7fff001fec91 = t405;
    *(uint64_t*)0x7fff001fec90 = v3083;

    // 0x142638cb0: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3096;

    // 0x142638cbe: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3109;

    // 0x142638ccc: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = t406;
    *(uint8_t*)0x7fff001fec6e = t407;
    *(uint8_t*)0x7fff001fec6d = t408;
    *(uint8_t*)0x7fff001fec6c = t409;
    *(uint8_t*)0x7fff001fec6b = t410;
    *(uint8_t*)0x7fff001fec6a = t411;
    *(uint8_t*)0x7fff001fec69 = t412;
    *(uint64_t*)0x7fff001fec68 = v3122;

    // 0x142638cdd: mov qword ptr [r9 + rax], r8
    *(uint8_t*)0x7fff001fec57 = t413;
    *(uint8_t*)0x7fff001fec56 = t414;
    *(uint8_t*)0x7fff001fec55 = t415;
    *(uint8_t*)0x7fff001fec54 = t416;
    *(uint8_t*)0x7fff001fec53 = t417;
    *(uint8_t*)0x7fff001fec52 = t418;
    *(uint8_t*)0x7fff001fec51 = t419;
    *(uint64_t*)0x7fff001fec50 = v3081;

    // 0x142638d15: mov qword ptr [r8 + rax], rbx
    *(uint64_t*)0x7fff001fec50 = v3053;

    // 0x142638d50: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0xfa;
    *(uint8_t*)0x7fff001feca6 = 0x27;
    *(uint8_t*)0x7fff001feca5 = 0xda;
    *(uint8_t*)0x7fff001feca4 = 0x65;
    *(uint8_t*)0x7fff001feca3 = 0x66;
    *(uint8_t*)0x7fff001feca2 = 0x4b;
    *(uint8_t*)0x7fff001feca1 = 0xa8;
    *(uint64_t*)0x7fff001feca0 = v3261;

    // 0x142638d67: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0xdb;
    *(uint8_t*)0x7fff001fec7e = 0x52;
    *(uint8_t*)0x7fff001fec7d = 0x51;
    *(uint8_t*)0x7fff001fec7c = 0xf9;
    *(uint8_t*)0x7fff001fec7b = 0xe8;
    *(uint8_t*)0x7fff001fec7a = 0x41;
    *(uint8_t*)0x7fff001fec79 = 0x95;
    *(uint64_t*)0x7fff001fec78 = v3288;

    // 0x142638d72: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3307;

    // 0x142638d91: movdqu xmmword ptr [r8 + r9], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0xdb5251f9e8419502;

    // 0x142638dda: mov dword ptr [r9 + r8], ebx
    *(uint32_t*)0x7fff001fec50 = 0xf83f64fa;

    // 0x142638e0b: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x5206d69d40b38b6c;

    // 0x142638e23: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t420;
    *(uint8_t*)0x7fff001fecb6 = t421;
    *(uint8_t*)0x7fff001fecb5 = t422;
    *(uint8_t*)0x7fff001fecb4 = t423;
    *(uint8_t*)0x7fff001fecb3 = t424;
    *(uint8_t*)0x7fff001fecb2 = t425;
    *(uint8_t*)0x7fff001fecb1 = t426;
    *(uint64_t*)0x7fff001fecb0 = v3482;

    // 0x142638e53: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t427;
    *(uint8_t*)0x7fff001fecbe = t428;
    *(uint8_t*)0x7fff001fecbd = t429;
    *(uint8_t*)0x7fff001fecbc = t430;
    *(uint8_t*)0x7fff001fecbb = t431;
    *(uint8_t*)0x7fff001fecba = t432;
    *(uint8_t*)0x7fff001fecb9 = t433;
    *(uint64_t*)0x7fff001fecb8 = v2820;

    // 0x142638e7e: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xd8;
    *(uint8_t*)0x7fff001fecd6 = 0x93;
    *(uint8_t*)0x7fff001fecd5 = 0x22;
    *(uint8_t*)0x7fff001fecd4 = 0x6c;
    *(uint8_t*)0x7fff001fecd3 = 0x44;
    *(uint8_t*)0x7fff001fecd2 = 0x7e;
    *(uint8_t*)0x7fff001fecd1 = 0xb3;
    *(uint64_t*)0x7fff001fecd0 = v3592;

    // 0x142638eb9: mov qword ptr [rsi + r8], rdi
    *(uint8_t*)0x7fff001fec57 = 0x1c;
    *(uint8_t*)0x7fff001fec56 = 0xed;
    *(uint8_t*)0x7fff001fec55 = 0xae;
    *(uint8_t*)0x7fff001fec54 = 0x7;
    *(uint8_t*)0x7fff001fec53 = 0x27;
    *(uint8_t*)0x7fff001fec52 = 0xef;
    *(uint8_t*)0x7fff001fec51 = 0xf5;
    *(uint64_t*)0x7fff001fec50 = v3658;

    // 0x142638ecd: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3038;

    // 0x142638eff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1c;
    *(uint8_t*)0x7fff001fedbe = 0xed;
    *(uint8_t*)0x7fff001fedbd = 0xae;
    *(uint8_t*)0x7fff001fedbc = 0x7;
    *(uint8_t*)0x7fff001fedbb = 0x27;
    *(uint8_t*)0x7fff001fedba = 0xef;
    *(uint8_t*)0x7fff001fedb9 = 0xf5;
    *(uint64_t*)0x7fff001fedb8 = v3748;

    // 0x142638f25: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x1c;
    *(uint8_t*)0x7fff001fecae = 0xed;
    *(uint8_t*)0x7fff001fecad = 0xae;
    *(uint8_t*)0x7fff001fecac = 0x7;
    *(uint8_t*)0x7fff001fecab = 0x27;
    *(uint8_t*)0x7fff001fecaa = 0xef;
    *(uint8_t*)0x7fff001feca9 = 0xf5;
    *(uint64_t*)0x7fff001feca8 = v3803;

    // 0x142638f9b: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3915;

    // 0x142638fa5: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v3827;

    // 0x142638fc6: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2882;

    // 0x142638fe3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3478;

    // 0x142638ff1: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xb2;
    *(uint8_t*)0x7fff001fecce = 0x58;
    *(uint8_t*)0x7fff001feccd = 0xfe;
    *(uint8_t*)0x7fff001feccc = 0x7e;
    *(uint8_t*)0x7fff001feccb = 0xa2;
    *(uint8_t*)0x7fff001fecca = 0x6b;
    *(uint8_t*)0x7fff001fecc9 = 0xca;
    *(uint64_t*)0x7fff001fecc8 = v4034;

    // 0x142639074: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x2;
    *(uint8_t*)0x7fff001fecd9 = 0x55;
    *(uint64_t*)0x7fff001fecd8 = v4191;

    // 0x1426391bb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd88f2c91b82bd147;

    // 0x1426391f2: mov ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x1426391fa: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4663;

    // 0x142639228: mov ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x142639238: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x4a;
    *(uint8_t*)0x7fff001fedfe = 0x3f;
    *(uint8_t*)0x7fff001fedfd = 0x1;
    *(uint8_t*)0x7fff001fedfc = 0xb9;
    *(uint8_t*)0x7fff001fedfb = 0x75;
    *(uint8_t*)0x7fff001fedfa = 0x61;
    *(uint8_t*)0x7fff001fedf9 = 0xdf;
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x142639242: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xe2;

    // 0x14263924b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4778;

    // 0x14263926d: cmp r10, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x142639274: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t437;
    *(uint8_t*)0x7fff001fee2c = t437;

    // 0x14263929b: mov ecx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1426392b6: cmp r11, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x1426392bf: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4913;

    // 0x1426392e9: mov ecx, edx
    *(bytes<0>*)<sym> = t440;

    // 0x14263930a: cmp r11, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x142639310: mov r15d, edx
    *(bytes<0>*)<sym> = t442;

    // 0x142639313: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t443;
    *(uint32_t*)0x7fff001fed78 = t442;

    // 0x142639339: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x142639362: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5123;

    // 0x1426393a5: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1426393d3: mov ecx, edx
    *(bytes<0>*)<sym> = t446;

    // 0x142639406: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5315;

    // 0x142639421: cmp r11, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x142639427: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t448;
    *(uint8_t*)0x7fff001fee2e = t448;

    // 0x14263944d: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x142639468: cmp r11, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x142639471: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5437;

    // 0x14263949b: mov ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x1426394bc: cmp r11, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x1426394c2: mov r12d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x1426394c5: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t454;
    *(uint32_t*)0x7fff001fed7c = t453;

    // 0x1426394ee: mov ecx, edx
    *(bytes<0>*)<sym> = t455;

    // 0x1426394fd: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v5614;

    // 0x14263950a: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5313;

    // 0x142639511: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5332;

    // 0x142639590: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5813;

    // 0x1426395bf: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5866;

    // 0x1426395d9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeecb6a8b996ed94e;

    // 0x1426395e2: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5907;

    // 0x142639628: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd0e4ef5d7c411ca2;

    // 0x14263962f: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14263967a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcd8aaa152d25b75;

    // 0x142639682: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1426396ee: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6238;

    // 0x1426396f9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x42;
    *(uint8_t*)0x7fff001fed6e = 0xea;
    *(uint8_t*)0x7fff001fed6d = 0x10;
    *(uint8_t*)0x7fff001fed6c = 0x5b;
    *(uint8_t*)0x7fff001fed6b = 0x77;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v6260;

    // 0x14263971d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6306;

    // 0x14263973a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6341;

    // 0x142639754: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6376;

    // 0x142639798: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426397a2: mov dword ptr [rbp - 0xa8], r15d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1426397af: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426397b8: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1426397ea: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x142639801: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263980b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639814: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x142639824: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263982d: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142639874: cmp qword ptr [rbp - 0x10], r11
    *(bytes<0>*)<sym> = v6341;

    // 0x14263987b: cmp r9, r11
    *(bytes<0>*)<sym> = v6394;

    // 0x142639882: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142639891: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6871;

    // 0x1426398ab: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6915;

    // 0x1426398b4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426398bf: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1426398d0: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426398de: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1426398eb: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14263990d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7074;

    // 0x142639915: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x3;
    *(uint8_t*)0x7fff001fed9d = 0x27;
    *(uint8_t*)0x7fff001fed9c = 0xbe;
    *(uint32_t*)0x7fff001fed9c = 0x327be;

    // 0x14263991b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x142639920: cmp edx, 0x1cd842
    *(bytes<0>*)<sym> = 0xffe327bf;

    // 0x142639941: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x2;
    *(uint8_t*)0x7fff001fed24 = 0xb3;
    *(uint8_t*)0x7fff001fed23 = 0x86;
    *(uint8_t*)0x7fff001fed22 = 0xca;
    *(uint8_t*)0x7fff001fed21 = 0xe5;
    *(uint64_t*)0x7fff001fed20 = v7154;

    // 0x1426399d4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7345;

    // 0x1426399ed: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7385;

    // 0x1426399f8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x2;
    *(uint8_t*)0x7fff001fed1c = 0xb3;
    *(uint8_t*)0x7fff001fed1b = 0x86;
    *(uint8_t*)0x7fff001fed1a = 0xca;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v7407;

    // 0x142639a06: mov eax, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x142639a0e: and eax, edx
    *(bytes<0>*)<sym> = t464;

    // 0x142639a10: mov ecx, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x142639a13: and ecx, 0x3d5c7
    *(bytes<0>*)<sym> = t465;

    // 0x142639a19: add ecx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x142639a1b: lea esi, [r10 + 0x13d5c7]
    *(bytes<0>*)<sym> = t467;

    // 0x142639a22: and esi, edx
    *(bytes<0>*)<sym> = t468;

    // 0x142639a24: neg ecx
    *(bytes<0>*)<sym> = t469;

    // 0x142639a26: add ecx, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x142639a29: add ecx, 0x13d5c7
    *(bytes<0>*)<sym> = t471;

    // 0x142639a2f: and ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x142639a38: mov r8d, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x142639a3b: and r8d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x142639a45: and r14d, 0x106fdb
    *(bytes<0>*)<sym> = t475;

    // 0x142639a4e: cmp ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x142639a53: cmp esi, eax
    *(bytes<0>*)<sym> = t477;

    // 0x142639a55: adc r13d, 0x1837ed
    *(bytes<0>*)<sym> = t478;

    // 0x142639a5f: sub eax, r14d
    *(bytes<0>*)<sym> = t479;

    // 0x142639a62: sub eax, edx
    *(bytes<0>*)<sym> = t480;

    // 0x142639a73: and r9d, eax
    *(bytes<0>*)<sym> = t481;

    // 0x142639a7d: mov ebx, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x142639a80: and ebx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x142639a89: and esi, 0xf9445
    *(bytes<0>*)<sym> = t484;

    // 0x142639a8f: and r13d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x142639a94: cmp r9d, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x142639a9b: add r14d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x142639a9e: neg r14d
    *(bytes<0>*)<sym> = t488;

    // 0x142639aa3: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t489;

    // 0x142639aad: mov r14d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x142639ab0: and r14d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x142639ab3: or r14d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x142639ab6: cmp r13d, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x142639ab9: adc r15d, 0x7ca22
    *(bytes<0>*)<sym> = t494;

    // 0x142639ad0: sub r8d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x142639ad3: sub r8d, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x142639ae6: and r9d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x142639af0: xor r8d, r11d
    *(bytes<0>*)<sym> = t498;

    // 0x142639af3: and r15d, r13d
    *(bytes<0>*)<sym> = t499;

    // 0x142639af6: cmp ebx, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x142639aff: cmp r9d, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x142639b0b: add r14d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x142639b0e: neg r14d
    *(bytes<0>*)<sym> = t503;

    // 0x142639b11: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t504;

    // 0x142639b23: movzx eax, al
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x142639b63: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8002;

    // 0x142639b78: mov eax, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x142639b7b: and eax, r12d
    *(bytes<0>*)<sym> = t507;

    // 0x142639b7e: mov edx, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x142639b81: and edx, 0x24414c
    *(bytes<0>*)<sym> = t508;

    // 0x142639b87: add edx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x142639b89: lea r8d, [r10 + 0x124414c]
    *(bytes<0>*)<sym> = t510;

    // 0x142639b90: and r8d, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x142639b93: neg edx
    *(bytes<0>*)<sym> = t512;

    // 0x142639b95: lea r13d, [r10 + rdx]
    *(bytes<0>*)<sym> = t513;

    // 0x142639b99: add r13d, 0x124414c
    *(bytes<0>*)<sym> = t514;

    // 0x142639ba0: and r13d, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x142639baa: mov r15d, edx
    *(bytes<0>*)<sym> = t516;

    // 0x142639bad: and r15d, r12d
    *(bytes<0>*)<sym> = t517;

    // 0x142639bb7: and ebx, 0x18e8bdf
    *(bytes<0>*)<sym> = t518;

    // 0x142639bc0: cmp r13d, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x142639bc7: cmp r8d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x142639bca: adc edx, 0x1c745ef
    *(bytes<0>*)<sym> = t521;

    // 0x142639bd3: sub r8d, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x142639bd6: sub r8d, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x142639be3: and esi, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x142639bf1: and r10d, 0x1cd
    *(bytes<0>*)<sym> = t525;

    // 0x142639bf8: and edx, r12d
    *(bytes<0>*)<sym> = t526;

    // 0x142639bfb: add ebx, r14d
    *(bytes<0>*)<sym> = t527;

    // 0x142639bfe: neg ebx
    *(bytes<0>*)<sym> = t528;

    // 0x142639c02: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t529;

    // 0x142639c0b: and eax, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x142639c10: cmp esi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x142639c15: or ebx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x142639c17: add ebx, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x142639c1a: cmp edx, r15d
    *(bytes<0>*)<sym> = t534;

    // 0x142639c22: sub r8d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x142639c25: add r8d, 0xe6
    *(bytes<0>*)<sym> = t536;

    // 0x142639cb3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v8498;

    // 0x142639d02: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639d1c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639d47: cmp dword ptr [rbp - 0x94], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639d6d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x23;
    *(uint8_t*)0x7fff001fee21 = 0x27;
    *(uint64_t*)0x7fff001fee20 = v8744;

    // 0x142639d8f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8795;

    // 0x142639dbb: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xffeff595;

    // 0x142639dc4: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x142639de1: mov qword ptr [rax + rsi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x55;
    *(uint64_t*)0x7fff001ff008 = v8888;

    // 0x142639e07: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xd70394;

    // 0x142639e11: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0xd70394;

    // 0x142639e24: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xff000000;

    // 0x142639e35: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x42;
    *(uint8_t*)0x7fff001fee46 = 0xea;
    *(uint8_t*)0x7fff001fee45 = 0x10;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0x77;
    *(uint8_t*)0x7fff001fee42 = 0x54;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v9028;

    // 0x142639e40: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x2;
    *(uint8_t*)0x7fff001fee4c = 0xb3;
    *(uint8_t*)0x7fff001fee4b = 0x86;
    *(uint8_t*)0x7fff001fee4a = 0xca;
    *(uint8_t*)0x7fff001fee49 = 0xe5;
    *(uint64_t*)0x7fff001fee48 = v9041;

    // 0x142639e45: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v8419;

    // 0x142639e4a: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8462;

    // 0x142639e4f: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t544;
    *(uint8_t*)0x7fff001fee96 = t545;
    *(uint8_t*)0x7fff001fee95 = t546;
    *(uint8_t*)0x7fff001fee94 = t547;
    *(uint8_t*)0x7fff001fee93 = t548;
    *(uint8_t*)0x7fff001fee92 = t549;
    *(uint8_t*)0x7fff001fee91 = t550;
    *(uint64_t*)0x7fff001fee90 = v8556;

    // 0x142639e5f: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9089;

    // 0x142639e6d: test ecx, 0x1800001
    *(bytes<0>*)<sym> = 0x1000000;

    // 0x142639eb3: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x23;
    *(uint8_t*)0x7fff001fef29 = 0x27;
    *(uint64_t*)0x7fff001fef28 = v9215;

    // 0x142639f40: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t551;
    *(uint8_t*)0x7fff001fef36 = t552;
    *(uint8_t*)0x7fff001fef35 = t553;
    *(uint8_t*)0x7fff001fef34 = t554;
    *(uint8_t*)0x7fff001fef33 = t555;
    *(uint8_t*)0x7fff001fef32 = t556;
    *(uint8_t*)0x7fff001fef31 = t557;
    *(uint64_t*)0x7fff001fef30 = v9346;

    // 0x142639f56: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t558;
    *(uint8_t*)0x7fff001fef66 = t559;
    *(uint8_t*)0x7fff001fef65 = t560;
    *(uint8_t*)0x7fff001fef64 = t561;
    *(uint8_t*)0x7fff001fef63 = t562;
    *(uint8_t*)0x7fff001fef62 = t563;
    *(uint8_t*)0x7fff001fef61 = t564;
    *(uint64_t*)0x7fff001fef60 = v9371;

    // 0x142639fa1: mov qword ptr [r12 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t565;
    *(uint8_t*)0x7fff001fef9e = t566;
    *(uint8_t*)0x7fff001fef9d = t567;
    *(uint8_t*)0x7fff001fef9c = t568;
    *(uint8_t*)0x7fff001fef9b = t569;
    *(uint8_t*)0x7fff001fef9a = t570;
    *(uint8_t*)0x7fff001fef99 = t571;
    *(uint64_t*)0x7fff001fef98 = v9404;

    // 0x142639fc9: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t442;

    // 0x142639fe5: mov ebx, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t453;

    // 0x14263a042: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9643;

    // 0x14263a04a: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9651;

    // 0x14263a0d7: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v9814;

    // 0x14263a112: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9861;

    // 0x14263a124: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9880;

    // 0x14263a139: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9895;

    // 0x1403aabe3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403aabe8;

    // 0x1403aabf0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403aabf4;

    // 0x140025536: push r14
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v10150;

    // 0x140025538: push rsi
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefea = t591;
    *(uint8_t*)0x7fff001fefe9 = t592;
    *(uint64_t*)0x7fff001fefe8 = v10158;

    // 0x140025539: push rdi
    *(uint8_t*)0x7fff001fefe7 = t593;
    *(uint8_t*)0x7fff001fefe6 = t594;
    *(uint8_t*)0x7fff001fefe5 = t595;
    *(uint8_t*)0x7fff001fefe4 = t596;
    *(uint8_t*)0x7fff001fefe3 = t597;
    *(uint8_t*)0x7fff001fefe2 = t598;
    *(uint8_t*)0x7fff001fefe1 = t599;
    *(uint64_t*)0x7fff001fefe0 = v10190;

    // 0x14002553a: push rbx
    *(uint8_t*)0x7fff001fefdf = t600;
    *(uint8_t*)0x7fff001fefde = t601;
    *(uint8_t*)0x7fff001fefdd = t602;
    *(uint8_t*)0x7fff001fefdc = t603;
    *(uint8_t*)0x7fff001fefdb = t604;
    *(uint8_t*)0x7fff001fefda = t605;
    *(uint8_t*)0x7fff001fefd9 = t606;
    *(uint64_t*)0x7fff001fefd8 = v10188;

    // 0x140025582: mov qword ptr [rsi], r9
    *(uint8_t*)0x7 = 0x8c;
    *(uint8_t*)0x6 = 0x9e;
    *(uint8_t*)0x5 = 0xfa;
    *(uint8_t*)0x4 = 0xb3;
    *(uint8_t*)0x3 = 0x86;
    *(uint8_t*)0x2 = 0xca;
    *(uint8_t*)0x1 = 0xe5;
    *(uint64_t*)0x0 = v10336;

    // 0x1400255bd: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x55;
    *(uint64_t*)0x7fff001fefa8 = 0x1400255bf;

    // 0x22177b3c0d7d53de: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t607;
    *(uint8_t*)0x22177b3c0d7d53de = t607;

    // 0x22177b3c0d7d53e0: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t608;
    *(uint8_t*)0x22177b3c0d7d53de = t608;

    // 0x22177b3c0d7d53e2: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t609;
    *(uint8_t*)0x22177b3c0d7d53de = t609;

    // 0x22177b3c0d7d53e4: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t610;
    *(uint8_t*)0x22177b3c0d7d53de = t610;

    // 0x22177b3c0d7d53e6: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t611;
    *(uint8_t*)0x22177b3c0d7d53de = t611;

    // 0x22177b3c0d7d53e8: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t612;
    *(uint8_t*)0x22177b3c0d7d53de = t612;

    // 0x22177b3c0d7d53ea: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t613;
    *(uint8_t*)0x22177b3c0d7d53de = t613;

    // 0x22177b3c0d7d53ec: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t614;
    *(uint8_t*)0x22177b3c0d7d53de = t614;

    // 0x22177b3c0d7d53ee: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t615;
    *(uint8_t*)0x22177b3c0d7d53de = t615;

    // 0x22177b3c0d7d53f0: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t616;
    *(uint8_t*)0x22177b3c0d7d53de = t616;

    // 0x22177b3c0d7d53f2: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t617;
    *(uint8_t*)0x22177b3c0d7d53de = t617;

    // 0x22177b3c0d7d53f4: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t618;
    *(uint8_t*)0x22177b3c0d7d53de = t618;

    // 0x22177b3c0d7d53f6: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t619;
    *(uint8_t*)0x22177b3c0d7d53de = t619;

    // 0x22177b3c0d7d53f8: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t620;
    *(uint8_t*)0x22177b3c0d7d53de = t620;

    // 0x22177b3c0d7d53fa: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t621;
    *(uint8_t*)0x22177b3c0d7d53de = t621;

    // 0x22177b3c0d7d53fc: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t622;
    *(uint8_t*)0x22177b3c0d7d53de = t622;

    // 0x22177b3c0d7d53fe: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t623;
    *(uint8_t*)0x22177b3c0d7d53de = t623;

    // 0x22177b3c0d7d5400: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t624;
    *(uint8_t*)0x22177b3c0d7d53de = t624;

    // 0x22177b3c0d7d5402: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t625;
    *(uint8_t*)0x22177b3c0d7d53de = t625;

    // 0x22177b3c0d7d5404: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t626;
    *(uint8_t*)0x22177b3c0d7d53de = t626;

    // 0x22177b3c0d7d5406: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t627;
    *(uint8_t*)0x22177b3c0d7d53de = t627;

    // 0x22177b3c0d7d5408: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t628;
    *(uint8_t*)0x22177b3c0d7d53de = t628;

    // 0x22177b3c0d7d540a: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t629;
    *(uint8_t*)0x22177b3c0d7d53de = t629;

    // 0x22177b3c0d7d540c: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t630;
    *(uint8_t*)0x22177b3c0d7d53de = t630;

    // 0x22177b3c0d7d540e: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t631;
    *(uint8_t*)0x22177b3c0d7d53de = t631;

    // 0x22177b3c0d7d5410: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t632;
    *(uint8_t*)0x22177b3c0d7d53de = t632;

    // 0x22177b3c0d7d5412: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t633;
    *(uint8_t*)0x22177b3c0d7d53de = t633;

    // 0x22177b3c0d7d5414: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t634;
    *(uint8_t*)0x22177b3c0d7d53de = t634;

    // 0x22177b3c0d7d5416: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t635;
    *(uint8_t*)0x22177b3c0d7d53de = t635;

    // 0x22177b3c0d7d5418: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t636;
    *(uint8_t*)0x22177b3c0d7d53de = t636;

    // 0x22177b3c0d7d541a: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t637;
    *(uint8_t*)0x22177b3c0d7d53de = t637;

    // 0x22177b3c0d7d541c: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t638;
    *(uint8_t*)0x22177b3c0d7d53de = t638;

    // 0x22177b3c0d7d541e: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t639;
    *(uint8_t*)0x22177b3c0d7d53de = t639;

    // 0x22177b3c0d7d5420: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t640;
    *(uint8_t*)0x22177b3c0d7d53de = t640;

    // 0x22177b3c0d7d5422: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t641;
    *(uint8_t*)0x22177b3c0d7d53de = t641;

    // 0x22177b3c0d7d5424: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t642;
    *(uint8_t*)0x22177b3c0d7d53de = t642;

    // 0x22177b3c0d7d5426: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t643;
    *(uint8_t*)0x22177b3c0d7d53de = t643;

    // 0x22177b3c0d7d5428: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t644;
    *(uint8_t*)0x22177b3c0d7d53de = t644;

    // 0x22177b3c0d7d542a: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t645;
    *(uint8_t*)0x22177b3c0d7d53de = t645;

    // 0x22177b3c0d7d542c: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t646;
    *(uint8_t*)0x22177b3c0d7d53de = t646;

    // 0x22177b3c0d7d542e: add byte ptr [rax], al
    *(uint8_t*)0x22177b3c0d7d53de = t647;
    *(uint8_t*)0x22177b3c0d7d53de = t647;
```
