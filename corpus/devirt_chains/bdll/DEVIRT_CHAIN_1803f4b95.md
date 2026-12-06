# Devirtualized pseudocode — chain bdll_1803f4b95

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4b95` |
| seed | `0xc335fc3c0be81342` |
| insns_emulated | `3976` |
| expected_insns | `1247` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2bb11267f88dd6dc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1211 |
| raw mem_writes | 6749 |
| stmts after lifting | 2818 |
| constant-only writes before fold | 1587 |
| constant-only writes after fold  | 1587 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 876 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x2bb11267f88dc272
   rcx = 0x7d31b83fa178550d
   rdx = 0x1fcf80dd6a7fca10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2bb11267f88dd6de
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3721)
    t2 = zext<?>(v3724)
    t3 = zext<?>(v3732)
    t4 = zext<?>(v3735)
    t5 = (v3743 >> 0x1d)
    t6 = zext<?>(v3754)
    t7 = zext<?>(v3757)
    t8 = zext<?>(v3773)
    t9 = (v3774 << 0x1d)
   t10 = (v3736 | v3797)
   t11 = zext<?>(v3811)
   t12 = (v3819 >> 0x3a)
   t13 = concat(extract<63:8>(v3821), (extract<7:0>(v3821) + zext<?>(v3830)))
   t14 = zext<?>(v3845)
   t15 = (v3846 << 0x3a)
   t16 = (v3804 & v3855)
   t17 = (v3857 | v3848)
   t18 = (v3871 - v3864)
   t19 = (v4294 - v2999)
   t20 = (v4991 - v4962)
   t21 = (v4993 + v4984)
   t22 = (v5025 - v5037)
   t23 = (v5049 + v5041)
   t24 = (v5059 + v5077)
   t25 = -(v5077)
   t26 = (v5272 ^ v5268)
   t27 = (v5274 * v5268)
   t28 = (v5285 >> 0x3c)
   t29 = (v5294 >> 0x20)
   t30 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
   t31 = (v5303 ^ v5281)
   t32 = (v5320 * v5268)
   t33 = (v5333 ^ v5331)
   t34 = (v5337 * v5331)
   t35 = (v5348 >> 0x3c)
   t36 = (v5357 >> 0x20)
   t37 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t38 = (v5366 ^ v5344)
   t39 = (v5373 * v5331)
   t40 = (v5327 ^ v5380)
   t41 = (v5391 ^ v5384)
   t42 = (v5270 ^ v5400)
   t43 = (v5402 * v5400)
   t44 = (v5413 >> 0x3c)
   t45 = (v5422 >> 0x20)
   t46 = (v5424 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
   t47 = (v5431 ^ v5409)
   t48 = (v5438 * v5400)
   t49 = (v5445 ^ v5380)
   t50 = (v5458 ^ v5456)
   t51 = (v5460 * v5456)
   t52 = (v5471 >> 0x3c)
   t53 = (v5480 >> 0x20)
   t54 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
   t55 = (v5496 ^ v5449)
   t56 = (v5498 | v5393)
   t57 = (v5489 ^ v5467)
   t58 = (v5525 * v5456)
   t59 = (v5532 ^ v5380)
   t60 = (v5585 ^ v5536)
   t61 = concat(0x0, ((v5599 == 1) ? 0x1 : 0x0))
   t62 = (v5594 | v5512)
   t63 = concat(0x0, ((v5619 == 0) ? 0x1 : 0x0))
   t64 = (v7069 - v7071)
   t65 = (v7131 + v7071)
   t66 = zext<?>(v7156)
   t67 = zext<?>(v7161)
   t68 = zext<?>(v7171)
   t69 = zext<?>(v7174)
   t70 = zext<?>(v7182)
   t71 = zext<?>(v7191)
   t72 = zext<?>(v7200)
   t73 = zext<?>(v7208)
   t74 = zext<?>(v7217)
   t75 = zext<?>(v7220)
   t76 = zext<?>(v7229)
   t77 = (v7237 >> 0x1d)
   t78 = zext<?>(v7246)
   t79 = zext<?>(v7249)
   t80 = (v7259 >> 0x1c)
   t81 = zext<?>(v7268)
   t82 = zext<?>(v7271)
   t83 = concat(0x0, (((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v7304)
   t85 = zext<?>(v7307)
   t86 = zext<?>(v7335)
   t87 = zext<?>(v7344)
   t88 = (v7345 << 0x1d)
   t89 = (v7230 | v7355)
   t90 = zext<?>(v7369)
   t91 = (v7154 >> 0x3a)
   t92 = (v7377 >> 0x39)
   t93 = zext<?>(v7393)
   t94 = concat(extract<63:8>(v7394), (extract<7:0>(v7386) & 0x29))
   t95 = zext<?>(v7403)
   t96 = concat(extract<63:8>(v7370), (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v7421)
   t98 = concat(extract<63:8>(v7422), ((v7427 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0) & ((v7427 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0) & ((v7427 == 1) ? 0x1 : 0x0)) | (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0) & ((v7427 == 1) ? 0x1 : 0x0)) | (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7386) & 0x29)))
  t102 = zext<?>(v7461)
  t103 = concat(extract<63:8>(v7462), (extract<7:0>(v7379) + zext<?>(v7455)))
  t104 = concat(extract<63:8>(v7462), ((extract<7:0>(v7379) + zext<?>(v7455)) - ((((((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0) & ((v7427 == 1) ? 0x1 : 0x0)) | (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7386) & 0x29))))
  t105 = concat(extract<63:8>(v7462), (((extract<7:0>(v7379) + zext<?>(v7455)) - ((((((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0) & ((v7427 == 1) ? 0x1 : 0x0)) | (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7386) & 0x29))) + 0x14))
  t106 = zext<?>(v7489)
  t107 = (v7490 << 0x3a)
  t108 = (v7362 & v7499)
  t109 = (v7501 | v7492)
  t110 = concat(0x0, ((v7528 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7534)
  t112 = (v7593 | v7595)
  t113 = (v7604 | v7555)
  t114 = (v7611 | v4255)
  t115 = (v7618 | v7575)
  t116 = (v7632 - v7508)
  t117 = (v7634 * v7625)
  t118 = (v7650 - v7508)
  t119 = (v7508 + v7642)
  t120 = (v7657 - v7642)
  t121 = (v7681 + v7673)
  t122 = zext<?>(v7738)
  t123 = zext<?>(v7741)
  t124 = zext<?>(v7749)
  t125 = zext<?>(v7758)
  t126 = zext<?>(v7761)
  t127 = zext<?>(v7769)
  t128 = zext<?>(v7778)
  t129 = zext<?>(v7781)
  t130 = zext<?>(v7790)
  t131 = zext<?>(v7798)
  t132 = concat(0x0, ((v7815 == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, (((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v7840)
  t135 = zext<?>(v7851)
  t136 = zext<?>(v7856)
  t137 = zext<?>(v7864)
  t138 = zext<?>(v7873)
  t139 = zext<?>(v7882)
  t140 = (v7874 << 0x1d)
  t141 = (v7791 | v7890)
  t142 = concat(extract<63:8>(v7386), (extract<7:0>(v7386) & 0xe))
  t143 = concat(0xcb1d3, ((v7913 == 1) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v7841), ((v7926 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v7815 == 1) ? 0x1 : 0x0) & ((v7926 == 1) ? 0x1 : 0x0)))
  t146 = concat(0x0, ((((v7815 == 1) ? 0x1 : 0x0) & ((v7926 == 1) ? 0x1 : 0x0)) | ((v7913 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v7857), (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7954)
  t149 = zext<?>(v7962)
  t150 = concat(extract<63:8>(v7963), ((v7976 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, ((((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0) & ((v7976 == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, (((((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0) & ((v7976 == 1) ? 0x1 : 0x0)) | (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0) & ((v7976 == 1) ? 0x1 : 0x0)) | (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7386) & 0xe)))
  t154 = concat(0x0, (((((v7815 == 1) ? 0x1 : 0x0) & ((v7926 == 1) ? 0x1 : 0x0)) | ((v7913 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7379)))
  t155 = concat(0x0, ((((((v7815 == 1) ? 0x1 : 0x0) & ((v7926 == 1) ? 0x1 : 0x0)) | ((v7913 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7379)) - ((((((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0) & ((v7976 == 1) ? 0x1 : 0x0)) | (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7386) & 0xe))))
  t156 = (v7897 & v8017)
  t157 = concat(0x0, (((((((v7815 == 1) ? 0x1 : 0x0) & ((v7926 == 1) ? 0x1 : 0x0)) | ((v7913 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7379)) - ((((((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0) & ((v7976 == 1) ? 0x1 : 0x0)) | (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7386) & 0xe))) + 0x27))
  t158 = zext<?>(v8035)
  t159 = (v8036 << 0x3a)
  t160 = (v8019 | v8038)
  t161 = (v8052 | v8054)
  t162 = (v8056 | v4255)
  t163 = (v8063 | v7575)
  t164 = (v8109 - v8092)
  t165 = (v8121 + v8113)
  t166 = (v8123 * v8077)
  t167 = (v8131 + v8101)
  t168 = (v8101 - v8045)
  t169 = (v8178 - v8168)
  t170 = (v8193 + v8185)
  t171 = (v8214 - v8168)
  t172 = (v8224 + v8205)
  t173 = (v8253 - v8168)
  t174 = (v8255 - v8249)
  t175 = (v8232 - v8249)
  t176 = (v8277 - v8273)
  t177 = (v8295 + v8285)
  t178 = (v8305 - v8307)
  t179 = (v8317 + v8307)
  t180 = (v8307 - v8168)
  t181 = (v8340 - v8249)
  t182 = (v8249 + v8168)
  t183 = (v8348 - v8293)
  t184 = (v8356 + v8293)
  t185 = (v8435 - v8442)
  t186 = (v8460 - v8458)
  t187 = (v8111 - v8458)
  t188 = (v8470 - v8549)
  t189 = (v8462 - v8549)
  t190 = (v8567 - v8563)
  t191 = (v8549 + v8442)
  t192 = (v8583 + v8563)
  t193 = (v8593 + v8563)
  t194 = -(v8623)
  t195 = (v8659 - v8661)
  t196 = (v8663 * v8070)
  t197 = (v8671 + v8661)
  t198 = concat(extract<63:8>(v8442), 0x0)
  t199 = concat(extract<63:8>(v8940), 0x1)
  t200 = concat(extract<63:8>(v8940), 0x0)
  t201 = (v9458 * v9456)
  t202 = (v9464 >> 0x20)
  t203 = (v9473 >> 0x3c)
  t204 = (v9466 >> (zext<64>(extract<7:0>(v9475)) & 0x3f))
  t205 = (v9482 ^ v9460)
  t206 = (v9489 * v9456)
  t207 = (v9496 ^ v9298)
  t208 = (v9524 * v9500)
  t209 = (v9530 ^ v9298)
  t210 = (v9532 ^ v9526)
  t211 = (v9546 * v9500)
  t212 = (v9552 ^ v9548)
  t213 = (v9500 * v9454)
  t214 = (v9591 - v9587)
  t215 = extract<63:56>(v2059)
  t216 = extract<55:48>(v2059)
  t217 = extract<47:40>(v2059)
  t218 = extract<39:32>(v2059)
  t219 = extract<31:24>(v2059)
  t220 = extract<23:16>(v2059)
  t221 = extract<15:8>(v2059)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2049)
  t244 = extract<55:48>(v2049)
  t245 = extract<47:40>(v2049)
  t246 = extract<39:32>(v2049)
  t247 = extract<31:24>(v2049)
  t248 = extract<23:16>(v2049)
  t249 = extract<15:8>(v2049)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2051)
  t265 = extract<55:48>(v2051)
  t266 = extract<47:40>(v2051)
  t267 = extract<39:32>(v2051)
  t268 = extract<31:24>(v2051)
  t269 = extract<23:16>(v2051)
  t270 = extract<15:8>(v2051)
  t271 = extract<63:56>(v2247)
  t272 = extract<55:48>(v2247)
  t273 = extract<47:40>(v2247)
  t274 = extract<39:32>(v2247)
  t275 = extract<31:24>(v2247)
  t276 = extract<23:16>(v2247)
  t277 = extract<15:8>(v2247)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2809)
  t300 = extract<55:48>(v2809)
  t301 = extract<47:40>(v2809)
  t302 = extract<39:32>(v2809)
  t303 = extract<31:24>(v2809)
  t304 = extract<23:16>(v2809)
  t305 = extract<15:8>(v2809)
  t306 = extract<63:56>(v2822)
  t307 = extract<55:48>(v2822)
  t308 = extract<47:40>(v2822)
  t309 = extract<39:32>(v2822)
  t310 = extract<31:24>(v2822)
  t311 = extract<23:16>(v2822)
  t312 = extract<15:8>(v2822)
  t313 = extract<63:56>(v2910)
  t314 = extract<55:48>(v2910)
  t315 = extract<47:40>(v2910)
  t316 = extract<39:32>(v2910)
  t317 = extract<31:24>(v2910)
  t318 = extract<23:16>(v2910)
  t319 = extract<15:8>(v2910)
  t320 = extract<63:56>(v2943)
  t321 = extract<55:48>(v2943)
  t322 = extract<47:40>(v2943)
  t323 = extract<39:32>(v2943)
  t324 = extract<31:24>(v2943)
  t325 = extract<23:16>(v2943)
  t326 = extract<15:8>(v2943)
  t327 = extract<63:56>(v2958)
  t328 = extract<55:48>(v2958)
  t329 = extract<47:40>(v2958)
  t330 = extract<39:32>(v2958)
  t331 = extract<31:24>(v2958)
  t332 = extract<23:16>(v2958)
  t333 = extract<15:8>(v2958)
  t334 = extract<63:56>(v2971)
  t335 = extract<55:48>(v2971)
  t336 = extract<47:40>(v2971)
  t337 = extract<39:32>(v2971)
  t338 = extract<31:24>(v2971)
  t339 = extract<23:16>(v2971)
  t340 = extract<15:8>(v2971)
  t341 = extract<63:56>(v2984)
  t342 = extract<55:48>(v2984)
  t343 = extract<47:40>(v2984)
  t344 = extract<39:32>(v2984)
  t345 = extract<31:24>(v2984)
  t346 = extract<23:16>(v2984)
  t347 = extract<15:8>(v2984)
  t348 = extract<63:56>(v2999)
  t349 = extract<55:48>(v2999)
  t350 = extract<47:40>(v2999)
  t351 = extract<39:32>(v2999)
  t352 = extract<31:24>(v2999)
  t353 = extract<23:16>(v2999)
  t354 = extract<15:8>(v2999)
  t355 = extract<63:56>(v3012)
  t356 = extract<55:48>(v3012)
  t357 = extract<47:40>(v3012)
  t358 = extract<39:32>(v3012)
  t359 = extract<31:24>(v3012)
  t360 = extract<23:16>(v3012)
  t361 = extract<15:8>(v3012)
  t362 = extract<63:56>(v3038)
  t363 = extract<55:48>(v3038)
  t364 = extract<47:40>(v3038)
  t365 = extract<39:32>(v3038)
  t366 = extract<31:24>(v3038)
  t367 = extract<23:16>(v3038)
  t368 = extract<15:8>(v3038)
  t369 = extract<63:56>(v2956)
  t370 = extract<55:48>(v2956)
  t371 = extract<47:40>(v2956)
  t372 = extract<39:32>(v2956)
  t373 = extract<31:24>(v2956)
  t374 = extract<23:16>(v2956)
  t375 = extract<15:8>(v2956)
  t376 = extract<63:56>(v3464)
  t377 = extract<55:48>(v3464)
  t378 = extract<47:40>(v3464)
  t379 = extract<39:32>(v3464)
  t380 = extract<31:24>(v3464)
  t381 = extract<23:16>(v3464)
  t382 = extract<15:8>(v3464)
  t383 = extract<31:0>(v3719)
  t384 = (v3721 & 0x1fffffff)
  t385 = extract<31:0>((0x18 + v3719))
  t386 = (v3732 & 0x1fffffff)
  t387 = extract<31:0>(v3747)
  t388 = (v3754 & 0x1fffffff)
  t389 = (v3735 - v3724)
  t390 = (extract<31:0>(v3747) + zext<?>(v3767))
  t391 = (v3773 & 0x1fffffff)
  t392 = (v3811 - v3757)
  t393 = (extract<7:0>(v3821) + zext<?>(v3830))
  t394 = zext<?>(v3844)
  t395 = extract<63:56>(v5081)
  t396 = extract<55:48>(v5081)
  t397 = extract<47:40>(v5081)
  t398 = extract<39:32>(v5081)
  t399 = extract<31:24>(v5081)
  t400 = extract<23:16>(v5081)
  t401 = extract<15:8>(v5081)
  t402 = extract<63:56>(v5505)
  t403 = extract<55:48>(v5505)
  t404 = extract<47:40>(v5505)
  t405 = extract<39:32>(v5505)
  t406 = extract<31:24>(v5505)
  t407 = extract<23:16>(v5505)
  t408 = extract<15:8>(v5505)
  t409 = extract<63:56>(v7135)
  t410 = extract<55:48>(v7135)
  t411 = extract<47:40>(v7135)
  t412 = extract<39:32>(v7135)
  t413 = extract<31:24>(v7135)
  t414 = extract<23:16>(v7135)
  t415 = extract<15:8>(v7135)
  t416 = extract<31:0>(v7154)
  t417 = (v7156 & 0x1fffffff)
  t418 = (v7171 & 0x7e9bdac)
  t419 = (v7174 + v7174)
  t420 = (0x7e9bdac + extract<31:0>(v7154))
  t421 = (v7191 & 0x1fffffff)
  t422 = -(v7182)
  t423 = extract<31:0>((v7209 + v7154))
  t424 = (v7217 + 0x7e9bdac)
  t425 = (v7220 & 0x1fffffff)
  t426 = extract<31:0>(v7239)
  t427 = (v7246 & 0x1fffffff)
  t428 = extract<31:0>(v7261)
  t429 = (v7268 & 0x4434e94)
  t430 = (v7229 - v7200)
  t431 = (v7200 - v7161)
  t432 = ((v7304 + 0x1221a74a) + zext<?>(v7298))
  t433 = (v7307 - v7271)
  t434 = (v7335 - extract<31:0>(v7294))
  t435 = (v7344 & 0x1fffffff)
  t436 = extract<31:0>(v7386)
  t437 = (v7307 & 0x1fffffff)
  t438 = (v7369 - v7403)
  t439 = (v7271 | extract<31:0>(v7294))
  t440 = (v7403 - v7249)
  t441 = extract<31:0>(v7379)
  t442 = (((extract<7:0>(v7379) + zext<?>(v7455)) - ((((((~(v7288) & ~(v7292)) == 1) ? 0x1 : 0x0) & ((v7427 == 1) ? 0x1 : 0x0)) | (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7386) & 0x29))) + 0x14)
  t443 = zext<?>(v7488)
  t444 = (extract<31:0>(v7532) & extract<31:0>(v7530))
  t445 = extract<63:56>(v7535)
  t446 = extract<55:48>(v7535)
  t447 = extract<47:40>(v7535)
  t448 = extract<39:32>(v7535)
  t449 = extract<31:24>(v7534)
  t450 = extract<23:16>(v7534)
  t451 = extract<15:8>(v7534)
  t452 = extract<63:56>(v7715)
  t453 = extract<55:48>(v7715)
  t454 = extract<47:40>(v7715)
  t455 = extract<39:32>(v7715)
  t456 = extract<31:24>(v7715)
  t457 = extract<23:16>(v7715)
  t458 = extract<15:8>(v7715)
  t459 = extract<31:0>(v7736)
  t460 = (v7738 & 0x4825f52)
  t461 = (v7741 + v7741)
  t462 = extract<31:0>((v7736 + v7734))
  t463 = (v7758 & 0x1fffffff)
  t464 = -(v7749)
  t465 = extract<31:0>((v7736 + v7770))
  t466 = (v7778 + 0x4825f52)
  t467 = (v7781 & 0x1fffffff)
  t468 = (extract<31:0>(v7261) & 0x1963a774)
  t469 = (v7761 - 0x4825f52)
  t470 = (v7790 - v7761)
  t471 = (extract<31:0>(v7239) + extract<31:0>(v7821))
  t472 = extract<31:0>((v7841 + v7849))
  t473 = (v7851 & 0x1fffffff)
  t474 = (v7851 - v7798)
  t475 = (v7864 - extract<31:0>(v7838))
  t476 = (0x1fffffff & v7873)
  t477 = (v7856 - 0xcb1d3ba)
  t478 = (v7840 & 0x1fffffff)
  t479 = (v7882 - v7856)
  t480 = (v7798 | extract<31:0>(v7838))
  t481 = -(v7954)
  t482 = (v7962 & 0x1fffffff)
  t483 = (((((((v7815 == 1) ? 0x1 : 0x0) & ((v7926 == 1) ? 0x1 : 0x0)) | ((v7913 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7379)) - ((((((~(v7832) & ~(v7836)) == 1) ? 0x1 : 0x0) & ((v7976 == 1) ? 0x1 : 0x0)) | (((~(v7946) & ~(v7950)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7386) & 0xe))) + 0x27)
  t484 = zext<?>(v8034)
  t485 = extract<63:56>(v8070)
  t486 = extract<55:48>(v8070)
  t487 = extract<47:40>(v8070)
  t488 = extract<39:32>(v8070)
  t489 = extract<31:24>(v8070)
  t490 = extract<23:16>(v8070)
  t491 = extract<15:8>(v8070)
  t492 = extract<63:56>(v8135)
  t493 = extract<55:48>(v8135)
  t494 = extract<47:40>(v8135)
  t495 = extract<39:32>(v8135)
  t496 = extract<31:24>(v8135)
  t497 = extract<23:16>(v8135)
  t498 = extract<15:8>(v8135)
  t499 = extract<63:56>(v8321)
  t500 = extract<55:48>(v8321)
  t501 = extract<47:40>(v8321)
  t502 = extract<39:32>(v8321)
  t503 = extract<31:24>(v8321)
  t504 = extract<23:16>(v8321)
  t505 = extract<15:8>(v8321)
  t506 = extract<63:56>(v8868)
  t507 = extract<55:48>(v8868)
  t508 = extract<47:40>(v8868)
  t509 = extract<39:32>(v8868)
  t510 = extract<31:24>(v8868)
  t511 = extract<23:16>(v8868)
  t512 = extract<15:8>(v8868)
  t513 = extract<63:56>(v8881)
  t514 = extract<55:48>(v8881)
  t515 = extract<47:40>(v8881)
  t516 = extract<39:32>(v8881)
  t517 = extract<31:24>(v8881)
  t518 = extract<23:16>(v8881)
  t519 = extract<15:8>(v8881)
  t520 = extract<63:56>(v8408)
  t521 = extract<55:48>(v8408)
  t522 = extract<47:40>(v8408)
  t523 = extract<39:32>(v8408)
  t524 = extract<31:24>(v8408)
  t525 = extract<23:16>(v8408)
  t526 = extract<15:8>(v8408)
  t527 = extract<63:56>(v8651)
  t528 = extract<55:48>(v8651)
  t529 = extract<47:40>(v8651)
  t530 = extract<39:32>(v8651)
  t531 = extract<31:24>(v8651)
  t532 = extract<23:16>(v8651)
  t533 = extract<15:8>(v8651)
  t534 = extract<63:56>(v8675)
  t535 = extract<55:48>(v8675)
  t536 = extract<47:40>(v8675)
  t537 = extract<39:32>(v8675)
  t538 = extract<31:24>(v8675)
  t539 = extract<23:16>(v8675)
  t540 = extract<15:8>(v8675)
  t541 = extract<63:56>(v8927)
  t542 = extract<55:48>(v8927)
  t543 = extract<47:40>(v8927)
  t544 = extract<39:32>(v8927)
  t545 = extract<31:24>(v8927)
  t546 = extract<23:16>(v8927)
  t547 = extract<15:8>(v8927)
  t548 = extract<63:56>(v8940)
  t549 = extract<55:48>(v8940)
  t550 = extract<47:40>(v8940)
  t551 = extract<39:32>(v8940)
  t552 = extract<31:24>(v8940)
  t553 = extract<23:16>(v8940)
  t554 = extract<15:8>(v8940)
  t555 = extract<63:56>(v9304)
  t556 = extract<55:48>(v9304)
  t557 = extract<47:40>(v9304)
  t558 = extract<39:32>(v9304)
  t559 = extract<31:24>(v9304)
  t560 = extract<23:16>(v9304)
  t561 = extract<15:8>(v9304)
  t562 = extract<63:56>(v9308)
  t563 = extract<55:48>(v9308)
  t564 = extract<47:40>(v9308)
  t565 = extract<39:32>(v9308)
  t566 = extract<31:24>(v9308)
  t567 = extract<23:16>(v9308)
  t568 = extract<15:8>(v9308)
  t569 = extract<63:56>(v9328)
  t570 = extract<55:48>(v9328)
  t571 = extract<47:40>(v9328)
  t572 = extract<39:32>(v9328)
  t573 = extract<31:24>(v9328)
  t574 = extract<23:16>(v9328)
  t575 = extract<15:8>(v9328)
  t576 = extract<63:56>(v9324)
  t577 = extract<55:48>(v9324)
  t578 = extract<47:40>(v9324)
  t579 = extract<39:32>(v9324)
  t580 = extract<31:24>(v9324)
  t581 = extract<23:16>(v9324)
  t582 = extract<15:8>(v9324)
  t583 = extract<63:56>(v9282)
  t584 = extract<55:48>(v9282)
  t585 = extract<47:40>(v9282)
  t586 = extract<39:32>(v9282)
  t587 = extract<31:24>(v9282)
  t588 = extract<23:16>(v9282)
  t589 = extract<15:8>(v9282)
  t590 = extract<63:56>(v9316)
  t591 = extract<55:48>(v9316)
  t592 = extract<47:40>(v9316)
  t593 = extract<39:32>(v9316)
  t594 = extract<31:24>(v9316)
  t595 = extract<23:16>(v9316)
  t596 = extract<15:8>(v9316)
  t597 = extract<7:0>(v9593)
  t598 = (0x2 * extract<7:0>(v9593))
  t599 = (0x3 * extract<7:0>(v9593))
  t600 = (0x4 * extract<7:0>(v9593))
  t601 = (0x5 * extract<7:0>(v9593))
  t602 = (0x6 * extract<7:0>(v9593))
  t603 = (0x7 * extract<7:0>(v9593))
  t604 = (0x8 * extract<7:0>(v9593))
  t605 = (0x9 * extract<7:0>(v9593))
  t606 = (0xa * extract<7:0>(v9593))
  t607 = (0xb * extract<7:0>(v9593))
  t608 = (0xc * extract<7:0>(v9593))
  t609 = (0xd * extract<7:0>(v9593))
  t610 = (0xe * extract<7:0>(v9593))
  t611 = (0xf * extract<7:0>(v9593))
  t612 = (0x10 * extract<7:0>(v9593))
  t613 = (0x11 * extract<7:0>(v9593))
  t614 = (0x12 * extract<7:0>(v9593))
  t615 = (0x13 * extract<7:0>(v9593))
  t616 = (0x14 * extract<7:0>(v9593))
  t617 = (0x15 * extract<7:0>(v9593))
  t618 = (0x16 * extract<7:0>(v9593))
  t619 = (0x17 * extract<7:0>(v9593))
  t620 = (0x18 * extract<7:0>(v9593))
  t621 = (0x19 * extract<7:0>(v9593))
  t622 = (0x1a * extract<7:0>(v9593))
  t623 = (0x1b * extract<7:0>(v9593))
  t624 = (0x1c * extract<7:0>(v9593))
  t625 = (0x1d * extract<7:0>(v9593))
  t626 = (0x1e * extract<7:0>(v9593))
  t627 = (0x1f * extract<7:0>(v9593))
  t628 = (0x20 * extract<7:0>(v9593))
  t629 = (0x21 * extract<7:0>(v9593))
  t630 = (0x22 * extract<7:0>(v9593))
  t631 = (0x23 * extract<7:0>(v9593))
  t632 = (0x24 * extract<7:0>(v9593))
  t633 = (0x25 * extract<7:0>(v9593))
  t634 = (0x26 * extract<7:0>(v9593))
  t635 = (0x27 * extract<7:0>(v9593))
  t636 = (0x28 * extract<7:0>(v9593))
  t637 = (0x29 * extract<7:0>(v9593))
  t638 = (0x2a * extract<7:0>(v9593))
  t639 = (0x2b * extract<7:0>(v9593))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18147dcb1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806e3abc: mov rbp, rsp
    rbp = v2774;

    // 0x1806e3ac6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806e3ad1: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x1806e3add: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806e3ae6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806e3aef: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x1806e3af7: mov rbx, qword ptr [r12 + 0x199]
    rbx = v2735;

    // 0x1806e3b2a: mov rax, rcx
    rax = v2882;

    // 0x1806e3b3d: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1806e3b46: imul rsi, r9
    rsi = v2902;

    // 0x1806e3b50: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1806e3b5c: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x1806e3b64: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x1806e3b73: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1806e3b82: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2247;

    // 0x1806e3b99: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1806e3ba5: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1806e3bb1: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1806e3bc0: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1806e3c15: mov rdi, rcx
    rdi = v2882;

    // 0x1806e3c28: imul r8, r9
    r8 = v3124;

    // 0x1806e3c4d: mov rdi, rcx
    rdi = v2882;

    // 0x1806e3c60: imul r8, r9
    r8 = v3186;

    // 0x1806e3c85: mov rdi, rcx
    rdi = v2882;

    // 0x1806e3c98: imul r8, r9
    r8 = v3248;

    // 0x1806e3cbd: mov rsi, rcx
    rsi = v2882;

    // 0x1806e3cd0: imul rdi, r9
    rdi = v3310;

    // 0x1806e3cf5: mov rsi, rcx
    rsi = v2882;

    // 0x1806e3d08: imul rdi, r9
    rdi = v3372;

    // 0x1806e3d2d: mov rsi, rcx
    rsi = v2882;

    // 0x1806e3d40: imul rdi, r9
    rdi = v3434;

    // 0x1806e3d54: mov rax, qword ptr [rbp - 0x10]
    rax = v3038;

    // 0x1806e3d69: mov rdx, rcx
    rdx = v2882;

    // 0x1806e3d7c: imul rsi, r9
    rsi = v3498;

    // 0x1806e3de3: imul rcx, r9
    rcx = v3618;

    // 0x1806e3df8: mov r10, rax
    r10 = v3632;

    // 0x1806e3e0f: mov r8, qword ptr [rbp - 0x78]
    r8 = v2835;

    // 0x1806e3e1d: mov rcx, r15
    rcx = v3683;

    // 0x1806e3e30: imul rdx, r9
    rdx = v3697;

    // 0x1806e3e3d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2943;

    // 0x1806e3e41: mov ecx, edi
    rcx = t1;

    // 0x1806e3e43: and ecx, r11d
    rcx = t2;

    // 0x1806e3e46: lea eax, [rdi + 0x18]
    rax = t3;

    // 0x1806e3e49: and eax, r11d
    rax = t4;

    // 0x1806e3e4c: mov rsi, rdi
    rsi = v3719;

    // 0x1806e3e4f: mov r14, rdi
    r14 = v3719;

    // 0x1806e3e52: shr rsi, 0x1d
    rsi = t5;

    // 0x1806e3e56: mov edi, esi
    rdi = t6;

    // 0x1806e3e58: and edi, r11d
    rdi = t7;

    // 0x1806e3e5d: adc esi, 0
    rsi = t8;

    // 0x1806e3e6e: mov ecx, esi
    rcx = t8;

    // 0x1806e3e70: shl rsi, 0x1d
    rsi = t9;

    // 0x1806e3e74: or rax, rsi
    rax = t10;

    // 0x1806e3e77: and ecx, r11d
    rcx = t11;

    // 0x1806e3e7a: mov rdx, r14
    rdx = v3745;

    // 0x1806e3e7d: shr rdx, 0x3a
    rdx = t12;

    // 0x1806e3e83: adc dl, 0
    rdx = t13;

    // 0x1806e3e86: movzx ecx, dl
    rcx = t14;

    // 0x1806e3e89: shl rcx, 0x3a
    rcx = t15;

    // 0x1806e3e97: and rax, rdx
    rax = t16;

    // 0x1806e3e9a: or rax, rcx
    rax = t17;

    // 0x1806e3e9d: mov rcx, r15
    rcx = v3683;

    // 0x1806e3ea0: mov r10, r15
    r10 = v3683;

    // 0x1806e3ea3: sub rcx, rax
    rcx = t18;

    // 0x1806e3ea6: imul rcx, r9
    rcx = v3875;

    // 0x1806e3eae: mov r13, qword ptr [rcx + rax]
    r13 = v3651;

    // 0x1806e3ec6: mov rcx, r8
    rcx = v3673;

    // 0x1806e3ee6: mov rsi, r13
    rsi = v3898;

    // 0x1806e3ef0: mov rcx, rsi
    rcx = v3950;

    // 0x1806e3ef7: mov rax, rsi
    rax = v3950;

    // 0x1806e3efe: shr rax, cl
    rax = v3965;

    // 0x1806e3f0e: mov rdi, r13
    rdi = v3898;

    // 0x1806e3f18: mov rcx, rdi
    rcx = v3997;

    // 0x1806e3f1f: mov r15, rdi
    r15 = v3997;

    // 0x1806e3f57: mov rsi, r13
    rsi = v3898;

    // 0x1806e3f61: mov rcx, rsi
    rcx = v4088;

    // 0x1806e3f68: mov rdi, rsi
    rdi = v4088;

    // 0x1806e3fa7: mov rsi, r13
    rsi = v3898;

    // 0x1806e3fb1: mov rcx, rsi
    rcx = v4191;

    // 0x1806e3fb8: mov rdi, rsi
    rdi = v4191;

    // 0x1806e3ff7: mov rcx, r10
    rcx = v3873;

    // 0x1806e3ffa: mov r14, r10
    r14 = v3873;

    // 0x1806e4004: sub r14, r8
    r14 = v4298;

    // 0x1806e4007: add r8, r11
    r8 = v3909;

    // 0x1806e400e: imul r14, r9
    r14 = v4317;

    // 0x1806e4012: sub rcx, qword ptr [rbp - 0x18]
    rcx = t19;

    // 0x1806e4016: mov rsi, rcx
    rsi = v4348;

    // 0x1806e40af: mov rsi, r13
    rsi = v3898;

    // 0x1806e40b9: mov rcx, rsi
    rcx = v4547;

    // 0x1806e40c0: mov rdx, rsi
    rdx = v4547;

    // 0x1806e40d7: mov rdi, r13
    rdi = v3898;

    // 0x1806e40e1: mov rcx, rdi
    rcx = v4594;

    // 0x1806e40e8: mov r10, rdi
    r10 = v4594;

    // 0x1806e411a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2848;

    // 0x1806e413a: mov rdx, r11
    rdx = v4664;

    // 0x1806e414c: mov r8, r10
    r8 = v4656;

    // 0x1806e416f: mov rcx, rdx
    rcx = v4791;

    // 0x1806e4187: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4325;

    // 0x1806e418b: mov rcx, qword ptr [r14 + rcx]
    rcx = v3651;

    // 0x1806e41a9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2999;

    // 0x1806e4201: mov r8, qword ptr [rbp - 0x50]
    r8 = v2850;

    // 0x1806e4208: mov rdi, r9
    rdi = v4866;

    // 0x1806e420b: sub rdi, rcx
    rdi = t20;

    // 0x1806e420e: add rdi, rax
    rdi = t21;

    // 0x1806e4216: lea rdx, [rsi + rcx]
    rdx = v4962;

    // 0x1806e421a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4298;

    // 0x1806e421e: sub rcx, rsi
    rcx = v5015;

    // 0x1806e4221: sub rdi, rsi
    rdi = v5001;

    // 0x1806e4224: mov rax, rcx
    rax = v5017;

    // 0x1806e4227: mov rsi, rcx
    rsi = v5017;

    // 0x1806e422a: imul rax, qword ptr [rbp - 0x20]
    rax = v5033;

    // 0x1806e422f: sub rdi, rax
    rdi = t22;

    // 0x1806e423c: add rcx, rdi
    rcx = t23;

    // 0x1806e4245: mov r11, qword ptr [rbp - 0x28]
    r11 = v4405;

    // 0x1806e4249: imul rcx, r11
    rcx = v5051;

    // 0x1806e424d: add rdx, rcx
    rdx = t24;

    // 0x1806e4257: sub rsi, rcx
    rsi = t25;

    // 0x1806e425a: mov r12, rsi
    r12 = v5100;

    // 0x1806e4267: mov rdx, r8
    rdx = v4982;

    // 0x1806e42c5: mov rcx, r13
    rcx = v5221;

    // 0x1806e42cc: mov rax, r13
    rax = v5221;

    // 0x1806e42ea: mov r9, qword ptr [rbp - 0x48]
    r9 = v2822;

    // 0x1806e42ee: mov r8, r9
    r8 = v5270;

    // 0x1806e42f1: xor r8, rdx
    r8 = t26;

    // 0x1806e42f4: imul r8, rdx
    r8 = t27;

    // 0x1806e42f8: mov rcx, r8
    rcx = v5281;

    // 0x1806e42fb: shr rcx, 0x3c
    rcx = t28;

    // 0x1806e42ff: mov rsi, r8
    rsi = v5281;

    // 0x1806e4302: shr rsi, 0x20
    rsi = t29;

    // 0x1806e4306: shr rsi, cl
    rsi = t30;

    // 0x1806e4316: xor rsi, r8
    rsi = t31;

    // 0x1806e4319: imul rsi, rdx
    rsi = t32;

    // 0x1806e4327: mov r8, r9
    r8 = v5270;

    // 0x1806e432a: mov r10, r9
    r10 = v5270;

    // 0x1806e432d: xor r8, rdx
    r8 = t33;

    // 0x1806e4330: imul r8, rdx
    r8 = t34;

    // 0x1806e4334: mov rcx, r8
    rcx = v5344;

    // 0x1806e4337: shr rcx, 0x3c
    rcx = t35;

    // 0x1806e433b: mov rax, r8
    rax = v5344;

    // 0x1806e433e: shr rax, 0x20
    rax = t36;

    // 0x1806e4342: shr rax, cl
    rax = t37;

    // 0x1806e4345: xor rax, r8
    rax = t38;

    // 0x1806e4348: imul rax, rdx
    rax = t39;

    // 0x1806e434c: xor rsi, rax
    rsi = t40;

    // 0x1806e4359: xor rdx, rsi
    rdx = t41;

    // 0x1806e4366: xor r9, r8
    r9 = t42;

    // 0x1806e4369: imul r9, r8
    r9 = t43;

    // 0x1806e436d: mov rcx, r9
    rcx = v5409;

    // 0x1806e4370: shr rcx, 0x3c
    rcx = t44;

    // 0x1806e4374: mov rsi, r9
    rsi = v5409;

    // 0x1806e4377: shr rsi, 0x20
    rsi = t45;

    // 0x1806e437b: shr rsi, cl
    rsi = t46;

    // 0x1806e437e: xor rsi, r9
    rsi = t47;

    // 0x1806e4381: imul rsi, r8
    rsi = t48;

    // 0x1806e4385: xor rsi, rax
    rsi = t49;

    // 0x1806e4392: mov r9, r10
    r9 = v5335;

    // 0x1806e4395: xor r9, r8
    r9 = t50;

    // 0x1806e4398: imul r9, r8
    r9 = t51;

    // 0x1806e439c: mov rcx, r9
    rcx = v5467;

    // 0x1806e439f: shr rcx, 0x3c
    rcx = t52;

    // 0x1806e43a3: mov r10, r9
    r10 = v5467;

    // 0x1806e43a6: shr r10, 0x20
    r10 = t53;

    // 0x1806e43aa: shr r10, cl
    r10 = t54;

    // 0x1806e43b7: xor rcx, rsi
    rcx = t55;

    // 0x1806e43ba: or rcx, rdx
    rcx = t56;

    // 0x1806e43bd: mov rdx, rcx
    rdx = v5505;

    // 0x1806e43c7: xor r10, r9
    r10 = t57;

    // 0x1806e43ca: imul r10, r8
    r10 = t58;

    // 0x1806e43ce: xor r10, rax
    r10 = t59;

    // 0x1806e43d1: mov r13, qword ptr [rbp - 0x90]
    r13 = v4375;

    // 0x1806e43e0: imul r14, r11
    r14 = v5204;

    // 0x1806e43e4: mov r12, r11
    r12 = v5075;

    // 0x1806e43fd: xor rax, r10
    rax = t60;

    // 0x1806e4400: sete cl
    rcx = t61;

    // 0x1806e4407: or rax, rdx
    rax = t62;

    // 0x1806e440f: setne al
    rax = t63;

    // 0x1806e4415: mov r14, rax
    r14 = v5625;

    // 0x1806e4429: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3077;

    // 0x1806e4430: mov rsi, r10
    rsi = v5647;

    // 0x1806e443a: mov rcx, rsi
    rcx = v5658;

    // 0x1806e4441: mov rax, rsi
    rax = v5658;

    // 0x1806e4455: mov r9, r10
    r9 = v5647;

    // 0x1806e4458: mov r11, r10
    r11 = v5647;

    // 0x1806e4462: mov rcx, r9
    rcx = v5700;

    // 0x1806e4469: mov r10, r9
    r10 = v5700;

    // 0x1806e449b: mov r8, r11
    r8 = v5691;

    // 0x1806e44a5: mov rcx, r8
    rcx = v5778;

    // 0x1806e44ac: mov r9, r8
    r9 = v5778;

    // 0x1806e44d1: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2850;

    // 0x1806e44d7: mov r14, qword ptr [rbp - 0x20]
    r14 = v2878;

    // 0x1806e44ec: sub r8, rdi
    r8 = v5862;

    // 0x1806e44ef: imul r8, rsi
    r8 = v5864;

    // 0x1806e4503: mov r9, r11
    r9 = v5691;

    // 0x1806e450d: mov rcx, r9
    rcx = v5896;

    // 0x1806e4514: mov r10, r9
    r10 = v5896;

    // 0x1806e4525: mov rsi, r14
    rsi = v5842;

    // 0x1806e4549: mov r10, rdx
    r10 = v5968;

    // 0x1806e455a: mov rdx, r11
    rdx = v5691;

    // 0x1806e4564: mov rcx, rdx
    rcx = v5999;

    // 0x1806e456b: mov rsi, rdx
    rsi = v5999;

    // 0x1806e457f: add r8, rdi
    r8 = v5872;

    // 0x1806e4596: add r15, r8
    r15 = v6046;

    // 0x1806e4599: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3025;

    // 0x1806e45a0: mov rsi, r10
    rsi = v6084;

    // 0x1806e45a3: xor rsi, r9
    rsi = v5988;

    // 0x1806e45aa: mov rcx, rsi
    rcx = v6095;

    // 0x1806e45b1: mov rdx, rsi
    rdx = v6095;

    // 0x1806e45c5: mov r8, r10
    r8 = v6084;

    // 0x1806e45c8: mov r11, r10
    r11 = v6084;

    // 0x1806e45cb: xor r8, rdi
    r8 = v6124;

    // 0x1806e45d2: mov rcx, r8
    rcx = v6137;

    // 0x1806e45d9: mov r10, r8
    r10 = v6137;

    // 0x1806e460b: mov r10, r11
    r10 = v6128;

    // 0x1806e460e: mov r8, r11
    r8 = v6128;

    // 0x1806e4611: xor r8, rdi
    r8 = v6204;

    // 0x1806e4618: mov rcx, r8
    rcx = v6217;

    // 0x1806e461f: mov r9, r8
    r9 = v6217;

    // 0x1806e4640: mov r11, rbx
    r11 = v5838;

    // 0x1806e4646: mov rax, r12
    rax = v5564;

    // 0x1806e4662: imul r12, rcx
    r12 = v6288;

    // 0x1806e467e: mov r8, r10
    r8 = v6206;

    // 0x1806e4681: xor r8, rdi
    r8 = v6333;

    // 0x1806e4688: mov rcx, r8
    rcx = v6344;

    // 0x1806e468f: mov r9, r8
    r9 = v6344;

    // 0x1806e46c9: mov rax, rdi
    rax = v6424;

    // 0x1806e46da: mov r8, r10
    r8 = v6206;

    // 0x1806e46dd: xor r8, rdi
    r8 = v6444;

    // 0x1806e46e4: mov rcx, r8
    rcx = v6455;

    // 0x1806e46eb: mov rsi, r8
    rsi = v6455;

    // 0x1806e470f: mov r9, r10
    r9 = v6206;

    // 0x1806e4712: xor r9, r8
    r9 = v6518;

    // 0x1806e4719: mov rcx, r9
    rcx = v6529;

    // 0x1806e4720: mov rdi, r9
    rdi = v6529;

    // 0x1806e4748: mov r8, r10
    r8 = v6206;

    // 0x1806e474b: mov rdx, r10
    rdx = v6206;

    // 0x1806e474e: xor r8, rsi
    r8 = v6579;

    // 0x1806e4755: mov rcx, r8
    rcx = v6592;

    // 0x1806e475c: mov r9, r8
    r9 = v6592;

    // 0x1806e4774: mov r11, r13
    r11 = v5543;

    // 0x1806e477a: lea r14, [r12 + rbx]
    r14 = v6309;

    // 0x1806e47af: mov r13, rsi
    r13 = v6708;

    // 0x1806e47c3: mov r9, r10
    r9 = v6206;

    // 0x1806e47c6: xor r9, rsi
    r9 = v6723;

    // 0x1806e47cd: mov rcx, r9
    rcx = v6734;

    // 0x1806e47d4: mov r10, r9
    r10 = v6734;

    // 0x1806e4805: mov r9, rdx
    r9 = v6583;

    // 0x1806e4808: xor r9, rsi
    r9 = v6797;

    // 0x1806e480f: mov rcx, r9
    rcx = v6808;

    // 0x1806e4816: mov r10, r9
    r10 = v6808;

    // 0x1806e4855: xor rdx, r9
    rdx = v6899;

    // 0x1806e485c: mov rcx, rdx
    rcx = v6908;

    // 0x1806e4863: mov r10, rdx
    r10 = v6908;

    // 0x1806e487e: mov rcx, r10
    rcx = v6948;

    // 0x1806e4887: sub rcx, rbx
    rcx = v6976;

    // 0x1806e488a: sub rcx, r8
    rcx = v6984;

    // 0x1806e48a1: add r14, r8
    r14 = v7010;

    // 0x1806e48b3: add r14, rax
    r14 = v7018;

    // 0x1806e48bd: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2809;

    // 0x1806e48c4: mov rax, qword ptr [rbp - 0x60]
    rax = v2943;

    // 0x1806e48c8: sub rdx, rax
    rdx = t64;

    // 0x1806e48cb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6296;

    // 0x1806e48d6: mov r10, qword ptr [rbp - 0x58]
    r10 = v6667;

    // 0x1806e48da: or rsi, r10
    rsi = v7083;

    // 0x1806e48dd: or rsi, rcx
    rsi = v7092;

    // 0x1806e48e0: or rsi, qword ptr [rbp - 0x10]
    rsi = v7099;

    // 0x1806e48e4: or rsi, qword ptr [rbp - 0x20]
    rsi = v7106;

    // 0x1806e48ef: imul rdx, rsi
    rdx = v7073;

    // 0x1806e48f3: add rdx, rax
    rdx = t65;

    // 0x1806e48fd: mov r13, qword ptr [rbp - 0x68]
    r13 = v2910;

    // 0x1806e4901: mov edi, r13d
    rdi = t66;

    // 0x1806e4909: and edi, edx
    rdi = t67;

    // 0x1806e4911: mov eax, r13d
    rax = t68;

    // 0x1806e4914: and eax, r9d
    rax = t69;

    // 0x1806e4917: add eax, eax
    rax = t70;

    // 0x1806e4919: add r9d, r13d
    r9 = t71;

    // 0x1806e491c: and r9d, edx
    r9 = t72;

    // 0x1806e491f: neg eax
    rax = t73;

    // 0x1806e4921: lea ecx, [rax + r13]
    rcx = t74;

    // 0x1806e4925: add ecx, 0x7e9bdac
    rcx = t75;

    // 0x1806e492b: and ecx, edx
    rcx = t76;

    // 0x1806e492d: mov r8, r13
    r8 = v7154;

    // 0x1806e4930: shr r8, 0x1d
    r8 = t77;

    // 0x1806e4934: mov esi, r8d
    rsi = t78;

    // 0x1806e4937: and esi, edx
    rsi = t79;

    // 0x1806e493e: mov rdx, r13
    rdx = v7154;

    // 0x1806e4941: shr rdx, 0x1c
    rdx = t80;

    // 0x1806e4945: mov r15d, edx
    r15 = t81;

    // 0x1806e4948: and r15d, 0x4434e94
    r15 = t82;

    // 0x1806e4955: seta r11b
    r11 = t83;

    // 0x1806e495c: mov r14d, r8d
    r14 = t84;

    // 0x1806e495f: adc r14d, 0x1221a74a
    r14 = t85;

    // 0x1806e4966: mov rax, qword ptr [rbp - 0x118]
    rax = v5081;

    // 0x1806e496d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5545;

    // 0x1806e4971: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5566;

    // 0x1806e497c: mov edi, r14d
    rdi = t85;

    // 0x1806e497f: sub edi, r15d
    rdi = t86;

    // 0x1806e4982: sub edi, r11d
    rdi = t87;

    // 0x1806e4985: mov r12d, edi
    r12 = t87;

    // 0x1806e4988: shl rdi, 0x1d
    rdi = t88;

    // 0x1806e498c: or rcx, rdi
    rcx = t89;

    // 0x1806e498f: and r12d, ebx
    r12 = t90;

    // 0x1806e4992: mov r9, r13
    r9 = v7154;

    // 0x1806e4995: shr r13, 0x3a
    r13 = t91;

    // 0x1806e4999: shr r9, 0x39
    r9 = t92;

    // 0x1806e499d: mov eax, r9d
    rax = t93;

    // 0x1806e49a0: and al, 0x29
    rax = t94;

    // 0x1806e49a2: and r14d, ebx
    r14 = t95;

    // 0x1806e49a8: seta r12b
    r12 = t96;

    // 0x1806e49ac: or r15d, r11d
    r15 = t97;

    // 0x1806e49af: sete r15b
    r15 = t98;

    // 0x1806e49b3: and r11b, r15b
    r11 = t99;

    // 0x1806e49b6: or r11b, r12b
    r11 = t100;

    // 0x1806e49b9: add r11b, al
    r11 = t101;

    // 0x1806e49bf: mov eax, r13d
    rax = t102;

    // 0x1806e49c2: adc al, 0
    rax = t103;

    // 0x1806e49c4: sub al, r11b
    rax = t104;

    // 0x1806e49c7: add al, 0x14
    rax = t105;

    // 0x1806e49c9: movzx eax, al
    rax = t106;

    // 0x1806e49cc: shl rax, 0x3a
    rax = t107;

    // 0x1806e49da: and rcx, rsi
    rcx = t108;

    // 0x1806e49dd: or rcx, rax
    rcx = t109;

    // 0x1806e49ea: sete al
    rax = t110;

    // 0x1806e49ed: mov r11, qword ptr [rbp - 0x18]
    r11 = v5601;

    // 0x1806e49f1: and r11d, eax
    r11 = t111;

    // 0x1806e49f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6424;

    // 0x1806e49fc: or rdi, qword ptr [rbp - 0x88]
    rdi = v6296;

    // 0x1806e4a07: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4064;

    // 0x1806e4a16: mov rax, r11
    rax = v7535;

    // 0x1806e4a19: mov r11, qword ptr [rbp - 0x30]
    r11 = v5844;

    // 0x1806e4a1d: or rax, r11
    rax = t112;

    // 0x1806e4a20: or rax, qword ptr [rbp - 0x20]
    rax = v7597;

    // 0x1806e4a24: or rax, rdi
    rax = t113;

    // 0x1806e4a27: or rax, qword ptr [rbp - 0xb8]
    rax = t114;

    // 0x1806e4a2e: or rax, rsi
    rax = t115;

    // 0x1806e4a31: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2822;

    // 0x1806e4a35: sub rsi, rcx
    rsi = t116;

    // 0x1806e4a38: imul rsi, rax
    rsi = t117;

    // 0x1806e4a46: mov r15, qword ptr [rbp - 0x50]
    r15 = v2850;

    // 0x1806e4a4d: sub rax, rcx
    rax = t118;

    // 0x1806e4a50: add rcx, rsi
    rcx = t119;

    // 0x1806e4a53: sub rax, rsi
    rax = t120;

    // 0x1806e4a60: add rsi, rax
    rsi = t121;

    // 0x1806e4a63: mov rax, qword ptr [rbp - 0x28]
    rax = v7028;

    // 0x1806e4a67: or rax, r10
    rax = v7090;

    // 0x1806e4a72: add rsi, rcx
    rsi = v7665;

    // 0x1806e4a7e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2910;

    // 0x1806e4a82: mov eax, ecx
    rax = t122;

    // 0x1806e4a84: and eax, esi
    rax = t123;

    // 0x1806e4a86: add eax, eax
    rax = t124;

    // 0x1806e4a88: lea r12d, [rcx + rsi]
    r12 = t125;

    // 0x1806e4a8c: and r12d, ebx
    r12 = t126;

    // 0x1806e4a8f: neg eax
    rax = t127;

    // 0x1806e4a91: lea edi, [rcx + rax]
    rdi = t128;

    // 0x1806e4a94: add edi, 0x4825f52
    rdi = t129;

    // 0x1806e4a9a: and edi, ebx
    rdi = t130;

    // 0x1806e4a9c: and edx, 0x1963a774
    rdx = t131;

    // 0x1806e4aa7: setb al
    rax = t132;

    // 0x1806e4ab0: seta r14b
    r14 = t133;

    // 0x1806e4ab4: add r8d, eax
    r8 = t134;

    // 0x1806e4abc: lea r12d, [r8 + rsi]
    r12 = t135;

    // 0x1806e4ac0: mov ecx, r12d
    rcx = t135;

    // 0x1806e4ac3: and ecx, ebx
    rcx = t136;

    // 0x1806e4ac5: sub r12d, edx
    r12 = t137;

    // 0x1806e4ac8: sub r12d, r14d
    r12 = t138;

    // 0x1806e4acb: and ebx, r12d
    rbx = t139;

    // 0x1806e4ace: shl r12, 0x1d
    r12 = t140;

    // 0x1806e4ad2: or rdi, r12
    rdi = t141;

    // 0x1806e4ad5: and r9b, 0xe
    r9 = t142;

    // 0x1806e4adb: setb sil
    rsi = t143;

    // 0x1806e4ae6: sete r8b
    r8 = t144;

    // 0x1806e4aea: and al, r8b
    rax = t145;

    // 0x1806e4aed: or al, sil
    rax = t146;

    // 0x1806e4af2: seta cl
    rcx = t147;

    // 0x1806e4af5: or edx, r14d
    rdx = t148;

    // 0x1806e4af8: neg edx
    rdx = t149;

    // 0x1806e4b00: sete dl
    rdx = t150;

    // 0x1806e4b03: and r14b, dl
    r14 = t151;

    // 0x1806e4b06: or r14b, cl
    r14 = t152;

    // 0x1806e4b09: or r14b, r9b
    r14 = t153;

    // 0x1806e4b0c: add al, r13b
    rax = t154;

    // 0x1806e4b0f: sub al, r14b
    rax = t155;

    // 0x1806e4b1c: and rdi, rcx
    rdi = t156;

    // 0x1806e4b1f: add al, 0x27
    rax = t157;

    // 0x1806e4b21: movzx eax, al
    rax = t158;

    // 0x1806e4b24: shl rax, 0x3a
    rax = t159;

    // 0x1806e4b28: or rdi, rax
    rdi = t160;

    // 0x1806e4b2b: mov rax, qword ptr [rbp - 0x18]
    rax = v7535;

    // 0x1806e4b2f: mov r13, qword ptr [rbp - 0xe0]
    r13 = v7113;

    // 0x1806e4b36: or rax, r13
    rax = t161;

    // 0x1806e4b39: or rax, qword ptr [rbp - 0xb8]
    rax = t162;

    // 0x1806e4b40: or rax, qword ptr [rbp - 0x40]
    rax = t163;

    // 0x1806e4b44: mov r8, rax
    r8 = v8070;

    // 0x1806e4b65: mov rcx, qword ptr [rbp - 0x160]
    rcx = v2984;

    // 0x1806e4b6c: mov rdx, rcx
    rdx = v8109;

    // 0x1806e4b6f: sub rcx, rax
    rcx = t164;

    // 0x1806e4b7c: add rax, rcx
    rax = t165;

    // 0x1806e4b7f: imul rax, r8
    rax = t166;

    // 0x1806e4b83: add rax, rsi
    rax = t167;

    // 0x1806e4b8a: sub rsi, rdi
    rsi = t168;

    // 0x1806e4b8d: mov r10, qword ptr [rbp - 0x98]
    r10 = v5625;

    // 0x1806e4b98: add rsi, rdi
    rsi = v8045;

    // 0x1806e4ba8: sub rdi, rsi
    rdi = t169;

    // 0x1806e4bb5: add rcx, rdi
    rcx = t170;

    // 0x1806e4bc5: mov r12, qword ptr [rbp - 0x168]
    r12 = v3580;

    // 0x1806e4bcc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2848;

    // 0x1806e4bd6: sub r8, rsi
    r8 = t171;

    // 0x1806e4bd9: add r8, rdi
    r8 = t172;

    // 0x1806e4bdc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5968;

    // 0x1806e4be0: or rdi, r11
    rdi = v7595;

    // 0x1806e4be3: imul rcx, rdi
    rcx = v8195;

    // 0x1806e4be7: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2809;

    // 0x1806e4bee: sub r9, rsi
    r9 = t173;

    // 0x1806e4bf1: sub r9, rcx
    r9 = t174;

    // 0x1806e4bf4: mov rax, qword ptr [rbp - 0x10]
    rax = v7555;

    // 0x1806e4bf8: imul r9, rax
    r9 = v8263;

    // 0x1806e4bfc: sub r8, rcx
    r8 = t175;

    // 0x1806e4bff: sub r8, r9
    r8 = t176;

    // 0x1806e4c02: mov rbx, r9
    rbx = v8273;

    // 0x1806e4c0f: add r9, r8
    r9 = t177;

    // 0x1806e4c12: mov r11, qword ptr [rbp - 0x70]
    r11 = v3012;

    // 0x1806e4c16: mov r8, qword ptr [rbp - 0x68]
    r8 = v2910;

    // 0x1806e4c1a: sub r11, r8
    r11 = t178;

    // 0x1806e4c1d: imul r11, r13
    r11 = v8309;

    // 0x1806e4c21: add r11, r8
    r11 = t179;

    // 0x1806e4c28: sub r8, rsi
    r8 = t180;

    // 0x1806e4c2b: sub r8, rcx
    r8 = t181;

    // 0x1806e4c2e: add rcx, rsi
    rcx = t182;

    // 0x1806e4c31: sub r8, rbx
    r8 = t183;

    // 0x1806e4c34: add rcx, rbx
    rcx = t184;

    // 0x1806e4c37: mov r13, qword ptr [rbp - 0x58]
    r13 = v6667;

    // 0x1806e4c3f: sub r8, r9
    r8 = v8364;

    // 0x1806e4c42: add rcx, r9
    rcx = v8372;

    // 0x1806e4c45: mov r14, qword ptr [rbp - 0x28]
    r14 = v7028;

    // 0x1806e4c4d: add rcx, r8
    rcx = v8394;

    // 0x1806e4c71: mov r15, qword ptr [rbp - 0x60]
    r15 = v2943;

    // 0x1806e4c75: sub r9, r15
    r9 = t185;

    // 0x1806e4c78: mov rbx, r10
    rbx = v8162;

    // 0x1806e4c7f: lea rsi, [r15 + r9]
    rsi = v8442;

    // 0x1806e4c83: mov r10, qword ptr [rbp - 0x180]
    r10 = v2958;

    // 0x1806e4c8a: sub r10, rsi
    r10 = t186;

    // 0x1806e4c8d: sub rdx, rsi
    rdx = t187;

    // 0x1806e4ca1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3025;

    // 0x1806e4ca8: add r12, rsi
    r12 = v8216;

    // 0x1806e4cb2: add rsi, qword ptr [rbp - 0xa0]
    rsi = v3077;

    // 0x1806e4cb9: mov r11, qword ptr [rbp - 0x130]
    r11 = v5167;

    // 0x1806e4cca: sub rsi, r11
    rsi = v8523;

    // 0x1806e4ccd: imul rsi, rdi
    rsi = v8535;

    // 0x1806e4cd1: mov r8, rdi
    r8 = v8242;

    // 0x1806e4cd4: imul r8, r10
    r8 = v8462;

    // 0x1806e4cd8: sub rdx, r8
    rdx = t188;

    // 0x1806e4cdb: mov rbx, rax
    rbx = v8271;

    // 0x1806e4cde: imul rdx, rax
    rdx = v8553;

    // 0x1806e4ce2: sub r10, r8
    r10 = t189;

    // 0x1806e4ce5: sub r10, rdx
    r10 = t190;

    // 0x1806e4ce8: lea rdi, [r9 + r8]
    rdi = v8549;

    // 0x1806e4cec: add r8, r15
    r8 = t191;

    // 0x1806e4cef: add r8, r9
    r8 = v8585;

    // 0x1806e4cf2: add rdi, rdx
    rdi = t192;

    // 0x1806e4cf5: add r8, rdx
    r8 = t193;

    // 0x1806e4cf8: mov rdx, r10
    rdx = v8575;

    // 0x1806e4cff: add rdi, rdx
    rdi = v8601;

    // 0x1806e4d02: add r8, rdx
    r8 = v8609;

    // 0x1806e4d05: neg rdi
    rdi = t194;

    // 0x1806e4d0c: add r8, rdi
    r8 = v8631;

    // 0x1806e4d0f: mov r14, qword ptr [rbp - 0x188]
    r14 = v2971;

    // 0x1806e4d16: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4847;

    // 0x1806e4d1d: sub r14, rdx
    r14 = t195;

    // 0x1806e4d20: imul r14, qword ptr [rbp - 0x18]
    r14 = t196;

    // 0x1806e4d25: add r14, rdx
    r14 = t197;

    // 0x1806e4d28: mov rax, qword ptr [rbp - 0x48]
    rax = v7693;

    // 0x1806e4d2c: or rax, rbx
    rax = v8561;

    // 0x1806e4d2f: mov r13, rbx
    r13 = v8561;

    // 0x1806e4d32: mov rdx, r12
    rdx = v8490;

    // 0x1806e4d35: sub rdx, r11
    rdx = v8694;

    // 0x1806e4d3b: imul rdx, rax
    rdx = v8704;

    // 0x1806e4d3f: add r11, qword ptr [rbp - 0x178]
    r11 = v3632;

    // 0x1806e4d4c: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3064;

    // 0x1806e4d64: mov r9, qword ptr [rbp - 0x198]
    r9 = v3051;

    // 0x1806e4d84: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4375;

    // 0x1806e4d91: mov r10, qword ptr [rbp - 0x108]
    r10 = v6708;

    // 0x1806e4d9d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2850;

    // 0x1806e4daa: mov r15b, byte ptr [rbp - 2]
    r15 = t198;

    // 0x1806e4db1: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6400;

    // 0x1806e4dc9: mov rax, qword ptr [rbp - 0xf8]
    rax = v7050;

    // 0x1806e4dd8: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x1806e4de3: mov rax, qword ptr [rbp - 0xf0]
    rax = v7135;

    // 0x1806e4def: mov rax, qword ptr [rbp - 0x38]
    rax = v7715;

    // 0x1806e4e0d: mov rax, qword ptr [rbp - 0x40]
    rax = v8135;

    // 0x1806e4e19: mov rax, qword ptr [rbp - 0x70]
    rax = v8321;

    // 0x1806e4e25: setne al
    rax = t199;

    // 0x1806e4e28: or al, r15b
    rax = t199;

    // 0x1806e4e2b: and al, bl
    rax = t200;

    // 0x1806e4e30: or rax, r10
    rax = v8820;

    // 0x1806e4e3a: or rdx, r9
    rdx = v8978;

    // 0x1806e4e3d: add rax, qword ptr [rbp - 0xc8]
    rax = v4498;

    // 0x1806e4e96: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5625;

    // 0x1806e4eb9: add rdx, rcx
    rdx = v9090;

    // 0x1806e4ebc: imul rdx, qword ptr [rbp - 0x30]
    rdx = v9092;

    // 0x1806e4ed6: sub rcx, r8
    rcx = v9104;

    // 0x1806e4ee6: imul r9, r13
    r9 = v9136;

    // 0x1806e4eff: sub rcx, r10
    rcx = v9148;

    // 0x1806e4f0a: add rax, qword ptr [rbp - 0x78]
    rax = v2835;

    // 0x1806e4f11: add rax, r8
    rax = v9198;

    // 0x1806e4f17: add rax, r10
    rax = v9214;

    // 0x1806e4f1a: add rax, rcx
    rax = v9222;

    // 0x1806e4f34: pop rbp
    rbp = v2057;

    // 0x1803b398c: mov rsp, r12
    rsp = v8855;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8868;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8881;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8408;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8651;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8675;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8927;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8940;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8732;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18009c515: mov rsi, rcx
    rsi = v9296;

    // 0x18009c52c: mov r8, rdx
    r8 = v9298;

    // 0x18009c52f: imul r8, rax
    r8 = t201;

    // 0x18009c533: mov r15, r8
    r15 = v9460;

    // 0x18009c536: shr r15, 0x20
    r15 = t202;

    // 0x18009c53a: mov rcx, r8
    rcx = v9460;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t203;

    // 0x18009c541: shr r15, cl
    r15 = t204;

    // 0x18009c544: xor r15, r8
    r15 = t205;

    // 0x18009c547: imul r15, rax
    r15 = t206;

    // 0x18009c54b: xor r15, rdx
    r15 = t207;

    // 0x18009c569: imul rax, r15
    rax = t208;

    // 0x18009c577: xor rdi, rdx
    rdi = t209;

    // 0x18009c57a: xor rdi, rax
    rdi = t210;

    // 0x18009c587: imul rax, r15
    rax = t211;

    // 0x18009c595: xor rbx, rax
    rbx = t212;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t213;

    // 0x18009c5eb: sub rax, r15
    rax = t214;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v9539;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v9554;

    // 0x18009c5f8: pop rbx
    rbx = v9316;

    // 0x18009c5f9: pop rdi
    rdi = v9282;

    // 0x18009c5fa: pop rsi
    rsi = v9324;

    // 0x18009c5fb: pop r12
    r12 = v9318;

    // 0x18009c5fd: pop r13
    r13 = v9328;

    // 0x18009c5ff: pop r14
    r14 = v9308;

    // 0x18009c601: pop r15
    r15 = v9304;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee7f = t222;
    *(uint8_t*)0x7fff001fee7e = t223;
    *(uint8_t*)0x7fff001fee7d = t224;
    *(uint8_t*)0x7fff001fee7c = t225;
    *(uint8_t*)0x7fff001fee7b = t226;
    *(uint8_t*)0x7fff001fee7a = t227;
    *(uint8_t*)0x7fff001fee79 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001feebf = t236;
    *(uint8_t*)0x7fff001feebe = t237;
    *(uint8_t*)0x7fff001feebd = t238;
    *(uint8_t*)0x7fff001feebc = t239;
    *(uint8_t*)0x7fff001feebb = t240;
    *(uint8_t*)0x7fff001feeba = t241;
    *(uint8_t*)0x7fff001feeb9 = t242;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t243;
    *(uint8_t*)0x7fff001feec6 = t244;
    *(uint8_t*)0x7fff001feec5 = t245;
    *(uint8_t*)0x7fff001feec4 = t246;
    *(uint8_t*)0x7fff001feec3 = t247;
    *(uint8_t*)0x7fff001feec2 = t248;
    *(uint8_t*)0x7fff001feec1 = t249;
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
    *(uint8_t*)0x7fff001feee7 = t250;
    *(uint8_t*)0x7fff001feee6 = t251;
    *(uint8_t*)0x7fff001feee5 = t252;
    *(uint8_t*)0x7fff001feee4 = t253;
    *(uint8_t*)0x7fff001feee3 = t254;
    *(uint8_t*)0x7fff001feee2 = t255;
    *(uint8_t*)0x7fff001feee1 = t256;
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
    *(uint8_t*)0x7fff001feeff = t257;
    *(uint8_t*)0x7fff001feefe = t258;
    *(uint8_t*)0x7fff001feefd = t259;
    *(uint8_t*)0x7fff001feefc = t260;
    *(uint8_t*)0x7fff001feefb = t261;
    *(uint8_t*)0x7fff001feefa = t262;
    *(uint8_t*)0x7fff001feef9 = t263;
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
    *(uint8_t*)0x7fff001fef0f = t264;
    *(uint8_t*)0x7fff001fef0e = t265;
    *(uint8_t*)0x7fff001fef0d = t266;
    *(uint8_t*)0x7fff001fef0c = t267;
    *(uint8_t*)0x7fff001fef0b = t268;
    *(uint8_t*)0x7fff001fef0a = t269;
    *(uint8_t*)0x7fff001fef09 = t270;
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
    *(uint8_t*)0x7fff001fef37 = t271;
    *(uint8_t*)0x7fff001fef36 = t272;
    *(uint8_t*)0x7fff001fef35 = t273;
    *(uint8_t*)0x7fff001fef34 = t274;
    *(uint8_t*)0x7fff001fef33 = t275;
    *(uint8_t*)0x7fff001fef32 = t276;
    *(uint8_t*)0x7fff001fef31 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef7f = t285;
    *(uint8_t*)0x7fff001fef7e = t286;
    *(uint8_t*)0x7fff001fef7d = t287;
    *(uint8_t*)0x7fff001fef7c = t288;
    *(uint8_t*)0x7fff001fef7b = t289;
    *(uint8_t*)0x7fff001fef7a = t290;
    *(uint8_t*)0x7fff001fef79 = t291;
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
    *(uint8_t*)0x7fff001fefbf = t292;
    *(uint8_t*)0x7fff001fefbe = t293;
    *(uint8_t*)0x7fff001fefbd = t294;
    *(uint8_t*)0x7fff001fefbc = t295;
    *(uint8_t*)0x7fff001fefbb = t296;
    *(uint8_t*)0x7fff001fefba = t297;
    *(uint8_t*)0x7fff001fefb9 = t298;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f4bac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18147dcc2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18147dcdc: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x1806e3abb: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806e3aca: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x8c;
    *(uint8_t*)0x7fff001fed5e = 0x26;
    *(uint8_t*)0x7fff001fed5d = 0x23;
    *(uint8_t*)0x7fff001fed5c = 0x29;
    *(uint8_t*)0x7fff001fed5b = 0x3f;
    *(uint8_t*)0x7fff001fed5a = 0x22;
    *(uint8_t*)0x7fff001fed59 = 0x3a;
    *(uint64_t*)0x7fff001fed58 = v2796;

    // 0x1806e3ad6: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v2809;

    // 0x1806e3ae2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t306;
    *(uint8_t*)0x7fff001fedee = t307;
    *(uint8_t*)0x7fff001feded = t308;
    *(uint8_t*)0x7fff001fedec = t309;
    *(uint8_t*)0x7fff001fedeb = t310;
    *(uint8_t*)0x7fff001fedea = t311;
    *(uint8_t*)0x7fff001fede9 = t312;
    *(uint64_t*)0x7fff001fede8 = v2822;

    // 0x1806e3aeb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x1806e3b19: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x782877195776c290;

    // 0x1806e3b42: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v2910;

    // 0x1806e3b58: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t320;
    *(uint8_t*)0x7fff001fedd6 = t321;
    *(uint8_t*)0x7fff001fedd5 = t322;
    *(uint8_t*)0x7fff001fedd4 = t323;
    *(uint8_t*)0x7fff001fedd3 = t324;
    *(uint8_t*)0x7fff001fedd2 = t325;
    *(uint8_t*)0x7fff001fedd1 = t326;
    *(uint64_t*)0x7fff001fedd0 = v2943;

    // 0x1806e3b6c: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t327;
    *(uint8_t*)0x7fff001fecb6 = t328;
    *(uint8_t*)0x7fff001fecb5 = t329;
    *(uint8_t*)0x7fff001fecb4 = t330;
    *(uint8_t*)0x7fff001fecb3 = t331;
    *(uint8_t*)0x7fff001fecb2 = t332;
    *(uint8_t*)0x7fff001fecb1 = t333;
    *(uint64_t*)0x7fff001fecb0 = v2958;

    // 0x1806e3b7b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t334;
    *(uint8_t*)0x7fff001fecae = t335;
    *(uint8_t*)0x7fff001fecad = t336;
    *(uint8_t*)0x7fff001fecac = t337;
    *(uint8_t*)0x7fff001fecab = t338;
    *(uint8_t*)0x7fff001fecaa = t339;
    *(uint8_t*)0x7fff001feca9 = t340;
    *(uint64_t*)0x7fff001feca8 = v2971;

    // 0x1806e3b8a: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t341;
    *(uint8_t*)0x7fff001fecd6 = t342;
    *(uint8_t*)0x7fff001fecd5 = t343;
    *(uint8_t*)0x7fff001fecd4 = t344;
    *(uint8_t*)0x7fff001fecd3 = t345;
    *(uint8_t*)0x7fff001fecd2 = t346;
    *(uint8_t*)0x7fff001fecd1 = t347;
    *(uint64_t*)0x7fff001fecd0 = v2984;

    // 0x1806e3ba1: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t348;
    *(uint8_t*)0x7fff001fee1e = t349;
    *(uint8_t*)0x7fff001fee1d = t350;
    *(uint8_t*)0x7fff001fee1c = t351;
    *(uint8_t*)0x7fff001fee1b = t352;
    *(uint8_t*)0x7fff001fee1a = t353;
    *(uint8_t*)0x7fff001fee19 = t354;
    *(uint64_t*)0x7fff001fee18 = v2999;

    // 0x1806e3bad: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t355;
    *(uint8_t*)0x7fff001fedc6 = t356;
    *(uint8_t*)0x7fff001fedc5 = t357;
    *(uint8_t*)0x7fff001fedc4 = t358;
    *(uint8_t*)0x7fff001fedc3 = t359;
    *(uint8_t*)0x7fff001fedc2 = t360;
    *(uint8_t*)0x7fff001fedc1 = t361;
    *(uint64_t*)0x7fff001fedc0 = v3012;

    // 0x1806e3bb9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3025;

    // 0x1806e3bc8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x1806e3bd4: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3051;

    // 0x1806e3be3: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3064;

    // 0x1806e3bf3: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3077;

    // 0x1806e3c04: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001fec87 = t369;
    *(uint8_t*)0x7fff001fec86 = t370;
    *(uint8_t*)0x7fff001fec85 = t371;
    *(uint8_t*)0x7fff001fec84 = t372;
    *(uint8_t*)0x7fff001fec83 = t373;
    *(uint8_t*)0x7fff001fec82 = t374;
    *(uint8_t*)0x7fff001fec81 = t375;
    *(uint64_t*)0x7fff001fec80 = v2956;

    // 0x1806e3c3c: mov qword ptr [rdi + rdx], r13
    *(uint8_t*)0x7fff001fec87 = t327;
    *(uint8_t*)0x7fff001fec86 = t328;
    *(uint8_t*)0x7fff001fec85 = t329;
    *(uint8_t*)0x7fff001fec84 = t330;
    *(uint8_t*)0x7fff001fec83 = t331;
    *(uint8_t*)0x7fff001fec82 = t332;
    *(uint8_t*)0x7fff001fec81 = t333;
    *(uint64_t*)0x7fff001fec80 = v2958;

    // 0x1806e3c74: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fec87 = t355;
    *(uint8_t*)0x7fff001fec86 = t356;
    *(uint8_t*)0x7fff001fec85 = t357;
    *(uint8_t*)0x7fff001fec84 = t358;
    *(uint8_t*)0x7fff001fec83 = t359;
    *(uint8_t*)0x7fff001fec82 = t360;
    *(uint8_t*)0x7fff001fec81 = t361;
    *(uint64_t*)0x7fff001fec80 = v3012;

    // 0x1806e3cac: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fec80 = v2997;

    // 0x1806e3ce4: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fec87 = t348;
    *(uint8_t*)0x7fff001fec86 = t349;
    *(uint8_t*)0x7fff001fec85 = t350;
    *(uint8_t*)0x7fff001fec84 = t351;
    *(uint8_t*)0x7fff001fec83 = t352;
    *(uint8_t*)0x7fff001fec82 = t353;
    *(uint8_t*)0x7fff001fec81 = t354;
    *(uint64_t*)0x7fff001fec80 = v2999;

    // 0x1806e3d1c: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7fff001fec87 = t299;
    *(uint8_t*)0x7fff001fec86 = t300;
    *(uint8_t*)0x7fff001fec85 = t301;
    *(uint8_t*)0x7fff001fec84 = t302;
    *(uint8_t*)0x7fff001fec83 = t303;
    *(uint8_t*)0x7fff001fec82 = t304;
    *(uint8_t*)0x7fff001fec81 = t305;
    *(uint64_t*)0x7fff001fec80 = v2809;

    // 0x1806e3d58: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fec87 = t376;
    *(uint8_t*)0x7fff001fec86 = t377;
    *(uint8_t*)0x7fff001fec85 = t378;
    *(uint8_t*)0x7fff001fec84 = t379;
    *(uint8_t*)0x7fff001fec83 = t380;
    *(uint8_t*)0x7fff001fec82 = t381;
    *(uint8_t*)0x7fff001fec81 = t382;
    *(uint64_t*)0x7fff001fec80 = v3464;

    // 0x1806e3d83: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2848;

    // 0x1806e3d97: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001fec87 = t341;
    *(uint8_t*)0x7fff001fec86 = t342;
    *(uint8_t*)0x7fff001fec85 = t343;
    *(uint8_t*)0x7fff001fec84 = t344;
    *(uint8_t*)0x7fff001fec83 = t345;
    *(uint8_t*)0x7fff001fec82 = t346;
    *(uint8_t*)0x7fff001fec81 = t347;
    *(uint64_t*)0x7fff001fec80 = v2984;

    // 0x1806e3dcf: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x79;
    *(uint8_t*)0x7fff001fecce = 0x30;
    *(uint8_t*)0x7fff001feccd = 0x19;
    *(uint8_t*)0x7fff001feccc = 0x53;
    *(uint8_t*)0x7fff001feccb = 0xf1;
    *(uint8_t*)0x7fff001fecca = 0x40;
    *(uint8_t*)0x7fff001fecc9 = 0x83;
    *(uint64_t*)0x7fff001fecc8 = v3580;

    // 0x1806e3dd9: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xc7;
    *(uint8_t*)0x7fff001fecc6 = 0x18;
    *(uint8_t*)0x7fff001fecc5 = 0xd3;
    *(uint8_t*)0x7fff001fecc4 = 0x1a;
    *(uint8_t*)0x7fff001fecc3 = 0x97;
    *(uint8_t*)0x7fff001fecc2 = 0x81;
    *(uint8_t*)0x7fff001fecc1 = 0xd6;
    *(uint64_t*)0x7fff001fecc0 = v3599;

    // 0x1806e3df4: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec80 = v3561;

    // 0x1806e3dfb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x86;
    *(uint8_t*)0x7fff001fecbe = 0xd0;
    *(uint8_t*)0x7fff001fecbd = 0x66;
    *(uint8_t*)0x7fff001fecbc = 0xab;
    *(uint8_t*)0x7fff001fecbb = 0xe;
    *(uint8_t*)0x7fff001fecba = 0xdf;
    *(uint8_t*)0x7fff001fecb9 = 0x6c;
    *(uint64_t*)0x7fff001fecb8 = v3632;

    // 0x1806e3e41: mov ecx, edi
    *(bytes<0>*)<sym> = t383;

    // 0x1806e3e43: and ecx, r11d
    *(bytes<0>*)<sym> = t384;

    // 0x1806e3e46: lea eax, [rdi + 0x18]
    *(bytes<0>*)<sym> = t385;

    // 0x1806e3e49: and eax, r11d
    *(bytes<0>*)<sym> = t386;

    // 0x1806e3e56: mov edi, esi
    *(bytes<0>*)<sym> = t387;

    // 0x1806e3e58: and edi, r11d
    *(bytes<0>*)<sym> = t388;

    // 0x1806e3e5b: cmp eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1806e3e5d: adc esi, 0
    *(bytes<0>*)<sym> = t390;

    // 0x1806e3e6a: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001fec87 = 0x86;
    *(uint8_t*)0x7fff001fec86 = 0xd0;
    *(uint8_t*)0x7fff001fec85 = 0x66;
    *(uint8_t*)0x7fff001fec84 = 0xab;
    *(uint8_t*)0x7fff001fec83 = 0xe;
    *(uint8_t*)0x7fff001fec82 = 0xdf;
    *(uint8_t*)0x7fff001fec81 = 0x6c;
    *(uint64_t*)0x7fff001fec80 = v3651;

    // 0x1806e3e77: and ecx, r11d
    *(bytes<0>*)<sym> = t391;

    // 0x1806e3e81: cmp ecx, edi
    *(bytes<0>*)<sym> = t392;

    // 0x1806e3e86: movzx ecx, dl
    *(bytes<0>*)<sym> = t393;
    *(bytes<0>*)<sym> = t394;

    // 0x1806e3eaa: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2878;

    // 0x1806e3f49: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4064;

    // 0x1806e3f8e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4151;

    // 0x1806e3fd8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xde639ace4acc5ca9;

    // 0x1806e3fde: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4255;

    // 0x1806e3fef: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4272;

    // 0x1806e4000: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4298;

    // 0x1806e400a: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4325;

    // 0x1806e4025: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe64fc722e83c24ec;

    // 0x1806e402b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4375;

    // 0x1806e403e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4cd3d901288021c4;

    // 0x1806e4044: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4405;

    // 0x1806e4052: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4cd3d901288021c3;

    // 0x1806e4055: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xbb;
    *(uint8_t*)0x7fff001fede6 = 0x38;
    *(uint8_t*)0x7fff001fede5 = 0x77;
    *(uint8_t*)0x7fff001fede4 = 0x5a;
    *(uint8_t*)0x7fff001fede3 = 0x27;
    *(uint8_t*)0x7fff001fede2 = 0xdc;
    *(uint8_t*)0x7fff001fede1 = 0x99;
    *(uint64_t*)0x7fff001fede0 = v2850;

    // 0x1806e405c: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806e4061: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x1806e407d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xbc;
    *(uint8_t*)0x7fff001fece6 = 0x12;
    *(uint8_t*)0x7fff001fece5 = 0x37;
    *(uint8_t*)0x7fff001fece4 = 0x47;
    *(uint8_t*)0x7fff001fece3 = 0x13;
    *(uint8_t*)0x7fff001fece2 = 0x12;
    *(uint8_t*)0x7fff001fece1 = 0x18;
    *(uint64_t*)0x7fff001fece0 = v4471;

    // 0x1806e4093: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x1806e409e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4517;

    // 0x1806e4155: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xed247d5e;

    // 0x1806e4167: cmp esi, 0x20
    *(bytes<0>*)<sym> = 0x12fb72a2;

    // 0x1806e4184: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfd552822;

    // 0x1806e418f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x86;
    *(uint8_t*)0x7fff001fecee = 0xd0;
    *(uint8_t*)0x7fff001feced = 0x66;
    *(uint8_t*)0x7fff001fecec = 0xab;
    *(uint8_t*)0x7fff001feceb = 0xe;
    *(uint8_t*)0x7fff001fecea = 0xdf;
    *(uint8_t*)0x7fff001fece9 = 0x6c;
    *(uint64_t*)0x7fff001fece8 = v4847;

    // 0x1806e41ad: movups xmmword ptr [r12 + r9], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1806e41b5: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x2aad7de;

    // 0x1806e41c5: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x2aed7d6;

    // 0x1806e4250: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t395;
    *(uint8_t*)0x7fff001fed1e = t396;
    *(uint8_t*)0x7fff001fed1d = t397;
    *(uint8_t*)0x7fff001fed1c = t398;
    *(uint8_t*)0x7fff001fed1b = t399;
    *(uint8_t*)0x7fff001fed1a = t400;
    *(uint8_t*)0x7fff001fed19 = t401;
    *(uint64_t*)0x7fff001fed18 = v5081;

    // 0x1806e427e: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x84;
    *(uint8_t*)0x7fff001fecf6 = 0xcf;
    *(uint8_t*)0x7fff001fecf5 = 0xc5;
    *(uint8_t*)0x7fff001fecf4 = 0x4d;
    *(uint8_t*)0x7fff001fecf3 = 0x94;
    *(uint8_t*)0x7fff001fecf2 = 0xcc;
    *(uint8_t*)0x7fff001fecf1 = 0x40;
    *(uint64_t*)0x7fff001fecf0 = v5131;

    // 0x1806e42a0: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x10;
    *(uint8_t*)0x7fff001fed02 = 0x99;
    *(uint8_t*)0x7fff001fed01 = 0xf8;
    *(uint64_t*)0x7fff001fed00 = v5167;

    // 0x1806e43c0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t402;
    *(uint8_t*)0x7fff001fed36 = t403;
    *(uint8_t*)0x7fff001fed35 = t404;
    *(uint8_t*)0x7fff001fed34 = t405;
    *(uint8_t*)0x7fff001fed33 = t406;
    *(uint8_t*)0x7fff001fed32 = t407;
    *(uint8_t*)0x7fff001fed31 = t408;
    *(uint64_t*)0x7fff001fed30 = v5505;

    // 0x1806e43dc: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v5545;

    // 0x1806e43ea: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5566;

    // 0x1806e4403: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5601;

    // 0x1806e4418: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5625;

    // 0x1806e44de: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5844;

    // 0x1806e4538: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2bdff5d2da855b9;

    // 0x1806e454c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5968;

    // 0x1806e465b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6296;

    // 0x1806e4669: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0x7f;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xf7;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0x5d;
    *(uint8_t*)0x7fff001fed09 = 0x3f;
    *(uint64_t*)0x7fff001fed08 = v6313;

    // 0x1806e46b3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xaa;
    *(uint8_t*)0x7fff001fed16 = 0x8b;
    *(uint8_t*)0x7fff001fed15 = 0x90;
    *(uint8_t*)0x7fff001fed14 = 0x72;
    *(uint8_t*)0x7fff001fed13 = 0x11;
    *(uint8_t*)0x7fff001fed12 = 0x67;
    *(uint8_t*)0x7fff001fed11 = 0x5c;
    *(uint64_t*)0x7fff001fed10 = v6400;

    // 0x1806e46cc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6424;

    // 0x1806e4791: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6667;

    // 0x1806e47a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x726bba53d3114e21;

    // 0x1806e47b2: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6708;

    // 0x1806e47f2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7847f0889be04873;

    // 0x1806e47f8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1806e483f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9265ab2c3e21cecd;

    // 0x1806e4848: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1806e4877: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x2d;
    *(uint8_t*)0x7fff001fed26 = 0x14;
    *(uint8_t*)0x7fff001fed25 = 0xf4;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xda;
    *(uint8_t*)0x7fff001fed22 = 0x5f;
    *(uint8_t*)0x7fff001fed21 = 0x5b;
    *(uint64_t*)0x7fff001fed20 = v6948;

    // 0x1806e48af: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7028;

    // 0x1806e48b6: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x39;
    *(uint8_t*)0x7fff001fed3e = 0xcb;
    *(uint8_t*)0x7fff001fed3d = 0x58;
    *(uint8_t*)0x7fff001fed3c = 0x38;
    *(uint8_t*)0x7fff001fed3b = 0xc9;
    *(uint8_t*)0x7fff001fed3a = 0xc4;
    *(uint8_t*)0x7fff001fed39 = 0x16;
    *(uint64_t*)0x7fff001fed38 = v7050;

    // 0x1806e48e8: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7113;

    // 0x1806e48f6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t409;
    *(uint8_t*)0x7fff001fed46 = t410;
    *(uint8_t*)0x7fff001fed45 = t411;
    *(uint8_t*)0x7fff001fed44 = t412;
    *(uint8_t*)0x7fff001fed43 = t413;
    *(uint8_t*)0x7fff001fed42 = t414;
    *(uint8_t*)0x7fff001fed41 = t415;
    *(uint64_t*)0x7fff001fed40 = v7135;

    // 0x1806e4901: mov edi, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x1806e4909: and edi, edx
    *(bytes<0>*)<sym> = t417;

    // 0x1806e4911: mov eax, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x1806e4914: and eax, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x1806e4917: add eax, eax
    *(bytes<0>*)<sym> = t419;

    // 0x1806e4919: add r9d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x1806e491c: and r9d, edx
    *(bytes<0>*)<sym> = t421;

    // 0x1806e491f: neg eax
    *(bytes<0>*)<sym> = t422;

    // 0x1806e4921: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t423;

    // 0x1806e4925: add ecx, 0x7e9bdac
    *(bytes<0>*)<sym> = t424;

    // 0x1806e492b: and ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1806e4934: mov esi, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x1806e4937: and esi, edx
    *(bytes<0>*)<sym> = t427;

    // 0x1806e4945: mov r15d, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1806e4948: and r15d, 0x4434e94
    *(bytes<0>*)<sym> = t429;

    // 0x1806e4952: cmp ecx, r9d
    *(bytes<0>*)<sym> = t430;

    // 0x1806e4959: cmp r9d, edi
    *(bytes<0>*)<sym> = t431;

    // 0x1806e495c: mov r14d, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x1806e495f: adc r14d, 0x1221a74a
    *(bytes<0>*)<sym> = t432;

    // 0x1806e4978: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v7320;

    // 0x1806e497f: sub edi, r15d
    *(bytes<0>*)<sym> = t433;

    // 0x1806e4982: sub edi, r11d
    *(bytes<0>*)<sym> = t434;

    // 0x1806e498f: and r12d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1806e499d: mov eax, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x1806e49a2: and r14d, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x1806e49a5: cmp r12d, r14d
    *(bytes<0>*)<sym> = t438;

    // 0x1806e49ac: or r15d, r11d
    *(bytes<0>*)<sym> = t439;

    // 0x1806e49bc: cmp r14d, esi
    *(bytes<0>*)<sym> = t440;

    // 0x1806e49bf: mov eax, r13d
    *(bytes<0>*)<sym> = t441;

    // 0x1806e49c9: movzx eax, al
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x1806e49e2: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v5505;

    // 0x1806e49f1: and r11d, eax
    *(bytes<0>*)<sym> = t444;

    // 0x1806e49f4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t445;
    *(uint8_t*)0x7fff001fee1e = t446;
    *(uint8_t*)0x7fff001fee1d = t447;
    *(uint8_t*)0x7fff001fee1c = t448;
    *(uint8_t*)0x7fff001fee1b = t449;
    *(uint8_t*)0x7fff001fee1a = t450;
    *(uint8_t*)0x7fff001fee19 = t451;
    *(uint64_t*)0x7fff001fee18 = v7535;

    // 0x1806e4a03: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7555;

    // 0x1806e4a12: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7575;

    // 0x1806e4a6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7693;

    // 0x1806e4a75: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t452;
    *(uint8_t*)0x7fff001fedfe = t453;
    *(uint8_t*)0x7fff001fedfd = t454;
    *(uint8_t*)0x7fff001fedfc = t455;
    *(uint8_t*)0x7fff001fedfb = t456;
    *(uint8_t*)0x7fff001fedfa = t457;
    *(uint8_t*)0x7fff001fedf9 = t458;
    *(uint64_t*)0x7fff001fedf8 = v7715;

    // 0x1806e4a82: mov eax, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1806e4a84: and eax, esi
    *(bytes<0>*)<sym> = t460;

    // 0x1806e4a86: add eax, eax
    *(bytes<0>*)<sym> = t461;

    // 0x1806e4a88: lea r12d, [rcx + rsi]
    *(bytes<0>*)<sym> = t462;

    // 0x1806e4a8c: and r12d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x1806e4a8f: neg eax
    *(bytes<0>*)<sym> = t464;

    // 0x1806e4a91: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t465;

    // 0x1806e4a94: add edi, 0x4825f52
    *(bytes<0>*)<sym> = t466;

    // 0x1806e4a9a: and edi, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x1806e4a9c: and edx, 0x1963a774
    *(bytes<0>*)<sym> = t468;

    // 0x1806e4aa4: cmp r12d, esi
    *(bytes<0>*)<sym> = t469;

    // 0x1806e4aad: cmp edi, r12d
    *(bytes<0>*)<sym> = t470;

    // 0x1806e4ab4: add r8d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x1806e4abc: lea r12d, [r8 + rsi]
    *(bytes<0>*)<sym> = t472;

    // 0x1806e4ac3: and ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1806e4ac5: sub r12d, edx
    *(bytes<0>*)<sym> = t474;

    // 0x1806e4ac8: sub r12d, r14d
    *(bytes<0>*)<sym> = t475;

    // 0x1806e4acb: and ebx, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x1806e4ad9: cmp ecx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1806e4adf: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t478;

    // 0x1806e4af0: cmp ebx, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x1806e4af5: or edx, r14d
    *(bytes<0>*)<sym> = t480;

    // 0x1806e4af8: neg edx
    *(bytes<0>*)<sym> = t481;

    // 0x1806e4afa: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t482;

    // 0x1806e4b21: movzx eax, al
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x1806e4b47: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t485;
    *(uint8_t*)0x7fff001fee1e = t486;
    *(uint8_t*)0x7fff001fee1d = t487;
    *(uint8_t*)0x7fff001fee1c = t488;
    *(uint8_t*)0x7fff001fee1b = t489;
    *(uint8_t*)0x7fff001fee1a = t490;
    *(uint8_t*)0x7fff001fee19 = t491;
    *(uint64_t*)0x7fff001fee18 = v8070;

    // 0x1806e4b86: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t492;
    *(uint8_t*)0x7fff001fedf6 = t493;
    *(uint8_t*)0x7fff001fedf5 = t494;
    *(uint8_t*)0x7fff001fedf4 = t495;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
    *(uint64_t*)0x7fff001fedf0 = v8135;

    // 0x1806e4c24: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t499;
    *(uint8_t*)0x7fff001fedc6 = t500;
    *(uint8_t*)0x7fff001fedc5 = t501;
    *(uint8_t*)0x7fff001fedc4 = t502;
    *(uint8_t*)0x7fff001fedc3 = t503;
    *(uint8_t*)0x7fff001fedc2 = t504;
    *(uint8_t*)0x7fff001fedc1 = t505;
    *(uint64_t*)0x7fff001fedc0 = v8321;

    // 0x1806e4ddf: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xdf;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x48;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v8853;

    // 0x1806e4dea: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t506;
    *(uint8_t*)0x7fff001fee4e = t507;
    *(uint8_t*)0x7fff001fee4d = t508;
    *(uint8_t*)0x7fff001fee4c = t509;
    *(uint8_t*)0x7fff001fee4b = t510;
    *(uint8_t*)0x7fff001fee4a = t511;
    *(uint8_t*)0x7fff001fee49 = t512;
    *(uint64_t*)0x7fff001fee48 = v8868;

    // 0x1806e4df3: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t513;
    *(uint8_t*)0x7fff001fee7e = t514;
    *(uint8_t*)0x7fff001fee7d = t515;
    *(uint8_t*)0x7fff001fee7c = t516;
    *(uint8_t*)0x7fff001fee7b = t517;
    *(uint8_t*)0x7fff001fee7a = t518;
    *(uint8_t*)0x7fff001fee79 = t519;
    *(uint64_t*)0x7fff001fee78 = v8881;

    // 0x1806e4df8: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t520;
    *(uint8_t*)0x7fff001feebe = t521;
    *(uint8_t*)0x7fff001feebd = t522;
    *(uint8_t*)0x7fff001feebc = t523;
    *(uint8_t*)0x7fff001feebb = t524;
    *(uint8_t*)0x7fff001feeba = t525;
    *(uint8_t*)0x7fff001feeb9 = t526;
    *(uint64_t*)0x7fff001feeb8 = v8408;

    // 0x1806e4dfd: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t527;
    *(uint8_t*)0x7fff001feec6 = t528;
    *(uint8_t*)0x7fff001feec5 = t529;
    *(uint8_t*)0x7fff001feec4 = t530;
    *(uint8_t*)0x7fff001feec3 = t531;
    *(uint8_t*)0x7fff001feec2 = t532;
    *(uint8_t*)0x7fff001feec1 = t533;
    *(uint64_t*)0x7fff001feec0 = v8651;

    // 0x1806e4e05: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v8675;

    // 0x1806e4e11: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t541;
    *(uint8_t*)0x7fff001fef36 = t542;
    *(uint8_t*)0x7fff001fef35 = t543;
    *(uint8_t*)0x7fff001fef34 = t544;
    *(uint8_t*)0x7fff001fef33 = t545;
    *(uint8_t*)0x7fff001fef32 = t546;
    *(uint8_t*)0x7fff001fef31 = t547;
    *(uint64_t*)0x7fff001fef30 = v8927;

    // 0x1806e4e1d: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t548;
    *(uint8_t*)0x7fff001fef7e = t549;
    *(uint8_t*)0x7fff001fef7d = t550;
    *(uint8_t*)0x7fff001fef7c = t551;
    *(uint8_t*)0x7fff001fef7b = t552;
    *(uint8_t*)0x7fff001fef7a = t553;
    *(uint8_t*)0x7fff001fef79 = t554;
    *(uint64_t*)0x7fff001fef78 = v8940;

    // 0x1806e4e4b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8732;

    // 0x1806e4e53: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9002;

    // 0x1806e4e5b: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8994;

    // 0x1806e4e84: mov qword ptr [r12 + 0x199], rax
    *(uint64_t*)0x7fff001fefd9 = v9057;

    // 0x1803b398f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3994;

    // 0x1803b399c: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x1803b39a1;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t555;
    *(uint8_t*)0x7fff001feff6 = t556;
    *(uint8_t*)0x7fff001feff5 = t557;
    *(uint8_t*)0x7fff001feff4 = t558;
    *(uint8_t*)0x7fff001feff3 = t559;
    *(uint8_t*)0x7fff001feff2 = t560;
    *(uint8_t*)0x7fff001feff1 = t561;
    *(uint64_t*)0x7fff001feff0 = v9304;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t562;
    *(uint8_t*)0x7fff001fefee = t563;
    *(uint8_t*)0x7fff001fefed = t564;
    *(uint8_t*)0x7fff001fefec = t565;
    *(uint8_t*)0x7fff001fefeb = t566;
    *(uint8_t*)0x7fff001fefea = t567;
    *(uint8_t*)0x7fff001fefe9 = t568;
    *(uint64_t*)0x7fff001fefe8 = v9308;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t569;
    *(uint8_t*)0x7fff001fefe6 = t570;
    *(uint8_t*)0x7fff001fefe5 = t571;
    *(uint8_t*)0x7fff001fefe4 = t572;
    *(uint8_t*)0x7fff001fefe3 = t573;
    *(uint8_t*)0x7fff001fefe2 = t574;
    *(uint8_t*)0x7fff001fefe1 = t575;
    *(uint64_t*)0x7fff001fefe0 = v9328;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9318;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t576;
    *(uint8_t*)0x7fff001fefd6 = t577;
    *(uint8_t*)0x7fff001fefd5 = t578;
    *(uint8_t*)0x7fff001fefd4 = t579;
    *(uint8_t*)0x7fff001fefd3 = t580;
    *(uint8_t*)0x7fff001fefd2 = t581;
    *(uint8_t*)0x7fff001fefd1 = t582;
    *(uint64_t*)0x7fff001fefd0 = v9324;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = t583;
    *(uint8_t*)0x7fff001fefce = t584;
    *(uint8_t*)0x7fff001fefcd = t585;
    *(uint8_t*)0x7fff001fefcc = t586;
    *(uint8_t*)0x7fff001fefcb = t587;
    *(uint8_t*)0x7fff001fefca = t588;
    *(uint8_t*)0x7fff001fefc9 = t589;
    *(uint64_t*)0x7fff001fefc8 = v9282;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = t590;
    *(uint8_t*)0x7fff001fefc6 = t591;
    *(uint8_t*)0x7fff001fefc5 = t592;
    *(uint8_t*)0x7fff001fefc4 = t593;
    *(uint8_t*)0x7fff001fefc3 = t594;
    *(uint8_t*)0x7fff001fefc2 = t595;
    *(uint8_t*)0x7fff001fefc1 = t596;
    *(uint64_t*)0x7fff001fefc0 = v9316;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x2bb11267f88dc272: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t597;
    *(uint8_t*)0x2bb11267f88dc272 = t597;

    // 0x2bb11267f88dc274: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t598;
    *(uint8_t*)0x2bb11267f88dc272 = t598;

    // 0x2bb11267f88dc276: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t599;
    *(uint8_t*)0x2bb11267f88dc272 = t599;

    // 0x2bb11267f88dc278: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t600;
    *(uint8_t*)0x2bb11267f88dc272 = t600;

    // 0x2bb11267f88dc27a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t601;
    *(uint8_t*)0x2bb11267f88dc272 = t601;

    // 0x2bb11267f88dc27c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t602;
    *(uint8_t*)0x2bb11267f88dc272 = t602;

    // 0x2bb11267f88dc27e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t603;
    *(uint8_t*)0x2bb11267f88dc272 = t603;

    // 0x2bb11267f88dc280: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t604;
    *(uint8_t*)0x2bb11267f88dc272 = t604;

    // 0x2bb11267f88dc282: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t605;
    *(uint8_t*)0x2bb11267f88dc272 = t605;

    // 0x2bb11267f88dc284: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t606;
    *(uint8_t*)0x2bb11267f88dc272 = t606;

    // 0x2bb11267f88dc286: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t607;
    *(uint8_t*)0x2bb11267f88dc272 = t607;

    // 0x2bb11267f88dc288: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t608;
    *(uint8_t*)0x2bb11267f88dc272 = t608;

    // 0x2bb11267f88dc28a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t609;
    *(uint8_t*)0x2bb11267f88dc272 = t609;

    // 0x2bb11267f88dc28c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t610;
    *(uint8_t*)0x2bb11267f88dc272 = t610;

    // 0x2bb11267f88dc28e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t611;
    *(uint8_t*)0x2bb11267f88dc272 = t611;

    // 0x2bb11267f88dc290: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t612;
    *(uint8_t*)0x2bb11267f88dc272 = t612;

    // 0x2bb11267f88dc292: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t613;
    *(uint8_t*)0x2bb11267f88dc272 = t613;

    // 0x2bb11267f88dc294: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t614;
    *(uint8_t*)0x2bb11267f88dc272 = t614;

    // 0x2bb11267f88dc296: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t615;
    *(uint8_t*)0x2bb11267f88dc272 = t615;

    // 0x2bb11267f88dc298: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t616;
    *(uint8_t*)0x2bb11267f88dc272 = t616;

    // 0x2bb11267f88dc29a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t617;
    *(uint8_t*)0x2bb11267f88dc272 = t617;

    // 0x2bb11267f88dc29c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t618;
    *(uint8_t*)0x2bb11267f88dc272 = t618;

    // 0x2bb11267f88dc29e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t619;
    *(uint8_t*)0x2bb11267f88dc272 = t619;

    // 0x2bb11267f88dc2a0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t620;
    *(uint8_t*)0x2bb11267f88dc272 = t620;

    // 0x2bb11267f88dc2a2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t621;
    *(uint8_t*)0x2bb11267f88dc272 = t621;

    // 0x2bb11267f88dc2a4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t622;
    *(uint8_t*)0x2bb11267f88dc272 = t622;

    // 0x2bb11267f88dc2a6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t623;
    *(uint8_t*)0x2bb11267f88dc272 = t623;

    // 0x2bb11267f88dc2a8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t624;
    *(uint8_t*)0x2bb11267f88dc272 = t624;

    // 0x2bb11267f88dc2aa: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t625;
    *(uint8_t*)0x2bb11267f88dc272 = t625;

    // 0x2bb11267f88dc2ac: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t626;
    *(uint8_t*)0x2bb11267f88dc272 = t626;

    // 0x2bb11267f88dc2ae: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t627;
    *(uint8_t*)0x2bb11267f88dc272 = t627;

    // 0x2bb11267f88dc2b0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t628;
    *(uint8_t*)0x2bb11267f88dc272 = t628;

    // 0x2bb11267f88dc2b2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t629;
    *(uint8_t*)0x2bb11267f88dc272 = t629;

    // 0x2bb11267f88dc2b4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t630;
    *(uint8_t*)0x2bb11267f88dc272 = t630;

    // 0x2bb11267f88dc2b6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t631;
    *(uint8_t*)0x2bb11267f88dc272 = t631;

    // 0x2bb11267f88dc2b8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t632;
    *(uint8_t*)0x2bb11267f88dc272 = t632;

    // 0x2bb11267f88dc2ba: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t633;
    *(uint8_t*)0x2bb11267f88dc272 = t633;

    // 0x2bb11267f88dc2bc: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t634;
    *(uint8_t*)0x2bb11267f88dc272 = t634;

    // 0x2bb11267f88dc2be: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t635;
    *(uint8_t*)0x2bb11267f88dc272 = t635;

    // 0x2bb11267f88dc2c0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t636;
    *(uint8_t*)0x2bb11267f88dc272 = t636;

    // 0x2bb11267f88dc2c2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t637;
    *(uint8_t*)0x2bb11267f88dc272 = t637;

    // 0x2bb11267f88dc2c4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t638;
    *(uint8_t*)0x2bb11267f88dc272 = t638;

    // 0x2bb11267f88dc2c6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t639;
    *(uint8_t*)0x2bb11267f88dc272 = t639;
```
