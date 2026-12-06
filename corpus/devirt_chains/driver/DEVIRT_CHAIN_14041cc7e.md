# Devirtualized pseudocode — chain driver_14041cc7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041cc7e` |
| seed | `0x37d70ccf8d08cf93` |
| insns_emulated | `4000` |
| expected_insns | `765` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 725 |
| raw mem_writes | 7425 |
| stmts after lifting | 8150 |
| constant-only writes before fold | 7395 |
| constant-only writes after fold  | 7395 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6842 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18cc
```

## CSE common sub-expressions

```
    t1 = (v2952 ^ v2950)
    t2 = (v2954 * v2950)
    t3 = (v2965 >> 0x3c)
    t4 = (v2974 >> 0x20)
    t5 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
    t6 = (v2983 ^ v2961)
    t7 = (v2990 * v2950)
    t8 = (v3005 ^ v3003)
    t9 = (v3007 * v3003)
   t10 = (v3018 >> 0x3c)
   t11 = (v3027 >> 0x20)
   t12 = (v3029 >> (zext<64>(extract<7:0>(v3020)) & 0x3f))
   t13 = (v3036 ^ v3014)
   t14 = (v3043 * v3003)
   t15 = (v3050 ^ v3001)
   t16 = (v3061 ^ v3054)
   t17 = (v3072 ^ v3070)
   t18 = (v3087 * v3070)
   t19 = (v3098 >> 0x3c)
   t20 = (v3107 >> 0x20)
   t21 = (v3109 >> (zext<64>(extract<7:0>(v3100)) & 0x3f))
   t22 = (v3116 ^ v3094)
   t23 = (v3123 * v3070)
   t24 = (v3130 ^ v3001)
   t25 = (v3152 ^ v3134)
   t26 = (v3154 | v3063)
   t27 = concat(0x0, ((v3173 == 1) ? 0x1 : 0x0))
   t28 = (v3179 ^ v3177)
   t29 = (v3181 * v3177)
   t30 = (v3192 >> 0x3c)
   t31 = (v3201 >> 0x20)
   t32 = (v3203 >> (zext<64>(extract<7:0>(v3194)) & 0x3f))
   t33 = (v3210 ^ v3188)
   t34 = (v3217 * v3177)
   t35 = (v3224 ^ v3001)
   t36 = concat(0x0, ((v3243 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3249)
   t38 = (v3951 ^ v3949)
   t39 = (v3955 * v3949)
   t40 = (v3966 >> 0x3c)
   t41 = (v3975 >> 0x20)
   t42 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t43 = (v3984 ^ v3962)
   t44 = (v3991 * v3949)
   t45 = (v4004 ^ v4002)
   t46 = (v4008 * v4002)
   t47 = (v4019 >> 0x3c)
   t48 = (v4028 >> 0x20)
   t49 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t50 = (v4037 ^ v4015)
   t51 = (v4044 * v4002)
   t52 = (v3998 ^ v4051)
   t53 = (v4062 ^ v4055)
   t54 = (v3953 ^ v4071)
   t55 = (v4084 * v4071)
   t56 = (v4095 >> 0x3c)
   t57 = (v4104 >> 0x20)
   t58 = (v4106 >> (zext<64>(extract<7:0>(v4097)) & 0x3f))
   t59 = (v4113 ^ v4091)
   t60 = (v4120 * v4071)
   t61 = (v4127 ^ v4051)
   t62 = (v4151 ^ v4149)
   t63 = (v4153 * v4149)
   t64 = (v4164 >> 0x3c)
   t65 = (v4173 >> 0x20)
   t66 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t67 = (v4189 ^ v4131)
   t68 = (v4191 | v4064)
   t69 = (v4182 ^ v4160)
   t70 = (v4205 * v4149)
   t71 = (v4212 ^ v4051)
   t72 = (v4223 ^ v4216)
   t73 = (v4225 | v4198)
   t74 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4274)
   t76 = (v4308 | v4315)
   t77 = (v4351 | v4275)
   t78 = (v4384 | v4333)
   t79 = (v4409 * v4391)
   t80 = (v4415 + v4411)
   t81 = (v4417 * v2055)
   t82 = (v5260 * v4555)
   t83 = (v5262 + v5266)
   t84 = (v5266 ^ v5287)
   t85 = (v5289 * v5287)
   t86 = (v5300 >> 0x3c)
   t87 = (v5309 >> 0x20)
   t88 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t89 = (v5318 ^ v5296)
   t90 = (v5325 * v5287)
   t91 = (v5332 ^ v3001)
   t92 = (v5343 + v5336)
   t93 = (v5345 * v3250)
   t94 = (v5419 - v5413)
   t95 = (v5429 + v5413)
   t96 = (v5406 - v5433)
   t97 = (v5449 + v5441)
   t98 = (v5543 - v5517)
   t99 = (v5536 - v5517)
  t100 = (v5559 - v5555)
  t101 = (v5575 + v5567)
  t102 = (v5585 * v4391)
  t103 = (v5591 + v5587)
  t104 = (v5593 * v5601)
  t105 = (v5601 ^ v5607)
  t106 = (v5609 * v5607)
  t107 = (v5620 >> 0x3c)
  t108 = (v5629 >> 0x20)
  t109 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
  t110 = (v5638 ^ v5616)
  t111 = (v5645 * v5607)
  t112 = (v5652 ^ v4051)
  t113 = (v5669 + v5517)
  t114 = (v5679 + v5656)
  t115 = (v5656 - v5517)
  t116 = (v5689 - v5555)
  t117 = (v5713 - v5671)
  t118 = (v5705 - v5723)
  t119 = (v5735 + v5727)
  t120 = (v5671 + v4440)
  t121 = (v5745 + v5723)
  t122 = (v5761 + v5753)
  t123 = (v5737 * v4275)
  t124 = (v5763 + v5771)
  t125 = concat(extract<63:8>(v5771), 0x1)
  t126 = concat(extract<63:8>(v5771), 0x0)
  t127 = (v5854 - v5856)
  t128 = (v5866 | v5796)
  t129 = (v5877 * v5858)
  t130 = (v5884 + v5856)
  t131 = (v5922 * v5924)
  t132 = (v5930 * v5924)
  t133 = (v5938 * v5936)
  t134 = (v5940 + v5926)
  t135 = (v5952 * v5924)
  t136 = (v5818 + v5954)
  t137 = (v5932 * v5920)
  t138 = (v5970 + v5958)
  t139 = (v5980 * v5936)
  t140 = (v5972 + v5966)
  t141 = (v5982 + v5966)
  t142 = (v5944 + v6011)
  t143 = (v5994 - v6011)
  t144 = (v6023 * v5868)
  t145 = (v6031 + v6015)
  t146 = (v5467 * v6060)
  t147 = (v6276 * v6278)
  t148 = (v6284 * v6278)
  t149 = (v6290 * v6292)
  t150 = (v6294 + v6280)
  t151 = (v6286 * v6274)
  t152 = (v6310 + v6306)
  t153 = (v6278 * v6292)
  t154 = (v6324 + v6306)
  t155 = (v6298 + v6320)
  t156 = (v6328 - v6320)
  t157 = (v6344 * v5868)
  t158 = (v6352 + v6336)
  t159 = (v5681 * v6146)
  t160 = (v6377 + v6385)
  t161 = (v6408 | v3559)
  t162 = (v6417 * v6410)
  t163 = (v6423 * v6410)
  t164 = (v6435 + v6431)
  t165 = (v6431 - v6445)
  t166 = (v6457 + v6449)
  t167 = (v6449 - v6467)
  t168 = (v6479 + v6471)
  t169 = (v6481 * v6146)
  t170 = (v6419 + v4490)
  t171 = (v6493 + v6445)
  t172 = (v6501 + v6467)
  t173 = (v6509 + v6489)
  t174 = (v6525 + v6517)
  t175 = (v6527 + v5775)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2792)
  t261 = extract<55:48>(v2792)
  t262 = extract<47:40>(v2792)
  t263 = extract<39:32>(v2792)
  t264 = extract<31:24>(v2792)
  t265 = extract<23:16>(v2792)
  t266 = extract<15:8>(v2792)
  t267 = extract<63:56>(v3001)
  t268 = extract<55:48>(v3001)
  t269 = extract<47:40>(v3001)
  t270 = extract<39:32>(v3001)
  t271 = extract<31:24>(v3001)
  t272 = extract<23:16>(v3001)
  t273 = extract<15:8>(v3001)
  t274 = (v3228 - v3235)
  t275 = (extract<31:0>(v3247) & extract<31:0>(v3175))
  t276 = extract<63:56>(v3250)
  t277 = extract<55:48>(v3250)
  t278 = extract<47:40>(v3250)
  t279 = extract<39:32>(v3250)
  t280 = extract<31:24>(v3249)
  t281 = extract<23:16>(v3249)
  t282 = extract<15:8>(v3249)
  t283 = extract<63:56>(v3953)
  t284 = extract<55:48>(v3953)
  t285 = extract<47:40>(v3953)
  t286 = extract<39:32>(v3953)
  t287 = extract<31:24>(v3953)
  t288 = extract<23:16>(v3953)
  t289 = extract<15:8>(v3953)
  t290 = extract<63:56>(v4051)
  t291 = extract<55:48>(v4051)
  t292 = extract<47:40>(v4051)
  t293 = extract<39:32>(v4051)
  t294 = extract<31:24>(v4051)
  t295 = extract<23:16>(v4051)
  t296 = extract<15:8>(v4051)
  t297 = (extract<31:0>(v4272) & 0x1)
  t298 = extract<63:56>(v4275)
  t299 = extract<55:48>(v4275)
  t300 = extract<47:40>(v4275)
  t301 = extract<39:32>(v4275)
  t302 = extract<31:24>(v4274)
  t303 = extract<23:16>(v4274)
  t304 = extract<15:8>(v4274)
  t305 = extract<63:56>(v4315)
  t306 = extract<55:48>(v4315)
  t307 = extract<47:40>(v4315)
  t308 = extract<39:32>(v4315)
  t309 = extract<63:56>(v4333)
  t310 = extract<55:48>(v4333)
  t311 = extract<47:40>(v4333)
  t312 = extract<39:32>(v4333)
  t313 = extract<31:24>(v4333)
  t314 = extract<23:16>(v4333)
  t315 = extract<15:8>(v4333)
  t316 = extract<63:56>(v4364)
  t317 = extract<55:48>(v4364)
  t318 = extract<47:40>(v4364)
  t319 = extract<39:32>(v4364)
  t320 = extract<31:24>(v4364)
  t321 = extract<23:16>(v4364)
  t322 = extract<15:8>(v4364)
  t323 = extract<63:56>(v4391)
  t324 = extract<55:48>(v4391)
  t325 = extract<47:40>(v4391)
  t326 = extract<39:32>(v4391)
  t327 = extract<31:24>(v4391)
  t328 = extract<23:16>(v4391)
  t329 = extract<15:8>(v4391)
  t330 = extract<63:56>(v4425)
  t331 = extract<55:48>(v4425)
  t332 = extract<47:40>(v4425)
  t333 = extract<39:32>(v4425)
  t334 = extract<31:24>(v4425)
  t335 = extract<23:16>(v4425)
  t336 = extract<15:8>(v4425)
  t337 = extract<63:56>(v4453)
  t338 = extract<55:48>(v4453)
  t339 = extract<47:40>(v4453)
  t340 = extract<39:32>(v4453)
  t341 = extract<31:24>(v4453)
  t342 = extract<23:16>(v4453)
  t343 = extract<15:8>(v4453)
  t344 = extract<63:56>(v4477)
  t345 = extract<55:48>(v4477)
  t346 = extract<47:40>(v4477)
  t347 = extract<39:32>(v4477)
  t348 = extract<31:24>(v4477)
  t349 = extract<23:16>(v4477)
  t350 = extract<15:8>(v4477)
  t351 = extract<63:56>(v4542)
  t352 = extract<55:48>(v4542)
  t353 = extract<47:40>(v4542)
  t354 = extract<39:32>(v4542)
  t355 = extract<31:24>(v4542)
  t356 = extract<23:16>(v4542)
  t357 = extract<15:8>(v4542)
  t358 = extract<63:56>(v4555)
  t359 = extract<55:48>(v4555)
  t360 = extract<47:40>(v4555)
  t361 = extract<39:32>(v4555)
  t362 = extract<31:24>(v4555)
  t363 = extract<23:16>(v4555)
  t364 = extract<15:8>(v4555)
  t365 = extract<63:56>(v5268)
  t366 = extract<55:48>(v5268)
  t367 = extract<47:40>(v5268)
  t368 = extract<39:32>(v5268)
  t369 = extract<31:24>(v5268)
  t370 = extract<23:16>(v5268)
  t371 = extract<15:8>(v5268)
  t372 = extract<63:56>(v5775)
  t373 = extract<55:48>(v5775)
  t374 = extract<47:40>(v5775)
  t375 = extract<39:32>(v5775)
  t376 = extract<31:24>(v5775)
  t377 = extract<23:16>(v5775)
  t378 = extract<15:8>(v5775)
  t379 = extract<63:56>(v5888)
  t380 = extract<55:48>(v5888)
  t381 = extract<47:40>(v5888)
  t382 = extract<39:32>(v5888)
  t383 = extract<31:24>(v5888)
  t384 = extract<23:16>(v5888)
  t385 = extract<15:8>(v5888)
  t386 = extract<63:56>(v6035)
  t387 = extract<55:48>(v6035)
  t388 = extract<47:40>(v6035)
  t389 = extract<39:32>(v6035)
  t390 = extract<31:24>(v6035)
  t391 = extract<23:16>(v6035)
  t392 = extract<15:8>(v6035)
  t393 = extract<63:56>(v6066)
  t394 = extract<55:48>(v6066)
  t395 = extract<47:40>(v6066)
  t396 = extract<39:32>(v6066)
  t397 = extract<31:24>(v6066)
  t398 = extract<23:16>(v6066)
  t399 = extract<15:8>(v6066)
  t400 = extract<63:56>(v5603)
  t401 = extract<55:48>(v5603)
  t402 = extract<47:40>(v5603)
  t403 = extract<39:32>(v5603)
  t404 = extract<31:24>(v5603)
  t405 = extract<23:16>(v5603)
  t406 = extract<15:8>(v5603)
  t407 = extract<63:56>(v6171)
  t408 = extract<55:48>(v6171)
  t409 = extract<47:40>(v6171)
  t410 = extract<39:32>(v6171)
  t411 = extract<31:24>(v6171)
  t412 = extract<23:16>(v6171)
  t413 = extract<15:8>(v6171)
  t414 = extract<63:56>(v6356)
  t415 = extract<55:48>(v6356)
  t416 = extract<47:40>(v6356)
  t417 = extract<39:32>(v6356)
  t418 = extract<31:24>(v6356)
  t419 = extract<23:16>(v6356)
  t420 = extract<15:8>(v6356)
  t421 = extract<63:56>(v6389)
  t422 = extract<55:48>(v6389)
  t423 = extract<47:40>(v6389)
  t424 = extract<39:32>(v6389)
  t425 = extract<31:24>(v6389)
  t426 = extract<23:16>(v6389)
  t427 = extract<15:8>(v6389)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414cd9e7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412b0035: mov rbp, rsp
    rbp = v2770;

    // 0x1412b003f: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1412b0047: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1412b004f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1412b00a6: imul rcx, rsi
    rcx = v2871;

    // 0x1412b00aa: mov r15, rsi
    r15 = v2838;

    // 0x1412b00e6: mov rdx, r8
    rdx = v2792;

    // 0x1412b00e9: xor rdx, rax
    rdx = t1;

    // 0x1412b00ec: imul rdx, rax
    rdx = t2;

    // 0x1412b00f0: mov rcx, rdx
    rcx = v2961;

    // 0x1412b00f3: shr rcx, 0x3c
    rcx = t3;

    // 0x1412b00f7: mov rdi, rdx
    rdi = v2961;

    // 0x1412b00fa: shr rdi, 0x20
    rdi = t4;

    // 0x1412b00fe: shr rdi, cl
    rdi = t5;

    // 0x1412b0101: xor rdi, rdx
    rdi = t6;

    // 0x1412b0104: imul rdi, rax
    rdi = t7;

    // 0x1412b0108: mov r9, rdi
    r9 = v2997;

    // 0x1412b0115: mov rdx, r8
    rdx = v2792;

    // 0x1412b0118: xor rdx, rax
    rdx = t8;

    // 0x1412b011b: imul rdx, rax
    rdx = t9;

    // 0x1412b011f: mov rcx, rdx
    rcx = v3014;

    // 0x1412b0122: shr rcx, 0x3c
    rcx = t10;

    // 0x1412b0126: mov rdi, rdx
    rdi = v3014;

    // 0x1412b0129: shr rdi, 0x20
    rdi = t11;

    // 0x1412b012d: shr rdi, cl
    rdi = t12;

    // 0x1412b0130: xor rdi, rdx
    rdi = t13;

    // 0x1412b0133: imul rdi, rax
    rdi = t14;

    // 0x1412b0137: xor rdi, r9
    rdi = t15;

    // 0x1412b0144: xor rdx, rdi
    rdx = t16;

    // 0x1412b0151: mov rdi, r8
    rdi = v2792;

    // 0x1412b0154: mov rbx, r8
    rbx = v2792;

    // 0x1412b015b: xor rdi, rax
    rdi = t17;

    // 0x1412b015e: imul rdi, rax
    rdi = t18;

    // 0x1412b0162: mov rcx, rdi
    rcx = v3094;

    // 0x1412b0165: shr rcx, 0x3c
    rcx = t19;

    // 0x1412b0169: mov r8, rdi
    r8 = v3094;

    // 0x1412b016c: shr r8, 0x20
    r8 = t20;

    // 0x1412b0170: shr r8, cl
    r8 = t21;

    // 0x1412b0173: xor r8, rdi
    r8 = t22;

    // 0x1412b0176: imul r8, rax
    r8 = t23;

    // 0x1412b017a: xor r8, r9
    r8 = t24;

    // 0x1412b018e: xor rcx, r8
    rcx = t25;

    // 0x1412b0193: or rcx, rdx
    rcx = t26;

    // 0x1412b0196: sete al
    rax = t27;

    // 0x1412b01a3: mov rdi, rbx
    rdi = v3074;

    // 0x1412b01a6: xor rdi, rdx
    rdi = t28;

    // 0x1412b01a9: imul rdi, rdx
    rdi = t29;

    // 0x1412b01ad: mov rcx, rdi
    rcx = v3188;

    // 0x1412b01b0: shr rcx, 0x3c
    rcx = t30;

    // 0x1412b01b4: mov r8, rdi
    r8 = v3188;

    // 0x1412b01b7: shr r8, 0x20
    r8 = t31;

    // 0x1412b01bb: shr r8, cl
    r8 = t32;

    // 0x1412b01be: xor r8, rdi
    r8 = t33;

    // 0x1412b01c1: imul r8, rdx
    r8 = t34;

    // 0x1412b01c5: xor r8, r9
    r8 = t35;

    // 0x1412b01da: sete cl
    rcx = t36;

    // 0x1412b01dd: and ecx, eax
    rcx = t37;

    // 0x1412b01f2: mov rdx, rcx
    rdx = v3268;

    // 0x1412b01f5: mov r9, rcx
    r9 = v3268;

    // 0x1412b01ff: mov rcx, rdx
    rcx = v3283;

    // 0x1412b0206: mov rdi, rdx
    rdi = v3283;

    // 0x1412b0213: mov r10, rdi
    r10 = v3312;

    // 0x1412b0220: mov r8, r9
    r8 = v3274;

    // 0x1412b022a: mov rcx, r8
    rcx = v3332;

    // 0x1412b0231: mov rdx, r8
    rdx = v3332;

    // 0x1412b0253: mov rdi, r9
    rdi = v3274;

    // 0x1412b025d: mov rcx, rdi
    rcx = v3394;

    // 0x1412b0264: mov r8, rdi
    r8 = v3394;

    // 0x1412b02a6: mov rdi, r9
    rdi = v3274;

    // 0x1412b02a9: mov rbx, r9
    rbx = v3274;

    // 0x1412b02b3: mov rcx, rdi
    rcx = v3490;

    // 0x1412b02ba: mov r8, rdi
    r8 = v3490;

    // 0x1412b02c1: shr r8, cl
    r8 = v3505;

    // 0x1412b02f1: mov r9, rdx
    r9 = v3591;

    // 0x1412b0302: mov rdi, rbx
    rdi = v3481;

    // 0x1412b030c: mov rcx, rdi
    rcx = v3610;

    // 0x1412b0313: mov rax, rdi
    rax = v3610;

    // 0x1412b032a: mov r8, rbx
    r8 = v3481;

    // 0x1412b0334: mov rcx, r8
    rcx = v3657;

    // 0x1412b033b: mov r10, r8
    r10 = v3657;

    // 0x1412b035d: mov rdi, rbx
    rdi = v3481;

    // 0x1412b036e: mov rcx, rdi
    rcx = v3730;

    // 0x1412b0375: mov r8, rdi
    r8 = v3730;

    // 0x1412b03b7: mov rdi, rbx
    rdi = v3481;

    // 0x1412b03c1: mov rcx, rdi
    rcx = v3824;

    // 0x1412b03c8: mov r8, rdi
    r8 = v3824;

    // 0x1412b03cf: shr r8, cl
    r8 = v3839;

    // 0x1412b03ec: mov r15, r9
    r15 = v3880;

    // 0x1412b040c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1412b041b: mov r8, rcx
    r8 = v3947;

    // 0x1412b041e: mov r9, rcx
    r9 = v3947;

    // 0x1412b0421: xor r8, rdx
    r8 = t38;

    // 0x1412b0424: imul r8, rdx
    r8 = t39;

    // 0x1412b0428: mov rcx, r8
    rcx = v3962;

    // 0x1412b042b: shr rcx, 0x3c
    rcx = t40;

    // 0x1412b042f: mov rdi, r8
    rdi = v3962;

    // 0x1412b0432: shr rdi, 0x20
    rdi = t41;

    // 0x1412b0436: shr rdi, cl
    rdi = t42;

    // 0x1412b0439: xor rdi, r8
    rdi = t43;

    // 0x1412b043c: imul rdi, rdx
    rdi = t44;

    // 0x1412b044a: mov r8, r9
    r8 = v3953;

    // 0x1412b044d: mov rbx, r9
    rbx = v3953;

    // 0x1412b0450: xor r8, rdx
    r8 = t45;

    // 0x1412b0453: imul r8, rdx
    r8 = t46;

    // 0x1412b0457: mov rcx, r8
    rcx = v4015;

    // 0x1412b045a: shr rcx, 0x3c
    rcx = t47;

    // 0x1412b045e: mov rax, r8
    rax = v4015;

    // 0x1412b0461: shr rax, 0x20
    rax = t48;

    // 0x1412b0465: shr rax, cl
    rax = t49;

    // 0x1412b0468: xor rax, r8
    rax = t50;

    // 0x1412b046b: imul rax, rdx
    rax = t51;

    // 0x1412b046f: xor rdi, rax
    rdi = t52;

    // 0x1412b047c: xor rdx, rdi
    rdx = t53;

    // 0x1412b0490: xor r9, r8
    r9 = t54;

    // 0x1412b0493: imul r9, r8
    r9 = t55;

    // 0x1412b0497: mov rcx, r9
    rcx = v4091;

    // 0x1412b049a: shr rcx, 0x3c
    rcx = t56;

    // 0x1412b049e: mov rdi, r9
    rdi = v4091;

    // 0x1412b04a1: shr rdi, 0x20
    rdi = t57;

    // 0x1412b04a5: shr rdi, cl
    rdi = t58;

    // 0x1412b04a8: xor rdi, r9
    rdi = t59;

    // 0x1412b04ab: imul rdi, r8
    rdi = t60;

    // 0x1412b04af: xor rdi, rax
    rdi = t61;

    // 0x1412b04c3: mov r9, rbx
    r9 = v4006;

    // 0x1412b04c6: xor r9, r8
    r9 = t62;

    // 0x1412b04c9: imul r9, r8
    r9 = t63;

    // 0x1412b04cd: mov rcx, r9
    rcx = v4160;

    // 0x1412b04d0: shr rcx, 0x3c
    rcx = t64;

    // 0x1412b04d4: mov rbx, r9
    rbx = v4160;

    // 0x1412b04d7: shr rbx, 0x20
    rbx = t65;

    // 0x1412b04db: shr rbx, cl
    rbx = t66;

    // 0x1412b04e8: xor rcx, rdi
    rcx = t67;

    // 0x1412b04eb: or rcx, rdx
    rcx = t68;

    // 0x1412b04ee: xor rbx, r9
    rbx = t69;

    // 0x1412b04f1: imul rbx, r8
    rbx = t70;

    // 0x1412b04f5: xor rbx, rax
    rbx = t71;

    // 0x1412b0502: xor rdx, rbx
    rdx = t72;

    // 0x1412b0505: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3934;

    // 0x1412b050f: mov r9, qword ptr [rbp - 0x30]
    r9 = v2918;

    // 0x1412b0519: or rdx, rcx
    rdx = t73;

    // 0x1412b0521: sete cl
    rcx = t74;

    // 0x1412b0524: and ecx, r9d
    rcx = t75;

    // 0x1412b0533: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3559;

    // 0x1412b053a: or r15, qword ptr [rbp - 0x20]
    r15 = v3250;

    // 0x1412b0545: or rdx, r15
    rdx = t76;

    // 0x1412b0553: or rax, rcx
    rax = t77;

    // 0x1412b055d: mov rcx, rax
    rcx = v4364;

    // 0x1412b0560: or rcx, rdi
    rcx = v4382;

    // 0x1412b0563: or rcx, rdx
    rcx = t78;

    // 0x1412b0574: imul rax, rcx
    rax = t79;

    // 0x1412b0582: add rcx, rax
    rcx = t80;

    // 0x1412b0585: imul rcx, qword ptr [r12 + 0x100]
    rcx = t81;

    // 0x1412b0595: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412b05a0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412b05b3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412b05bf: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1412b05ce: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1412b05f8: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1412b0607: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412b0635: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2842;

    // 0x1412b0639: mov rcx, rsi
    rcx = v4592;

    // 0x1412b064c: mov r12, qword ptr [rbp - 0x28]
    r12 = v2883;

    // 0x1412b0650: imul rdx, r12
    rdx = v4606;

    // 0x1412b067c: mov r10, r14
    r10 = v2796;

    // 0x1412b067f: mov rcx, rsi
    rcx = v4592;

    // 0x1412b0692: imul rdx, r12
    rdx = v4674;

    // 0x1412b06be: mov rdx, rsi
    rdx = v4592;

    // 0x1412b06d1: imul rcx, r12
    rcx = v4738;

    // 0x1412b06fb: imul rdi, r9
    rdi = v4777;

    // 0x1412b0742: imul rcx, r12
    rcx = v4868;

    // 0x1412b0779: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2948;

    // 0x1412b0780: imul rcx, rdi
    rcx = v4915;

    // 0x1412b07c1: imul rsi, rdi
    rsi = v5000;

    // 0x1412b07c5: imul rax, r9
    rax = v4964;

    // 0x1412b07d2: mov rcx, rdi
    rcx = v5016;

    // 0x1412b07d5: or rcx, r8
    rcx = v5018;

    // 0x1412b07d8: add r8, rdi
    r8 = v5018;

    // 0x1412b07de: lea r11, [rdi + rcx]
    r11 = v5037;

    // 0x1412b0808: or rcx, rdi
    rcx = v5074;

    // 0x1412b0811: mov rsi, rcx
    rsi = v5104;

    // 0x1412b0824: imul rdi, r9
    rdi = v5139;

    // 0x1412b084a: mov rax, qword ptr [rbp - 0x48]
    rax = v4503;

    // 0x1412b084e: add rax, rsi
    rax = v5182;

    // 0x1412b0855: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4333;

    // 0x1412b0859: or rdx, qword ptr [rbp - 0x18]
    rdx = v5207;

    // 0x1412b0865: sub rsi, rdx
    rsi = v5182;

    // 0x1412b0868: add rsi, rcx
    rsi = v5104;

    // 0x1412b087d: imul rcx, qword ptr [rbp - 0x88]
    rcx = t82;

    // 0x1412b0885: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x1412b0889: add rcx, rax
    rcx = t83;

    // 0x1412b089a: xor rax, rdx
    rax = t84;

    // 0x1412b089d: imul rax, rdx
    rax = t85;

    // 0x1412b08a1: mov rcx, rax
    rcx = v5296;

    // 0x1412b08a4: shr rcx, 0x3c
    rcx = t86;

    // 0x1412b08a8: mov rsi, rax
    rsi = v5296;

    // 0x1412b08ab: shr rsi, 0x20
    rsi = t87;

    // 0x1412b08af: shr rsi, cl
    rsi = t88;

    // 0x1412b08b2: xor rsi, rax
    rsi = t89;

    // 0x1412b08b5: imul rsi, rdx
    rsi = t90;

    // 0x1412b08b9: xor rsi, qword ptr [rbp - 0x130]
    rsi = t91;

    // 0x1412b08ca: add rax, rsi
    rax = t92;

    // 0x1412b08d7: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3481;

    // 0x1412b08de: mov rsi, rbx
    rsi = v5355;

    // 0x1412b08e8: mov rcx, rsi
    rcx = v5366;

    // 0x1412b08ef: mov rdi, rsi
    rdi = v5366;

    // 0x1412b0907: imul rax, qword ptr [rbp - 0x20]
    rax = t93;

    // 0x1412b0916: mov rsi, r15
    rsi = v5417;

    // 0x1412b0919: sub rsi, rax
    rsi = t94;

    // 0x1412b091c: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5421;

    // 0x1412b0921: add rsi, rax
    rsi = t95;

    // 0x1412b0924: sub rdi, rsi
    rdi = t96;

    // 0x1412b0931: add r8, rdi
    r8 = t97;

    // 0x1412b0943: mov rax, rbx
    rax = v5355;

    // 0x1412b0946: add r13, rbx
    r13 = v5355;

    // 0x1412b095f: mov rcx, rax
    rcx = v5488;

    // 0x1412b0966: mov r14, rax
    r14 = v5488;

    // 0x1412b0970: add r8, rsi
    r8 = v5433;

    // 0x1412b098b: sub rsi, r8
    rsi = t98;

    // 0x1412b098e: mov r12, qword ptr [rbp - 0x58]
    r12 = v4293;

    // 0x1412b0992: imul rsi, r12
    rsi = v5545;

    // 0x1412b0996: sub r14, r8
    r14 = t99;

    // 0x1412b0999: sub r14, rsi
    r14 = t100;

    // 0x1412b09a6: add rdi, r14
    rdi = t101;

    // 0x1412b09b3: imul rax, qword ptr [rbp - 0x68]
    rax = t102;

    // 0x1412b09c2: add r14, rax
    r14 = t103;

    // 0x1412b09c5: mov rax, qword ptr [rbp - 0xc8]
    rax = v3953;

    // 0x1412b09cc: imul r14, rax
    r14 = t104;

    // 0x1412b09da: xor rax, r9
    rax = t105;

    // 0x1412b09dd: imul rax, r9
    rax = t106;

    // 0x1412b09e1: mov rcx, rax
    rcx = v5616;

    // 0x1412b09e4: shr rcx, 0x3c
    rcx = t107;

    // 0x1412b09e8: mov rdx, rax
    rdx = v5616;

    // 0x1412b09eb: shr rdx, 0x20
    rdx = t108;

    // 0x1412b09ef: shr rdx, cl
    rdx = t109;

    // 0x1412b09f2: xor rdx, rax
    rdx = t110;

    // 0x1412b09f5: imul rdx, r9
    rdx = t111;

    // 0x1412b09f9: xor rdx, qword ptr [rbp - 0xb8]
    rdx = t112;

    // 0x1412b0a00: mov r9, qword ptr [rbp - 0x18]
    r9 = v4234;

    // 0x1412b0a08: lea rcx, [rsi + rdi]
    rcx = v5555;

    // 0x1412b0a0c: add rcx, r8
    rcx = t113;

    // 0x1412b0a19: add rbx, rdx
    rbx = t114;

    // 0x1412b0a1c: sub rdx, r8
    rdx = t115;

    // 0x1412b0a1f: sub rdx, rsi
    rdx = t116;

    // 0x1412b0a22: sub rdx, rdi
    rdx = v5697;

    // 0x1412b0a2f: sub rax, rcx
    rax = t117;

    // 0x1412b0a32: imul rax, qword ptr [rbp - 0x78]
    rax = v5715;

    // 0x1412b0a37: sub rdx, rax
    rdx = t118;

    // 0x1412b0a44: add rsi, rdx
    rsi = t119;

    // 0x1412b0a47: add rcx, qword ptr [rbp - 0x90]
    rcx = t120;

    // 0x1412b0a4e: add rcx, rax
    rcx = t121;

    // 0x1412b0a5b: add r10, rcx
    r10 = t122;

    // 0x1412b0a5e: imul rsi, qword ptr [rbp - 0x80]
    rsi = t123;

    // 0x1412b0a63: add r10, rsi
    r10 = t124;

    // 0x1412b0a6a: mov rdi, r12
    rdi = v5553;

    // 0x1412b0a6d: or rdi, r9
    rdi = v5794;

    // 0x1412b0a7e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4660;

    // 0x1412b0a91: mov sil, byte ptr [rbp - 1]
    rsi = t125;

    // 0x1412b0a95: or sil, al
    rsi = t125;

    // 0x1412b0a98: and sil, dl
    rsi = t126;

    // 0x1412b0a9b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4453;

    // 0x1412b0aa2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4542;

    // 0x1412b0aa9: sub r8, r9
    r8 = t127;

    // 0x1412b0aac: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4364;

    // 0x1412b0ab3: or r11, rdi
    r11 = t128;

    // 0x1412b0aba: or rdx, r11
    rdx = v5868;

    // 0x1412b0abd: imul rdx, r8
    rdx = t129;

    // 0x1412b0ac1: add rdx, r9
    rdx = t130;

    // 0x1412b0ac4: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1412b0ae2: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4477;

    // 0x1412b0ae9: imul rsi, r8
    rsi = t131;

    // 0x1412b0aed: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3250;

    // 0x1412b0af1: imul rdi, r8
    rdi = t132;

    // 0x1412b0aff: mov rax, rdi
    rax = v5932;

    // 0x1412b0b02: imul rax, r9
    rax = t133;

    // 0x1412b0b06: add rax, rsi
    rax = t134;

    // 0x1412b0b0d: imul rsi, r8
    rsi = t135;

    // 0x1412b0b11: add rcx, rsi
    rcx = t136;

    // 0x1412b0b14: imul rdi, rdx
    rdi = t137;

    // 0x1412b0b22: add rdx, rcx
    rdx = t138;

    // 0x1412b0b25: mov rsi, r8
    rsi = v5924;

    // 0x1412b0b28: imul rsi, r9
    rsi = t139;

    // 0x1412b0b2c: add rdx, rdi
    rdx = t140;

    // 0x1412b0b2f: add rsi, rdi
    rsi = t141;

    // 0x1412b0b32: mov r8, qword ptr [rbp - 0x70]
    r8 = v3880;

    // 0x1412b0b36: or r8, qword ptr [rbp - 0x10]
    r8 = v3559;

    // 0x1412b0b3a: imul rdx, r8
    rdx = v5986;

    // 0x1412b0b3e: add rax, rdx
    rax = t142;

    // 0x1412b0b41: sub rsi, rdx
    rsi = t143;

    // 0x1412b0b44: imul rsi, r11
    rsi = t144;

    // 0x1412b0b48: add rsi, rax
    rsi = t145;

    // 0x1412b0b5f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4391;

    // 0x1412b0b63: imul r13, rdx
    r13 = t146;

    // 0x1412b0b67: add r13, rax
    r13 = v6062;

    // 0x1412b0b86: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5216;

    // 0x1412b0b8a: add rax, rdi
    rax = v6102;

    // 0x1412b0b8d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5188;

    // 0x1412b0b91: sub rsi, rdi
    rsi = v6112;

    // 0x1412b0b94: mov r14, qword ptr [rbp - 0x78]
    r14 = v4351;

    // 0x1412b0b98: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5239;

    // 0x1412b0ba0: add rax, rdi
    rax = v6126;

    // 0x1412b0ba3: sub rsi, rdi
    rsi = v6114;

    // 0x1412b0ba6: mov r10, qword ptr [rbp - 0x80]
    r10 = v4275;

    // 0x1412b0bae: add rsi, rax
    rsi = v6130;

    // 0x1412b0bb9: mov rax, qword ptr [rbp - 0x108]
    rax = v4425;

    // 0x1412b0bd2: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4638;

    // 0x1412b0beb: add rcx, qword ptr [rbp - 0x100]
    rcx = v4516;

    // 0x1412b0bf6: add rcx, rax
    rcx = v6188;

    // 0x1412b0c0b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4815;

    // 0x1412b0c21: add rcx, qword ptr [rbp - 0x110]
    rcx = v4529;

    // 0x1412b0c2c: add rcx, rax
    rcx = v6233;

    // 0x1412b0c45: mov rax, qword ptr [rbp - 0x88]
    rax = v4555;

    // 0x1412b0c4c: imul rcx, rax
    rcx = t147;

    // 0x1412b0c50: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3250;

    // 0x1412b0c54: imul rsi, rax
    rsi = t148;

    // 0x1412b0c58: mov rdx, rsi
    rdx = v6286;

    // 0x1412b0c65: imul rdx, r9
    rdx = t149;

    // 0x1412b0c69: add rdx, rcx
    rdx = t150;

    // 0x1412b0c6c: imul rsi, rdi
    rsi = t151;

    // 0x1412b0c70: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5268;

    // 0x1412b0c74: add rcx, rsi
    rcx = t152;

    // 0x1412b0c77: imul rcx, r8
    rcx = v6312;

    // 0x1412b0c7b: imul rax, r9
    rax = t153;

    // 0x1412b0c7f: add rax, rsi
    rax = t154;

    // 0x1412b0c82: add rdx, rcx
    rdx = t155;

    // 0x1412b0c85: sub rax, rcx
    rax = t156;

    // 0x1412b0c88: imul rax, r11
    rax = t157;

    // 0x1412b0c8c: add rax, rdx
    rax = t158;

    // 0x1412b0ca8: imul rbx, r10
    rbx = t159;

    // 0x1412b0cac: add rax, rbx
    rax = t160;

    // 0x1412b0cb7: mov rax, qword ptr [rbp - 0x120]
    rax = v4315;

    // 0x1412b0cbe: or rax, qword ptr [rbp - 0x10]
    rax = t161;

    // 0x1412b0ccc: imul rcx, rax
    rcx = t162;

    // 0x1412b0cd7: imul r15, rax
    r15 = t163;

    // 0x1412b0ce5: add rax, r15
    rax = t164;

    // 0x1412b0ce8: imul rax, qword ptr [rbp - 0x58]
    rax = v6437;

    // 0x1412b0ced: sub r15, rax
    r15 = t165;

    // 0x1412b0cfa: add rdx, r15
    rdx = t166;

    // 0x1412b0cfd: imul rdx, r14
    rdx = v6459;

    // 0x1412b0d01: sub r15, rdx
    r15 = t167;

    // 0x1412b0d0e: add rsi, r15
    rsi = t168;

    // 0x1412b0d11: imul rsi, r10
    rsi = t169;

    // 0x1412b0d15: add rcx, qword ptr [rbp - 0xb0]
    rcx = t170;

    // 0x1412b0d1c: add rcx, rax
    rcx = t171;

    // 0x1412b0d1f: add rcx, rdx
    rcx = t172;

    // 0x1412b0d22: add rcx, rsi
    rcx = t173;

    // 0x1412b0d2f: add rax, rcx
    rax = t174;

    // 0x1412b0d32: add rax, qword ptr [rbp - 0x40]
    rax = t175;

    // 0x1412b0d3d: pop rbp
    rbp = v2057;

    // 0x14045824d: mov rsp, r12
    rsp = v5896;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5888;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6035;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6066;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5603;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6152;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6171;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6210;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6255;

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
    rdx = v6356;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045825d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x14041cc95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414cd9f8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414cda09: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412b0034: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412b006e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4f888ef2a6bde1a9;

    // 0x1412b0071: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1412b0081: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4f888ef2a6bde1aa;

    // 0x1412b0092: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x1412b00bf: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbd3acbdd9c5622a;

    // 0x1412b00c5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2918;

    // 0x1412b00d5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x231bd71bc98f9c60;

    // 0x1412b0157: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t260;
    *(uint8_t*)0x7fff001fedf6 = t261;
    *(uint8_t*)0x7fff001fedf5 = t262;
    *(uint8_t*)0x7fff001fedf4 = t263;
    *(uint8_t*)0x7fff001fedf3 = t264;
    *(uint8_t*)0x7fff001fedf2 = t265;
    *(uint8_t*)0x7fff001fedf1 = t266;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x1412b017d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t267;
    *(uint8_t*)0x7fff001fed06 = t268;
    *(uint8_t*)0x7fff001fed05 = t269;
    *(uint8_t*)0x7fff001fed04 = t270;
    *(uint8_t*)0x7fff001fed03 = t271;
    *(uint8_t*)0x7fff001fed02 = t272;
    *(uint8_t*)0x7fff001fed01 = t273;
    *(uint64_t*)0x7fff001fed00 = v3001;

    // 0x1412b01d2: cmp r8, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x1412b01dd: and ecx, eax
    *(bytes<0>*)<sym> = t275;

    // 0x1412b01df: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t276;
    *(uint8_t*)0x7fff001fee16 = t277;
    *(uint8_t*)0x7fff001fee15 = t278;
    *(uint8_t*)0x7fff001fee14 = t279;
    *(uint8_t*)0x7fff001fee13 = t280;
    *(uint8_t*)0x7fff001fee12 = t281;
    *(uint8_t*)0x7fff001fee11 = t282;
    *(uint64_t*)0x7fff001fee10 = v3250;

    // 0x1412b0285: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x14;
    *(uint8_t*)0x7fff001fed0e = 0xee;
    *(uint8_t*)0x7fff001fed0d = 0xb0;
    *(uint8_t*)0x7fff001fed0c = 0x4e;
    *(uint8_t*)0x7fff001fed0b = 0x5e;
    *(uint8_t*)0x7fff001fed0a = 0x80;
    *(uint8_t*)0x7fff001fed09 = 0x13;
    *(uint64_t*)0x7fff001fed08 = v3361;

    // 0x1412b02de: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x1412b02e5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3559;

    // 0x1412b02f4: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1412b0360: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v3481;

    // 0x1412b0396: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x18;
    *(uint8_t*)0x7fff001fed1e = 0x81;
    *(uint8_t*)0x7fff001fed1d = 0x24;
    *(uint8_t*)0x7fff001fed1c = 0x38;
    *(uint8_t*)0x7fff001fed1b = 0xf;
    *(uint8_t*)0x7fff001fed1a = 0x49;
    *(uint8_t*)0x7fff001fed19 = 0x52;
    *(uint64_t*)0x7fff001fed18 = v3697;

    // 0x1412b03ef: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3880;

    // 0x1412b03f3: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2948;

    // 0x1412b0408: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3934;

    // 0x1412b0489: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t283;
    *(uint8_t*)0x7fff001fed6e = t284;
    *(uint8_t*)0x7fff001fed6d = t285;
    *(uint8_t*)0x7fff001fed6c = t286;
    *(uint8_t*)0x7fff001fed6b = t287;
    *(uint8_t*)0x7fff001fed6a = t288;
    *(uint8_t*)0x7fff001fed69 = t289;
    *(uint64_t*)0x7fff001fed68 = v3953;

    // 0x1412b04b2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t290;
    *(uint8_t*)0x7fff001fed7e = t291;
    *(uint8_t*)0x7fff001fed7d = t292;
    *(uint8_t*)0x7fff001fed7c = t293;
    *(uint8_t*)0x7fff001fed7b = t294;
    *(uint8_t*)0x7fff001fed7a = t295;
    *(uint8_t*)0x7fff001fed79 = t296;
    *(uint64_t*)0x7fff001fed78 = v4051;

    // 0x1412b050b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4234;

    // 0x1412b0524: and ecx, r9d
    *(bytes<0>*)<sym> = t297;

    // 0x1412b0527: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t298;
    *(uint8_t*)0x7fff001fedb6 = t299;
    *(uint8_t*)0x7fff001fedb5 = t300;
    *(uint8_t*)0x7fff001fedb4 = t301;
    *(uint8_t*)0x7fff001fedb3 = t302;
    *(uint8_t*)0x7fff001fedb2 = t303;
    *(uint8_t*)0x7fff001fedb1 = t304;
    *(uint64_t*)0x7fff001fedb0 = v4275;

    // 0x1412b052f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4293;

    // 0x1412b053e: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t305;
    *(uint8_t*)0x7fff001fed16 = t306;
    *(uint8_t*)0x7fff001fed15 = t307;
    *(uint8_t*)0x7fff001fed14 = t308;
    *(uint8_t*)0x7fff001fed13 = t280;
    *(uint8_t*)0x7fff001fed12 = t281;
    *(uint8_t*)0x7fff001fed11 = t282;
    *(uint64_t*)0x7fff001fed10 = v4315;

    // 0x1412b0548: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t309;
    *(uint8_t*)0x7fff001fede6 = t310;
    *(uint8_t*)0x7fff001fede5 = t311;
    *(uint8_t*)0x7fff001fede4 = t312;
    *(uint8_t*)0x7fff001fede3 = t313;
    *(uint8_t*)0x7fff001fede2 = t314;
    *(uint8_t*)0x7fff001fede1 = t315;
    *(uint64_t*)0x7fff001fede0 = v4333;

    // 0x1412b054f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4351;

    // 0x1412b0556: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t316;
    *(uint8_t*)0x7fff001fed4e = t317;
    *(uint8_t*)0x7fff001fed4d = t318;
    *(uint8_t*)0x7fff001fed4c = t319;
    *(uint8_t*)0x7fff001fed4b = t320;
    *(uint8_t*)0x7fff001fed4a = t321;
    *(uint8_t*)0x7fff001fed49 = t322;
    *(uint64_t*)0x7fff001fed48 = v4364;

    // 0x1412b0566: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t323;
    *(uint8_t*)0x7fff001fedce = t324;
    *(uint8_t*)0x7fff001fedcd = t325;
    *(uint8_t*)0x7fff001fedcc = t326;
    *(uint8_t*)0x7fff001fedcb = t327;
    *(uint8_t*)0x7fff001fedca = t328;
    *(uint8_t*)0x7fff001fedc9 = t329;
    *(uint64_t*)0x7fff001fedc8 = v4391;

    // 0x1412b058e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t330;
    *(uint8_t*)0x7fff001fed2e = t331;
    *(uint8_t*)0x7fff001fed2d = t332;
    *(uint8_t*)0x7fff001fed2c = t333;
    *(uint8_t*)0x7fff001fed2b = t334;
    *(uint8_t*)0x7fff001fed2a = t335;
    *(uint8_t*)0x7fff001fed29 = t336;
    *(uint64_t*)0x7fff001fed28 = v4425;

    // 0x1412b0599: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x5b;
    *(uint8_t*)0x7fff001feda6 = 0x29;
    *(uint8_t*)0x7fff001feda5 = 0xef;
    *(uint8_t*)0x7fff001feda4 = 0x49;
    *(uint8_t*)0x7fff001feda3 = 0x54;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x83;
    *(uint64_t*)0x7fff001feda0 = v4440;

    // 0x1412b05a5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t337;
    *(uint8_t*)0x7fff001fed5e = t338;
    *(uint8_t*)0x7fff001fed5d = t339;
    *(uint8_t*)0x7fff001fed5c = t340;
    *(uint8_t*)0x7fff001fed5b = t341;
    *(uint8_t*)0x7fff001fed5a = t342;
    *(uint8_t*)0x7fff001fed59 = t343;
    *(uint64_t*)0x7fff001fed58 = v4453;

    // 0x1412b05ac: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1412b05b8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t344;
    *(uint8_t*)0x7fff001fed56 = t345;
    *(uint8_t*)0x7fff001fed55 = t346;
    *(uint8_t*)0x7fff001fed54 = t347;
    *(uint8_t*)0x7fff001fed53 = t348;
    *(uint8_t*)0x7fff001fed52 = t349;
    *(uint8_t*)0x7fff001fed51 = t350;
    *(uint64_t*)0x7fff001fed50 = v4477;

    // 0x1412b05c7: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v4490;

    // 0x1412b05d6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4503;

    // 0x1412b05e2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4516;

    // 0x1412b05f1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4529;

    // 0x1412b0600: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t351;
    *(uint8_t*)0x7fff001fed76 = t352;
    *(uint8_t*)0x7fff001fed75 = t353;
    *(uint8_t*)0x7fff001fed74 = t354;
    *(uint8_t*)0x7fff001fed73 = t355;
    *(uint8_t*)0x7fff001fed72 = t356;
    *(uint8_t*)0x7fff001fed71 = t357;
    *(uint64_t*)0x7fff001fed70 = v4542;

    // 0x1412b060f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t358;
    *(uint8_t*)0x7fff001fedae = t359;
    *(uint8_t*)0x7fff001fedad = t360;
    *(uint8_t*)0x7fff001fedac = t361;
    *(uint8_t*)0x7fff001fedab = t362;
    *(uint8_t*)0x7fff001fedaa = t363;
    *(uint8_t*)0x7fff001feda9 = t364;
    *(uint64_t*)0x7fff001feda8 = v4555;

    // 0x1412b0624: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4570;

    // 0x1412b0668: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4638;

    // 0x1412b06aa: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4704;

    // 0x1412b0710: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4815;

    // 0x1412b0728: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xac;
    *(uint8_t*)0x7fff001fed8e = 0x5;
    *(uint8_t*)0x7fff001fed8d = 0x30;
    *(uint8_t*)0x7fff001fed8c = 0x9e;
    *(uint8_t*)0x7fff001fed8b = 0xb7;
    *(uint8_t*)0x7fff001fed8a = 0x1;
    *(uint8_t*)0x7fff001fed89 = 0xcf;
    *(uint64_t*)0x7fff001fed88 = v4660;

    // 0x1412b07eb: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xfffffffffffff001;

    // 0x1412b07fe: cmp r8, rdi
    *(bytes<0>*)<sym> = v5029;

    // 0x1412b0838: mov qword ptr [rax + r14], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5161;

    // 0x1412b0851: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5188;

    // 0x1412b0861: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5216;

    // 0x1412b086b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5239;

    // 0x1412b088c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t365;
    *(uint8_t*)0x7fff001fee0e = t366;
    *(uint8_t*)0x7fff001fee0d = t367;
    *(uint8_t*)0x7fff001fee0c = t368;
    *(uint8_t*)0x7fff001fee0b = t369;
    *(uint8_t*)0x7fff001fee0a = t370;
    *(uint8_t*)0x7fff001fee09 = t371;
    *(uint64_t*)0x7fff001fee08 = v5268;

    // 0x1412b0a66: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t372;
    *(uint8_t*)0x7fff001fedf6 = t373;
    *(uint8_t*)0x7fff001fedf5 = t374;
    *(uint8_t*)0x7fff001fedf4 = t375;
    *(uint8_t*)0x7fff001fedf3 = t376;
    *(uint8_t*)0x7fff001fedf2 = t377;
    *(uint8_t*)0x7fff001fedf1 = t378;
    *(uint64_t*)0x7fff001fedf0 = v5775;

    // 0x1412b0a70: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5796;

    // 0x1412b0acb: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t372;
    *(uint8_t*)0x7fff001fee46 = t373;
    *(uint8_t*)0x7fff001fee45 = t374;
    *(uint8_t*)0x7fff001fee44 = t375;
    *(uint8_t*)0x7fff001fee43 = t376;
    *(uint8_t*)0x7fff001fee42 = t377;
    *(uint8_t*)0x7fff001fee41 = t378;
    *(uint64_t*)0x7fff001fee40 = v5775;

    // 0x1412b0acf: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
    *(uint64_t*)0x7fff001fee48 = v5888;

    // 0x1412b0b4b: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
    *(uint64_t*)0x7fff001fee70 = v6035;

    // 0x1412b0b6a: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t393;
    *(uint8_t*)0x7fff001fee8e = t394;
    *(uint8_t*)0x7fff001fee8d = t395;
    *(uint8_t*)0x7fff001fee8c = t396;
    *(uint8_t*)0x7fff001fee8b = t397;
    *(uint8_t*)0x7fff001fee8a = t398;
    *(uint8_t*)0x7fff001fee89 = t399;
    *(uint64_t*)0x7fff001fee88 = v6066;

    // 0x1412b0b6f: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t400;
    *(uint8_t*)0x7fff001fee96 = t401;
    *(uint8_t*)0x7fff001fee95 = t402;
    *(uint8_t*)0x7fff001fee94 = t403;
    *(uint8_t*)0x7fff001fee93 = t404;
    *(uint8_t*)0x7fff001fee92 = t405;
    *(uint8_t*)0x7fff001fee91 = t406;
    *(uint64_t*)0x7fff001fee90 = v5603;

    // 0x1412b0bb1: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6152;

    // 0x1412b0bc0: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t407;
    *(uint8_t*)0x7fff001fef46 = t408;
    *(uint8_t*)0x7fff001fef45 = t409;
    *(uint8_t*)0x7fff001fef44 = t410;
    *(uint8_t*)0x7fff001fef43 = t411;
    *(uint8_t*)0x7fff001fef42 = t412;
    *(uint8_t*)0x7fff001fef41 = t413;
    *(uint64_t*)0x7fff001fef40 = v6171;

    // 0x1412b0bf9: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6210;

    // 0x1412b0c2f: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6255;

    // 0x1412b0c8f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
    *(uint64_t*)0x7fff001fefb0 = v6356;

    // 0x1412b0caf: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v6389;

    // 0x140458250: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x140458255;

    // 0x14045825d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x140458261;

    // 0x18ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
