# Devirtualized pseudocode — chain driver_140438299

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438299` |
| seed | `0x46b0d3a1473aee60` |
| insns_emulated | `1211` |
| expected_insns | `995` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1086 |
| raw mem_writes | 1365 |
| stmts after lifting | 2451 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 827 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3154 ^ v3152)
    t2 = (v3156 * v3152)
    t3 = (v3167 >> 0x3c)
    t4 = (v3176 >> 0x20)
    t5 = (v3178 >> (zext<64>(extract<7:0>(v3169)) & 0x3f))
    t6 = (v3185 ^ v3163)
    t7 = (v3211 * v3152)
    t8 = (v3226 ^ v3224)
    t9 = (v3228 * v3224)
   t10 = (v3239 >> 0x3c)
   t11 = (v3248 >> 0x20)
   t12 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t13 = (v3257 ^ v3235)
   t14 = (v3273 ^ v3271)
   t15 = (v3275 * v3271)
   t16 = (v3286 >> 0x3c)
   t17 = (v3295 >> 0x20)
   t18 = (v3297 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
   t19 = (v3264 * v3224)
   t20 = (v3304 ^ v3282)
   t21 = (v3315 * v3271)
   t22 = (v3328 + v2057)
   t23 = (v3367 - v3348)
   t24 = (v3388 + v3369)
   t25 = (v3222 ^ v3311)
   t26 = (v3427 + v3409)
   t27 = (v3322 ^ v3311)
   t28 = (v3444 ^ v3437)
   t29 = concat(0x0, ((v3458 == 0) ? 0x1 : 0x0))
   t30 = (v3475 ^ v3473)
   t31 = (v3477 * v3473)
   t32 = (v3488 >> 0x3c)
   t33 = (v3497 >> 0x20)
   t34 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t35 = (v3506 ^ v3484)
   t36 = (v3513 * v3473)
   t37 = (v3520 ^ v3311)
   t38 = (v3531 ^ v3524)
   t39 = concat(0x0, ((v3545 == 0) ? 0x1 : 0x0))
   t40 = (v3540 | v3453)
   t41 = concat(0x0, ((v3572 == 1) ? 0x1 : 0x0))
   t42 = (v2930 ^ v3576)
   t43 = (v3578 * v3576)
   t44 = (v3589 >> 0x3c)
   t45 = (v3598 >> 0x20)
   t46 = (v3600 >> (zext<64>(extract<7:0>(v3591)) & 0x3f))
   t47 = (v3607 ^ v3585)
   t48 = (v3614 * v3576)
   t49 = (v3621 ^ v3311)
   t50 = concat(0x0, ((v3647 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3647 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3666)
   t53 = (v3429 * v3674)
   t54 = (v3815 - v3791)
   t55 = concat(extract<63:8>(v3390), 0x1)
   t56 = (v4404 - v4396)
   t57 = (v4414 + v4406)
   t58 = (v4582 - v4501)
   t59 = (v4895 - v4501)
   t60 = (v4941 ^ v4939)
   t61 = (v4945 * v4939)
   t62 = (v4956 >> 0x3c)
   t63 = (v4965 >> 0x20)
   t64 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t65 = (v4981 + v4929)
   t66 = (v4974 ^ v4952)
   t67 = (v4991 * v4939)
   t68 = (v5004 ^ v5002)
   t69 = (v5006 * v5002)
   t70 = (v5017 >> 0x3c)
   t71 = (v5026 >> 0x20)
   t72 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
   t73 = (v5035 ^ v5013)
   t74 = (v5042 * v5002)
   t75 = (v5049 ^ v4998)
   t76 = (v5060 ^ v5053)
   t77 = (v5071 ^ v5069)
   t78 = (v5073 * v5069)
   t79 = (v5084 >> 0x3c)
   t80 = (v5093 >> 0x20)
   t81 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
   t82 = (v5102 ^ v5080)
   t83 = (v5109 * v5069)
   t84 = (v5116 ^ v4998)
   t85 = (v5129 ^ v5127)
   t86 = (v5144 * v5127)
   t87 = (v5155 >> 0x3c)
   t88 = (v5164 >> 0x20)
   t89 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t90 = (v5180 ^ v5120)
   t91 = (v5182 | v5062)
   t92 = (v5173 ^ v5151)
   t93 = (v5196 * v5127)
   t94 = (v5203 ^ v4998)
   t95 = (v5214 ^ v5207)
   t96 = (v5248 - v5240)
   t97 = (v5216 | v5189)
   t98 = concat(0x0, ((v5287 == 1) ? 0x1 : 0x0))
   t99 = (v5131 ^ v5291)
  t100 = (v5293 * v5291)
  t101 = (v5304 >> 0x3c)
  t102 = (v5313 >> 0x20)
  t103 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
  t104 = (v5322 ^ v5300)
  t105 = (v5411 * v5291)
  t106 = (v5418 ^ v4998)
  t107 = (v5422 - v4501)
  t108 = (v5461 + v5453)
  t109 = (v5240 + v5340)
  t110 = (v5487 + v5479)
  t111 = (v5353 - v5544)
  t112 = (v5559 + v5551)
  t113 = (v5591 * v5561)
  t114 = (v5611 - v5598)
  t115 = (v5627 + v5619)
  t116 = (v5561 - v5598)
  t117 = (v5598 + v5544)
  t118 = (v5706 + v5698)
  t119 = (v6174 - v6116)
  t120 = (v6184 * v6156)
  t121 = (v6186 + v6116)
  t122 = (v6192 - v6186)
  t123 = (v6176 - v6186)
  t124 = (v6261 | v3547)
  t125 = (v6270 | v6263)
  t126 = (v6347 + v3409)
  t127 = concat(extract<63:8>(v6186), 0x1)
  t128 = zext<?>(v6443)
  t129 = zext<?>(v6456)
  t130 = (v6355 >> 0x20)
  t131 = zext<?>(v6490)
  t132 = zext<?>(v6503)
  t133 = zext<?>(v6514)
  t134 = zext<?>(v6540)
  t135 = (v6564 * v6300)
  t136 = (v6590 + v6566)
  t137 = (v6625 + v6617)
  t138 = (v6660 + v6652)
  t139 = zext<?>(v6735)
  t140 = zext<?>(v6763)
  t141 = (v6803 + v6795)
  t142 = (v6858 * v6851)
  t143 = (v6864 + v6860)
  t144 = (v6866 * v2818)
  t145 = zext<?>(v6913)
  t146 = (v7015 * v7017)
  t147 = (v7023 + v7025)
  t148 = (v7017 * v7027)
  t149 = (v7033 * v7025)
  t150 = (v7035 + v7023)
  t151 = (v7039 - v7029)
  t152 = (v7059 * v7025)
  t153 = (v7061 + v7023)
  t154 = (v7065 - v7029)
  t155 = (v7097 + v3348)
  t156 = (v7027 - v7081)
  t157 = (v7081 + v7099)
  t158 = (v7229 * v7231)
  t159 = (v7243 * v7241)
  t160 = (v7245 + v7233)
  t161 = (v7237 * v7227)
  t162 = (v7261 * v7231)
  t163 = (v7263 + v7257)
  t164 = (v7231 * v7241)
  t165 = (v7279 + v7257)
  t166 = zext<?>(v7332)
  t167 = (v7333 + v3369)
  t168 = (v7345 * v7343)
  t169 = (v7335 - v7347)
  t170 = (v7343 - v7347)
  t171 = (v7347 + v7099)
  t172 = zext<?>(v7435)
  t173 = zext<?>(v7506)
  t174 = zext<?>(v7545)
  t175 = zext<?>(v7575)
  t176 = (v7722 + v7714)
  t177 = (v7744 + v7736)
  t178 = (v7019 + v7603)
  t179 = (v7814 + v7806)
  t180 = (v7816 + v5521)
  t181 = (v8002 * v8000)
  t182 = (v8008 >> 0x20)
  t183 = (v8017 >> 0x3c)
  t184 = (v8010 >> (zext<64>(extract<7:0>(v8019)) & 0x3f))
  t185 = (v8026 ^ v8004)
  t186 = (v8033 * v8000)
  t187 = (v8040 ^ v7996)
  t188 = (v8064 * v8044)
  t189 = (v8070 ^ v7996)
  t190 = (v8072 ^ v8066)
  t191 = (v8044 * v7998)
  t192 = (v8090 - v8086)
  t193 = (v8222 * v8220)
  t194 = (v8228 >> 0x20)
  t195 = (v8237 >> 0x3c)
  t196 = (v8230 >> (zext<64>(extract<7:0>(v8239)) & 0x3f))
  t197 = (v8246 ^ v8224)
  t198 = (v8255 * v8220)
  t199 = (v8262 ^ v8218)
  t200 = (v8253 * v8266)
  t201 = -(v8273)
  t202 = zext<?>(v8289)
  t203 = zext<?>(v8296)
  t204 = (v8313 * v8266)
  t205 = -(v8315)
  t206 = (v8331 * v8266)
  t207 = -(v8333)
  t208 = (v8349 * v8266)
  t209 = (v8355 ^ v8218)
  t210 = (v8357 ^ v8351)
  t211 = (v8387 * v8266)
  t212 = (v8393 - v8389)
  t213 = (v8477 * v8475)
  t214 = (v8483 >> 0x20)
  t215 = (v8492 >> 0x3c)
  t216 = (v8485 >> (zext<64>(extract<7:0>(v8494)) & 0x3f))
  t217 = (v8501 ^ v8479)
  t218 = (v8510 * v8475)
  t219 = (v8517 ^ v8471)
  t220 = (v8542 * v8521)
  t221 = -(v8544)
  t222 = (v8560 * v8521)
  t223 = (v8566 ^ v8471)
  t224 = (v8568 ^ v8562)
  t225 = (v8582 * v8521)
  t226 = (v8588 - v8584)
  t227 = (v8654 * v8652)
  t228 = (v8660 >> 0x20)
  t229 = (v8669 >> 0x3c)
  t230 = (v8662 >> (zext<64>(extract<7:0>(v8671)) & 0x3f))
  t231 = (v8678 ^ v8656)
  t232 = (v8685 * v8652)
  t233 = (v8692 ^ v8650)
  t234 = (v8703 * v8696)
  t235 = (v8709 ^ v8705)
  t236 = (v8718 * v8696)
  t237 = (v8724 ^ v8720)
  t238 = (v8733 * v8696)
  t239 = (v8739 ^ v8735)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v3348)
  t325 = extract<55:48>(v3348)
  t326 = extract<47:40>(v3348)
  t327 = extract<39:32>(v3348)
  t328 = extract<31:24>(v3348)
  t329 = extract<23:16>(v3348)
  t330 = extract<15:8>(v3348)
  t331 = extract<63:56>(v3369)
  t332 = extract<55:48>(v3369)
  t333 = extract<47:40>(v3369)
  t334 = extract<39:32>(v3369)
  t335 = extract<31:24>(v3369)
  t336 = extract<23:16>(v3369)
  t337 = extract<15:8>(v3369)
  t338 = extract<63:56>(v3390)
  t339 = extract<55:48>(v3390)
  t340 = extract<47:40>(v3390)
  t341 = extract<39:32>(v3390)
  t342 = extract<31:24>(v3390)
  t343 = extract<23:16>(v3390)
  t344 = extract<15:8>(v3390)
  t345 = extract<63:56>(v3409)
  t346 = extract<55:48>(v3409)
  t347 = extract<47:40>(v3409)
  t348 = extract<39:32>(v3409)
  t349 = extract<31:24>(v3409)
  t350 = extract<23:16>(v3409)
  t351 = extract<15:8>(v3409)
  t352 = (v3625 - v3632)
  t353 = (extract<31:0>(v3664) & extract<31:0>(v3574))
  t354 = extract<63:56>(v3667)
  t355 = extract<55:48>(v3667)
  t356 = extract<47:40>(v3667)
  t357 = extract<39:32>(v3667)
  t358 = extract<31:24>(v3666)
  t359 = extract<23:16>(v3666)
  t360 = extract<15:8>(v3666)
  t361 = extract<63:56>(v4501)
  t362 = extract<55:48>(v4501)
  t363 = extract<47:40>(v4501)
  t364 = extract<39:32>(v4501)
  t365 = extract<31:24>(v4501)
  t366 = extract<23:16>(v4501)
  t367 = extract<15:8>(v4501)
  t368 = extract<63:56>(v4943)
  t369 = extract<55:48>(v4943)
  t370 = extract<47:40>(v4943)
  t371 = extract<39:32>(v4943)
  t372 = extract<31:24>(v4943)
  t373 = extract<23:16>(v4943)
  t374 = extract<15:8>(v4943)
  t375 = extract<63:56>(v5355)
  t376 = extract<55:48>(v5355)
  t377 = extract<47:40>(v5355)
  t378 = extract<39:32>(v5355)
  t379 = extract<31:24>(v5355)
  t380 = extract<23:16>(v5355)
  t381 = extract<15:8>(v5355)
  t382 = extract<63:56>(v5368)
  t383 = extract<55:48>(v5368)
  t384 = extract<47:40>(v5368)
  t385 = extract<39:32>(v5368)
  t386 = extract<31:24>(v5368)
  t387 = extract<23:16>(v5368)
  t388 = extract<15:8>(v5368)
  t389 = extract<63:56>(v5381)
  t390 = extract<55:48>(v5381)
  t391 = extract<47:40>(v5381)
  t392 = extract<39:32>(v5381)
  t393 = extract<31:24>(v5381)
  t394 = extract<23:16>(v5381)
  t395 = extract<15:8>(v5381)
  t396 = extract<63:56>(v5521)
  t397 = extract<55:48>(v5521)
  t398 = extract<47:40>(v5521)
  t399 = extract<39:32>(v5521)
  t400 = extract<31:24>(v5521)
  t401 = extract<23:16>(v5521)
  t402 = extract<15:8>(v5521)
  t403 = extract<63:56>(v5571)
  t404 = extract<55:48>(v5571)
  t405 = extract<47:40>(v5571)
  t406 = extract<39:32>(v5571)
  t407 = extract<63:56>(v6061)
  t408 = extract<55:48>(v6061)
  t409 = extract<47:40>(v6061)
  t410 = extract<39:32>(v6061)
  t411 = extract<31:24>(v6061)
  t412 = extract<23:16>(v6061)
  t413 = extract<15:8>(v6061)
  t414 = extract<63:56>(v5716)
  t415 = extract<55:48>(v5716)
  t416 = extract<47:40>(v5716)
  t417 = extract<39:32>(v5716)
  t418 = extract<31:24>(v5716)
  t419 = extract<23:16>(v5716)
  t420 = extract<15:8>(v5716)
  t421 = extract<63:56>(v6156)
  t422 = extract<55:48>(v6156)
  t423 = extract<47:40>(v6156)
  t424 = extract<39:32>(v6156)
  t425 = extract<63:56>(v6242)
  t426 = extract<55:48>(v6242)
  t427 = extract<47:40>(v6242)
  t428 = extract<39:32>(v6242)
  t429 = extract<31:24>(v6242)
  t430 = extract<23:16>(v6242)
  t431 = extract<15:8>(v6242)
  t432 = (0x487d4033 - extract<31:0>(v6355))
  t433 = extract<31:0>(v6355)
  t434 = extract<63:56>(v6457)
  t435 = extract<55:48>(v6457)
  t436 = extract<47:40>(v6457)
  t437 = extract<39:32>(v6457)
  t438 = extract<31:24>(v6355)
  t439 = extract<23:16>(v6355)
  t440 = extract<15:8>(v6355)
  t441 = (0x6f3ec343 - extract<31:0>(v6476))
  t442 = extract<31:0>(v6476)
  t443 = (0x69689c70 - v6456)
  t444 = (0x819b8cc1 - v6503)
  t445 = (0x7de358d6 - extract<31:0>(v6355))
  t446 = (0x289415df - v6503)
  t447 = extract<63:56>(v6874)
  t448 = extract<55:48>(v6874)
  t449 = extract<47:40>(v6874)
  t450 = extract<39:32>(v6874)
  t451 = extract<31:24>(v6874)
  t452 = extract<23:16>(v6874)
  t453 = extract<15:8>(v6874)
  t454 = extract<31:0>(v4943)
  t455 = extract<63:56>(v7206)
  t456 = extract<55:48>(v7206)
  t457 = extract<47:40>(v7206)
  t458 = extract<39:32>(v7206)
  t459 = extract<31:24>(v7206)
  t460 = extract<23:16>(v7206)
  t461 = extract<15:8>(v7206)
  t462 = extract<63:56>(v7311)
  t463 = extract<55:48>(v7311)
  t464 = extract<47:40>(v7311)
  t465 = extract<39:32>(v7311)
  t466 = extract<31:24>(v7311)
  t467 = extract<23:16>(v7311)
  t468 = extract<15:8>(v7311)
  t469 = extract<31:0>(v7330)
  t470 = extract<63:56>(v7403)
  t471 = extract<55:48>(v7403)
  t472 = extract<47:40>(v7403)
  t473 = extract<39:32>(v7403)
  t474 = extract<31:24>(v7403)
  t475 = extract<23:16>(v7403)
  t476 = extract<15:8>(v7403)
  t477 = (extract<31:0>(v7431) - v6456)
  t478 = (0x445e5ba2 - v6503)
  t479 = (v7506 + 0x768e1dc5)
  t480 = extract<31:24>(v6476)
  t481 = extract<23:16>(v6476)
  t482 = extract<15:8>(v6476)
  t483 = extract<7:0>(v6476)
  t484 = (extract<31:0>(v7573) + 0x55fb24fa)
  t485 = extract<63:56>(v7872)
  t486 = extract<55:48>(v7872)
  t487 = extract<47:40>(v7872)
  t488 = extract<39:32>(v7872)
  t489 = extract<31:24>(v7872)
  t490 = extract<23:16>(v7872)
  t491 = extract<15:8>(v7872)
  t492 = extract<63:56>(v7880)
  t493 = extract<55:48>(v7880)
  t494 = extract<47:40>(v7880)
  t495 = extract<39:32>(v7880)
  t496 = extract<31:24>(v7880)
  t497 = extract<23:16>(v7880)
  t498 = extract<15:8>(v7880)
  t499 = extract<63:56>(v7912)
  t500 = extract<55:48>(v7912)
  t501 = extract<47:40>(v7912)
  t502 = extract<39:32>(v7912)
  t503 = extract<31:24>(v7912)
  t504 = extract<23:16>(v7912)
  t505 = extract<15:8>(v7912)
  t506 = extract<63:56>(v7910)
  t507 = extract<55:48>(v7910)
  t508 = extract<47:40>(v7910)
  t509 = extract<39:32>(v7910)
  t510 = extract<31:24>(v7910)
  t511 = extract<23:16>(v7910)
  t512 = extract<15:8>(v7910)
  t513 = extract<63:56>(v7866)
  t514 = extract<55:48>(v7866)
  t515 = extract<47:40>(v7866)
  t516 = extract<39:32>(v7866)
  t517 = extract<31:24>(v7866)
  t518 = extract<23:16>(v7866)
  t519 = extract<15:8>(v7866)
  t520 = extract<63:56>(v7896)
  t521 = extract<55:48>(v7896)
  t522 = extract<47:40>(v7896)
  t523 = extract<39:32>(v7896)
  t524 = extract<31:24>(v7896)
  t525 = extract<23:16>(v7896)
  t526 = extract<15:8>(v7896)
  t527 = extract<63:56>(v7894)
  t528 = extract<55:48>(v7894)
  t529 = extract<47:40>(v7894)
  t530 = extract<39:32>(v7894)
  t531 = extract<31:24>(v7894)
  t532 = extract<23:16>(v7894)
  t533 = extract<15:8>(v7894)
  t534 = extract<63:56>(v7994)
  t535 = extract<55:48>(v7994)
  t536 = extract<47:40>(v7994)
  t537 = extract<39:32>(v7994)
  t538 = extract<31:24>(v7994)
  t539 = extract<23:16>(v7994)
  t540 = extract<15:8>(v7994)
  t541 = extract<63:56>(v8079)
  t542 = extract<55:48>(v8079)
  t543 = extract<47:40>(v8079)
  t544 = extract<39:32>(v8079)
  t545 = extract<31:24>(v8079)
  t546 = extract<23:16>(v8079)
  t547 = extract<15:8>(v8079)
  t548 = extract<63:56>(v7902)
  t549 = extract<55:48>(v7902)
  t550 = extract<47:40>(v7902)
  t551 = extract<39:32>(v7902)
  t552 = extract<31:24>(v7902)
  t553 = extract<23:16>(v7902)
  t554 = extract<15:8>(v7902)
  t555 = extract<63:56>(v8086)
  t556 = extract<55:48>(v8086)
  t557 = extract<47:40>(v8086)
  t558 = extract<39:32>(v8086)
  t559 = extract<31:24>(v8086)
  t560 = extract<23:16>(v8086)
  t561 = extract<15:8>(v8086)
  t562 = (extract<31:0>(v8266) * 0xcdddc476)
  t563 = (v8289 ^ 0xffffffff)
  t564 = (v8296 - 0xe2eaae55)
  t565 = extract<63:56>(v8279)
  t566 = extract<55:48>(v8279)
  t567 = extract<47:40>(v8279)
  t568 = extract<39:32>(v8279)
  t569 = extract<31:24>(v8279)
  t570 = extract<23:16>(v8279)
  t571 = extract<15:8>(v8279)
  t572 = extract<63:56>(v8218)
  t573 = extract<55:48>(v8218)
  t574 = extract<47:40>(v8218)
  t575 = extract<39:32>(v8218)
  t576 = extract<31:24>(v8218)
  t577 = extract<23:16>(v8218)
  t578 = extract<15:8>(v8218)
  t579 = extract<63:56>(v8290)
  t580 = extract<55:48>(v8290)
  t581 = extract<47:40>(v8290)
  t582 = extract<39:32>(v8290)
  t583 = extract<31:24>(v8289)
  t584 = extract<23:16>(v8289)
  t585 = extract<15:8>(v8289)
  t586 = extract<63:56>(v8471)
  t587 = extract<55:48>(v8471)
  t588 = extract<47:40>(v8471)
  t589 = extract<39:32>(v8471)
  t590 = extract<31:24>(v8471)
  t591 = extract<23:16>(v8471)
  t592 = extract<15:8>(v8471)
  t593 = extract<63:56>(v8521)
  t594 = extract<55:48>(v8521)
  t595 = extract<47:40>(v8521)
  t596 = extract<39:32>(v8521)
  t597 = extract<31:24>(v8521)
  t598 = extract<23:16>(v8521)
  t599 = extract<15:8>(v8521)
  t600 = (v8726 & v8711)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c04edf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fcb892: mov rbp, rsp
    rbp = v2796;

    // 0x140fcb89c: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140fcb8a4: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2757;

    // 0x140fcb8fe: mov rdi, rcx
    rdi = v2895;

    // 0x140fcb905: mov r15, rsi
    r15 = v2862;

    // 0x140fcb91a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140fcb932: sub r8, rdi
    r8 = v2941;

    // 0x140fcb946: mov rbx, rax
    rbx = v2928;

    // 0x140fcb95c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140fcb975: sub rcx, rdi
    rcx = v2895;

    // 0x140fcb978: sub rcx, r9
    rcx = v3027;

    // 0x140fcb982: add r14, rdi
    r14 = v3047;

    // 0x140fcb985: add r14, r9
    r14 = v3055;

    // 0x140fcb988: add r14, rcx
    r14 = v3063;

    // 0x140fcb9a9: mov rax, r11
    rax = v2820;

    // 0x140fcb9d0: mov r10, rsi
    r10 = v3142;

    // 0x140fcb9dd: mov r9, rdx
    r9 = v2930;

    // 0x140fcb9e0: xor r9, r8
    r9 = t1;

    // 0x140fcb9e3: imul r9, r8
    r9 = t2;

    // 0x140fcb9e7: mov rcx, r9
    rcx = v3163;

    // 0x140fcb9ea: shr rcx, 0x3c
    rcx = t3;

    // 0x140fcb9ee: mov rsi, r9
    rsi = v3163;

    // 0x140fcb9f1: shr rsi, 0x20
    rsi = t4;

    // 0x140fcb9f5: shr rsi, cl
    rsi = t5;

    // 0x140fcb9f8: add r10, rdi
    r10 = v3150;

    // 0x140fcb9ff: xor rsi, r9
    rsi = t6;

    // 0x140fcba02: imul rsi, r8
    rsi = t7;

    // 0x140fcba06: mov rbx, rsi
    rbx = v3218;

    // 0x140fcba13: mov r9, rdx
    r9 = v2930;

    // 0x140fcba16: xor r9, rdi
    r9 = t8;

    // 0x140fcba19: imul r9, rdi
    r9 = t9;

    // 0x140fcba1d: mov rcx, r9
    rcx = v3235;

    // 0x140fcba20: shr rcx, 0x3c
    rcx = t10;

    // 0x140fcba24: mov r8, r9
    r8 = v3235;

    // 0x140fcba27: shr r8, 0x20
    r8 = t11;

    // 0x140fcba2b: shr r8, cl
    r8 = t12;

    // 0x140fcba2e: xor r8, r9
    r8 = t13;

    // 0x140fcba3b: mov r10, rdx
    r10 = v2930;

    // 0x140fcba3e: xor r10, r9
    r10 = t14;

    // 0x140fcba41: imul r10, r9
    r10 = t15;

    // 0x140fcba45: mov rcx, r10
    rcx = v3282;

    // 0x140fcba48: shr rcx, 0x3c
    rcx = t16;

    // 0x140fcba4c: mov r11, r10
    r11 = v3282;

    // 0x140fcba4f: shr r11, 0x20
    r11 = t17;

    // 0x140fcba53: shr r11, cl
    r11 = t18;

    // 0x140fcba56: imul r8, rdi
    r8 = t19;

    // 0x140fcba5a: xor r11, r10
    r11 = t20;

    // 0x140fcba5d: imul r11, r9
    r11 = t21;

    // 0x140fcba6e: mov r13, rax
    r13 = v3108;

    // 0x140fcba75: add rsi, qword ptr [r12 + 0x120]
    rsi = t22;

    // 0x140fcba8e: sub rcx, rsi
    rcx = t23;

    // 0x140fcba98: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140fcbaa0: add rsi, rcx
    rsi = t24;

    // 0x140fcbaaa: xor rbx, r8
    rbx = t25;

    // 0x140fcbabb: add rdi, rbx
    rdi = t26;

    // 0x140fcbabe: xor r11, r8
    r11 = t27;

    // 0x140fcbacd: xor r9, r11
    r9 = t28;

    // 0x140fcbad0: setne al
    rax = t29;

    // 0x140fcbae1: mov r11, rdx
    r11 = v2930;

    // 0x140fcbae4: xor r11, r10
    r11 = t30;

    // 0x140fcbae7: imul r11, r10
    r11 = t31;

    // 0x140fcbaeb: mov rcx, r11
    rcx = v3484;

    // 0x140fcbaee: shr rcx, 0x3c
    rcx = t32;

    // 0x140fcbaf2: mov rbx, r11
    rbx = v3484;

    // 0x140fcbaf5: shr rbx, 0x20
    rbx = t33;

    // 0x140fcbaf9: shr rbx, cl
    rbx = t34;

    // 0x140fcbafc: xor rbx, r11
    rbx = t35;

    // 0x140fcbaff: imul rbx, r10
    rbx = t36;

    // 0x140fcbb03: xor rbx, r8
    rbx = t37;

    // 0x140fcbb12: xor rcx, rbx
    rcx = t38;

    // 0x140fcbb15: setne al
    rax = t39;

    // 0x140fcbb1e: or rcx, r9
    rcx = t40;

    // 0x140fcbb21: sete bl
    rbx = t41;

    // 0x140fcbb2e: xor rdx, r9
    rdx = t42;

    // 0x140fcbb31: imul rdx, r9
    rdx = t43;

    // 0x140fcbb35: mov rcx, rdx
    rcx = v3585;

    // 0x140fcbb38: shr rcx, 0x3c
    rcx = t44;

    // 0x140fcbb3c: mov r10, rdx
    r10 = v3585;

    // 0x140fcbb3f: shr r10, 0x20
    r10 = t45;

    // 0x140fcbb43: shr r10, cl
    r10 = t46;

    // 0x140fcbb46: xor r10, rdx
    r10 = t47;

    // 0x140fcbb49: imul r10, r9
    r10 = t48;

    // 0x140fcbb4d: xor r10, r8
    r10 = t49;

    // 0x140fcbb5f: setne al
    rax = t50;

    // 0x140fcbb6b: sete cl
    rcx = t51;

    // 0x140fcbb6e: and ecx, ebx
    rcx = t52;

    // 0x140fcbb70: mov rax, rcx
    rax = v3667;

    // 0x140fcbb7a: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x140fcbb8c: mov r10, rdx
    r10 = v3687;

    // 0x140fcbb96: mov rcx, r10
    rcx = v3700;

    // 0x140fcbb9d: mov r9, r10
    r9 = v3700;

    // 0x140fcbbb4: mov r11, rdx
    r11 = v3687;

    // 0x140fcbbbe: mov rcx, r11
    rcx = v3747;

    // 0x140fcbbc5: mov r14, r11
    r14 = v3747;

    // 0x140fcbbda: imul rdi, rax
    rdi = t53;

    // 0x140fcbbf2: sub r8, rdi
    r8 = t54;

    // 0x140fcbc22: mov r11, rdx
    r11 = v3687;

    // 0x140fcbc2c: mov rcx, r11
    rcx = v3879;

    // 0x140fcbc33: mov r14, r11
    r14 = v3879;

    // 0x140fcbc68: mov r14, rdx
    r14 = v3687;

    // 0x140fcbc72: mov rcx, r14
    rcx = v3963;

    // 0x140fcbc79: mov r15, r14
    r15 = v3963;

    // 0x140fcbcb4: mov rbx, rdx
    rbx = v3687;

    // 0x140fcbcbe: mov rcx, rbx
    rcx = v4056;

    // 0x140fcbcc5: mov r10, rbx
    r10 = v4056;

    // 0x140fcbcd9: mov r15, rdx
    r15 = v3687;

    // 0x140fcbce3: mov rcx, r15
    rcx = v4096;

    // 0x140fcbcea: mov r13, r12
    r13 = v2673;

    // 0x140fcbced: mov r12, r15
    r12 = v4096;

    // 0x140fcbd15: setne sil
    rsi = t55;

    // 0x140fcbd27: mov rbx, rdx
    rbx = v3687;

    // 0x140fcbd31: mov rcx, rbx
    rcx = v4183;

    // 0x140fcbd38: mov r14, rbx
    r14 = v4183;

    // 0x140fcbd6b: mov rbx, rdx
    rbx = v3687;

    // 0x140fcbd75: mov rcx, rbx
    rcx = v4257;

    // 0x140fcbd7c: mov r14, rbx
    r14 = v4257;

    // 0x140fcbdbc: mov rcx, rdx
    rcx = v4338;

    // 0x140fcbdc3: mov rsi, rdx
    rsi = v4338;

    // 0x140fcbdde: add r8, rdi
    r8 = v3791;

    // 0x140fcbde1: mov rcx, rsi
    rcx = v4378;

    // 0x140fcbde4: sub rcx, r8
    rcx = t56;

    // 0x140fcbdf1: add rbx, rcx
    rbx = t57;

    // 0x140fcbdfd: mov rax, rcx
    rax = v4433;

    // 0x140fcbe07: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x140fcbe18: mov rdi, rcx
    rdi = v4453;

    // 0x140fcbe1b: mov rsi, rcx
    rsi = v4453;

    // 0x140fcbe1e: xor rdi, rdx
    rdi = v4455;

    // 0x140fcbe25: mov rcx, rdi
    rcx = v4468;

    // 0x140fcbe2c: mov r9, rdi
    r9 = v4468;

    // 0x140fcbe3a: add rbx, r8
    rbx = v4396;

    // 0x140fcbe4e: mov r8, rsi
    r8 = v4459;

    // 0x140fcbe51: xor r8, rdx
    r8 = v4520;

    // 0x140fcbe58: mov rcx, r8
    rcx = v4531;

    // 0x140fcbe5f: mov rdi, r8
    rdi = v4531;

    // 0x140fcbe70: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2928;

    // 0x140fcbe83: sub r8, rbx
    r8 = t58;

    // 0x140fcbe94: mov r14, r8
    r14 = v4605;

    // 0x140fcbeb5: mov r10, rsi
    r10 = v4459;

    // 0x140fcbeb8: xor r10, r9
    r10 = v4630;

    // 0x140fcbebf: mov rcx, r10
    rcx = v4641;

    // 0x140fcbec6: mov r11, r10
    r11 = v4641;

    // 0x140fcbf00: mov r10, rsi
    r10 = v4459;

    // 0x140fcbf03: xor r10, r9
    r10 = v4714;

    // 0x140fcbf0a: mov rcx, r10
    rcx = v4736;

    // 0x140fcbf11: mov r11, r10
    r11 = v4736;

    // 0x140fcbf42: mov r8, rcx
    r8 = v4806;

    // 0x140fcbf56: mov r9, rsi
    r9 = v4459;

    // 0x140fcbf59: xor r9, rax
    r9 = v4826;

    // 0x140fcbf60: mov rcx, r9
    rcx = v4837;

    // 0x140fcbf67: mov rdx, r9
    rdx = v4837;

    // 0x140fcbf7f: mov rax, rdx
    rax = v4877;

    // 0x140fcbf82: sub rax, rbx
    rax = t59;

    // 0x140fcbf89: mov rdx, r14
    rdx = v4609;

    // 0x140fcbf90: sub rax, r14
    rax = v4897;

    // 0x140fcbf93: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x140fcbfa1: mov r11, rcx
    r11 = v4937;

    // 0x140fcbfa4: mov rsi, rcx
    rsi = v4937;

    // 0x140fcbfa7: xor r11, r10
    r11 = t60;

    // 0x140fcbfaa: imul r11, r10
    r11 = t61;

    // 0x140fcbfae: mov rcx, r11
    rcx = v4952;

    // 0x140fcbfb1: shr rcx, 0x3c
    rcx = t62;

    // 0x140fcbfb5: mov r9, r11
    r9 = v4952;

    // 0x140fcbfb8: shr r9, 0x20
    r9 = t63;

    // 0x140fcbfbc: shr r9, cl
    r9 = t64;

    // 0x140fcbfc9: add rdi, rax
    rdi = t65;

    // 0x140fcbfcc: xor r9, r11
    r9 = t66;

    // 0x140fcbfcf: imul r9, r10
    r9 = t67;

    // 0x140fcbfdd: mov r10, rsi
    r10 = v4943;

    // 0x140fcbfe0: xor r10, rax
    r10 = t68;

    // 0x140fcbfe3: imul r10, rax
    r10 = t69;

    // 0x140fcbfe7: mov rcx, r10
    rcx = v5013;

    // 0x140fcbfea: shr rcx, 0x3c
    rcx = t70;

    // 0x140fcbfee: mov r11, r10
    r11 = v5013;

    // 0x140fcbff1: shr r11, 0x20
    r11 = t71;

    // 0x140fcbff5: shr r11, cl
    r11 = t72;

    // 0x140fcbff8: xor r11, r10
    r11 = t73;

    // 0x140fcbffb: imul r11, rax
    r11 = t74;

    // 0x140fcbfff: xor r11, r9
    r11 = t75;

    // 0x140fcc00c: xor rax, r11
    rax = t76;

    // 0x140fcc019: mov r14, rsi
    r14 = v4943;

    // 0x140fcc01c: xor r14, r11
    r14 = t77;

    // 0x140fcc01f: imul r14, r11
    r14 = t78;

    // 0x140fcc023: mov rcx, r14
    rcx = v5080;

    // 0x140fcc026: shr rcx, 0x3c
    rcx = t79;

    // 0x140fcc02a: mov r10, r14
    r10 = v5080;

    // 0x140fcc02d: shr r10, 0x20
    r10 = t80;

    // 0x140fcc031: shr r10, cl
    r10 = t81;

    // 0x140fcc034: xor r10, r14
    r10 = t82;

    // 0x140fcc037: imul r10, r11
    r10 = t83;

    // 0x140fcc03b: xor r10, r9
    r10 = t84;

    // 0x140fcc048: mov r14, rsi
    r14 = v4943;

    // 0x140fcc04b: mov r12, rsi
    r12 = v4943;

    // 0x140fcc055: xor r14, r11
    r14 = t85;

    // 0x140fcc058: imul r14, r11
    r14 = t86;

    // 0x140fcc05c: mov rcx, r14
    rcx = v5151;

    // 0x140fcc05f: shr rcx, 0x3c
    rcx = t87;

    // 0x140fcc063: mov r15, r14
    r15 = v5151;

    // 0x140fcc066: shr r15, 0x20
    r15 = t88;

    // 0x140fcc06a: shr r15, cl
    r15 = t89;

    // 0x140fcc077: xor rcx, r10
    rcx = t90;

    // 0x140fcc07a: or rcx, rax
    rcx = t91;

    // 0x140fcc07d: xor r15, r14
    r15 = t92;

    // 0x140fcc080: imul r15, r11
    r15 = t93;

    // 0x140fcc084: xor r15, r9
    r15 = t94;

    // 0x140fcc091: xor rax, r15
    rax = t95;

    // 0x140fcc098: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3014;

    // 0x140fcc0aa: add r10, rbx
    r10 = v4501;

    // 0x140fcc0b7: sub r11, r10
    r11 = t96;

    // 0x140fcc0c8: or rax, rcx
    rax = t97;

    // 0x140fcc0cb: sete sil
    rsi = t98;

    // 0x140fcc0d9: xor r12, r15
    r12 = t99;

    // 0x140fcc0dc: imul r12, r15
    r12 = t100;

    // 0x140fcc0e0: mov rcx, r12
    rcx = v5300;

    // 0x140fcc0e3: shr rcx, 0x3c
    rcx = t101;

    // 0x140fcc0e7: mov r14, r12
    r14 = v5300;

    // 0x140fcc0ea: shr r14, 0x20
    r14 = t102;

    // 0x140fcc0ee: shr r14, cl
    r14 = t103;

    // 0x140fcc0f8: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140fcc103: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x140fcc107: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x140fcc112: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x140fcc120: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x140fcc138: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3071;

    // 0x140fcc13c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3192;

    // 0x140fcc145: xor r14, r12
    r14 = t104;

    // 0x140fcc148: imul r14, r15
    r14 = t105;

    // 0x140fcc14c: xor r14, r9
    r14 = t106;

    // 0x140fcc14f: sub r14, qword ptr [rbp - 0x50]
    r14 = t107;

    // 0x140fcc153: sub r14, qword ptr [rbp - 0x48]
    r14 = v5429;

    // 0x140fcc157: sub r14, rdi
    r14 = v5437;

    // 0x140fcc15a: sub r14, r11
    r14 = v5445;

    // 0x140fcc167: add rdx, r14
    rdx = t108;

    // 0x140fcc16a: add r10, rax
    r10 = t109;

    // 0x140fcc16d: add r10, r11
    r10 = v5471;

    // 0x140fcc17a: add rdi, r10
    rdi = t110;

    // 0x140fcc184: mov r8, rsi
    r8 = v5497;

    // 0x140fcc18b: add rdi, rdx
    rdi = v5489;

    // 0x140fcc19c: mov rax, qword ptr [rbp - 0x18]
    rax = v3108;

    // 0x140fcc1a3: sub rcx, rsi
    rcx = t111;

    // 0x140fcc1b0: add rdx, rcx
    rdx = t112;

    // 0x140fcc1b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3825;

    // 0x140fcc1ba: or rcx, qword ptr [rbp - 0x98]
    rcx = v3667;

    // 0x140fcc1c5: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4433;

    // 0x140fcc1cc: or rdi, rcx
    rdi = v5571;

    // 0x140fcc1cf: imul rdi, rdx
    rdi = t113;

    // 0x140fcc1e3: sub rcx, rdi
    rcx = t114;

    // 0x140fcc1f0: add r9, rcx
    r9 = t115;

    // 0x140fcc1f3: mov rax, qword ptr [rbp - 0xe8]
    rax = v4592;

    // 0x140fcc1fe: mov rcx, r8
    rcx = v5508;

    // 0x140fcc201: or rcx, qword ptr [rbp - 0x10]
    rcx = v5258;

    // 0x140fcc209: or rcx, qword ptr [rbp - 0x88]
    rcx = v4806;

    // 0x140fcc210: sub rdx, rdi
    rdx = t116;

    // 0x140fcc213: sub rdx, r9
    rdx = v5670;

    // 0x140fcc21a: add rdi, rsi
    rdi = t117;

    // 0x140fcc21d: add rdi, r9
    rdi = v5690;

    // 0x140fcc22a: add rcx, rdi
    rcx = t118;

    // 0x140fcc22d: add rcx, rdx
    rcx = v5708;

    // 0x140fcc235: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4459;

    // 0x140fcc23c: mov r15, rsi
    r15 = v5726;

    // 0x140fcc242: mov r12, rsi
    r12 = v5726;

    // 0x140fcc245: mov r8, rsi
    r8 = v5726;

    // 0x140fcc256: mov rbx, r10
    rbx = v5755;

    // 0x140fcc264: add rbx, rdi
    rbx = v5768;

    // 0x140fcc26e: mov rdx, r14
    rdx = v5780;

    // 0x140fcc275: add rdx, rbx
    rdx = v5772;

    // 0x140fcc292: mov r13, rdx
    r13 = v5793;

    // 0x140fcc298: mov r9, rdx
    r9 = v5793;

    // 0x140fcc29b: add rdx, r11
    rdx = v5817;

    // 0x140fcc29e: add r13, r13
    r13 = v5821;

    // 0x140fcc2a1: mov r11, rdx
    r11 = v5830;

    // 0x140fcc2a4: sub rdx, r13
    rdx = v5830;

    // 0x140fcc2e0: mov r12, r8
    r12 = v5739;

    // 0x140fcc2e3: mov r15, r8
    r15 = v5739;

    // 0x140fcc2f7: mov r10, rsi
    r10 = v5810;

    // 0x140fcc32b: mov r8, qword ptr [rbp - 0x90]
    r8 = v4109;

    // 0x140fcc332: mov r9, qword ptr [rbp - 0x48]
    r9 = v5521;

    // 0x140fcc351: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4806;

    // 0x140fcc358: mov r13, rax
    r13 = v5637;

    // 0x140fcc35b: or rcx, rax
    rcx = v5637;

    // 0x140fcc365: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5571;

    // 0x140fcc369: or rdx, rcx
    rdx = v6145;

    // 0x140fcc36c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4433;

    // 0x140fcc373: or rdx, r11
    rdx = v6147;

    // 0x140fcc37a: mov rax, qword ptr [rbp - 0xe0]
    rax = v5355;

    // 0x140fcc381: sub rax, r10
    rax = t119;

    // 0x140fcc384: mov rcx, rax
    rcx = v6176;

    // 0x140fcc387: imul rcx, rdx
    rcx = t120;

    // 0x140fcc391: lea rsi, [rcx + r10]
    rsi = t121;

    // 0x140fcc395: sub rdx, rcx
    rdx = t122;

    // 0x140fcc398: sub rax, rcx
    rax = t123;

    // 0x140fcc3a0: add rsi, rdx
    rsi = v6200;

    // 0x140fcc3a3: sub rax, rdx
    rax = v6210;

    // 0x140fcc3ab: add rax, rsi
    rax = v6222;

    // 0x140fcc3b2: mov rax, qword ptr [rbp - 0x70]
    rax = v3649;

    // 0x140fcc3b6: or rax, qword ptr [rbp - 0x80]
    rax = t124;

    // 0x140fcc3ba: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3460;

    // 0x140fcc3be: or rsi, rax
    rsi = t125;

    // 0x140fcc3cb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3108;

    // 0x140fcc3df: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3667;

    // 0x140fcc3e6: mov rax, rdi
    rax = v6300;

    // 0x140fcc3ff: mov rax, r10
    rax = v6321;

    // 0x140fcc402: sub rax, r12
    rax = v6325;

    // 0x140fcc405: add rbx, rax
    rbx = v6292;

    // 0x140fcc412: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5340;

    // 0x140fcc41c: add rax, qword ptr [rbp - 0x40]
    rax = t126;

    // 0x140fcc420: mov cl, byte ptr [rbp - 0x60]
    rcx = t127;

    // 0x140fcc423: or cl, byte ptr [rbp - 0x78]
    rcx = t127;

    // 0x140fcc426: or cl, byte ptr [rbp - 8]
    rcx = t127;

    // 0x140fcc44b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2909;

    // 0x140fcc462: sub r8d, eax
    r8 = t128;

    // 0x140fcc469: add r8d, eax
    r8 = t129;

    // 0x140fcc470: shr rax, 0x20
    rax = t130;

    // 0x140fcc478: sub r14d, eax
    r14 = t131;

    // 0x140fcc47f: add r14d, eax
    r14 = t132;

    // 0x140fcc487: sub eax, r8d
    rax = t133;

    // 0x140fcc496: sub eax, r14d
    rax = t134;

    // 0x140fcc4aa: imul r9, rdi
    r9 = t135;

    // 0x140fcc4ae: mov r8, rsi
    r8 = v6272;

    // 0x140fcc4b1: mov rax, r13
    rax = v6125;

    // 0x140fcc4b4: or r8, r13
    r8 = v6570;

    // 0x140fcc4b7: mov rdx, r11
    rdx = v6154;

    // 0x140fcc4ba: or rdx, r13
    rdx = v6125;

    // 0x140fcc4c7: add rdi, r9
    rdi = t136;

    // 0x140fcc4ca: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3825;

    // 0x140fcc4d9: sub r9, rdi
    r9 = v6566;

    // 0x140fcc4e6: add rdi, r9
    rdi = t137;

    // 0x140fcc4f1: mov r13, r11
    r13 = v6154;

    // 0x140fcc4f4: sub r9, rdi
    r9 = v6617;

    // 0x140fcc501: add rcx, r9
    rcx = t138;

    // 0x140fcc510: sub r10, rbx
    r10 = v6321;

    // 0x140fcc513: mov r12, rbx
    r12 = v6685;

    // 0x140fcc524: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4459;

    // 0x140fcc52f: add rax, r10
    rax = v6689;

    // 0x140fcc532: sub rax, rdx
    rax = v6711;

    // 0x140fcc535: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4806;

    // 0x140fcc543: sub ebx, dword ptr [rbp - 0x40]
    rbx = t139;

    // 0x140fcc546: sub ebx, dword ptr [rbp - 0x38]
    rbx = t139;

    // 0x140fcc550: sub r15d, r14d
    r15 = t140;

    // 0x140fcc553: sub r15d, dword ptr [rbp - 0x30]
    r15 = t140;

    // 0x140fcc55f: sub r9, rcx
    r9 = v6652;

    // 0x140fcc56c: add rcx, r9
    rcx = t141;

    // 0x140fcc577: or r8, rsi
    r8 = v6574;

    // 0x140fcc57a: mov r15, qword ptr [rbp - 0x50]
    r15 = v5645;

    // 0x140fcc57e: or r8, r15
    r8 = v6828;

    // 0x140fcc581: or rdi, r13
    rdi = v6650;

    // 0x140fcc584: or rdi, r8
    rdi = v6837;

    // 0x140fcc591: imul rcx, rdi
    rcx = t142;

    // 0x140fcc59f: add rdi, rcx
    rdi = t143;

    // 0x140fcc5a2: imul rdi, qword ptr [rbp - 0x118]
    rdi = t144;

    // 0x140fcc5aa: mov r8, qword ptr [rbp - 0x90]
    r8 = v4109;

    // 0x140fcc5c7: add rcx, r11
    rcx = v6705;

    // 0x140fcc5ca: add rcx, r12
    rcx = v6697;

    // 0x140fcc5cd: mov edi, dword ptr [rbp - 0xc8]
    rdi = t145;

    // 0x140fcc5d3: add rdi, r10
    rdi = v6914;

    // 0x140fcc5d6: sub rdi, r11
    rdi = v6916;

    // 0x140fcc5d9: sub rdi, rdx
    rdi = v6924;

    // 0x140fcc5dc: add rdx, rax
    rdx = v6729;

    // 0x140fcc5df: sub rdi, rax
    rdi = v6932;

    // 0x140fcc5e2: add rcx, rdx
    rcx = v6940;

    // 0x140fcc5e5: sub r10, rdx
    r10 = v6689;

    // 0x140fcc5ed: add rcx, rdi
    rcx = v6972;

    // 0x140fcc5f0: sub r10, rdi
    r10 = v6964;

    // 0x140fcc5f8: add r10, rcx
    r10 = v6976;

    // 0x140fcc60c: mov rax, qword ptr [rbp - 0x98]
    rax = v3667;

    // 0x140fcc613: imul r8, rax
    r8 = t146;

    // 0x140fcc617: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3369;

    // 0x140fcc61e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5368;

    // 0x140fcc625: lea rdx, [rcx + r12]
    rdx = t147;

    // 0x140fcc629: imul rax, rdx
    rax = t148;

    // 0x140fcc637: imul rdi, r12
    rdi = t149;

    // 0x140fcc63b: add rdi, rcx
    rdi = t150;

    // 0x140fcc63e: sub rdi, rax
    rdi = t151;

    // 0x140fcc64f: imul r10, r12
    r10 = t152;

    // 0x140fcc653: add r10, rcx
    r10 = t153;

    // 0x140fcc656: sub r10, rax
    r10 = t154;

    // 0x140fcc659: add rax, rdi
    rax = v7029;

    // 0x140fcc65c: sub r10, rdi
    r10 = v7073;

    // 0x140fcc669: add rdi, qword ptr [rbp - 0x108]
    rdi = t155;

    // 0x140fcc670: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3108;

    // 0x140fcc679: sub rdx, rax
    rdx = t156;

    // 0x140fcc682: or rcx, r13
    rcx = v7128;

    // 0x140fcc689: sub r10, r13
    r10 = v7089;

    // 0x140fcc68c: sub rdx, r13
    rdx = v7118;

    // 0x140fcc68f: add rax, rdi
    rax = t157;

    // 0x140fcc692: add rax, r13
    rax = v7162;

    // 0x140fcc695: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6127;

    // 0x140fcc6a0: sub rdx, r10
    rdx = v7154;

    // 0x140fcc6a3: add rax, r10
    rax = v7170;

    // 0x140fcc6a6: mov r11, r15
    r11 = v6835;

    // 0x140fcc6ad: add rax, rdx
    rax = v7192;

    // 0x140fcc6b0: mov r15, qword ptr [rbp - 0x90]
    r15 = v4109;

    // 0x140fcc6cc: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5381;

    // 0x140fcc6d3: imul rdx, r13
    rdx = t158;

    // 0x140fcc6d7: imul rcx, r13
    rcx = v7231;

    // 0x140fcc6e5: mov r10, rcx
    r10 = v7237;

    // 0x140fcc6e8: imul r10, r12
    r10 = t159;

    // 0x140fcc6ec: add r10, rdx
    r10 = t160;

    // 0x140fcc6ef: imul rcx, rax
    rcx = t161;

    // 0x140fcc6fd: imul rax, r13
    rax = t162;

    // 0x140fcc701: add rax, rcx
    rax = t163;

    // 0x140fcc708: imul r13, r12
    r13 = t164;

    // 0x140fcc70c: add r13, rcx
    r13 = t165;

    // 0x140fcc70f: add r10, rax
    r10 = v7249;

    // 0x140fcc712: sub r13, rax
    r13 = v7283;

    // 0x140fcc719: add r13, r10
    r13 = v7291;

    // 0x140fcc723: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5368;

    // 0x140fcc72a: mov eax, r12d
    rax = t166;

    // 0x140fcc72d: add rax, qword ptr [rbp - 0xd8]
    rax = t167;

    // 0x140fcc734: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3390;

    // 0x140fcc73b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6156;

    // 0x140fcc73f: imul rdx, rcx
    rdx = t168;

    // 0x140fcc743: sub rax, rdx
    rax = t169;

    // 0x140fcc746: sub rcx, rdx
    rcx = t170;

    // 0x140fcc749: add rdx, rdi
    rdx = t171;

    // 0x140fcc74c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5258;

    // 0x140fcc754: sub rcx, rax
    rcx = v7359;

    // 0x140fcc757: add rdx, rax
    rdx = v7367;

    // 0x140fcc75a: mov r10, qword ptr [rbp - 0x28]
    r10 = v5497;

    // 0x140fcc762: add rdx, rcx
    rdx = v7389;

    // 0x140fcc777: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4943;

    // 0x140fcc77e: mov rax, qword ptr [rbp - 0x40]
    rax = v6457;

    // 0x140fcc782: sub ecx, eax
    rcx = t172;

    // 0x140fcc784: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6523;

    // 0x140fcc788: add eax, edx
    rax = t129;

    // 0x140fcc78a: sub ecx, edx
    rcx = t172;

    // 0x140fcc78c: add eax, ebx
    rax = t129;

    // 0x140fcc78e: sub ecx, ebx
    rcx = t172;

    // 0x140fcc794: add ecx, eax
    rcx = t129;

    // 0x140fcc79d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3108;

    // 0x140fcc7a7: sub ecx, r14d
    rcx = t173;

    // 0x140fcc7aa: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6549;

    // 0x140fcc7ae: lea eax, [r14 + rdx]
    rax = t132;

    // 0x140fcc7b2: sub ecx, edx
    rcx = t173;

    // 0x140fcc7b4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6780;

    // 0x140fcc7b8: add eax, edx
    rax = t132;

    // 0x140fcc7ba: sub ecx, edx
    rcx = t173;

    // 0x140fcc7bc: add ecx, 0x768e1dc5
    rcx = t174;

    // 0x140fcc7c6: add ecx, eax
    rcx = t132;

    // 0x140fcc7cf: mov rax, r12
    rax = v7330;

    // 0x140fcc7d2: add eax, 0x55fb24fa
    rax = t175;

    // 0x140fcc7e7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3001;

    // 0x140fcc7ee: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5340;

    // 0x140fcc84d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6813;

    // 0x140fcc851: sub r9, rdi
    r9 = v6795;

    // 0x140fcc85e: add rax, r9
    rax = t176;

    // 0x140fcc865: sub r9, rax
    r9 = v7714;

    // 0x140fcc872: add rcx, r9
    rcx = t177;

    // 0x140fcc879: add r8, rdx
    r8 = t178;

    // 0x140fcc87c: add r8, qword ptr [rbp - 0x78]
    r8 = v7758;

    // 0x140fcc880: add r8, qword ptr [rbp - 0x70]
    r8 = v7766;

    // 0x140fcc884: add r8, qword ptr [rbp - 0x68]
    r8 = v7774;

    // 0x140fcc888: add r8, rdi
    r8 = v7782;

    // 0x140fcc88b: add r8, rax
    r8 = v7790;

    // 0x140fcc88e: add r8, rcx
    r8 = v7798;

    // 0x140fcc89b: add rax, r8
    rax = t179;

    // 0x140fcc89e: add rax, qword ptr [rbp - 0x48]
    rax = t180;

    // 0x140fcc8a2: mov r12, r15
    r12 = v7214;

    // 0x140fcc8ac: pop rbp
    rbp = v2057;

    // 0x1403acaed: mov rsp, r12
    rsp = v7832;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5716;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6242;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6996;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7206;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7311;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7403;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7916;

    // 0x14001603c: mov rax, rcx
    rax = v7860;

    // 0x140016053: mov r10, rcx
    r10 = v7860;

    // 0x140016056: imul r10, r9
    r10 = t181;

    // 0x14001605a: mov rbx, r10
    rbx = v8004;

    // 0x14001605d: shr rbx, 0x20
    rbx = t182;

    // 0x140016061: mov rcx, r10
    rcx = v8004;

    // 0x140016064: shr rcx, 0x3c
    rcx = t183;

    // 0x140016068: shr rbx, cl
    rbx = t184;

    // 0x14001606b: xor rbx, r10
    rbx = t185;

    // 0x14001606e: imul rbx, r9
    rbx = t186;

    // 0x140016072: xor rbx, rax
    rbx = t187;

    // 0x14001608b: imul rcx, rbx
    rcx = t188;

    // 0x140016099: xor rdi, rax
    rdi = t189;

    // 0x14001609c: xor rdi, rcx
    rdi = t190;

    // 0x14001609f: imul rbx, rdx
    rbx = t191;

    // 0x1400160aa: sub rax, rbx
    rax = t192;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8079;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8100;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8100;

    // 0x1400bd978: imul rdx, rax
    rdx = t193;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8224;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t194;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8224;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t195;

    // 0x1400bd98a: shr r15, cl
    r15 = t196;

    // 0x1400bd997: xor r15, rdx
    r15 = t197;

    // 0x1400bd99a: imul r15, rax
    r15 = t198;

    // 0x1400bd99e: xor r15, rsi
    r15 = t199;

    // 0x1400bd9a1: imul r14, r15
    r14 = t200;

    // 0x1400bd9ac: neg r14
    r14 = t201;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t202;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t202;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t203;

    // 0x1400bd9d4: imul rax, r15
    rax = t204;

    // 0x1400bd9df: neg rax
    rax = t205;

    // 0x1400bd9f0: imul rax, r15
    rax = t206;

    // 0x1400bd9fb: neg rax
    rax = t207;

    // 0x1400bda0c: imul rax, r15
    rax = t208;

    // 0x1400bda1a: xor r8, rsi
    r8 = t209;

    // 0x1400bda1d: xor r8, rax
    r8 = t210;

    // 0x1400bda3b: imul rax, r15
    rax = t211;

    // 0x1400bda46: sub r10, rax
    r10 = t212;

    // 0x14014ff78: mov rsi, r8
    rsi = v8364;

    // 0x14014ff7b: mov rax, rcx
    rax = v8380;

    // 0x14014ff88: mov r10, rsi
    r10 = v8471;

    // 0x14014ff8b: imul r10, r8
    r10 = t213;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8479;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t214;

    // 0x14014ff96: mov rcx, r10
    rcx = v8479;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t215;

    // 0x14014ff9d: shr rbx, cl
    rbx = t216;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8347;

    // 0x14014ffa3: xor rbx, r10
    rbx = t217;

    // 0x14014ffa6: imul rbx, r8
    rbx = t218;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t219;

    // 0x14014ffb1: or rax, r9
    rax = v8373;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t220;

    // 0x14014ffc9: neg rcx
    rcx = t221;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t222;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t223;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t224;

    // 0x14014fff8: imul rdx, rbx
    rdx = t225;

    // 0x140150003: sub r9, rdx
    r9 = t226;

    // 0x140150006: mov rdx, rax
    rdx = v8535;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v8598;

    // 0x140097d94: mov rax, rcx
    rax = v8575;

    // 0x140097da1: mov r10, rcx
    r10 = v8575;

    // 0x140097da4: imul r10, rdx
    r10 = t227;

    // 0x140097da8: mov rsi, r10
    rsi = v8656;

    // 0x140097dab: shr rsi, 0x20
    rsi = t228;

    // 0x140097daf: mov rcx, r10
    rcx = v8656;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t229;

    // 0x140097db6: shr rsi, cl
    rsi = t230;

    // 0x140097db9: xor rsi, r10
    rsi = t231;

    // 0x140097dbc: imul rsi, rdx
    rsi = t232;

    // 0x140097dc0: xor rsi, rax
    rsi = t233;

    // 0x140097dcd: imul rax, rsi
    rax = t234;

    // 0x140097ddb: xor rcx, rax
    rcx = t235;

    // 0x140097de8: imul rax, rsi
    rax = t236;

    // 0x140097df6: xor r11, rax
    r11 = t237;

    // 0x140097e03: imul rax, rsi
    rax = t238;

    // 0x140097e11: xor rsi, rax
    rsi = t239;

    // 0x140097e14: mov r10, rcx
    r10 = v8711;

    // 0x140097e1c: mov rax, r10
    rax = v8748;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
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
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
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
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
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

    // 0x1404382b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c04ef0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c04efe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141c04f10: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141c04f25: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140fcb891: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fcb8c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe0926b44b02f10b3;

    // 0x140fcb8c6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140fcb8d6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe0926b44b02f10b4;

    // 0x140fcb8e7: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x140fcb914: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8ed2dc8c00203d42;

    // 0x140fcb949: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2928;

    // 0x140fcb959: cmp r11, r8
    *(bytes<0>*)<sym> = 0x698007168fbf7e36;

    // 0x140fcb964: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3001;

    // 0x140fcb96e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3014;

    // 0x140fcb98b: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3071;

    // 0x140fcb9fb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3192;

    // 0x140fcba71: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x58;
    *(uint8_t*)0x7fff001fee1e = 0x34;
    *(uint8_t*)0x7fff001fee1d = 0x77;
    *(uint8_t*)0x7fff001fee1c = 0xa6;
    *(uint8_t*)0x7fff001fee1b = 0x53;
    *(uint8_t*)0x7fff001fee1a = 0xcb;
    *(uint8_t*)0x7fff001fee19 = 0x4d;
    *(uint64_t*)0x7fff001fee18 = v3108;

    // 0x140fcba7d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t324;
    *(uint8_t*)0x7fff001fed2e = t325;
    *(uint8_t*)0x7fff001fed2d = t326;
    *(uint8_t*)0x7fff001fed2c = t327;
    *(uint8_t*)0x7fff001fed2b = t328;
    *(uint8_t*)0x7fff001fed2a = t329;
    *(uint8_t*)0x7fff001fed29 = t330;
    *(uint64_t*)0x7fff001fed28 = v3348;

    // 0x140fcba91: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t331;
    *(uint8_t*)0x7fff001fed5e = t332;
    *(uint8_t*)0x7fff001fed5d = t333;
    *(uint8_t*)0x7fff001fed5c = t334;
    *(uint8_t*)0x7fff001fed5b = t335;
    *(uint8_t*)0x7fff001fed5a = t336;
    *(uint8_t*)0x7fff001fed59 = t337;
    *(uint64_t*)0x7fff001fed58 = v3369;

    // 0x140fcbaa3: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t338;
    *(uint8_t*)0x7fff001fed26 = t339;
    *(uint8_t*)0x7fff001fed25 = t340;
    *(uint8_t*)0x7fff001fed24 = t341;
    *(uint8_t*)0x7fff001fed23 = t342;
    *(uint8_t*)0x7fff001fed22 = t343;
    *(uint8_t*)0x7fff001fed21 = t344;
    *(uint64_t*)0x7fff001fed20 = v3390;

    // 0x140fcbaad: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v3409;

    // 0x140fcbad3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3460;

    // 0x140fcbb18: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3547;

    // 0x140fcbb5c: cmp r10, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x140fcbb62: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3649;

    // 0x140fcbb6e: and ecx, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x140fcbb73: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t354;
    *(uint8_t*)0x7fff001fed9e = t355;
    *(uint8_t*)0x7fff001fed9d = t356;
    *(uint8_t*)0x7fff001fed9c = t357;
    *(uint8_t*)0x7fff001fed9b = t358;
    *(uint8_t*)0x7fff001fed9a = t359;
    *(uint8_t*)0x7fff001fed99 = t360;
    *(uint64_t*)0x7fff001fed98 = v3667;

    // 0x140fcbbde: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2909;

    // 0x140fcbbf8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3825;

    // 0x140fcbc12: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x557f7bf4a7e88c0d;

    // 0x140fcbc57: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x841fffd80f1f81bb;

    // 0x140fcbc97: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2ba289817ef9e40d;

    // 0x140fcbca7: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140fcbd12: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfcf4101d6c7178b3;

    // 0x140fcbd56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6db3f26e088fb903;

    // 0x140fcbda0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x48b48331426579e4;

    // 0x140fcbdd7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x28;
    *(uint8_t*)0x7fff001fed36 = 0xfe;
    *(uint8_t*)0x7fff001fed35 = 0xe0;
    *(uint8_t*)0x7fff001fed34 = 0x60;
    *(uint8_t*)0x7fff001fed33 = 0x10;
    *(uint8_t*)0x7fff001fed32 = 0x84;
    *(uint8_t*)0x7fff001fed31 = 0x2e;
    *(uint64_t*)0x7fff001fed30 = v4378;

    // 0x140fcbe00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4433;

    // 0x140fcbe89: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4592;

    // 0x140fcbea4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x145197ee46098dd3;

    // 0x140fcbee9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x24b7f96a0bfc8edf;

    // 0x140fcbef9: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4459;

    // 0x140fcbf2f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x876287813d38341c;

    // 0x140fcbf45: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4806;

    // 0x140fcbf7b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4877;

    // 0x140fcbf85: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t361;
    *(uint8_t*)0x7fff001fede6 = t362;
    *(uint8_t*)0x7fff001fede5 = t363;
    *(uint8_t*)0x7fff001fede4 = t364;
    *(uint8_t*)0x7fff001fede3 = t365;
    *(uint8_t*)0x7fff001fede2 = t366;
    *(uint8_t*)0x7fff001fede1 = t367;
    *(uint64_t*)0x7fff001fede0 = v4501;

    // 0x140fcbf8c: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4609;

    // 0x140fcc04e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t368;
    *(uint8_t*)0x7fff001fed6e = t369;
    *(uint8_t*)0x7fff001fed6d = t370;
    *(uint8_t*)0x7fff001fed6c = t371;
    *(uint8_t*)0x7fff001fed6b = t372;
    *(uint8_t*)0x7fff001fed6a = t373;
    *(uint8_t*)0x7fff001fed69 = t374;
    *(uint64_t*)0x7fff001fed68 = v4943;

    // 0x140fcc0be: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5258;

    // 0x140fcc0f1: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v4109;

    // 0x140fcc0fc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x57;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0xbc;
    *(uint8_t*)0x7fff001fed8c = 0xa6;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0xc3;
    *(uint8_t*)0x7fff001fed89 = 0xa4;
    *(uint64_t*)0x7fff001fed88 = v5340;

    // 0x140fcc10b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t375;
    *(uint8_t*)0x7fff001fed56 = t376;
    *(uint8_t*)0x7fff001fed55 = t377;
    *(uint8_t*)0x7fff001fed54 = t378;
    *(uint8_t*)0x7fff001fed53 = t379;
    *(uint8_t*)0x7fff001fed52 = t380;
    *(uint8_t*)0x7fff001fed51 = t381;
    *(uint64_t*)0x7fff001fed50 = v5355;

    // 0x140fcc119: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t382;
    *(uint8_t*)0x7fff001fed7e = t383;
    *(uint8_t*)0x7fff001fed7d = t384;
    *(uint8_t*)0x7fff001fed7c = t385;
    *(uint8_t*)0x7fff001fed7b = t386;
    *(uint8_t*)0x7fff001fed7a = t387;
    *(uint8_t*)0x7fff001fed79 = t388;
    *(uint64_t*)0x7fff001fed78 = v5368;

    // 0x140fcc127: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v5381;

    // 0x140fcc140: mov qword ptr [r13 + rdx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5398;

    // 0x140fcc187: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5497;

    // 0x140fcc18e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t396;
    *(uint8_t*)0x7fff001fedee = t397;
    *(uint8_t*)0x7fff001feded = t398;
    *(uint8_t*)0x7fff001fedec = t399;
    *(uint8_t*)0x7fff001fedeb = t400;
    *(uint8_t*)0x7fff001fedea = t401;
    *(uint8_t*)0x7fff001fede9 = t402;
    *(uint64_t*)0x7fff001fede8 = v5521;

    // 0x140fcc1c1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t403;
    *(uint8_t*)0x7fff001fee16 = t404;
    *(uint8_t*)0x7fff001fee15 = t405;
    *(uint8_t*)0x7fff001fee14 = t406;
    *(uint8_t*)0x7fff001fee13 = t358;
    *(uint8_t*)0x7fff001fee12 = t359;
    *(uint8_t*)0x7fff001fee11 = t360;
    *(uint64_t*)0x7fff001fee10 = v5571;

    // 0x140fcc205: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5645;

    // 0x140fcc2bd: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fcc301: cmp rdi, rbx
    *(bytes<0>*)<sym> = v5768;

    // 0x140fcc308: cmp rsi, rbx
    *(bytes<0>*)<sym> = v5810;

    // 0x140fcc328: cmp r11, r9
    *(bytes<0>*)<sym> = v5865;

    // 0x140fcc336: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t407;
    *(uint8_t*)0x7fff001fee46 = t408;
    *(uint8_t*)0x7fff001fee45 = t409;
    *(uint8_t*)0x7fff001fee44 = t410;
    *(uint8_t*)0x7fff001fee43 = t411;
    *(uint8_t*)0x7fff001fee42 = t412;
    *(uint8_t*)0x7fff001fee41 = t413;
    *(uint64_t*)0x7fff001fee40 = v6061;

    // 0x140fcc339: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
    *(uint64_t*)0x7fff001fee48 = v5716;

    // 0x140fcc35e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6127;

    // 0x140fcc376: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t358;
    *(uint8_t*)0x7fff001fee12 = t359;
    *(uint8_t*)0x7fff001fee11 = t360;
    *(uint64_t*)0x7fff001fee10 = v6156;

    // 0x140fcc3ae: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
    *(uint64_t*)0x7fff001fee70 = v6242;

    // 0x140fcc3ed: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6304;

    // 0x140fcc447: mov dword ptr [rbp - 8], r9d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x140fcc462: sub r8d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x140fcc469: add r8d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x140fcc46c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t434;
    *(uint8_t*)0x7fff001fedf6 = t435;
    *(uint8_t*)0x7fff001fedf5 = t436;
    *(uint8_t*)0x7fff001fedf4 = t437;
    *(uint8_t*)0x7fff001fedf3 = t438;
    *(uint8_t*)0x7fff001fedf2 = t439;
    *(uint8_t*)0x7fff001fedf1 = t440;
    *(uint64_t*)0x7fff001fedf0 = v6457;

    // 0x140fcc478: sub r14d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x140fcc47f: add r14d, eax
    *(bytes<0>*)<sym> = t442;

    // 0x140fcc487: sub eax, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x140fcc48d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6523;

    // 0x140fcc496: sub eax, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x140fcc49c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6549;

    // 0x140fcc4d5: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6602;

    // 0x140fcc4ed: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6635;

    // 0x140fcc508: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6670;

    // 0x140fcc543: sub ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t445;

    // 0x140fcc550: sub r15d, r14d
    *(bytes<0>*)<sym> = t446;

    // 0x140fcc55b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6780;

    // 0x140fcc573: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6813;

    // 0x140fcc5b1: mov qword ptr [r8 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t447;
    *(uint8_t*)0x7fff001feeee = t448;
    *(uint8_t*)0x7fff001feeed = t449;
    *(uint8_t*)0x7fff001feeec = t450;
    *(uint8_t*)0x7fff001feeeb = t451;
    *(uint8_t*)0x7fff001feeea = t452;
    *(uint8_t*)0x7fff001feee9 = t453;
    *(uint64_t*)0x7fff001feee8 = v6874;

    // 0x140fcc5cd: mov edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t454;

    // 0x140fcc5fb: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6996;

    // 0x140fcc6b7: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t455;
    *(uint8_t*)0x7fff001fef96 = t456;
    *(uint8_t*)0x7fff001fef95 = t457;
    *(uint8_t*)0x7fff001fef94 = t458;
    *(uint8_t*)0x7fff001fef93 = t459;
    *(uint8_t*)0x7fff001fef92 = t460;
    *(uint8_t*)0x7fff001fef91 = t461;
    *(uint64_t*)0x7fff001fef90 = v7206;

    // 0x140fcc71c: mov qword ptr [r15 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t462;
    *(uint8_t*)0x7fff001fef9e = t463;
    *(uint8_t*)0x7fff001fef9d = t464;
    *(uint8_t*)0x7fff001fef9c = t465;
    *(uint8_t*)0x7fff001fef9b = t466;
    *(uint8_t*)0x7fff001fef9a = t467;
    *(uint8_t*)0x7fff001fef99 = t468;
    *(uint64_t*)0x7fff001fef98 = v7311;

    // 0x140fcc72a: mov eax, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x140fcc765: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v7403;

    // 0x140fcc782: sub ecx, eax
    *(bytes<0>*)<sym> = t477;

    // 0x140fcc796: mov dword ptr [r15 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = t438;
    *(uint8_t*)0x7fff001fefda = t439;
    *(uint8_t*)0x7fff001fefd9 = t440;
    *(uint32_t*)0x7fff001fefd8 = v6456;

    // 0x140fcc7a7: sub ecx, r14d
    *(bytes<0>*)<sym> = t478;

    // 0x140fcc7bc: add ecx, 0x768e1dc5
    *(bytes<0>*)<sym> = t479;

    // 0x140fcc7c8: mov dword ptr [r15 + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t480;
    *(uint8_t*)0x7fff001fefde = t481;
    *(uint8_t*)0x7fff001fefdd = t482;
    *(uint8_t*)0x7fff001fefdc = t483;
    *(uint32_t*)0x7fff001fefdc = v6503;

    // 0x140fcc7d2: add eax, 0x55fb24fa
    *(bytes<0>*)<sym> = t484;

    // 0x140fcc7e0: mov dword ptr [r15 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0xaa04db06;

    // 0x140fcc814: mov dword ptr [r15 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x36614bcf;

    // 0x140fcc83b: mov dword ptr [r15 + 0x1a8], ecx
    *(uint32_t*)0x7fff001fefe8 = 0x8f76d72f;

    // 0x140fcc846: mov dword ptr [r15 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x8bcee5e8;

    // 0x1403acaf0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1403acaf5;

    // 0x1403acafd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1403acb01;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t485;
    *(uint8_t*)0x7fff001feff6 = t486;
    *(uint8_t*)0x7fff001feff5 = t487;
    *(uint8_t*)0x7fff001feff4 = t488;
    *(uint8_t*)0x7fff001feff3 = t489;
    *(uint8_t*)0x7fff001feff2 = t490;
    *(uint8_t*)0x7fff001feff1 = t491;
    *(uint64_t*)0x7fff001feff0 = v7872;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t492;
    *(uint8_t*)0x7fff001fefee = t493;
    *(uint8_t*)0x7fff001fefed = t494;
    *(uint8_t*)0x7fff001fefec = t495;
    *(uint8_t*)0x7fff001fefeb = t496;
    *(uint8_t*)0x7fff001fefea = t497;
    *(uint8_t*)0x7fff001fefe9 = t498;
    *(uint64_t*)0x7fff001fefe8 = v7880;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t499;
    *(uint8_t*)0x7fff001fefe6 = t500;
    *(uint8_t*)0x7fff001fefe5 = t501;
    *(uint8_t*)0x7fff001fefe4 = t502;
    *(uint8_t*)0x7fff001fefe3 = t503;
    *(uint8_t*)0x7fff001fefe2 = t504;
    *(uint8_t*)0x7fff001fefe1 = t505;
    *(uint64_t*)0x7fff001fefe0 = v7912;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t506;
    *(uint8_t*)0x7fff001fefde = t507;
    *(uint8_t*)0x7fff001fefdd = t508;
    *(uint8_t*)0x7fff001fefdc = t509;
    *(uint8_t*)0x7fff001fefdb = t510;
    *(uint8_t*)0x7fff001fefda = t511;
    *(uint8_t*)0x7fff001fefd9 = t512;
    *(uint64_t*)0x7fff001fefd8 = v7910;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x157 = t513;
    *(uint8_t*)0x156 = t514;
    *(uint8_t*)0x155 = t515;
    *(uint8_t*)0x154 = t516;
    *(uint8_t*)0x153 = t517;
    *(uint8_t*)0x152 = t518;
    *(uint8_t*)0x151 = t519;
    *(uint64_t*)0x150 = v7866;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t520;
    *(uint8_t*)0x7fff001fefa6 = t521;
    *(uint8_t*)0x7fff001fefa5 = t522;
    *(uint8_t*)0x7fff001fefa4 = t523;
    *(uint8_t*)0x7fff001fefa3 = t524;
    *(uint8_t*)0x7fff001fefa2 = t525;
    *(uint8_t*)0x7fff001fefa1 = t526;
    *(uint64_t*)0x7fff001fefa0 = v7896;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8062;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t527;
    *(uint8_t*)0x7fff001fef96 = t528;
    *(uint8_t*)0x7fff001fef95 = t529;
    *(uint8_t*)0x7fff001fef94 = t530;
    *(uint8_t*)0x7fff001fef93 = t531;
    *(uint8_t*)0x7fff001fef92 = t532;
    *(uint8_t*)0x7fff001fef91 = t533;
    *(uint64_t*)0x7fff001fef90 = v7894;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v7870;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t534;
    *(uint8_t*)0x7fff001fef86 = t535;
    *(uint8_t*)0x7fff001fef85 = t536;
    *(uint8_t*)0x7fff001fef84 = t537;
    *(uint8_t*)0x7fff001fef83 = t538;
    *(uint8_t*)0x7fff001fef82 = t539;
    *(uint8_t*)0x7fff001fef81 = t540;
    *(uint64_t*)0x7fff001fef80 = v7994;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t541;
    *(uint8_t*)0x7fff001fef7e = t542;
    *(uint8_t*)0x7fff001fef7d = t543;
    *(uint8_t*)0x7fff001fef7c = t544;
    *(uint8_t*)0x7fff001fef7b = t545;
    *(uint8_t*)0x7fff001fef7a = t546;
    *(uint8_t*)0x7fff001fef79 = t547;
    *(uint64_t*)0x7fff001fef78 = v8079;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t548;
    *(uint8_t*)0x7fff001fef76 = t549;
    *(uint8_t*)0x7fff001fef75 = t550;
    *(uint8_t*)0x7fff001fef74 = t551;
    *(uint8_t*)0x7fff001fef73 = t552;
    *(uint8_t*)0x7fff001fef72 = t553;
    *(uint8_t*)0x7fff001fef71 = t554;
    *(uint64_t*)0x7fff001fef70 = v7902;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t555;
    *(uint8_t*)0x7fff001fef6e = t556;
    *(uint8_t*)0x7fff001fef6d = t557;
    *(uint8_t*)0x7fff001fef6c = t558;
    *(uint8_t*)0x7fff001fef6b = t559;
    *(uint8_t*)0x7fff001fef6a = t560;
    *(uint8_t*)0x7fff001fef69 = t561;
    *(uint64_t*)0x7fff001fef68 = v8086;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t562;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t564;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t565;
    *(uint8_t*)0x7fff001fef06 = t566;
    *(uint8_t*)0x7fff001fef05 = t567;
    *(uint8_t*)0x7fff001fef04 = t568;
    *(uint8_t*)0x7fff001fef03 = t569;
    *(uint8_t*)0x7fff001fef02 = t570;
    *(uint8_t*)0x7fff001fef01 = t571;
    *(uint64_t*)0x7fff001fef00 = v8279;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t572;
    *(uint8_t*)0x7fff001feefe = t573;
    *(uint8_t*)0x7fff001feefd = t574;
    *(uint8_t*)0x7fff001feefc = t575;
    *(uint8_t*)0x7fff001feefb = t576;
    *(uint8_t*)0x7fff001feefa = t577;
    *(uint8_t*)0x7fff001feef9 = t578;
    *(uint64_t*)0x7fff001feef8 = v8218;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t541;
    *(uint8_t*)0x7fff001feef6 = t542;
    *(uint8_t*)0x7fff001feef5 = t543;
    *(uint8_t*)0x7fff001feef4 = t544;
    *(uint8_t*)0x7fff001feef3 = t545;
    *(uint8_t*)0x7fff001feef2 = t546;
    *(uint8_t*)0x7fff001feef1 = t547;
    *(uint64_t*)0x7fff001feef0 = v8079;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t579;
    *(uint8_t*)0x7fff001feeee = t580;
    *(uint8_t*)0x7fff001feeed = t581;
    *(uint8_t*)0x7fff001feeec = t582;
    *(uint8_t*)0x7fff001feeeb = t583;
    *(uint8_t*)0x7fff001feeea = t584;
    *(uint8_t*)0x7fff001feee9 = t585;
    *(uint64_t*)0x7fff001feee8 = v8290;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t586;
    *(uint8_t*)0x7fff001feeb6 = t587;
    *(uint8_t*)0x7fff001feeb5 = t588;
    *(uint8_t*)0x7fff001feeb4 = t589;
    *(uint8_t*)0x7fff001feeb3 = t590;
    *(uint8_t*)0x7fff001feeb2 = t591;
    *(uint8_t*)0x7fff001feeb1 = t592;
    *(uint64_t*)0x7fff001feeb0 = v8471;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8508;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t593;
    *(uint8_t*)0x7fff001feea6 = t594;
    *(uint8_t*)0x7fff001feea5 = t595;
    *(uint8_t*)0x7fff001feea4 = t596;
    *(uint8_t*)0x7fff001feea3 = t597;
    *(uint8_t*)0x7fff001feea2 = t598;
    *(uint8_t*)0x7fff001feea1 = t599;
    *(uint64_t*)0x7fff001feea0 = v8521;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t600;
```
