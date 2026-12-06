# Devirtualized pseudocode — chain driver_1403dd8ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dd8ac` |
| seed | `0xb874c72cbf6e9745` |
| insns_emulated | `1364` |
| expected_insns | `1233` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1222 |
| raw mem_writes | 1385 |
| stmts after lifting | 2607 |
| constant-only writes before fold | 1534 |
| constant-only writes after fold  | 1534 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 861 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3341 - v3289)
    t2 = (v3343 + v3364)
    t3 = (v3384 - v3289)
    t4 = (v3392 - v3380)
    t5 = (v3332 + v3289)
    t6 = (v3408 + v3380)
    t7 = (v3416 + v3424)
    t8 = (v3493 - v3248)
    t9 = (v3486 + v3495)
   t10 = (v3503 - v3451)
   t11 = (v3511 - v3480)
   t12 = (v3527 + v3519)
   t13 = (v3580 - v3537)
   t14 = (v3596 + v3537)
   t15 = (v3662 + v3495)
   t16 = (v3669 - v3679)
   t17 = (v3708 - v3704)
   t18 = (v3724 + v3716)
   t19 = (v3742 - v3788)
   t20 = (v3769 + v3788)
   t21 = (v3289 - v3856)
   t22 = (v3977 + v3995)
   t23 = (v4022 + v4014)
   t24 = (v4041 - v4034)
   t25 = (v4051 + v4043)
   t26 = (v4034 + v4724)
   t27 = (v4726 - v4734)
   t28 = (v4744 + v4736)
   t29 = (v4746 + v4756)
   t30 = (v4782 - v4734)
   t31 = (v4734 + v4772)
   t32 = (v4794 + v4798)
   t33 = (v4786 - v4798)
   t34 = (v4888 + v4724)
   t35 = (v4903 + v4895)
   t36 = (v4922 - v4915)
   t37 = (v4932 + v4924)
   t38 = (v4915 + v4724)
   t39 = (v4942 - v4950)
   t40 = (v4962 + v4954)
   t41 = (v4964 + v4972)
   t42 = (v4984 - v4950)
   t43 = (v4950 + v4772)
   t44 = (v4994 + v5002)
   t45 = (v4986 - v5002)
   t46 = (v6630 ^ v6626)
   t47 = (v6632 * v6626)
   t48 = (v6643 >> 0x3c)
   t49 = (v6652 >> 0x20)
   t50 = (v6654 >> (zext<64>(extract<7:0>(v6645)) & 0x3f))
   t51 = (v6661 ^ v6639)
   t52 = (v6678 * v6626)
   t53 = (v6691 ^ v6689)
   t54 = (v6693 * v6689)
   t55 = (v6704 >> 0x3c)
   t56 = (v6713 >> 0x20)
   t57 = (v6715 >> (zext<64>(extract<7:0>(v6706)) & 0x3f))
   t58 = (v6722 ^ v6700)
   t59 = (v6729 * v6689)
   t60 = (v6685 ^ v6736)
   t61 = (v6747 ^ v6740)
   t62 = (v6758 ^ v6756)
   t63 = (v6760 * v6756)
   t64 = (v6771 >> 0x3c)
   t65 = (v6780 >> 0x20)
   t66 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
   t67 = (v6789 ^ v6767)
   t68 = (v6796 * v6756)
   t69 = (v6803 ^ v6736)
   t70 = (v6814 ^ v6807)
   t71 = (v6816 | v6749)
   t72 = concat(extract<63:8>(v6749), ((v6856 == 1) ? 0x1 : 0x0))
   t73 = (v6866 ^ v6864)
   t74 = (v6868 * v6864)
   t75 = (v6879 >> 0x3c)
   t76 = (v6888 >> 0x20)
   t77 = (v6890 >> (zext<64>(extract<7:0>(v6881)) & 0x3f))
   t78 = concat(extract<63:8>(v6749), 0x0)
   t79 = (v6897 ^ v6875)
   t80 = (v6922 * v6864)
   t81 = (v6929 ^ v6736)
   t82 = concat(0x0, ((v6948 == 1) ? 0x1 : 0x0))
   t83 = (v6984 ^ v6982)
   t84 = (v6986 * v6982)
   t85 = (v6997 >> 0x3c)
   t86 = (v7006 >> 0x20)
   t87 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
   t88 = (v7015 ^ v6993)
   t89 = (v7022 * v6982)
   t90 = (v7029 ^ v6736)
   t91 = (v7033 - v7040)
   t92 = (v7058 - v6614)
   t93 = (v7082 + v7074)
   t94 = -(v7289)
   t95 = (v7204 - v7289)
   t96 = (v7301 + v7327)
   t97 = (v7339 - v7327)
   t98 = (v7390 - v7392)
   t99 = (v7410 - v7392)
  t100 = (v7417 - v7404)
  t101 = (v7435 + v7427)
  t102 = (v7404 + v7425)
  t103 = (v7394 - v7404)
  t104 = (v7445 + v7455)
  t105 = (v7467 - v7455)
  t106 = zext<?>(v7506)
  t107 = zext<?>(v7514)
  t108 = zext<?>(v7538)
  t109 = (v7553 >> 0x15)
  t110 = zext<?>(v7578)
  t111 = zext<?>(v7581)
  t112 = concat(0x0, (((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7623)
  t115 = zext<?>(v7632)
  t116 = zext<?>(v7637)
  t117 = zext<?>(v7646)
  t118 = zext<?>(v7655)
  t119 = (v7647 << 0x15)
  t120 = zext<?>(v7674)
  t121 = zext<?>(v7682)
  t122 = (v7715 >> 0x2a)
  t123 = zext<?>(v7735)
  t124 = zext<?>(v7738)
  t125 = concat(0x0, (((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v7770)
  t127 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7795)
  t129 = zext<?>(v7798)
  t130 = zext<?>(v7806)
  t131 = concat(0x0, (((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7872)
  t133 = zext<?>(v7881)
  t134 = concat(0x0, ((v7902 == 1) ? 0x1 : 0x0))
  t135 = (v7906 & v7667)
  t136 = zext<?>(v7915)
  t137 = zext<?>(v7918)
  t138 = zext<?>(v7926)
  t139 = zext<?>(v7934)
  t140 = zext<?>(v7945)
  t141 = zext<?>(v7953)
  t142 = zext<?>(v7962)
  t143 = zext<?>(v7971)
  t144 = (v7963 << 0x2a)
  t145 = (v7908 | v7979)
  t146 = (v7504 >> 0x3f)
  t147 = zext<?>(v8009)
  t148 = concat(extract<63:8>(v8010), extract<7:0>(v7993))
  t149 = concat(extract<63:8>(v8019), (extract<7:0>(v8019) ^ extract<7:0>(v7993)))
  t150 = concat(0x0, (((v7791 == 1) ? 0x1 : 0x0) & v7767))
  t151 = concat(0x0, ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767)))
  t152 = zext<?>(v8076)
  t153 = concat(0x14014ff, ((v8090 == 1) ? 0x1 : 0x0))
  t154 = concat(0x14014ff, (((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))))
  t155 = concat(0x14014ff, ((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x14014ff, (((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8019) ^ extract<7:0>(v7993))))
  t157 = concat(extract<63:8>(v8151), (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v7902 == 1) ? 0x1 : 0x0) & v7869))
  t159 = concat(0x0, ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869)))
  t160 = zext<?>(v8180)
  t161 = zext<?>(v8189)
  t162 = concat(extract<63:8>(v8077), ((v8203 == 1) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v8077), (((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))))
  t164 = concat(extract<63:8>(v8077), ((((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))) | (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v8077), (((((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))) | (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0)) ^ (((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8019) ^ extract<7:0>(v7993)))))
  t166 = zext<?>(v8229)
  t167 = (v8230 << 0x3f)
  t168 = ((extract<0:0>((v7986 >> 0x3f)) == 0) ? v7986 : (v7986 & (v7986 - 0x8000000000000000)))
  t169 = (v8240 | v8232)
  t170 = (v8316 - v8242)
  t171 = -(v8242)
  t172 = (v8328 + v8242)
  t173 = (v8332 - v8328)
  t174 = (v8318 - v8328)
  t175 = (v8340 + v8360)
  t176 = (v8350 - v8360)
  t177 = -(v8716)
  t178 = (v8706 - v8716)
  t179 = (v8730 + v8754)
  t180 = (v8746 - v8754)
  t181 = (v9377 * v9375)
  t182 = (v9383 >> 0x20)
  t183 = (v9392 >> 0x3c)
  t184 = (v9385 >> (zext<64>(extract<7:0>(v9394)) & 0x3f))
  t185 = (v9401 ^ v9379)
  t186 = (v9410 * v9375)
  t187 = (v9417 ^ v9371)
  t188 = (v9373 << 0x30)
  t189 = (v9428 | v9267)
  t190 = (v9442 * v9421)
  t191 = -(v9444)
  t192 = (v9460 * v9421)
  t193 = (v9466 ^ v9371)
  t194 = (v9468 ^ v9462)
  t195 = (v9482 * v9421)
  t196 = (v9488 - v9484)
  t197 = (v9554 * v9552)
  t198 = (v9560 >> 0x20)
  t199 = (v9569 >> 0x3c)
  t200 = (v9562 >> (zext<64>(extract<7:0>(v9571)) & 0x3f))
  t201 = (v9578 ^ v9556)
  t202 = (v9585 * v9552)
  t203 = (v9592 ^ v9550)
  t204 = (v9603 * v9596)
  t205 = (v9609 ^ v9605)
  t206 = (v9618 * v9596)
  t207 = (v9624 ^ v9620)
  t208 = (v9633 * v9596)
  t209 = (v9639 ^ v9635)
  t210 = (v9658 * v9548)
  t211 = extract<127:64>((zext<?>(v9658) * zext<?>(v9548)))
  t212 = extract<63:0>(bvudiv(concat(v9661, v9660), 0x0))
  t213 = extract<63:0>(bvurem(concat(v9661, v9660), 0x0))
  t214 = extract<63:56>(v2048)
  t215 = extract<55:48>(v2048)
  t216 = extract<47:40>(v2048)
  t217 = extract<39:32>(v2048)
  t218 = extract<31:24>(v2048)
  t219 = extract<23:16>(v2048)
  t220 = extract<15:8>(v2048)
  t221 = extract<63:56>(v2050)
  t222 = extract<55:48>(v2050)
  t223 = extract<47:40>(v2050)
  t224 = extract<39:32>(v2050)
  t225 = extract<31:24>(v2050)
  t226 = extract<23:16>(v2050)
  t227 = extract<15:8>(v2050)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2058)
  t236 = extract<55:48>(v2058)
  t237 = extract<47:40>(v2058)
  t238 = extract<39:32>(v2058)
  t239 = extract<31:24>(v2058)
  t240 = extract<23:16>(v2058)
  t241 = extract<15:8>(v2058)
  t242 = extract<63:56>(v2056)
  t243 = extract<55:48>(v2056)
  t244 = extract<47:40>(v2056)
  t245 = extract<39:32>(v2056)
  t246 = extract<31:24>(v2056)
  t247 = extract<23:16>(v2056)
  t248 = extract<15:8>(v2056)
  t249 = extract<63:56>(v2051)
  t250 = extract<55:48>(v2051)
  t251 = extract<47:40>(v2051)
  t252 = extract<39:32>(v2051)
  t253 = extract<31:24>(v2051)
  t254 = extract<23:16>(v2051)
  t255 = extract<15:8>(v2051)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2055)
  t264 = extract<55:48>(v2055)
  t265 = extract<47:40>(v2055)
  t266 = extract<39:32>(v2055)
  t267 = extract<31:24>(v2055)
  t268 = extract<23:16>(v2055)
  t269 = extract<15:8>(v2055)
  t270 = extract<63:56>(v2057)
  t271 = extract<55:48>(v2057)
  t272 = extract<47:40>(v2057)
  t273 = extract<39:32>(v2057)
  t274 = extract<31:24>(v2057)
  t275 = extract<23:16>(v2057)
  t276 = extract<15:8>(v2057)
  t277 = extract<63:56>(v2403)
  t278 = extract<55:48>(v2403)
  t279 = extract<47:40>(v2403)
  t280 = extract<39:32>(v2403)
  t281 = extract<31:24>(v2403)
  t282 = extract<23:16>(v2403)
  t283 = extract<15:8>(v2403)
  t284 = extract<63:56>(v2059)
  t285 = extract<55:48>(v2059)
  t286 = extract<47:40>(v2059)
  t287 = extract<39:32>(v2059)
  t288 = extract<31:24>(v2059)
  t289 = extract<23:16>(v2059)
  t290 = extract<15:8>(v2059)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v3209)
  t306 = extract<55:48>(v3209)
  t307 = extract<47:40>(v3209)
  t308 = extract<39:32>(v3209)
  t309 = extract<31:24>(v3209)
  t310 = extract<23:16>(v3209)
  t311 = extract<15:8>(v3209)
  t312 = extract<63:56>(v3222)
  t313 = extract<55:48>(v3222)
  t314 = extract<47:40>(v3222)
  t315 = extract<39:32>(v3222)
  t316 = extract<31:24>(v3222)
  t317 = extract<23:16>(v3222)
  t318 = extract<15:8>(v3222)
  t319 = extract<63:56>(v3250)
  t320 = extract<55:48>(v3250)
  t321 = extract<47:40>(v3250)
  t322 = extract<39:32>(v3250)
  t323 = extract<31:24>(v3250)
  t324 = extract<23:16>(v3250)
  t325 = extract<15:8>(v3250)
  t326 = extract<63:56>(v3263)
  t327 = extract<55:48>(v3263)
  t328 = extract<47:40>(v3263)
  t329 = extract<39:32>(v3263)
  t330 = extract<31:24>(v3263)
  t331 = extract<23:16>(v3263)
  t332 = extract<15:8>(v3263)
  t333 = extract<63:56>(v3276)
  t334 = extract<55:48>(v3276)
  t335 = extract<47:40>(v3276)
  t336 = extract<39:32>(v3276)
  t337 = extract<31:24>(v3276)
  t338 = extract<23:16>(v3276)
  t339 = extract<15:8>(v3276)
  t340 = extract<63:56>(v3291)
  t341 = extract<55:48>(v3291)
  t342 = extract<47:40>(v3291)
  t343 = extract<39:32>(v3291)
  t344 = extract<31:24>(v3291)
  t345 = extract<23:16>(v3291)
  t346 = extract<15:8>(v3291)
  t347 = extract<63:56>(v3304)
  t348 = extract<55:48>(v3304)
  t349 = extract<47:40>(v3304)
  t350 = extract<39:32>(v3304)
  t351 = extract<31:24>(v3304)
  t352 = extract<23:16>(v3304)
  t353 = extract<15:8>(v3304)
  t354 = extract<63:56>(v3343)
  t355 = extract<55:48>(v3343)
  t356 = extract<47:40>(v3343)
  t357 = extract<39:32>(v3343)
  t358 = extract<31:24>(v3343)
  t359 = extract<23:16>(v3343)
  t360 = extract<15:8>(v3343)
  t361 = extract<63:56>(v3995)
  t362 = extract<55:48>(v3995)
  t363 = extract<47:40>(v3995)
  t364 = extract<39:32>(v3995)
  t365 = extract<31:24>(v3995)
  t366 = extract<23:16>(v3995)
  t367 = extract<15:8>(v3995)
  t368 = extract<63:56>(v4053)
  t369 = extract<55:48>(v4053)
  t370 = extract<47:40>(v4053)
  t371 = extract<39:32>(v4053)
  t372 = extract<31:24>(v4053)
  t373 = extract<23:16>(v4053)
  t374 = extract<15:8>(v4053)
  t375 = extract<63:56>(v4072)
  t376 = extract<55:48>(v4072)
  t377 = extract<47:40>(v4072)
  t378 = extract<39:32>(v4072)
  t379 = extract<31:24>(v4072)
  t380 = extract<23:16>(v4072)
  t381 = extract<15:8>(v4072)
  t382 = extract<63:56>(v5008)
  t383 = extract<55:48>(v5008)
  t384 = extract<47:40>(v5008)
  t385 = extract<39:32>(v5008)
  t386 = extract<31:24>(v5008)
  t387 = extract<23:16>(v5008)
  t388 = extract<15:8>(v5008)
  t389 = extract<63:56>(v5027)
  t390 = extract<55:48>(v5027)
  t391 = extract<47:40>(v5027)
  t392 = extract<39:32>(v5027)
  t393 = extract<31:24>(v5027)
  t394 = extract<23:16>(v5027)
  t395 = extract<15:8>(v5027)
  t396 = (v6933 - v6940)
  t397 = extract<63:56>(v7371)
  t398 = extract<55:48>(v7371)
  t399 = extract<47:40>(v7371)
  t400 = extract<39:32>(v7371)
  t401 = extract<31:24>(v7371)
  t402 = extract<23:16>(v7371)
  t403 = extract<15:8>(v7371)
  t404 = extract<63:56>(v7481)
  t405 = extract<55:48>(v7481)
  t406 = extract<47:40>(v7481)
  t407 = extract<39:32>(v7481)
  t408 = extract<31:24>(v7481)
  t409 = extract<23:16>(v7481)
  t410 = extract<15:8>(v7481)
  t411 = extract<31:0>(v7504)
  t412 = (v7514 & 0x1fffff)
  t413 = extract<31:0>(v7555)
  t414 = -(v7538)
  t415 = (v7578 + extract<31:0>(v7604))
  t416 = extract<31:0>(v7604)
  t417 = (v7623 - v7581)
  t418 = (v7637 - extract<31:0>(v7621))
  t419 = extract<31:0>(v7621)
  t420 = (v7623 & 0x1fffff)
  t421 = (v7646 & 0x1fffff)
  t422 = extract<63:56>(v7717)
  t423 = extract<55:48>(v7717)
  t424 = extract<47:40>(v7717)
  t425 = extract<39:32>(v7717)
  t426 = extract<31:24>(v7717)
  t427 = extract<23:16>(v7717)
  t428 = extract<15:8>(v7717)
  t429 = extract<31:0>(v7717)
  t430 = -(v7674)
  t431 = (extract<31:0>(v7555) + v7632)
  t432 = (v7770 & 0x1fffff)
  t433 = extract<31:0>(v7793)
  t434 = (v7795 & v7632)
  t435 = (v7798 | extract<31:0>(v7761))
  t436 = (v7682 - v7674)
  t437 = (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0)
  t438 = (v7581 + v7655)
  t439 = -(v7872)
  t440 = (v7881 & 0x1fffff)
  t441 = extract<31:0>(v7904)
  t442 = (v7915 & v7655)
  t443 = (v7918 | extract<31:0>(v7863))
  t444 = (v7735 + v7806)
  t445 = (v7934 & 0x1fffff)
  t446 = (v7934 - v7738)
  t447 = (v7953 - v7926)
  t448 = (0x1fffff & v7962)
  t449 = extract<31:0>(v7993)
  t450 = -(v7945)
  t451 = (v7806 + extract<31:0>(v7717))
  t452 = (v8076 & 0x1fffff)
  t453 = (v7971 - v7945)
  t454 = extract<63:56>(v8138)
  t455 = extract<55:48>(v8138)
  t456 = extract<47:40>(v8138)
  t457 = extract<39:32>(v8138)
  t458 = extract<31:24>(v8138)
  t459 = extract<23:16>(v8138)
  t460 = extract<15:8>(v8138)
  t461 = extract<63:56>(v8151)
  t462 = extract<55:48>(v8151)
  t463 = extract<47:40>(v8151)
  t464 = extract<39:32>(v8151)
  t465 = extract<31:24>(v8151)
  t466 = extract<23:16>(v8151)
  t467 = extract<15:8>(v8151)
  t468 = (v7926 + v7738)
  t469 = -(v8180)
  t470 = (v8189 & 0x1fffff)
  t471 = (((((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))) | (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0)) ^ (((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8019) ^ extract<7:0>(v7993))))
  t472 = zext<?>(v8228)
  t473 = extract<63:56>(v8384)
  t474 = extract<55:48>(v8384)
  t475 = extract<47:40>(v8384)
  t476 = extract<39:32>(v8384)
  t477 = extract<31:24>(v8384)
  t478 = extract<23:16>(v8384)
  t479 = extract<15:8>(v8384)
  t480 = extract<63:56>(v8480)
  t481 = extract<55:48>(v8480)
  t482 = extract<47:40>(v8480)
  t483 = extract<39:32>(v8480)
  t484 = extract<31:24>(v8480)
  t485 = extract<23:16>(v8480)
  t486 = extract<15:8>(v8480)
  t487 = extract<63:56>(v8778)
  t488 = extract<55:48>(v8778)
  t489 = extract<47:40>(v8778)
  t490 = extract<39:32>(v8778)
  t491 = extract<31:24>(v8778)
  t492 = extract<23:16>(v8778)
  t493 = extract<15:8>(v8778)
  t494 = extract<63:56>(v9249)
  t495 = extract<55:48>(v9249)
  t496 = extract<47:40>(v9249)
  t497 = extract<39:32>(v9249)
  t498 = extract<31:24>(v9249)
  t499 = extract<23:16>(v9249)
  t500 = extract<15:8>(v9249)
  t501 = extract<63:56>(v9257)
  t502 = extract<55:48>(v9257)
  t503 = extract<47:40>(v9257)
  t504 = extract<39:32>(v9257)
  t505 = extract<31:24>(v9257)
  t506 = extract<23:16>(v9257)
  t507 = extract<15:8>(v9257)
  t508 = extract<63:56>(v9289)
  t509 = extract<55:48>(v9289)
  t510 = extract<47:40>(v9289)
  t511 = extract<39:32>(v9289)
  t512 = extract<31:24>(v9289)
  t513 = extract<23:16>(v9289)
  t514 = extract<15:8>(v9289)
  t515 = extract<63:56>(v9287)
  t516 = extract<55:48>(v9287)
  t517 = extract<47:40>(v9287)
  t518 = extract<39:32>(v9287)
  t519 = extract<31:24>(v9287)
  t520 = extract<23:16>(v9287)
  t521 = extract<15:8>(v9287)
  t522 = extract<63:56>(v9371)
  t523 = extract<55:48>(v9371)
  t524 = extract<47:40>(v9371)
  t525 = extract<39:32>(v9371)
  t526 = extract<31:24>(v9371)
  t527 = extract<23:16>(v9371)
  t528 = extract<15:8>(v9371)
  t529 = extract<63:56>(v9408)
  t530 = extract<55:48>(v9408)
  t531 = extract<47:40>(v9408)
  t532 = extract<39:32>(v9408)
  t533 = extract<31:24>(v9408)
  t534 = extract<23:16>(v9408)
  t535 = extract<15:8>(v9408)
  t536 = extract<63:56>(v9421)
  t537 = extract<55:48>(v9421)
  t538 = extract<47:40>(v9421)
  t539 = extract<39:32>(v9421)
  t540 = extract<31:24>(v9421)
  t541 = extract<23:16>(v9421)
  t542 = extract<15:8>(v9421)
  t543 = (v9626 & v9611)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414b3e46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412f34fe: mov rbp, rsp
    rbp = v2770;

    // 0x1412f3508: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412f3513: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412f351f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1412f3527: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1412f3540: mov rdx, r9
    rdx = v2818;

    // 0x1412f3543: xor rdx, rax
    rdx = v2824;

    // 0x1412f354a: mov rcx, rdx
    rcx = v2835;

    // 0x1412f3551: mov r10, rdx
    r10 = v2835;

    // 0x1412f3565: mov rdi, r9
    rdi = v2818;

    // 0x1412f3568: xor rdi, rsi
    rdi = v2864;

    // 0x1412f356f: mov rcx, rdi
    rcx = v2875;

    // 0x1412f3576: mov r8, rdi
    r8 = v2875;

    // 0x1412f35a8: mov rsi, r9
    rsi = v2818;

    // 0x1412f35ab: xor rsi, rdx
    rsi = v2942;

    // 0x1412f35b2: mov rcx, rsi
    rcx = v2953;

    // 0x1412f35b9: mov rdi, rsi
    rdi = v2953;

    // 0x1412f35e8: mov rdi, r9
    rdi = v2818;

    // 0x1412f35eb: xor rdi, rsi
    rdi = v3020;

    // 0x1412f35f2: mov rcx, rdi
    rcx = v3031;

    // 0x1412f35f9: mov r8, rdi
    r8 = v3031;

    // 0x1412f3600: shr r8, cl
    r8 = v3046;

    // 0x1412f3603: mov rcx, rbx
    rcx = v2822;

    // 0x1412f3606: sub rcx, r9
    rcx = v3060;

    // 0x1412f362c: or rdx, rax
    rdx = v2935;

    // 0x1412f3636: imul rcx, r14
    rcx = v3062;

    // 0x1412f3644: mov rbx, r11
    rbx = v2820;

    // 0x1412f3666: mov rax, rdx
    rax = v3164;

    // 0x1412f3669: mov rdi, rdx
    rdi = v3164;

    // 0x1412f3673: sub rax, r9
    rax = v3166;

    // 0x1412f3679: add rcx, r9
    rcx = v3125;

    // 0x1412f367c: imul rax, r15
    rax = v3189;

    // 0x1412f3680: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1412f368c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1412f369b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412f36a7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1412f36af: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1412f36be: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1412f36cd: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1412f36dc: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1412f36e4: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412f36f0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1412f371e: mov rdx, r8
    rdx = v3339;

    // 0x1412f3721: sub rdx, r13
    rdx = t1;

    // 0x1412f3735: add rdx, rcx
    rdx = t2;

    // 0x1412f3738: imul rdx, r14
    rdx = v3372;

    // 0x1412f373f: sub rcx, r13
    rcx = t3;

    // 0x1412f3742: sub rcx, rdx
    rcx = t4;

    // 0x1412f3745: add rax, r13
    rax = t5;

    // 0x1412f3748: add rax, rdx
    rax = t6;

    // 0x1412f374b: imul rcx, r15
    rcx = v3400;

    // 0x1412f374f: add rax, rcx
    rax = t7;

    // 0x1412f376d: mov rax, r8
    rax = v3339;

    // 0x1412f3784: imul rsi, r14
    rsi = v3478;

    // 0x1412f3795: mov rcx, r13
    rcx = v3289;

    // 0x1412f3798: sub rcx, r11
    rcx = t8;

    // 0x1412f379b: add rdi, rcx
    rdi = t9;

    // 0x1412f379e: sub rdi, rdx
    rdi = t10;

    // 0x1412f37a1: sub rdi, rsi
    rdi = t11;

    // 0x1412f37ae: add r10, rdi
    r10 = t12;

    // 0x1412f37b1: imul r10, r15
    r10 = v3529;

    // 0x1412f37c9: mov rdi, r8
    rdi = v3558;

    // 0x1412f37df: sub r9, r10
    r9 = t13;

    // 0x1412f37e2: add rdx, r10
    rdx = t14;

    // 0x1412f37e9: mov r10, rdi
    r10 = v3560;

    // 0x1412f37f0: add rdx, r9
    rdx = v3612;

    // 0x1412f3812: add rsi, rcx
    rsi = t15;

    // 0x1412f3832: imul rax, r14
    rax = v3696;

    // 0x1412f3836: sub rsi, rcx
    rsi = t16;

    // 0x1412f3839: sub rsi, rax
    rsi = t17;

    // 0x1412f3846: add rdi, rsi
    rdi = t18;

    // 0x1412f3863: imul rdi, r15
    rdi = v3726;

    // 0x1412f3867: sub rdx, rdi
    rdx = t19;

    // 0x1412f386a: add rcx, rdi
    rcx = t20;

    // 0x1412f3871: add rcx, rdx
    rcx = v3800;

    // 0x1412f38a0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3235;

    // 0x1412f38b5: imul rcx, r14
    rcx = v3860;

    // 0x1412f38d0: imul rax, r15
    rax = v3901;

    // 0x1412f390c: sub r13, rdi
    r13 = t21;

    // 0x1412f3913: add rax, r13
    rax = t22;

    // 0x1412f3920: add rcx, rax
    rcx = t23;

    // 0x1412f3930: mov rax, qword ptr [rbp - 0x28]
    rax = v3343;

    // 0x1412f3934: sub rax, r13
    rax = t24;

    // 0x1412f3941: add rsi, rax
    rsi = t25;

    // 0x1412f3948: imul rcx, r14
    rcx = v4024;

    // 0x1412f3958: mov r9, qword ptr [rbp - 0x70]
    r9 = v3647;

    // 0x1412f396f: mov rdx, r9
    rdx = v4089;

    // 0x1412f397c: mov rcx, r10
    rcx = v3822;

    // 0x1412f39b1: or r11, rdx
    r11 = v4231;

    // 0x1412f3a04: or r11, rdx
    r11 = v4377;

    // 0x1412f3a11: mov rdx, r11
    rdx = v4393;

    // 0x1412f3a14: xor rdx, rax
    rdx = v4400;

    // 0x1412f3a1b: mov rcx, rdx
    rcx = v4411;

    // 0x1412f3a22: mov rsi, rdx
    rsi = v4411;

    // 0x1412f3a36: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3956;

    // 0x1412f3a48: mov r8, rsi
    r8 = v4462;

    // 0x1412f3a55: mov rdx, r11
    rdx = v4393;

    // 0x1412f3a58: xor rdx, rax
    rdx = v4468;

    // 0x1412f3a5f: mov rcx, rdx
    rcx = v4479;

    // 0x1412f3a66: mov rsi, rdx
    rsi = v4479;

    // 0x1412f3a91: mov rsi, r11
    rsi = v4393;

    // 0x1412f3a98: xor rsi, rax
    rsi = v4535;

    // 0x1412f3a9f: mov rcx, rsi
    rcx = v4557;

    // 0x1412f3aa6: mov rdi, rsi
    rdi = v4557;

    // 0x1412f3acd: or rcx, rdx
    rcx = v4528;

    // 0x1412f3add: mov rsi, r11
    rsi = v4393;

    // 0x1412f3ae0: xor rsi, rdx
    rsi = v4640;

    // 0x1412f3ae7: mov rcx, rsi
    rcx = v4651;

    // 0x1412f3aee: mov rdi, rsi
    rdi = v4651;

    // 0x1412f3af5: shr rdi, cl
    rdi = v4666;

    // 0x1412f3b19: mov r15, qword ptr [rbp - 8]
    r15 = v3995;

    // 0x1412f3b1d: add r13, r15
    r13 = t26;

    // 0x1412f3b20: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4072;

    // 0x1412f3b27: sub r13, rsi
    r13 = t27;

    // 0x1412f3b34: add rax, r13
    rax = t28;

    // 0x1412f3b37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4053;

    // 0x1412f3b3b: imul rcx, r12
    rcx = v4754;

    // 0x1412f3b3f: add rax, rcx
    rax = t29;

    // 0x1412f3b46: mov rdx, r14
    rdx = v4768;

    // 0x1412f3b53: mov rcx, rdx
    rcx = v4774;

    // 0x1412f3b56: mov r9, rdx
    r9 = v4774;

    // 0x1412f3b59: sub rcx, rsi
    rcx = t30;

    // 0x1412f3b5c: lea rdx, [rsi + r8]
    rdx = t31;

    // 0x1412f3b60: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3162;

    // 0x1412f3b67: imul rax, rdi
    rax = v4760;

    // 0x1412f3b6b: add rdx, rax
    rdx = t32;

    // 0x1412f3b6e: sub rcx, rax
    rcx = t33;

    // 0x1412f3b71: mov r11, qword ptr [rbp - 0x60]
    r11 = v3131;

    // 0x1412f3b87: mov r10, rdi
    r10 = v4796;

    // 0x1412f3b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3560;

    // 0x1412f3ba6: add rcx, r15
    rcx = t34;

    // 0x1412f3bb3: add rax, rcx
    rax = t35;

    // 0x1412f3bc3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3343;

    // 0x1412f3bc7: sub rsi, rcx
    rsi = t36;

    // 0x1412f3bd4: add rdx, rsi
    rdx = t37;

    // 0x1412f3bd7: add rcx, r15
    rcx = t38;

    // 0x1412f3bda: imul rax, qword ptr [rbp - 0x68]
    rax = v4905;

    // 0x1412f3bdf: sub rcx, rax
    rcx = t39;

    // 0x1412f3bec: add rsi, rcx
    rsi = t40;

    // 0x1412f3bef: imul rdx, r12
    rdx = v4934;

    // 0x1412f3bf3: add rsi, rdx
    rsi = t41;

    // 0x1412f3bf6: mov rcx, r9
    rcx = v4784;

    // 0x1412f3bf9: sub rcx, rax
    rcx = t42;

    // 0x1412f3bfc: add rax, r8
    rax = t43;

    // 0x1412f3bff: imul rsi, r10
    rsi = v4976;

    // 0x1412f3c03: mov r15, r10
    r15 = v4858;

    // 0x1412f3c06: add rax, rsi
    rax = t44;

    // 0x1412f3c0d: sub rcx, rsi
    rcx = t45;

    // 0x1412f3c21: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3248;

    // 0x1412f3c28: mov rcx, rsi
    rcx = v5055;

    // 0x1412f3c3e: imul rdx, r12
    rdx = v5077;

    // 0x1412f3c48: mov r13, rdi
    r13 = v4868;

    // 0x1412f3c4e: mov rbx, rdx
    rbx = v5085;

    // 0x1412f3c89: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3235;

    // 0x1412f3c8d: mov rcx, rdi
    rcx = v5163;

    // 0x1412f3cad: mov rax, r8
    rax = v4772;

    // 0x1412f3cb3: imul r10, r12
    r10 = v5146;

    // 0x1412f3cba: imul rdx, r12
    rdx = v5185;

    // 0x1412f3cd4: imul rdx, r15
    rdx = v5238;

    // 0x1412f3d44: add rax, rdx
    rax = v5379;

    // 0x1412f3d58: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3317;

    // 0x1412f3d5f: mov rsi, r9
    rsi = v5412;

    // 0x1412f3d62: xor rsi, rdx
    rsi = v5410;

    // 0x1412f3d69: mov rcx, rsi
    rcx = v5423;

    // 0x1412f3d70: mov rax, rsi
    rax = v5423;

    // 0x1412f3d84: mov r8, r9
    r8 = v5412;

    // 0x1412f3d87: mov r15, r9
    r15 = v5412;

    // 0x1412f3d8a: xor r8, rdi
    r8 = v5452;

    // 0x1412f3d91: mov rcx, r8
    rcx = v5465;

    // 0x1412f3d98: mov r9, r8
    r9 = v5465;

    // 0x1412f3dba: mov rdi, r15
    rdi = v5456;

    // 0x1412f3dbd: xor rdi, rsi
    rdi = v5516;

    // 0x1412f3dc4: mov rcx, rdi
    rcx = v5527;

    // 0x1412f3dcb: mov rdx, rdi
    rdx = v5527;

    // 0x1412f3de9: mov rdi, r15
    rdi = v5456;

    // 0x1412f3dec: mov r13, r15
    r13 = v5456;

    // 0x1412f3def: xor rdi, rsi
    rdi = v5574;

    // 0x1412f3df6: mov rcx, rdi
    rcx = v5587;

    // 0x1412f3dfd: mov r8, rdi
    r8 = v5587;

    // 0x1412f3e32: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3162;

    // 0x1412f3e39: imul r10, rdx
    r10 = v5226;

    // 0x1412f3e4a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3560;

    // 0x1412f3e4e: mov r8, qword ptr [rbp - 8]
    r8 = v5027;

    // 0x1412f3e7d: mov r15, rdx
    r15 = v5662;

    // 0x1412f3ec0: mov r9, r13
    r9 = v5578;

    // 0x1412f3ec3: xor r9, rdi
    r9 = v5837;

    // 0x1412f3eca: mov rcx, r9
    rcx = v5848;

    // 0x1412f3ed1: mov r10, r9
    r10 = v5848;

    // 0x1412f3efc: mov r8, rax
    r8 = v5909;

    // 0x1412f3f0d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2818;

    // 0x1412f3f14: xor rsi, rax
    rsi = v5929;

    // 0x1412f3f1b: mov rcx, rsi
    rcx = v5940;

    // 0x1412f3f22: mov rdi, rsi
    rdi = v5940;

    // 0x1412f3f42: mov rax, rdi
    rax = v5980;

    // 0x1412f3f45: sub rax, rdx
    rax = v6002;

    // 0x1412f3f55: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6014;

    // 0x1412f3f5a: mov rsi, rcx
    rsi = v6022;

    // 0x1412f3f67: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3822;

    // 0x1412f3f6e: mov r9, r8
    r9 = v6030;

    // 0x1412f3f71: xor r9, rax
    r9 = v6028;

    // 0x1412f3f78: mov rcx, r9
    rcx = v6041;

    // 0x1412f3f7f: mov rdi, r9
    rdi = v6041;

    // 0x1412f3f89: add rsi, rdx
    rsi = v6026;

    // 0x1412f3f9d: mov r9, r8
    r9 = v6030;

    // 0x1412f3fa0: xor r9, rax
    r9 = v6089;

    // 0x1412f3fa7: mov rcx, r9
    rcx = v6100;

    // 0x1412f3fae: mov rdx, r9
    rdx = v6100;

    // 0x1412f3fbf: mov r14, qword ptr [rbp - 0x60]
    r14 = v3131;

    // 0x1412f3ffd: mov r10, r8
    r10 = v6030;

    // 0x1412f4000: xor r10, rdi
    r10 = v6202;

    // 0x1412f4007: mov rcx, r10
    rcx = v6213;

    // 0x1412f400e: mov rbx, r10
    rbx = v6213;

    // 0x1412f4022: mov r13, r15
    r13 = v5761;

    // 0x1412f4045: mov rbx, r8
    rbx = v6030;

    // 0x1412f4048: xor rbx, r10
    rbx = v6288;

    // 0x1412f404f: mov rcx, rbx
    rcx = v6299;

    // 0x1412f4056: mov r15, rbx
    r15 = v6299;

    // 0x1412f4083: mov r10, rcx
    r10 = v6367;

    // 0x1412f4094: mov rdi, r8
    rdi = v6030;

    // 0x1412f4097: xor rdi, rax
    rdi = v6387;

    // 0x1412f409e: mov rcx, rdi
    rcx = v6398;

    // 0x1412f40a5: mov r8, rdi
    r8 = v6398;

    // 0x1412f40c0: mov rax, r8
    rax = v6438;

    // 0x1412f40ca: sub rax, r9
    rax = v6469;

    // 0x1412f40e4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4393;

    // 0x1412f40e8: xor rdi, rax
    rdi = v6495;

    // 0x1412f40ef: mov rcx, rdi
    rcx = v6506;

    // 0x1412f40f6: mov rdx, rdi
    rdx = v6506;

    // 0x1412f40fd: shr rdx, cl
    rdx = v6521;

    // 0x1412f4117: add rax, rsi
    rax = v6070;

    // 0x1412f4131: imul r15, r12
    r15 = v6588;

    // 0x1412f4142: mov r12, qword ptr [rbp - 0x48]
    r12 = v3291;

    // 0x1412f4146: mov r13, r12
    r13 = v6628;

    // 0x1412f4149: xor r13, rbx
    r13 = t46;

    // 0x1412f414c: imul r13, rbx
    r13 = t47;

    // 0x1412f4150: mov rcx, r13
    rcx = v6639;

    // 0x1412f4153: shr rcx, 0x3c
    rcx = t48;

    // 0x1412f4157: mov r10, r13
    r10 = v6639;

    // 0x1412f415a: shr r10, 0x20
    r10 = t49;

    // 0x1412f415e: shr r10, cl
    r10 = t50;

    // 0x1412f416e: xor r10, r13
    r10 = t51;

    // 0x1412f4171: imul r10, rbx
    r10 = t52;

    // 0x1412f417f: mov r13, r12
    r13 = v6628;

    // 0x1412f4182: xor r13, rbx
    r13 = t53;

    // 0x1412f4185: imul r13, rbx
    r13 = t54;

    // 0x1412f4189: mov rcx, r13
    rcx = v6700;

    // 0x1412f418c: shr rcx, 0x3c
    rcx = t55;

    // 0x1412f4190: mov rdx, r13
    rdx = v6700;

    // 0x1412f4193: shr rdx, 0x20
    rdx = t56;

    // 0x1412f4197: shr rdx, cl
    rdx = t57;

    // 0x1412f419a: xor rdx, r13
    rdx = t58;

    // 0x1412f419d: imul rdx, rbx
    rdx = t59;

    // 0x1412f41a1: xor r10, rdx
    r10 = t60;

    // 0x1412f41ae: xor rbx, r10
    rbx = t61;

    // 0x1412f41bb: mov rax, r12
    rax = v6628;

    // 0x1412f41be: xor rax, r10
    rax = t62;

    // 0x1412f41c1: imul rax, r10
    rax = t63;

    // 0x1412f41c5: mov rcx, rax
    rcx = v6767;

    // 0x1412f41c8: shr rcx, 0x3c
    rcx = t64;

    // 0x1412f41cc: mov r13, rax
    r13 = v6767;

    // 0x1412f41cf: shr r13, 0x20
    r13 = t65;

    // 0x1412f41d3: shr r13, cl
    r13 = t66;

    // 0x1412f41d6: xor r13, rax
    r13 = t67;

    // 0x1412f41d9: imul r13, r10
    r13 = t68;

    // 0x1412f41dd: xor r13, rdx
    r13 = t69;

    // 0x1412f41ea: xor rax, r13
    rax = t70;

    // 0x1412f41ed: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3560;

    // 0x1412f4201: or rax, rbx
    rax = t71;

    // 0x1412f4204: mov rax, qword ptr [rbp - 0x80]
    rax = v5716;

    // 0x1412f4210: sete bl
    rbx = t72;

    // 0x1412f421d: mov r11, r12
    r11 = v6628;

    // 0x1412f4220: xor r11, r10
    r11 = t73;

    // 0x1412f4223: imul r11, r10
    r11 = t74;

    // 0x1412f4227: mov rcx, r11
    rcx = v6875;

    // 0x1412f422a: shr rcx, 0x3c
    rcx = t75;

    // 0x1412f422e: mov r13, r11
    r13 = v6875;

    // 0x1412f4231: shr r13, 0x20
    r13 = t76;

    // 0x1412f4235: shr r13, cl
    r13 = t77;

    // 0x1412f4238: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5008;

    // 0x1412f423c: mov r14, qword ptr [rbp - 8]
    r14 = v5699;

    // 0x1412f4244: and bl, sil
    rbx = t78;

    // 0x1412f4247: xor r13, r11
    r13 = t79;

    // 0x1412f424a: imul r13, r10
    r13 = t80;

    // 0x1412f424e: xor r13, rdx
    r13 = t81;

    // 0x1412f425e: mov rax, qword ptr [rbp - 0x90]
    rax = v5112;

    // 0x1412f4265: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5193;

    // 0x1412f427c: sete cl
    rcx = t82;

    // 0x1412f4284: mov rbx, rcx
    rbx = v6973;

    // 0x1412f4291: mov r11, r12
    r11 = v6628;

    // 0x1412f4294: xor r11, rax
    r11 = t83;

    // 0x1412f4297: imul r11, rax
    r11 = t84;

    // 0x1412f429b: mov rcx, r11
    rcx = v6993;

    // 0x1412f429e: shr rcx, 0x3c
    rcx = t85;

    // 0x1412f42a2: mov r10, r11
    r10 = v6993;

    // 0x1412f42a5: shr r10, 0x20
    r10 = t86;

    // 0x1412f42a9: shr r10, cl
    r10 = t87;

    // 0x1412f42ac: xor r10, r11
    r10 = t88;

    // 0x1412f42af: imul r10, rax
    r10 = t89;

    // 0x1412f42b3: xor r10, rdx
    r10 = t90;

    // 0x1412f42b6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6070;

    // 0x1412f42ba: sub r10, rcx
    r10 = t91;

    // 0x1412f42bd: sub r10, r9
    r10 = v7042;

    // 0x1412f42c0: sub r10, r8
    r10 = v7050;

    // 0x1412f42c3: sub r10, r15
    r10 = t92;

    // 0x1412f42c6: sub r10, rdi
    r10 = v7066;

    // 0x1412f42d3: add rax, r10
    rax = t93;

    // 0x1412f42dd: add rcx, qword ptr [rbp - 0x30]
    rcx = v7092;

    // 0x1412f42e4: add rcx, rdi
    rcx = v7108;

    // 0x1412f42e7: mov rdx, rcx
    rdx = v7116;

    // 0x1412f42f7: mov rsi, rcx
    rsi = v7128;

    // 0x1412f4302: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3131;

    // 0x1412f430e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3647;

    // 0x1412f4312: mov rdx, r8
    rdx = v7172;

    // 0x1412f4318: add rsi, rax
    rsi = v7136;

    // 0x1412f431f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2805;

    // 0x1412f4326: sub rsi, rdx
    rsi = v7202;

    // 0x1412f4329: mov rax, qword ptr [rbp - 0x68]
    rax = v3118;

    // 0x1412f4335: or rax, qword ptr [rbp - 0x58]
    rax = v7214;

    // 0x1412f4339: or rax, qword ptr [rbp - 0x50]
    rax = v7232;

    // 0x1412f433d: mov r9, rax
    r9 = v7239;

    // 0x1412f4348: mov rax, r14
    rax = v6954;

    // 0x1412f434e: mov rcx, r9
    rcx = v7246;

    // 0x1412f4351: mov r10, r9
    r10 = v7246;

    // 0x1412f4358: imul rcx, rsi
    rcx = v7204;

    // 0x1412f435c: sub rax, rdx
    rax = v7267;

    // 0x1412f435f: add rdx, rcx
    rdx = v7289;

    // 0x1412f4362: sub rax, rcx
    rax = t94;

    // 0x1412f4365: sub rsi, rcx
    rsi = t95;

    // 0x1412f4368: mov r9, qword ptr [rbp - 0x40]
    r9 = v6596;

    // 0x1412f436c: imul rax, r9
    rax = v7309;

    // 0x1412f4370: add rdx, rax
    rdx = t96;

    // 0x1412f4373: mov rcx, rsi
    rcx = v7317;

    // 0x1412f4376: sub rcx, rax
    rcx = t97;

    // 0x1412f4379: or rbx, qword ptr [rbp - 0x20]
    rbx = v6834;

    // 0x1412f4385: add rcx, rdx
    rcx = v7331;

    // 0x1412f438f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3209;

    // 0x1412f4396: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3276;

    // 0x1412f439d: sub rsi, rdx
    rsi = t98;

    // 0x1412f43a0: mov rax, r10
    rax = v7276;

    // 0x1412f43a3: imul rax, rsi
    rax = v7394;

    // 0x1412f43b4: sub rcx, rdx
    rcx = t99;

    // 0x1412f43b7: mov rdi, rdx
    rdi = v7392;

    // 0x1412f43ba: sub rcx, rax
    rcx = t100;

    // 0x1412f43c7: add rdx, rcx
    rdx = t101;

    // 0x1412f43ca: lea rcx, [rax + rdi]
    rcx = t102;

    // 0x1412f43ce: sub rsi, rax
    rsi = t103;

    // 0x1412f43d1: imul rdx, r9
    rdx = v7437;

    // 0x1412f43d5: add rcx, rdx
    rcx = t104;

    // 0x1412f43d8: mov rax, rsi
    rax = v7447;

    // 0x1412f43db: sub rax, rdx
    rax = t105;

    // 0x1412f43e2: add rax, rcx
    rax = v7459;

    // 0x1412f43ec: mov rcx, r8
    rcx = v7172;

    // 0x1412f43f1: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3222;

    // 0x1412f43f8: or eax, r12d
    rax = t106;

    // 0x1412f43fb: lea r9d, [r8 + r12]
    r9 = t107;

    // 0x1412f43ff: mov esi, r9d
    rsi = t107;

    // 0x1412f4410: and esi, r11d
    rsi = t108;

    // 0x1412f4416: mov rdx, r12
    rdx = v7504;

    // 0x1412f4419: shr rdx, 0x15
    rdx = t109;

    // 0x1412f4426: lea r10d, [rcx + rdx]
    r10 = t110;

    // 0x1412f442a: or ecx, edx
    rcx = t111;

    // 0x1412f4430: seta dil
    rdi = t112;

    // 0x1412f4439: seta al
    rax = t113;

    // 0x1412f443c: add r10d, edi
    r10 = t114;

    // 0x1412f443f: mov r15d, edi
    r15 = t115;

    // 0x1412f4442: mov edi, r10d
    rdi = t114;

    // 0x1412f4445: sub r10d, ecx
    r10 = t116;

    // 0x1412f4448: sub r10d, eax
    r10 = t117;

    // 0x1412f444b: mov r13d, eax
    r13 = t118;

    // 0x1412f444e: mov esi, r10d
    rsi = t117;

    // 0x1412f4451: shl r10, 0x15
    r10 = t119;

    // 0x1412f4455: or r9, r10
    r9 = v7660;

    // 0x1412f4458: and edi, r11d
    rdi = t120;

    // 0x1412f445b: and esi, r11d
    rsi = t121;

    // 0x1412f445e: mov r10, r8
    r10 = v7172;

    // 0x1412f4471: mov r8, r12
    r8 = v7504;

    // 0x1412f4474: shr r8, 0x2a
    r8 = t122;

    // 0x1412f447c: lea eax, [r10 + r8]
    rax = t123;

    // 0x1412f4480: or r10d, r8d
    r10 = t124;

    // 0x1412f4488: seta r14b
    r14 = t125;

    // 0x1412f4490: add edx, r15d
    rdx = t126;

    // 0x1412f449c: sete r8b
    r8 = t127;

    // 0x1412f44a0: mov ebx, r8d
    rbx = t128;

    // 0x1412f44a3: and ebx, r15d
    rbx = t129;

    // 0x1412f44a6: or ebx, r14d
    rbx = t130;

    // 0x1412f44ae: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5271;

    // 0x1412f44c4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5676;

    // 0x1412f44cb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5763;

    // 0x1412f44dd: seta r15b
    r15 = t131;

    // 0x1412f44e8: add ecx, r13d
    rcx = t132;

    // 0x1412f44eb: neg ecx
    rcx = t133;

    // 0x1412f44f5: sete dil
    rdi = t134;

    // 0x1412f4503: and rdx, r9
    rdx = t135;

    // 0x1412f4506: mov r9d, edi
    r9 = t136;

    // 0x1412f4509: and r9d, r13d
    r9 = t137;

    // 0x1412f450c: or r9d, r15d
    r9 = t138;

    // 0x1412f450f: add eax, ebx
    rax = t139;

    // 0x1412f4511: mov esi, eax
    rsi = t139;

    // 0x1412f4513: and esi, r11d
    rsi = t140;

    // 0x1412f4516: sub eax, r10d
    rax = t141;

    // 0x1412f4519: sub eax, r9d
    rax = t142;

    // 0x1412f451c: and r11d, eax
    r11 = t143;

    // 0x1412f451f: shl rax, 0x2a
    rax = t144;

    // 0x1412f4523: or rdx, rax
    rdx = t145;

    // 0x1412f4526: shr r12, 0x3f
    r12 = t146;

    // 0x1412f452a: mov rax, qword ptr [rbp - 0x70]
    rax = v3647;

    // 0x1412f4532: mov ecx, r12d
    rcx = t147;

    // 0x1412f4535: xor cl, al
    rcx = t148;

    // 0x1412f4537: or r12b, al
    r12 = v7993;

    // 0x1412f453a: xor r12b, cl
    r12 = t149;

    // 0x1412f454a: mov rax, qword ptr [rbp - 0x128]
    rax = v5391;

    // 0x1412f4551: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5778;

    // 0x1412f4558: mov r13, qword ptr [rbp - 0x98]
    r13 = v7833;

    // 0x1412f4563: and r8b, byte ptr [rbp - 0x80]
    r8 = t150;

    // 0x1412f4567: or r14b, r8b
    r14 = t151;

    // 0x1412f456a: add ebx, dword ptr [rbp - 0x78]
    rbx = t152;

    // 0x1412f4573: sete al
    rax = t153;

    // 0x1412f4576: and al, r14b
    rax = t154;

    // 0x1412f4579: or al, byte ptr [rbp - 0xb8]
    rax = t155;

    // 0x1412f457f: xor al, r12b
    rax = t156;

    // 0x1412f4585: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x1412f458c: mov rcx, qword ptr [rbp - 8]
    rcx = v7183;

    // 0x1412f4594: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7371;

    // 0x1412f45a0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7481;

    // 0x1412f45ac: seta cl
    rcx = t157;

    // 0x1412f45af: and dil, byte ptr [rbp - 0xdc]
    rdi = t158;

    // 0x1412f45b6: or r15b, dil
    r15 = t159;

    // 0x1412f45b9: add r9d, r10d
    r9 = t160;

    // 0x1412f45bc: neg r9d
    r9 = t161;

    // 0x1412f45c6: sete bl
    rbx = t162;

    // 0x1412f45c9: and bl, r15b
    rbx = t163;

    // 0x1412f45cc: or bl, cl
    rbx = t164;

    // 0x1412f45ce: xor bl, al
    rbx = t165;

    // 0x1412f45d0: movzx eax, bl
    rax = t166;

    // 0x1412f45d3: shl rax, 0x3f
    rax = t167;

    // 0x1412f45d7: btr rdx, 0x3f
    rdx = t168;

    // 0x1412f45dc: or rdx, rax
    rdx = t169;

    // 0x1412f45df: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6954;

    // 0x1412f45e6: mov rax, rdi
    rax = v8249;

    // 0x1412f460a: or rdi, rax
    rdi = v8302;

    // 0x1412f460d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3250;

    // 0x1412f4614: sub rsi, rdx
    rsi = t170;

    // 0x1412f4617: mov rax, rsi
    rax = v8318;

    // 0x1412f461a: imul rax, qword ptr [rbp - 0x48]
    rax = v8326;

    // 0x1412f461f: sub rdi, rdx
    rdi = t171;

    // 0x1412f4622: lea rcx, [rax + rdx]
    rcx = t172;

    // 0x1412f4626: sub rdi, rax
    rdi = t173;

    // 0x1412f4629: sub rsi, rax
    rsi = t174;

    // 0x1412f462c: mov r13, qword ptr [rbp - 0x40]
    r13 = v6596;

    // 0x1412f4630: imul rdi, r13
    rdi = v8342;

    // 0x1412f4634: add rcx, rdi
    rcx = t175;

    // 0x1412f4637: sub rsi, rdi
    rsi = t176;

    // 0x1412f463f: add rsi, rcx
    rsi = v8364;

    // 0x1412f464a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2818;

    // 0x1412f4651: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3263;

    // 0x1412f4658: sub rdx, rdi
    rdx = v8405;

    // 0x1412f4665: mov r8, qword ptr [rbp - 0x58]
    r8 = v5909;

    // 0x1412f4677: add r14, rsi
    r14 = v8423;

    // 0x1412f467a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7214;

    // 0x1412f467e: imul r14, rcx
    r14 = v8425;

    // 0x1412f4682: or rcx, qword ptr [rbp - 0x20]
    rcx = v8433;

    // 0x1412f4686: or rcx, qword ptr [rbp - 0x18]
    rcx = v8439;

    // 0x1412f468a: or rcx, r8
    rcx = v8446;

    // 0x1412f468d: mov r15, qword ptr [rbp - 0x50]
    r15 = v6367;

    // 0x1412f4691: or rcx, r15
    rcx = v8453;

    // 0x1412f4697: imul rcx, rdx
    rcx = v8407;

    // 0x1412f469b: add rcx, rdi
    rcx = v8476;

    // 0x1412f469e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3317;

    // 0x1412f46a5: sub rdi, r10
    rdi = v8403;

    // 0x1412f46b6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3118;

    // 0x1412f46ba: or r8, rbx
    r8 = v8504;

    // 0x1412f46c1: add r10, r8
    r10 = v8513;

    // 0x1412f46c4: mov r11, qword ptr [rbp - 0x70]
    r11 = v3647;

    // 0x1412f46c8: sub r11, r10
    r11 = v8525;

    // 0x1412f46d0: add r8, r11
    r8 = v8535;

    // 0x1412f46d3: sub rdi, r8
    rdi = v8490;

    // 0x1412f46e4: mov rax, qword ptr [rbp - 0x60]
    rax = v3131;

    // 0x1412f46eb: sub r8, r10
    r8 = v8563;

    // 0x1412f46ee: sub r8, r11
    r8 = v8570;

    // 0x1412f46f1: sub r8, rdi
    r8 = v8578;

    // 0x1412f4701: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5315;

    // 0x1412f4708: sub r8, r10
    r8 = v8604;

    // 0x1412f470b: sub r8, r11
    r8 = v8606;

    // 0x1412f470e: add r11, r10
    r11 = v8517;

    // 0x1412f4711: sub r8, rdi
    r8 = v8614;

    // 0x1412f4714: add r11, rdi
    r11 = v8555;

    // 0x1412f4717: imul r9, r13
    r9 = v8596;

    // 0x1412f471e: add r11, r9
    r11 = v8646;

    // 0x1412f4721: mov r9, qword ptr [rbp - 0x10]
    r9 = v7349;

    // 0x1412f4729: add r11, r8
    r11 = v8658;

    // 0x1412f473c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3304;

    // 0x1412f4743: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3822;

    // 0x1412f474a: sub rdi, rcx
    rdi = v8702;

    // 0x1412f474d: mov r8, qword ptr [rbp - 0x48]
    r8 = v7246;

    // 0x1412f4751: imul r8, rdi
    r8 = v8706;

    // 0x1412f4755: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7850;

    // 0x1412f475c: sub r10, rcx
    r10 = v8720;

    // 0x1412f475f: add rcx, r8
    rcx = v8716;

    // 0x1412f4762: sub r10, r8
    r10 = t177;

    // 0x1412f4765: sub rdi, r8
    rdi = t178;

    // 0x1412f4768: imul r10, r13
    r10 = v8738;

    // 0x1412f476c: add rcx, r10
    rcx = t179;

    // 0x1412f476f: sub rdi, r10
    rdi = t180;

    // 0x1412f4776: add rdi, rcx
    rdi = v8758;

    // 0x1412f4781: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3162;

    // 0x1412f4795: mov r10, qword ptr [rbp - 0x108]
    r10 = v2792;

    // 0x1412f47aa: mov r11, rbx
    r11 = v8504;

    // 0x1412f4816: mov r8, r10
    r8 = v8808;

    // 0x1412f4823: imul rcx, r11
    rcx = v8952;

    // 0x1412f4856: add r8, r9
    r8 = v8998;

    // 0x1412f4896: sub rsi, rcx
    rsi = v9057;

    // 0x1412f48a6: imul rdi, r13
    rdi = v9089;

    // 0x1412f48bf: sub rsi, r8
    rsi = v9101;

    // 0x1412f48d4: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3248;

    // 0x1412f48de: add rdx, rcx
    rdx = v9153;

    // 0x1412f48e4: add rdx, r8
    rdx = v9169;

    // 0x1412f48e7: add rdx, r9
    rdx = v9177;

    // 0x1412f4902: pop rbp
    rbp = v2057;

    // 0x140457f77: mov rsp, r12
    rsp = v8123;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8138;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8151;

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
    r9 = v8384;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8672;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8480;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v8778;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9243;

    // 0x14014ff7b: mov rax, rcx
    rax = v9237;

    // 0x14014ff88: mov r10, rsi
    r10 = v9371;

    // 0x14014ff8b: imul r10, r8
    r10 = t181;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9379;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t182;

    // 0x14014ff96: mov rcx, r10
    rcx = v9379;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t183;

    // 0x14014ff9d: shr rbx, cl
    rbx = t184;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9293;

    // 0x14014ffa3: xor rbx, r10
    rbx = t185;

    // 0x14014ffa6: imul rbx, r8
    rbx = t186;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t187;

    // 0x14014ffad: shl rax, 0x30
    rax = t188;

    // 0x14014ffb1: or rax, r9
    rax = t189;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t190;

    // 0x14014ffc9: neg rcx
    rcx = t191;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t192;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t193;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t194;

    // 0x14014fff8: imul rdx, rbx
    rdx = t195;

    // 0x140150003: sub r9, rdx
    r9 = t196;

    // 0x140150006: mov rdx, rax
    rdx = v9435;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v9498;

    // 0x140097d94: mov rax, rcx
    rax = v9475;

    // 0x140097da1: mov r10, rcx
    r10 = v9475;

    // 0x140097da4: imul r10, rdx
    r10 = t197;

    // 0x140097da8: mov rsi, r10
    rsi = v9556;

    // 0x140097dab: shr rsi, 0x20
    rsi = t198;

    // 0x140097daf: mov rcx, r10
    rcx = v9556;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t199;

    // 0x140097db6: shr rsi, cl
    rsi = t200;

    // 0x140097db9: xor rsi, r10
    rsi = t201;

    // 0x140097dbc: imul rsi, rdx
    rsi = t202;

    // 0x140097dc0: xor rsi, rax
    rsi = t203;

    // 0x140097dcd: imul rax, rsi
    rax = t204;

    // 0x140097ddb: xor rcx, rax
    rcx = t205;

    // 0x140097de8: imul rax, rsi
    rax = t206;

    // 0x140097df6: xor r11, rax
    r11 = t207;

    // 0x140097e03: imul rax, rsi
    rax = t208;

    // 0x140097e11: xor rsi, rax
    rsi = t209;

    // 0x140097e14: mov r10, rcx
    r10 = v9611;

    // 0x140097e1c: mov rax, r10
    rax = v9648;

    // 0x140097e1f: mul r9
    rax = t210;
    rdx = t211;

    // 0x140097e22: div r8
    rax = t212;
    rdx = t213;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t214;
    *(uint8_t*)0x7fff001fee4e = t215;
    *(uint8_t*)0x7fff001fee4d = t216;
    *(uint8_t*)0x7fff001fee4c = t217;
    *(uint8_t*)0x7fff001fee4b = t218;
    *(uint8_t*)0x7fff001fee4a = t219;
    *(uint8_t*)0x7fff001fee49 = t220;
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
    *(uint8_t*)0x7fff001fee77 = t221;
    *(uint8_t*)0x7fff001fee76 = t222;
    *(uint8_t*)0x7fff001fee75 = t223;
    *(uint8_t*)0x7fff001fee74 = t224;
    *(uint8_t*)0x7fff001fee73 = t225;
    *(uint8_t*)0x7fff001fee72 = t226;
    *(uint8_t*)0x7fff001fee71 = t227;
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
    *(uint8_t*)0x7fff001fee97 = t228;
    *(uint8_t*)0x7fff001fee96 = t229;
    *(uint8_t*)0x7fff001fee95 = t230;
    *(uint8_t*)0x7fff001fee94 = t231;
    *(uint8_t*)0x7fff001fee93 = t232;
    *(uint8_t*)0x7fff001fee92 = t233;
    *(uint8_t*)0x7fff001fee91 = t234;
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
    *(uint8_t*)0x7fff001feecf = t235;
    *(uint8_t*)0x7fff001feece = t236;
    *(uint8_t*)0x7fff001feecd = t237;
    *(uint8_t*)0x7fff001feecc = t238;
    *(uint8_t*)0x7fff001feecb = t239;
    *(uint8_t*)0x7fff001feeca = t240;
    *(uint8_t*)0x7fff001feec9 = t241;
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
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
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
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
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
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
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
    *(uint8_t*)0x7fff001fef97 = t277;
    *(uint8_t*)0x7fff001fef96 = t278;
    *(uint8_t*)0x7fff001fef95 = t279;
    *(uint8_t*)0x7fff001fef94 = t280;
    *(uint8_t*)0x7fff001fef93 = t281;
    *(uint8_t*)0x7fff001fef92 = t282;
    *(uint8_t*)0x7fff001fef91 = t283;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t284;
    *(uint8_t*)0x7fff001fef9e = t285;
    *(uint8_t*)0x7fff001fef9d = t286;
    *(uint8_t*)0x7fff001fef9c = t287;
    *(uint8_t*)0x7fff001fef9b = t288;
    *(uint8_t*)0x7fff001fef9a = t289;
    *(uint8_t*)0x7fff001fef99 = t290;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t291;
    *(uint8_t*)0x7fff001fefb6 = t292;
    *(uint8_t*)0x7fff001fefb5 = t293;
    *(uint8_t*)0x7fff001fefb4 = t294;
    *(uint8_t*)0x7fff001fefb3 = t295;
    *(uint8_t*)0x7fff001fefb2 = t296;
    *(uint8_t*)0x7fff001fefb1 = t297;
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

    // 0x1403dd8c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414b3e57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414b3e68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412f34fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412f350c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x69;
    *(uint8_t*)0x7fff001fed2e = 0x77;
    *(uint8_t*)0x7fff001fed2d = 0xc3;
    *(uint8_t*)0x7fff001fed2c = 0xcf;
    *(uint8_t*)0x7fff001fed2b = 0x76;
    *(uint8_t*)0x7fff001fed2a = 0x5c;
    *(uint8_t*)0x7fff001fed29 = 0x44;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1412f3518: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t298;
    *(uint8_t*)0x7fff001fed66 = t299;
    *(uint8_t*)0x7fff001fed65 = t300;
    *(uint8_t*)0x7fff001fed64 = t301;
    *(uint8_t*)0x7fff001fed63 = t302;
    *(uint8_t*)0x7fff001fed62 = t303;
    *(uint8_t*)0x7fff001fed61 = t304;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1412f35cd: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2911;

    // 0x1412f361d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3647: cmp r11, rax
    *(bytes<0>*)<sym> = 0x21a1b5447afb4bd5;

    // 0x1412f365b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x21a1b5447afb4bd6;

    // 0x1412f366c: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1412f3685: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t305;
    *(uint8_t*)0x7fff001fed6e = t306;
    *(uint8_t*)0x7fff001fed6d = t307;
    *(uint8_t*)0x7fff001fed6c = t308;
    *(uint8_t*)0x7fff001fed6b = t309;
    *(uint8_t*)0x7fff001fed6a = t310;
    *(uint8_t*)0x7fff001fed69 = t311;
    *(uint64_t*)0x7fff001fed68 = v3209;

    // 0x1412f3694: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t312;
    *(uint8_t*)0x7fff001fed7e = t313;
    *(uint8_t*)0x7fff001fed7d = t314;
    *(uint8_t*)0x7fff001fed7c = t315;
    *(uint8_t*)0x7fff001fed7b = t316;
    *(uint8_t*)0x7fff001fed7a = t317;
    *(uint8_t*)0x7fff001fed79 = t318;
    *(uint64_t*)0x7fff001fed78 = v3222;

    // 0x1412f36a3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3235;

    // 0x1412f36b7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t319;
    *(uint8_t*)0x7fff001fecee = t320;
    *(uint8_t*)0x7fff001feced = t321;
    *(uint8_t*)0x7fff001fecec = t322;
    *(uint8_t*)0x7fff001feceb = t323;
    *(uint8_t*)0x7fff001fecea = t324;
    *(uint8_t*)0x7fff001fece9 = t325;
    *(uint64_t*)0x7fff001fece8 = v3250;

    // 0x1412f36c6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t326;
    *(uint8_t*)0x7fff001fece6 = t327;
    *(uint8_t*)0x7fff001fece5 = t328;
    *(uint8_t*)0x7fff001fece4 = t329;
    *(uint8_t*)0x7fff001fece3 = t330;
    *(uint8_t*)0x7fff001fece2 = t331;
    *(uint8_t*)0x7fff001fece1 = t332;
    *(uint64_t*)0x7fff001fece0 = v3263;

    // 0x1412f36d5: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t333;
    *(uint8_t*)0x7fff001fed86 = t334;
    *(uint8_t*)0x7fff001fed85 = t335;
    *(uint8_t*)0x7fff001fed84 = t336;
    *(uint8_t*)0x7fff001fed83 = t337;
    *(uint8_t*)0x7fff001fed82 = t338;
    *(uint8_t*)0x7fff001fed81 = t339;
    *(uint64_t*)0x7fff001fed80 = v3276;

    // 0x1412f36ec: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t340;
    *(uint8_t*)0x7fff001fedee = t341;
    *(uint8_t*)0x7fff001feded = t342;
    *(uint8_t*)0x7fff001fedec = t343;
    *(uint8_t*)0x7fff001fedeb = t344;
    *(uint8_t*)0x7fff001fedea = t345;
    *(uint8_t*)0x7fff001fede9 = t346;
    *(uint64_t*)0x7fff001fede8 = v3291;

    // 0x1412f36f8: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t347;
    *(uint8_t*)0x7fff001fecde = t348;
    *(uint8_t*)0x7fff001fecdd = t349;
    *(uint8_t*)0x7fff001fecdc = t350;
    *(uint8_t*)0x7fff001fecdb = t351;
    *(uint8_t*)0x7fff001fecda = t352;
    *(uint8_t*)0x7fff001fecd9 = t353;
    *(uint64_t*)0x7fff001fecd8 = v3304;

    // 0x1412f3703: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3317;

    // 0x1412f3724: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v3343;

    // 0x1412f375c: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fedf8 = v3317;

    // 0x1412f37c2: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xfc1e8367d799773c;

    // 0x1412f37ec: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3560;

    // 0x1412f3801: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3647;

    // 0x1412f384f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3248;

    // 0x1412f385c: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3162;

    // 0x1412f3882: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1412f38b9: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3118;

    // 0x1412f38f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3956;

    // 0x1412f3908: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x67;
    *(uint8_t*)0x7fff001fedd6 = 0xcd;
    *(uint8_t*)0x7fff001fedd5 = 0x98;
    *(uint8_t*)0x7fff001fedd4 = 0x94;
    *(uint8_t*)0x7fff001fedd3 = 0x9f;
    *(uint8_t*)0x7fff001fedd2 = 0x9e;
    *(uint8_t*)0x7fff001fedd1 = 0xd1;
    *(uint64_t*)0x7fff001fedd0 = v3131;

    // 0x1412f390f: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t361;
    *(uint8_t*)0x7fff001fee2e = t362;
    *(uint8_t*)0x7fff001fee2d = t363;
    *(uint8_t*)0x7fff001fee2c = t364;
    *(uint8_t*)0x7fff001fee2b = t365;
    *(uint8_t*)0x7fff001fee2a = t366;
    *(uint8_t*)0x7fff001fee29 = t367;
    *(uint64_t*)0x7fff001fee28 = v3995;

    // 0x1412f3944: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
    *(uint64_t*)0x7fff001fee20 = v4053;

    // 0x1412f394c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t375;
    *(uint8_t*)0x7fff001fed8e = t376;
    *(uint8_t*)0x7fff001fed8d = t377;
    *(uint8_t*)0x7fff001fed8c = t378;
    *(uint8_t*)0x7fff001fed8b = t379;
    *(uint8_t*)0x7fff001fed8a = t380;
    *(uint8_t*)0x7fff001fed89 = t381;
    *(uint64_t*)0x7fff001fed88 = v4072;

    // 0x1412f397f: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3822;

    // 0x1412f398d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3999: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f39c2: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f39d5: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f39dd: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3a3d: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001fedff = 0x47;
    *(uint8_t*)0x7fff001fedfe = 0x46;
    *(uint8_t*)0x7fff001fedfd = 0x3d;
    *(uint8_t*)0x7fff001fedfc = 0xba;
    *(uint8_t*)0x7fff001fedfb = 0x2a;
    *(uint8_t*)0x7fff001fedfa = 0x89;
    *(uint8_t*)0x7fff001fedf9 = 0x8d;
    *(uint64_t*)0x7fff001fedf8 = v4442;

    // 0x1412f3a94: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4393;

    // 0x1412f3ab7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4466;

    // 0x1412f3b0f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3c09: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
    *(uint64_t*)0x7fff001fee20 = v5008;

    // 0x1412f3c10: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t389;
    *(uint8_t*)0x7fff001fee2e = t390;
    *(uint8_t*)0x7fff001fee2d = t391;
    *(uint8_t*)0x7fff001fee2c = t392;
    *(uint8_t*)0x7fff001fee2b = t393;
    *(uint8_t*)0x7fff001fee2a = t394;
    *(uint8_t*)0x7fff001fee29 = t395;
    *(uint64_t*)0x7fff001fee28 = v5027;

    // 0x1412f3c58: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5112;

    // 0x1412f3ca6: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint64_t*)0x7fff001feda8 = v5193;

    // 0x1412f3cd8: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5271;

    // 0x1412f3d09: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x5c;
    *(uint8_t*)0x7fff001fed96 = 0x76;
    *(uint8_t*)0x7fff001fed95 = 0xba;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0x69;
    *(uint8_t*)0x7fff001fed92 = 0x24;
    *(uint8_t*)0x7fff001fed91 = 0xc0;
    *(uint64_t*)0x7fff001fed90 = v5315;

    // 0x1412f3d47: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5391;

    // 0x1412f3e43: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x33;
    *(uint8_t*)0x7fff001fed19 = 0x7b;
    *(uint64_t*)0x7fff001fed18 = v5676;

    // 0x1412f3e56: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5699;

    // 0x1412f3e64: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5716;

    // 0x1412f3e84: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5763;

    // 0x1412f3e8f: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5778;

    // 0x1412f3e99: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x60;
    *(uint8_t*)0x7fff001fed8d = 0xa3;
    *(uint8_t*)0x7fff001fed8c = 0x84;
    *(uint8_t*)0x7fff001fed8b = 0xa5;
    *(uint8_t*)0x7fff001fed8a = 0xe6;
    *(uint8_t*)0x7fff001fed89 = 0xf5;
    *(uint64_t*)0x7fff001fed88 = v5793;

    // 0x1412f3eef: cmp r10, rax
    *(bytes<0>*)<sym> = 0x408da051c02057f7;

    // 0x1412f3eff: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5909;

    // 0x1412f3f37: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x86;
    *(uint8_t*)0x7fff001fecfe = 0x36;
    *(uint8_t*)0x7fff001fecfd = 0x26;
    *(uint8_t*)0x7fff001fecfc = 0x10;
    *(uint8_t*)0x7fff001fecfb = 0xf2;
    *(uint8_t*)0x7fff001fecfa = 0xb8;
    *(uint8_t*)0x7fff001fecf9 = 0x96;
    *(uint64_t*)0x7fff001fecf8 = v5980;

    // 0x1412f3fc9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6144;

    // 0x1412f3fed: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x949951f6a5272c8a;

    // 0x1412f4034: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x719322f507b879a9;

    // 0x1412f4074: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x56ff4d73aa1b9b7a;

    // 0x1412f4086: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6367;

    // 0x1412f40b9: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xf5;
    *(uint8_t*)0x7fff001fed06 = 0xec;
    *(uint8_t*)0x7fff001fed05 = 0xe1;
    *(uint8_t*)0x7fff001fed04 = 0x5e;
    *(uint8_t*)0x7fff001fed03 = 0xa6;
    *(uint8_t*)0x7fff001fed02 = 0x60;
    *(uint8_t*)0x7fff001fed01 = 0xdc;
    *(uint64_t*)0x7fff001fed00 = v6438;

    // 0x1412f40c3: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6070;

    // 0x1412f4113: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6557;

    // 0x1412f412d: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6596;

    // 0x1412f41f9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6834;

    // 0x1412f4240: mov dword ptr [r14 + rcx], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x1;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x1412f425b: cmp r13, rax
    *(bytes<0>*)<sym> = t396;

    // 0x1412f4270: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6954;

    // 0x1412f42fa: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6980;

    // 0x1412f431b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xea;
    *(uint8_t*)0x7fff001fee2e = 0x1c;
    *(uint8_t*)0x7fff001fee2d = 0x88;
    *(uint8_t*)0x7fff001fee2c = 0xa2;
    *(uint8_t*)0x7fff001fee2b = 0x1;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xc8;
    *(uint64_t*)0x7fff001fee28 = v7183;

    // 0x1412f4331: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7214;

    // 0x1412f4354: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7246;

    // 0x1412f4381: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7349;

    // 0x1412f4388: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t397;
    *(uint8_t*)0x7fff001fed66 = t398;
    *(uint8_t*)0x7fff001fed65 = t399;
    *(uint8_t*)0x7fff001fed64 = t400;
    *(uint8_t*)0x7fff001fed63 = t401;
    *(uint8_t*)0x7fff001fed62 = t402;
    *(uint8_t*)0x7fff001fed61 = t403;
    *(uint64_t*)0x7fff001fed60 = v7371;

    // 0x1412f43e5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t404;
    *(uint8_t*)0x7fff001fed6e = t405;
    *(uint8_t*)0x7fff001fed6d = t406;
    *(uint8_t*)0x7fff001fed6c = t407;
    *(uint8_t*)0x7fff001fed6b = t408;
    *(uint8_t*)0x7fff001fed6a = t409;
    *(uint8_t*)0x7fff001fed69 = t410;
    *(uint64_t*)0x7fff001fed68 = v7481;

    // 0x1412f43f8: or eax, r12d
    *(bytes<0>*)<sym> = t411;

    // 0x1412f43fb: lea r9d, [r8 + r12]
    *(bytes<0>*)<sym> = t411;

    // 0x1412f4410: and esi, r11d
    *(bytes<0>*)<sym> = t412;

    // 0x1412f4426: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t413;

    // 0x1412f442a: or ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x1412f442e: cmp eax, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1412f4436: cmp r9d, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1412f443c: add r10d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x1412f443f: mov r15d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x1412f4445: sub r10d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x1412f4448: sub r10d, eax
    *(bytes<0>*)<sym> = t418;

    // 0x1412f444b: mov r13d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x1412f4458: and edi, r11d
    *(bytes<0>*)<sym> = t420;

    // 0x1412f445b: and esi, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x1412f446b: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1412f4478: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t422;
    *(uint8_t*)0x7fff001fedbe = t423;
    *(uint8_t*)0x7fff001fedbd = t424;
    *(uint8_t*)0x7fff001fedbc = t425;
    *(uint8_t*)0x7fff001fedbb = t426;
    *(uint8_t*)0x7fff001fedba = t427;
    *(uint8_t*)0x7fff001fedb9 = t428;
    *(uint64_t*)0x7fff001fedb8 = v7717;

    // 0x1412f447c: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t429;

    // 0x1412f4480: or r10d, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x1412f4486: cmp ebx, edi
    *(bytes<0>*)<sym> = t430;

    // 0x1412f448c: mov dword ptr [rbp - 0x80], r15d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = v7632;

    // 0x1412f4490: add edx, r15d
    *(bytes<0>*)<sym> = t431;

    // 0x1412f4496: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t432;

    // 0x1412f44a0: mov ebx, r8d
    *(bytes<0>*)<sym> = t433;

    // 0x1412f44a3: and ebx, r15d
    *(bytes<0>*)<sym> = t434;

    // 0x1412f44a6: or ebx, r14d
    *(bytes<0>*)<sym> = t435;

    // 0x1412f44ac: cmp esi, edi
    *(bytes<0>*)<sym> = t436;

    // 0x1412f44bd: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7833;

    // 0x1412f44d6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7850;

    // 0x1412f44e1: mov dword ptr [rbp - 0xdc], r13d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t437;
    *(uint32_t*)0x7fff001fed54 = v7655;

    // 0x1412f44e8: add ecx, r13d
    *(bytes<0>*)<sym> = t438;

    // 0x1412f44eb: neg ecx
    *(bytes<0>*)<sym> = t439;

    // 0x1412f44ef: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t440;

    // 0x1412f4506: mov r9d, edi
    *(bytes<0>*)<sym> = t441;

    // 0x1412f4509: and r9d, r13d
    *(bytes<0>*)<sym> = t442;

    // 0x1412f450c: or r9d, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x1412f450f: add eax, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x1412f4513: and esi, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x1412f4516: sub eax, r10d
    *(bytes<0>*)<sym> = t446;

    // 0x1412f4519: sub eax, r9d
    *(bytes<0>*)<sym> = t447;

    // 0x1412f451c: and r11d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1412f4532: mov ecx, r12d
    *(bytes<0>*)<sym> = t449;

    // 0x1412f453d: cmp dword ptr [rbp - 0x88], esi
    *(bytes<0>*)<sym> = t450;

    // 0x1412f455f: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8045;

    // 0x1412f456a: add ebx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t451;

    // 0x1412f456d: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t452;

    // 0x1412f4582: cmp r11d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x1412f4590: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xea;
    *(uint8_t*)0x7fff001fee46 = 0x1c;
    *(uint8_t*)0x7fff001fee45 = 0x88;
    *(uint8_t*)0x7fff001fee44 = 0xa2;
    *(uint8_t*)0x7fff001fee43 = 0x1;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xc8;
    *(uint64_t*)0x7fff001fee40 = v8125;

    // 0x1412f459b: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v8138;

    // 0x1412f45a7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v8151;

    // 0x1412f45b9: add r9d, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x1412f45bc: neg r9d
    *(bytes<0>*)<sym> = t469;

    // 0x1412f45bf: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t470;

    // 0x1412f45d0: movzx eax, bl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x1412f4642: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v8384;

    // 0x1412f472c: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8672;

    // 0x1412f4734: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t480;
    *(uint8_t*)0x7fff001fef3e = t481;
    *(uint8_t*)0x7fff001fef3d = t482;
    *(uint8_t*)0x7fff001fef3c = t483;
    *(uint8_t*)0x7fff001fef3b = t484;
    *(uint8_t*)0x7fff001fef3a = t485;
    *(uint8_t*)0x7fff001fef39 = t486;
    *(uint64_t*)0x7fff001fef38 = v8480;

    // 0x1412f4779: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v8778;

    // 0x1412f47d6: mov dword ptr [r12 + 0x198], ebx
    *(uint32_t*)0x7fff001fefd8 = 0x3cf91b96;

    // 0x1412f4804: mov dword ptr [r12 + 0x19c], ecx
    *(uint32_t*)0x7fff001fefdc = 0x5d1e9a37;

    // 0x1412f4859: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v9006;

    // 0x1412f486b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9025;

    // 0x1412f487a: mov qword ptr [r12 + 0x1b0], rdi
    *(uint64_t*)0x7fff001feff0 = v9038;

    // 0x140457f7a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x140457f7f;

    // 0x140457f87: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x140457f8b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t494;
    *(uint8_t*)0x7fff001feff6 = t495;
    *(uint8_t*)0x7fff001feff5 = t496;
    *(uint8_t*)0x7fff001feff4 = t497;
    *(uint8_t*)0x7fff001feff3 = t498;
    *(uint8_t*)0x7fff001feff2 = t499;
    *(uint8_t*)0x7fff001feff1 = t500;
    *(uint64_t*)0x7fff001feff0 = v9249;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t501;
    *(uint8_t*)0x7fff001fefee = t502;
    *(uint8_t*)0x7fff001fefed = t503;
    *(uint8_t*)0x7fff001fefec = t504;
    *(uint8_t*)0x7fff001fefeb = t505;
    *(uint8_t*)0x7fff001fefea = t506;
    *(uint8_t*)0x7fff001fefe9 = t507;
    *(uint64_t*)0x7fff001fefe8 = v9257;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t508;
    *(uint8_t*)0x7fff001fefe6 = t509;
    *(uint8_t*)0x7fff001fefe5 = t510;
    *(uint8_t*)0x7fff001fefe4 = t511;
    *(uint8_t*)0x7fff001fefe3 = t512;
    *(uint8_t*)0x7fff001fefe2 = t513;
    *(uint8_t*)0x7fff001fefe1 = t514;
    *(uint64_t*)0x7fff001fefe0 = v9289;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v9287;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t522;
    *(uint8_t*)0x7fff001fefa6 = t523;
    *(uint8_t*)0x7fff001fefa5 = t524;
    *(uint8_t*)0x7fff001fefa4 = t525;
    *(uint8_t*)0x7fff001fefa3 = t526;
    *(uint8_t*)0x7fff001fefa2 = t527;
    *(uint8_t*)0x7fff001fefa1 = t528;
    *(uint64_t*)0x7fff001fefa0 = v9371;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t529;
    *(uint8_t*)0x7fff001fef9e = t530;
    *(uint8_t*)0x7fff001fef9d = t531;
    *(uint8_t*)0x7fff001fef9c = t532;
    *(uint8_t*)0x7fff001fef9b = t533;
    *(uint8_t*)0x7fff001fef9a = t534;
    *(uint8_t*)0x7fff001fef99 = t535;
    *(uint64_t*)0x7fff001fef98 = v9408;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v9421;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t543;
```
