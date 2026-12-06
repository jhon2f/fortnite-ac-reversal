# Devirtualized pseudocode — chain driver_14045668d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045668d` |
| seed | `0x47d9de1e7faa66dd` |
| insns_emulated | `4000` |
| expected_insns | `1524` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142a23a3e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3477 |
| raw mem_writes | 3947 |
| stmts after lifting | 7424 |
| constant-only writes before fold | 5618 |
| constant-only writes after fold  | 5618 |
| byte-stores coalesced | 388 |
| stmts killed by DCE | 3692 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe860
   rip = 0x142a23a41
```

## CSE common sub-expressions

```
    t1 = (v4858 - v4860)
    t2 = zext<?>(v5744)
    t3 = zext<?>(v5747)
    t4 = zext<?>(v5762)
    t5 = zext<?>(v5765)
    t6 = zext<?>(v5773)
    t7 = zext<?>(v5784)
    t8 = zext<?>(v5787)
    t9 = zext<?>(v5795)
   t10 = zext<?>(v5804)
   t11 = zext<?>(v5807)
   t12 = zext<?>(v5816)
   t13 = (v5824 >> 0x1d)
   t14 = zext<?>(v5833)
   t15 = zext<?>(v5849)
   t16 = (v5864 >> 0x1c)
   t17 = zext<?>(v5884)
   t18 = zext<?>(v5887)
   t19 = concat(0x0, ((v5904 == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, (((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v5929)
   t22 = zext<?>(v5934)
   t23 = zext<?>(v5939)
   t24 = zext<?>(v5948)
   t25 = (v5949 << 0x1d)
   t26 = (v5817 | v5959)
   t27 = zext<?>(v5973)
   t28 = zext<?>(v5981)
   t29 = (v5989 >> 0x3a)
   t30 = (v6011 >> 0x39)
   t31 = zext<?>(v6031)
   t32 = concat(extract<63:8>(v6032), (extract<7:0>(v6013) & 0x39))
   t33 = concat(extract<63:8>(v5930), ((v6046 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, (((v5904 == 1) ? 0x1 : 0x0) & ((v6046 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x11c25c, ((v6059 == 1) ? 0x1 : 0x0))
   t36 = concat(0x11c25c, (((v6059 == 1) ? 0x1 : 0x0) | (((v5904 == 1) ? 0x1 : 0x0) & ((v6046 == 1) ? 0x1 : 0x0))))
   t37 = concat(extract<63:8>(v6013), (((~(v6076) & ~(v6080)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6084)
   t39 = concat(extract<63:8>(v6085), ((v6091 == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, ((((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0) & ((v6091 == 1) ? 0x1 : 0x0)))
   t41 = concat(0x0, (((((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0) & ((v6091 == 1) ? 0x1 : 0x0)) | (((~(v6076) & ~(v6080)) == 1) ? 0x1 : 0x0)))
   t42 = concat(0x0, ((((((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0) & ((v6091 == 1) ? 0x1 : 0x0)) | (((~(v6076) & ~(v6080)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6013) & 0x39)))
   t43 = concat(0x11c25c, ((((v6059 == 1) ? 0x1 : 0x0) | (((v5904 == 1) ? 0x1 : 0x0) & ((v6046 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5998)))
   t44 = concat(0x11c25c, (((((v6059 == 1) ? 0x1 : 0x0) | (((v5904 == 1) ? 0x1 : 0x0) & ((v6046 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5998)) - ((((((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0) & ((v6091 == 1) ? 0x1 : 0x0)) | (((~(v6076) & ~(v6080)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6013) & 0x39))))
   t45 = concat(0x11c25c, ((((((v6059 == 1) ? 0x1 : 0x0) | (((v5904 == 1) ? 0x1 : 0x0) & ((v6046 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5998)) - ((((((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0) & ((v6091 == 1) ? 0x1 : 0x0)) | (((~(v6076) & ~(v6080)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6013) & 0x39))) + 0x1c))
   t46 = zext<?>(v6142)
   t47 = (v6143 << 0x3a)
   t48 = (v5966 & v6152)
   t49 = (v6154 | v6145)
   t50 = (v6161 - v6181)
   t51 = (v6197 + v6189)
   t52 = (v7988 * v7990)
   t53 = (v8212 * v8214)
   t54 = (v8214 - v8205)
   t55 = (v8220 + v8228)
   t56 = (v8216 - v8244)
   t57 = (v8252 + v8228)
   t58 = (v8446 - v8465)
   t59 = (v8868 * v8870)
   t60 = (v8870 - v8465)
   t61 = (v8872 - v8465)
   t62 = (v8992 * v6161)
   t63 = (v9000 + v8994)
   t64 = -(v9185)
   t65 = (v9221 + v9213)
   t66 = zext<?>(v9265)
   t67 = zext<?>(v9270)
   t68 = zext<?>(v9278)
   t69 = zext<?>(v9281)
   t70 = zext<?>(v9292)
   t71 = (v9301 >> 0x1c)
   t72 = zext<?>(v9310)
   t73 = (v9337 * v9339)
   t74 = zext<?>(v9403)
   t75 = zext<?>(v9411)
   t76 = (v9421 >> 0x1d)
   t77 = zext<?>(v9432)
   t78 = concat(0x0, (((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v9475)
   t81 = zext<?>(v9486)
   t82 = zext<?>(v9494)
   t83 = zext<?>(v9503)
   t84 = zext<?>(v9512)
   t85 = (v9504 << 0x1d)
   t86 = (v9412 | v9520)
   t87 = (v9263 >> 0x39)
   t88 = zext<?>(v9543)
   t89 = (v9534 >> 0x3a)
   t90 = concat(extract<63:8>(v9520), (((~(v9560) & ~(v9564)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v9568)
   t92 = concat(extract<63:8>(v9569), ((v9582 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0) & ((v9582 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, (((((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0) & ((v9582 == 1) ? 0x1 : 0x0)) | (((~(v9560) & ~(v9564)) == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v9725), (((~(v9602) & ~(v9606)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v9753)
   t97 = zext<?>(v9762)
   t98 = concat(extract<63:8>(v9487), ((v9776 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0) & ((v9776 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0) & ((v9776 == 1) ? 0x1 : 0x0)) | (((~(v9602) & ~(v9606)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0) & ((v9776 == 1) ? 0x1 : 0x0)) | (((~(v9602) & ~(v9606)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9543)))
  t102 = concat(extract<63:8>(v9551), (extract<7:0>(v9551) + v6008))
  t103 = concat(extract<63:8>(v9551), ((extract<7:0>(v9551) + v6008) + (((((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0) & ((v9582 == 1) ? 0x1 : 0x0)) | (((~(v9560) & ~(v9564)) == 1) ? 0x1 : 0x0))))
  t104 = concat(extract<63:8>(v9551), (((extract<7:0>(v9551) + v6008) + (((((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0) & ((v9582 == 1) ? 0x1 : 0x0)) | (((~(v9560) & ~(v9564)) == 1) ? 0x1 : 0x0))) - ((((((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0) & ((v9776 == 1) ? 0x1 : 0x0)) | (((~(v9602) & ~(v9606)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9543))))
  t105 = (v9527 & v9826)
  t106 = zext<?>(v9836)
  t107 = (v9837 << 0x3a)
  t108 = (v9828 | v9839)
  t109 = (v9895 * v9846)
  t110 = zext<?>(v11941)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2058)
  t133 = extract<55:48>(v2058)
  t134 = extract<47:40>(v2058)
  t135 = extract<39:32>(v2058)
  t136 = extract<31:24>(v2058)
  t137 = extract<23:16>(v2058)
  t138 = extract<15:8>(v2058)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2051)
  t147 = extract<55:48>(v2051)
  t148 = extract<47:40>(v2051)
  t149 = extract<39:32>(v2051)
  t150 = extract<31:24>(v2051)
  t151 = extract<23:16>(v2051)
  t152 = extract<15:8>(v2051)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2403)
  t175 = extract<55:48>(v2403)
  t176 = extract<47:40>(v2403)
  t177 = extract<39:32>(v2403)
  t178 = extract<31:24>(v2403)
  t179 = extract<23:16>(v2403)
  t180 = extract<15:8>(v2403)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v3050)
  t196 = extract<55:48>(v3050)
  t197 = extract<47:40>(v3050)
  t198 = extract<39:32>(v3050)
  t199 = extract<31:24>(v3050)
  t200 = extract<23:16>(v3050)
  t201 = extract<15:8>(v3050)
  t202 = extract<63:56>(v3063)
  t203 = extract<55:48>(v3063)
  t204 = extract<47:40>(v3063)
  t205 = extract<39:32>(v3063)
  t206 = extract<31:24>(v3063)
  t207 = extract<23:16>(v3063)
  t208 = extract<15:8>(v3063)
  t209 = extract<63:56>(v3078)
  t210 = extract<55:48>(v3078)
  t211 = extract<47:40>(v3078)
  t212 = extract<39:32>(v3078)
  t213 = extract<31:24>(v3078)
  t214 = extract<23:16>(v3078)
  t215 = extract<15:8>(v3078)
  t216 = extract<63:56>(v3091)
  t217 = extract<55:48>(v3091)
  t218 = extract<47:40>(v3091)
  t219 = extract<39:32>(v3091)
  t220 = extract<31:24>(v3091)
  t221 = extract<23:16>(v3091)
  t222 = extract<15:8>(v3091)
  t223 = extract<63:56>(v3132)
  t224 = extract<55:48>(v3132)
  t225 = extract<47:40>(v3132)
  t226 = extract<39:32>(v3132)
  t227 = extract<31:24>(v3132)
  t228 = extract<23:16>(v3132)
  t229 = extract<15:8>(v3132)
  t230 = extract<63:56>(v3147)
  t231 = extract<55:48>(v3147)
  t232 = extract<47:40>(v3147)
  t233 = extract<39:32>(v3147)
  t234 = extract<31:24>(v3147)
  t235 = extract<23:16>(v3147)
  t236 = extract<15:8>(v3147)
  t237 = extract<63:56>(v3160)
  t238 = extract<55:48>(v3160)
  t239 = extract<47:40>(v3160)
  t240 = extract<39:32>(v3160)
  t241 = extract<31:24>(v3160)
  t242 = extract<23:16>(v3160)
  t243 = extract<15:8>(v3160)
  t244 = extract<63:56>(v3173)
  t245 = extract<55:48>(v3173)
  t246 = extract<47:40>(v3173)
  t247 = extract<39:32>(v3173)
  t248 = extract<31:24>(v3173)
  t249 = extract<23:16>(v3173)
  t250 = extract<15:8>(v3173)
  t251 = extract<63:56>(v3186)
  t252 = extract<55:48>(v3186)
  t253 = extract<47:40>(v3186)
  t254 = extract<39:32>(v3186)
  t255 = extract<31:24>(v3186)
  t256 = extract<23:16>(v3186)
  t257 = extract<15:8>(v3186)
  t258 = extract<63:56>(v3225)
  t259 = extract<55:48>(v3225)
  t260 = extract<47:40>(v3225)
  t261 = extract<39:32>(v3225)
  t262 = extract<31:24>(v3225)
  t263 = extract<23:16>(v3225)
  t264 = extract<15:8>(v3225)
  t265 = extract<63:56>(v4520)
  t266 = extract<55:48>(v4520)
  t267 = extract<47:40>(v4520)
  t268 = extract<39:32>(v4520)
  t269 = extract<31:24>(v4520)
  t270 = extract<23:16>(v4520)
  t271 = extract<15:8>(v4520)
  t272 = extract<31:0>(v5742)
  t273 = (v5744 & 0x1fffffff)
  t274 = extract<31:24>(v5747)
  t275 = extract<23:16>(v5747)
  t276 = extract<15:8>(v5747)
  t277 = extract<7:0>(v5747)
  t278 = (v5762 & 0x1a04fe5)
  t279 = (v5765 + v5765)
  t280 = extract<31:0>((v5742 + v5782))
  t281 = (v5784 & 0x1fffffff)
  t282 = -(v5773)
  t283 = extract<31:0>((v5742 + v5796))
  t284 = (v5804 + 0x11a04fe5)
  t285 = (v5807 & 0x1fffffff)
  t286 = extract<31:0>(v5826)
  t287 = extract<63:56>(v5826)
  t288 = extract<55:48>(v5826)
  t289 = extract<47:40>(v5826)
  t290 = extract<39:32>(v5826)
  t291 = extract<31:24>(v5826)
  t292 = extract<23:16>(v5826)
  t293 = extract<15:8>(v5826)
  t294 = (v5833 & 0x1fffffff)
  t295 = extract<31:24>(v5849)
  t296 = extract<23:16>(v5849)
  t297 = extract<15:8>(v5849)
  t298 = extract<63:56>(v5866)
  t299 = extract<55:48>(v5866)
  t300 = extract<47:40>(v5866)
  t301 = extract<39:32>(v5866)
  t302 = extract<31:24>(v5866)
  t303 = extract<23:16>(v5866)
  t304 = extract<15:8>(v5866)
  t305 = extract<31:0>(v5866)
  t306 = (v5884 & 0x384b94d)
  t307 = (v5787 - 0x11a04fe5)
  t308 = (v5816 - v5787)
  t309 = extract<31:0>((v5910 + v5836))
  t310 = extract<31:0>((v5930 + v5932))
  t311 = (v5934 - v5887)
  t312 = (v5939 - extract<31:0>(v5927))
  t313 = (v5934 & 0x1fffffff)
  t314 = (v5948 & 0x1fffffff)
  t315 = extract<63:56>(v5991)
  t316 = extract<55:48>(v5991)
  t317 = extract<47:40>(v5991)
  t318 = extract<39:32>(v5991)
  t319 = extract<31:24>(v5991)
  t320 = extract<23:16>(v5991)
  t321 = extract<15:8>(v5991)
  t322 = extract<63:56>(v6013)
  t323 = extract<55:48>(v6013)
  t324 = extract<47:40>(v6013)
  t325 = extract<39:32>(v6013)
  t326 = extract<31:24>(v6013)
  t327 = extract<23:16>(v6013)
  t328 = extract<15:8>(v6013)
  t329 = extract<31:0>(v6013)
  t330 = (v5929 & 0x1fffffff)
  t331 = (v5973 - 0x11c25ca6)
  t332 = (v5981 - v5973)
  t333 = (v5887 + extract<31:0>(v5927))
  t334 = ((((((v6059 == 1) ? 0x1 : 0x0) | (((v5904 == 1) ? 0x1 : 0x0) & ((v6046 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5998)) - ((((((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0) & ((v6091 == 1) ? 0x1 : 0x0)) | (((~(v6076) & ~(v6080)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6013) & 0x39))) + 0x1c)
  t335 = zext<?>(v6141)
  t336 = extract<63:56>(v6161)
  t337 = extract<55:48>(v6161)
  t338 = extract<47:40>(v6161)
  t339 = extract<39:32>(v6161)
  t340 = extract<31:24>(v6161)
  t341 = extract<23:16>(v6161)
  t342 = extract<15:8>(v6161)
  t343 = extract<63:56>(v8479)
  t344 = extract<55:48>(v8479)
  t345 = extract<47:40>(v8479)
  t346 = extract<39:32>(v8479)
  t347 = extract<31:24>(v8479)
  t348 = extract<23:16>(v8479)
  t349 = extract<15:8>(v8479)
  t350 = extract<31:0>(v9263)
  t351 = (v9265 & extract<31:0>(v9268))
  t352 = extract<31:0>((v9263 + v9268))
  t353 = (v9270 + v9270)
  t354 = (v9278 - v9281)
  t355 = (extract<31:0>(v9303) & extract<31:0>(v5866))
  t356 = extract<63:56>(v9318)
  t357 = extract<55:48>(v9318)
  t358 = extract<47:40>(v9318)
  t359 = extract<39:32>(v9318)
  t360 = extract<31:24>(v9318)
  t361 = extract<23:16>(v9318)
  t362 = extract<15:8>(v9318)
  t363 = (v9278 & 0x1fffffff)
  t364 = (v9292 & 0x1fffffff)
  t365 = (extract<31:0>(v9430) + extract<31:0>(v9423))
  t366 = (v5747 - v9403)
  t367 = (v9411 - v9403)
  t368 = (v9432 + extract<31:0>(v9456))
  t369 = (v9475 & 0x1fffffff)
  t370 = (v9475 - v9310)
  t371 = (v9494 - extract<31:0>(v9473))
  t372 = (0x1fffffff & v9503)
  t373 = (extract<31:0>(v9536) & extract<31:0>(v6013))
  t374 = (v5849 - v9486)
  t375 = (extract<31:0>(v9423) + extract<31:0>(v9456))
  t376 = (v9568 & 0x1fffffff)
  t377 = (v9512 - v9486)
  t378 = extract<63:56>(v9662)
  t379 = extract<55:48>(v9662)
  t380 = extract<47:40>(v9662)
  t381 = extract<39:32>(v9662)
  t382 = extract<31:24>(v9662)
  t383 = extract<23:16>(v9662)
  t384 = extract<15:8>(v9662)
  t385 = extract<63:56>(v8962)
  t386 = extract<55:48>(v8962)
  t387 = extract<47:40>(v8962)
  t388 = extract<39:32>(v8962)
  t389 = extract<31:24>(v8962)
  t390 = extract<23:16>(v8962)
  t391 = extract<15:8>(v8962)
  t392 = extract<63:56>(v9725)
  t393 = extract<55:48>(v9725)
  t394 = extract<47:40>(v9725)
  t395 = extract<39:32>(v9725)
  t396 = extract<31:24>(v9725)
  t397 = extract<23:16>(v9725)
  t398 = extract<15:8>(v9725)
  t399 = extract<63:56>(v9255)
  t400 = extract<55:48>(v9255)
  t401 = extract<47:40>(v9255)
  t402 = extract<39:32>(v9255)
  t403 = extract<31:24>(v9255)
  t404 = extract<23:16>(v9255)
  t405 = extract<15:8>(v9255)
  t406 = (v9310 + extract<31:0>(v9473))
  t407 = -(v9753)
  t408 = (v9762 & 0x1fffffff)
  t409 = (((extract<7:0>(v9551) + v6008) + (((((~(v9450) & ~(v9454)) == 1) ? 0x1 : 0x0) & ((v9582 == 1) ? 0x1 : 0x0)) | (((~(v9560) & ~(v9564)) == 1) ? 0x1 : 0x0))) - ((((((~(v9467) & ~(v9471)) == 1) ? 0x1 : 0x0) & ((v9776 == 1) ? 0x1 : 0x0)) | (((~(v9602) & ~(v9606)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9543)))
  t410 = zext<?>(v9835)
  t411 = extract<63:56>(v10830)
  t412 = extract<55:48>(v10830)
  t413 = extract<47:40>(v10830)
  t414 = extract<39:32>(v10830)
  t415 = extract<31:24>(v10830)
  t416 = extract<23:16>(v10830)
  t417 = extract<15:8>(v10830)
  t418 = extract<63:56>(v10806)
  t419 = extract<55:48>(v10806)
  t420 = extract<47:40>(v10806)
  t421 = extract<39:32>(v10806)
  t422 = extract<31:24>(v10806)
  t423 = extract<23:16>(v10806)
  t424 = extract<15:8>(v10806)
  t425 = extract<63:56>(v10828)
  t426 = extract<55:48>(v10828)
  t427 = extract<47:40>(v10828)
  t428 = extract<39:32>(v10828)
  t429 = extract<31:24>(v10828)
  t430 = extract<23:16>(v10828)
  t431 = extract<15:8>(v10828)
  t432 = extract<63:56>(v10814)
  t433 = extract<55:48>(v10814)
  t434 = extract<47:40>(v10814)
  t435 = extract<39:32>(v10814)
  t436 = extract<31:24>(v10814)
  t437 = extract<23:16>(v10814)
  t438 = extract<15:8>(v10814)
  t439 = extract<63:56>(v10836)
  t440 = extract<55:48>(v10836)
  t441 = extract<47:40>(v10836)
  t442 = extract<39:32>(v10836)
  t443 = extract<31:24>(v10836)
  t444 = extract<23:16>(v10836)
  t445 = extract<15:8>(v10836)
  t446 = extract<63:56>(v10844)
  t447 = extract<55:48>(v10844)
  t448 = extract<47:40>(v10844)
  t449 = extract<39:32>(v10844)
  t450 = extract<31:24>(v10844)
  t451 = extract<23:16>(v10844)
  t452 = extract<15:8>(v10844)
  t453 = extract<63:56>(v11012)
  t454 = extract<55:48>(v11012)
  t455 = extract<47:40>(v11012)
  t456 = extract<39:32>(v11012)
  t457 = extract<31:24>(v11012)
  t458 = extract<23:16>(v11012)
  t459 = extract<15:8>(v11012)
  t460 = extract<63:56>(v11003)
  t461 = extract<55:48>(v11003)
  t462 = extract<47:40>(v11003)
  t463 = extract<39:32>(v11003)
  t464 = extract<31:24>(v11003)
  t465 = extract<23:16>(v11003)
  t466 = extract<15:8>(v11003)
  t467 = extract<63:56>(v10994)
  t468 = extract<55:48>(v10994)
  t469 = extract<47:40>(v10994)
  t470 = extract<39:32>(v10994)
  t471 = extract<31:24>(v10994)
  t472 = extract<23:16>(v10994)
  t473 = extract<15:8>(v10994)
  t474 = extract<63:56>(v10824)
  t475 = extract<55:48>(v10824)
  t476 = extract<47:40>(v10824)
  t477 = extract<39:32>(v10824)
  t478 = extract<31:24>(v10824)
  t479 = extract<23:16>(v10824)
  t480 = extract<15:8>(v10824)
  t481 = extract<63:56>(v11009)
  t482 = extract<55:48>(v11009)
  t483 = extract<47:40>(v11009)
  t484 = extract<39:32>(v11009)
  t485 = extract<31:24>(v11009)
  t486 = extract<23:16>(v11009)
  t487 = extract<15:8>(v11009)
  t488 = extract<63:56>(v11015)
  t489 = extract<55:48>(v11015)
  t490 = extract<47:40>(v11015)
  t491 = extract<39:32>(v11015)
  t492 = extract<31:24>(v11015)
  t493 = extract<23:16>(v11015)
  t494 = extract<15:8>(v11015)
  t495 = extract<63:56>(v10997)
  t496 = extract<55:48>(v10997)
  t497 = extract<47:40>(v10997)
  t498 = extract<39:32>(v10997)
  t499 = extract<31:24>(v10997)
  t500 = extract<23:16>(v10997)
  t501 = extract<15:8>(v10997)
  t502 = extract<63:56>(v11363)
  t503 = extract<55:48>(v11363)
  t504 = extract<47:40>(v11363)
  t505 = extract<39:32>(v11363)
  t506 = extract<31:24>(v11363)
  t507 = extract<23:16>(v11363)
  t508 = extract<15:8>(v11363)
  t509 = extract<63:56>(v11778)
  t510 = extract<55:48>(v11778)
  t511 = extract<47:40>(v11778)
  t512 = extract<39:32>(v11778)
  t513 = extract<31:24>(v11778)
  t514 = extract<23:16>(v11778)
  t515 = extract<15:8>(v11778)
  t516 = extract<63:56>(v11927)
  t517 = extract<55:48>(v11927)
  t518 = extract<47:40>(v11927)
  t519 = extract<39:32>(v11927)
  t520 = extract<31:24>(v11927)
  t521 = extract<23:16>(v11927)
  t522 = extract<15:8>(v11927)
  t523 = extract<15:0>(v10997)
  t524 = zext<?>(v11940)
  t525 = extract<63:56>(v11942)
  t526 = extract<55:48>(v11942)
  t527 = extract<47:40>(v11942)
  t528 = extract<39:32>(v11942)
  t529 = extract<31:24>(v11941)
  t530 = extract<23:16>(v11941)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14139995c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14244314c: mov rbp, rsp
    rbp = v2770;

    // 0x142443156: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142443161: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142443169: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1424431a8: mov r8, rsi
    r8 = v2865;

    // 0x1424431b5: mov rdx, rax
    rdx = v2871;

    // 0x1424431cf: add rcx, rsi
    rcx = v2903;

    // 0x1424431df: mov rsi, rax
    rsi = v2871;

    // 0x1424431f9: add rdx, rdi
    rdx = v2952;

    // 0x14244321f: mov r9, rdi
    r9 = v2997;

    // 0x14244322d: mov r10, rsi
    r10 = v3018;

    // 0x14244323e: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142443247: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142443258: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142443264: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142443273: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142443299: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424432a8: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1424432b0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1424432bf: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1424432cb: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1424432d7: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142443304: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14244334b: mov rdx, rax
    rdx = v2871;

    // 0x142443365: add rcx, rsi
    rcx = v3311;

    // 0x142443384: mov rdx, rax
    rdx = v2871;

    // 0x14244339e: add rcx, rsi
    rcx = v3381;

    // 0x1424433bd: mov rdx, rax
    rdx = v2871;

    // 0x1424433d7: add rcx, rsi
    rcx = v3451;

    // 0x1424433f6: mov rdx, rax
    rdx = v2871;

    // 0x142443410: add rcx, rsi
    rcx = v3521;

    // 0x142443435: mov rdx, rax
    rdx = v2871;

    // 0x14244344f: add rcx, rsi
    rcx = v3594;

    // 0x14244346e: mov rdx, rax
    rdx = v2871;

    // 0x142443488: add rcx, rsi
    rcx = v3664;

    // 0x1424434a7: mov rdx, rax
    rdx = v2871;

    // 0x1424434c1: add rcx, rsi
    rcx = v3734;

    // 0x142443517: mov r9, rdx
    r9 = v3834;

    // 0x14244352e: mov rdx, rax
    rdx = v2871;

    // 0x142443548: add rcx, rsi
    rcx = v3907;

    // 0x14244356c: mov rdx, rax
    rdx = v2871;

    // 0x142443586: add rcx, rsi
    rcx = v3971;

    // 0x1424435a4: mov rdx, rax
    rdx = v2871;

    // 0x1424435be: add rcx, rsi
    rcx = v4033;

    // 0x1424435dc: mov rcx, rax
    rcx = v2871;

    // 0x1424435f3: mov rdx, r8
    rdx = v2867;

    // 0x142443604: add r12, rsi
    r12 = v4108;

    // 0x142443614: mov r14, rbx
    r14 = v2807;

    // 0x142443632: add r8, rcx
    r8 = v4179;

    // 0x14244363f: mov rsi, r15
    rsi = v3145;

    // 0x142443642: xor rsi, rax
    rsi = v4195;

    // 0x142443649: mov rcx, rsi
    rcx = v4206;

    // 0x142443650: mov r13, rsi
    r13 = v4206;

    // 0x142443664: mov r10, r15
    r10 = v3145;

    // 0x142443667: xor r10, r9
    r10 = v4235;

    // 0x14244366e: mov rcx, r10
    rcx = v4246;

    // 0x142443675: mov rbx, r10
    rbx = v4246;

    // 0x1424436e2: mov rbx, r15
    rbx = v3145;

    // 0x1424436e5: mov rsi, r15
    rsi = v3145;

    // 0x1424436ef: xor rbx, r10
    rbx = v4372;

    // 0x1424436f6: mov rcx, rbx
    rcx = v4396;

    // 0x1424436fd: mov r14, rbx
    r14 = v4396;

    // 0x142443737: xor rsi, r10
    rsi = v4480;

    // 0x14244373e: mov rcx, rsi
    rcx = v4489;

    // 0x142443745: mov r14, rsi
    r14 = v4489;

    // 0x142443759: mov r15, qword ptr [rbp - 0x70]
    r15 = v3173;

    // 0x1424437a0: imul r11, r8
    r11 = v4331;

    // 0x1424437b1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2807;

    // 0x1424437bc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2835;

    // 0x1424437da: imul r9, rcx
    r9 = v4673;

    // 0x142443811: mov rcx, r11
    rcx = v4726;

    // 0x14244382e: mov r15, rsi
    r15 = v4713;

    // 0x142443831: xor r15, r14
    r15 = v4754;

    // 0x142443838: mov rcx, r15
    rcx = v4765;

    // 0x14244383f: mov rdx, r15
    rdx = v4765;

    // 0x142443853: mov rax, rsi
    rax = v4713;

    // 0x142443856: xor rax, r12
    rax = v4794;

    // 0x14244385d: mov rcx, rax
    rcx = v4805;

    // 0x142443864: mov r13, rax
    r13 = v4805;

    // 0x142443875: mov rcx, rdx
    rcx = v4841;

    // 0x14244387f: mov rax, qword ptr [rbp - 0x80]
    rax = v3160;

    // 0x14244388a: sub rax, rdx
    rax = t1;

    // 0x1424438a8: mov r10, rcx
    r10 = v4845;

    // 0x1424438c7: mov r13, r14
    r13 = v4936;

    // 0x1424438df: mov r14, rsi
    r14 = v4713;

    // 0x1424438e2: xor r14, rax
    r14 = v4951;

    // 0x1424438e9: mov rcx, r14
    rcx = v4973;

    // 0x1424438f0: mov r15, r14
    r15 = v4973;

    // 0x142443924: mov r12, r14
    r12 = v5064;

    // 0x142443938: xor rsi, rax
    rsi = v5079;

    // 0x14244393f: mov rcx, rsi
    rcx = v5088;

    // 0x142443946: mov r15, rsi
    r15 = v5088;

    // 0x142443984: or r8, rcx
    r8 = v4603;

    // 0x142443991: or r8, rax
    r8 = v5185;

    // 0x142443994: imul r8, rbx
    r8 = v4746;

    // 0x1424439ab: mov r9, qword ptr [rbp - 0x10]
    r9 = v2805;

    // 0x1424439af: mov rax, r9
    rax = v5242;

    // 0x1424439c9: mov r13, rdi
    r13 = v4623;

    // 0x1424439df: mov r12, rcx
    r12 = v5275;

    // 0x1424439e2: mov rsi, rcx
    rsi = v5275;

    // 0x1424439e5: xor r12, r15
    r12 = v5277;

    // 0x1424439ec: mov rcx, r12
    rcx = v5290;

    // 0x1424439f3: mov rbx, r12
    rbx = v5290;

    // 0x142443a1b: mov rdi, rsi
    rdi = v5281;

    // 0x142443a1e: mov r15, rsi
    r15 = v5281;

    // 0x142443a21: xor r15, rax
    r15 = v5340;

    // 0x142443a28: mov rcx, r15
    rcx = v5353;

    // 0x142443a2f: mov rsi, r15
    rsi = v5353;

    // 0x142443a4b: mov r12, rsi
    r12 = v5389;

    // 0x142443a72: mov rbx, rdi
    rbx = v5342;

    // 0x142443a75: mov r10, rdi
    r10 = v5342;

    // 0x142443a7f: xor rbx, rax
    rbx = v5434;

    // 0x142443a86: mov rcx, rbx
    rcx = v5458;

    // 0x142443a8d: mov r15, rbx
    r15 = v5458;

    // 0x142443aba: mov rdi, rcx
    rdi = v5533;

    // 0x142443ace: mov rbx, r10
    rbx = v5438;

    // 0x142443ad1: xor rbx, rax
    rbx = v5548;

    // 0x142443ad8: mov rcx, rbx
    rcx = v5559;

    // 0x142443adf: mov r15, rbx
    r15 = v5559;

    // 0x142443b19: imul r8, rdi
    r8 = v5321;

    // 0x142443b23: sub r11, r14
    r11 = v5664;

    // 0x142443b36: add rdx, r14
    rdx = v5690;

    // 0x142443b39: mov r9, qword ptr [rbp - 0x30]
    r9 = v4633;

    // 0x142443b41: add rdx, rax
    rdx = v5698;

    // 0x142443b5e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3091;

    // 0x142443b65: mov eax, ecx
    rax = t2;

    // 0x142443b67: and eax, r10d
    rax = t3;

    // 0x142443b70: mov eax, ecx
    rax = t4;

    // 0x142443b72: and eax, 0x1a04fe5
    rax = t5;

    // 0x142443b77: add eax, eax
    rax = t6;

    // 0x142443b7e: lea r14d, [rcx + rbx]
    r14 = t7;

    // 0x142443b82: and r14d, r10d
    r14 = t8;

    // 0x142443b85: neg eax
    rax = t9;

    // 0x142443b87: lea esi, [rcx + rax]
    rsi = t10;

    // 0x142443b8a: add esi, 0x11a04fe5
    rsi = t11;

    // 0x142443b90: and esi, r10d
    rsi = t12;

    // 0x142443b93: mov r8, rcx
    r8 = v5742;

    // 0x142443b96: shr r8, 0x1d
    r8 = t13;

    // 0x142443b9a: mov eax, r8d
    rax = t14;

    // 0x142443b9d: mov rdx, r8
    rdx = v5826;

    // 0x142443ba7: and eax, r10d
    rax = t15;

    // 0x142443bb0: mov rax, rcx
    rax = v5742;

    // 0x142443bb3: shr rax, 0x1c
    rax = t16;

    // 0x142443bbe: mov r8d, eax
    r8 = t17;

    // 0x142443bc1: and r8d, 0x384b94d
    r8 = t18;

    // 0x142443bce: setb r11b
    r11 = t19;

    // 0x142443bd7: seta bl
    rbx = t20;

    // 0x142443bda: lea r12d, [r11 + rdx]
    r12 = t21;

    // 0x142443be4: lea eax, [r12 + r15]
    rax = t22;

    // 0x142443be8: mov r14d, eax
    r14 = t22;

    // 0x142443beb: sub eax, r8d
    rax = t23;

    // 0x142443bee: sub eax, ebx
    rax = t24;

    // 0x142443bf0: mov edx, eax
    rdx = t24;

    // 0x142443bf2: shl rax, 0x1d
    rax = t25;

    // 0x142443bf6: or rsi, rax
    rsi = t26;

    // 0x142443bf9: and r14d, r10d
    r14 = t27;

    // 0x142443bfc: and edx, r10d
    rdx = t28;

    // 0x142443bff: mov rax, rcx
    rax = v5742;

    // 0x142443c02: shr rax, 0x3a
    rax = t29;

    // 0x142443c06: mov r10, rax
    r10 = v5991;

    // 0x142443c10: mov rax, rcx
    rax = v5742;

    // 0x142443c13: shr rax, 0x39
    rax = t30;

    // 0x142443c1e: mov ecx, eax
    rcx = t31;

    // 0x142443c20: and cl, 0x39
    rcx = t32;

    // 0x142443c2a: sete r12b
    r12 = t33;

    // 0x142443c2e: and r11b, r12b
    r11 = t34;

    // 0x142443c34: setb r15b
    r15 = t35;

    // 0x142443c38: or r15b, r11b
    r15 = t36;

    // 0x142443c3e: seta al
    rax = t37;

    // 0x142443c41: add r8d, ebx
    r8 = t38;

    // 0x142443c44: sete r8b
    r8 = t39;

    // 0x142443c48: and bl, r8b
    rbx = t40;

    // 0x142443c4b: or bl, al
    rbx = t41;

    // 0x142443c4d: add bl, cl
    rbx = t42;

    // 0x142443c4f: add r15b, r10b
    r15 = t43;

    // 0x142443c52: sub r15b, bl
    r15 = t44;

    // 0x142443c55: add r15b, 0x1c
    r15 = t45;

    // 0x142443c59: movzx eax, r15b
    rax = t46;

    // 0x142443c5d: shl rax, 0x3a
    rax = t47;

    // 0x142443c6b: and rsi, rcx
    rsi = t48;

    // 0x142443c6e: or rsi, rax
    rsi = t49;

    // 0x142443c78: mov rax, qword ptr [rbp - 0xf0]
    rax = v3104;

    // 0x142443c82: sub rsi, rax
    rsi = t50;

    // 0x142443c8f: add r8, rsi
    r8 = t51;

    // 0x142443c9c: mov r15, r13
    r15 = v5265;

    // 0x142443ca5: mov r12, qword ptr [rbp - 0x90]
    r12 = v2867;

    // 0x142443cb0: sub rcx, r8
    rcx = v6218;

    // 0x142443cc0: add r8, rax
    r8 = v6181;

    // 0x142443cd4: add rax, rdx
    rax = v6260;

    // 0x142443ce8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4577;

    // 0x142443cec: mov rax, rsi
    rax = v6293;

    // 0x142443cef: xor rax, r8
    rax = v6291;

    // 0x142443cf6: mov rcx, rax
    rcx = v6304;

    // 0x142443cfd: mov rdx, rax
    rdx = v6304;

    // 0x142443d0a: mov r10, rdx
    r10 = v6333;

    // 0x142443d17: mov rdx, rsi
    rdx = v6293;

    // 0x142443d1a: xor rdx, rax
    rdx = v6342;

    // 0x142443d21: mov rcx, rdx
    rcx = v6353;

    // 0x142443d28: mov r11, rdx
    r11 = v6353;

    // 0x142443d47: mov rdx, rsi
    rdx = v6293;

    // 0x142443d4a: xor rdx, rax
    rdx = v6397;

    // 0x142443d51: mov rcx, rdx
    rcx = v6408;

    // 0x142443d58: mov rbx, rdx
    rbx = v6408;

    // 0x142443da2: mov rdx, rsi
    rdx = v6293;

    // 0x142443da5: mov rdi, rsi
    rdi = v6293;

    // 0x142443da8: xor rdx, rax
    rdx = v6499;

    // 0x142443daf: mov rcx, rdx
    rcx = v6512;

    // 0x142443db6: mov rbx, rdx
    rbx = v6512;

    // 0x142443dee: mov rdx, rdi
    rdx = v6503;

    // 0x142443df1: xor rdx, rax
    rdx = v6587;

    // 0x142443df8: mov rcx, rdx
    rcx = v6598;

    // 0x142443dff: mov r14, rdx
    r14 = v6598;

    // 0x142443e06: shr r14, cl
    r14 = v6613;

    // 0x142443e41: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4713;

    // 0x142443e45: mov r11, rsi
    r11 = v6691;

    // 0x142443e48: xor r11, rdx
    r11 = v6689;

    // 0x142443e4f: mov rcx, r11
    rcx = v6702;

    // 0x142443e56: mov r10, r11
    r10 = v6702;

    // 0x142443e68: mov r9, rcx
    r9 = v6740;

    // 0x142443ea8: sub rdx, r8
    rdx = v6833;

    // 0x142443eaf: add rdx, r8
    rdx = v6809;

    // 0x142443eb2: mov rax, r10
    rax = v6771;

    // 0x142443eb5: sub rax, rdx
    rax = v6855;

    // 0x142443ec2: mov rbx, rsi
    rbx = v6691;

    // 0x142443ec5: xor rbx, rdi
    rbx = v6865;

    // 0x142443ecc: mov rcx, rbx
    rcx = v6876;

    // 0x142443ed3: mov r8, rbx
    r8 = v6876;

    // 0x142443efb: mov rdi, rsi
    rdi = v6691;

    // 0x142443efe: xor rdi, rax
    rdi = v6926;

    // 0x142443f05: mov rcx, rdi
    rcx = v6937;

    // 0x142443f0c: mov rbx, rdi
    rbx = v6937;

    // 0x142443f43: mov rdi, rsi
    rdi = v6691;

    // 0x142443f46: xor rdi, rax
    rdi = v7004;

    // 0x142443f4d: mov rcx, rdi
    rcx = v7015;

    // 0x142443f54: mov rbx, rdi
    rbx = v7015;

    // 0x142443f85: xor rsi, rax
    rsi = v7078;

    // 0x142443f8c: mov rcx, rsi
    rcx = v7087;

    // 0x142443f93: mov rdi, rsi
    rdi = v7087;

    // 0x142443fcf: mov r8, rax
    r8 = v7184;

    // 0x142443fe0: mov r15, qword ptr [rbp - 0x88]
    r15 = v3145;

    // 0x142443fe7: mov rsi, r15
    rsi = v7206;

    // 0x142443fea: xor rsi, rax
    rsi = v7204;

    // 0x142443ff1: mov rcx, rsi
    rcx = v7217;

    // 0x142443ff8: mov rdi, rsi
    rdi = v7217;

    // 0x142444014: add r10, rdx
    r10 = v6847;

    // 0x142444017: mov rax, rdi
    rax = v7257;

    // 0x14244401a: sub rax, r10
    rax = v7283;

    // 0x14244403b: mov rdx, r15
    rdx = v7206;

    // 0x14244403e: xor rdx, rax
    rdx = v7314;

    // 0x142444045: mov rcx, rdx
    rcx = v7325;

    // 0x14244404c: mov rbx, rdx
    rbx = v7325;

    // 0x142444053: shr rbx, cl
    rbx = v7340;

    // 0x142444063: mov rsi, r15
    rsi = v7206;

    // 0x142444066: xor rsi, rdx
    rsi = v7361;

    // 0x14244406d: mov rcx, rsi
    rcx = v7372;

    // 0x142444074: mov r14, rsi
    r14 = v7372;

    // 0x14244408d: mov r12, qword ptr [rbp - 0x30]
    r12 = v4633;

    // 0x1424440a5: sub r10, r8
    r10 = v7433;

    // 0x1424440db: mov rsi, r15
    rsi = v7206;

    // 0x1424440de: xor rsi, rdx
    rsi = v7493;

    // 0x1424440e5: mov rcx, rsi
    rcx = v7504;

    // 0x1424440ec: mov r14, rsi
    r14 = v7504;

    // 0x142444120: mov r14, r15
    r14 = v7206;

    // 0x142444123: mov rsi, r15
    rsi = v7206;

    // 0x142444126: xor rsi, rdi
    rsi = v7581;

    // 0x14244412d: mov rcx, rsi
    rcx = v7594;

    // 0x142444134: mov r15, rsi
    r15 = v7594;

    // 0x142444145: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4870;

    // 0x142444150: mov rax, r14
    rax = v7583;

    // 0x142444163: mov rdx, r12
    rdx = v7420;

    // 0x14244418e: mov r15, rax
    r15 = v7634;

    // 0x142444191: xor r15, rsi
    r15 = v7700;

    // 0x142444198: mov rcx, r15
    rcx = v7711;

    // 0x14244419f: mov r12, r15
    r12 = v7711;

    // 0x1424441b3: mov rax, qword ptr [rbp - 0x98]
    rax = v7275;

    // 0x1424441ba: sub r12, rax
    r12 = v7751;

    // 0x1424441bd: sub r12, r13
    r12 = v7760;

    // 0x1424441c0: sub r12, r10
    r12 = v7768;

    // 0x1424441da: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5342;

    // 0x1424441e1: xor r9, rsi
    r9 = v7794;

    // 0x1424441e8: mov rcx, r9
    rcx = v7805;

    // 0x1424441ef: mov r15, r9
    r15 = v7805;

    // 0x142444207: sub r15, rax
    r15 = v7845;

    // 0x14244420a: sub r15, r13
    r15 = v7852;

    // 0x142444217: mov r12, rcx
    r12 = v7870;

    // 0x142444221: sub r15, r10
    r15 = v7860;

    // 0x142444224: sub r15, rbx
    r15 = v7894;

    // 0x142444234: add r8, qword ptr [rbp - 0x130]
    r8 = v2792;

    // 0x14244423b: add r8, r10
    r8 = v7920;

    // 0x14244423e: add r8, rbx
    r8 = v7928;

    // 0x14244424e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5634;

    // 0x14244425b: mov r15, rsi
    r15 = v7956;

    // 0x14244425e: add rdi, rcx
    rdi = v7946;

    // 0x142444272: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3050;

    // 0x142444276: imul r11, rcx
    r11 = t52;

    // 0x14244427a: mov r9, qword ptr [rbp - 0x18]
    r9 = v4577;

    // 0x14244427e: sub rcx, r9
    rcx = v7990;

    // 0x142444281: mov r10, qword ptr [rbp - 0x28]
    r10 = v6791;

    // 0x142444285: mov rax, r10
    rax = v8006;

    // 0x142444288: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6815;

    // 0x14244428f: or rax, rbx
    rax = v8010;

    // 0x142444296: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6740;

    // 0x14244429d: mov rdi, r13
    rdi = v8030;

    // 0x1424442a0: or rdi, rax
    rdi = v8012;

    // 0x1424442ab: sub r11, rsi
    r11 = v7992;

    // 0x1424442ae: mov r14, qword ptr [rbp - 0x40]
    r14 = v7184;

    // 0x1424442b6: mov rax, r11
    rax = v8057;

    // 0x1424442b9: sub rcx, rdi
    rcx = v7998;

    // 0x1424442bc: sub rcx, r11
    rcx = v8063;

    // 0x1424442c9: mov r11, qword ptr [rbp - 0x48]
    r11 = v2807;

    // 0x1424442e1: mov r8, rdx
    r8 = v8100;

    // 0x1424442e4: sub r8, r9
    r8 = v8108;

    // 0x1424442e7: sub r8, rax
    r8 = v8110;

    // 0x1424442ea: sub r8, rdi
    r8 = v8118;

    // 0x1424442ed: add rax, rsi
    rax = v8045;

    // 0x1424442f0: or r12, qword ptr [rbp - 0x60]
    r12 = v7443;

    // 0x1424442fc: sub r8, rcx
    r8 = v8126;

    // 0x1424442ff: add rax, rcx
    rax = v8149;

    // 0x142444306: add rax, r8
    rax = v8180;

    // 0x142444327: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3063;

    // 0x14244432e: imul rsi, rdi
    rsi = t53;

    // 0x142444332: sub rdi, rcx
    rdi = t54;

    // 0x14244433f: add rdi, r8
    rdi = t55;

    // 0x142444342: mov r9, r10
    r9 = v8006;

    // 0x142444349: add rcx, r9
    rcx = v8205;

    // 0x14244434c: sub rsi, rcx
    rsi = t56;

    // 0x14244434f: add rsi, r8
    rsi = t57;

    // 0x142444356: sub rdi, rsi
    rdi = v8230;

    // 0x142444359: sub rdi, r9
    rdi = v8272;

    // 0x14244435c: mov r9, r12
    r9 = v8142;

    // 0x14244435f: or r9, r13
    r9 = v8030;

    // 0x142444362: or r9, r14
    r9 = v8055;

    // 0x142444379: sub r8, rsi
    r8 = v8317;

    // 0x14244437c: sub r8, rdi
    r8 = v8325;

    // 0x14244438c: add rsi, rcx
    rsi = v8244;

    // 0x14244438f: add rsi, rdi
    rsi = v8351;

    // 0x14244439f: mov r13, r15
    r13 = v7967;

    // 0x1424443a6: add rax, r10
    rax = v8379;

    // 0x1424443b0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3076;

    // 0x1424443be: add rdx, rcx
    rdx = v8402;

    // 0x1424443e9: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v3078;

    // 0x1424443f0: sub rdi, r10
    rdi = t58;

    // 0x1424443f7: add rdi, r10
    rdi = v8465;

    // 0x14244440e: mov rbx, r11
    rbx = v8081;

    // 0x142444411: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3119;

    // 0x142444425: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3106;

    // 0x14244443f: mov r8, qword ptr [rbp - 0x38]
    r8 = v7568;

    // 0x14244444a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4633;

    // 0x142444459: mov r14, r8
    r14 = v8569;

    // 0x14244445c: mov rax, rbx
    rax = v8507;

    // 0x142444462: mov r15, rax
    r15 = v8580;

    // 0x1424444a8: mov rax, qword ptr [rbp - 0xe8]
    rax = v5533;

    // 0x1424444bf: mov r15, r14
    r15 = v8618;

    // 0x1424444c2: mov r8, qword ptr [rbp - 0x78]
    r8 = v2835;

    // 0x1424444c6: or r15, r8
    r15 = v8726;

    // 0x1424444c9: or r15, rax
    r15 = v8728;

    // 0x1424444cc: or r15, qword ptr [rbp - 0x188]
    r15 = v8735;

    // 0x1424444d3: mov r14, qword ptr [rbp - 0x180]
    r14 = v5163;

    // 0x1424444da: mov rax, qword ptr [rbp - 0x198]
    rax = v4936;

    // 0x1424444e1: or rax, r14
    rax = v8749;

    // 0x1424444e4: or rax, r15
    rax = v8742;

    // 0x1424444e7: or rax, rdx
    rax = v8760;

    // 0x1424444ea: mov r15, rax
    r15 = v8767;

    // 0x1424444ed: mul rsi
    rax = v8533;

    // 0x1424444f0: imul r11, r15
    r11 = v8541;

    // 0x1424444f4: add rdx, r11
    rdx = v8781;

    // 0x142444507: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5712;

    // 0x14244450e: mov rdi, qword ptr [rbp - 0x160]
    rdi = v6272;

    // 0x142444548: mov r12, qword ptr [rbp - 0x200]
    r12 = v3132;

    // 0x14244454f: imul rax, r12
    rax = t59;

    // 0x142444553: sub r12, r10
    r12 = t60;

    // 0x142444556: mov r11, qword ptr [rbp - 0x28]
    r11 = v6791;

    // 0x14244455a: mov rcx, r11
    rcx = v8884;

    // 0x142444561: sub rax, r10
    rax = t61;

    // 0x142444564: lea rdx, [rcx + r10]
    rdx = v8465;

    // 0x142444568: sub rax, rcx
    rax = v8892;

    // 0x14244456b: sub r12, rcx
    r12 = v8876;

    // 0x14244456e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6815;

    // 0x142444579: add rdx, rax
    rdx = v8900;

    // 0x14244457c: sub r12, rax
    r12 = v8910;

    // 0x142444586: or r9, r13
    r9 = v8377;

    // 0x14244458d: add r12, rdx
    r12 = v8924;

    // 0x142444590: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3145;

    // 0x142444597: mov rcx, rsi
    rcx = v8970;

    // 0x1424445b8: imul rax, qword ptr [rbp - 0x168]
    rax = t62;

    // 0x1424445c0: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3782;

    // 0x1424445cb: add rdx, rax
    rdx = t63;

    // 0x1424445ce: mov r9, qword ptr [rbp - 0x20]
    r9 = v8012;

    // 0x1424445d6: sub rdx, r9
    rdx = v9008;

    // 0x1424445d9: sub rcx, r9
    rcx = v8984;

    // 0x1424445dc: add r9, qword ptr [rbp - 0x1d8]
    r9 = v3834;

    // 0x1424445e3: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6740;

    // 0x1424445ee: sub rcx, rdx
    rcx = v9030;

    // 0x1424445f1: add r9, rdx
    r9 = v9038;

    // 0x1424445f4: or r13, qword ptr [rbp - 0x18]
    r13 = v8142;

    // 0x1424445fc: or r13, qword ptr [rbp - 0x40]
    r13 = v7184;

    // 0x142444604: add r9, rcx
    r9 = v9060;

    // 0x14244460d: mov rcx, r8
    rcx = v8726;

    // 0x142444612: mov rdx, r14
    rdx = v8749;

    // 0x142444617: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5192;

    // 0x142444622: mov rdx, rcx
    rdx = v9145;

    // 0x142444625: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3160;

    // 0x142444629: sub rcx, rsi
    rcx = v9154;

    // 0x14244462c: mov r9, rsi
    r9 = v8970;

    // 0x142444632: or rdx, r13
    rdx = v9166;

    // 0x142444635: imul rdx, rcx
    rdx = v9156;

    // 0x142444639: mov r14, rdx
    r14 = v9175;

    // 0x14244463c: mov rcx, r10
    rcx = v8918;

    // 0x14244463f: mov rbx, r10
    rbx = v8918;

    // 0x142444642: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3173;

    // 0x142444666: add rdx, rsi
    rdx = v9185;

    // 0x142444669: mov rcx, r8
    rcx = v9199;

    // 0x14244466c: sub rcx, rsi
    rcx = t64;

    // 0x142444679: add rsi, rcx
    rsi = t65;

    // 0x142444680: add rdx, rsi
    rdx = v9203;

    // 0x142444683: sub r8, rsi
    r8 = v9199;

    // 0x14244468a: add r8, rdx
    r8 = v9235;

    // 0x14244468d: mov r10, qword ptr [rbp - 0x208]
    r10 = v3147;

    // 0x142444694: mov eax, r10d
    rax = t66;

    // 0x142444697: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3091;

    // 0x14244469e: and eax, ecx
    rax = t67;

    // 0x1424446a0: lea r13d, [r10 + rcx]
    r13 = t68;

    // 0x1424446a4: add eax, eax
    rax = t69;

    // 0x1424446a6: mov ecx, r13d
    rcx = t68;

    // 0x1424446a9: sub r13d, eax
    r13 = t70;

    // 0x1424446ac: mov rsi, r10
    rsi = v9263;

    // 0x1424446af: shr rsi, 0x1c
    rsi = t71;

    // 0x1424446b3: and esi, dword ptr [rbp - 0x1a0]
    rsi = t72;

    // 0x1424446b9: add r14, r9
    r14 = v9179;

    // 0x1424446ca: mov r14, qword ptr [rbp - 0x210]
    r14 = v3186;

    // 0x1424446d1: imul r9, r14
    r9 = t73;

    // 0x1424446d5: mov rax, qword ptr [rbp - 0x128]
    rax = v3925;

    // 0x1424446dc: sub r14, rax
    r14 = v9339;

    // 0x1424446e7: add rax, r11
    rax = v9355;

    // 0x1424446ee: sub r9, rax
    r9 = v9341;

    // 0x1424446fa: and ecx, eax
    rcx = t74;

    // 0x1424446fc: and r13d, eax
    r13 = t75;

    // 0x142444705: mov rdx, r10
    rdx = v9263;

    // 0x142444708: shr rdx, 0x1d
    rdx = t76;

    // 0x14244470c: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v5826;

    // 0x142444713: add r15d, edx
    r15 = t77;

    // 0x14244471e: seta dil
    rdi = t78;

    // 0x142444727: seta al
    rax = t79;

    // 0x14244472a: add r15d, edi
    r15 = t80;

    // 0x14244472d: mov ebx, r15d
    rbx = t80;

    // 0x142444730: and ebx, r11d
    rbx = t81;

    // 0x142444733: sub r15d, esi
    r15 = t82;

    // 0x142444736: sub r15d, eax
    r15 = t83;

    // 0x142444739: and r11d, r15d
    r11 = t84;

    // 0x14244473c: shl r15, 0x1d
    r15 = t85;

    // 0x142444740: or r13, r15
    r13 = t86;

    // 0x142444743: mov rcx, r10
    rcx = v9263;

    // 0x142444746: shr r10, 0x39
    r10 = t87;

    // 0x14244474a: and r10d, dword ptr [rbp - 0x1b0]
    r10 = t88;

    // 0x142444751: shr rcx, 0x3a
    rcx = t89;

    // 0x14244475b: seta r15b
    r15 = t90;

    // 0x14244475f: add edx, edi
    rdx = t91;

    // 0x142444767: sete dl
    rdx = t92;

    // 0x14244476a: and dil, dl
    rdi = t93;

    // 0x14244476d: or dil, r15b
    rdi = t94;

    // 0x142444773: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v2673;

    // 0x14244477a: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7969;

    // 0x142444784: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8184;

    // 0x14244478f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8383;

    // 0x14244479a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8416;

    // 0x1424447a5: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8479;

    // 0x1424447b0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8849;

    // 0x1424447be: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8828;

    // 0x1424447d0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9097;

    // 0x1424447db: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9318;

    // 0x1424447e6: seta dl
    rdx = t95;

    // 0x1424447f0: mov r12, r11
    r12 = v9608;

    // 0x1424447f3: add esi, eax
    rsi = t96;

    // 0x1424447f5: neg esi
    rsi = t97;

    // 0x1424447fd: sete bl
    rbx = t98;

    // 0x142444800: and al, bl
    rax = t99;

    // 0x142444802: or al, dl
    rax = t100;

    // 0x142444804: add al, r10b
    rax = t101;

    // 0x142444807: add cl, byte ptr [rbp - 0x1b8]
    rcx = t102;

    // 0x14244480d: add cl, dil
    rcx = t103;

    // 0x142444810: sub cl, al
    rcx = t104;

    // 0x14244481c: and r13, rax
    r13 = t105;

    // 0x14244481f: movzx eax, cl
    rax = t106;

    // 0x142444822: shl rax, 0x3a
    rax = t107;

    // 0x142444826: or r13, rax
    r13 = t108;

    // 0x142444833: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3145;

    // 0x14244483a: mov rdi, rbx
    rdi = v9855;

    // 0x14244483d: xor rdi, rdx
    rdi = v9853;

    // 0x142444844: mov rcx, rdi
    rcx = v9866;

    // 0x14244484b: mov rsi, rdi
    rsi = v9866;

    // 0x14244485f: imul rax, r13
    rax = t109;

    // 0x14244486d: xor rbx, r8
    rbx = v9901;

    // 0x142444874: mov rcx, rbx
    rcx = v9910;

    // 0x14244487b: mov r11, rbx
    r11 = v9910;

    // 0x1424448b1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9370;

    // 0x1424448b5: sub rax, rsi
    rax = v9897;

    // 0x1424448b8: sub rax, r9
    rax = v9985;

    // 0x1424448bb: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6740;

    // 0x1424448c6: sub rdx, rsi
    rdx = v9979;

    // 0x1424448c9: sub rdx, r9
    rdx = v10007;

    // 0x1424448cc: sub rdx, rax
    rdx = v10015;

    // 0x1424448dc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9355;

    // 0x1424448e0: add rdx, r9
    rdx = v9397;

    // 0x1424448e3: sub r14, rdx
    r14 = v9347;

    // 0x1424448e6: mov r8, qword ptr [rbp - 0x40]
    r8 = v7184;

    // 0x1424448ee: sub r14, rax
    r14 = v10051;

    // 0x1424448f1: sub r14, rcx
    r14 = v10065;

    // 0x1424448f9: add r9, rsi
    r9 = v9983;

    // 0x1424448fc: add r9, rax
    r9 = v10003;

    // 0x1424448ff: add r9, rcx
    r9 = v10061;

    // 0x142444902: add r9, r14
    r9 = v10081;

    // 0x14244490d: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3212;

    // 0x142444925: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3199;

    // 0x142444953: mov rax, qword ptr [rbp - 0x48]
    rax = v8580;

    // 0x142444957: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2867;

    // 0x142444984: add rdx, rsi
    rdx = v10259;

    // 0x142444987: add rax, qword ptr [rbp - 0x230]
    rax = v2997;

    // 0x1424449a5: mov rax, qword ptr [rbp - 0x240]
    rax = v3225;

    // 0x1424449ac: mov r9, qword ptr [rbp - 0x128]
    r9 = v3925;

    // 0x1424449b3: sub rax, r9
    rax = v10314;

    // 0x1424449b6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6815;

    // 0x1424449bd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8142;

    // 0x1424449c1: or rcx, rsi
    rcx = v10326;

    // 0x1424449c4: mov r10, qword ptr [rbp - 0x28]
    r10 = v6791;

    // 0x1424449c8: or rcx, r10
    rcx = v10337;

    // 0x1424449cb: mov rdi, r11
    rdi = v10001;

    // 0x1424449ce: or rcx, r11
    rcx = v10001;

    // 0x1424449d1: or rcx, r8
    rcx = v10059;

    // 0x1424449d8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8446;

    // 0x1424449df: sub rdx, r9
    rdx = v10366;

    // 0x1424449e2: sub rdx, rcx
    rdx = v10368;

    // 0x1424449e5: mov r11, qword ptr [rbp - 0xe0]
    r11 = v8377;

    // 0x1424449f0: add rdx, rcx
    rdx = v10362;

    // 0x1424449f3: add rdx, r9
    rdx = v10316;

    // 0x142444a08: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6448;

    // 0x142444a16: add rax, rcx
    rax = v10419;

    // 0x142444a19: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6771;

    // 0x142444a34: add rcx, rax
    rcx = v10433;

    // 0x142444a37: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7257;

    // 0x142444a52: add rax, rcx
    rax = v10465;

    // 0x142444a76: mov r9, qword ptr [rbp - 0x60]
    r9 = v7443;

    // 0x142444a7e: add rdx, rcx
    rdx = v10525;

    // 0x142444a93: mov rax, r10
    rax = v10337;

    // 0x142444aa4: add rcx, rdx
    rcx = v10566;

    // 0x142444ab9: sub rdx, rcx
    rdx = v10562;

    // 0x142444abc: add rsi, rdx
    rsi = v10580;

    // 0x142444ac3: sub rdx, rsi
    rdx = v10586;

    // 0x142444ad0: add rdi, rdx
    rdi = v10614;

    // 0x142444ad7: sub rdx, rdi
    rdx = v10606;

    // 0x142444ae4: add r8, rdx
    r8 = v10636;

    // 0x142444aeb: sub rdx, r8
    rdx = v10628;

    // 0x142444af8: add r9, rdx
    r9 = v10658;

    // 0x142444b03: sub rdx, r9
    rdx = v10650;

    // 0x142444b10: add r10, rdx
    r10 = v10680;

    // 0x142444b17: add rax, qword ptr [rbp - 0xf0]
    rax = v3104;

    // 0x142444b1e: add rax, rcx
    rax = v10694;

    // 0x142444b21: add rax, rsi
    rax = v10702;

    // 0x142444b24: add rax, rdi
    rax = v10710;

    // 0x142444b27: add rax, r8
    rax = v10718;

    // 0x142444b2a: add rax, r9
    rax = v10726;

    // 0x142444b2d: add rax, r10
    rax = v10734;

    // 0x142444b47: pop rbp
    rbp = v2057;

    // 0x1404625bf: mov rsp, r12
    rsp = v9751;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9623;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9636;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9649;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9662;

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
    r9 = v8962;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9712;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9725;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9255;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10109;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10398;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000470a: pop rbx
    rbx = v10844;

    // 0x14000470b: pop rbp
    rbp = v10836;

    // 0x14000470c: pop rdi
    rdi = v10846;

    // 0x14000470d: pop rsi
    rsi = v10814;

    // 0x14000470e: pop r12
    r12 = v10804;

    // 0x140004710: pop r13
    r13 = v10828;

    // 0x140004712: pop r14
    r14 = v10806;

    // 0x140004714: pop r15
    r15 = v10830;

    // 0x14038d0ae: pop rax
    rax = v10984;

    // 0x14038d0c9: pop rax
    rax = v11241;

    // 0x14038d18b: pop rbx
    rbx = v10994;

    // 0x14038d18c: pop rax
    rax = v11288;

    // 0x141f14380: mov rax, qword ptr [r12]
    rax = v11637;

    // 0x142a21658: mov rbp, rsp
    rbp = v11730;

    // 0x142a2165b: sub rsp, 0x5d0
    rsp = 0x7fff001fe860;

    // 0x142a21662: mov rax, qword ptr [r12]
    rax = v11670;

    // 0x142a2166d: mov rax, qword ptr [r12 + 0x48]
    rax = v11006;

    // 0x142a21679: mov rax, qword ptr [r12 + 0x88]
    rax = v11003;

    // 0x142a21688: mov r9, qword ptr [r12 + 0xa8]
    r9 = v11275;

    // 0x142a21690: mov rax, qword ptr [r12 + 0xc0]
    rax = v11350;

    // 0x142a2169f: mov r13, qword ptr [r12 + 0x198]
    r13 = v11691;

    // 0x142a216c6: mov r8, rdx
    r8 = v11834;

    // 0x142a216d0: mov rdx, rax
    rdx = v11838;

    // 0x142a216d3: mov rdi, rax
    rdi = v11838;

    // 0x142a216e4: mov rax, rdx
    rax = v11855;

    // 0x142a216f7: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v11366;

    // 0x142a2170d: add rcx, rdx
    rcx = v11911;

    // 0x142a21710: mov rax, qword ptr [r12 + 0xf8]
    rax = v11009;

    // 0x142a2171f: movzx eax, word ptr [r12 + 0x120]
    rax = t110;

    // 0x142a2176b: mov rax, qword ptr [r12 + 8]
    rax = v10794;

    // 0x142a21774: mov r15, qword ptr [r12 + 0x30]
    r15 = v10800;

    // 0x142a21779: mov r14, qword ptr [r12 + 0x170]
    r14 = v10850;

    // 0x142a21781: mov rbx, qword ptr [r12 + 0x158]
    rbx = v11000;

    // 0x142a21797: mov rcx, rdi
    rcx = v11842;

    // 0x142a2179a: sub rcx, rax
    rcx = v12030;

    // 0x142a217b8: mov rdx, r9
    rdx = v12062;

    // 0x142a217c2: mov rcx, rdx
    rcx = v12075;

    // 0x142a217c9: mov rsi, rdx
    rsi = v12075;

    // 0x142a217d0: shr rsi, cl
    rsi = v12090;

    // 0x142a217d6: mov r8, rsi
    r8 = v12104;

    // 0x142a217e3: mov rdi, r9
    rdi = v12062;

    // 0x142a217ed: mov rcx, rdi
    rcx = v12124;

    // 0x142a217f4: mov rdx, rdi
    rdx = v12124;

    // 0x142a2180c: mov r11, r8
    r11 = v12153;

    // 0x142a21819: mov rdi, r9
    rdi = v12062;

    // 0x142a2182a: mov rcx, rdi
    rcx = v12199;

    // 0x142a21831: mov r8, rdi
    r8 = v12199;

    // 0x142a21852: mov r10, r11
    r10 = v12175;

    // 0x142a218c4: add r15, rdx
    r15 = v12365;

    // 0x142a218d8: mov r8, qword ptr [rbp - 0x158]
    r8 = v11791;

    // 0x142a218e9: add r14, rdx
    r14 = v12407;

    // 0x142a218f3: add rbx, rdx
    rbx = v12407;

    // 0x142a21904: mov rdx, r8
    rdx = v12405;

    // 0x142a2190a: mov r14, rdx
    r14 = v12468;

    // 0x142a21939: mov rsi, rcx
    rsi = v12522;

    // 0x142a21956: mov rdx, r9
    rdx = v12062;

    // 0x142a21960: mov rcx, rdx
    rcx = v12570;

    // 0x142a21967: mov r9, rdx
    r9 = v12570;

    // 0x142a219ab: sub rdx, rcx
    rdx = v12656;

    // 0x142a219ae: add rcx, rbx
    rcx = v12464;

    // 0x142a219b1: mov rsi, rbx
    rsi = v12464;

    // 0x142a219cc: mov rdi, rsi
    rdi = v12695;

    // 0x142a21a2e: mov rdx, rsi
    rdx = v12722;

    // 0x142a21a31: xor rdx, rax
    rdx = v12850;

    // 0x142a21a38: mov rcx, rdx
    rcx = v12861;

    // 0x142a21a46: mov r12, rdx
    r12 = v12861;

    // 0x142a21a5d: mov r11, rsi
    r11 = v12722;

    // 0x142a21a60: xor r11, r13
    r11 = v12908;

    // 0x142a21a67: mov rcx, r11
    rcx = v12919;

    // 0x142a21a6e: mov rdx, r11
    rdx = v12919;

    // 0x142a21a90: mov r11, rsi
    r11 = v12722;

    // 0x142a21a93: xor r11, rax
    r11 = v12970;

    // 0x142a21a9a: mov rcx, r11
    rcx = v12981;

    // 0x142a21aa1: mov r13, r11
    r13 = v12981;

    // 0x142a21adc: xor rsi, rdx
    rsi = v13053;

    // 0x142a21ae3: mov rcx, rsi
    rcx = v13062;

    // 0x142a21aea: mov r11, rsi
    r11 = v13062;

    // 0x142a21b2f: mov rbx, rdi
    rbx = v12703;

    // 0x142a21b36: imul rax, r11
    rax = v13179;

    // 0x142a21b3a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11855;

    // 0x142a21b4a: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11836;

    // 0x142a21b55: add r9, r10
    r9 = v13211;

    // 0x142a21b74: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11806;

    // 0x142a21b93: imul rdx, r11
    rdx = v13269;

    // 0x142a21ba0: mov r10, r8
    r10 = v12405;

    // 0x142a21baa: add rcx, rax
    rcx = v13312;

    // 0x142a21bba: mov r8, rsi
    r8 = v13250;

    // 0x142a21bce: imul rsi, r11
    rsi = v13353;

    // 0x142a21be2: add rax, rdx
    rax = v13383;

    // 0x142a21c24: mov rax, qword ptr [rbp - 0x178]
    rax = v11894;

    // 0x142a21c36: lea r9, [rdx + rax]
    r9 = v13471;

    // 0x142a21c44: mov rdx, r9
    rdx = v13489;

    // 0x142a21c4e: mov rcx, rdx
    rcx = v13502;

    // 0x142a21c55: mov r11, rdx
    r11 = v13502;

    // 0x142a21c70: mov rdx, r9
    rdx = v13489;

    // 0x142a21c7a: mov rcx, rdx
    rcx = v13553;

    // 0x142a21c81: mov rsi, rdx
    rsi = v13553;

    // 0x142a21cd0: mov rsi, rax
    rsi = v13638;

    // 0x142a21cd3: mov rdi, rax
    rdi = v13638;

    // 0x142a21cd6: xor rsi, rdx
    rsi = v13640;

    // 0x142a21cdd: mov rcx, rsi
    rcx = v13653;

    // 0x142a21ce4: mov rax, rsi
    rax = v13653;

    // 0x142a21cff: mov rsi, rdi
    rsi = v13644;

    // 0x142a21d02: xor rsi, rdx
    rsi = v13693;

    // 0x142a21d09: mov rcx, rsi
    rcx = v13704;

    // 0x142a21d10: mov r13, rsi
    r13 = v13704;

    // 0x142a21d3b: mov rsi, rdi
    rsi = v13644;

    // 0x142a21d3e: mov r8, rdi
    r8 = v13644;

    // 0x142a21d48: xor rsi, rax
    rsi = v13760;

    // 0x142a21d4f: mov rcx, rsi
    rcx = v13784;

    // 0x142a21d56: mov rdx, rsi
    rdx = v13784;

    // 0x142a21d74: mov rsi, r8
    rsi = v13764;

    // 0x142a21d77: xor rsi, rdi
    rsi = v13831;

    // 0x142a21d7e: mov rcx, rsi
    rcx = v13842;

    // 0x142a21d85: mov rax, rsi
    rax = v13842;

    // 0x142a21db0: mov r13, r9
    r13 = v13489;

    // 0x142a21dba: mov rcx, r13
    rcx = v13909;

    // 0x142a21dc1: mov rdi, r13
    rdi = v13909;

    // 0x142a21e07: mov rcx, r9
    rcx = v13993;

    // 0x142a21e0e: mov rsi, r9
    rsi = v13993;

    // 0x142a21e43: or r13, r14
    r13 = v13982;

    // 0x142a21e46: or rax, qword ptr [rbp - 0xa8]
    rax = v14080;

    // 0x142a21e4d: or r13, rax
    r13 = v14093;

    // 0x142a21e53: mov rcx, qword ptr [rbp - 8]
    rcx = v13177;

    // 0x142a21e5b: imul r13, rax
    r13 = v14123;

    // 0x142a21e78: add rbx, r10
    rbx = v14153;

    // 0x142a21e85: mov r8, qword ptr [rbp - 0x88]
    r8 = v11806;

    // 0x142a21e93: mov rax, rcx
    rax = v14121;

    // 0x142a21ea6: mov rax, qword ptr [rbp - 0x80]
    rax = v13235;

    // 0x142a21eb5: mov r9, qword ptr [rbp - 0x148]
    r9 = v12062;

    // 0x142a21ebc: lea r14, [rax + r9]
    r14 = v14235;

    // 0x142a21eca: mov rdx, r14
    rdx = v14237;

    // 0x142a21ed4: mov rcx, rdx
    rcx = v14250;

    // 0x142a21edb: mov r12, rdx
    r12 = v14250;

    // 0x142a21ef2: mov rsi, r14
    rsi = v14237;

    // 0x142a21efc: mov rcx, rsi
    rcx = v14297;

    // 0x142a21f03: mov r15, rsi
    r15 = v14297;

    // 0x142a21f25: mov rdx, r14
    rdx = v14237;

    // 0x142a21f2f: mov rcx, rdx
    rcx = v14359;

    // 0x142a21f36: mov rsi, rdx
    rsi = v14359;

    // 0x142a21f78: mov rcx, r14
    rcx = v14440;

    // 0x142a21f7f: mov rsi, r14
    rsi = v14440;

    // 0x142a21fc0: add r12, qword ptr [rbp - 0x160]
    r12 = v13451;

    // 0x142a21fd1: mov rdx, r12
    rdx = v14527;

    // 0x142a21fd4: xor rdx, rax
    rdx = v14535;

    // 0x142a21fdb: mov rcx, rdx
    rcx = v14546;

    // 0x142a21fe2: mov r13, rdx
    r13 = v14546;

    // 0x142a21ff9: mov rsi, r12
    rsi = v14527;

    // 0x142a21ffc: xor rsi, rdx
    rsi = v14582;

    // 0x142a22003: mov rcx, rsi
    rcx = v14593;

    // 0x142a2200a: mov rdi, rsi
    rdi = v14593;

    // 0x142a2203d: mov rdx, r12
    rdx = v14527;

    // 0x142a22040: xor rdx, rax
    rdx = v14656;

    // 0x142a22047: mov rcx, rdx
    rcx = v14667;

    // 0x142a2204e: mov rsi, rdx
    rsi = v14667;

    // 0x142a22055: shr rsi, cl
    rsi = v14682;

    // 0x142a2207d: xor r12, rax
    r12 = v14726;

    // 0x142a22084: mov rcx, r12
    rcx = v14735;

    // 0x142a2208b: mov rdx, r12
    rdx = v14735;

    // 0x142a220d8: mov r13, r9
    r13 = v14235;

    // 0x142a220e2: mov rcx, r13
    rcx = v14832;

    // 0x142a220e9: mov rax, r13
    rax = v14832;

    // 0x142a220fd: mov rdi, r9
    rdi = v14235;

    // 0x142a22107: mov rcx, rdi
    rcx = v14872;

    // 0x142a2210e: mov rdx, rdi
    rdx = v14872;

    // 0x142a2213c: imul rbx, r11
    rbx = v14207;

    // 0x142a22143: mov r10, rdx
    r10 = v14919;

    // 0x142a2216a: mov rdx, r9
    rdx = v14235;

    // 0x142a22174: mov rcx, rdx
    rcx = v15012;

    // 0x142a2217b: mov rsi, rdx
    rsi = v15012;

    // 0x142a221a8: mov r14, rcx
    r14 = v15087;

    // 0x142a221bc: mov rdx, r9
    rdx = v14235;

    // 0x142a221c6: mov rcx, rdx
    rcx = v15113;

    // 0x142a221cd: mov rsi, rdx
    rsi = v15113;

    // 0x142a2220d: add r8, r11
    r8 = v14207;

    // 0x142a22213: mov r10, qword ptr [rbp - 0x50]
    r10 = v14177;

    // 0x142a22233: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13235;

    // 0x142a2223a: or r14, r9
    r14 = v14235;

    // 0x142a22247: mov rdx, r14
    rdx = v15259;

    // 0x142a22251: mov rcx, rdx
    rcx = v15277;

    // 0x142a22258: mov r15, rdx
    r15 = v15277;

    // 0x142a22262: add r10, r8
    r10 = v15236;

    // 0x142a22276: mov rdx, r14
    rdx = v15259;

    // 0x142a22280: mov rcx, rdx
    rcx = v15336;

    // 0x142a22287: mov rsi, rdx
    rsi = v15336;

    // 0x142a222a2: mov r13, qword ptr [rbp - 0x88]
    r13 = v11806;

    // 0x142a222b9: mov rax, rdi
    rax = v15250;

    // 0x142a222e6: mov rdx, r14
    rdx = v15259;

    // 0x142a222f0: mov rcx, rdx
    rcx = v15454;

    // 0x142a222f7: mov rsi, rdx
    rsi = v15454;

    // 0x142a22330: mov rcx, r14
    rcx = v15529;

    // 0x142a22337: mov rax, r14
    rax = v15529;

    // 0x142a22375: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v13420;

    // 0x142a22383: mov rax, qword ptr [rbp - 0x180]
    rax = v13405;

    // 0x142a22395: or r10, rax
    r10 = v15628;

    // 0x142a22398: mov rax, qword ptr [rbp - 0x150]
    rax = v14505;

    // 0x142a223b0: or r10, rax
    r10 = v15655;

    // 0x142a223bd: mov rsi, r10
    rsi = v15671;

    // 0x142a223c0: xor rsi, rdx
    rsi = v15678;

    // 0x142a223c7: mov rcx, rsi
    rcx = v15689;

    // 0x142a223ce: mov rax, rsi
    rax = v15689;

    // 0x142a223e5: mov rdi, r10
    rdi = v15671;

    // 0x142a223e8: xor rdi, rsi
    rdi = v15725;

    // 0x142a223ef: mov rcx, rdi
    rcx = v15736;

    // 0x142a223f6: mov r14, rdi
    r14 = v15736;

    // 0x142a22420: mov rdi, rdx
    rdi = v15804;

    // 0x142a22434: mov rdx, r10
    rdx = v15671;

    // 0x142a22437: xor rdx, rax
    rdx = v15819;

    // 0x142a2243e: mov rcx, rdx
    rcx = v15830;

    // 0x142a22445: mov rsi, rdx
    rsi = v15830;

    // 0x142a22475: xor r10, rsi
    r10 = v15896;

    // 0x142a2247c: mov rcx, r10
    rcx = v15905;

    // 0x142a22483: mov rdx, r10
    rdx = v15905;

    // 0x142a224ac: or rcx, rax
    rcx = v15964;

    // 0x142a224b6: or r9, rbx
    r9 = v15518;

    // 0x142a224c0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v14080;

    // 0x142a224c4: or rbx, r9
    rbx = v16002;

    // 0x142a224c7: or r12, qword ptr [rbp - 0xa8]
    r12 = v15608;

    // 0x142a224de: mov r14, qword ptr [rbp - 8]
    r14 = v13177;

    // 0x142a224e6: imul rax, rbx
    rax = v16052;

    // 0x142a224ea: mov r10, qword ptr [rbp - 0x10]
    r10 = v11855;

    // 0x142a224f4: mov rsi, qword ptr [rbp - 0x158]
    rsi = v11791;

    // 0x142a22501: mov r9, qword ptr [rbp - 0xa0]
    r9 = v11836;

    // 0x142a2250c: add r8, r11
    r8 = v16086;

    // 0x142a22540: imul rdx, rbx
    rdx = v16131;

    // 0x142a22551: add rax, rcx
    rax = v16161;

    // 0x142a2255e: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x142a22570: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v11793;

    // 0x142a22592: imul rdx, rbx
    rdx = v16216;

    // 0x142a225b0: add rax, rcx
    rax = v16256;

    // 0x142a225bd: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x142a225dc: mov rdx, r10
    rdx = v16198;

    // 0x142a225e2: imul rdx, rbx
    rdx = v16301;

    // 0x142a225f6: add rcx, rax
    rcx = v16337;

    // 0x142a2260d: mov rdx, r14
    rdx = v16050;

    // 0x142a2262c: pshufd xmm4, xmm1, 0xee
    zmm4 = 0x0;

    // 0x142a22638: mov r13, rdx
    r13 = v16412;

    // 0x142a2264c: mov r14, rdx
    r14 = v16434;

    // 0x142a22659: mov r12, rax
    r12 = v16463;

    // 0x142a22667: add r12, qword ptr [rbp - 0x298]
    r12 = v13644;

    // 0x142a2266e: mov rsi, r13
    rsi = v16416;

    // 0x142a226b8: or r12, r10
    r12 = v16587;

    // 0x142a226c1: mov r10, r13
    r10 = v16416;

    // 0x142a226c8: mov r11, r14
    r11 = v16438;

    // 0x142a22719: or r12, rdx
    r12 = v16738;

    // 0x142a2271c: mov rdx, r13
    rdx = v16416;

    // 0x142a22723: mov r9, r14
    r9 = v16438;

    // 0x142a22732: mov rdx, rax
    rdx = v16789;

    // 0x142a22735: mov r8, rax
    r8 = v16789;

    // 0x142a22750: or r12, rdx
    r12 = v16806;

    // 0x142a22759: mov rsi, r13
    rsi = v16416;

    // 0x142a22766: mov rdx, r14
    rdx = v16438;

    // 0x142a227a9: or r12, r10
    r12 = v16942;

    // 0x142a227b2: mov r10, r13
    r10 = v16416;

    // 0x142a227b9: mov r11, r14
    r11 = v16438;

    // 0x142a2280a: or r12, rdx
    r12 = v17093;

    // 0x142a22816: mov rdx, rax
    rdx = v17126;

    // 0x142a22827: or r12, rdx
    r12 = v17141;

    // 0x142a22881: or r12, r8
    r12 = v17288;

    // 0x142a228f3: or r12, rcx
    r12 = v17458;

    // 0x142a228fd: mov r10, rax
    r10 = v17481;

    // 0x142a22907: mov r11, rax
    r11 = v17487;

    // 0x142a2290d: mov rcx, rax
    rcx = v17499;

    // 0x142a22910: mov rdi, rax
    rdi = v17499;

    // 0x142a2292b: or r12, rcx
    r12 = v17516;

    // 0x142a2292e: pshufd xmm2, xmm2, 0xee
    zmm2 = 0x0;

    // 0x142a22933: pshufd xmm3, xmm3, 0xee
    zmm3 = 0x0;

    // 0x142a22949: mov r14, rcx
    r14 = v17560;

    // 0x142a22962: mov r15, rdx
    r15 = v17589;

    // 0x142a229af: or r12, r8
    r12 = v17689;

    // 0x142a22a29: or r12, rcx
    r12 = v17887;

    // 0x142a22a36: mov rdi, r12
    rdi = v17903;

    // 0x142a22a39: xor rdi, rsi
    rdi = v17910;

    // 0x142a22a40: mov rcx, rdi
    rcx = v17921;

    // 0x142a22a47: mov rax, rdi
    rax = v17921;

    // 0x142a22a62: mov rdi, r12
    rdi = v17903;

    // 0x142a22a65: xor rdi, rsi
    rdi = v17961;

    // 0x142a22a6c: mov rcx, rdi
    rcx = v17972;

    // 0x142a22a73: mov r8, rdi
    r8 = v17972;

    // 0x142a22a87: mov rdx, rax
    rdx = v17957;

    // 0x142a22ab4: mov rsi, r12
    rsi = v17903;

    // 0x142a22ab7: xor rsi, rax
    rsi = v18062;

    // 0x142a22abe: mov rcx, rsi
    rcx = v18073;

    // 0x142a22ac5: mov rdi, rsi
    rdi = v18073;

    // 0x142a22af2: mov rax, r15
    rax = v17593;

    // 0x142a22b00: mov rax, r11
    rax = v17497;

    // 0x142a22b07: mov rcx, r14
    rcx = v17564;

    // 0x142a22b15: mov rcx, r10
    rcx = v17485;

    // 0x142a22b2a: mov rsi, r15
    rsi = v17593;

    // 0x142a22b3c: mov rdi, r11
    rdi = v17497;

    // 0x142a22b47: mov rsi, r14
    rsi = v17564;

    // 0x142a22b56: mov rsi, r10
    rsi = v17485;

    // 0x142a22b59: mov r13, r10
    r13 = v17485;

    // 0x142a22ba1: mov rax, r15
    rax = v17593;

    // 0x142a22baf: mov r10, r11
    r10 = v17497;

    // 0x142a22bb6: mov rax, r14
    rax = v17564;

    // 0x142a22bc4: mov r11, r13
    r11 = v18326;

    // 0x142a22c09: mov rdx, qword ptr [rbp - 0x50]
    rdx = v16416;

    // 0x142a22c23: mov r11, qword ptr [rbp - 0x78]
    r11 = v16438;

    // 0x142a22c4f: mov r9, rax
    r9 = v18700;

    // 0x142a22d3d: mov rcx, r13
    rcx = v18637;

    // 0x142a22d44: mov rsi, r10
    rsi = v18666;

    // 0x142a22d71: mov r9, rdx
    r9 = v18619;

    // 0x142a22d79: mov rcx, r11
    rcx = v18648;

    // 0x142a22dca: mov r15, r11
    r15 = v18648;

    // 0x142a22dd2: mov rax, r13
    rax = v18637;

    // 0x142a22e34: mov r9, rcx
    r9 = v19471;

    // 0x142a22e53: mov rsi, r10
    rsi = v18666;

    // 0x142a22e5a: mov rcx, r13
    rcx = v18637;

    // 0x142a22e9f: mov r9, r10
    r9 = v18666;

    // 0x142a22ea6: mov rax, r13
    rax = v18637;

    // 0x142a22f04: mov rax, r8
    rax = v19797;

    // 0x142a22f07: xor rax, rdi
    rax = v19804;

    // 0x142a22f0e: mov rcx, rax
    rcx = v19815;

    // 0x142a22f15: mov rsi, rax
    rsi = v19815;

    // 0x142a22f2c: mov r9, r8
    r9 = v19797;

    // 0x142a22f2f: xor r9, rax
    r9 = v19851;

    // 0x142a22f36: mov rcx, r9
    rcx = v19862;

    // 0x142a22f3d: mov rbx, r9
    rbx = v19862;

    // 0x142a22f78: mov rdi, r8
    rdi = v19797;

    // 0x142a22f7b: xor rdi, rax
    rdi = v19943;

    // 0x142a22f82: mov rcx, rdi
    rcx = v19954;

    // 0x142a22f89: mov r9, rdi
    r9 = v19954;

    // 0x142a22fc0: xor r8, rax
    r8 = v20031;

    // 0x142a22fc7: mov rcx, r8
    rcx = v20040;

    // 0x142a22fce: mov rdi, r8
    rdi = v20040;

    // 0x142a23005: xor r12, rax
    r12 = v20117;

    // 0x142a2300c: mov rcx, r12
    rcx = v20126;

    // 0x142a23013: mov rsi, r12
    rsi = v20126;

    // 0x142a23044: mov rax, rdx
    rax = v18619;

    // 0x142a23052: mov rcx, r13
    rcx = v18637;

    // 0x142a23059: mov r8, r11
    r8 = v18648;

    // 0x142a2305c: mov rax, r11
    rax = v18648;

    // 0x142a2306a: mov rax, r10
    rax = v18666;

    // 0x142a2307e: mov r14, rdx
    r14 = v18619;

    // 0x142a23085: mov rbx, r13
    rbx = v18637;

    // 0x142a23090: mov rdi, r11
    rdi = v18648;

    // 0x142a2309e: mov r9, r10
    r9 = v18666;

    // 0x142a230ef: mov rax, r8
    rax = v20232;

    // 0x142a23164: mov rbx, rax
    rbx = v20675;

    // 0x142a2321c: mov rax, r8
    rax = v20232;

    // 0x142a23223: mov rdi, qword ptr [rbp - 0x50]
    rdi = v16416;

    // 0x142a23227: mov rcx, rdi
    rcx = v20981;

    // 0x142a2324f: mov rax, r8
    rax = v20232;

    // 0x142a23256: mov rsi, rdi
    rsi = v20981;

    // 0x142a23259: mov r15, rdi
    r15 = v20981;

    // 0x142a2329a: mov r10, r15
    r10 = v21064;

    // 0x142a232e7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v18666;

    // 0x142a232ed: mov r9, qword ptr [rbp - 0x70]
    r9 = v18637;

    // 0x142a232f9: mov rdi, rcx
    rdi = v21343;

    // 0x142a23311: mov rax, rdx
    rax = v21329;

    // 0x142a2331e: mov r15, rax
    r15 = v21383;

    // 0x142a2332d: mov r12, r9
    r12 = v21333;

    // 0x142a233be: mov rax, qword ptr [rbp - 0x110]
    rax = v20236;

    // 0x142a233c5: mov rdx, qword ptr [rbp - 0x238]
    rdx = v20205;

    // 0x142a233d1: mov rax, rcx
    rax = v21690;

    // 0x142a233d8: or r13, rax
    r13 = v21694;

    // 0x142a233db: mov rax, rdx
    rax = v21680;

    // 0x142a233f6: mov rsi, qword ptr [rbp - 0x240]
    rsi = v20328;

    // 0x142a23402: mov rdi, rsi
    rdi = v21764;

    // 0x142a23425: or r13, rsi
    r13 = v21805;

    // 0x142a2343a: and r14b, 7
    r14 = 0x0;

    // 0x142a2347c: or r13, rax
    r13 = v21953;

    // 0x142a2347f: mov r8, qword ptr [rbp - 0x28]
    r8 = v17497;

    // 0x142a23483: mov rax, r8
    rax = v21976;

    // 0x142a2348a: mov r15, qword ptr [rbp - 0x20]
    r15 = v17485;

    // 0x142a2348e: mov rsi, r15
    rsi = v21987;

    // 0x142a2349b: mov rax, rcx
    rax = v22006;

    // 0x142a2349e: mov rdi, rcx
    rdi = v22006;

    // 0x142a234b9: or r13, rax
    r13 = v22023;

    // 0x142a234bc: mov rax, qword ptr [rbp - 0x10]
    rax = v17593;

    // 0x142a234c0: mov rcx, rax
    rcx = v22046;

    // 0x142a234ce: mov r12, qword ptr [rbp - 8]
    r12 = v17564;

    // 0x142a234d2: mov rdx, r12
    rdx = v22068;

    // 0x142a234e7: mov rdx, rax
    rdx = v22046;

    // 0x142a234ea: mov r10, rax
    r10 = v22046;

    // 0x142a234f8: mov rdx, r8
    rdx = v21976;

    // 0x142a234fb: mov r9, r8
    r9 = v21976;

    // 0x142a23502: mov rax, r12
    rax = v22068;

    // 0x142a23510: mov rax, r15
    rax = v21987;

    // 0x142a23551: or r13, rdi
    r13 = v22238;

    // 0x142a2355c: mov rdi, r10
    rdi = v22107;

    // 0x142a23567: mov rdi, r9
    rdi = v22129;

    // 0x142a2356e: mov r8, r12
    r8 = v22068;

    // 0x142a2357c: mov r8, r15
    r8 = v21987;

    // 0x142a235c4: or r13, rax
    r13 = v22444;

    // 0x142a235c7: mov r15, r10
    r15 = v22107;

    // 0x142a235dc: mov rax, rcx
    rax = v22495;

    // 0x142a235df: mov rdi, rcx
    rdi = v22495;

    // 0x142a235fa: or r13, rax
    r13 = v22512;

    // 0x142a2364a: or r13, rdi
    r13 = v22639;

    // 0x142a236a5: or r13, rax
    r13 = v22805;

    // 0x142a236a8: mov r8, qword ptr [rbp - 0x60]
    r8 = v18666;

    // 0x142a236ac: mov rax, r8
    rax = v22828;

    // 0x142a236b3: mov r9, qword ptr [rbp - 0x70]
    r9 = v18637;

    // 0x142a236b7: mov rdx, r9
    rdx = v22839;

    // 0x142a236c5: mov rax, rcx
    rax = v22860;

    // 0x142a236c8: mov rdi, rcx
    rdi = v22860;

    // 0x142a236e3: or r13, rax
    r13 = v22877;

    // 0x142a236ec: mov rcx, r8
    rcx = v22828;

    // 0x142a236ef: mov r10, r8
    r10 = v22828;

    // 0x142a236fb: mov rax, r9
    rax = v22839;

    // 0x142a236fe: mov r11, r9
    r11 = v22839;

    // 0x142a23740: or r13, r8
    r13 = v23015;

    // 0x142a23748: mov r8, r10
    r8 = v22917;

    // 0x142a2374f: mov r10, r11
    r10 = v22937;

    // 0x142a23796: or r13, rax
    r13 = v23166;

    // 0x142a237a3: mov rdx, r13
    rdx = v23182;

    // 0x142a237a6: xor rdx, rax
    rdx = v23189;

    // 0x142a237ad: mov rcx, rdx
    rcx = v23200;

    // 0x142a237b4: mov rsi, rdx
    rsi = v23200;

    // 0x142a237c1: mov r8, rsi
    r8 = v23229;

    // 0x142a237ce: mov rsi, r13
    rsi = v23182;

    // 0x142a237d1: xor rsi, rdx
    rsi = v23238;

    // 0x142a237d8: mov rcx, rsi
    rcx = v23249;

    // 0x142a237df: mov rdi, rsi
    rdi = v23249;

    // 0x142a23817: mov r9, qword ptr [rbp - 0x78]
    r9 = v16438;

    // 0x142a2381b: mov rax, r9
    rax = v23341;

    // 0x142a23822: mov r11, qword ptr [rbp - 0x50]
    r11 = v16416;

    // 0x142a23826: mov rcx, r11
    rcx = v23352;

    // 0x142a2382f: mov rsi, rax
    rsi = v23363;

    // 0x142a2383e: mov rdx, r9
    rdx = v23341;

    // 0x142a23841: mov r8, r9
    r8 = v23341;

    // 0x142a23848: mov rax, r11
    rax = v23352;

    // 0x142a23886: mov rdi, r8
    rdi = v23401;

    // 0x142a238d2: mov rax, r12
    rax = v22068;

    // 0x142a238df: mov rdx, r15
    rdx = v22467;

    // 0x142a238ef: mov r9, rsi
    r9 = v23693;

    // 0x142a23908: mov rsi, r12
    rsi = v22068;

    // 0x142a23914: mov rcx, r15
    rcx = v22467;

    // 0x142a2395f: mov r11, r12
    r11 = v22068;

    // 0x142a23962: shr r11, 0x3e
    r11 = 0x0;

    // 0x142a23966: shr r15, 0x3e
    r15 = 0x0;

    // 0x142a239ab: mov r8, qword ptr [rbp - 0x28]
    r8 = v17497;

    // 0x142a239b5: mov r12, qword ptr [rbp - 0x20]
    r12 = v17485;

    // 0x142a239ca: mov r9, rdx
    r9 = v24039;

    // 0x142a239ef: and bl, 7
    rbx = 0x0;

    // 0x142a239fc: setne dil
    rdi = 0x0;

    // 0x142a23a0e: seta sil
    rsi = 0x0;

    // 0x142a23a12: add dl, dil
    rdx = 0x0;

    // 0x142a23a2c: mov r9d, 0x7ffff
    r9 = 0x7ffff;

    // 0x142a23a35: or eax, r10d
    rax = 0x0;

    // 0x142a23a3b: neg r10b
    r10 = 0x0;

    // 0x142a23a3e: and cl, 7
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t118;
    *(uint8_t*)0x7fff001fee76 = t119;
    *(uint8_t*)0x7fff001fee75 = t120;
    *(uint8_t*)0x7fff001fee74 = t121;
    *(uint8_t*)0x7fff001fee73 = t122;
    *(uint8_t*)0x7fff001fee72 = t123;
    *(uint8_t*)0x7fff001fee71 = t124;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t125;
    *(uint8_t*)0x7fff001fee96 = t126;
    *(uint8_t*)0x7fff001fee95 = t127;
    *(uint8_t*)0x7fff001fee94 = t128;
    *(uint8_t*)0x7fff001fee93 = t129;
    *(uint8_t*)0x7fff001fee92 = t130;
    *(uint8_t*)0x7fff001fee91 = t131;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t132;
    *(uint8_t*)0x7fff001feece = t133;
    *(uint8_t*)0x7fff001feecd = t134;
    *(uint8_t*)0x7fff001feecc = t135;
    *(uint8_t*)0x7fff001feecb = t136;
    *(uint8_t*)0x7fff001feeca = t137;
    *(uint8_t*)0x7fff001feec9 = t138;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t146;
    *(uint8_t*)0x7fff001fef2e = t147;
    *(uint8_t*)0x7fff001fef2d = t148;
    *(uint8_t*)0x7fff001fef2c = t149;
    *(uint8_t*)0x7fff001fef2b = t150;
    *(uint8_t*)0x7fff001fef2a = t151;
    *(uint8_t*)0x7fff001fef29 = t152;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t153;
    *(uint8_t*)0x7fff001fef3e = t154;
    *(uint8_t*)0x7fff001fef3d = t155;
    *(uint8_t*)0x7fff001fef3c = t156;
    *(uint8_t*)0x7fff001fef3b = t157;
    *(uint8_t*)0x7fff001fef3a = t158;
    *(uint8_t*)0x7fff001fef39 = t159;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t160;
    *(uint8_t*)0x7fff001fef46 = t161;
    *(uint8_t*)0x7fff001fef45 = t162;
    *(uint8_t*)0x7fff001fef44 = t163;
    *(uint8_t*)0x7fff001fef43 = t164;
    *(uint8_t*)0x7fff001fef42 = t165;
    *(uint8_t*)0x7fff001fef41 = t166;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t167;
    *(uint8_t*)0x7fff001fef66 = t168;
    *(uint8_t*)0x7fff001fef65 = t169;
    *(uint8_t*)0x7fff001fef64 = t170;
    *(uint8_t*)0x7fff001fef63 = t171;
    *(uint8_t*)0x7fff001fef62 = t172;
    *(uint8_t*)0x7fff001fef61 = t173;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t174;
    *(uint8_t*)0x7fff001fef96 = t175;
    *(uint8_t*)0x7fff001fef95 = t176;
    *(uint8_t*)0x7fff001fef94 = t177;
    *(uint8_t*)0x7fff001fef93 = t178;
    *(uint8_t*)0x7fff001fef92 = t179;
    *(uint8_t*)0x7fff001fef91 = t180;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t181;
    *(uint8_t*)0x7fff001fef9e = t182;
    *(uint8_t*)0x7fff001fef9d = t183;
    *(uint8_t*)0x7fff001fef9c = t184;
    *(uint8_t*)0x7fff001fef9b = t185;
    *(uint8_t*)0x7fff001fef9a = t186;
    *(uint8_t*)0x7fff001fef99 = t187;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404566a4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14139996d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14139997e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14244314b: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14244315a: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x14244318a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfdd9547d8ac7e5a3;

    // 0x142443191: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x1424431a1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfdd9547d8ac7e5a4;

    // 0x142443209: mov qword ptr [rbp - 0x228], r9
    *(uint64_t*)0x7fff001fec08 = v2970;

    // 0x142443222: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v2997;

    // 0x142443230: mov qword ptr [rbp - 0x238], rsi
    *(uint64_t*)0x7fff001febf8 = v3018;

    // 0x142443237: mov qword ptr [rbp - 0x1d0], r12
    *(uint64_t*)0x7fff001fec60 = v2673;

    // 0x142443243: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t195;
    *(uint8_t*)0x7fff001fee16 = t196;
    *(uint8_t*)0x7fff001fee15 = t197;
    *(uint8_t*)0x7fff001fee14 = t198;
    *(uint8_t*)0x7fff001fee13 = t199;
    *(uint8_t*)0x7fff001fee12 = t200;
    *(uint8_t*)0x7fff001fee11 = t201;
    *(uint64_t*)0x7fff001fee10 = v3050;

    // 0x14244324c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t202;
    *(uint8_t*)0x7fff001fed76 = t203;
    *(uint8_t*)0x7fff001fed75 = t204;
    *(uint8_t*)0x7fff001fed74 = t205;
    *(uint8_t*)0x7fff001fed73 = t206;
    *(uint8_t*)0x7fff001fed72 = t207;
    *(uint8_t*)0x7fff001fed71 = t208;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x14244325d: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t209;
    *(uint8_t*)0x7fff001fec56 = t210;
    *(uint8_t*)0x7fff001fec55 = t211;
    *(uint8_t*)0x7fff001fec54 = t212;
    *(uint8_t*)0x7fff001fec53 = t213;
    *(uint8_t*)0x7fff001fec52 = t214;
    *(uint8_t*)0x7fff001fec51 = t215;
    *(uint64_t*)0x7fff001fec50 = v3078;

    // 0x14244326c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t216;
    *(uint8_t*)0x7fff001fed16 = t217;
    *(uint8_t*)0x7fff001fed15 = t218;
    *(uint8_t*)0x7fff001fed14 = t219;
    *(uint8_t*)0x7fff001fed13 = t220;
    *(uint8_t*)0x7fff001fed12 = t221;
    *(uint8_t*)0x7fff001fed11 = t222;
    *(uint64_t*)0x7fff001fed10 = v3091;

    // 0x142443283: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3106;

    // 0x142443292: mov qword ptr [rbp - 0x1e8], rsi
    *(uint64_t*)0x7fff001fec48 = v3119;

    // 0x1424432a1: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t223;
    *(uint8_t*)0x7fff001fec36 = t224;
    *(uint8_t*)0x7fff001fec35 = t225;
    *(uint8_t*)0x7fff001fec34 = t226;
    *(uint8_t*)0x7fff001fec33 = t227;
    *(uint8_t*)0x7fff001fec32 = t228;
    *(uint8_t*)0x7fff001fec31 = t229;
    *(uint64_t*)0x7fff001fec30 = v3132;

    // 0x1424432b8: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = t230;
    *(uint8_t*)0x7fff001fec2e = t231;
    *(uint8_t*)0x7fff001fec2d = t232;
    *(uint8_t*)0x7fff001fec2c = t233;
    *(uint8_t*)0x7fff001fec2b = t234;
    *(uint8_t*)0x7fff001fec2a = t235;
    *(uint8_t*)0x7fff001fec29 = t236;
    *(uint64_t*)0x7fff001fec28 = v3147;

    // 0x1424432c7: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t237;
    *(uint8_t*)0x7fff001fedb6 = t238;
    *(uint8_t*)0x7fff001fedb5 = t239;
    *(uint8_t*)0x7fff001fedb4 = t240;
    *(uint8_t*)0x7fff001fedb3 = t241;
    *(uint8_t*)0x7fff001fedb2 = t242;
    *(uint8_t*)0x7fff001fedb1 = t243;
    *(uint64_t*)0x7fff001fedb0 = v3160;

    // 0x1424432d3: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t244;
    *(uint8_t*)0x7fff001fedc6 = t245;
    *(uint8_t*)0x7fff001fedc5 = t246;
    *(uint8_t*)0x7fff001fedc4 = t247;
    *(uint8_t*)0x7fff001fedc3 = t248;
    *(uint8_t*)0x7fff001fedc2 = t249;
    *(uint8_t*)0x7fff001fedc1 = t250;
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x1424432df: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t251;
    *(uint8_t*)0x7fff001fec26 = t252;
    *(uint8_t*)0x7fff001fec25 = t253;
    *(uint8_t*)0x7fff001fec24 = t254;
    *(uint8_t*)0x7fff001fec23 = t255;
    *(uint8_t*)0x7fff001fec22 = t256;
    *(uint8_t*)0x7fff001fec21 = t257;
    *(uint64_t*)0x7fff001fec20 = v3186;

    // 0x1424432ee: mov qword ptr [rbp - 0x220], rsi
    *(uint64_t*)0x7fff001fec10 = v3199;

    // 0x1424432fd: mov qword ptr [rbp - 0x218], rsi
    *(uint64_t*)0x7fff001fec18 = v3212;

    // 0x14244330c: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = t258;
    *(uint8_t*)0x7fff001febf6 = t259;
    *(uint8_t*)0x7fff001febf5 = t260;
    *(uint8_t*)0x7fff001febf4 = t261;
    *(uint8_t*)0x7fff001febf3 = t262;
    *(uint8_t*)0x7fff001febf2 = t263;
    *(uint8_t*)0x7fff001febf1 = t264;
    *(uint64_t*)0x7fff001febf0 = v3225;

    // 0x14244331d: mov qword ptr [rsi + rcx], r14
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x60;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint64_t*)0x7fff001ff21e = v3076;

    // 0x142443339: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x0;

    // 0x142443372: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint128_t*)0x7fff001ff200 = 0x0;

    // 0x1424433ab: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint8_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint128_t*)0x7fff001ff1f0 = 0x0;

    // 0x1424433e4: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x14244341d: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3076;

    // 0x142443424: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x60;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint8_t*)0x7fff001ff470 = 0x0;
    *(uint64_t*)0x7fff001ff46e = v3076;

    // 0x14244345c: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff46f = 0x0;
    *(uint8_t*)0x7fff001ff46d = 0x0;
    *(uint8_t*)0x7fff001ff46c = 0x0;
    *(uint8_t*)0x7fff001ff46b = 0x0;
    *(uint8_t*)0x7fff001ff46a = 0x0;
    *(uint8_t*)0x7fff001ff469 = 0x0;
    *(uint8_t*)0x7fff001ff468 = 0x0;
    *(uint8_t*)0x7fff001ff467 = 0x0;
    *(uint8_t*)0x7fff001ff466 = 0x0;
    *(uint8_t*)0x7fff001ff465 = 0x0;
    *(uint8_t*)0x7fff001ff464 = 0x0;
    *(uint8_t*)0x7fff001ff463 = 0x0;
    *(uint8_t*)0x7fff001ff462 = 0x0;
    *(uint8_t*)0x7fff001ff461 = 0x0;
    *(uint128_t*)0x7fff001ff460 = 0x0;

    // 0x142443495: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff45f = 0x0;
    *(uint8_t*)0x7fff001ff45e = 0x0;
    *(uint8_t*)0x7fff001ff45d = 0x0;
    *(uint8_t*)0x7fff001ff45c = 0x0;
    *(uint8_t*)0x7fff001ff45b = 0x0;
    *(uint8_t*)0x7fff001ff45a = 0x0;
    *(uint8_t*)0x7fff001ff459 = 0x0;
    *(uint8_t*)0x7fff001ff458 = 0x0;
    *(uint8_t*)0x7fff001ff457 = 0x0;
    *(uint8_t*)0x7fff001ff456 = 0x0;
    *(uint8_t*)0x7fff001ff455 = 0x0;
    *(uint8_t*)0x7fff001ff454 = 0x0;
    *(uint8_t*)0x7fff001ff453 = 0x0;
    *(uint8_t*)0x7fff001ff452 = 0x0;
    *(uint8_t*)0x7fff001ff451 = 0x0;
    *(uint128_t*)0x7fff001ff450 = 0x0;

    // 0x1424434ce: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff44f = 0x0;
    *(uint8_t*)0x7fff001ff44e = 0x0;
    *(uint8_t*)0x7fff001ff44d = 0x0;
    *(uint8_t*)0x7fff001ff44c = 0x0;
    *(uint8_t*)0x7fff001ff44b = 0x0;
    *(uint8_t*)0x7fff001ff44a = 0x0;
    *(uint8_t*)0x7fff001ff449 = 0x0;
    *(uint8_t*)0x7fff001ff448 = 0x0;
    *(uint8_t*)0x7fff001ff447 = 0x0;
    *(uint8_t*)0x7fff001ff446 = 0x0;
    *(uint8_t*)0x7fff001ff445 = 0x0;
    *(uint8_t*)0x7fff001ff444 = 0x0;
    *(uint8_t*)0x7fff001ff443 = 0x0;
    *(uint8_t*)0x7fff001ff442 = 0x0;
    *(uint8_t*)0x7fff001ff441 = 0x0;
    *(uint128_t*)0x7fff001ff440 = 0x0;

    // 0x1424434ed: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v3782;

    // 0x1424434f7: mov qword ptr [rbp - 0x1f0], rsi
    *(uint64_t*)0x7fff001fec40 = v3801;

    // 0x142443512: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x0;
    *(uint8_t*)0x7fff001ff43b = 0x0;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint8_t*)0x7fff001ff438 = 0x0;
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint8_t*)0x7fff001ff433 = 0x0;
    *(uint8_t*)0x7fff001ff432 = 0x0;
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint128_t*)0x7fff001ff430 = 0x0;

    // 0x14244351a: mov qword ptr [rbp - 0x1d8], rdx
    *(uint64_t*)0x7fff001fec58 = v3834;

    // 0x142443558: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3925;

    // 0x142443593: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x60;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x4;
    *(uint64_t*)0x7fff001ff030 = v3076;

    // 0x1424435cb: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x7f;
    *(uint8_t*)0x7fff001ff02c = 0xff;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x1f;
    *(uint8_t*)0x7fff001ff029 = 0xf4;
    *(uint64_t*)0x7fff001ff028 = v3861;

    // 0x1424435f6: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2867;

    // 0x142443600: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x142443617: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1424436a4: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3104;

    // 0x1424436cb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424436d2: mov dword ptr [rbp - 0x114], edi
    *(uint32_t*)0x7fff001fed1c = 0x1;

    // 0x1424436e8: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v3145;

    // 0x142443711: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4282;

    // 0x142443721: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142443727: mov dword ptr [rbp - 0x118], edx
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x14244375d: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff027 = t265;
    *(uint8_t*)0x7fff001ff026 = t266;
    *(uint8_t*)0x7fff001ff025 = t267;
    *(uint8_t*)0x7fff001ff024 = t268;
    *(uint8_t*)0x7fff001ff023 = t269;
    *(uint8_t*)0x7fff001ff022 = t270;
    *(uint8_t*)0x7fff001ff021 = t271;
    *(uint64_t*)0x7fff001ff020 = v4520;

    // 0x14244376a: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14244377a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244378b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4577;

    // 0x142443797: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1424437b5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc01b1f7c8525999c;

    // 0x1424437c3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4633;

    // 0x142443891: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4870;

    // 0x1424438ba: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424438c0: mov dword ptr [rbp - 0x54], ecx
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1424438ca: mov qword ptr [rbp - 0x198], r14
    *(uint64_t*)0x7fff001fec98 = v4936;

    // 0x1424438db: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4713;

    // 0x142443904: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4901;

    // 0x142443917: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244391d: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x142443927: mov qword ptr [rbp - 0x188], r14
    *(uint64_t*)0x7fff001feca8 = v5064;

    // 0x142443966: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14244396c: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x142443977: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v5163;

    // 0x14244398a: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v5192;

    // 0x142443a5a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142443a62: mov dword ptr [rbp - 0xfc], ecx
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x142443a78: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5342;

    // 0x142443aa1: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5404;

    // 0x142443ab4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142443abd: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5533;

    // 0x142443aff: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142443b0a: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x142443b12: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5634;

    // 0x142443b44: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v5712;

    // 0x142443b65: mov eax, ecx
    *(bytes<0>*)<sym> = t272;

    // 0x142443b67: and eax, r10d
    *(bytes<0>*)<sym> = t273;

    // 0x142443b6a: mov dword ptr [rbp - 0x10c], eax
    *(uint8_t*)0x7fff001fed27 = t274;
    *(uint8_t*)0x7fff001fed26 = t275;
    *(uint8_t*)0x7fff001fed25 = t276;
    *(uint8_t*)0x7fff001fed24 = t277;
    *(uint32_t*)0x7fff001fed24 = v5747;

    // 0x142443b70: mov eax, ecx
    *(bytes<0>*)<sym> = t272;

    // 0x142443b72: and eax, 0x1a04fe5
    *(bytes<0>*)<sym> = t278;

    // 0x142443b77: add eax, eax
    *(bytes<0>*)<sym> = t279;

    // 0x142443b7e: lea r14d, [rcx + rbx]
    *(bytes<0>*)<sym> = t280;

    // 0x142443b82: and r14d, r10d
    *(bytes<0>*)<sym> = t281;

    // 0x142443b85: neg eax
    *(bytes<0>*)<sym> = t282;

    // 0x142443b87: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t283;

    // 0x142443b8a: add esi, 0x11a04fe5
    *(bytes<0>*)<sym> = t284;

    // 0x142443b90: and esi, r10d
    *(bytes<0>*)<sym> = t285;

    // 0x142443b9a: mov eax, r8d
    *(bytes<0>*)<sym> = t286;

    // 0x142443ba0: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t287;
    *(uint8_t*)0x7fff001fec8e = t288;
    *(uint8_t*)0x7fff001fec8d = t289;
    *(uint8_t*)0x7fff001fec8c = t290;
    *(uint8_t*)0x7fff001fec8b = t291;
    *(uint8_t*)0x7fff001fec8a = t292;
    *(uint8_t*)0x7fff001fec89 = t293;
    *(uint64_t*)0x7fff001fec88 = v5826;

    // 0x142443ba7: and eax, r10d
    *(bytes<0>*)<sym> = t294;

    // 0x142443baa: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = t295;
    *(uint8_t*)0x7fff001fed22 = t296;
    *(uint8_t*)0x7fff001fed21 = t297;
    *(uint32_t*)0x7fff001fed20 = v5849;

    // 0x142443bb7: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t298;
    *(uint8_t*)0x7fff001fec96 = t299;
    *(uint8_t*)0x7fff001fec95 = t300;
    *(uint8_t*)0x7fff001fec94 = t301;
    *(uint8_t*)0x7fff001fec93 = t302;
    *(uint8_t*)0x7fff001fec92 = t303;
    *(uint8_t*)0x7fff001fec91 = t304;
    *(uint64_t*)0x7fff001fec90 = v5866;

    // 0x142443bbe: mov r8d, eax
    *(bytes<0>*)<sym> = t305;

    // 0x142443bc1: and r8d, 0x384b94d
    *(bytes<0>*)<sym> = t306;

    // 0x142443bcb: cmp r14d, ebx
    *(bytes<0>*)<sym> = t307;

    // 0x142443bd4: cmp esi, r14d
    *(bytes<0>*)<sym> = t308;

    // 0x142443bda: lea r12d, [r11 + rdx]
    *(bytes<0>*)<sym> = t309;

    // 0x142443be4: lea eax, [r12 + r15]
    *(bytes<0>*)<sym> = t310;

    // 0x142443beb: sub eax, r8d
    *(bytes<0>*)<sym> = t311;

    // 0x142443bee: sub eax, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x142443bf9: and r14d, r10d
    *(bytes<0>*)<sym> = t313;

    // 0x142443bfc: and edx, r10d
    *(bytes<0>*)<sym> = t314;

    // 0x142443c09: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t315;
    *(uint8_t*)0x7fff001fec7e = t316;
    *(uint8_t*)0x7fff001fec7d = t317;
    *(uint8_t*)0x7fff001fec7c = t318;
    *(uint8_t*)0x7fff001fec7b = t319;
    *(uint8_t*)0x7fff001fec7a = t320;
    *(uint8_t*)0x7fff001fec79 = t321;
    *(uint64_t*)0x7fff001fec78 = v5991;

    // 0x142443c17: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t322;
    *(uint8_t*)0x7fff001fec86 = t323;
    *(uint8_t*)0x7fff001fec85 = t324;
    *(uint8_t*)0x7fff001fec84 = t325;
    *(uint8_t*)0x7fff001fec83 = t326;
    *(uint8_t*)0x7fff001fec82 = t327;
    *(uint8_t*)0x7fff001fec81 = t328;
    *(uint64_t*)0x7fff001fec80 = v6013;

    // 0x142443c1e: mov ecx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x142443c23: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t330;

    // 0x142443c31: cmp r14d, r15d
    *(bytes<0>*)<sym> = t331;

    // 0x142443c3b: cmp edx, r14d
    *(bytes<0>*)<sym> = t332;

    // 0x142443c41: add r8d, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x142443c59: movzx eax, r15b
    *(bytes<0>*)<sym> = t334;
    *(bytes<0>*)<sym> = t335;

    // 0x142443c71: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t336;
    *(uint8_t*)0x7fff001fecce = t337;
    *(uint8_t*)0x7fff001feccd = t338;
    *(uint8_t*)0x7fff001feccc = t339;
    *(uint8_t*)0x7fff001feccb = t340;
    *(uint8_t*)0x7fff001fecca = t341;
    *(uint8_t*)0x7fff001fecc9 = t342;
    *(uint64_t*)0x7fff001fecc8 = v6161;

    // 0x142443cd7: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v6272;

    // 0x142443d6c: mov qword ptr [rbp - 0x1c8], r10
    *(uint64_t*)0x7fff001fec68 = v6448;

    // 0x142443d8d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x19b7be5cee82963f;

    // 0x142443dd6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4bacd5c7f15376c6;

    // 0x142443dde: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142443e24: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc7d7c8069cf703c0;

    // 0x142443e2b: mov dword ptr [rbp - 0x104], edi
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x142443e6b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6740;

    // 0x142443e7d: mov qword ptr [rbp - 0x190], r10
    *(uint64_t*)0x7fff001feca0 = v6771;

    // 0x142443e89: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6791;

    // 0x142443e97: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6815;

    // 0x142443f2e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdd4f81ea9453cb18;

    // 0x142443f72: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5388e45c9743137;

    // 0x142443fb6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf7d91337a1ae2b07;

    // 0x142443fd2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7184;

    // 0x14244400d: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v7257;

    // 0x14244401d: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7275;

    // 0x1424440ab: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7443;

    // 0x1424440c3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1073e4d549550f78;

    // 0x14244410c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3c3f8b67473d237;

    // 0x142444112: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7568;

    // 0x14244414c: mov dword ptr [r9 + rcx], r14d
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x142444175: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x460ccb2c66833633;

    // 0x14244417e: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14244421a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7870;

    // 0x142444261: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v7969;

    // 0x142444292: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8012;

    // 0x1424442f8: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8142;

    // 0x142444309: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8184;

    // 0x1424443a9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8383;

    // 0x1424443c1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8416;

    // 0x1424443e2: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v8446;

    // 0x1424443fa: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t343;
    *(uint8_t*)0x7fff001fecde = t344;
    *(uint8_t*)0x7fff001fecdd = t345;
    *(uint8_t*)0x7fff001fecdc = t346;
    *(uint8_t*)0x7fff001fecdb = t347;
    *(uint8_t*)0x7fff001fecda = t348;
    *(uint8_t*)0x7fff001fecd9 = t349;
    *(uint64_t*)0x7fff001fecd8 = v8479;

    // 0x142444465: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8580;

    // 0x14244447b: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8618;

    // 0x1424444a4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8679;

    // 0x1424444b8: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8706;

    // 0x142444515: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x46;
    *(uint64_t*)0x7fff001ff008 = v8813;

    // 0x142444526: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8828;

    // 0x142444537: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8849;

    // 0x14244457f: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v8377;

    // 0x1424445f8: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9068;

    // 0x142444607: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9097;

    // 0x142444694: mov eax, r10d
    *(bytes<0>*)<sym> = t350;

    // 0x14244469e: and eax, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x1424446a0: lea r13d, [r10 + rcx]
    *(bytes<0>*)<sym> = t352;

    // 0x1424446a4: add eax, eax
    *(bytes<0>*)<sym> = t353;

    // 0x1424446a9: sub r13d, eax
    *(bytes<0>*)<sym> = t354;

    // 0x1424446b3: and esi, dword ptr [rbp - 0x1a0]
    *(bytes<0>*)<sym> = t355;

    // 0x1424446bc: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t356;
    *(uint8_t*)0x7fff001fedc6 = t357;
    *(uint8_t*)0x7fff001fedc5 = t358;
    *(uint8_t*)0x7fff001fedc4 = t359;
    *(uint8_t*)0x7fff001fedc3 = t360;
    *(uint8_t*)0x7fff001fedc2 = t361;
    *(uint8_t*)0x7fff001fedc1 = t362;
    *(uint64_t*)0x7fff001fedc0 = v9318;

    // 0x1424446e3: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v9355;

    // 0x1424446ea: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v9370;

    // 0x1424446fa: and ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x1424446fc: and r13d, eax
    *(bytes<0>*)<sym> = t364;

    // 0x142444713: add r15d, edx
    *(bytes<0>*)<sym> = t365;

    // 0x142444718: cmp dword ptr [rbp - 0x10c], ecx
    *(bytes<0>*)<sym> = t366;

    // 0x142444724: cmp r13d, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x14244472a: add r15d, edi
    *(bytes<0>*)<sym> = t368;

    // 0x142444730: and ebx, r11d
    *(bytes<0>*)<sym> = t369;

    // 0x142444733: sub r15d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x142444736: sub r15d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x142444739: and r11d, r15d
    *(bytes<0>*)<sym> = t372;

    // 0x14244474a: and r10d, dword ptr [rbp - 0x1b0]
    *(bytes<0>*)<sym> = t373;

    // 0x142444755: cmp dword ptr [rbp - 0x110], ebx
    *(bytes<0>*)<sym> = t374;

    // 0x14244475f: add edx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x142444761: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t376;

    // 0x142444770: cmp r11d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x142444781: mov qword ptr [r11], r15
    *(uint64_t*)0x7fff001fee40 = v9610;

    // 0x14244478b: mov qword ptr [r11 + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v9623;

    // 0x142444796: mov qword ptr [r11 + 0x30], rdx
    *(uint64_t*)0x7fff001fee70 = v9636;

    // 0x1424447a1: mov qword ptr [r11 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v9649;

    // 0x1424447ac: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
    *(uint64_t*)0x7fff001fee90 = v9662;

    // 0x1424447b7: mov qword ptr [r11 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v9675;

    // 0x1424447c2: mov qword ptr [r11 + 0xd8], rdx
    *(uint64_t*)0x7fff001fef18 = v9688;

    // 0x1424447c9: mov qword ptr [r11 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v8962;

    // 0x1424447d4: mov qword ptr [r11 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v9712;

    // 0x1424447df: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
    *(uint64_t*)0x7fff001fef40 = v9725;

    // 0x1424447e9: mov qword ptr [r11 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
    *(uint64_t*)0x7fff001fef60 = v9255;

    // 0x1424447f3: add esi, eax
    *(bytes<0>*)<sym> = t406;

    // 0x1424447f5: neg esi
    *(bytes<0>*)<sym> = t407;

    // 0x1424447f7: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t408;

    // 0x14244481f: movzx eax, cl
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x142444905: mov qword ptr [r12 + 0x158], r9
    *(uint64_t*)0x7fff001fef98 = v10109;

    // 0x142444995: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10284;

    // 0x14244499d: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v10276;

    // 0x1424449f6: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v10398;

    // 0x142444a81: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10539;

    // 0x1404625cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1404625d3;

    // 0x140004610: push r15
    *(uint8_t*)0x7fff001feff7 = t411;
    *(uint8_t*)0x7fff001feff6 = t412;
    *(uint8_t*)0x7fff001feff5 = t413;
    *(uint8_t*)0x7fff001feff4 = t414;
    *(uint8_t*)0x7fff001feff3 = t415;
    *(uint8_t*)0x7fff001feff2 = t416;
    *(uint8_t*)0x7fff001feff1 = t417;
    *(uint64_t*)0x7fff001feff0 = v10830;

    // 0x140004612: push r14
    *(uint8_t*)0x7fff001fefef = t418;
    *(uint8_t*)0x7fff001fefee = t419;
    *(uint8_t*)0x7fff001fefed = t420;
    *(uint8_t*)0x7fff001fefec = t421;
    *(uint8_t*)0x7fff001fefeb = t422;
    *(uint8_t*)0x7fff001fefea = t423;
    *(uint8_t*)0x7fff001fefe9 = t424;
    *(uint64_t*)0x7fff001fefe8 = v10806;

    // 0x140004614: push r13
    *(uint8_t*)0x7fff001fefe7 = t425;
    *(uint8_t*)0x7fff001fefe6 = t426;
    *(uint8_t*)0x7fff001fefe5 = t427;
    *(uint8_t*)0x7fff001fefe4 = t428;
    *(uint8_t*)0x7fff001fefe3 = t429;
    *(uint8_t*)0x7fff001fefe2 = t430;
    *(uint8_t*)0x7fff001fefe1 = t431;
    *(uint64_t*)0x7fff001fefe0 = v10828;

    // 0x140004616: push r12
    *(uint64_t*)0x7fff001fefd8 = v10804;

    // 0x140004618: push rsi
    *(uint8_t*)0x7fff001fefd7 = t432;
    *(uint8_t*)0x7fff001fefd6 = t433;
    *(uint8_t*)0x7fff001fefd5 = t434;
    *(uint8_t*)0x7fff001fefd4 = t435;
    *(uint8_t*)0x7fff001fefd3 = t436;
    *(uint8_t*)0x7fff001fefd2 = t437;
    *(uint8_t*)0x7fff001fefd1 = t438;
    *(uint64_t*)0x7fff001fefd0 = v10814;

    // 0x140004619: push rdi
    *(uint64_t*)0x7fff001fefc8 = v10846;

    // 0x14000461a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t439;
    *(uint8_t*)0x7fff001fefc6 = t440;
    *(uint8_t*)0x7fff001fefc5 = t441;
    *(uint8_t*)0x7fff001fefc4 = t442;
    *(uint8_t*)0x7fff001fefc3 = t443;
    *(uint8_t*)0x7fff001fefc2 = t444;
    *(uint8_t*)0x7fff001fefc1 = t445;
    *(uint64_t*)0x7fff001fefc0 = v10836;

    // 0x14000461b: push rbx
    *(uint8_t*)0x7fff001fefbf = t446;
    *(uint8_t*)0x7fff001fefbe = t447;
    *(uint8_t*)0x7fff001fefbd = t448;
    *(uint8_t*)0x7fff001fefbc = t449;
    *(uint8_t*)0x7fff001fefbb = t450;
    *(uint8_t*)0x7fff001fefba = t451;
    *(uint8_t*)0x7fff001fefb9 = t452;
    *(uint64_t*)0x7fff001fefb8 = v10844;

    // 0x140004620: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404625db: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1404625e0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10794;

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
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v10800;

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
    *(uint64_t*)0x7fff001fee88 = v11006;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
    *(uint64_t*)0x7fff001fee90 = v11012;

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
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
    *(uint64_t*)0x7fff001feec8 = v11003;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10984;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11227;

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
    *(uint64_t*)0x7fff001fee30 = v11241;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11275;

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
    *(uint64_t*)0x7fff001fee28 = v11288;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v10994;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v11350;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v10824;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x8;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11366;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t481;
    *(uint8_t*)0x7fff001fef3e = t482;
    *(uint8_t*)0x7fff001fef3d = t483;
    *(uint8_t*)0x7fff001fef3c = t484;
    *(uint8_t*)0x7fff001fef3b = t485;
    *(uint8_t*)0x7fff001fef3a = t486;
    *(uint8_t*)0x7fff001fef39 = t487;
    *(uint64_t*)0x7fff001fef38 = v11009;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t488;
    *(uint8_t*)0x7fff001fef46 = t489;
    *(uint8_t*)0x7fff001fef45 = t490;
    *(uint8_t*)0x7fff001fef44 = t491;
    *(uint8_t*)0x7fff001fef43 = t492;
    *(uint8_t*)0x7fff001fef42 = t493;
    *(uint8_t*)0x7fff001fef41 = t494;
    *(uint64_t*)0x7fff001fef40 = v11015;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10832;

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
    *(uint8_t*)0x7fff001fef67 = t495;
    *(uint8_t*)0x7fff001fef66 = t496;
    *(uint8_t*)0x7fff001fef65 = t497;
    *(uint8_t*)0x7fff001fef64 = t498;
    *(uint8_t*)0x7fff001fef63 = t499;
    *(uint8_t*)0x7fff001fef62 = t500;
    *(uint8_t*)0x7fff001fef61 = t501;
    *(uint64_t*)0x7fff001fef60 = v10997;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10838;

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
    *(uint8_t*)0x7fff001fef97 = t502;
    *(uint8_t*)0x7fff001fef96 = t503;
    *(uint8_t*)0x7fff001fef95 = t504;
    *(uint8_t*)0x7fff001fef94 = t505;
    *(uint8_t*)0x7fff001fef93 = t506;
    *(uint8_t*)0x7fff001fef92 = t507;
    *(uint8_t*)0x7fff001fef91 = t508;
    *(uint64_t*)0x7fff001fef90 = v11363;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11000;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10850;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404625ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11637;

    // 0x141f14391: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xea;
    *(uint8_t*)0x7fff001fee46 = 0x39;
    *(uint8_t*)0x7fff001fee45 = 0xc8;
    *(uint8_t*)0x7fff001fee44 = 0xf;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0x8f;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v11670;

    // 0x141f143a2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x1e;
    *(uint8_t*)0x7fff001fefde = 0x3f;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0x46;
    *(uint8_t*)0x7fff001fefdb = 0x7b;
    *(uint8_t*)0x7fff001fefda = 0x87;
    *(uint8_t*)0x7fff001fefd9 = 0x93;
    *(uint64_t*)0x7fff001fefd8 = v11691;

    // 0x142a21657: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v10997;

    // 0x142a21666: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0xea;
    *(uint8_t*)0x7fff001fea3e = 0x39;
    *(uint8_t*)0x7fff001fea3d = 0xc8;
    *(uint8_t*)0x7fff001fea3c = 0xf;
    *(uint8_t*)0x7fff001fea3b = 0x74;
    *(uint8_t*)0x7fff001fea3a = 0x8f;
    *(uint8_t*)0x7fff001fea39 = 0xfb;
    *(uint64_t*)0x7fff001fea38 = v11752;

    // 0x142a21672: mov qword ptr [rbp - 0x4a8], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x60;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x4;
    *(uint64_t*)0x7fff001fe988 = v11765;

    // 0x142a21681: mov qword ptr [rbp - 0x548], rax
    *(uint8_t*)0x7fff001fe8ef = t509;
    *(uint8_t*)0x7fff001fe8ee = t510;
    *(uint8_t*)0x7fff001fe8ed = t511;
    *(uint8_t*)0x7fff001fe8ec = t512;
    *(uint8_t*)0x7fff001fe8eb = t513;
    *(uint8_t*)0x7fff001fe8ea = t514;
    *(uint8_t*)0x7fff001fe8e9 = t515;
    *(uint64_t*)0x7fff001fe8e8 = v11778;

    // 0x142a21698: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint8_t*)0x7fff001feb8b = 0x40;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x3d;
    *(uint64_t*)0x7fff001feb88 = v11793;

    // 0x142a216c0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe945131e58ba750c;

    // 0x142a216d6: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v11791;

    // 0x142a216e0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11855;

    // 0x142a21703: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11836;

    // 0x142a21718: mov qword ptr [rbp - 0x540], rax
    *(uint8_t*)0x7fff001fe8f7 = t516;
    *(uint8_t*)0x7fff001fe8f6 = t517;
    *(uint8_t*)0x7fff001fe8f5 = t518;
    *(uint8_t*)0x7fff001fe8f4 = t519;
    *(uint8_t*)0x7fff001fe8f3 = t520;
    *(uint8_t*)0x7fff001fe8f2 = t521;
    *(uint8_t*)0x7fff001fe8f1 = t522;
    *(uint64_t*)0x7fff001fe8f0 = v11927;

    // 0x142a2171f: movzx eax, word ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x142a21728: mov qword ptr [rbp - 0x550], rax
    *(uint8_t*)0x7fff001fe8e7 = t525;
    *(uint8_t*)0x7fff001fe8e6 = t526;
    *(uint8_t*)0x7fff001fe8e5 = t527;
    *(uint8_t*)0x7fff001fe8e4 = t528;
    *(uint8_t*)0x7fff001fe8e3 = t529;
    *(uint8_t*)0x7fff001fe8e2 = t530;
    *(uint8_t*)0x7fff001fe8e1 = t501;
    *(uint64_t*)0x7fff001fe8e0 = v11942;

    // 0x142a21737: mov qword ptr [rbp - 0x4b8], rax
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v11955;

    // 0x142a21746: mov qword ptr [rbp - 0x4b0], rax
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v11968;

    // 0x142a21755: mov qword ptr [rbp - 0x4d8], rax
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v11981;

    // 0x142a21764: mov qword ptr [rbp - 0x4d0], rax
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v11994;

    // 0x142a21770: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v12007;

    // 0x142a217a1: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x8;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11894;

    // 0x142a217a8: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x8;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x5;
    *(uint32_t*)0x0 = 0x80005;

    // 0x142a2181c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x8;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12062;

    // 0x142a21855: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x5d;
    *(uint8_t*)0x7fff001fecc6 = 0xfb;
    *(uint8_t*)0x7fff001fecc5 = 0xca;
    *(uint8_t*)0x7fff001fecc4 = 0x9a;
    *(uint8_t*)0x7fff001fecc3 = 0x8e;
    *(uint8_t*)0x7fff001fecc2 = 0x13;
    *(uint8_t*)0x7fff001fecc1 = 0x42;
    *(uint64_t*)0x7fff001fecc0 = v12175;

    // 0x142a2187d: mov qword ptr [rbp - 0x558], rcx
    *(uint8_t*)0x7fff001fe8df = 0x37;
    *(uint8_t*)0x7fff001fe8de = 0x9b;
    *(uint8_t*)0x7fff001fe8dd = 0xff;
    *(uint8_t*)0x7fff001fe8dc = 0xdd;
    *(uint8_t*)0x7fff001fe8db = 0x9a;
    *(uint8_t*)0x7fff001fe8da = 0x99;
    *(uint8_t*)0x7fff001fe8d9 = 0x20;
    *(uint64_t*)0x7fff001fe8d8 = v12286;

    // 0x142a21891: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0xff;
    *(uint8_t*)0x7fff001febb6 = 0xff;
    *(uint8_t*)0x7fff001febb5 = 0xff;
    *(uint8_t*)0x7fff001febb4 = 0xfe;
    *(uint8_t*)0x7fff001febb3 = 0xbf;
    *(uint8_t*)0x7fff001febb2 = 0xcd;
    *(uint8_t*)0x7fff001febb1 = 0x48;
    *(uint64_t*)0x7fff001febb0 = v12307;

    // 0x142a21898: add qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xfe;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0xcd;
    *(uint8_t*)0x7fff001fedd9 = 0x48;
    *(uint64_t*)0x7fff001fedd8 = v12307;

    // 0x142a218a9: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0xb;
    *(uint8_t*)0x7fff001fea66 = 0xad;
    *(uint8_t*)0x7fff001fea65 = 0x95;
    *(uint8_t*)0x7fff001fea64 = 0x85;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x6e;
    *(uint8_t*)0x7fff001fea61 = 0x61;
    *(uint64_t*)0x7fff001fea60 = v12345;

    // 0x142a218bd: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0xff;
    *(uint8_t*)0x7fff001fea6e = 0xff;
    *(uint8_t*)0x7fff001fea6d = 0xff;
    *(uint8_t*)0x7fff001fea6c = 0xff;
    *(uint8_t*)0x7fff001fea6b = 0xff;
    *(uint8_t*)0x7fff001fea6a = 0xff;
    *(uint8_t*)0x7fff001fea69 = 0xfd;
    *(uint64_t*)0x7fff001fea68 = v12365;

    // 0x142a218c7: mov qword ptr [rbp - 0x560], r15
    *(uint8_t*)0x7fff001fe8d7 = 0xff;
    *(uint8_t*)0x7fff001fe8d6 = 0xff;
    *(uint8_t*)0x7fff001fe8d5 = 0xff;
    *(uint8_t*)0x7fff001fe8d4 = 0xff;
    *(uint8_t*)0x7fff001fe8d3 = 0xff;
    *(uint8_t*)0x7fff001fe8d2 = 0xff;
    *(uint8_t*)0x7fff001fe8d1 = 0xfd;
    *(uint64_t*)0x7fff001fe8d0 = v12384;

    // 0x142a218e2: mov qword ptr [rbp - 0x5a0], rdx
    *(uint8_t*)0x7fff001fe897 = 0xab;
    *(uint8_t*)0x7fff001fe896 = 0xeb;
    *(uint8_t*)0x7fff001fe895 = 0x3f;
    *(uint8_t*)0x7fff001fe894 = 0x49;
    *(uint8_t*)0x7fff001fe893 = 0xb3;
    *(uint8_t*)0x7fff001fe892 = 0x4d;
    *(uint8_t*)0x7fff001fe891 = 0x72;
    *(uint64_t*)0x7fff001fe890 = v12407;

    // 0x142a218ec: mov qword ptr [rbp - 0x598], r14
    *(uint8_t*)0x7fff001fe89f = 0xab;
    *(uint8_t*)0x7fff001fe89e = 0xeb;
    *(uint8_t*)0x7fff001fe89d = 0x3f;
    *(uint8_t*)0x7fff001fe89c = 0x49;
    *(uint8_t*)0x7fff001fe89b = 0xb3;
    *(uint8_t*)0x7fff001fe89a = 0x4d;
    *(uint8_t*)0x7fff001fe899 = 0x72;
    *(uint64_t*)0x7fff001fe898 = v12426;

    // 0x142a218f6: mov qword ptr [rbp - 0x5a8], rbx
    *(uint8_t*)0x7fff001fe88f = 0xab;
    *(uint8_t*)0x7fff001fe88e = 0xeb;
    *(uint8_t*)0x7fff001fe88d = 0x3f;
    *(uint8_t*)0x7fff001fe88c = 0x49;
    *(uint8_t*)0x7fff001fe88b = 0xb3;
    *(uint8_t*)0x7fff001fe88a = 0x4d;
    *(uint8_t*)0x7fff001fe889 = 0x72;
    *(uint64_t*)0x7fff001fe888 = v12445;

    // 0x142a2190d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12468;

    // 0x142a2191e: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x1e;
    *(uint8_t*)0x7fff001fedae = 0x3f;
    *(uint8_t*)0x7fff001fedad = 0xdd;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0x7b;
    *(uint8_t*)0x7fff001fedaa = 0x87;
    *(uint8_t*)0x7fff001feda9 = 0x93;
    *(uint64_t*)0x7fff001feda8 = v11806;

    // 0x142a21925: mov qword ptr [rbp - 0x590], rdx
    *(uint8_t*)0x7fff001fe8a7 = 0xab;
    *(uint8_t*)0x7fff001fe8a6 = 0xeb;
    *(uint8_t*)0x7fff001fe8a5 = 0xbf;
    *(uint8_t*)0x7fff001fe8a4 = 0x48;
    *(uint8_t*)0x7fff001fe8a3 = 0xb3;
    *(uint8_t*)0x7fff001fe8a2 = 0x6d;
    *(uint8_t*)0x7fff001fe8a1 = 0x70;
    *(uint64_t*)0x7fff001fe8a0 = v12491;

    // 0x142a2193c: mov qword ptr [rbp - 0x588], rcx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0xe;
    *(uint64_t*)0x7fff001fe8a8 = v12522;

    // 0x142a21992: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v12630;

    // 0x142a219ff: cmp ax, 1
    *(bytes<0>*)<sym> = 0xffff;

    // 0x142a21a06: cmp dx, ax
    *(bytes<0>*)<sym> = 0x60;

    // 0x142a21a3f: mov qword ptr [rbp - 0x410], r12
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x7f;
    *(uint8_t*)0x7fff001fea24 = 0xff;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x1f;
    *(uint8_t*)0x7fff001fea21 = 0xee;
    *(uint64_t*)0x7fff001fea20 = v11633;

    // 0x142a21b22: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13155;

    // 0x142a21b66: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13235;

    // 0x142a21b8f: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v13177;

    // 0x142a21bf3: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v13405;

    // 0x142a21c08: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v13420;

    // 0x142a21c1d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13451;

    // 0x142a21c2f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x8;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x5;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13471;

    // 0x142a21cbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6661d3df9209e9bf;

    // 0x142a21d41: mov qword ptr [rbp - 0x298], rdi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v13644;

    // 0x142a21def: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf855c6534b3498b;

    // 0x142a21e2e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1bdc9353a7ccba73;

    // 0x142a21e3f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14080;

    // 0x142a21e8f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v14177;

    // 0x142a21eae: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v14217;

    // 0x142a21fb2: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14505;

    // 0x142a2202c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xec014b014429b066;

    // 0x142a2206c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5cbffc4391fcb570;

    // 0x142a220a9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcde85b0cda0c4f69;

    // 0x142a22152: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x934d98109a14df3e;

    // 0x142a2215a: mov dword ptr [rbp - 0x428], edx
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint8_t*)0x7fff001fea08 = 0x0;
    *(uint32_t*)0x7fff001fea08 = 0x0;

    // 0x142a2218f: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = 0xb1;
    *(uint8_t*)0x7fff001fead6 = 0x34;
    *(uint8_t*)0x7fff001fead5 = 0x62;
    *(uint8_t*)0x7fff001fead4 = 0xf;
    *(uint8_t*)0x7fff001fead3 = 0x61;
    *(uint8_t*)0x7fff001fead2 = 0x74;
    *(uint8_t*)0x7fff001fead1 = 0xcd;
    *(uint64_t*)0x7fff001fead0 = v14971;

    // 0x142a221a2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6f43fb6aaa892ffe;

    // 0x142a221ab: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v15087;

    // 0x142a221ee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf519aab1bae88ccb;

    // 0x142a221f9: mov dword ptr [rbp - 0x424], eax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint32_t*)0x7fff001fea0c = 0x0;

    // 0x142a22202: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15188;

    // 0x142a222c0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15399;

    // 0x142a222d6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4171e116197f5490;

    // 0x142a22318: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc7994681a25668ea;

    // 0x142a22358: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2e90f7bc8ae75c98;

    // 0x142a2236a: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15595;

    // 0x142a2238e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v15628;

    // 0x142a2241a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf7405a8ba2bbf2e9;

    // 0x142a22423: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15804;

    // 0x142a22465: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x67e42fb88830ee0f;

    // 0x142a224a1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xff6a7f8ce60bc6d;

    // 0x142a224af: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v15966;

    // 0x142a224b9: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v15984;

    // 0x142a224ce: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v16011;

    // 0x142a22606: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0x4f;
    *(uint8_t*)0x7fff001fea36 = 0x8e;
    *(uint8_t*)0x7fff001fea35 = 0xb;
    *(uint8_t*)0x7fff001fea34 = 0x4d;
    *(uint8_t*)0x7fff001fea33 = 0xe;
    *(uint8_t*)0x7fff001fea32 = 0xf6;
    *(uint8_t*)0x7fff001fea31 = 0x5f;
    *(uint64_t*)0x7fff001fea30 = v16359;

    // 0x142a22620: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xf8;
    *(uint64_t*)0x7fff001fec88 = v16389;

    // 0x142a2265c: mov qword ptr [rbp - 0x568], rax
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v16463;

    // 0x142a2267f: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22687: mov byte ptr [rbp - 0x13], al
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x142a2268a: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a226a0: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v16574;

    // 0x142a226cf: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a226d6: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a226e4: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22701: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v16725;

    // 0x142a22738: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16789;

    // 0x142a22772: mov byte ptr [rbp - 0x3b], al
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x142a22775: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2277b: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22791: mov qword ptr [rbp - 0x4c8], r10
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v16929;

    // 0x142a227c0: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a227c7: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a227d5: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a227f2: mov qword ptr [rbp - 0x4c0], rdx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v17080;

    // 0x142a22819: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v17126;

    // 0x142a22837: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16416;

    // 0x142a22841: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16438;

    // 0x142a22848: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22850: mov byte ptr [rbp - 0x35], al
    *(uint8_t*)0x7fff001fedfb = 0x0;

    // 0x142a22853: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22869: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v17275;

    // 0x142a22896: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a228a8: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a228c2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a228db: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v17445;

    // 0x142a22913: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v17499;

    // 0x142a2294f: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x142a22968: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142a22974: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22981: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22997: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17676;

    // 0x142a229bc: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142a229cf: mov dword ptr [rbp - 0x270], eax
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x142a229e3: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a229ea: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a229f6: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22a11: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17874;

    // 0x142a22a8a: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v17957;

    // 0x142a22a9d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xda2d732490dfb33f;

    // 0x142a22aa3: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v18049;

    // 0x142a22ae5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb1f7b9f4393d35cf;

    // 0x142a22aeb: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v18137;

    // 0x142a22af9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18152;

    // 0x142a22b0e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18181;

    // 0x142a22b1e: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v18208;

    // 0x142a22b2d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17593;

    // 0x142a22b35: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v18255;

    // 0x142a22b3f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17497;

    // 0x142a22b4a: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17564;

    // 0x142a22b52: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18306;

    // 0x142a22b5c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17485;

    // 0x142a22b64: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22b70: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22b82: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v18392;

    // 0x142a22ba8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18446;

    // 0x142a22bbd: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18475;

    // 0x142a22bcb: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22bd5: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22be2: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22bfe: mov byte ptr [rbp - 0x11], bl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x142a22c12: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x142a22c2d: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142a22c52: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v18700;

    // 0x142a22c60: mov qword ptr [rbp - 0x580], rax
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v18724;

    // 0x142a22c6f: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142a22c7e: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x142a22c8a: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22c96: mov byte ptr [rbp - 0x2e], al
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x142a22c99: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22caf: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v18852;

    // 0x142a22cd1: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142a22ce4: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142a22cf1: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d02: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d0c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d26: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19052;

    // 0x142a22d55: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v19118;

    // 0x142a22d87: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22d91: mov byte ptr [rbp - 0x32], al
    *(uint8_t*)0x7fff001fedfe = 0x0;

    // 0x142a22d94: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22dab: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v19254;

    // 0x142a22dd9: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ddf: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ded: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22e0b: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v19409;

    // 0x142a22e37: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v19471;

    // 0x142a22e66: mov byte ptr [rbp - 0x2f], al
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x142a22e69: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22e70: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22e85: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v19602;

    // 0x142a22ead: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ebf: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ec9: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ee5: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19768;

    // 0x142a22f61: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22f67: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v19930;

    // 0x142a22fa9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22faf: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v20018;

    // 0x142a22fee: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a22ff4: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v20104;

    // 0x142a23037: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd62cf6e023619c9a;

    // 0x142a2303d: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v20190;

    // 0x142a2304b: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v20205;

    // 0x142a23063: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v20236;

    // 0x142a23073: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v20263;

    // 0x142a23088: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18637;

    // 0x142a23097: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v20328;

    // 0x142a230a1: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18666;

    // 0x142a230b0: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a230b7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a230c8: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v20412;

    // 0x142a230e4: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v20449;

    // 0x142a230f6: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v20476;

    // 0x142a2310b: cmp r9b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23112: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2311e: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23134: mov byte ptr [rbp - 0x12], cl
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x142a2315a: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v20660;

    // 0x142a23167: mov qword ptr [rbp - 0x538], rax
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v20675;

    // 0x142a2316e: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23176: mov byte ptr [rbp - 0x3a], cl
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x142a23179: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2317f: mov qword ptr [rbp - 0x570], r9
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v20723;

    // 0x142a231a3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20770;

    // 0x142a231b0: mov dword ptr [rbp - 0x420], esi
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint8_t*)0x7fff001fea10 = 0x0;
    *(uint32_t*)0x7fff001fea10 = 0x0;

    // 0x142a231d2: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a231d8: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a231e3: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23201: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20929;

    // 0x142a2320b: mov dword ptr [rbp - 0x41c], eax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint32_t*)0x7fff001fea14 = 0x0;

    // 0x142a23235: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v21000;

    // 0x142a23260: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23268: mov byte ptr [rbp - 0x34], dl
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x142a2326b: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2327d: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v21129;

    // 0x142a232a1: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a232b2: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a232ba: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a232d2: mov qword ptr [rbp - 0x4a0], rax
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v21293;

    // 0x142a232fc: mov qword ptr [rbp - 0x520], rcx
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v21343;

    // 0x142a2333a: mov byte ptr [rbp - 0x2b], r9b
    *(uint8_t*)0x7fff001fee05 = 0x0;

    // 0x142a2333e: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23345: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23358: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v21491;

    // 0x142a23381: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23387: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23392: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a233a9: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v21642;

    // 0x142a233e5: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v21725;

    // 0x142a233ec: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a233f1: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2340d: mov qword ptr [rbp - 0x358], rsi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v21792;

    // 0x142a2342b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2343e: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23446: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23464: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v21940;

    // 0x142a234a1: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v22006;

    // 0x142a234c7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22050;

    // 0x142a234d9: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22072;

    // 0x142a234f1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22109;

    // 0x142a23509: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22140;

    // 0x142a23517: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23522: mov byte ptr [rbp - 0x2c], bl
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x142a23525: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23539: mov qword ptr [rbp - 0x478], rdi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v22225;

    // 0x142a23563: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22285;

    // 0x142a23575: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22314;

    // 0x142a23585: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2358d: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23595: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a235ac: mov qword ptr [rbp - 0x470], rax
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v22431;

    // 0x142a235e2: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v22495;

    // 0x142a23610: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2361e: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23632: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v22626;

    // 0x142a23662: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2366b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23676: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2368d: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v22792;

    // 0x142a236cb: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v22860;

    // 0x142a23709: mov byte ptr [rbp - 0x2d], dil
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x142a2370d: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23714: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23728: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v23002;

    // 0x142a23756: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2375b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23767: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2377e: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v23153;

    // 0x142a237ed: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0xbd;
    *(uint8_t*)0x7fff001fec9e = 0x7a;
    *(uint8_t*)0x7fff001fec9d = 0xf6;
    *(uint8_t*)0x7fff001fec9c = 0x92;
    *(uint8_t*)0x7fff001fec9b = 0x9b;
    *(uint8_t*)0x7fff001fec9a = 0xc3;
    *(uint8_t*)0x7fff001fec99 = 0x16;
    *(uint64_t*)0x7fff001fec98 = v23278;

    // 0x142a2380a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23810: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v23328;

    // 0x142a23832: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v23363;

    // 0x142a23855: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2385c: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2386d: mov qword ptr [rbp - 0x310], r9
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v23465;

    // 0x142a23897: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2389e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a238ab: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a238c0: mov byte ptr [rbp - 0x2e0], r9b
    *(uint8_t*)0x7fff001feb50 = 0x0;

    // 0x142a238f2: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v23693;

    // 0x142a238ff: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v23717;

    // 0x142a2391b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23925: mov byte ptr [rbp - 0x31], r9b
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x142a23929: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2393f: mov qword ptr [rbp - 0x498], r9
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v23820;

    // 0x142a2396a: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23970: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a2397e: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23998: mov qword ptr [rbp - 0x490], rcx
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v23971;

    // 0x142a239cd: mov qword ptr [rbp - 0x440], rdx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v24039;

    // 0x142a239f8: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a07: mov byte ptr [rbp - 0x36], sil
    *(uint8_t*)0x7fff001fedfa = 0x0;

    // 0x142a23a0b: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a23a1e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v24177;
```
