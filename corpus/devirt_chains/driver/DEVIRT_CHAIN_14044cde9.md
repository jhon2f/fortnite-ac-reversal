# Devirtualized pseudocode — chain driver_14044cde9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044cde9` |
| seed | `0x4c8799c8d50e31b4` |
| insns_emulated | `3968` |
| expected_insns | `1274` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a58` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1229 |
| raw mem_writes | 6529 |
| stmts after lifting | 2652 |
| constant-only writes before fold | 1391 |
| constant-only writes after fold  | 1391 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 751 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a5a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3131)
    t2 = zext<?>(v3134)
    t3 = concat(extract<63:8>(v3169), (extract<7:0>(v3134) ^ 0x1))
    t4 = concat(extract<63:8>(v2054), 0x0)
    t5 = concat(0x0, (extract<7:0>(v3134) ^ 0x1))
    t6 = zext<?>(v3528)
    t7 = (v3529 * v3533)
    t8 = (v3572 - v3535)
    t9 = (v3590 + v3535)
   t10 = (v3702 * v3710)
   t11 = (v3718 - v3712)
   t12 = (v3734 + v3726)
   t13 = (v3744 + v3712)
   t14 = (v3807 - v3805)
   t15 = (v3817 - v3796)
   t16 = (v3827 + v3819)
   t17 = (v3837 - v3562)
   t18 = (v3850 + v3796)
   t19 = (v3858 - v3868)
   t20 = (v3883 + v3875)
   t21 = (v3897 * v3710)
   t22 = (v3909 - v3905)
   t23 = (v3925 + v3917)
   t24 = (v3935 + v3905)
   t25 = (v4043 - v4045)
   t26 = (v4047 + v4036)
   t27 = (v4063 + v4055)
   t28 = concat(0x0, (0x1 | (extract<7:0>(v3134) ^ 0x1)))
   t29 = zext<?>(v4529)
   t30 = (v4530 * v4504)
   t31 = (v4484 + v4532)
   t32 = (v4545 - v4532)
   t33 = (v4569 + v4561)
   t34 = (v3809 - v4581)
   t35 = (v4596 + v4588)
   t36 = (v4606 + v4581)
   t37 = (v4618 - v4553)
   t38 = zext<?>(v4649)
   t39 = (v4647 >> 0x36)
   t40 = (v4610 + v4620)
   t41 = (v4731 + v4716)
   t42 = zext<?>(v4793)
   t43 = (v4806 >> 0x14)
   t44 = zext<?>(v4919)
   t45 = zext<?>(v4927)
   t46 = zext<?>(v4935)
   t47 = (v4943 >> 0x15)
   t48 = zext<?>(v4963)
   t49 = zext<?>(v4966)
   t50 = concat(0x0, (((~(v4983) & ~(v4987)) == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v5008)
   t52 = zext<?>(v5017)
   t53 = (v5030 << 0x15)
   t54 = (v4936 | v5042)
   t55 = (v5069 >> 0x29)
   t56 = zext<?>(v5105)
   t57 = zext<?>(v5113)
   t58 = (v5056 >> 0x2a)
   t59 = zext<?>(v5148)
   t60 = zext<?>(v5157)
   t61 = concat(0x0, (((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v5209 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5213)
   t64 = zext<?>(v5216)
   t65 = zext<?>(v5224)
   t66 = (v5290 & v5049)
   t67 = zext<?>(v5315)
   t68 = zext<?>(v5326)
   t69 = zext<?>(v5350)
   t70 = (v5342 << 0x2a)
   t71 = (v5292 | v5358)
   t72 = (v5374 >> 0x3f)
   t73 = zext<?>(v5392)
   t74 = (v5400 >> 0x3e)
   t75 = concat(0x0, (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0))
   t76 = concat(0x0, (((v5209 == 1) ? 0x1 : 0x0) & v5186))
   t77 = concat(0x0, ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186)))
   t78 = concat(extract<63:8>(v5372), ((v5467 == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v5372), (((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))))
   t80 = concat(extract<63:8>(v5372), ((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)))
   t81 = concat(extract<63:8>(v5372), (((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5376)))
   t82 = concat(extract<63:8>(v5423), 0x0)
   t83 = concat(0x0, (((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5376)))
   t84 = zext<?>(v5563)
   t85 = (v5564 << 0x3f)
   t86 = ((extract<0:0>((v5365 >> 0x3f)) == 0) ? v5365 : (v5365 & (v5365 - 0x8000000000000000)))
   t87 = (v5574 | v5566)
   t88 = (v5576 - v5596)
   t89 = (v5614 + v5604)
   t90 = (v5723 ^ v5719)
   t91 = (v5725 * v5719)
   t92 = (v5736 >> 0x3c)
   t93 = (v5745 >> 0x20)
   t94 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t95 = (v5754 ^ v5732)
   t96 = (v5770 ^ v5768)
   t97 = (v5772 * v5768)
   t98 = (v5783 >> 0x3c)
   t99 = (v5792 >> 0x20)
  t100 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
  t101 = (v5761 * v5719)
  t102 = (v5801 ^ v5779)
  t103 = (v5812 * v5768)
  t104 = (v5808 ^ v5819)
  t105 = (v5832 ^ v5830)
  t106 = (v5834 * v5830)
  t107 = (v5845 >> 0x3c)
  t108 = (v5854 >> 0x20)
  t109 = (v5856 >> (zext<64>(extract<7:0>(v5847)) & 0x3f))
  t110 = (v5870 ^ v5823)
  t111 = (v5863 ^ v5841)
  t112 = (v5879 * v5830)
  t113 = (v5886 ^ v5819)
  t114 = (v5897 ^ v5890)
  t115 = (v5899 | v5872)
  t116 = (v5915 ^ v5913)
  t117 = (v5917 * v5913)
  t118 = (v5928 >> 0x3c)
  t119 = (v5937 >> 0x20)
  t120 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
  t121 = (v5946 ^ v5924)
  t122 = (v5953 * v5913)
  t123 = (v5960 ^ v5819)
  t124 = (v5971 ^ v5964)
  t125 = (v5984 * v5992)
  t126 = (v6011 * v6009)
  t127 = (v6017 + v6013)
  t128 = (v5973 | v5906)
  t129 = concat(0x0, ((v6032 == 0) ? 0x1 : 0x0))
  t130 = zext<?>(v6038)
  t131 = (v6072 ^ v6070)
  t132 = (v6076 * v6070)
  t133 = (v6087 >> 0x3c)
  t134 = (v6096 >> 0x20)
  t135 = (v6098 >> (zext<64>(extract<7:0>(v6089)) & 0x3f))
  t136 = (v6105 ^ v6083)
  t137 = (v6121 ^ v6119)
  t138 = (v6123 * v6119)
  t139 = (v6134 >> 0x3c)
  t140 = (v6143 >> 0x20)
  t141 = (v6145 >> (zext<64>(extract<7:0>(v6136)) & 0x3f))
  t142 = (v6112 * v6070)
  t143 = (v6152 ^ v6130)
  t144 = (v6163 * v6119)
  t145 = (v6159 ^ v6170)
  t146 = (v6183 ^ v6181)
  t147 = (v6187 * v6181)
  t148 = (v6198 >> 0x3c)
  t149 = (v6207 >> 0x20)
  t150 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t151 = (v6223 ^ v6174)
  t152 = (v6216 ^ v6194)
  t153 = (v6232 * v6181)
  t154 = (v6239 ^ v6170)
  t155 = (v6250 ^ v6243)
  t156 = (v6306 + v6298)
  t157 = (v6252 | v6225)
  t158 = concat(extract<63:8>(v6324), ((v6329 == 1) ? 0x1 : 0x0))
  t159 = (v6335 ^ v6333)
  t160 = (v6348 * v6333)
  t161 = (v6359 >> 0x3c)
  t162 = (v6368 >> 0x20)
  t163 = (v6370 >> (zext<64>(extract<7:0>(v6361)) & 0x3f))
  t164 = (v6377 ^ v6355)
  t165 = (v6384 * v6333)
  t166 = (v6391 ^ v6170)
  t167 = concat(0x0, ((v6424 == 1) ? 0x1 : 0x0))
  t168 = (v6432 ^ v6430)
  t169 = (v6434 * v6430)
  t170 = (v6445 >> 0x3c)
  t171 = (v6454 >> 0x20)
  t172 = (v6456 >> (zext<64>(extract<7:0>(v6447)) & 0x3f))
  t173 = (v6463 ^ v6441)
  t174 = (v6490 * v6430)
  t175 = (v6497 ^ v6170)
  t176 = (v6316 + v6501)
  t177 = (v6531 + v6523)
  t178 = (v6592 + v6584)
  t179 = (v6316 + v6653)
  t180 = (v6729 ^ v6727)
  t181 = (v6731 * v6727)
  t182 = (v6742 >> 0x3c)
  t183 = (v6751 >> 0x20)
  t184 = (v6753 >> (zext<64>(extract<7:0>(v6744)) & 0x3f))
  t185 = (v6767 + v6715)
  t186 = (v6760 ^ v6738)
  t187 = (v6777 * v6727)
  t188 = (v6790 ^ v6788)
  t189 = (v6792 * v6788)
  t190 = (v6803 >> 0x3c)
  t191 = (v6812 >> 0x20)
  t192 = (v6814 >> (zext<64>(extract<7:0>(v6805)) & 0x3f))
  t193 = (v6821 ^ v6799)
  t194 = (v6828 * v6788)
  t195 = (v6835 ^ v6784)
  t196 = (v6846 ^ v6839)
  t197 = (v6857 ^ v6855)
  t198 = (v6859 * v6855)
  t199 = (v6870 >> 0x3c)
  t200 = (v6879 >> 0x20)
  t201 = (v6881 >> (zext<64>(extract<7:0>(v6872)) & 0x3f))
  t202 = (v6888 ^ v6866)
  t203 = (v6895 * v6855)
  t204 = (v6902 ^ v6784)
  t205 = (v6915 ^ v6913)
  t206 = (v6917 * v6913)
  t207 = (v6928 >> 0x3c)
  t208 = (v6937 >> 0x20)
  t209 = (v6939 >> (zext<64>(extract<7:0>(v6930)) & 0x3f))
  t210 = (v6953 ^ v6906)
  t211 = (v6955 | v6848)
  t212 = (v6946 ^ v6924)
  t213 = (v6969 * v6913)
  t214 = (v6976 ^ v6784)
  t215 = (v6987 ^ v6980)
  t216 = (v6989 | v6962)
  t217 = concat(0x0, ((v7034 == 1) ? 0x1 : 0x0))
  t218 = (v6723 ^ v7175)
  t219 = (v7177 * v7175)
  t220 = (v7188 >> 0x3c)
  t221 = (v7197 >> 0x20)
  t222 = (v7199 >> (zext<64>(extract<7:0>(v7190)) & 0x3f))
  t223 = concat(extract<63:8>(v6980), 0xad)
  t224 = (v7206 ^ v7184)
  t225 = (v7228 * v7175)
  t226 = (v7235 ^ v6784)
  t227 = (v7239 + v6316)
  t228 = (v7286 + v7278)
  t229 = (v7296 + v7038)
  t230 = (v7340 + v7338)
  t231 = -(v7573)
  t232 = (v7575 * v7435)
  t233 = (v7587 - v7573)
  t234 = (v7589 - v7583)
  t235 = (v7583 + v7573)
  t236 = zext<?>(v7674)
  t237 = zext<?>(v7682)
  t238 = zext<?>(v7695)
  t239 = zext<?>(v7700)
  t240 = zext<?>(v7708)
  t241 = (v7736 >> 0x1d)
  t242 = zext<?>(v7745)
  t243 = zext<?>(v7748)
  t244 = zext<?>(v7756)
  t245 = zext<?>(v7759)
  t246 = concat(0x0, (((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v7819)
  t248 = (v7820 << 0x1d)
  t249 = zext<?>(v7844)
  t250 = zext<?>(v7852)
  t251 = (v7869 >> 0x3a)
  t252 = concat(0x0, extract<7:0>(v7871))
  t253 = concat(extract<63:8>(v7749), 0x0)
  t254 = concat(extract<63:8>(v7845), (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v7938)
  t256 = zext<?>(v7947)
  t257 = concat(extract<63:8>(v7853), ((v7961 == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, ((((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0) & ((v7961 == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, (((((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0) & ((v7961 == 1) ? 0x1 : 0x0)) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, ((((((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0) & ((v7961 == 1) ? 0x1 : 0x0)) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7871)))
  t261 = concat(0x0, (extract<7:0>(v7871) - ((((((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0) & ((v7961 == 1) ? 0x1 : 0x0)) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7871))))
  t262 = zext<?>(v8012)
  t263 = (v8013 << 0x3a)
  t264 = (v7837 & v8022)
  t265 = (v8024 | v8015)
  t266 = -(v8031)
  t267 = (v8319 * v8327)
  t268 = (v8333 - v8031)
  t269 = (v8335 - v8329)
  t270 = (v8357 + v8031)
  t271 = (v8462 * v3805)
  t272 = (v8407 * v8327)
  t273 = (v8458 - v8474)
  t274 = (v8464 - v8474)
  t275 = (v8528 - v8504)
  t276 = -(v8552)
  t277 = (v8592 + v8584)
  t278 = (v8676 ^ v8695)
  t279 = (v8695 - v8686)
  t280 = (v8712 + v8704)
  t281 = (v8753 + v8761)
  t282 = (v8786 - v8784)
  t283 = (v8796 + v8788)
  t284 = (v8808 + v8816)
  t285 = (v8839 * v8697)
  t286 = (v8845 * v8697)
  t287 = (v8847 + v6185)
  t288 = (v8859 + v8841)
  t289 = (v8947 + v6501)
  t290 = (v9108 * v8327)
  t291 = (v9120 * v8327)
  t292 = (v9126 + v9122)
  t293 = (v9148 + v9140)
  t294 = (v9170 + v9162)
  t295 = (v9192 + v9184)
  t296 = (v9214 + v9206)
  t297 = (v9238 + v9236)
  t298 = (v9116 + v2794)
  t299 = (v9308 + v9300)
  t300 = (v9310 + v7408)
  t301 = (v9492 * v9490)
  t302 = (v9498 >> 0x20)
  t303 = (v9507 >> 0x3c)
  t304 = (v9500 >> (zext<64>(extract<7:0>(v9509)) & 0x3f))
  t305 = (v9516 ^ v9494)
  t306 = (v9525 * v9490)
  t307 = (v9532 ^ v9486)
  t308 = (v9557 * v9536)
  t309 = -(v9559)
  t310 = (v9575 * v9536)
  t311 = (v9581 ^ v9486)
  t312 = (v9583 ^ v9577)
  t313 = (v9597 * v9536)
  t314 = (v9603 - v9599)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<63:56>(v3090)
  t400 = extract<55:48>(v3090)
  t401 = extract<47:40>(v3090)
  t402 = extract<39:32>(v3090)
  t403 = extract<31:24>(v3090)
  t404 = extract<23:16>(v3090)
  t405 = extract<15:8>(v3090)
  t406 = extract<31:0>(v3090)
  t407 = (v3131 >> 0x1f)
  t408 = extract<63:56>(v3135)
  t409 = extract<55:48>(v3135)
  t410 = extract<47:40>(v3135)
  t411 = extract<39:32>(v3135)
  t412 = extract<31:24>(v3134)
  t413 = extract<23:16>(v3134)
  t414 = extract<15:8>(v3134)
  t415 = (extract<7:0>(v3134) ^ 0x1)
  t416 = zext<?>(v3527)
  t417 = extract<63:56>(v3612)
  t418 = extract<55:48>(v3612)
  t419 = extract<47:40>(v3612)
  t420 = extract<39:32>(v3612)
  t421 = extract<31:24>(v3612)
  t422 = extract<23:16>(v3612)
  t423 = extract<15:8>(v3612)
  t424 = extract<63:56>(v3775)
  t425 = extract<55:48>(v3775)
  t426 = extract<47:40>(v3775)
  t427 = extract<39:32>(v3775)
  t428 = extract<31:24>(v3775)
  t429 = extract<23:16>(v3775)
  t430 = extract<15:8>(v3775)
  t431 = extract<63:56>(v3805)
  t432 = extract<55:48>(v3805)
  t433 = extract<47:40>(v3805)
  t434 = extract<39:32>(v3805)
  t435 = extract<31:24>(v3805)
  t436 = extract<23:16>(v3805)
  t437 = extract<15:8>(v3805)
  t438 = extract<63:56>(v3955)
  t439 = extract<55:48>(v3955)
  t440 = extract<47:40>(v3955)
  t441 = extract<39:32>(v3955)
  t442 = extract<31:24>(v3955)
  t443 = extract<23:16>(v3955)
  t444 = extract<15:8>(v3955)
  t445 = (0x1 | (extract<7:0>(v3134) ^ 0x1))
  t446 = zext<?>(v4528)
  t447 = extract<31:0>(v4647)
  t448 = extract<63:56>(v4697)
  t449 = extract<55:48>(v4697)
  t450 = extract<47:40>(v4697)
  t451 = extract<39:32>(v4697)
  t452 = extract<31:24>(v4697)
  t453 = extract<23:16>(v4697)
  t454 = extract<15:8>(v4697)
  t455 = extract<31:0>(v4774)
  t456 = (extract<31:0>(v4774) & 0x1fffff)
  t457 = (v4793 & 0x1fffff)
  t458 = extract<31:0>(v4947)
  t459 = (extract<31:0>(v4947) & 0x1fffff)
  t460 = (v4919 - v4927)
  t461 = (v4963 + extract<31:0>(v4989))
  t462 = extract<31:0>(v4989)
  t463 = extract<63:56>(v4945)
  t464 = extract<55:48>(v4945)
  t465 = extract<47:40>(v4945)
  t466 = extract<39:32>(v4945)
  t467 = extract<31:24>(v4945)
  t468 = extract<23:16>(v4945)
  t469 = extract<15:8>(v4945)
  t470 = (v5008 & 0x1fffff)
  t471 = extract<31:0>(v5121)
  t472 = (extract<31:0>(v5121) & 0x1fffff)
  t473 = (v4966 - v5105)
  t474 = (v5017 & 0x1fffff)
  t475 = extract<31:0>(v5211)
  t476 = (v5213 & v5017)
  t477 = (v5216 | extract<31:0>(v5180))
  t478 = (v5148 + v5224)
  t479 = (v5315 & 0x1fffff)
  t480 = (0x1fffff & v5315)
  t481 = extract<31:0>(v5376)
  t482 = (v5157 - v5326)
  t483 = (v5224 & 0x1fffff)
  t484 = (((((v5467 == 1) ? 0x1 : 0x0) & ((((~(v5174) & ~(v5178)) == 1) ? 0x1 : 0x0) | (((v5209 == 1) ? 0x1 : 0x0) & v5186))) | (((~(v5432) & ~(v5436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5376))
  t485 = zext<?>(v5562)
  t486 = extract<63:56>(v5576)
  t487 = extract<55:48>(v5576)
  t488 = extract<47:40>(v5576)
  t489 = extract<39:32>(v5576)
  t490 = extract<31:24>(v5576)
  t491 = extract<23:16>(v5576)
  t492 = extract<15:8>(v5576)
  t493 = extract<63:56>(v5994)
  t494 = extract<55:48>(v5994)
  t495 = extract<47:40>(v5994)
  t496 = extract<39:32>(v5994)
  t497 = extract<31:24>(v5994)
  t498 = extract<23:16>(v5994)
  t499 = extract<15:8>(v5994)
  t500 = (extract<31:0>(v6036) & v3134)
  t501 = extract<63:56>(v6185)
  t502 = extract<55:48>(v6185)
  t503 = extract<47:40>(v6185)
  t504 = extract<39:32>(v6185)
  t505 = extract<31:24>(v6185)
  t506 = extract<23:16>(v6185)
  t507 = extract<15:8>(v6185)
  t508 = (v6402 - v6409)
  t509 = extract<63:56>(v6501)
  t510 = extract<55:48>(v6501)
  t511 = extract<47:40>(v6501)
  t512 = extract<39:32>(v6501)
  t513 = extract<31:24>(v6501)
  t514 = extract<23:16>(v6501)
  t515 = extract<15:8>(v6501)
  t516 = extract<63:56>(v6316)
  t517 = extract<55:48>(v6316)
  t518 = extract<47:40>(v6316)
  t519 = extract<39:32>(v6316)
  t520 = extract<31:24>(v6316)
  t521 = extract<23:16>(v6316)
  t522 = extract<15:8>(v6316)
  t523 = extract<63:56>(v7053)
  t524 = extract<55:48>(v7053)
  t525 = extract<47:40>(v7053)
  t526 = extract<39:32>(v7053)
  t527 = extract<31:24>(v7053)
  t528 = extract<23:16>(v7053)
  t529 = extract<15:8>(v7053)
  t530 = extract<63:56>(v7066)
  t531 = extract<55:48>(v7066)
  t532 = extract<47:40>(v7066)
  t533 = extract<39:32>(v7066)
  t534 = extract<31:24>(v7066)
  t535 = extract<23:16>(v7066)
  t536 = extract<15:8>(v7066)
  t537 = extract<63:56>(v7079)
  t538 = extract<55:48>(v7079)
  t539 = extract<47:40>(v7079)
  t540 = extract<39:32>(v7079)
  t541 = extract<31:24>(v7079)
  t542 = extract<23:16>(v7079)
  t543 = extract<15:8>(v7079)
  t544 = extract<63:56>(v7092)
  t545 = extract<55:48>(v7092)
  t546 = extract<47:40>(v7092)
  t547 = extract<39:32>(v7092)
  t548 = extract<31:24>(v7092)
  t549 = extract<23:16>(v7092)
  t550 = extract<15:8>(v7092)
  t551 = extract<63:56>(v7408)
  t552 = extract<55:48>(v7408)
  t553 = extract<47:40>(v7408)
  t554 = extract<39:32>(v7408)
  t555 = extract<31:24>(v7408)
  t556 = extract<23:16>(v7408)
  t557 = extract<15:8>(v7408)
  t558 = extract<63:56>(v7649)
  t559 = extract<55:48>(v7649)
  t560 = extract<47:40>(v7649)
  t561 = extract<39:32>(v7649)
  t562 = extract<31:24>(v7649)
  t563 = extract<23:16>(v7649)
  t564 = extract<15:8>(v7649)
  t565 = extract<31:0>(v7672)
  t566 = (v7695 & 0x1fffffff)
  t567 = (v7682 & 0x1fffffff)
  t568 = extract<31:0>(v7738)
  t569 = (v7745 & 0x1fffffff)
  t570 = -(v7708)
  t571 = -(extract<31:0>(v7799))
  t572 = (v7756 & 0x1fffffff)
  t573 = (v7819 & 0x1fffffff)
  t574 = (v7852 - v7844)
  t575 = (v7759 + extract<31:0>(v7799))
  t576 = -(v7938)
  t577 = (v7947 & 0x1fffffff)
  t578 = (extract<7:0>(v7871) - ((((((~(v7793) & ~(v7797)) == 1) ? 0x1 : 0x0) & ((v7961 == 1) ? 0x1 : 0x0)) | (((~(v7930) & ~(v7934)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7871)))
  t579 = zext<?>(v8011)
  t580 = extract<63:56>(v8241)
  t581 = extract<55:48>(v8241)
  t582 = extract<47:40>(v8241)
  t583 = extract<39:32>(v8241)
  t584 = extract<31:24>(v8241)
  t585 = extract<23:16>(v8241)
  t586 = extract<15:8>(v8241)
  t587 = extract<63:56>(v8273)
  t588 = extract<55:48>(v8273)
  t589 = extract<47:40>(v8273)
  t590 = extract<39:32>(v8273)
  t591 = extract<31:24>(v8273)
  t592 = extract<23:16>(v8273)
  t593 = extract<15:8>(v8273)
  t594 = extract<63:56>(v8365)
  t595 = extract<55:48>(v8365)
  t596 = extract<47:40>(v8365)
  t597 = extract<39:32>(v8365)
  t598 = extract<31:24>(v8365)
  t599 = extract<23:16>(v8365)
  t600 = extract<15:8>(v8365)
  t601 = extract<63:56>(v8646)
  t602 = extract<55:48>(v8646)
  t603 = extract<47:40>(v8646)
  t604 = extract<39:32>(v8646)
  t605 = extract<31:24>(v8646)
  t606 = extract<23:16>(v8646)
  t607 = extract<15:8>(v8646)
  t608 = extract<63:56>(v8765)
  t609 = extract<55:48>(v8765)
  t610 = extract<47:40>(v8765)
  t611 = extract<39:32>(v8765)
  t612 = extract<31:24>(v8765)
  t613 = extract<23:16>(v8765)
  t614 = extract<15:8>(v8765)
  t615 = extract<63:56>(v8820)
  t616 = extract<55:48>(v8820)
  t617 = extract<47:40>(v8820)
  t618 = extract<39:32>(v8820)
  t619 = extract<31:24>(v8820)
  t620 = extract<23:16>(v8820)
  t621 = extract<15:8>(v8820)
  t622 = extract<63:56>(v8863)
  t623 = extract<55:48>(v8863)
  t624 = extract<47:40>(v8863)
  t625 = extract<39:32>(v8863)
  t626 = extract<31:24>(v8863)
  t627 = extract<23:16>(v8863)
  t628 = extract<15:8>(v8863)
  t629 = extract<63:56>(v9364)
  t630 = extract<55:48>(v9364)
  t631 = extract<47:40>(v9364)
  t632 = extract<39:32>(v9364)
  t633 = extract<31:24>(v9364)
  t634 = extract<23:16>(v9364)
  t635 = extract<15:8>(v9364)
  t636 = extract<63:56>(v9372)
  t637 = extract<55:48>(v9372)
  t638 = extract<47:40>(v9372)
  t639 = extract<39:32>(v9372)
  t640 = extract<31:24>(v9372)
  t641 = extract<23:16>(v9372)
  t642 = extract<15:8>(v9372)
  t643 = extract<63:56>(v9404)
  t644 = extract<55:48>(v9404)
  t645 = extract<47:40>(v9404)
  t646 = extract<39:32>(v9404)
  t647 = extract<31:24>(v9404)
  t648 = extract<23:16>(v9404)
  t649 = extract<15:8>(v9404)
  t650 = extract<63:56>(v9402)
  t651 = extract<55:48>(v9402)
  t652 = extract<47:40>(v9402)
  t653 = extract<39:32>(v9402)
  t654 = extract<31:24>(v9402)
  t655 = extract<23:16>(v9402)
  t656 = extract<15:8>(v9402)
  t657 = extract<7:0>(v9550)
  t658 = (0x2 * extract<7:0>(v9550))
  t659 = (0x3 * extract<7:0>(v9550))
  t660 = (0x4 * extract<7:0>(v9550))
  t661 = (0x5 * extract<7:0>(v9550))
  t662 = (0x6 * extract<7:0>(v9550))
  t663 = (0x7 * extract<7:0>(v9550))
  t664 = (0x8 * extract<7:0>(v9550))
  t665 = (0x9 * extract<7:0>(v9550))
  t666 = (0xa * extract<7:0>(v9550))
  t667 = (0xb * extract<7:0>(v9550))
  t668 = (0xc * extract<7:0>(v9550))
  t669 = (0xd * extract<7:0>(v9550))
  t670 = (0xe * extract<7:0>(v9550))
  t671 = (0xf * extract<7:0>(v9550))
  t672 = (0x10 * extract<7:0>(v9550))
  t673 = (0x11 * extract<7:0>(v9550))
  t674 = (0x12 * extract<7:0>(v9550))
  t675 = (0x13 * extract<7:0>(v9550))
  t676 = (0x14 * extract<7:0>(v9550))
  t677 = (0x15 * extract<7:0>(v9550))
  t678 = (0x16 * extract<7:0>(v9550))
  t679 = (0x17 * extract<7:0>(v9550))
  t680 = (0x18 * extract<7:0>(v9550))
  t681 = (0x19 * extract<7:0>(v9550))
  t682 = (0x1a * extract<7:0>(v9550))
  t683 = (0x1b * extract<7:0>(v9550))
  t684 = (0x1c * extract<7:0>(v9550))
  t685 = (0x1d * extract<7:0>(v9550))
  t686 = (0x1e * extract<7:0>(v9550))
  t687 = (0x1f * extract<7:0>(v9550))
  t688 = (0x20 * extract<7:0>(v9550))
  t689 = (0x21 * extract<7:0>(v9550))
  t690 = (0x22 * extract<7:0>(v9550))
  t691 = (0x23 * extract<7:0>(v9550))
  t692 = (0x24 * extract<7:0>(v9550))
  t693 = (0x25 * extract<7:0>(v9550))
  t694 = (0x26 * extract<7:0>(v9550))
  t695 = (0x27 * extract<7:0>(v9550))
  t696 = (0x28 * extract<7:0>(v9550))
  t697 = (0x29 * extract<7:0>(v9550))
  t698 = (0x2a * extract<7:0>(v9550))
  t699 = (0x2b * extract<7:0>(v9550))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427d10a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14053c7ce: mov rbp, rsp
    rbp = v2770;

    // 0x14053c7dd: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14053c7ec: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14053c7f4: mov r10, r12
    r10 = v2673;

    // 0x14053c808: mov r11, rax
    r11 = v2824;

    // 0x14053c820: mov rdi, rsi
    rdi = v2792;

    // 0x14053c82a: mov rcx, rdi
    rcx = v2857;

    // 0x14053c831: mov rax, rdi
    rax = v2857;

    // 0x14053c853: mov rdi, rsi
    rdi = v2792;

    // 0x14053c85d: mov rcx, rdi
    rcx = v2927;

    // 0x14053c864: mov r8, rdi
    r8 = v2927;

    // 0x14053c88f: mov r8, rsi
    r8 = v2792;

    // 0x14053c899: mov rcx, r8
    rcx = v2994;

    // 0x14053c8a0: mov r9, r8
    r9 = v2994;

    // 0x14053c8ce: mov r8, rsi
    r8 = v2792;

    // 0x14053c8d8: mov rcx, r8
    rcx = v3068;

    // 0x14053c8df: mov r9, r8
    r9 = v3068;

    // 0x14053c8e6: mov r10, qword ptr [r10 + 0x88]
    r10 = v2058;

    // 0x14053c908: mov edx, r10d
    rdx = t1;

    // 0x14053c90b: shr edx, 0x1f
    rdx = t2;

    // 0x14053c922: mov r12d, edx
    r12 = t2;

    // 0x14053c925: xor r12b, 1
    r12 = t3;

    // 0x14053c934: mov rdx, rsi
    rdx = v2792;

    // 0x14053c93b: mov rax, rsi
    rax = v2792;

    // 0x14053c977: sete r14b
    r14 = t4;

    // 0x14053c9fa: or al, r12b
    rax = t5;

    // 0x14053c9fd: movzx eax, al
    rax = t6;

    // 0x14053ca00: mov r12, qword ptr [rbp - 0x28]
    r12 = v2886;

    // 0x14053ca08: imul rax, rdi
    rax = t7;

    // 0x14053ca1e: mov rdi, rdx
    rdi = v3556;

    // 0x14053ca28: mov r15, qword ptr [rbp - 0x88]
    r15 = v2794;

    // 0x14053ca35: sub rcx, rax
    rcx = t8;

    // 0x14053ca38: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2824;

    // 0x14053ca3f: add rdx, rax
    rdx = t9;

    // 0x14053ca46: mov r9, rdi
    r9 = v3558;

    // 0x14053ca49: add rdx, rcx
    rdx = v3598;

    // 0x14053ca5d: mov rcx, r12
    rcx = v3531;

    // 0x14053ca95: add rcx, rdi
    rcx = v3679;

    // 0x14053ca98: mov r11, qword ptr [rbp - 0x80]
    r11 = v3135;

    // 0x14053ca9c: imul rcx, r11
    rcx = t10;

    // 0x14053caa0: mov rax, r8
    rax = v3564;

    // 0x14053caa6: sub rax, rcx
    rax = t11;

    // 0x14053cab3: add rdi, rax
    rdi = t12;

    // 0x14053cab9: add rdx, rcx
    rdx = t13;

    // 0x14053cac4: add rdx, rdi
    rdx = v3752;

    // 0x14053cad8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x14053cadc: mov rdx, qword ptr [rbx + 0x120]
    rdx = v2057;

    // 0x14053caea: sub r14, rdx
    r14 = t14;

    // 0x14053caed: mov rcx, r14
    rcx = v3809;

    // 0x14053caf0: sub rcx, rax
    rcx = t15;

    // 0x14053cafd: add rdi, rcx
    rdi = t16;

    // 0x14053cb00: mov rcx, rdx
    rcx = v3805;

    // 0x14053cb0a: sub rcx, r15
    rcx = t17;

    // 0x14053cb0d: add rcx, rax
    rcx = t18;

    // 0x14053cb1d: sub rcx, r10
    rcx = t19;

    // 0x14053cb2a: add rax, rcx
    rax = t20;

    // 0x14053cb31: add rax, rdi
    rax = v3885;

    // 0x14053cb34: imul rax, r11
    rax = t21;

    // 0x14053cb3b: sub r8, rax
    r8 = t22;

    // 0x14053cb48: add rcx, r8
    rcx = t23;

    // 0x14053cb4e: add r10, rax
    r10 = t24;

    // 0x14053cb55: add r10, rcx
    r10 = v3943;

    // 0x14053cb9d: mov rcx, rdx
    rcx = v3805;

    // 0x14053cba7: sub rcx, rdx
    rcx = t25;

    // 0x14053cbaa: add rcx, rax
    rcx = t26;

    // 0x14053cbb7: add r9, rcx
    r9 = t27;

    // 0x14053cbc7: mov rax, r12
    rax = v3531;

    // 0x14053cbda: mov rax, qword ptr [rbx + 0xf0]
    rax = v2406;

    // 0x14053cbeb: mov rdi, rax
    rdi = v4102;

    // 0x14053cbee: mov r12, rax
    r12 = v4102;

    // 0x14053cbf1: xor rdi, rsi
    rdi = v4104;

    // 0x14053cbf8: mov rcx, rdi
    rcx = v4117;

    // 0x14053cbff: mov rax, rdi
    rax = v4117;

    // 0x14053cc13: mov rdx, r12
    rdx = v4108;

    // 0x14053cc16: xor rdx, r11
    rdx = v4146;

    // 0x14053cc1d: mov rcx, rdx
    rcx = v4157;

    // 0x14053cc24: mov rbx, rdx
    rbx = v4157;

    // 0x14053cc56: mov rdi, r12
    rdi = v4108;

    // 0x14053cc59: xor rdi, rax
    rdi = v4224;

    // 0x14053cc60: mov rcx, rdi
    rcx = v4235;

    // 0x14053cc67: mov r11, rdi
    r11 = v4235;

    // 0x14053cc99: or rcx, rsi
    rcx = v4217;

    // 0x14053cca9: mov rdi, r12
    rdi = v4108;

    // 0x14053ccac: xor rdi, rsi
    rdi = v4333;

    // 0x14053ccb3: mov rcx, rdi
    rcx = v4344;

    // 0x14053ccba: mov r11, rdi
    r11 = v4344;

    // 0x14053cce5: mov rdx, rcx
    rdx = v4405;

    // 0x14053cce8: mov rax, qword ptr [rbp - 0x88]
    rax = v2794;

    // 0x14053cd09: imul r8, rdx
    r8 = v4094;

    // 0x14053cd0d: mov r9, rdx
    r9 = v4412;

    // 0x14053cd17: mov r11, rcx
    r11 = v4461;

    // 0x14053cd27: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x14053cd2b: mov rcx, qword ptr [rbx + 0xa8]
    rcx = v2315;

    // 0x14053cd4c: mov rax, qword ptr [rbp - 0x18]
    rax = v3516;

    // 0x14053cd52: or al, byte ptr [rbp - 0x40]
    rax = t28;

    // 0x14053cd55: movzx eax, al
    rax = t29;

    // 0x14053cd58: imul rax, rsi
    rax = t30;

    // 0x14053cd6c: add rdi, rax
    rdi = t31;

    // 0x14053cd6f: sub rdx, rax
    rdx = t32;

    // 0x14053cd7c: add rax, rdx
    rax = t33;

    // 0x14053cd8c: sub r14, rcx
    r14 = t34;

    // 0x14053cd99: add rsi, r14
    rsi = t35;

    // 0x14053cd9c: imul rsi, r9
    rsi = v4598;

    // 0x14053cda0: add rsi, rcx
    rsi = t36;

    // 0x14053cda3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3805;

    // 0x14053cdaa: sub rdx, rdi
    rdx = t37;

    // 0x14053cdad: mov r10, rdi
    r10 = v4553;

    // 0x14053cdb9: mov rdi, qword ptr [rbx + 0xf8]
    rdi = v2053;

    // 0x14053cdc0: mov r8d, edi
    r8 = t38;

    // 0x14053cdc3: shr rdi, cl
    rdi = t39;

    // 0x14053cdc6: add rsi, rdx
    rsi = t40;

    // 0x14053cdce: mov rdx, r12
    rdx = v4108;

    // 0x14053cde2: add r10, rax
    r10 = v4628;

    // 0x14053cdec: sub rsi, rax
    rsi = v4659;

    // 0x14053cdfc: add rax, rsi
    rax = t41;

    // 0x14053cdff: mov rsi, rax
    rsi = v4733;

    // 0x14053ce0d: add rdi, r8
    rdi = v4747;

    // 0x14053ce10: add rdx, rdi
    rdx = v4758;

    // 0x14053ce13: mov rdi, qword ptr [rbx + 0x150]
    rdi = v2403;

    // 0x14053ce20: lea r9d, [rdx + rdi]
    r9 = t42;

    // 0x14053ce24: mov eax, r9d
    rax = t42;

    // 0x14053ce27: sub r9d, ecx
    r9 = t42;

    // 0x14053ce2a: mov r15, rdi
    r15 = v4774;

    // 0x14053ce2d: shr r15, 0x14
    r15 = t43;

    // 0x14053ce31: mov rcx, rdx
    rcx = v4766;

    // 0x14053ce3b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4021;

    // 0x14053ce7f: mov rcx, rdi
    rcx = v4774;

    // 0x14053ce82: and edi, r11d
    rdi = t44;

    // 0x14053ce85: and eax, r11d
    rax = t45;

    // 0x14053ce88: and r9d, r11d
    r9 = t46;

    // 0x14053ce8b: mov rsi, rcx
    rsi = v4917;

    // 0x14053ce8e: mov r13, rcx
    r13 = v4917;

    // 0x14053ce91: shr rsi, 0x15
    rsi = t47;

    // 0x14053ce95: mov rcx, rdx
    rcx = v4766;

    // 0x14053ce9c: lea r8d, [rcx + rsi]
    r8 = t48;

    // 0x14053cea0: and esi, r11d
    rsi = t49;

    // 0x14053cea7: seta bl
    rbx = t50;

    // 0x14053ceb3: add r8d, ebx
    r8 = t51;

    // 0x14053ceb6: mov r12d, ebx
    r12 = t52;

    // 0x14053ceb9: mov ebx, r8d
    rbx = t51;

    // 0x14053cebc: sub r8d, r15d
    r8 = t51;

    // 0x14053cebf: sub r8d, edi
    r8 = t51;

    // 0x14053cec5: mov r10d, r8d
    r10 = t51;

    // 0x14053cec8: shl r8, 0x15
    r8 = t53;

    // 0x14053cecc: or r9, r8
    r9 = t54;

    // 0x14053cecf: mov r8, r13
    r8 = v4945;

    // 0x14053ced6: mov rdi, r13
    rdi = v4945;

    // 0x14053ced9: shr rdi, 0x29
    rdi = t55;

    // 0x14053cedd: mov rax, rdx
    rax = v4766;

    // 0x14053ceea: and ebx, r11d
    rbx = t56;

    // 0x14053ceed: and r10d, r11d
    r10 = t57;

    // 0x14053cef0: shr r8, 0x2a
    r8 = t58;

    // 0x14053cef4: mov rax, rdx
    rax = v4766;

    // 0x14053ceff: add eax, r8d
    rax = t59;

    // 0x14053cf02: and r8d, r11d
    r8 = t60;

    // 0x14053cf0a: seta r13b
    r13 = t61;

    // 0x14053cf12: add ecx, r12d
    rcx = t52;

    // 0x14053cf1d: sete dil
    rdi = t62;

    // 0x14053cf21: mov esi, edi
    rsi = t63;

    // 0x14053cf23: and esi, r12d
    rsi = t64;

    // 0x14053cf26: or esi, r13d
    rsi = t65;

    // 0x14053cf59: and r14, r9
    r14 = t66;

    // 0x14053cf65: add eax, esi
    rax = t67;

    // 0x14053cf67: mov r10d, eax
    r10 = t67;

    // 0x14053cf6a: and r10d, r11d
    r10 = t68;

    // 0x14053cf6d: sub eax, dword ptr [rbp - 0x38]
    rax = t67;

    // 0x14053cf70: sub eax, r9d
    rax = t67;

    // 0x14053cf73: and r11d, eax
    r11 = t69;

    // 0x14053cf76: shl rax, 0x2a
    rax = t70;

    // 0x14053cf7a: or r14, rax
    r14 = t71;

    // 0x14053cf7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4945;

    // 0x14053cf81: mov r15, rcx
    r15 = v5372;

    // 0x14053cf84: shr r15, 0x3f
    r15 = t72;

    // 0x14053cf88: mov rax, rdx
    rax = v4766;

    // 0x14053cf8f: xor r15d, eax
    r15 = t73;

    // 0x14053cf92: mov rax, rcx
    rax = v5372;

    // 0x14053cf95: shr rax, 0x3e
    rax = t74;

    // 0x14053cf9f: xor eax, r15d
    rax = t73;

    // 0x14053cfa5: seta dl
    rdx = t75;

    // 0x14053cfa8: and dil, byte ptr [rbp - 0x48]
    rdi = t76;

    // 0x14053cfac: or r13b, dil
    r13 = t77;

    // 0x14053cfaf: add esi, dword ptr [rbp - 0x50]
    rsi = t65;

    // 0x14053cfb8: sete cl
    rcx = t78;

    // 0x14053cfbb: and cl, r13b
    rcx = t79;

    // 0x14053cfbe: or cl, dl
    rcx = t80;

    // 0x14053cfc0: xor cl, al
    rcx = t81;

    // 0x14053cfc5: seta al
    rax = t82;

    // 0x14053cfe7: xor dl, cl
    rdx = t83;

    // 0x14053cfe9: movzx eax, dl
    rax = t84;

    // 0x14053cfec: shl rax, 0x3f
    rax = t85;

    // 0x14053cff0: btr r14, 0x3f
    r14 = t86;

    // 0x14053cff5: or r14, rax
    r14 = t87;

    // 0x14053cfff: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4897;

    // 0x14053d00a: sub r14, rcx
    r14 = t88;

    // 0x14053d00d: mov rsi, rcx
    rsi = v5596;

    // 0x14053d01a: add rcx, r14
    rcx = t89;

    // 0x14053d01d: mov r15, qword ptr [rbp - 0x30]
    r15 = v3610;

    // 0x14053d02f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2807;

    // 0x14053d043: sub rax, rcx
    rax = v5652;

    // 0x14053d053: add rcx, rsi
    rcx = v5612;

    // 0x14053d068: add rax, rdx
    rax = v5688;

    // 0x14053d07c: mov r10, qword ptr [rbp - 0x70]
    r10 = v3090;

    // 0x14053d080: mov rax, r10
    rax = v5721;

    // 0x14053d083: xor rax, rsi
    rax = t90;

    // 0x14053d086: imul rax, rsi
    rax = t91;

    // 0x14053d08a: mov rcx, rax
    rcx = v5732;

    // 0x14053d08d: shr rcx, 0x3c
    rcx = t92;

    // 0x14053d091: mov rdx, rax
    rdx = v5732;

    // 0x14053d094: shr rdx, 0x20
    rdx = t93;

    // 0x14053d098: shr rdx, cl
    rdx = t94;

    // 0x14053d09b: xor rdx, rax
    rdx = t95;

    // 0x14053d0a8: mov r8, r10
    r8 = v5721;

    // 0x14053d0ab: xor r8, rdi
    r8 = t96;

    // 0x14053d0ae: imul r8, rdi
    r8 = t97;

    // 0x14053d0b2: mov rcx, r8
    rcx = v5779;

    // 0x14053d0b5: shr rcx, 0x3c
    rcx = t98;

    // 0x14053d0b9: mov rax, r8
    rax = v5779;

    // 0x14053d0bc: shr rax, 0x20
    rax = t99;

    // 0x14053d0c0: shr rax, cl
    rax = t100;

    // 0x14053d0c3: imul rdx, rsi
    rdx = t101;

    // 0x14053d0c7: xor rax, r8
    rax = t102;

    // 0x14053d0ca: imul rax, rdi
    rax = t103;

    // 0x14053d0ce: xor rdx, rax
    rdx = t104;

    // 0x14053d0db: mov rdi, r10
    rdi = v5721;

    // 0x14053d0de: xor rdi, rsi
    rdi = t105;

    // 0x14053d0e1: imul rdi, rsi
    rdi = t106;

    // 0x14053d0e5: mov rcx, rdi
    rcx = v5841;

    // 0x14053d0e8: shr rcx, 0x3c
    rcx = t107;

    // 0x14053d0ec: mov r8, rdi
    r8 = v5841;

    // 0x14053d0ef: shr r8, 0x20
    r8 = t108;

    // 0x14053d0f3: shr r8, cl
    r8 = t109;

    // 0x14053d100: xor rcx, rdx
    rcx = t110;

    // 0x14053d103: xor r8, rdi
    r8 = t111;

    // 0x14053d106: imul r8, rsi
    r8 = t112;

    // 0x14053d10a: xor r8, rax
    r8 = t113;

    // 0x14053d117: xor rdx, r8
    rdx = t114;

    // 0x14053d11a: or rdx, rcx
    rdx = t115;

    // 0x14053d127: mov r8, r10
    r8 = v5721;

    // 0x14053d12a: xor r8, rsi
    r8 = t116;

    // 0x14053d12d: imul r8, rsi
    r8 = t117;

    // 0x14053d131: mov rcx, r8
    rcx = v5924;

    // 0x14053d134: shr rcx, 0x3c
    rcx = t118;

    // 0x14053d138: mov rdi, r8
    rdi = v5924;

    // 0x14053d13b: shr rdi, 0x20
    rdi = t119;

    // 0x14053d13f: shr rdi, cl
    rdi = t120;

    // 0x14053d142: xor rdi, r8
    rdi = t121;

    // 0x14053d145: imul rdi, rsi
    rdi = t122;

    // 0x14053d149: xor rdi, rax
    rdi = t123;

    // 0x14053d156: xor rax, rdi
    rax = t124;

    // 0x14053d16b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3135;

    // 0x14053d16f: imul rsi, rcx
    rsi = t125;

    // 0x14053d184: mov r11, rcx
    r11 = v5992;

    // 0x14053d187: imul r11, rsi
    r11 = t126;

    // 0x14053d195: add r13, r11
    r13 = t127;

    // 0x14053d198: or rax, rdx
    rax = t128;

    // 0x14053d1a0: setne al
    rax = t129;

    // 0x14053d1a3: and eax, ecx
    rax = t130;

    // 0x14053d1a8: mov r12, rax
    r12 = v6046;

    // 0x14053d1af: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14053d1b3: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x14053d1c4: mov rax, rcx
    rax = v6068;

    // 0x14053d1c7: mov r10, rcx
    r10 = v6068;

    // 0x14053d1ca: xor rax, rsi
    rax = t131;

    // 0x14053d1cd: imul rax, rsi
    rax = t132;

    // 0x14053d1d1: mov rcx, rax
    rcx = v6083;

    // 0x14053d1d4: shr rcx, 0x3c
    rcx = t133;

    // 0x14053d1d8: mov rdx, rax
    rdx = v6083;

    // 0x14053d1db: shr rdx, 0x20
    rdx = t134;

    // 0x14053d1df: shr rdx, cl
    rdx = t135;

    // 0x14053d1e2: xor rdx, rax
    rdx = t136;

    // 0x14053d1ef: mov r8, r10
    r8 = v6074;

    // 0x14053d1f2: xor r8, rdi
    r8 = t137;

    // 0x14053d1f5: imul r8, rdi
    r8 = t138;

    // 0x14053d1f9: mov rcx, r8
    rcx = v6130;

    // 0x14053d1fc: shr rcx, 0x3c
    rcx = t139;

    // 0x14053d200: mov rax, r8
    rax = v6130;

    // 0x14053d203: shr rax, 0x20
    rax = t140;

    // 0x14053d207: shr rax, cl
    rax = t141;

    // 0x14053d20a: imul rdx, rsi
    rdx = t142;

    // 0x14053d20e: xor rax, r8
    rax = t143;

    // 0x14053d211: imul rax, rdi
    rax = t144;

    // 0x14053d215: xor rdx, rax
    rdx = t145;

    // 0x14053d222: mov rdi, r10
    rdi = v6074;

    // 0x14053d225: mov rbx, r10
    rbx = v6074;

    // 0x14053d228: xor rdi, rsi
    rdi = t146;

    // 0x14053d22b: imul rdi, rsi
    rdi = t147;

    // 0x14053d22f: mov rcx, rdi
    rcx = v6194;

    // 0x14053d232: shr rcx, 0x3c
    rcx = t148;

    // 0x14053d236: mov r8, rdi
    r8 = v6194;

    // 0x14053d239: shr r8, 0x20
    r8 = t149;

    // 0x14053d23d: shr r8, cl
    r8 = t150;

    // 0x14053d24a: xor rcx, rdx
    rcx = t151;

    // 0x14053d24d: xor r8, rdi
    r8 = t152;

    // 0x14053d250: imul r8, rsi
    r8 = t153;

    // 0x14053d254: xor r8, rax
    r8 = t154;

    // 0x14053d261: xor rdx, r8
    rdx = t155;

    // 0x14053d272: mov r10, r9
    r10 = v5632;

    // 0x14053d275: mov r9, r15
    r9 = v5624;

    // 0x14053d27f: sub r11, r13
    r11 = v6013;

    // 0x14053d28c: add rdi, r11
    rdi = t156;

    // 0x14053d28f: mov r15, r11
    r15 = v6298;

    // 0x14053d296: mov r11, rdi
    r11 = v6318;

    // 0x14053d299: or rdx, rcx
    rdx = t157;

    // 0x14053d29c: sete dl
    rdx = t158;

    // 0x14053d2a9: mov rdi, rbx
    rdi = v6185;

    // 0x14053d2b0: xor rdi, rsi
    rdi = t159;

    // 0x14053d2b3: imul rdi, rsi
    rdi = t160;

    // 0x14053d2b7: mov rcx, rdi
    rcx = v6355;

    // 0x14053d2ba: shr rcx, 0x3c
    rcx = t161;

    // 0x14053d2be: mov r8, rdi
    r8 = v6355;

    // 0x14053d2c1: shr r8, 0x20
    r8 = t162;

    // 0x14053d2c5: shr r8, cl
    r8 = t163;

    // 0x14053d2c8: xor r8, rdi
    r8 = t164;

    // 0x14053d2cb: imul r8, rsi
    r8 = t165;

    // 0x14053d2d2: xor r8, rax
    r8 = t166;

    // 0x14053d2e4: sete dl
    rdx = t167;

    // 0x14053d2e7: mov r8, rdx
    r8 = v6426;

    // 0x14053d2f4: mov rsi, rbx
    rsi = v6185;

    // 0x14053d2f7: xor rsi, rdx
    rsi = t168;

    // 0x14053d2fa: imul rsi, rdx
    rsi = t169;

    // 0x14053d2fe: mov rcx, rsi
    rcx = v6441;

    // 0x14053d301: shr rcx, 0x3c
    rcx = t170;

    // 0x14053d305: mov rdi, rsi
    rdi = v6441;

    // 0x14053d308: shr rdi, 0x20
    rdi = t171;

    // 0x14053d30c: shr rdi, cl
    rdi = t172;

    // 0x14053d31a: xor rdi, rsi
    rdi = t173;

    // 0x14053d31d: imul rdi, rdx
    rdi = t174;

    // 0x14053d321: xor rdi, rax
    rdi = t175;

    // 0x14053d32b: lea rax, [r15 + rdi]
    rax = t176;

    // 0x14053d32f: mov rcx, r11
    rcx = v6322;

    // 0x14053d332: sub rax, r11
    rax = v6519;

    // 0x14053d33f: add r11, rax
    r11 = t177;

    // 0x14053d351: mov r8, rcx
    r8 = v6521;

    // 0x14053d35b: mov rax, r15
    rax = v6316;

    // 0x14053d365: sub rax, rdx
    rax = v6571;

    // 0x14053d372: add r13, rax
    r13 = t178;

    // 0x14053d37f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4108;

    // 0x14053d386: xor rdx, rax
    rdx = v6602;

    // 0x14053d38d: mov rcx, rdx
    rcx = v6613;

    // 0x14053d394: mov rsi, rdx
    rsi = v6613;

    // 0x14053d3b0: mov rax, qword ptr [rbp - 0x10]
    rax = v4021;

    // 0x14053d3c2: lea rdi, [r15 + rsi]
    rdi = t179;

    // 0x14053d3c6: sub rdi, r8
    rdi = v6697;

    // 0x14053d3c9: sub rdi, r11
    rdi = v6699;

    // 0x14053d3cc: sub rdi, r13
    rdi = v6707;

    // 0x14053d3cf: mov rdx, qword ptr [r14 + 0x50]
    rdx = v2054;

    // 0x14053d3d3: mov r10, r14
    r10 = v6066;

    // 0x14053d3e0: mov r14, rdx
    r14 = v6723;

    // 0x14053d3e3: xor r14, rbx
    r14 = t180;

    // 0x14053d3e6: imul r14, rbx
    r14 = t181;

    // 0x14053d3ea: mov rcx, r14
    rcx = v6738;

    // 0x14053d3ed: shr rcx, 0x3c
    rcx = t182;

    // 0x14053d3f1: mov rax, r14
    rax = v6738;

    // 0x14053d3f4: shr rax, 0x20
    rax = t183;

    // 0x14053d3f8: shr rax, cl
    rax = t184;

    // 0x14053d405: add r9, rdi
    r9 = t185;

    // 0x14053d408: xor rax, r14
    rax = t186;

    // 0x14053d40b: imul rax, rbx
    rax = t187;

    // 0x14053d419: mov rbx, rdx
    rbx = v6723;

    // 0x14053d41c: xor rbx, rdi
    rbx = t188;

    // 0x14053d41f: imul rbx, rdi
    rbx = t189;

    // 0x14053d423: mov rcx, rbx
    rcx = v6799;

    // 0x14053d426: shr rcx, 0x3c
    rcx = t190;

    // 0x14053d42a: mov r14, rbx
    r14 = v6799;

    // 0x14053d42d: shr r14, 0x20
    r14 = t191;

    // 0x14053d431: shr r14, cl
    r14 = t192;

    // 0x14053d434: xor r14, rbx
    r14 = t193;

    // 0x14053d437: imul r14, rdi
    r14 = t194;

    // 0x14053d43b: xor r14, rax
    r14 = t195;

    // 0x14053d448: xor rdi, r14
    rdi = t196;

    // 0x14053d455: mov r15, rdx
    r15 = v6723;

    // 0x14053d458: xor r15, r14
    r15 = t197;

    // 0x14053d45b: imul r15, r14
    r15 = t198;

    // 0x14053d45f: mov rcx, r15
    rcx = v6866;

    // 0x14053d462: shr rcx, 0x3c
    rcx = t199;

    // 0x14053d466: mov rbx, r15
    rbx = v6866;

    // 0x14053d469: shr rbx, 0x20
    rbx = t200;

    // 0x14053d46d: shr rbx, cl
    rbx = t201;

    // 0x14053d470: xor rbx, r15
    rbx = t202;

    // 0x14053d473: imul rbx, r14
    rbx = t203;

    // 0x14053d477: xor rbx, rax
    rbx = t204;

    // 0x14053d484: mov r15, rdx
    r15 = v6723;

    // 0x14053d487: xor r15, r14
    r15 = t205;

    // 0x14053d48a: imul r15, r14
    r15 = t206;

    // 0x14053d48e: mov rcx, r15
    rcx = v6924;

    // 0x14053d491: shr rcx, 0x3c
    rcx = t207;

    // 0x14053d495: mov r12, r15
    r12 = v6924;

    // 0x14053d498: shr r12, 0x20
    r12 = t208;

    // 0x14053d49c: shr r12, cl
    r12 = t209;

    // 0x14053d4a9: xor rcx, rbx
    rcx = t210;

    // 0x14053d4ac: or rcx, rdi
    rcx = t211;

    // 0x14053d4af: xor r12, r15
    r12 = t212;

    // 0x14053d4b2: imul r12, r14
    r12 = t213;

    // 0x14053d4b6: xor r12, rax
    r12 = t214;

    // 0x14053d4c3: xor rdi, r12
    rdi = t215;

    // 0x14053d4c6: mov r8, qword ptr [rbp - 0x28]
    r8 = v4412;

    // 0x14053d4ca: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4021;

    // 0x14053d4dc: or rdi, rcx
    rdi = t216;

    // 0x14053d4df: mov rcx, r10
    rcx = v6725;

    // 0x14053d4e2: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x14053d4ec: mov r15, qword ptr [rcx + 8]
    r15 = v2048;

    // 0x14053d4f0: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x14053d4f8: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x14053d506: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x14053d511: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x14053d529: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3612;

    // 0x14053d53f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3775;

    // 0x14053d555: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3955;

    // 0x14053d56b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4108;

    // 0x14053d572: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4302;

    // 0x14053d57d: sete r8b
    r8 = t217;

    // 0x14053d58b: xor rdx, rdi
    rdx = t218;

    // 0x14053d58e: imul rdx, rdi
    rdx = t219;

    // 0x14053d592: mov rcx, rdx
    rcx = v7184;

    // 0x14053d595: shr rcx, 0x3c
    rcx = t220;

    // 0x14053d599: mov rbx, rdx
    rbx = v7184;

    // 0x14053d59c: shr rbx, 0x20
    rbx = t221;

    // 0x14053d5a0: shr rbx, cl
    rbx = t222;

    // 0x14053d5a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4833;

    // 0x14053d5aa: mov r12b, byte ptr [rbp - 1]
    r12 = t223;

    // 0x14053d5b5: xor rbx, rdx
    rbx = t224;

    // 0x14053d5b8: imul rbx, rdi
    rbx = t225;

    // 0x14053d5bc: xor rbx, rax
    rbx = t226;

    // 0x14053d5bf: add rbx, qword ptr [rbp - 0xe0]
    rbx = t227;

    // 0x14053d5c6: sub rbx, qword ptr [rbp - 0xd8]
    rbx = v7246;

    // 0x14053d5cd: sub rbx, r11
    rbx = v7254;

    // 0x14053d5d0: sub rbx, r13
    rbx = v7262;

    // 0x14053d5d3: sub rbx, r9
    rbx = v7270;

    // 0x14053d5e0: add rdx, rbx
    rdx = t228;

    // 0x14053d5e3: mov rax, qword ptr [rbp - 0x100]
    rax = v5994;

    // 0x14053d5ea: add rax, r10
    rax = t229;

    // 0x14053d5ed: add rax, qword ptr [rbp - 0xf0]
    rax = v7298;

    // 0x14053d5f4: add rax, qword ptr [rbp - 0xe8]
    rax = v7306;

    // 0x14053d5fb: add rax, r13
    rax = v7314;

    // 0x14053d5fe: add rax, r9
    rax = v7322;

    // 0x14053d601: mov rcx, rax
    rcx = v7330;

    // 0x14053d60e: add rax, rcx
    rax = t230;

    // 0x14053d611: mov rdi, rax
    rdi = v7342;

    // 0x14053d614: mov rax, qword ptr [rbp - 0xb0]
    rax = v2807;

    // 0x14053d623: mov r11, qword ptr [rbp - 0x68]
    r11 = v7126;

    // 0x14053d627: mov rsi, r11
    rsi = v7371;

    // 0x14053d62d: mov rax, qword ptr [rbp - 0x48]
    rax = v7109;

    // 0x14053d634: mov r9, r8
    r9 = v7221;

    // 0x14053d642: add rdi, rdx
    rdi = v7350;

    // 0x14053d649: sub rax, rsi
    rax = v7384;

    // 0x14053d64c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3135;

    // 0x14053d654: add rax, rsi
    rax = v7375;

    // 0x14053d657: sub r15, rax
    r15 = v7051;

    // 0x14053d65a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6046;

    // 0x14053d65e: mov rcx, rsi
    rcx = v7457;

    // 0x14053d665: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6185;

    // 0x14053d669: sub rdx, rax
    rdx = v7465;

    // 0x14053d66c: add rax, rcx
    rax = v7461;

    // 0x14053d66f: sub rdx, rcx
    rdx = v7467;

    // 0x14053d672: sub r15, rcx
    r15 = v7449;

    // 0x14053d675: mov r8, qword ptr [rbp - 0x70]
    r8 = v6280;

    // 0x14053d67d: add rax, rdx
    rax = v7501;

    // 0x14053d680: sub r15, rdx
    r15 = v7491;

    // 0x14053d683: or r9, qword ptr [rbp - 0x28]
    r9 = v7000;

    // 0x14053d68e: mov r10, r9
    r10 = v7521;

    // 0x14053d691: or r10, qword ptr [rbp - 0x30]
    r10 = v6680;

    // 0x14053d695: mov rcx, r10
    rcx = v7541;

    // 0x14053d698: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6472;

    // 0x14053d69c: or rcx, rdx
    rcx = v7550;

    // 0x14053d6a3: add r15, rax
    r15 = v7505;

    // 0x14053d6a6: mov rax, qword ptr [rbp - 0x20]
    rax = v7143;

    // 0x14053d6aa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4945;

    // 0x14053d6ae: sub rax, rcx
    rax = t231;

    // 0x14053d6b1: imul rax, rdi
    rax = t232;

    // 0x14053d6b5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7053;

    // 0x14053d6b9: sub rdi, rcx
    rdi = t233;

    // 0x14053d6bc: sub rdi, rax
    rdi = t234;

    // 0x14053d6bf: add rax, rcx
    rax = t235;

    // 0x14053d6c2: or r10, r8
    r10 = v7499;

    // 0x14053d6c5: or r10, rdx
    r10 = v7550;

    // 0x14053d6c8: or r10, rsi
    r10 = v7457;

    // 0x14053d6d6: add rdi, rax
    rdi = v7605;

    // 0x14053d6dd: mov rcx, r11
    rcx = v7371;

    // 0x14053d6e2: mov r10, qword ptr [rbp - 0x58]
    r10 = v7079;

    // 0x14053d6e6: or eax, r10d
    rax = t236;

    // 0x14053d6e9: lea edi, [r11 + r10]
    rdi = t237;

    // 0x14053d6ed: mov ecx, edi
    rcx = t237;

    // 0x14053d6f1: mov edx, r10d
    rdx = t238;

    // 0x14053d6f9: and edx, eax
    rdx = t239;

    // 0x14053d6fb: and ecx, eax
    rcx = t240;

    // 0x14053d705: mov r9, r11
    r9 = v7371;

    // 0x14053d708: mov r12, r11
    r12 = v7371;

    // 0x14053d70f: mov r8, r10
    r8 = v7672;

    // 0x14053d712: shr r8, 0x1d
    r8 = t241;

    // 0x14053d716: mov r14d, r8d
    r14 = t242;

    // 0x14053d719: and r14d, r13d
    r14 = t243;

    // 0x14053d71c: lea r11d, [r9 + r8]
    r11 = t244;

    // 0x14053d720: or r8d, r9d
    r8 = t245;

    // 0x14053d72e: seta sil
    rsi = t246;

    // 0x14053d732: add r11d, eax
    r11 = t244;

    // 0x14053d735: mov edx, r11d
    rdx = t244;

    // 0x14053d73b: sub r11d, esi
    r11 = t247;

    // 0x14053d73e: mov ebx, r11d
    rbx = t247;

    // 0x14053d741: shl r11, 0x1d
    r11 = t248;

    // 0x14053d745: or rdi, r11
    rdi = v7830;

    // 0x14053d748: and edx, r13d
    rdx = t249;

    // 0x14053d74b: and ebx, r13d
    rbx = t250;

    // 0x14053d74e: mov r11, r12
    r11 = v7727;

    // 0x14053d755: mov rcx, r10
    rcx = v7672;

    // 0x14053d758: shr rcx, 0x3a
    rcx = t251;

    // 0x14053d75f: or r10b, cl
    r10 = t252;

    // 0x14053d765: seta r14b
    r14 = t253;

    // 0x14053d77f: seta dl
    rdx = t254;

    // 0x14053d782: add r8d, esi
    r8 = t255;

    // 0x14053d785: neg r8d
    r8 = t256;

    // 0x14053d78f: sete bl
    rbx = t257;

    // 0x14053d792: add r11b, cl
    r11 = t252;

    // 0x14053d795: add r11b, al
    r11 = t252;

    // 0x14053d798: and sil, bl
    rsi = t258;

    // 0x14053d79b: or sil, dl
    rsi = t259;

    // 0x14053d79e: add sil, r10b
    rsi = t260;

    // 0x14053d7a1: sub r11b, sil
    r11 = t261;

    // 0x14053d7a4: movzx ecx, r11b
    rcx = t262;

    // 0x14053d7a8: shl rcx, 0x3a
    rcx = t263;

    // 0x14053d7b6: and rdi, r13
    rdi = t264;

    // 0x14053d7b9: or rdi, rcx
    rdi = t265;

    // 0x14053d7bc: mov rax, qword ptr [rbp - 0x48]
    rax = v7109;

    // 0x14053d7c0: mov r8, rax
    r8 = v8038;

    // 0x14053d7e7: or rsi, rcx
    rsi = v8078;

    // 0x14053d813: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4697;

    // 0x14053d81a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4880;

    // 0x14053d821: mov rax, qword ptr [rbp - 0x128]
    rax = v5700;

    // 0x14053d854: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x14053d858: mov rax, qword ptr [rbp - 0x10]
    rax = v7408;

    // 0x14053d868: mov rax, qword ptr [rbp - 0x18]
    rax = v7649;

    // 0x14053d87a: mov r9, r13
    r9 = v8022;

    // 0x14053d880: or rsi, rcx
    rsi = v8296;

    // 0x14053d883: sub rsi, rdi
    rsi = t266;

    // 0x14053d886: mov r15, qword ptr [rbp - 0x80]
    r15 = v3135;

    // 0x14053d88a: imul rsi, r15
    rsi = t267;

    // 0x14053d88e: mov rax, qword ptr [rbp - 0xf8]
    rax = v7066;

    // 0x14053d895: sub rax, rdi
    rax = t268;

    // 0x14053d898: sub rax, rsi
    rax = t269;

    // 0x14053d89b: mov r13, qword ptr [rbp - 0x90]
    r13 = v7627;

    // 0x14053d8a6: add rax, rsi
    rax = v8329;

    // 0x14053d8a9: add rax, rdi
    rax = t270;

    // 0x14053d8be: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2807;

    // 0x14053d8c8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4108;

    // 0x14053d8cf: sub rcx, rdi
    rcx = v8388;

    // 0x14053d8df: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3401;

    // 0x14053d8ea: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3375;

    // 0x14053d902: or rcx, rax
    rcx = v8433;

    // 0x14053d91d: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t271;

    // 0x14053d925: imul rdx, r15
    rdx = t272;

    // 0x14053d929: mov rcx, rdi
    rcx = v8395;

    // 0x14053d92c: add rcx, rdx
    rcx = v8468;

    // 0x14053d92f: sub rax, rcx
    rax = t273;

    // 0x14053d932: mov r11, qword ptr [rbp - 0x60]
    r11 = v6046;

    // 0x14053d93a: sub rsi, rcx
    rsi = t274;

    // 0x14053d93d: add rcx, rax
    rcx = v8474;

    // 0x14053d940: add rdx, rax
    rdx = v8468;

    // 0x14053d943: sub rsi, rax
    rsi = v8496;

    // 0x14053d946: mov rax, qword ptr [rbp - 0x130]
    rax = v5576;

    // 0x14053d94d: sub rax, rcx
    rax = t275;

    // 0x14053d950: mov r14, qword ptr [rbp - 0x70]
    r14 = v6280;

    // 0x14053d958: add rcx, rax
    rcx = v8504;

    // 0x14053d95b: add rdx, rax
    rdx = v8512;

    // 0x14053d95e: sub rsi, rax
    rsi = v8520;

    // 0x14053d961: neg rdx
    rdx = t276;

    // 0x14053d964: mov rax, rdx
    rax = v8568;

    // 0x14053d967: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6472;

    // 0x14053d96f: sub rsi, rax
    rsi = v8560;

    // 0x14053d97c: add rdi, rsi
    rdi = t277;

    // 0x14053d97f: add rcx, rax
    rcx = v8544;

    // 0x14053d982: sub rdx, rax
    rdx = v8568;

    // 0x14053d985: mov r9, qword ptr [rbp - 0x30]
    r9 = v6680;

    // 0x14053d98d: add rcx, rdi
    rcx = v8602;

    // 0x14053d990: sub rdx, rdi
    rdx = v8610;

    // 0x14053d993: mov r10, qword ptr [rbp - 0x98]
    r10 = v7521;

    // 0x14053d99e: add rdx, rcx
    rdx = v8624;

    // 0x14053d9d0: mov rdi, r8
    rdi = v8386;

    // 0x14053d9d3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7079;

    // 0x14053d9d7: xor rax, rdx
    rax = t278;

    // 0x14053d9da: sub rdx, rcx
    rdx = t279;

    // 0x14053d9e7: add rsi, rdx
    rsi = t280;

    // 0x14053d9f4: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3991;

    // 0x14053d9fb: or rdi, rdx
    rdi = v8735;

    // 0x14053d9fe: or rdi, r10
    rdi = v8737;

    // 0x14053da0e: imul rsi, rdi
    rsi = v8714;

    // 0x14053da12: add rdx, rsi
    rdx = t281;

    // 0x14053da1d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5634;

    // 0x14053da24: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4945;

    // 0x14053da28: sub rdx, rsi
    rdx = t282;

    // 0x14053da35: add rcx, rdx
    rcx = t283;

    // 0x14053da45: imul rcx, rdi
    rcx = v8798;

    // 0x14053da49: add rdx, rcx
    rdx = t284;

    // 0x14053da5e: imul rcx, rax
    rcx = t285;

    // 0x14053da6c: imul rdx, rax
    rdx = t286;

    // 0x14053da70: add rdx, qword ptr [rbp - 0x38]
    rdx = t287;

    // 0x14053da74: imul rdx, rdi
    rdx = v8851;

    // 0x14053da78: add rdx, rcx
    rdx = t288;

    // 0x14053da83: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7126;

    // 0x14053da87: mov rax, qword ptr [rbp - 0x20]
    rax = v7143;

    // 0x14053da8b: sub rdx, rax
    rdx = v8882;

    // 0x14053da92: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7092;

    // 0x14053da99: sub rcx, rax
    rcx = v8898;

    // 0x14053da9c: add rax, rdx
    rax = v8894;

    // 0x14053da9f: sub rcx, rdx
    rcx = v8900;

    // 0x14053daa6: add rcx, rax
    rcx = v8908;

    // 0x14053dabb: add rax, qword ptr [rbp - 0x120]
    rax = t289;

    // 0x14053dac6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7038;

    // 0x14053dacd: add rax, rsi
    rax = v8961;

    // 0x14053dadd: mov rdi, r9
    rdi = v8618;

    // 0x14053dae4: add rcx, rax
    rcx = v8963;

    // 0x14053db01: mov r10, qword ptr [rbp - 0x28]
    r10 = v7000;

    // 0x14053db09: add rdx, rax
    rdx = v9007;

    // 0x14053db36: add rcx, rax
    rcx = v9062;

    // 0x14053db68: imul r9, r15
    r9 = t290;

    // 0x14053db76: imul r8, r15
    r8 = t291;

    // 0x14053db84: add rax, r8
    rax = t292;

    // 0x14053db8b: sub r8, rax
    r8 = v9122;

    // 0x14053db98: add rcx, r8
    rcx = t293;

    // 0x14053db9f: sub r8, rcx
    r8 = v9140;

    // 0x14053dbac: add rdx, r8
    rdx = t294;

    // 0x14053dbb3: sub r8, rdx
    r8 = v9162;

    // 0x14053dbc0: add rsi, r8
    rsi = t295;

    // 0x14053dbc7: sub r8, rsi
    r8 = v9184;

    // 0x14053dbd4: add rdi, r8
    rdi = t296;

    // 0x14053dbdb: sub r8, rdi
    r8 = v9206;

    // 0x14053dbde: mov r10, r8
    r10 = v9228;

    // 0x14053dbeb: add r8, r10
    r8 = t297;

    // 0x14053dbf6: add r9, qword ptr [rbp - 0x88]
    r9 = t298;

    // 0x14053dbfd: add r9, rax
    r9 = v9252;

    // 0x14053dc00: add r9, rcx
    r9 = v9260;

    // 0x14053dc03: add r9, rdx
    r9 = v9268;

    // 0x14053dc06: add r9, rsi
    r9 = v9276;

    // 0x14053dc09: add r9, rdi
    r9 = v9284;

    // 0x14053dc0c: add r9, r8
    r9 = v9292;

    // 0x14053dc19: add rax, r9
    rax = t299;

    // 0x14053dc1c: add rax, qword ptr [rbp - 0x10]
    rax = t300;

    // 0x14053dc27: pop rbp
    rbp = v2057;

    // 0x1403c8ae5: mov rsp, r12
    rsp = v8239;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7563;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8273;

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
    r9 = v8365;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8646;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8765;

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
    rbx = v8820;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8863;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8928;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9358;

    // 0x14014ff7b: mov rax, rcx
    rax = v9352;

    // 0x14014ff88: mov r10, rsi
    r10 = v9486;

    // 0x14014ff8b: imul r10, r8
    r10 = t301;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9494;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t302;

    // 0x14014ff96: mov rcx, r10
    rcx = v9494;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t303;

    // 0x14014ff9d: shr rbx, cl
    rbx = t304;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9408;

    // 0x14014ffa3: xor rbx, r10
    rbx = t305;

    // 0x14014ffa6: imul rbx, r8
    rbx = t306;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t307;

    // 0x14014ffb1: or rax, r9
    rax = v9382;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t308;

    // 0x14014ffc9: neg rcx
    rcx = t309;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t310;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t311;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t312;

    // 0x14014fff8: imul rdx, rbx
    rdx = t313;

    // 0x140150003: sub r9, rdx
    r9 = t314;

    // 0x140150006: mov rdx, rax
    rdx = v9550;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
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
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x14044ce00: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427d10b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427d10c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14053c7cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14053c7e5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x14053c7f7: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14053c80b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2824;

    // 0x14053c83e: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2886;

    // 0x14053c8ed: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v3090;

    // 0x14053c908: mov edx, r10d
    *(bytes<0>*)<sym> = t406;

    // 0x14053c90b: shr edx, 0x1f
    *(bytes<0>*)<sym> = t407;

    // 0x14053c90e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t408;
    *(uint8_t*)0x7fff001fedb6 = t409;
    *(uint8_t*)0x7fff001fedb5 = t410;
    *(uint8_t*)0x7fff001fedb4 = t411;
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x14053c96c: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffcffff;

    // 0x14053c984: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0xfffffc01;

    // 0x14053c991: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffcffff;

    // 0x14053c9b3: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3375;

    // 0x14053c9ba: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x2;

    // 0x14053c9bf: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x3;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3401;

    // 0x14053c9cb: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053c9d0: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3437;

    // 0x14053c9fd: movzx eax, al
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x14053ca18: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf52db25eab9b0f5c;

    // 0x14053ca4c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v3612;

    // 0x14053ca91: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3516;

    // 0x14053cac0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3610;

    // 0x14053cac7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t424;
    *(uint8_t*)0x7fff001fedce = t425;
    *(uint8_t*)0x7fff001fedcd = t426;
    *(uint8_t*)0x7fff001fedcc = t427;
    *(uint8_t*)0x7fff001fedcb = t428;
    *(uint8_t*)0x7fff001fedca = t429;
    *(uint8_t*)0x7fff001fedc9 = t430;
    *(uint64_t*)0x7fff001fedc8 = v3775;

    // 0x14053cb03: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t431;
    *(uint8_t*)0x7fff001fed6e = t432;
    *(uint8_t*)0x7fff001fed6d = t433;
    *(uint8_t*)0x7fff001fed6c = t434;
    *(uint8_t*)0x7fff001fed6b = t435;
    *(uint8_t*)0x7fff001fed6a = t436;
    *(uint8_t*)0x7fff001fed69 = t437;
    *(uint64_t*)0x7fff001fed68 = v3805;

    // 0x14053cb58: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v3955;

    // 0x14053cb6b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x380ecd012137147d;

    // 0x14053cb71: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3991;

    // 0x14053cb85: cmp r13, rax
    *(bytes<0>*)<sym> = 0x380ecd012137147e;

    // 0x14053cb8c: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4021;

    // 0x14053cc7b: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4204;

    // 0x14053cc90: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4302;

    // 0x14053ccd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cd10: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4412;

    // 0x14053cd55: movzx eax, al
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x14053cdc0: mov r8d, edi
    *(bytes<0>*)<sym> = t447;

    // 0x14053cdd1: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4108;

    // 0x14053cde5: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t448;
    *(uint8_t*)0x7fff001fecf6 = t449;
    *(uint8_t*)0x7fff001fecf5 = t450;
    *(uint8_t*)0x7fff001fecf4 = t451;
    *(uint8_t*)0x7fff001fecf3 = t452;
    *(uint8_t*)0x7fff001fecf2 = t453;
    *(uint8_t*)0x7fff001fecf1 = t454;
    *(uint64_t*)0x7fff001fecf0 = v4697;

    // 0x14053ce20: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t455;

    // 0x14053ce43: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4833;

    // 0x14053ce4a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xa;
    *(uint8_t*)0x7fff001fed86 = 0xd;
    *(uint8_t*)0x7fff001fed85 = 0x70;
    *(uint8_t*)0x7fff001fed84 = 0xb1;
    *(uint8_t*)0x7fff001fed83 = 0x20;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0x1d;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x14053ce5a: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xad;

    // 0x14053ce61: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4880;

    // 0x14053ce75: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4897;

    // 0x14053ce82: and edi, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x14053ce85: and eax, r11d
    *(bytes<0>*)<sym> = t457;

    // 0x14053ce88: and r9d, r11d
    *(bytes<0>*)<sym> = t457;

    // 0x14053ce9c: lea r8d, [rcx + rsi]
    *(bytes<0>*)<sym> = t458;

    // 0x14053cea0: and esi, r11d
    *(bytes<0>*)<sym> = t459;

    // 0x14053cea5: cmp edi, eax
    *(bytes<0>*)<sym> = t460;

    // 0x14053ceac: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053ceb3: add r8d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x14053ceb6: mov r12d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x14053ced2: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v4945;

    // 0x14053cee6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5087;

    // 0x14053ceea: and ebx, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x14053ceed: and r10d, r11d
    *(bytes<0>*)<sym> = t470;

    // 0x14053cefb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5130;

    // 0x14053ceff: add eax, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x14053cf02: and r8d, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x14053cf08: cmp esi, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x14053cf0e: mov dword ptr [rbp - 0x48], r12d
    *(uint32_t*)0x7fff001fede8 = v5017;

    // 0x14053cf17: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t474;

    // 0x14053cf21: mov esi, edi
    *(bytes<0>*)<sym> = t475;

    // 0x14053cf23: and esi, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x14053cf26: or esi, r13d
    *(bytes<0>*)<sym> = t477;

    // 0x14053cf2c: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cf36: mov dword ptr [rbp - 0xa0], r14d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14053cf45: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cf65: add eax, esi
    *(bytes<0>*)<sym> = t478;

    // 0x14053cf6a: and r10d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x14053cf73: and r11d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x14053cf8f: xor r15d, eax
    *(bytes<0>*)<sym> = t481;

    // 0x14053cfa2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x14053cfb2: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t483;

    // 0x14053cfc2: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cfd8: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053cfe9: movzx eax, dl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x14053cff8: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t486;
    *(uint8_t*)0x7fff001fed06 = t487;
    *(uint8_t*)0x7fff001fed05 = t488;
    *(uint8_t*)0x7fff001fed04 = t489;
    *(uint8_t*)0x7fff001fed03 = t490;
    *(uint8_t*)0x7fff001fed02 = t491;
    *(uint8_t*)0x7fff001fed01 = t492;
    *(uint64_t*)0x7fff001fed00 = v5576;

    // 0x14053d039: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x80;
    *(uint8_t*)0x7fff001fed96 = 0xdb;
    *(uint8_t*)0x7fff001fed95 = 0xcc;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0xe6;
    *(uint8_t*)0x7fff001fed92 = 0x92;
    *(uint8_t*)0x7fff001fed91 = 0xe0;
    *(uint64_t*)0x7fff001fed90 = v5634;

    // 0x14053d06b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5700;

    // 0x14053d173: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t493;
    *(uint8_t*)0x7fff001fed36 = t494;
    *(uint8_t*)0x7fff001fed35 = t495;
    *(uint8_t*)0x7fff001fed34 = t496;
    *(uint8_t*)0x7fff001fed33 = t497;
    *(uint8_t*)0x7fff001fed32 = t498;
    *(uint8_t*)0x7fff001fed31 = t499;
    *(uint64_t*)0x7fff001fed30 = v5994;

    // 0x14053d1a3: and eax, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x14053d1ab: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6046;

    // 0x14053d268: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6259;

    // 0x14053d27b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6280;

    // 0x14053d2ac: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v6185;

    // 0x14053d2e1: cmp r8, rcx
    *(bytes<0>*)<sym> = t508;

    // 0x14053d316: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6472;

    // 0x14053d324: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t509;
    *(uint8_t*)0x7fff001fed16 = t510;
    *(uint8_t*)0x7fff001fed15 = t511;
    *(uint8_t*)0x7fff001fed14 = t512;
    *(uint8_t*)0x7fff001fed13 = t513;
    *(uint8_t*)0x7fff001fed12 = t514;
    *(uint8_t*)0x7fff001fed11 = t515;
    *(uint64_t*)0x7fff001fed10 = v6501;

    // 0x14053d34a: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6545;

    // 0x14053d354: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6521;

    // 0x14053d35e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t516;
    *(uint8_t*)0x7fff001fed56 = t517;
    *(uint8_t*)0x7fff001fed55 = t518;
    *(uint8_t*)0x7fff001fed54 = t519;
    *(uint8_t*)0x7fff001fed53 = t520;
    *(uint8_t*)0x7fff001fed52 = t521;
    *(uint8_t*)0x7fff001fed51 = t522;
    *(uint64_t*)0x7fff001fed50 = v6316;

    // 0x14053d3a9: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xdc;
    *(uint8_t*)0x7fff001fed1e = 0x44;
    *(uint8_t*)0x7fff001fed1d = 0x32;
    *(uint8_t*)0x7fff001fed1c = 0x7f;
    *(uint8_t*)0x7fff001fed1b = 0x13;
    *(uint8_t*)0x7fff001fed1a = 0x23;
    *(uint8_t*)0x7fff001fed19 = 0x4a;
    *(uint64_t*)0x7fff001fed18 = v6653;

    // 0x14053d3ba: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6680;

    // 0x14053d4d1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7000;

    // 0x14053d4e5: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xab;
    *(uint8_t*)0x7fff001fed2e = 0x7a;
    *(uint8_t*)0x7fff001fed2d = 0xea;
    *(uint8_t*)0x7fff001fed2c = 0x83;
    *(uint8_t*)0x7fff001fed2b = 0xe4;
    *(uint8_t*)0x7fff001fed2a = 0x81;
    *(uint8_t*)0x7fff001fed29 = 0xbe;
    *(uint64_t*)0x7fff001fed28 = v7038;

    // 0x14053d4f4: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t523;
    *(uint8_t*)0x7fff001fee1e = t524;
    *(uint8_t*)0x7fff001fee1d = t525;
    *(uint8_t*)0x7fff001fee1c = t526;
    *(uint8_t*)0x7fff001fee1b = t527;
    *(uint8_t*)0x7fff001fee1a = t528;
    *(uint8_t*)0x7fff001fee19 = t529;
    *(uint64_t*)0x7fff001fee18 = v7053;

    // 0x14053d4ff: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t530;
    *(uint8_t*)0x7fff001fed3e = t531;
    *(uint8_t*)0x7fff001fed3d = t532;
    *(uint8_t*)0x7fff001fed3c = t533;
    *(uint8_t*)0x7fff001fed3b = t534;
    *(uint8_t*)0x7fff001fed3a = t535;
    *(uint8_t*)0x7fff001fed39 = t536;
    *(uint64_t*)0x7fff001fed38 = v7066;

    // 0x14053d50d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t537;
    *(uint8_t*)0x7fff001fedde = t538;
    *(uint8_t*)0x7fff001feddd = t539;
    *(uint8_t*)0x7fff001feddc = t540;
    *(uint8_t*)0x7fff001feddb = t541;
    *(uint8_t*)0x7fff001fedda = t542;
    *(uint8_t*)0x7fff001fedd9 = t543;
    *(uint64_t*)0x7fff001fedd8 = v7079;

    // 0x14053d518: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t544;
    *(uint8_t*)0x7fff001fed26 = t545;
    *(uint8_t*)0x7fff001fed25 = t546;
    *(uint8_t*)0x7fff001fed24 = t547;
    *(uint8_t*)0x7fff001fed23 = t548;
    *(uint8_t*)0x7fff001fed22 = t549;
    *(uint8_t*)0x7fff001fed21 = t550;
    *(uint64_t*)0x7fff001fed20 = v7092;

    // 0x14053d531: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7109;

    // 0x14053d547: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7126;

    // 0x14053d560: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7143;

    // 0x14053d579: mov qword ptr [rdi + r14], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7158;

    // 0x14053d637: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7221;

    // 0x14053d645: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = v7408;

    // 0x14053d687: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7521;

    // 0x14053d6cb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7627;

    // 0x14053d6d9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v7649;

    // 0x14053d6e6: or eax, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x14053d6e9: lea edi, [r11 + r10]
    *(bytes<0>*)<sym> = t565;

    // 0x14053d6f1: mov edx, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x14053d6f9: and edx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x14053d6fb: and ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x14053d716: mov r14d, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x14053d719: and r14d, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x14053d71c: lea r11d, [r9 + r8]
    *(bytes<0>*)<sym> = t568;

    // 0x14053d720: or r8d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x14053d725: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053d72c: cmp edi, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x14053d73b: sub r11d, esi
    *(bytes<0>*)<sym> = t571;

    // 0x14053d748: and edx, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x14053d74b: and ebx, r13d
    *(bytes<0>*)<sym> = t573;

    // 0x14053d762: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053d76c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14053d77d: cmp ebx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x14053d782: add r8d, esi
    *(bytes<0>*)<sym> = t575;

    // 0x14053d785: neg r8d
    *(bytes<0>*)<sym> = t576;

    // 0x14053d788: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t577;

    // 0x14053d7a4: movzx ecx, r11b
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x14053d80d: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x14053d828: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8160;

    // 0x14053d83c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x14053d849: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x14053d852: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x14053d85c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t580;
    *(uint8_t*)0x7fff001fee46 = t581;
    *(uint8_t*)0x7fff001fee45 = t582;
    *(uint8_t*)0x7fff001fee44 = t583;
    *(uint8_t*)0x7fff001fee43 = t584;
    *(uint8_t*)0x7fff001fee42 = t585;
    *(uint8_t*)0x7fff001fee41 = t586;
    *(uint64_t*)0x7fff001fee40 = v8241;

    // 0x14053d860: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7563;

    // 0x14053d86c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v8273;

    // 0x14053d8ac: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v8365;

    // 0x14053d9a1: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v8646;

    // 0x14053da15: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t608;
    *(uint8_t*)0x7fff001fef46 = t609;
    *(uint8_t*)0x7fff001fef45 = t610;
    *(uint8_t*)0x7fff001fef44 = t611;
    *(uint8_t*)0x7fff001fef43 = t612;
    *(uint8_t*)0x7fff001fef42 = t613;
    *(uint8_t*)0x7fff001fef41 = t614;
    *(uint64_t*)0x7fff001fef40 = v8765;

    // 0x14053da4c: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t615;
    *(uint8_t*)0x7fff001fef96 = t616;
    *(uint8_t*)0x7fff001fef95 = t617;
    *(uint8_t*)0x7fff001fef94 = t618;
    *(uint8_t*)0x7fff001fef93 = t619;
    *(uint8_t*)0x7fff001fef92 = t620;
    *(uint8_t*)0x7fff001fef91 = t621;
    *(uint64_t*)0x7fff001fef90 = v8820;

    // 0x14053da7b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t622;
    *(uint8_t*)0x7fff001fef9e = t623;
    *(uint8_t*)0x7fff001fef9d = t624;
    *(uint8_t*)0x7fff001fef9c = t625;
    *(uint8_t*)0x7fff001fef9b = t626;
    *(uint8_t*)0x7fff001fef9a = t627;
    *(uint8_t*)0x7fff001fef99 = t628;
    *(uint64_t*)0x7fff001fef98 = v8863;

    // 0x14053daa9: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8928;

    // 0x14053db0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9021;

    // 0x14053db39: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9064;

    // 0x14053db4e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9085;

    // 0x1403c8ae8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8a;
    *(uint64_t*)0x7fff001fee38 = 0x1403c8aed;

    // 0x1403c8af5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c8af9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t629;
    *(uint8_t*)0x7fff001feff6 = t630;
    *(uint8_t*)0x7fff001feff5 = t631;
    *(uint8_t*)0x7fff001feff4 = t632;
    *(uint8_t*)0x7fff001feff3 = t633;
    *(uint8_t*)0x7fff001feff2 = t634;
    *(uint8_t*)0x7fff001feff1 = t635;
    *(uint64_t*)0x7fff001feff0 = v9364;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t636;
    *(uint8_t*)0x7fff001fefee = t637;
    *(uint8_t*)0x7fff001fefed = t638;
    *(uint8_t*)0x7fff001fefec = t639;
    *(uint8_t*)0x7fff001fefeb = t640;
    *(uint8_t*)0x7fff001fefea = t641;
    *(uint8_t*)0x7fff001fefe9 = t642;
    *(uint64_t*)0x7fff001fefe8 = v9372;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t643;
    *(uint8_t*)0x7fff001fefe6 = t644;
    *(uint8_t*)0x7fff001fefe5 = t645;
    *(uint8_t*)0x7fff001fefe4 = t646;
    *(uint8_t*)0x7fff001fefe3 = t647;
    *(uint8_t*)0x7fff001fefe2 = t648;
    *(uint8_t*)0x7fff001fefe1 = t649;
    *(uint64_t*)0x7fff001fefe0 = v9404;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v9402;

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
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;
```
