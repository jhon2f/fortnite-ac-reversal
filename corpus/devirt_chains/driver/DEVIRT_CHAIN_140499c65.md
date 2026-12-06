# Devirtualized pseudocode — chain driver_140499c65

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140499c65` |
| seed | `0x6003cb443ecf0f79` |
| insns_emulated | `3587` |
| expected_insns | `709` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25bc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 724 |
| raw mem_writes | 6504 |
| stmts after lifting | 1754 |
| constant-only writes before fold | 935 |
| constant-only writes after fold  | 935 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 425 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25bca
```

## CSE common sub-expressions

```
    t1 = (v3024 ^ v3022)
    t2 = (v3028 * v3022)
    t3 = (v3039 >> 0x3c)
    t4 = (v3048 >> 0x20)
    t5 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
    t6 = (v3057 ^ v3035)
    t7 = (v3064 * v3022)
    t8 = (v3077 ^ v3075)
    t9 = (v3079 * v3075)
   t10 = (v3090 >> 0x3c)
   t11 = (v3099 >> 0x20)
   t12 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t13 = (v3108 ^ v3086)
   t14 = (v3115 * v3075)
   t15 = (v3071 ^ v3122)
   t16 = (v3135 ^ v3133)
   t17 = (v3148 * v3133)
   t18 = (v3159 >> 0x3c)
   t19 = (v3168 >> 0x20)
   t20 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t21 = (v3184 ^ v3126)
   t22 = (v3177 ^ v3155)
   t23 = (v3193 * v3133)
   t24 = (v3200 ^ v3122)
   t25 = (v3222 ^ v3204)
   t26 = (v3224 | v3186)
   t27 = concat(extract<63:8>(v3155), ((v3236 == 1) ? 0x1 : 0x0))
   t28 = (v3242 ^ v3240)
   t29 = (v3244 * v3240)
   t30 = (v3255 >> 0x3c)
   t31 = (v3264 >> 0x20)
   t32 = (v3266 >> (zext<64>(extract<7:0>(v3257)) & 0x3f))
   t33 = (v3273 ^ v3251)
   t34 = (v3280 * v3240)
   t35 = concat(extract<63:8>(v3155), 0x0)
   t36 = (v3287 ^ v3122)
   t37 = concat(0x0, ((v3324 == 1) ? 0x1 : 0x0))
   t38 = (v3868 ^ v3866)
   t39 = (v3870 * v3866)
   t40 = (v3881 >> 0x3c)
   t41 = (v3890 >> 0x20)
   t42 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t43 = (v3899 ^ v3877)
   t44 = (v3915 ^ v3913)
   t45 = (v3917 * v3913)
   t46 = (v3928 >> 0x3c)
   t47 = (v3937 >> 0x20)
   t48 = (v3939 >> (zext<64>(extract<7:0>(v3930)) & 0x3f))
   t49 = (v3906 * v3866)
   t50 = (v3946 ^ v3924)
   t51 = (v3957 * v3913)
   t52 = (v3970 ^ v3968)
   t53 = (v3972 * v3968)
   t54 = (v3983 >> 0x3c)
   t55 = (v3992 >> 0x20)
   t56 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t57 = (v4001 ^ v3979)
   t58 = (v4008 * v3968)
   t59 = (v4015 ^ v3964)
   t60 = (v4026 ^ v4019)
   t61 = (v4037 ^ v4035)
   t62 = (v4039 * v4035)
   t63 = (v4050 >> 0x3c)
   t64 = (v4059 >> 0x20)
   t65 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
   t66 = (v4068 ^ v4046)
   t67 = (v4075 * v4035)
   t68 = (v4082 ^ v3964)
   t69 = (v4093 ^ v4086)
   t70 = (v3953 ^ v3964)
   t71 = (v4120 + v4102)
   t72 = (v4095 | v4028)
   t73 = concat(0x0, ((v4142 == 1) ? 0x1 : 0x0))
   t74 = (v4148 ^ v4146)
   t75 = (v4150 * v4146)
   t76 = (v4161 >> 0x3c)
   t77 = (v4170 >> 0x20)
   t78 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t79 = (v4179 ^ v4157)
   t80 = (v4186 * v4146)
   t81 = (v4193 ^ v3964)
   t82 = concat(0x0, ((v4212 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4218)
   t84 = (v4122 * v4226)
   t85 = (v4452 - v4426)
   t86 = (v4462 + v4426)
   t87 = (v4647 - v4639)
   t88 = (v4657 + v4649)
   t89 = (v4681 ^ v4679)
   t90 = (v4683 * v4679)
   t91 = (v4694 >> 0x3c)
   t92 = (v4703 >> 0x20)
   t93 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
   t94 = (v4712 ^ v4690)
   t95 = (v4728 ^ v4726)
   t96 = (v4730 * v4726)
   t97 = (v4741 >> 0x3c)
   t98 = (v4750 >> 0x20)
   t99 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
  t100 = (v4719 * v4679)
  t101 = (v4759 ^ v4737)
  t102 = (v4770 * v4726)
  t103 = (v4777 ^ v4766)
  t104 = (v4790 ^ v4788)
  t105 = (v4792 * v4788)
  t106 = (v4803 >> 0x3c)
  t107 = (v4812 >> 0x20)
  t108 = (v4814 >> (zext<64>(extract<7:0>(v4805)) & 0x3f))
  t109 = (v4828 ^ v4781)
  t110 = (v4821 ^ v4799)
  t111 = (v4837 * v4788)
  t112 = (v4844 ^ v4766)
  t113 = (v4855 ^ v4848)
  t114 = (v4873 - v4671)
  t115 = (v4857 | v4830)
  t116 = concat(extract<63:8>(v4900), ((v4905 == 1) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v4900), 0x0)
  t118 = (v4918 ^ v4916)
  t119 = (v4920 * v4916)
  t120 = (v4931 >> 0x3c)
  t121 = (v4940 >> 0x20)
  t122 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
  t123 = (v4949 ^ v4927)
  t124 = (v4956 * v4916)
  t125 = (v4963 ^ v4766)
  t126 = concat(0x0, ((v4982 == 1) ? 0x1 : 0x0))
  t127 = (v3458 ^ v5010)
  t128 = (v5012 * v5010)
  t129 = (v5023 >> 0x3c)
  t130 = (v5032 >> 0x20)
  t131 = (v5034 >> (zext<64>(extract<7:0>(v5025)) & 0x3f))
  t132 = (v5041 ^ v5019)
  t133 = (v5048 * v5010)
  t134 = (v5055 ^ v4766)
  t135 = (v5066 - v4671)
  t136 = (v5084 + v5076)
  t137 = (v5096 ^ v5094)
  t138 = (v5098 * v5094)
  t139 = (v5109 >> 0x3c)
  t140 = (v5118 >> 0x20)
  t141 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
  t142 = (v5127 ^ v5105)
  t143 = (v5134 * v5094)
  t144 = (v5141 ^ v3122)
  t145 = (v5166 - v4671)
  t146 = (v5214 - v5158)
  t147 = (v5236 + v5228)
  t148 = (v5158 + v3419)
  t149 = (v5262 + v5254)
  t150 = (v5365 - v5357)
  t151 = (v5367 + v5343)
  t152 = (v5557 - v5559)
  t153 = (v5612 & v5622)
  t154 = (v5601 >> 0x29)
  t155 = zext<?>(v5656)
  t156 = zext<?>(v5672)
  t157 = zext<?>(v5696)
  t158 = (v5697 << 0x29)
  t159 = (v5732 - v5725)
  t160 = (v4632 - v5800)
  t161 = (v5810 + v5802)
  t162 = (v5059 - v5826)
  t163 = (v5836 + v5828)
  t164 = (v5826 + v5850)
  t165 = (v5862 - v5854)
  t166 = (v5145 - v5826)
  t167 = (v5902 + v5894)
  t168 = (v5912 + v5850)
  t169 = (v5948 + v5940)
  t170 = (v6004 * v6006)
  t171 = (v6012 * v6006)
  t172 = (v6018 + v6014)
  t173 = (v6014 - v6028)
  t174 = (v6040 + v6032)
  t175 = (v6062 + v6054)
  t176 = (v6084 + v6076)
  t177 = (v6106 + v6098)
  t178 = (v6128 + v6120)
  t179 = (v6008 + v2835)
  t180 = (v6142 + v6028)
  t181 = (v6198 + v6190)
  t182 = (v6200 + v5278)
  t183 = (v6382 * v6380)
  t184 = (v6388 >> 0x20)
  t185 = (v6397 >> 0x3c)
  t186 = (v6390 >> (zext<64>(extract<7:0>(v6399)) & 0x3f))
  t187 = (v6406 ^ v6384)
  t188 = (v6415 * v6380)
  t189 = (v6422 ^ v6376)
  t190 = (v6447 * v6426)
  t191 = -(v6449)
  t192 = (v6465 * v6426)
  t193 = (v6471 ^ v6376)
  t194 = (v6473 ^ v6467)
  t195 = (v6487 * v6426)
  t196 = (v6493 - v6489)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v3026)
  t282 = extract<55:48>(v3026)
  t283 = extract<47:40>(v3026)
  t284 = extract<39:32>(v3026)
  t285 = extract<31:24>(v3026)
  t286 = extract<23:16>(v3026)
  t287 = extract<15:8>(v3026)
  t288 = extract<63:56>(v3122)
  t289 = extract<55:48>(v3122)
  t290 = extract<47:40>(v3122)
  t291 = extract<39:32>(v3122)
  t292 = extract<31:24>(v3122)
  t293 = extract<23:16>(v3122)
  t294 = extract<15:8>(v3122)
  t295 = (v3309 - v3316)
  t296 = extract<63:56>(v3432)
  t297 = extract<55:48>(v3432)
  t298 = extract<47:40>(v3432)
  t299 = extract<39:32>(v3432)
  t300 = extract<31:24>(v3432)
  t301 = extract<23:16>(v3432)
  t302 = extract<15:8>(v3432)
  t303 = extract<63:56>(v3445)
  t304 = extract<55:48>(v3445)
  t305 = extract<47:40>(v3445)
  t306 = extract<39:32>(v3445)
  t307 = extract<31:24>(v3445)
  t308 = extract<23:16>(v3445)
  t309 = extract<15:8>(v3445)
  t310 = extract<63:56>(v3462)
  t311 = extract<55:48>(v3462)
  t312 = extract<47:40>(v3462)
  t313 = extract<39:32>(v3462)
  t314 = extract<31:24>(v3462)
  t315 = extract<23:16>(v3462)
  t316 = extract<15:8>(v3462)
  t317 = extract<63:56>(v3475)
  t318 = extract<55:48>(v3475)
  t319 = extract<47:40>(v3475)
  t320 = extract<39:32>(v3475)
  t321 = extract<31:24>(v3475)
  t322 = extract<23:16>(v3475)
  t323 = extract<15:8>(v3475)
  t324 = extract<63:56>(v3488)
  t325 = extract<55:48>(v3488)
  t326 = extract<47:40>(v3488)
  t327 = extract<39:32>(v3488)
  t328 = extract<31:24>(v3488)
  t329 = extract<23:16>(v3488)
  t330 = extract<15:8>(v3488)
  t331 = extract<63:56>(v4102)
  t332 = extract<55:48>(v4102)
  t333 = extract<47:40>(v4102)
  t334 = extract<39:32>(v4102)
  t335 = extract<31:24>(v4102)
  t336 = extract<23:16>(v4102)
  t337 = extract<15:8>(v4102)
  t338 = (v4197 - v4204)
  t339 = (extract<31:0>(v4216) & extract<31:0>(v4144))
  t340 = extract<63:56>(v4219)
  t341 = extract<55:48>(v4219)
  t342 = extract<47:40>(v4219)
  t343 = extract<39:32>(v4219)
  t344 = extract<31:24>(v4218)
  t345 = extract<23:16>(v4218)
  t346 = extract<15:8>(v4218)
  t347 = (v4967 - v4974)
  t348 = extract<63:56>(v5278)
  t349 = extract<55:48>(v5278)
  t350 = extract<47:40>(v5278)
  t351 = extract<39:32>(v5278)
  t352 = extract<31:24>(v5278)
  t353 = extract<23:16>(v5278)
  t354 = extract<15:8>(v5278)
  t355 = extract<63:56>(v5533)
  t356 = extract<55:48>(v5533)
  t357 = extract<47:40>(v5533)
  t358 = extract<39:32>(v5533)
  t359 = extract<31:24>(v5533)
  t360 = extract<23:16>(v5533)
  t361 = extract<15:8>(v5533)
  t362 = extract<63:56>(v5580)
  t363 = extract<55:48>(v5580)
  t364 = extract<47:40>(v5580)
  t365 = extract<39:32>(v5580)
  t366 = extract<31:24>(v5580)
  t367 = extract<23:16>(v5580)
  t368 = extract<15:8>(v5580)
  t369 = extract<31:0>(v5647)
  t370 = (extract<31:0>(v5647) + zext<?>(v5666))
  t371 = (v5672 - (v5656 + zext<?>(v5690)))
  t372 = extract<63:56>(v5746)
  t373 = extract<55:48>(v5746)
  t374 = extract<47:40>(v5746)
  t375 = extract<39:32>(v5746)
  t376 = extract<31:24>(v5746)
  t377 = extract<23:16>(v5746)
  t378 = extract<15:8>(v5746)
  t379 = extract<63:56>(v5964)
  t380 = extract<55:48>(v5964)
  t381 = extract<47:40>(v5964)
  t382 = extract<39:32>(v5964)
  t383 = extract<31:24>(v5964)
  t384 = extract<23:16>(v5964)
  t385 = extract<15:8>(v5964)
  t386 = extract<63:56>(v6254)
  t387 = extract<55:48>(v6254)
  t388 = extract<47:40>(v6254)
  t389 = extract<39:32>(v6254)
  t390 = extract<31:24>(v6254)
  t391 = extract<23:16>(v6254)
  t392 = extract<15:8>(v6254)
  t393 = extract<63:56>(v6262)
  t394 = extract<55:48>(v6262)
  t395 = extract<47:40>(v6262)
  t396 = extract<39:32>(v6262)
  t397 = extract<31:24>(v6262)
  t398 = extract<23:16>(v6262)
  t399 = extract<15:8>(v6262)
  t400 = extract<63:56>(v6294)
  t401 = extract<55:48>(v6294)
  t402 = extract<47:40>(v6294)
  t403 = extract<39:32>(v6294)
  t404 = extract<31:24>(v6294)
  t405 = extract<23:16>(v6294)
  t406 = extract<15:8>(v6294)
  t407 = extract<63:56>(v6292)
  t408 = extract<55:48>(v6292)
  t409 = extract<47:40>(v6292)
  t410 = extract<39:32>(v6292)
  t411 = extract<31:24>(v6292)
  t412 = extract<23:16>(v6292)
  t413 = extract<15:8>(v6292)
  t414 = extract<7:0>(v6440)
  t415 = (0x2 * extract<7:0>(v6440))
  t416 = (0x3 * extract<7:0>(v6440))
  t417 = (0x4 * extract<7:0>(v6440))
  t418 = (0x5 * extract<7:0>(v6440))
  t419 = (0x6 * extract<7:0>(v6440))
  t420 = (0x7 * extract<7:0>(v6440))
  t421 = (0x8 * extract<7:0>(v6440))
  t422 = (0x9 * extract<7:0>(v6440))
  t423 = (0xa * extract<7:0>(v6440))
  t424 = (0xb * extract<7:0>(v6440))
  t425 = (0xc * extract<7:0>(v6440))
  t426 = (0xd * extract<7:0>(v6440))
  t427 = (0xe * extract<7:0>(v6440))
  t428 = (0xf * extract<7:0>(v6440))
  t429 = (0x10 * extract<7:0>(v6440))
  t430 = (0x11 * extract<7:0>(v6440))
  t431 = (0x12 * extract<7:0>(v6440))
  t432 = (0x13 * extract<7:0>(v6440))
  t433 = (0x14 * extract<7:0>(v6440))
  t434 = (0x15 * extract<7:0>(v6440))
  t435 = (0x16 * extract<7:0>(v6440))
  t436 = (0x17 * extract<7:0>(v6440))
  t437 = (0x18 * extract<7:0>(v6440))
  t438 = (0x19 * extract<7:0>(v6440))
  t439 = (0x1a * extract<7:0>(v6440))
  t440 = (0x1b * extract<7:0>(v6440))
  t441 = (0x1c * extract<7:0>(v6440))
  t442 = (0x1d * extract<7:0>(v6440))
  t443 = (0x1e * extract<7:0>(v6440))
  t444 = (0x1f * extract<7:0>(v6440))
  t445 = (0x20 * extract<7:0>(v6440))
  t446 = (0x21 * extract<7:0>(v6440))
  t447 = (0x22 * extract<7:0>(v6440))
  t448 = (0x23 * extract<7:0>(v6440))
  t449 = (0x24 * extract<7:0>(v6440))
  t450 = (0x25 * extract<7:0>(v6440))
  t451 = (0x26 * extract<7:0>(v6440))
  t452 = (0x27 * extract<7:0>(v6440))
  t453 = (0x28 * extract<7:0>(v6440))
  t454 = (0x29 * extract<7:0>(v6440))
  t455 = (0x2a * extract<7:0>(v6440))
  t456 = (0x2b * extract<7:0>(v6440))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141442b81: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410bc957: mov rbp, rsp
    rbp = v2770;

    // 0x1410bc961: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1410bc988: mov r8, rdx
    r8 = v2820;

    // 0x1410bc98f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410bc9c1: mov rdx, rcx
    rdx = v2792;

    // 0x1410bc9cf: or r13, r8
    r13 = v2822;

    // 0x1410bc9d2: mov r8, r13
    r8 = v2910;

    // 0x1410bc9e0: mov r10, r13
    r10 = v2930;

    // 0x1410bc9e6: mov rax, r10
    rax = v2934;

    // 0x1410bca00: add rsi, rcx
    rsi = v2966;

    // 0x1410bca25: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1410bca3b: mov rbx, rcx
    rbx = v3018;

    // 0x1410bca3e: mov r9, rcx
    r9 = v3018;

    // 0x1410bca41: xor rbx, r8
    rbx = t1;

    // 0x1410bca44: imul rbx, r8
    rbx = t2;

    // 0x1410bca48: mov rcx, rbx
    rcx = v3035;

    // 0x1410bca4b: shr rcx, 0x3c
    rcx = t3;

    // 0x1410bca4f: mov rdi, rbx
    rdi = v3035;

    // 0x1410bca52: shr rdi, 0x20
    rdi = t4;

    // 0x1410bca56: shr rdi, cl
    rdi = t5;

    // 0x1410bca59: xor rdi, rbx
    rdi = t6;

    // 0x1410bca5c: imul rdi, r8
    rdi = t7;

    // 0x1410bca6a: mov rbx, r9
    rbx = v3026;

    // 0x1410bca6d: xor rbx, r8
    rbx = t8;

    // 0x1410bca70: imul rbx, r8
    rbx = t9;

    // 0x1410bca74: mov rcx, rbx
    rcx = v3086;

    // 0x1410bca77: shr rcx, 0x3c
    rcx = t10;

    // 0x1410bca7b: mov r11, rbx
    r11 = v3086;

    // 0x1410bca7e: shr r11, 0x20
    r11 = t11;

    // 0x1410bca82: shr r11, cl
    r11 = t12;

    // 0x1410bca85: xor r11, rbx
    r11 = t13;

    // 0x1410bca88: imul r11, r8
    r11 = t14;

    // 0x1410bca8c: xor rdi, r11
    rdi = t15;

    // 0x1410bca99: mov rbx, r9
    rbx = v3026;

    // 0x1410bcaa0: xor rbx, r8
    rbx = t16;

    // 0x1410bcaa3: imul rbx, r8
    rbx = t17;

    // 0x1410bcaa7: mov rcx, rbx
    rcx = v3155;

    // 0x1410bcaaa: shr rcx, 0x3c
    rcx = t18;

    // 0x1410bcaae: mov r14, rbx
    r14 = v3155;

    // 0x1410bcab1: shr r14, 0x20
    r14 = t19;

    // 0x1410bcab5: shr r14, cl
    r14 = t20;

    // 0x1410bcac2: xor rcx, rdi
    rcx = t21;

    // 0x1410bcac5: xor r14, rbx
    r14 = t22;

    // 0x1410bcac8: imul r14, r8
    r14 = t23;

    // 0x1410bcacc: xor r14, r11
    r14 = t24;

    // 0x1410bcadd: xor rdi, r14
    rdi = t25;

    // 0x1410bcae0: or rdi, rcx
    rdi = t26;

    // 0x1410bcae3: sete bl
    rbx = t27;

    // 0x1410bcaf0: mov r8, r9
    r8 = v3026;

    // 0x1410bcaf3: xor r8, rdi
    r8 = t28;

    // 0x1410bcaf6: imul r8, rdi
    r8 = t29;

    // 0x1410bcafa: mov rcx, r8
    rcx = v3251;

    // 0x1410bcafd: shr rcx, 0x3c
    rcx = t30;

    // 0x1410bcb01: mov r14, r8
    r14 = v3251;

    // 0x1410bcb04: shr r14, 0x20
    r14 = t31;

    // 0x1410bcb08: shr r14, cl
    r14 = t32;

    // 0x1410bcb0b: xor r14, r8
    r14 = t33;

    // 0x1410bcb0e: imul r14, rdi
    r14 = t34;

    // 0x1410bcb16: and bl, r15b
    rbx = t35;

    // 0x1410bcb19: xor r14, r11
    r14 = t36;

    // 0x1410bcb2e: sete dil
    rdi = t37;

    // 0x1410bcb49: or rax, rcx
    rax = v2999;

    // 0x1410bcb4c: or rax, rdi
    rax = v3374;

    // 0x1410bcb59: imul rcx, rax
    rcx = v3388;

    // 0x1410bcb77: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410bcb7f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410bcb88: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410bcb94: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1410bcb99: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1410bcba1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1410bcbb0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1410bcbbf: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1410bcc06: mov r8, qword ptr [rbp - 0x50]
    r8 = v2835;

    // 0x1410bcc0d: add rax, rsi
    rax = v3560;

    // 0x1410bcc4f: mov r14, qword ptr [rbp - 0x18]
    r14 = v2865;

    // 0x1410bcc53: imul rax, r14
    rax = v3619;

    // 0x1410bcc77: mov r10, qword ptr [rbp - 0x28]
    r10 = v2820;

    // 0x1410bcc82: sub r13, rdi
    r13 = v3674;

    // 0x1410bcc98: add rax, rdi
    rax = v3708;

    // 0x1410bcc9f: add rax, rsi
    rax = v3716;

    // 0x1410bccac: mov r12, rdx
    r12 = v2895;

    // 0x1410bcccf: imul rsi, r14
    rsi = v3766;

    // 0x1410bcd0a: mov r15, r10
    r15 = v3668;

    // 0x1410bcd0d: add rdx, rdi
    rdx = v3831;

    // 0x1410bcd28: mov rax, r9
    rax = v3458;

    // 0x1410bcd2b: xor rax, rdx
    rax = t38;

    // 0x1410bcd2e: imul rax, rdx
    rax = t39;

    // 0x1410bcd32: mov rcx, rax
    rcx = v3877;

    // 0x1410bcd35: shr rcx, 0x3c
    rcx = t40;

    // 0x1410bcd39: mov rsi, rax
    rsi = v3877;

    // 0x1410bcd3c: shr rsi, 0x20
    rsi = t41;

    // 0x1410bcd40: shr rsi, cl
    rsi = t42;

    // 0x1410bcd43: xor rsi, rax
    rsi = t43;

    // 0x1410bcd50: mov r10, r9
    r10 = v3458;

    // 0x1410bcd53: xor r10, rdi
    r10 = t44;

    // 0x1410bcd56: imul r10, rdi
    r10 = t45;

    // 0x1410bcd5a: mov rcx, r10
    rcx = v3924;

    // 0x1410bcd5d: shr rcx, 0x3c
    rcx = t46;

    // 0x1410bcd61: mov rax, r10
    rax = v3924;

    // 0x1410bcd64: shr rax, 0x20
    rax = t47;

    // 0x1410bcd68: shr rax, cl
    rax = t48;

    // 0x1410bcd6b: imul rsi, rdx
    rsi = t49;

    // 0x1410bcd6f: xor rax, r10
    rax = t50;

    // 0x1410bcd72: imul rax, rdi
    rax = t51;

    // 0x1410bcd80: mov rdi, r9
    rdi = v3458;

    // 0x1410bcd83: xor rdi, rdx
    rdi = t52;

    // 0x1410bcd86: imul rdi, rdx
    rdi = t53;

    // 0x1410bcd8a: mov rcx, rdi
    rcx = v3979;

    // 0x1410bcd8d: shr rcx, 0x3c
    rcx = t54;

    // 0x1410bcd91: mov rbx, rdi
    rbx = v3979;

    // 0x1410bcd94: shr rbx, 0x20
    rbx = t55;

    // 0x1410bcd98: shr rbx, cl
    rbx = t56;

    // 0x1410bcd9b: xor rbx, rdi
    rbx = t57;

    // 0x1410bcd9e: imul rbx, rdx
    rbx = t58;

    // 0x1410bcda2: xor rbx, rax
    rbx = t59;

    // 0x1410bcdaf: xor r10, rbx
    r10 = t60;

    // 0x1410bcdbc: mov rdi, r9
    rdi = v3458;

    // 0x1410bcdbf: xor rdi, rdx
    rdi = t61;

    // 0x1410bcdc2: imul rdi, rdx
    rdi = t62;

    // 0x1410bcdc6: mov rcx, rdi
    rcx = v4046;

    // 0x1410bcdc9: shr rcx, 0x3c
    rcx = t63;

    // 0x1410bcdcd: mov rbx, rdi
    rbx = v4046;

    // 0x1410bcdd0: shr rbx, 0x20
    rbx = t64;

    // 0x1410bcdd4: shr rbx, cl
    rbx = t65;

    // 0x1410bcdd7: xor rbx, rdi
    rbx = t66;

    // 0x1410bcdda: imul rbx, rdx
    rbx = t67;

    // 0x1410bcdde: xor rbx, rax
    rbx = t68;

    // 0x1410bcdeb: xor rcx, rbx
    rcx = t69;

    // 0x1410bcdee: xor rsi, rax
    rsi = t70;

    // 0x1410bcdff: add r8, rsi
    r8 = t71;

    // 0x1410bce04: or rcx, r10
    rcx = t72;

    // 0x1410bce07: sete dil
    rdi = t73;

    // 0x1410bce15: mov rbx, r9
    rbx = v3458;

    // 0x1410bce18: xor rbx, r10
    rbx = t74;

    // 0x1410bce1b: imul rbx, r10
    rbx = t75;

    // 0x1410bce1f: mov rcx, rbx
    rcx = v4157;

    // 0x1410bce22: shr rcx, 0x3c
    rcx = t76;

    // 0x1410bce26: mov r13, rbx
    r13 = v4157;

    // 0x1410bce29: shr r13, 0x20
    r13 = t77;

    // 0x1410bce2d: shr r13, cl
    r13 = t78;

    // 0x1410bce30: xor r13, rbx
    r13 = t79;

    // 0x1410bce33: imul r13, r10
    r13 = t80;

    // 0x1410bce37: xor r13, rax
    r13 = t81;

    // 0x1410bce4c: sete al
    rax = t82;

    // 0x1410bce4f: and eax, edi
    rax = t83;

    // 0x1410bce51: mov r11, rax
    r11 = v4219;

    // 0x1410bce62: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3514;

    // 0x1410bce66: mov rax, rdx
    rax = v4241;

    // 0x1410bce69: xor rax, r10
    rax = v4239;

    // 0x1410bce70: mov rcx, rax
    rcx = v4252;

    // 0x1410bce77: mov rdi, rax
    rdi = v4252;

    // 0x1410bce8e: mov r13, rdx
    r13 = v4241;

    // 0x1410bce91: xor r13, rbx
    r13 = v4288;

    // 0x1410bce98: mov rcx, r13
    rcx = v4299;

    // 0x1410bce9f: mov rax, r13
    rax = v4299;

    // 0x1410bcec1: mov rbx, rdx
    rbx = v4241;

    // 0x1410bcec4: xor rbx, r10
    rbx = v4350;

    // 0x1410bcecb: mov rcx, rbx
    rcx = v4361;

    // 0x1410bced2: mov r13, rbx
    r13 = v4361;

    // 0x1410bcf00: imul r8, r11
    r8 = t84;

    // 0x1410bcf07: mov r11, r14
    r11 = v3627;

    // 0x1410bcf1b: sub rdi, r8
    rdi = t85;

    // 0x1410bcf1e: imul rdi, rsi
    rdi = v4454;

    // 0x1410bcf32: mov r14, rdx
    r14 = v4241;

    // 0x1410bcf35: xor r14, r10
    r14 = v4475;

    // 0x1410bcf3c: mov rcx, r14
    rcx = v4486;

    // 0x1410bcf43: mov r13, r14
    r13 = v4486;

    // 0x1410bcf4a: shr r13, cl
    r13 = v4501;

    // 0x1410bcf54: mov rsi, r11
    rsi = v4432;

    // 0x1410bcf71: mov rbx, r10
    rbx = v4559;

    // 0x1410bcf82: xor rdx, r14
    rdx = v4565;

    // 0x1410bcf89: mov rcx, rdx
    rcx = v4574;

    // 0x1410bcf90: mov r11, rdx
    r11 = v4574;

    // 0x1410bcfab: add rdi, r8
    rdi = t86;

    // 0x1410bcfae: mov rax, r11
    rax = v4632;

    // 0x1410bcfb1: sub rax, rdi
    rax = t87;

    // 0x1410bcfbe: add r13, rax
    r13 = t88;

    // 0x1410bcfc5: add r13, rdi
    r13 = v4639;

    // 0x1410bcfd2: mov rdi, r9
    rdi = v3458;

    // 0x1410bcfd5: xor rdi, rdx
    rdi = t89;

    // 0x1410bcfd8: imul rdi, rdx
    rdi = t90;

    // 0x1410bcfdc: mov rcx, rdi
    rcx = v4690;

    // 0x1410bcfdf: shr rcx, 0x3c
    rcx = t91;

    // 0x1410bcfe3: mov rax, rdi
    rax = v4690;

    // 0x1410bcfe6: shr rax, 0x20
    rax = t92;

    // 0x1410bcfea: shr rax, cl
    rax = t93;

    // 0x1410bcfed: xor rax, rdi
    rax = t94;

    // 0x1410bcffa: mov r14, r9
    r14 = v3458;

    // 0x1410bcffd: xor r14, r10
    r14 = t95;

    // 0x1410bd000: imul r14, r10
    r14 = t96;

    // 0x1410bd004: mov rcx, r14
    rcx = v4737;

    // 0x1410bd007: shr rcx, 0x3c
    rcx = t97;

    // 0x1410bd00b: mov rdi, r14
    rdi = v4737;

    // 0x1410bd00e: shr rdi, 0x20
    rdi = t98;

    // 0x1410bd012: shr rdi, cl
    rdi = t99;

    // 0x1410bd015: imul rax, rdx
    rax = t100;

    // 0x1410bd019: xor rdi, r14
    rdi = t101;

    // 0x1410bd01c: imul rdi, r10
    rdi = t102;

    // 0x1410bd020: xor rdi, rax
    rdi = t103;

    // 0x1410bd02d: mov r10, r9
    r10 = v3458;

    // 0x1410bd030: xor r10, rdx
    r10 = t104;

    // 0x1410bd033: imul r10, rdx
    r10 = t105;

    // 0x1410bd037: mov rcx, r10
    rcx = v4799;

    // 0x1410bd03a: shr rcx, 0x3c
    rcx = t106;

    // 0x1410bd03e: mov r14, r10
    r14 = v4799;

    // 0x1410bd041: shr r14, 0x20
    r14 = t107;

    // 0x1410bd045: shr r14, cl
    r14 = t108;

    // 0x1410bd052: xor rcx, rdi
    rcx = t109;

    // 0x1410bd055: xor r14, r10
    r14 = t110;

    // 0x1410bd058: imul r14, rdx
    r14 = t111;

    // 0x1410bd05c: xor r14, rax
    r14 = t112;

    // 0x1410bd069: xor rdi, r14
    rdi = t113;

    // 0x1410bd07c: sub rdx, r13
    rdx = t114;

    // 0x1410bd08b: or rdi, rcx
    rdi = t115;

    // 0x1410bd08e: sete dil
    rdi = t116;

    // 0x1410bd092: and dil, r15b
    rdi = t117;

    // 0x1410bd09f: mov r8, r9
    r8 = v3458;

    // 0x1410bd0a2: xor r8, r10
    r8 = t118;

    // 0x1410bd0a5: imul r8, r10
    r8 = t119;

    // 0x1410bd0a9: mov rcx, r8
    rcx = v4927;

    // 0x1410bd0ac: shr rcx, 0x3c
    rcx = t120;

    // 0x1410bd0b0: mov r14, r8
    r14 = v4927;

    // 0x1410bd0b3: shr r14, 0x20
    r14 = t121;

    // 0x1410bd0b7: shr r14, cl
    r14 = t122;

    // 0x1410bd0ba: xor r14, r8
    r14 = t123;

    // 0x1410bd0bd: imul r14, r10
    r14 = t124;

    // 0x1410bd0c1: xor r14, rax
    r14 = t125;

    // 0x1410bd0d6: sete sil
    rsi = t126;

    // 0x1410bd0e0: mov rdi, rsi
    rdi = v4990;

    // 0x1410bd0f1: xor r9, r8
    r9 = t127;

    // 0x1410bd0f4: imul r9, r8
    r9 = t128;

    // 0x1410bd0f8: mov rcx, r9
    rcx = v5019;

    // 0x1410bd0fb: shr rcx, 0x3c
    rcx = t129;

    // 0x1410bd0ff: mov r10, r9
    r10 = v5019;

    // 0x1410bd102: shr r10, 0x20
    r10 = t130;

    // 0x1410bd106: shr r10, cl
    r10 = t131;

    // 0x1410bd109: xor r10, r9
    r10 = t132;

    // 0x1410bd10c: imul r10, r8
    r10 = t133;

    // 0x1410bd110: xor r10, rax
    r10 = t134;

    // 0x1410bd113: mov rax, r10
    rax = v5059;

    // 0x1410bd116: sub rax, r13
    rax = t135;

    // 0x1410bd119: sub rax, rdx
    rax = v5068;

    // 0x1410bd126: add r8, rax
    r8 = t136;

    // 0x1410bd133: mov r14, qword ptr [rbp - 0x40]
    r14 = v3026;

    // 0x1410bd137: xor r14, r9
    r14 = t137;

    // 0x1410bd13a: imul r14, r9
    r14 = t138;

    // 0x1410bd13e: mov rcx, r14
    rcx = v5105;

    // 0x1410bd141: shr rcx, 0x3c
    rcx = t139;

    // 0x1410bd145: mov rsi, r14
    rsi = v5105;

    // 0x1410bd148: shr rsi, 0x20
    rsi = t140;

    // 0x1410bd14c: shr rsi, cl
    rsi = t141;

    // 0x1410bd14f: xor rsi, r14
    rsi = t142;

    // 0x1410bd152: imul rsi, r9
    rsi = t143;

    // 0x1410bd156: xor rsi, qword ptr [rbp - 0x10]
    rsi = t144;

    // 0x1410bd162: add rcx, r13
    rcx = v4671;

    // 0x1410bd165: mov r9, rsi
    r9 = v5145;

    // 0x1410bd168: sub r9, r13
    r9 = t145;

    // 0x1410bd16b: sub r9, rdx
    r9 = v5168;

    // 0x1410bd16e: sub r9, r8
    r9 = v5176;

    // 0x1410bd171: mov rdx, qword ptr [rbp - 8]
    rdx = v3020;

    // 0x1410bd189: sub rdx, rcx
    rdx = t146;

    // 0x1410bd190: sub r9, rdx
    r9 = v5184;

    // 0x1410bd19d: add r8, r9
    r8 = t147;

    // 0x1410bd1a0: add rcx, qword ptr [rbp - 0x58]
    rcx = t148;

    // 0x1410bd1a4: add rcx, rdx
    rcx = v5246;

    // 0x1410bd1b1: add rax, rcx
    rax = t149;

    // 0x1410bd1b4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3332;

    // 0x1410bd1bc: add rax, r8
    rax = v5264;

    // 0x1410bd1e3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3514;

    // 0x1410bd1e7: mov r8, rbx
    r8 = v5324;

    // 0x1410bd1fd: imul r8, qword ptr [rbp - 0x20]
    r8 = v5345;

    // 0x1410bd205: mov r12, qword ptr [rbp - 0x70]
    r12 = v3432;

    // 0x1410bd209: sub r12, r8
    r12 = t150;

    // 0x1410bd20c: add r12, rcx
    r12 = t151;

    // 0x1410bd20f: mov rax, qword ptr [rbp - 0x18]
    rax = v4603;

    // 0x1410bd213: mov rcx, rax
    rcx = v5383;

    // 0x1410bd21d: sub r14, rcx
    r14 = v5391;

    // 0x1410bd22d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2897;

    // 0x1410bd234: or rdx, qword ptr [rbp - 0x78]
    rdx = v3356;

    // 0x1410bd238: mov r15, qword ptr [rbp - 0x30]
    r15 = v4883;

    // 0x1410bd240: mov r13, qword ptr [rbp - 0x28]
    r13 = v4990;

    // 0x1410bd244: mov r14, r13
    r14 = v5432;

    // 0x1410bd247: or r14, qword ptr [rbp - 8]
    r14 = v5201;

    // 0x1410bd24b: or rdx, r15
    rdx = v5426;

    // 0x1410bd24e: mov r15, rdi
    r15 = v5272;

    // 0x1410bd251: or rdx, rdi
    rdx = v5272;

    // 0x1410bd254: or rdx, r14
    rdx = v5436;

    // 0x1410bd257: mov rdi, rdx
    rdi = v5459;

    // 0x1410bd25a: or r14, r15
    r14 = v5450;

    // 0x1410bd25d: mov rdx, r12
    rdx = v5375;

    // 0x1410bd260: sub rdx, rcx
    rdx = v5475;

    // 0x1410bd263: sub rdx, r9
    rdx = v5477;

    // 0x1410bd26a: add rcx, r8
    rcx = v5357;

    // 0x1410bd26d: add rcx, r9
    rcx = v5497;

    // 0x1410bd27d: add r8, rdx
    r8 = v5493;

    // 0x1410bd280: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1410bd284: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5278;

    // 0x1410bd291: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3445;

    // 0x1410bd298: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3475;

    // 0x1410bd29f: sub rcx, rdx
    rcx = t152;

    // 0x1410bd2a2: or rdi, rax
    rdi = v5383;

    // 0x1410bd2a9: add rcx, rdx
    rcx = v5559;

    // 0x1410bd2b1: mov r8, rbx
    r8 = v5324;

    // 0x1410bd2b4: mov r9, qword ptr [rbp - 0x40]
    r9 = v3026;

    // 0x1410bd2b8: or r8, r9
    r8 = v5601;

    // 0x1410bd2bb: lea rcx, [rbx + r9]
    rcx = v5601;

    // 0x1410bd2bf: mov rax, rcx
    rax = v5610;

    // 0x1410bd2cf: mov rdx, rbx
    rdx = v5324;

    // 0x1410bd2d5: and rax, r8
    rax = t153;

    // 0x1410bd2dc: shr r9, 0x29
    r9 = t154;

    // 0x1410bd2e3: or r15d, r9d
    r15 = t155;

    // 0x1410bd2e9: adc ebx, r9d
    rbx = t156;

    // 0x1410bd2f2: sbb ebx, r15d
    rbx = t157;

    // 0x1410bd2f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3404;

    // 0x1410bd301: shl rbx, 0x29
    rbx = t158;

    // 0x1410bd305: or rbx, rcx
    rbx = v5718;

    // 0x1410bd308: mov rax, qword ptr [rbp - 0xa8]
    rax = v3462;

    // 0x1410bd30f: sub rax, rbx
    rax = t159;

    // 0x1410bd316: add rax, rbx
    rax = v5725;

    // 0x1410bd321: mov rax, qword ptr [rbp - 0xb0]
    rax = v3488;

    // 0x1410bd328: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3578;

    // 0x1410bd32f: sub rax, rcx
    rax = v5765;

    // 0x1410bd336: add rax, rcx
    rax = v5767;

    // 0x1410bd341: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4102;

    // 0x1410bd345: sub r11, rdx
    r11 = t160;

    // 0x1410bd352: add rcx, r11
    rcx = t161;

    // 0x1410bd355: mov r14, qword ptr [rbp - 0x18]
    r14 = v4603;

    // 0x1410bd35d: lea r9, [rdx + rcx]
    r9 = v5800;

    // 0x1410bd361: sub r10, r9
    r10 = t162;

    // 0x1410bd36e: add r8, r10
    r8 = t163;

    // 0x1410bd375: mov rax, qword ptr [rbp - 0x58]
    rax = v3419;

    // 0x1410bd379: lea rdi, [r9 + rax]
    rdi = t164;

    // 0x1410bd37d: add rdi, r8
    rdi = v5852;

    // 0x1410bd38a: sub r11, rdi
    r11 = t165;

    // 0x1410bd38d: sub rsi, r9
    rsi = t166;

    // 0x1410bd390: mov rbx, qword ptr [rbp - 8]
    rbx = v5201;

    // 0x1410bd398: sub rsi, r8
    rsi = v5872;

    // 0x1410bd39b: sub rsi, r11
    rsi = v5886;

    // 0x1410bd3a8: add rdi, rsi
    rdi = t167;

    // 0x1410bd3ab: mov rsi, rdx
    rsi = v5800;

    // 0x1410bd3ae: add rsi, rax
    rsi = t168;

    // 0x1410bd3b1: mov rdx, rax
    rdx = v5850;

    // 0x1410bd3b4: add rsi, rcx
    rsi = v5914;

    // 0x1410bd3b7: add rsi, r8
    rsi = v5924;

    // 0x1410bd3ba: add rsi, r11
    rsi = v5932;

    // 0x1410bd3c7: add rax, rsi
    rax = t169;

    // 0x1410bd3ca: mov r15, qword ptr [rbp - 0x48]
    r15 = v3332;

    // 0x1410bd3d2: add rax, rdi
    rax = v5950;

    // 0x1410bd3fc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4219;

    // 0x1410bd400: imul rax, rcx
    rax = t170;

    // 0x1410bd40e: imul rsi, rcx
    rsi = t171;

    // 0x1410bd41c: add rcx, rsi
    rcx = t172;

    // 0x1410bd41f: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6020;

    // 0x1410bd424: sub rsi, rcx
    rsi = t173;

    // 0x1410bd431: add rdi, rsi
    rdi = t174;

    // 0x1410bd438: sub rsi, rdi
    rsi = v6032;

    // 0x1410bd445: add r8, rsi
    r8 = t175;

    // 0x1410bd44d: sub rsi, r8
    rsi = v6054;

    // 0x1410bd45a: add r9, rsi
    r9 = t176;

    // 0x1410bd461: sub rsi, r9
    rsi = v6076;

    // 0x1410bd46e: add r10, rsi
    r10 = t177;

    // 0x1410bd475: sub rsi, r10
    rsi = v6098;

    // 0x1410bd482: add r11, rsi
    r11 = t178;

    // 0x1410bd489: add rax, qword ptr [rbp - 0x50]
    rax = t179;

    // 0x1410bd48d: add rax, rcx
    rax = t180;

    // 0x1410bd490: add rax, rdi
    rax = v6150;

    // 0x1410bd493: add rax, r8
    rax = v6158;

    // 0x1410bd496: add rax, r9
    rax = v6166;

    // 0x1410bd499: add rax, r10
    rax = v6174;

    // 0x1410bd49c: add rax, r11
    rax = v6182;

    // 0x1410bd4a9: add rcx, rax
    rcx = t181;

    // 0x1410bd4ac: add rcx, qword ptr [rbp - 0x10]
    rcx = t182;

    // 0x1410bd4b7: pop rbp
    rbp = v2057;

    // 0x14045c448: mov rsp, r12
    rsp = v5531;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5523;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5580;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5705;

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
    r9 = v5746;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v5781;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6248;

    // 0x14014ff7b: mov rax, rcx
    rax = v6242;

    // 0x14014ff88: mov r10, rsi
    r10 = v6376;

    // 0x14014ff8b: imul r10, r8
    r10 = t183;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6384;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t184;

    // 0x14014ff96: mov rcx, r10
    rcx = v6384;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t185;

    // 0x14014ff9d: shr rbx, cl
    rbx = t186;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6298;

    // 0x14014ffa3: xor rbx, r10
    rbx = t187;

    // 0x14014ffa6: imul rbx, r8
    rbx = t188;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t189;

    // 0x14014ffb1: or rax, r9
    rax = v6272;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t190;

    // 0x14014ffc9: neg rcx
    rcx = t191;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t192;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t193;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t194;

    // 0x14014fff8: imul rdx, rbx
    rdx = t195;

    // 0x140150003: sub r9, rdx
    r9 = t196;

    // 0x140150006: mov rdx, rax
    rdx = v6440;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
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
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x140499c7c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141442b92: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141442ba3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410bc956: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410bc982: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa20e4049f35cd00;

    // 0x1410bc98b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1410bc997: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x1410bc9a7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x10110cbc75cd9094;

    // 0x1410bc9ad: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1410bc9be: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x10110cbc75cd9093;

    // 0x1410bc9c8: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2897;

    // 0x1410bc9d5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2910;

    // 0x1410bca0f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xaf0b7dbd235cf487;

    // 0x1410bca22: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xaf0b7dbd235cf488;

    // 0x1410bca9c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t281;
    *(uint8_t*)0x7fff001fedf6 = t282;
    *(uint8_t*)0x7fff001fedf5 = t283;
    *(uint8_t*)0x7fff001fedf4 = t284;
    *(uint8_t*)0x7fff001fedf3 = t285;
    *(uint8_t*)0x7fff001fedf2 = t286;
    *(uint8_t*)0x7fff001fedf1 = t287;
    *(uint64_t*)0x7fff001fedf0 = v3026;

    // 0x1410bcacf: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
    *(uint64_t*)0x7fff001fee20 = v3122;

    // 0x1410bcb12: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3020;

    // 0x1410bcb26: cmp r14, rcx
    *(bytes<0>*)<sym> = t295;

    // 0x1410bcb37: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3332;

    // 0x1410bcb45: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3356;

    // 0x1410bcb70: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3404;

    // 0x1410bcb7b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x2b;
    *(uint8_t*)0x7fff001fedde = 0xd8;
    *(uint8_t*)0x7fff001feddd = 0x34;
    *(uint8_t*)0x7fff001feddc = 0x15;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0x2f;
    *(uint8_t*)0x7fff001fedd9 = 0x8c;
    *(uint64_t*)0x7fff001fedd8 = v3419;

    // 0x1410bcb84: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t296;
    *(uint8_t*)0x7fff001fedc6 = t297;
    *(uint8_t*)0x7fff001fedc5 = t298;
    *(uint8_t*)0x7fff001fedc4 = t299;
    *(uint8_t*)0x7fff001fedc3 = t300;
    *(uint8_t*)0x7fff001fedc2 = t301;
    *(uint8_t*)0x7fff001fedc1 = t302;
    *(uint64_t*)0x7fff001fedc0 = v3432;

    // 0x1410bcb8d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t303;
    *(uint8_t*)0x7fff001feda6 = t304;
    *(uint8_t*)0x7fff001feda5 = t305;
    *(uint8_t*)0x7fff001feda4 = t306;
    *(uint8_t*)0x7fff001feda3 = t307;
    *(uint8_t*)0x7fff001feda2 = t308;
    *(uint8_t*)0x7fff001feda1 = t309;
    *(uint64_t*)0x7fff001feda0 = v3445;

    // 0x1410bcba9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t310;
    *(uint8_t*)0x7fff001fed8e = t311;
    *(uint8_t*)0x7fff001fed8d = t312;
    *(uint8_t*)0x7fff001fed8c = t313;
    *(uint8_t*)0x7fff001fed8b = t314;
    *(uint8_t*)0x7fff001fed8a = t315;
    *(uint8_t*)0x7fff001fed89 = t316;
    *(uint64_t*)0x7fff001fed88 = v3462;

    // 0x1410bcbb8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t317;
    *(uint8_t*)0x7fff001fedae = t318;
    *(uint8_t*)0x7fff001fedad = t319;
    *(uint8_t*)0x7fff001fedac = t320;
    *(uint8_t*)0x7fff001fedab = t321;
    *(uint8_t*)0x7fff001fedaa = t322;
    *(uint8_t*)0x7fff001feda9 = t323;
    *(uint64_t*)0x7fff001feda8 = v3475;

    // 0x1410bcbc7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t324;
    *(uint8_t*)0x7fff001fed86 = t325;
    *(uint8_t*)0x7fff001fed85 = t326;
    *(uint8_t*)0x7fff001fed84 = t327;
    *(uint8_t*)0x7fff001fed83 = t328;
    *(uint8_t*)0x7fff001fed82 = t329;
    *(uint8_t*)0x7fff001fed81 = t330;
    *(uint64_t*)0x7fff001fed80 = v3488;

    // 0x1410bcbd8: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1410bcbe0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3514;

    // 0x1410bcc1e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3578;

    // 0x1410bcd1a: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3845;

    // 0x1410bcdf1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v4102;

    // 0x1410bce44: cmp r13, rax
    *(bytes<0>*)<sym> = t338;

    // 0x1410bce4f: and eax, edi
    *(bytes<0>*)<sym> = t339;

    // 0x1410bce54: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t340;
    *(uint8_t*)0x7fff001fedd6 = t341;
    *(uint8_t*)0x7fff001fedd5 = t342;
    *(uint8_t*)0x7fff001fedd4 = t343;
    *(uint8_t*)0x7fff001fedd3 = t344;
    *(uint8_t*)0x7fff001fedd2 = t345;
    *(uint8_t*)0x7fff001fedd1 = t346;
    *(uint64_t*)0x7fff001fedd0 = v4219;

    // 0x1410bcf0d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4434;

    // 0x1410bcf6a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28b0a19aec90904a;

    // 0x1410bcf9d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4603;

    // 0x1410bd083: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4883;

    // 0x1410bd0ce: cmp r14, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x1410bd0e3: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4990;

    // 0x1410bd17b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5201;

    // 0x1410bd1bf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
    *(uint64_t*)0x7fff001fee20 = v5278;

    // 0x1410bd288: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v5533;

    // 0x1410bd28c: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5523;

    // 0x1410bd2ac: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v5580;

    // 0x1410bd2e3: or r15d, r9d
    *(bytes<0>*)<sym> = t369;

    // 0x1410bd2e6: cmp rax, rdx
    *(bytes<0>*)<sym> = v5633;

    // 0x1410bd2e9: adc ebx, r9d
    *(bytes<0>*)<sym> = t370;

    // 0x1410bd2ef: cmp rax, rcx
    *(bytes<0>*)<sym> = v5633;

    // 0x1410bd2f2: sbb ebx, r15d
    *(bytes<0>*)<sym> = t371;

    // 0x1410bd2fc: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5705;

    // 0x1410bd319: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v5746;

    // 0x1410bd339: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5781;

    // 0x1410bd3d5: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v5964;

    // 0x1410bd3ea: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5985;

    // 0x14045c44b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14045c450;

    // 0x14045c458: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14045c45c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t386;
    *(uint8_t*)0x7fff001feff6 = t387;
    *(uint8_t*)0x7fff001feff5 = t388;
    *(uint8_t*)0x7fff001feff4 = t389;
    *(uint8_t*)0x7fff001feff3 = t390;
    *(uint8_t*)0x7fff001feff2 = t391;
    *(uint8_t*)0x7fff001feff1 = t392;
    *(uint64_t*)0x7fff001feff0 = v6254;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t393;
    *(uint8_t*)0x7fff001fefee = t394;
    *(uint8_t*)0x7fff001fefed = t395;
    *(uint8_t*)0x7fff001fefec = t396;
    *(uint8_t*)0x7fff001fefeb = t397;
    *(uint8_t*)0x7fff001fefea = t398;
    *(uint8_t*)0x7fff001fefe9 = t399;
    *(uint64_t*)0x7fff001fefe8 = v6262;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t400;
    *(uint8_t*)0x7fff001fefe6 = t401;
    *(uint8_t*)0x7fff001fefe5 = t402;
    *(uint8_t*)0x7fff001fefe4 = t403;
    *(uint8_t*)0x7fff001fefe3 = t404;
    *(uint8_t*)0x7fff001fefe2 = t405;
    *(uint8_t*)0x7fff001fefe1 = t406;
    *(uint64_t*)0x7fff001fefe0 = v6294;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v6292;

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
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;
```
