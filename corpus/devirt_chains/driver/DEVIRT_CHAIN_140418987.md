# Devirtualized pseudocode — chain driver_140418987

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140418987` |
| seed | `0xbedb20ca30bce8cb` |
| insns_emulated | `4000` |
| expected_insns | `2064` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2546c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1922 |
| raw mem_writes | 5856 |
| stmts after lifting | 7778 |
| constant-only writes before fold | 6014 |
| constant-only writes after fold  | 6014 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 5287 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2546e
```

## CSE common sub-expressions

```
    t1 = (v4362 ^ v4360)
    t2 = (v4366 * v4360)
    t3 = (v4377 >> 0x3c)
    t4 = (v4386 >> 0x20)
    t5 = (v4388 >> (zext<64>(extract<7:0>(v4379)) & 0x3f))
    t6 = (v4395 ^ v4373)
    t7 = (v4402 * v4360)
    t8 = (v4415 ^ v4413)
    t9 = (v4417 * v4413)
   t10 = (v4428 >> 0x3c)
   t11 = (v4437 >> 0x20)
   t12 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
   t13 = (v4446 ^ v4424)
   t14 = (v4453 * v4413)
   t15 = (v4409 ^ v4460)
   t16 = (v4473 ^ v4471)
   t17 = (v4486 * v4471)
   t18 = (v4497 >> 0x3c)
   t19 = (v4506 >> 0x20)
   t20 = (v4508 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t21 = (v4522 ^ v4464)
   t22 = (v4515 ^ v4493)
   t23 = (v4531 * v4471)
   t24 = (v4538 ^ v4460)
   t25 = (v4562 ^ v4542)
   t26 = (v4564 | v4524)
   t27 = concat(extract<63:8>(v4609), ((v4614 == 1) ? 0x1 : 0x0))
   t28 = (v4620 ^ v4618)
   t29 = (v4622 * v4618)
   t30 = (v4633 >> 0x3c)
   t31 = (v4642 >> 0x20)
   t32 = (v4644 >> (zext<64>(extract<7:0>(v4635)) & 0x3f))
   t33 = (v4651 ^ v4629)
   t34 = (v4658 * v4618)
   t35 = concat(extract<63:8>(v4609), 0x0)
   t36 = (v4665 ^ v4549)
   t37 = concat(0x0, ((v4691 == 1) ? 0x1 : 0x0))
   t38 = (v5224 + v5071)
   t39 = (v5959 ^ v5957)
   t40 = (v5961 * v5957)
   t41 = (v5972 >> 0x3c)
   t42 = (v5981 >> 0x20)
   t43 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
   t44 = (v5990 ^ v5968)
   t45 = (v5997 * v5957)
   t46 = (v6004 ^ v4460)
   t47 = (v6090 + v6082)
   t48 = (v6335 * v5084)
   t49 = zext<?>(v6341)
   t50 = zext<?>(v6346)
   t51 = zext<?>(v6354)
   t52 = zext<?>(v6357)
   t53 = zext<?>(v6366)
   t54 = zext<?>(v6373)
   t55 = zext<?>(v6382)
   t56 = zext<?>(v6389)
   t57 = zext<?>(v6397)
   t58 = zext<?>(v6407)
   t59 = (v6427 - v6319)
   t60 = (v6457 + v6319)
   t61 = zext<?>(v6491)
   t62 = zext<?>(v6496)
   t63 = zext<?>(v6504)
   t64 = zext<?>(v6512)
   t65 = zext<?>(v6520)
   t66 = zext<?>(v6537)
   t67 = zext<?>(v6545)
   t68 = (v6555 >> 0x1a)
   t69 = (v6564 >> 0x1a)
   t70 = zext<?>(v6573)
   t71 = zext<?>(v6576)
   t72 = zext<?>(v6584)
   t73 = zext<?>(v6589)
   t74 = concat(0x0, (((~(v6606) & ~(v6610)) == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, (((~(v6623) & ~(v6627)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6631)
   t77 = zext<?>(v6641)
   t78 = zext<?>(v6652)
   t79 = zext<?>(v6663)
   t80 = zext<?>(v6678)
   t81 = zext<?>(v6687)
   t82 = zext<?>(v6698)
   t83 = concat(0x0, (((~(v6722) & ~(v6726)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v6738)
   t85 = zext<?>(v6760)
   t86 = zext<?>(v6768)
   t87 = zext<?>(v6782)
   t88 = zext<?>(v6790)
   t89 = zext<?>(v6795)
   t90 = concat(0x0, (((~(v6812) & ~(v6816)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6820)
   t92 = zext<?>(v6829)
   t93 = zext<?>(v6838)
   t94 = (v6830 << 0x1a)
   t95 = (v6546 | v6846)
   t96 = (v6860 >> 0x34)
   t97 = (v6880 >> 0x34)
   t98 = zext<?>(v6889)
   t99 = zext<?>(v6892)
  t100 = concat(0x0, (((~(v6911) & ~(v6915)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6919)
  t102 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6944)
  t104 = zext<?>(v6952)
  t105 = concat(0x0, ((v6973 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v6977)
  t107 = concat(0x0, (((~(v6996) & ~(v7000)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v7004)
  t109 = concat(0x0, (((~(v7021) & ~(v7025)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v7029)
  t111 = zext<?>(v7032)
  t112 = zext<?>(v7041)
  t113 = concat(0x0, ((v7062 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7066)
  t115 = zext<?>(v7074)
  t116 = concat(0x0, (((~(v7091) & ~(v7095)) == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((v7111 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v7115)
  t119 = zext<?>(v7123)
  t120 = zext<?>(v7131)
  t121 = zext<?>(v7140)
  t122 = zext<?>(v7149)
  t123 = zext<?>(v7158)
  t124 = zext<?>(v7167)
  t125 = zext<?>(v7176)
  t126 = (v6853 & v7185)
  t127 = (v7177 << 0x34)
  t128 = (v7187 - v7201)
  t129 = (v7203 + v7194)
  t130 = (v7464 * v7438)
  t131 = -(v7438)
  t132 = (v7646 + v7640)
  t133 = (v7741 + v7733)
  t134 = zext<?>(v7818)
  t135 = zext<?>(v7826)
  t136 = (v7827 - v7835)
  t137 = (v7932 - v7934)
  t138 = (v7990 + v7982)
  t139 = (v7982 + v6385)
  t140 = (v8000 - v8175)
  t141 = (v8210 - v8212)
  t142 = (v8222 + v8212)
  t143 = (v8187 + v7973)
  t144 = (v8253 + v8245)
  t145 = (v8339 + v6008)
  t146 = (v8415 + v8407)
  t147 = (v8690 * v8653)
  t148 = (v8709 + v8651)
  t149 = (v8783 - v8721)
  t150 = (v9213 * v9198)
  t151 = (v9226 ^ v9224)
  t152 = (v9230 * v9224)
  t153 = (v9241 >> 0x3c)
  t154 = (v9250 >> 0x20)
  t155 = (v9252 >> (zext<64>(extract<7:0>(v9243)) & 0x3f))
  t156 = (v9259 ^ v9237)
  t157 = (v9275 ^ v9273)
  t158 = (v9277 * v9273)
  t159 = (v9288 >> 0x3c)
  t160 = (v9297 >> 0x20)
  t161 = (v9299 >> (zext<64>(extract<7:0>(v9290)) & 0x3f))
  t162 = (v9266 * v9224)
  t163 = (v9306 ^ v9284)
  t164 = (v9317 * v9273)
  t165 = (v9313 ^ v9324)
  t166 = (v9337 ^ v9335)
  t167 = (v9350 * v9335)
  t168 = (v9361 >> 0x3c)
  t169 = (v9370 >> 0x20)
  t170 = (v9372 >> (zext<64>(extract<7:0>(v9363)) & 0x3f))
  t171 = (v9386 ^ v9328)
  t172 = (v9379 ^ v9357)
  t173 = (v9395 * v9335)
  t174 = (v9402 ^ v9324)
  t175 = (v9424 ^ v9406)
  t176 = (v9426 | v9388)
  t177 = (v9442 ^ v9440)
  t178 = (v9444 * v9440)
  t179 = (v9455 >> 0x3c)
  t180 = (v9464 >> 0x20)
  t181 = (v9466 >> (zext<64>(extract<7:0>(v9457)) & 0x3f))
  t182 = (v9473 ^ v9451)
  t183 = (v9480 * v9440)
  t184 = (v9487 ^ v9324)
  t185 = (v9498 ^ v9491)
  t186 = (v9500 | v9433)
  t187 = concat(0x0, ((v9526 == 1) ? 0x1 : 0x0))
  t188 = (v9579 ^ v9575)
  t189 = (v9581 * v9575)
  t190 = (v9592 >> 0x3c)
  t191 = (v9601 >> 0x20)
  t192 = (v9603 >> (zext<64>(extract<7:0>(v9594)) & 0x3f))
  t193 = (v9610 ^ v9588)
  t194 = (v9617 * v9575)
  t195 = (v9630 ^ v9628)
  t196 = (v9632 * v9628)
  t197 = (v9643 >> 0x3c)
  t198 = (v9652 >> 0x20)
  t199 = (v9654 >> (zext<64>(extract<7:0>(v9645)) & 0x3f))
  t200 = (v9661 ^ v9639)
  t201 = (v9668 * v9628)
  t202 = (v9624 ^ v9675)
  t203 = (v9686 ^ v9679)
  t204 = (v9697 ^ v9695)
  t205 = (v9710 * v9695)
  t206 = (v9721 >> 0x3c)
  t207 = (v9730 >> 0x20)
  t208 = (v9732 >> (zext<64>(extract<7:0>(v9723)) & 0x3f))
  t209 = (v9739 ^ v9717)
  t210 = (v9746 * v9695)
  t211 = (v9753 ^ v9675)
  t212 = (v9764 ^ v9757)
  t213 = (v9766 | v9688)
  t214 = concat(extract<63:8>(v9833), ((v9838 == 1) ? 0x1 : 0x0))
  t215 = (v9844 ^ v9842)
  t216 = (v9846 * v9842)
  t217 = (v9857 >> 0x3c)
  t218 = (v9866 >> 0x20)
  t219 = (v9868 >> (zext<64>(extract<7:0>(v9859)) & 0x3f))
  t220 = (v9875 ^ v9853)
  t221 = (v9882 * v9842)
  t222 = concat(extract<63:8>(v9833), 0x0)
  t223 = (v9889 ^ v9675)
  t224 = concat(0x0, ((v9915 == 1) ? 0x1 : 0x0))
  t225 = (v11109 ^ v11107)
  t226 = (v11111 * v11107)
  t227 = (v11122 >> 0x3c)
  t228 = (v11131 >> 0x20)
  t229 = (v11133 >> (zext<64>(extract<7:0>(v11124)) & 0x3f))
  t230 = (v11140 ^ v11118)
  t231 = (v11147 * v11107)
  t232 = (v11154 ^ v9324)
  t233 = (v11212 + v11204)
  t234 = (v11230 ^ v11228)
  t235 = (v11232 * v11228)
  t236 = (v11243 >> 0x3c)
  t237 = (v11252 >> 0x20)
  t238 = (v11254 >> (zext<64>(extract<7:0>(v11245)) & 0x3f))
  t239 = (v11261 ^ v11239)
  t240 = (v11276 * v11228)
  t241 = (v11283 ^ v9675)
  t242 = (v11324 + v11316)
  t243 = zext<?>(v11588)
  t244 = zext<?>(v11593)
  t245 = zext<?>(v11601)
  t246 = zext<?>(v11610)
  t247 = zext<?>(v11617)
  t248 = (v11626 >> 0x1e)
  t249 = zext<?>(v11644)
  t250 = zext<?>(v11729)
  t251 = zext<?>(v11732)
  t252 = zext<?>(v11740)
  t253 = zext<?>(v11748)
  t254 = (v11765 >> 0x1f)
  t255 = zext<?>(v11776)
  t256 = zext<?>(v11779)
  t257 = zext<?>(v11787)
  t258 = concat(0x0, (((~(v11805) & ~(v11809)) == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((~(v11822) & ~(v11826)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v11830)
  t261 = zext<?>(v11841)
  t262 = zext<?>(v11849)
  t263 = zext<?>(v11858)
  t264 = zext<?>(v11869)
  t265 = (v11859 << 0x1f)
  t266 = (v11877 | v11749)
  t267 = (v11767 >> 0x3d)
  t268 = zext<?>(v11911)
  t269 = (v11919 >> 0x3e)
  t270 = concat(0xb4c57a2d5f1234, (((~(v11939) & ~(v11943)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v11947)
  t272 = concat(extract<63:8>(v11948), ((v11961 == 1) ? 0x1 : 0x0))
  t273 = concat(0x0, ((((~(v11805) & ~(v11809)) == 1) ? 0x1 : 0x0) & ((v11961 == 1) ? 0x1 : 0x0)))
  t274 = concat(0x0, (((((~(v11805) & ~(v11809)) == 1) ? 0x1 : 0x0) & ((v11961 == 1) ? 0x1 : 0x0)) | (((~(v11939) & ~(v11943)) == 1) ? 0x1 : 0x0)))
  t275 = concat(0xb4c57a2d5f1234, (((~(v11981) & ~(v11985)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v11989)
  t277 = zext<?>(v11998)
  t278 = concat(extract<63:8>(v11999), ((v12012 == 1) ? 0x1 : 0x0))
  t279 = concat(0x0, ((((~(v11822) & ~(v11826)) == 1) ? 0x1 : 0x0) & ((v12012 == 1) ? 0x1 : 0x0)))
  t280 = concat(0x0, (((((~(v11822) & ~(v11826)) == 1) ? 0x1 : 0x0) & ((v12012 == 1) ? 0x1 : 0x0)) | (((~(v11981) & ~(v11985)) == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, ((((((~(v11822) & ~(v11826)) == 1) ? 0x1 : 0x0) & ((v12012 == 1) ? 0x1 : 0x0)) | (((~(v11981) & ~(v11985)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11911)))
  t282 = concat(0x0, (0x2 + extract<7:0>(v11921)))
  t283 = concat(0x0, ((0x2 + extract<7:0>(v11921)) + (((((~(v11805) & ~(v11809)) == 1) ? 0x1 : 0x0) & ((v11961 == 1) ? 0x1 : 0x0)) | (((~(v11939) & ~(v11943)) == 1) ? 0x1 : 0x0))))
  t284 = concat(0x0, (((0x2 + extract<7:0>(v11921)) + (((((~(v11805) & ~(v11809)) == 1) ? 0x1 : 0x0) & ((v11961 == 1) ? 0x1 : 0x0)) | (((~(v11939) & ~(v11943)) == 1) ? 0x1 : 0x0))) - ((((((~(v11822) & ~(v11826)) == 1) ? 0x1 : 0x0) & ((v12012 == 1) ? 0x1 : 0x0)) | (((~(v11981) & ~(v11985)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11911))))
  t285 = (v12062 & v11884)
  t286 = zext<?>(v12072)
  t287 = (v12073 << 0x3e)
  t288 = (v12064 + v12075)
  t289 = (v12218 - v11902)
  t290 = (v11902 * v12406)
  t291 = (v13065 - v13063)
  t292 = concat(0x7fff001fee, ((v9526 == 0) ? 0x1 : 0x0))
  t293 = concat(0x7fff001fee, (((v9526 == 0) ? 0x1 : 0x0) | 0x1))
  t294 = concat(0x7fff001fee, ((((v9526 == 0) ? 0x1 : 0x0) | 0x1) & 0x77))
  t295 = zext<?>(v13137)
  t296 = (v13147 * v13140)
  t297 = (v13153 + v13149)
  t298 = (v13155 * v13163)
  t299 = (v13799 * v13797)
  t300 = (v13805 >> 0x20)
  t301 = (v13814 >> 0x3c)
  t302 = (v13807 >> (zext<64>(extract<7:0>(v13816)) & 0x3f))
  t303 = (v13823 ^ v13801)
  t304 = (v13832 * v13797)
  t305 = (v13839 ^ v13793)
  t306 = (v13864 * v13843)
  t307 = -(v13866)
  t308 = (v13882 * v13843)
  t309 = (v13888 ^ v13793)
  t310 = (v13890 ^ v13884)
  t311 = (v13904 * v13843)
  t312 = (v13910 - v13906)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v2403)
  t377 = extract<55:48>(v2403)
  t378 = extract<47:40>(v2403)
  t379 = extract<39:32>(v2403)
  t380 = extract<31:24>(v2403)
  t381 = extract<23:16>(v2403)
  t382 = extract<15:8>(v2403)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v4364)
  t398 = extract<55:48>(v4364)
  t399 = extract<47:40>(v4364)
  t400 = extract<39:32>(v4364)
  t401 = extract<31:24>(v4364)
  t402 = extract<23:16>(v4364)
  t403 = extract<15:8>(v4364)
  t404 = extract<63:56>(v4460)
  t405 = extract<55:48>(v4460)
  t406 = extract<47:40>(v4460)
  t407 = extract<39:32>(v4460)
  t408 = extract<31:24>(v4460)
  t409 = extract<23:16>(v4460)
  t410 = extract<15:8>(v4460)
  t411 = (v4676 - v4683)
  t412 = extract<63:56>(v4950)
  t413 = extract<55:48>(v4950)
  t414 = extract<47:40>(v4950)
  t415 = extract<39:32>(v4950)
  t416 = extract<31:24>(v4950)
  t417 = extract<23:16>(v4950)
  t418 = extract<15:8>(v4950)
  t419 = extract<63:56>(v4993)
  t420 = extract<55:48>(v4993)
  t421 = extract<47:40>(v4993)
  t422 = extract<39:32>(v4993)
  t423 = extract<31:24>(v4993)
  t424 = extract<23:16>(v4993)
  t425 = extract<15:8>(v4993)
  t426 = extract<63:56>(v5006)
  t427 = extract<55:48>(v5006)
  t428 = extract<47:40>(v5006)
  t429 = extract<39:32>(v5006)
  t430 = extract<31:24>(v5006)
  t431 = extract<23:16>(v5006)
  t432 = extract<15:8>(v5006)
  t433 = extract<63:56>(v5019)
  t434 = extract<55:48>(v5019)
  t435 = extract<47:40>(v5019)
  t436 = extract<39:32>(v5019)
  t437 = extract<31:24>(v5019)
  t438 = extract<23:16>(v5019)
  t439 = extract<15:8>(v5019)
  t440 = extract<63:56>(v5045)
  t441 = extract<55:48>(v5045)
  t442 = extract<47:40>(v5045)
  t443 = extract<39:32>(v5045)
  t444 = extract<31:24>(v5045)
  t445 = extract<23:16>(v5045)
  t446 = extract<15:8>(v5045)
  t447 = extract<63:56>(v5058)
  t448 = extract<55:48>(v5058)
  t449 = extract<47:40>(v5058)
  t450 = extract<39:32>(v5058)
  t451 = extract<31:24>(v5058)
  t452 = extract<23:16>(v5058)
  t453 = extract<15:8>(v5058)
  t454 = extract<63:56>(v5071)
  t455 = extract<55:48>(v5071)
  t456 = extract<47:40>(v5071)
  t457 = extract<39:32>(v5071)
  t458 = extract<31:24>(v5071)
  t459 = extract<23:16>(v5071)
  t460 = extract<15:8>(v5071)
  t461 = extract<63:56>(v5084)
  t462 = extract<55:48>(v5084)
  t463 = extract<47:40>(v5084)
  t464 = extract<39:32>(v5084)
  t465 = extract<31:24>(v5084)
  t466 = extract<23:16>(v5084)
  t467 = extract<15:8>(v5084)
  t468 = extract<63:56>(v6008)
  t469 = extract<55:48>(v6008)
  t470 = extract<47:40>(v6008)
  t471 = extract<39:32>(v6008)
  t472 = extract<31:24>(v6008)
  t473 = extract<23:16>(v6008)
  t474 = extract<15:8>(v6008)
  t475 = extract<31:0>(v6337)
  t476 = (v6341 | extract<31:0>(v6344))
  t477 = extract<31:0>((v6344 + (v6337 * 0x2)))
  t478 = (v6354 - v6346)
  t479 = extract<31:0>((v6337 + v6344))
  t480 = (v6366 - v6346)
  t481 = extract<31:0>((0x1 + v6337))
  t482 = (v6373 & v6382)
  t483 = (v6357 + 0x1)
  t484 = (v6397 - v6389)
  t485 = extract<63:56>(v6461)
  t486 = extract<55:48>(v6461)
  t487 = extract<47:40>(v6461)
  t488 = extract<39:32>(v6461)
  t489 = extract<31:24>(v6461)
  t490 = extract<23:16>(v6461)
  t491 = extract<15:8>(v6461)
  t492 = extract<63:56>(v6385)
  t493 = extract<55:48>(v6385)
  t494 = extract<47:40>(v6385)
  t495 = extract<39:32>(v6385)
  t496 = extract<31:24>(v6385)
  t497 = extract<23:16>(v6385)
  t498 = extract<15:8>(v6385)
  t499 = extract<31:0>(v6385)
  t500 = (v6491 & 0x3ffffff)
  t501 = (v6366 & 0x3ffffff)
  t502 = (v6373 & 0x3ffffff)
  t503 = (v6382 & 0x3ffffff)
  t504 = extract<31:24>(v6520)
  t505 = extract<23:16>(v6520)
  t506 = extract<15:8>(v6520)
  t507 = (v6397 & 0x3ffffff)
  t508 = (v6407 & 0x3ffffff)
  t509 = extract<31:0>(v6566)
  t510 = (v6573 & 0x3ffffff)
  t511 = (v6584 | extract<31:0>(v6557))
  t512 = (v6496 - v6504)
  t513 = (v6512 - v6504)
  t514 = extract<31:0>(v6629)
  t515 = (extract<31:0>(v6566) + extract<31:0>(v6557))
  t516 = (v6641 + extract<31:0>(v6612))
  t517 = (v6652 & 0x3ffffff)
  t518 = extract<31:24>(v6663)
  t519 = extract<23:16>(v6663)
  t520 = extract<15:8>(v6663)
  t521 = (v6652 - v6589)
  t522 = (v6678 - v6631)
  t523 = (v6687 & 0x3ffffff)
  t524 = extract<31:24>(v6698)
  t525 = extract<23:16>(v6698)
  t526 = extract<15:8>(v6698)
  t527 = (v6512 - v6537)
  t528 = (v6520 - v6496)
  t529 = (extract<31:0>(v6650) + zext<?>(v6732))
  t530 = extract<63:56>(v6739)
  t531 = extract<55:48>(v6739)
  t532 = extract<47:40>(v6739)
  t533 = extract<39:32>(v6739)
  t534 = extract<31:24>(v6738)
  t535 = extract<23:16>(v6738)
  t536 = extract<15:8>(v6738)
  t537 = (v6738 & 0x3f)
  t538 = extract<31:0>((v6761 + v6728))
  t539 = extract<63:56>(v6769)
  t540 = extract<55:48>(v6769)
  t541 = extract<47:40>(v6769)
  t542 = extract<39:32>(v6769)
  t543 = extract<31:24>((v6761 + v6728))
  t544 = extract<23:16>((v6761 + v6728))
  t545 = extract<15:8>((v6761 + v6728))
  t546 = (v6760 & v6687)
  t547 = extract<31:0>((v6769 + v6688))
  t548 = (v6790 & 0x3ffffff)
  t549 = (v6545 - v6537)
  t550 = (v6782 + extract<31:0>(v6818))
  t551 = (v6790 - v6820)
  t552 = (0x3ffffff & v6829)
  t553 = extract<63:56>(v6862)
  t554 = extract<55:48>(v6862)
  t555 = extract<47:40>(v6862)
  t556 = extract<39:32>(v6862)
  t557 = extract<31:24>(v6862)
  t558 = extract<23:16>(v6862)
  t559 = extract<15:8>(v6862)
  t560 = extract<31:0>(v6882)
  t561 = (v6889 | extract<31:0>(v6862))
  t562 = (v6576 - v6663)
  t563 = (extract<31:0>(v6557) + extract<31:0>(v6612))
  t564 = (v6919 & 0x3ffffff)
  t565 = (extract<31:0>(v6942) & extract<31:0>(v6612))
  t566 = (v6944 | extract<31:0>(v6917))
  t567 = (extract<31:0>(v6975) & extract<31:0>(v6728))
  t568 = (v6698 - v6795)
  t569 = (extract<31:0>(v7002) | v6977)
  t570 = (v6698 - v6663)
  t571 = (v6589 + v7029)
  t572 = -(v7032)
  t573 = (v7041 & 0x3ffffff)
  t574 = (extract<31:0>(v7064) & v7029)
  t575 = (v7066 | extract<31:0>(v7027))
  t576 = (v6838 - v6795)
  t577 = (extract<31:0>(v7113) & extract<31:0>(v6818))
  t578 = (v7115 | extract<31:0>(v7097))
  t579 = (v7074 + v6892)
  t580 = (v7131 + v7123)
  t581 = (extract<31:0>(v6882) + extract<31:0>(v6862))
  t582 = (v7149 + v6952)
  t583 = (v7158 + v7004)
  t584 = (v7167 - v7140)
  t585 = extract<63:56>(v7223)
  t586 = extract<55:48>(v7223)
  t587 = extract<47:40>(v7223)
  t588 = extract<39:32>(v7223)
  t589 = extract<31:24>(v7223)
  t590 = extract<23:16>(v7223)
  t591 = extract<15:8>(v7223)
  t592 = extract<63:56>(v7352)
  t593 = extract<55:48>(v7352)
  t594 = extract<47:40>(v7352)
  t595 = extract<39:32>(v7352)
  t596 = extract<31:24>(v7352)
  t597 = extract<23:16>(v7352)
  t598 = extract<15:8>(v7352)
  t599 = extract<63:56>(v7795)
  t600 = extract<55:48>(v7795)
  t601 = extract<47:40>(v7795)
  t602 = extract<39:32>(v7795)
  t603 = extract<31:24>(v7795)
  t604 = extract<23:16>(v7795)
  t605 = extract<15:8>(v7795)
  t606 = (v6738 << 0x1a)
  t607 = (v7818 + v6520)
  t608 = extract<63:56>(v7849)
  t609 = extract<55:48>(v7849)
  t610 = extract<47:40>(v7849)
  t611 = extract<39:32>(v7849)
  t612 = extract<31:24>(v7849)
  t613 = extract<23:16>(v7849)
  t614 = extract<15:8>(v7849)
  t615 = extract<63:56>(v7948)
  t616 = extract<55:48>(v7948)
  t617 = extract<47:40>(v7948)
  t618 = extract<39:32>(v7948)
  t619 = extract<31:24>(v7948)
  t620 = extract<23:16>(v7948)
  t621 = extract<15:8>(v7948)
  t622 = extract<63:56>(v8226)
  t623 = extract<55:48>(v8226)
  t624 = extract<47:40>(v8226)
  t625 = extract<39:32>(v8226)
  t626 = extract<31:24>(v8226)
  t627 = extract<23:16>(v8226)
  t628 = extract<15:8>(v8226)
  t629 = extract<63:56>(v8263)
  t630 = extract<55:48>(v8263)
  t631 = extract<47:40>(v8263)
  t632 = extract<39:32>(v8263)
  t633 = extract<31:24>(v8263)
  t634 = extract<23:16>(v8263)
  t635 = extract<15:8>(v8263)
  t636 = extract<63:56>(v8624)
  t637 = extract<55:48>(v8624)
  t638 = extract<47:40>(v8624)
  t639 = extract<39:32>(v8624)
  t640 = extract<31:24>(v8624)
  t641 = extract<23:16>(v8624)
  t642 = extract<15:8>(v8624)
  t643 = extract<63:56>(v8653)
  t644 = extract<55:48>(v8653)
  t645 = extract<47:40>(v8653)
  t646 = extract<39:32>(v8653)
  t647 = extract<31:24>(v8653)
  t648 = extract<23:16>(v8653)
  t649 = extract<15:8>(v8653)
  t650 = extract<63:56>(v8713)
  t651 = extract<55:48>(v8713)
  t652 = extract<47:40>(v8713)
  t653 = extract<39:32>(v8713)
  t654 = extract<31:24>(v8713)
  t655 = extract<23:16>(v8713)
  t656 = extract<15:8>(v8713)
  t657 = extract<63:56>(v9198)
  t658 = extract<55:48>(v9198)
  t659 = extract<47:40>(v9198)
  t660 = extract<39:32>(v9198)
  t661 = extract<31:24>(v9198)
  t662 = extract<23:16>(v9198)
  t663 = extract<15:8>(v9198)
  t664 = extract<63:56>(v9228)
  t665 = extract<55:48>(v9228)
  t666 = extract<47:40>(v9228)
  t667 = extract<39:32>(v9228)
  t668 = extract<31:24>(v9228)
  t669 = extract<23:16>(v9228)
  t670 = extract<15:8>(v9228)
  t671 = extract<63:56>(v9324)
  t672 = extract<55:48>(v9324)
  t673 = extract<47:40>(v9324)
  t674 = extract<39:32>(v9324)
  t675 = extract<31:24>(v9324)
  t676 = extract<23:16>(v9324)
  t677 = extract<15:8>(v9324)
  t678 = ((v9526 == 0) ? 0x1 : 0x0)
  t679 = extract<63:56>(v9577)
  t680 = extract<55:48>(v9577)
  t681 = extract<47:40>(v9577)
  t682 = extract<39:32>(v9577)
  t683 = extract<31:24>(v9577)
  t684 = extract<23:16>(v9577)
  t685 = extract<15:8>(v9577)
  t686 = (v9900 - v9907)
  t687 = extract<63:56>(v10436)
  t688 = extract<55:48>(v10436)
  t689 = extract<47:40>(v10436)
  t690 = extract<39:32>(v10436)
  t691 = extract<31:24>(v10436)
  t692 = extract<23:16>(v10436)
  t693 = extract<15:8>(v10436)
  t694 = extract<63:56>(v10449)
  t695 = extract<55:48>(v10449)
  t696 = extract<47:40>(v10449)
  t697 = extract<39:32>(v10449)
  t698 = extract<31:24>(v10449)
  t699 = extract<23:16>(v10449)
  t700 = extract<15:8>(v10449)
  t701 = extract<63:56>(v10475)
  t702 = extract<55:48>(v10475)
  t703 = extract<47:40>(v10475)
  t704 = extract<39:32>(v10475)
  t705 = extract<31:24>(v10475)
  t706 = extract<23:16>(v10475)
  t707 = extract<15:8>(v10475)
  t708 = extract<63:56>(v10492)
  t709 = extract<55:48>(v10492)
  t710 = extract<47:40>(v10492)
  t711 = extract<39:32>(v10492)
  t712 = extract<31:24>(v10492)
  t713 = extract<23:16>(v10492)
  t714 = extract<15:8>(v10492)
  t715 = extract<63:56>(v10505)
  t716 = extract<55:48>(v10505)
  t717 = extract<47:40>(v10505)
  t718 = extract<39:32>(v10505)
  t719 = extract<31:24>(v10505)
  t720 = extract<23:16>(v10505)
  t721 = extract<15:8>(v10505)
  t722 = extract<63:56>(v10531)
  t723 = extract<55:48>(v10531)
  t724 = extract<47:40>(v10531)
  t725 = extract<39:32>(v10531)
  t726 = extract<31:24>(v10531)
  t727 = extract<23:16>(v10531)
  t728 = extract<15:8>(v10531)
  t729 = extract<31:0>(v11586)
  t730 = (v11588 & 0x5f123400)
  t731 = (v11593 + v11593)
  t732 = extract<31:0>((v11586 + v11591))
  t733 = (v11610 - v11601)
  t734 = (0xd315e8b5 & extract<31:0>(v11628))
  t735 = extract<63:56>(v11667)
  t736 = extract<55:48>(v11667)
  t737 = extract<47:40>(v11667)
  t738 = extract<39:32>(v11667)
  t739 = extract<31:24>(v11667)
  t740 = extract<23:16>(v11667)
  t741 = extract<15:8>(v11667)
  t742 = extract<31:0>(v11613)
  t743 = (v11729 & 0x7fffffff)
  t744 = (v11610 & 0x7fffffff)
  t745 = (v11617 & 0x7fffffff)
  t746 = extract<31:0>(v11769)
  t747 = (v11776 & 0x7fffffff)
  t748 = (extract<31:0>(v11769) + 0x698af45a)
  t749 = (v11732 - v11740)
  t750 = (v11748 - v11740)
  t751 = (v11787 + extract<31:0>(v11811))
  t752 = (v11830 & 0x7fffffff)
  t753 = (v11830 - v11644)
  t754 = (v11849 - extract<31:0>(v11828))
  t755 = (v11858 & 0x7fffffff)
  t756 = (extract<31:0>(v11904) & 0x5)
  t757 = (v11779 - v11841)
  t758 = (0x698af45a + extract<31:0>(v11811))
  t759 = (v11947 & 0x7fffffff)
  t760 = (v11869 - v11841)
  t761 = (v11644 + extract<31:0>(v11828))
  t762 = -(v11989)
  t763 = (v11998 & 0x7fffffff)
  t764 = (((0x2 + extract<7:0>(v11921)) + (((((~(v11805) & ~(v11809)) == 1) ? 0x1 : 0x0) & ((v11961 == 1) ? 0x1 : 0x0)) | (((~(v11939) & ~(v11943)) == 1) ? 0x1 : 0x0))) - ((((((~(v11822) & ~(v11826)) == 1) ? 0x1 : 0x0) & ((v12012 == 1) ? 0x1 : 0x0)) | (((~(v11981) & ~(v11985)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11911)))
  t765 = zext<?>(v12071)
  t766 = extract<63:56>(v12265)
  t767 = extract<55:48>(v12265)
  t768 = extract<47:40>(v12265)
  t769 = extract<39:32>(v12265)
  t770 = extract<31:24>(v12265)
  t771 = extract<23:16>(v12265)
  t772 = extract<15:8>(v12265)
  t773 = extract<63:56>(v12450)
  t774 = extract<55:48>(v12450)
  t775 = extract<47:40>(v12450)
  t776 = extract<39:32>(v12450)
  t777 = extract<31:24>(v12450)
  t778 = extract<23:16>(v12450)
  t779 = extract<15:8>(v12450)
  t780 = extract<63:56>(v12545)
  t781 = extract<55:48>(v12545)
  t782 = extract<47:40>(v12545)
  t783 = extract<39:32>(v12545)
  t784 = extract<31:24>(v12545)
  t785 = extract<23:16>(v12545)
  t786 = extract<15:8>(v12545)
  t787 = extract<63:56>(v13079)
  t788 = extract<55:48>(v13079)
  t789 = extract<47:40>(v13079)
  t790 = extract<39:32>(v13079)
  t791 = extract<31:24>(v13079)
  t792 = extract<23:16>(v13079)
  t793 = extract<15:8>(v13079)
  t794 = ((((v9526 == 0) ? 0x1 : 0x0) | 0x1) & 0x77)
  t795 = zext<?>(v13136)
  t796 = extract<63:56>(v13165)
  t797 = extract<55:48>(v13165)
  t798 = extract<47:40>(v13165)
  t799 = extract<39:32>(v13165)
  t800 = extract<31:24>(v13165)
  t801 = extract<23:16>(v13165)
  t802 = extract<15:8>(v13165)
  t803 = extract<63:56>(v13671)
  t804 = extract<55:48>(v13671)
  t805 = extract<47:40>(v13671)
  t806 = extract<39:32>(v13671)
  t807 = extract<31:24>(v13671)
  t808 = extract<23:16>(v13671)
  t809 = extract<15:8>(v13671)
  t810 = extract<63:56>(v13679)
  t811 = extract<55:48>(v13679)
  t812 = extract<47:40>(v13679)
  t813 = extract<39:32>(v13679)
  t814 = extract<31:24>(v13679)
  t815 = extract<23:16>(v13679)
  t816 = extract<15:8>(v13679)
  t817 = extract<63:56>(v13711)
  t818 = extract<55:48>(v13711)
  t819 = extract<47:40>(v13711)
  t820 = extract<39:32>(v13711)
  t821 = extract<31:24>(v13711)
  t822 = extract<23:16>(v13711)
  t823 = extract<15:8>(v13711)
  t824 = extract<63:56>(v13709)
  t825 = extract<55:48>(v13709)
  t826 = extract<47:40>(v13709)
  t827 = extract<39:32>(v13709)
  t828 = extract<31:24>(v13709)
  t829 = extract<23:16>(v13709)
  t830 = extract<15:8>(v13709)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f89fc4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d8f22a: mov rbp, rsp
    rbp = v2770;

    // 0x141d8f234: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141d8f23c: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141d8f244: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141d8f26b: mov rsi, rdx
    rsi = v2824;

    // 0x141d8f295: mov rdx, rcx
    rdx = v2796;

    // 0x141d8f2a7: or rax, rsi
    rax = v2883;

    // 0x141d8f2cc: imul rsi, rax
    rsi = v2945;

    // 0x141d8f2ff: mov rdi, rdx
    rdi = v2879;

    // 0x141d8f313: mov rdx, r8
    rdx = v2794;

    // 0x141d8f316: mov rsi, r8
    rsi = v2794;

    // 0x141d8f319: xor rsi, rax
    rsi = v3046;

    // 0x141d8f320: mov rcx, rsi
    rcx = v3059;

    // 0x141d8f327: mov r11, rsi
    r11 = v3059;

    // 0x141d8f33b: mov r9, rdx
    r9 = v3048;

    // 0x141d8f33e: xor r9, r8
    r9 = v3088;

    // 0x141d8f345: mov rcx, r9
    rcx = v3099;

    // 0x141d8f34c: mov r10, r9
    r10 = v3099;

    // 0x141d8f37e: mov r8, rdx
    r8 = v3048;

    // 0x141d8f381: xor r8, rax
    r8 = v3166;

    // 0x141d8f388: mov rcx, r8
    rcx = v3177;

    // 0x141d8f38f: mov r9, r8
    r9 = v3177;

    // 0x141d8f3b9: or rcx, rsi
    rcx = v3159;

    // 0x141d8f3c9: mov r8, rdx
    r8 = v3048;

    // 0x141d8f3cc: xor r8, rsi
    r8 = v3260;

    // 0x141d8f3d3: mov rcx, r8
    rcx = v3271;

    // 0x141d8f3da: mov r9, r8
    r9 = v3271;

    // 0x141d8f3e1: shr r9, cl
    r9 = v3286;

    // 0x141d8f413: mov rsi, rdx
    rsi = v3048;

    // 0x141d8f416: mov r8, rdx
    r8 = v3048;

    // 0x141d8f419: xor r8, rax
    r8 = v3350;

    // 0x141d8f420: mov rcx, r8
    rcx = v3363;

    // 0x141d8f427: mov rdx, r8
    rdx = v3363;

    // 0x141d8f43e: mov r9, rsi
    r9 = v3352;

    // 0x141d8f441: xor r9, r8
    r9 = v3399;

    // 0x141d8f448: mov rcx, r9
    rcx = v3410;

    // 0x141d8f44f: mov r11, r9
    r11 = v3410;

    // 0x141d8f48e: mov r8, rsi
    r8 = v3352;

    // 0x141d8f498: xor r8, rax
    r8 = v3501;

    // 0x141d8f49f: mov rcx, r8
    rcx = v3523;

    // 0x141d8f4a6: mov r11, r8
    r11 = v3523;

    // 0x141d8f4e0: mov r8, rsi
    r8 = v3352;

    // 0x141d8f4e3: xor r8, rax
    r8 = v3610;

    // 0x141d8f4ea: mov rcx, r8
    rcx = v3621;

    // 0x141d8f4f1: mov r11, r8
    r11 = v3621;

    // 0x141d8f533: mov r14, rbx
    r14 = v3718;

    // 0x141d8f53d: mov rcx, r14
    rcx = v3731;

    // 0x141d8f544: mov rdx, r14
    rdx = v3731;

    // 0x141d8f558: mov r11, r12
    r11 = v2673;

    // 0x141d8f562: mov r12, rbx
    r12 = v3718;

    // 0x141d8f56c: mov rcx, r12
    rcx = v3784;

    // 0x141d8f573: mov r13, r12
    r13 = v3784;

    // 0x141d8f5a5: mov r15, rbx
    r15 = v3718;

    // 0x141d8f5af: mov rcx, r15
    rcx = v3862;

    // 0x141d8f5b6: mov r12, r15
    r12 = v3862;

    // 0x141d8f5e5: mov r12, rbx
    r12 = v3718;

    // 0x141d8f5ef: mov rcx, r12
    rcx = v3940;

    // 0x141d8f5f6: mov r13, r12
    r13 = v3940;

    // 0x141d8f61a: mov rax, rdi
    rax = v3031;

    // 0x141d8f61f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3033;

    // 0x141d8f63c: mov r8, rbx
    r8 = v3718;

    // 0x141d8f646: mov rcx, r8
    rcx = v4054;

    // 0x141d8f64d: mov r14, r8
    r14 = v4054;

    // 0x141d8f664: mov r13, rbx
    r13 = v3718;

    // 0x141d8f66e: mov rcx, r13
    rcx = v4101;

    // 0x141d8f675: mov r8, r13
    r8 = v4101;

    // 0x141d8f697: mov r12, rbx
    r12 = v3718;

    // 0x141d8f6a1: mov rcx, r12
    rcx = v4163;

    // 0x141d8f6a8: mov r13, r12
    r13 = v4163;

    // 0x141d8f6af: shr r13, cl
    r13 = v4178;

    // 0x141d8f6e3: mov r12, rbx
    r12 = v3718;

    // 0x141d8f6ed: mov rcx, r12
    rcx = v4246;

    // 0x141d8f6f4: mov r13, r12
    r13 = v4246;

    // 0x141d8f71e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2856;

    // 0x141d8f739: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x141d8f74a: mov r13, rcx
    r13 = v4358;

    // 0x141d8f74d: mov rsi, rcx
    rsi = v4358;

    // 0x141d8f750: xor r13, r15
    r13 = t1;

    // 0x141d8f753: imul r13, r15
    r13 = t2;

    // 0x141d8f757: mov rcx, r13
    rcx = v4373;

    // 0x141d8f75a: shr rcx, 0x3c
    rcx = t3;

    // 0x141d8f75e: mov r12, r13
    r12 = v4373;

    // 0x141d8f761: shr r12, 0x20
    r12 = t4;

    // 0x141d8f765: shr r12, cl
    r12 = t5;

    // 0x141d8f768: xor r12, r13
    r12 = t6;

    // 0x141d8f76b: imul r12, r15
    r12 = t7;

    // 0x141d8f779: mov r15, rsi
    r15 = v4364;

    // 0x141d8f77c: xor r15, r13
    r15 = t8;

    // 0x141d8f77f: imul r15, r13
    r15 = t9;

    // 0x141d8f783: mov rcx, r15
    rcx = v4424;

    // 0x141d8f786: shr rcx, 0x3c
    rcx = t10;

    // 0x141d8f78a: mov rdi, r15
    rdi = v4424;

    // 0x141d8f78d: shr rdi, 0x20
    rdi = t11;

    // 0x141d8f791: shr rdi, cl
    rdi = t12;

    // 0x141d8f794: xor rdi, r15
    rdi = t13;

    // 0x141d8f797: imul rdi, r13
    rdi = t14;

    // 0x141d8f79b: xor r12, rdi
    r12 = t15;

    // 0x141d8f7a8: mov r14, rsi
    r14 = v4364;

    // 0x141d8f7b2: xor r14, r15
    r14 = t16;

    // 0x141d8f7b5: imul r14, r15
    r14 = t17;

    // 0x141d8f7b9: mov rcx, r14
    rcx = v4493;

    // 0x141d8f7bc: shr rcx, 0x3c
    rcx = t18;

    // 0x141d8f7c0: mov r13, r14
    r13 = v4493;

    // 0x141d8f7c3: shr r13, 0x20
    r13 = t19;

    // 0x141d8f7c7: shr r13, cl
    r13 = t20;

    // 0x141d8f7d4: xor rcx, r12
    rcx = t21;

    // 0x141d8f7d7: xor r13, r14
    r13 = t22;

    // 0x141d8f7da: imul r13, r15
    r13 = t23;

    // 0x141d8f7de: xor r13, rdi
    r13 = t24;

    // 0x141d8f7e1: mov r11, rdi
    r11 = v4460;

    // 0x141d8f7f5: xor r14, r13
    r14 = t25;

    // 0x141d8f7f8: mov rdi, r10
    rdi = v4356;

    // 0x141d8f80a: mov rax, qword ptr [rbp - 0x50]
    rax = v2824;

    // 0x141d8f811: or r14, rcx
    r14 = t26;

    // 0x141d8f814: sete r14b
    r14 = t27;

    // 0x141d8f822: mov r10, rsi
    r10 = v4364;

    // 0x141d8f825: xor r10, r15
    r10 = t28;

    // 0x141d8f828: imul r10, r15
    r10 = t29;

    // 0x141d8f82c: mov rcx, r10
    rcx = v4629;

    // 0x141d8f82f: shr rcx, 0x3c
    rcx = t30;

    // 0x141d8f833: mov r13, r10
    r13 = v4629;

    // 0x141d8f836: shr r13, 0x20
    r13 = t31;

    // 0x141d8f83a: shr r13, cl
    r13 = t32;

    // 0x141d8f83d: xor r13, r10
    r13 = t33;

    // 0x141d8f840: imul r13, r15
    r13 = t34;

    // 0x141d8f844: and r14b, al
    r14 = t35;

    // 0x141d8f847: xor r13, r11
    r13 = t36;

    // 0x141d8f85d: sete r10b
    r10 = t37;

    // 0x141d8f86f: mov rax, qword ptr [rbp - 8]
    rax = v3705;

    // 0x141d8f877: or r9, rax
    r9 = v3608;

    // 0x141d8f87e: mov rdx, rax
    rdx = v4733;

    // 0x141d8f881: mov r8, rax
    r8 = v4733;

    // 0x141d8f88b: or rdx, qword ptr [rbp - 0x38]
    rdx = v4009;

    // 0x141d8f893: or rdx, rax
    rdx = v4757;

    // 0x141d8f89d: mov rcx, rax
    rcx = v4757;

    // 0x141d8f8a7: or rdi, qword ptr [rbp - 0xb0]
    rdi = v4302;

    // 0x141d8f8ae: or r9, rdx
    r9 = v4726;

    // 0x141d8f8b1: or r9, r10
    r9 = v4797;

    // 0x141d8f8b4: or r9, rdi
    r9 = v4804;

    // 0x141d8f8c8: imul rax, r9
    rax = v4829;

    // 0x141d8f8d9: mov r9, rdx
    r9 = v4837;

    // 0x141d8f8dc: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3031;

    // 0x141d8f8f5: mov rax, qword ptr [rbp - 0x20]
    rax = v3001;

    // 0x141d8f8f9: or rax, rdx
    rax = v4873;

    // 0x141d8f8fc: or rax, r8
    rax = v4875;

    // 0x141d8f8ff: or rax, rdi
    rax = v4882;

    // 0x141d8f909: or rcx, r10
    rcx = v4699;

    // 0x141d8f913: or rax, rcx
    rax = v4889;

    // 0x141d8f920: imul rcx, rax
    rcx = v4932;

    // 0x141d8f931: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x141d8f938: imul r9, qword ptr [rax + 0x50]
    r9 = v2054;

    // 0x141d8f953: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141d8f95a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141d8f962: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141d8f96a: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x141d8f978: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x141d8f986: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141d8f994: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141d8f9a2: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x141d8f9b0: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141d8f9c8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2965;

    // 0x141d8f9cc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3352;

    // 0x141d8f9f1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2916;

    // 0x141d8fa11: mov r15, qword ptr [rbp - 0x80]
    r15 = v2792;

    // 0x141d8fa28: imul r10, qword ptr [rbp - 0x58]
    r10 = v5178;

    // 0x141d8fa2d: add rax, rdi
    rax = v5116;

    // 0x141d8fa46: add rcx, rdx
    rcx = t38;

    // 0x141d8fa49: sub rcx, rdi
    rcx = v5232;

    // 0x141d8fa4c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2856;

    // 0x141d8fa54: sub rcx, r9
    rcx = v5240;

    // 0x141d8fa5a: add rax, r9
    rax = v5262;

    // 0x141d8fa5d: mov r14, qword ptr [rbp - 0x50]
    r14 = v2824;

    // 0x141d8fa65: add rax, rcx
    rax = v5270;

    // 0x141d8fa68: mov r10, rsi
    r10 = v5101;

    // 0x141d8fa7f: mov rdx, rbx
    rdx = v3718;

    // 0x141d8fa82: mov rsi, rbx
    rsi = v3718;

    // 0x141d8fa9f: mov rcx, rsi
    rcx = v5324;

    // 0x141d8fac0: or rdx, rcx
    rdx = v5417;

    // 0x141d8fafc: sub rcx, rdi
    rcx = v5487;

    // 0x141d8fb03: add rdi, rdx
    rdi = v5424;

    // 0x141d8fb06: add rcx, rdi
    rcx = v5507;

    // 0x141d8fb17: mov r9, qword ptr [rbp - 0x20]
    r9 = v3001;

    // 0x141d8fb1b: or r9, r11
    r9 = v5536;

    // 0x141d8fb2b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2916;

    // 0x141d8fb3f: imul rdi, r9
    rdi = v5566;

    // 0x141d8fb50: mov r9, r10
    r9 = v5292;

    // 0x141d8fb53: mov r14, r10
    r14 = v5292;

    // 0x141d8fb56: xor r9, r8
    r9 = v5586;

    // 0x141d8fb5d: mov rcx, r9
    rcx = v5599;

    // 0x141d8fb64: mov r10, r9
    r10 = v5599;

    // 0x141d8fb9e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3590;

    // 0x141d8fbb7: mov r9, rsi
    r9 = v5324;

    // 0x141d8fbba: mov r15, rsi
    r15 = v5324;

    // 0x141d8fbc4: mov rcx, r9
    rcx = v5723;

    // 0x141d8fbcb: mov r10, r9
    r10 = v5723;

    // 0x141d8fbd5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3692;

    // 0x141d8fbf8: sub rdi, rdx
    rdi = v5794;

    // 0x141d8fc00: add rdi, rdx
    rdi = v5790;

    // 0x141d8fc03: sub r10, rdi
    r10 = v5783;

    // 0x141d8fc1d: mov r9, r14
    r9 = v5590;

    // 0x141d8fc20: xor r9, r8
    r9 = v5834;

    // 0x141d8fc27: mov rcx, r9
    rcx = v5845;

    // 0x141d8fc2e: mov r10, r9
    r10 = v5845;

    // 0x141d8fc40: add rdx, rdi
    rdx = v5808;

    // 0x141d8fc5f: sub rdi, rdx
    rdi = v5915;

    // 0x141d8fc6a: mov rcx, r10
    rcx = v5897;

    // 0x141d8fc6d: sub rcx, rdx
    rcx = v5929;

    // 0x141d8fc70: sub rcx, rdi
    rcx = v5931;

    // 0x141d8fc8a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4364;

    // 0x141d8fc91: xor rsi, r9
    rsi = t39;

    // 0x141d8fc94: imul rsi, r9
    rsi = t40;

    // 0x141d8fc98: mov rcx, rsi
    rcx = v5968;

    // 0x141d8fc9b: shr rcx, 0x3c
    rcx = t41;

    // 0x141d8fc9f: mov r10, rsi
    r10 = v5968;

    // 0x141d8fca2: shr r10, 0x20
    r10 = t42;

    // 0x141d8fca6: shr r10, cl
    r10 = t43;

    // 0x141d8fca9: xor r10, rsi
    r10 = t44;

    // 0x141d8fcac: imul r10, r9
    r10 = t45;

    // 0x141d8fcb0: xor r10, qword ptr [rbp - 0x110]
    r10 = t46;

    // 0x141d8fcbb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4580;

    // 0x141d8fcca: add rcx, rdx
    rcx = v5878;

    // 0x141d8fccd: mov rsi, r10
    rsi = v6008;

    // 0x141d8fcd0: sub rsi, rdx
    rsi = v6042;

    // 0x141d8fcd3: sub rsi, rdi
    rsi = v6044;

    // 0x141d8fcd6: sub rsi, r8
    rsi = v6052;

    // 0x141d8fce3: sub rdx, rcx
    rdx = v6068;

    // 0x141d8fcee: sub rsi, rdx
    rsi = v6060;

    // 0x141d8fcfb: add rdi, rsi
    rdi = t47;

    // 0x141d8fcfe: add rcx, qword ptr [rbp - 0x10]
    rcx = v4980;

    // 0x141d8fd02: add rcx, rdx
    rcx = v6100;

    // 0x141d8fd1a: add rdx, rdi
    rdx = v6118;

    // 0x141d8fd32: mov rsi, r15
    rsi = v5714;

    // 0x141d8fd3e: mov rdx, rcx
    rdx = v6179;

    // 0x141d8fd4e: mov rdi, r15
    rdi = v5714;

    // 0x141d8fd5a: mov r10, r15
    r10 = v5714;

    // 0x141d8fd61: mov rsi, r15
    rsi = v5714;

    // 0x141d8fda0: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2883;

    // 0x141d8fda7: or rdi, qword ptr [rbp - 0x128]
    rdi = v6326;

    // 0x141d8fdb8: imul rsi, qword ptr [rbp - 0x100]
    rsi = t48;

    // 0x141d8fdc0: mov eax, esi
    rax = t49;

    // 0x141d8fdc2: mov r8, qword ptr [rbp - 8]
    r8 = v5006;

    // 0x141d8fdc6: or eax, r8d
    rax = t50;

    // 0x141d8fdc9: lea ecx, [r8 + rsi*2]
    rcx = t51;

    // 0x141d8fdcd: sub ecx, eax
    rcx = t52;

    // 0x141d8fdcf: lea edx, [rsi + r8]
    rdx = t53;

    // 0x141d8fdd3: mov r13, r8
    r13 = v6344;

    // 0x141d8fdd6: mov r8d, edx
    r8 = t53;

    // 0x141d8fdd9: sub edx, eax
    rdx = t54;

    // 0x141d8fddb: lea r14d, [rsi + 1]
    r14 = t55;

    // 0x141d8fddf: mov rbx, rsi
    rbx = v6337;

    // 0x141d8fde2: mov esi, edx
    rsi = t54;

    // 0x141d8fde4: and edx, r14d
    rdx = t56;

    // 0x141d8fde7: inc ecx
    rcx = t57;

    // 0x141d8fde9: mov eax, ecx
    rax = t57;

    // 0x141d8fdeb: sub ecx, edx
    rcx = t58;

    // 0x141d8fdf1: mov r11, qword ptr [rbp - 0x28]
    r11 = v4993;

    // 0x141d8fdf5: sub r11, r10
    r11 = t59;

    // 0x141d8fdf8: mov rdx, rdi
    rdx = v6328;

    // 0x141d8fdfb: or rdx, r9
    rdx = v6437;

    // 0x141d8fe05: imul r11, rdx
    r11 = v6429;

    // 0x141d8fe09: add r11, r10
    r11 = t60;

    // 0x141d8fe14: mov r9d, ebx
    r9 = t61;

    // 0x141d8fe1c: and r9d, edx
    r9 = t62;

    // 0x141d8fe1f: and r8d, edx
    r8 = t63;

    // 0x141d8fe22: and esi, edx
    rsi = t64;

    // 0x141d8fe24: and r14d, edx
    r14 = t65;

    // 0x141d8fe27: mov r12d, r14d
    r12 = t65;

    // 0x141d8fe31: and eax, edx
    rax = t66;

    // 0x141d8fe33: and ecx, edx
    rcx = t67;

    // 0x141d8fe3b: mov rdi, r13
    rdi = v6369;

    // 0x141d8fe3e: shr rdi, 0x1a
    rdi = t68;

    // 0x141d8fe42: mov r11, rbx
    r11 = v6385;

    // 0x141d8fe45: shr r11, 0x1a
    r11 = t69;

    // 0x141d8fe49: mov r13d, r11d
    r13 = t70;

    // 0x141d8fe4c: and r13d, r15d
    r13 = t71;

    // 0x141d8fe4f: mov r10d, r11d
    r10 = t72;

    // 0x141d8fe52: mov r14, r11
    r14 = v6566;

    // 0x141d8fe55: or r10d, edi
    r10 = t73;

    // 0x141d8fe5d: seta bl
    rbx = t74;

    // 0x141d8fe65: seta dl
    rdx = t75;

    // 0x141d8fe68: mov r8d, edx
    r8 = t76;

    // 0x141d8fe6e: add r11d, edi
    r11 = t77;

    // 0x141d8fe71: mov rdx, r14
    rdx = v6587;

    // 0x141d8fe74: add r11d, ebx
    r11 = t78;

    // 0x141d8fe77: mov r14d, r11d
    r14 = t78;

    // 0x141d8fe7a: and r14d, r15d
    r14 = t79;

    // 0x141d8fe81: sub r11d, r10d
    r11 = t80;

    // 0x141d8fe84: sub r11d, r8d
    r11 = t81;

    // 0x141d8fe87: mov r8d, r11d
    r8 = t81;

    // 0x141d8fe8a: and r8d, r15d
    r8 = t82;

    // 0x141d8fe96: seta r14b
    r14 = t83;

    // 0x141d8fe9d: adc edx, 0
    rdx = t84;

    // 0x141d8fea7: mov esi, edx
    rsi = t84;

    // 0x141d8fea9: and esi, 0x3f
    rsi = t85;

    // 0x141d8feac: lea edx, [rsi + r14]
    rdx = t86;

    // 0x141d8feb4: and esi, r11d
    rsi = t87;

    // 0x141d8feb7: lea r12d, [rdx + r11]
    r12 = t88;

    // 0x141d8febb: mov r9d, r12d
    r9 = t88;

    // 0x141d8febe: and r9d, r15d
    r9 = t89;

    // 0x141d8fec6: seta r11b
    r11 = t90;

    // 0x141d8feca: add esi, r11d
    rsi = t91;

    // 0x141d8fecd: sub r12d, esi
    r12 = t92;

    // 0x141d8fed0: and r15d, r12d
    r15 = t93;

    // 0x141d8fed3: shl r12, 0x1a
    r12 = t94;

    // 0x141d8fed7: or rcx, r12
    rcx = t95;

    // 0x141d8feda: mov rdx, qword ptr [rbp - 8]
    rdx = v5006;

    // 0x141d8fede: shr rdx, 0x34
    rdx = t96;

    // 0x141d8fee6: mov rax, qword ptr [rbp - 0x18]
    rax = v6385;

    // 0x141d8feea: shr rax, 0x34
    rax = t97;

    // 0x141d8feee: mov r12d, eax
    r12 = t98;

    // 0x141d8fef1: or r12d, edx
    r12 = t99;

    // 0x141d8fef6: mov r8d, dword ptr [rbp - 0x70]
    r8 = t79;

    // 0x141d8fefd: seta dl
    rdx = t100;

    // 0x141d8ff00: add edi, ebx
    rdi = t101;

    // 0x141d8ff0b: sete r13b
    r13 = t102;

    // 0x141d8ff0f: and r13d, ebx
    r13 = t103;

    // 0x141d8ff12: or r13d, edx
    r13 = t104;

    // 0x141d8ff1b: sete dil
    rdi = t105;

    // 0x141d8ff1f: and edi, r14d
    rdi = t106;

    // 0x141d8ff24: mov ebx, dword ptr [rbp - 0x78]
    rbx = t82;

    // 0x141d8ff2a: seta dl
    rdx = t107;

    // 0x141d8ff2d: or edx, edi
    rdx = t108;

    // 0x141d8ff34: seta dil
    rdi = t109;

    // 0x141d8ff38: mov r8d, dword ptr [rbp - 0x80]
    r8 = t110;

    // 0x141d8ff3c: add r10d, r8d
    r10 = t111;

    // 0x141d8ff3f: neg r10d
    r10 = t112;

    // 0x141d8ff4b: sete bl
    rbx = t113;

    // 0x141d8ff4e: and ebx, r8d
    rbx = t114;

    // 0x141d8ff51: or ebx, edi
    rbx = t115;

    // 0x141d8ff58: seta dil
    rdi = t116;

    // 0x141d8ff61: sete r8b
    r8 = t117;

    // 0x141d8ff65: and r8d, r11d
    r8 = t118;

    // 0x141d8ff68: or r8d, edi
    r8 = t119;

    // 0x141d8ff6b: add ebx, r12d
    rbx = t120;

    // 0x141d8ff6e: add ebx, r8d
    rbx = t121;

    // 0x141d8ff71: add eax, dword ptr [rbp - 8]
    rax = t122;

    // 0x141d8ff74: add eax, r13d
    rax = t123;

    // 0x141d8ff77: add eax, edx
    rax = t124;

    // 0x141d8ff79: sub eax, ebx
    rax = t125;

    // 0x141d8ff85: and rcx, rdx
    rcx = t126;

    // 0x141d8ff88: shl rax, 0x34
    rax = t127;

    // 0x141d8ff8c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6461;

    // 0x141d8ff90: sub rcx, rdx
    rcx = t128;

    // 0x141d8ff93: add rcx, rax
    rcx = t129;

    // 0x141d8ff9e: add rcx, rdx
    rcx = v7201;

    // 0x141d8ffa1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x141d8ffa8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6130;

    // 0x141d8ffbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5424;

    // 0x141d8ffd3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5754;

    // 0x141d8ffe9: add rsi, rax
    rsi = v7261;

    // 0x141d90001: add rax, rcx
    rax = v7291;

    // 0x141d90004: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4759;

    // 0x141d9000b: or rcx, qword ptr [rbp - 0xb8]
    rcx = v4699;

    // 0x141d90012: or rcx, qword ptr [rbp - 0x90]
    rcx = v4790;

    // 0x141d9001d: add rcx, rsi
    rcx = v7283;

    // 0x141d90024: mov rax, qword ptr [rbp - 0x130]
    rax = v4950;

    // 0x141d90039: mov rcx, rdi
    rcx = v7271;

    // 0x141d9008e: mov r14, qword ptr [rbp - 0x138]
    r14 = v5019;

    // 0x141d900b5: add rsi, r14
    rsi = v7438;

    // 0x141d900c2: imul rcx, r14
    rcx = t130;

    // 0x141d900c6: add rcx, r9
    rcx = v7466;

    // 0x141d900c9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4009;

    // 0x141d900d1: add rsi, rcx
    rsi = v7456;

    // 0x141d900d4: sub r9, rcx
    r9 = v7452;

    // 0x141d900e1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3352;

    // 0x141d900e8: mov r11, rax
    r11 = v7502;

    // 0x141d900eb: xor r11, r10
    r11 = v7500;

    // 0x141d900f2: mov rcx, r11
    rcx = v7513;

    // 0x141d900f9: mov r12, r11
    r12 = v7513;

    // 0x141d9011c: mov r11, qword ptr [rbp - 0x140]
    r11 = v4889;

    // 0x141d9013f: xor rax, r13
    rax = v7573;

    // 0x141d90146: mov rcx, rax
    rcx = v7582;

    // 0x141d9014d: mov r10, rax
    r10 = v7582;

    // 0x141d90154: shr r10, cl
    r10 = v7597;

    // 0x141d9017c: mov rax, r9
    rax = v7492;

    // 0x141d9017f: sub rax, r14
    rax = t131;

    // 0x141d90182: add rax, rcx
    rax = t132;

    // 0x141d9018f: add rcx, rdx
    rcx = v7662;

    // 0x141d9019a: sub rdx, rcx
    rdx = v7434;

    // 0x141d901a7: add rcx, rdx
    rcx = v7695;

    // 0x141d901aa: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4302;

    // 0x141d901b9: or r12, qword ptr [rbp - 0xc0]
    r12 = v4733;

    // 0x141d901c4: sub rax, r12
    rax = v7654;

    // 0x141d901d1: add r13, rax
    r13 = t133;

    // 0x141d901d4: add rsi, r12
    rsi = v7484;

    // 0x141d901d7: sub r9, r12
    r9 = v7492;

    // 0x141d901da: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4580;

    // 0x141d901e5: add rsi, r13
    rsi = v7751;

    // 0x141d901e8: sub r9, r13
    r9 = v7759;

    // 0x141d901eb: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4907;

    // 0x141d901f6: add r9, rsi
    r9 = v7773;

    // 0x141d901f9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x141d90207: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6739;

    // 0x141d9020e: shl esi, 0x1a
    rsi = t134;

    // 0x141d90211: add esi, dword ptr [rbp - 0xa0]
    rsi = t135;

    // 0x141d90217: mov rax, qword ptr [rbp - 0x148]
    rax = v5045;

    // 0x141d9021e: sub rsi, rax
    rsi = t136;

    // 0x141d90225: add rsi, rax
    rsi = v7835;

    // 0x141d9023d: add rax, rbx
    rax = v7557;

    // 0x141d9024e: add r11, r15
    r11 = v7569;

    // 0x141d90255: add r11, rax
    r11 = v7874;

    // 0x141d9025f: mov rax, qword ptr [rbp - 0x158]
    rax = v4965;

    // 0x141d9026d: mov rax, qword ptr [rbp - 0xf8]
    rax = v5071;

    // 0x141d90274: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5058;

    // 0x141d9027b: sub rax, rsi
    rax = t137;

    // 0x141d90282: add rax, rsi
    rax = v7934;

    // 0x141d9028c: mov r10, rcx
    r10 = v7803;

    // 0x141d90299: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3031;

    // 0x141d902b0: mov r14, qword ptr [rbp - 0x100]
    r14 = v5084;

    // 0x141d902b7: add r14, r11
    r14 = t138;

    // 0x141d902ba: add r11, qword ptr [rbp - 0x18]
    r11 = t139;

    // 0x141d902be: mov rax, qword ptr [rbp - 0x48]
    rax = v5897;

    // 0x141d902ea: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7386;

    // 0x141d902f1: add r12, rcx
    r12 = v8037;

    // 0x141d902f9: sub rcx, r12
    rcx = v8039;

    // 0x141d902fc: add r15, rcx
    r15 = v8020;

    // 0x141d90306: add rax, rcx
    rax = v8069;

    // 0x141d90309: mov r9, rdi
    r9 = v7767;

    // 0x141d90310: sub rax, r15
    rax = v8077;

    // 0x141d90320: sub rdx, qword ptr [rbp - 8]
    rdx = v7687;

    // 0x141d9032e: add rsi, rdx
    rsi = v8117;

    // 0x141d90339: sub rdx, rsi
    rdx = v8109;

    // 0x141d90346: add rdi, rdx
    rdi = v8139;

    // 0x141d9034d: sub rdx, rdi
    rdx = v8131;

    // 0x141d9035a: add r9, rdx
    r9 = v8161;

    // 0x141d9035d: mov rax, r14
    rax = v7992;

    // 0x141d90360: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6439;

    // 0x141d90367: imul rax, rcx
    rax = v8171;

    // 0x141d9036b: sub r11, rax
    r11 = t140;

    // 0x141d9036e: mov rdx, rax
    rdx = v8175;

    // 0x141d90371: mov rax, qword ptr [rbp - 0xc8]
    rax = v4907;

    // 0x141d90384: or rax, rcx
    rax = v8173;

    // 0x141d90387: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5071;

    // 0x141d9038e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6319;

    // 0x141d90392: sub r14, rcx
    r14 = t141;

    // 0x141d90395: imul rax, r14
    rax = v8214;

    // 0x141d90399: add rax, rcx
    rax = t142;

    // 0x141d903a3: add rdx, rbx
    rdx = t143;

    // 0x141d903b0: add rax, rdx
    rax = t144;

    // 0x141d903b3: add rax, r11
    rax = v8255;

    // 0x141d903bd: add r12, qword ptr [rbp - 0x28]
    r12 = v7369;

    // 0x141d903c1: add r12, r15
    r12 = v8087;

    // 0x141d903ce: add rax, r12
    rax = v8298;

    // 0x141d903d1: add rax, r13
    rax = v8300;

    // 0x141d903db: mov rax, qword ptr [rbp - 0xf0]
    rax = v5032;

    // 0x141d903e2: add r8, rax
    r8 = v8327;

    // 0x141d903e5: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7411;

    // 0x141d903ec: sub rax, rcx
    rax = v8327;

    // 0x141d903ef: mov r12, qword ptr [rbp - 0x10]
    r12 = v4980;

    // 0x141d903f3: lea rdx, [r12 + rcx]
    rdx = v8347;

    // 0x141d90404: mov r15, qword ptr [rbp - 0x38]
    r15 = v4009;

    // 0x141d9040c: mov rbx, rax
    rbx = v8339;

    // 0x141d9040f: sub rbx, r11
    rbx = v8367;

    // 0x141d90427: add rax, qword ptr [rbp - 0x50]
    rax = t145;

    // 0x141d9042b: sub rax, r11
    rax = v8391;

    // 0x141d9042e: sub rax, r14
    rax = v8399;

    // 0x141d9043b: add rbx, rax
    rbx = t146;

    // 0x141d90446: add r11, rdx
    r11 = v8349;

    // 0x141d90449: add r11, r14
    r11 = v8429;

    // 0x141d90459: add rax, rbx
    rax = v8447;

    // 0x141d9047b: add rdx, rax
    rdx = v8480;

    // 0x141d9048f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5647;

    // 0x141d9049d: mov r11, rdx
    r11 = v8517;

    // 0x141d904ad: add rdx, rax
    rdx = v8529;

    // 0x141d904b7: add r8, qword ptr [rbp - 0x30]
    r8 = v8329;

    // 0x141d904bb: add r8, qword ptr [rbp - 8]
    r8 = v8556;

    // 0x141d904bf: add r8, rsi
    r8 = v8564;

    // 0x141d904c2: add r8, rdi
    r8 = v8572;

    // 0x141d904c5: add r8, r9
    r8 = v8580;

    // 0x141d904d9: mov r12, r10
    r12 = v7967;

    // 0x141d904e3: pop rbp
    rbp = v2057;

    // 0x141ff4074: mov rbp, rsp
    rbp = v8629;

    // 0x141ff407e: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x141ff4086: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141ff4095: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8455;

    // 0x141ff40bf: imul rcx, rax
    rcx = t147;

    // 0x141ff40c3: add rcx, r13
    rcx = t148;

    // 0x141ff40c6: mov rdx, rcx
    rdx = v8713;

    // 0x141ff4101: sub rax, rdx
    rax = t149;

    // 0x141ff4138: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7900;

    // 0x141ff414a: mov rdx, rcx
    rdx = v8868;

    // 0x141ff414d: mov rdi, rcx
    rdi = v8868;

    // 0x141ff4150: xor rdx, rax
    rdx = v8870;

    // 0x141ff4157: mov rcx, rdx
    rcx = v8883;

    // 0x141ff415e: mov rsi, rdx
    rsi = v8883;

    // 0x141ff416b: mov r8, rsi
    r8 = v8912;

    // 0x141ff4178: mov rsi, rdi
    rsi = v8874;

    // 0x141ff417b: mov r9, rdi
    r9 = v8874;

    // 0x141ff417e: xor rsi, rdx
    rsi = v8921;

    // 0x141ff4185: mov rcx, rsi
    rcx = v8934;

    // 0x141ff418c: mov rdi, rsi
    rdi = v8934;

    // 0x141ff41cb: mov rdx, r9
    rdx = v8925;

    // 0x141ff41d2: xor rdx, rax
    rdx = v9025;

    // 0x141ff41d9: mov rcx, rdx
    rcx = v9047;

    // 0x141ff41e0: mov rsi, rdx
    rsi = v9047;

    // 0x141ff41f4: mov rdi, r8
    rdi = v8963;

    // 0x141ff4222: mov rsi, r9
    rsi = v8925;

    // 0x141ff4225: xor rsi, rdx
    rsi = v9147;

    // 0x141ff422c: mov rcx, rsi
    rcx = v9158;

    // 0x141ff4233: mov rax, rsi
    rax = v9158;

    // 0x141ff4244: mov rdx, qword ptr [r12 + 0x50]
    rdx = v7352;

    // 0x141ff425d: imul rcx, rdx
    rcx = t150;

    // 0x141ff426b: mov r8, rcx
    r8 = v9220;

    // 0x141ff426e: mov r9, rcx
    r9 = v9220;

    // 0x141ff4271: xor r8, rsi
    r8 = t151;

    // 0x141ff4274: imul r8, rsi
    r8 = t152;

    // 0x141ff4278: mov rcx, r8
    rcx = v9237;

    // 0x141ff427b: shr rcx, 0x3c
    rcx = t153;

    // 0x141ff427f: mov rdx, r8
    rdx = v9237;

    // 0x141ff4282: shr rdx, 0x20
    rdx = t154;

    // 0x141ff4286: shr rdx, cl
    rdx = t155;

    // 0x141ff4289: xor rdx, r8
    rdx = t156;

    // 0x141ff4296: mov r14, r9
    r14 = v9228;

    // 0x141ff4299: xor r14, r11
    r14 = t157;

    // 0x141ff429c: imul r14, r11
    r14 = t158;

    // 0x141ff42a0: mov rcx, r14
    rcx = v9284;

    // 0x141ff42a3: shr rcx, 0x3c
    rcx = t159;

    // 0x141ff42a7: mov r8, r14
    r8 = v9284;

    // 0x141ff42aa: shr r8, 0x20
    r8 = t160;

    // 0x141ff42ae: shr r8, cl
    r8 = t161;

    // 0x141ff42b1: imul rdx, rsi
    rdx = t162;

    // 0x141ff42b5: xor r8, r14
    r8 = t163;

    // 0x141ff42b8: imul r8, r11
    r8 = t164;

    // 0x141ff42bc: xor rdx, r8
    rdx = t165;

    // 0x141ff42c9: mov r11, r9
    r11 = v9228;

    // 0x141ff42d3: xor r11, rsi
    r11 = t166;

    // 0x141ff42d6: imul r11, rsi
    r11 = t167;

    // 0x141ff42da: mov rcx, r11
    rcx = v9357;

    // 0x141ff42dd: shr rcx, 0x3c
    rcx = t168;

    // 0x141ff42e1: mov r14, r11
    r14 = v9357;

    // 0x141ff42e4: shr r14, 0x20
    r14 = t169;

    // 0x141ff42e8: shr r14, cl
    r14 = t170;

    // 0x141ff42f5: xor rcx, rdx
    rcx = t171;

    // 0x141ff42f8: xor r14, r11
    r14 = t172;

    // 0x141ff42fb: imul r14, rsi
    r14 = t173;

    // 0x141ff42ff: xor r14, r8
    r14 = t174;

    // 0x141ff4310: xor rdx, r14
    rdx = t175;

    // 0x141ff4313: or rdx, rcx
    rdx = t176;

    // 0x141ff4320: mov r11, r9
    r11 = v9228;

    // 0x141ff4323: xor r11, rsi
    r11 = t177;

    // 0x141ff4326: imul r11, rsi
    r11 = t178;

    // 0x141ff432a: mov rcx, r11
    rcx = v9451;

    // 0x141ff432d: shr rcx, 0x3c
    rcx = t179;

    // 0x141ff4331: mov r14, r11
    r14 = v9451;

    // 0x141ff4334: shr r14, 0x20
    r14 = t180;

    // 0x141ff4338: shr r14, cl
    r14 = t181;

    // 0x141ff433b: xor r14, r11
    r14 = t182;

    // 0x141ff433e: imul r14, rsi
    r14 = t183;

    // 0x141ff4342: xor r14, r8
    r14 = t184;

    // 0x141ff434f: xor rcx, r14
    rcx = t185;

    // 0x141ff4357: or rcx, rdx
    rcx = t186;

    // 0x141ff435a: sete sil
    rsi = t187;

    // 0x141ff435e: mov rdi, rsi
    rdi = v9528;

    // 0x141ff438c: mov r8, r13
    r8 = v8651;

    // 0x141ff438f: mov rsi, r13
    rsi = v8651;

    // 0x141ff4392: xor rsi, rdx
    rsi = t188;

    // 0x141ff4395: imul rsi, rdx
    rsi = t189;

    // 0x141ff4399: mov rcx, rsi
    rcx = v9588;

    // 0x141ff439c: shr rcx, 0x3c
    rcx = t190;

    // 0x141ff43a0: mov rax, rsi
    rax = v9588;

    // 0x141ff43a3: shr rax, 0x20
    rax = t191;

    // 0x141ff43a7: shr rax, cl
    rax = t192;

    // 0x141ff43aa: xor rax, rsi
    rax = t193;

    // 0x141ff43ad: imul rax, rdx
    rax = t194;

    // 0x141ff43bb: mov r11, r13
    r11 = v8651;

    // 0x141ff43be: xor r11, rdx
    r11 = t195;

    // 0x141ff43c1: imul r11, rdx
    r11 = t196;

    // 0x141ff43c5: mov rcx, r11
    rcx = v9639;

    // 0x141ff43c8: shr rcx, 0x3c
    rcx = t197;

    // 0x141ff43cc: mov r13, r11
    r13 = v9639;

    // 0x141ff43cf: shr r13, 0x20
    r13 = t198;

    // 0x141ff43d3: shr r13, cl
    r13 = t199;

    // 0x141ff43d6: xor r13, r11
    r13 = t200;

    // 0x141ff43d9: imul r13, rdx
    r13 = t201;

    // 0x141ff43dd: xor rax, r13
    rax = t202;

    // 0x141ff43ea: xor rdx, rax
    rdx = t203;

    // 0x141ff43f7: mov r11, r8
    r11 = v9577;

    // 0x141ff4401: xor r11, rax
    r11 = t204;

    // 0x141ff4404: imul r11, rax
    r11 = t205;

    // 0x141ff4408: mov rcx, r11
    rcx = v9717;

    // 0x141ff440b: shr rcx, 0x3c
    rcx = t206;

    // 0x141ff440f: mov r14, r11
    r14 = v9717;

    // 0x141ff4412: shr r14, 0x20
    r14 = t207;

    // 0x141ff4416: shr r14, cl
    r14 = t208;

    // 0x141ff4419: xor r14, r11
    r14 = t209;

    // 0x141ff441c: imul r14, rax
    r14 = t210;

    // 0x141ff4420: xor r14, r13
    r14 = t211;

    // 0x141ff442d: xor rax, r14
    rax = t212;

    // 0x141ff444a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8825;

    // 0x141ff4451: or rax, rdx
    rax = t213;

    // 0x141ff4454: sete al
    rax = t214;

    // 0x141ff4461: mov r14, r8
    r14 = v9577;

    // 0x141ff4464: xor r14, rdx
    r14 = t215;

    // 0x141ff4467: imul r14, rdx
    r14 = t216;

    // 0x141ff446b: mov rcx, r14
    rcx = v9853;

    // 0x141ff446e: shr rcx, 0x3c
    rcx = t217;

    // 0x141ff4472: mov r15, r14
    r15 = v9853;

    // 0x141ff4475: shr r15, 0x20
    r15 = t218;

    // 0x141ff4479: shr r15, cl
    r15 = t219;

    // 0x141ff447c: xor r15, r14
    r15 = t220;

    // 0x141ff447f: imul r15, rdx
    r15 = t221;

    // 0x141ff4483: and al, sil
    rax = t222;

    // 0x141ff4486: xor r15, r13
    r15 = t223;

    // 0x141ff449b: sete cl
    rcx = t224;

    // 0x141ff44b4: mov r10, qword ptr [rbp - 0x30]
    r10 = v8925;

    // 0x141ff44b8: mov r14, r10
    r14 = v9943;

    // 0x141ff44bb: xor r14, rdx
    r14 = v9941;

    // 0x141ff44c2: mov rcx, r14
    rcx = v9954;

    // 0x141ff44c9: mov r8, r14
    r8 = v9954;

    // 0x141ff44dd: mov rax, r10
    rax = v9943;

    // 0x141ff44e0: xor rax, r15
    rax = v9983;

    // 0x141ff44e7: mov rcx, rax
    rcx = v9994;

    // 0x141ff44f5: mov r12, rax
    r12 = v9994;

    // 0x141ff4527: mov r14, r10
    r14 = v9943;

    // 0x141ff452a: xor r14, rdx
    r14 = v10072;

    // 0x141ff4531: mov rcx, r14
    rcx = v10083;

    // 0x141ff4538: mov r15, r14
    r15 = v10083;

    // 0x141ff4563: xor r10, rdx
    r10 = v10139;

    // 0x141ff456a: mov rcx, r10
    rcx = v10148;

    // 0x141ff4571: mov r12, r10
    r12 = v10148;

    // 0x141ff4595: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8855;

    // 0x141ff45a5: mov rdi, rdx
    rdi = v10236;

    // 0x141ff45a8: or r9, qword ptr [rbp - 0x10]
    r9 = v9573;

    // 0x141ff45ce: mov rsi, rax
    rsi = v10276;

    // 0x141ff45d1: or rsi, rcx
    rsi = v10289;

    // 0x141ff45db: or rsi, qword ptr [rbp - 0x38]
    rsi = v9786;

    // 0x141ff45e6: mov r12, qword ptr [rbp - 0xa0]
    r12 = v9923;

    // 0x141ff45ed: mov rcx, r12
    rcx = v10340;

    // 0x141ff45f0: or rcx, rdi
    rcx = v10258;

    // 0x141ff4601: or r9, rsi
    r9 = v10362;

    // 0x141ff4604: or r9, rcx
    r9 = v10369;

    // 0x141ff4607: or r9, qword ptr [rbp - 0x50]
    r9 = v10376;

    // 0x141ff4615: imul rcx, r9
    rcx = v10390;

    // 0x141ff4626: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8614;

    // 0x141ff463c: mov rax, qword ptr [rdx]
    rax = v7233;

    // 0x141ff4646: mov rax, qword ptr [rdx + 8]
    rax = v7223;

    // 0x141ff464e: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x141ff4659: mov rax, qword ptr [rdx + 0x48]
    rax = v7333;

    // 0x141ff4664: mov rax, qword ptr [rdx + 0x88]
    rax = v7795;

    // 0x141ff4672: mov rax, qword ptr [rdx + 0xa8]
    rax = v2315;

    // 0x141ff4679: mov r10, qword ptr [rdx + 0xc0]
    r10 = v2390;

    // 0x141ff4680: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v7849;

    // 0x141ff468e: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x141ff46aa: mov rcx, qword ptr [rdx + 0x170]
    rcx = v8263;

    // 0x141ff46b8: mov rcx, qword ptr [rdx + 0x198]
    rcx = v8308;

    // 0x141ff46c6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8713;

    // 0x141ff46ca: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8793;

    // 0x141ff46ea: mov rcx, rdi
    rcx = v10583;

    // 0x141ff46f0: mov r11, rcx
    r11 = v10587;

    // 0x141ff4703: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8781;

    // 0x141ff4711: add rdx, r14
    rdx = v10621;

    // 0x141ff4736: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8690;

    // 0x141ff4767: sub rcx, r11
    rcx = v10726;

    // 0x141ff477a: mov r14, r10
    r14 = v10490;

    // 0x141ff4784: add rdx, r11
    rdx = v10752;

    // 0x141ff4787: mov r15, qword ptr [rbp - 0x18]
    r15 = v8825;

    // 0x141ff478f: add rdx, rax
    rdx = v10773;

    // 0x141ff47a4: mov r10, qword ptr [rbp - 0x78]
    r10 = v8670;

    // 0x141ff47b8: mov rcx, rax
    rcx = v10822;

    // 0x141ff47cf: sub rdx, rcx
    rdx = v10845;

    // 0x141ff47e3: sub rax, rcx
    rax = v10822;

    // 0x141ff47e6: sub rax, r10
    rax = v10875;

    // 0x141ff47ee: add rsi, rcx
    rsi = v10671;

    // 0x141ff47f1: add rsi, r10
    rsi = v10895;

    // 0x141ff4839: add rdx, r10
    rdx = v10972;

    // 0x141ff484a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8925;

    // 0x141ff484e: mov rdx, rbx
    rdx = v11001;

    // 0x141ff4851: xor rdx, rax
    rdx = v10999;

    // 0x141ff4858: mov rcx, rdx
    rcx = v11012;

    // 0x141ff485f: mov r10, rdx
    r10 = v11012;

    // 0x141ff488a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9116;

    // 0x141ff4895: mov r11, qword ptr [rbp - 0x58]
    r11 = v9560;

    // 0x141ff48a6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9228;

    // 0x141ff48ad: xor rsi, rdx
    rsi = t225;

    // 0x141ff48b0: imul rsi, rdx
    rsi = t226;

    // 0x141ff48b4: mov rcx, rsi
    rcx = v11118;

    // 0x141ff48b7: shr rcx, 0x3c
    rcx = t227;

    // 0x141ff48bb: mov r10, rsi
    r10 = v11118;

    // 0x141ff48be: shr r10, 0x20
    r10 = t228;

    // 0x141ff48c2: shr r10, cl
    r10 = t229;

    // 0x141ff48c5: xor r10, rsi
    r10 = t230;

    // 0x141ff48c8: imul r10, rdx
    r10 = t231;

    // 0x141ff48cc: xor r10, qword ptr [rbp - 0x60]
    r10 = t232;

    // 0x141ff48d4: mov r14, r11
    r14 = v11100;

    // 0x141ff48e5: sub rdi, rax
    rdi = v11182;

    // 0x141ff48ed: add rdi, rax
    rdi = v11165;

    // 0x141ff48f0: sub r10, rdi
    r10 = v11158;

    // 0x141ff48fd: add rax, r10
    rax = t233;

    // 0x141ff4900: mov r11, qword ptr [rbp - 0x50]
    r11 = v9804;

    // 0x141ff4912: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9577;

    // 0x141ff4919: xor r9, rdx
    r9 = t234;

    // 0x141ff491c: imul r9, rdx
    r9 = t235;

    // 0x141ff4920: mov rcx, r9
    rcx = v11239;

    // 0x141ff4923: shr rcx, 0x3c
    rcx = t236;

    // 0x141ff4927: mov r10, r9
    r10 = v11239;

    // 0x141ff492a: shr r10, 0x20
    r10 = t237;

    // 0x141ff492e: shr r10, cl
    r10 = t238;

    // 0x141ff4931: add rax, rdi
    rax = v11196;

    // 0x141ff4934: xor r10, r9
    r10 = t239;

    // 0x141ff4937: imul r10, rdx
    r10 = t240;

    // 0x141ff493b: xor r10, r13
    r10 = t241;

    // 0x141ff4948: sub rsi, rax
    rsi = v11294;

    // 0x141ff4953: sub r10, rax
    r10 = v11287;

    // 0x141ff4956: sub r10, rsi
    r10 = v11308;

    // 0x141ff4963: add rdi, r10
    rdi = t242;

    // 0x141ff4970: mov r9, rbx
    r9 = v11001;

    // 0x141ff4973: xor r9, rdx
    r9 = v11334;

    // 0x141ff497a: mov rcx, r9
    rcx = v11345;

    // 0x141ff4981: mov r10, r9
    r10 = v11345;

    // 0x141ff499d: add rcx, rax
    rcx = v11268;

    // 0x141ff49a0: sub r10, rax
    r10 = v11385;

    // 0x141ff49a3: sub r10, rsi
    r10 = v11406;

    // 0x141ff49a6: sub r10, rdi
    r10 = v11414;

    // 0x141ff49b3: sub rax, rcx
    rax = v11430;

    // 0x141ff49be: sub r10, rax
    r10 = v11422;

    // 0x141ff49ce: add rcx, qword ptr [rbp - 0xc8]
    rcx = v10423;

    // 0x141ff49d5: add rcx, rax
    rcx = v11462;

    // 0x141ff49ea: add rax, rdx
    rax = v11480;

    // 0x141ff49f1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8666;

    // 0x141ff4a00: mov rax, qword ptr [rbp - 0x48]
    rax = v10639;

    // 0x141ff4a07: mov rcx, rax
    rcx = v11532;

    // 0x141ff4a2a: add r12, rax
    r12 = v11532;

    // 0x141ff4a2d: sub rdx, rax
    rdx = v11553;

    // 0x141ff4a30: mov rbx, rdx
    rbx = v11565;

    // 0x141ff4a37: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9198;

    // 0x141ff4a3e: mov eax, edx
    rax = t243;

    // 0x141ff4a40: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10462;

    // 0x141ff4a47: and eax, esi
    rax = t244;

    // 0x141ff4a49: add eax, eax
    rax = t245;

    // 0x141ff4a4b: lea ecx, [rdx + rsi]
    rcx = t246;

    // 0x141ff4a4e: mov r8, rdx
    r8 = v11586;

    // 0x141ff4a51: mov edx, ecx
    rdx = t246;

    // 0x141ff4a53: sub ecx, eax
    rcx = t247;

    // 0x141ff4a55: mov rax, r8
    rax = v11613;

    // 0x141ff4a58: shr rax, 0x1e
    rax = t248;

    // 0x141ff4a5c: mov r10, rsi
    r10 = v11591;

    // 0x141ff4a63: and esi, eax
    rsi = t249;

    // 0x141ff4a6c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10436;

    // 0x141ff4a70: add rdi, rbx
    rdi = v11665;

    // 0x141ff4a77: or r11, qword ptr [rbp - 0x38]
    r11 = v9786;

    // 0x141ff4a87: add r12, rdi
    r12 = v11704;

    // 0x141ff4a90: mov eax, r8d
    rax = t250;

    // 0x141ff4a93: and eax, r9d
    rax = t251;

    // 0x141ff4a96: and edx, r9d
    rdx = t252;

    // 0x141ff4a99: and ecx, r9d
    rcx = t253;

    // 0x141ff4a9c: mov r11, r10
    r11 = v11635;

    // 0x141ff4aa3: mov rbx, r8
    rbx = v11613;

    // 0x141ff4aa6: mov rdi, r8
    rdi = v11613;

    // 0x141ff4aa9: shr rbx, 0x1f
    rbx = t254;

    // 0x141ff4aad: mov r15d, ebx
    r15 = t255;

    // 0x141ff4ab0: and r15d, r9d
    r15 = t256;

    // 0x141ff4ab3: add ebx, r11d
    rbx = t257;

    // 0x141ff4abb: seta r13b
    r13 = t258;

    // 0x141ff4ac3: seta al
    rax = t259;

    // 0x141ff4ac6: add ebx, r13d
    rbx = t260;

    // 0x141ff4ac9: mov r8d, ebx
    r8 = t260;

    // 0x141ff4acc: and r8d, r9d
    r8 = t261;

    // 0x141ff4acf: sub ebx, esi
    rbx = t262;

    // 0x141ff4ad1: sub ebx, eax
    rbx = t263;

    // 0x141ff4ad3: mov r14d, ebx
    r14 = t263;

    // 0x141ff4ad6: and r14d, r9d
    r14 = t264;

    // 0x141ff4ad9: shl rbx, 0x1f
    rbx = t265;

    // 0x141ff4add: or rbx, rcx
    rbx = t266;

    // 0x141ff4ae0: mov rdx, r10
    rdx = v11635;

    // 0x141ff4ae3: mov rcx, r10
    rcx = v11635;

    // 0x141ff4aea: mov r9, rdi
    r9 = v11767;

    // 0x141ff4aed: shr rdi, 0x3d
    rdi = t267;

    // 0x141ff4af1: and edi, ecx
    rdi = t268;

    // 0x141ff4af3: mov r10, r9
    r10 = v11902;

    // 0x141ff4af6: shr r10, 0x3e
    r10 = t269;

    // 0x141ff4afa: mov rcx, rdx
    rcx = v11891;

    // 0x141ff4b04: seta dl
    rdx = t270;

    // 0x141ff4b07: add r11d, r13d
    r11 = t271;

    // 0x141ff4b11: sete r11b
    r11 = t272;

    // 0x141ff4b15: and r13b, r11b
    r13 = t273;

    // 0x141ff4b18: or r13b, dl
    r13 = t274;

    // 0x141ff4b1e: seta dl
    rdx = t275;

    // 0x141ff4b21: add esi, eax
    rsi = t276;

    // 0x141ff4b23: neg esi
    rsi = t277;

    // 0x141ff4b2b: sete sil
    rsi = t278;

    // 0x141ff4b2f: and al, sil
    rax = t279;

    // 0x141ff4b32: or al, dl
    rax = t280;

    // 0x141ff4b34: add al, dil
    rax = t281;

    // 0x141ff4b37: add cl, r10b
    rcx = t282;

    // 0x141ff4b3a: add cl, r13b
    rcx = t283;

    // 0x141ff4b3d: sub cl, al
    rcx = t284;

    // 0x141ff4b49: and rax, rbx
    rax = t285;

    // 0x141ff4b4c: movzx ecx, cl
    rcx = t286;

    // 0x141ff4b4f: shl rcx, 0x3e
    rcx = t287;

    // 0x141ff4b53: add rax, rcx
    rax = t288;

    // 0x141ff4b56: add rax, qword ptr [rbp - 0x68]
    rax = v12082;

    // 0x141ff4b5a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11704;

    // 0x141ff4b5e: sub rax, rcx
    rax = v12090;

    // 0x141ff4b61: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11667;

    // 0x141ff4b65: sub rdx, rcx
    rdx = v12108;

    // 0x141ff4b68: mov r10, qword ptr [rbp - 0x88]
    r10 = v10276;

    // 0x141ff4b73: add r12, rax
    r12 = v12120;

    // 0x141ff4b76: sub rdx, rax
    rdx = v12110;

    // 0x141ff4b79: mov rax, qword ptr [rbp - 0x10]
    rax = v10258;

    // 0x141ff4b7d: mov r13, qword ptr [rbp - 0xc0]
    r13 = v10289;

    // 0x141ff4b84: or rax, r13
    rax = v12142;

    // 0x141ff4b8b: or rax, qword ptr [rbp - 0xa0]
    rax = v9923;

    // 0x141ff4b9a: add rdx, r12
    rdx = v12124;

    // 0x141ff4b9d: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8614;

    // 0x141ff4ba4: mov rax, qword ptr [rbp - 0x20]
    rax = v11492;

    // 0x141ff4baf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10449;

    // 0x141ff4bb6: sub rcx, r9
    rcx = t289;

    // 0x141ff4bb9: mov rax, qword ptr [rbp - 0x90]
    rax = v10322;

    // 0x141ff4bc0: mov r11, qword ptr [rbp - 0x100]
    r11 = v10344;

    // 0x141ff4bc7: or rax, r11
    rax = v12230;

    // 0x141ff4bca: mov r12, qword ptr [rbp - 0x50]
    r12 = v9804;

    // 0x141ff4bce: or rax, r12
    rax = v12239;

    // 0x141ff4bd5: mov r15, rax
    r15 = v12241;

    // 0x141ff4bdf: add rcx, r9
    rcx = v11902;

    // 0x141ff4bf0: mov rax, qword ptr [rbp - 0xb0]
    rax = v10462;

    // 0x141ff4bfb: mov r8, qword ptr [rbp - 0x38]
    r8 = v9786;

    // 0x141ff4bff: mov rdx, r8
    rdx = v12292;

    // 0x141ff4c14: add rsi, rcx
    rsi = v12288;

    // 0x141ff4c33: add rdi, rcx
    rdi = v12316;

    // 0x141ff4c36: mov rax, qword ptr [rbp - 0x98]
    rax = v10304;

    // 0x141ff4c3d: or rax, r11
    rax = v12230;

    // 0x141ff4c40: mov rcx, rax
    rcx = v12336;

    // 0x141ff4c4a: or rcx, r12
    rcx = v12239;

    // 0x141ff4c51: add rcx, rsi
    rcx = v12306;

    // 0x141ff4c58: mov rcx, r8
    rcx = v12292;

    // 0x141ff4c6d: add rdx, r9
    rdx = v11902;

    // 0x141ff4c7a: imul r9, rsi
    r9 = t290;

    // 0x141ff4c8c: add r9, rsi
    r9 = v12408;

    // 0x141ff4c93: add rdx, r9
    rdx = v12398;

    // 0x141ff4c96: sub rsi, r9
    rsi = v12414;

    // 0x141ff4c9d: add rsi, rdx
    rsi = v12430;

    // 0x141ff4cae: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10797;

    // 0x141ff4cb6: add rdx, qword ptr [rbp - 0x108]
    rdx = v10475;

    // 0x141ff4cc6: mov r14, qword ptr [rbp - 0x158]
    r14 = v8751;

    // 0x141ff4ccd: or rsi, r14
    rsi = v12496;

    // 0x141ff4cd0: or rsi, r13
    rsi = v12498;

    // 0x141ff4cd3: or rsi, r10
    rsi = v12505;

    // 0x141ff4cd6: mov rax, r10
    rax = v12118;

    // 0x141ff4cd9: or rsi, r11
    rsi = v12512;

    // 0x141ff4cdc: or rsi, r12
    rsi = v12521;

    // 0x141ff4cdf: imul rsi, rdx
    rsi = v12477;

    // 0x141ff4cf1: add rsi, rdx
    rsi = v12535;

    // 0x141ff4cfb: mov r9, qword ptr [rbp - 0x48]
    r9 = v10639;

    // 0x141ff4cff: mov rdx, r9
    rdx = v12564;

    // 0x141ff4d13: mov r11, r9
    r11 = v12564;

    // 0x141ff4d20: and r8, r9
    r8 = v12590;

    // 0x141ff4d30: mov rdx, r11
    rdx = v12588;

    // 0x141ff4d43: or r10, rdx
    r10 = v12626;

    // 0x141ff4d46: mov rdx, r10
    rdx = v12664;

    // 0x141ff4d49: mov r11, qword ptr [rbp - 0x58]
    r11 = v11100;

    // 0x141ff4d5f: add rsi, r10
    rsi = v12664;

    // 0x141ff4d62: mov r8, qword ptr [rbp - 0x110]
    r8 = v10492;

    // 0x141ff4d69: sub r8, r10
    r8 = v12693;

    // 0x141ff4d7a: add rdi, r8
    rdi = v12695;

    // 0x141ff4d81: add rdi, rsi
    rdi = v12685;

    // 0x141ff4da6: mov r8, qword ptr [rbp - 0x30]
    r8 = v8925;

    // 0x141ff4dbb: add r9, rsi
    r9 = v12759;

    // 0x141ff4dcc: add rdi, rsi
    rdi = v12759;

    // 0x141ff4dcf: add rsi, r8
    rsi = v12759;

    // 0x141ff4de3: mov r10, r11
    r10 = v12673;

    // 0x141ff4de6: sub r9, r8
    r9 = v12767;

    // 0x141ff4de9: sub rdi, r8
    rdi = v12781;

    // 0x141ff4dec: sub rsi, r8
    rsi = v12789;

    // 0x141ff4def: add r8, rdx
    r8 = v12742;

    // 0x141ff4df7: sub rdi, r9
    rdi = v12821;

    // 0x141ff4dfa: sub rsi, r9
    rsi = v12829;

    // 0x141ff4dfd: add r8, r9
    r8 = v12837;

    // 0x141ff4e18: add r9, r11
    r9 = v12879;

    // 0x141ff4e1b: mov r15, qword ptr [rbp - 0x38]
    r15 = v9786;

    // 0x141ff4e23: sub r11, r9
    r11 = v12875;

    // 0x141ff4e30: lea rdx, [r11 + r10]
    rdx = v12903;

    // 0x141ff4e3c: sub r11, rdx
    r11 = v12895;

    // 0x141ff4e49: add r13, r11
    r13 = v12930;

    // 0x141ff4e50: sub r11, r13
    r11 = v12922;

    // 0x141ff4e53: add r10, r11
    r10 = v12903;

    // 0x141ff4e56: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9923;

    // 0x141ff4e61: or rdx, rax
    rdx = v12519;

    // 0x141ff4e68: sub rsi, rdi
    rsi = v12857;

    // 0x141ff4e6b: add r8, rdi
    r8 = v12865;

    // 0x141ff4e7b: mov r8, qword ptr [rbp - 0x10]
    r8 = v12144;

    // 0x141ff4e83: add rdi, rsi
    rdi = v12995;

    // 0x141ff4e8d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9577;

    // 0x141ff4e94: mov rax, qword ptr [rbp - 0x80]
    rax = v10561;

    // 0x141ff4e98: sub rsi, rax
    rsi = v13028;

    // 0x141ff4ea3: add rsi, rax
    rsi = v13030;

    // 0x141ff4ead: mov rax, qword ptr [rbp - 0x130]
    rax = v10505;

    // 0x141ff4eb4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v10544;

    // 0x141ff4ebb: sub rsi, rax
    rsi = t291;

    // 0x141ff4ec2: add rsi, rax
    rsi = v13063;

    // 0x141ff4ecc: mov rax, qword ptr [rbp - 0x138]
    rax = v10408;

    // 0x141ff4eda: mov r12, rbx
    r12 = v12192;

    // 0x141ff4ee0: mov bl, byte ptr [rbp - 1]
    rbx = t292;

    // 0x141ff4ee3: or bl, r14b
    rbx = t293;

    // 0x141ff4ee6: and bl, cl
    rbx = t294;

    // 0x141ff4ee8: movzx ecx, bl
    rcx = t295;

    // 0x141ff4eeb: or rcx, qword ptr [rbp - 0x98]
    rcx = v13138;

    // 0x141ff4efc: imul rsi, rcx
    rsi = t296;

    // 0x141ff4f0a: add rcx, rsi
    rcx = t297;

    // 0x141ff4f0d: mov rbx, qword ptr [rbp - 0x160]
    rbx = v8653;

    // 0x141ff4f14: imul rcx, rbx
    rcx = t298;

    // 0x141ff4f20: mov r14, qword ptr [rbp - 0xd8]
    r14 = v9012;

    // 0x141ff4f27: or r14, r15
    r14 = v13180;

    // 0x141ff4f31: or r14, qword ptr [rbp - 0x50]
    r14 = v13189;

    // 0x141ff4f43: mov rax, qword ptr [rbp - 0x140]
    rax = v10518;

    // 0x141ff4f5c: mov r8, r14
    r8 = v13213;

    // 0x141ff4f63: add r8, rsi
    r8 = v13209;

    // 0x141ff4f78: add rcx, r14
    rcx = v13233;

    // 0x141ff4f83: add rax, r14
    rax = v13233;

    // 0x141ff4f86: add r8, rcx
    r8 = v13251;

    // 0x141ff4f89: sub rax, rcx
    rax = v13259;

    // 0x141ff4f8c: mov r14, qword ptr [rbp - 0x10]
    r14 = v12144;

    // 0x141ff4f94: add rax, r8
    rax = v13267;

    // 0x141ff4fa9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11100;

    // 0x141ff4fb1: mov rax, qword ptr [rbp - 0x40]
    rax = v10797;

    // 0x141ff4fd5: add rsi, rax
    rsi = v13316;

    // 0x141ff4fd8: sub rdi, rax
    rdi = v13330;

    // 0x141ff4fdb: mov rdx, qword ptr [rbp - 0x150]
    rdx = v10531;

    // 0x141ff4fe2: add rdx, rdi
    rdx = v13350;

    // 0x141ff4fe5: add rdi, rbx
    rdi = v13163;

    // 0x141ff4fe8: mov rax, qword ptr [rbp - 0x18]
    rax = v11686;

    // 0x141ff4ff0: sub rdi, rax
    rdi = v13360;

    // 0x141ff4ffb: add rsi, rax
    rsi = v13370;

    // 0x141ff4ffe: sub rdx, rax
    rdx = v13352;

    // 0x141ff5001: add rsi, rdi
    rsi = v13382;

    // 0x141ff5004: sub rdx, rdi
    rdx = v13394;

    // 0x141ff500c: add rdx, rsi
    rdx = v13402;

    // 0x141ff5017: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10423;

    // 0x141ff501e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11052;

    // 0x141ff5032: mov rdi, rdx
    rdi = v13445;

    // 0x141ff5046: add rdx, rax
    rdx = v13471;

    // 0x141ff508a: sub r11, r10
    r11 = v12944;

    // 0x141ff5097: add rax, r11
    rax = v13553;

    // 0x141ff509e: add rcx, qword ptr [rbp - 0x120]
    rcx = v10490;

    // 0x141ff50a5: add rcx, r9
    rcx = v13567;

    // 0x141ff50a8: add rcx, qword ptr [rbp - 0x30]
    rcx = v13575;

    // 0x141ff50ac: add rcx, r13
    rcx = v13583;

    // 0x141ff50af: add rcx, r10
    rcx = v13591;

    // 0x141ff50b2: add rcx, rax
    rcx = v13599;

    // 0x141ff50cd: pop rbp
    rbp = v8624;

    // 0x1403c4cf9: mov rsp, r12
    rsp = v13111;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12184;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12265;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12367;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12450;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12545;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12721;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13009;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13044;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13079;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13098;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13165;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13289;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7948;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8226;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13422;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13665;

    // 0x14014ff7b: mov rax, rcx
    rax = v13659;

    // 0x14014ff88: mov r10, rsi
    r10 = v13793;

    // 0x14014ff8b: imul r10, r8
    r10 = t299;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13801;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t300;

    // 0x14014ff96: mov rcx, r10
    rcx = v13801;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t301;

    // 0x14014ff9d: shr rbx, cl
    rbx = t302;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13715;

    // 0x14014ffa3: xor rbx, r10
    rbx = t303;

    // 0x14014ffa6: imul rbx, r8
    rbx = t304;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t305;

    // 0x14014ffb1: or rax, r9
    rax = v13689;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t306;

    // 0x14014ffc9: neg rcx
    rcx = t307;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t308;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t309;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t310;

    // 0x14014fff8: imul rdx, rbx
    rdx = t311;

    // 0x140150003: sub r9, rdx
    r9 = t312;

    // 0x140150006: mov rdx, rax
    rdx = v13857;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee77 = t320;
    *(uint8_t*)0x7fff001fee76 = t321;
    *(uint8_t*)0x7fff001fee75 = t322;
    *(uint8_t*)0x7fff001fee74 = t323;
    *(uint8_t*)0x7fff001fee73 = t324;
    *(uint8_t*)0x7fff001fee72 = t325;
    *(uint8_t*)0x7fff001fee71 = t326;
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
    *(uint8_t*)0x7fff001fee97 = t327;
    *(uint8_t*)0x7fff001fee96 = t328;
    *(uint8_t*)0x7fff001fee95 = t329;
    *(uint8_t*)0x7fff001fee94 = t330;
    *(uint8_t*)0x7fff001fee93 = t331;
    *(uint8_t*)0x7fff001fee92 = t332;
    *(uint8_t*)0x7fff001fee91 = t333;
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
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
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
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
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
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t355;
    *(uint8_t*)0x7fff001fef3e = t356;
    *(uint8_t*)0x7fff001fef3d = t357;
    *(uint8_t*)0x7fff001fef3c = t358;
    *(uint8_t*)0x7fff001fef3b = t359;
    *(uint8_t*)0x7fff001fef3a = t360;
    *(uint8_t*)0x7fff001fef39 = t361;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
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
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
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
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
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
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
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

    // 0x14041899e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f89fd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f89fe6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d8f229: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d8f265: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x695c8c43aea77ea4;

    // 0x141d8f26e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2824;

    // 0x141d8f27e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x952549c52a521e48;

    // 0x141d8f284: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2856;

    // 0x141d8f292: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x952549c52a521e47;

    // 0x141d8f2a0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2883;

    // 0x141d8f2b1: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141d8f2b8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x141d8f2d6: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2965;

    // 0x141d8f2e6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xef1f8d52dea38f91;

    // 0x141d8f2ec: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3001;

    // 0x141d8f2fc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xef1f8d52dea38f92;

    // 0x141d8f305: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3033;

    // 0x141d8f3a0: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3135;

    // 0x141d8f3f8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d8f405: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3332;

    // 0x141d8f476: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3470;

    // 0x141d8f480: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3488;

    // 0x141d8f491: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3352;

    // 0x141d8f4ba: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3439;

    // 0x141d8f4ce: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3590;

    // 0x141d8f513: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xabebebe721f0a931;

    // 0x141d8f519: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3692;

    // 0x141d8f520: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3705;

    // 0x141d8f55b: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141d8f5ca: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3820;

    // 0x141d8f625: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4009;

    // 0x141d8f717: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4302;

    // 0x141d8f728: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3031;

    // 0x141d8f7ab: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t397;
    *(uint8_t*)0x7fff001fed16 = t398;
    *(uint8_t*)0x7fff001fed15 = t399;
    *(uint8_t*)0x7fff001fed14 = t400;
    *(uint8_t*)0x7fff001fed13 = t401;
    *(uint8_t*)0x7fff001fed12 = t402;
    *(uint8_t*)0x7fff001fed11 = t403;
    *(uint64_t*)0x7fff001fed10 = v4364;

    // 0x141d8f7e4: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t404;
    *(uint8_t*)0x7fff001fed26 = t405;
    *(uint8_t*)0x7fff001fed25 = t406;
    *(uint8_t*)0x7fff001fed24 = t407;
    *(uint8_t*)0x7fff001fed23 = t408;
    *(uint8_t*)0x7fff001fed22 = t409;
    *(uint8_t*)0x7fff001fed21 = t410;
    *(uint64_t*)0x7fff001fed20 = v4460;

    // 0x141d8f800: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4580;

    // 0x141d8f854: cmp r13, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x141d8f868: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v4699;

    // 0x141d8f884: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4733;

    // 0x141d8f896: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4759;

    // 0x141d8f8a0: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4757;

    // 0x141d8f8b7: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4790;

    // 0x141d8f8ee: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4855;

    // 0x141d8f902: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4889;

    // 0x141d8f90c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4907;

    // 0x141d8f93d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t412;
    *(uint8_t*)0x7fff001fed06 = t413;
    *(uint8_t*)0x7fff001fed05 = t414;
    *(uint8_t*)0x7fff001fed04 = t415;
    *(uint8_t*)0x7fff001fed03 = t416;
    *(uint8_t*)0x7fff001fed02 = t417;
    *(uint8_t*)0x7fff001fed01 = t418;
    *(uint64_t*)0x7fff001fed00 = v4950;

    // 0x141d8f94c: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v4965;

    // 0x141d8f956: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4980;

    // 0x141d8f95e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t419;
    *(uint8_t*)0x7fff001fee0e = t420;
    *(uint8_t*)0x7fff001fee0d = t421;
    *(uint8_t*)0x7fff001fee0c = t422;
    *(uint8_t*)0x7fff001fee0b = t423;
    *(uint8_t*)0x7fff001fee0a = t424;
    *(uint8_t*)0x7fff001fee09 = t425;
    *(uint64_t*)0x7fff001fee08 = v4993;

    // 0x141d8f966: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2e = t427;
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2b = t430;
    *(uint8_t*)0x7fff001fee2a = t431;
    *(uint8_t*)0x7fff001fee29 = t432;
    *(uint64_t*)0x7fff001fee28 = v5006;

    // 0x141d8f971: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t433;
    *(uint8_t*)0x7fff001fecfe = t434;
    *(uint8_t*)0x7fff001fecfd = t435;
    *(uint8_t*)0x7fff001fecfc = t436;
    *(uint8_t*)0x7fff001fecfb = t437;
    *(uint8_t*)0x7fff001fecfa = t438;
    *(uint8_t*)0x7fff001fecf9 = t439;
    *(uint64_t*)0x7fff001fecf8 = v5019;

    // 0x141d8f97f: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5032;

    // 0x141d8f98d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t440;
    *(uint8_t*)0x7fff001fecee = t441;
    *(uint8_t*)0x7fff001feced = t442;
    *(uint8_t*)0x7fff001fecec = t443;
    *(uint8_t*)0x7fff001feceb = t444;
    *(uint8_t*)0x7fff001fecea = t445;
    *(uint8_t*)0x7fff001fece9 = t446;
    *(uint64_t*)0x7fff001fece8 = v5045;

    // 0x141d8f99b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t447;
    *(uint8_t*)0x7fff001fece6 = t448;
    *(uint8_t*)0x7fff001fece5 = t449;
    *(uint8_t*)0x7fff001fece4 = t450;
    *(uint8_t*)0x7fff001fece3 = t451;
    *(uint8_t*)0x7fff001fece2 = t452;
    *(uint8_t*)0x7fff001fece1 = t453;
    *(uint64_t*)0x7fff001fece0 = v5058;

    // 0x141d8f9a9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t454;
    *(uint8_t*)0x7fff001fed3e = t455;
    *(uint8_t*)0x7fff001fed3d = t456;
    *(uint8_t*)0x7fff001fed3c = t457;
    *(uint8_t*)0x7fff001fed3b = t458;
    *(uint8_t*)0x7fff001fed3a = t459;
    *(uint8_t*)0x7fff001fed39 = t460;
    *(uint64_t*)0x7fff001fed38 = v5071;

    // 0x141d8f9b7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t461;
    *(uint8_t*)0x7fff001fed36 = t462;
    *(uint8_t*)0x7fff001fed35 = t463;
    *(uint8_t*)0x7fff001fed34 = t464;
    *(uint8_t*)0x7fff001fed33 = t465;
    *(uint8_t*)0x7fff001fed32 = t466;
    *(uint8_t*)0x7fff001fed31 = t467;
    *(uint64_t*)0x7fff001fed30 = v5084;

    // 0x141d8f9d3: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5101;

    // 0x141d8fa8e: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d8faa6: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d8fad6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5424;

    // 0x141d8fb13: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x60;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x4;
    *(uint64_t*)0x7fff001ff030 = v5515;

    // 0x141d8fb7c: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5647;

    // 0x141d8fbdb: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5754;

    // 0x141d8fc51: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5897;

    // 0x141d8fcb7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t468;
    *(uint8_t*)0x7fff001fede6 = t469;
    *(uint8_t*)0x7fff001fede5 = t470;
    *(uint8_t*)0x7fff001fede4 = t471;
    *(uint8_t*)0x7fff001fede3 = t472;
    *(uint8_t*)0x7fff001fede2 = t473;
    *(uint8_t*)0x7fff001fede1 = t474;
    *(uint64_t*)0x7fff001fede0 = v6008;

    // 0x141d8fd1d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6130;

    // 0x141d8fd2b: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v5714;

    // 0x141d8fd71: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffff800;

    // 0x141d8fd7b: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x2e023d8684;

    // 0x141d8fd8c: mov dword ptr [rdx + rax], ebx
    *(uint8_t*)0x7fff001feccb = 0x15;
    *(uint8_t*)0x7fff001fecca = 0xc3;
    *(uint8_t*)0x7fff001fecc9 = 0x69;
    *(uint32_t*)0x7fff001fecc8 = 0x15c3692e;

    // 0x141d8fdc0: mov eax, esi
    *(bytes<0>*)<sym> = t475;

    // 0x141d8fdc6: or eax, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x141d8fdc9: lea ecx, [r8 + rsi*2]
    *(bytes<0>*)<sym> = t477;

    // 0x141d8fdcd: sub ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x141d8fdcf: lea edx, [rsi + r8]
    *(bytes<0>*)<sym> = t479;

    // 0x141d8fdd9: sub edx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x141d8fddb: lea r14d, [rsi + 1]
    *(bytes<0>*)<sym> = t481;

    // 0x141d8fde4: and edx, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x141d8fde7: inc ecx
    *(bytes<0>*)<sym> = t483;

    // 0x141d8fdeb: sub ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x141d8fded: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6319;

    // 0x141d8fdfe: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v6439;

    // 0x141d8fe0c: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t485;
    *(uint8_t*)0x7fff001fee0e = t486;
    *(uint8_t*)0x7fff001fee0d = t487;
    *(uint8_t*)0x7fff001fee0c = t488;
    *(uint8_t*)0x7fff001fee0b = t489;
    *(uint8_t*)0x7fff001fee0a = t490;
    *(uint8_t*)0x7fff001fee09 = t491;
    *(uint64_t*)0x7fff001fee08 = v6461;

    // 0x141d8fe10: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v6385;

    // 0x141d8fe14: mov r9d, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x141d8fe1c: and r9d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x141d8fe1f: and r8d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141d8fe22: and esi, edx
    *(bytes<0>*)<sym> = t502;

    // 0x141d8fe24: and r14d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x141d8fe2a: mov dword ptr [rbp - 0xa0], r14d
    *(uint8_t*)0x7fff001fed93 = t504;
    *(uint8_t*)0x7fff001fed92 = t505;
    *(uint8_t*)0x7fff001fed91 = t506;
    *(uint32_t*)0x7fff001fed90 = v6520;

    // 0x141d8fe31: and eax, edx
    *(bytes<0>*)<sym> = t507;

    // 0x141d8fe33: and ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141d8fe49: mov r13d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x141d8fe4c: and r13d, r15d
    *(bytes<0>*)<sym> = t510;

    // 0x141d8fe4f: mov r10d, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x141d8fe55: or r10d, edi
    *(bytes<0>*)<sym> = t511;

    // 0x141d8fe5a: cmp r9d, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x141d8fe62: cmp esi, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x141d8fe68: mov r8d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x141d8fe6b: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = t514;

    // 0x141d8fe6e: add r11d, edi
    *(bytes<0>*)<sym> = t515;

    // 0x141d8fe74: add r11d, ebx
    *(bytes<0>*)<sym> = t516;

    // 0x141d8fe7a: and r14d, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x141d8fe7d: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = t518;
    *(uint8_t*)0x7fff001fedc2 = t519;
    *(uint8_t*)0x7fff001fedc1 = t520;
    *(uint32_t*)0x7fff001fedc0 = v6663;

    // 0x141d8fe81: sub r11d, r10d
    *(bytes<0>*)<sym> = t521;

    // 0x141d8fe84: sub r11d, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x141d8fe8a: and r8d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x141d8fe8d: mov dword ptr [rbp - 0x78], r8d
    *(uint8_t*)0x7fff001fedbb = t524;
    *(uint8_t*)0x7fff001fedba = t525;
    *(uint8_t*)0x7fff001fedb9 = t526;
    *(uint32_t*)0x7fff001fedb8 = v6698;

    // 0x141d8fe94: cmp esi, eax
    *(bytes<0>*)<sym> = t527;

    // 0x141d8fe9a: cmp r12d, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x141d8fe9d: adc edx, 0
    *(bytes<0>*)<sym> = t529;

    // 0x141d8fea0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t530;
    *(uint8_t*)0x7fff001fedae = t531;
    *(uint8_t*)0x7fff001fedad = t532;
    *(uint8_t*)0x7fff001fedac = t533;
    *(uint8_t*)0x7fff001fedab = t534;
    *(uint8_t*)0x7fff001fedaa = t535;
    *(uint8_t*)0x7fff001feda9 = t536;
    *(uint64_t*)0x7fff001feda8 = v6739;

    // 0x141d8fea9: and esi, 0x3f
    *(bytes<0>*)<sym> = t537;

    // 0x141d8feac: lea edx, [rsi + r14]
    *(bytes<0>*)<sym> = t538;

    // 0x141d8feb0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t539;
    *(uint8_t*)0x7fff001fedd6 = t540;
    *(uint8_t*)0x7fff001fedd5 = t541;
    *(uint8_t*)0x7fff001fedd4 = t542;
    *(uint8_t*)0x7fff001fedd3 = t543;
    *(uint8_t*)0x7fff001fedd2 = t544;
    *(uint8_t*)0x7fff001fedd1 = t545;
    *(uint64_t*)0x7fff001fedd0 = v6769;

    // 0x141d8feb4: and esi, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x141d8feb7: lea r12d, [rdx + r11]
    *(bytes<0>*)<sym> = t547;

    // 0x141d8febe: and r9d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x141d8fec4: cmp ecx, eax
    *(bytes<0>*)<sym> = t549;

    // 0x141d8feca: add esi, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x141d8fecd: sub r12d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x141d8fed0: and r15d, r12d
    *(bytes<0>*)<sym> = t552;

    // 0x141d8fee2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t553;
    *(uint8_t*)0x7fff001fee2e = t554;
    *(uint8_t*)0x7fff001fee2d = t555;
    *(uint8_t*)0x7fff001fee2c = t556;
    *(uint8_t*)0x7fff001fee2b = t557;
    *(uint8_t*)0x7fff001fee2a = t558;
    *(uint8_t*)0x7fff001fee29 = t559;
    *(uint64_t*)0x7fff001fee28 = v6862;

    // 0x141d8feee: mov r12d, eax
    *(bytes<0>*)<sym> = t560;

    // 0x141d8fef1: or r12d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141d8fefa: cmp r13d, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x141d8ff00: add edi, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x141d8ff05: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t564;

    // 0x141d8ff0f: and r13d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141d8ff12: or r13d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x141d8ff17: cmp dword ptr [rbp - 0x60], 0
    *(bytes<0>*)<sym> = t538;

    // 0x141d8ff1f: and edi, r14d
    *(bytes<0>*)<sym> = t567;

    // 0x141d8ff27: cmp ebx, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x141d8ff2d: or edx, edi
    *(bytes<0>*)<sym> = t569;

    // 0x141d8ff31: cmp ebx, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141d8ff38: mov r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t514;

    // 0x141d8ff3c: add r10d, r8d
    *(bytes<0>*)<sym> = t571;

    // 0x141d8ff3f: neg r10d
    *(bytes<0>*)<sym> = t572;

    // 0x141d8ff44: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t573;

    // 0x141d8ff4e: and ebx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x141d8ff51: or ebx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x141d8ff55: cmp r15d, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x141d8ff5f: test esi, esi
    *(bytes<0>*)<sym> = v6820;

    // 0x141d8ff65: and r8d, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x141d8ff68: or r8d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x141d8ff6b: add ebx, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x141d8ff6e: add ebx, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x141d8ff71: add eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t581;

    // 0x141d8ff74: add eax, r13d
    *(bytes<0>*)<sym> = t582;

    // 0x141d8ff77: add eax, edx
    *(bytes<0>*)<sym> = t583;

    // 0x141d8ff79: sub eax, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141d8ffac: mov qword ptr [r8], rdx
    *(uint64_t*)0x7fff001fee40 = v7233;

    // 0x141d8ffaf: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v7223;

    // 0x141d90020: mov qword ptr [r8 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v7333;

    // 0x141d9002b: mov qword ptr [r8 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t592;
    *(uint8_t*)0x7fff001fee96 = t593;
    *(uint8_t*)0x7fff001fee95 = t594;
    *(uint8_t*)0x7fff001fee94 = t595;
    *(uint8_t*)0x7fff001fee93 = t596;
    *(uint8_t*)0x7fff001fee92 = t597;
    *(uint8_t*)0x7fff001fee91 = t598;
    *(uint64_t*)0x7fff001fee90 = v7352;

    // 0x141d90040: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7369;

    // 0x141d90052: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7386;

    // 0x141d9006b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7411;

    // 0x141d90196: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7672;

    // 0x141d901b5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7707;

    // 0x141d90200: mov qword ptr [rcx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t599;
    *(uint8_t*)0x7fff001feece = t600;
    *(uint8_t*)0x7fff001feecd = t601;
    *(uint8_t*)0x7fff001feecc = t602;
    *(uint8_t*)0x7fff001feecb = t603;
    *(uint8_t*)0x7fff001feeca = t604;
    *(uint8_t*)0x7fff001feec9 = t605;
    *(uint64_t*)0x7fff001feec8 = v7795;

    // 0x141d9020e: shl esi, 0x1a
    *(bytes<0>*)<sym> = t606;

    // 0x141d90211: add esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t607;

    // 0x141d90228: mov qword ptr [rcx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v7849;

    // 0x141d90258: mov qword ptr [rcx + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v7900;

    // 0x141d90266: mov qword ptr [rcx + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v7919;

    // 0x141d90285: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t615;
    *(uint8_t*)0x7fff001fef96 = t616;
    *(uint8_t*)0x7fff001fef95 = t617;
    *(uint8_t*)0x7fff001fef94 = t618;
    *(uint8_t*)0x7fff001fef93 = t619;
    *(uint8_t*)0x7fff001fef92 = t620;
    *(uint8_t*)0x7fff001fef91 = t621;
    *(uint64_t*)0x7fff001fef90 = v7948;

    // 0x141d9039c: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t622;
    *(uint8_t*)0x7fff001fef9e = t623;
    *(uint8_t*)0x7fff001fef9d = t624;
    *(uint8_t*)0x7fff001fef9c = t625;
    *(uint8_t*)0x7fff001fef9b = t626;
    *(uint8_t*)0x7fff001fef9a = t627;
    *(uint8_t*)0x7fff001fef99 = t628;
    *(uint64_t*)0x7fff001fef98 = v8226;

    // 0x141d903b6: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t629;
    *(uint8_t*)0x7fff001fefb6 = t630;
    *(uint8_t*)0x7fff001fefb5 = t631;
    *(uint8_t*)0x7fff001fefb4 = t632;
    *(uint8_t*)0x7fff001fefb3 = t633;
    *(uint8_t*)0x7fff001fefb2 = t634;
    *(uint8_t*)0x7fff001fefb1 = t635;
    *(uint64_t*)0x7fff001fefb0 = v8263;

    // 0x141d903d4: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8308;

    // 0x141d9045c: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8455;

    // 0x141d9047e: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v8482;

    // 0x141d904b0: mov qword ptr [r10 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8537;

    // 0x141ff4073: push rbp
    *(uint8_t*)0x7fff001fee37 = t636;
    *(uint8_t*)0x7fff001fee36 = t637;
    *(uint8_t*)0x7fff001fee35 = t638;
    *(uint8_t*)0x7fff001fee34 = t639;
    *(uint8_t*)0x7fff001fee33 = t640;
    *(uint8_t*)0x7fff001fee32 = t641;
    *(uint8_t*)0x7fff001fee31 = t642;
    *(uint64_t*)0x7fff001fee30 = v8624;

    // 0x141ff408e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t643;
    *(uint8_t*)0x7fff001fecd6 = t644;
    *(uint8_t*)0x7fff001fecd5 = t645;
    *(uint8_t*)0x7fff001fecd4 = t646;
    *(uint8_t*)0x7fff001fecd3 = t647;
    *(uint8_t*)0x7fff001fecd2 = t648;
    *(uint8_t*)0x7fff001fecd1 = t649;
    *(uint64_t*)0x7fff001fecd0 = v8653;

    // 0x141ff40aa: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8670;

    // 0x141ff40bb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8690;

    // 0x141ff40c9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t650;
    *(uint8_t*)0x7fff001fedee = t651;
    *(uint8_t*)0x7fff001feded = t652;
    *(uint8_t*)0x7fff001fedec = t653;
    *(uint8_t*)0x7fff001fedeb = t654;
    *(uint8_t*)0x7fff001fedea = t655;
    *(uint8_t*)0x7fff001fede9 = t656;
    *(uint64_t*)0x7fff001fede8 = v8713;

    // 0x141ff40d9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdd3cefc1dc68ac97;

    // 0x141ff40df: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8751;

    // 0x141ff40f3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdd3cefc1dc68ac98;

    // 0x141ff4108: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8793;

    // 0x141ff4118: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaaefb9e2272c317e;

    // 0x141ff411e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8825;

    // 0x141ff412e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x592c4f35da1cd5d6;

    // 0x141ff4134: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8855;

    // 0x141ff41b3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x2f;
    *(uint8_t*)0x7fff001fedc6 = 0xa5;
    *(uint8_t*)0x7fff001fedc5 = 0x7;
    *(uint8_t*)0x7fff001fedc4 = 0xb3;
    *(uint8_t*)0x7fff001fedc3 = 0x6d;
    *(uint8_t*)0x7fff001fedc2 = 0xa2;
    *(uint8_t*)0x7fff001fedc1 = 0x27;
    *(uint64_t*)0x7fff001fedc0 = v8994;

    // 0x141ff41ba: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9012;

    // 0x141ff41ce: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8925;

    // 0x141ff41f7: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0xf;
    *(uint8_t*)0x7fff001fed44 = 0x6b;
    *(uint8_t*)0x7fff001fed43 = 0xea;
    *(uint8_t*)0x7fff001fed42 = 0xf1;
    *(uint8_t*)0x7fff001fed41 = 0x1c;
    *(uint64_t*)0x7fff001fed40 = v8963;

    // 0x141ff420d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9116;

    // 0x141ff4214: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9134;

    // 0x141ff4249: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t657;
    *(uint8_t*)0x7fff001fed1e = t658;
    *(uint8_t*)0x7fff001fed1d = t659;
    *(uint8_t*)0x7fff001fed1c = t660;
    *(uint8_t*)0x7fff001fed1b = t661;
    *(uint8_t*)0x7fff001fed1a = t662;
    *(uint8_t*)0x7fff001fed19 = t663;
    *(uint64_t*)0x7fff001fed18 = v9198;

    // 0x141ff42cc: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t664;
    *(uint8_t*)0x7fff001fed4e = t665;
    *(uint8_t*)0x7fff001fed4d = t666;
    *(uint8_t*)0x7fff001fed4c = t667;
    *(uint8_t*)0x7fff001fed4b = t668;
    *(uint8_t*)0x7fff001fed4a = t669;
    *(uint8_t*)0x7fff001fed49 = t670;
    *(uint64_t*)0x7fff001fed48 = v9228;

    // 0x141ff4302: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t671;
    *(uint8_t*)0x7fff001fedd6 = t672;
    *(uint8_t*)0x7fff001fedd5 = t673;
    *(uint8_t*)0x7fff001fedd4 = t674;
    *(uint8_t*)0x7fff001fedd3 = t675;
    *(uint8_t*)0x7fff001fedd2 = t676;
    *(uint8_t*)0x7fff001fedd1 = t677;
    *(uint64_t*)0x7fff001fedd0 = v9324;

    // 0x141ff4361: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t678;
    *(uint8_t*)0x7fff001fee2f = t678;

    // 0x141ff4374: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1280d67804a2e271;

    // 0x141ff437a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v9560;

    // 0x141ff43fa: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t679;
    *(uint8_t*)0x7fff001fed66 = t680;
    *(uint8_t*)0x7fff001fed65 = t681;
    *(uint8_t*)0x7fff001fed64 = t682;
    *(uint8_t*)0x7fff001fed63 = t683;
    *(uint8_t*)0x7fff001fed62 = t684;
    *(uint8_t*)0x7fff001fed61 = t685;
    *(uint64_t*)0x7fff001fed60 = v9577;

    // 0x141ff4432: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8781;

    // 0x141ff443c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9786;

    // 0x141ff4443: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9804;

    // 0x141ff4493: cmp r15, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x141ff44a3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9923;

    // 0x141ff44ee: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v8614;

    // 0x141ff45ac: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10240;

    // 0x141ff45b5: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v10258;

    // 0x141ff45bd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10276;

    // 0x141ff45c7: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10289;

    // 0x141ff45d4: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v10304;

    // 0x141ff45df: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v10322;

    // 0x141ff45f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10344;

    // 0x141ff4635: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10408;

    // 0x141ff463f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x6c;
    *(uint8_t*)0x7fff001fed6e = 0x64;
    *(uint8_t*)0x7fff001fed6d = 0xaa;
    *(uint8_t*)0x7fff001fed6c = 0x57;
    *(uint8_t*)0x7fff001fed6b = 0xc4;
    *(uint8_t*)0x7fff001fed6a = 0xe4;
    *(uint8_t*)0x7fff001fed69 = 0x1f;
    *(uint64_t*)0x7fff001fed68 = v10423;

    // 0x141ff464a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t687;
    *(uint8_t*)0x7fff001fee0e = t688;
    *(uint8_t*)0x7fff001fee0d = t689;
    *(uint8_t*)0x7fff001fee0c = t690;
    *(uint8_t*)0x7fff001fee0b = t691;
    *(uint8_t*)0x7fff001fee0a = t692;
    *(uint8_t*)0x7fff001fee09 = t693;
    *(uint64_t*)0x7fff001fee08 = v10436;

    // 0x141ff4652: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t694;
    *(uint8_t*)0x7fff001fed3e = t695;
    *(uint8_t*)0x7fff001fed3d = t696;
    *(uint8_t*)0x7fff001fed3c = t697;
    *(uint8_t*)0x7fff001fed3b = t698;
    *(uint8_t*)0x7fff001fed3a = t699;
    *(uint8_t*)0x7fff001fed39 = t700;
    *(uint64_t*)0x7fff001fed38 = v10449;

    // 0x141ff465d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb4;
    *(uint8_t*)0x7fff001fed86 = 0xc5;
    *(uint8_t*)0x7fff001fed85 = 0x7a;
    *(uint8_t*)0x7fff001fed84 = 0x2d;
    *(uint8_t*)0x7fff001fed83 = 0x5f;
    *(uint8_t*)0x7fff001fed82 = 0x12;
    *(uint8_t*)0x7fff001fed81 = 0x34;
    *(uint64_t*)0x7fff001fed80 = v10462;

    // 0x141ff466b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t701;
    *(uint8_t*)0x7fff001fed2e = t702;
    *(uint8_t*)0x7fff001fed2d = t703;
    *(uint8_t*)0x7fff001fed2c = t704;
    *(uint8_t*)0x7fff001fed2b = t705;
    *(uint8_t*)0x7fff001fed2a = t706;
    *(uint8_t*)0x7fff001fed29 = t707;
    *(uint64_t*)0x7fff001fed28 = v10475;

    // 0x141ff4687: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t708;
    *(uint8_t*)0x7fff001fed26 = t709;
    *(uint8_t*)0x7fff001fed25 = t710;
    *(uint8_t*)0x7fff001fed24 = t711;
    *(uint8_t*)0x7fff001fed23 = t712;
    *(uint8_t*)0x7fff001fed22 = t713;
    *(uint8_t*)0x7fff001fed21 = t714;
    *(uint64_t*)0x7fff001fed20 = v10492;

    // 0x141ff4695: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t715;
    *(uint8_t*)0x7fff001fed06 = t716;
    *(uint8_t*)0x7fff001fed05 = t717;
    *(uint8_t*)0x7fff001fed04 = t718;
    *(uint8_t*)0x7fff001fed03 = t719;
    *(uint8_t*)0x7fff001fed02 = t720;
    *(uint8_t*)0x7fff001fed01 = t721;
    *(uint64_t*)0x7fff001fed00 = v10505;

    // 0x141ff46a3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10518;

    // 0x141ff46b1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t722;
    *(uint8_t*)0x7fff001fece6 = t723;
    *(uint8_t*)0x7fff001fece5 = t724;
    *(uint8_t*)0x7fff001fece4 = t725;
    *(uint8_t*)0x7fff001fece3 = t726;
    *(uint8_t*)0x7fff001fece2 = t727;
    *(uint8_t*)0x7fff001fece1 = t728;
    *(uint64_t*)0x7fff001fece0 = v10531;

    // 0x141ff46bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x1e;
    *(uint8_t*)0x7fff001fed0e = 0xcf;
    *(uint8_t*)0x7fff001fed0d = 0x5c;
    *(uint8_t*)0x7fff001fed0c = 0xbe;
    *(uint8_t*)0x7fff001fed0b = 0x55;
    *(uint8_t*)0x7fff001fed0a = 0x8a;
    *(uint8_t*)0x7fff001fed09 = 0xd;
    *(uint64_t*)0x7fff001fed08 = v10544;

    // 0x141ff46d2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10561;

    // 0x141ff4722: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10639;

    // 0x141ff477d: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v10490;

    // 0x141ff47a0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10797;

    // 0x141ff47fe: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x1f;
    *(uint8_t*)0x7fff001fed8e = 0xda;
    *(uint8_t*)0x7fff001fed8d = 0x38;
    *(uint8_t*)0x7fff001fed8c = 0xdb;
    *(uint8_t*)0x7fff001fed8b = 0x50;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0x50;
    *(uint64_t*)0x7fff001fed88 = v8666;

    // 0x141ff483c: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10980;

    // 0x141ff4877: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x6e;
    *(uint8_t*)0x7fff001fedbd = 0xc4;
    *(uint8_t*)0x7fff001fedbc = 0xe3;
    *(uint8_t*)0x7fff001fedbb = 0xf5;
    *(uint8_t*)0x7fff001fedba = 0x85;
    *(uint8_t*)0x7fff001fedb9 = 0xd8;
    *(uint64_t*)0x7fff001fedb8 = v11052;

    // 0x141ff48d7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11100;

    // 0x141ff49ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xc7;
    *(uint8_t*)0x7fff001fee16 = 0x38;
    *(uint8_t*)0x7fff001fee15 = 0x43;
    *(uint8_t*)0x7fff001fee14 = 0xa0;
    *(uint8_t*)0x7fff001fee13 = 0x5a;
    *(uint8_t*)0x7fff001fee12 = 0x5;
    *(uint8_t*)0x7fff001fee11 = 0xfa;
    *(uint64_t*)0x7fff001fee10 = v11492;

    // 0x141ff4a33: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11565;

    // 0x141ff4a3e: mov eax, edx
    *(bytes<0>*)<sym> = t729;

    // 0x141ff4a47: and eax, esi
    *(bytes<0>*)<sym> = t730;

    // 0x141ff4a49: add eax, eax
    *(bytes<0>*)<sym> = t731;

    // 0x141ff4a4b: lea ecx, [rdx + rsi]
    *(bytes<0>*)<sym> = t732;

    // 0x141ff4a53: sub ecx, eax
    *(bytes<0>*)<sym> = t733;

    // 0x141ff4a63: and esi, eax
    *(bytes<0>*)<sym> = t734;

    // 0x141ff4a73: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t735;
    *(uint8_t*)0x7fff001fee0e = t736;
    *(uint8_t*)0x7fff001fee0d = t737;
    *(uint8_t*)0x7fff001fee0c = t738;
    *(uint8_t*)0x7fff001fee0b = t739;
    *(uint8_t*)0x7fff001fee0a = t740;
    *(uint8_t*)0x7fff001fee09 = t741;
    *(uint64_t*)0x7fff001fee08 = v11667;

    // 0x141ff4a7b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11686;

    // 0x141ff4a83: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11704;

    // 0x141ff4a90: mov eax, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x141ff4a93: and eax, r9d
    *(bytes<0>*)<sym> = t743;

    // 0x141ff4a96: and edx, r9d
    *(bytes<0>*)<sym> = t744;

    // 0x141ff4a99: and ecx, r9d
    *(bytes<0>*)<sym> = t745;

    // 0x141ff4aad: mov r15d, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x141ff4ab0: and r15d, r9d
    *(bytes<0>*)<sym> = t747;

    // 0x141ff4ab3: add ebx, r11d
    *(bytes<0>*)<sym> = t748;

    // 0x141ff4ab9: cmp eax, edx
    *(bytes<0>*)<sym> = t749;

    // 0x141ff4ac1: cmp ecx, edx
    *(bytes<0>*)<sym> = t750;

    // 0x141ff4ac6: add ebx, r13d
    *(bytes<0>*)<sym> = t751;

    // 0x141ff4acc: and r8d, r9d
    *(bytes<0>*)<sym> = t752;

    // 0x141ff4acf: sub ebx, esi
    *(bytes<0>*)<sym> = t753;

    // 0x141ff4ad1: sub ebx, eax
    *(bytes<0>*)<sym> = t754;

    // 0x141ff4ad6: and r14d, r9d
    *(bytes<0>*)<sym> = t755;

    // 0x141ff4af1: and edi, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x141ff4b01: cmp r15d, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x141ff4b07: add r11d, r13d
    *(bytes<0>*)<sym> = t758;

    // 0x141ff4b0a: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t759;

    // 0x141ff4b1b: cmp r14d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x141ff4b21: add esi, eax
    *(bytes<0>*)<sym> = t761;

    // 0x141ff4b23: neg esi
    *(bytes<0>*)<sym> = t762;

    // 0x141ff4b25: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t763;

    // 0x141ff4b4c: movzx ecx, cl
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x141ff4b87: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12144;

    // 0x141ff4b92: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12162;

    // 0x141ff4ba8: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0xc7;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0x43;
    *(uint8_t*)0x7fff001fee44 = 0xa0;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x5;
    *(uint8_t*)0x7fff001fee41 = 0xfa;
    *(uint64_t*)0x7fff001fee40 = v12194;

    // 0x141ff4bab: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12184;

    // 0x141ff4bd8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12241;

    // 0x141ff4be2: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t766;
    *(uint8_t*)0x7fff001fee76 = t767;
    *(uint8_t*)0x7fff001fee75 = t768;
    *(uint8_t*)0x7fff001fee74 = t769;
    *(uint8_t*)0x7fff001fee73 = t770;
    *(uint8_t*)0x7fff001fee72 = t771;
    *(uint8_t*)0x7fff001fee71 = t772;
    *(uint64_t*)0x7fff001fee70 = v12265;

    // 0x141ff4c43: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12336;

    // 0x141ff4c54: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12367;

    // 0x141ff4ca0: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t773;
    *(uint8_t*)0x7fff001fee96 = t774;
    *(uint8_t*)0x7fff001fee95 = t775;
    *(uint8_t*)0x7fff001fee94 = t776;
    *(uint8_t*)0x7fff001fee93 = t777;
    *(uint8_t*)0x7fff001fee92 = t778;
    *(uint8_t*)0x7fff001fee91 = t779;
    *(uint64_t*)0x7fff001fee90 = v12450;

    // 0x141ff4cf4: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t780;
    *(uint8_t*)0x7fff001feece = t781;
    *(uint8_t*)0x7fff001feecd = t782;
    *(uint8_t*)0x7fff001feecc = t783;
    *(uint8_t*)0x7fff001feecb = t784;
    *(uint8_t*)0x7fff001feeca = t785;
    *(uint8_t*)0x7fff001feec9 = t786;
    *(uint64_t*)0x7fff001feec8 = v12545;

    // 0x141ff4d26: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff4d36: cmp r8, rdx
    *(bytes<0>*)<sym> = v12592;

    // 0x141ff4d84: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12721;

    // 0x141ff4e38: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12907;

    // 0x141ff4e86: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v13009;

    // 0x141ff4ea6: mov qword ptr [rbx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13044;

    // 0x141ff4ec5: mov qword ptr [rbx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t787;
    *(uint8_t*)0x7fff001fef46 = t788;
    *(uint8_t*)0x7fff001fef45 = t789;
    *(uint8_t*)0x7fff001fef44 = t790;
    *(uint8_t*)0x7fff001fef43 = t791;
    *(uint8_t*)0x7fff001fef42 = t792;
    *(uint8_t*)0x7fff001fef41 = t793;
    *(uint64_t*)0x7fff001fef40 = v13079;

    // 0x141ff4ed3: mov qword ptr [rbx + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13098;

    // 0x141ff4ee8: movzx ecx, bl
    *(bytes<0>*)<sym> = t794;
    *(bytes<0>*)<sym> = t795;

    // 0x141ff4f18: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t796;
    *(uint8_t*)0x7fff001fef66 = t797;
    *(uint8_t*)0x7fff001fef65 = t798;
    *(uint8_t*)0x7fff001fef64 = t799;
    *(uint8_t*)0x7fff001fef63 = t800;
    *(uint8_t*)0x7fff001fef62 = t801;
    *(uint8_t*)0x7fff001fef61 = t802;
    *(uint64_t*)0x7fff001fef60 = v13165;

    // 0x141ff4f97: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13289;

    // 0x141ff500f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13422;

    // 0x141ff5049: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13479;

    // 0x141ff505b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13498;

    // 0x141ff506d: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13511;

    // 0x141ff5082: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v13526;

    // 0x1403c4cfc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403c4d01;

    // 0x1403c4d09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4d0d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t803;
    *(uint8_t*)0x7fff001feff6 = t804;
    *(uint8_t*)0x7fff001feff5 = t805;
    *(uint8_t*)0x7fff001feff4 = t806;
    *(uint8_t*)0x7fff001feff3 = t807;
    *(uint8_t*)0x7fff001feff2 = t808;
    *(uint8_t*)0x7fff001feff1 = t809;
    *(uint64_t*)0x7fff001feff0 = v13671;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t810;
    *(uint8_t*)0x7fff001fefee = t811;
    *(uint8_t*)0x7fff001fefed = t812;
    *(uint8_t*)0x7fff001fefec = t813;
    *(uint8_t*)0x7fff001fefeb = t814;
    *(uint8_t*)0x7fff001fefea = t815;
    *(uint8_t*)0x7fff001fefe9 = t816;
    *(uint64_t*)0x7fff001fefe8 = v13679;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t817;
    *(uint8_t*)0x7fff001fefe6 = t818;
    *(uint8_t*)0x7fff001fefe5 = t819;
    *(uint8_t*)0x7fff001fefe4 = t820;
    *(uint8_t*)0x7fff001fefe3 = t821;
    *(uint8_t*)0x7fff001fefe2 = t822;
    *(uint8_t*)0x7fff001fefe1 = t823;
    *(uint64_t*)0x7fff001fefe0 = v13711;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t824;
    *(uint8_t*)0x7fff001fefde = t825;
    *(uint8_t*)0x7fff001fefdd = t826;
    *(uint8_t*)0x7fff001fefdc = t827;
    *(uint8_t*)0x7fff001fefdb = t828;
    *(uint8_t*)0x7fff001fefda = t829;
    *(uint8_t*)0x7fff001fefd9 = t830;
    *(uint64_t*)0x7fff001fefd8 = v13709;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd2546c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
