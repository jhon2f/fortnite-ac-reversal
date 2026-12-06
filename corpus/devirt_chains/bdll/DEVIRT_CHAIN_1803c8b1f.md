# Devirtualized pseudocode — chain bdll_1803c8b1f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c8b1f` |
| seed | `0x8c192005fc2c3ba1` |
| insns_emulated | `4000` |
| expected_insns | `8148` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18047a8aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3532 |
| raw mem_writes | 2435 |
| stmts after lifting | 5967 |
| constant-only writes before fold | 4833 |
| constant-only writes after fold  | 4833 |
| byte-stores coalesced | 276 |
| stmts killed by DCE | 3504 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1f
   rdx = 0x0
   r12 = 0x1
   r13 = 0x5c0
   rsp = 0x7fff001fea40
   rip = 0x18047a8b1
```

## CSE common sub-expressions

```
    t1 = (v2813 * v2792)
    t2 = (v2928 * v2926)
    t3 = (v2930 + v2782)
    t4 = (v2940 + 0xfffffffffffffc90)
    t5 = (v2956 - v2806)
    t6 = (v2972 + v2964)
    t7 = (v3006 + v2806)
    t8 = (v3014 + v2989)
    t9 = (v3032 ^ v3030)
   t10 = (v3034 * v3030)
   t11 = (v3045 >> 0x3c)
   t12 = (v3070 >> 0x20)
   t13 = zext<?>(v3081)
   t14 = (v3074 >> (zext<64>(extract<7:0>(v3047)) & 0x3f))
   t15 = (v3084 ^ v3041)
   t16 = (v3102 ^ v3100)
   t17 = (v3104 * v3100)
   t18 = (v3115 >> 0x3c)
   t19 = (v3124 >> 0x20)
   t20 = zext<?>(v3135)
   t21 = (v3128 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
   t22 = (v3098 * v3030)
   t23 = (v3138 ^ v3111)
   t24 = (v3149 * v3100)
   t25 = (v3156 ^ v3145)
   t26 = (v3169 ^ v3167)
   t27 = (v3182 * v3167)
   t28 = (v3193 >> 0x3c)
   t29 = (v3202 >> 0x20)
   t30 = zext<?>(v3217)
   t31 = (v3210 >> (zext<64>(extract<7:0>(v3195)) & 0x3f))
   t32 = (v3227 ^ v3160)
   t33 = (v3220 ^ v3189)
   t34 = (v3236 * v3167)
   t35 = (v3243 ^ v3145)
   t36 = (v3265 ^ v3247)
   t37 = (v3267 | v3229)
   t38 = concat(0x0, ((v3286 == 1) ? 0x1 : 0x0))
   t39 = (v3292 ^ v3290)
   t40 = (v3294 * v3290)
   t41 = (v3305 >> 0x3c)
   t42 = (v3314 >> 0x20)
   t43 = zext<?>(v3325)
   t44 = (v3318 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
   t45 = (v3328 ^ v3301)
   t46 = (v3335 * v3290)
   t47 = (v3342 ^ v3145)
   t48 = concat(0x0, ((v3361 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3367)
   t50 = (v3410 ^ v2055)
   t51 = (v3447 * v3375)
   t52 = (v3449 + v2234)
   t53 = zext<?>(v21018)
   t54 = zext<?>(v21021)
   t55 = zext<?>(v21036)
   t56 = zext<?>(v21039)
   t57 = (v21047 >> 0x16)
   t58 = zext<?>(v21069)
   t59 = zext<?>(v21072)
   t60 = zext<?>(v21099)
   t61 = zext<?>(v21102)
   t62 = (v21103 << 0x16)
   t63 = (v21040 | v21124)
   t64 = zext<?>(v21138)
   t65 = (v21146 >> 0x2c)
   t66 = zext<?>(v21174)
   t67 = (v21175 << 0x2c)
   t68 = (v21131 & v21190)
   t69 = (v21192 - v20692)
   t70 = (v21199 + v21183)
   t71 = (v21614 >> 0x2c)
   t72 = (v21632 >> 0x16)
   t73 = zext<?>(v21641)
   t74 = zext<?>(v21646)
   t75 = zext<?>(v21689)
   t76 = zext<?>(v21692)
   t77 = zext<?>(v21700)
   t78 = zext<?>(v21711)
   t79 = zext<?>(v21764)
   t80 = zext<?>(v21775)
   t81 = zext<?>(v21877)
   t82 = (v21765 << 0x16)
   t83 = (v21712 | v21894)
   t84 = (v21886 << 0x2c)
   t85 = (v21901 & v21917)
   t86 = (v21919 | v21910)
   t87 = (v21935 ^ v21933)
   t88 = (v21937 * v21933)
   t89 = (v21965 >> 0x16)
   t90 = (v21976 >> 0x3c)
   t91 = (v21969 >> (zext<64>(extract<7:0>(v21978)) & 0x3f))
   t92 = (v21994 ^ v21992)
   t93 = (v21996 * v21992)
   t94 = (v22007 >> 0x16)
   t95 = (v22018 >> 0x3c)
   t96 = (v22011 >> (zext<64>(extract<7:0>(v22020)) & 0x3f))
   t97 = (v22036 ^ v22034)
   t98 = (v22038 * v22034)
   t99 = (v22049 >> 0x16)
  t100 = (v22064 >> 0x3c)
  t101 = (v22057 >> (zext<64>(extract<7:0>(v22066)) & 0x3f))
  t102 = (v21926 ^ v22080)
  t103 = (v22082 * v22080)
  t104 = (v22093 >> 0x16)
  t105 = (v22104 >> 0x3c)
  t106 = (v22097 >> (zext<64>(extract<7:0>(v22106)) & 0x3f))
  t107 = (v22127 >> 0x3f)
  t108 = zext<?>(v22136)
  t109 = zext<?>(v22146)
  t110 = zext<?>(v22154)
  t111 = zext<?>(v22162)
  t112 = concat(extract<63:8>(v22163), (extract<7:0>(v22129) ^ extract<7:0>(v22154)))
  t113 = concat(extract<63:8>(v22163), ((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)))
  t114 = concat(extract<63:8>(v22163), (((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154)))
  t115 = (v21985 ^ v21944)
  t116 = (v22186 * v22193)
  t117 = (v22027 ^ v22003)
  t118 = (v22199 * v22206)
  t119 = (v22208 ^ v22195)
  t120 = (v22219 ^ v22212)
  t121 = (v22073 ^ v22045)
  t122 = (v22228 * v22235)
  t123 = (v22237 ^ v22195)
  t124 = (v22248 ^ v22241)
  t125 = (v22250 | v22221)
  t126 = (v22113 ^ v22089)
  t127 = (v22264 * v22080)
  t128 = (v22271 ^ v22195)
  t129 = (v22282 ^ v22275)
  t130 = (v22284 | v22257)
  t131 = concat(extract<63:8>(v22163), ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154))))
  t132 = concat(extract<63:8>(v22257), ((v22296 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v22257), (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154)))))
  t134 = concat(extract<63:8>(v22129), (extract<7:0>(v22129) ^ (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154))))))
  t135 = concat(extract<63:8>(v22129), ((extract<7:0>(v22129) ^ (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154))))) & extract<7:0>(v22129)))
  t136 = concat(extract<63:8>(v22129), (((extract<7:0>(v22129) ^ (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154))))) & extract<7:0>(v22129)) ^ (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154))))))
  t137 = zext<?>(v22370)
  t138 = zext<?>(v22384)
  t139 = zext<?>(v22392)
  t140 = zext<?>(v22400)
  t141 = concat(0xd, (0x6000 + extract<15:0>(v22400)))
  t142 = concat(0x0, (0xd + zext<?>(v22417)))
  t143 = zext<?>(v22431)
  t144 = zext<?>(v22440)
  t145 = zext<?>(v22443)
  t146 = zext<?>(v22452)
  t147 = zext<?>(v22463)
  t148 = concat(0x0, (((v22487 | v22491) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((~(v22487) & ~(v22491)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v22499)
  t151 = (v22500 << 0x16)
  t152 = (v22464 | v22510)
  t153 = zext<?>(v22524)
  t154 = concat(0x0, (((~(v22541) & ~(v22545)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v22566)
  t156 = zext<?>(v22574)
  t157 = zext<?>(v22582)
  t158 = (v22517 & v22591)
  t159 = (v22612 + v22593)
  t160 = (v22583 << 0x2c)
  t161 = (v22620 + v22628)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2247)
  t219 = extract<55:48>(v2247)
  t220 = extract<47:40>(v2247)
  t221 = extract<39:32>(v2247)
  t222 = extract<31:24>(v2247)
  t223 = extract<23:16>(v2247)
  t224 = extract<15:8>(v2247)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2815)
  t247 = extract<55:48>(v2815)
  t248 = extract<47:40>(v2815)
  t249 = extract<39:32>(v2815)
  t250 = extract<31:24>(v2815)
  t251 = extract<23:16>(v2815)
  t252 = extract<15:8>(v2815)
  t253 = extract<31:0>(v3047)
  t254 = extract<31:0>(v3117)
  t255 = extract<63:56>(v2792)
  t256 = extract<55:48>(v2792)
  t257 = extract<47:40>(v2792)
  t258 = extract<39:32>(v2792)
  t259 = extract<31:24>(v2792)
  t260 = extract<23:16>(v2792)
  t261 = extract<15:8>(v2792)
  t262 = extract<31:0>(v3195)
  t263 = extract<63:56>(v3145)
  t264 = extract<55:48>(v3145)
  t265 = extract<47:40>(v3145)
  t266 = extract<39:32>(v3145)
  t267 = extract<31:24>(v3145)
  t268 = extract<23:16>(v3145)
  t269 = extract<15:8>(v3145)
  t270 = extract<31:0>(v3307)
  t271 = (v3346 - v3353)
  t272 = (extract<31:0>(v3365) & extract<31:0>(v3288))
  t273 = extract<63:56>(v3368)
  t274 = extract<55:48>(v3368)
  t275 = extract<47:40>(v3368)
  t276 = extract<39:32>(v3368)
  t277 = extract<31:24>(v3367)
  t278 = extract<23:16>(v3367)
  t279 = extract<15:8>(v3367)
  t280 = extract<63:56>(v3429)
  t281 = extract<55:48>(v3429)
  t282 = extract<47:40>(v3429)
  t283 = extract<39:32>(v3429)
  t284 = extract<31:24>(v3429)
  t285 = extract<23:16>(v3429)
  t286 = extract<15:8>(v3429)
  t287 = extract<63:56>(v3453)
  t288 = extract<55:48>(v3453)
  t289 = extract<47:40>(v3453)
  t290 = extract<39:32>(v3453)
  t291 = extract<31:24>(v3453)
  t292 = extract<23:16>(v3453)
  t293 = extract<15:8>(v3453)
  t294 = extract<63:56>(v3485)
  t295 = extract<55:48>(v3485)
  t296 = extract<47:40>(v3485)
  t297 = extract<39:32>(v3485)
  t298 = extract<31:24>(v3485)
  t299 = extract<23:16>(v3485)
  t300 = extract<15:8>(v3485)
  t301 = extract<63:56>(v3498)
  t302 = extract<55:48>(v3498)
  t303 = extract<47:40>(v3498)
  t304 = extract<39:32>(v3498)
  t305 = extract<31:24>(v3498)
  t306 = extract<23:16>(v3498)
  t307 = extract<15:8>(v3498)
  t308 = extract<63:56>(v3537)
  t309 = extract<55:48>(v3537)
  t310 = extract<47:40>(v3537)
  t311 = extract<39:32>(v3537)
  t312 = extract<31:24>(v3537)
  t313 = extract<23:16>(v3537)
  t314 = extract<15:8>(v3537)
  t315 = extract<63:56>(v3550)
  t316 = extract<55:48>(v3550)
  t317 = extract<47:40>(v3550)
  t318 = extract<39:32>(v3550)
  t319 = extract<31:24>(v3550)
  t320 = extract<23:16>(v3550)
  t321 = extract<15:8>(v3550)
  t322 = extract<63:56>(v3565)
  t323 = extract<55:48>(v3565)
  t324 = extract<47:40>(v3565)
  t325 = extract<39:32>(v3565)
  t326 = extract<31:24>(v3565)
  t327 = extract<23:16>(v3565)
  t328 = extract<15:8>(v3565)
  t329 = extract<63:56>(v3578)
  t330 = extract<55:48>(v3578)
  t331 = extract<47:40>(v3578)
  t332 = extract<39:32>(v3578)
  t333 = extract<31:24>(v3578)
  t334 = extract<23:16>(v3578)
  t335 = extract<15:8>(v3578)
  t336 = extract<63:56>(v3619)
  t337 = extract<55:48>(v3619)
  t338 = extract<47:40>(v3619)
  t339 = extract<39:32>(v3619)
  t340 = extract<31:24>(v3619)
  t341 = extract<23:16>(v3619)
  t342 = extract<15:8>(v3619)
  t343 = extract<31:0>(v21016)
  t344 = (v21018 & 0x3fffff)
  t345 = extract<31:24>(v21021)
  t346 = extract<23:16>(v21021)
  t347 = extract<15:8>(v21021)
  t348 = extract<31:0>((0x20 + v21016))
  t349 = (v21036 & 0x3fffff)
  t350 = extract<63:56>(v21051)
  t351 = extract<55:48>(v21051)
  t352 = extract<47:40>(v21051)
  t353 = extract<39:32>(v21051)
  t354 = extract<31:24>(v21051)
  t355 = extract<23:16>(v21051)
  t356 = extract<15:8>(v21051)
  t357 = extract<31:0>(v21051)
  t358 = (v21069 & 0x3fffff)
  t359 = extract<31:24>(v21072)
  t360 = extract<23:16>(v21072)
  t361 = extract<15:8>(v21072)
  t362 = (v21039 - v21021)
  t363 = (v21099 + zext<?>(v21093))
  t364 = (v21102 & 0x3fffff)
  t365 = extract<63:56>(v21148)
  t366 = extract<55:48>(v21148)
  t367 = extract<47:40>(v21148)
  t368 = extract<39:32>(v21148)
  t369 = extract<31:24>(v21148)
  t370 = extract<23:16>(v21148)
  t371 = extract<15:8>(v21148)
  t372 = (v21138 - v21072)
  t373 = (extract<31:0>(v21148) + zext<?>(v21168))
  t374 = extract<31:0>(v21634)
  t375 = (v21641 & 0x3fffff)
  t376 = extract<31:0>(v21612)
  t377 = (v21689 & 0x3fffff)
  t378 = (v21700 & 0x3fffff)
  t379 = (v21764 & 0x3fffff)
  t380 = extract<31:0>(v21616)
  t381 = extract<31:0>(v22129)
  t382 = (v21877 >> 0x13)
  t383 = (v22146 & 0x1)
  t384 = (((extract<7:0>(v22129) ^ (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154))))) & extract<7:0>(v22129)) ^ (((v22296 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v22129) ^ extract<7:0>(v22154)) & extract<7:0>(v22129)) ^ extract<7:0>(v22154)))))
  t385 = zext<?>(v22369)
  t386 = extract<63:56>(v22371)
  t387 = extract<55:48>(v22371)
  t388 = extract<47:40>(v22371)
  t389 = extract<39:32>(v22371)
  t390 = extract<31:24>(v22370)
  t391 = extract<23:16>(v22370)
  t392 = extract<15:8>(v22370)
  t393 = (0xd600 | v22370)
  t394 = (v22384 & 0x5ff6cb9)
  t395 = (v22392 << 0x4)
  t396 = (extract<31:0>(v22423) << 0x10)
  t397 = (0x6000 + extract<15:0>(v22400))
  t398 = zext<?>(v22439)
  t399 = (v22440 + extract<31:0>(v3537))
  t400 = (v22443 + v22431)
  t401 = (v22452 & 0x3fffff)
  t402 = (v21021 - v22463)
  t403 = (extract<31:0>(v22497) + extract<31:0>(v22495))
  t404 = (v22499 & 0x3fffff)
  t405 = (v21072 - v22524)
  t406 = (extract<31:0>(v22493) & extract<31:0>(v22495))
  t407 = (v22566 | extract<31:0>(v22564))
  t408 = (v22574 + extract<31:0>(v21148))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180189e4d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180476f56: mov rbp, rsp
    rbp = v2770;

    // 0x180476f59: sub rsp, 0x3f0
    rsp = 0x7fff001fea40;

    // 0x180476f60: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x180476f68: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180476f7e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180476f9d: imul rsi, r11
    rsi = t1;

    // 0x180476fa1: mov r9, rsi
    r9 = v2815;

    // 0x180476fbe: mov r8, rsi
    r8 = v2849;

    // 0x180476ff5: mov rdi, rsi
    rdi = v2911;

    // 0x180477009: mov rcx, r11
    rcx = v2792;

    // 0x18047700c: imul rcx, rsi
    rcx = t2;

    // 0x18047701e: add rcx, rbp
    rcx = t3;

    // 0x180477021: add rcx, -0x370
    rcx = t4;

    // 0x180477028: add rsi, rcx
    rsi = v2948;

    // 0x18047702b: sub rsi, rax
    rsi = t5;

    // 0x180477038: add rcx, rsi
    rcx = t6;

    // 0x18047703b: or rdi, r8
    rdi = v2913;

    // 0x18047703e: imul rcx, rdi
    rcx = v2974;

    // 0x180477042: mov r15, rdi
    r15 = v2982;

    // 0x18047704c: add rdx, r9
    rdx = v2819;

    // 0x18047704f: add rdx, rax
    rdx = t7;

    // 0x180477052: add rdx, rcx
    rdx = t8;

    // 0x18047705f: mov rdi, r11
    rdi = v2792;

    // 0x180477062: xor rdi, rsi
    rdi = t9;

    // 0x180477065: imul rdi, rsi
    rdi = t10;

    // 0x180477069: mov rax, rdi
    rax = v3041;

    // 0x18047706c: shr rax, 0x3c
    rax = t11;

    // 0x18047707a: mov r8, rdi
    r8 = v3041;

    // 0x180477080: shr r8, cl
    r8 = t12;

    // 0x180477083: mov ecx, eax
    rcx = t13;

    // 0x180477085: shr r8, cl
    r8 = t14;

    // 0x180477088: xor r8, rdi
    r8 = t15;

    // 0x18047708b: mov rbx, r8
    rbx = v3091;

    // 0x180477098: mov r9, r11
    r9 = v2792;

    // 0x18047709b: xor r9, r8
    r9 = t16;

    // 0x18047709e: imul r9, r8
    r9 = t17;

    // 0x1804770a2: mov rax, r9
    rax = v3111;

    // 0x1804770a5: shr rax, 0x3c
    rax = t18;

    // 0x1804770a9: mov rdi, r9
    rdi = v3111;

    // 0x1804770af: shr rdi, cl
    rdi = t19;

    // 0x1804770b2: mov ecx, eax
    rcx = t20;

    // 0x1804770b4: shr rdi, cl
    rdi = t21;

    // 0x1804770b7: imul rbx, rsi
    rbx = t22;

    // 0x1804770bb: xor rdi, r9
    rdi = t23;

    // 0x1804770be: imul rdi, r8
    rdi = t24;

    // 0x1804770c2: xor rdi, rbx
    rdi = t25;

    // 0x1804770cf: mov r8, r11
    r8 = v2792;

    // 0x1804770d9: xor r8, rsi
    r8 = t26;

    // 0x1804770dc: imul r8, rsi
    r8 = t27;

    // 0x1804770e0: mov rax, r8
    rax = v3189;

    // 0x1804770e3: shr rax, 0x3c
    rax = t28;

    // 0x1804770e7: mov r9, r8
    r9 = v3189;

    // 0x1804770f4: shr r9, cl
    r9 = t29;

    // 0x1804770f7: mov ecx, eax
    rcx = t30;

    // 0x1804770f9: shr r9, cl
    r9 = t31;

    // 0x180477106: xor rax, rdi
    rax = t32;

    // 0x180477109: xor r9, r8
    r9 = t33;

    // 0x18047710c: imul r9, rsi
    r9 = t34;

    // 0x180477110: xor r9, rbx
    r9 = t35;

    // 0x180477124: xor rcx, r9
    rcx = t36;

    // 0x180477129: or rcx, rax
    rcx = t37;

    // 0x18047712c: sete sil
    rsi = t38;

    // 0x18047713a: mov r8, r11
    r8 = v2792;

    // 0x18047713d: xor r8, rdi
    r8 = t39;

    // 0x180477140: imul r8, rdi
    r8 = t40;

    // 0x180477144: mov rax, r8
    rax = v3301;

    // 0x180477147: shr rax, 0x3c
    rax = t41;

    // 0x18047714b: mov r9, r8
    r9 = v3301;

    // 0x180477151: shr r9, cl
    r9 = t42;

    // 0x180477154: mov ecx, eax
    rcx = t43;

    // 0x180477156: shr r9, cl
    r9 = t44;

    // 0x180477159: xor r9, r8
    r9 = t45;

    // 0x18047715c: imul r9, rdi
    r9 = t46;

    // 0x180477160: xor r9, rbx
    r9 = t47;

    // 0x180477175: sete al
    rax = t48;

    // 0x180477178: and eax, esi
    rax = t49;

    // 0x18047717a: mov rcx, rax
    rcx = v3368;

    // 0x1804771ac: xor rsi, qword ptr [r12 + 0xa0]
    rsi = t50;

    // 0x1804771c5: imul rax, rcx
    rax = t51;

    // 0x1804771c9: add rax, qword ptr [r12 + 0x50]
    rax = t52;

    // 0x1804771d5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804771e0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1804771e9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18047720d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180477216: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180477225: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18047722d: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18047723c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180477271: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1804772a8: movdqu xmm0, xmmword ptr [rax + rdx]
    zmm0 = 0x0;

    // 0x1804772c1: mov rdx, rcx
    rdx = v3563;

    // 0x1804772ea: add rcx, rsi
    rcx = v3686;

    // 0x180477311: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x18047732e: imul rsi, r15
    rsi = v3740;

    // 0x18047733c: add rcx, rax
    rcx = v3810;

    // 0x180477346: mov rax, rdi
    rax = v3617;

    // 0x180477367: mov r8, rax
    r8 = v3837;

    // 0x18047738f: mov r14, rax
    r14 = v3932;

    // 0x1804773a9: mov rax, r8
    rax = v3883;

    // 0x1804773df: mov r15, r9
    r15 = v4050;

    // 0x180477495: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2802;

    // 0x1804774ae: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3932;

    // 0x1804774c0: mov r13, rax
    r13 = v3978;

    // 0x180477522: mov rax, qword ptr [rbp - 0x28]
    rax = v3898;

    // 0x1804775c5: mov r9, rsi
    r9 = v4806;

    // 0x1804775c8: xor r9, r8
    r9 = v4813;

    // 0x1804775cf: mov rax, r9
    rax = v4824;

    // 0x1804775e1: mov rdi, r9
    rdi = v4824;

    // 0x1804775ec: shr rdi, cl
    rdi = v4858;

    // 0x1804775f9: mov rbx, rsi
    rbx = v4806;

    // 0x1804775fc: xor rbx, r11
    rbx = v4874;

    // 0x180477603: mov rax, rbx
    rax = v4885;

    // 0x18047760a: mov r10, rbx
    r10 = v4885;

    // 0x180477633: mov rbx, rsi
    rbx = v4806;

    // 0x180477636: xor rbx, r11
    rbx = v4947;

    // 0x18047763d: mov rax, rbx
    rax = v4958;

    // 0x180477644: mov r8, rbx
    r8 = v4958;

    // 0x180477677: xor rsi, r10
    rsi = v5022;

    // 0x18047767e: mov rax, rsi
    rax = v5031;

    // 0x180477685: mov r11, rsi
    r11 = v5031;

    // 0x1804776bf: mov r15, r13
    r15 = v4414;

    // 0x180477747: mov r13, qword ptr [rbp - 0x160]
    r13 = v4324;

    // 0x180477774: mov r13, qword ptr [rbp - 0x70]
    r13 = v3932;

    // 0x180477873: mov rax, r13
    rax = v5407;

    // 0x180477885: mov r14, r12
    r14 = v3848;

    // 0x180477890: mov rcx, r15
    rcx = v5121;

    // 0x1804778be: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v5173;

    // 0x1804778dd: mov r8, rdi
    r8 = v5903;

    // 0x1804779c5: mov rbx, r11
    rbx = v6322;

    // 0x1804779c8: xor rbx, rax
    rbx = v6329;

    // 0x1804779cf: mov rsi, rbx
    rsi = v6340;

    // 0x1804779dc: mov rcx, rbx
    rcx = v6340;

    // 0x1804779e3: shr rsi, cl
    rsi = v6350;

    // 0x1804779f0: mov r10, r11
    r10 = v6322;

    // 0x1804779f3: xor r10, rax
    r10 = v6373;

    // 0x1804779fa: mov rax, r10
    rax = v6384;

    // 0x180477a03: mov rcx, r10
    rcx = v6384;

    // 0x180477a17: mov r9, r11
    r9 = v6322;

    // 0x180477a1a: xor r9, rcx
    r9 = v6415;

    // 0x180477a21: mov rdi, r9
    rdi = v6426;

    // 0x180477a2a: mov rcx, r9
    rcx = v6426;

    // 0x180477a3e: xor r11, r12
    r11 = v6457;

    // 0x180477a45: mov r8, r11
    r8 = v6466;

    // 0x180477a5b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5121;

    // 0x180477a77: mov r15, rcx
    r15 = v6537;

    // 0x180477a7d: mov rcx, r11
    rcx = v6466;

    // 0x180477b00: mov rcx, r15
    rcx = v6560;

    // 0x180477b09: mov rsi, rcx
    rsi = v6708;

    // 0x180477b2f: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v5800;

    // 0x180477b70: mov rdi, rax
    rdi = v6853;

    // 0x180477b73: xor rdi, rcx
    rdi = v6860;

    // 0x180477b7a: mov r9, rdi
    r9 = v6871;

    // 0x180477b86: mov rcx, rdi
    rcx = v6871;

    // 0x180477b9a: mov r13, rax
    r13 = v6853;

    // 0x180477b9d: xor r13, rcx
    r13 = v6904;

    // 0x180477ba4: mov r10, r13
    r10 = v6915;

    // 0x180477bad: mov rcx, r13
    rcx = v6915;

    // 0x180477bc1: mov rsi, rax
    rsi = v6853;

    // 0x180477bc4: xor rsi, rbx
    rsi = v6946;

    // 0x180477bcb: mov rdx, rsi
    rdx = v6957;

    // 0x180477bd4: mov rcx, rsi
    rcx = v6957;

    // 0x180477be8: xor rax, r8
    rax = v6988;

    // 0x180477bef: mov r12, rax
    r12 = v6997;

    // 0x180477bf8: mov rcx, rax
    rcx = v6997;

    // 0x180477c7a: mov rax, qword ptr [rbp - 0xd0]
    rax = v2802;

    // 0x180477c9e: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v5730;

    // 0x180477ccb: mov rsi, qword ptr [rbp - 0x278]
    rsi = v5565;

    // 0x180477cf4: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4324;

    // 0x180477d37: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v5903;

    // 0x180477dab: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5121;

    // 0x180477daf: mov rdx, rdi
    rdx = v7682;

    // 0x180477db6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3848;

    // 0x180477dba: mov rax, rsi
    rax = v7693;

    // 0x180477dca: mov rdx, rsi
    rdx = v7693;

    // 0x180477dcd: mov r8, rsi
    r8 = v7693;

    // 0x180477dd4: mov rsi, rdi
    rsi = v7682;

    // 0x180477de5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3932;

    // 0x180477de9: mov rdx, rsi
    rdx = v7760;

    // 0x180477e1d: mov rdx, rsi
    rdx = v7760;

    // 0x180477e2b: mov rdx, rsi
    rdx = v7760;

    // 0x180477e39: mov rsi, r8
    rsi = v7725;

    // 0x180477e47: mov rdx, rdi
    rdx = v7682;

    // 0x180477f35: mov rax, r9
    rax = v8240;

    // 0x180477f38: xor rax, rcx
    rax = v8247;

    // 0x180477f3f: mov rdi, rax
    rdi = v8258;

    // 0x180477f4a: mov rcx, rax
    rcx = v8258;

    // 0x180477f5e: mov r11, r9
    r11 = v8240;

    // 0x180477f61: xor r11, rcx
    r11 = v8291;

    // 0x180477f68: mov r14, r11
    r14 = v8302;

    // 0x180477f70: mov rcx, r11
    rcx = v8302;

    // 0x180477f84: mov r12, r9
    r12 = v8240;

    // 0x180477f87: xor r12, r15
    r12 = v8333;

    // 0x180477f8e: mov r13, r12
    r13 = v8344;

    // 0x180477f96: mov rcx, r12
    rcx = v8344;

    // 0x180477faa: xor r9, r10
    r9 = v8375;

    // 0x180477fb1: mov rsi, r9
    rsi = v8384;

    // 0x180477fb9: mov rcx, r9
    rcx = v8384;

    // 0x180477fcd: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6519;

    // 0x180478053: mov rdi, rdx
    rdi = v8446;

    // 0x18047809a: mov r9, qword ptr [rbp - 0x10]
    r9 = v3848;

    // 0x18047809e: mov rsi, r9
    rsi = v8724;

    // 0x1804780a5: mov r8, qword ptr [rbp - 0x30]
    r8 = v5121;

    // 0x1804780a9: mov rdx, r8
    rdx = v8735;

    // 0x1804780bb: mov r11, rax
    r11 = v8757;

    // 0x1804780c5: mov rax, qword ptr [rbp - 0x70]
    rax = v3932;

    // 0x1804780c9: mov rsi, rax
    rsi = v8778;

    // 0x1804780e3: mov rsi, rax
    rsi = v8778;

    // 0x1804780f1: mov rdi, r9
    rdi = v8724;

    // 0x1804780f4: mov rax, r9
    rax = v8724;

    // 0x1804780fb: mov rsi, r8
    rsi = v8735;

    // 0x1804780fe: mov r13, r8
    r13 = v8735;

    // 0x18047813d: mov r12, r15
    r12 = v8942;

    // 0x180478147: mov r14, r13
    r14 = v8851;

    // 0x180478159: mov r13, rax
    r13 = v8980;

    // 0x18047816b: mov rax, qword ptr [rbp - 0x70]
    rax = v3932;

    // 0x18047816f: mov r14, rax
    r14 = v9014;

    // 0x1804781e1: mov r11, qword ptr [rbp - 0x30]
    r11 = v5121;

    // 0x1804781e5: mov rsi, r11
    rsi = v9205;

    // 0x1804781ec: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3604;

    // 0x1804781f7: mov r9, qword ptr [rbp - 0x10]
    r9 = v3848;

    // 0x1804781fb: mov rsi, r9
    rsi = v9220;

    // 0x180478219: mov rdi, rax
    rdi = v9014;

    // 0x180478227: mov rdi, rax
    rdi = v9014;

    // 0x18047822a: mov r15, rax
    r15 = v9014;

    // 0x180478238: mov rdi, r9
    rdi = v9220;

    // 0x18047823b: mov r13, r9
    r13 = v9220;

    // 0x180478242: mov r10, rdi
    r10 = v9310;

    // 0x18047824c: mov r8, r11
    r8 = v9205;

    // 0x180478256: mov r9, r8
    r9 = v9332;

    // 0x18047826d: mov r11, r9
    r11 = v9341;

    // 0x1804782a1: mov rax, qword ptr [rbp - 0x148]
    rax = v8757;

    // 0x18047834c: mov r10, r9
    r10 = v9696;

    // 0x18047834f: xor r10, rax
    r10 = v9703;

    // 0x180478356: mov rbx, r10
    rbx = v9714;

    // 0x180478361: mov rcx, r10
    rcx = v9714;

    // 0x180478375: mov r8, r9
    r8 = v9696;

    // 0x180478378: xor r8, rcx
    r8 = v9747;

    // 0x18047837f: mov rdx, r8
    rdx = v9758;

    // 0x180478387: mov rcx, r8
    rcx = v9758;

    // 0x18047838e: shr rdx, cl
    rdx = v9766;

    // 0x18047839b: mov rdi, r9
    rdi = v9696;

    // 0x18047839e: xor rdi, rcx
    rdi = v9789;

    // 0x1804783a5: mov rsi, rdi
    rsi = v9800;

    // 0x1804783ad: mov rcx, rdi
    rcx = v9800;

    // 0x1804783c1: xor r9, rcx
    r9 = v9831;

    // 0x1804783c8: mov r12, r9
    r12 = v9840;

    // 0x1804783d0: mov rcx, r9
    rcx = v9840;

    // 0x1804783da: mov rcx, r15
    rcx = v9286;

    // 0x1804783dd: mov r15, r13
    r15 = v9308;

    // 0x1804783e5: mov r13, qword ptr [rbp - 0x30]
    r13 = v5121;

    // 0x1804784b6: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9187;

    // 0x1804784ce: mov rsi, r13
    rsi = v9882;

    // 0x1804784d5: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3932;

    // 0x1804784d9: mov rax, rbx
    rax = v10177;

    // 0x1804784e7: mov rcx, r15
    rcx = v9873;

    // 0x1804784ea: mov rax, r15
    rax = v9873;

    // 0x18047853f: mov r14, rbx
    r14 = v10177;

    // 0x1804785ec: mov rdx, r14
    rdx = v10600;

    // 0x1804785ef: xor rdx, r11
    rdx = v10607;

    // 0x1804785f6: mov r8, rdx
    r8 = v10618;

    // 0x180478601: mov rcx, rdx
    rcx = v10618;

    // 0x180478615: mov rdi, r14
    rdi = v10600;

    // 0x180478618: xor rdi, rsi
    rdi = v10651;

    // 0x18047861f: mov r15, rdi
    r15 = v10662;

    // 0x180478627: mov rcx, rdi
    rcx = v10662;

    // 0x18047862e: shr r15, cl
    r15 = v10670;

    // 0x18047863b: mov r10, r14
    r10 = v10600;

    // 0x18047863e: xor r10, r9
    r10 = v10693;

    // 0x180478645: mov r12, r10
    r12 = v10704;

    // 0x18047864d: mov rcx, r10
    rcx = v10704;

    // 0x180478661: xor r14, r13
    r14 = v10735;

    // 0x180478668: mov rax, r14
    rax = v10744;

    // 0x180478670: mov rcx, r14
    rcx = v10744;

    // 0x1804786c9: mov rax, qword ptr [rbp - 0x10]
    rax = v10471;

    // 0x1804786da: mov rax, qword ptr [rbp - 0x140]
    rax = v9141;

    // 0x1804786ed: mov rdx, rax
    rdx = v10904;

    // 0x180478723: mov r14, qword ptr [rbp - 0xa8]
    r14 = v8446;

    // 0x18047874a: mov rdi, qword ptr [rbp - 0x378]
    rdi = v8942;

    // 0x180478771: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10506;

    // 0x1804787ca: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v9341;

    // 0x180478858: mov r14, qword ptr [rbp - 0xb8]
    r14 = v8705;

    // 0x180478879: mov rax, r14
    rax = v11535;

    // 0x1804788ad: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10277;

    // 0x1804788b7: mov rax, qword ptr [rbp - 0x10]
    rax = v10471;

    // 0x180478909: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v3524;

    // 0x18047894e: mov rax, qword ptr [rbp - 0x70]
    rax = v3932;

    // 0x180478957: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3604;

    // 0x180478983: mov r9, rsi
    r9 = v11899;

    // 0x180478991: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3949;

    // 0x1804789e6: mov rdi, rdx
    rdi = v12084;

    // 0x1804789f3: mov rdx, qword ptr [rbp - 0x250]
    rdx = v4394;

    // 0x180478a30: mov r11, qword ptr [rbp - 0x118]
    r11 = v4425;

    // 0x180478a98: mov r9, r11
    r9 = v12266;

    // 0x180478b05: mov rdi, r8
    rdi = v12509;

    // 0x180478b08: xor rdi, rax
    rdi = v12516;

    // 0x180478b0f: mov rsi, rdi
    rsi = v12527;

    // 0x180478b1a: mov rcx, rdi
    rcx = v12527;

    // 0x180478b2e: mov r10, r8
    r10 = v12509;

    // 0x180478b31: xor r10, rcx
    r10 = v12560;

    // 0x180478b38: mov r11, r10
    r11 = v12571;

    // 0x180478b40: mov rcx, r10
    rcx = v12571;

    // 0x180478b54: mov r14, r8
    r14 = v12509;

    // 0x180478b57: xor r14, rcx
    r14 = v12602;

    // 0x180478b5e: mov r15, r14
    r15 = v12613;

    // 0x180478b66: mov rcx, r14
    rcx = v12613;

    // 0x180478b7a: xor r8, r12
    r8 = v12644;

    // 0x180478b81: mov r13, r8
    r13 = v12653;

    // 0x180478b8e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3604;

    // 0x180478ba6: mov rcx, r8
    rcx = v12653;

    // 0x180478c4c: mov rax, qword ptr [rbp - 0xd0]
    rax = v2802;

    // 0x180478c5b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12084;

    // 0x180478c8d: mov rdi, r9
    rdi = v12682;

    // 0x180478c95: mov rax, qword ptr [rbp - 0x238]
    rax = v5411;

    // 0x180478ca3: mov rsi, rax
    rsi = v13025;

    // 0x180478cbd: mov rax, rdi
    rax = v13008;

    // 0x180478cc3: mov r15, qword ptr [rbp - 0x240]
    r15 = v5456;

    // 0x180478ce9: mov r9, r10
    r9 = v13088;

    // 0x180478d02: mov r13, r9
    r13 = v13161;

    // 0x180478d98: mov r11, rax
    r11 = v13068;

    // 0x180478d9b: mov rsi, rax
    rsi = v13068;

    // 0x180478da2: mov r8, qword ptr [rbp - 0x248]
    r8 = v5834;

    // 0x180478dcf: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5921;

    // 0x180478dda: mov r10, rsi
    r10 = v13446;

    // 0x180478ec2: mov r10, r9
    r10 = v13814;

    // 0x180478ec5: xor r10, rcx
    r10 = v13821;

    // 0x180478ecc: mov r13, r10
    r13 = v13832;

    // 0x180478ed9: mov rcx, r10
    rcx = v13832;

    // 0x180478ee0: shr r13, cl
    r13 = v13842;

    // 0x180478eed: mov r8, r9
    r8 = v13814;

    // 0x180478ef0: xor r8, rcx
    r8 = v13865;

    // 0x180478ef7: mov rdx, r8
    rdx = v13876;

    // 0x180478f00: mov rcx, r8
    rcx = v13876;

    // 0x180478f14: mov rdi, r9
    rdi = v13814;

    // 0x180478f17: xor rdi, rcx
    rdi = v13907;

    // 0x180478f1e: mov rsi, rdi
    rsi = v13918;

    // 0x180478f27: mov rcx, rdi
    rcx = v13918;

    // 0x180478f3b: xor r9, r12
    r9 = v13949;

    // 0x180478f42: mov r15, r9
    r15 = v13958;

    // 0x180478f4d: mov rcx, r9
    rcx = v13958;

    // 0x180478f5d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3932;

    // 0x18047901c: mov rdx, qword ptr [rbp - 0x280]
    rdx = v13382;

    // 0x180479037: mov r10, qword ptr [rbp - 0x48]
    r10 = v4091;

    // 0x180479055: mov rsi, qword ptr [rbp - 0x208]
    rsi = v11955;

    // 0x18047906d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12063;

    // 0x18047907f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11990;

    // 0x1804790a4: mov rdx, r10
    rdx = v14302;

    // 0x1804790b8: mov rdi, qword ptr [rbp - 0x58]
    rdi = v12084;

    // 0x180479108: mov rdx, rdi
    rdx = v14590;

    // 0x18047910b: xor rdx, rax
    rdx = v14597;

    // 0x180479112: mov r10, rdx
    r10 = v14608;

    // 0x18047911b: mov rcx, rdx
    rcx = v14608;

    // 0x18047912f: mov rbx, rdi
    rbx = v14590;

    // 0x180479132: xor rbx, rcx
    rbx = v14639;

    // 0x180479139: mov r8, rbx
    r8 = v14650;

    // 0x180479145: mov rcx, rbx
    rcx = v14650;

    // 0x180479159: mov r14, rdi
    r14 = v14590;

    // 0x18047915c: xor r14, r11
    r14 = v14683;

    // 0x180479163: mov r15, r14
    r15 = v14694;

    // 0x18047916b: mov rcx, r14
    rcx = v14694;

    // 0x18047917f: xor rdi, r12
    rdi = v14725;

    // 0x180479186: mov rax, rdi
    rax = v14734;

    // 0x18047918e: mov rcx, rdi
    rcx = v14734;

    // 0x1804791fb: mov rax, qword ptr [rbp - 0x48]
    rax = v14459;

    // 0x18047920f: mov r11, qword ptr [rbp - 0x230]
    r11 = v11397;

    // 0x180479232: mov rdx, qword ptr [rbp - 0x238]
    rdx = v13208;

    // 0x180479263: mov r8, qword ptr [rbp - 0x270]
    r8 = v13161;

    // 0x18047928d: mov r8, qword ptr [rbp - 0x58]
    r8 = v14496;

    // 0x1804792df: mov rdx, qword ptr [rbp - 0x240]
    rdx = v13446;

    // 0x1804792f3: mov rsi, r11
    rsi = v14899;

    // 0x180479376: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10277;

    // 0x18047937f: mov rax, qword ptr [rbp - 0x10]
    rax = v10471;

    // 0x1804793c8: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v11914;

    // 0x180479435: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v3524;

    // 0x18047948f: mov rax, qword ptr [rbp - 0x30]
    rax = v14362;

    // 0x180479495: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14459;

    // 0x180479505: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3604;

    // 0x18047950c: mov rsi, r10
    rsi = v16046;

    // 0x180479513: mov rax, qword ptr [rbp - 0x190]
    rax = v7764;

    // 0x180479522: mov rdi, rax
    rdi = v16063;

    // 0x180479554: mov r11, r10
    r11 = v16046;

    // 0x18047955b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10181;

    // 0x1804795b8: mov rdx, r10
    rdx = v16046;

    // 0x1804795bf: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7836;

    // 0x1804795ed: mov r9, r10
    r9 = v16046;

    // 0x180479605: mov r14, qword ptr [rbp - 0x198]
    r14 = v7856;

    // 0x1804796ef: mov r9, r14
    r9 = v16700;

    // 0x1804796f2: xor r9, rax
    r9 = v16707;

    // 0x1804796f9: mov r15, r9
    r15 = v16718;

    // 0x180479706: mov rcx, r9
    rcx = v16718;

    // 0x18047971a: mov r8, r14
    r8 = v16700;

    // 0x18047971d: xor r8, rcx
    r8 = v16751;

    // 0x180479724: mov rsi, r8
    rsi = v16762;

    // 0x18047972d: mov rcx, r8
    rcx = v16762;

    // 0x180479741: mov rdi, r14
    rdi = v16700;

    // 0x180479744: xor rdi, r13
    rdi = v16793;

    // 0x18047974b: mov rdx, rdi
    rdx = v16804;

    // 0x180479754: mov rcx, rdi
    rcx = v16804;

    // 0x180479768: xor r14, r10
    r14 = v16835;

    // 0x18047976f: mov rax, r14
    rax = v16844;

    // 0x180479778: mov rcx, r14
    rcx = v16844;

    // 0x18047977f: shr rax, cl
    rax = v16852;

    // 0x180479787: mov r12, qword ptr [rbp - 0x70]
    r12 = v14020;

    // 0x18047986e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3604;

    // 0x180479875: mov rax, r9
    rax = v17194;

    // 0x18047987c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10316;

    // 0x1804798da: mov rcx, qword ptr [rbp - 0x100]
    rcx = v16172;

    // 0x180479940: mov r10, r9
    r10 = v17194;

    // 0x180479947: mov rax, qword ptr [rbp - 0x2a0]
    rax = v8782;

    // 0x180479957: mov rdx, rax
    rdx = v17504;

    // 0x18047995e: mov r11, rax
    r11 = v17515;

    // 0x18047997a: mov r12, qword ptr [rbp - 0x268]
    r12 = v8820;

    // 0x180479988: mov rax, r9
    rax = v17194;

    // 0x18047998b: mov rdx, r9
    rdx = v17194;

    // 0x1804799cf: mov r8, rax
    r8 = v17574;

    // 0x1804799d6: mov rax, qword ptr [rbp - 0xc0]
    rax = v9018;

    // 0x180479a07: mov rdi, r12
    rdi = v17587;

    // 0x180479a4b: mov rax, qword ptr [rbp - 0xf0]
    rax = v3604;

    // 0x180479a52: mov rdx, rax
    rdx = v17888;

    // 0x180479a59: mov rdi, qword ptr [rbp - 0x298]
    rdi = v9266;

    // 0x180479a70: mov rdx, rax
    rdx = v17888;

    // 0x180479a79: mov rdi, rdx
    rdi = v17932;

    // 0x180479a8d: mov rax, qword ptr [rbp - 0x170]
    rax = v9288;

    // 0x180479a96: mov r10, rdi
    r10 = v17941;

    // 0x180479ac9: mov rax, qword ptr [rbp - 0x218]
    rax = v17515;

    // 0x180479b85: mov rbx, r11
    rbx = v18310;

    // 0x180479b88: xor rbx, rax
    rbx = v18317;

    // 0x180479b8f: mov r10, rbx
    r10 = v18328;

    // 0x180479b9a: mov rcx, rbx
    rcx = v18328;

    // 0x180479bae: mov r8, r11
    r8 = v18310;

    // 0x180479bb1: xor r8, rcx
    r8 = v18361;

    // 0x180479bb8: mov rdx, r8
    rdx = v18372;

    // 0x180479bc0: mov rcx, r8
    rcx = v18372;

    // 0x180479bd4: mov rdi, r11
    rdi = v18310;

    // 0x180479bd7: xor rdi, rcx
    rdi = v18403;

    // 0x180479bde: mov rsi, rdi
    rsi = v18414;

    // 0x180479be6: mov rcx, rdi
    rcx = v18414;

    // 0x180479bed: shr rsi, cl
    rsi = v18422;

    // 0x180479bfa: xor r11, r12
    r11 = v18445;

    // 0x180479c01: mov r9, r11
    r9 = v18454;

    // 0x180479c09: mov rcx, r11
    rcx = v18454;

    // 0x180479c1a: mov r15, qword ptr [rbp - 0x70]
    r15 = v14020;

    // 0x180479ced: mov rsi, rax
    rsi = v18754;

    // 0x180479cf0: xor rsi, rcx
    rsi = v18761;

    // 0x180479cf7: mov rdx, rsi
    rdx = v18772;

    // 0x180479d04: mov rcx, rsi
    rcx = v18772;

    // 0x180479d18: mov r8, rax
    r8 = v18754;

    // 0x180479d1b: xor r8, r13
    r8 = v18805;

    // 0x180479d22: mov r9, r8
    r9 = v18816;

    // 0x180479d2b: mov rcx, r8
    rcx = v18816;

    // 0x180479d3f: mov rbx, rax
    rbx = v18754;

    // 0x180479d42: xor rbx, r11
    rbx = v18847;

    // 0x180479d49: mov r14, rbx
    r14 = v18858;

    // 0x180479d52: mov rcx, rbx
    rcx = v18858;

    // 0x180479d66: xor rax, rdi
    rax = v18889;

    // 0x180479d6d: mov r12, rax
    r12 = v18898;

    // 0x180479d76: mov rcx, rax
    rcx = v18898;

    // 0x180479de7: mov rcx, qword ptr [rbp - 0x230]
    rcx = v11397;

    // 0x180479dfe: mov r8, rcx
    r8 = v19052;

    // 0x180479e0b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v17701;

    // 0x180479e35: mov r14, qword ptr [rbp - 0x70]
    r14 = v18501;

    // 0x180479e3f: mov rdi, qword ptr [rbp - 0x268]
    rdi = v17656;

    // 0x180479e6a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v17409;

    // 0x180479ec8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v17941;

    // 0x180479f1c: mov rdx, qword ptr [rbp - 0x3a0]
    rdx = v17175;

    // 0x180479f35: mov rax, rdx
    rax = v19560;

    // 0x180479f44: mov rax, qword ptr [rbp - 0x48]
    rax = v14459;

    // 0x180479f50: mov rsi, rax
    rsi = v19600;

    // 0x180479fac: mov r8, qword ptr [rbp - 0x3a8]
    r8 = v17103;

    // 0x180479ffa: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3524;

    // 0x18047a086: mov rax, qword ptr [rbp - 0x88]
    rax = v17220;

    // 0x18047a08d: mov rdx, qword ptr [rbp - 0x198]
    rdx = v17359;

    // 0x18047a146: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3524;

    // 0x18047a14d: mov rcx, rdx
    rcx = v20312;

    // 0x18047a1d5: mov r10, qword ptr [rbp - 0x150]
    r10 = v3780;

    // 0x18047a1dc: mov r8, r10
    r8 = v20531;

    // 0x18047a1df: xor r8, rax
    r8 = v20529;

    // 0x18047a1e6: mov rsi, r8
    rsi = v20542;

    // 0x18047a1f6: mov rcx, r8
    rcx = v20542;

    // 0x18047a20a: mov r9, r10
    r9 = v20531;

    // 0x18047a20d: mov r11, r10
    r11 = v20531;

    // 0x18047a210: xor r9, rdi
    r9 = v20583;

    // 0x18047a217: mov r10, r9
    r10 = v20596;

    // 0x18047a225: mov rcx, r9
    rcx = v20596;

    // 0x18047a252: mov rcx, r10
    rcx = v20682;

    // 0x18047a25c: mov rax, rdi
    rax = v20688;

    // 0x18047a269: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3563;

    // 0x18047a270: mov rdx, rbx
    rdx = v20702;

    // 0x18047a27a: mov r13, rdi
    r13 = v20688;

    // 0x18047a27d: mov r9, qword ptr [rbp - 0x260]
    r9 = v3750;

    // 0x18047a28a: mov r15, rcx
    r15 = v20686;

    // 0x18047a2b0: mov rsi, r11
    rsi = v20587;

    // 0x18047a2b3: xor rsi, rdx
    rsi = v20775;

    // 0x18047a2ba: mov r8, rsi
    r8 = v20786;

    // 0x18047a2c3: mov rcx, rsi
    rcx = v20786;

    // 0x18047a306: mov rdi, r11
    rdi = v20587;

    // 0x18047a309: xor rdi, rsi
    rdi = v20891;

    // 0x18047a310: mov r8, rdi
    r8 = v20902;

    // 0x18047a319: mov rcx, rdi
    rcx = v20902;

    // 0x18047a351: mov rsi, r9
    rsi = v20729;

    // 0x18047a358: mov r12, rcx
    r12 = v20985;

    // 0x18047a35b: add rsi, rax
    rsi = v20694;

    // 0x18047a35e: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2881;

    // 0x18047a36f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3537;

    // 0x18047a373: mov edx, ecx
    rdx = t53;

    // 0x18047a375: and edx, r11d
    rdx = t54;

    // 0x18047a37e: lea eax, [rcx + 0x20]
    rax = t55;

    // 0x18047a381: and eax, r11d
    rax = t56;

    // 0x18047a384: mov rdi, rcx
    rdi = v21016;

    // 0x18047a387: mov r8, rcx
    r8 = v21016;

    // 0x18047a38a: shr rdi, 0x16
    rdi = t57;

    // 0x18047a392: mov ecx, edi
    rcx = t58;

    // 0x18047a394: and ecx, r11d
    rcx = t59;

    // 0x18047a397: mov r11d, ecx
    r11 = t59;

    // 0x18047a3a8: mov ecx, edi
    rcx = t60;

    // 0x18047a3aa: adc ecx, 0
    rcx = t61;

    // 0x18047a3ad: mov rdx, qword ptr [rbp - 0x228]
    rdx = v3795;

    // 0x18047a3b4: mov rdi, qword ptr [rbp - 0x220]
    rdi = v3818;

    // 0x18047a3bf: mov edx, ecx
    rdx = t61;

    // 0x18047a3c1: shl rcx, 0x16
    rcx = t62;

    // 0x18047a3c5: or rax, rcx
    rax = t63;

    // 0x18047a3c8: and edx, r9d
    rdx = t64;

    // 0x18047a3cb: mov rcx, r8
    rcx = v21049;

    // 0x18047a3ce: shr rcx, 0x2c
    rcx = t65;

    // 0x18047a3d9: adc ecx, 0
    rcx = t66;

    // 0x18047a3dc: shl rcx, 0x2c
    rcx = t67;

    // 0x18047a3ea: and rax, rdx
    rax = t68;

    // 0x18047a3ed: sub rax, r10
    rax = t69;

    // 0x18047a3f0: add rax, rcx
    rax = t70;

    // 0x18047a3f3: sub rax, rsi
    rax = v21207;

    // 0x18047a3f6: lea rcx, [rsi + r10]
    rcx = v20692;

    // 0x18047a3fa: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v2849;

    // 0x18047a413: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2802;

    // 0x18047a41d: mov r14, r13
    r14 = v20725;

    // 0x18047a420: mov r8, rbx
    r8 = v20702;

    // 0x18047a436: mov rdx, r11
    rdx = v21231;

    // 0x18047a44c: or rax, rdx
    rax = v21269;

    // 0x18047a451: mov rdx, r11
    rdx = v21231;

    // 0x18047a474: add rax, rcx
    rax = v21376;

    // 0x18047a48f: add rax, rcx
    rax = v21409;

    // 0x18047a4a0: sub rcx, rax
    rcx = v21433;

    // 0x18047a4a6: add rdi, rax
    rdi = v21453;

    // 0x18047a4ad: add rdi, rcx
    rdi = v21461;

    // 0x18047a4c1: mov rdx, r10
    rdx = v21235;

    // 0x18047a500: add r14, rcx
    r14 = v21555;

    // 0x18047a510: mov r12, r10
    r12 = v21235;

    // 0x18047a520: mov r10, qword ptr [rbp - 0x130]
    r10 = v3565;

    // 0x18047a527: mov rcx, r10
    rcx = v21612;

    // 0x18047a52a: shr rcx, 0x2c
    rcx = t71;

    // 0x18047a52e: mov rdx, r11
    rdx = v21231;

    // 0x18047a535: mov rax, r10
    rax = v21612;

    // 0x18047a538: shr rax, 0x16
    rax = t72;

    // 0x18047a53c: mov esi, eax
    rsi = t73;

    // 0x18047a544: and esi, r14d
    rsi = t74;

    // 0x18047a547: mov r8, r11
    r8 = v21231;

    // 0x18047a55e: mov r9d, r10d
    r9 = t75;

    // 0x18047a561: and r9d, r14d
    r9 = t76;

    // 0x18047a564: mov edi, r10d
    rdi = t77;

    // 0x18047a567: sub edi, r11d
    rdi = t77;

    // 0x18047a56a: and edi, r14d
    rdi = t78;

    // 0x18047a589: add eax, r9d
    rax = t79;

    // 0x18047a58c: mov r14d, eax
    r14 = t79;

    // 0x18047a58f: and r14d, r15d
    r14 = t80;

    // 0x18047a5cd: add esi, ecx
    rsi = t81;

    // 0x18047a5cf: sub esi, r10d
    rsi = t81;

    // 0x18047a5d2: shl rax, 0x16
    rax = t82;

    // 0x18047a5d6: or rdi, rax
    rdi = t83;

    // 0x18047a5d9: mov r10d, esi
    r10 = t81;

    // 0x18047a5dc: shl rsi, 0x2c
    rsi = t84;

    // 0x18047a5ea: and rdi, rax
    rdi = t85;

    // 0x18047a5ed: or rdi, rsi
    rdi = t86;

    // 0x18047a5fa: mov r9, rdi
    r9 = v21926;

    // 0x18047a5fd: xor r9, rax
    r9 = t87;

    // 0x18047a600: imul r9, rax
    r9 = t88;

    // 0x18047a60d: mov r14, r9
    r14 = v21944;

    // 0x18047a612: shr r14, cl
    r14 = t89;

    // 0x18047a615: mov rcx, r9
    rcx = v21944;

    // 0x18047a618: shr rcx, 0x3c
    rcx = t90;

    // 0x18047a61c: shr r14, cl
    r14 = t91;

    // 0x18047a629: mov r8, rdi
    r8 = v21926;

    // 0x18047a62c: xor r8, rax
    r8 = t92;

    // 0x18047a62f: imul r8, rax
    r8 = t93;

    // 0x18047a633: mov rax, r8
    rax = v22003;

    // 0x18047a638: shr rax, cl
    rax = t94;

    // 0x18047a63b: mov rcx, r8
    rcx = v22003;

    // 0x18047a63e: shr rcx, 0x3c
    rcx = t95;

    // 0x18047a642: shr rax, cl
    rax = t96;

    // 0x18047a64f: mov rsi, rdi
    rsi = v21926;

    // 0x18047a652: xor rsi, rcx
    rsi = t97;

    // 0x18047a655: imul rsi, rcx
    rsi = t98;

    // 0x18047a659: mov rdx, rsi
    rdx = v22045;

    // 0x18047a661: shr rdx, cl
    rdx = t99;

    // 0x18047a664: mov rcx, rsi
    rcx = v22045;

    // 0x18047a667: shr rcx, 0x3c
    rcx = t100;

    // 0x18047a66b: shr rdx, cl
    rdx = t101;

    // 0x18047a678: xor rdi, r15
    rdi = t102;

    // 0x18047a67b: imul rdi, r15
    rdi = t103;

    // 0x18047a67f: mov r12, rdi
    r12 = v22089;

    // 0x18047a684: shr r12, cl
    r12 = t104;

    // 0x18047a687: mov rcx, rdi
    rcx = v22089;

    // 0x18047a68a: shr rcx, 0x3c
    rcx = t105;

    // 0x18047a68e: shr r12, cl
    r12 = t106;

    // 0x18047a695: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3565;

    // 0x18047a69c: shr rcx, 0x3f
    rcx = t107;

    // 0x18047a6a0: mov ebx, ecx
    rbx = t108;

    // 0x18047a6a2: xor ebx, r11d
    rbx = t108;

    // 0x18047a6a5: shr r10d, 0x13
    r10 = t109;

    // 0x18047a6a9: and r10d, 1
    r10 = t110;

    // 0x18047a6ad: mov r11d, ecx
    r11 = t111;

    // 0x18047a6b0: xor r11b, r10b
    r11 = t112;

    // 0x18047a6b3: and r11b, bl
    r11 = t113;

    // 0x18047a6b6: xor r11b, r10b
    r11 = t114;

    // 0x18047a6b9: xor r14, r9
    r14 = t115;

    // 0x18047a6c6: imul r14, r9
    r14 = t116;

    // 0x18047a6ca: xor rax, r8
    rax = t117;

    // 0x18047a6d7: imul rax, r8
    rax = t118;

    // 0x18047a6db: xor rax, r14
    rax = t119;

    // 0x18047a6e8: xor r8, rax
    r8 = t120;

    // 0x18047a6eb: xor rdx, rsi
    rdx = t121;

    // 0x18047a6f8: imul rdx, rax
    rdx = t122;

    // 0x18047a6fc: xor rdx, r14
    rdx = t123;

    // 0x18047a709: xor rax, rdx
    rax = t124;

    // 0x18047a70c: or rax, r8
    rax = t125;

    // 0x18047a70f: xor r12, rdi
    r12 = t126;

    // 0x18047a712: imul r12, r15
    r12 = t127;

    // 0x18047a716: xor r12, r14
    r12 = t128;

    // 0x18047a723: xor rdx, r12
    rdx = t129;

    // 0x18047a726: or rdx, rax
    rdx = t130;

    // 0x18047a729: not r11b
    r11 = t131;

    // 0x18047a72c: setne al
    rax = t132;

    // 0x18047a72f: and al, r11b
    rax = t133;

    // 0x18047a732: xor cl, al
    rcx = t134;

    // 0x18047a734: and cl, bl
    rcx = t135;

    // 0x18047a736: xor cl, al
    rcx = t136;

    // 0x18047a738: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2802;

    // 0x18047a756: movzx ecx, cl
    rcx = t137;

    // 0x18047a760: or esi, ecx
    rsi = t138;

    // 0x18047a762: and esi, dword ptr [rbp - 0x78]
    rsi = t139;

    // 0x18047a765: shl esi, 4
    rsi = t140;

    // 0x18047a76b: add ax, si
    rax = t141;

    // 0x18047a76e: adc dx, 0
    rdx = t142;

    // 0x18047a772: shl edx, 0x10
    rdx = t143;

    // 0x18047a775: movzx eax, ax
    rax = t144;

    // 0x18047a778: add eax, dword ptr [rbp - 0x50]
    rax = t145;

    // 0x18047a77b: add eax, edx
    rax = t146;

    // 0x18047a782: and eax, edi
    rax = t147;

    // 0x18047a78e: setbe cl
    rcx = t148;

    // 0x18047a791: seta dl
    rdx = t149;

    // 0x18047a794: mov r8, qword ptr [rbp - 0x38]
    r8 = v21051;

    // 0x18047a798: add r8d, edx
    r8 = t150;

    // 0x18047a79b: mov esi, r8d
    rsi = t150;

    // 0x18047a79e: shl r8, 0x16
    r8 = t151;

    // 0x18047a7a2: or rax, r8
    rax = t152;

    // 0x18047a7a5: and esi, edi
    rsi = t153;

    // 0x18047a7b9: mov r8, qword ptr [rbp - 0x128]
    r8 = v21473;

    // 0x18047a7c8: seta dil
    rdi = t154;

    // 0x18047a7cc: and ecx, edx
    rcx = t155;

    // 0x18047a7ce: or ecx, edi
    rcx = t156;

    // 0x18047a7d0: add ecx, dword ptr [rbp - 0x18]
    rcx = t157;

    // 0x18047a7dd: and rax, rdx
    rax = t158;

    // 0x18047a7e0: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3563;

    // 0x18047a7ea: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v21571;

    // 0x18047a7f1: sub r13, rdx
    r13 = v22602;

    // 0x18047a7f4: add r13, rax
    r13 = t159;

    // 0x18047a7f7: shl rcx, 0x2c
    rcx = t160;

    // 0x18047a7fb: add r13, rcx
    r13 = t161;

    // 0x18047a7fe: mov rax, qword ptr [rbp - 0x170]
    rax = v21523;

    // 0x18047a808: add rax, rdx
    rax = v22645;

    // 0x18047a813: add rax, r13
    rax = v22653;

    // 0x18047a816: mov rcx, rax
    rcx = v22665;

    // 0x18047a823: mov r10, qword ptr [rax + rcx]
    r10 = 0x0;

    // 0x18047a834: mov r13, qword ptr [rbp - 0x10]
    r13 = v20706;

    // 0x18047a848: mov rdi, rcx
    rdi = v22700;

    // 0x18047a84b: mov rax, r10
    rax = v22677;

    // 0x18047a84e: shr rax, 0x1f
    rax = 0x0;

    // 0x18047a854: or ecx, 0x1f
    rcx = 0x1f;

    // 0x18047a85c: mov edx, esi
    rdx = 0x0;

    // 0x18047a85e: shl rsi, 0x1f
    rsi = 0x0;

    // 0x18047a86c: or r14, rsi
    r14 = v22740;

    // 0x18047a86f: mov r15, qword ptr [rbp - 0x88]
    r15 = v20998;

    // 0x18047a881: lea r9, [rbp - 0x3f0]
    r9 = 0x7fff001fea40;

    // 0x18047a888: sub r8, r9
    r8 = 0x80;

    // 0x18047a88f: mov r11, r8
    r11 = v22773;

    // 0x18047a892: sub r11, rdi
    r11 = v22792;

    // 0x18047a895: add rdi, r9
    rdi = v22771;

    // 0x18047a89f: mov r12, qword ptr [rbp - 0x2b8]
    r12 = v2982;

    // 0x18047a8a6: imul r11, r12
    r11 = v22794;

    // 0x1803c8b27: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8b2c;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t169;
    *(uint8_t*)0x7fff001fee7e = t170;
    *(uint8_t*)0x7fff001fee7d = t171;
    *(uint8_t*)0x7fff001fee7c = t172;
    *(uint8_t*)0x7fff001fee7b = t173;
    *(uint8_t*)0x7fff001fee7a = t174;
    *(uint8_t*)0x7fff001fee79 = t175;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t183;
    *(uint8_t*)0x7fff001feebe = t184;
    *(uint8_t*)0x7fff001feebd = t185;
    *(uint8_t*)0x7fff001feebc = t186;
    *(uint8_t*)0x7fff001feebb = t187;
    *(uint8_t*)0x7fff001feeba = t188;
    *(uint8_t*)0x7fff001feeb9 = t189;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t190;
    *(uint8_t*)0x7fff001feec6 = t191;
    *(uint8_t*)0x7fff001feec5 = t192;
    *(uint8_t*)0x7fff001feec4 = t193;
    *(uint8_t*)0x7fff001feec3 = t194;
    *(uint8_t*)0x7fff001feec2 = t195;
    *(uint8_t*)0x7fff001feec1 = t196;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t197;
    *(uint8_t*)0x7fff001feee6 = t198;
    *(uint8_t*)0x7fff001feee5 = t199;
    *(uint8_t*)0x7fff001feee4 = t200;
    *(uint8_t*)0x7fff001feee3 = t201;
    *(uint8_t*)0x7fff001feee2 = t202;
    *(uint8_t*)0x7fff001feee1 = t203;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t204;
    *(uint8_t*)0x7fff001feefe = t205;
    *(uint8_t*)0x7fff001feefd = t206;
    *(uint8_t*)0x7fff001feefc = t207;
    *(uint8_t*)0x7fff001feefb = t208;
    *(uint8_t*)0x7fff001feefa = t209;
    *(uint8_t*)0x7fff001feef9 = t210;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t211;
    *(uint8_t*)0x7fff001fef0e = t212;
    *(uint8_t*)0x7fff001fef0d = t213;
    *(uint8_t*)0x7fff001fef0c = t214;
    *(uint8_t*)0x7fff001fef0b = t215;
    *(uint8_t*)0x7fff001fef0a = t216;
    *(uint8_t*)0x7fff001fef09 = t217;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t218;
    *(uint8_t*)0x7fff001fef36 = t219;
    *(uint8_t*)0x7fff001fef35 = t220;
    *(uint8_t*)0x7fff001fef34 = t221;
    *(uint8_t*)0x7fff001fef33 = t222;
    *(uint8_t*)0x7fff001fef32 = t223;
    *(uint8_t*)0x7fff001fef31 = t224;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t232;
    *(uint8_t*)0x7fff001fef7e = t233;
    *(uint8_t*)0x7fff001fef7d = t234;
    *(uint8_t*)0x7fff001fef7c = t235;
    *(uint8_t*)0x7fff001fef7b = t236;
    *(uint8_t*)0x7fff001fef7a = t237;
    *(uint8_t*)0x7fff001fef79 = t238;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t239;
    *(uint8_t*)0x7fff001fefbe = t240;
    *(uint8_t*)0x7fff001fefbd = t241;
    *(uint8_t*)0x7fff001fefbc = t242;
    *(uint8_t*)0x7fff001fefbb = t243;
    *(uint8_t*)0x7fff001fefba = t244;
    *(uint8_t*)0x7fff001fefb9 = t245;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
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
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c8b36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180189e5e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x5c;
    *(uint8_t*)0x7fff001fee46 = 0x96;
    *(uint8_t*)0x7fff001fee45 = 0x71;
    *(uint8_t*)0x7fff001fee44 = 0xd7;
    *(uint8_t*)0x7fff001fee43 = 0x19;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0xaf;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180189e6f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x47;
    *(uint8_t*)0x7fff001fefde = 0x28;
    *(uint8_t*)0x7fff001fefdd = 0x8;
    *(uint8_t*)0x7fff001fefdc = 0x6a;
    *(uint8_t*)0x7fff001fefdb = 0x5;
    *(uint8_t*)0x7fff001fefda = 0xff;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180476f55: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180476fa4: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = t246;
    *(uint8_t*)0x7fff001feb36 = t247;
    *(uint8_t*)0x7fff001feb35 = t248;
    *(uint8_t*)0x7fff001feb34 = t249;
    *(uint8_t*)0x7fff001feb33 = t250;
    *(uint8_t*)0x7fff001feb32 = t251;
    *(uint8_t*)0x7fff001feb31 = t252;
    *(uint64_t*)0x7fff001feb30 = v2815;

    // 0x180476fb7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xacc129b58cacc0ae;

    // 0x180476fc1: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v2849;

    // 0x180476fd4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd153058807576a66;

    // 0x180476fdb: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2881;

    // 0x180476fee: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd153058807576a65;

    // 0x180476ff8: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v2911;

    // 0x180477045: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v2982;

    // 0x180477083: mov ecx, eax
    *(bytes<0>*)<sym> = t253;

    // 0x1804770b2: mov ecx, eax
    *(bytes<0>*)<sym> = t254;

    // 0x1804770d2: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = t255;
    *(uint8_t*)0x7fff001fec56 = t256;
    *(uint8_t*)0x7fff001fec55 = t257;
    *(uint8_t*)0x7fff001fec54 = t258;
    *(uint8_t*)0x7fff001fec53 = t259;
    *(uint8_t*)0x7fff001fec52 = t260;
    *(uint8_t*)0x7fff001fec51 = t261;
    *(uint64_t*)0x7fff001fec50 = v2792;

    // 0x1804770ed: mov byte ptr [rbp - 0x2c0], r14b
    *(uint8_t*)0x7fff001feb70 = 0x20;

    // 0x1804770f7: mov ecx, eax
    *(bytes<0>*)<sym> = t262;

    // 0x180477113: mov qword ptr [rbp - 0x2c8], rbx
    *(uint8_t*)0x7fff001feb6f = t263;
    *(uint8_t*)0x7fff001feb6e = t264;
    *(uint8_t*)0x7fff001feb6d = t265;
    *(uint8_t*)0x7fff001feb6c = t266;
    *(uint8_t*)0x7fff001feb6b = t267;
    *(uint8_t*)0x7fff001feb6a = t268;
    *(uint8_t*)0x7fff001feb69 = t269;
    *(uint64_t*)0x7fff001feb68 = v3145;

    // 0x180477154: mov ecx, eax
    *(bytes<0>*)<sym> = t270;

    // 0x18047716d: cmp r9, rax
    *(bytes<0>*)<sym> = t271;

    // 0x180477178: and eax, esi
    *(bytes<0>*)<sym> = t272;

    // 0x18047717d: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t273;
    *(uint8_t*)0x7fff001feafe = t274;
    *(uint8_t*)0x7fff001feafd = t275;
    *(uint8_t*)0x7fff001feafc = t276;
    *(uint8_t*)0x7fff001feafb = t277;
    *(uint8_t*)0x7fff001feafa = t278;
    *(uint8_t*)0x7fff001feaf9 = t279;
    *(uint64_t*)0x7fff001feaf8 = v3368;

    // 0x18047718e: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x47;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0x8;
    *(uint8_t*)0x7fff001fed64 = 0x6a;
    *(uint8_t*)0x7fff001fed63 = 0x5;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xc4;
    *(uint64_t*)0x7fff001fed60 = v2802;

    // 0x1804771a5: mov qword ptr [rbp - 0x3d0], r12
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x7f;
    *(uint8_t*)0x7fff001fea64 = 0xff;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x1f;
    *(uint8_t*)0x7fff001fea61 = 0xee;
    *(uint64_t*)0x7fff001fea60 = v2673;

    // 0x1804771b4: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = t280;
    *(uint8_t*)0x7fff001feb46 = t281;
    *(uint8_t*)0x7fff001feb45 = t282;
    *(uint8_t*)0x7fff001feb44 = t283;
    *(uint8_t*)0x7fff001feb43 = t284;
    *(uint8_t*)0x7fff001feb42 = t285;
    *(uint8_t*)0x7fff001feb41 = t286;
    *(uint64_t*)0x7fff001feb40 = v3429;

    // 0x1804771ce: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = t287;
    *(uint8_t*)0x7fff001fea4e = t288;
    *(uint8_t*)0x7fff001fea4d = t289;
    *(uint8_t*)0x7fff001fea4c = t290;
    *(uint8_t*)0x7fff001fea4b = t291;
    *(uint8_t*)0x7fff001fea4a = t292;
    *(uint8_t*)0x7fff001fea49 = t293;
    *(uint64_t*)0x7fff001fea48 = v3453;

    // 0x1804771d9: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x5c;
    *(uint8_t*)0x7fff001feaa6 = 0x96;
    *(uint8_t*)0x7fff001feaa5 = 0x71;
    *(uint8_t*)0x7fff001feaa4 = 0xd7;
    *(uint8_t*)0x7fff001feaa3 = 0x19;
    *(uint8_t*)0x7fff001feaa2 = 0x20;
    *(uint8_t*)0x7fff001feaa1 = 0xaf;
    *(uint64_t*)0x7fff001feaa0 = v3472;

    // 0x1804771e5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t298;
    *(uint8_t*)0x7fff001fedca = t299;
    *(uint8_t*)0x7fff001fedc9 = t300;
    *(uint64_t*)0x7fff001fedc8 = v3485;

    // 0x1804771ee: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = t301;
    *(uint8_t*)0x7fff001feb26 = t302;
    *(uint8_t*)0x7fff001feb25 = t303;
    *(uint8_t*)0x7fff001feb24 = t304;
    *(uint8_t*)0x7fff001feb23 = t305;
    *(uint8_t*)0x7fff001feb22 = t306;
    *(uint8_t*)0x7fff001feb21 = t307;
    *(uint64_t*)0x7fff001feb20 = v3498;

    // 0x1804771fa: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3511;

    // 0x180477206: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3524;

    // 0x180477212: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t308;
    *(uint8_t*)0x7fff001fede6 = t309;
    *(uint8_t*)0x7fff001fede5 = t310;
    *(uint8_t*)0x7fff001fede4 = t311;
    *(uint8_t*)0x7fff001fede3 = t312;
    *(uint8_t*)0x7fff001fede2 = t313;
    *(uint8_t*)0x7fff001fede1 = t314;
    *(uint64_t*)0x7fff001fede0 = v3537;

    // 0x18047721e: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t315;
    *(uint8_t*)0x7fff001feb2e = t316;
    *(uint8_t*)0x7fff001feb2d = t317;
    *(uint8_t*)0x7fff001feb2c = t318;
    *(uint8_t*)0x7fff001feb2b = t319;
    *(uint8_t*)0x7fff001feb2a = t320;
    *(uint8_t*)0x7fff001feb29 = t321;
    *(uint64_t*)0x7fff001feb28 = v3550;

    // 0x180477235: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t322;
    *(uint8_t*)0x7fff001fed06 = t323;
    *(uint8_t*)0x7fff001fed05 = t324;
    *(uint8_t*)0x7fff001fed04 = t325;
    *(uint8_t*)0x7fff001fed03 = t326;
    *(uint8_t*)0x7fff001fed02 = t327;
    *(uint8_t*)0x7fff001fed01 = t328;
    *(uint64_t*)0x7fff001fed00 = v3565;

    // 0x180477244: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t329;
    *(uint8_t*)0x7fff001feb1e = t330;
    *(uint8_t*)0x7fff001feb1d = t331;
    *(uint8_t*)0x7fff001feb1c = t332;
    *(uint8_t*)0x7fff001feb1b = t333;
    *(uint8_t*)0x7fff001feb1a = t334;
    *(uint8_t*)0x7fff001feb19 = t335;
    *(uint64_t*)0x7fff001feb18 = v3578;

    // 0x180477253: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x60;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x4;
    *(uint64_t*)0x7fff001feb10 = v3591;

    // 0x180477262: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3604;

    // 0x180477279: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = t336;
    *(uint8_t*)0x7fff001feb3e = t337;
    *(uint8_t*)0x7fff001feb3d = t338;
    *(uint8_t*)0x7fff001feb3c = t339;
    *(uint8_t*)0x7fff001feb3b = t340;
    *(uint8_t*)0x7fff001feb3a = t341;
    *(uint8_t*)0x7fff001feb39 = t342;
    *(uint64_t*)0x7fff001feb38 = v3619;

    // 0x180477288: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v3632;

    // 0x180477297: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v3645;

    // 0x1804772c4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v3563;

    // 0x1804772ce: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0xff;
    *(uint8_t*)0x7fff001feb86 = 0xff;
    *(uint8_t*)0x7fff001feb85 = 0xff;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0xff;
    *(uint8_t*)0x7fff001feb82 = 0xff;
    *(uint8_t*)0x7fff001feb81 = 0xfa;
    *(uint64_t*)0x7fff001feb80 = v3686;

    // 0x1804772df: mov qword ptr [rbp - 0x2e8], r10
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v2794;

    // 0x18047730a: mov qword ptr [rbp - 0x260], rcx
    *(uint64_t*)0x7fff001febd0 = v3750;

    // 0x180477327: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3780;

    // 0x180477332: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x41;
    *(uint8_t*)0x7fff001fec0e = 0xcd;
    *(uint8_t*)0x7fff001fec0d = 0x87;
    *(uint8_t*)0x7fff001fec0c = 0xa9;
    *(uint8_t*)0x7fff001fec0b = 0x94;
    *(uint8_t*)0x7fff001fec0a = 0x20;
    *(uint8_t*)0x7fff001fec09 = 0xff;
    *(uint64_t*)0x7fff001fec08 = v3795;

    // 0x18047733f: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0xbe;
    *(uint8_t*)0x7fff001fec16 = 0x32;
    *(uint8_t*)0x7fff001fec15 = 0xf8;
    *(uint8_t*)0x7fff001fec14 = 0x55;
    *(uint8_t*)0x7fff001fec13 = 0x6b;
    *(uint8_t*)0x7fff001fec12 = 0xfe;
    *(uint8_t*)0x7fff001fec11 = 0xea;
    *(uint64_t*)0x7fff001fec10 = v3818;

    // 0x180477356: mov dword ptr [rbp - 0x254], edi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x18047736a: mov qword ptr [rbp - 0x3c0], rsi
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v3876;

    // 0x180477376: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3898;

    // 0x180477382: mov byte ptr [rbp - 0x93], bl
    *(uint8_t*)0x7fff001fed9d = 0x0;

    // 0x180477392: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3932;

    // 0x180477399: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3949;

    // 0x1804773bb: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804773c1: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804773e2: mov qword ptr [rbp - 0x330], r9
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4050;

    // 0x1804773f9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4091;

    // 0x18047740a: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477414: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477428: mov byte ptr [rbp - 0x92], dil
    *(uint8_t*)0x7fff001fed9e = 0x0;

    // 0x18047742f: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047743c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047746e: mov qword ptr [rbp - 0x3c8], r14
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v4289;

    // 0x180477482: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4324;

    // 0x1804774b7: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4394;

    // 0x1804774cb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4425;

    // 0x1804774f1: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477505: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477510: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047752c: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477532: mov byte ptr [rbp - 0x1c], sil
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x18047754f: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x18047755c: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047755f: mov byte ptr [rbp - 0x1b], r9b
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x18047756c: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047757a: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180477580: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x18047758e: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v4736;

    // 0x1804775a2: mov dword ptr [rbp - 0x2d8], eax
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x1804776e1: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5173;

    // 0x1804776fd: mov dword ptr [rbp - 0xc8], r8d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180477714: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x18047773c: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18047777e: mov qword ptr [rbp - 0x238], rax
    *(uint64_t*)0x7fff001febf8 = v5411;

    // 0x18047779b: mov qword ptr [rbp - 0x240], rax
    *(uint64_t*)0x7fff001febf0 = v5456;

    // 0x1804777b3: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804777c1: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804777de: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v5565;

    // 0x18047780e: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477817: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477822: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047782d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047783c: mov qword ptr [rbp - 0x1c0], rsi
    *(uint64_t*)0x7fff001fec70 = v5730;

    // 0x180477848: mov dword ptr [rbp - 0x1b8], edx
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x180477853: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180477860: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5800;

    // 0x18047787a: mov qword ptr [rbp - 0x248], rax
    *(uint64_t*)0x7fff001febe8 = v5834;

    // 0x180477881: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3848;

    // 0x18047788c: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v5121;

    // 0x1804778ac: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v5921;

    // 0x1804778b7: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v5939;

    // 0x1804778d3: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804778e0: mov qword ptr [rbp - 0x1e8], rdi
    *(uint64_t*)0x7fff001fec48 = v5903;

    // 0x1804778f4: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804778fe: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047791d: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477931: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477938: mov dword ptr [rbp - 0x360], r8d
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x180477948: test dil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477962: cmp sil, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x18047796d: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047797d: cmp cl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477984: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v6250;

    // 0x18047799f: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x180477a63: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6519;

    // 0x180477b0c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6708;

    // 0x180477b41: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180477b54: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180477c74: mov byte ptr [rbp - 0x108], cl
    *(uint8_t*)0x7fff001fed28 = 0x0;

    // 0x180477cac: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7219;

    // 0x180477d26: cmp al, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180477d32: cmp dl, bl
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180477d44: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7467;

    // 0x180477df0: mov qword ptr [rbp - 0x190], rdx
    *(uint64_t*)0x7fff001feca0 = v7764;

    // 0x180477e24: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7836;

    // 0x180477e32: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v7856;

    // 0x180477e53: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477e63: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477e6e: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477e86: mov byte ptr [rbp - 0x91], r9b
    *(uint8_t*)0x7fff001fed9f = 0x0;

    // 0x180477e8d: cmp r9b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x180477e9b: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477ea6: mov dword ptr [rbp - 0x1a8], r14d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x180477eb8: mov byte ptr [rbp - 0x90], cl
    *(uint8_t*)0x7fff001feda0 = 0x0;

    // 0x180477ec2: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477ed1: cmp cl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477ed9: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477ee5: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180477ef8: mov dword ptr [rbp - 0x358], eax
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x180477f0f: mov dword ptr [rbp - 0x354], eax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x180478056: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8446;

    // 0x180478084: mov byte ptr [rbp - 0x80], cl
    *(uint8_t*)0x7fff001fedb0 = 0x0;

    // 0x180478093: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8705;

    // 0x1804780be: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v8757;

    // 0x1804780d0: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8782;

    // 0x1804780ea: mov qword ptr [rbp - 0x268], rsi
    *(uint64_t*)0x7fff001febc8 = v8820;

    // 0x180478113: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478121: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478140: mov qword ptr [rbp - 0x378], r15
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v8942;

    // 0x18047815c: mov qword ptr [rbp - 0x270], rax
    *(uint64_t*)0x7fff001febc0 = v8980;

    // 0x180478176: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v9018;

    // 0x18047817d: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478187: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804781a5: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804781b2: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804781c0: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v9141;

    // 0x1804781cd: mov byte ptr [rbp - 0x3a], bl
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x1804781da: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v9187;

    // 0x180478220: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v9266;

    // 0x180478231: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v9288;

    // 0x180478245: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v9310;

    // 0x180478263: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478270: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v9341;

    // 0x18047827f: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047828a: test dil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804782af: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804782c9: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804782d7: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804782e3: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804782f4: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x1804782fa: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v9603;

    // 0x180478305: mov dword ptr [rbp - 0x34c], ecx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x180478315: mov dword ptr [rbp - 0x350], esi
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x18047848d: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9891;

    // 0x1804784ac: mov byte ptr [rbp - 0x39], cl
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x1804784e0: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v10181;

    // 0x180478505: cmp byte ptr [rbp - 0x88], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478513: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047852a: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v10277;

    // 0x180478546: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v10316;

    // 0x18047855b: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478565: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478573: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047857e: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478593: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10471;

    // 0x1804785ba: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10506;

    // 0x1804786f0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10904;

    // 0x1804786fa: mov byte ptr [rbp - 0x8f], sil
    *(uint8_t*)0x7fff001feda1 = 0x0;

    // 0x1804787a2: cmp dl, 1
    *(bytes<0>*)<sym> = 0x7e;

    // 0x1804787b4: cmp sil, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804787bb: test al, 0x7f
    *(bytes<0>*)<sym> = 0x7f;

    // 0x1804787d7: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11250;

    // 0x180478817: mov qword ptr [rbp - 0x230], r13
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11397;

    // 0x180478933: mov dword ptr [rbp - 0x1d0], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x18047893c: mov dword ptr [rbp - 0x1d4], r8d
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x180478948: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18047896c: mov qword ptr [rbp - 0x2a8], r8
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11914;

    // 0x18047898a: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11955;

    // 0x1804789a9: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v11990;

    // 0x1804789b0: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804789c2: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804789d9: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12063;

    // 0x1804789e9: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v12084;

    // 0x180478a2d: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478a47: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478a51: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478a69: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478a85: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x180478a92: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478aa1: test r9b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478ab2: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180478ab8: mov qword ptr [rbp - 0x3b0], rsi
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v12418;

    // 0x180478ac2: mov dword ptr [rbp - 0x348], ecx
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x180478ace: mov dword ptr [rbp - 0x164], edi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x180478c2d: mov dword ptr [rbp - 0x1b0], ebx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x180478c61: mov dword ptr [rbp - 0x138], edx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180478cd8: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478ce3: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478d05: mov qword ptr [rbp - 0x270], r9
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v13161;

    // 0x180478d28: mov qword ptr [rbp - 0x238], r12
    *(uint64_t*)0x7fff001febf8 = v13208;

    // 0x180478d2f: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478d39: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478d47: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478d54: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478d62: mov qword ptr [rbp - 0x288], r8
    *(uint64_t*)0x7fff001feba8 = v13309;

    // 0x180478d72: mov dword ptr [rbp - 0xe0], edi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180478d91: mov qword ptr [rbp - 0x280], r13
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v13382;

    // 0x180478dcd: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478ddd: mov qword ptr [rbp - 0x240], rsi
    *(uint64_t*)0x7fff001febf0 = v13446;

    // 0x180478df1: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478dfc: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478e1d: mov byte ptr [rbp - 0x8e], r8b
    *(uint8_t*)0x7fff001feda2 = 0x0;

    // 0x180478e24: cmp r8b, 0x7f
    *(bytes<0>*)<sym> = 0x81;

    // 0x180478e2c: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478e36: mov dword ptr [rbp - 0x340], r10d
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x180478e48: mov byte ptr [rbp - 0x1a], al
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x180478e57: cmp r8b, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478e5f: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478e6a: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478e75: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180478e86: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x180478e9c: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x180478f64: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v14020;

    // 0x180478ff4: mov qword ptr [rbp - 0x248], rbx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v14038;

    // 0x180479012: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180479047: cmp byte ptr [rbp - 0x19], r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047905f: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479075: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v14362;

    // 0x180479079: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479093: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804790af: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14459;

    // 0x1804790d9: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14496;

    // 0x18047920c: mov byte ptr [rbp - 0x19], cl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x180479245: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v14964;

    // 0x1804792cb: cmp al, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804792da: cmp bl, dl
    *(bytes<0>*)<sym> = 0x7e;

    // 0x1804792ec: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15216;

    // 0x180479402: mov byte ptr [rbp - 0x178], r13b
    *(uint8_t*)0x7fff001fecb8 = 0x0;

    // 0x180479447: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x180479457: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x18047946c: cmp word ptr [rbp - 0x5c], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479476: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180479483: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804794e4: mov dword ptr [rbp - 0x200], r9d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180479532: mov dword ptr [rbp - 0x180], r9d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18047953b: mov dword ptr [rbp - 0x208], ebx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint32_t*)0x7fff001fec28 = 0x0;

    // 0x180479545: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v16112;

    // 0x180479577: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16172;

    // 0x18047957e: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047958d: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804795b1: mov dword ptr [rbp - 0x190], r8d
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180479602: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047961c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479627: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479641: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479647: mov byte ptr [rbp - 0x1d4], sil
    *(uint8_t*)0x7fff001fec5c = 0x0;

    // 0x180479665: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180479672: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479678: mov byte ptr [rbp - 0x1d0], dil
    *(uint8_t*)0x7fff001fec60 = 0x0;

    // 0x180479688: test r14b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479699: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x18047969f: mov dword ptr [rbp - 0x1cc], edx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1804796a9: mov dword ptr [rbp - 0x2a8], ecx
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x1804796b8: mov dword ptr [rbp - 0x1c8], esi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x18047980e: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16891;

    // 0x180479817: mov byte ptr [rbp - 0x8b], bl
    *(uint8_t*)0x7fff001feda5 = 0x0;

    // 0x180479822: mov byte ptr [rbp - 0x8a], bl
    *(uint8_t*)0x7fff001feda6 = 0x0;

    // 0x180479837: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v17103;

    // 0x180479851: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18047985d: mov byte ptr [rbp - 0x8c], sil
    *(uint8_t*)0x7fff001feda4 = 0x0;

    // 0x180479867: mov qword ptr [rbp - 0x3a0], r9
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v17175;

    // 0x180479886: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v17207;

    // 0x18047988f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v17220;

    // 0x18047989d: cmp byte ptr [rbp - 0xe8], r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804798ae: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804798bc: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v17276;

    // 0x1804798c6: mov dword ptr [rbp - 0x280], eax
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x1804798d0: cmp byte ptr [rbp - 0xa0], r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804798ed: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804798f8: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v17359;

    // 0x180479905: mov byte ptr [rbp - 0x8d], dl
    *(uint8_t*)0x7fff001feda3 = 0x0;

    // 0x18047992a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17409;

    // 0x18047993a: mov byte ptr [rbp - 0x89], al
    *(uint8_t*)0x7fff001feda7 = 0x0;

    // 0x180479961: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17515;

    // 0x180479999: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804799a4: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804799c0: mov qword ptr [rbp - 0x268], r13
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v17656;

    // 0x1804799e3: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v17701;

    // 0x1804799ea: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804799f4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479a00: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479a10: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479a1e: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v17804;

    // 0x180479a2a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17830;

    // 0x180479a86: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479a99: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v17941;

    // 0x180479aa9: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479ab4: test bl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479ad7: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479afe: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x180479b0c: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479b20: test sil, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479b31: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180479b37: mov dword ptr [rbp - 0x11c], edx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x180479b41: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x180479b4e: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180479cae: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18501;

    // 0x180479de4: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180479e20: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19119;

    // 0x180479ea1: cmp sil, 1
    *(bytes<0>*)<sym> = 0x7e;

    // 0x180479eb0: cmp bl, 0x7e
    *(bytes<0>*)<sym> = 0x0;

    // 0x180479eb6: test al, 0x7f
    *(bytes<0>*)<sym> = 0x7f;

    // 0x180479ed6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19391;

    // 0x18047a011: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18047a023: cmp word ptr [rbp - 0x188], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a03c: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a04f: cmp word ptr [rbp - 0x208], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a059: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18047a06a: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a143: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18047a15a: cmp word ptr [rbp - 0x18], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a16f: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a17f: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a194: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a276: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x5;
    *(uint64_t*)0x7fff001fee20 = v20706;

    // 0x18047a29f: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v20762;

    // 0x18047a2d7: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x11;
    *(uint8_t*)0x7fff001fee06 = 0x1a;
    *(uint8_t*)0x7fff001fee05 = 0xe0;
    *(uint8_t*)0x7fff001fee04 = 0xb0;
    *(uint8_t*)0x7fff001fee03 = 0x66;
    *(uint8_t*)0x7fff001fee02 = 0xa6;
    *(uint8_t*)0x7fff001fee01 = 0x95;
    *(uint64_t*)0x7fff001fee00 = v20744;

    // 0x18047a2ed: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v20862;

    // 0x18047a339: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8f638bfe3b3711d4;

    // 0x18047a340: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v20968;

    // 0x18047a373: mov edx, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x18047a375: and edx, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x18047a378: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = t345;
    *(uint8_t*)0x7fff001fed7a = t346;
    *(uint8_t*)0x7fff001fed79 = t347;
    *(uint32_t*)0x7fff001fed78 = v21021;

    // 0x18047a37e: lea eax, [rcx + 0x20]
    *(bytes<0>*)<sym> = t348;

    // 0x18047a381: and eax, r11d
    *(bytes<0>*)<sym> = t349;

    // 0x18047a38e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t350;
    *(uint8_t*)0x7fff001fedfe = t351;
    *(uint8_t*)0x7fff001fedfd = t352;
    *(uint8_t*)0x7fff001fedfc = t353;
    *(uint8_t*)0x7fff001fedfb = t354;
    *(uint8_t*)0x7fff001fedfa = t355;
    *(uint8_t*)0x7fff001fedf9 = t356;
    *(uint64_t*)0x7fff001fedf8 = v21051;

    // 0x18047a392: mov ecx, edi
    *(bytes<0>*)<sym> = t357;

    // 0x18047a394: and ecx, r11d
    *(bytes<0>*)<sym> = t358;

    // 0x18047a39a: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = t359;
    *(uint8_t*)0x7fff001fed72 = t360;
    *(uint8_t*)0x7fff001fed71 = t361;
    *(uint32_t*)0x7fff001fed70 = v21072;

    // 0x18047a3a6: cmp eax, edx
    *(bytes<0>*)<sym> = t362;

    // 0x18047a3a8: mov ecx, edi
    *(bytes<0>*)<sym> = t357;

    // 0x18047a3aa: adc ecx, 0
    *(bytes<0>*)<sym> = t363;

    // 0x18047a3bb: mov dword ptr [rdx + rdi], r14d
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x18047a3c8: and edx, r9d
    *(bytes<0>*)<sym> = t364;

    // 0x18047a3d2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t365;
    *(uint8_t*)0x7fff001fee1e = t366;
    *(uint8_t*)0x7fff001fee1d = t367;
    *(uint8_t*)0x7fff001fee1c = t368;
    *(uint8_t*)0x7fff001fee1b = t369;
    *(uint8_t*)0x7fff001fee1a = t370;
    *(uint8_t*)0x7fff001fee19 = t371;
    *(uint64_t*)0x7fff001fee18 = v21148;

    // 0x18047a3d6: cmp edx, r11d
    *(bytes<0>*)<sym> = t372;

    // 0x18047a3d9: adc ecx, 0
    *(bytes<0>*)<sym> = t373;

    // 0x18047a441: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18047a458: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a477: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20998;

    // 0x18047a4b0: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xa3;
    *(uint8_t*)0x7fff001fed0e = 0xba;
    *(uint8_t*)0x7fff001fed0d = 0x49;
    *(uint8_t*)0x7fff001fed0c = 0x1c;
    *(uint8_t*)0x7fff001fed0b = 0xa2;
    *(uint8_t*)0x7fff001fed0a = 0xd0;
    *(uint8_t*)0x7fff001fed09 = 0x54;
    *(uint64_t*)0x7fff001fed08 = v21473;

    // 0x18047a4e5: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x8f;
    *(uint8_t*)0x7fff001fecc6 = 0xc6;
    *(uint8_t*)0x7fff001fecc5 = 0x17;
    *(uint8_t*)0x7fff001fecc4 = 0x10;
    *(uint8_t*)0x7fff001fecc3 = 0x33;
    *(uint8_t*)0x7fff001fecc2 = 0x8d;
    *(uint8_t*)0x7fff001fecc1 = 0x82;
    *(uint64_t*)0x7fff001fecc0 = v21523;

    // 0x18047a507: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21571;

    // 0x18047a51d: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x5ff6cb9;

    // 0x18047a53c: mov esi, eax
    *(bytes<0>*)<sym> = t374;

    // 0x18047a544: and esi, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x18047a555: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a55e: mov r9d, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x18047a561: and r9d, r14d
    *(bytes<0>*)<sym> = t377;

    // 0x18047a564: mov edi, r10d
    *(bytes<0>*)<sym> = t376;

    // 0x18047a56a: and edi, r14d
    *(bytes<0>*)<sym> = t378;

    // 0x18047a576: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a589: add eax, r9d
    *(bytes<0>*)<sym> = t374;

    // 0x18047a58f: and r14d, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x18047a595: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a59e: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a5b5: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18047a5cd: add esi, ecx
    *(bytes<0>*)<sym> = t380;

    // 0x18047a6a0: mov ebx, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x18047a6a5: shr r10d, 0x13
    *(bytes<0>*)<sym> = t382;

    // 0x18047a6a9: and r10d, 1
    *(bytes<0>*)<sym> = t383;

    // 0x18047a6ad: mov r11d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x18047a756: movzx ecx, cl
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x18047a759: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t386;
    *(uint8_t*)0x7fff001fed3e = t387;
    *(uint8_t*)0x7fff001fed3d = t388;
    *(uint8_t*)0x7fff001fed3c = t389;
    *(uint8_t*)0x7fff001fed3b = t390;
    *(uint8_t*)0x7fff001fed3a = t391;
    *(uint8_t*)0x7fff001fed39 = t392;
    *(uint64_t*)0x7fff001fed38 = v22371;

    // 0x18047a760: or esi, ecx
    *(bytes<0>*)<sym> = t393;

    // 0x18047a762: and esi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t394;

    // 0x18047a765: shl esi, 4
    *(bytes<0>*)<sym> = t395;

    // 0x18047a772: shl edx, 0x10
    *(bytes<0>*)<sym> = t396;

    // 0x18047a775: movzx eax, ax
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x18047a778: add eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t399;

    // 0x18047a77b: add eax, edx
    *(bytes<0>*)<sym> = t400;

    // 0x18047a782: and eax, edi
    *(bytes<0>*)<sym> = t401;

    // 0x18047a788: cmp dword ptr [rbp - 0xb8], eax
    *(bytes<0>*)<sym> = t402;

    // 0x18047a798: add r8d, edx
    *(bytes<0>*)<sym> = t403;

    // 0x18047a7a5: and esi, edi
    *(bytes<0>*)<sym> = t404;

    // 0x18047a7a9: cmp dword ptr [rbp - 0xc0], esi
    *(bytes<0>*)<sym> = t405;

    // 0x18047a7c4: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22551;

    // 0x18047a7cc: and ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x18047a7ce: or ecx, edi
    *(bytes<0>*)<sym> = t407;

    // 0x18047a7d0: add ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t408;

    // 0x18047a88b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22773;

    // 0x18047a898: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v22802;

    // 0x18047a8aa: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22823;
```
