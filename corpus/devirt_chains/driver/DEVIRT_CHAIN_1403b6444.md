# Devirtualized pseudocode — chain driver_1403b6444

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6444` |
| seed | `0x5335bad4b01255cf` |
| insns_emulated | `4000` |
| expected_insns | `1640` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cc87` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1508 |
| raw mem_writes | 6193 |
| stmts after lifting | 7701 |
| constant-only writes before fold | 6537 |
| constant-only writes after fold  | 6537 |
| byte-stores coalesced | 161 |
| stmts killed by DCE | 5741 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cc89
```

## CSE common sub-expressions

```
    t1 = (v2957 * v2831)
    t2 = (v2959 + v2059)
    t3 = (v3127 + v3364)
    t4 = (v3129 + v3400)
    t5 = (v3585 - v3321)
    t6 = (v3587 + v3578)
    t7 = (v3603 + v3595)
    t8 = (v3910 * v3062)
    t9 = (v3924 & v3922)
   t10 = (v3843 + v3918)
   t11 = (v3944 & v3922)
   t12 = (v3918 >> 0x21)
   t13 = zext<?>(v3975)
   t14 = (v3976 << 0x21)
   t15 = (v3984 | v3946)
   t16 = (v4000 ^ v3998)
   t17 = (v4002 * v3998)
   t18 = (v4013 >> 0x3c)
   t19 = (v4022 >> 0x20)
   t20 = (v4024 >> (zext<64>(extract<7:0>(v4015)) & 0x3f))
   t21 = (v4031 ^ v4009)
   t22 = (v4047 ^ v4045)
   t23 = (v4051 * v4045)
   t24 = (v4062 >> 0x3c)
   t25 = (v4071 >> 0x20)
   t26 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t27 = (v4038 * v3998)
   t28 = (v4080 ^ v4058)
   t29 = (v4091 * v4045)
   t30 = (v4087 ^ v4098)
   t31 = (v4111 ^ v4102)
   t32 = concat(0x0, ((v4125 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4140)
   t34 = (v4152 ^ v4150)
   t35 = (v4165 * v4150)
   t36 = (v4176 >> 0x3c)
   t37 = (v4185 >> 0x20)
   t38 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t39 = (v4194 ^ v4172)
   t40 = (v4201 * v4150)
   t41 = (v4208 ^ v4109)
   t42 = (v4230 ^ v4212)
   t43 = concat(0x0, ((v4244 == 1) ? 0x1 : 0x0))
   t44 = (v4268 ^ v4266)
   t45 = (v4270 * v4266)
   t46 = (v4281 >> 0x3c)
   t47 = (v4290 >> 0x20)
   t48 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t49 = (v4299 ^ v4277)
   t50 = (v4306 * v4266)
   t51 = zext<?>(v4317)
   t52 = (v4313 ^ v4109)
   t53 = (v4332 ^ v4325)
   t54 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4361)
   t56 = zext<?>(v4391)
   t57 = (v3889 * v4392)
   t58 = (v4383 + v4399)
   t59 = (v4509 * v4403)
   t60 = (v4517 - v4511)
   t61 = (v4535 + v4511)
   t62 = (v4543 + v4551)
   t63 = (v4827 * v4829)
   t64 = (v4835 - v4831)
   t65 = (v4851 + v4831)
   t66 = (v4859 + v4869)
   t67 = (v5053 * v4829)
   t68 = (v5061 - v5057)
   t69 = (v5079 + v5057)
   t70 = (v5087 + v5095)
   t71 = (v5302 * v5304)
   t72 = (v5310 - v5306)
   t73 = (v5328 + v5306)
   t74 = (v5336 + v5344)
   t75 = (v5538 * v5304)
   t76 = (v5548 - v5542)
   t77 = (v5564 + v5542)
   t78 = (v5572 + v5582)
   t79 = (v5756 * v5540)
   t80 = (v5764 - v5758)
   t81 = (v5782 + v5758)
   t82 = (v5790 + v5798)
   t83 = (v5973 * v5762)
   t84 = (v5979 - v5975)
   t85 = (v5995 + v5975)
   t86 = (v6003 + v6011)
   t87 = (v6194 * v5762)
   t88 = (v6196 - v6204)
   t89 = (v6220 + v6204)
   t90 = (v6228 + v6216)
   t91 = (v6344 * v5762)
   t92 = (v6384 + v6392)
   t93 = (v7732 ^ v7728)
   t94 = (v7734 * v7728)
   t95 = (v7745 >> 0x3c)
   t96 = (v7754 >> 0x20)
   t97 = (v7756 >> (zext<64>(extract<7:0>(v7747)) & 0x3f))
   t98 = (v7763 ^ v7741)
   t99 = (v7807 * v7728)
  t100 = (v7820 ^ v7818)
  t101 = (v7822 * v7818)
  t102 = (v7833 >> 0x3c)
  t103 = (v7842 >> 0x20)
  t104 = (v7844 >> (zext<64>(extract<7:0>(v7835)) & 0x3f))
  t105 = (v7851 ^ v7829)
  t106 = (v7858 * v7818)
  t107 = (v7814 ^ v7865)
  t108 = (v7891 ^ v7884)
  t109 = concat(extract<63:8>(v7741), ((v7898 == 0) ? 0x1 : 0x0))
  t110 = (v7919 ^ v7917)
  t111 = (v7921 * v7917)
  t112 = (v7932 >> 0x3c)
  t113 = (v7941 >> 0x20)
  t114 = (v7943 >> (zext<64>(extract<7:0>(v7934)) & 0x3f))
  t115 = (v7950 ^ v7928)
  t116 = (v7957 * v7917)
  t117 = (v7964 ^ v7865)
  t118 = (v7975 ^ v7968)
  t119 = concat(extract<63:8>(v7968), ((v7982 == 0) ? 0x1 : 0x0))
  t120 = (v7730 ^ v8001)
  t121 = (v8003 * v8001)
  t122 = (v8014 >> 0x3c)
  t123 = (v8023 >> 0x20)
  t124 = (v8025 >> (zext<64>(extract<7:0>(v8016)) & 0x3f))
  t125 = (v8032 ^ v8010)
  t126 = (v8056 * v8001)
  t127 = (v8063 ^ v7865)
  t128 = zext<?>(v8074)
  t129 = concat(extract<63:8>(v8075), (((v7982 == 0) ? 0x1 : 0x0) | ((v7898 == 0) ? 0x1 : 0x0)))
  t130 = concat(0x0, ((v8099 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v7968), ((v8099 == 0) ? 0x1 : 0x0))
  t132 = (v8122 ^ v8120)
  t133 = (v8124 * v8120)
  t134 = (v8135 >> 0x3c)
  t135 = (v8144 >> 0x20)
  t136 = (v8146 >> (zext<64>(extract<7:0>(v8137)) & 0x3f))
  t137 = (v8153 ^ v8131)
  t138 = (v8160 * v8120)
  t139 = (v8167 ^ v4109)
  t140 = concat(extract<63:8>(v8075), ((((v7982 == 0) ? 0x1 : 0x0) | ((v7898 == 0) ? 0x1 : 0x0)) | ((v8099 == 0) ? 0x1 : 0x0)))
  t141 = zext<?>(v8197)
  t142 = (v8265 + v8171)
  t143 = concat(extract<63:8>(v7968), 0x0)
  t144 = zext<?>(v8666)
  t145 = concat(extract<63:8>(v8667), 0x0)
  t146 = (v8934 - v8936)
  t147 = (v8936 + v8946)
  t148 = (v8958 - v8950)
  t149 = (v8950 + v8970)
  t150 = (v8970 + v8946)
  t151 = -(v8982)
  t152 = (v9034 - v8974)
  t153 = (v9154 + v9152)
  t154 = (v9517 - v9213)
  t155 = (v9509 + v9519)
  t156 = (v9213 + v9148)
  t157 = (v9573 + v9565)
  t158 = (v9667 + v9665)
  t159 = (v9775 - v9677)
  t160 = (v9777 + v9665)
  t161 = (v9785 + v9771)
  t162 = (v9669 - v9677)
  t163 = (v9677 + v9661)
  t164 = (v9874 + v9866)
  t165 = (v9990 - v9608)
  t166 = (v10018 + v10000)
  t167 = (v10333 - v10335)
  t168 = (v10352 | v7893)
  t169 = concat(0x0, ((v10359 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v10365)
  t171 = (v10373 | v4120)
  t172 = (v10366 | v10382)
  t173 = (v10375 | v4239)
  t174 = concat(0xb473ee7ac7c8ba, ((v10407 == 0) ? 0x1 : 0x0))
  t175 = concat(0x0, (0x1 | ((v10407 == 0) ? 0x1 : 0x0)))
  t176 = zext<?>(v10508)
  t177 = zext<?>(v10511)
  t178 = zext<?>(v10514)
  t179 = (v10522 * v10337)
  t180 = (v10529 + v10335)
  t181 = (v10630 * v10632)
  t182 = (v10626 + v10634)
  t183 = concat(0x0, ((v7898 == 0) ? 0x1 : 0x0))
  t184 = concat(0x0, (((v7898 == 0) ? 0x1 : 0x0) | ((v8099 == 0) ? 0x1 : 0x0)))
  t185 = concat(0x0, ((((v7898 == 0) ? 0x1 : 0x0) | ((v8099 == 0) ? 0x1 : 0x0)) | ((v7982 == 0) ? 0x1 : 0x0)))
  t186 = zext<?>(v10758)
  t187 = concat(extract<63:8>(v10759), (((v4346 == 1) ? 0x1 : 0x0) & v4263))
  t188 = concat(extract<63:8>(v10759), 0x0)
  t189 = (v10891 + v3049)
  t190 = (v10632 + v10885)
  t191 = (v10898 + v10885)
  t192 = (v10926 * v10906)
  t193 = (v10914 - v10933)
  t194 = (v10945 + v10937)
  t195 = (v10879 + v10933)
  t196 = (v10963 - v10933)
  t197 = (v11084 + v8171)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v2831)
  t283 = extract<55:48>(v2831)
  t284 = extract<47:40>(v2831)
  t285 = extract<39:32>(v2831)
  t286 = extract<31:24>(v2831)
  t287 = extract<23:16>(v2831)
  t288 = extract<15:8>(v2831)
  t289 = extract<63:56>(v2963)
  t290 = extract<55:48>(v2963)
  t291 = extract<47:40>(v2963)
  t292 = extract<39:32>(v2963)
  t293 = extract<31:24>(v2963)
  t294 = extract<23:16>(v2963)
  t295 = extract<15:8>(v2963)
  t296 = extract<63:56>(v2995)
  t297 = extract<55:48>(v2995)
  t298 = extract<47:40>(v2995)
  t299 = extract<39:32>(v2995)
  t300 = extract<31:24>(v2995)
  t301 = extract<23:16>(v2995)
  t302 = extract<15:8>(v2995)
  t303 = extract<63:56>(v3008)
  t304 = extract<55:48>(v3008)
  t305 = extract<47:40>(v3008)
  t306 = extract<39:32>(v3008)
  t307 = extract<31:24>(v3008)
  t308 = extract<23:16>(v3008)
  t309 = extract<15:8>(v3008)
  t310 = extract<63:56>(v3023)
  t311 = extract<55:48>(v3023)
  t312 = extract<47:40>(v3023)
  t313 = extract<39:32>(v3023)
  t314 = extract<31:24>(v3023)
  t315 = extract<23:16>(v3023)
  t316 = extract<15:8>(v3023)
  t317 = extract<63:56>(v3049)
  t318 = extract<55:48>(v3049)
  t319 = extract<47:40>(v3049)
  t320 = extract<39:32>(v3049)
  t321 = extract<31:24>(v3049)
  t322 = extract<23:16>(v3049)
  t323 = extract<15:8>(v3049)
  t324 = extract<63:56>(v3062)
  t325 = extract<55:48>(v3062)
  t326 = extract<47:40>(v3062)
  t327 = extract<39:32>(v3062)
  t328 = extract<31:24>(v3062)
  t329 = extract<23:16>(v3062)
  t330 = extract<15:8>(v3062)
  t331 = extract<63:56>(v3075)
  t332 = extract<55:48>(v3075)
  t333 = extract<47:40>(v3075)
  t334 = extract<39:32>(v3075)
  t335 = extract<31:24>(v3075)
  t336 = extract<23:16>(v3075)
  t337 = extract<15:8>(v3075)
  t338 = extract<63:56>(v3379)
  t339 = extract<55:48>(v3379)
  t340 = extract<47:40>(v3379)
  t341 = extract<39:32>(v3379)
  t342 = extract<31:24>(v3379)
  t343 = extract<23:16>(v3379)
  t344 = extract<15:8>(v3379)
  t345 = extract<63:56>(v3415)
  t346 = extract<55:48>(v3415)
  t347 = extract<47:40>(v3415)
  t348 = extract<39:32>(v3415)
  t349 = extract<31:24>(v3415)
  t350 = extract<23:16>(v3415)
  t351 = extract<15:8>(v3415)
  t352 = (v3946 - v3926)
  t353 = (extract<31:0>(v3960) + zext<?>(v3969))
  t354 = extract<63:56>(v4120)
  t355 = extract<55:48>(v4120)
  t356 = extract<47:40>(v4120)
  t357 = extract<39:32>(v4120)
  t358 = extract<31:24>(v4120)
  t359 = extract<23:16>(v4120)
  t360 = extract<15:8>(v4120)
  t361 = extract<31:0>(v4138)
  t362 = ((v4125 == 1) ? 0x1 : 0x0)
  t363 = extract<63:56>(v4049)
  t364 = extract<55:48>(v4049)
  t365 = extract<47:40>(v4049)
  t366 = extract<39:32>(v4049)
  t367 = extract<31:24>(v4049)
  t368 = extract<23:16>(v4049)
  t369 = extract<15:8>(v4049)
  t370 = extract<63:56>(v4109)
  t371 = extract<55:48>(v4109)
  t372 = extract<47:40>(v4109)
  t373 = extract<39:32>(v4109)
  t374 = extract<31:24>(v4109)
  t375 = extract<23:16>(v4109)
  t376 = extract<15:8>(v4109)
  t377 = extract<63:56>(v4239)
  t378 = extract<55:48>(v4239)
  t379 = extract<47:40>(v4239)
  t380 = extract<39:32>(v4239)
  t381 = extract<31:24>(v4239)
  t382 = extract<23:16>(v4239)
  t383 = extract<15:8>(v4239)
  t384 = ((v4244 == 1) ? 0x1 : 0x0)
  t385 = extract<31:0>(v4257)
  t386 = (extract<31:0>(v4257) & v4140)
  t387 = extract<63:56>(v4341)
  t388 = extract<55:48>(v4341)
  t389 = extract<47:40>(v4341)
  t390 = extract<39:32>(v4341)
  t391 = extract<31:24>(v4341)
  t392 = extract<23:16>(v4341)
  t393 = extract<15:8>(v4341)
  t394 = extract<31:0>(v4359)
  t395 = ((v4346 == 1) ? 0x1 : 0x0)
  t396 = (v4317 & v4361)
  t397 = extract<63:56>(v4392)
  t398 = extract<55:48>(v4392)
  t399 = extract<47:40>(v4392)
  t400 = extract<39:32>(v4392)
  t401 = extract<31:24>(v4391)
  t402 = extract<23:16>(v4391)
  t403 = extract<15:8>(v4391)
  t404 = extract<63:56>(v5802)
  t405 = extract<55:48>(v5802)
  t406 = extract<47:40>(v5802)
  t407 = extract<39:32>(v5802)
  t408 = extract<31:24>(v5802)
  t409 = extract<23:16>(v5802)
  t410 = extract<15:8>(v5802)
  t411 = extract<63:56>(v6015)
  t412 = extract<55:48>(v6015)
  t413 = extract<47:40>(v6015)
  t414 = extract<39:32>(v6015)
  t415 = extract<31:24>(v6015)
  t416 = extract<23:16>(v6015)
  t417 = extract<15:8>(v6015)
  t418 = extract<63:56>(v6236)
  t419 = extract<55:48>(v6236)
  t420 = extract<47:40>(v6236)
  t421 = extract<39:32>(v6236)
  t422 = extract<31:24>(v6236)
  t423 = extract<23:16>(v6236)
  t424 = extract<15:8>(v6236)
  t425 = extract<63:56>(v7893)
  t426 = extract<55:48>(v7893)
  t427 = extract<47:40>(v7893)
  t428 = extract<39:32>(v7893)
  t429 = extract<31:24>(v7893)
  t430 = extract<23:16>(v7893)
  t431 = extract<15:8>(v7893)
  t432 = extract<63:56>(v7977)
  t433 = extract<55:48>(v7977)
  t434 = extract<47:40>(v7977)
  t435 = extract<39:32>(v7977)
  t436 = extract<31:24>(v7977)
  t437 = extract<23:16>(v7977)
  t438 = extract<15:8>(v7977)
  t439 = extract<31:0>(v7995)
  t440 = (v8067 - v8084)
  t441 = ((v8099 == 0) ? 0x1 : 0x0)
  t442 = extract<63:56>(v8171)
  t443 = extract<55:48>(v8171)
  t444 = extract<47:40>(v8171)
  t445 = extract<39:32>(v8171)
  t446 = extract<31:24>(v8171)
  t447 = extract<23:16>(v8171)
  t448 = extract<15:8>(v8171)
  t449 = ((((v7982 == 0) ? 0x1 : 0x0) | ((v7898 == 0) ? 0x1 : 0x0)) | ((v8099 == 0) ? 0x1 : 0x0))
  t450 = zext<?>(v8196)
  t451 = extract<31:0>(v8483)
  t452 = extract<63:56>(v9127)
  t453 = extract<55:48>(v9127)
  t454 = extract<47:40>(v9127)
  t455 = extract<39:32>(v9127)
  t456 = extract<31:24>(v9127)
  t457 = extract<23:16>(v9127)
  t458 = extract<15:8>(v9127)
  t459 = extract<63:56>(v9589)
  t460 = extract<55:48>(v9589)
  t461 = extract<47:40>(v9589)
  t462 = extract<39:32>(v9589)
  t463 = extract<31:24>(v9589)
  t464 = extract<23:16>(v9589)
  t465 = extract<15:8>(v9589)
  t466 = extract<63:56>(v9884)
  t467 = extract<55:48>(v9884)
  t468 = extract<47:40>(v9884)
  t469 = extract<39:32>(v9884)
  t470 = extract<31:24>(v9884)
  t471 = extract<23:16>(v9884)
  t472 = extract<15:8>(v9884)
  t473 = (extract<31:0>(v10363) & extract<31:0>(v10361))
  t474 = extract<63:56>(v10384)
  t475 = extract<55:48>(v10384)
  t476 = extract<47:40>(v10384)
  t477 = extract<39:32>(v10384)
  t478 = extract<31:24>(v10384)
  t479 = extract<23:16>(v10384)
  t480 = extract<15:8>(v10384)
  t481 = extract<63:56>(v10424)
  t482 = extract<55:48>(v10424)
  t483 = extract<47:40>(v10424)
  t484 = extract<39:32>(v10424)
  t485 = extract<31:24>(v10424)
  t486 = extract<23:16>(v10424)
  t487 = extract<15:8>(v10424)
  t488 = extract<63:56>(v10437)
  t489 = extract<55:48>(v10437)
  t490 = extract<47:40>(v10437)
  t491 = extract<39:32>(v10437)
  t492 = extract<31:24>(v10437)
  t493 = extract<23:16>(v10437)
  t494 = extract<15:8>(v10437)
  t495 = extract<63:56>(v10450)
  t496 = extract<55:48>(v10450)
  t497 = extract<47:40>(v10450)
  t498 = extract<39:32>(v10450)
  t499 = extract<31:24>(v10450)
  t500 = extract<23:16>(v10450)
  t501 = extract<15:8>(v10450)
  t502 = extract<63:56>(v10112)
  t503 = extract<55:48>(v10112)
  t504 = extract<47:40>(v10112)
  t505 = extract<39:32>(v10112)
  t506 = extract<31:24>(v10112)
  t507 = extract<23:16>(v10112)
  t508 = extract<15:8>(v10112)
  t509 = (0x1 | ((v10407 == 0) ? 0x1 : 0x0))
  t510 = zext<?>(v10507)
  t511 = extract<31:0>(v10384)
  t512 = (v10511 & v10508)
  t513 = extract<63:56>(v10533)
  t514 = extract<55:48>(v10533)
  t515 = extract<47:40>(v10533)
  t516 = extract<39:32>(v10533)
  t517 = extract<31:24>(v10533)
  t518 = extract<23:16>(v10533)
  t519 = extract<15:8>(v10533)
  t520 = extract<63:56>(v10568)
  t521 = extract<55:48>(v10568)
  t522 = extract<47:40>(v10568)
  t523 = extract<39:32>(v10568)
  t524 = extract<31:24>(v10568)
  t525 = extract<23:16>(v10568)
  t526 = extract<15:8>(v10568)
  t527 = extract<63:56>(v10638)
  t528 = extract<55:48>(v10638)
  t529 = extract<47:40>(v10638)
  t530 = extract<39:32>(v10638)
  t531 = extract<31:24>(v10638)
  t532 = extract<23:16>(v10638)
  t533 = extract<15:8>(v10638)
  t534 = extract<63:56>(v11001)
  t535 = extract<55:48>(v11001)
  t536 = extract<47:40>(v11001)
  t537 = extract<39:32>(v11001)
  t538 = extract<31:24>(v11001)
  t539 = extract<23:16>(v11001)
  t540 = extract<15:8>(v11001)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aa7e1d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14285f09e: mov rbp, rsp
    rbp = v2796;

    // 0x14285f0a8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14285f0b7: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14285f0de: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x14285f10d: imul rdi, r8
    rdi = v2900;

    // 0x14285f133: mov rdx, rax
    rdx = v2935;

    // 0x14285f139: imul rdx, r13
    rdx = v2945;

    // 0x14285f147: imul rdi, r9
    rdi = t1;

    // 0x14285f14b: add rdi, qword ptr [r12 + 0x158]
    rdi = t2;

    // 0x14285f15a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x14285f165: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14285f16e: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14285f177: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14285f17f: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14285f18e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14285f19d: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14285f1ac: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14285f1bb: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14285f1e8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x14285f1f7: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x14285f1fc: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x14285f209: mov rcx, r11
    rcx = v3021;

    // 0x14285f233: imul rdi, r8
    rdi = v3162;

    // 0x14285f237: mov rdx, rax
    rdx = v2935;

    // 0x14285f244: imul rdx, r13
    rdx = v3187;

    // 0x14285f26a: imul rcx, r8
    rcx = v3256;

    // 0x14285f274: imul rax, r13
    rax = v3268;

    // 0x14285f29e: mov rdx, r13
    rdx = v3321;

    // 0x14285f2cd: add r15, rdx
    r15 = t3;

    // 0x14285f2f0: add rbx, rdx
    rbx = t4;

    // 0x14285f31e: mov r8, rdi
    r8 = v3465;

    // 0x14285f334: mov rbx, rdi
    rbx = v3486;

    // 0x14285f348: mov rdx, r10
    rdx = v2869;

    // 0x14285f35b: mov rsi, rdi
    rsi = v3515;

    // 0x14285f35e: or rsi, r8
    rsi = v3528;

    // 0x14285f365: mov rdi, r8
    rdi = v3467;

    // 0x14285f368: imul rcx, rsi
    rcx = v3354;

    // 0x14285f38d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3049;

    // 0x14285f394: sub rcx, r13
    rcx = t5;

    // 0x14285f397: add rcx, rax
    rcx = t6;

    // 0x14285f3a4: add r8, rcx
    r8 = t7;

    // 0x14285f3a7: mov rax, r11
    rax = v3021;

    // 0x14285f3aa: mov rsi, r11
    rsi = v3021;

    // 0x14285f3e1: add rcx, r13
    rcx = v3321;

    // 0x14285f3f8: mov r10, r9
    r10 = v3678;

    // 0x14285f43c: add r8, r9
    r8 = v3810;

    // 0x14285f443: mov r13, rdi
    r13 = v3548;

    // 0x14285f45e: mov rdi, r14
    rdi = v2880;

    // 0x14285f464: mov rcx, rdi
    rcx = v3856;

    // 0x14285f467: mov rsi, rdi
    rsi = v3856;

    // 0x14285f48e: mov rdi, rdx
    rdi = v3511;

    // 0x14285f49e: imul rdx, qword ptr [rbp - 0x120]
    rdx = t8;

    // 0x14285f4b0: mov rcx, rdx
    rcx = v3918;

    // 0x14285f4b3: and rcx, r11
    rcx = t9;

    // 0x14285f4bd: lea r10, [rbx + rdx]
    r10 = t10;

    // 0x14285f4c1: and r10, r11
    r10 = t11;

    // 0x14285f4c8: shr rdx, 0x21
    rdx = t12;

    // 0x14285f4cf: adc edx, ebx
    rdx = t13;

    // 0x14285f4d1: shl rdx, 0x21
    rdx = t14;

    // 0x14285f4d5: or rdx, r10
    rdx = t15;

    // 0x14285f4e2: mov r14, rdx
    r14 = v3991;

    // 0x14285f4e5: xor r14, rbx
    r14 = t16;

    // 0x14285f4e8: imul r14, rbx
    r14 = t17;

    // 0x14285f4ec: mov rcx, r14
    rcx = v4009;

    // 0x14285f4ef: shr rcx, 0x3c
    rcx = t18;

    // 0x14285f4f3: mov r10, r14
    r10 = v4009;

    // 0x14285f4f6: shr r10, 0x20
    r10 = t19;

    // 0x14285f4fa: shr r10, cl
    r10 = t20;

    // 0x14285f4fd: xor r10, r14
    r10 = t21;

    // 0x14285f50a: mov r15, rdx
    r15 = v3991;

    // 0x14285f50d: mov r11, rdx
    r11 = v3991;

    // 0x14285f510: xor r15, r14
    r15 = t22;

    // 0x14285f513: imul r15, r14
    r15 = t23;

    // 0x14285f517: mov rcx, r15
    rcx = v4058;

    // 0x14285f51a: shr rcx, 0x3c
    rcx = t24;

    // 0x14285f51e: mov rax, r15
    rax = v4058;

    // 0x14285f521: shr rax, 0x20
    rax = t25;

    // 0x14285f525: shr rax, cl
    rax = t26;

    // 0x14285f528: imul r10, rbx
    r10 = t27;

    // 0x14285f52c: xor rax, r15
    rax = t28;

    // 0x14285f52f: imul rax, r14
    rax = t29;

    // 0x14285f533: xor r10, rax
    r10 = t30;

    // 0x14285f536: mov r15, rax
    r15 = v4098;

    // 0x14285f545: xor rcx, r10
    rcx = t31;

    // 0x14285f54f: sete al
    rax = t32;

    // 0x14285f552: mov edx, eax
    rdx = t33;

    // 0x14285f564: mov rbx, r11
    rbx = v4049;

    // 0x14285f56e: xor rbx, r10
    rbx = t34;

    // 0x14285f571: imul rbx, r10
    rbx = t35;

    // 0x14285f575: mov rcx, rbx
    rcx = v4172;

    // 0x14285f578: shr rcx, 0x3c
    rcx = t36;

    // 0x14285f57c: mov r14, rbx
    r14 = v4172;

    // 0x14285f57f: shr r14, 0x20
    r14 = t37;

    // 0x14285f583: shr r14, cl
    r14 = t38;

    // 0x14285f586: xor r14, rbx
    r14 = t39;

    // 0x14285f589: imul r14, r10
    r14 = t40;

    // 0x14285f58d: xor r14, r15
    r14 = t41;

    // 0x14285f5a0: xor rcx, r14
    rcx = t42;

    // 0x14285f5aa: sete al
    rax = t43;

    // 0x14285f5bd: mov rbx, r11
    rbx = v4049;

    // 0x14285f5c0: xor rbx, r10
    rbx = t44;

    // 0x14285f5c3: imul rbx, r10
    rbx = t45;

    // 0x14285f5c7: mov rcx, rbx
    rcx = v4277;

    // 0x14285f5ca: shr rcx, 0x3c
    rcx = t46;

    // 0x14285f5ce: mov r14, rbx
    r14 = v4277;

    // 0x14285f5d1: shr r14, 0x20
    r14 = t47;

    // 0x14285f5d5: shr r14, cl
    r14 = t48;

    // 0x14285f5d8: xor r14, rbx
    r14 = t49;

    // 0x14285f5db: imul r14, r10
    r14 = t50;

    // 0x14285f5df: and eax, edx
    rax = t51;

    // 0x14285f5e1: xor r14, r15
    r14 = t52;

    // 0x14285f5f0: xor rdx, r14
    rdx = t53;

    // 0x14285f5fa: sete cl
    rcx = t54;

    // 0x14285f5fd: mov edx, ecx
    rdx = t55;

    // 0x14285f605: mov r10, qword ptr [rbp - 0x48]
    r10 = v3628;

    // 0x14285f619: and eax, edx
    rax = t56;

    // 0x14285f61b: imul r9, rax
    r9 = t57;

    // 0x14285f61f: mov rdx, rax
    rdx = v4392;

    // 0x14285f626: add rcx, r9
    rcx = t58;

    // 0x14285f642: sub r8, rcx
    r8 = v4448;

    // 0x14285f659: add rcx, rax
    rcx = v4474;

    // 0x14285f682: imul r8, rdx
    r8 = t59;

    // 0x14285f686: mov r15, qword ptr [rbp - 0x40]
    r15 = v3325;

    // 0x14285f68d: sub rcx, r8
    rcx = t60;

    // 0x14285f690: mov r11, qword ptr [rbp - 0x30]
    r11 = v3021;

    // 0x14285f697: add r9, r8
    r9 = t61;

    // 0x14285f69a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4525;

    // 0x14285f69f: add r9, rcx
    r9 = t62;

    // 0x14285f6cb: mov rbx, r10
    rbx = v4603;

    // 0x14285f6d1: mov rcx, rax
    rcx = v4488;

    // 0x14285f6e4: mov r13, rax
    r13 = v4488;

    // 0x14285f6eb: mov rdx, rax
    rdx = v4488;

    // 0x14285f71a: mov rdi, rcx
    rdi = v4625;

    // 0x14285f753: mov r8, qword ptr [rbp - 0x38]
    r8 = v3906;

    // 0x14285f767: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3856;

    // 0x14285f772: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4392;

    // 0x14285f776: imul rbx, rdx
    rbx = t63;

    // 0x14285f77d: sub r10, rbx
    r10 = t64;

    // 0x14285f783: add r9, rbx
    r9 = t65;

    // 0x14285f786: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3530;

    // 0x14285f78a: imul r10, rcx
    r10 = v4843;

    // 0x14285f78e: add r9, r10
    r9 = t66;

    // 0x14285f7c6: mov rax, qword ptr [rbp - 0x28]
    rax = v4650;

    // 0x14285f81b: mov r8, rsi
    r8 = v4825;

    // 0x14285f81e: imul r12, rdx
    r12 = t67;

    // 0x14285f825: mov rdx, r15
    rdx = v4515;

    // 0x14285f828: sub r14, r12
    r14 = t68;

    // 0x14285f82e: add r10, r12
    r10 = t69;

    // 0x14285f831: imul r14, rcx
    r14 = v5071;

    // 0x14285f835: mov rsi, rcx
    rsi = v4867;

    // 0x14285f838: add r10, r14
    r10 = t70;

    // 0x14285f83b: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4488;

    // 0x14285f899: mov r13, qword ptr [rbp - 0x58]
    r13 = v4641;

    // 0x14285f8ca: mov r15, qword ptr [rbp - 0x38]
    r15 = v3906;

    // 0x14285f8e2: mov r12, qword ptr [rbp - 0x10]
    r12 = v4392;

    // 0x14285f8e6: imul rcx, r12
    rcx = t71;

    // 0x14285f8ed: sub rax, rcx
    rax = t72;

    // 0x14285f8f0: mov r14, qword ptr [rbp - 0x30]
    r14 = v3021;

    // 0x14285f8f7: add r9, rcx
    r9 = t73;

    // 0x14285f8fa: imul rax, rsi
    rax = v5318;

    // 0x14285f8fe: add r9, rax
    r9 = t74;

    // 0x14285f92e: mov rdx, r11
    rdx = v5109;

    // 0x14285f931: mov r11, qword ptr [rbp - 0x28]
    r11 = v4650;

    // 0x14285f951: mov rsi, r13
    rsi = v5226;

    // 0x14285f991: mov rbx, r8
    rbx = v5055;

    // 0x14285f998: mov r8, r12
    r8 = v5304;

    // 0x14285f99b: imul rcx, r12
    rcx = t75;

    // 0x14285f99f: mov r12, qword ptr [rbp - 0x40]
    r12 = v3325;

    // 0x14285f9a6: sub rax, rcx
    rax = t76;

    // 0x14285f9ac: add r9, rcx
    r9 = t77;

    // 0x14285f9af: mov r13, qword ptr [rbp - 0x20]
    r13 = v3530;

    // 0x14285f9b3: imul rax, r13
    rax = v5556;

    // 0x14285f9b7: add r9, rax
    r9 = t78;

    // 0x14285f9ba: mov r14, rdx
    r14 = v5410;

    // 0x14285f9d9: mov rdi, rcx
    rdi = v5617;

    // 0x14285fa48: imul rcx, r8
    rcx = t79;

    // 0x14285fa4c: mov r9, r8
    r9 = v5540;

    // 0x14285fa52: sub rax, rcx
    rax = t80;

    // 0x14285fa55: mov r10, qword ptr [rbp - 0x30]
    r10 = v3021;

    // 0x14285fa5c: add rdi, rcx
    rdi = t81;

    // 0x14285fa5f: imul rax, r13
    rax = v5772;

    // 0x14285fa63: add rdi, rax
    rdi = t82;

    // 0x14285fa85: mov rdi, rcx
    rdi = v5840;

    // 0x14285fa8b: mov r11, rdx
    r11 = v5635;

    // 0x14285fa91: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4650;

    // 0x14285faa0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4641;

    // 0x14285fae7: imul rcx, r9
    rcx = t83;

    // 0x14285faee: sub rax, rcx
    rax = t84;

    // 0x14285faf4: add rdi, rcx
    rdi = t85;

    // 0x14285faf7: imul rax, r13
    rax = v5987;

    // 0x14285fafb: add rdi, rax
    rdi = t86;

    // 0x14285fb20: mov rcx, r8
    rcx = v6055;

    // 0x14285fb2d: mov r11, rdi
    r11 = v6073;

    // 0x14285fb8a: imul rcx, r9
    rcx = t87;

    // 0x14285fb8e: sub rax, rcx
    rax = t88;

    // 0x14285fb91: imul rax, r13
    rax = v6208;

    // 0x14285fb98: add rdi, rcx
    rdi = t89;

    // 0x14285fb9b: add rdi, rax
    rdi = t90;

    // 0x14285fbb4: mov r11, rsi
    r11 = v6287;

    // 0x14285fbc4: mov r8, qword ptr [rbp - 0x48]
    r8 = v3628;

    // 0x14285fbf5: imul rcx, qword ptr [rbp - 0x50]
    rcx = v6317;

    // 0x14285fc17: imul rdx, r9
    rdx = t91;

    // 0x14285fc1b: add rcx, rdx
    rcx = t92;

    // 0x14285fc2b: mov r9, r15
    r9 = v5283;

    // 0x14285fc31: mov r15, qword ptr [rbp - 0x80]
    r15 = v3486;

    // 0x14285fc39: add rsi, rcx
    rsi = v6358;

    // 0x14285fc43: sub rax, rcx
    rax = v6415;

    // 0x14285fc53: mov rbx, rcx
    rbx = v6458;

    // 0x14285fc5b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3036;

    // 0x14285fc62: mov rdi, rcx
    rdi = v6470;

    // 0x14285fc68: mov r10, rcx
    r10 = v6470;

    // 0x14285fc6b: mov r12, rcx
    r12 = v6470;

    // 0x14285fc7c: mov r14, rax
    r14 = v6499;

    // 0x14285fc8a: mov r8, rcx
    r8 = v6512;

    // 0x14285fc98: add r8, rdx
    r8 = v6525;

    // 0x14285fc9b: mov rsi, r8
    rsi = v6529;

    // 0x14285fc9e: add r8, r14
    r8 = v6505;

    // 0x14285fcb5: mov r10, r12
    r10 = v6483;

    // 0x14285fce3: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3548;

    // 0x14285fd33: mov r14, rdi
    r14 = v6675;

    // 0x14285fde5: mov r8, rdx
    r8 = v7062;

    // 0x14285fde8: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4488;

    // 0x14285fe08: mov r13, rsi
    r13 = v7071;

    // 0x14285fe0b: mov rsi, rax
    rsi = v7092;

    // 0x14285fe1e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4650;

    // 0x14285fe2b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4641;

    // 0x14285fe58: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3906;

    // 0x14285fe70: sub rcx, rax
    rcx = v7230;

    // 0x14285fe80: add rax, r8
    rax = v7069;

    // 0x14285fe87: add rdx, rax
    rdx = v7256;

    // 0x14285fe9b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3036;

    // 0x14285fea2: mov rax, r8
    rax = v7289;

    // 0x14285fea5: xor rax, rdx
    rax = v7287;

    // 0x14285feac: mov rcx, rax
    rcx = v7300;

    // 0x14285feb3: mov rsi, rax
    rsi = v7300;

    // 0x14285fec0: mov r9, rsi
    r9 = v7329;

    // 0x14285fecd: mov rdi, r8
    rdi = v7289;

    // 0x14285fed0: xor rdi, rsi
    rdi = v7338;

    // 0x14285fed7: mov rcx, rdi
    rcx = v7349;

    // 0x14285fede: mov rax, rdi
    rax = v7349;

    // 0x14285fefd: mov rsi, r8
    rsi = v7289;

    // 0x14285ff00: mov r14, r8
    r14 = v7289;

    // 0x14285ff03: xor rsi, rdx
    rsi = v7393;

    // 0x14285ff0a: mov rcx, rsi
    rcx = v7406;

    // 0x14285ff11: mov rdi, rsi
    rdi = v7406;

    // 0x14285ff3c: xor r8, rdi
    r8 = v7462;

    // 0x14285ff43: mov rcx, r8
    rcx = v7471;

    // 0x14285ff4a: mov rsi, r8
    rsi = v7471;

    // 0x14285ff68: mov r8, r14
    r8 = v7397;

    // 0x14285ff6b: xor r8, rdi
    r8 = v7518;

    // 0x14285ff72: mov rcx, r8
    rcx = v7529;

    // 0x14285ff79: mov r14, r8
    r14 = v7529;

    // 0x14285ffc7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2862;

    // 0x14285ffce: imul r12, rdi
    r12 = v7623;

    // 0x14285ffdc: imul rdi, rsi
    rdi = v7631;

    // 0x14285ffed: mov r8, qword ptr [rbp - 0x50]
    r8 = v2929;

    // 0x14285fff8: imul rdx, rbx
    rdx = v7639;

    // 0x142860016: mov r11, rdx
    r11 = v7700;

    // 0x142860021: mov r9, rdx
    r9 = v7724;

    // 0x14286002e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3008;

    // 0x142860032: mov r14, rdx
    r14 = v7730;

    // 0x142860035: xor r14, rax
    r14 = t93;

    // 0x142860038: imul r14, rax
    r14 = t94;

    // 0x14286003c: mov rcx, r14
    rcx = v7741;

    // 0x14286003f: shr rcx, 0x3c
    rcx = t95;

    // 0x142860043: mov rsi, r14
    rsi = v7741;

    // 0x142860046: shr rsi, 0x20
    rsi = t96;

    // 0x14286004a: shr rsi, cl
    rsi = t97;

    // 0x142860057: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5802;

    // 0x14286005e: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5936;

    // 0x14286006c: mov r8, r9
    r8 = v7787;

    // 0x142860073: xor rsi, r14
    rsi = t98;

    // 0x142860076: imul rsi, rax
    rsi = t99;

    // 0x142860084: mov rbx, rdx
    rbx = v7730;

    // 0x142860087: xor rbx, r9
    rbx = t100;

    // 0x14286008a: imul rbx, r9
    rbx = t101;

    // 0x14286008e: mov rcx, rbx
    rcx = v7829;

    // 0x142860091: shr rcx, 0x3c
    rcx = t102;

    // 0x142860095: mov rax, rbx
    rax = v7829;

    // 0x142860098: shr rax, 0x20
    rax = t103;

    // 0x14286009c: shr rax, cl
    rax = t104;

    // 0x14286009f: xor rax, rbx
    rax = t105;

    // 0x1428600a2: imul rax, r9
    rax = t106;

    // 0x1428600b1: xor rsi, rax
    rsi = t107;

    // 0x1428600be: xor rcx, rsi
    rcx = t108;

    // 0x1428600c8: setne r14b
    r14 = t109;

    // 0x1428600dd: mov r9, rdx
    r9 = v7730;

    // 0x1428600e0: xor r9, rsi
    r9 = t110;

    // 0x1428600e3: imul r9, rsi
    r9 = t111;

    // 0x1428600e7: mov rcx, r9
    rcx = v7928;

    // 0x1428600ea: shr rcx, 0x3c
    rcx = t112;

    // 0x1428600ee: mov rbx, r9
    rbx = v7928;

    // 0x1428600f1: shr rbx, 0x20
    rbx = t113;

    // 0x1428600f5: shr rbx, cl
    rbx = t114;

    // 0x1428600f8: xor rbx, r9
    rbx = t115;

    // 0x1428600fb: imul rbx, rsi
    rbx = t116;

    // 0x1428600ff: xor rbx, rax
    rbx = t117;

    // 0x14286010c: xor rcx, rbx
    rcx = t118;

    // 0x142860116: setne bl
    rbx = t119;

    // 0x142860129: xor rdx, rsi
    rdx = t120;

    // 0x14286012c: imul rdx, rsi
    rdx = t121;

    // 0x142860130: mov rcx, rdx
    rcx = v8010;

    // 0x142860133: shr rcx, 0x3c
    rcx = t122;

    // 0x142860137: mov r9, rdx
    r9 = v8010;

    // 0x14286013a: shr r9, 0x20
    r9 = t123;

    // 0x14286013e: shr r9, cl
    r9 = t124;

    // 0x14286014b: mov r8, qword ptr [rbp - 0x78]
    r8 = v6262;

    // 0x14286014f: mov r15, qword ptr [rbp - 0xc0]
    r15 = v6015;

    // 0x14286015a: xor r9, rdx
    r9 = t125;

    // 0x14286015d: imul r9, rsi
    r9 = t126;

    // 0x142860161: xor r9, rax
    r9 = t127;

    // 0x142860164: mov eax, ebx
    rax = t128;

    // 0x142860166: or al, r14b
    rax = t129;

    // 0x142860178: sete dl
    rdx = t130;

    // 0x14286017f: setne bl
    rbx = t131;

    // 0x14286018f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4049;

    // 0x142860196: xor r8, rsi
    r8 = t132;

    // 0x142860199: imul r8, rsi
    r8 = t133;

    // 0x14286019d: mov rcx, r8
    rcx = v8131;

    // 0x1428601a0: shr rcx, 0x3c
    rcx = t134;

    // 0x1428601a4: mov rdx, r8
    rdx = v8131;

    // 0x1428601a7: shr rdx, 0x20
    rdx = t135;

    // 0x1428601ab: shr rdx, cl
    rdx = t136;

    // 0x1428601ae: xor rdx, r8
    rdx = t137;

    // 0x1428601b1: imul rdx, rsi
    rdx = t138;

    // 0x1428601b5: xor rdx, qword ptr [rbp - 0x18]
    rdx = t139;

    // 0x1428601c0: or al, bl
    rax = t140;

    // 0x1428601c2: movzx eax, al
    rax = t141;

    // 0x1428601c5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3486;

    // 0x1428601cf: sub rdi, r11
    rdi = v7682;

    // 0x1428601e7: mov rax, rdi
    rax = v8220;

    // 0x1428601ea: sub rax, rsi
    rax = v8253;

    // 0x1428601fa: add rsi, rdx
    rsi = t142;

    // 0x1428601fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4392;

    // 0x14286020b: sub rax, rsi
    rax = v8255;

    // 0x14286021b: mov r9, rcx
    r9 = v8315;

    // 0x142860228: mov r14, r13
    r14 = v7094;

    // 0x142860232: mov rcx, r14
    rcx = v8336;

    // 0x142860239: mov rdx, r14
    rdx = v8336;

    // 0x142860250: mov rax, r13
    rax = v7094;

    // 0x14286025a: mov rcx, rax
    rcx = v8383;

    // 0x142860261: mov r15, rax
    r15 = v8383;

    // 0x142860276: mov rax, qword ptr [rbp - 0x38]
    rax = v3906;

    // 0x14286027a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3548;

    // 0x1428602a6: sete bl
    rbx = t143;

    // 0x1428602b6: mov r11, r13
    r11 = v7094;

    // 0x1428602c0: mov rcx, r11
    rcx = v8500;

    // 0x1428602c7: mov r14, r11
    r14 = v8500;

    // 0x1428602db: mov r15, qword ptr [rbp - 0x70]
    r15 = v6236;

    // 0x1428602df: mov r10, qword ptr [rbp - 0x168]
    r10 = v6616;

    // 0x142860306: mov r15, rcx
    r15 = v8581;

    // 0x14286031a: mov r11, r13
    r11 = v7094;

    // 0x14286031d: mov rax, r13
    rax = v7094;

    // 0x142860327: mov rcx, r11
    rcx = v8609;

    // 0x14286032e: mov r14, r11
    r14 = v8609;

    // 0x142860338: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6429;

    // 0x14286033f: mov r10, qword ptr [rbp - 0x98]
    r10 = v6651;

    // 0x142860346: mov r13, qword ptr [rbp - 0x160]
    r13 = v7268;

    // 0x142860358: mov r10d, ebx
    r10 = t144;

    // 0x14286035b: and r10b, r15b
    r10 = t145;

    // 0x14286035e: and r10b, r8b
    r10 = t145;

    // 0x14286038f: mov rcx, rax
    rcx = v8727;

    // 0x142860396: mov r8, rax
    r8 = v8727;

    // 0x1428603b4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8238;

    // 0x1428603b8: sub rdi, rcx
    rdi = v8785;

    // 0x1428603bb: sub rdi, rsi
    rdi = v8795;

    // 0x1428603be: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8451;

    // 0x1428603c5: sub rdi, rdx
    rdi = v8803;

    // 0x1428603e3: add r12, qword ptr [rbp - 0x150]
    r12 = v8839;

    // 0x1428603ea: add r12, rcx
    r12 = v8847;

    // 0x1428603ed: add r12, rsi
    r12 = v8855;

    // 0x1428603f0: add r12, rdx
    r12 = v8863;

    // 0x14286040a: mov rbx, rdx
    rbx = v8891;

    // 0x142860411: add rcx, rax
    rcx = v8881;

    // 0x142860422: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2995;

    // 0x142860426: sub rax, rdx
    rax = t146;

    // 0x142860429: imul rax, qword ptr [rbp - 0x88]
    rax = v8938;

    // 0x142860431: add rdx, rax
    rdx = t147;

    // 0x142860434: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3075;

    // 0x14286043b: sub r12, rdx
    r12 = t148;

    // 0x14286043e: mov r10, qword ptr [rbp - 0x48]
    r10 = v7649;

    // 0x142860442: imul r12, r10
    r12 = v8960;

    // 0x142860446: add rdx, r12
    rdx = t149;

    // 0x142860449: add r12, rax
    r12 = t150;

    // 0x14286044c: neg r12
    r12 = t151;

    // 0x14286044f: mov r8, r12
    r8 = v8990;

    // 0x142860452: mov rax, qword ptr [rbp - 0x10]
    rax = v8283;

    // 0x142860456: or rax, qword ptr [rbp - 0x50]
    rax = v8202;

    // 0x14286045a: mov rsi, rax
    rsi = v9002;

    // 0x14286045d: mov rax, qword ptr [rbp - 0x38]
    rax = v3906;

    // 0x142860469: mov r9, qword ptr [rbp - 0x118]
    r9 = v3843;

    // 0x142860470: mov rax, r9
    rax = v9030;

    // 0x142860476: mov rcx, rsi
    rcx = v9009;

    // 0x142860479: mov r11, rsi
    r11 = v9009;

    // 0x142860480: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7787;

    // 0x142860484: or rcx, rdi
    rcx = v9056;

    // 0x14286048b: sub rax, rdx
    rax = t152;

    // 0x14286048e: add rdx, rcx
    rdx = v8974;

    // 0x142860491: sub rax, rcx
    rax = v9069;

    // 0x142860494: sub r8, rcx
    r8 = v8998;

    // 0x142860497: mov r12, qword ptr [rbp - 0x60]
    r12 = v8438;

    // 0x14286049f: add rdx, rax
    rdx = v9077;

    // 0x1428604a2: sub r8, rax
    r8 = v9093;

    // 0x1428604a9: add r8, rdx
    r8 = v9107;

    // 0x1428604cc: mov r13, qword ptr [rbp - 0x190]
    r13 = v3379;

    // 0x1428604d3: add r13, rax
    r13 = t153;

    // 0x1428604eb: mov rsi, r10
    rsi = v8968;

    // 0x1428604ee: or rsi, rax
    rsi = v9188;

    // 0x1428604f1: or rsi, rdi
    rsi = v9190;

    // 0x1428604f4: mov rdi, r11
    rdi = v9043;

    // 0x1428604f7: or rdi, rsi
    rdi = v9197;

    // 0x1428604fa: imul rdi, r13
    rdi = v9156;

    // 0x1428604fe: mov rcx, r9
    rcx = v9030;

    // 0x14286050a: mov r11, r9
    r11 = v9030;

    // 0x14286051b: mov r15, rcx
    r15 = v9217;

    // 0x1428605ab: add r9, r11
    r9 = v9485;

    // 0x1428605bb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3364;

    // 0x1428605c2: sub rcx, rdi
    rcx = t154;

    // 0x1428605c5: add r9, rcx
    r9 = t155;

    // 0x1428605c8: mov rcx, r13
    rcx = v9156;

    // 0x1428605ce: add rdi, r8
    rdi = t156;

    // 0x1428605d5: sub rcx, r9
    rcx = v9537;

    // 0x1428605d8: add rdi, r9
    rdi = v9545;

    // 0x1428605e5: add rax, rdi
    rax = t157;

    // 0x1428605e8: mov r14, qword ptr [rbp - 0x18]
    r14 = v8891;

    // 0x1428605f0: add rax, rcx
    rax = v9575;

    // 0x1428605fa: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4488;

    // 0x14286060c: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4582;

    // 0x142860613: mov rcx, rdx
    rcx = v9627;

    // 0x142860619: mov rdi, rdx
    rdi = v9627;

    // 0x14286061c: mov r9, rdx
    r9 = v9627;

    // 0x14286064b: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3415;

    // 0x142860652: add r8, rdx
    r8 = t158;

    // 0x142860655: imul rsi, r8
    rsi = v9669;

    // 0x142860659: mov r10, qword ptr [rbp - 0x28]
    r10 = v4650;

    // 0x142860679: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4641;

    // 0x14286069d: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3400;

    // 0x1428606a4: sub rdi, rsi
    rdi = t159;

    // 0x1428606a7: add rdi, rdx
    rdi = t160;

    // 0x1428606aa: add rdi, rcx
    rdi = t161;

    // 0x1428606ad: mov r15, qword ptr [rbp - 0x50]
    r15 = v8202;

    // 0x1428606b5: sub r8, rsi
    r8 = t162;

    // 0x1428606b8: sub r8, rdi
    r8 = v9807;

    // 0x1428606bb: mov r9, r14
    r9 = v9583;

    // 0x1428606be: mov r10, r14
    r10 = v9583;

    // 0x1428606c1: or r10, r12
    r10 = v9101;

    // 0x1428606c8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8283;

    // 0x1428606cc: or rcx, r10
    rcx = v9827;

    // 0x1428606d3: add rsi, rax
    rsi = t163;

    // 0x1428606d6: add rsi, rdi
    rsi = v9858;

    // 0x1428606e3: add rax, rsi
    rax = t164;

    // 0x1428606e6: add rax, rcx
    rax = v9876;

    // 0x1428606ed: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2862;

    // 0x1428606f4: mov r10, rsi
    r10 = v9903;

    // 0x1428606f7: or r10, r12
    r10 = v9905;

    // 0x1428606fa: mov r11, qword ptr [rbp - 0x48]
    r11 = v7649;

    // 0x142860701: mov r14, qword ptr [rbp - 0x40]
    r14 = v7787;

    // 0x142860705: or r10, r14
    r10 = v9916;

    // 0x142860708: or r10, qword ptr [rbp - 0x68]
    r10 = v9925;

    // 0x14286070c: or r10, r9
    r10 = v9932;

    // 0x142860719: imul rax, r10
    rax = v9946;

    // 0x14286072a: imul rcx, qword ptr [rbp - 0x30]
    rcx = v3021;

    // 0x142860733: mov r12, qword ptr [rbp - 0x38]
    r12 = v3906;

    // 0x14286073f: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3023;

    // 0x142860746: sub rcx, r13
    rcx = t165;

    // 0x142860749: mov rdx, r13
    rdx = v9608;

    // 0x142860754: or r13, r9
    r13 = v10004;

    // 0x142860757: imul r13, rcx
    r13 = v9992;

    // 0x14286075b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3036;

    // 0x142860762: mov r8, rdi
    r8 = v10022;

    // 0x142860765: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3114;

    // 0x14286076f: imul r8, rsi
    r8 = v10028;

    // 0x142860788: add rdi, rax
    rdi = v10050;

    // 0x14286078b: mov r9, rsi
    r9 = v9903;

    // 0x142860792: sub rax, r9
    rax = v10050;

    // 0x142860795: mov rbx, qword ptr [rbp - 0x180]
    rbx = v7069;

    // 0x14286079c: add rbx, rax
    rbx = v10080;

    // 0x14286079f: imul rbx, r11
    rbx = v10082;

    // 0x1428607a3: sub rdi, r9
    rdi = v10058;

    // 0x1428607a9: mov r11, rdx
    r11 = v10000;

    // 0x1428607ac: add r13, rdx
    r13 = t166;

    // 0x1428607af: mov rsi, rdi
    rsi = v10102;

    // 0x1428607b6: add r11, rax
    r11 = v10110;

    // 0x1428607b9: sub r11, rsi
    r11 = v10126;

    // 0x1428607c3: sub rdi, rsi
    rdi = v10102;

    // 0x1428607c6: sub rdi, r11
    rdi = v10154;

    // 0x1428607d6: add r15, rax
    r15 = v10172;

    // 0x1428607d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8283;

    // 0x1428607e1: sub r15, rsi
    r15 = v10179;

    // 0x1428607e7: sub r15, r11
    r15 = v10201;

    // 0x1428607ea: sub r15, rdx
    r15 = v10209;

    // 0x14286080f: add rax, r9
    rax = v10068;

    // 0x142860812: add rax, rbx
    rax = v10090;

    // 0x142860815: add rax, rsi
    rax = v10257;

    // 0x142860818: add rax, r11
    rax = v10265;

    // 0x14286081b: sub rdi, rdx
    rdi = v10162;

    // 0x14286081e: add rax, rdx
    rax = v10273;

    // 0x142860821: mov r8, qword ptr [rbp - 0x60]
    r8 = v8438;

    // 0x142860829: sub rdi, rcx
    rdi = v10281;

    // 0x14286082c: add rax, rcx
    rax = v10289;

    // 0x14286082f: mov r11, qword ptr [rbp - 0x18]
    r11 = v8891;

    // 0x142860837: add rax, rdi
    rax = v10311;

    // 0x14286083a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3049;

    // 0x142860841: mov r9, qword ptr [rbp - 0x118]
    r9 = v3843;

    // 0x142860848: sub rcx, r9
    rcx = t167;

    // 0x14286084d: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7977;

    // 0x142860854: or rsi, qword ptr [rbp - 0x178]
    rsi = t168;

    // 0x14286085b: sete dl
    rdx = t169;

    // 0x14286085e: mov r14, qword ptr [rbp - 0x20]
    r14 = v8101;

    // 0x142860862: and r14d, edx
    r14 = t170;

    // 0x142860865: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4341;

    // 0x14286086c: or rsi, qword ptr [rbp - 0x1b8]
    rsi = t171;

    // 0x142860873: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v3515;

    // 0x14286087a: or r14, rdx
    r14 = t172;

    // 0x142860881: or rsi, qword ptr [rbp - 0x1a8]
    rsi = t173;

    // 0x142860888: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x14286088f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8915;

    // 0x142860897: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9127;

    // 0x1428608a3: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9589;

    // 0x1428608af: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9884;

    // 0x1428608bb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9962;

    // 0x1428608d7: setne al
    rax = t174;

    // 0x1428608da: or dl, al
    rdx = t175;

    // 0x1428608dc: movzx eax, dl
    rax = t176;

    // 0x1428608df: mov edx, r14d
    rdx = t177;

    // 0x1428608e2: and edx, eax
    rdx = t178;

    // 0x1428608e4: or rdx, qword ptr [rbp - 0x28]
    rdx = v10515;

    // 0x1428608e8: imul rdx, rcx
    rdx = t179;

    // 0x1428608ec: add rdx, r9
    rdx = t180;

    // 0x142860901: imul rax, r10
    rax = v10552;

    // 0x142860912: imul rcx, qword ptr [rbp - 0x120]
    rcx = v3062;

    // 0x142860922: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9170;

    // 0x142860929: mov rsi, rdx
    rsi = v10583;

    // 0x14286092c: or rsi, r8
    rsi = v10297;

    // 0x14286092f: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7649;

    // 0x142860933: or rsi, rbx
    rsi = v10594;

    // 0x142860936: mov r8, qword ptr [rbp - 0x40]
    r8 = v7787;

    // 0x14286093a: or rsi, r8
    rsi = v10596;

    // 0x14286093d: or rsi, qword ptr [rbp - 0x68]
    rsi = v10605;

    // 0x142860941: or rsi, r11
    rsi = v10612;

    // 0x142860944: imul rsi, qword ptr [rbp - 0x1e0]
    rsi = v2963;

    // 0x142860956: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v2831;

    // 0x14286095d: imul rax, r15
    rax = t181;

    // 0x142860961: add rsi, rax
    rsi = t182;

    // 0x14286096e: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3101;

    // 0x142860975: sub rdi, r11
    rdi = v10650;

    // 0x14286097d: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v3088;

    // 0x142860984: sbb r10, r9
    r10 = v10662;

    // 0x142860990: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3548;

    // 0x142860999: mov r14, qword ptr [rbp - 0x38]
    r14 = v3906;

    // 0x1428609a0: or rcx, rdx
    rcx = v10583;

    // 0x1428609a6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8581;

    // 0x1428609af: mov al, byte ptr [rbp - 0xb0]
    rax = t183;

    // 0x1428609b5: or al, byte ptr [rbp - 2]
    rax = t184;

    // 0x1428609b8: or al, byte ptr [rbp - 0xb8]
    rax = t185;

    // 0x1428609be: or rcx, rbx
    rcx = v10594;

    // 0x1428609c1: mov r13, qword ptr [rbp - 0x80]
    r13 = v3486;

    // 0x1428609cb: or rax, rcx
    rax = v10733;

    // 0x1428609ce: mov ecx, dword ptr [rbp - 0x104]
    rcx = t186;

    // 0x1428609d4: and cl, byte ptr [rbp - 0x108]
    rcx = t187;

    // 0x1428609da: and cl, r13b
    rcx = t188;

    // 0x1428609e6: mov r13, r8
    r13 = v10603;

    // 0x1428609e9: or rax, r8
    rax = v10751;

    // 0x1428609ec: or rax, rcx
    rax = v10786;

    // 0x1428609ef: or rax, rdx
    rax = v10793;

    // 0x1428609f2: mov rcx, r10
    rcx = v10664;

    // 0x1428609fc: add rdx, rcx
    rdx = v10809;

    // 0x1428609ff: add rax, r11
    rax = v10648;

    // 0x142860a27: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6262;

    // 0x142860a4a: add rdx, qword ptr [rbp - 0x100]
    rdx = t189;

    // 0x142860a51: add r15, rcx
    r15 = t190;

    // 0x142860a54: add rdx, rcx
    rdx = t191;

    // 0x142860a57: mov r11, qword ptr [rbp - 0x10]
    r11 = v8283;

    // 0x142860a5b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10384;

    // 0x142860a5f: or rdi, r11
    rdi = v10924;

    // 0x142860a62: imul rdi, r15
    rdi = t192;

    // 0x142860a66: sub rdx, rdi
    rdx = t193;

    // 0x142860a73: add rcx, rdx
    rcx = t194;

    // 0x142860a76: add rax, rdi
    rax = t195;

    // 0x142860a79: mov rdx, r15
    rdx = v10906;

    // 0x142860a7c: sub rdx, rdi
    rdx = t196;

    // 0x142860a7f: mov r15, qword ptr [rbp - 0x60]
    r15 = v8438;

    // 0x142860a87: add rax, rcx
    rax = v10955;

    // 0x142860a8a: sub rdx, rcx
    rdx = v10965;

    // 0x142860a8d: mov r14, qword ptr [rbp - 0x18]
    r14 = v8891;

    // 0x142860a95: add rdx, rax
    rdx = v10979;

    // 0x142860aaa: mov r8, qword ptr [rbp - 0x88]
    r8 = v2862;

    // 0x142860ab1: imul rcx, r8
    rcx = v11020;

    // 0x142860acd: sub rcx, rax
    rcx = v11024;

    // 0x142860add: mov r9, qword ptr [rbp - 0x50]
    r9 = v8202;

    // 0x142860ae5: sub rcx, rdx
    rcx = v11050;

    // 0x142860af5: add rsi, qword ptr [rbp - 0xc0]
    rsi = t197;

    // 0x142860b07: sub rcx, rsi
    rcx = v11100;

    // 0x142860b21: imul rcx, r8
    rcx = v11130;

    // 0x142860b2c: add rcx, rax
    rcx = v11136;

    // 0x142860b2f: add rcx, rdx
    rcx = v11144;

    // 0x142860b32: add rcx, rsi
    rcx = v11152;

    // 0x142860b46: add rax, rdi
    rax = v11170;

    // 0x142860b63: mov rdi, r8
    rdi = v11022;

    // 0x142860b66: imul r10, r8
    r10 = v11205;

    // 0x142860b74: imul rdi, rax
    rdi = v11219;

    // 0x142860b85: imul rax, rbx
    rax = v11227;

    // 0x142860b9d: sub rdi, rcx
    rdi = v11239;

    // 0x142860bb1: sub rdi, rdx
    rdi = v11261;

    // 0x142860bc5: sub rdi, rsi
    rdi = v11283;

    // 0x142860bc8: mov r9, rdi
    r9 = v11305;

    // 0x142860bdc: sub r9, rdi
    r9 = v11313;

    // 0x142860bf0: mov r9, r10
    r9 = v11215;

    // 0x142860bfd: add r9, rcx
    r9 = v11361;

    // 0x142860c00: add r9, rdx
    r9 = v11369;

    // 0x142860c03: add r9, rsi
    r9 = v11377;

    // 0x142860c06: add r9, rdi
    r9 = v11385;

    // 0x142860c09: add r9, r8
    r9 = v11393;

    // 0x142860c24: pop rbp
    rbp = v2057;

    // 0x140492d5e: mov rsp, r12
    rsp = v10409;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10424;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10437;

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
    rsi = v10450;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10112;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10325;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10533;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10568;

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
    rdi = v10638;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11001;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140492d6e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x1403b645b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aa7e2e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aa7e3c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141aa7e4e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9c;
    *(uint8_t*)0x7fff001fefe6 = 0x24;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x8a;
    *(uint8_t*)0x7fff001fefe3 = 0x2d;
    *(uint8_t*)0x7fff001fefe2 = 0xc1;
    *(uint8_t*)0x7fff001fefe1 = 0x29;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141aa7e63: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x5c;
    *(uint8_t*)0x7fff001fefee = 0xdb;
    *(uint8_t*)0x7fff001fefed = 0xd1;
    *(uint8_t*)0x7fff001fefec = 0xdb;
    *(uint8_t*)0x7fff001fefeb = 0x4;
    *(uint8_t*)0x7fff001fefea = 0xe6;
    *(uint8_t*)0x7fff001fefe9 = 0x7e;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x14285f09d: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14285f0b0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x14285f0bf: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = t282;
    *(uint8_t*)0x7fff001fec46 = t283;
    *(uint8_t*)0x7fff001fec45 = t284;
    *(uint8_t*)0x7fff001fec44 = t285;
    *(uint8_t*)0x7fff001fec43 = t286;
    *(uint8_t*)0x7fff001fec42 = t287;
    *(uint8_t*)0x7fff001fec41 = t288;
    *(uint64_t*)0x7fff001fec40 = v2831;

    // 0x14285f0d1: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0xb704a7;

    // 0x14285f11e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x22861b8ab9c869e8;

    // 0x14285f153: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = t289;
    *(uint8_t*)0x7fff001fec56 = t290;
    *(uint8_t*)0x7fff001fec55 = t291;
    *(uint8_t*)0x7fff001fec54 = t292;
    *(uint8_t*)0x7fff001fec53 = t293;
    *(uint8_t*)0x7fff001fec52 = t294;
    *(uint8_t*)0x7fff001fec51 = t295;
    *(uint64_t*)0x7fff001fec50 = v2963;

    // 0x14285f15e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xee;
    *(uint8_t*)0x7fff001fed06 = 0x84;
    *(uint8_t*)0x7fff001fed05 = 0x95;
    *(uint8_t*)0x7fff001fed04 = 0xed;
    *(uint8_t*)0x7fff001fed03 = 0xe9;
    *(uint8_t*)0x7fff001fed02 = 0xf5;
    *(uint8_t*)0x7fff001fed01 = 0x46;
    *(uint64_t*)0x7fff001fed00 = v2982;

    // 0x14285f16a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t296;
    *(uint8_t*)0x7fff001fedce = t297;
    *(uint8_t*)0x7fff001fedcd = t298;
    *(uint8_t*)0x7fff001fedcc = t299;
    *(uint8_t*)0x7fff001fedcb = t300;
    *(uint8_t*)0x7fff001fedca = t301;
    *(uint8_t*)0x7fff001fedc9 = t302;
    *(uint64_t*)0x7fff001fedc8 = v2995;

    // 0x14285f173: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t303;
    *(uint8_t*)0x7fff001fedd6 = t304;
    *(uint8_t*)0x7fff001fedd5 = t305;
    *(uint8_t*)0x7fff001fedd4 = t306;
    *(uint8_t*)0x7fff001fedd3 = t307;
    *(uint8_t*)0x7fff001fedd2 = t308;
    *(uint8_t*)0x7fff001fedd1 = t309;
    *(uint64_t*)0x7fff001fedd0 = v3008;

    // 0x14285f187: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t310;
    *(uint8_t*)0x7fff001fec6e = t311;
    *(uint8_t*)0x7fff001fec6d = t312;
    *(uint8_t*)0x7fff001fec6c = t313;
    *(uint8_t*)0x7fff001fec6b = t314;
    *(uint8_t*)0x7fff001fec6a = t315;
    *(uint8_t*)0x7fff001fec69 = t316;
    *(uint64_t*)0x7fff001fec68 = v3023;

    // 0x14285f196: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3036;

    // 0x14285f1a5: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t317;
    *(uint8_t*)0x7fff001fed36 = t318;
    *(uint8_t*)0x7fff001fed35 = t319;
    *(uint8_t*)0x7fff001fed34 = t320;
    *(uint8_t*)0x7fff001fed33 = t321;
    *(uint8_t*)0x7fff001fed32 = t322;
    *(uint8_t*)0x7fff001fed31 = t323;
    *(uint64_t*)0x7fff001fed30 = v3049;

    // 0x14285f1b4: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t324;
    *(uint8_t*)0x7fff001fed16 = t325;
    *(uint8_t*)0x7fff001fed15 = t326;
    *(uint8_t*)0x7fff001fed14 = t327;
    *(uint8_t*)0x7fff001fed13 = t328;
    *(uint8_t*)0x7fff001fed12 = t329;
    *(uint8_t*)0x7fff001fed11 = t330;
    *(uint64_t*)0x7fff001fed10 = v3062;

    // 0x14285f1c3: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t331;
    *(uint8_t*)0x7fff001fed3e = t332;
    *(uint8_t*)0x7fff001fed3d = t333;
    *(uint8_t*)0x7fff001fed3c = t334;
    *(uint8_t*)0x7fff001fed3b = t335;
    *(uint8_t*)0x7fff001fed3a = t336;
    *(uint8_t*)0x7fff001fed39 = t337;
    *(uint64_t*)0x7fff001fed38 = v3075;

    // 0x14285f1d2: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3088;

    // 0x14285f1e1: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3101;

    // 0x14285f1f0: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xe8;
    *(uint8_t*)0x7fff001fed0e = 0x59;
    *(uint8_t*)0x7fff001fed0d = 0x85;
    *(uint8_t*)0x7fff001fed0c = 0xf7;
    *(uint8_t*)0x7fff001fed0b = 0x99;
    *(uint8_t*)0x7fff001fed0a = 0xef;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v3114;

    // 0x14285f22c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2862;

    // 0x14285f240: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v2929;

    // 0x14285f248: movdqu xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14285f287: mov dword ptr [rax + rcx], edx
    *(uint32_t*)0x7fff001fecf0 = 0xf228375d;

    // 0x14285f2a4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3325;

    // 0x14285f2c6: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3364;

    // 0x14285f2d0: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t338;
    *(uint8_t*)0x7fff001feca6 = t339;
    *(uint8_t*)0x7fff001feca5 = t340;
    *(uint8_t*)0x7fff001feca4 = t341;
    *(uint8_t*)0x7fff001feca3 = t342;
    *(uint8_t*)0x7fff001feca2 = t343;
    *(uint8_t*)0x7fff001feca1 = t344;
    *(uint64_t*)0x7fff001feca0 = v3379;

    // 0x14285f2e9: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x2e;
    *(uint8_t*)0x7fff001fec76 = 0x79;
    *(uint8_t*)0x7fff001fec75 = 0xe8;
    *(uint8_t*)0x7fff001fec74 = 0x63;
    *(uint8_t*)0x7fff001fec73 = 0xe6;
    *(uint8_t*)0x7fff001fec72 = 0x8c;
    *(uint8_t*)0x7fff001fec71 = 0x8c;
    *(uint64_t*)0x7fff001fec70 = v3400;

    // 0x14285f2f3: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t345;
    *(uint8_t*)0x7fff001fec86 = t346;
    *(uint8_t*)0x7fff001fec85 = t347;
    *(uint8_t*)0x7fff001fec84 = t348;
    *(uint8_t*)0x7fff001fec83 = t349;
    *(uint8_t*)0x7fff001fec82 = t350;
    *(uint8_t*)0x7fff001fec81 = t351;
    *(uint64_t*)0x7fff001fec80 = v3415;

    // 0x14285f304: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x61f82e895995392b;

    // 0x14285f307: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14285f317: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x61f82e895995392c;

    // 0x14285f32d: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xeba3a5b17d46ea88;

    // 0x14285f337: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3486;

    // 0x14285f345: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xeba3a5b17d46ea87;

    // 0x14285f354: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3515;

    // 0x14285f361: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3530;

    // 0x14285f3ad: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3021;

    // 0x14285f3b4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3628;

    // 0x14285f405: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x1240;

    // 0x14285f41c: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14285f446: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3548;

    // 0x14285f46a: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3856;

    // 0x14285f4b6: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0x28;
    *(uint8_t*)0x7fff001fed19 = 0x37;
    *(uint64_t*)0x7fff001fed18 = v3843;

    // 0x14285f4cc: cmp r10, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x14285f4cf: adc edx, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x14285f548: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t354;
    *(uint8_t*)0x7fff001fec7e = t355;
    *(uint8_t*)0x7fff001fec7d = t356;
    *(uint8_t*)0x7fff001fec7c = t357;
    *(uint8_t*)0x7fff001fec7b = t358;
    *(uint8_t*)0x7fff001fec7a = t359;
    *(uint8_t*)0x7fff001fec79 = t360;
    *(uint64_t*)0x7fff001fec78 = v4120;

    // 0x14285f552: mov edx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x14285f554: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = t362;
    *(uint32_t*)0x7fff001fed24 = t361;

    // 0x14285f567: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t363;
    *(uint8_t*)0x7fff001fed96 = t364;
    *(uint8_t*)0x7fff001fed95 = t365;
    *(uint8_t*)0x7fff001fed94 = t366;
    *(uint8_t*)0x7fff001fed93 = t367;
    *(uint8_t*)0x7fff001fed92 = t368;
    *(uint8_t*)0x7fff001fed91 = t369;
    *(uint64_t*)0x7fff001fed90 = v4049;

    // 0x14285f590: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t370;
    *(uint8_t*)0x7fff001fee1e = t371;
    *(uint8_t*)0x7fff001fee1d = t372;
    *(uint8_t*)0x7fff001fee1c = t373;
    *(uint8_t*)0x7fff001fee1b = t374;
    *(uint8_t*)0x7fff001fee1a = t375;
    *(uint8_t*)0x7fff001fee19 = t376;
    *(uint64_t*)0x7fff001fee18 = v4109;

    // 0x14285f5a3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t377;
    *(uint8_t*)0x7fff001fec8e = t378;
    *(uint8_t*)0x7fff001fec8d = t379;
    *(uint8_t*)0x7fff001fec8c = t380;
    *(uint8_t*)0x7fff001fec8b = t381;
    *(uint8_t*)0x7fff001fec8a = t382;
    *(uint8_t*)0x7fff001fec89 = t383;
    *(uint64_t*)0x7fff001fec88 = v4239;

    // 0x14285f5ad: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = t384;
    *(uint32_t*)0x7fff001fed28 = t385;

    // 0x14285f5df: and eax, edx
    *(bytes<0>*)<sym> = t386;

    // 0x14285f5f3: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t387;
    *(uint8_t*)0x7fff001fec96 = t388;
    *(uint8_t*)0x7fff001fec95 = t389;
    *(uint8_t*)0x7fff001fec94 = t390;
    *(uint8_t*)0x7fff001fec93 = t391;
    *(uint8_t*)0x7fff001fec92 = t392;
    *(uint8_t*)0x7fff001fec91 = t393;
    *(uint64_t*)0x7fff001fec90 = v4341;

    // 0x14285f5fd: mov edx, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x14285f5ff: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = t395;
    *(uint32_t*)0x7fff001fed2c = t394;

    // 0x14285f619: and eax, edx
    *(bytes<0>*)<sym> = t396;

    // 0x14285f622: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
    *(uint64_t*)0x7fff001fee20 = v4392;

    // 0x14285f638: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x5c;
    *(uint8_t*)0x7fff001fedfe = 0xdb;
    *(uint8_t*)0x7fff001fedfd = 0xd1;
    *(uint8_t*)0x7fff001fedfc = 0xdb;
    *(uint8_t*)0x7fff001fedfb = 0x4;
    *(uint8_t*)0x7fff001fedfa = 0xe6;
    *(uint8_t*)0x7fff001fedf9 = 0x7e;
    *(uint64_t*)0x7fff001fedf8 = v3906;

    // 0x14285f6b7: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0xeb;
    *(uint8_t*)0x7fff001fecaa = 0x58;
    *(uint8_t*)0x7fff001feca9 = 0xfd;
    *(uint64_t*)0x7fff001feca8 = v4582;

    // 0x14285f6f2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4650;

    // 0x14285f703: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x14285f70d: cmp r10, rbx
    *(bytes<0>*)<sym> = 0xfffffffe9fafde00;

    // 0x14285f717: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbcaa511a;

    // 0x14285f71d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4625;

    // 0x14285f724: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4641;

    // 0x14285f745: mov qword ptr [r10 + r9], rbx
    *(uint64_t*)0x7fff001fecf0 = v4784;

    // 0x14285f791: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xf2;
    *(uint8_t*)0x7fff001fed52 = 0x28;
    *(uint8_t*)0x7fff001fed51 = 0x37;
    *(uint64_t*)0x7fff001fed50 = v4488;

    // 0x14285f7da: cmp r10, rbx
    *(bytes<0>*)<sym> = 0xffffffffffbfd600;

    // 0x14285f7e4: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xca21d92;

    // 0x14285f880: cmp r14, r13
    *(bytes<0>*)<sym> = 0xffffffff1c000000;

    // 0x14285f890: mov qword ptr [rdi + r9], rbx
    *(uint64_t*)0x7fff001fecf0 = v5027;

    // 0x14285f896: cmp r13, r12
    *(bytes<0>*)<sym> = 0xf2283700;

    // 0x14285f8bc: mov qword ptr [rax + r10], rcx
    *(uint64_t*)0x7fff001fecf0 = v5261;

    // 0x14285f944: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xffffffff5c000000;

    // 0x14285f94e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf2283700;

    // 0x14285f973: mov qword ptr [rax + r9], rcx
    *(uint64_t*)0x7fff001fecf0 = v5497;

    // 0x14285f9fb: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xf2283700;

    // 0x14285fa08: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x404000;

    // 0x14285fa26: mov qword ptr [rax + r9], r10
    *(uint64_t*)0x7fff001fecf0 = v5717;

    // 0x14285fa66: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t404;
    *(uint8_t*)0x7fff001fed7e = t405;
    *(uint8_t*)0x7fff001fed7d = t406;
    *(uint8_t*)0x7fff001fed7c = t407;
    *(uint8_t*)0x7fff001fed7b = t408;
    *(uint8_t*)0x7fff001fed7a = t409;
    *(uint8_t*)0x7fff001fed79 = t410;
    *(uint64_t*)0x7fff001fed78 = v5802;

    // 0x14285fa9c: cmp rdi, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0xffffffff9f0f1154;

    // 0x14285faae: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffff24102200;

    // 0x14285fac2: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xc4;
    *(uint8_t*)0x7fff001fed86 = 0x40;
    *(uint8_t*)0x7fff001fed85 = 0xfb;
    *(uint8_t*)0x7fff001fed84 = 0x5;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0x27;
    *(uint8_t*)0x7fff001fed81 = 0x26;
    *(uint64_t*)0x7fff001fed80 = v5936;

    // 0x14285fafe: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t411;
    *(uint8_t*)0x7fff001fed76 = t412;
    *(uint8_t*)0x7fff001fed75 = t413;
    *(uint8_t*)0x7fff001fed74 = t414;
    *(uint8_t*)0x7fff001fed73 = t415;
    *(uint8_t*)0x7fff001fed72 = t416;
    *(uint8_t*)0x7fff001fed71 = t417;
    *(uint64_t*)0x7fff001fed70 = v6015;

    // 0x14285fb44: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffef2283700;

    // 0x14285fb4d: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xfffffffe60502600;

    // 0x14285fb9e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t418;
    *(uint8_t*)0x7fff001fedc6 = t419;
    *(uint8_t*)0x7fff001fedc5 = t420;
    *(uint8_t*)0x7fff001fedc4 = t421;
    *(uint8_t*)0x7fff001fedc3 = t422;
    *(uint8_t*)0x7fff001fedc2 = t423;
    *(uint8_t*)0x7fff001fedc1 = t424;
    *(uint64_t*)0x7fff001fedc0 = v6236;

    // 0x14285fba9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x7;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0xe3;
    *(uint8_t*)0x7fff001fedbb = 0xcb;
    *(uint8_t*)0x7fff001fedba = 0x51;
    *(uint8_t*)0x7fff001fedb9 = 0xac;
    *(uint64_t*)0x7fff001fedb8 = v6262;

    // 0x14285fc3c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v6429;

    // 0x14285fcd5: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6616;

    // 0x14285fcee: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6651;

    // 0x14285fd3d: cmp rdx, rsi
    *(bytes<0>*)<sym> = v6525;

    // 0x14285fd44: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6675;

    // 0x14285fd59: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x14285fd65: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14285fda5: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14285fdb2: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14285fdbf: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x11cfb9eb;

    // 0x14285fe28: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfffffffef2283700;

    // 0x14285fe35: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffffffffc0506a00;

    // 0x14285fe66: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xb4;
    *(uint8_t*)0x7fff001fecb6 = 0x73;
    *(uint8_t*)0x7fff001fecb5 = 0xee;
    *(uint8_t*)0x7fff001fecb4 = 0x7a;
    *(uint8_t*)0x7fff001fecb3 = 0xc7;
    *(uint8_t*)0x7fff001fecb2 = 0xc8;
    *(uint8_t*)0x7fff001fecb1 = 0xba;
    *(uint64_t*)0x7fff001fecb0 = v7069;

    // 0x14285fe8a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xb4;
    *(uint8_t*)0x7fff001fecd6 = 0x73;
    *(uint8_t*)0x7fff001fecd5 = 0xee;
    *(uint8_t*)0x7fff001fecd4 = 0x7a;
    *(uint8_t*)0x7fff001fecd3 = 0xc7;
    *(uint8_t*)0x7fff001fecd2 = 0xc8;
    *(uint8_t*)0x7fff001fecd1 = 0xba;
    *(uint64_t*)0x7fff001fecd0 = v7268;

    // 0x14285ff9d: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x3f;
    *(uint8_t*)0x7fff001fed6e = 0x38;
    *(uint8_t*)0x7fff001fed6d = 0xdb;
    *(uint8_t*)0x7fff001fed6c = 0xfc;
    *(uint8_t*)0x7fff001fed6b = 0x4f;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x3e;
    *(uint64_t*)0x7fff001fed68 = v7585;

    // 0x14285fff4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7649;

    // 0x14285fffc: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x69;
    *(uint8_t*)0x7fff001fecde = 0x61;
    *(uint8_t*)0x7fff001fecdd = 0x46;
    *(uint8_t*)0x7fff001fecdc = 0x33;
    *(uint8_t*)0x7fff001fecdb = 0x15;
    *(uint8_t*)0x7fff001fecda = 0xcf;
    *(uint8_t*)0x7fff001fecd9 = 0xf3;
    *(uint64_t*)0x7fff001fecd8 = v7667;

    // 0x142860065: mov qword ptr [rcx + rbx], r10
    *(uint64_t*)0x7fff001fecf0 = v7774;

    // 0x14286006f: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7787;

    // 0x1428600aa: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7869;

    // 0x1428600c1: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t425;
    *(uint8_t*)0x7fff001fecbe = t426;
    *(uint8_t*)0x7fff001fecbd = t427;
    *(uint8_t*)0x7fff001fecbc = t428;
    *(uint8_t*)0x7fff001fecbb = t429;
    *(uint8_t*)0x7fff001fecba = t430;
    *(uint8_t*)0x7fff001fecb9 = t431;
    *(uint64_t*)0x7fff001fecb8 = v7893;

    // 0x14286010f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t432;
    *(uint8_t*)0x7fff001fecc6 = t433;
    *(uint8_t*)0x7fff001fecc5 = t434;
    *(uint8_t*)0x7fff001fecc4 = t435;
    *(uint8_t*)0x7fff001fecc3 = t436;
    *(uint8_t*)0x7fff001fecc2 = t437;
    *(uint8_t*)0x7fff001fecc1 = t438;
    *(uint64_t*)0x7fff001fecc0 = v7977;

    // 0x142860156: mov qword ptr [rcx + r15], r8
    *(uint64_t*)0x7fff001fecf0 = v8041;

    // 0x142860164: mov eax, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x142860175: cmp r9, rcx
    *(bytes<0>*)<sym> = t440;

    // 0x14286017b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8101;

    // 0x142860182: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t441;
    *(uint8_t*)0x7fff001fee2e = t441;

    // 0x1428601b9: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t442;
    *(uint8_t*)0x7fff001fed76 = t443;
    *(uint8_t*)0x7fff001fed75 = t444;
    *(uint8_t*)0x7fff001fed74 = t445;
    *(uint8_t*)0x7fff001fed73 = t446;
    *(uint8_t*)0x7fff001fed72 = t447;
    *(uint8_t*)0x7fff001fed71 = t448;
    *(uint64_t*)0x7fff001fed70 = v8171;

    // 0x1428601c2: movzx eax, al
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x1428601cb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8202;

    // 0x1428601e3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8238;

    // 0x142860203: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8283;

    // 0x142860287: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8438;

    // 0x14286028f: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8451;

    // 0x1428602a3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf484933afd0f9bc2;

    // 0x1428602a9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1428602e6: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8533;

    // 0x142860300: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd15512b7c73c1450;

    // 0x142860309: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8581;

    // 0x14286034d: mov qword ptr [r10 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v8642;

    // 0x142860358: mov r10d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x142860370: cmp r14, r8
    *(bytes<0>*)<sym> = 0x8c858d08a389ff88;

    // 0x142860378: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1428603aa: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0xf1;
    *(uint8_t*)0x7fff001fed8d = 0x84;
    *(uint8_t*)0x7fff001fed8c = 0x6b;
    *(uint8_t*)0x7fff001fed8b = 0xca;
    *(uint8_t*)0x7fff001fed8a = 0xc4;
    *(uint8_t*)0x7fff001fed89 = 0xd1;
    *(uint64_t*)0x7fff001fed88 = v8767;

    // 0x14286040d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8891;

    // 0x142860414: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x80;
    *(uint8_t*)0x7fff001fedc6 = 0x5;
    *(uint8_t*)0x7fff001fedc5 = 0x45;
    *(uint8_t*)0x7fff001fedc4 = 0x5d;
    *(uint8_t*)0x7fff001fedc3 = 0xb5;
    *(uint8_t*)0x7fff001fedc2 = 0x1d;
    *(uint8_t*)0x7fff001fedc1 = 0x15;
    *(uint64_t*)0x7fff001fedc0 = v8915;

    // 0x14286047c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9009;

    // 0x1428604ac: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v9127;

    // 0x1428604e4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9170;

    // 0x142860523: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xfe283700;

    // 0x14286052b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x14286055f: cmp ebx, 0x7f
    *(bytes<0>*)<sym> = 0x3d;

    // 0x142860569: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3d;

    // 0x14286057c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffffff80;

    // 0x142860589: test r10d, 0x3ffff81
    *(bytes<0>*)<sym> = 0x3ffff80;

    // 0x1428605f3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t459;
    *(uint8_t*)0x7fff001fed66 = t460;
    *(uint8_t*)0x7fff001fed65 = t461;
    *(uint8_t*)0x7fff001fed64 = t462;
    *(uint8_t*)0x7fff001fed63 = t463;
    *(uint8_t*)0x7fff001fed62 = t464;
    *(uint8_t*)0x7fff001fed61 = t465;
    *(uint64_t*)0x7fff001fed60 = v9589;

    // 0x142860669: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffffe1fbff400;

    // 0x142860672: cmp r9d, 0x7c98633d
    *(bytes<0>*)<sym> = 0x79141b80;

    // 0x1428606c4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9827;

    // 0x1428606e9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v9884;

    // 0x14286072f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v9962;

    // 0x142860862: and r14d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x14286087d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t474;
    *(uint8_t*)0x7fff001fee16 = t475;
    *(uint8_t*)0x7fff001fee15 = t476;
    *(uint8_t*)0x7fff001fee14 = t477;
    *(uint8_t*)0x7fff001fee13 = t478;
    *(uint8_t*)0x7fff001fee12 = t479;
    *(uint8_t*)0x7fff001fee11 = t480;
    *(uint64_t*)0x7fff001fee10 = v10384;

    // 0x142860893: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x80;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0x45;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0x1d;
    *(uint8_t*)0x7fff001fee41 = 0x15;
    *(uint64_t*)0x7fff001fee40 = v10411;

    // 0x14286089e: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
    *(uint64_t*)0x7fff001fee48 = v10424;

    // 0x1428608aa: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
    *(uint64_t*)0x7fff001fee70 = v10437;

    // 0x1428608b3: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t495;
    *(uint8_t*)0x7fff001feece = t496;
    *(uint8_t*)0x7fff001feecd = t497;
    *(uint8_t*)0x7fff001feecc = t498;
    *(uint8_t*)0x7fff001feecb = t499;
    *(uint8_t*)0x7fff001feeca = t500;
    *(uint8_t*)0x7fff001feec9 = t501;
    *(uint64_t*)0x7fff001feec8 = v10450;

    // 0x1428608bf: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v10463;

    // 0x1428608c7: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v10112;

    // 0x1428608cf: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v10325;

    // 0x1428608dc: movzx eax, dl
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x1428608df: mov edx, r14d
    *(bytes<0>*)<sym> = t511;

    // 0x1428608e2: and edx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1428608ef: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t513;
    *(uint8_t*)0x7fff001fef3e = t514;
    *(uint8_t*)0x7fff001fef3d = t515;
    *(uint8_t*)0x7fff001fef3c = t516;
    *(uint8_t*)0x7fff001fef3b = t517;
    *(uint8_t*)0x7fff001fef3a = t518;
    *(uint8_t*)0x7fff001fef39 = t519;
    *(uint64_t*)0x7fff001fef38 = v10533;

    // 0x14286091a: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t520;
    *(uint8_t*)0x7fff001fef46 = t521;
    *(uint8_t*)0x7fff001fef45 = t522;
    *(uint8_t*)0x7fff001fef44 = t523;
    *(uint8_t*)0x7fff001fef43 = t524;
    *(uint8_t*)0x7fff001fef42 = t525;
    *(uint8_t*)0x7fff001fef41 = t526;
    *(uint64_t*)0x7fff001fef40 = v10568;

    // 0x1428609ce: mov ecx, dword ptr [rbp - 0x104]
    *(bytes<0>*)<sym> = t394;

    // 0x142860a05: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v10638;

    // 0x142860a0d: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10834;

    // 0x142860a15: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10826;

    // 0x142860a98: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v11001;

    // 0x142860b49: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x25;
    *(uint8_t*)0x7fff001fefde = 0xb4;
    *(uint8_t*)0x7fff001fefdd = 0xaf;
    *(uint8_t*)0x7fff001fefdc = 0x52;
    *(uint8_t*)0x7fff001fefdb = 0x14;
    *(uint8_t*)0x7fff001fefda = 0x1d;
    *(uint8_t*)0x7fff001fefd9 = 0x66;
    *(uint64_t*)0x7fff001fefd8 = v11182;

    // 0x140492d61: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x140492d66;

    // 0x140492d6e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x140492d72;

    // 0xb473ee7ac7c8cc87: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x21;
```
