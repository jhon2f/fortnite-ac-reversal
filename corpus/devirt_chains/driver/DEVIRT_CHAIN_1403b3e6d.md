# Devirtualized pseudocode — chain driver_1403b3e6d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b3e6d` |
| seed | `0x41f9ac78454e7a41` |
| insns_emulated | `3458` |
| expected_insns | `943` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 927 |
| raw mem_writes | 5995 |
| stmts after lifting | 2174 |
| constant-only writes before fold | 1311 |
| constant-only writes after fold  | 1311 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 718 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258f4
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3638)
    t2 = (v5630 & v5632)
    t3 = (v5634 + v5634)
    t4 = (v5649 + v5632)
    t5 = (v5651 - v5641)
    t6 = (v5695 & v5697)
    t7 = (v5659 & v5697)
    t8 = (v5713 >> 0x26)
    t9 = (v5722 >> 0x25)
   t10 = zext<?>(v5731)
   t11 = zext<?>(v5734)
   t12 = zext<?>(v5750)
   t13 = (v5661 & v5697)
   t14 = zext<?>(v5774)
   t15 = zext<?>(v5783)
   t16 = (v5784 << 0x26)
   t17 = (v5792 | v5759)
   t18 = (v5806 * v5799)
   t19 = (v5882 - v5884)
   t20 = (v5936 >> 0x39)
   t21 = (v5956 - v5916)
   t22 = (v5970 * v5938)
   t23 = (v5972 - v5916)
   t24 = (v6120 & v5632)
   t25 = (v6122 + v6122)
   t26 = (v5632 + v6137)
   t27 = (v6139 - v6129)
   t28 = (v6141 & v6151)
   t29 = (v6160 >> 0x24)
   t30 = zext<?>(v6169)
   t31 = zext<?>(v6185)
   t32 = (v6143 & v6151)
   t33 = zext<?>(v6209)
   t34 = zext<?>(v6218)
   t35 = (v6219 << 0x25)
   t36 = (v6227 | v6194)
   t37 = (v5632 - v6234)
   t38 = concat(extract<63:8>(v6194), 0x26)
   t39 = concat(extract<63:8>(v6194), 0x27)
   t40 = zext<?>(v6333)
   t41 = zext<?>(v6341)
   t42 = (v6323 + v6234)
   t43 = zext<?>(v6373)
   t44 = (v6388 >> 0x1d)
   t45 = zext<?>(v6415)
   t46 = zext<?>(v6418)
   t47 = concat(0x0, (((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v6460)
   t50 = zext<?>(v6471)
   t51 = zext<?>(v6479)
   t52 = zext<?>(v6488)
   t53 = zext<?>(v6497)
   t54 = (v6489 << 0x1d)
   t55 = (v6331 >> 0x3a)
   t56 = concat(0x0, extract<7:0>(v6526))
   t57 = concat(0x0, (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v6552)
   t59 = concat(extract<63:8>(v6553), ((v6566 == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, ((((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, (((((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) | (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0)))
   t62 = concat(extract<63:8>(v6472), (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6657)
   t64 = zext<?>(v6666)
   t65 = concat(extract<63:8>(v6667), ((v6680 == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, (extract<7:0>(v6526) + (((((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) | (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0))))
   t67 = concat(0x0, ((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6680 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, (((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6680 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0)))
   t69 = concat(0x0, ((((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6680 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6526)))
   t70 = concat(0x0, ((extract<7:0>(v6526) + (((((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) | (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0))) - ((((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6680 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6526))))
   t71 = (v6730 & v6512)
   t72 = zext<?>(v6740)
   t73 = (v6741 << 0x3a)
   t74 = (v6732 | v6743)
   t75 = (v6757 - v6750)
   t76 = (v6781 - v6771)
   t77 = (v6783 - v6771)
   t78 = (v6967 * v6969)
   t79 = (v6969 - v6975)
   t80 = (v6971 - v6975)
   t81 = (v7708 * v7706)
   t82 = (v7714 >> 0x20)
   t83 = (v7723 >> 0x3c)
   t84 = (v7716 >> (zext<64>(extract<7:0>(v7725)) & 0x3f))
   t85 = (v7732 ^ v7710)
   t86 = (v7741 * v7706)
   t87 = (v7748 ^ v7702)
   t88 = (v7773 * v7752)
   t89 = -(v7775)
   t90 = (v7791 * v7752)
   t91 = (v7797 ^ v7702)
   t92 = (v7799 ^ v7793)
   t93 = (v7813 * v7752)
   t94 = (v7819 - v7815)
   t95 = extract<63:56>(v2048)
   t96 = extract<55:48>(v2048)
   t97 = extract<47:40>(v2048)
   t98 = extract<39:32>(v2048)
   t99 = extract<31:24>(v2048)
  t100 = extract<23:16>(v2048)
  t101 = extract<15:8>(v2048)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2054)
  t110 = extract<55:48>(v2054)
  t111 = extract<47:40>(v2054)
  t112 = extract<39:32>(v2054)
  t113 = extract<31:24>(v2054)
  t114 = extract<23:16>(v2054)
  t115 = extract<15:8>(v2054)
  t116 = extract<63:56>(v2058)
  t117 = extract<55:48>(v2058)
  t118 = extract<47:40>(v2058)
  t119 = extract<39:32>(v2058)
  t120 = extract<31:24>(v2058)
  t121 = extract<23:16>(v2058)
  t122 = extract<15:8>(v2058)
  t123 = extract<63:56>(v2056)
  t124 = extract<55:48>(v2056)
  t125 = extract<47:40>(v2056)
  t126 = extract<39:32>(v2056)
  t127 = extract<31:24>(v2056)
  t128 = extract<23:16>(v2056)
  t129 = extract<15:8>(v2056)
  t130 = extract<63:56>(v2051)
  t131 = extract<55:48>(v2051)
  t132 = extract<47:40>(v2051)
  t133 = extract<39:32>(v2051)
  t134 = extract<31:24>(v2051)
  t135 = extract<23:16>(v2051)
  t136 = extract<15:8>(v2051)
  t137 = extract<63:56>(v2053)
  t138 = extract<55:48>(v2053)
  t139 = extract<47:40>(v2053)
  t140 = extract<39:32>(v2053)
  t141 = extract<31:24>(v2053)
  t142 = extract<23:16>(v2053)
  t143 = extract<15:8>(v2053)
  t144 = extract<63:56>(v2055)
  t145 = extract<55:48>(v2055)
  t146 = extract<47:40>(v2055)
  t147 = extract<39:32>(v2055)
  t148 = extract<31:24>(v2055)
  t149 = extract<23:16>(v2055)
  t150 = extract<15:8>(v2055)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2403)
  t159 = extract<55:48>(v2403)
  t160 = extract<47:40>(v2403)
  t161 = extract<39:32>(v2403)
  t162 = extract<31:24>(v2403)
  t163 = extract<23:16>(v2403)
  t164 = extract<15:8>(v2403)
  t165 = extract<63:56>(v2059)
  t166 = extract<55:48>(v2059)
  t167 = extract<47:40>(v2059)
  t168 = extract<39:32>(v2059)
  t169 = extract<31:24>(v2059)
  t170 = extract<23:16>(v2059)
  t171 = extract<15:8>(v2059)
  t172 = extract<63:56>(v2049)
  t173 = extract<55:48>(v2049)
  t174 = extract<47:40>(v2049)
  t175 = extract<39:32>(v2049)
  t176 = extract<31:24>(v2049)
  t177 = extract<23:16>(v2049)
  t178 = extract<15:8>(v2049)
  t179 = extract<63:56>(v3070)
  t180 = extract<55:48>(v3070)
  t181 = extract<47:40>(v3070)
  t182 = extract<39:32>(v3070)
  t183 = extract<31:24>(v3070)
  t184 = extract<23:16>(v3070)
  t185 = extract<15:8>(v3070)
  t186 = extract<63:56>(v3083)
  t187 = extract<55:48>(v3083)
  t188 = extract<47:40>(v3083)
  t189 = extract<39:32>(v3083)
  t190 = extract<31:24>(v3083)
  t191 = extract<23:16>(v3083)
  t192 = extract<15:8>(v3083)
  t193 = extract<63:56>(v3109)
  t194 = extract<55:48>(v3109)
  t195 = extract<47:40>(v3109)
  t196 = extract<39:32>(v3109)
  t197 = extract<31:24>(v3109)
  t198 = extract<23:16>(v3109)
  t199 = extract<15:8>(v3109)
  t200 = extract<63:56>(v3122)
  t201 = extract<55:48>(v3122)
  t202 = extract<47:40>(v3122)
  t203 = extract<39:32>(v3122)
  t204 = extract<31:24>(v3122)
  t205 = extract<23:16>(v3122)
  t206 = extract<15:8>(v3122)
  t207 = extract<63:56>(v3135)
  t208 = extract<55:48>(v3135)
  t209 = extract<47:40>(v3135)
  t210 = extract<39:32>(v3135)
  t211 = extract<31:24>(v3135)
  t212 = extract<23:16>(v3135)
  t213 = extract<15:8>(v3135)
  t214 = extract<63:56>(v3150)
  t215 = extract<55:48>(v3150)
  t216 = extract<47:40>(v3150)
  t217 = extract<39:32>(v3150)
  t218 = extract<31:24>(v3150)
  t219 = extract<23:16>(v3150)
  t220 = extract<15:8>(v3150)
  t221 = extract<63:56>(v3163)
  t222 = extract<55:48>(v3163)
  t223 = extract<47:40>(v3163)
  t224 = extract<39:32>(v3163)
  t225 = extract<31:24>(v3163)
  t226 = extract<23:16>(v3163)
  t227 = extract<15:8>(v3163)
  t228 = extract<63:56>(v3176)
  t229 = extract<55:48>(v3176)
  t230 = extract<47:40>(v3176)
  t231 = extract<39:32>(v3176)
  t232 = extract<31:24>(v3176)
  t233 = extract<23:16>(v3176)
  t234 = extract<15:8>(v3176)
  t235 = extract<63:56>(v3189)
  t236 = extract<55:48>(v3189)
  t237 = extract<47:40>(v3189)
  t238 = extract<39:32>(v3189)
  t239 = extract<31:24>(v3189)
  t240 = extract<23:16>(v3189)
  t241 = extract<15:8>(v3189)
  t242 = extract<63:56>(v3148)
  t243 = extract<55:48>(v3148)
  t244 = extract<47:40>(v3148)
  t245 = extract<39:32>(v3148)
  t246 = extract<31:24>(v3148)
  t247 = extract<23:16>(v3148)
  t248 = extract<15:8>(v3148)
  t249 = extract<63:56>(v3579)
  t250 = extract<55:48>(v3579)
  t251 = extract<47:40>(v3579)
  t252 = extract<39:32>(v3579)
  t253 = extract<31:24>(v3579)
  t254 = extract<23:16>(v3579)
  t255 = extract<15:8>(v3579)
  t256 = (extract<31:0>(v3636) & 0xf5acaad)
  t257 = extract<63:56>(v3639)
  t258 = extract<55:48>(v3639)
  t259 = extract<47:40>(v3639)
  t260 = extract<39:32>(v3639)
  t261 = extract<31:24>(v3638)
  t262 = extract<23:16>(v3638)
  t263 = extract<15:8>(v3638)
  t264 = extract<31:0>(v5724)
  t265 = (v5731 & 0x15323cb)
  t266 = (v5706 - v5699)
  t267 = (extract<31:0>(v5715) + zext<?>(v5744))
  t268 = (v5706 - v5759)
  t269 = (v5750 - (v5734 + zext<?>(v5768)))
  t270 = (v5774 + 0x2a991e5)
  t271 = extract<63:56>(v5938)
  t272 = extract<55:48>(v5938)
  t273 = extract<47:40>(v5938)
  t274 = extract<39:32>(v5938)
  t275 = extract<31:24>(v5938)
  t276 = extract<23:16>(v5938)
  t277 = extract<15:8>(v5938)
  t278 = extract<63:56>(v6045)
  t279 = extract<55:48>(v6045)
  t280 = extract<47:40>(v6045)
  t281 = extract<39:32>(v6045)
  t282 = extract<31:24>(v6045)
  t283 = extract<23:16>(v6045)
  t284 = extract<15:8>(v6045)
  t285 = (extract<31:0>(v6162) & 0x3cf305d)
  t286 = (v6153 - v6137)
  t287 = (extract<31:0>(v5724) + zext<?>(v6179))
  t288 = (v6153 - v6194)
  t289 = (v6185 - (v6169 + zext<?>(v6203)))
  t290 = (v6209 + 0x5e7982e)
  t291 = extract<63:56>(v6234)
  t292 = extract<55:48>(v6234)
  t293 = extract<47:40>(v6234)
  t294 = extract<39:32>(v6234)
  t295 = extract<31:24>(v6234)
  t296 = extract<23:16>(v6234)
  t297 = extract<15:8>(v6234)
  t298 = extract<31:0>(v6331)
  t299 = (v6341 & 0x1fffffff)
  t300 = extract<31:0>(v6390)
  t301 = -(v6373)
  t302 = (v6415 + extract<31:0>(v6441))
  t303 = (v6460 & 0x1fffffff)
  t304 = (v6460 - v6418)
  t305 = (v6479 - extract<31:0>(v6458))
  t306 = (0x1fffffff & v6488)
  t307 = -(v6471)
  t308 = (extract<31:0>(v6390) + extract<31:0>(v6441))
  t309 = (v6552 & 0x1fffffff)
  t310 = (v6497 - v6471)
  t311 = extract<63:56>(v6618)
  t312 = extract<55:48>(v6618)
  t313 = extract<47:40>(v6618)
  t314 = extract<39:32>(v6618)
  t315 = extract<31:24>(v6618)
  t316 = extract<23:16>(v6618)
  t317 = extract<15:8>(v6618)
  t318 = extract<63:56>(v6354)
  t319 = extract<55:48>(v6354)
  t320 = extract<47:40>(v6354)
  t321 = extract<39:32>(v6354)
  t322 = extract<31:24>(v6354)
  t323 = extract<23:16>(v6354)
  t324 = extract<15:8>(v6354)
  t325 = (v6418 + extract<31:0>(v6458))
  t326 = -(v6657)
  t327 = (v6666 & 0x1fffffff)
  t328 = ((extract<7:0>(v6526) + (((((~(v6435) & ~(v6439)) == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)) | (((~(v6544) & ~(v6548)) == 1) ? 0x1 : 0x0))) - ((((((~(v6452) & ~(v6456)) == 1) ? 0x1 : 0x0) & ((v6680 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6526)))
  t329 = zext<?>(v6739)
  t330 = extract<63:56>(v6831)
  t331 = extract<55:48>(v6831)
  t332 = extract<47:40>(v6831)
  t333 = extract<39:32>(v6831)
  t334 = extract<31:24>(v6831)
  t335 = extract<23:16>(v6831)
  t336 = extract<15:8>(v6831)
  t337 = extract<63:56>(v7017)
  t338 = extract<55:48>(v7017)
  t339 = extract<47:40>(v7017)
  t340 = extract<39:32>(v7017)
  t341 = extract<31:24>(v7017)
  t342 = extract<23:16>(v7017)
  t343 = extract<15:8>(v7017)
  t344 = extract<63:56>(v7580)
  t345 = extract<55:48>(v7580)
  t346 = extract<47:40>(v7580)
  t347 = extract<39:32>(v7580)
  t348 = extract<31:24>(v7580)
  t349 = extract<23:16>(v7580)
  t350 = extract<15:8>(v7580)
  t351 = extract<63:56>(v7588)
  t352 = extract<55:48>(v7588)
  t353 = extract<47:40>(v7588)
  t354 = extract<39:32>(v7588)
  t355 = extract<31:24>(v7588)
  t356 = extract<23:16>(v7588)
  t357 = extract<15:8>(v7588)
  t358 = extract<63:56>(v7620)
  t359 = extract<55:48>(v7620)
  t360 = extract<47:40>(v7620)
  t361 = extract<39:32>(v7620)
  t362 = extract<31:24>(v7620)
  t363 = extract<23:16>(v7620)
  t364 = extract<15:8>(v7620)
  t365 = extract<63:56>(v7618)
  t366 = extract<55:48>(v7618)
  t367 = extract<47:40>(v7618)
  t368 = extract<39:32>(v7618)
  t369 = extract<31:24>(v7618)
  t370 = extract<23:16>(v7618)
  t371 = extract<15:8>(v7618)
  t372 = extract<7:0>(v7766)
  t373 = (0x2 * extract<7:0>(v7766))
  t374 = (0x3 * extract<7:0>(v7766))
  t375 = (0x4 * extract<7:0>(v7766))
  t376 = (0x5 * extract<7:0>(v7766))
  t377 = (0x6 * extract<7:0>(v7766))
  t378 = (0x7 * extract<7:0>(v7766))
  t379 = (0x8 * extract<7:0>(v7766))
  t380 = (0x9 * extract<7:0>(v7766))
  t381 = (0xa * extract<7:0>(v7766))
  t382 = (0xb * extract<7:0>(v7766))
  t383 = (0xc * extract<7:0>(v7766))
  t384 = (0xd * extract<7:0>(v7766))
  t385 = (0xe * extract<7:0>(v7766))
  t386 = (0xf * extract<7:0>(v7766))
  t387 = (0x10 * extract<7:0>(v7766))
  t388 = (0x11 * extract<7:0>(v7766))
  t389 = (0x12 * extract<7:0>(v7766))
  t390 = (0x13 * extract<7:0>(v7766))
  t391 = (0x14 * extract<7:0>(v7766))
  t392 = (0x15 * extract<7:0>(v7766))
  t393 = (0x16 * extract<7:0>(v7766))
  t394 = (0x17 * extract<7:0>(v7766))
  t395 = (0x18 * extract<7:0>(v7766))
  t396 = (0x19 * extract<7:0>(v7766))
  t397 = (0x1a * extract<7:0>(v7766))
  t398 = (0x1b * extract<7:0>(v7766))
  t399 = (0x1c * extract<7:0>(v7766))
  t400 = (0x1d * extract<7:0>(v7766))
  t401 = (0x1e * extract<7:0>(v7766))
  t402 = (0x1f * extract<7:0>(v7766))
  t403 = (0x20 * extract<7:0>(v7766))
  t404 = (0x21 * extract<7:0>(v7766))
  t405 = (0x22 * extract<7:0>(v7766))
  t406 = (0x23 * extract<7:0>(v7766))
  t407 = (0x24 * extract<7:0>(v7766))
  t408 = (0x25 * extract<7:0>(v7766))
  t409 = (0x26 * extract<7:0>(v7766))
  t410 = (0x27 * extract<7:0>(v7766))
  t411 = (0x28 * extract<7:0>(v7766))
  t412 = (0x29 * extract<7:0>(v7766))
  t413 = (0x2a * extract<7:0>(v7766))
  t414 = (0x2b * extract<7:0>(v7766))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428191ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141742675: mov rbp, rsp
    rbp = v2770;

    // 0x14174267f: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141742687: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141742696: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1417426cd: mov r15, rax
    r15 = v2818;

    // 0x141742706: sub rdi, rbx
    rdi = v2907;

    // 0x141742725: add rbx, r10
    rbx = v2811;

    // 0x141742735: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14174274a: sub r10, rdi
    r10 = v3003;

    // 0x14174275d: add rbx, rdi
    rbx = v3029;

    // 0x141742764: add rbx, r8
    rbx = v3037;

    // 0x141742767: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141742772: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14174277b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14174278d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141742796: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1417427a5: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1417427b4: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1417427bc: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1417427c8: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1417427d7: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1417427e3: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141742824: sub rdx, rcx
    rdx = v3237;

    // 0x14174282b: mov r8, r14
    r8 = v3204;

    // 0x14174283b: lea r15, [r14 + rax]
    r15 = v3277;

    // 0x14174285d: sub rbx, rcx
    rbx = v3314;

    // 0x141742860: add rbx, r8
    rbx = v3329;

    // 0x14174286d: add r10, rcx
    r10 = v3345;

    // 0x141742870: sub rbx, rdx
    rbx = v3337;

    // 0x141742873: add r10, rdx
    r10 = v3364;

    // 0x14174287a: add r10, rbx
    r10 = v3380;

    // 0x14174288b: mov r10, qword ptr [rbp - 0x38]
    r10 = v2974;

    // 0x14174288f: mov rcx, r10
    rcx = v3404;

    // 0x1417428e2: mov r9, r11
    r9 = v2955;

    // 0x1417428e5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2794;

    // 0x141742936: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3176;

    // 0x141742969: mov r8, qword ptr [rbp - 0x60]
    r8 = v3150;

    // 0x14174296d: and r8d, edx
    r8 = t1;

    // 0x1417429bf: mov r8, r10
    r8 = v3404;

    // 0x1417429e1: add r11, rcx
    r11 = v3717;

    // 0x141742a01: mov r10, qword ptr [rbp - 0x18]
    r10 = v2895;

    // 0x141742a19: sub rax, rcx
    rax = v3808;

    // 0x141742a2c: add r11, rcx
    r11 = v3834;

    // 0x141742a33: add r11, rdx
    r11 = v3842;

    // 0x141742a74: sub rcx, rdx
    rcx = v3911;

    // 0x141742a87: add rax, rdx
    rax = v3937;

    // 0x141742a9b: add rcx, r10
    rcx = v3955;

    // 0x141742aac: mov r8, r14
    r8 = v3402;

    // 0x141742aaf: xor r14, r10
    r14 = v3986;

    // 0x141742ab6: mov rdx, r14
    rdx = v3997;

    // 0x141742ac3: mov r15, r14
    r15 = v3997;

    // 0x141742ae1: mov r14, r8
    r14 = v3988;

    // 0x141742ae4: xor r14, r10
    r14 = v4058;

    // 0x141742aeb: mov rdx, r14
    rdx = v4069;

    // 0x141742af9: mov r12, r14
    r12 = v4069;

    // 0x141742b27: mov rdx, r8
    rdx = v3988;

    // 0x141742b2a: mov r13, r8
    r13 = v3988;

    // 0x141742b31: xor rdx, r14
    rdx = v4140;

    // 0x141742b38: mov r8, rdx
    r8 = v4164;

    // 0x141742b3f: mov r12, rdx
    r12 = v4164;

    // 0x141742b4a: shr r12, cl
    r12 = v4181;

    // 0x141742b6e: mov rdx, r13
    rdx = v4144;

    // 0x141742b71: xor rdx, r8
    rdx = v4224;

    // 0x141742b78: mov r13, rdx
    r13 = v4235;

    // 0x141742b7f: mov r12, rdx
    r12 = v4235;

    // 0x141742be5: mov r12, qword ptr [rbp - 0x58]
    r12 = v3096;

    // 0x141742be9: mov r14, r12
    r14 = v4379;

    // 0x141742bf3: mov rdx, r14
    rdx = v4390;

    // 0x141742c00: mov rbx, r14
    rbx = v4390;

    // 0x141742c0a: shr rbx, cl
    rbx = v4424;

    // 0x141742c26: mov rdi, r12
    rdi = v4379;

    // 0x141742c30: mov rdx, rdi
    rdx = v4473;

    // 0x141742c37: mov r15, rdi
    r15 = v4473;

    // 0x141742c5b: mov rbx, rcx
    rbx = v4526;

    // 0x141742c6f: mov rdi, r12
    rdi = v4379;

    // 0x141742c72: mov r14, r12
    r14 = v4379;

    // 0x141742c7c: mov rdx, rdi
    rdx = v4559;

    // 0x141742c83: mov r8, rdi
    r8 = v4559;

    // 0x141742ca7: mov r8, rcx
    r8 = v4612;

    // 0x141742cbb: mov rcx, r9
    rcx = v4444;

    // 0x141742cc2: mov rdi, r9
    rdi = v4444;

    // 0x141742ccd: mov r12, rsi
    r12 = v2807;

    // 0x141742cdc: mov r9, qword ptr [rbp - 0x18]
    r9 = v2895;

    // 0x141742cf4: mov rsi, rcx
    rsi = v4634;

    // 0x141742d05: add rdi, rsi
    rdi = v4709;

    // 0x141742d0c: mov rcx, rbx
    rcx = v4533;

    // 0x141742d1f: mov r10, r14
    r10 = v4550;

    // 0x141742d22: mov r13, r14
    r13 = v4550;

    // 0x141742d2c: mov rdx, r10
    rdx = v4747;

    // 0x141742d33: mov r14, r10
    r14 = v4747;

    // 0x141742d4a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3967;

    // 0x141742d5c: mov rbx, r9
    rbx = v4806;

    // 0x141742d7b: mov r9, rcx
    r9 = v4849;

    // 0x141742d88: mov r10, r13
    r10 = v4738;

    // 0x141742d92: mov rdx, r10
    rdx = v4864;

    // 0x141742d99: mov r11, r10
    r11 = v4864;

    // 0x141742dc1: sub rsi, rdi
    rsi = v4705;

    // 0x141742dd1: add r15, rsi
    r15 = v4956;

    // 0x141742dd8: mov rax, rsi
    rax = v4946;

    // 0x141742ddb: sub rax, r15
    rax = v4976;

    // 0x141742de8: add r13, rax
    r13 = v4986;

    // 0x141742df5: mov r14, qword ptr [rbp - 0x78]
    r14 = v3988;

    // 0x141742df9: mov r11, r14
    r11 = v4998;

    // 0x141742dfc: xor r11, r10
    r11 = v4996;

    // 0x141742e03: mov rdx, r11
    rdx = v5009;

    // 0x141742e15: mov r8, r11
    r8 = v5009;

    // 0x141742e2f: mov rbx, r14
    rbx = v4998;

    // 0x141742e32: mov r9, r14
    r9 = v4998;

    // 0x141742e35: xor rbx, r11
    rbx = v5077;

    // 0x141742e3c: mov rdx, rbx
    rdx = v5090;

    // 0x141742e43: mov r14, rbx
    r14 = v5090;

    // 0x141742e68: mov r11, r9
    r11 = v5081;

    // 0x141742e6b: xor r11, r10
    r11 = v5145;

    // 0x141742e72: mov rdx, r11
    rdx = v5156;

    // 0x141742e79: mov rbx, r11
    rbx = v5156;

    // 0x141742ead: mov r10, qword ptr [rbp - 0x28]
    r10 = v3491;

    // 0x141742ed3: mov r11, r9
    r11 = v5081;

    // 0x141742ed6: xor r9, r8
    r9 = v5269;

    // 0x141742edd: mov rdx, r9
    rdx = v5280;

    // 0x141742ee4: mov r10, r9
    r10 = v5280;

    // 0x141742f15: mov rbx, rdx
    rbx = v5347;

    // 0x141742f26: mov r9, r11
    r9 = v5271;

    // 0x141742f29: xor r9, r8
    r9 = v5367;

    // 0x141742f30: mov rdx, r9
    rdx = v5378;

    // 0x141742f37: mov r10, r9
    r10 = v5378;

    // 0x141742f55: add rsi, r10
    rsi = v5422;

    // 0x141742f58: sub rsi, r15
    rsi = v5440;

    // 0x141742f5b: sub rsi, r13
    rsi = v5448;

    // 0x141742f6b: mov r12, qword ptr [rbp - 0x10]
    r12 = v4649;

    // 0x141742f6f: add r12, qword ptr [rbp - 0x98]
    r12 = v3057;

    // 0x141742f76: add r12, rdi
    r12 = v5476;

    // 0x141742f79: add r12, r15
    r12 = v5484;

    // 0x141742f7c: add r12, r13
    r12 = v5492;

    // 0x141742f90: add r12, rax
    r12 = v5514;

    // 0x141742f97: mov r15, qword ptr [rbp - 0x68]
    r15 = v4664;

    // 0x141742fa4: mov rax, qword ptr [rbp - 0x80]
    rax = v3204;

    // 0x141742fab: mov r8, qword ptr [rbp - 0x40]
    r8 = v3070;

    // 0x141742faf: sub r8, rax
    r8 = v5569;

    // 0x141742fb2: mov r9, qword ptr [rbp - 0x70]
    r9 = v4444;

    // 0x141742fba: add r8, rax
    r8 = v5562;

    // 0x141742fd7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2974;

    // 0x141742fdb: sub rcx, r8
    rcx = v5612;

    // 0x141742feb: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3122;

    // 0x141742ff2: and rdx, r10
    rdx = t2;

    // 0x141742ff5: add rdx, rdx
    rdx = t3;

    // 0x141743002: add rcx, r10
    rcx = t4;

    // 0x141743005: mov rsi, rcx
    rsi = v5651;

    // 0x141743008: sub rcx, rdx
    rcx = t5;

    // 0x14174300b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4899;

    // 0x14174300f: or rdx, qword ptr [rbp - 0x88]
    rdx = v4683;

    // 0x14174301a: mov r12, rdx
    r12 = v5671;

    // 0x141743021: mov rdi, r10
    rdi = v5632;

    // 0x14174302e: and rdi, r14
    rdi = t6;

    // 0x141743031: and rsi, r14
    rsi = t7;

    // 0x141743034: mov rdx, r10
    rdx = v5632;

    // 0x141743037: shr rdx, 0x26
    rdx = t8;

    // 0x14174303b: mov r11, r10
    r11 = v5632;

    // 0x14174303e: shr r11, 0x25
    r11 = t9;

    // 0x141743042: mov ebx, r11d
    rbx = t10;

    // 0x141743045: and ebx, 0x15323cb
    rbx = t11;

    // 0x14174304e: adc edx, 0
    rdx = t12;

    // 0x141743051: and rcx, r14
    rcx = t13;

    // 0x141743057: sbb edx, ebx
    rdx = t14;

    // 0x141743059: add edx, 0x2a991e5
    rdx = t15;

    // 0x14174305f: shl rdx, 0x26
    rdx = t16;

    // 0x141743063: or rdx, rcx
    rdx = t17;

    // 0x141743070: imul r13, rdx
    r13 = t18;

    // 0x141743074: sub rdx, r8
    rdx = v5799;

    // 0x141743077: sub r13, r8
    r13 = v5808;

    // 0x14174307e: sub rdx, rax
    rdx = v5812;

    // 0x141743081: sub r13, rax
    r13 = v5820;

    // 0x141743084: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5236;

    // 0x14174308c: add rcx, rdx
    rcx = v5848;

    // 0x14174308f: sub r13, rdx
    r13 = v5838;

    // 0x141743092: mov r14, qword ptr [rbp - 0x28]
    r14 = v5347;

    // 0x14174309a: add r13, rcx
    r13 = v5852;

    // 0x14174309d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3083;

    // 0x1417430a1: mov rax, qword ptr [rbp - 0x48]
    rax = v3109;

    // 0x1417430a5: sub rdx, rax
    rdx = t19;

    // 0x1417430a8: or r12, r9
    r12 = v5579;

    // 0x1417430b3: add rdx, rax
    rdx = v5884;

    // 0x1417430be: mov r8, qword ptr [rbp - 0x60]
    r8 = v3150;

    // 0x1417430c2: shr r8, cl
    r8 = t20;

    // 0x1417430c9: mov rcx, r8
    rcx = v5938;

    // 0x1417430cc: sub rcx, rdx
    rcx = t21;

    // 0x1417430dd: imul rax, r8
    rax = t22;

    // 0x1417430e1: sub rax, rdx
    rax = t23;

    // 0x1417430e4: sub rax, rcx
    rax = v5976;

    // 0x1417430e7: add rcx, rdx
    rcx = v5916;

    // 0x1417430ea: mov r9, rcx
    r9 = v5992;

    // 0x1417430fa: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3096;

    // 0x1417430fe: mov r8, rdx
    r8 = v6023;

    // 0x141743108: add r9, rax
    r9 = v6000;

    // 0x141743112: mov rax, r8
    rax = v6027;

    // 0x14174312d: sub r9, rax
    r9 = v6084;

    // 0x141743130: add rax, rdx
    rax = v6023;

    // 0x141743137: add r9, rax
    r9 = v6100;

    // 0x141743144: and rax, r10
    rax = t24;

    // 0x141743147: add rax, rax
    rax = t25;

    // 0x141743154: lea rdx, [r10 + rcx]
    rdx = t26;

    // 0x141743158: mov rsi, rdx
    rsi = v6139;

    // 0x14174315b: sub rdx, rax
    rdx = t27;

    // 0x141743168: and rsi, rax
    rsi = t28;

    // 0x14174316b: mov rdi, r10
    rdi = v5632;

    // 0x14174316e: shr rdi, 0x24
    rdi = t29;

    // 0x141743172: and edi, 0x3cf305d
    rdi = t30;

    // 0x14174317b: adc r11d, 0
    r11 = t31;

    // 0x14174317f: and rdx, rax
    rdx = t32;

    // 0x141743185: sbb r11d, edi
    r11 = t33;

    // 0x141743188: add r11d, 0x5e7982e
    r11 = t34;

    // 0x14174318f: shl r11, 0x25
    r11 = t35;

    // 0x141743193: or r11, rdx
    r11 = t36;

    // 0x141743196: mov rax, qword ptr [rbp - 0xb8]
    rax = v4831;

    // 0x1417431a4: sub r10, r11
    r10 = t37;

    // 0x1417431b1: mov dl, byte ptr [rbp - 0x20]
    rdx = t38;

    // 0x1417431b4: or dl, cl
    rdx = t39;

    // 0x1417431cb: or r8, rbx
    r8 = v6307;

    // 0x1417431ce: or r8, r14
    r8 = v6309;

    // 0x1417431d1: imul r8, r10
    r8 = v6250;

    // 0x1417431d5: mov r15, qword ptr [rbp - 0x80]
    r15 = v3204;

    // 0x1417431dc: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3163;

    // 0x1417431e3: or eax, r12d
    rax = t40;

    // 0x1417431e6: lea r14d, [r15 + r12]
    r14 = t41;

    // 0x1417431ea: mov ebx, r14d
    rbx = t41;

    // 0x1417431f0: add r8, r11
    r8 = t42;

    // 0x1417431fd: and ebx, edi
    rbx = t43;

    // 0x141743202: mov rsi, r12
    rsi = v6331;

    // 0x141743205: shr rsi, 0x1d
    rsi = t44;

    // 0x141743209: mov rax, r15
    rax = v6327;

    // 0x141743216: lea r10d, [rax + rsi]
    r10 = t45;

    // 0x14174321a: or eax, esi
    rax = t46;

    // 0x141743220: seta dl
    rdx = t47;

    // 0x141743228: seta cl
    rcx = t48;

    // 0x14174322b: add r10d, edx
    r10 = t49;

    // 0x14174322e: mov ebx, r10d
    rbx = t49;

    // 0x141743231: and ebx, edi
    rbx = t50;

    // 0x141743233: sub r10d, eax
    r10 = t51;

    // 0x141743236: sub r10d, ecx
    r10 = t52;

    // 0x141743239: and edi, r10d
    rdi = t53;

    // 0x14174323c: shl r10, 0x1d
    r10 = t54;

    // 0x141743240: or r14, r10
    r14 = v6505;

    // 0x141743247: shr r12, 0x3a
    r12 = t55;

    // 0x14174324e: or r10b, r12b
    r10 = t56;

    // 0x141743254: seta r11b
    r11 = t57;

    // 0x141743258: add esi, edx
    rsi = t58;

    // 0x141743260: sete sil
    rsi = t59;

    // 0x141743264: and dl, sil
    rdx = t60;

    // 0x141743267: or dl, r11b
    rdx = t61;

    // 0x14174326c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2673;

    // 0x141743273: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5522;

    // 0x14174327e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6045;

    // 0x141743294: mov r8, rsi
    r8 = v6592;

    // 0x141743297: seta bl
    rbx = t62;

    // 0x14174329a: add eax, ecx
    rax = t63;

    // 0x14174329c: neg eax
    rax = t64;

    // 0x1417432a3: sete al
    rax = t65;

    // 0x1417432a6: add r15b, r12b
    r15 = t56;

    // 0x1417432a9: add r15b, dl
    r15 = t66;

    // 0x1417432ac: and cl, al
    rcx = t67;

    // 0x1417432ae: or cl, bl
    rcx = t68;

    // 0x1417432b0: add cl, r10b
    rcx = t69;

    // 0x1417432b3: sub r15b, cl
    r15 = t70;

    // 0x1417432c0: and rax, r14
    rax = t71;

    // 0x1417432c3: movzx ecx, r15b
    rcx = t72;

    // 0x1417432c7: shl rcx, 0x3a
    rcx = t73;

    // 0x1417432cb: or rax, rcx
    rax = t74;

    // 0x1417432ce: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3135;

    // 0x1417432d5: sub rdx, rax
    rdx = t75;

    // 0x1417432dd: add rdx, rax
    rdx = v6750;

    // 0x1417432ea: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6027;

    // 0x1417432f2: sub rcx, rdx
    rcx = t76;

    // 0x1417432f5: mov r10, qword ptr [rbp - 0x30]
    r10 = v5236;

    // 0x1417432fd: sub rax, rdx
    rax = t77;

    // 0x141743300: add rdx, rcx
    rdx = v6771;

    // 0x141743303: sub rax, rcx
    rax = v6801;

    // 0x141743306: mov r11, qword ptr [rbp - 0x28]
    r11 = v5347;

    // 0x14174330e: add rax, rdx
    rax = v6809;

    // 0x14174333f: mov r9, qword ptr [rbp - 0x18]
    r9 = v4899;

    // 0x141743343: or rcx, r9
    rcx = v6880;

    // 0x141743346: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2794;

    // 0x14174334d: lea rsi, [rdx + rdi]
    rsi = v6870;

    // 0x141743351: imul rcx, rsi
    rcx = v6898;

    // 0x141743363: add rsi, rdx
    rsi = v6870;

    // 0x14174337d: add rax, rsi
    rax = v6944;

    // 0x141743391: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5938;

    // 0x141743395: imul rax, rcx
    rax = t78;

    // 0x141743399: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3150;

    // 0x14174339d: sub rcx, rdx
    rcx = t79;

    // 0x1417433a4: sub rax, rdx
    rax = t80;

    // 0x1417433a7: add rdx, rcx
    rdx = v6975;

    // 0x1417433aa: sub rax, rcx
    rax = v6989;

    // 0x1417433b1: add rax, rdx
    rax = v6997;

    // 0x1417433bb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3189;

    // 0x1417433c2: mov rax, qword ptr [rbp - 0x78]
    rax = v3988;

    // 0x1417433c6: sub rdi, rax
    rdi = v7036;

    // 0x1417433c9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4444;

    // 0x1417433d1: add rdi, rax
    rdi = v7038;

    // 0x1417433d4: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6234;

    // 0x1417433db: sub r14, rdi
    r14 = v7062;

    // 0x1417433eb: mov rdx, rax
    rdx = v7076;

    // 0x141743421: or rdx, rsi
    rdx = v7156;

    // 0x141743432: sub rdx, rdi
    rdx = v7170;

    // 0x141743435: sub rax, rdi
    rax = v7179;

    // 0x14174343c: sub rdx, r14
    rdx = v7183;

    // 0x14174343f: sub rax, r14
    rax = v7191;

    // 0x141743446: add rcx, rdx
    rcx = v7217;

    // 0x141743449: sub rax, rdx
    rax = v7209;

    // 0x141743450: add rax, rcx
    rax = v7221;

    // 0x141743464: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3057;

    // 0x141743472: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5422;

    // 0x141743479: sub rsi, rax
    rsi = v7276;

    // 0x141743489: add rax, rdx
    rax = v7262;

    // 0x14174348c: mov rsi, rdx
    rsi = v7262;

    // 0x1417434a0: add rdx, rcx
    rdx = v7308;

    // 0x1417434f9: add rax, rsi
    rax = v7396;

    // 0x141743504: sub rsi, rax
    rsi = v7392;

    // 0x141743511: add rcx, rsi
    rcx = v7418;

    // 0x141743518: sub rsi, rcx
    rsi = v7410;

    // 0x141743525: add rdx, rsi
    rdx = v7440;

    // 0x14174352c: sub rsi, rdx
    rsi = v7432;

    // 0x14174352f: mov r9, rsi
    r9 = v7454;

    // 0x14174353c: add rsi, r9
    rsi = v7464;

    // 0x141743543: add rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x14174354a: add rdi, rax
    rdi = v7478;

    // 0x14174354d: add rdi, rcx
    rdi = v7486;

    // 0x141743550: mov rax, rdi
    rax = v7494;

    // 0x141743553: add rax, rdx
    rax = v7502;

    // 0x141743556: add rax, rsi
    rax = v7504;

    // 0x14174355d: mov rcx, rax
    rcx = v7520;

    // 0x14174356d: mov r12, r8
    r12 = v6653;

    // 0x141743577: pop rbp
    rbp = v2057;

    // 0x140437dd9: mov rsp, r12
    rsp = v7540;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5874;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6618;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6112;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6354;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6831;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6948;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7017;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7241;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7574;

    // 0x14014ff7b: mov rax, rcx
    rax = v7568;

    // 0x14014ff88: mov r10, rsi
    r10 = v7702;

    // 0x14014ff8b: imul r10, r8
    r10 = t81;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7710;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t82;

    // 0x14014ff96: mov rcx, r10
    rcx = v7710;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t83;

    // 0x14014ff9d: shr rbx, cl
    rbx = t84;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7624;

    // 0x14014ffa3: xor rbx, r10
    rbx = t85;

    // 0x14014ffa6: imul rbx, r8
    rbx = t86;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t87;

    // 0x14014ffb1: or rax, r9
    rax = v7598;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t88;

    // 0x14014ffc9: neg rcx
    rcx = t89;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t90;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t91;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t92;

    // 0x14014fff8: imul rdx, rbx
    rdx = t93;

    // 0x140150003: sub r9, rdx
    r9 = t94;

    // 0x140150006: mov rdx, rax
    rdx = v7766;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee77 = t102;
    *(uint8_t*)0x7fff001fee76 = t103;
    *(uint8_t*)0x7fff001fee75 = t104;
    *(uint8_t*)0x7fff001fee74 = t105;
    *(uint8_t*)0x7fff001fee73 = t106;
    *(uint8_t*)0x7fff001fee72 = t107;
    *(uint8_t*)0x7fff001fee71 = t108;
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
    *(uint8_t*)0x7fff001fee97 = t109;
    *(uint8_t*)0x7fff001fee96 = t110;
    *(uint8_t*)0x7fff001fee95 = t111;
    *(uint8_t*)0x7fff001fee94 = t112;
    *(uint8_t*)0x7fff001fee93 = t113;
    *(uint8_t*)0x7fff001fee92 = t114;
    *(uint8_t*)0x7fff001fee91 = t115;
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
    *(uint8_t*)0x7fff001feecf = t116;
    *(uint8_t*)0x7fff001feece = t117;
    *(uint8_t*)0x7fff001feecd = t118;
    *(uint8_t*)0x7fff001feecc = t119;
    *(uint8_t*)0x7fff001feecb = t120;
    *(uint8_t*)0x7fff001feeca = t121;
    *(uint8_t*)0x7fff001feec9 = t122;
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
    *(uint8_t*)0x7fff001fee27 = t123;
    *(uint8_t*)0x7fff001fee26 = t124;
    *(uint8_t*)0x7fff001fee25 = t125;
    *(uint8_t*)0x7fff001fee24 = t126;
    *(uint8_t*)0x7fff001fee23 = t127;
    *(uint8_t*)0x7fff001fee22 = t128;
    *(uint8_t*)0x7fff001fee21 = t129;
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
    *(uint8_t*)0x7fff001fef2f = t130;
    *(uint8_t*)0x7fff001fef2e = t131;
    *(uint8_t*)0x7fff001fef2d = t132;
    *(uint8_t*)0x7fff001fef2c = t133;
    *(uint8_t*)0x7fff001fef2b = t134;
    *(uint8_t*)0x7fff001fef2a = t135;
    *(uint8_t*)0x7fff001fef29 = t136;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t137;
    *(uint8_t*)0x7fff001fef3e = t138;
    *(uint8_t*)0x7fff001fef3d = t139;
    *(uint8_t*)0x7fff001fef3c = t140;
    *(uint8_t*)0x7fff001fef3b = t141;
    *(uint8_t*)0x7fff001fef3a = t142;
    *(uint8_t*)0x7fff001fef39 = t143;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t144;
    *(uint8_t*)0x7fff001fef46 = t145;
    *(uint8_t*)0x7fff001fef45 = t146;
    *(uint8_t*)0x7fff001fef44 = t147;
    *(uint8_t*)0x7fff001fef43 = t148;
    *(uint8_t*)0x7fff001fef42 = t149;
    *(uint8_t*)0x7fff001fef41 = t150;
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
    *(uint8_t*)0x7fff001fef67 = t151;
    *(uint8_t*)0x7fff001fef66 = t152;
    *(uint8_t*)0x7fff001fef65 = t153;
    *(uint8_t*)0x7fff001fef64 = t154;
    *(uint8_t*)0x7fff001fef63 = t155;
    *(uint8_t*)0x7fff001fef62 = t156;
    *(uint8_t*)0x7fff001fef61 = t157;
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
    *(uint8_t*)0x7fff001fef97 = t158;
    *(uint8_t*)0x7fff001fef96 = t159;
    *(uint8_t*)0x7fff001fef95 = t160;
    *(uint8_t*)0x7fff001fef94 = t161;
    *(uint8_t*)0x7fff001fef93 = t162;
    *(uint8_t*)0x7fff001fef92 = t163;
    *(uint8_t*)0x7fff001fef91 = t164;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t165;
    *(uint8_t*)0x7fff001fef9e = t166;
    *(uint8_t*)0x7fff001fef9d = t167;
    *(uint8_t*)0x7fff001fef9c = t168;
    *(uint8_t*)0x7fff001fef9b = t169;
    *(uint8_t*)0x7fff001fef9a = t170;
    *(uint8_t*)0x7fff001fef99 = t171;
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
    *(uint8_t*)0x7fff001fefb7 = t172;
    *(uint8_t*)0x7fff001fefb6 = t173;
    *(uint8_t*)0x7fff001fefb5 = t174;
    *(uint8_t*)0x7fff001fefb4 = t175;
    *(uint8_t*)0x7fff001fefb3 = t176;
    *(uint8_t*)0x7fff001fefb2 = t177;
    *(uint8_t*)0x7fff001fefb1 = t178;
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

    // 0x1403b3e84: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142819200: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142819211: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141742674: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14174268f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1417426d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1417426de: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xec73303b6ffd7569;

    // 0x1417426e1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1417426f2: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xec73303b6ffd756a;

    // 0x14174270d: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x14174271e: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x8a07910305bdc056;

    // 0x14174273d: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2974;

    // 0x14174276b: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x16;
    *(uint8_t*)0x7fff001fed9e = 0x62;
    *(uint8_t*)0x7fff001fed9d = 0xe7;
    *(uint8_t*)0x7fff001fed9c = 0xe7;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x8d;
    *(uint8_t*)0x7fff001fed99 = 0xb9;
    *(uint64_t*)0x7fff001fed98 = v3057;

    // 0x141742777: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t179;
    *(uint8_t*)0x7fff001fedf6 = t180;
    *(uint8_t*)0x7fff001fedf5 = t181;
    *(uint8_t*)0x7fff001fedf4 = t182;
    *(uint8_t*)0x7fff001fedf3 = t183;
    *(uint8_t*)0x7fff001fedf2 = t184;
    *(uint8_t*)0x7fff001fedf1 = t185;
    *(uint64_t*)0x7fff001fedf0 = v3070;

    // 0x141742780: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t186;
    *(uint8_t*)0x7fff001fede6 = t187;
    *(uint8_t*)0x7fff001fede5 = t188;
    *(uint8_t*)0x7fff001fede4 = t189;
    *(uint8_t*)0x7fff001fede3 = t190;
    *(uint8_t*)0x7fff001fede2 = t191;
    *(uint8_t*)0x7fff001fede1 = t192;
    *(uint64_t*)0x7fff001fede0 = v3083;

    // 0x141742789: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3096;

    // 0x141742792: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t193;
    *(uint8_t*)0x7fff001fedee = t194;
    *(uint8_t*)0x7fff001feded = t195;
    *(uint8_t*)0x7fff001fedec = t196;
    *(uint8_t*)0x7fff001fedeb = t197;
    *(uint8_t*)0x7fff001fedea = t198;
    *(uint8_t*)0x7fff001fede9 = t199;
    *(uint64_t*)0x7fff001fede8 = v3109;

    // 0x14174279e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t200;
    *(uint8_t*)0x7fff001fed4e = t201;
    *(uint8_t*)0x7fff001fed4d = t202;
    *(uint8_t*)0x7fff001fed4c = t203;
    *(uint8_t*)0x7fff001fed4b = t204;
    *(uint8_t*)0x7fff001fed4a = t205;
    *(uint8_t*)0x7fff001fed49 = t206;
    *(uint64_t*)0x7fff001fed48 = v3122;

    // 0x1417427ad: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t207;
    *(uint8_t*)0x7fff001fed36 = t208;
    *(uint8_t*)0x7fff001fed35 = t209;
    *(uint8_t*)0x7fff001fed34 = t210;
    *(uint8_t*)0x7fff001fed33 = t211;
    *(uint8_t*)0x7fff001fed32 = t212;
    *(uint8_t*)0x7fff001fed31 = t213;
    *(uint64_t*)0x7fff001fed30 = v3135;

    // 0x1417427c4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t214;
    *(uint8_t*)0x7fff001fedd6 = t215;
    *(uint8_t*)0x7fff001fedd5 = t216;
    *(uint8_t*)0x7fff001fedd4 = t217;
    *(uint8_t*)0x7fff001fedd3 = t218;
    *(uint8_t*)0x7fff001fedd2 = t219;
    *(uint8_t*)0x7fff001fedd1 = t220;
    *(uint64_t*)0x7fff001fedd0 = v3150;

    // 0x1417427d0: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t221;
    *(uint8_t*)0x7fff001fed46 = t222;
    *(uint8_t*)0x7fff001fed45 = t223;
    *(uint8_t*)0x7fff001fed44 = t224;
    *(uint8_t*)0x7fff001fed43 = t225;
    *(uint8_t*)0x7fff001fed42 = t226;
    *(uint8_t*)0x7fff001fed41 = t227;
    *(uint64_t*)0x7fff001fed40 = v3163;

    // 0x1417427df: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t228;
    *(uint8_t*)0x7fff001fee16 = t229;
    *(uint8_t*)0x7fff001fee15 = t230;
    *(uint8_t*)0x7fff001fee14 = t231;
    *(uint8_t*)0x7fff001fee13 = t232;
    *(uint8_t*)0x7fff001fee12 = t233;
    *(uint8_t*)0x7fff001fee11 = t234;
    *(uint64_t*)0x7fff001fee10 = v3176;

    // 0x1417427eb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t235;
    *(uint8_t*)0x7fff001fed2e = t236;
    *(uint8_t*)0x7fff001fed2d = t237;
    *(uint8_t*)0x7fff001fed2c = t238;
    *(uint8_t*)0x7fff001fed2b = t239;
    *(uint8_t*)0x7fff001fed2a = t240;
    *(uint8_t*)0x7fff001fed29 = t241;
    *(uint64_t*)0x7fff001fed28 = v3189;

    // 0x14174282e: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3204;

    // 0x14174284c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141742866: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1417428bd: mov qword ptr [r8 + rax], r14
    *(uint64_t*)0x7fff001fed90 = v3402;

    // 0x1417428ec: mov qword ptr [r8 + rax], rdx
    *(uint64_t*)0x7fff001fed90 = v3493;

    // 0x141742911: mov qword ptr [r8 + rax], rdi
    *(uint8_t*)0x7fff001fed97 = t242;
    *(uint8_t*)0x7fff001fed96 = t243;
    *(uint8_t*)0x7fff001fed95 = t244;
    *(uint8_t*)0x7fff001fed94 = t245;
    *(uint8_t*)0x7fff001fed93 = t246;
    *(uint8_t*)0x7fff001fed92 = t247;
    *(uint8_t*)0x7fff001fed91 = t248;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x14174293a: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fed97 = t249;
    *(uint8_t*)0x7fff001fed96 = t250;
    *(uint8_t*)0x7fff001fed95 = t251;
    *(uint8_t*)0x7fff001fed94 = t252;
    *(uint8_t*)0x7fff001fed93 = t253;
    *(uint8_t*)0x7fff001fed92 = t254;
    *(uint8_t*)0x7fff001fed91 = t255;
    *(uint64_t*)0x7fff001fed90 = v3579;

    // 0x14174296d: and r8d, edx
    *(bytes<0>*)<sym> = t256;

    // 0x141742974: mov qword ptr [rdi + rax], r8
    *(uint8_t*)0x7fff001fed97 = t257;
    *(uint8_t*)0x7fff001fed96 = t258;
    *(uint8_t*)0x7fff001fed95 = t259;
    *(uint8_t*)0x7fff001fed94 = t260;
    *(uint8_t*)0x7fff001fed93 = t261;
    *(uint8_t*)0x7fff001fed92 = t262;
    *(uint8_t*)0x7fff001fed91 = t263;
    *(uint64_t*)0x7fff001fed90 = v3639;

    // 0x141742a9e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3967;

    // 0x141742af2: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141742b2d: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3988;

    // 0x141742ba7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3491;

    // 0x141742c5e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5f;
    *(uint8_t*)0x7fff001fed76 = 0xf1;
    *(uint8_t*)0x7fff001fed75 = 0xda;
    *(uint8_t*)0x7fff001fed74 = 0x65;
    *(uint8_t*)0x7fff001fed73 = 0x77;
    *(uint8_t*)0x7fff001fed72 = 0x86;
    *(uint8_t*)0x7fff001fed71 = 0x83;
    *(uint64_t*)0x7fff001fed70 = v4526;

    // 0x141742caa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x9e;
    *(uint8_t*)0x7fff001fed6e = 0x97;
    *(uint8_t*)0x7fff001fed6d = 0x84;
    *(uint8_t*)0x7fff001fed6c = 0x65;
    *(uint8_t*)0x7fff001fed6b = 0x35;
    *(uint8_t*)0x7fff001fed6a = 0x89;
    *(uint8_t*)0x7fff001fed69 = 0x5d;
    *(uint64_t*)0x7fff001fed68 = v4612;

    // 0x141742cbe: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4444;

    // 0x141742cc9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4649;

    // 0x141742ce3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4683;

    // 0x141742d4e: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4782;

    // 0x141742d71: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x53;
    *(uint8_t*)0x7fff001fed7e = 0x34;
    *(uint8_t*)0x7fff001fed7d = 0x36;
    *(uint8_t*)0x7fff001fed7c = 0x6e;
    *(uint8_t*)0x7fff001fed7b = 0xed;
    *(uint8_t*)0x7fff001fed7a = 0xd3;
    *(uint8_t*)0x7fff001fed79 = 0xab;
    *(uint64_t*)0x7fff001fed78 = v4831;

    // 0x141742dac: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4899;

    // 0x141742dba: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xdd;
    *(uint8_t*)0x7fff001fed5e = 0x67;
    *(uint8_t*)0x7fff001fed5d = 0xa6;
    *(uint8_t*)0x7fff001fed5c = 0x40;
    *(uint8_t*)0x7fff001fed5b = 0x9e;
    *(uint8_t*)0x7fff001fed5a = 0x18;
    *(uint8_t*)0x7fff001fed59 = 0x3e;
    *(uint64_t*)0x7fff001fed58 = v4928;

    // 0x141742e0a: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x6a;
    *(uint8_t*)0x7fff001fedce = 0x35;
    *(uint8_t*)0x7fff001fedcd = 0xb9;
    *(uint8_t*)0x7fff001fedcc = 0x2e;
    *(uint8_t*)0x7fff001fedcb = 0xd9;
    *(uint8_t*)0x7fff001fedca = 0xa4;
    *(uint8_t*)0x7fff001fedc9 = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v4664;

    // 0x141742eb8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5236;

    // 0x141742f05: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x63c0680c982a054c;

    // 0x141742f18: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5347;

    // 0x141742f4e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x8d;
    *(uint8_t*)0x7fff001fed66 = 0xc8;
    *(uint8_t*)0x7fff001fed65 = 0xf3;
    *(uint8_t*)0x7fff001fed64 = 0xbd;
    *(uint8_t*)0x7fff001fed63 = 0x4e;
    *(uint8_t*)0x7fff001fed62 = 0xb6;
    *(uint8_t*)0x7fff001fed61 = 0x8c;
    *(uint64_t*)0x7fff001fed60 = v5422;

    // 0x141742f93: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0xd4;
    *(uint8_t*)0x7fff001fee26 = 0xbd;
    *(uint8_t*)0x7fff001fee25 = 0x5;
    *(uint8_t*)0x7fff001fee24 = 0x67;
    *(uint8_t*)0x7fff001fee23 = 0xf5;
    *(uint8_t*)0x7fff001fee22 = 0x44;
    *(uint8_t*)0x7fff001fee21 = 0x4d;
    *(uint64_t*)0x7fff001fee20 = v5522;

    // 0x14174301d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5671;

    // 0x141743042: mov ebx, r11d
    *(bytes<0>*)<sym> = t264;

    // 0x141743045: and ebx, 0x15323cb
    *(bytes<0>*)<sym> = t265;

    // 0x14174304b: cmp rsi, rdi
    *(bytes<0>*)<sym> = t266;

    // 0x14174304e: adc edx, 0
    *(bytes<0>*)<sym> = t267;

    // 0x141743054: cmp rsi, rcx
    *(bytes<0>*)<sym> = t268;

    // 0x141743057: sbb edx, ebx
    *(bytes<0>*)<sym> = t269;

    // 0x141743059: add edx, 0x2a991e5
    *(bytes<0>*)<sym> = t270;

    // 0x1417430ab: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5894;

    // 0x1417430c5: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t271;
    *(uint8_t*)0x7fff001fede6 = t272;
    *(uint8_t*)0x7fff001fede5 = t273;
    *(uint8_t*)0x7fff001fede4 = t274;
    *(uint8_t*)0x7fff001fede3 = t275;
    *(uint8_t*)0x7fff001fede2 = t276;
    *(uint8_t*)0x7fff001fede1 = t277;
    *(uint64_t*)0x7fff001fede0 = v5938;

    // 0x141743104: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0xc0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6027;

    // 0x14174310b: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t278;
    *(uint8_t*)0x7fff001fed8e = t279;
    *(uint8_t*)0x7fff001fed8d = t280;
    *(uint8_t*)0x7fff001fed8c = t281;
    *(uint8_t*)0x7fff001fed8b = t282;
    *(uint8_t*)0x7fff001fed8a = t283;
    *(uint8_t*)0x7fff001fed89 = t284;
    *(uint64_t*)0x7fff001fed88 = v6045;

    // 0x141743172: and edi, 0x3cf305d
    *(bytes<0>*)<sym> = t285;

    // 0x141743178: cmp rsi, rcx
    *(bytes<0>*)<sym> = t286;

    // 0x14174317b: adc r11d, 0
    *(bytes<0>*)<sym> = t287;

    // 0x141743182: cmp rsi, rdx
    *(bytes<0>*)<sym> = t288;

    // 0x141743185: sbb r11d, edi
    *(bytes<0>*)<sym> = t289;

    // 0x141743188: add r11d, 0x5e7982e
    *(bytes<0>*)<sym> = t290;

    // 0x1417431a7: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t291;
    *(uint8_t*)0x7fff001fed86 = t292;
    *(uint8_t*)0x7fff001fed85 = t293;
    *(uint8_t*)0x7fff001fed84 = t294;
    *(uint8_t*)0x7fff001fed83 = t295;
    *(uint8_t*)0x7fff001fed82 = t296;
    *(uint8_t*)0x7fff001fed81 = t297;
    *(uint64_t*)0x7fff001fed80 = v6234;

    // 0x1417431e3: or eax, r12d
    *(bytes<0>*)<sym> = t298;

    // 0x1417431e6: lea r14d, [r15 + r12]
    *(bytes<0>*)<sym> = t298;

    // 0x1417431fd: and ebx, edi
    *(bytes<0>*)<sym> = t299;

    // 0x141743216: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t300;

    // 0x14174321a: or eax, esi
    *(bytes<0>*)<sym> = t300;

    // 0x14174321e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x141743225: cmp r14d, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x14174322b: add r10d, edx
    *(bytes<0>*)<sym> = t302;

    // 0x141743231: and ebx, edi
    *(bytes<0>*)<sym> = t303;

    // 0x141743233: sub r10d, eax
    *(bytes<0>*)<sym> = t304;

    // 0x141743236: sub r10d, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x141743239: and edi, r10d
    *(bytes<0>*)<sym> = t306;

    // 0x141743251: cmp r11d, ebx
    *(bytes<0>*)<sym> = t307;

    // 0x141743258: add esi, edx
    *(bytes<0>*)<sym> = t308;

    // 0x14174325a: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t309;

    // 0x14174326a: cmp edi, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x141743277: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = 0xd4;
    *(uint8_t*)0x7fff001fee46 = 0xbd;
    *(uint8_t*)0x7fff001fee45 = 0x5;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0xf5;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x4d;
    *(uint64_t*)0x7fff001fee40 = v6594;

    // 0x14174327a: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5874;

    // 0x141743285: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
    *(uint64_t*)0x7fff001fee70 = v6618;

    // 0x141743289: mov qword ptr [rsi + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6112;

    // 0x14174328d: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
    *(uint64_t*)0x7fff001feec8 = v6354;

    // 0x14174329a: add eax, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x14174329c: neg eax
    *(bytes<0>*)<sym> = t326;

    // 0x14174329e: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t327;

    // 0x1417432c3: movzx ecx, r15b
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x141743311: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v6831;

    // 0x141743380: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6948;

    // 0x1417433b4: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
    *(uint64_t*)0x7fff001fef40 = v7017;

    // 0x141743403: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffffffe00001;

    // 0x14174340a: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x141743453: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7241;

    // 0x1417434a3: mov qword ptr [r8 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7320;

    // 0x1417434be: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7349;

    // 0x140437ddc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x140437de1;

    // 0x140437de9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x140437ded;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t344;
    *(uint8_t*)0x7fff001feff6 = t345;
    *(uint8_t*)0x7fff001feff5 = t346;
    *(uint8_t*)0x7fff001feff4 = t347;
    *(uint8_t*)0x7fff001feff3 = t348;
    *(uint8_t*)0x7fff001feff2 = t349;
    *(uint8_t*)0x7fff001feff1 = t350;
    *(uint64_t*)0x7fff001feff0 = v7580;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t351;
    *(uint8_t*)0x7fff001fefee = t352;
    *(uint8_t*)0x7fff001fefed = t353;
    *(uint8_t*)0x7fff001fefec = t354;
    *(uint8_t*)0x7fff001fefeb = t355;
    *(uint8_t*)0x7fff001fefea = t356;
    *(uint8_t*)0x7fff001fefe9 = t357;
    *(uint64_t*)0x7fff001fefe8 = v7588;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t358;
    *(uint8_t*)0x7fff001fefe6 = t359;
    *(uint8_t*)0x7fff001fefe5 = t360;
    *(uint8_t*)0x7fff001fefe4 = t361;
    *(uint8_t*)0x7fff001fefe3 = t362;
    *(uint8_t*)0x7fff001fefe2 = t363;
    *(uint8_t*)0x7fff001fefe1 = t364;
    *(uint64_t*)0x7fff001fefe0 = v7620;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t365;
    *(uint8_t*)0x7fff001fefde = t366;
    *(uint8_t*)0x7fff001fefdd = t367;
    *(uint8_t*)0x7fff001fefdc = t368;
    *(uint8_t*)0x7fff001fefdb = t369;
    *(uint8_t*)0x7fff001fefda = t370;
    *(uint8_t*)0x7fff001fefd9 = t371;
    *(uint64_t*)0x7fff001fefd8 = v7618;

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
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;
```
