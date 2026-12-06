# Devirtualized pseudocode — chain driver_14040e25b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040e25b` |
| seed | `0x46c019b9245bda61` |
| insns_emulated | `3959` |
| expected_insns | `1276` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb96b3b70878a6826` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1213 |
| raw mem_writes | 6645 |
| stmts after lifting | 2786 |
| constant-only writes before fold | 1512 |
| constant-only writes after fold  | 1512 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 855 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0xb96b3b70878a5402
   rcx = 0x5a9ca08d4d9729ba
   rdx = 0x0
   r12 = 0x5e9662adb4cc76bb
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xb96b3b70878a6828
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2801)
    t3 = (v2809 >> 0x1e)
    t4 = concat(0x0, ((v2840 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2848)
    t6 = (v2857 << 0x1e)
    t7 = (v2802 | v2859)
    t8 = (v2873 >> 0x3c)
    t9 = concat(extract<63:8>(v2849), ((v2887 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2840 == 1) ? 0x1 : 0x0) & ((v2887 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2840 == 1) ? 0x1 : 0x0) & ((v2887 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2875)))
   t12 = zext<?>(v2907)
   t13 = (v2908 << 0x3c)
   t14 = (v2866 & v2917)
   t15 = (v2919 | v2910)
   t16 = concat(extract<63:8>(v2403), 0x1)
   t17 = (v3016 ^ v3014)
   t18 = (v3018 * v3014)
   t19 = (v3029 >> 0x3c)
   t20 = (v3038 >> 0x20)
   t21 = (v3040 >> (zext<64>(extract<7:0>(v3031)) & 0x3f))
   t22 = (v3056 ^ v3054)
   t23 = (v3058 * v3054)
   t24 = (v3069 >> 0x3c)
   t25 = (v3078 >> 0x20)
   t26 = (v3080 >> (zext<64>(extract<7:0>(v3071)) & 0x3f))
   t27 = (v3047 ^ v3025)
   t28 = (v3094 * v3014)
   t29 = (v3087 ^ v3065)
   t30 = (v3105 * v3054)
   t31 = (v3101 ^ v3112)
   t32 = (v3123 ^ v3116)
   t33 = (v3145 ^ v3132)
   t34 = (v3147 * v3132)
   t35 = (v3158 >> 0x3c)
   t36 = (v3167 >> 0x20)
   t37 = (v3169 >> (zext<64>(extract<7:0>(v3160)) & 0x3f))
   t38 = (v3176 ^ v3154)
   t39 = (v3183 * v3132)
   t40 = (v3190 ^ v3112)
   t41 = (v3212 ^ v3194)
   t42 = (v3000 ^ v3221)
   t43 = (v3223 * v3221)
   t44 = (v3234 >> 0x3c)
   t45 = (v3243 >> 0x20)
   t46 = (v3245 >> (zext<64>(extract<7:0>(v3236)) & 0x3f))
   t47 = (v3214 | v3125)
   t48 = (v3252 ^ v3230)
   t49 = (v3266 * v3221)
   t50 = (v3273 ^ v3112)
   t51 = (v3284 ^ v3277)
   t52 = (v3302 - v2926)
   t53 = (v3286 | v3259)
   t54 = concat(0x0, ((v3353 == 1) ? 0x1 : 0x0))
   t55 = (v3526 - v3340)
   t56 = (v3650 + v3632)
   t57 = (v3678 + v3670)
   t58 = (v4207 - v4205)
   t59 = (v4217 - v4198)
   t60 = (v4229 + v4221)
   t61 = (v4198 + v4205)
   t62 = (v4245 + v4241)
   t63 = (v4390 - v4205)
   t64 = (v4380 + v4219)
   t65 = (v4619 - v4615)
   t66 = (v4371 + v4205)
   t67 = (v4639 + v4615)
   t68 = (v4647 + v4635)
   t69 = (v4678 ^ v4674)
   t70 = (v4680 * v4674)
   t71 = (v4691 >> 0x3c)
   t72 = (v4700 >> 0x20)
   t73 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t74 = (v4718 ^ v4716)
   t75 = (v4722 * v4716)
   t76 = (v4733 >> 0x3c)
   t77 = (v4742 >> 0x20)
   t78 = (v4744 >> (zext<64>(extract<7:0>(v4735)) & 0x3f))
   t79 = (v4709 ^ v4687)
   t80 = (v4758 * v4674)
   t81 = (v4751 ^ v4729)
   t82 = (v4769 * v4716)
   t83 = (v4782 ^ v4780)
   t84 = (v4784 * v4780)
   t85 = (v4795 >> 0x3c)
   t86 = (v4804 >> 0x20)
   t87 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t88 = (v4813 ^ v4791)
   t89 = (v4820 * v4780)
   t90 = (v4827 ^ v4765)
   t91 = (v4840 ^ v4838)
   t92 = (v4842 * v4838)
   t93 = (v4853 >> 0x3c)
   t94 = (v4862 >> 0x20)
   t95 = (v4864 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
   t96 = (v4878 ^ v4831)
   t97 = (v4871 ^ v4849)
   t98 = (v4887 * v4838)
   t99 = (v4894 ^ v4765)
  t100 = (v4905 ^ v4898)
  t101 = (v4776 ^ v4765)
  t102 = (v4932 + v4914)
  t103 = (v4907 | v4880)
  t104 = concat(0x0, ((v4954 == 1) ? 0x1 : 0x0))
  t105 = (v4960 ^ v4958)
  t106 = (v4962 * v4958)
  t107 = (v4973 >> 0x3c)
  t108 = (v4982 >> 0x20)
  t109 = (v4984 >> (zext<64>(extract<7:0>(v4975)) & 0x3f))
  t110 = (v4991 ^ v4969)
  t111 = (v4998 * v4958)
  t112 = (v5005 ^ v4765)
  t113 = concat(0x0, ((v5024 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5030)
  t115 = (v5055 ^ v5051)
  t116 = (v5057 * v5051)
  t117 = (v5068 >> 0x3c)
  t118 = (v5077 >> 0x20)
  t119 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
  t120 = (v5095 ^ v5093)
  t121 = (v5099 * v5093)
  t122 = (v5110 >> 0x3c)
  t123 = (v5119 >> 0x20)
  t124 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
  t125 = (v5086 ^ v5064)
  t126 = (v5135 * v5051)
  t127 = (v5128 ^ v5106)
  t128 = (v5146 * v5093)
  t129 = (v5142 ^ v5153)
  t130 = (v5164 ^ v5157)
  t131 = (v5175 ^ v5173)
  t132 = (v5177 * v5173)
  t133 = (v5188 >> 0x3c)
  t134 = (v5197 >> 0x20)
  t135 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
  t136 = (v5206 ^ v5184)
  t137 = (v5213 * v5173)
  t138 = (v5220 ^ v5153)
  t139 = (v5231 ^ v5224)
  t140 = (v5242 ^ v5240)
  t141 = (v5246 * v5240)
  t142 = (v5257 >> 0x3c)
  t143 = (v5266 >> 0x20)
  t144 = (v5268 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
  t145 = (v5233 | v5166)
  t146 = (v5275 ^ v5253)
  t147 = (v5289 * v5240)
  t148 = (v5296 ^ v5153)
  t149 = (v5307 ^ v5300)
  t150 = (v4934 * v5038)
  t151 = (v5344 - v5316)
  t152 = (v5309 | v5282)
  t153 = concat(0x0, ((v5363 == 1) ? 0x1 : 0x0))
  t154 = (v5391 ^ v5389)
  t155 = (v5393 * v5389)
  t156 = (v5404 >> 0x3c)
  t157 = (v5413 >> 0x20)
  t158 = (v5415 >> (zext<64>(extract<7:0>(v5406)) & 0x3f))
  t159 = (v5422 ^ v5400)
  t160 = (v5429 * v5389)
  t161 = (v5436 ^ v5153)
  t162 = (v5466 - v5458)
  t163 = (v5476 + v5468)
  t164 = (v5774 - v5532)
  t165 = (v5904 - v5532)
  t166 = (v5922 + v5914)
  t167 = (v5955 - v5947)
  t168 = (v5969 ^ v5965)
  t169 = (v5971 * v5965)
  t170 = (v5982 >> 0x3c)
  t171 = (v5991 >> 0x20)
  t172 = (v5993 >> (zext<64>(extract<7:0>(v5984)) & 0x3f))
  t173 = (v6000 ^ v5978)
  t174 = (v6007 * v5965)
  t175 = (v6014 ^ v3112)
  t176 = (v6018 - v5532)
  t177 = (v6076 + v6068)
  t178 = (v5532 + v3446)
  t179 = (v6118 + v6110)
  t180 = (v6202 * v6204)
  t181 = (v6204 - v6210)
  t182 = (v6206 - v6210)
  t183 = zext<?>(v6318)
  t184 = zext<?>(v6321)
  t185 = (v6329 - v6322)
  t186 = (v6363 - v6322)
  t187 = zext<?>(v6419)
  t188 = zext<?>(v6422)
  t189 = zext<?>(v6430)
  t190 = zext<?>(v6439)
  t191 = zext<?>(v6444)
  t192 = zext<?>(v6452)
  t193 = zext<?>(v6461)
  t194 = zext<?>(v6470)
  t195 = zext<?>(v6479)
  t196 = (v6487 >> 0x1d)
  t197 = (v6496 >> 0x1c)
  t198 = zext<?>(v6505)
  t199 = concat(0x0, ((v6522 == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, (((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6547)
  t202 = zext<?>(v6558)
  t203 = zext<?>(v6563)
  t204 = zext<?>(v6571)
  t205 = zext<?>(v6580)
  t206 = zext<?>(v6589)
  t207 = (v6581 << 0x1d)
  t208 = (v6480 | v6597)
  t209 = (v6611 >> 0x3a)
  t210 = (v6417 >> 0x39)
  t211 = concat(extract<63:8>(v6620), (extract<7:0>(v6620) & 0x2e))
  t212 = concat(extract<63:8>(v6445), ((v6639 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((v6522 == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0)))
  t214 = concat(extract<63:8>(v6548), ((v6652 == 1) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v6548), (((v6652 == 1) ? 0x1 : 0x0) | (((v6522 == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0))))
  t216 = concat(extract<63:8>(v6445), (((~(v6669) & ~(v6673)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6683)
  t218 = zext<?>(v6691)
  t219 = concat(extract<63:8>(v6692), ((v6705 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, ((((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0) & ((v6705 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, (((((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0) & ((v6705 == 1) ? 0x1 : 0x0)) | (((~(v6669) & ~(v6673)) == 1) ? 0x1 : 0x0)))
  t222 = concat(0x0, ((((((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0) & ((v6705 == 1) ? 0x1 : 0x0)) | (((~(v6669) & ~(v6673)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6620) & 0x2e)))
  t223 = concat(extract<63:8>(v6548), ((((v6652 == 1) ? 0x1 : 0x0) | (((v6522 == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6613)))
  t224 = concat(extract<63:8>(v6548), (((((v6652 == 1) ? 0x1 : 0x0) | (((v6522 == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6613)) - ((((((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0) & ((v6705 == 1) ? 0x1 : 0x0)) | (((~(v6669) & ~(v6673)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6620) & 0x2e))))
  t225 = (v6746 & v6604)
  t226 = concat(extract<63:8>(v6548), ((((((v6652 == 1) ? 0x1 : 0x0) | (((v6522 == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6613)) - ((((((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0) & ((v6705 == 1) ? 0x1 : 0x0)) | (((~(v6669) & ~(v6673)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6620) & 0x2e))) + 0x17))
  t227 = zext<?>(v6764)
  t228 = (v6765 << 0x3a)
  t229 = (v6748 | v6767)
  t230 = (v6801 * v6803)
  t231 = (v6809 * v6803)
  t232 = (v6803 - v6774)
  t233 = (v6805 - v6829)
  t234 = (v6811 - v6829)
  t235 = (v8481 + v3526)
  t236 = (v8533 >> 0xf)
  t237 = (v8544 * v8537)
  t238 = (v8535 - v8496)
  t239 = (v8552 + v8560)
  t240 = (v8546 - v8550)
  t241 = (v8596 + v8588)
  t242 = (v8606 - v8586)
  t243 = (v8608 + v8560)
  t244 = (v8650 + v8652)
  t245 = (v8509 - v8654)
  t246 = (v8681 + v8673)
  t247 = (v8695 * v8697)
  t248 = (v8703 + v8699)
  t249 = (v8717 * v8637)
  t250 = (v8500 - v8616)
  t251 = (v8728 - v8724)
  t252 = (v8744 + v8736)
  t253 = (v8785 - v8766)
  t254 = (v8807 + v8799)
  t255 = (v8910 + v8586)
  t256 = (v8986 - v8724)
  t257 = (v8724 + v8912)
  t258 = (v9055 - v9047)
  t259 = (v9065 + v9057)
  t260 = (v9089 - v9087)
  t261 = (v9123 + v9115)
  t262 = (v9158 + v5440)
  t263 = (v9213 * v5031)
  t264 = (v9227 + v9219)
  t265 = (v9249 + v9241)
  t266 = (v9271 + v9263)
  t267 = (v9215 + v9172)
  t268 = (v9333 + v9325)
  t269 = (v9335 + v6134)
  t270 = (v9567 * v9565)
  t271 = (v9573 >> 0x20)
  t272 = (v9582 >> 0x3c)
  t273 = (v9575 >> (zext<64>(extract<7:0>(v9584)) & 0x3f))
  t274 = (v9591 ^ v9569)
  t275 = (v9600 * v9565)
  t276 = (v9607 ^ v9407)
  t277 = (v9633 * v9611)
  t278 = (v9639 ^ v9635)
  t279 = (v9641 * v9563)
  t280 = (v9652 * v9611)
  t281 = (v9658 ^ v9407)
  t282 = (v9660 ^ v9654)
  t283 = (v9598 * v9611)
  t284 = (v9678 - v9674)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<31:0>((0x10 + v2792))
  t370 = (v2796 & 0x3fffffff)
  t371 = extract<63:56>(v2792)
  t372 = extract<55:48>(v2792)
  t373 = extract<47:40>(v2792)
  t374 = extract<39:32>(v2792)
  t375 = extract<31:24>(v2792)
  t376 = extract<23:16>(v2792)
  t377 = extract<15:8>(v2792)
  t378 = (v2801 - 0x10)
  t379 = (extract<31:0>(v2824) + extract<31:0>(v2846))
  t380 = (v2848 & 0x3fffffff)
  t381 = ((((v2840 == 1) ? 0x1 : 0x0) & ((v2887 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2875))
  t382 = zext<?>(v2906)
  t383 = extract<63:56>(v3000)
  t384 = extract<55:48>(v3000)
  t385 = extract<47:40>(v3000)
  t386 = extract<39:32>(v3000)
  t387 = extract<31:24>(v3000)
  t388 = extract<23:16>(v3000)
  t389 = extract<15:8>(v3000)
  t390 = extract<63:56>(v3112)
  t391 = extract<55:48>(v3112)
  t392 = extract<47:40>(v3112)
  t393 = extract<39:32>(v3112)
  t394 = extract<31:24>(v3112)
  t395 = extract<23:16>(v3112)
  t396 = extract<15:8>(v3112)
  t397 = extract<63:56>(v3431)
  t398 = extract<55:48>(v3431)
  t399 = extract<47:40>(v3431)
  t400 = extract<39:32>(v3431)
  t401 = extract<31:24>(v3431)
  t402 = extract<23:16>(v3431)
  t403 = extract<15:8>(v3431)
  t404 = extract<63:56>(v3459)
  t405 = extract<55:48>(v3459)
  t406 = extract<47:40>(v3459)
  t407 = extract<39:32>(v3459)
  t408 = extract<31:24>(v3459)
  t409 = extract<23:16>(v3459)
  t410 = extract<15:8>(v3459)
  t411 = extract<63:56>(v3472)
  t412 = extract<55:48>(v3472)
  t413 = extract<47:40>(v3472)
  t414 = extract<39:32>(v3472)
  t415 = extract<31:24>(v3472)
  t416 = extract<23:16>(v3472)
  t417 = extract<15:8>(v3472)
  t418 = extract<63:56>(v3485)
  t419 = extract<55:48>(v3485)
  t420 = extract<47:40>(v3485)
  t421 = extract<39:32>(v3485)
  t422 = extract<31:24>(v3485)
  t423 = extract<23:16>(v3485)
  t424 = extract<15:8>(v3485)
  t425 = extract<63:56>(v3511)
  t426 = extract<55:48>(v3511)
  t427 = extract<47:40>(v3511)
  t428 = extract<39:32>(v3511)
  t429 = extract<31:24>(v3511)
  t430 = extract<23:16>(v3511)
  t431 = extract<15:8>(v3511)
  t432 = extract<63:56>(v3526)
  t433 = extract<55:48>(v3526)
  t434 = extract<47:40>(v3526)
  t435 = extract<39:32>(v3526)
  t436 = extract<31:24>(v3526)
  t437 = extract<23:16>(v3526)
  t438 = extract<15:8>(v3526)
  t439 = extract<63:56>(v3552)
  t440 = extract<55:48>(v3552)
  t441 = extract<47:40>(v3552)
  t442 = extract<39:32>(v3552)
  t443 = extract<31:24>(v3552)
  t444 = extract<23:16>(v3552)
  t445 = extract<15:8>(v3552)
  t446 = extract<63:56>(v3565)
  t447 = extract<55:48>(v3565)
  t448 = extract<47:40>(v3565)
  t449 = extract<39:32>(v3565)
  t450 = extract<31:24>(v3565)
  t451 = extract<23:16>(v3565)
  t452 = extract<15:8>(v3565)
  t453 = extract<63:56>(v4655)
  t454 = extract<55:48>(v4655)
  t455 = extract<47:40>(v4655)
  t456 = extract<39:32>(v4655)
  t457 = extract<31:24>(v4655)
  t458 = extract<23:16>(v4655)
  t459 = extract<15:8>(v4655)
  t460 = extract<63:56>(v4914)
  t461 = extract<55:48>(v4914)
  t462 = extract<47:40>(v4914)
  t463 = extract<39:32>(v4914)
  t464 = extract<31:24>(v4914)
  t465 = extract<23:16>(v4914)
  t466 = extract<15:8>(v4914)
  t467 = (v5009 - v5016)
  t468 = (extract<31:0>(v5028) & extract<31:0>(v4956))
  t469 = extract<63:56>(v5031)
  t470 = extract<55:48>(v5031)
  t471 = extract<47:40>(v5031)
  t472 = extract<39:32>(v5031)
  t473 = extract<31:24>(v5030)
  t474 = extract<23:16>(v5030)
  t475 = extract<15:8>(v5030)
  t476 = extract<63:56>(v5440)
  t477 = extract<55:48>(v5440)
  t478 = extract<47:40>(v5440)
  t479 = extract<39:32>(v5440)
  t480 = extract<31:24>(v5440)
  t481 = extract<23:16>(v5440)
  t482 = extract<15:8>(v5440)
  t483 = extract<63:56>(v6134)
  t484 = extract<55:48>(v6134)
  t485 = extract<47:40>(v6134)
  t486 = extract<39:32>(v6134)
  t487 = extract<31:24>(v6134)
  t488 = extract<23:16>(v6134)
  t489 = extract<15:8>(v6134)
  t490 = extract<63:56>(v6280)
  t491 = extract<55:48>(v6280)
  t492 = extract<47:40>(v6280)
  t493 = extract<39:32>(v6280)
  t494 = extract<31:24>(v6280)
  t495 = extract<23:16>(v6280)
  t496 = extract<15:8>(v6280)
  t497 = extract<31:0>(v6316)
  t498 = (v6318 >> 0x1)
  t499 = extract<63:56>(v6377)
  t500 = extract<55:48>(v6377)
  t501 = extract<47:40>(v6377)
  t502 = extract<39:32>(v6377)
  t503 = extract<31:24>(v6321)
  t504 = extract<23:16>(v6321)
  t505 = extract<15:8>(v6321)
  t506 = extract<63:56>(v6396)
  t507 = extract<55:48>(v6396)
  t508 = extract<47:40>(v6396)
  t509 = extract<39:32>(v6396)
  t510 = extract<31:0>(v6417)
  t511 = (v6419 & 0xc0fcc9e)
  t512 = (v6422 + v6422)
  t513 = extract<31:0>((v6415 + v6417))
  t514 = (v6439 & 0x1fffffff)
  t515 = -(v6430)
  t516 = (v6452 + extract<31:0>(v6417))
  t517 = (v6461 + 0xc0fcc9e)
  t518 = (v6470 & 0x1fffffff)
  t519 = (extract<31:0>(v6498) & 0x18856de8)
  t520 = (v6444 - 0xc0fcc9e)
  t521 = (v6479 - v6444)
  t522 = (extract<31:0>(v6489) + extract<31:0>(v6528))
  t523 = extract<31:0>((v6548 + v6556))
  t524 = (v6558 & 0x1fffffff)
  t525 = (v6558 - v6505)
  t526 = (v6571 - extract<31:0>(v6545))
  t527 = (0x1fffffff & v6580)
  t528 = (v6547 & 0x1fffffff)
  t529 = (v6563 - 0xc42b6f4)
  t530 = (v6589 - v6563)
  t531 = (v6505 | extract<31:0>(v6545))
  t532 = -(v6683)
  t533 = (v6691 & 0x1fffffff)
  t534 = ((((((v6652 == 1) ? 0x1 : 0x0) | (((v6522 == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6613)) - ((((((~(v6539) & ~(v6543)) == 1) ? 0x1 : 0x0) & ((v6705 == 1) ? 0x1 : 0x0)) | (((~(v6669) & ~(v6673)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6620) & 0x2e))) + 0x17)
  t535 = zext<?>(v6763)
  t536 = extract<63:56>(v6915)
  t537 = extract<55:48>(v6915)
  t538 = extract<47:40>(v6915)
  t539 = extract<39:32>(v6915)
  t540 = extract<31:24>(v6915)
  t541 = extract<23:16>(v6915)
  t542 = extract<15:8>(v6915)
  t543 = extract<63:56>(v8255)
  t544 = extract<55:48>(v8255)
  t545 = extract<47:40>(v8255)
  t546 = extract<39:32>(v8255)
  t547 = extract<31:24>(v8255)
  t548 = extract<23:16>(v8255)
  t549 = extract<15:8>(v8255)
  t550 = extract<63:56>(v8268)
  t551 = extract<55:48>(v8268)
  t552 = extract<47:40>(v8268)
  t553 = extract<39:32>(v8268)
  t554 = extract<63:56>(v8281)
  t555 = extract<55:48>(v8281)
  t556 = extract<47:40>(v8281)
  t557 = extract<39:32>(v8281)
  t558 = extract<31:24>(v8281)
  t559 = extract<23:16>(v8281)
  t560 = extract<15:8>(v8281)
  t561 = extract<63:56>(v8294)
  t562 = extract<55:48>(v8294)
  t563 = extract<47:40>(v8294)
  t564 = extract<39:32>(v8294)
  t565 = extract<63:56>(v8307)
  t566 = extract<55:48>(v8307)
  t567 = extract<47:40>(v8307)
  t568 = extract<39:32>(v8307)
  t569 = extract<31:24>(v8307)
  t570 = extract<23:16>(v8307)
  t571 = extract<15:8>(v8307)
  t572 = extract<63:56>(v8464)
  t573 = extract<55:48>(v8464)
  t574 = extract<47:40>(v8464)
  t575 = extract<39:32>(v8464)
  t576 = extract<31:24>(v8464)
  t577 = extract<23:16>(v8464)
  t578 = extract<15:8>(v8464)
  t579 = extract<63:56>(v8586)
  t580 = extract<55:48>(v8586)
  t581 = extract<47:40>(v8586)
  t582 = extract<39:32>(v8586)
  t583 = extract<31:24>(v8586)
  t584 = extract<23:16>(v8586)
  t585 = extract<15:8>(v8586)
  t586 = extract<63:56>(v8629)
  t587 = extract<55:48>(v8629)
  t588 = extract<47:40>(v8629)
  t589 = extract<39:32>(v8629)
  t590 = extract<31:24>(v8629)
  t591 = extract<23:16>(v8629)
  t592 = extract<15:8>(v8629)
  t593 = extract<63:56>(v8654)
  t594 = extract<55:48>(v8654)
  t595 = extract<47:40>(v8654)
  t596 = extract<39:32>(v8654)
  t597 = extract<31:24>(v8654)
  t598 = extract<23:16>(v8654)
  t599 = extract<15:8>(v8654)
  t600 = extract<63:56>(v8766)
  t601 = extract<55:48>(v8766)
  t602 = extract<47:40>(v8766)
  t603 = extract<39:32>(v8766)
  t604 = extract<31:24>(v8766)
  t605 = extract<23:16>(v8766)
  t606 = extract<15:8>(v8766)
  t607 = extract<63:56>(v8967)
  t608 = extract<55:48>(v8967)
  t609 = extract<47:40>(v8967)
  t610 = extract<39:32>(v8967)
  t611 = extract<31:24>(v8967)
  t612 = extract<23:16>(v8967)
  t613 = extract<15:8>(v8967)
  t614 = extract<63:56>(v9024)
  t615 = extract<55:48>(v9024)
  t616 = extract<47:40>(v9024)
  t617 = extract<39:32>(v9024)
  t618 = extract<31:24>(v9024)
  t619 = extract<23:16>(v9024)
  t620 = extract<15:8>(v9024)
  t621 = extract<63:56>(v9139)
  t622 = extract<55:48>(v9139)
  t623 = extract<47:40>(v9139)
  t624 = extract<39:32>(v9139)
  t625 = extract<31:24>(v9139)
  t626 = extract<23:16>(v9139)
  t627 = extract<15:8>(v9139)
  t628 = extract<63:56>(v9413)
  t629 = extract<55:48>(v9413)
  t630 = extract<47:40>(v9413)
  t631 = extract<39:32>(v9413)
  t632 = extract<31:24>(v9413)
  t633 = extract<23:16>(v9413)
  t634 = extract<15:8>(v9413)
  t635 = extract<63:56>(v9389)
  t636 = extract<55:48>(v9389)
  t637 = extract<47:40>(v9389)
  t638 = extract<39:32>(v9389)
  t639 = extract<63:56>(v9411)
  t640 = extract<55:48>(v9411)
  t641 = extract<47:40>(v9411)
  t642 = extract<39:32>(v9411)
  t643 = extract<31:24>(v9411)
  t644 = extract<23:16>(v9411)
  t645 = extract<15:8>(v9411)
  t646 = extract<63:56>(v9397)
  t647 = extract<55:48>(v9397)
  t648 = extract<47:40>(v9397)
  t649 = extract<39:32>(v9397)
  t650 = extract<31:24>(v9397)
  t651 = extract<23:16>(v9397)
  t652 = extract<15:8>(v9397)
  t653 = extract<63:56>(v9429)
  t654 = extract<55:48>(v9429)
  t655 = extract<47:40>(v9429)
  t656 = extract<39:32>(v9429)
  t657 = extract<31:24>(v9429)
  t658 = extract<23:16>(v9429)
  t659 = extract<15:8>(v9429)
  t660 = extract<63:56>(v9419)
  t661 = extract<55:48>(v9419)
  t662 = extract<47:40>(v9419)
  t663 = extract<39:32>(v9419)
  t664 = extract<31:24>(v9419)
  t665 = extract<23:16>(v9419)
  t666 = extract<15:8>(v9419)
  t667 = extract<63:56>(v9427)
  t668 = extract<55:48>(v9427)
  t669 = extract<47:40>(v9427)
  t670 = extract<39:32>(v9427)
  t671 = extract<31:24>(v9427)
  t672 = extract<23:16>(v9427)
  t673 = extract<15:8>(v9427)
  t674 = extract<7:0>(v9680)
  t675 = (0x2 * extract<7:0>(v9680))
  t676 = (0x3 * extract<7:0>(v9680))
  t677 = (0x4 * extract<7:0>(v9680))
  t678 = (0x5 * extract<7:0>(v9680))
  t679 = (0x6 * extract<7:0>(v9680))
  t680 = (0x7 * extract<7:0>(v9680))
  t681 = (0x8 * extract<7:0>(v9680))
  t682 = (0x9 * extract<7:0>(v9680))
  t683 = (0xa * extract<7:0>(v9680))
  t684 = (0xb * extract<7:0>(v9680))
  t685 = (0xc * extract<7:0>(v9680))
  t686 = (0xd * extract<7:0>(v9680))
  t687 = (0xe * extract<7:0>(v9680))
  t688 = (0xf * extract<7:0>(v9680))
  t689 = (0x10 * extract<7:0>(v9680))
  t690 = (0x11 * extract<7:0>(v9680))
  t691 = (0x12 * extract<7:0>(v9680))
  t692 = (0x13 * extract<7:0>(v9680))
  t693 = (0x14 * extract<7:0>(v9680))
  t694 = (0x15 * extract<7:0>(v9680))
  t695 = (0x16 * extract<7:0>(v9680))
  t696 = (0x17 * extract<7:0>(v9680))
  t697 = (0x18 * extract<7:0>(v9680))
  t698 = (0x19 * extract<7:0>(v9680))
  t699 = (0x1a * extract<7:0>(v9680))
  t700 = (0x1b * extract<7:0>(v9680))
  t701 = (0x1c * extract<7:0>(v9680))
  t702 = (0x1d * extract<7:0>(v9680))
  t703 = (0x1e * extract<7:0>(v9680))
  t704 = (0x1f * extract<7:0>(v9680))
  t705 = (0x20 * extract<7:0>(v9680))
  t706 = (0x21 * extract<7:0>(v9680))
  t707 = (0x22 * extract<7:0>(v9680))
  t708 = (0x23 * extract<7:0>(v9680))
  t709 = (0x24 * extract<7:0>(v9680))
  t710 = (0x25 * extract<7:0>(v9680))
  t711 = (0x26 * extract<7:0>(v9680))
  t712 = (0x27 * extract<7:0>(v9680))
  t713 = (0x28 * extract<7:0>(v9680))
  t714 = (0x29 * extract<7:0>(v9680))
  t715 = (0x2a * extract<7:0>(v9680))
  t716 = (0x2b * extract<7:0>(v9680))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d55924: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418f9a3d: mov rbp, rsp
    rbp = v2770;

    // 0x1418f9a47: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1418f9a4f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1418f9a57: lea eax, [rdx + 0x10]
    rax = t1;

    // 0x1418f9a5f: and eax, ecx
    rax = t2;

    // 0x1418f9a61: mov rcx, rdx
    rcx = v2792;

    // 0x1418f9a64: mov r8, rdx
    r8 = v2792;

    // 0x1418f9a6b: shr rcx, 0x1e
    rcx = t3;

    // 0x1418f9a74: setb dl
    rdx = t4;

    // 0x1418f9a77: add ecx, edx
    rcx = t5;

    // 0x1418f9a79: mov rsi, rcx
    rsi = v2849;

    // 0x1418f9a7c: shl rsi, 0x1e
    rsi = t6;

    // 0x1418f9a80: or rax, rsi
    rax = t7;

    // 0x1418f9a83: mov rsi, r8
    rsi = v2811;

    // 0x1418f9a86: shr rsi, 0x3c
    rsi = t8;

    // 0x1418f9a90: sete cl
    rcx = t9;

    // 0x1418f9a93: and dl, cl
    rdx = t10;

    // 0x1418f9a95: add dl, sil
    rdx = t11;

    // 0x1418f9a98: movzx ecx, dl
    rcx = t12;

    // 0x1418f9a9b: shl rcx, 0x3c
    rcx = t13;

    // 0x1418f9aa9: and rax, rdx
    rax = t14;

    // 0x1418f9aac: or rax, rcx
    rax = t15;

    // 0x1418f9ad3: mov r11, rsi
    r11 = v2964;

    // 0x1418f9ae9: mov r13, rsi
    r13 = v2985;

    // 0x1418f9af0: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1418f9b02: setb bl
    rbx = t16;

    // 0x1418f9b0f: mov r8, rdx
    r8 = v3000;

    // 0x1418f9b12: xor r8, rsi
    r8 = t17;

    // 0x1418f9b15: imul r8, rsi
    r8 = t18;

    // 0x1418f9b19: mov rcx, r8
    rcx = v3025;

    // 0x1418f9b1c: shr rcx, 0x3c
    rcx = t19;

    // 0x1418f9b20: mov rdi, r8
    rdi = v3025;

    // 0x1418f9b23: shr rdi, 0x20
    rdi = t20;

    // 0x1418f9b27: shr rdi, cl
    rdi = t21;

    // 0x1418f9b34: mov r10, rdx
    r10 = v3000;

    // 0x1418f9b37: xor r10, r9
    r10 = t22;

    // 0x1418f9b3a: imul r10, r9
    r10 = t23;

    // 0x1418f9b3e: mov rcx, r10
    rcx = v3065;

    // 0x1418f9b41: shr rcx, 0x3c
    rcx = t24;

    // 0x1418f9b45: mov r15, r10
    r15 = v3065;

    // 0x1418f9b48: shr r15, 0x20
    r15 = t25;

    // 0x1418f9b4c: shr r15, cl
    r15 = t26;

    // 0x1418f9b4f: xor rdi, r8
    rdi = t27;

    // 0x1418f9b52: imul rdi, rsi
    rdi = t28;

    // 0x1418f9b56: xor r15, r10
    r15 = t29;

    // 0x1418f9b59: imul r15, r9
    r15 = t30;

    // 0x1418f9b5d: xor rdi, r15
    rdi = t31;

    // 0x1418f9b6a: xor rsi, rdi
    rsi = t32;

    // 0x1418f9b7e: mov r8, rdx
    r8 = v3000;

    // 0x1418f9b81: xor r8, rdi
    r8 = t33;

    // 0x1418f9b84: imul r8, rdi
    r8 = t34;

    // 0x1418f9b88: mov rcx, r8
    rcx = v3154;

    // 0x1418f9b8b: shr rcx, 0x3c
    rcx = t35;

    // 0x1418f9b8f: mov r9, r8
    r9 = v3154;

    // 0x1418f9b92: shr r9, 0x20
    r9 = t36;

    // 0x1418f9b96: shr r9, cl
    r9 = t37;

    // 0x1418f9b99: xor r9, r8
    r9 = t38;

    // 0x1418f9b9c: imul r9, rdi
    r9 = t39;

    // 0x1418f9ba0: xor r9, r15
    r9 = t40;

    // 0x1418f9bb4: xor r8, r9
    r8 = t41;

    // 0x1418f9bc1: xor rdx, rdi
    rdx = t42;

    // 0x1418f9bc4: imul rdx, rdi
    rdx = t43;

    // 0x1418f9bc8: mov rcx, rdx
    rcx = v3230;

    // 0x1418f9bcb: shr rcx, 0x3c
    rcx = t44;

    // 0x1418f9bcf: mov r10, rdx
    r10 = v3230;

    // 0x1418f9bd2: shr r10, 0x20
    r10 = t45;

    // 0x1418f9bd6: shr r10, cl
    r10 = t46;

    // 0x1418f9bd9: or r8, rsi
    r8 = t47;

    // 0x1418f9bdc: xor r10, rdx
    r10 = t48;

    // 0x1418f9bdf: imul r10, rdi
    r10 = t49;

    // 0x1418f9be3: xor r10, r15
    r10 = t50;

    // 0x1418f9bf0: xor r9, r10
    r9 = t51;

    // 0x1418f9bf3: or bl, r11b
    rbx = t16;

    // 0x1418f9bfd: mov rdi, rcx
    rdi = v3300;

    // 0x1418f9c00: mov r15, rcx
    r15 = v3300;

    // 0x1418f9c03: sub rdi, rax
    rdi = t52;

    // 0x1418f9c0d: imul rdi, rcx
    rdi = v3306;

    // 0x1418f9c26: or r9, r8
    r9 = t53;

    // 0x1418f9c33: sete sil
    rsi = t54;

    // 0x1418f9c4e: or rdx, rsi
    rdx = v3401;

    // 0x1418f9c5b: imul r8, rdx
    r8 = v3415;

    // 0x1418f9c6c: imul rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1418f9c7c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1418f9c87: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1418f9c93: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1418f9c9c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1418f9ca8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1418f9cb7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1418f9cc3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1418f9ccb: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1418f9ce9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1418f9cf8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1418f9d25: mov rax, r15
    rax = v3304;

    // 0x1418f9d4c: sub r8, rcx
    r8 = t55;

    // 0x1418f9d4f: add r8, rax
    r8 = t56;

    // 0x1418f9d56: sub r8, rdi
    r8 = v3658;

    // 0x1418f9d63: add r9, r8
    r9 = t57;

    // 0x1418f9d66: sub rdx, rdi
    rdx = v3622;

    // 0x1418f9d69: add rdi, rcx
    rdi = v3340;

    // 0x1418f9d70: sub rdx, r9
    rdx = v3688;

    // 0x1418f9d73: add rdi, r9
    rdi = v3696;

    // 0x1418f9d7a: add rdi, rdx
    rdi = v3716;

    // 0x1418f9d8a: mov r15, rsi
    r15 = v3524;

    // 0x1418f9db7: mov rsi, r10
    rsi = v3578;

    // 0x1418f9dbc: mov rax, r15
    rax = v3745;

    // 0x1418f9dca: mov rcx, rax
    rcx = v3820;

    // 0x1418f9dd7: mov rax, rsi
    rax = v3798;

    // 0x1418f9dda: mov rbx, rsi
    rbx = v3798;

    // 0x1418f9e28: or rdx, r13
    rdx = v3958;

    // 0x1418f9eac: add rax, rdx
    rax = v4134;

    // 0x1418f9ec1: add rdx, rax
    rdx = v4161;

    // 0x1418f9edc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2794;

    // 0x1418f9ee6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3526;

    // 0x1418f9ef4: sub rdx, rsi
    rdx = t58;

    // 0x1418f9ef7: mov rcx, rdx
    rcx = v4209;

    // 0x1418f9efa: mov r15, rdx
    r15 = v4209;

    // 0x1418f9efd: sub rcx, rax
    rcx = t59;

    // 0x1418f9f0a: add rdx, rcx
    rdx = t60;

    // 0x1418f9f0d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3314;

    // 0x1418f9f11: imul rdx, rbx
    rdx = v4231;

    // 0x1418f9f15: add rax, rsi
    rax = t61;

    // 0x1418f9f18: add rax, rdx
    rax = t62;

    // 0x1418f9f33: mov r9, rax
    r9 = v4263;

    // 0x1418f9f36: mov r8, rax
    r8 = v4263;

    // 0x1418f9f39: xor r9, rdx
    r9 = v4265;

    // 0x1418f9f40: mov rcx, r9
    rcx = v4278;

    // 0x1418f9f47: mov rax, r9
    rax = v4278;

    // 0x1418f9f5b: mov r14, r8
    r14 = v4269;

    // 0x1418f9f5e: xor r14, rdi
    r14 = v4307;

    // 0x1418f9f65: mov rcx, r14
    rcx = v4318;

    // 0x1418f9f6c: mov r10, r14
    r10 = v4318;

    // 0x1418f9fa8: sub r12, rsi
    r12 = t63;

    // 0x1418f9fce: mov rdi, r8
    rdi = v4269;

    // 0x1418f9fd1: xor rdi, rax
    rdi = v4432;

    // 0x1418f9fd8: mov rcx, rdi
    rcx = v4454;

    // 0x1418f9fdf: mov r13, rdi
    r13 = v4454;

    // 0x1418fa017: mov rdi, r8
    rdi = v4269;

    // 0x1418fa01a: xor rdi, rdx
    rdi = v4529;

    // 0x1418fa021: mov rcx, rdi
    rcx = v4540;

    // 0x1418fa028: mov r13, rdi
    r13 = v4540;

    // 0x1418fa055: imul rcx, r12
    rcx = v4398;

    // 0x1418fa059: add r14, r15
    r14 = t64;

    // 0x1418fa05c: sub r14, rcx
    r14 = t65;

    // 0x1418fa05f: imul r14, rbx
    r14 = v4627;

    // 0x1418fa063: add r9, rsi
    r9 = t66;

    // 0x1418fa066: add r9, rcx
    r9 = t67;

    // 0x1418fa069: add r9, r14
    r9 = t68;

    // 0x1418fa07a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3000;

    // 0x1418fa081: mov r15, rax
    r15 = v4676;

    // 0x1418fa084: xor r15, rsi
    r15 = t69;

    // 0x1418fa087: imul r15, rsi
    r15 = t70;

    // 0x1418fa08b: mov rcx, r15
    rcx = v4687;

    // 0x1418fa08e: shr rcx, 0x3c
    rcx = t71;

    // 0x1418fa092: mov r14, r15
    r14 = v4687;

    // 0x1418fa095: shr r14, 0x20
    r14 = t72;

    // 0x1418fa099: shr r14, cl
    r14 = t73;

    // 0x1418fa0a6: mov r12, rax
    r12 = v4676;

    // 0x1418fa0a9: mov r11, rax
    r11 = v4676;

    // 0x1418fa0ac: xor r12, rdi
    r12 = t74;

    // 0x1418fa0af: imul r12, rdi
    r12 = t75;

    // 0x1418fa0b3: mov rcx, r12
    rcx = v4729;

    // 0x1418fa0b6: shr rcx, 0x3c
    rcx = t76;

    // 0x1418fa0ba: mov rax, r12
    rax = v4729;

    // 0x1418fa0bd: shr rax, 0x20
    rax = t77;

    // 0x1418fa0c1: shr rax, cl
    rax = t78;

    // 0x1418fa0c4: xor r14, r15
    r14 = t79;

    // 0x1418fa0c7: imul r14, rsi
    r14 = t80;

    // 0x1418fa0cb: xor rax, r12
    rax = t81;

    // 0x1418fa0ce: imul rax, rdi
    rax = t82;

    // 0x1418fa0dc: mov r15, r11
    r15 = v4720;

    // 0x1418fa0df: xor r15, rdi
    r15 = t83;

    // 0x1418fa0e2: imul r15, rdi
    r15 = t84;

    // 0x1418fa0e6: mov rcx, r15
    rcx = v4791;

    // 0x1418fa0e9: shr rcx, 0x3c
    rcx = t85;

    // 0x1418fa0ed: mov rsi, r15
    rsi = v4791;

    // 0x1418fa0f0: shr rsi, 0x20
    rsi = t86;

    // 0x1418fa0f4: shr rsi, cl
    rsi = t87;

    // 0x1418fa0f7: xor rsi, r15
    rsi = t88;

    // 0x1418fa0fa: imul rsi, rdi
    rsi = t89;

    // 0x1418fa0fe: xor rsi, r14
    rsi = t90;

    // 0x1418fa10b: mov r15, r11
    r15 = v4720;

    // 0x1418fa10e: xor r15, rdi
    r15 = t91;

    // 0x1418fa111: imul r15, rdi
    r15 = t92;

    // 0x1418fa115: mov rcx, r15
    rcx = v4849;

    // 0x1418fa118: shr rcx, 0x3c
    rcx = t93;

    // 0x1418fa11c: mov r12, r15
    r12 = v4849;

    // 0x1418fa11f: shr r12, 0x20
    r12 = t94;

    // 0x1418fa123: shr r12, cl
    r12 = t95;

    // 0x1418fa130: xor rcx, rsi
    rcx = t96;

    // 0x1418fa133: xor r12, r15
    r12 = t97;

    // 0x1418fa136: imul r12, rdi
    r12 = t98;

    // 0x1418fa13a: xor r12, r14
    r12 = t99;

    // 0x1418fa147: xor rdi, r12
    rdi = t100;

    // 0x1418fa14a: xor rax, r14
    rax = t101;

    // 0x1418fa15e: add rsi, rax
    rsi = t102;

    // 0x1418fa164: or rdi, rcx
    rdi = t103;

    // 0x1418fa167: sete r15b
    r15 = t104;

    // 0x1418fa175: mov r12, r11
    r12 = v4720;

    // 0x1418fa178: xor r12, rdi
    r12 = t105;

    // 0x1418fa17b: imul r12, rdi
    r12 = t106;

    // 0x1418fa17f: mov rcx, r12
    rcx = v4969;

    // 0x1418fa182: shr rcx, 0x3c
    rcx = t107;

    // 0x1418fa186: mov r13, r12
    r13 = v4969;

    // 0x1418fa189: shr r13, 0x20
    r13 = t108;

    // 0x1418fa18d: shr r13, cl
    r13 = t109;

    // 0x1418fa190: xor r13, r12
    r13 = t110;

    // 0x1418fa193: imul r13, rdi
    r13 = t111;

    // 0x1418fa197: xor r13, r14
    r13 = t112;

    // 0x1418fa1ac: sete al
    rax = t113;

    // 0x1418fa1af: and eax, r15d
    rax = t114;

    // 0x1418fa1b2: mov r11, rax
    r11 = v5031;

    // 0x1418fa1c6: mov rax, qword ptr [rbp - 0x98]
    rax = v3459;

    // 0x1418fa1cd: mov r13, rax
    r13 = v5053;

    // 0x1418fa1d0: xor r13, r15
    r13 = t115;

    // 0x1418fa1d3: imul r13, r15
    r13 = t116;

    // 0x1418fa1d7: mov rcx, r13
    rcx = v5064;

    // 0x1418fa1da: shr rcx, 0x3c
    rcx = t117;

    // 0x1418fa1de: mov r12, r13
    r12 = v5064;

    // 0x1418fa1e1: shr r12, 0x20
    r12 = t118;

    // 0x1418fa1e5: shr r12, cl
    r12 = t119;

    // 0x1418fa1f2: mov r14, rax
    r14 = v5053;

    // 0x1418fa1f5: mov rdx, rax
    rdx = v5053;

    // 0x1418fa1f8: xor r14, rdi
    r14 = t120;

    // 0x1418fa1fb: imul r14, rdi
    r14 = t121;

    // 0x1418fa1ff: mov rcx, r14
    rcx = v5106;

    // 0x1418fa202: shr rcx, 0x3c
    rcx = t122;

    // 0x1418fa206: mov rax, r14
    rax = v5106;

    // 0x1418fa209: shr rax, 0x20
    rax = t123;

    // 0x1418fa20d: shr rax, cl
    rax = t124;

    // 0x1418fa210: xor r12, r13
    r12 = t125;

    // 0x1418fa213: imul r12, r15
    r12 = t126;

    // 0x1418fa217: xor rax, r14
    rax = t127;

    // 0x1418fa21a: imul rax, rdi
    rax = t128;

    // 0x1418fa21e: xor r12, rax
    r12 = t129;

    // 0x1418fa22b: xor r15, r12
    r15 = t130;

    // 0x1418fa238: mov r14, rdx
    r14 = v5097;

    // 0x1418fa23b: xor r14, rdi
    r14 = t131;

    // 0x1418fa23e: imul r14, rdi
    r14 = t132;

    // 0x1418fa242: mov rcx, r14
    rcx = v5184;

    // 0x1418fa245: shr rcx, 0x3c
    rcx = t133;

    // 0x1418fa249: mov r13, r14
    r13 = v5184;

    // 0x1418fa24c: shr r13, 0x20
    r13 = t134;

    // 0x1418fa250: shr r13, cl
    r13 = t135;

    // 0x1418fa253: xor r13, r14
    r13 = t136;

    // 0x1418fa256: imul r13, rdi
    r13 = t137;

    // 0x1418fa25a: xor r13, rax
    r13 = t138;

    // 0x1418fa267: xor r12, r13
    r12 = t139;

    // 0x1418fa274: mov r14, rdx
    r14 = v5097;

    // 0x1418fa277: mov r9, rdx
    r9 = v5097;

    // 0x1418fa27a: xor r14, rdi
    r14 = t140;

    // 0x1418fa27d: imul r14, rdi
    r14 = t141;

    // 0x1418fa281: mov rcx, r14
    rcx = v5253;

    // 0x1418fa284: shr rcx, 0x3c
    rcx = t142;

    // 0x1418fa288: mov r13, r14
    r13 = v5253;

    // 0x1418fa28b: shr r13, 0x20
    r13 = t143;

    // 0x1418fa28f: shr r13, cl
    r13 = t144;

    // 0x1418fa292: or r12, r15
    r12 = t145;

    // 0x1418fa295: xor r13, r14
    r13 = t146;

    // 0x1418fa298: imul r13, rdi
    r13 = t147;

    // 0x1418fa29c: xor r13, rax
    r13 = t148;

    // 0x1418fa2a9: xor rcx, r13
    rcx = t149;

    // 0x1418fa2ac: imul rsi, r11
    rsi = t150;

    // 0x1418fa2b0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2794;

    // 0x1418fa2b9: mov r11, qword ptr [rbp - 0x88]
    r11 = v3597;

    // 0x1418fa2d1: sub r15, rsi
    r15 = t151;

    // 0x1418fa2d8: or rcx, r12
    rcx = t152;

    // 0x1418fa2e0: sete cl
    rcx = t153;

    // 0x1418fa2e6: mov r11, rcx
    r11 = v5369;

    // 0x1418fa2fa: mov r14, r9
    r14 = v5244;

    // 0x1418fa2fd: xor r14, rdi
    r14 = t154;

    // 0x1418fa300: imul r14, rdi
    r14 = t155;

    // 0x1418fa304: mov rcx, r14
    rcx = v5400;

    // 0x1418fa307: shr rcx, 0x3c
    rcx = t156;

    // 0x1418fa30b: mov r12, r14
    r12 = v5400;

    // 0x1418fa30e: shr r12, 0x20
    r12 = t157;

    // 0x1418fa312: shr r12, cl
    r12 = t158;

    // 0x1418fa315: xor r12, r14
    r12 = t159;

    // 0x1418fa318: imul r12, rdi
    r12 = t160;

    // 0x1418fa31c: xor r12, rax
    r12 = t161;

    // 0x1418fa326: add r15, rsi
    r15 = v5316;

    // 0x1418fa329: mov rax, r12
    rax = v5440;

    // 0x1418fa32c: sub rax, r15
    rax = t162;

    // 0x1418fa339: add rsi, rax
    rsi = t163;

    // 0x1418fa346: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3539;

    // 0x1418fa34d: mov rdi, r12
    rdi = v5488;

    // 0x1418fa350: xor rdi, rax
    rdi = v5486;

    // 0x1418fa357: mov rcx, rdi
    rcx = v5499;

    // 0x1418fa35e: mov r14, rdi
    r14 = v5499;

    // 0x1418fa36c: add rsi, r15
    rsi = v5458;

    // 0x1418fa380: mov r15, r12
    r15 = v5488;

    // 0x1418fa383: xor r15, rax
    r15 = v5551;

    // 0x1418fa38a: mov rcx, r15
    rcx = v5562;

    // 0x1418fa391: mov rdi, r15
    rdi = v5562;

    // 0x1418fa3af: mov r15, r12
    r15 = v5488;

    // 0x1418fa3b2: mov r13, r12
    r13 = v5488;

    // 0x1418fa3b5: xor r15, rax
    r15 = v5609;

    // 0x1418fa3bc: mov rcx, r15
    rcx = v5622;

    // 0x1418fa3c3: mov r12, r15
    r12 = v5622;

    // 0x1418fa3fe: mov r15, r13
    r15 = v5613;

    // 0x1418fa401: xor r15, rax
    r15 = v5694;

    // 0x1418fa408: mov rcx, r15
    rcx = v5705;

    // 0x1418fa40f: mov r12, r15
    r12 = v5705;

    // 0x1418fa430: mov r12, qword ptr [rbp - 0x28]
    r12 = v2985;

    // 0x1418fa437: mov r11, rdx
    r11 = v5320;

    // 0x1418fa447: sub rdi, rsi
    rdi = t164;

    // 0x1418fa46d: mov r13, rax
    r13 = v5826;

    // 0x1418fa47a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4269;

    // 0x1418fa47e: xor rdx, rax
    rdx = v5835;

    // 0x1418fa485: mov rcx, rdx
    rcx = v5846;

    // 0x1418fa48c: mov rbx, rdx
    rbx = v5846;

    // 0x1418fa4a7: mov rcx, rbx
    rcx = v5886;

    // 0x1418fa4aa: sub rcx, rsi
    rcx = t165;

    // 0x1418fa4ad: sub rcx, rdi
    rcx = v5906;

    // 0x1418fa4ba: add rax, rcx
    rax = t166;

    // 0x1418fa4cc: add rcx, rsi
    rcx = v5532;

    // 0x1418fa4d9: sub rdx, rcx
    rdx = t167;

    // 0x1418fa4e6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3000;

    // 0x1418fa4ed: mov r14, r8
    r14 = v5967;

    // 0x1418fa4f0: xor r14, rbx
    r14 = t168;

    // 0x1418fa4f3: imul r14, rbx
    r14 = t169;

    // 0x1418fa4f7: mov rcx, r14
    rcx = v5978;

    // 0x1418fa4fa: shr rcx, 0x3c
    rcx = t170;

    // 0x1418fa4fe: mov r15, r14
    r15 = v5978;

    // 0x1418fa501: shr r15, 0x20
    r15 = t171;

    // 0x1418fa505: shr r15, cl
    r15 = t172;

    // 0x1418fa508: xor r15, r14
    r15 = t173;

    // 0x1418fa50b: imul r15, rbx
    r15 = t174;

    // 0x1418fa50f: xor r15, qword ptr [rbp - 0x90]
    r15 = t175;

    // 0x1418fa51e: mov r10, rcx
    r10 = v6025;

    // 0x1418fa528: sub r15, rsi
    r15 = t176;

    // 0x1418fa52b: sub r15, rdi
    r15 = v6044;

    // 0x1418fa52e: sub r15, rdx
    r15 = v6052;

    // 0x1418fa531: sub r15, rax
    r15 = v6060;

    // 0x1418fa53e: add rcx, r15
    rcx = t177;

    // 0x1418fa541: add rsi, qword ptr [rbp - 0xc8]
    rsi = t178;

    // 0x1418fa548: add rsi, rdi
    rsi = v6086;

    // 0x1418fa54b: add rsi, rax
    rsi = v6094;

    // 0x1418fa54e: add rsi, rdx
    rsi = v6102;

    // 0x1418fa55b: add rdx, rsi
    rdx = t179;

    // 0x1418fa55e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3370;

    // 0x1418fa569: add rdx, rcx
    rdx = v6120;

    // 0x1418fa573: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5326;

    // 0x1418fa577: or rcx, r9
    rcx = v5784;

    // 0x1418fa57a: mov rdx, rax
    rdx = v6128;

    // 0x1418fa57d: or rdx, r10
    rdx = v6031;

    // 0x1418fa580: mov r12, qword ptr [rbp - 0x88]
    r12 = v5369;

    // 0x1418fa587: or rcx, r12
    rcx = v6171;

    // 0x1418fa58a: mov rax, rdx
    rax = v6164;

    // 0x1418fa58d: mov rdi, rdx
    rdi = v6164;

    // 0x1418fa594: or rax, rcx
    rax = v6173;

    // 0x1418fa5a1: mov r10, qword ptr [rbp - 0x70]
    r10 = v3472;

    // 0x1418fa5a5: imul rdx, r10
    rdx = t180;

    // 0x1418fa5a9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x1418fa5ad: sub r10, rsi
    r10 = t181;

    // 0x1418fa5b4: sub rdx, rsi
    rdx = t182;

    // 0x1418fa5b7: add rsi, rcx
    rsi = v6210;

    // 0x1418fa5ba: sub rdx, rcx
    rdx = v6224;

    // 0x1418fa5bd: sub r10, rcx
    r10 = v6212;

    // 0x1418fa5c4: add rsi, rdx
    rsi = v6232;

    // 0x1418fa5c7: sub r10, rdx
    r10 = v6248;

    // 0x1418fa5ce: add r10, rsi
    r10 = v6260;

    // 0x1418fa5e1: mov rdi, r8
    rdi = v5967;

    // 0x1418fa5e4: mov edx, edi
    rdx = t183;

    // 0x1418fa5e6: shr edx, cl
    rdx = t184;

    // 0x1418fa5e8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3459;

    // 0x1418fa5ef: sub rsi, rdx
    rsi = t185;

    // 0x1418fa5f2: or rax, r13
    rax = v5833;

    // 0x1418fa5f5: mov r8, r13
    r8 = v5833;

    // 0x1418fa600: mov rcx, rdi
    rcx = v6316;

    // 0x1418fa603: sub rcx, rdx
    rcx = t186;

    // 0x1418fa60a: add rsi, rdx
    rsi = v6322;

    // 0x1418fa614: add rcx, rdx
    rcx = v6322;

    // 0x1418fa623: mov r13, qword ptr [rbp - 0x78]
    r13 = v3485;

    // 0x1418fa627: mov ecx, r13d
    rcx = t187;

    // 0x1418fa62a: and ecx, edx
    rcx = t188;

    // 0x1418fa62c: add ecx, ecx
    rcx = t189;

    // 0x1418fa62e: lea ebx, [rdx + r13]
    rbx = t190;

    // 0x1418fa637: and ebx, eax
    rbx = t191;

    // 0x1418fa639: neg ecx
    rcx = t192;

    // 0x1418fa63b: add ecx, r13d
    rcx = t193;

    // 0x1418fa63e: add ecx, 0xc0fcc9e
    rcx = t194;

    // 0x1418fa644: and ecx, eax
    rcx = t195;

    // 0x1418fa646: mov r10, r13
    r10 = v6417;

    // 0x1418fa649: shr r10, 0x1d
    r10 = t196;

    // 0x1418fa64d: mov rsi, r13
    rsi = v6417;

    // 0x1418fa650: shr rsi, 0x1c
    rsi = t197;

    // 0x1418fa654: and esi, 0x18856de8
    rsi = t198;

    // 0x1418fa65e: setb dil
    rdi = t199;

    // 0x1418fa666: seta dl
    rdx = t200;

    // 0x1418fa669: add r10d, edi
    r10 = t201;

    // 0x1418fa672: lea r11d, [r10 + r15]
    r11 = t202;

    // 0x1418fa676: mov r14d, r11d
    r14 = t202;

    // 0x1418fa679: and r14d, eax
    r14 = t203;

    // 0x1418fa67c: sub r11d, esi
    r11 = t204;

    // 0x1418fa67f: sub r11d, edx
    r11 = t205;

    // 0x1418fa682: and eax, r11d
    rax = t206;

    // 0x1418fa685: shl r11, 0x1d
    r11 = t207;

    // 0x1418fa689: or rcx, r11
    rcx = t208;

    // 0x1418fa68c: mov r11, r13
    r11 = v6417;

    // 0x1418fa68f: shr r11, 0x3a
    r11 = t209;

    // 0x1418fa693: shr r13, 0x39
    r13 = t210;

    // 0x1418fa697: and r13b, 0x2e
    r13 = t211;

    // 0x1418fa6a2: sete bl
    rbx = t212;

    // 0x1418fa6a5: and dil, bl
    rdi = t213;

    // 0x1418fa6ab: setb r10b
    r10 = t214;

    // 0x1418fa6af: or r10b, dil
    r10 = t215;

    // 0x1418fa6bf: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4655;

    // 0x1418fa6c6: seta bl
    rbx = t216;

    // 0x1418fa6c9: or esi, edx
    rsi = t217;

    // 0x1418fa6cb: neg esi
    rsi = t218;

    // 0x1418fa6d3: sete sil
    rsi = t219;

    // 0x1418fa6d7: and dl, sil
    rdx = t220;

    // 0x1418fa6da: or dl, bl
    rdx = t221;

    // 0x1418fa6dc: or dl, r13b
    rdx = t222;

    // 0x1418fa6df: add r10b, r11b
    r10 = t223;

    // 0x1418fa6e2: sub r10b, dl
    r10 = t224;

    // 0x1418fa6ef: and rdx, rcx
    rdx = t225;

    // 0x1418fa6f2: add r10b, 0x17
    r10 = t226;

    // 0x1418fa6f6: movzx ecx, r10b
    rcx = t227;

    // 0x1418fa6fa: shl rcx, 0x3a
    rcx = t228;

    // 0x1418fa6fe: or rdx, rcx
    rdx = t229;

    // 0x1418fa701: mov r9, qword ptr [rbp - 0x30]
    r9 = v5326;

    // 0x1418fa705: or r9, r12
    r9 = v6171;

    // 0x1418fa716: mov r11, qword ptr [rbp - 0x38]
    r11 = v3511;

    // 0x1418fa71a: imul rcx, r11
    rcx = t230;

    // 0x1418fa728: imul rsi, r11
    rsi = t231;

    // 0x1418fa72c: sub r11, rdx
    r11 = t232;

    // 0x1418fa72f: mov rdi, r11
    rdi = v6815;

    // 0x1418fa736: add rdx, rdi
    rdx = v6774;

    // 0x1418fa739: sub rcx, rdx
    rcx = t233;

    // 0x1418fa73c: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5784;

    // 0x1418fa747: sub rsi, rdx
    rsi = t234;

    // 0x1418fa74a: add rdx, rcx
    rdx = v6829;

    // 0x1418fa74d: sub rsi, rcx
    rsi = v6851;

    // 0x1418fa750: add rcx, rdi
    rcx = v6825;

    // 0x1418fa753: sub r11, rcx
    r11 = v6815;

    // 0x1418fa75a: add rdx, rsi
    rdx = v6859;

    // 0x1418fa75d: sub r11, rsi
    r11 = v6883;

    // 0x1418fa765: add r11, rdx
    r11 = v6895;

    // 0x1418fa779: mov r8, qword ptr [rbp - 0x20]
    r8 = v4269;

    // 0x1418fa77d: mov rdi, r8
    rdi = v6936;

    // 0x1418fa780: xor rdi, rdx
    rdi = v6934;

    // 0x1418fa787: mov rcx, rdi
    rcx = v6947;

    // 0x1418fa78e: mov rsi, rdi
    rsi = v6947;

    // 0x1418fa7a6: mov r11, rcx
    r11 = v6978;

    // 0x1418fa7b3: xor r8, rax
    r8 = v6984;

    // 0x1418fa7ba: mov rcx, r8
    rcx = v6993;

    // 0x1418fa7c1: mov r9, r8
    r9 = v6993;

    // 0x1418fa7fb: mov rax, qword ptr [rbp - 0xb0]
    rax = v3798;

    // 0x1418fa820: mov r13, rax
    r13 = v7074;

    // 0x1418fa85e: mov r9, qword ptr [rbp - 0x18]
    r9 = v3864;

    // 0x1418fa865: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3745;

    // 0x1418fa869: sub r11, rdx
    r11 = v6982;

    // 0x1418fa87b: add rdx, r11
    rdx = v7238;

    // 0x1418fa958: mov r12, qword ptr [rbp - 0x168]
    r12 = v3820;

    // 0x1418fa95f: mov r9, qword ptr [rbp - 0x120]
    r9 = v7361;

    // 0x1418fa96a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7342;

    // 0x1418fa974: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7314;

    // 0x1418fa98e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7407;

    // 0x1418fa992: mov r15, qword ptr [rbp - 0x60]
    r15 = v7518;

    // 0x1418faa11: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7221;

    // 0x1418faa1d: mov r15, qword ptr [rbp - 0x178]
    r15 = v4007;

    // 0x1418faa29: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7062;

    // 0x1418faa70: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7518;

    // 0x1418faac6: mov rax, r15
    rax = v7902;

    // 0x1418faae6: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x1418faaed: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6134;

    // 0x1418faaf7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6377;

    // 0x1418fab02: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6280;

    // 0x1418fab0d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6396;

    // 0x1418fab18: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6915;

    // 0x1418fab26: mov rdi, rax
    rdi = v8253;

    // 0x1418fab40: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7724;

    // 0x1418fab51: or rcx, rax
    rcx = v8383;

    // 0x1418fab62: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7255;

    // 0x1418fab69: sub rax, rcx
    rax = v8399;

    // 0x1418fab71: add rcx, rax
    rcx = v8413;

    // 0x1418fab74: add rax, qword ptr [rbp - 0x138]
    rax = v7238;

    // 0x1418fab83: add rax, rcx
    rax = v8417;

    // 0x1418fab8d: mov rax, qword ptr [rbp - 0x180]
    rax = v3431;

    // 0x1418faba5: mov rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x1418fabaf: add rcx, qword ptr [rbp - 0x108]
    rcx = t235;

    // 0x1418fabb6: mov rdx, rcx
    rdx = v8488;

    // 0x1418fabdb: mov rax, qword ptr [rbp - 0x188]
    rax = v3552;

    // 0x1418fabe2: mov rsi, rax
    rsi = v8533;

    // 0x1418fabe5: shr rax, cl
    rax = t236;

    // 0x1418fabf2: imul rcx, rax
    rcx = t237;

    // 0x1418fabf6: mov rax, rdx
    rax = v8496;

    // 0x1418fabf9: sub rsi, rdx
    rsi = t238;

    // 0x1418fac06: add rsi, rdx
    rsi = t239;

    // 0x1418fac09: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6783;

    // 0x1418fac0d: mov rdi, rbx
    rdi = v8570;

    // 0x1418fac14: sub rcx, rax
    rcx = t240;

    // 0x1418fac17: mov r11, rax
    r11 = v8550;

    // 0x1418fac1a: sub rcx, rdi
    rcx = v8578;

    // 0x1418fac27: add r9, rcx
    r9 = t241;

    // 0x1418fac2a: mov rax, qword ptr [rbp - 0xc0]
    rax = v3565;

    // 0x1418fac31: sub rax, r11
    rax = t242;

    // 0x1418fac34: mov r15, r11
    r15 = v8586;

    // 0x1418fac3b: add rax, rdx
    rax = t243;

    // 0x1418fac3e: mov r14, rax
    r14 = v8629;

    // 0x1418fac48: mov rax, qword ptr [rbp - 0xc8]
    rax = v3446;

    // 0x1418fac4f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4914;

    // 0x1418fac56: add rax, rcx
    rax = t244;

    // 0x1418fac5d: sub r10, rax
    r10 = t245;

    // 0x1418fac6a: add rdx, r10
    rdx = t246;

    // 0x1418fac7b: mov rax, qword ptr [rbp - 0x100]
    rax = v5031;

    // 0x1418fac82: imul r11, rax
    r11 = t247;

    // 0x1418fac90: add r10, r11
    r10 = t248;

    // 0x1418fac97: or rbx, rax
    rbx = v8697;

    // 0x1418fac9a: imul rbx, r14
    rbx = t249;

    // 0x1418fac9e: sub r8, r15
    r8 = t250;

    // 0x1418faca1: sub r8, rbx
    r8 = t251;

    // 0x1418facae: add r15, r8
    r15 = t252;

    // 0x1418facb1: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5784;

    // 0x1418facc0: mov rax, rcx
    rax = v8652;

    // 0x1418facc3: add rax, rdx
    rax = v8764;

    // 0x1418facd7: sub r14, rax
    r14 = t253;

    // 0x1418facde: sub r11, r10
    r11 = v8699;

    // 0x1418faceb: add r8, r11
    r8 = t254;

    // 0x1418facf2: mov rax, qword ptr [rbp - 0xf8]
    rax = v3539;

    // 0x1418fad0b: add r13, rax
    r13 = v8821;

    // 0x1418fad2a: add rcx, rax
    rcx = v8849;

    // 0x1418fad2d: mov r12, qword ptr [rbp - 0x80]
    r12 = v5833;

    // 0x1418fad35: add r13, rcx
    r13 = v8863;

    // 0x1418fad38: sub rax, rcx
    rax = v8849;

    // 0x1418fad3b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6164;

    // 0x1418fad43: add rax, r13
    rax = v8867;

    // 0x1418fad46: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x1418fad5e: add rax, qword ptr [rbp - 0x18]
    rax = t255;

    // 0x1418fad62: sub rsi, rdi
    rsi = v8562;

    // 0x1418fad65: sub rsi, r9
    rsi = v8920;

    // 0x1418fad68: add rdi, rax
    rdi = v8912;

    // 0x1418fad6b: add rdi, r9
    rdi = v8936;

    // 0x1418fad6e: or rcx, r12
    rcx = v8861;

    // 0x1418fad71: mov r9, r12
    r9 = v8861;

    // 0x1418fad78: mov r12, rcx
    r12 = v8952;

    // 0x1418fad7b: add rdi, rsi
    rdi = v8944;

    // 0x1418fad85: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8629;

    // 0x1418fad8c: sub rcx, rbx
    rcx = t256;

    // 0x1418fad8f: sub rcx, r15
    rcx = v8988;

    // 0x1418fad96: add rbx, rax
    rbx = t257;

    // 0x1418fad99: add rbx, r15
    rbx = v9008;

    // 0x1418fad9c: add rbx, rcx
    rbx = v9016;

    // 0x1418fada6: mov r12, r13
    r12 = v8897;

    // 0x1418fada9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8766;

    // 0x1418fadb0: add rcx, r14
    rcx = v9045;

    // 0x1418fadb3: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5886;

    // 0x1418fadba: sub rsi, rcx
    rsi = t258;

    // 0x1418fadc7: add rax, rsi
    rax = t259;

    // 0x1418fadce: add rcx, rax
    rcx = v9047;

    // 0x1418fadd1: mov rsi, rcx
    rsi = v9079;

    // 0x1418fadde: sub rcx, rsi
    rcx = t260;

    // 0x1418fade1: add rdx, qword ptr [rbp - 0x10]
    rdx = v8654;

    // 0x1418fade5: add rdx, r14
    rdx = v9099;

    // 0x1418fade8: add rdx, rax
    rdx = v9107;

    // 0x1418fadf5: add rax, rdx
    rax = t261;

    // 0x1418fadf8: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6025;

    // 0x1418fae03: add rax, rcx
    rax = v9125;

    // 0x1418fae17: add rax, qword ptr [rbp - 0x160]
    rax = t262;

    // 0x1418fae26: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3498;

    // 0x1418fae2d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3446;

    // 0x1418fae44: add rcx, rax
    rcx = v9186;

    // 0x1418fae58: imul rax, qword ptr [rbp - 0x100]
    rax = t263;

    // 0x1418fae60: sub r11, r8
    r11 = v8799;

    // 0x1418fae6d: add rcx, r11
    rcx = t264;

    // 0x1418fae74: sub r11, rcx
    r11 = v9219;

    // 0x1418fae81: add rdx, r11
    rdx = t265;

    // 0x1418fae88: sub r11, rdx
    r11 = v9241;

    // 0x1418fae95: add rsi, r11
    rsi = t266;

    // 0x1418faea0: add rax, rdi
    rax = t267;

    // 0x1418faea3: add rax, r10
    rax = v9285;

    // 0x1418faea6: add rax, r8
    rax = v9293;

    // 0x1418faea9: add rax, rcx
    rax = v9301;

    // 0x1418faeac: add rax, rdx
    rax = v9309;

    // 0x1418faeaf: add rax, rsi
    rax = v9317;

    // 0x1418faebc: add rcx, rax
    rcx = t268;

    // 0x1418faebf: add rcx, qword ptr [rbp - 0x90]
    rcx = t269;

    // 0x1418faecd: pop rbp
    rbp = v2057;

    // 0x1404771fd: mov rsp, r12
    rsp = v9043;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8268;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8281;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8294;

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
    r9 = v8307;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8445;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8464;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8889;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8967;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9024;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v9383;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v9433;

    // 0x14003c5c5: mov r15, rcx
    r15 = v9377;

    // 0x14003c5d2: mov rdx, r9
    rdx = v9407;

    // 0x14003c5d5: imul rdx, rax
    rdx = t270;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v9569;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t271;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v9569;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t272;

    // 0x14003c5e7: shr rdi, cl
    rdi = t273;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t274;

    // 0x14003c5f7: imul rdi, rax
    rdi = t275;

    // 0x14003c5fb: xor rdi, r9
    rdi = t276;

    // 0x14003c60f: imul rax, rdi
    rax = t277;

    // 0x14003c61d: xor rdx, rax
    rdx = t278;

    // 0x14003c620: imul rdx, r15
    rdx = t279;

    // 0x14003c62e: imul rax, rdi
    rax = t280;

    // 0x14003c63c: xor rbp, r9
    rbp = t281;

    // 0x14003c63f: xor rbp, rax
    rbp = t282;

    // 0x14003c642: imul r12, rdi
    r12 = t283;

    // 0x14003c64d: sub rax, r12
    rax = t284;

    // 0x14003c650: mov rcx, rbp
    rcx = v9667;

    // 0x14003c653: mov r8, rsi
    r8 = v9561;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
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
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14040e272: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d55935: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d55946: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418f9a3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418f9a57: lea eax, [rdx + 0x10]
    *(bytes<0>*)<sym> = t369;

    // 0x1418f9a5f: and eax, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x1418f9a67: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t371;
    *(uint8_t*)0x7fff001fedf6 = t372;
    *(uint8_t*)0x7fff001fedf5 = t373;
    *(uint8_t*)0x7fff001fedf4 = t374;
    *(uint8_t*)0x7fff001fedf3 = t375;
    *(uint8_t*)0x7fff001fedf2 = t376;
    *(uint8_t*)0x7fff001fedf1 = t377;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1418f9a71: cmp eax, 0x10
    *(bytes<0>*)<sym> = t378;

    // 0x1418f9a77: add ecx, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1418f9a8a: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t380;

    // 0x1418f9a98: movzx ecx, dl
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x1418f9ab9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x70e708a9870b8211;

    // 0x1418f9acc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x70e708a9870b8212;

    // 0x1418f9ae2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa78ab27d6aac9314;

    // 0x1418f9aec: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2985;

    // 0x1418f9aff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa78ab27d6aac9313;

    // 0x1418f9b77: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t383;
    *(uint8_t*)0x7fff001fed96 = t384;
    *(uint8_t*)0x7fff001fed95 = t385;
    *(uint8_t*)0x7fff001fed94 = t386;
    *(uint8_t*)0x7fff001fed93 = t387;
    *(uint8_t*)0x7fff001fed92 = t388;
    *(uint8_t*)0x7fff001fed91 = t389;
    *(uint64_t*)0x7fff001fed90 = v3000;

    // 0x1418f9ba3: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t390;
    *(uint8_t*)0x7fff001feda6 = t391;
    *(uint8_t*)0x7fff001feda5 = t392;
    *(uint8_t*)0x7fff001feda4 = t393;
    *(uint8_t*)0x7fff001feda3 = t394;
    *(uint8_t*)0x7fff001feda2 = t395;
    *(uint8_t*)0x7fff001feda1 = t396;
    *(uint64_t*)0x7fff001feda0 = v3112;

    // 0x1418f9c09: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3314;

    // 0x1418f9c3d: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3370;

    // 0x1418f9c44: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2966;

    // 0x1418f9c75: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t397;
    *(uint8_t*)0x7fff001fecb6 = t398;
    *(uint8_t*)0x7fff001fecb5 = t399;
    *(uint8_t*)0x7fff001fecb4 = t400;
    *(uint8_t*)0x7fff001fecb3 = t401;
    *(uint8_t*)0x7fff001fecb2 = t402;
    *(uint8_t*)0x7fff001fecb1 = t403;
    *(uint64_t*)0x7fff001fecb0 = v3431;

    // 0x1418f9c80: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x26;
    *(uint8_t*)0x7fff001fed6e = 0x88;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0x62;
    *(uint8_t*)0x7fff001fed6b = 0x46;
    *(uint8_t*)0x7fff001fed6a = 0xd6;
    *(uint8_t*)0x7fff001fed69 = 0x1;
    *(uint64_t*)0x7fff001fed68 = v3446;

    // 0x1418f9c8c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v3459;

    // 0x1418f9c98: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t411;
    *(uint8_t*)0x7fff001fedc6 = t412;
    *(uint8_t*)0x7fff001fedc5 = t413;
    *(uint8_t*)0x7fff001fedc4 = t414;
    *(uint8_t*)0x7fff001fedc3 = t415;
    *(uint8_t*)0x7fff001fedc2 = t416;
    *(uint8_t*)0x7fff001fedc1 = t417;
    *(uint64_t*)0x7fff001fedc0 = v3472;

    // 0x1418f9ca4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t418;
    *(uint8_t*)0x7fff001fedbe = t419;
    *(uint8_t*)0x7fff001fedbd = t420;
    *(uint8_t*)0x7fff001fedbc = t421;
    *(uint8_t*)0x7fff001fedbb = t422;
    *(uint8_t*)0x7fff001fedba = t423;
    *(uint8_t*)0x7fff001fedb9 = t424;
    *(uint64_t*)0x7fff001fedb8 = v3485;

    // 0x1418f9cb0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3498;

    // 0x1418f9cbf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t425;
    *(uint8_t*)0x7fff001fedfe = t426;
    *(uint8_t*)0x7fff001fedfd = t427;
    *(uint8_t*)0x7fff001fedfc = t428;
    *(uint8_t*)0x7fff001fedfb = t429;
    *(uint8_t*)0x7fff001fedfa = t430;
    *(uint8_t*)0x7fff001fedf9 = t431;
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x1418f9cd3: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t432;
    *(uint8_t*)0x7fff001fed2e = t433;
    *(uint8_t*)0x7fff001fed2d = t434;
    *(uint8_t*)0x7fff001fed2c = t435;
    *(uint8_t*)0x7fff001fed2b = t436;
    *(uint8_t*)0x7fff001fed2a = t437;
    *(uint8_t*)0x7fff001fed29 = t438;
    *(uint64_t*)0x7fff001fed28 = v3526;

    // 0x1418f9ce2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3539;

    // 0x1418f9cf1: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t439;
    *(uint8_t*)0x7fff001fecae = t440;
    *(uint8_t*)0x7fff001fecad = t441;
    *(uint8_t*)0x7fff001fecac = t442;
    *(uint8_t*)0x7fff001fecab = t443;
    *(uint8_t*)0x7fff001fecaa = t444;
    *(uint8_t*)0x7fff001feca9 = t445;
    *(uint64_t*)0x7fff001feca8 = v3552;

    // 0x1418f9d00: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t446;
    *(uint8_t*)0x7fff001fed76 = t447;
    *(uint8_t*)0x7fff001fed75 = t448;
    *(uint8_t*)0x7fff001fed74 = t449;
    *(uint8_t*)0x7fff001fed73 = t450;
    *(uint8_t*)0x7fff001fed72 = t451;
    *(uint8_t*)0x7fff001fed71 = t452;
    *(uint64_t*)0x7fff001fed70 = v3565;

    // 0x1418f9d17: cmp r14, rax
    *(bytes<0>*)<sym> = 0xae55c17332b4f1c4;

    // 0x1418f9d1e: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3597;

    // 0x1418f9d45: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x36;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x47;
    *(uint8_t*)0x7fff001fed8c = 0x15;
    *(uint8_t*)0x7fff001fed8b = 0x34;
    *(uint8_t*)0x7fff001fed8a = 0xf4;
    *(uint8_t*)0x7fff001fed89 = 0xd4;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x1418f9dbf: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3745;

    // 0x1418f9dcd: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3820;

    // 0x1418f9ddd: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3798;

    // 0x1418f9dea: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3864;

    // 0x1418f9df7: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f9e01: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f9e0c: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1418f9e39: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3989;

    // 0x1418f9e44: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4007;

    // 0x1418f9e4b: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f9e60: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f9e66: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f9ece: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v4173;

    // 0x1418f9fba: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418f9fca: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4269;

    // 0x1418f9ffd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418fa00a: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x1418fa049: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418fa06c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t453;
    *(uint8_t*)0x7fff001fedd6 = t454;
    *(uint8_t*)0x7fff001fedd5 = t455;
    *(uint8_t*)0x7fff001fedd4 = t456;
    *(uint8_t*)0x7fff001fedd3 = t457;
    *(uint8_t*)0x7fff001fedd2 = t458;
    *(uint8_t*)0x7fff001fedd1 = t459;
    *(uint64_t*)0x7fff001fedd0 = v4655;

    // 0x1418fa14d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t460;
    *(uint8_t*)0x7fff001fed7e = t461;
    *(uint8_t*)0x7fff001fed7d = t462;
    *(uint8_t*)0x7fff001fed7c = t463;
    *(uint8_t*)0x7fff001fed7b = t464;
    *(uint8_t*)0x7fff001fed7a = t465;
    *(uint8_t*)0x7fff001fed79 = t466;
    *(uint64_t*)0x7fff001fed78 = v4914;

    // 0x1418fa1a4: cmp r13, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1418fa1af: and eax, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x1418fa1b5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v5031;

    // 0x1418fa2c3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5326;

    // 0x1418fa2e9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5369;

    // 0x1418fa31f: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = t476;
    *(uint8_t*)0x7fff001fecd6 = t477;
    *(uint8_t*)0x7fff001fecd5 = t478;
    *(uint8_t*)0x7fff001fecd4 = t479;
    *(uint8_t*)0x7fff001fecd3 = t480;
    *(uint8_t*)0x7fff001fecd2 = t481;
    *(uint8_t*)0x7fff001fecd1 = t482;
    *(uint64_t*)0x7fff001fecd0 = v5440;

    // 0x1418fa452: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5784;

    // 0x1418fa4a0: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x66;
    *(uint8_t*)0x7fff001fecde = 0xe9;
    *(uint8_t*)0x7fff001fecdd = 0xea;
    *(uint8_t*)0x7fff001fecdc = 0x60;
    *(uint8_t*)0x7fff001fecdb = 0xeb;
    *(uint8_t*)0x7fff001fecda = 0xb3;
    *(uint8_t*)0x7fff001fecd9 = 0x1;
    *(uint64_t*)0x7fff001fecd8 = v5886;

    // 0x1418fa521: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6025;

    // 0x1418fa56c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t483;
    *(uint8_t*)0x7fff001feda6 = t484;
    *(uint8_t*)0x7fff001feda5 = t485;
    *(uint8_t*)0x7fff001feda4 = t486;
    *(uint8_t*)0x7fff001feda3 = t487;
    *(uint8_t*)0x7fff001feda2 = t488;
    *(uint8_t*)0x7fff001feda1 = t489;
    *(uint64_t*)0x7fff001feda0 = v6134;

    // 0x1418fa590: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6164;

    // 0x1418fa5d1: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t490;
    *(uint8_t*)0x7fff001fecee = t491;
    *(uint8_t*)0x7fff001feced = t492;
    *(uint8_t*)0x7fff001fecec = t493;
    *(uint8_t*)0x7fff001feceb = t494;
    *(uint8_t*)0x7fff001fecea = t495;
    *(uint8_t*)0x7fff001fece9 = t496;
    *(uint64_t*)0x7fff001fece8 = v6280;

    // 0x1418fa5e4: mov edx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1418fa5e6: shr edx, cl
    *(bytes<0>*)<sym> = t498;

    // 0x1418fa5f8: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5833;

    // 0x1418fa60d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t499;
    *(uint8_t*)0x7fff001fed9e = t500;
    *(uint8_t*)0x7fff001fed9d = t501;
    *(uint8_t*)0x7fff001fed9c = t502;
    *(uint8_t*)0x7fff001fed9b = t503;
    *(uint8_t*)0x7fff001fed9a = t504;
    *(uint8_t*)0x7fff001fed99 = t505;
    *(uint64_t*)0x7fff001fed98 = v6377;

    // 0x1418fa617: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t506;
    *(uint8_t*)0x7fff001fed96 = t507;
    *(uint8_t*)0x7fff001fed95 = t508;
    *(uint8_t*)0x7fff001fed94 = t509;
    *(uint8_t*)0x7fff001fed93 = t503;
    *(uint8_t*)0x7fff001fed92 = t504;
    *(uint8_t*)0x7fff001fed91 = t505;
    *(uint64_t*)0x7fff001fed90 = v6396;

    // 0x1418fa627: mov ecx, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x1418fa62a: and ecx, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1418fa62c: add ecx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1418fa62e: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t513;

    // 0x1418fa637: and ebx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1418fa639: neg ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1418fa63b: add ecx, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x1418fa63e: add ecx, 0xc0fcc9e
    *(bytes<0>*)<sym> = t517;

    // 0x1418fa644: and ecx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1418fa654: and esi, 0x18856de8
    *(bytes<0>*)<sym> = t519;

    // 0x1418fa65c: cmp ebx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1418fa664: cmp ecx, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x1418fa669: add r10d, edi
    *(bytes<0>*)<sym> = t522;

    // 0x1418fa672: lea r11d, [r10 + r15]
    *(bytes<0>*)<sym> = t523;

    // 0x1418fa679: and r14d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1418fa67c: sub r11d, esi
    *(bytes<0>*)<sym> = t525;

    // 0x1418fa67f: sub r11d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1418fa682: and eax, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x1418fa69b: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t528;

    // 0x1418fa6a8: cmp r14d, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x1418fa6b2: cmp eax, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x1418fa6c9: or esi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1418fa6cb: neg esi
    *(bytes<0>*)<sym> = t532;

    // 0x1418fa6cd: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t533;

    // 0x1418fa6f6: movzx ecx, r10b
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x1418fa708: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6783;

    // 0x1418fa768: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t536;
    *(uint8_t*)0x7fff001fecf6 = t537;
    *(uint8_t*)0x7fff001fecf5 = t538;
    *(uint8_t*)0x7fff001fecf4 = t539;
    *(uint8_t*)0x7fff001fecf3 = t540;
    *(uint8_t*)0x7fff001fecf2 = t541;
    *(uint8_t*)0x7fff001fecf1 = t542;
    *(uint64_t*)0x7fff001fecf0 = v6915;

    // 0x1418fa812: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v7062;

    // 0x1418fa818: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x7f;
    *(uint8_t*)0x7fff001fede0 = 0xff;
    *(uint32_t*)0x7fff001fede0 = 0x7fff;

    // 0x1418fa870: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7238;

    // 0x1418fa87e: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7255;

    // 0x1418fa88e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7283;

    // 0x1418fa895: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7125;

    // 0x1418fa8a0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7314;

    // 0x1418fa8a7: mov dword ptr [rbp - 0xd4], r8d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint32_t*)0x7fff001fed5c = 0x7fff;

    // 0x1418fa8b9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7342;

    // 0x1418fa8c9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7361;

    // 0x1418fa8d0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7221;

    // 0x1418fa8e4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7407;

    // 0x1418fa910: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7476;

    // 0x1418fa92d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7518;

    // 0x1418fa933: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418fa938: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1418fa945: cmp r12d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418fa94f: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418fa955: mov dword ptr [rbp - 0x54], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1418fa97a: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1418fa986: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1418fa9af: add qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7724;

    // 0x1418fa9bd: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418fa9ea: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faa04: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1418faa0e: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1418faa19: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7885;

    // 0x1418faa38: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7915;

    // 0x1418faa40: shr dword ptr [rbp - 0x70], 0xf
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1418faa47: shr dword ptr [rbp - 0x78], 0xf
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1418faa5c: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faa63: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1418faa84: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faa94: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faab7: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faac0: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faae3: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418faaf4: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t543;
    *(uint8_t*)0x7fff001fee46 = t544;
    *(uint8_t*)0x7fff001fee45 = t545;
    *(uint8_t*)0x7fff001fee44 = t546;
    *(uint8_t*)0x7fff001fee43 = t547;
    *(uint8_t*)0x7fff001fee42 = t548;
    *(uint8_t*)0x7fff001fee41 = t549;
    *(uint64_t*)0x7fff001fee40 = v8255;

    // 0x1418faafe: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v8268;

    // 0x1418fab09: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v8281;

    // 0x1418fab14: mov qword ptr [rax + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t561;
    *(uint8_t*)0x7fff001fee96 = t562;
    *(uint8_t*)0x7fff001fee95 = t563;
    *(uint8_t*)0x7fff001fee94 = t564;
    *(uint8_t*)0x7fff001fee93 = t503;
    *(uint8_t*)0x7fff001fee92 = t504;
    *(uint8_t*)0x7fff001fee91 = t505;
    *(uint64_t*)0x7fff001fee90 = v8294;

    // 0x1418fab1f: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t565;
    *(uint8_t*)0x7fff001fef2e = t566;
    *(uint8_t*)0x7fff001fef2d = t567;
    *(uint8_t*)0x7fff001fef2c = t568;
    *(uint8_t*)0x7fff001fef2b = t569;
    *(uint8_t*)0x7fff001fef2a = t570;
    *(uint8_t*)0x7fff001fef29 = t571;
    *(uint64_t*)0x7fff001fef28 = v8307;

    // 0x1418fab86: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8445;

    // 0x1418fab94: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t572;
    *(uint8_t*)0x7fff001fef46 = t573;
    *(uint8_t*)0x7fff001fef45 = t574;
    *(uint8_t*)0x7fff001fef44 = t575;
    *(uint8_t*)0x7fff001fef43 = t576;
    *(uint8_t*)0x7fff001fef42 = t577;
    *(uint8_t*)0x7fff001fef41 = t578;
    *(uint64_t*)0x7fff001fef40 = v8464;

    // 0x1418fac37: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t579;
    *(uint8_t*)0x7fff001fee1e = t580;
    *(uint8_t*)0x7fff001fee1d = t581;
    *(uint8_t*)0x7fff001fee1c = t582;
    *(uint8_t*)0x7fff001fee1b = t583;
    *(uint8_t*)0x7fff001fee1a = t584;
    *(uint8_t*)0x7fff001fee19 = t585;
    *(uint64_t*)0x7fff001fee18 = v8586;

    // 0x1418fac41: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t586;
    *(uint8_t*)0x7fff001fed76 = t587;
    *(uint8_t*)0x7fff001fed75 = t588;
    *(uint8_t*)0x7fff001fed74 = t589;
    *(uint8_t*)0x7fff001fed73 = t590;
    *(uint8_t*)0x7fff001fed72 = t591;
    *(uint8_t*)0x7fff001fed71 = t592;
    *(uint64_t*)0x7fff001fed70 = v8629;

    // 0x1418fac59: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v8654;

    // 0x1418facc6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t600;
    *(uint8_t*)0x7fff001fed7e = t601;
    *(uint8_t*)0x7fff001fed7d = t602;
    *(uint8_t*)0x7fff001fed7c = t603;
    *(uint8_t*)0x7fff001fed7b = t604;
    *(uint8_t*)0x7fff001fed7a = t605;
    *(uint8_t*)0x7fff001fed79 = t606;
    *(uint64_t*)0x7fff001fed78 = v8766;

    // 0x1418fad4d: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8889;

    // 0x1418fad7e: mov qword ptr [r13 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t607;
    *(uint8_t*)0x7fff001fef96 = t608;
    *(uint8_t*)0x7fff001fef95 = t609;
    *(uint8_t*)0x7fff001fef94 = t610;
    *(uint8_t*)0x7fff001fef93 = t611;
    *(uint8_t*)0x7fff001fef92 = t612;
    *(uint8_t*)0x7fff001fef91 = t613;
    *(uint64_t*)0x7fff001fef90 = v8967;

    // 0x1418fad9f: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t614;
    *(uint8_t*)0x7fff001fefb6 = t615;
    *(uint8_t*)0x7fff001fefb5 = t616;
    *(uint8_t*)0x7fff001fefb4 = t617;
    *(uint8_t*)0x7fff001fefb3 = t618;
    *(uint8_t*)0x7fff001fefb2 = t619;
    *(uint8_t*)0x7fff001fefb1 = t620;
    *(uint64_t*)0x7fff001fefb0 = v9024;

    // 0x1418fae06: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t621;
    *(uint8_t*)0x7fff001fefde = t622;
    *(uint8_t*)0x7fff001fefdd = t623;
    *(uint8_t*)0x7fff001fefdc = t624;
    *(uint8_t*)0x7fff001fefdb = t625;
    *(uint8_t*)0x7fff001fefda = t626;
    *(uint8_t*)0x7fff001fefd9 = t627;
    *(uint64_t*)0x7fff001fefd8 = v9139;

    // 0x1418fae47: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9194;

    // 0x140477200: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x140477205;

    // 0x14047720d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x140477211;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t628;
    *(uint8_t*)0x7fff001feff6 = t629;
    *(uint8_t*)0x7fff001feff5 = t630;
    *(uint8_t*)0x7fff001feff4 = t631;
    *(uint8_t*)0x7fff001feff3 = t632;
    *(uint8_t*)0x7fff001feff2 = t633;
    *(uint8_t*)0x7fff001feff1 = t634;
    *(uint64_t*)0x7fff001feff0 = v9413;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t635;
    *(uint8_t*)0x7fff001fefee = t636;
    *(uint8_t*)0x7fff001fefed = t637;
    *(uint8_t*)0x7fff001fefec = t638;
    *(uint8_t*)0x7fff001fefeb = t503;
    *(uint8_t*)0x7fff001fefea = t504;
    *(uint8_t*)0x7fff001fefe9 = t505;
    *(uint64_t*)0x7fff001fefe8 = v9389;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t639;
    *(uint8_t*)0x7fff001fefe6 = t640;
    *(uint8_t*)0x7fff001fefe5 = t641;
    *(uint8_t*)0x7fff001fefe4 = t642;
    *(uint8_t*)0x7fff001fefe3 = t643;
    *(uint8_t*)0x7fff001fefe2 = t644;
    *(uint8_t*)0x7fff001fefe1 = t645;
    *(uint64_t*)0x7fff001fefe0 = v9411;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9387;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t646;
    *(uint8_t*)0x7fff001fefd6 = t647;
    *(uint8_t*)0x7fff001fefd5 = t648;
    *(uint8_t*)0x7fff001fefd4 = t649;
    *(uint8_t*)0x7fff001fefd3 = t650;
    *(uint8_t*)0x7fff001fefd2 = t651;
    *(uint8_t*)0x7fff001fefd1 = t652;
    *(uint64_t*)0x7fff001fefd0 = v9397;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t653;
    *(uint8_t*)0x7fff001fefce = t654;
    *(uint8_t*)0x7fff001fefcd = t655;
    *(uint8_t*)0x7fff001fefcc = t656;
    *(uint8_t*)0x7fff001fefcb = t657;
    *(uint8_t*)0x7fff001fefca = t658;
    *(uint8_t*)0x7fff001fefc9 = t659;
    *(uint64_t*)0x7fff001fefc8 = v9429;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t660;
    *(uint8_t*)0x7fff001fefc6 = t661;
    *(uint8_t*)0x7fff001fefc5 = t662;
    *(uint8_t*)0x7fff001fefc4 = t663;
    *(uint8_t*)0x7fff001fefc3 = t664;
    *(uint8_t*)0x7fff001fefc2 = t665;
    *(uint8_t*)0x7fff001fefc1 = t666;
    *(uint64_t*)0x7fff001fefc0 = v9419;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t667;
    *(uint8_t*)0x7fff001fefbe = t668;
    *(uint8_t*)0x7fff001fefbd = t669;
    *(uint8_t*)0x7fff001fefbc = t670;
    *(uint8_t*)0x7fff001fefbb = t671;
    *(uint8_t*)0x7fff001fefba = t672;
    *(uint8_t*)0x7fff001fefb9 = t673;
    *(uint64_t*)0x7fff001fefb8 = v9427;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x2e8 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x307 = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0xb96b3b70878a5402: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t674;
    *(uint8_t*)0xb96b3b70878a5402 = t674;

    // 0xb96b3b70878a5404: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t675;
    *(uint8_t*)0xb96b3b70878a5402 = t675;

    // 0xb96b3b70878a5406: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t676;
    *(uint8_t*)0xb96b3b70878a5402 = t676;

    // 0xb96b3b70878a5408: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t677;
    *(uint8_t*)0xb96b3b70878a5402 = t677;

    // 0xb96b3b70878a540a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t678;
    *(uint8_t*)0xb96b3b70878a5402 = t678;

    // 0xb96b3b70878a540c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t679;
    *(uint8_t*)0xb96b3b70878a5402 = t679;

    // 0xb96b3b70878a540e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t680;
    *(uint8_t*)0xb96b3b70878a5402 = t680;

    // 0xb96b3b70878a5410: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t681;
    *(uint8_t*)0xb96b3b70878a5402 = t681;

    // 0xb96b3b70878a5412: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t682;
    *(uint8_t*)0xb96b3b70878a5402 = t682;

    // 0xb96b3b70878a5414: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t683;
    *(uint8_t*)0xb96b3b70878a5402 = t683;

    // 0xb96b3b70878a5416: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t684;
    *(uint8_t*)0xb96b3b70878a5402 = t684;

    // 0xb96b3b70878a5418: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t685;
    *(uint8_t*)0xb96b3b70878a5402 = t685;

    // 0xb96b3b70878a541a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t686;
    *(uint8_t*)0xb96b3b70878a5402 = t686;

    // 0xb96b3b70878a541c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t687;
    *(uint8_t*)0xb96b3b70878a5402 = t687;

    // 0xb96b3b70878a541e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t688;
    *(uint8_t*)0xb96b3b70878a5402 = t688;

    // 0xb96b3b70878a5420: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t689;
    *(uint8_t*)0xb96b3b70878a5402 = t689;

    // 0xb96b3b70878a5422: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t690;
    *(uint8_t*)0xb96b3b70878a5402 = t690;

    // 0xb96b3b70878a5424: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t691;
    *(uint8_t*)0xb96b3b70878a5402 = t691;

    // 0xb96b3b70878a5426: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t692;
    *(uint8_t*)0xb96b3b70878a5402 = t692;

    // 0xb96b3b70878a5428: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t693;
    *(uint8_t*)0xb96b3b70878a5402 = t693;

    // 0xb96b3b70878a542a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t694;
    *(uint8_t*)0xb96b3b70878a5402 = t694;

    // 0xb96b3b70878a542c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t695;
    *(uint8_t*)0xb96b3b70878a5402 = t695;

    // 0xb96b3b70878a542e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t696;
    *(uint8_t*)0xb96b3b70878a5402 = t696;

    // 0xb96b3b70878a5430: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t697;
    *(uint8_t*)0xb96b3b70878a5402 = t697;

    // 0xb96b3b70878a5432: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t698;
    *(uint8_t*)0xb96b3b70878a5402 = t698;

    // 0xb96b3b70878a5434: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t699;
    *(uint8_t*)0xb96b3b70878a5402 = t699;

    // 0xb96b3b70878a5436: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t700;
    *(uint8_t*)0xb96b3b70878a5402 = t700;

    // 0xb96b3b70878a5438: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t701;
    *(uint8_t*)0xb96b3b70878a5402 = t701;

    // 0xb96b3b70878a543a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t702;
    *(uint8_t*)0xb96b3b70878a5402 = t702;

    // 0xb96b3b70878a543c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t703;
    *(uint8_t*)0xb96b3b70878a5402 = t703;

    // 0xb96b3b70878a543e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t704;
    *(uint8_t*)0xb96b3b70878a5402 = t704;

    // 0xb96b3b70878a5440: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t705;
    *(uint8_t*)0xb96b3b70878a5402 = t705;

    // 0xb96b3b70878a5442: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t706;
    *(uint8_t*)0xb96b3b70878a5402 = t706;

    // 0xb96b3b70878a5444: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t707;
    *(uint8_t*)0xb96b3b70878a5402 = t707;

    // 0xb96b3b70878a5446: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t708;
    *(uint8_t*)0xb96b3b70878a5402 = t708;

    // 0xb96b3b70878a5448: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t709;
    *(uint8_t*)0xb96b3b70878a5402 = t709;

    // 0xb96b3b70878a544a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t710;
    *(uint8_t*)0xb96b3b70878a5402 = t710;

    // 0xb96b3b70878a544c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t711;
    *(uint8_t*)0xb96b3b70878a5402 = t711;

    // 0xb96b3b70878a544e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t712;
    *(uint8_t*)0xb96b3b70878a5402 = t712;

    // 0xb96b3b70878a5450: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t713;
    *(uint8_t*)0xb96b3b70878a5402 = t713;

    // 0xb96b3b70878a5452: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t714;
    *(uint8_t*)0xb96b3b70878a5402 = t714;

    // 0xb96b3b70878a5454: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t715;
    *(uint8_t*)0xb96b3b70878a5402 = t715;

    // 0xb96b3b70878a5456: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t716;
    *(uint8_t*)0xb96b3b70878a5402 = t716;
```
