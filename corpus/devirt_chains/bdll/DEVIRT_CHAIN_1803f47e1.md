# Devirtualized pseudocode — chain bdll_1803f47e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f47e1` |
| seed | `0xc0494f0ff9a926f7` |
| insns_emulated | `1203` |
| expected_insns | `5436` |
| halt_reason | `cpu_fault=3 (disasm='ucomiss xmm0, xmm1' va=0x18040971c)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040971c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1063 |
| raw mem_writes | 1344 |
| stmts after lifting | 2407 |
| constant-only writes before fold | 1473 |
| constant-only writes after fold  | 1473 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 782 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x987727f26321d6de
   rcx = 0x180409702
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x18040971c
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2805)
    t2 = (v2867 - v2859)
    t3 = (v2877 + v2869)
    t4 = (v2929 + v2921)
    t5 = (v4104 ^ v4100)
    t6 = (v4106 * v4100)
    t7 = (v4134 >> 0x3c)
    t8 = (v4162 >> 0x20)
    t9 = zext<?>(v4173)
   t10 = (v4166 >> (zext<64>(extract<7:0>(v4138)) & 0x3f))
   t11 = (v4176 ^ v4113)
   t12 = (v4204 ^ v4202)
   t13 = (v4206 * v4202)
   t14 = (v4217 >> 0x3c)
   t15 = (v4228 >> 0x20)
   t16 = zext<?>(v4239)
   t17 = (v4232 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
   t18 = (v4200 * v4100)
   t19 = (v4242 ^ v4213)
   t20 = (v4262 ^ v4260)
   t21 = (v4266 * v4260)
   t22 = (v4277 >> 0x3c)
   t23 = (v4288 >> 0x20)
   t24 = zext<?>(v4299)
   t25 = (v4292 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t26 = (v4253 * v4202)
   t27 = (v4302 ^ v4273)
   t28 = (v4313 * v4260)
   t29 = (v4249 ^ v4309)
   t30 = (v4357 + v4339)
   t31 = (v4320 ^ v4309)
   t32 = concat(0x0, ((v4396 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v4396 == 1) ? 0x1 : 0x0))
   t34 = (v4428 ^ v4426)
   t35 = (v4432 * v4426)
   t36 = (v4443 >> 0x3c)
   t37 = (v4454 >> 0x20)
   t38 = zext<?>(v4465)
   t39 = (v4458 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t40 = (v4468 ^ v4439)
   t41 = (v4475 * v4426)
   t42 = (v4482 ^ v4309)
   t43 = concat(0x0, ((v4508 == 0) ? 0x1 : 0x0))
   t44 = concat(extract<63:8>(v4264), ((v4508 == 1) ? 0x1 : 0x0))
   t45 = (v4531 ^ v4529)
   t46 = (v4533 * v4529)
   t47 = (v4544 >> 0x3c)
   t48 = (v4555 >> 0x20)
   t49 = zext<?>(v4566)
   t50 = (v4559 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t51 = (v4569 ^ v4540)
   t52 = (v4576 * v4529)
   t53 = (v4583 ^ v4309)
   t54 = zext<?>(v4594)
   t55 = concat(extract<63:8>(v4595), (((v4508 == 1) ? 0x1 : 0x0) & ((v4396 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, ((v4626 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v4626 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4643)
   t59 = zext<?>(v4891)
   t60 = zext<?>(v4894)
   t61 = (v4359 * v4895)
   t62 = (v4939 - v4913)
   t63 = (v5157 - v5149)
   t64 = (v5167 + v5159)
   t65 = (v5241 - v5190)
   t66 = (v5277 - v5190)
   t67 = (v5306 - v5190)
   t68 = (v5439 + v5411)
   t69 = (v5874 - v5190)
   t70 = (v5910 + v5902)
   t71 = (v5190 + v3469)
   t72 = (v5952 + v5944)
   t73 = (v5987 - v5989)
   t74 = (v6005 * v5989)
   t75 = (v6013 - v5989)
   t76 = (v6071 + v6063)
   t77 = (v6137 | v4628)
   t78 = (v6146 | v6139)
   t79 = (v6162 * v6164)
   t80 = (v6177 * v6164)
   t81 = (v6196 * v6190)
   t82 = (v6198 + v6166)
   t83 = (v6190 * v6160)
   t84 = (v6194 * v6164)
   t85 = (v6218 * v6164)
   t86 = (v6214 + v6210)
   t87 = (v6224 + v6232)
   t88 = (v6240 + v6220)
   t89 = (v6256 * v6232)
   t90 = (v6258 + v6224)
   t91 = (v6320 * v6322)
   t92 = (v6170 * v6322)
   t93 = (v6334 * v6328)
   t94 = (v6336 + v6324)
   t95 = (v6328 * v6318)
   t96 = (v6332 * v6322)
   t97 = (v6352 + v6348)
   t98 = (v6707 * v3523)
   t99 = (v6709 + v6348)
  t100 = (v6723 + v6356)
  t101 = (v6700 + v6356)
  t102 = (v6819 | v4398)
  t103 = (v6821 | v6812)
  t104 = (v6936 - v2994)
  t105 = (v6984 + v3831)
  t106 = (v6996 * v6998)
  t107 = concat(extract<63:8>(v6795), 0x1)
  t108 = (v7186 * v7166)
  t109 = (v7229 - v6700)
  t110 = (v7245 - v7239)
  t111 = (v7261 + v6700)
  t112 = (v7351 * v7353)
  t113 = (v7359 * v7353)
  t114 = (v7365 * v7361)
  t115 = (v7367 + v7355)
  t116 = (v7361 * v7349)
  t117 = (v7383 * v7353)
  t118 = (v7389 * v7353)
  t119 = (v7385 + v7379)
  t120 = (v7391 + v7379)
  t121 = zext<?>(v7500)
  t122 = concat(extract<63:8>(v7501), (((v4626 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)))
  t123 = zext<?>(v7511)
  t124 = zext<?>(v7516)
  t125 = (v7865 * v7873)
  t126 = -(v7879)
  t127 = (v7918 - v7910)
  t128 = (v7940 - v7932)
  t129 = (v7973 * v7975)
  t130 = (v7975 * v7981)
  t131 = (v7987 + v7983)
  t132 = (v7983 + v7997)
  t133 = (v7999 + v5856)
  t134 = (v8029 + v8027)
  t135 = (v8039 + v7981)
  t136 = (v8094 + v4339)
  t137 = (v8102 * v7873)
  t138 = -(v8110)
  t139 = (v8136 - v8110)
  t140 = (v8176 + v8168)
  t141 = (v8331 * v7873)
  t142 = (v8337 * v7873)
  t143 = (v8343 + v8339)
  t144 = (v8365 + v8357)
  t145 = (v8387 + v8379)
  t146 = (v8409 + v8401)
  t147 = (v8431 + v8423)
  t148 = (v8453 + v8445)
  t149 = (v8333 + v8233)
  t150 = (v8515 + v5968)
  t151 = (v8531 + v8523)
  t152 = zext<?>(v8555)
  t153 = zext<?>(v8558)
  t154 = extract<63:56>(v2059)
  t155 = extract<55:48>(v2059)
  t156 = extract<47:40>(v2059)
  t157 = extract<39:32>(v2059)
  t158 = extract<31:24>(v2059)
  t159 = extract<23:16>(v2059)
  t160 = extract<15:8>(v2059)
  t161 = extract<63:56>(v2050)
  t162 = extract<55:48>(v2050)
  t163 = extract<47:40>(v2050)
  t164 = extract<39:32>(v2050)
  t165 = extract<31:24>(v2050)
  t166 = extract<23:16>(v2050)
  t167 = extract<15:8>(v2050)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2049)
  t183 = extract<55:48>(v2049)
  t184 = extract<47:40>(v2049)
  t185 = extract<39:32>(v2049)
  t186 = extract<31:24>(v2049)
  t187 = extract<23:16>(v2049)
  t188 = extract<15:8>(v2049)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2051)
  t204 = extract<55:48>(v2051)
  t205 = extract<47:40>(v2051)
  t206 = extract<39:32>(v2051)
  t207 = extract<31:24>(v2051)
  t208 = extract<23:16>(v2051)
  t209 = extract<15:8>(v2051)
  t210 = extract<63:56>(v2247)
  t211 = extract<55:48>(v2247)
  t212 = extract<47:40>(v2247)
  t213 = extract<39:32>(v2247)
  t214 = extract<31:24>(v2247)
  t215 = extract<23:16>(v2247)
  t216 = extract<15:8>(v2247)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2805)
  t239 = extract<55:48>(v2805)
  t240 = extract<47:40>(v2805)
  t241 = extract<39:32>(v2805)
  t242 = extract<31:24>(v2805)
  t243 = extract<23:16>(v2805)
  t244 = extract<15:8>(v2805)
  t245 = extract<63:56>(v2931)
  t246 = extract<55:48>(v2931)
  t247 = extract<47:40>(v2931)
  t248 = extract<39:32>(v2931)
  t249 = extract<31:24>(v2931)
  t250 = extract<23:16>(v2931)
  t251 = extract<15:8>(v2931)
  t252 = extract<63:56>(v3484)
  t253 = extract<55:48>(v3484)
  t254 = extract<47:40>(v3484)
  t255 = extract<39:32>(v3484)
  t256 = extract<31:24>(v3484)
  t257 = extract<23:16>(v3484)
  t258 = extract<15:8>(v3484)
  t259 = extract<63:56>(v3510)
  t260 = extract<55:48>(v3510)
  t261 = extract<47:40>(v3510)
  t262 = extract<39:32>(v3510)
  t263 = extract<31:24>(v3510)
  t264 = extract<23:16>(v3510)
  t265 = extract<15:8>(v3510)
  t266 = extract<63:56>(v3523)
  t267 = extract<55:48>(v3523)
  t268 = extract<47:40>(v3523)
  t269 = extract<39:32>(v3523)
  t270 = extract<31:24>(v3523)
  t271 = extract<23:16>(v3523)
  t272 = extract<15:8>(v3523)
  t273 = extract<63:56>(v3549)
  t274 = extract<55:48>(v3549)
  t275 = extract<47:40>(v3549)
  t276 = extract<39:32>(v3549)
  t277 = extract<31:24>(v3549)
  t278 = extract<23:16>(v3549)
  t279 = extract<15:8>(v3549)
  t280 = extract<63:56>(v3562)
  t281 = extract<55:48>(v3562)
  t282 = extract<47:40>(v3562)
  t283 = extract<39:32>(v3562)
  t284 = extract<31:24>(v3562)
  t285 = extract<23:16>(v3562)
  t286 = extract<15:8>(v3562)
  t287 = extract<63:56>(v3575)
  t288 = extract<55:48>(v3575)
  t289 = extract<47:40>(v3575)
  t290 = extract<39:32>(v3575)
  t291 = extract<31:24>(v3575)
  t292 = extract<23:16>(v3575)
  t293 = extract<15:8>(v3575)
  t294 = extract<63:56>(v3588)
  t295 = extract<55:48>(v3588)
  t296 = extract<47:40>(v3588)
  t297 = extract<39:32>(v3588)
  t298 = extract<31:24>(v3588)
  t299 = extract<23:16>(v3588)
  t300 = extract<15:8>(v3588)
  t301 = extract<31:0>(v4138)
  t302 = extract<31:0>(v4221)
  t303 = extract<31:0>(v4281)
  t304 = extract<63:56>(v4339)
  t305 = extract<55:48>(v4339)
  t306 = extract<47:40>(v4339)
  t307 = extract<39:32>(v4339)
  t308 = extract<31:24>(v4339)
  t309 = extract<23:16>(v4339)
  t310 = extract<15:8>(v4339)
  t311 = (v4367 - v4374)
  t312 = extract<31:0>(v4447)
  t313 = (v4486 - v4493)
  t314 = ((v4508 == 1) ? 0x1 : 0x0)
  t315 = extract<31:0>(v4548)
  t316 = extract<31:0>(v4523)
  t317 = (v4587 - v4604)
  t318 = extract<31:0>(v4641)
  t319 = ((v4626 == 1) ? 0x1 : 0x0)
  t320 = (((v4508 == 1) ? 0x1 : 0x0) & ((v4396 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v4890)
  t322 = (v4891 & v4643)
  t323 = extract<63:56>(v4895)
  t324 = extract<55:48>(v4895)
  t325 = extract<47:40>(v4895)
  t326 = extract<39:32>(v4895)
  t327 = extract<31:24>(v4894)
  t328 = extract<23:16>(v4894)
  t329 = extract<15:8>(v4894)
  t330 = extract<63:56>(v5968)
  t331 = extract<55:48>(v5968)
  t332 = extract<47:40>(v5968)
  t333 = extract<39:32>(v5968)
  t334 = extract<31:24>(v5968)
  t335 = extract<23:16>(v5968)
  t336 = extract<15:8>(v5968)
  t337 = extract<63:56>(v6098)
  t338 = extract<55:48>(v6098)
  t339 = extract<47:40>(v6098)
  t340 = extract<39:32>(v6098)
  t341 = extract<31:24>(v6098)
  t342 = extract<23:16>(v6098)
  t343 = extract<15:8>(v6098)
  t344 = extract<63:56>(v6170)
  t345 = extract<55:48>(v6170)
  t346 = extract<47:40>(v6170)
  t347 = extract<39:32>(v6170)
  t348 = extract<31:24>(v6170)
  t349 = extract<23:16>(v6170)
  t350 = extract<15:8>(v6170)
  t351 = extract<63:56>(v7032)
  t352 = extract<55:48>(v7032)
  t353 = extract<47:40>(v7032)
  t354 = extract<39:32>(v7032)
  t355 = extract<31:24>(v7032)
  t356 = extract<23:16>(v7032)
  t357 = extract<15:8>(v7032)
  t358 = extract<63:56>(v7047)
  t359 = extract<55:48>(v7047)
  t360 = extract<47:40>(v7047)
  t361 = extract<39:32>(v7047)
  t362 = extract<31:24>(v7047)
  t363 = extract<23:16>(v7047)
  t364 = extract<15:8>(v7047)
  t365 = extract<63:56>(v6310)
  t366 = extract<55:48>(v6310)
  t367 = extract<47:40>(v6310)
  t368 = extract<39:32>(v6310)
  t369 = extract<31:24>(v6310)
  t370 = extract<23:16>(v6310)
  t371 = extract<15:8>(v6310)
  t372 = extract<63:56>(v6795)
  t373 = extract<55:48>(v6795)
  t374 = extract<47:40>(v6795)
  t375 = extract<39:32>(v6795)
  t376 = extract<31:24>(v6795)
  t377 = extract<23:16>(v6795)
  t378 = extract<15:8>(v6795)
  t379 = extract<63:56>(v6988)
  t380 = extract<55:48>(v6988)
  t381 = extract<47:40>(v6988)
  t382 = extract<39:32>(v6988)
  t383 = extract<31:24>(v6988)
  t384 = extract<23:16>(v6988)
  t385 = extract<15:8>(v6988)
  t386 = extract<63:56>(v7008)
  t387 = extract<55:48>(v7008)
  t388 = extract<47:40>(v7008)
  t389 = extract<39:32>(v7008)
  t390 = extract<31:24>(v7008)
  t391 = extract<23:16>(v7008)
  t392 = extract<15:8>(v7008)
  t393 = extract<63:56>(v7149)
  t394 = extract<55:48>(v7149)
  t395 = extract<47:40>(v7149)
  t396 = extract<39:32>(v7149)
  t397 = extract<31:24>(v7149)
  t398 = extract<23:16>(v7149)
  t399 = extract<15:8>(v7149)
  t400 = extract<63:56>(v7210)
  t401 = extract<55:48>(v7210)
  t402 = extract<47:40>(v7210)
  t403 = extract<39:32>(v7210)
  t404 = extract<31:24>(v7210)
  t405 = extract<23:16>(v7210)
  t406 = extract<15:8>(v7210)
  t407 = extract<63:56>(v7269)
  t408 = extract<55:48>(v7269)
  t409 = extract<47:40>(v7269)
  t410 = extract<39:32>(v7269)
  t411 = extract<31:24>(v7269)
  t412 = extract<23:16>(v7269)
  t413 = extract<15:8>(v7269)
  t414 = (((v4626 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0))
  t415 = zext<?>(v7510)
  t416 = (extract<31:0>(v7514) & v7511)
  t417 = extract<63:56>(v7435)
  t418 = extract<55:48>(v7435)
  t419 = extract<47:40>(v7435)
  t420 = extract<39:32>(v7435)
  t421 = extract<31:24>(v7435)
  t422 = extract<23:16>(v7435)
  t423 = extract<15:8>(v7435)
  t424 = extract<63:56>(v7954)
  t425 = extract<55:48>(v7954)
  t426 = extract<47:40>(v7954)
  t427 = extract<39:32>(v7954)
  t428 = extract<31:24>(v7954)
  t429 = extract<23:16>(v7954)
  t430 = extract<15:8>(v7954)
  t431 = extract<63:56>(v8059)
  t432 = extract<55:48>(v8059)
  t433 = extract<47:40>(v8059)
  t434 = extract<39:32>(v8059)
  t435 = extract<31:24>(v8059)
  t436 = extract<23:16>(v8059)
  t437 = extract<15:8>(v8059)
  t438 = extract<63:56>(v8190)
  t439 = extract<55:48>(v8190)
  t440 = extract<47:40>(v8190)
  t441 = extract<39:32>(v8190)
  t442 = extract<31:24>(v8190)
  t443 = extract<23:16>(v8190)
  t444 = extract<15:8>(v8190)
  t445 = concat(v8068, v8069, v8070, v8071, v8072, v8073, v8074, v8075, v7963, v7964, v7965, v7966, v7967, v7968, v7969, v7970)
  t446 = concat(v8288, v8289, v8290, v8291, v8292, v8293, v8294, v8295, v8199, v8200, v8201, v8202, v8203, v8204, v8205, v8206)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ccd1a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810287ac: mov rbp, rsp
    rbp = v2783;

    // 0x1810287b6: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1810287c5: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2744;

    // 0x1810287f1: add rax, rsi
    rax = t1;

    // 0x1810287fb: sub rcx, rax
    rcx = t2;

    // 0x181028808: add rbx, rcx
    rbx = t3;

    // 0x18102880f: add rbx, rax
    rbx = v2859;

    // 0x181028830: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x181028838: add rax, r13
    rax = t4;

    // 0x181028869: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1810288b2: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1810288ce: mov rsi, r14
    rsi = v3101;

    // 0x1810288d1: xor rsi, rdi
    rsi = v3103;

    // 0x1810288e7: mov r10, rsi
    r10 = v3114;

    // 0x1810288fb: mov r9, rsi
    r9 = v3114;

    // 0x181028914: mov r15, r14
    r15 = v3101;

    // 0x181028917: xor r15, rdx
    r15 = v3194;

    // 0x18102891e: mov r10, r15
    r10 = v3205;

    // 0x18102892e: mov rdi, r15
    rdi = v3205;

    // 0x181028977: mov r8, r14
    r8 = v3101;

    // 0x18102897a: xor r8, rdi
    r8 = v3305;

    // 0x181028981: mov rsi, r8
    rsi = v3327;

    // 0x18102898e: mov r10, r8
    r10 = v3327;

    // 0x1810289ca: mov rax, rcx
    rax = v3426;

    // 0x1810289de: mov rdi, r14
    rdi = v3101;

    // 0x1810289e1: xor rdi, rsi
    rdi = v3441;

    // 0x1810289e8: mov r8, rdi
    r8 = v3452;

    // 0x1810289f1: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1810289f8: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181028a03: mov r10, qword ptr [r12 + 0x10]
    r10 = v2109;

    // 0x181028a08: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181028a11: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181028a1d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181028a29: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181028a47: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181028a56: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181028a65: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181028a74: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181028aa1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2729;

    // 0x181028adc: mov rbx, rdi
    rbx = v3452;

    // 0x181028b19: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2994;

    // 0x181028b20: mov rcx, rdi
    rcx = v3764;

    // 0x181028b2d: mov r9, qword ptr [rbp - 0x20]
    r9 = v3020;

    // 0x181028b43: mov r9, qword ptr [rbp - 0x50]
    r9 = v3069;

    // 0x181028b4b: mov rax, rdx
    rax = v3798;

    // 0x181028b4e: add rsi, r9
    rsi = v3790;

    // 0x181028b66: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3040;

    // 0x181028b71: mov r9, rax
    r9 = v3811;

    // 0x181028b7b: add rdx, r13
    rdx = v3877;

    // 0x181028b7e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2981;

    // 0x181028ba3: mov r12, qword ptr [rbp - 0x58]
    r12 = v2818;

    // 0x181028bcd: imul rdi, rsi
    rdi = v3957;

    // 0x181028bd1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3497;

    // 0x181028bd8: mov rax, r8
    rax = v3768;

    // 0x181028bfe: mov rdi, rbx
    rdi = v3850;

    // 0x181028c19: add rax, r8
    rax = v3980;

    // 0x181028c20: sub rsi, r8
    rsi = v4045;

    // 0x181028c30: mov r14, rax
    r14 = v4086;

    // 0x181028c41: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3575;

    // 0x181028c48: mov rsi, r11
    rsi = v4102;

    // 0x181028c4b: xor rsi, rax
    rsi = t5;

    // 0x181028c4e: imul rsi, rax
    rsi = t6;

    // 0x181028c5b: mov r9, rsi
    r9 = v4113;

    // 0x181028c60: shr r9, cl
    r9 = t7;

    // 0x181028c6e: mov rdi, rsi
    rdi = v4113;

    // 0x181028c74: shr rdi, cl
    rdi = t8;

    // 0x181028c77: mov ecx, r9d
    rcx = t9;

    // 0x181028c7a: shr rdi, cl
    rdi = t10;

    // 0x181028c7d: add r14, rdx
    r14 = v4094;

    // 0x181028c80: mov r13, r14
    r13 = v4183;

    // 0x181028c83: xor rdi, rsi
    rdi = t11;

    // 0x181028c86: mov r14, rdi
    r14 = v4193;

    // 0x181028c93: mov rdi, r11
    rdi = v4102;

    // 0x181028c96: xor rdi, rsi
    rdi = t12;

    // 0x181028c99: imul rdi, rsi
    rdi = t13;

    // 0x181028c9d: mov r9, rdi
    r9 = v4213;

    // 0x181028ca2: shr r9, cl
    r9 = t14;

    // 0x181028ca5: mov rdx, rdi
    rdx = v4213;

    // 0x181028cab: shr rdx, cl
    rdx = t15;

    // 0x181028cae: mov ecx, r9d
    rcx = t16;

    // 0x181028cb1: shr rdx, cl
    rdx = t17;

    // 0x181028cb4: imul r14, rax
    r14 = t18;

    // 0x181028cb8: xor rdx, rdi
    rdx = t19;

    // 0x181028cc5: mov rdi, r11
    rdi = v4102;

    // 0x181028cc8: mov r15, r11
    r15 = v4102;

    // 0x181028ccb: xor rdi, rax
    rdi = t20;

    // 0x181028cce: imul rdi, rax
    rdi = t21;

    // 0x181028cd2: mov r9, rdi
    r9 = v4273;

    // 0x181028cd7: shr r9, cl
    r9 = t22;

    // 0x181028cda: mov r11, rdi
    r11 = v4273;

    // 0x181028ce0: shr r11, cl
    r11 = t23;

    // 0x181028ce3: mov ecx, r9d
    rcx = t24;

    // 0x181028ce6: shr r11, cl
    r11 = t25;

    // 0x181028ce9: imul rdx, rsi
    rdx = t26;

    // 0x181028ced: xor r11, rdi
    r11 = t27;

    // 0x181028cf0: imul r11, rax
    r11 = t28;

    // 0x181028cfd: xor r14, rdx
    r14 = t29;

    // 0x181028d11: add rax, r14
    rax = t30;

    // 0x181028d14: xor r11, rdx
    r11 = t31;

    // 0x181028d28: setne dil
    rdi = t32;

    // 0x181028d33: sete sil
    rsi = t33;

    // 0x181028d37: mov r14, rsi
    r14 = v4411;

    // 0x181028d4b: mov rdi, r15
    rdi = v4264;

    // 0x181028d4e: mov r13, r15
    r13 = v4264;

    // 0x181028d51: xor rdi, rsi
    rdi = t34;

    // 0x181028d54: imul rdi, rsi
    rdi = t35;

    // 0x181028d58: mov r9, rdi
    r9 = v4439;

    // 0x181028d5d: shr r9, cl
    r9 = t36;

    // 0x181028d60: mov r11, rdi
    r11 = v4439;

    // 0x181028d66: shr r11, cl
    r11 = t37;

    // 0x181028d69: mov ecx, r9d
    rcx = t38;

    // 0x181028d6c: shr r11, cl
    r11 = t39;

    // 0x181028d6f: xor r11, rdi
    r11 = t40;

    // 0x181028d72: imul r11, rsi
    r11 = t41;

    // 0x181028d76: xor r11, rdx
    r11 = t42;

    // 0x181028d88: setne sil
    rsi = t43;

    // 0x181028d93: sete r15b
    r15 = t44;

    // 0x181028da5: mov rdi, r13
    rdi = v4430;

    // 0x181028da8: xor rdi, rsi
    rdi = t45;

    // 0x181028dab: imul rdi, rsi
    rdi = t46;

    // 0x181028daf: mov r9, rdi
    r9 = v4540;

    // 0x181028db4: shr r9, cl
    r9 = t47;

    // 0x181028db7: mov r11, rdi
    r11 = v4540;

    // 0x181028dbd: shr r11, cl
    r11 = t48;

    // 0x181028dc0: mov ecx, r9d
    rcx = t49;

    // 0x181028dc3: shr r11, cl
    r11 = t50;

    // 0x181028dc6: xor r11, rdi
    r11 = t51;

    // 0x181028dc9: imul r11, rsi
    r11 = t52;

    // 0x181028dcd: xor r11, rdx
    r11 = t53;

    // 0x181028dd0: mov esi, r15d
    rsi = t54;

    // 0x181028dd3: and sil, r14b
    rsi = t55;

    // 0x181028de7: setne dil
    rdi = t56;

    // 0x181028df2: sete dl
    rdx = t57;

    // 0x181028df5: mov r14d, edx
    r14 = t58;

    // 0x181028e08: mov r11, r10
    r11 = v3482;

    // 0x181028e1b: mov r9, r11
    r9 = v4664;

    // 0x181028e2e: mov rdx, r11
    rdx = v4664;

    // 0x181028e3d: xor rdx, r11
    rdx = v4664;

    // 0x181028e4e: mov r11, r10
    r11 = v3482;

    // 0x181028e58: mov r9, r11
    r9 = v4755;

    // 0x181028e60: mov r15, r11
    r15 = v4755;

    // 0x181028e6f: xor r15, r11
    r15 = v4755;

    // 0x181028e83: mov r11, r10
    r11 = v3482;

    // 0x181028e8d: mov r9, r11
    r9 = v4819;

    // 0x181028ea2: mov r15, r11
    r15 = v4819;

    // 0x181028eb1: xor r15, r11
    r15 = v4819;

    // 0x181028ec8: movzx esi, sil
    rsi = t59;

    // 0x181028ecc: and esi, r14d
    rsi = t60;

    // 0x181028ed6: imul rax, rsi
    rax = t61;

    // 0x181028edd: mov r14, qword ptr [rbp - 0x18]
    r14 = v2846;

    // 0x181028ef2: sub rsi, rax
    rsi = t62;

    // 0x181028f0a: mov r15, r10
    r15 = v3482;

    // 0x181028f14: mov r9, r15
    r9 = v4973;

    // 0x181028f1c: mov r13, r15
    r13 = v4973;

    // 0x181028f2b: xor r13, r15
    r13 = v4973;

    // 0x181028f35: mov r15, r14
    r15 = v4919;

    // 0x181028f4f: mov r14, r9
    r14 = v5052;

    // 0x181028f63: mov r9, r10
    r9 = v5065;

    // 0x181028f76: mov rdi, r10
    rdi = v5065;

    // 0x181028f85: xor rdi, r10
    rdi = v5065;

    // 0x181028f96: add rsi, rax
    rsi = v4913;

    // 0x181028f99: mov rcx, rdi
    rcx = v5131;

    // 0x181028f9c: sub rcx, rsi
    rcx = t63;

    // 0x181028fa9: add rax, rcx
    rax = t64;

    // 0x181028fac: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3627;

    // 0x181028fb7: add rax, rsi
    rax = v5149;

    // 0x181028fcb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3101;

    // 0x181028fcf: xor rcx, rdi
    rcx = v5211;

    // 0x181028fd6: mov r8, rcx
    r8 = v5222;

    // 0x181028fd9: mov r9, rcx
    r9 = v5222;

    // 0x181028ff0: sub rsi, rax
    rsi = t65;

    // 0x181028ff7: mov r10, r9
    r10 = v5228;

    // 0x181029014: sub rdx, rax
    rdx = t66;

    // 0x181029017: sub rdx, rsi
    rdx = v5279;

    // 0x18102902f: mov r15, qword ptr [rbp - 0x60]
    r15 = v2981;

    // 0x181029044: mov rdi, rdx
    rdi = v5348;

    // 0x18102904b: sub r10, rax
    r10 = t67;

    // 0x181029058: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3899;

    // 0x18102905f: mov r11, rbx
    r11 = v5375;

    // 0x181029062: xor r11, r9
    r11 = v5373;

    // 0x181029069: mov r8, r11
    r8 = v5386;

    // 0x181029075: sub r10, rsi
    r10 = v5365;

    // 0x181029078: sub r10, rdi
    r10 = v5403;

    // 0x18102907b: mov rdi, r11
    rdi = v5386;

    // 0x181029094: add r12, r10
    r12 = t68;

    // 0x1810290a4: mov r11, rbx
    r11 = v5375;

    // 0x1810290a7: mov r13, rbx
    r13 = v5375;

    // 0x1810290aa: xor r11, r10
    r11 = v5456;

    // 0x1810290b1: mov r8, r11
    r8 = v5469;

    // 0x1810290b9: mov rbx, r11
    rbx = v5469;

    // 0x1810290d3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3811;

    // 0x181029104: mov r10, r13
    r10 = v5460;

    // 0x181029107: xor r10, rbx
    r10 = v5576;

    // 0x18102910e: mov r8, r10
    r8 = v5587;

    // 0x18102911b: mov r11, r10
    r11 = v5587;

    // 0x18102914f: mov rbx, r8
    rbx = v5668;

    // 0x181029163: mov r10, r13
    r10 = v5460;

    // 0x181029166: xor r10, r15
    r10 = v5683;

    // 0x18102916d: mov r8, r10
    r8 = v5694;

    // 0x181029176: mov r11, r10
    r11 = v5694;

    // 0x1810291b7: mov r10, r13
    r10 = v5460;

    // 0x1810291ba: xor r10, r9
    r10 = v5775;

    // 0x1810291c1: mov r8, r10
    r8 = v5786;

    // 0x1810291ca: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4057;

    // 0x1810291ce: mov r11, qword ptr [rbp - 0x78]
    r11 = v4324;

    // 0x1810291d2: mov r13, qword ptr [r11 + rcx]
    r13 = v3899;

    // 0x1810291d6: mov r11, r10
    r11 = v5786;

    // 0x1810291ec: mov rdx, rcx
    rdx = v5836;

    // 0x1810291fd: mov rcx, r11
    rcx = v5856;

    // 0x181029200: sub rcx, rax
    rcx = t69;

    // 0x181029203: sub rcx, rsi
    rcx = v5876;

    // 0x181029206: mov r8, qword ptr [rbp - 0x68]
    r8 = v5348;

    // 0x18102920a: sub rcx, r8
    rcx = v5884;

    // 0x18102920d: sub rcx, r12
    rcx = v5894;

    // 0x18102921a: add rdi, rcx
    rdi = t70;

    // 0x18102921d: add rax, qword ptr [rbp - 0xf0]
    rax = t71;

    // 0x181029224: add rax, rsi
    rax = v5920;

    // 0x181029227: add rax, r8
    rax = v5928;

    // 0x18102922a: add rax, r12
    rax = v5936;

    // 0x181029237: add rcx, rax
    rcx = t72;

    // 0x18102923a: mov r8, rdx
    r8 = v5843;

    // 0x181029241: add rcx, rdi
    rcx = v5954;

    // 0x181029248: mov rax, qword ptr [rbp - 0x50]
    rax = v3831;

    // 0x18102924c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3484;

    // 0x181029250: sub rax, rsi
    rax = t73;

    // 0x181029253: mov r9, qword ptr [rbp - 0x38]
    r9 = v5335;

    // 0x181029265: imul rcx, rsi
    rcx = t74;

    // 0x18102927b: sub rdx, rsi
    rdx = t75;

    // 0x18102927e: add rsi, rax
    rsi = v5989;

    // 0x181029281: sub rcx, rax
    rcx = v6007;

    // 0x181029284: sub rdx, rax
    rdx = v6017;

    // 0x181029287: mov r10, qword ptr [rbp - 0x20]
    r10 = v5521;

    // 0x18102928f: add rsi, rcx
    rsi = v6025;

    // 0x181029292: sub rdx, rcx
    rdx = v6041;

    // 0x18102929f: add rax, rdx
    rax = t76;

    // 0x1810292a6: mov r11, r8
    r11 = v5962;

    // 0x1810292ad: add rax, rsi
    rax = v6055;

    // 0x1810292b4: mov r14, qword ptr [rbp - 0x48]
    r14 = v4921;

    // 0x1810292b8: or r14, qword ptr [rbp - 0x18]
    r14 = v5198;

    // 0x1810292c0: mov rax, qword ptr [rbp - 0xb8]
    rax = v4510;

    // 0x1810292c7: or rax, qword ptr [rbp - 0xb0]
    rax = t77;

    // 0x1810292ce: or r14, qword ptr [rbp - 0xc8]
    r14 = v4398;

    // 0x1810292d5: or r14, rax
    r14 = t78;

    // 0x1810292e6: mov r8, qword ptr [rbp - 0x108]
    r8 = v3510;

    // 0x1810292ed: imul rdi, r8
    rdi = t79;

    // 0x1810292f1: or r14, qword ptr [rbp - 0x30]
    r14 = v6153;

    // 0x1810292f5: mov rax, r14
    rax = v6170;

    // 0x1810292fc: imul rax, r8
    rax = t80;

    // 0x18102930e: imul rcx, rax
    rcx = t81;

    // 0x181029312: add rcx, rdi
    rcx = t82;

    // 0x181029315: imul rax, rsi
    rax = t83;

    // 0x181029319: imul rdx, r8
    rdx = t84;

    // 0x181029327: imul rsi, r8
    rsi = t85;

    // 0x18102932b: add rdx, rax
    rdx = t86;

    // 0x18102932e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2805;

    // 0x181029335: lea r15, [rdx + rdi]
    r15 = t87;

    // 0x18102933d: sub rax, r15
    rax = v6210;

    // 0x181029340: add rax, rsi
    rax = t88;

    // 0x18102934d: imul rsi, rdi
    rsi = t89;

    // 0x181029351: add rsi, rdx
    rsi = t90;

    // 0x181029354: sub rsi, r15
    rsi = v6262;

    // 0x181029357: add r15, rcx
    r15 = v6202;

    // 0x18102935e: sub rsi, rax
    rsi = v6270;

    // 0x181029361: add r15, rax
    r15 = v6278;

    // 0x181029368: add r15, rsi
    r15 = v6298;

    // 0x181029379: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3523;

    // 0x181029380: imul rcx, rdx
    rcx = t91;

    // 0x181029384: imul r14, rdx
    r14 = t92;

    // 0x181029396: imul r10, r14
    r10 = t93;

    // 0x18102939a: add r10, rcx
    r10 = t94;

    // 0x18102939d: imul r14, rax
    r14 = t95;

    // 0x1810293a1: imul r11, rdx
    r11 = t96;

    // 0x1810293a5: add r11, r14
    r11 = t97;

    // 0x1810293ae: mov rdi, r13
    rdi = v5805;

    // 0x1810293da: mov rsi, r13
    rsi = v5805;

    // 0x1810293e6: mov rcx, r13
    rcx = v5805;

    // 0x18102941b: mov rdx, rcx
    rdx = v6446;

    // 0x181029425: mov r9, rcx
    r9 = v6446;

    // 0x181029433: mov r12, qword ptr [rbp - 0x58]
    r12 = v2818;

    // 0x181029488: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t98;

    // 0x181029490: add rcx, r14
    rcx = t99;

    // 0x1810294a1: add rax, r11
    rax = t100;

    // 0x1810294a4: lea rdx, [rsi + r11]
    rdx = t101;

    // 0x1810294a8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5335;

    // 0x1810294b0: add r10, rdx
    r10 = v6340;

    // 0x1810294b3: sub rcx, rdx
    rcx = v6713;

    // 0x1810294b6: sub rax, rdx
    rax = v6727;

    // 0x1810294b9: mov r13, qword ptr [rbp - 0x20]
    r13 = v5521;

    // 0x1810294c1: add r10, rcx
    r10 = v6743;

    // 0x1810294c4: sub rax, rcx
    rax = v6759;

    // 0x1810294c7: mov r11, qword ptr [rbp - 0x40]
    r11 = v5962;

    // 0x1810294cf: add rax, r10
    rax = v6773;

    // 0x1810294d2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6119;

    // 0x1810294d6: or rcx, rdi
    rcx = v6737;

    // 0x1810294d9: or rcx, qword ptr [rbp - 0xb0]
    rcx = v4628;

    // 0x1810294e0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4510;

    // 0x1810294e7: or r14, qword ptr [rbp - 0xc8]
    r14 = t102;

    // 0x1810294ee: or r14, rcx
    r14 = t103;

    // 0x1810294ff: mov r9, qword ptr [rbp - 0x128]
    r9 = v3536;

    // 0x18102950a: or r14, qword ptr [rbp - 0x30]
    r14 = v6828;

    // 0x18102950e: mov r8, r14
    r8 = v6845;

    // 0x181029523: add rcx, rdi
    rcx = v6841;

    // 0x181029546: add rdi, r8
    rdi = v6872;

    // 0x181029549: add rdx, r8
    rdx = v6872;

    // 0x181029550: add rcx, rdi
    rcx = v6904;

    // 0x181029553: sub rdx, rdi
    rdx = v6896;

    // 0x18102955a: add rdx, rcx
    rdx = v6908;

    // 0x18102955d: mov r8, qword ptr [rbp - 0x170]
    r8 = v2931;

    // 0x181029564: sub r8, qword ptr [rbp - 0x90]
    r8 = t104;

    // 0x18102957b: or rcx, r13
    rcx = v6961;

    // 0x18102957e: mov rdi, rcx
    rdi = v6968;

    // 0x181029581: or rdi, r11
    rdi = v6975;

    // 0x181029584: imul rdi, r8
    rdi = v6938;

    // 0x181029588: add rdi, qword ptr [rbp - 0x50]
    rdi = t105;

    // 0x181029596: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2805;

    // 0x18102959d: imul r8, r9
    r8 = t106;

    // 0x1810295a5: add r8, r9
    r8 = v6998;

    // 0x1810295a8: mov r9, qword ptr [rbp - 0x130]
    r9 = v3737;

    // 0x1810295bd: mov r9, qword ptr [rbp - 0x10]
    r9 = v5968;

    // 0x1810295c1: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1810295cc: mov r9, qword ptr [rbp - 0x68]
    r9 = v6098;

    // 0x1810295fa: setne al
    rax = t107;

    // 0x1810295fd: or al, bl
    rax = t107;

    // 0x181029602: or rax, r11
    rax = v7124;

    // 0x18102960f: imul rdx, rax
    rdx = v7133;

    // 0x181029620: imul rax, qword ptr [rbp - 0x138]
    rax = v3549;

    // 0x181029630: mov rax, r13
    rax = v6767;

    // 0x181029633: mov r8, qword ptr [rbp - 0x148]
    r8 = v3562;

    // 0x18102964c: add rdx, r8
    rdx = v7166;

    // 0x181029659: imul rdi, r8
    rdi = t108;

    // 0x18102966b: add r8, rdi
    r8 = v7188;

    // 0x181029672: add r8, rdx
    r8 = v7178;

    // 0x18102967d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3575;

    // 0x181029684: sub rdi, rsi
    rdi = t109;

    // 0x181029687: imul rdi, rcx
    rdi = v7231;

    // 0x181029699: sub rax, rdi
    rax = t110;

    // 0x1810296a0: add rax, rdi
    rax = v7239;

    // 0x1810296a3: add rax, rsi
    rax = t111;

    // 0x1810296ae: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3088;

    // 0x1810296b5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3899;

    // 0x1810296bc: sub rdx, rsi
    rdx = v7288;

    // 0x1810296d1: sub rax, rdx
    rax = v7306;

    // 0x1810296d8: add rax, rdx
    rax = v7300;

    // 0x1810296db: add rax, rsi
    rax = v7290;

    // 0x1810296f4: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3588;

    // 0x1810296fb: imul rdx, rdi
    rdx = t112;

    // 0x1810296ff: mov rsi, r14
    rsi = v6845;

    // 0x181029702: imul rsi, rdi
    rsi = t113;

    // 0x181029710: imul rax, rsi
    rax = t114;

    // 0x181029714: add rax, rdx
    rax = t115;

    // 0x181029717: imul rsi, rcx
    rsi = t116;

    // 0x181029725: imul rdx, rdi
    rdx = t117;

    // 0x181029733: imul rcx, rdi
    rcx = t118;

    // 0x181029737: add rdx, rsi
    rdx = t119;

    // 0x18102973a: add rcx, rsi
    rcx = t120;

    // 0x181029741: add rax, rdx
    rax = v7371;

    // 0x181029744: sub rcx, rdx
    rcx = v7403;

    // 0x18102974b: add rcx, rax
    rcx = v7415;

    // 0x181029758: mov r15, qword ptr [rbp - 0x168]
    r15 = v3640;

    // 0x18102976d: mov rax, r15
    rax = v7445;

    // 0x181029773: add rdx, rsi
    rdx = v7447;

    // 0x181029776: mov r11, qword ptr [rbp - 0x180]
    r11 = v3601;

    // 0x181029781: add r8, rdx
    r8 = v7460;

    // 0x181029784: mov r10, qword ptr [rbp - 0x178]
    r10 = v3668;

    // 0x18102978b: sub rax, r10
    rax = v7455;

    // 0x18102978e: sbb r8, 0
    r8 = v7474;

    // 0x181029792: mov edx, dword ptr [rbp - 0x98]
    rdx = t121;

    // 0x181029798: and dl, byte ptr [rbp - 1]
    rdx = t122;

    // 0x18102979b: movzx edx, dl
    rdx = t123;

    // 0x18102979e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4411;

    // 0x1810297a5: and esi, edx
    rsi = t124;

    // 0x1810297af: mov r9, rax
    r9 = v7528;

    // 0x1810297b2: add r9, r10
    r9 = v7482;

    // 0x1810297b5: mov rdi, r8
    rdi = v7524;

    // 0x1810297bc: mov rdx, r15
    rdx = v7445;

    // 0x1810297bf: sub rdx, r10
    rdx = v7552;

    // 0x1810297c2: sbb r11, 0
    r11 = v7468;

    // 0x1810297ce: sub rdx, rax
    rdx = v7554;

    // 0x1810297d1: sbb r11, r8
    r11 = v7562;

    // 0x1810297d4: mov r8, r11
    r8 = v7589;

    // 0x1810297d7: mov rax, qword ptr [rbp - 0x100]
    rax = v5668;

    // 0x1810297e1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2981;

    // 0x1810297ef: mov rsi, rax
    rsi = v7619;

    // 0x1810297f2: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x181029800: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3426;

    // 0x18102980f: or rax, qword ptr [rbp - 0x18]
    rax = v5198;

    // 0x181029813: mov r11, qword ptr [rbp - 0x48]
    r11 = v4921;

    // 0x181029817: or rax, r11
    rax = v7669;

    // 0x18102981a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5082;

    // 0x18102981e: or rax, rbx
    rax = v7678;

    // 0x181029821: or rcx, rax
    rcx = v7680;

    // 0x181029824: or rcx, rsi
    rcx = v7626;

    // 0x18102982b: mov rax, rcx
    rax = v7694;

    // 0x181029831: add rdx, r8
    rdx = v7701;

    // 0x181029834: add rax, r9
    rax = v7534;

    // 0x181029858: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3614;

    // 0x181029875: add rax, rdx
    rax = v7764;

    // 0x181029898: add rcx, r14
    rcx = v7786;

    // 0x18102989b: add rdx, r14
    rdx = v7786;

    // 0x1810298a2: add rax, rcx
    rax = v7818;

    // 0x1810298a5: sub rdx, rcx
    rdx = v7810;

    // 0x1810298a8: mov r14, qword ptr [rbp - 0x40]
    r14 = v5962;

    // 0x1810298b0: add rdx, rax
    rdx = v7822;

    // 0x1810298c5: sub rax, r10
    rax = v7863;

    // 0x1810298c8: mov r8, qword ptr [rbp - 0x118]
    r8 = v4895;

    // 0x1810298cf: imul rax, r8
    rax = t125;

    // 0x1810298d3: add rax, r10
    rax = v7875;

    // 0x1810298d6: mov r9, qword ptr [rbp - 0x28]
    r9 = v6119;

    // 0x1810298da: or r9, rbx
    r9 = v7678;

    // 0x1810298dd: mov r10, rbx
    r10 = v7678;

    // 0x1810298e0: sub r15, rax
    r15 = t126;

    // 0x1810298e7: add r15, rax
    r15 = v7879;

    // 0x1810298f4: sub rax, r15
    rax = t127;

    // 0x1810298fb: add rax, r15
    rax = v7910;

    // 0x181029908: sub rcx, rax
    rcx = t128;

    // 0x18102990f: add rcx, rax
    rcx = v7932;

    // 0x181029924: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6170;

    // 0x181029928: imul rax, rsi
    rax = t129;

    // 0x181029936: imul rsi, rcx
    rsi = t130;

    // 0x181029944: add rdx, rsi
    rdx = t131;

    // 0x181029947: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3469;

    // 0x18102994e: add rsi, rdi
    rsi = t132;

    // 0x181029951: add rsi, qword ptr [rbp - 0x78]
    rsi = t133;

    // 0x181029959: sub rsi, rdx
    rsi = v8007;

    // 0x18102995c: mov rbx, rsi
    rbx = v8019;

    // 0x181029969: add rsi, rbx
    rsi = t134;

    // 0x18102996c: add rdx, rax
    rdx = v7977;

    // 0x18102996f: add rdx, rcx
    rdx = t135;

    // 0x181029976: add rdx, rsi
    rdx = v8047;

    // 0x181029981: mov rax, rdi
    rax = v7997;

    // 0x181029984: mov rsi, rdi
    rsi = v7997;

    // 0x181029987: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3653;

    // 0x18102998e: sub rax, rdx
    rax = v8078;

    // 0x18102999e: add rcx, qword ptr [rbp - 0x160]
    rcx = t136;

    // 0x1810299a5: imul rcx, r8
    rcx = t137;

    // 0x1810299a9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6446;

    // 0x1810299b0: sub rdi, rdx
    rdi = v8114;

    // 0x1810299b3: sub rdi, rcx
    rdi = t138;

    // 0x1810299c1: add rdx, rcx
    rdx = v8110;

    // 0x1810299c4: sub rax, rcx
    rax = t139;

    // 0x1810299c7: add rdx, rdi
    rdx = v8144;

    // 0x1810299ca: sub rax, rdi
    rax = v8152;

    // 0x1810299d7: add rcx, rax
    rcx = t140;

    // 0x1810299de: add rcx, rdx
    rcx = v8160;

    // 0x1810299e9: mov rdi, r11
    rdi = v7669;

    // 0x1810299fd: add rcx, rax
    rcx = v8215;

    // 0x181029a07: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3497;

    // 0x181029a18: add rsi, rdx
    rsi = v8235;

    // 0x181029a1f: sub rax, rcx
    rax = v8211;

    // 0x181029a22: mov rdx, rsi
    rdx = v8247;

    // 0x181029a25: add rdx, rcx
    rdx = v8267;

    // 0x181029a47: mov r9, qword ptr [rbp - 0x18]
    r9 = v5198;

    // 0x181029a4f: add rcx, rax
    rcx = v8279;

    // 0x181029a64: imul rax, r8
    rax = t141;

    // 0x181029a72: imul rdx, r8
    rdx = t142;

    // 0x181029a80: add rcx, rdx
    rcx = t143;

    // 0x181029a87: sub rdx, rcx
    rdx = v8339;

    // 0x181029a94: add rsi, rdx
    rsi = t144;

    // 0x181029a97: imul rsi, r10
    rsi = 0x0;

    // 0x181029a9b: sub rdx, rsi
    rdx = v8357;

    // 0x181029aa8: add rdi, rdx
    rdi = t145;

    // 0x181029aab: imul rdi, r9
    rdi = 0x0;

    // 0x181029aaf: sub rdx, rdi
    rdx = v8379;

    // 0x181029abc: add r8, rdx
    r8 = t146;

    // 0x181029abf: imul r8, qword ptr [rbp - 0x38]
    r8 = 0x0;

    // 0x181029ac4: sub rdx, r8
    rdx = v8401;

    // 0x181029ad1: add r9, rdx
    r9 = t147;

    // 0x181029ad4: imul r9, r13
    r9 = 0x0;

    // 0x181029ad8: sub rdx, r9
    rdx = v8423;

    // 0x181029ae5: add r10, rdx
    r10 = t148;

    // 0x181029ae8: imul r10, r14
    r10 = 0x0;

    // 0x181029aec: add rax, r11
    rax = t149;

    // 0x181029aef: add rax, rcx
    rax = v8467;

    // 0x181029af2: add rax, rsi
    rax = v8475;

    // 0x181029af5: add rax, rdi
    rax = v8483;

    // 0x181029af8: add rax, r8
    rax = v8491;

    // 0x181029afb: add rax, r9
    rax = v8499;

    // 0x181029afe: add rax, r10
    rax = v8507;

    // 0x181029b01: add rax, qword ptr [rbp - 0x10]
    rax = t150;

    // 0x181029b0f: add rcx, rax
    rcx = t151;

    // 0x181029b19: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x180409702: mov rbp, qword ptr [r12 + 0x1b8]
    rbp = v8312;

    // 0x18040970a: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t152;

    // 0x180409713: movups xmm1, xmmword ptr [r12 + 0x1a8]
    zmm1 = t153;

    // 0x1803f47e9: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1803f47ee;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t154;
    *(uint8_t*)0x7fff001fee4e = t155;
    *(uint8_t*)0x7fff001fee4d = t156;
    *(uint8_t*)0x7fff001fee4c = t157;
    *(uint8_t*)0x7fff001fee4b = t158;
    *(uint8_t*)0x7fff001fee4a = t159;
    *(uint8_t*)0x7fff001fee49 = t160;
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
    *(uint8_t*)0x7fff001fee7f = t161;
    *(uint8_t*)0x7fff001fee7e = t162;
    *(uint8_t*)0x7fff001fee7d = t163;
    *(uint8_t*)0x7fff001fee7c = t164;
    *(uint8_t*)0x7fff001fee7b = t165;
    *(uint8_t*)0x7fff001fee7a = t166;
    *(uint8_t*)0x7fff001fee79 = t167;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001feebf = t175;
    *(uint8_t*)0x7fff001feebe = t176;
    *(uint8_t*)0x7fff001feebd = t177;
    *(uint8_t*)0x7fff001feebc = t178;
    *(uint8_t*)0x7fff001feebb = t179;
    *(uint8_t*)0x7fff001feeba = t180;
    *(uint8_t*)0x7fff001feeb9 = t181;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t182;
    *(uint8_t*)0x7fff001feec6 = t183;
    *(uint8_t*)0x7fff001feec5 = t184;
    *(uint8_t*)0x7fff001feec4 = t185;
    *(uint8_t*)0x7fff001feec3 = t186;
    *(uint8_t*)0x7fff001feec2 = t187;
    *(uint8_t*)0x7fff001feec1 = t188;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t189;
    *(uint8_t*)0x7fff001feee6 = t190;
    *(uint8_t*)0x7fff001feee5 = t191;
    *(uint8_t*)0x7fff001feee4 = t192;
    *(uint8_t*)0x7fff001feee3 = t193;
    *(uint8_t*)0x7fff001feee2 = t194;
    *(uint8_t*)0x7fff001feee1 = t195;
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
    *(uint8_t*)0x7fff001feeff = t196;
    *(uint8_t*)0x7fff001feefe = t197;
    *(uint8_t*)0x7fff001feefd = t198;
    *(uint8_t*)0x7fff001feefc = t199;
    *(uint8_t*)0x7fff001feefb = t200;
    *(uint8_t*)0x7fff001feefa = t201;
    *(uint8_t*)0x7fff001feef9 = t202;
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
    *(uint8_t*)0x7fff001fef0f = t203;
    *(uint8_t*)0x7fff001fef0e = t204;
    *(uint8_t*)0x7fff001fef0d = t205;
    *(uint8_t*)0x7fff001fef0c = t206;
    *(uint8_t*)0x7fff001fef0b = t207;
    *(uint8_t*)0x7fff001fef0a = t208;
    *(uint8_t*)0x7fff001fef09 = t209;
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
    *(uint8_t*)0x7fff001fef37 = t210;
    *(uint8_t*)0x7fff001fef36 = t211;
    *(uint8_t*)0x7fff001fef35 = t212;
    *(uint8_t*)0x7fff001fef34 = t213;
    *(uint8_t*)0x7fff001fef33 = t214;
    *(uint8_t*)0x7fff001fef32 = t215;
    *(uint8_t*)0x7fff001fef31 = t216;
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
    *(uint8_t*)0x7fff001fef67 = t217;
    *(uint8_t*)0x7fff001fef66 = t218;
    *(uint8_t*)0x7fff001fef65 = t219;
    *(uint8_t*)0x7fff001fef64 = t220;
    *(uint8_t*)0x7fff001fef63 = t221;
    *(uint8_t*)0x7fff001fef62 = t222;
    *(uint8_t*)0x7fff001fef61 = t223;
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
    *(uint8_t*)0x7fff001fef7f = t224;
    *(uint8_t*)0x7fff001fef7e = t225;
    *(uint8_t*)0x7fff001fef7d = t226;
    *(uint8_t*)0x7fff001fef7c = t227;
    *(uint8_t*)0x7fff001fef7b = t228;
    *(uint8_t*)0x7fff001fef7a = t229;
    *(uint8_t*)0x7fff001fef79 = t230;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t231;
    *(uint8_t*)0x7fff001fefbe = t232;
    *(uint8_t*)0x7fff001fefbd = t233;
    *(uint8_t*)0x7fff001fefbc = t234;
    *(uint8_t*)0x7fff001fefbb = t235;
    *(uint8_t*)0x7fff001fefba = t236;
    *(uint8_t*)0x7fff001fefb9 = t237;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f47f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ccd1b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ccd1c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ccd1da: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1810287ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810287be: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t238;
    *(uint8_t*)0x7fff001fed56 = t239;
    *(uint8_t*)0x7fff001fed55 = t240;
    *(uint8_t*)0x7fff001fed54 = t241;
    *(uint8_t*)0x7fff001fed53 = t242;
    *(uint8_t*)0x7fff001fed52 = t243;
    *(uint8_t*)0x7fff001fed51 = t244;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1810287e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8df1bb4f6f3b87a6;

    // 0x1810287ed: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x18102881f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2901;

    // 0x18102883b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t245;
    *(uint8_t*)0x7fff001fecc6 = t246;
    *(uint8_t*)0x7fff001fecc5 = t247;
    *(uint8_t*)0x7fff001fecc4 = t248;
    *(uint8_t*)0x7fff001fecc3 = t249;
    *(uint8_t*)0x7fff001fecc2 = t250;
    *(uint8_t*)0x7fff001fecc1 = t251;
    *(uint64_t*)0x7fff001fecc0 = v2931;

    // 0x18102884c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7478b7fcc72a5d4b;

    // 0x18102884f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18102885f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7478b7fcc72a5d4c;

    // 0x181028865: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2981;

    // 0x181028871: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2994;

    // 0x181028878: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18102888c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x18102889a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3040;

    // 0x1810288ae: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3069;

    // 0x1810288ba: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3088;

    // 0x1810288d8: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x23;
    *(uint8_t*)0x7fff001fedde = 0x29;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0x5e;
    *(uint8_t*)0x7fff001feddb = 0x28;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0xef;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x181028957: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xa0;
    *(uint8_t*)0x7fff001fece6 = 0x9d;
    *(uint8_t*)0x7fff001fece5 = 0x2;
    *(uint8_t*)0x7fff001fece4 = 0x61;
    *(uint8_t*)0x7fff001fece3 = 0x23;
    *(uint8_t*)0x7fff001fece2 = 0xd6;
    *(uint8_t*)0x7fff001fece1 = 0xc1;
    *(uint64_t*)0x7fff001fece0 = v3278;

    // 0x181028962: mov dword ptr [rbp - 0xa0], r15d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x181028973: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3101;

    // 0x1810289a7: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3227;

    // 0x1810289c0: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xc8;
    *(uint8_t*)0x7fff001fecf6 = 0xa7;
    *(uint8_t*)0x7fff001fecf5 = 0xc4;
    *(uint8_t*)0x7fff001fecf4 = 0x2;
    *(uint8_t*)0x7fff001fecf3 = 0x2c;
    *(uint8_t*)0x7fff001fecf2 = 0xdc;
    *(uint8_t*)0x7fff001fecf1 = 0x89;
    *(uint64_t*)0x7fff001fecf0 = v3408;

    // 0x1810289cd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3426;

    // 0x1810289fc: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x70;
    *(uint8_t*)0x7fff001fed45 = 0xdd;
    *(uint8_t*)0x7fff001fed44 = 0xba;
    *(uint8_t*)0x7fff001fed43 = 0x93;
    *(uint8_t*)0x7fff001fed42 = 0xde;
    *(uint8_t*)0x7fff001fed41 = 0xfb;
    *(uint64_t*)0x7fff001fed40 = v3469;

    // 0x181028a0d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t252;
    *(uint8_t*)0x7fff001fedb6 = t253;
    *(uint8_t*)0x7fff001fedb5 = t254;
    *(uint8_t*)0x7fff001fedb4 = t255;
    *(uint8_t*)0x7fff001fedb3 = t256;
    *(uint8_t*)0x7fff001fedb2 = t257;
    *(uint8_t*)0x7fff001fedb1 = t258;
    *(uint64_t*)0x7fff001fedb0 = v3484;

    // 0x181028a16: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v3497;

    // 0x181028a22: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t259;
    *(uint8_t*)0x7fff001fed2e = t260;
    *(uint8_t*)0x7fff001fed2d = t261;
    *(uint8_t*)0x7fff001fed2c = t262;
    *(uint8_t*)0x7fff001fed2b = t263;
    *(uint8_t*)0x7fff001fed2a = t264;
    *(uint8_t*)0x7fff001fed29 = t265;
    *(uint64_t*)0x7fff001fed28 = v3510;

    // 0x181028a31: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t266;
    *(uint8_t*)0x7fff001fed66 = t267;
    *(uint8_t*)0x7fff001fed65 = t268;
    *(uint8_t*)0x7fff001fed64 = t269;
    *(uint8_t*)0x7fff001fed63 = t270;
    *(uint8_t*)0x7fff001fed62 = t271;
    *(uint8_t*)0x7fff001fed61 = t272;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x181028a40: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3536;

    // 0x181028a4f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t273;
    *(uint8_t*)0x7fff001fecfe = t274;
    *(uint8_t*)0x7fff001fecfd = t275;
    *(uint8_t*)0x7fff001fecfc = t276;
    *(uint8_t*)0x7fff001fecfb = t277;
    *(uint8_t*)0x7fff001fecfa = t278;
    *(uint8_t*)0x7fff001fecf9 = t279;
    *(uint64_t*)0x7fff001fecf8 = v3549;

    // 0x181028a5e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t280;
    *(uint8_t*)0x7fff001fecee = t281;
    *(uint8_t*)0x7fff001feced = t282;
    *(uint8_t*)0x7fff001fecec = t283;
    *(uint8_t*)0x7fff001feceb = t284;
    *(uint8_t*)0x7fff001fecea = t285;
    *(uint8_t*)0x7fff001fece9 = t286;
    *(uint64_t*)0x7fff001fece8 = v3562;

    // 0x181028a6d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v3575;

    // 0x181028a7c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t294;
    *(uint8_t*)0x7fff001fecde = t295;
    *(uint8_t*)0x7fff001fecdd = t296;
    *(uint8_t*)0x7fff001fecdc = t297;
    *(uint8_t*)0x7fff001fecdb = t298;
    *(uint8_t*)0x7fff001fecda = t299;
    *(uint8_t*)0x7fff001fecd9 = t300;
    *(uint64_t*)0x7fff001fecd8 = v3588;

    // 0x181028a8b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3601;

    // 0x181028a9a: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3614;

    // 0x181028aa9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x5;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0xac;
    *(uint8_t*)0x7fff001fedc4 = 0xbf;
    *(uint64_t*)0x7fff001fedc0 = v3627;

    // 0x181028ab5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3640;

    // 0x181028ac1: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3653;

    // 0x181028ad5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3668;

    // 0x181028b09: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xeb;
    *(uint8_t*)0x7fff001fed06 = 0x8;
    *(uint8_t*)0x7fff001fed05 = 0x1b;
    *(uint8_t*)0x7fff001fed04 = 0x6;
    *(uint8_t*)0x7fff001fed03 = 0x20;
    *(uint8_t*)0x7fff001fed02 = 0x55;
    *(uint8_t*)0x7fff001fed01 = 0x1a;
    *(uint64_t*)0x7fff001fed00 = v3737;

    // 0x181028b13: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x181028b62: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xb4;
    *(uint8_t*)0x7fff001fede6 = 0x3b;
    *(uint8_t*)0x7fff001fede5 = 0xe6;
    *(uint8_t*)0x7fff001fede4 = 0xb2;
    *(uint8_t*)0x7fff001fede3 = 0xa;
    *(uint8_t*)0x7fff001fede2 = 0x21;
    *(uint8_t*)0x7fff001fede1 = 0x77;
    *(uint64_t*)0x7fff001fede0 = v3831;

    // 0x181028b74: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3811;

    // 0x181028b8a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3899;

    // 0x181028b95: mov qword ptr [rdx + r8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3899;

    // 0x181028c1c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4057;

    // 0x181028c77: mov ecx, r9d
    *(bytes<0>*)<sym> = t301;

    // 0x181028cae: mov ecx, r9d
    *(bytes<0>*)<sym> = t302;

    // 0x181028ce3: mov ecx, r9d
    *(bytes<0>*)<sym> = t303;

    // 0x181028cf9: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4324;

    // 0x181028d00: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t304;
    *(uint8_t*)0x7fff001fecd6 = t305;
    *(uint8_t*)0x7fff001fecd5 = t306;
    *(uint8_t*)0x7fff001fecd4 = t307;
    *(uint8_t*)0x7fff001fecd3 = t308;
    *(uint8_t*)0x7fff001fecd2 = t309;
    *(uint8_t*)0x7fff001fecd1 = t310;
    *(uint64_t*)0x7fff001fecd0 = v4339;

    // 0x181028d25: cmp r11, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x181028d2c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4398;

    // 0x181028d3a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4411;

    // 0x181028d69: mov ecx, r9d
    *(bytes<0>*)<sym> = t312;

    // 0x181028d85: cmp r11, rcx
    *(bytes<0>*)<sym> = t313;

    // 0x181028d8c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4510;

    // 0x181028d97: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t314;
    *(uint8_t*)0x7fff001fee2f = t314;

    // 0x181028dc0: mov ecx, r9d
    *(bytes<0>*)<sym> = t315;

    // 0x181028dd0: mov esi, r15d
    *(bytes<0>*)<sym> = t316;

    // 0x181028de4: cmp r11, rcx
    *(bytes<0>*)<sym> = t317;

    // 0x181028deb: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4628;

    // 0x181028df5: mov r14d, edx
    *(bytes<0>*)<sym> = t318;

    // 0x181028df8: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t319;
    *(uint32_t*)0x7fff001fed98 = t318;

    // 0x181028ec8: movzx esi, sil
    *(bytes<0>*)<sym> = t320;
    *(bytes<0>*)<sym> = t321;

    // 0x181028ecc: and esi, r14d
    *(bytes<0>*)<sym> = t322;

    // 0x181028ecf: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t323;
    *(uint8_t*)0x7fff001fed1e = t324;
    *(uint8_t*)0x7fff001fed1d = t325;
    *(uint8_t*)0x7fff001fed1c = t326;
    *(uint8_t*)0x7fff001fed1b = t327;
    *(uint8_t*)0x7fff001fed1a = t328;
    *(uint8_t*)0x7fff001fed19 = t329;
    *(uint64_t*)0x7fff001fed18 = v4895;

    // 0x181028ee4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4921;

    // 0x181028f48: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4c6de4e5bcbba699;

    // 0x181028f72: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5082;

    // 0x181028f8f: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0x68;
    *(uint8_t*)0x7fff001fed15 = 0x91;
    *(uint8_t*)0x7fff001fed14 = 0xa4;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0xa2;
    *(uint8_t*)0x7fff001fed11 = 0x52;
    *(uint64_t*)0x7fff001fed10 = v5131;

    // 0x181028fbd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5198;

    // 0x181029028: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xc0;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0x86;
    *(uint8_t*)0x7fff001fedac = 0x4d;
    *(uint8_t*)0x7fff001fedab = 0x68;
    *(uint8_t*)0x7fff001fedaa = 0x8b;
    *(uint8_t*)0x7fff001feda9 = 0x84;
    *(uint64_t*)0x7fff001feda8 = v5306;

    // 0x18102903c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5335;

    // 0x181029047: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5348;

    // 0x1810290da: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5521;

    // 0x1810290f1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x92a8600f17de36de;

    // 0x1810290f7: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x181029148: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x27b999cf29b00b08;

    // 0x181029152: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5668;

    // 0x18102919c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5767dabaa5e6c795;

    // 0x1810291a6: mov dword ptr [rbp - 0x94], r8d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1810291f9: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x4c;
    *(uint8_t*)0x7fff001fedbe = 0x5c;
    *(uint8_t*)0x7fff001fedbd = 0x9f;
    *(uint8_t*)0x7fff001fedbc = 0x94;
    *(uint8_t*)0x7fff001fedbb = 0x34;
    *(uint8_t*)0x7fff001fedba = 0xdf;
    *(uint8_t*)0x7fff001fedb9 = 0xec;
    *(uint64_t*)0x7fff001fedb8 = v5856;

    // 0x181029244: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v5968;

    // 0x1810292a9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5962;

    // 0x1810292b0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t337;
    *(uint8_t*)0x7fff001fedce = t338;
    *(uint8_t*)0x7fff001fedcd = t339;
    *(uint8_t*)0x7fff001fedcc = t340;
    *(uint8_t*)0x7fff001fedcb = t341;
    *(uint8_t*)0x7fff001fedca = t342;
    *(uint8_t*)0x7fff001fedc9 = t343;
    *(uint64_t*)0x7fff001fedc8 = v6098;

    // 0x1810292bc: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6119;

    // 0x1810292f8: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t344;
    *(uint8_t*)0x7fff001fedb6 = t345;
    *(uint8_t*)0x7fff001fedb5 = t346;
    *(uint8_t*)0x7fff001fedb4 = t347;
    *(uint8_t*)0x7fff001fedb3 = t348;
    *(uint8_t*)0x7fff001fedb2 = t349;
    *(uint8_t*)0x7fff001fedb1 = t350;
    *(uint64_t*)0x7fff001fedb0 = v6170;

    // 0x1810293f6: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810293fd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8c9daeb;

    // 0x18102941e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6446;

    // 0x181029446: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029454: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181029460: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x69ca197;

    // 0x1810295c8: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t351;
    *(uint8_t*)0x7fff001fee46 = t352;
    *(uint8_t*)0x7fff001fee45 = t353;
    *(uint8_t*)0x7fff001fee44 = t354;
    *(uint8_t*)0x7fff001fee43 = t355;
    *(uint8_t*)0x7fff001fee42 = t356;
    *(uint8_t*)0x7fff001fee41 = t357;
    *(uint64_t*)0x7fff001fee40 = v7032;

    // 0x1810295d0: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t358;
    *(uint8_t*)0x7fff001fee7e = t359;
    *(uint8_t*)0x7fff001fee7d = t360;
    *(uint8_t*)0x7fff001fee7c = t361;
    *(uint8_t*)0x7fff001fee7b = t362;
    *(uint8_t*)0x7fff001fee7a = t363;
    *(uint8_t*)0x7fff001fee79 = t364;
    *(uint64_t*)0x7fff001fee78 = v7047;

    // 0x1810295d5: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t365;
    *(uint8_t*)0x7fff001feebe = t366;
    *(uint8_t*)0x7fff001feebd = t367;
    *(uint8_t*)0x7fff001feebc = t368;
    *(uint8_t*)0x7fff001feebb = t369;
    *(uint8_t*)0x7fff001feeba = t370;
    *(uint8_t*)0x7fff001feeb9 = t371;
    *(uint64_t*)0x7fff001feeb8 = v6310;

    // 0x1810295da: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t372;
    *(uint8_t*)0x7fff001feec6 = t373;
    *(uint8_t*)0x7fff001feec5 = t374;
    *(uint8_t*)0x7fff001feec4 = t375;
    *(uint8_t*)0x7fff001feec3 = t376;
    *(uint8_t*)0x7fff001feec2 = t377;
    *(uint8_t*)0x7fff001feec1 = t378;
    *(uint64_t*)0x7fff001feec0 = v6795;

    // 0x1810295e2: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6928;

    // 0x1810295ea: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t379;
    *(uint8_t*)0x7fff001feee6 = t380;
    *(uint8_t*)0x7fff001feee5 = t381;
    *(uint8_t*)0x7fff001feee4 = t382;
    *(uint8_t*)0x7fff001feee3 = t383;
    *(uint8_t*)0x7fff001feee2 = t384;
    *(uint8_t*)0x7fff001feee1 = t385;
    *(uint64_t*)0x7fff001feee0 = v6988;

    // 0x1810295f2: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t386;
    *(uint8_t*)0x7fff001feefe = t387;
    *(uint8_t*)0x7fff001feefd = t388;
    *(uint8_t*)0x7fff001feefc = t389;
    *(uint8_t*)0x7fff001feefb = t390;
    *(uint8_t*)0x7fff001feefa = t391;
    *(uint8_t*)0x7fff001feef9 = t392;
    *(uint64_t*)0x7fff001feef8 = v7008;

    // 0x181029628: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t393;
    *(uint8_t*)0x7fff001fef0e = t394;
    *(uint8_t*)0x7fff001fef0d = t395;
    *(uint8_t*)0x7fff001fef0c = t396;
    *(uint8_t*)0x7fff001fef0b = t397;
    *(uint8_t*)0x7fff001fef0a = t398;
    *(uint8_t*)0x7fff001fef09 = t399;
    *(uint64_t*)0x7fff001fef08 = v7149;

    // 0x181029675: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t400;
    *(uint8_t*)0x7fff001fef66 = t401;
    *(uint8_t*)0x7fff001fef65 = t402;
    *(uint8_t*)0x7fff001fef64 = t403;
    *(uint8_t*)0x7fff001fef63 = t404;
    *(uint8_t*)0x7fff001fef62 = t405;
    *(uint8_t*)0x7fff001fef61 = t406;
    *(uint64_t*)0x7fff001fef60 = v7210;

    // 0x1810296a6: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t407;
    *(uint8_t*)0x7fff001fef7e = t408;
    *(uint8_t*)0x7fff001fef7d = t409;
    *(uint8_t*)0x7fff001fef7c = t410;
    *(uint8_t*)0x7fff001fef7b = t411;
    *(uint8_t*)0x7fff001fef7a = t412;
    *(uint8_t*)0x7fff001fef79 = t413;
    *(uint64_t*)0x7fff001fef78 = v7269;

    // 0x1810296de: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7330;

    // 0x181029792: mov edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t318;

    // 0x18102979b: movzx edx, dl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x1810297a5: and esi, edx
    *(bytes<0>*)<sym> = t416;

    // 0x1810297c6: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v7435;

    // 0x18102983a: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7720;

    // 0x181029842: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7728;

    // 0x1810298b3: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v7844;

    // 0x181029912: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t424;
    *(uint8_t*)0x7fff001fefde = t425;
    *(uint8_t*)0x7fff001fefdd = t426;
    *(uint8_t*)0x7fff001fefdc = t427;
    *(uint8_t*)0x7fff001fefdb = t428;
    *(uint8_t*)0x7fff001fefda = t429;
    *(uint8_t*)0x7fff001fefd9 = t430;
    *(uint64_t*)0x7fff001fefd8 = v7954;

    // 0x181029979: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t431;
    *(uint8_t*)0x7fff001fefe6 = t432;
    *(uint8_t*)0x7fff001fefe5 = t433;
    *(uint8_t*)0x7fff001fefe4 = t434;
    *(uint8_t*)0x7fff001fefe3 = t435;
    *(uint8_t*)0x7fff001fefe2 = t436;
    *(uint8_t*)0x7fff001fefe1 = t437;
    *(uint64_t*)0x7fff001fefe0 = v8059;

    // 0x1810299e1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t438;
    *(uint8_t*)0x7fff001fefee = t439;
    *(uint8_t*)0x7fff001fefed = t440;
    *(uint8_t*)0x7fff001fefec = t441;
    *(uint8_t*)0x7fff001fefeb = t442;
    *(uint8_t*)0x7fff001fefea = t443;
    *(uint8_t*)0x7fff001fefe9 = t444;
    *(uint64_t*)0x7fff001fefe8 = v8190;

    // 0x181029a35: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x181029a52: mov qword ptr [r12 + 0x1b8], rcx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = v8312;

    // 0x18040970a: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t445;

    // 0x180409713: movups xmm1, xmmword ptr [r12 + 0x1a8]
    *(bytes<0>*)<sym> = t446;
```
