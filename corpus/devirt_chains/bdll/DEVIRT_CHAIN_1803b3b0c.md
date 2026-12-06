# Devirtualized pseudocode — chain bdll_1803b3b0c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b3b0c` |
| seed | `0xfb76f4a152b43d3` |
| insns_emulated | `3561` |
| expected_insns | `1008` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42d739e94c26fe5b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1008 |
| raw mem_writes | 6111 |
| stmts after lifting | 2363 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 773 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.22 |

## Final register state (meta.final_regs)

```
   rax = 0x147b018df2d3b29c
   rcx = 0x3f9383a5dca96691
   rdx = 0x4
   r12 = 0x0
   r13 = 0x321f26008c9f9817
   rsp = 0x7fff001fef48
   rip = 0x42d739e94c26fe5d
```

## CSE common sub-expressions

```
    t1 = (v3523 * v3390)
    t2 = (v3418 + v3548)
    t3 = zext<?>(v4048)
    t4 = zext<?>(v4053)
    t5 = (v4061 >> 0x1c)
    t6 = concat(0x0, ((v4079 == 1) ? 0x1 : 0x0))
    t7 = zext<?>(v4087)
    t8 = (v4096 << 0x1c)
    t9 = (v4054 | v4098)
   t10 = (v4112 >> 0x38)
   t11 = concat(extract<63:8>(v4088), ((v4126 == 1) ? 0x1 : 0x0))
   t12 = concat(0x0, (((v4079 == 1) ? 0x1 : 0x0) & ((v4126 == 1) ? 0x1 : 0x0)))
   t13 = concat(0x0, ((((v4079 == 1) ? 0x1 : 0x0) & ((v4126 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4114)))
   t14 = zext<?>(v4146)
   t15 = (v4147 << 0x38)
   t16 = (v4105 & v4156)
   t17 = (v4158 - v3608)
   t18 = (v4165 + v4149)
   t19 = (v4183 + v3608)
   t20 = (v4195 >> 0x2a)
   t21 = (0x8 + v3336)
   t22 = (v4217 & v4204)
   t23 = zext<?>(v4234)
   t24 = (v4235 << 0x2a)
   t25 = (v4219 - v4187)
   t26 = (v4250 + v4243)
   t27 = (v4204 & v4266)
   t28 = (v3336 >> 0x29)
   t29 = zext<?>(v4296)
   t30 = (v4297 << 0x29)
   t31 = (v4268 - v4187)
   t32 = (v4319 + v4312)
   t33 = (v4187 + v4277)
   t34 = (v4327 - v4277)
   t35 = (v4785 * v3351)
   t36 = (v4916 - v4902)
   t37 = (v4942 + v4940)
   t38 = (v6520 * v6522)
   t39 = (v6556 * v6522)
   t40 = (v6522 * v6536)
   t41 = (v6583 * v6575)
   t42 = (v6631 + v6639)
   t43 = -(v6643)
   t44 = (v6658 + v6562)
   t45 = (v6676 + v6631)
   t46 = (v6683 - v6643)
   t47 = (v6713 + v6705)
   t48 = (v6643 + v6544)
   t49 = (v6731 + v6748)
   t50 = (v6762 * v6764)
   t51 = (v6764 * v6778)
   t52 = (v6784 + v6822)
   t53 = (v6812 - v6822)
   t54 = (v6804 - v6822)
   t55 = (v6870 + v6854)
   t56 = (v6895 * v6575)
   t57 = (v6920 + v6602)
   t58 = (v6922 + v3788)
   t59 = (v6575 * v6906)
   t60 = -(v6620)
   t61 = (v6942 + v6938)
   t62 = (v6602 + v3336)
   t63 = (v6912 + v6620)
   t64 = (v6930 - v6620)
   t65 = (v6958 - v6620)
   t66 = (v6966 + v6990)
   t67 = (v6950 - v6990)
   t68 = (v6982 - v6990)
   t69 = (v7038 + v7022)
   t70 = (v7102 * v7109)
   t71 = (v7135 + v7133)
   t72 = (v7109 * v7119)
   t73 = -(v7145)
   t74 = (v7157 + v7153)
   t75 = (v7173 - v7145)
   t76 = (v7145 + v7125)
   t77 = (v7205 - v7225)
   t78 = (v7213 + v7225)
   t79 = -(v7133)
   t80 = (v7275 + v7133)
   t81 = concat(extract<63:8>(v7333), 0x1)
   t82 = concat(extract<63:8>(v7333), 0x0)
   t83 = (v8052 * v8050)
   t84 = (v8058 >> 0x20)
   t85 = (v8067 >> 0x3c)
   t86 = (v8060 >> (zext<64>(extract<7:0>(v8069)) & 0x3f))
   t87 = (v8054 ^ v8076)
   t88 = (v8116 * v8050)
   t89 = (v8123 ^ v7890)
   t90 = (v8178 * v8127)
   t91 = (v8195 ^ v8180)
   t92 = zext<?>(v8206)
   t93 = (v8216 * v8127)
   t94 = (v8222 ^ v8218)
   t95 = (((v8250 | v8254) == 1) ? v8168 : v8240)
   t96 = (((~(v8271) & ~(v8275)) == 1) ? v8224 : v8267)
   t97 = (v8279 * v8127)
   t98 = (v8285 ^ v7890)
   t99 = (v8298 ^ v8281)
  t100 = (v8312 * v8127)
  t101 = (v8318 - v8314)
  t102 = extract<63:56>(v2059)
  t103 = extract<55:48>(v2059)
  t104 = extract<47:40>(v2059)
  t105 = extract<39:32>(v2059)
  t106 = extract<31:24>(v2059)
  t107 = extract<23:16>(v2059)
  t108 = extract<15:8>(v2059)
  t109 = extract<63:56>(v2050)
  t110 = extract<55:48>(v2050)
  t111 = extract<47:40>(v2050)
  t112 = extract<39:32>(v2050)
  t113 = extract<31:24>(v2050)
  t114 = extract<23:16>(v2050)
  t115 = extract<15:8>(v2050)
  t116 = extract<63:56>(v2056)
  t117 = extract<55:48>(v2056)
  t118 = extract<47:40>(v2056)
  t119 = extract<39:32>(v2056)
  t120 = extract<31:24>(v2056)
  t121 = extract<23:16>(v2056)
  t122 = extract<15:8>(v2056)
  t123 = extract<63:56>(v2048)
  t124 = extract<55:48>(v2048)
  t125 = extract<47:40>(v2048)
  t126 = extract<39:32>(v2048)
  t127 = extract<31:24>(v2048)
  t128 = extract<23:16>(v2048)
  t129 = extract<15:8>(v2048)
  t130 = extract<63:56>(v2049)
  t131 = extract<55:48>(v2049)
  t132 = extract<47:40>(v2049)
  t133 = extract<39:32>(v2049)
  t134 = extract<31:24>(v2049)
  t135 = extract<23:16>(v2049)
  t136 = extract<15:8>(v2049)
  t137 = extract<63:56>(v2055)
  t138 = extract<55:48>(v2055)
  t139 = extract<47:40>(v2055)
  t140 = extract<39:32>(v2055)
  t141 = extract<31:24>(v2055)
  t142 = extract<23:16>(v2055)
  t143 = extract<15:8>(v2055)
  t144 = extract<63:56>(v2054)
  t145 = extract<55:48>(v2054)
  t146 = extract<47:40>(v2054)
  t147 = extract<39:32>(v2054)
  t148 = extract<31:24>(v2054)
  t149 = extract<23:16>(v2054)
  t150 = extract<15:8>(v2054)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2247)
  t159 = extract<55:48>(v2247)
  t160 = extract<47:40>(v2247)
  t161 = extract<39:32>(v2247)
  t162 = extract<31:24>(v2247)
  t163 = extract<23:16>(v2247)
  t164 = extract<15:8>(v2247)
  t165 = extract<63:56>(v2058)
  t166 = extract<55:48>(v2058)
  t167 = extract<47:40>(v2058)
  t168 = extract<39:32>(v2058)
  t169 = extract<31:24>(v2058)
  t170 = extract<23:16>(v2058)
  t171 = extract<15:8>(v2058)
  t172 = extract<63:56>(v2053)
  t173 = extract<55:48>(v2053)
  t174 = extract<47:40>(v2053)
  t175 = extract<39:32>(v2053)
  t176 = extract<31:24>(v2053)
  t177 = extract<23:16>(v2053)
  t178 = extract<15:8>(v2053)
  t179 = extract<63:56>(v2057)
  t180 = extract<55:48>(v2057)
  t181 = extract<47:40>(v2057)
  t182 = extract<39:32>(v2057)
  t183 = extract<31:24>(v2057)
  t184 = extract<23:16>(v2057)
  t185 = extract<15:8>(v2057)
  t186 = extract<63:56>(v3338)
  t187 = extract<55:48>(v3338)
  t188 = extract<47:40>(v3338)
  t189 = extract<39:32>(v3338)
  t190 = extract<31:24>(v3338)
  t191 = extract<23:16>(v3338)
  t192 = extract<15:8>(v3338)
  t193 = extract<63:56>(v3351)
  t194 = extract<55:48>(v3351)
  t195 = extract<47:40>(v3351)
  t196 = extract<39:32>(v3351)
  t197 = extract<31:24>(v3351)
  t198 = extract<23:16>(v3351)
  t199 = extract<15:8>(v3351)
  t200 = extract<63:56>(v3364)
  t201 = extract<55:48>(v3364)
  t202 = extract<47:40>(v3364)
  t203 = extract<39:32>(v3364)
  t204 = extract<31:24>(v3364)
  t205 = extract<23:16>(v3364)
  t206 = extract<15:8>(v3364)
  t207 = extract<63:56>(v3377)
  t208 = extract<55:48>(v3377)
  t209 = extract<47:40>(v3377)
  t210 = extract<39:32>(v3377)
  t211 = extract<31:24>(v3377)
  t212 = extract<23:16>(v3377)
  t213 = extract<15:8>(v3377)
  t214 = extract<63:56>(v3392)
  t215 = extract<55:48>(v3392)
  t216 = extract<47:40>(v3392)
  t217 = extract<39:32>(v3392)
  t218 = extract<31:24>(v3392)
  t219 = extract<23:16>(v3392)
  t220 = extract<15:8>(v3392)
  t221 = extract<63:56>(v3405)
  t222 = extract<55:48>(v3405)
  t223 = extract<47:40>(v3405)
  t224 = extract<39:32>(v3405)
  t225 = extract<31:24>(v3405)
  t226 = extract<23:16>(v3405)
  t227 = extract<15:8>(v3405)
  t228 = extract<63:56>(v3390)
  t229 = extract<55:48>(v3390)
  t230 = extract<47:40>(v3390)
  t231 = extract<39:32>(v3390)
  t232 = extract<31:24>(v3390)
  t233 = extract<23:16>(v3390)
  t234 = extract<15:8>(v3390)
  t235 = extract<63:56>(v3548)
  t236 = extract<55:48>(v3548)
  t237 = extract<47:40>(v3548)
  t238 = extract<39:32>(v3548)
  t239 = extract<31:24>(v3548)
  t240 = extract<23:16>(v3548)
  t241 = extract<15:8>(v3548)
  t242 = extract<63:56>(v3567)
  t243 = extract<55:48>(v3567)
  t244 = extract<47:40>(v3567)
  t245 = extract<39:32>(v3567)
  t246 = extract<31:24>(v3567)
  t247 = extract<23:16>(v3567)
  t248 = extract<15:8>(v3567)
  t249 = extract<31:0>((0x8 + v3336))
  t250 = (v4048 & 0xfffffff)
  t251 = (v4053 - 0x8)
  t252 = (extract<31:0>(v4063) + extract<31:0>(v4085))
  t253 = (v4087 & 0xfffffff)
  t254 = ((((v4079 == 1) ? 0x1 : 0x0) & ((v4126 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4114))
  t255 = zext<?>(v4145)
  t256 = extract<63:56>(v3336)
  t257 = extract<55:48>(v3336)
  t258 = extract<47:40>(v3336)
  t259 = extract<39:32>(v3336)
  t260 = extract<31:24>(v3336)
  t261 = extract<23:16>(v3336)
  t262 = extract<15:8>(v3336)
  t263 = (v4219 - 0x8)
  t264 = (extract<31:0>(v4197) + zext<?>(v4228))
  t265 = (v4268 - 0x8)
  t266 = (extract<31:0>(v4281) + zext<?>(v4290))
  t267 = extract<63:56>(v4335)
  t268 = extract<55:48>(v4335)
  t269 = extract<47:40>(v4335)
  t270 = extract<39:32>(v4335)
  t271 = extract<31:24>(v4335)
  t272 = extract<23:16>(v4335)
  t273 = extract<15:8>(v4335)
  t274 = extract<63:56>(v4793)
  t275 = extract<55:48>(v4793)
  t276 = extract<47:40>(v4793)
  t277 = extract<39:32>(v4793)
  t278 = extract<31:24>(v4793)
  t279 = extract<23:16>(v4793)
  t280 = extract<15:8>(v4793)
  t281 = extract<63:56>(v4986)
  t282 = extract<55:48>(v4986)
  t283 = extract<47:40>(v4986)
  t284 = extract<39:32>(v4986)
  t285 = extract<31:24>(v4986)
  t286 = extract<23:16>(v4986)
  t287 = extract<15:8>(v4986)
  t288 = extract<63:56>(v6283)
  t289 = extract<55:48>(v6283)
  t290 = extract<47:40>(v6283)
  t291 = extract<39:32>(v6283)
  t292 = extract<31:24>(v6283)
  t293 = extract<23:16>(v6283)
  t294 = extract<15:8>(v6283)
  t295 = extract<63:56>(v6874)
  t296 = extract<55:48>(v6874)
  t297 = extract<47:40>(v6874)
  t298 = extract<39:32>(v6874)
  t299 = extract<31:24>(v6874)
  t300 = extract<23:16>(v6874)
  t301 = extract<15:8>(v6874)
  t302 = extract<63:56>(v6752)
  t303 = extract<55:48>(v6752)
  t304 = extract<47:40>(v6752)
  t305 = extract<39:32>(v6752)
  t306 = extract<31:24>(v6752)
  t307 = extract<23:16>(v6752)
  t308 = extract<15:8>(v6752)
  t309 = extract<63:56>(v7333)
  t310 = extract<55:48>(v7333)
  t311 = extract<47:40>(v7333)
  t312 = extract<39:32>(v7333)
  t313 = extract<31:24>(v7333)
  t314 = extract<23:16>(v7333)
  t315 = extract<15:8>(v7333)
  t316 = extract<63:56>(v7042)
  t317 = extract<55:48>(v7042)
  t318 = extract<47:40>(v7042)
  t319 = extract<39:32>(v7042)
  t320 = extract<31:24>(v7042)
  t321 = extract<23:16>(v7042)
  t322 = extract<15:8>(v7042)
  t323 = extract<63:56>(v7259)
  t324 = extract<55:48>(v7259)
  t325 = extract<47:40>(v7259)
  t326 = extract<39:32>(v7259)
  t327 = extract<31:24>(v7259)
  t328 = extract<23:16>(v7259)
  t329 = extract<15:8>(v7259)
  t330 = extract<63:56>(v7251)
  t331 = extract<55:48>(v7251)
  t332 = extract<47:40>(v7251)
  t333 = extract<39:32>(v7251)
  t334 = extract<31:24>(v7251)
  t335 = extract<23:16>(v7251)
  t336 = extract<15:8>(v7251)
  t337 = extract<63:56>(v7287)
  t338 = extract<55:48>(v7287)
  t339 = extract<47:40>(v7287)
  t340 = extract<39:32>(v7287)
  t341 = extract<31:24>(v7287)
  t342 = extract<23:16>(v7287)
  t343 = extract<15:8>(v7287)
  t344 = extract<63:56>(v7884)
  t345 = extract<55:48>(v7884)
  t346 = extract<47:40>(v7884)
  t347 = extract<39:32>(v7884)
  t348 = extract<31:24>(v7884)
  t349 = extract<23:16>(v7884)
  t350 = extract<15:8>(v7884)
  t351 = extract<63:56>(v7888)
  t352 = extract<55:48>(v7888)
  t353 = extract<47:40>(v7888)
  t354 = extract<39:32>(v7888)
  t355 = extract<31:24>(v7888)
  t356 = extract<23:16>(v7888)
  t357 = extract<15:8>(v7888)
  t358 = extract<63:56>(v7908)
  t359 = extract<55:48>(v7908)
  t360 = extract<47:40>(v7908)
  t361 = extract<39:32>(v7908)
  t362 = extract<31:24>(v7908)
  t363 = extract<23:16>(v7908)
  t364 = extract<15:8>(v7908)
  t365 = extract<63:56>(v7904)
  t366 = extract<55:48>(v7904)
  t367 = extract<47:40>(v7904)
  t368 = extract<39:32>(v7904)
  t369 = extract<31:24>(v7904)
  t370 = extract<23:16>(v7904)
  t371 = extract<15:8>(v7904)
  t372 = extract<63:56>(v7862)
  t373 = extract<55:48>(v7862)
  t374 = extract<47:40>(v7862)
  t375 = extract<39:32>(v7862)
  t376 = extract<31:24>(v7862)
  t377 = extract<23:16>(v7862)
  t378 = extract<15:8>(v7862)
  t379 = extract<63:56>(v7918)
  t380 = extract<55:48>(v7918)
  t381 = extract<47:40>(v7918)
  t382 = extract<39:32>(v7918)
  t383 = extract<31:24>(v7918)
  t384 = extract<23:16>(v7918)
  t385 = extract<15:8>(v7918)
  t386 = extract<63:56>(v7896)
  t387 = extract<55:48>(v7896)
  t388 = extract<47:40>(v7896)
  t389 = extract<39:32>(v7896)
  t390 = extract<31:24>(v7896)
  t391 = extract<23:16>(v7896)
  t392 = extract<15:8>(v7896)
  t393 = extract<63:56>(v8046)
  t394 = extract<55:48>(v8046)
  t395 = extract<47:40>(v8046)
  t396 = extract<39:32>(v8046)
  t397 = extract<31:24>(v8046)
  t398 = extract<23:16>(v8046)
  t399 = extract<15:8>(v8046)
  t400 = extract<63:56>(v8091)
  t401 = extract<55:48>(v8091)
  t402 = extract<47:40>(v8091)
  t403 = extract<39:32>(v8091)
  t404 = extract<31:24>(v8091)
  t405 = extract<23:16>(v8091)
  t406 = extract<15:8>(v8091)
  t407 = extract<31:0>(v8197)
  t408 = -(v8168)
  t409 = extract<63:56>(v8168)
  t410 = extract<55:48>(v8168)
  t411 = extract<47:40>(v8168)
  t412 = extract<39:32>(v8168)
  t413 = extract<31:24>(v8168)
  t414 = extract<23:16>(v8168)
  t415 = extract<15:8>(v8168)
  t416 = -(v8233)
  t417 = extract<63:56>(v7890)
  t418 = extract<55:48>(v7890)
  t419 = extract<47:40>(v7890)
  t420 = extract<39:32>(v7890)
  t421 = extract<31:24>(v7890)
  t422 = extract<23:16>(v7890)
  t423 = extract<15:8>(v7890)
  t424 = extract<7:0>(v8314)
  t425 = (0x2 * extract<7:0>(v8314))
  t426 = (0x3 * extract<7:0>(v8314))
  t427 = (0x4 * extract<7:0>(v8314))
  t428 = (0x5 * extract<7:0>(v8314))
  t429 = (0x6 * extract<7:0>(v8314))
  t430 = (0x7 * extract<7:0>(v8314))
  t431 = (0x8 * extract<7:0>(v8314))
  t432 = (0x9 * extract<7:0>(v8314))
  t433 = (0xa * extract<7:0>(v8314))
  t434 = (0xb * extract<7:0>(v8314))
  t435 = (0xc * extract<7:0>(v8314))
  t436 = (0xd * extract<7:0>(v8314))
  t437 = (0xe * extract<7:0>(v8314))
  t438 = (0xf * extract<7:0>(v8314))
  t439 = (0x10 * extract<7:0>(v8314))
  t440 = (0x11 * extract<7:0>(v8314))
  t441 = (0x12 * extract<7:0>(v8314))
  t442 = (0x13 * extract<7:0>(v8314))
  t443 = (0x14 * extract<7:0>(v8314))
  t444 = (0x15 * extract<7:0>(v8314))
  t445 = (0x16 * extract<7:0>(v8314))
  t446 = (0x17 * extract<7:0>(v8314))
  t447 = (0x18 * extract<7:0>(v8314))
  t448 = (0x19 * extract<7:0>(v8314))
  t449 = (0x1a * extract<7:0>(v8314))
  t450 = (0x1b * extract<7:0>(v8314))
  t451 = (0x1c * extract<7:0>(v8314))
  t452 = (0x1d * extract<7:0>(v8314))
  t453 = (0x1e * extract<7:0>(v8314))
  t454 = (0x1f * extract<7:0>(v8314))
  t455 = (0x20 * extract<7:0>(v8314))
  t456 = (0x21 * extract<7:0>(v8314))
  t457 = (0x22 * extract<7:0>(v8314))
  t458 = (0x23 * extract<7:0>(v8314))
  t459 = (0x24 * extract<7:0>(v8314))
  t460 = (0x25 * extract<7:0>(v8314))
  t461 = (0x26 * extract<7:0>(v8314))
  t462 = (0x27 * extract<7:0>(v8314))
  t463 = (0x28 * extract<7:0>(v8314))
  t464 = (0x29 * extract<7:0>(v8314))
  t465 = (0x2a * extract<7:0>(v8314))
  t466 = (0x2b * extract<7:0>(v8314))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bd946a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816783fc: mov rbp, rsp
    rbp = v2770;

    // 0x181678406: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18167840e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18167846f: mov rdi, rdx
    rdi = v2891;

    // 0x18167848a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816784a8: mov r13, rdi
    r13 = v2893;

    // 0x1816784ae: imul rax, rcx
    rax = v2836;

    // 0x1816784bc: mov r8, rdx
    r8 = v2925;

    // 0x1816784bf: mov r9, rdx
    r9 = v2925;

    // 0x1816784c2: xor r8, rdi
    r8 = v2958;

    // 0x1816784c9: mov rcx, r8
    rcx = v2971;

    // 0x1816784d0: mov rdx, r8
    rdx = v2971;

    // 0x1816784ee: mov rdi, r9
    rdi = v2962;

    // 0x1816784f1: xor rdi, rsi
    rdi = v3019;

    // 0x1816784f8: mov rcx, rdi
    rcx = v3030;

    // 0x1816784ff: mov r8, rdi
    r8 = v3030;

    // 0x18167852a: mov r8, r9
    r8 = v2962;

    // 0x18167852d: mov r10, r9
    r10 = v2962;

    // 0x181678537: xor r8, rsi
    r8 = v3086;

    // 0x18167853e: mov rcx, r8
    rcx = v3110;

    // 0x181678545: mov r9, r8
    r9 = v3110;

    // 0x18167857d: mov r8, r10
    r8 = v3090;

    // 0x181678580: xor r8, rdi
    r8 = v3193;

    // 0x181678587: mov rcx, r8
    rcx = v3204;

    // 0x18167858e: mov r9, r8
    r9 = v3204;

    // 0x1816785b9: mov rsi, rcx
    rsi = v3265;

    // 0x1816785ca: mov r8, rsi
    r8 = v3272;

    // 0x1816785d8: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1816785e4: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1816785ef: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1816785f4: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181678600: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x181678609: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181678618: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x181678627: mov rbx, qword ptr [r12 + 0xc8]
    rbx = v2051;

    // 0x18167862f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18167863e: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181678671: mov rdx, r11
    rdx = v2792;

    // 0x1816786a8: mov r11, r8
    r11 = v3280;

    // 0x1816786cb: imul r8, rbx
    r8 = t1;

    // 0x1816786d9: mov rdi, r11
    rdi = v3506;

    // 0x1816786e7: add r8, rdi
    r8 = v3525;

    // 0x1816786f1: add r9, r8
    r9 = t2;

    // 0x1816786fb: imul rcx, r14
    rcx = v3466;

    // 0x1816786ff: mov rdi, rdx
    rdi = v3448;

    // 0x181678708: mov r9, rax
    r9 = v3446;

    // 0x181678712: imul rsi, r13
    rsi = v3610;

    // 0x18167873a: mov rax, r15
    rax = v2794;

    // 0x181678750: imul rsi, r12
    rsi = v3689;

    // 0x181678758: mov rsi, rdi
    rsi = v3701;

    // 0x181678763: mov r15, rdi
    r15 = v3701;

    // 0x181678781: add rcx, rsi
    rcx = v3748;

    // 0x18167878e: mov rdi, rax
    rdi = v3669;

    // 0x1816787ca: imul rcx, r12
    rcx = v3756;

    // 0x1816787d2: mov rcx, r15
    rcx = v3714;

    // 0x1816787d8: imul rcx, r12
    rcx = v3845;

    // 0x1816787e4: imul rcx, r13
    rcx = v3859;

    // 0x1816787f2: imul r14, r12
    r14 = v3867;

    // 0x1816787fb: mov r13, r8
    r13 = v3841;

    // 0x18167884e: mov rax, r15
    rax = v3714;

    // 0x181678851: lea r15d, [r10 + 8]
    r15 = t3;

    // 0x18167885a: and r15d, edi
    r15 = t4;

    // 0x18167885d: mov rsi, r10
    rsi = v3336;

    // 0x181678860: shr rsi, 0x1c
    rsi = t5;

    // 0x18167886a: setb bl
    rbx = t6;

    // 0x18167886d: add esi, ebx
    rsi = t7;

    // 0x18167886f: mov r8, rsi
    r8 = v4088;

    // 0x181678872: shl r8, 0x1c
    r8 = t8;

    // 0x181678876: or r15, r8
    r15 = t9;

    // 0x181678879: mov r8, r10
    r8 = v3336;

    // 0x18167887c: shr r8, 0x38
    r8 = t10;

    // 0x181678886: sete sil
    rsi = t11;

    // 0x18167888a: and bl, sil
    rbx = t12;

    // 0x18167888d: add bl, r8b
    rbx = t13;

    // 0x181678890: movzx esi, bl
    rsi = t14;

    // 0x181678893: shl rsi, 0x38
    rsi = t15;

    // 0x1816788a1: and r15, r8
    r15 = t16;

    // 0x1816788a4: sub r15, r9
    r15 = t17;

    // 0x1816788a7: add r15, rsi
    r15 = t18;

    // 0x1816788aa: mov r13, qword ptr [rbp - 0x18]
    r13 = v2912;

    // 0x1816788ae: imul r15, r13
    r15 = v4173;

    // 0x1816788b2: add r15, r9
    r15 = t19;

    // 0x1816788b5: mov rbx, r10
    rbx = v3336;

    // 0x1816788b8: shr rbx, 0x2a
    rbx = t20;

    // 0x1816788bc: lea rsi, [r10 + 8]
    rsi = t21;

    // 0x1816788ce: and r8, rsi
    r8 = t22;

    // 0x1816788d5: adc ebx, 0
    rbx = t23;

    // 0x1816788d8: shl rbx, 0x2a
    rbx = t24;

    // 0x1816788dc: sub r8, r15
    r8 = t25;

    // 0x1816788df: add r8, rbx
    r8 = t26;

    // 0x1816788ec: and rsi, r9
    rsi = t27;

    // 0x1816788ef: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2950;

    // 0x1816788f3: imul r8, rbx
    r8 = v4258;

    // 0x1816788f7: shr r10, 0x29
    r10 = t28;

    // 0x1816788ff: adc r10d, 0
    r10 = t29;

    // 0x181678907: shl r10, 0x29
    r10 = t30;

    // 0x18167890b: sub rsi, r15
    rsi = t31;

    // 0x18167890e: add rsi, r10
    rsi = t32;

    // 0x181678911: lea rcx, [r15 + r8]
    rcx = t33;

    // 0x181678919: sub rsi, r8
    rsi = t34;

    // 0x181678926: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3669;

    // 0x18167893d: imul r9, r13
    r9 = v4377;

    // 0x18167897e: imul r11, rbx
    r11 = v4416;

    // 0x1816789a0: imul rsi, r12
    rsi = v4348;

    // 0x1816789a4: imul rdx, r12
    rdx = v4492;

    // 0x1816789af: mov rdx, rax
    rdx = v4046;

    // 0x1816789b5: mov rax, qword ptr [rbp - 0x38]
    rax = v3422;

    // 0x1816789bf: mov r13, rax
    r13 = v4534;

    // 0x1816789cb: mov r15, rdx
    r15 = v4530;

    // 0x1816789ce: mov r9, rdx
    r9 = v4530;

    // 0x1816789d9: mov r14, rax
    r14 = v4534;

    // 0x181678a03: or r10, r8
    r10 = v4662;

    // 0x181678a0d: mov r8, r13
    r8 = v4546;

    // 0x181678a58: imul r15, qword ptr [rbp - 0x80]
    r15 = t35;

    // 0x181678a5d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4335;

    // 0x181678a61: add r15, qword ptr [rsi + rcx]
    r15 = v4787;

    // 0x181678a8e: or r10, rax
    r10 = v4865;

    // 0x181678a98: mov rax, qword ptr [rbp - 0x40]
    rax = v3405;

    // 0x181678a9c: sub rax, r10
    rax = v4890;

    // 0x181678a9f: mov r15, qword ptr [rbp - 0x20]
    r15 = v2950;

    // 0x181678aa3: imul rax, r15
    rax = v4892;

    // 0x181678aa7: mov r14, qword ptr [rbp - 0x10]
    r14 = v3818;

    // 0x181678ab2: sub r14, r10
    r14 = v4908;

    // 0x181678ab5: sub r14, rax
    r14 = t36;

    // 0x181678ab8: add rax, r10
    rax = v4902;

    // 0x181678abb: mov rdi, rax
    rdi = v4932;

    // 0x181678abe: imul r14, qword ptr [rbp - 0x30]
    r14 = v4924;

    // 0x181678acd: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2962;

    // 0x181678ad4: xor rsi, rax
    rsi = v4946;

    // 0x181678adb: mov rcx, rsi
    rcx = v4957;

    // 0x181678ae2: mov rdx, rsi
    rdx = v4957;

    // 0x181678aec: add r14, rdi
    r14 = t37;

    // 0x181678afe: mov r10, rdx
    r10 = v5016;

    // 0x181678b12: mov rdi, r13
    rdi = v4546;

    // 0x181678b15: xor rdi, rsi
    rdi = v5036;

    // 0x181678b1c: mov rcx, rdi
    rcx = v5047;

    // 0x181678b23: mov rdx, rdi
    rdx = v5047;

    // 0x181678b37: mov r9, r13
    r9 = v4546;

    // 0x181678b3a: mov r11, r13
    r11 = v4546;

    // 0x181678b3d: xor r9, r8
    r9 = v5076;

    // 0x181678b44: mov rcx, r9
    rcx = v5089;

    // 0x181678b4b: mov rax, r9
    rax = v5089;

    // 0x181678b7d: mov rsi, r13
    rsi = v4546;

    // 0x181678b80: xor rsi, rdx
    rsi = v5156;

    // 0x181678b87: mov rcx, rsi
    rcx = v5167;

    // 0x181678b8e: mov r8, rsi
    r8 = v5167;

    // 0x181678baf: mov r8, rcx
    r8 = v5216;

    // 0x181678bc4: mov r13, qword ptr [rbp - 0x60]
    r13 = v3669;

    // 0x181678bd4: mov r10, qword ptr [rbp - 0x18]
    r10 = v2912;

    // 0x181678be9: sub rdx, rsi
    rdx = v5276;

    // 0x181678bec: imul rdx, rcx
    rdx = v5278;

    // 0x181678c07: mov r8, r11
    r8 = v5080;

    // 0x181678c0a: xor r8, rdi
    r8 = v5310;

    // 0x181678c11: mov rcx, r8
    rcx = v5321;

    // 0x181678c18: mov r9, r8
    r9 = v5321;

    // 0x181678c29: mov rcx, r10
    rcx = v5256;

    // 0x181678c53: mov r10, rdi
    r10 = v5403;

    // 0x181678c64: mov r8, r11
    r8 = v5080;

    // 0x181678c67: xor r8, rdi
    r8 = v5423;

    // 0x181678c6e: mov rcx, r8
    rcx = v5434;

    // 0x181678c75: mov r9, r8
    r9 = v5434;

    // 0x181678c89: add rdx, rsi
    rdx = v5286;

    // 0x181678ca0: add rbx, rdx
    rbx = v5481;

    // 0x181678cad: mov r9, qword ptr [rbp - 0x70]
    r9 = v4530;

    // 0x181678cb1: mov rsi, r9
    rsi = v5521;

    // 0x181678cb4: xor rsi, rdx
    rsi = v5519;

    // 0x181678cbb: mov rcx, rsi
    rcx = v5532;

    // 0x181678cc2: mov rax, rsi
    rax = v5532;

    // 0x181678cd6: mov r8, r9
    r8 = v5521;

    // 0x181678cd9: mov r10, r9
    r10 = v5521;

    // 0x181678cdc: xor r8, rdi
    r8 = v5561;

    // 0x181678ce3: mov rcx, r8
    rcx = v5574;

    // 0x181678cea: mov r9, r8
    r9 = v5574;

    // 0x181678d1c: mov rdi, r10
    rdi = v5565;

    // 0x181678d1f: xor rdi, rsi
    rdi = v5641;

    // 0x181678d26: mov rcx, rdi
    rcx = v5652;

    // 0x181678d2d: mov r8, rdi
    r8 = v5652;

    // 0x181678d51: mov r9, r15
    r9 = v4900;

    // 0x181678d6c: imul rdi, rsi
    rdi = v5721;

    // 0x181678d70: mov r14, rdi
    r14 = v5742;

    // 0x181678d83: mov rdi, r10
    rdi = v5565;

    // 0x181678d86: xor rdi, rsi
    rdi = v5757;

    // 0x181678d8d: mov rcx, rdi
    rcx = v5768;

    // 0x181678d94: mov r8, rdi
    r8 = v5768;

    // 0x181678dbe: mov r9, rsi
    r9 = v5839;

    // 0x181678dcb: mov rdi, r10
    rdi = v5565;

    // 0x181678dce: xor rdi, rsi
    rdi = v5843;

    // 0x181678dd5: mov rcx, rdi
    rcx = v5854;

    // 0x181678ddc: mov r8, rdi
    r8 = v5854;

    // 0x181678dec: mov r11, r9
    r11 = v5885;

    // 0x181678e04: mov rax, r8
    rax = v5916;

    // 0x181678e1e: mov r10, qword ptr [rbp - 0x58]
    r10 = v3889;

    // 0x181678e22: mov rsi, r10
    rsi = v5965;

    // 0x181678e25: xor rsi, rdx
    rsi = v5963;

    // 0x181678e2c: mov rcx, rsi
    rcx = v5976;

    // 0x181678e33: mov rdi, rsi
    rdi = v5976;

    // 0x181678e5b: mov rsi, r10
    rsi = v5965;

    // 0x181678e5e: xor rsi, rdx
    rsi = v6026;

    // 0x181678e65: mov rcx, rsi
    rcx = v6037;

    // 0x181678e6c: mov rax, rsi
    rax = v6037;

    // 0x181678e81: mov r12, qword ptr [rbp - 0x30]
    r12 = v3658;

    // 0x181678e8b: lea rdx, [r14 + r9]
    rdx = v5746;

    // 0x181678ea6: imul r8, rcx
    r8 = v6104;

    // 0x181678eca: mov r11, r10
    r11 = v5965;

    // 0x181678ecd: xor r11, rdi
    r11 = v6155;

    // 0x181678ed4: mov rcx, r11
    rcx = v6166;

    // 0x181678edb: mov r15, r11
    r15 = v6166;

    // 0x181678ee2: shr r15, cl
    r15 = v6181;

    // 0x181678f0f: mov r12, r10
    r12 = v5965;

    // 0x181678f12: xor r12, r11
    r12 = v6239;

    // 0x181678f19: mov rcx, r12
    rcx = v6250;

    // 0x181678f20: mov r15, r12
    r15 = v6250;

    // 0x181678f2a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4463;

    // 0x181678f31: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4515;

    // 0x181678f38: mov r14, qword ptr [rbp - 0x10]
    r14 = v4986;

    // 0x181678f69: xor r10, r15
    r10 = v6333;

    // 0x181678f70: mov rcx, r10
    rcx = v6342;

    // 0x181678f73: mov r11, r10
    r11 = v6342;

    // 0x181678f99: mov rax, r10
    rax = v6407;

    // 0x181678fa6: sub rax, r9
    rax = v6435;

    // 0x181678fd4: add rax, rcx
    rax = v6487;

    // 0x181678fe9: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3338;

    // 0x181678ff0: imul rdx, r15
    rdx = t38;

    // 0x181678ff4: mov r9, qword ptr [rbp - 0x50]
    r9 = v3272;

    // 0x181678ff8: mov rbx, r9
    rbx = v6528;

    // 0x181679009: mov rax, rbx
    rax = v6532;

    // 0x181679010: add rax, rdx
    rax = v6524;

    // 0x18167901b: imul rdi, r15
    rdi = t39;

    // 0x18167901f: imul r15, rsi
    r15 = t40;

    // 0x181679023: mov r14, qword ptr [rbp - 0x40]
    r14 = v5403;

    // 0x181679027: or r14, qword ptr [rbp - 0x48]
    r14 = v5258;

    // 0x18167902b: mov r12, qword ptr [rbp - 0x100]
    r12 = v3364;

    // 0x181679043: imul rdx, r12
    rdx = t41;

    // 0x181679051: mov r10, r9
    r10 = v6577;

    // 0x181679058: add rdx, r9
    rdx = v6590;

    // 0x18167905b: mov r13, qword ptr [rbp - 0x38]
    r13 = v3422;

    // 0x18167905f: add r13, rdx
    r13 = v6602;

    // 0x181679062: imul r13, r14
    r13 = v6612;

    // 0x18167906a: add rdi, rbx
    rdi = v6558;

    // 0x18167906d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3336;

    // 0x181679071: lea r11, [rdi + rcx]
    r11 = t42;

    // 0x181679075: imul r11, r14
    r11 = v6641;

    // 0x18167907d: sub rbx, r11
    rbx = t43;

    // 0x181679080: add rbx, r15
    rbx = t44;

    // 0x181679091: add r15, rdi
    r15 = t45;

    // 0x181679094: mov r8, qword ptr [rbp - 0x68]
    r8 = v5885;

    // 0x18167909c: sub r15, r11
    r15 = t46;

    // 0x18167909f: sub r15, rbx
    r15 = v6697;

    // 0x1816790ac: add rdi, r15
    rdi = t47;

    // 0x1816790af: add r11, rax
    r11 = t48;

    // 0x1816790b2: add r11, rbx
    r11 = v6723;

    // 0x1816790b5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6378;

    // 0x1816790b9: or rbx, qword ptr [rbp - 0x20]
    rbx = v6112;

    // 0x1816790bd: imul rdi, rbx
    rdi = v6715;

    // 0x1816790c1: add r11, rdi
    r11 = t49;

    // 0x1816790d2: mov rax, qword ptr [rbp - 0x80]
    rax = v3351;

    // 0x1816790d6: imul rdi, rax
    rdi = t50;

    // 0x1816790da: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3272;

    // 0x1816790e2: mov r15, rcx
    r15 = v6772;

    // 0x1816790f3: add r15, rdi
    r15 = v6766;

    // 0x181679104: imul rax, rsi
    rax = t51;

    // 0x181679108: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4793;

    // 0x18167910c: add rsi, rcx
    rsi = v6802;

    // 0x18167910f: add rax, rcx
    rax = v6798;

    // 0x181679112: mov rcx, rsi
    rcx = v6804;

    // 0x181679115: imul rcx, r14
    rcx = v6820;

    // 0x181679119: add r15, rcx
    r15 = t52;

    // 0x18167911c: sub rax, rcx
    rax = t53;

    // 0x18167911f: sub rsi, rcx
    rsi = t54;

    // 0x181679126: add r15, rax
    r15 = v6826;

    // 0x181679129: sub rsi, rax
    rsi = v6842;

    // 0x18167912c: imul rsi, rbx
    rsi = v6862;

    // 0x181679130: add rsi, r15
    rsi = t55;

    // 0x181679144: imul rax, r12
    rax = t56;

    // 0x181679156: add r10, rax
    r10 = v6902;

    // 0x181679159: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x181679160: add rax, rdx
    rax = t57;

    // 0x181679163: add rax, qword ptr [rbp - 0xf8]
    rax = t58;

    // 0x18167916a: imul r12, rsi
    r12 = t59;

    // 0x18167916e: sub r9, r13
    r9 = t60;

    // 0x181679171: add r9, r12
    r9 = t61;

    // 0x181679174: add rdx, qword ptr [rbp - 0x78]
    rdx = t62;

    // 0x181679178: add r10, r13
    r10 = t63;

    // 0x18167917b: sub rax, r13
    rax = t64;

    // 0x18167917e: sub rdx, r13
    rdx = t65;

    // 0x181679181: imul rax, qword ptr [rbp - 0x18]
    rax = v6974;

    // 0x181679186: add r10, rax
    r10 = t66;

    // 0x181679189: sub r9, rax
    r9 = t67;

    // 0x18167918c: sub rdx, rax
    rdx = t68;

    // 0x181679193: add r10, r9
    r10 = v6994;

    // 0x181679196: sub rdx, r9
    rdx = v7010;

    // 0x181679199: imul rdx, rbx
    rdx = v7030;

    // 0x18167919d: add rdx, r10
    rdx = t69;

    // 0x1816791ab: or rdi, qword ptr [rbp - 0x148]
    rdi = v2861;

    // 0x1816791b2: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3377;

    // 0x1816791b9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4530;

    // 0x1816791bd: sub rsi, rcx
    rsi = v7068;

    // 0x1816791c0: or rdi, r8
    rdi = v6691;

    // 0x1816791c3: mov r12, r8
    r12 = v6691;

    // 0x1816791c6: or rdi, rbx
    rdi = v6741;

    // 0x1816791c9: imul rdi, rsi
    rdi = v7072;

    // 0x1816791da: mov r15, qword ptr [rbp - 0x118]
    r15 = v3390;

    // 0x1816791e1: imul rax, r15
    rax = t70;

    // 0x1816791e5: mov r9, rax
    r9 = v7111;

    // 0x1816791e8: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3506;

    // 0x1816791fd: add rsi, r9
    rsi = v7115;

    // 0x181679200: mov r9, qword ptr [rbp - 0x140]
    r9 = v3392;

    // 0x181679207: mov r10, qword ptr [rbp - 0x120]
    r10 = v3548;

    // 0x18167920e: add r10, r9
    r10 = t71;

    // 0x181679211: imul r10, qword ptr [rbp - 0x38]
    r10 = v7137;

    // 0x181679216: imul r15, rax
    r15 = t72;

    // 0x18167921a: mov r8, r15
    r8 = v7149;

    // 0x18167921d: mov r15, qword ptr [rbp - 0x128]
    r15 = v3533;

    // 0x181679224: sub r15, r10
    r15 = t73;

    // 0x181679227: add r15, r8
    r15 = t74;

    // 0x18167922a: mov r8, qword ptr [rbp - 0x130]
    r8 = v3567;

    // 0x181679231: sub r8, r10
    r8 = t75;

    // 0x181679234: add r10, rsi
    r10 = t76;

    // 0x181679237: mov rsi, r15
    rsi = v7165;

    // 0x18167923e: sub r8, rsi
    r8 = v7175;

    // 0x181679241: sub r15, rsi
    r15 = v7165;

    // 0x181679244: add r10, rsi
    r10 = v7183;

    // 0x181679247: mov rsi, r8
    rsi = v7197;

    // 0x18167924a: mov r12, qword ptr [rbp - 0x20]
    r12 = v6112;

    // 0x18167924e: imul rsi, r12
    rsi = v7221;

    // 0x181679252: sub r15, rsi
    r15 = t77;

    // 0x181679255: add r10, rsi
    r10 = t78;

    // 0x181679258: mov r13, qword ptr [rbp - 0x10]
    r13 = v6378;

    // 0x181679260: add r10, r15
    r10 = v7237;

    // 0x181679263: add rdi, rcx
    rdi = v7096;

    // 0x181679266: sub rcx, r9
    rcx = t79;

    // 0x181679269: imul rcx, rbx
    rcx = v7267;

    // 0x18167926d: add rcx, r9
    rcx = t80;

    // 0x181679270: mov r8, rcx
    r8 = v7279;

    // 0x181679279: mov rax, qword ptr [rbp - 0xc8]
    rax = v5379;

    // 0x181679287: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x18167928e: mov r15, qword ptr [rbp - 0x30]
    r15 = v6499;

    // 0x181679299: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6874;

    // 0x1816792bd: mov r10, rax
    r10 = v7307;

    // 0x1816792c0: setne cl
    rcx = t81;

    // 0x1816792c3: or cl, bl
    rcx = t81;

    // 0x1816792c5: and cl, r14b
    rcx = t82;

    // 0x1816792cb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5729;

    // 0x1816792cf: or rax, rdi
    rax = v7410;

    // 0x1816792d2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5885;

    // 0x1816792d6: or rax, rbx
    rax = v7412;

    // 0x1816792d9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2962;

    // 0x1816792e0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4872;

    // 0x1816792e7: sub rdx, rcx
    rdx = v7428;

    // 0x1816792ee: add rdx, rcx
    rdx = v7430;

    // 0x1816792fb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4006;

    // 0x181679306: sub rcx, rdx
    rcx = v7454;

    // 0x18167930d: sub rax, rdx
    rax = v7456;

    // 0x181679310: add rdx, rcx
    rdx = v7468;

    // 0x181679313: sub rax, rcx
    rax = v7472;

    // 0x18167931a: add rax, rdx
    rax = v7480;

    // 0x181679335: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3272;

    // 0x18167933d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5916;

    // 0x181679344: sub rdx, rax
    rdx = v7535;

    // 0x181679358: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6407;

    // 0x18167935c: sub rdx, rax
    rdx = v7559;

    // 0x18167935f: sub rdx, rcx
    rdx = v7561;

    // 0x181679362: mov r8, rdx
    r8 = v7569;

    // 0x181679372: add rax, qword ptr [rbp - 0x98]
    rax = v3323;

    // 0x181679379: add rax, rcx
    rax = v7589;

    // 0x18167938d: add rcx, rdx
    rcx = v7607;

    // 0x1816793af: add rax, rcx
    rax = v7644;

    // 0x1816793b2: imul rax, qword ptr [rbp - 0x48]
    rax = v7646;

    // 0x1816793cc: sub rcx, rdx
    rcx = v7658;

    // 0x1816793dc: imul rsi, rdi
    rsi = v7690;

    // 0x1816793f4: sub rcx, rdi
    rcx = v7702;

    // 0x181679404: imul r8, r12
    r8 = v7734;

    // 0x181679423: add rax, rdx
    rax = v7768;

    // 0x181679429: add rax, rdi
    rax = v7784;

    // 0x18167942f: add rax, r9
    rax = v7800;

    // 0x181679442: mov r12, r10
    r12 = v7390;

    // 0x18167944c: pop rbp
    rbp = v2057;

    // 0x1803a8592: mov rsp, r12
    rsp = v7834;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6752;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7333;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7042;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7259;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7251;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7287;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7500;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18006d4e4: mov r14, r8
    r14 = v7868;

    // 0x18006d4e7: mov r12, rdx
    r12 = v7878;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v7876;

    // 0x18006d4f7: mov rdi, r9
    rdi = v7890;

    // 0x18006d4fa: imul rdi, rdx
    rdi = t83;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8054;

    // 0x18006d501: shr r8, 0x20
    r8 = t84;

    // 0x18006d505: mov rcx, rdi
    rcx = v8054;

    // 0x18006d508: shr rcx, 0x3c
    rcx = t85;

    // 0x18006d50c: shr r8, cl
    r8 = t86;

    // 0x18006d518: mov r13, qword ptr [rsp + 0xd0]
    r13 = v6283;

    // 0x18006d520: mov r15, qword ptr [r12 + 8]
    r15 = 0x0;

    // 0x18006d52a: mov rcx, rax
    rcx = v8095;

    // 0x18006d52d: sub rcx, r15
    rcx = v8097;

    // 0x18006d539: xor rdi, r8
    rdi = t87;

    // 0x18006d53c: imul rdi, rdx
    rdi = t88;

    // 0x18006d540: xor rdi, r9
    rdi = t89;

    // 0x18006d548: mov r12, qword ptr [r12]
    r12 = 0x0;

    // 0x18006d54c: mov rcx, r15
    rcx = v8093;

    // 0x18006d54f: sub rcx, r12
    rcx = v8147;

    // 0x18006d557: lea r8, [rcx + r14]
    r8 = v8044;

    // 0x18006d55b: sub rax, r12
    rax = v8095;

    // 0x18006d568: imul rcx, rdi
    rcx = t90;

    // 0x18006d57b: xor r13, rcx
    r13 = t91;

    // 0x18006d57e: mov rbp, rax
    rbp = v8170;

    // 0x18006d581: mov ecx, r13d
    rcx = t92;

    // 0x18006d591: imul rcx, rdi
    rcx = t93;

    // 0x18006d59f: xor rdx, rcx
    rdx = t94;

    // 0x18006d5a2: mov rcx, rdx
    rcx = v8224;

    // 0x18006d5a5: xor rcx, rbp
    rcx = v8231;

    // 0x18006d5a8: add rbp, rax
    rbp = v8170;

    // 0x18006d5b3: cmovbe rbp, r8
    rbp = t95;

    // 0x18006d5ba: cmova rbp, rdx
    rbp = t96;

    // 0x18006d5c8: imul rax, rdi
    rax = t97;

    // 0x18006d5db: xor rcx, r9
    rcx = t98;

    // 0x18006d5de: xor rcx, rax
    rcx = t99;

    // 0x18006d5eb: imul rax, rdi
    rax = t100;

    // 0x18006d5f6: sub r8, rax
    r8 = t101;

    // 0x18006d5f9: mov rdx, rbp
    rdx = v8277;

    // 0x18006d5fc: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t102;
    *(uint8_t*)0x7fff001fee4e = t103;
    *(uint8_t*)0x7fff001fee4d = t104;
    *(uint8_t*)0x7fff001fee4c = t105;
    *(uint8_t*)0x7fff001fee4b = t106;
    *(uint8_t*)0x7fff001fee4a = t107;
    *(uint8_t*)0x7fff001fee49 = t108;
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
    *(uint8_t*)0x7fff001fee7f = t109;
    *(uint8_t*)0x7fff001fee7e = t110;
    *(uint8_t*)0x7fff001fee7d = t111;
    *(uint8_t*)0x7fff001fee7c = t112;
    *(uint8_t*)0x7fff001fee7b = t113;
    *(uint8_t*)0x7fff001fee7a = t114;
    *(uint8_t*)0x7fff001fee79 = t115;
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
    *(uint8_t*)0x7fff001fee27 = t116;
    *(uint8_t*)0x7fff001fee26 = t117;
    *(uint8_t*)0x7fff001fee25 = t118;
    *(uint8_t*)0x7fff001fee24 = t119;
    *(uint8_t*)0x7fff001fee23 = t120;
    *(uint8_t*)0x7fff001fee22 = t121;
    *(uint8_t*)0x7fff001fee21 = t122;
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
    *(uint8_t*)0x7fff001feebf = t123;
    *(uint8_t*)0x7fff001feebe = t124;
    *(uint8_t*)0x7fff001feebd = t125;
    *(uint8_t*)0x7fff001feebc = t126;
    *(uint8_t*)0x7fff001feebb = t127;
    *(uint8_t*)0x7fff001feeba = t128;
    *(uint8_t*)0x7fff001feeb9 = t129;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t130;
    *(uint8_t*)0x7fff001feec6 = t131;
    *(uint8_t*)0x7fff001feec5 = t132;
    *(uint8_t*)0x7fff001feec4 = t133;
    *(uint8_t*)0x7fff001feec3 = t134;
    *(uint8_t*)0x7fff001feec2 = t135;
    *(uint8_t*)0x7fff001feec1 = t136;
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
    *(uint8_t*)0x7fff001feee7 = t137;
    *(uint8_t*)0x7fff001feee6 = t138;
    *(uint8_t*)0x7fff001feee5 = t139;
    *(uint8_t*)0x7fff001feee4 = t140;
    *(uint8_t*)0x7fff001feee3 = t141;
    *(uint8_t*)0x7fff001feee2 = t142;
    *(uint8_t*)0x7fff001feee1 = t143;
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
    *(uint8_t*)0x7fff001feeff = t144;
    *(uint8_t*)0x7fff001feefe = t145;
    *(uint8_t*)0x7fff001feefd = t146;
    *(uint8_t*)0x7fff001feefc = t147;
    *(uint8_t*)0x7fff001feefb = t148;
    *(uint8_t*)0x7fff001feefa = t149;
    *(uint8_t*)0x7fff001feef9 = t150;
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
    *(uint8_t*)0x7fff001fef0f = t151;
    *(uint8_t*)0x7fff001fef0e = t152;
    *(uint8_t*)0x7fff001fef0d = t153;
    *(uint8_t*)0x7fff001fef0c = t154;
    *(uint8_t*)0x7fff001fef0b = t155;
    *(uint8_t*)0x7fff001fef0a = t156;
    *(uint8_t*)0x7fff001fef09 = t157;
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
    *(uint8_t*)0x7fff001fef37 = t158;
    *(uint8_t*)0x7fff001fef36 = t159;
    *(uint8_t*)0x7fff001fef35 = t160;
    *(uint8_t*)0x7fff001fef34 = t161;
    *(uint8_t*)0x7fff001fef33 = t162;
    *(uint8_t*)0x7fff001fef32 = t163;
    *(uint8_t*)0x7fff001fef31 = t164;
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
    *(uint8_t*)0x7fff001fef67 = t165;
    *(uint8_t*)0x7fff001fef66 = t166;
    *(uint8_t*)0x7fff001fef65 = t167;
    *(uint8_t*)0x7fff001fef64 = t168;
    *(uint8_t*)0x7fff001fef63 = t169;
    *(uint8_t*)0x7fff001fef62 = t170;
    *(uint8_t*)0x7fff001fef61 = t171;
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
    *(uint8_t*)0x7fff001fef7f = t172;
    *(uint8_t*)0x7fff001fef7e = t173;
    *(uint8_t*)0x7fff001fef7d = t174;
    *(uint8_t*)0x7fff001fef7c = t175;
    *(uint8_t*)0x7fff001fef7b = t176;
    *(uint8_t*)0x7fff001fef7a = t177;
    *(uint8_t*)0x7fff001fef79 = t178;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t179;
    *(uint8_t*)0x7fff001fefbe = t180;
    *(uint8_t*)0x7fff001fefbd = t181;
    *(uint8_t*)0x7fff001fefbc = t182;
    *(uint8_t*)0x7fff001fefbb = t183;
    *(uint8_t*)0x7fff001fefba = t184;
    *(uint8_t*)0x7fff001fefb9 = t185;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b3b23: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bd947b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bd948c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816783fb: push rbp
    *(uint8_t*)0x7fff001fee37 = t179;
    *(uint8_t*)0x7fff001fee36 = t180;
    *(uint8_t*)0x7fff001fee35 = t181;
    *(uint8_t*)0x7fff001fee34 = t182;
    *(uint8_t*)0x7fff001fee33 = t183;
    *(uint8_t*)0x7fff001fee32 = t184;
    *(uint8_t*)0x7fff001fee31 = t185;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181678426: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x181678450: cmp r15, rax
    *(bytes<0>*)<sym> = 0x825f236ec0703603;

    // 0x181678456: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2861;

    // 0x181678469: cmp r15, rax
    *(bytes<0>*)<sym> = 0x825f236ec0703604;

    // 0x18167847f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xabb7935f54f0bed0;

    // 0x181678486: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2912;

    // 0x18167849c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xabb7935f54f0becf;

    // 0x1816784a2: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181678530: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2962;

    // 0x181678559: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3015;

    // 0x1816785ac: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfe5e514174c55ae2;

    // 0x1816785cd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3272;

    // 0x1816785d1: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1816785dd: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3304;

    // 0x1816785e8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x6f;
    *(uint8_t*)0x7fff001fed9e = 0xdf;
    *(uint8_t*)0x7fff001fed9d = 0x8;
    *(uint8_t*)0x7fff001fed9c = 0xcd;
    *(uint8_t*)0x7fff001fed9b = 0x24;
    *(uint8_t*)0x7fff001fed9a = 0xc7;
    *(uint8_t*)0x7fff001fed99 = 0xc0;
    *(uint64_t*)0x7fff001fed98 = v3323;

    // 0x1816785f9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t186;
    *(uint8_t*)0x7fff001fed46 = t187;
    *(uint8_t*)0x7fff001fed45 = t188;
    *(uint8_t*)0x7fff001fed44 = t189;
    *(uint8_t*)0x7fff001fed43 = t190;
    *(uint8_t*)0x7fff001fed42 = t191;
    *(uint8_t*)0x7fff001fed41 = t192;
    *(uint64_t*)0x7fff001fed40 = v3338;

    // 0x181678605: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t193;
    *(uint8_t*)0x7fff001fedb6 = t194;
    *(uint8_t*)0x7fff001fedb5 = t195;
    *(uint8_t*)0x7fff001fedb4 = t196;
    *(uint8_t*)0x7fff001fedb3 = t197;
    *(uint8_t*)0x7fff001fedb2 = t198;
    *(uint8_t*)0x7fff001fedb1 = t199;
    *(uint64_t*)0x7fff001fedb0 = v3351;

    // 0x181678611: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t200;
    *(uint8_t*)0x7fff001fed36 = t201;
    *(uint8_t*)0x7fff001fed35 = t202;
    *(uint8_t*)0x7fff001fed34 = t203;
    *(uint8_t*)0x7fff001fed33 = t204;
    *(uint8_t*)0x7fff001fed32 = t205;
    *(uint8_t*)0x7fff001fed31 = t206;
    *(uint64_t*)0x7fff001fed30 = v3364;

    // 0x181678620: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t207;
    *(uint8_t*)0x7fff001fecfe = t208;
    *(uint8_t*)0x7fff001fecfd = t209;
    *(uint8_t*)0x7fff001fecfc = t210;
    *(uint8_t*)0x7fff001fecfb = t211;
    *(uint8_t*)0x7fff001fecfa = t212;
    *(uint8_t*)0x7fff001fecf9 = t213;
    *(uint64_t*)0x7fff001fecf8 = v3377;

    // 0x181678637: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t214;
    *(uint8_t*)0x7fff001fecf6 = t215;
    *(uint8_t*)0x7fff001fecf5 = t216;
    *(uint8_t*)0x7fff001fecf4 = t217;
    *(uint8_t*)0x7fff001fecf3 = t218;
    *(uint8_t*)0x7fff001fecf2 = t219;
    *(uint8_t*)0x7fff001fecf1 = t220;
    *(uint64_t*)0x7fff001fecf0 = v3392;

    // 0x181678646: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t221;
    *(uint8_t*)0x7fff001fedf6 = t222;
    *(uint8_t*)0x7fff001fedf5 = t223;
    *(uint8_t*)0x7fff001fedf4 = t224;
    *(uint8_t*)0x7fff001fedf3 = t225;
    *(uint8_t*)0x7fff001fedf2 = t226;
    *(uint8_t*)0x7fff001fedf1 = t227;
    *(uint64_t*)0x7fff001fedf0 = v3405;

    // 0x181678660: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3422;

    // 0x1816786ab: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t228;
    *(uint8_t*)0x7fff001fed1e = t229;
    *(uint8_t*)0x7fff001fed1d = t230;
    *(uint8_t*)0x7fff001fed1c = t231;
    *(uint8_t*)0x7fff001fed1b = t232;
    *(uint8_t*)0x7fff001fed1a = t233;
    *(uint8_t*)0x7fff001fed19 = t234;
    *(uint64_t*)0x7fff001fed18 = v3390;

    // 0x1816786b6: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3506;

    // 0x1816786e0: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3533;

    // 0x1816786ea: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t235;
    *(uint8_t*)0x7fff001fed16 = t236;
    *(uint8_t*)0x7fff001fed15 = t237;
    *(uint8_t*)0x7fff001fed14 = t238;
    *(uint8_t*)0x7fff001fed13 = t239;
    *(uint8_t*)0x7fff001fed12 = t240;
    *(uint8_t*)0x7fff001fed11 = t241;
    *(uint64_t*)0x7fff001fed10 = v3548;

    // 0x1816786f4: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t242;
    *(uint8_t*)0x7fff001fed06 = t243;
    *(uint8_t*)0x7fff001fed05 = t244;
    *(uint8_t*)0x7fff001fed04 = t245;
    *(uint8_t*)0x7fff001fed03 = t246;
    *(uint8_t*)0x7fff001fed02 = t247;
    *(uint8_t*)0x7fff001fed01 = t248;
    *(uint64_t*)0x7fff001fed00 = v3567;

    // 0x18167870e: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2950;

    // 0x181678726: cmp r15, r8
    *(bytes<0>*)<sym> = 0x5278f1aca3ff996;

    // 0x181678773: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181678791: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0xd7;
    *(uint8_t*)0x7fff001fedd4 = 0xc2;
    *(uint8_t*)0x7fff001fedd3 = 0x6;
    *(uint8_t*)0x7fff001fedd2 = 0x9f;
    *(uint8_t*)0x7fff001fedd1 = 0x77;
    *(uint64_t*)0x7fff001fedd0 = v3669;

    // 0x1816787a5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x3e;
    *(uint8_t*)0x7fff001fed3e = 0xf3;
    *(uint8_t*)0x7fff001fed3d = 0xf;
    *(uint8_t*)0x7fff001fed3c = 0x9b;
    *(uint8_t*)0x7fff001fed3b = 0x60;
    *(uint8_t*)0x7fff001fed3a = 0xa4;
    *(uint8_t*)0x7fff001fed39 = 0x79;
    *(uint64_t*)0x7fff001fed38 = v3788;

    // 0x1816787c6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3818;

    // 0x18167880f: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3889;

    // 0x18167881d: cmp r8d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181678828: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18167883a: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4006;

    // 0x181678851: lea r15d, [r10 + 8]
    *(bytes<0>*)<sym> = t249;

    // 0x18167885a: and r15d, edi
    *(bytes<0>*)<sym> = t250;

    // 0x181678866: cmp r15d, 8
    *(bytes<0>*)<sym> = t251;

    // 0x18167886d: add esi, ebx
    *(bytes<0>*)<sym> = t252;

    // 0x181678880: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t253;

    // 0x181678890: movzx esi, bl
    *(bytes<0>*)<sym> = t254;
    *(bytes<0>*)<sym> = t255;

    // 0x1816788c0: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t256;
    *(uint8_t*)0x7fff001fedbe = t257;
    *(uint8_t*)0x7fff001fedbd = t258;
    *(uint8_t*)0x7fff001fedbc = t259;
    *(uint8_t*)0x7fff001fedbb = t260;
    *(uint8_t*)0x7fff001fedba = t261;
    *(uint8_t*)0x7fff001fedb9 = t262;
    *(uint64_t*)0x7fff001fedb8 = v3336;

    // 0x1816788d1: cmp r8, 8
    *(bytes<0>*)<sym> = t263;

    // 0x1816788d5: adc ebx, 0
    *(bytes<0>*)<sym> = t264;

    // 0x1816788fb: cmp rsi, 8
    *(bytes<0>*)<sym> = t265;

    // 0x1816788ff: adc r10d, 0
    *(bytes<0>*)<sym> = t266;

    // 0x181678903: mov dword ptr [r14 + rcx], r11d
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x181678915: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t267;
    *(uint8_t*)0x7fff001fee0e = t268;
    *(uint8_t*)0x7fff001fee0d = t269;
    *(uint8_t*)0x7fff001fee0c = t270;
    *(uint8_t*)0x7fff001fee0b = t271;
    *(uint8_t*)0x7fff001fee0a = t272;
    *(uint8_t*)0x7fff001fee09 = t273;
    *(uint64_t*)0x7fff001fee08 = v4335;

    // 0x181678985: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x40;
    *(uint8_t*)0x7fff001fed76 = 0xf5;
    *(uint8_t*)0x7fff001fed75 = 0x6f;
    *(uint8_t*)0x7fff001fed74 = 0xeb;
    *(uint8_t*)0x7fff001fed73 = 0x5d;
    *(uint8_t*)0x7fff001fed72 = 0x3b;
    *(uint8_t*)0x7fff001fed71 = 0x77;
    *(uint64_t*)0x7fff001fed70 = v4463;

    // 0x18167899c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3658;

    // 0x1816789a8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xb;
    *(uint8_t*)0x7fff001fed7d = 0x10;
    *(uint8_t*)0x7fff001fed7c = 0x13;
    *(uint8_t*)0x7fff001fed7b = 0xa2;
    *(uint8_t*)0x7fff001fed7a = 0xe4;
    *(uint8_t*)0x7fff001fed79 = 0x78;
    *(uint64_t*)0x7fff001fed78 = v4515;

    // 0x1816789d1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4530;

    // 0x1816789e2: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816789ea: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181678a1f: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181678a36: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181678a40: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181678a65: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t274;
    *(uint8_t*)0x7fff001fee0e = t275;
    *(uint8_t*)0x7fff001fee0d = t276;
    *(uint8_t*)0x7fff001fee0c = t277;
    *(uint8_t*)0x7fff001fee0b = t278;
    *(uint8_t*)0x7fff001fee0a = t279;
    *(uint8_t*)0x7fff001fee09 = t280;
    *(uint64_t*)0x7fff001fee08 = v4793;

    // 0x181678a91: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4872;

    // 0x181678aef: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
    *(uint64_t*)0x7fff001fee20 = v4986;

    // 0x181678b01: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x4d;
    *(uint8_t*)0x7fff001fed5d = 0xfe;
    *(uint8_t*)0x7fff001fed5c = 0x5e;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0x89;
    *(uint8_t*)0x7fff001fed59 = 0x57;
    *(uint64_t*)0x7fff001fed58 = v5016;

    // 0x181678bce: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181678bdb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5258;

    // 0x181678bf3: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xf6;
    *(uint8_t*)0x7fff001fed66 = 0x5f;
    *(uint8_t*)0x7fff001fed65 = 0xae;
    *(uint8_t*)0x7fff001fed64 = 0x5f;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x7e;
    *(uint64_t*)0x7fff001fed60 = v5290;

    // 0x181678c3e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x8;
    *(uint8_t*)0x7fff001fed6e = 0x30;
    *(uint8_t*)0x7fff001fed6d = 0x79;
    *(uint8_t*)0x7fff001fed6c = 0xe;
    *(uint8_t*)0x7fff001fed6b = 0xb3;
    *(uint8_t*)0x7fff001fed6a = 0xd4;
    *(uint8_t*)0x7fff001fed69 = 0xdd;
    *(uint64_t*)0x7fff001fed68 = v5379;

    // 0x181678c56: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5403;

    // 0x181678d68: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5729;

    // 0x181678db7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7137fa48870e9443;

    // 0x181678def: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5885;

    // 0x181678dfd: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x3b;
    *(uint8_t*)0x7fff001fed86 = 0x17;
    *(uint8_t*)0x7fff001fed85 = 0x10;
    *(uint8_t*)0x7fff001fed84 = 0xd9;
    *(uint8_t*)0x7fff001fed83 = 0xa4;
    *(uint8_t*)0x7fff001fed82 = 0x7d;
    *(uint8_t*)0x7fff001fed81 = 0xc1;
    *(uint64_t*)0x7fff001fed80 = v5916;

    // 0x181678e0a: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x2e;
    *(uint8_t*)0x7fff001fed8e = 0x44;
    *(uint8_t*)0x7fff001fed8d = 0x5;
    *(uint8_t*)0x7fff001fed8c = 0x19;
    *(uint8_t*)0x7fff001fed8b = 0x57;
    *(uint8_t*)0x7fff001fed8a = 0xa3;
    *(uint8_t*)0x7fff001fed89 = 0x5c;
    *(uint64_t*)0x7fff001fed88 = v5746;

    // 0x181678ea2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6112;

    // 0x181678eb9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa23c7c15b63c6cd3;

    // 0x181678efe: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd9ed5d090fdb325d;

    // 0x181678f3c: mov qword ptr [r13 + rcx], r14
    *(uint8_t*)0x7fff001ff027 = t288;
    *(uint8_t*)0x7fff001ff026 = t289;
    *(uint8_t*)0x7fff001ff025 = t290;
    *(uint8_t*)0x7fff001ff024 = t291;
    *(uint8_t*)0x7fff001ff023 = t292;
    *(uint8_t*)0x7fff001ff022 = t293;
    *(uint8_t*)0x7fff001ff021 = t294;
    *(uint64_t*)0x7fff001ff020 = v6283;

    // 0x181678f58: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3f4c20029541e1f9;

    // 0x181678f87: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6378;

    // 0x181678f95: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x1b;
    *(uint8_t*)0x7fff001fedde = 0xf6;
    *(uint8_t*)0x7fff001feddd = 0x36;
    *(uint8_t*)0x7fff001feddc = 0x70;
    *(uint8_t*)0x7fff001feddb = 0xb2;
    *(uint8_t*)0x7fff001fedda = 0x76;
    *(uint8_t*)0x7fff001fedd9 = 0xc;
    *(uint64_t*)0x7fff001fedd8 = v6407;

    // 0x181678fd7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x77;
    *(uint8_t*)0x7fff001fee06 = 0x8f;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0xb4;
    *(uint8_t*)0x7fff001fee03 = 0x8b;
    *(uint8_t*)0x7fff001fee02 = 0x4a;
    *(uint8_t*)0x7fff001fee01 = 0x50;
    *(uint64_t*)0x7fff001fee00 = v6499;

    // 0x181679079: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6624;

    // 0x181679133: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t295;
    *(uint8_t*)0x7fff001fee0e = t296;
    *(uint8_t*)0x7fff001fee0d = t297;
    *(uint8_t*)0x7fff001fee0c = t298;
    *(uint8_t*)0x7fff001fee0b = t299;
    *(uint8_t*)0x7fff001fee0a = t300;
    *(uint8_t*)0x7fff001fee09 = t301;
    *(uint64_t*)0x7fff001fee08 = v6874;

    // 0x181679292: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = 0x77;
    *(uint8_t*)0x7fff001fee46 = 0x8f;
    *(uint8_t*)0x7fff001fee45 = 0x8;
    *(uint8_t*)0x7fff001fee44 = 0xb4;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0x4a;
    *(uint8_t*)0x7fff001fee41 = 0x50;
    *(uint64_t*)0x7fff001fee40 = v7309;

    // 0x181679295: mov qword ptr [rax + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t302;
    *(uint8_t*)0x7fff001fee7e = t303;
    *(uint8_t*)0x7fff001fee7d = t304;
    *(uint8_t*)0x7fff001fee7c = t305;
    *(uint8_t*)0x7fff001fee7b = t306;
    *(uint8_t*)0x7fff001fee7a = t307;
    *(uint8_t*)0x7fff001fee79 = t308;
    *(uint64_t*)0x7fff001fee78 = v6752;

    // 0x18167929d: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t309;
    *(uint8_t*)0x7fff001feebe = t310;
    *(uint8_t*)0x7fff001feebd = t311;
    *(uint8_t*)0x7fff001feebc = t312;
    *(uint8_t*)0x7fff001feebb = t313;
    *(uint8_t*)0x7fff001feeba = t314;
    *(uint8_t*)0x7fff001feeb9 = t315;
    *(uint64_t*)0x7fff001feeb8 = v7333;

    // 0x1816792a1: mov qword ptr [rax + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t316;
    *(uint8_t*)0x7fff001feec6 = t317;
    *(uint8_t*)0x7fff001feec5 = t318;
    *(uint8_t*)0x7fff001feec4 = t319;
    *(uint8_t*)0x7fff001feec3 = t320;
    *(uint8_t*)0x7fff001feec2 = t321;
    *(uint8_t*)0x7fff001feec1 = t322;
    *(uint64_t*)0x7fff001feec0 = v7042;

    // 0x1816792a8: mov qword ptr [rax + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
    *(uint64_t*)0x7fff001feee0 = v7259;

    // 0x1816792af: mov qword ptr [rax + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t330;
    *(uint8_t*)0x7fff001fef0e = t331;
    *(uint8_t*)0x7fff001fef0d = t332;
    *(uint8_t*)0x7fff001fef0c = t333;
    *(uint8_t*)0x7fff001fef0b = t334;
    *(uint8_t*)0x7fff001fef0a = t335;
    *(uint8_t*)0x7fff001fef09 = t336;
    *(uint64_t*)0x7fff001fef08 = v7251;

    // 0x1816792b6: mov qword ptr [rax + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t337;
    *(uint8_t*)0x7fff001fef36 = t338;
    *(uint8_t*)0x7fff001fef35 = t339;
    *(uint8_t*)0x7fff001fef34 = t340;
    *(uint8_t*)0x7fff001fef33 = t341;
    *(uint8_t*)0x7fff001fef32 = t342;
    *(uint8_t*)0x7fff001fef31 = t343;
    *(uint64_t*)0x7fff001fef30 = v7287;

    // 0x18167931d: mov qword ptr [r10 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7500;

    // 0x181679390: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7619;

    // 0x1803a8595: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803a859a;

    // 0x1803a85a2: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1803a85a7;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t344;
    *(uint8_t*)0x7fff001feff6 = t345;
    *(uint8_t*)0x7fff001feff5 = t346;
    *(uint8_t*)0x7fff001feff4 = t347;
    *(uint8_t*)0x7fff001feff3 = t348;
    *(uint8_t*)0x7fff001feff2 = t349;
    *(uint8_t*)0x7fff001feff1 = t350;
    *(uint64_t*)0x7fff001feff0 = v7884;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t351;
    *(uint8_t*)0x7fff001fefee = t352;
    *(uint8_t*)0x7fff001fefed = t353;
    *(uint8_t*)0x7fff001fefec = t354;
    *(uint8_t*)0x7fff001fefeb = t355;
    *(uint8_t*)0x7fff001fefea = t356;
    *(uint8_t*)0x7fff001fefe9 = t357;
    *(uint64_t*)0x7fff001fefe8 = v7888;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t358;
    *(uint8_t*)0x7fff001fefe6 = t359;
    *(uint8_t*)0x7fff001fefe5 = t360;
    *(uint8_t*)0x7fff001fefe4 = t361;
    *(uint8_t*)0x7fff001fefe3 = t362;
    *(uint8_t*)0x7fff001fefe2 = t363;
    *(uint8_t*)0x7fff001fefe1 = t364;
    *(uint64_t*)0x7fff001fefe0 = v7908;

    // 0x18006d4da: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7898;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t365;
    *(uint8_t*)0x7fff001fefd6 = t366;
    *(uint8_t*)0x7fff001fefd5 = t367;
    *(uint8_t*)0x7fff001fefd4 = t368;
    *(uint8_t*)0x7fff001fefd3 = t369;
    *(uint8_t*)0x7fff001fefd2 = t370;
    *(uint8_t*)0x7fff001fefd1 = t371;
    *(uint64_t*)0x7fff001fefd0 = v7904;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t372;
    *(uint8_t*)0x7fff001fefce = t373;
    *(uint8_t*)0x7fff001fefcd = t374;
    *(uint8_t*)0x7fff001fefcc = t375;
    *(uint8_t*)0x7fff001fefcb = t376;
    *(uint8_t*)0x7fff001fefca = t377;
    *(uint8_t*)0x7fff001fefc9 = t378;
    *(uint64_t*)0x7fff001fefc8 = v7862;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t379;
    *(uint8_t*)0x7fff001fefc6 = t380;
    *(uint8_t*)0x7fff001fefc5 = t381;
    *(uint8_t*)0x7fff001fefc4 = t382;
    *(uint8_t*)0x7fff001fefc3 = t383;
    *(uint8_t*)0x7fff001fefc2 = t384;
    *(uint8_t*)0x7fff001fefc1 = t385;
    *(uint64_t*)0x7fff001fefc0 = v7918;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t386;
    *(uint8_t*)0x7fff001fefbe = t387;
    *(uint8_t*)0x7fff001fefbd = t388;
    *(uint8_t*)0x7fff001fefbc = t389;
    *(uint8_t*)0x7fff001fefbb = t390;
    *(uint8_t*)0x7fff001fefba = t391;
    *(uint8_t*)0x7fff001fefb9 = t392;
    *(uint64_t*)0x7fff001fefb8 = v7896;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v8044;

    // 0x18006d530: cmp r14, rcx
    *(bytes<0>*)<sym> = v8044;

    // 0x18006d543: mov qword ptr [rsp + 0x60], r12
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v8046;

    // 0x18006d552: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8149;

    // 0x18006d56c: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fef87 = t400;
    *(uint8_t*)0x7fff001fef86 = t401;
    *(uint8_t*)0x7fff001fef85 = t402;
    *(uint8_t*)0x7fff001fef84 = t403;
    *(uint8_t*)0x7fff001fef83 = t404;
    *(uint8_t*)0x7fff001fef82 = t405;
    *(uint8_t*)0x7fff001fef81 = t406;
    *(uint64_t*)0x7fff001fef80 = v8091;

    // 0x18006d581: mov ecx, r13d
    *(bytes<0>*)<sym> = t407;

    // 0x18006d5ab: cmp rbp, r8
    *(bytes<0>*)<sym> = t408;

    // 0x18006d5ae: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t409;
    *(uint8_t*)0x7fff001fefae = t410;
    *(uint8_t*)0x7fff001fefad = t411;
    *(uint8_t*)0x7fff001fefac = t412;
    *(uint8_t*)0x7fff001fefab = t413;
    *(uint8_t*)0x7fff001fefaa = t414;
    *(uint8_t*)0x7fff001fefa9 = t415;
    *(uint64_t*)0x7fff001fefa8 = v8168;

    // 0x18006d5b7: cmp rax, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x18006d5d6: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t417;
    *(uint8_t*)0x7fff001fefa6 = t418;
    *(uint8_t*)0x7fff001fefa5 = t419;
    *(uint8_t*)0x7fff001fefa4 = t420;
    *(uint8_t*)0x7fff001fefa3 = t421;
    *(uint8_t*)0x7fff001fefa2 = t422;
    *(uint8_t*)0x7fff001fefa1 = t423;
    *(uint64_t*)0x7fff001fefa0 = v7890;

    // 0x18006d5fc: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x6;
    *(uint8_t*)0x7fff001fef49 = 0xd5;
    *(uint64_t*)0x7fff001fef48 = 0x18006d5ff;

    // 0x42d739e94c26eb73: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t424;
    *(uint8_t*)0x147b018df2d3b29c = t424;

    // 0x42d739e94c26eb75: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t425;
    *(uint8_t*)0x147b018df2d3b29c = t425;

    // 0x42d739e94c26eb77: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t426;
    *(uint8_t*)0x147b018df2d3b29c = t426;

    // 0x42d739e94c26eb79: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t427;
    *(uint8_t*)0x147b018df2d3b29c = t427;

    // 0x42d739e94c26eb7b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t428;
    *(uint8_t*)0x147b018df2d3b29c = t428;

    // 0x42d739e94c26eb7d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t429;
    *(uint8_t*)0x147b018df2d3b29c = t429;

    // 0x42d739e94c26eb7f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t430;
    *(uint8_t*)0x147b018df2d3b29c = t430;

    // 0x42d739e94c26eb81: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t431;
    *(uint8_t*)0x147b018df2d3b29c = t431;

    // 0x42d739e94c26eb83: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t432;
    *(uint8_t*)0x147b018df2d3b29c = t432;

    // 0x42d739e94c26eb85: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t433;
    *(uint8_t*)0x147b018df2d3b29c = t433;

    // 0x42d739e94c26eb87: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t434;
    *(uint8_t*)0x147b018df2d3b29c = t434;

    // 0x42d739e94c26eb89: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t435;
    *(uint8_t*)0x147b018df2d3b29c = t435;

    // 0x42d739e94c26eb8b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t436;
    *(uint8_t*)0x147b018df2d3b29c = t436;

    // 0x42d739e94c26eb8d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t437;
    *(uint8_t*)0x147b018df2d3b29c = t437;

    // 0x42d739e94c26eb8f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t438;
    *(uint8_t*)0x147b018df2d3b29c = t438;

    // 0x42d739e94c26eb91: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t439;
    *(uint8_t*)0x147b018df2d3b29c = t439;

    // 0x42d739e94c26eb93: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t440;
    *(uint8_t*)0x147b018df2d3b29c = t440;

    // 0x42d739e94c26eb95: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t441;
    *(uint8_t*)0x147b018df2d3b29c = t441;

    // 0x42d739e94c26eb97: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t442;
    *(uint8_t*)0x147b018df2d3b29c = t442;

    // 0x42d739e94c26eb99: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t443;
    *(uint8_t*)0x147b018df2d3b29c = t443;

    // 0x42d739e94c26eb9b: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t444;
    *(uint8_t*)0x147b018df2d3b29c = t444;

    // 0x42d739e94c26eb9d: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t445;
    *(uint8_t*)0x147b018df2d3b29c = t445;

    // 0x42d739e94c26eb9f: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t446;
    *(uint8_t*)0x147b018df2d3b29c = t446;

    // 0x42d739e94c26eba1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t447;
    *(uint8_t*)0x147b018df2d3b29c = t447;

    // 0x42d739e94c26eba3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t448;
    *(uint8_t*)0x147b018df2d3b29c = t448;

    // 0x42d739e94c26eba5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t449;
    *(uint8_t*)0x147b018df2d3b29c = t449;

    // 0x42d739e94c26eba7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t450;
    *(uint8_t*)0x147b018df2d3b29c = t450;

    // 0x42d739e94c26eba9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t451;
    *(uint8_t*)0x147b018df2d3b29c = t451;

    // 0x42d739e94c26ebab: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t452;
    *(uint8_t*)0x147b018df2d3b29c = t452;

    // 0x42d739e94c26ebad: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t453;
    *(uint8_t*)0x147b018df2d3b29c = t453;

    // 0x42d739e94c26ebaf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t454;
    *(uint8_t*)0x147b018df2d3b29c = t454;

    // 0x42d739e94c26ebb1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t455;
    *(uint8_t*)0x147b018df2d3b29c = t455;

    // 0x42d739e94c26ebb3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t456;
    *(uint8_t*)0x147b018df2d3b29c = t456;

    // 0x42d739e94c26ebb5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t457;
    *(uint8_t*)0x147b018df2d3b29c = t457;

    // 0x42d739e94c26ebb7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t458;
    *(uint8_t*)0x147b018df2d3b29c = t458;

    // 0x42d739e94c26ebb9: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t459;
    *(uint8_t*)0x147b018df2d3b29c = t459;

    // 0x42d739e94c26ebbb: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t460;
    *(uint8_t*)0x147b018df2d3b29c = t460;

    // 0x42d739e94c26ebbd: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t461;
    *(uint8_t*)0x147b018df2d3b29c = t461;

    // 0x42d739e94c26ebbf: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t462;
    *(uint8_t*)0x147b018df2d3b29c = t462;

    // 0x42d739e94c26ebc1: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t463;
    *(uint8_t*)0x147b018df2d3b29c = t463;

    // 0x42d739e94c26ebc3: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t464;
    *(uint8_t*)0x147b018df2d3b29c = t464;

    // 0x42d739e94c26ebc5: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t465;
    *(uint8_t*)0x147b018df2d3b29c = t465;

    // 0x42d739e94c26ebc7: add byte ptr [rax], al
    *(uint8_t*)0x147b018df2d3b29c = t466;
    *(uint8_t*)0x147b018df2d3b29c = t466;
```
