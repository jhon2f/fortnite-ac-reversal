# Devirtualized pseudocode — chain driver_140420852

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140420852` |
| seed | `0xae276a4aca94506e` |
| insns_emulated | `3854` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1129 |
| raw mem_writes | 6505 |
| stmts after lifting | 2546 |
| constant-only writes before fold | 1340 |
| constant-only writes after fold  | 1340 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 702 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a48
```

## CSE common sub-expressions

```
    t1 = (v3478 - v3239)
    t2 = (v3643 ^ v3641)
    t3 = (v3645 * v3641)
    t4 = (v3656 >> 0x3c)
    t5 = (v3665 >> 0x20)
    t6 = (v3667 >> (zext<64>(extract<7:0>(v3658)) & 0x3f))
    t7 = (v3683 ^ v3681)
    t8 = (v3685 * v3681)
    t9 = (v3696 >> 0x3c)
   t10 = (v3705 >> 0x20)
   t11 = (v3707 >> (zext<64>(extract<7:0>(v3698)) & 0x3f))
   t12 = (v3674 ^ v3652)
   t13 = (v3721 * v3641)
   t14 = (v3714 ^ v3692)
   t15 = (v3732 * v3681)
   t16 = (v3739 ^ v3728)
   t17 = (v3750 ^ v3743)
   t18 = (v3774 ^ v3772)
   t19 = (v3776 * v3772)
   t20 = (v3787 >> 0x3c)
   t21 = (v3796 >> 0x20)
   t22 = (v3798 >> (zext<64>(extract<7:0>(v3789)) & 0x3f))
   t23 = (v3805 ^ v3783)
   t24 = (v3812 * v3772)
   t25 = (v3819 ^ v3728)
   t26 = (v3830 ^ v3823)
   t27 = (v3852 ^ v3850)
   t28 = (v3867 * v3850)
   t29 = (v3878 >> 0x3c)
   t30 = (v3887 >> 0x20)
   t31 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t32 = (v3896 ^ v3874)
   t33 = (v3903 * v3850)
   t34 = (v3910 ^ v3728)
   t35 = (v3921 ^ v3914)
   t36 = (v3832 | v3759)
   t37 = (v3983 | v3930)
   t38 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t39 = (v4008 ^ v4006)
   t40 = (v4010 * v4006)
   t41 = (v4021 >> 0x3c)
   t42 = (v4030 >> 0x20)
   t43 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t44 = (v4039 ^ v4017)
   t45 = (v4046 * v4006)
   t46 = (v4053 ^ v3728)
   t47 = (v4057 - v4064)
   t48 = (v4080 + v4072)
   t49 = zext<?>(v4090)
   t50 = (v4082 * v4091)
   t51 = (v4151 + v4064)
   t52 = (v4425 - v4163)
   t53 = (v4530 - v4163)
   t54 = (v4575 + v4567)
   t55 = (v4647 + v4626)
   t56 = (v6267 ^ v6263)
   t57 = (v6269 * v6263)
   t58 = (v6280 >> 0x3c)
   t59 = (v6289 >> 0x20)
   t60 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
   t61 = (v6305 - v4626)
   t62 = (v6298 ^ v6276)
   t63 = (v6315 * v6263)
   t64 = (v6328 ^ v6326)
   t65 = (v6330 * v6326)
   t66 = (v6341 >> 0x3c)
   t67 = (v6350 >> 0x20)
   t68 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
   t69 = (v6359 ^ v6337)
   t70 = (v6366 * v6326)
   t71 = (v6373 ^ v6322)
   t72 = (v6386 ^ v6384)
   t73 = (v6390 * v6384)
   t74 = (v6401 >> 0x3c)
   t75 = (v6410 >> 0x20)
   t76 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
   t77 = (v6426 ^ v6377)
   t78 = (v6419 ^ v6397)
   t79 = (v6435 * v6384)
   t80 = (v6442 ^ v6322)
   t81 = (v6453 ^ v6446)
   t82 = (v6455 | v6428)
   t83 = concat(extract<63:8>(v6501), ((v6506 == 1) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v6501), 0x0)
   t85 = (v6519 ^ v6517)
   t86 = (v6521 * v6517)
   t87 = (v6532 >> 0x3c)
   t88 = (v6541 >> 0x20)
   t89 = (v6543 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
   t90 = (v6550 ^ v6528)
   t91 = (v6557 * v6517)
   t92 = (v6564 ^ v6322)
   t93 = concat(0x0, ((v6583 == 1) ? 0x1 : 0x0))
   t94 = (v6600 ^ v6598)
   t95 = (v6602 * v6598)
   t96 = (v6613 >> 0x3c)
   t97 = (v6622 >> 0x20)
   t98 = (v6624 >> (zext<64>(extract<7:0>(v6615)) & 0x3f))
   t99 = (v6631 ^ v6609)
  t100 = (v6638 * v6598)
  t101 = (v6645 ^ v6322)
  t102 = (v6649 - v4163)
  t103 = (v6688 + v6680)
  t104 = (v6706 + v6698)
  t105 = (v6847 * v6849)
  t106 = (v6857 - v6851)
  t107 = (v6839 - v6879)
  t108 = -(v6851)
  t109 = (v7014 - v7008)
  t110 = (v7038 - v7030)
  t111 = (v7048 * v6849)
  t112 = (v7030 + v7050)
  t113 = (v7022 - v7050)
  t114 = (v7040 - v7050)
  t115 = (v7152 | v3832)
  t116 = concat(extract<63:8>(v7050), 0x0)
  t117 = -(v7190)
  t118 = (v7154 | v3752)
  t119 = concat(extract<63:8>(v7200), ((v7205 == 0) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v7200), (((v7205 == 0) ? 0x1 : 0x0) & 0x42))
  t121 = concat(extract<63:8>(v7050), 0x1)
  t122 = zext<?>(v7251)
  t123 = zext<?>(v7254)
  t124 = (v7262 * v7192)
  t125 = (v7269 + v7190)
  t126 = (v7292 | v7294)
  t127 = (v7294 + v5844)
  t128 = (v7303 - v7296)
  t129 = (v7305 & v7317)
  t130 = (v7333 >> 0x28)
  t131 = zext<?>(v7351)
  t132 = zext<?>(v7367)
  t133 = (v7307 & v7317)
  t134 = zext<?>(v7391)
  t135 = (v7392 << 0x28)
  t136 = (v7400 | v7376)
  t137 = zext<?>(v7429)
  t138 = zext<?>(v7437)
  t139 = zext<?>(v7461)
  t140 = (v7494 >> 0x15)
  t141 = zext<?>(v7503)
  t142 = zext<?>(v7506)
  t143 = concat(0x0, (((~(v7523) & ~(v7527)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7555)
  t146 = zext<?>(v7566)
  t147 = zext<?>(v7575)
  t148 = (v7576 << 0x15)
  t149 = zext<?>(v7600)
  t150 = zext<?>(v7608)
  t151 = (v7618 >> 0x2a)
  t152 = zext<?>(v7650)
  t153 = zext<?>(v7653)
  t154 = concat(0x0, (((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7685)
  t156 = concat(0x0, ((v7706 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7710)
  t158 = zext<?>(v7713)
  t159 = zext<?>(v7721)
  t160 = concat(0x0, (((~(v7738) & ~(v7742)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v7746)
  t162 = zext<?>(v7749)
  t163 = zext<?>(v7758)
  t164 = concat(0x0, ((v7779 == 1) ? 0x1 : 0x0))
  t165 = (v7783 & v7593)
  t166 = zext<?>(v7792)
  t167 = zext<?>(v7795)
  t168 = zext<?>(v7803)
  t169 = zext<?>(v7811)
  t170 = zext<?>(v7822)
  t171 = zext<?>(v7830)
  t172 = zext<?>(v7839)
  t173 = zext<?>(v7848)
  t174 = (v7840 << 0x2a)
  t175 = (v7785 | v7856)
  t176 = (v7294 >> 0x3f)
  t177 = zext<?>(v7886)
  t178 = concat(extract<63:8>(v7887), extract<7:0>(v7879))
  t179 = concat(extract<63:8>(v7896), (extract<7:0>(v7896) ^ extract<7:0>(v7879)))
  t180 = concat(extract<63:8>(v7887), (((~(v7912) & ~(v7916)) == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v7706 == 1) ? 0x1 : 0x0) & v7682))
  t182 = concat(0x0, ((((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0) | (((v7706 == 1) ? 0x1 : 0x0) & v7682)))
  t183 = zext<?>(v7934)
  t184 = concat(0x0, ((v7948 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((v7948 == 1) ? 0x1 : 0x0) & ((((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0) | (((v7706 == 1) ? 0x1 : 0x0) & v7682))))
  t186 = concat(0x0, ((((v7948 == 1) ? 0x1 : 0x0) & ((((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0) | (((v7706 == 1) ? 0x1 : 0x0) & v7682))) | (((~(v7912) & ~(v7916)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((((v7948 == 1) ? 0x1 : 0x0) & ((((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0) | (((v7706 == 1) ? 0x1 : 0x0) & v7682))) | (((~(v7912) & ~(v7916)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7896) ^ extract<7:0>(v7879))))
  t188 = concat(extract<63:8>(v8009), (((~(v7975) & ~(v7979)) == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v7779 == 1) ? 0x1 : 0x0) & v7552))
  t190 = concat(0x0, ((((~(v7738) & ~(v7742)) == 1) ? 0x1 : 0x0) | (((v7779 == 1) ? 0x1 : 0x0) & v7552)))
  t191 = zext<?>(v8051)
  t192 = zext<?>(v8060)
  t193 = concat(0x0, ((v8074 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, (((v8074 == 1) ? 0x1 : 0x0) & ((((~(v7738) & ~(v7742)) == 1) ? 0x1 : 0x0) | (((v7779 == 1) ? 0x1 : 0x0) & v7552))))
  t195 = concat(0x0, ((((v8074 == 1) ? 0x1 : 0x0) & ((((~(v7738) & ~(v7742)) == 1) ? 0x1 : 0x0) | (((v7779 == 1) ? 0x1 : 0x0) & v7552))) | (((~(v7975) & ~(v7979)) == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((((v8074 == 1) ? 0x1 : 0x0) & ((((~(v7738) & ~(v7742)) == 1) ? 0x1 : 0x0) | (((v7779 == 1) ? 0x1 : 0x0) & v7552))) | (((~(v7975) & ~(v7979)) == 1) ? 0x1 : 0x0)) ^ (((((v7948 == 1) ? 0x1 : 0x0) & ((((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0) | (((v7706 == 1) ? 0x1 : 0x0) & v7682))) | (((~(v7912) & ~(v7916)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7896) ^ extract<7:0>(v7879)))))
  t197 = zext<?>(v8100)
  t198 = (v8101 << 0x3f)
  t199 = ((extract<0:0>((v7863 >> 0x3f)) == 0) ? v7863 : (v7863 & (v7863 - 0x8000000000000000)))
  t200 = (v8111 - v8113)
  t201 = (v8115 + v8103)
  t202 = (v8137 - v8113)
  t203 = (v8113 + v8133)
  t204 = (v8155 - v8147)
  t205 = (v8165 * v8167)
  t206 = (v8139 - v8169)
  t207 = (v8173 - v8133)
  t208 = (v8157 - v8169)
  t209 = (v8169 + v8147)
  t210 = (v8262 | v8131)
  t211 = (v8273 * v8254)
  t212 = (v8252 + v8275)
  t213 = (v8254 - v8275)
  t214 = (v8295 - v8279)
  t215 = (v8309 - v8279)
  t216 = (v8479 * v8264)
  t217 = (v8469 - v8487)
  t218 = (v8449 + v8491)
  t219 = (v8519 + v8511)
  t220 = (v8543 + v8535)
  t221 = (v8580 - v8426)
  t222 = (v8582 * v8592)
  t223 = (v8599 + v8426)
  t224 = (v8624 * v8592)
  t225 = (v8630 + v8626)
  t226 = (v8632 * v5607)
  t227 = (v8685 * v4091)
  t228 = (v8701 - v8687)
  t229 = (v8677 - v8687)
  t230 = (v8786 + v8778)
  t231 = (v8808 + v8487)
  t232 = (v8856 + v8848)
  t233 = (v8858 + v6731)
  t234 = (v9042 * v9040)
  t235 = (v9048 >> 0x20)
  t236 = (v9057 >> 0x3c)
  t237 = (v9050 >> (zext<64>(extract<7:0>(v9059)) & 0x3f))
  t238 = (v9066 ^ v9044)
  t239 = (v9075 * v9040)
  t240 = (v9082 ^ v9036)
  t241 = (v9038 << 0x30)
  t242 = (v9093 | v8932)
  t243 = (v9107 * v9086)
  t244 = -(v9109)
  t245 = (v9125 * v9086)
  t246 = (v9131 ^ v9036)
  t247 = (v9133 ^ v9127)
  t248 = (v9147 * v9086)
  t249 = (v9153 - v9149)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<63:56>(v3478)
  t335 = extract<55:48>(v3478)
  t336 = extract<47:40>(v3478)
  t337 = extract<39:32>(v3478)
  t338 = extract<31:24>(v3478)
  t339 = extract<23:16>(v3478)
  t340 = extract<15:8>(v3478)
  t341 = extract<63:56>(v3752)
  t342 = extract<55:48>(v3752)
  t343 = extract<47:40>(v3752)
  t344 = extract<39:32>(v3752)
  t345 = extract<31:24>(v3752)
  t346 = extract<23:16>(v3752)
  t347 = extract<15:8>(v3752)
  t348 = extract<63:56>(v3832)
  t349 = extract<55:48>(v3832)
  t350 = extract<47:40>(v3832)
  t351 = extract<39:32>(v3832)
  t352 = extract<31:24>(v3832)
  t353 = extract<23:16>(v3832)
  t354 = extract<15:8>(v3832)
  t355 = extract<63:56>(v3639)
  t356 = extract<55:48>(v3639)
  t357 = extract<47:40>(v3639)
  t358 = extract<39:32>(v3639)
  t359 = extract<31:24>(v3639)
  t360 = extract<23:16>(v3639)
  t361 = extract<15:8>(v3639)
  t362 = extract<63:56>(v3923)
  t363 = extract<55:48>(v3923)
  t364 = extract<47:40>(v3923)
  t365 = extract<39:32>(v3923)
  t366 = extract<31:24>(v3923)
  t367 = extract<23:16>(v3923)
  t368 = extract<15:8>(v3923)
  t369 = (extract<31:0>(v4004) & 0x1)
  t370 = extract<63:56>(v4091)
  t371 = extract<55:48>(v4091)
  t372 = extract<47:40>(v4091)
  t373 = extract<39:32>(v4091)
  t374 = extract<31:24>(v4090)
  t375 = extract<23:16>(v4090)
  t376 = extract<15:8>(v4090)
  t377 = extract<63:56>(v4163)
  t378 = extract<55:48>(v4163)
  t379 = extract<47:40>(v4163)
  t380 = extract<39:32>(v4163)
  t381 = extract<31:24>(v4163)
  t382 = extract<23:16>(v4163)
  t383 = extract<15:8>(v4163)
  t384 = extract<63:56>(v4626)
  t385 = extract<55:48>(v4626)
  t386 = extract<47:40>(v4626)
  t387 = extract<39:32>(v4626)
  t388 = extract<31:24>(v4626)
  t389 = extract<23:16>(v4626)
  t390 = extract<15:8>(v4626)
  t391 = extract<63:56>(v4649)
  t392 = extract<55:48>(v4649)
  t393 = extract<47:40>(v4649)
  t394 = extract<39:32>(v4649)
  t395 = extract<31:24>(v4649)
  t396 = extract<23:16>(v4649)
  t397 = extract<15:8>(v4649)
  t398 = extract<63:56>(v5542)
  t399 = extract<55:48>(v5542)
  t400 = extract<47:40>(v5542)
  t401 = extract<39:32>(v5542)
  t402 = extract<31:24>(v5542)
  t403 = extract<23:16>(v5542)
  t404 = extract<15:8>(v5542)
  t405 = extract<63:56>(v5555)
  t406 = extract<55:48>(v5555)
  t407 = extract<47:40>(v5555)
  t408 = extract<39:32>(v5555)
  t409 = extract<31:24>(v5555)
  t410 = extract<23:16>(v5555)
  t411 = extract<15:8>(v5555)
  t412 = extract<63:56>(v5568)
  t413 = extract<55:48>(v5568)
  t414 = extract<47:40>(v5568)
  t415 = extract<39:32>(v5568)
  t416 = extract<31:24>(v5568)
  t417 = extract<23:16>(v5568)
  t418 = extract<15:8>(v5568)
  t419 = extract<63:56>(v5581)
  t420 = extract<55:48>(v5581)
  t421 = extract<47:40>(v5581)
  t422 = extract<39:32>(v5581)
  t423 = extract<31:24>(v5581)
  t424 = extract<23:16>(v5581)
  t425 = extract<15:8>(v5581)
  t426 = extract<63:56>(v5594)
  t427 = extract<55:48>(v5594)
  t428 = extract<47:40>(v5594)
  t429 = extract<39:32>(v5594)
  t430 = extract<31:24>(v5594)
  t431 = extract<23:16>(v5594)
  t432 = extract<15:8>(v5594)
  t433 = extract<63:56>(v5607)
  t434 = extract<55:48>(v5607)
  t435 = extract<47:40>(v5607)
  t436 = extract<39:32>(v5607)
  t437 = extract<31:24>(v5607)
  t438 = extract<23:16>(v5607)
  t439 = extract<15:8>(v5607)
  t440 = extract<63:56>(v5620)
  t441 = extract<55:48>(v5620)
  t442 = extract<47:40>(v5620)
  t443 = extract<39:32>(v5620)
  t444 = extract<31:24>(v5620)
  t445 = extract<23:16>(v5620)
  t446 = extract<15:8>(v5620)
  t447 = (v6568 - v6575)
  t448 = extract<63:56>(v6731)
  t449 = extract<55:48>(v6731)
  t450 = extract<47:40>(v6731)
  t451 = extract<39:32>(v6731)
  t452 = extract<31:24>(v6731)
  t453 = extract<23:16>(v6731)
  t454 = extract<15:8>(v6731)
  t455 = extract<63:56>(v6958)
  t456 = extract<55:48>(v6958)
  t457 = extract<47:40>(v6958)
  t458 = extract<39:32>(v6958)
  t459 = extract<31:24>(v6958)
  t460 = extract<23:16>(v6958)
  t461 = extract<15:8>(v6958)
  t462 = extract<63:56>(v7133)
  t463 = extract<55:48>(v7133)
  t464 = extract<47:40>(v7133)
  t465 = extract<39:32>(v7133)
  t466 = extract<31:24>(v7133)
  t467 = extract<23:16>(v7133)
  t468 = extract<15:8>(v7133)
  t469 = (((v7205 == 0) ? 0x1 : 0x0) & 0x42)
  t470 = zext<?>(v7250)
  t471 = (v7251 & 0x1)
  t472 = extract<63:56>(v7273)
  t473 = extract<55:48>(v7273)
  t474 = extract<47:40>(v7273)
  t475 = extract<39:32>(v7273)
  t476 = extract<31:24>(v7273)
  t477 = extract<23:16>(v7273)
  t478 = extract<15:8>(v7273)
  t479 = (0x60 | extract<31:0>(v7335))
  t480 = (v7326 - v7319)
  t481 = ((0x60 + extract<31:0>(v7335)) + zext<?>(v7361))
  t482 = (v7326 - v7376)
  t483 = (v7367 - (v7351 + zext<?>(v7385)))
  t484 = extract<63:56>(v7407)
  t485 = extract<55:48>(v7407)
  t486 = extract<47:40>(v7407)
  t487 = extract<39:32>(v7407)
  t488 = extract<31:24>(v7407)
  t489 = extract<23:16>(v7407)
  t490 = extract<15:8>(v7407)
  t491 = extract<31:0>(v7294)
  t492 = (v7437 & 0x1fffff)
  t493 = extract<31:0>(v7496)
  t494 = -(v7461)
  t495 = (((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0)
  t496 = extract<31:0>(v7546)
  t497 = (v7503 + extract<31:0>(v7529))
  t498 = (v7555 - v7506)
  t499 = (v7566 - extract<31:0>(v7546))
  t500 = (v7555 & 0x1fffff)
  t501 = (v7575 & 0x1fffff)
  t502 = extract<31:0>(v7620)
  t503 = -(v7600)
  t504 = extract<31:0>(v7529)
  t505 = (extract<31:0>(v7496) + extract<31:0>(v7529))
  t506 = (v7685 & 0x1fffff)
  t507 = extract<31:0>(v7708)
  t508 = (v7710 & extract<31:0>(v7529))
  t509 = (v7713 | extract<31:0>(v7676))
  t510 = (v7608 - v7600)
  t511 = (v7506 + v7746)
  t512 = -(v7749)
  t513 = (v7758 & 0x1fffff)
  t514 = extract<31:0>(v7781)
  t515 = (v7792 & v7746)
  t516 = (v7795 | extract<31:0>(v7744))
  t517 = (v7650 + v7721)
  t518 = (v7811 & 0x1fffff)
  t519 = (v7811 - v7653)
  t520 = (v7830 - v7803)
  t521 = (0x1fffff & v7839)
  t522 = extract<31:0>(v7879)
  t523 = -(v7822)
  t524 = (v7721 + extract<31:0>(v7620))
  t525 = (v7934 & 0x1fffff)
  t526 = (v7848 - v7822)
  t527 = extract<63:56>(v7983)
  t528 = extract<55:48>(v7983)
  t529 = extract<47:40>(v7983)
  t530 = extract<39:32>(v7983)
  t531 = extract<31:24>(v7983)
  t532 = extract<23:16>(v7983)
  t533 = extract<15:8>(v7983)
  t534 = extract<63:56>(v7996)
  t535 = extract<55:48>(v7996)
  t536 = extract<47:40>(v7996)
  t537 = extract<39:32>(v7996)
  t538 = extract<31:24>(v7996)
  t539 = extract<23:16>(v7996)
  t540 = extract<15:8>(v7996)
  t541 = extract<63:56>(v8009)
  t542 = extract<55:48>(v8009)
  t543 = extract<47:40>(v8009)
  t544 = extract<39:32>(v8009)
  t545 = extract<31:24>(v8009)
  t546 = extract<23:16>(v8009)
  t547 = extract<15:8>(v8009)
  t548 = extract<63:56>(v8024)
  t549 = extract<55:48>(v8024)
  t550 = extract<47:40>(v8024)
  t551 = extract<39:32>(v8024)
  t552 = extract<31:24>(v8024)
  t553 = extract<23:16>(v8024)
  t554 = extract<15:8>(v8024)
  t555 = (v7803 + v7653)
  t556 = -(v8051)
  t557 = (v8060 & 0x1fffff)
  t558 = (((((v8074 == 1) ? 0x1 : 0x0) & ((((~(v7738) & ~(v7742)) == 1) ? 0x1 : 0x0) | (((v7779 == 1) ? 0x1 : 0x0) & v7552))) | (((~(v7975) & ~(v7979)) == 1) ? 0x1 : 0x0)) ^ (((((v7948 == 1) ? 0x1 : 0x0) & ((((~(v7670) & ~(v7674)) == 1) ? 0x1 : 0x0) | (((v7706 == 1) ? 0x1 : 0x0) & v7682))) | (((~(v7912) & ~(v7916)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7896) ^ extract<7:0>(v7879))))
  t559 = zext<?>(v8099)
  t560 = extract<63:56>(v8231)
  t561 = extract<55:48>(v8231)
  t562 = extract<47:40>(v8231)
  t563 = extract<39:32>(v8231)
  t564 = extract<31:24>(v8231)
  t565 = extract<23:16>(v8231)
  t566 = extract<15:8>(v8231)
  t567 = extract<63:56>(v8363)
  t568 = extract<55:48>(v8363)
  t569 = extract<47:40>(v8363)
  t570 = extract<39:32>(v8363)
  t571 = extract<31:24>(v8363)
  t572 = extract<23:16>(v8363)
  t573 = extract<15:8>(v8363)
  t574 = extract<63:56>(v8603)
  t575 = extract<55:48>(v8603)
  t576 = extract<47:40>(v8603)
  t577 = extract<39:32>(v8603)
  t578 = extract<31:24>(v8603)
  t579 = extract<23:16>(v8603)
  t580 = extract<15:8>(v8603)
  t581 = extract<63:56>(v8640)
  t582 = extract<55:48>(v8640)
  t583 = extract<47:40>(v8640)
  t584 = extract<39:32>(v8640)
  t585 = extract<31:24>(v8640)
  t586 = extract<23:16>(v8640)
  t587 = extract<15:8>(v8640)
  t588 = extract<63:56>(v8757)
  t589 = extract<55:48>(v8757)
  t590 = extract<47:40>(v8757)
  t591 = extract<39:32>(v8757)
  t592 = extract<31:24>(v8757)
  t593 = extract<23:16>(v8757)
  t594 = extract<15:8>(v8757)
  t595 = extract<63:56>(v8914)
  t596 = extract<55:48>(v8914)
  t597 = extract<47:40>(v8914)
  t598 = extract<39:32>(v8914)
  t599 = extract<31:24>(v8914)
  t600 = extract<23:16>(v8914)
  t601 = extract<15:8>(v8914)
  t602 = extract<63:56>(v8922)
  t603 = extract<55:48>(v8922)
  t604 = extract<47:40>(v8922)
  t605 = extract<39:32>(v8922)
  t606 = extract<31:24>(v8922)
  t607 = extract<23:16>(v8922)
  t608 = extract<15:8>(v8922)
  t609 = extract<63:56>(v8954)
  t610 = extract<55:48>(v8954)
  t611 = extract<47:40>(v8954)
  t612 = extract<39:32>(v8954)
  t613 = extract<31:24>(v8954)
  t614 = extract<23:16>(v8954)
  t615 = extract<15:8>(v8954)
  t616 = extract<63:56>(v8952)
  t617 = extract<55:48>(v8952)
  t618 = extract<47:40>(v8952)
  t619 = extract<39:32>(v8952)
  t620 = extract<31:24>(v8952)
  t621 = extract<23:16>(v8952)
  t622 = extract<15:8>(v8952)
  t623 = extract<7:0>(v9100)
  t624 = (0x2 * extract<7:0>(v9100))
  t625 = (0x3 * extract<7:0>(v9100))
  t626 = (0x4 * extract<7:0>(v9100))
  t627 = (0x5 * extract<7:0>(v9100))
  t628 = (0x6 * extract<7:0>(v9100))
  t629 = (0x7 * extract<7:0>(v9100))
  t630 = (0x8 * extract<7:0>(v9100))
  t631 = (0x9 * extract<7:0>(v9100))
  t632 = (0xa * extract<7:0>(v9100))
  t633 = (0xb * extract<7:0>(v9100))
  t634 = (0xc * extract<7:0>(v9100))
  t635 = (0xd * extract<7:0>(v9100))
  t636 = (0xe * extract<7:0>(v9100))
  t637 = (0xf * extract<7:0>(v9100))
  t638 = (0x10 * extract<7:0>(v9100))
  t639 = (0x11 * extract<7:0>(v9100))
  t640 = (0x12 * extract<7:0>(v9100))
  t641 = (0x13 * extract<7:0>(v9100))
  t642 = (0x14 * extract<7:0>(v9100))
  t643 = (0x15 * extract<7:0>(v9100))
  t644 = (0x16 * extract<7:0>(v9100))
  t645 = (0x17 * extract<7:0>(v9100))
  t646 = (0x18 * extract<7:0>(v9100))
  t647 = (0x19 * extract<7:0>(v9100))
  t648 = (0x1a * extract<7:0>(v9100))
  t649 = (0x1b * extract<7:0>(v9100))
  t650 = (0x1c * extract<7:0>(v9100))
  t651 = (0x1d * extract<7:0>(v9100))
  t652 = (0x1e * extract<7:0>(v9100))
  t653 = (0x1f * extract<7:0>(v9100))
  t654 = (0x20 * extract<7:0>(v9100))
  t655 = (0x21 * extract<7:0>(v9100))
  t656 = (0x22 * extract<7:0>(v9100))
  t657 = (0x23 * extract<7:0>(v9100))
  t658 = (0x24 * extract<7:0>(v9100))
  t659 = (0x25 * extract<7:0>(v9100))
  t660 = (0x26 * extract<7:0>(v9100))
  t661 = (0x27 * extract<7:0>(v9100))
  t662 = (0x28 * extract<7:0>(v9100))
  t663 = (0x29 * extract<7:0>(v9100))
  t664 = (0x2a * extract<7:0>(v9100))
  t665 = (0x2b * extract<7:0>(v9100))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14163dfa1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404eca58: mov rbp, rsp
    rbp = v2770;

    // 0x1404eca62: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1404eca6a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1404eca72: mov r11, r12
    r11 = v2673;

    // 0x1404ecaa5: mov rdi, rax
    rdi = v2838;

    // 0x1404ecab3: mov rax, r12
    rax = v2853;

    // 0x1404ecac1: mov r8, rax
    r8 = v2857;

    // 0x1404ecad4: mov r8, rcx
    r8 = v2899;

    // 0x1404ecad7: imul r8, rdi
    r8 = v2907;

    // 0x1404ecb25: mov rdi, rax
    rdi = v2944;

    // 0x1404ecb4b: mov rsi, r11
    rsi = v2796;

    // 0x1404ecb52: sub rcx, r10
    rcx = v3028;

    // 0x1404ecb59: add rdx, r10
    rdx = v3044;

    // 0x1404ecb5c: add rdx, rcx
    rdx = v3068;

    // 0x1404ecb74: mov rcx, r8
    rcx = v3054;

    // 0x1404ecb81: mov r10, r8
    r10 = v3054;

    // 0x1404ecba3: mov rax, qword ptr [r11 + 0xf0]
    rax = v2406;

    // 0x1404ecbb4: mov r11, rax
    r11 = v3183;

    // 0x1404ecbb7: xor r11, r10
    r11 = v3185;

    // 0x1404ecbbe: mov rcx, r11
    rcx = v3196;

    // 0x1404ecbc5: mov r9, r11
    r9 = v3196;

    // 0x1404ecbd6: mov r15, rbx
    r15 = v3232;

    // 0x1404ecbea: mov r10, rax
    r10 = v3183;

    // 0x1404ecbed: xor r10, r8
    r10 = v3252;

    // 0x1404ecbf4: mov rcx, r10
    rcx = v3263;

    // 0x1404ecbfb: mov r11, r10
    r11 = v3263;

    // 0x1404ecc02: shr r11, cl
    r11 = v3278;

    // 0x1404ecc19: mov r14, rax
    r14 = v3183;

    // 0x1404ecc1c: xor r14, rbx
    r14 = v3310;

    // 0x1404ecc23: mov rcx, r14
    rcx = v3321;

    // 0x1404ecc2a: mov r10, r14
    r10 = v3321;

    // 0x1404ecc55: mov rbx, rax
    rbx = v3183;

    // 0x1404ecc58: mov rdx, rax
    rdx = v3183;

    // 0x1404ecc62: xor rbx, r11
    rbx = v3378;

    // 0x1404ecc69: mov rcx, rbx
    rcx = v3402;

    // 0x1404ecc70: mov r14, rbx
    r14 = v3402;

    // 0x1404ecca2: mov rax, qword ptr [rsi + 0x158]
    rax = v2059;

    // 0x1404eccb4: sub rax, r15
    rax = t1;

    // 0x1404eccbb: add rax, r15
    rax = v3239;

    // 0x1404eccd4: mov r11, rdx
    r11 = v3382;

    // 0x1404eccd7: xor r11, r10
    r11 = v3549;

    // 0x1404eccde: mov rcx, r11
    rcx = v3560;

    // 0x1404ecce5: mov r14, r11
    r14 = v3560;

    // 0x1404ecd18: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x1404ecd29: mov r11, rax
    r11 = v3639;

    // 0x1404ecd2c: xor r11, r10
    r11 = t2;

    // 0x1404ecd2f: imul r11, r10
    r11 = t3;

    // 0x1404ecd33: mov rcx, r11
    rcx = v3652;

    // 0x1404ecd36: shr rcx, 0x3c
    rcx = t4;

    // 0x1404ecd3a: mov r9, r11
    r9 = v3652;

    // 0x1404ecd3d: shr r9, 0x20
    r9 = t5;

    // 0x1404ecd41: shr r9, cl
    r9 = t6;

    // 0x1404ecd4e: mov r14, rax
    r14 = v3639;

    // 0x1404ecd51: xor r14, rbx
    r14 = t7;

    // 0x1404ecd54: imul r14, rbx
    r14 = t8;

    // 0x1404ecd58: mov rcx, r14
    rcx = v3692;

    // 0x1404ecd5b: shr rcx, 0x3c
    rcx = t9;

    // 0x1404ecd5f: mov r15, r14
    r15 = v3692;

    // 0x1404ecd62: shr r15, 0x20
    r15 = t10;

    // 0x1404ecd66: shr r15, cl
    r15 = t11;

    // 0x1404ecd69: xor r9, r11
    r9 = t12;

    // 0x1404ecd6c: imul r9, r10
    r9 = t13;

    // 0x1404ecd70: xor r15, r14
    r15 = t14;

    // 0x1404ecd73: imul r15, rbx
    r15 = t15;

    // 0x1404ecd77: xor r15, r9
    r15 = t16;

    // 0x1404ecd84: xor rcx, r15
    rcx = t17;

    // 0x1404ecd87: mov r14, rcx
    r14 = v3752;

    // 0x1404ecd9b: mov r11, rax
    r11 = v3639;

    // 0x1404ecd9e: xor r11, r10
    r11 = t18;

    // 0x1404ecda1: imul r11, r10
    r11 = t19;

    // 0x1404ecda5: mov rcx, r11
    rcx = v3783;

    // 0x1404ecda8: shr rcx, 0x3c
    rcx = t20;

    // 0x1404ecdac: mov rbx, r11
    rbx = v3783;

    // 0x1404ecdaf: shr rbx, 0x20
    rbx = t21;

    // 0x1404ecdb3: shr rbx, cl
    rbx = t22;

    // 0x1404ecdb6: xor rbx, r11
    rbx = t23;

    // 0x1404ecdb9: imul rbx, r10
    rbx = t24;

    // 0x1404ecdbd: xor rbx, r9
    rbx = t25;

    // 0x1404ecdca: xor rdx, rbx
    rdx = t26;

    // 0x1404ecdde: mov r11, rax
    r11 = v3639;

    // 0x1404ecde1: mov r15, rax
    r15 = v3639;

    // 0x1404ecdeb: xor r11, r10
    r11 = t27;

    // 0x1404ecdee: imul r11, r10
    r11 = t28;

    // 0x1404ecdf2: mov rcx, r11
    rcx = v3874;

    // 0x1404ecdf5: shr rcx, 0x3c
    rcx = t29;

    // 0x1404ecdf9: mov rbx, r11
    rbx = v3874;

    // 0x1404ecdfc: shr rbx, 0x20
    rbx = t30;

    // 0x1404ece00: shr rbx, cl
    rbx = t31;

    // 0x1404ece03: xor rbx, r11
    rbx = t32;

    // 0x1404ece06: imul rbx, r10
    rbx = t33;

    // 0x1404ece0a: xor rbx, r9
    rbx = t34;

    // 0x1404ece17: xor rax, rbx
    rax = t35;

    // 0x1404ece1a: mov r11, rax
    r11 = v3923;

    // 0x1404ece28: mov rsi, qword ptr [rbp - 8]
    rsi = v2838;

    // 0x1404ece3f: sub r10, r8
    r10 = v3969;

    // 0x1404ece42: imul r10, rax
    r10 = v3971;

    // 0x1404ece46: or rdx, r14
    rdx = t36;

    // 0x1404ece4b: or rdx, r11
    rdx = t37;

    // 0x1404ece4e: sete al
    rax = t38;

    // 0x1404ece5b: mov rbx, r15
    rbx = v3854;

    // 0x1404ece5e: xor rbx, r11
    rbx = t39;

    // 0x1404ece61: imul rbx, r11
    rbx = t40;

    // 0x1404ece65: mov rcx, rbx
    rcx = v4017;

    // 0x1404ece68: shr rcx, 0x3c
    rcx = t41;

    // 0x1404ece6c: mov r14, rbx
    r14 = v4017;

    // 0x1404ece6f: shr r14, 0x20
    r14 = t42;

    // 0x1404ece73: shr r14, cl
    r14 = t43;

    // 0x1404ece76: xor r14, rbx
    r14 = t44;

    // 0x1404ece79: imul r14, r11
    r14 = t45;

    // 0x1404ece7d: xor r14, r9
    r14 = t46;

    // 0x1404ece80: add r10, r8
    r10 = v3979;

    // 0x1404ece83: sub r14, r10
    r14 = t47;

    // 0x1404ece90: add rdx, r14
    rdx = t48;

    // 0x1404ece93: and eax, esi
    rax = t49;

    // 0x1404ecea6: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3054;

    // 0x1404ecead: mov r11, rbx
    r11 = v4111;

    // 0x1404eceb7: mov rcx, r11
    rcx = v4122;

    // 0x1404ecebe: mov r9, r11
    r9 = v4122;

    // 0x1404ecec8: imul rdx, rax
    rdx = t50;

    // 0x1404ececc: add rdx, r10
    rdx = t51;

    // 0x1404ececf: mov r15, rdx
    r15 = v4155;

    // 0x1404ecee3: mov r11, rbx
    r11 = v4111;

    // 0x1404eceed: mov rcx, r11
    rcx = v4187;

    // 0x1404ecef4: mov r8, r11
    r8 = v4187;

    // 0x1404ecf12: mov r14, rbx
    r14 = v4111;

    // 0x1404ecf1c: mov rcx, rbx
    rcx = v4245;

    // 0x1404ecf23: mov r10, rbx
    r10 = v4245;

    // 0x1404ecf55: mov r11, r14
    r11 = v4236;

    // 0x1404ecf5f: mov rcx, r11
    rcx = v4323;

    // 0x1404ecf66: mov rbx, r11
    rbx = v4323;

    // 0x1404ecf7d: mov rsi, rax
    rsi = v4354;

    // 0x1404ecf9e: mov r9, rax
    r9 = v4394;

    // 0x1404ecfa8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2944;

    // 0x1404ecfbb: sub r10, r15
    r10 = t52;

    // 0x1404ecfcc: mov rbx, r10
    rbx = v4448;

    // 0x1404ecfcf: mov rcx, rsi
    rcx = v4361;

    // 0x1404ecfe7: mov r10, r14
    r10 = v4236;

    // 0x1404ecff1: mov rcx, r10
    rcx = v4490;

    // 0x1404ecff8: mov r11, r10
    r11 = v4490;

    // 0x1404ecfff: shr r11, cl
    r11 = v4505;

    // 0x1404ed013: sub r11, r15
    r11 = t53;

    // 0x1404ed01d: sub r11, rbx
    r11 = v4548;

    // 0x1404ed02a: add rcx, r11
    rcx = t54;

    // 0x1404ed03e: add rcx, rbx
    rcx = v4452;

    // 0x1404ed041: add rcx, r15
    rcx = v4163;

    // 0x1404ed048: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3052;

    // 0x1404ed04c: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x1404ed04f: add rax, rcx
    rax = t55;

    // 0x1404ed06e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3130;

    // 0x1404ed080: mov r15, r8
    r15 = v4704;

    // 0x1404ed097: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x1404ed09e: mov r9, r12
    r9 = v2853;

    // 0x1404ed0a4: mov rcx, r12
    rcx = v4737;

    // 0x1404ed0b7: mov r10, qword ptr [rbp - 8]
    r10 = v2838;

    // 0x1404ed0bb: imul r8, r10
    r8 = v4757;

    // 0x1404ed0ea: mov rbx, r13
    rbx = v2794;

    // 0x1404ed0fd: imul r8, r10
    r8 = v4839;

    // 0x1404ed11a: mov r13, rdx
    r13 = v4414;

    // 0x1404ed121: add rdi, rcx
    rdi = v4885;

    // 0x1404ed135: mov rdi, rax
    rdi = v4733;

    // 0x1404ed138: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x1404ed15f: imul r11, r10
    r11 = v4966;

    // 0x1404ed166: mov rax, qword ptr [rbp - 0x28]
    rax = v2857;

    // 0x1404ed18e: sub rsi, rcx
    rsi = v5019;

    // 0x1404ed1a1: add r11, rcx
    r11 = v5045;

    // 0x1404ed1a4: mov rax, qword ptr [rbp - 0x20]
    rax = v3015;

    // 0x1404ed1ac: add r11, rdi
    r11 = v5053;

    // 0x1404ed1d9: imul r14, r10
    r14 = v5103;

    // 0x1404ed211: sub rcx, rsi
    rcx = v5163;

    // 0x1404ed224: add r14, rsi
    r14 = v5189;

    // 0x1404ed22b: add r14, rdi
    r14 = v5197;

    // 0x1404ed269: imul r9, r10
    r9 = v5275;

    // 0x1404ed274: imul rdx, r10
    rdx = v5267;

    // 0x1404ed27f: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3183;

    // 0x1404ed286: mov rsi, r8
    rsi = v5313;

    // 0x1404ed297: mov rax, rsi
    rax = v5317;

    // 0x1404ed29d: mov rdi, rax
    rdi = v5328;

    // 0x1404ed2a0: mov rcx, rdx
    rcx = v5329;

    // 0x1404ed2c9: mov rax, r8
    rax = v5313;

    // 0x1404ed2dc: mov r10, rdx
    r10 = v5388;

    // 0x1404ed2df: mov rsi, rax
    rsi = v5387;

    // 0x1404ed2e2: add rsi, rdi
    rsi = v5333;

    // 0x1404ed310: mov rdi, rsi
    rdi = v5396;

    // 0x1404ed317: mov r9, qword ptr [rbp - 0x30]
    r9 = v3052;

    // 0x1404ed322: mov rdx, rsi
    rdx = v5396;

    // 0x1404ed337: mov r12, qword ptr [r9 + 8]
    r12 = v2048;

    // 0x1404ed342: mov r12, qword ptr [r9 + 0x30]
    r12 = v2050;

    // 0x1404ed34a: mov r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x1404ed355: mov r13, qword ptr [r9 + 0xe8]
    r13 = v2051;

    // 0x1404ed363: mov r13, qword ptr [r9 + 0x100]
    r13 = v2055;

    // 0x1404ed371: mov r12, qword ptr [r9 + 0x150]
    r12 = v2403;

    // 0x1404ed37c: mov r13, qword ptr [r9 + 0x170]
    r13 = v2049;

    // 0x1404ed394: mov r13, qword ptr [rbp - 0x48]
    r13 = v3076;

    // 0x1404ed398: mov r12, qword ptr [rbp - 0x38]
    r12 = v3514;

    // 0x1404ed3bc: mov rax, rsi
    rax = v5396;

    // 0x1404ed3f8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4704;

    // 0x1404ed3ff: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5283;

    // 0x1404ed41d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4790;

    // 0x1404ed42f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4899;

    // 0x1404ed45e: mov r8, qword ptr [rbp - 0x108]
    r8 = v5219;

    // 0x1404ed489: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3183;

    // 0x1404ed490: mov rcx, rdi
    rcx = v5955;

    // 0x1404ed4a1: mov rax, rcx
    rax = v5959;

    // 0x1404ed4a7: mov rsi, rax
    rsi = v5970;

    // 0x1404ed4b2: mov rax, rdi
    rax = v5955;

    // 0x1404ed4cf: add rax, rsi
    rax = v5975;

    // 0x1404ed4f0: add rcx, rax
    rcx = v6038;

    // 0x1404ed500: add rdi, rdi
    rdi = v6050;

    // 0x1404ed503: mov rsi, rcx
    rsi = v6040;

    // 0x1404ed506: sub rcx, rdi
    rcx = v6040;

    // 0x1404ed509: mov rdi, rax
    rdi = v6007;

    // 0x1404ed515: mov rdi, rax
    rdi = v6007;

    // 0x1404ed553: sub rbx, r10
    rbx = v6202;

    // 0x1404ed556: add r10, r8
    r10 = v5931;

    // 0x1404ed566: mov r11, qword ptr [rbp - 0x20]
    r11 = v3015;

    // 0x1404ed56e: add rax, rbx
    rax = v6228;

    // 0x1404ed589: mov r9, qword ptr [rbp - 0x50]
    r9 = v5607;

    // 0x1404ed58d: mov rsi, r9
    rsi = v6265;

    // 0x1404ed590: xor rsi, rdx
    rsi = t56;

    // 0x1404ed593: imul rsi, rdx
    rsi = t57;

    // 0x1404ed597: mov rcx, rsi
    rcx = v6276;

    // 0x1404ed59a: shr rcx, 0x3c
    rcx = t58;

    // 0x1404ed59e: mov rax, rsi
    rax = v6276;

    // 0x1404ed5a1: shr rax, 0x20
    rax = t59;

    // 0x1404ed5a5: shr rax, cl
    rax = t60;

    // 0x1404ed5b2: sub rdi, qword ptr [rbp - 0x58]
    rdi = t61;

    // 0x1404ed5b6: xor rax, rsi
    rax = t62;

    // 0x1404ed5b9: imul rax, rdx
    rax = t63;

    // 0x1404ed5c7: mov r8, r9
    r8 = v6265;

    // 0x1404ed5ca: xor r8, rsi
    r8 = t64;

    // 0x1404ed5cd: imul r8, rsi
    r8 = t65;

    // 0x1404ed5d1: mov rcx, r8
    rcx = v6337;

    // 0x1404ed5d4: shr rcx, 0x3c
    rcx = t66;

    // 0x1404ed5d8: mov rdx, r8
    rdx = v6337;

    // 0x1404ed5db: shr rdx, 0x20
    rdx = t67;

    // 0x1404ed5df: shr rdx, cl
    rdx = t68;

    // 0x1404ed5e2: xor rdx, r8
    rdx = t69;

    // 0x1404ed5e5: imul rdx, rsi
    rdx = t70;

    // 0x1404ed5e9: xor rdx, rax
    rdx = t71;

    // 0x1404ed5f6: mov r8, r9
    r8 = v6265;

    // 0x1404ed5f9: mov r14, r9
    r14 = v6265;

    // 0x1404ed5fc: xor r8, rsi
    r8 = t72;

    // 0x1404ed5ff: imul r8, rsi
    r8 = t73;

    // 0x1404ed603: mov rcx, r8
    rcx = v6397;

    // 0x1404ed606: shr rcx, 0x3c
    rcx = t74;

    // 0x1404ed60a: mov r9, r8
    r9 = v6397;

    // 0x1404ed60d: shr r9, 0x20
    r9 = t75;

    // 0x1404ed611: shr r9, cl
    r9 = t76;

    // 0x1404ed61e: xor rcx, rdx
    rcx = t77;

    // 0x1404ed621: xor r9, r8
    r9 = t78;

    // 0x1404ed624: imul r9, rsi
    r9 = t79;

    // 0x1404ed628: xor r9, rax
    r9 = t80;

    // 0x1404ed635: xor rdx, r9
    rdx = t81;

    // 0x1404ed638: mov r10, qword ptr [rbp - 0x110]
    r10 = v4827;

    // 0x1404ed646: mov r8, r11
    r8 = v6236;

    // 0x1404ed65b: or rdx, rcx
    rdx = t82;

    // 0x1404ed65e: sete dl
    rdx = t83;

    // 0x1404ed661: and dl, r8b
    rdx = t84;

    // 0x1404ed66e: mov r8, r14
    r8 = v6388;

    // 0x1404ed671: xor r8, rsi
    r8 = t85;

    // 0x1404ed674: imul r8, rsi
    r8 = t86;

    // 0x1404ed678: mov rcx, r8
    rcx = v6528;

    // 0x1404ed67b: shr rcx, 0x3c
    rcx = t87;

    // 0x1404ed67f: mov r9, r8
    r9 = v6528;

    // 0x1404ed682: shr r9, 0x20
    r9 = t88;

    // 0x1404ed686: shr r9, cl
    r9 = t89;

    // 0x1404ed689: xor r9, r8
    r9 = t90;

    // 0x1404ed68c: imul r9, rsi
    r9 = t91;

    // 0x1404ed690: xor r9, rax
    r9 = t92;

    // 0x1404ed6a6: sete r15b
    r15 = t93;

    // 0x1404ed6ba: mov rsi, r14
    rsi = v6388;

    // 0x1404ed6bd: xor rsi, rdx
    rsi = t94;

    // 0x1404ed6c0: imul rsi, rdx
    rsi = t95;

    // 0x1404ed6c4: mov rcx, rsi
    rcx = v6609;

    // 0x1404ed6c7: shr rcx, 0x3c
    rcx = t96;

    // 0x1404ed6cb: mov r8, rsi
    r8 = v6609;

    // 0x1404ed6ce: shr r8, 0x20
    r8 = t97;

    // 0x1404ed6d2: shr r8, cl
    r8 = t98;

    // 0x1404ed6d5: xor r8, rsi
    r8 = t99;

    // 0x1404ed6d8: imul r8, rdx
    r8 = t100;

    // 0x1404ed6dc: xor r8, rax
    r8 = t101;

    // 0x1404ed6df: sub r8, qword ptr [rbp - 0x120]
    r8 = t102;

    // 0x1404ed6e6: sub r8, qword ptr [rbp - 0x128]
    r8 = v6656;

    // 0x1404ed6ed: sub r8, qword ptr [rbp - 0x60]
    r8 = v6664;

    // 0x1404ed6f1: sub r8, rdi
    r8 = v6672;

    // 0x1404ed6fe: add rax, r8
    rax = t103;

    // 0x1404ed701: add rdi, qword ptr [rbp - 0x68]
    rdi = v4649;

    // 0x1404ed70f: add rcx, rdi
    rcx = t104;

    // 0x1404ed71a: add rcx, rax
    rcx = v6708;

    // 0x1404ed72b: mov rdx, r10
    rdx = v6462;

    // 0x1404ed733: mov rsi, r10
    rsi = v6462;

    // 0x1404ed73c: mov rdx, r13
    rdx = v5844;

    // 0x1404ed74a: mov rsi, qword ptr [rbp - 8]
    rsi = v5850;

    // 0x1404ed751: sub rsi, rdx
    rsi = v6808;

    // 0x1404ed754: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3951;

    // 0x1404ed75f: add rsi, rdx
    rsi = v6782;

    // 0x1404ed762: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5542;

    // 0x1404ed769: sub rcx, rsi
    rcx = v6837;

    // 0x1404ed76c: mov rax, rcx
    rax = v6839;

    // 0x1404ed76f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4091;

    // 0x1404ed776: imul rax, r10
    rax = t105;

    // 0x1404ed77a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5568;

    // 0x1404ed781: sub rdx, rsi
    rdx = v6855;

    // 0x1404ed784: sub rdx, rax
    rdx = t106;

    // 0x1404ed787: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4435;

    // 0x1404ed792: lea rdi, [rax + rdx]
    rdi = v6851;

    // 0x1404ed796: sub rcx, rdi
    rcx = t107;

    // 0x1404ed799: add rdi, rsi
    rdi = v6879;

    // 0x1404ed79c: mov r8, qword ptr [rbp - 0x38]
    r8 = v6025;

    // 0x1404ed7a0: mov r11, r8
    r11 = v6897;

    // 0x1404ed7a3: sub r11, rsi
    r11 = v6899;

    // 0x1404ed7a6: sub r11, rax
    r11 = t108;

    // 0x1404ed7a9: sub r11, rdx
    r11 = v6909;

    // 0x1404ed7ac: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4585;

    // 0x1404ed7b7: add rdi, rcx
    rdi = v6889;

    // 0x1404ed7ba: sub r11, rcx
    r11 = v6917;

    // 0x1404ed7bd: or r15, qword ptr [rbp - 0x48]
    r15 = v6484;

    // 0x1404ed7c5: add r11, rdi
    r11 = v6931;

    // 0x1404ed7dd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3478;

    // 0x1404ed7e1: sub rcx, r8
    rcx = v6998;

    // 0x1404ed7e4: imul rcx, r9
    rcx = v7000;

    // 0x1404ed7e8: mov rax, rdx
    rax = v6979;

    // 0x1404ed7eb: sub rax, r8
    rax = v7012;

    // 0x1404ed7ee: sub rax, rcx
    rax = t109;

    // 0x1404ed7f1: add rcx, r8
    rcx = v7008;

    // 0x1404ed7f4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5555;

    // 0x1404ed7f8: sub rdi, rcx
    rdi = t110;

    // 0x1404ed7fb: mov rdx, rdi
    rdx = v7040;

    // 0x1404ed7fe: imul rdx, r10
    rdx = t111;

    // 0x1404ed802: add rcx, rdx
    rcx = t112;

    // 0x1404ed805: sub rax, rdx
    rax = t113;

    // 0x1404ed808: sub rdi, rdx
    rdi = t114;

    // 0x1404ed80f: add rcx, rax
    rcx = v7054;

    // 0x1404ed812: sub rdi, rax
    rdi = v7070;

    // 0x1404ed819: mov rax, r15
    rax = v6947;

    // 0x1404ed81c: or rax, rsi
    rax = v6925;

    // 0x1404ed827: add rdi, rcx
    rdi = v7082;

    // 0x1404ed82e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3923;

    // 0x1404ed832: or rcx, qword ptr [rbp - 0x88]
    rcx = t115;

    // 0x1404ed845: mov dl, byte ptr [rbp - 0xc]
    rdx = t116;

    // 0x1404ed84e: mov rax, r8
    rax = v6897;

    // 0x1404ed851: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3639;

    // 0x1404ed858: sub rax, rdi
    rax = t117;

    // 0x1404ed85b: or rcx, qword ptr [rbp - 0x90]
    rcx = t118;

    // 0x1404ed862: setne cl
    rcx = t119;

    // 0x1404ed865: mov r8, qword ptr [rbp - 0x138]
    r8 = v4394;

    // 0x1404ed873: or cl, dl
    rcx = t119;

    // 0x1404ed875: and cl, r12b
    rcx = t120;

    // 0x1404ed87f: setne dl
    rdx = t121;

    // 0x1404ed882: or dl, sil
    rdx = t121;

    // 0x1404ed888: movzx ecx, cl
    rcx = t122;

    // 0x1404ed88b: and ecx, edx
    rcx = t123;

    // 0x1404ed88d: or rcx, r15
    rcx = v7255;

    // 0x1404ed890: imul rcx, rax
    rcx = t124;

    // 0x1404ed894: add rcx, rdi
    rcx = t125;

    // 0x1404ed89e: mov rax, r13
    rax = v5844;

    // 0x1404ed8a1: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5568;

    // 0x1404ed8a8: or rax, r14
    rax = t126;

    // 0x1404ed8ab: lea rcx, [r14 + r13]
    rcx = t127;

    // 0x1404ed8af: mov rdx, rcx
    rdx = v7303;

    // 0x1404ed8b2: sub rcx, rax
    rcx = t128;

    // 0x1404ed8b5: mov rax, r13
    rax = v5844;

    // 0x1404ed8c5: and rdx, r8
    rdx = t129;

    // 0x1404ed8c8: mov rsi, r14
    rsi = v7294;

    // 0x1404ed8cb: shr rsi, 0x28
    rsi = t130;

    // 0x1404ed8d6: or edi, esi
    rdi = t131;

    // 0x1404ed8db: adc r13d, esi
    r13 = t132;

    // 0x1404ed8de: and rcx, r8
    rcx = t133;

    // 0x1404ed8e4: sbb r13d, edi
    r13 = t134;

    // 0x1404ed8e7: shl r13, 0x28
    r13 = t135;

    // 0x1404ed8eb: or r13, rcx
    r13 = t136;

    // 0x1404ed8f5: mov r10, qword ptr [rbp - 8]
    r10 = v5850;

    // 0x1404ed8fc: or eax, r14d
    rax = t137;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    rsi = t138;

    // 0x1404ed903: mov ebx, esi
    rbx = t138;

    // 0x1404ed913: and ebx, r15d
    rbx = t139;

    // 0x1404ed919: mov rcx, r10
    rcx = v7425;

    // 0x1404ed925: mov rdx, r14
    rdx = v7294;

    // 0x1404ed928: shr rdx, 0x15
    rdx = t140;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    r8 = t141;

    // 0x1404ed930: or ecx, edx
    rcx = t142;

    // 0x1404ed937: seta r13b
    r13 = t143;

    // 0x1404ed93f: seta al
    rax = t144;

    // 0x1404ed945: add r8d, r13d
    r8 = t145;

    // 0x1404ed948: mov r9d, r8d
    r9 = t145;

    // 0x1404ed94b: sub r8d, ecx
    r8 = t146;

    // 0x1404ed94e: sub r8d, eax
    r8 = t147;

    // 0x1404ed951: mov eax, r8d
    rax = t147;

    // 0x1404ed954: shl r8, 0x15
    r8 = t148;

    // 0x1404ed958: or rsi, r8
    rsi = v7586;

    // 0x1404ed95b: and r9d, r15d
    r9 = t149;

    // 0x1404ed95e: and eax, r15d
    rax = t150;

    // 0x1404ed961: mov r8d, eax
    r8 = t150;

    // 0x1404ed964: mov r12, r14
    r12 = v7294;

    // 0x1404ed967: shr r12, 0x2a
    r12 = t151;

    // 0x1404ed97b: lea eax, [r10 + r12]
    rax = t152;

    // 0x1404ed97f: or r10d, r12d
    r10 = t153;

    // 0x1404ed988: seta r11b
    r11 = t154;

    // 0x1404ed990: add edx, r13d
    rdx = t155;

    // 0x1404ed99b: sete bl
    rbx = t156;

    // 0x1404ed99e: mov edi, ebx
    rdi = t157;

    // 0x1404ed9a0: and edi, r13d
    rdi = t158;

    // 0x1404ed9a3: or edi, r11d
    rdi = t159;

    // 0x1404ed9ac: seta r13b
    r13 = t160;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    r9 = t161;

    // 0x1404ed9b4: add ecx, r9d
    rcx = t162;

    // 0x1404ed9b7: neg ecx
    rcx = t163;

    // 0x1404ed9c2: sete r8b
    r8 = t164;

    // 0x1404ed9d0: and rdx, rsi
    rdx = t165;

    // 0x1404ed9d3: mov esi, r8d
    rsi = t166;

    // 0x1404ed9d6: and esi, r9d
    rsi = t167;

    // 0x1404ed9d9: or esi, r13d
    rsi = t168;

    // 0x1404ed9dc: add eax, edi
    rax = t169;

    // 0x1404ed9de: mov r9d, eax
    r9 = t169;

    // 0x1404ed9e1: and r9d, r15d
    r9 = t170;

    // 0x1404ed9e4: sub eax, r10d
    rax = t171;

    // 0x1404ed9e7: sub eax, esi
    rax = t172;

    // 0x1404ed9e9: and r15d, eax
    r15 = t173;

    // 0x1404ed9ec: shl rax, 0x2a
    rax = t174;

    // 0x1404ed9f0: or rdx, rax
    rdx = t175;

    // 0x1404ed9f3: mov rax, qword ptr [rbp - 8]
    rax = v5850;

    // 0x1404ed9fb: shr r14, 0x3f
    r14 = t176;

    // 0x1404ed9ff: mov ecx, r14d
    rcx = t177;

    // 0x1404eda02: xor cl, al
    rcx = t178;

    // 0x1404eda04: or r14b, al
    r14 = v7879;

    // 0x1404eda07: xor r14b, cl
    r14 = t179;

    // 0x1404eda11: seta cl
    rcx = t180;

    // 0x1404eda14: and bl, byte ptr [rbp - 0x80]
    rbx = t181;

    // 0x1404eda17: or r11b, bl
    r11 = t182;

    // 0x1404eda1a: add edi, r12d
    rdi = t183;

    // 0x1404eda23: sete al
    rax = t184;

    // 0x1404eda26: and al, r11b
    rax = t185;

    // 0x1404eda29: or al, cl
    rax = t186;

    // 0x1404eda2b: xor al, r14b
    rax = t187;

    // 0x1404eda31: mov r12, qword ptr [rbp - 0x30]
    r12 = v3052;

    // 0x1404eda35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6731;

    // 0x1404eda3d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6958;

    // 0x1404eda46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7133;

    // 0x1404eda4f: seta cl
    rcx = t188;

    // 0x1404eda52: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7273;

    // 0x1404eda61: and r8b, byte ptr [rbp - 0xc]
    r8 = t189;

    // 0x1404eda65: or r13b, r8b
    r13 = t190;

    // 0x1404eda68: add esi, r10d
    rsi = t191;

    // 0x1404eda6b: neg esi
    rsi = t192;

    // 0x1404eda73: sete bl
    rbx = t193;

    // 0x1404eda76: and bl, r13b
    rbx = t194;

    // 0x1404eda79: or bl, cl
    rbx = t195;

    // 0x1404eda7b: xor bl, al
    rbx = t196;

    // 0x1404eda7d: movzx eax, bl
    rax = t197;

    // 0x1404eda80: shl rax, 0x3f
    rax = t198;

    // 0x1404eda84: btr rdx, 0x3f
    rdx = t199;

    // 0x1404eda89: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7407;

    // 0x1404eda90: sub rdx, rcx
    rdx = t200;

    // 0x1404eda93: add rdx, rax
    rdx = t201;

    // 0x1404eda96: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3951;

    // 0x1404eda9d: imul rdx, r13
    rdx = v8123;

    // 0x1404edaa1: mov rax, qword ptr [rbp - 0x18]
    rax = v6979;

    // 0x1404edaa5: sub rax, rcx
    rax = t202;

    // 0x1404edaa8: add rcx, rdx
    rcx = t203;

    // 0x1404edaab: mov r8, qword ptr [rbp - 0x130]
    r8 = v5581;

    // 0x1404edab2: sub r8, rcx
    r8 = t204;

    // 0x1404edab5: mov rsi, r8
    rsi = v8157;

    // 0x1404edab8: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4091;

    // 0x1404edabf: imul rsi, rdi
    rsi = t205;

    // 0x1404edac3: sub rax, rsi
    rax = t206;

    // 0x1404edac6: sub rax, rdx
    rax = t207;

    // 0x1404edac9: sub r8, rsi
    r8 = t208;

    // 0x1404edacc: add rsi, rcx
    rsi = t209;

    // 0x1404edacf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4435;

    // 0x1404edada: sub r8, rax
    r8 = v8189;

    // 0x1404edadd: add rsi, rax
    rsi = v8197;

    // 0x1404edae5: add rsi, r8
    rsi = v8219;

    // 0x1404edaf0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3183;

    // 0x1404edaf7: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3239;

    // 0x1404edb01: mov r10, rdi
    r10 = v8167;

    // 0x1404edb04: mov r9, rdi
    r9 = v8167;

    // 0x1404edb07: or r10, r13
    r10 = t210;

    // 0x1404edb0a: mov rax, r10
    rax = v8266;

    // 0x1404edb0d: imul rax, rcx
    rax = t211;

    // 0x1404edb11: add rdx, rax
    rdx = t212;

    // 0x1404edb14: sub rcx, rax
    rcx = t213;

    // 0x1404edb17: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5903;

    // 0x1404edb1b: sub rsi, rdx
    rsi = t214;

    // 0x1404edb22: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6184;

    // 0x1404edb26: sub rdi, rdx
    rdi = t215;

    // 0x1404edb29: lea rax, [rdx + rsi]
    rax = v8279;

    // 0x1404edb2d: sub rcx, rsi
    rcx = v8287;

    // 0x1404edb30: sub rdi, rsi
    rdi = v8311;

    // 0x1404edb33: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4585;

    // 0x1404edb3e: add rax, rcx
    rax = v8319;

    // 0x1404edb41: sub rdi, rcx
    rdi = v8329;

    // 0x1404edb49: add rdi, rax
    rdi = v8343;

    // 0x1404edb54: mov rax, qword ptr [rbp - 0xd0]
    rax = v3054;

    // 0x1404edb75: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3130;

    // 0x1404edb98: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3621;

    // 0x1404edbbb: add r15, r14
    r15 = v8455;

    // 0x1404edbbe: imul r15, r13
    r15 = v8457;

    // 0x1404edbd2: imul rsi, r9
    rsi = t216;

    // 0x1404edbd6: sub r14, rsi
    r14 = t217;

    // 0x1404edbd9: add rcx, r14
    rcx = t218;

    // 0x1404edbe0: sub r14, rcx
    r14 = v8491;

    // 0x1404edbed: add rdi, r14
    rdi = t219;

    // 0x1404edbf0: mov rax, r8
    rax = v8337;

    // 0x1404edbf7: sub r14, rdi
    r14 = v8511;

    // 0x1404edc04: add r8, r14
    r8 = t220;

    // 0x1404edc07: mov r9, qword ptr [rbp - 0x48]
    r9 = v6484;

    // 0x1404edc0f: or r9, rbx
    r9 = v8205;

    // 0x1404edc12: or r9, rax
    r9 = v8529;

    // 0x1404edc15: or r9, r10
    r9 = v8266;

    // 0x1404edc18: mov r10, qword ptr [rbp - 0x158]
    r10 = v5594;

    // 0x1404edc1f: sub r10, r11
    r10 = t221;

    // 0x1404edc22: mov r12, qword ptr [rbp - 0x58]
    r12 = v6591;

    // 0x1404edc26: or r9, r12
    r9 = v8573;

    // 0x1404edc29: imul r10, r9
    r10 = t222;

    // 0x1404edc2d: add r10, r11
    r10 = t223;

    // 0x1404edc30: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1404edc45: imul r10, r9
    r10 = t224;

    // 0x1404edc53: add r9, r10
    r9 = t225;

    // 0x1404edc56: imul r9, qword ptr [rbp - 0x50]
    r9 = t226;

    // 0x1404edc62: mov r10, qword ptr [rbp - 0x38]
    r10 = v6025;

    // 0x1404edc66: mov rbx, qword ptr [rbp - 8]
    rbx = v5850;

    // 0x1404edc6a: sub r10, rbx
    r10 = v8655;

    // 0x1404edc75: mov r13, r10
    r13 = v8667;

    // 0x1404edc78: mov r11, qword ptr [rbp - 0x160]
    r11 = v5620;

    // 0x1404edc7f: sub r11, r9
    r11 = v8675;

    // 0x1404edc82: mov r10, r11
    r10 = v8677;

    // 0x1404edc85: imul r10, qword ptr [rbp - 0xb0]
    r10 = t227;

    // 0x1404edc8d: mov rax, qword ptr [rbp - 0x18]
    rax = v6979;

    // 0x1404edc91: sub rax, rbx
    rax = v8691;

    // 0x1404edc94: sub rax, r13
    rax = v8693;

    // 0x1404edc97: sub rax, r10
    rax = t228;

    // 0x1404edca2: add r9, r10
    r9 = v8687;

    // 0x1404edca5: sub r11, r10
    r11 = t229;

    // 0x1404edca8: add r9, rax
    r9 = v8721;

    // 0x1404edcab: sub r11, rax
    r11 = v8729;

    // 0x1404edcb3: add r11, r9
    r11 = v8737;

    // 0x1404edcb6: mov rax, qword ptr [rbp - 0x30]
    rax = v3052;

    // 0x1404edcc1: sub r14, r8
    r14 = v8535;

    // 0x1404edcce: add r9, r14
    r9 = t230;

    // 0x1404edcd5: add rdx, qword ptr [rbp - 0xe0]
    rdx = v4733;

    // 0x1404edcdf: add rdx, rsi
    rdx = t231;

    // 0x1404edce2: add rdx, rcx
    rdx = v8816;

    // 0x1404edce5: add rdx, rdi
    rdx = v8824;

    // 0x1404edce8: add rdx, r8
    rdx = v8832;

    // 0x1404edceb: add rdx, r9
    rdx = v8840;

    // 0x1404edcf8: add rcx, rdx
    rcx = t232;

    // 0x1404edcfb: add rcx, qword ptr [rbp - 0x20]
    rcx = t233;

    // 0x1404edcff: mov r12, rax
    r12 = v8765;

    // 0x1404edd09: pop rbp
    rbp = v2057;

    // 0x140491b3e: mov rsp, r12
    rsp = v8874;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7996;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8009;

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
    rsi = v8024;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8231;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8363;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8603;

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
    rbx = v8640;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8757;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8908;

    // 0x14014ff7b: mov rax, rcx
    rax = v8902;

    // 0x14014ff88: mov r10, rsi
    r10 = v9036;

    // 0x14014ff8b: imul r10, r8
    r10 = t234;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9044;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t235;

    // 0x14014ff96: mov rcx, r10
    rcx = v9044;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t236;

    // 0x14014ff9d: shr rbx, cl
    rbx = t237;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8958;

    // 0x14014ffa3: xor rbx, r10
    rbx = t238;

    // 0x14014ffa6: imul rbx, r8
    rbx = t239;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t240;

    // 0x14014ffad: shl rax, 0x30
    rax = t241;

    // 0x14014ffb1: or rax, r9
    rax = t242;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t243;

    // 0x14014ffc9: neg rcx
    rcx = t244;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t245;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t246;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t247;

    // 0x14014fff8: imul rdx, rbx
    rdx = t248;

    // 0x140150003: sub r9, rdx
    r9 = t249;

    // 0x140150006: mov rdx, rax
    rdx = v9100;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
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

    // 0x140420869: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14163dfb2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14163dfc3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404eca57: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404eca8c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1bf3c4a0102fe93;

    // 0x1404eca9f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1bf3c4a0102fe94;

    // 0x1404ecaa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2838;

    // 0x1404ecab9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x1404ecabd: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1404ecae5: cmp r13, r9
    *(bytes<0>*)<sym> = 0xc3794409a7514d35;

    // 0x1404ecafb: cmp r13, r9
    *(bytes<0>*)<sym> = 0xc3794409a7514d36;

    // 0x1404ecb28: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2944;

    // 0x1404ecb38: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4e4c734dd555b41e;

    // 0x1404ecb3e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3015;

    // 0x1404ecb5f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3076;

    // 0x1404ecb6d: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x1404ecb7a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3110;

    // 0x1404ecb88: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3130;

    // 0x1404ecb9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1404ecc5b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3183;

    // 0x1404ecc9e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x1404ecca9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t334;
    *(uint8_t*)0x7fff001fedf6 = t335;
    *(uint8_t*)0x7fff001fedf5 = t336;
    *(uint8_t*)0x7fff001fedf4 = t337;
    *(uint8_t*)0x7fff001fedf3 = t338;
    *(uint8_t*)0x7fff001fedf2 = t339;
    *(uint8_t*)0x7fff001fedf1 = t340;
    *(uint64_t*)0x7fff001fedf0 = v3478;

    // 0x1404eccad: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v3239;

    // 0x1404eccbe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3514;

    // 0x1404ecd03: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb311fa9834190def;

    // 0x1404ecd11: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3621;

    // 0x1404ecd8a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t341;
    *(uint8_t*)0x7fff001feda6 = t342;
    *(uint8_t*)0x7fff001feda5 = t343;
    *(uint8_t*)0x7fff001feda4 = t344;
    *(uint8_t*)0x7fff001feda3 = t345;
    *(uint8_t*)0x7fff001feda2 = t346;
    *(uint8_t*)0x7fff001feda1 = t347;
    *(uint64_t*)0x7fff001feda0 = v3752;

    // 0x1404ecdcd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t348;
    *(uint8_t*)0x7fff001fedae = t349;
    *(uint8_t*)0x7fff001fedad = t350;
    *(uint8_t*)0x7fff001fedac = t351;
    *(uint8_t*)0x7fff001fedab = t352;
    *(uint8_t*)0x7fff001fedaa = t353;
    *(uint8_t*)0x7fff001feda9 = t354;
    *(uint64_t*)0x7fff001feda8 = v3832;

    // 0x1404ecde4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t355;
    *(uint8_t*)0x7fff001fece6 = t356;
    *(uint8_t*)0x7fff001fece5 = t357;
    *(uint8_t*)0x7fff001fece4 = t358;
    *(uint8_t*)0x7fff001fece3 = t359;
    *(uint8_t*)0x7fff001fece2 = t360;
    *(uint8_t*)0x7fff001fece1 = t361;
    *(uint64_t*)0x7fff001fece0 = v3639;

    // 0x1404ece1d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v3923;

    // 0x1404ece2e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3951;

    // 0x1404ece93: and eax, esi
    *(bytes<0>*)<sym> = t369;

    // 0x1404ece95: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t370;
    *(uint8_t*)0x7fff001fed86 = t371;
    *(uint8_t*)0x7fff001fed85 = t372;
    *(uint8_t*)0x7fff001fed84 = t373;
    *(uint8_t*)0x7fff001fed83 = t374;
    *(uint8_t*)0x7fff001fed82 = t375;
    *(uint8_t*)0x7fff001fed81 = t376;
    *(uint64_t*)0x7fff001fed80 = v4091;

    // 0x1404ecf3a: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xba;
    *(uint8_t*)0x7fff001fecf6 = 0x2f;
    *(uint8_t*)0x7fff001fecf5 = 0x55;
    *(uint8_t*)0x7fff001fecf4 = 0xb4;
    *(uint8_t*)0x7fff001fecf3 = 0xd0;
    *(uint8_t*)0x7fff001fecf2 = 0xad;
    *(uint8_t*)0x7fff001fecf1 = 0x73;
    *(uint64_t*)0x7fff001fecf0 = v4276;

    // 0x1404ecf80: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x52;
    *(uint8_t*)0x7fff001fecee = 0xd5;
    *(uint8_t*)0x7fff001feced = 0xae;
    *(uint8_t*)0x7fff001fecec = 0x83;
    *(uint8_t*)0x7fff001feceb = 0x5a;
    *(uint8_t*)0x7fff001fecea = 0xbd;
    *(uint8_t*)0x7fff001fece9 = 0xc2;
    *(uint64_t*)0x7fff001fece8 = v4354;

    // 0x1404ecfa1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2c;
    *(uint8_t*)0x7fff001fecfe = 0xa8;
    *(uint8_t*)0x7fff001fecfd = 0x2d;
    *(uint8_t*)0x7fff001fecfc = 0x61;
    *(uint8_t*)0x7fff001fecfb = 0x9b;
    *(uint8_t*)0x7fff001fecfa = 0x4f;
    *(uint8_t*)0x7fff001fecf9 = 0x92;
    *(uint64_t*)0x7fff001fecf8 = v4394;

    // 0x1404ecfc1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4435;

    // 0x1404ed00c: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t377;
    *(uint8_t*)0x7fff001fed16 = t378;
    *(uint8_t*)0x7fff001fed15 = t379;
    *(uint8_t*)0x7fff001fed14 = t380;
    *(uint8_t*)0x7fff001fed13 = t381;
    *(uint8_t*)0x7fff001fed12 = t382;
    *(uint8_t*)0x7fff001fed11 = t383;
    *(uint64_t*)0x7fff001fed10 = v4163;

    // 0x1404ed016: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4452;

    // 0x1404ed02f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4585;

    // 0x1404ed03a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4603;

    // 0x1404ed044: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t384;
    *(uint8_t*)0x7fff001fedde = t385;
    *(uint8_t*)0x7fff001feddd = t386;
    *(uint8_t*)0x7fff001feddc = t387;
    *(uint8_t*)0x7fff001feddb = t388;
    *(uint8_t*)0x7fff001fedda = t389;
    *(uint8_t*)0x7fff001fedd9 = t390;
    *(uint64_t*)0x7fff001fedd8 = v4626;

    // 0x1404ed052: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t391;
    *(uint8_t*)0x7fff001fedce = t392;
    *(uint8_t*)0x7fff001fedcd = t393;
    *(uint8_t*)0x7fff001fedcc = t394;
    *(uint8_t*)0x7fff001fedcb = t395;
    *(uint8_t*)0x7fff001fedca = t396;
    *(uint8_t*)0x7fff001fedc9 = t397;
    *(uint64_t*)0x7fff001fedc8 = v4649;

    // 0x1404ed067: cmp rcx, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0x58;

    // 0x1404ed083: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v4704;

    // 0x1404ed0c2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4733;

    // 0x1404ed0cc: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4790;

    // 0x1404ed124: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4899;

    // 0x1404ed23b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xa7;
    *(uint8_t*)0x7fff001fed2e = 0xa9;
    *(uint8_t*)0x7fff001fed2d = 0xe6;
    *(uint8_t*)0x7fff001fed2c = 0xf6;
    *(uint8_t*)0x7fff001fed2b = 0x47;
    *(uint8_t*)0x7fff001fed2a = 0x7b;
    *(uint8_t*)0x7fff001fed29 = 0xf5;
    *(uint64_t*)0x7fff001fed28 = v5219;

    // 0x1404ed24f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x44;
    *(uint8_t*)0x7fff001fed26 = 0xed;
    *(uint8_t*)0x7fff001fed25 = 0xbc;
    *(uint8_t*)0x7fff001fed24 = 0x38;
    *(uint8_t*)0x7fff001fed23 = 0xe5;
    *(uint8_t*)0x7fff001fed22 = 0x2c;
    *(uint8_t*)0x7fff001fed21 = 0xa0;
    *(uint64_t*)0x7fff001fed20 = v4827;

    // 0x1404ed26d: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x1f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v5283;

    // 0x1404ed278: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x35;
    *(uint8_t*)0x7fff001fed36 = 0x32;
    *(uint8_t*)0x7fff001fed35 = 0xe;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0xc8;
    *(uint8_t*)0x7fff001fed32 = 0x40;
    *(uint8_t*)0x7fff001fed31 = 0x52;
    *(uint64_t*)0x7fff001fed30 = v5298;

    // 0x1404ed31f: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1404ed331: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed33b: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t398;
    *(uint8_t*)0x7fff001fed1e = t399;
    *(uint8_t*)0x7fff001fed1d = t400;
    *(uint8_t*)0x7fff001fed1c = t401;
    *(uint8_t*)0x7fff001fed1b = t402;
    *(uint8_t*)0x7fff001fed1a = t403;
    *(uint8_t*)0x7fff001fed19 = t404;
    *(uint64_t*)0x7fff001fed18 = v5542;

    // 0x1404ed346: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t405;
    *(uint8_t*)0x7fff001fee0e = t406;
    *(uint8_t*)0x7fff001fee0d = t407;
    *(uint8_t*)0x7fff001fee0c = t408;
    *(uint8_t*)0x7fff001fee0b = t409;
    *(uint8_t*)0x7fff001fee0a = t410;
    *(uint8_t*)0x7fff001fee09 = t411;
    *(uint64_t*)0x7fff001fee08 = v5555;

    // 0x1404ed34e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t412;
    *(uint8_t*)0x7fff001fed7e = t413;
    *(uint8_t*)0x7fff001fed7d = t414;
    *(uint8_t*)0x7fff001fed7c = t415;
    *(uint8_t*)0x7fff001fed7b = t416;
    *(uint8_t*)0x7fff001fed7a = t417;
    *(uint8_t*)0x7fff001fed79 = t418;
    *(uint64_t*)0x7fff001fed78 = v5568;

    // 0x1404ed35c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t419;
    *(uint8_t*)0x7fff001fed06 = t420;
    *(uint8_t*)0x7fff001fed05 = t421;
    *(uint8_t*)0x7fff001fed04 = t422;
    *(uint8_t*)0x7fff001fed03 = t423;
    *(uint8_t*)0x7fff001fed02 = t424;
    *(uint8_t*)0x7fff001fed01 = t425;
    *(uint64_t*)0x7fff001fed00 = v5581;

    // 0x1404ed36a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = t426;
    *(uint8_t*)0x7fff001fecde = t427;
    *(uint8_t*)0x7fff001fecdd = t428;
    *(uint8_t*)0x7fff001fecdc = t429;
    *(uint8_t*)0x7fff001fecdb = t430;
    *(uint8_t*)0x7fff001fecda = t431;
    *(uint8_t*)0x7fff001fecd9 = t432;
    *(uint64_t*)0x7fff001fecd8 = v5594;

    // 0x1404ed378: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t433;
    *(uint8_t*)0x7fff001fede6 = t434;
    *(uint8_t*)0x7fff001fede5 = t435;
    *(uint8_t*)0x7fff001fede4 = t436;
    *(uint8_t*)0x7fff001fede3 = t437;
    *(uint8_t*)0x7fff001fede2 = t438;
    *(uint8_t*)0x7fff001fede1 = t439;
    *(uint64_t*)0x7fff001fede0 = v5607;

    // 0x1404ed383: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = t440;
    *(uint8_t*)0x7fff001fecd6 = t441;
    *(uint8_t*)0x7fff001fecd5 = t442;
    *(uint8_t*)0x7fff001fecd4 = t443;
    *(uint8_t*)0x7fff001fecd3 = t444;
    *(uint8_t*)0x7fff001fecd2 = t445;
    *(uint8_t*)0x7fff001fecd1 = t446;
    *(uint64_t*)0x7fff001fecd0 = v5620;

    // 0x1404ed39c: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5637;

    // 0x1404ed3a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x1404ed3e3: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed3f2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed406: mov word ptr [r10 + r9], r15w
    *(uint8_t*)0x7fff001fecb9 = 0xb3;
    *(uint16_t*)0x7fff001fecb8 = 0xb349;

    // 0x1404ed410: cmp edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x1aa8f1c;

    // 0x1404ed437: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5850;

    // 0x1404ed45a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0xd7;
    *(uint8_t*)0x7fff001fedbd = 0x55;
    *(uint8_t*)0x7fff001fedbc = 0x1e;
    *(uint8_t*)0x7fff001fedbb = 0x38;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x42;
    *(uint64_t*)0x7fff001fedb8 = v5903;

    // 0x1404ed4e2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6025;

    // 0x1404ed531: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6109;

    // 0x1404ed53a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404ed54c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xbb;
    *(uint8_t*)0x7fff001fedc6 = 0x7b;
    *(uint8_t*)0x7fff001fedc5 = 0xa0;
    *(uint8_t*)0x7fff001fedc4 = 0xad;
    *(uint8_t*)0x7fff001fedc3 = 0xc3;
    *(uint8_t*)0x7fff001fedc2 = 0x7b;
    *(uint8_t*)0x7fff001fedc1 = 0xaa;
    *(uint64_t*)0x7fff001fedc0 = v6184;

    // 0x1404ed57b: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6242;

    // 0x1404ed653: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6484;

    // 0x1404ed69d: cmp r9, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x1404ed716: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6591;

    // 0x1404ed71d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t448;
    *(uint8_t*)0x7fff001fee16 = t449;
    *(uint8_t*)0x7fff001fee15 = t450;
    *(uint8_t*)0x7fff001fee14 = t451;
    *(uint8_t*)0x7fff001fee13 = t452;
    *(uint8_t*)0x7fff001fee12 = t453;
    *(uint8_t*)0x7fff001fee11 = t454;
    *(uint64_t*)0x7fff001fee10 = v6731;

    // 0x1404ed7c8: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t455;
    *(uint8_t*)0x7fff001fedd6 = t456;
    *(uint8_t*)0x7fff001fedd5 = t457;
    *(uint8_t*)0x7fff001fedd4 = t458;
    *(uint8_t*)0x7fff001fedd3 = t459;
    *(uint8_t*)0x7fff001fedd2 = t460;
    *(uint8_t*)0x7fff001fedd1 = t461;
    *(uint64_t*)0x7fff001fedd0 = v6958;

    // 0x1404ed7d9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x42;
    *(uint8_t*)0x7fff001fee1e = 0x71;
    *(uint8_t*)0x7fff001fee1d = 0xce;
    *(uint8_t*)0x7fff001fee1c = 0xc6;
    *(uint8_t*)0x7fff001fee1b = 0xf5;
    *(uint8_t*)0x7fff001fee1a = 0xa9;
    *(uint8_t*)0x7fff001fee19 = 0xf;
    *(uint64_t*)0x7fff001fee18 = v6979;

    // 0x1404ed815: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6947;

    // 0x1404ed81f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7111;

    // 0x1404ed82a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t462;
    *(uint8_t*)0x7fff001fee0e = t463;
    *(uint8_t*)0x7fff001fee0d = t464;
    *(uint8_t*)0x7fff001fee0c = t465;
    *(uint8_t*)0x7fff001fee0b = t466;
    *(uint8_t*)0x7fff001fee0a = t467;
    *(uint8_t*)0x7fff001fee09 = t468;
    *(uint64_t*)0x7fff001fee08 = v7133;

    // 0x1404ed888: movzx ecx, cl
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x1404ed88b: and ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1404ed897: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t472;
    *(uint8_t*)0x7fff001fed9e = t473;
    *(uint8_t*)0x7fff001fed9d = t474;
    *(uint8_t*)0x7fff001fed9c = t475;
    *(uint8_t*)0x7fff001fed9b = t476;
    *(uint8_t*)0x7fff001fed9a = t477;
    *(uint8_t*)0x7fff001fed99 = t478;
    *(uint64_t*)0x7fff001fed98 = v7273;

    // 0x1404ed8d6: or edi, esi
    *(bytes<0>*)<sym> = t479;

    // 0x1404ed8d8: cmp rdx, rax
    *(bytes<0>*)<sym> = t480;

    // 0x1404ed8db: adc r13d, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1404ed8e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x1404ed8e4: sbb r13d, edi
    *(bytes<0>*)<sym> = t483;

    // 0x1404ed8ee: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t484;
    *(uint8_t*)0x7fff001feda6 = t485;
    *(uint8_t*)0x7fff001feda5 = t486;
    *(uint8_t*)0x7fff001feda4 = t487;
    *(uint8_t*)0x7fff001feda3 = t488;
    *(uint8_t*)0x7fff001feda2 = t489;
    *(uint8_t*)0x7fff001feda1 = t490;
    *(uint64_t*)0x7fff001feda0 = v7407;

    // 0x1404ed8fc: or eax, r14d
    *(bytes<0>*)<sym> = t491;

    // 0x1404ed8ff: lea esi, [r10 + r14]
    *(bytes<0>*)<sym> = t491;

    // 0x1404ed913: and ebx, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x1404ed92c: lea r8d, [rcx + rdx]
    *(bytes<0>*)<sym> = t493;

    // 0x1404ed930: or ecx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x1404ed935: cmp eax, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1404ed93d: cmp esi, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x1404ed942: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t495;
    *(uint32_t*)0x7fff001fee24 = t496;

    // 0x1404ed945: add r8d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x1404ed94b: sub r8d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1404ed94e: sub r8d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1404ed95b: and r9d, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x1404ed95e: and eax, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x1404ed975: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1404ed97b: lea eax, [r10 + r12]
    *(bytes<0>*)<sym> = t502;

    // 0x1404ed97f: or r10d, r12d
    *(bytes<0>*)<sym> = t502;

    // 0x1404ed985: cmp edi, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x1404ed98c: mov dword ptr [rbp - 0x80], r13d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t504;

    // 0x1404ed990: add edx, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x1404ed995: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t506;

    // 0x1404ed99e: mov edi, ebx
    *(bytes<0>*)<sym> = t507;

    // 0x1404ed9a0: and edi, r13d
    *(bytes<0>*)<sym> = t508;

    // 0x1404ed9a3: or edi, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x1404ed9a9: cmp r8d, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x1404ed9b0: mov r9d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t496;

    // 0x1404ed9b4: add ecx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x1404ed9b7: neg ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1404ed9bc: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t513;

    // 0x1404ed9d3: mov esi, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x1404ed9d6: and esi, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x1404ed9d9: or esi, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x1404ed9dc: add eax, edi
    *(bytes<0>*)<sym> = t517;

    // 0x1404ed9e1: and r9d, r15d
    *(bytes<0>*)<sym> = t518;

    // 0x1404ed9e4: sub eax, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x1404ed9e7: sub eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1404ed9e9: and r15d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1404ed9ff: mov ecx, r14d
    *(bytes<0>*)<sym> = t522;

    // 0x1404eda0a: cmp dword ptr [rbp - 0x88], r9d
    *(bytes<0>*)<sym> = t523;

    // 0x1404eda1a: add edi, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x1404eda1d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t525;

    // 0x1404eda2e: cmp r15d, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x1404eda39: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t527;
    *(uint8_t*)0x7fff001fee46 = t528;
    *(uint8_t*)0x7fff001fee45 = t529;
    *(uint8_t*)0x7fff001fee44 = t530;
    *(uint8_t*)0x7fff001fee43 = t531;
    *(uint8_t*)0x7fff001fee42 = t532;
    *(uint8_t*)0x7fff001fee41 = t533;
    *(uint64_t*)0x7fff001fee40 = v7983;

    // 0x1404eda41: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v7996;

    // 0x1404eda4a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v8009;

    // 0x1404eda59: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
    *(uint64_t*)0x7fff001feec8 = v8024;

    // 0x1404eda68: add esi, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x1404eda6b: neg esi
    *(bytes<0>*)<sym> = t556;

    // 0x1404eda6d: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t557;

    // 0x1404eda7d: movzx eax, bl
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x1404edae8: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t560;
    *(uint8_t*)0x7fff001fef2e = t561;
    *(uint8_t*)0x7fff001fef2d = t562;
    *(uint8_t*)0x7fff001fef2c = t563;
    *(uint8_t*)0x7fff001fef2b = t564;
    *(uint8_t*)0x7fff001fef2a = t565;
    *(uint8_t*)0x7fff001fef29 = t566;
    *(uint64_t*)0x7fff001fef28 = v8231;

    // 0x1404edb4c: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t567;
    *(uint8_t*)0x7fff001fef36 = t568;
    *(uint8_t*)0x7fff001fef35 = t569;
    *(uint8_t*)0x7fff001fef34 = t570;
    *(uint8_t*)0x7fff001fef33 = t571;
    *(uint8_t*)0x7fff001fef32 = t572;
    *(uint8_t*)0x7fff001fef31 = t573;
    *(uint64_t*)0x7fff001fef30 = v8363;

    // 0x1404edb6e: cmp rax, qword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = 0xa0;

    // 0x1404edc34: mov qword ptr [rax + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t574;
    *(uint8_t*)0x7fff001fef46 = t575;
    *(uint8_t*)0x7fff001fef45 = t576;
    *(uint8_t*)0x7fff001fef44 = t577;
    *(uint8_t*)0x7fff001fef43 = t578;
    *(uint8_t*)0x7fff001fef42 = t579;
    *(uint8_t*)0x7fff001fef41 = t580;
    *(uint64_t*)0x7fff001fef40 = v8603;

    // 0x1404edc5b: mov qword ptr [rax + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t581;
    *(uint8_t*)0x7fff001fef96 = t582;
    *(uint8_t*)0x7fff001fef95 = t583;
    *(uint8_t*)0x7fff001fef94 = t584;
    *(uint8_t*)0x7fff001fef93 = t585;
    *(uint8_t*)0x7fff001fef92 = t586;
    *(uint8_t*)0x7fff001fef91 = t587;
    *(uint64_t*)0x7fff001fef90 = v8640;

    // 0x1404edcba: mov qword ptr [rax + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t588;
    *(uint8_t*)0x7fff001fefb6 = t589;
    *(uint8_t*)0x7fff001fefb5 = t590;
    *(uint8_t*)0x7fff001fefb4 = t591;
    *(uint8_t*)0x7fff001fefb3 = t592;
    *(uint8_t*)0x7fff001fefb2 = t593;
    *(uint8_t*)0x7fff001fefb1 = t594;
    *(uint64_t*)0x7fff001fefb0 = v8757;

    // 0x140491b41: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x140491b46;

    // 0x140491b4e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x140491b52;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t595;
    *(uint8_t*)0x7fff001feff6 = t596;
    *(uint8_t*)0x7fff001feff5 = t597;
    *(uint8_t*)0x7fff001feff4 = t598;
    *(uint8_t*)0x7fff001feff3 = t599;
    *(uint8_t*)0x7fff001feff2 = t600;
    *(uint8_t*)0x7fff001feff1 = t601;
    *(uint64_t*)0x7fff001feff0 = v8914;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t602;
    *(uint8_t*)0x7fff001fefee = t603;
    *(uint8_t*)0x7fff001fefed = t604;
    *(uint8_t*)0x7fff001fefec = t605;
    *(uint8_t*)0x7fff001fefeb = t606;
    *(uint8_t*)0x7fff001fefea = t607;
    *(uint8_t*)0x7fff001fefe9 = t608;
    *(uint64_t*)0x7fff001fefe8 = v8922;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t609;
    *(uint8_t*)0x7fff001fefe6 = t610;
    *(uint8_t*)0x7fff001fefe5 = t611;
    *(uint8_t*)0x7fff001fefe4 = t612;
    *(uint8_t*)0x7fff001fefe3 = t613;
    *(uint8_t*)0x7fff001fefe2 = t614;
    *(uint8_t*)0x7fff001fefe1 = t615;
    *(uint64_t*)0x7fff001fefe0 = v8954;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v8952;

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
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;
```
