# Devirtualized pseudocode — chain bdll_180400c72

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180400c72` |
| seed | `0x70d7bd5d2b7df35e` |
| insns_emulated | `3656` |
| expected_insns | `932` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8ff20a450654ee7c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 937 |
| raw mem_writes | 6429 |
| stmts after lifting | 2238 |
| constant-only writes before fold | 1185 |
| constant-only writes after fold  | 1185 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x8ff20a450654da20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x20835ea651ece96a
   rsp = 0x7fff001fef18
   rip = 0x8ff20a450654ee7e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3521)
    t2 = zext<?>(v3524)
    t3 = (v3525 << 0xd)
    t4 = zext<?>(v3539)
    t5 = zext<?>(v3542)
    t6 = (v3543 << 0xd)
    t7 = (v3550 | v3532)
    t8 = (v3519 >> 0x1b)
    t9 = (v3571 & v3564)
   t10 = concat(0x0, (((~(v3589) & ~(v3593)) == 1) ? 0x1 : 0x0))
   t11 = (v3595 + v3573)
   t12 = zext<?>(v3599)
   t13 = (v3600 << 0x28)
   t14 = (v3608 | v3557)
   t15 = (v3622 & v3615)
   t16 = (v3427 + v3615)
   t17 = (v3631 - v3624)
   t18 = (v3643 & v3615)
   t19 = (v3633 & v3652)
   t20 = (v3427 >> 0x29)
   t21 = (v3597 >> 0x1)
   t22 = zext<?>(v3675)
   t23 = zext<?>(v3678)
   t24 = zext<?>(v3694)
   t25 = (v3635 & v3652)
   t26 = zext<?>(v3718)
   t27 = (v3719 << 0x29)
   t28 = (v3727 | v3703)
   t29 = (v4935 ^ v4931)
   t30 = (v4937 * v4931)
   t31 = (v4948 >> 0x3c)
   t32 = (v4957 >> 0x20)
   t33 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t34 = (v4966 ^ v4944)
   t35 = (v4982 ^ v4980)
   t36 = (v4984 * v4980)
   t37 = (v4995 >> 0x3c)
   t38 = (v5004 >> 0x20)
   t39 = (v5006 >> (zext<64>(extract<7:0>(v4997)) & 0x3f))
   t40 = (v4973 * v4931)
   t41 = (v5013 ^ v4991)
   t42 = (v5024 * v4980)
   t43 = (v5031 ^ v5020)
   t44 = (v5044 ^ v5042)
   t45 = (v5046 * v5042)
   t46 = (v5057 >> 0x3c)
   t47 = (v5066 >> 0x20)
   t48 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
   t49 = (v5082 ^ v5035)
   t50 = (v5075 ^ v5053)
   t51 = (v5091 * v5042)
   t52 = (v5098 ^ v5020)
   t53 = (v5109 ^ v5102)
   t54 = (v5111 | v5084)
   t55 = (v5127 ^ v5125)
   t56 = (v5129 * v5125)
   t57 = (v5140 >> 0x3c)
   t58 = (v5149 >> 0x20)
   t59 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t60 = (v5158 ^ v5136)
   t61 = (v5165 * v5125)
   t62 = (v5172 ^ v5020)
   t63 = (v5183 ^ v5176)
   t64 = (v5185 | v5118)
   t65 = concat(0x0, ((v5235 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5241)
   t67 = (v5264 ^ v5262)
   t68 = (v5266 * v5262)
   t69 = (v5277 >> 0x3c)
   t70 = (v5286 >> 0x20)
   t71 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t72 = (v5295 ^ v5273)
   t73 = (v5302 * v5262)
   t74 = (v5309 ^ v5020)
   t75 = (v5331 - v4923)
   t76 = (v5333 - v5226)
   t77 = (v5349 + v5341)
   t78 = (v5351 * v5249)
   t79 = (v5226 + v5544)
   t80 = (v5583 + v4923)
   t81 = (v5593 - v5585)
   t82 = (v5809 - v5544)
   t83 = (v5833 + v5825)
   t84 = (v5585 + v2794)
   t85 = (v5859 + v5851)
   t86 = (v5927 | v5934)
   t87 = (v5914 | v5936)
   t88 = (v5990 * v5972)
   t89 = (v5996 + v5992)
   t90 = (v5998 * v2807)
   t91 = (v6055 * v6038)
   t92 = (v6066 - v6062)
   t93 = (v6038 - v6062)
   t94 = (v6173 ^ v6181)
   t95 = (v6154 & v6183)
   t96 = (v6197 - v6190)
   t97 = -(v6215)
   t98 = (v6215 + v6247)
   t99 = (v6223 - v6247)
  t100 = (v6243 - v6247)
  t101 = (v5934 | v5925)
  t102 = (v6310 * v6303)
  t103 = (v6322 + v6318)
  t104 = (v6332 - v6318)
  t105 = (v6183 >> 0x1a)
  t106 = (v6407 - v6398)
  t107 = (v6453 ^ v6181)
  t108 = (v6472 - v6423)
  t109 = (v6409 - v6491)
  t110 = (v6507 & v6405)
  t111 = (v6509 + v6509)
  t112 = (v6524 + v6405)
  t113 = (v6526 - v6516)
  t114 = (v6561 ^ v6181)
  t115 = (v6569 - v6423)
  t116 = (v6576 - v6487)
  t117 = (v6592 * v6283)
  t118 = (v6423 + v6487)
  t119 = (v6604 + v6606)
  t120 = (v6616 & v6618)
  t121 = (v6534 & v6618)
  t122 = (v6634 >> 0x29)
  t123 = (v6405 >> 0x28)
  t124 = zext<?>(v6650)
  t125 = zext<?>(v6666)
  t126 = (v6536 & v6618)
  t127 = zext<?>(v6690)
  t128 = (v6675 - v6423)
  t129 = zext<?>(v6707)
  t130 = (v6708 << 0x29)
  t131 = (v6699 + v6716)
  t132 = (v6723 - v6487)
  t133 = (v6739 - v6600)
  t134 = (v6499 - v6606)
  t135 = (v6812 * v6814)
  t136 = (v6820 + v6816)
  t137 = (v6845 * v6814)
  t138 = (v6851 + v6847)
  t139 = (v6853 * v2993)
  t140 = (v6878 - v6876)
  t141 = concat(extract<63:8>(v6847), 0x1)
  t142 = concat(extract<63:8>(v6606), 0x6a)
  t143 = concat(extract<63:8>(v6847), 0x6b)
  t144 = (v6917 + v6876)
  t145 = zext<?>(v6962)
  t146 = concat(extract<63:8>(v6963), 0x6a)
  t147 = (v7016 * v6283)
  t148 = (v7037 - v7024)
  t149 = (v7053 + v7045)
  t150 = (v6954 - v7024)
  t151 = (v7079 + v7024)
  t152 = (v7138 * v6814)
  t153 = (v7144 + v7140)
  t154 = (v7171 - v7169)
  t155 = (v7181 + v7173)
  t156 = (v7183 * v7191)
  t157 = (v7193 + v7169)
  t158 = (v7205 - v7197)
  t159 = (v7215 + v7207)
  t160 = (v7197 + v2794)
  t161 = (v7233 + v7225)
  t162 = (v7348 * v7191)
  t163 = (v7338 - v7356)
  t164 = (v7368 + v7360)
  t165 = (v7390 + v7382)
  t166 = (v7428 + v7356)
  t167 = (v7460 + v7452)
  t168 = (v7462 + v5875)
  t169 = (v7696 * v7694)
  t170 = (v7702 >> 0x20)
  t171 = (v7711 >> 0x3c)
  t172 = (v7704 >> (zext<64>(extract<7:0>(v7713)) & 0x3f))
  t173 = (v7720 ^ v7698)
  t174 = (v7731 * v7694)
  t175 = (v7738 ^ v7688)
  t176 = (v7775 * v7742)
  t177 = -(v7777)
  t178 = (v7793 * v7742)
  t179 = -(v7795)
  t180 = (v7692 * v7742)
  t181 = -(v7828)
  t182 = (v7840 * v7742)
  t183 = (v7846 ^ v7688)
  t184 = (v7848 ^ v7842)
  t185 = (v7727 * v7742)
  t186 = (v7866 - v7862)
  t187 = extract<63:56>(v2059)
  t188 = extract<55:48>(v2059)
  t189 = extract<47:40>(v2059)
  t190 = extract<39:32>(v2059)
  t191 = extract<31:24>(v2059)
  t192 = extract<23:16>(v2059)
  t193 = extract<15:8>(v2059)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2247)
  t244 = extract<55:48>(v2247)
  t245 = extract<47:40>(v2247)
  t246 = extract<39:32>(v2247)
  t247 = extract<31:24>(v2247)
  t248 = extract<23:16>(v2247)
  t249 = extract<15:8>(v2247)
  t250 = extract<63:56>(v2058)
  t251 = extract<55:48>(v2058)
  t252 = extract<47:40>(v2058)
  t253 = extract<39:32>(v2058)
  t254 = extract<31:24>(v2058)
  t255 = extract<23:16>(v2058)
  t256 = extract<15:8>(v2058)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2807)
  t272 = extract<55:48>(v2807)
  t273 = extract<47:40>(v2807)
  t274 = extract<39:32>(v2807)
  t275 = extract<31:24>(v2807)
  t276 = extract<23:16>(v2807)
  t277 = extract<15:8>(v2807)
  t278 = extract<63:56>(v2820)
  t279 = extract<55:48>(v2820)
  t280 = extract<47:40>(v2820)
  t281 = extract<39:32>(v2820)
  t282 = extract<31:24>(v2820)
  t283 = extract<23:16>(v2820)
  t284 = extract<15:8>(v2820)
  t285 = extract<63:56>(v2944)
  t286 = extract<55:48>(v2944)
  t287 = extract<47:40>(v2944)
  t288 = extract<39:32>(v2944)
  t289 = extract<31:24>(v2944)
  t290 = extract<23:16>(v2944)
  t291 = extract<15:8>(v2944)
  t292 = extract<63:56>(v2961)
  t293 = extract<55:48>(v2961)
  t294 = extract<47:40>(v2961)
  t295 = extract<39:32>(v2961)
  t296 = extract<31:24>(v2961)
  t297 = extract<23:16>(v2961)
  t298 = extract<15:8>(v2961)
  t299 = extract<63:56>(v2993)
  t300 = extract<55:48>(v2993)
  t301 = extract<47:40>(v2993)
  t302 = extract<39:32>(v2993)
  t303 = extract<31:24>(v2993)
  t304 = extract<23:16>(v2993)
  t305 = extract<15:8>(v2993)
  t306 = extract<63:56>(v3006)
  t307 = extract<55:48>(v3006)
  t308 = extract<47:40>(v3006)
  t309 = extract<39:32>(v3006)
  t310 = extract<31:24>(v3006)
  t311 = extract<23:16>(v3006)
  t312 = extract<15:8>(v3006)
  t313 = extract<63:56>(v2987)
  t314 = extract<55:48>(v2987)
  t315 = extract<47:40>(v2987)
  t316 = extract<39:32>(v2987)
  t317 = extract<31:24>(v2987)
  t318 = extract<23:16>(v2987)
  t319 = extract<15:8>(v2987)
  t320 = extract<63:56>(v2989)
  t321 = extract<55:48>(v2989)
  t322 = extract<47:40>(v2989)
  t323 = extract<39:32>(v2989)
  t324 = extract<31:24>(v2989)
  t325 = extract<23:16>(v2989)
  t326 = extract<15:8>(v2989)
  t327 = extract<63:56>(v3032)
  t328 = extract<55:48>(v3032)
  t329 = extract<47:40>(v3032)
  t330 = extract<39:32>(v3032)
  t331 = extract<31:24>(v3032)
  t332 = extract<23:16>(v3032)
  t333 = extract<15:8>(v3032)
  t334 = extract<63:56>(v2991)
  t335 = extract<55:48>(v2991)
  t336 = extract<47:40>(v2991)
  t337 = extract<39:32>(v2991)
  t338 = extract<31:24>(v2991)
  t339 = extract<23:16>(v2991)
  t340 = extract<15:8>(v2991)
  t341 = extract<63:56>(v3475)
  t342 = extract<55:48>(v3475)
  t343 = extract<47:40>(v3475)
  t344 = extract<39:32>(v3475)
  t345 = extract<31:24>(v3475)
  t346 = extract<23:16>(v3475)
  t347 = extract<15:8>(v3475)
  t348 = extract<31:0>(v3519)
  t349 = (v3521 & 0xfffff)
  t350 = (v3539 & 0x7f00000)
  t351 = (v3532 - v3557)
  t352 = (extract<31:0>(v3564) + extract<31:0>(v3595))
  t353 = extract<31:0>(v3661)
  t354 = (v3675 & extract<31:0>(v3668))
  t355 = (v3654 - v3645)
  t356 = ((extract<31:0>(v3661) + extract<31:0>(v3668)) + zext<?>(v3688))
  t357 = (v3654 - v3703)
  t358 = (v3694 - (v3678 + zext<?>(v3712)))
  t359 = extract<63:56>(v3734)
  t360 = extract<55:48>(v3734)
  t361 = extract<47:40>(v3734)
  t362 = extract<39:32>(v3734)
  t363 = extract<31:24>(v3734)
  t364 = extract<23:16>(v3734)
  t365 = extract<15:8>(v3734)
  t366 = (extract<31:0>(v5239) & 0x1)
  t367 = extract<63:56>(v5242)
  t368 = extract<55:48>(v5242)
  t369 = extract<47:40>(v5242)
  t370 = extract<39:32>(v5242)
  t371 = extract<31:24>(v5241)
  t372 = extract<23:16>(v5241)
  t373 = extract<15:8>(v5241)
  t374 = extract<63:56>(v5313)
  t375 = extract<55:48>(v5313)
  t376 = extract<47:40>(v5313)
  t377 = extract<39:32>(v5313)
  t378 = extract<31:24>(v5313)
  t379 = extract<23:16>(v5313)
  t380 = extract<15:8>(v5313)
  t381 = extract<63:56>(v5875)
  t382 = extract<55:48>(v5875)
  t383 = extract<47:40>(v5875)
  t384 = extract<39:32>(v5875)
  t385 = extract<31:24>(v5875)
  t386 = extract<23:16>(v5875)
  t387 = extract<15:8>(v5875)
  t388 = extract<63:56>(v5972)
  t389 = extract<55:48>(v5972)
  t390 = extract<47:40>(v5972)
  t391 = extract<39:32>(v5972)
  t392 = extract<31:24>(v5972)
  t393 = extract<23:16>(v5972)
  t394 = extract<15:8>(v5972)
  t395 = extract<63:56>(v5883)
  t396 = extract<55:48>(v5883)
  t397 = extract<47:40>(v5883)
  t398 = extract<39:32>(v5883)
  t399 = extract<31:24>(v5883)
  t400 = extract<23:16>(v5883)
  t401 = extract<15:8>(v5883)
  t402 = extract<63:56>(v6006)
  t403 = extract<55:48>(v6006)
  t404 = extract<47:40>(v6006)
  t405 = extract<39:32>(v6006)
  t406 = extract<31:24>(v6006)
  t407 = extract<23:16>(v6006)
  t408 = extract<15:8>(v6006)
  t409 = extract<63:56>(v6122)
  t410 = extract<55:48>(v6122)
  t411 = extract<47:40>(v6122)
  t412 = extract<39:32>(v6122)
  t413 = extract<31:24>(v6122)
  t414 = extract<23:16>(v6122)
  t415 = extract<15:8>(v6122)
  t416 = extract<63:56>(v6283)
  t417 = extract<55:48>(v6283)
  t418 = extract<47:40>(v6283)
  t419 = extract<39:32>(v6283)
  t420 = extract<31:24>(v6283)
  t421 = extract<23:16>(v6283)
  t422 = extract<15:8>(v6283)
  t423 = extract<63:56>(v6360)
  t424 = extract<55:48>(v6360)
  t425 = extract<47:40>(v6360)
  t426 = extract<39:32>(v6360)
  t427 = extract<31:24>(v6360)
  t428 = extract<23:16>(v6360)
  t429 = extract<15:8>(v6360)
  t430 = (extract<31:0>(v6643) & 0x3fcfdd)
  t431 = (v6627 - v6620)
  t432 = (extract<31:0>(v6636) + zext<?>(v6660))
  t433 = (v6627 - v6675)
  t434 = (v6666 - (v6650 + zext<?>(v6684)))
  t435 = (v6690 + 0x5fe7ee)
  t436 = extract<63:56>(v6791)
  t437 = extract<55:48>(v6791)
  t438 = extract<47:40>(v6791)
  t439 = extract<39:32>(v6791)
  t440 = extract<31:24>(v6791)
  t441 = extract<23:16>(v6791)
  t442 = extract<15:8>(v6791)
  t443 = extract<63:56>(v6861)
  t444 = extract<55:48>(v6861)
  t445 = extract<47:40>(v6861)
  t446 = extract<39:32>(v6861)
  t447 = extract<31:24>(v6861)
  t448 = extract<23:16>(v6861)
  t449 = extract<15:8>(v6861)
  t450 = extract<63:56>(v6921)
  t451 = extract<55:48>(v6921)
  t452 = extract<47:40>(v6921)
  t453 = extract<39:32>(v6921)
  t454 = extract<31:24>(v6921)
  t455 = extract<23:16>(v6921)
  t456 = extract<15:8>(v6921)
  t457 = extract<31:0>(v6890)
  t458 = extract<63:56>(v7119)
  t459 = extract<55:48>(v7119)
  t460 = extract<47:40>(v7119)
  t461 = extract<39:32>(v7119)
  t462 = extract<31:24>(v7119)
  t463 = extract<23:16>(v7119)
  t464 = extract<15:8>(v7119)
  t465 = extract<63:56>(v7247)
  t466 = extract<55:48>(v7247)
  t467 = extract<47:40>(v7247)
  t468 = extract<39:32>(v7247)
  t469 = extract<31:24>(v7247)
  t470 = extract<23:16>(v7247)
  t471 = extract<15:8>(v7247)
  t472 = extract<63:56>(v7528)
  t473 = extract<55:48>(v7528)
  t474 = extract<47:40>(v7528)
  t475 = extract<39:32>(v7528)
  t476 = extract<31:24>(v7528)
  t477 = extract<23:16>(v7528)
  t478 = extract<15:8>(v7528)
  t479 = extract<63:56>(v7532)
  t480 = extract<55:48>(v7532)
  t481 = extract<47:40>(v7532)
  t482 = extract<39:32>(v7532)
  t483 = extract<31:24>(v7532)
  t484 = extract<23:16>(v7532)
  t485 = extract<15:8>(v7532)
  t486 = extract<63:56>(v7552)
  t487 = extract<55:48>(v7552)
  t488 = extract<47:40>(v7552)
  t489 = extract<39:32>(v7552)
  t490 = extract<31:24>(v7552)
  t491 = extract<23:16>(v7552)
  t492 = extract<15:8>(v7552)
  t493 = extract<63:56>(v7548)
  t494 = extract<55:48>(v7548)
  t495 = extract<47:40>(v7548)
  t496 = extract<39:32>(v7548)
  t497 = extract<31:24>(v7548)
  t498 = extract<23:16>(v7548)
  t499 = extract<15:8>(v7548)
  t500 = extract<63:56>(v7506)
  t501 = extract<55:48>(v7506)
  t502 = extract<47:40>(v7506)
  t503 = extract<39:32>(v7506)
  t504 = extract<31:24>(v7506)
  t505 = extract<23:16>(v7506)
  t506 = extract<15:8>(v7506)
  t507 = extract<63:56>(v7562)
  t508 = extract<55:48>(v7562)
  t509 = extract<47:40>(v7562)
  t510 = extract<39:32>(v7562)
  t511 = extract<31:24>(v7562)
  t512 = extract<23:16>(v7562)
  t513 = extract<15:8>(v7562)
  t514 = extract<63:56>(v7540)
  t515 = extract<55:48>(v7540)
  t516 = extract<47:40>(v7540)
  t517 = extract<39:32>(v7540)
  t518 = extract<31:24>(v7540)
  t519 = extract<23:16>(v7540)
  t520 = extract<15:8>(v7540)
  t521 = extract<63:56>(v7690)
  t522 = extract<55:48>(v7690)
  t523 = extract<47:40>(v7690)
  t524 = extract<39:32>(v7690)
  t525 = extract<31:24>(v7690)
  t526 = extract<23:16>(v7690)
  t527 = extract<15:8>(v7690)
  t528 = extract<63:56>(v7811)
  t529 = extract<55:48>(v7811)
  t530 = extract<47:40>(v7811)
  t531 = extract<39:32>(v7811)
  t532 = extract<31:24>(v7811)
  t533 = extract<23:16>(v7811)
  t534 = extract<15:8>(v7811)
  t535 = extract<63:56>(v7862)
  t536 = extract<55:48>(v7862)
  t537 = extract<47:40>(v7862)
  t538 = extract<39:32>(v7862)
  t539 = extract<31:24>(v7862)
  t540 = extract<23:16>(v7862)
  t541 = extract<15:8>(v7862)
  t542 = extract<7:0>(v7879)
  t543 = (0x2 * extract<7:0>(v7879))
  t544 = (0x3 * extract<7:0>(v7879))
  t545 = (0x4 * extract<7:0>(v7879))
  t546 = (0x5 * extract<7:0>(v7879))
  t547 = (0x6 * extract<7:0>(v7879))
  t548 = (0x7 * extract<7:0>(v7879))
  t549 = (0x8 * extract<7:0>(v7879))
  t550 = (0x9 * extract<7:0>(v7879))
  t551 = (0xa * extract<7:0>(v7879))
  t552 = (0xb * extract<7:0>(v7879))
  t553 = (0xc * extract<7:0>(v7879))
  t554 = (0xd * extract<7:0>(v7879))
  t555 = (0xe * extract<7:0>(v7879))
  t556 = (0xf * extract<7:0>(v7879))
  t557 = (0x10 * extract<7:0>(v7879))
  t558 = (0x11 * extract<7:0>(v7879))
  t559 = (0x12 * extract<7:0>(v7879))
  t560 = (0x13 * extract<7:0>(v7879))
  t561 = (0x14 * extract<7:0>(v7879))
  t562 = (0x15 * extract<7:0>(v7879))
  t563 = (0x16 * extract<7:0>(v7879))
  t564 = (0x17 * extract<7:0>(v7879))
  t565 = (0x18 * extract<7:0>(v7879))
  t566 = (0x19 * extract<7:0>(v7879))
  t567 = (0x1a * extract<7:0>(v7879))
  t568 = (0x1b * extract<7:0>(v7879))
  t569 = (0x1c * extract<7:0>(v7879))
  t570 = (0x1d * extract<7:0>(v7879))
  t571 = (0x1e * extract<7:0>(v7879))
  t572 = (0x1f * extract<7:0>(v7879))
  t573 = (0x20 * extract<7:0>(v7879))
  t574 = (0x21 * extract<7:0>(v7879))
  t575 = (0x22 * extract<7:0>(v7879))
  t576 = (0x23 * extract<7:0>(v7879))
  t577 = (0x24 * extract<7:0>(v7879))
  t578 = (0x25 * extract<7:0>(v7879))
  t579 = (0x26 * extract<7:0>(v7879))
  t580 = (0x27 * extract<7:0>(v7879))
  t581 = (0x28 * extract<7:0>(v7879))
  t582 = (0x29 * extract<7:0>(v7879))
  t583 = (0x2a * extract<7:0>(v7879))
  t584 = (0x2b * extract<7:0>(v7879))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181214233: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808869c7: mov rbp, rsp
    rbp = v2770;

    // 0x1808869d1: mov rdi, r12
    rdi = v2673;

    // 0x1808869d4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808869df: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1808869e8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808869f1: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808869fd: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180886a09: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180886a5b: mov r13, rdi
    r13 = v2792;

    // 0x180886a62: mov rax, qword ptr [rdi + 0x78]
    rax = v2048;

    // 0x180886a6e: mov rax, qword ptr [rdi + 0x80]
    rax = v2049;

    // 0x180886a8a: mov r9, qword ptr [rdi + 0xa0]
    r9 = v2055;

    // 0x180886a91: mov r10, qword ptr [rdi + 0xb8]
    r10 = v2054;

    // 0x180886a98: mov rsi, qword ptr [rdi + 0xc8]
    rsi = v2051;

    // 0x180886a9f: mov r14, qword ptr [rdi + 0xf0]
    r14 = v2247;

    // 0x180886aad: mov rbx, qword ptr [rdi + 0x120]
    rbx = v2058;

    // 0x180886ab8: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x180886ac3: mov rdi, qword ptr [rdi + 0x178]
    rdi = v2057;

    // 0x180886bb6: mov rdi, qword ptr [r8 + r11]
    rdi = v2993;

    // 0x180886bdb: mov rdi, qword ptr [r8 + r11]
    rdi = v2993;

    // 0x180886bfc: mov rdi, r8
    rdi = v3353;

    // 0x180886c03: mov rdi, qword ptr [rdi + r11]
    rdi = v2993;

    // 0x180886c45: mov rdi, qword ptr [r9 + r11]
    rdi = v2993;

    // 0x180886c72: mov rax, qword ptr [rbp - 0x38]
    rax = v2944;

    // 0x180886c9b: mov r13, qword ptr [rbp - 0x30]
    r13 = v2820;

    // 0x180886c9f: mov r9d, r13d
    r9 = t1;

    // 0x180886ca2: and r9d, 0xfffff
    r9 = t2;

    // 0x180886ca9: shl r9, 0xd
    r9 = t3;

    // 0x180886cad: mov r10d, r13d
    r10 = t4;

    // 0x180886cb0: and r10d, 0x7f00000
    r10 = t5;

    // 0x180886cb7: shl r10, 0xd
    r10 = t6;

    // 0x180886cbb: or r10, r9
    r10 = t7;

    // 0x180886cbe: shr r13, 0x1b
    r13 = t8;

    // 0x180886ccc: and rbx, r13
    rbx = t9;

    // 0x180886cd5: seta r14b
    r14 = t10;

    // 0x180886cd9: lea r9, [r14 + rbx]
    r9 = t11;

    // 0x180886cdd: add r13d, r14d
    r13 = t12;

    // 0x180886ce0: shl r13, 0x28
    r13 = t13;

    // 0x180886ce4: or r13, r10
    r13 = t14;

    // 0x180886ce7: mov r10, rdi
    r10 = v3427;

    // 0x180886cea: and r10, r13
    r10 = t15;

    // 0x180886ced: lea rbx, [rdi + r13]
    rbx = t16;

    // 0x180886cf1: mov r14, rbx
    r14 = v3631;

    // 0x180886cf4: sub rbx, r10
    rbx = t17;

    // 0x180886d01: and r10, r13
    r10 = t18;

    // 0x180886d0e: and r14, rdx
    r14 = t19;

    // 0x180886d11: shr rdi, 0x29
    rdi = t20;

    // 0x180886d15: shr r9, 1
    r9 = t21;

    // 0x180886d18: mov eax, edi
    rax = t22;

    // 0x180886d1a: and eax, r9d
    rax = t23;

    // 0x180886d20: adc edi, r9d
    rdi = t24;

    // 0x180886d23: and rbx, rdx
    rbx = t25;

    // 0x180886d29: sbb edi, eax
    rdi = t26;

    // 0x180886d2b: shl rdi, 0x29
    rdi = t27;

    // 0x180886d2f: or rdi, rbx
    rdi = t28;

    // 0x180886d6e: mov rax, rsi
    rax = v3771;

    // 0x180886d8d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2833;

    // 0x180886df0: imul rdx, rsi
    rdx = v3938;

    // 0x180886e30: imul r9, rcx
    r9 = v4015;

    // 0x180886e41: mov r10, qword ptr [rbp - 0x50]
    r10 = v3019;

    // 0x180886e45: mov rdx, r10
    rdx = v4045;

    // 0x180886e48: xor rdx, rax
    rdx = v4043;

    // 0x180886e4f: mov rcx, rdx
    rcx = v4056;

    // 0x180886e56: mov rdi, rdx
    rdi = v4056;

    // 0x180886e74: mov rax, r10
    rax = v4045;

    // 0x180886e77: xor rax, rdx
    rax = v4104;

    // 0x180886e7e: mov rcx, rax
    rcx = v4115;

    // 0x180886e85: mov r9, rax
    r9 = v4115;

    // 0x180886e92: mov rbx, r9
    rbx = v4144;

    // 0x180886e9f: mov r9, r10
    r9 = v4045;

    // 0x180886ea2: mov r14, r10
    r14 = v4045;

    // 0x180886ea5: xor r9, rax
    r9 = v4153;

    // 0x180886eac: mov rcx, r9
    rcx = v4166;

    // 0x180886eb3: mov r10, r9
    r10 = v4166;

    // 0x180886f0a: mov r10, r14
    r10 = v4157;

    // 0x180886f0d: xor r10, rax
    r10 = v4278;

    // 0x180886f14: mov rcx, r10
    rcx = v4289;

    // 0x180886f1b: mov rbx, r10
    rbx = v4289;

    // 0x180886f57: mov r9, r14
    r9 = v4157;

    // 0x180886f5a: xor r9, rax
    r9 = v4381;

    // 0x180886f61: mov rcx, r9
    rcx = v4392;

    // 0x180886f68: mov r10, r9
    r10 = v4392;

    // 0x180886f6f: shr r10, cl
    r10 = v4407;

    // 0x180886fa3: mov r9, rax
    r9 = v4475;

    // 0x180886fb4: mov rax, r15
    rax = v4456;

    // 0x180886fb7: xor rax, r8
    rax = v4495;

    // 0x180886fbe: mov rcx, rax
    rcx = v4506;

    // 0x180886fc5: mov rdi, rax
    rdi = v4506;

    // 0x180886fdc: mov r11, r15
    r11 = v4456;

    // 0x180886fdf: xor r11, r10
    r11 = v4542;

    // 0x180886fe6: mov rcx, r11
    rcx = v4553;

    // 0x180886fed: mov rax, r11
    rax = v4553;

    // 0x18088700f: mov r10, r15
    r10 = v4456;

    // 0x180887012: xor r10, r8
    r10 = v4604;

    // 0x180887019: mov rcx, r10
    rcx = v4615;

    // 0x180887020: mov r11, r10
    r11 = v4615;

    // 0x180887061: sub rdi, rdx
    rdi = v4693;

    // 0x18088706c: imul rdi, r9
    rdi = v4695;

    // 0x180887080: mov r10, r15
    r10 = v4456;

    // 0x180887083: xor r10, r8
    r10 = v4729;

    // 0x18088708a: mov rcx, r10
    rcx = v4740;

    // 0x180887091: mov r11, r10
    r11 = v4740;

    // 0x1808870bb: mov r9, rsi
    r9 = v4811;

    // 0x1808870c8: mov r8, r15
    r8 = v4456;

    // 0x1808870cb: xor r8, rsi
    r8 = v4815;

    // 0x1808870d2: mov rcx, r8
    rcx = v4826;

    // 0x1808870d9: mov r11, r8
    r11 = v4826;

    // 0x1808870f7: add rdi, rdx
    rdi = v4716;

    // 0x18088710e: add r10, rdi
    r10 = v4893;

    // 0x18088711b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2807;

    // 0x18088711f: mov rsi, r9
    rsi = v4933;

    // 0x180887122: xor rsi, rdx
    rsi = t29;

    // 0x180887125: imul rsi, rdx
    rsi = t30;

    // 0x180887129: mov rcx, rsi
    rcx = v4944;

    // 0x18088712c: shr rcx, 0x3c
    rcx = t31;

    // 0x180887130: mov rax, rsi
    rax = v4944;

    // 0x180887133: shr rax, 0x20
    rax = t32;

    // 0x180887137: shr rax, cl
    rax = t33;

    // 0x18088713a: xor rax, rsi
    rax = t34;

    // 0x180887147: mov r8, r9
    r8 = v4933;

    // 0x18088714a: xor r8, rdi
    r8 = t35;

    // 0x18088714d: imul r8, rdi
    r8 = t36;

    // 0x180887151: mov rcx, r8
    rcx = v4991;

    // 0x180887154: shr rcx, 0x3c
    rcx = t37;

    // 0x180887158: mov rsi, r8
    rsi = v4991;

    // 0x18088715b: shr rsi, 0x20
    rsi = t38;

    // 0x18088715f: shr rsi, cl
    rsi = t39;

    // 0x180887162: imul rax, rdx
    rax = t40;

    // 0x180887166: xor rsi, r8
    rsi = t41;

    // 0x180887169: imul rsi, rdi
    rsi = t42;

    // 0x18088716d: xor rsi, rax
    rsi = t43;

    // 0x18088717a: mov rdi, r9
    rdi = v4933;

    // 0x18088717d: xor rdi, rdx
    rdi = t44;

    // 0x180887180: imul rdi, rdx
    rdi = t45;

    // 0x180887184: mov rcx, rdi
    rcx = v5053;

    // 0x180887187: shr rcx, 0x3c
    rcx = t46;

    // 0x18088718b: mov r8, rdi
    r8 = v5053;

    // 0x18088718e: shr r8, 0x20
    r8 = t47;

    // 0x180887192: shr r8, cl
    r8 = t48;

    // 0x18088719f: xor rcx, rsi
    rcx = t49;

    // 0x1808871a2: xor r8, rdi
    r8 = t50;

    // 0x1808871a5: imul r8, rdx
    r8 = t51;

    // 0x1808871a9: xor r8, rax
    r8 = t52;

    // 0x1808871b6: xor rdx, r8
    rdx = t53;

    // 0x1808871b9: or rdx, rcx
    rdx = t54;

    // 0x1808871c6: mov rdi, r9
    rdi = v4933;

    // 0x1808871c9: xor rdi, rsi
    rdi = t55;

    // 0x1808871cc: imul rdi, rsi
    rdi = t56;

    // 0x1808871d0: mov rcx, rdi
    rcx = v5136;

    // 0x1808871d3: shr rcx, 0x3c
    rcx = t57;

    // 0x1808871d7: mov r8, rdi
    r8 = v5136;

    // 0x1808871da: shr r8, 0x20
    r8 = t58;

    // 0x1808871de: shr r8, cl
    r8 = t59;

    // 0x1808871e1: xor r8, rdi
    r8 = t60;

    // 0x1808871e4: imul r8, rsi
    r8 = t61;

    // 0x1808871e8: xor r8, rax
    r8 = t62;

    // 0x1808871f5: xor rcx, r8
    rcx = t63;

    // 0x1808871f8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3975;

    // 0x180887215: imul r8, rsi
    r8 = v5205;

    // 0x180887219: or rcx, rdx
    rcx = t64;

    // 0x180887221: sete cl
    rcx = t65;

    // 0x180887224: and ecx, edi
    rcx = t66;

    // 0x180887226: mov r14, rcx
    r14 = v5242;

    // 0x180887237: mov rsi, r9
    rsi = v4933;

    // 0x18088723a: xor rsi, rdx
    rsi = t67;

    // 0x18088723d: imul rsi, rdx
    rsi = t68;

    // 0x180887241: mov rcx, rsi
    rcx = v5273;

    // 0x180887244: shr rcx, 0x3c
    rcx = t69;

    // 0x180887248: mov rdi, rsi
    rdi = v5273;

    // 0x18088724b: shr rdi, 0x20
    rdi = t70;

    // 0x18088724f: shr rdi, cl
    rdi = t71;

    // 0x180887252: xor rdi, rsi
    rdi = t72;

    // 0x180887255: imul rdi, rdx
    rdi = t73;

    // 0x180887259: xor rdi, rax
    rdi = t74;

    // 0x180887263: mov rax, rdi
    rax = v5313;

    // 0x180887266: sub rax, r10
    rax = t75;

    // 0x180887269: sub rax, r8
    rax = t76;

    // 0x180887276: add rdi, rax
    rdi = t77;

    // 0x180887283: mov rax, r15
    rax = v4456;

    // 0x180887286: xor rax, rsi
    rax = v5359;

    // 0x18088728d: mov rcx, rax
    rcx = v5370;

    // 0x180887294: mov rdx, rax
    rdx = v5370;

    // 0x1808872ab: mov rbx, r15
    rbx = v4456;

    // 0x1808872ae: xor rbx, r11
    rbx = v5406;

    // 0x1808872b5: mov rcx, rbx
    rcx = v5417;

    // 0x1808872bc: mov rax, rbx
    rax = v5417;

    // 0x1808872de: mov r11, r15
    r11 = v4456;

    // 0x1808872e1: xor r11, rsi
    r11 = v5468;

    // 0x1808872e8: mov rcx, r11
    rcx = v5479;

    // 0x1808872ef: mov rbx, r11
    rbx = v5479;

    // 0x18088731d: imul rdi, r14
    rdi = t78;

    // 0x180887331: mov r12, qword ptr [rbp - 0x10]
    r12 = v2892;

    // 0x180887338: lea rdx, [r8 + rdi]
    rdx = t79;

    // 0x18088733c: add rdx, r10
    rdx = t80;

    // 0x180887349: sub rsi, rdx
    rsi = t81;

    // 0x180887368: mov r9, r15
    r9 = v4456;

    // 0x180887372: xor r9, r11
    r9 = v5629;

    // 0x180887379: mov rcx, r9
    rcx = v5651;

    // 0x180887380: mov r14, r9
    r14 = v5651;

    // 0x1808873b4: mov rbx, r9
    rbx = v5721;

    // 0x1808873c1: mov r11, r15
    r11 = v4456;

    // 0x1808873c4: xor r11, r9
    r11 = v5730;

    // 0x1808873cb: mov rcx, r11
    rcx = v5741;

    // 0x1808873d2: mov r14, r11
    r14 = v5741;

    // 0x1808873ed: mov rax, r14
    rax = v5781;

    // 0x1808873f6: sub rax, rdi
    rax = t82;

    // 0x1808873f9: sub rax, rsi
    rax = v5817;

    // 0x180887406: add rcx, rax
    rcx = t83;

    // 0x180887409: add rdx, qword ptr [rbp - 0x98]
    rdx = t84;

    // 0x180887410: add rdx, rsi
    rdx = v5843;

    // 0x18088741d: add rax, rdx
    rax = t85;

    // 0x180887420: mov rsi, rbx
    rsi = v5728;

    // 0x180887427: add rax, rcx
    rax = v5861;

    // 0x18088742a: mov r9, rax
    r9 = v5875;

    // 0x180887434: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4352;

    // 0x180887438: mov r12, qword ptr [rbp - 0x58]
    r12 = v5603;

    // 0x18088743c: or rdx, r12
    rdx = v5896;

    // 0x180887446: or rdx, qword ptr [rbp - 0xb8]
    rdx = v5907;

    // 0x18088744d: mov r14, qword ptr [rbp - 0x68]
    r14 = v4703;

    // 0x180887451: mov rax, r14
    rax = v5921;

    // 0x180887454: mov r11, qword ptr [rbp - 0x60]
    r11 = v5213;

    // 0x18088745b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5242;

    // 0x18088745f: or rax, rbx
    rax = t86;

    // 0x180887462: or rdx, rax
    rdx = t87;

    // 0x180887465: or rdx, rsi
    rdx = v5943;

    // 0x180887468: mov r10, rsi
    r10 = v5869;

    // 0x18088746f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4857;

    // 0x180887473: or rdx, rsi
    rdx = v5950;

    // 0x180887484: imul rcx, rdx
    rcx = t88;

    // 0x180887492: add rdx, rcx
    rdx = t89;

    // 0x180887495: imul rdx, qword ptr [rbp - 0x28]
    rdx = t90;

    // 0x18088749a: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x1808874a5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3019;

    // 0x1808874a9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2820;

    // 0x1808874ad: sub rdx, rcx
    rdx = v6036;

    // 0x1808874b0: mov r9, qword ptr [rbp - 0x70]
    r9 = v4475;

    // 0x1808874b4: or rax, r9
    rax = v5936;

    // 0x1808874b7: or rax, rsi
    rax = v6048;

    // 0x1808874ba: imul rax, rdx
    rax = t91;

    // 0x1808874be: sub r13, rcx
    r13 = v3615;

    // 0x1808874c1: sub r13, rax
    r13 = t92;

    // 0x1808874c4: sub rdx, rax
    rdx = t93;

    // 0x1808874c7: add rax, rcx
    rax = v6062;

    // 0x1808874ce: add rax, r13
    rax = v6090;

    // 0x1808874d1: sub rdx, r13
    rdx = v6082;

    // 0x1808874d8: add rdx, rax
    rdx = v6102;

    // 0x1808874e9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2859;

    // 0x180887517: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3006;

    // 0x18088751b: xor r15, rsi
    r15 = t94;

    // 0x18088751e: and rax, r15
    rax = t95;

    // 0x180887521: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2944;

    // 0x180887525: sub rdi, rax
    rdi = t96;

    // 0x180887528: mov rcx, r9
    rcx = v6046;

    // 0x18088752b: mov r13, r9
    r13 = v6046;

    // 0x180887532: add rax, rcx
    rax = v6190;

    // 0x180887535: sub rdi, rcx
    rdi = v6199;

    // 0x180887538: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4456;

    // 0x18088753f: sub rdx, rax
    rdx = t97;

    // 0x180887542: mov rcx, rdx
    rcx = v6233;

    // 0x180887545: mov r10, rdx
    r10 = v6233;

    // 0x180887548: mov r9, r14
    r9 = v5921;

    // 0x18088754b: imul rcx, r14
    rcx = v6241;

    // 0x18088754f: add rax, rcx
    rax = t98;

    // 0x180887552: sub rdi, rcx
    rdi = t99;

    // 0x180887555: sub r10, rcx
    r10 = t100;

    // 0x180887558: mov r14, qword ptr [rbp - 0x48]
    r14 = v4857;

    // 0x18088755c: mov rcx, r14
    rcx = v6275;

    // 0x180887563: or rbx, r11
    rbx = t101;

    // 0x180887566: mov rdx, rbx
    rdx = v6283;

    // 0x18088756d: or rdx, r12
    rdx = v6290;

    // 0x180887570: sub r10, rcx
    r10 = v6267;

    // 0x180887573: imul r10, rdx
    r10 = t102;

    // 0x180887577: add rax, rcx
    rax = v6251;

    // 0x18088757a: mov rdx, rdi
    rdx = v6259;

    // 0x18088757d: sub rdx, rcx
    rdx = v6330;

    // 0x180887580: add rax, r10
    rax = t103;

    // 0x180887583: sub rdx, r10
    rdx = t104;

    // 0x18088758b: add rdx, rax
    rdx = v6340;

    // 0x180887592: mov r11, qword ptr [rbp - 0x40]
    r11 = v2859;

    // 0x18088759f: shr r15, cl
    r15 = t105;

    // 0x1808875a2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2961;

    // 0x1808875a9: mov rdi, rdx
    rdi = v6405;

    // 0x1808875ac: sub rdi, r15
    rdi = t106;

    // 0x1808875af: mov rax, r13
    rax = v6209;

    // 0x1808875b6: add r15, rax
    r15 = v6398;

    // 0x1808875db: xor r8, rsi
    r8 = t107;

    // 0x1808875de: sub r8, r15
    r8 = t108;

    // 0x1808875e1: imul r8, r9
    r8 = v6479;

    // 0x1808875e5: add rax, r8
    rax = v6487;

    // 0x1808875e8: sub rdi, rax
    rdi = t109;

    // 0x1808875f5: and rax, rdx
    rax = t110;

    // 0x1808875f8: add rax, rax
    rax = t111;

    // 0x180887605: add r9, rdx
    r9 = t112;

    // 0x180887608: mov r10, r9
    r10 = v6526;

    // 0x18088760b: sub r9, rax
    r9 = t113;

    // 0x18088760e: mov r13, r14
    r13 = v6275;

    // 0x18088762f: xor rcx, rsi
    rcx = t114;

    // 0x180887632: sub rcx, r15
    rcx = t115;

    // 0x180887635: sub rcx, r8
    rcx = t116;

    // 0x180887638: sub rcx, r13
    rcx = v6584;

    // 0x18088763b: imul rcx, rbx
    rcx = t117;

    // 0x18088763f: lea r11, [r15 + r8]
    r11 = t118;

    // 0x180887643: lea rbx, [rcx + r13]
    rbx = v6600;

    // 0x180887647: add r11, rbx
    r11 = t119;

    // 0x18088764a: mov r14, rdx
    r14 = v6405;

    // 0x180887657: and r14, rsi
    r14 = t120;

    // 0x18088765a: and r10, rsi
    r10 = t121;

    // 0x18088765d: mov rax, rdx
    rax = v6405;

    // 0x180887660: shr rax, 0x29
    rax = t122;

    // 0x180887664: shr rdx, 0x28
    rdx = t123;

    // 0x180887668: and edx, 0x3fcfdd
    rdx = t124;

    // 0x180887671: adc eax, 0
    rax = t125;

    // 0x180887674: and r9, rsi
    r9 = t126;

    // 0x18088767a: sbb eax, edx
    rax = t127;

    // 0x18088767c: sub r9, r15
    r9 = t128;

    // 0x18088767f: add eax, 0x5fe7ee
    rax = t129;

    // 0x180887684: shl rax, 0x29
    rax = t130;

    // 0x180887688: add r9, rax
    r9 = t131;

    // 0x18088768b: sub r9, r8
    r9 = t132;

    // 0x18088768e: sub r9, r13
    r9 = v6731;

    // 0x180887691: sub r9, rcx
    r9 = t133;

    // 0x180887694: sub rdi, rbx
    rdi = t134;

    // 0x180887697: mov r10, qword ptr [rbp - 0x58]
    r10 = v5603;

    // 0x18088769f: add r11, r9
    r11 = v6608;

    // 0x1808876a2: sub rdi, r9
    rdi = v6755;

    // 0x1808876a5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5869;

    // 0x1808876ad: add rdi, r11
    rdi = v6769;

    // 0x1808876b0: mov r14, qword ptr [rbp - 0x78]
    r14 = v2792;

    // 0x1808876c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v5972;

    // 0x1808876c9: imul rax, r8
    rax = t135;

    // 0x1808876d7: add rcx, rax
    rcx = t136;

    // 0x1808876f3: imul rax, r8
    rax = t137;

    // 0x180887701: add rcx, rax
    rcx = t138;

    // 0x180887704: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t139;

    // 0x180887713: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2961;

    // 0x18088771a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3006;

    // 0x18088771e: sub rdx, rcx
    rdx = t140;

    // 0x180887721: mov al, byte ptr [rbp - 3]
    rax = t141;

    // 0x180887724: mov bl, byte ptr [rbp - 1]
    rbx = t142;

    // 0x180887727: or al, bl
    rax = t143;

    // 0x18088772f: or rax, rsi
    rax = v6901;

    // 0x180887732: mov r11, rsi
    r11 = v6785;

    // 0x180887735: imul rax, rdx
    rax = v6880;

    // 0x180887739: add rax, rcx
    rax = t144;

    // 0x180887743: mov rax, qword ptr [rbp - 0x50]
    rax = v3019;

    // 0x180887747: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6433;

    // 0x18088775b: mov eax, ebx
    rax = t145;

    // 0x18088775d: or al, byte ptr [rbp - 2]
    rax = t146;

    // 0x180887766: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4857;

    // 0x18088776a: or rdi, rbx
    rdi = v6981;

    // 0x180887771: mov rax, rcx
    rax = v6942;

    // 0x180887774: add rax, rdi
    rax = v6994;

    // 0x18088777a: mov rdx, rax
    rdx = v6996;

    // 0x18088778a: imul rax, qword ptr [rbp - 0x30]
    rax = t147;

    // 0x1808877a0: sub rcx, rax
    rcx = t148;

    // 0x1808877ad: add rdx, rcx
    rdx = t149;

    // 0x1808877b0: sub rsi, rax
    rsi = t150;

    // 0x1808877b3: sub rsi, rdi
    rsi = v7063;

    // 0x1808877b6: add rdi, qword ptr [rbp - 0x38]
    rdi = v6453;

    // 0x1808877ba: add rdi, rax
    rdi = t151;

    // 0x1808877c1: sub rsi, rdx
    rsi = v7071;

    // 0x1808877c4: add rdi, rdx
    rdi = v7087;

    // 0x1808877cb: add rdi, rsi
    rdi = v7107;

    // 0x1808877df: imul rax, r8
    rax = t152;

    // 0x1808877ed: add rcx, rax
    rcx = t153;

    // 0x1808877ff: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4214;

    // 0x180887806: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5313;

    // 0x18088780d: sub rdx, rcx
    rdx = t154;

    // 0x18088781a: add rax, rdx
    rax = t155;

    // 0x18088781d: mov r9, qword ptr [rbp - 0x20]
    r9 = v5242;

    // 0x180887821: imul rax, r9
    rax = t156;

    // 0x180887825: add rax, rcx
    rax = t157;

    // 0x180887828: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5781;

    // 0x18088782f: sub rdx, rax
    rdx = t158;

    // 0x18088783c: add rcx, rdx
    rcx = t159;

    // 0x18088783f: add rax, qword ptr [rbp - 0x98]
    rax = t160;

    // 0x180887850: add rdx, rax
    rdx = t161;

    // 0x180887857: add rdx, rcx
    rdx = v7235;

    // 0x18088786b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4475;

    // 0x18088788b: add rcx, rdx
    rcx = v7280;

    // 0x18088788e: imul rcx, qword ptr [rbp - 0x68]
    rcx = v7282;

    // 0x1808878a7: sub rdx, rsi
    rdx = v7294;

    // 0x1808878b7: imul rdi, qword ptr [rbp - 0x60]
    rdi = v7326;

    // 0x1808878cc: imul r8, r9
    r8 = t162;

    // 0x1808878d0: sub rdx, r8
    rdx = t163;

    // 0x1808878dd: add r9, rdx
    r9 = t164;

    // 0x1808878e4: sub rdx, r9
    rdx = v7360;

    // 0x1808878f1: add r10, rdx
    r10 = t165;

    // 0x1808878f8: add rax, qword ptr [rbp - 0x90]
    rax = v2833;

    // 0x180887902: add rax, rsi
    rax = v7412;

    // 0x180887908: add rax, r8
    rax = t166;

    // 0x18088790b: add rax, r9
    rax = v7436;

    // 0x18088790e: add rax, r10
    rax = v7444;

    // 0x18088791b: add rcx, rax
    rcx = t167;

    // 0x18088791e: add rcx, qword ptr [rbp - 0xb0]
    rcx = t168;

    // 0x180887925: mov r12, r14
    r12 = v6799;

    // 0x18088792f: pop rbp
    rbp = v2057;

    // 0x18039ec88: mov rsp, r12
    rsp = v7478;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6006;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6122;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6360;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6791;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6830;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6861;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6921;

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
    rax = v7119;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7154;

    // 0x1801a2687: mov rbx, rdx
    rbx = v7522;

    // 0x1801a268a: mov rax, rcx
    rax = v7520;

    // 0x1801a26a1: mov r8, rbx
    r8 = v7688;

    // 0x1801a26a4: imul r8, rdx
    r8 = t169;

    // 0x1801a26a8: mov r13, r8
    r13 = v7698;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t170;

    // 0x1801a26af: mov rcx, r8
    rcx = v7698;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t171;

    // 0x1801a26b6: shr r13, cl
    r13 = t172;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t173;

    // 0x1801a26d0: imul r13, rdx
    r13 = t174;

    // 0x1801a26d4: xor r13, rbx
    r13 = t175;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t176;

    // 0x1801a2706: neg rax
    rax = t177;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t178;

    // 0x1801a2722: neg rax
    rax = t179;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t180;

    // 0x1801a2739: mov rdx, r9
    rdx = v7811;

    // 0x1801a273c: neg rdx
    rdx = t181;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t182;

    // 0x1801a275b: xor rsi, rbx
    rsi = t183;

    // 0x1801a275e: xor rsi, rax
    rsi = t184;

    // 0x1801a2761: imul r10, r13
    r10 = t185;

    // 0x1801a2774: sub rax, r10
    rax = t186;

    // 0x1801a2777: mov r8, rsi
    r8 = v7855;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee7f = t194;
    *(uint8_t*)0x7fff001fee7e = t195;
    *(uint8_t*)0x7fff001fee7d = t196;
    *(uint8_t*)0x7fff001fee7c = t197;
    *(uint8_t*)0x7fff001fee7b = t198;
    *(uint8_t*)0x7fff001fee7a = t199;
    *(uint8_t*)0x7fff001fee79 = t200;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t215;
    *(uint8_t*)0x7fff001feec6 = t216;
    *(uint8_t*)0x7fff001feec5 = t217;
    *(uint8_t*)0x7fff001feec4 = t218;
    *(uint8_t*)0x7fff001feec3 = t219;
    *(uint8_t*)0x7fff001feec2 = t220;
    *(uint8_t*)0x7fff001feec1 = t221;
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
    *(uint8_t*)0x7fff001feee7 = t222;
    *(uint8_t*)0x7fff001feee6 = t223;
    *(uint8_t*)0x7fff001feee5 = t224;
    *(uint8_t*)0x7fff001feee4 = t225;
    *(uint8_t*)0x7fff001feee3 = t226;
    *(uint8_t*)0x7fff001feee2 = t227;
    *(uint8_t*)0x7fff001feee1 = t228;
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
    *(uint8_t*)0x7fff001feeff = t229;
    *(uint8_t*)0x7fff001feefe = t230;
    *(uint8_t*)0x7fff001feefd = t231;
    *(uint8_t*)0x7fff001feefc = t232;
    *(uint8_t*)0x7fff001feefb = t233;
    *(uint8_t*)0x7fff001feefa = t234;
    *(uint8_t*)0x7fff001feef9 = t235;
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
    *(uint8_t*)0x7fff001fef0f = t236;
    *(uint8_t*)0x7fff001fef0e = t237;
    *(uint8_t*)0x7fff001fef0d = t238;
    *(uint8_t*)0x7fff001fef0c = t239;
    *(uint8_t*)0x7fff001fef0b = t240;
    *(uint8_t*)0x7fff001fef0a = t241;
    *(uint8_t*)0x7fff001fef09 = t242;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t243;
    *(uint8_t*)0x7fff001fef36 = t244;
    *(uint8_t*)0x7fff001fef35 = t245;
    *(uint8_t*)0x7fff001fef34 = t246;
    *(uint8_t*)0x7fff001fef33 = t247;
    *(uint8_t*)0x7fff001fef32 = t248;
    *(uint8_t*)0x7fff001fef31 = t249;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef7f = t257;
    *(uint8_t*)0x7fff001fef7e = t258;
    *(uint8_t*)0x7fff001fef7d = t259;
    *(uint8_t*)0x7fff001fef7c = t260;
    *(uint8_t*)0x7fff001fef7b = t261;
    *(uint8_t*)0x7fff001fef7a = t262;
    *(uint8_t*)0x7fff001fef79 = t263;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t264;
    *(uint8_t*)0x7fff001fefbe = t265;
    *(uint8_t*)0x7fff001fefbd = t266;
    *(uint8_t*)0x7fff001fefbc = t267;
    *(uint8_t*)0x7fff001fefbb = t268;
    *(uint8_t*)0x7fff001fefba = t269;
    *(uint8_t*)0x7fff001fefb9 = t270;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180400c89: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181214244: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181214255: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808869c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808869d8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x6e;
    *(uint8_t*)0x7fff001fed9e = 0x54;
    *(uint8_t*)0x7fff001fed9d = 0x1f;
    *(uint8_t*)0x7fff001fed9c = 0x2c;
    *(uint8_t*)0x7fff001fed9b = 0x93;
    *(uint8_t*)0x7fff001fed9a = 0x9f;
    *(uint8_t*)0x7fff001fed99 = 0x8a;
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x1808869e4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x1808869ed: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t278;
    *(uint8_t*)0x7fff001fee06 = t279;
    *(uint8_t*)0x7fff001fee05 = t280;
    *(uint8_t*)0x7fff001fee04 = t281;
    *(uint8_t*)0x7fff001fee03 = t282;
    *(uint8_t*)0x7fff001fee02 = t283;
    *(uint8_t*)0x7fff001fee01 = t284;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1808869f6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v2833;

    // 0x180886a05: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x180886a1b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf73e0a1216a28f51;

    // 0x180886a1e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180886a2e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf73e0a1216a28f52;

    // 0x180886a5e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x180886a66: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v2944;

    // 0x180886a75: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t292;
    *(uint8_t*)0x7fff001fedae = t293;
    *(uint8_t*)0x7fff001fedad = t294;
    *(uint8_t*)0x7fff001fedac = t295;
    *(uint8_t*)0x7fff001fedab = t296;
    *(uint8_t*)0x7fff001fedaa = t297;
    *(uint8_t*)0x7fff001feda9 = t298;
    *(uint64_t*)0x7fff001feda8 = v2961;

    // 0x180886a83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2974;

    // 0x180886aa6: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t299;
    *(uint8_t*)0x7fff001fed5e = t300;
    *(uint8_t*)0x7fff001fed5d = t301;
    *(uint8_t*)0x7fff001fed5c = t302;
    *(uint8_t*)0x7fff001fed5b = t303;
    *(uint8_t*)0x7fff001fed5a = t304;
    *(uint8_t*)0x7fff001fed59 = t305;
    *(uint64_t*)0x7fff001fed58 = v2993;

    // 0x180886ab4: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t306;
    *(uint8_t*)0x7fff001fedb6 = t307;
    *(uint8_t*)0x7fff001fedb5 = t308;
    *(uint8_t*)0x7fff001fedb4 = t309;
    *(uint8_t*)0x7fff001fedb3 = t310;
    *(uint8_t*)0x7fff001fedb2 = t311;
    *(uint8_t*)0x7fff001fedb1 = t312;
    *(uint64_t*)0x7fff001fedb0 = v3006;

    // 0x180886abf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3019;

    // 0x180886ad1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3034;

    // 0x180886ad8: mov qword ptr [r8 + r11], r9
    *(uint8_t*)0x7fff001fed47 = t313;
    *(uint8_t*)0x7fff001fed46 = t314;
    *(uint8_t*)0x7fff001fed45 = t315;
    *(uint8_t*)0x7fff001fed44 = t316;
    *(uint8_t*)0x7fff001fed43 = t317;
    *(uint8_t*)0x7fff001fed42 = t318;
    *(uint8_t*)0x7fff001fed41 = t319;
    *(uint64_t*)0x7fff001fed40 = v2987;

    // 0x180886afd: mov qword ptr [r9 + r11], r10
    *(uint8_t*)0x7fff001fed47 = t320;
    *(uint8_t*)0x7fff001fed46 = t321;
    *(uint8_t*)0x7fff001fed45 = t322;
    *(uint8_t*)0x7fff001fed44 = t323;
    *(uint8_t*)0x7fff001fed43 = t324;
    *(uint8_t*)0x7fff001fed42 = t325;
    *(uint8_t*)0x7fff001fed41 = t326;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x180886b22: mov qword ptr [r9 + r11], rbx
    *(uint8_t*)0x7fff001fed47 = t306;
    *(uint8_t*)0x7fff001fed46 = t307;
    *(uint8_t*)0x7fff001fed45 = t308;
    *(uint8_t*)0x7fff001fed44 = t309;
    *(uint8_t*)0x7fff001fed43 = t310;
    *(uint8_t*)0x7fff001fed42 = t311;
    *(uint8_t*)0x7fff001fed41 = t312;
    *(uint64_t*)0x7fff001fed40 = v3006;

    // 0x180886b47: mov qword ptr [r9 + r11], rdx
    *(uint8_t*)0x7fff001fed47 = t271;
    *(uint8_t*)0x7fff001fed46 = t272;
    *(uint8_t*)0x7fff001fed45 = t273;
    *(uint8_t*)0x7fff001fed44 = t274;
    *(uint8_t*)0x7fff001fed43 = t275;
    *(uint8_t*)0x7fff001fed42 = t276;
    *(uint8_t*)0x7fff001fed41 = t277;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x180886b6c: mov qword ptr [r9 + r11], rdi
    *(uint8_t*)0x7fff001fed47 = t327;
    *(uint8_t*)0x7fff001fed46 = t328;
    *(uint8_t*)0x7fff001fed45 = t329;
    *(uint8_t*)0x7fff001fed44 = t330;
    *(uint8_t*)0x7fff001fed43 = t331;
    *(uint8_t*)0x7fff001fed42 = t332;
    *(uint8_t*)0x7fff001fed41 = t333;
    *(uint64_t*)0x7fff001fed40 = v3032;

    // 0x180886b91: mov qword ptr [r8 + r11], r14
    *(uint8_t*)0x7fff001fed47 = t299;
    *(uint8_t*)0x7fff001fed46 = t300;
    *(uint8_t*)0x7fff001fed45 = t301;
    *(uint8_t*)0x7fff001fed44 = t302;
    *(uint8_t*)0x7fff001fed43 = t303;
    *(uint8_t*)0x7fff001fed42 = t304;
    *(uint8_t*)0x7fff001fed41 = t305;
    *(uint64_t*)0x7fff001fed40 = v2993;

    // 0x180886c4d: mov qword ptr [r10 + r11], rsi
    *(uint8_t*)0x7fff001fed47 = t334;
    *(uint8_t*)0x7fff001fed46 = t335;
    *(uint8_t*)0x7fff001fed45 = t336;
    *(uint8_t*)0x7fff001fed44 = t337;
    *(uint8_t*)0x7fff001fed43 = t338;
    *(uint8_t*)0x7fff001fed42 = t339;
    *(uint8_t*)0x7fff001fed41 = t340;
    *(uint64_t*)0x7fff001fed40 = v2991;

    // 0x180886c76: mov qword ptr [r9 + r11], rax
    *(uint8_t*)0x7fff001fed47 = t341;
    *(uint8_t*)0x7fff001fed46 = t342;
    *(uint8_t*)0x7fff001fed45 = t343;
    *(uint8_t*)0x7fff001fed44 = t344;
    *(uint8_t*)0x7fff001fed43 = t345;
    *(uint8_t*)0x7fff001fed42 = t346;
    *(uint8_t*)0x7fff001fed41 = t347;
    *(uint64_t*)0x7fff001fed40 = v3475;

    // 0x180886c9f: mov r9d, r13d
    *(bytes<0>*)<sym> = t348;

    // 0x180886ca2: and r9d, 0xfffff
    *(bytes<0>*)<sym> = t349;

    // 0x180886cad: mov r10d, r13d
    *(bytes<0>*)<sym> = t348;

    // 0x180886cb0: and r10d, 0x7f00000
    *(bytes<0>*)<sym> = t350;

    // 0x180886cd2: cmp r9, r10
    *(bytes<0>*)<sym> = t351;

    // 0x180886cdd: add r13d, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x180886d18: mov eax, edi
    *(bytes<0>*)<sym> = t353;

    // 0x180886d1a: and eax, r9d
    *(bytes<0>*)<sym> = t354;

    // 0x180886d1d: cmp r14, r10
    *(bytes<0>*)<sym> = t355;

    // 0x180886d20: adc edi, r9d
    *(bytes<0>*)<sym> = t356;

    // 0x180886d26: cmp r14, rbx
    *(bytes<0>*)<sym> = t357;

    // 0x180886d29: sbb edi, eax
    *(bytes<0>*)<sym> = t358;

    // 0x180886d32: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fed47 = t359;
    *(uint8_t*)0x7fff001fed46 = t360;
    *(uint8_t*)0x7fff001fed45 = t361;
    *(uint8_t*)0x7fff001fed44 = t362;
    *(uint8_t*)0x7fff001fed43 = t363;
    *(uint8_t*)0x7fff001fed42 = t364;
    *(uint8_t*)0x7fff001fed41 = t365;
    *(uint64_t*)0x7fff001fed40 = v3734;

    // 0x180886d74: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x180886d7c: mov qword ptr [rax + r11], rdx
    *(uint64_t*)0x7fff001fed40 = v3790;

    // 0x180886dab: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7fff001fed47 = 0x10;
    *(uint8_t*)0x7fff001fed46 = 0xd;
    *(uint8_t*)0x7fff001fed45 = 0xd;
    *(uint8_t*)0x7fff001fed44 = 0xa6;
    *(uint8_t*)0x7fff001fed43 = 0xa9;
    *(uint8_t*)0x7fff001fed42 = 0x84;
    *(uint8_t*)0x7fff001fed41 = 0x85;
    *(uint64_t*)0x7fff001fed40 = v3771;

    // 0x180886db9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x86779df097729e79;

    // 0x180886dbc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180886dcc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x86779df097729e7a;

    // 0x180886e03: cmp r12, rax
    *(bytes<0>*)<sym> = 0x617b72c9ebf744a;

    // 0x180886e09: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3975;

    // 0x180886ed0: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x35;
    *(uint8_t*)0x7fff001fed66 = 0xe;
    *(uint8_t*)0x7fff001fed65 = 0x31;
    *(uint8_t*)0x7fff001fed64 = 0x84;
    *(uint8_t*)0x7fff001fed63 = 0x6;
    *(uint8_t*)0x7fff001fed62 = 0x8;
    *(uint8_t*)0x7fff001fed61 = 0xc6;
    *(uint64_t*)0x7fff001fed60 = v4214;

    // 0x180886ef9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4265;

    // 0x180886f41: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4352;

    // 0x180886f88: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4e571a325e39937a;

    // 0x180886f92: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4458;

    // 0x180886fa6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4475;

    // 0x180887068: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4703;

    // 0x1808870b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x709b2201b51ea110;

    // 0x1808870e9: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4857;

    // 0x180887211: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5213;

    // 0x180887224: and ecx, edi
    *(bytes<0>*)<sym> = t366;

    // 0x180887229: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t367;
    *(uint8_t*)0x7fff001fee16 = t368;
    *(uint8_t*)0x7fff001fee15 = t369;
    *(uint8_t*)0x7fff001fee14 = t370;
    *(uint8_t*)0x7fff001fee13 = t371;
    *(uint8_t*)0x7fff001fee12 = t372;
    *(uint8_t*)0x7fff001fee11 = t373;
    *(uint64_t*)0x7fff001fee10 = v5242;

    // 0x18088725c: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t374;
    *(uint8_t*)0x7fff001fed6e = t375;
    *(uint8_t*)0x7fff001fed6d = t376;
    *(uint8_t*)0x7fff001fed6c = t377;
    *(uint8_t*)0x7fff001fed6b = t378;
    *(uint8_t*)0x7fff001fed6a = t379;
    *(uint8_t*)0x7fff001fed69 = t380;
    *(uint64_t*)0x7fff001fed68 = v5313;

    // 0x180887321: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0xeb;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xf4;
    *(uint8_t*)0x7fff001fedf4 = 0xae;
    *(uint8_t*)0x7fff001fedf3 = 0xe9;
    *(uint8_t*)0x7fff001fedf2 = 0x6d;
    *(uint8_t*)0x7fff001fedf1 = 0x8d;
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x18088732b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x6a;

    // 0x180887350: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5603;

    // 0x18088736b: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4456;

    // 0x1808873a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8280ad02ea2a9615;

    // 0x1808873e6: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0xd6;
    *(uint8_t*)0x7fff001fed8e = 0xe;
    *(uint8_t*)0x7fff001fed8d = 0xc3;
    *(uint8_t*)0x7fff001fed8c = 0x54;
    *(uint8_t*)0x7fff001fed8b = 0x1a;
    *(uint8_t*)0x7fff001fed8a = 0xb1;
    *(uint8_t*)0x7fff001fed89 = 0xab;
    *(uint64_t*)0x7fff001fed88 = v5781;

    // 0x18088742d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t381;
    *(uint8_t*)0x7fff001fed86 = t382;
    *(uint8_t*)0x7fff001fed85 = t383;
    *(uint8_t*)0x7fff001fed84 = t384;
    *(uint8_t*)0x7fff001fed83 = t385;
    *(uint8_t*)0x7fff001fed82 = t386;
    *(uint8_t*)0x7fff001fed81 = t387;
    *(uint64_t*)0x7fff001fed80 = v5875;

    // 0x18088746b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5869;

    // 0x180887476: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t388;
    *(uint8_t*)0x7fff001fee1e = t389;
    *(uint8_t*)0x7fff001fee1d = t390;
    *(uint8_t*)0x7fff001fee1c = t391;
    *(uint8_t*)0x7fff001fee1b = t392;
    *(uint8_t*)0x7fff001fee1a = t393;
    *(uint8_t*)0x7fff001fee19 = t394;
    *(uint64_t*)0x7fff001fee18 = v5972;

    // 0x18088749e: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t395;
    *(uint8_t*)0x7fff001fee46 = t396;
    *(uint8_t*)0x7fff001fee45 = t397;
    *(uint8_t*)0x7fff001fee44 = t398;
    *(uint8_t*)0x7fff001fee43 = t399;
    *(uint8_t*)0x7fff001fee42 = t400;
    *(uint8_t*)0x7fff001fee41 = t401;
    *(uint64_t*)0x7fff001fee40 = v5883;

    // 0x1808874a1: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t402;
    *(uint8_t*)0x7fff001fee4e = t403;
    *(uint8_t*)0x7fff001fee4d = t404;
    *(uint8_t*)0x7fff001fee4c = t405;
    *(uint8_t*)0x7fff001fee4b = t406;
    *(uint8_t*)0x7fff001fee4a = t407;
    *(uint8_t*)0x7fff001fee49 = t408;
    *(uint64_t*)0x7fff001fee48 = v6006;

    // 0x1808874db: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t409;
    *(uint8_t*)0x7fff001fee7e = t410;
    *(uint8_t*)0x7fff001fee7d = t411;
    *(uint8_t*)0x7fff001fee7c = t412;
    *(uint8_t*)0x7fff001fee7b = t413;
    *(uint8_t*)0x7fff001fee7a = t414;
    *(uint8_t*)0x7fff001fee79 = t415;
    *(uint64_t*)0x7fff001fee78 = v6122;

    // 0x180887569: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t416;
    *(uint8_t*)0x7fff001fee06 = t417;
    *(uint8_t*)0x7fff001fee05 = t418;
    *(uint8_t*)0x7fff001fee04 = t419;
    *(uint8_t*)0x7fff001fee03 = t420;
    *(uint8_t*)0x7fff001fee02 = t421;
    *(uint8_t*)0x7fff001fee01 = t422;
    *(uint64_t*)0x7fff001fee00 = v6283;

    // 0x18088758e: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t423;
    *(uint8_t*)0x7fff001feebe = t424;
    *(uint8_t*)0x7fff001feebd = t425;
    *(uint8_t*)0x7fff001feebc = t426;
    *(uint8_t*)0x7fff001feebb = t427;
    *(uint8_t*)0x7fff001feeba = t428;
    *(uint8_t*)0x7fff001feeb9 = t429;
    *(uint64_t*)0x7fff001feeb8 = v6360;

    // 0x1808875c6: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xde;
    *(uint8_t*)0x7fff001fee0e = 0x5e;
    *(uint8_t*)0x7fff001fee0d = 0xb3;
    *(uint8_t*)0x7fff001fee0c = 0x7e;
    *(uint8_t*)0x7fff001fee0b = 0xdd;
    *(uint8_t*)0x7fff001fee0a = 0xe;
    *(uint8_t*)0x7fff001fee09 = 0x92;
    *(uint64_t*)0x7fff001fee08 = v6433;

    // 0x1808875d7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xe;
    *(uint8_t*)0x7fff001fedfe = 0xc6;
    *(uint8_t*)0x7fff001fedfd = 0xaf;
    *(uint8_t*)0x7fff001fedfc = 0x5d;
    *(uint8_t*)0x7fff001fedfb = 0x4a;
    *(uint8_t*)0x7fff001fedfa = 0xca;
    *(uint8_t*)0x7fff001fedf9 = 0xb1;
    *(uint64_t*)0x7fff001fedf8 = v6453;

    // 0x180887668: and edx, 0x3fcfdd
    *(bytes<0>*)<sym> = t430;

    // 0x18088766e: cmp r10, r14
    *(bytes<0>*)<sym> = t431;

    // 0x180887671: adc eax, 0
    *(bytes<0>*)<sym> = t432;

    // 0x180887677: cmp r10, r9
    *(bytes<0>*)<sym> = t433;

    // 0x18088767a: sbb eax, edx
    *(bytes<0>*)<sym> = t434;

    // 0x18088767f: add eax, 0x5fe7ee
    *(bytes<0>*)<sym> = t435;

    // 0x1808876b4: mov qword ptr [r14 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v6791;

    // 0x1808876e2: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6830;

    // 0x18088770c: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t443;
    *(uint8_t*)0x7fff001fef36 = t444;
    *(uint8_t*)0x7fff001fef35 = t445;
    *(uint8_t*)0x7fff001fef34 = t446;
    *(uint8_t*)0x7fff001fef33 = t447;
    *(uint8_t*)0x7fff001fef32 = t448;
    *(uint8_t*)0x7fff001fef31 = t449;
    *(uint64_t*)0x7fff001fef30 = v6861;

    // 0x18088773c: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t450;
    *(uint8_t*)0x7fff001fef66 = t451;
    *(uint8_t*)0x7fff001fef65 = t452;
    *(uint8_t*)0x7fff001fef64 = t453;
    *(uint8_t*)0x7fff001fef63 = t454;
    *(uint8_t*)0x7fff001fef62 = t455;
    *(uint8_t*)0x7fff001fef61 = t456;
    *(uint64_t*)0x7fff001fef60 = v6921;

    // 0x18088775b: mov eax, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x1808877ce: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
    *(uint64_t*)0x7fff001fefb0 = v7119;

    // 0x1808877f8: mov qword ptr [r14 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7154;

    // 0x18088785a: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t465;
    *(uint8_t*)0x7fff001fefde = t466;
    *(uint8_t*)0x7fff001fefdd = t467;
    *(uint8_t*)0x7fff001fefdc = t468;
    *(uint8_t*)0x7fff001fefdb = t469;
    *(uint8_t*)0x7fff001fefda = t470;
    *(uint8_t*)0x7fff001fefd9 = t471;
    *(uint64_t*)0x7fff001fefd8 = v7247;

    // 0x18039ec8b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x18039ec90;

    // 0x18039ec98: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x18039ec9d;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t472;
    *(uint8_t*)0x7fff001feff6 = t473;
    *(uint8_t*)0x7fff001feff5 = t474;
    *(uint8_t*)0x7fff001feff4 = t475;
    *(uint8_t*)0x7fff001feff3 = t476;
    *(uint8_t*)0x7fff001feff2 = t477;
    *(uint8_t*)0x7fff001feff1 = t478;
    *(uint64_t*)0x7fff001feff0 = v7528;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t479;
    *(uint8_t*)0x7fff001fefee = t480;
    *(uint8_t*)0x7fff001fefed = t481;
    *(uint8_t*)0x7fff001fefec = t482;
    *(uint8_t*)0x7fff001fefeb = t483;
    *(uint8_t*)0x7fff001fefea = t484;
    *(uint8_t*)0x7fff001fefe9 = t485;
    *(uint64_t*)0x7fff001fefe8 = v7532;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t486;
    *(uint8_t*)0x7fff001fefe6 = t487;
    *(uint8_t*)0x7fff001fefe5 = t488;
    *(uint8_t*)0x7fff001fefe4 = t489;
    *(uint8_t*)0x7fff001fefe3 = t490;
    *(uint8_t*)0x7fff001fefe2 = t491;
    *(uint8_t*)0x7fff001fefe1 = t492;
    *(uint64_t*)0x7fff001fefe0 = v7552;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7542;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t493;
    *(uint8_t*)0x7fff001fefd6 = t494;
    *(uint8_t*)0x7fff001fefd5 = t495;
    *(uint8_t*)0x7fff001fefd4 = t496;
    *(uint8_t*)0x7fff001fefd3 = t497;
    *(uint8_t*)0x7fff001fefd2 = t498;
    *(uint8_t*)0x7fff001fefd1 = t499;
    *(uint64_t*)0x7fff001fefd0 = v7548;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t500;
    *(uint8_t*)0x7fff001fefce = t501;
    *(uint8_t*)0x7fff001fefcd = t502;
    *(uint8_t*)0x7fff001fefcc = t503;
    *(uint8_t*)0x7fff001fefcb = t504;
    *(uint8_t*)0x7fff001fefca = t505;
    *(uint8_t*)0x7fff001fefc9 = t506;
    *(uint64_t*)0x7fff001fefc8 = v7506;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t507;
    *(uint8_t*)0x7fff001fefc6 = t508;
    *(uint8_t*)0x7fff001fefc5 = t509;
    *(uint8_t*)0x7fff001fefc4 = t510;
    *(uint8_t*)0x7fff001fefc3 = t511;
    *(uint8_t*)0x7fff001fefc2 = t512;
    *(uint8_t*)0x7fff001fefc1 = t513;
    *(uint64_t*)0x7fff001fefc0 = v7562;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t514;
    *(uint8_t*)0x7fff001fefbe = t515;
    *(uint8_t*)0x7fff001fefbd = t516;
    *(uint8_t*)0x7fff001fefbc = t517;
    *(uint8_t*)0x7fff001fefbb = t518;
    *(uint8_t*)0x7fff001fefba = t519;
    *(uint8_t*)0x7fff001fefb9 = t520;
    *(uint64_t*)0x7fff001fefb8 = v7540;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
    *(uint64_t*)0x7fff001fefb0 = v7690;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t528;
    *(uint8_t*)0x7fff001fef5e = t529;
    *(uint8_t*)0x7fff001fef5d = t530;
    *(uint8_t*)0x7fff001fef5c = t531;
    *(uint8_t*)0x7fff001fef5b = t532;
    *(uint8_t*)0x7fff001fef5a = t533;
    *(uint8_t*)0x7fff001fef59 = t534;
    *(uint64_t*)0x7fff001fef58 = v7811;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t535;
    *(uint8_t*)0x7fff001fefa6 = t536;
    *(uint8_t*)0x7fff001fefa5 = t537;
    *(uint8_t*)0x7fff001fefa4 = t538;
    *(uint8_t*)0x7fff001fefa3 = t539;
    *(uint8_t*)0x7fff001fefa2 = t540;
    *(uint8_t*)0x7fff001fefa1 = t541;
    *(uint64_t*)0x7fff001fefa0 = v7862;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x8ff20a450654da20: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t542;
    *(uint8_t*)0x8ff20a450654da20 = t542;

    // 0x8ff20a450654da22: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t543;
    *(uint8_t*)0x8ff20a450654da20 = t543;

    // 0x8ff20a450654da24: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t544;
    *(uint8_t*)0x8ff20a450654da20 = t544;

    // 0x8ff20a450654da26: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t545;
    *(uint8_t*)0x8ff20a450654da20 = t545;

    // 0x8ff20a450654da28: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t546;
    *(uint8_t*)0x8ff20a450654da20 = t546;

    // 0x8ff20a450654da2a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t547;
    *(uint8_t*)0x8ff20a450654da20 = t547;

    // 0x8ff20a450654da2c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t548;
    *(uint8_t*)0x8ff20a450654da20 = t548;

    // 0x8ff20a450654da2e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t549;
    *(uint8_t*)0x8ff20a450654da20 = t549;

    // 0x8ff20a450654da30: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t550;
    *(uint8_t*)0x8ff20a450654da20 = t550;

    // 0x8ff20a450654da32: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t551;
    *(uint8_t*)0x8ff20a450654da20 = t551;

    // 0x8ff20a450654da34: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t552;
    *(uint8_t*)0x8ff20a450654da20 = t552;

    // 0x8ff20a450654da36: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t553;
    *(uint8_t*)0x8ff20a450654da20 = t553;

    // 0x8ff20a450654da38: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t554;
    *(uint8_t*)0x8ff20a450654da20 = t554;

    // 0x8ff20a450654da3a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t555;
    *(uint8_t*)0x8ff20a450654da20 = t555;

    // 0x8ff20a450654da3c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t556;
    *(uint8_t*)0x8ff20a450654da20 = t556;

    // 0x8ff20a450654da3e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t557;
    *(uint8_t*)0x8ff20a450654da20 = t557;

    // 0x8ff20a450654da40: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t558;
    *(uint8_t*)0x8ff20a450654da20 = t558;

    // 0x8ff20a450654da42: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t559;
    *(uint8_t*)0x8ff20a450654da20 = t559;

    // 0x8ff20a450654da44: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t560;
    *(uint8_t*)0x8ff20a450654da20 = t560;

    // 0x8ff20a450654da46: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t561;
    *(uint8_t*)0x8ff20a450654da20 = t561;

    // 0x8ff20a450654da48: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t562;
    *(uint8_t*)0x8ff20a450654da20 = t562;

    // 0x8ff20a450654da4a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t563;
    *(uint8_t*)0x8ff20a450654da20 = t563;

    // 0x8ff20a450654da4c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t564;
    *(uint8_t*)0x8ff20a450654da20 = t564;

    // 0x8ff20a450654da4e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t565;
    *(uint8_t*)0x8ff20a450654da20 = t565;

    // 0x8ff20a450654da50: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t566;
    *(uint8_t*)0x8ff20a450654da20 = t566;

    // 0x8ff20a450654da52: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t567;
    *(uint8_t*)0x8ff20a450654da20 = t567;

    // 0x8ff20a450654da54: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t568;
    *(uint8_t*)0x8ff20a450654da20 = t568;

    // 0x8ff20a450654da56: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t569;
    *(uint8_t*)0x8ff20a450654da20 = t569;

    // 0x8ff20a450654da58: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t570;
    *(uint8_t*)0x8ff20a450654da20 = t570;

    // 0x8ff20a450654da5a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t571;
    *(uint8_t*)0x8ff20a450654da20 = t571;

    // 0x8ff20a450654da5c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t572;
    *(uint8_t*)0x8ff20a450654da20 = t572;

    // 0x8ff20a450654da5e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t573;
    *(uint8_t*)0x8ff20a450654da20 = t573;

    // 0x8ff20a450654da60: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t574;
    *(uint8_t*)0x8ff20a450654da20 = t574;

    // 0x8ff20a450654da62: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t575;
    *(uint8_t*)0x8ff20a450654da20 = t575;

    // 0x8ff20a450654da64: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t576;
    *(uint8_t*)0x8ff20a450654da20 = t576;

    // 0x8ff20a450654da66: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t577;
    *(uint8_t*)0x8ff20a450654da20 = t577;

    // 0x8ff20a450654da68: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t578;
    *(uint8_t*)0x8ff20a450654da20 = t578;

    // 0x8ff20a450654da6a: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t579;
    *(uint8_t*)0x8ff20a450654da20 = t579;

    // 0x8ff20a450654da6c: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t580;
    *(uint8_t*)0x8ff20a450654da20 = t580;

    // 0x8ff20a450654da6e: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t581;
    *(uint8_t*)0x8ff20a450654da20 = t581;

    // 0x8ff20a450654da70: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t582;
    *(uint8_t*)0x8ff20a450654da20 = t582;

    // 0x8ff20a450654da72: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t583;
    *(uint8_t*)0x8ff20a450654da20 = t583;

    // 0x8ff20a450654da74: add byte ptr [rax], al
    *(uint8_t*)0x8ff20a450654da20 = t584;
    *(uint8_t*)0x8ff20a450654da20 = t584;
```
