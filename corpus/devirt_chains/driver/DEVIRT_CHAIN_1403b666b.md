# Devirtualized pseudocode — chain driver_1403b666b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b666b` |
| seed | `0xa852e0bf03372eb2` |
| insns_emulated | `3714` |
| expected_insns | `1188` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x58f0fd69d087b33e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1129 |
| raw mem_writes | 6270 |
| stmts after lifting | 2609 |
| constant-only writes before fold | 1543 |
| constant-only writes after fold  | 1543 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 855 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x6949e1f478efd5ac
   rcx = 0x2175cd83aa1d1433
   rdx = 0x58f0fd69d087a034
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x58f0fd69d087b340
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
   t35 = concat(extract<63:8>(v3782), 0x0)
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
   t53 = concat(0x12bfb7059701e7, ((v4130 == 1) ? 0x1 : 0x0))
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
   t76 = concat(0x9c5d8bb9b5788e, (((v4296 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)))
   t77 = concat(0x9c5d8bb9b5788e, ((((v4296 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4226 == 1) ? 0x1 : 0x0)))
   t78 = zext<?>(v4609)
   t79 = (v6002 * v4804)
   t80 = (v6008 - v6010)
   t81 = (v6316 ^ v6312)
   t82 = (v6318 * v6312)
   t83 = (v6329 >> 0x3c)
   t84 = (v6338 >> 0x20)
   t85 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
   t86 = (v6347 ^ v6325)
   t87 = (v6366 * v6312)
   t88 = (v6373 ^ v3738)
   t89 = (v6414 + v6406)
   t90 = (v6428 ^ v6424)
   t91 = (v6430 * v6424)
   t92 = (v6441 >> 0x3c)
   t93 = (v6450 >> 0x20)
   t94 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t95 = (v6459 ^ v6437)
   t96 = (v6466 * v6424)
   t97 = (v6473 ^ v4120)
   t98 = (v6559 + v6551)
   t99 = (v6620 & v6618)
  t100 = (v6622 + v6622)
  t101 = (v6618 + v6426)
  t102 = (v6637 - v6629)
  t103 = (v6645 & v6655)
  t104 = (v6647 & v6655)
  t105 = (v6671 >> 0x27)
  t106 = (v6680 >> 0x26)
  t107 = zext<?>(v6689)
  t108 = (v6697 >> 0x6)
  t109 = concat(0x0, (((~(v6715) & ~(v6719)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6723)
  t111 = zext<?>(v6739)
  t112 = zext<?>(v6748)
  t113 = zext<?>(v6757)
  t114 = (v6758 << 0x27)
  t115 = (v6766 | v6664)
  t116 = (v6782 - v6773)
  t117 = -(v6798)
  t118 = (v6877 - v6798)
  t119 = (v6925 * v6780)
  t120 = (v6927 - v6798)
  t121 = (v6955 * v6780)
  t122 = (v6957 - v6798)
  t123 = (v7089 * v7091)
  t124 = (v7091 - v7097)
  t125 = (v7097 + v7127)
  t126 = (v7148 - v7140)
  t127 = (v7150 + v7158)
  t128 = (v7099 - v7172)
  t129 = (v7093 - v7140)
  t130 = (v6004 - v7140)
  t131 = (v7617 * v7619)
  t132 = (v7625 * v7619)
  t133 = (v7133 - v7645)
  t134 = (v7653 + v7661)
  t135 = (v7631 - v7677)
  t136 = (v7621 - v7645)
  t137 = (v7627 - v7645)
  t138 = (v7901 * v4791)
  t139 = (v8546 * v8548)
  t140 = (v8548 - v8476)
  t141 = -(v8568)
  t142 = (v8550 - v8568)
  t143 = (v8610 - v8568)
  t144 = (v8730 - v8213)
  t145 = (v8752 + v8750)
  t146 = (v9084 * v9082)
  t147 = (v9090 >> 0x20)
  t148 = (v9099 >> 0x3c)
  t149 = (v9092 >> (zext<64>(extract<7:0>(v9101)) & 0x3f))
  t150 = (v9108 ^ v9086)
  t151 = (v9115 * v9082)
  t152 = (v9122 ^ v9080)
  t153 = concat(extract<63:8>(v9020), 0x0)
  t154 = (v9137 * v9126)
  t155 = (v9143 ^ v9080)
  t156 = (v9145 ^ v9139)
  t157 = (v9159 * v9126)
  t158 = (v9165 - v9161)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v3651)
  t244 = extract<55:48>(v3651)
  t245 = extract<47:40>(v3651)
  t246 = extract<39:32>(v3651)
  t247 = extract<31:24>(v3651)
  t248 = extract<23:16>(v3651)
  t249 = extract<15:8>(v3651)
  t250 = extract<63:56>(v3738)
  t251 = extract<55:48>(v3738)
  t252 = extract<47:40>(v3738)
  t253 = extract<39:32>(v3738)
  t254 = extract<31:24>(v3738)
  t255 = extract<23:16>(v3738)
  t256 = extract<15:8>(v3738)
  t257 = (v3966 - v3973)
  t258 = (v4113 - v4122)
  t259 = extract<63:56>(v4053)
  t260 = extract<55:48>(v4053)
  t261 = extract<47:40>(v4053)
  t262 = extract<39:32>(v4053)
  t263 = extract<31:24>(v4053)
  t264 = extract<23:16>(v4053)
  t265 = extract<15:8>(v4053)
  t266 = extract<63:56>(v4120)
  t267 = extract<55:48>(v4120)
  t268 = extract<47:40>(v4120)
  t269 = extract<39:32>(v4120)
  t270 = extract<31:24>(v4120)
  t271 = extract<23:16>(v4120)
  t272 = extract<15:8>(v4120)
  t273 = (v4211 - v4218)
  t274 = (v4281 - v4288)
  t275 = extract<31:0>(v4228)
  t276 = ((((v4226 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4296 == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v4324)
  t278 = extract<63:56>(v4558)
  t279 = extract<55:48>(v4558)
  t280 = extract<47:40>(v4558)
  t281 = extract<39:32>(v4558)
  t282 = extract<31:24>(v4558)
  t283 = extract<23:16>(v4558)
  t284 = extract<15:8>(v4558)
  t285 = ((((v4296 == 1) ? 0x1 : 0x0) & ((v4130 == 1) ? 0x1 : 0x0)) & ((v4226 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v4608)
  t287 = extract<63:56>(v4791)
  t288 = extract<55:48>(v4791)
  t289 = extract<47:40>(v4791)
  t290 = extract<39:32>(v4791)
  t291 = extract<31:24>(v4791)
  t292 = extract<23:16>(v4791)
  t293 = extract<15:8>(v4791)
  t294 = extract<63:56>(v4804)
  t295 = extract<55:48>(v4804)
  t296 = extract<47:40>(v4804)
  t297 = extract<39:32>(v4804)
  t298 = extract<31:24>(v4804)
  t299 = extract<23:16>(v4804)
  t300 = extract<15:8>(v4804)
  t301 = extract<63:56>(v4817)
  t302 = extract<55:48>(v4817)
  t303 = extract<47:40>(v4817)
  t304 = extract<39:32>(v4817)
  t305 = extract<31:24>(v4817)
  t306 = extract<23:16>(v4817)
  t307 = extract<15:8>(v4817)
  t308 = extract<63:56>(v4832)
  t309 = extract<55:48>(v4832)
  t310 = extract<47:40>(v4832)
  t311 = extract<39:32>(v4832)
  t312 = extract<31:24>(v4832)
  t313 = extract<23:16>(v4832)
  t314 = extract<15:8>(v4832)
  t315 = extract<63:56>(v4847)
  t316 = extract<55:48>(v4847)
  t317 = extract<47:40>(v4847)
  t318 = extract<39:32>(v4847)
  t319 = extract<31:24>(v4847)
  t320 = extract<23:16>(v4847)
  t321 = extract<15:8>(v4847)
  t322 = extract<63:56>(v4901)
  t323 = extract<55:48>(v4901)
  t324 = extract<47:40>(v4901)
  t325 = extract<39:32>(v4901)
  t326 = extract<31:24>(v4901)
  t327 = extract<23:16>(v4901)
  t328 = extract<15:8>(v4901)
  t329 = extract<63:56>(v4873)
  t330 = extract<55:48>(v4873)
  t331 = extract<47:40>(v4873)
  t332 = extract<39:32>(v4873)
  t333 = extract<31:24>(v4873)
  t334 = extract<23:16>(v4873)
  t335 = extract<15:8>(v4873)
  t336 = extract<63:56>(v6477)
  t337 = extract<55:48>(v6477)
  t338 = extract<47:40>(v6477)
  t339 = extract<39:32>(v6477)
  t340 = extract<31:24>(v6477)
  t341 = extract<23:16>(v6477)
  t342 = extract<15:8>(v6477)
  t343 = (extract<31:0>(v6682) & 0xf1056e)
  t344 = (v6664 - v6657)
  t345 = (extract<31:0>(v6721) | v6689)
  t346 = (v6699 - 0x7daaa221)
  t347 = (extract<31:0>(v6673) + zext<?>(v6733))
  t348 = (v6739 - v6723)
  t349 = (v6748 + 0x17882b7)
  t350 = extract<63:56>(v7081)
  t351 = extract<55:48>(v7081)
  t352 = extract<47:40>(v7081)
  t353 = extract<39:32>(v7081)
  t354 = extract<31:24>(v7081)
  t355 = extract<23:16>(v7081)
  t356 = extract<15:8>(v7081)
  t357 = extract<63:56>(v7280)
  t358 = extract<55:48>(v7280)
  t359 = extract<47:40>(v7280)
  t360 = extract<39:32>(v7280)
  t361 = extract<31:24>(v7280)
  t362 = extract<23:16>(v7280)
  t363 = extract<15:8>(v7280)
  t364 = extract<63:56>(v7306)
  t365 = extract<55:48>(v7306)
  t366 = extract<47:40>(v7306)
  t367 = extract<39:32>(v7306)
  t368 = extract<31:24>(v7306)
  t369 = extract<23:16>(v7306)
  t370 = extract<15:8>(v7306)
  t371 = extract<63:56>(v7398)
  t372 = extract<55:48>(v7398)
  t373 = extract<47:40>(v7398)
  t374 = extract<39:32>(v7398)
  t375 = extract<31:24>(v7398)
  t376 = extract<23:16>(v7398)
  t377 = extract<15:8>(v7398)
  t378 = extract<63:56>(v7791)
  t379 = extract<55:48>(v7791)
  t380 = extract<47:40>(v7791)
  t381 = extract<39:32>(v7791)
  t382 = extract<31:24>(v7791)
  t383 = extract<23:16>(v7791)
  t384 = extract<15:8>(v7791)
  t385 = extract<63:56>(v8090)
  t386 = extract<55:48>(v8090)
  t387 = extract<47:40>(v8090)
  t388 = extract<39:32>(v8090)
  t389 = extract<31:24>(v8090)
  t390 = extract<23:16>(v8090)
  t391 = extract<15:8>(v8090)
  t392 = extract<63:56>(v8447)
  t393 = extract<55:48>(v8447)
  t394 = extract<47:40>(v8447)
  t395 = extract<39:32>(v8447)
  t396 = extract<31:24>(v8447)
  t397 = extract<23:16>(v8447)
  t398 = extract<15:8>(v8447)
  t399 = extract<63:56>(v8478)
  t400 = extract<55:48>(v8478)
  t401 = extract<47:40>(v8478)
  t402 = extract<39:32>(v8478)
  t403 = extract<31:24>(v8478)
  t404 = extract<23:16>(v8478)
  t405 = extract<15:8>(v8478)
  t406 = extract<63:56>(v8711)
  t407 = extract<55:48>(v8711)
  t408 = extract<47:40>(v8711)
  t409 = extract<39:32>(v8711)
  t410 = extract<31:24>(v8711)
  t411 = extract<23:16>(v8711)
  t412 = extract<15:8>(v8711)
  t413 = extract<63:56>(v8990)
  t414 = extract<55:48>(v8990)
  t415 = extract<47:40>(v8990)
  t416 = extract<39:32>(v8990)
  t417 = extract<31:24>(v8990)
  t418 = extract<23:16>(v8990)
  t419 = extract<15:8>(v8990)
  t420 = extract<63:56>(v9020)
  t421 = extract<55:48>(v9020)
  t422 = extract<47:40>(v9020)
  t423 = extract<39:32>(v9020)
  t424 = extract<31:24>(v9020)
  t425 = extract<23:16>(v9020)
  t426 = extract<15:8>(v9020)
  t427 = extract<7:0>(v9161)
  t428 = (0x2 * extract<7:0>(v9161))
  t429 = (0x3 * extract<7:0>(v9161))
  t430 = (0x4 * extract<7:0>(v9161))
  t431 = (0x5 * extract<7:0>(v9161))
  t432 = (0x6 * extract<7:0>(v9161))
  t433 = (0x7 * extract<7:0>(v9161))
  t434 = (0x8 * extract<7:0>(v9161))
  t435 = (0x9 * extract<7:0>(v9161))
  t436 = (0xa * extract<7:0>(v9161))
  t437 = (0xb * extract<7:0>(v9161))
  t438 = (0xc * extract<7:0>(v9161))
  t439 = (0xd * extract<7:0>(v9161))
  t440 = (0xe * extract<7:0>(v9161))
  t441 = (0xf * extract<7:0>(v9161))
  t442 = (0x10 * extract<7:0>(v9161))
  t443 = (0x11 * extract<7:0>(v9161))
  t444 = (0x12 * extract<7:0>(v9161))
  t445 = (0x13 * extract<7:0>(v9161))
  t446 = (0x14 * extract<7:0>(v9161))
  t447 = (0x15 * extract<7:0>(v9161))
  t448 = (0x16 * extract<7:0>(v9161))
  t449 = (0x17 * extract<7:0>(v9161))
  t450 = (0x18 * extract<7:0>(v9161))
  t451 = (0x19 * extract<7:0>(v9161))
  t452 = (0x1a * extract<7:0>(v9161))
  t453 = (0x1b * extract<7:0>(v9161))
  t454 = (0x1c * extract<7:0>(v9161))
  t455 = (0x1d * extract<7:0>(v9161))
  t456 = (0x1e * extract<7:0>(v9161))
  t457 = (0x1f * extract<7:0>(v9161))
  t458 = (0x20 * extract<7:0>(v9161))
  t459 = (0x21 * extract<7:0>(v9161))
  t460 = (0x22 * extract<7:0>(v9161))
  t461 = (0x23 * extract<7:0>(v9161))
  t462 = (0x24 * extract<7:0>(v9161))
  t463 = (0x25 * extract<7:0>(v9161))
  t464 = (0x26 * extract<7:0>(v9161))
  t465 = (0x27 * extract<7:0>(v9161))
  t466 = (0x28 * extract<7:0>(v9161))
  t467 = (0x29 * extract<7:0>(v9161))
  t468 = (0x2a * extract<7:0>(v9161))
  t469 = (0x2b * extract<7:0>(v9161))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142999a4e: mov rax, qword ptr [r12]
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
    rcx = v2952;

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

    // 0x140b33db4: or rax, rdx
    rax = v4419;

    // 0x140b33dc9: or rax, rdx
    rax = v4450;

    // 0x140b33dcc: or r11, r13
    r11 = v4403;

    // 0x140b33dcf: mov rbx, r13
    rbx = v4412;

    // 0x140b33dd6: or r11, rax
    r11 = v4470;

    // 0x140b33dea: imul rax, r11
    rax = v4508;

    // 0x140b33dfb: mov r11, qword ptr [rbp - 0x20]
    r11 = v3272;

    // 0x140b33e07: and cl, byte ptr [rbp - 0x88]
    rcx = t76;

    // 0x140b33e0d: and cl, r9b
    rcx = t77;

    // 0x140b33e10: imul rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140b33e20: mov rax, rsi
    rax = v4348;

    // 0x140b33e23: mov r8, qword ptr [rbp - 0x10]
    r8 = v2909;

    // 0x140b33e2c: mov r10, rdi
    r10 = v4104;

    // 0x140b33e32: mov r14, qword ptr [rbp - 0x28]
    r14 = v2890;

    // 0x140b33e3b: mov r9, rax
    r9 = v4573;

    // 0x140b33e3e: movzx ecx, cl
    rcx = t78;

    // 0x140b33e44: mov r13, r10
    r13 = v4586;

    // 0x140b33e56: mov r15, r8
    r15 = v4575;

    // 0x140b33e64: or rdx, rsi
    rdx = v4577;

    // 0x140b33e67: or rdx, rdi
    rdx = v4599;

    // 0x140b33e6a: or rdx, r8
    rdx = v4671;

    // 0x140b33e6d: or rdx, rcx
    rdx = v4687;

    // 0x140b33e70: or rax, rbx
    rax = v4477;

    // 0x140b33e73: or rax, rdx
    rax = v4694;

    // 0x140b33e80: imul rcx, rax
    rcx = v4715;

    // 0x140b33e8e: mul rdx
    rax = v4721;

    // 0x140b33e91: add rdx, rcx
    rdx = v4717;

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
    rsi = v4955;

    // 0x140b33fac: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2954;

    // 0x140b33fb3: imul rdi, r11
    rdi = v4975;

    // 0x140b33ff3: imul rsi, r11
    rsi = v5050;

    // 0x140b3401f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2807;

    // 0x140b34023: mov rcx, rbx
    rcx = v5102;

    // 0x140b34046: imul rsi, rcx
    rsi = v5116;

    // 0x140b3404a: mov r8, qword ptr [rbp - 0x110]
    r8 = v2792;

    // 0x140b3408f: mov rsi, rbx
    rsi = v5102;

    // 0x140b340a2: imul rdi, rcx
    rdi = v5229;

    // 0x140b340c7: mov rax, rbx
    rax = v5102;

    // 0x140b340da: imul rdx, rcx
    rdx = v5291;

    // 0x140b34112: add rdx, rax
    rdx = v5321;

    // 0x140b34136: mov rax, rbx
    rax = v5102;

    // 0x140b3413c: sub rax, rcx
    rax = v5400;

    // 0x140b3413f: mov rsi, rax
    rsi = v5408;

    // 0x140b34152: add rdx, rcx
    rdx = v5428;

    // 0x140b34159: add rdx, rax
    rdx = v5436;

    // 0x140b3418b: mov r15, r10
    r15 = v4845;

    // 0x140b3418e: mov rcx, r10
    rcx = v4845;

    // 0x140b34194: mov rax, r10
    rax = v4845;

    // 0x140b341ac: mov rbx, r8
    rbx = v5532;

    // 0x140b341ba: mov r9, rsi
    r9 = v5545;

    // 0x140b341cc: add r9, r10
    r9 = v5558;

    // 0x140b341cf: mov r10, r9
    r10 = v5573;

    // 0x140b341d2: add r9, rbx
    r9 = v5538;

    // 0x140b34203: add r9, r13
    r9 = v5635;

    // 0x140b34206: mov r13, r9
    r13 = v5637;

    // 0x140b34209: sub r9, r12
    r9 = v5637;

    // 0x140b34235: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4914;

    // 0x140b34245: mov r12, qword ptr [rbp - 0x48]
    r12 = v2794;

    // 0x140b3426c: mov r15, rbx
    r15 = v5600;

    // 0x140b342d5: add rdi, r14
    rdi = v5931;

    // 0x140b342d8: mov rax, r15
    rax = v5913;

    // 0x140b342fd: add rax, rcx
    rax = v5973;

    // 0x140b34318: imul rbx, qword ptr [rbp - 0xd8]
    rbx = t79;

    // 0x140b34320: mov rax, rbx
    rax = v6004;

    // 0x140b3432a: sub rax, rdx
    rax = t80;

    // 0x140b34347: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3030;

    // 0x140b3434e: mov rdx, r8
    rdx = v6032;

    // 0x140b34358: mov rcx, rdx
    rcx = v6043;

    // 0x140b3435f: mov rdi, rdx
    rdi = v6043;

    // 0x140b3439c: mov rdi, r8
    rdi = v6032;

    // 0x140b343a6: mov rcx, rdi
    rcx = v6139;

    // 0x140b343ad: mov r9, rdi
    r9 = v6139;

    // 0x140b343b7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3335;

    // 0x140b343e4: mov rax, qword ptr [rbp - 0x10]
    rax = v2909;

    // 0x140b343fe: sub rax, rsi
    rax = v6257;

    // 0x140b3440c: add rax, rsi
    rax = v6246;

    // 0x140b3440f: mov rcx, r9
    rcx = v6199;

    // 0x140b34412: sub rcx, rax
    rcx = v6292;

    // 0x140b3442c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3651;

    // 0x140b34433: mov rdi, r14
    rdi = v6314;

    // 0x140b34436: xor rdi, rdx
    rdi = t81;

    // 0x140b34439: imul rdi, rdx
    rdi = t82;

    // 0x140b3443d: mov rcx, rdi
    rcx = v6325;

    // 0x140b34440: shr rcx, 0x3c
    rcx = t83;

    // 0x140b34444: mov r8, rdi
    r8 = v6325;

    // 0x140b34447: shr r8, 0x20
    r8 = t84;

    // 0x140b3444b: shr r8, cl
    r8 = t85;

    // 0x140b34452: add rsi, rax
    rsi = v6284;

    // 0x140b34455: xor r8, rdi
    r8 = t86;

    // 0x140b34458: imul r8, rdx
    r8 = t87;

    // 0x140b3445c: xor r8, qword ptr [rbp - 0x128]
    r8 = t88;

    // 0x140b3446d: sub rax, rsi
    rax = v6384;

    // 0x140b34475: sub r8, rsi
    r8 = v6377;

    // 0x140b34478: sub r8, rax
    r8 = v6398;

    // 0x140b34485: add rdx, r8
    rdx = t89;

    // 0x140b34492: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4053;

    // 0x140b34499: mov r9, r15
    r9 = v6426;

    // 0x140b3449c: xor r9, rdi
    r9 = t90;

    // 0x140b3449f: imul r9, rdi
    r9 = t91;

    // 0x140b344a3: mov rcx, r9
    rcx = v6437;

    // 0x140b344a6: shr rcx, 0x3c
    rcx = t92;

    // 0x140b344aa: mov r8, r9
    r8 = v6437;

    // 0x140b344ad: shr r8, 0x20
    r8 = t93;

    // 0x140b344b1: shr r8, cl
    r8 = t94;

    // 0x140b344b4: xor r8, r9
    r8 = t95;

    // 0x140b344b7: imul r8, rdi
    r8 = t96;

    // 0x140b344bb: xor r8, qword ptr [rbp - 0x118]
    r8 = t97;

    // 0x140b344cf: add rcx, rsi
    rcx = v6358;

    // 0x140b344d2: mov rdi, r8
    rdi = v6477;

    // 0x140b344d5: sub rdi, rsi
    rdi = v6509;

    // 0x140b344d8: sub rdi, rax
    rdi = v6511;

    // 0x140b344db: sub rdi, rdx
    rdi = v6519;

    // 0x140b344e8: sub rax, rcx
    rax = v6535;

    // 0x140b344eb: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4419;

    // 0x140b344f6: sub rdi, rax
    rdi = v6527;

    // 0x140b34503: add rdx, rdi
    rdx = t98;

    // 0x140b34506: add rcx, qword ptr [rbp - 0x60]
    rcx = v4778;

    // 0x140b3450a: add rcx, rax
    rcx = v6569;

    // 0x140b34522: add rax, rdx
    rax = v6587;

    // 0x140b34533: mov rcx, r15
    rcx = v6426;

    // 0x140b34536: and rcx, rax
    rcx = t99;

    // 0x140b34539: add rcx, rcx
    rcx = t100;

    // 0x140b3453c: add rax, r15
    rax = t101;

    // 0x140b3453f: mov rdx, rax
    rdx = v6637;

    // 0x140b34542: sub rax, rcx
    rax = t102;

    // 0x140b3454f: and rdx, rcx
    rdx = t103;

    // 0x140b34552: and rax, rcx
    rax = t104;

    // 0x140b34555: mov rsi, r15
    rsi = v6426;

    // 0x140b34558: shr rsi, 0x27
    rsi = t105;

    // 0x140b3455c: mov rcx, r15
    rcx = v6426;

    // 0x140b3455f: shr rcx, 0x26
    rcx = t106;

    // 0x140b34563: and ecx, 0xf1056e
    rcx = t107;

    // 0x140b34569: mov rdi, rdx
    rdi = v6657;

    // 0x140b3456c: shr rdi, 6
    rdi = t108;

    // 0x140b34576: seta r9b
    r9 = t109;

    // 0x140b3457a: or r9d, ecx
    r9 = t110;

    // 0x140b34584: adc esi, 0
    rsi = t111;

    // 0x140b34587: sub esi, r9d
    rsi = t112;

    // 0x140b3458a: add esi, 0x17882b7
    rsi = t113;

    // 0x140b34590: shl rsi, 0x27
    rsi = t114;

    // 0x140b34594: or rsi, rax
    rsi = t115;

    // 0x140b34597: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4791;

    // 0x140b3459e: mov r11, rdi
    r11 = v6780;

    // 0x140b345a1: sub r11, rsi
    r11 = t116;

    // 0x140b345a4: mov rax, r11
    rax = v6784;

    // 0x140b345ac: add rsi, rax
    rsi = v6773;

    // 0x140b345b8: mov r9, qword ptr [rbp - 0x70]
    r9 = v5018;

    // 0x140b345bf: sub r9, rsi
    r9 = t117;

    // 0x140b345c7: add rax, r9
    rax = v6840;

    // 0x140b345ca: sub r11, rax
    r11 = v6784;

    // 0x140b345cd: mov rcx, r11
    rcx = v6852;

    // 0x140b345d8: mov rax, r14
    rax = v6314;

    // 0x140b345db: sub rax, rsi
    rax = t118;

    // 0x140b345de: sub rax, rcx
    rax = v6879;

    // 0x140b345e1: sub rax, r9
    rax = v6887;

    // 0x140b345e4: mov r15, qword ptr [rbp - 0x50]
    r15 = v4450;

    // 0x140b345ec: sub r11, rcx
    r11 = v6852;

    // 0x140b345ef: sub r11, rax
    r11 = v6909;

    // 0x140b345fc: imul rdx, rdi
    rdx = t119;

    // 0x140b34600: sub rdx, rsi
    rdx = t120;

    // 0x140b34603: sub rdx, rcx
    rdx = v6931;

    // 0x140b34606: sub rdx, r9
    rdx = v6939;

    // 0x140b34613: imul r14, rdi
    r14 = t121;

    // 0x140b34617: sub r14, rsi
    r14 = t122;

    // 0x140b3461a: sub r14, rcx
    r14 = v6961;

    // 0x140b3461d: sub r14, r9
    r14 = v6969;

    // 0x140b34620: add r9, rsi
    r9 = v6798;

    // 0x140b34623: add r9, rcx
    r9 = v6985;

    // 0x140b34626: mov r8, qword ptr [rbp - 0x30]
    r8 = v4412;

    // 0x140b3462e: sub rdx, r11
    rdx = v6947;

    // 0x140b34631: sub rdx, rax
    rdx = v7007;

    // 0x140b34634: sub r14, r11
    r14 = v6977;

    // 0x140b34637: sub r14, rax
    r14 = v7023;

    // 0x140b3463a: add r9, rax
    r9 = v6993;

    // 0x140b3463d: add r9, r11
    r9 = v7039;

    // 0x140b34644: sub r14, rdx
    r14 = v7031;

    // 0x140b34647: add r9, rdx
    r9 = v7047;

    // 0x140b3464a: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4328;

    // 0x140b34655: add r9, r14
    r9 = v7067;

    // 0x140b34662: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4804;

    // 0x140b34669: imul rax, rdx
    rax = t123;

    // 0x140b3466d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3030;

    // 0x140b34674: sub rdx, rsi
    rdx = t124;

    // 0x140b34677: or r10, qword ptr [rbp - 0x80]
    r10 = v4365;

    // 0x140b3467f: mov rcx, r10
    rcx = v7107;

    // 0x140b34682: imul rcx, rdx
    rcx = v7099;

    // 0x140b34693: add rsi, rcx
    rsi = t125;

    // 0x140b34696: mov r11, r10
    r11 = v7133;

    // 0x140b34699: sub r11, rsi
    r11 = t126;

    // 0x140b346a6: add r11, r14
    r11 = t127;

    // 0x140b346ad: add rcx, r11
    rcx = v7127;

    // 0x140b346b0: sub rdx, rcx
    rdx = t128;

    // 0x140b346b3: sub rax, rsi
    rax = t129;

    // 0x140b346b6: sub rax, r11
    rax = v7188;

    // 0x140b346b9: sub rbx, rsi
    rbx = t130;

    // 0x140b346bc: sub rbx, r11
    rbx = v7204;

    // 0x140b346bf: add r11, rsi
    r11 = v7140;

    // 0x140b346c6: sub rax, rdx
    rax = v7196;

    // 0x140b346c9: sub rbx, rdx
    rbx = v7212;

    // 0x140b346cc: add r11, rdx
    r11 = v7220;

    // 0x140b346d3: sub rbx, rax
    rbx = v7240;

    // 0x140b346d6: add r11, rax
    r11 = v7248;

    // 0x140b346dd: add r11, rbx
    r11 = v7268;

    // 0x140b346ea: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4490;

    // 0x140b346f1: imul rax, rcx
    rax = v7288;

    // 0x140b34702: imul r13, qword ptr [rbp - 0xd0]
    r13 = v4053;

    // 0x140b34714: imul rax, rcx
    rax = v7310;

    // 0x140b34725: mov rax, qword ptr [rbp - 0x70]
    rax = v5018;

    // 0x140b34729: mov r14, rax
    r14 = v7326;

    // 0x140b34751: or rdi, r15
    rdi = v7366;

    // 0x140b34758: imul r12, qword ptr [rbp - 0x90]
    r12 = v4817;

    // 0x140b3479f: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x140b347a6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6599;

    // 0x140b347dc: or rax, rcx
    rax = v7603;

    // 0x140b347e9: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4832;

    // 0x140b347f0: imul rdx, rcx
    rdx = t131;

    // 0x140b347fe: imul rsi, rcx
    rsi = t132;

    // 0x140b34802: sub rcx, rax
    rcx = v7619;

    // 0x140b34805: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7107;

    // 0x140b34809: imul rdi, rcx
    rdi = v7631;

    // 0x140b3480d: add rax, rdi
    rax = v7641;

    // 0x140b34810: sub r10, rax
    r10 = t133;

    // 0x140b3481d: add r10, r8
    r10 = t134;

    // 0x140b34820: mov r15, qword ptr [rbp - 0x50]
    r15 = v4450;

    // 0x140b34828: add rdi, r10
    rdi = v7641;

    // 0x140b3482b: sub rcx, rdi
    rcx = t135;

    // 0x140b3482e: sub rdx, rax
    rdx = t136;

    // 0x140b34831: sub rsi, rax
    rsi = t137;

    // 0x140b34834: add rax, r10
    rax = v7645;

    // 0x140b34837: sub rdx, r10
    rdx = v7693;

    // 0x140b3483a: sub rsi, r10
    rsi = v7701;

    // 0x140b3483d: mov r8, qword ptr [rbp - 0x30]
    r8 = v4412;

    // 0x140b34845: add rax, rcx
    rax = v7709;

    // 0x140b34848: sub rdx, rcx
    rdx = v7717;

    // 0x140b3484b: sub rsi, rcx
    rsi = v7725;

    // 0x140b3484e: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4419;

    // 0x140b34859: add rax, rdx
    rax = v7739;

    // 0x140b3485c: sub rsi, rdx
    rsi = v7755;

    // 0x140b3485f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4328;

    // 0x140b3486a: add rsi, rax
    rsi = v7769;

    // 0x140b34882: mov r11, qword ptr [rbp - 0x120]
    r11 = v4845;

    // 0x140b34889: sub rax, r11
    rax = v7812;

    // 0x140b34899: mov r10, qword ptr [rbp - 0x10]
    r10 = v6267;

    // 0x140b348af: sub rcx, rdx
    rcx = v7847;

    // 0x140b348b2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6237;

    // 0x140b348ba: add rcx, rdx
    rcx = v7841;

    // 0x140b348bd: mov rax, rcx
    rax = v7865;

    // 0x140b348c3: mov rdx, rax
    rdx = v7875;

    // 0x140b348c6: sub rdx, r11
    rdx = v7883;

    // 0x140b348c9: add rdx, qword ptr [rbp - 0x38]
    rdx = v5913;

    // 0x140b348d7: imul rsi, qword ptr [rbp - 0xb8]
    rsi = t138;

    // 0x140b348df: sub rsi, rcx
    rsi = v7903;

    // 0x140b348e2: add rcx, r11
    rcx = v7819;

    // 0x140b348f3: add rsi, rdi
    rsi = v7907;

    // 0x140b348fa: add rcx, rdx
    rcx = v7937;

    // 0x140b348fd: sub rax, rdx
    rax = v7875;

    // 0x140b34900: sub rsi, rdx
    rsi = v7929;

    // 0x140b34903: mov rdx, rax
    rdx = v7949;

    // 0x140b3490a: mov r11, r8
    r11 = v7733;

    // 0x140b3490d: add rcx, rdx
    rcx = v7967;

    // 0x140b34910: sub rsi, rdx
    rsi = v7957;

    // 0x140b34913: sub rax, rdx
    rax = v7949;

    // 0x140b34916: mov r8, r9
    r8 = v7763;

    // 0x140b3491d: add rcx, rsi
    rcx = v7999;

    // 0x140b34920: sub rax, rsi
    rax = v7989;

    // 0x140b34927: add rax, rcx
    rax = v8003;

    // 0x140b34931: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4847;

    // 0x140b34938: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4931;

    // 0x140b3493f: sub rcx, rdx
    rcx = v8042;

    // 0x140b34942: mov rax, qword ptr [rbp - 0x80]
    rax = v4365;

    // 0x140b34946: or rax, r15
    rax = v8054;

    // 0x140b34949: mov r13, r15
    r13 = v7671;

    // 0x140b3494c: or rax, rbx
    rax = v8056;

    // 0x140b3494f: or rax, qword ptr [rbp - 0x98]
    rax = v8065;

    // 0x140b34956: or rax, r11
    rax = v8072;

    // 0x140b34959: imul rax, rcx
    rax = v8046;

    // 0x140b3495d: add rax, rdx
    rax = v8086;

    // 0x140b34967: mov rax, r9
    rax = v7763;

    // 0x140b3496a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4860;

    // 0x140b34983: add rcx, rsi
    rcx = v8111;

    // 0x140b349a2: add rsi, rdx
    rsi = v8133;

    // 0x140b349a9: add rsi, rcx
    rsi = v8123;

    // 0x140b349b3: mov rax, qword ptr [rbp - 0x60]
    rax = v4778;

    // 0x140b349b7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6083;

    // 0x140b349cf: mov rdx, rbx
    rdx = v7859;

    // 0x140b349d6: add rcx, r9
    rcx = v8176;

    // 0x140b349fc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6170;

    // 0x140b34a0e: add rax, rbx
    rax = v8265;

    // 0x140b34a19: sub rbx, rax
    rbx = v8261;

    // 0x140b34a26: add r14, rbx
    r14 = v8298;

    // 0x140b34a2d: sub rbx, r14
    rbx = v8290;

    // 0x140b34a3a: add r15, rbx
    r15 = v8320;

    // 0x140b34a41: mov rdi, r13
    rdi = v8063;

    // 0x140b34a44: sub rbx, r15
    rbx = v8312;

    // 0x140b34a51: add r13, rbx
    r13 = v8344;

    // 0x140b34a58: sub rbx, r13
    rbx = v8336;

    // 0x140b34a65: add r11, rbx
    r11 = v8366;

    // 0x140b34a6c: mov rax, r8
    rax = v7997;

    // 0x140b34a6f: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4875;

    // 0x140b34a88: add rdx, rcx
    rdx = v8382;

    // 0x140b34aa7: add r10, r8
    r10 = v8404;

    // 0x140b34aae: add r10, rdx
    r10 = v8394;

    // 0x140b34ab1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x140b34ac0: mov rax, qword ptr [rbp - 0x178]
    rax = v4558;

    // 0x140b34ad9: imul rax, qword ptr [rbp - 0xf0]
    rax = v8460;

    // 0x140b34aee: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3651;

    // 0x140b34af5: imul rdx, r10
    rdx = v8476;

    // 0x140b34b01: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4759;

    // 0x140b34b08: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4888;

    // 0x140b34b13: mov rax, qword ptr [rbp - 0xf8]
    rax = v4738;

    // 0x140b34b1d: add rdx, rcx
    rdx = v8497;

    // 0x140b34b20: add rdx, qword ptr [rbp - 0x58]
    rdx = v5722;

    // 0x140b34b3e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4901;

    // 0x140b34b45: imul rax, rdx
    rax = t139;

    // 0x140b34b49: sub rdx, r10
    rdx = t140;

    // 0x140b34b4c: mov r8, rdx
    r8 = v8554;

    // 0x140b34b53: add r10, r8
    r10 = v8476;

    // 0x140b34b56: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5080;

    // 0x140b34b5d: sub rsi, r10
    rsi = t141;

    // 0x140b34b65: sub rax, r10
    rax = t142;

    // 0x140b34b68: sub rax, rsi
    rax = v8590;

    // 0x140b34b70: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4817;

    // 0x140b34b77: sub rcx, r10
    rcx = t143;

    // 0x140b34b7a: sub rcx, rsi
    rcx = v8612;

    // 0x140b34b7d: sub rcx, rax
    rcx = v8620;

    // 0x140b34b84: mov rdi, rcx
    rdi = v8636;

    // 0x140b34b87: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4432;

    // 0x140b34b8e: or rcx, qword ptr [rbp - 0x30]
    rcx = v4412;

    // 0x140b34b92: add r10, rsi
    r10 = v8568;

    // 0x140b34b95: add rsi, r8
    rsi = v8564;

    // 0x140b34b98: sub rdx, rsi
    rdx = v8554;

    // 0x140b34b9b: add r10, rax
    r10 = v8651;

    // 0x140b34b9e: sub rdx, rax
    rdx = v8667;

    // 0x140b34ba1: add r10, rdi
    r10 = v8675;

    // 0x140b34ba4: sub rdx, rdi
    rdx = v8683;

    // 0x140b34bab: add rdx, r10
    rdx = v8691;

    // 0x140b34bb6: mov rax, qword ptr [rbp - 0x78]
    rax = v6477;

    // 0x140b34bba: sub rax, qword ptr [rbp - 0x28]
    rax = t144;

    // 0x140b34bbe: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8242;

    // 0x140b34bc2: sub rax, rdx
    rax = v8732;

    // 0x140b34bc5: mov rcx, rax
    rcx = v8742;

    // 0x140b34bd2: add rax, rcx
    rax = t145;

    // 0x140b34bd5: add r9, qword ptr [rbp - 0x48]
    r9 = v8178;

    // 0x140b34bd9: add r9, rdx
    r9 = v8762;

    // 0x140b34be9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4328;

    // 0x140b34bf4: add rdx, rax
    rdx = v8780;

    // 0x140b34c2b: sub rbx, r11
    rbx = v8358;

    // 0x140b34c38: add rcx, rbx
    rcx = v8856;

    // 0x140b34c3f: add rax, qword ptr [rbp - 0x88]
    rax = v4830;

    // 0x140b34c46: add rax, qword ptr [rbp - 0x18]
    rax = v8870;

    // 0x140b34c4a: add rax, r14
    rax = v8878;

    // 0x140b34c4d: add rax, r15
    rax = v8886;

    // 0x140b34c50: add rax, r13
    rax = v8894;

    // 0x140b34c53: add rax, r11
    rax = v8902;

    // 0x140b34c56: add rax, rcx
    rax = v8910;

    // 0x140b34c71: pop rbp
    rbp = v2057;

    // 0x140467981: mov rsp, r12
    rsp = v8434;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7081;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7280;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7306;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7398;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7791;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8023;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8090;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8155;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8426;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8447;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8478;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8711;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8970;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8970;

    // 0x140016112: imul r9, r8
    r9 = t146;

    // 0x140016116: mov r10, r9
    r10 = v9086;

    // 0x140016119: shr r10, 0x20
    r10 = t147;

    // 0x14001611d: mov rcx, r9
    rcx = v9086;

    // 0x140016120: shr rcx, 0x3c
    rcx = t148;

    // 0x140016124: shr r10, cl
    r10 = t149;

    // 0x140016127: xor r10, r9
    r10 = t150;

    // 0x14001612a: imul r10, r8
    r10 = t151;

    // 0x14001612e: xor r10, rax
    r10 = t152;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t153;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t154;

    // 0x140016155: xor rcx, rax
    rcx = t155;

    // 0x140016158: xor rcx, rdx
    rcx = t156;

    // 0x140016165: imul rax, r10
    rax = t157;

    // 0x140016170: sub rdx, rax
    rdx = t158;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x1403b6682: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142999a5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142999a70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b33836: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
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
    *(bytes<0>*)<sym> = 0xa1e3cc4ad55ca355;

    // 0x140b33893: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b338a3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa1e3cc4ad55ca356;

    // 0x140b338b8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdad634e49f3d8396;

    // 0x140b338be: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x140b338ce: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdad634e49f3d8395;

    // 0x140b338d4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2939;

    // 0x140b338de: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2954;

    // 0x140b338ef: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x140b338ff: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55a8a3ac39654226;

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
    *(uint8_t*)0x7fff001fed57 = t243;
    *(uint8_t*)0x7fff001fed56 = t244;
    *(uint8_t*)0x7fff001fed55 = t245;
    *(uint8_t*)0x7fff001fed54 = t246;
    *(uint8_t*)0x7fff001fed53 = t247;
    *(uint8_t*)0x7fff001fed52 = t248;
    *(uint8_t*)0x7fff001fed51 = t249;
    *(uint64_t*)0x7fff001fed50 = v3651;

    // 0x140b33bbc: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t250;
    *(uint8_t*)0x7fff001fed0e = t251;
    *(uint8_t*)0x7fff001fed0d = t252;
    *(uint8_t*)0x7fff001fed0c = t253;
    *(uint8_t*)0x7fff001fed0b = t254;
    *(uint8_t*)0x7fff001fed0a = t255;
    *(uint8_t*)0x7fff001fed09 = t256;
    *(uint64_t*)0x7fff001fed08 = v3738;

    // 0x140b33bd0: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x140b33bd9: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140b33c34: cmp r9, rax
    *(bytes<0>*)<sym> = t257;

    // 0x140b33cb9: cmp r9, rcx
    *(bytes<0>*)<sym> = t258;

    // 0x140b33cd2: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t259;
    *(uint8_t*)0x7fff001fed66 = t260;
    *(uint8_t*)0x7fff001fed65 = t261;
    *(uint8_t*)0x7fff001fed64 = t262;
    *(uint8_t*)0x7fff001fed63 = t263;
    *(uint8_t*)0x7fff001fed62 = t264;
    *(uint8_t*)0x7fff001fed61 = t265;
    *(uint64_t*)0x7fff001fed60 = v4053;

    // 0x140b33cf8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t266;
    *(uint8_t*)0x7fff001fed1e = t267;
    *(uint8_t*)0x7fff001fed1d = t268;
    *(uint8_t*)0x7fff001fed1c = t269;
    *(uint8_t*)0x7fff001fed1b = t270;
    *(uint8_t*)0x7fff001fed1a = t271;
    *(uint8_t*)0x7fff001fed19 = t272;
    *(uint64_t*)0x7fff001fed18 = v4120;

    // 0x140b33d0c: cmp r14, rcx
    *(bytes<0>*)<sym> = t273;

    // 0x140b33d4c: cmp r15, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x140b33d55: mov r8d, r9d
    *(bytes<0>*)<sym> = t275;

    // 0x140b33d5e: movzx r8d, r8b
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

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

    // 0x140b33dad: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4419;

    // 0x140b33db7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4432;

    // 0x140b33dc5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4450;

    // 0x140b33dd2: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4412;

    // 0x140b33dd9: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4490;

    // 0x140b33e03: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4526;

    // 0x140b33e19: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t278;
    *(uint8_t*)0x7fff001fecbe = t279;
    *(uint8_t*)0x7fff001fecbd = t280;
    *(uint8_t*)0x7fff001fecbc = t281;
    *(uint8_t*)0x7fff001fecbb = t282;
    *(uint8_t*)0x7fff001fecba = t283;
    *(uint8_t*)0x7fff001fecb9 = t284;
    *(uint64_t*)0x7fff001fecb8 = v4558;

    // 0x140b33e3e: movzx ecx, cl
    *(bytes<0>*)<sym> = t285;
    *(bytes<0>*)<sym> = t286;

    // 0x140b33ea1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4738;

    // 0x140b33eb5: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4759;

    // 0x140b33ec0: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x9a;
    *(uint8_t*)0x7fff001fedd6 = 0x14;
    *(uint8_t*)0x7fff001fedd5 = 0xd;
    *(uint8_t*)0x7fff001fedd4 = 0x8a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0x18;
    *(uint8_t*)0x7fff001fedd1 = 0xa5;
    *(uint64_t*)0x7fff001fedd0 = v4778;

    // 0x140b33ec9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t287;
    *(uint8_t*)0x7fff001fed7e = t288;
    *(uint8_t*)0x7fff001fed7d = t289;
    *(uint8_t*)0x7fff001fed7c = t290;
    *(uint8_t*)0x7fff001fed7b = t291;
    *(uint8_t*)0x7fff001fed7a = t292;
    *(uint8_t*)0x7fff001fed79 = t293;
    *(uint64_t*)0x7fff001fed78 = v4791;

    // 0x140b33ed5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t294;
    *(uint8_t*)0x7fff001fed5e = t295;
    *(uint8_t*)0x7fff001fed5d = t296;
    *(uint8_t*)0x7fff001fed5c = t297;
    *(uint8_t*)0x7fff001fed5b = t298;
    *(uint8_t*)0x7fff001fed5a = t299;
    *(uint8_t*)0x7fff001fed59 = t300;
    *(uint64_t*)0x7fff001fed58 = v4804;

    // 0x140b33ee4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t301;
    *(uint8_t*)0x7fff001feda6 = t302;
    *(uint8_t*)0x7fff001feda5 = t303;
    *(uint8_t*)0x7fff001feda4 = t304;
    *(uint8_t*)0x7fff001feda3 = t305;
    *(uint8_t*)0x7fff001feda2 = t306;
    *(uint8_t*)0x7fff001feda1 = t307;
    *(uint64_t*)0x7fff001feda0 = v4817;

    // 0x140b33efb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t308;
    *(uint8_t*)0x7fff001fecfe = t309;
    *(uint8_t*)0x7fff001fecfd = t310;
    *(uint8_t*)0x7fff001fecfc = t311;
    *(uint8_t*)0x7fff001fecfb = t312;
    *(uint8_t*)0x7fff001fecfa = t313;
    *(uint8_t*)0x7fff001fecf9 = t314;
    *(uint64_t*)0x7fff001fecf8 = v4832;

    // 0x140b33f12: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t315;
    *(uint8_t*)0x7fff001fecee = t316;
    *(uint8_t*)0x7fff001feced = t317;
    *(uint8_t*)0x7fff001fecec = t318;
    *(uint8_t*)0x7fff001feceb = t319;
    *(uint8_t*)0x7fff001fecea = t320;
    *(uint8_t*)0x7fff001fece9 = t321;
    *(uint64_t*)0x7fff001fece8 = v4847;

    // 0x140b33f21: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4860;

    // 0x140b33f38: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4875;

    // 0x140b33f47: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4888;

    // 0x140b33f56: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t322;
    *(uint8_t*)0x7fff001fecce = t323;
    *(uint8_t*)0x7fff001feccd = t324;
    *(uint8_t*)0x7fff001feccc = t325;
    *(uint8_t*)0x7fff001feccb = t326;
    *(uint8_t*)0x7fff001fecca = t327;
    *(uint8_t*)0x7fff001fecc9 = t328;
    *(uint64_t*)0x7fff001fecc8 = v4901;

    // 0x140b33f65: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4914;

    // 0x140b33f7b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4931;

    // 0x140b33fba: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v4830;

    // 0x140b33fd2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5018;

    // 0x140b3400b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5080;

    // 0x140b3403c: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4619;

    // 0x140b3407e: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed30 = v5187;

    // 0x140b340b6: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed37 = t329;
    *(uint8_t*)0x7fff001fed36 = t330;
    *(uint8_t*)0x7fff001fed35 = t331;
    *(uint8_t*)0x7fff001fed34 = t332;
    *(uint8_t*)0x7fff001fed33 = t333;
    *(uint8_t*)0x7fff001fed32 = t334;
    *(uint8_t*)0x7fff001fed31 = t335;
    *(uint64_t*)0x7fff001fed30 = v4873;

    // 0x140b34197: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4845;

    // 0x140b341c8: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5558;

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
    *(uint64_t*)0x7fff001fedd8 = v5722;

    // 0x140b34275: cmp qword ptr [rbp - 0x38], r10
    *(bytes<0>*)<sym> = v5558;

    // 0x140b3427c: cmp rbx, r10
    *(bytes<0>*)<sym> = v5600;

    // 0x140b3428b: mov dword ptr [rax + r11], r8d
    *(uint8_t*)0x7fff001fed33 = 0xe0;
    *(uint8_t*)0x7fff001fed32 = 0xdd;
    *(uint8_t*)0x7fff001fed31 = 0xf3;
    *(uint32_t*)0x7fff001fed30 = 0xe0ddf315;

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
    *(uint64_t*)0x7fff001fedf8 = v5913;

    // 0x140b3430a: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v5981;

    // 0x140b34377: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6083;

    // 0x140b3438a: cmp qword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = v4526;

    // 0x140b343be: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6170;

    // 0x140b343d0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xa9;
    *(uint8_t*)0x7fff001fed8d = 0xc8;
    *(uint8_t*)0x7fff001fed8c = 0x7a;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xfb;
    *(uint64_t*)0x7fff001fed88 = v6199;

    // 0x140b34404: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6267;

    // 0x140b344c2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t336;
    *(uint8_t*)0x7fff001fedbe = t337;
    *(uint8_t*)0x7fff001fedbd = t338;
    *(uint8_t*)0x7fff001fedbc = t339;
    *(uint8_t*)0x7fff001fedbb = t340;
    *(uint8_t*)0x7fff001fedba = t341;
    *(uint8_t*)0x7fff001fedb9 = t342;
    *(uint64_t*)0x7fff001fedb8 = v6477;

    // 0x140b34525: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x98;
    *(uint8_t*)0x7fff001fee16 = 0xe4;
    *(uint8_t*)0x7fff001fee15 = 0xe7;
    *(uint8_t*)0x7fff001fee14 = 0xa3;
    *(uint8_t*)0x7fff001fee13 = 0x2e;
    *(uint8_t*)0x7fff001fee12 = 0xb6;
    *(uint8_t*)0x7fff001fee11 = 0x18;
    *(uint64_t*)0x7fff001fee10 = v6599;

    // 0x140b34563: and ecx, 0xf1056e
    *(bytes<0>*)<sym> = t343;

    // 0x140b34573: cmp rax, rdx
    *(bytes<0>*)<sym> = t344;

    // 0x140b3457a: or r9d, ecx
    *(bytes<0>*)<sym> = t345;

    // 0x140b3457d: cmp rdi, 0x7daaa221
    *(bytes<0>*)<sym> = t346;

    // 0x140b34584: adc esi, 0
    *(bytes<0>*)<sym> = t347;

    // 0x140b34587: sub esi, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x140b3458a: add esi, 0x17882b7
    *(bytes<0>*)<sym> = t349;

    // 0x140b345d0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6237;

    // 0x140b3467b: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7107;

    // 0x140b34774: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140b34785: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140b3478e: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140b3479d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140b347aa: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = 0x98;
    *(uint8_t*)0x7fff001fee46 = 0xe4;
    *(uint8_t*)0x7fff001fee45 = 0xe7;
    *(uint8_t*)0x7fff001fee44 = 0xa3;
    *(uint8_t*)0x7fff001fee43 = 0x2e;
    *(uint8_t*)0x7fff001fee42 = 0xb6;
    *(uint8_t*)0x7fff001fee41 = 0x18;
    *(uint64_t*)0x7fff001fee40 = v7519;

    // 0x140b347ad: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v7081;

    // 0x140b347b1: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v7280;

    // 0x140b347b5: mov qword ptr [r14 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t364;
    *(uint8_t*)0x7fff001fee96 = t365;
    *(uint8_t*)0x7fff001fee95 = t366;
    *(uint8_t*)0x7fff001fee94 = t367;
    *(uint8_t*)0x7fff001fee93 = t368;
    *(uint8_t*)0x7fff001fee92 = t369;
    *(uint8_t*)0x7fff001fee91 = t370;
    *(uint64_t*)0x7fff001fee90 = v7306;

    // 0x140b347bd: mov qword ptr [r14 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t371;
    *(uint8_t*)0x7fff001feece = t372;
    *(uint8_t*)0x7fff001feecd = t373;
    *(uint8_t*)0x7fff001feecc = t374;
    *(uint8_t*)0x7fff001feecb = t375;
    *(uint8_t*)0x7fff001feeca = t376;
    *(uint8_t*)0x7fff001feec9 = t377;
    *(uint64_t*)0x7fff001feec8 = v7398;

    // 0x140b3486d: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v7791;

    // 0x140b3492a: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8023;

    // 0x140b34960: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
    *(uint64_t*)0x7fff001fef40 = v8090;

    // 0x140b349ac: mov qword ptr [r14 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8155;

    // 0x140b349be: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0x38;
    *(uint8_t*)0x7fff001feded = 0x5d;
    *(uint8_t*)0x7fff001fedec = 0xe8;
    *(uint8_t*)0x7fff001fedeb = 0x51;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v8178;

    // 0x140b349d9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x11;
    *(uint8_t*)0x7fff001fee0e = 0x24;
    *(uint8_t*)0x7fff001fee0d = 0x50;
    *(uint8_t*)0x7fff001fee0c = 0x5d;
    *(uint8_t*)0x7fff001fee0b = 0x8a;
    *(uint8_t*)0x7fff001fee0a = 0x21;
    *(uint8_t*)0x7fff001fee09 = 0x63;
    *(uint64_t*)0x7fff001fee08 = v8213;

    // 0x140b349ee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8242;

    // 0x140b34a15: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8275;

    // 0x140b34ab8: mov qword ptr [r12 + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8426;

    // 0x140b34ac7: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v8447;

    // 0x140b34af9: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
    *(uint64_t*)0x7fff001fef98 = v8478;

    // 0x140b34b24: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8516;

    // 0x140b34b2c: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8503;

    // 0x140b34bae: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v8711;

    // 0x140b34bf7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x47;
    *(uint8_t*)0x7fff001fefde = 0xae;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0x93;
    *(uint8_t*)0x7fff001fefdb = 0xf4;
    *(uint8_t*)0x7fff001fefda = 0xcf;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v8794;

    // 0x140b34c14: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x17;
    *(uint8_t*)0x7fff001fefe6 = 0x2c;
    *(uint8_t*)0x7fff001fefe5 = 0x4d;
    *(uint8_t*)0x7fff001fefe4 = 0x3e;
    *(uint8_t*)0x7fff001fefe3 = 0x68;
    *(uint8_t*)0x7fff001fefe2 = 0x35;
    *(uint8_t*)0x7fff001fefe1 = 0x66;
    *(uint64_t*)0x7fff001fefe0 = v8823;

    // 0x140467984: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x140467989;

    // 0x140467991: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x140467995;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t413;
    *(uint8_t*)0x7fff001feff6 = t414;
    *(uint8_t*)0x7fff001feff5 = t415;
    *(uint8_t*)0x7fff001feff4 = t416;
    *(uint8_t*)0x7fff001feff3 = t417;
    *(uint8_t*)0x7fff001feff2 = t418;
    *(uint8_t*)0x7fff001feff1 = t419;
    *(uint64_t*)0x7fff001feff0 = v8990;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t420;
    *(uint8_t*)0x7fff001fefee = t421;
    *(uint8_t*)0x7fff001fefed = t422;
    *(uint8_t*)0x7fff001fefec = t423;
    *(uint8_t*)0x7fff001fefeb = t424;
    *(uint8_t*)0x7fff001fefea = t425;
    *(uint8_t*)0x7fff001fefe9 = t426;
    *(uint64_t*)0x7fff001fefe8 = v9020;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x58f0fd69d087a034: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t427;
    *(uint8_t*)0x6949e1f478efd5ac = t427;

    // 0x58f0fd69d087a036: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t428;
    *(uint8_t*)0x6949e1f478efd5ac = t428;

    // 0x58f0fd69d087a038: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t429;
    *(uint8_t*)0x6949e1f478efd5ac = t429;

    // 0x58f0fd69d087a03a: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t430;
    *(uint8_t*)0x6949e1f478efd5ac = t430;

    // 0x58f0fd69d087a03c: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t431;
    *(uint8_t*)0x6949e1f478efd5ac = t431;

    // 0x58f0fd69d087a03e: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t432;
    *(uint8_t*)0x6949e1f478efd5ac = t432;

    // 0x58f0fd69d087a040: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t433;
    *(uint8_t*)0x6949e1f478efd5ac = t433;

    // 0x58f0fd69d087a042: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t434;
    *(uint8_t*)0x6949e1f478efd5ac = t434;

    // 0x58f0fd69d087a044: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t435;
    *(uint8_t*)0x6949e1f478efd5ac = t435;

    // 0x58f0fd69d087a046: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t436;
    *(uint8_t*)0x6949e1f478efd5ac = t436;

    // 0x58f0fd69d087a048: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t437;
    *(uint8_t*)0x6949e1f478efd5ac = t437;

    // 0x58f0fd69d087a04a: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t438;
    *(uint8_t*)0x6949e1f478efd5ac = t438;

    // 0x58f0fd69d087a04c: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t439;
    *(uint8_t*)0x6949e1f478efd5ac = t439;

    // 0x58f0fd69d087a04e: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t440;
    *(uint8_t*)0x6949e1f478efd5ac = t440;

    // 0x58f0fd69d087a050: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t441;
    *(uint8_t*)0x6949e1f478efd5ac = t441;

    // 0x58f0fd69d087a052: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t442;
    *(uint8_t*)0x6949e1f478efd5ac = t442;

    // 0x58f0fd69d087a054: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t443;
    *(uint8_t*)0x6949e1f478efd5ac = t443;

    // 0x58f0fd69d087a056: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t444;
    *(uint8_t*)0x6949e1f478efd5ac = t444;

    // 0x58f0fd69d087a058: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t445;
    *(uint8_t*)0x6949e1f478efd5ac = t445;

    // 0x58f0fd69d087a05a: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t446;
    *(uint8_t*)0x6949e1f478efd5ac = t446;

    // 0x58f0fd69d087a05c: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t447;
    *(uint8_t*)0x6949e1f478efd5ac = t447;

    // 0x58f0fd69d087a05e: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t448;
    *(uint8_t*)0x6949e1f478efd5ac = t448;

    // 0x58f0fd69d087a060: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t449;
    *(uint8_t*)0x6949e1f478efd5ac = t449;

    // 0x58f0fd69d087a062: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t450;
    *(uint8_t*)0x6949e1f478efd5ac = t450;

    // 0x58f0fd69d087a064: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t451;
    *(uint8_t*)0x6949e1f478efd5ac = t451;

    // 0x58f0fd69d087a066: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t452;
    *(uint8_t*)0x6949e1f478efd5ac = t452;

    // 0x58f0fd69d087a068: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t453;
    *(uint8_t*)0x6949e1f478efd5ac = t453;

    // 0x58f0fd69d087a06a: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t454;
    *(uint8_t*)0x6949e1f478efd5ac = t454;

    // 0x58f0fd69d087a06c: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t455;
    *(uint8_t*)0x6949e1f478efd5ac = t455;

    // 0x58f0fd69d087a06e: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t456;
    *(uint8_t*)0x6949e1f478efd5ac = t456;

    // 0x58f0fd69d087a070: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t457;
    *(uint8_t*)0x6949e1f478efd5ac = t457;

    // 0x58f0fd69d087a072: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t458;
    *(uint8_t*)0x6949e1f478efd5ac = t458;

    // 0x58f0fd69d087a074: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t459;
    *(uint8_t*)0x6949e1f478efd5ac = t459;

    // 0x58f0fd69d087a076: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t460;
    *(uint8_t*)0x6949e1f478efd5ac = t460;

    // 0x58f0fd69d087a078: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t461;
    *(uint8_t*)0x6949e1f478efd5ac = t461;

    // 0x58f0fd69d087a07a: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t462;
    *(uint8_t*)0x6949e1f478efd5ac = t462;

    // 0x58f0fd69d087a07c: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t463;
    *(uint8_t*)0x6949e1f478efd5ac = t463;

    // 0x58f0fd69d087a07e: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t464;
    *(uint8_t*)0x6949e1f478efd5ac = t464;

    // 0x58f0fd69d087a080: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t465;
    *(uint8_t*)0x6949e1f478efd5ac = t465;

    // 0x58f0fd69d087a082: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t466;
    *(uint8_t*)0x6949e1f478efd5ac = t466;

    // 0x58f0fd69d087a084: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t467;
    *(uint8_t*)0x6949e1f478efd5ac = t467;

    // 0x58f0fd69d087a086: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t468;
    *(uint8_t*)0x6949e1f478efd5ac = t468;

    // 0x58f0fd69d087a088: add byte ptr [rax], al
    *(uint8_t*)0x6949e1f478efd5ac = t469;
    *(uint8_t*)0x6949e1f478efd5ac = t469;
```
