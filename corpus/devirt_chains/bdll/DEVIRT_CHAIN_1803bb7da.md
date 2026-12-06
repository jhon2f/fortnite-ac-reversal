# Devirtualized pseudocode — chain bdll_1803bb7da

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb7da` |
| seed | `0xa4b1746ad86036cf` |
| insns_emulated | `3742` |
| expected_insns | `1031` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c56190e9af65eb0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1004 |
| raw mem_writes | 6568 |
| stmts after lifting | 2442 |
| constant-only writes before fold | 1435 |
| constant-only writes after fold  | 1435 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 747 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff120
   rcx = 0x7fff001ff120
   rdx = 0x7fff001fed68
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feb88
   rip = 0x9c56190e9af65eb2
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2794)
    t2 = zext<?>(v2808)
    t3 = (v2840 * v2809)
    t4 = (v2900 - v2842)
    t5 = (v2942 + v2842)
    t6 = (v2950 + v2927)
    t7 = (v3026 + v3007)
    t8 = (v2977 ^ v2053)
    t9 = concat(extract<63:8>(v2050), 0x1)
   t10 = zext<?>(v3356)
   t11 = concat(extract<63:8>(v3357), 0x1)
   t12 = (v3467 * v2809)
   t13 = (v3491 - v3475)
   t14 = (v3535 - v3475)
   t15 = (v3543 - v3503)
   t16 = (v3559 + v3551)
   t17 = (v3475 + v3489)
   t18 = (v3569 + v3503)
   t19 = (v3493 - v3503)
   t20 = (v3638 * v2809)
   t21 = (v3960 - v3956)
   t22 = (v3956 + v3976)
   t23 = (v3978 + v3972)
   t24 = (v4252 - v3956)
   t25 = (v4260 - v3972)
   t26 = (v4313 + v4309)
   t27 = (v3962 - v3972)
   t28 = (v4386 * v4411)
   t29 = (v4417 + v4413)
   t30 = (v3481 - v4413)
   t31 = (v4403 - v4413)
   t32 = (v4435 - v4445)
   t33 = (v4457 + v4449)
   t34 = (v4467 + v4445)
   t35 = (v4427 - v4445)
   t36 = (v4522 - v4524)
   t37 = (v4543 - v4536)
   t38 = (v4553 + v4545)
   t39 = concat(extract<63:8>(v4545), 0x0)
   t40 = (v4536 + v4524)
   t41 = (v4773 - v4766)
   t42 = (v4783 + v4775)
   t43 = (v4766 + v4524)
   t44 = zext<?>(v5188)
   t45 = (v5271 * v5258)
   t46 = (v5327 * v5189)
   t47 = (v5339 + v5335)
   t48 = (v5335 - v5349)
   t49 = (v5646 + v5758)
   t50 = (v5797 + v5789)
   t51 = (v6114 + v6106)
   t52 = (v6126 ^ v6124)
   t53 = (v6128 * v6124)
   t54 = (v6139 >> 0x3c)
   t55 = (v6148 >> 0x20)
   t56 = (v6150 >> (zext<64>(extract<7:0>(v6141)) & 0x3f))
   t57 = (v6157 ^ v6135)
   t58 = (v6173 ^ v6171)
   t59 = (v6175 * v6171)
   t60 = (v6186 >> 0x3c)
   t61 = (v6195 >> 0x20)
   t62 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
   t63 = (v6164 * v6124)
   t64 = (v6204 ^ v6182)
   t65 = (v6215 * v6171)
   t66 = (v6222 ^ v6211)
   t67 = (v6235 ^ v6233)
   t68 = (v6237 * v6233)
   t69 = (v6248 >> 0x3c)
   t70 = (v6257 >> 0x20)
   t71 = (v6259 >> (zext<64>(extract<7:0>(v6250)) & 0x3f))
   t72 = (v6273 ^ v6226)
   t73 = (v6266 ^ v6244)
   t74 = (v6282 * v6233)
   t75 = (v6289 ^ v6211)
   t76 = (v6300 ^ v6293)
   t77 = (v6302 | v6275)
   t78 = (v6318 ^ v6316)
   t79 = (v6322 * v6316)
   t80 = (v6333 >> 0x3c)
   t81 = (v6342 >> 0x20)
   t82 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
   t83 = (v6351 ^ v6329)
   t84 = (v6358 * v6316)
   t85 = (v6365 ^ v6211)
   t86 = (v6376 ^ v6369)
   t87 = (v6378 | v6309)
   t88 = concat(0x0, ((v6427 == 1) ? 0x1 : 0x0))
   t89 = (v6433 ^ v6431)
   t90 = (v6435 * v6431)
   t91 = (v6446 >> 0x3c)
   t92 = (v6455 >> 0x20)
   t93 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
   t94 = (v6464 ^ v6442)
   t95 = (v6471 * v6431)
   t96 = (v6478 ^ v6211)
   t97 = (v5789 + v6482)
   t98 = (v6524 + v6516)
   t99 = (v5273 + v3123)
  t100 = (v6534 + v5349)
  t101 = (v6574 + v6566)
  t102 = concat(extract<63:8>(v6597), 0x1)
  t103 = (v6657 - v6659)
  t104 = (v6669 - v6671)
  t105 = (v6673 * v6681)
  t106 = (v6671 + v6683)
  t107 = (v6704 - v6696)
  t108 = -(v6696)
  t109 = (v6720 - v6714)
  t110 = (v6804 - v6696)
  t111 = (v6806 + v4231)
  t112 = (v6814 - v6714)
  t113 = (v6683 + v6714)
  t114 = (v6714 + v6696)
  t115 = -(v6874)
  t116 = -(v6933)
  t117 = (v6935 * v6681)
  t118 = (v6919 - v6933)
  t119 = (v6943 + v6933)
  t120 = (v6949 - v6943)
  t121 = -(v6957)
  t122 = (v6957 + v6967)
  t123 = (v6973 - v6967)
  t124 = (v6967 + v6943)
  t125 = -(v7019)
  t126 = -(v7049)
  t127 = (v7051 * v6947)
  t128 = (v7049 + v7059)
  t129 = (v7082 - v7063)
  t130 = (v7084 + v7075)
  t131 = (v7100 - v7063)
  t132 = (v7092 - v7112)
  t133 = (v7126 + v7124)
  t134 = (v7059 + v7112)
  t135 = (v7112 + v7110)
  t136 = -(v7156)
  t137 = concat(extract<63:8>(v7124), 0x1)
  t138 = concat(extract<63:8>(v7233), 0x1)
  t139 = (v7799 + v6482)
  t140 = (v7838 * v7422)
  t141 = (v7830 * v7422)
  t142 = (v7848 + v7844)
  t143 = (v7844 - v7858)
  t144 = (v7870 + v7862)
  t145 = (v7892 + v7884)
  t146 = (v7914 + v7906)
  t147 = (v7938 + v7936)
  t148 = (v7840 + v3149)
  t149 = (v7952 + v7858)
  t150 = (v7994 + v6597)
  t151 = (v8012 + v8010)
  t152 = (v8240 * v8238)
  t153 = (v8246 >> 0x20)
  t154 = (v8255 >> 0x3c)
  t155 = (v8248 >> (zext<64>(extract<7:0>(v8257)) & 0x3f))
  t156 = (v8264 ^ v8242)
  t157 = (v8271 * v8238)
  t158 = (v8278 ^ v8234)
  t159 = (v8289 * v8282)
  t160 = (v8295 ^ v8291)
  t161 = (v8324 * v8282)
  t162 = (v8330 ^ v8234)
  t163 = (v8332 ^ v8326)
  t164 = (v8346 * v8282)
  t165 = (v8352 - v8348)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2050)
  t174 = extract<55:48>(v2050)
  t175 = extract<47:40>(v2050)
  t176 = extract<39:32>(v2050)
  t177 = extract<31:24>(v2050)
  t178 = extract<23:16>(v2050)
  t179 = extract<15:8>(v2050)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2049)
  t195 = extract<55:48>(v2049)
  t196 = extract<47:40>(v2049)
  t197 = extract<39:32>(v2049)
  t198 = extract<31:24>(v2049)
  t199 = extract<23:16>(v2049)
  t200 = extract<15:8>(v2049)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2051)
  t216 = extract<55:48>(v2051)
  t217 = extract<47:40>(v2051)
  t218 = extract<39:32>(v2051)
  t219 = extract<31:24>(v2051)
  t220 = extract<23:16>(v2051)
  t221 = extract<15:8>(v2051)
  t222 = extract<63:56>(v2247)
  t223 = extract<55:48>(v2247)
  t224 = extract<47:40>(v2247)
  t225 = extract<39:32>(v2247)
  t226 = extract<31:24>(v2247)
  t227 = extract<23:16>(v2247)
  t228 = extract<15:8>(v2247)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<31:0>(v2057)
  t251 = (v2794 >> 0x1f)
  t252 = extract<63:56>(v2809)
  t253 = extract<55:48>(v2809)
  t254 = extract<47:40>(v2809)
  t255 = extract<39:32>(v2809)
  t256 = extract<31:24>(v2808)
  t257 = extract<23:16>(v2808)
  t258 = extract<15:8>(v2808)
  t259 = extract<63:56>(v3028)
  t260 = extract<55:48>(v3028)
  t261 = extract<47:40>(v3028)
  t262 = extract<39:32>(v3028)
  t263 = extract<31:24>(v3028)
  t264 = extract<23:16>(v3028)
  t265 = extract<15:8>(v3028)
  t266 = extract<63:56>(v3047)
  t267 = extract<55:48>(v3047)
  t268 = extract<47:40>(v3047)
  t269 = extract<39:32>(v3047)
  t270 = extract<31:24>(v3047)
  t271 = extract<23:16>(v3047)
  t272 = extract<15:8>(v3047)
  t273 = extract<63:56>(v3136)
  t274 = extract<55:48>(v3136)
  t275 = extract<47:40>(v3136)
  t276 = extract<39:32>(v3136)
  t277 = extract<31:24>(v3136)
  t278 = extract<23:16>(v3136)
  t279 = extract<15:8>(v3136)
  t280 = extract<63:56>(v3162)
  t281 = extract<55:48>(v3162)
  t282 = extract<47:40>(v3162)
  t283 = extract<39:32>(v3162)
  t284 = extract<31:24>(v3162)
  t285 = extract<23:16>(v3162)
  t286 = extract<15:8>(v3162)
  t287 = extract<63:56>(v3175)
  t288 = extract<55:48>(v3175)
  t289 = extract<47:40>(v3175)
  t290 = extract<39:32>(v3175)
  t291 = extract<31:24>(v3175)
  t292 = extract<23:16>(v3175)
  t293 = extract<15:8>(v3175)
  t294 = extract<63:56>(v3188)
  t295 = extract<55:48>(v3188)
  t296 = extract<47:40>(v3188)
  t297 = extract<39:32>(v3188)
  t298 = extract<31:24>(v3188)
  t299 = extract<23:16>(v3188)
  t300 = extract<15:8>(v3188)
  t301 = extract<63:56>(v3201)
  t302 = extract<55:48>(v3201)
  t303 = extract<47:40>(v3201)
  t304 = extract<39:32>(v3201)
  t305 = extract<31:24>(v3201)
  t306 = extract<23:16>(v3201)
  t307 = extract<15:8>(v3201)
  t308 = extract<63:56>(v3214)
  t309 = extract<55:48>(v3214)
  t310 = extract<47:40>(v3214)
  t311 = extract<39:32>(v3214)
  t312 = extract<31:24>(v3214)
  t313 = extract<23:16>(v3214)
  t314 = extract<15:8>(v3214)
  t315 = extract<63:56>(v3227)
  t316 = extract<55:48>(v3227)
  t317 = extract<47:40>(v3227)
  t318 = extract<39:32>(v3227)
  t319 = extract<31:24>(v3227)
  t320 = extract<23:16>(v3227)
  t321 = extract<15:8>(v3227)
  t322 = extract<31:0>(v3330)
  t323 = extract<63:56>(v4751)
  t324 = extract<55:48>(v4751)
  t325 = extract<47:40>(v4751)
  t326 = extract<39:32>(v4751)
  t327 = extract<31:24>(v4751)
  t328 = extract<23:16>(v4751)
  t329 = extract<15:8>(v4751)
  t330 = (0x1 & v2808)
  t331 = extract<63:56>(v5189)
  t332 = extract<55:48>(v5189)
  t333 = extract<47:40>(v5189)
  t334 = extract<39:32>(v5189)
  t335 = extract<31:24>(v5188)
  t336 = extract<23:16>(v5188)
  t337 = extract<15:8>(v5188)
  t338 = extract<63:56>(v5349)
  t339 = extract<55:48>(v5349)
  t340 = extract<47:40>(v5349)
  t341 = extract<39:32>(v5349)
  t342 = extract<31:24>(v5349)
  t343 = extract<23:16>(v5349)
  t344 = extract<15:8>(v5349)
  t345 = extract<63:56>(v6482)
  t346 = extract<55:48>(v6482)
  t347 = extract<47:40>(v6482)
  t348 = extract<39:32>(v6482)
  t349 = extract<31:24>(v6482)
  t350 = extract<23:16>(v6482)
  t351 = extract<15:8>(v6482)
  t352 = extract<63:56>(v6597)
  t353 = extract<55:48>(v6597)
  t354 = extract<47:40>(v6597)
  t355 = extract<39:32>(v6597)
  t356 = extract<31:24>(v6597)
  t357 = extract<23:16>(v6597)
  t358 = extract<15:8>(v6597)
  t359 = extract<63:56>(v7233)
  t360 = extract<55:48>(v7233)
  t361 = extract<47:40>(v7233)
  t362 = extract<39:32>(v7233)
  t363 = extract<31:24>(v7233)
  t364 = extract<23:16>(v7233)
  t365 = extract<15:8>(v7233)
  t366 = extract<63:56>(v6911)
  t367 = extract<55:48>(v6911)
  t368 = extract<47:40>(v6911)
  t369 = extract<39:32>(v6911)
  t370 = extract<31:24>(v6911)
  t371 = extract<23:16>(v6911)
  t372 = extract<15:8>(v6911)
  t373 = extract<63:56>(v7039)
  t374 = extract<55:48>(v7039)
  t375 = extract<47:40>(v7039)
  t376 = extract<39:32>(v7039)
  t377 = extract<31:24>(v7039)
  t378 = extract<23:16>(v7039)
  t379 = extract<15:8>(v7039)
  t380 = extract<63:56>(v7184)
  t381 = extract<55:48>(v7184)
  t382 = extract<47:40>(v7184)
  t383 = extract<39:32>(v7184)
  t384 = extract<31:24>(v7184)
  t385 = extract<23:16>(v7184)
  t386 = extract<15:8>(v7184)
  t387 = extract<63:56>(v7336)
  t388 = extract<55:48>(v7336)
  t389 = extract<47:40>(v7336)
  t390 = extract<39:32>(v7336)
  t391 = extract<31:24>(v7336)
  t392 = extract<23:16>(v7336)
  t393 = extract<15:8>(v7336)
  t394 = extract<63:56>(v7371)
  t395 = extract<55:48>(v7371)
  t396 = extract<47:40>(v7371)
  t397 = extract<39:32>(v7371)
  t398 = extract<31:24>(v7371)
  t399 = extract<23:16>(v7371)
  t400 = extract<15:8>(v7371)
  t401 = extract<63:56>(v7462)
  t402 = extract<55:48>(v7462)
  t403 = extract<47:40>(v7462)
  t404 = extract<39:32>(v7462)
  t405 = extract<31:24>(v7462)
  t406 = extract<23:16>(v7462)
  t407 = extract<15:8>(v7462)
  t408 = extract<63:56>(v7807)
  t409 = extract<55:48>(v7807)
  t410 = extract<47:40>(v7807)
  t411 = extract<39:32>(v7807)
  t412 = extract<31:24>(v7807)
  t413 = extract<23:16>(v7807)
  t414 = extract<15:8>(v7807)
  t415 = extract<63:56>(v8072)
  t416 = extract<55:48>(v8072)
  t417 = extract<47:40>(v8072)
  t418 = extract<39:32>(v8072)
  t419 = extract<31:24>(v8072)
  t420 = extract<23:16>(v8072)
  t421 = extract<15:8>(v8072)
  t422 = extract<63:56>(v8076)
  t423 = extract<55:48>(v8076)
  t424 = extract<47:40>(v8076)
  t425 = extract<39:32>(v8076)
  t426 = extract<31:24>(v8076)
  t427 = extract<23:16>(v8076)
  t428 = extract<15:8>(v8076)
  t429 = extract<63:56>(v8096)
  t430 = extract<55:48>(v8096)
  t431 = extract<47:40>(v8096)
  t432 = extract<39:32>(v8096)
  t433 = extract<31:24>(v8096)
  t434 = extract<23:16>(v8096)
  t435 = extract<15:8>(v8096)
  t436 = extract<63:56>(v8092)
  t437 = extract<55:48>(v8092)
  t438 = extract<47:40>(v8092)
  t439 = extract<39:32>(v8092)
  t440 = extract<31:24>(v8092)
  t441 = extract<23:16>(v8092)
  t442 = extract<15:8>(v8092)
  t443 = extract<63:56>(v8106)
  t444 = extract<55:48>(v8106)
  t445 = extract<47:40>(v8106)
  t446 = extract<39:32>(v8106)
  t447 = extract<31:24>(v8106)
  t448 = extract<23:16>(v8106)
  t449 = extract<15:8>(v8106)
  t450 = extract<63:56>(v8084)
  t451 = extract<55:48>(v8084)
  t452 = extract<47:40>(v8084)
  t453 = extract<39:32>(v8084)
  t454 = extract<31:24>(v8084)
  t455 = extract<23:16>(v8084)
  t456 = extract<15:8>(v8084)
  t457 = extract<63:56>(v8297)
  t458 = extract<55:48>(v8297)
  t459 = extract<47:40>(v8297)
  t460 = extract<39:32>(v8297)
  t461 = extract<31:24>(v8297)
  t462 = extract<23:16>(v8297)
  t463 = extract<15:8>(v8297)
  t464 = -(v8297)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c5d20a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180632fc1: mov rbp, rsp
    rbp = v2770;

    // 0x180632fcb: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180632fd3: mov r14d, dword ptr [r12 + 0x178]
    r14 = t1;

    // 0x180632fdb: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180632ff0: shr r14d, 0x1f
    r14 = t2;

    // 0x180632ffb: mov r13, rax
    r13 = v2816;

    // 0x180632ffe: mov r15, rax
    r15 = v2816;

    // 0x180633015: imul rdx, r14
    rdx = t3;

    // 0x180633053: sub rax, rdx
    rax = t4;

    // 0x180633056: imul rax, r9
    rax = v2919;

    // 0x180633061: add rcx, rdx
    rcx = t5;

    // 0x180633064: add rcx, rax
    rcx = t6;

    // 0x1806330a3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806330a8: add rax, rdi
    rax = t7;

    // 0x1806330b2: xor rdx, qword ptr [r12 + 0x138]
    rdx = t8;

    // 0x1806330f8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180633103: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18063310f: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18063311b: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180633127: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180633136: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180633145: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180633154: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180633160: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18063318d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1806331d8: setb r8b
    r8 = t9;

    // 0x1806331e0: mov rax, r11
    rax = v2892;

    // 0x1806331f3: mov eax, r8d
    rax = t10;

    // 0x1806331fd: or al, sil
    rax = t11;

    // 0x180633203: imul rcx, rax
    rcx = v3348;

    // 0x180633229: mov rdx, r15
    rdx = v2820;

    // 0x18063323f: mov r15, rdi
    r15 = v3427;

    // 0x180633253: imul rcx, r14
    rcx = t12;

    // 0x180633261: mov r8, rdx
    r8 = v3425;

    // 0x180633264: mov rax, r14
    rax = v3481;

    // 0x180633267: sub rax, rcx
    rax = t13;

    // 0x18063326a: mov rdx, rax
    rdx = v3493;

    // 0x18063326d: imul rdx, r9
    rdx = v3501;

    // 0x180633288: sub rdi, rcx
    rdi = t14;

    // 0x18063328b: sub rdi, rdx
    rdi = t15;

    // 0x180633298: add r9, rdi
    r9 = t16;

    // 0x18063329b: add rcx, r8
    rcx = t17;

    // 0x18063329e: add rcx, rdx
    rcx = t18;

    // 0x1806332a1: sub rax, rdx
    rax = t19;

    // 0x1806332a9: add rcx, r9
    rcx = v3577;

    // 0x1806332ac: sub rax, r9
    rax = v3585;

    // 0x1806332ec: mov r15, r10
    r15 = v2797;

    // 0x1806332fc: mov rdi, r11
    rdi = v3617;

    // 0x1806332ff: xor rdi, rax
    rdi = v3687;

    // 0x180633306: mov rcx, rdi
    rcx = v3698;

    // 0x18063330d: mov rdx, rdi
    rdx = v3698;

    // 0x180633335: mov rdi, r11
    rdi = v3617;

    // 0x180633338: xor rdi, rax
    rdi = v3748;

    // 0x18063333f: mov rcx, rdi
    rcx = v3759;

    // 0x180633346: mov rsi, rdi
    rsi = v3759;

    // 0x180633371: mov r13, r11
    r13 = v3617;

    // 0x180633374: xor r13, rax
    r13 = v3815;

    // 0x18063337b: mov rcx, r13
    rcx = v3826;

    // 0x180633382: mov rdx, r13
    rdx = v3826;

    // 0x1806333a0: mov rax, r11
    rax = v3617;

    // 0x1806333a3: xor rax, r8
    rax = v3873;

    // 0x1806333aa: mov rcx, rax
    rcx = v3884;

    // 0x1806333b1: mov r13, rax
    r13 = v3884;

    // 0x1806333e2: imul rbx, qword ptr [rbp - 0x30]
    rbx = t20;

    // 0x1806333e7: mov r13, r14
    r13 = v3481;

    // 0x1806333ea: sub r13, rbx
    r13 = t21;

    // 0x1806333ed: mov r9, r13
    r9 = v3962;

    // 0x1806333f0: imul r9, qword ptr [rbp - 0x28]
    r9 = v3970;

    // 0x1806333fc: lea r10, [rbx + rdx]
    r10 = t22;

    // 0x180633400: add r10, r9
    r10 = t23;

    // 0x18063340a: mov rdi, r11
    rdi = v3617;

    // 0x180633411: mov rcx, r11
    rcx = v3617;

    // 0x1806334a3: mov r8, qword ptr [rbp - 0x10]
    r8 = v3516;

    // 0x1806334aa: sub rax, rbx
    rax = t24;

    // 0x1806334c1: imul r12, rcx
    r12 = v3729;

    // 0x1806334c5: sub rax, r9
    rax = t25;

    // 0x1806334c8: add rax, r12
    rax = t26;

    // 0x1806334cb: sub r13, r9
    r13 = t27;

    // 0x1806334ce: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3110;

    // 0x1806334d6: add r10, rax
    r10 = v3980;

    // 0x1806334d9: sub r13, rax
    r13 = v4329;

    // 0x1806334dc: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3091;

    // 0x18063351a: mov r12, qword ptr [rbp - 0x30]
    r12 = v2809;

    // 0x18063351e: imul rcx, r12
    rcx = t28;

    // 0x180633529: add r8, rcx
    r8 = t29;

    // 0x18063352c: sub r14, rcx
    r14 = t30;

    // 0x18063352f: sub rax, rcx
    rax = t31;

    // 0x180633532: mov rcx, r14
    rcx = v4427;

    // 0x180633535: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4443;

    // 0x18063353a: sub rax, rcx
    rax = t32;

    // 0x180633547: add rdx, rax
    rdx = t33;

    // 0x18063354a: mov rax, r8
    rax = v4419;

    // 0x18063354d: add rax, rcx
    rax = t34;

    // 0x180633550: sub r14, rcx
    r14 = t35;

    // 0x180633557: add rax, rdx
    rax = v4469;

    // 0x18063355a: sub r14, rdx
    r14 = v4477;

    // 0x180633570: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3188;

    // 0x180633577: sub r11, rbx
    r11 = t36;

    // 0x180633587: mov rax, r11
    rax = v4526;

    // 0x18063358a: sub rax, rcx
    rax = t37;

    // 0x180633597: add rdx, rax
    rdx = t38;

    // 0x18063359a: mov al, byte ptr [rbp - 0x68]
    rax = t39;

    // 0x18063359d: or al, dil
    rax = t39;

    // 0x1806335a7: add rcx, rbx
    rcx = t40;

    // 0x1806335aa: add rcx, rdx
    rcx = v4578;

    // 0x1806335b7: mov r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x1806335cc: mov rdx, rax
    rdx = v4572;

    // 0x1806335eb: mov r9, qword ptr [rbp - 0x38]
    r9 = v2892;

    // 0x1806335ef: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3007;

    // 0x180633623: add rsi, rdi
    rsi = v4714;

    // 0x180633635: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3214;

    // 0x18063364a: mov rdx, r11
    rdx = v4526;

    // 0x18063364d: sub rdx, r9
    rdx = t41;

    // 0x18063365a: add rcx, rdx
    rcx = t42;

    // 0x180633661: add r9, rbx
    r9 = t43;

    // 0x180633664: add r9, rcx
    r9 = v4797;

    // 0x18063368f: mov rdi, r10
    rdi = v4365;

    // 0x180633692: xor rdi, rdx
    rdi = v4843;

    // 0x180633699: mov rcx, rdi
    rcx = v4854;

    // 0x1806336a0: mov rax, rdi
    rax = v4854;

    // 0x1806336b4: mov r11, r10
    r11 = v4365;

    // 0x1806336b7: xor r11, r8
    r11 = v4883;

    // 0x1806336be: mov rcx, r11
    rcx = v4894;

    // 0x1806336c5: mov rbx, r11
    rbx = v4894;

    // 0x1806336fb: mov r8, r10
    r8 = v4365;

    // 0x1806336fe: xor r8, rdi
    r8 = v4961;

    // 0x180633705: mov rcx, r8
    rcx = v4983;

    // 0x18063370c: mov r11, r8
    r11 = v4983;

    // 0x180633737: mov r11, r10
    r11 = v4365;

    // 0x18063373a: xor r11, r8
    r11 = v5039;

    // 0x180633741: mov rcx, r11
    rcx = v5050;

    // 0x180633748: mov rbx, r11
    rbx = v5050;

    // 0x18063378f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3266;

    // 0x180633793: mov rdi, rsi
    rdi = v5148;

    // 0x180633796: xor rdi, rdx
    rdi = v5146;

    // 0x18063379d: mov rcx, rdi
    rcx = v5159;

    // 0x1806337a4: mov r8, rdi
    r8 = v5159;

    // 0x1806337ae: and eax, r12d
    rax = t44;

    // 0x1806337c2: mov r11, rsi
    r11 = v5148;

    // 0x1806337c5: xor r11, rdx
    r11 = v5207;

    // 0x1806337cc: mov rcx, r11
    rcx = v5218;

    // 0x1806337d3: mov rdi, r11
    rdi = v5218;

    // 0x1806337f2: mov r14, rax
    r14 = v5189;

    // 0x1806337f5: imul r14, rcx
    r14 = t45;

    // 0x1806337f9: mov rdx, r15
    rdx = v3677;

    // 0x180633808: mov r11, qword ptr [rbp - 0x28]
    r11 = v2888;

    // 0x180633826: imul r10, rax
    r10 = t46;

    // 0x180633834: add r15, r10
    r15 = t47;

    // 0x180633837: imul r15, rdx
    r15 = v5341;

    // 0x18063385d: mov rax, rsi
    rax = v5148;

    // 0x180633860: xor rax, r8
    rax = v5384;

    // 0x180633867: mov rcx, rax
    rcx = v5395;

    // 0x18063386e: mov r12, rax
    r12 = v5395;

    // 0x1806338a3: mov rbx, rsi
    rbx = v5148;

    // 0x1806338a6: xor rbx, r8
    rbx = v5464;

    // 0x1806338ad: mov rcx, rbx
    rcx = v5475;

    // 0x1806338b4: mov r12, rbx
    r12 = v5475;

    // 0x1806338c8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4824;

    // 0x1806338d7: mov rcx, r11
    rcx = v5303;

    // 0x1806338fd: mov r11, rdx
    r11 = v5566;

    // 0x18063390e: mov rdx, rsi
    rdx = v5148;

    // 0x180633911: xor rdx, rax
    rdx = v5586;

    // 0x180633918: mov rcx, rdx
    rcx = v5597;

    // 0x18063391f: mov rsi, rdx
    rsi = v5597;

    // 0x18063394a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3412;

    // 0x180633951: mov rbx, r8
    rbx = v5656;

    // 0x180633954: xor rbx, rdi
    rbx = v5654;

    // 0x18063395b: mov rcx, rbx
    rcx = v5667;

    // 0x180633962: mov r9, rbx
    r9 = v5667;

    // 0x180633976: mov r12, r8
    r12 = v5656;

    // 0x180633979: xor r12, rax
    r12 = v5696;

    // 0x180633980: mov rcx, r12
    rcx = v5707;

    // 0x180633987: mov rsi, r12
    rsi = v5707;

    // 0x18063399f: sub r10, r15
    r10 = t48;

    // 0x1806339a2: add rdx, r10
    rdx = t49;

    // 0x1806339ad: sub r10, rdx
    r10 = v5758;

    // 0x1806339ba: add r15, r10
    r15 = t50;

    // 0x1806339bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3110;

    // 0x1806339ef: mov r9, r8
    r9 = v5656;

    // 0x1806339f2: xor r9, rax
    r9 = v5851;

    // 0x1806339f9: mov rcx, r9
    rcx = v5862;

    // 0x180633a00: mov r12, r9
    r12 = v5862;

    // 0x180633a0a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3188;

    // 0x180633a11: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4627;

    // 0x180633a4a: xor r8, rax
    r8 = v5944;

    // 0x180633a51: mov rcx, r8
    rcx = v5953;

    // 0x180633a58: mov r12, r8
    r12 = v5953;

    // 0x180633aa4: or rax, rcx
    rax = v6069;

    // 0x180633aaf: mov rax, r10
    rax = v5789;

    // 0x180633ab2: sub rax, r15
    rax = v6104;

    // 0x180633abf: add rsi, rax
    rsi = t51;

    // 0x180633acc: mov rbx, rdi
    rbx = v5891;

    // 0x180633acf: xor rbx, r9
    rbx = t52;

    // 0x180633ad2: imul rbx, r9
    rbx = t53;

    // 0x180633ad6: mov rcx, rbx
    rcx = v6135;

    // 0x180633ad9: shr rcx, 0x3c
    rcx = t54;

    // 0x180633add: mov rax, rbx
    rax = v6135;

    // 0x180633ae0: shr rax, 0x20
    rax = t55;

    // 0x180633ae4: shr rax, cl
    rax = t56;

    // 0x180633ae7: xor rax, rbx
    rax = t57;

    // 0x180633af4: mov r13, rdi
    r13 = v5891;

    // 0x180633af7: xor r13, r12
    r13 = t58;

    // 0x180633afa: imul r13, r12
    r13 = t59;

    // 0x180633afe: mov rcx, r13
    rcx = v6182;

    // 0x180633b01: shr rcx, 0x3c
    rcx = t60;

    // 0x180633b05: mov rbx, r13
    rbx = v6182;

    // 0x180633b08: shr rbx, 0x20
    rbx = t61;

    // 0x180633b0c: shr rbx, cl
    rbx = t62;

    // 0x180633b0f: imul rax, r9
    rax = t63;

    // 0x180633b13: xor rbx, r13
    rbx = t64;

    // 0x180633b16: imul rbx, r12
    rbx = t65;

    // 0x180633b1a: xor rbx, rax
    rbx = t66;

    // 0x180633b27: mov r12, rdi
    r12 = v5891;

    // 0x180633b2a: xor r12, r9
    r12 = t67;

    // 0x180633b2d: imul r12, r9
    r12 = t68;

    // 0x180633b31: mov rcx, r12
    rcx = v6244;

    // 0x180633b34: shr rcx, 0x3c
    rcx = t69;

    // 0x180633b38: mov r13, r12
    r13 = v6244;

    // 0x180633b3b: shr r13, 0x20
    r13 = t70;

    // 0x180633b3f: shr r13, cl
    r13 = t71;

    // 0x180633b4c: xor rcx, rbx
    rcx = t72;

    // 0x180633b4f: xor r13, r12
    r13 = t73;

    // 0x180633b52: imul r13, r9
    r13 = t74;

    // 0x180633b56: xor r13, rax
    r13 = t75;

    // 0x180633b63: xor r9, r13
    r9 = t76;

    // 0x180633b66: or r9, rcx
    r9 = t77;

    // 0x180633b73: mov r12, rdi
    r12 = v5891;

    // 0x180633b76: mov r8, rdi
    r8 = v5891;

    // 0x180633b79: xor r12, rbx
    r12 = t78;

    // 0x180633b7c: imul r12, rbx
    r12 = t79;

    // 0x180633b80: mov rcx, r12
    rcx = v6329;

    // 0x180633b83: shr rcx, 0x3c
    rcx = t80;

    // 0x180633b87: mov r13, r12
    r13 = v6329;

    // 0x180633b8a: shr r13, 0x20
    r13 = t81;

    // 0x180633b8e: shr r13, cl
    r13 = t82;

    // 0x180633b91: xor r13, r12
    r13 = t83;

    // 0x180633b94: imul r13, rbx
    r13 = t84;

    // 0x180633b98: xor r13, rax
    r13 = t85;

    // 0x180633ba5: xor rcx, r13
    rcx = t86;

    // 0x180633ba8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3677;

    // 0x180633bae: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3091;

    // 0x180633bc5: or rcx, r9
    rcx = t87;

    // 0x180633bc8: sete r11b
    r11 = t88;

    // 0x180633bd6: mov r13, r8
    r13 = v6320;

    // 0x180633bd9: xor r13, r12
    r13 = t89;

    // 0x180633bdc: imul r13, r12
    r13 = t90;

    // 0x180633be0: mov rcx, r13
    rcx = v6442;

    // 0x180633be3: shr rcx, 0x3c
    rcx = t91;

    // 0x180633be7: mov rdi, r13
    rdi = v6442;

    // 0x180633bea: shr rdi, 0x20
    rdi = t92;

    // 0x180633bee: shr rdi, cl
    rdi = t93;

    // 0x180633bf1: xor rdi, r13
    rdi = t94;

    // 0x180633bf4: imul rdi, r12
    rdi = t95;

    // 0x180633bf8: xor rdi, rax
    rdi = t96;

    // 0x180633c02: add r10, rdi
    r10 = t97;

    // 0x180633c05: sub r10, r15
    r10 = v6500;

    // 0x180633c08: sub r10, rsi
    r10 = v6508;

    // 0x180633c15: add rax, r10
    rax = t98;

    // 0x180633c18: add r14, qword ptr [rbp - 0xb0]
    r14 = t99;

    // 0x180633c1f: add r14, qword ptr [rbp - 0x78]
    r14 = t100;

    // 0x180633c23: add r14, qword ptr [rbp - 0x20]
    r14 = v6542;

    // 0x180633c27: add r14, r15
    r14 = v6550;

    // 0x180633c2a: add r14, rsi
    r14 = v6558;

    // 0x180633c37: add rcx, r14
    rcx = t101;

    // 0x180633c41: mov r10, r11
    r10 = v6584;

    // 0x180633c44: add rcx, rax
    rcx = v6576;

    // 0x180633c4b: mov cl, byte ptr [rbp - 2]
    rcx = t102;

    // 0x180633c4e: or cl, byte ptr [rbp - 3]
    rcx = t102;

    // 0x180633c59: or cl, dl
    rcx = t102;

    // 0x180633c60: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3028;

    // 0x180633c67: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2792;

    // 0x180633c6e: sub rdx, rbx
    rdx = t103;

    // 0x180633c71: mov rdi, r8
    rdi = v6320;

    // 0x180633c74: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3136;

    // 0x180633c7b: sub rdi, rcx
    rdi = t104;

    // 0x180633c7e: mov r9, qword ptr [rbp - 0x40]
    r9 = v5189;

    // 0x180633c82: imul rdi, r9
    rdi = t105;

    // 0x180633c86: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5566;

    // 0x180633c8a: or rsi, qword ptr [rbp - 0x30]
    rsi = v5305;

    // 0x180633c8e: add rcx, rdi
    rcx = t106;

    // 0x180633c91: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3227;

    // 0x180633c98: sub r8, rcx
    r8 = t107;

    // 0x180633c9b: imul r8, rsi
    r8 = v6706;

    // 0x180633c9f: mov r13, qword ptr [rbp - 0x50]
    r13 = v4365;

    // 0x180633ca3: sub r13, rcx
    r13 = t108;

    // 0x180633ca6: sub r13, r8
    r13 = t109;

    // 0x180633ca9: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6069;

    // 0x180633cb4: mov r15, qword ptr [rbp - 0x38]
    r15 = v6398;

    // 0x180633cb8: or r11, r15
    r11 = v6742;

    // 0x180633cbb: or r11, r10
    r11 = v6595;

    // 0x180633cbe: mov r12, r10
    r12 = v6595;

    // 0x180633ccd: or r14, r11
    r14 = v6751;

    // 0x180633cd0: mov r10, qword ptr [rbp - 0x10]
    r10 = v6051;

    // 0x180633cd4: or r14, r10
    r14 = v6791;

    // 0x180633cdb: mov rax, rbx
    rax = v6659;

    // 0x180633cde: sub rax, rcx
    rax = t110;

    // 0x180633ce1: add rax, qword ptr [rbp - 0xf0]
    rax = t111;

    // 0x180633ce8: sub rax, r8
    rax = t112;

    // 0x180633ceb: add rdi, r8
    rdi = t113;

    // 0x180633cee: add r8, rcx
    r8 = t114;

    // 0x180633cf1: sub rax, r13
    rax = v6822;

    // 0x180633cf4: add rdi, r13
    rdi = v6830;

    // 0x180633cf7: add r8, r13
    r8 = v6838;

    // 0x180633cfe: add rdi, rax
    rdi = v6854;

    // 0x180633d01: add r8, rax
    r8 = v6862;

    // 0x180633d04: mov r13, r12
    r13 = v6758;

    // 0x180633d07: or r13, r15
    r13 = v6742;

    // 0x180633d0a: neg rdi
    rdi = t115;

    // 0x180633d11: add r8, rdi
    r8 = v6882;

    // 0x180633d14: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4606;

    // 0x180633d1b: add r14, r12
    r14 = v6919;

    // 0x180633d1e: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3617;

    // 0x180633d25: mov rax, rbx
    rax = v6929;

    // 0x180633d28: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3162;

    // 0x180633d2f: sub rax, rcx
    rax = t116;

    // 0x180633d32: imul rax, r9
    rax = t117;

    // 0x180633d36: mov r10, r9
    r10 = v6681;

    // 0x180633d39: sub r12, rcx
    r12 = t118;

    // 0x180633d3c: lea rdi, [rax + rcx]
    rdi = t119;

    // 0x180633d40: sub r12, rax
    r12 = t120;

    // 0x180633d43: imul r12, rsi
    r12 = v6959;

    // 0x180633d47: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3412;

    // 0x180633d4e: sub rcx, rdi
    rcx = t121;

    // 0x180633d51: add rdi, r12
    rdi = t122;

    // 0x180633d54: sub rcx, r12
    rcx = t123;

    // 0x180633d57: add r12, rax
    r12 = t124;

    // 0x180633d5a: mov r9, qword ptr [rbp - 0x18]
    r9 = v6082;

    // 0x180633d62: add rdi, rcx
    rdi = v6981;

    // 0x180633d65: add r12, rcx
    r12 = v6997;

    // 0x180633d68: neg r12
    r12 = t125;

    // 0x180633d6f: add r12, rdi
    r12 = v7011;

    // 0x180633d72: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4509;

    // 0x180633d76: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3175;

    // 0x180633d7d: sub rdi, rdx
    rdi = t126;

    // 0x180633d80: imul rdi, r10
    rdi = t127;

    // 0x180633d84: add rdx, rdi
    rdx = t128;

    // 0x180633d91: mov r15, qword ptr [rbp - 0x80]
    r15 = v3677;

    // 0x180633d98: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x180633d9f: sub rax, rdx
    rax = t129;

    // 0x180633da2: add rax, rcx
    rax = t130;

    // 0x180633da5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3047;

    // 0x180633dac: sub rcx, rdx
    rcx = t131;

    // 0x180633daf: mov r10, rdx
    r10 = v7063;

    // 0x180633db2: imul rcx, rsi
    rcx = v7102;

    // 0x180633db6: sub rax, rcx
    rax = t132;

    // 0x180633db9: mov rdx, rax
    rdx = v7116;

    // 0x180633dc6: add rax, rdx
    rax = t133;

    // 0x180633dc9: add rdi, rcx
    rdi = t134;

    // 0x180633dcc: add rcx, r10
    rcx = t135;

    // 0x180633dd3: add rdi, rax
    rdi = v7136;

    // 0x180633dd6: add rcx, rax
    rcx = v7144;

    // 0x180633dd9: neg rdi
    rdi = t136;

    // 0x180633de0: add rcx, rdi
    rcx = v7164;

    // 0x180633de3: mov rax, qword ptr [rbp - 0xc8]
    rax = v6011;

    // 0x180633df1: mov r9, rbx
    r9 = v6929;

    // 0x180633df4: mov r10, qword ptr [rbp - 0x88]
    r10 = v3188;

    // 0x180633dfb: sub r10, rbx
    r10 = v7203;

    // 0x180633dfe: mov dl, byte ptr [rbp - 7]
    rdx = t137;

    // 0x180633e0d: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x180633e14: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6597;

    // 0x180633e2e: mov r14, rax
    r14 = v7231;

    // 0x180633e31: mov r12, qword ptr [rbp - 0x60]
    r12 = v4296;

    // 0x180633e3a: setne dil
    rdi = t138;

    // 0x180633e48: or rax, r13
    rax = v7321;

    // 0x180633e4b: mov rcx, r10
    rcx = v7205;

    // 0x180633e4e: imul rcx, rax
    rcx = v7330;

    // 0x180633e52: add rcx, r9
    rcx = v7332;

    // 0x180633e5c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3201;

    // 0x180633e63: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4509;

    // 0x180633e67: sub rcx, rdx
    rcx = v7355;

    // 0x180633e6a: imul rcx, rax
    rcx = v7359;

    // 0x180633e6e: add rcx, rdx
    rcx = v7367;

    // 0x180633e82: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3307;

    // 0x180633e9b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4365;

    // 0x180633e9f: add rcx, rdi
    rcx = v7400;

    // 0x180633ea2: add rdi, qword ptr [rbp - 0xa8]
    rdi = v3227;

    // 0x180633ea9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5189;

    // 0x180633eb1: add rax, rcx
    rax = v7424;

    // 0x180633eb4: sub rdi, rcx
    rdi = v7414;

    // 0x180633eb7: or rsi, r11
    rsi = v6689;

    // 0x180633eba: or rsi, qword ptr [rbp - 0x10]
    rsi = v7444;

    // 0x180633ebe: imul rsi, rdi
    rsi = v7436;

    // 0x180633ec2: add rsi, rax
    rsi = v7458;

    // 0x180633ecf: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3253;

    // 0x180633ed6: sub rdx, rdi
    rdx = v7474;

    // 0x180633ede: mov r10, qword ptr [rbp - 0x148]
    r10 = v3240;

    // 0x180633ee5: sbb r10, r8
    r10 = v7486;

    // 0x180633efe: mov rax, qword ptr [rbp - 0x70]
    rax = v3110;

    // 0x180633f10: mov r11, qword ptr [rbp - 0x78]
    r11 = v6595;

    // 0x180633f17: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6771;

    // 0x180633f1b: or rsi, rax
    rsi = v7559;

    // 0x180633f1e: or rcx, rsi
    rcx = v7568;

    // 0x180633f21: mov rax, rcx
    rax = v7575;

    // 0x180633f2b: add r10, rdx
    r10 = v7585;

    // 0x180633f2e: add rax, rdi
    rax = v7472;

    // 0x180633f45: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3292;

    // 0x180633f4c: sub rdx, rsi
    rdx = v7632;

    // 0x180633f54: mov r8, qword ptr [rbp - 0x158]
    r8 = v3279;

    // 0x180633f5b: sbb r8, rdi
    r8 = v7644;

    // 0x180633f62: mov rax, rcx
    rax = v7575;

    // 0x180633f68: add r8, rdx
    r8 = v7661;

    // 0x180633f6b: add rax, rsi
    rax = v7630;

    // 0x180633f90: mov r9, qword ptr [rbp - 0x38]
    r9 = v6398;

    // 0x180633f98: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3123;

    // 0x180633fbd: add rax, rsi
    rax = v7730;

    // 0x180633fd1: add rdx, rcx
    rdx = v7766;

    // 0x180633fe8: add rax, qword ptr [rbp - 0xd0]
    rax = t139;

    // 0x180634012: imul r8, rbx
    r8 = t140;

    // 0x180634016: imul rdi, rbx
    rdi = t141;

    // 0x180634024: add rax, rdi
    rax = t142;

    // 0x180634027: imul rax, qword ptr [rbp - 0x30]
    rax = v7850;

    // 0x18063402c: sub rdi, rax
    rdi = t143;

    // 0x180634039: add rcx, rdi
    rcx = t144;

    // 0x180634041: sub rdi, rcx
    rdi = v7862;

    // 0x18063404e: add rdx, rdi
    rdx = t145;

    // 0x180634056: sub rdi, rdx
    rdi = v7884;

    // 0x180634063: add rsi, rdi
    rsi = t146;

    // 0x18063406a: sub rdi, rsi
    rdi = v7906;

    // 0x18063406d: mov r9, rdi
    r9 = v7928;

    // 0x18063407a: add rdi, r9
    rdi = t147;

    // 0x180634081: add r8, qword ptr [rbp - 0x160]
    r8 = t148;

    // 0x180634088: add r8, rax
    r8 = t149;

    // 0x18063408b: add r8, rcx
    r8 = v7960;

    // 0x18063408e: add r8, rdx
    r8 = v7968;

    // 0x180634091: mov rax, r8
    rax = v7976;

    // 0x180634094: add rax, rsi
    rax = v7984;

    // 0x180634097: add rax, rdi
    rax = v7986;

    // 0x18063409a: add rax, qword ptr [rbp - 0x20]
    rax = t150;

    // 0x18063409e: mov rcx, rax
    rcx = v8002;

    // 0x1806340ab: add rax, rcx
    rax = t151;

    // 0x1806340ae: mov r12, r14
    r12 = v7290;

    // 0x1806340b8: pop rbp
    rbp = v2057;

    // 0x1803e0f61: mov rsp, r12
    rsp = v8022;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6921;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6911;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7039;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7184;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7336;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7371;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7462;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801f59c5: mov r15, r8
    r15 = v8056;

    // 0x1801f59c8: mov rsi, rdx
    rsi = v8066;

    // 0x1801f59cb: mov rax, rcx
    rax = v8064;

    // 0x1801f59d8: mov r8, rsi
    r8 = v8234;

    // 0x1801f59db: imul r8, rdx
    r8 = t152;

    // 0x1801f59df: mov rdi, r8
    rdi = v8242;

    // 0x1801f59e2: shr rdi, 0x20
    rdi = t153;

    // 0x1801f59e6: mov rcx, r8
    rcx = v8242;

    // 0x1801f59e9: shr rcx, 0x3c
    rcx = t154;

    // 0x1801f59ed: shr rdi, cl
    rdi = t155;

    // 0x1801f59f0: xor rdi, r8
    rdi = t156;

    // 0x1801f59f3: imul rdi, rdx
    rdi = t157;

    // 0x1801f59f7: xor rdi, rsi
    rdi = t158;

    // 0x1801f5a04: imul rcx, rdi
    rcx = t159;

    // 0x1801f5a12: xor rdx, rcx
    rdx = t160;

    // 0x1801f5a2d: imul rcx, rdi
    rcx = t161;

    // 0x1801f5a3b: xor r8, rsi
    r8 = t162;

    // 0x1801f5a3e: xor r8, rcx
    r8 = t163;

    // 0x1801f5a4b: imul rcx, rdi
    rcx = t164;

    // 0x1801f5a56: sub r9, rcx
    r9 = t165;

    // 0x1801f5a59: lea rdx, [rsp + 0x1d8]
    rdx = 0x7fff001fed68;

    // 0x1801f5a61: mov rcx, rax
    rcx = v8236;

    // 0x1801f5a64: call r9
    rsp = 0x7fff001feb88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t166;
    *(uint8_t*)0x7fff001fee4e = t167;
    *(uint8_t*)0x7fff001fee4d = t168;
    *(uint8_t*)0x7fff001fee4c = t169;
    *(uint8_t*)0x7fff001fee4b = t170;
    *(uint8_t*)0x7fff001fee4a = t171;
    *(uint8_t*)0x7fff001fee49 = t172;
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
    *(uint8_t*)0x7fff001fee7f = t173;
    *(uint8_t*)0x7fff001fee7e = t174;
    *(uint8_t*)0x7fff001fee7d = t175;
    *(uint8_t*)0x7fff001fee7c = t176;
    *(uint8_t*)0x7fff001fee7b = t177;
    *(uint8_t*)0x7fff001fee7a = t178;
    *(uint8_t*)0x7fff001fee79 = t179;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001feebf = t187;
    *(uint8_t*)0x7fff001feebe = t188;
    *(uint8_t*)0x7fff001feebd = t189;
    *(uint8_t*)0x7fff001feebc = t190;
    *(uint8_t*)0x7fff001feebb = t191;
    *(uint8_t*)0x7fff001feeba = t192;
    *(uint8_t*)0x7fff001feeb9 = t193;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t194;
    *(uint8_t*)0x7fff001feec6 = t195;
    *(uint8_t*)0x7fff001feec5 = t196;
    *(uint8_t*)0x7fff001feec4 = t197;
    *(uint8_t*)0x7fff001feec3 = t198;
    *(uint8_t*)0x7fff001feec2 = t199;
    *(uint8_t*)0x7fff001feec1 = t200;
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
    *(uint8_t*)0x7fff001feee7 = t201;
    *(uint8_t*)0x7fff001feee6 = t202;
    *(uint8_t*)0x7fff001feee5 = t203;
    *(uint8_t*)0x7fff001feee4 = t204;
    *(uint8_t*)0x7fff001feee3 = t205;
    *(uint8_t*)0x7fff001feee2 = t206;
    *(uint8_t*)0x7fff001feee1 = t207;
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
    *(uint8_t*)0x7fff001feeff = t208;
    *(uint8_t*)0x7fff001feefe = t209;
    *(uint8_t*)0x7fff001feefd = t210;
    *(uint8_t*)0x7fff001feefc = t211;
    *(uint8_t*)0x7fff001feefb = t212;
    *(uint8_t*)0x7fff001feefa = t213;
    *(uint8_t*)0x7fff001feef9 = t214;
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
    *(uint8_t*)0x7fff001fef0f = t215;
    *(uint8_t*)0x7fff001fef0e = t216;
    *(uint8_t*)0x7fff001fef0d = t217;
    *(uint8_t*)0x7fff001fef0c = t218;
    *(uint8_t*)0x7fff001fef0b = t219;
    *(uint8_t*)0x7fff001fef0a = t220;
    *(uint8_t*)0x7fff001fef09 = t221;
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
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef7f = t236;
    *(uint8_t*)0x7fff001fef7e = t237;
    *(uint8_t*)0x7fff001fef7d = t238;
    *(uint8_t*)0x7fff001fef7c = t239;
    *(uint8_t*)0x7fff001fef7b = t240;
    *(uint8_t*)0x7fff001fef7a = t241;
    *(uint8_t*)0x7fff001fef79 = t242;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t243;
    *(uint8_t*)0x7fff001fefbe = t244;
    *(uint8_t*)0x7fff001fefbd = t245;
    *(uint8_t*)0x7fff001fefbc = t246;
    *(uint8_t*)0x7fff001fefbb = t247;
    *(uint8_t*)0x7fff001fefba = t248;
    *(uint8_t*)0x7fff001fefb9 = t249;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bb7f1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c5d21b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c5d22c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180632fc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180632fd3: mov r14d, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t250;

    // 0x180632ff0: shr r14d, 0x1f
    *(bytes<0>*)<sym> = t251;

    // 0x180633019: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t252;
    *(uint8_t*)0x7fff001fee06 = t253;
    *(uint8_t*)0x7fff001fee05 = t254;
    *(uint8_t*)0x7fff001fee04 = t255;
    *(uint8_t*)0x7fff001fee03 = t256;
    *(uint8_t*)0x7fff001fee02 = t257;
    *(uint8_t*)0x7fff001fee01 = t258;
    *(uint64_t*)0x7fff001fee00 = v2809;

    // 0x180633027: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xf0a7c9ddc9551cb;

    // 0x18063303b: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xf0a7c9ddc9551cc;

    // 0x18063304f: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2892;

    // 0x18063305a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2888;

    // 0x18063308e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2987;

    // 0x18063309f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xfe;
    *(uint64_t*)0x7fff001fede8 = v3007;

    // 0x1806330ab: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t259;
    *(uint8_t*)0x7fff001fed2e = t260;
    *(uint8_t*)0x7fff001fed2d = t261;
    *(uint8_t*)0x7fff001fed2c = t262;
    *(uint8_t*)0x7fff001fed2b = t263;
    *(uint8_t*)0x7fff001fed2a = t264;
    *(uint8_t*)0x7fff001fed29 = t265;
    *(uint64_t*)0x7fff001fed28 = v3028;

    // 0x1806330ba: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t266;
    *(uint8_t*)0x7fff001fed0e = t267;
    *(uint8_t*)0x7fff001fed0d = t268;
    *(uint8_t*)0x7fff001fed0c = t269;
    *(uint8_t*)0x7fff001fed0b = t270;
    *(uint8_t*)0x7fff001fed0a = t271;
    *(uint8_t*)0x7fff001fed09 = t272;
    *(uint64_t*)0x7fff001fed08 = v3047;

    // 0x1806330da: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb386e352f71954ae;

    // 0x1806330ed: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf1ed52653f517574;

    // 0x1806330f4: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3110;

    // 0x1806330fc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd9;
    *(uint8_t*)0x7fff001fed86 = 0x92;
    *(uint8_t*)0x7fff001fed85 = 0xbb;
    *(uint8_t*)0x7fff001fed84 = 0xed;
    *(uint8_t*)0x7fff001fed83 = 0xde;
    *(uint8_t*)0x7fff001fed82 = 0x26;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v3123;

    // 0x180633108: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t273;
    *(uint8_t*)0x7fff001fed36 = t274;
    *(uint8_t*)0x7fff001fed35 = t275;
    *(uint8_t*)0x7fff001fed34 = t276;
    *(uint8_t*)0x7fff001fed33 = t277;
    *(uint8_t*)0x7fff001fed32 = t278;
    *(uint8_t*)0x7fff001fed31 = t279;
    *(uint64_t*)0x7fff001fed30 = v3136;

    // 0x180633114: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3149;

    // 0x180633120: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t280;
    *(uint8_t*)0x7fff001fed1e = t281;
    *(uint8_t*)0x7fff001fed1d = t282;
    *(uint8_t*)0x7fff001fed1c = t283;
    *(uint8_t*)0x7fff001fed1b = t284;
    *(uint8_t*)0x7fff001fed1a = t285;
    *(uint8_t*)0x7fff001fed19 = t286;
    *(uint64_t*)0x7fff001fed18 = v3162;

    // 0x18063312f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t287;
    *(uint8_t*)0x7fff001fed16 = t288;
    *(uint8_t*)0x7fff001fed15 = t289;
    *(uint8_t*)0x7fff001fed14 = t290;
    *(uint8_t*)0x7fff001fed13 = t291;
    *(uint8_t*)0x7fff001fed12 = t292;
    *(uint8_t*)0x7fff001fed11 = t293;
    *(uint64_t*)0x7fff001fed10 = v3175;

    // 0x18063313e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t294;
    *(uint8_t*)0x7fff001fedae = t295;
    *(uint8_t*)0x7fff001fedad = t296;
    *(uint8_t*)0x7fff001fedac = t297;
    *(uint8_t*)0x7fff001fedab = t298;
    *(uint8_t*)0x7fff001fedaa = t299;
    *(uint8_t*)0x7fff001feda9 = t300;
    *(uint64_t*)0x7fff001feda8 = v3188;

    // 0x18063314d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t301;
    *(uint8_t*)0x7fff001fecfe = t302;
    *(uint8_t*)0x7fff001fecfd = t303;
    *(uint8_t*)0x7fff001fecfc = t304;
    *(uint8_t*)0x7fff001fecfb = t305;
    *(uint8_t*)0x7fff001fecfa = t306;
    *(uint8_t*)0x7fff001fecf9 = t307;
    *(uint64_t*)0x7fff001fecf8 = v3201;

    // 0x18063315c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t308;
    *(uint8_t*)0x7fff001fee1e = t309;
    *(uint8_t*)0x7fff001fee1d = t310;
    *(uint8_t*)0x7fff001fee1c = t311;
    *(uint8_t*)0x7fff001fee1b = t312;
    *(uint8_t*)0x7fff001fee1a = t313;
    *(uint8_t*)0x7fff001fee19 = t314;
    *(uint64_t*)0x7fff001fee18 = v3214;

    // 0x180633168: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t315;
    *(uint8_t*)0x7fff001fed8e = t316;
    *(uint8_t*)0x7fff001fed8d = t317;
    *(uint8_t*)0x7fff001fed8c = t318;
    *(uint8_t*)0x7fff001fed8b = t319;
    *(uint8_t*)0x7fff001fed8a = t320;
    *(uint8_t*)0x7fff001fed89 = t321;
    *(uint64_t*)0x7fff001fed88 = v3227;

    // 0x180633177: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3240;

    // 0x180633186: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3253;

    // 0x180633195: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3266;

    // 0x1806331a1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3279;

    // 0x1806331b0: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3292;

    // 0x1806331c4: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3307;

    // 0x1806331d5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf1ed52653f517573;

    // 0x1806331dc: mov byte ptr [rbp - 7], r8b
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1806331f3: mov eax, r8d
    *(bytes<0>*)<sym> = t322;

    // 0x1806331f6: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3091;

    // 0x180633207: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x180633222: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3412;

    // 0x180633242: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3427;

    // 0x180633281: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3516;

    // 0x1806332d4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1806332e8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3659;

    // 0x180633423: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3617;

    // 0x180633434: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063343c: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180633453: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180633464: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18063349c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x79;
    *(uint8_t*)0x7fff001fed46 = 0x3b;
    *(uint8_t*)0x7fff001fed45 = 0x9a;
    *(uint8_t*)0x7fff001fed44 = 0x2;
    *(uint8_t*)0x7fff001fed43 = 0x7e;
    *(uint8_t*)0x7fff001fed42 = 0xc2;
    *(uint8_t*)0x7fff001fed41 = 0xaf;
    *(uint64_t*)0x7fff001fed40 = v4231;

    // 0x1806334bd: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4296;

    // 0x180633565: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4509;

    // 0x1806335c5: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v4606;

    // 0x1806335d3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4627;

    // 0x1806335fa: movdqu xmmword ptr [rsi + rdi], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x180633630: movdqu xmmword ptr [rdi + rsi], xmm1
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x180633639: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x17 = t323;
    *(uint8_t*)0x16 = t324;
    *(uint8_t*)0x15 = t325;
    *(uint8_t*)0x14 = t326;
    *(uint8_t*)0x13 = t327;
    *(uint8_t*)0x12 = t328;
    *(uint8_t*)0x11 = t329;
    *(uint64_t*)0x10 = v4751;

    // 0x180633681: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4824;

    // 0x1806336f7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4365;

    // 0x1806337ae: and eax, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x1806337ee: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t331;
    *(uint8_t*)0x7fff001fedf6 = t332;
    *(uint8_t*)0x7fff001fedf5 = t333;
    *(uint8_t*)0x7fff001fedf4 = t334;
    *(uint8_t*)0x7fff001fedf3 = t335;
    *(uint8_t*)0x7fff001fedf2 = t336;
    *(uint8_t*)0x7fff001fedf1 = t337;
    *(uint64_t*)0x7fff001fedf0 = v5189;

    // 0x1806337fc: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9b;
    *(uint8_t*)0x7fff001fedb6 = 0xc6;
    *(uint8_t*)0x7fff001fedb5 = 0xa1;
    *(uint8_t*)0x7fff001fedb4 = 0xa5;
    *(uint8_t*)0x7fff001fedb3 = 0xfd;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0x7b;
    *(uint64_t*)0x7fff001fedb0 = v3677;

    // 0x18063380f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5305;

    // 0x18063383b: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t338;
    *(uint8_t*)0x7fff001fedbe = t339;
    *(uint8_t*)0x7fff001fedbd = t340;
    *(uint8_t*)0x7fff001fedbc = t341;
    *(uint8_t*)0x7fff001fedbb = t342;
    *(uint8_t*)0x7fff001fedba = t343;
    *(uint8_t*)0x7fff001fedb9 = t344;
    *(uint64_t*)0x7fff001fedb8 = v5349;

    // 0x18063384f: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18063388f: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1806338cc: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v5506;

    // 0x1806338e9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a71c73c470e0997;

    // 0x1806338f7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180633900: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5566;

    // 0x1806339a9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5774;

    // 0x1806339d6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xe4;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0xb9;
    *(uint8_t*)0x7fff001fed54 = 0xfb;
    *(uint8_t*)0x7fff001fed53 = 0xc5;
    *(uint8_t*)0x7fff001fed52 = 0xa4;
    *(uint8_t*)0x7fff001fed51 = 0x3a;
    *(uint64_t*)0x7fff001fed50 = v5827;

    // 0x1806339e1: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x180633a15: mov word ptr [rcx + rdi], r13w
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180633a31: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x1c;
    *(uint8_t*)0x7fff001fed5e = 0xa9;
    *(uint8_t*)0x7fff001fed5d = 0xd8;
    *(uint8_t*)0x7fff001fed5c = 0x7d;
    *(uint8_t*)0x7fff001fed5b = 0xda;
    *(uint8_t*)0x7fff001fed5a = 0x77;
    *(uint8_t*)0x7fff001fed59 = 0xc2;
    *(uint64_t*)0x7fff001fed58 = v5920;

    // 0x180633a3c: mov byte ptr [rbp - 6], r13b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180633a7f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x69;
    *(uint8_t*)0x7fff001fed6e = 0x1a;
    *(uint8_t*)0x7fff001fed6d = 0x7d;
    *(uint8_t*)0x7fff001fed6c = 0x4a;
    *(uint8_t*)0x7fff001fed6b = 0x9b;
    *(uint8_t*)0x7fff001fed6a = 0x3;
    *(uint8_t*)0x7fff001fed69 = 0x5a;
    *(uint64_t*)0x7fff001fed68 = v6011;

    // 0x180633a89: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180633a96: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6051;

    // 0x180633a9d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6069;

    // 0x180633aa7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6082;

    // 0x180633bba: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6398;

    // 0x180633bfb: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t345;
    *(uint8_t*)0x7fff001fed66 = t346;
    *(uint8_t*)0x7fff001fed65 = t347;
    *(uint8_t*)0x7fff001fed64 = t348;
    *(uint8_t*)0x7fff001fed63 = t349;
    *(uint8_t*)0x7fff001fed62 = t350;
    *(uint8_t*)0x7fff001fed61 = t351;
    *(uint64_t*)0x7fff001fed60 = v6482;

    // 0x180633c47: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t352;
    *(uint8_t*)0x7fff001fee16 = t353;
    *(uint8_t*)0x7fff001fee15 = t354;
    *(uint8_t*)0x7fff001fee14 = t355;
    *(uint8_t*)0x7fff001fee13 = t356;
    *(uint8_t*)0x7fff001fee12 = t357;
    *(uint8_t*)0x7fff001fee11 = t358;
    *(uint64_t*)0x7fff001fee10 = v6597;

    // 0x180633cc1: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6595;

    // 0x180633cc9: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6771;

    // 0x180633e18: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t359;
    *(uint8_t*)0x7fff001fee46 = t360;
    *(uint8_t*)0x7fff001fee45 = t361;
    *(uint8_t*)0x7fff001fee44 = t362;
    *(uint8_t*)0x7fff001fee43 = t363;
    *(uint8_t*)0x7fff001fee42 = t364;
    *(uint8_t*)0x7fff001fee41 = t365;
    *(uint64_t*)0x7fff001fee40 = v7233;

    // 0x180633e1b: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf1;
    *(uint64_t*)0x7fff001fee48 = v6921;

    // 0x180633e1f: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t366;
    *(uint8_t*)0x7fff001fee7e = t367;
    *(uint8_t*)0x7fff001fee7d = t368;
    *(uint8_t*)0x7fff001fee7c = t369;
    *(uint8_t*)0x7fff001fee7b = t370;
    *(uint8_t*)0x7fff001fee7a = t371;
    *(uint8_t*)0x7fff001fee79 = t372;
    *(uint64_t*)0x7fff001fee78 = v6911;

    // 0x180633e23: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t373;
    *(uint8_t*)0x7fff001feebe = t374;
    *(uint8_t*)0x7fff001feebd = t375;
    *(uint8_t*)0x7fff001feebc = t376;
    *(uint8_t*)0x7fff001feebb = t377;
    *(uint8_t*)0x7fff001feeba = t378;
    *(uint8_t*)0x7fff001feeb9 = t379;
    *(uint64_t*)0x7fff001feeb8 = v7039;

    // 0x180633e27: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t380;
    *(uint8_t*)0x7fff001feec6 = t381;
    *(uint8_t*)0x7fff001feec5 = t382;
    *(uint8_t*)0x7fff001feec4 = t383;
    *(uint8_t*)0x7fff001feec3 = t384;
    *(uint8_t*)0x7fff001feec2 = t385;
    *(uint8_t*)0x7fff001feec1 = t386;
    *(uint64_t*)0x7fff001feec0 = v7184;

    // 0x180633e55: mov qword ptr [r14 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t387;
    *(uint8_t*)0x7fff001feefe = t388;
    *(uint8_t*)0x7fff001feefd = t389;
    *(uint8_t*)0x7fff001feefc = t390;
    *(uint8_t*)0x7fff001feefb = t391;
    *(uint8_t*)0x7fff001feefa = t392;
    *(uint8_t*)0x7fff001feef9 = t393;
    *(uint64_t*)0x7fff001feef8 = v7336;

    // 0x180633e71: mov qword ptr [r14 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t394;
    *(uint8_t*)0x7fff001fef0e = t395;
    *(uint8_t*)0x7fff001fef0d = t396;
    *(uint8_t*)0x7fff001fef0c = t397;
    *(uint8_t*)0x7fff001fef0b = t398;
    *(uint8_t*)0x7fff001fef0a = t399;
    *(uint8_t*)0x7fff001fef09 = t400;
    *(uint64_t*)0x7fff001fef08 = v7371;

    // 0x180633ee8: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v7462;

    // 0x180633f34: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v7601;

    // 0x180633f71: mov qword ptr [r14 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v7609;

    // 0x180633f78: mov qword ptr [r14 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v7681;

    // 0x180633f7f: mov qword ptr [r14 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v7673;

    // 0x180633fd4: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7778;

    // 0x180633fef: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t408;
    *(uint8_t*)0x7fff001fefe6 = t409;
    *(uint8_t*)0x7fff001fefe5 = t410;
    *(uint8_t*)0x7fff001fefe4 = t411;
    *(uint8_t*)0x7fff001fefe3 = t412;
    *(uint8_t*)0x7fff001fefe2 = t413;
    *(uint8_t*)0x7fff001fefe1 = t414;
    *(uint64_t*)0x7fff001fefe0 = v7807;

    // 0x1803e0f64: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0f69;

    // 0x1803e0f71: call 0x1801f59b2
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0f76;

    // 0x1801f59b2: push r15
    *(uint8_t*)0x7fff001feff7 = t415;
    *(uint8_t*)0x7fff001feff6 = t416;
    *(uint8_t*)0x7fff001feff5 = t417;
    *(uint8_t*)0x7fff001feff4 = t418;
    *(uint8_t*)0x7fff001feff3 = t419;
    *(uint8_t*)0x7fff001feff2 = t420;
    *(uint8_t*)0x7fff001feff1 = t421;
    *(uint64_t*)0x7fff001feff0 = v8072;

    // 0x1801f59b4: push r14
    *(uint8_t*)0x7fff001fefef = t422;
    *(uint8_t*)0x7fff001fefee = t423;
    *(uint8_t*)0x7fff001fefed = t424;
    *(uint8_t*)0x7fff001fefec = t425;
    *(uint8_t*)0x7fff001fefeb = t426;
    *(uint8_t*)0x7fff001fefea = t427;
    *(uint8_t*)0x7fff001fefe9 = t428;
    *(uint64_t*)0x7fff001fefe8 = v8076;

    // 0x1801f59b6: push r13
    *(uint8_t*)0x7fff001fefe7 = t429;
    *(uint8_t*)0x7fff001fefe6 = t430;
    *(uint8_t*)0x7fff001fefe5 = t431;
    *(uint8_t*)0x7fff001fefe4 = t432;
    *(uint8_t*)0x7fff001fefe3 = t433;
    *(uint8_t*)0x7fff001fefe2 = t434;
    *(uint8_t*)0x7fff001fefe1 = t435;
    *(uint64_t*)0x7fff001fefe0 = v8096;

    // 0x1801f59b8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8086;

    // 0x1801f59ba: push rsi
    *(uint8_t*)0x7fff001fefd7 = t436;
    *(uint8_t*)0x7fff001fefd6 = t437;
    *(uint8_t*)0x7fff001fefd5 = t438;
    *(uint8_t*)0x7fff001fefd4 = t439;
    *(uint8_t*)0x7fff001fefd3 = t440;
    *(uint8_t*)0x7fff001fefd2 = t441;
    *(uint8_t*)0x7fff001fefd1 = t442;
    *(uint64_t*)0x7fff001fefd0 = v8092;

    // 0x1801f59bb: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x7f;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x1f;
    *(uint8_t*)0x7fff001fefc9 = 0xf1;
    *(uint64_t*)0x7fff001fefc8 = v8050;

    // 0x1801f59bc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t443;
    *(uint8_t*)0x7fff001fefc6 = t444;
    *(uint8_t*)0x7fff001fefc5 = t445;
    *(uint8_t*)0x7fff001fefc4 = t446;
    *(uint8_t*)0x7fff001fefc3 = t447;
    *(uint8_t*)0x7fff001fefc2 = t448;
    *(uint8_t*)0x7fff001fefc1 = t449;
    *(uint64_t*)0x7fff001fefc0 = v8106;

    // 0x1801f59bd: push rbx
    *(uint8_t*)0x7fff001fefbf = t450;
    *(uint8_t*)0x7fff001fefbe = t451;
    *(uint8_t*)0x7fff001fefbd = t452;
    *(uint8_t*)0x7fff001fefbc = t453;
    *(uint8_t*)0x7fff001fefbb = t454;
    *(uint8_t*)0x7fff001fefba = t455;
    *(uint8_t*)0x7fff001fefb9 = t456;
    *(uint64_t*)0x7fff001fefb8 = v8084;

    // 0x1801f5a15: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001febd7 = t457;
    *(uint8_t*)0x7fff001febd6 = t458;
    *(uint8_t*)0x7fff001febd5 = t459;
    *(uint8_t*)0x7fff001febd4 = t460;
    *(uint8_t*)0x7fff001febd3 = t461;
    *(uint8_t*)0x7fff001febd2 = t462;
    *(uint8_t*)0x7fff001febd1 = t463;
    *(uint64_t*)0x7fff001febd0 = v8297;

    // 0x1801f5a1a: cmp qword ptr [rax + 0x18], rdx
    *(bytes<0>*)<sym> = t464;

    // 0x1801f5a64: call r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint8_t*)0x7fff001feb8b = 0x80;
    *(uint8_t*)0x7fff001feb8a = 0x1f;
    *(uint8_t*)0x7fff001feb89 = 0x5a;
    *(uint64_t*)0x7fff001feb88 = 0x1801f5a67;
```
