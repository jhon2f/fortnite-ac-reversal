# Devirtualized pseudocode — chain driver_1403f81a1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f81a1` |
| seed | `0xd870fb79fee9101e` |
| insns_emulated | `3878` |
| expected_insns | `1251` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd568fd48e9dafe7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1206 |
| raw mem_writes | 6539 |
| stmts after lifting | 2813 |
| constant-only writes before fold | 1359 |
| constant-only writes after fold  | 1359 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 659 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xcd568fd48e9d9c4f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x63dc065df4501f00
   r13 = 0x98c5f1f9793fd1a8
   rsp = 0x7fff001fef38
   rip = 0xcd568fd48e9dafe9
```

## CSE common sub-expressions

```
    t1 = (v3009 ^ v3007)
    t2 = (v3013 * v3007)
    t3 = (v3024 >> 0x3c)
    t4 = (v3033 >> 0x20)
    t5 = (v3035 >> (zext<64>(extract<7:0>(v3026)) & 0x3f))
    t6 = (v3042 ^ v3020)
    t7 = (v3060 ^ v3058)
    t8 = (v3062 * v3058)
    t9 = (v3073 >> 0x3c)
   t10 = (v3082 >> 0x20)
   t11 = (v3084 >> (zext<64>(extract<7:0>(v3075)) & 0x3f))
   t12 = (v3056 * v3007)
   t13 = (v3091 ^ v3069)
   t14 = (v3102 * v3058)
   t15 = (v3109 ^ v3098)
   t16 = (v3137 ^ v3122)
   t17 = (v3139 * v3122)
   t18 = (v3150 >> 0x3c)
   t19 = (v3159 >> 0x20)
   t20 = (v3161 >> (zext<64>(extract<7:0>(v3152)) & 0x3f))
   t21 = (v3175 ^ v3113)
   t22 = (v3168 ^ v3146)
   t23 = (v3184 * v3122)
   t24 = (v3191 ^ v3120)
   t25 = (v3213 ^ v3195)
   t26 = (v3255 * v3242)
   t27 = (v3215 | v3177)
   t28 = concat(0x0, ((v3273 == 1) ? 0x1 : 0x0))
   t29 = (v3279 ^ v3277)
   t30 = (v3281 * v3277)
   t31 = (v3292 >> 0x3c)
   t32 = (v3301 >> 0x20)
   t33 = (v3303 >> (zext<64>(extract<7:0>(v3294)) & 0x3f))
   t34 = (v3310 ^ v3288)
   t35 = (v3317 * v3277)
   t36 = (v3324 ^ v3120)
   t37 = concat(0x0, ((v3350 == 1) ? 0x1 : 0x0))
   t38 = (v3257 ^ v3374)
   t39 = (v3389 * v3374)
   t40 = (v3400 >> 0x3c)
   t41 = (v3409 >> 0x20)
   t42 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t43 = (v3418 ^ v3396)
   t44 = (v3437 * v3374)
   t45 = (v3461 ^ v3459)
   t46 = (v3463 * v3459)
   t47 = (v3474 >> 0x3c)
   t48 = (v3483 >> 0x20)
   t49 = (v3485 >> (zext<64>(extract<7:0>(v3476)) & 0x3f))
   t50 = (v3492 ^ v3470)
   t51 = (v3499 * v3459)
   t52 = (v3444 ^ v3506)
   t53 = (v3528 ^ v3521)
   t54 = (v3435 ^ v2059)
   t55 = (v3530 + v2792)
   t56 = (v3580 * v3561)
   t57 = (v3582 + 0x600000000400)
   t58 = zext<?>(v3924)
   t59 = (v4116 - v3824)
   t60 = (v4118 + v4126)
   t61 = (v4128 * v3925)
   t62 = (v4118 - v4130)
   t63 = (v4164 + v4145)
   t64 = (v3748 + v4189)
   t65 = zext<?>(v4973)
   t66 = zext<?>(v4976)
   t67 = zext<?>(v4993)
   t68 = zext<?>(v4996)
   t69 = zext<?>(v5004)
   t70 = zext<?>(v5007)
   t71 = zext<?>(v5016)
   t72 = (v5033 >> 0x15)
   t73 = zext<?>(v5042)
   t74 = zext<?>(v5045)
   t75 = zext<?>(v5087)
   t76 = zext<?>(v5092)
   t77 = concat(0x0, ((v5109 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v5117)
   t79 = (v5126 << 0x15)
   t80 = (v5017 | v5128)
   t81 = (v5151 >> 0x2a)
   t82 = zext<?>(v5160)
   t83 = zext<?>(v5176)
   t84 = zext<?>(v5248)
   t85 = zext<?>(v5255)
   t86 = concat(0x0, ((v5275 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5279)
   t88 = zext<?>(v5287)
   t89 = zext<?>(v5296)
   t90 = (v5288 << 0x2a)
   t91 = (v5135 & v5311)
   t92 = (v5313 | v5304)
   t93 = (v5334 >> 0x3f)
   t94 = zext<?>(v5343)
   t95 = concat(extract<63:8>(v5304), 0x0)
   t96 = concat(0x0, extract<7:0>(v5336))
   t97 = concat(extract<63:8>(v5304), ((v5410 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((v5109 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)))
   t99 = concat(0x0, ((((v5109 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5336)))
  t100 = zext<?>(v5429)
  t101 = (v5430 << 0x3f)
  t102 = ((extract<0:0>((v5320 >> 0x3f)) == 0) ? v5320 : (v5320 & (v5320 - 0x8000000000000000)))
  t103 = (v5440 | v5432)
  t104 = (v5449 - v5442)
  t105 = concat(extract<63:8>(v5461), 0x0)
  t106 = zext<?>(v5520)
  t107 = zext<?>(v5525)
  t108 = zext<?>(v5533)
  t109 = zext<?>(v5536)
  t110 = zext<?>(v5545)
  t111 = zext<?>(v5589)
  t112 = zext<?>(v5600)
  t113 = concat(0x0, ((v5617 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5625)
  t115 = (v5634 << 0x15)
  t116 = (v5546 | v5636)
  t117 = zext<?>(v5718)
  t118 = zext<?>(v5727)
  t119 = concat(0x0, ((v5749 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5753)
  t121 = zext<?>(v5761)
  t122 = (v5643 & v5770)
  t123 = zext<?>(v5779)
  t124 = (v5762 << 0x2a)
  t125 = (v5772 | v5787)
  t126 = zext<?>(v5808)
  t127 = concat(extract<63:8>(v5787), (((~(v5818) & ~(v5822)) == 1) ? 0x1 : 0x0))
  t128 = concat(0x0, (((~(v5818) & ~(v5822)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v5818) & ~(v5822)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5336)))
  t130 = concat(0x0, ((v5875 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v5617 == 1) ? 0x1 : 0x0) & ((v5875 == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((((v5617 == 1) ? 0x1 : 0x0) & ((v5875 == 1) ? 0x1 : 0x0)) ^ ((((~(v5818) & ~(v5822)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5336))))
  t133 = zext<?>(v5894)
  t134 = (v5895 << 0x3f)
  t135 = ((extract<0:0>((v5794 >> 0x3f)) == 0) ? v5794 : (v5794 & (v5794 - 0x8000000000000000)))
  t136 = (v5905 | v5897)
  t137 = (v5914 - v5907)
  t138 = zext<?>(v5947)
  t139 = concat(extract<63:8>(v5948), 0x0)
  t140 = zext<?>(v5957)
  t141 = zext<?>(v5975)
  t142 = concat(extract<63:8>(v5958), -(extract<7:0>((v5950 + v5950))))
  t143 = zext<?>(v5986)
  t144 = concat(extract<63:8>(v5987), 0x0)
  t145 = concat(extract<63:8>(v5973), 0x0)
  t146 = concat(extract<63:8>(v5958), (-(extract<7:0>((v5950 + v5950))) & 0x1f))
  t147 = concat(0x0, -(zext<?>(v6049)))
  t148 = concat(0x0, (-(zext<?>(v6049)) << 0x5))
  t149 = (v6072 ^ v6070)
  t150 = (v6074 * v6070)
  t151 = (v6085 >> 0x3c)
  t152 = (v6094 >> 0x20)
  t153 = (v6096 >> (zext<64>(extract<7:0>(v6087)) & 0x3f))
  t154 = concat(0x0, ((-(zext<?>(v6049)) << 0x5) | (-(extract<7:0>((v5950 + v5950))) & 0x1f)))
  t155 = (v6103 ^ v6081)
  t156 = (v6117 * v6070)
  t157 = (v6124 ^ v3120)
  t158 = (v6152 ^ v6148)
  t159 = (v6154 * v6148)
  t160 = (v6165 >> 0x3c)
  t161 = (v6174 >> 0x20)
  t162 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
  t163 = (v6192 ^ v6190)
  t164 = (v6194 * v6190)
  t165 = (v6205 >> 0x3c)
  t166 = (v6214 >> 0x20)
  t167 = (v6216 >> (zext<64>(extract<7:0>(v6207)) & 0x3f))
  t168 = (v6183 ^ v6161)
  t169 = (v6230 * v6148)
  t170 = (v6223 ^ v6201)
  t171 = (v6241 * v6190)
  t172 = (v6252 + v6135)
  t173 = (v6254 * v3925)
  t174 = (v6266 - v6262)
  t175 = (v6237 ^ v6248)
  t176 = concat(0x0, ((v6302 == 0) ? 0x1 : 0x0))
  t177 = concat(extract<63:8>(v5336), ((v6302 == 1) ? 0x1 : 0x0))
  t178 = (v6325 ^ v6323)
  t179 = (v6329 * v6323)
  t180 = (v6340 >> 0x3c)
  t181 = (v6349 >> 0x20)
  t182 = (v6351 >> (zext<64>(extract<7:0>(v6342)) & 0x3f))
  t183 = (v6358 ^ v6336)
  t184 = (v6365 * v6323)
  t185 = (v6372 ^ v6248)
  t186 = concat(0x0, ((v6398 == 0) ? 0x1 : 0x0))
  t187 = concat(extract<63:8>(v6150), ((v6398 == 1) ? 0x1 : 0x0))
  t188 = (v6421 ^ v6419)
  t189 = (v6425 * v6419)
  t190 = (v6436 >> 0x3c)
  t191 = (v6445 >> 0x20)
  t192 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t193 = (v6454 ^ v6432)
  t194 = (v6461 * v6419)
  t195 = (v6468 ^ v6248)
  t196 = concat(0x0, ((v6494 == 0) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v6327), ((v6494 == 1) ? 0x1 : 0x0))
  t198 = (v6517 ^ v6515)
  t199 = (v6519 * v6515)
  t200 = (v6530 >> 0x3c)
  t201 = (v6539 >> 0x20)
  t202 = (v6541 >> (zext<64>(extract<7:0>(v6532)) & 0x3f))
  t203 = (v6548 ^ v6526)
  t204 = (v6555 * v6515)
  t205 = (v6562 ^ v6248)
  t206 = (v6592 - v6584)
  t207 = (v6606 ^ v6602)
  t208 = (v6608 * v6602)
  t209 = (v6619 >> 0x3c)
  t210 = (v6628 >> 0x20)
  t211 = (v6630 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
  t212 = (v6644 + v6594)
  t213 = (v6637 ^ v6615)
  t214 = (v6654 * v6602)
  t215 = (v6667 ^ v6665)
  t216 = (v6669 * v6665)
  t217 = (v6680 >> 0x3c)
  t218 = (v6689 >> 0x20)
  t219 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
  t220 = (v6698 ^ v6676)
  t221 = (v6705 * v6665)
  t222 = zext<?>(v6716)
  t223 = concat(extract<63:8>(v6717), (((v6398 == 1) ? 0x1 : 0x0) & ((v6302 == 1) ? 0x1 : 0x0)))
  t224 = concat(extract<63:8>(v6717), ((((v6398 == 1) ? 0x1 : 0x0) & ((v6302 == 1) ? 0x1 : 0x0)) & ((v6494 == 1) ? 0x1 : 0x0)))
  t225 = zext<?>(v6734)
  t226 = (v6712 ^ v6661)
  t227 = concat(0x0, ((v6783 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6787)
  t229 = (v6799 ^ v6797)
  t230 = (v6801 * v6797)
  t231 = (v6812 >> 0x3c)
  t232 = (v6821 >> 0x20)
  t233 = (v6823 >> (zext<64>(extract<7:0>(v6814)) & 0x3f))
  t234 = (v6830 ^ v6808)
  t235 = (v6837 * v6797)
  t236 = (v6844 ^ v6661)
  t237 = concat(0x28b6f2a8b4c973, ((v6863 == 1) ? 0x1 : 0x0))
  t238 = (v6873 ^ v6871)
  t239 = (v6875 * v6871)
  t240 = (v6886 >> 0x3c)
  t241 = (v6895 >> 0x20)
  t242 = (v6897 >> (zext<64>(extract<7:0>(v6888)) & 0x3f))
  t243 = (v6904 ^ v6882)
  t244 = (v6911 * v6871)
  t245 = concat(extract<63:8>(v6922), (((v6783 == 1) ? 0x1 : 0x0) & ((v6863 == 1) ? 0x1 : 0x0)))
  t246 = concat(extract<63:8>(v6922), 0x0)
  t247 = (v6918 ^ v6661)
  t248 = concat(0x0, ((v6960 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v6964)
  t250 = (v6976 ^ v6974)
  t251 = (v6978 * v6974)
  t252 = (v6989 >> 0x3c)
  t253 = (v6998 >> 0x20)
  t254 = (v7000 >> (zext<64>(extract<7:0>(v6991)) & 0x3f))
  t255 = (v7007 ^ v6985)
  t256 = (v7020 * v6974)
  t257 = (v7027 ^ v6661)
  t258 = (v7057 - v7049)
  t259 = (v7071 ^ v7067)
  t260 = (v7073 * v7067)
  t261 = (v7084 >> 0x3c)
  t262 = (v7093 >> 0x20)
  t263 = (v7095 >> (zext<64>(extract<7:0>(v7086)) & 0x3f))
  t264 = (v7109 + v7059)
  t265 = (v7102 ^ v7080)
  t266 = (v7119 * v7067)
  t267 = (v7132 ^ v7130)
  t268 = (v7134 * v7130)
  t269 = (v7145 >> 0x3c)
  t270 = (v7154 >> 0x20)
  t271 = (v7156 >> (zext<64>(extract<7:0>(v7147)) & 0x3f))
  t272 = (v7163 ^ v7141)
  t273 = (v7170 * v7130)
  t274 = (v7126 ^ v7177)
  t275 = (v7188 ^ v7181)
  t276 = (v7199 ^ v7197)
  t277 = (v7201 * v7197)
  t278 = (v7212 >> 0x3c)
  t279 = (v7221 >> 0x20)
  t280 = (v7223 >> (zext<64>(extract<7:0>(v7214)) & 0x3f))
  t281 = (v7230 ^ v7208)
  t282 = (v7237 * v7197)
  t283 = (v7244 ^ v7177)
  t284 = (v7257 ^ v7255)
  t285 = (v7259 * v7255)
  t286 = (v7270 >> 0x3c)
  t287 = (v7279 >> 0x20)
  t288 = (v7281 >> (zext<64>(extract<7:0>(v7272)) & 0x3f))
  t289 = (v7295 ^ v7248)
  t290 = (v7297 | v7190)
  t291 = (v7288 ^ v7266)
  t292 = (v7311 * v7255)
  t293 = (v7318 ^ v7177)
  t294 = (v7329 ^ v7322)
  t295 = (v7375 - v7373)
  t296 = (v7331 | v7304)
  t297 = concat(0x0, ((v7414 == 1) ? 0x1 : 0x0))
  t298 = (v7069 ^ v7418)
  t299 = (v7420 * v7418)
  t300 = (v7431 >> 0x3c)
  t301 = (v7440 >> 0x20)
  t302 = (v7442 >> (zext<64>(extract<7:0>(v7433)) & 0x3f))
  t303 = (v7449 ^ v7427)
  t304 = (v7456 * v7418)
  t305 = (v7463 ^ v7177)
  t306 = (v7474 - v7049)
  t307 = (v7500 + v7492)
  t308 = (v7579 - v7049)
  t309 = (v7639 + v7631)
  t310 = (v7373 + v3605)
  t311 = (v7707 + v7705)
  t312 = (v7709 - v7717)
  t313 = (v7727 - v7717)
  t314 = (v7705 + v4145)
  t315 = (v7719 - v7745)
  t316 = (v7755 - v7745)
  t317 = (v7869 + v7697)
  t318 = (v7871 + 0x95512)
  t319 = (v7924 - v7922)
  t320 = (v7952 * v7926)
  t321 = (v7962 - v7922)
  t322 = (v7969 - v7954)
  t323 = (v7985 + v7977)
  t324 = (v7954 + v7922)
  t325 = (v7997 - v7954)
  t326 = (v8052 + v3586)
  t327 = (v8062 | v6304)
  t328 = (v8071 | v8064)
  t329 = (v8098 | v8087)
  t330 = (v8114 * v3561)
  t331 = (v8120 + v8116)
  t332 = (v8054 * v8105)
  t333 = (v8122 + v8130)
  t334 = (v8162 - v8155)
  t335 = (v8164 + v8172)
  t336 = (v8190 - v8155)
  t337 = (v8198 + v8172)
  t338 = zext<?>(v8319)
  t339 = concat(extract<63:8>(v8320), (extract<7:0>(v8319) ^ 0xf4))
  t340 = concat(extract<63:8>(v8320), ((extract<7:0>(v8319) ^ 0xf4) + 0x1a))
  t341 = (v8186 - v8486)
  t342 = (v8488 * v8112)
  t343 = (v8496 + v8486)
  t344 = zext<?>(v8559)
  t345 = concat(extract<63:8>(v8560), (((v6960 == 1) ? 0x1 : 0x0) & ((v6863 == 1) ? 0x1 : 0x0)))
  t346 = concat(0xb5f689a8124f29, ((v6494 == 1) ? 0x1 : 0x0))
  t347 = concat(0xb5f689a8124f29, (((v6494 == 1) ? 0x1 : 0x0) & ((v6302 == 1) ? 0x1 : 0x0)))
  t348 = concat(0xb5f689a8124f29, ((((v6494 == 1) ? 0x1 : 0x0) & ((v6302 == 1) ? 0x1 : 0x0)) & ((v6398 == 1) ? 0x1 : 0x0)))
  t349 = concat(extract<63:8>(v8560), 0x0)
  t350 = zext<?>(v8594)
  t351 = zext<?>(v8598)
  t352 = zext<?>(v8628)
  t353 = (v8748 - v2856)
  t354 = (v8750 + v8758)
  t355 = (v8768 + v8486)
  t356 = (v8770 - v2792)
  t357 = (v7945 * v8760)
  t358 = (v8778 - v8786)
  t359 = (v8760 - v8786)
  t360 = (v8786 + v2919)
  t361 = (v8897 + v6566)
  t362 = (v8913 + v7031)
  t363 = (v8915 + v8929)
  t364 = (v7467 + v8929)
  t365 = (v8967 + v8959)
  t366 = (v8879 + v6128)
  t367 = (v9091 * v9093)
  t368 = (v9099 * v9093)
  t369 = (v9105 + v9101)
  t370 = (v9127 + v9119)
  t371 = (v9149 + v9141)
  t372 = (v9171 + v9163)
  t373 = (v9193 + v9185)
  t374 = (v9095 + v3644)
  t375 = (v9255 + v9247)
  t376 = (v9257 + v7879)
  t377 = (v9305 * v9485)
  t378 = (v9491 >> 0x20)
  t379 = (v9500 >> 0x3c)
  t380 = (v9493 >> (zext<64>(extract<7:0>(v9502)) & 0x3f))
  t381 = (v9509 ^ v9487)
  t382 = (v9518 * v9485)
  t383 = (v9525 ^ v9481)
  t384 = (v9538 * v9529)
  t385 = (v9544 ^ v9540)
  t386 = zext<?>(v9553)
  t387 = zext<?>(v9558)
  t388 = (v9580 * v9529)
  t389 = -(v9582)
  t390 = (v9598 * v9529)
  t391 = -(v9600)
  t392 = (v9616 * v9529)
  t393 = (v9481 ^ v9622)
  t394 = (v9624 ^ v9618)
  t395 = (v9576 * v9529)
  t396 = (v9658 - v9654)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2054)
  t412 = extract<55:48>(v2054)
  t413 = extract<47:40>(v2054)
  t414 = extract<39:32>(v2054)
  t415 = extract<31:24>(v2054)
  t416 = extract<23:16>(v2054)
  t417 = extract<15:8>(v2054)
  t418 = extract<63:56>(v2058)
  t419 = extract<55:48>(v2058)
  t420 = extract<47:40>(v2058)
  t421 = extract<39:32>(v2058)
  t422 = extract<31:24>(v2058)
  t423 = extract<23:16>(v2058)
  t424 = extract<15:8>(v2058)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2051)
  t433 = extract<55:48>(v2051)
  t434 = extract<47:40>(v2051)
  t435 = extract<39:32>(v2051)
  t436 = extract<31:24>(v2051)
  t437 = extract<23:16>(v2051)
  t438 = extract<15:8>(v2051)
  t439 = extract<63:56>(v2053)
  t440 = extract<55:48>(v2053)
  t441 = extract<47:40>(v2053)
  t442 = extract<39:32>(v2053)
  t443 = extract<31:24>(v2053)
  t444 = extract<23:16>(v2053)
  t445 = extract<15:8>(v2053)
  t446 = extract<63:56>(v2055)
  t447 = extract<55:48>(v2055)
  t448 = extract<47:40>(v2055)
  t449 = extract<39:32>(v2055)
  t450 = extract<31:24>(v2055)
  t451 = extract<23:16>(v2055)
  t452 = extract<15:8>(v2055)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = extract<63:56>(v2403)
  t461 = extract<55:48>(v2403)
  t462 = extract<47:40>(v2403)
  t463 = extract<39:32>(v2403)
  t464 = extract<31:24>(v2403)
  t465 = extract<23:16>(v2403)
  t466 = extract<15:8>(v2403)
  t467 = extract<63:56>(v2059)
  t468 = extract<55:48>(v2059)
  t469 = extract<47:40>(v2059)
  t470 = extract<39:32>(v2059)
  t471 = extract<31:24>(v2059)
  t472 = extract<23:16>(v2059)
  t473 = extract<15:8>(v2059)
  t474 = extract<63:56>(v2049)
  t475 = extract<55:48>(v2049)
  t476 = extract<47:40>(v2049)
  t477 = extract<39:32>(v2049)
  t478 = extract<31:24>(v2049)
  t479 = extract<23:16>(v2049)
  t480 = extract<15:8>(v2049)
  t481 = extract<63:56>(v3011)
  t482 = extract<55:48>(v3011)
  t483 = extract<47:40>(v3011)
  t484 = extract<39:32>(v3011)
  t485 = extract<31:24>(v3011)
  t486 = extract<23:16>(v3011)
  t487 = extract<15:8>(v3011)
  t488 = extract<63:56>(v3120)
  t489 = extract<55:48>(v3120)
  t490 = extract<47:40>(v3120)
  t491 = extract<39:32>(v3120)
  t492 = extract<31:24>(v3120)
  t493 = extract<23:16>(v3120)
  t494 = extract<15:8>(v3120)
  t495 = extract<63:56>(v3242)
  t496 = extract<55:48>(v3242)
  t497 = extract<47:40>(v3242)
  t498 = extract<39:32>(v3242)
  t499 = extract<31:24>(v3242)
  t500 = extract<23:16>(v3242)
  t501 = extract<15:8>(v3242)
  t502 = (v3328 - v3335)
  t503 = extract<63:56>(v3257)
  t504 = extract<55:48>(v3257)
  t505 = extract<47:40>(v3257)
  t506 = extract<39:32>(v3257)
  t507 = extract<31:24>(v3257)
  t508 = extract<23:16>(v3257)
  t509 = extract<15:8>(v3257)
  t510 = extract<63:56>(v3444)
  t511 = extract<55:48>(v3444)
  t512 = extract<47:40>(v3444)
  t513 = extract<39:32>(v3444)
  t514 = extract<31:24>(v3444)
  t515 = extract<23:16>(v3444)
  t516 = extract<15:8>(v3444)
  t517 = extract<63:56>(v3506)
  t518 = extract<55:48>(v3506)
  t519 = extract<47:40>(v3506)
  t520 = extract<39:32>(v3506)
  t521 = extract<31:24>(v3506)
  t522 = extract<23:16>(v3506)
  t523 = extract<15:8>(v3506)
  t524 = extract<63:56>(v3543)
  t525 = extract<55:48>(v3543)
  t526 = extract<47:40>(v3543)
  t527 = extract<39:32>(v3543)
  t528 = extract<31:24>(v3543)
  t529 = extract<23:16>(v3543)
  t530 = extract<15:8>(v3543)
  t531 = extract<63:56>(v3561)
  t532 = extract<55:48>(v3561)
  t533 = extract<47:40>(v3561)
  t534 = extract<39:32>(v3561)
  t535 = extract<31:24>(v3561)
  t536 = extract<23:16>(v3561)
  t537 = extract<15:8>(v3561)
  t538 = extract<63:56>(v3586)
  t539 = extract<55:48>(v3586)
  t540 = extract<47:40>(v3586)
  t541 = extract<39:32>(v3586)
  t542 = extract<31:24>(v3586)
  t543 = extract<23:16>(v3586)
  t544 = extract<15:8>(v3586)
  t545 = extract<63:56>(v3618)
  t546 = extract<55:48>(v3618)
  t547 = extract<47:40>(v3618)
  t548 = extract<39:32>(v3618)
  t549 = extract<31:24>(v3618)
  t550 = extract<23:16>(v3618)
  t551 = extract<15:8>(v3618)
  t552 = extract<63:56>(v3631)
  t553 = extract<55:48>(v3631)
  t554 = extract<47:40>(v3631)
  t555 = extract<39:32>(v3631)
  t556 = extract<31:24>(v3631)
  t557 = extract<23:16>(v3631)
  t558 = extract<15:8>(v3631)
  t559 = extract<63:56>(v3657)
  t560 = extract<55:48>(v3657)
  t561 = extract<47:40>(v3657)
  t562 = extract<39:32>(v3657)
  t563 = extract<31:24>(v3657)
  t564 = extract<23:16>(v3657)
  t565 = extract<15:8>(v3657)
  t566 = extract<63:56>(v3683)
  t567 = extract<55:48>(v3683)
  t568 = extract<47:40>(v3683)
  t569 = extract<39:32>(v3683)
  t570 = extract<31:24>(v3683)
  t571 = extract<23:16>(v3683)
  t572 = extract<15:8>(v3683)
  t573 = extract<63:56>(v3696)
  t574 = extract<55:48>(v3696)
  t575 = extract<47:40>(v3696)
  t576 = extract<39:32>(v3696)
  t577 = extract<31:24>(v3696)
  t578 = extract<23:16>(v3696)
  t579 = extract<15:8>(v3696)
  t580 = extract<63:56>(v3735)
  t581 = extract<55:48>(v3735)
  t582 = extract<47:40>(v3735)
  t583 = extract<39:32>(v3735)
  t584 = extract<31:24>(v3735)
  t585 = extract<23:16>(v3735)
  t586 = extract<15:8>(v3735)
  t587 = (extract<31:0>(v3922) & extract<31:0>(v3275))
  t588 = extract<63:56>(v3925)
  t589 = extract<55:48>(v3925)
  t590 = extract<47:40>(v3925)
  t591 = extract<39:32>(v3925)
  t592 = extract<31:24>(v3924)
  t593 = extract<23:16>(v3924)
  t594 = extract<15:8>(v3924)
  t595 = extract<63:56>(v4130)
  t596 = extract<55:48>(v4130)
  t597 = extract<47:40>(v4130)
  t598 = extract<39:32>(v4130)
  t599 = extract<31:24>(v4130)
  t600 = extract<23:16>(v4130)
  t601 = extract<15:8>(v4130)
  t602 = extract<63:56>(v4145)
  t603 = extract<55:48>(v4145)
  t604 = extract<47:40>(v4145)
  t605 = extract<39:32>(v4145)
  t606 = extract<31:24>(v4145)
  t607 = extract<23:16>(v4145)
  t608 = extract<15:8>(v4145)
  t609 = extract<63:56>(v4208)
  t610 = extract<55:48>(v4208)
  t611 = extract<47:40>(v4208)
  t612 = extract<39:32>(v4208)
  t613 = extract<31:24>(v4208)
  t614 = extract<23:16>(v4208)
  t615 = extract<15:8>(v4208)
  t616 = extract<31:0>(v4971)
  t617 = (v4973 & 0x1fffff)
  t618 = extract<31:24>(v4976)
  t619 = extract<23:16>(v4976)
  t620 = extract<15:8>(v4976)
  t621 = (v4993 & 0x1fffff)
  t622 = (v5004 + 0x20)
  t623 = (v5007 & 0x1fffff)
  t624 = extract<31:0>(v5035)
  t625 = (v5042 & 0x1fffff)
  t626 = extract<31:24>(v5045)
  t627 = extract<23:16>(v5045)
  t628 = extract<15:8>(v5045)
  t629 = extract<7:0>(v5045)
  t630 = (v5087 & 0x1fffff)
  t631 = (v5016 - 0x20)
  t632 = (v5087 + extract<31:0>(v5115))
  t633 = extract<31:0>(v5153)
  t634 = extract<63:56>(v5153)
  t635 = extract<55:48>(v5153)
  t636 = extract<47:40>(v5153)
  t637 = extract<39:32>(v5153)
  t638 = extract<31:24>(v5153)
  t639 = extract<23:16>(v5153)
  t640 = extract<15:8>(v5153)
  t641 = (v5160 & 0x1fffff)
  t642 = extract<31:24>(v5176)
  t643 = extract<23:16>(v5176)
  t644 = extract<15:8>(v5176)
  t645 = (v5248 & 0x1fffff)
  t646 = (v5117 & 0x1fffff)
  t647 = (extract<31:0>(v5277) & extract<31:0>(v5115))
  t648 = (v5279 + v5248)
  t649 = (v5117 | v5287)
  t650 = extract<31:0>(v5336)
  t651 = (v5296 & 0x1fffff)
  t652 = ((((v5109 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5336))
  t653 = zext<?>(v5428)
  t654 = (v5520 & 0x1fffff)
  t655 = (v5533 + 0x20)
  t656 = (v5536 & 0x1fffff)
  t657 = (v5589 & 0x1fffff)
  t658 = (v5545 - 0x20)
  t659 = (v5589 + extract<31:0>(v5623))
  t660 = extract<31:0>(v5716)
  t661 = (0x1fffff & v5718)
  t662 = (v5625 & 0x1fffff)
  t663 = (extract<31:0>(v5751) & extract<31:0>(v5623))
  t664 = (v5753 + v5718)
  t665 = (v5625 | v5761)
  t666 = (v5176 - v5727)
  t667 = (v5779 & 0x1fffff)
  t668 = ((((v5617 == 1) ? 0x1 : 0x0) & ((v5875 == 1) ? 0x1 : 0x0)) ^ ((((~(v5818) & ~(v5822)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5336)))
  t669 = zext<?>(v5893)
  t670 = extract<63:56>(v5924)
  t671 = extract<55:48>(v5924)
  t672 = extract<47:40>(v5924)
  t673 = extract<39:32>(v5924)
  t674 = extract<31:24>(v5924)
  t675 = extract<23:16>(v5924)
  t676 = extract<15:8>(v5924)
  t677 = extract<31:0>(v5465)
  t678 = extract<31:0>((v5950 + v5950))
  t679 = -((-(extract<7:0>((v5950 + v5950))) & 0x1f))
  t680 = extract<63:56>(v6128)
  t681 = extract<55:48>(v6128)
  t682 = extract<47:40>(v6128)
  t683 = extract<39:32>(v6128)
  t684 = extract<31:24>(v6128)
  t685 = extract<23:16>(v6128)
  t686 = extract<15:8>(v6128)
  t687 = (v6280 - v6287)
  t688 = (v6376 - v6383)
  t689 = ((v6398 == 1) ? 0x1 : 0x0)
  t690 = (v6472 - v6479)
  t691 = ((v6494 == 1) ? 0x1 : 0x0)
  t692 = extract<63:56>(v6566)
  t693 = extract<55:48>(v6566)
  t694 = extract<47:40>(v6566)
  t695 = extract<39:32>(v6566)
  t696 = extract<31:24>(v6566)
  t697 = extract<23:16>(v6566)
  t698 = extract<15:8>(v6566)
  t699 = extract<31:0>(v6413)
  t700 = ((((v6398 == 1) ? 0x1 : 0x0) & ((v6302 == 1) ? 0x1 : 0x0)) & ((v6494 == 1) ? 0x1 : 0x0))
  t701 = zext<?>(v6733)
  t702 = (v6761 - v6768)
  t703 = extract<31:0>(v6785)
  t704 = ((v6783 == 1) ? 0x1 : 0x0)
  t705 = (v6848 - v6855)
  t706 = ((v6863 == 1) ? 0x1 : 0x0)
  t707 = (v6938 - v6945)
  t708 = extract<31:0>(v6962)
  t709 = ((v6960 == 1) ? 0x1 : 0x0)
  t710 = ((-(zext<?>(v6049)) << 0x5) | (-(extract<7:0>((v5950 + v5950))) & 0x1f))
  t711 = extract<63:56>(v7031)
  t712 = extract<55:48>(v7031)
  t713 = extract<47:40>(v7031)
  t714 = extract<39:32>(v7031)
  t715 = extract<31:24>(v7031)
  t716 = extract<23:16>(v7031)
  t717 = extract<15:8>(v7031)
  t718 = extract<63:56>(v7879)
  t719 = extract<55:48>(v7879)
  t720 = extract<47:40>(v7879)
  t721 = extract<39:32>(v7879)
  t722 = extract<31:24>(v7879)
  t723 = extract<23:16>(v7879)
  t724 = extract<15:8>(v7879)
  t725 = extract<63:56>(v7861)
  t726 = extract<55:48>(v7861)
  t727 = extract<47:40>(v7861)
  t728 = extract<39:32>(v7861)
  t729 = extract<31:24>(v7861)
  t730 = extract<23:16>(v7861)
  t731 = extract<15:8>(v7861)
  t732 = extract<63:56>(v8033)
  t733 = extract<55:48>(v8033)
  t734 = extract<47:40>(v8033)
  t735 = extract<39:32>(v8033)
  t736 = extract<31:24>(v8033)
  t737 = extract<23:16>(v8033)
  t738 = extract<15:8>(v8033)
  t739 = extract<63:56>(v8134)
  t740 = extract<55:48>(v8134)
  t741 = extract<47:40>(v8134)
  t742 = extract<39:32>(v8134)
  t743 = extract<31:24>(v8134)
  t744 = extract<23:16>(v8134)
  t745 = extract<15:8>(v8134)
  t746 = (extract<31:0>(v8317) ^ extract<31:0>(v3506))
  t747 = extract<63:56>(v8500)
  t748 = extract<55:48>(v8500)
  t749 = extract<47:40>(v8500)
  t750 = extract<39:32>(v8500)
  t751 = extract<31:24>(v8500)
  t752 = extract<23:16>(v8500)
  t753 = extract<15:8>(v8500)
  t754 = extract<31:0>(v8587)
  t755 = ((((v6494 == 1) ? 0x1 : 0x0) & ((v6302 == 1) ? 0x1 : 0x0)) & ((v6398 == 1) ? 0x1 : 0x0))
  t756 = zext<?>(v8597)
  t757 = extract<63:56>(v8840)
  t758 = extract<55:48>(v8840)
  t759 = extract<47:40>(v8840)
  t760 = extract<39:32>(v8840)
  t761 = extract<31:24>(v8840)
  t762 = extract<23:16>(v8840)
  t763 = extract<15:8>(v8840)
  t764 = extract<63:56>(v9072)
  t765 = extract<55:48>(v9072)
  t766 = extract<47:40>(v9072)
  t767 = extract<39:32>(v9072)
  t768 = extract<31:24>(v9072)
  t769 = extract<23:16>(v9072)
  t770 = extract<15:8>(v9072)
  t771 = extract<63:56>(v9335)
  t772 = extract<55:48>(v9335)
  t773 = extract<47:40>(v9335)
  t774 = extract<39:32>(v9335)
  t775 = extract<31:24>(v9335)
  t776 = extract<23:16>(v9335)
  t777 = extract<15:8>(v9335)
  t778 = extract<63:56>(v9311)
  t779 = extract<55:48>(v9311)
  t780 = extract<47:40>(v9311)
  t781 = extract<39:32>(v9311)
  t782 = extract<31:24>(v9311)
  t783 = extract<23:16>(v9311)
  t784 = extract<15:8>(v9311)
  t785 = extract<63:56>(v9333)
  t786 = extract<55:48>(v9333)
  t787 = extract<47:40>(v9333)
  t788 = extract<39:32>(v9333)
  t789 = extract<31:24>(v9333)
  t790 = extract<23:16>(v9333)
  t791 = extract<15:8>(v9333)
  t792 = extract<63:56>(v9309)
  t793 = extract<55:48>(v9309)
  t794 = extract<47:40>(v9309)
  t795 = extract<39:32>(v9309)
  t796 = extract<31:24>(v9309)
  t797 = extract<23:16>(v9309)
  t798 = extract<15:8>(v9309)
  t799 = extract<63:56>(v9319)
  t800 = extract<55:48>(v9319)
  t801 = extract<47:40>(v9319)
  t802 = extract<39:32>(v9319)
  t803 = extract<31:24>(v9319)
  t804 = extract<23:16>(v9319)
  t805 = extract<15:8>(v9319)
  t806 = extract<63:56>(v9351)
  t807 = extract<55:48>(v9351)
  t808 = extract<47:40>(v9351)
  t809 = extract<39:32>(v9351)
  t810 = extract<31:24>(v9351)
  t811 = extract<23:16>(v9351)
  t812 = extract<15:8>(v9351)
  t813 = extract<63:56>(v9341)
  t814 = extract<55:48>(v9341)
  t815 = extract<47:40>(v9341)
  t816 = extract<39:32>(v9341)
  t817 = extract<31:24>(v9341)
  t818 = extract<23:16>(v9341)
  t819 = extract<15:8>(v9341)
  t820 = extract<63:56>(v9349)
  t821 = extract<55:48>(v9349)
  t822 = extract<47:40>(v9349)
  t823 = extract<39:32>(v9349)
  t824 = extract<31:24>(v9349)
  t825 = extract<23:16>(v9349)
  t826 = extract<15:8>(v9349)
  t827 = (extract<31:0>(v9529) * 0x7a5a3bfa)
  t828 = (v9553 ^ 0xcd6b620a)
  t829 = extract<7:0>(v9660)
  t830 = (0x2 * extract<7:0>(v9660))
  t831 = (0x3 * extract<7:0>(v9660))
  t832 = (0x4 * extract<7:0>(v9660))
  t833 = (0x5 * extract<7:0>(v9660))
  t834 = (0x6 * extract<7:0>(v9660))
  t835 = (0x7 * extract<7:0>(v9660))
  t836 = (0x8 * extract<7:0>(v9660))
  t837 = (0x9 * extract<7:0>(v9660))
  t838 = (0xa * extract<7:0>(v9660))
  t839 = (0xb * extract<7:0>(v9660))
  t840 = (0xc * extract<7:0>(v9660))
  t841 = (0xd * extract<7:0>(v9660))
  t842 = (0xe * extract<7:0>(v9660))
  t843 = (0xf * extract<7:0>(v9660))
  t844 = (0x10 * extract<7:0>(v9660))
  t845 = (0x11 * extract<7:0>(v9660))
  t846 = (0x12 * extract<7:0>(v9660))
  t847 = (0x13 * extract<7:0>(v9660))
  t848 = (0x14 * extract<7:0>(v9660))
  t849 = (0x15 * extract<7:0>(v9660))
  t850 = (0x16 * extract<7:0>(v9660))
  t851 = (0x17 * extract<7:0>(v9660))
  t852 = (0x18 * extract<7:0>(v9660))
  t853 = (0x19 * extract<7:0>(v9660))
  t854 = (0x1a * extract<7:0>(v9660))
  t855 = (0x1b * extract<7:0>(v9660))
  t856 = (0x1c * extract<7:0>(v9660))
  t857 = (0x1d * extract<7:0>(v9660))
  t858 = (0x1e * extract<7:0>(v9660))
  t859 = (0x1f * extract<7:0>(v9660))
  t860 = (0x20 * extract<7:0>(v9660))
  t861 = (0x21 * extract<7:0>(v9660))
  t862 = (0x22 * extract<7:0>(v9660))
  t863 = (0x23 * extract<7:0>(v9660))
  t864 = (0x24 * extract<7:0>(v9660))
  t865 = (0x25 * extract<7:0>(v9660))
  t866 = (0x26 * extract<7:0>(v9660))
  t867 = (0x27 * extract<7:0>(v9660))
  t868 = (0x28 * extract<7:0>(v9660))
  t869 = (0x29 * extract<7:0>(v9660))
  t870 = (0x2a * extract<7:0>(v9660))
  t871 = (0x2b * extract<7:0>(v9660))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400e5e59: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141191a93: mov rbp, rsp
    rbp = v2770;

    // 0x141191a9d: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141191aa5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141191ae7: mov r15, rsi
    r15 = v2852;

    // 0x141191b68: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141191b7a: mov rdx, rcx
    rdx = v3005;

    // 0x141191b7d: mov r9, rcx
    r9 = v3005;

    // 0x141191b80: xor rdx, rax
    rdx = t1;

    // 0x141191b83: imul rdx, rax
    rdx = t2;

    // 0x141191b87: mov rcx, rdx
    rcx = v3020;

    // 0x141191b8a: shr rcx, 0x3c
    rcx = t3;

    // 0x141191b8e: mov rsi, rdx
    rsi = v3020;

    // 0x141191b91: shr rsi, 0x20
    rsi = t4;

    // 0x141191b95: shr rsi, cl
    rsi = t5;

    // 0x141191b98: xor rsi, rdx
    rsi = t6;

    // 0x141191b9b: mov rdi, rsi
    rdi = v3049;

    // 0x141191ba8: mov r8, r9
    r8 = v3011;

    // 0x141191bab: xor r8, rsi
    r8 = t7;

    // 0x141191bae: imul r8, rsi
    r8 = t8;

    // 0x141191bb2: mov rcx, r8
    rcx = v3069;

    // 0x141191bb5: shr rcx, 0x3c
    rcx = t9;

    // 0x141191bb9: mov rdx, r8
    rdx = v3069;

    // 0x141191bbc: shr rdx, 0x20
    rdx = t10;

    // 0x141191bc0: shr rdx, cl
    rdx = t11;

    // 0x141191bc3: imul rdi, rax
    rdi = t12;

    // 0x141191bc7: xor rdx, r8
    rdx = t13;

    // 0x141191bca: imul rdx, rsi
    rdx = t14;

    // 0x141191bce: xor rdx, rdi
    rdx = t15;

    // 0x141191bd1: mov r13, rdi
    r13 = v3098;

    // 0x141191bde: mov rdi, r9
    rdi = v3011;

    // 0x141191be5: mov rsi, r9
    rsi = v3011;

    // 0x141191be8: xor rsi, rax
    rsi = t16;

    // 0x141191beb: imul rsi, rax
    rsi = t17;

    // 0x141191bef: mov rcx, rsi
    rcx = v3146;

    // 0x141191bf2: shr rcx, 0x3c
    rcx = t18;

    // 0x141191bf6: mov r8, rsi
    r8 = v3146;

    // 0x141191bf9: shr r8, 0x20
    r8 = t19;

    // 0x141191bfd: shr r8, cl
    r8 = t20;

    // 0x141191c0a: xor rcx, rdx
    rcx = t21;

    // 0x141191c0d: xor r8, rsi
    r8 = t22;

    // 0x141191c10: imul r8, rax
    r8 = t23;

    // 0x141191c14: xor r8, r13
    r8 = t24;

    // 0x141191c25: xor rdx, r8
    rdx = t25;

    // 0x141191c3c: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141191c4f: imul rax, rsi
    rax = t26;

    // 0x141191c56: or rdx, rcx
    rdx = t27;

    // 0x141191c59: sete r9b
    r9 = t28;

    // 0x141191c67: mov rsi, rdi
    rsi = v3124;

    // 0x141191c6a: xor rsi, rdx
    rsi = t29;

    // 0x141191c6d: imul rsi, rdx
    rsi = t30;

    // 0x141191c71: mov rcx, rsi
    rcx = v3288;

    // 0x141191c74: shr rcx, 0x3c
    rcx = t31;

    // 0x141191c78: mov r8, rsi
    r8 = v3288;

    // 0x141191c7b: shr r8, 0x20
    r8 = t32;

    // 0x141191c7f: shr r8, cl
    r8 = t33;

    // 0x141191c82: xor r8, rsi
    r8 = t34;

    // 0x141191c85: imul r8, rdx
    r8 = t35;

    // 0x141191c89: xor r8, r13
    r8 = t36;

    // 0x141191c9b: sete dl
    rdx = t37;

    // 0x141191cb9: mov r13, rax
    r13 = v3257;

    // 0x141191cc0: xor rax, rsi
    rax = t38;

    // 0x141191cc3: imul rax, rsi
    rax = t39;

    // 0x141191cc7: mov rcx, rax
    rcx = v3396;

    // 0x141191cca: shr rcx, 0x3c
    rcx = t40;

    // 0x141191cce: mov r8, rax
    r8 = v3396;

    // 0x141191cd1: shr r8, 0x20
    r8 = t41;

    // 0x141191cd5: shr r8, cl
    r8 = t42;

    // 0x141191ce5: mov rdx, rcx
    rdx = v3427;

    // 0x141191ce8: xor r8, rax
    r8 = t43;

    // 0x141191ceb: imul r8, rsi
    r8 = t44;

    // 0x141191d00: mov rsi, r13
    rsi = v3376;

    // 0x141191d03: xor rsi, rdi
    rsi = t45;

    // 0x141191d06: imul rsi, rdi
    rsi = t46;

    // 0x141191d0a: mov rcx, rsi
    rcx = v3470;

    // 0x141191d0d: shr rcx, 0x3c
    rcx = t47;

    // 0x141191d11: mov rax, rsi
    rax = v3470;

    // 0x141191d14: shr rax, 0x20
    rax = t48;

    // 0x141191d18: shr rax, cl
    rax = t49;

    // 0x141191d1b: xor rax, rsi
    rax = t50;

    // 0x141191d1e: imul rax, rdi
    rax = t51;

    // 0x141191d29: xor r8, rax
    r8 = t52;

    // 0x141191d36: xor rax, r8
    rax = t53;

    // 0x141191d4a: xor rdx, qword ptr [r12 + 0x158]
    rdx = t54;

    // 0x141191d59: add rax, r10
    rax = t55;

    // 0x141191d6d: imul rcx, rax
    rcx = t56;

    // 0x141191d71: add rcx, qword ptr [r12 + 0x48]
    rcx = t57;

    // 0x141191d7d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141191d88: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141191d94: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141191da0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141191daf: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141191dbe: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141191dcd: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141191dd9: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141191e06: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141191e15: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141191e1d: mov rax, qword ptr [rbp - 0xe0]
    rax = v2919;

    // 0x141191e37: mov r11, qword ptr [rbp - 0x18]
    r11 = v2871;

    // 0x141191e3b: mov rdx, r11
    rdx = v3780;

    // 0x141191e55: add rcx, rsi
    rcx = v3806;

    // 0x141191e62: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3224;

    // 0x141191e8e: mov rdx, r11
    rdx = v3780;

    // 0x141191e91: mov rax, r11
    rax = v3780;

    // 0x141191eab: add rcx, rsi
    rcx = v3893;

    // 0x141191ebc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3352;

    // 0x141191ec0: and r11d, r9d
    r11 = t58;

    // 0x141191ed4: mov rsi, rax
    rsi = v3869;

    // 0x141191eee: add r9, rcx
    r9 = v3976;

    // 0x141191efe: mov rax, rsi
    rax = v3952;

    // 0x141191f18: mov rax, r10
    rax = v2792;

    // 0x141191f22: add rdx, rcx
    rdx = v4025;

    // 0x141191f32: mov rcx, rsi
    rcx = v3952;

    // 0x141191f45: mov r13, rsi
    r13 = v4075;

    // 0x141191f5c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3242;

    // 0x141191f60: sub rsi, rbx
    rsi = t59;

    // 0x141191f6d: lea rbx, [rsi + r10]
    rbx = t60;

    // 0x141191f71: imul rbx, r11
    rbx = t61;

    // 0x141191f7c: sub rsi, rbx
    rsi = t62;

    // 0x141191f8d: add r11, rsi
    r11 = t63;

    // 0x141191f9b: sub r10, r11
    r10 = v4126;

    // 0x141191fa5: add r8, r10
    r8 = t64;

    // 0x141192026: mov r12, rax
    r12 = v4344;

    // 0x141192029: xor r12, r15
    r12 = v4346;

    // 0x141192030: mov rcx, r12
    rcx = v4368;

    // 0x141192037: mov r8, r12
    r8 = v4368;

    // 0x14119205f: mov r15, rax
    r15 = v4344;

    // 0x141192062: xor r15, r14
    r15 = v4418;

    // 0x141192069: mov rcx, r15
    rcx = v4429;

    // 0x141192070: mov r12, r15
    r12 = v4429;

    // 0x1411920a9: mov r14, rax
    r14 = v4344;

    // 0x1411920b0: xor r14, r8
    r14 = v4502;

    // 0x1411920b7: mov rcx, r14
    rcx = v4524;

    // 0x1411920be: mov r15, r14
    r15 = v4524;

    // 0x1411920f7: mov r14, rsi
    r14 = v4608;

    // 0x14119210b: xor rax, rsi
    rax = v4623;

    // 0x141192112: mov rcx, rax
    rcx = v4632;

    // 0x141192119: mov r9, rax
    r9 = v4632;

    // 0x141192120: shr r9, cl
    r9 = v4647;

    // 0x14119215c: mov r8, qword ptr [rbp - 0x10]
    r8 = v4272;

    // 0x141192160: sub r10, r8
    r10 = v4723;

    // 0x14119217c: imul r11, rax
    r11 = v4399;

    // 0x141192183: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2792;

    // 0x14119218d: add rdi, r8
    rdi = v4785;

    // 0x141192190: mov r8, qword ptr [rbp - 0x88]
    r8 = v4304;

    // 0x14119219b: add rdi, rdx
    rdi = v4793;

    // 0x1411921a8: mov r13, qword ptr [rbp - 0x38]
    r13 = v2794;

    // 0x1411921e4: add rcx, rdx
    rcx = v4863;

    // 0x141192202: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2871;

    // 0x141192216: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2822;

    // 0x14119221d: or rcx, r8
    rcx = v4925;

    // 0x141192224: imul rdx, rcx
    rdx = v4917;

    // 0x141192241: mov r13, qword ptr [rbp - 0x28]
    r13 = v3257;

    // 0x141192245: mov eax, r13d
    rax = t65;

    // 0x141192248: and eax, ebx
    rax = t66;

    // 0x14119224a: mov edi, eax
    rdi = t66;

    // 0x14119224f: lea ecx, [r10 + r13]
    rcx = t67;

    // 0x141192253: and ecx, ebx
    rcx = t68;

    // 0x141192255: lea edx, [r10 + r13]
    rdx = t69;

    // 0x141192259: add edx, 0x20
    rdx = t70;

    // 0x14119225c: and edx, ebx
    rdx = t71;

    // 0x14119225e: mov rax, r10
    rax = v4967;

    // 0x141192265: mov r12, r13
    r12 = v4971;

    // 0x141192268: shr r12, 0x15
    r12 = t72;

    // 0x14119226c: mov esi, r12d
    rsi = t73;

    // 0x14119226f: and esi, ebx
    rsi = t74;

    // 0x141192271: mov r15d, esi
    r15 = t74;

    // 0x141192283: lea r9d, [rax + r12]
    r9 = t75;

    // 0x141192287: mov ecx, r9d
    rcx = t75;

    // 0x14119228a: and ecx, ebx
    rcx = t76;

    // 0x141192292: setb r8b
    r8 = t77;

    // 0x141192296: add r9d, r8d
    r9 = t78;

    // 0x141192299: mov rdi, r9
    rdi = v5118;

    // 0x14119229c: shl rdi, 0x15
    rdi = t79;

    // 0x1411922a0: or rdx, rdi
    rdx = t80;

    // 0x1411922a3: mov rbx, r10
    rbx = v4967;

    // 0x1411922aa: mov r11, r13
    r11 = v4971;

    // 0x1411922ad: shr r11, 0x2a
    r11 = t81;

    // 0x1411922b1: mov esi, r11d
    rsi = t82;

    // 0x1411922bd: and esi, edi
    rsi = t83;

    // 0x1411922df: lea r15d, [rcx + r11]
    r15 = t84;

    // 0x1411922e3: mov ebx, r15d
    rbx = t84;

    // 0x1411922eb: and ebx, eax
    rbx = t85;

    // 0x1411922f6: sete al
    rax = t86;

    // 0x1411922f9: and eax, r8d
    rax = t87;

    // 0x1411922fc: add eax, r15d
    rax = t88;

    // 0x1411922ff: or r9d, eax
    r9 = t89;

    // 0x141192302: shl rax, 0x2a
    rax = t90;

    // 0x141192310: and rdx, r11
    rdx = t91;

    // 0x141192313: or rdx, rax
    rdx = t92;

    // 0x14119231a: mov r15, r13
    r15 = v4971;

    // 0x14119231d: shr r15, 0x3f
    r15 = t93;

    // 0x141192321: xor r10d, r15d
    r10 = t94;

    // 0x141192327: seta al
    rax = t95;

    // 0x14119233e: xor cl, r10b
    rcx = t96;

    // 0x141192348: sete al
    rax = t97;

    // 0x14119234b: and r8b, al
    r8 = t98;

    // 0x14119234e: xor r8b, cl
    r8 = t99;

    // 0x141192351: movzx eax, r8b
    rax = t100;

    // 0x141192355: shl rax, 0x3f
    rax = t101;

    // 0x141192359: btr rdx, 0x3f
    rdx = t102;

    // 0x14119235e: or rdx, rax
    rdx = t103;

    // 0x141192368: sub rax, rdx
    rax = t104;

    // 0x14119236b: mov r14, qword ptr [rbp - 0x60]
    r14 = v4927;

    // 0x14119236f: imul rax, r14
    rax = v5451;

    // 0x141192373: mov al, byte ptr [rax + rdx]
    rax = t105;

    // 0x141192384: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2871;

    // 0x141192398: imul rdx, r14
    rdx = v5488;

    // 0x1411923b4: lea ecx, [r8 + r13]
    rcx = t106;

    // 0x1411923bd: and ecx, esi
    rcx = t107;

    // 0x1411923bf: lea edi, [r8 + r13]
    rdi = t108;

    // 0x1411923c3: add edi, 0x20
    rdi = t109;

    // 0x1411923c6: and edi, esi
    rdi = t110;

    // 0x1411923ce: mov r9, r8
    r9 = v5518;

    // 0x1411923e0: add r12d, r9d
    r12 = t111;

    // 0x1411923e3: mov ebx, r12d
    rbx = t111;

    // 0x1411923e6: and ebx, r11d
    rbx = t112;

    // 0x1411923ee: setb cl
    rcx = t113;

    // 0x1411923f1: add r12d, ecx
    r12 = t114;

    // 0x1411923f4: mov rsi, r12
    rsi = v5626;

    // 0x1411923f7: shl rsi, 0x15
    rsi = t115;

    // 0x1411923fb: or rdi, rsi
    rdi = t116;

    // 0x1411923fe: mov r10, r8
    r10 = v5518;

    // 0x141192426: mov r10, qword ptr [rbp - 0x58]
    r10 = v5153;

    // 0x14119242a: add r10d, r9d
    r10 = t117;

    // 0x14119242d: and r11d, r10d
    r11 = t118;

    // 0x141192430: mov r13, r10
    r13 = v5719;

    // 0x14119243d: sete r10b
    r10 = t119;

    // 0x141192441: and r10d, ecx
    r10 = t120;

    // 0x141192444: add r10d, r13d
    r10 = t121;

    // 0x141192451: and rdi, r13
    rdi = t122;

    // 0x141192454: or r12d, r10d
    r12 = t123;

    // 0x141192457: shl r10, 0x2a
    r10 = t124;

    // 0x14119245b: or rdi, r10
    rdi = t125;

    // 0x141192462: xor r8d, r15d
    r8 = t126;

    // 0x141192469: seta r10b
    r10 = t127;

    // 0x14119247f: or dl, r10b
    rdx = t128;

    // 0x141192482: xor dl, r8b
    rdx = t129;

    // 0x14119248c: sete bl
    rbx = t130;

    // 0x14119248f: and cl, bl
    rcx = t131;

    // 0x141192491: xor cl, dl
    rcx = t132;

    // 0x141192493: movzx ecx, cl
    rcx = t133;

    // 0x141192496: shl rcx, 0x3f
    rcx = t134;

    // 0x14119249a: btr rdi, 0x3f
    rdi = t135;

    // 0x14119249f: or rdi, rcx
    rdi = t136;

    // 0x1411924a9: sub rcx, rdi
    rcx = t137;

    // 0x1411924ac: imul rcx, r14
    rcx = v5916;

    // 0x1411924ca: mov ecx, eax
    rcx = t138;

    // 0x1411924cc: and cl, sil
    rcx = t139;

    // 0x1411924cf: lea edx, [rax + rsi]
    rdx = t140;

    // 0x1411924d2: mov r8, rsi
    r8 = v5943;

    // 0x1411924d9: mov ebx, edx
    rbx = t140;

    // 0x1411924db: lea esi, [rcx + rcx]
    rsi = t141;

    // 0x1411924de: sub dl, sil
    rdx = t142;

    // 0x1411924e1: mov esi, eax
    rsi = t143;

    // 0x1411924e3: and sil, 0x1f
    rsi = t144;

    // 0x1411924e7: and bl, 0x1f
    rbx = t145;

    // 0x1411924ea: shr al, 5
    rax = t105;

    // 0x1411924f1: shr cl, 4
    rcx = t139;

    // 0x1411924fa: and dl, 0x1f
    rdx = t146;

    // 0x1411924ff: sbb r8b, cl
    r8 = t147;

    // 0x141192502: shl r8b, 5
    r8 = t148;

    // 0x141192510: mov r9, qword ptr [rbp - 0x70]
    r9 = v3011;

    // 0x141192514: xor r9, rax
    r9 = t149;

    // 0x141192517: imul r9, rax
    r9 = t150;

    // 0x14119251b: mov rcx, r9
    rcx = v6081;

    // 0x14119251e: shr rcx, 0x3c
    rcx = t151;

    // 0x141192522: mov rsi, r9
    rsi = v6081;

    // 0x141192525: shr rsi, 0x20
    rsi = t152;

    // 0x141192529: shr rsi, cl
    rsi = t153;

    // 0x14119252c: or r8b, dl
    r8 = t154;

    // 0x14119252f: xor rsi, r9
    rsi = t155;

    // 0x141192532: imul rsi, rax
    rsi = t156;

    // 0x141192536: xor rsi, qword ptr [rbp - 0x78]
    rsi = t157;

    // 0x14119253a: mov rbx, rsi
    rbx = v6128;

    // 0x14119254b: mov r14, qword ptr [rbp - 0x28]
    r14 = v3257;

    // 0x14119254f: mov rsi, r14
    rsi = v6150;

    // 0x141192552: xor rsi, rdx
    rsi = t158;

    // 0x141192555: imul rsi, rdx
    rsi = t159;

    // 0x141192559: mov rcx, rsi
    rcx = v6161;

    // 0x14119255c: shr rcx, 0x3c
    rcx = t160;

    // 0x141192560: mov r9, rsi
    r9 = v6161;

    // 0x141192563: shr r9, 0x20
    r9 = t161;

    // 0x141192567: shr r9, cl
    r9 = t162;

    // 0x141192574: mov r11, r14
    r11 = v6150;

    // 0x141192577: xor r11, r10
    r11 = t163;

    // 0x14119257a: imul r11, r10
    r11 = t164;

    // 0x14119257e: mov rcx, r11
    rcx = v6201;

    // 0x141192581: shr rcx, 0x3c
    rcx = t165;

    // 0x141192585: mov rax, r11
    rax = v6201;

    // 0x141192588: shr rax, 0x20
    rax = t166;

    // 0x14119258c: shr rax, cl
    rax = t167;

    // 0x14119258f: xor r9, rsi
    r9 = t168;

    // 0x141192592: imul r9, rdx
    r9 = t169;

    // 0x141192596: xor rax, r11
    rax = t170;

    // 0x141192599: imul rax, r10
    rax = t171;

    // 0x1411925a7: add rdx, rbx
    rdx = t172;

    // 0x1411925aa: imul rdx, qword ptr [rbp - 0x40]
    rdx = t173;

    // 0x1411925b9: sub rsi, rdx
    rsi = t174;

    // 0x1411925c4: xor r9, rax
    r9 = t175;

    // 0x1411925d7: setne r10b
    r10 = t176;

    // 0x1411925e2: sete r15b
    r15 = t177;

    // 0x1411925f4: mov r10, r14
    r10 = v6150;

    // 0x1411925f7: mov rbx, r14
    rbx = v6150;

    // 0x1411925fa: xor r10, r9
    r10 = t178;

    // 0x1411925fd: imul r10, r9
    r10 = t179;

    // 0x141192601: mov rcx, r10
    rcx = v6336;

    // 0x141192604: shr rcx, 0x3c
    rcx = t180;

    // 0x141192608: mov r11, r10
    r11 = v6336;

    // 0x14119260b: shr r11, 0x20
    r11 = t181;

    // 0x14119260f: shr r11, cl
    r11 = t182;

    // 0x141192612: xor r11, r10
    r11 = t183;

    // 0x141192615: imul r11, r9
    r11 = t184;

    // 0x141192619: xor r11, rax
    r11 = t185;

    // 0x14119262c: setne r9b
    r9 = t186;

    // 0x141192637: sete r14b
    r14 = t187;

    // 0x141192649: mov r10, rbx
    r10 = v6327;

    // 0x14119264c: mov r12, rbx
    r12 = v6327;

    // 0x14119264f: xor r10, r9
    r10 = t188;

    // 0x141192652: imul r10, r9
    r10 = t189;

    // 0x141192656: mov rcx, r10
    rcx = v6432;

    // 0x141192659: shr rcx, 0x3c
    rcx = t190;

    // 0x14119265d: mov r11, r10
    r11 = v6432;

    // 0x141192660: shr r11, 0x20
    r11 = t191;

    // 0x141192664: shr r11, cl
    r11 = t192;

    // 0x141192667: xor r11, r10
    r11 = t193;

    // 0x14119266a: imul r11, r9
    r11 = t194;

    // 0x14119266e: xor r11, rax
    r11 = t195;

    // 0x141192681: setne r9b
    r9 = t196;

    // 0x14119268c: sete bl
    rbx = t197;

    // 0x14119269c: mov r10, r12
    r10 = v6423;

    // 0x14119269f: xor r10, r9
    r10 = t198;

    // 0x1411926a2: imul r10, r9
    r10 = t199;

    // 0x1411926a6: mov rcx, r10
    rcx = v6526;

    // 0x1411926a9: shr rcx, 0x3c
    rcx = t200;

    // 0x1411926ad: mov r11, r10
    r11 = v6526;

    // 0x1411926b0: shr r11, 0x20
    r11 = t201;

    // 0x1411926b4: shr r11, cl
    r11 = t202;

    // 0x1411926b7: xor r11, r10
    r11 = t203;

    // 0x1411926ba: imul r11, r9
    r11 = t204;

    // 0x1411926be: xor r11, rax
    r11 = t205;

    // 0x1411926c5: add rsi, rdx
    rsi = v6262;

    // 0x1411926c8: mov rax, r11
    rax = v6566;

    // 0x1411926cb: sub rax, rsi
    rax = t206;

    // 0x1411926d8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3683;

    // 0x1411926dc: mov r11, r12
    r11 = v6604;

    // 0x1411926df: xor r11, r10
    r11 = t207;

    // 0x1411926e2: imul r11, r10
    r11 = t208;

    // 0x1411926e6: mov rcx, r11
    rcx = v6615;

    // 0x1411926e9: shr rcx, 0x3c
    rcx = t209;

    // 0x1411926ed: mov rdx, r11
    rdx = v6615;

    // 0x1411926f0: shr rdx, 0x20
    rdx = t210;

    // 0x1411926f4: shr rdx, cl
    rdx = t211;

    // 0x141192701: add r13, rax
    r13 = t212;

    // 0x141192704: xor rdx, r11
    rdx = t213;

    // 0x141192707: imul rdx, r10
    rdx = t214;

    // 0x141192715: mov r10, r12
    r10 = v6604;

    // 0x141192718: xor r10, rax
    r10 = t215;

    // 0x14119271b: imul r10, rax
    r10 = t216;

    // 0x14119271f: mov rcx, r10
    rcx = v6676;

    // 0x141192722: shr rcx, 0x3c
    rcx = t217;

    // 0x141192726: mov r11, r10
    r11 = v6676;

    // 0x141192729: shr r11, 0x20
    r11 = t218;

    // 0x14119272d: shr r11, cl
    r11 = t219;

    // 0x141192730: xor r11, r10
    r11 = t220;

    // 0x141192733: imul r11, rax
    r11 = t221;

    // 0x141192737: mov eax, r14d
    rax = t222;

    // 0x14119273a: and al, r15b
    rax = t223;

    // 0x14119273d: and al, bl
    rax = t224;

    // 0x14119273f: movzx eax, al
    rax = t225;

    // 0x141192742: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2854;

    // 0x141192753: xor r11, rdx
    r11 = t226;

    // 0x141192765: sete cl
    rcx = t227;

    // 0x141192768: mov r15d, ecx
    r15 = t228;

    // 0x14119277b: mov r10, r12
    r10 = v6604;

    // 0x14119277e: xor r10, rax
    r10 = t229;

    // 0x141192781: imul r10, rax
    r10 = t230;

    // 0x141192785: mov rcx, r10
    rcx = v6808;

    // 0x141192788: shr rcx, 0x3c
    rcx = t231;

    // 0x14119278c: mov r11, r10
    r11 = v6808;

    // 0x14119278f: shr r11, 0x20
    r11 = t232;

    // 0x141192793: shr r11, cl
    r11 = t233;

    // 0x141192796: xor r11, r10
    r11 = t234;

    // 0x141192799: imul r11, rax
    r11 = t235;

    // 0x14119279d: xor r11, rdx
    r11 = t236;

    // 0x1411927ad: sete al
    rax = t237;

    // 0x1411927bd: mov r10, r12
    r10 = v6604;

    // 0x1411927c0: xor r10, r11
    r10 = t238;

    // 0x1411927c3: imul r10, r11
    r10 = t239;

    // 0x1411927c7: mov rcx, r10
    rcx = v6882;

    // 0x1411927ca: shr rcx, 0x3c
    rcx = t240;

    // 0x1411927ce: mov r14, r10
    r14 = v6882;

    // 0x1411927d1: shr r14, 0x20
    r14 = t241;

    // 0x1411927d5: shr r14, cl
    r14 = t242;

    // 0x1411927d8: xor r14, r10
    r14 = t243;

    // 0x1411927db: imul r14, r11
    r14 = t244;

    // 0x1411927df: mov r11d, r15d
    r11 = t228;

    // 0x1411927e2: and r11b, al
    r11 = t245;

    // 0x1411927e5: and r11b, bl
    r11 = t246;

    // 0x1411927e8: xor r14, rdx
    r14 = t247;

    // 0x1411927fa: sete al
    rax = t248;

    // 0x1411927fd: mov r9d, eax
    r9 = t249;

    // 0x141192810: mov rax, r12
    rax = v6604;

    // 0x141192813: xor rax, r10
    rax = t250;

    // 0x141192816: imul rax, r10
    rax = t251;

    // 0x14119281a: mov rcx, rax
    rcx = v6985;

    // 0x14119281d: shr rcx, 0x3c
    rcx = t252;

    // 0x141192821: mov rbx, rax
    rbx = v6985;

    // 0x141192824: shr rbx, 0x20
    rbx = t253;

    // 0x141192828: shr rbx, cl
    rbx = t254;

    // 0x14119282b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5924;

    // 0x141192833: xor rbx, rax
    rbx = t255;

    // 0x141192836: imul rbx, r10
    rbx = t256;

    // 0x14119283a: xor rbx, rdx
    rbx = t257;

    // 0x141192841: add r13, rsi
    r13 = v6584;

    // 0x141192844: mov rsi, rbx
    rsi = v7031;

    // 0x141192847: sub rsi, r13
    rsi = t258;

    // 0x141192854: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3631;

    // 0x14119285b: mov r10, rbx
    r10 = v7069;

    // 0x14119285e: xor r10, r8
    r10 = t259;

    // 0x141192861: imul r10, r8
    r10 = t260;

    // 0x141192865: mov rcx, r10
    rcx = v7080;

    // 0x141192868: shr rcx, 0x3c
    rcx = t261;

    // 0x14119286c: mov rdi, r10
    rdi = v7080;

    // 0x14119286f: shr rdi, 0x20
    rdi = t262;

    // 0x141192873: shr rdi, cl
    rdi = t263;

    // 0x141192880: add rdx, rsi
    rdx = t264;

    // 0x141192883: xor rdi, r10
    rdi = t265;

    // 0x141192886: imul rdi, r8
    rdi = t266;

    // 0x141192894: mov r10, rbx
    r10 = v7069;

    // 0x141192897: xor r10, rsi
    r10 = t267;

    // 0x14119289a: imul r10, rsi
    r10 = t268;

    // 0x14119289e: mov rcx, r10
    rcx = v7141;

    // 0x1411928a1: shr rcx, 0x3c
    rcx = t269;

    // 0x1411928a5: mov r8, r10
    r8 = v7141;

    // 0x1411928a8: shr r8, 0x20
    r8 = t270;

    // 0x1411928ac: shr r8, cl
    r8 = t271;

    // 0x1411928af: xor r8, r10
    r8 = t272;

    // 0x1411928b2: imul r8, rsi
    r8 = t273;

    // 0x1411928b6: xor rdi, r8
    rdi = t274;

    // 0x1411928c3: xor rsi, rdi
    rsi = t275;

    // 0x1411928d0: mov r15, rbx
    r15 = v7069;

    // 0x1411928d3: xor r15, r10
    r15 = t276;

    // 0x1411928d6: imul r15, r10
    r15 = t277;

    // 0x1411928da: mov rcx, r15
    rcx = v7208;

    // 0x1411928dd: shr rcx, 0x3c
    rcx = t278;

    // 0x1411928e1: mov rdi, r15
    rdi = v7208;

    // 0x1411928e4: shr rdi, 0x20
    rdi = t279;

    // 0x1411928e8: shr rdi, cl
    rdi = t280;

    // 0x1411928eb: xor rdi, r15
    rdi = t281;

    // 0x1411928ee: imul rdi, r10
    rdi = t282;

    // 0x1411928f2: xor rdi, r8
    rdi = t283;

    // 0x1411928ff: mov r15, rbx
    r15 = v7069;

    // 0x141192902: xor r15, r10
    r15 = t284;

    // 0x141192905: imul r15, r10
    r15 = t285;

    // 0x141192909: mov rcx, r15
    rcx = v7266;

    // 0x14119290c: shr rcx, 0x3c
    rcx = t286;

    // 0x141192910: mov r12, r15
    r12 = v7266;

    // 0x141192913: shr r12, 0x20
    r12 = t287;

    // 0x141192917: shr r12, cl
    r12 = t288;

    // 0x141192924: xor rcx, rdi
    rcx = t289;

    // 0x141192927: or rcx, rsi
    rcx = t290;

    // 0x14119292a: xor r12, r15
    r12 = t291;

    // 0x14119292d: imul r12, r10
    r12 = t292;

    // 0x141192931: xor r12, r8
    r12 = t293;

    // 0x14119293e: xor rdi, r12
    rdi = t294;

    // 0x141192950: mov r14, qword ptr [rbp - 0x88]
    r14 = v4304;

    // 0x14119295e: lea rsi, [rdx + r13]
    rsi = v7049;

    // 0x14119296c: sub r10, rsi
    r10 = t295;

    // 0x14119297e: or rdi, rcx
    rdi = t296;

    // 0x141192981: sete r9b
    r9 = t297;

    // 0x14119298f: xor rbx, r15
    rbx = t298;

    // 0x141192992: imul rbx, r15
    rbx = t299;

    // 0x141192996: mov rcx, rbx
    rcx = v7427;

    // 0x141192999: shr rcx, 0x3c
    rcx = t300;

    // 0x14119299d: mov r11, rbx
    r11 = v7427;

    // 0x1411929a0: shr r11, 0x20
    r11 = t301;

    // 0x1411929a4: shr r11, cl
    r11 = t302;

    // 0x1411929a7: xor r11, rbx
    r11 = t303;

    // 0x1411929aa: imul r11, r15
    r11 = t304;

    // 0x1411929ae: xor r11, r8
    r11 = t305;

    // 0x1411929b1: mov rcx, r11
    rcx = v7467;

    // 0x1411929b4: sub rcx, r13
    rcx = t306;

    // 0x1411929b7: sub rcx, rdx
    rcx = v7476;

    // 0x1411929ba: sub rcx, r10
    rcx = v7484;

    // 0x1411929c7: add r15, rcx
    r15 = t307;

    // 0x1411929d4: mov rax, qword ptr [rbp - 0x50]
    rax = v4344;

    // 0x1411929d8: xor rax, r12
    rax = v7510;

    // 0x1411929df: mov rcx, rax
    rcx = v7521;

    // 0x1411929e6: mov rdi, rax
    rdi = v7521;

    // 0x1411929ff: mov rcx, rdi
    rcx = v7561;

    // 0x141192a02: sub rcx, r13
    rcx = t308;

    // 0x141192a05: sub rcx, rdx
    rcx = v7581;

    // 0x141192a08: mov rdi, r14
    rdi = v7362;

    // 0x141192a12: mov r14, r9
    r14 = v7599;

    // 0x141192a19: sub rcx, r10
    rcx = v7589;

    // 0x141192a1c: sub rcx, r15
    rcx = v7623;

    // 0x141192a29: add rdx, rcx
    rdx = t309;

    // 0x141192a2c: add rsi, qword ptr [rbp - 0xf0]
    rsi = t310;

    // 0x141192a33: add rsi, r10
    rsi = v7649;

    // 0x141192a36: add rsi, r15
    rsi = v7657;

    // 0x141192a39: mov r8, qword ptr [rbp - 0x90]
    r8 = v4753;

    // 0x141192a4e: add rsi, rdx
    rsi = v7665;

    // 0x141192a51: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4189;

    // 0x141192a58: mov r9, qword ptr [rbp - 0x28]
    r9 = v3257;

    // 0x141192a5c: add r9, rdi
    r9 = t311;

    // 0x141192a5f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3224;

    // 0x141192a66: sub r9, rax
    r9 = t312;

    // 0x141192a69: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4208;

    // 0x141192a70: sub rcx, rax
    rcx = t313;

    // 0x141192a73: add rdi, qword ptr [rbp - 0x30]
    rdi = t314;

    // 0x141192a77: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4130;

    // 0x141192a7e: sub r9, rdx
    r9 = t315;

    // 0x141192a81: mov rax, rcx
    rax = v7729;

    // 0x141192a84: sub rax, rdx
    rax = t316;

    // 0x141192a87: mov rcx, rdx
    rcx = v7745;

    // 0x141192a8a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3826;

    // 0x141192a91: add rdx, rcx
    rdx = v7765;

    // 0x141192a94: add rdx, qword ptr [rbp - 0x138]
    rdx = v7769;

    // 0x141192a9b: mov r13, qword ptr [rbp - 0x10]
    r13 = v7340;

    // 0x141192a9f: mov rcx, r13
    rcx = v7785;

    // 0x141192aa2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6739;

    // 0x141192aa6: or rcx, r10
    rcx = v7789;

    // 0x141192aad: sub rax, r9
    rax = v7757;

    // 0x141192ab0: sub rdi, r9
    rdi = v7737;

    // 0x141192ab3: add rdx, r9
    rdx = v7777;

    // 0x141192ab6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7385;

    // 0x141192abe: sub rdi, rax
    rdi = v7810;

    // 0x141192ac1: add rdx, rax
    rdx = v7818;

    // 0x141192ac4: or r8, r14
    r8 = v7610;

    // 0x141192ac7: mov rax, rdi
    rax = v7832;

    // 0x141192ace: add rdx, rax
    rdx = v7840;

    // 0x141192adb: add rax, rsi
    rax = t317;

    // 0x141192ade: add rax, 0x95512
    rax = t318;

    // 0x141192ae8: mov r14, qword ptr [rbp - 0x128]
    r14 = v2673;

    // 0x141192af6: mov rax, qword ptr [rbp - 0x158]
    rax = v3543;

    // 0x141192afd: mov r9, qword ptr [rbp - 0x148]
    r9 = v3618;

    // 0x141192b04: sub r9, rax
    r9 = t319;

    // 0x141192b07: mov r10, qword ptr [rbp - 0x98]
    r10 = v4098;

    // 0x141192b0e: or rcx, r10
    rcx = v7934;

    // 0x141192b11: mov rdi, rcx
    rdi = v7936;

    // 0x141192b14: or rdi, qword ptr [rbp - 0x40]
    rdi = v3925;

    // 0x141192b18: mov rdx, rdi
    rdx = v7945;

    // 0x141192b1b: imul rdx, r9
    rdx = t320;

    // 0x141192b29: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x141192b30: sub r15, rax
    r15 = t321;

    // 0x141192b33: sub r15, rdx
    r15 = t322;

    // 0x141192b40: add r12, r15
    r12 = t323;

    // 0x141192b43: lea r15, [rdx + rax]
    r15 = t324;

    // 0x141192b47: mov rax, r9
    rax = v7926;

    // 0x141192b4a: sub rax, rdx
    rax = t325;

    // 0x141192b4d: mov r9, rbx
    r9 = v7826;

    // 0x141192b54: add r15, r12
    r15 = v7995;

    // 0x141192b57: sub rax, r12
    rax = v7999;

    // 0x141192b5e: add rax, r15
    rax = v8013;

    // 0x141192b6f: add rdx, qword ptr [rbp - 0x168]
    rdx = t326;

    // 0x141192b76: mov rbx, qword ptr [rbp - 0x100]
    rbx = v6496;

    // 0x141192b7d: or rbx, qword ptr [rbp - 0x110]
    rbx = t327;

    // 0x141192b84: mov rax, qword ptr [rbp - 0x108]
    rax = v6400;

    // 0x141192b8b: or rax, rbx
    rax = t328;

    // 0x141192b8e: or rax, r8
    rax = v8073;

    // 0x141192b91: mov rbx, rax
    rbx = v8080;

    // 0x141192b94: mov rax, qword ptr [rbp - 0xe8]
    rax = v2822;

    // 0x141192b9b: or rax, r9
    rax = v8089;

    // 0x141192b9e: or rax, r13
    rax = v8091;

    // 0x141192ba1: or rax, rbx
    rax = t329;

    // 0x141192ba4: mov rbx, rax
    rbx = v8105;

    // 0x141192bb1: imul r15, qword ptr [rbp - 0x170]
    r15 = t330;

    // 0x141192bc3: add r12, r15
    r12 = t331;

    // 0x141192bc6: imul rdx, rax
    rdx = t332;

    // 0x141192bca: add r12, rdx
    r12 = t333;

    // 0x141192bde: mov rax, qword ptr [rbp - 0x178]
    rax = v3657;

    // 0x141192be5: sub rax, rdx
    rax = t334;

    // 0x141192bf2: add rax, r15
    rax = t335;

    // 0x141192bf9: mov r13, qword ptr [rbp - 0x160]
    r13 = v3696;

    // 0x141192c00: mov r12, r13
    r12 = v8186;

    // 0x141192c03: sub r12, rcx
    r12 = v8188;

    // 0x141192c06: sub r12, rdx
    r12 = t336;

    // 0x141192c09: add r12, r15
    r12 = t337;

    // 0x141192c10: sub rax, r12
    rax = v8174;

    // 0x141192c13: sub rax, rcx
    rax = v8218;

    // 0x141192c16: add rcx, rdx
    rcx = v8155;

    // 0x141192c19: add rcx, r12
    rcx = v8234;

    // 0x141192c35: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5943;

    // 0x141192c3f: add rdx, rax
    rdx = v8252;

    // 0x141192c57: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3444;

    // 0x141192c5e: xor ecx, dword ptr [rbp - 0x180]
    rcx = t338;

    // 0x141192c64: xor cl, 0xf4
    rcx = t339;

    // 0x141192c67: add cl, 0x1a
    rcx = t340;

    // 0x141192c6a: mov rax, rsi
    rax = v8281;

    // 0x141192c7d: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3670;

    // 0x141192c84: sub rdx, r15
    rdx = v8313;

    // 0x141192c8b: sub rcx, r15
    rcx = v8353;

    // 0x141192c8e: sub rcx, rdx
    rcx = v8371;

    // 0x141192c96: add rcx, rdx
    rcx = v8367;

    // 0x141192cab: sub r15, rcx
    r15 = v8403;

    // 0x141192cb3: add rdx, r15
    rdx = v8415;

    // 0x141192cb6: add r15, rcx
    r15 = v8391;

    // 0x141192cb9: mov rcx, r8
    rcx = v7848;

    // 0x141192cc0: or rcx, r9
    rcx = v8007;

    // 0x141192cca: add r15, rdx
    r15 = v8419;

    // 0x141192cd4: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3631;

    // 0x141192cdb: sub r13, r10
    r13 = t341;

    // 0x141192cde: imul r13, rbx
    r13 = t342;

    // 0x141192ce2: add r13, r10
    r13 = t343;

    // 0x141192cec: mov rax, qword ptr [rbp - 0x190]
    rax = v3722;

    // 0x141192d04: mov r12, qword ptr [rbp - 0x198]
    r12 = v3709;

    // 0x141192d1e: mov edx, dword ptr [rbp - 0xac]
    rdx = t344;

    // 0x141192d24: and dl, byte ptr [rbp - 1]
    rdx = t345;

    // 0x141192d27: mov al, byte ptr [rbp - 2]
    rax = t346;

    // 0x141192d2a: and al, byte ptr [rbp - 0x58]
    rax = t347;

    // 0x141192d2d: and al, byte ptr [rbp - 0x1c]
    rax = t348;

    // 0x141192d30: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2854;

    // 0x141192d37: and dl, r15b
    rdx = t349;

    // 0x141192d3a: mov esi, edx
    rsi = t350;

    // 0x141192d3c: movzx edx, al
    rdx = t351;

    // 0x141192d42: mov r9, qword ptr [rbp - 0x88]
    r9 = v4304;

    // 0x141192d58: mov esi, dword ptr [rbp - 0xb0]
    rsi = t352;

    // 0x141192d70: mov rax, qword ptr [rbp - 0x150]
    rax = v4608;

    // 0x141192d8a: add rdx, r12
    rdx = v8691;

    // 0x141192d8d: add rax, qword ptr [rbp - 0xd8]
    rax = v2967;

    // 0x141192da9: mov r12, r14
    r12 = v7898;

    // 0x141192dac: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3735;

    // 0x141192db3: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = t353;

    // 0x141192dc4: add rcx, rax
    rcx = t354;

    // 0x141192dc7: mov rax, qword ptr [rbp - 0x1c0]
    rax = v2892;

    // 0x141192dce: add rax, r10
    rax = t355;

    // 0x141192dd1: sub rax, qword ptr [rbp - 0xa0]
    rax = t356;

    // 0x141192dd8: imul rdi, rcx
    rdi = t357;

    // 0x141192ddc: sub rax, rdi
    rax = t358;

    // 0x141192ddf: sub rcx, rdi
    rcx = t359;

    // 0x141192de2: add rdi, qword ptr [rbp - 0xe0]
    rdi = t360;

    // 0x141192de9: mov r13, qword ptr [rbp - 0x48]
    r13 = v7385;

    // 0x141192df1: sub rcx, rax
    rcx = v8798;

    // 0x141192df4: add rdi, rax
    rdi = v8806;

    // 0x141192dfb: add rdi, rcx
    rdi = v8828;

    // 0x141192e0f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3605;

    // 0x141192e19: mov r15, qword ptr [rbp - 0x98]
    r15 = v4098;

    // 0x141192e31: sub rdx, rax
    rdx = v8861;

    // 0x141192e41: add rsi, qword ptr [rbp - 0x70]
    rsi = t361;

    // 0x141192e4f: add rbx, qword ptr [rbp - 0x60]
    rbx = t362;

    // 0x141192e53: mov r9, qword ptr [rbp - 0x18]
    r9 = v6739;

    // 0x141192e5b: sub rdx, rsi
    rdx = v8887;

    // 0x141192e5e: add rbx, rdx
    rbx = t363;

    // 0x141192e61: mov r10, qword ptr [rbp - 0x10]
    r10 = v7340;

    // 0x141192e69: add r11, rdx
    r11 = t364;

    // 0x141192e6c: sub r11, rbx
    r11 = v8951;

    // 0x141192e79: add r14, r11
    r14 = t365;

    // 0x141192e85: sub rdx, rbx
    rdx = v8981;

    // 0x141192e88: sub rdx, r14
    rdx = v8989;

    // 0x141192ea0: add rsi, rax
    rsi = v8873;

    // 0x141192ea3: add rsi, rbx
    rsi = v8947;

    // 0x141192ea6: add rsi, r14
    rsi = v8977;

    // 0x141192eb3: add rax, rsi
    rax = v9043;

    // 0x141192eb6: add rax, rdi
    rax = v9045;

    // 0x141192ec1: add rcx, qword ptr [rbp - 0x78]
    rcx = t366;

    // 0x141192ed7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3925;

    // 0x141192edb: imul rax, rdx
    rax = t367;

    // 0x141192ee9: imul rcx, rdx
    rcx = t368;

    // 0x141192ef7: add r11, rcx
    r11 = t369;

    // 0x141192efe: sub rcx, r11
    rcx = v9101;

    // 0x141192f0b: add rdx, rcx
    rdx = t370;

    // 0x141192f12: sub rcx, rdx
    rcx = v9119;

    // 0x141192f1f: add rsi, rcx
    rsi = t371;

    // 0x141192f26: sub rcx, rsi
    rcx = v9141;

    // 0x141192f33: add rdi, rcx
    rdi = t372;

    // 0x141192f3a: sub rcx, rdi
    rcx = v9163;

    // 0x141192f47: add r8, rcx
    r8 = t373;

    // 0x141192f4f: add rax, qword ptr [rbp - 0xf8]
    rax = t374;

    // 0x141192f56: add rax, r11
    rax = v9207;

    // 0x141192f59: add rax, rdx
    rax = v9215;

    // 0x141192f5c: add rax, rsi
    rax = v9223;

    // 0x141192f5f: add rax, rdi
    rax = v9231;

    // 0x141192f62: add rax, r8
    rax = v9239;

    // 0x141192f6f: add rcx, rax
    rcx = t375;

    // 0x141192f72: add rcx, qword ptr [rbp - 0x30]
    rcx = t376;

    // 0x141192f7d: pop rbp
    rbp = v2057;

    // 0x14048501c: mov rsp, r12
    rsp = v8746;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7861;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8033;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8134;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8292;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8467;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8500;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8840;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140225c7c: mov rsi, r8
    rsi = v9305;

    // 0x140225c7f: mov rbx, rcx
    rbx = v9299;

    // 0x140225c8c: imul r8, rax
    r8 = t377;

    // 0x140225c90: mov r13, r8
    r13 = v9487;

    // 0x140225c93: shr r13, 0x20
    r13 = t378;

    // 0x140225c97: mov rcx, r8
    rcx = v9487;

    // 0x140225c9a: shr rcx, 0x3c
    rcx = t379;

    // 0x140225c9e: shr r13, cl
    r13 = t380;

    // 0x140225ca1: mov r15, rdx
    r15 = v9355;

    // 0x140225ca4: xor r13, r8
    r13 = t381;

    // 0x140225ca7: imul r13, rax
    r13 = t382;

    // 0x140225cab: xor r13, rsi
    r13 = t383;

    // 0x140225cbc: imul rcx, r13
    rcx = t384;

    // 0x140225cca: xor rdx, rcx
    rdx = t385;

    // 0x140225ccd: imul r14d, r13d, 0x7a5a3bfa
    r14 = t386;

    // 0x140225cd4: xor r14d, 0xcd6b620a
    r14 = t387;

    // 0x140225ce4: mov ebp, r9d
    rbp = 0x18;

    // 0x140225cf1: movabs rdi, 0xffffffffffff
    rdi = 0xffffffffffff;

    // 0x140225d05: imul rax, r13
    rax = t388;

    // 0x140225d10: neg rax
    rax = t389;

    // 0x140225d21: imul rax, r13
    rax = t390;

    // 0x140225d2c: neg rax
    rax = t391;

    // 0x140225d2f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x140225d3d: imul rax, r13
    rax = t392;

    // 0x140225d4b: xor rsi, r8
    rsi = t393;

    // 0x140225d4e: xor rsi, rax
    rsi = t394;

    // 0x140225d51: mov r9, rcx
    r9 = v9596;

    // 0x140225d54: and r9, rdi
    r9 = 0x0;

    // 0x140225d57: shr rcx, 0x30
    rcx = 0x0;

    // 0x140225d5b: imul r12, r13
    r12 = t395;

    // 0x140225d66: sub rax, r12
    rax = t396;

    // 0x140225d69: mov r8, rsi
    r8 = v9631;

    // 0x140225d6c: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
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
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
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
    *(uint8_t*)0x7fff001fee97 = t411;
    *(uint8_t*)0x7fff001fee96 = t412;
    *(uint8_t*)0x7fff001fee95 = t413;
    *(uint8_t*)0x7fff001fee94 = t414;
    *(uint8_t*)0x7fff001fee93 = t415;
    *(uint8_t*)0x7fff001fee92 = t416;
    *(uint8_t*)0x7fff001fee91 = t417;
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
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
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
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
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
    *(uint8_t*)0x7fff001fef2f = t432;
    *(uint8_t*)0x7fff001fef2e = t433;
    *(uint8_t*)0x7fff001fef2d = t434;
    *(uint8_t*)0x7fff001fef2c = t435;
    *(uint8_t*)0x7fff001fef2b = t436;
    *(uint8_t*)0x7fff001fef2a = t437;
    *(uint8_t*)0x7fff001fef29 = t438;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t439;
    *(uint8_t*)0x7fff001fef3e = t440;
    *(uint8_t*)0x7fff001fef3d = t441;
    *(uint8_t*)0x7fff001fef3c = t442;
    *(uint8_t*)0x7fff001fef3b = t443;
    *(uint8_t*)0x7fff001fef3a = t444;
    *(uint8_t*)0x7fff001fef39 = t445;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t446;
    *(uint8_t*)0x7fff001fef46 = t447;
    *(uint8_t*)0x7fff001fef45 = t448;
    *(uint8_t*)0x7fff001fef44 = t449;
    *(uint8_t*)0x7fff001fef43 = t450;
    *(uint8_t*)0x7fff001fef42 = t451;
    *(uint8_t*)0x7fff001fef41 = t452;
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
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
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
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t467;
    *(uint8_t*)0x7fff001fef9e = t468;
    *(uint8_t*)0x7fff001fef9d = t469;
    *(uint8_t*)0x7fff001fef9c = t470;
    *(uint8_t*)0x7fff001fef9b = t471;
    *(uint8_t*)0x7fff001fef9a = t472;
    *(uint8_t*)0x7fff001fef99 = t473;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f81b8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400e5e6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400e5e7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141191a92: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141191ac6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc9e233151f9d6eb5;

    // 0x141191acd: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2822;

    // 0x141191ae0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc9e233151f9d6eb6;

    // 0x141191aee: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x51;
    *(uint8_t*)0x7fff001fec7e = 0x4;
    *(uint8_t*)0x7fff001fec7d = 0x7d;
    *(uint8_t*)0x7fff001fec7c = 0x55;
    *(uint8_t*)0x7fff001fec7b = 0xd3;
    *(uint8_t*)0x7fff001fec7a = 0x9;
    *(uint8_t*)0x7fff001fec79 = 0x83;
    *(uint64_t*)0x7fff001fec78 = v2856;

    // 0x141191aff: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x141191b10: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xff;
    *(uint8_t*)0x7fff001fec76 = 0xff;
    *(uint8_t*)0x7fff001fec75 = 0xff;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0xff;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xff;
    *(uint64_t*)0x7fff001fec70 = v2892;

    // 0x141191b2c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2919;

    // 0x141191b40: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x4a;
    *(uint8_t*)0x7fff001fec86 = 0x9;
    *(uint8_t*)0x7fff001fec85 = 0x76;
    *(uint8_t*)0x7fff001fec84 = 0x57;
    *(uint8_t*)0x7fff001fec83 = 0xed;
    *(uint8_t*)0x7fff001fec82 = 0xb0;
    *(uint8_t*)0x7fff001fec81 = 0xd6;
    *(uint64_t*)0x7fff001fec80 = v2940;

    // 0x141191b56: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2967;

    // 0x141191b61: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2986;

    // 0x141191be1: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t481;
    *(uint8_t*)0x7fff001fedc6 = t482;
    *(uint8_t*)0x7fff001fedc5 = t483;
    *(uint8_t*)0x7fff001fedc4 = t484;
    *(uint8_t*)0x7fff001fedc3 = t485;
    *(uint8_t*)0x7fff001fedc2 = t486;
    *(uint8_t*)0x7fff001fedc1 = t487;
    *(uint64_t*)0x7fff001fedc0 = v3011;

    // 0x141191c17: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t488;
    *(uint8_t*)0x7fff001fedbe = t489;
    *(uint8_t*)0x7fff001fedbd = t490;
    *(uint8_t*)0x7fff001fedbc = t491;
    *(uint8_t*)0x7fff001fedbb = t492;
    *(uint8_t*)0x7fff001fedba = t493;
    *(uint8_t*)0x7fff001fedb9 = t494;
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x141191c35: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x17;
    *(uint8_t*)0x7fff001fed66 = 0x39;
    *(uint8_t*)0x7fff001fed65 = 0xb0;
    *(uint8_t*)0x7fff001fed64 = 0x2b;
    *(uint8_t*)0x7fff001fed63 = 0x25;
    *(uint8_t*)0x7fff001fed62 = 0x42;
    *(uint8_t*)0x7fff001fed61 = 0xa;
    *(uint64_t*)0x7fff001fed60 = v3224;

    // 0x141191c41: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t495;
    *(uint8_t*)0x7fff001fee06 = t496;
    *(uint8_t*)0x7fff001fee05 = t497;
    *(uint8_t*)0x7fff001fee04 = t498;
    *(uint8_t*)0x7fff001fee03 = t499;
    *(uint8_t*)0x7fff001fee02 = t500;
    *(uint8_t*)0x7fff001fee01 = t501;
    *(uint64_t*)0x7fff001fee00 = v3242;

    // 0x141191c98: cmp r8, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x141191c9e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3352;

    // 0x141191cbc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t503;
    *(uint8_t*)0x7fff001fee0e = t504;
    *(uint8_t*)0x7fff001fee0d = t505;
    *(uint8_t*)0x7fff001fee0c = t506;
    *(uint8_t*)0x7fff001fee0b = t507;
    *(uint8_t*)0x7fff001fee0a = t508;
    *(uint8_t*)0x7fff001fee09 = t509;
    *(uint64_t*)0x7fff001fee08 = v3257;

    // 0x141191cef: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t510;
    *(uint8_t*)0x7fff001fecae = t511;
    *(uint8_t*)0x7fff001fecad = t512;
    *(uint8_t*)0x7fff001fecac = t513;
    *(uint8_t*)0x7fff001fecab = t514;
    *(uint8_t*)0x7fff001fecaa = t515;
    *(uint8_t*)0x7fff001feca9 = t516;
    *(uint64_t*)0x7fff001feca8 = v3444;

    // 0x141191d22: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t517;
    *(uint8_t*)0x7fff001fecb6 = t518;
    *(uint8_t*)0x7fff001fecb5 = t519;
    *(uint8_t*)0x7fff001fecb4 = t520;
    *(uint8_t*)0x7fff001fecb3 = t521;
    *(uint8_t*)0x7fff001fecb2 = t522;
    *(uint8_t*)0x7fff001fecb1 = t523;
    *(uint64_t*)0x7fff001fecb0 = v3506;

    // 0x141191d52: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t524;
    *(uint8_t*)0x7fff001fecde = t525;
    *(uint8_t*)0x7fff001fecdd = t526;
    *(uint8_t*)0x7fff001fecdc = t527;
    *(uint8_t*)0x7fff001fecdb = t528;
    *(uint8_t*)0x7fff001fecda = t529;
    *(uint8_t*)0x7fff001fecd9 = t530;
    *(uint64_t*)0x7fff001fecd8 = v3543;

    // 0x141191d5c: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t531;
    *(uint8_t*)0x7fff001fecc6 = t532;
    *(uint8_t*)0x7fff001fecc5 = t533;
    *(uint8_t*)0x7fff001fecc4 = t534;
    *(uint8_t*)0x7fff001fecc3 = t535;
    *(uint8_t*)0x7fff001fecc2 = t536;
    *(uint8_t*)0x7fff001fecc1 = t537;
    *(uint64_t*)0x7fff001fecc0 = v3561;

    // 0x141191d76: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t538;
    *(uint8_t*)0x7fff001fecce = t539;
    *(uint8_t*)0x7fff001feccd = t540;
    *(uint8_t*)0x7fff001feccc = t541;
    *(uint8_t*)0x7fff001feccb = t542;
    *(uint8_t*)0x7fff001fecca = t543;
    *(uint8_t*)0x7fff001fecc9 = t544;
    *(uint64_t*)0x7fff001fecc8 = v3586;

    // 0x141191d81: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0x6d;
    *(uint8_t*)0x7fff001fed45 = 0x33;
    *(uint8_t*)0x7fff001fed44 = 0xab;
    *(uint8_t*)0x7fff001fed43 = 0x2d;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0x49;
    *(uint64_t*)0x7fff001fed40 = v3605;

    // 0x141191d8d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t545;
    *(uint8_t*)0x7fff001fecee = t546;
    *(uint8_t*)0x7fff001feced = t547;
    *(uint8_t*)0x7fff001fecec = t548;
    *(uint8_t*)0x7fff001feceb = t549;
    *(uint8_t*)0x7fff001fecea = t550;
    *(uint8_t*)0x7fff001fece9 = t551;
    *(uint64_t*)0x7fff001fece8 = v3618;

    // 0x141191d99: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t552;
    *(uint8_t*)0x7fff001fed6e = t553;
    *(uint8_t*)0x7fff001fed6d = t554;
    *(uint8_t*)0x7fff001fed6c = t555;
    *(uint8_t*)0x7fff001fed6b = t556;
    *(uint8_t*)0x7fff001fed6a = t557;
    *(uint8_t*)0x7fff001fed69 = t558;
    *(uint64_t*)0x7fff001fed68 = v3631;

    // 0x141191da8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3644;

    // 0x141191db7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t559;
    *(uint8_t*)0x7fff001fecbe = t560;
    *(uint8_t*)0x7fff001fecbd = t561;
    *(uint8_t*)0x7fff001fecbc = t562;
    *(uint8_t*)0x7fff001fecbb = t563;
    *(uint8_t*)0x7fff001fecba = t564;
    *(uint8_t*)0x7fff001fecb9 = t565;
    *(uint64_t*)0x7fff001fecb8 = v3657;

    // 0x141191dc6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3670;

    // 0x141191dd5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v3683;

    // 0x141191de1: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t573;
    *(uint8_t*)0x7fff001fecd6 = t574;
    *(uint8_t*)0x7fff001fecd5 = t575;
    *(uint8_t*)0x7fff001fecd4 = t576;
    *(uint8_t*)0x7fff001fecd3 = t577;
    *(uint8_t*)0x7fff001fecd2 = t578;
    *(uint8_t*)0x7fff001fecd1 = t579;
    *(uint64_t*)0x7fff001fecd0 = v3696;

    // 0x141191df0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3709;

    // 0x141191dff: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3722;

    // 0x141191e0e: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t580;
    *(uint8_t*)0x7fff001fec96 = t581;
    *(uint8_t*)0x7fff001fec95 = t582;
    *(uint8_t*)0x7fff001fec94 = t583;
    *(uint8_t*)0x7fff001fec93 = t584;
    *(uint8_t*)0x7fff001fec92 = t585;
    *(uint8_t*)0x7fff001fec91 = t586;
    *(uint64_t*)0x7fff001fec90 = v3735;

    // 0x141191e24: movdqu xmmword ptr [r11 + rax], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x141191e6c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3826;

    // 0x141191e7d: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v3826;

    // 0x141191eb8: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff027 = t573;
    *(uint8_t*)0x7fff001ff026 = t574;
    *(uint8_t*)0x7fff001ff025 = t575;
    *(uint8_t*)0x7fff001ff024 = t576;
    *(uint8_t*)0x7fff001ff023 = t577;
    *(uint8_t*)0x7fff001ff022 = t578;
    *(uint8_t*)0x7fff001ff021 = t579;
    *(uint64_t*)0x7fff001ff020 = v3696;

    // 0x141191ec0: and r11d, r9d
    *(bytes<0>*)<sym> = t587;

    // 0x141191ec3: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t588;
    *(uint8_t*)0x7fff001fedf6 = t589;
    *(uint8_t*)0x7fff001fedf5 = t590;
    *(uint8_t*)0x7fff001fedf4 = t591;
    *(uint8_t*)0x7fff001fedf3 = t592;
    *(uint8_t*)0x7fff001fedf2 = t593;
    *(uint8_t*)0x7fff001fedf1 = t594;
    *(uint64_t*)0x7fff001fedf0 = v3925;

    // 0x141191f1b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141191f4b: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2854;

    // 0x141191f55: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4098;

    // 0x141191f75: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t595;
    *(uint8_t*)0x7fff001fed06 = t596;
    *(uint8_t*)0x7fff001fed05 = t597;
    *(uint8_t*)0x7fff001fed04 = t598;
    *(uint8_t*)0x7fff001fed03 = t599;
    *(uint8_t*)0x7fff001fed02 = t600;
    *(uint8_t*)0x7fff001fed01 = t601;
    *(uint64_t*)0x7fff001fed00 = v4130;

    // 0x141191f7f: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t602;
    *(uint8_t*)0x7fff001fee06 = t603;
    *(uint8_t*)0x7fff001fee05 = t604;
    *(uint8_t*)0x7fff001fee04 = t605;
    *(uint8_t*)0x7fff001fee03 = t606;
    *(uint8_t*)0x7fff001fee02 = t607;
    *(uint8_t*)0x7fff001fee01 = t608;
    *(uint64_t*)0x7fff001fee00 = v4145;

    // 0x141191f94: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4174;

    // 0x141191f9e: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x17;
    *(uint8_t*)0x7fff001fed1e = 0x39;
    *(uint8_t*)0x7fff001fed1d = 0xb0;
    *(uint8_t*)0x7fff001fed1c = 0x2b;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0x42;
    *(uint8_t*)0x7fff001fed19 = 0xa;
    *(uint64_t*)0x7fff001fed18 = v4189;

    // 0x141191fa8: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t609;
    *(uint8_t*)0x7fff001fed16 = t610;
    *(uint8_t*)0x7fff001fed15 = t611;
    *(uint8_t*)0x7fff001fed14 = t612;
    *(uint8_t*)0x7fff001fed13 = t613;
    *(uint8_t*)0x7fff001fed12 = t614;
    *(uint8_t*)0x7fff001fed11 = t615;
    *(uint64_t*)0x7fff001fed10 = v4208;

    // 0x141191faf: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x43;
    *(uint8_t*)0x7fff001fedfe = 0x94;
    *(uint8_t*)0x7fff001fedfd = 0xfa;
    *(uint8_t*)0x7fff001fedfc = 0x35;
    *(uint8_t*)0x7fff001fedfb = 0xc3;
    *(uint8_t*)0x7fff001fedfa = 0xac;
    *(uint8_t*)0x7fff001fedf9 = 0xa3;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141191fd5: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4272;

    // 0x141191fe6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6a066f130492a49a;

    // 0x141191fed: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4304;

    // 0x14119201f: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141192091: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192098: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1411920ac: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4344;

    // 0x1411920d2: mov dword ptr [rcx + r9], esi
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x7;
    *(uint8_t*)0x7fff001ff031 = 0x40;
    *(uint8_t*)0x7fff001ff030 = 0x80;
    *(uint32_t*)0x7fff001ff030 = 0x74080;

    // 0x1411920dd: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v4465;

    // 0x1411920f0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411920fa: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4608;

    // 0x14119212d: mov dword ptr [rcx + rdx], ebx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x14119214c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192153: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x141192175: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4753;

    // 0x1411921f1: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x5c;
    *(uint64_t*)0x7fff001ff008 = v4875;

    // 0x141192220: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4927;

    // 0x141192245: mov eax, r13d
    *(bytes<0>*)<sym> = t616;

    // 0x141192248: and eax, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x14119224c: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t618;
    *(uint8_t*)0x7fff001fedca = t619;
    *(uint8_t*)0x7fff001fedc9 = t620;
    *(uint32_t*)0x7fff001fedc8 = v4976;

    // 0x14119224f: lea ecx, [r10 + r13]
    *(bytes<0>*)<sym> = t616;

    // 0x141192253: and ecx, ebx
    *(bytes<0>*)<sym> = t621;

    // 0x141192255: lea edx, [r10 + r13]
    *(bytes<0>*)<sym> = t616;

    // 0x141192259: add edx, 0x20
    *(bytes<0>*)<sym> = t622;

    // 0x14119225c: and edx, ebx
    *(bytes<0>*)<sym> = t623;

    // 0x14119226c: mov esi, r12d
    *(bytes<0>*)<sym> = t624;

    // 0x14119226f: and esi, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x141192274: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = t626;
    *(uint8_t*)0x7fff001fee16 = t627;
    *(uint8_t*)0x7fff001fee15 = t628;
    *(uint8_t*)0x7fff001fee14 = t629;
    *(uint32_t*)0x7fff001fee14 = v5045;

    // 0x14119227a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192283: lea r9d, [rax + r12]
    *(bytes<0>*)<sym> = t624;

    // 0x14119228a: and ecx, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x14119228f: cmp edx, 0x20
    *(bytes<0>*)<sym> = t631;

    // 0x141192296: add r9d, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x1411922b1: mov esi, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x1411922b4: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t634;
    *(uint8_t*)0x7fff001fedde = t635;
    *(uint8_t*)0x7fff001feddd = t636;
    *(uint8_t*)0x7fff001feddc = t637;
    *(uint8_t*)0x7fff001feddb = t638;
    *(uint8_t*)0x7fff001fedda = t639;
    *(uint8_t*)0x7fff001fedd9 = t640;
    *(uint64_t*)0x7fff001fedd8 = v5153;

    // 0x1411922bd: and esi, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1411922bf: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t642;
    *(uint8_t*)0x7fff001fee22 = t643;
    *(uint8_t*)0x7fff001fee21 = t644;
    *(uint32_t*)0x7fff001fee20 = v5176;

    // 0x1411922c4: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411922cd: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411922df: lea r15d, [rcx + r11]
    *(bytes<0>*)<sym> = t633;

    // 0x1411922eb: and ebx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1411922ef: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t646;

    // 0x1411922f9: and eax, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x1411922fc: add eax, r15d
    *(bytes<0>*)<sym> = t648;

    // 0x1411922ff: or r9d, eax
    *(bytes<0>*)<sym> = t649;

    // 0x141192321: xor r10d, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x141192324: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192330: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192341: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t651;

    // 0x141192351: movzx eax, r8b
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x1411923b4: lea ecx, [r8 + r13]
    *(bytes<0>*)<sym> = t616;

    // 0x1411923bd: and ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x1411923bf: lea edi, [r8 + r13]
    *(bytes<0>*)<sym> = t616;

    // 0x1411923c3: add edi, 0x20
    *(bytes<0>*)<sym> = t655;

    // 0x1411923c6: and edi, esi
    *(bytes<0>*)<sym> = t656;

    // 0x1411923d7: cmp dword ptr [rbp - 0x68], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411923e0: add r12d, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x1411923e6: and ebx, r11d
    *(bytes<0>*)<sym> = t657;

    // 0x1411923eb: cmp edi, 0x20
    *(bytes<0>*)<sym> = t658;

    // 0x1411923f1: add r12d, ecx
    *(bytes<0>*)<sym> = t659;

    // 0x141192407: cmp dword ptr [rbp - 0x1c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192410: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119242a: add r10d, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x14119242d: and r11d, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x141192436: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t662;

    // 0x141192441: and r10d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x141192444: add r10d, r13d
    *(bytes<0>*)<sym> = t664;

    // 0x141192454: or r12d, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x141192462: xor r8d, r15d
    *(bytes<0>*)<sym> = t650;

    // 0x141192465: cmp dword ptr [rbp - 0x10], r11d
    *(bytes<0>*)<sym> = t666;

    // 0x141192472: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141192485: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t667;

    // 0x141192493: movzx ecx, cl
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x1411924b0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t670;
    *(uint8_t*)0x7fff001fee26 = t671;
    *(uint8_t*)0x7fff001fee25 = t672;
    *(uint8_t*)0x7fff001fee24 = t673;
    *(uint8_t*)0x7fff001fee23 = t674;
    *(uint8_t*)0x7fff001fee22 = t675;
    *(uint8_t*)0x7fff001fee21 = t676;
    *(uint64_t*)0x7fff001fee20 = v5924;

    // 0x1411924ca: mov ecx, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1411924cf: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t677;

    // 0x1411924d5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5943;

    // 0x1411924db: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t678;

    // 0x1411924e1: mov esi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x1411924f4: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411924fd: cmp bl, dl
    *(bytes<0>*)<sym> = t679;

    // 0x14119253d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t680;
    *(uint8_t*)0x7fff001fedbe = t681;
    *(uint8_t*)0x7fff001fedbd = t682;
    *(uint8_t*)0x7fff001fedbc = t683;
    *(uint8_t*)0x7fff001fedbb = t684;
    *(uint8_t*)0x7fff001fedba = t685;
    *(uint8_t*)0x7fff001fedb9 = t686;
    *(uint64_t*)0x7fff001fedb8 = v6128;

    // 0x1411925d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x1411925db: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6304;

    // 0x141192629: cmp r11, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x141192630: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6400;

    // 0x14119263b: mov byte ptr [rbp - 0x1c], r14b
    *(uint8_t*)0x7fff001fee14 = t689;
    *(uint8_t*)0x7fff001fee14 = t689;

    // 0x14119267e: cmp r11, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x141192685: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6496;

    // 0x14119268f: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t691;
    *(uint8_t*)0x7fff001fee2e = t691;

    // 0x1411926c1: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t692;
    *(uint8_t*)0x7fff001fedc6 = t693;
    *(uint8_t*)0x7fff001fedc5 = t694;
    *(uint8_t*)0x7fff001fedc4 = t695;
    *(uint8_t*)0x7fff001fedc3 = t696;
    *(uint8_t*)0x7fff001fedc2 = t697;
    *(uint8_t*)0x7fff001fedc1 = t698;
    *(uint64_t*)0x7fff001fedc0 = v6566;

    // 0x141192737: mov eax, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x14119273f: movzx eax, al
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x14119274b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6739;

    // 0x141192762: cmp r11, rax
    *(bytes<0>*)<sym> = t702;

    // 0x141192768: mov r15d, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x14119276b: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = t704;
    *(uint32_t*)0x7fff001fed80 = t703;

    // 0x1411927aa: cmp r11, rax
    *(bytes<0>*)<sym> = t705;

    // 0x1411927b0: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t706;
    *(uint8_t*)0x7fff001fee2f = t706;

    // 0x1411927f7: cmp r14, rcx
    *(bytes<0>*)<sym> = t707;

    // 0x1411927fd: mov r9d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x141192800: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t709;
    *(uint32_t*)0x7fff001fed84 = t708;

    // 0x14119282f: mov byte ptr [rcx + rdi], r8b
    *(uint8_t*)0x7fff001fec60 = t710;
    *(uint8_t*)0x7fff001fec60 = t710;

    // 0x14119283d: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t711;
    *(uint8_t*)0x7fff001fedd6 = t712;
    *(uint8_t*)0x7fff001fedd5 = t713;
    *(uint8_t*)0x7fff001fedd4 = t714;
    *(uint8_t*)0x7fff001fedd3 = t715;
    *(uint8_t*)0x7fff001fedd2 = t716;
    *(uint8_t*)0x7fff001fedd1 = t717;
    *(uint64_t*)0x7fff001fedd0 = v7031;

    // 0x141192948: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7340;

    // 0x141192973: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7385;

    // 0x1411929fb: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x60;
    *(uint8_t*)0x7fff001fedb6 = 0x9f;
    *(uint8_t*)0x7fff001fedb5 = 0x82;
    *(uint8_t*)0x7fff001fedb4 = 0x16;
    *(uint8_t*)0x7fff001fedb3 = 0x90;
    *(uint8_t*)0x7fff001fedb2 = 0xcc;
    *(uint8_t*)0x7fff001fedb1 = 0x6e;
    *(uint64_t*)0x7fff001fedb0 = v7561;

    // 0x141192a15: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7599;

    // 0x141192a47: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7675;

    // 0x141192ae4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t718;
    *(uint8_t*)0x7fff001fee06 = t719;
    *(uint8_t*)0x7fff001fee05 = t720;
    *(uint8_t*)0x7fff001fee04 = t721;
    *(uint8_t*)0x7fff001fee03 = t722;
    *(uint8_t*)0x7fff001fee02 = t723;
    *(uint8_t*)0x7fff001fee01 = t724;
    *(uint64_t*)0x7fff001fee00 = v7879;

    // 0x141192aef: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t718;
    *(uint8_t*)0x7fff001fee46 = t719;
    *(uint8_t*)0x7fff001fee45 = t720;
    *(uint8_t*)0x7fff001fee44 = t721;
    *(uint8_t*)0x7fff001fee43 = t722;
    *(uint8_t*)0x7fff001fee42 = t723;
    *(uint8_t*)0x7fff001fee41 = t724;
    *(uint64_t*)0x7fff001fee40 = v7879;

    // 0x141192af2: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t725;
    *(uint8_t*)0x7fff001fee4e = t726;
    *(uint8_t*)0x7fff001fee4d = t727;
    *(uint8_t*)0x7fff001fee4c = t728;
    *(uint8_t*)0x7fff001fee4b = t729;
    *(uint8_t*)0x7fff001fee4a = t730;
    *(uint8_t*)0x7fff001fee49 = t731;
    *(uint64_t*)0x7fff001fee48 = v7861;

    // 0x141192b61: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v8033;

    // 0x141192bcd: mov qword ptr [r14 + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = t739;
    *(uint8_t*)0x7fff001fee8e = t740;
    *(uint8_t*)0x7fff001fee8d = t741;
    *(uint8_t*)0x7fff001fee8c = t742;
    *(uint8_t*)0x7fff001fee8b = t743;
    *(uint8_t*)0x7fff001fee8a = t744;
    *(uint8_t*)0x7fff001fee89 = t745;
    *(uint64_t*)0x7fff001fee88 = v8134;

    // 0x141192c42: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8292;

    // 0x141192c5e: xor ecx, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t746;

    // 0x141192cbc: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7848;

    // 0x141192ccd: mov qword ptr [r14 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8467;

    // 0x141192ce5: mov qword ptr [r14 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t747;
    *(uint8_t*)0x7fff001fef96 = t748;
    *(uint8_t*)0x7fff001fef95 = t749;
    *(uint8_t*)0x7fff001fef94 = t750;
    *(uint8_t*)0x7fff001fef93 = t751;
    *(uint8_t*)0x7fff001fef92 = t752;
    *(uint8_t*)0x7fff001fef91 = t753;
    *(uint64_t*)0x7fff001fef90 = v8500;

    // 0x141192d1e: mov edx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t708;

    // 0x141192d3a: mov esi, edx
    *(bytes<0>*)<sym> = t754;

    // 0x141192d3c: movzx edx, al
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x141192d58: mov esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t703;

    // 0x141192d9b: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8716;

    // 0x141192da2: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8708;

    // 0x141192dfe: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v8840;

    // 0x141192eb9: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9053;

    // 0x141192ec5: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v9072;

    // 0x14048501f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x140485024;

    // 0x14048502c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x140485030;

    // 0x140225c6c: push r15
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v9335;

    // 0x140225c6e: push r14
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v9311;

    // 0x140225c70: push r13
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v9333;

    // 0x140225c72: push r12
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v9309;

    // 0x140225c74: push rsi
    *(uint8_t*)0x7fff001fefd7 = t799;
    *(uint8_t*)0x7fff001fefd6 = t800;
    *(uint8_t*)0x7fff001fefd5 = t801;
    *(uint8_t*)0x7fff001fefd4 = t802;
    *(uint8_t*)0x7fff001fefd3 = t803;
    *(uint8_t*)0x7fff001fefd2 = t804;
    *(uint8_t*)0x7fff001fefd1 = t805;
    *(uint64_t*)0x7fff001fefd0 = v9319;

    // 0x140225c75: push rdi
    *(uint8_t*)0x7fff001fefcf = t806;
    *(uint8_t*)0x7fff001fefce = t807;
    *(uint8_t*)0x7fff001fefcd = t808;
    *(uint8_t*)0x7fff001fefcc = t809;
    *(uint8_t*)0x7fff001fefcb = t810;
    *(uint8_t*)0x7fff001fefca = t811;
    *(uint8_t*)0x7fff001fefc9 = t812;
    *(uint64_t*)0x7fff001fefc8 = v9351;

    // 0x140225c76: push rbp
    *(uint8_t*)0x7fff001fefc7 = t813;
    *(uint8_t*)0x7fff001fefc6 = t814;
    *(uint8_t*)0x7fff001fefc5 = t815;
    *(uint8_t*)0x7fff001fefc4 = t816;
    *(uint8_t*)0x7fff001fefc3 = t817;
    *(uint8_t*)0x7fff001fefc2 = t818;
    *(uint8_t*)0x7fff001fefc1 = t819;
    *(uint64_t*)0x7fff001fefc0 = v9341;

    // 0x140225c77: push rbx
    *(uint8_t*)0x7fff001fefbf = t820;
    *(uint8_t*)0x7fff001fefbe = t821;
    *(uint8_t*)0x7fff001fefbd = t822;
    *(uint8_t*)0x7fff001fefbc = t823;
    *(uint8_t*)0x7fff001fefbb = t824;
    *(uint8_t*)0x7fff001fefba = t825;
    *(uint8_t*)0x7fff001fefb9 = t826;
    *(uint64_t*)0x7fff001fefb8 = v9349;

    // 0x140225ccd: imul r14d, r13d, 0x7a5a3bfa
    *(bytes<0>*)<sym> = t827;

    // 0x140225cd4: xor r14d, 0xcd6b620a
    *(bytes<0>*)<sym> = t828;

    // 0x140225cdb: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140225d6c: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x22;
    *(uint8_t*)0x7fff001fef39 = 0x5d;
    *(uint64_t*)0x7fff001fef38 = 0x140225d6e;

    // 0xcd568fd48e9d9c4f: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t829;
    *(uint8_t*)0xcd568fd48e9d9c4f = t829;

    // 0xcd568fd48e9d9c51: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t830;
    *(uint8_t*)0xcd568fd48e9d9c4f = t830;

    // 0xcd568fd48e9d9c53: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t831;
    *(uint8_t*)0xcd568fd48e9d9c4f = t831;

    // 0xcd568fd48e9d9c55: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t832;
    *(uint8_t*)0xcd568fd48e9d9c4f = t832;

    // 0xcd568fd48e9d9c57: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t833;
    *(uint8_t*)0xcd568fd48e9d9c4f = t833;

    // 0xcd568fd48e9d9c59: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t834;
    *(uint8_t*)0xcd568fd48e9d9c4f = t834;

    // 0xcd568fd48e9d9c5b: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t835;
    *(uint8_t*)0xcd568fd48e9d9c4f = t835;

    // 0xcd568fd48e9d9c5d: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t836;
    *(uint8_t*)0xcd568fd48e9d9c4f = t836;

    // 0xcd568fd48e9d9c5f: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t837;
    *(uint8_t*)0xcd568fd48e9d9c4f = t837;

    // 0xcd568fd48e9d9c61: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t838;
    *(uint8_t*)0xcd568fd48e9d9c4f = t838;

    // 0xcd568fd48e9d9c63: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t839;
    *(uint8_t*)0xcd568fd48e9d9c4f = t839;

    // 0xcd568fd48e9d9c65: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t840;
    *(uint8_t*)0xcd568fd48e9d9c4f = t840;

    // 0xcd568fd48e9d9c67: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t841;
    *(uint8_t*)0xcd568fd48e9d9c4f = t841;

    // 0xcd568fd48e9d9c69: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t842;
    *(uint8_t*)0xcd568fd48e9d9c4f = t842;

    // 0xcd568fd48e9d9c6b: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t843;
    *(uint8_t*)0xcd568fd48e9d9c4f = t843;

    // 0xcd568fd48e9d9c6d: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t844;
    *(uint8_t*)0xcd568fd48e9d9c4f = t844;

    // 0xcd568fd48e9d9c6f: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t845;
    *(uint8_t*)0xcd568fd48e9d9c4f = t845;

    // 0xcd568fd48e9d9c71: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t846;
    *(uint8_t*)0xcd568fd48e9d9c4f = t846;

    // 0xcd568fd48e9d9c73: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t847;
    *(uint8_t*)0xcd568fd48e9d9c4f = t847;

    // 0xcd568fd48e9d9c75: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t848;
    *(uint8_t*)0xcd568fd48e9d9c4f = t848;

    // 0xcd568fd48e9d9c77: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t849;
    *(uint8_t*)0xcd568fd48e9d9c4f = t849;

    // 0xcd568fd48e9d9c79: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t850;
    *(uint8_t*)0xcd568fd48e9d9c4f = t850;

    // 0xcd568fd48e9d9c7b: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t851;
    *(uint8_t*)0xcd568fd48e9d9c4f = t851;

    // 0xcd568fd48e9d9c7d: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t852;
    *(uint8_t*)0xcd568fd48e9d9c4f = t852;

    // 0xcd568fd48e9d9c7f: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t853;
    *(uint8_t*)0xcd568fd48e9d9c4f = t853;

    // 0xcd568fd48e9d9c81: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t854;
    *(uint8_t*)0xcd568fd48e9d9c4f = t854;

    // 0xcd568fd48e9d9c83: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t855;
    *(uint8_t*)0xcd568fd48e9d9c4f = t855;

    // 0xcd568fd48e9d9c85: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t856;
    *(uint8_t*)0xcd568fd48e9d9c4f = t856;

    // 0xcd568fd48e9d9c87: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t857;
    *(uint8_t*)0xcd568fd48e9d9c4f = t857;

    // 0xcd568fd48e9d9c89: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t858;
    *(uint8_t*)0xcd568fd48e9d9c4f = t858;

    // 0xcd568fd48e9d9c8b: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t859;
    *(uint8_t*)0xcd568fd48e9d9c4f = t859;

    // 0xcd568fd48e9d9c8d: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t860;
    *(uint8_t*)0xcd568fd48e9d9c4f = t860;

    // 0xcd568fd48e9d9c8f: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t861;
    *(uint8_t*)0xcd568fd48e9d9c4f = t861;

    // 0xcd568fd48e9d9c91: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t862;
    *(uint8_t*)0xcd568fd48e9d9c4f = t862;

    // 0xcd568fd48e9d9c93: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t863;
    *(uint8_t*)0xcd568fd48e9d9c4f = t863;

    // 0xcd568fd48e9d9c95: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t864;
    *(uint8_t*)0xcd568fd48e9d9c4f = t864;

    // 0xcd568fd48e9d9c97: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t865;
    *(uint8_t*)0xcd568fd48e9d9c4f = t865;

    // 0xcd568fd48e9d9c99: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t866;
    *(uint8_t*)0xcd568fd48e9d9c4f = t866;

    // 0xcd568fd48e9d9c9b: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t867;
    *(uint8_t*)0xcd568fd48e9d9c4f = t867;

    // 0xcd568fd48e9d9c9d: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t868;
    *(uint8_t*)0xcd568fd48e9d9c4f = t868;

    // 0xcd568fd48e9d9c9f: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t869;
    *(uint8_t*)0xcd568fd48e9d9c4f = t869;

    // 0xcd568fd48e9d9ca1: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t870;
    *(uint8_t*)0xcd568fd48e9d9c4f = t870;

    // 0xcd568fd48e9d9ca3: add byte ptr [rax], al
    *(uint8_t*)0xcd568fd48e9d9c4f = t871;
    *(uint8_t*)0xcd568fd48e9d9c4f = t871;
```
