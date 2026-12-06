# Devirtualized pseudocode — chain driver_1403b7f7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b7f7f` |
| seed | `0xec66be5d62cb9880` |
| insns_emulated | `3533` |
| expected_insns | `1363` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94bcfbc1001c82f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1249 |
| raw mem_writes | 5801 |
| stmts after lifting | 2914 |
| constant-only writes before fold | 1486 |
| constant-only writes after fold  | 1486 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 880 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.16 |

## Final register state (meta.final_regs)

```
   rax = 0x94bcfbc1001c7281
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94bcfbc1001c82fb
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
  t116 = zext<?>(v4693)
  t117 = zext<?>(v4719)
  t118 = (v4720 | v4619)
  t119 = (v4736 * v4734)
  t120 = extract<127:64>((zext<?>(v4736) * 0xd24c963a0a1a558c))
  t121 = (v4743 * v4727)
  t122 = (v4739 + v4745)
  t123 = (v4759 * v4391)
  t124 = (v4776 * v4761)
  t125 = (v4793 - v4391)
  t126 = (v4803 + v4795)
  t127 = (v4795 - v4815)
  t128 = (v4471 + v4830)
  t129 = (v4738 + v5016)
  t130 = ((v5037 + v4749) + zext<?>(v5020))
  t131 = (v5314 - v4391)
  t132 = (v5327 + v5307)
  t133 = (v5343 + v5335)
  t134 = (v5353 + v4391)
  t135 = (v5414 * v4757)
  t136 = (v5380 + v5422)
  t137 = (v5439 - v5437)
  t138 = (v5449 + v5441)
  t139 = (v5437 + v4553)
  t140 = (v5474 + v5459)
  t141 = (v5490 - v5482)
  t142 = (v6537 >> 0x29)
  t143 = (v6573 & v6535)
  t144 = (v6684 >> 0x21)
  t145 = (v6651 & v6709)
  t146 = (v6632 >> 0x22)
  t147 = zext<?>(v6740)
  t148 = (v6653 & v6709)
  t149 = (v6764 << 0x22)
  t150 = (v6772 | v6749)
  t151 = (v6779 - v6522)
  t152 = (v7518 - v7522)
  t153 = (v7522 + v7508)
  t154 = (v7542 + v7532)
  t155 = (v7569 * v7571)
  t156 = (v7577 + v7579)
  t157 = (v7689 ^ v7691)
  t158 = (v7693 * v7691)
  t159 = (v7704 >> 0x3c)
  t160 = (v7713 >> 0x20)
  t161 = (v7715 >> (zext<64>(extract<7:0>(v7706)) & 0x3f))
  t162 = (v7722 ^ v7700)
  t163 = (v7742 * v7691)
  t164 = (v7749 ^ v3138)
  t165 = (v7773 * v7571)
  t166 = (v7790 * v7775)
  t167 = (v7796 + v7792)
  t168 = (v7792 - v7808)
  t169 = (v7520 + v7831)
  t170 = (v7941 + v7760)
  t171 = (v7943 * v7571)
  t172 = (v7955 - v7951)
  t173 = (v7965 + v7951)
  t174 = (v7977 - v7969)
  t175 = (v7987 + v7979)
  t176 = (v8010 ^ v8006)
  t177 = (v8012 * v8006)
  t178 = (v8023 >> 0x3c)
  t179 = (v8032 >> 0x20)
  t180 = (v8034 >> (zext<64>(extract<7:0>(v8025)) & 0x3f))
  t181 = (v8041 ^ v8019)
  t182 = (v8062 * v8006)
  t183 = (v8069 ^ v3861)
  t184 = (v8091 - v8054)
  t185 = (v8118 - v8054)
  t186 = (v8120 - v8114)
  t187 = (v8136 + v8128)
  t188 = concat(extract<63:8>(v8128), ((v4280 == 1) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v8128), (((v4280 == 1) ? 0x1 : 0x0) & ((v4186 == 1) ? 0x1 : 0x0)))
  t190 = concat(extract<63:8>(v8128), ((((v4280 == 1) ? 0x1 : 0x0) & ((v4186 == 1) ? 0x1 : 0x0)) & ((v4350 == 1) ? 0x1 : 0x0)))
  t191 = zext<?>(v8172)
  t192 = (v8184 ^ v8182)
  t193 = (v8186 * v8182)
  t194 = (v8197 >> 0x3c)
  t195 = (v8206 >> 0x20)
  t196 = (v8208 >> (zext<64>(extract<7:0>(v8199)) & 0x3f))
  t197 = (v8215 ^ v8193)
  t198 = (v8222 * v8182)
  t199 = (v8229 ^ v4156)
  t200 = (v8138 * v4694)
  t201 = (v8114 + v8253)
  t202 = (v8257 + v8054)
  t203 = (v8240 - v8054)
  t204 = (v8267 - v8114)
  t205 = (v8275 - v8253)
  t206 = (v8291 - v8259)
  t207 = (v8326 + v8318)
  t208 = (v8259 + v4352)
  t209 = (v8352 + v8344)
  t210 = (v8396 * v4761)
  t211 = (v8402 * v8404)
  t212 = (v8404 + v8410)
  t213 = (v8406 + v8410)
  t214 = (v8438 - v8440)
  t215 = (v8464 - v8460)
  t216 = (v8472 - v8460)
  t217 = (v8398 + v4391)
  t218 = (v8504 + v8440)
  t219 = (v8428 - v8480)
  t220 = (v8512 + v8480)
  t221 = (v8520 * v8536)
  t222 = (v8488 - v8538)
  t223 = (v8496 - v8538)
  t224 = (v8528 + v8538)
  t225 = zext<?>(v8622)
  t226 = (v4473 + v4905)
  t227 = (v8623 + v8635)
  t228 = (v8723 - v8719)
  t229 = (v8685 - v8719)
  t230 = (v8693 - v8719)
  t231 = (v8711 + v8719)
  t232 = (v8725 * v8536)
  t233 = (v8733 - v8757)
  t234 = (v8741 - v8757)
  t235 = (v8749 + v8757)
  t236 = (v4486 + v4958)
  t237 = (v8878 + v8880)
  t238 = (v7934 - v7753)
  t239 = (v8946 + v8938)
  t240 = (v8956 * v3398)
  t241 = (v8962 + v8958)
  t242 = (v8991 - v8989)
  t243 = (v9020 | v8761)
  t244 = (v4512 + v5500)
  t245 = (v8958 - v8976)
  t246 = (v9068 + v9060)
  t247 = (v9117 | v9018)
  t248 = (v9130 * v9119)
  t249 = (v7877 - v8989)
  t250 = (v9165 - v9138)
  t251 = (v9194 - v9153)
  t252 = (v9202 * v9185)
  t253 = (v9261 * v7775)
  t254 = (v9263 + v8989)
  t255 = (v9267 + v7808)
  t256 = (v9283 + v9138)
  t257 = (v9351 - v9353)
  t258 = (v9355 - v9363)
  t259 = (v9375 + v9373)
  t260 = (v9043 * v9377)
  t261 = (v9399 + v9385)
  t262 = (v9479 + v9481)
  t263 = (v9491 * v9493)
  t264 = (v9493 + v9481)
  t265 = (v9495 + v9481)
  t266 = (v9517 + v5422)
  t267 = (v9525 + v5459)
  t268 = (v9551 - v9585)
  t269 = (v9559 - v9585)
  t270 = (v9567 - v9585)
  t271 = (v9575 + v9585)
  t272 = (v9589 * v9621)
  t273 = (v9597 - v9623)
  t274 = (v9605 - v9623)
  t275 = (v9613 + v9623)
  t276 = (v9673 + v9665)
  t277 = (v9714 - v9706)
  t278 = (v9724 + v9716)
  t279 = (v9726 * v9621)
  t280 = (v9740 - v9706)
  t281 = (v9734 + v9706)
  t282 = (v9742 - v9734)
  t283 = (v9760 - v9750)
  t284 = (v9784 + v9782)
  t285 = (v9750 + v4352)
  t286 = (v9810 + v9802)
  t287 = (v9853 + v9845)
  t288 = (v9845 - v9863)
  t289 = (v9875 + v9867)
  t290 = (v9877 * v9738)
  t291 = (v9867 - v9885)
  t292 = (v9897 + v9889)
  t293 = (v9919 + v9911)
  t294 = (v9933 + v8972)
  t295 = (v9943 + v9863)
  t296 = (v9951 + v9885)
  t297 = (v9983 + v9975)
  t298 = (v9985 + v8377)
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
  t383 = extract<63:56>(v3098)
  t384 = extract<55:48>(v3098)
  t385 = extract<47:40>(v3098)
  t386 = extract<39:32>(v3098)
  t387 = extract<31:24>(v3098)
  t388 = extract<23:16>(v3098)
  t389 = extract<15:8>(v3098)
  t390 = extract<63:56>(v3138)
  t391 = extract<55:48>(v3138)
  t392 = extract<47:40>(v3138)
  t393 = extract<39:32>(v3138)
  t394 = extract<31:24>(v3138)
  t395 = extract<23:16>(v3138)
  t396 = extract<15:8>(v3138)
  t397 = (v3356 - v3363)
  t398 = (extract<31:0>(v3395) & extract<31:0>(v3303))
  t399 = extract<63:56>(v3398)
  t400 = extract<55:48>(v3398)
  t401 = extract<47:40>(v3398)
  t402 = extract<39:32>(v3398)
  t403 = extract<31:24>(v3397)
  t404 = extract<23:16>(v3397)
  t405 = extract<15:8>(v3397)
  t406 = extract<63:56>(v3861)
  t407 = extract<55:48>(v3861)
  t408 = extract<47:40>(v3861)
  t409 = extract<39:32>(v3861)
  t410 = extract<31:24>(v3861)
  t411 = extract<23:16>(v3861)
  t412 = extract<15:8>(v3861)
  t413 = (v4171 - v4178)
  t414 = extract<63:56>(v3748)
  t415 = extract<55:48>(v3748)
  t416 = extract<47:40>(v3748)
  t417 = extract<39:32>(v3748)
  t418 = extract<31:24>(v3748)
  t419 = extract<23:16>(v3748)
  t420 = extract<15:8>(v3748)
  t421 = extract<63:56>(v4156)
  t422 = extract<55:48>(v4156)
  t423 = extract<47:40>(v4156)
  t424 = extract<39:32>(v4156)
  t425 = extract<31:24>(v4156)
  t426 = extract<23:16>(v4156)
  t427 = extract<15:8>(v4156)
  t428 = (v4265 - v4272)
  t429 = (v4335 - v4342)
  t430 = extract<63:56>(v4406)
  t431 = extract<55:48>(v4406)
  t432 = extract<47:40>(v4406)
  t433 = extract<39:32>(v4406)
  t434 = extract<31:24>(v4406)
  t435 = extract<23:16>(v4406)
  t436 = extract<15:8>(v4406)
  t437 = extract<63:56>(v4432)
  t438 = extract<55:48>(v4432)
  t439 = extract<47:40>(v4432)
  t440 = extract<39:32>(v4432)
  t441 = extract<31:24>(v4432)
  t442 = extract<23:16>(v4432)
  t443 = extract<15:8>(v4432)
  t444 = extract<63:56>(v4458)
  t445 = extract<55:48>(v4458)
  t446 = extract<47:40>(v4458)
  t447 = extract<39:32>(v4458)
  t448 = extract<31:24>(v4458)
  t449 = extract<23:16>(v4458)
  t450 = extract<15:8>(v4458)
  t451 = extract<63:56>(v4473)
  t452 = extract<55:48>(v4473)
  t453 = extract<47:40>(v4473)
  t454 = extract<39:32>(v4473)
  t455 = extract<31:24>(v4473)
  t456 = extract<23:16>(v4473)
  t457 = extract<15:8>(v4473)
  t458 = extract<63:56>(v4486)
  t459 = extract<55:48>(v4486)
  t460 = extract<47:40>(v4486)
  t461 = extract<39:32>(v4486)
  t462 = extract<31:24>(v4486)
  t463 = extract<23:16>(v4486)
  t464 = extract<15:8>(v4486)
  t465 = extract<63:56>(v4512)
  t466 = extract<55:48>(v4512)
  t467 = extract<47:40>(v4512)
  t468 = extract<39:32>(v4512)
  t469 = extract<31:24>(v4512)
  t470 = extract<23:16>(v4512)
  t471 = extract<15:8>(v4512)
  t472 = ((v4350 == 1) ? 0x1 : 0x0)
  t473 = ((((v4280 == 1) ? 0x1 : 0x0) & ((v4350 == 1) ? 0x1 : 0x0)) & ((v4186 == 1) ? 0x1 : 0x0))
  t474 = zext<?>(v4673)
  t475 = (extract<31:0>(v4691) & 0x1)
  t476 = extract<63:56>(v4694)
  t477 = extract<55:48>(v4694)
  t478 = extract<47:40>(v4694)
  t479 = extract<39:32>(v4694)
  t480 = extract<31:24>(v4693)
  t481 = extract<23:16>(v4693)
  t482 = extract<15:8>(v4693)
  t483 = (v4693 | 0x1)
  t484 = extract<63:56>(v4761)
  t485 = extract<55:48>(v4761)
  t486 = extract<47:40>(v4761)
  t487 = extract<39:32>(v4761)
  t488 = extract<31:24>(v4761)
  t489 = extract<23:16>(v4761)
  t490 = extract<15:8>(v4761)
  t491 = extract<63:56>(v4778)
  t492 = extract<55:48>(v4778)
  t493 = extract<47:40>(v4778)
  t494 = extract<39:32>(v4778)
  t495 = extract<31:24>(v4778)
  t496 = extract<23:16>(v4778)
  t497 = extract<15:8>(v4778)
  t498 = extract<63:56>(v4815)
  t499 = extract<55:48>(v4815)
  t500 = extract<47:40>(v4815)
  t501 = extract<39:32>(v4815)
  t502 = extract<31:24>(v4815)
  t503 = extract<23:16>(v4815)
  t504 = extract<15:8>(v4815)
  t505 = extract<63:56>(v4830)
  t506 = extract<55:48>(v4830)
  t507 = extract<47:40>(v4830)
  t508 = extract<39:32>(v4830)
  t509 = extract<31:24>(v4830)
  t510 = extract<23:16>(v4830)
  t511 = extract<15:8>(v4830)
  t512 = extract<63:56>(v4849)
  t513 = extract<55:48>(v4849)
  t514 = extract<47:40>(v4849)
  t515 = extract<39:32>(v4849)
  t516 = extract<31:24>(v4849)
  t517 = extract<23:16>(v4849)
  t518 = extract<15:8>(v4849)
  t519 = extract<63:56>((v4473 + v4905))
  t520 = extract<55:48>((v4473 + v4905))
  t521 = extract<47:40>((v4473 + v4905))
  t522 = extract<39:32>((v4473 + v4905))
  t523 = extract<31:24>((v4473 + v4905))
  t524 = extract<23:16>((v4473 + v4905))
  t525 = extract<15:8>((v4473 + v4905))
  t526 = extract<63:56>((v4486 + v4958))
  t527 = extract<55:48>((v4486 + v4958))
  t528 = extract<47:40>((v4486 + v4958))
  t529 = extract<39:32>((v4486 + v4958))
  t530 = extract<31:24>((v4486 + v4958))
  t531 = extract<23:16>((v4486 + v4958))
  t532 = extract<15:8>((v4486 + v4958))
  t533 = extract<63:56>(v5018)
  t534 = extract<55:48>(v5018)
  t535 = extract<47:40>(v5018)
  t536 = extract<39:32>(v5018)
  t537 = extract<31:24>(v5018)
  t538 = extract<23:16>(v5018)
  t539 = extract<15:8>(v5018)
  t540 = extract<63:56>(v5039)
  t541 = extract<55:48>(v5039)
  t542 = extract<47:40>(v5039)
  t543 = extract<39:32>(v5039)
  t544 = extract<31:24>(v5039)
  t545 = extract<23:16>(v5039)
  t546 = extract<15:8>(v5039)
  t547 = extract<63:56>(v4391)
  t548 = extract<55:48>(v4391)
  t549 = extract<47:40>(v4391)
  t550 = extract<39:32>(v4391)
  t551 = extract<31:24>(v4391)
  t552 = extract<23:16>(v4391)
  t553 = extract<15:8>(v4391)
  t554 = extract<63:56>(v5357)
  t555 = extract<55:48>(v5357)
  t556 = extract<47:40>(v5357)
  t557 = extract<39:32>(v5357)
  t558 = extract<31:24>(v5357)
  t559 = extract<23:16>(v5357)
  t560 = extract<15:8>(v5357)
  t561 = extract<63:56>(v5422)
  t562 = extract<55:48>(v5422)
  t563 = extract<47:40>(v5422)
  t564 = extract<39:32>(v5422)
  t565 = extract<31:24>(v5422)
  t566 = extract<23:16>(v5422)
  t567 = extract<15:8>(v5422)
  t568 = extract<63:56>(v5459)
  t569 = extract<55:48>(v5459)
  t570 = extract<47:40>(v5459)
  t571 = extract<39:32>(v5459)
  t572 = extract<31:24>(v5459)
  t573 = extract<23:16>(v5459)
  t574 = extract<15:8>(v5459)
  t575 = extract<63:56>(v5492)
  t576 = extract<55:48>(v5492)
  t577 = extract<47:40>(v5492)
  t578 = extract<39:32>(v5492)
  t579 = extract<31:24>(v5492)
  t580 = extract<23:16>(v5492)
  t581 = extract<15:8>(v5492)
  t582 = extract<63:56>((v4512 + v5500))
  t583 = extract<55:48>((v4512 + v5500))
  t584 = extract<47:40>((v4512 + v5500))
  t585 = extract<39:32>((v4512 + v5500))
  t586 = extract<31:24>((v4512 + v5500))
  t587 = extract<23:16>((v4512 + v5500))
  t588 = extract<15:8>((v4512 + v5500))
  t589 = (extract<31:0>(v6725) + zext<?>(v6734))
  t590 = extract<63:56>(v6786)
  t591 = extract<55:48>(v6786)
  t592 = extract<47:40>(v6786)
  t593 = extract<39:32>(v6786)
  t594 = extract<31:24>(v6786)
  t595 = extract<23:16>(v6786)
  t596 = extract<15:8>(v6786)
  t597 = extract<63:56>(v6805)
  t598 = extract<55:48>(v6805)
  t599 = extract<47:40>(v6805)
  t600 = extract<39:32>(v6805)
  t601 = extract<31:24>(v6805)
  t602 = extract<23:16>(v6805)
  t603 = extract<15:8>(v6805)
  t604 = extract<63:56>(v7546)
  t605 = extract<55:48>(v7546)
  t606 = extract<47:40>(v7546)
  t607 = extract<39:32>(v7546)
  t608 = extract<31:24>(v7546)
  t609 = extract<23:16>(v7546)
  t610 = extract<15:8>(v7546)
  t611 = extract<63:56>(v7581)
  t612 = extract<55:48>(v7581)
  t613 = extract<47:40>(v7581)
  t614 = extract<39:32>(v7581)
  t615 = extract<31:24>(v7581)
  t616 = extract<23:16>(v7581)
  t617 = extract<15:8>(v7581)
  t618 = extract<63:56>(v7672)
  t619 = extract<55:48>(v7672)
  t620 = extract<47:40>(v7672)
  t621 = extract<39:32>(v7672)
  t622 = extract<31:24>(v7672)
  t623 = extract<23:16>(v7672)
  t624 = extract<15:8>(v7672)
  t625 = extract<63:56>(v7729)
  t626 = extract<55:48>(v7729)
  t627 = extract<47:40>(v7729)
  t628 = extract<39:32>(v7729)
  t629 = extract<31:24>(v7729)
  t630 = extract<23:16>(v7729)
  t631 = extract<15:8>(v7729)
  t632 = extract<63:56>(v7753)
  t633 = extract<55:48>(v7753)
  t634 = extract<47:40>(v7753)
  t635 = extract<39:32>(v7753)
  t636 = extract<31:24>(v7753)
  t637 = extract<23:16>(v7753)
  t638 = extract<15:8>(v7753)
  t639 = extract<63:56>(v7775)
  t640 = extract<55:48>(v7775)
  t641 = extract<47:40>(v7775)
  t642 = extract<39:32>(v7775)
  t643 = extract<31:24>(v7775)
  t644 = extract<23:16>(v7775)
  t645 = extract<15:8>(v7775)
  t646 = extract<63:56>(v7808)
  t647 = extract<55:48>(v7808)
  t648 = extract<47:40>(v7808)
  t649 = extract<39:32>(v7808)
  t650 = extract<31:24>(v7808)
  t651 = extract<23:16>(v7808)
  t652 = extract<15:8>(v7808)
  t653 = extract<63:56>(v7839)
  t654 = extract<55:48>(v7839)
  t655 = extract<47:40>(v7839)
  t656 = extract<39:32>(v7839)
  t657 = extract<31:24>(v7839)
  t658 = extract<23:16>(v7839)
  t659 = extract<15:8>(v7839)
  t660 = extract<63:56>(v7858)
  t661 = extract<55:48>(v7858)
  t662 = extract<47:40>(v7858)
  t663 = extract<39:32>(v7858)
  t664 = extract<31:24>(v7858)
  t665 = extract<23:16>(v7858)
  t666 = extract<15:8>(v7858)
  t667 = extract<63:56>(v8073)
  t668 = extract<55:48>(v8073)
  t669 = extract<47:40>(v8073)
  t670 = extract<39:32>(v8073)
  t671 = extract<31:24>(v8073)
  t672 = extract<23:16>(v8073)
  t673 = extract<15:8>(v8073)
  t674 = ((((v4280 == 1) ? 0x1 : 0x0) & ((v4186 == 1) ? 0x1 : 0x0)) & ((v4350 == 1) ? 0x1 : 0x0))
  t675 = zext<?>(v8171)
  t676 = extract<63:56>(v8233)
  t677 = extract<55:48>(v8233)
  t678 = extract<47:40>(v8233)
  t679 = extract<39:32>(v8233)
  t680 = extract<31:24>(v8233)
  t681 = extract<23:16>(v8233)
  t682 = extract<15:8>(v8233)
  t683 = extract<63:56>(v8377)
  t684 = extract<55:48>(v8377)
  t685 = extract<47:40>(v8377)
  t686 = extract<39:32>(v8377)
  t687 = extract<31:24>(v8377)
  t688 = extract<23:16>(v8377)
  t689 = extract<15:8>(v8377)
  t690 = extract<63:56>(v8590)
  t691 = extract<55:48>(v8590)
  t692 = extract<47:40>(v8590)
  t693 = extract<39:32>(v8590)
  t694 = extract<31:24>(v8590)
  t695 = extract<23:16>(v8590)
  t696 = extract<15:8>(v8590)
  t697 = extract<31:0>(v3098)
  t698 = extract<63:56>(v8815)
  t699 = extract<55:48>(v8815)
  t700 = extract<47:40>(v8815)
  t701 = extract<39:32>(v8815)
  t702 = extract<31:24>(v8815)
  t703 = extract<23:16>(v8815)
  t704 = extract<15:8>(v8815)
  t705 = extract<63:56>(v8882)
  t706 = extract<55:48>(v8882)
  t707 = extract<47:40>(v8882)
  t708 = extract<39:32>(v8882)
  t709 = extract<31:24>(v8882)
  t710 = extract<23:16>(v8882)
  t711 = extract<15:8>(v8882)
  t712 = extract<63:56>(v8972)
  t713 = extract<55:48>(v8972)
  t714 = extract<47:40>(v8972)
  t715 = extract<39:32>(v8972)
  t716 = extract<31:24>(v8972)
  t717 = extract<23:16>(v8972)
  t718 = extract<15:8>(v8972)
  t719 = extract<63:56>(v9138)
  t720 = extract<55:48>(v9138)
  t721 = extract<47:40>(v9138)
  t722 = extract<39:32>(v9138)
  t723 = extract<31:24>(v9138)
  t724 = extract<23:16>(v9138)
  t725 = extract<15:8>(v9138)
  t726 = extract<63:56>(v9240)
  t727 = extract<55:48>(v9240)
  t728 = extract<47:40>(v9240)
  t729 = extract<39:32>(v9240)
  t730 = extract<31:24>(v9240)
  t731 = extract<23:16>(v9240)
  t732 = extract<15:8>(v9240)
  t733 = extract<63:56>(v9299)
  t734 = extract<55:48>(v9299)
  t735 = extract<47:40>(v9299)
  t736 = extract<39:32>(v9299)
  t737 = extract<31:24>(v9299)
  t738 = extract<23:16>(v9299)
  t739 = extract<15:8>(v9299)
  t740 = extract<63:56>(v9407)
  t741 = extract<55:48>(v9407)
  t742 = extract<47:40>(v9407)
  t743 = extract<39:32>(v9407)
  t744 = extract<31:24>(v9407)
  t745 = extract<23:16>(v9407)
  t746 = extract<15:8>(v9407)
  t747 = extract<63:56>(v9687)
  t748 = extract<55:48>(v9687)
  t749 = extract<47:40>(v9687)
  t750 = extract<39:32>(v9687)
  t751 = extract<31:24>(v9687)
  t752 = extract<23:16>(v9687)
  t753 = extract<15:8>(v9687)
  t754 = extract<63:56>(v9824)
  t755 = extract<55:48>(v9824)
  t756 = extract<47:40>(v9824)
  t757 = extract<39:32>(v9824)
  t758 = extract<31:24>(v9824)
  t759 = extract<23:16>(v9824)
  t760 = extract<15:8>(v9824)
  t761 = extract<7:0>(v10059)
  t762 = (0x2 * extract<7:0>(v10059))
  t763 = (0x3 * extract<7:0>(v10059))
  t764 = (0x4 * extract<7:0>(v10059))
  t765 = (0x5 * extract<7:0>(v10059))
  t766 = (0x6 * extract<7:0>(v10059))
  t767 = (0x7 * extract<7:0>(v10059))
  t768 = (0x8 * extract<7:0>(v10059))
  t769 = (0x9 * extract<7:0>(v10059))
  t770 = (0xa * extract<7:0>(v10059))
  t771 = (0xb * extract<7:0>(v10059))
  t772 = (0xc * extract<7:0>(v10059))
  t773 = (0xd * extract<7:0>(v10059))
  t774 = (0xe * extract<7:0>(v10059))
  t775 = (0xf * extract<7:0>(v10059))
  t776 = (0x10 * extract<7:0>(v10059))
  t777 = (0x11 * extract<7:0>(v10059))
  t778 = (0x12 * extract<7:0>(v10059))
  t779 = (0x13 * extract<7:0>(v10059))
  t780 = (0x14 * extract<7:0>(v10059))
  t781 = (0x15 * extract<7:0>(v10059))
  t782 = (0x16 * extract<7:0>(v10059))
  t783 = (0x17 * extract<7:0>(v10059))
  t784 = (0x18 * extract<7:0>(v10059))
  t785 = (0x19 * extract<7:0>(v10059))
  t786 = (0x1a * extract<7:0>(v10059))
  t787 = (0x1b * extract<7:0>(v10059))
  t788 = (0x1c * extract<7:0>(v10059))
  t789 = (0x1d * extract<7:0>(v10059))
  t790 = (0x1e * extract<7:0>(v10059))
  t791 = (0x1f * extract<7:0>(v10059))
  t792 = (0x20 * extract<7:0>(v10059))
  t793 = (0x21 * extract<7:0>(v10059))
  t794 = (0x22 * extract<7:0>(v10059))
  t795 = (0x23 * extract<7:0>(v10059))
  t796 = (0x24 * extract<7:0>(v10059))
  t797 = (0x25 * extract<7:0>(v10059))
  t798 = (0x26 * extract<7:0>(v10059))
  t799 = (0x27 * extract<7:0>(v10059))
  t800 = (0x28 * extract<7:0>(v10059))
  t801 = (0x29 * extract<7:0>(v10059))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427807d1: mov rax, qword ptr [r12]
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

    // 0x141d682d6: and ecx, r9d
    rcx = t116;

    // 0x141d682dd: or ecx, dword ptr [rbp - 0xf0]
    rcx = t116;

    // 0x141d682e3: or ecx, ebx
    rcx = t117;

    // 0x141d682e5: or rcx, rdx
    rcx = t118;

    // 0x141d682f2: mov rax, rcx
    rax = v4727;

    // 0x141d682f5: mul rdx
    rax = t119;
    rdx = t120;

    // 0x141d68302: imul r9, rcx
    r9 = t121;

    // 0x141d68306: add rdx, r9
    rdx = t122;

    // 0x141d68309: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3398;

    // 0x141d68310: mov r10, r9
    r10 = v4757;

    // 0x141d68313: imul r10, r14
    r10 = t123;

    // 0x141d68328: imul rcx, r10
    rcx = t124;

    // 0x141d68333: mov rbx, rcx
    rbx = v4778;

    // 0x141d68336: sub rbx, r14
    rbx = t125;

    // 0x141d68339: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4458;

    // 0x141d6833d: add rcx, rbx
    rcx = t126;

    // 0x141d68340: mov r10, qword ptr [rbp - 0x68]
    r10 = v3714;

    // 0x141d68344: imul rcx, r10
    rcx = v4805;

    // 0x141d6834c: sub rbx, rcx
    rbx = t127;

    // 0x141d68356: add r11, rbx
    r11 = t128;

    // 0x141d68360: mov rcx, r8
    rcx = v4563;

    // 0x141d68366: imul rsi, r10
    rsi = v4575;

    // 0x141d68371: mov r11, rcx
    r11 = v4870;

    // 0x141d68392: imul r13, r10
    r13 = v4602;

    // 0x141d6839d: mov rsi, r10
    rsi = v4813;

    // 0x141d683be: mov r10, rcx
    r10 = v4996;

    // 0x141d683d2: add rax, rcx
    rax = t129;

    // 0x141d683e6: adc rax, rdx
    rax = t130;

    // 0x141d683fd: mov r11, rdi
    r11 = v4544;

    // 0x141d68400: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2880;

    // 0x141d68404: mov rcx, rbx
    rcx = v5069;

    // 0x141d68417: imul rdx, r15
    rdx = v5083;

    // 0x141d6843e: mov rcx, rbx
    rcx = v5069;

    // 0x141d68451: imul rdx, r15
    rdx = v5143;

    // 0x141d684a7: imul rdx, r15
    rdx = v5233;

    // 0x141d684ab: mov r8, r15
    r8 = v4626;

    // 0x141d684ae: mov rcx, rbx
    rcx = v5069;

    // 0x141d684ca: mov r15, qword ptr [rbp - 0x38]
    r15 = v3002;

    // 0x141d684ce: imul rdi, r15
    rdi = v5267;

    // 0x141d684e2: mov rdx, r12
    rdx = v4553;

    // 0x141d684ec: sub rdx, r14
    rdx = t131;

    // 0x141d684ef: add rdx, rcx
    rdx = t132;

    // 0x141d684fc: add rcx, rdx
    rcx = t133;

    // 0x141d684ff: imul rcx, r8
    rcx = v5345;

    // 0x141d68503: add rcx, r14
    rcx = t134;

    // 0x141d68546: imul rdx, r9
    rdx = t135;

    // 0x141d68551: lea rax, [rcx + rdx]
    rax = t136;

    // 0x141d68555: mov rcx, r10
    rcx = v5003;

    // 0x141d68558: sub rcx, rax
    rcx = t137;

    // 0x141d68565: add rdx, rcx
    rdx = t138;

    // 0x141d68568: imul rdx, rsi
    rdx = v5451;

    // 0x141d68573: add rax, r12
    rax = t139;

    // 0x141d68576: add rax, rdx
    rax = t140;

    // 0x141d68583: sub rcx, rax
    rcx = t141;

    // 0x141d68586: mov r10, rcx
    r10 = v5492;

    // 0x141d68590: mov rax, r12
    rax = v4553;

    // 0x141d685ca: mov rdx, r8
    rdx = v5245;

    // 0x141d685cd: imul rdi, r8
    rdi = v5544;

    // 0x141d685e1: imul r8, r15
    r8 = v5585;

    // 0x141d685e5: mov r9, r15
    r9 = v5291;

    // 0x141d68615: imul rsi, rdx
    rsi = v5635;

    // 0x141d68639: imul rcx, r15
    rcx = v5674;

    // 0x141d6863d: mov rax, rbx
    rax = v5069;

    // 0x141d68646: mov rdx, rax
    rdx = v5696;

    // 0x141d6865c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3034;

    // 0x141d68664: add rsi, rax
    rsi = v5724;

    // 0x141d68673: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3416;

    // 0x141d68677: mov rsi, rdx
    rsi = v5759;

    // 0x141d68684: mov rax, qword ptr [rbp - 0xe8]
    rax = v4499;

    // 0x141d686e5: mov r13, r14
    r13 = v5909;

    // 0x141d686fb: add r13, rax
    r13 = v5933;

    // 0x141d68705: mov rsi, r15
    rsi = v5956;

    // 0x141d6870c: add rsi, r13
    rsi = v5948;

    // 0x141d68723: mov rdi, rsi
    rdi = v5969;

    // 0x141d68751: mov r10, rdi
    r10 = v5999;

    // 0x141d687c1: mov rax, qword ptr [rbp - 0x18]
    rax = v3416;

    // 0x141d687db: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5979;

    // 0x141d687e9: mov rax, qword ptr [rbp - 0x58]
    rax = v5864;

    // 0x141d687fb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5820;

    // 0x141d68855: mov rax, qword ptr [rbp - 0x28]
    rax = v6188;

    // 0x141d68873: mov r11, rax
    r11 = v6515;

    // 0x141d6887a: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4406;

    // 0x141d68881: mov rax, rdi
    rax = v6535;

    // 0x141d68884: shr rax, 0x29
    rax = t142;

    // 0x141d68888: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3416;

    // 0x141d68890: mov rcx, rsi
    rcx = v6546;

    // 0x141d6889b: add rcx, rax
    rcx = v6548;

    // 0x141d688a8: mov rdx, rsi
    rdx = v6546;

    // 0x141d688ab: mov r9, rsi
    r9 = v6546;

    // 0x141d688b1: and rax, rdi
    rax = t143;

    // 0x141d688b7: mov rsi, rcx
    rsi = v6565;

    // 0x141d688c2: add rcx, rax
    rcx = v6593;

    // 0x141d688c7: mov rdi, rcx
    rdi = v6614;

    // 0x141d688ca: mov r8, qword ptr [rbp - 0x110]
    r8 = v4432;

    // 0x141d688d4: add rdi, rdi
    rdi = v6634;

    // 0x141d688d7: lea rax, [rcx + r8]
    rax = v6632;

    // 0x141d688db: mov rdx, rax
    rdx = v6649;

    // 0x141d688de: sub rax, rdi
    rax = v6649;

    // 0x141d688e4: mov r10, rcx
    r10 = v6614;

    // 0x141d688ee: mov rsi, r8
    rsi = v6632;

    // 0x141d688f1: shr rsi, 0x21
    rsi = t144;

    // 0x141d688f5: mov rdi, rcx
    rdi = v6614;

    // 0x141d6890b: and rdx, rsi
    rdx = t145;

    // 0x141d6890e: shr r8, 0x22
    r8 = t146;

    // 0x141d68915: adc r10d, r8d
    r10 = t147;

    // 0x141d68918: and rax, rsi
    rax = t148;

    // 0x141d6891e: sbb r10d, ecx
    r10 = t147;

    // 0x141d68921: shl r10, 0x22
    r10 = t149;

    // 0x141d68925: or r10, rax
    r10 = t150;

    // 0x141d68928: sub r10, r11
    r10 = t151;

    // 0x141d6892f: imul r10, qword ptr [rbp - 0x10]
    r10 = v6786;

    // 0x141d6893d: mov r13, r9
    r13 = v6577;

    // 0x141d68940: mov rcx, r9
    rcx = v6577;

    // 0x141d68946: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4365;

    // 0x141d6894d: mov rbx, r8
    rbx = v6833;

    // 0x141d68961: mov rdx, rcx
    rdx = v6826;

    // 0x141d6896b: mov rax, rcx
    rax = v6826;

    // 0x141d68972: mov rcx, rax
    rcx = v6887;

    // 0x141d68979: mov rax, rdx
    rax = v6872;

    // 0x141d6898b: mov r10, r13
    r10 = v6865;

    // 0x141d68992: mov rdx, r10
    rdx = v6930;

    // 0x141d68999: add rdx, rcx
    rdx = v6891;

    // 0x141d6899c: mov rcx, rdx
    rcx = v6943;

    // 0x141d6899f: add rdx, rax
    rdx = v6921;

    // 0x141d689dc: mov rdi, r9
    rdi = v6981;

    // 0x141d68a52: mov r13, qword ptr [rbp - 0x18]
    r13 = v3416;

    // 0x141d68a56: mov rcx, r13
    rcx = v7225;

    // 0x141d68a60: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4365;

    // 0x141d68a72: mov r14, r9
    r14 = v6981;

    // 0x141d68a7d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6906;

    // 0x141d68a8a: mov rax, qword ptr [rbp - 0x50]
    rax = v6963;

    // 0x141d68b04: mov rcx, rsi
    rcx = v7459;

    // 0x141d68b0a: mov r14, qword ptr [rbp - 0x28]
    r14 = v6515;

    // 0x141d68b11: mov rax, rcx
    rax = v7510;

    // 0x141d68b14: mov r11, rcx
    r11 = v7510;

    // 0x141d68b17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6805;

    // 0x141d68b1b: sub rax, rcx
    rax = t152;

    // 0x141d68b1e: add rcx, r14
    rcx = t153;

    // 0x141d68b21: mov r15, qword ptr [rbp - 0x38]
    r15 = v3002;

    // 0x141d68b25: imul rax, r15
    rax = v7524;

    // 0x141d68b29: add rax, rcx
    rax = t154;

    // 0x141d68b36: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5738;

    // 0x141d68b4b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3398;

    // 0x141d68b52: imul rax, r9
    rax = t155;

    // 0x141d68b56: mov rcx, rax
    rcx = v7573;

    // 0x141d68b59: mov rax, qword ptr [rbp - 0x80]
    rax = v4378;

    // 0x141d68b5d: add rcx, rax
    rcx = t156;

    // 0x141d68b7b: mov r12, qword ptr [rbp - 0x108]
    r12 = v5067;

    // 0x141d68bb2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3034;

    // 0x141d68bba: mov rax, qword ptr [rdx + r8]
    rax = v5357;

    // 0x141d68bc6: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3098;

    // 0x141d68bd7: xor rdx, rdi
    rdx = t157;

    // 0x141d68bda: imul rdx, rdi
    rdx = t158;

    // 0x141d68bde: mov rcx, rdx
    rcx = v7700;

    // 0x141d68be1: shr rcx, 0x3c
    rcx = t159;

    // 0x141d68be5: mov rax, rdx
    rax = v7700;

    // 0x141d68be8: shr rax, 0x20
    rax = t160;

    // 0x141d68bec: shr rax, cl
    rax = t161;

    // 0x141d68bef: mov rcx, qword ptr [rsi + r8]
    rcx = v5357;

    // 0x141d68bf7: xor rax, rdx
    rax = t162;

    // 0x141d68bfa: imul rax, rdi
    rax = t163;

    // 0x141d68bfe: xor rax, qword ptr [rbp - 0x60]
    rax = t164;

    // 0x141d68c02: mov r8, rax
    r8 = v7753;

    // 0x141d68c09: mov rax, r14
    rax = v7508;

    // 0x141d68c0c: imul rax, r9
    rax = t165;

    // 0x141d68c1e: imul r14, rax
    r14 = t166;

    // 0x141d68c22: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6786;

    // 0x141d68c26: add rcx, r14
    rcx = t167;

    // 0x141d68c29: mov rax, qword ptr [rbp - 0x68]
    rax = v3714;

    // 0x141d68c2d: imul rcx, rax
    rcx = v7798;

    // 0x141d68c3f: mov rdx, r13
    rdx = v7225;

    // 0x141d68c46: sub r14, rcx
    r14 = t168;

    // 0x141d68c49: add rdi, r14
    rdi = v7831;

    // 0x141d68c50: add r11, r14
    r11 = t169;

    // 0x141d68c57: add r14, r13
    r14 = v7831;

    // 0x141d68c64: xor rdx, rdi
    rdx = v7885;

    // 0x141d68c6b: mov rcx, rdx
    rcx = v7894;

    // 0x141d68c72: mov r11, rdx
    r11 = v7894;

    // 0x141d68c94: add rcx, r8
    rcx = t170;

    // 0x141d68c97: imul rcx, r9
    rcx = t171;

    // 0x141d68ca5: sub rdi, rcx
    rdi = t172;

    // 0x141d68ca8: imul rdi, rax
    rdi = v7957;

    // 0x141d68cac: add rdi, rcx
    rdi = t173;

    // 0x141d68caf: mov rcx, r11
    rcx = v7934;

    // 0x141d68cb2: sub rcx, rdi
    rcx = t174;

    // 0x141d68cbf: add rdx, rcx
    rdx = t175;

    // 0x141d68cd2: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3748;

    // 0x141d68cd9: mov r15, rax
    r15 = v8008;

    // 0x141d68cdc: xor r15, r9
    r15 = t176;

    // 0x141d68cdf: imul r15, r9
    r15 = t177;

    // 0x141d68ce3: mov rcx, r15
    rcx = v8019;

    // 0x141d68ce6: shr rcx, 0x3c
    rcx = t178;

    // 0x141d68cea: mov rbx, r15
    rbx = v8019;

    // 0x141d68ced: shr rbx, 0x20
    rbx = t179;

    // 0x141d68cf1: shr rbx, cl
    rbx = t180;

    // 0x141d68cf4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4024;

    // 0x141d68cff: add rdx, rdi
    rdx = v7969;

    // 0x141d68d02: xor rbx, r15
    rbx = t181;

    // 0x141d68d05: imul rbx, r9
    rbx = t182;

    // 0x141d68d09: xor rbx, qword ptr [rbp - 0x1d8]
    rbx = t183;

    // 0x141d68d21: sub rdi, rdx
    rdi = t184;

    // 0x141d68d2c: imul rdi, rcx
    rdi = v8093;

    // 0x141d68d30: mov rcx, rbx
    rcx = v8073;

    // 0x141d68d33: sub rcx, rdx
    rcx = t185;

    // 0x141d68d36: sub rcx, rdi
    rcx = t186;

    // 0x141d68d43: add r9, rcx
    r9 = t187;

    // 0x141d68d46: mov cl, byte ptr [rbp - 0x98]
    rcx = t188;

    // 0x141d68d4c: and cl, byte ptr [rbp - 0xa0]
    rcx = t189;

    // 0x141d68d52: and cl, byte ptr [rbp - 1]
    rcx = t190;

    // 0x141d68d5b: movzx esi, cl
    rsi = t191;

    // 0x141d68d6b: mov r8, rax
    r8 = v8008;

    // 0x141d68d6e: xor r8, r12
    r8 = t192;

    // 0x141d68d71: imul r8, r12
    r8 = t193;

    // 0x141d68d75: mov rcx, r8
    rcx = v8193;

    // 0x141d68d78: shr rcx, 0x3c
    rcx = t194;

    // 0x141d68d7c: mov rax, r8
    rax = v8193;

    // 0x141d68d7f: shr rax, 0x20
    rax = t195;

    // 0x141d68d83: shr rax, cl
    rax = t196;

    // 0x141d68d86: xor rax, r8
    rax = t197;

    // 0x141d68d89: imul rax, r12
    rax = t198;

    // 0x141d68d8d: xor rax, qword ptr [rbp - 0x1c8]
    rax = t199;

    // 0x141d68d94: mov r12, rax
    r12 = v8233;

    // 0x141d68d9e: imul r9, qword ptr [rbp - 0x78]
    r9 = t200;

    // 0x141d68da3: lea rcx, [rdi + r9]
    rcx = t201;

    // 0x141d68da7: add rcx, rdx
    rcx = t202;

    // 0x141d68daa: sub r12, rdx
    r12 = t203;

    // 0x141d68dad: sub r12, rdi
    r12 = t204;

    // 0x141d68db0: sub r12, r9
    r12 = t205;

    // 0x141d68dbd: sub rdx, rcx
    rdx = t206;

    // 0x141d68dcc: sub r12, rdx
    r12 = v8283;

    // 0x141d68dd9: add rdi, r12
    rdi = t207;

    // 0x141d68ddc: add rcx, qword ptr [rbp - 0x138]
    rcx = t208;

    // 0x141d68de3: add rcx, rdx
    rcx = v8336;

    // 0x141d68df0: add r10, rcx
    r10 = t209;

    // 0x141d68dfb: add r10, rdi
    r10 = v8354;

    // 0x141d68e0f: imul rcx, qword ptr [rbp - 0x170]
    rcx = t210;

    // 0x141d68e21: mov rax, qword ptr [rbp - 0x48]
    rax = v7672;

    // 0x141d68e25: imul rdx, rax
    rdx = t211;

    // 0x141d68e29: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4830;

    // 0x141d68e30: add rax, rdi
    rax = t212;

    // 0x141d68e33: add rdx, rdi
    rdx = t213;

    // 0x141d68e36: mov r9, qword ptr [rbp - 0x168]
    r9 = v4849;

    // 0x141d68e3d: mov rdi, r9
    rdi = v8428;

    // 0x141d68e40: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4024;

    // 0x141d68e4b: mov r15, qword ptr [rbp - 0x178]
    r15 = v4778;

    // 0x141d68e52: mov r12, qword ptr [rbp - 0x70]
    r12 = v4815;

    // 0x141d68e56: sub r15, r12
    r15 = t214;

    // 0x141d68e59: sub r15, rdi
    r15 = v8442;

    // 0x141d68e5c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8101;

    // 0x141d68e60: imul r15, rbx
    r15 = v8450;

    // 0x141d68e64: sub rax, rdi
    rax = v8412;

    // 0x141d68e67: sub rdx, rdi
    rdx = v8420;

    // 0x141d68e6a: add rdi, r15
    rdi = v8460;

    // 0x141d68e6d: sub rax, r15
    rax = t215;

    // 0x141d68e70: sub rdx, r15
    rdx = t216;

    // 0x141d68e73: add rcx, qword ptr [rbp - 0x150]
    rcx = t217;

    // 0x141d68e7a: add rcx, r12
    rcx = t218;

    // 0x141d68e7d: sub r9, rdi
    r9 = t219;

    // 0x141d68e80: add rcx, rdi
    rcx = t220;

    // 0x141d68e83: mov r15, qword ptr [rbp - 0x78]
    r15 = v4694;

    // 0x141d68e87: imul r9, r15
    r9 = t221;

    // 0x141d68e8b: sub rax, r9
    rax = t222;

    // 0x141d68e8e: sub rdx, r9
    rdx = t223;

    // 0x141d68e91: add rcx, r9
    rcx = t224;

    // 0x141d68e98: sub rdx, rax
    rdx = v8550;

    // 0x141d68e9b: add rcx, rax
    rcx = v8558;

    // 0x141d68ea2: add rcx, rdx
    rcx = v8578;

    // 0x141d68ea5: mov r13, qword ptr [rbp - 0x120]
    r13 = v2673;

    // 0x141d68eb4: mov eax, dword ptr [rbp - 0x140]
    rax = t225;

    // 0x141d68eba: mov rcx, r8
    rcx = v8432;

    // 0x141d68ebd: mov r10, r8
    r10 = v8432;

    // 0x141d68ec0: mov r9, qword ptr [rbp - 0x130]
    r9 = t226;

    // 0x141d68ecb: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4905;

    // 0x141d68ed2: add rax, rdi
    rax = t227;

    // 0x141d68ed5: sub rax, rcx
    rax = v8637;

    // 0x141d68ed8: sub r9, rcx
    r9 = v8629;

    // 0x141d68ee5: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4393;

    // 0x141d68ef0: add rdx, rdi
    rdx = v8635;

    // 0x141d68ef3: add rdi, rsi
    rdi = v8635;

    // 0x141d68ef6: sub rdi, rcx
    rdi = v8677;

    // 0x141d68ef9: sub rdx, rcx
    rdx = v8669;

    // 0x141d68efc: mov r12, qword ptr [rbp - 0x190]
    r12 = v4878;

    // 0x141d68f0a: add r12, rcx
    r12 = v8703;

    // 0x141d68f0d: imul rax, rbx
    rax = v8645;

    // 0x141d68f11: mov rcx, r9
    rcx = v8653;

    // 0x141d68f14: sub rcx, rax
    rcx = t228;

    // 0x141d68f17: sub rdi, rax
    rdi = t229;

    // 0x141d68f1a: sub rdx, rax
    rdx = t230;

    // 0x141d68f1d: add r12, rax
    r12 = t231;

    // 0x141d68f20: imul rcx, r15
    rcx = t232;

    // 0x141d68f24: mov rbx, r15
    rbx = v8536;

    // 0x141d68f27: sub rdi, rcx
    rdi = t233;

    // 0x141d68f2a: sub rdx, rcx
    rdx = t234;

    // 0x141d68f2d: add r12, rcx
    r12 = t235;

    // 0x141d68f30: mov r8, qword ptr [rbp - 0x40]
    r8 = v8301;

    // 0x141d68f38: sub rdx, rdi
    rdx = v8771;

    // 0x141d68f3b: add r12, rdi
    r12 = v8779;

    // 0x141d68f3e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8175;

    // 0x141d68f46: add r12, rdx
    r12 = v8801;

    // 0x141d68f4d: mov rax, rsi
    rax = v8663;

    // 0x141d68f50: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4365;

    // 0x141d68f5a: mov r12, rdi
    r12 = v8809;

    // 0x141d68f5d: or r12, r8
    r12 = v8787;

    // 0x141d68f64: add rax, rcx
    rax = v8836;

    // 0x141d68f6b: mov rax, qword ptr [rbp - 0xa8]
    rax = t236;

    // 0x141d68f7c: add rax, rcx
    rax = t237;

    // 0x141d68f90: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5067;

    // 0x141d68fa9: or rdx, qword ptr [rbp - 0x1f0]
    rdx = v2835;

    // 0x141d68fb0: sub r11, qword ptr [rbp - 0x80]
    r11 = t238;

    // 0x141d68fbe: add r13, r11
    r13 = t239;

    // 0x141d68fcb: imul r9, qword ptr [rbp - 0xd8]
    r9 = t240;

    // 0x141d68fdd: add rcx, r9
    rcx = t241;

    // 0x141d68fe0: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8964;

    // 0x141d68fe5: mov r8, rcx
    r8 = v8972;

    // 0x141d68fec: mov r15, qword ptr [rbp - 0x28]
    r15 = v6515;

    // 0x141d68ff0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7839;

    // 0x141d68ff4: sub rdi, r15
    rdi = t242;

    // 0x141d68ff7: mov rcx, r10
    rcx = v8627;

    // 0x141d69002: mov r11, qword ptr [rbp - 0x18]
    r11 = v8101;

    // 0x141d69006: or rdx, r11
    rdx = v9018;

    // 0x141d69009: or rdx, rbx
    rdx = t243;

    // 0x141d6900c: mov r10, rbx
    r10 = v8761;

    // 0x141d6900f: or rdx, r12
    rdx = v9027;

    // 0x141d69012: or rdx, rcx
    rdx = v9036;

    // 0x141d69015: mov rbx, qword ptr [rbp - 0xe0]
    rbx = t244;

    // 0x141d69024: sub r9, r8
    r9 = t245;

    // 0x141d69031: add rdi, r9
    rdi = t246;

    // 0x141d6903c: mov r8, rcx
    r8 = v9001;

    // 0x141d69043: sub rsi, r8
    rsi = v8912;

    // 0x141d69053: mov rsi, r10
    rsi = v9034;

    // 0x141d69056: or rsi, r11
    rsi = t247;

    // 0x141d69059: mov rax, qword ptr [rbp - 0x10]
    rax = v7858;

    // 0x141d6905d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9003;

    // 0x141d69061: sub rax, rdi
    rax = v9126;

    // 0x141d69064: imul rax, rsi
    rax = t248;

    // 0x141d6906c: imul rcx, r11
    rcx = v9109;

    // 0x141d69070: sub r14, r15
    r14 = t249;

    // 0x141d69073: sub r14, rdi
    r14 = v9157;

    // 0x141d69076: sub r14, rax
    r14 = t250;

    // 0x141d6907d: or r12, r10
    r12 = v9034;

    // 0x141d69080: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8882;

    // 0x141d69087: sub rsi, r8
    rsi = v9192;

    // 0x141d6908a: sub rsi, rcx
    rsi = t251;

    // 0x141d6908d: imul rsi, r12
    rsi = t252;

    // 0x141d69091: mov r11, qword ptr [rbp - 0x90]
    r11 = v5173;

    // 0x141d6909f: add r11, r8
    r11 = v9216;

    // 0x141d690a5: add r11, rsi
    r11 = v9210;

    // 0x141d690a8: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141d690c1: imul rax, qword ptr [rbp - 0x50]
    rax = t253;

    // 0x141d690c6: add rax, r15
    rax = t254;

    // 0x141d690c9: add rax, qword ptr [rbp - 0x20]
    rax = t255;

    // 0x141d690cd: add rax, rdi
    rax = v9275;

    // 0x141d690d0: add rax, qword ptr [rbp - 0x10]
    rax = t256;

    // 0x141d690d4: add r14, rax
    r14 = v9291;

    // 0x141d690e9: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v4419;

    // 0x141d690f4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8175;

    // 0x141d690fc: add rax, rcx
    rax = v9320;

    // 0x141d69107: mov rax, qword ptr [rbp - 0x110]
    rax = v4432;

    // 0x141d6910e: mov r11, qword ptr [rbp - 0x128]
    r11 = v2805;

    // 0x141d69115: sub rax, r11
    rax = t257;

    // 0x141d69118: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4996;

    // 0x141d6911f: sub rax, rsi
    rax = t258;

    // 0x141d69122: mov rcx, rax
    rcx = v9365;

    // 0x141d6912f: add rax, rcx
    rax = t259;

    // 0x141d69132: imul rdx, rax
    rdx = t260;

    // 0x141d69146: add rax, rdx
    rax = t261;

    // 0x141d69151: mov rax, qword ptr [rbp - 0x88]
    rax = v5018;

    // 0x141d69158: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v4445;

    // 0x141d69162: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5039;

    // 0x141d6916d: add rdx, rsi
    rdx = v9437;

    // 0x141d69170: add rdx, qword ptr [rbp - 0xe8]
    rdx = v5786;

    // 0x141d69187: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4406;

    // 0x141d6918e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5492;

    // 0x141d69195: add rdx, rsi
    rdx = t262;

    // 0x141d691a2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7729;

    // 0x141d691a6: imul rax, rcx
    rax = t263;

    // 0x141d691aa: add rcx, rsi
    rcx = t264;

    // 0x141d691ad: add rax, rsi
    rax = t265;

    // 0x141d691b0: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5380;

    // 0x141d691ba: add r10, qword ptr [rbp - 0x1a8]
    r10 = t266;

    // 0x141d691c1: add r10, qword ptr [rbp - 0x198]
    r10 = t267;

    // 0x141d691c8: sub rdx, rbx
    rdx = v9483;

    // 0x141d691cb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = t244;

    // 0x141d691d2: sub rsi, rbx
    rsi = v9549;

    // 0x141d691d5: sub rcx, rbx
    rcx = v9499;

    // 0x141d691d8: sub rax, rbx
    rax = v9507;

    // 0x141d691db: add r10, rbx
    r10 = v9533;

    // 0x141d691de: mov r11, qword ptr [rbp - 0x18]
    r11 = v8101;

    // 0x141d691e2: imul rdx, r11
    rdx = v9541;

    // 0x141d691e6: sub rsi, rdx
    rsi = t268;

    // 0x141d691e9: sub rcx, rdx
    rcx = t269;

    // 0x141d691ec: sub rax, rdx
    rax = t270;

    // 0x141d691ef: add r10, rdx
    r10 = t271;

    // 0x141d691f2: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4694;

    // 0x141d691f6: imul rsi, rdx
    rsi = t272;

    // 0x141d691fa: sub rcx, rsi
    rcx = t273;

    // 0x141d691fd: sub rax, rsi
    rax = t274;

    // 0x141d69200: add r10, rsi
    r10 = t275;

    // 0x141d69203: mov r8, qword ptr [rbp - 0x40]
    r8 = v8301;

    // 0x141d6920b: sub rax, rcx
    rax = v9635;

    // 0x141d6920e: add r10, rcx
    r10 = v9643;

    // 0x141d6921b: add rcx, r10
    rcx = t276;

    // 0x141d69222: add rcx, rax
    rcx = v9675;

    // 0x141d6922d: add r13, qword ptr [rbp - 0x80]
    r13 = v7753;

    // 0x141d69231: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8073;

    // 0x141d69238: sub rcx, r13
    rcx = t277;

    // 0x141d69245: add rax, rcx
    rax = t278;

    // 0x141d69248: imul rax, rdx
    rax = t279;

    // 0x141d6924c: mov rsi, rdx
    rsi = v9621;

    // 0x141d6924f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8233;

    // 0x141d69256: sub rdx, r13
    rdx = t280;

    // 0x141d69259: lea rcx, [rax + r13]
    rcx = t281;

    // 0x141d6925d: sub rdx, rax
    rdx = t282;

    // 0x141d6926a: sub rax, rcx
    rax = t283;

    // 0x141d69271: sub rdx, rax
    rdx = v9752;

    // 0x141d69274: mov r10, rdx
    r10 = v9774;

    // 0x141d69281: add rdx, r10
    rdx = t284;

    // 0x141d69284: add rcx, qword ptr [rbp - 0x138]
    rcx = t285;

    // 0x141d6928b: add rcx, rax
    rcx = v9794;

    // 0x141d69298: add rax, rcx
    rax = t286;

    // 0x141d6929f: add rax, rdx
    rax = v9812;

    // 0x141d692aa: mov r10, qword ptr [rbp - 0x68]
    r10 = v9078;

    // 0x141d692ae: sub r9, r10
    r9 = v9060;

    // 0x141d692bb: add rax, r9
    rax = t287;

    // 0x141d692be: imul rax, r11
    rax = v9855;

    // 0x141d692c2: sub r9, rax
    r9 = t288;

    // 0x141d692cf: add rcx, r9
    rcx = t289;

    // 0x141d692d2: imul rcx, rsi
    rcx = t290;

    // 0x141d692d6: sub r9, rcx
    r9 = t291;

    // 0x141d692e3: add rdx, r9
    rdx = t292;

    // 0x141d692ea: sub r9, rdx
    r9 = v9889;

    // 0x141d692f7: add rsi, r9
    rsi = t293;

    // 0x141d692fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7581;

    // 0x141d69305: add rdi, qword ptr [rbp - 0x70]
    rdi = t294;

    // 0x141d69309: add rdi, r10
    rdi = v9935;

    // 0x141d6930c: add rdi, rax
    rdi = t295;

    // 0x141d6930f: add rdi, rcx
    rdi = t296;

    // 0x141d69312: add rdi, rdx
    rdi = v9959;

    // 0x141d69315: add rdi, rsi
    rdi = v9967;

    // 0x141d69322: add rax, rdi
    rax = t297;

    // 0x141d69325: add rax, qword ptr [rbp - 0xa0]
    rax = t298;

    // 0x141d69333: pop rbp
    rbp = v2057;

    // 0x140458e6a: mov rsp, r12
    rsp = v9248;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8590;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8815;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8859;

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
    r9 = v9240;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9299;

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
    r10 = v9332;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9407;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9687;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140458e7a: call qword ptr [rsp + 8]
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

    // 0x1403b7f96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427807e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427807f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d67c57: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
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
    *(bytes<0>*)<sym> = 0x6395d438a054af43;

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
    *(bytes<0>*)<sym> = 0x6395d438a054af44;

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
    *(uint32_t*)0x7fff001fee08 = 0xf0f18aa;

    // 0x141d67d06: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2967;

    // 0x141d67d19: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x43c10c08f2035692;

    // 0x141d67d1f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3002;

    // 0x141d67d2f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd073794cf30f434a;

    // 0x141d67d3c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3034;

    // 0x141d67db3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3176;

    // 0x141d67dc0: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t383;
    *(uint8_t*)0x7fff001fecf6 = t384;
    *(uint8_t*)0x7fff001fecf5 = t385;
    *(uint8_t*)0x7fff001fecf4 = t386;
    *(uint8_t*)0x7fff001fecf3 = t387;
    *(uint8_t*)0x7fff001fecf2 = t388;
    *(uint8_t*)0x7fff001fecf1 = t389;
    *(uint64_t*)0x7fff001fecf0 = v3098;

    // 0x141d67df3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t390;
    *(uint8_t*)0x7fff001fedd6 = t391;
    *(uint8_t*)0x7fff001fedd5 = t392;
    *(uint8_t*)0x7fff001fedd4 = t393;
    *(uint8_t*)0x7fff001fedd3 = t394;
    *(uint8_t*)0x7fff001fedd2 = t395;
    *(uint8_t*)0x7fff001fedd1 = t396;
    *(uint64_t*)0x7fff001fedd0 = v3138;

    // 0x141d67e4e: cmp r11, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x141d67e54: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3380;

    // 0x141d67e63: and eax, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x141d67e65: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t403;
    *(uint8_t*)0x7fff001fed5a = t404;
    *(uint8_t*)0x7fff001fed59 = t405;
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
    *(uint8_t*)0x7fff001fec5f = t406;
    *(uint8_t*)0x7fff001fec5e = t407;
    *(uint8_t*)0x7fff001fec5d = t408;
    *(uint8_t*)0x7fff001fec5c = t409;
    *(uint8_t*)0x7fff001fec5b = t410;
    *(uint8_t*)0x7fff001fec5a = t411;
    *(uint8_t*)0x7fff001fec59 = t412;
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
    *(bytes<0>*)<sym> = t413;

    // 0x141d680fe: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = t414;
    *(uint8_t*)0x7fff001fec76 = t415;
    *(uint8_t*)0x7fff001fec75 = t416;
    *(uint8_t*)0x7fff001fec74 = t417;
    *(uint8_t*)0x7fff001fec73 = t418;
    *(uint8_t*)0x7fff001fec72 = t419;
    *(uint8_t*)0x7fff001fec71 = t420;
    *(uint64_t*)0x7fff001fec70 = v3748;

    // 0x141d68127: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t421;
    *(uint8_t*)0x7fff001fec6e = t422;
    *(uint8_t*)0x7fff001fec6d = t423;
    *(uint8_t*)0x7fff001fec6c = t424;
    *(uint8_t*)0x7fff001fec6b = t425;
    *(uint8_t*)0x7fff001fec6a = t426;
    *(uint8_t*)0x7fff001fec69 = t427;
    *(uint64_t*)0x7fff001fec68 = v4156;

    // 0x141d6813b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x141d6817b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t429;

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
    *(uint8_t*)0x7fff001fed1f = t430;
    *(uint8_t*)0x7fff001fed1e = t431;
    *(uint8_t*)0x7fff001fed1d = t432;
    *(uint8_t*)0x7fff001fed1c = t433;
    *(uint8_t*)0x7fff001fed1b = t434;
    *(uint8_t*)0x7fff001fed1a = t435;
    *(uint8_t*)0x7fff001fed19 = t436;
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
    *(uint8_t*)0x7fff001fed27 = t437;
    *(uint8_t*)0x7fff001fed26 = t438;
    *(uint8_t*)0x7fff001fed25 = t439;
    *(uint8_t*)0x7fff001fed24 = t440;
    *(uint8_t*)0x7fff001fed23 = t441;
    *(uint8_t*)0x7fff001fed22 = t442;
    *(uint8_t*)0x7fff001fed21 = t443;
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
    *(uint8_t*)0x7fff001fedc7 = t444;
    *(uint8_t*)0x7fff001fedc6 = t445;
    *(uint8_t*)0x7fff001fedc5 = t446;
    *(uint8_t*)0x7fff001fedc4 = t447;
    *(uint8_t*)0x7fff001fedc3 = t448;
    *(uint8_t*)0x7fff001fedc2 = t449;
    *(uint8_t*)0x7fff001fedc1 = t450;
    *(uint64_t*)0x7fff001fedc0 = v4458;

    // 0x141d681fb: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t451;
    *(uint8_t*)0x7fff001fed06 = t452;
    *(uint8_t*)0x7fff001fed05 = t453;
    *(uint8_t*)0x7fff001fed04 = t454;
    *(uint8_t*)0x7fff001fed03 = t455;
    *(uint8_t*)0x7fff001fed02 = t456;
    *(uint8_t*)0x7fff001fed01 = t457;
    *(uint64_t*)0x7fff001fed00 = v4473;

    // 0x141d68209: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t458;
    *(uint8_t*)0x7fff001fed8e = t459;
    *(uint8_t*)0x7fff001fed8d = t460;
    *(uint8_t*)0x7fff001fed8c = t461;
    *(uint8_t*)0x7fff001fed8b = t462;
    *(uint8_t*)0x7fff001fed8a = t463;
    *(uint8_t*)0x7fff001fed89 = t464;
    *(uint64_t*)0x7fff001fed88 = v4486;

    // 0x141d68217: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4499;

    // 0x141d68225: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v4512;

    // 0x141d68240: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t472;
    *(uint8_t*)0x7fff001fee2f = t472;

    // 0x141d682ca: movzx ebx, cl
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x141d682d6: and ecx, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x141d682d9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t476;
    *(uint8_t*)0x7fff001fedbe = t477;
    *(uint8_t*)0x7fff001fedbd = t478;
    *(uint8_t*)0x7fff001fedbc = t479;
    *(uint8_t*)0x7fff001fedbb = t480;
    *(uint8_t*)0x7fff001fedba = t481;
    *(uint8_t*)0x7fff001fedb9 = t482;
    *(uint64_t*)0x7fff001fedb8 = v4694;

    // 0x141d682e3: or ecx, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x141d68317: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t484;
    *(uint8_t*)0x7fff001fecc6 = t485;
    *(uint8_t*)0x7fff001fecc5 = t486;
    *(uint8_t*)0x7fff001fecc4 = t487;
    *(uint8_t*)0x7fff001fecc3 = t488;
    *(uint8_t*)0x7fff001fecc2 = t489;
    *(uint8_t*)0x7fff001fecc1 = t490;
    *(uint64_t*)0x7fff001fecc0 = v4761;

    // 0x141d6832c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t491;
    *(uint8_t*)0x7fff001fecbe = t492;
    *(uint8_t*)0x7fff001fecbd = t493;
    *(uint8_t*)0x7fff001fecbc = t494;
    *(uint8_t*)0x7fff001fecbb = t495;
    *(uint8_t*)0x7fff001fecba = t496;
    *(uint8_t*)0x7fff001fecb9 = t497;
    *(uint64_t*)0x7fff001fecb8 = v4778;

    // 0x141d68348: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t498;
    *(uint8_t*)0x7fff001fedc6 = t499;
    *(uint8_t*)0x7fff001fedc5 = t500;
    *(uint8_t*)0x7fff001fedc4 = t501;
    *(uint8_t*)0x7fff001fedc3 = t502;
    *(uint8_t*)0x7fff001fedc2 = t503;
    *(uint8_t*)0x7fff001fedc1 = t504;
    *(uint64_t*)0x7fff001fedc0 = v4815;

    // 0x141d6834f: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t505;
    *(uint8_t*)0x7fff001fecd6 = t506;
    *(uint8_t*)0x7fff001fecd5 = t507;
    *(uint8_t*)0x7fff001fecd4 = t508;
    *(uint8_t*)0x7fff001fecd3 = t509;
    *(uint8_t*)0x7fff001fecd2 = t510;
    *(uint8_t*)0x7fff001fecd1 = t511;
    *(uint64_t*)0x7fff001fecd0 = v4830;

    // 0x141d68359: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t512;
    *(uint8_t*)0x7fff001fecce = t513;
    *(uint8_t*)0x7fff001feccd = t514;
    *(uint8_t*)0x7fff001feccc = t515;
    *(uint8_t*)0x7fff001feccb = t516;
    *(uint8_t*)0x7fff001fecca = t517;
    *(uint8_t*)0x7fff001fecc9 = t518;
    *(uint64_t*)0x7fff001fecc8 = v4849;

    // 0x141d6836a: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xea;
    *(uint8_t*)0x7fff001feca6 = 0x58;
    *(uint8_t*)0x7fff001feca5 = 0x6;
    *(uint8_t*)0x7fff001feca4 = 0xe8;
    *(uint8_t*)0x7fff001feca3 = 0x61;
    *(uint8_t*)0x7fff001feca2 = 0x48;
    *(uint8_t*)0x7fff001feca1 = 0xad;
    *(uint64_t*)0x7fff001feca0 = v4878;

    // 0x141d68384: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x92;
    *(uint8_t*)0x7fff001fecae = 0x2f;
    *(uint8_t*)0x7fff001fecad = 0x62;
    *(uint8_t*)0x7fff001fecac = 0x5f;
    *(uint8_t*)0x7fff001fecab = 0x8d;
    *(uint8_t*)0x7fff001fecaa = 0xa8;
    *(uint8_t*)0x7fff001feca9 = 0x49;
    *(uint64_t*)0x7fff001feca8 = v4905;

    // 0x141d6838b: add qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t519;
    *(uint8_t*)0x7fff001fed06 = t520;
    *(uint8_t*)0x7fff001fed05 = t521;
    *(uint8_t*)0x7fff001fed04 = t522;
    *(uint8_t*)0x7fff001fed03 = t523;
    *(uint8_t*)0x7fff001fed02 = t524;
    *(uint8_t*)0x7fff001fed01 = t525;
    *(uint64_t*)0x7fff001fed00 = t226;

    // 0x141d68396: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = 0x16;
    *(uint8_t*)0x7fff001fec7e = 0x97;
    *(uint8_t*)0x7fff001fec7d = 0x4b;
    *(uint8_t*)0x7fff001fec7c = 0x69;
    *(uint8_t*)0x7fff001fec7b = 0x60;
    *(uint8_t*)0x7fff001fec7a = 0xd8;
    *(uint8_t*)0x7fff001fec79 = 0x2d;
    *(uint64_t*)0x7fff001fec78 = v4941;

    // 0x141d683a3: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xca;
    *(uint8_t*)0x7fff001fec86 = 0x26;
    *(uint8_t*)0x7fff001fec85 = 0xa5;
    *(uint8_t*)0x7fff001fec84 = 0xb7;
    *(uint8_t*)0x7fff001fec83 = 0xb8;
    *(uint8_t*)0x7fff001fec82 = 0x2d;
    *(uint8_t*)0x7fff001fec81 = 0x2a;
    *(uint64_t*)0x7fff001fec80 = v4958;

    // 0x141d683aa: add qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t526;
    *(uint8_t*)0x7fff001fed8e = t527;
    *(uint8_t*)0x7fff001fed8d = t528;
    *(uint8_t*)0x7fff001fed8c = t529;
    *(uint8_t*)0x7fff001fed8b = t530;
    *(uint8_t*)0x7fff001fed8a = t531;
    *(uint8_t*)0x7fff001fed89 = t532;
    *(uint64_t*)0x7fff001fed88 = t236;

    // 0x141d683c1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xec;
    *(uint8_t*)0x7fff001fecb6 = 0x2d;
    *(uint8_t*)0x7fff001fecb5 = 0x32;
    *(uint8_t*)0x7fff001fecb4 = 0xac;
    *(uint8_t*)0x7fff001fecb3 = 0x3d;
    *(uint8_t*)0x7fff001fecb2 = 0x2f;
    *(uint8_t*)0x7fff001fecb1 = 0x35;
    *(uint64_t*)0x7fff001fecb0 = v4996;

    // 0x141d683d5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t533;
    *(uint8_t*)0x7fff001fedae = t534;
    *(uint8_t*)0x7fff001fedad = t535;
    *(uint8_t*)0x7fff001fedac = t536;
    *(uint8_t*)0x7fff001fedab = t537;
    *(uint8_t*)0x7fff001fedaa = t538;
    *(uint8_t*)0x7fff001feda9 = t539;
    *(uint64_t*)0x7fff001feda8 = v5018;

    // 0x141d683e9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t540;
    *(uint8_t*)0x7fff001fed76 = t541;
    *(uint8_t*)0x7fff001fed75 = t542;
    *(uint8_t*)0x7fff001fed74 = t543;
    *(uint8_t*)0x7fff001fed73 = t544;
    *(uint8_t*)0x7fff001fed72 = t545;
    *(uint8_t*)0x7fff001fed71 = t546;
    *(uint64_t*)0x7fff001fed70 = v5039;

    // 0x141d6842e: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fed38 = 0xf0f18aa;

    // 0x141d68468: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x83;
    *(uint8_t*)0x7fff001feda6 = 0x78;
    *(uint8_t*)0x7fff001feda5 = 0x96;
    *(uint8_t*)0x7fff001feda4 = 0xb8;
    *(uint8_t*)0x7fff001feda3 = 0x11;
    *(uint8_t*)0x7fff001feda2 = 0xf;
    *(uint8_t*)0x7fff001feda1 = 0x8;
    *(uint64_t*)0x7fff001feda0 = v5173;

    // 0x141d68479: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed38 = v5173;

    // 0x141d684e5: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t547;
    *(uint8_t*)0x7fff001fece6 = t548;
    *(uint8_t*)0x7fff001fece5 = t549;
    *(uint8_t*)0x7fff001fece4 = t550;
    *(uint8_t*)0x7fff001fece3 = t551;
    *(uint8_t*)0x7fff001fece2 = t552;
    *(uint8_t*)0x7fff001fece1 = t553;
    *(uint64_t*)0x7fff001fece0 = v4391;

    // 0x141d68510: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fed3f = t554;
    *(uint8_t*)0x7fff001fed3e = t555;
    *(uint8_t*)0x7fff001fed3d = t556;
    *(uint8_t*)0x7fff001fed3c = t557;
    *(uint8_t*)0x7fff001fed3b = t558;
    *(uint8_t*)0x7fff001fed3a = t559;
    *(uint8_t*)0x7fff001fed39 = t560;
    *(uint64_t*)0x7fff001fed38 = v5357;

    // 0x141d68521: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x93;
    *(uint8_t*)0x7fff001fec96 = 0xbc;
    *(uint8_t*)0x7fff001fec95 = 0xc3;
    *(uint8_t*)0x7fff001fec94 = 0x43;
    *(uint8_t*)0x7fff001fec93 = 0x4f;
    *(uint8_t*)0x7fff001fec92 = 0xc2;
    *(uint8_t*)0x7fff001fec91 = 0x58;
    *(uint64_t*)0x7fff001fec90 = v5380;

    // 0x141d6854a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t561;
    *(uint8_t*)0x7fff001fec8e = t562;
    *(uint8_t*)0x7fff001fec8d = t563;
    *(uint8_t*)0x7fff001fec8c = t564;
    *(uint8_t*)0x7fff001fec8b = t565;
    *(uint8_t*)0x7fff001fec8a = t566;
    *(uint8_t*)0x7fff001fec89 = t567;
    *(uint64_t*)0x7fff001fec88 = v5422;

    // 0x141d6856c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t568;
    *(uint8_t*)0x7fff001fec9e = t569;
    *(uint8_t*)0x7fff001fec9d = t570;
    *(uint8_t*)0x7fff001fec9c = t571;
    *(uint8_t*)0x7fff001fec9b = t572;
    *(uint8_t*)0x7fff001fec9a = t573;
    *(uint8_t*)0x7fff001fec99 = t574;
    *(uint64_t*)0x7fff001fec98 = v5459;

    // 0x141d68589: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t575;
    *(uint8_t*)0x7fff001fecde = t576;
    *(uint8_t*)0x7fff001fecdd = t577;
    *(uint8_t*)0x7fff001fecdc = t578;
    *(uint8_t*)0x7fff001fecdb = t579;
    *(uint8_t*)0x7fff001fecda = t580;
    *(uint8_t*)0x7fff001fecd9 = t581;
    *(uint64_t*)0x7fff001fecd8 = v5492;

    // 0x141d68667: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5738;

    // 0x141d68693: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5786;

    // 0x141d6869a: add qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t582;
    *(uint8_t*)0x7fff001fed56 = t583;
    *(uint8_t*)0x7fff001fed55 = t584;
    *(uint8_t*)0x7fff001fed54 = t585;
    *(uint8_t*)0x7fff001fed53 = t586;
    *(uint8_t*)0x7fff001fed52 = t587;
    *(uint8_t*)0x7fff001fed51 = t588;
    *(uint64_t*)0x7fff001fed50 = t244;

    // 0x141d686ab: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x141d686b6: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x98;
    *(uint8_t*)0x7fff001fed2e = 0x57;
    *(uint8_t*)0x7fff001fed2d = 0xfd;
    *(uint8_t*)0x7fff001fed2c = 0xed;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0x37;
    *(uint8_t*)0x7fff001fed29 = 0x9;
    *(uint64_t*)0x7fff001fed28 = v5067;

    // 0x141d686c5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5864;

    // 0x141d686ec: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5763;

    // 0x141d686f7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5933;

    // 0x141d6871c: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5979;

    // 0x141d68764: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6876d: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d687a7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6188;

    // 0x141d687e2: cmp qword ptr [rbp - 0x50], rdx
    *(bytes<0>*)<sym> = v5933;

    // 0x141d687f5: cmp rdi, rdx
    *(bytes<0>*)<sym> = v5999;

    // 0x141d687ff: mov dword ptr [r8 + rdx], eax
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint32_t*)0x7fff001ff0cc = 0x0;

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
    *(uint64_t*)0x7fff001fee08 = v6515;

    // 0x141d68912: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6718;

    // 0x141d68915: adc r10d, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x141d6891b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6892b: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t590;
    *(uint8_t*)0x7fff001fee16 = t591;
    *(uint8_t*)0x7fff001fee15 = t592;
    *(uint8_t*)0x7fff001fee14 = t593;
    *(uint8_t*)0x7fff001fee13 = t594;
    *(uint8_t*)0x7fff001fee12 = t595;
    *(uint8_t*)0x7fff001fee11 = t596;
    *(uint64_t*)0x7fff001fee10 = v6786;

    // 0x141d68934: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint8_t*)0x7fff001fee23 = t601;
    *(uint8_t*)0x7fff001fee22 = t602;
    *(uint8_t*)0x7fff001fee21 = t603;
    *(uint64_t*)0x7fff001fee20 = v6805;

    // 0x141d68964: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6826;

    // 0x141d68975: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6887;

    // 0x141d68980: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6906;

    // 0x141d689af: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6963;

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
    *(bytes<0>*)<sym> = v6887;

    // 0x141d68a99: cmp rax, r9
    *(bytes<0>*)<sym> = v7285;

    // 0x141d68ac8: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68ada: cmp dword ptr [rbp - 0x2c], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d68b3d: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = t604;
    *(uint8_t*)0x7fff001ff00e = t605;
    *(uint8_t*)0x7fff001ff00d = t606;
    *(uint8_t*)0x7fff001ff00c = t607;
    *(uint8_t*)0x7fff001ff00b = t608;
    *(uint8_t*)0x7fff001ff00a = t609;
    *(uint8_t*)0x7fff001ff009 = t610;
    *(uint64_t*)0x7fff001ff008 = v7546;

    // 0x141d68b60: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t611;
    *(uint8_t*)0x7fff001fed7e = t612;
    *(uint8_t*)0x7fff001fed7d = t613;
    *(uint8_t*)0x7fff001fed7c = t614;
    *(uint8_t*)0x7fff001fed7b = t615;
    *(uint8_t*)0x7fff001fed7a = t616;
    *(uint8_t*)0x7fff001fed79 = t617;
    *(uint64_t*)0x7fff001fed78 = v7581;

    // 0x141d68bbe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t618;
    *(uint8_t*)0x7fff001fedee = t619;
    *(uint8_t*)0x7fff001feded = t620;
    *(uint8_t*)0x7fff001fedec = t621;
    *(uint8_t*)0x7fff001fedeb = t622;
    *(uint8_t*)0x7fff001fedea = t623;
    *(uint8_t*)0x7fff001fede9 = t624;
    *(uint64_t*)0x7fff001fede8 = v7672;

    // 0x141d68bf3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t625;
    *(uint8_t*)0x7fff001fedde = t626;
    *(uint8_t*)0x7fff001feddd = t627;
    *(uint8_t*)0x7fff001feddc = t628;
    *(uint8_t*)0x7fff001feddb = t629;
    *(uint8_t*)0x7fff001fedda = t630;
    *(uint8_t*)0x7fff001fedd9 = t631;
    *(uint64_t*)0x7fff001fedd8 = v7729;

    // 0x141d68c05: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t632;
    *(uint8_t*)0x7fff001fedb6 = t633;
    *(uint8_t*)0x7fff001fedb5 = t634;
    *(uint8_t*)0x7fff001fedb4 = t635;
    *(uint8_t*)0x7fff001fedb3 = t636;
    *(uint8_t*)0x7fff001fedb2 = t637;
    *(uint8_t*)0x7fff001fedb1 = t638;
    *(uint64_t*)0x7fff001fedb0 = v7753;

    // 0x141d68c10: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t639;
    *(uint8_t*)0x7fff001fede6 = t640;
    *(uint8_t*)0x7fff001fede5 = t641;
    *(uint8_t*)0x7fff001fede4 = t642;
    *(uint8_t*)0x7fff001fede3 = t643;
    *(uint8_t*)0x7fff001fede2 = t644;
    *(uint8_t*)0x7fff001fede1 = t645;
    *(uint64_t*)0x7fff001fede0 = v7775;

    // 0x141d68c31: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t646;
    *(uint8_t*)0x7fff001fee16 = t647;
    *(uint8_t*)0x7fff001fee15 = t648;
    *(uint8_t*)0x7fff001fee14 = t649;
    *(uint8_t*)0x7fff001fee13 = t650;
    *(uint8_t*)0x7fff001fee12 = t651;
    *(uint8_t*)0x7fff001fee11 = t652;
    *(uint64_t*)0x7fff001fee10 = v7808;

    // 0x141d68c4c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t653;
    *(uint8_t*)0x7fff001fedd6 = t654;
    *(uint8_t*)0x7fff001fedd5 = t655;
    *(uint8_t*)0x7fff001fedd4 = t656;
    *(uint8_t*)0x7fff001fedd3 = t657;
    *(uint8_t*)0x7fff001fedd2 = t658;
    *(uint8_t*)0x7fff001fedd1 = t659;
    *(uint64_t*)0x7fff001fedd0 = v7839;

    // 0x141d68c53: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t660;
    *(uint8_t*)0x7fff001fee26 = t661;
    *(uint8_t*)0x7fff001fee25 = t662;
    *(uint8_t*)0x7fff001fee24 = t663;
    *(uint8_t*)0x7fff001fee23 = t664;
    *(uint8_t*)0x7fff001fee22 = t665;
    *(uint8_t*)0x7fff001fee21 = t666;
    *(uint64_t*)0x7fff001fee20 = v7858;

    // 0x141d68d10: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t667;
    *(uint8_t*)0x7fff001fed6e = t668;
    *(uint8_t*)0x7fff001fed6d = t669;
    *(uint8_t*)0x7fff001fed6c = t670;
    *(uint8_t*)0x7fff001fed6b = t671;
    *(uint8_t*)0x7fff001fed6a = t672;
    *(uint8_t*)0x7fff001fed69 = t673;
    *(uint64_t*)0x7fff001fed68 = v8073;

    // 0x141d68d28: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8101;

    // 0x141d68d5b: movzx esi, cl
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x141d68d97: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t676;
    *(uint8_t*)0x7fff001fed9e = t677;
    *(uint8_t*)0x7fff001fed9d = t678;
    *(uint8_t*)0x7fff001fed9c = t679;
    *(uint8_t*)0x7fff001fed9b = t680;
    *(uint8_t*)0x7fff001fed9a = t681;
    *(uint8_t*)0x7fff001fed99 = t682;
    *(uint64_t*)0x7fff001fed98 = v8233;

    // 0x141d68dc8: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8301;

    // 0x141d68df7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8175;

    // 0x141d68dfe: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t683;
    *(uint8_t*)0x7fff001fed96 = t684;
    *(uint8_t*)0x7fff001fed95 = t685;
    *(uint8_t*)0x7fff001fed94 = t686;
    *(uint8_t*)0x7fff001fed93 = t687;
    *(uint8_t*)0x7fff001fed92 = t688;
    *(uint8_t*)0x7fff001fed91 = t689;
    *(uint64_t*)0x7fff001fed90 = v8377;

    // 0x141d68eac: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t683;
    *(uint8_t*)0x7fff001fee46 = t684;
    *(uint8_t*)0x7fff001fee45 = t685;
    *(uint8_t*)0x7fff001fee44 = t686;
    *(uint8_t*)0x7fff001fee43 = t687;
    *(uint8_t*)0x7fff001fee42 = t688;
    *(uint8_t*)0x7fff001fee41 = t689;
    *(uint64_t*)0x7fff001fee40 = v8377;

    // 0x141d68eb0: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t690;
    *(uint8_t*)0x7fff001fee4e = t691;
    *(uint8_t*)0x7fff001fee4d = t692;
    *(uint8_t*)0x7fff001fee4c = t693;
    *(uint8_t*)0x7fff001fee4b = t694;
    *(uint8_t*)0x7fff001fee4a = t695;
    *(uint8_t*)0x7fff001fee49 = t696;
    *(uint64_t*)0x7fff001fee48 = v8590;

    // 0x141d68eb4: mov eax, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t697;

    // 0x141d68f49: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v8815;

    // 0x141d68f67: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8859;

    // 0x141d68f7f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t705;
    *(uint8_t*)0x7fff001fed8e = t706;
    *(uint8_t*)0x7fff001fed8d = t707;
    *(uint8_t*)0x7fff001fed8c = t708;
    *(uint8_t*)0x7fff001fed8b = t709;
    *(uint8_t*)0x7fff001fed8a = t710;
    *(uint8_t*)0x7fff001fed89 = t711;
    *(uint64_t*)0x7fff001fed88 = v8882;

    // 0x141d68fe8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t712;
    *(uint8_t*)0x7fff001fedc6 = t713;
    *(uint8_t*)0x7fff001fedc5 = t714;
    *(uint8_t*)0x7fff001fedc4 = t715;
    *(uint8_t*)0x7fff001fedc3 = t716;
    *(uint8_t*)0x7fff001fedc2 = t717;
    *(uint8_t*)0x7fff001fedc1 = t718;
    *(uint64_t*)0x7fff001fedc0 = v8972;

    // 0x141d68ffe: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9003;

    // 0x141d69038: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9078;

    // 0x141d69068: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t719;
    *(uint8_t*)0x7fff001fee26 = t720;
    *(uint8_t*)0x7fff001fee25 = t721;
    *(uint8_t*)0x7fff001fee24 = t722;
    *(uint8_t*)0x7fff001fee23 = t723;
    *(uint8_t*)0x7fff001fee22 = t724;
    *(uint8_t*)0x7fff001fee21 = t725;
    *(uint64_t*)0x7fff001fee20 = v9138;

    // 0x141d690af: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t726;
    *(uint8_t*)0x7fff001fef2e = t727;
    *(uint8_t*)0x7fff001fef2d = t728;
    *(uint8_t*)0x7fff001fef2c = t729;
    *(uint8_t*)0x7fff001fef2b = t730;
    *(uint8_t*)0x7fff001fef2a = t731;
    *(uint8_t*)0x7fff001fef29 = t732;
    *(uint64_t*)0x7fff001fef28 = v9240;

    // 0x141d690d7: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t733;
    *(uint8_t*)0x7fff001fef36 = t734;
    *(uint8_t*)0x7fff001fef35 = t735;
    *(uint8_t*)0x7fff001fef34 = t736;
    *(uint8_t*)0x7fff001fef33 = t737;
    *(uint8_t*)0x7fff001fef32 = t738;
    *(uint8_t*)0x7fff001fef31 = t739;
    *(uint64_t*)0x7fff001fef30 = v9299;

    // 0x141d690ff: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9332;

    // 0x141d69149: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t740;
    *(uint8_t*)0x7fff001fef96 = t741;
    *(uint8_t*)0x7fff001fef95 = t742;
    *(uint8_t*)0x7fff001fef94 = t743;
    *(uint8_t*)0x7fff001fef93 = t744;
    *(uint8_t*)0x7fff001fef92 = t745;
    *(uint8_t*)0x7fff001fef91 = t746;
    *(uint64_t*)0x7fff001fef90 = v9407;

    // 0x141d69177: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9449;

    // 0x141d6917f: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9430;

    // 0x141d69225: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t747;
    *(uint8_t*)0x7fff001fefb6 = t748;
    *(uint8_t*)0x7fff001fefb5 = t749;
    *(uint8_t*)0x7fff001fefb4 = t750;
    *(uint8_t*)0x7fff001fefb3 = t751;
    *(uint8_t*)0x7fff001fefb2 = t752;
    *(uint8_t*)0x7fff001fefb1 = t753;
    *(uint64_t*)0x7fff001fefb0 = v9687;

    // 0x141d692a2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t754;
    *(uint8_t*)0x7fff001fefde = t755;
    *(uint8_t*)0x7fff001fefdd = t756;
    *(uint8_t*)0x7fff001fefdc = t757;
    *(uint8_t*)0x7fff001fefdb = t758;
    *(uint8_t*)0x7fff001fefda = t759;
    *(uint8_t*)0x7fff001fefd9 = t760;
    *(uint64_t*)0x7fff001fefd8 = v9824;

    // 0x140458e6d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140458e72;

    // 0x140458e7a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140458e7e;

    // 0x94bcfbc1001c7281: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t761;
    *(uint8_t*)0x94bcfbc1001c7281 = t761;

    // 0x94bcfbc1001c7283: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t762;
    *(uint8_t*)0x94bcfbc1001c7281 = t762;

    // 0x94bcfbc1001c7285: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t763;
    *(uint8_t*)0x94bcfbc1001c7281 = t763;

    // 0x94bcfbc1001c7287: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t764;
    *(uint8_t*)0x94bcfbc1001c7281 = t764;

    // 0x94bcfbc1001c7289: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t765;
    *(uint8_t*)0x94bcfbc1001c7281 = t765;

    // 0x94bcfbc1001c728b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t766;
    *(uint8_t*)0x94bcfbc1001c7281 = t766;

    // 0x94bcfbc1001c728d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t767;
    *(uint8_t*)0x94bcfbc1001c7281 = t767;

    // 0x94bcfbc1001c728f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t768;
    *(uint8_t*)0x94bcfbc1001c7281 = t768;

    // 0x94bcfbc1001c7291: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t769;
    *(uint8_t*)0x94bcfbc1001c7281 = t769;

    // 0x94bcfbc1001c7293: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t770;
    *(uint8_t*)0x94bcfbc1001c7281 = t770;

    // 0x94bcfbc1001c7295: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t771;
    *(uint8_t*)0x94bcfbc1001c7281 = t771;

    // 0x94bcfbc1001c7297: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t772;
    *(uint8_t*)0x94bcfbc1001c7281 = t772;

    // 0x94bcfbc1001c7299: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t773;
    *(uint8_t*)0x94bcfbc1001c7281 = t773;

    // 0x94bcfbc1001c729b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t774;
    *(uint8_t*)0x94bcfbc1001c7281 = t774;

    // 0x94bcfbc1001c729d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t775;
    *(uint8_t*)0x94bcfbc1001c7281 = t775;

    // 0x94bcfbc1001c729f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t776;
    *(uint8_t*)0x94bcfbc1001c7281 = t776;

    // 0x94bcfbc1001c72a1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t777;
    *(uint8_t*)0x94bcfbc1001c7281 = t777;

    // 0x94bcfbc1001c72a3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t778;
    *(uint8_t*)0x94bcfbc1001c7281 = t778;

    // 0x94bcfbc1001c72a5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t779;
    *(uint8_t*)0x94bcfbc1001c7281 = t779;

    // 0x94bcfbc1001c72a7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t780;
    *(uint8_t*)0x94bcfbc1001c7281 = t780;

    // 0x94bcfbc1001c72a9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t781;
    *(uint8_t*)0x94bcfbc1001c7281 = t781;

    // 0x94bcfbc1001c72ab: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t782;
    *(uint8_t*)0x94bcfbc1001c7281 = t782;

    // 0x94bcfbc1001c72ad: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t783;
    *(uint8_t*)0x94bcfbc1001c7281 = t783;

    // 0x94bcfbc1001c72af: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t784;
    *(uint8_t*)0x94bcfbc1001c7281 = t784;

    // 0x94bcfbc1001c72b1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t785;
    *(uint8_t*)0x94bcfbc1001c7281 = t785;

    // 0x94bcfbc1001c72b3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t786;
    *(uint8_t*)0x94bcfbc1001c7281 = t786;

    // 0x94bcfbc1001c72b5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t787;
    *(uint8_t*)0x94bcfbc1001c7281 = t787;

    // 0x94bcfbc1001c72b7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t788;
    *(uint8_t*)0x94bcfbc1001c7281 = t788;

    // 0x94bcfbc1001c72b9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t789;
    *(uint8_t*)0x94bcfbc1001c7281 = t789;

    // 0x94bcfbc1001c72bb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t790;
    *(uint8_t*)0x94bcfbc1001c7281 = t790;

    // 0x94bcfbc1001c72bd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t791;
    *(uint8_t*)0x94bcfbc1001c7281 = t791;

    // 0x94bcfbc1001c72bf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t792;
    *(uint8_t*)0x94bcfbc1001c7281 = t792;

    // 0x94bcfbc1001c72c1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t793;
    *(uint8_t*)0x94bcfbc1001c7281 = t793;

    // 0x94bcfbc1001c72c3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t794;
    *(uint8_t*)0x94bcfbc1001c7281 = t794;

    // 0x94bcfbc1001c72c5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t795;
    *(uint8_t*)0x94bcfbc1001c7281 = t795;

    // 0x94bcfbc1001c72c7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t796;
    *(uint8_t*)0x94bcfbc1001c7281 = t796;

    // 0x94bcfbc1001c72c9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t797;
    *(uint8_t*)0x94bcfbc1001c7281 = t797;

    // 0x94bcfbc1001c72cb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t798;
    *(uint8_t*)0x94bcfbc1001c7281 = t798;

    // 0x94bcfbc1001c72cd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t799;
    *(uint8_t*)0x94bcfbc1001c7281 = t799;

    // 0x94bcfbc1001c72cf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t800;
    *(uint8_t*)0x94bcfbc1001c7281 = t800;

    // 0x94bcfbc1001c72d1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t801;
    *(uint8_t*)0x94bcfbc1001c7281 = t801;
```
