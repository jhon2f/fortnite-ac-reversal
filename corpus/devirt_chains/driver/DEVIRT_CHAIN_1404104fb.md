# Devirtualized pseudocode — chain driver_1404104fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404104fb` |
| seed | `0x36c7ca11655ea85c` |
| insns_emulated | `3996` |
| expected_insns | `1279` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7964cb7b977cf3ce` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1223 |
| raw mem_writes | 6734 |
| stmts after lifting | 2805 |
| constant-only writes before fold | 1643 |
| constant-only writes after fold  | 1643 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 880 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x7964cb7b977cdf5a
   rcx = 0xe7b25e7b830974ef
   rdx = 0x42c52cdbb5ee6afe
   r12 = 0xb1c0cd38f70f962
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x7964cb7b977cf3d0
```

## CSE common sub-expressions

```
    t1 = (v3555 - v3032)
    t2 = concat(extract<63:8>(v3032), 0x0)
    t3 = (v4117 - v4119)
    t4 = (v3559 + v4475)
    t5 = (v4475 + v4121)
    t6 = (v4384 + v3032)
    t7 = (v5384 ^ v5380)
    t8 = (v5386 * v5380)
    t9 = (v5397 >> 0x3c)
   t10 = (v5406 >> 0x20)
   t11 = (v5408 >> (zext<64>(extract<7:0>(v5399)) & 0x3f))
   t12 = (v5424 ^ v5422)
   t13 = (v5426 * v5422)
   t14 = (v5437 >> 0x3c)
   t15 = (v5446 >> 0x20)
   t16 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t17 = (v5415 ^ v5393)
   t18 = (v5462 * v5380)
   t19 = (v5455 ^ v5433)
   t20 = (v5473 * v5422)
   t21 = (v5488 ^ v5484)
   t22 = (v5490 * v5484)
   t23 = (v5501 >> 0x3c)
   t24 = (v5510 >> 0x20)
   t25 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t26 = (v5519 ^ v5497)
   t27 = (v5526 * v5484)
   t28 = (v5469 ^ v5480)
   t29 = (v5584 + v5566)
   t30 = (v5533 ^ v5480)
   t31 = concat(0x0, ((v5609 == 1) ? 0x1 : 0x0))
   t32 = (v5619 ^ v5617)
   t33 = (v5621 * v5617)
   t34 = (v5632 >> 0x3c)
   t35 = (v5641 >> 0x20)
   t36 = (v5643 >> (zext<64>(extract<7:0>(v5634)) & 0x3f))
   t37 = (v5650 ^ v5628)
   t38 = (v5657 * v5617)
   t39 = (v5664 ^ v5480)
   t40 = concat(0x0, ((v5690 == 1) ? 0x1 : 0x0))
   t41 = (v5707 ^ v5705)
   t42 = (v5709 * v5705)
   t43 = (v5720 >> 0x3c)
   t44 = (v5729 >> 0x20)
   t45 = (v5731 >> (zext<64>(extract<7:0>(v5722)) & 0x3f))
   t46 = (v5738 ^ v5716)
   t47 = (v5745 * v5705)
   t48 = (v5752 ^ v5480)
   t49 = zext<?>(v5763)
   t50 = concat(extract<63:8>(v5764), (((v5690 == 1) ? 0x1 : 0x0) & ((v5609 == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((v5788 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5904)
   t53 = zext<?>(v5907)
   t54 = (v5586 * v5908)
   t55 = (v5952 - v5926)
   t56 = (v6256 - v6248)
   t57 = (v6306 + v6258)
   t58 = (v6377 - v6369)
   t59 = (v6387 + v6379)
   t60 = (v5950 - v6536)
   t61 = (v6843 - v6369)
   t62 = (v6869 + v6861)
   t63 = (v6536 + v2792)
   t64 = zext<?>(v6940)
   t65 = zext<?>(v6943)
   t66 = zext<?>(v6951)
   t67 = zext<?>(v6962)
   t68 = zext<?>(v6967)
   t69 = zext<?>(v6975)
   t70 = zext<?>(v6984)
   t71 = zext<?>(v6987)
   t72 = zext<?>(v6996)
   t73 = (v7004 >> 0x1c)
   t74 = (v7013 >> 0x1b)
   t75 = zext<?>(v7022)
   t76 = concat(0x0, ((v7039 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v7064)
   t79 = zext<?>(v7075)
   t80 = zext<?>(v7080)
   t81 = zext<?>(v7088)
   t82 = zext<?>(v7097)
   t83 = zext<?>(v7106)
   t84 = (v7098 << 0x1c)
   t85 = (v6997 | v7114)
   t86 = (v7130 >> 0x38)
   t87 = (v7128 >> 0x37)
   t88 = concat(extract<63:8>(v7139), (extract<7:0>(v7139) & 0xd2))
   t89 = concat(extract<63:8>(v7065), ((v7158 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v7039 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v7065), ((v7171 == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v7065), (((v7171 == 1) ? 0x1 : 0x0) | (((v7039 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0))))
   t93 = concat(extract<63:8>(v7107), (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v7200)
   t95 = concat(0x0, ((v7207 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, ((((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0) & ((v7207 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, (((((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0) & ((v7207 == 1) ? 0x1 : 0x0)) | (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0) & ((v7207 == 1) ? 0x1 : 0x0)) | (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7139) & 0xd2)))
   t99 = concat(extract<63:8>(v7065), ((((v7171 == 1) ? 0x1 : 0x0) | (((v7039 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7132)))
  t100 = concat(extract<63:8>(v7065), (((((v7171 == 1) ? 0x1 : 0x0) | (((v7039 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7132)) - ((((((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0) & ((v7207 == 1) ? 0x1 : 0x0)) | (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7139) & 0xd2))))
  t101 = (v7248 & v7121)
  t102 = concat(extract<63:8>(v7065), ((((((v7171 == 1) ? 0x1 : 0x0) | (((v7039 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7132)) - ((((((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0) & ((v7207 == 1) ? 0x1 : 0x0)) | (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7139) & 0xd2))) + 0xe9))
  t103 = zext<?>(v7266)
  t104 = (v7267 << 0x38)
  t105 = (v7250 | v7269)
  t106 = (v7285 - v7276)
  t107 = (v7295 * v7297)
  t108 = (v7283 * v7303)
  t109 = (v7299 + v7276)
  t110 = (v7305 - v7309)
  t111 = (v7335 - v7325)
  t112 = (v7353 - v7309)
  t113 = (v7381 + v7373)
  t114 = (v7455 - v7309)
  t115 = (v7563 & v7559)
  t116 = (v7565 | v7572)
  t117 = (v7561 - v7585)
  t118 = (v7614 * v7592)
  t119 = (v7585 + v7616)
  t120 = (v7592 - v7616)
  t121 = (v7636 - v7620)
  t122 = (v7689 - v7276)
  t123 = (v7699 * v7691)
  t124 = (v7276 + v7712)
  t125 = (v7287 - v7712)
  t126 = (v7691 - v7712)
  t127 = (v7996 * v7988)
  t128 = (v7969 + v7998)
  t129 = (v7963 - v8002)
  t130 = (v8010 + v7986)
  t131 = (v7988 - v7998)
  t132 = (v8054 + v8046)
  t133 = zext<?>(v8133)
  t134 = concat(extract<63:8>(v8134), (((v5788 == 1) ? 0x1 : 0x0) & ((v5609 == 1) ? 0x1 : 0x0)))
  t135 = zext<?>(v8144)
  t136 = zext<?>(v8149)
  t137 = (0xfffffffffff9091f + (v8657 + v8659))
  t138 = (v8842 & v8840)
  t139 = (v8844 + v7572)
  t140 = (v8840 - v8851)
  t141 = (v8876 * v8868)
  t142 = (v8861 - v8851)
  t143 = (v8882 - v8878)
  t144 = (v8900 + v8892)
  t145 = (v8878 + v8890)
  t146 = (v8868 - v8878)
  t147 = (v8965 + v8967)
  t148 = (v8971 - v8969)
  t149 = (v8981 * v8983)
  t150 = (v8989 + v8985)
  t151 = (v9017 - v9009)
  t152 = (v9029 + v9019)
  t153 = (v9039 - v9027)
  t154 = (v9063 + v9055)
  t155 = (v9125 + v9117)
  t156 = (v9203 * v8657)
  t157 = (v8657 + v9209)
  t158 = (v9237 + v9229)
  t159 = (v9251 + v9259)
  t160 = (v9205 + v3017)
  t161 = (v9313 + v9305)
  t162 = (v9315 + v8661)
  t163 = zext<?>(v9529)
  t164 = zext<?>(v9532)
  t165 = (v9539 * v9537)
  t166 = (v9545 >> 0x20)
  t167 = (v9554 >> 0x3c)
  t168 = (v9547 >> (zext<64>(extract<7:0>(v9556)) & 0x3f))
  t169 = (v9563 ^ v9541)
  t170 = (v9572 * v9537)
  t171 = (v9579 ^ v9535)
  t172 = (v9590 * v9583)
  t173 = (v9596 ^ v9535)
  t174 = (v9598 ^ v9592)
  t175 = (v9612 * v9583)
  t176 = (v9618 ^ v9614)
  t177 = (v9570 * v9583)
  t178 = (v9631 - v9627)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2905)
  t264 = extract<55:48>(v2905)
  t265 = extract<47:40>(v2905)
  t266 = extract<39:32>(v2905)
  t267 = extract<31:24>(v2905)
  t268 = extract<23:16>(v2905)
  t269 = extract<15:8>(v2905)
  t270 = extract<63:56>(v2991)
  t271 = extract<55:48>(v2991)
  t272 = extract<47:40>(v2991)
  t273 = extract<39:32>(v2991)
  t274 = extract<31:24>(v2991)
  t275 = extract<23:16>(v2991)
  t276 = extract<15:8>(v2991)
  t277 = extract<63:56>(v3004)
  t278 = extract<55:48>(v3004)
  t279 = extract<47:40>(v3004)
  t280 = extract<39:32>(v3004)
  t281 = extract<31:24>(v3004)
  t282 = extract<23:16>(v3004)
  t283 = extract<15:8>(v3004)
  t284 = extract<63:56>(v3062)
  t285 = extract<55:48>(v3062)
  t286 = extract<47:40>(v3062)
  t287 = extract<39:32>(v3062)
  t288 = extract<31:24>(v3062)
  t289 = extract<23:16>(v3062)
  t290 = extract<15:8>(v3062)
  t291 = extract<63:56>(v3034)
  t292 = extract<55:48>(v3034)
  t293 = extract<47:40>(v3034)
  t294 = extract<39:32>(v3034)
  t295 = extract<31:24>(v3034)
  t296 = extract<23:16>(v3034)
  t297 = extract<15:8>(v3034)
  t298 = extract<63:56>(v3032)
  t299 = extract<55:48>(v3032)
  t300 = extract<47:40>(v3032)
  t301 = extract<39:32>(v3032)
  t302 = extract<31:24>(v3032)
  t303 = extract<23:16>(v3032)
  t304 = extract<15:8>(v3032)
  t305 = extract<63:56>(v4139)
  t306 = extract<55:48>(v4139)
  t307 = extract<47:40>(v4139)
  t308 = extract<39:32>(v4139)
  t309 = extract<31:24>(v4139)
  t310 = extract<23:16>(v4139)
  t311 = extract<15:8>(v4139)
  t312 = extract<63:56>(v4539)
  t313 = extract<55:48>(v4539)
  t314 = extract<47:40>(v4539)
  t315 = extract<39:32>(v4539)
  t316 = extract<31:24>(v4539)
  t317 = extract<23:16>(v4539)
  t318 = extract<15:8>(v4539)
  t319 = extract<63:56>(v5566)
  t320 = extract<55:48>(v5566)
  t321 = extract<47:40>(v5566)
  t322 = extract<39:32>(v5566)
  t323 = extract<31:24>(v5566)
  t324 = extract<23:16>(v5566)
  t325 = extract<15:8>(v5566)
  t326 = (v5594 - v5601)
  t327 = ((v5609 == 1) ? 0x1 : 0x0)
  t328 = (v5668 - v5675)
  t329 = extract<31:0>(v5692)
  t330 = (v5756 - v5773)
  t331 = ((v5788 == 1) ? 0x1 : 0x0)
  t332 = extract<31:0>(v5790)
  t333 = (((v5690 == 1) ? 0x1 : 0x0) & ((v5609 == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v5903)
  t335 = (v5904 & extract<31:0>(v5790))
  t336 = extract<63:56>(v5908)
  t337 = extract<55:48>(v5908)
  t338 = extract<47:40>(v5908)
  t339 = extract<39:32>(v5908)
  t340 = extract<31:24>(v5907)
  t341 = extract<23:16>(v5907)
  t342 = extract<15:8>(v5907)
  t343 = extract<63:56>(v6919)
  t344 = extract<55:48>(v6919)
  t345 = extract<47:40>(v6919)
  t346 = extract<39:32>(v6919)
  t347 = extract<31:24>(v6919)
  t348 = extract<23:16>(v6919)
  t349 = extract<15:8>(v6919)
  t350 = extract<31:0>(v6938)
  t351 = (v6940 & 0x75f977c)
  t352 = (v6943 + v6943)
  t353 = extract<31:0>((v6938 + v6960))
  t354 = (v6962 & 0xfffffff)
  t355 = -(v6951)
  t356 = extract<31:0>((v6938 + v6976))
  t357 = (v6984 + 0xf5f977c)
  t358 = (v6987 & 0xfffffff)
  t359 = (extract<31:0>(v7015) & 0x11faf5d)
  t360 = (v6967 - 0xf5f977c)
  t361 = (v6996 - v6967)
  t362 = (extract<31:0>(v7006) + extract<31:0>(v7045))
  t363 = extract<31:0>((v7065 + v7073))
  t364 = (v7075 & 0xfffffff)
  t365 = (v7075 - v7022)
  t366 = (v7088 - extract<31:0>(v7062))
  t367 = (0xfffffff & v7097)
  t368 = (v7064 & 0xfffffff)
  t369 = (v7080 - 0x8fd7ae)
  t370 = (v7106 - v7080)
  t371 = (v7022 + extract<31:0>(v7062))
  t372 = ((((((v7171 == 1) ? 0x1 : 0x0) | (((v7039 == 1) ? 0x1 : 0x0) & ((v7158 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7132)) - ((((((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0) & ((v7207 == 1) ? 0x1 : 0x0)) | (((~(v7188) & ~(v7192)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7139) & 0xd2))) + 0xe9)
  t373 = zext<?>(v7265)
  t374 = extract<63:56>(v7670)
  t375 = extract<55:48>(v7670)
  t376 = extract<47:40>(v7670)
  t377 = extract<39:32>(v7670)
  t378 = extract<31:24>(v7670)
  t379 = extract<23:16>(v7670)
  t380 = extract<15:8>(v7670)
  t381 = extract<63:56>(v7607)
  t382 = extract<55:48>(v7607)
  t383 = extract<47:40>(v7607)
  t384 = extract<39:32>(v7607)
  t385 = extract<63:56>(v7764)
  t386 = extract<55:48>(v7764)
  t387 = extract<47:40>(v7764)
  t388 = extract<39:32>(v7764)
  t389 = extract<31:24>(v7764)
  t390 = extract<23:16>(v7764)
  t391 = extract<15:8>(v7764)
  t392 = extract<63:56>(v8068)
  t393 = extract<55:48>(v8068)
  t394 = extract<47:40>(v8068)
  t395 = extract<39:32>(v8068)
  t396 = extract<31:24>(v8068)
  t397 = extract<23:16>(v8068)
  t398 = extract<15:8>(v8068)
  t399 = (((v5788 == 1) ? 0x1 : 0x0) & ((v5609 == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v8143)
  t401 = (extract<31:0>(v8147) & v8144)
  t402 = extract<63:56>(v8661)
  t403 = extract<55:48>(v8661)
  t404 = extract<47:40>(v8661)
  t405 = extract<39:32>(v8661)
  t406 = extract<31:24>(v8661)
  t407 = extract<23:16>(v8661)
  t408 = extract<15:8>(v8661)
  t409 = extract<63:56>(v7534)
  t410 = extract<55:48>(v7534)
  t411 = extract<47:40>(v7534)
  t412 = extract<39:32>(v7534)
  t413 = extract<31:24>(v7534)
  t414 = extract<23:16>(v7534)
  t415 = extract<15:8>(v7534)
  t416 = extract<63:56>(v8716)
  t417 = extract<55:48>(v8716)
  t418 = extract<47:40>(v8716)
  t419 = extract<39:32>(v8716)
  t420 = extract<31:24>(v8716)
  t421 = extract<23:16>(v8716)
  t422 = extract<15:8>(v8716)
  t423 = extract<63:56>(v8745)
  t424 = extract<55:48>(v8745)
  t425 = extract<47:40>(v8745)
  t426 = extract<39:32>(v8745)
  t427 = extract<31:24>(v8745)
  t428 = extract<23:16>(v8745)
  t429 = extract<15:8>(v8745)
  t430 = extract<63:56>(v8803)
  t431 = extract<55:48>(v8803)
  t432 = extract<47:40>(v8803)
  t433 = extract<39:32>(v8803)
  t434 = extract<31:24>(v8803)
  t435 = extract<23:16>(v8803)
  t436 = extract<15:8>(v8803)
  t437 = extract<63:56>(v8946)
  t438 = extract<55:48>(v8946)
  t439 = extract<47:40>(v8946)
  t440 = extract<39:32>(v8946)
  t441 = extract<31:24>(v8946)
  t442 = extract<23:16>(v8946)
  t443 = extract<15:8>(v8946)
  t444 = extract<63:56>(v9141)
  t445 = extract<55:48>(v9141)
  t446 = extract<47:40>(v9141)
  t447 = extract<39:32>(v9141)
  t448 = extract<31:24>(v9141)
  t449 = extract<23:16>(v9141)
  t450 = extract<15:8>(v9141)
  t451 = extract<63:56>(v9395)
  t452 = extract<55:48>(v9395)
  t453 = extract<47:40>(v9395)
  t454 = extract<39:32>(v9395)
  t455 = extract<31:24>(v9395)
  t456 = extract<23:16>(v9395)
  t457 = extract<15:8>(v9395)
  t458 = extract<63:56>(v9371)
  t459 = extract<55:48>(v9371)
  t460 = extract<47:40>(v9371)
  t461 = extract<39:32>(v9371)
  t462 = extract<31:24>(v9371)
  t463 = extract<23:16>(v9371)
  t464 = extract<15:8>(v9371)
  t465 = extract<63:56>(v9379)
  t466 = extract<55:48>(v9379)
  t467 = extract<47:40>(v9379)
  t468 = extract<39:32>(v9379)
  t469 = extract<31:24>(v9379)
  t470 = extract<23:16>(v9379)
  t471 = extract<15:8>(v9379)
  t472 = extract<63:56>(v9411)
  t473 = extract<55:48>(v9411)
  t474 = extract<47:40>(v9411)
  t475 = extract<39:32>(v9411)
  t476 = extract<31:24>(v9411)
  t477 = extract<23:16>(v9411)
  t478 = extract<15:8>(v9411)
  t479 = extract<63:56>(v9401)
  t480 = extract<55:48>(v9401)
  t481 = extract<47:40>(v9401)
  t482 = extract<39:32>(v9401)
  t483 = extract<31:24>(v9401)
  t484 = extract<23:16>(v9401)
  t485 = extract<15:8>(v9401)
  t486 = extract<63:56>(v9409)
  t487 = extract<55:48>(v9409)
  t488 = extract<47:40>(v9409)
  t489 = extract<39:32>(v9409)
  t490 = extract<31:24>(v9409)
  t491 = extract<23:16>(v9409)
  t492 = extract<15:8>(v9409)
  t493 = extract<31:0>(v9415)
  t494 = extract<31:0>(v9365)
  t495 = extract<7:0>(v9633)
  t496 = (0x2 * extract<7:0>(v9633))
  t497 = (0x3 * extract<7:0>(v9633))
  t498 = (0x4 * extract<7:0>(v9633))
  t499 = (0x5 * extract<7:0>(v9633))
  t500 = (0x6 * extract<7:0>(v9633))
  t501 = (0x7 * extract<7:0>(v9633))
  t502 = (0x8 * extract<7:0>(v9633))
  t503 = (0x9 * extract<7:0>(v9633))
  t504 = (0xa * extract<7:0>(v9633))
  t505 = (0xb * extract<7:0>(v9633))
  t506 = (0xc * extract<7:0>(v9633))
  t507 = (0xd * extract<7:0>(v9633))
  t508 = (0xe * extract<7:0>(v9633))
  t509 = (0xf * extract<7:0>(v9633))
  t510 = (0x10 * extract<7:0>(v9633))
  t511 = (0x11 * extract<7:0>(v9633))
  t512 = (0x12 * extract<7:0>(v9633))
  t513 = (0x13 * extract<7:0>(v9633))
  t514 = (0x14 * extract<7:0>(v9633))
  t515 = (0x15 * extract<7:0>(v9633))
  t516 = (0x16 * extract<7:0>(v9633))
  t517 = (0x17 * extract<7:0>(v9633))
  t518 = (0x18 * extract<7:0>(v9633))
  t519 = (0x19 * extract<7:0>(v9633))
  t520 = (0x1a * extract<7:0>(v9633))
  t521 = (0x1b * extract<7:0>(v9633))
  t522 = (0x1c * extract<7:0>(v9633))
  t523 = (0x1d * extract<7:0>(v9633))
  t524 = (0x1e * extract<7:0>(v9633))
  t525 = (0x1f * extract<7:0>(v9633))
  t526 = (0x20 * extract<7:0>(v9633))
  t527 = (0x21 * extract<7:0>(v9633))
  t528 = (0x22 * extract<7:0>(v9633))
  t529 = (0x23 * extract<7:0>(v9633))
  t530 = (0x24 * extract<7:0>(v9633))
  t531 = (0x25 * extract<7:0>(v9633))
  t532 = (0x26 * extract<7:0>(v9633))
  t533 = (0x27 * extract<7:0>(v9633))
  t534 = (0x28 * extract<7:0>(v9633))
  t535 = (0x29 * extract<7:0>(v9633))
  t536 = (0x2a * extract<7:0>(v9633))
  t537 = (0x2b * extract<7:0>(v9633))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415d531f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425d7494: mov rbp, rsp
    rbp = v2770;

    // 0x1425d749e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425d74a9: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1425d74b1: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1425d74c6: mov rax, rdi
    rax = v2805;

    // 0x1425d74d7: mov rcx, rax
    rcx = v2839;

    // 0x1425d74da: mov r14, rax
    r14 = v2839;

    // 0x1425d74e0: mov r13, rdi
    r13 = v2805;

    // 0x1425d74e3: mov rax, rcx
    rax = v2845;

    // 0x1425d750e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425d7545: imul rdi, rax
    rdi = v2867;

    // 0x1425d7549: mov rbx, rax
    rbx = v2967;

    // 0x1425d7552: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425d755e: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1425d756a: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1425d7572: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1425d7581: mov r15, qword ptr [r12 + 0x150]
    r15 = v2403;

    // 0x1425d7589: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1425d75af: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1425d75d9: mov r9, rcx
    r9 = v2845;

    // 0x1425d75ec: imul r10, rbx
    r10 = v3109;

    // 0x1425d7611: mov rdi, rcx
    rdi = v2845;

    // 0x1425d7624: imul r9, rbx
    r9 = v3171;

    // 0x1425d762f: mov r8, r13
    r8 = v2853;

    // 0x1425d768e: imul rdi, rbx
    rdi = v3255;

    // 0x1425d76a3: mov rdi, r14
    rdi = v2843;

    // 0x1425d76a9: mov r9, rdi
    r9 = v3326;

    // 0x1425d76bc: imul r10, rbx
    r10 = v3346;

    // 0x1425d76f5: imul rdx, rbx
    rdx = v3417;

    // 0x1425d7716: mov r9, rax
    r9 = v3447;

    // 0x1425d7719: mov rdx, rax
    rdx = v3447;

    // 0x1425d7723: mov rcx, r9
    rcx = v3462;

    // 0x1425d772a: mov rax, r9
    rax = v3462;

    // 0x1425d7745: mov r9, rdx
    r9 = v3453;

    // 0x1425d774f: mov rcx, r9
    rcx = v3513;

    // 0x1425d7756: mov r11, r9
    r11 = v3513;

    // 0x1425d776e: mov r10, rcx
    r10 = v3553;

    // 0x1425d7771: mov rdi, rcx
    rdi = v3553;

    // 0x1425d7774: sub r10, r15
    r10 = t1;

    // 0x1425d7787: sete r15b
    r15 = t2;

    // 0x1425d7799: mov r11, rdx
    r11 = v3453;

    // 0x1425d77a3: mov rcx, r11
    rcx = v3601;

    // 0x1425d77aa: mov rbx, r11
    rbx = v3601;

    // 0x1425d77d6: mov rbx, r9
    rbx = v3676;

    // 0x1425d77ea: mov r11, rdx
    r11 = v3453;

    // 0x1425d77f4: mov rcx, r11
    rcx = v3702;

    // 0x1425d77fb: mov r14, r11
    r14 = v3702;

    // 0x1425d7802: shr r14, cl
    r14 = v3717;

    // 0x1425d7834: mov r15, rdx
    r15 = v3453;

    // 0x1425d783b: mov r14, rdx
    r14 = v3453;

    // 0x1425d7845: mov rcx, r14
    rcx = v3806;

    // 0x1425d784c: mov r11, r14
    r11 = v3806;

    // 0x1425d786e: mov rcx, r15
    rcx = v3855;

    // 0x1425d7875: mov r13, r15
    r13 = v3855;

    // 0x1425d787c: shr r13, cl
    r13 = v3870;

    // 0x1425d78aa: mov r15, r8
    r15 = v3202;

    // 0x1425d78b4: mov r11, r8
    r11 = v3202;

    // 0x1425d78bb: mov rcx, r9
    rcx = v3924;

    // 0x1425d78cc: mov r11, r8
    r11 = v3973;

    // 0x1425d78dd: mov r14, r15
    r14 = v3932;

    // 0x1425d7918: add rax, r10
    rax = v3559;

    // 0x1425d791b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2935;

    // 0x1425d792a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3032;

    // 0x1425d792e: sub r14, rdx
    r14 = t3;

    // 0x1425d7931: mov r11, r14
    r11 = v4121;

    // 0x1425d7934: sub r11, rax
    r11 = v4129;

    // 0x1425d7937: add rax, rdx
    rax = v4119;

    // 0x1425d7941: mov r8, qword ptr [rbp - 0x18]
    r8 = v2892;

    // 0x1425d796a: mov rax, rsi
    rax = v2807;

    // 0x1425d799f: mov r15, rsi
    r15 = v4239;

    // 0x1425d79bd: mov r12, rsi
    r12 = v4262;

    // 0x1425d79c0: mov rdx, rdi
    rdx = v4111;

    // 0x1425d79c7: mov r13, r12
    r13 = v4285;

    // 0x1425d79ca: mov r12, r15
    r12 = v4247;

    // 0x1425d79f2: add r12, r15
    r12 = v4306;

    // 0x1425d7a0d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3202;

    // 0x1425d7a41: mov r15, r11
    r15 = v4437;

    // 0x1425d7a4e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3973;

    // 0x1425d7a63: add r10, r12
    r10 = t4;

    // 0x1425d7a66: add r10, r15
    r10 = v4483;

    // 0x1425d7a69: add r12, r14
    r12 = t5;

    // 0x1425d7a6c: add rsi, qword ptr [rbp - 0x10]
    rsi = t6;

    // 0x1425d7a74: sub r12, r10
    r12 = v4499;

    // 0x1425d7a77: add rsi, r10
    rsi = v4507;

    // 0x1425d7a7e: add rsi, r12
    rsi = v4527;

    // 0x1425d7a88: mov r14, rax
    r14 = v4391;

    // 0x1425d7a96: mov r12, rdi
    r12 = v4403;

    // 0x1425d7a99: mov r15, qword ptr [rbp - 0x48]
    r15 = v4006;

    // 0x1425d7ab4: mov rdi, r11
    rdi = v4467;

    // 0x1425d7ac1: sub r8, rsi
    r8 = v4630;

    // 0x1425d7ac4: mov r11, rsi
    r11 = v4622;

    // 0x1425d7ac7: imul r8, qword ptr [rbp - 0x20]
    r8 = v4638;

    // 0x1425d7add: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x1425d7aee: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3017;

    // 0x1425d7b0a: add r11, r13
    r11 = v4457;

    // 0x1425d7b21: mov r11, rax
    r11 = v4665;

    // 0x1425d7b3d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2820;

    // 0x1425d7b58: add r8, rsi
    r8 = v4824;

    // 0x1425d7b65: mov rdi, r11
    rdi = v4750;

    // 0x1425d7b71: mov r11, qword ptr [rbp - 0x78]
    r11 = v2935;

    // 0x1425d7b79: sub rsi, r8
    rsi = v4863;

    // 0x1425d7b89: mov rax, r9
    rax = v4743;

    // 0x1425d7b8f: add rax, r8
    rax = v4897;

    // 0x1425d7b92: mov r9, qword ptr [rbp - 0x18]
    r9 = v2892;

    // 0x1425d7b9a: add rax, rcx
    rax = v4905;

    // 0x1425d7bb1: mov rbx, rdi
    rbx = v4846;

    // 0x1425d7bb4: mov r8, rdx
    r8 = v4676;

    // 0x1425d7bc7: mov rax, qword ptr [rbp - 0xc0]
    rax = v4437;

    // 0x1425d7bd6: mov r14, r11
    r14 = v4871;

    // 0x1425d7bd9: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3019;

    // 0x1425d7be0: add rsi, r13
    rsi = v4961;

    // 0x1425d7be3: sub rsi, rdi
    rsi = v4981;

    // 0x1425d7be6: add rdi, rcx
    rdi = v4951;

    // 0x1425d7bfa: mov rdx, r9
    rdx = v4913;

    // 0x1425d7bfd: add rax, rsi
    rax = v5007;

    // 0x1425d7c14: mov rdi, r8
    rdi = v4949;

    // 0x1425d7c2e: mov r9, r13
    r9 = v4979;

    // 0x1425d7c31: xor r9, r8
    r9 = v5069;

    // 0x1425d7c38: mov rcx, r9
    rcx = v5080;

    // 0x1425d7c3f: mov rsi, r9
    rsi = v5080;

    // 0x1425d7c46: shr rsi, cl
    rsi = v5095;

    // 0x1425d7c67: mov r9, r13
    r9 = v4979;

    // 0x1425d7c6a: xor r9, r8
    r9 = v5130;

    // 0x1425d7c71: mov rcx, r9
    rcx = v5141;

    // 0x1425d7c78: mov rdi, r9
    rdi = v5141;

    // 0x1425d7c96: mov r9, r13
    r9 = v4979;

    // 0x1425d7c99: xor r9, r8
    r9 = v5188;

    // 0x1425d7ca0: mov rcx, r9
    rcx = v5199;

    // 0x1425d7ca7: mov r10, r9
    r10 = v5199;

    // 0x1425d7cd5: or rdi, rcx
    rdi = v5230;

    // 0x1425d7ce2: mov r9, r13
    r9 = v4979;

    // 0x1425d7ce5: xor r9, r8
    r9 = v5271;

    // 0x1425d7cec: mov rcx, r9
    rcx = v5282;

    // 0x1425d7cf3: mov r10, r9
    r10 = v5282;

    // 0x1425d7d21: or rcx, rdi
    rcx = v5264;

    // 0x1425d7d38: mov r12, qword ptr [rbp - 0x30]
    r12 = v3004;

    // 0x1425d7d3c: mov r8, r12
    r8 = v5382;

    // 0x1425d7d3f: xor r8, rdi
    r8 = t7;

    // 0x1425d7d42: imul r8, rdi
    r8 = t8;

    // 0x1425d7d46: mov rcx, r8
    rcx = v5393;

    // 0x1425d7d49: shr rcx, 0x3c
    rcx = t9;

    // 0x1425d7d4d: mov rax, r8
    rax = v5393;

    // 0x1425d7d50: shr rax, 0x20
    rax = t10;

    // 0x1425d7d54: shr rax, cl
    rax = t11;

    // 0x1425d7d61: mov r10, r12
    r10 = v5382;

    // 0x1425d7d64: xor r10, r9
    r10 = t12;

    // 0x1425d7d67: imul r10, r9
    r10 = t13;

    // 0x1425d7d6b: mov rcx, r10
    rcx = v5433;

    // 0x1425d7d6e: shr rcx, 0x3c
    rcx = t14;

    // 0x1425d7d72: mov rsi, r10
    rsi = v5433;

    // 0x1425d7d75: shr rsi, 0x20
    rsi = t15;

    // 0x1425d7d79: shr rsi, cl
    rsi = t16;

    // 0x1425d7d7c: xor rax, r8
    rax = t17;

    // 0x1425d7d7f: imul rax, rdi
    rax = t18;

    // 0x1425d7d83: xor rsi, r10
    rsi = t19;

    // 0x1425d7d86: imul rsi, r9
    rsi = t20;

    // 0x1425d7d94: mov rdx, r12
    rdx = v5382;

    // 0x1425d7d97: mov r8, r12
    r8 = v5382;

    // 0x1425d7d9a: xor r8, rdi
    r8 = t21;

    // 0x1425d7d9d: imul r8, rdi
    r8 = t22;

    // 0x1425d7da1: mov rcx, r8
    rcx = v5497;

    // 0x1425d7da4: shr rcx, 0x3c
    rcx = t23;

    // 0x1425d7da8: mov r9, r8
    r9 = v5497;

    // 0x1425d7dab: shr r9, 0x20
    r9 = t24;

    // 0x1425d7daf: shr r9, cl
    r9 = t25;

    // 0x1425d7db2: xor r9, r8
    r9 = t26;

    // 0x1425d7db5: imul r9, rdi
    r9 = t27;

    // 0x1425d7db9: mov r15, rbx
    r15 = v4947;

    // 0x1425d7dcf: xor rax, rsi
    rax = t28;

    // 0x1425d7de3: add r12, rax
    r12 = t29;

    // 0x1425d7de6: xor r9, rsi
    r9 = t30;

    // 0x1425d7df6: sete r11b
    r11 = t31;

    // 0x1425d7e08: mov r9, rdx
    r9 = v5486;

    // 0x1425d7e0b: xor r9, r8
    r9 = t32;

    // 0x1425d7e0e: imul r9, r8
    r9 = t33;

    // 0x1425d7e12: mov rcx, r9
    rcx = v5628;

    // 0x1425d7e15: shr rcx, 0x3c
    rcx = t34;

    // 0x1425d7e19: mov r10, r9
    r10 = v5628;

    // 0x1425d7e1c: shr r10, 0x20
    r10 = t35;

    // 0x1425d7e20: shr r10, cl
    r10 = t36;

    // 0x1425d7e23: xor r10, r9
    r10 = t37;

    // 0x1425d7e26: imul r10, r8
    r10 = t38;

    // 0x1425d7e2a: xor r10, rsi
    r10 = t39;

    // 0x1425d7e3c: sete al
    rax = t40;

    // 0x1425d7e4d: mov r9, rdx
    r9 = v5486;

    // 0x1425d7e50: xor r9, r8
    r9 = t41;

    // 0x1425d7e53: imul r9, r8
    r9 = t42;

    // 0x1425d7e57: mov rcx, r9
    rcx = v5716;

    // 0x1425d7e5a: shr rcx, 0x3c
    rcx = t43;

    // 0x1425d7e5e: mov r10, r9
    r10 = v5716;

    // 0x1425d7e61: shr r10, 0x20
    r10 = t44;

    // 0x1425d7e65: shr r10, cl
    r10 = t45;

    // 0x1425d7e68: xor r10, r9
    r10 = t46;

    // 0x1425d7e6b: imul r10, r8
    r10 = t47;

    // 0x1425d7e6f: xor r10, rsi
    r10 = t48;

    // 0x1425d7e72: mov ebx, eax
    rbx = t49;

    // 0x1425d7e74: and bl, r11b
    rbx = t50;

    // 0x1425d7e86: sete dl
    rdx = t51;

    // 0x1425d7e99: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3453;

    // 0x1425d7e9d: mov r8, rdi
    r8 = v5801;

    // 0x1425d7ea7: mov rcx, r8
    rcx = v5812;

    // 0x1425d7eae: mov r10, r8
    r10 = v5812;

    // 0x1425d7ec5: mov r11, rdi
    r11 = v5801;

    // 0x1425d7ecf: mov rcx, r11
    rcx = v5859;

    // 0x1425d7ed6: mov r9, r11
    r9 = v5859;

    // 0x1425d7eeb: movzx eax, bl
    rax = t52;

    // 0x1425d7eee: and eax, edx
    rax = t53;

    // 0x1425d7ef7: imul r12, rax
    r12 = t54;

    // 0x1425d7f12: mov r8, rsi
    r8 = v5950;

    // 0x1425d7f15: sub r8, r12
    r8 = t55;

    // 0x1425d7f3c: mov r11, rdi
    r11 = v5801;

    // 0x1425d7f46: mov rcx, r11
    rcx = v6000;

    // 0x1425d7f4d: mov rbx, r11
    rbx = v6000;

    // 0x1425d7f84: mov r11, rdi
    r11 = v5801;

    // 0x1425d7f8e: mov rcx, r11
    rcx = v6088;

    // 0x1425d7f95: mov r15, r11
    r15 = v6088;

    // 0x1425d7fd4: mov r11, rdi
    r11 = v5801;

    // 0x1425d7fde: mov rcx, r11
    rcx = v6190;

    // 0x1425d7fe5: mov rax, r11
    rax = v6190;

    // 0x1425d8000: add r8, r12
    r8 = v5926;

    // 0x1425d8003: mov r9, rax
    r9 = v6230;

    // 0x1425d8006: sub r9, r8
    r9 = t56;

    // 0x1425d801a: mov rcx, rdi
    rcx = v6275;

    // 0x1425d8021: mov r11, rdi
    r11 = v6275;

    // 0x1425d8024: mov rax, rdi
    rax = v6275;

    // 0x1425d802b: shr r11, cl
    r11 = v6292;

    // 0x1425d8038: add rdi, r9
    rdi = t57;

    // 0x1425d805a: add rdi, r8
    rdi = v6248;

    // 0x1425d805d: mov rax, r11
    rax = v6327;

    // 0x1425d8060: sub rax, rdi
    rax = t58;

    // 0x1425d806d: add rdx, rax
    rdx = t59;

    // 0x1425d807a: mov r11, r13
    r11 = v4979;

    // 0x1425d807d: xor r11, r10
    r11 = v6397;

    // 0x1425d8084: mov rcx, r11
    rcx = v6408;

    // 0x1425d808b: mov r9, r11
    r9 = v6408;

    // 0x1425d809f: mov rbx, r13
    rbx = v4979;

    // 0x1425d80a2: xor rbx, rax
    rbx = v6437;

    // 0x1425d80a9: mov rcx, rbx
    rcx = v6448;

    // 0x1425d80b0: mov r8, rbx
    r8 = v6448;

    // 0x1425d80c8: mov rax, qword ptr [rbp - 0x28]
    rax = v3973;

    // 0x1425d80d7: mov r12, qword ptr [rbp - 0x58]
    r12 = v2807;

    // 0x1425d80de: mov r14, qword ptr [rbp - 0x18]
    r14 = v2892;

    // 0x1425d80e5: lea r11, [rdi + rdx]
    r11 = v6369;

    // 0x1425d80e9: sub rsi, r11
    rsi = t60;

    // 0x1425d8117: mov r9, r13
    r9 = v4979;

    // 0x1425d811a: xor r9, rax
    r9 = v6586;

    // 0x1425d8121: mov rcx, r9
    rcx = v6597;

    // 0x1425d8128: mov r10, r9
    r10 = v6597;

    // 0x1425d814e: mov r15, rcx
    r15 = v6661;

    // 0x1425d8162: mov r9, r13
    r9 = v4979;

    // 0x1425d8165: xor r9, rax
    r9 = v6676;

    // 0x1425d816c: mov rcx, r9
    rcx = v6687;

    // 0x1425d8173: mov r10, r9
    r10 = v6687;

    // 0x1425d817a: shr r10, cl
    r10 = v6702;

    // 0x1425d81b2: xor r13, rax
    r13 = v6776;

    // 0x1425d81b9: mov rcx, r13
    rcx = v6785;

    // 0x1425d81c0: mov r10, r13
    r10 = v6785;

    // 0x1425d81db: mov rax, r10
    rax = v6825;

    // 0x1425d81de: sub rax, rdi
    rax = t61;

    // 0x1425d81e1: sub rax, rdx
    rax = v6845;

    // 0x1425d81e4: sub rax, rsi
    rax = v6853;

    // 0x1425d81f1: add rcx, rax
    rcx = t62;

    // 0x1425d81f4: add r11, qword ptr [rbp - 0xc8]
    r11 = t63;

    // 0x1425d81fb: add r11, rsi
    r11 = v6879;

    // 0x1425d820c: add r11, rcx
    r11 = v6887;

    // 0x1425d8216: mov r15, qword ptr [rbp - 0x30]
    r15 = v3004;

    // 0x1425d821a: mov eax, r15d
    rax = t64;

    // 0x1425d821d: and eax, 0x75f977c
    rax = t65;

    // 0x1425d8222: add eax, eax
    rax = t66;

    // 0x1425d8229: lea r9d, [r15 + rsi]
    r9 = t67;

    // 0x1425d8232: and r9d, ecx
    r9 = t68;

    // 0x1425d8235: neg eax
    rax = t69;

    // 0x1425d8237: lea edx, [r15 + rax]
    rdx = t70;

    // 0x1425d823b: add edx, 0xf5f977c
    rdx = t71;

    // 0x1425d8241: and edx, ecx
    rdx = t72;

    // 0x1425d8243: mov r8, r15
    r8 = v6938;

    // 0x1425d8246: shr r8, 0x1c
    r8 = t73;

    // 0x1425d824a: mov rdi, r15
    rdi = v6938;

    // 0x1425d824d: shr rdi, 0x1b
    rdi = t74;

    // 0x1425d8251: and edi, 0x11faf5d
    rdi = t75;

    // 0x1425d825c: setb bl
    rbx = t76;

    // 0x1425d8264: seta sil
    rsi = t77;

    // 0x1425d8268: add r8d, ebx
    r8 = t78;

    // 0x1425d8271: lea eax, [r8 + r11]
    rax = t79;

    // 0x1425d8275: mov r10d, eax
    r10 = t79;

    // 0x1425d8278: and r10d, ecx
    r10 = t80;

    // 0x1425d827b: sub eax, edi
    rax = t81;

    // 0x1425d827d: sub eax, esi
    rax = t82;

    // 0x1425d827f: and ecx, eax
    rcx = t83;

    // 0x1425d8281: shl rax, 0x1c
    rax = t84;

    // 0x1425d8285: or rdx, rax
    rdx = t85;

    // 0x1425d8288: mov rax, r15
    rax = v6938;

    // 0x1425d828b: mov r9, r15
    r9 = v6938;

    // 0x1425d828e: shr r9, 0x38
    r9 = t86;

    // 0x1425d8292: shr rax, 0x37
    rax = t87;

    // 0x1425d8296: and al, 0xd2
    rax = t88;

    // 0x1425d829f: sete r8b
    r8 = t89;

    // 0x1425d82a3: and bl, r8b
    rbx = t90;

    // 0x1425d82a9: setb r8b
    r8 = t91;

    // 0x1425d82ad: or r8b, bl
    r8 = t92;

    // 0x1425d82bd: seta cl
    rcx = t93;

    // 0x1425d82c0: add edi, esi
    rdi = t94;

    // 0x1425d82c2: sete bl
    rbx = t95;

    // 0x1425d82c5: and sil, bl
    rsi = t96;

    // 0x1425d82c8: or sil, cl
    rsi = t97;

    // 0x1425d82cb: or sil, al
    rsi = t98;

    // 0x1425d82ce: add r8b, r9b
    r8 = t99;

    // 0x1425d82d1: sub r8b, sil
    r8 = t100;

    // 0x1425d82de: and rcx, rdx
    rcx = t101;

    // 0x1425d82e1: add r8b, 0xe9
    r8 = t102;

    // 0x1425d82e5: movzx eax, r8b
    rax = t103;

    // 0x1425d82e9: shl rax, 0x38
    rax = t104;

    // 0x1425d82ed: or rcx, rax
    rcx = t105;

    // 0x1425d82f0: mov r8, qword ptr [rbp - 0x70]
    r8 = v2905;

    // 0x1425d82f4: mov rdx, r8
    rdx = v7283;

    // 0x1425d82f7: sub rdx, rcx
    rdx = t106;

    // 0x1425d82fa: mov rax, rdx
    rax = v7287;

    // 0x1425d82fd: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5908;

    // 0x1425d8304: imul rax, r11
    rax = t107;

    // 0x1425d8312: imul r8, rdi
    r8 = t108;

    // 0x1425d8316: lea rsi, [rax + rcx]
    rsi = t109;

    // 0x1425d831a: sub r8, rsi
    r8 = t110;

    // 0x1425d831d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5932;

    // 0x1425d8328: add rax, r8
    rax = v7299;

    // 0x1425d832b: mov r9, r8
    r9 = v7321;

    // 0x1425d832e: mov r8, rdx
    r8 = v7287;

    // 0x1425d8331: sub r8, rax
    r8 = t111;

    // 0x1425d8334: mov r14, qword ptr [rbp - 0x38]
    r14 = v6347;

    // 0x1425d834b: sub rax, rsi
    rax = t112;

    // 0x1425d834e: sub rax, r9
    rax = v7357;

    // 0x1425d8351: sub rax, r8
    rax = v7365;

    // 0x1425d835e: add r10, rax
    r10 = t113;

    // 0x1425d8361: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5367;

    // 0x1425d8368: mov rax, qword ptr [rbp - 0xf8]
    rax = v5548;

    // 0x1425d8383: mov r13, r12
    r13 = v6523;

    // 0x1425d838d: or rbx, rax
    rbx = v7429;

    // 0x1425d8394: mov rax, rbx
    rax = v7443;

    // 0x1425d83a8: sub rbx, rsi
    rbx = t114;

    // 0x1425d83ab: lea rax, [rsi + r9]
    rax = v7309;

    // 0x1425d83af: sub rbx, r9
    rbx = v7463;

    // 0x1425d83b2: add rax, r8
    rax = v7471;

    // 0x1425d83b5: sub rbx, r8
    rbx = v7473;

    // 0x1425d83b8: mov r9, qword ptr [rbp - 0x28]
    r9 = v6501;

    // 0x1425d83c0: add rax, r10
    rax = v7481;

    // 0x1425d83c3: sub rbx, r10
    rbx = v7489;

    // 0x1425d83c6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6546;

    // 0x1425d83ca: or rsi, qword ptr [rbp - 0x40]
    rsi = v6897;

    // 0x1425d83d2: mov r10, rsi
    r10 = v7521;

    // 0x1425d83d5: add rbx, rax
    rbx = v7503;

    // 0x1425d83e6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2991;

    // 0x1425d83ed: mov rsi, rdi
    rsi = v7561;

    // 0x1425d83f0: and rsi, r8
    rsi = t115;

    // 0x1425d83fa: or rsi, rax
    rsi = t116;

    // 0x1425d83fd: sub rdi, rsi
    rdi = t117;

    // 0x1425d8400: or r11, r15
    r11 = v7297;

    // 0x1425d8403: or r11, r14
    r11 = v7600;

    // 0x1425d8406: mov rax, r11
    rax = v7607;

    // 0x1425d8409: imul rax, rdi
    rax = t118;

    // 0x1425d840d: add rsi, rax
    rsi = t119;

    // 0x1425d8410: sub rdi, rax
    rdi = t120;

    // 0x1425d841d: sub rax, rsi
    rax = t121;

    // 0x1425d8424: add rsi, rax
    rsi = v7620;

    // 0x1425d8427: sub rdi, rax
    rdi = v7628;

    // 0x1425d842e: add rdi, rsi
    rdi = v7650;

    // 0x1425d8438: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3004;

    // 0x1425d843c: sub rsi, rcx
    rsi = t122;

    // 0x1425d843f: mov rax, r11
    rax = v7607;

    // 0x1425d8446: imul rax, rsi
    rax = t123;

    // 0x1425d844a: add rcx, rax
    rcx = t124;

    // 0x1425d844d: sub rdx, rax
    rdx = t125;

    // 0x1425d8450: sub rsi, rax
    rsi = t126;

    // 0x1425d8457: add rcx, rdx
    rcx = v7716;

    // 0x1425d845a: sub rsi, rdx
    rsi = v7732;

    // 0x1425d8461: add rsi, rcx
    rsi = v7744;

    // 0x1425d8472: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3202;

    // 0x1425d848e: mov r12, r15
    r12 = v7319;

    // 0x1425d849e: sub rcx, rax
    rcx = v7809;

    // 0x1425d84b2: add rdx, rax
    rdx = v7801;

    // 0x1425d84b5: mov rax, qword ptr [rbp - 0x128]
    rax = v4760;

    // 0x1425d84c4: mov rcx, rax
    rcx = v7855;

    // 0x1425d84d5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2820;

    // 0x1425d84d9: sub rcx, rdx
    rcx = v7871;

    // 0x1425d84df: mov rax, rsi
    rax = v7785;

    // 0x1425d84e2: add rax, rdx
    rax = v7889;

    // 0x1425d84e5: sub rdi, rdx
    rdi = v7787;

    // 0x1425d84ec: add rax, rcx
    rax = v7891;

    // 0x1425d84ef: sub rdi, rcx
    rdi = v7899;

    // 0x1425d84fa: add rdi, rax
    rdi = v7911;

    // 0x1425d8520: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3019;

    // 0x1425d8537: mov rsi, r11
    rsi = v7607;

    // 0x1425d853a: imul rsi, rdi
    rsi = t127;

    // 0x1425d853e: add rax, rsi
    rax = t128;

    // 0x1425d8541: sub rcx, rax
    rcx = t129;

    // 0x1425d8544: add rcx, rdx
    rcx = t130;

    // 0x1425d8547: sub rdi, rsi
    rdi = t131;

    // 0x1425d854e: sub rdi, rcx
    rdi = v8026;

    // 0x1425d8551: add rcx, rax
    rcx = v8002;

    // 0x1425d855e: add rax, rcx
    rax = t132;

    // 0x1425d8565: add rax, rdi
    rax = v8056;

    // 0x1425d856c: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v3049;

    // 0x1425d8573: mov rcx, rdx
    rcx = v8087;

    // 0x1425d8576: mov r14, qword ptr [rbp - 0x150]
    r14 = v4177;

    // 0x1425d8580: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3036;

    // 0x1425d8587: mov rdi, r9
    rdi = v8101;

    // 0x1425d85a7: mov eax, dword ptr [rbp - 0x94]
    rax = t133;

    // 0x1425d85ad: and al, byte ptr [rbp - 3]
    rax = t134;

    // 0x1425d85b0: movzx eax, al
    rax = t135;

    // 0x1425d85b3: mov r10, qword ptr [rbp - 0x20]
    r10 = v5692;

    // 0x1425d85b7: and r10d, eax
    r10 = t136;

    // 0x1425d85c4: mov rax, rdx
    rax = v8087;

    // 0x1425d85d8: add rdx, rsi
    rdx = v8161;

    // 0x1425d85db: mov rsi, r9
    rsi = v8101;

    // 0x1425d85e2: add rsi, rdx
    rsi = v8172;

    // 0x1425d85e5: mov r8, rsi
    r8 = v8186;

    // 0x1425d85e8: mov rsi, rdi
    rsi = v8125;

    // 0x1425d85eb: mov rdx, r10
    rdx = v8150;

    // 0x1425d85f6: mov r10, rdx
    r10 = v8204;

    // 0x1425d8602: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4139;

    // 0x1425d8609: mov r9, qword ptr [rbp - 0x178]
    r9 = v4160;

    // 0x1425d8615: sub rax, r10
    rax = v8210;

    // 0x1425d8618: mov r13, r10
    r13 = v8208;

    // 0x1425d861b: sbb r8, rsi
    r8 = v8220;

    // 0x1425d862e: mov r9, qword ptr [rbp - 0x158]
    r9 = v4539;

    // 0x1425d863a: mov r10, qword ptr [rbp - 0x78]
    r10 = v2935;

    // 0x1425d864d: mov r14, qword ptr [rbp - 0x108]
    r14 = v6064;

    // 0x1425d8657: mov r9, r8
    r9 = v8277;

    // 0x1425d865e: mov rdx, rax
    rdx = v8269;

    // 0x1425d8665: sub rcx, r13
    rcx = v8117;

    // 0x1425d866c: sbb rdi, rsi
    rdi = v8125;

    // 0x1425d866f: sub rcx, rdx
    rcx = v8349;

    // 0x1425d8672: sbb rdi, r9
    rdi = v8368;

    // 0x1425d868f: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3676;

    // 0x1425d8699: mov r14, qword ptr [rbp - 0x188]
    r14 = v4239;

    // 0x1425d86a0: sub r14, r13
    r14 = v8427;

    // 0x1425d86a3: mov r12, qword ptr [rbp - 0x190]
    r12 = v4262;

    // 0x1425d86aa: sbb r12, rsi
    r12 = v8437;

    // 0x1425d86ad: mov r15, qword ptr [rbp - 0x170]
    r15 = v4648;

    // 0x1425d86b4: mov r13, qword ptr [rbp - 0x168]
    r13 = v4686;

    // 0x1425d86bb: mov r10, qword ptr [rbp - 0x160]
    r10 = v4722;

    // 0x1425d86c6: sub r14, rdx
    r14 = v8429;

    // 0x1425d86c9: sbb r12, r9
    r12 = v8439;

    // 0x1425d86cc: sub r14, rcx
    r14 = v8464;

    // 0x1425d86cf: sbb r12, rdi
    r12 = v8472;

    // 0x1425d86e5: mov r11, qword ptr [rbp - 0x18]
    r11 = v2892;

    // 0x1425d86f0: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6661;

    // 0x1425d8704: mov r13, r10
    r13 = v8542;

    // 0x1425d8707: sub rax, rdx
    rax = v8269;

    // 0x1425d870a: sbb r8, r9
    r8 = v8277;

    // 0x1425d8717: mov r10, qword ptr [rbp - 0x148]
    r10 = v4919;

    // 0x1425d871e: mov r11, qword ptr [rbp - 0x140]
    r11 = v5021;

    // 0x1425d8729: sub rax, rcx
    rax = v8551;

    // 0x1425d872c: sbb r8, rdi
    r8 = v8559;

    // 0x1425d872f: sub rax, r14
    rax = v8584;

    // 0x1425d8732: sbb r8, r12
    r8 = v8592;

    // 0x1425d8739: mov r11, r8
    r11 = v8616;

    // 0x1425d8740: mov r13, qword ptr [rbp - 0x20]
    r13 = v8259;

    // 0x1425d8744: add r13, qword ptr [rbp - 0x198]
    r13 = v4306;

    // 0x1425d8759: mov r10, qword ptr [rbp - 0x138]
    r10 = v5338;

    // 0x1425d8772: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6919;

    // 0x1425d8779: lea r10, [r15 + r8 - 0x6f6e1]
    r10 = t137;

    // 0x1425d8785: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v2673;

    // 0x1425d8793: mov r10, r13
    r10 = v8628;

    // 0x1425d8796: add r10, rdx
    r10 = v8345;

    // 0x1425d879c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7670;

    // 0x1425d87a7: add r10, rcx
    r10 = v8396;

    // 0x1425d87ad: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7764;

    // 0x1425d87b8: add r10, r14
    r10 = v8500;

    // 0x1425d87be: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7942;

    // 0x1425d87c9: add r10, rax
    r10 = v8622;

    // 0x1425d87cf: mov rax, qword ptr [rbp - 0x48]
    rax = v8068;

    // 0x1425d87e8: mov rbx, r8
    rbx = v8674;

    // 0x1425d87eb: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3062;

    // 0x1425d87f9: and rcx, rdx
    rcx = t138;

    // 0x1425d87fc: add rcx, qword ptr [rbp - 0x68]
    rcx = t139;

    // 0x1425d880e: sub rdx, rcx
    rdx = t140;

    // 0x1425d8811: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7607;

    // 0x1425d8815: imul rdi, rdx
    rdi = t141;

    // 0x1425d8819: sub rax, rcx
    rax = t142;

    // 0x1425d881c: mov rsi, rcx
    rsi = v8851;

    // 0x1425d881f: sub rax, rdi
    rax = t143;

    // 0x1425d882c: add rcx, rax
    rcx = t144;

    // 0x1425d882f: lea rax, [rdi + rsi]
    rax = t145;

    // 0x1425d8833: sub rdx, rdi
    rdx = t146;

    // 0x1425d8836: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6501;

    // 0x1425d883e: add rax, rcx
    rax = v8910;

    // 0x1425d8841: sub rdx, rcx
    rdx = v8912;

    // 0x1425d8849: add rdx, rax
    rdx = v8926;

    // 0x1425d8853: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2792;

    // 0x1425d885a: mov r9, qword ptr [rbp - 0x130]
    r9 = v5566;

    // 0x1425d8861: lea rcx, [r11 + r9]
    rcx = t147;

    // 0x1425d886f: sub rax, rcx
    rax = t148;

    // 0x1425d887c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5908;

    // 0x1425d8883: imul rdx, r14
    rdx = t149;

    // 0x1425d8891: add rsi, rdx
    rsi = t150;

    // 0x1425d8894: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5932;

    // 0x1425d88a3: add r9, r8
    r9 = v8967;

    // 0x1425d88a6: mov r12, qword ptr [rbp - 0x120]
    r12 = v6230;

    // 0x1425d88ad: sub r12, r9
    r12 = t151;

    // 0x1425d88b0: mov r10, r9
    r10 = v9009;

    // 0x1425d88bd: add r9, r12
    r9 = t152;

    // 0x1425d88c0: mov r13, qword ptr [rbp - 0x118]
    r13 = v6327;

    // 0x1425d88c7: sub r13, r10
    r13 = t153;

    // 0x1425d88ca: mov r12, qword ptr [rbp - 0x38]
    r12 = v6347;

    // 0x1425d88d2: sub r13, r9
    r13 = v9041;

    // 0x1425d88df: add r10, r13
    r10 = t154;

    // 0x1425d88e2: sub rax, r8
    rax = v8973;

    // 0x1425d88e5: add r8, rcx
    r8 = v8969;

    // 0x1425d88e8: sub rax, r9
    rax = v9073;

    // 0x1425d88eb: add r8, r9
    r8 = v9081;

    // 0x1425d88f2: sub rax, r10
    rax = v9089;

    // 0x1425d88f5: add r8, r10
    r8 = v9097;

    // 0x1425d8902: add rcx, r8
    rcx = t155;

    // 0x1425d8905: mov r8, qword ptr [rbp - 0x10]
    r8 = v7532;

    // 0x1425d890d: add rcx, rax
    rcx = v9127;

    // 0x1425d893a: add rcx, rax
    rcx = v9176;

    // 0x1425d8944: mov rax, r14
    rax = v8983;

    // 0x1425d8947: imul rax, r15
    rax = t156;

    // 0x1425d894b: sub rdx, rsi
    rdx = v8985;

    // 0x1425d894e: add r15, rdx
    r15 = t157;

    // 0x1425d8955: sub rdx, r15
    rdx = v9209;

    // 0x1425d8962: add rcx, rdx
    rcx = t158;

    // 0x1425d8969: sub rdx, rcx
    rdx = v9229;

    // 0x1425d8976: add rdx, rdi
    rdx = t159;

    // 0x1425d897d: add rax, qword ptr [rbp - 0x80]
    rax = t160;

    // 0x1425d8981: add rax, rsi
    rax = v9273;

    // 0x1425d8984: add rax, r15
    rax = v9281;

    // 0x1425d8987: add rax, rcx
    rax = v9289;

    // 0x1425d898a: add rax, rdx
    rax = v9297;

    // 0x1425d8997: add rcx, rax
    rcx = t161;

    // 0x1425d899a: add rcx, qword ptr [rbp - 0x18]
    rcx = t162;

    // 0x1425d899e: mov r12, rbx
    r12 = v8838;

    // 0x1425d89a8: pop rbp
    rbp = v2057;

    // 0x140403e1d: mov rsp, r12
    rsp = v9331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7534;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8716;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8745;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8803;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8946;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14023c55f: mov ebp, edx
    rbp = t163;

    // 0x14023c561: mov ebx, r8d
    rbx = t164;

    // 0x14023c564: mov rsi, rcx
    rsi = v9359;

    // 0x14023c571: mov rdx, rcx
    rdx = v9359;

    // 0x14023c574: imul rdx, rax
    rdx = t165;

    // 0x14023c578: mov r15, rdx
    r15 = v9541;

    // 0x14023c57b: shr r15, 0x20
    r15 = t166;

    // 0x14023c57f: mov rcx, rdx
    rcx = v9541;

    // 0x14023c582: shr rcx, 0x3c
    rcx = t167;

    // 0x14023c586: shr r15, cl
    r15 = t168;

    // 0x14023c593: xor r15, rdx
    r15 = t169;

    // 0x14023c596: imul r15, rax
    r15 = t170;

    // 0x14023c59a: xor r15, rsi
    r15 = t171;

    // 0x14023c5a7: imul rax, r15
    rax = t172;

    // 0x14023c5b5: xor r14, rsi
    r14 = t173;

    // 0x14023c5b8: xor r14, rax
    r14 = t174;

    // 0x14023c5c5: imul rax, r15
    rax = t175;

    // 0x14023c5d3: xor rdx, rax
    rdx = t176;

    // 0x14023c5d6: imul r12, r15
    r12 = t177;

    // 0x14023c5e1: sub rax, r12
    rax = t178;

    // 0x14023c5e4: mov rcx, r14
    rcx = v9605;

    // 0x14023c5e7: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140410512: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415d5330: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415d5341: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425d7493: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425d74a2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x22;
    *(uint8_t*)0x7fff001fed6e = 0x2e;
    *(uint8_t*)0x7fff001fed6d = 0x33;
    *(uint8_t*)0x7fff001fed6c = 0xa;
    *(uint8_t*)0x7fff001fed6b = 0x4f;
    *(uint8_t*)0x7fff001fed6a = 0x99;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1425d74cc: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x1425d7503: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xbf47abe80eb45854;

    // 0x1425d750a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1425d7513: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t263;
    *(uint8_t*)0x7fff001fedc6 = t264;
    *(uint8_t*)0x7fff001fedc5 = t265;
    *(uint8_t*)0x7fff001fedc4 = t266;
    *(uint8_t*)0x7fff001fedc3 = t267;
    *(uint8_t*)0x7fff001fedc2 = t268;
    *(uint8_t*)0x7fff001fedc1 = t269;
    *(uint64_t*)0x7fff001fedc0 = v2905;

    // 0x1425d7524: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe1a7b85c2f8ea882;

    // 0x1425d752b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x1425d7539: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe1a7b85c2f8ea881;

    // 0x1425d7557: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t270;
    *(uint8_t*)0x7fff001fedae = t271;
    *(uint8_t*)0x7fff001fedad = t272;
    *(uint8_t*)0x7fff001fedac = t273;
    *(uint8_t*)0x7fff001fedab = t274;
    *(uint8_t*)0x7fff001fedaa = t275;
    *(uint8_t*)0x7fff001feda9 = t276;
    *(uint64_t*)0x7fff001feda8 = v2991;

    // 0x1425d7566: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t277;
    *(uint8_t*)0x7fff001fee06 = t278;
    *(uint8_t*)0x7fff001fee05 = t279;
    *(uint8_t*)0x7fff001fee04 = t280;
    *(uint8_t*)0x7fff001fee03 = t281;
    *(uint8_t*)0x7fff001fee02 = t282;
    *(uint8_t*)0x7fff001fee01 = t283;
    *(uint64_t*)0x7fff001fee00 = v3004;

    // 0x1425d757a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x1425d7599: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3036;

    // 0x1425d75a8: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3049;

    // 0x1425d75b7: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t284;
    *(uint8_t*)0x7fff001fec6e = t285;
    *(uint8_t*)0x7fff001fec6d = t286;
    *(uint8_t*)0x7fff001fec6c = t287;
    *(uint8_t*)0x7fff001fec6b = t288;
    *(uint8_t*)0x7fff001fec6a = t289;
    *(uint8_t*)0x7fff001fec69 = t290;
    *(uint64_t*)0x7fff001fec68 = v3062;

    // 0x1425d75c8: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001fed57 = t277;
    *(uint8_t*)0x7fff001fed56 = t278;
    *(uint8_t*)0x7fff001fed55 = t279;
    *(uint8_t*)0x7fff001fed54 = t280;
    *(uint8_t*)0x7fff001fed53 = t281;
    *(uint8_t*)0x7fff001fed52 = t282;
    *(uint8_t*)0x7fff001fed51 = t283;
    *(uint64_t*)0x7fff001fed50 = v3004;

    // 0x1425d7600: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001fed57 = t291;
    *(uint8_t*)0x7fff001fed56 = t292;
    *(uint8_t*)0x7fff001fed55 = t293;
    *(uint8_t*)0x7fff001fed54 = t294;
    *(uint8_t*)0x7fff001fed53 = t295;
    *(uint8_t*)0x7fff001fed52 = t296;
    *(uint8_t*)0x7fff001fed51 = t297;
    *(uint64_t*)0x7fff001fed50 = v3034;

    // 0x1425d7628: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2973;

    // 0x1425d763f: mov qword ptr [rdi + rdx], r15
    *(uint8_t*)0x7fff001fed57 = t298;
    *(uint8_t*)0x7fff001fed56 = t299;
    *(uint8_t*)0x7fff001fed55 = t300;
    *(uint8_t*)0x7fff001fed54 = t301;
    *(uint8_t*)0x7fff001fed53 = t302;
    *(uint8_t*)0x7fff001fed52 = t303;
    *(uint8_t*)0x7fff001fed51 = t304;
    *(uint64_t*)0x7fff001fed50 = v3032;

    // 0x1425d7643: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
    *(uint64_t*)0x7fff001fee20 = v3032;

    // 0x1425d7692: mov qword ptr [rdi + rcx], r9
    *(uint64_t*)0x7fff001fed50 = v3292;

    // 0x1425d76c3: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3017;

    // 0x1425d76d4: mov qword ptr [r9 + rdx], rcx
    *(uint64_t*)0x7fff001fed50 = v3273;

    // 0x1425d7784: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b6b2d7f887b20f0;

    // 0x1425d778b: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1425d77be: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3498;

    // 0x1425d77cf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xec4fa9948d070db5;

    // 0x1425d77d9: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3676;

    // 0x1425d781e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x924c621676885598;

    // 0x1425d7824: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1425d7837: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3453;

    // 0x1425d7856: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x1425d78ad: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3202;

    // 0x1425d78cf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3973;

    // 0x1425d78ea: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4006;

    // 0x1425d78fb: cmp r14, r8
    *(bytes<0>*)<sym> = 0x9401b5c09;

    // 0x1425d7901: cmp rax, r8
    *(bytes<0>*)<sym> = 0x5f;

    // 0x1425d793a: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t305;
    *(uint8_t*)0x7fff001fecb6 = t306;
    *(uint8_t*)0x7fff001fecb5 = t307;
    *(uint8_t*)0x7fff001fecb4 = t308;
    *(uint8_t*)0x7fff001fecb3 = t309;
    *(uint8_t*)0x7fff001fecb2 = t310;
    *(uint8_t*)0x7fff001fecb1 = t311;
    *(uint64_t*)0x7fff001fecb0 = v4139;

    // 0x1425d7949: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4160;

    // 0x1425d796d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x2;
    *(uint8_t*)0x7fff001fedde = 0xba;
    *(uint8_t*)0x7fff001feddd = 0x74;
    *(uint8_t*)0x7fff001feddc = 0x41;
    *(uint8_t*)0x7fff001feddb = 0xa5;
    *(uint8_t*)0x7fff001fedda = 0x26;
    *(uint8_t*)0x7fff001fedd9 = 0x91;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x1425d7974: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x79;
    *(uint8_t*)0x7fff001fece6 = 0xbb;
    *(uint8_t*)0x7fff001fece5 = 0x42;
    *(uint8_t*)0x7fff001fece4 = 0x43;
    *(uint8_t*)0x7fff001fece3 = 0x8e;
    *(uint8_t*)0x7fff001fece2 = 0x9b;
    *(uint8_t*)0x7fff001fece1 = 0xae;
    *(uint64_t*)0x7fff001fece0 = v4177;

    // 0x1425d79a2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xca;
    *(uint8_t*)0x7fff001fecae = 0x6d;
    *(uint8_t*)0x7fff001fecad = 0xdd;
    *(uint8_t*)0x7fff001fecac = 0x8d;
    *(uint8_t*)0x7fff001fecab = 0x8e;
    *(uint8_t*)0x7fff001fecaa = 0x7e;
    *(uint8_t*)0x7fff001feca9 = 0xb1;
    *(uint64_t*)0x7fff001feca8 = v4239;

    // 0x1425d79b6: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v4262;

    // 0x1425d79e0: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4306;

    // 0x1425d79eb: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4325;

    // 0x1425d79f5: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4344;

    // 0x1425d79fc: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v4363;

    // 0x1425d7a29: cmp r15, 0x50
    *(bytes<0>*)<sym> = 0x15c00493f7;

    // 0x1425d7a3a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x84;
    *(uint8_t*)0x7fff001fed76 = 0xf7;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0xd5;
    *(uint8_t*)0x7fff001fed73 = 0xc0;
    *(uint8_t*)0x7fff001fed72 = 0x4;
    *(uint8_t*)0x7fff001fed71 = 0x94;
    *(uint64_t*)0x7fff001fed70 = v4437;

    // 0x1425d7a81: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t312;
    *(uint8_t*)0x7fff001fecde = t313;
    *(uint8_t*)0x7fff001fecdd = t314;
    *(uint8_t*)0x7fff001fecdc = t315;
    *(uint8_t*)0x7fff001fecdb = t316;
    *(uint8_t*)0x7fff001fecda = t317;
    *(uint8_t*)0x7fff001fecd9 = t318;
    *(uint64_t*)0x7fff001fecd8 = v4539;

    // 0x1425d7a9d: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x38;

    // 0x1425d7acc: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x1;
    *(uint64_t*)0x7fff001fecc0 = v4648;

    // 0x1425d7af8: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x1a;
    *(uint8_t*)0x7fff001fecce = 0x62;
    *(uint8_t*)0x7fff001feccd = 0x35;
    *(uint8_t*)0x7fff001feccc = 0x72;
    *(uint8_t*)0x7fff001feccb = 0xd2;
    *(uint8_t*)0x7fff001fecca = 0xaa;
    *(uint8_t*)0x7fff001fecc9 = 0x60;
    *(uint64_t*)0x7fff001fecc8 = v4686;

    // 0x1425d7b0d: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xec;
    *(uint64_t*)0x7fff001fecd0 = v4722;

    // 0x1425d7b24: cmp rsi, r15
    *(bytes<0>*)<sym> = 0x30;

    // 0x1425d7b2a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x4;
    *(uint8_t*)0x7fff001fed0a = 0x27;
    *(uint8_t*)0x7fff001fed09 = 0xbe;
    *(uint64_t*)0x7fff001fed08 = v4760;

    // 0x1425d7b9d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x45;
    *(uint8_t*)0x7fff001fecee = 0xf2;
    *(uint8_t*)0x7fff001feced = 0x2c;
    *(uint8_t*)0x7fff001fecec = 0xfc;
    *(uint8_t*)0x7fff001feceb = 0x4f;
    *(uint8_t*)0x7fff001fecea = 0x37;
    *(uint8_t*)0x7fff001fece9 = 0x10;
    *(uint64_t*)0x7fff001fece8 = v4919;

    // 0x1425d7c00: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x23;
    *(uint8_t*)0x7fff001fecf1 = 0xc5;
    *(uint64_t*)0x7fff001fecf0 = v5021;

    // 0x1425d7d18: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5338;

    // 0x1425d7d27: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5367;

    // 0x1425d7dc8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xab;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0x77;
    *(uint64_t*)0x7fff001fed38 = v5548;

    // 0x1425d7dd2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t319;
    *(uint8_t*)0x7fff001fed06 = t320;
    *(uint8_t*)0x7fff001fed05 = t321;
    *(uint8_t*)0x7fff001fed04 = t322;
    *(uint8_t*)0x7fff001fed03 = t323;
    *(uint8_t*)0x7fff001fed02 = t324;
    *(uint8_t*)0x7fff001fed01 = t325;
    *(uint64_t*)0x7fff001fed00 = v5566;

    // 0x1425d7df3: cmp r9, rcx
    *(bytes<0>*)<sym> = t326;

    // 0x1425d7dfa: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t327;
    *(uint8_t*)0x7fff001fee2d = t327;

    // 0x1425d7e39: cmp r10, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x1425d7e3f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5692;

    // 0x1425d7e72: mov ebx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x1425d7e83: cmp r10, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x1425d7e89: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t331;
    *(uint32_t*)0x7fff001fed9c = t332;

    // 0x1425d7eeb: movzx eax, bl
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x1425d7eee: and eax, edx
    *(bytes<0>*)<sym> = t335;

    // 0x1425d7ef0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t336;
    *(uint8_t*)0x7fff001fed8e = t337;
    *(uint8_t*)0x7fff001fed8d = t338;
    *(uint8_t*)0x7fff001fed8c = t339;
    *(uint8_t*)0x7fff001fed8b = t340;
    *(uint8_t*)0x7fff001fed8a = t341;
    *(uint8_t*)0x7fff001fed89 = t342;
    *(uint64_t*)0x7fff001fed88 = v5908;

    // 0x1425d7f01: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5932;

    // 0x1425d7f29: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa7feb86d78d857f9;

    // 0x1425d7f2f: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1425d7f6d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf88a4d80914202fb;

    // 0x1425d7f73: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6064;

    // 0x1425d7fbc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8c04b2e3f5781e2f;

    // 0x1425d7fc4: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1425d7ff9: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xc5;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x17;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0xc2;
    *(uint8_t*)0x7fff001fed12 = 0x54;
    *(uint8_t*)0x7fff001fed11 = 0xb2;
    *(uint64_t*)0x7fff001fed10 = v6230;

    // 0x1425d8046: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x35;
    *(uint8_t*)0x7fff001fed1e = 0xbb;
    *(uint8_t*)0x7fff001fed1d = 0x31;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x5c;
    *(uint8_t*)0x7fff001fed1a = 0x37;
    *(uint8_t*)0x7fff001fed19 = 0x4f;
    *(uint64_t*)0x7fff001fed18 = v6327;

    // 0x1425d8052: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6347;

    // 0x1425d80cf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6501;

    // 0x1425d80ef: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6546;

    // 0x1425d8104: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd8e88783a07e1019;

    // 0x1425d810a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425d8148: cmp r10, rax
    *(bytes<0>*)<sym> = 0xccad30cd35e3e18a;

    // 0x1425d8151: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6661;

    // 0x1425d8199: cmp r10, rax
    *(bytes<0>*)<sym> = 0x414eb856d20b5e8;

    // 0x1425d81a2: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1425d81d4: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x21;
    *(uint8_t*)0x7fff001fed26 = 0x9;
    *(uint8_t*)0x7fff001fed25 = 0x61;
    *(uint8_t*)0x7fff001fed24 = 0x1b;
    *(uint8_t*)0x7fff001fed23 = 0xbe;
    *(uint8_t*)0x7fff001fed22 = 0x58;
    *(uint8_t*)0x7fff001fed21 = 0xe2;
    *(uint64_t*)0x7fff001fed20 = v6825;

    // 0x1425d8204: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6897;

    // 0x1425d820f: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t343;
    *(uint8_t*)0x7fff001fed4e = t344;
    *(uint8_t*)0x7fff001fed4d = t345;
    *(uint8_t*)0x7fff001fed4c = t346;
    *(uint8_t*)0x7fff001fed4b = t347;
    *(uint8_t*)0x7fff001fed4a = t348;
    *(uint8_t*)0x7fff001fed49 = t349;
    *(uint64_t*)0x7fff001fed48 = v6919;

    // 0x1425d821a: mov eax, r15d
    *(bytes<0>*)<sym> = t350;

    // 0x1425d821d: and eax, 0x75f977c
    *(bytes<0>*)<sym> = t351;

    // 0x1425d8222: add eax, eax
    *(bytes<0>*)<sym> = t352;

    // 0x1425d8229: lea r9d, [r15 + rsi]
    *(bytes<0>*)<sym> = t353;

    // 0x1425d8232: and r9d, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x1425d8235: neg eax
    *(bytes<0>*)<sym> = t355;

    // 0x1425d8237: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t356;

    // 0x1425d823b: add edx, 0xf5f977c
    *(bytes<0>*)<sym> = t357;

    // 0x1425d8241: and edx, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x1425d8251: and edi, 0x11faf5d
    *(bytes<0>*)<sym> = t359;

    // 0x1425d8259: cmp r9d, esi
    *(bytes<0>*)<sym> = t360;

    // 0x1425d8261: cmp edx, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x1425d8268: add r8d, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x1425d8271: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t363;

    // 0x1425d8278: and r10d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x1425d827b: sub eax, edi
    *(bytes<0>*)<sym> = t365;

    // 0x1425d827d: sub eax, esi
    *(bytes<0>*)<sym> = t366;

    // 0x1425d827f: and ecx, eax
    *(bytes<0>*)<sym> = t367;

    // 0x1425d8298: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t368;

    // 0x1425d82a6: cmp r10d, r11d
    *(bytes<0>*)<sym> = t369;

    // 0x1425d82b0: cmp ecx, r10d
    *(bytes<0>*)<sym> = t370;

    // 0x1425d82c0: add edi, esi
    *(bytes<0>*)<sym> = t371;

    // 0x1425d82e5: movzx eax, r8b
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1425d8376: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x38;
    *(uint8_t*)0x7fff001fedc2 = 0x7c;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint32_t*)0x7fff001fedc0 = 0x387cee00;

    // 0x1425d83f6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7572;

    // 0x1425d8431: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t374;
    *(uint8_t*)0x7fff001fedae = t375;
    *(uint8_t*)0x7fff001fedad = t376;
    *(uint8_t*)0x7fff001fedac = t377;
    *(uint8_t*)0x7fff001fedab = t378;
    *(uint8_t*)0x7fff001fedaa = t379;
    *(uint8_t*)0x7fff001feda9 = t380;
    *(uint64_t*)0x7fff001feda8 = v7670;

    // 0x1425d8442: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t381;
    *(uint8_t*)0x7fff001fedd6 = t382;
    *(uint8_t*)0x7fff001fedd5 = t383;
    *(uint8_t*)0x7fff001fedd4 = t384;
    *(uint8_t*)0x7fff001fedd3 = t340;
    *(uint8_t*)0x7fff001fedd2 = t341;
    *(uint8_t*)0x7fff001fedd1 = t342;
    *(uint64_t*)0x7fff001fedd0 = v7607;

    // 0x1425d8464: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t385;
    *(uint8_t*)0x7fff001fee06 = t386;
    *(uint8_t*)0x7fff001fee05 = t387;
    *(uint8_t*)0x7fff001fee04 = t388;
    *(uint8_t*)0x7fff001fee03 = t389;
    *(uint8_t*)0x7fff001fee02 = t390;
    *(uint8_t*)0x7fff001fee01 = t391;
    *(uint64_t*)0x7fff001fee00 = v7764;

    // 0x1425d84f2: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7532;

    // 0x1425d84fd: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v7942;

    // 0x1425d8568: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t392;
    *(uint8_t*)0x7fff001fedee = t393;
    *(uint8_t*)0x7fff001feded = t394;
    *(uint8_t*)0x7fff001fedec = t395;
    *(uint8_t*)0x7fff001fedeb = t396;
    *(uint8_t*)0x7fff001fedea = t397;
    *(uint8_t*)0x7fff001fede9 = t398;
    *(uint64_t*)0x7fff001fede8 = v8068;

    // 0x1425d85a7: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t332;

    // 0x1425d85b0: movzx eax, al
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x1425d85b7: and r10d, eax
    *(bytes<0>*)<sym> = t401;

    // 0x1425d8610: movups xmmword ptr [r9 + rdx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1425d8635: movups xmmword ptr [rdx + r9], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x1425d8668: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8259;

    // 0x1425d86c2: mov qword ptr [r15 + r10], r13
    *(uint8_t*)0x7fff001fed57 = 0x1a;
    *(uint8_t*)0x7fff001fed56 = 0x62;
    *(uint8_t*)0x7fff001fed55 = 0x35;
    *(uint8_t*)0x7fff001fed54 = 0x72;
    *(uint64_t*)0x7fff001fed50 = v8449;

    // 0x1425d8725: mov qword ptr [r15 + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v8571;

    // 0x1425d8764: mov dword ptr [r10 + r8], r15d
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0x7c;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint32_t*)0x7fff001fed50 = 0x387cee00;

    // 0x1425d8781: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t402;
    *(uint8_t*)0x7fff001fee1e = t403;
    *(uint8_t*)0x7fff001fee1d = t404;
    *(uint8_t*)0x7fff001fee1c = t405;
    *(uint8_t*)0x7fff001fee1b = t406;
    *(uint8_t*)0x7fff001fee1a = t407;
    *(uint8_t*)0x7fff001fee19 = t408;
    *(uint64_t*)0x7fff001fee18 = v8661;

    // 0x1425d878c: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v8661;

    // 0x1425d878f: mov qword ptr [r8 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v7534;

    // 0x1425d87a3: mov qword ptr [r8 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v8716;

    // 0x1425d87b1: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t423;
    *(uint8_t*)0x7fff001feece = t424;
    *(uint8_t*)0x7fff001feecd = t425;
    *(uint8_t*)0x7fff001feecc = t426;
    *(uint8_t*)0x7fff001feecb = t427;
    *(uint8_t*)0x7fff001feeca = t428;
    *(uint8_t*)0x7fff001feec9 = t429;
    *(uint64_t*)0x7fff001feec8 = v8745;

    // 0x1425d87c2: mov qword ptr [r8 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8774;

    // 0x1425d87d3: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v8803;

    // 0x1425d87da: mov qword ptr [r8 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8795;

    // 0x1425d87e1: mov qword ptr [r8 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8787;

    // 0x1425d884c: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t437;
    *(uint8_t*)0x7fff001fefb6 = t438;
    *(uint8_t*)0x7fff001fefb5 = t439;
    *(uint8_t*)0x7fff001fefb4 = t440;
    *(uint8_t*)0x7fff001fefb3 = t441;
    *(uint8_t*)0x7fff001fefb2 = t442;
    *(uint8_t*)0x7fff001fefb1 = t443;
    *(uint64_t*)0x7fff001fefb0 = v8946;

    // 0x1425d8910: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t444;
    *(uint8_t*)0x7fff001fefde = t445;
    *(uint8_t*)0x7fff001fefdd = t446;
    *(uint8_t*)0x7fff001fefdc = t447;
    *(uint8_t*)0x7fff001fefdb = t448;
    *(uint8_t*)0x7fff001fefda = t449;
    *(uint8_t*)0x7fff001fefd9 = t450;
    *(uint64_t*)0x7fff001fefd8 = v9141;

    // 0x1425d893d: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9184;

    // 0x140403e20: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x140403e25;

    // 0x140403e2d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x140403e31;

    // 0x14023c551: push r15
    *(uint8_t*)0x7fff001feff7 = t451;
    *(uint8_t*)0x7fff001feff6 = t452;
    *(uint8_t*)0x7fff001feff5 = t453;
    *(uint8_t*)0x7fff001feff4 = t454;
    *(uint8_t*)0x7fff001feff3 = t455;
    *(uint8_t*)0x7fff001feff2 = t456;
    *(uint8_t*)0x7fff001feff1 = t457;
    *(uint64_t*)0x7fff001feff0 = v9395;

    // 0x14023c553: push r14
    *(uint8_t*)0x7fff001fefef = t458;
    *(uint8_t*)0x7fff001fefee = t459;
    *(uint8_t*)0x7fff001fefed = t460;
    *(uint8_t*)0x7fff001fefec = t461;
    *(uint8_t*)0x7fff001fefeb = t462;
    *(uint8_t*)0x7fff001fefea = t463;
    *(uint8_t*)0x7fff001fefe9 = t464;
    *(uint64_t*)0x7fff001fefe8 = v9371;

    // 0x14023c555: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9369;

    // 0x14023c557: push rsi
    *(uint8_t*)0x7fff001fefdf = t465;
    *(uint8_t*)0x7fff001fefde = t466;
    *(uint8_t*)0x7fff001fefdd = t467;
    *(uint8_t*)0x7fff001fefdc = t468;
    *(uint8_t*)0x7fff001fefdb = t469;
    *(uint8_t*)0x7fff001fefda = t470;
    *(uint8_t*)0x7fff001fefd9 = t471;
    *(uint64_t*)0x7fff001fefd8 = v9379;

    // 0x14023c558: push rdi
    *(uint8_t*)0x7fff001fefd7 = t472;
    *(uint8_t*)0x7fff001fefd6 = t473;
    *(uint8_t*)0x7fff001fefd5 = t474;
    *(uint8_t*)0x7fff001fefd4 = t475;
    *(uint8_t*)0x7fff001fefd3 = t476;
    *(uint8_t*)0x7fff001fefd2 = t477;
    *(uint8_t*)0x7fff001fefd1 = t478;
    *(uint64_t*)0x7fff001fefd0 = v9411;

    // 0x14023c559: push rbp
    *(uint8_t*)0x7fff001fefcf = t479;
    *(uint8_t*)0x7fff001fefce = t480;
    *(uint8_t*)0x7fff001fefcd = t481;
    *(uint8_t*)0x7fff001fefcc = t482;
    *(uint8_t*)0x7fff001fefcb = t483;
    *(uint8_t*)0x7fff001fefca = t484;
    *(uint8_t*)0x7fff001fefc9 = t485;
    *(uint64_t*)0x7fff001fefc8 = v9401;

    // 0x14023c55a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t486;
    *(uint8_t*)0x7fff001fefc6 = t487;
    *(uint8_t*)0x7fff001fefc5 = t488;
    *(uint8_t*)0x7fff001fefc4 = t489;
    *(uint8_t*)0x7fff001fefc3 = t490;
    *(uint8_t*)0x7fff001fefc2 = t491;
    *(uint8_t*)0x7fff001fefc1 = t492;
    *(uint64_t*)0x7fff001fefc0 = v9409;

    // 0x14023c55f: mov ebp, edx
    *(bytes<0>*)<sym> = t493;

    // 0x14023c561: mov ebx, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x14023c5e7: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x23;
    *(uint8_t*)0x7fff001fef99 = 0xc5;
    *(uint64_t*)0x7fff001fef98 = 0x14023c5e9;

    // 0x7964cb7b977cdf5a: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t495;
    *(uint8_t*)0x7964cb7b977cdf5a = t495;

    // 0x7964cb7b977cdf5c: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t496;
    *(uint8_t*)0x7964cb7b977cdf5a = t496;

    // 0x7964cb7b977cdf5e: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t497;
    *(uint8_t*)0x7964cb7b977cdf5a = t497;

    // 0x7964cb7b977cdf60: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t498;
    *(uint8_t*)0x7964cb7b977cdf5a = t498;

    // 0x7964cb7b977cdf62: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t499;
    *(uint8_t*)0x7964cb7b977cdf5a = t499;

    // 0x7964cb7b977cdf64: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t500;
    *(uint8_t*)0x7964cb7b977cdf5a = t500;

    // 0x7964cb7b977cdf66: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t501;
    *(uint8_t*)0x7964cb7b977cdf5a = t501;

    // 0x7964cb7b977cdf68: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t502;
    *(uint8_t*)0x7964cb7b977cdf5a = t502;

    // 0x7964cb7b977cdf6a: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t503;
    *(uint8_t*)0x7964cb7b977cdf5a = t503;

    // 0x7964cb7b977cdf6c: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t504;
    *(uint8_t*)0x7964cb7b977cdf5a = t504;

    // 0x7964cb7b977cdf6e: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t505;
    *(uint8_t*)0x7964cb7b977cdf5a = t505;

    // 0x7964cb7b977cdf70: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t506;
    *(uint8_t*)0x7964cb7b977cdf5a = t506;

    // 0x7964cb7b977cdf72: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t507;
    *(uint8_t*)0x7964cb7b977cdf5a = t507;

    // 0x7964cb7b977cdf74: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t508;
    *(uint8_t*)0x7964cb7b977cdf5a = t508;

    // 0x7964cb7b977cdf76: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t509;
    *(uint8_t*)0x7964cb7b977cdf5a = t509;

    // 0x7964cb7b977cdf78: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t510;
    *(uint8_t*)0x7964cb7b977cdf5a = t510;

    // 0x7964cb7b977cdf7a: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t511;
    *(uint8_t*)0x7964cb7b977cdf5a = t511;

    // 0x7964cb7b977cdf7c: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t512;
    *(uint8_t*)0x7964cb7b977cdf5a = t512;

    // 0x7964cb7b977cdf7e: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t513;
    *(uint8_t*)0x7964cb7b977cdf5a = t513;

    // 0x7964cb7b977cdf80: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t514;
    *(uint8_t*)0x7964cb7b977cdf5a = t514;

    // 0x7964cb7b977cdf82: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t515;
    *(uint8_t*)0x7964cb7b977cdf5a = t515;

    // 0x7964cb7b977cdf84: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t516;
    *(uint8_t*)0x7964cb7b977cdf5a = t516;

    // 0x7964cb7b977cdf86: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t517;
    *(uint8_t*)0x7964cb7b977cdf5a = t517;

    // 0x7964cb7b977cdf88: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t518;
    *(uint8_t*)0x7964cb7b977cdf5a = t518;

    // 0x7964cb7b977cdf8a: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t519;
    *(uint8_t*)0x7964cb7b977cdf5a = t519;

    // 0x7964cb7b977cdf8c: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t520;
    *(uint8_t*)0x7964cb7b977cdf5a = t520;

    // 0x7964cb7b977cdf8e: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t521;
    *(uint8_t*)0x7964cb7b977cdf5a = t521;

    // 0x7964cb7b977cdf90: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t522;
    *(uint8_t*)0x7964cb7b977cdf5a = t522;

    // 0x7964cb7b977cdf92: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t523;
    *(uint8_t*)0x7964cb7b977cdf5a = t523;

    // 0x7964cb7b977cdf94: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t524;
    *(uint8_t*)0x7964cb7b977cdf5a = t524;

    // 0x7964cb7b977cdf96: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t525;
    *(uint8_t*)0x7964cb7b977cdf5a = t525;

    // 0x7964cb7b977cdf98: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t526;
    *(uint8_t*)0x7964cb7b977cdf5a = t526;

    // 0x7964cb7b977cdf9a: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t527;
    *(uint8_t*)0x7964cb7b977cdf5a = t527;

    // 0x7964cb7b977cdf9c: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t528;
    *(uint8_t*)0x7964cb7b977cdf5a = t528;

    // 0x7964cb7b977cdf9e: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t529;
    *(uint8_t*)0x7964cb7b977cdf5a = t529;

    // 0x7964cb7b977cdfa0: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t530;
    *(uint8_t*)0x7964cb7b977cdf5a = t530;

    // 0x7964cb7b977cdfa2: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t531;
    *(uint8_t*)0x7964cb7b977cdf5a = t531;

    // 0x7964cb7b977cdfa4: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t532;
    *(uint8_t*)0x7964cb7b977cdf5a = t532;

    // 0x7964cb7b977cdfa6: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t533;
    *(uint8_t*)0x7964cb7b977cdf5a = t533;

    // 0x7964cb7b977cdfa8: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t534;
    *(uint8_t*)0x7964cb7b977cdf5a = t534;

    // 0x7964cb7b977cdfaa: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t535;
    *(uint8_t*)0x7964cb7b977cdf5a = t535;

    // 0x7964cb7b977cdfac: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t536;
    *(uint8_t*)0x7964cb7b977cdf5a = t536;

    // 0x7964cb7b977cdfae: add byte ptr [rax], al
    *(uint8_t*)0x7964cb7b977cdf5a = t537;
    *(uint8_t*)0x7964cb7b977cdf5a = t537;
```
