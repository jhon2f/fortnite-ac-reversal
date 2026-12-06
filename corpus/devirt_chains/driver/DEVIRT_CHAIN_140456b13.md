# Devirtualized pseudocode — chain driver_140456b13

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456b13` |
| seed | `0x87b330a54ecec2f4` |
| insns_emulated | `3434` |
| expected_insns | `793` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x743e46cfcaec76b7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 798 |
| raw mem_writes | 6195 |
| stmts after lifting | 2045 |
| constant-only writes before fold | 1104 |
| constant-only writes after fold  | 1104 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 567 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x3872fa404f7f56c5
   rcx = 0x0
   rdx = 0xc375630b0661b743
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x743e46cfcaec76b9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2975)
    t2 = zext<?>(v2978)
    t3 = zext<?>(v2986)
    t4 = zext<?>(v2995)
    t5 = zext<?>(v2998)
    t6 = zext<?>(v3007)
    t7 = zext<?>(v3020)
    t8 = zext<?>(v3028)
    t9 = zext<?>(v3037)
   t10 = zext<?>(v3040)
   t11 = zext<?>(v3051)
   t12 = zext<?>(v3062)
   t13 = zext<?>(v3076)
   t14 = zext<?>(v3086)
   t15 = zext<?>(v3094)
   t16 = zext<?>(v3102)
   t17 = concat(0x0, (((~(v3121) & ~(v3125)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3159)
   t20 = zext<?>(v3162)
   t21 = (v3171 << 0x1e)
   t22 = (v3103 | v3173)
   t23 = (v3187 >> 0x1e)
   t24 = zext<?>(v3207)
   t25 = zext<?>(v3215)
   t26 = zext<?>(v3224)
   t27 = zext<?>(v3249)
   t28 = (v2792 >> 0x1d)
   t29 = zext<?>(v3276)
   t30 = zext<?>(v3279)
   t31 = zext<?>(v3289)
   t32 = concat(0x0, (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3315)
   t34 = zext<?>(v3331)
   t35 = zext<?>(v3340)
   t36 = zext<?>(v3349)
   t37 = concat(extract<63:8>(v3163), (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3368)
   t39 = zext<?>(v3377)
   t40 = zext<?>(v3386)
   t41 = concat(extract<63:8>(v3387), ((v3401 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421)))
   t45 = concat(0x0, -(((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421))))
   t46 = zext<?>(v3444)
   t47 = (v3445 << 0x3c)
   t48 = (v3180 & v3454)
   t49 = (v3456 | v3447)
   t50 = zext<?>(v3843)
   t51 = (v3857 * v3844)
   t52 = (v3859 + v2057)
   t53 = (v5592 * v5588)
   t54 = (v5598 * v5588)
   t55 = (v5594 + v5586)
   t56 = (v5612 - v5586)
   t57 = (v5614 + v3463)
   t58 = (v5604 + v5632)
   t59 = (v5600 - v5632)
   t60 = (v5701 * v5697)
   t61 = (v5703 + v5695)
   t62 = (v5715 - v5695)
   t63 = (v5725 * v5697)
   t64 = (v5717 + v5727)
   t65 = (v5707 + v5739)
   t66 = (v5727 - v5739)
   t67 = zext<?>(v5805)
   t68 = concat(0x0, ((v5824 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5834)
   t70 = zext<?>(v5845)
   t71 = zext<?>(v5852)
   t72 = zext<?>(v5860)
   t73 = zext<?>(v5869)
   t74 = zext<?>(v5872)
   t75 = zext<?>(v5881)
   t76 = (v5873 << 0x1e)
   t77 = (v5896 | v5889)
   t78 = (v5907 >> 0x3c)
   t79 = (v5905 >> 0x3b)
   t80 = concat(extract<63:8>(v5916), (extract<7:0>(v5916) & 0xa))
   t81 = concat(0x186539, ((v5932 == 1) ? 0x1 : 0x0))
   t82 = concat(0x43235, ((v5945 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)))
   t84 = concat(0x0, ((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)))
   t85 = concat(0x43235, (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6010)
   t87 = zext<?>(v6018)
   t88 = concat(extract<63:8>(v5685), ((v6032 == 1) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v5870), ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)))
   t90 = concat(extract<63:8>(v5870), (((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v5870), ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa)))
   t92 = concat(0x0, (((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)))
   t93 = concat(0x0, ((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))))
   t94 = (v5898 & v6073)
   t95 = concat(0x0, (((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))) + 0x5))
   t96 = zext<?>(v6091)
   t97 = (v6092 << 0x3c)
   t98 = (v6075 | v6094)
   t99 = concat(extract<63:8>(v6094), 0xf9)
  t100 = concat(extract<63:8>(v6094), 0x6)
  t101 = (v6101 >> 0x2)
  t102 = (v6168 - v6121)
  t103 = (v6203 * v3844)
  t104 = (v6218 + v6205)
  t105 = (v6241 - v6121)
  t106 = (v6304 * v6300)
  t107 = (v6306 + v6298)
  t108 = (v6318 - v6298)
  t109 = (v6328 * v6300)
  t110 = (v6320 + v6330)
  t111 = (v6310 + v6344)
  t112 = (v6330 - v6344)
  t113 = (v6806 << 0x2)
  t114 = (v6962 | v6776)
  t115 = (v6978 * v6976)
  t116 = (v6984 >> 0x20)
  t117 = (v6993 >> 0x3c)
  t118 = (v6986 >> (zext<64>(extract<7:0>(v6995)) & 0x3f))
  t119 = (v7002 ^ v6980)
  t120 = (v7009 * v6976)
  t121 = (v7016 ^ v6969)
  t122 = zext<?>(v7029)
  t123 = zext<?>(v7044)
  t124 = zext<?>(v7056)
  t125 = zext<?>(v7071)
  t126 = zext<?>(v7115)
  t127 = (v7131 * v7020)
  t128 = (v6969 ^ v7137)
  t129 = (v7139 ^ v7133)
  t130 = (v7153 * v7020)
  t131 = (v7159 - v7155)
  t132 = extract<63:56>(v2048)
  t133 = extract<55:48>(v2048)
  t134 = extract<47:40>(v2048)
  t135 = extract<39:32>(v2048)
  t136 = extract<31:24>(v2048)
  t137 = extract<23:16>(v2048)
  t138 = extract<15:8>(v2048)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2054)
  t147 = extract<55:48>(v2054)
  t148 = extract<47:40>(v2054)
  t149 = extract<39:32>(v2054)
  t150 = extract<31:24>(v2054)
  t151 = extract<23:16>(v2054)
  t152 = extract<15:8>(v2054)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2056)
  t161 = extract<55:48>(v2056)
  t162 = extract<47:40>(v2056)
  t163 = extract<39:32>(v2056)
  t164 = extract<31:24>(v2056)
  t165 = extract<23:16>(v2056)
  t166 = extract<15:8>(v2056)
  t167 = extract<63:56>(v2051)
  t168 = extract<55:48>(v2051)
  t169 = extract<47:40>(v2051)
  t170 = extract<39:32>(v2051)
  t171 = extract<31:24>(v2051)
  t172 = extract<23:16>(v2051)
  t173 = extract<15:8>(v2051)
  t174 = extract<63:56>(v2053)
  t175 = extract<55:48>(v2053)
  t176 = extract<47:40>(v2053)
  t177 = extract<39:32>(v2053)
  t178 = extract<31:24>(v2053)
  t179 = extract<23:16>(v2053)
  t180 = extract<15:8>(v2053)
  t181 = extract<63:56>(v2055)
  t182 = extract<55:48>(v2055)
  t183 = extract<47:40>(v2055)
  t184 = extract<39:32>(v2055)
  t185 = extract<31:24>(v2055)
  t186 = extract<23:16>(v2055)
  t187 = extract<15:8>(v2055)
  t188 = extract<63:56>(v2057)
  t189 = extract<55:48>(v2057)
  t190 = extract<47:40>(v2057)
  t191 = extract<39:32>(v2057)
  t192 = extract<31:24>(v2057)
  t193 = extract<23:16>(v2057)
  t194 = extract<15:8>(v2057)
  t195 = extract<63:56>(v2403)
  t196 = extract<55:48>(v2403)
  t197 = extract<47:40>(v2403)
  t198 = extract<39:32>(v2403)
  t199 = extract<31:24>(v2403)
  t200 = extract<23:16>(v2403)
  t201 = extract<15:8>(v2403)
  t202 = extract<63:56>(v2059)
  t203 = extract<55:48>(v2059)
  t204 = extract<47:40>(v2059)
  t205 = extract<39:32>(v2059)
  t206 = extract<31:24>(v2059)
  t207 = extract<23:16>(v2059)
  t208 = extract<15:8>(v2059)
  t209 = extract<63:56>(v2049)
  t210 = extract<55:48>(v2049)
  t211 = extract<47:40>(v2049)
  t212 = extract<39:32>(v2049)
  t213 = extract<31:24>(v2049)
  t214 = extract<23:16>(v2049)
  t215 = extract<15:8>(v2049)
  t216 = extract<31:0>(v2792)
  t217 = (v2975 & 0x43235a5)
  t218 = (v2978 + v2978)
  t219 = (v2995 - v2986)
  t220 = (v2998 + 0x43235a5)
  t221 = (v3007 | 0x3)
  t222 = -(v2986)
  t223 = extract<31:0>((v2792 + v3029))
  t224 = (v3037 + 0x43235a8)
  t225 = (v3040 - v3020)
  t226 = extract<63:56>(v2792)
  t227 = extract<55:48>(v2792)
  t228 = extract<47:40>(v2792)
  t229 = extract<39:32>(v2792)
  t230 = extract<31:24>(v2792)
  t231 = extract<23:16>(v2792)
  t232 = extract<15:8>(v2792)
  t233 = (v3062 & 0x3fffffff)
  t234 = (v3007 & 0x3fffffff)
  t235 = (v3040 & 0x3fffffff)
  t236 = (v3051 & 0x3fffffff)
  t237 = (v3086 - v3094)
  t238 = extract<63:56>(v3087)
  t239 = extract<55:48>(v3087)
  t240 = extract<47:40>(v3087)
  t241 = extract<39:32>(v3087)
  t242 = extract<31:24>(v3086)
  t243 = extract<23:16>(v3086)
  t244 = extract<15:8>(v3086)
  t245 = (v3102 - v3094)
  t246 = extract<31:0>(v3140)
  t247 = (v3159 - extract<31:0>(v3157))
  t248 = extract<63:56>(v3189)
  t249 = extract<55:48>(v3189)
  t250 = extract<47:40>(v3189)
  t251 = extract<39:32>(v3189)
  t252 = extract<31:24>(v3189)
  t253 = extract<23:16>(v3189)
  t254 = extract<15:8>(v3189)
  t255 = (extract<31:0>(v3189) & 0x3)
  t256 = (0x43235a5 + extract<31:0>(v2792))
  t257 = (v3215 & 0x3fffffff)
  t258 = (v3224 - v3076)
  t259 = extract<31:24>(v3224)
  t260 = extract<23:16>(v3224)
  t261 = extract<15:8>(v3224)
  t262 = extract<7:0>(v3224)
  t263 = (v3207 + zext<?>(v3234))
  t264 = extract<63:56>(v3258)
  t265 = extract<55:48>(v3258)
  t266 = extract<47:40>(v3258)
  t267 = extract<39:32>(v3258)
  t268 = extract<31:24>(v3258)
  t269 = extract<23:16>(v3258)
  t270 = extract<15:8>(v3258)
  t271 = extract<31:0>(v3258)
  t272 = (v3276 & 0x4)
  t273 = (v3249 - v3279)
  t274 = (v3086 - v3224)
  t275 = (v3289 - extract<31:0>(v3313))
  t276 = (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0)
  t277 = extract<31:0>(v3313)
  t278 = (extract<31:0>(v3140) + v3315)
  t279 = (v3331 + 0x2)
  t280 = (v3315 + 0x2)
  t281 = (v3162 - v3340)
  t282 = (v3279 - v3249)
  t283 = (v3368 + extract<31:0>(v3313))
  t284 = (v3377 - extract<31:0>(v3157))
  t285 = (v3386 - 0x2)
  t286 = (v3340 - v3349)
  t287 = -(((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421)))
  t288 = zext<?>(v3443)
  t289 = extract<63:56>(v3463)
  t290 = extract<55:48>(v3463)
  t291 = extract<47:40>(v3463)
  t292 = extract<39:32>(v3463)
  t293 = extract<31:24>(v3463)
  t294 = extract<23:16>(v3463)
  t295 = extract<15:8>(v3463)
  t296 = extract<63:56>(v3830)
  t297 = extract<55:48>(v3830)
  t298 = extract<47:40>(v3830)
  t299 = extract<39:32>(v3830)
  t300 = extract<31:24>(v3830)
  t301 = extract<23:16>(v3830)
  t302 = extract<15:8>(v3830)
  t303 = extract<31:0>(v3830)
  t304 = extract<63:56>(v3844)
  t305 = extract<55:48>(v3844)
  t306 = extract<47:40>(v3844)
  t307 = extract<39:32>(v3844)
  t308 = extract<63:56>(v3863)
  t309 = extract<55:48>(v3863)
  t310 = extract<47:40>(v3863)
  t311 = extract<39:32>(v3863)
  t312 = extract<31:24>(v3863)
  t313 = extract<23:16>(v3863)
  t314 = extract<15:8>(v3863)
  t315 = extract<63:56>(v4778)
  t316 = extract<55:48>(v4778)
  t317 = extract<47:40>(v4778)
  t318 = extract<39:32>(v4778)
  t319 = extract<31:24>(v4778)
  t320 = extract<23:16>(v4778)
  t321 = extract<15:8>(v4778)
  t322 = extract<63:56>(v4791)
  t323 = extract<55:48>(v4791)
  t324 = extract<47:40>(v4791)
  t325 = extract<39:32>(v4791)
  t326 = extract<31:24>(v4791)
  t327 = extract<23:16>(v4791)
  t328 = extract<15:8>(v4791)
  t329 = extract<63:56>(v4804)
  t330 = extract<55:48>(v4804)
  t331 = extract<47:40>(v4804)
  t332 = extract<39:32>(v4804)
  t333 = extract<31:24>(v4804)
  t334 = extract<23:16>(v4804)
  t335 = extract<15:8>(v4804)
  t336 = extract<63:56>(v4817)
  t337 = extract<55:48>(v4817)
  t338 = extract<47:40>(v4817)
  t339 = extract<39:32>(v4817)
  t340 = extract<31:24>(v4817)
  t341 = extract<23:16>(v4817)
  t342 = extract<15:8>(v4817)
  t343 = extract<63:56>(v4830)
  t344 = extract<55:48>(v4830)
  t345 = extract<47:40>(v4830)
  t346 = extract<39:32>(v4830)
  t347 = extract<31:24>(v4830)
  t348 = extract<23:16>(v4830)
  t349 = extract<15:8>(v4830)
  t350 = extract<63:56>(v4843)
  t351 = extract<55:48>(v4843)
  t352 = extract<47:40>(v4843)
  t353 = extract<39:32>(v4843)
  t354 = extract<31:24>(v4843)
  t355 = extract<23:16>(v4843)
  t356 = extract<15:8>(v4843)
  t357 = extract<63:56>(v4858)
  t358 = extract<55:48>(v4858)
  t359 = extract<47:40>(v4858)
  t360 = extract<39:32>(v4858)
  t361 = extract<31:24>(v4858)
  t362 = extract<23:16>(v4858)
  t363 = extract<15:8>(v4858)
  t364 = (extract<31:0>(v5803) & 0x30ca730c)
  t365 = (v3224 - 0x43235a5)
  t366 = (extract<31:0>(v5832) + extract<31:0>(v5830))
  t367 = extract<31:0>((v5835 + v5843))
  t368 = (v5845 & 0x3fffffff)
  t369 = (v5845 - v5805)
  t370 = (v5860 - v5869)
  t371 = (0x3fffffff & v5872)
  t372 = (v5852 - 0x18653986)
  t373 = (v5834 & 0x3fffffff)
  t374 = (v5881 - v5852)
  t375 = extract<63:56>(v5685)
  t376 = extract<55:48>(v5685)
  t377 = extract<47:40>(v5685)
  t378 = extract<39:32>(v5685)
  t379 = extract<31:24>(v5685)
  t380 = extract<23:16>(v5685)
  t381 = extract<15:8>(v5685)
  t382 = extract<63:56>(v5763)
  t383 = extract<55:48>(v5763)
  t384 = extract<47:40>(v5763)
  t385 = extract<39:32>(v5763)
  t386 = extract<31:24>(v5763)
  t387 = extract<23:16>(v5763)
  t388 = extract<15:8>(v5763)
  t389 = (v5805 | v5869)
  t390 = -(v6010)
  t391 = (v6018 & 0x3fffffff)
  t392 = (((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))) + 0x5)
  t393 = zext<?>(v6090)
  t394 = extract<63:56>(v6184)
  t395 = extract<55:48>(v6184)
  t396 = extract<47:40>(v6184)
  t397 = extract<39:32>(v6184)
  t398 = extract<31:24>(v6184)
  t399 = extract<23:16>(v6184)
  t400 = extract<15:8>(v6184)
  t401 = extract<63:56>(v6222)
  t402 = extract<55:48>(v6222)
  t403 = extract<47:40>(v6222)
  t404 = extract<39:32>(v6222)
  t405 = extract<31:24>(v6222)
  t406 = extract<23:16>(v6222)
  t407 = extract<15:8>(v6222)
  t408 = extract<63:56>(v6255)
  t409 = extract<55:48>(v6255)
  t410 = extract<47:40>(v6255)
  t411 = extract<39:32>(v6255)
  t412 = extract<31:24>(v6255)
  t413 = extract<23:16>(v6255)
  t414 = extract<15:8>(v6255)
  t415 = extract<63:56>(v6368)
  t416 = extract<55:48>(v6368)
  t417 = extract<47:40>(v6368)
  t418 = extract<39:32>(v6368)
  t419 = extract<31:24>(v6368)
  t420 = extract<23:16>(v6368)
  t421 = extract<15:8>(v6368)
  t422 = extract<63:56>(v6812)
  t423 = extract<55:48>(v6812)
  t424 = extract<47:40>(v6812)
  t425 = extract<39:32>(v6812)
  t426 = extract<31:24>(v6812)
  t427 = extract<23:16>(v6812)
  t428 = extract<15:8>(v6812)
  t429 = extract<63:56>(v6788)
  t430 = extract<55:48>(v6788)
  t431 = extract<47:40>(v6788)
  t432 = extract<39:32>(v6788)
  t433 = extract<31:24>(v6788)
  t434 = extract<23:16>(v6788)
  t435 = extract<15:8>(v6788)
  t436 = extract<63:56>(v6810)
  t437 = extract<55:48>(v6810)
  t438 = extract<47:40>(v6810)
  t439 = extract<39:32>(v6810)
  t440 = extract<31:24>(v6810)
  t441 = extract<23:16>(v6810)
  t442 = extract<15:8>(v6810)
  t443 = extract<63:56>(v6796)
  t444 = extract<55:48>(v6796)
  t445 = extract<47:40>(v6796)
  t446 = extract<39:32>(v6796)
  t447 = extract<31:24>(v6796)
  t448 = extract<23:16>(v6796)
  t449 = extract<15:8>(v6796)
  t450 = extract<63:56>(v6828)
  t451 = extract<55:48>(v6828)
  t452 = extract<47:40>(v6828)
  t453 = extract<39:32>(v6828)
  t454 = extract<31:24>(v6828)
  t455 = extract<23:16>(v6828)
  t456 = extract<15:8>(v6828)
  t457 = extract<63:56>(v6818)
  t458 = extract<55:48>(v6818)
  t459 = extract<47:40>(v6818)
  t460 = extract<39:32>(v6818)
  t461 = extract<31:24>(v6818)
  t462 = extract<23:16>(v6818)
  t463 = extract<15:8>(v6818)
  t464 = extract<63:56>(v6826)
  t465 = extract<55:48>(v6826)
  t466 = extract<47:40>(v6826)
  t467 = extract<39:32>(v6826)
  t468 = extract<31:24>(v6826)
  t469 = extract<23:16>(v6826)
  t470 = extract<15:8>(v6826)
  t471 = (extract<31:0>(v7020) * 0x3f7e)
  t472 = extract<15:0>(v7029)
  t473 = zext<?>(v7043)
  t474 = (v7044 - 0x9f12)
  t475 = (extract<31:0>(v7020) * 0xffffeb8d)
  t476 = extract<15:0>(v7056)
  t477 = zext<?>(v7070)
  t478 = (v7071 - 0xe37d)
  t479 = zext<?>(v7114)
  t480 = (v7115 - 0xe37d)
  t481 = extract<7:0>(v7155)
  t482 = (0x2 * extract<7:0>(v7155))
  t483 = (0x3 * extract<7:0>(v7155))
  t484 = (0x4 * extract<7:0>(v7155))
  t485 = (0x5 * extract<7:0>(v7155))
  t486 = (0x6 * extract<7:0>(v7155))
  t487 = (0x7 * extract<7:0>(v7155))
  t488 = (0x8 * extract<7:0>(v7155))
  t489 = (0x9 * extract<7:0>(v7155))
  t490 = (0xa * extract<7:0>(v7155))
  t491 = (0xb * extract<7:0>(v7155))
  t492 = (0xc * extract<7:0>(v7155))
  t493 = (0xd * extract<7:0>(v7155))
  t494 = (0xe * extract<7:0>(v7155))
  t495 = (0xf * extract<7:0>(v7155))
  t496 = (0x10 * extract<7:0>(v7155))
  t497 = (0x11 * extract<7:0>(v7155))
  t498 = (0x12 * extract<7:0>(v7155))
  t499 = (0x13 * extract<7:0>(v7155))
  t500 = (0x14 * extract<7:0>(v7155))
  t501 = (0x15 * extract<7:0>(v7155))
  t502 = (0x16 * extract<7:0>(v7155))
  t503 = (0x17 * extract<7:0>(v7155))
  t504 = (0x18 * extract<7:0>(v7155))
  t505 = (0x19 * extract<7:0>(v7155))
  t506 = (0x1a * extract<7:0>(v7155))
  t507 = (0x1b * extract<7:0>(v7155))
  t508 = (0x1c * extract<7:0>(v7155))
  t509 = (0x1d * extract<7:0>(v7155))
  t510 = (0x1e * extract<7:0>(v7155))
  t511 = (0x1f * extract<7:0>(v7155))
  t512 = (0x20 * extract<7:0>(v7155))
  t513 = (0x21 * extract<7:0>(v7155))
  t514 = (0x22 * extract<7:0>(v7155))
  t515 = (0x23 * extract<7:0>(v7155))
  t516 = (0x24 * extract<7:0>(v7155))
  t517 = (0x25 * extract<7:0>(v7155))
  t518 = (0x26 * extract<7:0>(v7155))
  t519 = (0x27 * extract<7:0>(v7155))
  t520 = (0x28 * extract<7:0>(v7155))
  t521 = (0x29 * extract<7:0>(v7155))
  t522 = (0x2a * extract<7:0>(v7155))
  t523 = (0x2b * extract<7:0>(v7155))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fd972: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142191a3d: mov rbp, rsp
    rbp = v2770;

    // 0x142191a47: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142191a4f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142191aa5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142191ad8: mov rdi, rsi
    rdi = v2914;

    // 0x142191af2: add r10, r8
    r10 = v2946;

    // 0x142191aff: mov edi, r11d
    rdi = t1;

    // 0x142191b02: and edi, r10d
    rdi = t2;

    // 0x142191b05: add edi, edi
    rdi = t3;

    // 0x142191b07: mov ebx, r11d
    rbx = t4;

    // 0x142191b0a: sub ebx, edi
    rbx = t5;

    // 0x142191b0c: add ebx, r10d
    rbx = t6;

    // 0x142191b15: mov r8d, ebx
    r8 = t6;

    // 0x142191b18: or ebx, 3
    rbx = t7;

    // 0x142191b1b: neg edi
    rdi = t8;

    // 0x142191b1d: lea r13d, [r11 + rdi]
    r13 = t9;

    // 0x142191b21: add r13d, 0x43235a8
    r13 = t10;

    // 0x142191b28: mov r9d, r13d
    r9 = t10;

    // 0x142191b2b: sub r13d, ebx
    r13 = t11;

    // 0x142191b34: mov ebx, r11d
    rbx = t12;

    // 0x142191b3e: and ebx, r10d
    rbx = t13;

    // 0x142191b41: mov rdi, r8
    rdi = v3018;

    // 0x142191b44: and edi, r10d
    rdi = t14;

    // 0x142191b47: and r9d, r10d
    r9 = t15;

    // 0x142191b4a: and r13d, r10d
    r13 = t16;

    // 0x142191b58: mov r14, rdi
    r14 = v3087;

    // 0x142191b62: seta r8b
    r8 = t17;

    // 0x142191b6b: seta dil
    rdi = t18;

    // 0x142191b6f: mov r9d, r8d
    r9 = t19;

    // 0x142191b72: sub r9d, edi
    r9 = t20;

    // 0x142191b75: mov r10, r9
    r10 = v3163;

    // 0x142191b78: shl r10, 0x1e
    r10 = t21;

    // 0x142191b7c: or r13, r10
    r13 = t22;

    // 0x142191b7f: mov r10, r11
    r10 = v2792;

    // 0x142191b82: shr r10, 0x1e
    r10 = t23;

    // 0x142191b8d: and r10d, 3
    r10 = t24;

    // 0x142191b91: add r15d, r11d
    r15 = t25;

    // 0x142191b94: and r15d, eax
    r15 = t26;

    // 0x142191b9a: mov eax, r15d
    rax = t26;

    // 0x142191ba1: adc r10d, 0
    r10 = t27;

    // 0x142191ba5: shr r11, 0x1d
    r11 = t28;

    // 0x142191bb0: mov ebx, r11d
    rbx = t29;

    // 0x142191bb3: and ebx, 4
    rbx = t30;

    // 0x142191bb6: mov r11d, r10d
    r11 = t27;

    // 0x142191bb9: sub r11d, ebx
    r11 = t31;

    // 0x142191bc2: seta r15b
    r15 = t32;

    // 0x142191bc6: sub r11d, r15d
    r11 = t33;

    // 0x142191bcd: add r8d, r11d
    r8 = t34;

    // 0x142191bd0: add r8d, 2
    r8 = t35;

    // 0x142191bd4: add r11d, 2
    r11 = t36;

    // 0x142191bdb: seta r9b
    r9 = t37;

    // 0x142191bdf: sub ebx, r10d
    rbx = t38;

    // 0x142191be2: add ebx, r15d
    rbx = t39;

    // 0x142191be5: sub ebx, edi
    rbx = t40;

    // 0x142191bea: sete bl
    rbx = t41;

    // 0x142191bed: and dil, bl
    rdi = t42;

    // 0x142191bf0: or dil, r9b
    rdi = t43;

    // 0x142191bf6: sbb dil, 0
    rdi = t44;

    // 0x142191bfa: neg dil
    rdi = t45;

    // 0x142191bfd: movzx edi, dil
    rdi = t46;

    // 0x142191c01: shl rdi, 0x3c
    rdi = t47;

    // 0x142191c0f: and r13, r8
    r13 = t48;

    // 0x142191c12: or r13, rdi
    r13 = t49;

    // 0x142191c23: mov r14, qword ptr [rbp - 8]
    r14 = v2794;

    // 0x142191c41: add rax, rdi
    rax = v3514;

    // 0x142191c48: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142191c5a: mov rdi, r15
    rdi = v3541;

    // 0x142191c5d: xor rdi, rsi
    rdi = v3543;

    // 0x142191c64: mov rcx, rdi
    rcx = v3554;

    // 0x142191c6b: mov rdx, rdi
    rdx = v3554;

    // 0x142191c82: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142191cb6: mov rdi, r15
    rdi = v3541;

    // 0x142191cb9: xor rdi, rsi
    rdi = v3645;

    // 0x142191cc0: mov rcx, rdi
    rcx = v3656;

    // 0x142191cc7: mov r9, rdi
    r9 = v3656;

    // 0x142191cdb: mov r10, r15
    r10 = v3541;

    // 0x142191cde: xor r10, r8
    r10 = v3685;

    // 0x142191ce5: mov rcx, r10
    rcx = v3696;

    // 0x142191cec: mov r11, r10
    r11 = v3696;

    // 0x142191d1e: mov r8, r15
    r8 = v3541;

    // 0x142191d21: xor r8, rsi
    r8 = v3763;

    // 0x142191d28: mov rcx, r8
    rcx = v3774;

    // 0x142191d2f: mov r10, r8
    r10 = v3774;

    // 0x142191d50: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142191d59: mov esi, eax
    rsi = t50;

    // 0x142191d6c: imul rax, rsi
    rax = t51;

    // 0x142191d70: add rax, qword ptr [r12 + 0x120]
    rax = t52;

    // 0x142191da8: mov r8, r15
    r8 = v3541;

    // 0x142191dab: xor r8, rdi
    r8 = v3926;

    // 0x142191db2: mov rcx, r8
    rcx = v3937;

    // 0x142191db9: mov r10, r8
    r10 = v3937;

    // 0x142191e0c: mov r10, r15
    r10 = v3541;

    // 0x142191e0f: xor r10, r8
    r10 = v4039;

    // 0x142191e16: mov rcx, r10
    rcx = v4050;

    // 0x142191e1d: mov rdx, r10
    rdx = v4050;

    // 0x142191e24: shr rdx, cl
    rdx = v4065;

    // 0x142191e38: mov r10, r15
    r10 = v3541;

    // 0x142191e3b: xor r10, r8
    r10 = v4090;

    // 0x142191e42: mov rcx, r10
    rcx = v4101;

    // 0x142191e49: mov r11, r10
    r11 = v4101;

    // 0x142191e74: mov r11, r15
    r11 = v3541;

    // 0x142191e77: xor r11, r8
    r11 = v4157;

    // 0x142191e7e: mov rcx, r11
    rcx = v4168;

    // 0x142191e85: mov rbx, r11
    rbx = v4168;

    // 0x142191ea9: mov r13, r14
    r13 = v3483;

    // 0x142191ebc: sub r8, rsi
    r8 = v4246;

    // 0x142191ebf: imul r8, rax
    r8 = v4248;

    // 0x142191ed3: mov r11, r15
    r11 = v3541;

    // 0x142191ed6: xor r11, r10
    r11 = v4269;

    // 0x142191edd: mov rcx, r11
    rcx = v4280;

    // 0x142191ee4: mov r14, r11
    r14 = v4280;

    // 0x142191f17: mov r11, r15
    r11 = v3541;

    // 0x142191f1a: xor r11, r10
    r11 = v4353;

    // 0x142191f21: mov rcx, r11
    rcx = v4364;

    // 0x142191f28: mov r9, r11
    r9 = v4364;

    // 0x142191f4d: add r8, rsi
    r8 = v4256;

    // 0x142191f50: mov rcx, r9
    rcx = v4424;

    // 0x142191f67: add r10, r8
    r10 = v4442;

    // 0x142191f74: mov rdi, r15
    rdi = v3541;

    // 0x142191f77: xor rdi, rdx
    rdi = v4482;

    // 0x142191f7e: mov rcx, rdi
    rcx = v4493;

    // 0x142191f85: mov rsi, rdi
    rsi = v4493;

    // 0x142191f99: mov r11, r15
    r11 = v3541;

    // 0x142191f9c: xor r11, r8
    r11 = v4522;

    // 0x142191fa3: mov rcx, r11
    rcx = v4533;

    // 0x142191faa: mov rbx, r11
    rbx = v4533;

    // 0x142191fb1: shr rbx, cl
    rbx = v4548;

    // 0x142191fdc: mov r8, r15
    r8 = v3541;

    // 0x142191fdf: xor r8, rdi
    r8 = v4600;

    // 0x142191fe6: mov rcx, r8
    rcx = v4611;

    // 0x142191fed: mov r11, r8
    r11 = v4611;

    // 0x142191ff4: shr r11, cl
    r11 = v4626;

    // 0x14219202c: imul r13, rax
    r13 = v4680;

    // 0x142192040: mov r8, r15
    r8 = v3541;

    // 0x142192043: xor r8, rdi
    r8 = v4714;

    // 0x14219204a: mov rcx, r8
    rcx = v4725;

    // 0x142192051: mov rbx, r8
    rbx = v4725;

    // 0x142192062: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14219206a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142192073: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14219207c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14219208b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14219209a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1421920a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1421920c2: mov rax, qword ptr [rbp - 0x20]
    rax = v3463;

    // 0x1421920c6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2954;

    // 0x1421920f5: mov r11, rcx
    r11 = v4914;

    // 0x142192106: mov rdx, r15
    rdx = v3541;

    // 0x142192109: xor rdx, rax
    rdx = v4934;

    // 0x142192110: mov rcx, rdx
    rcx = v4945;

    // 0x142192117: mov rdi, rdx
    rdi = v4945;

    // 0x142192132: mov rax, rdi
    rax = v4985;

    // 0x142192156: mov rsi, r15
    rsi = v3541;

    // 0x142192159: xor rsi, rdx
    rsi = v5042;

    // 0x142192160: mov rcx, rsi
    rcx = v5053;

    // 0x142192167: mov rax, rsi
    rax = v5053;

    // 0x14219217b: mov r9, r15
    r9 = v3541;

    // 0x14219217e: xor r9, r8
    r9 = v5082;

    // 0x142192185: mov rcx, r9
    rcx = v5093;

    // 0x14219218c: mov rbx, r9
    rbx = v5093;

    // 0x1421921be: mov rsi, r15
    rsi = v3541;

    // 0x1421921c1: xor rsi, rdx
    rsi = v5160;

    // 0x1421921c8: mov rcx, rsi
    rcx = v5171;

    // 0x1421921cf: mov r9, rsi
    r9 = v5171;

    // 0x1421921f4: mov rdx, qword ptr [rbp - 8]
    rdx = v2794;

    // 0x142192201: lea rdx, [rdi + r13]
    rdx = v4701;

    // 0x142192231: mov r13, r15
    r13 = v3541;

    // 0x142192234: xor r13, r8
    r13 = v5290;

    // 0x14219223b: mov rcx, r13
    rcx = v5301;

    // 0x142192242: mov r9, r13
    r9 = v5301;

    // 0x142192256: mov r12, qword ptr [rbp - 0x30]
    r12 = v3522;

    // 0x14219225a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3615;

    // 0x142192283: mov r11, r8
    r11 = v5389;

    // 0x142192290: xor r15, r9
    r15 = v5393;

    // 0x142192297: mov rcx, r15
    rcx = v5402;

    // 0x14219229e: mov r8, r15
    r8 = v5402;

    // 0x1421922b8: mov rax, r8
    rax = v5451;

    // 0x1421922c2: sub rax, rdi
    rax = v5468;

    // 0x1421922c5: sub rax, rsi
    rax = v5476;

    // 0x1421922d9: add rdx, rsi
    rdx = v5502;

    // 0x1421922f1: add rax, rcx
    rax = v5520;

    // 0x1421922f8: mov rax, qword ptr [rbp - 0x60]
    rax = v4395;

    // 0x1421922fc: or rax, qword ptr [rbp - 0x68]
    rax = v4228;

    // 0x142192300: mov rdi, rax
    rdi = v5564;

    // 0x142192303: mov rsi, rax
    rsi = v5564;

    // 0x14219230a: mov rax, qword ptr [rbp - 0x78]
    rax = v4778;

    // 0x14219230e: imul rdi, rax
    rdi = v5586;

    // 0x14219231c: imul rdx, rdi
    rdx = t53;

    // 0x14219232a: imul rcx, rdi
    rcx = t54;

    // 0x14219232e: add rdx, rax
    rdx = t55;

    // 0x142192331: mov rdi, rcx
    rdi = v5600;

    // 0x142192334: sub rdi, rax
    rdi = t56;

    // 0x142192337: add rdi, qword ptr [rbp - 0x20]
    rdi = t57;

    // 0x14219233b: mov rax, qword ptr [rbp - 0x50]
    rax = v4688;

    // 0x14219233f: imul rdi, rax
    rdi = v5622;

    // 0x142192343: add rdx, rdi
    rdx = t58;

    // 0x142192346: sub rcx, rdi
    rcx = t59;

    // 0x142192349: mov rdi, r11
    rdi = v5433;

    // 0x14219234c: or rdi, qword ptr [rbp - 0x10]
    rdi = v5264;

    // 0x142192350: or rdi, qword ptr [rbp - 0x18]
    rdi = v4914;

    // 0x142192358: mov r11, rdi
    r11 = v5661;

    // 0x14219235f: add rcx, rdx
    rcx = v5636;

    // 0x142192362: mov rdx, rsi
    rdx = v5573;

    // 0x142192365: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4791;

    // 0x142192369: imul rdx, rdi
    rdx = v5695;

    // 0x142192377: imul r9, rdx
    r9 = t60;

    // 0x14219237b: add r9, rdi
    r9 = t61;

    // 0x14219237e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3830;

    // 0x142192382: sub rsi, rdi
    rsi = t62;

    // 0x14219238f: imul r10, rdx
    r10 = t63;

    // 0x142192393: add rsi, r10
    rsi = t64;

    // 0x142192396: imul rsi, rax
    rsi = v5731;

    // 0x14219239a: add r9, rsi
    r9 = t65;

    // 0x14219239d: sub r10, rsi
    r10 = t66;

    // 0x1421923a4: add r10, r9
    r10 = v5743;

    // 0x1421923a7: mov rax, qword ptr [rbp - 8]
    rax = v2794;

    // 0x1421923b6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3258;

    // 0x1421923bd: and r13d, 0x30ca730c
    r13 = t67;

    // 0x1421923cf: setb r9b
    r9 = t68;

    // 0x1421923d3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3189;

    // 0x1421923da: add r14d, r9d
    r14 = t69;

    // 0x1421923e3: lea r11d, [r14 + r15]
    r11 = t70;

    // 0x1421923e7: mov ebx, r11d
    rbx = t70;

    // 0x1421923ef: and ebx, edi
    rbx = t71;

    // 0x1421923f1: sub r11d, r13d
    r11 = t72;

    // 0x1421923f4: mov esi, dword ptr [rbp - 0x44]
    rsi = t73;

    // 0x1421923f7: sub r11d, esi
    r11 = t74;

    // 0x1421923fa: and edi, r11d
    rdi = t75;

    // 0x1421923fd: shl r11, 0x1e
    r11 = t76;

    // 0x142192401: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3087;

    // 0x142192408: or rdx, r11
    rdx = t77;

    // 0x14219240b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x142192412: mov r11, r12
    r11 = v5905;

    // 0x142192415: shr r11, 0x3c
    r11 = t78;

    // 0x142192419: shr r12, 0x3b
    r12 = t79;

    // 0x14219241d: and r12b, 0xa
    r12 = t80;

    // 0x142192424: setb r15b
    r15 = t81;

    // 0x14219242f: sete al
    rax = t82;

    // 0x142192432: and r9b, al
    r9 = t83;

    // 0x142192435: or r9b, r15b
    r9 = t84;

    // 0x14219243a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x142192441: mov r15, qword ptr [rbp - 0x28]
    r15 = v5543;

    // 0x14219244c: seta al
    rax = t85;

    // 0x142192453: or r13d, esi
    r13 = t86;

    // 0x142192456: neg r13d
    r13 = t87;

    // 0x142192460: sete cl
    rcx = t88;

    // 0x142192463: and sil, cl
    rsi = t89;

    // 0x142192466: or sil, al
    rsi = t90;

    // 0x142192469: or sil, r12b
    rsi = t91;

    // 0x14219246c: add r9b, r11b
    r9 = t92;

    // 0x14219246f: sub r9b, sil
    r9 = t93;

    // 0x14219247c: and rdx, rax
    rdx = t94;

    // 0x14219247f: add r9b, 5
    r9 = t95;

    // 0x142192483: movzx eax, r9b
    rax = t96;

    // 0x142192487: shl rax, 0x3c
    rax = t97;

    // 0x14219248b: or rdx, rax
    rdx = t98;

    // 0x14219248e: mov al, byte ptr [rbp - 0x38]
    rax = t99;

    // 0x142192491: not al
    rax = t100;

    // 0x142192493: mov rcx, qword ptr [rbp - 8]
    rcx = v5784;

    // 0x142192497: shr rdx, cl
    rdx = t101;

    // 0x14219249a: mov r10, rdx
    r10 = v6114;

    // 0x1421924a3: mov r12, qword ptr [rbp - 0x30]
    r12 = v5433;

    // 0x1421924a7: or rax, r12
    rax = v6132;

    // 0x1421924aa: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2890;

    // 0x1421924b1: mov r14, qword ptr [rbp - 0x10]
    r14 = v5264;

    // 0x1421924b5: or rcx, r14
    rcx = v6143;

    // 0x1421924b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v4914;

    // 0x1421924bc: or rcx, r11
    rcx = v6152;

    // 0x1421924bf: or rcx, rax
    rcx = v6134;

    // 0x1421924c2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4804;

    // 0x1421924c9: sub rdx, r10
    rdx = t102;

    // 0x1421924d0: mov r9, rcx
    r9 = v6161;

    // 0x1421924d3: add rdx, r10
    rdx = v6121;

    // 0x1421924e7: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t103;

    // 0x1421924ef: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2833;

    // 0x1421924f6: or rdx, rax
    rdx = v6209;

    // 0x1421924f9: imul rdx, qword ptr [rbp - 0xc8]
    rdx = v3863;

    // 0x142192501: add rdx, rcx
    rdx = t104;

    // 0x14219250b: mov rax, qword ptr [rbp - 0x98]
    rax = v4830;

    // 0x142192512: sub rax, r10
    rax = t105;

    // 0x142192519: add rax, r10
    rax = v6121;

    // 0x14219252d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3998;

    // 0x142192542: add rcx, rdx
    rcx = v6282;

    // 0x142192545: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5564;

    // 0x142192549: imul rcx, rsi
    rcx = v6284;

    // 0x14219254d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4843;

    // 0x142192554: imul rsi, r9
    rsi = v6298;

    // 0x142192562: imul rax, rsi
    rax = t106;

    // 0x142192566: add rax, r9
    rax = t107;

    // 0x142192569: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4817;

    // 0x142192570: sub r10, r9
    r10 = t108;

    // 0x14219257d: imul r9, rsi
    r9 = t109;

    // 0x142192581: add r10, r9
    r10 = t110;

    // 0x142192584: mov r13, qword ptr [rbp - 0x50]
    r13 = v4688;

    // 0x142192588: imul r10, r13
    r10 = v6334;

    // 0x14219258c: add rax, r10
    rax = t111;

    // 0x14219258f: sub r9, r10
    r9 = t112;

    // 0x142192597: add r9, rax
    r9 = v6348;

    // 0x1421925b6: mov r9, rdi
    r9 = v6276;

    // 0x1421925c3: sub rsi, rax
    rsi = v6403;

    // 0x1421925c6: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6405;

    // 0x1421925cb: add rsi, rax
    rsi = v6413;

    // 0x1421925ce: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4424;

    // 0x1421925ea: add rax, rsi
    rax = v6417;

    // 0x1421925ed: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4985;

    // 0x142192604: mov r10, r11
    r10 = v6152;

    // 0x14219260e: add rax, rsi
    rax = v6449;

    // 0x142192611: sub r8, rsi
    r8 = v6483;

    // 0x142192625: sub r8, rsi
    r8 = v6499;

    // 0x142192639: add rax, rsi
    rax = v6539;

    // 0x14219264d: add rsi, rdi
    rsi = v6557;

    // 0x142192675: imul rdi, r13
    rdi = v6604;

    // 0x14219268d: sub rdx, rax
    rdx = v6616;

    // 0x1421926a1: sub rdx, r8
    rdx = v6638;

    // 0x1421926b5: add rsi, qword ptr [rbp - 0x108]
    rsi = v3592;

    // 0x1421926c2: add rsi, rax
    rsi = v6698;

    // 0x1421926c5: add rsi, r8
    rsi = v6706;

    // 0x1421926c8: add rsi, r9
    rsi = v6714;

    // 0x1421926db: mov r12, rbx
    r12 = v5971;

    // 0x1421926e5: pop rbp
    rbp = v2057;

    // 0x1404259ce: mov rsp, r12
    rsp = v6748;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5685;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5763;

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
    r9 = v6184;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6222;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6255;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6368;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v6782;

    // 0x140146687: mov rdi, rdx
    rdi = v6832;

    // 0x14014668a: shl r9, 2
    r9 = t113;

    // 0x14014668e: or r9, rcx
    r9 = t114;

    // 0x14014669b: mov rdx, r9
    rdx = v6969;

    // 0x14014669e: imul rdx, rax
    rdx = t115;

    // 0x1401466a2: mov r15, rdx
    r15 = v6980;

    // 0x1401466a5: shr r15, 0x20
    r15 = t116;

    // 0x1401466a9: mov rcx, rdx
    rcx = v6980;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t117;

    // 0x1401466b0: shr r15, cl
    r15 = t118;

    // 0x1401466b3: xor r15, rdx
    r15 = t119;

    // 0x1401466b6: imul r15, rax
    r15 = t120;

    // 0x1401466ba: xor r15, r9
    r15 = t121;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = 0x0;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t122;

    // 0x1401466c8: mov eax, ebp
    rax = t122;

    // 0x1401466ca: xor eax, ebx
    rax = t122;

    // 0x1401466cc: movzx eax, ax
    rax = t123;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t124;

    // 0x140146746: mov eax, ebp
    rax = t124;

    // 0x140146748: xor eax, ebx
    rax = t124;

    // 0x14014674a: movzx eax, ax
    rax = t125;

    // 0x140146779: mov r12, rax
    r12 = v7083;

    // 0x14014677c: mov ecx, ebp
    rcx = t124;

    // 0x14014677e: xor ecx, eax
    rcx = t124;

    // 0x140146780: movzx eax, cx
    rax = t126;

    // 0x140146783: mov r13, rsi
    r13 = v6958;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = 0x0;

    // 0x14014679f: imul rax, r15
    rax = t127;

    // 0x1401467ad: xor r9, rcx
    r9 = t128;

    // 0x1401467b0: xor r9, rax
    r9 = t129;

    // 0x1401467bd: imul rax, r15
    rax = t130;

    // 0x1401467c8: sub r10, rax
    r10 = t131;

    // 0x1401467cb: mov rcx, rsi
    rcx = v6958;

    // 0x1401467ce: mov rdx, r9
    rdx = v7146;

    // 0x1401467d1: mov r8, r14
    r8 = v7129;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee77 = t139;
    *(uint8_t*)0x7fff001fee76 = t140;
    *(uint8_t*)0x7fff001fee75 = t141;
    *(uint8_t*)0x7fff001fee74 = t142;
    *(uint8_t*)0x7fff001fee73 = t143;
    *(uint8_t*)0x7fff001fee72 = t144;
    *(uint8_t*)0x7fff001fee71 = t145;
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
    *(uint8_t*)0x7fff001fee97 = t146;
    *(uint8_t*)0x7fff001fee96 = t147;
    *(uint8_t*)0x7fff001fee95 = t148;
    *(uint8_t*)0x7fff001fee94 = t149;
    *(uint8_t*)0x7fff001fee93 = t150;
    *(uint8_t*)0x7fff001fee92 = t151;
    *(uint8_t*)0x7fff001fee91 = t152;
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
    *(uint8_t*)0x7fff001feecf = t153;
    *(uint8_t*)0x7fff001feece = t154;
    *(uint8_t*)0x7fff001feecd = t155;
    *(uint8_t*)0x7fff001feecc = t156;
    *(uint8_t*)0x7fff001feecb = t157;
    *(uint8_t*)0x7fff001feeca = t158;
    *(uint8_t*)0x7fff001feec9 = t159;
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
    *(uint8_t*)0x7fff001fee27 = t160;
    *(uint8_t*)0x7fff001fee26 = t161;
    *(uint8_t*)0x7fff001fee25 = t162;
    *(uint8_t*)0x7fff001fee24 = t163;
    *(uint8_t*)0x7fff001fee23 = t164;
    *(uint8_t*)0x7fff001fee22 = t165;
    *(uint8_t*)0x7fff001fee21 = t166;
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
    *(uint8_t*)0x7fff001fef2f = t167;
    *(uint8_t*)0x7fff001fef2e = t168;
    *(uint8_t*)0x7fff001fef2d = t169;
    *(uint8_t*)0x7fff001fef2c = t170;
    *(uint8_t*)0x7fff001fef2b = t171;
    *(uint8_t*)0x7fff001fef2a = t172;
    *(uint8_t*)0x7fff001fef29 = t173;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t174;
    *(uint8_t*)0x7fff001fef3e = t175;
    *(uint8_t*)0x7fff001fef3d = t176;
    *(uint8_t*)0x7fff001fef3c = t177;
    *(uint8_t*)0x7fff001fef3b = t178;
    *(uint8_t*)0x7fff001fef3a = t179;
    *(uint8_t*)0x7fff001fef39 = t180;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t181;
    *(uint8_t*)0x7fff001fef46 = t182;
    *(uint8_t*)0x7fff001fef45 = t183;
    *(uint8_t*)0x7fff001fef44 = t184;
    *(uint8_t*)0x7fff001fef43 = t185;
    *(uint8_t*)0x7fff001fef42 = t186;
    *(uint8_t*)0x7fff001fef41 = t187;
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
    *(uint8_t*)0x7fff001fef67 = t188;
    *(uint8_t*)0x7fff001fef66 = t189;
    *(uint8_t*)0x7fff001fef65 = t190;
    *(uint8_t*)0x7fff001fef64 = t191;
    *(uint8_t*)0x7fff001fef63 = t192;
    *(uint8_t*)0x7fff001fef62 = t193;
    *(uint8_t*)0x7fff001fef61 = t194;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t195;
    *(uint8_t*)0x7fff001fef96 = t196;
    *(uint8_t*)0x7fff001fef95 = t197;
    *(uint8_t*)0x7fff001fef94 = t198;
    *(uint8_t*)0x7fff001fef93 = t199;
    *(uint8_t*)0x7fff001fef92 = t200;
    *(uint8_t*)0x7fff001fef91 = t201;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t202;
    *(uint8_t*)0x7fff001fef9e = t203;
    *(uint8_t*)0x7fff001fef9d = t204;
    *(uint8_t*)0x7fff001fef9c = t205;
    *(uint8_t*)0x7fff001fef9b = t206;
    *(uint8_t*)0x7fff001fef9a = t207;
    *(uint8_t*)0x7fff001fef99 = t208;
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
    *(uint8_t*)0x7fff001fefb7 = t209;
    *(uint8_t*)0x7fff001fefb6 = t210;
    *(uint8_t*)0x7fff001fefb5 = t211;
    *(uint8_t*)0x7fff001fefb4 = t212;
    *(uint8_t*)0x7fff001fefb3 = t213;
    *(uint8_t*)0x7fff001fefb2 = t214;
    *(uint8_t*)0x7fff001fefb1 = t215;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140456b2a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fd983: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fd994: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142191a3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t188;
    *(uint8_t*)0x7fff001fee36 = t189;
    *(uint8_t*)0x7fff001fee35 = t190;
    *(uint8_t*)0x7fff001fee34 = t191;
    *(uint8_t*)0x7fff001fee33 = t192;
    *(uint8_t*)0x7fff001fee32 = t193;
    *(uint8_t*)0x7fff001fee31 = t194;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142191a57: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x142191a74: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdf7803465ad88a89;

    // 0x142191a7a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x142191a8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdf7803465ad88a8a;

    // 0x142191a9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9a1957bab761104;

    // 0x142191ab7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x9a1957bab761103;

    // 0x142191ac2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2890;

    // 0x142191af5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2954;

    // 0x142191aff: mov edi, r11d
    *(bytes<0>*)<sym> = t216;

    // 0x142191b02: and edi, r10d
    *(bytes<0>*)<sym> = t217;

    // 0x142191b05: add edi, edi
    *(bytes<0>*)<sym> = t218;

    // 0x142191b07: mov ebx, r11d
    *(bytes<0>*)<sym> = t216;

    // 0x142191b0a: sub ebx, edi
    *(bytes<0>*)<sym> = t219;

    // 0x142191b0c: add ebx, r10d
    *(bytes<0>*)<sym> = t220;

    // 0x142191b18: or ebx, 3
    *(bytes<0>*)<sym> = t221;

    // 0x142191b1b: neg edi
    *(bytes<0>*)<sym> = t222;

    // 0x142191b1d: lea r13d, [r11 + rdi]
    *(bytes<0>*)<sym> = t223;

    // 0x142191b21: add r13d, 0x43235a8
    *(bytes<0>*)<sym> = t224;

    // 0x142191b2b: sub r13d, ebx
    *(bytes<0>*)<sym> = t225;

    // 0x142191b34: mov ebx, r11d
    *(bytes<0>*)<sym> = t216;

    // 0x142191b37: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t226;
    *(uint8_t*)0x7fff001fed46 = t227;
    *(uint8_t*)0x7fff001fed45 = t228;
    *(uint8_t*)0x7fff001fed44 = t229;
    *(uint8_t*)0x7fff001fed43 = t230;
    *(uint8_t*)0x7fff001fed42 = t231;
    *(uint8_t*)0x7fff001fed41 = t232;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142191b3e: and ebx, r10d
    *(bytes<0>*)<sym> = t233;

    // 0x142191b44: and edi, r10d
    *(bytes<0>*)<sym> = t234;

    // 0x142191b47: and r9d, r10d
    *(bytes<0>*)<sym> = t235;

    // 0x142191b4a: and r13d, r10d
    *(bytes<0>*)<sym> = t236;

    // 0x142191b55: cmp edi, r9d
    *(bytes<0>*)<sym> = t237;

    // 0x142191b5b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t238;
    *(uint8_t*)0x7fff001fed4e = t239;
    *(uint8_t*)0x7fff001fed4d = t240;
    *(uint8_t*)0x7fff001fed4c = t241;
    *(uint8_t*)0x7fff001fed4b = t242;
    *(uint8_t*)0x7fff001fed4a = t243;
    *(uint8_t*)0x7fff001fed49 = t244;
    *(uint64_t*)0x7fff001fed48 = v3087;

    // 0x142191b68: cmp r13d, r9d
    *(bytes<0>*)<sym> = t245;

    // 0x142191b6f: mov r9d, r8d
    *(bytes<0>*)<sym> = t246;

    // 0x142191b72: sub r9d, edi
    *(bytes<0>*)<sym> = t247;

    // 0x142191b86: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t248;
    *(uint8_t*)0x7fff001fed56 = t249;
    *(uint8_t*)0x7fff001fed55 = t250;
    *(uint8_t*)0x7fff001fed54 = t251;
    *(uint8_t*)0x7fff001fed53 = t252;
    *(uint8_t*)0x7fff001fed52 = t253;
    *(uint8_t*)0x7fff001fed51 = t254;
    *(uint64_t*)0x7fff001fed50 = v3189;

    // 0x142191b8d: and r10d, 3
    *(bytes<0>*)<sym> = t255;

    // 0x142191b91: add r15d, r11d
    *(bytes<0>*)<sym> = t256;

    // 0x142191b94: and r15d, eax
    *(bytes<0>*)<sym> = t257;

    // 0x142191b97: cmp r15d, ebx
    *(bytes<0>*)<sym> = t258;

    // 0x142191b9d: mov dword ptr [rbp - 0x48], r15d
    *(uint8_t*)0x7fff001fedeb = t259;
    *(uint8_t*)0x7fff001fedea = t260;
    *(uint8_t*)0x7fff001fede9 = t261;
    *(uint8_t*)0x7fff001fede8 = t262;
    *(uint32_t*)0x7fff001fede8 = v3224;

    // 0x142191ba1: adc r10d, 0
    *(bytes<0>*)<sym> = t263;

    // 0x142191ba9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t264;
    *(uint8_t*)0x7fff001fed5e = t265;
    *(uint8_t*)0x7fff001fed5d = t266;
    *(uint8_t*)0x7fff001fed5c = t267;
    *(uint8_t*)0x7fff001fed5b = t268;
    *(uint8_t*)0x7fff001fed5a = t269;
    *(uint8_t*)0x7fff001fed59 = t270;
    *(uint64_t*)0x7fff001fed58 = v3258;

    // 0x142191bb0: mov ebx, r11d
    *(bytes<0>*)<sym> = t271;

    // 0x142191bb3: and ebx, 4
    *(bytes<0>*)<sym> = t272;

    // 0x142191bb9: sub r11d, ebx
    *(bytes<0>*)<sym> = t273;

    // 0x142191bbf: cmp r14d, eax
    *(bytes<0>*)<sym> = t274;

    // 0x142191bc6: sub r11d, r15d
    *(bytes<0>*)<sym> = t275;

    // 0x142191bc9: mov dword ptr [rbp - 0x44], r15d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t276;
    *(uint32_t*)0x7fff001fedec = t277;

    // 0x142191bcd: add r8d, r11d
    *(bytes<0>*)<sym> = t278;

    // 0x142191bd0: add r8d, 2
    *(bytes<0>*)<sym> = t279;

    // 0x142191bd4: add r11d, 2
    *(bytes<0>*)<sym> = t280;

    // 0x142191bd8: cmp r9d, r8d
    *(bytes<0>*)<sym> = t281;

    // 0x142191bdf: sub ebx, r10d
    *(bytes<0>*)<sym> = t282;

    // 0x142191be2: add ebx, r15d
    *(bytes<0>*)<sym> = t283;

    // 0x142191be5: sub ebx, edi
    *(bytes<0>*)<sym> = t284;

    // 0x142191be7: cmp ebx, 2
    *(bytes<0>*)<sym> = t285;

    // 0x142191bf3: cmp r8d, r11d
    *(bytes<0>*)<sym> = t286;

    // 0x142191bfd: movzx edi, dil
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x142191c15: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t289;
    *(uint8_t*)0x7fff001fee16 = t290;
    *(uint8_t*)0x7fff001fee15 = t291;
    *(uint8_t*)0x7fff001fee14 = t292;
    *(uint8_t*)0x7fff001fee13 = t293;
    *(uint8_t*)0x7fff001fee12 = t294;
    *(uint8_t*)0x7fff001fee11 = t295;
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x142191c44: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x142191c8a: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3592;

    // 0x142191ca1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3615;

    // 0x142191d55: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t296;
    *(uint8_t*)0x7fff001fedfe = t297;
    *(uint8_t*)0x7fff001fedfd = t298;
    *(uint8_t*)0x7fff001fedfc = t299;
    *(uint8_t*)0x7fff001fedfb = t300;
    *(uint8_t*)0x7fff001fedfa = t301;
    *(uint8_t*)0x7fff001fedf9 = t302;
    *(uint64_t*)0x7fff001fedf8 = v3830;

    // 0x142191d59: mov esi, eax
    *(bytes<0>*)<sym> = t303;

    // 0x142191d5b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t304;
    *(uint8_t*)0x7fff001fed76 = t305;
    *(uint8_t*)0x7fff001fed75 = t306;
    *(uint8_t*)0x7fff001fed74 = t307;
    *(uint8_t*)0x7fff001fed73 = t300;
    *(uint8_t*)0x7fff001fed72 = t301;
    *(uint8_t*)0x7fff001fed71 = t302;
    *(uint64_t*)0x7fff001fed70 = v3844;

    // 0x142191d78: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t308;
    *(uint8_t*)0x7fff001fed6e = t309;
    *(uint8_t*)0x7fff001fed6d = t310;
    *(uint8_t*)0x7fff001fed6c = t311;
    *(uint8_t*)0x7fff001fed6b = t312;
    *(uint8_t*)0x7fff001fed6a = t313;
    *(uint8_t*)0x7fff001fed69 = t314;
    *(uint64_t*)0x7fff001fed68 = v3863;

    // 0x142191d82: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xd7;
    *(uint8_t*)0x7fff001fed3e = 0xf4;
    *(uint8_t*)0x7fff001fed3d = 0x6;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xe8;
    *(uint8_t*)0x7fff001fed3a = 0x2f;
    *(uint8_t*)0x7fff001fed39 = 0x58;
    *(uint64_t*)0x7fff001fed38 = v3882;

    // 0x142191dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc9fff96702ad84f;

    // 0x142191de4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3998;

    // 0x142191dfb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x53db94bace11d4d6;

    // 0x142191eae: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4228;

    // 0x142191f07: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf101c2a25e216c3f;

    // 0x142191f38: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x142191f46: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x3e;
    *(uint8_t*)0x7fff001fed7e = 0x62;
    *(uint8_t*)0x7fff001fed7d = 0x61;
    *(uint8_t*)0x7fff001fed7c = 0xe4;
    *(uint8_t*)0x7fff001fed7b = 0x6d;
    *(uint8_t*)0x7fff001fed7a = 0xe3;
    *(uint8_t*)0x7fff001fed79 = 0x90;
    *(uint64_t*)0x7fff001fed78 = v4424;

    // 0x142192028: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4688;

    // 0x14219205b: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142192066: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xfc;
    *(uint8_t*)0x7fff001fedde = 0xf;
    *(uint8_t*)0x7fff001feddd = 0xbc;
    *(uint8_t*)0x7fff001feddc = 0x62;
    *(uint8_t*)0x7fff001feddb = 0x15;
    *(uint8_t*)0x7fff001fedda = 0x5e;
    *(uint8_t*)0x7fff001fedd9 = 0x72;
    *(uint64_t*)0x7fff001fedd8 = v4765;

    // 0x14219206f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t315;
    *(uint8_t*)0x7fff001fedbe = t316;
    *(uint8_t*)0x7fff001fedbd = t317;
    *(uint8_t*)0x7fff001fedbc = t318;
    *(uint8_t*)0x7fff001fedbb = t319;
    *(uint8_t*)0x7fff001fedba = t320;
    *(uint8_t*)0x7fff001fedb9 = t321;
    *(uint64_t*)0x7fff001fedb8 = v4778;

    // 0x142192078: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t322;
    *(uint8_t*)0x7fff001fedb6 = t323;
    *(uint8_t*)0x7fff001fedb5 = t324;
    *(uint8_t*)0x7fff001fedb4 = t325;
    *(uint8_t*)0x7fff001fedb3 = t326;
    *(uint8_t*)0x7fff001fedb2 = t327;
    *(uint8_t*)0x7fff001fedb1 = t328;
    *(uint64_t*)0x7fff001fedb0 = v4791;

    // 0x142192084: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t329;
    *(uint8_t*)0x7fff001feda6 = t330;
    *(uint8_t*)0x7fff001feda5 = t331;
    *(uint8_t*)0x7fff001feda4 = t332;
    *(uint8_t*)0x7fff001feda3 = t333;
    *(uint8_t*)0x7fff001feda2 = t334;
    *(uint8_t*)0x7fff001feda1 = t335;
    *(uint64_t*)0x7fff001feda0 = v4804;

    // 0x142192093: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t336;
    *(uint8_t*)0x7fff001fed86 = t337;
    *(uint8_t*)0x7fff001fed85 = t338;
    *(uint8_t*)0x7fff001fed84 = t339;
    *(uint8_t*)0x7fff001fed83 = t340;
    *(uint8_t*)0x7fff001fed82 = t341;
    *(uint8_t*)0x7fff001fed81 = t342;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x1421920a2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t343;
    *(uint8_t*)0x7fff001fed9e = t344;
    *(uint8_t*)0x7fff001fed9d = t345;
    *(uint8_t*)0x7fff001fed9c = t346;
    *(uint8_t*)0x7fff001fed9b = t347;
    *(uint8_t*)0x7fff001fed9a = t348;
    *(uint8_t*)0x7fff001fed99 = t349;
    *(uint64_t*)0x7fff001fed98 = v4830;

    // 0x1421920b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t350;
    *(uint8_t*)0x7fff001fed8e = t351;
    *(uint8_t*)0x7fff001fed8d = t352;
    *(uint8_t*)0x7fff001fed8c = t353;
    *(uint8_t*)0x7fff001fed8b = t354;
    *(uint8_t*)0x7fff001fed8a = t355;
    *(uint8_t*)0x7fff001fed89 = t356;
    *(uint64_t*)0x7fff001fed88 = v4843;

    // 0x1421920ca: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff077 = t357;
    *(uint8_t*)0x7fff001ff076 = t358;
    *(uint8_t*)0x7fff001ff075 = t359;
    *(uint8_t*)0x7fff001ff074 = t360;
    *(uint8_t*)0x7fff001ff073 = t361;
    *(uint8_t*)0x7fff001ff072 = t362;
    *(uint8_t*)0x7fff001ff071 = t363;
    *(uint64_t*)0x7fff001ff070 = v4858;

    // 0x1421920e5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdff07f4d2d5d4d15;

    // 0x1421920f8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4914;

    // 0x14219212b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x7e;
    *(uint8_t*)0x7fff001fed96 = 0xf8;
    *(uint8_t*)0x7fff001fed95 = 0x6;
    *(uint8_t*)0x7fff001fed94 = 0xca;
    *(uint8_t*)0x7fff001fed93 = 0x8d;
    *(uint8_t*)0x7fff001fed92 = 0xe1;
    *(uint8_t*)0x7fff001fed91 = 0x85;
    *(uint64_t*)0x7fff001fed90 = v4985;

    // 0x142192138: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x9b;
    *(uint8_t*)0x7fff001fedc6 = 0x8f;
    *(uint8_t*)0x7fff001fedc5 = 0xe4;
    *(uint8_t*)0x7fff001fedc4 = 0xd1;
    *(uint8_t*)0x7fff001fedc3 = 0xd3;
    *(uint8_t*)0x7fff001fedc2 = 0xbd;
    *(uint8_t*)0x7fff001fedc1 = 0x40;
    *(uint64_t*)0x7fff001fedc0 = v4701;

    // 0x142192219: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x14219225e: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v5334;

    // 0x14219227c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47e38f8f3ccf2727;

    // 0x1421922ed: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5433;

    // 0x1421922f4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x84;
    *(uint8_t*)0x7fff001fee0e = 0xa5;
    *(uint8_t*)0x7fff001fee0d = 0x36;
    *(uint8_t*)0x7fff001fee0c = 0x25;
    *(uint8_t*)0x7fff001fee0b = 0xbe;
    *(uint8_t*)0x7fff001fee0a = 0xf1;
    *(uint8_t*)0x7fff001fee09 = 0xbc;
    *(uint64_t*)0x7fff001fee08 = v5543;

    // 0x142192306: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5564;

    // 0x14219235b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5661;

    // 0x1421923b2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xbc;
    *(uint8_t*)0x7fff001fee2e = 0x63;
    *(uint8_t*)0x7fff001fee2d = 0x8c;
    *(uint8_t*)0x7fff001fee2c = 0x8e;
    *(uint8_t*)0x7fff001fee2b = 0xe7;
    *(uint8_t*)0x7fff001fee2a = 0xaa;
    *(uint8_t*)0x7fff001fee29 = 0x6a;
    *(uint64_t*)0x7fff001fee28 = v5784;

    // 0x1421923bd: and r13d, 0x30ca730c
    *(bytes<0>*)<sym> = t364;

    // 0x1421923cc: cmp dword ptr [rbp - 0x48], eax
    *(bytes<0>*)<sym> = t365;

    // 0x1421923da: add r14d, r9d
    *(bytes<0>*)<sym> = t366;

    // 0x1421923e3: lea r11d, [r14 + r15]
    *(bytes<0>*)<sym> = t367;

    // 0x1421923ef: and ebx, edi
    *(bytes<0>*)<sym> = t368;

    // 0x1421923f1: sub r11d, r13d
    *(bytes<0>*)<sym> = t369;

    // 0x1421923f4: mov esi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t277;

    // 0x1421923f7: sub r11d, esi
    *(bytes<0>*)<sym> = t370;

    // 0x1421923fa: and edi, r11d
    *(bytes<0>*)<sym> = t371;

    // 0x142192421: cmp ebx, r15d
    *(bytes<0>*)<sym> = t372;

    // 0x142192428: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t373;

    // 0x142192438: cmp edi, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x142192445: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0xa5;
    *(uint8_t*)0x7fff001fee45 = 0x36;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xbe;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v5973;

    // 0x142192448: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
    *(uint64_t*)0x7fff001fee48 = v5685;

    // 0x14219244f: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
    *(uint64_t*)0x7fff001fee70 = v5763;

    // 0x142192453: or r13d, esi
    *(bytes<0>*)<sym> = t389;

    // 0x142192456: neg r13d
    *(bytes<0>*)<sym> = t390;

    // 0x142192459: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t391;

    // 0x142192483: movzx eax, r9b
    *(bytes<0>*)<sym> = t392;
    *(bytes<0>*)<sym> = t393;

    // 0x1421924d6: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t394;
    *(uint8_t*)0x7fff001fef2e = t395;
    *(uint8_t*)0x7fff001fef2d = t396;
    *(uint8_t*)0x7fff001fef2c = t397;
    *(uint8_t*)0x7fff001fef2b = t398;
    *(uint8_t*)0x7fff001fef2a = t399;
    *(uint8_t*)0x7fff001fef29 = t400;
    *(uint64_t*)0x7fff001fef28 = v6184;

    // 0x142192504: mov qword ptr [rbx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
    *(uint64_t*)0x7fff001fef60 = v6222;

    // 0x14219251c: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t408;
    *(uint8_t*)0x7fff001fef9e = t409;
    *(uint8_t*)0x7fff001fef9d = t410;
    *(uint8_t*)0x7fff001fef9c = t411;
    *(uint8_t*)0x7fff001fef9b = t412;
    *(uint8_t*)0x7fff001fef9a = t413;
    *(uint8_t*)0x7fff001fef99 = t414;
    *(uint64_t*)0x7fff001fef98 = v6255;

    // 0x14219259a: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v6368;

    // 0x142192650: mov qword ptr [rbx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6569;

    // 0x1404259d1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1404259d6;

    // 0x1404259de: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1404259e2;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t422;
    *(uint8_t*)0x7fff001feff6 = t423;
    *(uint8_t*)0x7fff001feff5 = t424;
    *(uint8_t*)0x7fff001feff4 = t425;
    *(uint8_t*)0x7fff001feff3 = t426;
    *(uint8_t*)0x7fff001feff2 = t427;
    *(uint8_t*)0x7fff001feff1 = t428;
    *(uint64_t*)0x7fff001feff0 = v6812;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t429;
    *(uint8_t*)0x7fff001fefee = t430;
    *(uint8_t*)0x7fff001fefed = t431;
    *(uint8_t*)0x7fff001fefec = t432;
    *(uint8_t*)0x7fff001fefeb = t433;
    *(uint8_t*)0x7fff001fefea = t434;
    *(uint8_t*)0x7fff001fefe9 = t435;
    *(uint64_t*)0x7fff001fefe8 = v6788;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t436;
    *(uint8_t*)0x7fff001fefe6 = t437;
    *(uint8_t*)0x7fff001fefe5 = t438;
    *(uint8_t*)0x7fff001fefe4 = t439;
    *(uint8_t*)0x7fff001fefe3 = t440;
    *(uint8_t*)0x7fff001fefe2 = t441;
    *(uint8_t*)0x7fff001fefe1 = t442;
    *(uint64_t*)0x7fff001fefe0 = v6810;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6786;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t443;
    *(uint8_t*)0x7fff001fefd6 = t444;
    *(uint8_t*)0x7fff001fefd5 = t445;
    *(uint8_t*)0x7fff001fefd4 = t446;
    *(uint8_t*)0x7fff001fefd3 = t447;
    *(uint8_t*)0x7fff001fefd2 = t448;
    *(uint8_t*)0x7fff001fefd1 = t449;
    *(uint64_t*)0x7fff001fefd0 = v6796;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t450;
    *(uint8_t*)0x7fff001fefce = t451;
    *(uint8_t*)0x7fff001fefcd = t452;
    *(uint8_t*)0x7fff001fefcc = t453;
    *(uint8_t*)0x7fff001fefcb = t454;
    *(uint8_t*)0x7fff001fefca = t455;
    *(uint8_t*)0x7fff001fefc9 = t456;
    *(uint64_t*)0x7fff001fefc8 = v6828;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t457;
    *(uint8_t*)0x7fff001fefc6 = t458;
    *(uint8_t*)0x7fff001fefc5 = t459;
    *(uint8_t*)0x7fff001fefc4 = t460;
    *(uint8_t*)0x7fff001fefc3 = t461;
    *(uint8_t*)0x7fff001fefc2 = t462;
    *(uint8_t*)0x7fff001fefc1 = t463;
    *(uint64_t*)0x7fff001fefc0 = v6818;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t464;
    *(uint8_t*)0x7fff001fefbe = t465;
    *(uint8_t*)0x7fff001fefbd = t466;
    *(uint8_t*)0x7fff001fefbc = t467;
    *(uint8_t*)0x7fff001fefbb = t468;
    *(uint8_t*)0x7fff001fefba = t469;
    *(uint8_t*)0x7fff001fefb9 = t470;
    *(uint64_t*)0x7fff001fefb8 = v6826;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t471;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t474;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t475;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t478;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t479;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t480;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0x743e46cfcaec630f: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t481;
    *(uint8_t*)0x3872fa404f7f56c5 = t481;

    // 0x743e46cfcaec6311: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t482;
    *(uint8_t*)0x3872fa404f7f56c5 = t482;

    // 0x743e46cfcaec6313: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t483;
    *(uint8_t*)0x3872fa404f7f56c5 = t483;

    // 0x743e46cfcaec6315: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t484;
    *(uint8_t*)0x3872fa404f7f56c5 = t484;

    // 0x743e46cfcaec6317: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t485;
    *(uint8_t*)0x3872fa404f7f56c5 = t485;

    // 0x743e46cfcaec6319: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t486;
    *(uint8_t*)0x3872fa404f7f56c5 = t486;

    // 0x743e46cfcaec631b: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t487;
    *(uint8_t*)0x3872fa404f7f56c5 = t487;

    // 0x743e46cfcaec631d: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t488;
    *(uint8_t*)0x3872fa404f7f56c5 = t488;

    // 0x743e46cfcaec631f: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t489;
    *(uint8_t*)0x3872fa404f7f56c5 = t489;

    // 0x743e46cfcaec6321: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t490;
    *(uint8_t*)0x3872fa404f7f56c5 = t490;

    // 0x743e46cfcaec6323: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t491;
    *(uint8_t*)0x3872fa404f7f56c5 = t491;

    // 0x743e46cfcaec6325: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t492;
    *(uint8_t*)0x3872fa404f7f56c5 = t492;

    // 0x743e46cfcaec6327: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t493;
    *(uint8_t*)0x3872fa404f7f56c5 = t493;

    // 0x743e46cfcaec6329: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t494;
    *(uint8_t*)0x3872fa404f7f56c5 = t494;

    // 0x743e46cfcaec632b: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t495;
    *(uint8_t*)0x3872fa404f7f56c5 = t495;

    // 0x743e46cfcaec632d: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t496;
    *(uint8_t*)0x3872fa404f7f56c5 = t496;

    // 0x743e46cfcaec632f: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t497;
    *(uint8_t*)0x3872fa404f7f56c5 = t497;

    // 0x743e46cfcaec6331: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t498;
    *(uint8_t*)0x3872fa404f7f56c5 = t498;

    // 0x743e46cfcaec6333: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t499;
    *(uint8_t*)0x3872fa404f7f56c5 = t499;

    // 0x743e46cfcaec6335: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t500;
    *(uint8_t*)0x3872fa404f7f56c5 = t500;

    // 0x743e46cfcaec6337: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t501;
    *(uint8_t*)0x3872fa404f7f56c5 = t501;

    // 0x743e46cfcaec6339: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t502;
    *(uint8_t*)0x3872fa404f7f56c5 = t502;

    // 0x743e46cfcaec633b: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t503;
    *(uint8_t*)0x3872fa404f7f56c5 = t503;

    // 0x743e46cfcaec633d: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t504;
    *(uint8_t*)0x3872fa404f7f56c5 = t504;

    // 0x743e46cfcaec633f: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t505;
    *(uint8_t*)0x3872fa404f7f56c5 = t505;

    // 0x743e46cfcaec6341: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t506;
    *(uint8_t*)0x3872fa404f7f56c5 = t506;

    // 0x743e46cfcaec6343: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t507;
    *(uint8_t*)0x3872fa404f7f56c5 = t507;

    // 0x743e46cfcaec6345: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t508;
    *(uint8_t*)0x3872fa404f7f56c5 = t508;

    // 0x743e46cfcaec6347: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t509;
    *(uint8_t*)0x3872fa404f7f56c5 = t509;

    // 0x743e46cfcaec6349: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t510;
    *(uint8_t*)0x3872fa404f7f56c5 = t510;

    // 0x743e46cfcaec634b: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t511;
    *(uint8_t*)0x3872fa404f7f56c5 = t511;

    // 0x743e46cfcaec634d: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t512;
    *(uint8_t*)0x3872fa404f7f56c5 = t512;

    // 0x743e46cfcaec634f: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t513;
    *(uint8_t*)0x3872fa404f7f56c5 = t513;

    // 0x743e46cfcaec6351: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t514;
    *(uint8_t*)0x3872fa404f7f56c5 = t514;

    // 0x743e46cfcaec6353: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t515;
    *(uint8_t*)0x3872fa404f7f56c5 = t515;

    // 0x743e46cfcaec6355: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t516;
    *(uint8_t*)0x3872fa404f7f56c5 = t516;

    // 0x743e46cfcaec6357: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t517;
    *(uint8_t*)0x3872fa404f7f56c5 = t517;

    // 0x743e46cfcaec6359: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t518;
    *(uint8_t*)0x3872fa404f7f56c5 = t518;

    // 0x743e46cfcaec635b: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t519;
    *(uint8_t*)0x3872fa404f7f56c5 = t519;

    // 0x743e46cfcaec635d: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t520;
    *(uint8_t*)0x3872fa404f7f56c5 = t520;

    // 0x743e46cfcaec635f: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t521;
    *(uint8_t*)0x3872fa404f7f56c5 = t521;

    // 0x743e46cfcaec6361: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t522;
    *(uint8_t*)0x3872fa404f7f56c5 = t522;

    // 0x743e46cfcaec6363: add byte ptr [rax], al
    *(uint8_t*)0x3872fa404f7f56c5 = t523;
    *(uint8_t*)0x3872fa404f7f56c5 = t523;
```
