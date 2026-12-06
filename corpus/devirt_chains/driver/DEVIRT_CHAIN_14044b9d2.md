# Devirtualized pseudocode — chain driver_14044b9d2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044b9d2` |
| seed | `0x9e986ffb210e7ff2` |
| insns_emulated | `3830` |
| expected_insns | `1118` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f94ed83b95b6644` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1106 |
| raw mem_writes | 6509 |
| stmts after lifting | 2509 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 682 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x6f94ed83b95b51fe
   rcx = 0x0
   rdx = 0x0
   r12 = 0xffffffffffff
   r13 = 0xf4564d1da27e4ac2
   rsp = 0x7fff001fef58
   rip = 0x6f94ed83b95b6646
```

## CSE common sub-expressions

```
    t1 = (v2994 ^ v2992)
    t2 = (v2996 * v2992)
    t3 = (v3007 >> 0x3c)
    t4 = (v3016 >> 0x20)
    t5 = (v3018 >> (zext<64>(extract<7:0>(v3009)) & 0x3f))
    t6 = (v3025 ^ v3003)
    t7 = (v3044 * v2992)
    t8 = (v3057 ^ v3055)
    t9 = (v3059 * v3055)
   t10 = (v3070 >> 0x3c)
   t11 = (v3079 >> 0x20)
   t12 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t13 = (v3088 ^ v3066)
   t14 = (v3095 * v3055)
   t15 = (v3051 ^ v3102)
   t16 = (v3128 ^ v3121)
   t17 = concat(0x0, ((v3142 == 0) ? 0x1 : 0x0))
   t18 = (v3159 ^ v3157)
   t19 = (v3172 * v3157)
   t20 = (v3183 >> 0x3c)
   t21 = (v3192 >> 0x20)
   t22 = (v3194 >> (zext<64>(extract<7:0>(v3185)) & 0x3f))
   t23 = (v3201 ^ v3179)
   t24 = (v3208 * v3157)
   t25 = (v3215 ^ v3102)
   t26 = (v3226 ^ v3219)
   t27 = concat(0x0, ((v3240 == 0) ? 0x1 : 0x0))
   t28 = (v3235 | v3137)
   t29 = concat(0x0, ((v3267 == 1) ? 0x1 : 0x0))
   t30 = (v3273 ^ v3271)
   t31 = (v3275 * v3271)
   t32 = (v3286 >> 0x3c)
   t33 = (v3295 >> 0x20)
   t34 = (v3297 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
   t35 = (v3304 ^ v3282)
   t36 = (v3311 * v3271)
   t37 = (v3318 ^ v3102)
   t38 = concat(0x0, ((v3344 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3344 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3363)
   t41 = (v3042 * v3364)
   t42 = (v2975 + v3386)
   t43 = (v3434 - v3807)
   t44 = (v3797 + v3809)
   t45 = (v3827 - v3807)
   t46 = (v3864 - v3874)
   t47 = (v3886 + v3878)
   t48 = (v3896 + v3805)
   t49 = (v3904 + v3874)
   t50 = (v3912 + v3922)
   t51 = (v4065 ^ v4063)
   t52 = (v4067 * v4063)
   t53 = (v4078 >> 0x3c)
   t54 = (v4087 >> 0x20)
   t55 = (v4089 >> (zext<64>(extract<7:0>(v4080)) & 0x3f))
   t56 = (v4096 ^ v4074)
   t57 = (v4126 * v4063)
   t58 = (v4137 ^ v3102)
   t59 = (v4348 + v4188)
   t60 = (v4350 * v3364)
   t61 = (v4679 - v4358)
   t62 = (v4694 + v4686)
   t63 = (v5057 - v4708)
   t64 = (v5187 - v4708)
   t65 = (v5189 - v5067)
   t66 = (v5247 + v5197)
   t67 = (v5421 + v4708)
   t68 = (v5425 - v5423)
   t69 = (v5633 - v4708)
   t70 = (v5635 - v5067)
   t71 = (v5651 - v5448)
   t72 = (v5667 + v5659)
   t73 = (v5423 + v5448)
   t74 = (v5706 - v5698)
   t75 = (v4708 + v4429)
   t76 = (v5716 + v5421)
   t77 = (v5724 + v5448)
   t78 = (v5748 + v5740)
   t79 = (v5794 | v3242)
   t80 = (v5803 | v5796)
   t81 = zext<?>(v5814)
   t82 = zext<?>(v5819)
   t83 = zext<?>(v5827)
   t84 = zext<?>(v5836)
   t85 = zext<?>(v5845)
   t86 = (v5854 >> 0x1c)
   t87 = (v5863 >> 0x1c)
   t88 = zext<?>(v5872)
   t89 = zext<?>(v5900)
   t90 = zext<?>(v5903)
   t91 = zext<?>(v5920)
   t92 = zext<?>(v5923)
   t93 = zext<?>(v5931)
   t94 = zext<?>(v5946)
   t95 = (v5954 >> 0x1d)
   t96 = zext<?>(v5965)
   t97 = zext<?>(v5968)
   t98 = (v5983 >> 0x1d)
   t99 = zext<?>(v5994)
  t100 = zext<?>(v5997)
  t101 = zext<?>(v6005)
  t102 = zext<?>(v6010)
  t103 = concat(0x0, (((~(v6028) & ~(v6032)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0))
  t105 = (v6053 >> 0x3a)
  t106 = (v5956 >> 0x3a)
  t107 = concat(extract<63:8>(v6064), (extract<7:0>(v6064) + extract<7:0>(v6055)))
  t108 = (v6079 >> 0x39)
  t109 = (v6088 >> 0x39)
  t110 = zext<?>(v6097)
  t111 = concat(extract<63:8>(v6064), ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097)))
  t112 = zext<?>(v6113)
  t113 = zext<?>(v6122)
  t114 = zext<?>(v6129)
  t115 = (v6123 << 0x1d)
  t116 = (v6137 | v5947)
  t117 = zext<?>(v6151)
  t118 = zext<?>(v6154)
  t119 = concat(extract<63:8>(v5998), (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6172)
  t121 = concat(extract<63:8>(v6173), ((v6186 == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, ((((~(v6028) & ~(v6032)) == 1) ? 0x1 : 0x0) & ((v6186 == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, (((((~(v6028) & ~(v6032)) == 1) ? 0x1 : 0x0) & ((v6186 == 1) ? 0x1 : 0x0)) | (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, ((((((~(v6028) & ~(v6032)) == 1) ? 0x1 : 0x0) & ((v6186 == 1) ? 0x1 : 0x0)) | (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097))))
  t125 = concat(extract<63:8>(v6155), (((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6239)
  t127 = zext<?>(v6248)
  t128 = concat(extract<63:8>(v6249), ((v6262 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v6155), ((((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0) | ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0))))
  t131 = concat(0x0, (((((((~(v6028) & ~(v6032)) == 1) ? 0x1 : 0x0) & ((v6186 == 1) ? 0x1 : 0x0)) | (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097))) - ((((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0) | ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0)))))
  t132 = zext<?>(v6289)
  t133 = (v6290 << 0x3a)
  t134 = (v6144 & v6299)
  t135 = (v6301 | v6292)
  t136 = (v6315 - v6317)
  t137 = (v6319 * v5880)
  t138 = concat(0x0, (((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6350)
  t140 = (v6351 << 0x1d)
  t141 = (v6361 | v5947)
  t142 = zext<?>(v6377)
  t143 = zext<?>(v6385)
  t144 = zext<?>(v6394)
  t145 = concat(0x1fffff, (((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6412)
  t147 = concat(extract<63:8>(v5947), ((v6426 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) & ((v6426 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) & ((v6426 == 1) ? 0x1 : 0x0)) | (((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) & ((v6426 == 1) ? 0x1 : 0x0)) | (((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097))))
  t151 = concat(0x1fffff, (((~(v6454) & ~(v6458)) == 1) ? 0x1 : 0x0))
  t152 = concat(0x1fffff, ((((~(v6454) & ~(v6458)) == 1) ? 0x1 : 0x0) | ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0))))
  t153 = (v6368 & v6299)
  t154 = concat(0x0, (((((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) & ((v6426 == 1) ? 0x1 : 0x0)) | (((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097))) - ((((~(v6454) & ~(v6458)) == 1) ? 0x1 : 0x0) | ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0)))))
  t155 = zext<?>(v6485)
  t156 = (v6486 << 0x3a)
  t157 = (v6327 + v6317)
  t158 = (v6469 - v6495)
  t159 = (v6497 + v6488)
  t160 = (v6495 + v6515)
  t161 = (v6515 + v6327)
  t162 = (v6535 * v6317)
  t163 = (v6537 - v6527)
  t164 = -(v6527)
  t165 = (v6557 - v6317)
  t166 = (v6575 * v6317)
  t167 = (v6587 + v6611)
  t168 = (v6603 - v6611)
  t169 = (v6577 + v6623)
  t170 = (v6754 * v6756)
  t171 = concat(extract<63:8>(v6645), 0x0)
  t172 = concat(extract<63:8>(v6317), 0x5a)
  t173 = concat(extract<63:8>(v6645), 0x5a)
  t174 = (v6848 * v6850)
  t175 = (v6850 - v6726)
  t176 = (v6852 - v6726)
  t177 = zext<?>(v7137)
  t178 = concat(extract<63:8>(v7138), 0x5a)
  t179 = (v7247 * v7243)
  t180 = (v7249 + v7241)
  t181 = (v7261 * v7241)
  t182 = (v7267 * v7243)
  t183 = (v7263 + v7269)
  t184 = (v7301 + v7285)
  t185 = zext<?>(v7331)
  t186 = (v7341 | v7332)
  t187 = (v7348 | v7119)
  t188 = (v7362 - v6308)
  t189 = (v7364 * v7355)
  t190 = (v7378 - v6308)
  t191 = (v7385 - v7372)
  t192 = (v7401 + v7393)
  t193 = (v7415 + v6308)
  t194 = (v7442 - v7444)
  t195 = (v7446 * v5880)
  t196 = (v7444 + v7454)
  t197 = (v7471 - v7458)
  t198 = (v7454 + v7481)
  t199 = -(v7496)
  t200 = zext<?>(v7544)
  t201 = zext<?>(v7547)
  t202 = zext<?>(v7555)
  t203 = zext<?>(v7564)
  t204 = zext<?>(v7569)
  t205 = zext<?>(v7577)
  t206 = zext<?>(v7586)
  t207 = zext<?>(v7589)
  t208 = zext<?>(v7598)
  t209 = (v7606 >> 0x18)
  t210 = (v7615 >> 0x17)
  t211 = zext<?>(v7624)
  t212 = concat(0x0, ((v7641 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((~(v7658) & ~(v7662)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v7666)
  t215 = zext<?>(v7669)
  t216 = zext<?>(v7680)
  t217 = zext<?>(v7688)
  t218 = zext<?>(v7697)
  t219 = zext<?>(v7706)
  t220 = (v7698 << 0x18)
  t221 = (v7599 | v7714)
  t222 = zext<?>(v7728)
  t223 = (v7731 >> 0x30)
  t224 = (v7542 >> 0x2f)
  t225 = zext<?>(v7747)
  t226 = concat(0x0, ((v7767 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v7771)
  t228 = concat(0x0, ((v7788 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7796)
  t230 = zext<?>(v7811)
  t231 = concat(0x0, ((v7817 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7821)
  t233 = concat(0x0, (((~(v7838) & ~(v7842)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7946)
  t235 = zext<?>(v7954)
  t236 = zext<?>(v7963)
  t237 = zext<?>(v7972)
  t238 = (v7981 & v7721)
  t239 = zext<?>(v7990)
  t240 = (v7991 << 0x30)
  t241 = (v7983 + v7999)
  t242 = (v7515 - v8014)
  t243 = (v8016 + v8006)
  t244 = (v8032 * v8014)
  t245 = (v8034 - v8054)
  t246 = (v8064 - v8050)
  t247 = (v8088 + v7458)
  t248 = (v8054 + v8072)
  t249 = (v8090 + v8072)
  t250 = -(v8098)
  t251 = (v8171 - v8169)
  t252 = (v8181 + v8173)
  t253 = (v8205 - v8197)
  t254 = (v8215 + v8207)
  t255 = (v8237 - v8229)
  t256 = (v8229 + v4429)
  t257 = (v8255 + v8247)
  t258 = (v8288 * v8290)
  t259 = (v8296 * v8290)
  t260 = (v8302 + v8298)
  t261 = (v8324 + v8316)
  t262 = (v8316 - v8334)
  t263 = (v8346 + v8338)
  t264 = (v8368 + v8360)
  t265 = (v8360 - v8378)
  t266 = (v8390 + v8382)
  t267 = (v8412 + v8404)
  t268 = (v8292 + v4024)
  t269 = (v8434 + v8334)
  t270 = (v8450 + v8378)
  t271 = (v8482 + v8474)
  t272 = (v8484 + v7846)
  t273 = (v8582 * v8712)
  t274 = (v8718 >> 0x20)
  t275 = (v8727 >> 0x3c)
  t276 = (v8720 >> (zext<64>(extract<7:0>(v8729)) & 0x3f))
  t277 = (v8736 ^ v8714)
  t278 = (v8743 * v8712)
  t279 = (v8750 ^ v8708)
  t280 = (v8763 * v8754)
  t281 = (v8769 ^ v8765)
  t282 = (v8794 * v8754)
  t283 = -(v8796)
  t284 = (v8812 * v8754)
  t285 = -(v8814)
  t286 = (v8830 * v8754)
  t287 = (v8836 ^ v8708)
  t288 = (v8838 ^ v8832)
  t289 = (v8790 * v8754)
  t290 = (v8872 - v8868)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2050)
  t299 = extract<55:48>(v2050)
  t300 = extract<47:40>(v2050)
  t301 = extract<39:32>(v2050)
  t302 = extract<31:24>(v2050)
  t303 = extract<23:16>(v2050)
  t304 = extract<15:8>(v2050)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2056)
  t320 = extract<55:48>(v2056)
  t321 = extract<47:40>(v2056)
  t322 = extract<39:32>(v2056)
  t323 = extract<31:24>(v2056)
  t324 = extract<23:16>(v2056)
  t325 = extract<15:8>(v2056)
  t326 = extract<63:56>(v2051)
  t327 = extract<55:48>(v2051)
  t328 = extract<47:40>(v2051)
  t329 = extract<39:32>(v2051)
  t330 = extract<31:24>(v2051)
  t331 = extract<23:16>(v2051)
  t332 = extract<15:8>(v2051)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2055)
  t341 = extract<55:48>(v2055)
  t342 = extract<47:40>(v2055)
  t343 = extract<39:32>(v2055)
  t344 = extract<31:24>(v2055)
  t345 = extract<23:16>(v2055)
  t346 = extract<15:8>(v2055)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2403)
  t355 = extract<55:48>(v2403)
  t356 = extract<47:40>(v2403)
  t357 = extract<39:32>(v2403)
  t358 = extract<31:24>(v2403)
  t359 = extract<23:16>(v2403)
  t360 = extract<15:8>(v2403)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2049)
  t369 = extract<55:48>(v2049)
  t370 = extract<47:40>(v2049)
  t371 = extract<39:32>(v2049)
  t372 = extract<31:24>(v2049)
  t373 = extract<23:16>(v2049)
  t374 = extract<15:8>(v2049)
  t375 = extract<63:56>(v2818)
  t376 = extract<55:48>(v2818)
  t377 = extract<47:40>(v2818)
  t378 = extract<39:32>(v2818)
  t379 = extract<31:24>(v2818)
  t380 = extract<23:16>(v2818)
  t381 = extract<15:8>(v2818)
  t382 = (v3322 - v3329)
  t383 = (extract<31:0>(v3361) & extract<31:0>(v3269))
  t384 = extract<63:56>(v3364)
  t385 = extract<55:48>(v3364)
  t386 = extract<47:40>(v3364)
  t387 = extract<39:32>(v3364)
  t388 = extract<31:24>(v3363)
  t389 = extract<23:16>(v3363)
  t390 = extract<15:8>(v3363)
  t391 = extract<63:56>(v3926)
  t392 = extract<55:48>(v3926)
  t393 = extract<47:40>(v3926)
  t394 = extract<39:32>(v3926)
  t395 = extract<31:24>(v3926)
  t396 = extract<23:16>(v3926)
  t397 = extract<15:8>(v3926)
  t398 = extract<63:56>(v4181)
  t399 = extract<55:48>(v4181)
  t400 = extract<47:40>(v4181)
  t401 = extract<39:32>(v4181)
  t402 = extract<31:24>(v4181)
  t403 = extract<23:16>(v4181)
  t404 = extract<15:8>(v4181)
  t405 = extract<63:56>(v4442)
  t406 = extract<55:48>(v4442)
  t407 = extract<47:40>(v4442)
  t408 = extract<39:32>(v4442)
  t409 = extract<31:24>(v4442)
  t410 = extract<23:16>(v4442)
  t411 = extract<15:8>(v4442)
  t412 = extract<63:56>(v4455)
  t413 = extract<55:48>(v4455)
  t414 = extract<47:40>(v4455)
  t415 = extract<39:32>(v4455)
  t416 = extract<31:24>(v4455)
  t417 = extract<23:16>(v4455)
  t418 = extract<15:8>(v4455)
  t419 = extract<63:56>(v4468)
  t420 = extract<55:48>(v4468)
  t421 = extract<47:40>(v4468)
  t422 = extract<39:32>(v4468)
  t423 = extract<31:24>(v4468)
  t424 = extract<23:16>(v4468)
  t425 = extract<15:8>(v4468)
  t426 = extract<63:56>(v4481)
  t427 = extract<55:48>(v4481)
  t428 = extract<47:40>(v4481)
  t429 = extract<39:32>(v4481)
  t430 = extract<31:24>(v4481)
  t431 = extract<23:16>(v4481)
  t432 = extract<15:8>(v4481)
  t433 = extract<63:56>(v4494)
  t434 = extract<55:48>(v4494)
  t435 = extract<47:40>(v4494)
  t436 = extract<39:32>(v4494)
  t437 = extract<31:24>(v4494)
  t438 = extract<23:16>(v4494)
  t439 = extract<15:8>(v4494)
  t440 = extract<63:56>(v4507)
  t441 = extract<55:48>(v4507)
  t442 = extract<47:40>(v4507)
  t443 = extract<39:32>(v4507)
  t444 = extract<31:24>(v4507)
  t445 = extract<23:16>(v4507)
  t446 = extract<15:8>(v4507)
  t447 = extract<63:56>(v4520)
  t448 = extract<55:48>(v4520)
  t449 = extract<47:40>(v4520)
  t450 = extract<39:32>(v4520)
  t451 = extract<31:24>(v4520)
  t452 = extract<23:16>(v4520)
  t453 = extract<15:8>(v4520)
  t454 = extract<63:56>(v4533)
  t455 = extract<55:48>(v4533)
  t456 = extract<47:40>(v4533)
  t457 = extract<39:32>(v4533)
  t458 = extract<31:24>(v4533)
  t459 = extract<23:16>(v4533)
  t460 = extract<15:8>(v4533)
  t461 = extract<63:56>(v5775)
  t462 = extract<55:48>(v5775)
  t463 = extract<47:40>(v5775)
  t464 = extract<39:32>(v5775)
  t465 = extract<31:24>(v5775)
  t466 = extract<23:16>(v5775)
  t467 = extract<15:8>(v5775)
  t468 = extract<31:0>(v5812)
  t469 = (v5814 & extract<31:0>(v5817))
  t470 = (v5819 + v5819)
  t471 = extract<31:0>((v5812 + v5817))
  t472 = (v5836 - v5827)
  t473 = (extract<31:0>(v5865) & extract<31:0>(v5856))
  t474 = extract<63:56>(v5880)
  t475 = extract<55:48>(v5880)
  t476 = extract<47:40>(v5880)
  t477 = extract<39:32>(v5880)
  t478 = extract<31:24>(v5880)
  t479 = extract<23:16>(v5880)
  t480 = extract<15:8>(v5880)
  t481 = extract<31:0>(v5839)
  t482 = (v5900 & 0x1fffffff)
  t483 = extract<31:24>(v5903)
  t484 = extract<23:16>(v5903)
  t485 = extract<15:8>(v5903)
  t486 = extract<31:0>(v5918)
  t487 = (v5920 & 0x1fffffff)
  t488 = (v5836 & 0x1fffffff)
  t489 = extract<31:24>(v5931)
  t490 = extract<23:16>(v5931)
  t491 = extract<15:8>(v5931)
  t492 = extract<7:0>(v5931)
  t493 = (v5845 & 0x1fffffff)
  t494 = extract<31:0>(v5958)
  t495 = (v5965 & 0x1fffffff)
  t496 = extract<31:24>(v5968)
  t497 = extract<23:16>(v5968)
  t498 = extract<15:8>(v5968)
  t499 = extract<31:0>(v5987)
  t500 = (v5994 & 0x1fffffff)
  t501 = extract<31:0>((v5958 + v5987))
  t502 = (v6005 - v5872)
  t503 = (v5923 - v5931)
  t504 = (v5946 - v5931)
  t505 = (extract<31:0>(v6081) & extract<31:0>(v6090))
  t506 = (v6010 - extract<31:0>(v6051))
  t507 = extract<31:0>((v6114 + v6034))
  t508 = (v6122 & 0x1fffffff)
  t509 = extract<31:0>((v6034 + v6006))
  t510 = (v6151 & 0x1fffffff)
  t511 = (v5997 - v6154)
  t512 = (extract<31:0>(v5958) + extract<31:0>(v6034))
  t513 = (v6172 & 0x1fffffff)
  t514 = (v6129 - v6154)
  t515 = (v5872 + extract<31:0>(v6051))
  t516 = -(v6239)
  t517 = (v6248 & 0x1fffffff)
  t518 = (((((((~(v6028) & ~(v6032)) == 1) ? 0x1 : 0x0) & ((v6186 == 1) ? 0x1 : 0x0)) | (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097))) - ((((~(v6214) & ~(v6218)) == 1) ? 0x1 : 0x0) | ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0))))
  t519 = zext<?>(v6288)
  t520 = (v5903 - v5931)
  t521 = (v6113 + extract<31:0>(v6348))
  t522 = (v6350 & 0x1fffffff)
  t523 = (v6005 + extract<31:0>(v6348))
  t524 = (v6385 & 0x1fffffff)
  t525 = (v5968 - v6394)
  t526 = (extract<31:0>(v5987) + extract<31:0>(v6348))
  t527 = (v6412 & 0x1fffffff)
  t528 = (v6377 - v6394)
  t529 = (((((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) & ((v6426 == 1) ? 0x1 : 0x0)) | (((~(v6404) & ~(v6408)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v6064) + extract<7:0>(v6055)) - extract<7:0>(v6097))) - ((((~(v6454) & ~(v6458)) == 1) ? 0x1 : 0x0) | ((((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0) & ((v6262 == 1) ? 0x1 : 0x0))))
  t530 = zext<?>(v6484)
  t531 = extract<31:0>(v6772)
  t532 = extract<63:56>(v7222)
  t533 = extract<55:48>(v7222)
  t534 = extract<47:40>(v7222)
  t535 = extract<39:32>(v7222)
  t536 = extract<31:24>(v7222)
  t537 = extract<23:16>(v7222)
  t538 = extract<15:8>(v7222)
  t539 = (0x1 & v3363)
  t540 = extract<63:56>(v7423)
  t541 = extract<55:48>(v7423)
  t542 = extract<47:40>(v7423)
  t543 = extract<39:32>(v7423)
  t544 = extract<31:24>(v7423)
  t545 = extract<23:16>(v7423)
  t546 = extract<15:8>(v7423)
  t547 = extract<63:56>(v7458)
  t548 = extract<55:48>(v7458)
  t549 = extract<47:40>(v7458)
  t550 = extract<39:32>(v7458)
  t551 = extract<31:24>(v7458)
  t552 = extract<23:16>(v7458)
  t553 = extract<15:8>(v7458)
  t554 = extract<63:56>(v7481)
  t555 = extract<55:48>(v7481)
  t556 = extract<47:40>(v7481)
  t557 = extract<39:32>(v7481)
  t558 = extract<31:24>(v7481)
  t559 = extract<23:16>(v7481)
  t560 = extract<15:8>(v7481)
  t561 = extract<63:56>(v7496)
  t562 = extract<55:48>(v7496)
  t563 = extract<47:40>(v7496)
  t564 = extract<39:32>(v7496)
  t565 = extract<31:24>(v7496)
  t566 = extract<23:16>(v7496)
  t567 = extract<15:8>(v7496)
  t568 = extract<31:0>(v7542)
  t569 = (v7544 & 0x528a95)
  t570 = (v7547 + v7547)
  t571 = extract<31:0>((v7542 + v7540))
  t572 = (v7564 & 0xffffff)
  t573 = -(v7555)
  t574 = extract<31:0>((v7542 + v7578))
  t575 = (v7586 + 0x528a95)
  t576 = (v7589 & 0xffffff)
  t577 = (extract<31:0>(v7617) & 0x28ea36)
  t578 = (v7569 - 0x528a95)
  t579 = (v7598 - v7569)
  t580 = extract<31:0>((v7647 + v7608))
  t581 = (v7666 + 0xff94751b)
  t582 = (v7669 & 0xffffff)
  t583 = (v7669 - v7624)
  t584 = (v7688 - extract<31:0>(v7664))
  t585 = (0xffffff & v7697)
  t586 = (extract<31:0>(v7740) & 0x1f51d)
  t587 = (v7728 & 0xffffff)
  t588 = (extract<31:0>(v7769) & extract<31:0>(v7647))
  t589 = (v7680 - 0x94751b)
  t590 = (extract<31:0>(v7794) | v7771)
  t591 = (v7624 | extract<31:0>(v7664))
  t592 = (extract<31:0>(v7819) & extract<31:0>(v7664))
  t593 = (v7706 - v7680)
  t594 = extract<63:56>(v7846)
  t595 = extract<55:48>(v7846)
  t596 = extract<47:40>(v7846)
  t597 = extract<39:32>(v7846)
  t598 = extract<31:24>(v7846)
  t599 = extract<23:16>(v7846)
  t600 = extract<15:8>(v7846)
  t601 = extract<63:56>(v6746)
  t602 = extract<55:48>(v6746)
  t603 = extract<47:40>(v6746)
  t604 = extract<39:32>(v6746)
  t605 = extract<31:24>(v6746)
  t606 = extract<23:16>(v6746)
  t607 = extract<15:8>(v6746)
  t608 = extract<63:56>(v7907)
  t609 = extract<55:48>(v7907)
  t610 = extract<47:40>(v7907)
  t611 = extract<39:32>(v7907)
  t612 = extract<31:24>(v7907)
  t613 = extract<23:16>(v7907)
  t614 = extract<15:8>(v7907)
  t615 = extract<63:56>(v7305)
  t616 = extract<55:48>(v7305)
  t617 = extract<47:40>(v7305)
  t618 = extract<39:32>(v7305)
  t619 = extract<31:24>(v7305)
  t620 = extract<23:16>(v7305)
  t621 = extract<15:8>(v7305)
  t622 = extract<63:56>(v7931)
  t623 = extract<55:48>(v7931)
  t624 = extract<47:40>(v7931)
  t625 = extract<39:32>(v7931)
  t626 = extract<31:24>(v7931)
  t627 = extract<23:16>(v7931)
  t628 = extract<15:8>(v7931)
  t629 = (extract<31:0>(v7944) | v7821)
  t630 = (v7946 + v7747)
  t631 = (v7796 + extract<31:0>(v7733))
  t632 = (v7963 - v7954)
  t633 = (v7972 + 0x7a8e)
  t634 = extract<63:56>(v8150)
  t635 = extract<55:48>(v8150)
  t636 = extract<47:40>(v8150)
  t637 = extract<39:32>(v8150)
  t638 = extract<31:24>(v8150)
  t639 = extract<23:16>(v8150)
  t640 = extract<15:8>(v8150)
  t641 = extract<63:56>(v8269)
  t642 = extract<55:48>(v8269)
  t643 = extract<47:40>(v8269)
  t644 = extract<39:32>(v8269)
  t645 = extract<31:24>(v8269)
  t646 = extract<23:16>(v8269)
  t647 = extract<15:8>(v8269)
  t648 = extract<63:56>(v8562)
  t649 = extract<55:48>(v8562)
  t650 = extract<47:40>(v8562)
  t651 = extract<39:32>(v8562)
  t652 = extract<31:24>(v8562)
  t653 = extract<23:16>(v8562)
  t654 = extract<15:8>(v8562)
  t655 = extract<63:56>(v8538)
  t656 = extract<55:48>(v8538)
  t657 = extract<47:40>(v8538)
  t658 = extract<39:32>(v8538)
  t659 = extract<31:24>(v8538)
  t660 = extract<23:16>(v8538)
  t661 = extract<15:8>(v8538)
  t662 = extract<63:56>(v8560)
  t663 = extract<55:48>(v8560)
  t664 = extract<47:40>(v8560)
  t665 = extract<39:32>(v8560)
  t666 = extract<31:24>(v8560)
  t667 = extract<23:16>(v8560)
  t668 = extract<15:8>(v8560)
  t669 = extract<63:56>(v8546)
  t670 = extract<55:48>(v8546)
  t671 = extract<47:40>(v8546)
  t672 = extract<39:32>(v8546)
  t673 = extract<31:24>(v8546)
  t674 = extract<23:16>(v8546)
  t675 = extract<15:8>(v8546)
  t676 = extract<63:56>(v8578)
  t677 = extract<55:48>(v8578)
  t678 = extract<47:40>(v8578)
  t679 = extract<39:32>(v8578)
  t680 = extract<31:24>(v8578)
  t681 = extract<23:16>(v8578)
  t682 = extract<15:8>(v8578)
  t683 = extract<63:56>(v8568)
  t684 = extract<55:48>(v8568)
  t685 = extract<47:40>(v8568)
  t686 = extract<39:32>(v8568)
  t687 = extract<31:24>(v8568)
  t688 = extract<23:16>(v8568)
  t689 = extract<15:8>(v8568)
  t690 = extract<63:56>(v8576)
  t691 = extract<55:48>(v8576)
  t692 = extract<47:40>(v8576)
  t693 = extract<39:32>(v8576)
  t694 = extract<31:24>(v8576)
  t695 = extract<23:16>(v8576)
  t696 = extract<15:8>(v8576)
  t697 = extract<7:0>(v8874)
  t698 = (0x2 * extract<7:0>(v8874))
  t699 = (0x3 * extract<7:0>(v8874))
  t700 = (0x4 * extract<7:0>(v8874))
  t701 = (0x5 * extract<7:0>(v8874))
  t702 = (0x6 * extract<7:0>(v8874))
  t703 = (0x7 * extract<7:0>(v8874))
  t704 = (0x8 * extract<7:0>(v8874))
  t705 = (0x9 * extract<7:0>(v8874))
  t706 = (0xa * extract<7:0>(v8874))
  t707 = (0xb * extract<7:0>(v8874))
  t708 = (0xc * extract<7:0>(v8874))
  t709 = (0xd * extract<7:0>(v8874))
  t710 = (0xe * extract<7:0>(v8874))
  t711 = (0xf * extract<7:0>(v8874))
  t712 = (0x10 * extract<7:0>(v8874))
  t713 = (0x11 * extract<7:0>(v8874))
  t714 = (0x12 * extract<7:0>(v8874))
  t715 = (0x13 * extract<7:0>(v8874))
  t716 = (0x14 * extract<7:0>(v8874))
  t717 = (0x15 * extract<7:0>(v8874))
  t718 = (0x16 * extract<7:0>(v8874))
  t719 = (0x17 * extract<7:0>(v8874))
  t720 = (0x18 * extract<7:0>(v8874))
  t721 = (0x19 * extract<7:0>(v8874))
  t722 = (0x1a * extract<7:0>(v8874))
  t723 = (0x1b * extract<7:0>(v8874))
  t724 = (0x1c * extract<7:0>(v8874))
  t725 = (0x1d * extract<7:0>(v8874))
  t726 = (0x1e * extract<7:0>(v8874))
  t727 = (0x1f * extract<7:0>(v8874))
  t728 = (0x20 * extract<7:0>(v8874))
  t729 = (0x21 * extract<7:0>(v8874))
  t730 = (0x22 * extract<7:0>(v8874))
  t731 = (0x23 * extract<7:0>(v8874))
  t732 = (0x24 * extract<7:0>(v8874))
  t733 = (0x25 * extract<7:0>(v8874))
  t734 = (0x26 * extract<7:0>(v8874))
  t735 = (0x27 * extract<7:0>(v8874))
  t736 = (0x28 * extract<7:0>(v8874))
  t737 = (0x29 * extract<7:0>(v8874))
  t738 = (0x2a * extract<7:0>(v8874))
  t739 = (0x2b * extract<7:0>(v8874))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410fe90a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e0ca72: mov rbp, rsp
    rbp = v2770;

    // 0x141e0ca7c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141e0ca88: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141e0ca94: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141e0ca9c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141e0cac7: mov r14, rcx
    r14 = v2853;

    // 0x141e0cae0: mov r9, rcx
    r9 = v2879;

    // 0x141e0caf1: mov rcx, r8
    rcx = v2901;

    // 0x141e0cb0f: mov rcx, rdi
    rcx = v2792;

    // 0x141e0cb25: add rax, rdx
    rax = v2955;

    // 0x141e0cb28: mov rbx, rax
    rbx = v2963;

    // 0x141e0cb38: mov rdx, r8
    rdx = v2901;

    // 0x141e0cb48: mov r11, rsi
    r11 = v2818;

    // 0x141e0cb4b: xor r11, rdi
    r11 = t1;

    // 0x141e0cb4e: imul r11, rdi
    r11 = t2;

    // 0x141e0cb52: mov rcx, r11
    rcx = v3003;

    // 0x141e0cb55: shr rcx, 0x3c
    rcx = t3;

    // 0x141e0cb59: mov rax, r11
    rax = v3003;

    // 0x141e0cb5c: shr rax, 0x20
    rax = t4;

    // 0x141e0cb60: shr rax, cl
    rax = t5;

    // 0x141e0cb70: mov r15, rcx
    r15 = v3034;

    // 0x141e0cb73: xor rax, r11
    rax = t6;

    // 0x141e0cb76: imul rax, rdi
    rax = t7;

    // 0x141e0cb84: mov r11, rsi
    r11 = v2818;

    // 0x141e0cb87: xor r11, rdx
    r11 = t8;

    // 0x141e0cb8a: imul r11, rdx
    r11 = t9;

    // 0x141e0cb8e: mov rcx, r11
    rcx = v3066;

    // 0x141e0cb91: shr rcx, 0x3c
    rcx = t10;

    // 0x141e0cb95: mov rdi, r11
    rdi = v3066;

    // 0x141e0cb98: shr rdi, 0x20
    rdi = t11;

    // 0x141e0cb9c: shr rdi, cl
    rdi = t12;

    // 0x141e0cb9f: xor rdi, r11
    rdi = t13;

    // 0x141e0cba2: imul rdi, rdx
    rdi = t14;

    // 0x141e0cba6: imul rbx, r14
    rbx = v2971;

    // 0x141e0cbae: xor rax, rdi
    rax = t15;

    // 0x141e0cbbd: xor rdx, rax
    rdx = t16;

    // 0x141e0cbc0: setne cl
    rcx = t17;

    // 0x141e0cbd1: mov r11, rsi
    r11 = v2818;

    // 0x141e0cbd8: xor r11, rax
    r11 = t18;

    // 0x141e0cbdb: imul r11, rax
    r11 = t19;

    // 0x141e0cbdf: mov rcx, r11
    rcx = v3179;

    // 0x141e0cbe2: shr rcx, 0x3c
    rcx = t20;

    // 0x141e0cbe6: mov rbx, r11
    rbx = v3179;

    // 0x141e0cbe9: shr rbx, 0x20
    rbx = t21;

    // 0x141e0cbed: shr rbx, cl
    rbx = t22;

    // 0x141e0cbf0: xor rbx, r11
    rbx = t23;

    // 0x141e0cbf3: imul rbx, rax
    rbx = t24;

    // 0x141e0cbf7: xor rbx, rdi
    rbx = t25;

    // 0x141e0cc06: xor rcx, rbx
    rcx = t26;

    // 0x141e0cc09: setne al
    rax = t27;

    // 0x141e0cc12: or rcx, rdx
    rcx = t28;

    // 0x141e0cc15: sete al
    rax = t29;

    // 0x141e0cc22: mov r11, rsi
    r11 = v2818;

    // 0x141e0cc25: xor r11, rdx
    r11 = t30;

    // 0x141e0cc28: imul r11, rdx
    r11 = t31;

    // 0x141e0cc2c: mov rcx, r11
    rcx = v3282;

    // 0x141e0cc2f: shr rcx, 0x3c
    rcx = t32;

    // 0x141e0cc33: mov rbx, r11
    rbx = v3282;

    // 0x141e0cc36: shr rbx, 0x20
    rbx = t33;

    // 0x141e0cc3a: shr rbx, cl
    rbx = t34;

    // 0x141e0cc3d: xor rbx, r11
    rbx = t35;

    // 0x141e0cc40: imul rbx, rdx
    rbx = t36;

    // 0x141e0cc44: xor rbx, rdi
    rbx = t37;

    // 0x141e0cc56: setne dl
    rdx = t38;

    // 0x141e0cc62: sete cl
    rcx = t39;

    // 0x141e0cc65: and ecx, eax
    rcx = t40;

    // 0x141e0cc6b: imul r15, rcx
    r15 = t41;

    // 0x141e0cc6f: mov rsi, r15
    rsi = v3382;

    // 0x141e0cca6: mov r11, r8
    r11 = v2901;

    // 0x141e0ccc2: mov r12, rax
    r12 = v3451;

    // 0x141e0cccc: mov rcx, r12
    rcx = v3475;

    // 0x141e0ccd3: mov rdx, r12
    rdx = v3475;

    // 0x141e0ccfb: mov r15, rax
    r15 = v3451;

    // 0x141e0cd05: mov rcx, r15
    rcx = v3536;

    // 0x141e0cd0c: mov r12, r15
    r12 = v3536;

    // 0x141e0cd37: mov r12, rax
    r12 = v3451;

    // 0x141e0cd45: mov rcx, r12
    rcx = v3614;

    // 0x141e0cd4c: mov r13, r12
    r13 = v3614;

    // 0x141e0cd8f: mov rcx, rax
    rcx = v3706;

    // 0x141e0cd96: mov r13, rax
    r13 = v3706;

    // 0x141e0cdc8: mov r15, r11
    r15 = v3782;

    // 0x141e0cdd9: add rcx, r15
    rcx = v3795;

    // 0x141e0cddc: mov rax, rsi
    rax = v3386;

    // 0x141e0cddf: lea r14, [r9 + rsi]
    r14 = t42;

    // 0x141e0cde3: sub rbx, r14
    rbx = t43;

    // 0x141e0cde6: add rcx, rbx
    rcx = t44;

    // 0x141e0ce06: sub rbx, r14
    rbx = t45;

    // 0x141e0ce0e: add rbx, r15
    rbx = v3852;

    // 0x141e0ce11: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3419;

    // 0x141e0ce15: imul rcx, rsi
    rcx = v3817;

    // 0x141e0ce19: sub rbx, rcx
    rbx = t46;

    // 0x141e0ce26: add r8, rbx
    r8 = t47;

    // 0x141e0ce2d: add r9, rax
    r9 = t48;

    // 0x141e0ce30: add r9, rcx
    r9 = t49;

    // 0x141e0ce33: mov rax, qword ptr [rbp - 0x30]
    rax = v2853;

    // 0x141e0ce37: imul r8, rax
    r8 = v3888;

    // 0x141e0ce3b: add r9, r8
    r9 = t50;

    // 0x141e0ce5f: mov r12, r10
    r12 = v2820;

    // 0x141e0ce72: imul r10, rsi
    r10 = v3975;

    // 0x141e0ce96: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2673;

    // 0x141e0ce9d: mov rbx, qword ptr [r13 + 0xc0]
    rbx = v2390;

    // 0x141e0cec8: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x141e0cecc: xor rbx, r10
    rbx = t51;

    // 0x141e0cecf: imul rbx, r10
    rbx = t52;

    // 0x141e0ced3: mov rcx, rbx
    rcx = v4074;

    // 0x141e0ced6: shr rcx, 0x3c
    rcx = t53;

    // 0x141e0ceda: mov rsi, rbx
    rsi = v4074;

    // 0x141e0cedd: shr rsi, 0x20
    rsi = t54;

    // 0x141e0cee1: shr rsi, cl
    rsi = t55;

    // 0x141e0cee4: imul r8, rax
    r8 = v4014;

    // 0x141e0cef2: xor rsi, rbx
    rsi = t56;

    // 0x141e0cef5: imul rsi, r10
    rsi = t57;

    // 0x141e0cef9: mov r14, rsi
    r14 = v4133;

    // 0x141e0cf06: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x141e0cf0a: mov rbx, rsi
    rbx = v4141;

    // 0x141e0cf0d: xor rbx, r10
    rbx = v4139;

    // 0x141e0cf14: mov rcx, rbx
    rcx = v4152;

    // 0x141e0cf1b: mov r8, rbx
    r8 = v4152;

    // 0x141e0cf25: xor r14, rdi
    r14 = t58;

    // 0x141e0cf28: mov rax, r14
    rax = v4181;

    // 0x141e0cf43: mov r10, rsi
    r10 = v4141;

    // 0x141e0cf46: xor r10, rdi
    r10 = v4212;

    // 0x141e0cf4d: mov rcx, r10
    rcx = v4223;

    // 0x141e0cf54: mov rbx, r10
    rbx = v4223;

    // 0x141e0cf7f: mov rbx, rsi
    rbx = v4141;

    // 0x141e0cf82: mov r9, rsi
    r9 = v4141;

    // 0x141e0cf85: xor rbx, rdi
    rbx = v4279;

    // 0x141e0cf8c: mov rcx, rbx
    rcx = v4292;

    // 0x141e0cf93: mov r14, rbx
    r14 = v4292;

    // 0x141e0cfbe: add rdi, rax
    rdi = t59;

    // 0x141e0cfc1: imul rdi, qword ptr [rbp - 0x80]
    rdi = t60;

    // 0x141e0cfdf: mov r14, rsi
    r14 = v4141;

    // 0x141e0cfe2: xor r14, r10
    r14 = v4389;

    // 0x141e0cfe9: mov rcx, r14
    rcx = v4400;

    // 0x141e0cff0: mov r15, r14
    r15 = v4400;

    // 0x141e0cffa: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141e0d005: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141e0d010: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141e0d01b: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x141e0d029: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x141e0d037: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x141e0d045: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x141e0d053: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x141e0d05e: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x141e0d073: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3106;

    // 0x141e0d0ac: mov r14, r9
    r14 = v4283;

    // 0x141e0d0af: xor r9, rsi
    r9 = v4610;

    // 0x141e0d0b6: mov rcx, r9
    rcx = v4621;

    // 0x141e0d0bd: mov r10, r9
    r10 = v4621;

    // 0x141e0d0d7: sub r10, rdi
    r10 = t61;

    // 0x141e0d0e4: add r13, r10
    r13 = t62;

    // 0x141e0d0eb: add r13, rdi
    r13 = v4358;

    // 0x141e0d106: mov rdi, rsi
    rdi = v4718;

    // 0x141e0d109: xor rdi, r9
    rdi = v4722;

    // 0x141e0d110: mov rcx, rdi
    rcx = v4733;

    // 0x141e0d117: mov r8, rdi
    r8 = v4733;

    // 0x141e0d12e: mov rbx, rsi
    rbx = v4718;

    // 0x141e0d131: xor rbx, r10
    rbx = v4769;

    // 0x141e0d138: mov rcx, rbx
    rcx = v4780;

    // 0x141e0d13f: mov rdi, rbx
    rdi = v4780;

    // 0x141e0d161: mov rbx, rsi
    rbx = v4718;

    // 0x141e0d164: xor rbx, r10
    rbx = v4831;

    // 0x141e0d16b: mov rcx, rbx
    rcx = v4842;

    // 0x141e0d172: mov r9, rbx
    r9 = v4842;

    // 0x141e0d189: mov r14, rax
    r14 = v4873;

    // 0x141e0d1a7: xor rsi, r8
    rsi = v4911;

    // 0x141e0d1ae: mov rcx, rsi
    rcx = v4920;

    // 0x141e0d1b5: mov r10, rsi
    r10 = v4920;

    // 0x141e0d1cc: mov r9, rax
    r9 = v4951;

    // 0x141e0d1ed: mov rdi, rax
    rdi = v4991;

    // 0x141e0d206: mov r10, qword ptr [rbp - 0x18]
    r10 = v3419;

    // 0x141e0d21e: sub rsi, r13
    rsi = t63;

    // 0x141e0d221: imul rsi, rax
    rsi = v5059;

    // 0x141e0d225: mov rcx, r9
    rcx = v4958;

    // 0x141e0d243: mov r8, qword ptr [rbp - 0x68]
    r8 = v3451;

    // 0x141e0d24e: mov rcx, r8
    rcx = v5109;

    // 0x141e0d255: mov r9, r8
    r9 = v5109;

    // 0x141e0d262: mov r11, rax
    r11 = v5138;

    // 0x141e0d27d: mov rdx, r9
    rdx = v5169;

    // 0x141e0d280: sub rdx, r13
    rdx = t64;

    // 0x141e0d283: sub rdx, rsi
    rdx = t65;

    // 0x141e0d290: mov r10, qword ptr [rbp - 0x28]
    r10 = v4550;

    // 0x141e0d294: mov r9, r10
    r9 = v5207;

    // 0x141e0d297: xor r9, r8
    r9 = v5205;

    // 0x141e0d29e: mov rcx, r9
    rcx = v5218;

    // 0x141e0d2a5: mov rdi, r9
    rdi = v5218;

    // 0x141e0d2b9: add rax, rdx
    rax = t66;

    // 0x141e0d2cd: mov r9, r10
    r9 = v5207;

    // 0x141e0d2d0: mov rbx, r10
    rbx = v5207;

    // 0x141e0d2d3: xor r9, r8
    r9 = v5268;

    // 0x141e0d2da: mov rcx, r9
    rcx = v5281;

    // 0x141e0d2e1: mov rdx, r9
    rdx = v5281;

    // 0x141e0d30c: mov r8, rbx
    r8 = v5272;

    // 0x141e0d30f: mov r14, rbx
    r14 = v5272;

    // 0x141e0d312: xor r8, rdi
    r8 = v5337;

    // 0x141e0d319: mov rcx, r8
    rcx = v5350;

    // 0x141e0d320: mov r9, r8
    r9 = v5350;

    // 0x141e0d348: mov r15, qword ptr [rbp - 0x30]
    r15 = v2853;

    // 0x141e0d34f: lea rdi, [rsi + rax]
    rdi = v5067;

    // 0x141e0d353: lea r9, [rdi + r13]
    r9 = t67;

    // 0x141e0d361: sub r8, r9
    r8 = t68;

    // 0x141e0d36c: imul r8, r11
    r8 = v5427;

    // 0x141e0d380: mov r11, r14
    r11 = v5341;

    // 0x141e0d383: mov r12, r14
    r12 = v5341;

    // 0x141e0d386: xor r11, r10
    r11 = v5461;

    // 0x141e0d38d: mov rcx, r11
    rcx = v5474;

    // 0x141e0d394: mov r14, r11
    r14 = v5474;

    // 0x141e0d3c8: mov r14, r10
    r14 = v5544;

    // 0x141e0d3dc: mov r11, r12
    r11 = v5465;

    // 0x141e0d3df: xor r11, r10
    r11 = v5564;

    // 0x141e0d3e6: mov rcx, r11
    rcx = v5575;

    // 0x141e0d3ed: mov rbx, r11
    rbx = v5575;

    // 0x141e0d408: mov rcx, rbx
    rcx = v5615;

    // 0x141e0d40b: sub rcx, r13
    rcx = t69;

    // 0x141e0d40e: sub rcx, rsi
    rcx = t70;

    // 0x141e0d411: sub rcx, rax
    rcx = v5643;

    // 0x141e0d414: sub rcx, r8
    rcx = t71;

    // 0x141e0d421: add rax, rcx
    rax = t72;

    // 0x141e0d424: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2879;

    // 0x141e0d42f: add r9, r8
    r9 = t73;

    // 0x141e0d432: add r9, rax
    r9 = v5690;

    // 0x141e0d43f: sub rcx, r9
    rcx = t74;

    // 0x141e0d442: add r13, qword ptr [rbp - 0xb0]
    r13 = t75;

    // 0x141e0d449: add r13, rdi
    r13 = t76;

    // 0x141e0d44c: add r13, r8
    r13 = t77;

    // 0x141e0d44f: add r13, rax
    r13 = v5732;

    // 0x141e0d45c: add rax, r13
    rax = t78;

    // 0x141e0d46a: add rax, rcx
    rax = v5750;

    // 0x141e0d471: mov rax, qword ptr [rbp - 0x78]
    rax = v3144;

    // 0x141e0d475: or rax, qword ptr [rbp - 0x70]
    rax = t79;

    // 0x141e0d479: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3346;

    // 0x141e0d47d: or rcx, rax
    rcx = t80;

    // 0x141e0d480: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4520;

    // 0x141e0d484: mov eax, esi
    rax = t81;

    // 0x141e0d486: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4468;

    // 0x141e0d48d: and eax, edx
    rax = t82;

    // 0x141e0d48f: add eax, eax
    rax = t83;

    // 0x141e0d491: lea r9d, [rsi + rdx]
    r9 = t84;

    // 0x141e0d495: mov rdi, rsi
    rdi = v5812;

    // 0x141e0d498: mov rsi, rdx
    rsi = v5817;

    // 0x141e0d49b: mov r15d, r9d
    r15 = t84;

    // 0x141e0d49e: sub r9d, eax
    r9 = t85;

    // 0x141e0d4a1: mov rax, rdx
    rax = v5817;

    // 0x141e0d4a4: shr rax, 0x1c
    rax = t86;

    // 0x141e0d4a8: mov rdx, rdi
    rdx = v5839;

    // 0x141e0d4ab: shr rdx, 0x1c
    rdx = t87;

    // 0x141e0d4af: and edx, eax
    rdx = t88;

    // 0x141e0d4b1: or rcx, qword ptr [rbp - 0x50]
    rcx = v5805;

    // 0x141e0d4bf: mov eax, edi
    rax = t89;

    // 0x141e0d4c1: and eax, r8d
    rax = t90;

    // 0x141e0d4c7: mov rax, rsi
    rax = v5841;

    // 0x141e0d4ca: mov r11d, eax
    r11 = t91;

    // 0x141e0d4cd: and r11d, r8d
    r11 = t92;

    // 0x141e0d4d0: and r15d, r8d
    r15 = t93;

    // 0x141e0d4da: and r9d, r8d
    r9 = t94;

    // 0x141e0d4dd: mov rsi, rdi
    rsi = v5839;

    // 0x141e0d4e0: mov r14, rdi
    r14 = v5839;

    // 0x141e0d4e3: shr rsi, 0x1d
    rsi = t95;

    // 0x141e0d4e7: mov ecx, esi
    rcx = t96;

    // 0x141e0d4e9: and ecx, r8d
    rcx = t97;

    // 0x141e0d4ef: mov r10, rax
    r10 = v5918;

    // 0x141e0d4f2: mov rcx, rax
    rcx = v5918;

    // 0x141e0d4f5: shr r10, 0x1d
    r10 = t98;

    // 0x141e0d4f9: mov ebx, r10d
    rbx = t99;

    // 0x141e0d4fc: and ebx, r8d
    rbx = t100;

    // 0x141e0d4ff: lea edi, [rsi + r10]
    rdi = t101;

    // 0x141e0d503: mov r8d, edi
    r8 = t101;

    // 0x141e0d506: sub r8d, edx
    r8 = t102;

    // 0x141e0d50e: seta al
    rax = t103;

    // 0x141e0d517: seta r11b
    r11 = t104;

    // 0x141e0d51b: mov r12, rcx
    r12 = v5985;

    // 0x141e0d51e: shr r12, 0x3a
    r12 = t105;

    // 0x141e0d522: mov r13, r14
    r13 = v5956;

    // 0x141e0d525: shr r14, 0x3a
    r14 = t106;

    // 0x141e0d529: add r14b, r12b
    r14 = t107;

    // 0x141e0d52c: mov r12, r13
    r12 = v6062;

    // 0x141e0d52f: shr r12, 0x39
    r12 = t108;

    // 0x141e0d533: mov r13, rcx
    r13 = v5985;

    // 0x141e0d536: shr r13, 0x39
    r13 = t109;

    // 0x141e0d53a: and r12d, r13d
    r12 = t110;

    // 0x141e0d53d: sub r14b, r12b
    r14 = t111;

    // 0x141e0d540: sub r8d, r11d
    r8 = t112;

    // 0x141e0d543: lea r12d, [r8 + rax]
    r12 = t113;

    // 0x141e0d547: mov r13d, r12d
    r13 = t113;

    // 0x141e0d550: and r13d, r15d
    r13 = t114;

    // 0x141e0d553: shl r12, 0x1d
    r12 = t115;

    // 0x141e0d557: or r12, r9
    r12 = t116;

    // 0x141e0d55a: lea ecx, [rax + rdi]
    rcx = t117;

    // 0x141e0d55d: and ecx, r15d
    rcx = t118;

    // 0x141e0d562: seta bl
    rbx = t119;

    // 0x141e0d565: add esi, eax
    rsi = t120;

    // 0x141e0d56d: sete sil
    rsi = t121;

    // 0x141e0d571: and al, sil
    rax = t122;

    // 0x141e0d574: or al, bl
    rax = t123;

    // 0x141e0d576: add al, r14b
    rax = t124;

    // 0x141e0d57c: seta cl
    rcx = t125;

    // 0x141e0d589: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3926;

    // 0x141e0d590: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4107;

    // 0x141e0d59b: add edx, r11d
    rdx = t126;

    // 0x141e0d59e: neg edx
    rdx = t127;

    // 0x141e0d5a6: sete dl
    rdx = t128;

    // 0x141e0d5a9: and r11b, dl
    r11 = t129;

    // 0x141e0d5ac: or cl, r11b
    rcx = t130;

    // 0x141e0d5af: sub al, cl
    rax = t131;

    // 0x141e0d5b1: movzx eax, al
    rax = t132;

    // 0x141e0d5b4: shl rax, 0x3a
    rax = t133;

    // 0x141e0d5c2: and r12, rcx
    r12 = t134;

    // 0x141e0d5c5: or r12, rax
    r12 = t135;

    // 0x141e0d5c8: mov rax, r12
    rax = v6308;

    // 0x141e0d5cb: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4442;

    // 0x141e0d5d2: sub rax, r13
    rax = t136;

    // 0x141e0d5d5: imul rax, qword ptr [rbp - 0x10]
    rax = t137;

    // 0x141e0d5dc: mov esi, dword ptr [rbp - 0x84]
    rsi = t93;

    // 0x141e0d5e5: seta dl
    rdx = t138;

    // 0x141e0d5e8: add r8d, edx
    r8 = t139;

    // 0x141e0d5eb: mov esi, r8d
    rsi = t139;

    // 0x141e0d5ee: shl r8, 0x1d
    r8 = t140;

    // 0x141e0d5f2: or r8, r9
    r8 = t141;

    // 0x141e0d5fa: and esi, ebx
    rsi = t142;

    // 0x141e0d5fc: add edi, edx
    rdi = t143;

    // 0x141e0d5fe: and edi, ebx
    rdi = t144;

    // 0x141e0d603: seta bl
    rbx = t145;

    // 0x141e0d606: add r10d, edx
    r10 = t146;

    // 0x141e0d610: sete r9b
    r9 = t147;

    // 0x141e0d614: and dl, r9b
    rdx = t148;

    // 0x141e0d617: or dl, bl
    rdx = t149;

    // 0x141e0d619: add dl, r14b
    rdx = t150;

    // 0x141e0d61e: seta bl
    rbx = t151;

    // 0x141e0d621: or bl, r11b
    rbx = t152;

    // 0x141e0d624: and r8, rcx
    r8 = t153;

    // 0x141e0d627: sub dl, bl
    rdx = t154;

    // 0x141e0d629: movzx ecx, dl
    rcx = t155;

    // 0x141e0d62c: shl rcx, 0x3a
    rcx = t156;

    // 0x141e0d630: lea rdx, [rax + r13]
    rdx = t157;

    // 0x141e0d634: sub r8, rdx
    r8 = t158;

    // 0x141e0d637: add r8, rcx
    r8 = t159;

    // 0x141e0d63a: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5039;

    // 0x141e0d641: imul r8, r10
    r8 = v6505;

    // 0x141e0d645: add rdx, r8
    rdx = t160;

    // 0x141e0d648: add r8, rax
    r8 = t161;

    // 0x141e0d655: imul rax, r13
    rax = t162;

    // 0x141e0d659: sub rax, r8
    rax = t163;

    // 0x141e0d65c: neg r8
    r8 = t164;

    // 0x141e0d65f: mov rcx, r8
    rcx = v6549;

    // 0x141e0d662: sub rcx, r13
    rcx = t165;

    // 0x141e0d665: add rcx, qword ptr [rbp - 0x28]
    rcx = v6559;

    // 0x141e0d673: imul rsi, r13
    rsi = t166;

    // 0x141e0d677: mov r15, qword ptr [rbp - 0x98]
    r15 = v5138;

    // 0x141e0d682: add rdx, rax
    rdx = v6519;

    // 0x141e0d685: sub rcx, rax
    rcx = v6567;

    // 0x141e0d688: sub r8, rax
    r8 = v6549;

    // 0x141e0d68b: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6595;

    // 0x141e0d690: add rdx, rcx
    rdx = t167;

    // 0x141e0d693: sub r8, rcx
    r8 = t168;

    // 0x141e0d696: add rsi, r8
    rsi = t169;

    // 0x141e0d699: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5544;

    // 0x141e0d6a4: add rdx, rsi
    rdx = v6615;

    // 0x141e0d6a7: sub r8, rsi
    r8 = v6623;

    // 0x141e0d6c2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3963;

    // 0x141e0d6f4: mov r14, qword ptr [rbp - 0x20]
    r14 = v5758;

    // 0x141e0d6fc: add r8, rdx
    r8 = v6645;

    // 0x141e0d709: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4455;

    // 0x141e0d710: imul rdi, rcx
    rdi = t170;

    // 0x141e0d714: sub rcx, rax
    rcx = v6756;

    // 0x141e0d717: mov dl, byte ptr [rbp - 3]
    rdx = t171;

    // 0x141e0d71a: mov r13b, byte ptr [rbp - 1]
    r13 = t172;

    // 0x141e0d71e: or dl, r13b
    rdx = t173;

    // 0x141e0d727: or rdx, rbx
    rdx = v6639;

    // 0x141e0d72e: sub rdi, rax
    rdi = v6758;

    // 0x141e0d731: add rax, rcx
    rax = v6797;

    // 0x141e0d734: sub rdi, rcx
    rdi = v6801;

    // 0x141e0d73b: add rdi, rax
    rdi = v6809;

    // 0x141e0d74c: mov rax, qword ptr [rbp - 0x100]
    rax = v4481;

    // 0x141e0d753: imul rdi, rax
    rdi = t174;

    // 0x141e0d757: sub rax, rsi
    rax = t175;

    // 0x141e0d75e: sub rdi, rsi
    rdi = t176;

    // 0x141e0d761: sub rdi, rax
    rdi = v6868;

    // 0x141e0d768: add rdi, rax
    rdi = v6864;

    // 0x141e0d76b: add rdi, rsi
    rdi = v6726;

    // 0x141e0d780: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2805;

    // 0x141e0d788: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5880;

    // 0x141e0d79a: mov rax, rdx
    rax = v6927;

    // 0x141e0d7a1: add rax, rdi
    rax = v6921;

    // 0x141e0d7b6: add rcx, rdx
    rcx = v6947;

    // 0x141e0d7bd: add rax, rcx
    rax = v6965;

    // 0x141e0d7c0: sub rdx, rcx
    rdx = v6947;

    // 0x141e0d7e3: add rcx, rdx
    rcx = v6977;

    // 0x141e0d7e6: add r11, rdx
    r11 = v6977;

    // 0x141e0d7e9: add rdi, rdx
    rdi = v6977;

    // 0x141e0d7f0: add rax, rcx
    rax = v7025;

    // 0x141e0d7f3: sub r11, rcx
    r11 = v7009;

    // 0x141e0d7f6: sub rdi, rcx
    rdi = v7017;

    // 0x141e0d7f9: mov rcx, r11
    rcx = v7037;

    // 0x141e0d7fc: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5435;

    // 0x141e0d804: add rax, rcx
    rax = v7057;

    // 0x141e0d807: sub rdi, rcx
    rdi = v7045;

    // 0x141e0d80a: sub r11, rcx
    r11 = v7037;

    // 0x141e0d811: add rax, rdi
    rax = v7085;

    // 0x141e0d814: sub r11, rdi
    r11 = v7077;

    // 0x141e0d81b: add r11, rax
    r11 = v7089;

    // 0x141e0d81e: mov rax, rbx
    rax = v6639;

    // 0x141e0d821: or rax, rdx
    rax = v7055;

    // 0x141e0d824: mov r9, rax
    r9 = v7119;

    // 0x141e0d827: or r9, r14
    r9 = v7126;

    // 0x141e0d82d: mov esi, r13d
    rsi = t177;

    // 0x141e0d830: or sil, bl
    rsi = t178;

    // 0x141e0d833: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3762;

    // 0x141e0d844: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4991;

    // 0x141e0d866: or rcx, r9
    rcx = v7128;

    // 0x141e0d873: imul rdx, rcx
    rdx = v7206;

    // 0x141e0d884: imul rcx, qword ptr [rbp - 0x110]
    rcx = v4494;

    // 0x141e0d890: mov rsi, r10
    rsi = v6513;

    // 0x141e0d893: mov rcx, r10
    rcx = v6513;

    // 0x141e0d896: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4507;

    // 0x141e0d89d: imul rcx, rdx
    rcx = v7241;

    // 0x141e0d8ab: imul rdi, rcx
    rdi = t179;

    // 0x141e0d8af: add rdi, rdx
    rdi = t180;

    // 0x141e0d8bc: imul r10, rdx
    r10 = t181;

    // 0x141e0d8ca: imul rbx, rcx
    rbx = t182;

    // 0x141e0d8ce: add r10, rbx
    r10 = t183;

    // 0x141e0d8d5: add rdi, r10
    rdi = v7253;

    // 0x141e0d8d8: sub rbx, r10
    rbx = v7269;

    // 0x141e0d8db: imul rbx, r9
    rbx = v7293;

    // 0x141e0d8df: add rbx, rdi
    rbx = t184;

    // 0x141e0d8e4: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4590;

    // 0x141e0d8f5: and ecx, dword ptr [rbp - 0x80]
    rcx = t185;

    // 0x141e0d8f8: mov rdi, rsi
    rdi = v7237;

    // 0x141e0d8fb: or rdi, r15
    rdi = v7339;

    // 0x141e0d8fe: or rdi, rcx
    rdi = t186;

    // 0x141e0d901: or rdi, rax
    rdi = t187;

    // 0x141e0d904: mov r9, qword ptr [rbp - 0x40]
    r9 = v4520;

    // 0x141e0d908: sub r9, r12
    r9 = t188;

    // 0x141e0d90b: imul r9, rdi
    r9 = t189;

    // 0x141e0d91d: sub rax, r12
    rax = t190;

    // 0x141e0d920: sub rax, r9
    rax = t191;

    // 0x141e0d92d: add rdi, rax
    rdi = t192;

    // 0x141e0d934: add rdi, r9
    rdi = v7372;

    // 0x141e0d937: add rdi, r12
    rdi = t193;

    // 0x141e0d93e: mov r14, qword ptr [rbp - 0x60]
    r14 = v2818;

    // 0x141e0d942: mov rax, qword ptr [rbp - 0xb8]
    rax = v4533;

    // 0x141e0d949: sub r14, rax
    r14 = t194;

    // 0x141e0d94c: imul r14, qword ptr [rbp - 0x10]
    r14 = t195;

    // 0x141e0d951: lea rdi, [rax + r14]
    rdi = t196;

    // 0x141e0d959: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3451;

    // 0x141e0d95d: sub rcx, rdi
    rcx = t197;

    // 0x141e0d960: imul rcx, rsi
    rcx = v7473;

    // 0x141e0d968: add r14, rcx
    r14 = t198;

    // 0x141e0d96f: neg r14
    r14 = t199;

    // 0x141e0d972: mov rax, r14
    rax = v7515;

    // 0x141e0d983: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4468;

    // 0x141e0d98a: mov eax, r9d
    rax = t200;

    // 0x141e0d98d: and eax, r13d
    rax = t201;

    // 0x141e0d990: add eax, eax
    rax = t202;

    // 0x141e0d992: lea ecx, [r9 + r13]
    rcx = t203;

    // 0x141e0d99c: and ecx, r15d
    rcx = t204;

    // 0x141e0d99f: neg eax
    rax = t205;

    // 0x141e0d9a1: lea r10d, [r9 + rax]
    r10 = t206;

    // 0x141e0d9a5: add r10d, 0x528a95
    r10 = t207;

    // 0x141e0d9ac: and r10d, r15d
    r10 = t208;

    // 0x141e0d9af: mov rdi, r9
    rdi = v7542;

    // 0x141e0d9b2: shr rdi, 0x18
    rdi = t209;

    // 0x141e0d9b6: mov r12, r9
    r12 = v7542;

    // 0x141e0d9b9: shr r12, 0x17
    r12 = t210;

    // 0x141e0d9bd: and r12d, 0x28ea36
    r12 = t211;

    // 0x141e0d9c9: setb dl
    rdx = t212;

    // 0x141e0d9d2: seta r13b
    r13 = t213;

    // 0x141e0d9d6: lea eax, [rdx + rdi]
    rax = t214;

    // 0x141e0d9d9: add eax, 0xff94751b
    rax = t215;

    // 0x141e0d9de: mov esi, eax
    rsi = t215;

    // 0x141e0d9e0: and esi, r15d
    rsi = t216;

    // 0x141e0d9e3: sub eax, r12d
    rax = t217;

    // 0x141e0d9e6: sub eax, r13d
    rax = t218;

    // 0x141e0d9e9: and r15d, eax
    r15 = t219;

    // 0x141e0d9ec: shl rax, 0x18
    rax = t220;

    // 0x141e0d9f0: or r10, rax
    r10 = t221;

    // 0x141e0d9f3: lea eax, [rdx + rdi]
    rax = t222;

    // 0x141e0d9f6: mov rdi, r9
    rdi = v7542;

    // 0x141e0d9f9: shr rdi, 0x30
    rdi = t223;

    // 0x141e0d9fd: shr r9, 0x2f
    r9 = t224;

    // 0x141e0da01: and r9d, 0x1f51d
    r9 = t225;

    // 0x141e0da0f: sete cl
    rcx = t226;

    // 0x141e0da12: and ecx, edx
    rcx = t227;

    // 0x141e0da1c: setb al
    rax = t228;

    // 0x141e0da1f: or eax, ecx
    rax = t229;

    // 0x141e0da23: or r12d, r13d
    r12 = t230;

    // 0x141e0da26: sete cl
    rcx = t231;

    // 0x141e0da29: and ecx, r13d
    rcx = t232;

    // 0x141e0da31: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x141e0da38: mov r15, qword ptr [rbp - 0x30]
    r15 = v5775;

    // 0x141e0da45: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6829;

    // 0x141e0da4e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6896;

    // 0x141e0da62: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7222;

    // 0x141e0da76: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7423;

    // 0x141e0da82: seta dl
    rdx = t233;

    // 0x141e0da85: or edx, ecx
    rdx = t234;

    // 0x141e0da87: add edx, r9d
    rdx = t235;

    // 0x141e0da8a: add eax, edi
    rax = t236;

    // 0x141e0da8c: sub eax, edx
    rax = t237;

    // 0x141e0da98: and rcx, r10
    rcx = t238;

    // 0x141e0da9b: add eax, 0x7a8e
    rax = t239;

    // 0x141e0daa0: shl rax, 0x30
    rax = t240;

    // 0x141e0daa4: add rcx, rax
    rcx = t241;

    // 0x141e0daa7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4533;

    // 0x141e0daae: sub r14, rdx
    r14 = t242;

    // 0x141e0dab1: add r14, rcx
    r14 = t243;

    // 0x141e0dabe: imul rax, rdx
    rax = t244;

    // 0x141e0dac2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7525;

    // 0x141e0dac6: sub r14, rcx
    r14 = v8024;

    // 0x141e0dac9: mov r9, qword ptr [rbp - 0x18]
    r9 = v5435;

    // 0x141e0dacd: imul r14, r9
    r14 = v8040;

    // 0x141e0dad1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7496;

    // 0x141e0dad5: sub rax, rdx
    rax = t245;

    // 0x141e0dad8: sub rax, rcx
    rax = v8056;

    // 0x141e0dadb: add rcx, r14
    rcx = v8050;

    // 0x141e0dade: sub rax, r14
    rax = t246;

    // 0x141e0dae1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7481;

    // 0x141e0dae5: add rsi, qword ptr [rbp - 0x10]
    rsi = t247;

    // 0x141e0dae9: add rdx, rcx
    rdx = t248;

    // 0x141e0daec: add rsi, rcx
    rsi = t249;

    // 0x141e0daef: neg rdx
    rdx = t250;

    // 0x141e0daf2: mov r10, qword ptr [rbp - 0x90]
    r10 = v5544;

    // 0x141e0dafd: sub rax, rdx
    rax = v8080;

    // 0x141e0db00: add rsi, rdx
    rsi = v8106;

    // 0x141e0db03: mov r11, qword ptr [rbp - 0x20]
    r11 = v5758;

    // 0x141e0db0b: add rsi, rax
    rsi = v8136;

    // 0x141e0db16: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4181;

    // 0x141e0db1d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5169;

    // 0x141e0db24: sub rdx, rcx
    rdx = t251;

    // 0x141e0db31: add rax, rdx
    rax = t252;

    // 0x141e0db34: mov r8, qword ptr [rbp - 0x98]
    r8 = v5138;

    // 0x141e0db3f: add rax, rcx
    rax = v8169;

    // 0x141e0db42: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5615;

    // 0x141e0db49: sub rdx, rax
    rdx = t253;

    // 0x141e0db56: add rcx, rdx
    rcx = t254;

    // 0x141e0db5d: add rcx, rax
    rcx = v8197;

    // 0x141e0db6a: sub rax, rcx
    rax = t255;

    // 0x141e0db6d: add rcx, qword ptr [rbp - 0xb0]
    rcx = t256;

    // 0x141e0db7e: add rdx, rcx
    rdx = t257;

    // 0x141e0db85: add rdx, rax
    rdx = v8257;

    // 0x141e0db9a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3364;

    // 0x141e0db9e: imul rax, rcx
    rax = t258;

    // 0x141e0dbac: imul rdx, rcx
    rdx = t259;

    // 0x141e0dbba: add rcx, rdx
    rcx = t260;

    // 0x141e0dbc2: sub rdx, rcx
    rdx = v8298;

    // 0x141e0dbcf: add rsi, rdx
    rsi = t261;

    // 0x141e0dbd2: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v8326;

    // 0x141e0dbda: sub rdx, rsi
    rdx = t262;

    // 0x141e0dbe7: add rdi, rdx
    rdi = t263;

    // 0x141e0dbee: sub rdx, rdi
    rdx = v8338;

    // 0x141e0dbfb: add r8, rdx
    r8 = t264;

    // 0x141e0dbfe: imul r8, r9
    r8 = v8370;

    // 0x141e0dc02: sub rdx, r8
    rdx = t265;

    // 0x141e0dc0f: add r9, rdx
    r9 = t266;

    // 0x141e0dc16: sub rdx, r9
    rdx = v8382;

    // 0x141e0dc23: add r10, rdx
    r10 = t267;

    // 0x141e0dc2a: add rax, qword ptr [rbp - 0x150]
    rax = t268;

    // 0x141e0dc31: add rax, rcx
    rax = v8426;

    // 0x141e0dc34: add rax, rsi
    rax = t269;

    // 0x141e0dc37: add rax, rdi
    rax = v8442;

    // 0x141e0dc3a: add rax, r8
    rax = t270;

    // 0x141e0dc3d: add rax, r9
    rax = v8458;

    // 0x141e0dc40: add rax, r10
    rax = v8466;

    // 0x141e0dc4d: add rcx, rax
    rcx = t271;

    // 0x141e0dc50: add rcx, r15
    rcx = t272;

    // 0x141e0dc5a: pop rbp
    rbp = v2057;

    // 0x1403dcb5c: mov rsp, r12
    rsp = v7844;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6746;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7870;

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
    r9 = v7883;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7109;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7907;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7305;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7931;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8150;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400d1bba: mov rsi, rdx
    rsi = v8582;

    // 0x1400d1bbd: mov r14, rcx
    r14 = v8526;

    // 0x1400d1bca: imul rdx, rax
    rdx = t273;

    // 0x1400d1bce: mov r15, rdx
    r15 = v8714;

    // 0x1400d1bd1: shr r15, 0x20
    r15 = t274;

    // 0x1400d1bd5: mov rcx, rdx
    rcx = v8714;

    // 0x1400d1bd8: shr rcx, 0x3c
    rcx = t275;

    // 0x1400d1bdc: shr r15, cl
    r15 = t276;

    // 0x1400d1bdf: xor r15, rdx
    r15 = t277;

    // 0x1400d1be2: imul r15, rax
    r15 = t278;

    // 0x1400d1be6: xor r15, rsi
    r15 = t279;

    // 0x1400d1bf7: imul rcx, r15
    rcx = t280;

    // 0x1400d1c05: xor rdx, rcx
    rdx = t281;

    // 0x1400d1c11: mov rdi, r9
    rdi = v8556;

    // 0x1400d1c14: mov rbx, r8
    rbx = v8532;

    // 0x1400d1c21: movabs r12, 0xffffffffffff
    r12 = 0xffffffffffff;

    // 0x1400d1c35: imul rax, r15
    rax = t282;

    // 0x1400d1c40: neg rax
    rax = t283;

    // 0x1400d1c51: imul rax, r15
    rax = t284;

    // 0x1400d1c5c: neg rax
    rax = t285;

    // 0x1400d1c5f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1400d1c6d: imul rax, r15
    rax = t286;

    // 0x1400d1c7b: xor r13, rsi
    r13 = t287;

    // 0x1400d1c7e: xor r13, rax
    r13 = t288;

    // 0x1400d1c81: mov r9, rcx
    r9 = v8810;

    // 0x1400d1c84: and r9, r12
    r9 = 0x0;

    // 0x1400d1c87: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400d1c8b: imul rbp, r15
    rbp = t289;

    // 0x1400d1c96: sub rax, rbp
    rax = t290;

    // 0x1400d1c99: mov r8, r13
    r8 = v8845;

    // 0x1400d1c9c: call rax
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t291;
    *(uint8_t*)0x7fff001fee4e = t292;
    *(uint8_t*)0x7fff001fee4d = t293;
    *(uint8_t*)0x7fff001fee4c = t294;
    *(uint8_t*)0x7fff001fee4b = t295;
    *(uint8_t*)0x7fff001fee4a = t296;
    *(uint8_t*)0x7fff001fee49 = t297;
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
    *(uint8_t*)0x7fff001fee77 = t298;
    *(uint8_t*)0x7fff001fee76 = t299;
    *(uint8_t*)0x7fff001fee75 = t300;
    *(uint8_t*)0x7fff001fee74 = t301;
    *(uint8_t*)0x7fff001fee73 = t302;
    *(uint8_t*)0x7fff001fee72 = t303;
    *(uint8_t*)0x7fff001fee71 = t304;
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
    *(uint8_t*)0x7fff001fee97 = t305;
    *(uint8_t*)0x7fff001fee96 = t306;
    *(uint8_t*)0x7fff001fee95 = t307;
    *(uint8_t*)0x7fff001fee94 = t308;
    *(uint8_t*)0x7fff001fee93 = t309;
    *(uint8_t*)0x7fff001fee92 = t310;
    *(uint8_t*)0x7fff001fee91 = t311;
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
    *(uint8_t*)0x7fff001feecf = t312;
    *(uint8_t*)0x7fff001feece = t313;
    *(uint8_t*)0x7fff001feecd = t314;
    *(uint8_t*)0x7fff001feecc = t315;
    *(uint8_t*)0x7fff001feecb = t316;
    *(uint8_t*)0x7fff001feeca = t317;
    *(uint8_t*)0x7fff001feec9 = t318;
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
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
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
    *(uint8_t*)0x7fff001fef2f = t326;
    *(uint8_t*)0x7fff001fef2e = t327;
    *(uint8_t*)0x7fff001fef2d = t328;
    *(uint8_t*)0x7fff001fef2c = t329;
    *(uint8_t*)0x7fff001fef2b = t330;
    *(uint8_t*)0x7fff001fef2a = t331;
    *(uint8_t*)0x7fff001fef29 = t332;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t333;
    *(uint8_t*)0x7fff001fef3e = t334;
    *(uint8_t*)0x7fff001fef3d = t335;
    *(uint8_t*)0x7fff001fef3c = t336;
    *(uint8_t*)0x7fff001fef3b = t337;
    *(uint8_t*)0x7fff001fef3a = t338;
    *(uint8_t*)0x7fff001fef39 = t339;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t340;
    *(uint8_t*)0x7fff001fef46 = t341;
    *(uint8_t*)0x7fff001fef45 = t342;
    *(uint8_t*)0x7fff001fef44 = t343;
    *(uint8_t*)0x7fff001fef43 = t344;
    *(uint8_t*)0x7fff001fef42 = t345;
    *(uint8_t*)0x7fff001fef41 = t346;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t347;
    *(uint8_t*)0x7fff001fef66 = t348;
    *(uint8_t*)0x7fff001fef65 = t349;
    *(uint8_t*)0x7fff001fef64 = t350;
    *(uint8_t*)0x7fff001fef63 = t351;
    *(uint8_t*)0x7fff001fef62 = t352;
    *(uint8_t*)0x7fff001fef61 = t353;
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
    *(uint8_t*)0x7fff001fef97 = t354;
    *(uint8_t*)0x7fff001fef96 = t355;
    *(uint8_t*)0x7fff001fef95 = t356;
    *(uint8_t*)0x7fff001fef94 = t357;
    *(uint8_t*)0x7fff001fef93 = t358;
    *(uint8_t*)0x7fff001fef92 = t359;
    *(uint8_t*)0x7fff001fef91 = t360;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t361;
    *(uint8_t*)0x7fff001fef9e = t362;
    *(uint8_t*)0x7fff001fef9d = t363;
    *(uint8_t*)0x7fff001fef9c = t364;
    *(uint8_t*)0x7fff001fef9b = t365;
    *(uint8_t*)0x7fff001fef9a = t366;
    *(uint8_t*)0x7fff001fef99 = t367;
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
    *(uint8_t*)0x7fff001fefb7 = t368;
    *(uint8_t*)0x7fff001fefb6 = t369;
    *(uint8_t*)0x7fff001fefb5 = t370;
    *(uint8_t*)0x7fff001fefb4 = t371;
    *(uint8_t*)0x7fff001fefb3 = t372;
    *(uint8_t*)0x7fff001fefb2 = t373;
    *(uint8_t*)0x7fff001fefb1 = t374;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044b9e9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410fe91b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410fe92c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e0ca71: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e0ca84: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141e0ca90: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x141e0caae: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3acc5496f1e4a6c7;

    // 0x141e0cab1: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141e0cac1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3acc5496f1e4a6c8;

    // 0x141e0caca: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2853;

    // 0x141e0cae3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2879;

    // 0x141e0cbaa: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3106;

    // 0x141e0cbc3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3144;

    // 0x141e0cbd4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t375;
    *(uint8_t*)0x7fff001fedd6 = t376;
    *(uint8_t*)0x7fff001fedd5 = t377;
    *(uint8_t*)0x7fff001fedd4 = t378;
    *(uint8_t*)0x7fff001fedd3 = t379;
    *(uint8_t*)0x7fff001fedd2 = t380;
    *(uint8_t*)0x7fff001fedd1 = t381;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141e0cc0c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3242;

    // 0x141e0cc53: cmp rbx, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x141e0cc59: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3346;

    // 0x141e0cc65: and ecx, eax
    *(bytes<0>*)<sym> = t383;

    // 0x141e0cc67: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t384;
    *(uint8_t*)0x7fff001fedb6 = t385;
    *(uint8_t*)0x7fff001fedb5 = t386;
    *(uint8_t*)0x7fff001fedb4 = t387;
    *(uint8_t*)0x7fff001fedb3 = t388;
    *(uint8_t*)0x7fff001fedb2 = t389;
    *(uint8_t*)0x7fff001fedb1 = t390;
    *(uint64_t*)0x7fff001fedb0 = v3364;

    // 0x141e0cc7c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5a2981bdcd21401b;

    // 0x141e0cc7f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141e0cc8f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5a2981bdcd21401c;

    // 0x141e0cc95: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3419;

    // 0x141e0ccbb: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141e0cd3a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3451;

    // 0x141e0cd73: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd7;
    *(uint8_t*)0x7fff001fecf6 = 0x7f;
    *(uint8_t*)0x7fff001fecf5 = 0x37;
    *(uint8_t*)0x7fff001fecf4 = 0x7f;
    *(uint8_t*)0x7fff001fecf3 = 0x68;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0x9f;
    *(uint64_t*)0x7fff001fecf0 = v3677;

    // 0x141e0cdba: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x9e;
    *(uint8_t*)0x7fff001fecfe = 0xa;
    *(uint8_t*)0x7fff001fecfd = 0x68;
    *(uint8_t*)0x7fff001fecfc = 0x9;
    *(uint8_t*)0x7fff001fecfb = 0x22;
    *(uint8_t*)0x7fff001fecfa = 0x35;
    *(uint8_t*)0x7fff001fecf9 = 0xb2;
    *(uint64_t*)0x7fff001fecf8 = v3762;

    // 0x141e0ce3e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t391;
    *(uint8_t*)0x7fff001fed56 = t392;
    *(uint8_t*)0x7fff001fed55 = t393;
    *(uint8_t*)0x7fff001fed54 = t394;
    *(uint8_t*)0x7fff001fed53 = t395;
    *(uint8_t*)0x7fff001fed52 = t396;
    *(uint8_t*)0x7fff001fed51 = t397;
    *(uint64_t*)0x7fff001fed50 = v3926;

    // 0x141e0cea4: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v4024;

    // 0x141e0ceeb: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0xd;
    *(uint8_t*)0x7fff001fed61 = 0x1b;
    *(uint64_t*)0x7fff001fed60 = v4107;

    // 0x141e0cf2b: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t398;
    *(uint8_t*)0x7fff001fecee = t399;
    *(uint8_t*)0x7fff001feced = t400;
    *(uint8_t*)0x7fff001fecec = t401;
    *(uint8_t*)0x7fff001feceb = t402;
    *(uint8_t*)0x7fff001fecea = t403;
    *(uint8_t*)0x7fff001fece9 = t404;
    *(uint64_t*)0x7fff001fece8 = v4181;

    // 0x141e0cfcb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x7e;
    *(uint8_t*)0x7fff001fed06 = 0x7e;
    *(uint8_t*)0x7fff001fed05 = 0x7e;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0xf9;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v4369;

    // 0x141e0cffe: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xdd;
    *(uint8_t*)0x7fff001fed86 = 0x9e;
    *(uint8_t*)0x7fff001fed85 = 0x75;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x37;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x12;
    *(uint64_t*)0x7fff001fed80 = v4429;

    // 0x141e0d009: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v4442;

    // 0x141e0d014: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t412;
    *(uint8_t*)0x7fff001fed3e = t413;
    *(uint8_t*)0x7fff001fed3d = t414;
    *(uint8_t*)0x7fff001fed3c = t415;
    *(uint8_t*)0x7fff001fed3b = t416;
    *(uint8_t*)0x7fff001fed3a = t417;
    *(uint8_t*)0x7fff001fed39 = t418;
    *(uint64_t*)0x7fff001fed38 = v4455;

    // 0x141e0d022: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t419;
    *(uint8_t*)0x7fff001fed8e = t420;
    *(uint8_t*)0x7fff001fed8d = t421;
    *(uint8_t*)0x7fff001fed8c = t422;
    *(uint8_t*)0x7fff001fed8b = t423;
    *(uint8_t*)0x7fff001fed8a = t424;
    *(uint8_t*)0x7fff001fed89 = t425;
    *(uint64_t*)0x7fff001fed88 = v4468;

    // 0x141e0d030: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t426;
    *(uint8_t*)0x7fff001fed36 = t427;
    *(uint8_t*)0x7fff001fed35 = t428;
    *(uint8_t*)0x7fff001fed34 = t429;
    *(uint8_t*)0x7fff001fed33 = t430;
    *(uint8_t*)0x7fff001fed32 = t431;
    *(uint8_t*)0x7fff001fed31 = t432;
    *(uint64_t*)0x7fff001fed30 = v4481;

    // 0x141e0d03e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t433;
    *(uint8_t*)0x7fff001fed26 = t434;
    *(uint8_t*)0x7fff001fed25 = t435;
    *(uint8_t*)0x7fff001fed24 = t436;
    *(uint8_t*)0x7fff001fed23 = t437;
    *(uint8_t*)0x7fff001fed22 = t438;
    *(uint8_t*)0x7fff001fed21 = t439;
    *(uint64_t*)0x7fff001fed20 = v4494;

    // 0x141e0d04c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t440;
    *(uint8_t*)0x7fff001fed1e = t441;
    *(uint8_t*)0x7fff001fed1d = t442;
    *(uint8_t*)0x7fff001fed1c = t443;
    *(uint8_t*)0x7fff001fed1b = t444;
    *(uint8_t*)0x7fff001fed1a = t445;
    *(uint8_t*)0x7fff001fed19 = t446;
    *(uint64_t*)0x7fff001fed18 = v4507;

    // 0x141e0d05a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t447;
    *(uint8_t*)0x7fff001fedf6 = t448;
    *(uint8_t*)0x7fff001fedf5 = t449;
    *(uint8_t*)0x7fff001fedf4 = t450;
    *(uint8_t*)0x7fff001fedf3 = t451;
    *(uint8_t*)0x7fff001fedf2 = t452;
    *(uint8_t*)0x7fff001fedf1 = t453;
    *(uint64_t*)0x7fff001fedf0 = v4520;

    // 0x141e0d065: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v4533;

    // 0x141e0d07b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4550;

    // 0x141e0d098: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x6;
    *(uint8_t*)0x7fff001fed16 = 0x8f;
    *(uint8_t*)0x7fff001fed15 = 0x70;
    *(uint8_t*)0x7fff001fed14 = 0x73;
    *(uint8_t*)0x7fff001fed13 = 0xce;
    *(uint8_t*)0x7fff001fed12 = 0xd;
    *(uint8_t*)0x7fff001fed11 = 0xd5;
    *(uint64_t*)0x7fff001fed10 = v4590;

    // 0x141e0d0c9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4650;

    // 0x141e0d18c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x5d;
    *(uint8_t*)0x7fff001fed46 = 0xd1;
    *(uint8_t*)0x7fff001fed45 = 0xe1;
    *(uint8_t*)0x7fff001fed44 = 0x1f;
    *(uint8_t*)0x7fff001fed43 = 0xa4;
    *(uint8_t*)0x7fff001fed42 = 0xa7;
    *(uint8_t*)0x7fff001fed41 = 0x1e;
    *(uint64_t*)0x7fff001fed40 = v4873;

    // 0x141e0d1cf: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x23;
    *(uint8_t*)0x7fff001fed4e = 0x1f;
    *(uint8_t*)0x7fff001fed4d = 0x71;
    *(uint8_t*)0x7fff001fed4c = 0xe3;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0x72;
    *(uint8_t*)0x7fff001fed49 = 0x8b;
    *(uint64_t*)0x7fff001fed48 = v4951;

    // 0x141e0d1f0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x29;
    *(uint8_t*)0x7fff001fed5e = 0xac;
    *(uint8_t*)0x7fff001fed5d = 0x12;
    *(uint8_t*)0x7fff001fed5c = 0xd3;
    *(uint8_t*)0x7fff001fed5b = 0xce;
    *(uint8_t*)0x7fff001fed5a = 0xf4;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v4991;

    // 0x141e0d1fc: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x141e0d202: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3963;

    // 0x141e0d20d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5039;

    // 0x141e0d265: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5138;

    // 0x141e0d276: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xef;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0x93;
    *(uint8_t*)0x7fff001fed0c = 0xc8;
    *(uint8_t*)0x7fff001fed0b = 0x6a;
    *(uint8_t*)0x7fff001fed0a = 0x11;
    *(uint8_t*)0x7fff001fed09 = 0x38;
    *(uint64_t*)0x7fff001fed08 = v5169;

    // 0x141e0d368: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5435;

    // 0x141e0d3b5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f94731aa52a7cae;

    // 0x141e0d3cb: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5544;

    // 0x141e0d401: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xb8;
    *(uint8_t*)0x7fff001fed2e = 0x2a;
    *(uint8_t*)0x7fff001fed2d = 0xc2;
    *(uint8_t*)0x7fff001fed2c = 0xe8;
    *(uint8_t*)0x7fff001fed2b = 0xc6;
    *(uint8_t*)0x7fff001fed2a = 0x92;
    *(uint8_t*)0x7fff001fed29 = 0xa7;
    *(uint64_t*)0x7fff001fed28 = v5615;

    // 0x141e0d462: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5758;

    // 0x141e0d46d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v5775;

    // 0x141e0d484: mov eax, esi
    *(bytes<0>*)<sym> = t468;

    // 0x141e0d48d: and eax, edx
    *(bytes<0>*)<sym> = t469;

    // 0x141e0d48f: add eax, eax
    *(bytes<0>*)<sym> = t470;

    // 0x141e0d491: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t471;

    // 0x141e0d49e: sub r9d, eax
    *(bytes<0>*)<sym> = t472;

    // 0x141e0d4af: and edx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x141e0d4b5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
    *(uint64_t*)0x7fff001fee20 = v5880;

    // 0x141e0d4bf: mov eax, edi
    *(bytes<0>*)<sym> = t481;

    // 0x141e0d4c1: and eax, r8d
    *(bytes<0>*)<sym> = t482;

    // 0x141e0d4c4: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t483;
    *(uint8_t*)0x7fff001fedc2 = t484;
    *(uint8_t*)0x7fff001fedc1 = t485;
    *(uint32_t*)0x7fff001fedc0 = v5903;

    // 0x141e0d4ca: mov r11d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x141e0d4cd: and r11d, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x141e0d4d0: and r15d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x141e0d4d3: mov dword ptr [rbp - 0x84], r15d
    *(uint8_t*)0x7fff001fedaf = t489;
    *(uint8_t*)0x7fff001fedae = t490;
    *(uint8_t*)0x7fff001fedad = t491;
    *(uint8_t*)0x7fff001fedac = t492;
    *(uint32_t*)0x7fff001fedac = v5931;

    // 0x141e0d4da: and r9d, r8d
    *(bytes<0>*)<sym> = t493;

    // 0x141e0d4e7: mov ecx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x141e0d4e9: and ecx, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x141e0d4ec: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint32_t*)0x7fff001fedb8 = v5968;

    // 0x141e0d4f9: mov ebx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x141e0d4fc: and ebx, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x141e0d4ff: lea edi, [rsi + r10]
    *(bytes<0>*)<sym> = t501;

    // 0x141e0d506: sub r8d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x141e0d50b: cmp r11d, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x141e0d514: cmp r9d, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x141e0d53a: and r12d, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x141e0d540: sub r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x141e0d543: lea r12d, [r8 + rax]
    *(bytes<0>*)<sym> = t507;

    // 0x141e0d550: and r13d, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x141e0d55a: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t509;

    // 0x141e0d55d: and ecx, r15d
    *(bytes<0>*)<sym> = t510;

    // 0x141e0d560: cmp ebx, ecx
    *(bytes<0>*)<sym> = t511;

    // 0x141e0d565: add esi, eax
    *(bytes<0>*)<sym> = t512;

    // 0x141e0d567: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t513;

    // 0x141e0d579: cmp r13d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x141e0d597: mov qword ptr [rsi + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v6226;

    // 0x141e0d59b: add edx, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x141e0d59e: neg edx
    *(bytes<0>*)<sym> = t516;

    // 0x141e0d5a0: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t517;

    // 0x141e0d5b1: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x141e0d5e2: cmp dword ptr [rbp - 0x70], esi
    *(bytes<0>*)<sym> = t520;

    // 0x141e0d5e8: add r8d, edx
    *(bytes<0>*)<sym> = t521;

    // 0x141e0d5fa: and esi, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x141e0d5fc: add edi, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141e0d5fe: and edi, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x141e0d600: cmp dword ptr [rbp - 0x78], edi
    *(bytes<0>*)<sym> = t525;

    // 0x141e0d606: add r10d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x141e0d609: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t527;

    // 0x141e0d61c: cmp esi, edi
    *(bytes<0>*)<sym> = t528;

    // 0x141e0d629: movzx ecx, dl
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x141e0d73e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6829;

    // 0x141e0d76e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v6896;

    // 0x141e0d82d: mov esi, r13d
    *(bytes<0>*)<sym> = t531;

    // 0x141e0d88c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t532;
    *(uint8_t*)0x7fff001fedee = t533;
    *(uint8_t*)0x7fff001feded = t534;
    *(uint8_t*)0x7fff001fedec = t535;
    *(uint8_t*)0x7fff001fedeb = t536;
    *(uint8_t*)0x7fff001fedea = t537;
    *(uint8_t*)0x7fff001fede9 = t538;
    *(uint64_t*)0x7fff001fede8 = v7222;

    // 0x141e0d8f5: and ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t539;

    // 0x141e0d93a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t540;
    *(uint8_t*)0x7fff001fedfe = t541;
    *(uint8_t*)0x7fff001fedfd = t542;
    *(uint8_t*)0x7fff001fedfc = t543;
    *(uint8_t*)0x7fff001fedfb = t544;
    *(uint8_t*)0x7fff001fedfa = t545;
    *(uint8_t*)0x7fff001fedf9 = t546;
    *(uint64_t*)0x7fff001fedf8 = v7423;

    // 0x141e0d955: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v7458;

    // 0x141e0d964: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t554;
    *(uint8_t*)0x7fff001fedce = t555;
    *(uint8_t*)0x7fff001fedcd = t556;
    *(uint8_t*)0x7fff001fedcc = t557;
    *(uint8_t*)0x7fff001fedcb = t558;
    *(uint8_t*)0x7fff001fedca = t559;
    *(uint8_t*)0x7fff001fedc9 = t560;
    *(uint64_t*)0x7fff001fedc8 = v7481;

    // 0x141e0d96b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t561;
    *(uint8_t*)0x7fff001fedd6 = t562;
    *(uint8_t*)0x7fff001fedd5 = t563;
    *(uint8_t*)0x7fff001fedd4 = t564;
    *(uint8_t*)0x7fff001fedd3 = t565;
    *(uint8_t*)0x7fff001fedd2 = t566;
    *(uint8_t*)0x7fff001fedd1 = t567;
    *(uint64_t*)0x7fff001fedd0 = v7496;

    // 0x141e0d979: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7525;

    // 0x141e0d98a: mov eax, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x141e0d98d: and eax, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x141e0d990: add eax, eax
    *(bytes<0>*)<sym> = t570;

    // 0x141e0d992: lea ecx, [r9 + r13]
    *(bytes<0>*)<sym> = t571;

    // 0x141e0d99c: and ecx, r15d
    *(bytes<0>*)<sym> = t572;

    // 0x141e0d99f: neg eax
    *(bytes<0>*)<sym> = t573;

    // 0x141e0d9a1: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t574;

    // 0x141e0d9a5: add r10d, 0x528a95
    *(bytes<0>*)<sym> = t575;

    // 0x141e0d9ac: and r10d, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x141e0d9bd: and r12d, 0x28ea36
    *(bytes<0>*)<sym> = t577;

    // 0x141e0d9c6: cmp ecx, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x141e0d9cf: cmp r10d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x141e0d9d6: lea eax, [rdx + rdi]
    *(bytes<0>*)<sym> = t580;

    // 0x141e0d9d9: add eax, 0xff94751b
    *(bytes<0>*)<sym> = t581;

    // 0x141e0d9e0: and esi, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x141e0d9e3: sub eax, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x141e0d9e6: sub eax, r13d
    *(bytes<0>*)<sym> = t584;

    // 0x141e0d9e9: and r15d, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141e0d9f3: lea eax, [rdx + rdi]
    *(bytes<0>*)<sym> = t580;

    // 0x141e0da01: and r9d, 0x1f51d
    *(bytes<0>*)<sym> = t586;

    // 0x141e0da0a: test eax, 0xffffff
    *(bytes<0>*)<sym> = t587;

    // 0x141e0da12: and ecx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x141e0da16: cmp esi, 0x94751b
    *(bytes<0>*)<sym> = t589;

    // 0x141e0da1f: or eax, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x141e0da23: or r12d, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x141e0da29: and ecx, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x141e0da2e: cmp r15d, esi
    *(bytes<0>*)<sym> = t593;

    // 0x141e0da3c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t594;
    *(uint8_t*)0x7fff001fee46 = t595;
    *(uint8_t*)0x7fff001fee45 = t596;
    *(uint8_t*)0x7fff001fee44 = t597;
    *(uint8_t*)0x7fff001fee43 = t598;
    *(uint8_t*)0x7fff001fee42 = t599;
    *(uint8_t*)0x7fff001fee41 = t600;
    *(uint64_t*)0x7fff001fee40 = v7846;

    // 0x141e0da40: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t601;
    *(uint8_t*)0x7fff001fee4e = t602;
    *(uint8_t*)0x7fff001fee4d = t603;
    *(uint8_t*)0x7fff001fee4c = t604;
    *(uint8_t*)0x7fff001fee4b = t605;
    *(uint8_t*)0x7fff001fee4a = t606;
    *(uint8_t*)0x7fff001fee49 = t607;
    *(uint64_t*)0x7fff001fee48 = v6746;

    // 0x141e0da49: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7870;

    // 0x141e0da52: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v7883;

    // 0x141e0da5a: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7109;

    // 0x141e0da66: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t608;
    *(uint8_t*)0x7fff001fef3e = t609;
    *(uint8_t*)0x7fff001fef3d = t610;
    *(uint8_t*)0x7fff001fef3c = t611;
    *(uint8_t*)0x7fff001fef3b = t612;
    *(uint8_t*)0x7fff001fef3a = t613;
    *(uint8_t*)0x7fff001fef39 = t614;
    *(uint64_t*)0x7fff001fef38 = v7907;

    // 0x141e0da6e: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t615;
    *(uint8_t*)0x7fff001fef66 = t616;
    *(uint8_t*)0x7fff001fef65 = t617;
    *(uint8_t*)0x7fff001fef64 = t618;
    *(uint8_t*)0x7fff001fef63 = t619;
    *(uint8_t*)0x7fff001fef62 = t620;
    *(uint8_t*)0x7fff001fef61 = t621;
    *(uint64_t*)0x7fff001fef60 = v7305;

    // 0x141e0da7a: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t622;
    *(uint8_t*)0x7fff001fef9e = t623;
    *(uint8_t*)0x7fff001fef9d = t624;
    *(uint8_t*)0x7fff001fef9c = t625;
    *(uint8_t*)0x7fff001fef9b = t626;
    *(uint8_t*)0x7fff001fef9a = t627;
    *(uint8_t*)0x7fff001fef99 = t628;
    *(uint64_t*)0x7fff001fef98 = v7931;

    // 0x141e0da85: or edx, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x141e0da87: add edx, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x141e0da8a: add eax, edi
    *(bytes<0>*)<sym> = t631;

    // 0x141e0da8c: sub eax, edx
    *(bytes<0>*)<sym> = t632;

    // 0x141e0da9b: add eax, 0x7a8e
    *(bytes<0>*)<sym> = t633;

    // 0x141e0db0e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v8150;

    // 0x141e0db88: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t641;
    *(uint8_t*)0x7fff001fefde = t642;
    *(uint8_t*)0x7fff001fefdd = t643;
    *(uint8_t*)0x7fff001fefdc = t644;
    *(uint8_t*)0x7fff001fefdb = t645;
    *(uint8_t*)0x7fff001fefda = t646;
    *(uint8_t*)0x7fff001fefd9 = t647;
    *(uint64_t*)0x7fff001fefd8 = v8269;

    // 0x1403dcb5f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1403dcb64;

    // 0x1403dcb6c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1403dcb70;

    // 0x1400d1baa: push r15
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v8562;

    // 0x1400d1bac: push r14
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v8538;

    // 0x1400d1bae: push r13
    *(uint8_t*)0x7fff001fefe7 = t662;
    *(uint8_t*)0x7fff001fefe6 = t663;
    *(uint8_t*)0x7fff001fefe5 = t664;
    *(uint8_t*)0x7fff001fefe4 = t665;
    *(uint8_t*)0x7fff001fefe3 = t666;
    *(uint8_t*)0x7fff001fefe2 = t667;
    *(uint8_t*)0x7fff001fefe1 = t668;
    *(uint64_t*)0x7fff001fefe0 = v8560;

    // 0x1400d1bb0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8536;

    // 0x1400d1bb2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t669;
    *(uint8_t*)0x7fff001fefd6 = t670;
    *(uint8_t*)0x7fff001fefd5 = t671;
    *(uint8_t*)0x7fff001fefd4 = t672;
    *(uint8_t*)0x7fff001fefd3 = t673;
    *(uint8_t*)0x7fff001fefd2 = t674;
    *(uint8_t*)0x7fff001fefd1 = t675;
    *(uint64_t*)0x7fff001fefd0 = v8546;

    // 0x1400d1bb3: push rdi
    *(uint8_t*)0x7fff001fefcf = t676;
    *(uint8_t*)0x7fff001fefce = t677;
    *(uint8_t*)0x7fff001fefcd = t678;
    *(uint8_t*)0x7fff001fefcc = t679;
    *(uint8_t*)0x7fff001fefcb = t680;
    *(uint8_t*)0x7fff001fefca = t681;
    *(uint8_t*)0x7fff001fefc9 = t682;
    *(uint64_t*)0x7fff001fefc8 = v8578;

    // 0x1400d1bb4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t683;
    *(uint8_t*)0x7fff001fefc6 = t684;
    *(uint8_t*)0x7fff001fefc5 = t685;
    *(uint8_t*)0x7fff001fefc4 = t686;
    *(uint8_t*)0x7fff001fefc3 = t687;
    *(uint8_t*)0x7fff001fefc2 = t688;
    *(uint8_t*)0x7fff001fefc1 = t689;
    *(uint64_t*)0x7fff001fefc0 = v8568;

    // 0x1400d1bb5: push rbx
    *(uint8_t*)0x7fff001fefbf = t690;
    *(uint8_t*)0x7fff001fefbe = t691;
    *(uint8_t*)0x7fff001fefbd = t692;
    *(uint8_t*)0x7fff001fefbc = t693;
    *(uint8_t*)0x7fff001fefbb = t694;
    *(uint8_t*)0x7fff001fefba = t695;
    *(uint8_t*)0x7fff001fefb9 = t696;
    *(uint64_t*)0x7fff001fefb8 = v8576;

    // 0x1400d1c08: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400d1c9c: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x1c;
    *(uint64_t*)0x7fff001fef58 = 0x1400d1c9e;

    // 0x6f94ed83b95b51fe: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t697;
    *(uint8_t*)0x6f94ed83b95b51fe = t697;

    // 0x6f94ed83b95b5200: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t698;
    *(uint8_t*)0x6f94ed83b95b51fe = t698;

    // 0x6f94ed83b95b5202: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t699;
    *(uint8_t*)0x6f94ed83b95b51fe = t699;

    // 0x6f94ed83b95b5204: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t700;
    *(uint8_t*)0x6f94ed83b95b51fe = t700;

    // 0x6f94ed83b95b5206: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t701;
    *(uint8_t*)0x6f94ed83b95b51fe = t701;

    // 0x6f94ed83b95b5208: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t702;
    *(uint8_t*)0x6f94ed83b95b51fe = t702;

    // 0x6f94ed83b95b520a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t703;
    *(uint8_t*)0x6f94ed83b95b51fe = t703;

    // 0x6f94ed83b95b520c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t704;
    *(uint8_t*)0x6f94ed83b95b51fe = t704;

    // 0x6f94ed83b95b520e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t705;
    *(uint8_t*)0x6f94ed83b95b51fe = t705;

    // 0x6f94ed83b95b5210: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t706;
    *(uint8_t*)0x6f94ed83b95b51fe = t706;

    // 0x6f94ed83b95b5212: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t707;
    *(uint8_t*)0x6f94ed83b95b51fe = t707;

    // 0x6f94ed83b95b5214: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t708;
    *(uint8_t*)0x6f94ed83b95b51fe = t708;

    // 0x6f94ed83b95b5216: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t709;
    *(uint8_t*)0x6f94ed83b95b51fe = t709;

    // 0x6f94ed83b95b5218: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t710;
    *(uint8_t*)0x6f94ed83b95b51fe = t710;

    // 0x6f94ed83b95b521a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t711;
    *(uint8_t*)0x6f94ed83b95b51fe = t711;

    // 0x6f94ed83b95b521c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t712;
    *(uint8_t*)0x6f94ed83b95b51fe = t712;

    // 0x6f94ed83b95b521e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t713;
    *(uint8_t*)0x6f94ed83b95b51fe = t713;

    // 0x6f94ed83b95b5220: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t714;
    *(uint8_t*)0x6f94ed83b95b51fe = t714;

    // 0x6f94ed83b95b5222: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t715;
    *(uint8_t*)0x6f94ed83b95b51fe = t715;

    // 0x6f94ed83b95b5224: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t716;
    *(uint8_t*)0x6f94ed83b95b51fe = t716;

    // 0x6f94ed83b95b5226: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t717;
    *(uint8_t*)0x6f94ed83b95b51fe = t717;

    // 0x6f94ed83b95b5228: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t718;
    *(uint8_t*)0x6f94ed83b95b51fe = t718;

    // 0x6f94ed83b95b522a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t719;
    *(uint8_t*)0x6f94ed83b95b51fe = t719;

    // 0x6f94ed83b95b522c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t720;
    *(uint8_t*)0x6f94ed83b95b51fe = t720;

    // 0x6f94ed83b95b522e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t721;
    *(uint8_t*)0x6f94ed83b95b51fe = t721;

    // 0x6f94ed83b95b5230: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t722;
    *(uint8_t*)0x6f94ed83b95b51fe = t722;

    // 0x6f94ed83b95b5232: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t723;
    *(uint8_t*)0x6f94ed83b95b51fe = t723;

    // 0x6f94ed83b95b5234: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t724;
    *(uint8_t*)0x6f94ed83b95b51fe = t724;

    // 0x6f94ed83b95b5236: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t725;
    *(uint8_t*)0x6f94ed83b95b51fe = t725;

    // 0x6f94ed83b95b5238: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t726;
    *(uint8_t*)0x6f94ed83b95b51fe = t726;

    // 0x6f94ed83b95b523a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t727;
    *(uint8_t*)0x6f94ed83b95b51fe = t727;

    // 0x6f94ed83b95b523c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t728;
    *(uint8_t*)0x6f94ed83b95b51fe = t728;

    // 0x6f94ed83b95b523e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t729;
    *(uint8_t*)0x6f94ed83b95b51fe = t729;

    // 0x6f94ed83b95b5240: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t730;
    *(uint8_t*)0x6f94ed83b95b51fe = t730;

    // 0x6f94ed83b95b5242: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t731;
    *(uint8_t*)0x6f94ed83b95b51fe = t731;

    // 0x6f94ed83b95b5244: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t732;
    *(uint8_t*)0x6f94ed83b95b51fe = t732;

    // 0x6f94ed83b95b5246: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t733;
    *(uint8_t*)0x6f94ed83b95b51fe = t733;

    // 0x6f94ed83b95b5248: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t734;
    *(uint8_t*)0x6f94ed83b95b51fe = t734;

    // 0x6f94ed83b95b524a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t735;
    *(uint8_t*)0x6f94ed83b95b51fe = t735;

    // 0x6f94ed83b95b524c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t736;
    *(uint8_t*)0x6f94ed83b95b51fe = t736;

    // 0x6f94ed83b95b524e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t737;
    *(uint8_t*)0x6f94ed83b95b51fe = t737;

    // 0x6f94ed83b95b5250: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t738;
    *(uint8_t*)0x6f94ed83b95b51fe = t738;

    // 0x6f94ed83b95b5252: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t739;
    *(uint8_t*)0x6f94ed83b95b51fe = t739;
```
