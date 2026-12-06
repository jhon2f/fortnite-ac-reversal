# Devirtualized pseudocode — chain driver_14040a216

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040a216` |
| seed | `0x63a34a56d6f555b9` |
| insns_emulated | `3736` |
| expected_insns | `1077` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7c616d755e01842c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1043 |
| raw mem_writes | 6476 |
| stmts after lifting | 2483 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 728 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb4d1a94ec4ddbce7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x7c616d755e01842e
```

## CSE common sub-expressions

```
    t1 = (v3384 - v3377)
    t2 = (v3405 + v3397)
    t3 = (v5544 ^ v5540)
    t4 = (v5546 * v5540)
    t5 = (v5557 >> 0x3c)
    t6 = (v5566 >> 0x20)
    t7 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
    t8 = (v5575 ^ v5553)
    t9 = (v5591 ^ v5589)
   t10 = (v5593 * v5589)
   t11 = (v5604 >> 0x3c)
   t12 = (v5613 >> 0x20)
   t13 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t14 = (v5582 * v5540)
   t15 = (v5622 ^ v5600)
   t16 = (v5633 * v5589)
   t17 = (v5640 ^ v5629)
   t18 = (v5653 ^ v5651)
   t19 = (v5655 * v5651)
   t20 = (v5666 >> 0x3c)
   t21 = (v5675 >> 0x20)
   t22 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t23 = (v5691 ^ v5644)
   t24 = (v5684 ^ v5662)
   t25 = (v5700 * v5651)
   t26 = (v5707 ^ v5629)
   t27 = (v5718 ^ v5711)
   t28 = (v5720 | v5693)
   t29 = (v5736 ^ v5734)
   t30 = (v5738 * v5734)
   t31 = (v5749 >> 0x3c)
   t32 = (v5758 >> 0x20)
   t33 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
   t34 = (v5767 ^ v5745)
   t35 = (v5774 * v5734)
   t36 = (v5781 ^ v5629)
   t37 = (v5792 ^ v5785)
   t38 = (v5794 | v5727)
   t39 = concat(0x0, ((v5832 == 1) ? 0x1 : 0x0))
   t40 = (v5849 ^ v5847)
   t41 = (v5851 * v5847)
   t42 = (v5862 >> 0x3c)
   t43 = (v5871 >> 0x20)
   t44 = (v5873 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
   t45 = (v5880 ^ v5858)
   t46 = (v5887 * v5847)
   t47 = (v5894 ^ v5629)
   t48 = (v5898 - v5357)
   t49 = (v5937 + v5929)
   t50 = (v6029 * v6025)
   t51 = (v6081 - v6077)
   t52 = (v6099 * v6027)
   t53 = (v6105 * v6027)
   t54 = (v6111 * v6027)
   t55 = (v6101 + v6077)
   t56 = (v6031 - v6136)
   t57 = (v6107 - v6136)
   t58 = (v6118 - v6136)
   t59 = zext<?>(v6259)
   t60 = zext<?>(v6262)
   t61 = zext<?>(v6272)
   t62 = zext<?>(v6275)
   t63 = zext<?>(v6283)
   t64 = zext<?>(v6292)
   t65 = zext<?>(v6301)
   t66 = zext<?>(v6309)
   t67 = zext<?>(v6318)
   t68 = zext<?>(v6321)
   t69 = zext<?>(v6330)
   t70 = (v6338 >> 0x1c)
   t71 = zext<?>(v6347)
   t72 = zext<?>(v6350)
   t73 = (v6358 >> 0x1b)
   t74 = zext<?>(v6367)
   t75 = concat(0x0, (((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6400)
   t77 = zext<?>(v6411)
   t78 = zext<?>(v6420)
   t79 = (v6421 << 0x1c)
   t80 = (v6331 | v6431)
   t81 = zext<?>(v6445)
   t82 = (v6453 >> 0x38)
   t83 = (v6462 >> 0x37)
   t84 = concat(extract<63:8>(v6464), (extract<7:0>(v6464) & 0xd))
   t85 = zext<?>(v6501)
   t86 = concat(extract<63:8>(v6446), (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6519)
   t88 = zext<?>(v6527)
   t89 = concat(extract<63:8>(v6528), ((v6541 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, ((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, (((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)) | (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)) | (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6464) & 0xd)))
   t93 = concat(0x8ff9, (0xff * zext<16>(((((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)) | (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6464) & 0xd)))))
   t94 = concat(extract<63:8>(v6569), ((extract<7:0>((0xff * zext<16>(((((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)) | (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6464) & 0xd))))) + extract<7:0>(v6455)) + zext<?>(v6575)))
   t95 = concat(extract<63:8>(v6569), (((extract<7:0>((0xff * zext<16>(((((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)) | (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6464) & 0xd))))) + extract<7:0>(v6455)) + zext<?>(v6575)) + 0x86))
   t96 = zext<?>(v6598)
   t97 = (v6599 << 0x38)
   t98 = (v6610 & v6608)
   t99 = (v6612 | v6601)
  t100 = (v6626 - v6639)
  t101 = (v6639 + v6649)
  t102 = (v6661 * v6619)
  t103 = (v6663 - v6653)
  t104 = (v6685 - v6653)
  t105 = (v6708 + v6700)
  t106 = -(v6746)
  t107 = (v7010 - v7012)
  t108 = (v7022 + v7012)
  t109 = zext<?>(v7049)
  t110 = zext<?>(v7057)
  t111 = zext<?>(v7103)
  t112 = zext<?>(v7108)
  t113 = zext<?>(v7116)
  t114 = (v7131 >> 0x1c)
  t115 = zext<?>(v7142)
  t116 = zext<?>(v7145)
  t117 = zext<?>(v7162)
  t118 = zext<?>(v7165)
  t119 = concat(0x0, (((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v7236)
  t121 = zext<?>(v7252)
  t122 = zext<?>(v7261)
  t123 = (v7253 << 0x1c)
  t124 = (v7133 >> 0x38)
  t125 = concat(0x0, extract<7:0>(v7297))
  t126 = concat(extract<63:8>(v7407), (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7468)
  t128 = zext<?>(v7477)
  t129 = concat(extract<63:8>(v7478), ((v7491 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, ((((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0) & ((v7491 == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, (((((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0) & ((v7491 == 1) ? 0x1 : 0x0)) | (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, ((((((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0) & ((v7491 == 1) ? 0x1 : 0x0)) | (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297)))
  t133 = concat(0x0, (zext<16>(((((((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0) & ((v7491 == 1) ? 0x1 : 0x0)) | (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297))) * 0xff))
  t134 = concat(0x0, v7312)
  t135 = (v7283 & v7537)
  t136 = concat(0x0, (v7312 + extract<7:0>((zext<16>(((((((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0) & ((v7491 == 1) ? 0x1 : 0x0)) | (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297))) * 0xff))))
  t137 = zext<?>(v7555)
  t138 = (v7556 << 0x38)
  t139 = (v7539 | v7558)
  t140 = (v7572 * v7565)
  t141 = (v7565 - v7578)
  t142 = (v7574 - v7578)
  t143 = (v7594 - v7590)
  t144 = (v7578 + v7616)
  t145 = -(v7616)
  t146 = (v7768 - v7770)
  t147 = (v7780 + v7770)
  t148 = (v7814 - v7816)
  t149 = (v7826 + v7816)
  t150 = (v7849 - v7851)
  t151 = (v7861 + v7851)
  t152 = (v7884 * v7886)
  t153 = (v7886 - v7892)
  t154 = (v7902 + v7892)
  t155 = (v7888 - v7906)
  t156 = (v7928 - v7906)
  t157 = -(v7981)
  t158 = (v7995 - v7981)
  t159 = (v7997 - v7991)
  t160 = (v7981 + v8019)
  t161 = -(v8019)
  t162 = (v8539 * v8537)
  t163 = (v8545 >> 0x20)
  t164 = (v8554 >> 0x3c)
  t165 = (v8547 >> (zext<64>(extract<7:0>(v8556)) & 0x3f))
  t166 = (v8563 ^ v8541)
  t167 = (v8572 * v8537)
  t168 = (v8579 ^ v8533)
  t169 = (v8535 << 0x30)
  t170 = (v8590 | v8429)
  t171 = (v8604 * v8583)
  t172 = -(v8606)
  t173 = (v8622 * v8583)
  t174 = (v8628 ^ v8533)
  t175 = (v8630 ^ v8624)
  t176 = (v8644 * v8583)
  t177 = (v8650 - v8646)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v3384)
  t263 = extract<55:48>(v3384)
  t264 = extract<47:40>(v3384)
  t265 = extract<39:32>(v3384)
  t266 = extract<31:24>(v3384)
  t267 = extract<23:16>(v3384)
  t268 = extract<15:8>(v3384)
  t269 = extract<63:56>(v3461)
  t270 = extract<55:48>(v3461)
  t271 = extract<47:40>(v3461)
  t272 = extract<39:32>(v3461)
  t273 = extract<31:24>(v3461)
  t274 = extract<23:16>(v3461)
  t275 = extract<15:8>(v3461)
  t276 = extract<63:56>(v3474)
  t277 = extract<55:48>(v3474)
  t278 = extract<47:40>(v3474)
  t279 = extract<39:32>(v3474)
  t280 = extract<31:24>(v3474)
  t281 = extract<23:16>(v3474)
  t282 = extract<15:8>(v3474)
  t283 = extract<63:56>(v3500)
  t284 = extract<55:48>(v3500)
  t285 = extract<47:40>(v3500)
  t286 = extract<39:32>(v3500)
  t287 = extract<31:24>(v3500)
  t288 = extract<23:16>(v3500)
  t289 = extract<15:8>(v3500)
  t290 = extract<63:56>(v3513)
  t291 = extract<55:48>(v3513)
  t292 = extract<47:40>(v3513)
  t293 = extract<39:32>(v3513)
  t294 = extract<31:24>(v3513)
  t295 = extract<23:16>(v3513)
  t296 = extract<15:8>(v3513)
  t297 = extract<63:56>(v3539)
  t298 = extract<55:48>(v3539)
  t299 = extract<47:40>(v3539)
  t300 = extract<39:32>(v3539)
  t301 = extract<31:24>(v3539)
  t302 = extract<23:16>(v3539)
  t303 = extract<15:8>(v3539)
  t304 = extract<63:56>(v3552)
  t305 = extract<55:48>(v3552)
  t306 = extract<47:40>(v3552)
  t307 = extract<39:32>(v3552)
  t308 = extract<31:24>(v3552)
  t309 = extract<23:16>(v3552)
  t310 = extract<15:8>(v3552)
  t311 = extract<63:56>(v3565)
  t312 = extract<55:48>(v3565)
  t313 = extract<47:40>(v3565)
  t314 = extract<39:32>(v3565)
  t315 = extract<31:24>(v3565)
  t316 = extract<23:16>(v3565)
  t317 = extract<15:8>(v3565)
  t318 = extract<63:56>(v3578)
  t319 = extract<55:48>(v3578)
  t320 = extract<47:40>(v3578)
  t321 = extract<39:32>(v3578)
  t322 = extract<31:24>(v3578)
  t323 = extract<23:16>(v3578)
  t324 = extract<15:8>(v3578)
  t325 = extract<63:56>(v3591)
  t326 = extract<55:48>(v3591)
  t327 = extract<47:40>(v3591)
  t328 = extract<39:32>(v3591)
  t329 = extract<31:24>(v3591)
  t330 = extract<23:16>(v3591)
  t331 = extract<15:8>(v3591)
  t332 = extract<63:56>(v3604)
  t333 = extract<55:48>(v3604)
  t334 = extract<47:40>(v3604)
  t335 = extract<39:32>(v3604)
  t336 = extract<31:24>(v3604)
  t337 = extract<23:16>(v3604)
  t338 = extract<15:8>(v3604)
  t339 = extract<63:56>(v6238)
  t340 = extract<55:48>(v6238)
  t341 = extract<47:40>(v6238)
  t342 = extract<39:32>(v6238)
  t343 = extract<31:24>(v6238)
  t344 = extract<23:16>(v6238)
  t345 = extract<15:8>(v6238)
  t346 = extract<31:0>(v5542)
  t347 = (v6259 & 0xfffffff)
  t348 = (v6272 & 0x24250b1)
  t349 = (v6275 + v6275)
  t350 = (0x24250b1 + extract<31:0>(v5542))
  t351 = (v6292 & 0xfffffff)
  t352 = -(v6283)
  t353 = extract<31:0>((v5542 + v6310))
  t354 = (v6318 + 0x24250b1)
  t355 = (v6321 & 0xfffffff)
  t356 = extract<31:0>(v6340)
  t357 = (v6347 & 0xfffffff)
  t358 = (extract<31:0>(v6360) & 0xa5a499c)
  t359 = (v6330 - v6301)
  t360 = (v6301 - v6262)
  t361 = ((extract<31:0>(v6340) + 0xd2d24ce) + zext<?>(v6394))
  t362 = (v6400 - v6367)
  t363 = (v6411 - extract<31:0>(v6390))
  t364 = (v6420 & 0xfffffff)
  t365 = (v6400 & 0xfffffff)
  t366 = (v6445 - v6501)
  t367 = (v6367 | extract<31:0>(v6390))
  t368 = -(v6519)
  t369 = (v6527 & 0xfffffff)
  t370 = (v6501 - v6350)
  t371 = (((extract<7:0>((0xff * zext<16>(((((((~(v6384) & ~(v6388)) == 1) ? 0x1 : 0x0) & ((v6541 == 1) ? 0x1 : 0x0)) | (((~(v6511) & ~(v6515)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6464) & 0xd))))) + extract<7:0>(v6455)) + zext<?>(v6575)) + 0x86)
  t372 = zext<?>(v6597)
  t373 = extract<63:56>(v6619)
  t374 = extract<55:48>(v6619)
  t375 = extract<47:40>(v6619)
  t376 = extract<39:32>(v6619)
  t377 = extract<31:24>(v6619)
  t378 = extract<23:16>(v6619)
  t379 = extract<15:8>(v6619)
  t380 = extract<31:0>(v7008)
  t381 = extract<63:56>(v7084)
  t382 = extract<55:48>(v7084)
  t383 = extract<47:40>(v7084)
  t384 = extract<39:32>(v7084)
  t385 = extract<31:24>(v7084)
  t386 = extract<23:16>(v7084)
  t387 = extract<15:8>(v7084)
  t388 = (v7103 & 0xfffffff)
  t389 = (v7057 & 0xfffffff)
  t390 = extract<31:0>(v7135)
  t391 = (v7142 & 0xfffffff)
  t392 = -(v7116)
  t393 = (v7162 & 0xfffffff)
  t394 = -(extract<31:0>(v7205))
  t395 = (0xfffffff & v7252)
  t396 = extract<31:24>(v7261)
  t397 = extract<23:16>(v7261)
  t398 = extract<15:8>(v7261)
  t399 = extract<63:56>(v7297)
  t400 = extract<55:48>(v7297)
  t401 = extract<47:40>(v7297)
  t402 = extract<39:32>(v7297)
  t403 = extract<31:24>(v7297)
  t404 = extract<23:16>(v7297)
  t405 = extract<15:8>(v7297)
  t406 = (v7261 - v7236)
  t407 = extract<63:56>(v7407)
  t408 = extract<55:48>(v7407)
  t409 = extract<47:40>(v7407)
  t410 = extract<39:32>(v7407)
  t411 = extract<31:24>(v7407)
  t412 = extract<23:16>(v7407)
  t413 = extract<15:8>(v7407)
  t414 = extract<63:56>(v6792)
  t415 = extract<55:48>(v6792)
  t416 = extract<47:40>(v6792)
  t417 = extract<39:32>(v6792)
  t418 = extract<31:24>(v6792)
  t419 = extract<23:16>(v6792)
  t420 = extract<15:8>(v6792)
  t421 = extract<63:56>(v7442)
  t422 = extract<55:48>(v7442)
  t423 = extract<47:40>(v7442)
  t424 = extract<39:32>(v7442)
  t425 = extract<31:24>(v7442)
  t426 = extract<23:16>(v7442)
  t427 = extract<15:8>(v7442)
  t428 = extract<63:56>(v7037)
  t429 = extract<55:48>(v7037)
  t430 = extract<47:40>(v7037)
  t431 = extract<39:32>(v7037)
  t432 = extract<31:24>(v7037)
  t433 = extract<23:16>(v7037)
  t434 = extract<15:8>(v7037)
  t435 = (v7165 + extract<31:0>(v7205))
  t436 = -(v7468)
  t437 = (v7477 & 0xfffffff)
  t438 = (v7312 + extract<7:0>((zext<16>(((((((~(v7199) & ~(v7203)) == 1) ? 0x1 : 0x0) & ((v7491 == 1) ? 0x1 : 0x0)) | (((~(v7386) & ~(v7390)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7297))) * 0xff)))
  t439 = zext<?>(v7554)
  t440 = extract<63:56>(v7646)
  t441 = extract<55:48>(v7646)
  t442 = extract<47:40>(v7646)
  t443 = extract<39:32>(v7646)
  t444 = extract<31:24>(v7646)
  t445 = extract<23:16>(v7646)
  t446 = extract<15:8>(v7646)
  t447 = extract<63:56>(v7784)
  t448 = extract<55:48>(v7784)
  t449 = extract<47:40>(v7784)
  t450 = extract<39:32>(v7784)
  t451 = extract<31:24>(v7784)
  t452 = extract<23:16>(v7784)
  t453 = extract<15:8>(v7784)
  t454 = extract<63:56>(v7731)
  t455 = extract<55:48>(v7731)
  t456 = extract<47:40>(v7731)
  t457 = extract<39:32>(v7731)
  t458 = extract<31:24>(v7731)
  t459 = extract<23:16>(v7731)
  t460 = extract<15:8>(v7731)
  t461 = extract<63:56>(v7830)
  t462 = extract<55:48>(v7830)
  t463 = extract<47:40>(v7830)
  t464 = extract<39:32>(v7830)
  t465 = extract<31:24>(v7830)
  t466 = extract<23:16>(v7830)
  t467 = extract<15:8>(v7830)
  t468 = extract<63:56>(v7865)
  t469 = extract<55:48>(v7865)
  t470 = extract<47:40>(v7865)
  t471 = extract<39:32>(v7865)
  t472 = extract<31:24>(v7865)
  t473 = extract<23:16>(v7865)
  t474 = extract<15:8>(v7865)
  t475 = extract<63:56>(v7958)
  t476 = extract<55:48>(v7958)
  t477 = extract<47:40>(v7958)
  t478 = extract<39:32>(v7958)
  t479 = extract<31:24>(v7958)
  t480 = extract<23:16>(v7958)
  t481 = extract<15:8>(v7958)
  t482 = extract<63:56>(v8047)
  t483 = extract<55:48>(v8047)
  t484 = extract<47:40>(v8047)
  t485 = extract<39:32>(v8047)
  t486 = extract<31:24>(v8047)
  t487 = extract<23:16>(v8047)
  t488 = extract<15:8>(v8047)
  t489 = extract<63:56>(v8411)
  t490 = extract<55:48>(v8411)
  t491 = extract<47:40>(v8411)
  t492 = extract<39:32>(v8411)
  t493 = extract<31:24>(v8411)
  t494 = extract<23:16>(v8411)
  t495 = extract<15:8>(v8411)
  t496 = extract<63:56>(v8419)
  t497 = extract<55:48>(v8419)
  t498 = extract<47:40>(v8419)
  t499 = extract<39:32>(v8419)
  t500 = extract<31:24>(v8419)
  t501 = extract<23:16>(v8419)
  t502 = extract<15:8>(v8419)
  t503 = extract<63:56>(v8451)
  t504 = extract<55:48>(v8451)
  t505 = extract<47:40>(v8451)
  t506 = extract<39:32>(v8451)
  t507 = extract<31:24>(v8451)
  t508 = extract<23:16>(v8451)
  t509 = extract<15:8>(v8451)
  t510 = extract<63:56>(v8449)
  t511 = extract<55:48>(v8449)
  t512 = extract<47:40>(v8449)
  t513 = extract<39:32>(v8449)
  t514 = extract<31:24>(v8449)
  t515 = extract<23:16>(v8449)
  t516 = extract<15:8>(v8449)
  t517 = extract<7:0>(v8597)
  t518 = (0x2 * extract<7:0>(v8597))
  t519 = (0x3 * extract<7:0>(v8597))
  t520 = (0x4 * extract<7:0>(v8597))
  t521 = (0x5 * extract<7:0>(v8597))
  t522 = (0x6 * extract<7:0>(v8597))
  t523 = (0x7 * extract<7:0>(v8597))
  t524 = (0x8 * extract<7:0>(v8597))
  t525 = (0x9 * extract<7:0>(v8597))
  t526 = (0xa * extract<7:0>(v8597))
  t527 = (0xb * extract<7:0>(v8597))
  t528 = (0xc * extract<7:0>(v8597))
  t529 = (0xd * extract<7:0>(v8597))
  t530 = (0xe * extract<7:0>(v8597))
  t531 = (0xf * extract<7:0>(v8597))
  t532 = (0x10 * extract<7:0>(v8597))
  t533 = (0x11 * extract<7:0>(v8597))
  t534 = (0x12 * extract<7:0>(v8597))
  t535 = (0x13 * extract<7:0>(v8597))
  t536 = (0x14 * extract<7:0>(v8597))
  t537 = (0x15 * extract<7:0>(v8597))
  t538 = (0x16 * extract<7:0>(v8597))
  t539 = (0x17 * extract<7:0>(v8597))
  t540 = (0x18 * extract<7:0>(v8597))
  t541 = (0x19 * extract<7:0>(v8597))
  t542 = (0x1a * extract<7:0>(v8597))
  t543 = (0x1b * extract<7:0>(v8597))
  t544 = (0x1c * extract<7:0>(v8597))
  t545 = (0x1d * extract<7:0>(v8597))
  t546 = (0x1e * extract<7:0>(v8597))
  t547 = (0x1f * extract<7:0>(v8597))
  t548 = (0x20 * extract<7:0>(v8597))
  t549 = (0x21 * extract<7:0>(v8597))
  t550 = (0x22 * extract<7:0>(v8597))
  t551 = (0x23 * extract<7:0>(v8597))
  t552 = (0x24 * extract<7:0>(v8597))
  t553 = (0x25 * extract<7:0>(v8597))
  t554 = (0x26 * extract<7:0>(v8597))
  t555 = (0x27 * extract<7:0>(v8597))
  t556 = (0x28 * extract<7:0>(v8597))
  t557 = (0x29 * extract<7:0>(v8597))
  t558 = (0x2a * extract<7:0>(v8597))
  t559 = (0x2b * extract<7:0>(v8597))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014a5a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142aef71e: mov rbp, rsp
    rbp = v2770;

    // 0x142aef728: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142aef730: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142aef76a: mov rcx, r8
    rcx = v2837;

    // 0x142aef77d: imul rdi, rsi
    rdi = v2868;

    // 0x142aef7d1: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142aef7e3: mov r13, r12
    r13 = v2673;

    // 0x142aef7e6: mov r12, rsi
    r12 = v2978;

    // 0x142aef7e9: xor r12, r15
    r12 = v2980;

    // 0x142aef7f0: mov rcx, r12
    rcx = v2993;

    // 0x142aef7f7: mov rbx, r12
    rbx = v2993;

    // 0x142aef81f: mov r15, rsi
    r15 = v2978;

    // 0x142aef822: xor r15, r14
    r15 = v3043;

    // 0x142aef829: mov rcx, r15
    rcx = v3054;

    // 0x142aef830: mov rax, r15
    rax = v3054;

    // 0x142aef85b: mov r15, rsi
    r15 = v2978;

    // 0x142aef865: xor r15, rbx
    r15 = v3110;

    // 0x142aef86c: mov rcx, r15
    rcx = v3132;

    // 0x142aef873: mov r12, r15
    r12 = v3132;

    // 0x142aef89a: or rcx, r14
    rcx = v3103;

    // 0x142aef8aa: xor rsi, r14
    rsi = v3215;

    // 0x142aef8b1: mov rcx, rsi
    rcx = v3224;

    // 0x142aef8b8: mov r12, rsi
    r12 = v3224;

    // 0x142aef8e3: mov rsi, rcx
    rsi = v3285;

    // 0x142aef8fd: imul r11, rsi
    r11 = v3024;

    // 0x142aef904: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x142aef90e: mov rax, qword ptr [rbp - 0x18]
    rax = v2927;

    // 0x142aef916: add rdx, rcx
    rdx = v3353;

    // 0x142aef926: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x142aef934: sub rsi, rcx
    rsi = t1;

    // 0x142aef941: add r9, rsi
    r9 = t2;

    // 0x142aef955: add rsi, r9
    rsi = v3417;

    // 0x142aef95f: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x142aef96a: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x142aef972: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x142aef982: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x142aef98a: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x142aef998: mov rdi, qword ptr [r13 + 0xc0]
    rdi = v2390;

    // 0x142aef9a6: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x142aef9b4: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x142aef9c2: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x142aef9d0: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x142aef9de: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x142aef9ec: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x142aefa15: mov rax, r8
    rax = v2837;

    // 0x142aefa28: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2822;

    // 0x142aefa2c: imul rcx, rsi
    rcx = v3651;

    // 0x142aefa30: mov rdx, r11
    rdx = v3343;

    // 0x142aefa4a: mov rax, r8
    rax = v2837;

    // 0x142aefa5d: imul rcx, rsi
    rcx = v3715;

    // 0x142aefa78: mov rax, r8
    rax = v2837;

    // 0x142aefa8b: imul rcx, rsi
    rcx = v3775;

    // 0x142aefaa2: mov rax, r8
    rax = v2837;

    // 0x142aefab5: imul rcx, rsi
    rcx = v3824;

    // 0x142aefacc: mov rax, r8
    rax = v2837;

    // 0x142aefadf: imul rcx, rsi
    rcx = v3873;

    // 0x142aefaf6: mov rax, r8
    rax = v2837;

    // 0x142aefb09: mov r9, rsi
    r9 = v3659;

    // 0x142aefb0c: imul rcx, rsi
    rcx = v3922;

    // 0x142aefb23: mov rcx, rdi
    rcx = v3526;

    // 0x142aefb49: imul r12, r9
    r12 = v3998;

    // 0x142aefb4d: mov r14, r8
    r14 = v2837;

    // 0x142aefb69: mov r12, qword ptr [rbp - 0x18]
    r12 = v2927;

    // 0x142aefb71: add rsi, rax
    rsi = v4046;

    // 0x142aefba1: imul rcx, r9
    rcx = v4104;

    // 0x142aefbc2: add rdi, rax
    rdi = v4150;

    // 0x142aefbd0: mov rcx, rdx
    rcx = v3665;

    // 0x142aefbe6: mov rdx, rcx
    rdx = v4185;

    // 0x142aefc03: mov r14, qword ptr [rbp - 0x28]
    r14 = v2951;

    // 0x142aefc1a: imul rcx, r9
    rcx = v4214;

    // 0x142aefc38: imul r8, qword ptr [rbp - 0x30]
    r8 = v4243;

    // 0x142aefc89: mov r14, rcx
    r14 = v4380;

    // 0x142aefca5: mov r8, rcx
    r8 = v4392;

    // 0x142aefca8: mov r10, rcx
    r10 = v4392;

    // 0x142aefcb2: mov rcx, r8
    rcx = v4409;

    // 0x142aefcb9: mov rdx, r8
    rdx = v4409;

    // 0x142aefcc7: mov r9, r12
    r9 = v4054;

    // 0x142aefcca: add r14, rdi
    r14 = v4388;

    // 0x142aefcdb: mov rax, r10
    rax = v4400;

    // 0x142aefcef: mov rcx, rax
    rcx = v4485;

    // 0x142aefcf6: mov r14, rax
    r14 = v4485;

    // 0x142aefd0a: mov rax, r10
    rax = v4400;

    // 0x142aefd1e: mov rcx, rax
    rcx = v4543;

    // 0x142aefd25: mov r8, rax
    r8 = v4543;

    // 0x142aefd46: mov rax, r10
    rax = v4400;

    // 0x142aefd61: mov rcx, rax
    rcx = v4622;

    // 0x142aefd68: mov r12, rax
    r12 = v4622;

    // 0x142aefd96: mov r8, qword ptr [rbp - 0x28]
    r8 = v4304;

    // 0x142aefdac: mov rax, r10
    rax = v4400;

    // 0x142aefdc0: mov rcx, rax
    rcx = v4731;

    // 0x142aefdc7: mov r12, rax
    r12 = v4731;

    // 0x142aefdf4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3675;

    // 0x142aefdf8: mov rax, qword ptr [rax + rcx]
    rax = v3429;

    // 0x142aefe0d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3735;

    // 0x142aefe11: mov rax, qword ptr [rax + rcx]
    rax = v3429;

    // 0x142aefe26: mov rax, qword ptr [rax + rbx]
    rax = v3429;

    // 0x142aefe3b: mov rax, qword ptr [rax + r13]
    rax = v3429;

    // 0x142aefe4d: mov rax, qword ptr [rax + r11]
    rax = v3429;

    // 0x142aefe5f: mov rax, qword ptr [rax + r15]
    rax = v3429;

    // 0x142aefe85: mov r9, r10
    r9 = v4891;

    // 0x142aefe88: xor r9, rax
    r9 = v4895;

    // 0x142aefe8f: mov rcx, r9
    rcx = v4906;

    // 0x142aefe96: mov rsi, r9
    rsi = v4906;

    // 0x142aefeb8: mov r8, r10
    r8 = v4891;

    // 0x142aefebb: xor r8, rdi
    r8 = v4957;

    // 0x142aefec2: mov rcx, r8
    rcx = v4968;

    // 0x142aefec9: mov rax, r8
    rax = v4968;

    // 0x142aefee7: mov r8, r10
    r8 = v4891;

    // 0x142aefeea: xor r8, rdi
    r8 = v5015;

    // 0x142aefef1: mov rcx, r8
    rcx = v5026;

    // 0x142aefef8: mov r9, r8
    r9 = v5026;

    // 0x142aeff26: mov r13, qword ptr [rbp - 0x88]
    r13 = v2794;

    // 0x142aeff30: mov r14, qword ptr [rbp - 0x20]
    r14 = v2822;

    // 0x142aeff45: sub r15, rdx
    r15 = v5115;

    // 0x142aeff4f: imul r15, rdi
    r15 = v5125;

    // 0x142aeff63: mov r9, r10
    r9 = v4891;

    // 0x142aeff6a: mov rdi, r10
    rdi = v4891;

    // 0x142aeff6d: xor rdi, rsi
    rdi = v5146;

    // 0x142aeff74: mov rcx, rdi
    rcx = v5170;

    // 0x142aeff7b: mov r8, rdi
    r8 = v5170;

    // 0x142aeff8c: mov rdi, r14
    rdi = v5095;

    // 0x142aeffa8: mov r10, rsi
    r10 = v5243;

    // 0x142aeffb9: mov r8, r9
    r8 = v5148;

    // 0x142aeffbc: xor r8, rdi
    r8 = v5249;

    // 0x142aeffc3: mov rcx, r8
    rcx = v5260;

    // 0x142aeffca: mov r9, r8
    r9 = v5260;

    // 0x142aeffec: mov rax, qword ptr [rbp - 0xa8]
    rax = v3448;

    // 0x142aefff3: add rax, rdx
    rax = v5336;

    // 0x142aefffa: add rdx, r15
    rdx = v5133;

    // 0x142aefffd: mov rcx, r9
    rcx = v5318;

    // 0x142af001e: mov r8, qword ptr [rbp - 0x90]
    r8 = v2978;

    // 0x142af0025: xor r8, rdi
    r8 = v5389;

    // 0x142af002c: mov rcx, r8
    rcx = v5400;

    // 0x142af0033: mov r9, r8
    r9 = v5400;

    // 0x142af003a: shr r9, cl
    r9 = v5415;

    // 0x142af004a: sub rsi, rax
    rsi = v5431;

    // 0x142af005f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2927;

    // 0x142af0074: mov rcx, r9
    rcx = v5458;

    // 0x142af007a: sub rcx, rax
    rcx = v5506;

    // 0x142af007d: sub rcx, rsi
    rcx = v5514;

    // 0x142af0097: mov r14, qword ptr [rbp - 0x58]
    r14 = v3500;

    // 0x142af009b: mov r10, r14
    r10 = v5542;

    // 0x142af009e: xor r10, r9
    r10 = t3;

    // 0x142af00a1: imul r10, r9
    r10 = t4;

    // 0x142af00a5: mov rcx, r10
    rcx = v5553;

    // 0x142af00a8: shr rcx, 0x3c
    rcx = t5;

    // 0x142af00ac: mov r8, r10
    r8 = v5553;

    // 0x142af00af: shr r8, 0x20
    r8 = t6;

    // 0x142af00b3: shr r8, cl
    r8 = t7;

    // 0x142af00b6: xor r8, r10
    r8 = t8;

    // 0x142af00c3: mov rbx, r14
    rbx = v5542;

    // 0x142af00c6: xor rbx, r11
    rbx = t9;

    // 0x142af00c9: imul rbx, r11
    rbx = t10;

    // 0x142af00cd: mov rcx, rbx
    rcx = v5600;

    // 0x142af00d0: shr rcx, 0x3c
    rcx = t11;

    // 0x142af00d4: mov r10, rbx
    r10 = v5600;

    // 0x142af00d7: shr r10, 0x20
    r10 = t12;

    // 0x142af00db: shr r10, cl
    r10 = t13;

    // 0x142af00de: imul r8, r9
    r8 = t14;

    // 0x142af00e2: xor r10, rbx
    r10 = t15;

    // 0x142af00e5: imul r10, r11
    r10 = t16;

    // 0x142af00e9: xor r10, r8
    r10 = t17;

    // 0x142af00f6: mov r11, r14
    r11 = v5542;

    // 0x142af00f9: xor r11, r9
    r11 = t18;

    // 0x142af00fc: imul r11, r9
    r11 = t19;

    // 0x142af0100: mov rcx, r11
    rcx = v5662;

    // 0x142af0103: shr rcx, 0x3c
    rcx = t20;

    // 0x142af0107: mov rbx, r11
    rbx = v5662;

    // 0x142af010a: shr rbx, 0x20
    rbx = t21;

    // 0x142af010e: shr rbx, cl
    rbx = t22;

    // 0x142af011b: xor rcx, r10
    rcx = t23;

    // 0x142af011e: xor rbx, r11
    rbx = t24;

    // 0x142af0121: imul rbx, r9
    rbx = t25;

    // 0x142af0125: xor rbx, r8
    rbx = t26;

    // 0x142af0132: xor r9, rbx
    r9 = t27;

    // 0x142af0135: or r9, rcx
    r9 = t28;

    // 0x142af0142: mov r11, r14
    r11 = v5542;

    // 0x142af0145: xor r11, r10
    r11 = t29;

    // 0x142af0148: imul r11, r10
    r11 = t30;

    // 0x142af014c: mov rcx, r11
    rcx = v5745;

    // 0x142af014f: shr rcx, 0x3c
    rcx = t31;

    // 0x142af0153: mov rbx, r11
    rbx = v5745;

    // 0x142af0156: shr rbx, 0x20
    rbx = t32;

    // 0x142af015a: shr rbx, cl
    rbx = t33;

    // 0x142af015d: xor rbx, r11
    rbx = t34;

    // 0x142af0160: imul rbx, r10
    rbx = t35;

    // 0x142af0164: xor rbx, r8
    rbx = t36;

    // 0x142af0171: xor rcx, rbx
    rcx = t37;

    // 0x142af0174: mov r10, qword ptr [rbp - 0x30]
    r10 = v3285;

    // 0x142af017f: mov rbx, r10
    rbx = v5803;

    // 0x142af0186: or rcx, r9
    rcx = t38;

    // 0x142af018e: sete cl
    rcx = t39;

    // 0x142af0194: mov r12, rcx
    r12 = v5838;

    // 0x142af01a1: mov r10, r14
    r10 = v5542;

    // 0x142af01a4: xor r10, r9
    r10 = t40;

    // 0x142af01a7: imul r10, r9
    r10 = t41;

    // 0x142af01ab: mov rcx, r10
    rcx = v5858;

    // 0x142af01ae: shr rcx, 0x3c
    rcx = t42;

    // 0x142af01b2: mov r11, r10
    r11 = v5858;

    // 0x142af01b5: shr r11, 0x20
    r11 = t43;

    // 0x142af01b9: shr r11, cl
    r11 = t44;

    // 0x142af01bc: xor r11, r10
    r11 = t45;

    // 0x142af01bf: imul r11, r9
    r11 = t46;

    // 0x142af01c3: xor r11, r8
    r11 = t47;

    // 0x142af01c6: sub r11, rdx
    r11 = t48;

    // 0x142af01c9: sub r11, rax
    r11 = v5905;

    // 0x142af01cc: sub r11, rsi
    r11 = v5913;

    // 0x142af01cf: sub r11, rdi
    r11 = v5921;

    // 0x142af01dc: add rcx, r11
    rcx = t49;

    // 0x142af01e3: add r15, rax
    r15 = v5947;

    // 0x142af01e6: add r15, rsi
    r15 = v5955;

    // 0x142af01e9: add r15, rdi
    r15 = v5963;

    // 0x142af01f0: mov r10, r12
    r10 = v5845;

    // 0x142af0204: add r15, rcx
    r15 = v5998;

    // 0x142af0218: mov r8, qword ptr [rbp - 0x70]
    r8 = v3461;

    // 0x142af021c: mov rdx, r8
    rdx = v6027;

    // 0x142af021f: imul rdx, rax
    rdx = t50;

    // 0x142af022c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4891;

    // 0x142af0241: add rsi, rdx
    rsi = v6031;

    // 0x142af0244: mov r13, qword ptr [rbp - 0x40]
    r13 = v5097;

    // 0x142af0248: imul rsi, r13
    rsi = v6067;

    // 0x142af024c: mov r9, rdx
    r9 = v6031;

    // 0x142af024f: sub r9, rsi
    r9 = t51;

    // 0x142af0252: add r9, rcx
    r9 = v6083;

    // 0x142af025f: imul rcx, r8
    rcx = t52;

    // 0x142af026d: imul rdi, r8
    rdi = t53;

    // 0x142af0274: imul rax, r8
    rax = t54;

    // 0x142af0278: add rcx, rsi
    rcx = t55;

    // 0x142af027b: mov r15, qword ptr [rbp - 0x38]
    r15 = v5289;

    // 0x142af0283: add rsi, r9
    rsi = v6077;

    // 0x142af0286: sub rdx, rsi
    rdx = t56;

    // 0x142af0289: sub rdi, rsi
    rdi = t57;

    // 0x142af028c: sub rax, rsi
    rax = t58;

    // 0x142af028f: add r9, rcx
    r9 = v6122;

    // 0x142af0292: add rdx, qword ptr [rbp - 0x90]
    rdx = v6144;

    // 0x142af0299: mov r12, qword ptr [rbp - 0x48]
    r12 = v5487;

    // 0x142af02a1: sub rdi, rdx
    rdi = v6152;

    // 0x142af02a4: sub rax, rdx
    rax = v6160;

    // 0x142af02a7: add r9, rdx
    r9 = v6168;

    // 0x142af02ae: sub rax, rdi
    rax = v6198;

    // 0x142af02b1: add r9, rdi
    r9 = v6206;

    // 0x142af02b8: add r9, rax
    r9 = v6226;

    // 0x142af02c8: mov edi, r14d
    rdi = t59;

    // 0x142af02cb: and edi, r11d
    rdi = t60;

    // 0x142af02d3: mov eax, r14d
    rax = t61;

    // 0x142af02d6: and eax, ebx
    rax = t62;

    // 0x142af02d8: add eax, eax
    rax = t63;

    // 0x142af02da: add ebx, r14d
    rbx = t64;

    // 0x142af02dd: and ebx, r11d
    rbx = t65;

    // 0x142af02e0: neg eax
    rax = t66;

    // 0x142af02e2: lea r10d, [r14 + rax]
    r10 = t67;

    // 0x142af02e6: add r10d, 0x24250b1
    r10 = t68;

    // 0x142af02ed: and r10d, r11d
    r10 = t69;

    // 0x142af02f0: mov rcx, r14
    rcx = v5542;

    // 0x142af02f3: shr rcx, 0x1c
    rcx = t70;

    // 0x142af02f7: mov edx, ecx
    rdx = t71;

    // 0x142af02f9: and edx, r11d
    rdx = t72;

    // 0x142af02fc: mov rax, r14
    rax = v5542;

    // 0x142af02ff: shr rax, 0x1b
    rax = t73;

    // 0x142af0303: and eax, 0xa5a499c
    rax = t74;

    // 0x142af030d: seta sil
    rsi = t75;

    // 0x142af0313: adc ecx, 0xd2d24ce
    rcx = t76;

    // 0x142af0319: mov edi, ecx
    rdi = t76;

    // 0x142af031b: sub edi, eax
    rdi = t77;

    // 0x142af031d: sub edi, esi
    rdi = t78;

    // 0x142af031f: mov ebx, edi
    rbx = t78;

    // 0x142af0321: shl rdi, 0x1c
    rdi = t79;

    // 0x142af0325: or r10, rdi
    r10 = t80;

    // 0x142af0328: and ebx, r11d
    rbx = t81;

    // 0x142af032b: mov rdi, r14
    rdi = v5542;

    // 0x142af032e: shr rdi, 0x38
    rdi = t82;

    // 0x142af0332: mov r8, r14
    r8 = v5542;

    // 0x142af0335: shr r8, 0x37
    r8 = t83;

    // 0x142af0339: and r8b, 0xd
    r8 = t84;

    // 0x142af033d: mov r14, qword ptr [rbp - 0x88]
    r14 = v2794;

    // 0x142af0353: and ecx, r11d
    rcx = t85;

    // 0x142af0358: seta bl
    rbx = t86;

    // 0x142af035b: or eax, esi
    rax = t87;

    // 0x142af035d: neg eax
    rax = t88;

    // 0x142af0364: sete al
    rax = t89;

    // 0x142af0367: and sil, al
    rsi = t90;

    // 0x142af036a: or sil, bl
    rsi = t91;

    // 0x142af036d: add sil, r8b
    rsi = t92;

    // 0x142af0373: mul sil
    rax = t93;

    // 0x142af0378: adc al, dil
    rax = t94;

    // 0x142af037b: add al, 0x86
    rax = t95;

    // 0x142af037d: movzx eax, al
    rax = t96;

    // 0x142af0380: shl rax, 0x38
    rax = t97;

    // 0x142af038e: mov rcx, r10
    rcx = v6438;

    // 0x142af0391: and rcx, rdx
    rcx = t98;

    // 0x142af0394: or rcx, rax
    rcx = t99;

    // 0x142af0397: mov rax, rcx
    rax = v6619;

    // 0x142af039e: mov r8, qword ptr [rbp - 0x80]
    r8 = v3474;

    // 0x142af03a2: sub rax, r8
    rax = t100;

    // 0x142af03a5: imul rax, r13
    rax = v6641;

    // 0x142af03a9: add r8, rax
    r8 = t101;

    // 0x142af03b6: imul r10, rcx
    r10 = t102;

    // 0x142af03ba: sub r10, r8
    r10 = t103;

    // 0x142af03bd: mov r11, r15
    r11 = v6130;

    // 0x142af03ce: mov rsi, r14
    rsi = v6478;

    // 0x142af03d4: sub rcx, r8
    rcx = t104;

    // 0x142af03d7: sub rcx, r10
    rcx = v6692;

    // 0x142af03e4: add rdx, rcx
    rdx = t105;

    // 0x142af03e7: add r8, r10
    r8 = v6653;

    // 0x142af03ea: add r10, rax
    r10 = v6649;

    // 0x142af03f1: add r8, rdx
    r8 = v6718;

    // 0x142af03f4: add r10, rdx
    r10 = v6726;

    // 0x142af03f7: mov r14, qword ptr [rbp - 0x30]
    r14 = v5803;

    // 0x142af03fb: mov rax, r14
    rax = v6754;

    // 0x142af03fe: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5845;

    // 0x142af0402: or rax, rbx
    rax = v6758;

    // 0x142af0405: neg r10
    r10 = t106;

    // 0x142af040c: mov r15, rax
    r15 = v6760;

    // 0x142af0416: add r10, r8
    r10 = v6738;

    // 0x142af0433: mov rdx, rcx
    rdx = v6811;

    // 0x142af0444: mov r8, qword ptr [rbp - 0x50]
    r8 = v3487;

    // 0x142af044c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4861;

    // 0x142af0453: mov rcx, r11
    rcx = v6675;

    // 0x142af0456: or rcx, r13
    rcx = v6075;

    // 0x142af045d: imul rcx, r8
    rcx = v6842;

    // 0x142af0471: add rsi, rdx
    rsi = v6882;

    // 0x142af0474: sub rax, rdx
    rax = v6902;

    // 0x142af0477: add rdx, rcx
    rdx = v6870;

    // 0x142af0481: add rsi, rax
    rsi = v6910;

    // 0x142af0484: sub r8, rax
    r8 = v6934;

    // 0x142af048b: add r8, rsi
    r8 = v6946;

    // 0x142af048e: or r15, r12
    r15 = v6184;

    // 0x142af0498: mov rcx, r15
    rcx = v6974;

    // 0x142af049b: or rcx, r13
    rcx = v6075;

    // 0x142af049e: or rcx, r11
    rcx = v6994;

    // 0x142af04a1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3513;

    // 0x142af04a8: mov r11, rsi
    r11 = v7008;

    // 0x142af04ab: mov rax, qword ptr [rbp - 0x68]
    rax = v4846;

    // 0x142af04af: sub r11, rax
    r11 = t107;

    // 0x142af04b2: imul r11, rcx
    r11 = v7014;

    // 0x142af04ba: add r11, rax
    r11 = t108;

    // 0x142af04bd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4891;

    // 0x142af04c3: or eax, esi
    rax = t109;

    // 0x142af04c5: lea edx, [rdi + rsi]
    rdx = t110;

    // 0x142af04c8: mov ebx, edx
    rbx = t110;

    // 0x142af04cc: mov rax, qword ptr [rbp - 0x58]
    rax = v3500;

    // 0x142af04d0: sub rax, rdi
    rax = v7070;

    // 0x142af04d3: imul rax, rcx
    rax = v7072;

    // 0x142af04d7: add rax, rdi
    rax = v7080;

    // 0x142af04de: mov eax, esi
    rax = t111;

    // 0x142af04e6: and eax, r9d
    rax = t112;

    // 0x142af04e9: and ebx, r9d
    rbx = t113;

    // 0x142af04ef: mov rcx, rsi
    rcx = v7008;

    // 0x142af04f2: mov r12, rsi
    r12 = v7008;

    // 0x142af04f5: shr rcx, 0x1c
    rcx = t114;

    // 0x142af04f9: mov r14d, ecx
    r14 = t115;

    // 0x142af04fc: and r14d, r9d
    r14 = t116;

    // 0x142af04ff: mov r15, rdi
    r15 = v7045;

    // 0x142af0506: lea r9d, [r15 + rcx]
    r9 = t117;

    // 0x142af050a: or ecx, r15d
    rcx = t118;

    // 0x142af0519: seta al
    rax = t119;

    // 0x142af0526: mov r13, qword ptr [rbp - 0x78]
    r13 = v4162;

    // 0x142af0532: add r9d, esi
    r9 = t117;

    // 0x142af0535: mov ebx, r9d
    rbx = t117;

    // 0x142af053e: and ebx, r13d
    rbx = t120;

    // 0x142af0544: sub r9d, eax
    r9 = t121;

    // 0x142af0547: and r13d, r9d
    r13 = t122;

    // 0x142af054e: shl r9, 0x1c
    r9 = t123;

    // 0x142af0552: or rdx, r9
    rdx = v7276;

    // 0x142af0559: shr r12, 0x38
    r12 = t124;

    // 0x142af0567: or r9b, r12b
    r9 = t125;

    // 0x142af0571: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4263;

    // 0x142af0578: mov r12, qword ptr [rbp - 0x28]
    r12 = v4689;

    // 0x142af057c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4444;

    // 0x142af059f: mov r12, qword ptr [rbp - 0x118]
    r12 = v2982;

    // 0x142af05a6: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6006;

    // 0x142af05b1: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6238;

    // 0x142af05c7: mov r8, qword ptr [rbp - 0x58]
    r8 = v7084;

    // 0x142af05d8: seta bl
    rbx = t126;

    // 0x142af05db: add ecx, eax
    rcx = t127;

    // 0x142af05dd: neg ecx
    rcx = t128;

    // 0x142af05e5: sete cl
    rcx = t129;

    // 0x142af05e8: and al, cl
    rax = t130;

    // 0x142af05ea: or al, bl
    rax = t131;

    // 0x142af05ec: add al, r9b
    rax = t132;

    // 0x142af05ef: mul byte ptr [rbp - 1]
    rax = t133;

    // 0x142af05f2: add dil, byte ptr [rbp - 0x98]
    rdi = t134;

    // 0x142af05f9: add dil, sil
    rdi = t134;

    // 0x142af0606: and rdx, rcx
    rdx = t135;

    // 0x142af0609: add dil, al
    rdi = t136;

    // 0x142af060c: movzx eax, dil
    rax = t137;

    // 0x142af0610: shl rax, 0x38
    rax = t138;

    // 0x142af0614: or rdx, rax
    rdx = t139;

    // 0x142af0621: imul rax, rdx
    rax = t140;

    // 0x142af0625: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3539;

    // 0x142af062c: sub rdx, rcx
    rdx = t141;

    // 0x142af062f: mov r11, qword ptr [rbp - 0x40]
    r11 = v5097;

    // 0x142af0633: imul rdx, r11
    rdx = v7580;

    // 0x142af0637: sub rax, rcx
    rax = t142;

    // 0x142af063a: sub rax, rdx
    rax = t143;

    // 0x142af063d: mov r10, qword ptr [rbp - 0x38]
    r10 = v5289;

    // 0x142af0645: add rax, rdx
    rax = v7590;

    // 0x142af0648: add rcx, rax
    rcx = t144;

    // 0x142af064b: neg rax
    rax = t145;

    // 0x142af064e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6974;

    // 0x142af0659: add rax, rcx
    rax = v7624;

    // 0x142af066e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x142af0680: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2897;

    // 0x142af0687: or rdx, rcx
    rdx = v7687;

    // 0x142af068a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2978;

    // 0x142af0691: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3565;

    // 0x142af0698: sub rcx, rdi
    rcx = v7698;

    // 0x142af069b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6760;

    // 0x142af06a2: or rdx, r8
    rdx = v7689;

    // 0x142af06a5: imul rdx, rcx
    rdx = v7700;

    // 0x142af06af: add rdx, rdi
    rdx = v7717;

    // 0x142af06b2: mov rsi, rdx
    rsi = v7723;

    // 0x142af06b5: mov rdx, rdi
    rdx = v7696;

    // 0x142af06bb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7001;

    // 0x142af06bf: imul rdx, rdi
    rdx = v7735;

    // 0x142af06ce: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3552;

    // 0x142af06d5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4876;

    // 0x142af06dc: sub rcx, rdx
    rcx = t146;

    // 0x142af06df: imul rcx, rdi
    rcx = v7772;

    // 0x142af06e3: add rcx, rdx
    rcx = t147;

    // 0x142af06f6: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3578;

    // 0x142af06fd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4816;

    // 0x142af0704: sub rcx, rdx
    rcx = t148;

    // 0x142af0707: imul rcx, rdi
    rcx = v7818;

    // 0x142af070b: add rcx, rdx
    rcx = t149;

    // 0x142af0716: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3384;

    // 0x142af071d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4799;

    // 0x142af0724: sub rcx, rdx
    rcx = t150;

    // 0x142af0727: imul rcx, rdi
    rcx = v7853;

    // 0x142af072b: add rcx, rdx
    rcx = t151;

    // 0x142af0740: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6619;

    // 0x142af0744: imul rcx, rdx
    rcx = t152;

    // 0x142af0748: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4831;

    // 0x142af074f: sub rdx, rsi
    rdx = t153;

    // 0x142af0752: imul rdx, r11
    rdx = v7894;

    // 0x142af0756: add rdx, rsi
    rdx = t154;

    // 0x142af0759: sub rcx, rdx
    rcx = t155;

    // 0x142af075c: mov rdi, r10
    rdi = v7610;

    // 0x142af0763: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3591;

    // 0x142af076a: sub rsi, rdx
    rsi = t156;

    // 0x142af076d: add rdx, rcx
    rdx = v7906;

    // 0x142af0770: sub rsi, rcx
    rsi = v7930;

    // 0x142af0777: add rsi, rdx
    rsi = v7938;

    // 0x142af0782: mov r10, qword ptr [rbp - 0x78]
    r10 = v7211;

    // 0x142af0786: mov rcx, r10
    rcx = v7977;

    // 0x142af0789: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3604;

    // 0x142af0790: sub rcx, rdx
    rcx = t157;

    // 0x142af0793: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7983;

    // 0x142af0798: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6811;

    // 0x142af079c: sub rsi, rdx
    rsi = t158;

    // 0x142af079f: sub rsi, rcx
    rsi = t159;

    // 0x142af07a2: mov r9, qword ptr [rbp - 0x48]
    r9 = v5487;

    // 0x142af07aa: add rsi, rcx
    rsi = v7991;

    // 0x142af07ad: add rdx, rsi
    rdx = t160;

    // 0x142af07b0: neg rsi
    rsi = t161;

    // 0x142af07b7: add rsi, rdx
    rsi = v8027;

    // 0x142af07c2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3448;

    // 0x142af07c9: mov rsi, r10
    rsi = v7977;

    // 0x142af07cc: sub rdx, r10
    rdx = v8066;

    // 0x142af07ee: add rsi, rcx
    rsi = v8104;

    // 0x142af07f1: sub rdx, rcx
    rdx = v8096;

    // 0x142af0801: mov r10, qword ptr [rbp - 0x30]
    r10 = v5803;

    // 0x142af0809: add rcx, rsi
    rcx = v8108;

    // 0x142af0833: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3526;

    // 0x142af0853: mov rsi, r11
    rsi = v7588;

    // 0x142af0856: imul rax, r11
    rax = v8211;

    // 0x142af0864: imul rsi, rcx
    rsi = v8219;

    // 0x142af0879: sub rsi, rcx
    rsi = v8221;

    // 0x142af088d: sub rsi, rdx
    rsi = v8239;

    // 0x142af0890: mov r9, rsi
    r9 = v8261;

    // 0x142af08ab: sub r9, rsi
    r9 = v8269;

    // 0x142af08c3: add rax, rcx
    rax = v8315;

    // 0x142af08c6: add rax, rdx
    rax = v8323;

    // 0x142af08c9: add rax, rsi
    rax = v8331;

    // 0x142af08cc: add rax, rdi
    rax = v8339;

    // 0x142af08e6: pop rbp
    rbp = v2057;

    // 0x1403aa476: mov rsp, r12
    rsp = v7392;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6792;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6966;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7442;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7037;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7646;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7749;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7784;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7731;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7830;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7865;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7958;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8047;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8405;

    // 0x14014ff7b: mov rax, rcx
    rax = v8399;

    // 0x14014ff88: mov r10, rsi
    r10 = v8533;

    // 0x14014ff8b: imul r10, r8
    r10 = t162;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8541;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t163;

    // 0x14014ff96: mov rcx, r10
    rcx = v8541;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t164;

    // 0x14014ff9d: shr rbx, cl
    rbx = t165;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8455;

    // 0x14014ffa3: xor rbx, r10
    rbx = t166;

    // 0x14014ffa6: imul rbx, r8
    rbx = t167;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t168;

    // 0x14014ffad: shl rax, 0x30
    rax = t169;

    // 0x14014ffb1: or rax, r9
    rax = t170;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t171;

    // 0x14014ffc9: neg rcx
    rcx = t172;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t173;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t174;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t175;

    // 0x14014fff8: imul rdx, rbx
    rdx = t176;

    // 0x140150003: sub r9, rdx
    r9 = t177;

    // 0x140150006: mov rdx, rax
    rdx = v8597;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x14040a22d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014a5b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014a5c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142aef71d: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142aef751: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2a576d38ccca2e5e;

    // 0x142aef758: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x142aef766: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142aef78e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd02b55d1beba9cf5;

    // 0x142aef795: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2897;

    // 0x142aef7a8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd02b55d1beba9cf6;

    // 0x142aef7af: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x142aef7ca: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2951;

    // 0x142aef85e: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2978;

    // 0x142aef887: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3090;

    // 0x142aef8d6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142aef8e6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3285;

    // 0x142aef92d: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t262;
    *(uint8_t*)0x7fff001fece6 = t263;
    *(uint8_t*)0x7fff001fece5 = t264;
    *(uint8_t*)0x7fff001fece4 = t265;
    *(uint8_t*)0x7fff001fece3 = t266;
    *(uint8_t*)0x7fff001fece2 = t267;
    *(uint8_t*)0x7fff001fece1 = t268;
    *(uint64_t*)0x7fff001fece0 = v3384;

    // 0x142aef958: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2982;

    // 0x142aef963: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1f;
    *(uint8_t*)0x7fff001fed8e = 0xe9;
    *(uint8_t*)0x7fff001fed8d = 0x79;
    *(uint8_t*)0x7fff001fed8c = 0x4c;
    *(uint8_t*)0x7fff001fed8b = 0x55;
    *(uint8_t*)0x7fff001fed8a = 0x31;
    *(uint8_t*)0x7fff001fed89 = 0x72;
    *(uint64_t*)0x7fff001fed88 = v3448;

    // 0x142aef96e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t269;
    *(uint8_t*)0x7fff001fedc6 = t270;
    *(uint8_t*)0x7fff001fedc5 = t271;
    *(uint8_t*)0x7fff001fedc4 = t272;
    *(uint8_t*)0x7fff001fedc3 = t273;
    *(uint8_t*)0x7fff001fedc2 = t274;
    *(uint8_t*)0x7fff001fedc1 = t275;
    *(uint64_t*)0x7fff001fedc0 = v3461;

    // 0x142aef976: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t276;
    *(uint8_t*)0x7fff001fedb6 = t277;
    *(uint8_t*)0x7fff001fedb5 = t278;
    *(uint8_t*)0x7fff001fedb4 = t279;
    *(uint8_t*)0x7fff001fedb3 = t280;
    *(uint8_t*)0x7fff001fedb2 = t281;
    *(uint8_t*)0x7fff001fedb1 = t282;
    *(uint64_t*)0x7fff001fedb0 = v3474;

    // 0x142aef97e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3487;

    // 0x142aef986: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v3500;

    // 0x142aef991: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t290;
    *(uint8_t*)0x7fff001fed9e = t291;
    *(uint8_t*)0x7fff001fed9d = t292;
    *(uint8_t*)0x7fff001fed9c = t293;
    *(uint8_t*)0x7fff001fed9b = t294;
    *(uint8_t*)0x7fff001fed9a = t295;
    *(uint8_t*)0x7fff001fed99 = t296;
    *(uint64_t*)0x7fff001fed98 = v3513;

    // 0x142aef99f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3526;

    // 0x142aef9ad: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t297;
    *(uint8_t*)0x7fff001fed16 = t298;
    *(uint8_t*)0x7fff001fed15 = t299;
    *(uint8_t*)0x7fff001fed14 = t300;
    *(uint8_t*)0x7fff001fed13 = t301;
    *(uint8_t*)0x7fff001fed12 = t302;
    *(uint8_t*)0x7fff001fed11 = t303;
    *(uint64_t*)0x7fff001fed10 = v3539;

    // 0x142aef9bb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t304;
    *(uint8_t*)0x7fff001fed06 = t305;
    *(uint8_t*)0x7fff001fed05 = t306;
    *(uint8_t*)0x7fff001fed04 = t307;
    *(uint8_t*)0x7fff001fed03 = t308;
    *(uint8_t*)0x7fff001fed02 = t309;
    *(uint8_t*)0x7fff001fed01 = t310;
    *(uint64_t*)0x7fff001fed00 = v3552;

    // 0x142aef9c9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t311;
    *(uint8_t*)0x7fff001fed0e = t312;
    *(uint8_t*)0x7fff001fed0d = t313;
    *(uint8_t*)0x7fff001fed0c = t314;
    *(uint8_t*)0x7fff001fed0b = t315;
    *(uint8_t*)0x7fff001fed0a = t316;
    *(uint8_t*)0x7fff001fed09 = t317;
    *(uint64_t*)0x7fff001fed08 = v3565;

    // 0x142aef9d7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t318;
    *(uint8_t*)0x7fff001fecfe = t319;
    *(uint8_t*)0x7fff001fecfd = t320;
    *(uint8_t*)0x7fff001fecfc = t321;
    *(uint8_t*)0x7fff001fecfb = t322;
    *(uint8_t*)0x7fff001fecfa = t323;
    *(uint8_t*)0x7fff001fecf9 = t324;
    *(uint64_t*)0x7fff001fecf8 = v3578;

    // 0x142aef9e5: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t325;
    *(uint8_t*)0x7fff001fecf6 = t326;
    *(uint8_t*)0x7fff001fecf5 = t327;
    *(uint8_t*)0x7fff001fecf4 = t328;
    *(uint8_t*)0x7fff001fecf3 = t329;
    *(uint8_t*)0x7fff001fecf2 = t330;
    *(uint8_t*)0x7fff001fecf1 = t331;
    *(uint64_t*)0x7fff001fecf0 = v3591;

    // 0x142aef9f3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t332;
    *(uint8_t*)0x7fff001fecee = t333;
    *(uint8_t*)0x7fff001feced = t334;
    *(uint8_t*)0x7fff001fecec = t335;
    *(uint8_t*)0x7fff001feceb = t336;
    *(uint8_t*)0x7fff001fecea = t337;
    *(uint8_t*)0x7fff001fece9 = t338;
    *(uint64_t*)0x7fff001fece8 = v3604;

    // 0x142aefa04: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xf9;
    *(uint8_t*)0x7fff001fecd6 = 0xbd;
    *(uint8_t*)0x7fff001fecd5 = 0xbb;
    *(uint8_t*)0x7fff001fecd4 = 0x50;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1a;
    *(uint8_t*)0x7fff001fecd1 = 0x5a;
    *(uint64_t*)0x7fff001fecd0 = v3429;

    // 0x142aefa39: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3675;

    // 0x142aefa67: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3735;

    // 0x142aefbc5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4162;

    // 0x142aefc21: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v4263;

    // 0x142aefc40: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4304;

    // 0x142aefc4e: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x7b;
    *(uint8_t*)0x7fff001fedae = 0x57;
    *(uint8_t*)0x7fff001fedad = 0xa2;
    *(uint8_t*)0x7fff001fedac = 0x6;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0xf9;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x142aefccd: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4444;

    // 0x142aefd49: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x93;
    *(uint8_t*)0x7fff001fed26 = 0xe2;
    *(uint8_t*)0x7fff001fed25 = 0x67;
    *(uint8_t*)0x7fff001fed24 = 0xb8;
    *(uint8_t*)0x7fff001fed23 = 0xcd;
    *(uint8_t*)0x7fff001fed22 = 0xb8;
    *(uint8_t*)0x7fff001fed21 = 0xb4;
    *(uint64_t*)0x7fff001fed20 = v4400;

    // 0x142aefd9e: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4689;

    // 0x142aefde7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x39d0c7b5712e17a0;

    // 0x142aefdfc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xf9;
    *(uint8_t*)0x7fff001fed36 = 0xbd;
    *(uint8_t*)0x7fff001fed35 = 0xbb;
    *(uint8_t*)0x7fff001fed34 = 0x50;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1a;
    *(uint8_t*)0x7fff001fed31 = 0x5a;
    *(uint64_t*)0x7fff001fed30 = v4799;

    // 0x142aefe15: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xf9;
    *(uint8_t*)0x7fff001fed3e = 0xbd;
    *(uint8_t*)0x7fff001fed3d = 0xbb;
    *(uint8_t*)0x7fff001fed3c = 0x50;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1a;
    *(uint8_t*)0x7fff001fed39 = 0x5a;
    *(uint64_t*)0x7fff001fed38 = v4816;

    // 0x142aefe2a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xf9;
    *(uint8_t*)0x7fff001fed2e = 0xbd;
    *(uint8_t*)0x7fff001fed2d = 0xbb;
    *(uint8_t*)0x7fff001fed2c = 0x50;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1a;
    *(uint8_t*)0x7fff001fed29 = 0x5a;
    *(uint64_t*)0x7fff001fed28 = v4831;

    // 0x142aefe3f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xf9;
    *(uint8_t*)0x7fff001fedce = 0xbd;
    *(uint8_t*)0x7fff001fedcd = 0xbb;
    *(uint8_t*)0x7fff001fedcc = 0x50;
    *(uint64_t*)0x7fff001fedc8 = v4846;

    // 0x142aefe51: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4861;

    // 0x142aefe63: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xf9;
    *(uint8_t*)0x7fff001fed46 = 0xbd;
    *(uint8_t*)0x7fff001fed45 = 0xbb;
    *(uint8_t*)0x7fff001fed44 = 0x50;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1a;
    *(uint8_t*)0x7fff001fed41 = 0x5a;
    *(uint64_t*)0x7fff001fed40 = v4876;

    // 0x142aeff37: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5097;

    // 0x142aeff66: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4891;

    // 0x142aeffa1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9da2d07d8026e55b;

    // 0x142aeffd7: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5289;

    // 0x142aeffe5: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x4e;
    *(uint8_t*)0x7fff001fed5e = 0x45;
    *(uint8_t*)0x7fff001fed5d = 0xe0;
    *(uint8_t*)0x7fff001fed5c = 0x90;
    *(uint8_t*)0x7fff001fed5b = 0x35;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0x7c;
    *(uint64_t*)0x7fff001fed58 = v5318;

    // 0x142aefff6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x1f;
    *(uint8_t*)0x7fff001fee16 = 0xe9;
    *(uint8_t*)0x7fff001fee15 = 0x79;
    *(uint8_t*)0x7fff001fee14 = 0x4c;
    *(uint8_t*)0x7fff001fee13 = 0x55;
    *(uint8_t*)0x7fff001fee12 = 0x31;
    *(uint8_t*)0x7fff001fee11 = 0x72;
    *(uint64_t*)0x7fff001fee10 = v5338;

    // 0x142af0058: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0xe4;
    *(uint8_t*)0x7fff001fed65 = 0x1d;
    *(uint8_t*)0x7fff001fed64 = 0xba;
    *(uint8_t*)0x7fff001fed63 = 0x78;
    *(uint8_t*)0x7fff001fed62 = 0x27;
    *(uint8_t*)0x7fff001fed61 = 0xfa;
    *(uint64_t*)0x7fff001fed60 = v5458;

    // 0x142af006c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5487;

    // 0x142af0182: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5803;

    // 0x142af01f3: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5845;

    // 0x142af0207: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x32;
    *(uint8_t*)0x7fff001fed6e = 0x60;
    *(uint8_t*)0x7fff001fed6d = 0xf;
    *(uint8_t*)0x7fff001fed6c = 0xf1;
    *(uint8_t*)0x7fff001fed6b = 0x53;
    *(uint8_t*)0x7fff001fed6a = 0x54;
    *(uint8_t*)0x7fff001fed69 = 0x53;
    *(uint64_t*)0x7fff001fed68 = v6006;

    // 0x142af02bb: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t339;
    *(uint8_t*)0x7fff001fed76 = t340;
    *(uint8_t*)0x7fff001fed75 = t341;
    *(uint8_t*)0x7fff001fed74 = t342;
    *(uint8_t*)0x7fff001fed73 = t343;
    *(uint8_t*)0x7fff001fed72 = t344;
    *(uint8_t*)0x7fff001fed71 = t345;
    *(uint64_t*)0x7fff001fed70 = v6238;

    // 0x142af02c8: mov edi, r14d
    *(bytes<0>*)<sym> = t346;

    // 0x142af02cb: and edi, r11d
    *(bytes<0>*)<sym> = t347;

    // 0x142af02d3: mov eax, r14d
    *(bytes<0>*)<sym> = t346;

    // 0x142af02d6: and eax, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x142af02d8: add eax, eax
    *(bytes<0>*)<sym> = t349;

    // 0x142af02da: add ebx, r14d
    *(bytes<0>*)<sym> = t350;

    // 0x142af02dd: and ebx, r11d
    *(bytes<0>*)<sym> = t351;

    // 0x142af02e0: neg eax
    *(bytes<0>*)<sym> = t352;

    // 0x142af02e2: lea r10d, [r14 + rax]
    *(bytes<0>*)<sym> = t353;

    // 0x142af02e6: add r10d, 0x24250b1
    *(bytes<0>*)<sym> = t354;

    // 0x142af02ed: and r10d, r11d
    *(bytes<0>*)<sym> = t355;

    // 0x142af02f7: mov edx, ecx
    *(bytes<0>*)<sym> = t356;

    // 0x142af02f9: and edx, r11d
    *(bytes<0>*)<sym> = t357;

    // 0x142af0303: and eax, 0xa5a499c
    *(bytes<0>*)<sym> = t358;

    // 0x142af030a: cmp r10d, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x142af0311: cmp ebx, edi
    *(bytes<0>*)<sym> = t360;

    // 0x142af0313: adc ecx, 0xd2d24ce
    *(bytes<0>*)<sym> = t361;

    // 0x142af031b: sub edi, eax
    *(bytes<0>*)<sym> = t362;

    // 0x142af031d: sub edi, esi
    *(bytes<0>*)<sym> = t363;

    // 0x142af0328: and ebx, r11d
    *(bytes<0>*)<sym> = t364;

    // 0x142af034f: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0xff;

    // 0x142af0353: and ecx, r11d
    *(bytes<0>*)<sym> = t365;

    // 0x142af0356: cmp ebx, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x142af035b: or eax, esi
    *(bytes<0>*)<sym> = t367;

    // 0x142af035d: neg eax
    *(bytes<0>*)<sym> = t368;

    // 0x142af035f: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t369;

    // 0x142af0376: cmp ecx, edx
    *(bytes<0>*)<sym> = t370;

    // 0x142af037d: movzx eax, al
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x142af039a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t373;
    *(uint8_t*)0x7fff001fedc6 = t374;
    *(uint8_t*)0x7fff001fedc5 = t375;
    *(uint8_t*)0x7fff001fedc4 = t376;
    *(uint8_t*)0x7fff001fedc3 = t377;
    *(uint8_t*)0x7fff001fedc2 = t378;
    *(uint8_t*)0x7fff001fedc1 = t379;
    *(uint64_t*)0x7fff001fedc0 = v6619;

    // 0x142af040f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6760;

    // 0x142af0436: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x3e;
    *(uint8_t*)0x7fff001fedb6 = 0xbe;
    *(uint8_t*)0x7fff001fedb5 = 0xd9;
    *(uint8_t*)0x7fff001fedb4 = 0xec;
    *(uint8_t*)0x7fff001fedb3 = 0x20;
    *(uint8_t*)0x7fff001fedb2 = 0x16;
    *(uint8_t*)0x7fff001fedb1 = 0x4e;
    *(uint64_t*)0x7fff001fedb0 = v6811;

    // 0x142af0459: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6852;

    // 0x142af0491: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6974;

    // 0x142af04b6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7001;

    // 0x142af04c3: or eax, esi
    *(bytes<0>*)<sym> = t380;

    // 0x142af04c5: lea edx, [rdi + rsi]
    *(bytes<0>*)<sym> = t380;

    // 0x142af04da: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t381;
    *(uint8_t*)0x7fff001fedde = t382;
    *(uint8_t*)0x7fff001feddd = t383;
    *(uint8_t*)0x7fff001feddc = t384;
    *(uint8_t*)0x7fff001feddb = t385;
    *(uint8_t*)0x7fff001fedda = t386;
    *(uint8_t*)0x7fff001fedd9 = t387;
    *(uint64_t*)0x7fff001fedd8 = v7084;

    // 0x142af04de: mov eax, esi
    *(bytes<0>*)<sym> = t380;

    // 0x142af04e6: and eax, r9d
    *(bytes<0>*)<sym> = t388;

    // 0x142af04e9: and ebx, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x142af04f9: mov r14d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x142af04fc: and r14d, r9d
    *(bytes<0>*)<sym> = t391;

    // 0x142af0506: lea r9d, [r15 + rcx]
    *(bytes<0>*)<sym> = t390;

    // 0x142af050a: or ecx, r15d
    *(bytes<0>*)<sym> = t390;

    // 0x142af050f: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142af0517: cmp edx, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x142af052e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7211;

    // 0x142af053e: and ebx, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x142af0544: sub r9d, eax
    *(bytes<0>*)<sym> = t394;

    // 0x142af0547: and r13d, r9d
    *(bytes<0>*)<sym> = t395;

    // 0x142af054a: mov dword ptr [rbp - 0x68], r13d
    *(uint8_t*)0x7fff001fedcb = t396;
    *(uint8_t*)0x7fff001fedca = t397;
    *(uint8_t*)0x7fff001fedc9 = t398;
    *(uint32_t*)0x7fff001fedc8 = v7261;

    // 0x142af055d: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v7297;

    // 0x142af056a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142af0583: mov qword ptr [r12 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7340;

    // 0x142af058a: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142af059c: cmp dword ptr [rbp - 0x68], ebx
    *(bytes<0>*)<sym> = t406;

    // 0x142af05ad: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0x60;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0xf1;
    *(uint8_t*)0x7fff001fee43 = 0x53;
    *(uint8_t*)0x7fff001fee42 = 0x54;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v7394;

    // 0x142af05b8: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v7407;

    // 0x142af05bd: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
    *(uint64_t*)0x7fff001fee70 = v6792;

    // 0x142af05c2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6966;

    // 0x142af05cb: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
    *(uint64_t*)0x7fff001fee90 = v7442;

    // 0x142af05d0: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
    *(uint64_t*)0x7fff001feec8 = v7037;

    // 0x142af05db: add ecx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x142af05dd: neg ecx
    *(bytes<0>*)<sym> = t436;

    // 0x142af05df: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t437;

    // 0x142af060c: movzx eax, dil
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x142af065c: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v7646;

    // 0x142af06c6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7749;

    // 0x142af06e6: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v7784;

    // 0x142af06ee: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
    *(uint64_t*)0x7fff001fef40 = v7731;

    // 0x142af070e: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
    *(uint64_t*)0x7fff001fef60 = v7830;

    // 0x142af072e: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v7865;

    // 0x142af077a: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
    *(uint64_t*)0x7fff001fef98 = v7958;

    // 0x142af07ba: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
    *(uint64_t*)0x7fff001fefb0 = v8047;

    // 0x142af080c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8140;

    // 0x142af0821: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8161;

    // 0x142af0841: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8192;

    // 0x1403aa479: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa47e;

    // 0x1403aa486: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x1403aa48a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t489;
    *(uint8_t*)0x7fff001feff6 = t490;
    *(uint8_t*)0x7fff001feff5 = t491;
    *(uint8_t*)0x7fff001feff4 = t492;
    *(uint8_t*)0x7fff001feff3 = t493;
    *(uint8_t*)0x7fff001feff2 = t494;
    *(uint8_t*)0x7fff001feff1 = t495;
    *(uint64_t*)0x7fff001feff0 = v8411;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t496;
    *(uint8_t*)0x7fff001fefee = t497;
    *(uint8_t*)0x7fff001fefed = t498;
    *(uint8_t*)0x7fff001fefec = t499;
    *(uint8_t*)0x7fff001fefeb = t500;
    *(uint8_t*)0x7fff001fefea = t501;
    *(uint8_t*)0x7fff001fefe9 = t502;
    *(uint64_t*)0x7fff001fefe8 = v8419;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t503;
    *(uint8_t*)0x7fff001fefe6 = t504;
    *(uint8_t*)0x7fff001fefe5 = t505;
    *(uint8_t*)0x7fff001fefe4 = t506;
    *(uint8_t*)0x7fff001fefe3 = t507;
    *(uint8_t*)0x7fff001fefe2 = t508;
    *(uint8_t*)0x7fff001fefe1 = t509;
    *(uint64_t*)0x7fff001fefe0 = v8451;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v8449;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x7c616d755e01702c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x7c616d755e01702e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x7c616d755e017030: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x7c616d755e017032: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x7c616d755e017034: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x7c616d755e017036: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x7c616d755e017038: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x7c616d755e01703a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x7c616d755e01703c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x7c616d755e01703e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x7c616d755e017040: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x7c616d755e017042: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x7c616d755e017044: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x7c616d755e017046: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x7c616d755e017048: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x7c616d755e01704a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x7c616d755e01704c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x7c616d755e01704e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x7c616d755e017050: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x7c616d755e017052: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x7c616d755e017054: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x7c616d755e017056: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x7c616d755e017058: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x7c616d755e01705a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x7c616d755e01705c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x7c616d755e01705e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x7c616d755e017060: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x7c616d755e017062: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x7c616d755e017064: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x7c616d755e017066: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x7c616d755e017068: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x7c616d755e01706a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x7c616d755e01706c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x7c616d755e01706e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x7c616d755e017070: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x7c616d755e017072: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x7c616d755e017074: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x7c616d755e017076: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x7c616d755e017078: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x7c616d755e01707a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x7c616d755e01707c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x7c616d755e01707e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x7c616d755e017080: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;
```
