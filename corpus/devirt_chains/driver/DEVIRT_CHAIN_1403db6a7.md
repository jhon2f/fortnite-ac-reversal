# Devirtualized pseudocode — chain driver_1403db6a7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403db6a7` |
| seed | `0xa5a678a51732e5a9` |
| insns_emulated | `4000` |
| expected_insns | `1418` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6000000017b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1310 |
| raw mem_writes | 6597 |
| stmts after lifting | 2947 |
| constant-only writes before fold | 1600 |
| constant-only writes after fold  | 1600 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 877 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x54454157
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6000000017b2
```

## CSE common sub-expressions

```
    t1 = (v3682 * v3684)
    t2 = concat(extract<63:16>(v3701), 0x0)
    t3 = concat(extract<63:8>(v3711), 0x0)
    t4 = (v4330 >> 0x28)
    t5 = (v4375 & v3684)
    t6 = (v5178 ^ v5174)
    t7 = (v5180 * v5174)
    t8 = (v5191 >> 0x3c)
    t9 = (v5200 >> 0x20)
   t10 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t11 = (v5209 ^ v5187)
   t12 = (v5216 * v5174)
   t13 = (v5229 ^ v5227)
   t14 = (v5231 * v5227)
   t15 = (v5242 >> 0x3c)
   t16 = (v5251 >> 0x20)
   t17 = (v5253 >> (zext<64>(extract<7:0>(v5244)) & 0x3f))
   t18 = (v5260 ^ v5238)
   t19 = (v5267 * v5227)
   t20 = (v5223 ^ v5274)
   t21 = (v5287 ^ v5285)
   t22 = (v5289 * v5285)
   t23 = (v5300 >> 0x3c)
   t24 = (v5309 >> 0x20)
   t25 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t26 = (v5325 ^ v5278)
   t27 = (v5318 ^ v5296)
   t28 = (v5347 * v5285)
   t29 = (v5354 ^ v5274)
   t30 = (v5365 ^ v5358)
   t31 = (v5480 | v5374)
   t32 = concat(extract<63:8>(v5334), ((v5487 == 1) ? 0x1 : 0x0))
   t33 = (v5493 ^ v5491)
   t34 = (v5495 * v5491)
   t35 = (v5506 >> 0x3c)
   t36 = (v5515 >> 0x20)
   t37 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
   t38 = (v5524 ^ v5502)
   t39 = (v5531 * v5491)
   t40 = concat(extract<63:8>(v5334), (((v5487 == 1) ? 0x1 : 0x0) & 0x1))
   t41 = (v5538 ^ v5274)
   t42 = (v5556 ^ v5549)
   t43 = concat(0x0, ((v5563 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v5581)
   t45 = zext<?>(v5584)
   t46 = (v5607 ^ v5605)
   t47 = (v5609 * v5605)
   t48 = (v5620 >> 0x3c)
   t49 = (v5629 >> 0x20)
   t50 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
   t51 = (v5638 ^ v5616)
   t52 = (v5645 * v5605)
   t53 = (v5652 ^ v5274)
   t54 = (v5682 - v5674)
   t55 = (v5692 + v5684)
   t56 = (v5694 * v5592)
   t57 = (v5742 + v5674)
   t58 = (v5829 - v5746)
   t59 = concat(extract<63:8>(v5176), 0x0)
   t60 = concat(extract<63:8>(v5592), 0x0)
   t61 = (v6171 - v5839)
   t62 = (v6253 + v6203)
   t63 = (v6384 - v6376)
   t64 = zext<?>(v6619)
   t65 = concat(extract<63:8>(v6620), 0x0)
   t66 = (v6769 - v5839)
   t67 = (v6808 + v6800)
   t68 = (v6376 + v3040)
   t69 = (v6834 + v6826)
   t70 = (v6921 & v6917)
   t71 = (v6923 + v6923)
   t72 = (v6917 + v6919)
   t73 = (v6938 - v6930)
   t74 = (v6942 & v6952)
   t75 = (v6944 & v6952)
   t76 = (v6968 - v6910)
   t77 = (v6986 | v5448)
   t78 = (v7048 * v6988)
   t79 = (v7073 >> 0x26)
   t80 = (v7071 >> 0x25)
   t81 = zext<?>(v7089)
   t82 = concat(0x0, (((~(v7106) & ~(v7110)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v7114)
   t84 = zext<?>(v7130)
   t85 = zext<?>(v7156)
   t86 = zext<?>(v7173)
   t87 = (v7174 << 0x26)
   t88 = (v6961 - v7165)
   t89 = (v7189 + v7182)
   t90 = (v6970 - v7205)
   t91 = (v7165 + v7056)
   t92 = (v7197 - v7056)
   t93 = (v7225 - v7056)
   t94 = (v7364 * v7366)
   t95 = (v7368 - v7372)
   t96 = -(v7372)
   t97 = (v7400 * v6988)
   t98 = (v7374 - v7412)
   t99 = (v7366 - v7398)
  t100 = (v7428 - v7408)
  t101 = (v7398 + v7408)
  t102 = zext<?>(v7498)
  t103 = zext<?>(v7501)
  t104 = zext<?>(v7509)
  t105 = zext<?>(v7512)
  t106 = zext<?>(v7520)
  t107 = zext<?>(v7529)
  t108 = zext<?>(v7532)
  t109 = zext<?>(v7540)
  t110 = zext<?>(v7549)
  t111 = zext<?>(v7552)
  t112 = zext<?>(v7561)
  t113 = (v7569 >> 0x1d)
  t114 = zext<?>(v7578)
  t115 = zext<?>(v7581)
  t116 = (v7589 >> 0x1c)
  t117 = zext<?>(v7598)
  t118 = concat(0x0, (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7631)
  t120 = zext<?>(v7642)
  t121 = zext<?>(v7651)
  t122 = (v7652 << 0x1d)
  t123 = (v7562 | v7662)
  t124 = zext<?>(v7676)
  t125 = zext<?>(v7684)
  t126 = (v7692 >> 0x3a)
  t127 = (v7496 >> 0x39)
  t128 = concat(extract<63:8>(v7701), (extract<7:0>(v7701) & 0x17))
  t129 = zext<?>(v7715)
  t130 = zext<?>(v7724)
  t131 = concat(extract<63:8>(v7662), ((v7738 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, ((((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0) & ((v7738 == 1) ? 0x1 : 0x0)))
  t133 = concat(extract<63:8>(v7677), (((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v7677), ((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | ((((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0) & ((v7738 == 1) ? 0x1 : 0x0))))
  t135 = concat(extract<63:8>(v7677), (((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | ((((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0) & ((v7738 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7701) & 0x17)))
  t136 = concat(extract<63:8>(v7694), (extract<7:0>(v7694) + zext<?>(v7776)))
  t137 = (v7790 & v7669)
  t138 = (v7792 - v7398)
  t139 = concat(extract<63:8>(v7694), ((extract<7:0>(v7694) + zext<?>(v7776)) - (((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | ((((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0) & ((v7738 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7701) & 0x17))))
  t140 = concat(extract<63:8>(v7694), (((extract<7:0>(v7694) + zext<?>(v7776)) - (((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | ((((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0) & ((v7738 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7701) & 0x17))) + 0xb))
  t141 = zext<?>(v7824)
  t142 = (v7825 << 0x3a)
  t143 = (v7799 + v7827)
  t144 = (v7834 - v7408)
  t145 = (v7934 - v7936)
  t146 = (v7938 - v7925)
  t147 = (v7954 + v7946)
  t148 = concat(extract<63:8>(v7946), 0x1)
  t149 = concat(extract<63:8>(v7946), 0xa1)
  t150 = zext<?>(v8064)
  t151 = zext<?>(v8072)
  t152 = zext<?>(v8077)
  t153 = (v8025 + v8047)
  t154 = zext<?>(v8096)
  t155 = zext<?>(v8099)
  t156 = zext<?>(v8107)
  t157 = zext<?>(v8115)
  t158 = (v8132 >> 0x1c)
  t159 = zext<?>(v8141)
  t160 = zext<?>(v8144)
  t161 = zext<?>(v8152)
  t162 = zext<?>(v8155)
  t163 = concat(0x0, (((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8197)
  t166 = zext<?>(v8208)
  t167 = zext<?>(v8216)
  t168 = zext<?>(v8225)
  t169 = zext<?>(v8234)
  t170 = (v8226 << 0x1c)
  t171 = (v8116 | v8242)
  t172 = (v7932 >> 0x38)
  t173 = concat(0x0, (0x1f | extract<7:0>(v8263)))
  t174 = concat(extract<63:8>(v8108), (((~(v8281) & ~(v8285)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v8289)
  t176 = concat(extract<63:8>(v8290), ((v8303 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, ((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8303 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8303 == 1) ? 0x1 : 0x0)) | (((~(v8281) & ~(v8285)) == 1) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v8235), (((~(v8323) & ~(v8327)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v8331)
  t181 = zext<?>(v8340)
  t182 = concat(extract<63:8>(v8341), ((v8354 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (0x1f + extract<7:0>(v8263)))
  t184 = concat(0x0, ((0x1f + extract<7:0>(v8263)) + (((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8303 == 1) ? 0x1 : 0x0)) | (((~(v8281) & ~(v8285)) == 1) ? 0x1 : 0x0))))
  t185 = concat(0x0, ((((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0) & ((v8354 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0) & ((v8354 == 1) ? 0x1 : 0x0)) | (((~(v8323) & ~(v8327)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0) & ((v8354 == 1) ? 0x1 : 0x0)) | (((~(v8323) & ~(v8327)) == 1) ? 0x1 : 0x0)) + (0x1f | extract<7:0>(v8263))))
  t188 = concat(0x0, (((0x1f + extract<7:0>(v8263)) + (((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8303 == 1) ? 0x1 : 0x0)) | (((~(v8281) & ~(v8285)) == 1) ? 0x1 : 0x0))) - ((((((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0) & ((v8354 == 1) ? 0x1 : 0x0)) | (((~(v8323) & ~(v8327)) == 1) ? 0x1 : 0x0)) + (0x1f | extract<7:0>(v8263)))))
  t189 = (v8406 & v8249)
  t190 = zext<?>(v8416)
  t191 = (v8417 << 0x38)
  t192 = (v8408 | v8419)
  t193 = (v8433 * v8435)
  t194 = (v8437 - v8426)
  t195 = -(v8426)
  t196 = (v8475 * v8483)
  t197 = (v8441 - v8489)
  t198 = (v8435 - v8467)
  t199 = (v8517 - v8467)
  t200 = (v8467 + v8485)
  t201 = (v8505 - v8485)
  t202 = (v8524 - v8485)
  t203 = (v8602 + v8594)
  t204 = (v8723 * v8483)
  t205 = -(v8731)
  t206 = (v8800 + v8743)
  t207 = (v8906 * v3146)
  t208 = (v8939 + v3686)
  t209 = zext<?>(v8962)
  t210 = zext<?>(v8972)
  t211 = zext<?>(v8989)
  t212 = zext<?>(v8997)
  t213 = (v9012 * v9005)
  t214 = (v9018 + v9014)
  t215 = (v9032 - v6997)
  t216 = (v9042 + v9034)
  t217 = (v9052 | v5367)
  t218 = concat(extract<63:8>(v9034), 0x0)
  t219 = concat(extract<63:8>(v9005), 0xa0)
  t220 = (v9054 | v5327)
  t221 = concat(extract<63:8>(v8880), ((v9077 == 0) ? 0x1 : 0x0))
  t222 = concat(extract<63:8>(v8880), (((v9077 == 0) ? 0x1 : 0x0) & 0xa0))
  t223 = zext<?>(v9212)
  t224 = (v9215 * v9044)
  t225 = concat(extract<63:8>(v9213), (v9211 & 0xa1))
  t226 = concat(extract<63:8>(v9213), 0x0)
  t227 = (v9347 & 0xffffffffffffff00)
  t228 = (v9345 - v9356)
  t229 = (v9379 | v9388)
  t230 = (v9399 * v9364)
  t231 = (v9406 + v9356)
  t232 = zext<?>(v9568)
  t233 = (v9461 * v9578)
  t234 = (v9578 * v9453)
  t235 = extract<127:64>((zext<?>(v9578) * 0xe0570011c0c8551c))
  t236 = (v9590 + v9585)
  t237 = (v9589 + v3756)
  t238 = (v9594 + zext<?>(v9604))
  t239 = (v9640 * v9642)
  t240 = (v9644 - v9648)
  t241 = (v9691 * v6988)
  t242 = (v9650 - v9774)
  t243 = (v9790 * v9642)
  t244 = (v9796 - v9699)
  t245 = (v9792 - v9673)
  t246 = (v9830 - v9699)
  t247 = (v9699 + v9673)
  t248 = (v9911 - v9909)
  t249 = (v9921 + v9913)
  t250 = (v9923 * v9388)
  t251 = (v9937 - v9931)
  t252 = (v9955 + v9953)
  t253 = (v9965 + v9931)
  t254 = (v9981 + v9973)
  t255 = (v10046 * v9388)
  t256 = (v10036 - v10054)
  t257 = (v10066 + v10058)
  t258 = (v10080 + v10086)
  t259 = (v10114 + v10106)
  t260 = (v10136 + v10128)
  t261 = (v10158 + v10054)
  t262 = (v10206 + v10198)
  t263 = (v10208 + v6870)
  t264 = zext<?>(v10306)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v3053)
  t350 = extract<55:48>(v3053)
  t351 = extract<47:40>(v3053)
  t352 = extract<39:32>(v3053)
  t353 = extract<31:24>(v3053)
  t354 = extract<23:16>(v3053)
  t355 = extract<15:8>(v3053)
  t356 = extract<63:56>(v3066)
  t357 = extract<55:48>(v3066)
  t358 = extract<47:40>(v3066)
  t359 = extract<39:32>(v3066)
  t360 = extract<31:24>(v3066)
  t361 = extract<23:16>(v3066)
  t362 = extract<15:8>(v3066)
  t363 = extract<63:56>(v3081)
  t364 = extract<55:48>(v3081)
  t365 = extract<47:40>(v3081)
  t366 = extract<39:32>(v3081)
  t367 = extract<31:24>(v3081)
  t368 = extract<23:16>(v3081)
  t369 = extract<15:8>(v3081)
  t370 = extract<63:56>(v3094)
  t371 = extract<55:48>(v3094)
  t372 = extract<47:40>(v3094)
  t373 = extract<39:32>(v3094)
  t374 = extract<31:24>(v3094)
  t375 = extract<23:16>(v3094)
  t376 = extract<15:8>(v3094)
  t377 = extract<63:56>(v3120)
  t378 = extract<55:48>(v3120)
  t379 = extract<47:40>(v3120)
  t380 = extract<39:32>(v3120)
  t381 = extract<31:24>(v3120)
  t382 = extract<23:16>(v3120)
  t383 = extract<15:8>(v3120)
  t384 = extract<63:56>(v3146)
  t385 = extract<55:48>(v3146)
  t386 = extract<47:40>(v3146)
  t387 = extract<39:32>(v3146)
  t388 = extract<31:24>(v3146)
  t389 = extract<23:16>(v3146)
  t390 = extract<15:8>(v3146)
  t391 = extract<63:56>(v3159)
  t392 = extract<55:48>(v3159)
  t393 = extract<47:40>(v3159)
  t394 = extract<39:32>(v3159)
  t395 = extract<31:24>(v3159)
  t396 = extract<23:16>(v3159)
  t397 = extract<15:8>(v3159)
  t398 = extract<63:56>(v3185)
  t399 = extract<55:48>(v3185)
  t400 = extract<47:40>(v3185)
  t401 = extract<39:32>(v3185)
  t402 = extract<31:24>(v3185)
  t403 = extract<23:16>(v3185)
  t404 = extract<15:8>(v3185)
  t405 = extract<63:56>(v3211)
  t406 = extract<55:48>(v3211)
  t407 = extract<47:40>(v3211)
  t408 = extract<39:32>(v3211)
  t409 = extract<31:24>(v3211)
  t410 = extract<23:16>(v3211)
  t411 = extract<15:8>(v3211)
  t412 = extract<63:56>(v3224)
  t413 = extract<55:48>(v3224)
  t414 = extract<47:40>(v3224)
  t415 = extract<39:32>(v3224)
  t416 = extract<31:24>(v3224)
  t417 = extract<23:16>(v3224)
  t418 = extract<15:8>(v3224)
  t419 = extract<63:56>(v3263)
  t420 = extract<55:48>(v3263)
  t421 = extract<47:40>(v3263)
  t422 = extract<39:32>(v3263)
  t423 = extract<31:24>(v3263)
  t424 = extract<23:16>(v3263)
  t425 = extract<15:8>(v3263)
  t426 = extract<63:56>(v3686)
  t427 = extract<55:48>(v3686)
  t428 = extract<47:40>(v3686)
  t429 = extract<39:32>(v3686)
  t430 = extract<31:24>(v3686)
  t431 = extract<23:16>(v3686)
  t432 = extract<15:8>(v3686)
  t433 = extract<63:56>(v5327)
  t434 = extract<55:48>(v5327)
  t435 = extract<47:40>(v5327)
  t436 = extract<39:32>(v5327)
  t437 = extract<31:24>(v5327)
  t438 = extract<23:16>(v5327)
  t439 = extract<15:8>(v5327)
  t440 = extract<63:56>(v5367)
  t441 = extract<55:48>(v5367)
  t442 = extract<47:40>(v5367)
  t443 = extract<39:32>(v5367)
  t444 = extract<31:24>(v5367)
  t445 = extract<23:16>(v5367)
  t446 = extract<15:8>(v5367)
  t447 = extract<63:56>(v5558)
  t448 = extract<55:48>(v5558)
  t449 = extract<47:40>(v5558)
  t450 = extract<39:32>(v5558)
  t451 = extract<31:24>(v5558)
  t452 = extract<23:16>(v5558)
  t453 = extract<15:8>(v5558)
  t454 = (((v5487 == 1) ? 0x1 : 0x0) & 0x1)
  t455 = zext<?>(v5580)
  t456 = (extract<31:0>(v5578) & v5581)
  t457 = extract<63:56>(v5585)
  t458 = extract<55:48>(v5585)
  t459 = extract<47:40>(v5585)
  t460 = extract<39:32>(v5585)
  t461 = extract<31:24>(v5584)
  t462 = extract<23:16>(v5584)
  t463 = extract<15:8>(v5584)
  t464 = extract<63:56>(v5656)
  t465 = extract<55:48>(v5656)
  t466 = extract<47:40>(v5656)
  t467 = extract<39:32>(v5656)
  t468 = extract<31:24>(v5656)
  t469 = extract<23:16>(v5656)
  t470 = extract<15:8>(v5656)
  t471 = extract<63:56>(v5839)
  t472 = extract<55:48>(v5839)
  t473 = extract<47:40>(v5839)
  t474 = extract<39:32>(v5839)
  t475 = extract<31:24>(v5839)
  t476 = extract<23:16>(v5839)
  t477 = extract<15:8>(v5839)
  t478 = extract<31:0>(v6428)
  t479 = extract<63:56>(v6870)
  t480 = extract<55:48>(v6870)
  t481 = extract<47:40>(v6870)
  t482 = extract<39:32>(v6870)
  t483 = extract<31:24>(v6870)
  t484 = extract<23:16>(v6870)
  t485 = extract<15:8>(v6870)
  t486 = extract<63:56>(v6988)
  t487 = extract<55:48>(v6988)
  t488 = extract<47:40>(v6988)
  t489 = extract<39:32>(v6988)
  t490 = extract<31:24>(v6988)
  t491 = extract<23:16>(v6988)
  t492 = extract<15:8>(v6988)
  t493 = (extract<31:0>(v7082) & 0x20ae8be)
  t494 = (v6961 - v6954)
  t495 = (extract<31:0>(v7112) | v7089)
  t496 = (v6954 - v6917)
  t497 = (extract<31:0>(v7075) + zext<?>(v7124))
  t498 = (v7130 - v7114)
  t499 = (v7156 + 0x305745f)
  t500 = extract<63:56>(v7345)
  t501 = extract<55:48>(v7345)
  t502 = extract<47:40>(v7345)
  t503 = extract<39:32>(v7345)
  t504 = extract<31:24>(v7345)
  t505 = extract<23:16>(v7345)
  t506 = extract<15:8>(v7345)
  t507 = extract<63:56>(v7436)
  t508 = extract<55:48>(v7436)
  t509 = extract<47:40>(v7436)
  t510 = extract<39:32>(v7436)
  t511 = extract<31:24>(v7436)
  t512 = extract<23:16>(v7436)
  t513 = extract<15:8>(v7436)
  t514 = extract<31:0>(v7496)
  t515 = (v7498 & 0x1fffffff)
  t516 = (v7509 & 0x692c645)
  t517 = (v7512 + v7512)
  t518 = extract<31:0>((0x1692c645 + v7496))
  t519 = (v7529 & 0x1fffffff)
  t520 = -(v7520)
  t521 = extract<31:0>((v7496 + v7541))
  t522 = (v7549 + 0x1692c645)
  t523 = (v7552 & 0x1fffffff)
  t524 = extract<31:0>(v7571)
  t525 = (v7578 & 0x1fffffff)
  t526 = (extract<31:0>(v7591) & 0x8c66391)
  t527 = (v7561 - v7532)
  t528 = (v7532 - v7501)
  t529 = ((extract<31:0>(v7571) + 0x146331c8) + zext<?>(v7625))
  t530 = (v7631 - v7598)
  t531 = (v7642 - extract<31:0>(v7621))
  t532 = (v7651 & 0x1fffffff)
  t533 = (v7631 & 0x1fffffff)
  t534 = (v7598 + extract<31:0>(v7621))
  t535 = -(v7715)
  t536 = (v7724 & 0x1fffffff)
  t537 = (v7676 - v7684)
  t538 = (v7684 - v7581)
  t539 = (((extract<7:0>(v7694) + zext<?>(v7776)) - (((((~(v7751) & ~(v7755)) == 1) ? 0x1 : 0x0) | ((((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0) & ((v7738 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7701) & 0x17))) + 0xb)
  t540 = zext<?>(v7823)
  t541 = extract<63:56>(v7904)
  t542 = extract<55:48>(v7904)
  t543 = extract<47:40>(v7904)
  t544 = extract<39:32>(v7904)
  t545 = extract<31:24>(v7904)
  t546 = extract<23:16>(v7904)
  t547 = extract<15:8>(v7904)
  t548 = (0x3f37aae4 | extract<31:0>(v7932))
  t549 = extract<31:0>((v8060 + v7932))
  t550 = (v8072 - v8064)
  t551 = extract<31:0>(v7932)
  t552 = (v8096 & 0xfffffff)
  t553 = (v8072 & 0xfffffff)
  t554 = (v8077 & 0xfffffff)
  t555 = extract<31:0>(v8134)
  t556 = (v8141 & 0xfffffff)
  t557 = extract<31:0>((v8125 + v8134))
  t558 = (extract<31:0>(v8134) | 0xfa8ffee3)
  t559 = (v8099 - v8107)
  t560 = (v8115 - v8107)
  t561 = (v8152 + extract<31:0>(v8178))
  t562 = (v8197 & 0xfffffff)
  t563 = (v8197 - v8155)
  t564 = (v8216 - extract<31:0>(v8195))
  t565 = (0xfffffff & v8225)
  t566 = (v8144 - v8208)
  t567 = (0xfa8ffee3 + extract<31:0>(v8178))
  t568 = (v8289 & 0xfffffff)
  t569 = (v8234 - v8208)
  t570 = (v8155 + extract<31:0>(v8195))
  t571 = -(v8331)
  t572 = (v8340 & 0xfffffff)
  t573 = (((0x1f + extract<7:0>(v8263)) + (((((~(v8172) & ~(v8176)) == 1) ? 0x1 : 0x0) & ((v8303 == 1) ? 0x1 : 0x0)) | (((~(v8281) & ~(v8285)) == 1) ? 0x1 : 0x0))) - ((((((~(v8189) & ~(v8193)) == 1) ? 0x1 : 0x0) & ((v8354 == 1) ? 0x1 : 0x0)) | (((~(v8323) & ~(v8327)) == 1) ? 0x1 : 0x0)) + (0x1f | extract<7:0>(v8263))))
  t574 = zext<?>(v8415)
  t575 = extract<63:56>(v8654)
  t576 = extract<55:48>(v8654)
  t577 = extract<47:40>(v8654)
  t578 = extract<39:32>(v8654)
  t579 = extract<31:24>(v8654)
  t580 = extract<23:16>(v8654)
  t581 = extract<15:8>(v8654)
  t582 = (0x1 | v5584)
  t583 = (0x1 | v8962)
  t584 = (0x1 | v8972)
  t585 = (v8989 & 0x1)
  t586 = extract<63:56>(v9081)
  t587 = extract<55:48>(v9081)
  t588 = extract<47:40>(v9081)
  t589 = extract<39:32>(v9081)
  t590 = extract<31:24>(v9081)
  t591 = extract<23:16>(v9081)
  t592 = extract<15:8>(v9081)
  t593 = extract<63:56>(v9094)
  t594 = extract<55:48>(v9094)
  t595 = extract<47:40>(v9094)
  t596 = extract<39:32>(v9094)
  t597 = extract<31:24>(v9094)
  t598 = extract<23:16>(v9094)
  t599 = extract<15:8>(v9094)
  t600 = extract<63:56>(v9107)
  t601 = extract<55:48>(v9107)
  t602 = extract<47:40>(v9107)
  t603 = extract<39:32>(v9107)
  t604 = extract<31:24>(v9107)
  t605 = extract<23:16>(v9107)
  t606 = extract<15:8>(v9107)
  t607 = extract<63:56>(v8086)
  t608 = extract<55:48>(v8086)
  t609 = extract<47:40>(v8086)
  t610 = extract<39:32>(v8086)
  t611 = extract<31:24>(v8086)
  t612 = extract<23:16>(v8086)
  t613 = extract<15:8>(v8086)
  t614 = extract<63:56>(v9131)
  t615 = extract<55:48>(v9131)
  t616 = extract<47:40>(v9131)
  t617 = extract<39:32>(v9131)
  t618 = extract<31:24>(v9131)
  t619 = extract<23:16>(v9131)
  t620 = extract<15:8>(v9131)
  t621 = extract<63:56>(v8880)
  t622 = extract<55:48>(v8880)
  t623 = extract<47:40>(v8880)
  t624 = extract<39:32>(v8880)
  t625 = extract<31:24>(v8880)
  t626 = extract<23:16>(v8880)
  t627 = extract<15:8>(v8880)
  t628 = extract<63:56>(v8943)
  t629 = extract<55:48>(v8943)
  t630 = extract<47:40>(v8943)
  t631 = extract<39:32>(v8943)
  t632 = extract<31:24>(v8943)
  t633 = extract<23:16>(v8943)
  t634 = extract<15:8>(v8943)
  t635 = (((v9077 == 0) ? 0x1 : 0x0) & 0xa0)
  t636 = zext<?>(v9211)
  t637 = extract<63:56>(v9226)
  t638 = extract<55:48>(v9226)
  t639 = extract<47:40>(v9226)
  t640 = extract<39:32>(v9226)
  t641 = extract<31:24>(v9226)
  t642 = extract<23:16>(v9226)
  t643 = extract<15:8>(v9226)
  t644 = extract<63:56>(v9410)
  t645 = extract<55:48>(v9410)
  t646 = extract<47:40>(v9410)
  t647 = extract<39:32>(v9410)
  t648 = extract<31:24>(v9410)
  t649 = extract<23:16>(v9410)
  t650 = extract<15:8>(v9410)
  t651 = (v5584 | 0x1)
  t652 = extract<63:56>(v9610)
  t653 = extract<55:48>(v9610)
  t654 = extract<47:40>(v9610)
  t655 = extract<39:32>(v9610)
  t656 = extract<31:24>(v9610)
  t657 = extract<23:16>(v9610)
  t658 = extract<15:8>(v9610)
  t659 = extract<63:56>(v9602)
  t660 = extract<55:48>(v9602)
  t661 = extract<47:40>(v9602)
  t662 = extract<39:32>(v9602)
  t663 = extract<31:24>(v9602)
  t664 = extract<23:16>(v9602)
  t665 = extract<15:8>(v9602)
  t666 = extract<63:56>(v9890)
  t667 = extract<55:48>(v9890)
  t668 = extract<47:40>(v9890)
  t669 = extract<39:32>(v9890)
  t670 = extract<31:24>(v9890)
  t671 = extract<23:16>(v9890)
  t672 = extract<15:8>(v9890)
  t673 = extract<63:56>(v9995)
  t674 = extract<55:48>(v9995)
  t675 = extract<47:40>(v9995)
  t676 = extract<39:32>(v9995)
  t677 = extract<31:24>(v9995)
  t678 = extract<23:16>(v9995)
  t679 = extract<15:8>(v9995)
  t680 = concat(v9619, v9620, v9621, v9622, v9623, v9624, v9625, v9626, v9630, v9631, v9632, v9633, v9634, v9635, v9636, v9637)
  t681 = (vip_ctx_200 + extract<7:0>(v10284))
  t682 = ((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t683 = (((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t684 = ((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t685 = (((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t686 = ((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t687 = (((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t688 = ((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t689 = (((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t690 = ((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t691 = (((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t692 = ((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t693 = (((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t694 = ((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t695 = (((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t696 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t697 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t698 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t699 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t700 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t701 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t702 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t703 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t704 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t705 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t706 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t707 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t708 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t709 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t710 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t711 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t712 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t713 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t714 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t715 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t716 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t717 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t718 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t719 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t720 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
  t721 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284)) + extract<7:0>(v10284))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14192bb5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140feb4dd: mov rbp, rsp
    rbp = v2770;

    // 0x140feb4e7: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140feb4ef: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140feb531: mov rcx, rsi
    rcx = v2840;

    // 0x140feb544: imul rdi, rbx
    rdi = v2860;

    // 0x140feb55b: mov rdi, rsi
    rdi = v2840;

    // 0x140feb56e: mov r8, rcx
    r8 = v2909;

    // 0x140feb571: imul r8, rbx
    r8 = v2917;

    // 0x140feb59a: mov rdx, r9
    rdx = v2954;

    // 0x140feb5dc: mov r14, r10
    r14 = v3025;

    // 0x140feb5e6: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140feb5f1: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140feb5fd: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140feb60b: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x140feb617: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140feb623: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140feb632: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x140feb641: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140feb650: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140feb65f: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140feb67a: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140feb698: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140feb6a7: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140feb6d1: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140feb6f8: sub rcx, r9
    rcx = v3280;

    // 0x140feb6fb: add r15, r9
    r15 = v3296;

    // 0x140feb702: mov r12, r14
    r12 = v3027;

    // 0x140feb705: add r15, rcx
    r15 = v3312;

    // 0x140feb716: mov r10, rdx
    r10 = v3278;

    // 0x140feb719: xor r10, r8
    r10 = v3345;

    // 0x140feb720: mov rcx, r10
    rcx = v3356;

    // 0x140feb727: mov r9, r10
    r9 = v3356;

    // 0x140feb73b: mov r15, rdx
    r15 = v3278;

    // 0x140feb73e: xor r15, r14
    r15 = v3385;

    // 0x140feb745: mov rcx, r15
    rcx = v3396;

    // 0x140feb74c: mov rax, r15
    rax = v3396;

    // 0x140feb753: shr rax, cl
    rax = v3411;

    // 0x140feb785: mov r10, rdx
    r10 = v3278;

    // 0x140feb788: xor r10, r9
    r10 = v3463;

    // 0x140feb78f: mov rcx, r10
    rcx = v3485;

    // 0x140feb796: mov r14, r10
    r14 = v3485;

    // 0x140feb7c1: xor rdx, r10
    rdx = v3541;

    // 0x140feb7c8: mov rcx, rdx
    rcx = v3550;

    // 0x140feb7cf: mov r15, rdx
    r15 = v3550;

    // 0x140feb7d9: or r9, r8
    r9 = v3456;

    // 0x140feb7f3: or rax, r9
    rax = v3579;

    // 0x140feb806: mov rax, rsi
    rax = v2840;

    // 0x140feb819: imul r8, rbx
    r8 = v3643;

    // 0x140feb831: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3146;

    // 0x140feb838: imul rax, r14
    rax = t1;

    // 0x140feb843: sub al, cl
    rax = v3686;

    // 0x140feb845: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2954;

    // 0x140feb84c: mul dl
    rax = t2;

    // 0x140feb84e: add al, cl
    rax = t3;

    // 0x140feb898: mov rax, rsi
    rax = v2840;

    // 0x140feb8ab: mov r15, rbx
    r15 = v2836;

    // 0x140feb8ae: imul rcx, rbx
    rcx = v3815;

    // 0x140feb8c9: mov rax, rsi
    rax = v2840;

    // 0x140feb8dc: imul rcx, rbx
    rcx = v3877;

    // 0x140feb8e3: mov r8, r13
    r8 = v2792;

    // 0x140feb8fa: mov r13, qword ptr [rbp - 0x100]
    r13 = v3107;

    // 0x140feb90b: mov rax, rcx
    rax = v3931;

    // 0x140feb90e: mov r10, rcx
    r10 = v3931;

    // 0x140feb921: imul rcx, rbx
    rcx = v3953;

    // 0x140feb94c: imul rax, rbx
    rax = v4011;

    // 0x140feb97a: mov rsi, r12
    rsi = v3324;

    // 0x140feb983: imul rcx, rax
    rcx = v4069;

    // 0x140feb9e0: imul r9, rbx
    r9 = v4190;

    // 0x140feba04: mov rbx, rdx
    rbx = v3709;

    // 0x140feba1b: sub rax, rcx
    rax = v4252;

    // 0x140feba2e: add r9, rcx
    r9 = v4278;

    // 0x140feba35: mov r10, r12
    r10 = v3324;

    // 0x140feba3f: add r9, rdx
    r9 = v4286;

    // 0x140feba46: mov rax, r14
    rax = v3684;

    // 0x140feba49: shr rax, 0x28
    rax = t4;

    // 0x140feba4d: mov r12, qword ptr [rbp - 0x98]
    r12 = v3133;

    // 0x140feba58: mov rsi, r12
    rsi = v4339;

    // 0x140feba63: add rsi, rax
    rsi = v4341;

    // 0x140feba7d: mov rdx, r12
    rdx = v4339;

    // 0x140feba83: and rax, r14
    rax = t5;

    // 0x140feba89: mov r8, rsi
    r8 = v4358;

    // 0x140feba94: add rsi, rax
    rsi = v4393;

    // 0x140feba9a: mov r9, rsi
    r9 = v4414;

    // 0x140febaa0: add r9, r9
    r9 = v4432;

    // 0x140febaa3: lea rax, [rsi + rdi]
    rax = v3079;

    // 0x140febaa7: mov rdx, rax
    rdx = v4447;

    // 0x140febaaa: sub rax, r9
    rax = v4447;

    // 0x140febab1: mov r14, rsi
    r14 = v4414;

    // 0x140febabb: mov r8, rdi
    r8 = v3079;

    // 0x140febac2: mov r9, rsi
    r9 = v4414;

    // 0x140febb00: mov rsi, r14
    rsi = v4576;

    // 0x140febb13: imul rax, r15
    rax = v4608;

    // 0x140febb4b: sub r8, rdi
    r8 = v4664;

    // 0x140febb5e: add rax, rdi
    rax = v4694;

    // 0x140febb6e: mov r9, rcx
    r9 = v4712;

    // 0x140febb7f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3278;

    // 0x140febb86: mov rdx, rdi
    rdx = v4728;

    // 0x140febb89: xor rdx, rax
    rdx = v4726;

    // 0x140febb90: mov rcx, rdx
    rcx = v4739;

    // 0x140febb97: mov r8, rdx
    r8 = v4739;

    // 0x140febba1: add r9, rsi
    r9 = v4720;

    // 0x140febbb2: mov r9, r8
    r9 = v4794;

    // 0x140febbbf: mov rsi, rdi
    rsi = v4728;

    // 0x140febbc2: mov r14, rdi
    r14 = v4728;

    // 0x140febbc5: xor rsi, rax
    rsi = v4800;

    // 0x140febbcc: mov rcx, rsi
    rcx = v4813;

    // 0x140febbd3: mov rdx, rsi
    rdx = v4813;

    // 0x140febbea: xor rdi, rsi
    rdi = v4849;

    // 0x140febbf1: mov rcx, rdi
    rcx = v4858;

    // 0x140febbf8: mov r8, rdi
    r8 = v4858;

    // 0x140febc53: mov rdi, r14
    rdi = v4804;

    // 0x140febc56: xor rdi, rsi
    rdi = v4973;

    // 0x140febc5d: mov rcx, rdi
    rcx = v4984;

    // 0x140febc64: mov r8, rdi
    r8 = v4984;

    // 0x140febca3: mov rdi, r14
    rdi = v4804;

    // 0x140febca6: xor rdi, rsi
    rdi = v5063;

    // 0x140febcad: mov rcx, rdi
    rcx = v5074;

    // 0x140febcb4: mov r8, rdi
    r8 = v5074;

    // 0x140febcff: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3224;

    // 0x140febd03: mov r8, rbx
    r8 = v5176;

    // 0x140febd06: xor r8, rdx
    r8 = t6;

    // 0x140febd09: imul r8, rdx
    r8 = t7;

    // 0x140febd0d: mov rcx, r8
    rcx = v5187;

    // 0x140febd10: shr rcx, 0x3c
    rcx = t8;

    // 0x140febd14: mov rdi, r8
    rdi = v5187;

    // 0x140febd17: shr rdi, 0x20
    rdi = t9;

    // 0x140febd1b: shr rdi, cl
    rdi = t10;

    // 0x140febd1e: xor rdi, r8
    rdi = t11;

    // 0x140febd21: imul rdi, rdx
    rdi = t12;

    // 0x140febd2f: mov r9, rbx
    r9 = v5176;

    // 0x140febd32: xor r9, r8
    r9 = t13;

    // 0x140febd35: imul r9, r8
    r9 = t14;

    // 0x140febd39: mov rcx, r9
    rcx = v5238;

    // 0x140febd3c: shr rcx, 0x3c
    rcx = t15;

    // 0x140febd40: mov rdx, r9
    rdx = v5238;

    // 0x140febd43: shr rdx, 0x20
    rdx = t16;

    // 0x140febd47: shr rdx, cl
    rdx = t17;

    // 0x140febd4a: xor rdx, r9
    rdx = t18;

    // 0x140febd4d: imul rdx, r8
    rdx = t19;

    // 0x140febd51: xor rdi, rdx
    rdi = t20;

    // 0x140febd5e: mov r9, rbx
    r9 = v5176;

    // 0x140febd61: xor r9, r8
    r9 = t21;

    // 0x140febd64: imul r9, r8
    r9 = t22;

    // 0x140febd68: mov rcx, r9
    rcx = v5296;

    // 0x140febd6b: shr rcx, 0x3c
    rcx = t23;

    // 0x140febd6f: mov r14, r9
    r14 = v5296;

    // 0x140febd72: shr r14, 0x20
    r14 = t24;

    // 0x140febd76: shr r14, cl
    r14 = t25;

    // 0x140febd83: xor rcx, rdi
    rcx = t26;

    // 0x140febd86: mov rdi, rcx
    rdi = v5327;

    // 0x140febd90: xor r14, r9
    r14 = t27;

    // 0x140febd93: imul r14, r8
    r14 = t28;

    // 0x140febd97: xor r14, rdx
    r14 = t29;

    // 0x140febda4: xor rcx, r14
    rcx = t30;

    // 0x140febda7: mov r8, rcx
    r8 = v5367;

    // 0x140febdee: sub rsi, rax
    rsi = v5466;

    // 0x140febdf1: imul rsi, rcx
    rsi = v5468;

    // 0x140febdf5: mov rcx, rdi
    rcx = v5334;

    // 0x140febdf8: or rcx, r8
    rcx = t31;

    // 0x140febdfb: sete dil
    rdi = t32;

    // 0x140febe09: mov r9, rbx
    r9 = v5176;

    // 0x140febe0c: xor r9, r8
    r9 = t33;

    // 0x140febe0f: imul r9, r8
    r9 = t34;

    // 0x140febe13: mov rcx, r9
    rcx = v5502;

    // 0x140febe16: shr rcx, 0x3c
    rcx = t35;

    // 0x140febe1a: mov r14, r9
    r14 = v5502;

    // 0x140febe1d: shr r14, 0x20
    r14 = t36;

    // 0x140febe21: shr r14, cl
    r14 = t37;

    // 0x140febe24: xor r14, r9
    r14 = t38;

    // 0x140febe27: imul r14, r8
    r14 = t39;

    // 0x140febe2b: and dil, r15b
    rdi = t40;

    // 0x140febe2e: xor r14, rdx
    r14 = t41;

    // 0x140febe3b: xor rcx, r14
    rcx = t42;

    // 0x140febe4b: sete r8b
    r8 = t43;

    // 0x140febe4f: movzx ecx, dil
    rcx = t44;

    // 0x140febe53: and r8d, ecx
    r8 = t45;

    // 0x140febe56: mov r10, r8
    r10 = v5585;

    // 0x140febe6a: mov r9, rbx
    r9 = v5176;

    // 0x140febe6d: xor r9, rdi
    r9 = t46;

    // 0x140febe70: imul r9, rdi
    r9 = t47;

    // 0x140febe74: mov rcx, r9
    rcx = v5616;

    // 0x140febe77: shr rcx, 0x3c
    rcx = t48;

    // 0x140febe7b: mov r8, r9
    r8 = v5616;

    // 0x140febe7e: shr r8, 0x20
    r8 = t49;

    // 0x140febe82: shr r8, cl
    r8 = t50;

    // 0x140febe85: xor r8, r9
    r8 = t51;

    // 0x140febe88: imul r8, rdi
    r8 = t52;

    // 0x140febe8c: xor r8, rdx
    r8 = t53;

    // 0x140febe96: add rsi, rax
    rsi = v5476;

    // 0x140febe99: mov rax, r8
    rax = v5656;

    // 0x140febe9c: sub rax, rsi
    rax = t54;

    // 0x140febea9: add r9, rax
    r9 = t55;

    // 0x140febeb6: mov rdi, r12
    rdi = v4339;

    // 0x140febeb9: xor rdi, rdx
    rdi = v5702;

    // 0x140febec0: mov rcx, rdi
    rcx = v5713;

    // 0x140febec7: mov rax, rdi
    rax = v5713;

    // 0x140febed1: imul r9, r10
    r9 = t56;

    // 0x140febed5: add r9, rsi
    r9 = t57;

    // 0x140febee9: mov rsi, r12
    rsi = v4339;

    // 0x140febeec: mov r8, r12
    r8 = v4339;

    // 0x140febeef: xor rsi, rdx
    rsi = v5765;

    // 0x140febef6: mov rcx, rsi
    rcx = v5778;

    // 0x140febefd: mov rdi, rsi
    rdi = v5778;

    // 0x140febf04: shr rdi, cl
    rdi = v5793;

    // 0x140febf0e: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2954;

    // 0x140febf25: sub rdx, r9
    rdx = t58;

    // 0x140febf28: mov r12, r9
    r12 = v5746;

    // 0x140febf36: mov r11, rdx
    r11 = v5854;

    // 0x140febf62: mov rsi, r8
    rsi = v5769;

    // 0x140febf65: xor rsi, rdx
    rsi = v5893;

    // 0x140febf6c: mov rcx, rsi
    rcx = v5904;

    // 0x140febf73: mov rdi, rsi
    rdi = v5904;

    // 0x140febfad: mov rsi, r8
    rsi = v5769;

    // 0x140febfb0: mov r9, r8
    r9 = v5769;

    // 0x140febfb3: xor rsi, rdx
    rsi = v5977;

    // 0x140febfba: mov rcx, rsi
    rcx = v5990;

    // 0x140febfc1: mov rdi, rsi
    rdi = v5990;

    // 0x140febfc8: shr rdi, cl
    rdi = v6005;

    // 0x140febfd5: mov r8, qword ptr [rbp - 0x20]
    r8 = v3326;

    // 0x140febfd9: mov bl, byte ptr [rbp - 0x88]
    rbx = t59;

    // 0x140fec014: sete r10b
    r10 = t60;

    // 0x140fec026: mov rsi, r9
    rsi = v5981;

    // 0x140fec029: xor rsi, rdx
    rsi = v6079;

    // 0x140fec030: mov rcx, rsi
    rcx = v6090;

    // 0x140fec037: mov rdi, rsi
    rdi = v6090;

    // 0x140fec04b: mov r8, qword ptr [rbp - 0x30]
    r8 = v3663;

    // 0x140fec065: mov rax, rdi
    rax = v6153;

    // 0x140fec06f: sub rax, r12
    rax = t61;

    // 0x140fec079: sub rax, r11
    rax = v6184;

    // 0x140fec086: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3172;

    // 0x140fec08d: mov rdi, r8
    rdi = v6213;

    // 0x140fec090: xor rdi, rsi
    rdi = v6211;

    // 0x140fec097: mov rcx, rdi
    rcx = v6224;

    // 0x140fec09e: mov rdx, rdi
    rdx = v6224;

    // 0x140fec0b2: add rbx, rax
    rbx = t62;

    // 0x140fec0c6: mov rdi, r8
    rdi = v6213;

    // 0x140fec0c9: xor rdi, rsi
    rdi = v6274;

    // 0x140fec0d0: mov rcx, rdi
    rcx = v6285;

    // 0x140fec0d7: mov rax, rdi
    rax = v6285;

    // 0x140fec0fd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2794;

    // 0x140fec101: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3324;

    // 0x140fec10f: add rsi, r12
    rsi = v5839;

    // 0x140fec11c: sub rdi, rsi
    rdi = t63;

    // 0x140fec13a: sete r10b
    r10 = t60;

    // 0x140fec14c: mov r11, r8
    r11 = v6213;

    // 0x140fec14f: mov r9, r8
    r9 = v6213;

    // 0x140fec152: xor r11, rdx
    r11 = v6434;

    // 0x140fec159: mov rcx, r11
    rcx = v6447;

    // 0x140fec160: mov r14, r11
    r14 = v6447;

    // 0x140fec174: mov r13, qword ptr [rbp - 0x60]
    r13 = v3837;

    // 0x140fec1ac: mov r11, r8
    r11 = v6213;

    // 0x140fec1af: xor r11, rdx
    r11 = v6545;

    // 0x140fec1b6: mov rcx, r11
    rcx = v6556;

    // 0x140fec1bd: mov r14, r11
    r14 = v6556;

    // 0x140fec1d1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3899;

    // 0x140fec1e1: mov edx, r10d
    rdx = t64;

    // 0x140fec1e4: and dl, r13b
    rdx = t65;

    // 0x140fec1e7: and dl, r15b
    rdx = t65;

    // 0x140fec207: mov r8, qword ptr [rbp - 0x68]
    r8 = v3973;

    // 0x140fec220: mov r8, qword ptr [rbp - 0x80]
    r8 = v4031;

    // 0x140fec241: xor r9, r11
    r9 = v6703;

    // 0x140fec248: mov rcx, r9
    rcx = v6712;

    // 0x140fec24f: mov r12, r9
    r12 = v6712;

    // 0x140fec263: mov r8, qword ptr [rbp - 0x58]
    r8 = v4113;

    // 0x140fec267: mov r14, qword ptr [rbp - 0x70]
    r14 = v4143;

    // 0x140fec279: sub r12, qword ptr [rbp - 0x120]
    r12 = t66;

    // 0x140fec280: sub r12, qword ptr [rbp - 0x128]
    r12 = v6776;

    // 0x140fec287: sub r12, rbx
    r12 = v6784;

    // 0x140fec28a: sub r12, rdi
    r12 = v6792;

    // 0x140fec297: add rax, r12
    rax = t67;

    // 0x140fec29a: add rsi, qword ptr [rbp - 0x118]
    rsi = t68;

    // 0x140fec2a1: add rsi, rdi
    rsi = v6818;

    // 0x140fec2ae: add rcx, rsi
    rcx = t69;

    // 0x140fec2bb: mov r12, rdx
    r12 = v6846;

    // 0x140fec2c2: add rcx, rax
    rcx = v6836;

    // 0x140fec2c9: mov r9, qword ptr [rbp - 0x48]
    r9 = v2794;

    // 0x140fec2d6: mov rdx, r13
    rdx = v6664;

    // 0x140fec2e6: mov r13, qword ptr [rbp - 0x18]
    r13 = v3094;

    // 0x140fec2ea: mov rcx, r13
    rcx = v6919;

    // 0x140fec2ed: and rcx, rdi
    rcx = t70;

    // 0x140fec2f0: add rcx, rcx
    rcx = t71;

    // 0x140fec2f3: lea rax, [rdi + r13]
    rax = t72;

    // 0x140fec2f7: mov rbx, r13
    rbx = v6919;

    // 0x140fec2fa: mov r8, rax
    r8 = v6938;

    // 0x140fec2fd: sub rax, rcx
    rax = t73;

    // 0x140fec30a: and r8, rcx
    r8 = t74;

    // 0x140fec30d: and rax, rcx
    rax = t75;

    // 0x140fec310: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3053;

    // 0x140fec317: sub r14, rdx
    r14 = t76;

    // 0x140fec31a: mov r10, qword ptr [rbp - 0x90]
    r10 = v5389;

    // 0x140fec321: mov rsi, r10
    rsi = v6978;

    // 0x140fec328: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5585;

    // 0x140fec32f: or r13, qword ptr [rbp - 0xb0]
    r13 = t77;

    // 0x140fec354: mov rcx, r9
    rcx = v7017;

    // 0x140fec357: mov r15, r9
    r15 = v7017;

    // 0x140fec361: sub rcx, rsi
    rcx = v7040;

    // 0x140fec364: imul rcx, r13
    rcx = t78;

    // 0x140fec36c: mov r11, rbx
    r11 = v6940;

    // 0x140fec36f: mov r9, rbx
    r9 = v6940;

    // 0x140fec372: shr r9, 0x26
    r9 = t79;

    // 0x140fec376: shr r11, 0x25
    r11 = t80;

    // 0x140fec37a: and r11d, 0x20ae8be
    r11 = t81;

    // 0x140fec386: seta bl
    rbx = t82;

    // 0x140fec389: or ebx, r11d
    rbx = t83;

    // 0x140fec38f: adc r9d, 0
    r9 = t84;

    // 0x140fec39d: mov r8, qword ptr [rbp - 0x78]
    r8 = v4311;

    // 0x140fec3a1: mov r11, qword ptr [rbp - 0x138]
    r11 = v4768;

    // 0x140fec3ac: sub r9d, ebx
    r9 = t85;

    // 0x140fec3af: add rdx, rsi
    rdx = v6910;

    // 0x140fec3b2: add r9d, 0x305745f
    r9 = t86;

    // 0x140fec3b9: shl r9, 0x26
    r9 = t87;

    // 0x140fec3bd: sub rax, rdx
    rax = t88;

    // 0x140fec3c0: add rax, r9
    rax = t89;

    // 0x140fec3c3: add rsi, rcx
    rsi = v7056;

    // 0x140fec3c6: sub r14, rsi
    r14 = t90;

    // 0x140fec3d6: add rdx, rcx
    rdx = t91;

    // 0x140fec3d9: sub rax, rcx
    rax = t92;

    // 0x140fec3dc: sub rsi, rcx
    rsi = t93;

    // 0x140fec3df: mov r8, qword ptr [rbp - 0x38]
    r8 = v5841;

    // 0x140fec3e7: add rdx, rax
    rdx = v7233;

    // 0x140fec3ea: mov rcx, r14
    rcx = v7213;

    // 0x140fec3ed: sub rcx, rax
    rcx = v7271;

    // 0x140fec3f0: sub rsi, rax
    rsi = v7249;

    // 0x140fec3f3: mov rax, rcx
    rax = v7273;

    // 0x140fec3f6: mov r9, qword ptr [rbp - 0x30]
    r9 = v6341;

    // 0x140fec3fe: add rdx, rax
    rdx = v7263;

    // 0x140fec401: sub rsi, rax
    rsi = v7281;

    // 0x140fec404: sub rcx, rax
    rcx = v7273;

    // 0x140fec40c: add rdx, rsi
    rdx = v7297;

    // 0x140fec40f: sub rcx, rsi
    rcx = v7313;

    // 0x140fec416: add rcx, rdx
    rcx = v7325;

    // 0x140fec42a: mov r14, qword ptr [rbp - 0x50]
    r14 = v3066;

    // 0x140fec42e: imul rdx, r14
    rdx = t94;

    // 0x140fec432: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3159;

    // 0x140fec436: sub rdx, rsi
    rdx = t95;

    // 0x140fec439: mov rax, r10
    rax = v6978;

    // 0x140fec440: mov rdi, r15
    rdi = v7027;

    // 0x140fec443: sub rdi, rsi
    rdi = t96;

    // 0x140fec446: lea r12, [rax + rsi]
    r12 = v7372;

    // 0x140fec44a: sub rdi, rax
    rdi = v7390;

    // 0x140fec44d: imul rdi, r13
    rdi = t97;

    // 0x140fec451: add rax, rdi
    rax = v7408;

    // 0x140fec454: sub rdx, rax
    rdx = t98;

    // 0x140fec457: sub r14, r12
    r14 = t99;

    // 0x140fec45a: sub r14, rdi
    r14 = t100;

    // 0x140fec465: sub rdx, r14
    rdx = v7420;

    // 0x140fec46c: lea r15, [r12 + rdi]
    r15 = t101;

    // 0x140fec478: add r15, rax
    r15 = v7471;

    // 0x140fec480: mov r10, qword ptr [rbp - 0x18]
    r10 = v3094;

    // 0x140fec484: mov esi, r10d
    rsi = t102;

    // 0x140fec487: and esi, ebx
    rsi = t103;

    // 0x140fec489: mov eax, r10d
    rax = t104;

    // 0x140fec48c: and eax, 0x692c645
    rax = t105;

    // 0x140fec491: add eax, eax
    rax = t106;

    // 0x140fec493: lea ecx, [r10 + 0x1692c645]
    rcx = t107;

    // 0x140fec49a: and ecx, ebx
    rcx = t108;

    // 0x140fec49c: neg eax
    rax = t109;

    // 0x140fec49e: lea r8d, [r10 + rax]
    r8 = t110;

    // 0x140fec4a2: add r8d, 0x1692c645
    r8 = t111;

    // 0x140fec4a9: and r8d, ebx
    r8 = t112;

    // 0x140fec4ac: mov r9, r10
    r9 = v7496;

    // 0x140fec4af: shr r9, 0x1d
    r9 = t113;

    // 0x140fec4b3: mov r11d, r9d
    r11 = t114;

    // 0x140fec4b6: and r11d, ebx
    r11 = t115;

    // 0x140fec4b9: mov r13, r10
    r13 = v7496;

    // 0x140fec4bc: shr r13, 0x1c
    r13 = t116;

    // 0x140fec4c0: and r13d, 0x8c66391
    r13 = t117;

    // 0x140fec4cc: seta al
    rax = t118;

    // 0x140fec4d1: adc r9d, 0x146331c8
    r9 = t119;

    // 0x140fec4d8: mov esi, r9d
    rsi = t119;

    // 0x140fec4db: sub esi, r13d
    rsi = t120;

    // 0x140fec4de: sub esi, eax
    rsi = t121;

    // 0x140fec4e0: mov ecx, esi
    rcx = t121;

    // 0x140fec4e2: shl rsi, 0x1d
    rsi = t122;

    // 0x140fec4e6: or r8, rsi
    r8 = t123;

    // 0x140fec4e9: and ecx, ebx
    rcx = t124;

    // 0x140fec4eb: and r9d, ebx
    r9 = t125;

    // 0x140fec4ee: mov rbx, r10
    rbx = v7496;

    // 0x140fec4f1: shr rbx, 0x3a
    rbx = t126;

    // 0x140fec4f5: shr r10, 0x39
    r10 = t127;

    // 0x140fec4f9: and r10b, 0x17
    r10 = t128;

    // 0x140fec4fd: add r13d, eax
    r13 = t129;

    // 0x140fec500: neg r13d
    r13 = t130;

    // 0x140fec50a: sete sil
    rsi = t131;

    // 0x140fec50e: and al, sil
    rax = t132;

    // 0x140fec514: seta cl
    rcx = t133;

    // 0x140fec517: or cl, al
    rcx = t134;

    // 0x140fec519: add cl, r10b
    rcx = t135;

    // 0x140fec51f: adc bl, 0
    rbx = t136;

    // 0x140fec52c: and rax, r8
    rax = t137;

    // 0x140fec52f: sub rax, r12
    rax = t138;

    // 0x140fec532: sub bl, cl
    rbx = t139;

    // 0x140fec534: add bl, 0xb
    rbx = t140;

    // 0x140fec537: movzx ecx, bl
    rcx = t141;

    // 0x140fec53a: shl rcx, 0x3a
    rcx = t142;

    // 0x140fec53e: add rax, rcx
    rax = t143;

    // 0x140fec541: sub rax, rdi
    rax = t144;

    // 0x140fec544: sub rax, r14
    rax = v7842;

    // 0x140fec547: sub rax, rdx
    rax = v7850;

    // 0x140fec54a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7436;

    // 0x140fec54e: sub rcx, qword ptr [rbp - 0x28]
    rcx = v7866;

    // 0x140fec552: mov r8, qword ptr [rbp - 0x20]
    r8 = v6394;

    // 0x140fec55a: add r15, rax
    r15 = v7486;

    // 0x140fec55d: sub rcx, rax
    rcx = v7868;

    // 0x140fec560: mov r9, qword ptr [rbp - 0x40]
    r9 = v6846;

    // 0x140fec568: add rcx, r15
    rcx = v7882;

    // 0x140fec57d: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3081;

    // 0x140fec584: mov rcx, rsi
    rcx = v7932;

    // 0x140fec587: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3897;

    // 0x140fec58e: sub rcx, rdi
    rcx = t145;

    // 0x140fec591: sub rcx, rax
    rcx = t146;

    // 0x140fec59e: add rdx, rcx
    rdx = t147;

    // 0x140fec5a1: mov cl, byte ptr [rbp - 1]
    rcx = t148;

    // 0x140fec5a4: or cl, byte ptr [rbp - 2]
    rcx = t149;

    // 0x140fec5b1: or r9, r8
    r9 = v7876;

    // 0x140fec5b8: or rbx, qword ptr [rbp - 0x30]
    rbx = v7986;

    // 0x140fec5bc: or rbx, r9
    rbx = v8011;

    // 0x140fec5bf: imul rbx, rdx
    rbx = v7956;

    // 0x140fec5d3: mov rdx, rcx
    rdx = v8039;

    // 0x140fec5da: mov r10, qword ptr [rbp - 0x130]
    r10 = v6664;

    // 0x140fec5e4: or eax, esi
    rax = t150;

    // 0x140fec5e6: lea ecx, [r10 + rsi]
    rcx = t151;

    // 0x140fec5ea: mov r11d, ecx
    r11 = t151;

    // 0x140fec5ed: sub ecx, eax
    rcx = t152;

    // 0x140fec5ef: add rbx, rdx
    rbx = t153;

    // 0x140fec5f7: mov r8d, esi
    r8 = t154;

    // 0x140fec5fa: and r8d, edx
    r8 = t155;

    // 0x140fec5fd: and r11d, edx
    r11 = t156;

    // 0x140fec600: and ecx, edx
    rcx = t157;

    // 0x140fec602: mov r9, r10
    r9 = v8060;

    // 0x140fec609: mov rax, rsi
    rax = v7932;

    // 0x140fec60c: shr rax, 0x1c
    rax = t158;

    // 0x140fec610: mov r15d, eax
    r15 = t159;

    // 0x140fec613: and r15d, edx
    r15 = t160;

    // 0x140fec616: lea r14d, [r9 + rax]
    r14 = t161;

    // 0x140fec61a: or eax, r9d
    rax = t162;

    // 0x140fec622: seta dil
    rdi = t163;

    // 0x140fec62c: seta r8b
    r8 = t164;

    // 0x140fec630: add r14d, edi
    r14 = t165;

    // 0x140fec633: mov r13d, r14d
    r13 = t165;

    // 0x140fec636: and r13d, edx
    r13 = t166;

    // 0x140fec639: sub r14d, eax
    r14 = t167;

    // 0x140fec63c: sub r14d, r8d
    r14 = t168;

    // 0x140fec63f: and edx, r14d
    rdx = t169;

    // 0x140fec642: shl r14, 0x1c
    r14 = t170;

    // 0x140fec646: or rcx, r14
    rcx = t171;

    // 0x140fec64d: shr rsi, 0x38
    rsi = t172;

    // 0x140fec654: or r12b, sil
    r12 = t173;

    // 0x140fec65a: seta r11b
    r11 = t174;

    // 0x140fec65e: add r9d, edi
    r9 = t175;

    // 0x140fec668: sete r9b
    r9 = t176;

    // 0x140fec66c: and dil, r9b
    rdi = t177;

    // 0x140fec66f: or dil, r11b
    rdi = t178;

    // 0x140fec675: seta dl
    rdx = t179;

    // 0x140fec678: add eax, r8d
    rax = t180;

    // 0x140fec67b: neg eax
    rax = t181;

    // 0x140fec682: sete al
    rax = t182;

    // 0x140fec685: mov r9, r10
    r9 = v8256;

    // 0x140fec688: add r9b, sil
    r9 = t183;

    // 0x140fec68b: add r9b, dil
    r9 = t184;

    // 0x140fec68e: and r8b, al
    r8 = t185;

    // 0x140fec691: or r8b, dl
    r8 = t186;

    // 0x140fec694: add r8b, r12b
    r8 = t187;

    // 0x140fec697: sub r9b, r8b
    r9 = t188;

    // 0x140fec6a4: and rdx, rcx
    rdx = t189;

    // 0x140fec6a7: movzx eax, r9b
    rax = t190;

    // 0x140fec6ab: shl rax, 0x38
    rax = t191;

    // 0x140fec6af: or rdx, rax
    rdx = t192;

    // 0x140fec6bc: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3120;

    // 0x140fec6c3: imul rax, r8
    rax = t193;

    // 0x140fec6c7: sub rax, rdx
    rax = t194;

    // 0x140fec6ca: mov rdi, rax
    rdi = v8441;

    // 0x140fec6cd: mov r14, qword ptr [rbp - 0x90]
    r14 = v5389;

    // 0x140fec6d8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7017;

    // 0x140fec6dc: sub rcx, rdx
    rcx = t195;

    // 0x140fec6df: add rdx, rdi
    rdx = v8426;

    // 0x140fec6e2: sub rcx, rdi
    rcx = v8459;

    // 0x140fec6e5: mov r9, qword ptr [rbp - 0x58]
    r9 = v6988;

    // 0x140fec6e9: imul rcx, r9
    rcx = t196;

    // 0x140fec6ed: add rdi, rcx
    rdi = v8485;

    // 0x140fec6f0: sub rax, rdi
    rax = t197;

    // 0x140fec6f3: sub r8, rdx
    r8 = t198;

    // 0x140fec700: mov r10, qword ptr [rbp - 0x48]
    r10 = v2794;

    // 0x140fec707: sub rdi, rdx
    rdi = t199;

    // 0x140fec70a: add rdx, rcx
    rdx = t200;

    // 0x140fec70d: sub r8, rcx
    r8 = t201;

    // 0x140fec710: sub rdi, rcx
    rdi = t202;

    // 0x140fec713: mov rcx, r8
    rcx = v8540;

    // 0x140fec716: mov r15, qword ptr [rbp - 0x38]
    r15 = v5841;

    // 0x140fec71e: sub rax, rcx
    rax = v8497;

    // 0x140fec721: mov r13, qword ptr [rbp - 0x30]
    r13 = v6341;

    // 0x140fec729: sub rdi, rcx
    rdi = v8548;

    // 0x140fec72c: add rcx, rax
    rcx = v8574;

    // 0x140fec72f: sub rdi, rax
    rdi = v8578;

    // 0x140fec73c: add rax, rdi
    rax = t203;

    // 0x140fec73f: add rdx, rcx
    rdx = v8532;

    // 0x140fec742: mov rsi, r8
    rsi = v8540;

    // 0x140fec745: sub rsi, rcx
    rsi = v8620;

    // 0x140fec74d: add rdx, rax
    rdx = v8612;

    // 0x140fec750: sub rsi, rax
    rsi = v8622;

    // 0x140fec758: add rsi, rdx
    rsi = v8634;

    // 0x140fec76c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3133;

    // 0x140fec777: mov rcx, r14
    rcx = v8451;

    // 0x140fec78c: add rdi, rax
    rdi = v8677;

    // 0x140fec7ab: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4576;

    // 0x140fec7b2: add rcx, r8
    rcx = v8713;

    // 0x140fec7b5: add rcx, rax
    rcx = v8715;

    // 0x140fec7b8: imul rcx, r9
    rcx = t204;

    // 0x140fec7bc: add rdi, rcx
    rdi = v8731;

    // 0x140fec7bf: sub rax, rcx
    rax = t205;

    // 0x140fec7e7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8039;

    // 0x140fec7f1: lea rcx, [rsi + r8]
    rcx = v8782;

    // 0x140fec7f5: add rcx, rax
    rcx = t206;

    // 0x140fec7f8: add r9, rax
    r9 = v8743;

    // 0x140fec7fb: add rdx, rax
    rdx = v8743;

    // 0x140fec802: add rdi, rcx
    rdi = v8735;

    // 0x140fec805: sub r9, rcx
    r9 = v8810;

    // 0x140fec808: sub rdx, rcx
    rdx = v8818;

    // 0x140fec80f: add rdi, r9
    rdi = v8830;

    // 0x140fec812: sub rdx, r9
    rdx = v8846;

    // 0x140fec815: mov r11, qword ptr [rbp - 0x78]
    r11 = v7993;

    // 0x140fec81d: add rdx, rdi
    rdx = v8858;

    // 0x140fec820: mov rax, qword ptr [rbp - 0x150]
    rax = v5953;

    // 0x140fec842: imul rdi, qword ptr [rbp - 0xf8]
    rdi = t207;

    // 0x140fec850: mov r12, qword ptr [rbp - 0x28]
    r12 = v7973;

    // 0x140fec859: or rcx, r11
    rcx = v8925;

    // 0x140fec85c: imul rdi, rcx
    rdi = v8908;

    // 0x140fec860: add rdi, qword ptr [rbp - 0x1b0]
    rdi = t208;

    // 0x140fec867: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5448;

    // 0x140fec86e: or rcx, r15
    rcx = v8951;

    // 0x140fec874: or r8d, dword ptr [rbp - 0xa8]
    r8 = t209;

    // 0x140fec882: or r9d, r8d
    r9 = t210;

    // 0x140fec885: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4954;

    // 0x140fec892: or esi, r9d
    rsi = t211;

    // 0x140fec895: and esi, eax
    rsi = t212;

    // 0x140fec897: or rsi, r11
    rsi = v8998;

    // 0x140fec8a4: imul rax, rsi
    rax = t213;

    // 0x140fec8b2: add r8, rax
    r8 = t214;

    // 0x140fec8bd: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3185;

    // 0x140fec8c4: sub r9, qword ptr [rbp - 0x70]
    r9 = t215;

    // 0x140fec8d2: add r10, r9
    r10 = t216;

    // 0x140fec8d5: mov rax, qword ptr [rbp - 0x160]
    rax = v5558;

    // 0x140fec8dc: or rax, qword ptr [rbp - 0x170]
    rax = t217;

    // 0x140fec8e3: mov r9b, byte ptr [rbp - 9]
    r9 = t218;

    // 0x140fec8e7: mov sil, byte ptr [rbp - 2]
    rsi = t219;

    // 0x140fec8eb: or sil, r9b
    rsi = t219;

    // 0x140fec8ee: or rax, qword ptr [rbp - 0x178]
    rax = t220;

    // 0x140fec8f5: mov rax, qword ptr [rbp - 0x140]
    rax = v2673;

    // 0x140fec8fc: mov r14, qword ptr [rbp - 0x68]
    r14 = v6870;

    // 0x140fec903: mov r14, qword ptr [rbp - 0xb8]
    r14 = v7345;

    // 0x140fec90e: mov r14, qword ptr [rbp - 0x50]
    r14 = v7904;

    // 0x140fec91a: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8654;

    // 0x140fec93d: mov rbx, rax
    rbx = v9079;

    // 0x140fec940: setne dl
    rdx = t221;

    // 0x140fec943: or dl, r9b
    rdx = t221;

    // 0x140fec946: and dl, sil
    rdx = t222;

    // 0x140fec949: mov rsi, r15
    rsi = v8558;

    // 0x140fec94c: or rsi, r13
    rsi = v8572;

    // 0x140fec94f: or rsi, r11
    rsi = v8874;

    // 0x140fec952: movzx edx, dl
    rdx = t223;

    // 0x140fec955: or rsi, rdx
    rsi = v9213;

    // 0x140fec958: imul rsi, r10
    rsi = t224;

    // 0x140fec95c: add rsi, qword ptr [rbp - 0x60]
    rsi = v9222;

    // 0x140fec967: and dl, r12b
    rdx = t225;

    // 0x140fec96a: and dl, byte ptr [rbp - 7]
    rdx = t226;

    // 0x140fec96d: and dl, byte ptr [rbp - 8]
    rdx = t226;

    // 0x140fec97c: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v3198;

    // 0x140fec995: add rdx, rdi
    rdx = v9282;

    // 0x140fec9b4: add rdi, rsi
    rdi = v9304;

    // 0x140fec9bb: add rdi, rdx
    rdi = v9294;

    // 0x140fec9c5: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v3211;

    // 0x140fec9cc: mov rax, rdx
    rax = v9345;

    // 0x140fec9cf: and rax, 0xffffffffffffff00
    rax = t227;

    // 0x140fec9d5: add rax, qword ptr [rbp - 0xf0]
    rax = v9349;

    // 0x140fec9dc: sub rdx, rax
    rdx = t228;

    // 0x140fec9df: or rcx, r13
    rcx = v8953;

    // 0x140fec9e2: or rcx, r11
    rcx = v9372;

    // 0x140fec9e5: mov r15, r11
    r15 = v8874;

    // 0x140fec9e8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5585;

    // 0x140fec9ef: or rcx, r10
    rcx = t229;

    // 0x140fec9f2: mov r14, qword ptr [rbp - 0x90]
    r14 = v5389;

    // 0x140fec9f9: or rcx, r14
    rcx = v9390;

    // 0x140fec9fc: imul rcx, rdx
    rcx = t230;

    // 0x140feca00: add rcx, rax
    rcx = t231;

    // 0x140feca0a: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3250;

    // 0x140feca22: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3237;

    // 0x140feca47: mov rax, qword ptr [rbp - 0x180]
    rax = v3823;

    // 0x140feca4e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2954;

    // 0x140feca58: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3324;

    // 0x140feca62: mov rdx, rax
    rdx = v9491;

    // 0x140feca79: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x140feca91: or eax, r10d
    rax = t45;

    // 0x140feca94: or eax, r8d
    rax = t232;

    // 0x140feca97: mov r9, r14
    r9 = v9397;

    // 0x140feca9a: or eax, r9d
    rax = t232;

    // 0x140feca9d: imul rdi, rax
    rdi = t233;

    // 0x140fecaa1: mul rcx
    rax = t234;
    rdx = t235;

    // 0x140fecaa4: add rdx, rdi
    rdx = t236;

    // 0x140fecaa7: add rax, qword ptr [rbp - 0x108]
    rax = t237;

    // 0x140fecaae: adc rdx, qword ptr [rbp - 0x110]
    rdx = t238;

    // 0x140fecacd: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3263;

    // 0x140fecad4: imul rax, r8
    rax = t239;

    // 0x140fecad8: mov r14, qword ptr [rbp - 0x80]
    r14 = v6681;

    // 0x140fecadc: sub rax, r14
    rax = t240;

    // 0x140fecadf: mov rdx, r9
    rdx = v9576;

    // 0x140fecaf3: add r14, rdx
    r14 = v9648;

    // 0x140fecb06: imul rcx, qword ptr [rbp - 0x58]
    rcx = t241;

    // 0x140fecb4a: mov rsi, r11
    rsi = v9758;

    // 0x140fecb50: add rdx, rcx
    rdx = v9699;

    // 0x140fecb53: sub rax, rdx
    rax = t242;

    // 0x140fecb60: imul rdx, r8
    rdx = t243;

    // 0x140fecb67: sub rsi, rcx
    rsi = t244;

    // 0x140fecb6a: mov r8, qword ptr [rbp - 0x38]
    r8 = v5841;

    // 0x140fecb72: sub rax, rsi
    rax = v9782;

    // 0x140fecb79: sub rdx, r14
    rdx = t245;

    // 0x140fecb7c: sub rdx, rcx
    rdx = t246;

    // 0x140fecb7f: sub rdx, rsi
    rdx = v9838;

    // 0x140fecb82: sub rdx, rax
    rdx = v9846;

    // 0x140fecb89: add rcx, r14
    rcx = t247;

    // 0x140fecb8c: add rcx, rsi
    rcx = v9866;

    // 0x140fecb8f: add rcx, rax
    rcx = v9874;

    // 0x140fecb92: add rcx, rdx
    rcx = v9882;

    // 0x140fecb9c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4902;

    // 0x140fecba3: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5656;

    // 0x140fecbaa: sub rcx, rdx
    rcx = t248;

    // 0x140fecbb7: add rax, rcx
    rax = t249;

    // 0x140fecbba: imul rax, r10
    rax = t250;

    // 0x140fecbbe: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6153;

    // 0x140fecbc8: sub rcx, rax
    rcx = t251;

    // 0x140fecbcb: mov rsi, rcx
    rsi = v9945;

    // 0x140fecbd8: add rcx, rsi
    rcx = t252;

    // 0x140fecbe2: add rdx, rax
    rdx = t253;

    // 0x140fecbef: add rsi, rdx
    rsi = t254;

    // 0x140fecbf6: add rsi, rcx
    rsi = v9983;

    // 0x140fecc03: mov rax, r9
    rax = v9576;

    // 0x140fecc1b: add rcx, rdx
    rcx = v10022;

    // 0x140fecc1e: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v10024;

    // 0x140fecc36: imul rsi, r10
    rsi = t255;

    // 0x140fecc3a: sub rdx, rsi
    rdx = t256;

    // 0x140fecc47: add rdi, rdx
    rdi = t257;

    // 0x140fecc5c: sub rdx, rdi
    rdx = v10058;

    // 0x140fecc5f: add r8, rdx
    r8 = t258;

    // 0x140fecc66: sub rdx, r8
    rdx = v10086;

    // 0x140fecc73: add r9, rdx
    r9 = t259;

    // 0x140fecc7b: sub rdx, r9
    rdx = v10106;

    // 0x140fecc88: add r10, rdx
    r10 = t260;

    // 0x140fecc90: add rax, qword ptr [rbp - 0x100]
    rax = v3107;

    // 0x140fecc9a: add rax, rsi
    rax = t261;

    // 0x140fecc9d: add rax, rdi
    rax = v10166;

    // 0x140fecca0: add rax, r8
    rax = v10174;

    // 0x140fecca3: add rax, r9
    rax = v10182;

    // 0x140fecca6: add rax, r10
    rax = v10190;

    // 0x140feccb3: add rcx, rax
    rcx = t262;

    // 0x140feccb6: add rcx, qword ptr [rbp - 0x68]
    rcx = t263;

    // 0x140feccba: mov r12, rbx
    r12 = v9177;

    // 0x140feccc4: pop rbp
    rbp = v2057;

    // 0x14042d32b: mov rsp, r12
    rsp = v10224;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9094;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9107;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8086;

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
    r9 = v9131;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8880;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8943;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9028;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9226;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9326;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9410;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t264;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9890;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042d33b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x1403db6be: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14192bb6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14192bb80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140feb4dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140feb50e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9def6d5bad02c365;

    // 0x140feb511: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x140feb521: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9def6d5bad02c366;

    // 0x140feb57f: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xf2640eb51b517efb;

    // 0x140feb582: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140feb593: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xf2640eb51b517efc;

    // 0x140feb59d: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2954;

    // 0x140feb5d5: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xdc1518bfe0397466;

    // 0x140feb5df: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x140feb5ea: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xc1;
    *(uint8_t*)0x7fff001fed1e = 0xc4;
    *(uint8_t*)0x7fff001fed1d = 0xa5;
    *(uint8_t*)0x7fff001fed1c = 0xc;
    *(uint8_t*)0x7fff001fed1b = 0x63;
    *(uint8_t*)0x7fff001fed1a = 0x86;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint64_t*)0x7fff001fed18 = v3040;

    // 0x140feb5f6: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t349;
    *(uint8_t*)0x7fff001fed7e = t350;
    *(uint8_t*)0x7fff001fed7d = t351;
    *(uint8_t*)0x7fff001fed7c = t352;
    *(uint8_t*)0x7fff001fed7b = t353;
    *(uint8_t*)0x7fff001fed7a = t354;
    *(uint8_t*)0x7fff001fed79 = t355;
    *(uint64_t*)0x7fff001fed78 = v3053;

    // 0x140feb602: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t356;
    *(uint8_t*)0x7fff001fede6 = t357;
    *(uint8_t*)0x7fff001fede5 = t358;
    *(uint8_t*)0x7fff001fede4 = t359;
    *(uint8_t*)0x7fff001fede3 = t360;
    *(uint8_t*)0x7fff001fede2 = t361;
    *(uint8_t*)0x7fff001fede1 = t362;
    *(uint64_t*)0x7fff001fede0 = v3066;

    // 0x140feb610: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t363;
    *(uint8_t*)0x7fff001fec96 = t364;
    *(uint8_t*)0x7fff001fec95 = t365;
    *(uint8_t*)0x7fff001fec94 = t366;
    *(uint8_t*)0x7fff001fec93 = t367;
    *(uint8_t*)0x7fff001fec92 = t368;
    *(uint8_t*)0x7fff001fec91 = t369;
    *(uint64_t*)0x7fff001fec90 = v3081;

    // 0x140feb61f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t370;
    *(uint8_t*)0x7fff001fee1e = t371;
    *(uint8_t*)0x7fff001fee1d = t372;
    *(uint8_t*)0x7fff001fee1c = t373;
    *(uint8_t*)0x7fff001fee1b = t374;
    *(uint8_t*)0x7fff001fee1a = t375;
    *(uint8_t*)0x7fff001fee19 = t376;
    *(uint64_t*)0x7fff001fee18 = v3094;

    // 0x140feb62b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3107;

    // 0x140feb63a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t377;
    *(uint8_t*)0x7fff001fed76 = t378;
    *(uint8_t*)0x7fff001fed75 = t379;
    *(uint8_t*)0x7fff001fed74 = t380;
    *(uint8_t*)0x7fff001fed73 = t381;
    *(uint8_t*)0x7fff001fed72 = t382;
    *(uint8_t*)0x7fff001fed71 = t383;
    *(uint64_t*)0x7fff001fed70 = v3120;

    // 0x140feb649: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3133;

    // 0x140feb658: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t384;
    *(uint8_t*)0x7fff001fed3e = t385;
    *(uint8_t*)0x7fff001fed3d = t386;
    *(uint8_t*)0x7fff001fed3c = t387;
    *(uint8_t*)0x7fff001fed3b = t388;
    *(uint8_t*)0x7fff001fed3a = t389;
    *(uint8_t*)0x7fff001fed39 = t390;
    *(uint64_t*)0x7fff001fed38 = v3146;

    // 0x140feb667: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t391;
    *(uint8_t*)0x7fff001fee0e = t392;
    *(uint8_t*)0x7fff001fee0d = t393;
    *(uint8_t*)0x7fff001fee0c = t394;
    *(uint8_t*)0x7fff001fee0b = t395;
    *(uint8_t*)0x7fff001fee0a = t396;
    *(uint8_t*)0x7fff001fee09 = t397;
    *(uint64_t*)0x7fff001fee08 = v3159;

    // 0x140feb673: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3172;

    // 0x140feb682: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = t398;
    *(uint8_t*)0x7fff001fec76 = t399;
    *(uint8_t*)0x7fff001fec75 = t400;
    *(uint8_t*)0x7fff001fec74 = t401;
    *(uint8_t*)0x7fff001fec73 = t402;
    *(uint8_t*)0x7fff001fec72 = t403;
    *(uint8_t*)0x7fff001fec71 = t404;
    *(uint64_t*)0x7fff001fec70 = v3185;

    // 0x140feb691: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3198;

    // 0x140feb6a0: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = t405;
    *(uint8_t*)0x7fff001fec66 = t406;
    *(uint8_t*)0x7fff001fec65 = t407;
    *(uint8_t*)0x7fff001fec64 = t408;
    *(uint8_t*)0x7fff001fec63 = t409;
    *(uint8_t*)0x7fff001fec62 = t410;
    *(uint8_t*)0x7fff001fec61 = t411;
    *(uint64_t*)0x7fff001fec60 = v3211;

    // 0x140feb6af: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t412;
    *(uint8_t*)0x7fff001fedfe = t413;
    *(uint8_t*)0x7fff001fedfd = t414;
    *(uint8_t*)0x7fff001fedfc = t415;
    *(uint8_t*)0x7fff001fedfb = t416;
    *(uint8_t*)0x7fff001fedfa = t417;
    *(uint8_t*)0x7fff001fedf9 = t418;
    *(uint64_t*)0x7fff001fedf8 = v3224;

    // 0x140feb6bb: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3237;

    // 0x140feb6ca: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3250;

    // 0x140feb6d9: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = t419;
    *(uint8_t*)0x7fff001fec4e = t420;
    *(uint8_t*)0x7fff001fec4d = t421;
    *(uint8_t*)0x7fff001fec4c = t422;
    *(uint8_t*)0x7fff001fec4b = t423;
    *(uint8_t*)0x7fff001fec4a = t424;
    *(uint8_t*)0x7fff001fec49 = t425;
    *(uint64_t*)0x7fff001fec48 = v3263;

    // 0x140feb708: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3326;

    // 0x140feb77e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3278;

    // 0x140feb823: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3663;

    // 0x140feb83c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t426;
    *(uint8_t*)0x7fff001fec86 = t427;
    *(uint8_t*)0x7fff001fec85 = t428;
    *(uint8_t*)0x7fff001fec84 = t429;
    *(uint8_t*)0x7fff001fec83 = t430;
    *(uint8_t*)0x7fff001fec82 = t431;
    *(uint8_t*)0x7fff001fec81 = t432;
    *(uint64_t*)0x7fff001fec80 = v3686;

    // 0x140feb863: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x95;
    *(uint8_t*)0x7fff001fec7e = 0x69;
    *(uint8_t*)0x7fff001fec7d = 0x14;
    *(uint8_t*)0x7fff001fec7c = 0xe4;
    *(uint8_t*)0x7fff001fec7b = 0x88;
    *(uint8_t*)0x7fff001fec7a = 0xce;
    *(uint8_t*)0x7fff001fec79 = 0x5a;
    *(uint64_t*)0x7fff001fec78 = v3729;

    // 0x140feb879: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0xa8;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xee;
    *(uint8_t*)0x7fff001fed2b = 0x3f;
    *(uint8_t*)0x7fff001fed2a = 0x37;
    *(uint8_t*)0x7fff001fed29 = 0xaa;
    *(uint64_t*)0x7fff001fed28 = v3756;

    // 0x140feb884: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3775;

    // 0x140feb8b8: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3837;

    // 0x140feb8e9: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3899;

    // 0x140feb92b: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3973;

    // 0x140feb956: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4031;

    // 0x140feb98a: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf0;
    *(uint64_t*)0x7fff001fecc8 = v3897;

    // 0x140feb994: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4113;

    // 0x140feb9b2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4143;

    // 0x140feba38: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3324;

    // 0x140feba42: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4311;

    // 0x140febadf: cmp rdx, r9
    *(bytes<0>*)<sym> = v4516;

    // 0x140febae8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140febaf5: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v4576;

    // 0x140febba4: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v4768;

    // 0x140febc10: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0xf6;
    *(uint8_t*)0x7fff001fec8e = 0x5d;
    *(uint8_t*)0x7fff001fec8d = 0x31;
    *(uint8_t*)0x7fff001fec8c = 0xcd;
    *(uint8_t*)0x7fff001fec8b = 0xa7;
    *(uint8_t*)0x7fff001fec8a = 0xb4;
    *(uint8_t*)0x7fff001fec89 = 0x52;
    *(uint64_t*)0x7fff001fec88 = v4902;

    // 0x140febc33: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf9828a27a521506c;

    // 0x140febc3a: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4954;

    // 0x140febc45: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140febc84: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa0de9c672f34f7c0;

    // 0x140febc8b: mov dword ptr [rbp - 0xd4], esi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x140febcdc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7b5746aa982dc1e2;

    // 0x140febce3: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140febcef: mov dword ptr [rbp - 0xcc], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140febd89: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t433;
    *(uint8_t*)0x7fff001fecbe = t434;
    *(uint8_t*)0x7fff001fecbd = t435;
    *(uint8_t*)0x7fff001fecbc = t436;
    *(uint8_t*)0x7fff001fecbb = t437;
    *(uint8_t*)0x7fff001fecba = t438;
    *(uint8_t*)0x7fff001fecb9 = t439;
    *(uint64_t*)0x7fff001fecb8 = v5327;

    // 0x140febdaa: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t440;
    *(uint8_t*)0x7fff001fecc6 = t441;
    *(uint8_t*)0x7fff001fecc5 = t442;
    *(uint8_t*)0x7fff001fecc4 = t443;
    *(uint8_t*)0x7fff001fecc3 = t444;
    *(uint8_t*)0x7fff001fecc2 = t445;
    *(uint8_t*)0x7fff001fecc1 = t446;
    *(uint64_t*)0x7fff001fecc0 = v5367;

    // 0x140febdb8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5389;

    // 0x140febdc9: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xa0;

    // 0x140febdcf: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xc5;
    *(uint8_t*)0x7fff001fedee = 0x7;
    *(uint8_t*)0x7fff001feded = 0x53;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0x9;
    *(uint8_t*)0x7fff001fedea = 0x44;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140febdd3: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3823;

    // 0x140febddd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5448;

    // 0x140febe3e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t447;
    *(uint8_t*)0x7fff001fecd6 = t448;
    *(uint8_t*)0x7fff001fecd5 = t449;
    *(uint8_t*)0x7fff001fecd4 = t450;
    *(uint8_t*)0x7fff001fecd3 = t451;
    *(uint8_t*)0x7fff001fecd2 = t452;
    *(uint8_t*)0x7fff001fecd1 = t453;
    *(uint64_t*)0x7fff001fecd0 = v5558;

    // 0x140febe4f: movzx ecx, dil
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x140febe53: and r8d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x140febe59: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t457;
    *(uint8_t*)0x7fff001fed8e = t458;
    *(uint8_t*)0x7fff001fed8d = t459;
    *(uint8_t*)0x7fff001fed8c = t460;
    *(uint8_t*)0x7fff001fed8b = t461;
    *(uint8_t*)0x7fff001fed8a = t462;
    *(uint8_t*)0x7fff001fed89 = t463;
    *(uint64_t*)0x7fff001fed88 = v5585;

    // 0x140febe8f: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t464;
    *(uint8_t*)0x7fff001fec9e = t465;
    *(uint8_t*)0x7fff001fec9d = t466;
    *(uint8_t*)0x7fff001fec9c = t467;
    *(uint8_t*)0x7fff001fec9b = t468;
    *(uint8_t*)0x7fff001fec9a = t469;
    *(uint8_t*)0x7fff001fec99 = t470;
    *(uint64_t*)0x7fff001fec98 = v5656;

    // 0x140febf2e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5841;

    // 0x140febf49: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xf5;
    *(uint8_t*)0x7fff001fecde = 0x28;
    *(uint8_t*)0x7fff001fecdd = 0xdc;
    *(uint8_t*)0x7fff001fecdc = 0x4b;
    *(uint8_t*)0x7fff001fecdb = 0xbb;
    *(uint8_t*)0x7fff001fecda = 0xd8;
    *(uint8_t*)0x7fff001fecd9 = 0x47;
    *(uint64_t*)0x7fff001fecd8 = v5869;

    // 0x140febf54: mov byte ptr [rbp - 6], r13b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140febf94: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0xe6;
    *(uint8_t*)0x7fff001fece5 = 0x22;
    *(uint8_t*)0x7fff001fece4 = 0x5e;
    *(uint8_t*)0x7fff001fece3 = 0x58;
    *(uint8_t*)0x7fff001fece2 = 0x11;
    *(uint8_t*)0x7fff001fece1 = 0x59;
    *(uint64_t*)0x7fff001fece0 = v5953;

    // 0x140febf9f: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140febffa: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x3b;
    *(uint8_t*)0x7fff001fecee = 0xa4;
    *(uint8_t*)0x7fff001feced = 0xce;
    *(uint8_t*)0x7fff001fecec = 0xe2;
    *(uint8_t*)0x7fff001feceb = 0x95;
    *(uint8_t*)0x7fff001fecea = 0xec;
    *(uint8_t*)0x7fff001fece9 = 0x8b;
    *(uint64_t*)0x7fff001fece8 = v6049;

    // 0x140fec018: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140fec05e: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x5d;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0xc;
    *(uint8_t*)0x7fff001fedac = 0x32;
    *(uint8_t*)0x7fff001fedab = 0x92;
    *(uint8_t*)0x7fff001fedaa = 0xc;
    *(uint8_t*)0x7fff001feda9 = 0x7d;
    *(uint64_t*)0x7fff001feda8 = v6153;

    // 0x140fec068: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t471;
    *(uint8_t*)0x7fff001fed16 = t472;
    *(uint8_t*)0x7fff001fed15 = t473;
    *(uint8_t*)0x7fff001fed14 = t474;
    *(uint8_t*)0x7fff001fed13 = t475;
    *(uint8_t*)0x7fff001fed12 = t476;
    *(uint8_t*)0x7fff001fed11 = t477;
    *(uint64_t*)0x7fff001fed10 = v5839;

    // 0x140fec072: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5858;

    // 0x140fec0f5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6341;

    // 0x140fec122: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6394;

    // 0x140fec137: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe6fa362e6c56a800;

    // 0x140fec13e: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140fec193: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x81dc66b1b4abd64f;

    // 0x140fec19c: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140fec1d5: movups xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x1fa8ffee3f37aae4;

    // 0x140fec1e1: mov edx, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x140fec1fa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa87da9ab4cffe9f3;

    // 0x140fec20f: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x1f;
    *(uint8_t*)0x7fff001fed06 = 0xa8;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xee;
    *(uint8_t*)0x7fff001fed03 = 0x3f;
    *(uint8_t*)0x7fff001fed02 = 0x37;
    *(uint8_t*)0x7fff001fed01 = 0xaa;
    *(uint64_t*)0x7fff001fed00 = v6664;

    // 0x140fec228: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x1f;
    *(uint8_t*)0x7fff001fedb6 = 0xa8;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xee;
    *(uint8_t*)0x7fff001fedb3 = 0x3f;
    *(uint8_t*)0x7fff001fedb2 = 0x37;
    *(uint8_t*)0x7fff001fedb1 = 0xaa;
    *(uint64_t*)0x7fff001fedb0 = v6681;

    // 0x140fec230: mov dword ptr [rbp - 0xc4], r10d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140fec26b: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001fec37 = 0x13;
    *(uint8_t*)0x7fff001fec36 = 0x47;
    *(uint8_t*)0x7fff001fec35 = 0xc1;
    *(uint8_t*)0x7fff001fec34 = 0x7f;
    *(uint8_t*)0x7fff001fec33 = 0xd1;
    *(uint8_t*)0x7fff001fec32 = 0x48;
    *(uint8_t*)0x7fff001fec31 = 0x2f;
    *(uint64_t*)0x7fff001fec30 = v6745;

    // 0x140fec2be: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6846;

    // 0x140fec2c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v6870;

    // 0x140fec343: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x67;
    *(uint8_t*)0x7fff001fedc6 = 0x79;
    *(uint8_t*)0x7fff001fedc5 = 0x43;
    *(uint8_t*)0x7fff001fedc4 = 0xe3;
    *(uint8_t*)0x7fff001fedc3 = 0x1a;
    *(uint8_t*)0x7fff001fedc2 = 0x56;
    *(uint8_t*)0x7fff001fedc1 = 0x72;
    *(uint64_t*)0x7fff001fedc0 = v6997;

    // 0x140fec35a: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7017;

    // 0x140fec368: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t486;
    *(uint8_t*)0x7fff001fedde = t487;
    *(uint8_t*)0x7fff001feddd = t488;
    *(uint8_t*)0x7fff001feddc = t489;
    *(uint8_t*)0x7fff001feddb = t490;
    *(uint8_t*)0x7fff001fedda = t491;
    *(uint8_t*)0x7fff001fedd9 = t492;
    *(uint64_t*)0x7fff001fedd8 = v6988;

    // 0x140fec37a: and r11d, 0x20ae8be
    *(bytes<0>*)<sym> = t493;

    // 0x140fec383: cmp rax, r8
    *(bytes<0>*)<sym> = t494;

    // 0x140fec389: or ebx, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x140fec38c: cmp r8, rdi
    *(bytes<0>*)<sym> = t496;

    // 0x140fec38f: adc r9d, 0
    *(bytes<0>*)<sym> = t497;

    // 0x140fec3a8: mov qword ptr [rdi + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v7143;

    // 0x140fec3ac: sub r9d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x140fec3b2: add r9d, 0x305745f
    *(bytes<0>*)<sym> = t499;

    // 0x140fec419: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t500;
    *(uint8_t*)0x7fff001fed7e = t501;
    *(uint8_t*)0x7fff001fed7d = t502;
    *(uint8_t*)0x7fff001fed7c = t503;
    *(uint8_t*)0x7fff001fed7b = t504;
    *(uint8_t*)0x7fff001fed7a = t505;
    *(uint8_t*)0x7fff001fed79 = t506;
    *(uint64_t*)0x7fff001fed78 = v7345;

    // 0x140fec45d: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t507;
    *(uint8_t*)0x7fff001fede6 = t508;
    *(uint8_t*)0x7fff001fede5 = t509;
    *(uint8_t*)0x7fff001fede4 = t510;
    *(uint8_t*)0x7fff001fede3 = t511;
    *(uint8_t*)0x7fff001fede2 = t512;
    *(uint8_t*)0x7fff001fede1 = t513;
    *(uint64_t*)0x7fff001fede0 = v7436;

    // 0x140fec474: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7473;

    // 0x140fec484: mov esi, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x140fec487: and esi, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x140fec489: mov eax, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x140fec48c: and eax, 0x692c645
    *(bytes<0>*)<sym> = t516;

    // 0x140fec491: add eax, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140fec493: lea ecx, [r10 + 0x1692c645]
    *(bytes<0>*)<sym> = t518;

    // 0x140fec49a: and ecx, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x140fec49c: neg eax
    *(bytes<0>*)<sym> = t520;

    // 0x140fec49e: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t521;

    // 0x140fec4a2: add r8d, 0x1692c645
    *(bytes<0>*)<sym> = t522;

    // 0x140fec4a9: and r8d, ebx
    *(bytes<0>*)<sym> = t523;

    // 0x140fec4b3: mov r11d, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x140fec4b6: and r11d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x140fec4c0: and r13d, 0x8c66391
    *(bytes<0>*)<sym> = t526;

    // 0x140fec4c9: cmp r8d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x140fec4cf: cmp ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x140fec4d1: adc r9d, 0x146331c8
    *(bytes<0>*)<sym> = t529;

    // 0x140fec4db: sub esi, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x140fec4de: sub esi, eax
    *(bytes<0>*)<sym> = t531;

    // 0x140fec4e9: and ecx, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x140fec4eb: and r9d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x140fec4fd: add r13d, eax
    *(bytes<0>*)<sym> = t534;

    // 0x140fec500: neg r13d
    *(bytes<0>*)<sym> = t535;

    // 0x140fec503: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t536;

    // 0x140fec511: cmp ecx, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x140fec51c: cmp r9d, r11d
    *(bytes<0>*)<sym> = t538;

    // 0x140fec537: movzx ecx, bl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x140fec56b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t541;
    *(uint8_t*)0x7fff001fede6 = t542;
    *(uint8_t*)0x7fff001fede5 = t543;
    *(uint8_t*)0x7fff001fede4 = t544;
    *(uint8_t*)0x7fff001fede3 = t545;
    *(uint8_t*)0x7fff001fede2 = t546;
    *(uint8_t*)0x7fff001fede1 = t547;
    *(uint64_t*)0x7fff001fede0 = v7904;

    // 0x140fec5aa: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7973;

    // 0x140fec5b4: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7993;

    // 0x140fec5d6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8039;

    // 0x140fec5e4: or eax, esi
    *(bytes<0>*)<sym> = t548;

    // 0x140fec5e6: lea ecx, [r10 + rsi]
    *(bytes<0>*)<sym> = t549;

    // 0x140fec5ed: sub ecx, eax
    *(bytes<0>*)<sym> = t550;

    // 0x140fec5f7: mov r8d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x140fec5fa: and r8d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x140fec5fd: and r11d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x140fec600: and ecx, edx
    *(bytes<0>*)<sym> = t554;

    // 0x140fec610: mov r15d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x140fec613: and r15d, edx
    *(bytes<0>*)<sym> = t556;

    // 0x140fec616: lea r14d, [r9 + rax]
    *(bytes<0>*)<sym> = t557;

    // 0x140fec61a: or eax, r9d
    *(bytes<0>*)<sym> = t558;

    // 0x140fec61f: cmp r8d, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x140fec629: cmp ecx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x140fec630: add r14d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x140fec636: and r13d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x140fec639: sub r14d, eax
    *(bytes<0>*)<sym> = t563;

    // 0x140fec63c: sub r14d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x140fec63f: and edx, r14d
    *(bytes<0>*)<sym> = t565;

    // 0x140fec657: cmp r15d, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x140fec65e: add r9d, edi
    *(bytes<0>*)<sym> = t567;

    // 0x140fec661: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t568;

    // 0x140fec672: cmp edx, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x140fec678: add eax, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x140fec67b: neg eax
    *(bytes<0>*)<sym> = t571;

    // 0x140fec67d: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t572;

    // 0x140fec6a7: movzx eax, r9b
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x140fec75b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t575;
    *(uint8_t*)0x7fff001fed76 = t576;
    *(uint8_t*)0x7fff001fed75 = t577;
    *(uint8_t*)0x7fff001fed74 = t578;
    *(uint8_t*)0x7fff001fed73 = t579;
    *(uint8_t*)0x7fff001fed72 = t580;
    *(uint8_t*)0x7fff001fed71 = t581;
    *(uint64_t*)0x7fff001fed70 = v8654;

    // 0x140fec7ed: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4e;
    *(uint64_t*)0x7fff001fee18 = v8782;

    // 0x140fec874: or r8d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t582;

    // 0x140fec882: or r9d, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x140fec892: or esi, r9d
    *(bytes<0>*)<sym> = t584;

    // 0x140fec895: and esi, eax
    *(bytes<0>*)<sym> = t585;

    // 0x140fec900: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t586;
    *(uint8_t*)0x7fff001fee46 = t587;
    *(uint8_t*)0x7fff001fee45 = t588;
    *(uint8_t*)0x7fff001fee44 = t589;
    *(uint8_t*)0x7fff001fee43 = t590;
    *(uint8_t*)0x7fff001fee42 = t591;
    *(uint8_t*)0x7fff001fee41 = t592;
    *(uint64_t*)0x7fff001fee40 = v9081;

    // 0x140fec90a: mov qword ptr [rax + 8], r14
    *(uint8_t*)0x7fff001fee4f = t593;
    *(uint8_t*)0x7fff001fee4e = t594;
    *(uint8_t*)0x7fff001fee4d = t595;
    *(uint8_t*)0x7fff001fee4c = t596;
    *(uint8_t*)0x7fff001fee4b = t597;
    *(uint8_t*)0x7fff001fee4a = t598;
    *(uint8_t*)0x7fff001fee49 = t599;
    *(uint64_t*)0x7fff001fee48 = v9094;

    // 0x140fec912: mov qword ptr [rax + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t600;
    *(uint8_t*)0x7fff001fee76 = t601;
    *(uint8_t*)0x7fff001fee75 = t602;
    *(uint8_t*)0x7fff001fee74 = t603;
    *(uint8_t*)0x7fff001fee73 = t604;
    *(uint8_t*)0x7fff001fee72 = t605;
    *(uint8_t*)0x7fff001fee71 = t606;
    *(uint64_t*)0x7fff001fee70 = v9107;

    // 0x140fec916: mov qword ptr [rax + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t607;
    *(uint8_t*)0x7fff001fee96 = t608;
    *(uint8_t*)0x7fff001fee95 = t609;
    *(uint8_t*)0x7fff001fee94 = t610;
    *(uint8_t*)0x7fff001fee93 = t611;
    *(uint8_t*)0x7fff001fee92 = t612;
    *(uint8_t*)0x7fff001fee91 = t613;
    *(uint64_t*)0x7fff001fee90 = v8086;

    // 0x140fec921: mov qword ptr [rax + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t614;
    *(uint8_t*)0x7fff001fef2e = t615;
    *(uint8_t*)0x7fff001fef2d = t616;
    *(uint8_t*)0x7fff001fef2c = t617;
    *(uint8_t*)0x7fff001fef2b = t618;
    *(uint8_t*)0x7fff001fef2a = t619;
    *(uint8_t*)0x7fff001fef29 = t620;
    *(uint64_t*)0x7fff001fef28 = v9131;

    // 0x140fec928: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v8880;

    // 0x140fec92f: mov qword ptr [rax + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t628;
    *(uint8_t*)0x7fff001fef3e = t629;
    *(uint8_t*)0x7fff001fef3d = t630;
    *(uint8_t*)0x7fff001fef3c = t631;
    *(uint8_t*)0x7fff001fef3b = t632;
    *(uint8_t*)0x7fff001fef3a = t633;
    *(uint8_t*)0x7fff001fef39 = t634;
    *(uint64_t*)0x7fff001fef38 = v8943;

    // 0x140fec936: mov qword ptr [rax + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9028;

    // 0x140fec952: movzx edx, dl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x140fec960: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t637;
    *(uint8_t*)0x7fff001fef66 = t638;
    *(uint8_t*)0x7fff001fef65 = t639;
    *(uint8_t*)0x7fff001fef64 = t640;
    *(uint8_t*)0x7fff001fef63 = t641;
    *(uint8_t*)0x7fff001fef62 = t642;
    *(uint8_t*)0x7fff001fef61 = t643;
    *(uint64_t*)0x7fff001fef60 = v9226;

    // 0x140fec9be: mov qword ptr [rbx + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9326;

    // 0x140feca03: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t644;
    *(uint8_t*)0x7fff001fef96 = t645;
    *(uint8_t*)0x7fff001fef95 = t646;
    *(uint8_t*)0x7fff001fef94 = t647;
    *(uint8_t*)0x7fff001fef93 = t648;
    *(uint8_t*)0x7fff001fef92 = t649;
    *(uint8_t*)0x7fff001fef91 = t650;
    *(uint64_t*)0x7fff001fef90 = v9410;

    // 0x140feca94: or eax, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x140fecab5: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t652;
    *(uint8_t*)0x7fff001fefae = t653;
    *(uint8_t*)0x7fff001fefad = t654;
    *(uint8_t*)0x7fff001fefac = t655;
    *(uint8_t*)0x7fff001fefab = t656;
    *(uint8_t*)0x7fff001fefaa = t657;
    *(uint8_t*)0x7fff001fefa9 = t658;
    *(uint64_t*)0x7fff001fefa8 = v9610;

    // 0x140fecabc: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t659;
    *(uint8_t*)0x7fff001fefa6 = t660;
    *(uint8_t*)0x7fff001fefa5 = t661;
    *(uint8_t*)0x7fff001fefa4 = t662;
    *(uint8_t*)0x7fff001fefa3 = t663;
    *(uint8_t*)0x7fff001fefa2 = t664;
    *(uint8_t*)0x7fff001fefa1 = t665;
    *(uint64_t*)0x7fff001fefa0 = v9602;

    // 0x140fecb95: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t666;
    *(uint8_t*)0x7fff001fefb6 = t667;
    *(uint8_t*)0x7fff001fefb5 = t668;
    *(uint8_t*)0x7fff001fefb4 = t669;
    *(uint8_t*)0x7fff001fefb3 = t670;
    *(uint8_t*)0x7fff001fefb2 = t671;
    *(uint8_t*)0x7fff001fefb1 = t672;
    *(uint64_t*)0x7fff001fefb0 = v9890;

    // 0x140fecc0a: mov qword ptr [rbx + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v9995;

    // 0x14042d32e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14042d333;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t680;

    // 0x14042d33b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd3;
    *(uint64_t*)0x7fff001feff8 = 0x14042d33f;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t681;
    *(uint8_t*)0x600000000400 = t681;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t682;
    *(uint8_t*)0x600000000400 = t682;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t683;
    *(uint8_t*)0x600000000400 = t683;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t684;
    *(uint8_t*)0x600000000400 = t684;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t685;
    *(uint8_t*)0x600000000400 = t685;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t686;
    *(uint8_t*)0x600000000400 = t686;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t687;
    *(uint8_t*)0x600000000400 = t687;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t688;
    *(uint8_t*)0x600000000400 = t688;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t689;
    *(uint8_t*)0x600000000400 = t689;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t690;
    *(uint8_t*)0x600000000400 = t690;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t691;
    *(uint8_t*)0x600000000400 = t691;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t692;
    *(uint8_t*)0x600000000400 = t692;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t693;
    *(uint8_t*)0x600000000400 = t693;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t694;
    *(uint8_t*)0x600000000400 = t694;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t695;
    *(uint8_t*)0x600000000400 = t695;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t696;
    *(uint8_t*)0x600000000400 = t696;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t697;
    *(uint8_t*)0x600000000400 = t697;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t698;
    *(uint8_t*)0x600000000400 = t698;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t699;
    *(uint8_t*)0x600000000400 = t699;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t700;
    *(uint8_t*)0x600000000400 = t700;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t701;
    *(uint8_t*)0x600000000400 = t701;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t702;
    *(uint8_t*)0x600000000400 = t702;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t703;
    *(uint8_t*)0x600000000400 = t703;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t704;
    *(uint8_t*)0x600000000400 = t704;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t705;
    *(uint8_t*)0x600000000400 = t705;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t706;
    *(uint8_t*)0x600000000400 = t706;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t707;
    *(uint8_t*)0x600000000400 = t707;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t708;
    *(uint8_t*)0x600000000400 = t708;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t709;
    *(uint8_t*)0x600000000400 = t709;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t710;
    *(uint8_t*)0x600000000400 = t710;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t711;
    *(uint8_t*)0x600000000400 = t711;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t712;
    *(uint8_t*)0x600000000400 = t712;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t713;
    *(uint8_t*)0x600000000400 = t713;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t714;
    *(uint8_t*)0x600000000400 = t714;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t715;
    *(uint8_t*)0x600000000400 = t715;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t716;
    *(uint8_t*)0x600000000400 = t716;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t717;
    *(uint8_t*)0x600000000400 = t717;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t718;
    *(uint8_t*)0x600000000400 = t718;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t719;
    *(uint8_t*)0x600000000400 = t719;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t720;
    *(uint8_t*)0x600000000400 = t720;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t721;
    *(uint8_t*)0x600000000400 = t721;
```
