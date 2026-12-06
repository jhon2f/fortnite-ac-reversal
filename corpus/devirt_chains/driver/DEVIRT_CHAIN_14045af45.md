# Devirtualized pseudocode — chain driver_14045af45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045af45` |
| seed | `0xbed48e8748b2984d` |
| insns_emulated | `4000` |
| expected_insns | `1363` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1249 |
| raw mem_writes | 6733 |
| stmts after lifting | 2912 |
| constant-only writes before fold | 1562 |
| constant-only writes after fold  | 1562 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 892 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001ff0d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1420
```

## CSE common sub-expressions

```
    t1 = (v3049 ^ v3047)
    t2 = (v3053 * v3047)
    t3 = (v3064 >> 0x3c)
    t4 = (v3073 >> 0x20)
    t5 = (v3075 >> (zext<64>(extract<7:0>(v3066)) & 0x3f))
    t6 = (v3082 ^ v3060)
    t7 = (v3096 ^ v3100)
    t8 = (v3102 * v3100)
    t9 = (v3113 >> 0x3c)
   t10 = (v3122 >> 0x20)
   t11 = (v3124 >> (zext<64>(extract<7:0>(v3115)) & 0x3f))
   t12 = (v3089 * v3047)
   t13 = (v3131 ^ v3109)
   t14 = (v3142 * v3100)
   t15 = (v3149 ^ v3138)
   t16 = (v3160 ^ v3153)
   t17 = concat(0x0, ((v3174 == 0) ? 0x1 : 0x0))
   t18 = (v3189 ^ v3204)
   t19 = (v3206 * v3204)
   t20 = (v3217 >> 0x3c)
   t21 = (v3226 >> 0x20)
   t22 = (v3228 >> (zext<64>(extract<7:0>(v3219)) & 0x3f))
   t23 = (v3235 ^ v3213)
   t24 = (v3242 * v3204)
   t25 = (v3249 ^ v3138)
   t26 = (v3271 ^ v3253)
   t27 = concat(0x0, ((v3285 == 0) ? 0x1 : 0x0))
   t28 = (v3280 | v3169)
   t29 = concat(0x0, ((v3301 == 1) ? 0x1 : 0x0))
   t30 = (v3305 ^ v3307)
   t31 = (v3309 * v3307)
   t32 = (v3320 >> 0x3c)
   t33 = (v3329 >> 0x20)
   t34 = (v3331 >> (zext<64>(extract<7:0>(v3322)) & 0x3f))
   t35 = (v3338 ^ v3316)
   t36 = (v3345 * v3307)
   t37 = (v3352 ^ v3138)
   t38 = concat(0x0, ((v3378 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3378 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3397)
   t41 = (v3752 ^ v3750)
   t42 = (v3754 * v3750)
   t43 = (v3765 >> 0x3c)
   t44 = (v3774 >> 0x20)
   t45 = (v3776 >> (zext<64>(extract<7:0>(v3767)) & 0x3f))
   t46 = (v3783 ^ v3761)
   t47 = (v3790 * v3750)
   t48 = (v3805 ^ v3803)
   t49 = (v3807 * v3803)
   t50 = (v3818 >> 0x3c)
   t51 = (v3827 >> 0x20)
   t52 = (v3829 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t53 = (v3836 ^ v3814)
   t54 = (v3843 * v3803)
   t55 = (v3850 ^ v3801)
   t56 = (v3865 ^ v3863)
   t57 = (v3867 * v3863)
   t58 = (v3878 >> 0x3c)
   t59 = (v3887 >> 0x20)
   t60 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t61 = (v3903 ^ v3854)
   t62 = (v3896 ^ v3874)
   t63 = (v3912 * v3863)
   t64 = (v3919 ^ v3861)
   t65 = (v3941 ^ v3923)
   t66 = (v3943 | v3905)
   t67 = (v3959 ^ v3957)
   t68 = (v3961 * v3957)
   t69 = (v3972 >> 0x3c)
   t70 = (v3981 >> 0x20)
   t71 = (v3983 >> (zext<64>(extract<7:0>(v3974)) & 0x3f))
   t72 = (v3990 ^ v3968)
   t73 = (v3997 * v3957)
   t74 = (v4004 ^ v3861)
   t75 = (v4015 ^ v4008)
   t76 = (v4017 | v3950)
   t77 = concat(0x0, ((v4054 == 1) ? 0x1 : 0x0))
   t78 = (v4071 ^ v4069)
   t79 = (v4073 * v4069)
   t80 = (v4084 >> 0x3c)
   t81 = (v4093 >> 0x20)
   t82 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t83 = (v4111 ^ v4109)
   t84 = (v4113 * v4109)
   t85 = (v4124 >> 0x3c)
   t86 = (v4133 >> 0x20)
   t87 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
   t88 = (v4102 ^ v4080)
   t89 = (v4149 * v4069)
   t90 = (v4142 ^ v4120)
   t91 = (v4160 * v4109)
   t92 = (v4167 ^ v4156)
   t93 = (v4205 ^ v4192)
   t94 = (v4207 * v4192)
   t95 = (v4218 >> 0x3c)
   t96 = (v4227 >> 0x20)
   t97 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t98 = (v4236 ^ v4214)
   t99 = (v4243 * v4192)
  t100 = (v4250 ^ v4156)
  t101 = (v3748 ^ v4286)
  t102 = (v4288 * v4286)
  t103 = (v4299 >> 0x3c)
  t104 = (v4308 >> 0x20)
  t105 = (v4310 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
  t106 = (v4317 ^ v4295)
  t107 = (v4324 * v4286)
  t108 = (v4331 ^ v4156)
  t109 = concat(extract<63:8>(v4335), ((v4350 == 1) ? 0x1 : 0x0))
  t110 = (v3287 | v3176)
  t111 = (v4617 | v4610)
  t112 = concat(0xce8baad386e577, ((v4280 == 1) ? 0x1 : 0x0))
  t113 = concat(0xce8baad386e577, (((v4280 == 1) ? 0x1 : 0x0) & ((v4350 == 1) ? 0x1 : 0x0)))
  t114 = concat(0xce8baad386e577, ((((v4280 == 1) ? 0x1 : 0x0) & ((v4350 == 1) ? 0x1 : 0x0)) & ((v4186 == 1) ? 0x1 : 0x0)))
  t115 = zext<?>(v4674)
  t116 = (v4718 | v4619)
  t117 = (v4734 * v4732)
  t118 = extract<127:64>((zext<?>(v4734) * 0xd24c963a0a1a558c))
  t119 = (v4741 * v4725)
  t120 = (v4737 + v4743)
  t121 = (v4757 * v4391)
  t122 = (v4774 * v4759)
  t123 = (v4791 - v4391)
  t124 = (v4801 + v4793)
  t125 = (v4793 - v4813)
  t126 = (v4471 + v4828)
  t127 = (v4736 + v5014)
  t128 = ((v5035 + v4747) + zext<?>(v5018))
  t129 = (v5312 - v4391)
  t130 = (v5325 + v5305)
  t131 = (v5341 + v5333)
  t132 = (v5351 + v4391)
  t133 = (v5412 * v4755)
  t134 = (v5378 + v5420)
  t135 = (v5437 - v5435)
  t136 = (v5447 + v5439)
  t137 = (v5435 + v4553)
  t138 = (v5472 + v5457)
  t139 = (v5488 - v5480)
  t140 = (v6535 >> 0x29)
  t141 = (v6571 & v6533)
  t142 = (v6682 >> 0x21)
  t143 = (v6649 & v6707)
  t144 = (v6630 >> 0x22)
  t145 = zext<?>(v6738)
  t146 = (v6651 & v6707)
  t147 = (v6762 << 0x22)
  t148 = (v6770 | v6747)
  t149 = (v6777 - v6520)
  t150 = (v7516 - v7520)
  t151 = (v7520 + v7506)
  t152 = (v7567 * v7569)
  t153 = (v7575 + v7577)
  t154 = (v7687 ^ v7689)
  t155 = (v7691 * v7689)
  t156 = (v7702 >> 0x3c)
  t157 = (v7711 >> 0x20)
  t158 = (v7713 >> (zext<64>(extract<7:0>(v7704)) & 0x3f))
  t159 = (v7720 ^ v7698)
  t160 = (v7740 * v7689)
  t161 = (v7747 ^ v3138)
  t162 = (v7771 * v7569)
  t163 = (v7788 * v7773)
  t164 = (v7794 + v7790)
  t165 = (v7790 - v7806)
  t166 = (v7518 + v7829)
  t167 = (v7939 + v7758)
  t168 = (v7941 * v7569)
  t169 = (v7953 - v7949)
  t170 = (v7963 + v7949)
  t171 = (v7975 - v7967)
  t172 = (v7985 + v7977)
  t173 = (v8008 ^ v8004)
  t174 = (v8010 * v8004)
  t175 = (v8021 >> 0x3c)
  t176 = (v8030 >> 0x20)
  t177 = (v8032 >> (zext<64>(extract<7:0>(v8023)) & 0x3f))
  t178 = (v8039 ^ v8017)
  t179 = (v8060 * v8004)
  t180 = (v8067 ^ v3861)
  t181 = (v8089 - v8052)
  t182 = (v8116 - v8052)
  t183 = (v8134 + v8126)
  t184 = concat(extract<63:8>(v8126), ((v4280 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v8126), (((v4280 == 1) ? 0x1 : 0x0) & ((v4186 == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v8126), ((((v4280 == 1) ? 0x1 : 0x0) & ((v4186 == 1) ? 0x1 : 0x0)) & ((v4350 == 1) ? 0x1 : 0x0)))
  t187 = zext<?>(v8170)
  t188 = (v8182 ^ v8180)
  t189 = (v8184 * v8180)
  t190 = (v8195 >> 0x3c)
  t191 = (v8204 >> 0x20)
  t192 = (v8206 >> (zext<64>(extract<7:0>(v8197)) & 0x3f))
  t193 = (v8213 ^ v8191)
  t194 = (v8220 * v8180)
  t195 = (v8227 ^ v4156)
  t196 = (v8238 - v8052)
  t197 = (v8289 - v8257)
  t198 = (v8324 + v8316)
  t199 = (v8257 + v4352)
  t200 = (v8350 + v8342)
  t201 = (v8394 * v4759)
  t202 = (v8402 + v8408)
  t203 = (v8404 + v8408)
  t204 = (v8436 - v8438)
  t205 = (v8396 + v4391)
  t206 = (v8502 + v8438)
  t207 = zext<?>(v8620)
  t208 = (v4473 + v4903)
  t209 = (v8621 + v8633)
  t210 = (v4486 + v4956)
  t211 = (v8876 + v8878)
  t212 = (v7932 - v7751)
  t213 = (v8944 + v8936)
  t214 = (v8954 * v3398)
  t215 = (v8960 + v8956)
  t216 = (v8989 - v8987)
  t217 = (v4512 + v5498)
  t218 = (v8956 - v8974)
  t219 = (v9066 + v9058)
  t220 = (v7875 - v8987)
  t221 = (v9259 * v7773)
  t222 = (v9261 + v8987)
  t223 = (v9265 + v7806)
  t224 = (v9349 - v9351)
  t225 = (v9353 - v9361)
  t226 = (v9373 + v9371)
  t227 = (v9477 + v9479)
  t228 = (v9491 + v9479)
  t229 = (v9493 + v9479)
  t230 = (v9515 + v5420)
  t231 = (v9523 + v5457)
  t232 = (v9671 + v9663)
  t233 = (v9712 - v9704)
  t234 = (v9722 + v9714)
  t235 = (v9738 - v9704)
  t236 = (v9758 - v9748)
  t237 = (v9782 + v9780)
  t238 = (v9748 + v4352)
  t239 = (v9808 + v9800)
  t240 = (v9851 + v9843)
  t241 = (v9873 + v9865)
  t242 = (v9895 + v9887)
  t243 = (v9917 + v9909)
  t244 = (v9931 + v8970)
  t245 = (v9981 + v9973)
  t246 = (v9983 + v8375)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v3098)
  t332 = extract<55:48>(v3098)
  t333 = extract<47:40>(v3098)
  t334 = extract<39:32>(v3098)
  t335 = extract<31:24>(v3098)
  t336 = extract<23:16>(v3098)
  t337 = extract<15:8>(v3098)
  t338 = extract<63:56>(v3138)
  t339 = extract<55:48>(v3138)
  t340 = extract<47:40>(v3138)
  t341 = extract<39:32>(v3138)
  t342 = extract<31:24>(v3138)
  t343 = extract<23:16>(v3138)
  t344 = extract<15:8>(v3138)
  t345 = (v3356 - v3363)
  t346 = (extract<31:0>(v3395) & extract<31:0>(v3303))
  t347 = extract<63:56>(v3398)
  t348 = extract<55:48>(v3398)
  t349 = extract<47:40>(v3398)
  t350 = extract<39:32>(v3398)
  t351 = extract<31:24>(v3397)
  t352 = extract<23:16>(v3397)
  t353 = extract<15:8>(v3397)
  t354 = extract<63:56>(v3861)
  t355 = extract<55:48>(v3861)
  t356 = extract<47:40>(v3861)
  t357 = extract<39:32>(v3861)
  t358 = extract<31:24>(v3861)
  t359 = extract<23:16>(v3861)
  t360 = extract<15:8>(v3861)
  t361 = (v4171 - v4178)
  t362 = extract<63:56>(v3748)
  t363 = extract<55:48>(v3748)
  t364 = extract<47:40>(v3748)
  t365 = extract<39:32>(v3748)
  t366 = extract<31:24>(v3748)
  t367 = extract<23:16>(v3748)
  t368 = extract<15:8>(v3748)
  t369 = extract<63:56>(v4156)
  t370 = extract<55:48>(v4156)
  t371 = extract<47:40>(v4156)
  t372 = extract<39:32>(v4156)
  t373 = extract<31:24>(v4156)
  t374 = extract<23:16>(v4156)
  t375 = extract<15:8>(v4156)
  t376 = (v4265 - v4272)
  t377 = (v4335 - v4342)
  t378 = extract<63:56>(v4406)
  t379 = extract<55:48>(v4406)
  t380 = extract<47:40>(v4406)
  t381 = extract<39:32>(v4406)
  t382 = extract<31:24>(v4406)
  t383 = extract<23:16>(v4406)
  t384 = extract<15:8>(v4406)
  t385 = extract<63:56>(v4432)
  t386 = extract<55:48>(v4432)
  t387 = extract<47:40>(v4432)
  t388 = extract<39:32>(v4432)
  t389 = extract<31:24>(v4432)
  t390 = extract<23:16>(v4432)
  t391 = extract<15:8>(v4432)
  t392 = extract<63:56>(v4458)
  t393 = extract<55:48>(v4458)
  t394 = extract<47:40>(v4458)
  t395 = extract<39:32>(v4458)
  t396 = extract<31:24>(v4458)
  t397 = extract<23:16>(v4458)
  t398 = extract<15:8>(v4458)
  t399 = extract<63:56>(v4473)
  t400 = extract<55:48>(v4473)
  t401 = extract<47:40>(v4473)
  t402 = extract<39:32>(v4473)
  t403 = extract<31:24>(v4473)
  t404 = extract<23:16>(v4473)
  t405 = extract<15:8>(v4473)
  t406 = extract<63:56>(v4486)
  t407 = extract<55:48>(v4486)
  t408 = extract<47:40>(v4486)
  t409 = extract<39:32>(v4486)
  t410 = extract<31:24>(v4486)
  t411 = extract<23:16>(v4486)
  t412 = extract<15:8>(v4486)
  t413 = extract<63:56>(v4512)
  t414 = extract<55:48>(v4512)
  t415 = extract<47:40>(v4512)
  t416 = extract<39:32>(v4512)
  t417 = extract<31:24>(v4512)
  t418 = extract<23:16>(v4512)
  t419 = extract<15:8>(v4512)
  t420 = ((v4350 == 1) ? 0x1 : 0x0)
  t421 = ((((v4280 == 1) ? 0x1 : 0x0) & ((v4350 == 1) ? 0x1 : 0x0)) & ((v4186 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v4673)
  t423 = extract<63:56>(v4759)
  t424 = extract<55:48>(v4759)
  t425 = extract<47:40>(v4759)
  t426 = extract<39:32>(v4759)
  t427 = extract<31:24>(v4759)
  t428 = extract<23:16>(v4759)
  t429 = extract<15:8>(v4759)
  t430 = extract<63:56>(v4776)
  t431 = extract<55:48>(v4776)
  t432 = extract<47:40>(v4776)
  t433 = extract<39:32>(v4776)
  t434 = extract<31:24>(v4776)
  t435 = extract<23:16>(v4776)
  t436 = extract<15:8>(v4776)
  t437 = extract<63:56>(v4813)
  t438 = extract<55:48>(v4813)
  t439 = extract<47:40>(v4813)
  t440 = extract<39:32>(v4813)
  t441 = extract<31:24>(v4813)
  t442 = extract<23:16>(v4813)
  t443 = extract<15:8>(v4813)
  t444 = extract<63:56>(v4828)
  t445 = extract<55:48>(v4828)
  t446 = extract<47:40>(v4828)
  t447 = extract<39:32>(v4828)
  t448 = extract<31:24>(v4828)
  t449 = extract<23:16>(v4828)
  t450 = extract<15:8>(v4828)
  t451 = extract<63:56>(v4847)
  t452 = extract<55:48>(v4847)
  t453 = extract<47:40>(v4847)
  t454 = extract<39:32>(v4847)
  t455 = extract<31:24>(v4847)
  t456 = extract<23:16>(v4847)
  t457 = extract<15:8>(v4847)
  t458 = extract<63:56>((v4473 + v4903))
  t459 = extract<55:48>((v4473 + v4903))
  t460 = extract<47:40>((v4473 + v4903))
  t461 = extract<39:32>((v4473 + v4903))
  t462 = extract<31:24>((v4473 + v4903))
  t463 = extract<23:16>((v4473 + v4903))
  t464 = extract<15:8>((v4473 + v4903))
  t465 = extract<63:56>((v4486 + v4956))
  t466 = extract<55:48>((v4486 + v4956))
  t467 = extract<47:40>((v4486 + v4956))
  t468 = extract<39:32>((v4486 + v4956))
  t469 = extract<31:24>((v4486 + v4956))
  t470 = extract<23:16>((v4486 + v4956))
  t471 = extract<15:8>((v4486 + v4956))
  t472 = extract<63:56>(v5016)
  t473 = extract<55:48>(v5016)
  t474 = extract<47:40>(v5016)
  t475 = extract<39:32>(v5016)
  t476 = extract<31:24>(v5016)
  t477 = extract<23:16>(v5016)
  t478 = extract<15:8>(v5016)
  t479 = extract<63:56>(v5037)
  t480 = extract<55:48>(v5037)
  t481 = extract<47:40>(v5037)
  t482 = extract<39:32>(v5037)
  t483 = extract<31:24>(v5037)
  t484 = extract<23:16>(v5037)
  t485 = extract<15:8>(v5037)
  t486 = extract<63:56>(v4391)
  t487 = extract<55:48>(v4391)
  t488 = extract<47:40>(v4391)
  t489 = extract<39:32>(v4391)
  t490 = extract<31:24>(v4391)
  t491 = extract<23:16>(v4391)
  t492 = extract<15:8>(v4391)
  t493 = extract<63:56>(v5355)
  t494 = extract<55:48>(v5355)
  t495 = extract<47:40>(v5355)
  t496 = extract<39:32>(v5355)
  t497 = extract<31:24>(v5355)
  t498 = extract<23:16>(v5355)
  t499 = extract<15:8>(v5355)
  t500 = extract<63:56>(v5420)
  t501 = extract<55:48>(v5420)
  t502 = extract<47:40>(v5420)
  t503 = extract<39:32>(v5420)
  t504 = extract<31:24>(v5420)
  t505 = extract<23:16>(v5420)
  t506 = extract<15:8>(v5420)
  t507 = extract<63:56>(v5457)
  t508 = extract<55:48>(v5457)
  t509 = extract<47:40>(v5457)
  t510 = extract<39:32>(v5457)
  t511 = extract<31:24>(v5457)
  t512 = extract<23:16>(v5457)
  t513 = extract<15:8>(v5457)
  t514 = extract<63:56>(v5490)
  t515 = extract<55:48>(v5490)
  t516 = extract<47:40>(v5490)
  t517 = extract<39:32>(v5490)
  t518 = extract<31:24>(v5490)
  t519 = extract<23:16>(v5490)
  t520 = extract<15:8>(v5490)
  t521 = extract<63:56>((v4512 + v5498))
  t522 = extract<55:48>((v4512 + v5498))
  t523 = extract<47:40>((v4512 + v5498))
  t524 = extract<39:32>((v4512 + v5498))
  t525 = extract<31:24>((v4512 + v5498))
  t526 = extract<23:16>((v4512 + v5498))
  t527 = extract<15:8>((v4512 + v5498))
  t528 = (extract<31:0>(v6723) + zext<?>(v6732))
  t529 = extract<63:56>(v6784)
  t530 = extract<55:48>(v6784)
  t531 = extract<47:40>(v6784)
  t532 = extract<39:32>(v6784)
  t533 = extract<31:24>(v6784)
  t534 = extract<23:16>(v6784)
  t535 = extract<15:8>(v6784)
  t536 = extract<63:56>(v6803)
  t537 = extract<55:48>(v6803)
  t538 = extract<47:40>(v6803)
  t539 = extract<39:32>(v6803)
  t540 = extract<31:24>(v6803)
  t541 = extract<23:16>(v6803)
  t542 = extract<15:8>(v6803)
  t543 = extract<63:56>(v7544)
  t544 = extract<55:48>(v7544)
  t545 = extract<47:40>(v7544)
  t546 = extract<39:32>(v7544)
  t547 = extract<31:24>(v7544)
  t548 = extract<23:16>(v7544)
  t549 = extract<15:8>(v7544)
  t550 = extract<63:56>(v7579)
  t551 = extract<55:48>(v7579)
  t552 = extract<47:40>(v7579)
  t553 = extract<39:32>(v7579)
  t554 = extract<31:24>(v7579)
  t555 = extract<23:16>(v7579)
  t556 = extract<15:8>(v7579)
  t557 = extract<63:56>(v7751)
  t558 = extract<55:48>(v7751)
  t559 = extract<47:40>(v7751)
  t560 = extract<39:32>(v7751)
  t561 = extract<31:24>(v7751)
  t562 = extract<23:16>(v7751)
  t563 = extract<15:8>(v7751)
  t564 = extract<63:56>(v7773)
  t565 = extract<55:48>(v7773)
  t566 = extract<47:40>(v7773)
  t567 = extract<39:32>(v7773)
  t568 = extract<31:24>(v7773)
  t569 = extract<23:16>(v7773)
  t570 = extract<15:8>(v7773)
  t571 = extract<63:56>(v7806)
  t572 = extract<55:48>(v7806)
  t573 = extract<47:40>(v7806)
  t574 = extract<39:32>(v7806)
  t575 = extract<31:24>(v7806)
  t576 = extract<23:16>(v7806)
  t577 = extract<15:8>(v7806)
  t578 = extract<63:56>(v7837)
  t579 = extract<55:48>(v7837)
  t580 = extract<47:40>(v7837)
  t581 = extract<39:32>(v7837)
  t582 = extract<31:24>(v7837)
  t583 = extract<23:16>(v7837)
  t584 = extract<15:8>(v7837)
  t585 = extract<63:56>(v7856)
  t586 = extract<55:48>(v7856)
  t587 = extract<47:40>(v7856)
  t588 = extract<39:32>(v7856)
  t589 = extract<31:24>(v7856)
  t590 = extract<23:16>(v7856)
  t591 = extract<15:8>(v7856)
  t592 = extract<63:56>(v8071)
  t593 = extract<55:48>(v8071)
  t594 = extract<47:40>(v8071)
  t595 = extract<39:32>(v8071)
  t596 = extract<31:24>(v8071)
  t597 = extract<23:16>(v8071)
  t598 = extract<15:8>(v8071)
  t599 = ((((v4280 == 1) ? 0x1 : 0x0) & ((v4186 == 1) ? 0x1 : 0x0)) & ((v4350 == 1) ? 0x1 : 0x0))
  t600 = zext<?>(v8169)
  t601 = extract<63:56>(v8231)
  t602 = extract<55:48>(v8231)
  t603 = extract<47:40>(v8231)
  t604 = extract<39:32>(v8231)
  t605 = extract<31:24>(v8231)
  t606 = extract<23:16>(v8231)
  t607 = extract<15:8>(v8231)
  t608 = extract<63:56>(v8375)
  t609 = extract<55:48>(v8375)
  t610 = extract<47:40>(v8375)
  t611 = extract<39:32>(v8375)
  t612 = extract<31:24>(v8375)
  t613 = extract<23:16>(v8375)
  t614 = extract<15:8>(v8375)
  t615 = extract<63:56>(v8588)
  t616 = extract<55:48>(v8588)
  t617 = extract<47:40>(v8588)
  t618 = extract<39:32>(v8588)
  t619 = extract<31:24>(v8588)
  t620 = extract<23:16>(v8588)
  t621 = extract<15:8>(v8588)
  t622 = extract<31:0>(v3098)
  t623 = extract<63:56>(v8880)
  t624 = extract<55:48>(v8880)
  t625 = extract<47:40>(v8880)
  t626 = extract<39:32>(v8880)
  t627 = extract<31:24>(v8880)
  t628 = extract<23:16>(v8880)
  t629 = extract<15:8>(v8880)
  t630 = extract<63:56>(v8970)
  t631 = extract<55:48>(v8970)
  t632 = extract<47:40>(v8970)
  t633 = extract<39:32>(v8970)
  t634 = extract<31:24>(v8970)
  t635 = extract<23:16>(v8970)
  t636 = extract<15:8>(v8970)
  t637 = extract<63:56>(v9297)
  t638 = extract<55:48>(v9297)
  t639 = extract<47:40>(v9297)
  t640 = extract<39:32>(v9297)
  t641 = extract<31:24>(v9297)
  t642 = extract<23:16>(v9297)
  t643 = extract<15:8>(v9297)
  t644 = extract<63:56>(v9685)
  t645 = extract<55:48>(v9685)
  t646 = extract<47:40>(v9685)
  t647 = extract<39:32>(v9685)
  t648 = extract<31:24>(v9685)
  t649 = extract<23:16>(v9685)
  t650 = extract<15:8>(v9685)
  t651 = extract<63:56>(v9822)
  t652 = extract<55:48>(v9822)
  t653 = extract<47:40>(v9822)
  t654 = extract<39:32>(v9822)
  t655 = extract<31:24>(v9822)
  t656 = extract<23:16>(v9822)
  t657 = extract<15:8>(v9822)
  t658 = extract<7:0>(v10057)
  t659 = (0x2 * extract<7:0>(v10057))
  t660 = (0x3 * extract<7:0>(v10057))
  t661 = (0x4 * extract<7:0>(v10057))
  t662 = (0x5 * extract<7:0>(v10057))
  t663 = (0x6 * extract<7:0>(v10057))
  t664 = (0x7 * extract<7:0>(v10057))
  t665 = (0x8 * extract<7:0>(v10057))
  t666 = (0x9 * extract<7:0>(v10057))
  t667 = (0xa * extract<7:0>(v10057))
  t668 = (0xb * extract<7:0>(v10057))
  t669 = (0xc * extract<7:0>(v10057))
  t670 = (0xd * extract<7:0>(v10057))
  t671 = (0xe * extract<7:0>(v10057))
  t672 = (0xf * extract<7:0>(v10057))
  t673 = (0x10 * extract<7:0>(v10057))
  t674 = (0x11 * extract<7:0>(v10057))
  t675 = (0x12 * extract<7:0>(v10057))
  t676 = (0x13 * extract<7:0>(v10057))
  t677 = (0x14 * extract<7:0>(v10057))
  t678 = (0x15 * extract<7:0>(v10057))
  t679 = (0x16 * extract<7:0>(v10057))
  t680 = (0x17 * extract<7:0>(v10057))
  t681 = (0x18 * extract<7:0>(v10057))
  t682 = (0x19 * extract<7:0>(v10057))
  t683 = (0x1a * extract<7:0>(v10057))
  t684 = (0x1b * extract<7:0>(v10057))
  t685 = (0x1c * extract<7:0>(v10057))
  t686 = (0x1d * extract<7:0>(v10057))
  t687 = (0x1e * extract<7:0>(v10057))
  t688 = (0x1f * extract<7:0>(v10057))
  t689 = (0x20 * extract<7:0>(v10057))
  t690 = (0x21 * extract<7:0>(v10057))
  t691 = (0x22 * extract<7:0>(v10057))
  t692 = (0x23 * extract<7:0>(v10057))
  t693 = (0x24 * extract<7:0>(v10057))
  t694 = (0x25 * extract<7:0>(v10057))
  t695 = (0x26 * extract<7:0>(v10057))
  t696 = (0x27 * extract<7:0>(v10057))
  t697 = (0x28 * extract<7:0>(v10057))
  t698 = (0x29 * extract<7:0>(v10057))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428c5cfc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d67c58: mov rbp, rsp
    rbp = v2770;

    // 0x141d67c62: mov rsi, r12
    rsi = v2673;

    // 0x141d67c6c: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141d67c74: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141d67cd9: imul rdx, rax
    rdx = v2909;

    // 0x141d67cdd: mov r12, rax
    r12 = v2865;

    // 0x141d67ce6: mov r8, rdi
    r8 = v2807;

    // 0x141d67d32: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x141d67d4a: mov r9, rcx
    r9 = v3032;

    // 0x141d67d4d: mov r10, rcx
    r10 = v3032;

    // 0x141d67d50: xor r9, rdx
    r9 = t1;

    // 0x141d67d53: imul r9, rdx
    r9 = t2;

    // 0x141d67d57: mov rcx, r9
    rcx = v3060;

    // 0x141d67d5a: shr rcx, 0x3c
    rcx = t3;

    // 0x141d67d5e: mov rdi, r9
    rdi = v3060;

    // 0x141d67d61: shr rdi, 0x20
    rdi = t4;

    // 0x141d67d65: shr rdi, cl
    rdi = t5;

    // 0x141d67d68: xor rdi, r9
    rdi = t6;

    // 0x141d67d6b: mov r9, r10
    r9 = v3051;

    // 0x141d67d6e: mov rbx, r10
    rbx = v3051;

    // 0x141d67d7b: xor r9, r10
    r9 = t7;

    // 0x141d67d7e: imul r9, r10
    r9 = t8;

    // 0x141d67d82: mov rcx, r9
    rcx = v3109;

    // 0x141d67d85: shr rcx, 0x3c
    rcx = t9;

    // 0x141d67d89: mov r11, r9
    r11 = v3109;

    // 0x141d67d8c: shr r11, 0x20
    r11 = t10;

    // 0x141d67d90: shr r11, cl
    r11 = t11;

    // 0x141d67d93: imul rdi, rdx
    rdi = t12;

    // 0x141d67d97: xor r11, r9
    r11 = t13;

    // 0x141d67d9a: imul r11, r10
    r11 = t14;

    // 0x141d67d9e: xor r11, rdi
    r11 = t15;

    // 0x141d67dad: xor rdx, r11
    rdx = t16;

    // 0x141d67db0: setne al
    rax = t17;

    // 0x141d67dba: mov r9, rbx
    r9 = v3098;

    // 0x141d67dbd: mov r14, rbx
    r14 = v3098;

    // 0x141d67dd1: xor r9, r10
    r9 = t18;

    // 0x141d67dd4: imul r9, r10
    r9 = t19;

    // 0x141d67dd8: mov rcx, r9
    rcx = v3213;

    // 0x141d67ddb: shr rcx, 0x3c
    rcx = t20;

    // 0x141d67ddf: mov r11, r9
    r11 = v3213;

    // 0x141d67de2: shr r11, 0x20
    r11 = t21;

    // 0x141d67de6: shr r11, cl
    r11 = t22;

    // 0x141d67de9: xor r11, r9
    r11 = t23;

    // 0x141d67dec: imul r11, r10
    r11 = t24;

    // 0x141d67df0: xor r11, rdi
    r11 = t25;

    // 0x141d67e04: xor rcx, r11
    rcx = t26;

    // 0x141d67e07: setne r10b
    r10 = t27;

    // 0x141d67e0d: or rcx, rdx
    rcx = t28;

    // 0x141d67e10: sete bl
    rbx = t29;

    // 0x141d67e13: mov rdx, r14
    rdx = v3191;

    // 0x141d67e20: xor rdx, r9
    rdx = t30;

    // 0x141d67e23: imul rdx, r9
    rdx = t31;

    // 0x141d67e27: mov rcx, rdx
    rcx = v3316;

    // 0x141d67e2a: shr rcx, 0x3c
    rcx = t32;

    // 0x141d67e2e: mov r11, rdx
    r11 = v3316;

    // 0x141d67e31: shr r11, 0x20
    r11 = t33;

    // 0x141d67e35: shr r11, cl
    r11 = t34;

    // 0x141d67e38: xor r11, rdx
    r11 = t35;

    // 0x141d67e3b: imul r11, r9
    r11 = t36;

    // 0x141d67e3f: xor r11, rdi
    r11 = t37;

    // 0x141d67e51: setne al
    rax = t38;

    // 0x141d67e60: sete al
    rax = t39;

    // 0x141d67e63: and eax, ebx
    rax = t40;

    // 0x141d67e6c: mov rax, qword ptr [rsi + 0xf0]
    rax = v2406;

    // 0x141d67e7d: mov rbx, rax
    rbx = v3416;

    // 0x141d67e80: xor rbx, r9
    rbx = v3418;

    // 0x141d67e87: mov rcx, rbx
    rcx = v3429;

    // 0x141d67e8e: mov r11, rbx
    r11 = v3429;

    // 0x141d67e95: shr r11, cl
    r11 = v3444;

    // 0x141d67ea2: mov r15, rax
    r15 = v3416;

    // 0x141d67ea5: xor r15, r14
    r15 = v3458;

    // 0x141d67eac: mov rcx, r15
    rcx = v3469;

    // 0x141d67eb3: mov rdx, r15
    rdx = v3469;

    // 0x141d67ee9: mov rbx, rax
    rbx = v3416;

    // 0x141d67eec: xor rbx, r11
    rbx = v3536;

    // 0x141d67ef3: mov rcx, rbx
    rcx = v3558;

    // 0x141d67efa: mov r14, rbx
    r14 = v3558;

    // 0x141d67f2c: mov r14, rax
    r14 = v3416;

    // 0x141d67f2f: xor r14, rbx
    r14 = v3625;

    // 0x141d67f36: mov rcx, r14
    rcx = v3636;

    // 0x141d67f3d: mov r15, r14
    r15 = v3636;

    // 0x141d67f64: mov rax, r12
    rax = v2921;

    // 0x141d67f79: mov r12, qword ptr [rsi + 0x88]
    r12 = v2058;

    // 0x141d67f8a: mov r11, r12
    r11 = v3748;

    // 0x141d67f8d: xor r11, r9
    r11 = t41;

    // 0x141d67f90: imul r11, r9
    r11 = t42;

    // 0x141d67f94: mov rcx, r11
    rcx = v3761;

    // 0x141d67f97: shr rcx, 0x3c
    rcx = t43;

    // 0x141d67f9b: mov rbx, r11
    rbx = v3761;

    // 0x141d67f9e: shr rbx, 0x20
    rbx = t44;

    // 0x141d67fa2: shr rbx, cl
    rbx = t45;

    // 0x141d67fa5: xor rbx, r11
    rbx = t46;

    // 0x141d67fa8: imul rbx, r9
    rbx = t47;

    // 0x141d67fac: mov r14, rbx
    r14 = v3797;

    // 0x141d67fb9: mov rbx, r12
    rbx = v3748;

    // 0x141d67fbc: xor rbx, r11
    rbx = t48;

    // 0x141d67fbf: imul rbx, r11
    rbx = t49;

    // 0x141d67fc3: mov rcx, rbx
    rcx = v3814;

    // 0x141d67fc6: shr rcx, 0x3c
    rcx = t50;

    // 0x141d67fca: mov r9, rbx
    r9 = v3814;

    // 0x141d67fcd: shr r9, 0x20
    r9 = t51;

    // 0x141d67fd1: shr r9, cl
    r9 = t52;

    // 0x141d67fd4: xor r9, rbx
    r9 = t53;

    // 0x141d67fd7: imul r9, r11
    r9 = t54;

    // 0x141d67fdb: xor r9, r14
    r9 = t55;

    // 0x141d67fde: mov r15, r14
    r15 = v3801;

    // 0x141d67feb: mov rbx, r12
    rbx = v3748;

    // 0x141d67fee: xor rbx, r11
    rbx = t56;

    // 0x141d67ff1: imul rbx, r11
    rbx = t57;

    // 0x141d67ff5: mov rcx, rbx
    rcx = v3874;

    // 0x141d67ff8: shr rcx, 0x3c
    rcx = t58;

    // 0x141d67ffc: mov r14, rbx
    r14 = v3874;

    // 0x141d67fff: shr r14, 0x20
    r14 = t59;

    // 0x141d68003: shr r14, cl
    r14 = t60;

    // 0x141d68010: xor rcx, r9
    rcx = t61;

    // 0x141d68013: xor r14, rbx
    r14 = t62;

    // 0x141d68016: imul r14, r11
    r14 = t63;

    // 0x141d6801a: xor r14, r15
    r14 = t64;

    // 0x141d6802e: xor r9, r14
    r9 = t65;

    // 0x141d68031: or r9, rcx
    r9 = t66;

    // 0x141d6803e: mov rbx, r12
    rbx = v3748;

    // 0x141d68041: xor rbx, r11
    rbx = t67;

    // 0x141d68044: imul rbx, r11
    rbx = t68;

    // 0x141d68048: mov rcx, rbx
    rcx = v3968;

    // 0x141d6804b: shr rcx, 0x3c
    rcx = t69;

    // 0x141d6804f: mov r14, rbx
    r14 = v3968;

    // 0x141d68052: shr r14, 0x20
    r14 = t70;

    // 0x141d68056: shr r14, cl
    r14 = t71;

    // 0x141d68059: xor r14, rbx
    r14 = t72;

    // 0x141d6805c: imul r14, r11
    r14 = t73;

    // 0x141d68060: xor r14, r15
    r14 = t74;

    // 0x141d6806d: xor rcx, r14
    rcx = t75;

    // 0x141d6807b: or rcx, r9
    rcx = t76;

    // 0x141d6807e: sete al
    rax = t77;

    // 0x141d6808f: mov r11, r12
    r11 = v3748;

    // 0x141d68092: xor r11, r9
    r11 = t78;

    // 0x141d68095: imul r11, r9
    r11 = t79;

    // 0x141d68099: mov rcx, r11
    rcx = v4080;

    // 0x141d6809c: shr rcx, 0x3c
    rcx = t80;

    // 0x141d680a0: mov rax, r11
    rax = v4080;

    // 0x141d680a3: shr rax, 0x20
    rax = t81;

    // 0x141d680a7: shr rax, cl
    rax = t82;

    // 0x141d680b4: mov r14, r12
    r14 = v3748;

    // 0x141d680b7: xor r14, rbx
    r14 = t83;

    // 0x141d680ba: imul r14, rbx
    r14 = t84;

    // 0x141d680be: mov rcx, r14
    rcx = v4120;

    // 0x141d680c1: shr rcx, 0x3c
    rcx = t85;

    // 0x141d680c5: mov r15, r14
    r15 = v4120;

    // 0x141d680c8: shr r15, 0x20
    r15 = t86;

    // 0x141d680cc: shr r15, cl
    r15 = t87;

    // 0x141d680cf: xor rax, r11
    rax = t88;

    // 0x141d680d2: imul rax, r9
    rax = t89;

    // 0x141d680d6: xor r15, r14
    r15 = t90;

    // 0x141d680d9: imul r15, rbx
    r15 = t91;

    // 0x141d680dd: xor r15, rax
    r15 = t92;

    // 0x141d68105: mov r11, r12
    r11 = v3748;

    // 0x141d68108: xor r11, r9
    r11 = t93;

    // 0x141d6810b: imul r11, r9
    r11 = t94;

    // 0x141d6810f: mov rcx, r11
    rcx = v4214;

    // 0x141d68112: shr rcx, 0x3c
    rcx = t95;

    // 0x141d68116: mov rbx, r11
    rbx = v4214;

    // 0x141d68119: shr rbx, 0x20
    rbx = t96;

    // 0x141d6811d: shr rbx, cl
    rbx = t97;

    // 0x141d68120: xor rbx, r11
    rbx = t98;

    // 0x141d68123: imul rbx, r9
    rbx = t99;

    // 0x141d6812e: xor rbx, rax
    rbx = t100;

    // 0x141d6814f: xor r12, r9
    r12 = t101;

    // 0x141d68152: imul r12, r9
    r12 = t102;

    // 0x141d68156: mov rcx, r12
    rcx = v4295;

    // 0x141d68159: shr rcx, 0x3c
    rcx = t103;

    // 0x141d6815d: mov rbx, r12
    rbx = v4295;

    // 0x141d68160: shr rbx, 0x20
    rbx = t104;

    // 0x141d68164: shr rbx, cl
    rbx = t105;

    // 0x141d68167: xor rbx, r12
    rbx = t106;

    // 0x141d6816a: imul rbx, r9
    rbx = t107;

    // 0x141d6816e: xor rbx, rax
    rbx = t108;

    // 0x141d6817e: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x141d68193: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x141d6819e: mov r14, qword ptr [rsi + 0x100]
    r14 = v2055;

    // 0x141d681b3: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x141d681cf: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x141d681eb: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x141d681f3: mov r11, qword ptr [rsi + 8]
    r11 = v2048;

    // 0x141d681f7: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x141d68202: mov rax, qword ptr [rsi + 0xe8]
    rax = v2051;

    // 0x141d6821e: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x141d6823d: sete bl
    rbx = t109;

    // 0x141d6824d: mov rdi, r8
    rdi = v2939;

    // 0x141d68253: mov r12, qword ptr [rbp - 0x128]
    r12 = v2805;

    // 0x141d6825d: mov r8, qword ptr [rbp - 0x90]
    r8 = v2967;

    // 0x141d68291: or r10, qword ptr [rbp - 0x88]
    r10 = t110;

    // 0x141d68298: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3380;

    // 0x141d6829f: or rdx, r10
    rdx = t111;

    // 0x141d682a2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2921;

    // 0x141d682a9: mov r10, qword ptr [rbp - 0x40]
    r10 = v3034;

    // 0x141d682b0: mov r9, qword ptr [rbp - 0x38]
    r9 = v3002;

    // 0x141d682bc: mov cl, byte ptr [rbp - 0x98]
    rcx = t112;

    // 0x141d682c2: and cl, bl
    rcx = t113;

    // 0x141d682c4: and cl, byte ptr [rbp - 0xa0]
    rcx = t114;

    // 0x141d682ca: movzx ebx, cl
    rbx = t115;

    // 0x141d682d2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4056;

    // 0x141d682e5: or rcx, rdx
    rcx = t116;

    // 0x141d682f2: mov rax, rcx
    rax = v4725;

    // 0x141d682f5: mul rdx
    rax = t117;
    rdx = t118;

    // 0x141d68302: imul r9, rcx
    r9 = t119;

    // 0x141d68306: add rdx, r9
    rdx = t120;

    // 0x141d68309: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3398;

    // 0x141d68310: mov r10, r9
    r10 = v4755;

    // 0x141d68313: imul r10, r14
    r10 = t121;

    // 0x141d68328: imul rcx, r10
    rcx = t122;

    // 0x141d68333: mov rbx, rcx
    rbx = v4776;

    // 0x141d68336: sub rbx, r14
    rbx = t123;

    // 0x141d68339: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4458;

    // 0x141d6833d: add rcx, rbx
    rcx = t124;

    // 0x141d68340: mov r10, qword ptr [rbp - 0x68]
    r10 = v3714;

    // 0x141d68344: imul rcx, r10
    rcx = v4803;

    // 0x141d6834c: sub rbx, rcx
    rbx = t125;

    // 0x141d68356: add r11, rbx
    r11 = t126;

    // 0x141d68360: mov rcx, r8
    rcx = v4563;

    // 0x141d68366: imul rsi, r10
    rsi = v4575;

    // 0x141d68371: mov r11, rcx
    r11 = v4868;

    // 0x141d68392: imul r13, r10
    r13 = v4602;

    // 0x141d6839d: mov rsi, r10
    rsi = v4811;

    // 0x141d683be: mov r10, rcx
    r10 = v4994;

    // 0x141d683d2: add rax, rcx
    rax = t127;

    // 0x141d683e6: adc rax, rdx
    rax = t128;

    // 0x141d683fd: mov r11, rdi
    r11 = v4544;

    // 0x141d68400: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2880;

    // 0x141d68404: mov rcx, rbx
    rcx = v5067;

    // 0x141d68417: imul rdx, r15
    rdx = v5081;

    // 0x141d6843e: mov rcx, rbx
    rcx = v5067;

    // 0x141d68451: imul rdx, r15
    rdx = v5141;

    // 0x141d684a7: imul rdx, r15
    rdx = v5231;

    // 0x141d684ab: mov r8, r15
    r8 = v4626;

    // 0x141d684ae: mov rcx, rbx
    rcx = v5067;

    // 0x141d684ca: mov r15, qword ptr [rbp - 0x38]
    r15 = v3002;

    // 0x141d684d2: add rax, rdi
    rax = v5281;

    // 0x141d684e2: mov rdx, r12
    rdx = v4553;

    // 0x141d684ec: sub rdx, r14
    rdx = t129;

    // 0x141d684ef: add rdx, rcx
    rdx = t130;

    // 0x141d684fc: add rcx, rdx
    rcx = t131;

    // 0x141d684ff: imul rcx, r8
    rcx = v5343;

    // 0x141d68503: add rcx, r14
    rcx = t132;

    // 0x141d68546: imul rdx, r9
    rdx = t133;

    // 0x141d68551: lea rax, [rcx + rdx]
    rax = t134;

    // 0x141d68555: mov rcx, r10
    rcx = v5001;

    // 0x141d68558: sub rcx, rax
    rcx = t135;

    // 0x141d68565: add rdx, rcx
    rdx = t136;

    // 0x141d68568: imul rdx, rsi
    rdx = v5449;

    // 0x141d68573: add rax, r12
    rax = t137;

    // 0x141d68576: add rax, rdx
    rax = t138;

    // 0x141d68583: sub rcx, rax
    rcx = t139;

    // 0x141d68586: mov r10, rcx
    r10 = v5490;

    // 0x141d68590: mov rax, r12
    rax = v4553;

    // 0x141d685ca: mov rdx, r8
    rdx = v5243;

    // 0x141d685cd: imul rdi, r8
    rdi = v5542;

    // 0x141d685e5: mov r9, r15
    r9 = v5289;

    // 0x141d685e8: add r8, rdi
    r8 = v5569;

    // 0x141d68615: imul rsi, rdx
    rsi = v5633;

    // 0x141d6863d: mov rax, rbx
    rax = v5067;

    // 0x141d68643: sub rax, rcx
    rax = v5686;

    // 0x141d68646: mov rdx, rax
    rdx = v5694;

    // 0x141d68659: add rsi, rcx
    rsi = v5714;

    // 0x141d6865c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3034;

    // 0x141d68664: add rsi, rax
    rsi = v5722;

    // 0x141d68673: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3416;

    // 0x141d68677: mov rsi, rdx
    rsi = v5757;

    // 0x141d68684: mov rax, qword ptr [rbp - 0xe8]
    rax = v4499;

    // 0x141d686e5: mov r13, r14
    r13 = v5907;

    // 0x141d686fb: add r13, rax
    r13 = v5931;

    // 0x141d68705: mov rsi, r15
    rsi = v5954;

    // 0x141d6870c: add rsi, r13
    rsi = v5946;

    // 0x141d68723: mov rdi, rsi
    rdi = v5967;

    // 0x141d68751: mov r10, rdi
    r10 = v5997;

    // 0x141d687c1: mov rax, qword ptr [rbp - 0x18]
    rax = v3416;

    // 0x141d687db: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5977;

    // 0x141d687e9: mov rax, qword ptr [rbp - 0x58]
    rax = v5862;

    // 0x141d687fb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5818;

    // 0x141d68855: mov rax, qword ptr [rbp - 0x28]
    rax = v6186;

    // 0x141d68873: mov r11, rax
    r11 = v6513;

    // 0x141d6887a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4406;

    // 0x141d68881: mov rax, rdi
    rax = v6533;

    // 0x141d68884: shr rax, 0x29
    rax = t140;

    // 0x141d68888: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3416;

    // 0x141d68890: mov rcx, rsi
    rcx = v6544;

    // 0x141d6889b: add rcx, rax
    rcx = v6546;

    // 0x141d688a8: mov rdx, rsi
    rdx = v6544;

    // 0x141d688ab: mov r9, rsi
    r9 = v6544;

    // 0x141d688b1: and rax, rdi
    rax = t141;

    // 0x141d688b7: mov rsi, rcx
    rsi = v6563;

    // 0x141d688c2: add rcx, rax
    rcx = v6591;

    // 0x141d688c7: mov rdi, rcx
    rdi = v6612;

    // 0x141d688ca: mov r8, qword ptr [rbp - 0x110]
    r8 = v4432;

    // 0x141d688d4: add rdi, rdi
    rdi = v6632;

    // 0x141d688d7: lea rax, [rcx + r8]
    rax = v6630;

    // 0x141d688db: mov rdx, rax
    rdx = v6647;

    // 0x141d688de: sub rax, rdi
    rax = v6647;

    // 0x141d688e4: mov r10, rcx
    r10 = v6612;

    // 0x141d688ee: mov rsi, r8
    rsi = v6630;

    // 0x141d688f1: shr rsi, 0x21
    rsi = t142;

    // 0x141d688f5: mov rdi, rcx
    rdi = v6612;

    // 0x141d6890b: and rdx, rsi
    rdx = t143;

    // 0x141d6890e: shr r8, 0x22
    r8 = t144;

    // 0x141d68915: adc r10d, r8d
    r10 = t145;

    // 0x141d68918: and rax, rsi
    rax = t146;

    // 0x141d6891e: sbb r10d, ecx
    r10 = t145;

    // 0x141d68921: shl r10, 0x22
    r10 = t147;

    // 0x141d68925: or r10, rax
    r10 = t148;

    // 0x141d68928: sub r10, r11
    r10 = t149;

    // 0x141d6892f: imul r10, qword ptr [rbp - 0x10]
    r10 = v6784;

    // 0x141d6893d: mov r13, r9
    r13 = v6575;

    // 0x141d68940: mov rcx, r9
    rcx = v6575;

    // 0x141d68946: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4365;

    // 0x141d6894d: mov rbx, r8
    rbx = v6831;

    // 0x141d68961: mov rdx, rcx
    rdx = v6824;

    // 0x141d6896b: mov rax, rcx
    rax = v6824;

    // 0x141d68972: mov rcx, rax
    rcx = v6885;

    // 0x141d68979: mov rax, rdx
    rax = v6870;

    // 0x141d6898b: mov r10, r13
    r10 = v6863;

    // 0x141d68992: mov rdx, r10
    rdx = v6928;

    // 0x141d68999: add rdx, rcx
    rdx = v6889;

    // 0x141d6899c: mov rcx, rdx
    rcx = v6941;

    // 0x141d6899f: add rdx, rax
    rdx = v6919;

    // 0x141d689dc: mov rdi, r9
    rdi = v6979;

    // 0x141d68a52: mov r13, qword ptr [rbp - 0x18]
    r13 = v3416;

    // 0x141d68a56: mov rcx, r13
    rcx = v7223;

    // 0x141d68a60: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4365;

    // 0x141d68a72: mov r14, r9
    r14 = v6979;

    // 0x141d68a7d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6904;

    // 0x141d68a8a: mov rax, qword ptr [rbp - 0x50]
    rax = v6961;

    // 0x141d68b04: mov rcx, rsi
    rcx = v7457;

    // 0x141d68b0a: mov r14, qword ptr [rbp - 0x28]
    r14 = v6513;

    // 0x141d68b11: mov rax, rcx
    rax = v7508;

    // 0x141d68b14: mov r11, rcx
    r11 = v7508;

    // 0x141d68b17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6803;

    // 0x141d68b1b: sub rax, rcx
    rax = t150;

    // 0x141d68b1e: add rcx, r14
    rcx = t151;

    // 0x141d68b21: mov r15, qword ptr [rbp - 0x38]
    r15 = v3002;

    // 0x141d68b29: add rax, rcx
    rax = v7530;

    // 0x141d68b36: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5736;

    // 0x141d68b4b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3398;

    // 0x141d68b52: imul rax, r9
    rax = t152;

    // 0x141d68b56: mov rcx, rax
    rcx = v7571;

    // 0x141d68b59: mov rax, qword ptr [rbp - 0x80]
    rax = v4378;

    // 0x141d68b5d: add rcx, rax
    rcx = t153;

    // 0x141d68b7b: mov r12, qword ptr [rbp - 0x108]
    r12 = v5065;

    // 0x141d68bb2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3034;

    // 0x141d68bba: mov rax, qword ptr [rdx + r8]
    rax = v5171;

    // 0x141d68bc6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3098;

    // 0x141d68bd7: xor rdx, rdi
    rdx = t154;

    // 0x141d68bda: imul rdx, rdi
    rdx = t155;

    // 0x141d68bde: mov rcx, rdx
    rcx = v7698;

    // 0x141d68be1: shr rcx, 0x3c
    rcx = t156;

    // 0x141d68be5: mov rax, rdx
    rax = v7698;

    // 0x141d68be8: shr rax, 0x20
    rax = t157;

    // 0x141d68bec: shr rax, cl
    rax = t158;

    // 0x141d68bef: mov rcx, qword ptr [rsi + r8]
    rcx = v5171;

    // 0x141d68bf7: xor rax, rdx
    rax = t159;

    // 0x141d68bfa: imul rax, rdi
    rax = t160;

    // 0x141d68bfe: xor rax, qword ptr [rbp - 0x60]
    rax = t161;

    // 0x141d68c02: mov r8, rax
    r8 = v7751;

    // 0x141d68c09: mov rax, r14
    rax = v7506;

    // 0x141d68c0c: imul rax, r9
    rax = t162;

    // 0x141d68c1e: imul r14, rax
    r14 = t163;

    // 0x141d68c22: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6784;

    // 0x141d68c26: add rcx, r14
    rcx = t164;

    // 0x141d68c29: mov rax, qword ptr [rbp - 0x68]
    rax = v3714;

    // 0x141d68c2d: imul rcx, rax
    rcx = v7796;

    // 0x141d68c3f: mov rdx, r13
    rdx = v7223;

    // 0x141d68c46: sub r14, rcx
    r14 = t165;

    // 0x141d68c49: add rdi, r14
    rdi = v7829;

    // 0x141d68c50: add r11, r14
    r11 = t166;

    // 0x141d68c57: add r14, r13
    r14 = v7829;

    // 0x141d68c64: xor rdx, rdi
    rdx = v7883;

    // 0x141d68c6b: mov rcx, rdx
    rcx = v7892;

    // 0x141d68c72: mov r11, rdx
    r11 = v7892;

    // 0x141d68c94: add rcx, r8
    rcx = t167;

    // 0x141d68c97: imul rcx, r9
    rcx = t168;

    // 0x141d68ca5: sub rdi, rcx
    rdi = t169;

    // 0x141d68ca8: imul rdi, rax
    rdi = v7955;

    // 0x141d68cac: add rdi, rcx
    rdi = t170;

    // 0x141d68caf: mov rcx, r11
    rcx = v7932;

    // 0x141d68cb2: sub rcx, rdi
    rcx = t171;

    // 0x141d68cbf: add rdx, rcx
    rdx = t172;

    // 0x141d68cd2: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3748;

    // 0x141d68cd9: mov r15, rax
    r15 = v8006;

    // 0x141d68cdc: xor r15, r9
    r15 = t173;

    // 0x141d68cdf: imul r15, r9
    r15 = t174;

    // 0x141d68ce3: mov rcx, r15
    rcx = v8017;

    // 0x141d68ce6: shr rcx, 0x3c
    rcx = t175;

    // 0x141d68cea: mov rbx, r15
    rbx = v8017;

    // 0x141d68ced: shr rbx, 0x20
    rbx = t176;

    // 0x141d68cf1: shr rbx, cl
    rbx = t177;

    // 0x141d68cf4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4024;

    // 0x141d68cff: add rdx, rdi
    rdx = v7967;

    // 0x141d68d02: xor rbx, r15
    rbx = t178;

    // 0x141d68d05: imul rbx, r9
    rbx = t179;

    // 0x141d68d09: xor rbx, qword ptr [rbp - 0x1d8]
    rbx = t180;

    // 0x141d68d21: sub rdi, rdx
    rdi = t181;

    // 0x141d68d30: mov rcx, rbx
    rcx = v8071;

    // 0x141d68d33: sub rcx, rdx
    rcx = t182;

    // 0x141d68d36: sub rcx, rdi
    rcx = v8118;

    // 0x141d68d43: add r9, rcx
    r9 = t183;

    // 0x141d68d46: mov cl, byte ptr [rbp - 0x98]
    rcx = t184;

    // 0x141d68d4c: and cl, byte ptr [rbp - 0xa0]
    rcx = t185;

    // 0x141d68d52: and cl, byte ptr [rbp - 1]
    rcx = t186;

    // 0x141d68d5b: movzx esi, cl
    rsi = t187;

    // 0x141d68d6b: mov r8, rax
    r8 = v8006;

    // 0x141d68d6e: xor r8, r12
    r8 = t188;

    // 0x141d68d71: imul r8, r12
    r8 = t189;

    // 0x141d68d75: mov rcx, r8
    rcx = v8191;

    // 0x141d68d78: shr rcx, 0x3c
    rcx = t190;

    // 0x141d68d7c: mov rax, r8
    rax = v8191;

    // 0x141d68d7f: shr rax, 0x20
    rax = t191;

    // 0x141d68d83: shr rax, cl
    rax = t192;

    // 0x141d68d86: xor rax, r8
    rax = t193;

    // 0x141d68d89: imul rax, r12
    rax = t194;

    // 0x141d68d8d: xor rax, qword ptr [rbp - 0x1c8]
    rax = t195;

    // 0x141d68d94: mov r12, rax
    r12 = v8231;

    // 0x141d68da7: add rcx, rdx
    rcx = v8052;

    // 0x141d68daa: sub r12, rdx
    r12 = t196;

    // 0x141d68dad: sub r12, rdi
    r12 = v8265;

    // 0x141d68db0: sub r12, r9
    r12 = v8273;

    // 0x141d68dbd: sub rdx, rcx
    rdx = t197;

    // 0x141d68dcc: sub r12, rdx
    r12 = v8281;

    // 0x141d68dd9: add rdi, r12
    rdi = t198;

    // 0x141d68ddc: add rcx, qword ptr [rbp - 0x138]
    rcx = t199;

    // 0x141d68de3: add rcx, rdx
    rcx = v8334;

    // 0x141d68df0: add r10, rcx
    r10 = t200;

    // 0x141d68dfb: add r10, rdi
    r10 = v8352;

    // 0x141d68e0f: imul rcx, qword ptr [rbp - 0x170]
    rcx = t201;

    // 0x141d68e21: mov rax, qword ptr [rbp - 0x48]
    rax = v7670;

    // 0x141d68e29: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4828;

    // 0x141d68e30: add rax, rdi
    rax = t202;

    // 0x141d68e33: add rdx, rdi
    rdx = t203;

    // 0x141d68e36: mov r9, qword ptr [rbp - 0x168]
    r9 = v4847;

    // 0x141d68e3d: mov rdi, r9
    rdi = v8426;

    // 0x141d68e40: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4024;

    // 0x141d68e4b: mov r15, qword ptr [rbp - 0x178]
    r15 = v4776;

    // 0x141d68e52: mov r12, qword ptr [rbp - 0x70]
    r12 = v4813;

    // 0x141d68e56: sub r15, r12
    r15 = t204;

    // 0x141d68e59: sub r15, rdi
    r15 = v8440;

    // 0x141d68e5c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8099;

    // 0x141d68e64: sub rax, rdi
    rax = v8410;

    // 0x141d68e67: sub rdx, rdi
    rdx = v8418;

    // 0x141d68e6a: add rdi, r15
    rdi = v8458;

    // 0x141d68e6d: sub rax, r15
    rax = v8462;

    // 0x141d68e70: sub rdx, r15
    rdx = v8470;

    // 0x141d68e73: add rcx, qword ptr [rbp - 0x150]
    rcx = t205;

    // 0x141d68e7a: add rcx, r12
    rcx = t206;

    // 0x141d68e7d: sub r9, rdi
    r9 = v8426;

    // 0x141d68e80: add rcx, rdi
    rcx = v8510;

    // 0x141d68e83: mov r15, qword ptr [rbp - 0x78]
    r15 = v4693;

    // 0x141d68e8b: sub rax, r9
    rax = v8486;

    // 0x141d68e8e: sub rdx, r9
    rdx = v8494;

    // 0x141d68e91: add rcx, r9
    rcx = v8526;

    // 0x141d68e98: sub rdx, rax
    rdx = v8548;

    // 0x141d68e9b: add rcx, rax
    rcx = v8556;

    // 0x141d68ea2: add rcx, rdx
    rcx = v8576;

    // 0x141d68ea5: mov r13, qword ptr [rbp - 0x120]
    r13 = v2673;

    // 0x141d68eb4: mov eax, dword ptr [rbp - 0x140]
    rax = t207;

    // 0x141d68eba: mov rcx, r8
    rcx = v8430;

    // 0x141d68ebd: mov r10, r8
    r10 = v8430;

    // 0x141d68ec0: mov r9, qword ptr [rbp - 0x130]
    r9 = t208;

    // 0x141d68ecb: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4903;

    // 0x141d68ed2: add rax, rdi
    rax = t209;

    // 0x141d68ed5: sub rax, rcx
    rax = v8635;

    // 0x141d68ed8: sub r9, rcx
    r9 = v8627;

    // 0x141d68ee5: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4393;

    // 0x141d68ef0: add rdx, rdi
    rdx = v8633;

    // 0x141d68ef3: add rdi, rsi
    rdi = v8633;

    // 0x141d68ef6: sub rdi, rcx
    rdi = v8675;

    // 0x141d68ef9: sub rdx, rcx
    rdx = v8667;

    // 0x141d68efc: mov r12, qword ptr [rbp - 0x190]
    r12 = v4876;

    // 0x141d68f0a: add r12, rcx
    r12 = v8701;

    // 0x141d68f11: mov rcx, r9
    rcx = v8651;

    // 0x141d68f14: sub rcx, rax
    rcx = v8721;

    // 0x141d68f17: sub rdi, rax
    rdi = v8683;

    // 0x141d68f1a: sub rdx, rax
    rdx = v8691;

    // 0x141d68f1d: add r12, rax
    r12 = v8709;

    // 0x141d68f24: mov rbx, r15
    rbx = v8534;

    // 0x141d68f27: sub rdi, rcx
    rdi = v8731;

    // 0x141d68f2a: sub rdx, rcx
    rdx = v8739;

    // 0x141d68f2d: add r12, rcx
    r12 = v8747;

    // 0x141d68f30: mov r8, qword ptr [rbp - 0x40]
    r8 = v8299;

    // 0x141d68f38: sub rdx, rdi
    rdx = v8769;

    // 0x141d68f3b: add r12, rdi
    r12 = v8777;

    // 0x141d68f3e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8173;

    // 0x141d68f46: add r12, rdx
    r12 = v8799;

    // 0x141d68f4d: mov rax, rsi
    rax = v8661;

    // 0x141d68f50: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4365;

    // 0x141d68f5a: mov r12, rdi
    r12 = v8807;

    // 0x141d68f5d: or r12, r8
    r12 = v8785;

    // 0x141d68f64: add rax, rcx
    rax = v8834;

    // 0x141d68f6b: mov rax, qword ptr [rbp - 0xa8]
    rax = t210;

    // 0x141d68f7c: add rax, rcx
    rax = t211;

    // 0x141d68f90: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5065;

    // 0x141d68fa9: or rdx, qword ptr [rbp - 0x1f0]
    rdx = v2835;

    // 0x141d68fb0: sub r11, qword ptr [rbp - 0x80]
    r11 = t212;

    // 0x141d68fbe: add r13, r11
    r13 = t213;

    // 0x141d68fcb: imul r9, qword ptr [rbp - 0xd8]
    r9 = t214;

    // 0x141d68fdd: add rcx, r9
    rcx = t215;

    // 0x141d68fe0: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8962;

    // 0x141d68fe5: mov r8, rcx
    r8 = v8970;

    // 0x141d68fec: mov r15, qword ptr [rbp - 0x28]
    r15 = v6513;

    // 0x141d68ff0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7837;

    // 0x141d68ff4: sub rdi, r15
    rdi = t216;

    // 0x141d68ff7: mov rcx, r10
    rcx = v8625;

    // 0x141d69002: mov r11, qword ptr [rbp - 0x18]
    r11 = v8099;

    // 0x141d69006: or rdx, r11
    rdx = v9016;

    // 0x141d69009: or rdx, rbx
    rdx = v8759;

    // 0x141d6900c: mov r10, rbx
    r10 = v8759;

    // 0x141d6900f: or rdx, r12
    rdx = v8846;

    // 0x141d69012: or rdx, rcx
    rdx = v8999;

    // 0x141d69015: mov rbx, qword ptr [rbp - 0xe0]
    rbx = t217;

    // 0x141d69024: sub r9, r8
    r9 = t218;

    // 0x141d69031: add rdi, r9
    rdi = t219;

    // 0x141d6903c: mov r8, rcx
    r8 = v8999;

    // 0x141d69043: sub rsi, r8
    rsi = v8910;

    // 0x141d69053: mov rsi, r10
    rsi = v9032;

    // 0x141d69056: or rsi, r11
    rsi = v9016;

    // 0x141d69059: mov rax, qword ptr [rbp - 0x10]
    rax = v7856;

    // 0x141d6905d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9001;

    // 0x141d69061: sub rax, rdi
    rax = v9124;

    // 0x141d69070: sub r14, r15
    r14 = t220;

    // 0x141d69073: sub r14, rdi
    r14 = v9155;

    // 0x141d69076: sub r14, rax
    r14 = v9163;

    // 0x141d6907d: or r12, r10
    r12 = v9032;

    // 0x141d69080: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8880;

    // 0x141d69087: sub rsi, r8
    rsi = v9190;

    // 0x141d6908a: sub rsi, rcx
    rsi = v9192;

    // 0x141d69091: mov r11, qword ptr [rbp - 0x90]
    r11 = v5171;

    // 0x141d6909f: add r11, r8
    r11 = v9214;

    // 0x141d690a2: add r11, rcx
    r11 = v9222;

    // 0x141d690a5: add r11, rsi
    r11 = v9230;

    // 0x141d690a8: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141d690c1: imul rax, qword ptr [rbp - 0x50]
    rax = t221;

    // 0x141d690c6: add rax, r15
    rax = t222;

    // 0x141d690c9: add rax, qword ptr [rbp - 0x20]
    rax = t223;

    // 0x141d690cd: add rax, rdi
    rax = v9273;

    // 0x141d690d0: add rax, qword ptr [rbp - 0x10]
    rax = v9281;

    // 0x141d690d4: add r14, rax
    r14 = v9289;

    // 0x141d690e9: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4419;

    // 0x141d690f4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8173;

    // 0x141d690fc: add rax, rcx
    rax = v9318;

    // 0x141d69107: mov rax, qword ptr [rbp - 0x110]
    rax = v4432;

    // 0x141d6910e: mov r11, qword ptr [rbp - 0x128]
    r11 = v2805;

    // 0x141d69115: sub rax, r11
    rax = t224;

    // 0x141d69118: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4994;

    // 0x141d6911f: sub rax, rsi
    rax = t225;

    // 0x141d69122: mov rcx, rax
    rcx = v9363;

    // 0x141d6912f: add rax, rcx
    rax = t226;

    // 0x141d69146: add rax, rdx
    rax = v9397;

    // 0x141d69151: mov rax, qword ptr [rbp - 0x88]
    rax = v5016;

    // 0x141d69158: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4445;

    // 0x141d69162: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5037;

    // 0x141d6916d: add rdx, rsi
    rdx = v9435;

    // 0x141d69170: add rdx, qword ptr [rbp - 0xe8]
    rdx = v5784;

    // 0x141d69187: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4406;

    // 0x141d6918e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5490;

    // 0x141d69195: add rdx, rsi
    rdx = t227;

    // 0x141d691a2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7727;

    // 0x141d691aa: add rcx, rsi
    rcx = t228;

    // 0x141d691ad: add rax, rsi
    rax = t229;

    // 0x141d691b0: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5378;

    // 0x141d691ba: add r10, qword ptr [rbp - 0x1a8]
    r10 = t230;

    // 0x141d691c1: add r10, qword ptr [rbp - 0x198]
    r10 = t231;

    // 0x141d691c8: sub rdx, rbx
    rdx = v9481;

    // 0x141d691cb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = t217;

    // 0x141d691d2: sub rsi, rbx
    rsi = v9547;

    // 0x141d691d5: sub rcx, rbx
    rcx = v9497;

    // 0x141d691d8: sub rax, rbx
    rax = v9505;

    // 0x141d691db: add r10, rbx
    r10 = v9531;

    // 0x141d691de: mov r11, qword ptr [rbp - 0x18]
    r11 = v8099;

    // 0x141d691e6: sub rsi, rdx
    rsi = v9549;

    // 0x141d691e9: sub rcx, rdx
    rcx = v9557;

    // 0x141d691ec: sub rax, rdx
    rax = v9565;

    // 0x141d691ef: add r10, rdx
    r10 = v9573;

    // 0x141d691f2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4693;

    // 0x141d691fa: sub rcx, rsi
    rcx = v9595;

    // 0x141d691fd: sub rax, rsi
    rax = v9603;

    // 0x141d69200: add r10, rsi
    r10 = v9611;

    // 0x141d69203: mov r8, qword ptr [rbp - 0x40]
    r8 = v8299;

    // 0x141d6920b: sub rax, rcx
    rax = v9633;

    // 0x141d6920e: add r10, rcx
    r10 = v9641;

    // 0x141d6921b: add rcx, r10
    rcx = t232;

    // 0x141d69222: add rcx, rax
    rcx = v9673;

    // 0x141d6922d: add r13, qword ptr [rbp - 0x80]
    r13 = v7751;

    // 0x141d69231: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8071;

    // 0x141d69238: sub rcx, r13
    rcx = t233;

    // 0x141d69245: add rax, rcx
    rax = t234;

    // 0x141d6924c: mov rsi, rdx
    rsi = v9619;

    // 0x141d6924f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8231;

    // 0x141d69256: sub rdx, r13
    rdx = t235;

    // 0x141d69259: lea rcx, [rax + r13]
    rcx = v9704;

    // 0x141d6925d: sub rdx, rax
    rdx = v9740;

    // 0x141d6926a: sub rax, rcx
    rax = t236;

    // 0x141d69271: sub rdx, rax
    rdx = v9750;

    // 0x141d69274: mov r10, rdx
    r10 = v9772;

    // 0x141d69281: add rdx, r10
    rdx = t237;

    // 0x141d69284: add rcx, qword ptr [rbp - 0x138]
    rcx = t238;

    // 0x141d6928b: add rcx, rax
    rcx = v9792;

    // 0x141d69298: add rax, rcx
    rax = t239;

    // 0x141d6929f: add rax, rdx
    rax = v9810;

    // 0x141d692aa: mov r10, qword ptr [rbp - 0x68]
    r10 = v9076;

    // 0x141d692ae: sub r9, r10
    r9 = v9058;

    // 0x141d692bb: add rax, r9
    rax = t240;

    // 0x141d692c2: sub r9, rax
    r9 = v9843;

    // 0x141d692cf: add rcx, r9
    rcx = t241;

    // 0x141d692d6: sub r9, rcx
    r9 = v9865;

    // 0x141d692e3: add rdx, r9
    rdx = t242;

    // 0x141d692ea: sub r9, rdx
    r9 = v9887;

    // 0x141d692f7: add rsi, r9
    rsi = t243;

    // 0x141d692fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7579;

    // 0x141d69305: add rdi, qword ptr [rbp - 0x70]
    rdi = t244;

    // 0x141d69309: add rdi, r10
    rdi = v9933;

    // 0x141d6930c: add rdi, rax
    rdi = v9941;

    // 0x141d6930f: add rdi, rcx
    rdi = v9949;

    // 0x141d69312: add rdi, rdx
    rdi = v9957;

    // 0x141d69315: add rdi, rsi
    rdi = v9965;

    // 0x141d69322: add rax, rdi
    rax = t245;

    // 0x141d69325: add rax, qword ptr [rbp - 0xa0]
    rax = t246;

    // 0x141d69333: pop rbp
    rbp = v2057;

    // 0x14042bc64: mov rsp, r12
    rsp = v9246;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8588;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8813;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8857;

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
    r9 = v9238;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9297;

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
    r10 = v9330;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9405;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9685;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042bc74: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x14045af5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428c5d0d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428c5d1e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d67c57: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d67c65: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141d67c95: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1a5a9db122d6911;

    // 0x141d67c9b: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v2835;

    // 0x141d67cae: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1a5a9db122d6912;

    // 0x141d67cbb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2805;

    // 0x141d67cc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x141d67cf6: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0xa4e6526c;

    // 0x141d67d06: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2967;

    // 0x141d67d19: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe1d0e1ab63dc1060;

    // 0x141d67d1f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3002;

    // 0x141d67d2f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6e834eef64e7fd18;

    // 0x141d67d3c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3034;

    // 0x141d67db3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3176;

    // 0x141d67dc0: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t331;
    *(uint8_t*)0x7fff001fecf6 = t332;
    *(uint8_t*)0x7fff001fecf5 = t333;
    *(uint8_t*)0x7fff001fecf4 = t334;
    *(uint8_t*)0x7fff001fecf3 = t335;
    *(uint8_t*)0x7fff001fecf2 = t336;
    *(uint8_t*)0x7fff001fecf1 = t337;
    *(uint64_t*)0x7fff001fecf0 = v3098;

    // 0x141d67df3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t338;
    *(uint8_t*)0x7fff001fedd6 = t339;
    *(uint8_t*)0x7fff001fedd5 = t340;
    *(uint8_t*)0x7fff001fedd4 = t341;
    *(uint8_t*)0x7fff001fedd3 = t342;
    *(uint8_t*)0x7fff001fedd2 = t343;
    *(uint8_t*)0x7fff001fedd1 = t344;
    *(uint64_t*)0x7fff001fedd0 = v3138;

    // 0x141d67e4e: cmp r11, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x141d67e54: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3380;

    // 0x141d67e63: and eax, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x141d67e65: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t347;
    *(uint8_t*)0x7fff001fed5e = t348;
    *(uint8_t*)0x7fff001fed5d = t349;
    *(uint8_t*)0x7fff001fed5c = t350;
    *(uint8_t*)0x7fff001fed5b = t351;
    *(uint8_t*)0x7fff001fed5a = t352;
    *(uint8_t*)0x7fff001fed59 = t353;
    *(uint64_t*)0x7fff001fed58 = v3398;

    // 0x141d67ee5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3416;

    // 0x141d67f0e: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3516;

    // 0x141d67f67: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x141d67f6d: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3714;

    // 0x141d6801d: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = t354;
    *(uint8_t*)0x7fff001fec5e = t355;
    *(uint8_t*)0x7fff001fec5d = t356;
    *(uint8_t*)0x7fff001fec5c = t357;
    *(uint8_t*)0x7fff001fec5b = t358;
    *(uint8_t*)0x7fff001fec5a = t359;
    *(uint8_t*)0x7fff001fec59 = t360;
    *(uint64_t*)0x7fff001fec58 = v3861;

    // 0x141d68072: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4024;

    // 0x141d68081: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4056;

    // 0x141d680ea: cmp r15, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x141d680fe: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = t362;
    *(uint8_t*)0x7fff001fec76 = t363;
    *(uint8_t*)0x7fff001fec75 = t364;
    *(uint8_t*)0x7fff001fec74 = t365;
    *(uint8_t*)0x7fff001fec73 = t366;
    *(uint8_t*)0x7fff001fec72 = t367;
    *(uint8_t*)0x7fff001fec71 = t368;
    *(uint64_t*)0x7fff001fec70 = v3748;

    // 0x141d68127: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t369;
    *(uint8_t*)0x7fff001fec6e = t370;
    *(uint8_t*)0x7fff001fec6d = t371;
    *(uint8_t*)0x7fff001fec6c = t372;
    *(uint8_t*)0x7fff001fec6b = t373;
    *(uint8_t*)0x7fff001fec6a = t374;
    *(uint8_t*)0x7fff001fec69 = t375;
    *(uint64_t*)0x7fff001fec68 = v4156;

    // 0x141d6813b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t376;

    // 0x141d6817b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x141d68181: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x12;
    *(uint8_t*)0x7fff001fecfe = 0x65;
    *(uint8_t*)0x7fff001fecfd = 0x4f;
    *(uint8_t*)0x7fff001fecfc = 0xb8;
    *(uint8_t*)0x7fff001fecfb = 0x2d;
    *(uint8_t*)0x7fff001fecfa = 0xd8;
    *(uint8_t*)0x7fff001fecf9 = 0xe1;
    *(uint64_t*)0x7fff001fecf8 = v4352;

    // 0x141d6818c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v4365;

    // 0x141d6819a: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4378;

    // 0x141d681ac: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4393;

    // 0x141d681ba: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t378;
    *(uint8_t*)0x7fff001fed1e = t379;
    *(uint8_t*)0x7fff001fed1d = t380;
    *(uint8_t*)0x7fff001fed1c = t381;
    *(uint8_t*)0x7fff001fed1b = t382;
    *(uint8_t*)0x7fff001fed1a = t383;
    *(uint8_t*)0x7fff001fed19 = t384;
    *(uint64_t*)0x7fff001fed18 = v4406;

    // 0x141d681c8: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4419;

    // 0x141d681d6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t385;
    *(uint8_t*)0x7fff001fed26 = t386;
    *(uint8_t*)0x7fff001fed25 = t387;
    *(uint8_t*)0x7fff001fed24 = t388;
    *(uint8_t*)0x7fff001fed23 = t389;
    *(uint8_t*)0x7fff001fed22 = t390;
    *(uint8_t*)0x7fff001fed21 = t391;
    *(uint64_t*)0x7fff001fed20 = v4432;

    // 0x141d681e4: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4445;

    // 0x141d681ef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t392;
    *(uint8_t*)0x7fff001fedc6 = t393;
    *(uint8_t*)0x7fff001fedc5 = t394;
    *(uint8_t*)0x7fff001fedc4 = t395;
    *(uint8_t*)0x7fff001fedc3 = t396;
    *(uint8_t*)0x7fff001fedc2 = t397;
    *(uint8_t*)0x7fff001fedc1 = t398;
    *(uint64_t*)0x7fff001fedc0 = v4458;

    // 0x141d681fb: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t399;
    *(uint8_t*)0x7fff001fed06 = t400;
    *(uint8_t*)0x7fff001fed05 = t401;
    *(uint8_t*)0x7fff001fed04 = t402;
    *(uint8_t*)0x7fff001fed03 = t403;
    *(uint8_t*)0x7fff001fed02 = t404;
    *(uint8_t*)0x7fff001fed01 = t405;
    *(uint64_t*)0x7fff001fed00 = v4473;

    // 0x141d68209: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v4486;

    // 0x141d68217: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4499;

    // 0x141d68225: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t413;
    *(uint8_t*)0x7fff001fed56 = t414;
    *(uint8_t*)0x7fff001fed55 = t415;
    *(uint8_t*)0x7fff001fed54 = t416;
    *(uint8_t*)0x7fff001fed53 = t417;
    *(uint8_t*)0x7fff001fed52 = t418;
    *(uint8_t*)0x7fff001fed51 = t419;
    *(uint64_t*)0x7fff001fed50 = v4512;

    // 0x141d68240: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t420;
    *(uint8_t*)0x7fff001fee2f = t420;

    // 0x141d682ca: movzx ebx, cl
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x141d682d9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4693;

    // 0x141d68317: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t423;
    *(uint8_t*)0x7fff001fecc6 = t424;
    *(uint8_t*)0x7fff001fecc5 = t425;
    *(uint8_t*)0x7fff001fecc4 = t426;
    *(uint8_t*)0x7fff001fecc3 = t427;
    *(uint8_t*)0x7fff001fecc2 = t428;
    *(uint8_t*)0x7fff001fecc1 = t429;
    *(uint64_t*)0x7fff001fecc0 = v4759;

    // 0x141d6832c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t430;
    *(uint8_t*)0x7fff001fecbe = t431;
    *(uint8_t*)0x7fff001fecbd = t432;
    *(uint8_t*)0x7fff001fecbc = t433;
    *(uint8_t*)0x7fff001fecbb = t434;
    *(uint8_t*)0x7fff001fecba = t435;
    *(uint8_t*)0x7fff001fecb9 = t436;
    *(uint64_t*)0x7fff001fecb8 = v4776;

    // 0x141d68348: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v4813;

    // 0x141d6834f: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t444;
    *(uint8_t*)0x7fff001fecd6 = t445;
    *(uint8_t*)0x7fff001fecd5 = t446;
    *(uint8_t*)0x7fff001fecd4 = t447;
    *(uint8_t*)0x7fff001fecd3 = t448;
    *(uint8_t*)0x7fff001fecd2 = t449;
    *(uint8_t*)0x7fff001fecd1 = t450;
    *(uint64_t*)0x7fff001fecd0 = v4828;

    // 0x141d68359: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t451;
    *(uint8_t*)0x7fff001fecce = t452;
    *(uint8_t*)0x7fff001feccd = t453;
    *(uint8_t*)0x7fff001feccc = t454;
    *(uint8_t*)0x7fff001feccb = t455;
    *(uint8_t*)0x7fff001fecca = t456;
    *(uint8_t*)0x7fff001fecc9 = t457;
    *(uint64_t*)0x7fff001fecc8 = v4847;

    // 0x141d6836a: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xea;
    *(uint8_t*)0x7fff001feca6 = 0x57;
    *(uint8_t*)0x7fff001feca5 = 0xd7;
    *(uint8_t*)0x7fff001feca4 = 0x69;
    *(uint8_t*)0x7fff001feca3 = 0x65;
    *(uint8_t*)0x7fff001feca2 = 0x49;
    *(uint8_t*)0x7fff001feca1 = 0x21;
    *(uint64_t*)0x7fff001feca0 = v4876;

    // 0x141d68384: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0x80;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xe0;
    *(uint8_t*)0x7fff001feca9 = 0xf;
    *(uint64_t*)0x7fff001feca8 = v4903;

    // 0x141d6838b: add qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t458;
    *(uint8_t*)0x7fff001fed06 = t459;
    *(uint8_t*)0x7fff001fed05 = t460;
    *(uint8_t*)0x7fff001fed04 = t461;
    *(uint8_t*)0x7fff001fed03 = t462;
    *(uint8_t*)0x7fff001fed02 = t463;
    *(uint8_t*)0x7fff001fed01 = t464;
    *(uint64_t*)0x7fff001fed00 = t208;

    // 0x141d68396: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = 0xea;
    *(uint8_t*)0x7fff001fec7e = 0x57;
    *(uint8_t*)0x7fff001fec7d = 0x57;
    *(uint8_t*)0x7fff001fec7c = 0x6a;
    *(uint8_t*)0x7fff001fec7b = 0x65;
    *(uint8_t*)0x7fff001fec7a = 0x29;
    *(uint8_t*)0x7fff001fec79 = 0x31;
    *(uint64_t*)0x7fff001fec78 = v4939;

    // 0x141d683a3: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x64;
    *(uint8_t*)0x7fff001fec86 = 0x36;
    *(uint8_t*)0x7fff001fec85 = 0x87;
    *(uint8_t*)0x7fff001fec84 = 0xd9;
    *(uint8_t*)0x7fff001fec83 = 0x2a;
    *(uint8_t*)0x7fff001fec82 = 0x14;
    *(uint8_t*)0x7fff001fec81 = 0x60;
    *(uint64_t*)0x7fff001fec80 = v4956;

    // 0x141d683aa: add qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t465;
    *(uint8_t*)0x7fff001fed8e = t466;
    *(uint8_t*)0x7fff001fed8d = t467;
    *(uint8_t*)0x7fff001fed8c = t468;
    *(uint8_t*)0x7fff001fed8b = t469;
    *(uint8_t*)0x7fff001fed8a = t470;
    *(uint8_t*)0x7fff001fed89 = t471;
    *(uint64_t*)0x7fff001fed88 = t210;

    // 0x141d683c1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x42;
    *(uint8_t*)0x7fff001fecb6 = 0x1d;
    *(uint8_t*)0x7fff001fecb5 = 0x1c;
    *(uint8_t*)0x7fff001fecb4 = 0xce;
    *(uint8_t*)0x7fff001fecb3 = 0xab;
    *(uint8_t*)0x7fff001fecb2 = 0x17;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v4994;

    // 0x141d683d5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t472;
    *(uint8_t*)0x7fff001fedae = t473;
    *(uint8_t*)0x7fff001fedad = t474;
    *(uint8_t*)0x7fff001fedac = t475;
    *(uint8_t*)0x7fff001fedab = t476;
    *(uint8_t*)0x7fff001fedaa = t477;
    *(uint8_t*)0x7fff001feda9 = t478;
    *(uint64_t*)0x7fff001feda8 = v5016;

    // 0x141d683e9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t479;
    *(uint8_t*)0x7fff001fed76 = t480;
    *(uint8_t*)0x7fff001fed75 = t481;
    *(uint8_t*)0x7fff001fed74 = t482;
    *(uint8_t*)0x7fff001fed73 = t483;
    *(uint8_t*)0x7fff001fed72 = t484;
    *(uint8_t*)0x7fff001fed71 = t485;
    *(uint64_t*)0x7fff001fed70 = v5037;

    // 0x141d6842e: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fed38 = 0xa4e6526c;

    // 0x141d68468: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x15;
    *(uint8_t*)0x7fff001feda6 = 0xa8;
    *(uint8_t*)0x7fff001feda5 = 0xa8;
    *(uint8_t*)0x7fff001feda4 = 0x95;
    *(uint8_t*)0x7fff001feda3 = 0x9a;
    *(uint8_t*)0x7fff001feda2 = 0xd6;
    *(uint8_t*)0x7fff001feda1 = 0xce;
    *(uint64_t*)0x7fff001feda0 = v5171;

    // 0x141d68479: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed3f = 0x15;
    *(uint8_t*)0x7fff001fed3e = 0xa8;
    *(uint8_t*)0x7fff001fed3d = 0xa8;
    *(uint8_t*)0x7fff001fed3c = 0x95;
    *(uint8_t*)0x7fff001fed3b = 0x9a;
    *(uint8_t*)0x7fff001fed3a = 0xd6;
    *(uint8_t*)0x7fff001fed39 = 0xce;
    *(uint64_t*)0x7fff001fed38 = v5171;

    // 0x141d684e5: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t486;
    *(uint8_t*)0x7fff001fece6 = t487;
    *(uint8_t*)0x7fff001fece5 = t488;
    *(uint8_t*)0x7fff001fece4 = t489;
    *(uint8_t*)0x7fff001fece3 = t490;
    *(uint8_t*)0x7fff001fece2 = t491;
    *(uint8_t*)0x7fff001fece1 = t492;
    *(uint64_t*)0x7fff001fece0 = v4391;

    // 0x141d68510: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = t493;
    *(uint8_t*)0x7fff001ff026 = t494;
    *(uint8_t*)0x7fff001ff025 = t495;
    *(uint8_t*)0x7fff001ff024 = t496;
    *(uint8_t*)0x7fff001ff023 = t497;
    *(uint8_t*)0x7fff001ff022 = t498;
    *(uint8_t*)0x7fff001ff021 = t499;
    *(uint64_t*)0x7fff001ff020 = v5355;

    // 0x141d68521: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x3d;
    *(uint8_t*)0x7fff001fec96 = 0x8c;
    *(uint8_t*)0x7fff001fec95 = 0xed;
    *(uint8_t*)0x7fff001fec94 = 0x21;
    *(uint8_t*)0x7fff001fec93 = 0xd9;
    *(uint8_t*)0x7fff001fec92 = 0xfa;
    *(uint8_t*)0x7fff001fec91 = 0x92;
    *(uint64_t*)0x7fff001fec90 = v5378;

    // 0x141d6854a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t500;
    *(uint8_t*)0x7fff001fec8e = t501;
    *(uint8_t*)0x7fff001fec8d = t502;
    *(uint8_t*)0x7fff001fec8c = t503;
    *(uint8_t*)0x7fff001fec8b = t504;
    *(uint8_t*)0x7fff001fec8a = t505;
    *(uint8_t*)0x7fff001fec89 = t506;
    *(uint64_t*)0x7fff001fec88 = v5420;

    // 0x141d6856c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t507;
    *(uint8_t*)0x7fff001fec9e = t508;
    *(uint8_t*)0x7fff001fec9d = t509;
    *(uint8_t*)0x7fff001fec9c = t510;
    *(uint8_t*)0x7fff001fec9b = t511;
    *(uint8_t*)0x7fff001fec9a = t512;
    *(uint8_t*)0x7fff001fec99 = t513;
    *(uint64_t*)0x7fff001fec98 = v5457;

    // 0x141d68589: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t514;
    *(uint8_t*)0x7fff001fecde = t515;
    *(uint8_t*)0x7fff001fecdd = t516;
    *(uint8_t*)0x7fff001fecdc = t517;
    *(uint8_t*)0x7fff001fecdb = t518;
    *(uint8_t*)0x7fff001fecda = t519;
    *(uint8_t*)0x7fff001fecd9 = t520;
    *(uint64_t*)0x7fff001fecd8 = v5490;

    // 0x141d68667: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5736;

    // 0x141d68693: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5784;

    // 0x141d6869a: add qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t521;
    *(uint8_t*)0x7fff001fed56 = t522;
    *(uint8_t*)0x7fff001fed55 = t523;
    *(uint8_t*)0x7fff001fed54 = t524;
    *(uint8_t*)0x7fff001fed53 = t525;
    *(uint8_t*)0x7fff001fed52 = t526;
    *(uint8_t*)0x7fff001fed51 = t527;
    *(uint64_t*)0x7fff001fed50 = t217;

    // 0x141d686ab: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5818;

    // 0x141d686b6: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x36;
    *(uint8_t*)0x7fff001fed2e = 0x67;
    *(uint8_t*)0x7fff001fed2d = 0xd3;
    *(uint8_t*)0x7fff001fed2c = 0x8f;
    *(uint8_t*)0x7fff001fed2b = 0x84;
    *(uint8_t*)0x7fff001fed2a = 0xf;
    *(uint8_t*)0x7fff001fed29 = 0xc3;
    *(uint64_t*)0x7fff001fed28 = v5065;

    // 0x141d686c5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5862;

    // 0x141d686ec: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5761;

    // 0x141d686f7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5931;

    // 0x141d6871c: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5977;

    // 0x141d68764: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6876d: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d687a7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6186;

    // 0x141d687e2: cmp qword ptr [rbp - 0x50], rdx
    *(bytes<0>*)<sym> = v5931;

    // 0x141d687f5: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5997;

    // 0x141d687ff: mov dword ptr [r8 + rdx], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x141d68805: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6881c: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68837: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68846: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68876: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xd7;
    *(uint8_t*)0x7fff001fee0e = 0x1d;
    *(uint8_t*)0x7fff001fee0d = 0xbd;
    *(uint8_t*)0x7fff001fee0c = 0xc7;
    *(uint8_t*)0x7fff001fee0b = 0xc6;
    *(uint8_t*)0x7fff001fee0a = 0x24;
    *(uint8_t*)0x7fff001fee09 = 0xc9;
    *(uint64_t*)0x7fff001fee08 = v6513;

    // 0x141d68912: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6716;

    // 0x141d68915: adc r10d, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x141d6891b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6892b: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t529;
    *(uint8_t*)0x7fff001fee16 = t530;
    *(uint8_t*)0x7fff001fee15 = t531;
    *(uint8_t*)0x7fff001fee14 = t532;
    *(uint8_t*)0x7fff001fee13 = t533;
    *(uint8_t*)0x7fff001fee12 = t534;
    *(uint8_t*)0x7fff001fee11 = t535;
    *(uint64_t*)0x7fff001fee10 = v6784;

    // 0x141d68934: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t536;
    *(uint8_t*)0x7fff001fee26 = t537;
    *(uint8_t*)0x7fff001fee25 = t538;
    *(uint8_t*)0x7fff001fee24 = t539;
    *(uint8_t*)0x7fff001fee23 = t540;
    *(uint8_t*)0x7fff001fee22 = t541;
    *(uint8_t*)0x7fff001fee21 = t542;
    *(uint64_t*)0x7fff001fee20 = v6803;

    // 0x141d68964: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6824;

    // 0x141d68975: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6885;

    // 0x141d68980: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6904;

    // 0x141d689af: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6961;

    // 0x141d689ef: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d689f8: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68a10: mov dword ptr [rbp - 0xfc], r14d
    *(uint8_t*)0x7fff001fed37 = 0xb;
    *(uint8_t*)0x7fff001fed36 = 0xcf;
    *(uint8_t*)0x7fff001fed35 = 0xbc;
    *(uint8_t*)0x7fff001fed34 = 0x10;
    *(uint32_t*)0x7fff001fed34 = 0xbcfbc10;

    // 0x141d68a29: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0xb;
    *(uint8_t*)0x7fff001fee06 = 0xcf;
    *(uint8_t*)0x7fff001fee05 = 0xbc;
    *(uint8_t*)0x7fff001fee04 = 0x10;
    *(uint32_t*)0x7fff001fee04 = 0xbcfbc10;

    // 0x141d68a33: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68a43: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68a8e: cmp qword ptr [rbp - 0x58], rax
    *(bytes<0>*)<sym> = v6885;

    // 0x141d68a99: cmp rax, r9
    *(bytes<0>*)<sym> = v7283;

    // 0x141d68ac8: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68ada: cmp dword ptr [rbp - 0x2c], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68b3d: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t543;
    *(uint8_t*)0x7fff001ff00e = t544;
    *(uint8_t*)0x7fff001ff00d = t545;
    *(uint8_t*)0x7fff001ff00c = t546;
    *(uint8_t*)0x7fff001ff00b = t547;
    *(uint8_t*)0x7fff001ff00a = t548;
    *(uint8_t*)0x7fff001ff009 = t549;
    *(uint64_t*)0x7fff001ff008 = v7544;

    // 0x141d68b60: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t550;
    *(uint8_t*)0x7fff001fed7e = t551;
    *(uint8_t*)0x7fff001fed7d = t552;
    *(uint8_t*)0x7fff001fed7c = t553;
    *(uint8_t*)0x7fff001fed7b = t554;
    *(uint8_t*)0x7fff001fed7a = t555;
    *(uint8_t*)0x7fff001fed79 = t556;
    *(uint64_t*)0x7fff001fed78 = v7579;

    // 0x141d68bbe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x15;
    *(uint8_t*)0x7fff001fedee = 0xa8;
    *(uint8_t*)0x7fff001feded = 0xa8;
    *(uint8_t*)0x7fff001fedec = 0x95;
    *(uint8_t*)0x7fff001fedeb = 0x9a;
    *(uint8_t*)0x7fff001fedea = 0xd6;
    *(uint8_t*)0x7fff001fede9 = 0xce;
    *(uint64_t*)0x7fff001fede8 = v7670;

    // 0x141d68bf3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x15;
    *(uint8_t*)0x7fff001fedde = 0xa8;
    *(uint8_t*)0x7fff001feddd = 0xa8;
    *(uint8_t*)0x7fff001feddc = 0x95;
    *(uint8_t*)0x7fff001feddb = 0x9a;
    *(uint8_t*)0x7fff001fedda = 0xd6;
    *(uint8_t*)0x7fff001fedd9 = 0xce;
    *(uint64_t*)0x7fff001fedd8 = v7727;

    // 0x141d68c05: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v7751;

    // 0x141d68c10: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t564;
    *(uint8_t*)0x7fff001fede6 = t565;
    *(uint8_t*)0x7fff001fede5 = t566;
    *(uint8_t*)0x7fff001fede4 = t567;
    *(uint8_t*)0x7fff001fede3 = t568;
    *(uint8_t*)0x7fff001fede2 = t569;
    *(uint8_t*)0x7fff001fede1 = t570;
    *(uint64_t*)0x7fff001fede0 = v7773;

    // 0x141d68c31: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t571;
    *(uint8_t*)0x7fff001fee16 = t572;
    *(uint8_t*)0x7fff001fee15 = t573;
    *(uint8_t*)0x7fff001fee14 = t574;
    *(uint8_t*)0x7fff001fee13 = t575;
    *(uint8_t*)0x7fff001fee12 = t576;
    *(uint8_t*)0x7fff001fee11 = t577;
    *(uint64_t*)0x7fff001fee10 = v7806;

    // 0x141d68c4c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t578;
    *(uint8_t*)0x7fff001fedd6 = t579;
    *(uint8_t*)0x7fff001fedd5 = t580;
    *(uint8_t*)0x7fff001fedd4 = t581;
    *(uint8_t*)0x7fff001fedd3 = t582;
    *(uint8_t*)0x7fff001fedd2 = t583;
    *(uint8_t*)0x7fff001fedd1 = t584;
    *(uint64_t*)0x7fff001fedd0 = v7837;

    // 0x141d68c53: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t585;
    *(uint8_t*)0x7fff001fee26 = t586;
    *(uint8_t*)0x7fff001fee25 = t587;
    *(uint8_t*)0x7fff001fee24 = t588;
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint64_t*)0x7fff001fee20 = v7856;

    // 0x141d68d10: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t592;
    *(uint8_t*)0x7fff001fed6e = t593;
    *(uint8_t*)0x7fff001fed6d = t594;
    *(uint8_t*)0x7fff001fed6c = t595;
    *(uint8_t*)0x7fff001fed6b = t596;
    *(uint8_t*)0x7fff001fed6a = t597;
    *(uint8_t*)0x7fff001fed69 = t598;
    *(uint64_t*)0x7fff001fed68 = v8071;

    // 0x141d68d28: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8099;

    // 0x141d68d5b: movzx esi, cl
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x141d68d97: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t601;
    *(uint8_t*)0x7fff001fed9e = t602;
    *(uint8_t*)0x7fff001fed9d = t603;
    *(uint8_t*)0x7fff001fed9c = t604;
    *(uint8_t*)0x7fff001fed9b = t605;
    *(uint8_t*)0x7fff001fed9a = t606;
    *(uint8_t*)0x7fff001fed99 = t607;
    *(uint64_t*)0x7fff001fed98 = v8231;

    // 0x141d68dc8: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8299;

    // 0x141d68df7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8173;

    // 0x141d68dfe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t608;
    *(uint8_t*)0x7fff001fed96 = t609;
    *(uint8_t*)0x7fff001fed95 = t610;
    *(uint8_t*)0x7fff001fed94 = t611;
    *(uint8_t*)0x7fff001fed93 = t612;
    *(uint8_t*)0x7fff001fed92 = t613;
    *(uint8_t*)0x7fff001fed91 = t614;
    *(uint64_t*)0x7fff001fed90 = v8375;

    // 0x141d68eac: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t608;
    *(uint8_t*)0x7fff001fee46 = t609;
    *(uint8_t*)0x7fff001fee45 = t610;
    *(uint8_t*)0x7fff001fee44 = t611;
    *(uint8_t*)0x7fff001fee43 = t612;
    *(uint8_t*)0x7fff001fee42 = t613;
    *(uint8_t*)0x7fff001fee41 = t614;
    *(uint64_t*)0x7fff001fee40 = v8375;

    // 0x141d68eb0: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t615;
    *(uint8_t*)0x7fff001fee4e = t616;
    *(uint8_t*)0x7fff001fee4d = t617;
    *(uint8_t*)0x7fff001fee4c = t618;
    *(uint8_t*)0x7fff001fee4b = t619;
    *(uint8_t*)0x7fff001fee4a = t620;
    *(uint8_t*)0x7fff001fee49 = t621;
    *(uint64_t*)0x7fff001fee48 = v8588;

    // 0x141d68eb4: mov eax, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t622;

    // 0x141d68f49: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v8813;

    // 0x141d68f67: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8857;

    // 0x141d68f7f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t623;
    *(uint8_t*)0x7fff001fed8e = t624;
    *(uint8_t*)0x7fff001fed8d = t625;
    *(uint8_t*)0x7fff001fed8c = t626;
    *(uint8_t*)0x7fff001fed8b = t627;
    *(uint8_t*)0x7fff001fed8a = t628;
    *(uint8_t*)0x7fff001fed89 = t629;
    *(uint64_t*)0x7fff001fed88 = v8880;

    // 0x141d68fe8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t630;
    *(uint8_t*)0x7fff001fedc6 = t631;
    *(uint8_t*)0x7fff001fedc5 = t632;
    *(uint8_t*)0x7fff001fedc4 = t633;
    *(uint8_t*)0x7fff001fedc3 = t634;
    *(uint8_t*)0x7fff001fedc2 = t635;
    *(uint8_t*)0x7fff001fedc1 = t636;
    *(uint64_t*)0x7fff001fedc0 = v8970;

    // 0x141d68ffe: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9001;

    // 0x141d69038: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9076;

    // 0x141d69068: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9136;

    // 0x141d690af: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9238;

    // 0x141d690d7: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v9297;

    // 0x141d690ff: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9330;

    // 0x141d69149: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v9405;

    // 0x141d69177: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9447;

    // 0x141d6917f: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9428;

    // 0x141d69225: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v9685;

    // 0x141d692a2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v9822;

    // 0x14042bc67: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14042bc6c;

    // 0x14042bc74: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14042bc78;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;
```
