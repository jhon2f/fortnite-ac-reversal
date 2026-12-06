# Devirtualized pseudocode — chain driver_1403b01d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b01d1` |
| seed | `0x427bc38cd5252cd5` |
| insns_emulated | `3708` |
| expected_insns | `1252` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xea233464a21565bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6083 |
| stmts after lifting | 2558 |
| constant-only writes before fold | 1344 |
| constant-only writes after fold  | 1344 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0xea233464a2155308
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xea233464a21565be
```

## CSE common sub-expressions

```
    t1 = (v5610 ^ v5606)
    t2 = (v5612 * v5606)
    t3 = (v5623 >> 0x3c)
    t4 = (v5632 >> 0x20)
    t5 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
    t6 = (v5641 ^ v5619)
    t7 = (v5657 ^ v5655)
    t8 = (v5659 * v5655)
    t9 = (v5670 >> 0x3c)
   t10 = (v5679 >> 0x20)
   t11 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t12 = (v5648 * v5606)
   t13 = (v5688 ^ v5666)
   t14 = (v5699 * v5655)
   t15 = (v5695 ^ v5706)
   t16 = (v5719 ^ v5717)
   t17 = (v5721 * v5717)
   t18 = (v5732 >> 0x3c)
   t19 = (v5741 >> 0x20)
   t20 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
   t21 = (v5757 ^ v5710)
   t22 = (v5750 ^ v5728)
   t23 = (v5766 * v5717)
   t24 = (v5773 ^ v5706)
   t25 = (v5784 ^ v5777)
   t26 = (v5786 | v5759)
   t27 = concat(extract<63:8>(v5829), ((v5834 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v5829), (((v5834 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v5847 ^ v5845)
   t30 = (v5849 * v5845)
   t31 = (v5860 >> 0x3c)
   t32 = (v5869 >> 0x20)
   t33 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
   t34 = (v5878 ^ v5856)
   t35 = (v5885 * v5845)
   t36 = (v5892 ^ v5706)
   t37 = concat(0x0, ((v5918 == 1) ? 0x1 : 0x0))
   t38 = (v5924 ^ v5922)
   t39 = (v5926 * v5922)
   t40 = (v5937 >> 0x3c)
   t41 = (v5946 >> 0x20)
   t42 = (v5948 >> (zext<64>(extract<7:0>(v5939)) & 0x3f))
   t43 = zext<?>(v5963)
   t44 = zext<?>(v5966)
   t45 = (v5955 ^ v5933)
   t46 = (v5974 * v5922)
   t47 = (v5981 ^ v5706)
   t48 = (v5985 - v5598)
   t49 = (v5992 - v5825)
   t50 = (v6008 + v6000)
   t51 = (v6022 ^ v6018)
   t52 = (v6024 * v6018)
   t53 = (v6035 >> 0x3c)
   t54 = (v6044 >> 0x20)
   t55 = (v6046 >> (zext<64>(extract<7:0>(v6037)) & 0x3f))
   t56 = (v6062 ^ v6060)
   t57 = (v6064 * v6060)
   t58 = (v6075 >> 0x3c)
   t59 = (v6084 >> 0x20)
   t60 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t61 = (v6053 ^ v6031)
   t62 = (v6100 * v6018)
   t63 = (v6093 ^ v6071)
   t64 = (v6111 * v6060)
   t65 = (v6107 ^ v6118)
   t66 = (v6129 ^ v6122)
   t67 = (v6140 ^ v6138)
   t68 = (v6142 * v6138)
   t69 = (v6153 >> 0x3c)
   t70 = (v6162 >> 0x20)
   t71 = (v6164 >> (zext<64>(extract<7:0>(v6155)) & 0x3f))
   t72 = (v6171 ^ v6149)
   t73 = (v6178 * v6138)
   t74 = (v6185 ^ v6118)
   t75 = (v6196 ^ v6189)
   t76 = (v6207 ^ v6205)
   t77 = (v6209 * v6205)
   t78 = (v6220 >> 0x3c)
   t79 = (v6229 >> 0x20)
   t80 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
   t81 = (v6198 | v6131)
   t82 = (v6238 ^ v6216)
   t83 = (v6252 * v6205)
   t84 = (v6259 ^ v6118)
   t85 = (v6270 ^ v6263)
   t86 = (v6010 * v5967)
   t87 = (v5825 + v6290)
   t88 = (v6307 + v5598)
   t89 = (v6317 - v6309)
   t90 = (v6272 | v6245)
   t91 = concat(0x0, ((v6349 == 1) ? 0x1 : 0x0))
   t92 = (v6020 ^ v6364)
   t93 = (v6366 * v6364)
   t94 = (v6377 >> 0x3c)
   t95 = (v6386 >> 0x20)
   t96 = (v6388 >> (zext<64>(extract<7:0>(v6379)) & 0x3f))
   t97 = (v6395 ^ v6373)
   t98 = (v6402 * v6364)
   t99 = (v6409 ^ v6118)
  t100 = (v6413 - v5598)
  t101 = (v6431 - v5825)
  t102 = (v6439 - v6290)
  t103 = (v6463 + v6455)
  t104 = (v6309 + v2792)
  t105 = (v6489 + v6481)
  t106 = (v6584 - v6575)
  t107 = (v6546 ^ v2995)
  t108 = (v6602 - v6609)
  t109 = (v6586 - v6631)
  t110 = (v6647 - v6609)
  t111 = (v6649 - v6627)
  t112 = (v6627 + v6609)
  t113 = (v6689 - v6707)
  t114 = (v6697 + v6707)
  t115 = (v6711 * v6745)
  t116 = (v6719 + v6752)
  t117 = (v6781 & v6582)
  t118 = (v6801 + v6801)
  t119 = (v6791 + v6582)
  t120 = (v6816 - v6808)
  t121 = (v6834 & v6836)
  t122 = (v6824 & v6836)
  t123 = (v6799 >> 0x24)
  t124 = (v6582 >> 0x23)
  t125 = zext<?>(v6866)
  t126 = zext<?>(v6882)
  t127 = (v6826 & v6836)
  t128 = zext<?>(v6906)
  t129 = zext<?>(v6915)
  t130 = (v6916 << 0x24)
  t131 = (v6924 | v6891)
  t132 = (v6938 - v6931)
  t133 = (v6948 | v6705)
  t134 = (v6975 | v6625)
  t135 = (v6940 * v6999)
  t136 = (v7006 + v6931)
  t137 = (v7051 - v7044)
  t138 = (v7061 + v7053)
  t139 = (v7063 * v7010)
  t140 = (v7073 + v7081)
  t141 = zext<?>(v7110)
  t142 = zext<?>(v7118)
  t143 = zext<?>(v7127)
  t144 = zext<?>(v7134)
  t145 = (v7152 >> 0x1d)
  t146 = zext<?>(v7161)
  t147 = (v7189 - v7171)
  t148 = (v7191 + v7199)
  t149 = (v7237 & v7235)
  t150 = zext<?>(v7268)
  t151 = zext<?>(v7276)
  t152 = (v7304 >> 0x1e)
  t153 = zext<?>(v7313)
  t154 = concat(0x0, (((~(v7331) & ~(v7335)) == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v7356)
  t157 = zext<?>(v7367)
  t158 = zext<?>(v7376)
  t159 = (v7377 << 0x1e)
  t160 = (v7277 | v7387)
  t161 = (v7108 >> 0x3b)
  t162 = zext<?>(v7419)
  t163 = zext<?>(v7427)
  t164 = zext<?>(v7435)
  t165 = (v7410 >> 0x3c)
  t166 = concat(0x6745bdbbca602c, (((~(v7461) & ~(v7465)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7469)
  t168 = concat(extract<63:8>(v7470), ((v7483 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, ((((~(v7331) & ~(v7335)) == 1) ? 0x1 : 0x0) & ((v7483 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, (((((~(v7331) & ~(v7335)) == 1) ? 0x1 : 0x0) & ((v7483 == 1) ? 0x1 : 0x0)) | (((~(v7461) & ~(v7465)) == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v7428), (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v7511)
  t173 = zext<?>(v7520)
  t174 = concat(extract<63:8>(v7436), ((v7534 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0) & ((v7534 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, (((((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0) & ((v7534 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0) & ((v7534 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7419)))
  t178 = concat(extract<63:8>(v7452), (extract<7:0>(v7452) + 0x6))
  t179 = concat(extract<63:8>(v7452), ((extract<7:0>(v7452) + 0x6) + (((((~(v7331) & ~(v7335)) == 1) ? 0x1 : 0x0) & ((v7483 == 1) ? 0x1 : 0x0)) | (((~(v7461) & ~(v7465)) == 1) ? 0x1 : 0x0))))
  t180 = concat(extract<63:8>(v7452), (((extract<7:0>(v7452) + 0x6) + (((((~(v7331) & ~(v7335)) == 1) ? 0x1 : 0x0) & ((v7483 == 1) ? 0x1 : 0x0)) | (((~(v7461) & ~(v7465)) == 1) ? 0x1 : 0x0))) - ((((((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0) & ((v7534 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7419))))
  t181 = zext<?>(v7585)
  t182 = (v7586 << 0x3c)
  t183 = (v7394 & v7595)
  t184 = (v7597 | v7588)
  t185 = (v7611 & v7604)
  t186 = (v7613 * v7239)
  t187 = extract<127:64>((zext<?>(v7613) * zext<?>(v7239)))
  t188 = (v7629 >> 0x2a)
  t189 = (v7631 * v7638)
  t190 = extract<127:64>((zext<?>(v7631) * zext<?>(v7638)))
  t191 = (v7649 >> 0x2a)
  t192 = (v7658 * v7651)
  t193 = extract<127:64>((zext<?>(v7658) * zext<?>(v7651)))
  t194 = (v7660 + v7645)
  t195 = ((v7661 + v7647) + zext<?>(v7667))
  t196 = (v7665 << 0x2a)
  t197 = (v7688 + v7625)
  t198 = ((v7681 + v7627) + zext<?>(v7697))
  t199 = zext<?>(v7728)
  t200 = zext<?>(v7731)
  t201 = zext<?>(v7741)
  t202 = zext<?>(v7744)
  t203 = (v7752 >> 0x1e)
  t204 = (v7763 >> 0x1e)
  t205 = zext<?>(v7772)
  t206 = zext<?>(v7775)
  t207 = concat(0x0, (((~(v7792) & ~(v7796)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7800)
  t209 = zext<?>(v7809)
  t210 = zext<?>(v7818)
  t211 = (v7810 << 0x1e)
  t212 = (v7745 | v7826)
  t213 = zext<?>(v7840)
  t214 = (v7695 >> 0x3c)
  t215 = zext<?>(v7855)
  t216 = (v7754 >> 0x3c)
  t217 = concat(extract<63:8>(v7856), (extract<7:0>(v7855) + extract<7:0>(v7863)))
  t218 = concat(extract<63:8>(v7841), (((~(v7880) & ~(v7884)) == 1) ? 0x1 : 0x0))
  t219 = concat(extract<63:8>(v7819), ((v7945 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, ((((~(v7792) & ~(v7796)) == 1) ? 0x1 : 0x0) & ((v7945 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, (((((~(v7792) & ~(v7796)) == 1) ? 0x1 : 0x0) & ((v7945 == 1) ? 0x1 : 0x0)) | (((~(v7880) & ~(v7884)) == 1) ? 0x1 : 0x0)))
  t222 = concat(0x0, ((((((~(v7792) & ~(v7796)) == 1) ? 0x1 : 0x0) & ((v7945 == 1) ? 0x1 : 0x0)) | (((~(v7880) & ~(v7884)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7855) + extract<7:0>(v7863))))
  t223 = (v7833 & v7595)
  t224 = zext<?>(v7979)
  t225 = (v7980 << 0x3c)
  t226 = (v7971 | v7982)
  t227 = (v8008 - v8000)
  t228 = (v8010 + v8020)
  t229 = (v8032 - v8042)
  t230 = (v8042 + v8018)
  t231 = (v8062 + v8054)
  t232 = (v8046 * v6957)
  t233 = (v8064 + v8076)
  t234 = (v8308 | v6977)
  t235 = (v8336 * v8322)
  t236 = (v8344 + v8326)
  t237 = (v8472 - v8465)
  t238 = (v8474 * v8482)
  t239 = (v8484 + v8465)
  t240 = (v8704 * v6745)
  t241 = (v8732 + v8712)
  t242 = (v8770 - v8763)
  t243 = (v8780 + v8772)
  t244 = (v8782 * v8482)
  t245 = (v8792 + v8800)
  t246 = (v8907 - v8900)
  t247 = (v8909 * v8482)
  t248 = (v8917 + v8900)
  t249 = (v8940 - v8942)
  t250 = (v8944 * v8482)
  t251 = (v8952 + v8942)
  t252 = (v8975 - v8977)
  t253 = (v7989 - v9003)
  t254 = (v9003 + v9019)
  t255 = (v9039 - v9019)
  t256 = (v9041 * v6957)
  t257 = (v9049 + v9031)
  t258 = (v9130 + v6413)
  t259 = (v9168 + v9160)
  t260 = (v9245 | v8690)
  t261 = (v9264 * v9247)
  t262 = (v9254 - v9272)
  t263 = (v9284 + v9276)
  t264 = (v9298 + v9272)
  t265 = (v9322 + v9314)
  t266 = (v9324 + v6516)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = extract<63:56>(v2805)
  t352 = extract<55:48>(v2805)
  t353 = extract<47:40>(v2805)
  t354 = extract<39:32>(v2805)
  t355 = extract<31:24>(v2805)
  t356 = extract<23:16>(v2805)
  t357 = extract<15:8>(v2805)
  t358 = extract<63:56>(v2818)
  t359 = extract<55:48>(v2818)
  t360 = extract<47:40>(v2818)
  t361 = extract<39:32>(v2818)
  t362 = extract<31:24>(v2818)
  t363 = extract<23:16>(v2818)
  t364 = extract<15:8>(v2818)
  t365 = extract<63:56>(v2831)
  t366 = extract<55:48>(v2831)
  t367 = extract<47:40>(v2831)
  t368 = extract<39:32>(v2831)
  t369 = extract<31:24>(v2831)
  t370 = extract<23:16>(v2831)
  t371 = extract<15:8>(v2831)
  t372 = extract<63:56>(v2908)
  t373 = extract<55:48>(v2908)
  t374 = extract<47:40>(v2908)
  t375 = extract<39:32>(v2908)
  t376 = extract<31:24>(v2908)
  t377 = extract<23:16>(v2908)
  t378 = extract<15:8>(v2908)
  t379 = extract<63:56>(v2943)
  t380 = extract<55:48>(v2943)
  t381 = extract<47:40>(v2943)
  t382 = extract<39:32>(v2943)
  t383 = extract<31:24>(v2943)
  t384 = extract<23:16>(v2943)
  t385 = extract<15:8>(v2943)
  t386 = extract<63:56>(v2969)
  t387 = extract<55:48>(v2969)
  t388 = extract<47:40>(v2969)
  t389 = extract<39:32>(v2969)
  t390 = extract<31:24>(v2969)
  t391 = extract<23:16>(v2969)
  t392 = extract<15:8>(v2969)
  t393 = extract<63:56>(v2982)
  t394 = extract<55:48>(v2982)
  t395 = extract<47:40>(v2982)
  t396 = extract<39:32>(v2982)
  t397 = extract<31:24>(v2982)
  t398 = extract<23:16>(v2982)
  t399 = extract<15:8>(v2982)
  t400 = extract<63:56>(v2995)
  t401 = extract<55:48>(v2995)
  t402 = extract<47:40>(v2995)
  t403 = extract<39:32>(v2995)
  t404 = extract<31:24>(v2995)
  t405 = extract<23:16>(v2995)
  t406 = extract<15:8>(v2995)
  t407 = extract<63:56>(v3008)
  t408 = extract<55:48>(v3008)
  t409 = extract<47:40>(v3008)
  t410 = extract<39:32>(v3008)
  t411 = extract<31:24>(v3008)
  t412 = extract<23:16>(v3008)
  t413 = extract<15:8>(v3008)
  t414 = (v5896 - v5903)
  t415 = (((v5834 == 1) ? 0x1 : 0x0) & 0x1)
  t416 = zext<?>(v5962)
  t417 = (extract<31:0>(v5920) & v5963)
  t418 = extract<63:56>(v5967)
  t419 = extract<55:48>(v5967)
  t420 = extract<47:40>(v5967)
  t421 = extract<39:32>(v5967)
  t422 = extract<31:24>(v5966)
  t423 = extract<23:16>(v5966)
  t424 = extract<15:8>(v5966)
  t425 = extract<63:56>(v6413)
  t426 = extract<55:48>(v6413)
  t427 = extract<47:40>(v6413)
  t428 = extract<39:32>(v6413)
  t429 = extract<31:24>(v6413)
  t430 = extract<23:16>(v6413)
  t431 = extract<15:8>(v6413)
  t432 = extract<63:56>(v6516)
  t433 = extract<55:48>(v6516)
  t434 = extract<47:40>(v6516)
  t435 = extract<39:32>(v6516)
  t436 = extract<31:24>(v6516)
  t437 = extract<23:16>(v6516)
  t438 = extract<15:8>(v6516)
  t439 = extract<63:56>(v6745)
  t440 = extract<55:48>(v6745)
  t441 = extract<47:40>(v6745)
  t442 = extract<39:32>(v6745)
  t443 = (extract<31:0>(v6859) & 0x250adc9)
  t444 = (v6845 - v6838)
  t445 = (extract<31:0>(v6852) + zext<?>(v6876))
  t446 = (v6845 - v6891)
  t447 = (v6882 - (v6866 + zext<?>(v6900)))
  t448 = (v6906 + 0x92856e4)
  t449 = extract<63:56>(v6957)
  t450 = extract<55:48>(v6957)
  t451 = extract<47:40>(v6957)
  t452 = extract<39:32>(v6957)
  t453 = extract<31:24>(v6957)
  t454 = extract<23:16>(v6957)
  t455 = extract<15:8>(v6957)
  t456 = extract<63:56>(v6977)
  t457 = extract<55:48>(v6977)
  t458 = extract<47:40>(v6977)
  t459 = extract<39:32>(v6977)
  t460 = extract<31:24>(v6977)
  t461 = extract<23:16>(v6977)
  t462 = extract<15:8>(v6977)
  t463 = extract<63:56>(v6999)
  t464 = extract<55:48>(v6999)
  t465 = extract<47:40>(v6999)
  t466 = extract<39:32>(v6999)
  t467 = extract<31:24>(v6999)
  t468 = extract<23:16>(v6999)
  t469 = extract<15:8>(v6999)
  t470 = extract<63:56>(v7023)
  t471 = extract<55:48>(v7023)
  t472 = extract<47:40>(v7023)
  t473 = extract<39:32>(v7023)
  t474 = extract<31:24>(v7023)
  t475 = extract<23:16>(v7023)
  t476 = extract<15:8>(v7023)
  t477 = extract<63:56>(v7085)
  t478 = extract<55:48>(v7085)
  t479 = extract<47:40>(v7085)
  t480 = extract<39:32>(v7085)
  t481 = extract<31:24>(v7085)
  t482 = extract<23:16>(v7085)
  t483 = extract<15:8>(v7085)
  t484 = (0xca602c88 & extract<31:0>(v7108))
  t485 = (v7110 + v7110)
  t486 = extract<31:0>((v7104 + v7108))
  t487 = (v7127 - v7118)
  t488 = (extract<31:0>(v7154) & 0x3a2dedde)
  t489 = extract<63:56>(v7201)
  t490 = extract<55:48>(v7201)
  t491 = extract<47:40>(v7201)
  t492 = extract<39:32>(v7201)
  t493 = extract<31:24>(v7201)
  t494 = extract<23:16>(v7201)
  t495 = extract<15:8>(v7201)
  t496 = extract<63:56>(v7239)
  t497 = extract<55:48>(v7239)
  t498 = extract<47:40>(v7239)
  t499 = extract<39:32>(v7239)
  t500 = extract<31:24>(v7239)
  t501 = extract<23:16>(v7239)
  t502 = extract<15:8>(v7239)
  t503 = (v7127 & 0x3fffffff)
  t504 = (v7134 & 0x3fffffff)
  t505 = (0x9d16f6ef + extract<31:0>(v7306))
  t506 = (0xa602c88 - v7268)
  t507 = (v7276 - v7268)
  t508 = (v7313 + extract<31:0>(v7337))
  t509 = (v7356 - v7161)
  t510 = (v7367 - extract<31:0>(v7354))
  t511 = (extract<31:0>(v7412) & 0xc)
  t512 = (v7356 & 0x3fffffff)
  t513 = (v7376 & 0x3fffffff)
  t514 = (0x1d16f6ef - v7427)
  t515 = (extract<31:0>(v7306) + extract<31:0>(v7337))
  t516 = (v7469 & 0x3fffffff)
  t517 = (v7435 - v7427)
  t518 = (v7161 + extract<31:0>(v7354))
  t519 = -(v7511)
  t520 = (v7520 & 0x3fffffff)
  t521 = (((extract<7:0>(v7452) + 0x6) + (((((~(v7331) & ~(v7335)) == 1) ? 0x1 : 0x0) & ((v7483 == 1) ? 0x1 : 0x0)) | (((~(v7461) & ~(v7465)) == 1) ? 0x1 : 0x0))) - ((((((~(v7348) & ~(v7352)) == 1) ? 0x1 : 0x0) & ((v7534 == 1) ? 0x1 : 0x0)) | (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7419)))
  t522 = zext<?>(v7584)
  t523 = extract<31:0>(v7695)
  t524 = (v7728 & 0x3fffffff)
  t525 = extract<31:0>((v7739 + v7695))
  t526 = (v7741 & 0x3fffffff)
  t527 = extract<31:0>(v7765)
  t528 = (v7772 & 0x3fffffff)
  t529 = (v7731 - v7744)
  t530 = (extract<31:0>(v7756) + extract<31:0>(v7798))
  t531 = (extract<31:0>(v7765) + v7800)
  t532 = (0x3fffffff & v7809)
  t533 = (extract<31:0>(v7703) << 0x4)
  t534 = (extract<31:0>(v7848) | v7840)
  t535 = (v7775 - v7818)
  t536 = extract<63:56>(v7888)
  t537 = extract<55:48>(v7888)
  t538 = extract<47:40>(v7888)
  t539 = extract<39:32>(v7888)
  t540 = extract<31:24>(v7888)
  t541 = extract<23:16>(v7888)
  t542 = extract<15:8>(v7888)
  t543 = extract<63:56>(v6769)
  t544 = extract<55:48>(v6769)
  t545 = extract<47:40>(v6769)
  t546 = extract<39:32>(v6769)
  t547 = extract<31:24>(v6769)
  t548 = extract<23:16>(v6769)
  t549 = extract<15:8>(v6769)
  t550 = extract<63:56>(v7912)
  t551 = extract<55:48>(v7912)
  t552 = extract<47:40>(v7912)
  t553 = extract<39:32>(v7912)
  t554 = extract<31:24>(v7912)
  t555 = extract<23:16>(v7912)
  t556 = extract<15:8>(v7912)
  t557 = extract<63:56>(v7925)
  t558 = extract<55:48>(v7925)
  t559 = extract<47:40>(v7925)
  t560 = extract<39:32>(v7925)
  t561 = extract<31:24>(v7925)
  t562 = extract<23:16>(v7925)
  t563 = extract<15:8>(v7925)
  t564 = (v7800 & 0x3fffffff)
  t565 = ((((((~(v7792) & ~(v7796)) == 1) ? 0x1 : 0x0) & ((v7945 == 1) ? 0x1 : 0x0)) | (((~(v7880) & ~(v7884)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7855) + extract<7:0>(v7863)))
  t566 = zext<?>(v7978)
  t567 = extract<63:56>(v8120)
  t568 = extract<55:48>(v8120)
  t569 = extract<47:40>(v8120)
  t570 = extract<39:32>(v8120)
  t571 = extract<31:24>(v8120)
  t572 = extract<23:16>(v8120)
  t573 = extract<15:8>(v8120)
  t574 = extract<63:56>(v8348)
  t575 = extract<55:48>(v8348)
  t576 = extract<47:40>(v8348)
  t577 = extract<39:32>(v8348)
  t578 = extract<31:24>(v8348)
  t579 = extract<23:16>(v8348)
  t580 = extract<15:8>(v8348)
  t581 = extract<63:56>(v8488)
  t582 = extract<55:48>(v8488)
  t583 = extract<47:40>(v8488)
  t584 = extract<39:32>(v8488)
  t585 = extract<31:24>(v8488)
  t586 = extract<23:16>(v8488)
  t587 = extract<15:8>(v8488)
  t588 = extract<63:56>(v8740)
  t589 = extract<55:48>(v8740)
  t590 = extract<47:40>(v8740)
  t591 = extract<39:32>(v8740)
  t592 = extract<31:24>(v8740)
  t593 = extract<23:16>(v8740)
  t594 = extract<15:8>(v8740)
  t595 = extract<63:56>(v8804)
  t596 = extract<55:48>(v8804)
  t597 = extract<47:40>(v8804)
  t598 = extract<39:32>(v8804)
  t599 = extract<31:24>(v8804)
  t600 = extract<23:16>(v8804)
  t601 = extract<15:8>(v8804)
  t602 = extract<63:56>(v8921)
  t603 = extract<55:48>(v8921)
  t604 = extract<47:40>(v8921)
  t605 = extract<39:32>(v8921)
  t606 = extract<31:24>(v8921)
  t607 = extract<23:16>(v8921)
  t608 = extract<15:8>(v8921)
  t609 = extract<63:56>(v8956)
  t610 = extract<55:48>(v8956)
  t611 = extract<47:40>(v8956)
  t612 = extract<39:32>(v8956)
  t613 = extract<31:24>(v8956)
  t614 = extract<23:16>(v8956)
  t615 = extract<15:8>(v8956)
  t616 = extract<63:56>(v9053)
  t617 = extract<55:48>(v9053)
  t618 = extract<47:40>(v9053)
  t619 = extract<39:32>(v9053)
  t620 = extract<31:24>(v9053)
  t621 = extract<23:16>(v9053)
  t622 = extract<15:8>(v9053)
  t623 = extract<7:0>(v9400)
  t624 = (0x2 * extract<7:0>(v9400))
  t625 = (0x3 * extract<7:0>(v9400))
  t626 = (0x4 * extract<7:0>(v9400))
  t627 = (0x5 * extract<7:0>(v9400))
  t628 = (0x6 * extract<7:0>(v9400))
  t629 = (0x7 * extract<7:0>(v9400))
  t630 = (0x8 * extract<7:0>(v9400))
  t631 = (0x9 * extract<7:0>(v9400))
  t632 = (0xa * extract<7:0>(v9400))
  t633 = (0xb * extract<7:0>(v9400))
  t634 = (0xc * extract<7:0>(v9400))
  t635 = (0xd * extract<7:0>(v9400))
  t636 = (0xe * extract<7:0>(v9400))
  t637 = (0xf * extract<7:0>(v9400))
  t638 = (0x10 * extract<7:0>(v9400))
  t639 = (0x11 * extract<7:0>(v9400))
  t640 = (0x12 * extract<7:0>(v9400))
  t641 = (0x13 * extract<7:0>(v9400))
  t642 = (0x14 * extract<7:0>(v9400))
  t643 = (0x15 * extract<7:0>(v9400))
  t644 = (0x16 * extract<7:0>(v9400))
  t645 = (0x17 * extract<7:0>(v9400))
  t646 = (0x18 * extract<7:0>(v9400))
  t647 = (0x19 * extract<7:0>(v9400))
  t648 = (0x1a * extract<7:0>(v9400))
  t649 = (0x1b * extract<7:0>(v9400))
  t650 = (0x1c * extract<7:0>(v9400))
  t651 = (0x1d * extract<7:0>(v9400))
  t652 = (0x1e * extract<7:0>(v9400))
  t653 = (0x1f * extract<7:0>(v9400))
  t654 = (0x20 * extract<7:0>(v9400))
  t655 = (0x21 * extract<7:0>(v9400))
  t656 = (0x22 * extract<7:0>(v9400))
  t657 = (0x23 * extract<7:0>(v9400))
  t658 = (0x24 * extract<7:0>(v9400))
  t659 = (0x25 * extract<7:0>(v9400))
  t660 = (0x26 * extract<7:0>(v9400))
  t661 = (0x27 * extract<7:0>(v9400))
  t662 = (0x28 * extract<7:0>(v9400))
  t663 = (0x29 * extract<7:0>(v9400))
  t664 = (0x2a * extract<7:0>(v9400))
  t665 = (0x2b * extract<7:0>(v9400))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b6c6b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410fd453: mov rbp, rsp
    rbp = v2770;

    // 0x1410fd45d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410fd468: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410fd471: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1410fd47a: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1410fd486: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1410fd48e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1410fd4be: mov r13, r15
    r13 = v2876;

    // 0x1410fd4c4: mov rdx, r13
    rdx = v2880;

    // 0x1410fd4d7: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1410fd4e6: imul rsi, r10
    rsi = v2900;

    // 0x1410fd4f0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1410fd4f8: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1410fd507: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1410fd513: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1410fd51f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1410fd52e: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x1410fd53a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1410fd564: mov rdx, r13
    rdx = v2880;

    // 0x1410fd577: imul rsi, r10
    rsi = v3055;

    // 0x1410fd59c: mov rdx, r13
    rdx = v2880;

    // 0x1410fd5af: imul rsi, r10
    rsi = v3117;

    // 0x1410fd5d4: mov rdx, r13
    rdx = v2880;

    // 0x1410fd5e7: imul rsi, r10
    rsi = v3179;

    // 0x1410fd60c: mov rdx, r13
    rdx = v2880;

    // 0x1410fd61f: imul rsi, r10
    rsi = v3241;

    // 0x1410fd662: mov rcx, r13
    rcx = v2880;

    // 0x1410fd67f: imul rcx, r10
    rcx = v3352;

    // 0x1410fd694: mov r8, rsi
    r8 = v3366;

    // 0x1410fd6ae: mov rdx, r15
    rdx = v3407;

    // 0x1410fd6c5: imul rsi, r10
    rsi = v3438;

    // 0x1410fd6ea: mov rdx, r15
    rdx = v3407;

    // 0x1410fd6fd: imul rsi, r10
    rsi = v3500;

    // 0x1410fd704: mov r8, rdi
    r8 = v2941;

    // 0x1410fd71b: mov r11, qword ptr [rdx + rcx]
    r11 = v3385;

    // 0x1410fd739: mov r14, rbx
    r14 = v3564;

    // 0x1410fd753: mov rsi, rdx
    rsi = v3585;

    // 0x1410fd773: mov rcx, r11
    rcx = v3543;

    // 0x1410fd7a9: mov r11, rcx
    r11 = v3695;

    // 0x1410fd7c8: mov r14, r11
    r14 = v3706;

    // 0x1410fd7e6: mov r15, rbx
    r15 = v3782;

    // 0x1410fd7f7: mov r14, rcx
    r14 = v3803;

    // 0x1410fd85a: mov rbx, rax
    rbx = v3947;

    // 0x1410fd864: mov rcx, rbx
    rcx = v3965;

    // 0x1410fd86b: mov r15, rbx
    r15 = v3965;

    // 0x1410fd882: mov r14, rax
    r14 = v3947;

    // 0x1410fd88c: mov rcx, r14
    rcx = v4012;

    // 0x1410fd89a: mov r12, r14
    r12 = v4012;

    // 0x1410fd8d5: mov r14, rax
    r14 = v3947;

    // 0x1410fd8e3: mov rcx, r14
    rcx = v4125;

    // 0x1410fd8ea: mov r12, r14
    r12 = v4125;

    // 0x1410fd930: mov rcx, rax
    rcx = v4226;

    // 0x1410fd937: mov r12, rax
    r12 = v4226;

    // 0x1410fd979: mov r12, qword ptr [rbp - 8]
    r12 = v3407;

    // 0x1410fd980: sub r8, rcx
    r8 = v4322;

    // 0x1410fd983: mov r14, qword ptr [rbp - 0x90]
    r14 = v2941;

    // 0x1410fd98d: add rdi, rcx
    rdi = v4340;

    // 0x1410fd990: imul r8, r10
    r8 = v4330;

    // 0x1410fd9a1: mov rax, qword ptr [rcx + rdi]
    rax = v3385;

    // 0x1410fd9cd: mov rax, r11
    rax = v4307;

    // 0x1410fd9e4: sub r8, rsi
    r8 = v4436;

    // 0x1410fd9f4: imul r11, r10
    r11 = v4454;

    // 0x1410fda10: sub rdi, rsi
    rdi = v4493;

    // 0x1410fda16: mov r12, r14
    r12 = v4338;

    // 0x1410fda19: add rcx, rsi
    rcx = v4509;

    // 0x1410fda1f: imul rdi, rbx
    rdi = v4501;

    // 0x1410fda26: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2844;

    // 0x1410fda42: sub rax, rdx
    rax = v4571;

    // 0x1410fda52: imul rsi, r10
    rsi = v4588;

    // 0x1410fda56: add rsi, rdx
    rsi = v4596;

    // 0x1410fda76: imul rdx, rbx
    rdx = v4627;

    // 0x1410fda8e: mov r14, r8
    r14 = v4656;

    // 0x1410fda9f: mov rax, qword ptr [rax + rcx]
    rax = v3385;

    // 0x1410fdae8: mov r9, qword ptr [rbp - 0x78]
    r9 = v2956;

    // 0x1410fdaec: mov rcx, r9
    rcx = v4776;

    // 0x1410fdafd: mov rax, rcx
    rax = v4780;

    // 0x1410fdb03: mov rdi, rax
    rdi = v4791;

    // 0x1410fdb1d: imul r11, r10
    r11 = v4768;

    // 0x1410fdb3b: add rax, rdi
    rax = v4796;

    // 0x1410fdb4d: add r9, r9
    r9 = v4871;

    // 0x1410fdb5a: lea rcx, [rax + rdi]
    rcx = v4886;

    // 0x1410fdb5e: mov r14, rcx
    r14 = v4888;

    // 0x1410fdb61: sub rcx, r9
    rcx = v4888;

    // 0x1410fdb64: mov r9, rax
    r9 = v4853;

    // 0x1410fdba2: mov rax, rdx
    rax = v5000;

    // 0x1410fdbcf: imul rcx, rbx
    rcx = v5046;

    // 0x1410fdbe7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3947;

    // 0x1410fdbf2: mov rcx, rdx
    rcx = v5098;

    // 0x1410fdbf9: mov rdi, rdx
    rdi = v5098;

    // 0x1410fdc06: mov r9, rdi
    r9 = v5127;

    // 0x1410fdc13: mov rsi, qword ptr [rbp - 8]
    rsi = v4673;

    // 0x1410fdc17: mov r8, rsi
    r8 = v5138;

    // 0x1410fdc21: mov rcx, r8
    rcx = v5149;

    // 0x1410fdc28: mov rdx, r8
    rdx = v5149;

    // 0x1410fdc51: mov r8, rsi
    r8 = v5138;

    // 0x1410fdc5b: mov rcx, r8
    rcx = v5222;

    // 0x1410fdc62: mov rax, r8
    rax = v5222;

    // 0x1410fdc80: mov r8, rsi
    r8 = v5138;

    // 0x1410fdc8a: mov rcx, r8
    rcx = v5280;

    // 0x1410fdc91: mov r11, r8
    r11 = v5280;

    // 0x1410fdcd1: mov r13, qword ptr [rbp - 0x20]
    r13 = v2846;

    // 0x1410fdce9: sub rdx, rdi
    rdx = v5381;

    // 0x1410fdcec: imul rdx, r9
    rdx = v5383;

    // 0x1410fdd01: mov r9, rsi
    r9 = v5138;

    // 0x1410fdd04: mov r14, rsi
    r14 = v5138;

    // 0x1410fdd0e: mov rcx, r14
    rcx = v5417;

    // 0x1410fdd15: mov r15, r14
    r15 = v5417;

    // 0x1410fdd49: mov r11, r9
    r11 = v5406;

    // 0x1410fdd53: mov rcx, r11
    rcx = v5501;

    // 0x1410fdd5a: mov r14, r11
    r14 = v5501;

    // 0x1410fdd78: add rdx, rdi
    rdx = v5391;

    // 0x1410fdd8f: add r12, rdx
    r12 = v5568;

    // 0x1410fdd9c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2995;

    // 0x1410fdda0: mov rdi, r9
    rdi = v5608;

    // 0x1410fdda3: xor rdi, r8
    rdi = t1;

    // 0x1410fdda6: imul rdi, r8
    rdi = t2;

    // 0x1410fddaa: mov rcx, rdi
    rcx = v5619;

    // 0x1410fddad: shr rcx, 0x3c
    rcx = t3;

    // 0x1410fddb1: mov rdx, rdi
    rdx = v5619;

    // 0x1410fddb4: shr rdx, 0x20
    rdx = t4;

    // 0x1410fddb8: shr rdx, cl
    rdx = t5;

    // 0x1410fddbb: xor rdx, rdi
    rdx = t6;

    // 0x1410fddc8: mov r11, r9
    r11 = v5608;

    // 0x1410fddcb: xor r11, r10
    r11 = t7;

    // 0x1410fddce: imul r11, r10
    r11 = t8;

    // 0x1410fddd2: mov rcx, r11
    rcx = v5666;

    // 0x1410fddd5: shr rcx, 0x3c
    rcx = t9;

    // 0x1410fddd9: mov rdi, r11
    rdi = v5666;

    // 0x1410fdddc: shr rdi, 0x20
    rdi = t10;

    // 0x1410fdde0: shr rdi, cl
    rdi = t11;

    // 0x1410fdde3: imul rdx, r8
    rdx = t12;

    // 0x1410fdde7: xor rdi, r11
    rdi = t13;

    // 0x1410fddea: imul rdi, r10
    rdi = t14;

    // 0x1410fddee: xor rdx, rdi
    rdx = t15;

    // 0x1410fddfb: mov r10, r9
    r10 = v5608;

    // 0x1410fddfe: xor r10, r8
    r10 = t16;

    // 0x1410fde01: imul r10, r8
    r10 = t17;

    // 0x1410fde05: mov rcx, r10
    rcx = v5728;

    // 0x1410fde08: shr rcx, 0x3c
    rcx = t18;

    // 0x1410fde0c: mov r11, r10
    r11 = v5728;

    // 0x1410fde0f: shr r11, 0x20
    r11 = t19;

    // 0x1410fde13: shr r11, cl
    r11 = t20;

    // 0x1410fde20: xor rcx, rdx
    rcx = t21;

    // 0x1410fde23: xor r11, r10
    r11 = t22;

    // 0x1410fde26: imul r11, r8
    r11 = t23;

    // 0x1410fde2a: xor r11, rdi
    r11 = t24;

    // 0x1410fde37: xor r8, r11
    r8 = t25;

    // 0x1410fde55: imul rdx, rax
    rdx = v5804;

    // 0x1410fde59: or r8, rcx
    r8 = t26;

    // 0x1410fde5c: sete r8b
    r8 = t27;

    // 0x1410fde60: and r8b, bl
    r8 = t28;

    // 0x1410fde6d: mov r11, r9
    r11 = v5608;

    // 0x1410fde70: xor r11, r10
    r11 = t29;

    // 0x1410fde73: imul r11, r10
    r11 = t30;

    // 0x1410fde77: mov rcx, r11
    rcx = v5856;

    // 0x1410fde7a: shr rcx, 0x3c
    rcx = t31;

    // 0x1410fde7e: mov rbx, r11
    rbx = v5856;

    // 0x1410fde81: shr rbx, 0x20
    rbx = t32;

    // 0x1410fde85: shr rbx, cl
    rbx = t33;

    // 0x1410fde88: xor rbx, r11
    rbx = t34;

    // 0x1410fde8b: imul rbx, r10
    rbx = t35;

    // 0x1410fde8f: xor rbx, rdi
    rbx = t36;

    // 0x1410fdea2: sete r13b
    r13 = t37;

    // 0x1410fdeb0: mov r11, r9
    r11 = v5608;

    // 0x1410fdeb3: xor r11, r10
    r11 = t38;

    // 0x1410fdeb6: imul r11, r10
    r11 = t39;

    // 0x1410fdeba: mov rcx, r11
    rcx = v5933;

    // 0x1410fdebd: shr rcx, 0x3c
    rcx = t40;

    // 0x1410fdec1: mov rbx, r11
    rbx = v5933;

    // 0x1410fdec4: shr rbx, 0x20
    rbx = t41;

    // 0x1410fdec8: shr rbx, cl
    rbx = t42;

    // 0x1410fdecb: movzx ecx, r8b
    rcx = t43;

    // 0x1410fdecf: and r13d, ecx
    r13 = t44;

    // 0x1410fded2: xor rbx, r11
    rbx = t45;

    // 0x1410fded5: imul rbx, r10
    rbx = t46;

    // 0x1410fded9: xor rbx, rdi
    rbx = t47;

    // 0x1410fdedc: sub rbx, r12
    rbx = t48;

    // 0x1410fdedf: sub rbx, rdx
    rbx = t49;

    // 0x1410fdeec: add rdi, rbx
    rdi = t50;

    // 0x1410fdef9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2818;

    // 0x1410fdefd: mov rbx, r9
    rbx = v6020;

    // 0x1410fdf00: xor rbx, r10
    rbx = t51;

    // 0x1410fdf03: imul rbx, r10
    rbx = t52;

    // 0x1410fdf07: mov rcx, rbx
    rcx = v6031;

    // 0x1410fdf0a: shr rcx, 0x3c
    rcx = t53;

    // 0x1410fdf0e: mov r11, rbx
    r11 = v6031;

    // 0x1410fdf11: shr r11, 0x20
    r11 = t54;

    // 0x1410fdf15: shr r11, cl
    r11 = t55;

    // 0x1410fdf22: mov r15, r9
    r15 = v6020;

    // 0x1410fdf25: xor r15, r14
    r15 = t56;

    // 0x1410fdf28: imul r15, r14
    r15 = t57;

    // 0x1410fdf2c: mov rcx, r15
    rcx = v6071;

    // 0x1410fdf2f: shr rcx, 0x3c
    rcx = t58;

    // 0x1410fdf33: mov r8, r15
    r8 = v6071;

    // 0x1410fdf36: shr r8, 0x20
    r8 = t59;

    // 0x1410fdf3a: shr r8, cl
    r8 = t60;

    // 0x1410fdf3d: xor r11, rbx
    r11 = t61;

    // 0x1410fdf40: imul r11, r10
    r11 = t62;

    // 0x1410fdf44: xor r8, r15
    r8 = t63;

    // 0x1410fdf47: imul r8, r14
    r8 = t64;

    // 0x1410fdf4b: xor r11, r8
    r11 = t65;

    // 0x1410fdf58: xor r10, r11
    r10 = t66;

    // 0x1410fdf65: mov rbx, r9
    rbx = v6020;

    // 0x1410fdf68: xor rbx, r11
    rbx = t67;

    // 0x1410fdf6b: imul rbx, r11
    rbx = t68;

    // 0x1410fdf6f: mov rcx, rbx
    rcx = v6149;

    // 0x1410fdf72: shr rcx, 0x3c
    rcx = t69;

    // 0x1410fdf76: mov r14, rbx
    r14 = v6149;

    // 0x1410fdf79: shr r14, 0x20
    r14 = t70;

    // 0x1410fdf7d: shr r14, cl
    r14 = t71;

    // 0x1410fdf80: xor r14, rbx
    r14 = t72;

    // 0x1410fdf83: imul r14, r11
    r14 = t73;

    // 0x1410fdf87: xor r14, r8
    r14 = t74;

    // 0x1410fdf94: xor rbx, r14
    rbx = t75;

    // 0x1410fdfa1: mov r14, r9
    r14 = v6020;

    // 0x1410fdfa4: xor r14, r11
    r14 = t76;

    // 0x1410fdfa7: imul r14, r11
    r14 = t77;

    // 0x1410fdfab: mov rcx, r14
    rcx = v6216;

    // 0x1410fdfae: shr rcx, 0x3c
    rcx = t78;

    // 0x1410fdfb2: mov r15, r14
    r15 = v6216;

    // 0x1410fdfb5: shr r15, 0x20
    r15 = t79;

    // 0x1410fdfb9: shr r15, cl
    r15 = t80;

    // 0x1410fdfbc: or rbx, r10
    rbx = t81;

    // 0x1410fdfbf: xor r15, r14
    r15 = t82;

    // 0x1410fdfc2: imul r15, r11
    r15 = t83;

    // 0x1410fdfc6: xor r15, r8
    r15 = t84;

    // 0x1410fdfd3: xor rcx, r15
    rcx = t85;

    // 0x1410fdfdd: imul rdi, r13
    rdi = t86;

    // 0x1410fdfe1: mov rax, qword ptr [rbp - 0x10]
    rax = v4656;

    // 0x1410fdfe8: mov r15, qword ptr [rbp - 0x20]
    r15 = v2846;

    // 0x1410fdfef: lea r10, [rdx + rdi]
    r10 = t87;

    // 0x1410fdff3: add r10, r12
    r10 = t88;

    // 0x1410fe000: sub r11, r10
    r11 = t89;

    // 0x1410fe00f: or rcx, rbx
    rcx = t90;

    // 0x1410fe017: sete cl
    rcx = t91;

    // 0x1410fe01c: mov r14, rcx
    r14 = v6355;

    // 0x1410fe029: xor r9, rsi
    r9 = t92;

    // 0x1410fe02c: imul r9, rsi
    r9 = t93;

    // 0x1410fe030: mov rcx, r9
    rcx = v6373;

    // 0x1410fe033: shr rcx, 0x3c
    rcx = t94;

    // 0x1410fe037: mov rbx, r9
    rbx = v6373;

    // 0x1410fe03a: shr rbx, 0x20
    rbx = t95;

    // 0x1410fe03e: shr rbx, cl
    rbx = t96;

    // 0x1410fe041: xor rbx, r9
    rbx = t97;

    // 0x1410fe044: imul rbx, rsi
    rbx = t98;

    // 0x1410fe048: xor rbx, r8
    rbx = t99;

    // 0x1410fe052: sub rbx, r12
    rbx = t100;

    // 0x1410fe055: sub rbx, rdx
    rbx = t101;

    // 0x1410fe058: sub rbx, rdi
    rbx = t102;

    // 0x1410fe05b: sub rbx, r11
    rbx = v6447;

    // 0x1410fe068: add rax, rbx
    rax = t103;

    // 0x1410fe06b: add r10, qword ptr [rbp - 0xa8]
    r10 = t104;

    // 0x1410fe072: add r10, r11
    r10 = v6473;

    // 0x1410fe07f: add rcx, r10
    rcx = t105;

    // 0x1410fe086: mov rdi, r14
    rdi = v6362;

    // 0x1410fe090: add rcx, rax
    rcx = v6491;

    // 0x1410fe0b4: mov r10, r15
    r10 = v6298;

    // 0x1410fe0bd: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4370;

    // 0x1410fe0c7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x1410fe0cb: mov rax, rsi
    rax = v6582;

    // 0x1410fe0ce: sub rax, rdx
    rax = t106;

    // 0x1410fe0d1: mov r11, qword ptr [rbp - 0x28]
    r11 = v4307;

    // 0x1410fe0d5: mov rcx, r11
    rcx = v6594;

    // 0x1410fe0dc: xor r12, qword ptr [rbp - 0x30]
    r12 = t107;

    // 0x1410fe0e0: add rdx, rcx
    rdx = v6575;

    // 0x1410fe0e3: sub r12, rdx
    r12 = t108;

    // 0x1410fe0e6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5363;

    // 0x1410fe0ea: imul r12, rbx
    r12 = v6617;

    // 0x1410fe0ee: add rcx, r12
    rcx = v6627;

    // 0x1410fe0f1: sub rax, rcx
    rax = t109;

    // 0x1410fe0f4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2982;

    // 0x1410fe0fb: sub rcx, rdx
    rcx = t110;

    // 0x1410fe0fe: sub rcx, r12
    rcx = t111;

    // 0x1410fe101: add r12, rdx
    r12 = t112;

    // 0x1410fe104: mov rdx, rax
    rdx = v6639;

    // 0x1410fe107: mov r8, qword ptr [rbp - 0x48]
    r8 = v5532;

    // 0x1410fe10f: sub rcx, rdx
    rcx = v6657;

    // 0x1410fe112: sub rax, rdx
    rax = v6639;

    // 0x1410fe115: add r12, rdx
    r12 = v6665;

    // 0x1410fe118: mov r14, qword ptr [rbp - 0x50]
    r14 = v5812;

    // 0x1410fe11c: imul rcx, r14
    rcx = v6681;

    // 0x1410fe120: sub rax, rcx
    rax = t113;

    // 0x1410fe123: add r12, rcx
    r12 = t114;

    // 0x1410fe126: or rdi, qword ptr [rbp - 0x60]
    rdi = v6327;

    // 0x1410fe131: or rdi, r13
    rdi = v5967;

    // 0x1410fe134: imul rax, rdi
    rax = t115;

    // 0x1410fe138: mov r9, rdi
    r9 = v6745;

    // 0x1410fe142: add r12, rax
    r12 = t116;

    // 0x1410fe15f: mov rax, rsi
    rax = v6582;

    // 0x1410fe162: and rcx, rsi
    rcx = t117;

    // 0x1410fe165: add rcx, rcx
    rcx = t118;

    // 0x1410fe168: add rdi, rsi
    rdi = t119;

    // 0x1410fe16b: mov rdx, rdi
    rdx = v6816;

    // 0x1410fe16e: sub rdi, rcx
    rdi = t120;

    // 0x1410fe171: mov rcx, rsi
    rcx = v6582;

    // 0x1410fe17e: and rcx, r15
    rcx = t121;

    // 0x1410fe181: and rdx, r15
    rdx = t122;

    // 0x1410fe184: shr rax, 0x24
    rax = t123;

    // 0x1410fe188: shr rsi, 0x23
    rsi = t124;

    // 0x1410fe18c: and esi, 0x250adc9
    rsi = t125;

    // 0x1410fe195: adc eax, 0
    rax = t126;

    // 0x1410fe198: and rdi, r15
    rdi = t127;

    // 0x1410fe19e: sbb eax, esi
    rax = t128;

    // 0x1410fe1a0: add eax, 0x92856e4
    rax = t129;

    // 0x1410fe1a5: shl rax, 0x24
    rax = t130;

    // 0x1410fe1a9: or rax, rdi
    rax = t131;

    // 0x1410fe1ac: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2818;

    // 0x1410fe1b0: sub rcx, rax
    rcx = t132;

    // 0x1410fe1b3: mov rdx, r9
    rdx = v6756;

    // 0x1410fe1b6: or rdx, r14
    rdx = t133;

    // 0x1410fe1b9: or rdx, r8
    rdx = v6950;

    // 0x1410fe1c0: mov rdi, rdx
    rdi = v6957;

    // 0x1410fe1c3: or rdi, rbx
    rdi = t134;

    // 0x1410fe1cd: mov rsi, r11
    rsi = v6594;

    // 0x1410fe1d0: mov rdx, r11
    rdx = v6594;

    // 0x1410fe1d3: or rdx, rdi
    rdx = v6977;

    // 0x1410fe1d6: imul rcx, rdx
    rcx = t135;

    // 0x1410fe1da: mov rdi, rdx
    rdi = v6999;

    // 0x1410fe1e4: add rcx, rax
    rcx = t136;

    // 0x1410fe1f8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2831;

    // 0x1410fe1ff: sub rcx, rax
    rcx = t137;

    // 0x1410fe20c: add rdx, rcx
    rdx = t138;

    // 0x1410fe21c: imul rdx, rdi
    rdx = t139;

    // 0x1410fe220: add rcx, rdx
    rcx = t140;

    // 0x1410fe22a: mov rdx, qword ptr [rbp - 8]
    rdx = v4673;

    // 0x1410fe230: mov r15, qword ptr [rbp - 0x140]
    r15 = v2908;

    // 0x1410fe237: and eax, r15d
    rax = t141;

    // 0x1410fe23a: add eax, eax
    rax = t142;

    // 0x1410fe23c: lea r8d, [rdx + r15]
    r8 = t143;

    // 0x1410fe240: mov rdi, rdx
    rdi = v7104;

    // 0x1410fe243: mov edx, r8d
    rdx = t143;

    // 0x1410fe246: sub r8d, eax
    r8 = t144;

    // 0x1410fe249: mov rax, rdi
    rax = v7130;

    // 0x1410fe250: mov r9, r15
    r9 = v7108;

    // 0x1410fe253: shr r9, 0x1d
    r9 = t145;

    // 0x1410fe257: and r9d, eax
    r9 = t146;

    // 0x1410fe26e: mov rax, r15
    rax = v7108;

    // 0x1410fe271: sub rax, rcx
    rax = t147;

    // 0x1410fe27e: add rax, rcx
    rax = t148;

    // 0x1410fe29d: mov rax, qword ptr [rbp - 0x38]
    rax = v2969;

    // 0x1410fe2a1: and rax, rcx
    rax = t149;

    // 0x1410fe2b4: and edx, ebx
    rdx = t150;

    // 0x1410fe2b6: and r8d, ebx
    r8 = t151;

    // 0x1410fe2b9: mov rax, rdi
    rax = v7130;

    // 0x1410fe2bc: mov rcx, rdi
    rcx = v7130;

    // 0x1410fe2c9: mov r13, r15
    r13 = v7108;

    // 0x1410fe2cc: shr r13, 0x1e
    r13 = t152;

    // 0x1410fe2d0: add eax, r13d
    rax = t153;

    // 0x1410fe2d8: seta r10b
    r10 = t154;

    // 0x1410fe2e2: seta r11b
    r11 = t155;

    // 0x1410fe2e6: add eax, r10d
    rax = t156;

    // 0x1410fe2e9: mov esi, eax
    rsi = t156;

    // 0x1410fe2eb: sub eax, r9d
    rax = t157;

    // 0x1410fe2ee: sub eax, r11d
    rax = t158;

    // 0x1410fe2f1: mov edi, eax
    rdi = t158;

    // 0x1410fe2f3: shl rax, 0x1e
    rax = t159;

    // 0x1410fe2f7: or r8, rax
    r8 = t160;

    // 0x1410fe2fa: mov rdx, rcx
    rdx = v7286;

    // 0x1410fe301: mov rax, r15
    rax = v7108;

    // 0x1410fe304: shr r15, 0x3b
    r15 = t161;

    // 0x1410fe308: and r15d, edx
    r15 = t162;

    // 0x1410fe30b: and esi, ebx
    rsi = t163;

    // 0x1410fe30d: and edi, ebx
    rdi = t164;

    // 0x1410fe30f: mov rdx, rcx
    rdx = v7286;

    // 0x1410fe316: shr rax, 0x3c
    rax = t165;

    // 0x1410fe31d: seta cl
    rcx = t166;

    // 0x1410fe320: add r13d, r10d
    r13 = t167;

    // 0x1410fe32a: sete r13b
    r13 = t168;

    // 0x1410fe32e: and r10b, r13b
    r10 = t169;

    // 0x1410fe331: or r10b, cl
    r10 = t170;

    // 0x1410fe336: seta sil
    rsi = t171;

    // 0x1410fe33a: add r9d, r11d
    r9 = t172;

    // 0x1410fe33d: neg r9d
    r9 = t173;

    // 0x1410fe347: sete dil
    rdi = t174;

    // 0x1410fe34b: and r11b, dil
    r11 = t175;

    // 0x1410fe34e: or r11b, sil
    r11 = t176;

    // 0x1410fe351: add r11b, r15b
    r11 = t177;

    // 0x1410fe354: add al, dl
    rax = t178;

    // 0x1410fe356: add al, r10b
    rax = t179;

    // 0x1410fe359: sub al, r11b
    rax = t180;

    // 0x1410fe35c: movzx eax, al
    rax = t181;

    // 0x1410fe35f: shl rax, 0x3c
    rax = t182;

    // 0x1410fe36d: and r8, r15
    r8 = t183;

    // 0x1410fe370: or r8, rax
    r8 = t184;

    // 0x1410fe37d: and rax, r8
    rax = t185;

    // 0x1410fe380: mul qword ptr [rbp - 0xb0]
    rax = t186;
    rdx = t187;

    // 0x1410fe387: mov r13, rax
    r13 = v7620;

    // 0x1410fe38a: mov r11, rdx
    r11 = v7621;

    // 0x1410fe38d: mov rax, r8
    rax = v7604;

    // 0x1410fe390: shr rax, 0x2a
    rax = t188;

    // 0x1410fe394: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2969;

    // 0x1410fe398: mul rcx
    rax = t189;
    rdx = t190;

    // 0x1410fe39b: mov r9, rax
    r9 = v7640;

    // 0x1410fe39e: mov r10, rdx
    r10 = v7641;

    // 0x1410fe3a1: mov rdx, rcx
    rdx = v7638;

    // 0x1410fe3a4: shr rdx, 0x2a
    rdx = t191;

    // 0x1410fe3a8: mov rax, r8
    rax = v7604;

    // 0x1410fe3ab: mul rdx
    rax = t192;
    rdx = t193;

    // 0x1410fe3ae: add rax, r9
    rax = t194;

    // 0x1410fe3b1: adc rdx, r10
    rdx = t195;

    // 0x1410fe3b9: shl rax, 0x2a
    rax = t196;

    // 0x1410fe3bd: add rax, r13
    rax = t197;

    // 0x1410fe3c0: adc rdx, r11
    rdx = t198;

    // 0x1410fe3c3: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4710;

    // 0x1410fe3ca: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4818;

    // 0x1410fe3d1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5068;

    // 0x1410fe3dd: mov edi, eax
    rdi = t199;

    // 0x1410fe3df: and edi, ebx
    rdi = t200;

    // 0x1410fe3e1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2831;

    // 0x1410fe3e8: lea r9d, [rcx + rax]
    r9 = t201;

    // 0x1410fe3ec: and r9d, ebx
    r9 = t202;

    // 0x1410fe3ef: mov r10, rcx
    r10 = v7739;

    // 0x1410fe3f2: mov r11, rcx
    r11 = v7739;

    // 0x1410fe3f5: shr r10, 0x1e
    r10 = t203;

    // 0x1410fe3f9: mov r8, rax
    r8 = v7695;

    // 0x1410fe3fc: shr r8, 0x1e
    r8 = t204;

    // 0x1410fe400: mov esi, r8d
    rsi = t205;

    // 0x1410fe403: and esi, ebx
    rsi = t206;

    // 0x1410fe40a: seta cl
    rcx = t207;

    // 0x1410fe40d: add r10d, ecx
    r10 = t208;

    // 0x1410fe410: add r8d, r10d
    r8 = t209;

    // 0x1410fe413: and ebx, r8d
    rbx = t210;

    // 0x1410fe416: shl r8, 0x1e
    r8 = t211;

    // 0x1410fe41a: or r9, r8
    r9 = t212;

    // 0x1410fe41d: shl edx, 4
    rdx = t213;

    // 0x1410fe420: shr rax, 0x3c
    rax = t214;

    // 0x1410fe424: or eax, edx
    rax = t215;

    // 0x1410fe426: shr r11, 0x3c
    r11 = t216;

    // 0x1410fe42a: add al, r11b
    rax = t217;

    // 0x1410fe42f: mov r14, qword ptr [rbp - 0x130]
    r14 = v2673;

    // 0x1410fe436: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6516;

    // 0x1410fe441: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7023;

    // 0x1410fe449: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7085;

    // 0x1410fe454: seta dl
    rdx = t218;

    // 0x1410fe45e: sete bl
    rbx = t219;

    // 0x1410fe461: and cl, bl
    rcx = t220;

    // 0x1410fe463: or cl, dl
    rcx = t221;

    // 0x1410fe465: add cl, al
    rcx = t222;

    // 0x1410fe467: and r9, r15
    r9 = t223;

    // 0x1410fe46a: movzx eax, cl
    rax = t224;

    // 0x1410fe46d: shl rax, 0x3c
    rax = t225;

    // 0x1410fe471: or r9, rax
    r9 = t226;

    // 0x1410fe474: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7171;

    // 0x1410fe47b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7220;

    // 0x1410fe482: add rcx, rsi
    rcx = v7996;

    // 0x1410fe485: mov rax, r9
    rax = v7989;

    // 0x1410fe488: sub rax, rcx
    rax = t227;

    // 0x1410fe48b: mov rdx, rcx
    rdx = v8000;

    // 0x1410fe498: add rax, rcx
    rax = t228;

    // 0x1410fe49b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7201;

    // 0x1410fe4a2: sub rcx, rsi
    rcx = v8030;

    // 0x1410fe4a5: mov r13, qword ptr [rbp - 0x40]
    r13 = v5363;

    // 0x1410fe4a9: imul rax, r13
    rax = v8022;

    // 0x1410fe4ad: sub rcx, rax
    rcx = t229;

    // 0x1410fe4b0: add rax, rdx
    rax = t230;

    // 0x1410fe4bd: add rsi, rax
    rsi = t231;

    // 0x1410fe4c0: imul rcx, qword ptr [rbp - 0x58]
    rcx = t232;

    // 0x1410fe4c5: mov r10, rcx
    r10 = v8072;

    // 0x1410fe4d2: mov r8, qword ptr [rbp - 0x80]
    r8 = v3947;

    // 0x1410fe4d6: mov rdi, r8
    rdi = v8080;

    // 0x1410fe4e0: mov rcx, rdi
    rcx = v8091;

    // 0x1410fe4e7: mov rdx, rdi
    rdx = v8091;

    // 0x1410fe4f1: add rsi, r10
    rsi = t233;

    // 0x1410fe50c: mov rdi, r8
    rdi = v8080;

    // 0x1410fe516: mov rcx, rdi
    rcx = v8161;

    // 0x1410fe51d: mov rax, rdi
    rax = v8161;

    // 0x1410fe54b: mov r8, qword ptr [rbp - 0x68]
    r8 = v2844;

    // 0x1410fe54f: mov rsi, r8
    rsi = v8227;

    // 0x1410fe566: mov rcx, r8
    rcx = v8227;

    // 0x1410fe569: mov r11, r8
    r11 = v8227;

    // 0x1410fe580: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4290;

    // 0x1410fe58e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4090;

    // 0x1410fe598: or rsi, qword ptr [rbp - 0xd8]
    rsi = t234;

    // 0x1410fe59f: mov r8, rsi
    r8 = v8315;

    // 0x1410fe5c1: imul rdi, r8
    rdi = t235;

    // 0x1410fe5c5: add rdi, rsi
    rdi = t236;

    // 0x1410fe5cf: mov r10, qword ptr [rbp - 0x88]
    r10 = v4370;

    // 0x1410fe5d6: mov rdx, r10
    rdx = v8367;

    // 0x1410fe5ea: mov rbx, r10
    rbx = v8367;

    // 0x1410fe5fd: mov rdx, rbx
    rdx = v8391;

    // 0x1410fe613: mov rdx, qword ptr [rbp - 0x188]
    rdx = v2943;

    // 0x1410fe61a: sub rdx, r10
    rdx = t237;

    // 0x1410fe61d: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6999;

    // 0x1410fe624: imul rdx, r15
    rdx = t238;

    // 0x1410fe628: add rdx, r10
    rdx = t239;

    // 0x1410fe64c: mov rax, rsi
    rax = v8518;

    // 0x1410fe680: mov rcx, rdx
    rcx = v8593;

    // 0x1410fe683: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3331;

    // 0x1410fe68d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2956;

    // 0x1410fe697: mov r11, qword ptr [rbp - 0x28]
    r11 = v4307;

    // 0x1410fe69f: sub rsi, rax
    rsi = v8609;

    // 0x1410fe6ac: mov r10, qword ptr [rbp - 0x48]
    r10 = v5532;

    // 0x1410fe6b0: mov r8, r13
    r8 = v8040;

    // 0x1410fe6b3: or r10, r13
    r10 = v8040;

    // 0x1410fe6b6: mov rdx, rsi
    rdx = v8639;

    // 0x1410fe6b9: imul rdx, r10
    rdx = v8666;

    // 0x1410fe6bd: mov r13, r10
    r13 = v8659;

    // 0x1410fe6c0: sub rcx, rax
    rcx = v8647;

    // 0x1410fe6c6: mov r10, qword ptr [rbp - 0x50]
    r10 = v5812;

    // 0x1410fe6ca: imul rcx, r10
    rcx = v8682;

    // 0x1410fe6d4: imul rsi, qword ptr [rbp - 0xe8]
    rsi = t240;

    // 0x1410fe6dc: add rax, qword ptr [rbp - 0x180]
    rax = v3366;

    // 0x1410fe6e6: add rax, rcx
    rax = v8692;

    // 0x1410fe6e9: add rax, rsi
    rax = t241;

    // 0x1410fe6fd: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2846;

    // 0x1410fe704: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2969;

    // 0x1410fe708: sub rdx, rax
    rdx = t242;

    // 0x1410fe715: add rcx, rdx
    rcx = t243;

    // 0x1410fe725: imul rcx, r15
    rcx = t244;

    // 0x1410fe729: add rdx, rcx
    rdx = t245;

    // 0x1410fe736: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3850;

    // 0x1410fe746: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3878;

    // 0x1410fe751: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3921;

    // 0x1410fe75e: mov rcx, rdi
    rcx = v8840;

    // 0x1410fe777: mov rax, qword ptr [rbp - 0xa0]
    rax = v2982;

    // 0x1410fe77e: sub rax, rcx
    rax = t246;

    // 0x1410fe781: imul rax, r15
    rax = t247;

    // 0x1410fe785: add rax, rcx
    rax = t248;

    // 0x1410fe78f: mov rax, qword ptr [rbp - 0x30]
    rax = v2995;

    // 0x1410fe793: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x1410fe797: sub rax, rcx
    rax = t249;

    // 0x1410fe79a: imul rax, r15
    rax = t250;

    // 0x1410fe79e: add rax, rcx
    rax = t251;

    // 0x1410fe7a8: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3008;

    // 0x1410fe7af: mov rdi, qword ptr [rbp - 8]
    rdi = v4673;

    // 0x1410fe7b3: sub rsi, rdi
    rsi = t252;

    // 0x1410fe7d6: add rdi, r11
    rdi = v8977;

    // 0x1410fe7d9: sub r9, rdi
    r9 = t253;

    // 0x1410fe7dc: imul r9, r8
    r9 = v9011;

    // 0x1410fe7e0: sub rsi, r11
    rsi = v8979;

    // 0x1410fe7e3: add rdi, r9
    rdi = t254;

    // 0x1410fe7e6: mov rdx, rsi
    rdx = v9023;

    // 0x1410fe7e9: sub rdx, r9
    rdx = t255;

    // 0x1410fe7ec: imul rdx, qword ptr [rbp - 0x58]
    rdx = t256;

    // 0x1410fe7f1: add rdx, rdi
    rdx = t257;

    // 0x1410fe815: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6727;

    // 0x1410fe82a: add rdx, rsi
    rdx = v9097;

    // 0x1410fe834: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2941;

    // 0x1410fe83b: add rax, rdx
    rax = v9118;

    // 0x1410fe83e: mov r8, qword ptr [rbp - 0x138]
    r8 = v5182;

    // 0x1410fe85a: add rdx, qword ptr [rbp - 0x110]
    rdx = t258;

    // 0x1410fe861: sub rdx, rsi
    rdx = v9152;

    // 0x1410fe86e: add rdi, rdx
    rdi = t259;

    // 0x1410fe879: mov rdx, r8
    rdx = v9128;

    // 0x1410fe883: add rdx, rsi
    rdx = v9184;

    // 0x1410fe886: mov rsi, rdx
    rsi = v9192;

    // 0x1410fe896: add rdx, rdi
    rdx = v9204;

    // 0x1410fe8aa: add rdx, rcx
    rdx = v9231;

    // 0x1410fe8ad: imul rdx, r13
    rdx = v9233;

    // 0x1410fe8b1: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5967;

    // 0x1410fe8b8: or rdi, r10
    rdi = t260;

    // 0x1410fe8cb: imul rsi, rdi
    rsi = t261;

    // 0x1410fe8cf: sub rcx, rsi
    rcx = t262;

    // 0x1410fe8dc: add rdi, rcx
    rdi = t263;

    // 0x1410fe8e6: add rax, rsi
    rax = t264;

    // 0x1410fe8e9: add rax, rdi
    rax = v9306;

    // 0x1410fe8f6: add rcx, rax
    rcx = t265;

    // 0x1410fe8f9: add rcx, qword ptr [rbp - 0x10]
    rcx = t266;

    // 0x1410fe8fd: mov r12, r14
    r12 = v7886;

    // 0x1410fe907: pop rbp
    rbp = v2057;

    // 0x14048cc2a: mov rsp, r12
    rsp = v9340;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6769;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7912;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7925;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8120;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8488;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8740;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8804;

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
    rbx = v8921;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8956;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9053;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048cc3a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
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
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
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

    // 0x1403b01e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b6c6c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b6c6d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410fd452: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410fd461: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x7b;
    *(uint8_t*)0x7fff001fed8e = 0xe8;
    *(uint8_t*)0x7fff001fed8d = 0x9a;
    *(uint8_t*)0x7fff001fed8c = 0x77;
    *(uint8_t*)0x7fff001fed8b = 0xe2;
    *(uint8_t*)0x7fff001fed8a = 0x8d;
    *(uint8_t*)0x7fff001fed89 = 0x26;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1410fd46d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1410fd476: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x1410fd47f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t365;
    *(uint8_t*)0x7fff001fed9e = t366;
    *(uint8_t*)0x7fff001fed9d = t367;
    *(uint8_t*)0x7fff001fed9c = t368;
    *(uint8_t*)0x7fff001fed9b = t369;
    *(uint8_t*)0x7fff001fed9a = t370;
    *(uint8_t*)0x7fff001fed99 = t371;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1410fd4b0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5e51a215d584d978;

    // 0x1410fd4df: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t372;
    *(uint8_t*)0x7fff001fecf6 = t373;
    *(uint8_t*)0x7fff001fecf5 = t374;
    *(uint8_t*)0x7fff001fecf4 = t375;
    *(uint8_t*)0x7fff001fecf3 = t376;
    *(uint8_t*)0x7fff001fecf2 = t377;
    *(uint8_t*)0x7fff001fecf1 = t378;
    *(uint64_t*)0x7fff001fecf0 = v2908;

    // 0x1410fd500: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t379;
    *(uint8_t*)0x7fff001fecae = t380;
    *(uint8_t*)0x7fff001fecad = t381;
    *(uint8_t*)0x7fff001fecac = t382;
    *(uint8_t*)0x7fff001fecab = t383;
    *(uint8_t*)0x7fff001fecaa = t384;
    *(uint8_t*)0x7fff001feca9 = t385;
    *(uint64_t*)0x7fff001feca8 = v2943;

    // 0x1410fd50f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2956;

    // 0x1410fd51b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t386;
    *(uint8_t*)0x7fff001fedfe = t387;
    *(uint8_t*)0x7fff001fedfd = t388;
    *(uint8_t*)0x7fff001fedfc = t389;
    *(uint8_t*)0x7fff001fedfb = t390;
    *(uint8_t*)0x7fff001fedfa = t391;
    *(uint8_t*)0x7fff001fedf9 = t392;
    *(uint64_t*)0x7fff001fedf8 = v2969;

    // 0x1410fd527: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t393;
    *(uint8_t*)0x7fff001fed96 = t394;
    *(uint8_t*)0x7fff001fed95 = t395;
    *(uint8_t*)0x7fff001fed94 = t396;
    *(uint8_t*)0x7fff001fed93 = t397;
    *(uint8_t*)0x7fff001fed92 = t398;
    *(uint8_t*)0x7fff001fed91 = t399;
    *(uint64_t*)0x7fff001fed90 = v2982;

    // 0x1410fd536: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t400;
    *(uint8_t*)0x7fff001fee06 = t401;
    *(uint8_t*)0x7fff001fee05 = t402;
    *(uint8_t*)0x7fff001fee04 = t403;
    *(uint8_t*)0x7fff001fee03 = t404;
    *(uint8_t*)0x7fff001fee02 = t405;
    *(uint8_t*)0x7fff001fee01 = t406;
    *(uint64_t*)0x7fff001fee00 = v2995;

    // 0x1410fd542: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t407;
    *(uint8_t*)0x7fff001feca6 = t408;
    *(uint8_t*)0x7fff001feca5 = t409;
    *(uint8_t*)0x7fff001feca4 = t410;
    *(uint8_t*)0x7fff001feca3 = t411;
    *(uint8_t*)0x7fff001feca2 = t412;
    *(uint8_t*)0x7fff001feca1 = t413;
    *(uint64_t*)0x7fff001feca0 = v3008;

    // 0x1410fd553: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec97 = t386;
    *(uint8_t*)0x7fff001fec96 = t387;
    *(uint8_t*)0x7fff001fec95 = t388;
    *(uint8_t*)0x7fff001fec94 = t389;
    *(uint8_t*)0x7fff001fec93 = t390;
    *(uint8_t*)0x7fff001fec92 = t391;
    *(uint8_t*)0x7fff001fec91 = t392;
    *(uint64_t*)0x7fff001fec90 = v2969;

    // 0x1410fd58b: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fec97 = t365;
    *(uint8_t*)0x7fff001fec96 = t366;
    *(uint8_t*)0x7fff001fec95 = t367;
    *(uint8_t*)0x7fff001fec94 = t368;
    *(uint8_t*)0x7fff001fec93 = t369;
    *(uint8_t*)0x7fff001fec92 = t370;
    *(uint8_t*)0x7fff001fec91 = t371;
    *(uint64_t*)0x7fff001fec90 = v2831;

    // 0x1410fd5c3: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec97 = t372;
    *(uint8_t*)0x7fff001fec96 = t373;
    *(uint8_t*)0x7fff001fec95 = t374;
    *(uint8_t*)0x7fff001fec94 = t375;
    *(uint8_t*)0x7fff001fec93 = t376;
    *(uint8_t*)0x7fff001fec92 = t377;
    *(uint8_t*)0x7fff001fec91 = t378;
    *(uint64_t*)0x7fff001fec90 = v2908;

    // 0x1410fd5fb: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001fec97 = t400;
    *(uint8_t*)0x7fff001fec96 = t401;
    *(uint8_t*)0x7fff001fec95 = t402;
    *(uint8_t*)0x7fff001fec94 = t403;
    *(uint8_t*)0x7fff001fec93 = t404;
    *(uint8_t*)0x7fff001fec92 = t405;
    *(uint8_t*)0x7fff001fec91 = t406;
    *(uint64_t*)0x7fff001fec90 = v2995;

    // 0x1410fd626: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x1410fd637: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fec97 = t393;
    *(uint8_t*)0x7fff001fec96 = t394;
    *(uint8_t*)0x7fff001fec95 = t395;
    *(uint8_t*)0x7fff001fec94 = t396;
    *(uint8_t*)0x7fff001fec93 = t397;
    *(uint8_t*)0x7fff001fec92 = t398;
    *(uint8_t*)0x7fff001fec91 = t399;
    *(uint64_t*)0x7fff001fec90 = v2982;

    // 0x1410fd66b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0xad;
    *(uint8_t*)0x7fff001fecbe = 0xc9;
    *(uint8_t*)0x7fff001fecbd = 0x1d;
    *(uint8_t*)0x7fff001fecbc = 0xc4;
    *(uint8_t*)0x7fff001fecbb = 0x87;
    *(uint8_t*)0x7fff001fecba = 0xdf;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v3331;

    // 0x1410fd690: mov qword ptr [rcx + rsi], rdx
    *(uint64_t*)0x7fff001fec90 = v3304;

    // 0x1410fd697: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x67;
    *(uint8_t*)0x7fff001fecb6 = 0x45;
    *(uint8_t*)0x7fff001fecb5 = 0xbd;
    *(uint8_t*)0x7fff001fecb4 = 0xbb;
    *(uint8_t*)0x7fff001fecb3 = 0xca;
    *(uint8_t*)0x7fff001fecb2 = 0x60;
    *(uint8_t*)0x7fff001fecb1 = 0x2c;
    *(uint64_t*)0x7fff001fecb0 = v3366;

    // 0x1410fd6b1: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3407;

    // 0x1410fd6d9: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fec97 = 0x67;
    *(uint8_t*)0x7fff001fec96 = 0x45;
    *(uint8_t*)0x7fff001fec95 = 0xbd;
    *(uint8_t*)0x7fff001fec94 = 0xbb;
    *(uint8_t*)0x7fff001fec93 = 0xca;
    *(uint8_t*)0x7fff001fec92 = 0x60;
    *(uint8_t*)0x7fff001fec91 = 0x2c;
    *(uint64_t*)0x7fff001fec90 = v3385;

    // 0x1410fd707: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2941;

    // 0x1410fd785: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfffffffbca602c88;

    // 0x1410fd78e: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x190c05810;

    // 0x1410fd816: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x14;
    *(uint8_t*)0x7fff001fecc6 = 0xc3;
    *(uint8_t*)0x7fff001fecc5 = 0xa0;
    *(uint8_t*)0x7fff001fecc4 = 0x29;
    *(uint8_t*)0x7fff001fecc3 = 0x3d;
    *(uint8_t*)0x7fff001fecc2 = 0xb1;
    *(uint8_t*)0x7fff001fecc1 = 0x8b;
    *(uint64_t*)0x7fff001fecc0 = v3850;

    // 0x1410fd82d: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x3;
    *(uint8_t*)0x7fff001fecd5 = 0xa0;
    *(uint8_t*)0x7fff001fecd4 = 0x29;
    *(uint8_t*)0x7fff001fecd3 = 0x3d;
    *(uint8_t*)0x7fff001fecd2 = 0xb1;
    *(uint8_t*)0x7fff001fecd1 = 0x8b;
    *(uint64_t*)0x7fff001fecd0 = v3878;

    // 0x1410fd836: cmp r11, r15
    *(bytes<0>*)<sym> = 0x1f0800c000000;

    // 0x1410fd83c: cmp rbx, r15
    *(bytes<0>*)<sym> = 0x7ee894000000;

    // 0x1410fd842: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x2;
    *(uint8_t*)0x7fff001feccd = 0x5c;
    *(uint8_t*)0x7fff001feccc = 0x3d;
    *(uint8_t*)0x7fff001feccb = 0x89;
    *(uint8_t*)0x7fff001fecca = 0x72;
    *(uint8_t*)0x7fff001fecc9 = 0x44;
    *(uint64_t*)0x7fff001fecc8 = v3921;

    // 0x1410fd893: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1410fd8c4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4090;

    // 0x1410fd8d8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x41;
    *(uint8_t*)0x7fff001fedb6 = 0x53;
    *(uint8_t*)0x7fff001fedb5 = 0xa0;
    *(uint8_t*)0x7fff001fedb4 = 0x29;
    *(uint8_t*)0x7fff001fedb3 = 0x3d;
    *(uint8_t*)0x7fff001fedb2 = 0xb1;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v3947;

    // 0x1410fd910: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4188;

    // 0x1410fd957: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9af6ba8a4f62e0e9;

    // 0x1410fd95d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4290;

    // 0x1410fd9a5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x67;
    *(uint8_t*)0x7fff001fedae = 0x45;
    *(uint8_t*)0x7fff001fedad = 0xbd;
    *(uint8_t*)0x7fff001fedac = 0xbb;
    *(uint8_t*)0x7fff001fedab = 0xca;
    *(uint8_t*)0x7fff001fedaa = 0x60;
    *(uint8_t*)0x7fff001feda9 = 0x2c;
    *(uint64_t*)0x7fff001feda8 = v4370;

    // 0x1410fd9d0: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4307;

    // 0x1410fda04: cmp r9, r8
    *(bytes<0>*)<sym> = 0x37bdfe2b0b84d50e;

    // 0x1410fda87: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf10aa1ea686e3f0c;

    // 0x1410fda91: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4656;

    // 0x1410fdaa3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x67;
    *(uint8_t*)0x7fff001fee2e = 0x45;
    *(uint8_t*)0x7fff001fee2d = 0xbd;
    *(uint8_t*)0x7fff001fee2c = 0xbb;
    *(uint8_t*)0x7fff001fee2b = 0xca;
    *(uint8_t*)0x7fff001fee2a = 0x60;
    *(uint8_t*)0x7fff001fee29 = 0x2c;
    *(uint64_t*)0x7fff001fee28 = v4673;

    // 0x1410fdab3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4710;

    // 0x1410fdac4: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xd2;
    *(uint8_t*)0x7fff001fee16 = 0x6b;
    *(uint8_t*)0x7fff001fee15 = 0x5;
    *(uint8_t*)0x7fff001fee14 = 0x73;
    *(uint8_t*)0x7fff001fee13 = 0x7c;
    *(uint8_t*)0x7fff001fee12 = 0x2e;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x1410fdb16: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4818;

    // 0x1410fdb87: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fdb90: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410fdba5: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xea;
    *(uint8_t*)0x7fff001fed0e = 0x23;
    *(uint8_t*)0x7fff001fed0d = 0x34;
    *(uint8_t*)0x7fff001fed0c = 0x64;
    *(uint8_t*)0x7fff001fed0b = 0xa2;
    *(uint8_t*)0x7fff001fed0a = 0x15;
    *(uint8_t*)0x7fff001fed09 = 0x53;
    *(uint64_t*)0x7fff001fed08 = v5000;

    // 0x1410fdbd6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xea;
    *(uint8_t*)0x7fff001fed2e = 0x23;
    *(uint8_t*)0x7fff001fed2d = 0x34;
    *(uint8_t*)0x7fff001fed2c = 0x64;
    *(uint8_t*)0x7fff001fed2b = 0xa2;
    *(uint8_t*)0x7fff001fed2a = 0x15;
    *(uint8_t*)0x7fff001fed29 = 0x53;
    *(uint64_t*)0x7fff001fed28 = v5068;

    // 0x1410fdc39: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0xe6;
    *(uint8_t*)0x7fff001fecfe = 0x91;
    *(uint8_t*)0x7fff001fecfd = 0x8e;
    *(uint8_t*)0x7fff001fecfc = 0x89;
    *(uint8_t*)0x7fff001fecfb = 0x11;
    *(uint8_t*)0x7fff001fecfa = 0xd2;
    *(uint8_t*)0x7fff001fecf9 = 0x7a;
    *(uint64_t*)0x7fff001fecf8 = v5182;

    // 0x1410fdcdb: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5363;

    // 0x1410fdd38: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc95cfaf9d577f120;

    // 0x1410fdd6a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5532;

    // 0x1410fde51: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5812;

    // 0x1410fde9f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x1410fdecb: movzx ecx, r8b
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x1410fdecf: and r13d, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x1410fdfd6: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v5967;

    // 0x1410fe007: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6327;

    // 0x1410fe04b: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t425;
    *(uint8_t*)0x7fff001fed26 = t426;
    *(uint8_t*)0x7fff001fed25 = t427;
    *(uint8_t*)0x7fff001fed24 = t428;
    *(uint8_t*)0x7fff001fed23 = t429;
    *(uint8_t*)0x7fff001fed22 = t430;
    *(uint8_t*)0x7fff001fed21 = t431;
    *(uint64_t*)0x7fff001fed20 = v6413;

    // 0x1410fe089: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6362;

    // 0x1410fe093: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v6516;

    // 0x1410fe12a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6727;

    // 0x1410fe13b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t439;
    *(uint8_t*)0x7fff001fed4e = t440;
    *(uint8_t*)0x7fff001fed4d = t441;
    *(uint8_t*)0x7fff001fed4c = t442;
    *(uint8_t*)0x7fff001fed4b = t422;
    *(uint8_t*)0x7fff001fed4a = t423;
    *(uint8_t*)0x7fff001fed49 = t424;
    *(uint64_t*)0x7fff001fed48 = v6745;

    // 0x1410fe18c: and esi, 0x250adc9
    *(bytes<0>*)<sym> = t443;

    // 0x1410fe192: cmp rdx, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x1410fe195: adc eax, 0
    *(bytes<0>*)<sym> = t445;

    // 0x1410fe19b: cmp rdx, rdi
    *(bytes<0>*)<sym> = t446;

    // 0x1410fe19e: sbb eax, esi
    *(bytes<0>*)<sym> = t447;

    // 0x1410fe1a0: add eax, 0x92856e4
    *(bytes<0>*)<sym> = t448;

    // 0x1410fe1bc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t449;
    *(uint8_t*)0x7fff001fedde = t450;
    *(uint8_t*)0x7fff001feddd = t451;
    *(uint8_t*)0x7fff001feddc = t452;
    *(uint8_t*)0x7fff001feddb = t453;
    *(uint8_t*)0x7fff001fedda = t454;
    *(uint8_t*)0x7fff001fedd9 = t455;
    *(uint64_t*)0x7fff001fedd8 = v6957;

    // 0x1410fe1c6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t456;
    *(uint8_t*)0x7fff001fed5e = t457;
    *(uint8_t*)0x7fff001fed5d = t458;
    *(uint8_t*)0x7fff001fed5c = t459;
    *(uint8_t*)0x7fff001fed5b = t460;
    *(uint8_t*)0x7fff001fed5a = t461;
    *(uint8_t*)0x7fff001fed59 = t462;
    *(uint64_t*)0x7fff001fed58 = v6977;

    // 0x1410fe1dd: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v6999;

    // 0x1410fe1e7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t470;
    *(uint8_t*)0x7fff001fee1e = t471;
    *(uint8_t*)0x7fff001fee1d = t472;
    *(uint8_t*)0x7fff001fee1c = t473;
    *(uint8_t*)0x7fff001fee1b = t474;
    *(uint8_t*)0x7fff001fee1a = t475;
    *(uint8_t*)0x7fff001fee19 = t476;
    *(uint64_t*)0x7fff001fee18 = v7023;

    // 0x1410fe223: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t477;
    *(uint8_t*)0x7fff001fed66 = t478;
    *(uint8_t*)0x7fff001fed65 = t479;
    *(uint8_t*)0x7fff001fed64 = t480;
    *(uint8_t*)0x7fff001fed63 = t481;
    *(uint8_t*)0x7fff001fed62 = t482;
    *(uint8_t*)0x7fff001fed61 = t483;
    *(uint64_t*)0x7fff001fed60 = v7085;

    // 0x1410fe237: and eax, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x1410fe23a: add eax, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1410fe23c: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t486;

    // 0x1410fe246: sub r8d, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1410fe257: and r9d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1410fe267: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa;
    *(uint8_t*)0x7fff001fed76 = 0x2e;
    *(uint8_t*)0x7fff001fed75 = 0x7d;
    *(uint8_t*)0x7fff001fed74 = 0x72;
    *(uint8_t*)0x7fff001fed73 = 0x86;
    *(uint8_t*)0x7fff001fed72 = 0xc5;
    *(uint8_t*)0x7fff001fed71 = 0x4c;
    *(uint64_t*)0x7fff001fed70 = v7171;

    // 0x1410fe281: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t489;
    *(uint8_t*)0x7fff001fed6e = t490;
    *(uint8_t*)0x7fff001fed6d = t491;
    *(uint8_t*)0x7fff001fed6c = t492;
    *(uint8_t*)0x7fff001fed6b = t493;
    *(uint8_t*)0x7fff001fed6a = t494;
    *(uint8_t*)0x7fff001fed69 = t495;
    *(uint64_t*)0x7fff001fed68 = v7201;

    // 0x1410fe28c: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7220;

    // 0x1410fe2a4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t496;
    *(uint8_t*)0x7fff001fed86 = t497;
    *(uint8_t*)0x7fff001fed85 = t498;
    *(uint8_t*)0x7fff001fed84 = t499;
    *(uint8_t*)0x7fff001fed83 = t500;
    *(uint8_t*)0x7fff001fed82 = t501;
    *(uint8_t*)0x7fff001fed81 = t502;
    *(uint64_t*)0x7fff001fed80 = v7239;

    // 0x1410fe2b4: and edx, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x1410fe2b6: and r8d, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x1410fe2d0: add eax, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x1410fe2d6: cmp esi, edx
    *(bytes<0>*)<sym> = t506;

    // 0x1410fe2df: cmp r8d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1410fe2e6: add eax, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x1410fe2eb: sub eax, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x1410fe2ee: sub eax, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x1410fe308: and r15d, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1410fe30b: and esi, ebx
    *(bytes<0>*)<sym> = t512;

    // 0x1410fe30d: and edi, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1410fe31a: cmp r14d, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1410fe320: add r13d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x1410fe323: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t516;

    // 0x1410fe334: cmp edi, esi
    *(bytes<0>*)<sym> = t517;

    // 0x1410fe33a: add r9d, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x1410fe33d: neg r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1410fe340: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t520;

    // 0x1410fe35c: movzx eax, al
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x1410fe3d8: mov qword ptr [rsi + rcx - 0x70], rdi
    *(uint8_t*)0x7fff001ff00f = 0xea;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x34;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v7715;

    // 0x1410fe3dd: mov edi, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1410fe3df: and edi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x1410fe3e8: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t525;

    // 0x1410fe3ec: and r9d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x1410fe400: mov esi, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x1410fe403: and esi, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x1410fe407: cmp edi, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x1410fe40d: add r10d, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x1410fe410: add r8d, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x1410fe413: and ebx, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x1410fe41d: shl edx, 4
    *(bytes<0>*)<sym> = t533;

    // 0x1410fe424: or eax, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1410fe42d: cmp esi, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x1410fe43a: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t536;
    *(uint8_t*)0x7fff001fee46 = t537;
    *(uint8_t*)0x7fff001fee45 = t538;
    *(uint8_t*)0x7fff001fee44 = t539;
    *(uint8_t*)0x7fff001fee43 = t540;
    *(uint8_t*)0x7fff001fee42 = t541;
    *(uint8_t*)0x7fff001fee41 = t542;
    *(uint64_t*)0x7fff001fee40 = v7888;

    // 0x1410fe43d: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v6769;

    // 0x1410fe445: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v7912;

    // 0x1410fe450: mov qword ptr [r14 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t557;
    *(uint8_t*)0x7fff001fee96 = t558;
    *(uint8_t*)0x7fff001fee95 = t559;
    *(uint8_t*)0x7fff001fee94 = t560;
    *(uint8_t*)0x7fff001fee93 = t561;
    *(uint8_t*)0x7fff001fee92 = t562;
    *(uint8_t*)0x7fff001fee91 = t563;
    *(uint64_t*)0x7fff001fee90 = v7925;

    // 0x1410fe457: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t564;

    // 0x1410fe46a: movzx eax, cl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x1410fe4f4: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t567;
    *(uint8_t*)0x7fff001feece = t568;
    *(uint8_t*)0x7fff001feecd = t569;
    *(uint8_t*)0x7fff001feecc = t570;
    *(uint8_t*)0x7fff001feecb = t571;
    *(uint8_t*)0x7fff001feeca = t572;
    *(uint8_t*)0x7fff001feec9 = t573;
    *(uint64_t*)0x7fff001feec8 = v8120;

    // 0x1410fe574: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xfffffff580c9865f;

    // 0x1410fe5c8: mov qword ptr [r14 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t574;
    *(uint8_t*)0x7fff001feeee = t575;
    *(uint8_t*)0x7fff001feeed = t576;
    *(uint8_t*)0x7fff001feeec = t577;
    *(uint8_t*)0x7fff001feeeb = t578;
    *(uint8_t*)0x7fff001feeea = t579;
    *(uint8_t*)0x7fff001feee9 = t580;
    *(uint64_t*)0x7fff001feee8 = v8348;

    // 0x1410fe5f3: cmp r8, r12
    *(bytes<0>*)<sym> = 0xfffffffbca602c88;

    // 0x1410fe603: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410fe62b: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t581;
    *(uint8_t*)0x7fff001fef2e = t582;
    *(uint8_t*)0x7fff001fef2d = t583;
    *(uint8_t*)0x7fff001fef2c = t584;
    *(uint8_t*)0x7fff001fef2b = t585;
    *(uint8_t*)0x7fff001fef2a = t586;
    *(uint8_t*)0x7fff001fef29 = t587;
    *(uint64_t*)0x7fff001fef28 = v8488;

    // 0x1410fe65c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1410fe6ec: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t588;
    *(uint8_t*)0x7fff001fef36 = t589;
    *(uint8_t*)0x7fff001fef35 = t590;
    *(uint8_t*)0x7fff001fef34 = t591;
    *(uint8_t*)0x7fff001fef33 = t592;
    *(uint8_t*)0x7fff001fef32 = t593;
    *(uint8_t*)0x7fff001fef31 = t594;
    *(uint64_t*)0x7fff001fef30 = v8740;

    // 0x1410fe75b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfffffffec354a8eb;

    // 0x1410fe763: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t595;
    *(uint8_t*)0x7fff001fef46 = t596;
    *(uint8_t*)0x7fff001fef45 = t597;
    *(uint8_t*)0x7fff001fef44 = t598;
    *(uint8_t*)0x7fff001fef43 = t599;
    *(uint8_t*)0x7fff001fef42 = t600;
    *(uint8_t*)0x7fff001fef41 = t601;
    *(uint64_t*)0x7fff001fef40 = v8804;

    // 0x1410fe788: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t602;
    *(uint8_t*)0x7fff001fef96 = t603;
    *(uint8_t*)0x7fff001fef95 = t604;
    *(uint8_t*)0x7fff001fef94 = t605;
    *(uint8_t*)0x7fff001fef93 = t606;
    *(uint8_t*)0x7fff001fef92 = t607;
    *(uint8_t*)0x7fff001fef91 = t608;
    *(uint64_t*)0x7fff001fef90 = v8921;

    // 0x1410fe7a1: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t609;
    *(uint8_t*)0x7fff001fef9e = t610;
    *(uint8_t*)0x7fff001fef9d = t611;
    *(uint8_t*)0x7fff001fef9c = t612;
    *(uint8_t*)0x7fff001fef9b = t613;
    *(uint8_t*)0x7fff001fef9a = t614;
    *(uint8_t*)0x7fff001fef99 = t615;
    *(uint64_t*)0x7fff001fef98 = v8956;

    // 0x1410fe7f4: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t616;
    *(uint8_t*)0x7fff001fefb6 = t617;
    *(uint8_t*)0x7fff001fefb5 = t618;
    *(uint8_t*)0x7fff001fefb4 = t619;
    *(uint8_t*)0x7fff001fefb3 = t620;
    *(uint8_t*)0x7fff001fefb2 = t621;
    *(uint8_t*)0x7fff001fefb1 = t622;
    *(uint64_t*)0x7fff001fefb0 = v9053;

    // 0x1410fe82d: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xb1;
    *(uint8_t*)0x7fff001fefde = 0xa;
    *(uint8_t*)0x7fff001fefdd = 0x59;
    *(uint8_t*)0x7fff001fefdc = 0x88;
    *(uint8_t*)0x7fff001fefdb = 0xef;
    *(uint8_t*)0x7fff001fefda = 0xf9;
    *(uint8_t*)0x7fff001fefd9 = 0x97;
    *(uint64_t*)0x7fff001fefd8 = v9099;

    // 0x1410fe899: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xff;
    *(uint8_t*)0x7fff001fefe6 = 0x2f;
    *(uint8_t*)0x7fff001fefe5 = 0xc0;
    *(uint8_t*)0x7fff001fefe4 = 0xcb;
    *(uint8_t*)0x7fff001fefe3 = 0xc8;
    *(uint8_t*)0x7fff001fefe2 = 0x4f;
    *(uint8_t*)0x7fff001fefe1 = 0xa8;
    *(uint64_t*)0x7fff001fefe0 = v9212;

    // 0x14048cc2d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xcc;
    *(uint64_t*)0x7fff001fee38 = 0x14048cc32;

    // 0x14048cc3a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xcc;
    *(uint64_t*)0x7fff001feff8 = 0x14048cc3e;

    // 0xea233464a2155308: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t623;
    *(uint8_t*)0xea233464a2155308 = t623;

    // 0xea233464a215530a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t624;
    *(uint8_t*)0xea233464a2155308 = t624;

    // 0xea233464a215530c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t625;
    *(uint8_t*)0xea233464a2155308 = t625;

    // 0xea233464a215530e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t626;
    *(uint8_t*)0xea233464a2155308 = t626;

    // 0xea233464a2155310: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t627;
    *(uint8_t*)0xea233464a2155308 = t627;

    // 0xea233464a2155312: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t628;
    *(uint8_t*)0xea233464a2155308 = t628;

    // 0xea233464a2155314: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t629;
    *(uint8_t*)0xea233464a2155308 = t629;

    // 0xea233464a2155316: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t630;
    *(uint8_t*)0xea233464a2155308 = t630;

    // 0xea233464a2155318: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t631;
    *(uint8_t*)0xea233464a2155308 = t631;

    // 0xea233464a215531a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t632;
    *(uint8_t*)0xea233464a2155308 = t632;

    // 0xea233464a215531c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t633;
    *(uint8_t*)0xea233464a2155308 = t633;

    // 0xea233464a215531e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t634;
    *(uint8_t*)0xea233464a2155308 = t634;

    // 0xea233464a2155320: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t635;
    *(uint8_t*)0xea233464a2155308 = t635;

    // 0xea233464a2155322: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t636;
    *(uint8_t*)0xea233464a2155308 = t636;

    // 0xea233464a2155324: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t637;
    *(uint8_t*)0xea233464a2155308 = t637;

    // 0xea233464a2155326: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t638;
    *(uint8_t*)0xea233464a2155308 = t638;

    // 0xea233464a2155328: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t639;
    *(uint8_t*)0xea233464a2155308 = t639;

    // 0xea233464a215532a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t640;
    *(uint8_t*)0xea233464a2155308 = t640;

    // 0xea233464a215532c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t641;
    *(uint8_t*)0xea233464a2155308 = t641;

    // 0xea233464a215532e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t642;
    *(uint8_t*)0xea233464a2155308 = t642;

    // 0xea233464a2155330: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t643;
    *(uint8_t*)0xea233464a2155308 = t643;

    // 0xea233464a2155332: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t644;
    *(uint8_t*)0xea233464a2155308 = t644;

    // 0xea233464a2155334: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t645;
    *(uint8_t*)0xea233464a2155308 = t645;

    // 0xea233464a2155336: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t646;
    *(uint8_t*)0xea233464a2155308 = t646;

    // 0xea233464a2155338: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t647;
    *(uint8_t*)0xea233464a2155308 = t647;

    // 0xea233464a215533a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t648;
    *(uint8_t*)0xea233464a2155308 = t648;

    // 0xea233464a215533c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t649;
    *(uint8_t*)0xea233464a2155308 = t649;

    // 0xea233464a215533e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t650;
    *(uint8_t*)0xea233464a2155308 = t650;

    // 0xea233464a2155340: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t651;
    *(uint8_t*)0xea233464a2155308 = t651;

    // 0xea233464a2155342: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t652;
    *(uint8_t*)0xea233464a2155308 = t652;

    // 0xea233464a2155344: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t653;
    *(uint8_t*)0xea233464a2155308 = t653;

    // 0xea233464a2155346: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t654;
    *(uint8_t*)0xea233464a2155308 = t654;

    // 0xea233464a2155348: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t655;
    *(uint8_t*)0xea233464a2155308 = t655;

    // 0xea233464a215534a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t656;
    *(uint8_t*)0xea233464a2155308 = t656;

    // 0xea233464a215534c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t657;
    *(uint8_t*)0xea233464a2155308 = t657;

    // 0xea233464a215534e: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t658;
    *(uint8_t*)0xea233464a2155308 = t658;

    // 0xea233464a2155350: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t659;
    *(uint8_t*)0xea233464a2155308 = t659;

    // 0xea233464a2155352: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t660;
    *(uint8_t*)0xea233464a2155308 = t660;

    // 0xea233464a2155354: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t661;
    *(uint8_t*)0xea233464a2155308 = t661;

    // 0xea233464a2155356: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t662;
    *(uint8_t*)0xea233464a2155308 = t662;

    // 0xea233464a2155358: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t663;
    *(uint8_t*)0xea233464a2155308 = t663;

    // 0xea233464a215535a: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t664;
    *(uint8_t*)0xea233464a2155308 = t664;

    // 0xea233464a215535c: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = t665;
    *(uint8_t*)0xea233464a2155308 = t665;
```
