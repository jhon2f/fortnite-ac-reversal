# Devirtualized pseudocode — chain driver_1403ba170

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ba170` |
| seed | `0x9761620db8678523` |
| insns_emulated | `3209` |
| expected_insns | `1034` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1082` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 978 |
| raw mem_writes | 5317 |
| stmts after lifting | 2153 |
| constant-only writes before fold | 1154 |
| constant-only writes after fold  | 1154 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1084
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = (v2997 ^ v2995)
    t3 = (v2999 * v2995)
    t4 = (v3010 >> 0x3c)
    t5 = (v3019 >> 0x20)
    t6 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
    t7 = (v3028 ^ v3006)
    t8 = (v3044 ^ v3042)
    t9 = (v3048 * v3042)
   t10 = (v3059 >> 0x3c)
   t11 = (v3068 >> 0x20)
   t12 = (v3070 >> (zext<64>(extract<7:0>(v3061)) & 0x3f))
   t13 = (v3035 * v2995)
   t14 = (v3077 ^ v3055)
   t15 = (v3088 * v3042)
   t16 = (v3084 ^ v3095)
   t17 = (v3106 ^ v3099)
   t18 = concat(0x0, ((v3120 == 0) ? 0x1 : 0x0))
   t19 = (v3137 ^ v3135)
   t20 = (v3150 * v3135)
   t21 = (v3161 >> 0x3c)
   t22 = (v3170 >> 0x20)
   t23 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
   t24 = (v3179 ^ v3157)
   t25 = (v3186 * v3135)
   t26 = (v3193 ^ v3095)
   t27 = (v3215 ^ v3197)
   t28 = concat(0x0, ((v3229 == 0) ? 0x1 : 0x0))
   t29 = (v3224 | v3115)
   t30 = concat(0x0, ((v3256 == 1) ? 0x1 : 0x0))
   t31 = (v3262 ^ v3260)
   t32 = (v3264 * v3260)
   t33 = (v3275 >> 0x3c)
   t34 = (v3284 >> 0x20)
   t35 = (v3286 >> (zext<64>(extract<7:0>(v3277)) & 0x3f))
   t36 = (v3293 ^ v3271)
   t37 = (v3300 * v3260)
   t38 = (v3307 ^ v3095)
   t39 = concat(0x0, ((v3333 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3333 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3352)
   t42 = (v2987 * v3360)
   t43 = (v3410 + v3418)
   t44 = zext<?>(v4004)
   t45 = (v4044 >> 0x14)
   t46 = zext<?>(v4071)
   t47 = zext<?>(v4074)
   t48 = zext<?>(v4082)
   t49 = zext<?>(v4090)
   t50 = (v4098 >> 0x15)
   t51 = zext<?>(v4114)
   t52 = zext<?>(v4117)
   t53 = (v4184 << 0x15)
   t54 = (v4091 | v4194)
   t55 = zext<?>(v4210)
   t56 = zext<?>(v4225)
   t57 = (v4240 >> 0x2a)
   t58 = zext<?>(v4249)
   t59 = zext<?>(v4252)
   t60 = concat(0x0, (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4284)
   t62 = (v4493 >> 0x29)
   t63 = zext<?>(v4509)
   t64 = zext<?>(v4518)
   t65 = zext<?>(v4529)
   t66 = (v4614 & v4201)
   t67 = zext<?>(v4631)
   t68 = (v4623 << 0x2a)
   t69 = (v4616 | v4639)
   t70 = (v4653 >> 0x3f)
   t71 = zext<?>(v4671)
   t72 = (v3985 >> 0x3e)
   t73 = concat(0x0, (((~(v4709) & ~(v4713)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4724)
   t75 = concat(extract<63:8>(v4725), (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v4672), ((v4747 == 1) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v4672), (((v4747 == 1) ? 0x1 : 0x0) & (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0)))
   t78 = concat(extract<63:8>(v4672), ((((v4747 == 1) ? 0x1 : 0x0) & (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0)) | (((~(v4709) & ~(v4713)) == 1) ? 0x1 : 0x0)))
   t79 = concat(extract<63:8>(v4672), (((((v4747 == 1) ? 0x1 : 0x0) & (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0)) | (((~(v4709) & ~(v4713)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4655)))
   t80 = concat(extract<63:8>(v4530), 0x1)
   t81 = concat(extract<63:8>(v4530), 0x0)
   t82 = concat(extract<63:8>(v4530), (((((v4747 == 1) ? 0x1 : 0x0) & (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0)) | (((~(v4709) & ~(v4713)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4655)))
   t83 = zext<?>(v4827)
   t84 = (v4828 << 0x3f)
   t85 = ((extract<0:0>((v4646 >> 0x3f)) == 0) ? v4646 : (v4646 & (v4646 - 0x8000000000000000)))
   t86 = (v4838 - v4840)
   t87 = (v4842 + v4830)
   t88 = (v4911 - v4873)
   t89 = (v4927 + v4919)
   t90 = (v4873 + v4840)
   t91 = (v4974 ^ v4972)
   t92 = (v4976 * v4972)
   t93 = (v4987 >> 0x3c)
   t94 = (v4996 >> 0x20)
   t95 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
   t96 = (v5014 ^ v5012)
   t97 = (v5016 * v5012)
   t98 = (v5027 >> 0x3c)
   t99 = (v5036 >> 0x20)
  t100 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
  t101 = (v5005 ^ v4983)
  t102 = (v5052 * v4972)
  t103 = (v5045 ^ v5023)
  t104 = (v5063 * v5012)
  t105 = (v5059 ^ v5070)
  t106 = (v5081 + v5074)
  t107 = (v5093 ^ v5091)
  t108 = (v5095 * v5091)
  t109 = (v5106 >> 0x3c)
  t110 = (v5115 >> 0x20)
  t111 = (v5117 >> (zext<64>(extract<7:0>(v5108)) & 0x3f))
  t112 = (v5124 ^ v5102)
  t113 = (v5131 * v5091)
  t114 = (v5138 ^ v5070)
  t115 = (v5149 ^ v5142)
  t116 = (v5160 ^ v5158)
  t117 = (v5162 * v5158)
  t118 = (v5173 >> 0x3c)
  t119 = (v5182 >> 0x20)
  t120 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
  t121 = (v5191 ^ v5169)
  t122 = (v5198 * v5158)
  t123 = (v5205 ^ v5070)
  t124 = (v5216 ^ v5209)
  t125 = (v5218 | v5151)
  t126 = concat(0x0, ((v5237 == 1) ? 0x1 : 0x0))
  t127 = (v5243 ^ v5241)
  t128 = (v5245 * v5241)
  t129 = (v5256 >> 0x3c)
  t130 = (v5265 >> 0x20)
  t131 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t132 = (v5274 ^ v5252)
  t133 = (v5281 * v5241)
  t134 = (v5288 ^ v5070)
  t135 = concat(0x0, ((v5314 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5362)
  t137 = (v5083 * v5370)
  t138 = (v5643 - v5602)
  t139 = (v5653 + v5602)
  t140 = (v5770 - v5762)
  t141 = (v5782 ^ v5780)
  t142 = (v5784 * v5780)
  t143 = (v5795 >> 0x3c)
  t144 = (v5804 >> 0x20)
  t145 = (v5806 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t146 = (v5820 + v5772)
  t147 = (v5834 - v5762)
  t148 = (v5813 ^ v5791)
  t149 = (v5852 * v5780)
  t150 = (v5859 ^ v3095)
  t151 = (v5863 - v5762)
  t152 = (v5960 + v5912)
  t153 = (v6313 - v5762)
  t154 = (v6347 + v6339)
  t155 = (v5762 + v6359)
  t156 = (v6404 + v6396)
  t157 = (v6476 & v6478)
  t158 = zext<?>(v6487)
  t159 = zext<?>(v6490)
  t160 = (v6491 + v6491)
  t161 = (0x2bb911a1 + v4970)
  t162 = (v6506 & v6478)
  t163 = -(v6498)
  t164 = (v6515 + v4970)
  t165 = (v6523 + 0x2bb911a1)
  t166 = (v6531 & v6478)
  t167 = (v6550 * v6548)
  t168 = (v6548 - v6468)
  t169 = (v6552 - v6468)
  t170 = (v6607 >> 0x21)
  t171 = (v6594 >> 0x20)
  t172 = zext<?>(v6623)
  t173 = concat(0x0, (((~(v6640) & ~(v6644)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6648)
  t175 = zext<?>(v6664)
  t176 = zext<?>(v6744)
  t177 = zext<?>(v6753)
  t178 = (v6754 << 0x21)
  t179 = (v6762 | v6541)
  t180 = (v6776 - v6468)
  t181 = (v6673 - v6864)
  t182 = (v6879 + v6871)
  t183 = (v7108 - v7101)
  t184 = (v7118 + v7110)
  t185 = (v7166 + v3852)
  t186 = (v7182 ^ v7178)
  t187 = (v7184 * v7178)
  t188 = (v7195 >> 0x3c)
  t189 = (v7204 >> 0x20)
  t190 = (v7206 >> (zext<64>(extract<7:0>(v7197)) & 0x3f))
  t191 = (v7213 ^ v7191)
  t192 = (v7229 ^ v7227)
  t193 = (v7231 * v7227)
  t194 = (v7242 >> 0x3c)
  t195 = (v7251 >> 0x20)
  t196 = (v7253 >> (zext<64>(extract<7:0>(v7244)) & 0x3f))
  t197 = (v7220 * v7178)
  t198 = (v7260 ^ v7238)
  t199 = (v7271 * v7227)
  t200 = (v7278 ^ v7267)
  t201 = (v7291 ^ v7289)
  t202 = (v7293 * v7289)
  t203 = (v7304 >> 0x3c)
  t204 = (v7313 >> 0x20)
  t205 = (v7315 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
  t206 = (v7329 ^ v7282)
  t207 = (v7322 ^ v7300)
  t208 = (v7338 * v7289)
  t209 = (v7345 ^ v7267)
  t210 = (v7356 ^ v7349)
  t211 = (v7358 | v7331)
  t212 = (v7374 ^ v7372)
  t213 = (v7376 * v7372)
  t214 = (v7387 >> 0x3c)
  t215 = (v7396 >> 0x20)
  t216 = (v7398 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t217 = (v7405 ^ v7383)
  t218 = (v7412 * v7372)
  t219 = (v7419 ^ v7267)
  t220 = (v7430 ^ v7423)
  t221 = -(v7170)
  t222 = (v7432 | v7365)
  t223 = concat(0x0, ((v7469 == 0) ? 0x1 : 0x0))
  t224 = (v7548 * v7541)
  t225 = (v7550 - v7170)
  t226 = (v7556 - v7170)
  t227 = (v7609 + v7601)
  t228 = (v7690 | v3335)
  t229 = (v7699 | v7692)
  t230 = (v7701 | v7047)
  t231 = (v7715 - v6769)
  t232 = (v7708 * v7717)
  t233 = (v7725 + v6769)
  t234 = (v7748 - v7180)
  t235 = (v7762 - v7180)
  t236 = (v7953 | v5625)
  t237 = (v7962 * v7955)
  t238 = (v7970 * v7955)
  t239 = (v7978 + v7982)
  t240 = (v7998 + v7990)
  t241 = (v8020 + v8012)
  t242 = (v8034 + v7982)
  t243 = (v7964 + v4890)
  t244 = (v8094 + v8086)
  t245 = (v8096 + v6418)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = zext<?>(v2531)
  t331 = extract<63:56>(v3046)
  t332 = extract<55:48>(v3046)
  t333 = extract<47:40>(v3046)
  t334 = extract<39:32>(v3046)
  t335 = extract<31:24>(v2794)
  t336 = extract<23:16>(v2794)
  t337 = extract<15:8>(v2794)
  t338 = extract<63:56>(v3095)
  t339 = extract<55:48>(v3095)
  t340 = extract<47:40>(v3095)
  t341 = extract<39:32>(v3095)
  t342 = extract<31:24>(v3095)
  t343 = extract<23:16>(v3095)
  t344 = extract<15:8>(v3095)
  t345 = (v3311 - v3318)
  t346 = (extract<31:0>(v3350) & extract<31:0>(v3258))
  t347 = extract<63:56>(v3353)
  t348 = extract<55:48>(v3353)
  t349 = extract<47:40>(v3353)
  t350 = extract<39:32>(v3353)
  t351 = extract<31:24>(v3352)
  t352 = extract<23:16>(v3352)
  t353 = extract<15:8>(v3352)
  t354 = extract<31:0>(v3985)
  t355 = (v4071 & 0x1fffff)
  t356 = (v4004 & 0x1fffff)
  t357 = extract<31:0>(v4100)
  t358 = (extract<31:0>(v4100) & 0x1fffff)
  t359 = (v4114 & 0x1fffff)
  t360 = extract<31:24>(v4210)
  t361 = extract<23:16>(v4210)
  t362 = extract<15:8>(v4210)
  t363 = extract<31:24>(v4225)
  t364 = extract<23:16>(v4225)
  t365 = extract<15:8>(v4225)
  t366 = extract<31:0>(v4242)
  t367 = (v4249 & 0x1fffff)
  t368 = extract<31:24>(v4252)
  t369 = extract<23:16>(v4252)
  t370 = extract<15:8>(v4252)
  t371 = (v4117 - v4210)
  t372 = extract<31:0>(v4282)
  t373 = (v4509 + v4284)
  t374 = (v4518 & 0x1fffff)
  t375 = (0x1fffff & v4518)
  t376 = extract<31:0>(v4655)
  t377 = (v4252 - v4529)
  t378 = (v4284 & 0x1fffff)
  t379 = (((((v4747 == 1) ? 0x1 : 0x0) & (((~(v4276) & ~(v4280)) == 1) ? 0x1 : 0x0)) | (((~(v4709) & ~(v4713)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4655))
  t380 = zext<?>(v4826)
  t381 = extract<63:56>(v4850)
  t382 = extract<55:48>(v4850)
  t383 = extract<47:40>(v4850)
  t384 = extract<39:32>(v4850)
  t385 = extract<31:24>(v4850)
  t386 = extract<23:16>(v4850)
  t387 = extract<15:8>(v4850)
  t388 = extract<63:56>(v4951)
  t389 = extract<55:48>(v4951)
  t390 = extract<47:40>(v4951)
  t391 = extract<39:32>(v4951)
  t392 = extract<31:24>(v4951)
  t393 = extract<23:16>(v4951)
  t394 = extract<15:8>(v4951)
  t395 = (v5292 - v5299)
  t396 = (extract<31:0>(v5318) & extract<31:0>(v5239))
  t397 = extract<63:56>(v5363)
  t398 = extract<55:48>(v5363)
  t399 = extract<47:40>(v5363)
  t400 = extract<39:32>(v5363)
  t401 = extract<31:24>(v5362)
  t402 = extract<23:16>(v5362)
  t403 = extract<15:8>(v5362)
  t404 = extract<63:56>(v6418)
  t405 = extract<55:48>(v6418)
  t406 = extract<47:40>(v6418)
  t407 = extract<39:32>(v6418)
  t408 = extract<31:24>(v6418)
  t409 = extract<23:16>(v6418)
  t410 = extract<15:8>(v6418)
  t411 = extract<31:0>(v4970)
  t412 = (v6487 & 0x2bb911a1)
  t413 = extract<63:56>(v6539)
  t414 = extract<55:48>(v6539)
  t415 = extract<47:40>(v6539)
  t416 = extract<39:32>(v6539)
  t417 = extract<31:24>(v6539)
  t418 = extract<23:16>(v6539)
  t419 = extract<15:8>(v6539)
  t420 = (extract<31:0>(v6616) & 0x3cfdcb04)
  t421 = (v6541 - v6508)
  t422 = (extract<31:0>(v6646) | v6623)
  t423 = (v6508 - v6480)
  t424 = (extract<31:0>(v6609) + zext<?>(v6658))
  t425 = extract<63:56>(v6675)
  t426 = extract<55:48>(v6675)
  t427 = extract<47:40>(v6675)
  t428 = extract<39:32>(v6675)
  t429 = extract<31:24>(v6675)
  t430 = extract<23:16>(v6675)
  t431 = extract<15:8>(v6675)
  t432 = extract<63:56>(v6688)
  t433 = extract<55:48>(v6688)
  t434 = extract<47:40>(v6688)
  t435 = extract<39:32>(v6688)
  t436 = extract<31:24>(v6688)
  t437 = extract<23:16>(v6688)
  t438 = extract<15:8>(v6688)
  t439 = extract<63:56>(v6701)
  t440 = extract<55:48>(v6701)
  t441 = extract<47:40>(v6701)
  t442 = extract<39:32>(v6701)
  t443 = extract<31:24>(v6701)
  t444 = extract<23:16>(v6701)
  t445 = extract<15:8>(v6701)
  t446 = extract<63:56>(v6714)
  t447 = extract<55:48>(v6714)
  t448 = extract<47:40>(v6714)
  t449 = extract<39:32>(v6714)
  t450 = extract<31:24>(v6714)
  t451 = extract<23:16>(v6714)
  t452 = extract<15:8>(v6714)
  t453 = extract<63:56>(v6731)
  t454 = extract<55:48>(v6731)
  t455 = extract<47:40>(v6731)
  t456 = extract<39:32>(v6731)
  t457 = extract<31:24>(v6731)
  t458 = extract<23:16>(v6731)
  t459 = extract<15:8>(v6731)
  t460 = (v6664 - v6648)
  t461 = (v6744 + 0x5e7ee582)
  t462 = extract<63:56>(v7473)
  t463 = extract<55:48>(v7473)
  t464 = extract<47:40>(v7473)
  t465 = extract<39:32>(v7473)
  t466 = extract<31:24>(v7473)
  t467 = extract<23:16>(v7473)
  t468 = extract<15:8>(v7473)
  t469 = extract<63:56>(v6852)
  t470 = extract<55:48>(v6852)
  t471 = extract<47:40>(v6852)
  t472 = extract<39:32>(v6852)
  t473 = extract<31:24>(v6852)
  t474 = extract<23:16>(v6852)
  t475 = extract<15:8>(v6852)
  t476 = extract<63:56>(v7671)
  t477 = extract<55:48>(v7671)
  t478 = extract<47:40>(v7671)
  t479 = extract<39:32>(v7671)
  t480 = extract<31:24>(v7671)
  t481 = extract<23:16>(v7671)
  t482 = extract<15:8>(v7671)
  t483 = extract<63:56>(v7729)
  t484 = extract<55:48>(v7729)
  t485 = extract<47:40>(v7729)
  t486 = extract<39:32>(v7729)
  t487 = extract<31:24>(v7729)
  t488 = extract<23:16>(v7729)
  t489 = extract<15:8>(v7729)
  t490 = extract<63:56>(v7816)
  t491 = extract<55:48>(v7816)
  t492 = extract<47:40>(v7816)
  t493 = extract<39:32>(v7816)
  t494 = extract<31:24>(v7816)
  t495 = extract<23:16>(v7816)
  t496 = extract<15:8>(v7816)
  t497 = extract<7:0>(v8172)
  t498 = (0x2 * extract<7:0>(v8172))
  t499 = (0x3 * extract<7:0>(v8172))
  t500 = (0x4 * extract<7:0>(v8172))
  t501 = (0x5 * extract<7:0>(v8172))
  t502 = (0x6 * extract<7:0>(v8172))
  t503 = (0x7 * extract<7:0>(v8172))
  t504 = (0x8 * extract<7:0>(v8172))
  t505 = (0x9 * extract<7:0>(v8172))
  t506 = (0xa * extract<7:0>(v8172))
  t507 = (0xb * extract<7:0>(v8172))
  t508 = (0xc * extract<7:0>(v8172))
  t509 = (0xd * extract<7:0>(v8172))
  t510 = (0xe * extract<7:0>(v8172))
  t511 = (0xf * extract<7:0>(v8172))
  t512 = (0x10 * extract<7:0>(v8172))
  t513 = (0x11 * extract<7:0>(v8172))
  t514 = (0x12 * extract<7:0>(v8172))
  t515 = (0x13 * extract<7:0>(v8172))
  t516 = (0x14 * extract<7:0>(v8172))
  t517 = (0x15 * extract<7:0>(v8172))
  t518 = (0x16 * extract<7:0>(v8172))
  t519 = (0x17 * extract<7:0>(v8172))
  t520 = (0x18 * extract<7:0>(v8172))
  t521 = (0x19 * extract<7:0>(v8172))
  t522 = (0x1a * extract<7:0>(v8172))
  t523 = (0x1b * extract<7:0>(v8172))
  t524 = (0x1c * extract<7:0>(v8172))
  t525 = (0x1d * extract<7:0>(v8172))
  t526 = (0x1e * extract<7:0>(v8172))
  t527 = (0x1f * extract<7:0>(v8172))
  t528 = (0x20 * extract<7:0>(v8172))
  t529 = (0x21 * extract<7:0>(v8172))
  t530 = (0x22 * extract<7:0>(v8172))
  t531 = (0x23 * extract<7:0>(v8172))
  t532 = (0x24 * extract<7:0>(v8172))
  t533 = (0x25 * extract<7:0>(v8172))
  t534 = (0x26 * extract<7:0>(v8172))
  t535 = (0x27 * extract<7:0>(v8172))
  t536 = (0x28 * extract<7:0>(v8172))
  t537 = (0x29 * extract<7:0>(v8172))
  t538 = (0x2a * extract<7:0>(v8172))
  t539 = (0x2b * extract<7:0>(v8172))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417df3f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14088facd: mov rbp, rsp
    rbp = v2770;

    // 0x14088fad7: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14088fadf: movzx r15d, byte ptr [r12 + 0x120]
    r15 = t1;

    // 0x14088fae8: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14088fb48: imul rdx, rcx
    rdx = v2882;

    // 0x14088fb77: mov r14, rcx
    r14 = v2941;

    // 0x14088fb92: mov rdi, r11
    rdi = v2792;

    // 0x14088fbb2: mov r9, r15
    r9 = v2795;

    // 0x14088fbb5: xor r9, r8
    r9 = t2;

    // 0x14088fbb8: imul r9, r8
    r9 = t3;

    // 0x14088fbbc: mov rcx, r9
    rcx = v3006;

    // 0x14088fbbf: shr rcx, 0x3c
    rcx = t4;

    // 0x14088fbc3: mov rdi, r9
    rdi = v3006;

    // 0x14088fbc6: shr rdi, 0x20
    rdi = t5;

    // 0x14088fbca: shr rdi, cl
    rdi = t6;

    // 0x14088fbcd: xor rdi, r9
    rdi = t7;

    // 0x14088fbda: mov r10, r15
    r10 = v2795;

    // 0x14088fbdd: mov r13, r15
    r13 = v2795;

    // 0x14088fbe0: xor r10, r9
    r10 = t8;

    // 0x14088fbe3: imul r10, r9
    r10 = t9;

    // 0x14088fbe7: mov rcx, r10
    rcx = v3055;

    // 0x14088fbea: shr rcx, 0x3c
    rcx = t10;

    // 0x14088fbee: mov r15, r10
    r15 = v3055;

    // 0x14088fbf1: shr r15, 0x20
    r15 = t11;

    // 0x14088fbf5: shr r15, cl
    r15 = t12;

    // 0x14088fbf8: imul rdi, r8
    rdi = t13;

    // 0x14088fbfc: xor r15, r10
    r15 = t14;

    // 0x14088fbff: imul r15, r9
    r15 = t15;

    // 0x14088fc03: xor rdi, r15
    rdi = t16;

    // 0x14088fc12: xor r8, rdi
    r8 = t17;

    // 0x14088fc15: setne cl
    rcx = t18;

    // 0x14088fc29: mov r9, r13
    r9 = v3046;

    // 0x14088fc30: xor r9, rdi
    r9 = t19;

    // 0x14088fc33: imul r9, rdi
    r9 = t20;

    // 0x14088fc37: mov rcx, r9
    rcx = v3157;

    // 0x14088fc3a: shr rcx, 0x3c
    rcx = t21;

    // 0x14088fc3e: mov r10, r9
    r10 = v3157;

    // 0x14088fc41: shr r10, 0x20
    r10 = t22;

    // 0x14088fc45: shr r10, cl
    r10 = t23;

    // 0x14088fc48: xor r10, r9
    r10 = t24;

    // 0x14088fc4b: imul r10, rdi
    r10 = t25;

    // 0x14088fc4f: xor r10, r15
    r10 = t26;

    // 0x14088fc62: xor rcx, r10
    rcx = t27;

    // 0x14088fc65: setne dil
    rdi = t28;

    // 0x14088fc72: or rcx, r8
    rcx = t29;

    // 0x14088fc75: sete dil
    rdi = t30;

    // 0x14088fc83: mov r9, r13
    r9 = v3046;

    // 0x14088fc86: xor r9, r8
    r9 = t31;

    // 0x14088fc89: imul r9, r8
    r9 = t32;

    // 0x14088fc8d: mov rcx, r9
    rcx = v3271;

    // 0x14088fc90: shr rcx, 0x3c
    rcx = t33;

    // 0x14088fc94: mov r10, r9
    r10 = v3271;

    // 0x14088fc97: shr r10, 0x20
    r10 = t34;

    // 0x14088fc9b: shr r10, cl
    r10 = t35;

    // 0x14088fc9e: xor r10, r9
    r10 = t36;

    // 0x14088fca1: imul r10, r8
    r10 = t37;

    // 0x14088fca5: xor r10, r15
    r10 = t38;

    // 0x14088fcb8: setne r8b
    r8 = t39;

    // 0x14088fcc8: sete cl
    rcx = t40;

    // 0x14088fccb: and ecx, edi
    rcx = t41;

    // 0x14088fccd: mov rdi, rcx
    rdi = v3353;

    // 0x14088fcf1: imul rsi, rdi
    rsi = t42;

    // 0x14088fcf5: add rcx, rsi
    rcx = t43;

    // 0x14088fd02: add rbx, rcx
    rbx = v3438;

    // 0x14088fd0c: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14088fd19: mov r11, r15
    r11 = v3469;

    // 0x14088fd1f: mov r10, r15
    r10 = v3469;

    // 0x14088fd30: mov rdx, rdi
    rdx = v3498;

    // 0x14088fd3e: mov rax, rcx
    rax = v3511;

    // 0x14088fd4c: add rax, r9
    rax = v3524;

    // 0x14088fd4f: mov r8, rax
    r8 = v3528;

    // 0x14088fd52: add rax, rdx
    rax = v3504;

    // 0x14088fd65: mov r13, rdx
    r13 = v3555;

    // 0x14088fd70: add rbx, rbx
    rbx = v3566;

    // 0x14088fd78: add rax, rdx
    rax = v3581;

    // 0x14088fd7b: mov rsi, rax
    rsi = v3583;

    // 0x14088fd7e: sub rax, rbx
    rax = v3583;

    // 0x14088fda0: mov r14, r15
    r14 = v3469;

    // 0x14088fdae: add r14, r11
    r14 = v3634;

    // 0x14088fdb8: add r14, r10
    r14 = v3659;

    // 0x14088fdbf: add rdi, r14
    rdi = v3663;

    // 0x14088fdc6: add rcx, rdi
    rcx = v3678;

    // 0x14088fdcd: mov r10, r13
    r10 = v3562;

    // 0x14088fde4: mov rcx, r13
    rcx = v3562;

    // 0x14088fe28: mov rax, r15
    rax = v3469;

    // 0x14088fe32: mov r9, r15
    r9 = v3469;

    // 0x14088fe4d: mov rdx, rsi
    rdx = v3919;

    // 0x14088fe5f: add rdx, rdi
    rdx = v3932;

    // 0x14088fe71: add r8, rdx
    r8 = v3947;

    // 0x14088fe74: mov r12, qword ptr [r12 + 0xf8]
    r12 = v2053;

    // 0x14088fe84: lea r10d, [r8 + r12]
    r10 = t44;

    // 0x14088fe88: mov ecx, r10d
    rcx = t44;

    // 0x14088fe8b: sub r10d, edi
    r10 = t44;

    // 0x14088fea2: mov rdi, r12
    rdi = v3985;

    // 0x14088fea5: shr rdi, 0x14
    rdi = t45;

    // 0x14088fea9: mov rdx, r8
    rdx = v3977;

    // 0x14088feb8: mov r14d, r12d
    r14 = t46;

    // 0x14088febb: and r14d, edi
    r14 = t47;

    // 0x14088febe: and ecx, edi
    rcx = t48;

    // 0x14088fec0: and r10d, edi
    r10 = t49;

    // 0x14088fec3: mov rbx, r12
    rbx = v3985;

    // 0x14088fec6: shr rbx, 0x15
    rbx = t50;

    // 0x14088fece: lea r13d, [rdx + rbx]
    r13 = t51;

    // 0x14088fed2: and ebx, edi
    rbx = t52;

    // 0x14088feec: add r13d, r15d
    r13 = t51;

    // 0x14088feef: mov ecx, r13d
    rcx = t51;

    // 0x14088fef2: sub r13d, r8d
    r13 = t51;

    // 0x14088fef5: sub r13d, r14d
    r13 = t51;

    // 0x14088fef8: mov r14d, r13d
    r14 = t51;

    // 0x14088fefb: shl r13, 0x15
    r13 = t53;

    // 0x14088feff: or r10, r13
    r10 = t54;

    // 0x14088ff02: mov r13d, ecx
    r13 = t51;

    // 0x14088ff05: and r13d, edi
    r13 = t55;

    // 0x14088ff0c: and r14d, edi
    r14 = t56;

    // 0x14088ff13: mov rcx, r12
    rcx = v3985;

    // 0x14088ff16: shr rcx, 0x2a
    rcx = t57;

    // 0x14088ff1a: mov r14d, ecx
    r14 = t58;

    // 0x14088ff1d: and r14d, edi
    r14 = t59;

    // 0x14088ff2a: seta r14b
    r14 = t60;

    // 0x14088ff2e: mov ebx, r14d
    rbx = t61;

    // 0x14088ff5e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3955;

    // 0x14088ff66: mov rax, qword ptr [rbp - 0xa8]
    rax = v3469;

    // 0x14088ff82: or r13d, ebx
    r13 = t61;

    // 0x14088ff85: mov r9, r11
    r9 = v4037;

    // 0x14088ff8e: mov rax, qword ptr [rbp - 0x60]
    rax = v4019;

    // 0x14088ffb3: mov rdx, r12
    rdx = v3985;

    // 0x14088ffb6: shr rdx, 0x29
    rdx = t62;

    // 0x14088ffbd: add ecx, r9d
    rcx = t63;

    // 0x14088ffc0: add ecx, r13d
    rcx = t64;

    // 0x14088ffc3: mov ebx, ecx
    rbx = t64;

    // 0x14088ffc5: and ebx, edi
    rbx = t65;

    // 0x14088ffc9: mov eax, dword ptr [rbp - 8]
    rax = t55;

    // 0x14088ffff: and r11, r10
    r11 = t66;

    // 0x140890002: sub ecx, r8d
    rcx = t64;

    // 0x140890005: and edi, ecx
    rdi = t67;

    // 0x140890007: shl rcx, 0x2a
    rcx = t68;

    // 0x14089000b: or r11, rcx
    r11 = t69;

    // 0x14089000e: mov rcx, r12
    rcx = v3985;

    // 0x140890011: shr rcx, 0x3f
    rcx = t70;

    // 0x14089001c: xor ecx, r10d
    rcx = t71;

    // 0x14089001f: shr r12, 0x3e
    r12 = t72;

    // 0x140890029: xor r12d, ecx
    r12 = t71;

    // 0x14089002f: seta al
    rax = t73;

    // 0x140890036: mov esi, dword ptr [rbp - 0x58]
    rsi = t74;

    // 0x140890039: or sil, r14b
    rsi = t75;

    // 0x14089003c: add r9d, r13d
    r9 = t61;

    // 0x140890046: sete cl
    rcx = t76;

    // 0x140890049: and cl, sil
    rcx = t77;

    // 0x14089004c: or cl, al
    rcx = t78;

    // 0x14089004e: xor cl, r12b
    rcx = t79;

    // 0x140890064: sete bl
    rbx = t80;

    // 0x140890067: and bl, dl
    rbx = t81;

    // 0x140890069: or bl, al
    rbx = t81;

    // 0x14089006b: xor bl, cl
    rbx = t82;

    // 0x14089006d: movzx eax, bl
    rax = t83;

    // 0x140890070: shl rax, 0x3f
    rax = t84;

    // 0x140890074: btr r11, 0x3f
    r11 = t85;

    // 0x140890079: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3852;

    // 0x140890080: sub r11, rdx
    r11 = t86;

    // 0x140890083: add r11, rax
    r11 = t87;

    // 0x14089008a: mov rax, r11
    rax = v4850;

    // 0x14089008d: mov r11, qword ptr [rbp - 0x20]
    r11 = v2850;

    // 0x140890091: imul rax, r11
    rax = v4869;

    // 0x14089009f: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2797;

    // 0x1408900a9: mov r14, qword ptr [rbp - 0x88]
    r14 = v2673;

    // 0x1408900b0: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x1408900c1: sub rcx, rax
    rcx = t88;

    // 0x1408900ce: add rsi, rcx
    rsi = t89;

    // 0x1408900d1: add rax, rdx
    rax = t90;

    // 0x1408900d4: mov r13, qword ptr [rbp - 0x48]
    r13 = v2941;

    // 0x1408900dc: add rsi, rax
    rsi = v4937;

    // 0x1408900e3: mov r15, qword ptr [r14 + 0x158]
    r15 = v2059;

    // 0x1408900f4: mov rdi, r15
    rdi = v4970;

    // 0x1408900f7: xor rdi, rsi
    rdi = t91;

    // 0x1408900fa: imul rdi, rsi
    rdi = t92;

    // 0x1408900fe: mov rcx, rdi
    rcx = v4983;

    // 0x140890101: shr rcx, 0x3c
    rcx = t93;

    // 0x140890105: mov rdx, rdi
    rdx = v4983;

    // 0x140890108: shr rdx, 0x20
    rdx = t94;

    // 0x14089010c: shr rdx, cl
    rdx = t95;

    // 0x140890119: mov r9, r15
    r9 = v4970;

    // 0x14089011c: xor r9, r8
    r9 = t96;

    // 0x14089011f: imul r9, r8
    r9 = t97;

    // 0x140890123: mov rcx, r9
    rcx = v5023;

    // 0x140890126: shr rcx, 0x3c
    rcx = t98;

    // 0x14089012a: mov rax, r9
    rax = v5023;

    // 0x14089012d: shr rax, 0x20
    rax = t99;

    // 0x140890131: shr rax, cl
    rax = t100;

    // 0x140890134: xor rdx, rdi
    rdx = t101;

    // 0x140890137: imul rdx, rsi
    rdx = t102;

    // 0x14089013b: xor rax, r9
    rax = t103;

    // 0x14089013e: imul rax, r8
    rax = t104;

    // 0x140890142: xor rdx, rax
    rdx = t105;

    // 0x14089014f: add rdi, rdx
    rdi = t106;

    // 0x14089015c: mov rsi, r15
    rsi = v4970;

    // 0x14089015f: xor rsi, rdx
    rsi = t107;

    // 0x140890162: imul rsi, rdx
    rsi = t108;

    // 0x140890166: mov rcx, rsi
    rcx = v5102;

    // 0x140890169: shr rcx, 0x3c
    rcx = t109;

    // 0x14089016d: mov r8, rsi
    r8 = v5102;

    // 0x140890170: shr r8, 0x20
    r8 = t110;

    // 0x140890174: shr r8, cl
    r8 = t111;

    // 0x140890177: xor r8, rsi
    r8 = t112;

    // 0x14089017a: imul r8, rdx
    r8 = t113;

    // 0x14089017e: xor r8, rax
    r8 = t114;

    // 0x14089018b: xor rsi, r8
    rsi = t115;

    // 0x140890198: mov r8, r15
    r8 = v4970;

    // 0x14089019b: xor r8, rdx
    r8 = t116;

    // 0x14089019e: imul r8, rdx
    r8 = t117;

    // 0x1408901a2: mov rcx, r8
    rcx = v5169;

    // 0x1408901a5: shr rcx, 0x3c
    rcx = t118;

    // 0x1408901a9: mov r9, r8
    r9 = v5169;

    // 0x1408901ac: shr r9, 0x20
    r9 = t119;

    // 0x1408901b0: shr r9, cl
    r9 = t120;

    // 0x1408901b3: xor r9, r8
    r9 = t121;

    // 0x1408901b6: imul r9, rdx
    r9 = t122;

    // 0x1408901ba: xor r9, rax
    r9 = t123;

    // 0x1408901c7: xor rcx, r9
    rcx = t124;

    // 0x1408901cc: or rcx, rsi
    rcx = t125;

    // 0x1408901cf: sete dl
    rdx = t126;

    // 0x1408901dc: mov r8, r15
    r8 = v4970;

    // 0x1408901df: xor r8, rsi
    r8 = t127;

    // 0x1408901e2: imul r8, rsi
    r8 = t128;

    // 0x1408901e6: mov rcx, r8
    rcx = v5252;

    // 0x1408901e9: shr rcx, 0x3c
    rcx = t129;

    // 0x1408901ed: mov r9, r8
    r9 = v5252;

    // 0x1408901f0: shr r9, 0x20
    r9 = t130;

    // 0x1408901f4: shr r9, cl
    r9 = t131;

    // 0x1408901f7: xor r9, r8
    r9 = t132;

    // 0x1408901fa: imul r9, rsi
    r9 = t133;

    // 0x1408901fe: xor r9, rax
    r9 = t134;

    // 0x140890210: sete cl
    rcx = t135;

    // 0x140890213: mov r10, rcx
    r10 = v5316;

    // 0x140890224: mov r9, rsi
    r9 = v5320;

    // 0x14089022e: mov rcx, r9
    rcx = v5333;

    // 0x140890235: mov rax, r9
    rax = v5333;

    // 0x14089023f: and r10d, edx
    r10 = t136;

    // 0x140890242: mov r14, r10
    r14 = v5363;

    // 0x14089025a: mov r9, rsi
    r9 = v5320;

    // 0x140890264: mov rcx, r9
    rcx = v5405;

    // 0x14089026b: mov rdx, r9
    rdx = v5405;

    // 0x140890289: mov r9, rsi
    r9 = v5320;

    // 0x140890293: mov rcx, r9
    rcx = v5463;

    // 0x14089029a: mov r10, r9
    r10 = v5463;

    // 0x1408902d5: mov r9, rsi
    r9 = v5320;

    // 0x1408902df: mov rcx, r9
    rcx = v5546;

    // 0x1408902e6: mov r10, r9
    r10 = v5546;

    // 0x140890307: imul rdi, r14
    rdi = t137;

    // 0x14089030b: mov rdx, rbx
    rdx = v4879;

    // 0x140890317: mov r14, rdx
    r14 = v5606;

    // 0x14089031a: mov r10, r11
    r10 = v4871;

    // 0x14089032e: sub rdx, rdi
    rdx = t138;

    // 0x140890331: imul rdx, r9
    rdx = v5645;

    // 0x14089033f: mov r11, r9
    r11 = v5671;

    // 0x14089034c: mov r9, rsi
    r9 = v5320;

    // 0x140890356: mov rcx, r9
    rcx = v5686;

    // 0x14089035d: mov rbx, r9
    rbx = v5686;

    // 0x14089037c: add rdx, rdi
    rdx = t139;

    // 0x14089037f: mov rax, rbx
    rax = v5744;

    // 0x140890382: sub rax, rdx
    rax = t140;

    // 0x14089038f: mov r9, qword ptr [rbp - 0x30]
    r9 = v3046;

    // 0x140890393: xor r9, r8
    r9 = t141;

    // 0x140890396: imul r9, r8
    r9 = t142;

    // 0x14089039a: mov rcx, r9
    rcx = v5791;

    // 0x14089039d: shr rcx, 0x3c
    rcx = t143;

    // 0x1408903a1: mov rdi, r9
    rdi = v5791;

    // 0x1408903a4: shr rdi, 0x20
    rdi = t144;

    // 0x1408903a8: shr rdi, cl
    rdi = t145;

    // 0x1408903b5: add r10, rax
    r10 = t146;

    // 0x1408903c6: sub r11, rdx
    r11 = t147;

    // 0x1408903c9: sub r11, r10
    r11 = v5836;

    // 0x1408903cc: xor rdi, r9
    rdi = t148;

    // 0x1408903cf: imul rdi, r8
    rdi = t149;

    // 0x1408903d3: xor rdi, qword ptr [rbp - 0x18]
    rdi = t150;

    // 0x1408903e8: sub rdi, rdx
    rdi = t151;

    // 0x1408903eb: sub rdi, r10
    rdi = v5896;

    // 0x1408903ee: sub rdi, r11
    rdi = v5904;

    // 0x1408903fb: mov rbx, rsi
    rbx = v5320;

    // 0x140890405: mov rcx, rbx
    rcx = v5931;

    // 0x14089040c: mov r9, rbx
    r9 = v5931;

    // 0x140890420: add rax, rdi
    rax = t152;

    // 0x140890434: mov rbx, rsi
    rbx = v5320;

    // 0x14089043e: mov rcx, rbx
    rcx = v5992;

    // 0x140890445: mov rdi, rbx
    rdi = v5992;

    // 0x140890470: mov r14, rsi
    r14 = v5320;

    // 0x14089047a: mov rcx, r14
    rcx = v6059;

    // 0x140890481: mov r9, r14
    r9 = v6059;

    // 0x14089049f: mov r14, rsi
    r14 = v5320;

    // 0x1408904a9: mov rcx, r14
    rcx = v6117;

    // 0x1408904b0: mov r12, r14
    r12 = v6117;

    // 0x1408904e1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3353;

    // 0x1408904e5: mov rbx, r13
    rbx = v4945;

    // 0x140890500: mov r14, rcx
    r14 = v6226;

    // 0x140890518: mov rcx, rsi
    rcx = v6255;

    // 0x14089051f: mov r9, rsi
    r9 = v6255;

    // 0x140890537: mov rcx, r9
    rcx = v6295;

    // 0x14089053a: sub rcx, rdx
    rcx = t153;

    // 0x14089053d: sub rcx, r10
    rcx = v6315;

    // 0x140890540: sub rcx, r11
    rcx = v6323;

    // 0x140890543: sub rcx, rax
    rcx = v6331;

    // 0x140890550: add rsi, rcx
    rsi = t154;

    // 0x140890553: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x14089055a: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x140890561: add rdx, rcx
    rdx = t155;

    // 0x140890564: add rdx, r10
    rdx = v6372;

    // 0x140890567: add rdx, r11
    rdx = v6380;

    // 0x14089056a: add rdx, rax
    rdx = v6388;

    // 0x140890577: add rax, rdx
    rax = t156;

    // 0x14089057e: add rax, rsi
    rax = v6406;

    // 0x140890585: mov rax, qword ptr [rbp - 0x70]
    rax = v3746;

    // 0x14089058d: add rax, qword ptr [rbp - 0x78]
    rax = v3562;

    // 0x140890591: mov rdx, qword ptr [rbx + 0x150]
    rdx = v2403;

    // 0x140890598: sub rdx, rax
    rdx = v6454;

    // 0x14089059b: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6456;

    // 0x1408905a0: add rdx, rax
    rdx = v6464;

    // 0x1408905a3: mov rcx, r15
    rcx = v4970;

    // 0x1408905b0: and rcx, rsi
    rcx = t157;

    // 0x1408905b3: mov eax, r15d
    rax = t158;

    // 0x1408905b6: and eax, 0x2bb911a1
    rax = t159;

    // 0x1408905bb: add rax, rax
    rax = t160;

    // 0x1408905be: lea r9, [r15 + 0x2bb911a1]
    r9 = t161;

    // 0x1408905c5: and r9, rsi
    r9 = t162;

    // 0x1408905c8: neg rax
    rax = t163;

    // 0x1408905cb: add rax, r15
    rax = t164;

    // 0x1408905ce: add rax, 0x2bb911a1
    rax = t165;

    // 0x1408905d4: mov r12, r15
    r12 = v4970;

    // 0x1408905d7: and rax, rsi
    rax = t166;

    // 0x1408905da: mov r10, qword ptr [rbx + 8]
    r10 = v2048;

    // 0x1408905e8: imul rdi, r10
    rdi = t167;

    // 0x1408905ec: sub r10, rdx
    r10 = t168;

    // 0x1408905ef: mov r8, r10
    r8 = v6556;

    // 0x1408905f2: mov r15, qword ptr [rbp - 0x20]
    r15 = v5715;

    // 0x1408905fa: sub rdi, rdx
    rdi = t169;

    // 0x1408905fd: sub rdi, r8
    rdi = v6572;

    // 0x140890600: mov r14, qword ptr [rbp - 0x28]
    r14 = v5879;

    // 0x140890608: mov rsi, r12
    rsi = v6539;

    // 0x140890612: mov r11, r12
    r11 = v6539;

    // 0x140890615: shr r11, 0x21
    r11 = t170;

    // 0x140890619: shr rsi, 0x20
    rsi = t171;

    // 0x14089061d: and esi, 0x3cfdcb04
    rsi = t172;

    // 0x140890629: seta r13b
    r13 = t173;

    // 0x14089062d: or r13d, esi
    r13 = t174;

    // 0x140890633: adc r11d, 0
    r11 = t175;

    // 0x140890637: mov rsi, qword ptr [rbx + 0x30]
    rsi = v2050;

    // 0x14089063b: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x140890643: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x14089064e: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x14089065c: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x140890674: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3450;

    // 0x14089067b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4951;

    // 0x140890683: sub r11d, r13d
    r11 = t176;

    // 0x140890686: add r11d, 0x5e7ee582
    r11 = t177;

    // 0x14089068d: shl r11, 0x21
    r11 = t178;

    // 0x140890691: or r11, rax
    r11 = t179;

    // 0x140890694: mov rax, r11
    rax = v6769;

    // 0x140890697: sub rax, rdx
    rax = t180;

    // 0x14089069a: sub rax, r8
    rax = v6778;

    // 0x14089069d: add r8, rdi
    r8 = v6590;

    // 0x1408906a0: sub rax, rdi
    rax = v6786;

    // 0x1408906a3: add rdx, r8
    rdx = v6468;

    // 0x1408906a6: sub r10, r8
    r10 = v6556;

    // 0x1408906a9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6193;

    // 0x1408906b1: add rdx, rax
    rdx = v6810;

    // 0x1408906b4: sub r10, rax
    r10 = v6818;

    // 0x1408906bc: add r10, rdx
    r10 = v6832;

    // 0x1408906c9: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2797;

    // 0x1408906d3: sub rsi, r8
    rsi = t181;

    // 0x1408906e0: add rdx, rsi
    rdx = t182;

    // 0x1408906fb: or r12, r15
    r12 = v6566;

    // 0x1408906fe: mov rdi, r12
    rdi = v6918;

    // 0x140890712: mov r14, rbx
    r14 = v6862;

    // 0x140890715: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2792;

    // 0x140890722: sub rsi, rdi
    rsi = v6952;

    // 0x140890732: sub rdx, rdi
    rdx = v6881;

    // 0x140890735: add rdi, r8
    rdi = v6864;

    // 0x14089073c: sub rdx, r13
    rdx = v6978;

    // 0x14089073f: add rdi, r13
    rdi = v6986;

    // 0x14089074f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6226;

    // 0x140890757: add r15, rdx
    r15 = v7016;

    // 0x14089075d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2911;

    // 0x140890764: or rdx, rsi
    rdx = v7045;

    // 0x14089076e: or rax, rcx
    rax = v6826;

    // 0x140890771: or rax, rdx
    rax = v7047;

    // 0x14089077e: imul rdx, rax
    rdx = v7079;

    // 0x14089078f: imul r13, rbx
    r13 = v6942;

    // 0x1408907a0: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6701;

    // 0x1408907a7: sub rdi, rax
    rdi = t183;

    // 0x1408907b4: add rdx, rdi
    rdx = t184;

    // 0x1408907b7: or rcx, rsi
    rcx = v7024;

    // 0x1408907ba: or rcx, r12
    rcx = v6918;

    // 0x1408907ce: add r9, rcx
    r9 = v7148;

    // 0x1408907d1: mov r8, qword ptr [rbp - 0x68]
    r8 = v4850;

    // 0x1408907d5: imul r8, qword ptr [rbp - 0x10]
    r8 = v7164;

    // 0x1408907da: add r8, qword ptr [rbp - 0xa0]
    r8 = t185;

    // 0x1408907eb: mov r14, qword ptr [rbp - 0x70]
    r14 = v6675;

    // 0x1408907ef: mov rax, r14
    rax = v7180;

    // 0x1408907f2: xor rax, rbx
    rax = t186;

    // 0x1408907f5: imul rax, rbx
    rax = t187;

    // 0x1408907f9: mov rcx, rax
    rcx = v7191;

    // 0x1408907fc: shr rcx, 0x3c
    rcx = t188;

    // 0x140890800: mov rsi, rax
    rsi = v7191;

    // 0x140890803: shr rsi, 0x20
    rsi = t189;

    // 0x140890807: shr rsi, cl
    rsi = t190;

    // 0x14089080a: xor rsi, rax
    rsi = t191;

    // 0x140890817: mov rdx, r14
    rdx = v7180;

    // 0x14089081a: xor rdx, rdi
    rdx = t192;

    // 0x14089081d: imul rdx, rdi
    rdx = t193;

    // 0x140890821: mov rcx, rdx
    rcx = v7238;

    // 0x140890824: shr rcx, 0x3c
    rcx = t194;

    // 0x140890828: mov rax, rdx
    rax = v7238;

    // 0x14089082b: shr rax, 0x20
    rax = t195;

    // 0x14089082f: shr rax, cl
    rax = t196;

    // 0x140890832: imul rsi, rbx
    rsi = t197;

    // 0x140890836: xor rax, rdx
    rax = t198;

    // 0x140890839: imul rax, rdi
    rax = t199;

    // 0x14089083d: xor rax, rsi
    rax = t200;

    // 0x14089084a: mov rdi, r14
    rdi = v7180;

    // 0x14089084d: xor rdi, rdx
    rdi = t201;

    // 0x140890850: imul rdi, rdx
    rdi = t202;

    // 0x140890854: mov rcx, rdi
    rcx = v7300;

    // 0x140890857: shr rcx, 0x3c
    rcx = t203;

    // 0x14089085b: mov rbx, rdi
    rbx = v7300;

    // 0x14089085e: shr rbx, 0x20
    rbx = t204;

    // 0x140890862: shr rbx, cl
    rbx = t205;

    // 0x14089086f: xor rcx, rax
    rcx = t206;

    // 0x140890872: xor rbx, rdi
    rbx = t207;

    // 0x140890875: imul rbx, rdx
    rbx = t208;

    // 0x140890879: xor rbx, rsi
    rbx = t209;

    // 0x140890886: xor rdx, rbx
    rdx = t210;

    // 0x140890889: or rdx, rcx
    rdx = t211;

    // 0x140890896: mov rdi, r14
    rdi = v7180;

    // 0x140890899: xor rdi, rax
    rdi = t212;

    // 0x14089089c: imul rdi, rax
    rdi = t213;

    // 0x1408908a0: mov rcx, rdi
    rcx = v7383;

    // 0x1408908a3: shr rcx, 0x3c
    rcx = t214;

    // 0x1408908a7: mov rbx, rdi
    rbx = v7383;

    // 0x1408908aa: shr rbx, 0x20
    rbx = t215;

    // 0x1408908ae: shr rbx, cl
    rbx = t216;

    // 0x1408908b1: xor rbx, rdi
    rbx = t217;

    // 0x1408908b4: imul rbx, rax
    rbx = t218;

    // 0x1408908b8: xor rbx, rsi
    rbx = t219;

    // 0x1408908c5: xor rsi, rbx
    rsi = t220;

    // 0x1408908c8: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3469;

    // 0x1408908cf: mov rax, rbx
    rax = v7439;

    // 0x1408908d2: sub rax, r8
    rax = t221;

    // 0x1408908d5: mov rcx, rax
    rcx = v7443;

    // 0x1408908df: or rsi, rdx
    rsi = t222;

    // 0x1408908e2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x1408908e9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6418;

    // 0x140890906: mov r15, rdx
    r15 = v7471;

    // 0x140890909: setne dil
    rdi = t223;

    // 0x140890914: or rdi, rbx
    rdi = v7532;

    // 0x140890921: imul rdx, rdi
    rdx = t224;

    // 0x140890936: sub rdx, r8
    rdx = t225;

    // 0x140890939: sub rdx, rcx
    rdx = v7563;

    // 0x14089093c: mov r10, qword ptr [rbp - 0x28]
    r10 = v5879;

    // 0x140890944: sub rsi, r8
    rsi = t226;

    // 0x140890947: sub rsi, rcx
    rsi = v7585;

    // 0x14089094a: sub rsi, rdx
    rsi = v7593;

    // 0x140890957: add rdi, rsi
    rdi = t227;

    // 0x14089095a: add rdx, rcx
    rdx = v7453;

    // 0x14089095d: sub rax, rdx
    rax = v7443;

    // 0x140890960: add rdx, r8
    rdx = v7170;

    // 0x140890963: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6193;

    // 0x14089096b: sub rax, rdi
    rax = v7627;

    // 0x14089096e: add rdx, rdi
    rdx = v7635;

    // 0x140890971: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6226;

    // 0x140890979: add rdx, rax
    rdx = v7657;

    // 0x140890983: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3231;

    // 0x14089098a: or rcx, qword ptr [rbp - 0xd8]
    rcx = t228;

    // 0x140890991: mov rax, qword ptr [rbp - 0xe8]
    rax = v3122;

    // 0x140890998: or rax, rcx
    rax = t229;

    // 0x14089099b: or rax, qword ptr [rbp - 0x98]
    rax = t230;

    // 0x1408909a2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6539;

    // 0x1408909a9: sub rcx, r11
    rcx = t231;

    // 0x1408909ac: imul rax, rcx
    rax = t232;

    // 0x1408909b0: add rax, r11
    rax = t233;

    // 0x1408909ba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6714;

    // 0x1408909c1: sub rdx, r14
    rdx = t234;

    // 0x1408909c8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6688;

    // 0x1408909cc: sub rcx, r14
    rcx = t235;

    // 0x1408909cf: lea rax, [r12 + r14]
    rax = v7180;

    // 0x1408909d3: sub rcx, r12
    rcx = v7764;

    // 0x1408909d6: sub rdx, r12
    rdx = v7750;

    // 0x1408909dd: add rax, rcx
    rax = v7772;

    // 0x1408909e0: sub rdx, rcx
    rdx = v7782;

    // 0x1408909e7: mov r11, rsi
    r11 = v7665;

    // 0x1408909ea: add rdx, rax
    rdx = v7794;

    // 0x1408909f4: mov rax, qword ptr [rbp - 0x58]
    rax = v5744;

    // 0x1408909f8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6295;

    // 0x1408909ff: mov r9, qword ptr [rbp - 0x40]
    r9 = v6359;

    // 0x140890a17: sub rdx, rcx
    rdx = v7839;

    // 0x140890a1a: mov rsi, rdx
    rsi = v7871;

    // 0x140890a2a: add rcx, rax
    rcx = v7849;

    // 0x140890a3e: add rax, rdx
    rax = v7901;

    // 0x140890a5c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5363;

    // 0x140890a60: or rcx, qword ptr [rbp - 0x10]
    rcx = t236;

    // 0x140890a6e: imul rax, rcx
    rax = t237;

    // 0x140890a83: imul r9, rcx
    r9 = t238;

    // 0x140890a91: lea rdx, [r9 + rcx]
    rdx = t239;

    // 0x140890a9a: sub r9, rdx
    r9 = v7978;

    // 0x140890aa7: add rsi, r9
    rsi = t240;

    // 0x140890aae: sub r9, rsi
    r9 = v7990;

    // 0x140890abb: add rdi, r9
    rdi = t241;

    // 0x140890ac2: sub r9, rdi
    r9 = v8012;

    // 0x140890ac5: add r9, rcx
    r9 = t242;

    // 0x140890acc: add rax, qword ptr [rbp - 0x80]
    rax = t243;

    // 0x140890ad0: add rax, rdx
    rax = v8054;

    // 0x140890ad3: add rax, rsi
    rax = v8062;

    // 0x140890ad6: add rax, rdi
    rax = v8070;

    // 0x140890ad9: add rax, r9
    rax = v8078;

    // 0x140890ae6: add rcx, rax
    rcx = t244;

    // 0x140890ae9: add rcx, qword ptr [rbp - 0x30]
    rcx = t245;

    // 0x140890aed: mov r12, r15
    r12 = v7530;

    // 0x140890af7: pop rbp
    rbp = v2057;

    // 0x140454a25: mov rsp, r12
    rsp = v8112;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6852;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7030;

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
    r9 = v7156;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7671;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7729;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7816;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140454a35: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x1403ba187: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417df404: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417df415: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14088facc: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14088fadf: movzx r15d, byte ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t330;

    // 0x14088faf0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x99;
    *(uint8_t*)0x7fff001feda6 = 0x58;
    *(uint8_t*)0x7fff001feda5 = 0x3b;
    *(uint8_t*)0x7fff001feda4 = 0xfe;
    *(uint8_t*)0x7fff001feda3 = 0x1b;
    *(uint8_t*)0x7fff001feda2 = 0xa2;
    *(uint8_t*)0x7fff001feda1 = 0x76;
    *(uint64_t*)0x7fff001feda0 = v2797;

    // 0x14088fb0e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x69da75f886025829;

    // 0x14088fb11: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14088fb21: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x69da75f88602582a;

    // 0x14088fb27: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2850;

    // 0x14088fb58: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd13cc987a8fd5207;

    // 0x14088fb5e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2911;

    // 0x14088fb71: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd13cc987a8fd5208;

    // 0x14088fb7a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2941;

    // 0x14088fc18: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3122;

    // 0x14088fc2c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v3046;

    // 0x14088fc52: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t338;
    *(uint8_t*)0x7fff001fee1e = t339;
    *(uint8_t*)0x7fff001fee1d = t340;
    *(uint8_t*)0x7fff001fee1c = t341;
    *(uint8_t*)0x7fff001fee1b = t342;
    *(uint8_t*)0x7fff001fee1a = t343;
    *(uint8_t*)0x7fff001fee19 = t344;
    *(uint64_t*)0x7fff001fee18 = v3095;

    // 0x14088fc69: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3231;

    // 0x14088fcb5: cmp r10, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x14088fcbc: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3335;

    // 0x14088fccb: and ecx, edi
    *(bytes<0>*)<sym> = t346;

    // 0x14088fcd0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t347;
    *(uint8_t*)0x7fff001fedfe = t348;
    *(uint8_t*)0x7fff001fedfd = t349;
    *(uint8_t*)0x7fff001fedfc = t350;
    *(uint8_t*)0x7fff001fedfb = t351;
    *(uint8_t*)0x7fff001fedfa = t352;
    *(uint8_t*)0x7fff001fedf9 = t353;
    *(uint64_t*)0x7fff001fedf8 = v3353;

    // 0x14088fcd7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x14088fd05: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x58;
    *(uint8_t*)0x7fff001fed6e = 0x2c;
    *(uint8_t*)0x7fff001fed6d = 0x73;
    *(uint8_t*)0x7fff001fed6c = 0x2f;
    *(uint8_t*)0x7fff001fed6b = 0x9e;
    *(uint8_t*)0x7fff001fed6a = 0x13;
    *(uint8_t*)0x7fff001fed69 = 0x7a;
    *(uint64_t*)0x7fff001fed68 = v3450;

    // 0x14088fd93: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088fdc9: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3562;

    // 0x14088fdd7: cmp r9, r8
    *(bytes<0>*)<sym> = v3524;

    // 0x14088fdde: cmp r13, r8
    *(bytes<0>*)<sym> = v3562;

    // 0x14088fdee: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3746;

    // 0x14088fe05: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088fe1c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xeb;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x40;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x2f;
    *(uint8_t*)0x7fff001fed92 = 0x32;
    *(uint8_t*)0x7fff001fed91 = 0x5f;
    *(uint64_t*)0x7fff001fed90 = v3852;

    // 0x14088fe2b: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3469;

    // 0x14088fe3f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x14088fe5b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3932;

    // 0x14088fe69: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3955;

    // 0x14088fe84: lea r10d, [r8 + r12]
    *(bytes<0>*)<sym> = t354;

    // 0x14088fe9b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4019;

    // 0x14088feb8: mov r14d, r12d
    *(bytes<0>*)<sym> = t354;

    // 0x14088febb: and r14d, edi
    *(bytes<0>*)<sym> = t355;

    // 0x14088febe: and ecx, edi
    *(bytes<0>*)<sym> = t356;

    // 0x14088fec0: and r10d, edi
    *(bytes<0>*)<sym> = t356;

    // 0x14088fece: lea r13d, [rdx + rbx]
    *(bytes<0>*)<sym> = t357;

    // 0x14088fed2: and ebx, edi
    *(bytes<0>*)<sym> = t358;

    // 0x14088fed7: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088fee1: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088fee8: mov dword ptr [rbp - 0x10], r14d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14088ff05: and r13d, edi
    *(bytes<0>*)<sym> = t359;

    // 0x14088ff08: mov dword ptr [rbp - 8], r13d
    *(uint8_t*)0x7fff001fee2b = t360;
    *(uint8_t*)0x7fff001fee2a = t361;
    *(uint8_t*)0x7fff001fee29 = t362;
    *(uint32_t*)0x7fff001fee28 = v4210;

    // 0x14088ff0c: and r14d, edi
    *(bytes<0>*)<sym> = t359;

    // 0x14088ff0f: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint32_t*)0x7fff001fedf0 = v4225;

    // 0x14088ff1a: mov r14d, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x14088ff1d: and r14d, edi
    *(bytes<0>*)<sym> = t367;

    // 0x14088ff20: mov dword ptr [rbp - 0x80], r14d
    *(uint8_t*)0x7fff001fedb3 = t368;
    *(uint8_t*)0x7fff001fedb2 = t369;
    *(uint8_t*)0x7fff001fedb1 = t370;
    *(uint32_t*)0x7fff001fedb0 = v4252;

    // 0x14088ff27: cmp ebx, r13d
    *(bytes<0>*)<sym> = t371;

    // 0x14088ff2e: mov ebx, r14d
    *(bytes<0>*)<sym> = t372;

    // 0x14088ff31: mov dword ptr [rbp - 0x58], r14d
    *(uint32_t*)0x7fff001fedd8 = t372;

    // 0x14088ff35: mov dword ptr [rbp - 0x50], r15d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14088ff3f: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088ff92: cmp qword ptr [rbp - 0x28], rax
    *(bytes<0>*)<sym> = v3932;

    // 0x14088ff9a: cmp r11, rax
    *(bytes<0>*)<sym> = v4037;

    // 0x14088ffbd: add ecx, r9d
    *(bytes<0>*)<sym> = t366;

    // 0x14088ffc0: add ecx, r13d
    *(bytes<0>*)<sym> = t373;

    // 0x14088ffc5: and ebx, edi
    *(bytes<0>*)<sym> = t374;

    // 0x14088ffcc: cmp dword ptr [rbp - 0x40], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088ffde: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140890005: and edi, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x14089001c: xor ecx, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x14089002c: cmp dword ptr [rbp - 0x80], ebx
    *(bytes<0>*)<sym> = t377;

    // 0x140890036: mov esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t372;

    // 0x14089003f: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t378;

    // 0x140890051: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089005d: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089006d: movzx eax, bl
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x140890086: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v4850;

    // 0x1408900b7: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v4890;

    // 0x1408900df: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v4951;

    // 0x14089020d: cmp r9, rax
    *(bytes<0>*)<sym> = t395;

    // 0x14089023f: and r10d, edx
    *(bytes<0>*)<sym> = t396;

    // 0x140890245: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t397;
    *(uint8_t*)0x7fff001fedd6 = t398;
    *(uint8_t*)0x7fff001fedd5 = t399;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint8_t*)0x7fff001fedd3 = t401;
    *(uint8_t*)0x7fff001fedd2 = t402;
    *(uint8_t*)0x7fff001fedd1 = t403;
    *(uint64_t*)0x7fff001fedd0 = v5363;

    // 0x140890320: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5625;

    // 0x14089036a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5715;

    // 0x140890378: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x81;
    *(uint8_t*)0x7fff001fedde = 0x47;
    *(uint8_t*)0x7fff001feddd = 0x1d;
    *(uint8_t*)0x7fff001feddc = 0xf8;
    *(uint8_t*)0x7fff001feddb = 0x82;
    *(uint8_t*)0x7fff001fedda = 0xc6;
    *(uint8_t*)0x7fff001fedd9 = 0x60;
    *(uint64_t*)0x7fff001fedd8 = v5744;

    // 0x1408903e0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5879;

    // 0x1408904eb: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6193;

    // 0x140890503: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6226;

    // 0x140890533: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0xf3;
    *(uint8_t*)0x7fff001feded = 0xe6;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0xce;
    *(uint8_t*)0x7fff001fedea = 0x4c;
    *(uint8_t*)0x7fff001fede9 = 0x9f;
    *(uint64_t*)0x7fff001fede8 = v6295;

    // 0x14089055d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc1;
    *(uint8_t*)0x7fff001fedf6 = 0x6d;
    *(uint8_t*)0x7fff001fedf5 = 0xa0;
    *(uint8_t*)0x7fff001fedf4 = 0x4;
    *(uint8_t*)0x7fff001fedf3 = 0x29;
    *(uint8_t*)0x7fff001fedf2 = 0x66;
    *(uint8_t*)0x7fff001fedf1 = 0xed;
    *(uint64_t*)0x7fff001fedf0 = v6359;

    // 0x140890581: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t404;
    *(uint8_t*)0x7fff001fee06 = t405;
    *(uint8_t*)0x7fff001fee05 = t406;
    *(uint8_t*)0x7fff001fee04 = t407;
    *(uint8_t*)0x7fff001fee03 = t408;
    *(uint8_t*)0x7fff001fee02 = t409;
    *(uint8_t*)0x7fff001fee01 = t410;
    *(uint64_t*)0x7fff001fee00 = v6418;

    // 0x1408905b3: mov eax, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x1408905b6: and eax, 0x2bb911a1
    *(bytes<0>*)<sym> = t412;

    // 0x14089060b: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t413;
    *(uint8_t*)0x7fff001fed76 = t414;
    *(uint8_t*)0x7fff001fed75 = t415;
    *(uint8_t*)0x7fff001fed74 = t416;
    *(uint8_t*)0x7fff001fed73 = t417;
    *(uint8_t*)0x7fff001fed72 = t418;
    *(uint8_t*)0x7fff001fed71 = t419;
    *(uint64_t*)0x7fff001fed70 = v6539;

    // 0x14089061d: and esi, 0x3cfdcb04
    *(bytes<0>*)<sym> = t420;

    // 0x140890626: cmp rax, r9
    *(bytes<0>*)<sym> = t421;

    // 0x14089062d: or r13d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x140890630: cmp r9, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x140890633: adc r11d, 0
    *(bytes<0>*)<sym> = t424;

    // 0x14089063f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t425;
    *(uint8_t*)0x7fff001fedc6 = t426;
    *(uint8_t*)0x7fff001fedc5 = t427;
    *(uint8_t*)0x7fff001fedc4 = t428;
    *(uint8_t*)0x7fff001fedc3 = t429;
    *(uint8_t*)0x7fff001fedc2 = t430;
    *(uint8_t*)0x7fff001fedc1 = t431;
    *(uint64_t*)0x7fff001fedc0 = v6675;

    // 0x14089064a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t432;
    *(uint8_t*)0x7fff001fedbe = t433;
    *(uint8_t*)0x7fff001fedbd = t434;
    *(uint8_t*)0x7fff001fedbc = t435;
    *(uint8_t*)0x7fff001fedbb = t436;
    *(uint8_t*)0x7fff001fedba = t437;
    *(uint8_t*)0x7fff001fedb9 = t438;
    *(uint64_t*)0x7fff001fedb8 = v6688;

    // 0x140890655: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t439;
    *(uint8_t*)0x7fff001fed86 = t440;
    *(uint8_t*)0x7fff001fed85 = t441;
    *(uint8_t*)0x7fff001fed84 = t442;
    *(uint8_t*)0x7fff001fed83 = t443;
    *(uint8_t*)0x7fff001fed82 = t444;
    *(uint8_t*)0x7fff001fed81 = t445;
    *(uint64_t*)0x7fff001fed80 = v6701;

    // 0x140890663: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t446;
    *(uint8_t*)0x7fff001fed7e = t447;
    *(uint8_t*)0x7fff001fed7d = t448;
    *(uint8_t*)0x7fff001fed7c = t449;
    *(uint8_t*)0x7fff001fed7b = t450;
    *(uint8_t*)0x7fff001fed7a = t451;
    *(uint8_t*)0x7fff001fed79 = t452;
    *(uint64_t*)0x7fff001fed78 = v6714;

    // 0x14089067f: mov qword ptr [r9 + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = t453;
    *(uint8_t*)0x7fff001ff00e = t454;
    *(uint8_t*)0x7fff001ff00d = t455;
    *(uint8_t*)0x7fff001ff00c = t456;
    *(uint8_t*)0x7fff001ff00b = t457;
    *(uint8_t*)0x7fff001ff00a = t458;
    *(uint8_t*)0x7fff001ff009 = t459;
    *(uint64_t*)0x7fff001ff008 = v6731;

    // 0x140890683: sub r11d, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x140890686: add r11d, 0x5e7ee582
    *(bytes<0>*)<sym> = t461;

    // 0x140890767: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7047;

    // 0x1408908ed: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t462;
    *(uint8_t*)0x7fff001fee46 = t463;
    *(uint8_t*)0x7fff001fee45 = t464;
    *(uint8_t*)0x7fff001fee44 = t465;
    *(uint8_t*)0x7fff001fee43 = t466;
    *(uint8_t*)0x7fff001fee42 = t467;
    *(uint8_t*)0x7fff001fee41 = t468;
    *(uint64_t*)0x7fff001fee40 = v7473;

    // 0x1408908f0: mov qword ptr [rdx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t469;
    *(uint8_t*)0x7fff001fee4e = t470;
    *(uint8_t*)0x7fff001fee4d = t471;
    *(uint8_t*)0x7fff001fee4c = t472;
    *(uint8_t*)0x7fff001fee4b = t473;
    *(uint8_t*)0x7fff001fee4a = t474;
    *(uint8_t*)0x7fff001fee49 = t475;
    *(uint64_t*)0x7fff001fee48 = v6852;

    // 0x1408908f4: mov qword ptr [rdx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7030;

    // 0x1408908f8: mov qword ptr [rdx + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7095;

    // 0x1408908ff: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7156;

    // 0x14089097c: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
    *(uint64_t*)0x7fff001fef30 = v7671;

    // 0x1408909b3: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
    *(uint64_t*)0x7fff001fef98 = v7729;

    // 0x1408909ed: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v7816;

    // 0x140890a41: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x19;
    *(uint8_t*)0x7fff001fefde = 0xfa;
    *(uint8_t*)0x7fff001fefdd = 0x93;
    *(uint8_t*)0x7fff001fefdc = 0x8f;
    *(uint8_t*)0x7fff001fefdb = 0x1;
    *(uint8_t*)0x7fff001fefda = 0xc4;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v7913;

    // 0x140890a55: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x30;
    *(uint8_t*)0x7fff001fefe6 = 0x6c;
    *(uint8_t*)0x7fff001fefe5 = 0xf4;
    *(uint8_t*)0x7fff001fefe4 = 0x47;
    *(uint8_t*)0x7fff001fefe3 = 0xe2;
    *(uint8_t*)0x7fff001fefe2 = 0x9f;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v7934;

    // 0x140454a28: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x140454a2d;

    // 0x140454a35: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x140454a39;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;
```
