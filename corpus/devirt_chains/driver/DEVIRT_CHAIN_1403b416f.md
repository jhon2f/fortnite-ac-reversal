# Devirtualized pseudocode — chain driver_1403b416f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b416f` |
| seed | `0x49ac9cd32a003943` |
| insns_emulated | `3964` |
| expected_insns | `1470` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1400 |
| raw mem_writes | 6347 |
| stmts after lifting | 3037 |
| constant-only writes before fold | 1556 |
| constant-only writes after fold  | 1556 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 932 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.01 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ca
```

## CSE common sub-expressions

```
    t1 = (v4684 & v4699)
    t2 = (v4699 >> 0x29)
    t3 = (v4676 ^ v4798)
    t4 = (v4811 * v4649)
    t5 = (v4844 & v4833)
    t6 = (v4829 >> 0x2a)
    t7 = zext<?>(v4875)
    t8 = (v4876 << 0x2a)
    t9 = (v4884 | v4846)
   t10 = (v4900 ^ v4898)
   t11 = (v4902 * v4898)
   t12 = (v4913 >> 0x3c)
   t13 = (v4922 >> 0x20)
   t14 = (v4924 >> (zext<64>(extract<7:0>(v4915)) & 0x3f))
   t15 = (v4931 ^ v4909)
   t16 = (v4947 ^ v4945)
   t17 = (v4949 * v4945)
   t18 = (v4960 >> 0x3c)
   t19 = (v4969 >> 0x20)
   t20 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t21 = (v4938 * v4898)
   t22 = (v4978 ^ v4956)
   t23 = (v4989 * v4945)
   t24 = (v4985 ^ v4996)
   t25 = concat(extract<63:8>(v4956), ((v5015 == 1) ? 0x1 : 0x0))
   t26 = (v5025 ^ v5023)
   t27 = (v5027 * v5023)
   t28 = (v5038 >> 0x3c)
   t29 = (v5047 >> 0x20)
   t30 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
   t31 = (v5056 ^ v5034)
   t32 = (v5063 * v5023)
   t33 = (v5070 ^ v4996)
   t34 = concat(extract<63:8>(v5074), ((v5089 == 1) ? 0x1 : 0x0))
   t35 = (v4891 ^ v5097)
   t36 = (v5099 * v5097)
   t37 = (v5110 >> 0x3c)
   t38 = (v5119 >> 0x20)
   t39 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t40 = (v5128 ^ v5106)
   t41 = (v5135 * v5097)
   t42 = (v5142 ^ v4996)
   t43 = zext<?>(v5153)
   t44 = concat(extract<63:8>(v5154), (((v5089 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v5171 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5189)
   t47 = zext<?>(v5199)
   t48 = (v4649 * v4798)
   t49 = (v5211 & v5213)
   t50 = (v5224 & v5213)
   t51 = (v5207 >> 0x2a)
   t52 = zext<?>(v5254)
   t53 = (v5255 << 0x2a)
   t54 = (v5263 | v5232)
   t55 = (v5279 ^ v5277)
   t56 = (v5281 * v5277)
   t57 = (v5292 >> 0x3c)
   t58 = (v5301 >> 0x20)
   t59 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
   t60 = (v5310 ^ v5288)
   t61 = (v5317 * v5277)
   t62 = (v5330 ^ v5328)
   t63 = (v5332 * v5328)
   t64 = (v5343 >> 0x3c)
   t65 = (v5352 >> 0x20)
   t66 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t67 = (v5361 ^ v5339)
   t68 = (v5368 * v5328)
   t69 = (v5324 ^ v5375)
   t70 = (v5386 ^ v5379)
   t71 = (v5397 ^ v5395)
   t72 = (v5399 * v5395)
   t73 = (v5410 >> 0x3c)
   t74 = (v5419 >> 0x20)
   t75 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t76 = (v5428 ^ v5406)
   t77 = (v5435 * v5395)
   t78 = (v5442 ^ v5375)
   t79 = (v5453 ^ v5446)
   t80 = (v5455 | v5388)
   t81 = concat(0x0, ((v5474 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5478)
   t83 = (v5270 ^ v5488)
   t84 = (v5490 * v5488)
   t85 = (v5501 >> 0x3c)
   t86 = (v5510 >> 0x20)
   t87 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t88 = (v5519 ^ v5497)
   t89 = (v5673 * v5488)
   t90 = (v5680 ^ v5375)
   t91 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5812)
   t93 = zext<?>(v5820)
   t94 = (v5874 * v5828)
   t95 = (v5876 - v5895)
   t96 = (v5895 + v5855)
   t97 = (v5915 * v5828)
   t98 = (v5934 - v5907)
   t99 = (v5907 + v5970)
  t100 = (v5990 + v5917)
  t101 = (v5994 - v5992)
  t102 = (v5843 + v5996)
  t103 = (v6014 - v5992)
  t104 = (v6043 - v6069)
  t105 = (v6059 + v6073)
  t106 = (v6089 + v5917)
  t107 = (v6097 + v6069)
  t108 = (v6105 + v6115)
  t109 = (v6165 * v5828)
  t110 = (v6146 + v6192)
  t111 = (v5982 - v6196)
  t112 = (v6184 + v6198)
  t113 = (v6216 - v6196)
  t114 = (v6241 - v6267)
  t115 = (v6257 + v6271)
  t116 = (v6289 + v6192)
  t117 = (v6297 + v6267)
  t118 = (v6305 + v6313)
  t119 = (v6350 - v6358)
  t120 = (v6370 + v6362)
  t121 = (v5972 + v6358)
  t122 = (v6380 + v6388)
  t123 = (v6857 * v5828)
  t124 = (v7127 - v6913)
  t125 = (v7337 - v6913)
  t126 = (v7339 - v7137)
  t127 = (v7359 ^ v7355)
  t128 = (v7361 * v7355)
  t129 = (v7372 >> 0x3c)
  t130 = (v7381 >> 0x20)
  t131 = (v7383 >> (zext<64>(extract<7:0>(v7374)) & 0x3f))
  t132 = (v7397 + v7347)
  t133 = (v7390 ^ v7368)
  t134 = (v7407 * v7355)
  t135 = (v7420 ^ v7418)
  t136 = (v7422 * v7418)
  t137 = (v7433 >> 0x3c)
  t138 = (v7442 >> 0x20)
  t139 = (v7444 >> (zext<64>(extract<7:0>(v7435)) & 0x3f))
  t140 = (v7451 ^ v7429)
  t141 = (v7458 * v7418)
  t142 = (v7465 ^ v7414)
  t143 = (v7476 ^ v7469)
  t144 = (v7487 ^ v7485)
  t145 = (v7489 * v7485)
  t146 = (v7500 >> 0x3c)
  t147 = (v7509 >> 0x20)
  t148 = (v7511 >> (zext<64>(extract<7:0>(v7502)) & 0x3f))
  t149 = (v7518 ^ v7496)
  t150 = (v7525 * v7485)
  t151 = (v7532 ^ v7414)
  t152 = (v7543 ^ v7536)
  t153 = (v7567 + v6913)
  t154 = (v7571 - v7569)
  t155 = (v7545 | v7478)
  t156 = concat(extract<63:8>(v7478), ((v7603 == 1) ? 0x1 : 0x0))
  t157 = (v7609 ^ v7607)
  t158 = (v7611 * v7607)
  t159 = (v7622 >> 0x3c)
  t160 = (v7631 >> 0x20)
  t161 = (v7633 >> (zext<64>(extract<7:0>(v7624)) & 0x3f))
  t162 = (v7640 ^ v7618)
  t163 = (v7647 * v7607)
  t164 = concat(extract<63:8>(v7478), (((v7603 == 1) ? 0x1 : 0x0) & 0x1))
  t165 = (v7654 ^ v7414)
  t166 = concat(0x0, ((v7689 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7694)
  t168 = zext<?>(v7697)
  t169 = (v7357 ^ v7705)
  t170 = (v7707 * v7705)
  t171 = (v7718 >> 0x3c)
  t172 = (v7727 >> 0x20)
  t173 = (v7729 >> (zext<64>(extract<7:0>(v7720)) & 0x3f))
  t174 = (v7736 ^ v7714)
  t175 = (v7743 * v7705)
  t176 = (v7750 ^ v7414)
  t177 = (v7772 - v6913)
  t178 = (v7774 - v7137)
  t179 = (v7790 - v7594)
  t180 = (v7806 + v7798)
  t181 = (v7808 * v7698)
  t182 = (v7569 + v7594)
  t183 = (v7842 + v7836)
  t184 = (v7858 - v7850)
  t185 = (v6913 + v5526)
  t186 = (v7868 + v7567)
  t187 = (v7876 + v7594)
  t188 = (v7884 + v7836)
  t189 = concat(extract<63:8>(v7953), (v5188 & v5185))
  t190 = (v7964 & v7962)
  t191 = zext<?>(v7974)
  t192 = (v7975 | v7966)
  t193 = (v7984 * v7986)
  t194 = (v7977 * v8016)
  t195 = (v8022 * v8030)
  t196 = (v8060 - v8032)
  t197 = -(v8032)
  t198 = (v7992 - v8100)
  t199 = (v8084 + v8140)
  t200 = (v8092 - v8140)
  t201 = (v8108 - v8140)
  t202 = (v8144 + v8170)
  t203 = (v8160 - v8170)
  t204 = (v8182 * v7840)
  t205 = (v8190 + v8174)
  t206 = -(v8194)
  t207 = (v8371 - v8373)
  t208 = (v8120 | v8030)
  t209 = zext<?>(v8417)
  t210 = zext<?>(v8425)
  t211 = zext<?>(v8446)
  t212 = (v8465 * v8375)
  t213 = (v8472 + v8373)
  t214 = (v8433 | v8168)
  t215 = concat(extract<63:8>(v8375), 0x0)
  t216 = concat(extract<63:8>(v8505), 0x1)
  t217 = concat(extract<63:8>(v8505), 0x0)
  t218 = (v8584 * v8577)
  t219 = (v8615 * v8577)
  t220 = (v8659 - v8650)
  t221 = (v8671 * v8577)
  t222 = (v8713 & v8704)
  t223 = (v8731 >> 0x2a)
  t224 = zext<?>(v8742)
  t225 = zext<?>(v8758)
  t226 = (v8767 & v8661)
  t227 = zext<?>(v8786)
  t228 = (v8787 << 0x2a)
  t229 = (v8812 | v8784)
  t230 = (v8826 - v8819)
  t231 = (v8408 * v8828)
  t232 = (v8657 & v8842)
  t233 = (v8609 >> 0x22)
  t234 = zext<?>(v8874)
  t235 = zext<?>(v8890)
  t236 = (v8661 & v8842)
  t237 = zext<?>(v8914)
  t238 = (v8915 << 0x22)
  t239 = (v8923 | v8899)
  t240 = (v8930 - v8819)
  t241 = (v8819 + v8836)
  t242 = (v8937 - v8836)
  t243 = (v8955 - v8836)
  t244 = (v8945 + v8965)
  t245 = (v8957 - v8965)
  t246 = (v8977 * v8987)
  t247 = (v9005 + v8969)
  t248 = concat(0x0, (((v5699 == 1) ? 0x1 : 0x0) & v5485))
  t249 = concat(0x0, (((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)))
  t250 = concat(0x0, ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))
  t251 = zext<?>(v9042)
  t252 = concat(0x0, ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0))))
  t253 = concat(extract<63:8>(v9056), (extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))))
  t254 = concat(0x0, (((~(v9068) & ~(v9072)) == 1) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v9056), ((extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))) & 0x7))
  t256 = zext<?>(v9091)
  t257 = concat(extract<63:8>(v9092), ((((~(v9068) & ~(v9072)) == 1) ? 0x1 : 0x0) - zext<?>(v9085)))
  t258 = zext<?>(v9119)
  t259 = concat(extract<63:8>(v9120), (extract<7:0>((v9094 * 0x8)) | ((extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))) & 0x7)))
  t260 = (0xfffffffffffc2c24 + (v9137 + v9139))
  t261 = concat(extract<63:8>(v9202), (((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0))
  t262 = concat(extract<63:8>(v9120), ((extract<7:0>((v9094 * 0x8)) | ((extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))) & 0x7)) & 0x3f))
  t263 = concat(extract<63:8>(v9202), ((((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0) << 0x6))
  t264 = concat(extract<63:8>(v9120), (((extract<7:0>((v9094 * 0x8)) | ((extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))) & 0x7)) & 0x3f) - ((((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0) << 0x6)))
  t265 = zext<?>(v9273)
  t266 = zext<?>(v9296)
  t267 = (v9294 - v9287)
  t268 = (v9299 + v9307)
  t269 = (v9352 * v9360)
  t270 = (v9374 * v9360)
  t271 = -(v9276)
  t272 = (v9408 * v9391)
  t273 = (v9276 + v9412)
  t274 = (v9297 - v9416)
  t275 = (v9438 - v9416)
  t276 = (v9440 - v9434)
  t277 = (v9456 + v9448)
  t278 = (v9416 + v9434)
  t279 = (v9434 + v9412)
  t280 = (v9482 - v9474)
  t281 = (v9466 + v9494)
  t282 = (v9484 - v9494)
  t283 = (v9506 * v8987)
  t284 = (v9514 + v9498)
  t285 = (v9550 - v9543)
  t286 = (v9552 + v9560)
  t287 = (v9391 * v9562)
  t288 = (v9543 + v9570)
  t289 = -(v9574)
  t290 = (v9584 + v9560)
  t291 = (v9562 - v9600)
  t292 = (v9604 - v9570)
  t293 = (v9612 * v8557)
  t294 = (v9600 + v9574)
  t295 = (v9632 + v9624)
  t296 = (v9634 + v9620)
  t297 = (v9663 - v9362)
  t298 = (v9671 + v9679)
  t299 = (v9309 - v9689)
  t300 = (v9697 - v9705)
  t301 = (v9711 * v8505)
  t302 = (v9736 - v9362)
  t303 = (v9744 - v9719)
  t304 = (v9752 - v9721)
  t305 = (v9768 + v9760)
  t306 = (v9362 + v9334)
  t307 = (v9778 + v9719)
  t308 = (v9786 + v9721)
  t309 = (v9802 + v9794)
  t310 = (v9841 * v9849)
  t311 = (v9878 * v9849)
  t312 = (v9915 * v8447)
  t313 = (v9929 - v9923)
  t314 = (v10000 - v9996)
  t315 = (v10010 + v10002)
  t316 = (v10012 * v10020)
  t317 = (v10022 + v9996)
  t318 = (v10026 + v9976)
  t319 = (v10046 + v10036)
  t320 = -(v10034)
  t321 = -(v10176)
  t322 = (v10186 + v10178)
  t323 = (v10178 - v10196)
  t324 = (v10208 + v10200)
  t325 = (v10200 - v10218)
  t326 = (v10230 + v10222)
  t327 = (v10232 * v10020)
  t328 = (v10222 - v10240)
  t329 = (v10244 + v10252)
  t330 = (v10266 + v10176)
  t331 = (v10274 + v10196)
  t332 = (v10282 + v10218)
  t333 = (v10290 + v10240)
  t334 = (v10314 + v10306)
  t335 = (v10316 + v9141)
  t336 = (v10498 * v10496)
  t337 = (v10504 >> 0x20)
  t338 = (v10513 >> 0x3c)
  t339 = (v10506 >> (zext<64>(extract<7:0>(v10515)) & 0x3f))
  t340 = (v10522 ^ v10500)
  t341 = (v10531 * v10496)
  t342 = (v10538 ^ v10492)
  t343 = (v10494 << 0x30)
  t344 = (v10549 | v10388)
  t345 = (v10563 * v10542)
  t346 = -(v10565)
  t347 = (v10581 * v10542)
  t348 = (v10587 ^ v10492)
  t349 = (v10589 ^ v10583)
  t350 = (v10603 * v10542)
  t351 = (v10609 - v10605)
  t352 = extract<63:56>(v2048)
  t353 = extract<55:48>(v2048)
  t354 = extract<47:40>(v2048)
  t355 = extract<39:32>(v2048)
  t356 = extract<31:24>(v2048)
  t357 = extract<23:16>(v2048)
  t358 = extract<15:8>(v2048)
  t359 = extract<63:56>(v2050)
  t360 = extract<55:48>(v2050)
  t361 = extract<47:40>(v2050)
  t362 = extract<39:32>(v2050)
  t363 = extract<31:24>(v2050)
  t364 = extract<23:16>(v2050)
  t365 = extract<15:8>(v2050)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2058)
  t374 = extract<55:48>(v2058)
  t375 = extract<47:40>(v2058)
  t376 = extract<39:32>(v2058)
  t377 = extract<31:24>(v2058)
  t378 = extract<23:16>(v2058)
  t379 = extract<15:8>(v2058)
  t380 = extract<63:56>(v2056)
  t381 = extract<55:48>(v2056)
  t382 = extract<47:40>(v2056)
  t383 = extract<39:32>(v2056)
  t384 = extract<31:24>(v2056)
  t385 = extract<23:16>(v2056)
  t386 = extract<15:8>(v2056)
  t387 = extract<63:56>(v2051)
  t388 = extract<55:48>(v2051)
  t389 = extract<47:40>(v2051)
  t390 = extract<39:32>(v2051)
  t391 = extract<31:24>(v2051)
  t392 = extract<23:16>(v2051)
  t393 = extract<15:8>(v2051)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2055)
  t402 = extract<55:48>(v2055)
  t403 = extract<47:40>(v2055)
  t404 = extract<39:32>(v2055)
  t405 = extract<31:24>(v2055)
  t406 = extract<23:16>(v2055)
  t407 = extract<15:8>(v2055)
  t408 = extract<63:56>(v2057)
  t409 = extract<55:48>(v2057)
  t410 = extract<47:40>(v2057)
  t411 = extract<39:32>(v2057)
  t412 = extract<31:24>(v2057)
  t413 = extract<23:16>(v2057)
  t414 = extract<15:8>(v2057)
  t415 = extract<63:56>(v2403)
  t416 = extract<55:48>(v2403)
  t417 = extract<47:40>(v2403)
  t418 = extract<39:32>(v2403)
  t419 = extract<31:24>(v2403)
  t420 = extract<23:16>(v2403)
  t421 = extract<15:8>(v2403)
  t422 = extract<63:56>(v2059)
  t423 = extract<55:48>(v2059)
  t424 = extract<47:40>(v2059)
  t425 = extract<39:32>(v2059)
  t426 = extract<31:24>(v2059)
  t427 = extract<23:16>(v2059)
  t428 = extract<15:8>(v2059)
  t429 = extract<63:56>(v2049)
  t430 = extract<55:48>(v2049)
  t431 = extract<47:40>(v2049)
  t432 = extract<39:32>(v2049)
  t433 = extract<31:24>(v2049)
  t434 = extract<23:16>(v2049)
  t435 = extract<15:8>(v2049)
  t436 = extract<63:56>(v4699)
  t437 = extract<55:48>(v4699)
  t438 = extract<47:40>(v4699)
  t439 = extract<39:32>(v4699)
  t440 = extract<31:24>(v4699)
  t441 = extract<23:16>(v4699)
  t442 = extract<15:8>(v4699)
  t443 = extract<63:56>(v4798)
  t444 = extract<55:48>(v4798)
  t445 = extract<47:40>(v4798)
  t446 = extract<39:32>(v4798)
  t447 = extract<31:24>(v4798)
  t448 = extract<23:16>(v4798)
  t449 = extract<15:8>(v4798)
  t450 = extract<63:56>(v4811)
  t451 = extract<55:48>(v4811)
  t452 = extract<47:40>(v4811)
  t453 = extract<39:32>(v4811)
  t454 = extract<31:24>(v4811)
  t455 = extract<23:16>(v4811)
  t456 = extract<15:8>(v4811)
  t457 = (extract<31:0>(v4853) + zext<?>(v4869))
  t458 = (v5000 - v5007)
  t459 = ((v5015 == 1) ? 0x1 : 0x0)
  t460 = (v5074 - v5081)
  t461 = ((v5089 == 1) ? 0x1 : 0x0)
  t462 = extract<31:0>(v5091)
  t463 = (v5146 - v5163)
  t464 = (((v5089 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0))
  t465 = zext<?>(v5188)
  t466 = extract<31:24>(v5189)
  t467 = extract<23:16>(v5189)
  t468 = extract<15:8>(v5189)
  t469 = (v5189 & extract<31:0>(v5175))
  t470 = extract<31:0>(v5239)
  t471 = extract<31:0>(v5476)
  t472 = ((v5474 == 1) ? 0x1 : 0x0)
  t473 = extract<63:56>(v5539)
  t474 = extract<55:48>(v5539)
  t475 = extract<47:40>(v5539)
  t476 = extract<39:32>(v5539)
  t477 = extract<31:24>(v5539)
  t478 = extract<23:16>(v5539)
  t479 = extract<15:8>(v5539)
  t480 = extract<63:56>(v5552)
  t481 = extract<55:48>(v5552)
  t482 = extract<47:40>(v5552)
  t483 = extract<39:32>(v5552)
  t484 = extract<31:24>(v5552)
  t485 = extract<23:16>(v5552)
  t486 = extract<15:8>(v5552)
  t487 = extract<63:56>(v5578)
  t488 = extract<55:48>(v5578)
  t489 = extract<47:40>(v5578)
  t490 = extract<39:32>(v5578)
  t491 = extract<31:24>(v5578)
  t492 = extract<23:16>(v5578)
  t493 = extract<15:8>(v5578)
  t494 = extract<63:56>(v5591)
  t495 = extract<55:48>(v5591)
  t496 = extract<47:40>(v5591)
  t497 = extract<39:32>(v5591)
  t498 = extract<31:24>(v5591)
  t499 = extract<23:16>(v5591)
  t500 = extract<15:8>(v5591)
  t501 = extract<63:56>(v5604)
  t502 = extract<55:48>(v5604)
  t503 = extract<47:40>(v5604)
  t504 = extract<39:32>(v5604)
  t505 = extract<31:24>(v5604)
  t506 = extract<23:16>(v5604)
  t507 = extract<15:8>(v5604)
  t508 = extract<63:56>(v5617)
  t509 = extract<55:48>(v5617)
  t510 = extract<47:40>(v5617)
  t511 = extract<39:32>(v5617)
  t512 = extract<31:24>(v5617)
  t513 = extract<23:16>(v5617)
  t514 = extract<15:8>(v5617)
  t515 = extract<63:56>(v5630)
  t516 = extract<55:48>(v5630)
  t517 = extract<47:40>(v5630)
  t518 = extract<39:32>(v5630)
  t519 = extract<31:24>(v5630)
  t520 = extract<23:16>(v5630)
  t521 = extract<15:8>(v5630)
  t522 = extract<63:56>(v5643)
  t523 = extract<55:48>(v5643)
  t524 = extract<47:40>(v5643)
  t525 = extract<39:32>(v5643)
  t526 = extract<31:24>(v5643)
  t527 = extract<23:16>(v5643)
  t528 = extract<15:8>(v5643)
  t529 = (v5684 - v5691)
  t530 = (v5478 & extract<31:0>(v5797))
  t531 = (v5812 | v5199)
  t532 = extract<63:56>(v5828)
  t533 = extract<55:48>(v5828)
  t534 = extract<47:40>(v5828)
  t535 = extract<39:32>(v5828)
  t536 = extract<31:24>(v5820)
  t537 = extract<23:16>(v5820)
  t538 = extract<15:8>(v5820)
  t539 = extract<63:56>(v5917)
  t540 = extract<55:48>(v5917)
  t541 = extract<47:40>(v5917)
  t542 = extract<39:32>(v5917)
  t543 = extract<31:24>(v5917)
  t544 = extract<23:16>(v5917)
  t545 = extract<15:8>(v5917)
  t546 = extract<63:56>(v6317)
  t547 = extract<55:48>(v6317)
  t548 = extract<47:40>(v6317)
  t549 = extract<39:32>(v6317)
  t550 = extract<31:24>(v6317)
  t551 = extract<23:16>(v6317)
  t552 = extract<15:8>(v6317)
  t553 = extract<63:56>(v6392)
  t554 = extract<55:48>(v6392)
  t555 = extract<47:40>(v6392)
  t556 = extract<39:32>(v6392)
  t557 = extract<31:24>(v6392)
  t558 = extract<23:16>(v6392)
  t559 = extract<15:8>(v6392)
  t560 = (v7667 - v7674)
  t561 = (((v7603 == 1) ? 0x1 : 0x0) & 0x1)
  t562 = zext<?>(v7693)
  t563 = (extract<31:0>(v7691) & v7694)
  t564 = extract<63:56>(v7754)
  t565 = extract<55:48>(v7754)
  t566 = extract<47:40>(v7754)
  t567 = extract<39:32>(v7754)
  t568 = extract<31:24>(v7754)
  t569 = extract<23:16>(v7754)
  t570 = extract<15:8>(v7754)
  t571 = extract<63:56>(v7904)
  t572 = extract<55:48>(v7904)
  t573 = extract<47:40>(v7904)
  t574 = extract<39:32>(v7904)
  t575 = extract<31:24>(v7904)
  t576 = extract<23:16>(v7904)
  t577 = extract<15:8>(v7904)
  t578 = (v5188 & v5185)
  t579 = zext<?>(v7973)
  t580 = (0x34 & extract<31:0>(v8408))
  t581 = (v8417 & 0x1)
  t582 = extract<63:56>(v7840)
  t583 = extract<55:48>(v7840)
  t584 = extract<47:40>(v7840)
  t585 = extract<39:32>(v7840)
  t586 = extract<31:24>(v7697)
  t587 = extract<23:16>(v7697)
  t588 = extract<15:8>(v7697)
  t589 = (v8425 | v7697)
  t590 = extract<63:56>(v8447)
  t591 = extract<55:48>(v8447)
  t592 = extract<47:40>(v8447)
  t593 = extract<39:32>(v8447)
  t594 = extract<31:24>(v8446)
  t595 = extract<23:16>(v8446)
  t596 = extract<15:8>(v8446)
  t597 = extract<63:56>(v8505)
  t598 = extract<55:48>(v8505)
  t599 = extract<47:40>(v8505)
  t600 = extract<39:32>(v8505)
  t601 = extract<31:24>(v8505)
  t602 = extract<23:16>(v8505)
  t603 = extract<15:8>(v8505)
  t604 = extract<63:56>(v8557)
  t605 = extract<55:48>(v8557)
  t606 = extract<47:40>(v8557)
  t607 = extract<39:32>(v8557)
  t608 = extract<31:24>(v8557)
  t609 = extract<23:16>(v8557)
  t610 = extract<15:8>(v8557)
  t611 = extract<63:56>(v8590)
  t612 = extract<55:48>(v8590)
  t613 = extract<47:40>(v8590)
  t614 = extract<39:32>(v8590)
  t615 = extract<31:24>(v8590)
  t616 = extract<23:16>(v8590)
  t617 = extract<15:8>(v8590)
  t618 = extract<63:56>(v8577)
  t619 = extract<55:48>(v8577)
  t620 = extract<47:40>(v8577)
  t621 = extract<39:32>(v8577)
  t622 = extract<31:24>(v8577)
  t623 = extract<23:16>(v8577)
  t624 = extract<15:8>(v8577)
  t625 = extract<63:56>(v8683)
  t626 = extract<55:48>(v8683)
  t627 = extract<47:40>(v8683)
  t628 = extract<39:32>(v8683)
  t629 = extract<31:24>(v8683)
  t630 = extract<23:16>(v8683)
  t631 = extract<15:8>(v8683)
  t632 = extract<31:0>(v8733)
  t633 = (extract<31:0>(v8733) + zext<?>(v8752))
  t634 = (v8715 - v8769)
  t635 = (v8758 - (v8742 + zext<?>(v8778)))
  t636 = extract<31:0>(v8865)
  t637 = (extract<31:0>(v8865) + zext<?>(v8884))
  t638 = (v8851 - v8899)
  t639 = (v8890 - (v8874 + zext<?>(v8908)))
  t640 = extract<63:56>(v8987)
  t641 = extract<55:48>(v8987)
  t642 = extract<47:40>(v8987)
  t643 = extract<39:32>(v8987)
  t644 = extract<31:0>((v9035 + v9019))
  t645 = (((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)) - extract<7:0>((v9035 + v9019)))
  t646 = (extract<7:0>((v9035 + v9019)) - ((extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))) & 0x7))
  t647 = extract<31:0>(v9074)
  t648 = extract<31:0>((v9094 * 0x8))
  t649 = (((((~(v9068) & ~(v9072)) == 1) ? 0x1 : 0x0) - zext<?>(v9085)) - (((~(v9068) & ~(v9072)) == 1) ? 0x1 : 0x0))
  t650 = extract<63:56>(v9141)
  t651 = extract<55:48>(v9141)
  t652 = extract<47:40>(v9141)
  t653 = extract<39:32>(v9141)
  t654 = extract<31:24>(v9141)
  t655 = extract<23:16>(v9141)
  t656 = extract<15:8>(v9141)
  t657 = extract<63:56>(v8363)
  t658 = extract<55:48>(v8363)
  t659 = extract<47:40>(v8363)
  t660 = extract<39:32>(v8363)
  t661 = extract<31:24>(v8363)
  t662 = extract<23:16>(v8363)
  t663 = extract<15:8>(v8363)
  t664 = extract<63:56>(v8485)
  t665 = extract<55:48>(v8485)
  t666 = extract<47:40>(v8485)
  t667 = extract<39:32>(v8485)
  t668 = extract<31:24>(v8485)
  t669 = extract<23:16>(v8485)
  t670 = extract<15:8>(v8485)
  t671 = extract<63:56>(v9189)
  t672 = extract<55:48>(v9189)
  t673 = extract<47:40>(v9189)
  t674 = extract<39:32>(v9189)
  t675 = extract<31:24>(v9189)
  t676 = extract<23:16>(v9189)
  t677 = extract<15:8>(v9189)
  t678 = extract<63:56>(v9202)
  t679 = extract<55:48>(v9202)
  t680 = extract<47:40>(v9202)
  t681 = extract<39:32>(v9202)
  t682 = extract<31:24>(v9202)
  t683 = extract<23:16>(v9202)
  t684 = extract<15:8>(v9202)
  t685 = extract<63:56>(v8638)
  t686 = extract<55:48>(v8638)
  t687 = extract<47:40>(v8638)
  t688 = extract<39:32>(v8638)
  t689 = extract<31:24>(v8638)
  t690 = extract<23:16>(v8638)
  t691 = extract<15:8>(v8638)
  t692 = extract<63:56>(v9009)
  t693 = extract<55:48>(v9009)
  t694 = extract<47:40>(v9009)
  t695 = extract<39:32>(v9009)
  t696 = extract<31:24>(v9009)
  t697 = extract<23:16>(v9009)
  t698 = extract<15:8>(v9009)
  t699 = (((extract<7:0>((v9094 * 0x8)) | ((extract<7:0>((v9035 + v9019)) - ((((v5699 == 1) ? 0x1 : 0x0) & v5485) & ((((v5171 == 1) ? 0x1 : 0x0) & ((v5015 == 1) ? 0x1 : 0x0)) & ((v5089 == 1) ? 0x1 : 0x0)))) & 0x7)) & 0x3f) - ((((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0) << 0x6))
  t700 = zext<?>(v9272)
  t701 = extract<31:0>(v9294)
  t702 = extract<63:56>(v9376)
  t703 = extract<55:48>(v9376)
  t704 = extract<47:40>(v9376)
  t705 = extract<39:32>(v9376)
  t706 = extract<31:24>(v9376)
  t707 = extract<23:16>(v9376)
  t708 = extract<15:8>(v9376)
  t709 = extract<63:56>(v9518)
  t710 = extract<55:48>(v9518)
  t711 = extract<47:40>(v9518)
  t712 = extract<39:32>(v9518)
  t713 = extract<31:24>(v9518)
  t714 = extract<23:16>(v9518)
  t715 = extract<15:8>(v9518)
  t716 = extract<63:56>(v9642)
  t717 = extract<55:48>(v9642)
  t718 = extract<47:40>(v9642)
  t719 = extract<39:32>(v9642)
  t720 = extract<31:24>(v9642)
  t721 = extract<23:16>(v9642)
  t722 = extract<15:8>(v9642)
  t723 = extract<63:56>(v9818)
  t724 = extract<55:48>(v9818)
  t725 = extract<47:40>(v9818)
  t726 = extract<39:32>(v9818)
  t727 = extract<31:24>(v9818)
  t728 = extract<23:16>(v9818)
  t729 = extract<15:8>(v9818)
  t730 = extract<63:56>(v9855)
  t731 = extract<55:48>(v9855)
  t732 = extract<47:40>(v9855)
  t733 = extract<39:32>(v9855)
  t734 = extract<31:24>(v9855)
  t735 = extract<23:16>(v9855)
  t736 = extract<15:8>(v9855)
  t737 = extract<63:56>(v9890)
  t738 = extract<55:48>(v9890)
  t739 = extract<47:40>(v9890)
  t740 = extract<39:32>(v9890)
  t741 = extract<31:24>(v9890)
  t742 = extract<23:16>(v9890)
  t743 = extract<15:8>(v9890)
  t744 = extract<63:56>(v9957)
  t745 = extract<55:48>(v9957)
  t746 = extract<47:40>(v9957)
  t747 = extract<39:32>(v9957)
  t748 = extract<31:24>(v9957)
  t749 = extract<23:16>(v9957)
  t750 = extract<15:8>(v9957)
  t751 = extract<63:56>(v10068)
  t752 = extract<55:48>(v10068)
  t753 = extract<47:40>(v10068)
  t754 = extract<39:32>(v10068)
  t755 = extract<31:24>(v10068)
  t756 = extract<23:16>(v10068)
  t757 = extract<15:8>(v10068)
  t758 = extract<63:56>(v10370)
  t759 = extract<55:48>(v10370)
  t760 = extract<47:40>(v10370)
  t761 = extract<39:32>(v10370)
  t762 = extract<31:24>(v10370)
  t763 = extract<23:16>(v10370)
  t764 = extract<15:8>(v10370)
  t765 = extract<63:56>(v10378)
  t766 = extract<55:48>(v10378)
  t767 = extract<47:40>(v10378)
  t768 = extract<39:32>(v10378)
  t769 = extract<31:24>(v10378)
  t770 = extract<23:16>(v10378)
  t771 = extract<15:8>(v10378)
  t772 = extract<63:56>(v10410)
  t773 = extract<55:48>(v10410)
  t774 = extract<47:40>(v10410)
  t775 = extract<39:32>(v10410)
  t776 = extract<31:24>(v10410)
  t777 = extract<23:16>(v10410)
  t778 = extract<15:8>(v10410)
  t779 = extract<63:56>(v10408)
  t780 = extract<55:48>(v10408)
  t781 = extract<47:40>(v10408)
  t782 = extract<39:32>(v10408)
  t783 = extract<31:24>(v10408)
  t784 = extract<23:16>(v10408)
  t785 = extract<15:8>(v10408)
  t786 = extract<7:0>(v10556)
  t787 = (0x2 * extract<7:0>(v10556))
  t788 = (0x3 * extract<7:0>(v10556))
  t789 = (0x4 * extract<7:0>(v10556))
  t790 = (0x5 * extract<7:0>(v10556))
  t791 = (0x6 * extract<7:0>(v10556))
  t792 = (0x7 * extract<7:0>(v10556))
  t793 = (0x8 * extract<7:0>(v10556))
  t794 = (0x9 * extract<7:0>(v10556))
  t795 = (0xa * extract<7:0>(v10556))
  t796 = (0xb * extract<7:0>(v10556))
  t797 = (0xc * extract<7:0>(v10556))
  t798 = (0xd * extract<7:0>(v10556))
  t799 = (0xe * extract<7:0>(v10556))
  t800 = (0xf * extract<7:0>(v10556))
  t801 = (0x10 * extract<7:0>(v10556))
  t802 = (0x11 * extract<7:0>(v10556))
  t803 = (0x12 * extract<7:0>(v10556))
  t804 = (0x13 * extract<7:0>(v10556))
  t805 = (0x14 * extract<7:0>(v10556))
  t806 = (0x15 * extract<7:0>(v10556))
  t807 = (0x16 * extract<7:0>(v10556))
  t808 = (0x17 * extract<7:0>(v10556))
  t809 = (0x18 * extract<7:0>(v10556))
  t810 = (0x19 * extract<7:0>(v10556))
  t811 = (0x1a * extract<7:0>(v10556))
  t812 = (0x1b * extract<7:0>(v10556))
  t813 = (0x1c * extract<7:0>(v10556))
  t814 = (0x1d * extract<7:0>(v10556))
  t815 = (0x1e * extract<7:0>(v10556))
  t816 = (0x1f * extract<7:0>(v10556))
  t817 = (0x20 * extract<7:0>(v10556))
  t818 = (0x21 * extract<7:0>(v10556))
  t819 = (0x22 * extract<7:0>(v10556))
  t820 = (0x23 * extract<7:0>(v10556))
  t821 = (0x24 * extract<7:0>(v10556))
  t822 = (0x25 * extract<7:0>(v10556))
  t823 = (0x26 * extract<7:0>(v10556))
  t824 = (0x27 * extract<7:0>(v10556))
  t825 = (0x28 * extract<7:0>(v10556))
  t826 = (0x29 * extract<7:0>(v10556))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141389865: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ea440c: mov rbp, rsp
    rbp = v2770;

    // 0x140ea4416: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140ea441e: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140ea4461: mov r8, rdx
    r8 = v2792;

    // 0x140ea447f: imul r13, rcx
    r13 = v2893;

    // 0x140ea44dc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140ea44e9: mov rcx, r9
    rcx = v3008;

    // 0x140ea44ef: mov r8, r9
    r8 = v3008;

    // 0x140ea44f2: mov r10, r9
    r10 = v3008;

    // 0x140ea4519: mov rbx, r9
    rbx = v3058;

    // 0x140ea4520: add r9, rsi
    r9 = v3056;

    // 0x140ea452a: mov r8, rsi
    r8 = v3079;

    // 0x140ea453c: add r10, rsi
    r10 = v3085;

    // 0x140ea453f: add r10, r9
    r10 = v3071;

    // 0x140ea454d: add r8, rcx
    r8 = v3119;

    // 0x140ea4554: add rbx, r8
    rbx = v3130;

    // 0x140ea455b: mov r9, r8
    r9 = v3130;

    // 0x140ea457e: mov rcx, r8
    rcx = v3207;

    // 0x140ea459a: mov r14, r9
    r14 = v3235;

    // 0x140ea459d: xor r14, r10
    r14 = v3237;

    // 0x140ea45a4: mov rcx, r14
    rcx = v3248;

    // 0x140ea45ab: mov rbx, r14
    rbx = v3248;

    // 0x140ea45c6: mov r15, r9
    r15 = v3235;

    // 0x140ea45c9: xor r15, r14
    r15 = v3288;

    // 0x140ea45d0: mov rcx, r15
    rcx = v3299;

    // 0x140ea45d7: mov r10, r15
    r10 = v3299;

    // 0x140ea45f5: mov r15, r9
    r15 = v3235;

    // 0x140ea45f8: xor r15, r14
    r15 = v3346;

    // 0x140ea45ff: mov rcx, r15
    rcx = v3357;

    // 0x140ea4606: mov rdx, r12
    rdx = v2673;

    // 0x140ea4610: mov r12, r15
    r12 = v3357;

    // 0x140ea465c: xor r9, rbx
    r9 = v3460;

    // 0x140ea4663: mov rcx, r9
    rcx = v3469;

    // 0x140ea466a: mov r14, r9
    r14 = v3469;

    // 0x140ea46cb: mov r14, r10
    r14 = v3576;

    // 0x140ea46e2: mov r12, qword ptr [rdx + 0xc0]
    r12 = v2390;

    // 0x140ea471b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3145;

    // 0x140ea471f: mov r9, rdx
    r9 = v3669;

    // 0x140ea4725: lea r10, [rcx + rdx]
    r10 = v3633;

    // 0x140ea4746: mov rbx, rsi
    rbx = v3719;

    // 0x140ea4750: mov rcx, rbx
    rcx = v3737;

    // 0x140ea4757: mov r9, rbx
    r9 = v3737;

    // 0x140ea4772: mov r14, rsi
    r14 = v3719;

    // 0x140ea477c: mov rcx, r14
    rcx = v3788;

    // 0x140ea4783: mov r10, r14
    r10 = v3788;

    // 0x140ea47a1: mov r14, rsi
    r14 = v3719;

    // 0x140ea47ab: mov rcx, r14
    rcx = v3846;

    // 0x140ea47b2: mov r15, r14
    r15 = v3846;

    // 0x140ea47ff: mov rcx, rsi
    rcx = v3943;

    // 0x140ea4806: mov rbx, rsi
    rbx = v3943;

    // 0x140ea4855: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2989;

    // 0x140ea485d: add rax, rdx
    rax = v4060;

    // 0x140ea48a2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2936;

    // 0x140ea48a6: imul rdx, rsi
    rdx = v4132;

    // 0x140ea48d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2792;

    // 0x140ea48d7: mov rax, rcx
    rax = v4201;

    // 0x140ea48da: mov r8, rcx
    r8 = v4201;

    // 0x140ea48f3: mov r9, rsi
    r9 = v4150;

    // 0x140ea48f9: imul rcx, rax
    rcx = v4223;

    // 0x140ea4900: mov rsi, rdx
    rsi = v4199;

    // 0x140ea491a: mov rcx, r8
    rcx = v4211;

    // 0x140ea492d: imul rdx, rax
    rdx = v4298;

    // 0x140ea494b: mov rcx, r8
    rcx = v4211;

    // 0x140ea495e: imul rdx, rax
    rdx = v4358;

    // 0x140ea4975: mov rcx, r8
    rcx = v4211;

    // 0x140ea4988: imul rdx, rax
    rdx = v4407;

    // 0x140ea499f: mov rcx, r8
    rcx = v4211;

    // 0x140ea49b6: imul rdx, rax
    rdx = v4467;

    // 0x140ea49cd: mov rcx, r8
    rcx = v4211;

    // 0x140ea49e0: imul rdx, rax
    rdx = v4516;

    // 0x140ea4a2e: mov rcx, rdi
    rcx = v2794;

    // 0x140ea4a6c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3008;

    // 0x140ea4a73: mov rcx, rdx
    rcx = v4686;

    // 0x140ea4a79: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2673;

    // 0x140ea4a80: mov r10, qword ptr [r11 + 0x120]
    r10 = v2057;

    // 0x140ea4a8e: and rax, r10
    rax = t1;

    // 0x140ea4a95: mov rcx, rdx
    rcx = v4686;

    // 0x140ea4aa0: shr r10, 0x29
    r10 = t2;

    // 0x140ea4aaf: add r10, rax
    r10 = v4719;

    // 0x140ea4ab9: mov rax, qword ptr [rbp - 0x10]
    rax = v4074;

    // 0x140ea4abd: imul rax, r9
    rax = v4781;

    // 0x140ea4ac5: mov rax, qword ptr [r11 + 0xf8]
    rax = v2053;

    // 0x140ea4ad3: xor rsi, rax
    rsi = t3;

    // 0x140ea4add: imul rsi, rdi
    rsi = t4;

    // 0x140ea4aeb: mov rax, r10
    rax = v4762;

    // 0x140ea4af1: lea rcx, [rsi + r10]
    rcx = v4829;

    // 0x140ea4af5: and rcx, rdx
    rcx = t5;

    // 0x140ea4af8: shr rsi, 0x2a
    rsi = t6;

    // 0x140ea4b03: adc esi, r10d
    rsi = t7;

    // 0x140ea4b06: shl rsi, 0x2a
    rsi = t8;

    // 0x140ea4b0a: or rsi, rcx
    rsi = t9;

    // 0x140ea4b17: mov rdx, rsi
    rdx = v4891;

    // 0x140ea4b1a: xor rdx, r9
    rdx = t10;

    // 0x140ea4b1d: imul rdx, r9
    rdx = t11;

    // 0x140ea4b21: mov rcx, rdx
    rcx = v4909;

    // 0x140ea4b24: shr rcx, 0x3c
    rcx = t12;

    // 0x140ea4b28: mov rax, rdx
    rax = v4909;

    // 0x140ea4b2b: shr rax, 0x20
    rax = t13;

    // 0x140ea4b2f: shr rax, cl
    rax = t14;

    // 0x140ea4b32: xor rax, rdx
    rax = t15;

    // 0x140ea4b3f: mov r12, rsi
    r12 = v4891;

    // 0x140ea4b42: xor r12, r8
    r12 = t16;

    // 0x140ea4b45: imul r12, r8
    r12 = t17;

    // 0x140ea4b49: mov rcx, r12
    rcx = v4956;

    // 0x140ea4b4c: shr rcx, 0x3c
    rcx = t18;

    // 0x140ea4b50: mov rdx, r12
    rdx = v4956;

    // 0x140ea4b53: shr rdx, 0x20
    rdx = t19;

    // 0x140ea4b57: shr rdx, cl
    rdx = t20;

    // 0x140ea4b5a: imul rax, r9
    rax = t21;

    // 0x140ea4b5e: xor rdx, r12
    rdx = t22;

    // 0x140ea4b61: imul rdx, r8
    rdx = t23;

    // 0x140ea4b65: xor rax, rdx
    rax = t24;

    // 0x140ea4b75: sete r12b
    r12 = t25;

    // 0x140ea4b87: mov r8, rsi
    r8 = v4891;

    // 0x140ea4b8a: xor r8, rax
    r8 = t26;

    // 0x140ea4b8d: imul r8, rax
    r8 = t27;

    // 0x140ea4b91: mov rcx, r8
    rcx = v5034;

    // 0x140ea4b94: shr rcx, 0x3c
    rcx = t28;

    // 0x140ea4b98: mov r9, r8
    r9 = v5034;

    // 0x140ea4b9b: shr r9, 0x20
    r9 = t29;

    // 0x140ea4b9f: shr r9, cl
    r9 = t30;

    // 0x140ea4ba2: xor r9, r8
    r9 = t31;

    // 0x140ea4ba5: imul r9, rax
    r9 = t32;

    // 0x140ea4ba9: xor r9, rdx
    r9 = t33;

    // 0x140ea4bb9: sete r9b
    r9 = t34;

    // 0x140ea4bcb: xor rsi, rax
    rsi = t35;

    // 0x140ea4bce: imul rsi, rax
    rsi = t36;

    // 0x140ea4bd2: mov rcx, rsi
    rcx = v5106;

    // 0x140ea4bd5: shr rcx, 0x3c
    rcx = t37;

    // 0x140ea4bd9: mov r8, rsi
    r8 = v5106;

    // 0x140ea4bdc: shr r8, 0x20
    r8 = t38;

    // 0x140ea4be0: shr r8, cl
    r8 = t39;

    // 0x140ea4be3: xor r8, rsi
    r8 = t40;

    // 0x140ea4be6: imul r8, rax
    r8 = t41;

    // 0x140ea4bea: xor r8, rdx
    r8 = t42;

    // 0x140ea4bed: mov eax, r9d
    rax = t43;

    // 0x140ea4bf0: and al, r12b
    rax = t44;

    // 0x140ea4c05: sete cl
    rcx = t45;

    // 0x140ea4c0f: movzx r12d, al
    r12 = t46;

    // 0x140ea4c1a: and r12d, ecx
    r12 = t47;

    // 0x140ea4c1d: imul rdi, qword ptr [rbp - 0x110]
    rdi = t48;

    // 0x140ea4c25: mov rax, rdi
    rax = v5207;

    // 0x140ea4c32: and rax, rdx
    rax = t49;

    // 0x140ea4c35: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4762;

    // 0x140ea4c3c: add rcx, rdi
    rcx = v5207;

    // 0x140ea4c3f: and rcx, rdx
    rcx = t50;

    // 0x140ea4c42: shr rdi, 0x2a
    rdi = t51;

    // 0x140ea4c49: adc edi, r10d
    rdi = t52;

    // 0x140ea4c4c: shl rdi, 0x2a
    rdi = t53;

    // 0x140ea4c50: or rdi, rcx
    rdi = t54;

    // 0x140ea4c5d: mov rsi, rdi
    rsi = v5270;

    // 0x140ea4c60: xor rsi, rdx
    rsi = t55;

    // 0x140ea4c63: imul rsi, rdx
    rsi = t56;

    // 0x140ea4c67: mov rcx, rsi
    rcx = v5288;

    // 0x140ea4c6a: shr rcx, 0x3c
    rcx = t57;

    // 0x140ea4c6e: mov rax, rsi
    rax = v5288;

    // 0x140ea4c71: shr rax, 0x20
    rax = t58;

    // 0x140ea4c75: shr rax, cl
    rax = t59;

    // 0x140ea4c78: xor rax, rsi
    rax = t60;

    // 0x140ea4c7b: imul rax, rdx
    rax = t61;

    // 0x140ea4c89: mov r8, rdi
    r8 = v5270;

    // 0x140ea4c8c: xor r8, rsi
    r8 = t62;

    // 0x140ea4c8f: imul r8, rsi
    r8 = t63;

    // 0x140ea4c93: mov rcx, r8
    rcx = v5339;

    // 0x140ea4c96: shr rcx, 0x3c
    rcx = t64;

    // 0x140ea4c9a: mov rdx, r8
    rdx = v5339;

    // 0x140ea4c9d: shr rdx, 0x20
    rdx = t65;

    // 0x140ea4ca1: shr rdx, cl
    rdx = t66;

    // 0x140ea4ca4: xor rdx, r8
    rdx = t67;

    // 0x140ea4ca7: imul rdx, rsi
    rdx = t68;

    // 0x140ea4cab: xor rax, rdx
    rax = t69;

    // 0x140ea4cb8: xor rsi, rax
    rsi = t70;

    // 0x140ea4cc5: mov r8, rdi
    r8 = v5270;

    // 0x140ea4cc8: xor r8, rax
    r8 = t71;

    // 0x140ea4ccb: imul r8, rax
    r8 = t72;

    // 0x140ea4ccf: mov rcx, r8
    rcx = v5406;

    // 0x140ea4cd2: shr rcx, 0x3c
    rcx = t73;

    // 0x140ea4cd6: mov r9, r8
    r9 = v5406;

    // 0x140ea4cd9: shr r9, 0x20
    r9 = t74;

    // 0x140ea4cdd: shr r9, cl
    r9 = t75;

    // 0x140ea4ce0: xor r9, r8
    r9 = t76;

    // 0x140ea4ce3: imul r9, rax
    r9 = t77;

    // 0x140ea4ce7: xor r9, rdx
    r9 = t78;

    // 0x140ea4cf4: xor rax, r9
    rax = t79;

    // 0x140ea4cf9: or rax, rsi
    rax = t80;

    // 0x140ea4cfc: sete cl
    rcx = t81;

    // 0x140ea4cff: mov r9d, ecx
    r9 = t82;

    // 0x140ea4d12: xor rdi, rax
    rdi = t83;

    // 0x140ea4d15: imul rdi, rax
    rdi = t84;

    // 0x140ea4d19: mov rcx, rdi
    rcx = v5497;

    // 0x140ea4d1c: shr rcx, 0x3c
    rcx = t85;

    // 0x140ea4d20: mov rsi, rdi
    rsi = v5497;

    // 0x140ea4d23: shr rsi, 0x20
    rsi = t86;

    // 0x140ea4d27: shr rsi, cl
    rsi = t87;

    // 0x140ea4d2a: mov r8, qword ptr [r11]
    r8 = v2710;

    // 0x140ea4d34: mov r8, qword ptr [r11 + 8]
    r8 = v2048;

    // 0x140ea4d3f: mov r8, qword ptr [r11 + 0x30]
    r8 = v2050;

    // 0x140ea4d55: mov r8, qword ptr [r11 + 0x50]
    r8 = v2054;

    // 0x140ea4d5d: mov r8, qword ptr [r11 + 0x88]
    r8 = v2058;

    // 0x140ea4d6b: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x140ea4d79: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x140ea4d87: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x140ea4d95: mov r8, qword ptr [r11 + 0x170]
    r8 = v2049;

    // 0x140ea4da3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4783;

    // 0x140ea4da7: mov r8, qword ptr [rbp - 0x60]
    r8 = v4156;

    // 0x140ea4dab: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4177;

    // 0x140ea4db6: xor rsi, rdi
    rsi = t88;

    // 0x140ea4db9: imul rsi, rax
    rsi = t89;

    // 0x140ea4dbd: xor rsi, rdx
    rsi = t90;

    // 0x140ea4dd7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4258;

    // 0x140ea4df3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4318;

    // 0x140ea4e5b: sete cl
    rcx = t91;

    // 0x140ea4e65: mov eax, r9d
    rax = t82;

    // 0x140ea4e68: and eax, ecx
    rax = t92;

    // 0x140ea4e6a: or eax, r12d
    rax = t93;

    // 0x140ea4e6d: mov rsi, rax
    rsi = v5821;

    // 0x140ea4e7a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x140ea4e98: mov rcx, rdi
    rcx = v5832;

    // 0x140ea4eab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2960;

    // 0x140ea4ebb: imul r11, rsi
    r11 = t94;

    // 0x140ea4ebf: sub r15, r11
    r15 = t95;

    // 0x140ea4ec2: add r11, rdx
    r11 = t96;

    // 0x140ea4ec5: mov r8, qword ptr [rbp - 0x20]
    r8 = v4606;

    // 0x140ea4ec9: imul r8, rsi
    r8 = t97;

    // 0x140ea4ede: mov r9, rcx
    r9 = v5853;

    // 0x140ea4ee8: sub rdx, r11
    rdx = t98;

    // 0x140ea4eeb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2792;

    // 0x140ea4eef: add r11, rsi
    r11 = t99;

    // 0x140ea4ef2: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3606;

    // 0x140ea4efc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4546;

    // 0x140ea4f00: lea rdi, [rcx + r8]
    rdi = t100;

    // 0x140ea4f04: mov r8, rsi
    r8 = v5982;

    // 0x140ea4f07: sub r8, rdi
    r8 = t101;

    // 0x140ea4f0a: add rax, r8
    rax = t102;

    // 0x140ea4f1a: mov r14, qword ptr [rbp - 0x50]
    r14 = v4577;

    // 0x140ea4f1e: mov r9, r14
    r9 = v6021;

    // 0x140ea4f31: sub r8, rdi
    r8 = t103;

    // 0x140ea4f34: mov r13, qword ptr [rbp - 0x40]
    r13 = v4024;

    // 0x140ea4f46: add rdi, r10
    rdi = v6057;

    // 0x140ea4f49: mov r12, qword ptr [rbp - 0x58]
    r12 = v2827;

    // 0x140ea4f4d: imul rax, r12
    rax = v6004;

    // 0x140ea4f51: sub r8, rax
    r8 = t104;

    // 0x140ea4f54: add rdi, r8
    rdi = t105;

    // 0x140ea4f5a: add rcx, qword ptr [rbp - 0x20]
    rcx = t106;

    // 0x140ea4f5e: add rcx, rax
    rcx = t107;

    // 0x140ea4f61: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2936;

    // 0x140ea4f65: imul rdi, rbx
    rdi = v6081;

    // 0x140ea4f69: add rcx, rdi
    rcx = t108;

    // 0x140ea4f88: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x140ea4f8f: mov rax, r14
    rax = v6021;

    // 0x140ea4fbc: imul r8, qword ptr [rbp - 0x10]
    r8 = t109;

    // 0x140ea4fc1: lea rax, [rcx + r8]
    rax = t110;

    // 0x140ea4fc5: sub rsi, rax
    rsi = t111;

    // 0x140ea4fc8: add r9, rsi
    r9 = t112;

    // 0x140ea4fe8: sub rsi, rax
    rsi = t113;

    // 0x140ea4feb: mov rdi, r13
    rdi = v6051;

    // 0x140ea4ffc: add rax, r10
    rax = v6255;

    // 0x140ea4fff: mov r14, r12
    r14 = v6067;

    // 0x140ea5002: imul r9, r12
    r9 = v6206;

    // 0x140ea5006: sub rsi, r9
    rsi = t114;

    // 0x140ea5009: add rax, rsi
    rax = t115;

    // 0x140ea500c: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3606;

    // 0x140ea5016: add rcx, r8
    rcx = t116;

    // 0x140ea5019: add rcx, r9
    rcx = t117;

    // 0x140ea501c: imul rax, rbx
    rax = v6279;

    // 0x140ea5020: add rcx, rax
    rcx = t118;

    // 0x140ea503c: add rdx, rax
    rdx = v5962;

    // 0x140ea503f: imul r15, r12
    r15 = v5899;

    // 0x140ea5043: sub rdx, r15
    rdx = t119;

    // 0x140ea5050: add rax, rdx
    rax = t120;

    // 0x140ea5053: add r11, r15
    r11 = t121;

    // 0x140ea5056: imul rax, rbx
    rax = v6372;

    // 0x140ea505a: add r11, rax
    r11 = t122;

    // 0x140ea506b: mov r11, qword ptr [rbp - 0x38]
    r11 = v2794;

    // 0x140ea509f: imul rdx, rbx
    rdx = v6441;

    // 0x140ea50b7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6129;

    // 0x140ea50bb: mov rsi, rbx
    rsi = v6492;

    // 0x140ea50be: xor rsi, rax
    rsi = v6490;

    // 0x140ea50c5: mov rcx, rsi
    rcx = v6503;

    // 0x140ea50cc: mov rdx, rsi
    rdx = v6503;

    // 0x140ea50e3: mov r9, rbx
    r9 = v6492;

    // 0x140ea50e6: xor r9, r8
    r9 = v6539;

    // 0x140ea50ed: mov rcx, r9
    rcx = v6550;

    // 0x140ea50f4: mov rsi, r9
    rsi = v6550;

    // 0x140ea5116: mov r9, rbx
    r9 = v6492;

    // 0x140ea5119: xor r9, r8
    r9 = v6601;

    // 0x140ea5120: mov rcx, r9
    rcx = v6612;

    // 0x140ea5127: mov r10, r9
    r10 = v6612;

    // 0x140ea515f: mov r9, rbx
    r9 = v6492;

    // 0x140ea5162: xor r9, rdx
    r9 = v6678;

    // 0x140ea5169: mov rcx, r9
    rcx = v6689;

    // 0x140ea5170: mov r10, r9
    r10 = v6689;

    // 0x140ea51a3: mov r9, rbx
    r9 = v6492;

    // 0x140ea51a6: xor r9, r8
    r9 = v6761;

    // 0x140ea51ad: mov rcx, r9
    rcx = v6772;

    // 0x140ea51b4: mov r10, r9
    r10 = v6772;

    // 0x140ea51f1: sub rcx, rax
    rcx = v6855;

    // 0x140ea51f4: imul rcx, qword ptr [rbp - 0x10]
    rcx = t123;

    // 0x140ea51f9: mov r13, rcx
    r13 = v6865;

    // 0x140ea5206: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5737;

    // 0x140ea520a: mov rsi, rdi
    rsi = v6873;

    // 0x140ea520d: xor rsi, rdx
    rsi = v6871;

    // 0x140ea5214: mov rcx, rsi
    rcx = v6884;

    // 0x140ea521b: mov r9, rsi
    r9 = v6884;

    // 0x140ea5225: add r13, rax
    r13 = v6869;

    // 0x140ea5239: mov rdx, rdi
    rdx = v6873;

    // 0x140ea523c: xor rdx, rax
    rdx = v6932;

    // 0x140ea5243: mov rcx, rdx
    rcx = v6943;

    // 0x140ea524a: mov rsi, rdx
    rsi = v6943;

    // 0x140ea526b: mov r8, rax
    r8 = v6992;

    // 0x140ea527f: mov rdx, rdi
    rdx = v6873;

    // 0x140ea5282: xor rdx, rax
    rdx = v7012;

    // 0x140ea5289: mov rcx, rdx
    rcx = v7023;

    // 0x140ea5290: mov rsi, rdx
    rsi = v7023;

    // 0x140ea52b8: mov rax, r11
    rax = v6413;

    // 0x140ea52c5: mov r15, r11
    r15 = v6413;

    // 0x140ea52dc: sub rbx, r13
    rbx = t124;

    // 0x140ea52df: imul rbx, rdx
    rbx = v7129;

    // 0x140ea52e3: mov rax, r8
    rax = v6999;

    // 0x140ea52f6: mov r8, rdi
    r8 = v6873;

    // 0x140ea52f9: xor r8, rdx
    r8 = v7152;

    // 0x140ea5300: mov rcx, r8
    rcx = v7163;

    // 0x140ea5307: mov r11, r8
    r11 = v7163;

    // 0x140ea5337: mov rsi, rax
    rsi = v7244;

    // 0x140ea5348: mov r8, rdi
    r8 = v6873;

    // 0x140ea534b: xor r8, rdx
    r8 = v7250;

    // 0x140ea5352: mov rcx, r8
    rcx = v7261;

    // 0x140ea5359: mov rdi, r8
    rdi = v7261;

    // 0x140ea5377: mov rax, rdi
    rax = v7319;

    // 0x140ea537a: sub rax, r13
    rax = t125;

    // 0x140ea537d: sub rax, rbx
    rax = t126;

    // 0x140ea538a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5630;

    // 0x140ea5391: mov r8, r10
    r8 = v7357;

    // 0x140ea5394: xor r8, rdx
    r8 = t127;

    // 0x140ea5397: imul r8, rdx
    r8 = t128;

    // 0x140ea539b: mov rcx, r8
    rcx = v7368;

    // 0x140ea539e: shr rcx, 0x3c
    rcx = t129;

    // 0x140ea53a2: mov r12, r8
    r12 = v7368;

    // 0x140ea53a5: shr r12, 0x20
    r12 = t130;

    // 0x140ea53a9: shr r12, cl
    r12 = t131;

    // 0x140ea53b6: add r11, rax
    r11 = t132;

    // 0x140ea53b9: xor r12, r8
    r12 = t133;

    // 0x140ea53bc: imul r12, rdx
    r12 = t134;

    // 0x140ea53ca: mov rdx, r10
    rdx = v7357;

    // 0x140ea53cd: xor rdx, rax
    rdx = t135;

    // 0x140ea53d0: imul rdx, rax
    rdx = t136;

    // 0x140ea53d4: mov rcx, rdx
    rcx = v7429;

    // 0x140ea53d7: shr rcx, 0x3c
    rcx = t137;

    // 0x140ea53db: mov r8, rdx
    r8 = v7429;

    // 0x140ea53de: shr r8, 0x20
    r8 = t138;

    // 0x140ea53e2: shr r8, cl
    r8 = t139;

    // 0x140ea53e5: xor r8, rdx
    r8 = t140;

    // 0x140ea53e8: imul r8, rax
    r8 = t141;

    // 0x140ea53ec: xor r8, r12
    r8 = t142;

    // 0x140ea53f9: xor r9, r8
    r9 = t143;

    // 0x140ea5406: mov rdx, r10
    rdx = v7357;

    // 0x140ea5409: xor rdx, rax
    rdx = t144;

    // 0x140ea540c: imul rdx, rax
    rdx = t145;

    // 0x140ea5410: mov rcx, rdx
    rcx = v7496;

    // 0x140ea5413: shr rcx, 0x3c
    rcx = t146;

    // 0x140ea5417: mov r8, rdx
    r8 = v7496;

    // 0x140ea541a: shr r8, 0x20
    r8 = t147;

    // 0x140ea541e: shr r8, cl
    r8 = t148;

    // 0x140ea5421: xor r8, rdx
    r8 = t149;

    // 0x140ea5424: imul r8, rax
    r8 = t150;

    // 0x140ea5428: xor r8, r12
    r8 = t151;

    // 0x140ea5435: xor rcx, r8
    rcx = t152;

    // 0x140ea543c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2936;

    // 0x140ea5446: lea r15, [rbx + r11]
    r15 = v7137;

    // 0x140ea544a: lea r8, [r15 + r13]
    r8 = t153;

    // 0x140ea5458: sub rdi, r8
    rdi = t154;

    // 0x140ea5463: imul rdi, rax
    rdi = v7573;

    // 0x140ea5467: or rcx, r9
    rcx = t155;

    // 0x140ea546a: sete r9b
    r9 = t156;

    // 0x140ea5478: mov rdx, r10
    rdx = v7357;

    // 0x140ea547b: xor rdx, r14
    rdx = t157;

    // 0x140ea547e: imul rdx, r14
    rdx = t158;

    // 0x140ea5482: mov rcx, rdx
    rcx = v7618;

    // 0x140ea5485: shr rcx, 0x3c
    rcx = t159;

    // 0x140ea5489: mov rax, rdx
    rax = v7618;

    // 0x140ea548c: shr rax, 0x20
    rax = t160;

    // 0x140ea5490: shr rax, cl
    rax = t161;

    // 0x140ea5493: xor rax, rdx
    rax = t162;

    // 0x140ea5496: imul rax, r14
    rax = t163;

    // 0x140ea549a: and r9b, sil
    r9 = t164;

    // 0x140ea549d: mov r14, rsi
    r14 = v7556;

    // 0x140ea54a0: xor rax, r12
    rax = t165;

    // 0x140ea54b2: sete dl
    rdx = t166;

    // 0x140ea54b5: movzx eax, r9b
    rax = t167;

    // 0x140ea54b9: and edx, eax
    rdx = t168;

    // 0x140ea54c5: xor r10, rax
    r10 = t169;

    // 0x140ea54c8: imul r10, rax
    r10 = t170;

    // 0x140ea54cc: mov rcx, r10
    rcx = v7714;

    // 0x140ea54cf: shr rcx, 0x3c
    rcx = t171;

    // 0x140ea54d3: mov r9, r10
    r9 = v7714;

    // 0x140ea54d6: shr r9, 0x20
    r9 = t172;

    // 0x140ea54da: shr r9, cl
    r9 = t173;

    // 0x140ea54dd: xor r9, r10
    r9 = t174;

    // 0x140ea54e0: imul r9, rax
    r9 = t175;

    // 0x140ea54e4: xor r9, r12
    r9 = t176;

    // 0x140ea54ee: mov rax, r9
    rax = v7754;

    // 0x140ea54f1: sub rax, r13
    rax = t177;

    // 0x140ea54f4: sub rax, rbx
    rax = t178;

    // 0x140ea54f7: sub rax, r11
    rax = v7782;

    // 0x140ea54fa: sub rax, rdi
    rax = t179;

    // 0x140ea5507: add rcx, rax
    rcx = t180;

    // 0x140ea550a: mov rax, qword ptr [rbp - 0x40]
    rax = v4024;

    // 0x140ea5515: imul rcx, rdx
    rcx = t181;

    // 0x140ea5519: mov r11, rdx
    r11 = v7698;

    // 0x140ea551c: add r8, rdi
    r8 = t182;

    // 0x140ea551f: add r8, rcx
    r8 = t183;

    // 0x140ea552c: sub rdx, r8
    rdx = t184;

    // 0x140ea552f: add r13, qword ptr [rbp - 0x100]
    r13 = t185;

    // 0x140ea5536: add r13, r15
    r13 = t186;

    // 0x140ea5539: add r13, rdi
    r13 = t187;

    // 0x140ea553c: add r13, rcx
    r13 = t188;

    // 0x140ea5543: add r13, rdx
    r13 = v7892;

    // 0x140ea554d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x140ea5559: mov r14, qword ptr [rbp - 0x18]
    r14 = v6129;

    // 0x140ea555d: mov rax, r14
    rax = v7942;

    // 0x140ea5563: mov edx, dword ptr [rbp - 0xdc]
    rdx = t46;

    // 0x140ea5569: and dl, byte ptr [rbp - 0xf0]
    rdx = t189;

    // 0x140ea5576: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4811;

    // 0x140ea557d: and rcx, rsi
    rcx = t190;

    // 0x140ea5580: movzx edx, dl
    rdx = t191;

    // 0x140ea5583: or rdx, rcx
    rdx = t192;

    // 0x140ea5590: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5539;

    // 0x140ea5597: imul r8, rsi
    r8 = t193;

    // 0x140ea559b: sub rsi, rax
    rsi = v7986;

    // 0x140ea559e: mov r15, qword ptr [rbp - 0x20]
    r15 = v6833;

    // 0x140ea55a2: mov r10, r15
    r10 = v8000;

    // 0x140ea55a9: add rax, r10
    rax = v8004;

    // 0x140ea55b6: imul rdx, rbx
    rdx = t194;

    // 0x140ea55ba: sub rdx, rax
    rdx = v8018;

    // 0x140ea55bd: mov r12, qword ptr [rbp - 0x10]
    r12 = v5828;

    // 0x140ea55c1: imul rdx, r12
    rdx = t195;

    // 0x140ea55d0: sub r8, rax
    r8 = v7988;

    // 0x140ea55d3: sub r8, rdx
    r8 = t196;

    // 0x140ea55d6: sub r14, rax
    r14 = v8053;

    // 0x140ea55d9: add rax, rdx
    rax = v8032;

    // 0x140ea55dc: sub r14, rdx
    r14 = t197;

    // 0x140ea55df: add rdx, r10
    rdx = v8032;

    // 0x140ea55e2: sub rsi, rdx
    rsi = t198;

    // 0x140ea55e5: mov r9, qword ptr [rbp - 0x58]
    r9 = v7290;

    // 0x140ea55e9: mov rcx, r9
    rcx = v8116;

    // 0x140ea55ec: mov r13, qword ptr [rbp - 0x118]
    r13 = v7109;

    // 0x140ea55f3: or rcx, r13
    rcx = v8120;

    // 0x140ea55fa: imul r8, rcx
    r8 = v8068;

    // 0x140ea55fe: add rax, r8
    rax = t199;

    // 0x140ea5601: sub r14, r8
    r14 = t200;

    // 0x140ea5604: sub rsi, r8
    rsi = t201;

    // 0x140ea5607: mov r8, qword ptr [rbp - 0x28]
    r8 = v7581;

    // 0x140ea560b: imul r14, r8
    r14 = v8152;

    // 0x140ea560f: add rax, r14
    rax = t202;

    // 0x140ea5612: sub rsi, r14
    rsi = t203;

    // 0x140ea5615: imul rsi, r11
    rsi = t204;

    // 0x140ea5619: add rsi, rax
    rsi = t205;

    // 0x140ea561c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3533;

    // 0x140ea5629: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4002;

    // 0x140ea563b: mov rdi, rdx
    rdi = v8222;

    // 0x140ea563e: mov rdx, rcx
    rdx = v8204;

    // 0x140ea567f: or r10, rdx
    r10 = v8299;

    // 0x140ea5682: add r10, qword ptr [rbp - 0xb0]
    r10 = v3217;

    // 0x140ea568d: sub r10, rsi
    r10 = t206;

    // 0x140ea5690: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7818;

    // 0x140ea5698: add r10, rsi
    r10 = v8194;

    // 0x140ea569b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5552;

    // 0x140ea56a2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5630;

    // 0x140ea56a9: sub rcx, rdx
    rcx = t207;

    // 0x140ea56b7: or r13, r12
    r13 = t208;

    // 0x140ea56ba: or r13, r9
    r13 = v8394;

    // 0x140ea56bd: or r13, r15
    r13 = v8401;

    // 0x140ea56c4: and r15d, r13d
    r15 = t209;

    // 0x140ea56c7: and r15d, 1
    r15 = t210;

    // 0x140ea56cb: mov rax, r11
    rax = v7840;

    // 0x140ea56d2: or r15d, eax
    r15 = t211;

    // 0x140ea56d9: or r15, rdi
    r15 = v8447;

    // 0x140ea56dc: imul r15, rcx
    r15 = t212;

    // 0x140ea56e0: mov r11, qword ptr [rbp - 0x128]
    r11 = v7226;

    // 0x140ea56ee: add r15, rdx
    r15 = t213;

    // 0x140ea56f1: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5565;

    // 0x140ea56f8: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5767;

    // 0x140ea56ff: sub rdx, rsi
    rdx = v8493;

    // 0x140ea5702: or rax, r8
    rax = t214;

    // 0x140ea5705: mov r9, rax
    r9 = v8505;

    // 0x140ea570f: mov cl, byte ptr [rbp - 0x70]
    rcx = t215;

    // 0x140ea571b: setne al
    rax = t216;

    // 0x140ea571e: or al, cl
    rax = t216;

    // 0x140ea5720: and al, bl
    rax = t217;

    // 0x140ea5722: or rdi, r9
    rdi = v8512;

    // 0x140ea572c: or rcx, rdi
    rcx = v8557;

    // 0x140ea572f: mov rax, rdx
    rax = v8497;

    // 0x140ea5732: imul rax, rcx
    rax = t218;

    // 0x140ea5736: add rax, rsi
    rax = v8586;

    // 0x140ea5740: mov r9, qword ptr [rbp - 0x178]
    r9 = v5591;

    // 0x140ea5747: mov r11, r9
    r11 = v8609;

    // 0x140ea574a: mov rax, qword ptr [rbp - 0x170]
    rax = v5752;

    // 0x140ea5751: sub r11, rax
    r11 = v8611;

    // 0x140ea5754: imul r11, rcx
    r11 = t219;

    // 0x140ea575f: add r11, rax
    r11 = v8623;

    // 0x140ea5762: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6129;

    // 0x140ea5766: mov rdi, rbx
    rdi = v8646;

    // 0x140ea5769: or rdi, r9
    rdi = v8609;

    // 0x140ea576c: lea rsi, [rbx + r9]
    rsi = v8609;

    // 0x140ea5770: mov rdx, rsi
    rdx = v8657;

    // 0x140ea5773: sub rdx, rdi
    rdx = t220;

    // 0x140ea5776: mov rax, qword ptr [rbp - 0x30]
    rax = v5578;

    // 0x140ea577a: sub rax, rbx
    rax = v8669;

    // 0x140ea577d: imul rax, rcx
    rax = t221;

    // 0x140ea5781: add rax, rbx
    rax = v8679;

    // 0x140ea5788: mov rdi, rbx
    rdi = v8646;

    // 0x140ea5798: mov r14, rsi
    r14 = v8657;

    // 0x140ea579b: and r14, r12
    r14 = t222;

    // 0x140ea579e: mov r8, rbx
    r8 = v8646;

    // 0x140ea57a5: mov rax, r9
    rax = v8609;

    // 0x140ea57a8: shr rax, 0x2a
    rax = t223;

    // 0x140ea57af: or ecx, eax
    rcx = t224;

    // 0x140ea57b4: adc r8d, eax
    r8 = t225;

    // 0x140ea57b7: mov rax, r12
    rax = v8704;

    // 0x140ea57ba: and rax, rdx
    rax = t226;

    // 0x140ea57c0: mov rdi, rax
    rdi = v8769;

    // 0x140ea57c3: sbb r8d, ecx
    r8 = t227;

    // 0x140ea57d0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6317;

    // 0x140ea57e2: shl r8, 0x2a
    r8 = t228;

    // 0x140ea57e6: or r8, rdi
    r8 = t229;

    // 0x140ea57e9: mov r14, qword ptr [rbp - 0x188]
    r14 = v5604;

    // 0x140ea57f0: sub r14, r8
    r14 = t230;

    // 0x140ea57f3: imul r13, r14
    r13 = t231;

    // 0x140ea57f7: mov rax, rbx
    rax = v8646;

    // 0x140ea5807: and rsi, rdi
    rsi = t232;

    // 0x140ea580e: shr r9, 0x22
    r9 = t233;

    // 0x140ea5814: or ecx, r9d
    rcx = t234;

    // 0x140ea581a: adc ebx, r9d
    rbx = t235;

    // 0x140ea581d: and rdx, rdi
    rdx = t236;

    // 0x140ea5823: sbb ebx, ecx
    rbx = t237;

    // 0x140ea5825: shl rbx, 0x22
    rbx = t238;

    // 0x140ea5829: or rbx, rdx
    rbx = t239;

    // 0x140ea582c: sub rbx, r8
    rbx = t240;

    // 0x140ea582f: lea rax, [r8 + r13]
    rax = t241;

    // 0x140ea5833: sub rbx, r13
    rbx = t242;

    // 0x140ea5836: mov rdi, r14
    rdi = v8828;

    // 0x140ea5839: sub rdi, r13
    rdi = t243;

    // 0x140ea583c: imul rbx, qword ptr [rbp - 0x28]
    rbx = v8947;

    // 0x140ea5841: add rax, rbx
    rax = t244;

    // 0x140ea5844: sub rdi, rbx
    rdi = t245;

    // 0x140ea5847: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7818;

    // 0x140ea584b: or rcx, qword ptr [rbp - 0x50]
    rcx = v7840;

    // 0x140ea5856: imul rdi, rcx
    rdi = t246;

    // 0x140ea585a: add rdi, rax
    rdi = t247;

    // 0x140ea585d: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5797;

    // 0x140ea5864: and dl, byte ptr [rbp - 0xe0]
    rdx = t248;

    // 0x140ea586a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5175;

    // 0x140ea5871: and cl, byte ptr [rbp - 2]
    rcx = t249;

    // 0x140ea5874: and cl, byte ptr [rbp - 3]
    rcx = t250;

    // 0x140ea5877: lea eax, [rcx + rdx]
    rax = t251;

    // 0x140ea587a: and dl, cl
    rdx = t252;

    // 0x140ea587c: mov rsi, rdx
    rsi = v9045;

    // 0x140ea587f: mov rdx, rcx
    rdx = v9035;

    // 0x140ea5882: mov ecx, eax
    rcx = t251;

    // 0x140ea5884: sub cl, sil
    rcx = t253;

    // 0x140ea5889: seta dl
    rdx = t254;

    // 0x140ea588c: and cl, 7
    rcx = t255;

    // 0x140ea5891: mov eax, edx
    rax = t256;

    // 0x140ea5893: sbb al, 0
    rax = t257;

    // 0x140ea589f: mov r8, qword ptr [rbp - 0x78]
    r8 = v6392;

    // 0x140ea58a3: mov r9, qword ptr [rbp - 0x158]
    r9 = v6471;

    // 0x140ea58ae: lea esi, [rax*8]
    rsi = t258;

    // 0x140ea58b5: or sil, cl
    rsi = t259;

    // 0x140ea58c4: mov rax, qword ptr [rbp - 0x120]
    rax = v7904;

    // 0x140ea58cb: lea rax, [r9 + rax - 0x3d3dc]
    rax = t260;

    // 0x140ea58d7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x140ea58e9: mov rax, qword ptr [rbp - 0xc8]
    rax = v8590;

    // 0x140ea58f4: mov rax, qword ptr [rbp - 0x30]
    rax = v8683;

    // 0x140ea590a: seta al
    rax = t261;

    // 0x140ea590d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4762;

    // 0x140ea591e: and sil, 0x3f
    rsi = t262;

    // 0x140ea5922: shl al, 6
    rax = t263;

    // 0x140ea5925: sub sil, al
    rsi = t264;

    // 0x140ea5928: movzx edi, sil
    rdi = t265;

    // 0x140ea592c: or rdi, rcx
    rdi = v9274;

    // 0x140ea5939: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2794;

    // 0x140ea5940: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v4699;

    // 0x140ea5947: mov esi, r12d
    rsi = t266;

    // 0x140ea594a: sub r12, rbx
    r12 = t267;

    // 0x140ea5957: add r12, rax
    r12 = t268;

    // 0x140ea595a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6833;

    // 0x140ea595e: mov r13, rdx
    r13 = v9317;

    // 0x140ea5972: add rbx, r13
    rbx = v9287;

    // 0x140ea5985: mov r11, qword ptr [rbp - 0x10]
    r11 = v5828;

    // 0x140ea5989: imul r15, r11
    r15 = t269;

    // 0x140ea5997: mov rcx, rdx
    rcx = v9317;

    // 0x140ea599e: lea rdx, [rax + r9]
    rdx = v9137;

    // 0x140ea59a2: imul rdx, r11
    rdx = t270;

    // 0x140ea59aa: or r11, rcx
    r11 = v9360;

    // 0x140ea59ad: mov r10, qword ptr [rbp - 0x108]
    r10 = v3008;

    // 0x140ea59b4: sub r10, rdi
    r10 = t271;

    // 0x140ea59b7: mov r9, r10
    r9 = v9400;

    // 0x140ea59ba: mov r14, r10
    r14 = v9400;

    // 0x140ea59bd: imul r9, r11
    r9 = t272;

    // 0x140ea59c1: add rdi, r9
    rdi = t273;

    // 0x140ea59c4: sub rsi, rdi
    rsi = t274;

    // 0x140ea59c7: mov r8, qword ptr [rbp - 0x48]
    r8 = v8122;

    // 0x140ea59cb: imul rsi, r8
    rsi = v9424;

    // 0x140ea59cf: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4104;

    // 0x140ea59d6: sub rcx, rdi
    rcx = t275;

    // 0x140ea59d9: sub rcx, rsi
    rcx = t276;

    // 0x140ea59e6: add r10, rcx
    r10 = t277;

    // 0x140ea59e9: add rdi, rsi
    rdi = t278;

    // 0x140ea59ec: add rsi, r9
    rsi = t279;

    // 0x140ea59ef: mov r9, r14
    r9 = v9410;

    // 0x140ea59f2: sub r9, rsi
    r9 = t280;

    // 0x140ea59f5: mov r14, qword ptr [rbp - 0x28]
    r14 = v7581;

    // 0x140ea59f9: imul r10, r14
    r10 = v9458;

    // 0x140ea59fd: add rdi, r10
    rdi = t281;

    // 0x140ea5a00: sub r9, r10
    r9 = t282;

    // 0x140ea5a03: imul r9, qword ptr [rbp - 0x98]
    r9 = t283;

    // 0x140ea5a0b: add r9, rdi
    r9 = t284;

    // 0x140ea5a0e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x140ea5a26: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x140ea5a2d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4798;

    // 0x140ea5a34: sub rsi, rcx
    rsi = t285;

    // 0x140ea5a41: add rsi, r10
    rsi = t286;

    // 0x140ea5a44: imul r11, rsi
    r11 = t287;

    // 0x140ea5a48: add rcx, r11
    rcx = t288;

    // 0x140ea5a4b: mov r9, qword ptr [rbp - 0x88]
    r9 = v5782;

    // 0x140ea5a52: sub r9, rcx
    r9 = t289;

    // 0x140ea5a55: add r9, r10
    r9 = t290;

    // 0x140ea5a58: imul r9, r8
    r9 = v9592;

    // 0x140ea5a5c: sub rsi, r9
    rsi = t291;

    // 0x140ea5a5f: sub rsi, r11
    rsi = t292;

    // 0x140ea5a62: imul rsi, qword ptr [rbp - 0x70]
    rsi = t293;

    // 0x140ea5a67: add r9, rcx
    r9 = t294;

    // 0x140ea5a74: add rcx, r9
    rcx = t295;

    // 0x140ea5a77: add rcx, rsi
    rcx = t296;

    // 0x140ea5a81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5722;

    // 0x140ea5a8b: sub rcx, r15
    rcx = t297;

    // 0x140ea5a98: add rcx, rsi
    rcx = t298;

    // 0x140ea5a9b: add r13, r15
    r13 = v9362;

    // 0x140ea5a9e: sub r12, r13
    r12 = t299;

    // 0x140ea5aa1: imul rcx, r8
    rcx = v9681;

    // 0x140ea5aa5: mov r10, r8
    r10 = v9432;

    // 0x140ea5aa8: sub r12, rcx
    r12 = t300;

    // 0x140ea5aab: mov rsi, rcx
    rsi = v9705;

    // 0x140ea5aae: imul r12, qword ptr [rbp - 0xb8]
    r12 = t301;

    // 0x140ea5ac3: mov r9, rdx
    r9 = v9541;

    // 0x140ea5ac9: sub rcx, r15
    rcx = t302;

    // 0x140ea5acc: sub rcx, rsi
    rcx = t303;

    // 0x140ea5acf: sub rcx, r12
    rcx = t304;

    // 0x140ea5adc: add rdx, rcx
    rdx = t305;

    // 0x140ea5adf: add r15, rbx
    r15 = t306;

    // 0x140ea5ae2: add r15, rsi
    r15 = t307;

    // 0x140ea5ae5: add r15, r12
    r15 = t308;

    // 0x140ea5af2: add rcx, r15
    rcx = t309;

    // 0x140ea5af5: mov r8, qword ptr [rbp - 0x40]
    r8 = v7818;

    // 0x140ea5afd: add rcx, rdx
    rcx = v9804;

    // 0x140ea5b07: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v5617;

    // 0x140ea5b0e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5705;

    // 0x140ea5b15: sub rcx, rdx
    rcx = v9837;

    // 0x140ea5b18: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8577;

    // 0x140ea5b1f: imul rcx, rsi
    rcx = t310;

    // 0x140ea5b23: add rcx, rdx
    rcx = v9851;

    // 0x140ea5b2d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5630;

    // 0x140ea5b34: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5737;

    // 0x140ea5b38: sub rcx, rdx
    rcx = v9874;

    // 0x140ea5b3b: imul rcx, rsi
    rcx = t311;

    // 0x140ea5b3f: add rcx, rdx
    rcx = v9886;

    // 0x140ea5b49: mov r12, rdi
    r12 = v9526;

    // 0x140ea5b4c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5643;

    // 0x140ea5b53: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8799;

    // 0x140ea5b5a: sub rdx, rdi
    rdx = v9911;

    // 0x140ea5b5d: imul rdx, qword ptr [rbp - 0x68]
    rdx = t312;

    // 0x140ea5b62: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3576;

    // 0x140ea5b69: sub rcx, rdi
    rcx = v9927;

    // 0x140ea5b6c: sub rcx, rdx
    rcx = t313;

    // 0x140ea5b6f: add rdx, rdi
    rdx = v9923;

    // 0x140ea5b76: add rcx, rdx
    rcx = v9945;

    // 0x140ea5b81: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5526;

    // 0x140ea5b98: imul rcx, r10
    rcx = v9988;

    // 0x140ea5b9c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7754;

    // 0x140ea5ba3: sub rdi, rcx
    rdi = t314;

    // 0x140ea5bb0: add rdx, rdi
    rdx = t315;

    // 0x140ea5bb3: mov r11, qword ptr [rbp - 0x50]
    r11 = v7840;

    // 0x140ea5bb7: imul rdx, r11
    rdx = t316;

    // 0x140ea5bbb: add rdx, rcx
    rdx = t317;

    // 0x140ea5bbe: mov rcx, rdx
    rcx = v10026;

    // 0x140ea5bc1: add rdx, rsi
    rdx = t318;

    // 0x140ea5bc4: mov rdi, rsi
    rdi = v9976;

    // 0x140ea5bd1: add rsi, rdx
    rsi = t319;

    // 0x140ea5bd4: neg rcx
    rcx = t320;

    // 0x140ea5bdb: add rsi, rcx
    rsi = v10048;

    // 0x140ea5c1b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3606;

    // 0x140ea5c32: add rdx, rcx
    rdx = v10143;

    // 0x140ea5c4c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9376;

    // 0x140ea5c50: sub rax, rbx
    rax = t321;

    // 0x140ea5c5d: add rdx, rax
    rdx = t322;

    // 0x140ea5c60: imul rdx, r10
    rdx = v10188;

    // 0x140ea5c64: sub rax, rdx
    rax = t323;

    // 0x140ea5c71: add rsi, rax
    rsi = t324;

    // 0x140ea5c74: imul rsi, r14
    rsi = v10210;

    // 0x140ea5c78: sub rax, rsi
    rax = t325;

    // 0x140ea5c85: add rdi, rax
    rdi = t326;

    // 0x140ea5c88: imul rdi, r11
    rdi = t327;

    // 0x140ea5c8c: sub rax, rdi
    rax = t328;

    // 0x140ea5c99: add rax, r10
    rax = t329;

    // 0x140ea5ca0: add rcx, r9
    rcx = v10131;

    // 0x140ea5ca3: add rcx, rbx
    rcx = t330;

    // 0x140ea5ca6: add rcx, rdx
    rcx = t331;

    // 0x140ea5ca9: add rcx, rsi
    rcx = t332;

    // 0x140ea5cac: add rcx, rdi
    rcx = t333;

    // 0x140ea5caf: add rcx, rax
    rcx = v10298;

    // 0x140ea5cbc: add rax, rcx
    rax = t334;

    // 0x140ea5cbf: add rax, qword ptr [rbp - 0x18]
    rax = t335;

    // 0x140ea5cca: pop rbp
    rbp = v2057;

    // 0x1403f0446: mov rsp, r12
    rsp = v9909;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8363;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8485;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9189;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9202;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8638;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9009;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9518;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9642;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9818;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9855;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9890;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9957;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10364;

    // 0x14014ff7b: mov rax, rcx
    rax = v10358;

    // 0x14014ff88: mov r10, rsi
    r10 = v10492;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10500;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v10500;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10414;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffad: shl rax, 0x30
    rax = t343;

    // 0x14014ffb1: or rax, r9
    rax = t344;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t345;

    // 0x14014ffc9: neg rcx
    rcx = t346;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t347;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t348;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t349;

    // 0x14014fff8: imul rdx, rbx
    rdx = t350;

    // 0x140150003: sub r9, rdx
    r9 = t351;

    // 0x140150006: mov rdx, rax
    rdx = v10556;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t352;
    *(uint8_t*)0x7fff001fee4e = t353;
    *(uint8_t*)0x7fff001fee4d = t354;
    *(uint8_t*)0x7fff001fee4c = t355;
    *(uint8_t*)0x7fff001fee4b = t356;
    *(uint8_t*)0x7fff001fee4a = t357;
    *(uint8_t*)0x7fff001fee49 = t358;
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
    *(uint8_t*)0x7fff001fee77 = t359;
    *(uint8_t*)0x7fff001fee76 = t360;
    *(uint8_t*)0x7fff001fee75 = t361;
    *(uint8_t*)0x7fff001fee74 = t362;
    *(uint8_t*)0x7fff001fee73 = t363;
    *(uint8_t*)0x7fff001fee72 = t364;
    *(uint8_t*)0x7fff001fee71 = t365;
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
    *(uint8_t*)0x7fff001fee97 = t366;
    *(uint8_t*)0x7fff001fee96 = t367;
    *(uint8_t*)0x7fff001fee95 = t368;
    *(uint8_t*)0x7fff001fee94 = t369;
    *(uint8_t*)0x7fff001fee93 = t370;
    *(uint8_t*)0x7fff001fee92 = t371;
    *(uint8_t*)0x7fff001fee91 = t372;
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
    *(uint8_t*)0x7fff001feecf = t373;
    *(uint8_t*)0x7fff001feece = t374;
    *(uint8_t*)0x7fff001feecd = t375;
    *(uint8_t*)0x7fff001feecc = t376;
    *(uint8_t*)0x7fff001feecb = t377;
    *(uint8_t*)0x7fff001feeca = t378;
    *(uint8_t*)0x7fff001feec9 = t379;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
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
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t394;
    *(uint8_t*)0x7fff001fef3e = t395;
    *(uint8_t*)0x7fff001fef3d = t396;
    *(uint8_t*)0x7fff001fef3c = t397;
    *(uint8_t*)0x7fff001fef3b = t398;
    *(uint8_t*)0x7fff001fef3a = t399;
    *(uint8_t*)0x7fff001fef39 = t400;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t401;
    *(uint8_t*)0x7fff001fef46 = t402;
    *(uint8_t*)0x7fff001fef45 = t403;
    *(uint8_t*)0x7fff001fef44 = t404;
    *(uint8_t*)0x7fff001fef43 = t405;
    *(uint8_t*)0x7fff001fef42 = t406;
    *(uint8_t*)0x7fff001fef41 = t407;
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
    *(uint8_t*)0x7fff001fef67 = t408;
    *(uint8_t*)0x7fff001fef66 = t409;
    *(uint8_t*)0x7fff001fef65 = t410;
    *(uint8_t*)0x7fff001fef64 = t411;
    *(uint8_t*)0x7fff001fef63 = t412;
    *(uint8_t*)0x7fff001fef62 = t413;
    *(uint8_t*)0x7fff001fef61 = t414;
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
    *(uint8_t*)0x7fff001fef97 = t415;
    *(uint8_t*)0x7fff001fef96 = t416;
    *(uint8_t*)0x7fff001fef95 = t417;
    *(uint8_t*)0x7fff001fef94 = t418;
    *(uint8_t*)0x7fff001fef93 = t419;
    *(uint8_t*)0x7fff001fef92 = t420;
    *(uint8_t*)0x7fff001fef91 = t421;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t422;
    *(uint8_t*)0x7fff001fef9e = t423;
    *(uint8_t*)0x7fff001fef9d = t424;
    *(uint8_t*)0x7fff001fef9c = t425;
    *(uint8_t*)0x7fff001fef9b = t426;
    *(uint8_t*)0x7fff001fef9a = t427;
    *(uint8_t*)0x7fff001fef99 = t428;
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
    *(uint8_t*)0x7fff001fefb7 = t429;
    *(uint8_t*)0x7fff001fefb6 = t430;
    *(uint8_t*)0x7fff001fefb5 = t431;
    *(uint8_t*)0x7fff001fefb4 = t432;
    *(uint8_t*)0x7fff001fefb3 = t433;
    *(uint8_t*)0x7fff001fefb2 = t434;
    *(uint8_t*)0x7fff001fefb1 = t435;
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

    // 0x1403b4186: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141389876: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141389887: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ea440b: push rbp
    *(uint8_t*)0x7fff001fee37 = t408;
    *(uint8_t*)0x7fff001fee36 = t409;
    *(uint8_t*)0x7fff001fee35 = t410;
    *(uint8_t*)0x7fff001fee34 = t411;
    *(uint8_t*)0x7fff001fee33 = t412;
    *(uint8_t*)0x7fff001fee32 = t413;
    *(uint8_t*)0x7fff001fee31 = t414;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ea4430: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5bea07302e2bbae5;

    // 0x140ea4443: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5bea07302e2bbae6;

    // 0x140ea4449: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2827;

    // 0x140ea4464: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x140ea446b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x140ea448d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2aaa0e85edecf74f;

    // 0x140ea44a3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2aaa0e85edecf750;

    // 0x140ea44a9: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x140ea44c4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2960;

    // 0x140ea44d8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2989;

    // 0x140ea44f5: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3008;

    // 0x140ea4557: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v3145;

    // 0x140ea4571: cmp rcx, r9
    *(bytes<0>*)<sym> = v3119;

    // 0x140ea4578: cmp rsi, r9
    *(bytes<0>*)<sym> = v3175;

    // 0x140ea4585: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3217;

    // 0x140ea4609: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140ea464b: mov dword ptr [rbp - 0xa0], r14d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140ea468a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a827eba4f21f10b;

    // 0x140ea4690: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3533;

    // 0x140ea46ce: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0xfc;
    *(uint8_t*)0x7fff001fec76 = 0xb1;
    *(uint8_t*)0x7fff001fec75 = 0x4f;
    *(uint8_t*)0x7fff001fec74 = 0x95;
    *(uint8_t*)0x7fff001fec73 = 0x80;
    *(uint8_t*)0x7fff001fec72 = 0x9;
    *(uint8_t*)0x7fff001fec71 = 0xc0;
    *(uint64_t*)0x7fff001fec70 = v3576;

    // 0x140ea4730: cmp r10, r9
    *(bytes<0>*)<sym> = v3682;

    // 0x140ea47e8: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x140ea4824: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe2f593ee44136edd;

    // 0x140ea482f: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4002;

    // 0x140ea483d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4024;

    // 0x140ea4860: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4074;

    // 0x140ea487e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x8f;
    *(uint8_t*)0x7fff001fec7e = 0x3e;
    *(uint8_t*)0x7fff001fec7d = 0xc9;
    *(uint8_t*)0x7fff001fec7c = 0xd2;
    *(uint8_t*)0x7fff001fec7b = 0x3c;
    *(uint8_t*)0x7fff001fec7a = 0xf1;
    *(uint8_t*)0x7fff001fec79 = 0xa2;
    *(uint64_t*)0x7fff001fec78 = v4104;

    // 0x140ea48ad: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4156;

    // 0x140ea48bc: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4177;

    // 0x140ea4906: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4258;

    // 0x140ea4937: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4318;

    // 0x140ea49a2: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4211;

    // 0x140ea49f7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4546;

    // 0x140ea49fb: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3606;

    // 0x140ea4a0c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4577;

    // 0x140ea4a20: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4606;

    // 0x140ea4a31: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xd1;
    *(uint8_t*)0x7fff001fedfe = 0x56;
    *(uint8_t*)0x7fff001fedfd = 0x1d;
    *(uint8_t*)0x7fff001fedfc = 0x2f;
    *(uint8_t*)0x7fff001fedfb = 0x9c;
    *(uint8_t*)0x7fff001fedfa = 0x38;
    *(uint8_t*)0x7fff001fedf9 = 0x58;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140ea4a87: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t436;
    *(uint8_t*)0x7fff001fec86 = t437;
    *(uint8_t*)0x7fff001fec85 = t438;
    *(uint8_t*)0x7fff001fec84 = t439;
    *(uint8_t*)0x7fff001fec83 = t440;
    *(uint8_t*)0x7fff001fec82 = t441;
    *(uint8_t*)0x7fff001fec81 = t442;
    *(uint64_t*)0x7fff001fec80 = v4699;

    // 0x140ea4ab2: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4762;

    // 0x140ea4ac1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4783;

    // 0x140ea4acc: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t443;
    *(uint8_t*)0x7fff001fed26 = t444;
    *(uint8_t*)0x7fff001fed25 = t445;
    *(uint8_t*)0x7fff001fed24 = t446;
    *(uint8_t*)0x7fff001fed23 = t447;
    *(uint8_t*)0x7fff001fed22 = t448;
    *(uint8_t*)0x7fff001fed21 = t449;
    *(uint64_t*)0x7fff001fed20 = v4798;

    // 0x140ea4ad6: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t450;
    *(uint8_t*)0x7fff001fecb6 = t451;
    *(uint8_t*)0x7fff001fecb5 = t452;
    *(uint8_t*)0x7fff001fecb4 = t453;
    *(uint8_t*)0x7fff001fecb3 = t454;
    *(uint8_t*)0x7fff001fecb2 = t455;
    *(uint8_t*)0x7fff001fecb1 = t456;
    *(uint64_t*)0x7fff001fecb0 = v4811;

    // 0x140ea4b00: cmp rcx, rax
    *(bytes<0>*)<sym> = v4846;

    // 0x140ea4b03: adc esi, r10d
    *(bytes<0>*)<sym> = t457;

    // 0x140ea4b72: cmp rax, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x140ea4b79: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t459;
    *(uint8_t*)0x7fff001fee2e = t459;

    // 0x140ea4bb6: cmp r9, rax
    *(bytes<0>*)<sym> = t460;

    // 0x140ea4bbd: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = t461;
    *(uint8_t*)0x7fff001fee2d = t461;

    // 0x140ea4bed: mov eax, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x140ea4bfd: cmp r8, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x140ea4c08: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5175;

    // 0x140ea4c0f: movzx r12d, al
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x140ea4c13: mov dword ptr [rbp - 0xdc], r12d
    *(uint8_t*)0x7fff001fed57 = t466;
    *(uint8_t*)0x7fff001fed56 = t467;
    *(uint8_t*)0x7fff001fed55 = t468;
    *(uint8_t*)0x7fff001fed54 = v5188;
    *(uint32_t*)0x7fff001fed54 = v5189;

    // 0x140ea4c1a: and r12d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x140ea4c46: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea4c49: adc edi, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x140ea4cff: mov r9d, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x140ea4d02: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t472;
    *(uint32_t*)0x7fff001fed50 = t471;

    // 0x140ea4d2d: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x54;
    *(uint8_t*)0x7fff001fed36 = 0xaa;
    *(uint8_t*)0x7fff001fed35 = 0x30;
    *(uint8_t*)0x7fff001fed34 = 0xac;
    *(uint8_t*)0x7fff001fed33 = 0x8e;
    *(uint8_t*)0x7fff001fed32 = 0x9f;
    *(uint8_t*)0x7fff001fed31 = 0xc3;
    *(uint64_t*)0x7fff001fed30 = v5526;

    // 0x140ea4d38: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t473;
    *(uint8_t*)0x7fff001fece6 = t474;
    *(uint8_t*)0x7fff001fece5 = t475;
    *(uint8_t*)0x7fff001fece4 = t476;
    *(uint8_t*)0x7fff001fece3 = t477;
    *(uint8_t*)0x7fff001fece2 = t478;
    *(uint8_t*)0x7fff001fece1 = t479;
    *(uint64_t*)0x7fff001fece0 = v5539;

    // 0x140ea4d43: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t480;
    *(uint8_t*)0x7fff001fecd6 = t481;
    *(uint8_t*)0x7fff001fecd5 = t482;
    *(uint8_t*)0x7fff001fecd4 = t483;
    *(uint8_t*)0x7fff001fecd3 = t484;
    *(uint8_t*)0x7fff001fecd2 = t485;
    *(uint8_t*)0x7fff001fecd1 = t486;
    *(uint64_t*)0x7fff001fecd0 = v5552;

    // 0x140ea4d4e: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5565;

    // 0x140ea4d59: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t487;
    *(uint8_t*)0x7fff001fee06 = t488;
    *(uint8_t*)0x7fff001fee05 = t489;
    *(uint8_t*)0x7fff001fee04 = t490;
    *(uint8_t*)0x7fff001fee03 = t491;
    *(uint8_t*)0x7fff001fee02 = t492;
    *(uint8_t*)0x7fff001fee01 = t493;
    *(uint64_t*)0x7fff001fee00 = v5578;

    // 0x140ea4d64: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t494;
    *(uint8_t*)0x7fff001fecbe = t495;
    *(uint8_t*)0x7fff001fecbd = t496;
    *(uint8_t*)0x7fff001fecbc = t497;
    *(uint8_t*)0x7fff001fecbb = t498;
    *(uint8_t*)0x7fff001fecba = t499;
    *(uint8_t*)0x7fff001fecb9 = t500;
    *(uint64_t*)0x7fff001fecb8 = v5591;

    // 0x140ea4d72: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t501;
    *(uint8_t*)0x7fff001fecae = t502;
    *(uint8_t*)0x7fff001fecad = t503;
    *(uint8_t*)0x7fff001fecac = t504;
    *(uint8_t*)0x7fff001fecab = t505;
    *(uint8_t*)0x7fff001fecaa = t506;
    *(uint8_t*)0x7fff001feca9 = t507;
    *(uint64_t*)0x7fff001feca8 = v5604;

    // 0x140ea4d80: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t508;
    *(uint8_t*)0x7fff001fec96 = t509;
    *(uint8_t*)0x7fff001fec95 = t510;
    *(uint8_t*)0x7fff001fec94 = t511;
    *(uint8_t*)0x7fff001fec93 = t512;
    *(uint8_t*)0x7fff001fec92 = t513;
    *(uint8_t*)0x7fff001fec91 = t514;
    *(uint64_t*)0x7fff001fec90 = v5617;

    // 0x140ea4d8e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t515;
    *(uint8_t*)0x7fff001fed76 = t516;
    *(uint8_t*)0x7fff001fed75 = t517;
    *(uint8_t*)0x7fff001fed74 = t518;
    *(uint8_t*)0x7fff001fed73 = t519;
    *(uint8_t*)0x7fff001fed72 = t520;
    *(uint8_t*)0x7fff001fed71 = t521;
    *(uint64_t*)0x7fff001fed70 = v5630;

    // 0x140ea4d9c: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t522;
    *(uint8_t*)0x7fff001fec8e = t523;
    *(uint8_t*)0x7fff001fec8d = t524;
    *(uint8_t*)0x7fff001fec8c = t525;
    *(uint8_t*)0x7fff001fec8b = t526;
    *(uint8_t*)0x7fff001fec8a = t527;
    *(uint8_t*)0x7fff001fec89 = t528;
    *(uint64_t*)0x7fff001fec88 = v5643;

    // 0x140ea4db2: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x4;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v5658;

    // 0x140ea4dca: cmp rsi, rax
    *(bytes<0>*)<sym> = t529;

    // 0x140ea4de2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5705;

    // 0x140ea4dfe: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5722;

    // 0x140ea4e13: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5737;

    // 0x140ea4e25: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5752;

    // 0x140ea4e3a: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5767;

    // 0x140ea4e4f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5782;

    // 0x140ea4e5e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5797;

    // 0x140ea4e68: and eax, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x140ea4e6a: or eax, r12d
    *(bytes<0>*)<sym> = t531;

    // 0x140ea4eb7: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v5828;

    // 0x140ea4ecd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t539;
    *(uint8_t*)0x7fff001fee16 = t540;
    *(uint8_t*)0x7fff001fee15 = t541;
    *(uint8_t*)0x7fff001fee14 = t542;
    *(uint8_t*)0x7fff001fee13 = t543;
    *(uint8_t*)0x7fff001fee12 = t544;
    *(uint8_t*)0x7fff001fee11 = t545;
    *(uint64_t*)0x7fff001fee10 = v5917;

    // 0x140ea4ee4: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5943;

    // 0x140ea4f7a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6129;

    // 0x140ea5023: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t546;
    *(uint8_t*)0x7fff001fecee = t547;
    *(uint8_t*)0x7fff001feced = t548;
    *(uint8_t*)0x7fff001fecec = t549;
    *(uint8_t*)0x7fff001feceb = t550;
    *(uint8_t*)0x7fff001fecea = t551;
    *(uint8_t*)0x7fff001fece9 = t552;
    *(uint64_t*)0x7fff001fece8 = v6317;

    // 0x140ea505d: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t553;
    *(uint8_t*)0x7fff001fedbe = t554;
    *(uint8_t*)0x7fff001fedbd = t555;
    *(uint8_t*)0x7fff001fedbc = t556;
    *(uint8_t*)0x7fff001fedbb = t557;
    *(uint8_t*)0x7fff001fedba = t558;
    *(uint8_t*)0x7fff001fedb9 = t559;
    *(uint64_t*)0x7fff001fedb8 = v6392;

    // 0x140ea50a6: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v6471;

    // 0x140ea51d2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa8ae8616dba3af7f;

    // 0x140ea51df: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6833;

    // 0x140ea526e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x61;
    *(uint8_t*)0x7fff001fecfe = 0xbd;
    *(uint8_t*)0x7fff001fecfd = 0x23;
    *(uint8_t*)0x7fff001fecfc = 0x1b;
    *(uint8_t*)0x7fff001fecfb = 0x4a;
    *(uint8_t*)0x7fff001fecfa = 0xe6;
    *(uint8_t*)0x7fff001fecf9 = 0x37;
    *(uint64_t*)0x7fff001fecf8 = v6992;

    // 0x140ea52b1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x5d;
    *(uint8_t*)0x7fff001fed06 = 0xf;
    *(uint8_t*)0x7fff001fed05 = 0x5;
    *(uint8_t*)0x7fff001fed04 = 0x6d;
    *(uint8_t*)0x7fff001fed03 = 0x89;
    *(uint8_t*)0x7fff001fed02 = 0xb6;
    *(uint8_t*)0x7fff001fed01 = 0x9e;
    *(uint64_t*)0x7fff001fed00 = v7072;

    // 0x140ea52c0: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x34;

    // 0x140ea52cb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7109;

    // 0x140ea532d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xf9;
    *(uint8_t*)0x7fff001fed0e = 0x4b;
    *(uint8_t*)0x7fff001fed0d = 0xb3;
    *(uint8_t*)0x7fff001fed0c = 0x15;
    *(uint8_t*)0x7fff001fed0b = 0xbb;
    *(uint8_t*)0x7fff001fed0a = 0x3f;
    *(uint8_t*)0x7fff001fed09 = 0xc0;
    *(uint64_t*)0x7fff001fed08 = v7226;

    // 0x140ea5365: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7290;

    // 0x140ea5373: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x42;
    *(uint8_t*)0x7fff001fedb6 = 0x8f;
    *(uint8_t*)0x7fff001fedb5 = 0x69;
    *(uint8_t*)0x7fff001fedb4 = 0xcc;
    *(uint8_t*)0x7fff001fedb3 = 0x66;
    *(uint8_t*)0x7fff001fedb2 = 0x33;
    *(uint8_t*)0x7fff001fedb1 = 0xcb;
    *(uint64_t*)0x7fff001fedb0 = v7319;

    // 0x140ea545f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7581;

    // 0x140ea54af: cmp rax, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x140ea54b5: movzx eax, r9b
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x140ea54b9: and edx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x140ea54e7: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t564;
    *(uint8_t*)0x7fff001fecf6 = t565;
    *(uint8_t*)0x7fff001fecf5 = t566;
    *(uint8_t*)0x7fff001fecf4 = t567;
    *(uint8_t*)0x7fff001fecf3 = t568;
    *(uint8_t*)0x7fff001fecf2 = t569;
    *(uint8_t*)0x7fff001fecf1 = t570;
    *(uint64_t*)0x7fff001fecf0 = v7754;

    // 0x140ea5511: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7818;

    // 0x140ea5546: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t571;
    *(uint8_t*)0x7fff001fed16 = t572;
    *(uint8_t*)0x7fff001fed15 = t573;
    *(uint8_t*)0x7fff001fed14 = t574;
    *(uint8_t*)0x7fff001fed13 = t575;
    *(uint8_t*)0x7fff001fed12 = t576;
    *(uint8_t*)0x7fff001fed11 = t577;
    *(uint64_t*)0x7fff001fed10 = v7904;

    // 0x140ea5580: movzx edx, dl
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x140ea55f6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8122;

    // 0x140ea5646: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea564e: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea565e: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ea56c4: and r15d, r13d
    *(bytes<0>*)<sym> = t580;

    // 0x140ea56c7: and r15d, 1
    *(bytes<0>*)<sym> = t581;

    // 0x140ea56ce: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t582;
    *(uint8_t*)0x7fff001fede6 = t583;
    *(uint8_t*)0x7fff001fede5 = t584;
    *(uint8_t*)0x7fff001fede4 = t585;
    *(uint8_t*)0x7fff001fede3 = t586;
    *(uint8_t*)0x7fff001fede2 = t587;
    *(uint8_t*)0x7fff001fede1 = t588;
    *(uint64_t*)0x7fff001fede0 = v7840;

    // 0x140ea56d2: or r15d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140ea56d5: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t590;
    *(uint8_t*)0x7fff001fedce = t591;
    *(uint8_t*)0x7fff001fedcd = t592;
    *(uint8_t*)0x7fff001fedcc = t593;
    *(uint8_t*)0x7fff001fedcb = t594;
    *(uint8_t*)0x7fff001fedca = t595;
    *(uint8_t*)0x7fff001fedc9 = t596;
    *(uint64_t*)0x7fff001fedc8 = v8447;

    // 0x140ea5708: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t597;
    *(uint8_t*)0x7fff001fed7e = t598;
    *(uint8_t*)0x7fff001fed7d = t599;
    *(uint8_t*)0x7fff001fed7c = t600;
    *(uint8_t*)0x7fff001fed7b = t601;
    *(uint8_t*)0x7fff001fed7a = t602;
    *(uint8_t*)0x7fff001fed79 = t603;
    *(uint64_t*)0x7fff001fed78 = v8505;

    // 0x140ea5725: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t604;
    *(uint8_t*)0x7fff001fedc6 = t605;
    *(uint8_t*)0x7fff001fedc5 = t606;
    *(uint8_t*)0x7fff001fedc4 = t607;
    *(uint8_t*)0x7fff001fedc3 = t608;
    *(uint8_t*)0x7fff001fedc2 = t609;
    *(uint8_t*)0x7fff001fedc1 = t610;
    *(uint64_t*)0x7fff001fedc0 = v8557;

    // 0x140ea5739: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t611;
    *(uint8_t*)0x7fff001fed6e = t612;
    *(uint8_t*)0x7fff001fed6d = t613;
    *(uint8_t*)0x7fff001fed6c = t614;
    *(uint8_t*)0x7fff001fed6b = t615;
    *(uint8_t*)0x7fff001fed6a = t616;
    *(uint8_t*)0x7fff001fed69 = t617;
    *(uint64_t*)0x7fff001fed68 = v8590;

    // 0x140ea5758: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t618;
    *(uint8_t*)0x7fff001fed86 = t619;
    *(uint8_t*)0x7fff001fed85 = t620;
    *(uint8_t*)0x7fff001fed84 = t621;
    *(uint8_t*)0x7fff001fed83 = t622;
    *(uint8_t*)0x7fff001fed82 = t623;
    *(uint8_t*)0x7fff001fed81 = t624;
    *(uint64_t*)0x7fff001fed80 = v8577;

    // 0x140ea5784: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t625;
    *(uint8_t*)0x7fff001fee06 = t626;
    *(uint8_t*)0x7fff001fee05 = t627;
    *(uint8_t*)0x7fff001fee04 = t628;
    *(uint8_t*)0x7fff001fee03 = t629;
    *(uint8_t*)0x7fff001fee02 = t630;
    *(uint8_t*)0x7fff001fee01 = t631;
    *(uint64_t*)0x7fff001fee00 = v8683;

    // 0x140ea57af: or ecx, eax
    *(bytes<0>*)<sym> = t632;

    // 0x140ea57b1: cmp r14, rdi
    *(bytes<0>*)<sym> = v8715;

    // 0x140ea57b4: adc r8d, eax
    *(bytes<0>*)<sym> = t633;

    // 0x140ea57bd: cmp r14, rax
    *(bytes<0>*)<sym> = t634;

    // 0x140ea57c3: sbb r8d, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x140ea57db: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8799;

    // 0x140ea5814: or ecx, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x140ea5817: cmp rsi, rax
    *(bytes<0>*)<sym> = v8851;

    // 0x140ea581a: adc ebx, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x140ea5820: cmp rsi, rdx
    *(bytes<0>*)<sym> = t638;

    // 0x140ea5823: sbb ebx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x140ea584f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t640;
    *(uint8_t*)0x7fff001fed9e = t641;
    *(uint8_t*)0x7fff001fed9d = t642;
    *(uint8_t*)0x7fff001fed9c = t643;
    *(uint8_t*)0x7fff001fed9b = t586;
    *(uint8_t*)0x7fff001fed9a = t587;
    *(uint8_t*)0x7fff001fed99 = t588;
    *(uint64_t*)0x7fff001fed98 = v8987;

    // 0x140ea5877: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t644;

    // 0x140ea5887: cmp dl, al
    *(bytes<0>*)<sym> = t645;

    // 0x140ea588f: cmp al, cl
    *(bytes<0>*)<sym> = t646;

    // 0x140ea5891: mov eax, edx
    *(bytes<0>*)<sym> = t647;

    // 0x140ea58aa: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9106;

    // 0x140ea58ae: lea esi, [rax*8]
    *(bytes<0>*)<sym> = t648;

    // 0x140ea58b8: cmp al, dl
    *(bytes<0>*)<sym> = t649;

    // 0x140ea58d3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t650;
    *(uint8_t*)0x7fff001fee1e = t651;
    *(uint8_t*)0x7fff001fee1d = t652;
    *(uint8_t*)0x7fff001fee1c = t653;
    *(uint8_t*)0x7fff001fee1b = t654;
    *(uint8_t*)0x7fff001fee1a = t655;
    *(uint8_t*)0x7fff001fee19 = t656;
    *(uint64_t*)0x7fff001fee18 = v9141;

    // 0x140ea58de: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t650;
    *(uint8_t*)0x7fff001fee46 = t651;
    *(uint8_t*)0x7fff001fee45 = t652;
    *(uint8_t*)0x7fff001fee44 = t653;
    *(uint8_t*)0x7fff001fee43 = t654;
    *(uint8_t*)0x7fff001fee42 = t655;
    *(uint8_t*)0x7fff001fee41 = t656;
    *(uint64_t*)0x7fff001fee40 = v9141;

    // 0x140ea58e1: mov qword ptr [rcx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t657;
    *(uint8_t*)0x7fff001fee4e = t658;
    *(uint8_t*)0x7fff001fee4d = t659;
    *(uint8_t*)0x7fff001fee4c = t660;
    *(uint8_t*)0x7fff001fee4b = t661;
    *(uint8_t*)0x7fff001fee4a = t662;
    *(uint8_t*)0x7fff001fee49 = t663;
    *(uint64_t*)0x7fff001fee48 = v8363;

    // 0x140ea58e5: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t664;
    *(uint8_t*)0x7fff001fee76 = t665;
    *(uint8_t*)0x7fff001fee75 = t666;
    *(uint8_t*)0x7fff001fee74 = t667;
    *(uint8_t*)0x7fff001fee73 = t668;
    *(uint8_t*)0x7fff001fee72 = t669;
    *(uint8_t*)0x7fff001fee71 = t670;
    *(uint64_t*)0x7fff001fee70 = v8485;

    // 0x140ea58f0: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t671;
    *(uint8_t*)0x7fff001fee8e = t672;
    *(uint8_t*)0x7fff001fee8d = t673;
    *(uint8_t*)0x7fff001fee8c = t674;
    *(uint8_t*)0x7fff001fee8b = t675;
    *(uint8_t*)0x7fff001fee8a = t676;
    *(uint8_t*)0x7fff001fee89 = t677;
    *(uint64_t*)0x7fff001fee88 = v9189;

    // 0x140ea58f8: mov qword ptr [rcx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t678;
    *(uint8_t*)0x7fff001fee96 = t679;
    *(uint8_t*)0x7fff001fee95 = t680;
    *(uint8_t*)0x7fff001fee94 = t681;
    *(uint8_t*)0x7fff001fee93 = t682;
    *(uint8_t*)0x7fff001fee92 = t683;
    *(uint8_t*)0x7fff001fee91 = t684;
    *(uint64_t*)0x7fff001fee90 = v9202;

    // 0x140ea58fc: mov qword ptr [rcx + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t685;
    *(uint8_t*)0x7fff001feece = t686;
    *(uint8_t*)0x7fff001feecd = t687;
    *(uint8_t*)0x7fff001feecc = t688;
    *(uint8_t*)0x7fff001feecb = t689;
    *(uint8_t*)0x7fff001feeca = t690;
    *(uint8_t*)0x7fff001feec9 = t691;
    *(uint64_t*)0x7fff001feec8 = v8638;

    // 0x140ea5903: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t692;
    *(uint8_t*)0x7fff001fef2e = t693;
    *(uint8_t*)0x7fff001fef2d = t694;
    *(uint8_t*)0x7fff001fef2c = t695;
    *(uint8_t*)0x7fff001fef2b = t696;
    *(uint8_t*)0x7fff001fef2a = t697;
    *(uint8_t*)0x7fff001fef29 = t698;
    *(uint64_t*)0x7fff001fef28 = v9009;

    // 0x140ea5928: movzx edi, sil
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x140ea5947: mov esi, r12d
    *(bytes<0>*)<sym> = t701;

    // 0x140ea59a6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t702;
    *(uint8_t*)0x7fff001fee06 = t703;
    *(uint8_t*)0x7fff001fee05 = t704;
    *(uint8_t*)0x7fff001fee04 = t705;
    *(uint8_t*)0x7fff001fee03 = t706;
    *(uint8_t*)0x7fff001fee02 = t707;
    *(uint8_t*)0x7fff001fee01 = t708;
    *(uint64_t*)0x7fff001fee00 = v9376;

    // 0x140ea5a15: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t709;
    *(uint8_t*)0x7fff001fef36 = t710;
    *(uint8_t*)0x7fff001fef35 = t711;
    *(uint8_t*)0x7fff001fef34 = t712;
    *(uint8_t*)0x7fff001fef33 = t713;
    *(uint8_t*)0x7fff001fef32 = t714;
    *(uint8_t*)0x7fff001fef31 = t715;
    *(uint64_t*)0x7fff001fef30 = v9518;

    // 0x140ea5a7a: mov qword ptr [rdi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t716;
    *(uint8_t*)0x7fff001fef3e = t717;
    *(uint8_t*)0x7fff001fef3d = t718;
    *(uint8_t*)0x7fff001fef3c = t719;
    *(uint8_t*)0x7fff001fef3b = t720;
    *(uint8_t*)0x7fff001fef3a = t721;
    *(uint8_t*)0x7fff001fef39 = t722;
    *(uint64_t*)0x7fff001fef38 = v9642;

    // 0x140ea5b00: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t723;
    *(uint8_t*)0x7fff001fef66 = t724;
    *(uint8_t*)0x7fff001fef65 = t725;
    *(uint8_t*)0x7fff001fef64 = t726;
    *(uint8_t*)0x7fff001fef63 = t727;
    *(uint8_t*)0x7fff001fef62 = t728;
    *(uint8_t*)0x7fff001fef61 = t729;
    *(uint64_t*)0x7fff001fef60 = v9818;

    // 0x140ea5b26: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t730;
    *(uint8_t*)0x7fff001fef96 = t731;
    *(uint8_t*)0x7fff001fef95 = t732;
    *(uint8_t*)0x7fff001fef94 = t733;
    *(uint8_t*)0x7fff001fef93 = t734;
    *(uint8_t*)0x7fff001fef92 = t735;
    *(uint8_t*)0x7fff001fef91 = t736;
    *(uint64_t*)0x7fff001fef90 = v9855;

    // 0x140ea5b42: mov qword ptr [rdi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t737;
    *(uint8_t*)0x7fff001fef9e = t738;
    *(uint8_t*)0x7fff001fef9d = t739;
    *(uint8_t*)0x7fff001fef9c = t740;
    *(uint8_t*)0x7fff001fef9b = t741;
    *(uint8_t*)0x7fff001fef9a = t742;
    *(uint8_t*)0x7fff001fef99 = t743;
    *(uint64_t*)0x7fff001fef98 = v9890;

    // 0x140ea5b79: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t744;
    *(uint8_t*)0x7fff001fefb6 = t745;
    *(uint8_t*)0x7fff001fefb5 = t746;
    *(uint8_t*)0x7fff001fefb4 = t747;
    *(uint8_t*)0x7fff001fefb3 = t748;
    *(uint8_t*)0x7fff001fefb2 = t749;
    *(uint8_t*)0x7fff001fefb1 = t750;
    *(uint64_t*)0x7fff001fefb0 = v9957;

    // 0x140ea5bde: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t751;
    *(uint8_t*)0x7fff001fefde = t752;
    *(uint8_t*)0x7fff001fefdd = t753;
    *(uint8_t*)0x7fff001fefdc = t754;
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint64_t*)0x7fff001fefd8 = v10068;

    // 0x140ea5c00: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10098;

    // 0x140ea5c35: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10151;

    // 0x1403f0449: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1403f044e;

    // 0x1403f0456: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1403f045a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t758;
    *(uint8_t*)0x7fff001feff6 = t759;
    *(uint8_t*)0x7fff001feff5 = t760;
    *(uint8_t*)0x7fff001feff4 = t761;
    *(uint8_t*)0x7fff001feff3 = t762;
    *(uint8_t*)0x7fff001feff2 = t763;
    *(uint8_t*)0x7fff001feff1 = t764;
    *(uint64_t*)0x7fff001feff0 = v10370;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t765;
    *(uint8_t*)0x7fff001fefee = t766;
    *(uint8_t*)0x7fff001fefed = t767;
    *(uint8_t*)0x7fff001fefec = t768;
    *(uint8_t*)0x7fff001fefeb = t769;
    *(uint8_t*)0x7fff001fefea = t770;
    *(uint8_t*)0x7fff001fefe9 = t771;
    *(uint64_t*)0x7fff001fefe8 = v10378;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint8_t*)0x7fff001fefe4 = t775;
    *(uint8_t*)0x7fff001fefe3 = t776;
    *(uint8_t*)0x7fff001fefe2 = t777;
    *(uint8_t*)0x7fff001fefe1 = t778;
    *(uint64_t*)0x7fff001fefe0 = v10410;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t779;
    *(uint8_t*)0x7fff001fefde = t780;
    *(uint8_t*)0x7fff001fefdd = t781;
    *(uint8_t*)0x7fff001fefdc = t782;
    *(uint8_t*)0x7fff001fefdb = t783;
    *(uint8_t*)0x7fff001fefda = t784;
    *(uint8_t*)0x7fff001fefd9 = t785;
    *(uint64_t*)0x7fff001fefd8 = v10408;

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
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;
```
