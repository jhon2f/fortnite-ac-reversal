# Devirtualized pseudocode — chain driver_140455783

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140455783` |
| seed | `0x7953073f0f210cf8` |
| insns_emulated | `4000` |
| expected_insns | `828` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8664741a6601f4b1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 829 |
| raw mem_writes | 7178 |
| stmts after lifting | 8007 |
| constant-only writes before fold | 7201 |
| constant-only writes after fold  | 7201 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 6616 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x8664741a6601dca7
   rcx = 0x317b0f030494ef61
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8664741a6601f4b3
```

## CSE common sub-expressions

```
    t1 = (v2948 ^ v2946)
    t2 = (v2950 * v2946)
    t3 = (v2961 >> 0x3c)
    t4 = (v2987 >> 0x6)
    t5 = zext<?>(v2998)
    t6 = (v2991 >> (zext<64>(extract<7:0>(v2963)) & 0x3f))
    t7 = (v3010 ^ v3008)
    t8 = (v3012 * v3008)
    t9 = (v3023 >> 0x3c)
   t10 = (v3032 >> 0x6)
   t11 = zext<?>(v3043)
   t12 = (v3036 >> (zext<64>(extract<7:0>(v3025)) & 0x3f))
   t13 = (v3001 ^ v2957)
   t14 = (v3053 * v2946)
   t15 = (v3046 ^ v3019)
   t16 = (v3064 * v3008)
   t17 = (v3071 ^ v3060)
   t18 = (v3095 ^ v3082)
   t19 = (v3097 * v3082)
   t20 = (v3108 >> 0x3c)
   t21 = (v3117 >> 0x6)
   t22 = zext<?>(v3132)
   t23 = (v3125 >> (zext<64>(extract<7:0>(v3110)) & 0x3f))
   t24 = (v3142 ^ v3075)
   t25 = (v3135 ^ v3104)
   t26 = (v3151 * v3082)
   t27 = (v3158 ^ v3060)
   t28 = (v3180 ^ v3162)
   t29 = (v3182 | v3144)
   t30 = concat(0x9d6e273aeeed38, ((v3194 == 1) ? 0x1 : 0x0))
   t31 = (v2848 ^ v3198)
   t32 = (v3200 * v3198)
   t33 = (v3211 >> 0x3c)
   t34 = (v3220 >> 0x6)
   t35 = zext<?>(v3231)
   t36 = (v3224 >> (zext<64>(extract<7:0>(v3213)) & 0x3f))
   t37 = (v3234 ^ v3207)
   t38 = (v3241 * v3198)
   t39 = (v3255 ^ v3060)
   t40 = concat(0x0, ((v3274 == 1) ? 0x1 : 0x0))
   t41 = (v3543 - v3690)
   t42 = (v3706 + v3698)
   t43 = (v3824 ^ v3820)
   t44 = (v3826 * v3820)
   t45 = (v3837 >> 0x3c)
   t46 = (v3863 >> 0x20)
   t47 = zext<?>(v3874)
   t48 = (v3867 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
   t49 = (v3877 ^ v3833)
   t50 = (v3884 * v3820)
   t51 = (v3897 ^ v3895)
   t52 = (v3899 * v3895)
   t53 = (v3910 >> 0x3c)
   t54 = (v3919 >> 0x20)
   t55 = zext<?>(v3930)
   t56 = (v3923 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t57 = (v3933 ^ v3906)
   t58 = (v3940 * v3895)
   t59 = (v3891 ^ v3947)
   t60 = (v3958 + v3951)
   t61 = (v3970 ^ v3968)
   t62 = (v3972 * v3968)
   t63 = (v3983 >> 0x3c)
   t64 = (v3992 >> 0x20)
   t65 = zext<?>(v4003)
   t66 = (v3996 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t67 = (v4006 ^ v3979)
   t68 = (v4013 * v3968)
   t69 = (v4020 ^ v3947)
   t70 = (v4031 ^ v4024)
   t71 = (v4042 ^ v4040)
   t72 = (v4044 * v4040)
   t73 = (v4055 >> 0x3c)
   t74 = (v4064 >> 0x20)
   t75 = zext<?>(v4075)
   t76 = (v4068 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t77 = (v4078 ^ v4051)
   t78 = (v4085 * v4040)
   t79 = (v4092 ^ v3947)
   t80 = (v4103 ^ v4096)
   t81 = (v4105 | v4033)
   t82 = concat(0x0, ((v4124 == 1) ? 0x1 : 0x0))
   t83 = (v4130 ^ v4128)
   t84 = (v4132 * v4128)
   t85 = (v4143 >> 0x3c)
   t86 = (v4152 >> 0x20)
   t87 = zext<?>(v4163)
   t88 = (v4156 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t89 = (v4166 ^ v4139)
   t90 = (v4173 * v4128)
   t91 = (v4180 ^ v3947)
   t92 = concat(0x0, ((v4206 == 1) ? 0x1 : 0x0))
   t93 = (v4212 ^ v4210)
   t94 = (v4214 * v4210)
   t95 = (v4225 >> 0x3c)
   t96 = (v4251 >> 0x2a)
   t97 = zext<?>(v4262)
   t98 = (v4255 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t99 = zext<?>(v4272)
  t100 = (v4295 ^ v4293)
  t101 = (v4297 * v4293)
  t102 = (v4308 >> 0x3c)
  t103 = (v4317 >> 0x2a)
  t104 = zext<?>(v4328)
  t105 = (v4321 >> (zext<64>(extract<7:0>(v4310)) & 0x3f))
  t106 = (v4265 ^ v4221)
  t107 = (v4338 * v4210)
  t108 = (v4331 ^ v4304)
  t109 = (v4349 * v4293)
  t110 = (v4345 ^ v4356)
  t111 = (v4369 ^ v4367)
  t112 = (v4371 * v4367)
  t113 = (v4382 >> 0x3c)
  t114 = (v4391 >> 0x2a)
  t115 = zext<?>(v4402)
  t116 = (v4395 >> (zext<64>(extract<7:0>(v4384)) & 0x3f))
  t117 = (v4412 ^ v4360)
  t118 = (v4405 ^ v4378)
  t119 = (v4421 * v4367)
  t120 = (v4428 ^ v4356)
  t121 = (v4439 ^ v4432)
  t122 = (v3960 * v4280)
  t123 = (v4463 - v4448)
  t124 = (v4441 | v4414)
  t125 = concat(extract<63:8>(v4490), ((v4495 == 1) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v4490), 0x0)
  t127 = (v4508 ^ v4506)
  t128 = (v4512 * v4506)
  t129 = (v4523 >> 0x3c)
  t130 = (v4532 >> 0x2a)
  t131 = zext<?>(v4543)
  t132 = (v4536 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
  t133 = (v4546 ^ v4519)
  t134 = (v4553 * v4506)
  t135 = (v4560 ^ v4356)
  t136 = concat(0x0, ((v4579 == 1) ? 0x1 : 0x0))
  t137 = (v4609 ^ v4607)
  t138 = (v4611 * v4607)
  t139 = (v4622 >> 0x3c)
  t140 = (v4631 >> 0x2a)
  t141 = zext<?>(v4642)
  t142 = (v4635 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
  t143 = (v4645 ^ v4618)
  t144 = (v4652 * v4607)
  t145 = (v4659 ^ v4356)
  t146 = (v4689 - v4681)
  t147 = (v4699 + v4691)
  t148 = (v4725 ^ v4721)
  t149 = (v4727 * v4721)
  t150 = (v4738 >> 0x3c)
  t151 = (v4764 >> 0x3e)
  t152 = zext<?>(v4775)
  t153 = (v4768 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
  t154 = (v4778 ^ v4734)
  t155 = (v4794 ^ v4792)
  t156 = (v4798 * v4792)
  t157 = (v4809 >> 0x3c)
  t158 = (v4818 >> 0x3e)
  t159 = zext<?>(v4829)
  t160 = (v4822 >> (zext<64>(extract<7:0>(v4811)) & 0x3f))
  t161 = (v4785 * v4721)
  t162 = (v4832 ^ v4805)
  t163 = (v4843 * v4792)
  t164 = (v4839 ^ v4850)
  t165 = (v4863 ^ v4861)
  t166 = (v4867 * v4861)
  t167 = (v4878 >> 0x3c)
  t168 = (v4887 >> 0x3e)
  t169 = zext<?>(v4898)
  t170 = (v4891 >> (zext<64>(extract<7:0>(v4880)) & 0x3f))
  t171 = (v4908 ^ v4854)
  t172 = (v4901 ^ v4874)
  t173 = (v4917 * v4861)
  t174 = (v4924 ^ v4850)
  t175 = (v4935 ^ v4928)
  t176 = (v4966 - v4713)
  t177 = (v4937 | v4910)
  t178 = concat(extract<63:8>(v4995), ((v5000 == 1) ? 0x1 : 0x0))
  t179 = concat(extract<63:8>(v4995), 0x0)
  t180 = (v5013 ^ v5011)
  t181 = (v5015 * v5011)
  t182 = (v5026 >> 0x3c)
  t183 = (v5035 >> 0x3e)
  t184 = zext<?>(v5046)
  t185 = (v5039 >> (zext<64>(extract<7:0>(v5028)) & 0x3f))
  t186 = (v5049 ^ v5022)
  t187 = (v5056 * v5011)
  t188 = (v5063 ^ v4850)
  t189 = concat(0x0, ((v5082 == 1) ? 0x1 : 0x0))
  t190 = (v5101 ^ v5099)
  t191 = (v5103 * v5099)
  t192 = (v5114 >> 0x3c)
  t193 = (v5123 >> 0x3e)
  t194 = zext<?>(v5134)
  t195 = (v5127 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
  t196 = (v5137 ^ v5110)
  t197 = (v5144 * v5099)
  t198 = (v5151 ^ v4850)
  t199 = (v5155 - v4713)
  t200 = (v5180 ^ v5178)
  t201 = (v5182 * v5178)
  t202 = (v5193 >> 0x3c)
  t203 = concat(extract<63:8>(v5135), 0x86)
  t204 = (v5202 >> 0x6)
  t205 = zext<?>(v5213)
  t206 = (v5206 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
  t207 = (v5223 + v5170)
  t208 = (v5216 ^ v5189)
  t209 = (v5233 * v5178)
  t210 = (v5240 ^ v3060)
  t211 = (v5310 - v4713)
  t212 = (v5344 + v5336)
  t213 = (v4713 + v3452)
  t214 = (v5386 + v5378)
  t215 = (v5937 - v5930)
  t216 = (v5989 * v5991)
  t217 = (v5991 - v5981)
  t218 = (v5997 + v6005)
  t219 = (v5993 - v5981)
  t220 = (v6036 + v6005)
  t221 = (v6162 - v6155)
  t222 = (v6377 - v6370)
  t223 = (v6410 + v4663)
  t224 = (v6480 + v6472)
  t225 = (v6541 * v6543)
  t226 = (v6549 * v6543)
  t227 = (v6555 + v6551)
  t228 = (v6569 + v6577)
  t229 = (v6585 + v6593)
  t230 = (v6609 + v6601)
  t231 = (v6593 + v6623)
  t232 = (v6643 + v6577)
  t233 = (v6545 + v3504)
  t234 = (v6711 + v5402)
  t235 = (v6727 + v6719)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<31:0>(v2963)
  t321 = extract<31:0>(v3025)
  t322 = extract<63:56>(v2848)
  t323 = extract<55:48>(v2848)
  t324 = extract<47:40>(v2848)
  t325 = extract<39:32>(v2848)
  t326 = extract<31:24>(v2848)
  t327 = extract<23:16>(v2848)
  t328 = extract<15:8>(v2848)
  t329 = extract<31:0>(v3110)
  t330 = extract<63:56>(v3060)
  t331 = extract<55:48>(v3060)
  t332 = extract<47:40>(v3060)
  t333 = extract<39:32>(v3060)
  t334 = extract<31:24>(v3060)
  t335 = extract<23:16>(v3060)
  t336 = extract<15:8>(v3060)
  t337 = extract<31:0>(v3213)
  t338 = (v3259 - v3266)
  t339 = extract<63:56>(v3385)
  t340 = extract<55:48>(v3385)
  t341 = extract<47:40>(v3385)
  t342 = extract<39:32>(v3385)
  t343 = extract<31:24>(v3385)
  t344 = extract<23:16>(v3385)
  t345 = extract<15:8>(v3385)
  t346 = extract<63:56>(v3465)
  t347 = extract<55:48>(v3465)
  t348 = extract<47:40>(v3465)
  t349 = extract<39:32>(v3465)
  t350 = extract<31:24>(v3465)
  t351 = extract<23:16>(v3465)
  t352 = extract<15:8>(v3465)
  t353 = extract<63:56>(v3478)
  t354 = extract<55:48>(v3478)
  t355 = extract<47:40>(v3478)
  t356 = extract<39:32>(v3478)
  t357 = extract<31:24>(v3478)
  t358 = extract<23:16>(v3478)
  t359 = extract<15:8>(v3478)
  t360 = extract<63:56>(v3491)
  t361 = extract<55:48>(v3491)
  t362 = extract<47:40>(v3491)
  t363 = extract<39:32>(v3491)
  t364 = extract<31:24>(v3491)
  t365 = extract<23:16>(v3491)
  t366 = extract<15:8>(v3491)
  t367 = extract<63:56>(v3517)
  t368 = extract<55:48>(v3517)
  t369 = extract<47:40>(v3517)
  t370 = extract<39:32>(v3517)
  t371 = extract<31:24>(v3517)
  t372 = extract<23:16>(v3517)
  t373 = extract<15:8>(v3517)
  t374 = extract<63:56>(v3545)
  t375 = extract<55:48>(v3545)
  t376 = extract<47:40>(v3545)
  t377 = extract<39:32>(v3545)
  t378 = extract<31:24>(v3545)
  t379 = extract<23:16>(v3545)
  t380 = extract<15:8>(v3545)
  t381 = extract<31:0>(v3839)
  t382 = extract<31:0>(v3912)
  t383 = extract<31:0>(v3985)
  t384 = extract<31:0>(v4057)
  t385 = extract<31:0>(v4145)
  t386 = (v4184 - v4191)
  t387 = extract<31:0>(v4227)
  t388 = (extract<31:0>(v4208) & extract<31:0>(v4126))
  t389 = extract<63:56>(v4273)
  t390 = extract<55:48>(v4273)
  t391 = extract<47:40>(v4273)
  t392 = extract<39:32>(v4273)
  t393 = extract<31:24>(v4272)
  t394 = extract<23:16>(v4272)
  t395 = extract<15:8>(v4272)
  t396 = extract<31:0>(v4310)
  t397 = extract<31:0>(v4384)
  t398 = extract<31:0>(v4525)
  t399 = (v4564 - v4571)
  t400 = extract<31:0>(v4624)
  t401 = extract<63:56>(v4663)
  t402 = extract<55:48>(v4663)
  t403 = extract<47:40>(v4663)
  t404 = extract<39:32>(v4663)
  t405 = extract<31:24>(v4663)
  t406 = extract<23:16>(v4663)
  t407 = extract<15:8>(v4663)
  t408 = extract<31:0>(v4740)
  t409 = extract<31:0>(v4811)
  t410 = extract<31:0>(v4880)
  t411 = extract<31:0>(v5028)
  t412 = (v5067 - v5074)
  t413 = extract<31:0>(v5116)
  t414 = extract<31:0>(v5195)
  t415 = extract<63:56>(v5402)
  t416 = extract<55:48>(v5402)
  t417 = extract<47:40>(v5402)
  t418 = extract<39:32>(v5402)
  t419 = extract<31:24>(v5402)
  t420 = extract<23:16>(v5402)
  t421 = extract<15:8>(v5402)
  t422 = extract<63:56>(v5878)
  t423 = extract<55:48>(v5878)
  t424 = extract<47:40>(v5878)
  t425 = extract<39:32>(v5878)
  t426 = extract<31:24>(v5878)
  t427 = extract<23:16>(v5878)
  t428 = extract<15:8>(v5878)
  t429 = extract<63:56>(v6123)
  t430 = extract<55:48>(v6123)
  t431 = extract<47:40>(v6123)
  t432 = extract<39:32>(v6123)
  t433 = extract<31:24>(v6123)
  t434 = extract<23:16>(v6123)
  t435 = extract<15:8>(v6123)
  t436 = extract<63:56>(v6338)
  t437 = extract<55:48>(v6338)
  t438 = extract<47:40>(v6338)
  t439 = extract<39:32>(v6338)
  t440 = extract<31:24>(v6338)
  t441 = extract<23:16>(v6338)
  t442 = extract<15:8>(v6338)
  t443 = extract<63:56>(v6785)
  t444 = extract<55:48>(v6785)
  t445 = extract<47:40>(v6785)
  t446 = extract<39:32>(v6785)
  t447 = extract<31:24>(v6785)
  t448 = extract<23:16>(v6785)
  t449 = extract<15:8>(v6785)
  t450 = extract<63:56>(v6817)
  t451 = extract<55:48>(v6817)
  t452 = extract<47:40>(v6817)
  t453 = extract<39:32>(v6817)
  t454 = extract<31:24>(v6817)
  t455 = extract<23:16>(v6817)
  t456 = extract<15:8>(v6817)
  t457 = extract<63:56>(v6815)
  t458 = extract<55:48>(v6815)
  t459 = extract<47:40>(v6815)
  t460 = extract<39:32>(v6815)
  t461 = extract<31:24>(v6815)
  t462 = extract<23:16>(v6815)
  t463 = extract<15:8>(v6815)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14291d814: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14269a82d: mov rbp, rsp
    rbp = v2770;

    // 0x14269a837: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14269a843: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14269a86a: mov r9, rcx
    r9 = v2833;

    // 0x14269a871: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14269a883: mov rax, r11
    rax = v2852;

    // 0x14269a89d: add rdi, rcx
    rdi = v2884;

    // 0x14269a8aa: mov r9, rdx
    r9 = v2805;

    // 0x14269a8d4: mov r14, rsi
    r14 = v2848;

    // 0x14269a8d7: xor r14, r10
    r14 = t1;

    // 0x14269a8da: imul r14, r10
    r14 = t2;

    // 0x14269a8de: mov rdx, r14
    rdx = v2957;

    // 0x14269a8e1: shr rdx, 0x3c
    rdx = t3;

    // 0x14269a8ee: mov rax, r14
    rax = v2957;

    // 0x14269a8f3: shr rax, cl
    rax = t4;

    // 0x14269a8f6: mov ecx, edx
    rcx = t5;

    // 0x14269a8f8: shr rax, cl
    rax = t6;

    // 0x14269a905: mov r13, rsi
    r13 = v2848;

    // 0x14269a908: xor r13, r8
    r13 = t7;

    // 0x14269a90b: imul r13, r8
    r13 = t8;

    // 0x14269a90f: mov rdx, r13
    rdx = v3019;

    // 0x14269a912: shr rdx, 0x3c
    rdx = t9;

    // 0x14269a916: mov r15, r13
    r15 = v3019;

    // 0x14269a91b: shr r15, cl
    r15 = t10;

    // 0x14269a91e: mov ecx, edx
    rcx = t11;

    // 0x14269a920: shr r15, cl
    r15 = t12;

    // 0x14269a923: xor rax, r14
    rax = t13;

    // 0x14269a926: imul rax, r10
    rax = t14;

    // 0x14269a92a: xor r15, r13
    r15 = t15;

    // 0x14269a92d: imul r15, r8
    r15 = t16;

    // 0x14269a931: xor r15, rax
    r15 = t17;

    // 0x14269a942: mov r10, rsi
    r10 = v2848;

    // 0x14269a945: xor r10, r8
    r10 = t18;

    // 0x14269a948: imul r10, r8
    r10 = t19;

    // 0x14269a94c: mov rdx, r10
    rdx = v3104;

    // 0x14269a94f: shr rdx, 0x3c
    rdx = t20;

    // 0x14269a953: mov r14, r10
    r14 = v3104;

    // 0x14269a95b: shr r14, cl
    r14 = t21;

    // 0x14269a95e: mov ecx, edx
    rcx = t22;

    // 0x14269a960: shr r14, cl
    r14 = t23;

    // 0x14269a96d: xor rcx, r15
    rcx = t24;

    // 0x14269a970: xor r14, r10
    r14 = t25;

    // 0x14269a973: imul r14, r8
    r14 = t26;

    // 0x14269a977: xor r14, rax
    r14 = t27;

    // 0x14269a988: xor rdx, r14
    rdx = t28;

    // 0x14269a98b: or rdx, rcx
    rdx = t29;

    // 0x14269a98e: sete r8b
    r8 = t30;

    // 0x14269a99c: xor rsi, r10
    rsi = t31;

    // 0x14269a99f: imul rsi, r10
    rsi = t32;

    // 0x14269a9a3: mov rdx, rsi
    rdx = v3207;

    // 0x14269a9a6: shr rdx, 0x3c
    rdx = t33;

    // 0x14269a9aa: mov r15, rsi
    r15 = v3207;

    // 0x14269a9af: shr r15, cl
    r15 = t34;

    // 0x14269a9b2: mov ecx, edx
    rcx = t35;

    // 0x14269a9b4: shr r15, cl
    r15 = t36;

    // 0x14269a9b7: xor r15, rsi
    r15 = t37;

    // 0x14269a9be: imul r15, r10
    r15 = t38;

    // 0x14269a9c2: xor r15, rax
    r15 = t39;

    // 0x14269a9dd: sete r10b
    r10 = t40;

    // 0x14269a9f5: or rdx, r10
    rdx = v3313;

    // 0x14269aa09: imul rcx, rdx
    rcx = v3338;

    // 0x14269aa1a: mov r8, rdx
    r8 = v3346;

    // 0x14269aa2a: mov rdx, r11
    rdx = v2852;

    // 0x14269aa3d: imul r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x14269aa4d: mov r14, r10
    r14 = v3377;

    // 0x14269aa75: mov r13, r9
    r13 = v2902;

    // 0x14269aa7c: mov rax, r12
    rax = v2673;

    // 0x14269aa86: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x14269aa8e: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x14269aa97: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x14269aaa3: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14269aaac: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x14269aabb: mov rbx, qword ptr [rax + 0xe8]
    rbx = v2051;

    // 0x14269aac9: mov r9, qword ptr [rax + 0xf0]
    r9 = v2406;

    // 0x14269aad4: mov rbx, qword ptr [rax + 0xf8]
    rbx = v2053;

    // 0x14269aadb: mov r15, qword ptr [rax + 0x170]
    r15 = v2049;

    // 0x14269ab0e: sub rdi, r14
    rdi = v3582;

    // 0x14269ab1e: sub r10, r14
    r10 = v3377;

    // 0x14269ab21: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x14269ab28: add rcx, r14
    rcx = v3618;

    // 0x14269ab2b: mov r9, r8
    r9 = v3437;

    // 0x14269ab36: sub r10, r15
    r10 = v3608;

    // 0x14269ab39: add rcx, r15
    rcx = v3626;

    // 0x14269ab3c: mov r8, qword ptr [rbp - 8]
    r8 = v2933;

    // 0x14269ab44: add rcx, r10
    rcx = v3659;

    // 0x14269ab57: sub rbx, rdi
    rbx = t41;

    // 0x14269ab64: add r10, rbx
    r10 = t42;

    // 0x14269ab78: add rbx, r10
    rbx = v3718;

    // 0x14269ab96: mov r12, r13
    r12 = v3435;

    // 0x14269abaf: imul rdx, rcx
    rdx = v3772;

    // 0x14269abca: mov r11, qword ptr [rbp - 0x38]
    r11 = v2848;

    // 0x14269abce: mov r10, r11
    r10 = v3822;

    // 0x14269abd1: xor r10, rsi
    r10 = t43;

    // 0x14269abd4: imul r10, rsi
    r10 = t44;

    // 0x14269abd8: mov rdi, r10
    rdi = v3833;

    // 0x14269abdb: shr rdi, 0x3c
    rdi = t45;

    // 0x14269abe8: mov rbx, r10
    rbx = v3833;

    // 0x14269abed: shr rbx, cl
    rbx = t46;

    // 0x14269abf0: mov ecx, edi
    rcx = t47;

    // 0x14269abf2: shr rbx, cl
    rbx = t48;

    // 0x14269abf5: xor rbx, r10
    rbx = t49;

    // 0x14269abf8: imul rbx, rsi
    rbx = t50;

    // 0x14269ac06: mov r14, r11
    r14 = v3822;

    // 0x14269ac09: xor r14, rsi
    r14 = t51;

    // 0x14269ac0c: imul r14, rsi
    r14 = t52;

    // 0x14269ac10: mov rdi, r14
    rdi = v3906;

    // 0x14269ac13: shr rdi, 0x3c
    rdi = t53;

    // 0x14269ac17: mov r10, r14
    r10 = v3906;

    // 0x14269ac1c: shr r10, cl
    r10 = t54;

    // 0x14269ac1f: mov ecx, edi
    rcx = t55;

    // 0x14269ac21: shr r10, cl
    r10 = t56;

    // 0x14269ac24: xor r10, r14
    r10 = t57;

    // 0x14269ac27: imul r10, rsi
    r10 = t58;

    // 0x14269ac2b: xor rbx, r10
    rbx = t59;

    // 0x14269ac38: add r8, rbx
    r8 = t60;

    // 0x14269ac45: mov r14, r11
    r14 = v3822;

    // 0x14269ac48: xor r14, rbx
    r14 = t61;

    // 0x14269ac4b: imul r14, rbx
    r14 = t62;

    // 0x14269ac4f: mov rdi, r14
    rdi = v3979;

    // 0x14269ac52: shr rdi, 0x3c
    rdi = t63;

    // 0x14269ac56: mov r15, r14
    r15 = v3979;

    // 0x14269ac5b: shr r15, cl
    r15 = t64;

    // 0x14269ac5e: mov ecx, edi
    rcx = t65;

    // 0x14269ac60: shr r15, cl
    r15 = t66;

    // 0x14269ac63: xor r15, r14
    r15 = t67;

    // 0x14269ac66: imul r15, rbx
    r15 = t68;

    // 0x14269ac6a: xor r15, r10
    r15 = t69;

    // 0x14269ac77: xor r14, r15
    r14 = t70;

    // 0x14269ac84: mov r15, r11
    r15 = v3822;

    // 0x14269ac87: xor r15, rbx
    r15 = t71;

    // 0x14269ac8a: imul r15, rbx
    r15 = t72;

    // 0x14269ac8e: mov rdi, r15
    rdi = v4051;

    // 0x14269ac91: shr rdi, 0x3c
    rdi = t73;

    // 0x14269ac95: mov r13, r15
    r13 = v4051;

    // 0x14269ac9a: shr r13, cl
    r13 = t74;

    // 0x14269ac9d: mov ecx, edi
    rcx = t75;

    // 0x14269ac9f: shr r13, cl
    r13 = t76;

    // 0x14269aca2: xor r13, r15
    r13 = t77;

    // 0x14269aca5: imul r13, rbx
    r13 = t78;

    // 0x14269aca9: xor r13, r10
    r13 = t79;

    // 0x14269acb6: xor rcx, r13
    rcx = t80;

    // 0x14269acbb: or rcx, r14
    rcx = t81;

    // 0x14269acbe: sete bl
    rbx = t82;

    // 0x14269accb: mov r15, r11
    r15 = v3822;

    // 0x14269acce: xor r15, r14
    r15 = t83;

    // 0x14269acd1: imul r15, r14
    r15 = t84;

    // 0x14269acd5: mov rdi, r15
    rdi = v4139;

    // 0x14269acd8: shr rdi, 0x3c
    rdi = t85;

    // 0x14269acdc: mov r13, r15
    r13 = v4139;

    // 0x14269ace1: shr r13, cl
    r13 = t86;

    // 0x14269ace4: mov ecx, edi
    rcx = t87;

    // 0x14269ace6: shr r13, cl
    r13 = t88;

    // 0x14269ace9: xor r13, r15
    r13 = t89;

    // 0x14269acec: imul r13, r14
    r13 = t90;

    // 0x14269acf0: xor r13, r10
    r13 = t91;

    // 0x14269ad02: sete al
    rax = t92;

    // 0x14269ad0f: mov r13, r11
    r13 = v3822;

    // 0x14269ad12: xor r13, r14
    r13 = t93;

    // 0x14269ad15: imul r13, r14
    r13 = t94;

    // 0x14269ad19: mov rdi, r13
    rdi = v4221;

    // 0x14269ad1c: shr rdi, 0x3c
    rdi = t95;

    // 0x14269ad29: mov r15, r13
    r15 = v4221;

    // 0x14269ad2e: shr r15, cl
    r15 = t96;

    // 0x14269ad31: mov ecx, edi
    rcx = t97;

    // 0x14269ad33: shr r15, cl
    r15 = t98;

    // 0x14269ad36: and eax, ebx
    rax = t99;

    // 0x14269ad38: mov r9, rax
    r9 = v4273;

    // 0x14269ad4c: mov rdi, r11
    rdi = v3822;

    // 0x14269ad4f: xor rdi, rbx
    rdi = t100;

    // 0x14269ad52: imul rdi, rbx
    rdi = t101;

    // 0x14269ad56: mov rax, rdi
    rax = v4304;

    // 0x14269ad59: shr rax, 0x3c
    rax = t102;

    // 0x14269ad5d: mov r10, rdi
    r10 = v4304;

    // 0x14269ad62: shr r10, cl
    r10 = t103;

    // 0x14269ad65: mov ecx, eax
    rcx = t104;

    // 0x14269ad67: shr r10, cl
    r10 = t105;

    // 0x14269ad6a: xor r15, r13
    r15 = t106;

    // 0x14269ad6d: imul r15, r14
    r15 = t107;

    // 0x14269ad71: xor r10, rdi
    r10 = t108;

    // 0x14269ad74: imul r10, rbx
    r10 = t109;

    // 0x14269ad78: xor r15, r10
    r15 = t110;

    // 0x14269ad85: mov rbx, r11
    rbx = v3822;

    // 0x14269ad88: xor rbx, rax
    rbx = t111;

    // 0x14269ad8b: imul rbx, rax
    rbx = t112;

    // 0x14269ad8f: mov rdi, rbx
    rdi = v4378;

    // 0x14269ad92: shr rdi, 0x3c
    rdi = t113;

    // 0x14269ad96: mov r14, rbx
    r14 = v4378;

    // 0x14269ad9b: shr r14, cl
    r14 = t114;

    // 0x14269ad9e: mov ecx, edi
    rcx = t115;

    // 0x14269ada0: shr r14, cl
    r14 = t116;

    // 0x14269adad: xor rcx, r15
    rcx = t117;

    // 0x14269adb0: xor r14, rbx
    r14 = t118;

    // 0x14269adb3: imul r14, rax
    r14 = t119;

    // 0x14269adb7: xor r14, r10
    r14 = t120;

    // 0x14269adc4: xor rax, r14
    rax = t121;

    // 0x14269adc7: imul r8, r9
    r8 = t122;

    // 0x14269adcb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2833;

    // 0x14269adde: sub r15, r8
    r15 = t123;

    // 0x14269adec: or rax, rcx
    rax = t124;

    // 0x14269adef: sete al
    rax = t125;

    // 0x14269adf2: and al, dil
    rax = t126;

    // 0x14269adff: mov rbx, r11
    rbx = v3822;

    // 0x14269ae02: mov rsi, r11
    rsi = v3822;

    // 0x14269ae05: xor rbx, r9
    rbx = t127;

    // 0x14269ae08: imul rbx, r9
    rbx = t128;

    // 0x14269ae0c: mov rdi, rbx
    rdi = v4519;

    // 0x14269ae0f: shr rdi, 0x3c
    rdi = t129;

    // 0x14269ae13: mov r14, rbx
    r14 = v4519;

    // 0x14269ae18: shr r14, cl
    r14 = t130;

    // 0x14269ae1b: mov ecx, edi
    rcx = t131;

    // 0x14269ae1d: shr r14, cl
    r14 = t132;

    // 0x14269ae20: xor r14, rbx
    r14 = t133;

    // 0x14269ae23: imul r14, r9
    r14 = t134;

    // 0x14269ae27: xor r14, r10
    r14 = t135;

    // 0x14269ae3c: sete cl
    rcx = t136;

    // 0x14269ae44: mov r11, rcx
    r11 = v4587;

    // 0x14269ae55: mov r9, rsi
    r9 = v4510;

    // 0x14269ae58: xor r9, rax
    r9 = t137;

    // 0x14269ae5b: imul r9, rax
    r9 = t138;

    // 0x14269ae5f: mov rdi, r9
    rdi = v4618;

    // 0x14269ae62: shr rdi, 0x3c
    rdi = t139;

    // 0x14269ae66: mov rsi, r9
    rsi = v4618;

    // 0x14269ae6b: shr rsi, cl
    rsi = t140;

    // 0x14269ae6e: mov ecx, edi
    rcx = t141;

    // 0x14269ae70: shr rsi, cl
    rsi = t142;

    // 0x14269ae73: xor rsi, r9
    rsi = t143;

    // 0x14269ae76: imul rsi, rax
    rsi = t144;

    // 0x14269ae7a: xor rsi, r10
    rsi = t145;

    // 0x14269ae81: add r15, r8
    r15 = v4448;

    // 0x14269ae84: mov rax, rsi
    rax = v4663;

    // 0x14269ae87: sub rax, r15
    rax = t146;

    // 0x14269ae94: add r9, rax
    r9 = t147;

    // 0x14269ae9b: add r9, r15
    r9 = v4681;

    // 0x14269aea8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3491;

    // 0x14269aeac: mov rax, rsi
    rax = v4723;

    // 0x14269aeaf: xor rax, rbx
    rax = t148;

    // 0x14269aeb2: imul rax, rbx
    rax = t149;

    // 0x14269aeb6: mov rdi, rax
    rdi = v4734;

    // 0x14269aeb9: shr rdi, 0x3c
    rdi = t150;

    // 0x14269aec6: mov r10, rax
    r10 = v4734;

    // 0x14269aecb: shr r10, cl
    r10 = t151;

    // 0x14269aece: mov ecx, edi
    rcx = t152;

    // 0x14269aed0: shr r10, cl
    r10 = t153;

    // 0x14269aed3: xor r10, rax
    r10 = t154;

    // 0x14269aee0: mov r14, rsi
    r14 = v4723;

    // 0x14269aee3: mov r8, rsi
    r8 = v4723;

    // 0x14269aee6: xor r14, rax
    r14 = t155;

    // 0x14269aee9: imul r14, rax
    r14 = t156;

    // 0x14269aeed: mov rdi, r14
    rdi = v4805;

    // 0x14269aef0: shr rdi, 0x3c
    rdi = t157;

    // 0x14269aef4: mov rsi, r14
    rsi = v4805;

    // 0x14269aef9: shr rsi, cl
    rsi = t158;

    // 0x14269aefc: mov ecx, edi
    rcx = t159;

    // 0x14269aefe: shr rsi, cl
    rsi = t160;

    // 0x14269af01: imul r10, rbx
    r10 = t161;

    // 0x14269af05: xor rsi, r14
    rsi = t162;

    // 0x14269af08: imul rsi, rax
    rsi = t163;

    // 0x14269af0c: xor r10, rsi
    r10 = t164;

    // 0x14269af19: mov rbx, r8
    rbx = v4796;

    // 0x14269af1c: mov r11, r8
    r11 = v4796;

    // 0x14269af1f: xor rbx, rax
    rbx = t165;

    // 0x14269af22: imul rbx, rax
    rbx = t166;

    // 0x14269af26: mov rdi, rbx
    rdi = v4874;

    // 0x14269af29: shr rdi, 0x3c
    rdi = t167;

    // 0x14269af2d: mov r14, rbx
    r14 = v4874;

    // 0x14269af32: shr r14, cl
    r14 = t168;

    // 0x14269af35: mov ecx, edi
    rcx = t169;

    // 0x14269af37: shr r14, cl
    r14 = t170;

    // 0x14269af44: xor rcx, r10
    rcx = t171;

    // 0x14269af47: xor r14, rbx
    r14 = t172;

    // 0x14269af4a: imul r14, rax
    r14 = t173;

    // 0x14269af4e: xor r14, rsi
    r14 = t174;

    // 0x14269af5b: xor rax, r14
    rax = t175;

    // 0x14269af65: mov r8, qword ptr [rbp - 0x20]
    r8 = v3437;

    // 0x14269af76: sub r10, r9
    r10 = t176;

    // 0x14269af7d: mov r15, r10
    r15 = v4968;

    // 0x14269af88: or rax, rcx
    rax = t177;

    // 0x14269af8b: sete al
    rax = t178;

    // 0x14269af8e: and al, r8b
    rax = t179;

    // 0x14269af9b: mov rbx, r11
    rbx = v4865;

    // 0x14269af9e: xor rbx, r8
    rbx = t180;

    // 0x14269afa1: imul rbx, r8
    rbx = t181;

    // 0x14269afa5: mov rdi, rbx
    rdi = v5022;

    // 0x14269afa8: shr rdi, 0x3c
    rdi = t182;

    // 0x14269afac: mov r14, rbx
    r14 = v5022;

    // 0x14269afb1: shr r14, cl
    r14 = t183;

    // 0x14269afb4: mov ecx, edi
    rcx = t184;

    // 0x14269afb6: shr r14, cl
    r14 = t185;

    // 0x14269afb9: xor r14, rbx
    r14 = t186;

    // 0x14269afbc: imul r14, r8
    r14 = t187;

    // 0x14269afc0: xor r14, rsi
    r14 = t188;

    // 0x14269afd5: sete cl
    rcx = t189;

    // 0x14269afdd: mov rbx, rcx
    rbx = v5090;

    // 0x14269afea: mov r8, r11
    r8 = v4865;

    // 0x14269afed: xor r8, rax
    r8 = t190;

    // 0x14269aff0: imul r8, rax
    r8 = t191;

    // 0x14269aff4: mov rdi, r8
    rdi = v5110;

    // 0x14269aff7: shr rdi, 0x3c
    rdi = t192;

    // 0x14269affb: mov r14, r8
    r14 = v5110;

    // 0x14269b000: shr r14, cl
    r14 = t193;

    // 0x14269b003: mov ecx, edi
    rcx = t194;

    // 0x14269b005: shr r14, cl
    r14 = t195;

    // 0x14269b008: xor r14, r8
    r14 = t196;

    // 0x14269b00b: imul r14, rax
    r14 = t197;

    // 0x14269b00f: xor r14, rsi
    r14 = t198;

    // 0x14269b012: sub r14, r9
    r14 = t199;

    // 0x14269b015: sub r14, r15
    r14 = v5162;

    // 0x14269b022: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2848;

    // 0x14269b026: xor rdi, rsi
    rdi = t200;

    // 0x14269b029: imul rdi, rsi
    rdi = t201;

    // 0x14269b02d: mov rdx, rdi
    rdx = v5189;

    // 0x14269b030: shr rdx, 0x3c
    rdx = t202;

    // 0x14269b034: mov r11, rdi
    r11 = v5189;

    // 0x14269b037: mov cl, byte ptr [rbp - 0x28]
    rcx = t203;

    // 0x14269b03a: shr r11, cl
    r11 = t204;

    // 0x14269b03d: mov ecx, edx
    rcx = t205;

    // 0x14269b03f: shr r11, cl
    r11 = t206;

    // 0x14269b04c: add rax, r14
    rax = t207;

    // 0x14269b04f: xor r11, rdi
    r11 = t208;

    // 0x14269b052: imul r11, rsi
    r11 = t209;

    // 0x14269b056: xor r11, qword ptr [rbp - 0x30]
    r11 = t210;

    // 0x14269b062: mov rcx, qword ptr [rbp - 8]
    rcx = v2933;

    // 0x14269b06c: sub r10, r15
    r10 = v4968;

    // 0x14269b06f: sub r10, rax
    r10 = v5277;

    // 0x14269b076: mov rsi, rcx
    rsi = v5275;

    // 0x14269b07d: mov rcx, r11
    rcx = v5244;

    // 0x14269b080: sub rcx, r9
    rcx = t211;

    // 0x14269b083: sub rcx, r15
    rcx = v5312;

    // 0x14269b086: sub rcx, rax
    rcx = v5320;

    // 0x14269b089: sub rcx, r10
    rcx = v5328;

    // 0x14269b096: add rdx, rcx
    rdx = t212;

    // 0x14269b099: add r9, qword ptr [rbp - 0x68]
    r9 = t213;

    // 0x14269b09d: add r9, r15
    r9 = v5354;

    // 0x14269b0a0: add r9, rax
    r9 = v5362;

    // 0x14269b0a3: add r9, r10
    r9 = v5370;

    // 0x14269b0b0: add rcx, r9
    rcx = t214;

    // 0x14269b0b3: mov rax, qword ptr [rbp - 0x40]
    rax = v3286;

    // 0x14269b0bb: add rcx, rdx
    rcx = v5388;

    // 0x14269b0c2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3465;

    // 0x14269b0c6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3560;

    // 0x14269b0cd: sub rcx, rdx
    rcx = v5421;

    // 0x14269b0d0: mov r10, qword ptr [rbp - 0x10]
    r10 = v4587;

    // 0x14269b0d4: or r10, qword ptr [rbp - 0x50]
    r10 = v4473;

    // 0x14269b0d8: mov r9, r10
    r9 = v5435;

    // 0x14269b0db: or r9, r13
    r9 = v4976;

    // 0x14269b0de: mov r15, rsi
    r15 = v5297;

    // 0x14269b0e1: or r15, rax
    r15 = v5396;

    // 0x14269b0e8: or r15, rbx
    r15 = v5097;

    // 0x14269b0eb: or r15, r9
    r15 = v5444;

    // 0x14269b0ee: mov rax, rcx
    rax = v5425;

    // 0x14269b0f5: add rax, rdx
    rax = v5423;

    // 0x14269b0fc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3530;

    // 0x14269b100: mov rdi, rsi
    rdi = v5510;

    // 0x14269b111: mov rax, rdi
    rax = v5514;

    // 0x14269b117: mov r14, rax
    r14 = v5525;

    // 0x14269b12c: mov rcx, rsi
    rcx = v5510;

    // 0x14269b146: mov rsi, rax
    rsi = v5574;

    // 0x14269b149: mov r8, rdx
    r8 = v5575;

    // 0x14269b14f: add rsi, r14
    rsi = v5530;

    // 0x14269b17e: mov rdi, rsi
    rdi = v5591;

    // 0x14269b18b: mov rax, rsi
    rax = v5591;

    // 0x14269b1c0: mov rdx, rsi
    rdx = v5591;

    // 0x14269b1ec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3801;

    // 0x14269b206: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2673;

    // 0x14269b20d: mov rax, qword ptr [rbp - 8]
    rax = v5402;

    // 0x14269b214: mov rax, qword ptr [rbp - 0x18]
    rax = v5491;

    // 0x14269b236: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3478;

    // 0x14269b23d: sub rcx, rax
    rcx = t215;

    // 0x14269b244: add rcx, rax
    rcx = v5930;

    // 0x14269b255: mov r8, qword ptr [rbp - 0x70]
    r8 = v3760;

    // 0x14269b26a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3491;

    // 0x14269b26e: imul rbx, rsi
    rbx = t216;

    // 0x14269b272: sub rsi, rcx
    rsi = t217;

    // 0x14269b27f: add rsi, rdx
    rsi = t218;

    // 0x14269b282: mov r12, qword ptr [rbp - 0x20]
    r12 = v5097;

    // 0x14269b286: or r9, r12
    r9 = v6015;

    // 0x14269b28d: sub rbx, rcx
    rbx = t219;

    // 0x14269b290: sub rbx, r9
    rbx = v6028;

    // 0x14269b293: add rbx, rdx
    rbx = t220;

    // 0x14269b2a3: mov r13, qword ptr [rbp - 0x28]
    r13 = v5275;

    // 0x14269b2ab: sub rsi, r9
    rsi = v6007;

    // 0x14269b2ae: sub rsi, rbx
    rsi = v6068;

    // 0x14269b2b1: add r9, rdx
    r9 = v6054;

    // 0x14269b2b4: add r9, rbx
    r9 = v6084;

    // 0x14269b2bc: add r9, rsi
    r9 = v6092;

    // 0x14269b2c3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3385;

    // 0x14269b2ee: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3517;

    // 0x14269b2f5: sub rcx, rsi
    rcx = t221;

    // 0x14269b2fc: add rcx, rsi
    rcx = v6155;

    // 0x14269b306: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3530;

    // 0x14269b311: add rax, r10
    rax = v5930;

    // 0x14269b325: mov r9, qword ptr [rbp - 0x78]
    r9 = v4976;

    // 0x14269b330: add rax, rcx
    rax = v6209;

    // 0x14269b333: sub rdi, rcx
    rdi = v6237;

    // 0x14269b336: add rcx, r10
    rcx = v6205;

    // 0x14269b339: sub rsi, rcx
    rsi = v6197;

    // 0x14269b340: add rax, rdi
    rax = v6245;

    // 0x14269b343: mov rcx, rsi
    rcx = v6269;

    // 0x14269b346: sub rcx, rdi
    rcx = v6289;

    // 0x14269b34e: add rcx, rax
    rcx = v6281;

    // 0x14269b362: imul rax, qword ptr [rbp - 0xc8]
    rax = v6322;

    // 0x14269b377: imul rcx, qword ptr [rbp - 0x38]
    rcx = v2848;

    // 0x14269b383: mov rcx, r8
    rcx = v5972;

    // 0x14269b38f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3545;

    // 0x14269b396: sub rax, rdx
    rax = t222;

    // 0x14269b39d: add rax, rdx
    rax = v6370;

    // 0x14269b3b1: add rax, qword ptr [rbp - 0x80]
    rax = t223;

    // 0x14269b3b5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4587;

    // 0x14269b3c7: sub rcx, rax
    rcx = v6426;

    // 0x14269b3ce: mov r10, r9
    r10 = v6231;

    // 0x14269b3d1: add rcx, rax
    rcx = v6422;

    // 0x14269b3de: sub rax, rcx
    rax = v6450;

    // 0x14269b3e5: sub r11, rcx
    r11 = v5244;

    // 0x14269b3e8: sub r11, rax
    r11 = v6464;

    // 0x14269b3f5: add rdx, r11
    rdx = t224;

    // 0x14269b3f8: add rcx, qword ptr [rbp - 0x68]
    rcx = v3452;

    // 0x14269b3fc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3286;

    // 0x14269b404: add rcx, rax
    rcx = v6490;

    // 0x14269b414: add rax, rdx
    rax = v6514;

    // 0x14269b428: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4273;

    // 0x14269b42f: imul rax, rdx
    rax = t225;

    // 0x14269b43d: imul rcx, rdx
    rcx = t226;

    // 0x14269b44b: add rdx, rcx
    rdx = t227;

    // 0x14269b453: sub rcx, rdx
    rcx = v6551;

    // 0x14269b460: lea rdi, [rcx + r9]
    rdi = t228;

    // 0x14269b468: sub rcx, rdi
    rcx = v6569;

    // 0x14269b475: lea r8, [rcx + rsi]
    r8 = t229;

    // 0x14269b47d: sub rcx, r8
    rcx = v6585;

    // 0x14269b48a: add r10, rcx
    r10 = t230;

    // 0x14269b491: sub rcx, r10
    rcx = v6601;

    // 0x14269b494: add rsi, rcx
    rsi = t231;

    // 0x14269b49b: sub rcx, rsi
    rcx = v6623;

    // 0x14269b49e: add rcx, r9
    rcx = t232;

    // 0x14269b4a5: add rax, qword ptr [rbp - 0xd0]
    rax = t233;

    // 0x14269b4ac: add rax, rdx
    rax = v6663;

    // 0x14269b4af: add rax, rdi
    rax = v6671;

    // 0x14269b4b2: add rax, r8
    rax = v6679;

    // 0x14269b4b5: add rax, r10
    rax = v6687;

    // 0x14269b4b8: add rax, rsi
    rax = v6695;

    // 0x14269b4bb: add rax, rcx
    rax = v6703;

    // 0x14269b4be: add rax, qword ptr [rbp - 8]
    rax = t234;

    // 0x14269b4cc: add rcx, rax
    rcx = t235;

    // 0x14269b4cf: mov r12, r14
    r12 = v5876;

    // 0x14269b4d9: pop rbp
    rbp = v2057;

    // 0x14041bc17: mov rsp, r12
    rsp = v6737;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5891;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5951;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6104;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6123;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6176;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6303;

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
    rdi = v6338;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6391;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v6821;

    // 0x140023598: mov rax, rcx
    rax = v6765;

    // 0x1400235a5: mov r10, rcx
    r10 = v6765;

    // 0x1400235a8: imul r10, rdx
    r10 = 0x0;

    // 0x1400235ac: mov rbx, r10
    rbx = v6907;

    // 0x1400235b3: mov rcx, r10
    rcx = v6907;

    // 0x1400235c7: xor rbx, r10
    rbx = v6929;

    // 0x1400235ce: xor rbx, rax
    rbx = v6945;

    // 0x1400235d5: or rsi, r9
    rsi = 0x7fff001ff0c0;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = 0x0;

    // 0x1400235fc: xor rdi, rax
    rdi = v6989;

    // 0x1400235ff: xor rdi, rdx
    rdi = v6991;

    // 0x140023602: imul rbx, rcx
    rbx = 0x0;

    // 0x14002360d: sub rax, rbx
    rax = v7009;

    // 0x140023610: mov rcx, rdi
    rcx = v6998;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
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
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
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

    // 0x14045579a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14291d825: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14291d836: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14269a82c: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14269a83f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x14269a864: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xed40b5ae60f9e4c6;

    // 0x14269a86d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x14269a8ad: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6220b06e8195703b;

    // 0x14269a8c0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6220b06e8195703c;

    // 0x14269a8c6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2933;

    // 0x14269a8f6: mov ecx, edx
    *(bytes<0>*)<sym> = t320;

    // 0x14269a91e: mov ecx, edx
    *(bytes<0>*)<sym> = t321;

    // 0x14269a93e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t322;
    *(uint8_t*)0x7fff001fedfe = t323;
    *(uint8_t*)0x7fff001fedfd = t324;
    *(uint8_t*)0x7fff001fedfc = t325;
    *(uint8_t*)0x7fff001fedfb = t326;
    *(uint8_t*)0x7fff001fedfa = t327;
    *(uint8_t*)0x7fff001fedf9 = t328;
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x14269a95e: mov ecx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x14269a97a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t330;
    *(uint8_t*)0x7fff001fee06 = t331;
    *(uint8_t*)0x7fff001fee05 = t332;
    *(uint8_t*)0x7fff001fee04 = t333;
    *(uint8_t*)0x7fff001fee03 = t334;
    *(uint8_t*)0x7fff001fee02 = t335;
    *(uint8_t*)0x7fff001fee01 = t336;
    *(uint64_t*)0x7fff001fee00 = v3060;

    // 0x14269a9b2: mov ecx, edx
    *(bytes<0>*)<sym> = t337;

    // 0x14269a9cf: cmp r15, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x14269a9e8: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3286;

    // 0x14269a9f8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3320;

    // 0x14269aa46: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t339;
    *(uint8_t*)0x7fff001fed7e = t340;
    *(uint8_t*)0x7fff001fed7d = t341;
    *(uint8_t*)0x7fff001fed7c = t342;
    *(uint8_t*)0x7fff001fed7b = t343;
    *(uint8_t*)0x7fff001fed7a = t344;
    *(uint8_t*)0x7fff001fed79 = t345;
    *(uint64_t*)0x7fff001fed78 = v3385;

    // 0x14269aa5f: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9efe321f8618294b;

    // 0x14269aa72: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x9efe321f8618294c;

    // 0x14269aa7f: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x14269aa8a: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xa6;
    *(uint8_t*)0x7fff001fedce = 0xb4;
    *(uint8_t*)0x7fff001fedcd = 0xf1;
    *(uint8_t*)0x7fff001fedcc = 0x1d;
    *(uint8_t*)0x7fff001fedcb = 0x2b;
    *(uint8_t*)0x7fff001fedca = 0xc0;
    *(uint8_t*)0x7fff001fedc9 = 0xf4;
    *(uint64_t*)0x7fff001fedc8 = v3452;

    // 0x14269aa93: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t346;
    *(uint8_t*)0x7fff001fee1e = t347;
    *(uint8_t*)0x7fff001fee1d = t348;
    *(uint8_t*)0x7fff001fee1c = t349;
    *(uint8_t*)0x7fff001fee1b = t350;
    *(uint8_t*)0x7fff001fee1a = t351;
    *(uint8_t*)0x7fff001fee19 = t352;
    *(uint64_t*)0x7fff001fee18 = v3465;

    // 0x14269aa9c: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t353;
    *(uint8_t*)0x7fff001fed8e = t354;
    *(uint8_t*)0x7fff001fed8d = t355;
    *(uint8_t*)0x7fff001fed8c = t356;
    *(uint8_t*)0x7fff001fed8b = t357;
    *(uint8_t*)0x7fff001fed8a = t358;
    *(uint8_t*)0x7fff001fed89 = t359;
    *(uint64_t*)0x7fff001fed88 = v3478;

    // 0x14269aaa8: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t360;
    *(uint8_t*)0x7fff001fedee = t361;
    *(uint8_t*)0x7fff001feded = t362;
    *(uint8_t*)0x7fff001fedec = t363;
    *(uint8_t*)0x7fff001fedeb = t364;
    *(uint8_t*)0x7fff001fedea = t365;
    *(uint8_t*)0x7fff001fede9 = t366;
    *(uint64_t*)0x7fff001fede8 = v3491;

    // 0x14269aab4: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3504;

    // 0x14269aac2: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t367;
    *(uint8_t*)0x7fff001fed86 = t368;
    *(uint8_t*)0x7fff001fed85 = t369;
    *(uint8_t*)0x7fff001fed84 = t370;
    *(uint8_t*)0x7fff001fed83 = t371;
    *(uint8_t*)0x7fff001fed82 = t372;
    *(uint8_t*)0x7fff001fed81 = t373;
    *(uint64_t*)0x7fff001fed80 = v3517;

    // 0x14269aad0: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3530;

    // 0x14269aae2: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t374;
    *(uint8_t*)0x7fff001fed76 = t375;
    *(uint8_t*)0x7fff001fed75 = t376;
    *(uint8_t*)0x7fff001fed74 = t377;
    *(uint8_t*)0x7fff001fed73 = t378;
    *(uint8_t*)0x7fff001fed72 = t379;
    *(uint8_t*)0x7fff001fed71 = t380;
    *(uint64_t*)0x7fff001fed70 = v3545;

    // 0x14269aaf7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3560;

    // 0x14269ab2e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3437;

    // 0x14269ab85: mov qword ptr [rdi + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v3730;

    // 0x14269abb9: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x46;
    *(uint8_t*)0x7fff001fed9e = 0x34;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0x42;
    *(uint8_t*)0x7fff001fed9b = 0x86;
    *(uint8_t*)0x7fff001fed9a = 0xb9;
    *(uint8_t*)0x7fff001fed99 = 0xa8;
    *(uint64_t*)0x7fff001fed98 = v3801;

    // 0x14269abf0: mov ecx, edi
    *(bytes<0>*)<sym> = t381;

    // 0x14269ac1f: mov ecx, edi
    *(bytes<0>*)<sym> = t382;

    // 0x14269ac5e: mov ecx, edi
    *(bytes<0>*)<sym> = t383;

    // 0x14269ac9d: mov ecx, edi
    *(bytes<0>*)<sym> = t384;

    // 0x14269ace4: mov ecx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x14269acff: cmp r13, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x14269ad31: mov ecx, edi
    *(bytes<0>*)<sym> = t387;

    // 0x14269ad36: and eax, ebx
    *(bytes<0>*)<sym> = t388;

    // 0x14269ad3b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t389;
    *(uint8_t*)0x7fff001feda6 = t390;
    *(uint8_t*)0x7fff001feda5 = t391;
    *(uint8_t*)0x7fff001feda4 = t392;
    *(uint8_t*)0x7fff001feda3 = t393;
    *(uint8_t*)0x7fff001feda2 = t394;
    *(uint8_t*)0x7fff001feda1 = t395;
    *(uint64_t*)0x7fff001feda0 = v4273;

    // 0x14269ad65: mov ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x14269ad9e: mov ecx, edi
    *(bytes<0>*)<sym> = t397;

    // 0x14269ade4: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4473;

    // 0x14269ae1b: mov ecx, edi
    *(bytes<0>*)<sym> = t398;

    // 0x14269ae34: cmp r14, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x14269ae47: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4587;

    // 0x14269ae6e: mov ecx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x14269ae7d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t401;
    *(uint8_t*)0x7fff001fedb6 = t402;
    *(uint8_t*)0x7fff001fedb5 = t403;
    *(uint8_t*)0x7fff001fedb4 = t404;
    *(uint8_t*)0x7fff001fedb3 = t405;
    *(uint8_t*)0x7fff001fedb2 = t406;
    *(uint8_t*)0x7fff001fedb1 = t407;
    *(uint64_t*)0x7fff001fedb0 = v4663;

    // 0x14269aece: mov ecx, edi
    *(bytes<0>*)<sym> = t408;

    // 0x14269aefc: mov ecx, edi
    *(bytes<0>*)<sym> = t409;

    // 0x14269af35: mov ecx, edi
    *(bytes<0>*)<sym> = t410;

    // 0x14269af61: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x36;
    *(uint8_t*)0x7fff001fedc6 = 0x2b;
    *(uint8_t*)0x7fff001fedc5 = 0x26;
    *(uint8_t*)0x7fff001fedc4 = 0x6c;
    *(uint8_t*)0x7fff001fedc3 = 0x11;
    *(uint8_t*)0x7fff001fedc2 = 0xad;
    *(uint8_t*)0x7fff001fedc1 = 0xf1;
    *(uint64_t*)0x7fff001fedc0 = v3760;

    // 0x14269af84: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4976;

    // 0x14269afb4: mov ecx, edi
    *(bytes<0>*)<sym> = t411;

    // 0x14269afcd: cmp r14, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x14269b003: mov ecx, edi
    *(bytes<0>*)<sym> = t413;

    // 0x14269b03d: mov ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x14269b05a: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5097;

    // 0x14269b079: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5275;

    // 0x14269b0be: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t415;
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2d = t417;
    *(uint8_t*)0x7fff001fee2c = t418;
    *(uint8_t*)0x7fff001fee2b = t419;
    *(uint8_t*)0x7fff001fee2a = t420;
    *(uint8_t*)0x7fff001fee29 = t421;
    *(uint64_t*)0x7fff001fee28 = v5402;

    // 0x14269b0e4: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5453;

    // 0x14269b0f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5491;

    // 0x14269b19a: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269b1a0: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x7125d31a;

    // 0x14269b1c7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269b1d1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14269b1df: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x601f05cb;

    // 0x14269b211: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v5878;

    // 0x14269b218: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5891;

    // 0x14269b247: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0xb0;
    *(uint8_t*)0x7fff001fee76 = 0xf;
    *(uint8_t*)0x7fff001fee75 = 0x82;
    *(uint8_t*)0x7fff001fee74 = 0xe5;
    *(uint8_t*)0x7fff001fee73 = 0xf1;
    *(uint8_t*)0x7fff001fee72 = 0x25;
    *(uint8_t*)0x7fff001fee71 = 0xd3;
    *(uint64_t*)0x7fff001fee70 = v5951;

    // 0x14269b2bf: mov qword ptr [r14 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v6104;

    // 0x14269b2ca: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
    *(uint64_t*)0x7fff001feec8 = v6123;

    // 0x14269b2ff: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0xf;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v6176;

    // 0x14269b351: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb0;
    *(uint8_t*)0x7fff001fef36 = 0xf;
    *(uint8_t*)0x7fff001fef35 = 0x82;
    *(uint8_t*)0x7fff001fef34 = 0xe5;
    *(uint8_t*)0x7fff001fef33 = 0xf1;
    *(uint8_t*)0x7fff001fef32 = 0x25;
    *(uint8_t*)0x7fff001fef31 = 0xd3;
    *(uint64_t*)0x7fff001fef30 = v6303;

    // 0x14269b37c: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
    *(uint64_t*)0x7fff001fef98 = v6338;

    // 0x14269b3a0: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x7;
    *(uint64_t*)0x7fff001fefb0 = v6391;

    // 0x14269b417: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6522;

    // 0x14041bc1a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xbc;
    *(uint64_t*)0x7fff001fee38 = 0x14041bc1f;

    // 0x14041bc27: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xbc;
    *(uint64_t*)0x7fff001feff8 = 0x14041bc2b;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v6777;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t443;
    *(uint8_t*)0x7fff001fefee = t444;
    *(uint8_t*)0x7fff001fefed = t445;
    *(uint8_t*)0x7fff001fefec = t446;
    *(uint8_t*)0x7fff001fefeb = t447;
    *(uint8_t*)0x7fff001fefea = t448;
    *(uint8_t*)0x7fff001fefe9 = t449;
    *(uint64_t*)0x7fff001fefe8 = v6785;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t450;
    *(uint8_t*)0x7fff001fefe6 = t451;
    *(uint8_t*)0x7fff001fefe5 = t452;
    *(uint8_t*)0x7fff001fefe4 = t453;
    *(uint8_t*)0x7fff001fefe3 = t454;
    *(uint8_t*)0x7fff001fefe2 = t455;
    *(uint8_t*)0x7fff001fefe1 = t456;
    *(uint64_t*)0x7fff001fefe0 = v6817;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v6815;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = 0xb0;
    *(uint8_t*)0x7fff001ff0c6 = 0xf;
    *(uint8_t*)0x7fff001ff0c5 = 0x82;
    *(uint8_t*)0x7fff001ff0c4 = 0xe5;
    *(uint8_t*)0x7fff001ff0c3 = 0xf1;
    *(uint8_t*)0x7fff001ff0c2 = 0x25;
    *(uint8_t*)0x7fff001ff0c1 = 0xd3;
    *(uint64_t*)0x7fff001ff0c0 = v6771;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0x8664741a6601f4b1: add byte ptr [rax], al
    *(uint8_t*)0x8664741a6601dca7 = 0xea;
```
