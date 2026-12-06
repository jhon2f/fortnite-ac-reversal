# Devirtualized pseudocode — chain driver_14040c423

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040c423` |
| seed | `0x926e03a1e93f8bc7` |
| insns_emulated | `3807` |
| expected_insns | `1188` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1953da522ee51fc5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1102 |
| raw mem_writes | 6486 |
| stmts after lifting | 2558 |
| constant-only writes before fold | 1456 |
| constant-only writes after fold  | 1456 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 818 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x1953da522ee50bcb
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1953da522ee51fc7
```

## CSE common sub-expressions

```
    t1 = (v3649 ^ v3647)
    t2 = (v3653 * v3647)
    t3 = (v3664 >> 0x3c)
    t4 = (v3673 >> 0x20)
    t5 = (v3675 >> (zext<64>(extract<7:0>(v3666)) & 0x3f))
    t6 = (v3682 ^ v3660)
    t7 = (v3700 ^ v3698)
    t8 = (v3702 * v3698)
    t9 = (v3713 >> 0x3c)
   t10 = (v3722 >> 0x20)
   t11 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t12 = (v3696 * v3647)
   t13 = (v3731 ^ v3709)
   t14 = (v3742 * v3698)
   t15 = (v3749 ^ v3738)
   t16 = (v3762 ^ v3760)
   t17 = (v3775 * v3760)
   t18 = (v3786 >> 0x3c)
   t19 = (v3795 >> 0x20)
   t20 = (v3797 >> (zext<64>(extract<7:0>(v3788)) & 0x3f))
   t21 = (v3811 ^ v3753)
   t22 = (v3804 ^ v3782)
   t23 = (v3820 * v3760)
   t24 = (v3827 ^ v3738)
   t25 = (v3849 ^ v3831)
   t26 = (v3851 | v3813)
   t27 = concat(extract<63:8>(v3782), ((v3900 == 1) ? 0x1 : 0x0))
   t28 = (v3906 ^ v3904)
   t29 = (v3908 * v3904)
   t30 = (v3919 >> 0x3c)
   t31 = (v3928 >> 0x20)
   t32 = (v3930 >> (zext<64>(extract<7:0>(v3921)) & 0x3f))
   t33 = (v3937 ^ v3915)
   t34 = (v3944 * v3904)
   t35 = concat(extract<63:8>(v3782), (((v3900 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v3951 ^ v3738)
   t37 = concat(0x0, ((v3988 == 1) ? 0x1 : 0x0))
   t38 = (v3996 ^ v3994)
   t39 = (v4000 * v3994)
   t40 = (v4011 >> 0x3c)
   t41 = (v4020 >> 0x20)
   t42 = (v4022 >> (zext<64>(extract<7:0>(v4013)) & 0x3f))
   t43 = (v4029 ^ v4007)
   t44 = (v4036 * v3994)
   t45 = (v4051 ^ v4049)
   t46 = (v4055 * v4049)
   t47 = (v4066 >> 0x3c)
   t48 = (v4075 >> 0x20)
   t49 = (v4077 >> (zext<64>(extract<7:0>(v4068)) & 0x3f))
   t50 = (v4084 ^ v4062)
   t51 = (v4091 * v4049)
   t52 = (v4098 ^ v4047)
   t53 = concat(0xb33d3c4bb427f0, ((v4130 == 1) ? 0x1 : 0x0))
   t54 = (v4053 ^ v4138)
   t55 = (v4153 * v4138)
   t56 = (v4164 >> 0x3c)
   t57 = (v4173 >> 0x20)
   t58 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t59 = (v4182 ^ v4160)
   t60 = (v4189 * v4138)
   t61 = (v4196 ^ v4120)
   t62 = concat(extract<63:8>(v4113), ((v4226 == 1) ? 0x1 : 0x0))
   t63 = (v4232 ^ v4230)
   t64 = (v4234 * v4230)
   t65 = (v4245 >> 0x3c)
   t66 = (v4254 >> 0x20)
   t67 = (v4256 >> (zext<64>(extract<7:0>(v4247)) & 0x3f))
   t68 = (v4263 ^ v4241)
   t69 = (v4270 * v4230)
   t70 = (v4277 ^ v4120)
   t71 = concat(0x9c5d8bb9b5788e, ((v4296 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4307)
   t73 = concat(extract<63:8>(v4308), (((v4226 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v4308), ((((v4226 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4296 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v4325)
   t76 = zext<?>(v4411)
   t77 = zext<?>(v4414)
   t78 = (v4473 | v4466)
   t79 = (v4511 * v4493)
   t80 = (v4517 + v4513)
   t81 = concat(0x9c5d8bb9b5788e, (((v4296 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x9c5d8bb9b5788e, ((((v4296 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4226 == 1) ? 0x1 : 0x0)))
   t83 = (v4519 * v2403)
   t84 = zext<?>(v4612)
   t85 = (v4704 | v4697)
   t86 = (v4718 * v4711)
   t87 = (v4711 * v4724)
   t88 = extract<127:64>((zext<?>(v4711) * 0x53b5ff5757631d0a))
   t89 = (v4727 + v4720)
   t90 = (v4726 + v4739)
   t91 = ((v4760 + v4731) + zext<?>(v4743))
   t92 = (v6005 * v4807)
   t93 = (v6011 - v6013)
   t94 = (v6319 ^ v6315)
   t95 = (v6321 * v6315)
   t96 = (v6332 >> 0x3c)
   t97 = (v6341 >> 0x20)
   t98 = (v6343 >> (zext<64>(extract<7:0>(v6334)) & 0x3f))
   t99 = (v6350 ^ v6328)
  t100 = (v6369 * v6315)
  t101 = (v6376 ^ v3738)
  t102 = (v6380 - v6361)
  t103 = (v6401 - v6397)
  t104 = (v6417 + v6409)
  t105 = (v6431 ^ v6427)
  t106 = (v6433 * v6427)
  t107 = (v6444 >> 0x3c)
  t108 = (v6453 >> 0x20)
  t109 = (v6455 >> (zext<64>(extract<7:0>(v6446)) & 0x3f))
  t110 = (v6462 ^ v6440)
  t111 = (v6469 * v6427)
  t112 = (v6476 ^ v4120)
  t113 = (v6419 * v4415)
  t114 = (v6397 + v6498)
  t115 = (v6502 + v6361)
  t116 = (v6512 - v6361)
  t117 = (v6514 - v6397)
  t118 = (v6522 - v6498)
  t119 = (v6538 - v6504)
  t120 = (v6562 + v6554)
  t121 = (v6504 + v4781)
  t122 = (v6588 + v6580)
  t123 = (v6623 & v6621)
  t124 = (v6625 + v6625)
  t125 = (v6621 + v6429)
  t126 = (v6640 - v6632)
  t127 = (v6648 & v6658)
  t128 = (v6650 & v6658)
  t129 = (v6674 >> 0x27)
  t130 = (v6683 >> 0x26)
  t131 = zext<?>(v6692)
  t132 = (v6700 >> 0x6)
  t133 = concat(0x0, (((~(v6718) & ~(v6722)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6726)
  t135 = zext<?>(v6742)
  t136 = zext<?>(v6751)
  t137 = zext<?>(v6760)
  t138 = (v6761 << 0x27)
  t139 = (v6769 | v6667)
  t140 = (v6785 - v6776)
  t141 = -(v6801)
  t142 = (v6787 - v6847)
  t143 = (v6880 - v6801)
  t144 = (v6890 - v6843)
  t145 = (v6912 - v6908)
  t146 = (v6928 * v6783)
  t147 = (v6930 - v6801)
  t148 = (v6942 - v6843)
  t149 = (v6958 * v6783)
  t150 = (v6960 - v6801)
  t151 = (v6972 - v6843)
  t152 = (v6843 + v6801)
  t153 = (v6920 * v7004)
  t154 = (v6950 - v7006)
  t155 = (v7010 - v6908)
  t156 = (v6980 - v7006)
  t157 = (v7026 - v6908)
  t158 = (v6996 + v6908)
  t159 = (v7042 + v7006)
  t160 = (v7092 * v7094)
  t161 = (v7094 - v7100)
  t162 = (v7102 - v7175)
  t163 = (v7096 - v7143)
  t164 = (v7191 - v7171)
  t165 = (v6007 - v7143)
  t166 = (v7207 - v7171)
  t167 = (v7183 * v7004)
  t168 = (v7199 - v7231)
  t169 = (v7215 - v7231)
  t170 = (v7291 * v7293)
  t171 = (v7299 + v7295)
  t172 = (v7301 * v4053)
  t173 = (v7313 * v7293)
  t174 = (v7319 + v7315)
  t175 = (v7321 * v4820)
  t176 = (v7620 * v7622)
  t177 = (v7628 * v7622)
  t178 = (v7688 * v7736)
  t179 = (v7720 - v7738)
  t180 = (v7728 - v7738)
  t181 = (v7904 * v4794)
  t182 = (v7906 - v7868)
  t183 = (v7932 - v7940)
  t184 = (v7968 * v7736)
  t185 = (v7944 + v7970)
  t186 = (v7960 - v7970)
  t187 = (v7952 - v7970)
  t188 = (v8075 | v7974)
  t189 = (v8082 * v8049)
  t190 = (v8349 * v7974)
  t191 = (v8339 - v8357)
  t192 = (v8369 + v8361)
  t193 = (v8463 * v4493)
  t194 = (v8469 + v8465)
  t195 = (v8471 * v8479)
  t196 = (v8549 * v8551)
  t197 = (v8551 - v8479)
  t198 = -(v8571)
  t199 = (v8553 - v8571)
  t200 = (v8593 - v8589)
  t201 = (v8613 - v8571)
  t202 = (v8615 - v8589)
  t203 = (v8571 + v8589)
  t204 = (v8557 - v8662)
  t205 = (v8678 + v8643)
  t206 = (v8686 - v8643)
  t207 = (v8702 * v8647)
  t208 = (v8710 + v8694)
  t209 = (v8733 - v8216)
  t210 = (v8755 + v8753)
  t211 = (v8859 + v8851)
  t212 = (v8897 + v8357)
  t213 = (v8929 + v8921)
  t214 = (v8931 + v6602)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v3651)
  t300 = extract<55:48>(v3651)
  t301 = extract<47:40>(v3651)
  t302 = extract<39:32>(v3651)
  t303 = extract<31:24>(v3651)
  t304 = extract<23:16>(v3651)
  t305 = extract<15:8>(v3651)
  t306 = extract<63:56>(v3738)
  t307 = extract<55:48>(v3738)
  t308 = extract<47:40>(v3738)
  t309 = extract<39:32>(v3738)
  t310 = extract<31:24>(v3738)
  t311 = extract<23:16>(v3738)
  t312 = extract<15:8>(v3738)
  t313 = (v3966 - v3973)
  t314 = (v4113 - v4122)
  t315 = extract<63:56>(v4053)
  t316 = extract<55:48>(v4053)
  t317 = extract<47:40>(v4053)
  t318 = extract<39:32>(v4053)
  t319 = extract<31:24>(v4053)
  t320 = extract<23:16>(v4053)
  t321 = extract<15:8>(v4053)
  t322 = extract<63:56>(v4120)
  t323 = extract<55:48>(v4120)
  t324 = extract<47:40>(v4120)
  t325 = extract<39:32>(v4120)
  t326 = extract<31:24>(v4120)
  t327 = extract<23:16>(v4120)
  t328 = extract<15:8>(v4120)
  t329 = (v4211 - v4218)
  t330 = (v4281 - v4288)
  t331 = extract<31:0>(v4228)
  t332 = ((((v4226 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4296 == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v4324)
  t334 = (((v3900 == 1) ? 0x1 : 0x0) & 0x1)
  t335 = zext<?>(v4410)
  t336 = (extract<31:0>(v3990) & v4411)
  t337 = extract<63:56>(v4415)
  t338 = extract<55:48>(v4415)
  t339 = extract<47:40>(v4415)
  t340 = extract<39:32>(v4415)
  t341 = extract<31:24>(v4414)
  t342 = extract<23:16>(v4414)
  t343 = extract<15:8>(v4414)
  t344 = extract<63:56>(v4493)
  t345 = extract<55:48>(v4493)
  t346 = extract<47:40>(v4493)
  t347 = extract<39:32>(v4493)
  t348 = extract<31:24>(v4493)
  t349 = extract<23:16>(v4493)
  t350 = extract<15:8>(v4493)
  t351 = extract<63:56>(v4561)
  t352 = extract<55:48>(v4561)
  t353 = extract<47:40>(v4561)
  t354 = extract<39:32>(v4561)
  t355 = extract<31:24>(v4561)
  t356 = extract<23:16>(v4561)
  t357 = extract<15:8>(v4561)
  t358 = ((((v4296 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4226 == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v4611)
  t360 = extract<63:56>(v4741)
  t361 = extract<55:48>(v4741)
  t362 = extract<47:40>(v4741)
  t363 = extract<39:32>(v4741)
  t364 = extract<31:24>(v4741)
  t365 = extract<23:16>(v4741)
  t366 = extract<15:8>(v4741)
  t367 = extract<63:56>(v4762)
  t368 = extract<55:48>(v4762)
  t369 = extract<47:40>(v4762)
  t370 = extract<39:32>(v4762)
  t371 = extract<31:24>(v4762)
  t372 = extract<23:16>(v4762)
  t373 = extract<15:8>(v4762)
  t374 = extract<63:56>(v4794)
  t375 = extract<55:48>(v4794)
  t376 = extract<47:40>(v4794)
  t377 = extract<39:32>(v4794)
  t378 = extract<31:24>(v4794)
  t379 = extract<23:16>(v4794)
  t380 = extract<15:8>(v4794)
  t381 = extract<63:56>(v4807)
  t382 = extract<55:48>(v4807)
  t383 = extract<47:40>(v4807)
  t384 = extract<39:32>(v4807)
  t385 = extract<31:24>(v4807)
  t386 = extract<23:16>(v4807)
  t387 = extract<15:8>(v4807)
  t388 = extract<63:56>(v4820)
  t389 = extract<55:48>(v4820)
  t390 = extract<47:40>(v4820)
  t391 = extract<39:32>(v4820)
  t392 = extract<31:24>(v4820)
  t393 = extract<23:16>(v4820)
  t394 = extract<15:8>(v4820)
  t395 = extract<63:56>(v4835)
  t396 = extract<55:48>(v4835)
  t397 = extract<47:40>(v4835)
  t398 = extract<39:32>(v4835)
  t399 = extract<31:24>(v4835)
  t400 = extract<23:16>(v4835)
  t401 = extract<15:8>(v4835)
  t402 = extract<63:56>(v4850)
  t403 = extract<55:48>(v4850)
  t404 = extract<47:40>(v4850)
  t405 = extract<39:32>(v4850)
  t406 = extract<31:24>(v4850)
  t407 = extract<23:16>(v4850)
  t408 = extract<15:8>(v4850)
  t409 = extract<63:56>(v4904)
  t410 = extract<55:48>(v4904)
  t411 = extract<47:40>(v4904)
  t412 = extract<39:32>(v4904)
  t413 = extract<31:24>(v4904)
  t414 = extract<23:16>(v4904)
  t415 = extract<15:8>(v4904)
  t416 = extract<63:56>(v4876)
  t417 = extract<55:48>(v4876)
  t418 = extract<47:40>(v4876)
  t419 = extract<39:32>(v4876)
  t420 = extract<31:24>(v4876)
  t421 = extract<23:16>(v4876)
  t422 = extract<15:8>(v4876)
  t423 = extract<63:56>(v6480)
  t424 = extract<55:48>(v6480)
  t425 = extract<47:40>(v6480)
  t426 = extract<39:32>(v6480)
  t427 = extract<31:24>(v6480)
  t428 = extract<23:16>(v6480)
  t429 = extract<15:8>(v6480)
  t430 = extract<63:56>(v6602)
  t431 = extract<55:48>(v6602)
  t432 = extract<47:40>(v6602)
  t433 = extract<39:32>(v6602)
  t434 = extract<31:24>(v6602)
  t435 = extract<23:16>(v6602)
  t436 = extract<15:8>(v6602)
  t437 = (extract<31:0>(v6685) & 0xf1056e)
  t438 = (v6667 - v6660)
  t439 = (extract<31:0>(v6724) | v6692)
  t440 = (v6702 - 0x7daaa221)
  t441 = (extract<31:0>(v6676) + zext<?>(v6736))
  t442 = (v6742 - v6726)
  t443 = (v6751 + 0x17882b7)
  t444 = extract<63:56>(v7522)
  t445 = extract<55:48>(v7522)
  t446 = extract<47:40>(v7522)
  t447 = extract<39:32>(v7522)
  t448 = extract<31:24>(v7522)
  t449 = extract<23:16>(v7522)
  t450 = extract<15:8>(v7522)
  t451 = extract<63:56>(v7084)
  t452 = extract<55:48>(v7084)
  t453 = extract<47:40>(v7084)
  t454 = extract<39:32>(v7084)
  t455 = extract<31:24>(v7084)
  t456 = extract<23:16>(v7084)
  t457 = extract<15:8>(v7084)
  t458 = extract<63:56>(v7283)
  t459 = extract<55:48>(v7283)
  t460 = extract<47:40>(v7283)
  t461 = extract<39:32>(v7283)
  t462 = extract<31:24>(v7283)
  t463 = extract<23:16>(v7283)
  t464 = extract<15:8>(v7283)
  t465 = extract<63:56>(v7309)
  t466 = extract<55:48>(v7309)
  t467 = extract<47:40>(v7309)
  t468 = extract<39:32>(v7309)
  t469 = extract<31:24>(v7309)
  t470 = extract<23:16>(v7309)
  t471 = extract<15:8>(v7309)
  t472 = extract<63:56>(v7401)
  t473 = extract<55:48>(v7401)
  t474 = extract<47:40>(v7401)
  t475 = extract<39:32>(v7401)
  t476 = extract<31:24>(v7401)
  t477 = extract<23:16>(v7401)
  t478 = extract<15:8>(v7401)
  t479 = extract<63:56>(v7794)
  t480 = extract<55:48>(v7794)
  t481 = extract<47:40>(v7794)
  t482 = extract<39:32>(v7794)
  t483 = extract<31:24>(v7794)
  t484 = extract<23:16>(v7794)
  t485 = extract<15:8>(v7794)
  t486 = extract<63:56>(v8026)
  t487 = extract<55:48>(v8026)
  t488 = extract<47:40>(v8026)
  t489 = extract<39:32>(v8026)
  t490 = extract<31:24>(v8026)
  t491 = extract<23:16>(v8026)
  t492 = extract<15:8>(v8026)
  t493 = extract<63:56>(v8093)
  t494 = extract<55:48>(v8093)
  t495 = extract<47:40>(v8093)
  t496 = extract<39:32>(v8093)
  t497 = extract<31:24>(v8093)
  t498 = extract<23:16>(v8093)
  t499 = extract<15:8>(v8093)
  t500 = extract<63:56>(v8450)
  t501 = extract<55:48>(v8450)
  t502 = extract<47:40>(v8450)
  t503 = extract<39:32>(v8450)
  t504 = extract<31:24>(v8450)
  t505 = extract<23:16>(v8450)
  t506 = extract<15:8>(v8450)
  t507 = extract<63:56>(v8481)
  t508 = extract<55:48>(v8481)
  t509 = extract<47:40>(v8481)
  t510 = extract<39:32>(v8481)
  t511 = extract<31:24>(v8481)
  t512 = extract<23:16>(v8481)
  t513 = extract<15:8>(v8481)
  t514 = extract<63:56>(v8714)
  t515 = extract<55:48>(v8714)
  t516 = extract<47:40>(v8714)
  t517 = extract<39:32>(v8714)
  t518 = extract<31:24>(v8714)
  t519 = extract<23:16>(v8714)
  t520 = extract<15:8>(v8714)
  t521 = extract<7:0>(v9005)
  t522 = (0x2 * extract<7:0>(v9005))
  t523 = (0x3 * extract<7:0>(v9005))
  t524 = (0x4 * extract<7:0>(v9005))
  t525 = (0x5 * extract<7:0>(v9005))
  t526 = (0x6 * extract<7:0>(v9005))
  t527 = (0x7 * extract<7:0>(v9005))
  t528 = (0x8 * extract<7:0>(v9005))
  t529 = (0x9 * extract<7:0>(v9005))
  t530 = (0xa * extract<7:0>(v9005))
  t531 = (0xb * extract<7:0>(v9005))
  t532 = (0xc * extract<7:0>(v9005))
  t533 = (0xd * extract<7:0>(v9005))
  t534 = (0xe * extract<7:0>(v9005))
  t535 = (0xf * extract<7:0>(v9005))
  t536 = (0x10 * extract<7:0>(v9005))
  t537 = (0x11 * extract<7:0>(v9005))
  t538 = (0x12 * extract<7:0>(v9005))
  t539 = (0x13 * extract<7:0>(v9005))
  t540 = (0x14 * extract<7:0>(v9005))
  t541 = (0x15 * extract<7:0>(v9005))
  t542 = (0x16 * extract<7:0>(v9005))
  t543 = (0x17 * extract<7:0>(v9005))
  t544 = (0x18 * extract<7:0>(v9005))
  t545 = (0x19 * extract<7:0>(v9005))
  t546 = (0x1a * extract<7:0>(v9005))
  t547 = (0x1b * extract<7:0>(v9005))
  t548 = (0x1c * extract<7:0>(v9005))
  t549 = (0x1d * extract<7:0>(v9005))
  t550 = (0x1e * extract<7:0>(v9005))
  t551 = (0x1f * extract<7:0>(v9005))
  t552 = (0x20 * extract<7:0>(v9005))
  t553 = (0x21 * extract<7:0>(v9005))
  t554 = (0x22 * extract<7:0>(v9005))
  t555 = (0x23 * extract<7:0>(v9005))
  t556 = (0x24 * extract<7:0>(v9005))
  t557 = (0x25 * extract<7:0>(v9005))
  t558 = (0x26 * extract<7:0>(v9005))
  t559 = (0x27 * extract<7:0>(v9005))
  t560 = (0x28 * extract<7:0>(v9005))
  t561 = (0x29 * extract<7:0>(v9005))
  t562 = (0x2a * extract<7:0>(v9005))
  t563 = (0x2b * extract<7:0>(v9005))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140176b30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b33837: mov rbp, rsp
    rbp = v2770;

    // 0x140b33841: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140b33849: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140b33873: mov rcx, rax
    rcx = v2807;

    // 0x140b338a9: mov rbx, rdx
    rbx = v2888;

    // 0x140b338d8: mov rcx, rdx
    rcx = v2939;

    // 0x140b338db: or rcx, rbx
    rcx = v2890;

    // 0x140b338e5: imul rax, rcx
    rax = v2849;

    // 0x140b3390a: mov r15, rdx
    r15 = v3022;

    // 0x140b33917: mov rdx, rcx
    rdx = v3020;

    // 0x140b3391a: mov r9, rcx
    r9 = v3020;

    // 0x140b33924: mov rcx, rdx
    rcx = v3039;

    // 0x140b3392b: mov rsi, rdx
    rsi = v3039;

    // 0x140b33932: shr rsi, cl
    rsi = v3054;

    // 0x140b3393c: mov rdi, rsi
    rdi = v3075;

    // 0x140b33949: mov rdx, r9
    rdx = v3030;

    // 0x140b33953: mov rcx, rdx
    rcx = v3092;

    // 0x140b3395a: mov rsi, rdx
    rsi = v3092;

    // 0x140b33989: mov rsi, r9
    rsi = v3030;

    // 0x140b33993: mov rcx, rsi
    rcx = v3170;

    // 0x140b3399a: mov rax, rsi
    rax = v3170;

    // 0x140b339a1: shr rax, cl
    rax = v3185;

    // 0x140b339ae: mov r8, rdi
    r8 = v3079;

    // 0x140b339c2: mov rsi, r9
    rsi = v3030;

    // 0x140b339cc: mov rcx, rsi
    rcx = v3241;

    // 0x140b339d3: mov rdi, rsi
    rdi = v3241;

    // 0x140b33a1c: mov rdx, r9
    rdx = v3030;

    // 0x140b33a26: mov rcx, rdx
    rcx = v3359;

    // 0x140b33a2d: mov r11, rdx
    r11 = v3359;

    // 0x140b33a41: mov rdi, r9
    rdi = v3030;

    // 0x140b33a4b: mov rcx, rdi
    rcx = v3399;

    // 0x140b33a52: mov r8, rdi
    r8 = v3399;

    // 0x140b33a93: mov rdx, r9
    rdx = v3030;

    // 0x140b33a9d: mov rcx, rdx
    rcx = v3503;

    // 0x140b33aa4: mov rsi, rdx
    rsi = v3503;

    // 0x140b33ada: mov rdx, r9
    rdx = v3030;

    // 0x140b33ae4: mov rcx, rdx
    rcx = v3585;

    // 0x140b33aeb: mov rsi, rdx
    rsi = v3585;

    // 0x140b33b10: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140b33b22: mov rsi, rcx
    rsi = v3645;

    // 0x140b33b25: mov r11, rcx
    r11 = v3645;

    // 0x140b33b28: xor rsi, rax
    rsi = t1;

    // 0x140b33b2b: imul rsi, rax
    rsi = t2;

    // 0x140b33b2f: mov rcx, rsi
    rcx = v3660;

    // 0x140b33b32: shr rcx, 0x3c
    rcx = t3;

    // 0x140b33b36: mov rdi, rsi
    rdi = v3660;

    // 0x140b33b39: shr rdi, 0x20
    rdi = t4;

    // 0x140b33b3d: shr rdi, cl
    rdi = t5;

    // 0x140b33b40: xor rdi, rsi
    rdi = t6;

    // 0x140b33b43: mov r14, rdi
    r14 = v3689;

    // 0x140b33b50: mov r9, r11
    r9 = v3651;

    // 0x140b33b53: xor r9, rdi
    r9 = t7;

    // 0x140b33b56: imul r9, rdi
    r9 = t8;

    // 0x140b33b5a: mov rcx, r9
    rcx = v3709;

    // 0x140b33b5d: shr rcx, 0x3c
    rcx = t9;

    // 0x140b33b61: mov rsi, r9
    rsi = v3709;

    // 0x140b33b64: shr rsi, 0x20
    rsi = t10;

    // 0x140b33b68: shr rsi, cl
    rsi = t11;

    // 0x140b33b6b: imul r14, rax
    r14 = t12;

    // 0x140b33b6f: xor rsi, r9
    rsi = t13;

    // 0x140b33b72: imul rsi, rdi
    rsi = t14;

    // 0x140b33b76: xor rsi, r14
    rsi = t15;

    // 0x140b33b83: mov rdi, r11
    rdi = v3651;

    // 0x140b33b8d: xor rdi, rax
    rdi = t16;

    // 0x140b33b90: imul rdi, rax
    rdi = t17;

    // 0x140b33b94: mov rcx, rdi
    rcx = v3782;

    // 0x140b33b97: shr rcx, 0x3c
    rcx = t18;

    // 0x140b33b9b: mov r9, rdi
    r9 = v3782;

    // 0x140b33b9e: shr r9, 0x20
    r9 = t19;

    // 0x140b33ba2: shr r9, cl
    r9 = t20;

    // 0x140b33baf: xor rcx, rsi
    rcx = t21;

    // 0x140b33bb2: xor r9, rdi
    r9 = t22;

    // 0x140b33bb5: imul r9, rax
    r9 = t23;

    // 0x140b33bb9: xor r9, r14
    r9 = t24;

    // 0x140b33bcd: xor rax, r9
    rax = t25;

    // 0x140b33bd6: mov rdx, r13
    rdx = v2794;

    // 0x140b33be7: or rax, rcx
    rax = t26;

    // 0x140b33bea: sete dil
    rdi = t27;

    // 0x140b33bf8: mov rsi, r11
    rsi = v3651;

    // 0x140b33bfb: xor rsi, rax
    rsi = t28;

    // 0x140b33bfe: imul rsi, rax
    rsi = t29;

    // 0x140b33c02: mov rcx, rsi
    rcx = v3915;

    // 0x140b33c05: shr rcx, 0x3c
    rcx = t30;

    // 0x140b33c09: mov r9, rsi
    r9 = v3915;

    // 0x140b33c0c: shr r9, 0x20
    r9 = t31;

    // 0x140b33c10: shr r9, cl
    r9 = t32;

    // 0x140b33c13: xor r9, rsi
    r9 = t33;

    // 0x140b33c16: imul r9, rax
    r9 = t34;

    // 0x140b33c1a: and dil, bl
    rdi = t35;

    // 0x140b33c24: xor r9, r14
    r9 = t36;

    // 0x140b33c37: sete r13b
    r13 = t37;

    // 0x140b33c3b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140b33c4a: mov rsi, rcx
    rsi = v3992;

    // 0x140b33c4d: mov r9, rcx
    r9 = v3992;

    // 0x140b33c50: xor rsi, rax
    rsi = t38;

    // 0x140b33c53: imul rsi, rax
    rsi = t39;

    // 0x140b33c57: mov rcx, rsi
    rcx = v4007;

    // 0x140b33c5a: shr rcx, 0x3c
    rcx = t40;

    // 0x140b33c5e: mov r11, rsi
    r11 = v4007;

    // 0x140b33c61: shr r11, 0x20
    r11 = t41;

    // 0x140b33c65: shr r11, cl
    r11 = t42;

    // 0x140b33c68: xor r11, rsi
    r11 = t43;

    // 0x140b33c6b: imul r11, rax
    r11 = t44;

    // 0x140b33c6f: mov r14, r11
    r14 = v4043;

    // 0x140b33c7c: mov rsi, r9
    rsi = v3998;

    // 0x140b33c7f: mov r11, r9
    r11 = v3998;

    // 0x140b33c82: xor rsi, rax
    rsi = t45;

    // 0x140b33c85: imul rsi, rax
    rsi = t46;

    // 0x140b33c89: mov rcx, rsi
    rcx = v4062;

    // 0x140b33c8c: shr rcx, 0x3c
    rcx = t47;

    // 0x140b33c90: mov r9, rsi
    r9 = v4062;

    // 0x140b33c93: shr r9, 0x20
    r9 = t48;

    // 0x140b33c97: shr r9, cl
    r9 = t49;

    // 0x140b33c9a: xor r9, rsi
    r9 = t50;

    // 0x140b33c9d: imul r9, rax
    r9 = t51;

    // 0x140b33ca3: mov rdi, r15
    rdi = v3024;

    // 0x140b33ca9: xor r9, r14
    r9 = t52;

    // 0x140b33cac: mov rax, r14
    rax = v4047;

    // 0x140b33cbc: sete dl
    rdx = t53;

    // 0x140b33ccf: mov r15, r11
    r15 = v4053;

    // 0x140b33cd9: xor r11, rsi
    r11 = t54;

    // 0x140b33cdc: imul r11, rsi
    r11 = t55;

    // 0x140b33ce0: mov rcx, r11
    rcx = v4160;

    // 0x140b33ce3: shr rcx, 0x3c
    rcx = t56;

    // 0x140b33ce7: mov r14, r11
    r14 = v4160;

    // 0x140b33cea: shr r14, 0x20
    r14 = t57;

    // 0x140b33cee: shr r14, cl
    r14 = t58;

    // 0x140b33cf1: xor r14, r11
    r14 = t59;

    // 0x140b33cf4: imul r14, rsi
    r14 = t60;

    // 0x140b33cff: xor r14, rax
    r14 = t61;

    // 0x140b33d0f: sete r9b
    r9 = t62;

    // 0x140b33d1d: mov r14, r15
    r14 = v4140;

    // 0x140b33d20: xor r14, r11
    r14 = t63;

    // 0x140b33d23: imul r14, r11
    r14 = t64;

    // 0x140b33d27: mov rcx, r14
    rcx = v4241;

    // 0x140b33d2a: shr rcx, 0x3c
    rcx = t65;

    // 0x140b33d2e: mov r15, r14
    r15 = v4241;

    // 0x140b33d31: shr r15, 0x20
    r15 = t66;

    // 0x140b33d35: shr r15, cl
    r15 = t67;

    // 0x140b33d38: xor r15, r14
    r15 = t68;

    // 0x140b33d3b: imul r15, r11
    r15 = t69;

    // 0x140b33d3f: xor r15, rax
    r15 = t70;

    // 0x140b33d4f: sete cl
    rcx = t71;

    // 0x140b33d55: mov r8d, r9d
    r8 = t72;

    // 0x140b33d58: and r8b, dl
    r8 = t73;

    // 0x140b33d5b: and r8b, cl
    r8 = t74;

    // 0x140b33d5e: movzx r8d, r8b
    r8 = t75;

    // 0x140b33d65: mov rax, r8
    rax = v4328;

    // 0x140b33d6f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140b33d81: mov r15, qword ptr [rbp - 0x30]
    r15 = v2939;

    // 0x140b33d85: or r8, r15
    r8 = v4363;

    // 0x140b33d88: mov r11, r8
    r11 = v4365;

    // 0x140b33da0: movzx edx, byte ptr [rbp - 0x98]
    rdx = t76;

    // 0x140b33da7: and r13d, edx
    r13 = t77;

    // 0x140b33db4: or rax, rdx
    rax = v4422;

    // 0x140b33dc9: or rax, rdx
    rax = v4453;

    // 0x140b33dcc: or r11, r13
    r11 = v4415;

    // 0x140b33dcf: mov rbx, r13
    rbx = v4415;

    // 0x140b33dd6: or r11, rax
    r11 = t78;

    // 0x140b33dea: imul rax, r11
    rax = t79;

    // 0x140b33df8: add rdx, rax
    rdx = t80;

    // 0x140b33dfb: mov r11, qword ptr [rbp - 0x20]
    r11 = v3272;

    // 0x140b33e07: and cl, byte ptr [rbp - 0x88]
    rcx = t81;

    // 0x140b33e0d: and cl, r9b
    rcx = t82;

    // 0x140b33e10: imul rdx, qword ptr [r12 + 0x150]
    rdx = t83;

    // 0x140b33e20: mov rax, rsi
    rax = v4348;

    // 0x140b33e23: mov r8, qword ptr [rbp - 0x10]
    r8 = v2909;

    // 0x140b33e2c: mov r10, rdi
    r10 = v4104;

    // 0x140b33e32: mov r14, qword ptr [rbp - 0x28]
    r14 = v2890;

    // 0x140b33e3b: mov r9, rax
    r9 = v4576;

    // 0x140b33e3e: movzx ecx, cl
    rcx = t84;

    // 0x140b33e44: mov r13, r10
    r13 = v4589;

    // 0x140b33e56: mov r15, r8
    r15 = v4578;

    // 0x140b33e64: or rdx, rsi
    rdx = v4580;

    // 0x140b33e6a: or rdx, r8
    rdx = v4683;

    // 0x140b33e6d: or rdx, rcx
    rdx = v4690;

    // 0x140b33e70: or rax, rbx
    rax = v4480;

    // 0x140b33e73: or rax, rdx
    rax = t85;

    // 0x140b33e80: imul rcx, rax
    rcx = t86;

    // 0x140b33e8e: mul rdx
    rax = t87;
    rdx = t88;

    // 0x140b33e91: add rdx, rcx
    rdx = t89;

    // 0x140b33e9e: add rax, rcx
    rax = t90;

    // 0x140b33eb2: adc rax, rdx
    rax = t91;

    // 0x140b33ebc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b33ec4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b33ed0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140b33edc: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140b33eeb: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140b33ef3: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140b33f02: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140b33f0a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140b33f28: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140b33f4e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140b33f73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2984;

    // 0x140b33f99: mov rsi, rdx
    rsi = v4958;

    // 0x140b33fac: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2954;

    // 0x140b33fb3: imul rdi, r11
    rdi = v4978;

    // 0x140b33ff3: imul rsi, r11
    rsi = v5053;

    // 0x140b3401f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2807;

    // 0x140b34023: mov rcx, rbx
    rcx = v5105;

    // 0x140b3404a: mov r8, qword ptr [rbp - 0x110]
    r8 = v2792;

    // 0x140b34054: add rdx, rsi
    rdx = v5155;

    // 0x140b3408f: mov rsi, rbx
    rsi = v5105;

    // 0x140b340a9: add rdx, rdi
    rdx = v5244;

    // 0x140b340c7: mov rax, rbx
    rax = v5105;

    // 0x140b340e1: add r11, rdx
    r11 = v5306;

    // 0x140b3410e: imul rdx, r15
    rdx = v5350;

    // 0x140b34132: imul rcx, r14
    rcx = v5389;

    // 0x140b34136: mov rax, rbx
    rax = v5105;

    // 0x140b3413f: mov rsi, rax
    rsi = v5411;

    // 0x140b34159: add rdx, rax
    rdx = v5439;

    // 0x140b3418b: mov r15, r10
    r15 = v4848;

    // 0x140b3418e: mov rcx, r10
    rcx = v4848;

    // 0x140b34194: mov rax, r10
    rax = v4848;

    // 0x140b341ac: mov rbx, r8
    rbx = v5535;

    // 0x140b341ba: mov r9, rsi
    r9 = v5548;

    // 0x140b341cc: add r9, r10
    r9 = v5561;

    // 0x140b341cf: mov r10, r9
    r10 = v5576;

    // 0x140b341d2: add r9, rbx
    r9 = v5541;

    // 0x140b34203: add r9, r13
    r9 = v5638;

    // 0x140b34206: mov r13, r9
    r13 = v5640;

    // 0x140b34209: sub r9, r12
    r9 = v5640;

    // 0x140b34235: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4917;

    // 0x140b34245: mov r12, qword ptr [rbp - 0x48]
    r12 = v2794;

    // 0x140b3425a: imul r14, qword ptr [rbp - 0x10]
    r14 = v5487;

    // 0x140b3426c: mov r15, rbx
    r15 = v5603;

    // 0x140b342d8: mov rax, r15
    rax = v5916;

    // 0x140b342eb: imul rcx, qword ptr [rbp - 0x28]
    rcx = v5962;

    // 0x140b34318: imul rbx, qword ptr [rbp - 0xd8]
    rbx = t92;

    // 0x140b34320: mov rax, rbx
    rax = v6007;

    // 0x140b3432a: sub rax, rdx
    rax = t93;

    // 0x140b34347: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3030;

    // 0x140b3434e: mov rdx, r8
    rdx = v6035;

    // 0x140b34358: mov rcx, rdx
    rcx = v6046;

    // 0x140b3435f: mov rdi, rdx
    rdi = v6046;

    // 0x140b3439c: mov rdi, r8
    rdi = v6035;

    // 0x140b343a6: mov rcx, rdi
    rcx = v6142;

    // 0x140b343ad: mov r9, rdi
    r9 = v6142;

    // 0x140b343b7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3335;

    // 0x140b343e4: mov rax, qword ptr [rbp - 0x10]
    rax = v2909;

    // 0x140b343fe: sub rax, rsi
    rax = v6260;

    // 0x140b34408: imul rax, rcx
    rax = v6262;

    // 0x140b3440c: add rax, rsi
    rax = v6283;

    // 0x140b3440f: mov rcx, r9
    rcx = v6202;

    // 0x140b3442c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3651;

    // 0x140b34433: mov rdi, r14
    rdi = v6317;

    // 0x140b34436: xor rdi, rdx
    rdi = t94;

    // 0x140b34439: imul rdi, rdx
    rdi = t95;

    // 0x140b3443d: mov rcx, rdi
    rcx = v6328;

    // 0x140b34440: shr rcx, 0x3c
    rcx = t96;

    // 0x140b34444: mov r8, rdi
    r8 = v6328;

    // 0x140b34447: shr r8, 0x20
    r8 = t97;

    // 0x140b3444b: shr r8, cl
    r8 = t98;

    // 0x140b34452: add rsi, rax
    rsi = v6287;

    // 0x140b34455: xor r8, rdi
    r8 = t99;

    // 0x140b34458: imul r8, rdx
    r8 = t100;

    // 0x140b3445c: xor r8, qword ptr [rbp - 0x128]
    r8 = t101;

    // 0x140b34470: imul rax, qword ptr [rbp - 0x50]
    rax = v6389;

    // 0x140b34475: sub r8, rsi
    r8 = t102;

    // 0x140b34478: sub r8, rax
    r8 = t103;

    // 0x140b34485: add rdx, r8
    rdx = t104;

    // 0x140b34492: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4053;

    // 0x140b34499: mov r9, r15
    r9 = v6429;

    // 0x140b3449c: xor r9, rdi
    r9 = t105;

    // 0x140b3449f: imul r9, rdi
    r9 = t106;

    // 0x140b344a3: mov rcx, r9
    rcx = v6440;

    // 0x140b344a6: shr rcx, 0x3c
    rcx = t107;

    // 0x140b344aa: mov r8, r9
    r8 = v6440;

    // 0x140b344ad: shr r8, 0x20
    r8 = t108;

    // 0x140b344b1: shr r8, cl
    r8 = t109;

    // 0x140b344b4: xor r8, r9
    r8 = t110;

    // 0x140b344b7: imul r8, rdi
    r8 = t111;

    // 0x140b344bb: xor r8, qword ptr [rbp - 0x118]
    r8 = t112;

    // 0x140b344c6: imul rdx, qword ptr [rbp - 0x30]
    rdx = t113;

    // 0x140b344cb: lea rcx, [rax + rdx]
    rcx = t114;

    // 0x140b344cf: add rcx, rsi
    rcx = t115;

    // 0x140b344d2: mov rdi, r8
    rdi = v6480;

    // 0x140b344d5: sub rdi, rsi
    rdi = t116;

    // 0x140b344d8: sub rdi, rax
    rdi = t117;

    // 0x140b344db: sub rdi, rdx
    rdi = t118;

    // 0x140b344e8: sub rax, rcx
    rax = t119;

    // 0x140b344eb: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4422;

    // 0x140b344f6: sub rdi, rax
    rdi = v6530;

    // 0x140b34503: add rdx, rdi
    rdx = t120;

    // 0x140b34506: add rcx, qword ptr [rbp - 0x60]
    rcx = t121;

    // 0x140b3450a: add rcx, rax
    rcx = v6572;

    // 0x140b34517: add rax, rcx
    rax = t122;

    // 0x140b34522: add rax, rdx
    rax = v6590;

    // 0x140b34533: mov rcx, r15
    rcx = v6429;

    // 0x140b34536: and rcx, rax
    rcx = t123;

    // 0x140b34539: add rcx, rcx
    rcx = t124;

    // 0x140b3453c: add rax, r15
    rax = t125;

    // 0x140b3453f: mov rdx, rax
    rdx = v6640;

    // 0x140b34542: sub rax, rcx
    rax = t126;

    // 0x140b3454f: and rdx, rcx
    rdx = t127;

    // 0x140b34552: and rax, rcx
    rax = t128;

    // 0x140b34555: mov rsi, r15
    rsi = v6429;

    // 0x140b34558: shr rsi, 0x27
    rsi = t129;

    // 0x140b3455c: mov rcx, r15
    rcx = v6429;

    // 0x140b3455f: shr rcx, 0x26
    rcx = t130;

    // 0x140b34563: and ecx, 0xf1056e
    rcx = t131;

    // 0x140b34569: mov rdi, rdx
    rdi = v6660;

    // 0x140b3456c: shr rdi, 6
    rdi = t132;

    // 0x140b34576: seta r9b
    r9 = t133;

    // 0x140b3457a: or r9d, ecx
    r9 = t134;

    // 0x140b34584: adc esi, 0
    rsi = t135;

    // 0x140b34587: sub esi, r9d
    rsi = t136;

    // 0x140b3458a: add esi, 0x17882b7
    rsi = t137;

    // 0x140b34590: shl rsi, 0x27
    rsi = t138;

    // 0x140b34594: or rsi, rax
    rsi = t139;

    // 0x140b34597: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4794;

    // 0x140b3459e: mov r11, rdi
    r11 = v6783;

    // 0x140b345a1: sub r11, rsi
    r11 = t140;

    // 0x140b345a4: mov rax, r11
    rax = v6787;

    // 0x140b345ac: add rsi, rax
    rsi = v6776;

    // 0x140b345b8: mov r9, qword ptr [rbp - 0x70]
    r9 = v5021;

    // 0x140b345bf: sub r9, rsi
    r9 = t141;

    // 0x140b345c2: imul r9, qword ptr [rbp - 0x10]
    r9 = v6835;

    // 0x140b345c7: add rax, r9
    rax = v6843;

    // 0x140b345ca: sub r11, rax
    r11 = t142;

    // 0x140b345cd: mov rcx, r11
    rcx = v6855;

    // 0x140b345d8: mov rax, r14
    rax = v6317;

    // 0x140b345db: sub rax, rsi
    rax = t143;

    // 0x140b345de: sub rax, rcx
    rax = v6882;

    // 0x140b345e1: sub rax, r9
    rax = t144;

    // 0x140b345e4: mov r15, qword ptr [rbp - 0x50]
    r15 = v4453;

    // 0x140b345e8: imul rax, r15
    rax = v6898;

    // 0x140b345ec: sub r11, rcx
    r11 = v6855;

    // 0x140b345ef: sub r11, rax
    r11 = t145;

    // 0x140b345fc: imul rdx, rdi
    rdx = t146;

    // 0x140b34600: sub rdx, rsi
    rdx = t147;

    // 0x140b34603: sub rdx, rcx
    rdx = v6934;

    // 0x140b34606: sub rdx, r9
    rdx = t148;

    // 0x140b34613: imul r14, rdi
    r14 = t149;

    // 0x140b34617: sub r14, rsi
    r14 = t150;

    // 0x140b3461a: sub r14, rcx
    r14 = v6964;

    // 0x140b3461d: sub r14, r9
    r14 = t151;

    // 0x140b34620: add r9, rsi
    r9 = t152;

    // 0x140b34623: add r9, rcx
    r9 = v6988;

    // 0x140b34626: mov r8, qword ptr [rbp - 0x30]
    r8 = v4415;

    // 0x140b3462a: imul r11, r8
    r11 = t153;

    // 0x140b3462e: sub rdx, r11
    rdx = t154;

    // 0x140b34631: sub rdx, rax
    rdx = t155;

    // 0x140b34634: sub r14, r11
    r14 = t156;

    // 0x140b34637: sub r14, rax
    r14 = t157;

    // 0x140b3463a: add r9, rax
    r9 = t158;

    // 0x140b3463d: add r9, r11
    r9 = t159;

    // 0x140b34644: sub r14, rdx
    r14 = v7034;

    // 0x140b34647: add r9, rdx
    r9 = v7050;

    // 0x140b3464a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4328;

    // 0x140b34655: add r9, r14
    r9 = v7070;

    // 0x140b34662: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4807;

    // 0x140b34669: imul rax, rdx
    rax = t160;

    // 0x140b3466d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3030;

    // 0x140b34674: sub rdx, rsi
    rdx = t161;

    // 0x140b34677: or r10, qword ptr [rbp - 0x80]
    r10 = v4365;

    // 0x140b3467f: mov rcx, r10
    rcx = v7110;

    // 0x140b34693: add rsi, rcx
    rsi = v7100;

    // 0x140b34696: mov r11, r10
    r11 = v7136;

    // 0x140b346a9: imul r11, r15
    r11 = v7163;

    // 0x140b346ad: add rcx, r11
    rcx = v7171;

    // 0x140b346b0: sub rdx, rcx
    rdx = t162;

    // 0x140b346b3: sub rax, rsi
    rax = t163;

    // 0x140b346b6: sub rax, r11
    rax = t164;

    // 0x140b346b9: sub rbx, rsi
    rbx = t165;

    // 0x140b346bc: sub rbx, r11
    rbx = t166;

    // 0x140b346c2: imul rdx, r8
    rdx = t167;

    // 0x140b346c6: sub rax, rdx
    rax = t168;

    // 0x140b346c9: sub rbx, rdx
    rbx = t169;

    // 0x140b346cc: add r11, rdx
    r11 = v7231;

    // 0x140b346d3: sub rbx, rax
    rbx = v7243;

    // 0x140b346d6: add r11, rax
    r11 = v7251;

    // 0x140b346dd: add r11, rbx
    r11 = v7271;

    // 0x140b346ea: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4493;

    // 0x140b346f1: imul rax, rcx
    rax = t170;

    // 0x140b346ff: add r13, rax
    r13 = t171;

    // 0x140b34702: imul r13, qword ptr [rbp - 0xd0]
    r13 = t172;

    // 0x140b34714: imul rax, rcx
    rax = t173;

    // 0x140b34722: add r12, rax
    r12 = t174;

    // 0x140b34725: mov rax, qword ptr [rbp - 0x70]
    rax = v5021;

    // 0x140b34729: mov r14, rax
    r14 = v7329;

    // 0x140b34751: or rdi, r15
    rdi = v7369;

    // 0x140b34758: imul r12, qword ptr [rbp - 0x90]
    r12 = t175;

    // 0x140b3479f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x140b347a6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6602;

    // 0x140b347dc: or rax, rcx
    rax = v7606;

    // 0x140b347e9: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4835;

    // 0x140b347f0: imul rdx, rcx
    rdx = t176;

    // 0x140b347fe: imul rsi, rcx
    rsi = t177;

    // 0x140b34802: sub rcx, rax
    rcx = v7622;

    // 0x140b34805: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7110;

    // 0x140b3480d: add rax, rdi
    rax = v7644;

    // 0x140b34810: sub r10, rax
    r10 = v7136;

    // 0x140b34820: mov r15, qword ptr [rbp - 0x50]
    r15 = v4453;

    // 0x140b34828: add rdi, r10
    rdi = v7676;

    // 0x140b3482b: sub rcx, rdi
    rcx = v7634;

    // 0x140b3482e: sub rdx, rax
    rdx = v7624;

    // 0x140b34831: sub rsi, rax
    rsi = v7630;

    // 0x140b34834: add rax, r10
    rax = v7676;

    // 0x140b34837: sub rdx, r10
    rdx = v7696;

    // 0x140b3483a: sub rsi, r10
    rsi = v7704;

    // 0x140b3483d: mov r8, qword ptr [rbp - 0x30]
    r8 = v4415;

    // 0x140b34841: imul rcx, r8
    rcx = t178;

    // 0x140b34845: add rax, rcx
    rax = v7738;

    // 0x140b34848: sub rdx, rcx
    rdx = t179;

    // 0x140b3484b: sub rsi, rcx
    rsi = t180;

    // 0x140b3484e: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4422;

    // 0x140b34859: add rax, rdx
    rax = v7742;

    // 0x140b3485c: sub rsi, rdx
    rsi = v7758;

    // 0x140b3485f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4328;

    // 0x140b3486a: add rsi, rax
    rsi = v7772;

    // 0x140b34882: mov r11, qword ptr [rbp - 0x120]
    r11 = v4848;

    // 0x140b34889: sub rax, r11
    rax = v7815;

    // 0x140b34899: mov r10, qword ptr [rbp - 0x10]
    r10 = v6270;

    // 0x140b3489d: imul rdx, r10
    rdx = v7834;

    // 0x140b348b2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6240;

    // 0x140b348ba: add rcx, rdx
    rcx = v7844;

    // 0x140b348bd: mov rax, rcx
    rax = v7868;

    // 0x140b348c3: mov rdx, rax
    rdx = v7878;

    // 0x140b348c6: sub rdx, r11
    rdx = v7886;

    // 0x140b348d7: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t181;

    // 0x140b348df: sub rsi, rcx
    rsi = t182;

    // 0x140b348e2: add rcx, r11
    rcx = v7868;

    // 0x140b348f3: add rsi, rdi
    rsi = v7910;

    // 0x140b348f6: imul rdx, r15
    rdx = v7896;

    // 0x140b34900: sub rsi, rdx
    rsi = t183;

    // 0x140b34903: mov rdx, rax
    rdx = v7952;

    // 0x140b34906: imul rdx, r8
    rdx = t184;

    // 0x140b3490a: mov r11, r8
    r11 = v7736;

    // 0x140b3490d: add rcx, rdx
    rcx = t185;

    // 0x140b34910: sub rsi, rdx
    rsi = t186;

    // 0x140b34913: sub rax, rdx
    rax = t187;

    // 0x140b34916: mov r8, r9
    r8 = v7766;

    // 0x140b3491d: add rcx, rsi
    rcx = v7976;

    // 0x140b34920: sub rax, rsi
    rax = v7992;

    // 0x140b34927: add rax, rcx
    rax = v8006;

    // 0x140b34931: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4850;

    // 0x140b34938: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4934;

    // 0x140b3493f: sub rcx, rdx
    rcx = v8045;

    // 0x140b34942: mov rax, qword ptr [rbp - 0x80]
    rax = v4365;

    // 0x140b34946: or rax, r15
    rax = v7674;

    // 0x140b34949: mov r13, r15
    r13 = v7674;

    // 0x140b3494c: or rax, rbx
    rax = v8059;

    // 0x140b3494f: or rax, qword ptr [rbp - 0x98]
    rax = v8068;

    // 0x140b34956: or rax, r11
    rax = t188;

    // 0x140b34959: imul rax, rcx
    rax = t189;

    // 0x140b3495d: add rax, rdx
    rax = v8089;

    // 0x140b34967: mov rax, r9
    rax = v7766;

    // 0x140b3496a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4863;

    // 0x140b34983: add rcx, rsi
    rcx = v8114;

    // 0x140b349a2: add rsi, rdx
    rsi = v8136;

    // 0x140b349a9: add rsi, rcx
    rsi = v8126;

    // 0x140b349b3: mov rax, qword ptr [rbp - 0x60]
    rax = v4781;

    // 0x140b349b7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6086;

    // 0x140b349cf: mov rdx, rbx
    rdx = v7862;

    // 0x140b349d6: add rcx, r9
    rcx = v8179;

    // 0x140b349fc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6173;

    // 0x140b34a0e: add rax, rbx
    rax = v8268;

    // 0x140b34a11: imul rax, r10
    rax = v8270;

    // 0x140b34a2d: sub rbx, r14
    rbx = v8293;

    // 0x140b34a3d: imul r15, r13
    r15 = v8325;

    // 0x140b34a41: mov rdi, r13
    rdi = v8066;

    // 0x140b34a54: imul r13, r11
    r13 = t190;

    // 0x140b34a58: sub rbx, r13
    rbx = t191;

    // 0x140b34a65: add r11, rbx
    r11 = t192;

    // 0x140b34a6c: mov rax, r8
    rax = v8000;

    // 0x140b34a6f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4878;

    // 0x140b34a88: add rdx, rcx
    rdx = v8385;

    // 0x140b34aa7: add r10, r8
    r10 = v8407;

    // 0x140b34aae: add r10, rdx
    r10 = v8397;

    // 0x140b34ab1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x140b34ac0: mov rax, qword ptr [rbp - 0x178]
    rax = v4561;

    // 0x140b34ad9: imul rax, qword ptr [rbp - 0xf0]
    rax = t193;

    // 0x140b34aeb: add rdx, rax
    rdx = t194;

    // 0x140b34aee: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3651;

    // 0x140b34af5: imul rdx, r10
    rdx = t195;

    // 0x140b34b01: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4762;

    // 0x140b34b08: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4891;

    // 0x140b34b13: mov rax, qword ptr [rbp - 0xf8]
    rax = v4741;

    // 0x140b34b1d: add rdx, rcx
    rdx = v8500;

    // 0x140b34b20: add rdx, qword ptr [rbp - 0x58]
    rdx = v5725;

    // 0x140b34b3e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4904;

    // 0x140b34b45: imul rax, rdx
    rax = t196;

    // 0x140b34b49: sub rdx, r10
    rdx = t197;

    // 0x140b34b4c: mov r8, rdx
    r8 = v8557;

    // 0x140b34b53: add r10, r8
    r10 = v8479;

    // 0x140b34b56: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5083;

    // 0x140b34b5d: sub rsi, r10
    rsi = t198;

    // 0x140b34b60: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8581;

    // 0x140b34b65: sub rax, r10
    rax = t199;

    // 0x140b34b68: sub rax, rsi
    rax = t200;

    // 0x140b34b70: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4820;

    // 0x140b34b77: sub rcx, r10
    rcx = t201;

    // 0x140b34b7a: sub rcx, rsi
    rcx = t202;

    // 0x140b34b7d: sub rcx, rax
    rcx = v8623;

    // 0x140b34b80: imul rcx, rdi
    rcx = v8631;

    // 0x140b34b84: mov rdi, rcx
    rdi = v8639;

    // 0x140b34b87: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4435;

    // 0x140b34b8e: or rcx, qword ptr [rbp - 0x30]
    rcx = v4415;

    // 0x140b34b92: add r10, rsi
    r10 = t203;

    // 0x140b34b95: add rsi, r8
    rsi = v8589;

    // 0x140b34b98: sub rdx, rsi
    rdx = t204;

    // 0x140b34b9b: add r10, rax
    r10 = v8654;

    // 0x140b34b9e: sub rdx, rax
    rdx = v8670;

    // 0x140b34ba1: add r10, rdi
    r10 = t205;

    // 0x140b34ba4: sub rdx, rdi
    rdx = t206;

    // 0x140b34ba7: imul rdx, rcx
    rdx = t207;

    // 0x140b34bab: add rdx, r10
    rdx = t208;

    // 0x140b34bb6: mov rax, qword ptr [rbp - 0x78]
    rax = v6480;

    // 0x140b34bba: sub rax, qword ptr [rbp - 0x28]
    rax = t209;

    // 0x140b34bbe: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8245;

    // 0x140b34bc2: sub rax, rdx
    rax = v8735;

    // 0x140b34bc5: mov rcx, rax
    rcx = v8745;

    // 0x140b34bd2: add rax, rcx
    rax = t210;

    // 0x140b34bd5: add r9, qword ptr [rbp - 0x48]
    r9 = v8181;

    // 0x140b34bd9: add r9, rdx
    r9 = v8765;

    // 0x140b34be9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4328;

    // 0x140b34bf4: add rdx, rax
    rdx = v8783;

    // 0x140b34c2b: sub rbx, r11
    rbx = v8361;

    // 0x140b34c38: add rcx, rbx
    rcx = t211;

    // 0x140b34c3f: add rax, qword ptr [rbp - 0x88]
    rax = v4833;

    // 0x140b34c4a: add rax, r14
    rax = v8881;

    // 0x140b34c50: add rax, r13
    rax = t212;

    // 0x140b34c53: add rax, r11
    rax = v8905;

    // 0x140b34c56: add rax, rcx
    rax = v8913;

    // 0x140b34c63: add rcx, rax
    rcx = t213;

    // 0x140b34c66: add rcx, qword ptr [rbp - 0x20]
    rcx = t214;

    // 0x140b34c71: pop rbp
    rbp = v2057;

    // 0x140494bb3: mov rsp, r12
    rsp = v8437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7084;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7283;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7309;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7401;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7794;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8026;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8093;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8158;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8429;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8450;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8481;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8714;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140494bc3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x14040c43a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140176b41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140176b52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b33836: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b33868: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140b3386c: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x140b33890: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x42615190f282ac29;

    // 0x140b33893: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140b338a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x42615190f282ac2a;

    // 0x140b338b8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7b53ba2abc638c6a;

    // 0x140b338be: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x140b338ce: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7b53ba2abc638c69;

    // 0x140b338d4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2939;

    // 0x140b338de: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2954;

    // 0x140b338ef: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x140b338ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf62628f2568b4afa;

    // 0x140b3397b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3141;

    // 0x140b339b1: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3079;

    // 0x140b339ea: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3272;

    // 0x140b33a07: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3317;

    // 0x140b33a0e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3335;

    // 0x140b33a7a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3459;

    // 0x140b33a8c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3030;

    // 0x140b33ab5: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0xf0;
    *(uint8_t*)0x7fff001fed06 = 0x66;
    *(uint8_t*)0x7fff001fed05 = 0xab;
    *(uint8_t*)0x7fff001fed04 = 0x48;
    *(uint8_t*)0x7fff001fed03 = 0x71;
    *(uint8_t*)0x7fff001fed02 = 0x8d;
    *(uint8_t*)0x7fff001fed01 = 0x88;
    *(uint64_t*)0x7fff001fed00 = v3435;

    // 0x140b33b86: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t299;
    *(uint8_t*)0x7fff001fed56 = t300;
    *(uint8_t*)0x7fff001fed55 = t301;
    *(uint8_t*)0x7fff001fed54 = t302;
    *(uint8_t*)0x7fff001fed53 = t303;
    *(uint8_t*)0x7fff001fed52 = t304;
    *(uint8_t*)0x7fff001fed51 = t305;
    *(uint64_t*)0x7fff001fed50 = v3651;

    // 0x140b33bbc: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t306;
    *(uint8_t*)0x7fff001fed0e = t307;
    *(uint8_t*)0x7fff001fed0d = t308;
    *(uint8_t*)0x7fff001fed0c = t309;
    *(uint8_t*)0x7fff001fed0b = t310;
    *(uint8_t*)0x7fff001fed0a = t311;
    *(uint8_t*)0x7fff001fed09 = t312;
    *(uint64_t*)0x7fff001fed08 = v3738;

    // 0x140b33bd0: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x140b33bd9: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140b33c34: cmp r9, rax
    *(bytes<0>*)<sym> = t313;

    // 0x140b33cb9: cmp r9, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x140b33cd2: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t315;
    *(uint8_t*)0x7fff001fed66 = t316;
    *(uint8_t*)0x7fff001fed65 = t317;
    *(uint8_t*)0x7fff001fed64 = t318;
    *(uint8_t*)0x7fff001fed63 = t319;
    *(uint8_t*)0x7fff001fed62 = t320;
    *(uint8_t*)0x7fff001fed61 = t321;
    *(uint64_t*)0x7fff001fed60 = v4053;

    // 0x140b33cf8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t322;
    *(uint8_t*)0x7fff001fed1e = t323;
    *(uint8_t*)0x7fff001fed1d = t324;
    *(uint8_t*)0x7fff001fed1c = t325;
    *(uint8_t*)0x7fff001fed1b = t326;
    *(uint8_t*)0x7fff001fed1a = t327;
    *(uint8_t*)0x7fff001fed19 = t328;
    *(uint64_t*)0x7fff001fed18 = v4120;

    // 0x140b33d0c: cmp r14, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x140b33d4c: cmp r15, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x140b33d55: mov r8d, r9d
    *(bytes<0>*)<sym> = t331;

    // 0x140b33d5e: movzx r8d, r8b
    *(bytes<0>*)<sym> = t332;
    *(bytes<0>*)<sym> = t333;

    // 0x140b33d68: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4328;

    // 0x140b33d8b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4365;

    // 0x140b33da0: movzx edx, byte ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t334;
    *(bytes<0>*)<sym> = t335;

    // 0x140b33da7: and r13d, edx
    *(bytes<0>*)<sym> = t336;

    // 0x140b33dad: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4422;

    // 0x140b33db7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4435;

    // 0x140b33dc5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4453;

    // 0x140b33dd2: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t337;
    *(uint8_t*)0x7fff001fee06 = t338;
    *(uint8_t*)0x7fff001fee05 = t339;
    *(uint8_t*)0x7fff001fee04 = t340;
    *(uint8_t*)0x7fff001fee03 = t341;
    *(uint8_t*)0x7fff001fee02 = t342;
    *(uint8_t*)0x7fff001fee01 = t343;
    *(uint64_t*)0x7fff001fee00 = v4415;

    // 0x140b33dd9: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t344;
    *(uint8_t*)0x7fff001fed46 = t345;
    *(uint8_t*)0x7fff001fed45 = t346;
    *(uint8_t*)0x7fff001fed44 = t347;
    *(uint8_t*)0x7fff001fed43 = t348;
    *(uint8_t*)0x7fff001fed42 = t349;
    *(uint8_t*)0x7fff001fed41 = t350;
    *(uint64_t*)0x7fff001fed40 = v4493;

    // 0x140b33e03: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4529;

    // 0x140b33e19: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t351;
    *(uint8_t*)0x7fff001fecbe = t352;
    *(uint8_t*)0x7fff001fecbd = t353;
    *(uint8_t*)0x7fff001fecbc = t354;
    *(uint8_t*)0x7fff001fecbb = t355;
    *(uint8_t*)0x7fff001fecba = t356;
    *(uint8_t*)0x7fff001fecb9 = t357;
    *(uint64_t*)0x7fff001fecb8 = v4561;

    // 0x140b33e3e: movzx ecx, cl
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x140b33ea1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t360;
    *(uint8_t*)0x7fff001fed3e = t361;
    *(uint8_t*)0x7fff001fed3d = t362;
    *(uint8_t*)0x7fff001fed3c = t363;
    *(uint8_t*)0x7fff001fed3b = t364;
    *(uint8_t*)0x7fff001fed3a = t365;
    *(uint8_t*)0x7fff001fed39 = t366;
    *(uint64_t*)0x7fff001fed38 = v4741;

    // 0x140b33eb5: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t367;
    *(uint8_t*)0x7fff001fecc6 = t368;
    *(uint8_t*)0x7fff001fecc5 = t369;
    *(uint8_t*)0x7fff001fecc4 = t370;
    *(uint8_t*)0x7fff001fecc3 = t371;
    *(uint8_t*)0x7fff001fecc2 = t372;
    *(uint8_t*)0x7fff001fecc1 = t373;
    *(uint64_t*)0x7fff001fecc0 = v4762;

    // 0x140b33ec0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x9a;
    *(uint8_t*)0x7fff001fedd6 = 0x14;
    *(uint8_t*)0x7fff001fedd5 = 0xd;
    *(uint8_t*)0x7fff001fedd4 = 0x8a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0x18;
    *(uint8_t*)0x7fff001fedd1 = 0xa5;
    *(uint64_t*)0x7fff001fedd0 = v4781;

    // 0x140b33ec9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t374;
    *(uint8_t*)0x7fff001fed7e = t375;
    *(uint8_t*)0x7fff001fed7d = t376;
    *(uint8_t*)0x7fff001fed7c = t377;
    *(uint8_t*)0x7fff001fed7b = t378;
    *(uint8_t*)0x7fff001fed7a = t379;
    *(uint8_t*)0x7fff001fed79 = t380;
    *(uint64_t*)0x7fff001fed78 = v4794;

    // 0x140b33ed5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t381;
    *(uint8_t*)0x7fff001fed5e = t382;
    *(uint8_t*)0x7fff001fed5d = t383;
    *(uint8_t*)0x7fff001fed5c = t384;
    *(uint8_t*)0x7fff001fed5b = t385;
    *(uint8_t*)0x7fff001fed5a = t386;
    *(uint8_t*)0x7fff001fed59 = t387;
    *(uint64_t*)0x7fff001fed58 = v4807;

    // 0x140b33ee4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t388;
    *(uint8_t*)0x7fff001feda6 = t389;
    *(uint8_t*)0x7fff001feda5 = t390;
    *(uint8_t*)0x7fff001feda4 = t391;
    *(uint8_t*)0x7fff001feda3 = t392;
    *(uint8_t*)0x7fff001feda2 = t393;
    *(uint8_t*)0x7fff001feda1 = t394;
    *(uint64_t*)0x7fff001feda0 = v4820;

    // 0x140b33efb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t395;
    *(uint8_t*)0x7fff001fecfe = t396;
    *(uint8_t*)0x7fff001fecfd = t397;
    *(uint8_t*)0x7fff001fecfc = t398;
    *(uint8_t*)0x7fff001fecfb = t399;
    *(uint8_t*)0x7fff001fecfa = t400;
    *(uint8_t*)0x7fff001fecf9 = t401;
    *(uint64_t*)0x7fff001fecf8 = v4835;

    // 0x140b33f12: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t402;
    *(uint8_t*)0x7fff001fecee = t403;
    *(uint8_t*)0x7fff001feced = t404;
    *(uint8_t*)0x7fff001fecec = t405;
    *(uint8_t*)0x7fff001feceb = t406;
    *(uint8_t*)0x7fff001fecea = t407;
    *(uint8_t*)0x7fff001fece9 = t408;
    *(uint64_t*)0x7fff001fece8 = v4850;

    // 0x140b33f21: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4863;

    // 0x140b33f38: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4878;

    // 0x140b33f47: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4891;

    // 0x140b33f56: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t409;
    *(uint8_t*)0x7fff001fecce = t410;
    *(uint8_t*)0x7fff001feccd = t411;
    *(uint8_t*)0x7fff001feccc = t412;
    *(uint8_t*)0x7fff001feccb = t413;
    *(uint8_t*)0x7fff001fecca = t414;
    *(uint8_t*)0x7fff001fecc9 = t415;
    *(uint64_t*)0x7fff001fecc8 = v4904;

    // 0x140b33f65: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4917;

    // 0x140b33f7b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4934;

    // 0x140b33fba: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v4833;

    // 0x140b33fd2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5021;

    // 0x140b3400b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5083;

    // 0x140b3403c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4622;

    // 0x140b3407e: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v5190;

    // 0x140b340b6: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001ff02f = t416;
    *(uint8_t*)0x7fff001ff02e = t417;
    *(uint8_t*)0x7fff001ff02d = t418;
    *(uint8_t*)0x7fff001ff02c = t419;
    *(uint8_t*)0x7fff001ff02b = t420;
    *(uint8_t*)0x7fff001ff02a = t421;
    *(uint8_t*)0x7fff001ff029 = t422;
    *(uint64_t*)0x7fff001ff028 = v4876;

    // 0x140b34197: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4848;

    // 0x140b341c8: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5561;

    // 0x140b341e5: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140b34241: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5725;

    // 0x140b34275: cmp qword ptr [rbp - 0x38], r10
    *(bytes<0>*)<sym> = v5561;

    // 0x140b3427c: cmp rbx, r10
    *(bytes<0>*)<sym> = v5603;

    // 0x140b3428b: mov dword ptr [rax + r11], r8d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x1;
    *(uint32_t*)0x7fff001ff020 = 0x1;

    // 0x140b342ad: cmp r13, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b342b6: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b342ca: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x19;
    *(uint8_t*)0x7fff001fedfe = 0x53;
    *(uint8_t*)0x7fff001fedfd = 0xda;
    *(uint8_t*)0x7fff001fedfc = 0x52;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0xe5;
    *(uint8_t*)0x7fff001fedf9 = 0xb;
    *(uint64_t*)0x7fff001fedf8 = v5916;

    // 0x140b3430a: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x19;
    *(uint8_t*)0x7fff001ff00e = 0x53;
    *(uint8_t*)0x7fff001ff00d = 0xda;
    *(uint8_t*)0x7fff001ff00c = 0x52;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xe5;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v5984;

    // 0x140b3433a: mov byte ptr [rax + rdx], cl
    *(uint8_t*)0x7fff001fed30 = 0x38;

    // 0x140b34377: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6086;

    // 0x140b3438a: cmp qword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = v4529;

    // 0x140b343be: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6173;

    // 0x140b343d0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xa9;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xfb;
    *(uint64_t*)0x7fff001fed88 = v6202;

    // 0x140b34404: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6270;

    // 0x140b344c2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t423;
    *(uint8_t*)0x7fff001fedbe = t424;
    *(uint8_t*)0x7fff001fedbd = t425;
    *(uint8_t*)0x7fff001fedbc = t426;
    *(uint8_t*)0x7fff001fedbb = t427;
    *(uint8_t*)0x7fff001fedba = t428;
    *(uint8_t*)0x7fff001fedb9 = t429;
    *(uint64_t*)0x7fff001fedb8 = v6480;

    // 0x140b34525: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v6602;

    // 0x140b34563: and ecx, 0xf1056e
    *(bytes<0>*)<sym> = t437;

    // 0x140b34573: cmp rax, rdx
    *(bytes<0>*)<sym> = t438;

    // 0x140b3457a: or r9d, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x140b3457d: cmp rdi, 0x7daaa221
    *(bytes<0>*)<sym> = t440;

    // 0x140b34584: adc esi, 0
    *(bytes<0>*)<sym> = t441;

    // 0x140b34587: sub esi, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x140b3458a: add esi, 0x17882b7
    *(bytes<0>*)<sym> = t443;

    // 0x140b345d0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6240;

    // 0x140b3467b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7110;

    // 0x140b34774: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140b34785: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140b3478e: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140b3479d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140b347aa: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t444;
    *(uint8_t*)0x7fff001fee46 = t445;
    *(uint8_t*)0x7fff001fee45 = t446;
    *(uint8_t*)0x7fff001fee44 = t447;
    *(uint8_t*)0x7fff001fee43 = t448;
    *(uint8_t*)0x7fff001fee42 = t449;
    *(uint8_t*)0x7fff001fee41 = t450;
    *(uint64_t*)0x7fff001fee40 = v7522;

    // 0x140b347ad: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
    *(uint64_t*)0x7fff001fee48 = v7084;

    // 0x140b347b1: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
    *(uint64_t*)0x7fff001fee70 = v7283;

    // 0x140b347b5: mov qword ptr [r14 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t465;
    *(uint8_t*)0x7fff001fee96 = t466;
    *(uint8_t*)0x7fff001fee95 = t467;
    *(uint8_t*)0x7fff001fee94 = t468;
    *(uint8_t*)0x7fff001fee93 = t469;
    *(uint8_t*)0x7fff001fee92 = t470;
    *(uint8_t*)0x7fff001fee91 = t471;
    *(uint64_t*)0x7fff001fee90 = v7309;

    // 0x140b347bd: mov qword ptr [r14 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
    *(uint64_t*)0x7fff001feec8 = v7401;

    // 0x140b3486d: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t479;
    *(uint8_t*)0x7fff001fef2e = t480;
    *(uint8_t*)0x7fff001fef2d = t481;
    *(uint8_t*)0x7fff001fef2c = t482;
    *(uint8_t*)0x7fff001fef2b = t483;
    *(uint8_t*)0x7fff001fef2a = t484;
    *(uint8_t*)0x7fff001fef29 = t485;
    *(uint64_t*)0x7fff001fef28 = v7794;

    // 0x140b3492a: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t486;
    *(uint8_t*)0x7fff001fef36 = t487;
    *(uint8_t*)0x7fff001fef35 = t488;
    *(uint8_t*)0x7fff001fef34 = t489;
    *(uint8_t*)0x7fff001fef33 = t490;
    *(uint8_t*)0x7fff001fef32 = t491;
    *(uint8_t*)0x7fff001fef31 = t492;
    *(uint64_t*)0x7fff001fef30 = v8026;

    // 0x140b34960: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t493;
    *(uint8_t*)0x7fff001fef46 = t494;
    *(uint8_t*)0x7fff001fef45 = t495;
    *(uint8_t*)0x7fff001fef44 = t496;
    *(uint8_t*)0x7fff001fef43 = t497;
    *(uint8_t*)0x7fff001fef42 = t498;
    *(uint8_t*)0x7fff001fef41 = t499;
    *(uint64_t*)0x7fff001fef40 = v8093;

    // 0x140b349ac: mov qword ptr [r14 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8158;

    // 0x140b349be: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0x38;
    *(uint8_t*)0x7fff001feded = 0x5d;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0x51;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v8181;

    // 0x140b349d9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x11;
    *(uint8_t*)0x7fff001fee0e = 0x24;
    *(uint8_t*)0x7fff001fee0d = 0x50;
    *(uint8_t*)0x7fff001fee0c = 0x5d;
    *(uint8_t*)0x7fff001fee0b = 0x8a;
    *(uint8_t*)0x7fff001fee0a = 0x21;
    *(uint8_t*)0x7fff001fee09 = 0x63;
    *(uint64_t*)0x7fff001fee08 = v8216;

    // 0x140b349ee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8245;

    // 0x140b34a15: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x6d;
    *(uint8_t*)0x7fff001fee1e = 0x5d;
    *(uint8_t*)0x7fff001fee1d = 0x13;
    *(uint8_t*)0x7fff001fee1c = 0x97;
    *(uint8_t*)0x7fff001fee1b = 0xfb;
    *(uint8_t*)0x7fff001fee1a = 0x63;
    *(uint8_t*)0x7fff001fee19 = 0x6c;
    *(uint64_t*)0x7fff001fee18 = v8278;

    // 0x140b34ab8: mov qword ptr [r12 + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8429;

    // 0x140b34ac7: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t500;
    *(uint8_t*)0x7fff001fef96 = t501;
    *(uint8_t*)0x7fff001fef95 = t502;
    *(uint8_t*)0x7fff001fef94 = t503;
    *(uint8_t*)0x7fff001fef93 = t504;
    *(uint8_t*)0x7fff001fef92 = t505;
    *(uint8_t*)0x7fff001fef91 = t506;
    *(uint64_t*)0x7fff001fef90 = v8450;

    // 0x140b34af9: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t507;
    *(uint8_t*)0x7fff001fef9e = t508;
    *(uint8_t*)0x7fff001fef9d = t509;
    *(uint8_t*)0x7fff001fef9c = t510;
    *(uint8_t*)0x7fff001fef9b = t511;
    *(uint8_t*)0x7fff001fef9a = t512;
    *(uint8_t*)0x7fff001fef99 = t513;
    *(uint64_t*)0x7fff001fef98 = v8481;

    // 0x140b34b24: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8519;

    // 0x140b34b2c: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8506;

    // 0x140b34bae: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t514;
    *(uint8_t*)0x7fff001fefb6 = t515;
    *(uint8_t*)0x7fff001fefb5 = t516;
    *(uint8_t*)0x7fff001fefb4 = t517;
    *(uint8_t*)0x7fff001fefb3 = t518;
    *(uint8_t*)0x7fff001fefb2 = t519;
    *(uint8_t*)0x7fff001fefb1 = t520;
    *(uint64_t*)0x7fff001fefb0 = v8714;

    // 0x140b34bf7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x47;
    *(uint8_t*)0x7fff001fefde = 0xae;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0x93;
    *(uint8_t*)0x7fff001fefdb = 0xf4;
    *(uint8_t*)0x7fff001fefda = 0xcf;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v8797;

    // 0x140b34c14: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x17;
    *(uint8_t*)0x7fff001fefe6 = 0x2c;
    *(uint8_t*)0x7fff001fefe5 = 0x4d;
    *(uint8_t*)0x7fff001fefe4 = 0x3e;
    *(uint8_t*)0x7fff001fefe3 = 0x68;
    *(uint8_t*)0x7fff001fefe2 = 0x35;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v8826;

    // 0x140494bb6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x140494bbb;

    // 0x140494bc3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x140494bc7;

    // 0x1953da522ee50bcb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t521;
    *(uint8_t*)0x1953da522ee50bcb = t521;

    // 0x1953da522ee50bcd: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t522;
    *(uint8_t*)0x1953da522ee50bcb = t522;

    // 0x1953da522ee50bcf: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t523;
    *(uint8_t*)0x1953da522ee50bcb = t523;

    // 0x1953da522ee50bd1: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t524;
    *(uint8_t*)0x1953da522ee50bcb = t524;

    // 0x1953da522ee50bd3: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t525;
    *(uint8_t*)0x1953da522ee50bcb = t525;

    // 0x1953da522ee50bd5: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t526;
    *(uint8_t*)0x1953da522ee50bcb = t526;

    // 0x1953da522ee50bd7: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t527;
    *(uint8_t*)0x1953da522ee50bcb = t527;

    // 0x1953da522ee50bd9: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t528;
    *(uint8_t*)0x1953da522ee50bcb = t528;

    // 0x1953da522ee50bdb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t529;
    *(uint8_t*)0x1953da522ee50bcb = t529;

    // 0x1953da522ee50bdd: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t530;
    *(uint8_t*)0x1953da522ee50bcb = t530;

    // 0x1953da522ee50bdf: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t531;
    *(uint8_t*)0x1953da522ee50bcb = t531;

    // 0x1953da522ee50be1: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t532;
    *(uint8_t*)0x1953da522ee50bcb = t532;

    // 0x1953da522ee50be3: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t533;
    *(uint8_t*)0x1953da522ee50bcb = t533;

    // 0x1953da522ee50be5: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t534;
    *(uint8_t*)0x1953da522ee50bcb = t534;

    // 0x1953da522ee50be7: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t535;
    *(uint8_t*)0x1953da522ee50bcb = t535;

    // 0x1953da522ee50be9: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t536;
    *(uint8_t*)0x1953da522ee50bcb = t536;

    // 0x1953da522ee50beb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t537;
    *(uint8_t*)0x1953da522ee50bcb = t537;

    // 0x1953da522ee50bed: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t538;
    *(uint8_t*)0x1953da522ee50bcb = t538;

    // 0x1953da522ee50bef: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t539;
    *(uint8_t*)0x1953da522ee50bcb = t539;

    // 0x1953da522ee50bf1: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t540;
    *(uint8_t*)0x1953da522ee50bcb = t540;

    // 0x1953da522ee50bf3: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t541;
    *(uint8_t*)0x1953da522ee50bcb = t541;

    // 0x1953da522ee50bf5: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t542;
    *(uint8_t*)0x1953da522ee50bcb = t542;

    // 0x1953da522ee50bf7: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t543;
    *(uint8_t*)0x1953da522ee50bcb = t543;

    // 0x1953da522ee50bf9: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t544;
    *(uint8_t*)0x1953da522ee50bcb = t544;

    // 0x1953da522ee50bfb: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t545;
    *(uint8_t*)0x1953da522ee50bcb = t545;

    // 0x1953da522ee50bfd: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t546;
    *(uint8_t*)0x1953da522ee50bcb = t546;

    // 0x1953da522ee50bff: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t547;
    *(uint8_t*)0x1953da522ee50bcb = t547;

    // 0x1953da522ee50c01: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t548;
    *(uint8_t*)0x1953da522ee50bcb = t548;

    // 0x1953da522ee50c03: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t549;
    *(uint8_t*)0x1953da522ee50bcb = t549;

    // 0x1953da522ee50c05: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t550;
    *(uint8_t*)0x1953da522ee50bcb = t550;

    // 0x1953da522ee50c07: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t551;
    *(uint8_t*)0x1953da522ee50bcb = t551;

    // 0x1953da522ee50c09: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t552;
    *(uint8_t*)0x1953da522ee50bcb = t552;

    // 0x1953da522ee50c0b: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t553;
    *(uint8_t*)0x1953da522ee50bcb = t553;

    // 0x1953da522ee50c0d: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t554;
    *(uint8_t*)0x1953da522ee50bcb = t554;

    // 0x1953da522ee50c0f: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t555;
    *(uint8_t*)0x1953da522ee50bcb = t555;

    // 0x1953da522ee50c11: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t556;
    *(uint8_t*)0x1953da522ee50bcb = t556;

    // 0x1953da522ee50c13: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t557;
    *(uint8_t*)0x1953da522ee50bcb = t557;

    // 0x1953da522ee50c15: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t558;
    *(uint8_t*)0x1953da522ee50bcb = t558;

    // 0x1953da522ee50c17: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t559;
    *(uint8_t*)0x1953da522ee50bcb = t559;

    // 0x1953da522ee50c19: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t560;
    *(uint8_t*)0x1953da522ee50bcb = t560;

    // 0x1953da522ee50c1b: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t561;
    *(uint8_t*)0x1953da522ee50bcb = t561;

    // 0x1953da522ee50c1d: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t562;
    *(uint8_t*)0x1953da522ee50bcb = t562;

    // 0x1953da522ee50c1f: add byte ptr [rax], al
    *(uint8_t*)0x1953da522ee50bcb = t563;
    *(uint8_t*)0x1953da522ee50bcb = t563;
```
