# Devirtualized pseudocode — chain bdll_1803ec619

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec619` |
| seed | `0xa5c4fcf55763e0c6` |
| insns_emulated | `1176` |
| expected_insns | `950` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1052 |
| raw mem_writes | 1333 |
| stmts after lifting | 2385 |
| constant-only writes before fold | 1448 |
| constant-only writes after fold  | 1448 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 809 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x870563389251efd3
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3413)
    t2 = (v3583 - v3385)
    t3 = (v3593 - v3576)
    t4 = (v3603 + v3595)
    t5 = (v3576 + v3385)
    t6 = (v3655 - v3648)
    t7 = (v3665 + v3657)
    t8 = (v3648 + v3385)
    t9 = (v3717 - v3710)
   t10 = (v3710 + v3385)
   t11 = (v3719 + v3737)
   t12 = (v3370 - v3735)
   t13 = (v3806 + v3799)
   t14 = (v3841 + v3833)
   t15 = (v3914 + v3735)
   t16 = zext<?>(v3959)
   t17 = zext<?>(v3962)
   t18 = zext<?>(v3970)
   t19 = zext<?>(v3973)
   t20 = (v3981 >> 0x1c)
   t21 = zext<?>(v3990)
   t22 = zext<?>(v3993)
   t23 = zext<?>(v4009)
   t24 = zext<?>(v4018)
   t25 = (v4010 << 0x1c)
   t26 = (v3974 | v4026)
   t27 = (v4040 >> 0x38)
   t28 = concat(extract<63:8>(v4042), (extract<7:0>(v4042) + zext<?>(v4051)))
   t29 = (v4065 & v4033)
   t30 = zext<?>(v4075)
   t31 = (v4076 << 0x38)
   t32 = (v4067 | v4078)
   t33 = (v4113 - zext<?>(v4107))
   t34 = (v4185 - v4178)
   t35 = (v4195 + v4187)
   t36 = (v4178 + v3957)
   t37 = (v4264 - v3957)
   t38 = (v4266 + v4244)
   t39 = (v4274 - v4284)
   t40 = (v4299 + v4291)
   t41 = (v4313 - v4284)
   t42 = (v4331 + v4323)
   t43 = (v4284 + v3957)
   t44 = (v3585 - v4434)
   t45 = (v4449 + v4441)
   t46 = (v4434 + v4349)
   t47 = (v4481 + v4251)
   t48 = (v4496 - v4488)
   t49 = (v4506 + v4498)
   t50 = concat(extract<63:8>(v4498), 0x1)
   t51 = concat(extract<63:8>(v4527), 0x20)
   t52 = (v4531 + v4488)
   t53 = (v5124 ^ v5120)
   t54 = (v5126 * v5120)
   t55 = (v5137 >> 0x3c)
   t56 = (v5174 >> 0x4)
   t57 = zext<?>(v5185)
   t58 = (v5178 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t59 = (v5188 ^ v5133)
   t60 = (v5195 * v5120)
   t61 = (v5208 ^ v5206)
   t62 = (v5210 * v5206)
   t63 = (v5221 >> 0x3c)
   t64 = (v5230 >> 0x4)
   t65 = zext<?>(v5241)
   t66 = (v5234 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
   t67 = (v5244 ^ v5217)
   t68 = (v5251 * v5206)
   t69 = (v5202 ^ v5258)
   t70 = (v5309 ^ v5302)
   t71 = (v5324 ^ v5322)
   t72 = (v5326 * v5322)
   t73 = (v5337 >> 0x3c)
   t74 = (v5346 >> 0x4)
   t75 = zext<?>(v5357)
   t76 = (v5350 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
   t77 = (v5360 ^ v5333)
   t78 = (v5378 * v5322)
   t79 = (v5385 ^ v5258)
   t80 = (v5396 ^ v5389)
   t81 = (v5398 | v5311)
   t82 = concat(0x5daa2695cb56c8, ((v5414 == 1) ? 0x1 : 0x0))
   t83 = (v5420 ^ v5418)
   t84 = (v5422 * v5418)
   t85 = (v5433 >> 0x3c)
   t86 = (v5442 >> 0x4)
   t87 = zext<?>(v5453)
   t88 = (v5446 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t89 = (v5456 ^ v5429)
   t90 = (v5470 * v5418)
   t91 = (v5477 ^ v5258)
   t92 = concat(0x0, ((v5503 == 1) ? 0x1 : 0x0))
   t93 = (v5515 ^ v5513)
   t94 = (v5517 * v5513)
   t95 = (v5528 >> 0x3c)
   t96 = (v5537 >> 0x4)
   t97 = zext<?>(v5548)
   t98 = (v5541 >> (zext<64>(extract<7:0>(v5530)) & 0x3f))
   t99 = (v5551 ^ v5524)
  t100 = (v5578 * v5513)
  t101 = (v5585 ^ v5258)
  t102 = (v5651 + v5643)
  t103 = concat(extract<63:8>(v5931), 0x0)
  t104 = (v6382 - v6375)
  t105 = (v6384 + v6392)
  t106 = (v6416 - v6408)
  t107 = (v6365 + v6418)
  t108 = (v6447 - v6408)
  t109 = (v6457 + v6392)
  t110 = (v6574 - v6567)
  t111 = (v6576 + v6584)
  t112 = (v6608 - v6600)
  t113 = (v6610 + v6584)
  t114 = (v6742 - v3735)
  t115 = (v6744 + v6752)
  t116 = concat(0x0, ((v5503 == 0) ? 0x1 : 0x0))
  t117 = concat(0x0, (((v5503 == 0) ? 0x1 : 0x0) | ((v5316 == 0) ? 0x1 : 0x0)))
  t118 = concat(extract<63:8>(v6766), ((v5403 == 0) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v6766), (((v5403 == 0) ? 0x1 : 0x0) | 0x1))
  t120 = concat(0x0, ((((v5503 == 0) ? 0x1 : 0x0) | ((v5316 == 0) ? 0x1 : 0x0)) | (((v5403 == 0) ? 0x1 : 0x0) | 0x1)))
  t121 = concat(extract<63:8>(v6766), 0x32)
  t122 = concat(extract<63:8>(v6766), 0x33)
  t123 = concat(extract<63:8>(v6766), (0x33 & ((((v5503 == 0) ? 0x1 : 0x0) | ((v5316 == 0) ? 0x1 : 0x0)) | (((v5403 == 0) ? 0x1 : 0x0) | 0x1))))
  t124 = (v6830 - v6832)
  t125 = zext<?>(v6843)
  t126 = (v6834 * v6846)
  t127 = (v6853 + v6832)
  t128 = -(v6832)
  t129 = -((v6828 + zext<?>(v6880)))
  t130 = (v6888 * v6932)
  t131 = (v6945 * v6878)
  t132 = extract<127:64>((zext<?>(v6945) * zext<?>(v6878)))
  t133 = (v6948 | v6943)
  t134 = (v6947 + v6832)
  t135 = ((v6952 + v6828) + zext<?>(v6961))
  t136 = (v6997 * v6846)
  t137 = (v7003 + v6999)
  t138 = -(v6828)
  t139 = -(zext<?>(v7032))
  t140 = (v7040 * v6932)
  t141 = (v7030 * v6932)
  t142 = (v7052 + v6828)
  t143 = (v7048 + zext<?>(v7058))
  t144 = (v7096 - v7094)
  t145 = (v7106 + v7098)
  t146 = zext<?>(v7491)
  t147 = zext<?>(v7502)
  t148 = extract<63:56>(v2059)
  t149 = extract<55:48>(v2059)
  t150 = extract<47:40>(v2059)
  t151 = extract<39:32>(v2059)
  t152 = extract<31:24>(v2059)
  t153 = extract<23:16>(v2059)
  t154 = extract<15:8>(v2059)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2049)
  t177 = extract<55:48>(v2049)
  t178 = extract<47:40>(v2049)
  t179 = extract<39:32>(v2049)
  t180 = extract<31:24>(v2049)
  t181 = extract<23:16>(v2049)
  t182 = extract<15:8>(v2049)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2247)
  t205 = extract<55:48>(v2247)
  t206 = extract<47:40>(v2247)
  t207 = extract<39:32>(v2247)
  t208 = extract<31:24>(v2247)
  t209 = extract<23:16>(v2247)
  t210 = extract<15:8>(v2247)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v3303)
  t233 = extract<55:48>(v3303)
  t234 = extract<47:40>(v3303)
  t235 = extract<39:32>(v3303)
  t236 = extract<31:24>(v3303)
  t237 = extract<23:16>(v3303)
  t238 = extract<15:8>(v3303)
  t239 = extract<63:56>(v3316)
  t240 = extract<55:48>(v3316)
  t241 = extract<47:40>(v3316)
  t242 = extract<39:32>(v3316)
  t243 = extract<31:24>(v3316)
  t244 = extract<23:16>(v3316)
  t245 = extract<15:8>(v3316)
  t246 = extract<63:56>(v3329)
  t247 = extract<55:48>(v3329)
  t248 = extract<47:40>(v3329)
  t249 = extract<39:32>(v3329)
  t250 = extract<31:24>(v3329)
  t251 = extract<23:16>(v3329)
  t252 = extract<15:8>(v3329)
  t253 = extract<63:56>(v3342)
  t254 = extract<55:48>(v3342)
  t255 = extract<47:40>(v3342)
  t256 = extract<39:32>(v3342)
  t257 = extract<31:24>(v3342)
  t258 = extract<23:16>(v3342)
  t259 = extract<15:8>(v3342)
  t260 = extract<63:56>(v3355)
  t261 = extract<55:48>(v3355)
  t262 = extract<47:40>(v3355)
  t263 = extract<39:32>(v3355)
  t264 = extract<31:24>(v3355)
  t265 = extract<23:16>(v3355)
  t266 = extract<15:8>(v3355)
  t267 = extract<63:56>(v3372)
  t268 = extract<55:48>(v3372)
  t269 = extract<47:40>(v3372)
  t270 = extract<39:32>(v3372)
  t271 = extract<31:24>(v3372)
  t272 = extract<23:16>(v3372)
  t273 = extract<15:8>(v3372)
  t274 = extract<63:56>(v3400)
  t275 = extract<55:48>(v3400)
  t276 = extract<47:40>(v3400)
  t277 = extract<39:32>(v3400)
  t278 = extract<31:24>(v3400)
  t279 = extract<23:16>(v3400)
  t280 = extract<15:8>(v3400)
  t281 = extract<31:0>(v2053)
  t282 = extract<63:56>(v3735)
  t283 = extract<55:48>(v3735)
  t284 = extract<47:40>(v3735)
  t285 = extract<39:32>(v3735)
  t286 = extract<31:24>(v3735)
  t287 = extract<23:16>(v3735)
  t288 = extract<15:8>(v3735)
  t289 = extract<63:56>(v3368)
  t290 = extract<55:48>(v3368)
  t291 = extract<47:40>(v3368)
  t292 = extract<39:32>(v3368)
  t293 = extract<31:24>(v3368)
  t294 = extract<23:16>(v3368)
  t295 = extract<15:8>(v3368)
  t296 = extract<63:56>(v3916)
  t297 = extract<55:48>(v3916)
  t298 = extract<47:40>(v3916)
  t299 = extract<39:32>(v3916)
  t300 = extract<31:24>(v3916)
  t301 = extract<23:16>(v3916)
  t302 = extract<15:8>(v3916)
  t303 = extract<31:0>(v3957)
  t304 = (v3959 & 0xfffffff)
  t305 = extract<31:0>((0x10 + v3385))
  t306 = (v3970 & 0xfffffff)
  t307 = extract<31:0>(v3983)
  t308 = (v3990 & 0xfffffff)
  t309 = (v3973 - v3962)
  t310 = (extract<31:0>(v3983) + zext<?>(v4003))
  t311 = (0xfffffff & v4009)
  t312 = (v4018 - v3993)
  t313 = (extract<7:0>(v4042) + zext<?>(v4051))
  t314 = zext<?>(v4074)
  t315 = extract<63:56>(v4085)
  t316 = extract<55:48>(v4085)
  t317 = extract<47:40>(v4085)
  t318 = extract<39:32>(v4085)
  t319 = extract<31:24>(v4085)
  t320 = extract<23:16>(v4085)
  t321 = extract<15:8>(v4085)
  t322 = extract<63:56>(v4229)
  t323 = extract<55:48>(v4229)
  t324 = extract<47:40>(v4229)
  t325 = extract<39:32>(v4229)
  t326 = extract<31:24>(v4229)
  t327 = extract<23:16>(v4229)
  t328 = extract<15:8>(v4229)
  t329 = extract<63:56>(v3957)
  t330 = extract<55:48>(v3957)
  t331 = extract<47:40>(v3957)
  t332 = extract<39:32>(v3957)
  t333 = extract<31:24>(v3957)
  t334 = extract<23:16>(v3957)
  t335 = extract<15:8>(v3957)
  t336 = extract<63:56>(v4579)
  t337 = extract<55:48>(v4579)
  t338 = extract<47:40>(v4579)
  t339 = extract<39:32>(v4579)
  t340 = extract<31:24>(v4579)
  t341 = extract<23:16>(v4579)
  t342 = extract<15:8>(v4579)
  t343 = extract<31:0>(v5139)
  t344 = extract<31:0>(v5223)
  t345 = ((v5316 == 0) ? 0x1 : 0x0)
  t346 = extract<31:0>(v5339)
  t347 = extract<7:0>(v2053)
  t348 = ((v5403 == 0) ? 0x1 : 0x0)
  t349 = extract<31:0>(v5435)
  t350 = (v5481 - v5488)
  t351 = ((v5503 == 0) ? 0x1 : 0x0)
  t352 = extract<31:0>(v5530)
  t353 = extract<63:56>(v5589)
  t354 = extract<55:48>(v5589)
  t355 = extract<47:40>(v5589)
  t356 = extract<39:32>(v5589)
  t357 = extract<31:24>(v5589)
  t358 = extract<23:16>(v5589)
  t359 = extract<15:8>(v5589)
  t360 = extract<7:0>(v5929)
  t361 = extract<63:56>(v6766)
  t362 = extract<55:48>(v6766)
  t363 = extract<47:40>(v6766)
  t364 = extract<39:32>(v6766)
  t365 = extract<31:24>(v6766)
  t366 = extract<23:16>(v6766)
  t367 = extract<15:8>(v6766)
  t368 = (0x33 & ((((v5503 == 0) ? 0x1 : 0x0) | ((v5316 == 0) ? 0x1 : 0x0)) | (((v5403 == 0) ? 0x1 : 0x0) | 0x1)))
  t369 = zext<?>(v6842)
  t370 = extract<63:56>(v6857)
  t371 = extract<55:48>(v6857)
  t372 = extract<47:40>(v6857)
  t373 = extract<39:32>(v6857)
  t374 = extract<31:24>(v6857)
  t375 = extract<23:16>(v6857)
  t376 = extract<15:8>(v6857)
  t377 = extract<63:56>(v6967)
  t378 = extract<55:48>(v6967)
  t379 = extract<47:40>(v6967)
  t380 = extract<39:32>(v6967)
  t381 = extract<31:24>(v6967)
  t382 = extract<23:16>(v6967)
  t383 = extract<15:8>(v6967)
  t384 = extract<63:56>(v6959)
  t385 = extract<55:48>(v6959)
  t386 = extract<47:40>(v6959)
  t387 = extract<39:32>(v6959)
  t388 = extract<31:24>(v6959)
  t389 = extract<23:16>(v6959)
  t390 = extract<15:8>(v6959)
  t391 = extract<63:56>(v7064)
  t392 = extract<55:48>(v7064)
  t393 = extract<47:40>(v7064)
  t394 = extract<39:32>(v7064)
  t395 = extract<31:24>(v7064)
  t396 = extract<23:16>(v7064)
  t397 = extract<15:8>(v7064)
  t398 = extract<63:56>(v7056)
  t399 = extract<55:48>(v7056)
  t400 = extract<47:40>(v7056)
  t401 = extract<39:32>(v7056)
  t402 = extract<31:24>(v7056)
  t403 = extract<23:16>(v7056)
  t404 = extract<15:8>(v7056)
  t405 = concat(v6976, v6977, v6978, v6979, v6980, v6981, v6982, v6983, v6987, v6988, v6989, v6990, v6991, v6992, v6993, v6994)
  t406 = concat(v7073, v7074, v7075, v7076, v7077, v7078, v7079, v7080, v7084, v7085, v7086, v7087, v7088, v7089, v7090, v7091)
  t407 = extract<63:56>(v7465)
  t408 = extract<55:48>(v7465)
  t409 = extract<47:40>(v7465)
  t410 = extract<39:32>(v7465)
  t411 = extract<31:24>(v7465)
  t412 = extract<23:16>(v7465)
  t413 = extract<15:8>(v7465)
  t414 = extract<63:56>(v7469)
  t415 = extract<55:48>(v7469)
  t416 = extract<47:40>(v7469)
  t417 = extract<39:32>(v7469)
  t418 = extract<31:24>(v7469)
  t419 = extract<23:16>(v7469)
  t420 = extract<15:8>(v7469)
  t421 = extract<63:56>(v7485)
  t422 = extract<55:48>(v7485)
  t423 = extract<47:40>(v7485)
  t424 = extract<39:32>(v7485)
  t425 = extract<31:24>(v7485)
  t426 = extract<23:16>(v7485)
  t427 = extract<15:8>(v7485)
  t428 = extract<63:56>(v7443)
  t429 = extract<55:48>(v7443)
  t430 = extract<47:40>(v7443)
  t431 = extract<39:32>(v7443)
  t432 = extract<31:24>(v7443)
  t433 = extract<23:16>(v7443)
  t434 = extract<15:8>(v7443)
  t435 = extract<63:56>(v7477)
  t436 = extract<55:48>(v7477)
  t437 = extract<47:40>(v7477)
  t438 = extract<39:32>(v7477)
  t439 = extract<31:24>(v7477)
  t440 = extract<23:16>(v7477)
  t441 = extract<15:8>(v7477)
  t442 = extract<63:56>(v7672)
  t443 = extract<55:48>(v7672)
  t444 = extract<47:40>(v7672)
  t445 = extract<39:32>(v7672)
  t446 = extract<31:24>(v7672)
  t447 = extract<23:16>(v7672)
  t448 = extract<15:8>(v7672)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816c3559: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813f8dfb: mov rbp, rsp
    rbp = v2770;

    // 0x1813f8e05: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1813f8e0d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1813f8e3f: sub rsi, r15
    rsi = v2829;

    // 0x1813f8e46: mov rbx, rcx
    rbx = v2827;

    // 0x1813f8e5a: mov r8, r15
    r8 = v2792;

    // 0x1813f8e5d: xor r8, rdi
    r8 = v2862;

    // 0x1813f8e64: mov rdx, r8
    rdx = v2873;

    // 0x1813f8e6b: mov r14, r8
    r14 = v2873;

    // 0x1813f8e85: mov r10, r15
    r10 = v2792;

    // 0x1813f8e88: xor r10, r9
    r10 = v2913;

    // 0x1813f8e8f: mov rdx, r10
    rdx = v2924;

    // 0x1813f8e96: mov r8, r10
    r8 = v2924;

    // 0x1813f8ebb: mov r9, r15
    r9 = v2792;

    // 0x1813f8ebe: xor r9, rdi
    r9 = v2979;

    // 0x1813f8ec5: mov rdx, r9
    rdx = v2990;

    // 0x1813f8ecc: mov r10, r9
    r10 = v2990;

    // 0x1813f8f13: mov r9, r15
    r9 = v2792;

    // 0x1813f8f16: xor r9, r8
    r9 = v3079;

    // 0x1813f8f1d: mov rdx, r9
    rdx = v3090;

    // 0x1813f8f24: mov r10, r9
    r10 = v3090;

    // 0x1813f8f67: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813f8f83: mov r8, r15
    r8 = v2792;

    // 0x1813f8f9d: or rdx, r8
    rdx = v3211;

    // 0x1813f8fa0: mov r9, r15
    r9 = v2792;

    // 0x1813f8faa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813f8fb5: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813f8fc1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813f8fcd: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813f8fd9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813f8fe8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1813f8ff4: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1813f8ffc: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1813f9004: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813f9013: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1813f9027: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1813f9036: mov eax, dword ptr [r12 + 0x138]
    rax = t1;

    // 0x1813f90af: or rsi, rdx
    rsi = v3511;

    // 0x1813f90b9: mov rdx, r9
    rdx = v3534;

    // 0x1813f90bf: mov rax, rbx
    rax = v2843;

    // 0x1813f90db: mov rbx, r9
    rbx = v3534;

    // 0x1813f90de: sub rbx, rcx
    rbx = t2;

    // 0x1813f90e1: mov r9, rbx
    r9 = v3585;

    // 0x1813f90e4: sub r9, rsi
    r9 = t3;

    // 0x1813f90f1: add r10, r9
    r10 = t4;

    // 0x1813f90f8: add rsi, rcx
    rsi = t5;

    // 0x1813f90fb: add rsi, r10
    rsi = v3617;

    // 0x1813f9119: mov rsi, rbx
    rsi = v3585;

    // 0x1813f911c: sub rsi, r15
    rsi = t6;

    // 0x1813f9129: add r9, rsi
    r9 = t7;

    // 0x1813f912c: mov rsi, rax
    rsi = v3546;

    // 0x1813f9137: add r15, rcx
    r15 = t8;

    // 0x1813f913a: add r15, r9
    r15 = v3692;

    // 0x1813f914a: mov r9, rbx
    r9 = v3585;

    // 0x1813f914d: sub r9, rax
    r9 = t9;

    // 0x1813f9150: add rax, rcx
    rax = t10;

    // 0x1813f9153: mov rdx, rax
    rdx = v3727;

    // 0x1813f9160: add r9, rax
    r9 = t11;

    // 0x1813f9163: mov r10, r9
    r10 = v3739;

    // 0x1813f919f: sub r11, rdx
    r11 = t12;

    // 0x1813f91a9: add r11, r12
    r11 = t13;

    // 0x1813f91ac: sub r11, r10
    r11 = v3825;

    // 0x1813f91b9: add r12, r11
    r12 = t14;

    // 0x1813f91e4: sub r9, r10
    r9 = v3739;

    // 0x1813f91e7: sub r9, r12
    r9 = v3898;

    // 0x1813f91f4: add r11, rdx
    r11 = t15;

    // 0x1813f91fe: add r10, r11
    r10 = v3916;

    // 0x1813f9201: add r10, r12
    r10 = v3935;

    // 0x1813f920e: mov rdx, rcx
    rdx = v3385;

    // 0x1813f9211: mov r12d, edx
    r12 = t16;

    // 0x1813f9214: and r12d, r15d
    r12 = t17;

    // 0x1813f9217: lea r11d, [rcx + 0x10]
    r11 = t18;

    // 0x1813f921b: and r11d, r15d
    r11 = t19;

    // 0x1813f921e: mov rax, rcx
    rax = v3385;

    // 0x1813f9221: shr rax, 0x1c
    rax = t20;

    // 0x1813f9225: mov ecx, eax
    rcx = t21;

    // 0x1813f9227: and ecx, r15d
    rcx = t22;

    // 0x1813f922d: adc eax, 0
    rax = t23;

    // 0x1813f9230: and r15d, eax
    r15 = t24;

    // 0x1813f9233: shl rax, 0x1c
    rax = t25;

    // 0x1813f9237: or r11, rax
    r11 = t26;

    // 0x1813f923a: mov rax, rdx
    rax = v3957;

    // 0x1813f923d: shr rax, 0x38
    rax = t27;

    // 0x1813f9244: adc al, 0
    rax = t28;

    // 0x1813f9250: and rcx, r11
    rcx = t29;

    // 0x1813f9253: movzx eax, al
    rax = t30;

    // 0x1813f9256: shl rax, 0x38
    rax = t31;

    // 0x1813f925a: or rcx, rax
    rcx = t32;

    // 0x1813f9264: mov rax, rcx
    rax = v4085;

    // 0x1813f9267: sub rax, rdi
    rax = v4103;

    // 0x1813f926a: mov rcx, rdx
    rcx = v3957;

    // 0x1813f926d: mov r15, qword ptr [rbp - 0x50]
    r15 = v3449;

    // 0x1813f9271: sbb rcx, r15
    rcx = t33;

    // 0x1813f927c: mov r11, rsi
    r11 = v3795;

    // 0x1813f927f: add rax, rdi
    rax = v3462;

    // 0x1813f92a6: mov rcx, rbx
    rcx = v3585;

    // 0x1813f92a9: sub rcx, rax
    rcx = t34;

    // 0x1813f92b6: add rdi, rcx
    rdi = t35;

    // 0x1813f92b9: mov r9, qword ptr [rbp - 0x10]
    r9 = v3546;

    // 0x1813f92c1: add rax, rdx
    rax = t36;

    // 0x1813f92c4: add rax, rdi
    rax = v4211;

    // 0x1813f92d1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3355;

    // 0x1813f92e6: mov r10, r8
    r10 = v3368;

    // 0x1813f92f0: mov rcx, r8
    rcx = v3368;

    // 0x1813f92f3: sub rcx, rdx
    rcx = t37;

    // 0x1813f92f6: add rcx, rax
    rcx = t38;

    // 0x1813f9306: sub rcx, rdi
    rcx = t39;

    // 0x1813f9313: add rax, rcx
    rax = t40;

    // 0x1813f931a: mov rcx, rbx
    rcx = v3585;

    // 0x1813f931d: sub rcx, rdi
    rcx = t41;

    // 0x1813f9320: sub rcx, rax
    rcx = v4315;

    // 0x1813f932d: add r8, rcx
    r8 = t42;

    // 0x1813f9330: add rdi, rdx
    rdi = t43;

    // 0x1813f9333: mov rsi, rdx
    rsi = v3957;

    // 0x1813f933a: add rdi, rax
    rdi = v4341;

    // 0x1813f9345: add rdi, r8
    rdi = v4362;

    // 0x1813f9348: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x1813f934c: mov rax, rdx
    rax = v4393;

    // 0x1813f934f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3387;

    // 0x1813f935a: add rax, rcx
    rax = v4397;

    // 0x1813f9378: sub rbx, r8
    rbx = t44;

    // 0x1813f9385: add rax, rbx
    rax = t45;

    // 0x1813f938c: add r8, rsi
    r8 = t46;

    // 0x1813f938f: add r8, rax
    r8 = v4463;

    // 0x1813f939f: add r9, r10
    r9 = t47;

    // 0x1813f93a9: sub rcx, r9
    rcx = t48;

    // 0x1813f93b6: add rax, rcx
    rax = t49;

    // 0x1813f93b9: mov cl, byte ptr [rbp - 0x30]
    rcx = t50;

    // 0x1813f93bc: or cl, r11b
    rcx = t50;

    // 0x1813f93c2: imul rcx, rax
    rcx = v4508;

    // 0x1813f93c6: mov r11, rcx
    r11 = v4527;

    // 0x1813f93d3: mov rax, rdx
    rax = v4393;

    // 0x1813f93d6: mov rsi, rdx
    rsi = v4393;

    // 0x1813f93d9: xor rax, rdi
    rax = v4533;

    // 0x1813f93e0: mov rdx, rax
    rdx = v4546;

    // 0x1813f93e7: mov r10, rax
    r10 = v4546;

    // 0x1813f93ea: mov cl, byte ptr [rbp - 0x28]
    rcx = t51;

    // 0x1813f93f5: add r11, r9
    r11 = t52;

    // 0x1813f93ff: mov rbx, r10
    rbx = v4598;

    // 0x1813f940c: mov r11, rsi
    r11 = v4537;

    // 0x1813f940f: xor r11, r10
    r11 = v4607;

    // 0x1813f9416: mov rdx, r11
    rdx = v4618;

    // 0x1813f9424: mov r9, r11
    r9 = v4618;

    // 0x1813f944d: mov r11, rsi
    r11 = v4537;

    // 0x1813f9450: xor r11, r10
    r11 = v4701;

    // 0x1813f9457: mov rdx, r11
    rdx = v4712;

    // 0x1813f945e: mov rdi, r11
    rdi = v4712;

    // 0x1813f948c: mov r10, rsi
    r10 = v4537;

    // 0x1813f948f: xor r10, r9
    r10 = v4772;

    // 0x1813f9496: mov rdx, r10
    rdx = v4783;

    // 0x1813f949d: mov r14, r10
    r14 = v4783;

    // 0x1813f94e2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3546;

    // 0x1813f94f6: sub r9, r10
    r9 = v4892;

    // 0x1813f950e: mov r15, rsi
    r15 = v4537;

    // 0x1813f9511: xor r15, r14
    r15 = v4915;

    // 0x1813f9518: mov rdx, r15
    rdx = v4926;

    // 0x1813f951f: mov r12, r15
    r12 = v4926;

    // 0x1813f9553: mov r15, rdx
    r15 = v5000;

    // 0x1813f9564: xor rsi, r11
    rsi = v5020;

    // 0x1813f956b: mov rdx, rsi
    rdx = v5029;

    // 0x1813f9572: mov r14, rsi
    r14 = v5029;

    // 0x1813f9589: add r9, r10
    r9 = v4853;

    // 0x1813f958c: sub r14, r9
    r14 = v5073;

    // 0x1813f95a0: add rax, r9
    rax = v5080;

    // 0x1813f95a3: mov r15, rax
    r15 = v5110;

    // 0x1813f95b0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3957;

    // 0x1813f95b4: mov r10, rbx
    r10 = v5122;

    // 0x1813f95b7: xor r10, r9
    r10 = t53;

    // 0x1813f95ba: imul r10, r9
    r10 = t54;

    // 0x1813f95be: mov rdx, r10
    rdx = v5133;

    // 0x1813f95c1: shr rdx, 0x3c
    rdx = t55;

    // 0x1813f95d0: mov rdi, r10
    rdi = v5133;

    // 0x1813f95d5: shr rdi, cl
    rdi = t56;

    // 0x1813f95d8: mov ecx, edx
    rcx = t57;

    // 0x1813f95da: shr rdi, cl
    rdi = t58;

    // 0x1813f95dd: xor rdi, r10
    rdi = t59;

    // 0x1813f95e0: imul rdi, r9
    rdi = t60;

    // 0x1813f95ee: mov r11, rbx
    r11 = v5122;

    // 0x1813f95f1: xor r11, r10
    r11 = t61;

    // 0x1813f95f4: imul r11, r10
    r11 = t62;

    // 0x1813f95f8: mov rdx, r11
    rdx = v5217;

    // 0x1813f95fb: shr rdx, 0x3c
    rdx = t63;

    // 0x1813f95ff: mov r9, r11
    r9 = v5217;

    // 0x1813f9604: shr r9, cl
    r9 = t64;

    // 0x1813f9607: mov ecx, edx
    rcx = t65;

    // 0x1813f9609: shr r9, cl
    r9 = t66;

    // 0x1813f960c: xor r9, r11
    r9 = t67;

    // 0x1813f960f: imul r9, r10
    r9 = t68;

    // 0x1813f9616: mov r12, qword ptr [rbp - 0x48]
    r12 = v4133;

    // 0x1813f9627: sub rdx, r15
    rdx = v5273;

    // 0x1813f9635: mov r13, rdx
    r13 = v5296;

    // 0x1813f9638: xor rdi, r9
    rdi = t69;

    // 0x1813f9645: xor r10, rdi
    r10 = t70;

    // 0x1813f9656: mov r11, rbx
    r11 = v5122;

    // 0x1813f9659: xor r11, rdi
    r11 = t71;

    // 0x1813f965c: imul r11, rdi
    r11 = t72;

    // 0x1813f9660: mov rdx, r11
    rdx = v5333;

    // 0x1813f9663: shr rdx, 0x3c
    rdx = t73;

    // 0x1813f9667: mov r14, r11
    r14 = v5333;

    // 0x1813f966c: shr r14, cl
    r14 = t74;

    // 0x1813f966f: mov ecx, edx
    rcx = t75;

    // 0x1813f9671: shr r14, cl
    r14 = t76;

    // 0x1813f967e: mov edx, dword ptr [rbp - 0x18]
    rdx = t1;

    // 0x1813f9685: xor r14, r11
    r14 = t77;

    // 0x1813f9688: imul r14, rdi
    r14 = t78;

    // 0x1813f968c: xor r14, r9
    r14 = t79;

    // 0x1813f9699: xor rcx, r14
    rcx = t80;

    // 0x1813f96a0: or rcx, r10
    rcx = t81;

    // 0x1813f96a3: sete dil
    rdi = t82;

    // 0x1813f96b1: mov r10, rbx
    r10 = v5122;

    // 0x1813f96b4: xor r10, r8
    r10 = t83;

    // 0x1813f96b7: imul r10, r8
    r10 = t84;

    // 0x1813f96bb: mov rdx, r10
    rdx = v5429;

    // 0x1813f96be: shr rdx, 0x3c
    rdx = t85;

    // 0x1813f96c2: mov r11, r10
    r11 = v5429;

    // 0x1813f96c7: shr r11, cl
    r11 = t86;

    // 0x1813f96ca: mov ecx, edx
    rcx = t87;

    // 0x1813f96cc: shr r11, cl
    r11 = t88;

    // 0x1813f96d2: xor r11, r10
    r11 = t89;

    // 0x1813f96d5: imul r11, r8
    r11 = t90;

    // 0x1813f96d9: xor r11, r9
    r11 = t91;

    // 0x1813f96eb: sete dl
    rdx = t92;

    // 0x1813f96ee: mov r8, rdx
    r8 = v5505;

    // 0x1813f96ff: mov r10, rbx
    r10 = v5122;

    // 0x1813f9702: xor r10, rsi
    r10 = t93;

    // 0x1813f9705: imul r10, rsi
    r10 = t94;

    // 0x1813f9709: mov rdx, r10
    rdx = v5524;

    // 0x1813f970c: shr rdx, 0x3c
    rdx = t95;

    // 0x1813f9710: mov r11, r10
    r11 = v5524;

    // 0x1813f9715: shr r11, cl
    r11 = t96;

    // 0x1813f9718: mov ecx, edx
    rcx = t97;

    // 0x1813f971a: shr r11, cl
    r11 = t98;

    // 0x1813f9728: xor r11, r10
    r11 = t99;

    // 0x1813f972b: imul r11, rsi
    r11 = t100;

    // 0x1813f972f: xor r11, r9
    r11 = t101;

    // 0x1813f9736: mov rax, r11
    rax = v5589;

    // 0x1813f9739: sub rax, r15
    rax = v5607;

    // 0x1813f973c: mov rdi, r15
    rdi = v5118;

    // 0x1813f9746: mov r12, r13
    r12 = v5300;

    // 0x1813f9750: sub rax, r13
    rax = v5609;

    // 0x1813f975d: add r13, rax
    r13 = t102;

    // 0x1813f976a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x1813f976e: mov r9, rbx
    r9 = v5663;

    // 0x1813f9771: xor r9, r14
    r9 = v5661;

    // 0x1813f9778: mov rdx, r9
    rdx = v5674;

    // 0x1813f977f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1813f978a: mov rsi, r9
    rsi = v5674;

    // 0x1813f9797: xor rsi, r9
    rsi = v5674;

    // 0x1813f97a4: mov r10, rbx
    r10 = v5663;

    // 0x1813f97a7: xor r10, r9
    r10 = v5733;

    // 0x1813f97ae: mov rdx, r10
    rdx = v5744;

    // 0x1813f97b5: mov r11, r10
    r11 = v5744;

    // 0x1813f97c6: xor r11, r10
    r11 = v5744;

    // 0x1813f97d2: mov r8, qword ptr [rbp - 0x78]
    r8 = v3872;

    // 0x1813f97e0: add r14, rdi
    r14 = v5617;

    // 0x1813f97ed: sub rdi, r14
    rdi = v5817;

    // 0x1813f9810: mov r12, rdx
    r12 = v5868;

    // 0x1813f9824: mov r10, rbx
    r10 = v5663;

    // 0x1813f9827: xor r10, rsi
    r10 = v5883;

    // 0x1813f982e: mov rdx, r10
    rdx = v5894;

    // 0x1813f9835: mov r15, r10
    r15 = v5894;

    // 0x1813f984c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3355;

    // 0x1813f9850: mov r9, qword ptr [rbp - 0x40]
    r9 = v4579;

    // 0x1813f9858: xor r15, r10
    r15 = v5894;

    // 0x1813f986f: sete r9b
    r9 = t103;

    // 0x1813f9881: mov r15, rbx
    r15 = v5663;

    // 0x1813f9884: xor r15, rsi
    r15 = v5971;

    // 0x1813f988b: mov rdx, r15
    rdx = v5982;

    // 0x1813f9892: mov r10, r15
    r10 = v5982;

    // 0x1813f989f: xor r10, r15
    r10 = v5982;

    // 0x1813f98d4: mov rdx, rbx
    rdx = v5663;

    // 0x1813f98d7: xor rdx, r8
    rdx = v6077;

    // 0x1813f98de: mov rsi, rdx
    rsi = v6088;

    // 0x1813f98e5: mov r12, rdx
    r12 = v6088;

    // 0x1813f98f2: xor r12, rdx
    r12 = v6088;

    // 0x1813f98fc: mov rax, r12
    rax = v6132;

    // 0x1813f98ff: sub rax, qword ptr [rbp - 0x98]
    rax = v6139;

    // 0x1813f9906: sub rax, qword ptr [rbp - 0xa0]
    rax = v6141;

    // 0x1813f990d: sub rax, r13
    rax = v6149;

    // 0x1813f9910: sub rax, rdi
    rax = v6157;

    // 0x1813f9920: add r14, qword ptr [rbp - 0x90]
    r14 = v3290;

    // 0x1813f9927: add r14, rdi
    r14 = v6183;

    // 0x1813f9946: add rax, rcx
    rax = v6201;

    // 0x1813f994d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x1813f9954: mov rcx, rbx
    rcx = v5663;

    // 0x1813f9957: mov rax, qword ptr [rbp - 0xc0]
    rax = v3316;

    // 0x1813f995e: sub rax, rbx
    rax = v6267;

    // 0x1813f9961: or r14, qword ptr [rbp - 0x18]
    r14 = v5827;

    // 0x1813f9965: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5283;

    // 0x1813f9969: mov r9, rbx
    r9 = v6284;

    // 0x1813f996c: mov r10, qword ptr [rbp - 0x30]
    r10 = v4874;

    // 0x1813f9970: or r9, r10
    r9 = v6288;

    // 0x1813f9973: mov r15, qword ptr [rbp - 0x88]
    r15 = v3155;

    // 0x1813f997a: or r9, r15
    r9 = v6297;

    // 0x1813f997d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5000;

    // 0x1813f9981: or r9, rsi
    r9 = v6306;

    // 0x1813f9984: or r9, r14
    r9 = v6277;

    // 0x1813f9987: or r9, qword ptr [rbp - 0x10]
    r9 = v5560;

    // 0x1813f998f: add rax, rcx
    rax = v6265;

    // 0x1813f99a0: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x1813f99c1: mov rax, qword ptr [rbp - 0xd8]
    rax = v3329;

    // 0x1813f99c8: sub rax, rdi
    rax = t104;

    // 0x1813f99d5: add rax, r11
    rax = t105;

    // 0x1813f99d8: mov r8, r15
    r8 = v6297;

    // 0x1813f99df: add rdi, r8
    rdi = v6375;

    // 0x1813f99e2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3368;

    // 0x1813f99e9: sub rcx, rdi
    rcx = t106;

    // 0x1813f99ec: add rdx, rcx
    rdx = t107;

    // 0x1813f99ef: mov rcx, rsi
    rcx = v6306;

    // 0x1813f99f2: or rcx, r10
    rcx = v6288;

    // 0x1813f99f9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3400;

    // 0x1813f9a00: sub r10, rdi
    r10 = t108;

    // 0x1813f9a03: sub r10, rdx
    r10 = v6449;

    // 0x1813f9a06: add r10, r11
    r10 = t109;

    // 0x1813f9a09: mov rsi, r10
    rsi = v6465;

    // 0x1813f9a0c: sub rax, r8
    rax = v6394;

    // 0x1813f9a0f: sub rax, rdx
    rax = v6475;

    // 0x1813f9a12: add rdx, rdi
    rdx = v6408;

    // 0x1813f9a15: mov r11, qword ptr [rbp - 0x10]
    r11 = v5560;

    // 0x1813f9a19: mov r10, r11
    r10 = v6499;

    // 0x1813f9a1c: or r10, rbx
    r10 = v6284;

    // 0x1813f9a23: sub rax, rsi
    rax = v6483;

    // 0x1813f9a26: add rdx, rsi
    rdx = v6491;

    // 0x1813f9a3a: add rsi, rax
    rsi = v6532;

    // 0x1813f9a3d: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x1813f9a52: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3342;

    // 0x1813f9a59: sub rdx, rdi
    rdx = t110;

    // 0x1813f9a66: add rdx, rsi
    rdx = t111;

    // 0x1813f9a69: mov r8, r15
    r8 = v6297;

    // 0x1813f9a70: add rdi, r8
    rdi = v6567;

    // 0x1813f9a73: mov rax, qword ptr [rbp - 0xf0]
    rax = v3303;

    // 0x1813f9a7a: sub rax, rdi
    rax = t112;

    // 0x1813f9a7d: add rax, rsi
    rax = t113;

    // 0x1813f9a94: sub rcx, rax
    rcx = v6639;

    // 0x1813f9aa8: sub rdx, r8
    rdx = v6586;

    // 0x1813f9aab: sub rdx, rax
    rdx = v6669;

    // 0x1813f9aae: add rax, rdi
    rax = v6600;

    // 0x1813f9ab1: sub rdx, rsi
    rdx = v6677;

    // 0x1813f9ab4: add rax, rsi
    rax = v6685;

    // 0x1813f9ac8: add rcx, rdx
    rcx = v6711;

    // 0x1813f9ad2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3372;

    // 0x1813f9ad9: sub rcx, qword ptr [rbp - 0xc8]
    rcx = t114;

    // 0x1813f9aea: add rcx, rax
    rcx = t115;

    // 0x1813f9af1: add rcx, qword ptr [rbp - 0xd0]
    rcx = v3916;

    // 0x1813f9aff: mov dl, byte ptr [rbp - 2]
    rdx = t116;

    // 0x1813f9b02: or dl, byte ptr [rbp - 4]
    rdx = t117;

    // 0x1813f9b08: mov cl, byte ptr [rbp - 3]
    rcx = t118;

    // 0x1813f9b0b: or cl, al
    rcx = t119;

    // 0x1813f9b0d: or dl, cl
    rdx = t120;

    // 0x1813f9b0f: mov cl, byte ptr [rbp - 5]
    rcx = t121;

    // 0x1813f9b12: or cl, al
    rcx = t122;

    // 0x1813f9b14: and cl, dl
    rcx = t123;

    // 0x1813f9b16: mov r10, qword ptr [rbp - 0x70]
    r10 = v3957;

    // 0x1813f9b1a: mov rax, r10
    rax = v6828;

    // 0x1813f9b1d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4085;

    // 0x1813f9b24: sub rax, r9
    rax = t124;

    // 0x1813f9b27: movzx ecx, cl
    rcx = t125;

    // 0x1813f9b2a: or r14, rcx
    r14 = v6844;

    // 0x1813f9b2d: imul rax, r14
    rax = t126;

    // 0x1813f9b31: add rax, r9
    rax = t127;

    // 0x1813f9b3b: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3436;

    // 0x1813f9b42: sub rdi, r9
    rdi = t128;

    // 0x1813f9b45: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3423;

    // 0x1813f9b4c: sbb rdx, r10
    rdx = t129;

    // 0x1813f9b5b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5868;

    // 0x1813f9b64: mov r13, qword ptr [rbp - 0x18]
    r13 = v5827;

    // 0x1813f9b68: or rsi, r13
    rsi = v6923;

    // 0x1813f9b6b: or rcx, rsi
    rcx = v6844;

    // 0x1813f9b6e: imul rdx, rcx
    rdx = t130;

    // 0x1813f9b72: mov rsi, rdx
    rsi = v6939;

    // 0x1813f9b75: mov rax, rcx
    rax = v6932;

    // 0x1813f9b78: mul rdi
    rax = t131;
    rdx = t132;

    // 0x1813f9b7b: or rdx, rsi
    rdx = t133;

    // 0x1813f9b7e: add rax, r9
    rax = t134;

    // 0x1813f9b81: adc rdx, r10
    rdx = t135;

    // 0x1813f9b9c: imul rax, r14
    rax = t136;

    // 0x1813f9baa: add rdx, rax
    rdx = t137;

    // 0x1813f9bb9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3477;

    // 0x1813f9bc0: sub rdx, r10
    rdx = t138;

    // 0x1813f9bc3: mov rax, qword ptr [rbp - 0x118]
    rax = v3464;

    // 0x1813f9bca: sbb rax, 0
    rax = t139;

    // 0x1813f9bce: imul rax, rcx
    rax = t140;

    // 0x1813f9bd2: imul rdx, rcx
    rdx = t141;

    // 0x1813f9bd6: add rdx, r10
    rdx = t142;

    // 0x1813f9bd9: adc rax, 0
    rax = t143;

    // 0x1813f9beb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4672;

    // 0x1813f9bef: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5589;

    // 0x1813f9bf3: sub rdx, rcx
    rdx = t144;

    // 0x1813f9c00: add rax, rdx
    rax = t145;

    // 0x1813f9c07: add rax, rcx
    rax = v7094;

    // 0x1813f9c1e: sub r12, rcx
    r12 = v7142;

    // 0x1813f9c35: add rax, rcx
    rax = v7168;

    // 0x1813f9c45: mov r10, qword ptr [rbp - 0x40]
    r10 = v6211;

    // 0x1813f9c4d: add rcx, rdx
    rcx = v7186;

    // 0x1813f9c6f: add rax, rcx
    rax = v7225;

    // 0x1813f9c77: sub rcx, rax
    rcx = v7221;

    // 0x1813f9c84: add rdx, rcx
    rdx = v7247;

    // 0x1813f9c8c: sub rcx, rdx
    rcx = v7239;

    // 0x1813f9c99: add rsi, rcx
    rsi = v7269;

    // 0x1813f9ca1: sub rcx, rsi
    rcx = v7261;

    // 0x1813f9cae: add rdi, rcx
    rdi = v7291;

    // 0x1813f9cb5: sub rcx, rdi
    rcx = v7283;

    // 0x1813f9cc2: add r8, rcx
    r8 = v7313;

    // 0x1813f9cc9: sub rcx, r8
    rcx = v7305;

    // 0x1813f9cd6: add r9, rcx
    r9 = v7335;

    // 0x1813f9cdd: add rax, qword ptr [rbp - 0x120]
    rax = v3179;

    // 0x1813f9ce4: add rax, rdx
    rax = v7349;

    // 0x1813f9ce7: add rax, rsi
    rax = v7357;

    // 0x1813f9cea: add rax, rdi
    rax = v7365;

    // 0x1813f9ced: add rax, r8
    rax = v7373;

    // 0x1813f9cf0: add rax, r9
    rax = v7381;

    // 0x1813f9d04: mov r12, rbx
    r12 = v6552;

    // 0x1813f9d0e: pop rbp
    rbp = v2057;

    // 0x18039e57e: mov rsp, r12
    rsp = v7415;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6333;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6544;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6723;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6766;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6857;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t146;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7013;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t147;

    // 0x1800443f5: mov rbx, rdx
    rbx = v7459;

    // 0x1800443f8: mov rdi, rcx
    rdi = v7457;

    // 0x180044405: mov r12, rdx
    r12 = v7459;

    // 0x18004440c: mov r10, r12
    r10 = v7611;

    // 0x180044413: mov rcx, r12
    rcx = v7611;

    // 0x18004441d: mov rsi, r8
    rsi = v7449;

    // 0x180044427: mov r8, rdx
    r8 = v7644;

    // 0x18004442a: sub r8, rcx
    r8 = v7646;

    // 0x18004443a: mov r14, r9
    r14 = v7471;

    // 0x180044444: xor r12, rbx
    r12 = 0x870563389251efd3;

    // 0x18004449b: mov rdx, rdi
    rdx = v7707;

    // 0x180005711: mov rax, rcx
    rax = v7729;

    // 0x18000571e: mov rsi, rcx
    rsi = v7729;

    // 0x180005725: mov r9, rsi
    r9 = v7804;

    // 0x18000572c: mov rcx, rsi
    rcx = v7804;

    // 0x18000580e: mov rcx, rax
    rcx = v7900;

    // 0x180005815: pop rdi
    rdi = v7707;

    // 0x180005816: pop rsi
    rsi = v7640;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7752;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7921;

    // 0x180185aad: mov rdx, rcx
    rdx = v7921;

    // 0x180185ab4: mov r15, rdx
    r15 = v8026;

    // 0x180185abb: mov rcx, rdx
    rcx = v8026;

    // 0x180185acc: xor r15, rbx
    r15 = 0xdd1d73d274abf43c;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v8143;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8107;

    // 0x18000fb89: mov rdx, r8
    rdx = v8160;

    // 0x18000fb90: mov r10, rdx
    r10 = v8239;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8239;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8294;

    // 0x18000fc04: mov rax, r10
    rax = v8331;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee7f = t155;
    *(uint8_t*)0x7fff001fee7e = t156;
    *(uint8_t*)0x7fff001fee7d = t157;
    *(uint8_t*)0x7fff001fee7c = t158;
    *(uint8_t*)0x7fff001fee7b = t159;
    *(uint8_t*)0x7fff001fee7a = t160;
    *(uint8_t*)0x7fff001fee79 = t161;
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
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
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
    *(uint8_t*)0x7fff001feebf = t169;
    *(uint8_t*)0x7fff001feebe = t170;
    *(uint8_t*)0x7fff001feebd = t171;
    *(uint8_t*)0x7fff001feebc = t172;
    *(uint8_t*)0x7fff001feebb = t173;
    *(uint8_t*)0x7fff001feeba = t174;
    *(uint8_t*)0x7fff001feeb9 = t175;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t176;
    *(uint8_t*)0x7fff001feec6 = t177;
    *(uint8_t*)0x7fff001feec5 = t178;
    *(uint8_t*)0x7fff001feec4 = t179;
    *(uint8_t*)0x7fff001feec3 = t180;
    *(uint8_t*)0x7fff001feec2 = t181;
    *(uint8_t*)0x7fff001feec1 = t182;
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
    *(uint8_t*)0x7fff001feee7 = t183;
    *(uint8_t*)0x7fff001feee6 = t184;
    *(uint8_t*)0x7fff001feee5 = t185;
    *(uint8_t*)0x7fff001feee4 = t186;
    *(uint8_t*)0x7fff001feee3 = t187;
    *(uint8_t*)0x7fff001feee2 = t188;
    *(uint8_t*)0x7fff001feee1 = t189;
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
    *(uint8_t*)0x7fff001feeff = t190;
    *(uint8_t*)0x7fff001feefe = t191;
    *(uint8_t*)0x7fff001feefd = t192;
    *(uint8_t*)0x7fff001feefc = t193;
    *(uint8_t*)0x7fff001feefb = t194;
    *(uint8_t*)0x7fff001feefa = t195;
    *(uint8_t*)0x7fff001feef9 = t196;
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
    *(uint8_t*)0x7fff001fef0f = t197;
    *(uint8_t*)0x7fff001fef0e = t198;
    *(uint8_t*)0x7fff001fef0d = t199;
    *(uint8_t*)0x7fff001fef0c = t200;
    *(uint8_t*)0x7fff001fef0b = t201;
    *(uint8_t*)0x7fff001fef0a = t202;
    *(uint8_t*)0x7fff001fef09 = t203;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t204;
    *(uint8_t*)0x7fff001fef36 = t205;
    *(uint8_t*)0x7fff001fef35 = t206;
    *(uint8_t*)0x7fff001fef34 = t207;
    *(uint8_t*)0x7fff001fef33 = t208;
    *(uint8_t*)0x7fff001fef32 = t209;
    *(uint8_t*)0x7fff001fef31 = t210;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t218;
    *(uint8_t*)0x7fff001fef7e = t219;
    *(uint8_t*)0x7fff001fef7d = t220;
    *(uint8_t*)0x7fff001fef7c = t221;
    *(uint8_t*)0x7fff001fef7b = t222;
    *(uint8_t*)0x7fff001fef7a = t223;
    *(uint8_t*)0x7fff001fef79 = t224;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t225;
    *(uint8_t*)0x7fff001fefbe = t226;
    *(uint8_t*)0x7fff001fefbd = t227;
    *(uint8_t*)0x7fff001fefbc = t228;
    *(uint8_t*)0x7fff001fefbb = t229;
    *(uint8_t*)0x7fff001fefba = t230;
    *(uint8_t*)0x7fff001fefb9 = t231;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ec630: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816c356a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816c357b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813f8dfa: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813f8e1f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeef9b97da7c6e669;

    // 0x1813f8e32: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeef9b97da7c6e66a;

    // 0x1813f8f45: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb8811b3278bc08d;

    // 0x1813f8f52: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3155;

    // 0x1813f8f6c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3179;

    // 0x1813f8f90: cmp edx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1813f8fa7: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813f8fae: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc3;
    *(uint8_t*)0x7fff001feda6 = 0x43;
    *(uint8_t*)0x7fff001feda5 = 0x79;
    *(uint8_t*)0x7fff001feda4 = 0x34;
    *(uint8_t*)0x7fff001feda3 = 0x8d;
    *(uint8_t*)0x7fff001feda2 = 0xeb;
    *(uint8_t*)0x7fff001feda1 = 0xd7;
    *(uint64_t*)0x7fff001feda0 = v3290;

    // 0x1813f8fba: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t232;
    *(uint8_t*)0x7fff001fed46 = t233;
    *(uint8_t*)0x7fff001fed45 = t234;
    *(uint8_t*)0x7fff001fed44 = t235;
    *(uint8_t*)0x7fff001fed43 = t236;
    *(uint8_t*)0x7fff001fed42 = t237;
    *(uint8_t*)0x7fff001fed41 = t238;
    *(uint64_t*)0x7fff001fed40 = v3303;

    // 0x1813f8fc6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t239;
    *(uint8_t*)0x7fff001fed76 = t240;
    *(uint8_t*)0x7fff001fed75 = t241;
    *(uint8_t*)0x7fff001fed74 = t242;
    *(uint8_t*)0x7fff001fed73 = t243;
    *(uint8_t*)0x7fff001fed72 = t244;
    *(uint8_t*)0x7fff001fed71 = t245;
    *(uint64_t*)0x7fff001fed70 = v3316;

    // 0x1813f8fd2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t246;
    *(uint8_t*)0x7fff001fed5e = t247;
    *(uint8_t*)0x7fff001fed5d = t248;
    *(uint8_t*)0x7fff001fed5c = t249;
    *(uint8_t*)0x7fff001fed5b = t250;
    *(uint8_t*)0x7fff001fed5a = t251;
    *(uint8_t*)0x7fff001fed59 = t252;
    *(uint64_t*)0x7fff001fed58 = v3329;

    // 0x1813f8fe1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t253;
    *(uint8_t*)0x7fff001fed4e = t254;
    *(uint8_t*)0x7fff001fed4d = t255;
    *(uint8_t*)0x7fff001fed4c = t256;
    *(uint8_t*)0x7fff001fed4b = t257;
    *(uint8_t*)0x7fff001fed4a = t258;
    *(uint8_t*)0x7fff001fed49 = t259;
    *(uint64_t*)0x7fff001fed48 = v3342;

    // 0x1813f8ff0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t260;
    *(uint8_t*)0x7fff001fedfe = t261;
    *(uint8_t*)0x7fff001fedfd = t262;
    *(uint8_t*)0x7fff001fedfc = t263;
    *(uint8_t*)0x7fff001fedfb = t264;
    *(uint8_t*)0x7fff001fedfa = t265;
    *(uint8_t*)0x7fff001fedf9 = t266;
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x1813f900c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t267;
    *(uint8_t*)0x7fff001fed3e = t268;
    *(uint8_t*)0x7fff001fed3d = t269;
    *(uint8_t*)0x7fff001fed3c = t270;
    *(uint8_t*)0x7fff001fed3b = t271;
    *(uint8_t*)0x7fff001fed3a = t272;
    *(uint8_t*)0x7fff001fed39 = t273;
    *(uint64_t*)0x7fff001fed38 = v3372;

    // 0x1813f9023: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3387;

    // 0x1813f902f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t274;
    *(uint8_t*)0x7fff001fed56 = t275;
    *(uint8_t*)0x7fff001fed55 = t276;
    *(uint8_t*)0x7fff001fed54 = t277;
    *(uint8_t*)0x7fff001fed53 = t278;
    *(uint8_t*)0x7fff001fed52 = t279;
    *(uint8_t*)0x7fff001fed51 = t280;
    *(uint64_t*)0x7fff001fed50 = v3400;

    // 0x1813f9036: mov eax, dword ptr [r12 + 0x138]
    *(bytes<0>*)<sym> = t281;

    // 0x1813f903e: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t222;
    *(uint8_t*)0x7fff001fee1a = t223;
    *(uint8_t*)0x7fff001fee19 = t224;
    *(uint32_t*)0x7fff001fee18 = v3413;

    // 0x1813f9049: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3423;

    // 0x1813f9058: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3436;

    // 0x1813f9067: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3449;

    // 0x1813f907b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3464;

    // 0x1813f908a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3477;

    // 0x1813f9091: mov qword ptr [rsi + r15], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2792;

    // 0x1813f90c6: mov qword ptr [rdx + rsi], r15
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2792;

    // 0x1813f90ca: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1813f9108: mov qword ptr [r9 + rsi], r15
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint64_t*)0x68 = v2792;

    // 0x1813f912f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3546;

    // 0x1813f9174: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9c868bf7dacef1b7;

    // 0x1813f9177: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1813f917b: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1813f918b: cmp r13, r12
    *(bytes<0>*)<sym> = 0x9c868bf7dacef1b8;

    // 0x1813f91a2: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t282;
    *(uint8_t*)0x7fff001fed6e = t283;
    *(uint8_t*)0x7fff001fed6d = t284;
    *(uint8_t*)0x7fff001fed6c = t285;
    *(uint8_t*)0x7fff001fed6b = t286;
    *(uint8_t*)0x7fff001fed6a = t287;
    *(uint8_t*)0x7fff001fed69 = t288;
    *(uint64_t*)0x7fff001fed68 = v3735;

    // 0x1813f91cc: cmp r13, r11
    *(bytes<0>*)<sym> = 0x834f5903b17fe2de;

    // 0x1813f91d2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3872;

    // 0x1813f91e0: mov qword ptr [r11 + r15], r8
    *(uint8_t*)0x8f = t289;
    *(uint8_t*)0x8e = t290;
    *(uint8_t*)0x8d = t291;
    *(uint8_t*)0x8c = t292;
    *(uint8_t*)0x8b = t293;
    *(uint8_t*)0x8a = t294;
    *(uint8_t*)0x89 = t295;
    *(uint64_t*)0x88 = v3368;

    // 0x1813f91f7: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t296;
    *(uint8_t*)0x7fff001fed66 = t297;
    *(uint8_t*)0x7fff001fed65 = t298;
    *(uint8_t*)0x7fff001fed64 = t299;
    *(uint8_t*)0x7fff001fed63 = t300;
    *(uint8_t*)0x7fff001fed62 = t301;
    *(uint8_t*)0x7fff001fed61 = t302;
    *(uint64_t*)0x7fff001fed60 = v3916;

    // 0x1813f9211: mov r12d, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1813f9214: and r12d, r15d
    *(bytes<0>*)<sym> = t304;

    // 0x1813f9217: lea r11d, [rcx + 0x10]
    *(bytes<0>*)<sym> = t305;

    // 0x1813f921b: and r11d, r15d
    *(bytes<0>*)<sym> = t306;

    // 0x1813f9225: mov ecx, eax
    *(bytes<0>*)<sym> = t307;

    // 0x1813f9227: and ecx, r15d
    *(bytes<0>*)<sym> = t308;

    // 0x1813f922a: cmp r11d, r12d
    *(bytes<0>*)<sym> = t309;

    // 0x1813f922d: adc eax, 0
    *(bytes<0>*)<sym> = t310;

    // 0x1813f9230: and r15d, eax
    *(bytes<0>*)<sym> = t311;

    // 0x1813f9241: cmp r15d, ecx
    *(bytes<0>*)<sym> = t312;

    // 0x1813f9253: movzx eax, al
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x1813f925d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t315;
    *(uint8_t*)0x7fff001fed7e = t316;
    *(uint8_t*)0x7fff001fed7d = t317;
    *(uint8_t*)0x7fff001fed7c = t318;
    *(uint8_t*)0x7fff001fed7b = t319;
    *(uint8_t*)0x7fff001fed7a = t320;
    *(uint8_t*)0x7fff001fed79 = t321;
    *(uint64_t*)0x7fff001fed78 = v4085;

    // 0x1813f9293: movdqu xmmword ptr [r9 + r10], xmm1
    *(uint8_t*)0x87 = 0x0;
    *(uint8_t*)0x86 = 0x0;
    *(uint8_t*)0x85 = 0x0;
    *(uint8_t*)0x84 = 0x0;
    *(uint8_t*)0x83 = 0x0;
    *(uint8_t*)0x82 = 0x0;
    *(uint8_t*)0x81 = 0x0;
    *(uint8_t*)0x80 = 0x0;
    *(uint8_t*)0x7f = 0x0;
    *(uint8_t*)0x7e = 0x0;
    *(uint8_t*)0x7d = 0x0;
    *(uint8_t*)0x7c = 0x0;
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint128_t*)0x78 = 0x0;

    // 0x1813f92d5: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x97 = t322;
    *(uint8_t*)0x96 = t323;
    *(uint8_t*)0x95 = t324;
    *(uint8_t*)0x94 = t325;
    *(uint8_t*)0x93 = t326;
    *(uint8_t*)0x92 = t327;
    *(uint8_t*)0x91 = t328;
    *(uint64_t*)0x90 = v4229;

    // 0x1813f92e9: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t289;
    *(uint8_t*)0x7fff001fed86 = t290;
    *(uint8_t*)0x7fff001fed85 = t291;
    *(uint8_t*)0x7fff001fed84 = t292;
    *(uint8_t*)0x7fff001fed83 = t293;
    *(uint8_t*)0x7fff001fed82 = t294;
    *(uint8_t*)0x7fff001fed81 = t295;
    *(uint64_t*)0x7fff001fed80 = v3368;

    // 0x1813f9336: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t329;
    *(uint8_t*)0x7fff001fedc6 = t330;
    *(uint8_t*)0x7fff001fedc5 = t331;
    *(uint8_t*)0x7fff001fedc4 = t332;
    *(uint8_t*)0x7fff001fedc3 = t333;
    *(uint8_t*)0x7fff001fedc2 = t334;
    *(uint8_t*)0x7fff001fedc1 = t335;
    *(uint64_t*)0x7fff001fedc0 = v3957;

    // 0x1813f933d: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4133;

    // 0x1813f9367: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x9f = 0x0;
    *(uint8_t*)0x9e = 0x0;
    *(uint8_t*)0x9d = 0x60;
    *(uint8_t*)0x9c = 0x0;
    *(uint8_t*)0x9b = 0x0;
    *(uint8_t*)0x9a = 0x0;
    *(uint8_t*)0x99 = 0x4;
    *(uint64_t*)0x98 = v4411;

    // 0x1813f93f8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t336;
    *(uint8_t*)0x7fff001fedf6 = t337;
    *(uint8_t*)0x7fff001fedf5 = t338;
    *(uint8_t*)0x7fff001fedf4 = t339;
    *(uint8_t*)0x7fff001fedf3 = t340;
    *(uint8_t*)0x7fff001fedf2 = t341;
    *(uint8_t*)0x7fff001fedf1 = t342;
    *(uint64_t*)0x7fff001fedf0 = v4579;

    // 0x1813f9438: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x8;
    *(uint8_t*)0x7fff001fede6 = 0xc9;
    *(uint8_t*)0x7fff001fede5 = 0x8b;
    *(uint8_t*)0x7fff001fede4 = 0x60;
    *(uint8_t*)0x7fff001fede3 = 0x59;
    *(uint8_t*)0x7fff001fede2 = 0x88;
    *(uint8_t*)0x7fff001fede1 = 0x76;
    *(uint64_t*)0x7fff001fede0 = v4672;

    // 0x1813f94dc: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0x32;

    // 0x1813f94e8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4874;

    // 0x1813f9543: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe3efcd6a65fe8f10;

    // 0x1813f9556: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5000;

    // 0x1813f95c5: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x45;
    *(uint8_t*)0x7fff001fedce = 0x50;
    *(uint8_t*)0x7fff001fedcd = 0x17;
    *(uint8_t*)0x7fff001fedcc = 0x8b;
    *(uint8_t*)0x7fff001fedcb = 0xdd;
    *(uint8_t*)0x7fff001fedca = 0x47;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1813f95d8: mov ecx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1813f9607: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x1813f962d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5283;

    // 0x1813f9648: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t345;
    *(uint8_t*)0x7fff001fee2c = t345;

    // 0x1813f966f: mov ecx, edx
    *(bytes<0>*)<sym> = t346;

    // 0x1813f9681: mov dword ptr [rcx + r8], edx
    *(uint8_t*)0x63 = t222;
    *(uint8_t*)0x62 = t223;
    *(uint8_t*)0x61 = t224;
    *(uint8_t*)0x60 = t347;
    *(uint32_t*)0x60 = v3413;

    // 0x1813f969c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t348;
    *(uint8_t*)0x7fff001fee2d = t348;

    // 0x1813f96ca: mov ecx, edx
    *(bytes<0>*)<sym> = t349;

    // 0x1813f96e8: cmp r11, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x1813f96f1: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t351;
    *(uint8_t*)0x7fff001fee2e = t351;

    // 0x1813f9718: mov ecx, edx
    *(bytes<0>*)<sym> = t352;

    // 0x1813f9724: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5560;

    // 0x1813f9732: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t353;
    *(uint8_t*)0x7fff001fedee = t354;
    *(uint8_t*)0x7fff001feded = t355;
    *(uint8_t*)0x7fff001fedec = t356;
    *(uint8_t*)0x7fff001fedeb = t357;
    *(uint8_t*)0x7fff001fedea = t358;
    *(uint8_t*)0x7fff001fede9 = t359;
    *(uint64_t*)0x7fff001fede8 = v5589;

    // 0x1813f973f: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5118;

    // 0x1813f9749: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5300;

    // 0x1813f97f3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5827;

    // 0x1813f980a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1b78bd7aff65337b;

    // 0x1813f9813: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5868;

    // 0x1813f9854: mov byte ptr [rcx + r9], dl
    *(uint8_t*)0x7fff001fed00 = t360;
    *(uint8_t*)0x7fff001fed00 = t360;

    // 0x1813f986c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x15d9024322d0bb25;

    // 0x1813f9873: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813f98be: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3e7dc96493c41660;

    // 0x1813f98c7: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1813f993e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6211;

    // 0x1813f9949: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xac;
    *(uint8_t*)0x7fff001fedfe = 0x7b;
    *(uint8_t*)0x7fff001fedfd = 0x91;
    *(uint8_t*)0x7fff001fedfc = 0x6f;
    *(uint8_t*)0x7fff001fedfb = 0x9d;
    *(uint8_t*)0x7fff001fedfa = 0x71;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v6233;

    // 0x1813f9951: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = 0xac;
    *(uint8_t*)0x7fff001fee46 = 0x7b;
    *(uint8_t*)0x7fff001fee45 = 0x91;
    *(uint8_t*)0x7fff001fee44 = 0x6f;
    *(uint8_t*)0x7fff001fee43 = 0x9d;
    *(uint8_t*)0x7fff001fee42 = 0x71;
    *(uint8_t*)0x7fff001fee41 = 0xc1;
    *(uint64_t*)0x7fff001fee40 = v6233;

    // 0x1813f9992: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6333;

    // 0x1813f9a41: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6544;

    // 0x1813f9acb: mov qword ptr [rbx + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0xfa;
    *(uint8_t*)0x7fff001feec6 = 0x16;
    *(uint8_t*)0x7fff001feec5 = 0x76;
    *(uint8_t*)0x7fff001feec4 = 0x19;
    *(uint8_t*)0x7fff001feec3 = 0x67;
    *(uint8_t*)0x7fff001feec2 = 0x39;
    *(uint8_t*)0x7fff001feec1 = 0x66;
    *(uint64_t*)0x7fff001feec0 = v6723;

    // 0x1813f9af8: mov qword ptr [rbx + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t361;
    *(uint8_t*)0x7fff001fef0e = t362;
    *(uint8_t*)0x7fff001fef0d = t363;
    *(uint8_t*)0x7fff001fef0c = t364;
    *(uint8_t*)0x7fff001fef0b = t365;
    *(uint8_t*)0x7fff001fef0a = t366;
    *(uint8_t*)0x7fff001fef09 = t367;
    *(uint64_t*)0x7fff001fef08 = v6766;

    // 0x1813f9b27: movzx ecx, cl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x1813f9b34: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t370;
    *(uint8_t*)0x7fff001fef36 = t371;
    *(uint8_t*)0x7fff001fef35 = t372;
    *(uint8_t*)0x7fff001fef34 = t373;
    *(uint8_t*)0x7fff001fef33 = t374;
    *(uint8_t*)0x7fff001fef32 = t375;
    *(uint8_t*)0x7fff001fef31 = t376;
    *(uint64_t*)0x7fff001fef30 = v6857;

    // 0x1813f9b84: mov qword ptr [rbx + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t377;
    *(uint8_t*)0x7fff001fef8e = t378;
    *(uint8_t*)0x7fff001fef8d = t379;
    *(uint8_t*)0x7fff001fef8c = t380;
    *(uint8_t*)0x7fff001fef8b = t381;
    *(uint8_t*)0x7fff001fef8a = t382;
    *(uint8_t*)0x7fff001fef89 = t383;
    *(uint64_t*)0x7fff001fef88 = v6967;

    // 0x1813f9b8b: mov qword ptr [rbx + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t384;
    *(uint8_t*)0x7fff001fef86 = t385;
    *(uint8_t*)0x7fff001fef85 = t386;
    *(uint8_t*)0x7fff001fef84 = t387;
    *(uint8_t*)0x7fff001fef83 = t388;
    *(uint8_t*)0x7fff001fef82 = t389;
    *(uint8_t*)0x7fff001fef81 = t390;
    *(uint64_t*)0x7fff001fef80 = v6959;

    // 0x1813f9bb2: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7013;

    // 0x1813f9bdd: mov qword ptr [rbx + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t391;
    *(uint8_t*)0x7fff001fefce = t392;
    *(uint8_t*)0x7fff001fefcd = t393;
    *(uint8_t*)0x7fff001fefcc = t394;
    *(uint8_t*)0x7fff001fefcb = t395;
    *(uint8_t*)0x7fff001fefca = t396;
    *(uint8_t*)0x7fff001fefc9 = t397;
    *(uint64_t*)0x7fff001fefc8 = v7064;

    // 0x1813f9be4: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t398;
    *(uint8_t*)0x7fff001fefc6 = t399;
    *(uint8_t*)0x7fff001fefc5 = t400;
    *(uint8_t*)0x7fff001fefc4 = t401;
    *(uint8_t*)0x7fff001fefc3 = t402;
    *(uint8_t*)0x7fff001fefc2 = t403;
    *(uint8_t*)0x7fff001fefc1 = t404;
    *(uint64_t*)0x7fff001fefc0 = v7056;

    // 0x1813f9c50: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7200;

    // 0x18039e581: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe5;
    *(uint64_t*)0x7fff001fee38 = 0x18039e586;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t405;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t406;

    // 0x18039e58e: call 0x1800443e8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe5;
    *(uint64_t*)0x7fff001feff8 = 0x18039e593;

    // 0x1800443e8: push r15
    *(uint8_t*)0x7fff001feff7 = t407;
    *(uint8_t*)0x7fff001feff6 = t408;
    *(uint8_t*)0x7fff001feff5 = t409;
    *(uint8_t*)0x7fff001feff4 = t410;
    *(uint8_t*)0x7fff001feff3 = t411;
    *(uint8_t*)0x7fff001feff2 = t412;
    *(uint8_t*)0x7fff001feff1 = t413;
    *(uint64_t*)0x7fff001feff0 = v7465;

    // 0x1800443ea: push r14
    *(uint8_t*)0x7fff001fefef = t414;
    *(uint8_t*)0x7fff001fefee = t415;
    *(uint8_t*)0x7fff001fefed = t416;
    *(uint8_t*)0x7fff001fefec = t417;
    *(uint8_t*)0x7fff001fefeb = t418;
    *(uint8_t*)0x7fff001fefea = t419;
    *(uint8_t*)0x7fff001fefe9 = t420;
    *(uint64_t*)0x7fff001fefe8 = v7469;

    // 0x1800443ec: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7479;

    // 0x1800443ee: push rsi
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v7485;

    // 0x1800443ef: push rdi
    *(uint8_t*)0x7fff001fefd7 = t428;
    *(uint8_t*)0x7fff001fefd6 = t429;
    *(uint8_t*)0x7fff001fefd5 = t430;
    *(uint8_t*)0x7fff001fefd4 = t431;
    *(uint8_t*)0x7fff001fefd3 = t432;
    *(uint8_t*)0x7fff001fefd2 = t433;
    *(uint8_t*)0x7fff001fefd1 = t434;
    *(uint64_t*)0x7fff001fefd0 = v7443;

    // 0x1800443f0: push rbx
    *(uint8_t*)0x7fff001fefcf = t435;
    *(uint8_t*)0x7fff001fefce = t436;
    *(uint8_t*)0x7fff001fefcd = t437;
    *(uint8_t*)0x7fff001fefcc = t438;
    *(uint8_t*)0x7fff001fefcb = t439;
    *(uint8_t*)0x7fff001fefca = t440;
    *(uint8_t*)0x7fff001fefc9 = t441;
    *(uint64_t*)0x7fff001fefc8 = v7477;

    // 0x180044431: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x18004449e: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x4;
    *(uint8_t*)0x7fff001fef99 = 0x44;
    *(uint64_t*)0x7fff001fef98 = 0x1800444a1;

    // 0x18000570b: push rsi
    *(uint64_t*)0x7fff001fef90 = v7640;

    // 0x18000570c: push rdi
    *(uint64_t*)0x7fff001fef88 = v7707;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v7752;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = 0xfffffffffffff081;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef97 = t407;
    *(uint8_t*)0x7fff001fef96 = t408;
    *(uint8_t*)0x7fff001fef95 = t409;
    *(uint8_t*)0x7fff001fef94 = t410;
    *(uint8_t*)0x7fff001fef93 = t411;
    *(uint8_t*)0x7fff001fef92 = t412;
    *(uint8_t*)0x7fff001fef91 = t413;
    *(uint64_t*)0x7fff001fef90 = v7465;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef8f = t442;
    *(uint8_t*)0x7fff001fef8e = t443;
    *(uint8_t*)0x7fff001fef8d = t444;
    *(uint8_t*)0x7fff001fef8c = t445;
    *(uint8_t*)0x7fff001fef8b = t446;
    *(uint8_t*)0x7fff001fef8a = t447;
    *(uint8_t*)0x7fff001fef89 = t448;
    *(uint64_t*)0x7fff001fef88 = v7672;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef87 = 0x87;
    *(uint8_t*)0x7fff001fef86 = 0x5;
    *(uint8_t*)0x7fff001fef85 = 0x63;
    *(uint8_t*)0x7fff001fef84 = 0x38;
    *(uint8_t*)0x7fff001fef83 = 0x92;
    *(uint8_t*)0x7fff001fef82 = 0x51;
    *(uint8_t*)0x7fff001fef81 = 0xef;
    *(uint64_t*)0x7fff001fef80 = v7685;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v7934;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v7931;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef6f = 0xfa;
    *(uint8_t*)0x7fff001fef6e = 0x16;
    *(uint8_t*)0x7fff001fef6d = 0x76;
    *(uint8_t*)0x7fff001fef6c = 0x19;
    *(uint8_t*)0x7fff001fef6b = 0x67;
    *(uint8_t*)0x7fff001fef6a = 0x39;
    *(uint8_t*)0x7fff001fef69 = 0x66;
    *(uint64_t*)0x7fff001fef68 = v7603;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x18;
    *(uint8_t*)0x7fff001fef39 = 0x5b;
    *(uint64_t*)0x7fff001fef38 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8018;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8089;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = 0x5f;
    *(uint8_t*)0x7fff001fef26 = 0x80;
    *(uint8_t*)0x7fff001fef25 = 0xd0;
    *(uint8_t*)0x7fff001fef24 = 0x93;
    *(uint8_t*)0x7fff001fef23 = 0xcf;
    *(uint8_t*)0x7fff001fef22 = 0x5c;
    *(uint8_t*)0x7fff001fef21 = 0x13;
    *(uint64_t*)0x7fff001fef20 = v8020;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
