# Devirtualized pseudocode — chain driver_1403a1a2b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a1a2b` |
| seed | `0xe6d475170d1a64f` |
| insns_emulated | `4255` |
| expected_insns | `1310` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f634` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1560 |
| raw mem_writes | 8425 |
| stmts after lifting | 5573 |
| constant-only writes before fold | 3610 |
| constant-only writes after fold  | 3610 |
| byte-stores coalesced | 436 |
| stmts killed by DCE | 2742 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f636
```

## CSE common sub-expressions

```
    t1 = (v3522 + v3630)
    t2 = (v3825 - v3798)
    t3 = (v3818 + v3827)
    t4 = (v3843 + v3835)
    t5 = (v3468 + v3866)
    t6 = (v3890 - v3882)
    t7 = (v3906 + v3898)
    t8 = (v3866 + v3827)
    t9 = (v3924 + v3916)
   t10 = (v3926 + v3934)
   t11 = zext<?>(v4204)
   t12 = (v4205 ^ v4196)
   t13 = (v4207 & v4177)
   t14 = (v4616 ^ v4624)
   t15 = (v4626 - v4644)
   t16 = (v4660 + v4652)
   t17 = (v4410 ^ v4624)
   t18 = (v4720 >> 0x23)
   t19 = (v4738 ^ v4734)
   t20 = (v4740 * v4734)
   t21 = (v4751 >> 0x3c)
   t22 = (v4760 >> 0x20)
   t23 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t24 = (v4778 ^ v4776)
   t25 = (v4780 * v4776)
   t26 = (v4791 >> 0x3c)
   t27 = (v4811 >> 0x20)
   t28 = (v4813 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t29 = (v4769 ^ v4747)
   t30 = (v4827 * v4734)
   t31 = (v4820 ^ v4787)
   t32 = (v4838 * v4776)
   t33 = (v4845 ^ v4834)
   t34 = (v4856 + v4849)
   t35 = (v4868 ^ v4866)
   t36 = (v4870 * v4866)
   t37 = (v4881 >> 0x3c)
   t38 = (v4890 >> 0x20)
   t39 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t40 = (v4899 ^ v4877)
   t41 = (v4906 * v4866)
   t42 = (v4913 ^ v4834)
   t43 = (v4924 ^ v4917)
   t44 = (v4935 ^ v4933)
   t45 = (v4937 * v4933)
   t46 = (v4948 >> 0x3c)
   t47 = (v4957 >> 0x20)
   t48 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t49 = (v4966 ^ v4944)
   t50 = (v4973 * v4933)
   t51 = (v4980 ^ v4834)
   t52 = (v4991 ^ v4984)
   t53 = (v5147 - v5145)
   t54 = (v4727 + v5214)
   t55 = (v4993 | v4926)
   t56 = concat(0x0, ((v5297 == 1) ? 0x1 : 0x0))
   t57 = (v5303 ^ v5301)
   t58 = (v5307 * v5301)
   t59 = (v5318 >> 0x3c)
   t60 = (v5327 >> 0x20)
   t61 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t62 = (v5336 ^ v5314)
   t63 = (v5343 * v5301)
   t64 = (v5350 ^ v4834)
   t65 = concat(0x0, ((v5369 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5375)
   t67 = (v4858 * v5383)
   t68 = (v5495 - v5467)
   t69 = (v5517 - v5509)
   t70 = (v5527 + v5519)
   t71 = (v5962 - v5969)
   t72 = (v5985 + v5977)
   t73 = (v6146 - v6063)
   t74 = (v6477 - v6484)
   t75 = (v6494 + v6486)
   t76 = (v6508 ^ v6504)
   t77 = (v6510 * v6504)
   t78 = (v6521 >> 0x3c)
   t79 = (v6530 >> 0x20)
   t80 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
   t81 = (v6539 ^ v6517)
   t82 = (v6555 ^ v6553)
   t83 = (v6557 * v6553)
   t84 = (v6568 >> 0x3c)
   t85 = (v6577 >> 0x20)
   t86 = (v6579 >> (zext<64>(extract<7:0>(v6570)) & 0x3f))
   t87 = (v6546 * v6504)
   t88 = (v6586 ^ v6564)
   t89 = (v6597 * v6553)
   t90 = (v6604 ^ v6593)
   t91 = concat(extract<63:8>(v6564), ((v6647 == 1) ? 0x1 : 0x0))
   t92 = (v6667 ^ v6663)
   t93 = (v6669 * v6663)
   t94 = (v6680 >> 0x3c)
   t95 = (v6689 >> 0x20)
   t96 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
   t97 = (v4048 ^ v4624)
   t98 = (v6698 ^ v6676)
   t99 = (v6722 * v6663)
  t100 = (v6729 ^ v6593)
  t101 = concat(0x0, ((v6748 == 1) ? 0x1 : 0x0))
  t102 = (v6758 ^ v6756)
  t103 = (v6760 * v6756)
  t104 = (v6771 >> 0x3c)
  t105 = (v6780 >> 0x20)
  t106 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
  t107 = (v6789 ^ v6767)
  t108 = (v6813 * v6756)
  t109 = (v6820 ^ v6593)
  t110 = concat(0x0, (((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x612ce8aaf742b8, ((v6846 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, ((((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)) & ((v6846 == 1) ? 0x1 : 0x0)))
  t113 = -(v6484)
  t114 = (v7518 + v7510)
  t115 = (v7528 + v3375)
  t116 = (v7556 + v7554)
  t117 = concat(0x1ff1, (0x1 | ((((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)) & ((v6846 == 1) ? 0x1 : 0x0))))
  t118 = zext<?>(v7581)
  t119 = (v7616 - v3310)
  t120 = (v7618 * v7686)
  t121 = (v7693 + v4147)
  t122 = (v7881 * v7883)
  t123 = (v7885 + v3403)
  t124 = (v7908 - v7906)
  t125 = (v7910 * v7697)
  t126 = (v7918 + v7906)
  t127 = (v7932 * v7883)
  t128 = (v8075 + v7934)
  t129 = (v8111 - v8102)
  t130 = (v8113 + v8123)
  t131 = (v8141 * v8109)
  t132 = (v8143 - v8121)
  t133 = (v8158 - v8137)
  t134 = (v8174 + v8166)
  t135 = (v8125 - v8137)
  t136 = (v8137 + v8206)
  t137 = concat(0x0, ((v6647 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, ((((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)) & ((v6748 == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, (0x1 | ((((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)) & ((v6748 == 1) ? 0x1 : 0x0))))
  t141 = zext<?>(v8471)
  t142 = (v8590 * v8594)
  t143 = (v8602 * v8600)
  t144 = (v8588 - v8596)
  t145 = (v8616 - v8578)
  t146 = (v8618 + v8604)
  t147 = (v8636 - v8596)
  t148 = (v8668 + v8666)
  t149 = (v8608 + v8592)
  t150 = (v8692 - v8596)
  t151 = (v8688 + v8694)
  t152 = (v8694 + v8686)
  t153 = (v8596 + v5247)
  t154 = (v8884 ^ v8892)
  t155 = (v8901 * v8894)
  t156 = (v8907 * v8909)
  t157 = (v8903 + v8915)
  t158 = (v8915 * v8909)
  t159 = (v8919 + v8903)
  t160 = (v8911 + v8933)
  t161 = (v8923 - v8933)
  t162 = (v8917 - v8933)
  t163 = (v9006 - v9008)
  t164 = (v9018 + v9008)
  t165 = (v9041 - v8121)
  t166 = (v9043 + v9051)
  t167 = (v9088 + v8206)
  t168 = (v9111 - v9113)
  t169 = (v9115 * v7686)
  t170 = (v9123 + v9113)
  t171 = (v9244 * v8594)
  t172 = (v9250 * v8594)
  t173 = (v9252 + v9256)
  t174 = (v9272 + v9264)
  t175 = (v9294 + v9286)
  t176 = (v9256 + v9308)
  t177 = (v9336 + v9328)
  t178 = (v9358 + v9350)
  t179 = (v9246 + v3429)
  t180 = (v9420 + v7595)
  t181 = (v9436 + v9428)
  t182 = zext<?>(v10254)
  t183 = zext<?>(v10331)
  t184 = zext<?>(v10408)
  t185 = zext<?>(v10561)
  t186 = zext<?>(v10790)
  t187 = zext<?>(v10829)
  t188 = zext<?>(v10906)
  t189 = zext<?>(v11021)
  t190 = zext<?>(v11060)
  t191 = zext<?>(v11099)
  t192 = (v11454 ^ v11440)
  t193 = zext<?>(v12559)
  t194 = zext<?>(v12712)
  t195 = zext<?>(v12941)
  t196 = zext<?>(v12980)
  t197 = zext<?>(v13171)
  t198 = zext<?>(v13248)
  t199 = (v13558 ^ v13406)
  t200 = (v13624 ^ v13406)
  t201 = (v13663 ^ v13406)
  t202 = (v13887 * v13885)
  t203 = (v13893 >> 0x20)
  t204 = (v13902 >> 0x3c)
  t205 = (v13895 >> (zext<64>(extract<7:0>(v13904)) & 0x3f))
  t206 = (v13911 ^ v13889)
  t207 = (v13918 * v13885)
  t208 = (v13925 ^ v13883)
  t209 = (v13936 * v13929)
  t210 = (v13942 ^ v13883)
  t211 = (v13944 ^ v13938)
  t212 = (v13958 * v13929)
  t213 = (v13964 ^ v13960)
  t214 = (v13973 * v13929)
  t215 = (v13979 - v13975)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v3388)
  t301 = extract<55:48>(v3388)
  t302 = extract<47:40>(v3388)
  t303 = extract<39:32>(v3388)
  t304 = extract<31:24>(v3388)
  t305 = extract<23:16>(v3388)
  t306 = extract<15:8>(v3388)
  t307 = extract<63:56>(v3403)
  t308 = extract<55:48>(v3403)
  t309 = extract<47:40>(v3403)
  t310 = extract<39:32>(v3403)
  t311 = extract<31:24>(v3403)
  t312 = extract<23:16>(v3403)
  t313 = extract<15:8>(v3403)
  t314 = extract<63:56>(v3416)
  t315 = extract<55:48>(v3416)
  t316 = extract<47:40>(v3416)
  t317 = extract<39:32>(v3416)
  t318 = extract<31:24>(v3416)
  t319 = extract<23:16>(v3416)
  t320 = extract<15:8>(v3416)
  t321 = extract<63:56>(v3470)
  t322 = extract<55:48>(v3470)
  t323 = extract<47:40>(v3470)
  t324 = extract<39:32>(v3470)
  t325 = extract<31:24>(v3470)
  t326 = extract<23:16>(v3470)
  t327 = extract<15:8>(v3470)
  t328 = extract<63:56>(v3483)
  t329 = extract<55:48>(v3483)
  t330 = extract<47:40>(v3483)
  t331 = extract<39:32>(v3483)
  t332 = extract<31:24>(v3483)
  t333 = extract<23:16>(v3483)
  t334 = extract<15:8>(v3483)
  t335 = extract<63:56>(v3496)
  t336 = extract<55:48>(v3496)
  t337 = extract<47:40>(v3496)
  t338 = extract<39:32>(v3496)
  t339 = extract<31:24>(v3496)
  t340 = extract<23:16>(v3496)
  t341 = extract<15:8>(v3496)
  t342 = extract<63:56>(v3509)
  t343 = extract<55:48>(v3509)
  t344 = extract<47:40>(v3509)
  t345 = extract<39:32>(v3509)
  t346 = extract<31:24>(v3509)
  t347 = extract<23:16>(v3509)
  t348 = extract<15:8>(v3509)
  t349 = extract<63:56>(v3649)
  t350 = extract<55:48>(v3649)
  t351 = extract<47:40>(v3649)
  t352 = extract<39:32>(v3649)
  t353 = extract<31:24>(v3649)
  t354 = extract<23:16>(v3649)
  t355 = extract<15:8>(v3649)
  t356 = extract<63:56>(v3845)
  t357 = extract<55:48>(v3845)
  t358 = extract<47:40>(v3845)
  t359 = extract<39:32>(v3845)
  t360 = extract<31:24>(v3845)
  t361 = extract<23:16>(v3845)
  t362 = extract<15:8>(v3845)
  t363 = extract<63:56>(v3938)
  t364 = extract<55:48>(v3938)
  t365 = extract<47:40>(v3938)
  t366 = extract<39:32>(v3938)
  t367 = extract<31:24>(v3938)
  t368 = extract<23:16>(v3938)
  t369 = extract<15:8>(v3938)
  t370 = extract<31:0>(v3483)
  t371 = extract<63:56>(v4214)
  t372 = extract<55:48>(v4214)
  t373 = extract<47:40>(v4214)
  t374 = extract<39:32>(v4214)
  t375 = extract<31:24>(v4214)
  t376 = extract<23:16>(v4214)
  t377 = extract<15:8>(v4214)
  t378 = extract<63:56>(v4626)
  t379 = extract<55:48>(v4626)
  t380 = extract<47:40>(v4626)
  t381 = extract<39:32>(v4626)
  t382 = extract<31:24>(v4626)
  t383 = extract<23:16>(v4626)
  t384 = extract<15:8>(v4626)
  t385 = extract<63:56>((v4048 ^ v4624))
  t386 = extract<55:48>((v4048 ^ v4624))
  t387 = extract<47:40>((v4048 ^ v4624))
  t388 = extract<39:32>((v4048 ^ v4624))
  t389 = extract<31:24>((v4048 ^ v4624))
  t390 = extract<23:16>((v4048 ^ v4624))
  t391 = extract<15:8>((v4048 ^ v4624))
  t392 = extract<63:56>(v5163)
  t393 = extract<55:48>(v5163)
  t394 = extract<47:40>(v5163)
  t395 = extract<39:32>(v5163)
  t396 = extract<31:24>(v5163)
  t397 = extract<23:16>(v5163)
  t398 = extract<15:8>(v5163)
  t399 = (v5354 - v5361)
  t400 = (extract<31:0>(v5373) & extract<31:0>(v5299))
  t401 = extract<63:56>(v5376)
  t402 = extract<55:48>(v5376)
  t403 = extract<47:40>(v5376)
  t404 = extract<39:32>(v5376)
  t405 = extract<31:24>(v5375)
  t406 = extract<23:16>(v5375)
  t407 = extract<15:8>(v5375)
  t408 = extract<63:56>(v6063)
  t409 = extract<55:48>(v6063)
  t410 = extract<47:40>(v6063)
  t411 = extract<39:32>(v6063)
  t412 = extract<31:24>(v6063)
  t413 = extract<23:16>(v6063)
  t414 = extract<15:8>(v6063)
  t415 = (v6632 - v6639)
  t416 = ((v6647 == 1) ? 0x1 : 0x0)
  t417 = extract<63:56>(v6709)
  t418 = extract<55:48>(v6709)
  t419 = extract<47:40>(v6709)
  t420 = extract<39:32>(v6709)
  t421 = extract<31:24>(v6709)
  t422 = extract<23:16>(v6709)
  t423 = extract<15:8>(v6709)
  t424 = (v6733 - v6740)
  t425 = extract<63:56>(v6800)
  t426 = extract<55:48>(v6800)
  t427 = extract<47:40>(v6800)
  t428 = extract<39:32>(v6800)
  t429 = extract<31:24>(v6800)
  t430 = extract<23:16>(v6800)
  t431 = extract<15:8>(v6800)
  t432 = (v6824 - v6838)
  t433 = (0x1 | ((((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)) & ((v6846 == 1) ? 0x1 : 0x0)))
  t434 = zext<?>(v7580)
  t435 = extract<63:56>(v7595)
  t436 = extract<55:48>(v7595)
  t437 = extract<47:40>(v7595)
  t438 = extract<39:32>(v7595)
  t439 = extract<31:24>(v7595)
  t440 = extract<23:16>(v7595)
  t441 = extract<15:8>(v7595)
  t442 = extract<63:56>(v7686)
  t443 = extract<55:48>(v7686)
  t444 = extract<47:40>(v7686)
  t445 = extract<39:32>(v7686)
  t446 = extract<63:56>(v7710)
  t447 = extract<55:48>(v7710)
  t448 = extract<47:40>(v7710)
  t449 = extract<39:32>(v7710)
  t450 = extract<31:24>(v7710)
  t451 = extract<23:16>(v7710)
  t452 = extract<15:8>(v7710)
  t453 = extract<63:56>(v7603)
  t454 = extract<55:48>(v7603)
  t455 = extract<47:40>(v7603)
  t456 = extract<39:32>(v7603)
  t457 = extract<31:24>(v7603)
  t458 = extract<23:16>(v7603)
  t459 = extract<15:8>(v7603)
  t460 = extract<63:56>(v7960)
  t461 = extract<55:48>(v7960)
  t462 = extract<47:40>(v7960)
  t463 = extract<39:32>(v7960)
  t464 = extract<31:24>(v7960)
  t465 = extract<23:16>(v7960)
  t466 = extract<15:8>(v7960)
  t467 = extract<63:56>(v7930)
  t468 = extract<55:48>(v7930)
  t469 = extract<47:40>(v7930)
  t470 = extract<39:32>(v7930)
  t471 = extract<31:24>(v7930)
  t472 = extract<23:16>(v7930)
  t473 = extract<15:8>(v7930)
  t474 = extract<63:56>(v8079)
  t475 = extract<55:48>(v8079)
  t476 = extract<47:40>(v8079)
  t477 = extract<39:32>(v8079)
  t478 = extract<31:24>(v8079)
  t479 = extract<23:16>(v8079)
  t480 = extract<15:8>(v8079)
  t481 = (0x1 | ((((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)) & ((v6748 == 1) ? 0x1 : 0x0)))
  t482 = zext<?>(v8470)
  t483 = extract<63:56>(v8252)
  t484 = extract<55:48>(v8252)
  t485 = extract<47:40>(v8252)
  t486 = extract<39:32>(v8252)
  t487 = extract<31:24>(v8252)
  t488 = extract<23:16>(v8252)
  t489 = extract<15:8>(v8252)
  t490 = extract<63:56>(v8854)
  t491 = extract<55:48>(v8854)
  t492 = extract<47:40>(v8854)
  t493 = extract<39:32>(v8854)
  t494 = extract<31:24>(v8854)
  t495 = extract<23:16>(v8854)
  t496 = extract<15:8>(v8854)
  t497 = extract<63:56>(v8987)
  t498 = extract<55:48>(v8987)
  t499 = extract<47:40>(v8987)
  t500 = extract<39:32>(v8987)
  t501 = extract<31:24>(v8987)
  t502 = extract<23:16>(v8987)
  t503 = extract<15:8>(v8987)
  t504 = extract<63:56>(v9022)
  t505 = extract<55:48>(v9022)
  t506 = extract<47:40>(v9022)
  t507 = extract<39:32>(v9022)
  t508 = extract<31:24>(v9022)
  t509 = extract<23:16>(v9022)
  t510 = extract<15:8>(v9022)
  t511 = extract<63:56>(v9092)
  t512 = extract<55:48>(v9092)
  t513 = extract<47:40>(v9092)
  t514 = extract<39:32>(v9092)
  t515 = extract<31:24>(v9092)
  t516 = extract<23:16>(v9092)
  t517 = extract<15:8>(v9092)
  t518 = extract<63:56>(v9127)
  t519 = extract<55:48>(v9127)
  t520 = extract<47:40>(v9127)
  t521 = extract<39:32>(v9127)
  t522 = extract<31:24>(v9127)
  t523 = extract<23:16>(v9127)
  t524 = extract<15:8>(v9127)
  t525 = extract<63:56>(v9474)
  t526 = extract<55:48>(v9474)
  t527 = extract<47:40>(v9474)
  t528 = extract<39:32>(v9474)
  t529 = extract<31:24>(v9474)
  t530 = extract<23:16>(v9474)
  t531 = extract<15:8>(v9474)
  t532 = extract<63:56>(v9480)
  t533 = extract<55:48>(v9480)
  t534 = extract<47:40>(v9480)
  t535 = extract<39:32>(v9480)
  t536 = extract<31:24>(v9480)
  t537 = extract<23:16>(v9480)
  t538 = extract<15:8>(v9480)
  t539 = extract<63:56>(v9486)
  t540 = extract<55:48>(v9486)
  t541 = extract<47:40>(v9486)
  t542 = extract<39:32>(v9486)
  t543 = extract<31:24>(v9486)
  t544 = extract<23:16>(v9486)
  t545 = extract<15:8>(v9486)
  t546 = extract<63:56>(v9494)
  t547 = extract<55:48>(v9494)
  t548 = extract<47:40>(v9494)
  t549 = extract<39:32>(v9494)
  t550 = extract<31:24>(v9494)
  t551 = extract<23:16>(v9494)
  t552 = extract<15:8>(v9494)
  t553 = extract<63:56>(v9506)
  t554 = extract<55:48>(v9506)
  t555 = extract<47:40>(v9506)
  t556 = extract<39:32>(v9506)
  t557 = extract<31:24>(v9506)
  t558 = extract<23:16>(v9506)
  t559 = extract<15:8>(v9506)
  t560 = extract<63:56>(v9774)
  t561 = extract<55:48>(v9774)
  t562 = extract<47:40>(v9774)
  t563 = extract<39:32>(v9774)
  t564 = extract<31:24>(v9774)
  t565 = extract<23:16>(v9774)
  t566 = extract<15:8>(v9774)
  t567 = extract<63:56>(v9821)
  t568 = extract<55:48>(v9821)
  t569 = extract<47:40>(v9821)
  t570 = extract<39:32>(v9821)
  t571 = extract<31:24>(v9821)
  t572 = extract<23:16>(v9821)
  t573 = extract<15:8>(v9821)
  t574 = extract<63:56>(v9524)
  t575 = extract<55:48>(v9524)
  t576 = extract<47:40>(v9524)
  t577 = extract<39:32>(v9524)
  t578 = extract<31:24>(v9524)
  t579 = extract<23:16>(v9524)
  t580 = extract<15:8>(v9524)
  t581 = extract<63:56>(v9504)
  t582 = extract<55:48>(v9504)
  t583 = extract<47:40>(v9504)
  t584 = extract<39:32>(v9504)
  t585 = extract<31:24>(v9504)
  t586 = extract<23:16>(v9504)
  t587 = extract<15:8>(v9504)
  t588 = extract<63:56>(v9899)
  t589 = extract<55:48>(v9899)
  t590 = extract<47:40>(v9899)
  t591 = extract<39:32>(v9899)
  t592 = extract<31:24>(v9899)
  t593 = extract<23:16>(v9899)
  t594 = extract<15:8>(v9899)
  t595 = extract<63:56>(v9508)
  t596 = extract<55:48>(v9508)
  t597 = extract<47:40>(v9508)
  t598 = extract<39:32>(v9508)
  t599 = extract<31:24>(v9508)
  t600 = extract<23:16>(v9508)
  t601 = extract<15:8>(v9508)
  t602 = extract<63:56>(v9510)
  t603 = extract<55:48>(v9510)
  t604 = extract<47:40>(v9510)
  t605 = extract<39:32>(v9510)
  t606 = extract<31:24>(v9510)
  t607 = extract<23:16>(v9510)
  t608 = extract<15:8>(v9510)
  t609 = extract<63:56>(v9516)
  t610 = extract<55:48>(v9516)
  t611 = extract<47:40>(v9516)
  t612 = extract<39:32>(v9516)
  t613 = extract<31:24>(v9516)
  t614 = extract<23:16>(v9516)
  t615 = extract<15:8>(v9516)
  t616 = extract<63:56>(v9896)
  t617 = extract<55:48>(v9896)
  t618 = extract<47:40>(v9896)
  t619 = extract<39:32>(v9896)
  t620 = extract<31:24>(v9896)
  t621 = extract<23:16>(v9896)
  t622 = extract<15:8>(v9896)
  t623 = extract<63:56>(v9526)
  t624 = extract<55:48>(v9526)
  t625 = extract<47:40>(v9526)
  t626 = extract<39:32>(v9526)
  t627 = extract<31:24>(v9526)
  t628 = extract<23:16>(v9526)
  t629 = extract<15:8>(v9526)
  t630 = extract<63:56>(v9530)
  t631 = extract<55:48>(v9530)
  t632 = extract<47:40>(v9530)
  t633 = extract<39:32>(v9530)
  t634 = extract<31:24>(v9530)
  t635 = extract<23:16>(v9530)
  t636 = extract<15:8>(v9530)
  t637 = concat(v9587, v9588, v9589, v9590, v9591, v9592, v9593, v9594, v9568, v9569, v9570, v9571, v9572, v9573, v9574, v9575)
  t638 = concat(v9617, v9618, v9619, v9620, v9621, v9622, v9623, v9624, v9598, v9599, v9600, v9601, v9602, v9603, v9604, v9605)
  t639 = concat(v9658, v9659, v9660, v9661, v9662, v9663, v9664, v9665, v9647, v9648, v9649, v9650, v9651, v9652, v9653, v9654)
  t640 = concat(v9764, v9765, v9766, v9767, v9768, v9769, v9770, v9771, v9726, v9727, v9728, v9729, v9730, v9731, v9732, v9733)
  t641 = concat(v9954, v9955, v9956, v9957, v9958, v9959, v9960, v9961, v9943, v9944, v9945, v9946, v9947, v9948, v9949, v9950)
  t642 = concat(v9976, v9977, v9978, v9979, v9980, v9981, v9982, v9983, v9965, v9966, v9967, v9968, v9969, v9970, v9971, v9972)
  t643 = concat(v10017, v10018, v10019, v10020, v10021, v10022, v10023, v10024, v9998, v9999, v10000, v10001, v10002, v10003, v10004, v10005)
  t644 = concat(v10077, v10078, v10079, v10080, v10081, v10082, v10083, v10084, v10058, v10059, v10060, v10061, v10062, v10063, v10064, v10065)
  t645 = concat(v10107, v10108, v10109, v10110, v10111, v10112, v10113, v10114, v10088, v10089, v10090, v10091, v10092, v10093, v10094, v10095)
  t646 = concat(v10118, v10119, v10120, v10121, v10122, v10123, v10124, v10125, v10099, v10100, v10101, v10102, v10103, v10104, v10105, v10106)
  t647 = extract<63:56>(v11243)
  t648 = extract<55:48>(v11243)
  t649 = extract<47:40>(v11243)
  t650 = extract<39:32>(v11243)
  t651 = extract<31:24>(v11243)
  t652 = extract<23:16>(v11243)
  t653 = extract<15:8>(v11243)
  t654 = extract<63:56>(v11235)
  t655 = extract<55:48>(v11235)
  t656 = extract<47:40>(v11235)
  t657 = extract<39:32>(v11235)
  t658 = extract<31:24>(v11235)
  t659 = extract<23:16>(v11235)
  t660 = extract<15:8>(v11235)
  t661 = extract<63:56>(v11237)
  t662 = extract<55:48>(v11237)
  t663 = extract<47:40>(v11237)
  t664 = extract<39:32>(v11237)
  t665 = extract<31:24>(v11237)
  t666 = extract<23:16>(v11237)
  t667 = extract<15:8>(v11237)
  t668 = extract<63:56>(v11247)
  t669 = extract<55:48>(v11247)
  t670 = extract<47:40>(v11247)
  t671 = extract<39:32>(v11247)
  t672 = extract<31:24>(v11247)
  t673 = extract<23:16>(v11247)
  t674 = extract<15:8>(v11247)
  t675 = extract<63:56>(v11245)
  t676 = extract<55:48>(v11245)
  t677 = extract<47:40>(v11245)
  t678 = extract<39:32>(v11245)
  t679 = extract<31:24>(v11245)
  t680 = extract<23:16>(v11245)
  t681 = extract<15:8>(v11245)
  t682 = extract<63:56>(v11233)
  t683 = extract<55:48>(v11233)
  t684 = extract<47:40>(v11233)
  t685 = extract<39:32>(v11233)
  t686 = extract<31:24>(v11233)
  t687 = extract<23:16>(v11233)
  t688 = extract<15:8>(v11233)
  t689 = extract<63:56>(v11497)
  t690 = extract<55:48>(v11497)
  t691 = extract<47:40>(v11497)
  t692 = extract<39:32>(v11497)
  t693 = extract<31:24>(v11497)
  t694 = extract<23:16>(v11497)
  t695 = extract<15:8>(v11497)
  t696 = extract<63:56>(v11503)
  t697 = extract<55:48>(v11503)
  t698 = extract<47:40>(v11503)
  t699 = extract<39:32>(v11503)
  t700 = extract<31:24>(v11503)
  t701 = extract<23:16>(v11503)
  t702 = extract<15:8>(v11503)
  t703 = extract<63:56>(v11586)
  t704 = extract<55:48>(v11586)
  t705 = extract<47:40>(v11586)
  t706 = extract<39:32>(v11586)
  t707 = extract<31:24>(v11586)
  t708 = extract<23:16>(v11586)
  t709 = extract<15:8>(v11586)
  t710 = extract<63:56>(v11639)
  t711 = extract<55:48>(v11639)
  t712 = extract<47:40>(v11639)
  t713 = extract<39:32>(v11639)
  t714 = extract<31:24>(v11639)
  t715 = extract<23:16>(v11639)
  t716 = extract<15:8>(v11639)
  t717 = extract<63:56>(v11647)
  t718 = extract<55:48>(v11647)
  t719 = extract<47:40>(v11647)
  t720 = extract<39:32>(v11647)
  t721 = extract<31:24>(v11647)
  t722 = extract<23:16>(v11647)
  t723 = extract<15:8>(v11647)
  t724 = extract<63:56>(v11677)
  t725 = extract<55:48>(v11677)
  t726 = extract<47:40>(v11677)
  t727 = extract<39:32>(v11677)
  t728 = extract<31:24>(v11677)
  t729 = extract<23:16>(v11677)
  t730 = extract<15:8>(v11677)
  t731 = extract<63:56>(v11657)
  t732 = extract<55:48>(v11657)
  t733 = extract<47:40>(v11657)
  t734 = extract<39:32>(v11657)
  t735 = extract<31:24>(v11657)
  t736 = extract<23:16>(v11657)
  t737 = extract<15:8>(v11657)
  t738 = extract<63:56>(v11661)
  t739 = extract<55:48>(v11661)
  t740 = extract<47:40>(v11661)
  t741 = extract<39:32>(v11661)
  t742 = extract<31:24>(v11661)
  t743 = extract<23:16>(v11661)
  t744 = extract<15:8>(v11661)
  t745 = extract<63:56>(v11663)
  t746 = extract<55:48>(v11663)
  t747 = extract<47:40>(v11663)
  t748 = extract<39:32>(v11663)
  t749 = extract<31:24>(v11663)
  t750 = extract<23:16>(v11663)
  t751 = extract<15:8>(v11663)
  t752 = extract<63:56>(v12049)
  t753 = extract<55:48>(v12049)
  t754 = extract<47:40>(v12049)
  t755 = extract<39:32>(v12049)
  t756 = extract<31:24>(v12049)
  t757 = extract<23:16>(v12049)
  t758 = extract<15:8>(v12049)
  t759 = extract<63:56>(v11683)
  t760 = extract<55:48>(v11683)
  t761 = extract<47:40>(v11683)
  t762 = extract<39:32>(v11683)
  t763 = extract<31:24>(v11683)
  t764 = extract<23:16>(v11683)
  t765 = extract<15:8>(v11683)
  t766 = concat(v11811, v11812, v11813, v11814, v11815, v11816, v11817, v11818, v11800, v11801, v11802, v11803, v11804, v11805, v11806, v11807)
  t767 = concat(v11917, v11918, v11919, v11920, v11921, v11922, v11923, v11924, v11879, v11880, v11881, v11882, v11883, v11884, v11885, v11886)
  t768 = concat(v12107, v12108, v12109, v12110, v12111, v12112, v12113, v12114, v12096, v12097, v12098, v12099, v12100, v12101, v12102, v12103)
  t769 = concat(v12129, v12130, v12131, v12132, v12133, v12134, v12135, v12136, v12118, v12119, v12120, v12121, v12122, v12123, v12124, v12125)
  t770 = concat(v12230, v12231, v12232, v12233, v12234, v12235, v12236, v12237, v12211, v12212, v12213, v12214, v12215, v12216, v12217, v12218)
  t771 = concat(v12271, v12272, v12273, v12274, v12275, v12276, v12277, v12278, v12252, v12253, v12254, v12255, v12256, v12257, v12258, v12259)
  t772 = extract<63:56>(v13398)
  t773 = extract<55:48>(v13398)
  t774 = extract<47:40>(v13398)
  t775 = extract<39:32>(v13398)
  t776 = extract<31:24>(v13398)
  t777 = extract<23:16>(v13398)
  t778 = extract<15:8>(v13398)
  t779 = extract<63:56>(v13388)
  t780 = extract<55:48>(v13388)
  t781 = extract<47:40>(v13388)
  t782 = extract<39:32>(v13388)
  t783 = extract<31:24>(v13388)
  t784 = extract<23:16>(v13388)
  t785 = extract<15:8>(v13388)
  t786 = extract<63:56>(v13396)
  t787 = extract<55:48>(v13396)
  t788 = extract<47:40>(v13396)
  t789 = extract<39:32>(v13396)
  t790 = extract<31:24>(v13396)
  t791 = extract<23:16>(v13396)
  t792 = extract<15:8>(v13396)
  t793 = extract<63:56>(v13390)
  t794 = extract<55:48>(v13390)
  t795 = extract<47:40>(v13390)
  t796 = extract<39:32>(v13390)
  t797 = extract<31:24>(v13390)
  t798 = extract<23:16>(v13390)
  t799 = extract<15:8>(v13390)
  t800 = extract<63:56>(v13402)
  t801 = extract<55:48>(v13402)
  t802 = extract<47:40>(v13402)
  t803 = extract<39:32>(v13402)
  t804 = extract<31:24>(v13402)
  t805 = extract<23:16>(v13402)
  t806 = extract<15:8>(v13402)
  t807 = extract<63:56>(v13560)
  t808 = extract<55:48>(v13560)
  t809 = extract<47:40>(v13560)
  t810 = extract<39:32>(v13560)
  t811 = extract<31:24>(v13560)
  t812 = extract<23:16>(v13560)
  t813 = extract<15:8>(v13560)
  t814 = extract<63:56>(v13626)
  t815 = extract<55:48>(v13626)
  t816 = extract<47:40>(v13626)
  t817 = extract<39:32>(v13626)
  t818 = extract<31:24>(v13626)
  t819 = extract<23:16>(v13626)
  t820 = extract<15:8>(v13626)
  t821 = extract<63:56>(v13665)
  t822 = extract<55:48>(v13665)
  t823 = extract<47:40>(v13665)
  t824 = extract<39:32>(v13665)
  t825 = extract<31:24>(v13665)
  t826 = extract<23:16>(v13665)
  t827 = extract<15:8>(v13665)
  t828 = extract<63:56>(v13699)
  t829 = extract<55:48>(v13699)
  t830 = extract<47:40>(v13699)
  t831 = extract<39:32>(v13699)
  t832 = extract<31:24>(v13699)
  t833 = extract<23:16>(v13699)
  t834 = extract<15:8>(v13699)
  t835 = extract<63:56>(v13809)
  t836 = extract<55:48>(v13809)
  t837 = extract<47:40>(v13809)
  t838 = extract<39:32>(v13809)
  t839 = extract<31:24>(v13809)
  t840 = extract<23:16>(v13809)
  t841 = extract<15:8>(v13809)
  t842 = extract<7:0>(v13975)
  t843 = (0x2 * extract<7:0>(v13975))
  t844 = (0x3 * extract<7:0>(v13975))
  t845 = (0x4 * extract<7:0>(v13975))
  t846 = (0x5 * extract<7:0>(v13975))
  t847 = (0x6 * extract<7:0>(v13975))
  t848 = (0x7 * extract<7:0>(v13975))
  t849 = (0x8 * extract<7:0>(v13975))
  t850 = (0x9 * extract<7:0>(v13975))
  t851 = (0xa * extract<7:0>(v13975))
  t852 = (0xb * extract<7:0>(v13975))
  t853 = (0xc * extract<7:0>(v13975))
  t854 = (0xd * extract<7:0>(v13975))
  t855 = (0xe * extract<7:0>(v13975))
  t856 = (0xf * extract<7:0>(v13975))
  t857 = (0x10 * extract<7:0>(v13975))
  t858 = (0x11 * extract<7:0>(v13975))
  t859 = (0x12 * extract<7:0>(v13975))
  t860 = (0x13 * extract<7:0>(v13975))
  t861 = (0x14 * extract<7:0>(v13975))
  t862 = (0x15 * extract<7:0>(v13975))
  t863 = (0x16 * extract<7:0>(v13975))
  t864 = (0x17 * extract<7:0>(v13975))
  t865 = (0x18 * extract<7:0>(v13975))
  t866 = (0x19 * extract<7:0>(v13975))
  t867 = (0x1a * extract<7:0>(v13975))
  t868 = (0x1b * extract<7:0>(v13975))
  t869 = (0x1c * extract<7:0>(v13975))
  t870 = (0x1d * extract<7:0>(v13975))
  t871 = (0x1e * extract<7:0>(v13975))
  t872 = (0x1f * extract<7:0>(v13975))
  t873 = (0x20 * extract<7:0>(v13975))
  t874 = (0x21 * extract<7:0>(v13975))
  t875 = (0x22 * extract<7:0>(v13975))
  t876 = (0x23 * extract<7:0>(v13975))
  t877 = (0x24 * extract<7:0>(v13975))
  t878 = (0x25 * extract<7:0>(v13975))
  t879 = (0x26 * extract<7:0>(v13975))
  t880 = (0x27 * extract<7:0>(v13975))
  t881 = (0x28 * extract<7:0>(v13975))
  t882 = (0x29 * extract<7:0>(v13975))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14007d7bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f3e5f1: mov rbp, rsp
    rbp = v2770;

    // 0x141f3e5fb: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141f3e603: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141f3e612: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141f3e64b: mov r8, rcx
    r8 = v2838;

    // 0x141f3e64e: mov r10, rcx
    r10 = v2838;

    // 0x141f3e651: xor r8, rsi
    r8 = v2840;

    // 0x141f3e658: mov rcx, r8
    rcx = v2853;

    // 0x141f3e65f: mov r9, r8
    r9 = v2853;

    // 0x141f3e66c: mov r11, r9
    r11 = v2882;

    // 0x141f3e679: mov r9, r10
    r9 = v2844;

    // 0x141f3e67c: mov rbx, r10
    rbx = v2844;

    // 0x141f3e67f: xor r9, r8
    r9 = v2891;

    // 0x141f3e686: mov rcx, r9
    rcx = v2904;

    // 0x141f3e68d: mov r10, r9
    r10 = v2904;

    // 0x141f3e6d1: mov r8, rbx
    r8 = v2895;

    // 0x141f3e6d4: mov r13, rbx
    r13 = v2895;

    // 0x141f3e6db: xor r8, rsi
    r8 = v2993;

    // 0x141f3e6e2: mov rcx, r8
    rcx = v3017;

    // 0x141f3e6e9: mov r9, r8
    r9 = v3017;

    // 0x141f3e6fa: mov rbx, r11
    rbx = v2933;

    // 0x141f3e730: mov r8, r13
    r8 = v2997;

    // 0x141f3e733: xor r8, rsi
    r8 = v3115;

    // 0x141f3e73a: mov rcx, r8
    rcx = v3126;

    // 0x141f3e741: mov r9, r8
    r9 = v3126;

    // 0x141f3e77e: mov r8, rsi
    r8 = v3168;

    // 0x141f3e788: imul rsi, r8
    rsi = v3220;

    // 0x141f3e78c: mov r13, r8
    r13 = v3213;

    // 0x141f3e7a3: mov r9, r8
    r9 = v3245;

    // 0x141f3e7d2: mov rcx, r14
    rcx = v2807;

    // 0x141f3e7e4: mov rbx, r15
    rbx = v2792;

    // 0x141f3e800: imul rdi, rsi
    rdi = v3328;

    // 0x141f3e807: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141f3e812: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141f3e823: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141f3e82c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141f3e83b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141f3e868: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141f3e870: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141f3e87f: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141f3e88e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141f3e89d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141f3e8ac: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141f3e8dd: imul r8, r13
    r8 = v3556;

    // 0x141f3e8ed: imul rdi, rsi
    rdi = v3570;

    // 0x141f3e920: add r14, rdx
    r14 = t1;

    // 0x141f3e934: mov r8, r10
    r8 = v3401;

    // 0x141f3e937: mov r15, r10
    r15 = v3401;

    // 0x141f3e952: mov r14, r8
    r14 = v3718;

    // 0x141f3e95c: mov r14, r15
    r14 = v3681;

    // 0x141f3e992: add rdx, r15
    rdx = v3800;

    // 0x141f3e9a2: mov r10, r9
    r10 = v3468;

    // 0x141f3e9a5: sub r10, r8
    r10 = t2;

    // 0x141f3e9a8: add r14, r10
    r14 = t3;

    // 0x141f3e9b5: add r8, r14
    r8 = t4;

    // 0x141f3e9d6: add r9, r14
    r9 = t5;

    // 0x141f3e9dc: sub r15, r9
    r15 = t6;

    // 0x141f3e9e9: add r9, r15
    r9 = t7;

    // 0x141f3e9ec: add r14, r10
    r14 = t8;

    // 0x141f3e9f9: add r8, r14
    r8 = t9;

    // 0x141f3e9fc: imul r9, r13
    r9 = v3908;

    // 0x141f3ea00: add r8, r9
    r8 = t10;

    // 0x141f3ea25: imul r10, r13
    r10 = v3976;

    // 0x141f3ea2f: imul r9, rsi
    r9 = v3990;

    // 0x141f3ea6e: mov r9, rax
    r9 = v2820;

    // 0x141f3ea91: imul r10, r13
    r10 = v4088;

    // 0x141f3eae4: mov esi, dword ptr [rbp - 0xd8]
    rsi = t11;

    // 0x141f3eaea: xor rsi, r9
    rsi = t12;

    // 0x141f3eaed: and rsi, rdi
    rsi = t13;

    // 0x141f3eb01: mov rdi, rax
    rdi = v2820;

    // 0x141f3eb31: imul r9, r13
    r9 = v4253;

    // 0x141f3eb35: mov r8, r13
    r8 = v3226;

    // 0x141f3eb3f: mov r13, qword ptr [rbp - 0x110]
    r13 = v3277;

    // 0x141f3eb4a: mov rsi, r11
    rsi = v3312;

    // 0x141f3eb50: sub rsi, rdi
    rsi = v4321;

    // 0x141f3eb67: add r10, rdi
    r10 = v4347;

    // 0x141f3eb6a: mov r14, qword ptr [rbp - 0x78]
    r14 = v3245;

    // 0x141f3eb72: add r10, r9
    r10 = v4366;

    // 0x141f3ebd0: imul r9, r8
    r9 = v4437;

    // 0x141f3ebe2: sub r11, rax
    r11 = v4505;

    // 0x141f3ebf5: add rdi, rax
    rdi = v4531;

    // 0x141f3ebfc: mov r8, r14
    r8 = v4374;

    // 0x141f3ebff: add rdi, rsi
    rdi = v4539;

    // 0x141f3ec2a: mov rdi, rcx
    rdi = v3300;

    // 0x141f3ec41: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3483;

    // 0x141f3ec48: xor rcx, r11
    rcx = t14;

    // 0x141f3ec59: sub rcx, rax
    rcx = t15;

    // 0x141f3ec66: add rsi, rcx
    rsi = t16;

    // 0x141f3ec7a: add rcx, rsi
    rcx = v4672;

    // 0x141f3ec8c: xor r15, r11
    r15 = t17;

    // 0x141f3ec8f: shr r15, cl
    r15 = t18;

    // 0x141f3ec9c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3416;

    // 0x141f3eca3: mov rsi, rdi
    rsi = v4736;

    // 0x141f3eca6: xor rsi, rax
    rsi = t19;

    // 0x141f3eca9: imul rsi, rax
    rsi = t20;

    // 0x141f3ecad: mov rcx, rsi
    rcx = v4747;

    // 0x141f3ecb0: shr rcx, 0x3c
    rcx = t21;

    // 0x141f3ecb4: mov r9, rsi
    r9 = v4747;

    // 0x141f3ecb7: shr r9, 0x20
    r9 = t22;

    // 0x141f3ecbb: shr r9, cl
    r9 = t23;

    // 0x141f3ecc8: mov r14, rdi
    r14 = v4736;

    // 0x141f3eccb: xor r14, r10
    r14 = t24;

    // 0x141f3ecce: imul r14, r10
    r14 = t25;

    // 0x141f3ecd2: mov rcx, r14
    rcx = v4787;

    // 0x141f3ecd5: shr rcx, 0x3c
    rcx = t26;

    // 0x141f3ece0: mov r12, r14
    r12 = v4787;

    // 0x141f3ece3: shr r12, 0x20
    r12 = t27;

    // 0x141f3ece7: shr r12, cl
    r12 = t28;

    // 0x141f3ecea: xor r9, rsi
    r9 = t29;

    // 0x141f3eced: imul r9, rax
    r9 = t30;

    // 0x141f3ecf1: xor r12, r14
    r12 = t31;

    // 0x141f3ecf4: imul r12, r10
    r12 = t32;

    // 0x141f3ecf8: xor r12, r9
    r12 = t33;

    // 0x141f3ed05: add rax, r12
    rax = t34;

    // 0x141f3ed12: mov r10, rdi
    r10 = v4736;

    // 0x141f3ed15: xor r10, rsi
    r10 = t35;

    // 0x141f3ed18: imul r10, rsi
    r10 = t36;

    // 0x141f3ed1c: mov rcx, r10
    rcx = v4877;

    // 0x141f3ed1f: shr rcx, 0x3c
    rcx = t37;

    // 0x141f3ed23: mov r14, r10
    r14 = v4877;

    // 0x141f3ed26: shr r14, 0x20
    r14 = t38;

    // 0x141f3ed2a: shr r14, cl
    r14 = t39;

    // 0x141f3ed2d: xor r14, r10
    r14 = t40;

    // 0x141f3ed30: imul r14, rsi
    r14 = t41;

    // 0x141f3ed34: xor r14, r9
    r14 = t42;

    // 0x141f3ed41: xor r10, r14
    r10 = t43;

    // 0x141f3ed4e: mov r14, rdi
    r14 = v4736;

    // 0x141f3ed51: xor r14, rsi
    r14 = t44;

    // 0x141f3ed54: imul r14, rsi
    r14 = t45;

    // 0x141f3ed58: mov rcx, r14
    rcx = v4944;

    // 0x141f3ed5b: shr rcx, 0x3c
    rcx = t46;

    // 0x141f3ed5f: mov r12, r14
    r12 = v4944;

    // 0x141f3ed62: shr r12, 0x20
    r12 = t47;

    // 0x141f3ed66: shr r12, cl
    r12 = t48;

    // 0x141f3ed69: xor r12, r14
    r12 = t49;

    // 0x141f3ed6c: imul r12, rsi
    r12 = t50;

    // 0x141f3ed70: xor r12, r9
    r12 = t51;

    // 0x141f3ed7d: xor rcx, r12
    rcx = t52;

    // 0x141f3ed80: mov rsi, r8
    rsi = v4551;

    // 0x141f3ed8e: mov rdx, qword ptr [rdx + rbx]
    rdx = v3401;

    // 0x141f3ed96: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3845;

    // 0x141f3ed9e: mov r8, qword ptr [rdx + rbx]
    r8 = v3401;

    // 0x141f3eda9: mov rdx, r13
    rdx = v4313;

    // 0x141f3edac: mov r14, qword ptr [rbp - 0x10]
    r14 = v3938;

    // 0x141f3edbb: sub r8, r14
    r8 = v5059;

    // 0x141f3edc6: mov r13, qword ptr [rbp - 0x30]
    r13 = v4118;

    // 0x141f3edd2: sub r11, r13
    r11 = v5101;

    // 0x141f3eddd: add r13, qword ptr [rbp - 0x70]
    r13 = v4147;

    // 0x141f3ede5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3403;

    // 0x141f3ede9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4214;

    // 0x141f3eded: sub rbx, rsi
    rbx = t53;

    // 0x141f3edf4: mov r11, rdx
    r11 = v5040;

    // 0x141f3edf7: add rbx, rsi
    rbx = v5145;

    // 0x141f3ee08: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3300;

    // 0x141f3ee31: add r15, rdx
    r15 = t54;

    // 0x141f3ee4c: add r15, rdx
    r15 = v5247;

    // 0x141f3ee58: or rcx, r10
    rcx = t55;

    // 0x141f3ee5b: sete dl
    rdx = t56;

    // 0x141f3ee68: mov r10, rdi
    r10 = v4736;

    // 0x141f3ee6b: mov r13, rdi
    r13 = v4736;

    // 0x141f3ee6e: xor r10, rsi
    r10 = t57;

    // 0x141f3ee71: imul r10, rsi
    r10 = t58;

    // 0x141f3ee75: mov rcx, r10
    rcx = v5314;

    // 0x141f3ee78: shr rcx, 0x3c
    rcx = t59;

    // 0x141f3ee7c: mov r12, r10
    r12 = v5314;

    // 0x141f3ee7f: shr r12, 0x20
    r12 = t60;

    // 0x141f3ee83: shr r12, cl
    r12 = t61;

    // 0x141f3ee86: xor r12, r10
    r12 = t62;

    // 0x141f3ee89: imul r12, rsi
    r12 = t63;

    // 0x141f3ee8d: xor r12, r9
    r12 = t64;

    // 0x141f3eea2: sete cl
    rcx = t65;

    // 0x141f3eea5: and ecx, edx
    rcx = t66;

    // 0x141f3eea7: mov rsi, rcx
    rsi = v5376;

    // 0x141f3eeb8: mov r10, qword ptr [rbp - 0x68]
    r10 = v2895;

    // 0x141f3eebc: xor r10, rdx
    r10 = v5396;

    // 0x141f3eec3: mov rcx, r10
    rcx = v5407;

    // 0x141f3eeca: mov r9, r10
    r9 = v5407;

    // 0x141f3eedf: mov rdx, r9
    rdx = v5447;

    // 0x141f3eee9: imul rax, rsi
    rax = t67;

    // 0x141f3eeed: mov rdi, rbx
    rdi = v5184;

    // 0x141f3eef2: mov r12, r11
    r12 = v5161;

    // 0x141f3ef06: sub r9, rax
    r9 = t68;

    // 0x141f3ef0d: add r9, rax
    r9 = v5467;

    // 0x141f3ef10: mov rax, rdx
    rax = v5454;

    // 0x141f3ef13: sub rax, r9
    rax = t69;

    // 0x141f3ef20: add rdx, rax
    rdx = t70;

    // 0x141f3ef2d: mov r14, qword ptr [rbp - 0x118]
    r14 = v2794;

    // 0x141f3ef34: mov rax, r14
    rax = v5539;

    // 0x141f3ef37: xor rax, rsi
    rax = v5537;

    // 0x141f3ef3e: mov rcx, rax
    rcx = v5550;

    // 0x141f3ef45: mov r10, rax
    r10 = v5550;

    // 0x141f3ef5c: mov rbx, r14
    rbx = v5539;

    // 0x141f3ef5f: xor rbx, r11
    rbx = v5586;

    // 0x141f3ef66: mov rcx, rbx
    rcx = v5597;

    // 0x141f3ef6d: mov rax, rbx
    rax = v5597;

    // 0x141f3ef84: mov r15, rdi
    r15 = v5471;

    // 0x141f3ef8d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3226;

    // 0x141f3efc4: mov rdi, r14
    rdi = v5539;

    // 0x141f3efc7: mov r10, r14
    r10 = v5539;

    // 0x141f3efca: xor r10, rsi
    r10 = v5715;

    // 0x141f3efd1: mov rcx, r10
    rcx = v5728;

    // 0x141f3efd8: mov r11, r10
    r11 = v5728;

    // 0x141f3efff: mov r14, rsi
    r14 = v5792;

    // 0x141f3f013: mov r10, rdi
    r10 = v5717;

    // 0x141f3f016: xor r10, rsi
    r10 = v5807;

    // 0x141f3f01d: mov rcx, r10
    rcx = v5818;

    // 0x141f3f024: mov r11, r10
    r11 = v5818;

    // 0x141f3f068: mov r10, rdi
    r10 = v5717;

    // 0x141f3f06b: xor r10, rsi
    r10 = v5911;

    // 0x141f3f072: mov rcx, r10
    rcx = v5922;

    // 0x141f3f079: mov r11, r10
    r11 = v5922;

    // 0x141f3f08d: add rdx, r9
    rdx = v5509;

    // 0x141f3f090: sub r11, rdx
    r11 = t71;

    // 0x141f3f09d: add rsi, r11
    rsi = t72;

    // 0x141f3f0a6: mov r11, rax
    r11 = v5997;

    // 0x141f3f0b7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5008;

    // 0x141f3f0bb: mov r10, rdi
    r10 = v6019;

    // 0x141f3f0c5: mov rcx, r10
    rcx = v6030;

    // 0x141f3f0cc: mov r9, r10
    r9 = v6030;

    // 0x141f3f0da: add rsi, rdx
    rsi = v5969;

    // 0x141f3f0ee: mov rdx, rdi
    rdx = v6019;

    // 0x141f3f0f1: mov rbx, rdi
    rbx = v6019;

    // 0x141f3f0fb: mov rcx, rdx
    rcx = v6095;

    // 0x141f3f102: mov r10, rdx
    r10 = v6095;

    // 0x141f3f116: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3245;

    // 0x141f3f127: sub rcx, rsi
    rcx = t73;

    // 0x141f3f13f: mov r15, rcx
    r15 = v6180;

    // 0x141f3f15e: mov r11, rcx
    r11 = v6221;

    // 0x141f3f172: mov rdx, rbx
    rdx = v6086;

    // 0x141f3f17c: mov rcx, rdx
    rcx = v6247;

    // 0x141f3f183: mov r10, rdx
    r10 = v6247;

    // 0x141f3f1bc: mov rdx, rbx
    rdx = v6086;

    // 0x141f3f1bf: mov r12, rbx
    r12 = v6086;

    // 0x141f3f1c9: mov rcx, rdx
    rcx = v6335;

    // 0x141f3f1d0: mov r10, rdx
    r10 = v6335;

    // 0x141f3f211: mov rdx, r12
    rdx = v6326;

    // 0x141f3f21b: mov rcx, rdx
    rcx = v6437;

    // 0x141f3f222: mov r10, rdx
    r10 = v6437;

    // 0x141f3f236: lea r11, [rsi + r15]
    r11 = v6063;

    // 0x141f3f23a: sub r10, r11
    r10 = t74;

    // 0x141f3f247: add r14, r10
    r14 = t75;

    // 0x141f3f254: mov rdx, r13
    rdx = v5305;

    // 0x141f3f257: mov r10, r13
    r10 = v5305;

    // 0x141f3f25a: xor r10, rax
    r10 = t76;

    // 0x141f3f25d: imul r10, rax
    r10 = t77;

    // 0x141f3f261: mov rcx, r10
    rcx = v6517;

    // 0x141f3f264: shr rcx, 0x3c
    rcx = t78;

    // 0x141f3f268: mov r9, r10
    r9 = v6517;

    // 0x141f3f26b: shr r9, 0x20
    r9 = t79;

    // 0x141f3f26f: shr r9, cl
    r9 = t80;

    // 0x141f3f272: xor r9, r10
    r9 = t81;

    // 0x141f3f27f: mov r12, r13
    r12 = v5305;

    // 0x141f3f282: xor r12, r10
    r12 = t82;

    // 0x141f3f285: imul r12, r10
    r12 = t83;

    // 0x141f3f289: mov rcx, r12
    rcx = v6564;

    // 0x141f3f28c: shr rcx, 0x3c
    rcx = t84;

    // 0x141f3f290: mov r13, r12
    r13 = v6564;

    // 0x141f3f293: shr r13, 0x20
    r13 = t85;

    // 0x141f3f297: shr r13, cl
    r13 = t86;

    // 0x141f3f29a: imul r9, rax
    r9 = t87;

    // 0x141f3f29e: xor r13, r12
    r13 = t88;

    // 0x141f3f2a1: imul r13, r10
    r13 = t89;

    // 0x141f3f2b5: xor r13, r9
    r13 = t90;

    // 0x141f3f2cc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5044;

    // 0x141f3f2d0: lea rax, [rcx + rax]
    rax = v6649;

    // 0x141f3f2d4: mov r15, qword ptr [r8 + rax]
    r15 = v3401;

    // 0x141f3f2d8: sete r12b
    r12 = t91;

    // 0x141f3f2ea: mov r13, rdx
    r13 = v6506;

    // 0x141f3f2ed: mov r8, rdx
    r8 = v6506;

    // 0x141f3f2f0: xor r8, rax
    r8 = t92;

    // 0x141f3f2f3: imul r8, rax
    r8 = t93;

    // 0x141f3f2f7: mov rcx, r8
    rcx = v6676;

    // 0x141f3f2fa: shr rcx, 0x3c
    rcx = t94;

    // 0x141f3f2fe: mov r10, r8
    r10 = v6676;

    // 0x141f3f301: shr r10, 0x20
    r10 = t95;

    // 0x141f3f305: shr r10, cl
    r10 = t96;

    // 0x141f3f312: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4018;

    // 0x141f3f319: mov rdi, qword ptr [rbp - 0x48]
    rdi = t97;

    // 0x141f3f321: xor r10, r8
    r10 = t98;

    // 0x141f3f324: imul r10, rax
    r10 = t99;

    // 0x141f3f328: xor r10, r9
    r10 = t100;

    // 0x141f3f338: sete bl
    rbx = t101;

    // 0x141f3f348: mov r8, r13
    r8 = v6665;

    // 0x141f3f34b: xor r8, rax
    r8 = t102;

    // 0x141f3f34e: imul r8, rax
    r8 = t103;

    // 0x141f3f352: mov rcx, r8
    rcx = v6767;

    // 0x141f3f355: shr rcx, 0x3c
    rcx = t104;

    // 0x141f3f359: mov r10, r8
    r10 = v6767;

    // 0x141f3f35c: shr r10, 0x20
    r10 = t105;

    // 0x141f3f360: shr r10, cl
    r10 = t106;

    // 0x141f3f363: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5111;

    // 0x141f3f367: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5126;

    // 0x141f3f36b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5163;

    // 0x141f3f373: xor r10, r8
    r10 = t107;

    // 0x141f3f376: imul r10, rax
    r10 = t108;

    // 0x141f3f37a: xor r10, r9
    r10 = t109;

    // 0x141f3f37d: and bl, r12b
    rbx = t110;

    // 0x141f3f38d: sete al
    rax = t111;

    // 0x141f3f393: and bl, al
    rbx = t112;

    // 0x141f3f395: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5008;

    // 0x141f3f39c: mov r13, r15
    r13 = v6655;

    // 0x141f3f3b8: mov r15, rcx
    r15 = v6861;

    // 0x141f3f3bb: mov rax, rcx
    rax = v6861;

    // 0x141f3f3c2: mov r9, r13
    r9 = v6865;

    // 0x141f3f3f0: or r8, r10
    r8 = v6995;

    // 0x141f3f3f6: mov r10, rax
    r10 = v6905;

    // 0x141f3f450: or r8, r15
    r8 = v7174;

    // 0x141f3f45d: mov r15, r8
    r15 = v7181;

    // 0x141f3f460: xor r15, r10
    r15 = v7188;

    // 0x141f3f467: mov rcx, r15
    rcx = v7199;

    // 0x141f3f46e: mov rax, r15
    rax = v7199;

    // 0x141f3f482: mov r12, r8
    r12 = v7181;

    // 0x141f3f485: xor r12, rdx
    r12 = v7228;

    // 0x141f3f48c: mov rcx, r12
    rcx = v7239;

    // 0x141f3f493: mov r9, r12
    r9 = v7239;

    // 0x141f3f49a: shr r9, cl
    r9 = v7254;

    // 0x141f3f4cd: mov rdx, r8
    rdx = v7181;

    // 0x141f3f4d0: xor rdx, rax
    rdx = v7313;

    // 0x141f3f4d7: mov rcx, rdx
    rcx = v7324;

    // 0x141f3f4de: mov r10, rdx
    r10 = v7324;

    // 0x141f3f4f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4380;

    // 0x141f3f4f9: mov r15, qword ptr [rbp - 0x158]
    r15 = v5266;

    // 0x141f3f530: xor r8, rax
    r8 = v7404;

    // 0x141f3f537: mov rcx, r8
    rcx = v7413;

    // 0x141f3f53e: mov rdx, r8
    rdx = v7413;

    // 0x141f3f552: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4553;

    // 0x141f3f559: mov r10, qword ptr [rbp - 0x90]
    r10 = v4684;

    // 0x141f3f58a: neg r11
    r11 = t113;

    // 0x141f3f58d: sub r11, r14
    r11 = v7502;

    // 0x141f3f59a: add rax, r11
    rax = t114;

    // 0x141f3f59d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6063;

    // 0x141f3f5a4: add rcx, qword ptr [rbp - 0x130]
    rcx = t115;

    // 0x141f3f5ab: add rcx, qword ptr [rbp - 0x148]
    rcx = v7530;

    // 0x141f3f5b2: add rcx, r14
    rcx = v7538;

    // 0x141f3f5b5: mov rsi, rcx
    rsi = v7546;

    // 0x141f3f5c2: add rcx, rsi
    rcx = t116;

    // 0x141f3f5c8: or dil, bl
    rdi = t117;

    // 0x141f3f5cb: movzx r10d, dil
    r10 = t118;

    // 0x141f3f5d7: add rcx, rax
    rcx = v7558;

    // 0x141f3f5da: mov r13, rcx
    r13 = v7595;

    // 0x141f3f5e1: mov r8, qword ptr [rbp - 0x38]
    r8 = v3649;

    // 0x141f3f5e5: sub r8, qword ptr [rbp - 0x58]
    r8 = t119;

    // 0x141f3f5e9: mov rax, r10
    rax = v7584;

    // 0x141f3f5ec: mov r15, qword ptr [rbp - 0x40]
    r15 = v5997;

    // 0x141f3f5f0: or rax, r15
    rax = v7628;

    // 0x141f3f5f3: mov rdi, rax
    rdi = v7630;

    // 0x141f3f5fa: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5376;

    // 0x141f3f5fe: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6167;

    // 0x141f3f605: or rdx, rcx
    rdx = v7650;

    // 0x141f3f608: or rdx, qword ptr [rbp - 0x68]
    rdx = v7654;

    // 0x141f3f60c: mov rax, qword ptr [rbp - 0x80]
    rax = v5658;

    // 0x141f3f610: or rdx, rax
    rdx = v7661;

    // 0x141f3f613: mov r12, qword ptr [rbp - 0x100]
    r12 = v6610;

    // 0x141f3f61a: or rdx, r12
    rdx = v7670;

    // 0x141f3f61d: or rdx, rdi
    rdx = v7679;

    // 0x141f3f620: imul r8, rdx
    r8 = t120;

    // 0x141f3f624: mov r11, rdx
    r11 = v7686;

    // 0x141f3f62b: add r8, qword ptr [rbp - 0x70]
    r8 = t121;

    // 0x141f3f633: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3401;

    // 0x141f3f63a: mov r14, qword ptr [rbp - 0x10]
    r14 = v6865;

    // 0x141f3f65e: mov rbx, r15
    rbx = v7628;

    // 0x141f3f661: or rbx, r8
    rbx = v7765;

    // 0x141f3f664: or rbx, rax
    rbx = v7785;

    // 0x141f3f672: mov rax, qword ptr [rbp - 0x20]
    rax = v5008;

    // 0x141f3f679: sub rax, rdx
    rax = v7816;

    // 0x141f3f67c: mov rbx, r12
    rbx = v7677;

    // 0x141f3f67f: or rbx, rcx
    rbx = v7652;

    // 0x141f3f686: mov rsi, r10
    rsi = v7584;

    // 0x141f3f689: or rsi, rbx
    rsi = v7834;

    // 0x141f3f690: add rdx, r14
    rdx = v7731;

    // 0x141f3f693: add rsi, rdx
    rsi = v7865;

    // 0x141f3f6a0: mov rax, qword ptr [rbp - 0x120]
    rax = v4626;

    // 0x141f3f6a7: imul rdx, rax
    rdx = t122;

    // 0x141f3f6ab: add rdx, qword ptr [rbp - 0x50]
    rdx = t123;

    // 0x141f3f6b8: mov r8, qword ptr [rbp - 0x128]
    r8 = v3496;

    // 0x141f3f6bf: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3388;

    // 0x141f3f6c6: sub rdi, r8
    rdi = t124;

    // 0x141f3f6c9: imul rdi, r11
    rdi = t125;

    // 0x141f3f6cd: add rdi, r8
    rdi = t126;

    // 0x141f3f6d0: mov r11, rdi
    r11 = v7922;

    // 0x141f3f6dd: imul r9, rax
    r9 = t127;

    // 0x141f3f6e1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3086;

    // 0x141f3f6e8: or rdi, qword ptr [rbp - 0xc0]
    rdi = v2964;

    // 0x141f3f6ef: mov r14, qword ptr [rbp - 0x168]
    r14 = v2673;

    // 0x141f3f6f9: mov rax, qword ptr [rbp - 0x38]
    rax = v7710;

    // 0x141f3f714: mov rax, rcx
    rax = v7652;

    // 0x141f3f723: or rcx, r15
    rcx = v8019;

    // 0x141f3f726: or rcx, r12
    rcx = v8032;

    // 0x141f3f730: or rcx, r10
    rcx = v8039;

    // 0x141f3f73a: imul rdx, rcx
    rdx = v7889;

    // 0x141f3f73e: add rdx, r9
    rdx = t128;

    // 0x141f3f74f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3300;

    // 0x141f3f759: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3416;

    // 0x141f3f760: mov rdx, r8
    rdx = v8109;

    // 0x141f3f763: sub rdx, rsi
    rdx = t129;

    // 0x141f3f766: mov r9, rsi
    r9 = v8102;

    // 0x141f3f773: add rdx, rsi
    rdx = t130;

    // 0x141f3f776: mov r15, qword ptr [rbp - 0x90]
    r15 = v7792;

    // 0x141f3f77d: mov rsi, r15
    rsi = v8133;

    // 0x141f3f780: imul rsi, rdx
    rsi = v8125;

    // 0x141f3f78e: imul r11, r8
    r11 = t131;

    // 0x141f3f799: sub r11, r9
    r11 = t132;

    // 0x141f3f79c: sub r11, rsi
    r11 = t133;

    // 0x141f3f7a9: add rbx, r11
    rbx = t134;

    // 0x141f3f7b0: sub rdx, rsi
    rdx = t135;

    // 0x141f3f7b3: sub rdx, rbx
    rdx = v8188;

    // 0x141f3f7ca: add rsi, rax
    rsi = t136;

    // 0x141f3f7cd: add rsi, rbx
    rsi = v8225;

    // 0x141f3f7d0: or r10, r12
    r10 = v7677;

    // 0x141f3f7d7: add rsi, rdx
    rsi = v8233;

    // 0x141f3f7e4: mov rax, rcx
    rax = v8100;

    // 0x141f3f7ea: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3455;

    // 0x141f3f7fe: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3442;

    // 0x141f3f81b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3245;

    // 0x141f3f822: or r12, qword ptr [rbp - 0xa8]
    r12 = v7765;

    // 0x141f3f829: mov rax, qword ptr [rbp - 0x150]
    rax = v6221;

    // 0x141f3f841: mov r8, rax
    r8 = v8347;

    // 0x141f3f844: mov rax, qword ptr [rbp - 0x160]
    rax = v5792;

    // 0x141f3f851: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3277;

    // 0x141f3f862: or rax, r12
    rax = v8322;

    // 0x141f3f865: mov rdx, rax
    rdx = v8383;

    // 0x141f3f870: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v3194;

    // 0x141f3f881: or r12, rdx
    r12 = v8390;

    // 0x141f3f884: or r12, r8
    r12 = v8417;

    // 0x141f3f887: mov al, byte ptr [rbp - 2]
    rax = t137;

    // 0x141f3f88a: and al, byte ptr [rbp - 0x30]
    rax = t138;

    // 0x141f3f88d: and al, byte ptr [rbp - 0x48]
    rax = t139;

    // 0x141f3f89f: or cl, al
    rcx = t140;

    // 0x141f3f8a1: movzx ecx, cl
    rcx = t141;

    // 0x141f3f8a7: or rcx, r12
    rcx = v8424;

    // 0x141f3f8aa: mov rax, rcx
    rax = v8481;

    // 0x141f3f8ad: mul r9
    rax = v8295;

    // 0x141f3f8b0: imul rdi, rcx
    rdi = v8303;

    // 0x141f3f8b4: add rdx, rdi
    rdx = v8495;

    // 0x141f3f8ec: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2794;

    // 0x141f3f8f3: mov r8, qword ptr [rbp - 0x170]
    r8 = v5193;

    // 0x141f3f90b: mov rbx, rcx
    rbx = v8580;

    // 0x141f3f90e: mov r13, qword ptr [rbp - 0x60]
    r13 = v5376;

    // 0x141f3f912: imul rax, r13
    rax = t142;

    // 0x141f3f920: mov r9, qword ptr [rbp - 0x120]
    r9 = v4626;

    // 0x141f3f927: imul r9, rcx
    r9 = t143;

    // 0x141f3f92b: sub rdi, rax
    rdi = t144;

    // 0x141f3f92e: mov rdx, rdi
    rdx = v8608;

    // 0x141f3f931: sub rdx, r8
    rdx = t145;

    // 0x141f3f934: add rdx, r9
    rdx = t146;

    // 0x141f3f937: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4583;

    // 0x141f3f941: mov r12, qword ptr [rbp - 0x68]
    r12 = v5477;

    // 0x141f3f949: sub rsi, rax
    rsi = t147;

    // 0x141f3f94c: sub rsi, rdx
    rsi = v8650;

    // 0x141f3f94f: mov r8, rsi
    r8 = v8658;

    // 0x141f3f95c: add rsi, r8
    rsi = t148;

    // 0x141f3f95f: add rdi, rbx
    rdi = t149;

    // 0x141f3f962: mov rbx, qword ptr [rbp - 0x180]
    rbx = v5027;

    // 0x141f3f96d: mov r8, qword ptr [rbp - 0x178]
    r8 = v5214;

    // 0x141f3f974: sub r8, rax
    r8 = t150;

    // 0x141f3f977: add rcx, r8
    rcx = t151;

    // 0x141f3f97a: add r8, rbx
    r8 = t152;

    // 0x141f3f97d: add rax, qword ptr [rbp - 0x188]
    rax = t153;

    // 0x141f3f984: sub rdi, rdx
    rdi = v8678;

    // 0x141f3f987: sub rcx, rdx
    rcx = v8702;

    // 0x141f3f98a: sub r8, rdx
    r8 = v8710;

    // 0x141f3f98d: add rax, rdx
    rax = v8718;

    // 0x141f3f990: mov r11, qword ptr [rbp - 0x80]
    r11 = v5658;

    // 0x141f3f998: sub rdi, rsi
    rdi = v8726;

    // 0x141f3f99b: sub rcx, rsi
    rcx = v8734;

    // 0x141f3f99e: mov rdx, r8
    rdx = v8742;

    // 0x141f3f9a1: sub rdx, rsi
    rdx = v8780;

    // 0x141f3f9a4: add rax, rsi
    rax = v8750;

    // 0x141f3f9a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v5997;

    // 0x141f3f9af: sub rcx, rdi
    rcx = v8772;

    // 0x141f3f9b2: sub rdx, rdi
    rdx = v8782;

    // 0x141f3f9b5: add rax, rdi
    rax = v8790;

    // 0x141f3f9b8: mov r8, qword ptr [rbp - 0x108]
    r8 = v6167;

    // 0x141f3f9c3: sub rdx, rcx
    rdx = v8812;

    // 0x141f3f9c6: add rax, rcx
    rax = v8820;

    // 0x141f3f9cd: add rax, rdx
    rax = v8842;

    // 0x141f3f9f5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3483;

    // 0x141f3f9fc: xor rcx, rdi
    rcx = t154;

    // 0x141f3fa09: imul rdx, rcx
    rdx = t155;

    // 0x141f3fa0d: mov rax, rcx
    rax = v8894;

    // 0x141f3fa1a: imul rax, rcx
    rax = t156;

    // 0x141f3fa1e: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3470;

    // 0x141f3fa25: lea rsi, [rdx + rbx]
    rsi = t157;

    // 0x141f3fa29: imul rbx, rcx
    rbx = t158;

    // 0x141f3fa2d: add rbx, rdx
    rbx = t159;

    // 0x141f3fa30: mov rcx, r15
    rcx = v8133;

    // 0x141f3fa33: imul rcx, rsi
    rcx = v8917;

    // 0x141f3fa37: add rax, rcx
    rax = t160;

    // 0x141f3fa3a: sub rbx, rcx
    rbx = t161;

    // 0x141f3fa3d: sub rsi, rcx
    rsi = t162;

    // 0x141f3fa44: mov r15, r8
    r15 = v8828;

    // 0x141f3fa47: add rax, rbx
    rax = v8937;

    // 0x141f3fa4a: sub rsi, rbx
    rsi = v8953;

    // 0x141f3fa51: add rsi, rax
    rsi = v8967;

    // 0x141f3fa5b: mov rax, rdi
    rax = v8892;

    // 0x141f3fa5e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6865;

    // 0x141f3fa62: sub rax, rcx
    rax = t163;

    // 0x141f3fa65: imul rax, qword ptr [rbp - 0xc0]
    rax = v9010;

    // 0x141f3fa6d: add rax, rcx
    rax = t164;

    // 0x141f3fa77: mov rax, qword ptr [rbp - 0x128]
    rax = v3496;

    // 0x141f3fa7e: sub rax, qword ptr [rbp - 0xb0]
    rax = t165;

    // 0x141f3fa8f: add rax, rcx
    rax = t166;

    // 0x141f3fa92: mov rcx, rax
    rcx = v9053;

    // 0x141f3fa95: mov rax, qword ptr [rbp - 0x70]
    rax = v7752;

    // 0x141f3fa9f: or rax, qword ptr [rbp - 0x20]
    rax = v9072;

    // 0x141f3faa3: or rax, qword ptr [rbp - 0x28]
    rax = v9074;

    // 0x141f3faa7: imul rax, rcx
    rax = v9061;

    // 0x141f3faab: add rax, qword ptr [rbp - 0xb8]
    rax = t167;

    // 0x141f3fab9: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3509;

    // 0x141f3fac0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3416;

    // 0x141f3fac7: sub rax, rcx
    rax = t168;

    // 0x141f3faca: imul rax, qword ptr [rbp - 0x58]
    rax = t169;

    // 0x141f3facf: add rax, rcx
    rax = t170;

    // 0x141f3fae3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3375;

    // 0x141f3faed: imul rax, qword ptr [rbp - 0x38]
    rax = v9150;

    // 0x141f3fb1c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7584;

    // 0x141f3fb27: add rdx, rsi
    rdx = v9192;

    // 0x141f3fb49: imul rax, r13
    rax = t171;

    // 0x141f3fb57: imul rsi, r13
    rsi = t172;

    // 0x141f3fb65: lea rdx, [rsi + rcx]
    rdx = t173;

    // 0x141f3fb6d: sub rsi, rdx
    rsi = v9252;

    // 0x141f3fb7a: add rdi, rsi
    rdi = t174;

    // 0x141f3fb81: sub rsi, rdi
    rsi = v9264;

    // 0x141f3fb8e: add r8, rsi
    r8 = t175;

    // 0x141f3fb95: sub rsi, r8
    rsi = v9286;

    // 0x141f3fb98: add rcx, rsi
    rcx = t176;

    // 0x141f3fb9f: sub rsi, rcx
    rsi = v9308;

    // 0x141f3fbac: add r9, rsi
    r9 = t177;

    // 0x141f3fbb7: sub rsi, r9
    rsi = v9328;

    // 0x141f3fbc4: add r11, rsi
    r11 = t178;

    // 0x141f3fbcb: add rax, qword ptr [rbp - 0x138]
    rax = t179;

    // 0x141f3fbd2: add rax, rdx
    rax = v9372;

    // 0x141f3fbd5: add rax, rdi
    rax = v9380;

    // 0x141f3fbd8: add rax, r8
    rax = v9388;

    // 0x141f3fbdb: add rax, rcx
    rax = v9396;

    // 0x141f3fbde: add rax, r9
    rax = v9404;

    // 0x141f3fbe1: add rax, r11
    rax = v9412;

    // 0x141f3fbe4: add rax, qword ptr [rbp - 0x18]
    rax = t180;

    // 0x141f3fbf2: add rcx, rax
    rcx = t181;

    // 0x141f3fbf5: mov r12, r14
    r12 = v7947;

    // 0x141f3fbff: pop rbp
    rbp = v2057;

    // 0x14049e131: mov rsp, r12
    rsp = v9446;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7960;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7930;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7873;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8079;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8252;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8854;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8987;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9022;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9092;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9127;

    // 0x14038d2f8: pop rax
    rax = v9506;

    // 0x14038d313: pop rax
    rax = v9774;

    // 0x14038d3d5: pop rbx
    rbx = v9524;

    // 0x14038d3d6: pop rax
    rax = v9821;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v9883;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10199;

    // 0x14038efcd: mov rsp, r12
    rsp = v10166;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;

    // 0x14038f004: mov r12, rsp
    r12 = v10239;

    // 0x140ed4edd: mov rcx, qword ptr [r12]
    rcx = v9474;

    // 0x140ed4ee1: mov rdx, qword ptr [r12 + 0x48]
    rdx = v9486;

    // 0x140ed4ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9494;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v9516;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v9896;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v9526;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v11371;

    // 0x140080a06: mov rbp, rsp
    rbp = v11410;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v11341;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v9530;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v11395;

    // 0x140080a3f: xor rsi, rcx
    rsi = t192;

    // 0x140080a59: cmove r11, r8
    r11 = v11444;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v11473;

    // 0x140080a62: mov r8, qword ptr [r12 + 0x28]
    r8 = v9480;

    // 0x140080a67: mov rbx, qword ptr [r12 + 0x80]
    rbx = v9494;

    // 0x140080a6f: cmove rbx, r8
    rbx = v11493;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v11442;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v9896;

    // 0x140080a84: cmove r14, rcx
    r14 = v11440;

    // 0x140080a91: cmovne r9, r8
    r9 = v11516;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v11456;

    // 0x140080ace: cmovne rax, rdi
    rax = v11465;

    // 0x140080ad6: pop rbp
    rbp = v11393;

    // 0x1403fe230: mov rsp, r12
    rsp = v11214;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11491;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11518;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9486;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11497;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v9504;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v11499;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9508;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9510;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11304;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11503;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v11586;

    // 0x14038d2f8: pop rax
    rax = v11659;

    // 0x14038d313: pop rax
    rax = v11927;

    // 0x14038d3d5: pop rbx
    rbx = v11677;

    // 0x14038d3d6: pop rax
    rax = v11974;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v12036;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12352;

    // 0x14038efcd: mov rsp, r12
    rsp = v12319;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;

    // 0x14038f004: mov r12, rsp
    r12 = v12392;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v11639;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v11647;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v11661;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v11663;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v12049;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v11683;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t199;

    // 0x141d0f943: xor rsi, rdx
    rsi = t200;

    // 0x141d0f964: xor rcx, rdx
    rcx = t201;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v13589;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v13665;

    // 0x14045d391: mov rsp, r12
    rsp = v13363;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v13699;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v13545;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13560;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11657;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13626;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13644;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13665;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v13697;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13815;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13759;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13759;

    // 0x1401b0898: imul rdx, rax
    rdx = t202;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13889;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t203;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13889;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t204;

    // 0x1401b08aa: shr rbx, cl
    rbx = t205;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t206;

    // 0x1401b08b0: imul rbx, rax
    rbx = t207;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t208;

    // 0x1401b08c1: imul rax, rbx
    rax = t209;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t210;

    // 0x1401b08d2: xor rcx, rax
    rcx = t211;

    // 0x1401b08df: imul rax, rbx
    rax = t212;

    // 0x1401b08ed: xor r8, rax
    r8 = t213;

    // 0x1401b08fa: imul rax, rbx
    rax = t214;

    // 0x1401b0905: sub r9, rax
    r9 = t215;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a1a42: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14007d7cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14007d7dd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f3e5f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f3e60b: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x141f3e6b4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2964;

    // 0x141f3e6c1: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141f3e6d7: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2895;

    // 0x141f3e6fd: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2933;

    // 0x141f3e713: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3086;

    // 0x141f3e720: mov dword ptr [rbp - 0xf4], ecx
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x141f3e765: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3e770: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3194;

    // 0x141f3e79c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x735111f5897fd0f6;

    // 0x141f3e7a6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3245;

    // 0x141f3e7b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa7f852518cf4e096;

    // 0x141f3e7be: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3277;

    // 0x141f3e7cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa7f852518cf4e095;

    // 0x141f3e80b: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3375;

    // 0x141f3e817: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t300;
    *(uint8_t*)0x7fff001fec96 = t301;
    *(uint8_t*)0x7fff001fec95 = t302;
    *(uint8_t*)0x7fff001fec94 = t303;
    *(uint8_t*)0x7fff001fec93 = t304;
    *(uint8_t*)0x7fff001fec92 = t305;
    *(uint8_t*)0x7fff001fec91 = t306;
    *(uint64_t*)0x7fff001fec90 = v3388;

    // 0x141f3e828: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t307;
    *(uint8_t*)0x7fff001fede6 = t308;
    *(uint8_t*)0x7fff001fede5 = t309;
    *(uint8_t*)0x7fff001fede4 = t310;
    *(uint8_t*)0x7fff001fede3 = t311;
    *(uint8_t*)0x7fff001fede2 = t312;
    *(uint8_t*)0x7fff001fede1 = t313;
    *(uint64_t*)0x7fff001fede0 = v3403;

    // 0x141f3e834: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t314;
    *(uint8_t*)0x7fff001fed6e = t315;
    *(uint8_t*)0x7fff001fed6d = t316;
    *(uint8_t*)0x7fff001fed6c = t317;
    *(uint8_t*)0x7fff001fed6b = t318;
    *(uint8_t*)0x7fff001fed6a = t319;
    *(uint8_t*)0x7fff001fed69 = t320;
    *(uint64_t*)0x7fff001fed68 = v3416;

    // 0x141f3e843: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3429;

    // 0x141f3e852: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v3442;

    // 0x141f3e861: mov qword ptr [rbp - 0x1a8], rdi
    *(uint64_t*)0x7fff001fec88 = v3455;

    // 0x141f3e878: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t321;
    *(uint8_t*)0x7fff001fec76 = t322;
    *(uint8_t*)0x7fff001fec75 = t323;
    *(uint8_t*)0x7fff001fec74 = t324;
    *(uint8_t*)0x7fff001fec73 = t325;
    *(uint8_t*)0x7fff001fec72 = t326;
    *(uint8_t*)0x7fff001fec71 = t327;
    *(uint64_t*)0x7fff001fec70 = v3470;

    // 0x141f3e887: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t328;
    *(uint8_t*)0x7fff001fed5e = t329;
    *(uint8_t*)0x7fff001fed5d = t330;
    *(uint8_t*)0x7fff001fed5c = t331;
    *(uint8_t*)0x7fff001fed5b = t332;
    *(uint8_t*)0x7fff001fed5a = t333;
    *(uint8_t*)0x7fff001fed59 = t334;
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x141f3e896: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t335;
    *(uint8_t*)0x7fff001fed0e = t336;
    *(uint8_t*)0x7fff001fed0d = t337;
    *(uint8_t*)0x7fff001fed0c = t338;
    *(uint8_t*)0x7fff001fed0b = t339;
    *(uint8_t*)0x7fff001fed0a = t340;
    *(uint8_t*)0x7fff001fed09 = t341;
    *(uint64_t*)0x7fff001fed08 = v3496;

    // 0x141f3e8a5: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t342;
    *(uint8_t*)0x7fff001fec6e = t343;
    *(uint8_t*)0x7fff001fec6d = t344;
    *(uint8_t*)0x7fff001fec6c = t345;
    *(uint8_t*)0x7fff001fec6b = t346;
    *(uint8_t*)0x7fff001fec6a = t347;
    *(uint8_t*)0x7fff001fec69 = t348;
    *(uint64_t*)0x7fff001fec68 = v3509;

    // 0x141f3e8bb: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fed57 = t321;
    *(uint8_t*)0x7fff001fed56 = t322;
    *(uint8_t*)0x7fff001fed55 = t323;
    *(uint8_t*)0x7fff001fed54 = t324;
    *(uint8_t*)0x7fff001fed53 = t325;
    *(uint8_t*)0x7fff001fed52 = t326;
    *(uint8_t*)0x7fff001fed51 = t327;
    *(uint64_t*)0x7fff001fed50 = v3470;

    // 0x141f3e8fe: mov qword ptr [rdi + rdx], r10
    *(uint64_t*)0x7fff001fed50 = v3401;

    // 0x141f3e91c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3630;

    // 0x141f3e923: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v3649;

    // 0x141f3e93a: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3401;

    // 0x141f3e948: cmp edx, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x141f3e966: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x141f3e9b8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v3845;

    // 0x141f3ea03: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v3938;

    // 0x141f3ea3c: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4018;

    // 0x141f3ea5d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4048;

    // 0x141f3ea98: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4118;

    // 0x141f3eaac: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4147;

    // 0x141f3eae4: mov esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t370;

    // 0x141f3eaf0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v4214;

    // 0x141f3eb38: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3226;

    // 0x141f3eb63: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3310;

    // 0x141f3eb75: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4380;

    // 0x141f3ec02: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4553;

    // 0x141f3ec23: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v4583;

    // 0x141f3ec2d: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3300;

    // 0x141f3ec4b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t378;
    *(uint8_t*)0x7fff001fed16 = t379;
    *(uint8_t*)0x7fff001fed15 = t380;
    *(uint8_t*)0x7fff001fed14 = t381;
    *(uint8_t*)0x7fff001fed13 = t382;
    *(uint8_t*)0x7fff001fed12 = t383;
    *(uint8_t*)0x7fff001fed11 = t384;
    *(uint64_t*)0x7fff001fed10 = v4626;

    // 0x141f3ec7d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4684;

    // 0x141f3ecd9: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x141f3ed92: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5008;

    // 0x141f3eda2: mov qword ptr [rbp - 0x180], r8
    *(uint64_t*)0x7fff001fecb0 = v5027;

    // 0x141f3edb4: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5044;

    // 0x141f3edc2: xor qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t385;
    *(uint8_t*)0x7fff001fedee = t386;
    *(uint8_t*)0x7fff001feded = t387;
    *(uint8_t*)0x7fff001fedec = t388;
    *(uint8_t*)0x7fff001fedeb = t389;
    *(uint8_t*)0x7fff001fedea = t390;
    *(uint8_t*)0x7fff001fede9 = t391;
    *(uint64_t*)0x7fff001fede8 = t97;

    // 0x141f3edd9: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5111;

    // 0x141f3ede1: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5126;

    // 0x141f3edfa: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v5163;

    // 0x141f3ee16: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v5193;

    // 0x141f3ee2a: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v5214;

    // 0x141f3ee45: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v5247;

    // 0x141f3ee4f: mov qword ptr [rbp - 0x158], r15
    *(uint64_t*)0x7fff001fecd8 = v5266;

    // 0x141f3ee9a: cmp r12, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x141f3eea5: and ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x141f3eeaa: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t401;
    *(uint8_t*)0x7fff001fedd6 = t402;
    *(uint8_t*)0x7fff001fedd5 = t403;
    *(uint8_t*)0x7fff001fedd4 = t404;
    *(uint8_t*)0x7fff001fedd3 = t405;
    *(uint8_t*)0x7fff001fedd2 = t406;
    *(uint8_t*)0x7fff001fedd1 = t407;
    *(uint64_t*)0x7fff001fedd0 = v5376;

    // 0x141f3eee2: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v5447;

    // 0x141f3eef8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5477;

    // 0x141f3ef94: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5658;

    // 0x141f3efab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf9d83792eeb89cb;

    // 0x141f3efb4: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x141f3eff8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa219d03f66c37d85;

    // 0x141f3f002: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v5792;

    // 0x141f3f04e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc1947e971ff4c2d6;

    // 0x141f3f058: mov dword ptr [rbp - 0xec], esi
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x141f3f0a9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5997;

    // 0x141f3f12a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t408;
    *(uint8_t*)0x7fff001fecf6 = t409;
    *(uint8_t*)0x7fff001fecf5 = t410;
    *(uint8_t*)0x7fff001fecf4 = t411;
    *(uint8_t*)0x7fff001fecf3 = t412;
    *(uint8_t*)0x7fff001fecf2 = t413;
    *(uint8_t*)0x7fff001fecf1 = t414;
    *(uint64_t*)0x7fff001fecf0 = v6063;

    // 0x141f3f134: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6167;

    // 0x141f3f142: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v6180;

    // 0x141f3f158: cmp r10, rax
    *(bytes<0>*)<sym> = 0x21c7bcf331fcf52f;

    // 0x141f3f161: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v6221;

    // 0x141f3f1a3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8a351a327df8111;

    // 0x141f3f1ac: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141f3f1f9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6415bc5e9307f302;

    // 0x141f3f201: mov dword ptr [rbp - 0xe4], ecx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x141f3f2aa: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6610;

    // 0x141f3f2c2: cmp r13, rax
    *(bytes<0>*)<sym> = t415;

    // 0x141f3f2dc: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t416;
    *(uint8_t*)0x7fff001fee2e = t416;

    // 0x141f3f31d: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fed57 = t417;
    *(uint8_t*)0x7fff001fed56 = t418;
    *(uint8_t*)0x7fff001fed55 = t419;
    *(uint8_t*)0x7fff001fed54 = t420;
    *(uint8_t*)0x7fff001fed53 = t421;
    *(uint8_t*)0x7fff001fed52 = t422;
    *(uint8_t*)0x7fff001fed51 = t423;
    *(uint64_t*)0x7fff001fed50 = v6709;

    // 0x141f3f335: cmp r10, rax
    *(bytes<0>*)<sym> = t424;

    // 0x141f3f36f: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff087 = t425;
    *(uint8_t*)0x7fff001ff086 = t426;
    *(uint8_t*)0x7fff001ff085 = t427;
    *(uint8_t*)0x7fff001ff084 = t428;
    *(uint8_t*)0x7fff001ff083 = t429;
    *(uint8_t*)0x7fff001ff082 = t430;
    *(uint8_t*)0x7fff001ff081 = t431;
    *(uint64_t*)0x7fff001ff080 = v6800;

    // 0x141f3f38a: cmp r10, rax
    *(bytes<0>*)<sym> = t432;

    // 0x141f3f3c5: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6865;

    // 0x141f3f3cf: test r10d, r10d
    *(bytes<0>*)<sym> = 0x3fffc00;

    // 0x141f3f3d7: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x3fffc00;

    // 0x141f3f403: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180001;

    // 0x141f3f41b: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x3e7ffff;

    // 0x141f3f429: test r9d, r9d
    *(bytes<0>*)<sym> = 0x3e7ffff;

    // 0x141f3f4b8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f500: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x7f;
    *(uint8_t*)0x7fff001ff08c = 0xff;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x1f;
    *(uint8_t*)0x7fff001ff089 = 0xf1;
    *(uint64_t*)0x7fff001ff088 = v7357;

    // 0x141f3f518: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f560: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v7446;

    // 0x141f3f57e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f5cb: movzx r10d, dil
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x141f3f5dd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t435;
    *(uint8_t*)0x7fff001fee1e = t436;
    *(uint8_t*)0x7fff001fee1d = t437;
    *(uint8_t*)0x7fff001fee1c = t438;
    *(uint8_t*)0x7fff001fee1b = t439;
    *(uint8_t*)0x7fff001fee1a = t440;
    *(uint8_t*)0x7fff001fee19 = t441;
    *(uint64_t*)0x7fff001fee18 = v7595;

    // 0x141f3f5f6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7630;

    // 0x141f3f627: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t442;
    *(uint8_t*)0x7fff001fedde = t443;
    *(uint8_t*)0x7fff001feddd = t444;
    *(uint8_t*)0x7fff001feddc = t445;
    *(uint8_t*)0x7fff001feddb = t405;
    *(uint8_t*)0x7fff001fedda = t406;
    *(uint8_t*)0x7fff001fedd9 = t407;
    *(uint64_t*)0x7fff001fedd8 = v7686;

    // 0x141f3f62f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t446;
    *(uint8_t*)0x7fff001fedfe = t447;
    *(uint8_t*)0x7fff001fedfd = t448;
    *(uint8_t*)0x7fff001fedfc = t449;
    *(uint8_t*)0x7fff001fedfb = t450;
    *(uint8_t*)0x7fff001fedfa = t451;
    *(uint8_t*)0x7fff001fedf9 = t452;
    *(uint64_t*)0x7fff001fedf8 = v7710;

    // 0x141f3f64f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7752;

    // 0x141f3f657: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v7765;

    // 0x141f3f667: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v7792;

    // 0x141f3f682: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7834;

    // 0x141f3f6f6: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t453;
    *(uint8_t*)0x7fff001fee46 = t454;
    *(uint8_t*)0x7fff001fee45 = t455;
    *(uint8_t*)0x7fff001fee44 = t456;
    *(uint8_t*)0x7fff001fee43 = t457;
    *(uint8_t*)0x7fff001fee42 = t458;
    *(uint8_t*)0x7fff001fee41 = t459;
    *(uint64_t*)0x7fff001fee40 = v7603;

    // 0x141f3f6fd: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v7960;

    // 0x141f3f701: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t467;
    *(uint8_t*)0x7fff001fee76 = t468;
    *(uint8_t*)0x7fff001fee75 = t469;
    *(uint8_t*)0x7fff001fee74 = t470;
    *(uint8_t*)0x7fff001fee73 = t471;
    *(uint8_t*)0x7fff001fee72 = t472;
    *(uint8_t*)0x7fff001fee71 = t473;
    *(uint64_t*)0x7fff001fee70 = v7930;

    // 0x141f3f705: mov qword ptr [r14 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v7873;

    // 0x141f3f71f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8019;

    // 0x141f3f729: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v7584;

    // 0x141f3f733: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8057;

    // 0x141f3f741: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t474;
    *(uint8_t*)0x7fff001fee96 = t475;
    *(uint8_t*)0x7fff001fee95 = t476;
    *(uint8_t*)0x7fff001fee94 = t477;
    *(uint8_t*)0x7fff001fee93 = t478;
    *(uint8_t*)0x7fff001fee92 = t479;
    *(uint8_t*)0x7fff001fee91 = t480;
    *(uint64_t*)0x7fff001fee90 = v8079;

    // 0x141f3f792: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v8121;

    // 0x141f3f7c3: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v8206;

    // 0x141f3f8a1: movzx ecx, cl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x141f3f8d7: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t483;
    *(uint8_t*)0x7fff001feece = t484;
    *(uint8_t*)0x7fff001feecd = t485;
    *(uint8_t*)0x7fff001feecc = t486;
    *(uint8_t*)0x7fff001feecb = t487;
    *(uint8_t*)0x7fff001feeca = t488;
    *(uint8_t*)0x7fff001feec9 = t489;
    *(uint64_t*)0x7fff001feec8 = v8252;

    // 0x141f3f8de: mov qword ptr [r14 + 0xd8], rcx
    *(uint64_t*)0x7fff001fef18 = v8525;

    // 0x141f3f8e5: mov qword ptr [r14 + 0xe0], rax
    *(uint64_t*)0x7fff001fef20 = v8535;

    // 0x141f3f9d0: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t490;
    *(uint8_t*)0x7fff001fef36 = t491;
    *(uint8_t*)0x7fff001fef35 = t492;
    *(uint8_t*)0x7fff001fef34 = t493;
    *(uint8_t*)0x7fff001fef33 = t494;
    *(uint8_t*)0x7fff001fef32 = t495;
    *(uint8_t*)0x7fff001fef31 = t496;
    *(uint64_t*)0x7fff001fef30 = v8854;

    // 0x141f3fa54: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
    *(uint64_t*)0x7fff001fef60 = v8987;

    // 0x141f3fa70: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v9022;

    // 0x141f3fab2: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
    *(uint64_t*)0x7fff001fef98 = v9092;

    // 0x141f3fad2: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
    *(uint64_t*)0x7fff001fefb0 = v9127;

    // 0x141f3fb2a: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9206;

    // 0x141f3fb38: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9225;

    // 0x14049e141: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14049e145;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t525;
    *(uint8_t*)0x7fff001fee3e = t526;
    *(uint8_t*)0x7fff001fee3d = t527;
    *(uint8_t*)0x7fff001fee3c = t528;
    *(uint8_t*)0x7fff001fee3b = t529;
    *(uint8_t*)0x7fff001fee3a = t530;
    *(uint8_t*)0x7fff001fee39 = t531;
    *(uint64_t*)0x7fff001fee38 = v9474;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t532;
    *(uint8_t*)0x7fff001fee66 = t533;
    *(uint8_t*)0x7fff001fee65 = t534;
    *(uint8_t*)0x7fff001fee64 = t535;
    *(uint8_t*)0x7fff001fee63 = t536;
    *(uint8_t*)0x7fff001fee62 = t537;
    *(uint8_t*)0x7fff001fee61 = t538;
    *(uint64_t*)0x7fff001fee60 = v9480;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9484;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t539;
    *(uint8_t*)0x7fff001fee86 = t540;
    *(uint8_t*)0x7fff001fee85 = t541;
    *(uint8_t*)0x7fff001fee84 = t542;
    *(uint8_t*)0x7fff001fee83 = t543;
    *(uint8_t*)0x7fff001fee82 = t544;
    *(uint8_t*)0x7fff001fee81 = t545;
    *(uint64_t*)0x7fff001fee80 = v9486;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t546;
    *(uint8_t*)0x7fff001feebe = t547;
    *(uint8_t*)0x7fff001feebd = t548;
    *(uint8_t*)0x7fff001feebc = t549;
    *(uint8_t*)0x7fff001feebb = t550;
    *(uint8_t*)0x7fff001feeba = t551;
    *(uint8_t*)0x7fff001feeb9 = t552;
    *(uint64_t*)0x7fff001feeb8 = v9494;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t553;
    *(uint8_t*)0x7fff001fee2e = t554;
    *(uint8_t*)0x7fff001fee2d = t555;
    *(uint8_t*)0x7fff001fee2c = t556;
    *(uint8_t*)0x7fff001fee2b = t557;
    *(uint8_t*)0x7fff001fee2a = t558;
    *(uint8_t*)0x7fff001fee29 = t559;
    *(uint64_t*)0x7fff001fee28 = v9506;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9760;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t560;
    *(uint8_t*)0x7fff001fee2e = t561;
    *(uint8_t*)0x7fff001fee2d = t562;
    *(uint8_t*)0x7fff001fee2c = t563;
    *(uint8_t*)0x7fff001fee2b = t564;
    *(uint8_t*)0x7fff001fee2a = t565;
    *(uint8_t*)0x7fff001fee29 = t566;
    *(uint64_t*)0x7fff001fee28 = v9774;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9808;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t567;
    *(uint8_t*)0x7fff001fee26 = t568;
    *(uint8_t*)0x7fff001fee25 = t569;
    *(uint8_t*)0x7fff001fee24 = t570;
    *(uint8_t*)0x7fff001fee23 = t571;
    *(uint8_t*)0x7fff001fee22 = t572;
    *(uint8_t*)0x7fff001fee21 = t573;
    *(uint64_t*)0x7fff001fee20 = v9821;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t574;
    *(uint8_t*)0x7fff001fee1e = t575;
    *(uint8_t*)0x7fff001fee1d = t576;
    *(uint8_t*)0x7fff001fee1c = t577;
    *(uint8_t*)0x7fff001fee1b = t578;
    *(uint8_t*)0x7fff001fee1a = t579;
    *(uint8_t*)0x7fff001fee19 = t580;
    *(uint64_t*)0x7fff001fee18 = v9524;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9883;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t581;
    *(uint8_t*)0x7fff001fef1e = t582;
    *(uint8_t*)0x7fff001fef1d = t583;
    *(uint8_t*)0x7fff001fef1c = t584;
    *(uint8_t*)0x7fff001fef1b = t585;
    *(uint8_t*)0x7fff001fef1a = t586;
    *(uint8_t*)0x7fff001fef19 = t587;
    *(uint64_t*)0x7fff001fef18 = v9504;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t588;
    *(uint8_t*)0x7fff001fef26 = t589;
    *(uint8_t*)0x7fff001fef25 = t590;
    *(uint8_t*)0x7fff001fef24 = t591;
    *(uint8_t*)0x7fff001fef23 = t592;
    *(uint8_t*)0x7fff001fef22 = t593;
    *(uint8_t*)0x7fff001fef21 = t594;
    *(uint64_t*)0x7fff001fef20 = v9899;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t595;
    *(uint8_t*)0x7fff001fef2e = t596;
    *(uint8_t*)0x7fff001fef2d = t597;
    *(uint8_t*)0x7fff001fef2c = t598;
    *(uint8_t*)0x7fff001fef2b = t599;
    *(uint8_t*)0x7fff001fef2a = t600;
    *(uint8_t*)0x7fff001fef29 = t601;
    *(uint64_t*)0x7fff001fef28 = v9508;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t602;
    *(uint8_t*)0x7fff001fef36 = t603;
    *(uint8_t*)0x7fff001fef35 = t604;
    *(uint8_t*)0x7fff001fef34 = t605;
    *(uint8_t*)0x7fff001fef33 = t606;
    *(uint8_t*)0x7fff001fef32 = t607;
    *(uint8_t*)0x7fff001fef31 = t608;
    *(uint64_t*)0x7fff001fef30 = v9510;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9512;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t609;
    *(uint8_t*)0x7fff001fef56 = t610;
    *(uint8_t*)0x7fff001fef55 = t611;
    *(uint8_t*)0x7fff001fef54 = t612;
    *(uint8_t*)0x7fff001fef53 = t613;
    *(uint8_t*)0x7fff001fef52 = t614;
    *(uint8_t*)0x7fff001fef51 = t615;
    *(uint64_t*)0x7fff001fef50 = v9516;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v9518;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t616;
    *(uint8_t*)0x7fff001fef86 = t617;
    *(uint8_t*)0x7fff001fef85 = t618;
    *(uint8_t*)0x7fff001fef84 = t619;
    *(uint8_t*)0x7fff001fef83 = t620;
    *(uint8_t*)0x7fff001fef82 = t621;
    *(uint8_t*)0x7fff001fef81 = t622;
    *(uint64_t*)0x7fff001fef80 = v9896;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t623;
    *(uint8_t*)0x7fff001fef8e = t624;
    *(uint8_t*)0x7fff001fef8d = t625;
    *(uint8_t*)0x7fff001fef8c = t626;
    *(uint8_t*)0x7fff001fef8b = t627;
    *(uint8_t*)0x7fff001fef8a = t628;
    *(uint8_t*)0x7fff001fef89 = t629;
    *(uint64_t*)0x7fff001fef88 = v9526;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t630;
    *(uint8_t*)0x7fff001fefa6 = t631;
    *(uint8_t*)0x7fff001fefa5 = t632;
    *(uint8_t*)0x7fff001fefa4 = t633;
    *(uint8_t*)0x7fff001fefa3 = t634;
    *(uint8_t*)0x7fff001fefa2 = t635;
    *(uint8_t*)0x7fff001fefa1 = t636;
    *(uint64_t*)0x7fff001fefa0 = v9530;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10199;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10221;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t637;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v9587;
    *(uint8_t*)0x7fff001fed5e = v9588;
    *(uint8_t*)0x7fff001fed5d = v9589;
    *(uint8_t*)0x7fff001fed5c = v9590;
    *(uint8_t*)0x7fff001fed5b = v9591;
    *(uint8_t*)0x7fff001fed5a = v9592;
    *(uint8_t*)0x7fff001fed59 = v9593;
    *(uint8_t*)0x7fff001fed57 = v9568;
    *(uint8_t*)0x7fff001fed56 = v9569;
    *(uint8_t*)0x7fff001fed55 = v9570;
    *(uint8_t*)0x7fff001fed54 = v9571;
    *(uint8_t*)0x7fff001fed53 = v9572;
    *(uint8_t*)0x7fff001fed52 = v9573;
    *(uint8_t*)0x7fff001fed51 = v9574;
    *(uint128_t*)0x7fff001fed50 = v10254;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t638;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v9617;
    *(uint8_t*)0x7fff001fed7e = v9618;
    *(uint8_t*)0x7fff001fed7d = v9619;
    *(uint8_t*)0x7fff001fed7c = v9620;
    *(uint8_t*)0x7fff001fed7b = v9621;
    *(uint8_t*)0x7fff001fed7a = v9622;
    *(uint8_t*)0x7fff001fed79 = v9623;
    *(uint8_t*)0x7fff001fed77 = v9598;
    *(uint8_t*)0x7fff001fed76 = v9599;
    *(uint8_t*)0x7fff001fed75 = v9600;
    *(uint8_t*)0x7fff001fed74 = v9601;
    *(uint8_t*)0x7fff001fed73 = v9602;
    *(uint8_t*)0x7fff001fed72 = v9603;
    *(uint8_t*)0x7fff001fed71 = v9604;
    *(uint128_t*)0x7fff001fed70 = v10331;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t639;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v9658;
    *(uint8_t*)0x7fff001fed9e = v9659;
    *(uint8_t*)0x7fff001fed9d = v9660;
    *(uint8_t*)0x7fff001fed9c = v9661;
    *(uint8_t*)0x7fff001fed9b = v9662;
    *(uint8_t*)0x7fff001fed9a = v9663;
    *(uint8_t*)0x7fff001fed99 = v9664;
    *(uint8_t*)0x7fff001fed97 = v9647;
    *(uint8_t*)0x7fff001fed96 = v9648;
    *(uint8_t*)0x7fff001fed95 = v9649;
    *(uint8_t*)0x7fff001fed94 = v9650;
    *(uint8_t*)0x7fff001fed93 = v9651;
    *(uint8_t*)0x7fff001fed92 = v9652;
    *(uint8_t*)0x7fff001fed91 = v9653;
    *(uint128_t*)0x7fff001fed90 = v10408;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t640;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9764;
    *(uint8_t*)0x7fff001fedde = v9765;
    *(uint8_t*)0x7fff001feddd = v9766;
    *(uint8_t*)0x7fff001feddc = v9767;
    *(uint8_t*)0x7fff001feddb = v9768;
    *(uint8_t*)0x7fff001fedda = v9769;
    *(uint8_t*)0x7fff001fedd9 = v9770;
    *(uint8_t*)0x7fff001fedd7 = v9726;
    *(uint8_t*)0x7fff001fedd6 = v9727;
    *(uint8_t*)0x7fff001fedd5 = v9728;
    *(uint8_t*)0x7fff001fedd4 = v9729;
    *(uint8_t*)0x7fff001fedd3 = v9730;
    *(uint8_t*)0x7fff001fedd2 = v9731;
    *(uint8_t*)0x7fff001fedd1 = v9732;
    *(uint128_t*)0x7fff001fedd0 = v10561;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t641;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9954;
    *(uint8_t*)0x7fff001fee3e = v9955;
    *(uint8_t*)0x7fff001fee3d = v9956;
    *(uint8_t*)0x7fff001fee3c = v9957;
    *(uint8_t*)0x7fff001fee3b = v9958;
    *(uint8_t*)0x7fff001fee3a = v9959;
    *(uint8_t*)0x7fff001fee39 = v9960;
    *(uint8_t*)0x7fff001fee37 = v9943;
    *(uint8_t*)0x7fff001fee36 = v9944;
    *(uint8_t*)0x7fff001fee35 = v9945;
    *(uint8_t*)0x7fff001fee34 = v9946;
    *(uint8_t*)0x7fff001fee33 = v9947;
    *(uint8_t*)0x7fff001fee32 = v9948;
    *(uint8_t*)0x7fff001fee31 = v9949;
    *(uint128_t*)0x7fff001fee30 = v10790;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t642;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v9976;
    *(uint8_t*)0x7fff001fee4e = v9977;
    *(uint8_t*)0x7fff001fee4d = v9978;
    *(uint8_t*)0x7fff001fee4c = v9979;
    *(uint8_t*)0x7fff001fee4b = v9980;
    *(uint8_t*)0x7fff001fee4a = v9981;
    *(uint8_t*)0x7fff001fee49 = v9982;
    *(uint8_t*)0x7fff001fee47 = v9965;
    *(uint8_t*)0x7fff001fee46 = v9966;
    *(uint8_t*)0x7fff001fee45 = v9967;
    *(uint8_t*)0x7fff001fee44 = v9968;
    *(uint8_t*)0x7fff001fee43 = v9969;
    *(uint8_t*)0x7fff001fee42 = v9970;
    *(uint8_t*)0x7fff001fee41 = v9971;
    *(uint128_t*)0x7fff001fee40 = v10829;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t643;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v10017;
    *(uint8_t*)0x7fff001fee6e = v10018;
    *(uint8_t*)0x7fff001fee6d = v10019;
    *(uint8_t*)0x7fff001fee6c = v10020;
    *(uint8_t*)0x7fff001fee6b = v10021;
    *(uint8_t*)0x7fff001fee6a = v10022;
    *(uint8_t*)0x7fff001fee69 = v10023;
    *(uint8_t*)0x7fff001fee67 = v9998;
    *(uint8_t*)0x7fff001fee66 = v9999;
    *(uint8_t*)0x7fff001fee65 = v10000;
    *(uint8_t*)0x7fff001fee64 = v10001;
    *(uint8_t*)0x7fff001fee63 = v10002;
    *(uint8_t*)0x7fff001fee62 = v10003;
    *(uint8_t*)0x7fff001fee61 = v10004;
    *(uint128_t*)0x7fff001fee60 = v10906;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t644;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v10077;
    *(uint8_t*)0x7fff001fee9e = v10078;
    *(uint8_t*)0x7fff001fee9d = v10079;
    *(uint8_t*)0x7fff001fee9c = v10080;
    *(uint8_t*)0x7fff001fee9b = v10081;
    *(uint8_t*)0x7fff001fee9a = v10082;
    *(uint8_t*)0x7fff001fee99 = v10083;
    *(uint8_t*)0x7fff001fee97 = v10058;
    *(uint8_t*)0x7fff001fee96 = v10059;
    *(uint8_t*)0x7fff001fee95 = v10060;
    *(uint8_t*)0x7fff001fee94 = v10061;
    *(uint8_t*)0x7fff001fee93 = v10062;
    *(uint8_t*)0x7fff001fee92 = v10063;
    *(uint8_t*)0x7fff001fee91 = v10064;
    *(uint128_t*)0x7fff001fee90 = v11021;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t645;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v10107;
    *(uint8_t*)0x7fff001feeae = v10108;
    *(uint8_t*)0x7fff001feead = v10109;
    *(uint8_t*)0x7fff001feeac = v10110;
    *(uint8_t*)0x7fff001feeab = v10111;
    *(uint8_t*)0x7fff001feeaa = v10112;
    *(uint8_t*)0x7fff001feea9 = v10113;
    *(uint8_t*)0x7fff001feea7 = v10088;
    *(uint8_t*)0x7fff001feea6 = v10089;
    *(uint8_t*)0x7fff001feea5 = v10090;
    *(uint8_t*)0x7fff001feea4 = v10091;
    *(uint8_t*)0x7fff001feea3 = v10092;
    *(uint8_t*)0x7fff001feea2 = v10093;
    *(uint8_t*)0x7fff001feea1 = v10094;
    *(uint128_t*)0x7fff001feea0 = v11060;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t646;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v10118;
    *(uint8_t*)0x7fff001feebe = v10119;
    *(uint8_t*)0x7fff001feebd = v10120;
    *(uint8_t*)0x7fff001feebc = v10121;
    *(uint8_t*)0x7fff001feebb = v10122;
    *(uint8_t*)0x7fff001feeba = v10123;
    *(uint8_t*)0x7fff001feeb9 = v10124;
    *(uint8_t*)0x7fff001feeb7 = v10099;
    *(uint8_t*)0x7fff001feeb6 = v10100;
    *(uint8_t*)0x7fff001feeb5 = v10101;
    *(uint8_t*)0x7fff001feeb4 = v10102;
    *(uint8_t*)0x7fff001feeb3 = v10103;
    *(uint8_t*)0x7fff001feeb2 = v10104;
    *(uint8_t*)0x7fff001feeb1 = v10105;
    *(uint128_t*)0x7fff001feeb0 = v11099;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t647;
    *(uint8_t*)0x7fff001feff6 = t648;
    *(uint8_t*)0x7fff001feff5 = t649;
    *(uint8_t*)0x7fff001feff4 = t650;
    *(uint8_t*)0x7fff001feff3 = t651;
    *(uint8_t*)0x7fff001feff2 = t652;
    *(uint8_t*)0x7fff001feff1 = t653;
    *(uint64_t*)0x7fff001feff0 = v11243;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = t654;
    *(uint8_t*)0x7fff001fefee = t655;
    *(uint8_t*)0x7fff001fefed = t656;
    *(uint8_t*)0x7fff001fefec = t657;
    *(uint8_t*)0x7fff001fefeb = t658;
    *(uint8_t*)0x7fff001fefea = t659;
    *(uint8_t*)0x7fff001fefe9 = t660;
    *(uint64_t*)0x7fff001fefe8 = v11235;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v11237;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t668;
    *(uint8_t*)0x7fff001fefde = t669;
    *(uint8_t*)0x7fff001fefdd = t670;
    *(uint8_t*)0x7fff001fefdc = t671;
    *(uint8_t*)0x7fff001fefdb = t672;
    *(uint8_t*)0x7fff001fefda = t673;
    *(uint8_t*)0x7fff001fefd9 = t674;
    *(uint64_t*)0x7fff001fefd8 = v11247;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t675;
    *(uint8_t*)0x7fff001fefd6 = t676;
    *(uint8_t*)0x7fff001fefd5 = t677;
    *(uint8_t*)0x7fff001fefd4 = t678;
    *(uint8_t*)0x7fff001fefd3 = t679;
    *(uint8_t*)0x7fff001fefd2 = t680;
    *(uint8_t*)0x7fff001fefd1 = t681;
    *(uint64_t*)0x7fff001fefd0 = v11245;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = t682;
    *(uint8_t*)0x7fff001fef96 = t683;
    *(uint8_t*)0x7fff001fef95 = t684;
    *(uint8_t*)0x7fff001fef94 = t685;
    *(uint8_t*)0x7fff001fef93 = t686;
    *(uint8_t*)0x7fff001fef92 = t687;
    *(uint8_t*)0x7fff001fef91 = t688;
    *(uint64_t*)0x7fff001fef90 = v11233;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v11317;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v11341;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v11304;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v11371;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v11395;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v11393;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v11395;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v11452;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v11491;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v11518;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fedd7 = t689;
    *(uint8_t*)0x7fff001fedd6 = t690;
    *(uint8_t*)0x7fff001fedd5 = t691;
    *(uint8_t*)0x7fff001fedd4 = t692;
    *(uint8_t*)0x7fff001fedd3 = t693;
    *(uint8_t*)0x7fff001fedd2 = t694;
    *(uint8_t*)0x7fff001fedd1 = t695;
    *(uint64_t*)0x7fff001fedd0 = v11497;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v11499;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t696;
    *(uint8_t*)0x7fff001fee9e = t697;
    *(uint8_t*)0x7fff001fee9d = t698;
    *(uint8_t*)0x7fff001fee9c = t699;
    *(uint8_t*)0x7fff001fee9b = t700;
    *(uint8_t*)0x7fff001fee9a = t701;
    *(uint8_t*)0x7fff001fee99 = t702;
    *(uint64_t*)0x7fff001fee98 = v11503;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t703;
    *(uint8_t*)0x7fff001feebe = t704;
    *(uint8_t*)0x7fff001feebd = t705;
    *(uint8_t*)0x7fff001feebc = t706;
    *(uint8_t*)0x7fff001feebb = t707;
    *(uint8_t*)0x7fff001feeba = t708;
    *(uint8_t*)0x7fff001feeb9 = t709;
    *(uint64_t*)0x7fff001feeb8 = v11586;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v11627;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v11633;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v11637;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed97 = t710;
    *(uint8_t*)0x7fff001fed96 = t711;
    *(uint8_t*)0x7fff001fed95 = t712;
    *(uint8_t*)0x7fff001fed94 = t713;
    *(uint8_t*)0x7fff001fed93 = t714;
    *(uint8_t*)0x7fff001fed92 = t715;
    *(uint8_t*)0x7fff001fed91 = t716;
    *(uint64_t*)0x7fff001fed90 = v11639;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fedcf = t717;
    *(uint8_t*)0x7fff001fedce = t718;
    *(uint8_t*)0x7fff001fedcd = t719;
    *(uint8_t*)0x7fff001fedcc = t720;
    *(uint8_t*)0x7fff001fedcb = t721;
    *(uint8_t*)0x7fff001fedca = t722;
    *(uint8_t*)0x7fff001fedc9 = t723;
    *(uint64_t*)0x7fff001fedc8 = v11647;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v11659;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v11913;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v11927;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v11961;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v11974;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t724;
    *(uint8_t*)0x7fff001fed2e = t725;
    *(uint8_t*)0x7fff001fed2d = t726;
    *(uint8_t*)0x7fff001fed2c = t727;
    *(uint8_t*)0x7fff001fed2b = t728;
    *(uint8_t*)0x7fff001fed2a = t729;
    *(uint8_t*)0x7fff001fed29 = t730;
    *(uint64_t*)0x7fff001fed28 = v11677;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v12036;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t731;
    *(uint8_t*)0x7fff001fee2e = t732;
    *(uint8_t*)0x7fff001fee2d = t733;
    *(uint8_t*)0x7fff001fee2c = t734;
    *(uint8_t*)0x7fff001fee2b = t735;
    *(uint8_t*)0x7fff001fee2a = t736;
    *(uint8_t*)0x7fff001fee29 = t737;
    *(uint64_t*)0x7fff001fee28 = v11657;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v12052;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t738;
    *(uint8_t*)0x7fff001fee3e = t739;
    *(uint8_t*)0x7fff001fee3d = t740;
    *(uint8_t*)0x7fff001fee3c = t741;
    *(uint8_t*)0x7fff001fee3b = t742;
    *(uint8_t*)0x7fff001fee3a = t743;
    *(uint8_t*)0x7fff001fee39 = t744;
    *(uint64_t*)0x7fff001fee38 = v11661;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t745;
    *(uint8_t*)0x7fff001fee46 = t746;
    *(uint8_t*)0x7fff001fee45 = t747;
    *(uint8_t*)0x7fff001fee44 = t748;
    *(uint8_t*)0x7fff001fee43 = t749;
    *(uint8_t*)0x7fff001fee42 = t750;
    *(uint8_t*)0x7fff001fee41 = t751;
    *(uint64_t*)0x7fff001fee40 = v11663;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v11665;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v11669;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11671;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t752;
    *(uint8_t*)0x7fff001fee96 = t753;
    *(uint8_t*)0x7fff001fee95 = t754;
    *(uint8_t*)0x7fff001fee94 = t755;
    *(uint8_t*)0x7fff001fee93 = t756;
    *(uint8_t*)0x7fff001fee92 = t757;
    *(uint8_t*)0x7fff001fee91 = t758;
    *(uint64_t*)0x7fff001fee90 = v12049;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v11679;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t759;
    *(uint8_t*)0x7fff001feeb6 = t760;
    *(uint8_t*)0x7fff001feeb5 = t761;
    *(uint8_t*)0x7fff001feeb4 = t762;
    *(uint8_t*)0x7fff001feeb3 = t763;
    *(uint8_t*)0x7fff001feeb2 = t764;
    *(uint8_t*)0x7fff001feeb1 = t765;
    *(uint64_t*)0x7fff001feeb0 = v11683;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v12352;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v12374;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t766;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = v11811;
    *(uint8_t*)0x7fff001fecce = v11812;
    *(uint8_t*)0x7fff001feccd = v11813;
    *(uint8_t*)0x7fff001feccc = v11814;
    *(uint8_t*)0x7fff001feccb = v11815;
    *(uint8_t*)0x7fff001fecca = v11816;
    *(uint8_t*)0x7fff001fecc9 = v11817;
    *(uint8_t*)0x7fff001fecc7 = v11800;
    *(uint8_t*)0x7fff001fecc6 = v11801;
    *(uint8_t*)0x7fff001fecc5 = v11802;
    *(uint8_t*)0x7fff001fecc4 = v11803;
    *(uint8_t*)0x7fff001fecc3 = v11804;
    *(uint8_t*)0x7fff001fecc2 = v11805;
    *(uint8_t*)0x7fff001fecc1 = v11806;
    *(uint128_t*)0x7fff001fecc0 = v12559;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t767;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v11917;
    *(uint8_t*)0x7fff001fed0e = v11918;
    *(uint8_t*)0x7fff001fed0d = v11919;
    *(uint8_t*)0x7fff001fed0c = v11920;
    *(uint8_t*)0x7fff001fed0b = v11921;
    *(uint8_t*)0x7fff001fed0a = v11922;
    *(uint8_t*)0x7fff001fed09 = v11923;
    *(uint8_t*)0x7fff001fed07 = v11879;
    *(uint8_t*)0x7fff001fed06 = v11880;
    *(uint8_t*)0x7fff001fed05 = v11881;
    *(uint8_t*)0x7fff001fed04 = v11882;
    *(uint8_t*)0x7fff001fed03 = v11883;
    *(uint8_t*)0x7fff001fed02 = v11884;
    *(uint8_t*)0x7fff001fed01 = v11885;
    *(uint128_t*)0x7fff001fed00 = v12712;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t768;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v12107;
    *(uint8_t*)0x7fff001fed6e = v12108;
    *(uint8_t*)0x7fff001fed6d = v12109;
    *(uint8_t*)0x7fff001fed6c = v12110;
    *(uint8_t*)0x7fff001fed6b = v12111;
    *(uint8_t*)0x7fff001fed6a = v12112;
    *(uint8_t*)0x7fff001fed69 = v12113;
    *(uint8_t*)0x7fff001fed67 = v12096;
    *(uint8_t*)0x7fff001fed66 = v12097;
    *(uint8_t*)0x7fff001fed65 = v12098;
    *(uint8_t*)0x7fff001fed64 = v12099;
    *(uint8_t*)0x7fff001fed63 = v12100;
    *(uint8_t*)0x7fff001fed62 = v12101;
    *(uint8_t*)0x7fff001fed61 = v12102;
    *(uint128_t*)0x7fff001fed60 = v12941;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t769;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v12129;
    *(uint8_t*)0x7fff001fed7e = v12130;
    *(uint8_t*)0x7fff001fed7d = v12131;
    *(uint8_t*)0x7fff001fed7c = v12132;
    *(uint8_t*)0x7fff001fed7b = v12133;
    *(uint8_t*)0x7fff001fed7a = v12134;
    *(uint8_t*)0x7fff001fed79 = v12135;
    *(uint8_t*)0x7fff001fed77 = v12118;
    *(uint8_t*)0x7fff001fed76 = v12119;
    *(uint8_t*)0x7fff001fed75 = v12120;
    *(uint8_t*)0x7fff001fed74 = v12121;
    *(uint8_t*)0x7fff001fed73 = v12122;
    *(uint8_t*)0x7fff001fed72 = v12123;
    *(uint8_t*)0x7fff001fed71 = v12124;
    *(uint128_t*)0x7fff001fed70 = v12980;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t770;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v12230;
    *(uint8_t*)0x7fff001fedce = v12231;
    *(uint8_t*)0x7fff001fedcd = v12232;
    *(uint8_t*)0x7fff001fedcc = v12233;
    *(uint8_t*)0x7fff001fedcb = v12234;
    *(uint8_t*)0x7fff001fedca = v12235;
    *(uint8_t*)0x7fff001fedc9 = v12236;
    *(uint8_t*)0x7fff001fedc7 = v12211;
    *(uint8_t*)0x7fff001fedc6 = v12212;
    *(uint8_t*)0x7fff001fedc5 = v12213;
    *(uint8_t*)0x7fff001fedc4 = v12214;
    *(uint8_t*)0x7fff001fedc3 = v12215;
    *(uint8_t*)0x7fff001fedc2 = v12216;
    *(uint8_t*)0x7fff001fedc1 = v12217;
    *(uint128_t*)0x7fff001fedc0 = v13171;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t771;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v12271;
    *(uint8_t*)0x7fff001fedee = v12272;
    *(uint8_t*)0x7fff001feded = v12273;
    *(uint8_t*)0x7fff001fedec = v12274;
    *(uint8_t*)0x7fff001fedeb = v12275;
    *(uint8_t*)0x7fff001fedea = v12276;
    *(uint8_t*)0x7fff001fede9 = v12277;
    *(uint8_t*)0x7fff001fede7 = v12252;
    *(uint8_t*)0x7fff001fede6 = v12253;
    *(uint8_t*)0x7fff001fede5 = v12254;
    *(uint8_t*)0x7fff001fede4 = v12255;
    *(uint8_t*)0x7fff001fede3 = v12256;
    *(uint8_t*)0x7fff001fede2 = v12257;
    *(uint8_t*)0x7fff001fede1 = v12258;
    *(uint128_t*)0x7fff001fede0 = v13248;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v13400;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t772;
    *(uint8_t*)0x7fff001feefe = t773;
    *(uint8_t*)0x7fff001feefd = t774;
    *(uint8_t*)0x7fff001feefc = t775;
    *(uint8_t*)0x7fff001feefb = t776;
    *(uint8_t*)0x7fff001feefa = t777;
    *(uint8_t*)0x7fff001feef9 = t778;
    *(uint64_t*)0x7fff001feef8 = v13398;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = t779;
    *(uint8_t*)0x7fff001feef6 = t780;
    *(uint8_t*)0x7fff001feef5 = t781;
    *(uint8_t*)0x7fff001feef4 = t782;
    *(uint8_t*)0x7fff001feef3 = t783;
    *(uint8_t*)0x7fff001feef2 = t784;
    *(uint8_t*)0x7fff001feef1 = t785;
    *(uint64_t*)0x7fff001feef0 = v13388;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t786;
    *(uint8_t*)0x7fff001feeee = t787;
    *(uint8_t*)0x7fff001feeed = t788;
    *(uint8_t*)0x7fff001feeec = t789;
    *(uint8_t*)0x7fff001feeeb = t790;
    *(uint8_t*)0x7fff001feeea = t791;
    *(uint8_t*)0x7fff001feee9 = t792;
    *(uint64_t*)0x7fff001feee8 = v13396;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint64_t*)0x7fff001feee0 = v13386;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = t793;
    *(uint8_t*)0x7fff001feede = t794;
    *(uint8_t*)0x7fff001feedd = t795;
    *(uint8_t*)0x7fff001feedc = t796;
    *(uint8_t*)0x7fff001feedb = t797;
    *(uint8_t*)0x7fff001feeda = t798;
    *(uint8_t*)0x7fff001feed9 = t799;
    *(uint64_t*)0x7fff001feed8 = v13390;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13404;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t800;
    *(uint8_t*)0x7fff001feece = t801;
    *(uint8_t*)0x7fff001feecd = t802;
    *(uint8_t*)0x7fff001feecc = t803;
    *(uint8_t*)0x7fff001feecb = t804;
    *(uint8_t*)0x7fff001feeca = t805;
    *(uint8_t*)0x7fff001feec9 = t806;
    *(uint64_t*)0x7fff001feec8 = v13402;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v13382;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v13514;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v13545;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t807;
    *(uint8_t*)0x7fff001fecce = t808;
    *(uint8_t*)0x7fff001feccd = t809;
    *(uint8_t*)0x7fff001feccc = t810;
    *(uint8_t*)0x7fff001feccb = t811;
    *(uint8_t*)0x7fff001fecca = t812;
    *(uint8_t*)0x7fff001fecc9 = t813;
    *(uint64_t*)0x7fff001fecc8 = v13560;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v13589;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t814;
    *(uint8_t*)0x7fff001fed7e = t815;
    *(uint8_t*)0x7fff001fed7d = t816;
    *(uint8_t*)0x7fff001fed7c = t817;
    *(uint8_t*)0x7fff001fed7b = t818;
    *(uint8_t*)0x7fff001fed7a = t819;
    *(uint8_t*)0x7fff001fed79 = t820;
    *(uint64_t*)0x7fff001fed78 = v13626;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v13644;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t821;
    *(uint8_t*)0x7fff001fedce = t822;
    *(uint8_t*)0x7fff001fedcd = t823;
    *(uint8_t*)0x7fff001fedcc = t824;
    *(uint8_t*)0x7fff001fedcb = t825;
    *(uint8_t*)0x7fff001fedca = t826;
    *(uint8_t*)0x7fff001fedc9 = t827;
    *(uint64_t*)0x7fff001fedc8 = v13665;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v13701;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t828;
    *(uint8_t*)0x7fff001fec86 = t829;
    *(uint8_t*)0x7fff001fec85 = t830;
    *(uint8_t*)0x7fff001fec84 = t831;
    *(uint8_t*)0x7fff001fec83 = t832;
    *(uint8_t*)0x7fff001fec82 = t833;
    *(uint8_t*)0x7fff001fec81 = t834;
    *(uint64_t*)0x7fff001fec80 = v13699;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v13697;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v13779;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13811;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t835;
    *(uint8_t*)0x7fff001fee26 = t836;
    *(uint8_t*)0x7fff001fee25 = t837;
    *(uint8_t*)0x7fff001fee24 = t838;
    *(uint8_t*)0x7fff001fee23 = t839;
    *(uint8_t*)0x7fff001fee22 = t840;
    *(uint8_t*)0x7fff001fee21 = t841;
    *(uint64_t*)0x7fff001fee20 = v13809;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t842;
    *(uint8_t*)0x107df725c1f9f68a = t842;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t843;
    *(uint8_t*)0x107df725c1f9f68a = t843;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t844;
    *(uint8_t*)0x107df725c1f9f68a = t844;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t845;
    *(uint8_t*)0x107df725c1f9f68a = t845;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t846;
    *(uint8_t*)0x107df725c1f9f68a = t846;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t847;
    *(uint8_t*)0x107df725c1f9f68a = t847;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t848;
    *(uint8_t*)0x107df725c1f9f68a = t848;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t849;
    *(uint8_t*)0x107df725c1f9f68a = t849;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t850;
    *(uint8_t*)0x107df725c1f9f68a = t850;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t851;
    *(uint8_t*)0x107df725c1f9f68a = t851;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t852;
    *(uint8_t*)0x107df725c1f9f68a = t852;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t853;
    *(uint8_t*)0x107df725c1f9f68a = t853;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t854;
    *(uint8_t*)0x107df725c1f9f68a = t854;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t855;
    *(uint8_t*)0x107df725c1f9f68a = t855;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t856;
    *(uint8_t*)0x107df725c1f9f68a = t856;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t857;
    *(uint8_t*)0x107df725c1f9f68a = t857;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t858;
    *(uint8_t*)0x107df725c1f9f68a = t858;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t859;
    *(uint8_t*)0x107df725c1f9f68a = t859;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t860;
    *(uint8_t*)0x107df725c1f9f68a = t860;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t861;
    *(uint8_t*)0x107df725c1f9f68a = t861;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t862;
    *(uint8_t*)0x107df725c1f9f68a = t862;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t863;
    *(uint8_t*)0x107df725c1f9f68a = t863;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t864;
    *(uint8_t*)0x107df725c1f9f68a = t864;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t865;
    *(uint8_t*)0x107df725c1f9f68a = t865;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t866;
    *(uint8_t*)0x107df725c1f9f68a = t866;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t867;
    *(uint8_t*)0x107df725c1f9f68a = t867;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t868;
    *(uint8_t*)0x107df725c1f9f68a = t868;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t869;
    *(uint8_t*)0x107df725c1f9f68a = t869;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t870;
    *(uint8_t*)0x107df725c1f9f68a = t870;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t871;
    *(uint8_t*)0x107df725c1f9f68a = t871;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t872;
    *(uint8_t*)0x107df725c1f9f68a = t872;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t873;
    *(uint8_t*)0x107df725c1f9f68a = t873;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t874;
    *(uint8_t*)0x107df725c1f9f68a = t874;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t875;
    *(uint8_t*)0x107df725c1f9f68a = t875;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t876;
    *(uint8_t*)0x107df725c1f9f68a = t876;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t877;
    *(uint8_t*)0x107df725c1f9f68a = t877;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t878;
    *(uint8_t*)0x107df725c1f9f68a = t878;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t879;
    *(uint8_t*)0x107df725c1f9f68a = t879;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t880;
    *(uint8_t*)0x107df725c1f9f68a = t880;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t881;
    *(uint8_t*)0x107df725c1f9f68a = t881;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t882;
    *(uint8_t*)0x107df725c1f9f68a = t882;
```
