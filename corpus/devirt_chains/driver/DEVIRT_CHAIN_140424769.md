# Devirtualized pseudocode — chain driver_140424769

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424769` |
| seed | `0x93d1ebbf01b96dd0` |
| insns_emulated | `3441` |
| expected_insns | `793` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x665bb55253f16f1d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 757 |
| raw mem_writes | 6194 |
| stmts after lifting | 1863 |
| constant-only writes before fold | 932 |
| constant-only writes after fold  | 932 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 421 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x665bb55253f15ae9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x665bb55253f16f1f
```

## CSE common sub-expressions

```
    t1 = (v2800 + v2794)
    t2 = (v2817 - v2807)
    t3 = (v2827 + v2819)
    t4 = (v2926 + v2807)
    t5 = (v2794 - v3550)
    t6 = (v3552 + v3543)
    t7 = (v3572 ^ v3570)
    t8 = (v3574 * v3570)
    t9 = (v3585 >> 0x3c)
   t10 = (v3594 >> 0x20)
   t11 = (v3596 >> (zext<64>(extract<7:0>(v3587)) & 0x3f))
   t12 = (v3610 + v3560)
   t13 = (v3603 ^ v3581)
   t14 = (v3622 * v3570)
   t15 = (v3635 ^ v3633)
   t16 = (v3637 * v3633)
   t17 = (v3648 >> 0x3c)
   t18 = (v3657 >> 0x20)
   t19 = (v3659 >> (zext<64>(extract<7:0>(v3650)) & 0x3f))
   t20 = (v3666 ^ v3644)
   t21 = (v3673 * v3633)
   t22 = (v3629 ^ v3680)
   t23 = (v3691 + v3684)
   t24 = (v3703 ^ v3701)
   t25 = (v3705 * v3701)
   t26 = (v3716 >> 0x3c)
   t27 = (v3725 >> 0x20)
   t28 = (v3727 >> (zext<64>(extract<7:0>(v3718)) & 0x3f))
   t29 = (v3734 ^ v3712)
   t30 = (v3741 * v3701)
   t31 = (v3748 ^ v3680)
   t32 = (v3761 ^ v3759)
   t33 = (v3763 * v3759)
   t34 = (v3774 >> 0x3c)
   t35 = (v3783 >> 0x20)
   t36 = (v3785 >> (zext<64>(extract<7:0>(v3776)) & 0x3f))
   t37 = (v3799 ^ v3752)
   t38 = (v3792 ^ v3770)
   t39 = (v3808 * v3759)
   t40 = (v3815 ^ v3680)
   t41 = (v3826 ^ v3819)
   t42 = (v3828 | v3801)
   t43 = concat(0x0, ((v3885 == 1) ? 0x1 : 0x0))
   t44 = (v3891 ^ v3889)
   t45 = (v3893 * v3889)
   t46 = (v3904 >> 0x3c)
   t47 = (v3913 >> 0x20)
   t48 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t49 = (v3922 ^ v3900)
   t50 = (v4074 * v3889)
   t51 = (v4081 ^ v3680)
   t52 = concat(0x0, ((v4107 == 1) ? 0x1 : 0x0))
   t53 = (v4143 ^ v4141)
   t54 = (v4145 * v4141)
   t55 = (v4156 >> 0x3c)
   t56 = (v4165 >> 0x20)
   t57 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t58 = zext<?>(v4181)
   t59 = (v4182 * v3693)
   t60 = (v4174 ^ v4152)
   t61 = (v4193 * v4141)
   t62 = (v4206 ^ v4204)
   t63 = (v4208 * v4204)
   t64 = (v4219 >> 0x3c)
   t65 = (v4228 >> 0x20)
   t66 = (v4230 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
   t67 = (v4237 ^ v4215)
   t68 = (v4244 * v4204)
   t69 = (v4251 ^ v4200)
   t70 = (v4264 ^ v4262)
   t71 = (v4268 * v4262)
   t72 = (v4279 >> 0x3c)
   t73 = (v4288 >> 0x20)
   t74 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t75 = (v4304 ^ v4255)
   t76 = (v4297 ^ v4275)
   t77 = (v4326 * v4262)
   t78 = (v4333 ^ v4200)
   t79 = (v4346 ^ v4344)
   t80 = (v4361 * v4344)
   t81 = (v4372 >> 0x3c)
   t82 = (v4381 >> 0x20)
   t83 = (v4383 >> (zext<64>(extract<7:0>(v4374)) & 0x3f))
   t84 = (v4397 ^ v4337)
   t85 = (v4390 ^ v4368)
   t86 = (v4419 * v4344)
   t87 = (v4426 ^ v4200)
   t88 = (v4437 ^ v4430)
   t89 = (v4483 - v4189)
   t90 = (v4493 + v4189)
   t91 = -(v4189)
   t92 = (v4539 | v4313)
   t93 = (v4541 | v4446)
   t94 = concat(0x0, ((v4560 == 1) ? 0x1 : 0x0))
   t95 = (v4568 ^ v4566)
   t96 = (v4570 * v4566)
   t97 = (v4581 >> 0x3c)
   t98 = (v4590 >> 0x20)
   t99 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
  t100 = zext<?>(v4621)
  t101 = (v4599 ^ v4577)
  t102 = (v4642 * v4566)
  t103 = (v4653 ^ v4200)
  t104 = (v4936 - v4535)
  t105 = (v4946 + v4704)
  t106 = (v4948 + v4938)
  t107 = (v4956 * v4629)
  t108 = (v4938 - v4964)
  t109 = (v5002 + v4994)
  t110 = (v5115 + v4994)
  t111 = (v5138 + v5130)
  t112 = (v5175 + v5167)
  t113 = (v5189 ^ v5185)
  t114 = (v5191 * v5185)
  t115 = (v5202 >> 0x3c)
  t116 = (v5211 >> 0x20)
  t117 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
  t118 = (v5229 ^ v5227)
  t119 = (v5231 * v5227)
  t120 = (v5242 >> 0x3c)
  t121 = (v5251 >> 0x20)
  t122 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
  t123 = (v5220 ^ v5198)
  t124 = (v5267 * v5185)
  t125 = (v5260 ^ v5238)
  t126 = (v5278 * v5227)
  t127 = (v5274 ^ v5285)
  t128 = (v5296 ^ v5289)
  t129 = (v5307 ^ v5305)
  t130 = (v5309 * v5305)
  t131 = (v5320 >> 0x3c)
  t132 = (v5329 >> 0x20)
  t133 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
  t134 = (v5338 ^ v5316)
  t135 = (v5345 * v5305)
  t136 = (v5352 ^ v5285)
  t137 = (v5363 ^ v5356)
  t138 = (v5365 | v5298)
  t139 = concat(extract<63:8>(v5389), ((v5394 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v5389), 0x0)
  t141 = (v5407 ^ v5405)
  t142 = (v5409 * v5405)
  t143 = (v5420 >> 0x3c)
  t144 = (v5429 >> 0x20)
  t145 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
  t146 = (v5438 ^ v5416)
  t147 = (v5445 * v5405)
  t148 = (v5452 ^ v5285)
  t149 = concat(0x0, ((v5478 == 1) ? 0x1 : 0x0))
  t150 = (v5187 ^ v5508)
  t151 = (v5510 * v5508)
  t152 = (v5521 >> 0x3c)
  t153 = (v5530 >> 0x20)
  t154 = (v5532 >> (zext<64>(extract<7:0>(v5523)) & 0x3f))
  t155 = (v5539 ^ v5517)
  t156 = (v5546 * v5508)
  t157 = (v5553 ^ v5285)
  t158 = (v5557 + v4994)
  t159 = (v5596 + v5588)
  t160 = (v4535 + v4495)
  t161 = (v5606 + v4964)
  t162 = (v5638 + v5630)
  t163 = (v5671 - v5673)
  t164 = (v5683 | v4465)
  t165 = (v5685 * v5675)
  t166 = (v5702 + v5692)
  t167 = -(v5704)
  t168 = -(v5805)
  t169 = concat(extract<63:8>(v5517), 0xbe)
  t170 = zext<?>(v5835)
  t171 = concat(extract<63:8>(v5692), 0x1)
  t172 = concat(extract<63:8>(v5836), 0xbf)
  t173 = concat(extract<63:8>(v5797), 0x1)
  t174 = (v5881 - v5883)
  t175 = (v5893 + v5883)
  t176 = (v5932 & v5930)
  t177 = (v5920 & v5930)
  t178 = (v5909 >> 0x26)
  t179 = zext<?>(v5964)
  t180 = zext<?>(v5980)
  t181 = zext<?>(v6004)
  t182 = (v6005 << 0x26)
  t183 = (v6027 - v6020)
  t184 = (v6037 + v6020)
  t185 = (v6051 | v4399)
  t186 = concat(extract<63:8>(v6041), 0x0)
  t187 = zext<?>(v6062)
  t188 = concat(extract<63:8>(v6063), 0xbe)
  t189 = (v6053 | v4306)
  t190 = concat(extract<63:8>(v5825), ((v6077 == 0) ? 0x1 : 0x0))
  t191 = concat(extract<63:8>(v5825), (((v6077 == 0) ? 0x1 : 0x0) & 0xbe))
  t192 = -(v6147)
  t193 = zext<?>(v6169)
  t194 = (v6188 * v6179)
  t195 = (v6196 + v6186)
  t196 = (v6219 * v6147)
  t197 = (v6323 - v6321)
  t198 = (v6333 + v6325)
  t199 = (v6335 * v6343)
  t200 = (v6325 - v6345)
  t201 = (v6359 + v6357)
  t202 = (v6345 + v4495)
  t203 = (v6377 + v6369)
  t204 = (v6437 - v6439)
  t205 = (v6439 + v6321)
  t206 = (v6459 + v6457)
  t207 = (v6516 * v6343)
  t208 = (v6510 - v6524)
  t209 = (v6536 + v6528)
  t210 = (v6550 + v6558)
  t211 = (v6574 + v6566)
  t212 = (v6588 + v6558)
  t213 = (v6608 + v6524)
  t214 = (v6656 + v6648)
  t215 = (v6658 + v6081)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2930)
  t301 = extract<55:48>(v2930)
  t302 = extract<47:40>(v2930)
  t303 = extract<39:32>(v2930)
  t304 = extract<31:24>(v2930)
  t305 = extract<23:16>(v2930)
  t306 = extract<15:8>(v2930)
  t307 = extract<63:56>(v3953)
  t308 = extract<55:48>(v3953)
  t309 = extract<47:40>(v3953)
  t310 = extract<39:32>(v3953)
  t311 = extract<31:24>(v3953)
  t312 = extract<23:16>(v3953)
  t313 = extract<15:8>(v3953)
  t314 = extract<63:56>(v3966)
  t315 = extract<55:48>(v3966)
  t316 = extract<47:40>(v3966)
  t317 = extract<39:32>(v3966)
  t318 = extract<31:24>(v3966)
  t319 = extract<23:16>(v3966)
  t320 = extract<15:8>(v3966)
  t321 = extract<63:56>(v3992)
  t322 = extract<55:48>(v3992)
  t323 = extract<47:40>(v3992)
  t324 = extract<39:32>(v3992)
  t325 = extract<31:24>(v3992)
  t326 = extract<23:16>(v3992)
  t327 = extract<15:8>(v3992)
  t328 = extract<63:56>(v4005)
  t329 = extract<55:48>(v4005)
  t330 = extract<47:40>(v4005)
  t331 = extract<39:32>(v4005)
  t332 = extract<31:24>(v4005)
  t333 = extract<23:16>(v4005)
  t334 = extract<15:8>(v4005)
  t335 = extract<63:56>(v4018)
  t336 = extract<55:48>(v4018)
  t337 = extract<47:40>(v4018)
  t338 = extract<39:32>(v4018)
  t339 = extract<31:24>(v4018)
  t340 = extract<23:16>(v4018)
  t341 = extract<15:8>(v4018)
  t342 = extract<63:56>(v4031)
  t343 = extract<55:48>(v4031)
  t344 = extract<47:40>(v4031)
  t345 = extract<39:32>(v4031)
  t346 = extract<31:24>(v4031)
  t347 = extract<23:16>(v4031)
  t348 = extract<15:8>(v4031)
  t349 = extract<63:56>(v4044)
  t350 = extract<55:48>(v4044)
  t351 = extract<47:40>(v4044)
  t352 = extract<39:32>(v4044)
  t353 = extract<31:24>(v4044)
  t354 = extract<23:16>(v4044)
  t355 = extract<15:8>(v4044)
  t356 = (v4085 - v4092)
  t357 = (extract<31:0>(v4139) & extract<31:0>(v3887))
  t358 = extract<63:56>(v4306)
  t359 = extract<55:48>(v4306)
  t360 = extract<47:40>(v4306)
  t361 = extract<39:32>(v4306)
  t362 = extract<31:24>(v4306)
  t363 = extract<23:16>(v4306)
  t364 = extract<15:8>(v4306)
  t365 = extract<63:56>(v4266)
  t366 = extract<55:48>(v4266)
  t367 = extract<47:40>(v4266)
  t368 = extract<39:32>(v4266)
  t369 = extract<31:24>(v4266)
  t370 = extract<23:16>(v4266)
  t371 = extract<15:8>(v4266)
  t372 = extract<63:56>(v4399)
  t373 = extract<55:48>(v4399)
  t374 = extract<47:40>(v4399)
  t375 = extract<39:32>(v4399)
  t376 = extract<31:24>(v4399)
  t377 = extract<23:16>(v4399)
  t378 = extract<15:8>(v4399)
  t379 = extract<63:56>(v4439)
  t380 = extract<55:48>(v4439)
  t381 = extract<47:40>(v4439)
  t382 = extract<39:32>(v4439)
  t383 = extract<31:24>(v4439)
  t384 = extract<23:16>(v4439)
  t385 = extract<15:8>(v4439)
  t386 = extract<63:56>(v4495)
  t387 = extract<55:48>(v4495)
  t388 = extract<47:40>(v4495)
  t389 = extract<39:32>(v4495)
  t390 = extract<31:24>(v4495)
  t391 = extract<23:16>(v4495)
  t392 = extract<15:8>(v4495)
  t393 = extract<63:56>(v4514)
  t394 = extract<55:48>(v4514)
  t395 = extract<47:40>(v4514)
  t396 = extract<39:32>(v4514)
  t397 = extract<31:24>(v4514)
  t398 = extract<23:16>(v4514)
  t399 = extract<15:8>(v4514)
  t400 = (extract<31:0>(v4564) & 0x1)
  t401 = extract<63:56>(v4622)
  t402 = extract<55:48>(v4622)
  t403 = extract<47:40>(v4622)
  t404 = extract<39:32>(v4622)
  t405 = extract<31:24>(v4621)
  t406 = extract<23:16>(v4621)
  t407 = extract<15:8>(v4621)
  t408 = extract<63:56>(v4697)
  t409 = extract<55:48>(v4697)
  t410 = extract<47:40>(v4697)
  t411 = extract<39:32>(v4697)
  t412 = extract<31:24>(v4697)
  t413 = extract<23:16>(v4697)
  t414 = extract<15:8>(v4697)
  t415 = (v5456 - v5463)
  t416 = extract<63:56>(v5652)
  t417 = extract<55:48>(v5652)
  t418 = extract<47:40>(v5652)
  t419 = extract<39:32>(v5652)
  t420 = extract<31:24>(v5652)
  t421 = extract<23:16>(v5652)
  t422 = extract<15:8>(v5652)
  t423 = extract<31:0>(v5833)
  t424 = extract<31:0>(v5948)
  t425 = (v5941 - v5934)
  t426 = (extract<31:0>(v5948) + zext<?>(v5974))
  t427 = (v5980 - (v5964 + zext<?>(v5998)))
  t428 = extract<63:56>(v6081)
  t429 = extract<55:48>(v6081)
  t430 = extract<47:40>(v6081)
  t431 = extract<39:32>(v6081)
  t432 = extract<31:24>(v6081)
  t433 = extract<23:16>(v6081)
  t434 = extract<15:8>(v6081)
  t435 = extract<63:56>(v5825)
  t436 = extract<55:48>(v5825)
  t437 = extract<47:40>(v5825)
  t438 = extract<39:32>(v5825)
  t439 = extract<31:24>(v5825)
  t440 = extract<23:16>(v5825)
  t441 = extract<15:8>(v5825)
  t442 = extract<63:56>(v5897)
  t443 = extract<55:48>(v5897)
  t444 = extract<47:40>(v5897)
  t445 = extract<39:32>(v5897)
  t446 = extract<31:24>(v5897)
  t447 = extract<23:16>(v5897)
  t448 = extract<15:8>(v5897)
  t449 = extract<63:56>(v6049)
  t450 = extract<55:48>(v6049)
  t451 = extract<47:40>(v6049)
  t452 = extract<39:32>(v6049)
  t453 = extract<31:24>(v6049)
  t454 = extract<23:16>(v6049)
  t455 = extract<15:8>(v6049)
  t456 = (((v6077 == 0) ? 0x1 : 0x0) & 0xbe)
  t457 = zext<?>(v6168)
  t458 = extract<63:56>(v6200)
  t459 = extract<55:48>(v6200)
  t460 = extract<47:40>(v6200)
  t461 = extract<39:32>(v6200)
  t462 = extract<31:24>(v6200)
  t463 = extract<23:16>(v6200)
  t464 = extract<15:8>(v6200)
  t465 = extract<63:56>(v6267)
  t466 = extract<55:48>(v6267)
  t467 = extract<47:40>(v6267)
  t468 = extract<39:32>(v6267)
  t469 = extract<31:24>(v6267)
  t470 = extract<23:16>(v6267)
  t471 = extract<15:8>(v6267)
  t472 = extract<63:56>(v6302)
  t473 = extract<55:48>(v6302)
  t474 = extract<47:40>(v6302)
  t475 = extract<39:32>(v6302)
  t476 = extract<31:24>(v6302)
  t477 = extract<23:16>(v6302)
  t478 = extract<15:8>(v6302)
  t479 = extract<63:56>(v6391)
  t480 = extract<55:48>(v6391)
  t481 = extract<47:40>(v6391)
  t482 = extract<39:32>(v6391)
  t483 = extract<31:24>(v6391)
  t484 = extract<23:16>(v6391)
  t485 = extract<15:8>(v6391)
  t486 = extract<63:56>(v6473)
  t487 = extract<55:48>(v6473)
  t488 = extract<47:40>(v6473)
  t489 = extract<39:32>(v6473)
  t490 = extract<31:24>(v6473)
  t491 = extract<23:16>(v6473)
  t492 = extract<15:8>(v6473)
  t493 = extract<7:0>(v6732)
  t494 = (0x2 * extract<7:0>(v6732))
  t495 = (0x3 * extract<7:0>(v6732))
  t496 = (0x4 * extract<7:0>(v6732))
  t497 = (0x5 * extract<7:0>(v6732))
  t498 = (0x6 * extract<7:0>(v6732))
  t499 = (0x7 * extract<7:0>(v6732))
  t500 = (0x8 * extract<7:0>(v6732))
  t501 = (0x9 * extract<7:0>(v6732))
  t502 = (0xa * extract<7:0>(v6732))
  t503 = (0xb * extract<7:0>(v6732))
  t504 = (0xc * extract<7:0>(v6732))
  t505 = (0xd * extract<7:0>(v6732))
  t506 = (0xe * extract<7:0>(v6732))
  t507 = (0xf * extract<7:0>(v6732))
  t508 = (0x10 * extract<7:0>(v6732))
  t509 = (0x11 * extract<7:0>(v6732))
  t510 = (0x12 * extract<7:0>(v6732))
  t511 = (0x13 * extract<7:0>(v6732))
  t512 = (0x14 * extract<7:0>(v6732))
  t513 = (0x15 * extract<7:0>(v6732))
  t514 = (0x16 * extract<7:0>(v6732))
  t515 = (0x17 * extract<7:0>(v6732))
  t516 = (0x18 * extract<7:0>(v6732))
  t517 = (0x19 * extract<7:0>(v6732))
  t518 = (0x1a * extract<7:0>(v6732))
  t519 = (0x1b * extract<7:0>(v6732))
  t520 = (0x1c * extract<7:0>(v6732))
  t521 = (0x1d * extract<7:0>(v6732))
  t522 = (0x1e * extract<7:0>(v6732))
  t523 = (0x1f * extract<7:0>(v6732))
  t524 = (0x20 * extract<7:0>(v6732))
  t525 = (0x21 * extract<7:0>(v6732))
  t526 = (0x22 * extract<7:0>(v6732))
  t527 = (0x23 * extract<7:0>(v6732))
  t528 = (0x24 * extract<7:0>(v6732))
  t529 = (0x25 * extract<7:0>(v6732))
  t530 = (0x26 * extract<7:0>(v6732))
  t531 = (0x27 * extract<7:0>(v6732))
  t532 = (0x28 * extract<7:0>(v6732))
  t533 = (0x29 * extract<7:0>(v6732))
  t534 = (0x2a * extract<7:0>(v6732))
  t535 = (0x2b * extract<7:0>(v6732))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141347784: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f07423: mov rbp, rsp
    rbp = v2770;

    // 0x140f0742d: mov r13, r12
    r13 = v2673;

    // 0x140f07430: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x140f07438: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140f0744d: add rcx, rbx
    rcx = t1;

    // 0x140f07454: mov rax, rdx
    rax = v2815;

    // 0x140f07457: sub rax, rcx
    rax = t2;

    // 0x140f07464: add r11, rax
    r11 = t3;

    // 0x140f07491: mov r10, rdi
    r10 = v2884;

    // 0x140f07498: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140f074b9: imul r11, rax
    r11 = v2829;

    // 0x140f074bd: add r11, rcx
    r11 = t4;

    // 0x140f074d1: mov rcx, rdx
    rcx = v2815;

    // 0x140f074d4: mov rsi, rdx
    rsi = v2815;

    // 0x140f074da: mov rdx, rcx
    rdx = v2962;

    // 0x140f074ed: imul rdi, rax
    rdi = v2982;

    // 0x140f07518: imul rdx, rax
    rdx = v3040;

    // 0x140f07545: mov rdi, rcx
    rdi = v3099;

    // 0x140f07559: mov rcx, qword ptr [r13 + 0xa8]
    rcx = v2315;

    // 0x140f07583: imul rdx, rdi
    rdx = v3143;

    // 0x140f0759b: add r11, rdx
    r11 = v3168;

    // 0x140f0759e: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x140f075b2: mov rcx, rax
    rcx = v3202;

    // 0x140f075b5: mov rsi, rax
    rsi = v3202;

    // 0x140f075ca: mov rax, rcx
    rax = v3228;

    // 0x140f075d0: mov rdi, rax
    rdi = v3239;

    // 0x140f075d3: mov r9, rdx
    r9 = v3240;

    // 0x140f075e0: mov rax, r8
    rax = v3206;

    // 0x140f07604: add rax, rdi
    rax = v3244;

    // 0x140f07616: add rdi, rdi
    rdi = v3326;

    // 0x140f07623: add rcx, rax
    rcx = v3341;

    // 0x140f07626: mov r8, rcx
    r8 = v3343;

    // 0x140f07629: sub rcx, rdi
    rcx = v3343;

    // 0x140f07632: mov r9, rax
    r9 = v3308;

    // 0x140f07646: mov rdi, rax
    rdi = v3308;

    // 0x140f076b0: sub rbx, rcx
    rbx = t5;

    // 0x140f076b3: add rbx, rax
    rbx = t6;

    // 0x140f076b6: mov r10, qword ptr [r13 + 0x50]
    r10 = v2054;

    // 0x140f076c4: mov rdi, r10
    rdi = v3568;

    // 0x140f076c7: xor rdi, rax
    rdi = t7;

    // 0x140f076ca: imul rdi, rax
    rdi = t8;

    // 0x140f076ce: mov rcx, rdi
    rcx = v3581;

    // 0x140f076d1: shr rcx, 0x3c
    rcx = t9;

    // 0x140f076d5: mov r8, rdi
    r8 = v3581;

    // 0x140f076d8: shr r8, 0x20
    r8 = t10;

    // 0x140f076dc: shr r8, cl
    r8 = t11;

    // 0x140f076e9: add rcx, rbx
    rcx = t12;

    // 0x140f076ec: mov rsi, rcx
    rsi = v3612;

    // 0x140f076ef: xor r8, rdi
    r8 = t13;

    // 0x140f076f2: imul r8, rax
    r8 = t14;

    // 0x140f07700: mov r9, r10
    r9 = v3568;

    // 0x140f07703: xor r9, rax
    r9 = t15;

    // 0x140f07706: imul r9, rax
    r9 = t16;

    // 0x140f0770a: mov rcx, r9
    rcx = v3644;

    // 0x140f0770d: shr rcx, 0x3c
    rcx = t17;

    // 0x140f07711: mov rdi, r9
    rdi = v3644;

    // 0x140f07714: shr rdi, 0x20
    rdi = t18;

    // 0x140f07718: shr rdi, cl
    rdi = t19;

    // 0x140f0771b: xor rdi, r9
    rdi = t20;

    // 0x140f0771e: imul rdi, rax
    rdi = t21;

    // 0x140f07722: xor r8, rdi
    r8 = t22;

    // 0x140f0772f: add rax, r8
    rax = t23;

    // 0x140f0773c: mov rbx, r10
    rbx = v3568;

    // 0x140f0773f: xor rbx, r9
    rbx = t24;

    // 0x140f07742: imul rbx, r9
    rbx = t25;

    // 0x140f07746: mov rcx, rbx
    rcx = v3712;

    // 0x140f07749: shr rcx, 0x3c
    rcx = t26;

    // 0x140f0774d: mov r8, rbx
    r8 = v3712;

    // 0x140f07750: shr r8, 0x20
    r8 = t27;

    // 0x140f07754: shr r8, cl
    r8 = t28;

    // 0x140f07757: xor r8, rbx
    r8 = t29;

    // 0x140f0775a: imul r8, r9
    r8 = t30;

    // 0x140f0775e: xor r8, rdi
    r8 = t31;

    // 0x140f0776b: mov rbx, r10
    rbx = v3568;

    // 0x140f0776e: xor rbx, r9
    rbx = t32;

    // 0x140f07771: imul rbx, r9
    rbx = t33;

    // 0x140f07775: mov rcx, rbx
    rcx = v3770;

    // 0x140f07778: shr rcx, 0x3c
    rcx = t34;

    // 0x140f0777c: mov r14, rbx
    r14 = v3770;

    // 0x140f0777f: shr r14, 0x20
    r14 = t35;

    // 0x140f07783: shr r14, cl
    r14 = t36;

    // 0x140f07790: xor rcx, r8
    rcx = t37;

    // 0x140f07793: xor r14, rbx
    r14 = t38;

    // 0x140f07796: imul r14, r9
    r14 = t39;

    // 0x140f0779a: xor r14, rdi
    r14 = t40;

    // 0x140f077a7: xor r8, r14
    r8 = t41;

    // 0x140f077af: add rdx, qword ptr [rbp - 0x68]
    rdx = v3477;

    // 0x140f077c2: or r8, rcx
    r8 = t42;

    // 0x140f077c5: sete bl
    rbx = t43;

    // 0x140f077d2: mov r9, r10
    r9 = v3568;

    // 0x140f077d5: xor r9, r8
    r9 = t44;

    // 0x140f077d8: imul r9, r8
    r9 = t45;

    // 0x140f077dc: mov rcx, r9
    rcx = v3900;

    // 0x140f077df: shr rcx, 0x3c
    rcx = t46;

    // 0x140f077e3: mov r14, r9
    r14 = v3900;

    // 0x140f077e6: shr r14, 0x20
    r14 = t47;

    // 0x140f077ea: shr r14, cl
    r14 = t48;

    // 0x140f077ed: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x140f077fc: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x140f07807: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x140f0781a: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x140f07828: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x140f07836: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x140f07844: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x140f07852: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x140f0786a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3202;

    // 0x140f0786e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2930;

    // 0x140f07876: xor r14, r9
    r14 = t49;

    // 0x140f07879: imul r14, r8
    r14 = t50;

    // 0x140f0787d: xor r14, rdi
    r14 = t51;

    // 0x140f07899: mov rcx, qword ptr [rcx + r12]
    rcx = v4059;

    // 0x140f078ae: mov rcx, qword ptr [rcx + r15]
    rcx = v4059;

    // 0x140f078b9: sete dl
    rdx = t52;

    // 0x140f078c6: mov r8, r10
    r8 = v3568;

    // 0x140f078c9: xor r8, rsi
    r8 = t53;

    // 0x140f078cc: imul r8, rsi
    r8 = t54;

    // 0x140f078d0: mov rcx, r8
    rcx = v4152;

    // 0x140f078d3: shr rcx, 0x3c
    rcx = t55;

    // 0x140f078d7: mov rdi, r8
    rdi = v4152;

    // 0x140f078da: shr rdi, 0x20
    rdi = t56;

    // 0x140f078de: shr rdi, cl
    rdi = t57;

    // 0x140f078e1: and edx, ebx
    rdx = t58;

    // 0x140f078e3: imul rdx, rax
    rdx = t59;

    // 0x140f078e7: xor rdi, r8
    rdi = t60;

    // 0x140f078ea: imul rdi, rsi
    rdi = t61;

    // 0x140f078f8: mov r8, r10
    r8 = v3568;

    // 0x140f078fb: xor r8, rax
    r8 = t62;

    // 0x140f078fe: imul r8, rax
    r8 = t63;

    // 0x140f07902: mov rcx, r8
    rcx = v4215;

    // 0x140f07905: shr rcx, 0x3c
    rcx = t64;

    // 0x140f07909: mov rsi, r8
    rsi = v4215;

    // 0x140f0790c: shr rsi, 0x20
    rsi = t65;

    // 0x140f07910: shr rsi, cl
    rsi = t66;

    // 0x140f07913: xor rsi, r8
    rsi = t67;

    // 0x140f07916: imul rsi, rax
    rsi = t68;

    // 0x140f0791a: xor rsi, rdi
    rsi = t69;

    // 0x140f07927: mov r9, r10
    r9 = v3568;

    // 0x140f0792a: mov rbx, r10
    rbx = v3568;

    // 0x140f0792d: xor r9, r8
    r9 = t70;

    // 0x140f07930: imul r9, r8
    r9 = t71;

    // 0x140f07934: mov rcx, r9
    rcx = v4275;

    // 0x140f07937: shr rcx, 0x3c
    rcx = t72;

    // 0x140f0793b: mov rax, r9
    rax = v4275;

    // 0x140f0793e: shr rax, 0x20
    rax = t73;

    // 0x140f07942: shr rax, cl
    rax = t74;

    // 0x140f0794f: xor rcx, rsi
    rcx = t75;

    // 0x140f07952: mov r10, rcx
    r10 = v4306;

    // 0x140f0795c: xor rax, r9
    rax = t76;

    // 0x140f0795f: imul rax, r8
    rax = t77;

    // 0x140f07963: xor rax, rdi
    rax = t78;

    // 0x140f07970: mov r8, rbx
    r8 = v4266;

    // 0x140f07973: mov r12, rbx
    r12 = v4266;

    // 0x140f0797d: xor r8, rsi
    r8 = t79;

    // 0x140f07980: imul r8, rsi
    r8 = t80;

    // 0x140f07984: mov rcx, r8
    rcx = v4368;

    // 0x140f07987: shr rcx, 0x3c
    rcx = t81;

    // 0x140f0798b: mov r9, r8
    r9 = v4368;

    // 0x140f0798e: shr r9, 0x20
    r9 = t82;

    // 0x140f07992: shr r9, cl
    r9 = t83;

    // 0x140f0799f: xor rcx, rax
    rcx = t84;

    // 0x140f079a2: mov r15, rcx
    r15 = v4399;

    // 0x140f079ac: xor r9, r8
    r9 = t85;

    // 0x140f079af: imul r9, rsi
    r9 = t86;

    // 0x140f079b3: xor r9, rdi
    r9 = t87;

    // 0x140f079c0: xor rax, r9
    rax = t88;

    // 0x140f079c3: mov rsi, rax
    rsi = v4439;

    // 0x140f079cd: mov r13, qword ptr [rbp - 0x48]
    r13 = v2796;

    // 0x140f079d4: mov r9, qword ptr [rbp - 0x28]
    r9 = v3099;

    // 0x140f079e9: sub r14, rdx
    r14 = t89;

    // 0x140f079ec: mov rax, qword ptr [rbp - 0x70]
    rax = v3929;

    // 0x140f079f0: add rax, rdx
    rax = t90;

    // 0x140f079f7: neg rdx
    rdx = t91;

    // 0x140f079fa: mov rbx, rdx
    rbx = v4514;

    // 0x140f07a04: imul r14, rcx
    r14 = v4485;

    // 0x140f07a08: mov rax, r15
    rax = v4406;

    // 0x140f07a0b: or rax, r10
    rax = t92;

    // 0x140f07a10: or rax, rsi
    rax = t93;

    // 0x140f07a13: sete cl
    rcx = t94;

    // 0x140f07a16: mov rdx, rcx
    rdx = v4562;

    // 0x140f07a23: mov rsi, r12
    rsi = v4348;

    // 0x140f07a26: xor rsi, rax
    rsi = t95;

    // 0x140f07a29: imul rsi, rax
    rsi = t96;

    // 0x140f07a2d: mov rcx, rsi
    rcx = v4577;

    // 0x140f07a30: shr rcx, 0x3c
    rcx = t97;

    // 0x140f07a34: mov r8, rsi
    r8 = v4577;

    // 0x140f07a37: shr r8, 0x20
    r8 = t98;

    // 0x140f07a3b: shr r8, cl
    r8 = t99;

    // 0x140f07a3e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3277;

    // 0x140f07a42: mov r10, qword ptr [rbp - 0x38]
    r10 = v3839;

    // 0x140f07a4a: and edx, r9d
    rdx = t100;

    // 0x140f07a4d: mov r15, rdx
    r15 = v4622;

    // 0x140f07a54: xor r8, rsi
    r8 = t101;

    // 0x140f07a57: imul r8, rax
    r8 = t102;

    // 0x140f07a5b: mov r9, r8
    r9 = v4649;

    // 0x140f07a68: mov r8, qword ptr [rbp - 0x58]
    r8 = v3979;

    // 0x140f07a6c: mov rdx, r8
    rdx = v4657;

    // 0x140f07a76: mov rcx, rdx
    rcx = v4668;

    // 0x140f07a7d: mov rsi, rdx
    rsi = v4668;

    // 0x140f07a87: xor r9, rdi
    r9 = t103;

    // 0x140f07a8a: mov r12, r9
    r12 = v4697;

    // 0x140f07aa2: mov rdi, r8
    rdi = v4657;

    // 0x140f07aac: mov rcx, rdi
    rcx = v4739;

    // 0x140f07ab3: mov rax, rdi
    rax = v4739;

    // 0x140f07ade: mov r9, r8
    r9 = v4657;

    // 0x140f07ae8: mov rcx, r9
    rcx = v4806;

    // 0x140f07aef: mov rsi, r9
    rsi = v4806;

    // 0x140f07b0d: mov r9, r8
    r9 = v4657;

    // 0x140f07b17: mov rcx, r9
    rcx = v4864;

    // 0x140f07b1e: mov r10, r9
    r10 = v4864;

    // 0x140f07b4f: mov r11, rbx
    r11 = v4522;

    // 0x140f07b52: sub r11, r14
    r11 = t104;

    // 0x140f07b5f: add r10, r12
    r10 = t105;

    // 0x140f07b62: add r10, r11
    r10 = t106;

    // 0x140f07b65: imul r10, r15
    r10 = t107;

    // 0x140f07b69: mov rsi, r13
    rsi = v4459;

    // 0x140f07b74: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2884;

    // 0x140f07b7d: sub r11, r10
    r11 = t108;

    // 0x140f07b8a: add r15, r11
    r15 = t109;

    // 0x140f07ba9: mov r9, rcx
    r9 = v5044;

    // 0x140f07bba: mov rsi, r8
    rsi = v4657;

    // 0x140f07bc4: mov rcx, rsi
    rcx = v5075;

    // 0x140f07bcb: mov rdi, rsi
    rdi = v5075;

    // 0x140f07bdf: add rdi, r11
    rdi = t110;

    // 0x140f07be2: sub rdi, r15
    rdi = v5122;

    // 0x140f07bef: add r8, rdi
    r8 = t111;

    // 0x140f07c01: mov rax, r11
    rax = v4994;

    // 0x140f07c04: sub rax, rcx
    rax = v5165;

    // 0x140f07c11: add r9, rax
    r9 = t112;

    // 0x140f07c1e: mov r12, qword ptr [rbp - 0x98]
    r12 = v4031;

    // 0x140f07c25: mov rdx, r12
    rdx = v5187;

    // 0x140f07c28: xor rdx, r13
    rdx = t113;

    // 0x140f07c2b: imul rdx, r13
    rdx = t114;

    // 0x140f07c2f: mov rcx, rdx
    rcx = v5198;

    // 0x140f07c32: shr rcx, 0x3c
    rcx = t115;

    // 0x140f07c36: mov rbx, rdx
    rbx = v5198;

    // 0x140f07c39: shr rbx, 0x20
    rbx = t116;

    // 0x140f07c3d: shr rbx, cl
    rbx = t117;

    // 0x140f07c4a: mov rax, r12
    rax = v5187;

    // 0x140f07c4d: xor rax, rdi
    rax = t118;

    // 0x140f07c50: imul rax, rdi
    rax = t119;

    // 0x140f07c54: mov rcx, rax
    rcx = v5238;

    // 0x140f07c57: shr rcx, 0x3c
    rcx = t120;

    // 0x140f07c5b: mov rsi, rax
    rsi = v5238;

    // 0x140f07c5e: shr rsi, 0x20
    rsi = t121;

    // 0x140f07c62: shr rsi, cl
    rsi = t122;

    // 0x140f07c65: xor rbx, rdx
    rbx = t123;

    // 0x140f07c68: imul rbx, r13
    rbx = t124;

    // 0x140f07c6c: xor rsi, rax
    rsi = t125;

    // 0x140f07c6f: imul rsi, rdi
    rsi = t126;

    // 0x140f07c73: xor rbx, rsi
    rbx = t127;

    // 0x140f07c80: xor rdx, rbx
    rdx = t128;

    // 0x140f07c8d: mov rdi, r12
    rdi = v5187;

    // 0x140f07c90: xor rdi, rax
    rdi = t129;

    // 0x140f07c93: imul rdi, rax
    rdi = t130;

    // 0x140f07c97: mov rcx, rdi
    rcx = v5316;

    // 0x140f07c9a: shr rcx, 0x3c
    rcx = t131;

    // 0x140f07c9e: mov rbx, rdi
    rbx = v5316;

    // 0x140f07ca1: shr rbx, 0x20
    rbx = t132;

    // 0x140f07ca5: shr rbx, cl
    rbx = t133;

    // 0x140f07ca8: xor rbx, rdi
    rbx = t134;

    // 0x140f07cab: imul rbx, rax
    rbx = t135;

    // 0x140f07caf: xor rbx, rsi
    rbx = t136;

    // 0x140f07cbc: xor rax, rbx
    rax = t137;

    // 0x140f07cbf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2796;

    // 0x140f07cc3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2854;

    // 0x140f07cd2: or rax, rdx
    rax = t138;

    // 0x140f07cd5: sete al
    rax = t139;

    // 0x140f07cd8: and al, dil
    rax = t140;

    // 0x140f07ce5: mov rbx, r12
    rbx = v5187;

    // 0x140f07ce8: xor rbx, rdx
    rbx = t141;

    // 0x140f07ceb: imul rbx, rdx
    rbx = t142;

    // 0x140f07cef: mov rcx, rbx
    rcx = v5416;

    // 0x140f07cf2: shr rcx, 0x3c
    rcx = t143;

    // 0x140f07cf6: mov rdi, rbx
    rdi = v5416;

    // 0x140f07cf9: shr rdi, 0x20
    rdi = t144;

    // 0x140f07cfd: shr rdi, cl
    rdi = t145;

    // 0x140f07d00: xor rdi, rbx
    rdi = t146;

    // 0x140f07d03: imul rdi, rdx
    rdi = t147;

    // 0x140f07d07: xor rdi, rsi
    rdi = t148;

    // 0x140f07d1d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3858;

    // 0x140f07d28: sete bl
    rbx = t149;

    // 0x140f07d3a: xor r12, rax
    r12 = t150;

    // 0x140f07d3d: imul r12, rax
    r12 = t151;

    // 0x140f07d41: mov rcx, r12
    rcx = v5517;

    // 0x140f07d44: shr rcx, 0x3c
    rcx = t152;

    // 0x140f07d48: mov rdx, r12
    rdx = v5517;

    // 0x140f07d4b: shr rdx, 0x20
    rdx = t153;

    // 0x140f07d4f: shr rdx, cl
    rdx = t154;

    // 0x140f07d52: xor rdx, r12
    rdx = t155;

    // 0x140f07d55: imul rdx, rax
    rdx = t156;

    // 0x140f07d59: xor rdx, rsi
    rdx = t157;

    // 0x140f07d5c: add rdx, r11
    rdx = t158;

    // 0x140f07d5f: sub rdx, r15
    rdx = v5564;

    // 0x140f07d62: sub rdx, r8
    rdx = v5572;

    // 0x140f07d65: sub rdx, r9
    rdx = v5580;

    // 0x140f07d72: add rax, rdx
    rax = t159;

    // 0x140f07d75: add r14, qword ptr [rbp - 0x60]
    r14 = t160;

    // 0x140f07d79: add r14, r10
    r14 = t161;

    // 0x140f07d7c: add r14, qword ptr [rbp - 0x88]
    r14 = v5614;

    // 0x140f07d83: add r14, r9
    r14 = v5622;

    // 0x140f07d90: add rcx, r14
    rcx = t162;

    // 0x140f07d97: add rcx, rax
    rcx = v5640;

    // 0x140f07d9e: mov rax, qword ptr [rbp - 0xa0]
    rax = v4266;

    // 0x140f07da5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3953;

    // 0x140f07dac: sub rax, rcx
    rax = t163;

    // 0x140f07daf: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4622;

    // 0x140f07db3: or rsi, qword ptr [rbp - 0x30]
    rsi = t164;

    // 0x140f07db7: imul rsi, rax
    rsi = t165;

    // 0x140f07dca: mov rax, rcx
    rax = v5673;

    // 0x140f07dcd: add rax, rsi
    rax = t166;

    // 0x140f07dd0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2796;

    // 0x140f07dda: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4111;

    // 0x140f07de1: mov rdx, r8
    rdx = v5729;

    // 0x140f07de7: mov r10, qword ptr [rbp - 0x10]
    r10 = v5044;

    // 0x140f07deb: or r10, qword ptr [rbp - 0x28]
    r10 = v5012;

    // 0x140f07def: sub rdx, rax
    rdx = t167;

    // 0x140f07df6: sub rdi, rax
    rdi = t167;

    // 0x140f07df9: add rax, rdx
    rax = v5704;

    // 0x140f07dfc: sub rdi, rdx
    rdi = v5761;

    // 0x140f07dff: add rdx, rsi
    rdx = v5692;

    // 0x140f07e06: add rax, rdi
    rax = v5769;

    // 0x140f07e09: add rdx, rdi
    rdx = v5785;

    // 0x140f07e0c: neg rdx
    rdx = t168;

    // 0x140f07e13: add rdx, rax
    rdx = v5797;

    // 0x140f07e16: mov r12b, byte ptr [rbp - 2]
    r12 = t169;

    // 0x140f07e1a: mov ecx, r12d
    rcx = t170;

    // 0x140f07e1d: mov sil, byte ptr [rbp - 3]
    rsi = t171;

    // 0x140f07e21: or cl, sil
    rcx = t172;

    // 0x140f07e24: mov al, byte ptr [rbp - 1]
    rax = t173;

    // 0x140f07e27: or al, sil
    rax = t173;

    // 0x140f07e2a: and al, cl
    rax = t173;

    // 0x140f07e2c: mov rsi, rbx
    rsi = v5501;

    // 0x140f07e2f: or rsi, r13
    rsi = v5383;

    // 0x140f07e35: or rcx, rsi
    rcx = v5872;

    // 0x140f07e38: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3966;

    // 0x140f07e3f: mov rax, qword ptr [rbp - 0x58]
    rax = v3979;

    // 0x140f07e43: sub r14, rax
    r14 = t174;

    // 0x140f07e46: imul r14, rcx
    r14 = v5885;

    // 0x140f07e4a: add r14, rax
    r14 = t175;

    // 0x140f07e4d: mov rax, r8
    rax = v5729;

    // 0x140f07e50: mov rsi, r8
    rsi = v5729;

    // 0x140f07e53: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4005;

    // 0x140f07e5a: or rsi, r15
    rsi = v5909;

    // 0x140f07e5d: lea rdi, [r8 + r15]
    rdi = v5909;

    // 0x140f07e61: mov r8, rdi
    r8 = v5918;

    // 0x140f07e71: mov r9, r15
    r9 = v5909;

    // 0x140f07e74: and r9, rsi
    r9 = t176;

    // 0x140f07e77: and r8, rsi
    r8 = t177;

    // 0x140f07e7a: shr r15, 0x26
    r15 = t178;

    // 0x140f07e85: or r11d, r15d
    r11 = t179;

    // 0x140f07e8b: adc eax, r15d
    rax = t180;

    // 0x140f07e94: sbb eax, r11d
    rax = t181;

    // 0x140f07e97: shl rax, 0x26
    rax = t182;

    // 0x140f07e9b: or rax, rdi
    rax = v6013;

    // 0x140f07e9e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3992;

    // 0x140f07ea5: sub rsi, rax
    rsi = t183;

    // 0x140f07ea8: imul rsi, rcx
    rsi = v6029;

    // 0x140f07eac: add rsi, rax
    rsi = t184;

    // 0x140f07eaf: mov rdi, rsi
    rdi = v6041;

    // 0x140f07eb2: mov rax, qword ptr [rbp - 0xb0]
    rax = v4439;

    // 0x140f07eb9: or rax, qword ptr [rbp - 0xb8]
    rax = t185;

    // 0x140f07ec0: mov sil, byte ptr [rbp - 4]
    rsi = t186;

    // 0x140f07ec4: mov r8d, r12d
    r8 = t187;

    // 0x140f07ec7: or r8b, sil
    r8 = t188;

    // 0x140f07eca: or rax, qword ptr [rbp - 0xc0]
    rax = t189;

    // 0x140f07ed1: mov r12, qword ptr [rbp - 0x90]
    r12 = v2792;

    // 0x140f07ed8: mov r11, qword ptr [rbp - 0x18]
    r11 = v5652;

    // 0x140f07ef2: setne dl
    rdx = t190;

    // 0x140f07ef5: or dl, sil
    rdx = t190;

    // 0x140f07ef8: and dl, r8b
    rdx = t191;

    // 0x140f07efb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3202;

    // 0x140f07eff: mov rsi, rdi
    rsi = v6143;

    // 0x140f07f02: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4018;

    // 0x140f07f09: sub rdi, r8
    rdi = t192;

    // 0x140f07f10: or r10, r13
    r10 = v5383;

    // 0x140f07f13: movzx edx, dl
    rdx = t193;

    // 0x140f07f16: or rdx, rbx
    rdx = v6170;

    // 0x140f07f19: or rdx, r10
    rdx = v6172;

    // 0x140f07f1c: mov rax, qword ptr [rbp - 0x68]
    rax = v3477;

    // 0x140f07f23: imul rsi, rdx
    rsi = t194;

    // 0x140f07f27: add rsi, rax
    rsi = t195;

    // 0x140f07f3c: mov rdx, r8
    rdx = v6147;

    // 0x140f07f3f: imul rax, r8
    rax = t196;

    // 0x140f07f43: sub rax, rdi
    rax = v6223;

    // 0x140f07f4a: add rax, rdi
    rax = v6157;

    // 0x140f07f4d: add rdx, rax
    rdx = v6221;

    // 0x140f07f57: add rax, rdx
    rax = v6247;

    // 0x140f07f62: mov rax, qword ptr [rbp - 0x100]
    rax = v4044;

    // 0x140f07f69: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4126;

    // 0x140f07f70: sub rax, rdx
    rax = v6286;

    // 0x140f07f73: imul rax, rcx
    rax = v6290;

    // 0x140f07f77: add rax, rdx
    rax = v6298;

    // 0x140f07f82: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3929;

    // 0x140f07f86: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4514;

    // 0x140f07f8d: sub rcx, rsi
    rcx = t197;

    // 0x140f07f9a: add rax, rcx
    rax = t198;

    // 0x140f07f9d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4622;

    // 0x140f07fa1: imul rax, rdi
    rax = t199;

    // 0x140f07fa5: sub rcx, rax
    rcx = t200;

    // 0x140f07fa8: mov rdx, rcx
    rdx = v6349;

    // 0x140f07fb5: add rcx, rdx
    rcx = t201;

    // 0x140f07fb8: add rax, qword ptr [rbp - 0x60]
    rax = t202;

    // 0x140f07fc6: add rdx, rax
    rdx = t203;

    // 0x140f07fcd: add rdx, rcx
    rdx = v6379;

    // 0x140f07ff0: add rcx, rax
    rcx = v6416;

    // 0x140f08005: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4697;

    // 0x140f08009: sub rax, rcx
    rax = t204;

    // 0x140f0800c: add rcx, rsi
    rcx = t205;

    // 0x140f0800f: mov rdx, rcx
    rdx = v6449;

    // 0x140f0801c: add rcx, rdx
    rcx = t206;

    // 0x140f08023: add rcx, rax
    rcx = v6461;

    // 0x140f08038: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4465;

    // 0x140f0803c: imul rax, rcx
    rax = v6492;

    // 0x140f08051: imul r9, rcx
    r9 = v6502;

    // 0x140f08062: imul rcx, rdi
    rcx = t207;

    // 0x140f08066: sub r9, rcx
    r9 = t208;

    // 0x140f08073: add rdx, r9
    rdx = t209;

    // 0x140f0807b: sub r9, rdx
    r9 = v6528;

    // 0x140f08088: lea rdi, [r9 + rsi]
    rdi = t210;

    // 0x140f08091: sub r9, rdi
    r9 = v6550;

    // 0x140f0809e: add r8, r9
    r8 = t211;

    // 0x140f080a5: sub r9, r8
    r9 = v6566;

    // 0x140f080a8: add r9, rsi
    r9 = t212;

    // 0x140f080b3: add rax, rcx
    rax = t213;

    // 0x140f080b6: add rax, rdx
    rax = v6616;

    // 0x140f080b9: add rax, rdi
    rax = v6624;

    // 0x140f080bc: add rax, r8
    rax = v6632;

    // 0x140f080bf: add rax, r9
    rax = v6640;

    // 0x140f080cc: add rcx, rax
    rcx = t214;

    // 0x140f080cf: add rcx, r11
    rcx = t215;

    // 0x140f080d9: pop rbp
    rbp = v2057;

    // 0x1403d3ccc: mov rsp, r12
    rsp = v6079;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5825;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5897;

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
    r9 = v6049;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6200;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6267;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6302;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d3cdc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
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
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x140424780: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141347795: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413477a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f07422: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f07473: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7f470ecac77cc23e;

    // 0x140f0747a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x140f0748a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe91ea6c972a05900;

    // 0x140f07494: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2884;

    // 0x140f074aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe91ea6c972a058ff;

    // 0x140f074b0: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140f074c0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t300;
    *(uint8_t*)0x7fff001fee06 = t301;
    *(uint8_t*)0x7fff001fee05 = t302;
    *(uint8_t*)0x7fff001fee04 = t303;
    *(uint8_t*)0x7fff001fee03 = t304;
    *(uint8_t*)0x7fff001fee02 = t305;
    *(uint8_t*)0x7fff001fee01 = t306;
    *(uint64_t*)0x7fff001fee00 = v2930;

    // 0x140f074f4: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2899;

    // 0x140f0752c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3bccbecf9f931bb;

    // 0x140f0752f: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140f0753f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3bccbecf9f931bc;

    // 0x140f07548: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3099;

    // 0x140f075b8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3202;

    // 0x140f075f8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3277;

    // 0x140f07658: cmp r8, rdi
    *(bytes<0>*)<sym> = v3402;

    // 0x140f07662: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f07676: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x66;
    *(uint8_t*)0x7fff001fedce = 0x5b;
    *(uint8_t*)0x7fff001fedcd = 0xb5;
    *(uint8_t*)0x7fff001fedcc = 0x52;
    *(uint8_t*)0x7fff001fedcb = 0x53;
    *(uint8_t*)0x7fff001fedca = 0xf1;
    *(uint8_t*)0x7fff001fedc9 = 0x5a;
    *(uint64_t*)0x7fff001fedc8 = v3477;

    // 0x140f07684: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x74;
    *(uint8_t*)0x7fff001fedee = 0xab;
    *(uint8_t*)0x7fff001feded = 0x7b;
    *(uint8_t*)0x7fff001fedec = 0x3;
    *(uint8_t*)0x7fff001fedeb = 0x46;
    *(uint8_t*)0x7fff001fedea = 0x11;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v2796;

    // 0x140f077b3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3839;

    // 0x140f077bc: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3858;

    // 0x140f077f1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x3d;
    *(uint8_t*)0x7fff001fedc6 = 0xd7;
    *(uint8_t*)0x7fff001fedc5 = 0x10;
    *(uint8_t*)0x7fff001fedc4 = 0x7f;
    *(uint8_t*)0x7fff001fedc3 = 0x6d;
    *(uint8_t*)0x7fff001fedc2 = 0xc;
    *(uint8_t*)0x7fff001fedc1 = 0x3c;
    *(uint64_t*)0x7fff001fedc0 = v3929;

    // 0x140f077f5: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140f07800: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t307;
    *(uint8_t*)0x7fff001fed6e = t308;
    *(uint8_t*)0x7fff001fed6d = t309;
    *(uint8_t*)0x7fff001fed6c = t310;
    *(uint8_t*)0x7fff001fed6b = t311;
    *(uint8_t*)0x7fff001fed6a = t312;
    *(uint8_t*)0x7fff001fed69 = t313;
    *(uint64_t*)0x7fff001fed68 = v3953;

    // 0x140f0780b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t314;
    *(uint8_t*)0x7fff001fed5e = t315;
    *(uint8_t*)0x7fff001fed5d = t316;
    *(uint8_t*)0x7fff001fed5c = t317;
    *(uint8_t*)0x7fff001fed5b = t318;
    *(uint8_t*)0x7fff001fed5a = t319;
    *(uint8_t*)0x7fff001fed59 = t320;
    *(uint64_t*)0x7fff001fed58 = v3966;

    // 0x140f07816: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3979;

    // 0x140f07821: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t321;
    *(uint8_t*)0x7fff001fed4e = t322;
    *(uint8_t*)0x7fff001fed4d = t323;
    *(uint8_t*)0x7fff001fed4c = t324;
    *(uint8_t*)0x7fff001fed4b = t325;
    *(uint8_t*)0x7fff001fed4a = t326;
    *(uint8_t*)0x7fff001fed49 = t327;
    *(uint64_t*)0x7fff001fed48 = v3992;

    // 0x140f0782f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t328;
    *(uint8_t*)0x7fff001fed56 = t329;
    *(uint8_t*)0x7fff001fed55 = t330;
    *(uint8_t*)0x7fff001fed54 = t331;
    *(uint8_t*)0x7fff001fed53 = t332;
    *(uint8_t*)0x7fff001fed52 = t333;
    *(uint8_t*)0x7fff001fed51 = t334;
    *(uint64_t*)0x7fff001fed50 = v4005;

    // 0x140f0783d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t335;
    *(uint8_t*)0x7fff001fed46 = t336;
    *(uint8_t*)0x7fff001fed45 = t337;
    *(uint8_t*)0x7fff001fed44 = t338;
    *(uint8_t*)0x7fff001fed43 = t339;
    *(uint8_t*)0x7fff001fed42 = t340;
    *(uint8_t*)0x7fff001fed41 = t341;
    *(uint64_t*)0x7fff001fed40 = v4018;

    // 0x140f0784b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t342;
    *(uint8_t*)0x7fff001fed9e = t343;
    *(uint8_t*)0x7fff001fed9d = t344;
    *(uint8_t*)0x7fff001fed9c = t345;
    *(uint8_t*)0x7fff001fed9b = t346;
    *(uint8_t*)0x7fff001fed9a = t347;
    *(uint8_t*)0x7fff001fed99 = t348;
    *(uint64_t*)0x7fff001fed98 = v4031;

    // 0x140f07859: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t349;
    *(uint8_t*)0x7fff001fed36 = t350;
    *(uint8_t*)0x7fff001fed35 = t351;
    *(uint8_t*)0x7fff001fed34 = t352;
    *(uint8_t*)0x7fff001fed33 = t353;
    *(uint8_t*)0x7fff001fed32 = t354;
    *(uint8_t*)0x7fff001fed31 = t355;
    *(uint64_t*)0x7fff001fed30 = v4044;

    // 0x140f07872: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4059;

    // 0x140f0788c: cmp r14, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x140f0789d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4111;

    // 0x140f078b2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4126;

    // 0x140f078e1: and edx, ebx
    *(bytes<0>*)<sym> = t357;

    // 0x140f07955: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t358;
    *(uint8_t*)0x7fff001fed76 = t359;
    *(uint8_t*)0x7fff001fed75 = t360;
    *(uint8_t*)0x7fff001fed74 = t361;
    *(uint8_t*)0x7fff001fed73 = t362;
    *(uint8_t*)0x7fff001fed72 = t363;
    *(uint8_t*)0x7fff001fed71 = t364;
    *(uint64_t*)0x7fff001fed70 = v4306;

    // 0x140f07976: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v4266;

    // 0x140f079a5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t372;
    *(uint8_t*)0x7fff001fed7e = t373;
    *(uint8_t*)0x7fff001fed7d = t374;
    *(uint8_t*)0x7fff001fed7c = t375;
    *(uint8_t*)0x7fff001fed7b = t376;
    *(uint8_t*)0x7fff001fed7a = t377;
    *(uint8_t*)0x7fff001fed79 = t378;
    *(uint64_t*)0x7fff001fed78 = v4399;

    // 0x140f079c6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t379;
    *(uint8_t*)0x7fff001fed86 = t380;
    *(uint8_t*)0x7fff001fed85 = t381;
    *(uint8_t*)0x7fff001fed84 = t382;
    *(uint8_t*)0x7fff001fed83 = t383;
    *(uint8_t*)0x7fff001fed82 = t384;
    *(uint8_t*)0x7fff001fed81 = t385;
    *(uint64_t*)0x7fff001fed80 = v4439;

    // 0x140f079db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4465;

    // 0x140f079f3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t386;
    *(uint8_t*)0x7fff001fedd6 = t387;
    *(uint8_t*)0x7fff001fedd5 = t388;
    *(uint8_t*)0x7fff001fedd4 = t389;
    *(uint8_t*)0x7fff001fedd3 = t390;
    *(uint8_t*)0x7fff001fedd2 = t391;
    *(uint8_t*)0x7fff001fedd1 = t392;
    *(uint64_t*)0x7fff001fedd0 = v4495;

    // 0x140f079fd: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t393;
    *(uint8_t*)0x7fff001fed8e = t394;
    *(uint8_t*)0x7fff001fed8d = t395;
    *(uint8_t*)0x7fff001fed8c = t396;
    *(uint8_t*)0x7fff001fed8b = t397;
    *(uint8_t*)0x7fff001fed8a = t398;
    *(uint8_t*)0x7fff001fed89 = t399;
    *(uint64_t*)0x7fff001fed88 = v4514;

    // 0x140f07a46: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x66;
    *(uint8_t*)0x7fff001ff00e = 0x5b;
    *(uint8_t*)0x7fff001ff00d = 0xb5;
    *(uint8_t*)0x7fff001ff00c = 0x52;
    *(uint8_t*)0x7fff001ff00b = 0x53;
    *(uint8_t*)0x7fff001ff00a = 0xf1;
    *(uint8_t*)0x7fff001ff009 = 0x5a;
    *(uint64_t*)0x7fff001ff008 = v4608;

    // 0x140f07a4a: and edx, r9d
    *(bytes<0>*)<sym> = t400;

    // 0x140f07a50: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v4622;

    // 0x140f07a8d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t408;
    *(uint8_t*)0x7fff001fedfe = t409;
    *(uint8_t*)0x7fff001fedfd = t410;
    *(uint8_t*)0x7fff001fedfc = t411;
    *(uint8_t*)0x7fff001fedfb = t412;
    *(uint8_t*)0x7fff001fedfa = t413;
    *(uint8_t*)0x7fff001fedf9 = t414;
    *(uint64_t*)0x7fff001fedf8 = v4697;

    // 0x140f07b71: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xbe;

    // 0x140f07b90: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5012;

    // 0x140f07ba3: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140f07bac: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5044;

    // 0x140f07bfa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5152;

    // 0x140f07d16: cmp rdi, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x140f07d24: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5484;

    // 0x140f07d9a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t416;
    *(uint8_t*)0x7fff001fee1e = t417;
    *(uint8_t*)0x7fff001fee1d = t418;
    *(uint8_t*)0x7fff001fee1c = t419;
    *(uint8_t*)0x7fff001fee1b = t420;
    *(uint8_t*)0x7fff001fee1a = t421;
    *(uint8_t*)0x7fff001fee19 = t422;
    *(uint64_t*)0x7fff001fee18 = v5652;

    // 0x140f07e1a: mov ecx, r12d
    *(bytes<0>*)<sym> = t423;

    // 0x140f07e85: or r11d, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x140f07e88: cmp r8, r9
    *(bytes<0>*)<sym> = t425;

    // 0x140f07e8b: adc eax, r15d
    *(bytes<0>*)<sym> = t426;

    // 0x140f07e91: cmp r8, rdi
    *(bytes<0>*)<sym> = v5941;

    // 0x140f07e94: sbb eax, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x140f07ec4: mov r8d, r12d
    *(bytes<0>*)<sym> = t423;

    // 0x140f07edc: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v6081;

    // 0x140f07ee0: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v5825;

    // 0x140f07ee5: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v5897;

    // 0x140f07eea: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v6049;

    // 0x140f07f13: movzx edx, dl
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x140f07f2a: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
    *(uint64_t*)0x7fff001fef30 = v6200;

    // 0x140f07f5a: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t465;
    *(uint8_t*)0x7fff001fef96 = t466;
    *(uint8_t*)0x7fff001fef95 = t467;
    *(uint8_t*)0x7fff001fef94 = t468;
    *(uint8_t*)0x7fff001fef93 = t469;
    *(uint8_t*)0x7fff001fef92 = t470;
    *(uint8_t*)0x7fff001fef91 = t471;
    *(uint64_t*)0x7fff001fef90 = v6267;

    // 0x140f07f7a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
    *(uint64_t*)0x7fff001fefb0 = v6302;

    // 0x140f07fd0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t479;
    *(uint8_t*)0x7fff001fefde = t480;
    *(uint8_t*)0x7fff001fefdd = t481;
    *(uint8_t*)0x7fff001fefdc = t482;
    *(uint8_t*)0x7fff001fefdb = t483;
    *(uint8_t*)0x7fff001fefda = t484;
    *(uint8_t*)0x7fff001fefd9 = t485;
    *(uint64_t*)0x7fff001fefd8 = v6391;

    // 0x140f07ff3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xaf;
    *(uint8_t*)0x7fff001fefe6 = 0x73;
    *(uint8_t*)0x7fff001fefe5 = 0xe9;
    *(uint8_t*)0x7fff001fefe4 = 0xb;
    *(uint8_t*)0x7fff001fefe3 = 0xd2;
    *(uint8_t*)0x7fff001fefe2 = 0x92;
    *(uint8_t*)0x7fff001fefe1 = 0x42;
    *(uint64_t*)0x7fff001fefe0 = v6418;

    // 0x140f08026: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t486;
    *(uint8_t*)0x7fff001fefee = t487;
    *(uint8_t*)0x7fff001fefed = t488;
    *(uint8_t*)0x7fff001fefec = t489;
    *(uint8_t*)0x7fff001fefeb = t490;
    *(uint8_t*)0x7fff001fefea = t491;
    *(uint8_t*)0x7fff001fefe9 = t492;
    *(uint64_t*)0x7fff001fefe8 = v6473;

    // 0x1403d3ccf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3cd4;

    // 0x1403d3cdc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3ce0;

    // 0x665bb55253f15ae9: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t493;
    *(uint8_t*)0x665bb55253f15ae9 = t493;

    // 0x665bb55253f15aeb: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t494;
    *(uint8_t*)0x665bb55253f15ae9 = t494;

    // 0x665bb55253f15aed: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t495;
    *(uint8_t*)0x665bb55253f15ae9 = t495;

    // 0x665bb55253f15aef: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t496;
    *(uint8_t*)0x665bb55253f15ae9 = t496;

    // 0x665bb55253f15af1: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t497;
    *(uint8_t*)0x665bb55253f15ae9 = t497;

    // 0x665bb55253f15af3: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t498;
    *(uint8_t*)0x665bb55253f15ae9 = t498;

    // 0x665bb55253f15af5: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t499;
    *(uint8_t*)0x665bb55253f15ae9 = t499;

    // 0x665bb55253f15af7: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t500;
    *(uint8_t*)0x665bb55253f15ae9 = t500;

    // 0x665bb55253f15af9: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t501;
    *(uint8_t*)0x665bb55253f15ae9 = t501;

    // 0x665bb55253f15afb: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t502;
    *(uint8_t*)0x665bb55253f15ae9 = t502;

    // 0x665bb55253f15afd: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t503;
    *(uint8_t*)0x665bb55253f15ae9 = t503;

    // 0x665bb55253f15aff: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t504;
    *(uint8_t*)0x665bb55253f15ae9 = t504;

    // 0x665bb55253f15b01: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t505;
    *(uint8_t*)0x665bb55253f15ae9 = t505;

    // 0x665bb55253f15b03: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t506;
    *(uint8_t*)0x665bb55253f15ae9 = t506;

    // 0x665bb55253f15b05: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t507;
    *(uint8_t*)0x665bb55253f15ae9 = t507;

    // 0x665bb55253f15b07: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t508;
    *(uint8_t*)0x665bb55253f15ae9 = t508;

    // 0x665bb55253f15b09: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t509;
    *(uint8_t*)0x665bb55253f15ae9 = t509;

    // 0x665bb55253f15b0b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t510;
    *(uint8_t*)0x665bb55253f15ae9 = t510;

    // 0x665bb55253f15b0d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t511;
    *(uint8_t*)0x665bb55253f15ae9 = t511;

    // 0x665bb55253f15b0f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t512;
    *(uint8_t*)0x665bb55253f15ae9 = t512;

    // 0x665bb55253f15b11: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t513;
    *(uint8_t*)0x665bb55253f15ae9 = t513;

    // 0x665bb55253f15b13: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t514;
    *(uint8_t*)0x665bb55253f15ae9 = t514;

    // 0x665bb55253f15b15: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t515;
    *(uint8_t*)0x665bb55253f15ae9 = t515;

    // 0x665bb55253f15b17: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t516;
    *(uint8_t*)0x665bb55253f15ae9 = t516;

    // 0x665bb55253f15b19: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t517;
    *(uint8_t*)0x665bb55253f15ae9 = t517;

    // 0x665bb55253f15b1b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t518;
    *(uint8_t*)0x665bb55253f15ae9 = t518;

    // 0x665bb55253f15b1d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t519;
    *(uint8_t*)0x665bb55253f15ae9 = t519;

    // 0x665bb55253f15b1f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t520;
    *(uint8_t*)0x665bb55253f15ae9 = t520;

    // 0x665bb55253f15b21: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t521;
    *(uint8_t*)0x665bb55253f15ae9 = t521;

    // 0x665bb55253f15b23: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t522;
    *(uint8_t*)0x665bb55253f15ae9 = t522;

    // 0x665bb55253f15b25: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t523;
    *(uint8_t*)0x665bb55253f15ae9 = t523;

    // 0x665bb55253f15b27: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t524;
    *(uint8_t*)0x665bb55253f15ae9 = t524;

    // 0x665bb55253f15b29: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t525;
    *(uint8_t*)0x665bb55253f15ae9 = t525;

    // 0x665bb55253f15b2b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t526;
    *(uint8_t*)0x665bb55253f15ae9 = t526;

    // 0x665bb55253f15b2d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t527;
    *(uint8_t*)0x665bb55253f15ae9 = t527;

    // 0x665bb55253f15b2f: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t528;
    *(uint8_t*)0x665bb55253f15ae9 = t528;

    // 0x665bb55253f15b31: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t529;
    *(uint8_t*)0x665bb55253f15ae9 = t529;

    // 0x665bb55253f15b33: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t530;
    *(uint8_t*)0x665bb55253f15ae9 = t530;

    // 0x665bb55253f15b35: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t531;
    *(uint8_t*)0x665bb55253f15ae9 = t531;

    // 0x665bb55253f15b37: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t532;
    *(uint8_t*)0x665bb55253f15ae9 = t532;

    // 0x665bb55253f15b39: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t533;
    *(uint8_t*)0x665bb55253f15ae9 = t533;

    // 0x665bb55253f15b3b: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t534;
    *(uint8_t*)0x665bb55253f15ae9 = t534;

    // 0x665bb55253f15b3d: add byte ptr [rax], al
    *(uint8_t*)0x665bb55253f15ae9 = t535;
    *(uint8_t*)0x665bb55253f15ae9 = t535;
```
