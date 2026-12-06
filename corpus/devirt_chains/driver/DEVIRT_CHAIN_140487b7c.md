# Devirtualized pseudocode — chain driver_140487b7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487b7c` |
| seed | `0xa4a170d328b73a22` |
| insns_emulated | `3468` |
| expected_insns | `768` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 775 |
| raw mem_writes | 6166 |
| stmts after lifting | 1823 |
| constant-only writes before fold | 1000 |
| constant-only writes after fold  | 1000 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 504 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a66
```

## CSE common sub-expressions

```
    t1 = (v3822 ^ v3820)
    t2 = (v3826 * v3820)
    t3 = (v3837 >> 0x3c)
    t4 = (v3846 >> 0x20)
    t5 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
    t6 = (v3864 ^ v3862)
    t7 = (v3866 * v3862)
    t8 = (v3877 >> 0x3c)
    t9 = (v3886 >> 0x20)
   t10 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t11 = (v3855 ^ v3833)
   t12 = (v3902 * v3820)
   t13 = (v3895 ^ v3873)
   t14 = (v3913 * v3862)
   t15 = (v3926 ^ v3924)
   t16 = (v3928 * v3924)
   t17 = (v3939 >> 0x3c)
   t18 = (v3948 >> 0x20)
   t19 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t20 = (v3957 ^ v3935)
   t21 = (v3964 * v3924)
   t22 = (v3971 ^ v3920)
   t23 = (v3984 ^ v3982)
   t24 = (v3997 * v3982)
   t25 = (v4008 >> 0x3c)
   t26 = (v4017 >> 0x20)
   t27 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t28 = (v4033 ^ v3975)
   t29 = (v4026 ^ v4004)
   t30 = (v4042 * v3982)
   t31 = (v4049 ^ v3920)
   t32 = (v4060 ^ v4053)
   t33 = (v3909 ^ v3920)
   t34 = (v4087 + v4069)
   t35 = (v4062 | v4035)
   t36 = concat(0x0, ((v4109 == 1) ? 0x1 : 0x0))
   t37 = (v4115 ^ v4113)
   t38 = (v4117 * v4113)
   t39 = (v4128 >> 0x3c)
   t40 = (v4137 >> 0x20)
   t41 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t42 = (v4146 ^ v4124)
   t43 = (v4153 * v4113)
   t44 = (v4160 ^ v3920)
   t45 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4348)
   t47 = (v4089 * v4349)
   t48 = (v4529 - v4512)
   t49 = (v4552 + v4512)
   t50 = (v4733 - v4740)
   t51 = (v4756 + v4748)
   t52 = (v4770 - v4740)
   t53 = (v5175 - v4740)
   t54 = (v5206 + v5198)
   t55 = (v4740 + v4188)
   t56 = (v5240 + v5232)
   t57 = (v5313 * v5315)
   t58 = -(v5347)
   t59 = (v5317 + v5363)
   t60 = (v5305 - v5367)
   t61 = (v4240 - v5347)
   t62 = (v5347 + v5363)
   t63 = (v5383 - v5363)
   t64 = (v5488 - v5486)
   t65 = concat(extract<63:8>(v5447), 0x0)
   t66 = concat(extract<63:8>(v5447), 0x98)
   t67 = zext<?>(v5509)
   t68 = (v5517 * v5490)
   t69 = (v5541 - v5486)
   t70 = (v5548 - v5535)
   t71 = (v5566 + v5558)
   t72 = (v5535 + v5556)
   t73 = (v5490 - v5535)
   t74 = (v5654 & v5656)
   t75 = (v5644 & v5656)
   t76 = (v5672 >> 0x24)
   t77 = zext<?>(v5692)
   t78 = zext<?>(v5708)
   t79 = zext<?>(v5732)
   t80 = (v5733 << 0x24)
   t81 = zext<?>(v5757)
   t82 = zext<?>(v5765)
   t83 = zext<?>(v5778)
   t84 = zext<?>(v5783)
   t85 = zext<?>(v5791)
   t86 = (v5806 >> 0x16)
   t87 = zext<?>(v5815)
   t88 = zext<?>(v5818)
   t89 = zext<?>(v5837)
   t90 = zext<?>(v5840)
   t91 = concat(0x0, (((~(v5874) & ~(v5878)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5892)
   t93 = zext<?>(v5908)
   t94 = zext<?>(v5917)
   t95 = (v5909 << 0x16)
   t96 = (v5633 >> 0x2c)
   t97 = zext<?>(v5955)
   t98 = concat(0x0, (((~(v6027) & ~(v6031)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6076)
  t100 = zext<?>(v6085)
  t101 = concat(0x0, ((v6106 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6110)
  t103 = zext<?>(v6118)
  t104 = zext<?>(v6126)
  t105 = zext<?>(v6135)
  t106 = zext<?>(v6152)
  t107 = (v5932 & v6161)
  t108 = (v6153 << 0x2c)
  t109 = (v6163 - v5748)
  t110 = (v6177 + v6170)
  t111 = (v6214 * v6206)
  t112 = (v6220 - v6216)
  t113 = (v6236 + v6228)
  t114 = (v6252 * v6254)
  t115 = (v6260 + v6256)
  t116 = (v6256 - v6270)
  t117 = (v6282 + v6274)
  t118 = (v6306 + v6298)
  t119 = (v6330 + v6322)
  t120 = concat(extract<63:8>(v6322), 0x98)
  t121 = concat(extract<63:8>(v6322), 0x99)
  t122 = (v6206 - v6216)
  t123 = (v6407 - v5748)
  t124 = (v6409 - v6248)
  t125 = (v6429 + v5748)
  t126 = (v6532 + v4069)
  t127 = (v6559 * v6254)
  t128 = (v6561 + v2925)
  t129 = (v6565 + v6270)
  t130 = (v6597 + v5284)
  t131 = (v6613 + v6605)
  t132 = (v6789 * v6787)
  t133 = (v6795 >> 0x20)
  t134 = (v6804 >> 0x3c)
  t135 = (v6797 >> (zext<64>(extract<7:0>(v6806)) & 0x3f))
  t136 = (v6813 ^ v6791)
  t137 = (v6822 * v6787)
  t138 = (v6829 ^ v6783)
  t139 = (v6785 << 0x30)
  t140 = (v6840 | v6679)
  t141 = (v6854 * v6833)
  t142 = -(v6856)
  t143 = (v6872 * v6833)
  t144 = (v6878 ^ v6783)
  t145 = (v6880 ^ v6874)
  t146 = (v6894 * v6833)
  t147 = (v6900 - v6896)
  t148 = extract<63:56>(v2048)
  t149 = extract<55:48>(v2048)
  t150 = extract<47:40>(v2048)
  t151 = extract<39:32>(v2048)
  t152 = extract<31:24>(v2048)
  t153 = extract<23:16>(v2048)
  t154 = extract<15:8>(v2048)
  t155 = extract<63:56>(v2050)
  t156 = extract<55:48>(v2050)
  t157 = extract<47:40>(v2050)
  t158 = extract<39:32>(v2050)
  t159 = extract<31:24>(v2050)
  t160 = extract<23:16>(v2050)
  t161 = extract<15:8>(v2050)
  t162 = extract<63:56>(v2054)
  t163 = extract<55:48>(v2054)
  t164 = extract<47:40>(v2054)
  t165 = extract<39:32>(v2054)
  t166 = extract<31:24>(v2054)
  t167 = extract<23:16>(v2054)
  t168 = extract<15:8>(v2054)
  t169 = extract<63:56>(v2058)
  t170 = extract<55:48>(v2058)
  t171 = extract<47:40>(v2058)
  t172 = extract<39:32>(v2058)
  t173 = extract<31:24>(v2058)
  t174 = extract<23:16>(v2058)
  t175 = extract<15:8>(v2058)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2051)
  t184 = extract<55:48>(v2051)
  t185 = extract<47:40>(v2051)
  t186 = extract<39:32>(v2051)
  t187 = extract<31:24>(v2051)
  t188 = extract<23:16>(v2051)
  t189 = extract<15:8>(v2051)
  t190 = extract<63:56>(v2053)
  t191 = extract<55:48>(v2053)
  t192 = extract<47:40>(v2053)
  t193 = extract<39:32>(v2053)
  t194 = extract<31:24>(v2053)
  t195 = extract<23:16>(v2053)
  t196 = extract<15:8>(v2053)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2057)
  t205 = extract<55:48>(v2057)
  t206 = extract<47:40>(v2057)
  t207 = extract<39:32>(v2057)
  t208 = extract<31:24>(v2057)
  t209 = extract<23:16>(v2057)
  t210 = extract<15:8>(v2057)
  t211 = extract<63:56>(v2403)
  t212 = extract<55:48>(v2403)
  t213 = extract<47:40>(v2403)
  t214 = extract<39:32>(v2403)
  t215 = extract<31:24>(v2403)
  t216 = extract<23:16>(v2403)
  t217 = extract<15:8>(v2403)
  t218 = extract<63:56>(v2059)
  t219 = extract<55:48>(v2059)
  t220 = extract<47:40>(v2059)
  t221 = extract<39:32>(v2059)
  t222 = extract<31:24>(v2059)
  t223 = extract<23:16>(v2059)
  t224 = extract<15:8>(v2059)
  t225 = extract<63:56>(v2049)
  t226 = extract<55:48>(v2049)
  t227 = extract<47:40>(v2049)
  t228 = extract<39:32>(v2049)
  t229 = extract<31:24>(v2049)
  t230 = extract<23:16>(v2049)
  t231 = extract<15:8>(v2049)
  t232 = extract<63:56>(v3824)
  t233 = extract<55:48>(v3824)
  t234 = extract<47:40>(v3824)
  t235 = extract<39:32>(v3824)
  t236 = extract<31:24>(v3824)
  t237 = extract<23:16>(v3824)
  t238 = extract<15:8>(v3824)
  t239 = extract<63:56>(v4069)
  t240 = extract<55:48>(v4069)
  t241 = extract<47:40>(v4069)
  t242 = extract<39:32>(v4069)
  t243 = extract<31:24>(v4069)
  t244 = extract<23:16>(v4069)
  t245 = extract<15:8>(v4069)
  t246 = (v4164 - v4171)
  t247 = extract<63:56>(v4201)
  t248 = extract<55:48>(v4201)
  t249 = extract<47:40>(v4201)
  t250 = extract<39:32>(v4201)
  t251 = extract<31:24>(v4201)
  t252 = extract<23:16>(v4201)
  t253 = extract<15:8>(v4201)
  t254 = extract<63:56>(v4214)
  t255 = extract<55:48>(v4214)
  t256 = extract<47:40>(v4214)
  t257 = extract<39:32>(v4214)
  t258 = extract<31:24>(v4214)
  t259 = extract<23:16>(v4214)
  t260 = extract<15:8>(v4214)
  t261 = extract<63:56>(v4227)
  t262 = extract<55:48>(v4227)
  t263 = extract<47:40>(v4227)
  t264 = extract<39:32>(v4227)
  t265 = extract<31:24>(v4227)
  t266 = extract<23:16>(v4227)
  t267 = extract<15:8>(v4227)
  t268 = extract<63:56>(v4242)
  t269 = extract<55:48>(v4242)
  t270 = extract<47:40>(v4242)
  t271 = extract<39:32>(v4242)
  t272 = extract<31:24>(v4242)
  t273 = extract<23:16>(v4242)
  t274 = extract<15:8>(v4242)
  t275 = extract<63:56>(v4255)
  t276 = extract<55:48>(v4255)
  t277 = extract<47:40>(v4255)
  t278 = extract<39:32>(v4255)
  t279 = extract<31:24>(v4255)
  t280 = extract<23:16>(v4255)
  t281 = extract<15:8>(v4255)
  t282 = (extract<31:0>(v4291) & extract<31:0>(v4111))
  t283 = extract<63:56>(v4349)
  t284 = extract<55:48>(v4349)
  t285 = extract<47:40>(v4349)
  t286 = extract<39:32>(v4349)
  t287 = extract<31:24>(v4348)
  t288 = extract<23:16>(v4348)
  t289 = extract<15:8>(v4348)
  t290 = extract<63:56>(v5284)
  t291 = extract<55:48>(v5284)
  t292 = extract<47:40>(v5284)
  t293 = extract<39:32>(v5284)
  t294 = extract<31:24>(v5284)
  t295 = extract<23:16>(v5284)
  t296 = extract<15:8>(v5284)
  t297 = extract<63:56>(v5467)
  t298 = extract<55:48>(v5467)
  t299 = extract<47:40>(v5467)
  t300 = extract<39:32>(v5467)
  t301 = extract<31:24>(v5467)
  t302 = extract<23:16>(v5467)
  t303 = extract<15:8>(v5467)
  t304 = (0x98 & v4348)
  t305 = extract<63:56>(v5517)
  t306 = extract<55:48>(v5517)
  t307 = extract<47:40>(v5517)
  t308 = extract<39:32>(v5517)
  t309 = extract<31:24>(v5509)
  t310 = extract<23:16>(v5509)
  t311 = extract<15:8>(v5509)
  t312 = extract<63:56>(v5612)
  t313 = extract<55:48>(v5612)
  t314 = extract<47:40>(v5612)
  t315 = extract<39:32>(v5612)
  t316 = extract<31:24>(v5612)
  t317 = extract<23:16>(v5612)
  t318 = extract<15:8>(v5612)
  t319 = extract<31:0>(v5674)
  t320 = (v5665 - v5658)
  t321 = (extract<31:0>(v5674) + zext<?>(v5702))
  t322 = (v5708 - (v5692 + zext<?>(v5726)))
  t323 = extract<31:0>(v5633)
  t324 = (v5778 & 0x3fffff)
  t325 = (v5765 & 0x3fffff)
  t326 = extract<31:0>(v5808)
  t327 = (v5815 & 0x3fffff)
  t328 = -(v5791)
  t329 = (v5837 & 0x3fffff)
  t330 = -(extract<31:0>(v5880))
  t331 = (0x3fffff & v5908)
  t332 = extract<31:0>(v5946)
  t333 = (v5917 - v5892)
  t334 = extract<63:56>(v6035)
  t335 = extract<55:48>(v6035)
  t336 = extract<47:40>(v6035)
  t337 = extract<39:32>(v6035)
  t338 = extract<31:24>(v6035)
  t339 = extract<23:16>(v6035)
  t340 = extract<15:8>(v6035)
  t341 = extract<63:56>(v6048)
  t342 = extract<55:48>(v6048)
  t343 = extract<47:40>(v6048)
  t344 = extract<39:32>(v6048)
  t345 = extract<31:24>(v6048)
  t346 = extract<23:16>(v6048)
  t347 = extract<15:8>(v6048)
  t348 = extract<63:56>(v6061)
  t349 = extract<55:48>(v6061)
  t350 = extract<47:40>(v6061)
  t351 = extract<39:32>(v6061)
  t352 = extract<31:24>(v6061)
  t353 = extract<23:16>(v6061)
  t354 = extract<15:8>(v6061)
  t355 = (v5840 + extract<31:0>(v5880))
  t356 = -(v6076)
  t357 = (v6085 & 0x3fffff)
  t358 = (extract<31:0>(v6108) & extract<31:0>(v5880))
  t359 = (v6110 | extract<31:0>(v6074))
  t360 = (v6118 + v5955)
  t361 = (v6135 - v6126)
  t362 = extract<63:56>(v6437)
  t363 = extract<55:48>(v6437)
  t364 = extract<47:40>(v6437)
  t365 = extract<39:32>(v6437)
  t366 = extract<31:24>(v6437)
  t367 = extract<23:16>(v6437)
  t368 = extract<15:8>(v6437)
  t369 = extract<63:56>(v6511)
  t370 = extract<55:48>(v6511)
  t371 = extract<47:40>(v6511)
  t372 = extract<39:32>(v6511)
  t373 = extract<31:24>(v6511)
  t374 = extract<23:16>(v6511)
  t375 = extract<15:8>(v6511)
  t376 = extract<63:56>(v6540)
  t377 = extract<55:48>(v6540)
  t378 = extract<47:40>(v6540)
  t379 = extract<39:32>(v6540)
  t380 = extract<31:24>(v6540)
  t381 = extract<23:16>(v6540)
  t382 = extract<15:8>(v6540)
  t383 = extract<63:56>(v6661)
  t384 = extract<55:48>(v6661)
  t385 = extract<47:40>(v6661)
  t386 = extract<39:32>(v6661)
  t387 = extract<31:24>(v6661)
  t388 = extract<23:16>(v6661)
  t389 = extract<15:8>(v6661)
  t390 = extract<63:56>(v6669)
  t391 = extract<55:48>(v6669)
  t392 = extract<47:40>(v6669)
  t393 = extract<39:32>(v6669)
  t394 = extract<31:24>(v6669)
  t395 = extract<23:16>(v6669)
  t396 = extract<15:8>(v6669)
  t397 = extract<63:56>(v6701)
  t398 = extract<55:48>(v6701)
  t399 = extract<47:40>(v6701)
  t400 = extract<39:32>(v6701)
  t401 = extract<31:24>(v6701)
  t402 = extract<23:16>(v6701)
  t403 = extract<15:8>(v6701)
  t404 = extract<63:56>(v6699)
  t405 = extract<55:48>(v6699)
  t406 = extract<47:40>(v6699)
  t407 = extract<39:32>(v6699)
  t408 = extract<31:24>(v6699)
  t409 = extract<23:16>(v6699)
  t410 = extract<15:8>(v6699)
  t411 = extract<7:0>(v6847)
  t412 = (0x2 * extract<7:0>(v6847))
  t413 = (0x3 * extract<7:0>(v6847))
  t414 = (0x4 * extract<7:0>(v6847))
  t415 = (0x5 * extract<7:0>(v6847))
  t416 = (0x6 * extract<7:0>(v6847))
  t417 = (0x7 * extract<7:0>(v6847))
  t418 = (0x8 * extract<7:0>(v6847))
  t419 = (0x9 * extract<7:0>(v6847))
  t420 = (0xa * extract<7:0>(v6847))
  t421 = (0xb * extract<7:0>(v6847))
  t422 = (0xc * extract<7:0>(v6847))
  t423 = (0xd * extract<7:0>(v6847))
  t424 = (0xe * extract<7:0>(v6847))
  t425 = (0xf * extract<7:0>(v6847))
  t426 = (0x10 * extract<7:0>(v6847))
  t427 = (0x11 * extract<7:0>(v6847))
  t428 = (0x12 * extract<7:0>(v6847))
  t429 = (0x13 * extract<7:0>(v6847))
  t430 = (0x14 * extract<7:0>(v6847))
  t431 = (0x15 * extract<7:0>(v6847))
  t432 = (0x16 * extract<7:0>(v6847))
  t433 = (0x17 * extract<7:0>(v6847))
  t434 = (0x18 * extract<7:0>(v6847))
  t435 = (0x19 * extract<7:0>(v6847))
  t436 = (0x1a * extract<7:0>(v6847))
  t437 = (0x1b * extract<7:0>(v6847))
  t438 = (0x1c * extract<7:0>(v6847))
  t439 = (0x1d * extract<7:0>(v6847))
  t440 = (0x1e * extract<7:0>(v6847))
  t441 = (0x1f * extract<7:0>(v6847))
  t442 = (0x20 * extract<7:0>(v6847))
  t443 = (0x21 * extract<7:0>(v6847))
  t444 = (0x22 * extract<7:0>(v6847))
  t445 = (0x23 * extract<7:0>(v6847))
  t446 = (0x24 * extract<7:0>(v6847))
  t447 = (0x25 * extract<7:0>(v6847))
  t448 = (0x26 * extract<7:0>(v6847))
  t449 = (0x27 * extract<7:0>(v6847))
  t450 = (0x28 * extract<7:0>(v6847))
  t451 = (0x29 * extract<7:0>(v6847))
  t452 = (0x2a * extract<7:0>(v6847))
  t453 = (0x2b * extract<7:0>(v6847))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f35cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e91427: mov rbp, rsp
    rbp = v2770;

    // 0x141e91431: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141e91439: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141e91441: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141e91449: mov r14, r12
    r14 = v2673;

    // 0x141e91480: mov rdi, rcx
    rdi = v2851;

    // 0x141e914a0: imul rax, rdi
    rax = v2874;

    // 0x141e914a4: mov r10, rdi
    r10 = v2853;

    // 0x141e914cb: mov r8, rdi
    r8 = v2919;

    // 0x141e914d5: mov rdi, rdx
    rdi = v2792;

    // 0x141e914db: mov rdx, rcx
    rdx = v2927;

    // 0x141e914ff: add r11, rsi
    r11 = v2986;

    // 0x141e9153d: imul rsi, r10
    rsi = v3050;

    // 0x141e91554: mov rcx, qword ptr [r14 + 0xa8]
    rcx = v2315;

    // 0x141e9156c: add r12, rdx
    r12 = v3121;

    // 0x141e9158c: imul rsi, r10
    rsi = v3156;

    // 0x141e91590: mov r14, r10
    r14 = v2886;

    // 0x141e915be: add rsi, rax
    rsi = v3220;

    // 0x141e915f7: mov rcx, rbx
    rcx = v2794;

    // 0x141e91608: mov rax, rcx
    rax = v3307;

    // 0x141e9160e: mov rsi, rax
    rsi = v3318;

    // 0x141e91611: mov rdi, rdx
    rdi = v3319;

    // 0x141e9161a: imul r11, r14
    r11 = v3286;

    // 0x141e91628: mov rax, rbx
    rax = v2794;

    // 0x141e9163b: mov r8, rdx
    r8 = v3355;

    // 0x141e9163e: mov rdx, rax
    rdx = v3354;

    // 0x141e91641: add rdx, rsi
    rdx = v3323;

    // 0x141e9166f: mov rdi, rdx
    rdi = v3363;

    // 0x141e91676: mov rcx, rdx
    rcx = v3363;

    // 0x141e916b2: mov r8, rdx
    r8 = v3363;

    // 0x141e91759: add rdx, rcx
    rdx = v3796;

    // 0x141e9175c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2673;

    // 0x141e91760: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141e9176e: mov rdi, rcx
    rdi = v3818;

    // 0x141e91771: mov r11, rcx
    r11 = v3818;

    // 0x141e91774: xor rdi, rax
    rdi = t1;

    // 0x141e91777: imul rdi, rax
    rdi = t2;

    // 0x141e9177b: mov rcx, rdi
    rcx = v3833;

    // 0x141e9177e: shr rcx, 0x3c
    rcx = t3;

    // 0x141e91782: mov r9, rdi
    r9 = v3833;

    // 0x141e91785: shr r9, 0x20
    r9 = t4;

    // 0x141e91789: shr r9, cl
    r9 = t5;

    // 0x141e91796: mov r10, r11
    r10 = v3824;

    // 0x141e91799: xor r10, r8
    r10 = t6;

    // 0x141e9179c: imul r10, r8
    r10 = t7;

    // 0x141e917a0: mov rcx, r10
    rcx = v3873;

    // 0x141e917a3: shr rcx, 0x3c
    rcx = t8;

    // 0x141e917a7: mov rsi, r10
    rsi = v3873;

    // 0x141e917aa: shr rsi, 0x20
    rsi = t9;

    // 0x141e917ae: shr rsi, cl
    rsi = t10;

    // 0x141e917b1: xor r9, rdi
    r9 = t11;

    // 0x141e917b4: imul r9, rax
    r9 = t12;

    // 0x141e917b8: xor rsi, r10
    rsi = t13;

    // 0x141e917bb: imul rsi, r8
    rsi = t14;

    // 0x141e917c9: mov r8, r11
    r8 = v3824;

    // 0x141e917cc: xor r8, rdi
    r8 = t15;

    // 0x141e917cf: imul r8, rdi
    r8 = t16;

    // 0x141e917d3: mov rcx, r8
    rcx = v3935;

    // 0x141e917d6: shr rcx, 0x3c
    rcx = t17;

    // 0x141e917da: mov rax, r8
    rax = v3935;

    // 0x141e917dd: shr rax, 0x20
    rax = t18;

    // 0x141e917e1: shr rax, cl
    rax = t19;

    // 0x141e917e4: xor rax, r8
    rax = t20;

    // 0x141e917e7: imul rax, rdi
    rax = t21;

    // 0x141e917eb: xor rax, rsi
    rax = t22;

    // 0x141e917f8: mov r8, r11
    r8 = v3824;

    // 0x141e91802: xor r8, rdi
    r8 = t23;

    // 0x141e91805: imul r8, rdi
    r8 = t24;

    // 0x141e91809: mov rcx, r8
    rcx = v4004;

    // 0x141e9180c: shr rcx, 0x3c
    rcx = t25;

    // 0x141e91810: mov r10, r8
    r10 = v4004;

    // 0x141e91813: shr r10, 0x20
    r10 = t26;

    // 0x141e91817: shr r10, cl
    r10 = t27;

    // 0x141e91824: xor rcx, rax
    rcx = t28;

    // 0x141e91827: xor r10, r8
    r10 = t29;

    // 0x141e9182a: imul r10, rdi
    r10 = t30;

    // 0x141e9182e: xor r10, rsi
    r10 = t31;

    // 0x141e9183b: xor r8, r10
    r8 = t32;

    // 0x141e9183e: xor r9, rsi
    r9 = t33;

    // 0x141e91852: add rdi, r9
    rdi = t34;

    // 0x141e91857: or r8, rcx
    r8 = t35;

    // 0x141e9185a: sete al
    rax = t36;

    // 0x141e91867: mov r10, r11
    r10 = v3824;

    // 0x141e9186a: xor r10, r8
    r10 = t37;

    // 0x141e9186d: imul r10, r8
    r10 = t38;

    // 0x141e91871: mov rcx, r10
    rcx = v4124;

    // 0x141e91874: shr rcx, 0x3c
    rcx = t39;

    // 0x141e91878: mov r11, r10
    r11 = v4124;

    // 0x141e9187b: shr r11, 0x20
    r11 = t40;

    // 0x141e9187f: shr r11, cl
    r11 = t41;

    // 0x141e91882: xor r11, r10
    r11 = t42;

    // 0x141e91885: imul r11, r8
    r11 = t43;

    // 0x141e91889: xor r11, rsi
    r11 = t44;

    // 0x141e9189b: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x141e918a2: mov r8, qword ptr [rbx + 8]
    r8 = v2048;

    // 0x141e918aa: mov r8, qword ptr [rbx + 0x30]
    r8 = v2050;

    // 0x141e918b2: mov r8, qword ptr [rbx + 0xe8]
    r8 = v2051;

    // 0x141e918c0: mov r11, qword ptr [rbx + 0x100]
    r11 = v2055;

    // 0x141e918c7: mov r8, qword ptr [rbx + 0x150]
    r8 = v2403;

    // 0x141e918d5: mov r8, qword ptr [rbx + 0x170]
    r8 = v2049;

    // 0x141e918ed: mov r8, qword ptr [rbp - 0x28]
    r8 = v2994;

    // 0x141e9190a: sete sil
    rsi = t45;

    // 0x141e9190e: mov rbx, rsi
    rbx = v4289;

    // 0x141e9191b: mov r9, r14
    r9 = v4287;

    // 0x141e9191e: xor r9, rsi
    r9 = v4293;

    // 0x141e91925: mov rcx, r9
    rcx = v4304;

    // 0x141e9192c: mov r8, r9
    r8 = v4304;

    // 0x141e91933: shr r8, cl
    r8 = v4319;

    // 0x141e91940: mov r10, qword ptr [rbp - 0x18]
    r10 = v3228;

    // 0x141e91948: and ebx, eax
    rbx = t46;

    // 0x141e9195f: mov rsi, r14
    rsi = v4287;

    // 0x141e91962: xor rsi, rax
    rsi = v4378;

    // 0x141e91969: mov rcx, rsi
    rcx = v4389;

    // 0x141e91970: mov rdx, rsi
    rdx = v4389;

    // 0x141e9198e: mov rsi, r14
    rsi = v4287;

    // 0x141e91991: xor rsi, rax
    rsi = v4436;

    // 0x141e91998: mov rcx, rsi
    rcx = v4447;

    // 0x141e9199f: mov r9, rsi
    r9 = v4447;

    // 0x141e919cd: imul rdi, rbx
    rdi = t47;

    // 0x141e919d1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2886;

    // 0x141e919d8: mov r13, qword ptr [rbp - 0x60]
    r13 = v2796;

    // 0x141e919e9: sub r9, rdi
    r9 = t48;

    // 0x141e919f3: imul r9, rsi
    r9 = v4531;

    // 0x141e91a0a: mov r8, r14
    r8 = v4287;

    // 0x141e91a11: xor r8, rsi
    r8 = v4572;

    // 0x141e91a18: mov rcx, r8
    rcx = v4594;

    // 0x141e91a1f: mov rbx, r8
    rbx = v4594;

    // 0x141e91a46: mov r10, rsi
    r10 = v4658;

    // 0x141e91a53: mov r8, r14
    r8 = v4287;

    // 0x141e91a56: xor r8, rsi
    r8 = v4662;

    // 0x141e91a5d: mov rcx, r8
    rcx = v4673;

    // 0x141e91a64: mov rbx, r8
    rbx = v4673;

    // 0x141e91a82: add r9, rdi
    r9 = t49;

    // 0x141e91a85: sub rbx, r9
    rbx = t50;

    // 0x141e91a92: add rdx, rbx
    rdx = t51;

    // 0x141e91aa3: sub r15, r9
    r15 = t52;

    // 0x141e91aa6: sub r15, rdx
    r15 = v4772;

    // 0x141e91ab3: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x141e91ab7: mov rdi, r14
    rdi = v4790;

    // 0x141e91aba: xor rdi, rsi
    rdi = v4788;

    // 0x141e91ac1: mov rcx, rdi
    rcx = v4801;

    // 0x141e91ac8: mov rax, rdi
    rax = v4801;

    // 0x141e91adc: mov rbx, r14
    rbx = v4790;

    // 0x141e91adf: xor rbx, r8
    rbx = v4830;

    // 0x141e91ae6: mov rcx, rbx
    rcx = v4841;

    // 0x141e91aed: mov r12, rbx
    r12 = v4841;

    // 0x141e91b1f: mov r12, r14
    r12 = v4790;

    // 0x141e91b22: mov r8, r14
    r8 = v4790;

    // 0x141e91b25: xor r8, rdi
    r8 = v4908;

    // 0x141e91b2c: mov rcx, r8
    rcx = v4921;

    // 0x141e91b33: mov rbx, r8
    rbx = v4921;

    // 0x141e91b54: mov r10, r13
    r10 = v4520;

    // 0x141e91b63: mov r14, qword ptr [rbp - 0x10]
    r14 = v2921;

    // 0x141e91b86: mov r8, r12
    r8 = v4910;

    // 0x141e91b89: mov r13, r12
    r13 = v4910;

    // 0x141e91b8c: xor r8, rsi
    r8 = v5029;

    // 0x141e91b93: mov rcx, r8
    rcx = v5042;

    // 0x141e91b9a: mov rbx, r8
    rbx = v5042;

    // 0x141e91bcf: mov r8, r13
    r8 = v5033;

    // 0x141e91bd2: xor r8, rsi
    r8 = v5115;

    // 0x141e91bd9: mov rcx, r8
    rcx = v5126;

    // 0x141e91be0: mov rbx, r8
    rbx = v5126;

    // 0x141e91bfb: sub rbx, r9
    rbx = t53;

    // 0x141e91bfe: sub rbx, rdx
    rbx = v5182;

    // 0x141e91c01: sub rbx, r15
    rbx = v5190;

    // 0x141e91c0e: add rsi, rbx
    rsi = t54;

    // 0x141e91c11: add r9, qword ptr [rbp - 0x78]
    r9 = t55;

    // 0x141e91c15: add r9, rdx
    r9 = v5216;

    // 0x141e91c18: add r9, r15
    r9 = v5224;

    // 0x141e91c25: add rax, r9
    rax = t56;

    // 0x141e91c28: mov rdx, rax
    rdx = v5242;

    // 0x141e91c38: mov r14, qword ptr [rbp - 0x88]
    r14 = v4272;

    // 0x141e91c3f: mov rax, r14
    rax = v5273;

    // 0x141e91c45: add rdx, rsi
    rdx = v5250;

    // 0x141e91c4c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4201;

    // 0x141e91c50: sub rdi, rax
    rdi = v5303;

    // 0x141e91c53: mov rdx, rdi
    rdx = v5305;

    // 0x141e91c56: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4349;

    // 0x141e91c5a: imul rdx, rbx
    rdx = t57;

    // 0x141e91c67: mov rsi, r14
    rsi = v5273;

    // 0x141e91c6d: add rax, rdx
    rax = v5317;

    // 0x141e91c70: sub rsi, rax
    rsi = t58;

    // 0x141e91c73: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5355;

    // 0x141e91c78: add rdx, rsi
    rdx = t59;

    // 0x141e91c7b: sub rdi, rdx
    rdi = t60;

    // 0x141e91c7e: sub r11, rax
    r11 = t61;

    // 0x141e91c81: add rax, rsi
    rax = t62;

    // 0x141e91c84: sub r11, rsi
    r11 = t63;

    // 0x141e91c87: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4704;

    // 0x141e91c8b: mov rcx, rsi
    rcx = v5407;

    // 0x141e91c8e: mov rdx, rdi
    rdx = v5375;

    // 0x141e91c95: add rax, rcx
    rax = v5391;

    // 0x141e91c98: sub r11, rcx
    r11 = v5399;

    // 0x141e91c9b: sub rdx, rcx
    rdx = v5411;

    // 0x141e91c9e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5003;

    // 0x141e91ca6: add rax, r11
    rax = v5417;

    // 0x141e91ca9: sub rdx, r11
    rdx = v5433;

    // 0x141e91cb0: add rdx, rax
    rdx = v5447;

    // 0x141e91cb7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3824;

    // 0x141e91cbe: mov r8, qword ptr [rbp - 0x40]
    r8 = v4214;

    // 0x141e91cc2: sub r8, rdx
    r8 = t64;

    // 0x141e91cc5: mov al, byte ptr [rbp - 0x30]
    rax = t65;

    // 0x141e91cc8: or al, byte ptr [rbp - 0x20]
    rax = t66;

    // 0x141e91cce: and eax, ebx
    rax = t67;

    // 0x141e91cd0: or eax, esi
    rax = t67;

    // 0x141e91cd6: imul rax, r8
    rax = t68;

    // 0x141e91ce7: sub rcx, rdx
    rcx = t69;

    // 0x141e91cea: mov rsi, rdx
    rsi = v5486;

    // 0x141e91ced: sub rcx, rax
    rcx = t70;

    // 0x141e91cfa: add rdx, rcx
    rdx = t71;

    // 0x141e91cfd: lea rcx, [rax + rsi]
    rcx = t72;

    // 0x141e91d01: sub r8, rax
    r8 = t73;

    // 0x141e91d08: add rcx, rdx
    rcx = v5576;

    // 0x141e91d0b: mov rax, r8
    rax = v5578;

    // 0x141e91d0e: sub rax, rdx
    rax = v5598;

    // 0x141e91d15: add rax, rcx
    rax = v5590;

    // 0x141e91d1c: mov rax, r14
    rax = v5273;

    // 0x141e91d1f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4242;

    // 0x141e91d26: or rax, r8
    rax = v5633;

    // 0x141e91d29: lea rcx, [r14 + r8]
    rcx = v5633;

    // 0x141e91d2d: mov rdx, rcx
    rdx = v5642;

    // 0x141e91d33: mov rax, r8
    rax = v5633;

    // 0x141e91d40: and rax, r9
    rax = t74;

    // 0x141e91d43: and rdx, r9
    rdx = t75;

    // 0x141e91d46: mov rsi, r8
    rsi = v5633;

    // 0x141e91d49: shr rsi, 0x24
    rsi = t76;

    // 0x141e91d4d: mov r15, r14
    r15 = v5273;

    // 0x141e91d57: or edi, esi
    rdi = t77;

    // 0x141e91d5c: adc r15d, esi
    r15 = t78;

    // 0x141e91d65: sbb r15d, edi
    r15 = t79;

    // 0x141e91d68: shl r15, 0x24
    r15 = t80;

    // 0x141e91d6c: or r15, rcx
    r15 = v5741;

    // 0x141e91d72: or eax, r8d
    rax = t81;

    // 0x141e91d75: lea r9d, [r14 + r8]
    r9 = t82;

    // 0x141e91d79: mov ecx, r9d
    rcx = t82;

    // 0x141e91d7f: mov edx, r8d
    rdx = t83;

    // 0x141e91d87: and edx, esi
    rdx = t84;

    // 0x141e91d89: and ecx, esi
    rcx = t85;

    // 0x141e91d8e: mov rax, r8
    rax = v5633;

    // 0x141e91d91: shr rax, 0x16
    rax = t86;

    // 0x141e91d95: mov edi, eax
    rdi = t87;

    // 0x141e91d97: and edi, esi
    rdi = t88;

    // 0x141e91d9f: mov r11, r14
    r11 = v5273;

    // 0x141e91da6: lea esi, [r11 + rax]
    rsi = t89;

    // 0x141e91daa: or eax, r11d
    rax = t90;

    // 0x141e91dbb: seta bl
    rbx = t91;

    // 0x141e91dbe: add esi, r13d
    rsi = t89;

    // 0x141e91dc1: mov edx, esi
    rdx = t89;

    // 0x141e91dc3: and edx, r10d
    rdx = t92;

    // 0x141e91dc8: sub esi, ebx
    rsi = t93;

    // 0x141e91dca: and r10d, esi
    r10 = t94;

    // 0x141e91dcd: shl rsi, 0x16
    rsi = t95;

    // 0x141e91dd1: or r9, rsi
    r9 = v5925;

    // 0x141e91dd8: shr r8, 0x2c
    r8 = t96;

    // 0x141e91ddf: or esi, r8d
    rsi = t97;

    // 0x141e91e03: mov r10, qword ptr [rbp - 0x48]
    r10 = v2673;

    // 0x141e91e07: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5284;

    // 0x141e91e0e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5467;

    // 0x141e91e16: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5612;

    // 0x141e91e1e: seta cl
    rcx = t98;

    // 0x141e91e21: add eax, ebx
    rax = t99;

    // 0x141e91e23: neg eax
    rax = t100;

    // 0x141e91e2c: sete dl
    rdx = t101;

    // 0x141e91e2f: and edx, ebx
    rdx = t102;

    // 0x141e91e31: or edx, ecx
    rdx = t103;

    // 0x141e91e33: add edx, esi
    rdx = t104;

    // 0x141e91e35: add r14d, r8d
    r14 = t105;

    // 0x141e91e38: add r14d, edi
    r14 = t105;

    // 0x141e91e3b: sub r14d, edx
    r14 = t106;

    // 0x141e91e48: and r9, rax
    r9 = t107;

    // 0x141e91e4b: shl r14, 0x2c
    r14 = t108;

    // 0x141e91e4f: sub r9, r15
    r9 = t109;

    // 0x141e91e52: add r9, r14
    r9 = t110;

    // 0x141e91e63: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4255;

    // 0x141e91e6a: mov rax, qword ptr [rbp - 0x70]
    rax = v4287;

    // 0x141e91e6e: sub rbx, rax
    rbx = v6202;

    // 0x141e91e71: mov r11, qword ptr [rbp - 0x30]
    r11 = v5517;

    // 0x141e91e75: imul r11, rbx
    r11 = t111;

    // 0x141e91e79: sub rcx, rax
    rcx = v6195;

    // 0x141e91e7c: sub rcx, r11
    rcx = t112;

    // 0x141e91e89: add rax, rcx
    rax = t113;

    // 0x141e91e8c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4539;

    // 0x141e91e90: imul r9, rcx
    r9 = v6185;

    // 0x141e91e9e: mov r14, qword ptr [rbp - 0x58]
    r14 = v4349;

    // 0x141e91ea2: imul rdi, r14
    rdi = t114;

    // 0x141e91eb0: add rdx, rdi
    rdx = t115;

    // 0x141e91eb3: imul rdx, rcx
    rdx = v6262;

    // 0x141e91eb7: sub rdi, rdx
    rdi = t116;

    // 0x141e91ec4: add rsi, rdi
    rsi = t117;

    // 0x141e91ec7: mov r13, qword ptr [rbp - 0x18]
    r13 = v4704;

    // 0x141e91ecf: sub rdi, rsi
    rdi = v6274;

    // 0x141e91edc: add r10, rdi
    r10 = t118;

    // 0x141e91edf: mov r8, qword ptr [rbp - 0x50]
    r8 = v5003;

    // 0x141e91ee7: sub rdi, r10
    rdi = v6298;

    // 0x141e91ef4: add rcx, rdi
    rcx = t119;

    // 0x141e91ef7: mov dil, byte ptr [rbp - 0x20]
    rdi = t120;

    // 0x141e91efb: or dil, byte ptr [rbp - 1]
    rdi = t121;

    // 0x141e91f06: or rdi, r12
    rdi = v6351;

    // 0x141e91f0d: sub rbx, r11
    rbx = t122;

    // 0x141e91f10: sub rbx, rax
    rbx = v6369;

    // 0x141e91f1b: or r12, r8
    r12 = v6316;

    // 0x141e91f1e: or r12, r13
    r12 = v6292;

    // 0x141e91f21: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4227;

    // 0x141e91f28: sub r13, r15
    r13 = t123;

    // 0x141e91f2b: sub r13, r9
    r13 = t124;

    // 0x141e91f32: add r13, r9
    r13 = v6248;

    // 0x141e91f35: add r13, r15
    r13 = t125;

    // 0x141e91f38: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x141e91f44: mov r8, qword ptr [rbp - 0x68]
    r8 = v2794;

    // 0x141e91f48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3742;

    // 0x141e91f52: imul r8, rdi
    r8 = v6462;

    // 0x141e91f61: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4287;

    // 0x141e91f65: add rdi, r11
    rdi = v6216;

    // 0x141e91f68: add rdi, rax
    rdi = v6495;

    // 0x141e91f6b: add rbx, rdi
    rbx = v6503;

    // 0x141e91f84: add rax, qword ptr [rbp - 0xb0]
    rax = t126;

    // 0x141e91f9d: imul rax, r14
    rax = t127;

    // 0x141e91fa1: add rax, qword ptr [rbp - 0x80]
    rax = t128;

    // 0x141e91fa5: add rax, rdx
    rax = t129;

    // 0x141e91fa8: add rax, rsi
    rax = v6573;

    // 0x141e91fab: add rax, r10
    rax = v6581;

    // 0x141e91fae: add rax, rcx
    rax = v6589;

    // 0x141e91fb1: add rax, qword ptr [rbp - 0x10]
    rax = t130;

    // 0x141e91fbf: add rcx, rax
    rcx = t131;

    // 0x141e91fc9: pop rbp
    rbp = v2057;

    // 0x14041160d: mov rsp, r12
    rsp = v6445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6061;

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
    r9 = v6437;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6474;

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
    rdx = v6511;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6655;

    // 0x14014ff7b: mov rax, rcx
    rax = v6649;

    // 0x14014ff88: mov r10, rsi
    r10 = v6783;

    // 0x14014ff8b: imul r10, r8
    r10 = t132;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6791;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t133;

    // 0x14014ff96: mov rcx, r10
    rcx = v6791;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t134;

    // 0x14014ff9d: shr rbx, cl
    rbx = t135;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6705;

    // 0x14014ffa3: xor rbx, r10
    rbx = t136;

    // 0x14014ffa6: imul rbx, r8
    rbx = t137;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t138;

    // 0x14014ffad: shl rax, 0x30
    rax = t139;

    // 0x14014ffb1: or rax, r9
    rax = t140;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t141;

    // 0x14014ffc9: neg rcx
    rcx = t142;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t143;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t144;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t145;

    // 0x14014fff8: imul rdx, rbx
    rdx = t146;

    // 0x140150003: sub r9, rdx
    r9 = t147;

    // 0x140150006: mov rdx, rax
    rdx = v6847;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t148;
    *(uint8_t*)0x7fff001fee4e = t149;
    *(uint8_t*)0x7fff001fee4d = t150;
    *(uint8_t*)0x7fff001fee4c = t151;
    *(uint8_t*)0x7fff001fee4b = t152;
    *(uint8_t*)0x7fff001fee4a = t153;
    *(uint8_t*)0x7fff001fee49 = t154;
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
    *(uint8_t*)0x7fff001fee77 = t155;
    *(uint8_t*)0x7fff001fee76 = t156;
    *(uint8_t*)0x7fff001fee75 = t157;
    *(uint8_t*)0x7fff001fee74 = t158;
    *(uint8_t*)0x7fff001fee73 = t159;
    *(uint8_t*)0x7fff001fee72 = t160;
    *(uint8_t*)0x7fff001fee71 = t161;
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
    *(uint8_t*)0x7fff001fee97 = t162;
    *(uint8_t*)0x7fff001fee96 = t163;
    *(uint8_t*)0x7fff001fee95 = t164;
    *(uint8_t*)0x7fff001fee94 = t165;
    *(uint8_t*)0x7fff001fee93 = t166;
    *(uint8_t*)0x7fff001fee92 = t167;
    *(uint8_t*)0x7fff001fee91 = t168;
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
    *(uint8_t*)0x7fff001feecf = t169;
    *(uint8_t*)0x7fff001feece = t170;
    *(uint8_t*)0x7fff001feecd = t171;
    *(uint8_t*)0x7fff001feecc = t172;
    *(uint8_t*)0x7fff001feecb = t173;
    *(uint8_t*)0x7fff001feeca = t174;
    *(uint8_t*)0x7fff001feec9 = t175;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001fef2f = t183;
    *(uint8_t*)0x7fff001fef2e = t184;
    *(uint8_t*)0x7fff001fef2d = t185;
    *(uint8_t*)0x7fff001fef2c = t186;
    *(uint8_t*)0x7fff001fef2b = t187;
    *(uint8_t*)0x7fff001fef2a = t188;
    *(uint8_t*)0x7fff001fef29 = t189;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t190;
    *(uint8_t*)0x7fff001fef3e = t191;
    *(uint8_t*)0x7fff001fef3d = t192;
    *(uint8_t*)0x7fff001fef3c = t193;
    *(uint8_t*)0x7fff001fef3b = t194;
    *(uint8_t*)0x7fff001fef3a = t195;
    *(uint8_t*)0x7fff001fef39 = t196;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t197;
    *(uint8_t*)0x7fff001fef46 = t198;
    *(uint8_t*)0x7fff001fef45 = t199;
    *(uint8_t*)0x7fff001fef44 = t200;
    *(uint8_t*)0x7fff001fef43 = t201;
    *(uint8_t*)0x7fff001fef42 = t202;
    *(uint8_t*)0x7fff001fef41 = t203;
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
    *(uint8_t*)0x7fff001fef67 = t204;
    *(uint8_t*)0x7fff001fef66 = t205;
    *(uint8_t*)0x7fff001fef65 = t206;
    *(uint8_t*)0x7fff001fef64 = t207;
    *(uint8_t*)0x7fff001fef63 = t208;
    *(uint8_t*)0x7fff001fef62 = t209;
    *(uint8_t*)0x7fff001fef61 = t210;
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
    *(uint8_t*)0x7fff001fef97 = t211;
    *(uint8_t*)0x7fff001fef96 = t212;
    *(uint8_t*)0x7fff001fef95 = t213;
    *(uint8_t*)0x7fff001fef94 = t214;
    *(uint8_t*)0x7fff001fef93 = t215;
    *(uint8_t*)0x7fff001fef92 = t216;
    *(uint8_t*)0x7fff001fef91 = t217;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t218;
    *(uint8_t*)0x7fff001fef9e = t219;
    *(uint8_t*)0x7fff001fef9d = t220;
    *(uint8_t*)0x7fff001fef9c = t221;
    *(uint8_t*)0x7fff001fef9b = t222;
    *(uint8_t*)0x7fff001fef9a = t223;
    *(uint8_t*)0x7fff001fef99 = t224;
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
    *(uint8_t*)0x7fff001fefb7 = t225;
    *(uint8_t*)0x7fff001fefb6 = t226;
    *(uint8_t*)0x7fff001fefb5 = t227;
    *(uint8_t*)0x7fff001fefb4 = t228;
    *(uint8_t*)0x7fff001fefb3 = t229;
    *(uint8_t*)0x7fff001fefb2 = t230;
    *(uint8_t*)0x7fff001fefb1 = t231;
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

    // 0x140487b93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f35de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f35ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e91426: push rbp
    *(uint8_t*)0x7fff001fee37 = t204;
    *(uint8_t*)0x7fff001fee36 = t205;
    *(uint8_t*)0x7fff001fee35 = t206;
    *(uint8_t*)0x7fff001fee34 = t207;
    *(uint8_t*)0x7fff001fee33 = t208;
    *(uint8_t*)0x7fff001fee32 = t209;
    *(uint8_t*)0x7fff001fee31 = t210;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e9144c: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141e91467: cmp r9, rax
    *(bytes<0>*)<sym> = 0x26abcc1c4b080c7b;

    // 0x141e9147a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x26abcc1c4b080c7c;

    // 0x141e914b1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdd333a6be790f585;

    // 0x141e914b4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e914c4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdd333a6be790f586;

    // 0x141e914f8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2925;

    // 0x141e91502: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2994;

    // 0x141e9155e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x141e91593: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x141e915c1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3228;

    // 0x141e915cf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x56;
    *(uint8_t*)0x7fff001fedd6 = 0xa1;
    *(uint8_t*)0x7fff001fedd5 = 0xf8;
    *(uint8_t*)0x7fff001fedd4 = 0x4;
    *(uint8_t*)0x7fff001fedd3 = 0xc9;
    *(uint8_t*)0x7fff001fedd2 = 0xbf;
    *(uint8_t*)0x7fff001fedd1 = 0xe9;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x141e915f3: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x141e91685: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e9168d: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e916d2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e916e6: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e916f2: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91729: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0xf5;
    *(uint8_t*)0x7fff001fed7d = 0x48;
    *(uint8_t*)0x7fff001fed7c = 0x43;
    *(uint8_t*)0x7fff001fed7b = 0x89;
    *(uint8_t*)0x7fff001fed7a = 0x9;
    *(uint8_t*)0x7fff001fed79 = 0x9f;
    *(uint64_t*)0x7fff001fed78 = v3742;

    // 0x141e917fb: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t232;
    *(uint8_t*)0x7fff001feda6 = t233;
    *(uint8_t*)0x7fff001feda5 = t234;
    *(uint8_t*)0x7fff001feda4 = t235;
    *(uint8_t*)0x7fff001feda3 = t236;
    *(uint8_t*)0x7fff001feda2 = t237;
    *(uint8_t*)0x7fff001feda1 = t238;
    *(uint64_t*)0x7fff001feda0 = v3824;

    // 0x141e91841: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t239;
    *(uint8_t*)0x7fff001fed86 = t240;
    *(uint8_t*)0x7fff001fed85 = t241;
    *(uint8_t*)0x7fff001fed84 = t242;
    *(uint8_t*)0x7fff001fed83 = t243;
    *(uint8_t*)0x7fff001fed82 = t244;
    *(uint8_t*)0x7fff001fed81 = t245;
    *(uint64_t*)0x7fff001fed80 = v4069;

    // 0x141e91898: cmp r11, rcx
    *(bytes<0>*)<sym> = t246;

    // 0x141e9189e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x75;
    *(uint8_t*)0x7fff001fedbe = 0xb0;
    *(uint8_t*)0x7fff001fedbd = 0xa5;
    *(uint8_t*)0x7fff001fedbc = 0xbe;
    *(uint8_t*)0x7fff001fedbb = 0x1e;
    *(uint8_t*)0x7fff001fedba = 0x7b;
    *(uint8_t*)0x7fff001fedb9 = 0xb;
    *(uint64_t*)0x7fff001fedb8 = v4188;

    // 0x141e918a6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t247;
    *(uint8_t*)0x7fff001fedfe = t248;
    *(uint8_t*)0x7fff001fedfd = t249;
    *(uint8_t*)0x7fff001fedfc = t250;
    *(uint8_t*)0x7fff001fedfb = t251;
    *(uint8_t*)0x7fff001fedfa = t252;
    *(uint8_t*)0x7fff001fedf9 = t253;
    *(uint64_t*)0x7fff001fedf8 = v4201;

    // 0x141e918ae: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t254;
    *(uint8_t*)0x7fff001fedf6 = t255;
    *(uint8_t*)0x7fff001fedf5 = t256;
    *(uint8_t*)0x7fff001fedf4 = t257;
    *(uint8_t*)0x7fff001fedf3 = t258;
    *(uint8_t*)0x7fff001fedf2 = t259;
    *(uint8_t*)0x7fff001fedf1 = t260;
    *(uint64_t*)0x7fff001fedf0 = v4214;

    // 0x141e918b9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t261;
    *(uint8_t*)0x7fff001fed8e = t262;
    *(uint8_t*)0x7fff001fed8d = t263;
    *(uint8_t*)0x7fff001fed8c = t264;
    *(uint8_t*)0x7fff001fed8b = t265;
    *(uint8_t*)0x7fff001fed8a = t266;
    *(uint8_t*)0x7fff001fed89 = t267;
    *(uint64_t*)0x7fff001fed88 = v4227;

    // 0x141e918ce: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t268;
    *(uint8_t*)0x7fff001fed9e = t269;
    *(uint8_t*)0x7fff001fed9d = t270;
    *(uint8_t*)0x7fff001fed9c = t271;
    *(uint8_t*)0x7fff001fed9b = t272;
    *(uint8_t*)0x7fff001fed9a = t273;
    *(uint8_t*)0x7fff001fed99 = t274;
    *(uint64_t*)0x7fff001fed98 = v4242;

    // 0x141e918dc: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t275;
    *(uint8_t*)0x7fff001fed96 = t276;
    *(uint8_t*)0x7fff001fed95 = t277;
    *(uint8_t*)0x7fff001fed94 = t278;
    *(uint8_t*)0x7fff001fed93 = t279;
    *(uint8_t*)0x7fff001fed92 = t280;
    *(uint8_t*)0x7fff001fed91 = t281;
    *(uint64_t*)0x7fff001fed90 = v4255;

    // 0x141e918f5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4272;

    // 0x141e91944: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3808;

    // 0x141e91948: and ebx, eax
    *(bytes<0>*)<sym> = t282;

    // 0x141e9194a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v4349;

    // 0x141e919ef: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4539;

    // 0x141e91a0d: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4287;

    // 0x141e91a3f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x80e23a3d12175d46;

    // 0x141e91a74: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4704;

    // 0x141e91b6d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5003;

    // 0x141e91bbe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1c359f4a8604d291;

    // 0x141e91c48: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v5284;

    // 0x141e91cb3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t297;
    *(uint8_t*)0x7fff001fedfe = t298;
    *(uint8_t*)0x7fff001fedfd = t299;
    *(uint8_t*)0x7fff001fedfc = t300;
    *(uint8_t*)0x7fff001fedfb = t301;
    *(uint8_t*)0x7fff001fedfa = t302;
    *(uint8_t*)0x7fff001fedf9 = t303;
    *(uint64_t*)0x7fff001fedf8 = v5467;

    // 0x141e91cce: and eax, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x141e91cd2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t305;
    *(uint8_t*)0x7fff001fee06 = t306;
    *(uint8_t*)0x7fff001fee05 = t307;
    *(uint8_t*)0x7fff001fee04 = t308;
    *(uint8_t*)0x7fff001fee03 = t309;
    *(uint8_t*)0x7fff001fee02 = t310;
    *(uint8_t*)0x7fff001fee01 = t311;
    *(uint64_t*)0x7fff001fee00 = v5517;

    // 0x141e91d18: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t312;
    *(uint8_t*)0x7fff001fedf6 = t313;
    *(uint8_t*)0x7fff001fedf5 = t314;
    *(uint8_t*)0x7fff001fedf4 = t315;
    *(uint8_t*)0x7fff001fedf3 = t316;
    *(uint8_t*)0x7fff001fedf2 = t317;
    *(uint8_t*)0x7fff001fedf1 = t318;
    *(uint64_t*)0x7fff001fedf0 = v5612;

    // 0x141e91d57: or edi, esi
    *(bytes<0>*)<sym> = t319;

    // 0x141e91d59: cmp rdx, rax
    *(bytes<0>*)<sym> = t320;

    // 0x141e91d5c: adc r15d, esi
    *(bytes<0>*)<sym> = t321;

    // 0x141e91d62: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5665;

    // 0x141e91d65: sbb r15d, edi
    *(bytes<0>*)<sym> = t322;

    // 0x141e91d72: or eax, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x141e91d75: lea r9d, [r14 + r8]
    *(bytes<0>*)<sym> = t323;

    // 0x141e91d7f: mov edx, r8d
    *(bytes<0>*)<sym> = t323;

    // 0x141e91d87: and edx, esi
    *(bytes<0>*)<sym> = t324;

    // 0x141e91d89: and ecx, esi
    *(bytes<0>*)<sym> = t325;

    // 0x141e91d95: mov edi, eax
    *(bytes<0>*)<sym> = t326;

    // 0x141e91d97: and edi, esi
    *(bytes<0>*)<sym> = t327;

    // 0x141e91da6: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t326;

    // 0x141e91daa: or eax, r11d
    *(bytes<0>*)<sym> = t326;

    // 0x141e91db0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91db8: cmp r9d, ecx
    *(bytes<0>*)<sym> = t328;

    // 0x141e91dc3: and edx, r10d
    *(bytes<0>*)<sym> = t329;

    // 0x141e91dc8: sub esi, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x141e91dca: and r10d, esi
    *(bytes<0>*)<sym> = t331;

    // 0x141e91ddf: or esi, r8d
    *(bytes<0>*)<sym> = t332;

    // 0x141e91de4: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91dee: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91e00: cmp r10d, edx
    *(bytes<0>*)<sym> = t333;

    // 0x141e91e0b: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t334;
    *(uint8_t*)0x7fff001fee46 = t335;
    *(uint8_t*)0x7fff001fee45 = t336;
    *(uint8_t*)0x7fff001fee44 = t337;
    *(uint8_t*)0x7fff001fee43 = t338;
    *(uint8_t*)0x7fff001fee42 = t339;
    *(uint8_t*)0x7fff001fee41 = t340;
    *(uint64_t*)0x7fff001fee40 = v6035;

    // 0x141e91e12: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v6048;

    // 0x141e91e1a: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v6061;

    // 0x141e91e21: add eax, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x141e91e23: neg eax
    *(bytes<0>*)<sym> = t356;

    // 0x141e91e27: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t357;

    // 0x141e91e2f: and edx, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x141e91e31: or edx, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x141e91e33: add edx, esi
    *(bytes<0>*)<sym> = t360;

    // 0x141e91e35: add r14d, r8d
    *(bytes<0>*)<sym> = t332;

    // 0x141e91e3b: sub r14d, edx
    *(bytes<0>*)<sym> = t361;

    // 0x141e91f3c: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v6437;

    // 0x141e91f59: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6474;

    // 0x141e91f6e: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
    *(uint64_t*)0x7fff001fefb0 = v6511;

    // 0x141e91f8b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t376;
    *(uint8_t*)0x7fff001fefde = t377;
    *(uint8_t*)0x7fff001fefdd = t378;
    *(uint8_t*)0x7fff001fefdc = t379;
    *(uint8_t*)0x7fff001fefdb = t380;
    *(uint8_t*)0x7fff001fefda = t381;
    *(uint8_t*)0x7fff001fefd9 = t382;
    *(uint64_t*)0x7fff001fefd8 = v6540;

    // 0x140411610: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x140411615;

    // 0x14041161d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x140411621;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t383;
    *(uint8_t*)0x7fff001feff6 = t384;
    *(uint8_t*)0x7fff001feff5 = t385;
    *(uint8_t*)0x7fff001feff4 = t386;
    *(uint8_t*)0x7fff001feff3 = t387;
    *(uint8_t*)0x7fff001feff2 = t388;
    *(uint8_t*)0x7fff001feff1 = t389;
    *(uint64_t*)0x7fff001feff0 = v6661;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t390;
    *(uint8_t*)0x7fff001fefee = t391;
    *(uint8_t*)0x7fff001fefed = t392;
    *(uint8_t*)0x7fff001fefec = t393;
    *(uint8_t*)0x7fff001fefeb = t394;
    *(uint8_t*)0x7fff001fefea = t395;
    *(uint8_t*)0x7fff001fefe9 = t396;
    *(uint64_t*)0x7fff001fefe8 = v6669;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t397;
    *(uint8_t*)0x7fff001fefe6 = t398;
    *(uint8_t*)0x7fff001fefe5 = t399;
    *(uint8_t*)0x7fff001fefe4 = t400;
    *(uint8_t*)0x7fff001fefe3 = t401;
    *(uint8_t*)0x7fff001fefe2 = t402;
    *(uint8_t*)0x7fff001fefe1 = t403;
    *(uint64_t*)0x7fff001fefe0 = v6701;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t404;
    *(uint8_t*)0x7fff001fefde = t405;
    *(uint8_t*)0x7fff001fefdd = t406;
    *(uint8_t*)0x7fff001fefdc = t407;
    *(uint8_t*)0x7fff001fefdb = t408;
    *(uint8_t*)0x7fff001fefda = t409;
    *(uint8_t*)0x7fff001fefd9 = t410;
    *(uint64_t*)0x7fff001fefd8 = v6699;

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
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;
```
