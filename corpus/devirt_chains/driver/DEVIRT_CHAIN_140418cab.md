# Devirtualized pseudocode — chain driver_140418cab

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140418cab` |
| seed | `0x5a321576dfee032a` |
| insns_emulated | `3819` |
| expected_insns | `1136` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a42` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1089 |
| raw mem_writes | 6558 |
| stmts after lifting | 2563 |
| constant-only writes before fold | 1567 |
| constant-only writes after fold  | 1567 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 773 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a44
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3228 * v2805)
    t3 = (v3281 * v3159)
    t4 = (v4828 ^ v4824)
    t5 = (v4830 * v4824)
    t6 = (v4841 >> 0x3c)
    t7 = (v4850 >> 0x20)
    t8 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
    t9 = (v4859 ^ v4837)
   t10 = (v4884 * v4824)
   t11 = (v4897 ^ v4895)
   t12 = (v4899 * v4895)
   t13 = (v4910 >> 0x3c)
   t14 = (v4919 >> 0x20)
   t15 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
   t16 = (v4928 ^ v4906)
   t17 = (v4935 * v4895)
   t18 = (v4942 ^ v4891)
   t19 = (v4953 ^ v4946)
   t20 = (v4964 ^ v4962)
   t21 = (v4966 * v4962)
   t22 = (v4977 >> 0x3c)
   t23 = (v4986 >> 0x20)
   t24 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t25 = (v4995 ^ v4973)
   t26 = (v5002 * v4962)
   t27 = (v5009 ^ v4891)
   t28 = (v5022 ^ v5020)
   t29 = (v5026 * v5020)
   t30 = (v5037 >> 0x3c)
   t31 = (v5046 >> 0x20)
   t32 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t33 = (v5062 ^ v5013)
   t34 = (v5064 | v4955)
   t35 = (v5055 ^ v5033)
   t36 = (v5078 * v5020)
   t37 = (v5085 ^ v4891)
   t38 = (v5096 ^ v5089)
   t39 = (v5098 | v5071)
   t40 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
   t41 = (v5172 ^ v5170)
   t42 = (v5174 * v5170)
   t43 = (v5185 >> 0x3c)
   t44 = (v5194 >> 0x20)
   t45 = (v5196 >> (zext<64>(extract<7:0>(v5187)) & 0x3f))
   t46 = (v5203 ^ v5181)
   t47 = (v5228 * v5170)
   t48 = (v5235 ^ v4891)
   t49 = (v5262 + v5254)
   t50 = (v6589 - v6587)
   t51 = (v6607 - v6605)
   t52 = (v6648 - v6605)
   t53 = zext<?>(v6952)
   t54 = zext<?>(v6960)
   t55 = zext<?>(v6986)
   t56 = (v7001 >> 0x1e)
   t57 = zext<?>(v7030)
   t58 = zext<?>(v7033)
   t59 = concat(0x0, (((~(v7050) & ~(v7054)) == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, (((~(v7067) & ~(v7071)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v7075)
   t62 = zext<?>(v7086)
   t63 = zext<?>(v7095)
   t64 = (v7096 << 0x1e)
   t65 = zext<?>(v7120)
   t66 = zext<?>(v7128)
   t67 = (v7136 >> 0x3c)
   t68 = concat(0x0, extract<7:0>(v7138))
   t69 = concat(0x0, (((~(v7165) & ~(v7169)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v7173)
   t71 = concat(extract<63:8>(v7174), ((v7187 == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, ((((~(v7050) & ~(v7054)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)))
   t73 = concat(0x0, (((((~(v7050) & ~(v7054)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7165) & ~(v7169)) == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v7174), (((~(v7207) & ~(v7211)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v7215)
   t76 = zext<?>(v7224)
   t77 = concat(extract<63:8>(v7121), ((v7238 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (extract<7:0>(v7138) + (((((~(v7050) & ~(v7054)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7165) & ~(v7169)) == 1) ? 0x1 : 0x0))))
   t79 = concat(0x0, ((((~(v7067) & ~(v7071)) == 1) ? 0x1 : 0x0) & ((v7238 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, (((((~(v7067) & ~(v7071)) == 1) ? 0x1 : 0x0) & ((v7238 == 1) ? 0x1 : 0x0)) | (((~(v7207) & ~(v7211)) == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, ((((((~(v7067) & ~(v7071)) == 1) ? 0x1 : 0x0) & ((v7238 == 1) ? 0x1 : 0x0)) | (((~(v7207) & ~(v7211)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7138)))
   t82 = concat(0x0, ((extract<7:0>(v7138) + (((((~(v7050) & ~(v7054)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7165) & ~(v7169)) == 1) ? 0x1 : 0x0))) - ((((((~(v7067) & ~(v7071)) == 1) ? 0x1 : 0x0) & ((v7238 == 1) ? 0x1 : 0x0)) | (((~(v7207) & ~(v7211)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7138))))
   t83 = (v7288 & v7113)
   t84 = zext<?>(v7298)
   t85 = (v7299 << 0x3c)
   t86 = (v7290 | v7301)
   t87 = (v7326 - v7317)
   t88 = (v7336 - v7308)
   t89 = (v7369 - v7361)
   t90 = (v7385 & v7383)
   t91 = (v7394 & v7383)
   t92 = (v7412 >> 0x22)
   t93 = zext<?>(v7423)
   t94 = zext<?>(v7439)
   t95 = (v7383 & v7328)
   t96 = zext<?>(v7463)
   t97 = (v7464 << 0x22)
   t98 = (v7472 | v7448)
   t99 = (v7486 - v7361)
  t100 = (v7324 & v7518)
  t101 = (v7536 >> 0x27)
  t102 = zext<?>(v7554)
  t103 = zext<?>(v7570)
  t104 = (v7328 & v7518)
  t105 = zext<?>(v7594)
  t106 = (v7579 - v7361)
  t107 = (v7595 << 0x27)
  t108 = (v7603 + v7611)
  t109 = (v6587 - v7479)
  t110 = (v7762 + v7479)
  t111 = (v8161 - v2864)
  t112 = (v8163 - v3390)
  t113 = (v8179 + v8171)
  t114 = concat(extract<63:8>(v8171), 0xa8)
  t115 = concat(extract<63:8>(v8171), 0xa9)
  t116 = (v8216 + v3418)
  t117 = (v8925 * v8923)
  t118 = (v8931 >> 0x20)
  t119 = (v8940 >> 0x3c)
  t120 = (v8933 >> (zext<64>(extract<7:0>(v8942)) & 0x3f))
  t121 = (v8949 ^ v8927)
  t122 = (v8958 * v8923)
  t123 = (v8965 ^ v8919)
  t124 = (v8990 * v8969)
  t125 = -(v8992)
  t126 = (v9008 * v8969)
  t127 = (v9014 ^ v8919)
  t128 = (v9016 ^ v9010)
  t129 = (v9030 * v8969)
  t130 = (v9036 - v9032)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2805)
  t216 = extract<55:48>(v2805)
  t217 = extract<47:40>(v2805)
  t218 = extract<39:32>(v2805)
  t219 = extract<31:24>(v2805)
  t220 = extract<23:16>(v2805)
  t221 = extract<15:8>(v2805)
  t222 = extract<63:56>(v2974)
  t223 = extract<55:48>(v2974)
  t224 = extract<47:40>(v2974)
  t225 = extract<39:32>(v2974)
  t226 = extract<31:24>(v2974)
  t227 = extract<23:16>(v2974)
  t228 = extract<15:8>(v2974)
  t229 = extract<63:56>(v3016)
  t230 = extract<55:48>(v3016)
  t231 = extract<47:40>(v3016)
  t232 = extract<39:32>(v3016)
  t233 = extract<31:24>(v3016)
  t234 = extract<23:16>(v3016)
  t235 = extract<15:8>(v3016)
  t236 = extract<63:56>(v3042)
  t237 = extract<55:48>(v3042)
  t238 = extract<47:40>(v3042)
  t239 = extract<39:32>(v3042)
  t240 = extract<31:24>(v3042)
  t241 = extract<23:16>(v3042)
  t242 = extract<15:8>(v3042)
  t243 = extract<63:56>(v3068)
  t244 = extract<55:48>(v3068)
  t245 = extract<47:40>(v3068)
  t246 = extract<39:32>(v3068)
  t247 = extract<31:24>(v3068)
  t248 = extract<23:16>(v3068)
  t249 = extract<15:8>(v3068)
  t250 = extract<63:56>(v3081)
  t251 = extract<55:48>(v3081)
  t252 = extract<47:40>(v3081)
  t253 = extract<39:32>(v3081)
  t254 = extract<31:24>(v3081)
  t255 = extract<23:16>(v3081)
  t256 = extract<15:8>(v3081)
  t257 = extract<63:56>(v3094)
  t258 = extract<55:48>(v3094)
  t259 = extract<47:40>(v3094)
  t260 = extract<39:32>(v3094)
  t261 = extract<31:24>(v3094)
  t262 = extract<23:16>(v3094)
  t263 = extract<15:8>(v3094)
  t264 = extract<63:56>(v3107)
  t265 = extract<55:48>(v3107)
  t266 = extract<47:40>(v3107)
  t267 = extract<39:32>(v3107)
  t268 = extract<31:24>(v3107)
  t269 = extract<23:16>(v3107)
  t270 = extract<15:8>(v3107)
  t271 = extract<63:56>(v3120)
  t272 = extract<55:48>(v3120)
  t273 = extract<47:40>(v3120)
  t274 = extract<39:32>(v3120)
  t275 = extract<31:24>(v3120)
  t276 = extract<23:16>(v3120)
  t277 = extract<15:8>(v3120)
  t278 = extract<63:56>(v3159)
  t279 = extract<55:48>(v3159)
  t280 = extract<47:40>(v3159)
  t281 = extract<39:32>(v3159)
  t282 = extract<31:24>(v3159)
  t283 = extract<23:16>(v3159)
  t284 = extract<15:8>(v3159)
  t285 = extract<63:56>(v3230)
  t286 = extract<55:48>(v3230)
  t287 = extract<47:40>(v3230)
  t288 = extract<39:32>(v3230)
  t289 = extract<31:24>(v3230)
  t290 = extract<23:16>(v3230)
  t291 = extract<15:8>(v3230)
  t292 = extract<15:0>(v3230)
  t293 = extract<63:56>(v3283)
  t294 = extract<55:48>(v3283)
  t295 = extract<47:40>(v3283)
  t296 = extract<39:32>(v3283)
  t297 = extract<31:24>(v3283)
  t298 = extract<23:16>(v3283)
  t299 = extract<15:8>(v3283)
  t300 = extract<15:0>(v3283)
  t301 = extract<63:56>(v6742)
  t302 = extract<55:48>(v6742)
  t303 = extract<47:40>(v6742)
  t304 = extract<39:32>(v6742)
  t305 = extract<31:24>(v6742)
  t306 = extract<23:16>(v6742)
  t307 = extract<15:8>(v6742)
  t308 = extract<31:0>(v6950)
  t309 = (v6960 & 0x3fffffff)
  t310 = extract<31:0>(v7005)
  t311 = -(v6986)
  t312 = (v7030 + extract<31:0>(v7056))
  t313 = (v7075 - v7033)
  t314 = (v7086 - extract<31:0>(v7073))
  t315 = (v7075 & 0x3fffffff)
  t316 = (v7095 & 0x3fffffff)
  t317 = -(v7120)
  t318 = (extract<31:0>(v7005) + extract<31:0>(v7056))
  t319 = (v7173 & 0x3fffffff)
  t320 = (v7128 - v7120)
  t321 = (v7033 + extract<31:0>(v7073))
  t322 = -(v7215)
  t323 = (v7224 & 0x3fffffff)
  t324 = ((extract<7:0>(v7138) + (((((~(v7050) & ~(v7054)) == 1) ? 0x1 : 0x0) & ((v7187 == 1) ? 0x1 : 0x0)) | (((~(v7165) & ~(v7169)) == 1) ? 0x1 : 0x0))) - ((((((~(v7067) & ~(v7071)) == 1) ? 0x1 : 0x0) & ((v7238 == 1) ? 0x1 : 0x0)) | (((~(v7207) & ~(v7211)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7138)))
  t325 = zext<?>(v7297)
  t326 = extract<63:56>(v7338)
  t327 = extract<55:48>(v7338)
  t328 = extract<47:40>(v7338)
  t329 = extract<39:32>(v7338)
  t330 = extract<31:24>(v7338)
  t331 = extract<23:16>(v7338)
  t332 = extract<15:8>(v7338)
  t333 = extract<31:0>(v7414)
  t334 = (v7396 - v7387)
  t335 = (extract<31:0>(v7414) + zext<?>(v7433))
  t336 = (v7396 - v7448)
  t337 = (v7439 - (v7423 + zext<?>(v7457)))
  t338 = extract<31:0>(v7538)
  t339 = (extract<31:0>(v7538) + zext<?>(v7564))
  t340 = (v7529 - v7579)
  t341 = (v7570 - (v7554 + zext<?>(v7588)))
  t342 = extract<63:56>(v7929)
  t343 = extract<55:48>(v7929)
  t344 = extract<47:40>(v7929)
  t345 = extract<39:32>(v7929)
  t346 = extract<31:24>(v7929)
  t347 = extract<23:16>(v7929)
  t348 = extract<15:8>(v7929)
  t349 = extract<63:56>(v7696)
  t350 = extract<55:48>(v7696)
  t351 = extract<47:40>(v7696)
  t352 = extract<39:32>(v7696)
  t353 = extract<31:24>(v7696)
  t354 = extract<23:16>(v7696)
  t355 = extract<15:8>(v7696)
  t356 = extract<63:56>(v7774)
  t357 = extract<55:48>(v7774)
  t358 = extract<47:40>(v7774)
  t359 = extract<39:32>(v7774)
  t360 = extract<31:24>(v7774)
  t361 = extract<23:16>(v7774)
  t362 = extract<15:8>(v7774)
  t363 = extract<63:56>(v8220)
  t364 = extract<55:48>(v8220)
  t365 = extract<47:40>(v8220)
  t366 = extract<39:32>(v8220)
  t367 = extract<31:24>(v8220)
  t368 = extract<23:16>(v8220)
  t369 = extract<15:8>(v8220)
  t370 = extract<63:56>(v8805)
  t371 = extract<55:48>(v8805)
  t372 = extract<47:40>(v8805)
  t373 = extract<39:32>(v8805)
  t374 = extract<31:24>(v8805)
  t375 = extract<23:16>(v8805)
  t376 = extract<15:8>(v8805)
  t377 = extract<63:56>(v8837)
  t378 = extract<55:48>(v8837)
  t379 = extract<47:40>(v8837)
  t380 = extract<39:32>(v8837)
  t381 = extract<31:24>(v8837)
  t382 = extract<23:16>(v8837)
  t383 = extract<15:8>(v8837)
  t384 = extract<63:56>(v8835)
  t385 = extract<55:48>(v8835)
  t386 = extract<47:40>(v8835)
  t387 = extract<39:32>(v8835)
  t388 = extract<31:24>(v8835)
  t389 = extract<23:16>(v8835)
  t390 = extract<15:8>(v8835)
  t391 = extract<7:0>(v8983)
  t392 = (0x2 * extract<7:0>(v8983))
  t393 = (0x3 * extract<7:0>(v8983))
  t394 = (0x4 * extract<7:0>(v8983))
  t395 = (0x5 * extract<7:0>(v8983))
  t396 = (0x6 * extract<7:0>(v8983))
  t397 = (0x7 * extract<7:0>(v8983))
  t398 = (0x8 * extract<7:0>(v8983))
  t399 = (0x9 * extract<7:0>(v8983))
  t400 = (0xa * extract<7:0>(v8983))
  t401 = (0xb * extract<7:0>(v8983))
  t402 = (0xc * extract<7:0>(v8983))
  t403 = (0xd * extract<7:0>(v8983))
  t404 = (0xe * extract<7:0>(v8983))
  t405 = (0xf * extract<7:0>(v8983))
  t406 = (0x10 * extract<7:0>(v8983))
  t407 = (0x11 * extract<7:0>(v8983))
  t408 = (0x12 * extract<7:0>(v8983))
  t409 = (0x13 * extract<7:0>(v8983))
  t410 = (0x14 * extract<7:0>(v8983))
  t411 = (0x15 * extract<7:0>(v8983))
  t412 = (0x16 * extract<7:0>(v8983))
  t413 = (0x17 * extract<7:0>(v8983))
  t414 = (0x18 * extract<7:0>(v8983))
  t415 = (0x19 * extract<7:0>(v8983))
  t416 = (0x1a * extract<7:0>(v8983))
  t417 = (0x1b * extract<7:0>(v8983))
  t418 = (0x1c * extract<7:0>(v8983))
  t419 = (0x1d * extract<7:0>(v8983))
  t420 = (0x1e * extract<7:0>(v8983))
  t421 = (0x1f * extract<7:0>(v8983))
  t422 = (0x20 * extract<7:0>(v8983))
  t423 = (0x21 * extract<7:0>(v8983))
  t424 = (0x22 * extract<7:0>(v8983))
  t425 = (0x23 * extract<7:0>(v8983))
  t426 = (0x24 * extract<7:0>(v8983))
  t427 = (0x25 * extract<7:0>(v8983))
  t428 = (0x26 * extract<7:0>(v8983))
  t429 = (0x27 * extract<7:0>(v8983))
  t430 = (0x28 * extract<7:0>(v8983))
  t431 = (0x29 * extract<7:0>(v8983))
  t432 = (0x2a * extract<7:0>(v8983))
  t433 = (0x2b * extract<7:0>(v8983))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142435bca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142afb12d: mov rbp, rsp
    rbp = v2770;

    // 0x142afb137: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142afb142: mov r13, qword ptr [r12 + 8]
    r13 = v2048;

    // 0x142afb14b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142afb17a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142afb1a3: setb bl
    rbx = t1;

    // 0x142afb1bb: mov r10, rcx
    r10 = v2918;

    // 0x142afb1d2: mov rsi, rcx
    rsi = v2931;

    // 0x142afb1e8: or bl, r10b
    rbx = t1;

    // 0x142afb1ee: imul rsi, r8
    rsi = v2953;

    // 0x142afb1f2: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142afb20a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142afb213: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142afb222: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142afb22e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142afb23d: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x142afb24c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142afb25b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142afb26a: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142afb276: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142afb2a3: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142afb2d4: mov rsi, r14
    rsi = v2864;

    // 0x142afb2f8: imul rax, r13
    rax = t2;

    // 0x142afb330: imul rax, r11
    rax = t3;

    // 0x142afb3ca: mov r13, rbx
    r13 = v3380;

    // 0x142afb3ff: mov rax, r8
    rax = v3503;

    // 0x142afb4b6: mov rbx, r10
    rbx = v2920;

    // 0x142afb50e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3029;

    // 0x142afb518: mov r8, rcx
    r8 = v3835;

    // 0x142afb52f: add rax, rsi
    rax = v3826;

    // 0x142afb54f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2851;

    // 0x142afb567: sub rsi, r8
    rsi = v3917;

    // 0x142afb57a: add rax, r8
    rax = v3943;

    // 0x142afb581: add rax, r9
    rax = v3951;

    // 0x142afb5ba: add rax, rsi
    rax = v3988;

    // 0x142afb5ee: sub rcx, rsi
    rcx = v4065;

    // 0x142afb601: add rax, rsi
    rax = v4091;

    // 0x142afb608: add rax, r8
    rax = v4099;

    // 0x142afb647: add rdi, rax
    rdi = v4125;

    // 0x142afb67b: sub rax, rcx
    rax = v4211;

    // 0x142afb68e: add rdi, rcx
    rdi = v4237;

    // 0x142afb69c: add rdi, rsi
    rdi = v4245;

    // 0x142afb6d4: add rax, rcx
    rax = v4289;

    // 0x142afb705: mov r13, rdx
    r13 = v2818;

    // 0x142afb70b: sub rcx, rsi
    rcx = v4377;

    // 0x142afb71e: add rax, rsi
    rax = v4403;

    // 0x142afb732: add rcx, r8
    rcx = v4421;

    // 0x142afb746: mov rax, r9
    rax = v4121;

    // 0x142afb749: mov r8, r9
    r8 = v4121;

    // 0x142afb74c: xor r8, rsi
    r8 = v4452;

    // 0x142afb753: mov rcx, r8
    rcx = v4465;

    // 0x142afb75a: mov rbx, r8
    rbx = v4465;

    // 0x142afb76e: mov r10, rax
    r10 = v4454;

    // 0x142afb771: mov rdi, rax
    rdi = v4454;

    // 0x142afb774: xor r10, r9
    r10 = v4494;

    // 0x142afb77b: mov rcx, r10
    rcx = v4507;

    // 0x142afb782: mov rax, r10
    rax = v4507;

    // 0x142afb7a4: mov r9, rdi
    r9 = v4498;

    // 0x142afb7a7: xor r9, r8
    r9 = v4558;

    // 0x142afb7ae: mov rcx, r9
    rcx = v4569;

    // 0x142afb7b5: mov rsi, r9
    rsi = v4569;

    // 0x142afb7d3: mov r9, rdi
    r9 = v4498;

    // 0x142afb7dd: xor r9, r8
    r9 = v4616;

    // 0x142afb7e4: mov rcx, r9
    rcx = v4638;

    // 0x142afb7eb: mov r10, r9
    r10 = v4638;

    // 0x142afb842: mov r9, rdi
    r9 = v4498;

    // 0x142afb845: xor r9, r8
    r9 = v4747;

    // 0x142afb84c: mov rcx, r9
    rcx = v4758;

    // 0x142afb853: mov r10, r9
    r10 = v4758;

    // 0x142afb885: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3016;

    // 0x142afb889: mov r8, rdi
    r8 = v4826;

    // 0x142afb88c: xor r8, rax
    r8 = t4;

    // 0x142afb88f: imul r8, rax
    r8 = t5;

    // 0x142afb893: mov rcx, r8
    rcx = v4837;

    // 0x142afb896: shr rcx, 0x3c
    rcx = t6;

    // 0x142afb89a: mov r9, r8
    r9 = v4837;

    // 0x142afb89d: shr r9, 0x20
    r9 = t7;

    // 0x142afb8a1: shr r9, cl
    r9 = t8;

    // 0x142afb8ab: xor r9, r8
    r9 = t9;

    // 0x142afb8ae: imul r9, rax
    r9 = t10;

    // 0x142afb8bc: mov r8, rdi
    r8 = v4826;

    // 0x142afb8bf: xor r8, rax
    r8 = t11;

    // 0x142afb8c2: imul r8, rax
    r8 = t12;

    // 0x142afb8c6: mov rcx, r8
    rcx = v4906;

    // 0x142afb8c9: shr rcx, 0x3c
    rcx = t13;

    // 0x142afb8cd: mov r10, r8
    r10 = v4906;

    // 0x142afb8d0: shr r10, 0x20
    r10 = t14;

    // 0x142afb8d4: shr r10, cl
    r10 = t15;

    // 0x142afb8d7: xor r10, r8
    r10 = t16;

    // 0x142afb8da: imul r10, rax
    r10 = t17;

    // 0x142afb8de: xor r10, r9
    r10 = t18;

    // 0x142afb8eb: xor rax, r10
    rax = t19;

    // 0x142afb8f8: mov rbx, rdi
    rbx = v4826;

    // 0x142afb8fb: xor rbx, r10
    rbx = t20;

    // 0x142afb8fe: imul rbx, r10
    rbx = t21;

    // 0x142afb902: mov rcx, rbx
    rcx = v4973;

    // 0x142afb905: shr rcx, 0x3c
    rcx = t22;

    // 0x142afb909: mov r8, rbx
    r8 = v4973;

    // 0x142afb90c: shr r8, 0x20
    r8 = t23;

    // 0x142afb910: shr r8, cl
    r8 = t24;

    // 0x142afb913: xor r8, rbx
    r8 = t25;

    // 0x142afb916: imul r8, r10
    r8 = t26;

    // 0x142afb91a: xor r8, r9
    r8 = t27;

    // 0x142afb927: mov rbx, rdi
    rbx = v4826;

    // 0x142afb92a: mov rdx, rdi
    rdx = v4826;

    // 0x142afb92d: xor rbx, r10
    rbx = t28;

    // 0x142afb930: imul rbx, r10
    rbx = t29;

    // 0x142afb934: mov rcx, rbx
    rcx = v5033;

    // 0x142afb937: shr rcx, 0x3c
    rcx = t30;

    // 0x142afb93b: mov r14, rbx
    r14 = v5033;

    // 0x142afb93e: shr r14, 0x20
    r14 = t31;

    // 0x142afb942: shr r14, cl
    r14 = t32;

    // 0x142afb94f: xor rcx, r8
    rcx = t33;

    // 0x142afb952: or rcx, rax
    rcx = t34;

    // 0x142afb955: xor r14, rbx
    r14 = t35;

    // 0x142afb958: imul r14, r10
    r14 = t36;

    // 0x142afb95c: xor r14, r9
    r14 = t37;

    // 0x142afb969: xor r8, r14
    r8 = t38;

    // 0x142afb98b: sub rax, rsi
    rax = v5140;

    // 0x142afb994: or r8, rcx
    r8 = t39;

    // 0x142afb997: sete dil
    rdi = t40;

    // 0x142afb9a5: mov r10, rdx
    r10 = v5024;

    // 0x142afb9a8: xor r10, r8
    r10 = t41;

    // 0x142afb9ab: imul r10, r8
    r10 = t42;

    // 0x142afb9af: mov rcx, r10
    rcx = v5181;

    // 0x142afb9b2: shr rcx, 0x3c
    rcx = t43;

    // 0x142afb9b6: mov rbx, r10
    rbx = v5181;

    // 0x142afb9b9: shr rbx, 0x20
    rbx = t44;

    // 0x142afb9bd: shr rbx, cl
    rbx = t45;

    // 0x142afb9ca: xor rbx, r10
    rbx = t46;

    // 0x142afb9cd: imul rbx, r8
    rbx = t47;

    // 0x142afb9d1: xor rbx, r9
    rbx = t48;

    // 0x142afb9d4: add rax, rsi
    rax = v5105;

    // 0x142afb9d7: sub rbx, rax
    rbx = v5239;

    // 0x142afb9e4: add rcx, rbx
    rcx = t49;

    // 0x142afb9eb: add rcx, rax
    rcx = v5246;

    // 0x142afb9ee: mov r10, rcx
    r10 = v5276;

    // 0x142afba0a: mov rsi, rcx
    rsi = v5288;

    // 0x142afba0d: mov rdi, rcx
    rdi = v5288;

    // 0x142afba17: mov rcx, rsi
    rcx = v5305;

    // 0x142afba1e: mov rdx, rsi
    rdx = v5305;

    // 0x142afba32: mov rbx, rdi
    rbx = v5296;

    // 0x142afba3c: mov rcx, rbx
    rcx = v5345;

    // 0x142afba43: mov r14, rbx
    r14 = v5345;

    // 0x142afba75: mov r8, rdi
    r8 = v5296;

    // 0x142afba7f: mov rcx, r8
    rcx = v5423;

    // 0x142afba86: mov rbx, r8
    rbx = v5423;

    // 0x142afba8d: shr rbx, cl
    rbx = v5438;

    // 0x142afbab1: mov rbx, rdi
    rbx = v5296;

    // 0x142afbab4: mov r9, rdi
    r9 = v5296;

    // 0x142afbac5: mov rcx, rbx
    rcx = v5503;

    // 0x142afbacc: mov r14, rbx
    r14 = v5503;

    // 0x142afbaf0: mov r8, qword ptr [rbp - 0x10]
    r8 = v2851;

    // 0x142afbb04: mov r13, r10
    r13 = v5284;

    // 0x142afbb07: sub rbx, r10
    rbx = v5577;

    // 0x142afbb20: mov rdi, rcx
    rdi = v5620;

    // 0x142afbb31: mov rsi, r9
    rsi = v5483;

    // 0x142afbb3b: mov rcx, rsi
    rcx = v5639;

    // 0x142afbb42: mov r14, rsi
    r14 = v5639;

    // 0x142afbb60: sub r14, r10
    r14 = v5697;

    // 0x142afbb67: sub r14, rbx
    r14 = v5704;

    // 0x142afbb85: mov r11, qword ptr [rbp - 0x48]
    r11 = v3343;

    // 0x142afbb89: mov rsi, r11
    rsi = v5754;

    // 0x142afbb8c: xor rsi, rdx
    rsi = v5752;

    // 0x142afbb93: mov rcx, rsi
    rcx = v5765;

    // 0x142afbb9a: mov r14, rsi
    r14 = v5765;

    // 0x142afbbb5: mov r12, r11
    r12 = v5754;

    // 0x142afbbb8: xor r12, r15
    r12 = v5794;

    // 0x142afbbbf: mov rcx, r12
    rcx = v5816;

    // 0x142afbbc6: mov rax, r12
    rax = v5816;

    // 0x142afbbe2: mov r9, qword ptr [rbp - 0x28]
    r9 = v4375;

    // 0x142afbbf2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3730;

    // 0x142afbc00: add rdx, r13
    rdx = v5579;

    // 0x142afbc0d: sub rsi, rdx
    rsi = v5907;

    // 0x142afbc46: mov r15, r11
    r15 = v5754;

    // 0x142afbc49: xor r15, r14
    r15 = v5971;

    // 0x142afbc50: mov rcx, r15
    rcx = v5982;

    // 0x142afbc57: mov r12, r15
    r12 = v5982;

    // 0x142afbc88: mov r15, r11
    r15 = v5754;

    // 0x142afbc8b: xor r15, r14
    r15 = v6045;

    // 0x142afbc92: mov rcx, r15
    rcx = v6056;

    // 0x142afbc99: mov r12, r15
    r12 = v6056;

    // 0x142afbcd9: xor r11, r14
    r11 = v6145;

    // 0x142afbce0: mov rcx, r11
    rcx = v6154;

    // 0x142afbce7: mov r8, r11
    r8 = v6154;

    // 0x142afbcff: mov rax, r8
    rax = v6194;

    // 0x142afbd02: sub rax, qword ptr [rbp - 0x30]
    rax = v6212;

    // 0x142afbd06: sub rax, qword ptr [rbp - 0x40]
    rax = v6214;

    // 0x142afbd0a: sub rax, r10
    rax = v6222;

    // 0x142afbd0d: sub rax, rsi
    rax = v6230;

    // 0x142afbd1d: add rdx, qword ptr [rbp - 0xe8]
    rdx = v2792;

    // 0x142afbd24: add rdx, rsi
    rdx = v6256;

    // 0x142afbd3e: mov r11, rdx
    r11 = v6284;

    // 0x142afbd41: add rax, rcx
    rax = v6274;

    // 0x142afbd51: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3973;

    // 0x142afbd58: mov rax, rdx
    rax = v6333;

    // 0x142afbd5e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x142afbd62: sub rsi, rax
    rsi = v6344;

    // 0x142afbd65: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4866;

    // 0x142afbd6d: add rsi, rax
    rsi = v6337;

    // 0x142afbd70: mov rax, qword ptr [rbp - 0xb0]
    rax = v5210;

    // 0x142afbd77: or rax, qword ptr [rbp - 0xb8]
    rax = v5122;

    // 0x142afbd7e: mov r12, qword ptr [rbp - 0x70]
    r12 = v3107;

    // 0x142afbd82: sub r12, rsi
    r12 = v6377;

    // 0x142afbd89: mov r8, rax
    r8 = v6370;

    // 0x142afbd8c: mov r10, r12
    r10 = v6387;

    // 0x142afbd98: mov r12, rdx
    r12 = v6333;

    // 0x142afbd9b: mov rax, rdx
    rax = v6333;

    // 0x142afbda1: sub rax, rsi
    rax = v6416;

    // 0x142afbda4: sub rax, r10
    rax = v6423;

    // 0x142afbdb5: sub rdx, rsi
    rdx = v6456;

    // 0x142afbdb8: sub rdx, r10
    rdx = v6463;

    // 0x142afbdbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3230;

    // 0x142afbdbf: sub rcx, rsi
    rcx = v6479;

    // 0x142afbdc2: sub rcx, r10
    rcx = v6481;

    // 0x142afbdc5: add r10, rsi
    r10 = v6360;

    // 0x142afbdc8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5668;

    // 0x142afbdcf: or rsi, qword ptr [rbp - 0xa8]
    rsi = v5589;

    // 0x142afbdda: sub rdx, rax
    rdx = v6471;

    // 0x142afbddd: sub rcx, rax
    rcx = v6489;

    // 0x142afbde0: add r10, rax
    r10 = v6514;

    // 0x142afbde3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5917;

    // 0x142afbdee: sub rcx, rdx
    rcx = v6526;

    // 0x142afbdf1: add r10, rdx
    r10 = v6544;

    // 0x142afbdf8: add r10, rcx
    r10 = v6564;

    // 0x142afbdff: mov r14, qword ptr [rbp - 0x110]
    r14 = v3068;

    // 0x142afbe06: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2974;

    // 0x142afbe0a: sub rdx, r14
    rdx = t50;

    // 0x142afbe0d: mov rax, rdi
    rax = v6354;

    // 0x142afbe14: lea rcx, [r14 + rax]
    rcx = v6587;

    // 0x142afbe18: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3081;

    // 0x142afbe1f: sub r9, rcx
    r9 = t51;

    // 0x142afbe2a: add rax, r9
    rax = v6628;

    // 0x142afbe2d: sub rdx, rax
    rdx = v6591;

    // 0x142afbe30: mov rax, qword ptr [rbp - 0xc8]
    rax = v3094;

    // 0x142afbe37: sub rax, rcx
    rax = t52;

    // 0x142afbe3a: sub rax, r9
    rax = v6650;

    // 0x142afbe3d: add r9, rcx
    r9 = v6605;

    // 0x142afbe40: mov r10, rsi
    r10 = v6507;

    // 0x142afbe47: mov rcx, rsi
    rcx = v6507;

    // 0x142afbe4a: or rcx, rbx
    rcx = v6542;

    // 0x142afbe55: sub rdx, rax
    rdx = v6640;

    // 0x142afbe58: add r9, rax
    r9 = v6666;

    // 0x142afbe63: add r9, rdx
    r9 = v6719;

    // 0x142afbe79: mov rax, r11
    rax = v6295;

    // 0x142afbe7c: or rax, rbx
    rax = v6542;

    // 0x142afbe82: or rdx, rax
    rdx = v6797;

    // 0x142afbe98: imul rcx, rdx
    rcx = v6819;

    // 0x142afbea7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3016;

    // 0x142afbeab: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3055;

    // 0x142afbeb2: sub rdx, rsi
    rdx = v6846;

    // 0x142afbeb5: mov rcx, r8
    rcx = v6391;

    // 0x142afbeb8: or rcx, rdi
    rcx = v6354;

    // 0x142afbebf: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3174;

    // 0x142afbec6: sub rdi, rsi
    rdi = v6871;

    // 0x142afbec9: sub rdi, rcx
    rdi = v6873;

    // 0x142afbecc: sub rdx, rcx
    rdx = v6850;

    // 0x142afbecf: add rcx, rsi
    rcx = v6848;

    // 0x142afbed6: add rcx, rdi
    rcx = v6905;

    // 0x142afbed9: sub rdx, rdi
    rdx = v6889;

    // 0x142afbee0: add rdx, rcx
    rdx = v6909;

    // 0x142afbeea: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3120;

    // 0x142afbef1: or eax, ecx
    rax = t53;

    // 0x142afbef3: lea esi, [r12 + rcx]
    rsi = t54;

    // 0x142afbef7: mov rdi, rcx
    rdi = v6950;

    // 0x142afbefa: mov ecx, esi
    rcx = t54;

    // 0x142afbf0a: and ecx, r11d
    rcx = t55;

    // 0x142afbf10: mov rax, rdi
    rax = v6963;

    // 0x142afbf13: mov r15, rdi
    r15 = v6963;

    // 0x142afbf16: shr rax, 0x1e
    rax = t56;

    // 0x142afbf1a: mov r13, r12
    r13 = v6412;

    // 0x142afbf27: lea ebx, [rax + r13]
    rbx = t57;

    // 0x142afbf2b: or r13d, eax
    r13 = t58;

    // 0x142afbf32: seta dil
    rdi = t59;

    // 0x142afbf3b: seta r8b
    r8 = t60;

    // 0x142afbf3f: add ebx, edi
    rbx = t61;

    // 0x142afbf41: mov edx, ebx
    rdx = t61;

    // 0x142afbf43: sub ebx, r13d
    rbx = t62;

    // 0x142afbf46: sub ebx, r8d
    rbx = t63;

    // 0x142afbf49: mov r9d, ebx
    r9 = t63;

    // 0x142afbf4c: shl rbx, 0x1e
    rbx = t64;

    // 0x142afbf50: or rsi, rbx
    rsi = v7106;

    // 0x142afbf53: and edx, r11d
    rdx = t65;

    // 0x142afbf56: and r9d, r11d
    r9 = t66;

    // 0x142afbf59: mov rcx, r15
    rcx = v7003;

    // 0x142afbf5c: shr rcx, 0x3c
    rcx = t67;

    // 0x142afbf60: mov r15, r12
    r15 = v6412;

    // 0x142afbf6a: or bl, cl
    rbx = t68;

    // 0x142afbf6f: seta r10b
    r10 = t69;

    // 0x142afbf73: add eax, edi
    rax = t70;

    // 0x142afbf7a: sete al
    rax = t71;

    // 0x142afbf7d: and dil, al
    rdi = t72;

    // 0x142afbf80: or dil, r10b
    rdi = t73;

    // 0x142afbf86: seta al
    rax = t74;

    // 0x142afbf89: add r13d, r8d
    r13 = t75;

    // 0x142afbf8c: neg r13d
    r13 = t76;

    // 0x142afbf96: sete dl
    rdx = t77;

    // 0x142afbf99: add r15b, cl
    r15 = t68;

    // 0x142afbf9c: add r15b, dil
    r15 = t78;

    // 0x142afbf9f: and r8b, dl
    r8 = t79;

    // 0x142afbfa2: or r8b, al
    r8 = t80;

    // 0x142afbfa5: add r8b, bl
    r8 = t81;

    // 0x142afbfa8: sub r15b, r8b
    r15 = t82;

    // 0x142afbfb5: and rdi, rsi
    rdi = t83;

    // 0x142afbfb8: movzx eax, r15b
    rax = t84;

    // 0x142afbfbc: shl rax, 0x3c
    rax = t85;

    // 0x142afbfc0: or rdi, rax
    rdi = t86;

    // 0x142afbfc3: mov rcx, r12
    rcx = v6412;

    // 0x142afbfc6: or rcx, r14
    rcx = v6587;

    // 0x142afbfc9: lea rax, [r12 + r14]
    rax = v6587;

    // 0x142afbfcd: mov r8, rax
    r8 = v7324;

    // 0x142afbfd0: sub r8, rcx
    r8 = t87;

    // 0x142afbfd3: mov r13, qword ptr [rbp - 0x80]
    r13 = v3042;

    // 0x142afbfd7: sub r13, rdi
    r13 = t88;

    // 0x142afbfe3: add rdi, r13
    rdi = v7308;

    // 0x142afbfe6: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3094;

    // 0x142afbfed: sub r11, rdi
    r11 = t89;

    // 0x142afbfff: mov rdx, r14
    rdx = v6587;

    // 0x142afc002: and rdx, rcx
    rdx = t90;

    // 0x142afc005: mov rsi, rax
    rsi = v7324;

    // 0x142afc008: and rsi, rcx
    rsi = t91;

    // 0x142afc00b: mov r15, r12
    r15 = v6412;

    // 0x142afc012: mov r9, r14
    r9 = v6587;

    // 0x142afc015: shr r9, 0x22
    r9 = t92;

    // 0x142afc01c: or ebx, r9d
    rbx = t93;

    // 0x142afc022: adc r15d, r9d
    r15 = t94;

    // 0x142afc025: and rcx, r8
    rcx = t95;

    // 0x142afc02b: sbb r15d, ebx
    r15 = t96;

    // 0x142afc02e: shl r15, 0x22
    r15 = t97;

    // 0x142afc032: or r15, rcx
    r15 = t98;

    // 0x142afc035: mov rsi, r15
    rsi = v7479;

    // 0x142afc038: sub rsi, rdi
    rsi = t99;

    // 0x142afc03b: sub rsi, r11
    rsi = v7488;

    // 0x142afc043: lea rdx, [rdi + r11]
    rdx = v7361;

    // 0x142afc047: add rdx, rsi
    rdx = v7508;

    // 0x142afc054: mov r9, r12
    r9 = v6412;

    // 0x142afc05a: and rax, rcx
    rax = t100;

    // 0x142afc05d: mov r10, r14
    r10 = v6587;

    // 0x142afc060: shr r10, 0x27
    r10 = t101;

    // 0x142afc06b: or ebx, r10d
    rbx = t102;

    // 0x142afc071: adc r12d, r10d
    r12 = t103;

    // 0x142afc074: and r8, rcx
    r8 = t104;

    // 0x142afc07a: sbb r12d, ebx
    r12 = t105;

    // 0x142afc07d: sub r8, rdi
    r8 = t106;

    // 0x142afc080: shl r12, 0x27
    r12 = t107;

    // 0x142afc084: add r8, r12
    r8 = t108;

    // 0x142afc087: sub r8, r11
    r8 = v7618;

    // 0x142afc08a: add r11, r13
    r11 = v7357;

    // 0x142afc08d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7338;

    // 0x142afc091: sub rdi, r11
    rdi = v7642;

    // 0x142afc094: sub r8, rsi
    r8 = v7626;

    // 0x142afc097: sub rdi, rsi
    rdi = v7644;

    // 0x142afc09a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5917;

    // 0x142afc0a5: add rdx, r8
    rdx = v7510;

    // 0x142afc0a8: sub rdi, r8
    rdi = v7660;

    // 0x142afc0ab: mov r13, qword ptr [rbp - 0x30]
    r13 = v6295;

    // 0x142afc0b3: add rdi, rdx
    rdi = v7674;

    // 0x142afc0b6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3055;

    // 0x142afc0bd: mov rax, qword ptr [rbp - 0x148]
    rax = v3380;

    // 0x142afc0c4: sub rax, rsi
    rax = v7706;

    // 0x142afc0d9: sub r9, rax
    r9 = v7722;

    // 0x142afc0dc: add rax, rsi
    rax = v7704;

    // 0x142afc0e3: add r9, rax
    r9 = v7734;

    // 0x142afc0e6: sub r14, r15
    r14 = t109;

    // 0x142afc0e9: imul r14, qword ptr [rbp - 0x38]
    r14 = v7754;

    // 0x142afc0ee: add r14, r15
    r14 = t110;

    // 0x142afc0f1: mov r8, r14
    r8 = v7766;

    // 0x142afc0f4: mov rcx, rsi
    rcx = v7704;

    // 0x142afc135: mov r10, qword ptr [rbp - 0x130]
    r10 = v4268;

    // 0x142afc13c: mov r11, qword ptr [rbp - 0x118]
    r11 = v4433;

    // 0x142afc14a: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x142afc151: mov r11, qword ptr [rbp - 0x40]
    r11 = v6297;

    // 0x142afc159: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6568;

    // 0x142afc162: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6742;

    // 0x142afc16b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6827;

    // 0x142afc174: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6929;

    // 0x142afc1aa: or rax, rcx
    rax = v8011;

    // 0x142afc1ad: mov r14, qword ptr [rbp - 0x18]
    r14 = v6391;

    // 0x142afc1b1: mov rcx, r14
    rcx = v8039;

    // 0x142afc1b4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5589;

    // 0x142afc1bb: or rcx, r9
    rcx = v8043;

    // 0x142afc1be: mov r10, qword ptr [rbp - 0x98]
    r10 = v5668;

    // 0x142afc1c5: or rcx, r10
    rcx = v8052;

    // 0x142afc1c8: mov r15, qword ptr [rbp - 0x68]
    r15 = v4866;

    // 0x142afc1cc: or rcx, r15
    rcx = v8061;

    // 0x142afc1cf: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3081;

    // 0x142afc1d6: sub rdx, rax
    rdx = v8070;

    // 0x142afc1dd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3503;

    // 0x142afc1e4: sub rsi, rax
    rsi = v8084;

    // 0x142afc1e7: add rax, rcx
    rax = v8080;

    // 0x142afc1ea: sub rsi, rcx
    rsi = v8086;

    // 0x142afc1ed: sub rdx, rcx
    rdx = v8072;

    // 0x142afc1f4: add rax, rsi
    rax = v8118;

    // 0x142afc1f7: sub rdx, rsi
    rdx = v8110;

    // 0x142afc1fe: add rdx, rax
    rdx = v8122;

    // 0x142afc209: mov rax, qword ptr [rbp - 0xd0]
    rax = v3120;

    // 0x142afc210: sub rax, qword ptr [rbp - 0x140]
    rax = t111;

    // 0x142afc217: sub rax, qword ptr [rbp - 0x170]
    rax = t112;

    // 0x142afc228: add rcx, rax
    rcx = t113;

    // 0x142afc22b: mov al, byte ptr [rbp - 0x10]
    rax = t114;

    // 0x142afc22e: or al, byte ptr [rbp - 2]
    rax = t115;

    // 0x142afc237: mov rdx, rax
    rdx = v8200;

    // 0x142afc23a: or rdx, r13
    rdx = v8207;

    // 0x142afc23d: imul rdx, rcx
    rdx = v8181;

    // 0x142afc241: add rdx, qword ptr [rbp - 0x178]
    rdx = t116;

    // 0x142afc248: mov r8, qword ptr [rbp - 0x180]
    r8 = v3146;

    // 0x142afc260: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3133;

    // 0x142afc294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5958;

    // 0x142afc29d: or rdx, rax
    rdx = v8200;

    // 0x142afc2a0: imul rdi, rdx
    rdi = v8260;

    // 0x142afc2a4: imul rdx, rsi
    rdx = v8252;

    // 0x142afc2c6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3159;

    // 0x142afc2cd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4498;

    // 0x142afc2d4: sub rcx, rdx
    rcx = v8359;

    // 0x142afc2db: add rdx, rcx
    rdx = v8371;

    // 0x142afc2de: mov rax, qword ptr [rbp - 0x78]
    rax = v3003;

    // 0x142afc2e2: sub rax, rdx
    rax = v8383;

    // 0x142afc2e5: mov rsi, rdx
    rsi = v8375;

    // 0x142afc2ec: add rcx, rax
    rcx = v8395;

    // 0x142afc2f7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3283;

    // 0x142afc2fe: sub rdx, rsi
    rdx = v8419;

    // 0x142afc301: sub rdx, rax
    rdx = v8421;

    // 0x142afc304: add rax, rsi
    rax = v8393;

    // 0x142afc307: sub rdx, rcx
    rdx = v8429;

    // 0x142afc30a: add rax, rcx
    rax = v8415;

    // 0x142afc311: add rax, rdx
    rax = v8461;

    // 0x142afc31c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4703;

    // 0x142afc323: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6194;

    // 0x142afc33e: mov rdx, rcx
    rdx = v8506;

    // 0x142afc352: add rcx, rax
    rcx = v8518;

    // 0x142afc383: add rcx, rdx
    rcx = v8561;

    // 0x142afc38e: sub rdx, rcx
    rdx = v8557;

    // 0x142afc39b: add rsi, rdx
    rsi = v8583;

    // 0x142afc3a6: sub rdx, rsi
    rdx = v8575;

    // 0x142afc3b3: add rdi, rdx
    rdi = v8605;

    // 0x142afc3ba: sub rdx, rdi
    rdx = v8597;

    // 0x142afc3c7: add r8, rdx
    r8 = v8627;

    // 0x142afc3ce: sub rdx, r8
    rdx = v8619;

    // 0x142afc3db: add r9, rdx
    r9 = v8649;

    // 0x142afc3e2: sub rdx, r9
    rdx = v8641;

    // 0x142afc3ef: add r10, rdx
    r10 = v8671;

    // 0x142afc3f6: add rax, qword ptr [rbp - 0xd8]
    rax = v3029;

    // 0x142afc3fd: add rax, rcx
    rax = v8685;

    // 0x142afc400: add rax, rsi
    rax = v8693;

    // 0x142afc403: add rax, rdi
    rax = v8701;

    // 0x142afc406: add rax, r8
    rax = v8709;

    // 0x142afc409: add rax, r9
    rax = v8717;

    // 0x142afc40c: add rax, r10
    rax = v8725;

    // 0x142afc426: pop rbp
    rbp = v2057;

    // 0x1403dfd56: mov rsp, r12
    rsp = v7901;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7916;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7929;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7942;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7955;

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
    r9 = v7696;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7746;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7774;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8142;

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
    rdi = v8220;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8465;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8791;

    // 0x14014ff7b: mov rax, rcx
    rax = v8785;

    // 0x14014ff88: mov r10, rsi
    r10 = v8919;

    // 0x14014ff8b: imul r10, r8
    r10 = t117;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8927;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t118;

    // 0x14014ff96: mov rcx, r10
    rcx = v8927;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t119;

    // 0x14014ff9d: shr rbx, cl
    rbx = t120;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8841;

    // 0x14014ffa3: xor rbx, r10
    rbx = t121;

    // 0x14014ffa6: imul rbx, r8
    rbx = t122;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t123;

    // 0x14014ffb1: or rax, r9
    rax = v8815;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t124;

    // 0x14014ffc9: neg rcx
    rcx = t125;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t126;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t127;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t128;

    // 0x14014fff8: imul rdx, rbx
    rdx = t129;

    // 0x140150003: sub r9, rdx
    r9 = t130;

    // 0x140150006: mov rdx, rax
    rdx = v8983;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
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
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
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

    // 0x140418cc2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142435bdb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142435bec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142afb12c: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142afb13b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x8c;
    *(uint8_t*)0x7fff001fed4e = 0x91;
    *(uint8_t*)0x7fff001fed4d = 0xac;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x9a;
    *(uint8_t*)0x7fff001fed4a = 0x1e;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x142afb147: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t215;
    *(uint8_t*)0x7fff001fee1e = t216;
    *(uint8_t*)0x7fff001fee1d = t217;
    *(uint8_t*)0x7fff001fee1c = t218;
    *(uint8_t*)0x7fff001fee1b = t219;
    *(uint8_t*)0x7fff001fee1a = t220;
    *(uint8_t*)0x7fff001fee19 = t221;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x142afb15d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x51a48fa9c91b2963;

    // 0x142afb160: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142afb170: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa35ea75415174c66;

    // 0x142afb176: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x142afb18f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf0c28a465cf079ee;

    // 0x142afb1a0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa35ea75415174c65;

    // 0x142afb1b5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x51a48fa9c91b2964;

    // 0x142afb1f7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t222;
    *(uint8_t*)0x7fff001fedde = t223;
    *(uint8_t*)0x7fff001feddd = t224;
    *(uint8_t*)0x7fff001feddc = t225;
    *(uint8_t*)0x7fff001feddb = t226;
    *(uint8_t*)0x7fff001fedda = t227;
    *(uint8_t*)0x7fff001fedd9 = t228;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x142afb206: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3003;

    // 0x142afb20f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t229;
    *(uint8_t*)0x7fff001fee16 = t230;
    *(uint8_t*)0x7fff001fee15 = t231;
    *(uint8_t*)0x7fff001fee14 = t232;
    *(uint8_t*)0x7fff001fee13 = t233;
    *(uint8_t*)0x7fff001fee12 = t234;
    *(uint8_t*)0x7fff001fee11 = t235;
    *(uint64_t*)0x7fff001fee10 = v3016;

    // 0x142afb21b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3029;

    // 0x142afb22a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t236;
    *(uint8_t*)0x7fff001fedb6 = t237;
    *(uint8_t*)0x7fff001fedb5 = t238;
    *(uint8_t*)0x7fff001fedb4 = t239;
    *(uint8_t*)0x7fff001fedb3 = t240;
    *(uint8_t*)0x7fff001fedb2 = t241;
    *(uint8_t*)0x7fff001fedb1 = t242;
    *(uint64_t*)0x7fff001fedb0 = v3042;

    // 0x142afb236: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3055;

    // 0x142afb245: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t243;
    *(uint8_t*)0x7fff001fed26 = t244;
    *(uint8_t*)0x7fff001fed25 = t245;
    *(uint8_t*)0x7fff001fed24 = t246;
    *(uint8_t*)0x7fff001fed23 = t247;
    *(uint8_t*)0x7fff001fed22 = t248;
    *(uint8_t*)0x7fff001fed21 = t249;
    *(uint64_t*)0x7fff001fed20 = v3068;

    // 0x142afb254: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t250;
    *(uint8_t*)0x7fff001fed56 = t251;
    *(uint8_t*)0x7fff001fed55 = t252;
    *(uint8_t*)0x7fff001fed54 = t253;
    *(uint8_t*)0x7fff001fed53 = t254;
    *(uint8_t*)0x7fff001fed52 = t255;
    *(uint8_t*)0x7fff001fed51 = t256;
    *(uint64_t*)0x7fff001fed50 = v3081;

    // 0x142afb263: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t257;
    *(uint8_t*)0x7fff001fed6e = t258;
    *(uint8_t*)0x7fff001fed6d = t259;
    *(uint8_t*)0x7fff001fed6c = t260;
    *(uint8_t*)0x7fff001fed6b = t261;
    *(uint8_t*)0x7fff001fed6a = t262;
    *(uint8_t*)0x7fff001fed69 = t263;
    *(uint64_t*)0x7fff001fed68 = v3094;

    // 0x142afb272: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t264;
    *(uint8_t*)0x7fff001fedc6 = t265;
    *(uint8_t*)0x7fff001fedc5 = t266;
    *(uint8_t*)0x7fff001fedc4 = t267;
    *(uint8_t*)0x7fff001fedc3 = t268;
    *(uint8_t*)0x7fff001fedc2 = t269;
    *(uint8_t*)0x7fff001fedc1 = t270;
    *(uint64_t*)0x7fff001fedc0 = v3107;

    // 0x142afb27e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t271;
    *(uint8_t*)0x7fff001fed66 = t272;
    *(uint8_t*)0x7fff001fed65 = t273;
    *(uint8_t*)0x7fff001fed64 = t274;
    *(uint8_t*)0x7fff001fed63 = t275;
    *(uint8_t*)0x7fff001fed62 = t276;
    *(uint8_t*)0x7fff001fed61 = t277;
    *(uint64_t*)0x7fff001fed60 = v3120;

    // 0x142afb28d: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3133;

    // 0x142afb29c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3146;

    // 0x142afb2ab: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t278;
    *(uint8_t*)0x7fff001fecae = t279;
    *(uint8_t*)0x7fff001fecad = t280;
    *(uint8_t*)0x7fff001fecac = t281;
    *(uint8_t*)0x7fff001fecab = t282;
    *(uint8_t*)0x7fff001fecaa = t283;
    *(uint8_t*)0x7fff001feca9 = t284;
    *(uint64_t*)0x7fff001feca8 = v3159;

    // 0x142afb2c0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3174;

    // 0x142afb2fc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t285;
    *(uint8_t*)0x7fff001fede6 = t286;
    *(uint8_t*)0x7fff001fede5 = t287;
    *(uint8_t*)0x7fff001fede4 = t288;
    *(uint8_t*)0x7fff001fede3 = t289;
    *(uint8_t*)0x7fff001fede2 = t290;
    *(uint8_t*)0x7fff001fede1 = t291;
    *(uint64_t*)0x7fff001fede0 = v3230;

    // 0x142afb300: mov word ptr [r8 + rcx], ax
    *(uint8_t*)0x7fff001fec81 = t291;
    *(uint16_t*)0x7fff001fec80 = t292;

    // 0x142afb334: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t293;
    *(uint8_t*)0x7fff001fec9e = t294;
    *(uint8_t*)0x7fff001fec9d = t295;
    *(uint8_t*)0x7fff001fec9c = t296;
    *(uint8_t*)0x7fff001fec9b = t297;
    *(uint8_t*)0x7fff001fec9a = t298;
    *(uint8_t*)0x7fff001fec99 = t299;
    *(uint64_t*)0x7fff001fec98 = v3283;

    // 0x142afb33b: mov word ptr [r8 + rcx], ax
    *(uint8_t*)0x7fff001fec81 = t299;
    *(uint16_t*)0x7fff001fec80 = t300;

    // 0x142afb372: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3343;

    // 0x142afb376: mov qword ptr [r8 + rcx], rax
    *(uint64_t*)0x7fff001fec80 = v3343;

    // 0x142afb3a1: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x7b;
    *(uint8_t*)0x7fff001fecc6 = 0x6a;
    *(uint8_t*)0x7fff001fecc5 = 0xa9;
    *(uint8_t*)0x7fff001fecc4 = 0xa3;
    *(uint8_t*)0x7fff001fecc3 = 0x87;
    *(uint8_t*)0x7fff001fecc2 = 0xd;
    *(uint8_t*)0x7fff001fecc1 = 0x57;
    *(uint64_t*)0x7fff001fecc0 = v3390;

    // 0x142afb3b8: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xce;
    *(uint8_t*)0x7fff001fecbe = 0xf;
    *(uint8_t*)0x7fff001fecbd = 0x9b;
    *(uint8_t*)0x7fff001fecbc = 0xbe;
    *(uint8_t*)0x7fff001fecbb = 0xb2;
    *(uint8_t*)0x7fff001fecba = 0x16;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v3418;

    // 0x142afb3c6: mov qword ptr [rax + rcx], rbx
    *(uint64_t*)0x7fff001fec80 = v3380;

    // 0x142afb3cd: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x56;
    *(uint8_t*)0x7fff001fecee = 0xf;
    *(uint8_t*)0x7fff001feced = 0x24;
    *(uint8_t*)0x7fff001fecec = 0x3f;
    *(uint8_t*)0x7fff001feceb = 0xd1;
    *(uint8_t*)0x7fff001fecea = 0xe5;
    *(uint8_t*)0x7fff001fece9 = 0xef;
    *(uint64_t*)0x7fff001fece8 = v3380;

    // 0x142afb3ee: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2864;

    // 0x142afb3f8: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0xae;
    *(uint8_t*)0x7fff001fecde = 0x11;
    *(uint8_t*)0x7fff001fecdd = 0xa3;
    *(uint8_t*)0x7fff001fecdc = 0xbe;
    *(uint8_t*)0x7fff001fecdb = 0xb2;
    *(uint8_t*)0x7fff001fecda = 0x19;
    *(uint8_t*)0x7fff001fecd9 = 0xe4;
    *(uint64_t*)0x7fff001fecd8 = v3503;

    // 0x142afb43b: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fec80 = v3460;

    // 0x142afb46c: mov dword ptr [r8 + rcx], eax
    *(uint32_t*)0x7fff001fec80 = 0x51f9f524;

    // 0x142afb491: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001fec87 = t264;
    *(uint8_t*)0x7fff001fec86 = t265;
    *(uint8_t*)0x7fff001fec85 = t266;
    *(uint8_t*)0x7fff001fec84 = t267;
    *(uint8_t*)0x7fff001fec83 = t268;
    *(uint8_t*)0x7fff001fec82 = t269;
    *(uint8_t*)0x7fff001fec81 = t270;
    *(uint64_t*)0x7fff001fec80 = v3107;

    // 0x142afb4c6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x9a;
    *(uint8_t*)0x7fff001fece6 = 0xef;
    *(uint8_t*)0x7fff001fece5 = 0xac;
    *(uint8_t*)0x7fff001fece4 = 0xfa;
    *(uint8_t*)0x7fff001fece3 = 0x4d;
    *(uint8_t*)0x7fff001fece2 = 0x98;
    *(uint8_t*)0x7fff001fece1 = 0x40;
    *(uint64_t*)0x7fff001fece0 = v3734;

    // 0x142afb4dc: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x4e;
    *(uint8_t*)0x7fff001fecd6 = 0x11;
    *(uint8_t*)0x7fff001fecd5 = 0x24;
    *(uint8_t*)0x7fff001fecd4 = 0x40;
    *(uint8_t*)0x7fff001fecd3 = 0x2e;
    *(uint8_t*)0x7fff001fecd2 = 0x15;
    *(uint8_t*)0x7fff001fecd1 = 0xed;
    *(uint64_t*)0x7fff001fecd0 = v3761;

    // 0x142afb4e7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3780;

    // 0x142afb4fc: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x4e;
    *(uint8_t*)0x7fff001fec86 = 0x11;
    *(uint8_t*)0x7fff001fec85 = 0x24;
    *(uint8_t*)0x7fff001fec84 = 0x40;
    *(uint8_t*)0x7fff001fec83 = 0x2e;
    *(uint8_t*)0x7fff001fec82 = 0x15;
    *(uint8_t*)0x7fff001fec81 = 0xed;
    *(uint128_t*)0x7fff001fec80 = 0x4e1124402e15edac;

    // 0x142afb592: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3973;

    // 0x142afb695: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3730;

    // 0x142afb69f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xf1;
    *(uint8_t*)0x7fff001fed06 = 0x64;
    *(uint8_t*)0x7fff001fed05 = 0xa3;
    *(uint8_t*)0x7fff001fed04 = 0x2f;
    *(uint8_t*)0x7fff001fed03 = 0xe3;
    *(uint8_t*)0x7fff001fed02 = 0xb8;
    *(uint8_t*)0x7fff001fed01 = 0xd7;
    *(uint64_t*)0x7fff001fed00 = v4268;

    // 0x142afb735: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v4433;

    // 0x142afb7d6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4498;

    // 0x142afb81c: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x7d;
    *(uint8_t*)0x7fff001fecfe = 0x1b;
    *(uint8_t*)0x7fff001fecfd = 0x59;
    *(uint8_t*)0x7fff001fecfc = 0x98;
    *(uint8_t*)0x7fff001fecfb = 0x39;
    *(uint8_t*)0x7fff001fecfa = 0x5c;
    *(uint8_t*)0x7fff001fecf9 = 0x5;
    *(uint64_t*)0x7fff001fecf8 = v4703;

    // 0x142afb874: cmp r10, rax
    *(bytes<0>*)<sym> = 0x78c65c5a68a252f1;

    // 0x142afb8a7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4866;

    // 0x142afb970: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4375;

    // 0x142afb97a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5122;

    // 0x142afb9c3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5210;

    // 0x142afbab7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4e;
    *(uint8_t*)0x7fff001fed46 = 0xb3;
    *(uint8_t*)0x7fff001fed45 = 0x5e;
    *(uint8_t*)0x7fff001fed44 = 0x18;
    *(uint8_t*)0x7fff001fed43 = 0x1f;
    *(uint8_t*)0x7fff001fed42 = 0x72;
    *(uint8_t*)0x7fff001fed41 = 0xb4;
    *(uint64_t*)0x7fff001fed40 = v5296;

    // 0x142afbb0d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5589;

    // 0x142afbb4f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5668;

    // 0x142afbb63: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5284;

    // 0x142afbb6a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5602;

    // 0x142afbbae: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x142afbc13: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5917;

    // 0x142afbc2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf190710c6fb955c6;

    // 0x142afbc35: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5958;

    // 0x142afbc75: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa4e6dd2f78c3b9a3;

    // 0x142afbc7b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142afbcc2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4db6d44effb201c2;

    // 0x142afbcc9: mov dword ptr [rbp - 0x84], edi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142afbcfb: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x11;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0xf;
    *(uint8_t*)0x7fff001fedeb = 0x32;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v6194;

    // 0x142afbd44: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x3a;
    *(uint8_t*)0x7fff001fedf6 = 0x41;
    *(uint8_t*)0x7fff001fedf5 = 0x18;
    *(uint8_t*)0x7fff001fedf4 = 0xca;
    *(uint8_t*)0x7fff001fedf3 = 0x2b;
    *(uint8_t*)0x7fff001fedf2 = 0x55;
    *(uint8_t*)0x7fff001fedf1 = 0xa1;
    *(uint64_t*)0x7fff001fedf0 = v6297;

    // 0x142afbdfb: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6568;

    // 0x142afbe22: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6391;

    // 0x142afbe43: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6507;

    // 0x142afbe4d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6689;

    // 0x142afbe5b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6295;

    // 0x142afbe66: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t301;
    *(uint8_t*)0x7fff001fede6 = t302;
    *(uint8_t*)0x7fff001fede5 = t303;
    *(uint8_t*)0x7fff001fede4 = t304;
    *(uint8_t*)0x7fff001fede3 = t305;
    *(uint8_t*)0x7fff001fede2 = t306;
    *(uint8_t*)0x7fff001fede1 = t307;
    *(uint64_t*)0x7fff001fede0 = v6742;

    // 0x142afbe85: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6799;

    // 0x142afbea3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6827;

    // 0x142afbee3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6929;

    // 0x142afbef1: or eax, ecx
    *(bytes<0>*)<sym> = t308;

    // 0x142afbef3: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t308;

    // 0x142afbf0a: and ecx, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x142afbf27: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t310;

    // 0x142afbf2b: or r13d, eax
    *(bytes<0>*)<sym> = t310;

    // 0x142afbf30: cmp edx, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x142afbf39: cmp esi, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x142afbf3f: add ebx, edi
    *(bytes<0>*)<sym> = t312;

    // 0x142afbf43: sub ebx, r13d
    *(bytes<0>*)<sym> = t313;

    // 0x142afbf46: sub ebx, r8d
    *(bytes<0>*)<sym> = t314;

    // 0x142afbf53: and edx, r11d
    *(bytes<0>*)<sym> = t315;

    // 0x142afbf56: and r9d, r11d
    *(bytes<0>*)<sym> = t316;

    // 0x142afbf6c: cmp r10d, edx
    *(bytes<0>*)<sym> = t317;

    // 0x142afbf73: add eax, edi
    *(bytes<0>*)<sym> = t318;

    // 0x142afbf75: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t319;

    // 0x142afbf83: cmp r9d, edx
    *(bytes<0>*)<sym> = t320;

    // 0x142afbf89: add r13d, r8d
    *(bytes<0>*)<sym> = t321;

    // 0x142afbf8c: neg r13d
    *(bytes<0>*)<sym> = t322;

    // 0x142afbf8f: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t323;

    // 0x142afbfb8: movzx eax, r15b
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x142afbfda: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t326;
    *(uint8_t*)0x7fff001fedb6 = t327;
    *(uint8_t*)0x7fff001fedb5 = t328;
    *(uint8_t*)0x7fff001fedb4 = t329;
    *(uint8_t*)0x7fff001fedb3 = t330;
    *(uint8_t*)0x7fff001fedb2 = t331;
    *(uint8_t*)0x7fff001fedb1 = t332;
    *(uint64_t*)0x7fff001fedb0 = v7338;

    // 0x142afc01c: or ebx, r9d
    *(bytes<0>*)<sym> = t333;

    // 0x142afc01f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t334;

    // 0x142afc022: adc r15d, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x142afc028: cmp rsi, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x142afc02b: sbb r15d, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x142afc06b: or ebx, r10d
    *(bytes<0>*)<sym> = t338;

    // 0x142afc06e: cmp rax, r9
    *(bytes<0>*)<sym> = v7529;

    // 0x142afc071: adc r12d, r10d
    *(bytes<0>*)<sym> = t339;

    // 0x142afc077: cmp rax, r8
    *(bytes<0>*)<sym> = t340;

    // 0x142afc07a: sbb r12d, ebx
    *(bytes<0>*)<sym> = t341;

    // 0x142afc125: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x3ffffffc;

    // 0x142afc143: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7880;

    // 0x142afc147: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x3ffffffc;

    // 0x142afc155: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x3a;
    *(uint8_t*)0x7fff001fee46 = 0x41;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0x2b;
    *(uint8_t*)0x7fff001fee42 = 0x55;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v7903;

    // 0x142afc15d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7916;

    // 0x142afc166: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v7929;

    // 0x142afc16f: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7942;

    // 0x142afc178: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7955;

    // 0x142afc17d: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v7696;

    // 0x142afc185: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7746;

    // 0x142afc18d: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v7774;

    // 0x142afc201: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v8142;

    // 0x142afc27a: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
    *(uint64_t*)0x7fff001fef98 = v8220;

    // 0x142afc2b6: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v8329;

    // 0x142afc2be: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8321;

    // 0x142afc314: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8465;

    // 0x142afc355: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8530;

    // 0x1403dfd59: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x1403dfd5e;

    // 0x1403dfd66: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x1403dfd6a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8797;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t370;
    *(uint8_t*)0x7fff001fefee = t371;
    *(uint8_t*)0x7fff001fefed = t372;
    *(uint8_t*)0x7fff001fefec = t373;
    *(uint8_t*)0x7fff001fefeb = t374;
    *(uint8_t*)0x7fff001fefea = t375;
    *(uint8_t*)0x7fff001fefe9 = t376;
    *(uint64_t*)0x7fff001fefe8 = v8805;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t377;
    *(uint8_t*)0x7fff001fefe6 = t378;
    *(uint8_t*)0x7fff001fefe5 = t379;
    *(uint8_t*)0x7fff001fefe4 = t380;
    *(uint8_t*)0x7fff001fefe3 = t381;
    *(uint8_t*)0x7fff001fefe2 = t382;
    *(uint8_t*)0x7fff001fefe1 = t383;
    *(uint64_t*)0x7fff001fefe0 = v8837;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v8835;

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
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;
```
