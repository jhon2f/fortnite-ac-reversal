# Devirtualized pseudocode — chain driver_140443b39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443b39` |
| seed | `0xcf8f38d1806829b9` |
| insns_emulated | `3774` |
| expected_insns | `1112` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25704` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1426 |
| raw mem_writes | 5914 |
| stmts after lifting | 3082 |
| constant-only writes before fold | 1692 |
| constant-only writes after fold  | 1692 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1034 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25706
```

## CSE common sub-expressions

```
    t1 = (v2994 ^ v2055)
    t2 = zext<?>(v3098)
    t3 = (v3962 ^ v3960)
    t4 = (v3964 * v3960)
    t5 = (v3975 >> 0x3c)
    t6 = (v3984 >> 0x20)
    t7 = (v3986 >> (zext<64>(extract<7:0>(v3977)) & 0x3f))
    t8 = (v3993 ^ v3971)
    t9 = (v4000 * v3960)
   t10 = (v4013 ^ v4011)
   t11 = (v4015 * v4011)
   t12 = (v4026 >> 0x3c)
   t13 = (v4035 >> 0x20)
   t14 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t15 = (v4044 ^ v4022)
   t16 = (v4051 * v4011)
   t17 = (v4058 ^ v4007)
   t18 = concat(0x0, ((v4086 == 1) ? 0x1 : 0x0))
   t19 = (v4096 ^ v4094)
   t20 = (v4109 * v4094)
   t21 = (v4120 >> 0x3c)
   t22 = (v4129 >> 0x20)
   t23 = (v4131 >> (zext<64>(extract<7:0>(v4122)) & 0x3f))
   t24 = (v4138 ^ v4116)
   t25 = (v4145 * v4094)
   t26 = (v4152 ^ v4007)
   t27 = concat(0x0, ((v4171 == 1) ? 0x1 : 0x0))
   t28 = (v3099 ^ v4179)
   t29 = (v4181 * v4179)
   t30 = (v4192 >> 0x3c)
   t31 = (v4201 >> 0x20)
   t32 = (v4203 >> (zext<64>(extract<7:0>(v4194)) & 0x3f))
   t33 = (v4210 ^ v4188)
   t34 = (v4217 * v4179)
   t35 = (v4224 ^ v4007)
   t36 = zext<?>(v4235)
   t37 = concat(extract<63:8>(v4236), (((v4171 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, ((v4253 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4275)
   t40 = zext<?>(v4278)
   t41 = zext<?>(v4286)
   t42 = (v4568 | v3834)
   t43 = (v4593 * v4595)
   t44 = (v4721 - v4597)
   t45 = (v4741 + v4597)
   t46 = (v4803 * v4586)
   t47 = (v4811 - v4805)
   t48 = (v4827 + v4805)
   t49 = (v4887 * v4586)
   t50 = (v4893 - v4889)
   t51 = (v4909 + v4889)
   t52 = (v4967 * v4586)
   t53 = (v4969 - v4977)
   t54 = (v4989 + v4977)
   t55 = (v4586 * v5049)
   t56 = (v5092 - v5084)
   t57 = (v5108 + v5084)
   t58 = (v5449 | v3827)
   t59 = (v5460 * v5458)
   t60 = (v5732 * v5462)
   t61 = (v5664 + v5734)
   t62 = (v5769 + v5761)
   t63 = (v5796 + v5458)
   t64 = (v5721 + v5761)
   t65 = (v5853 + v5845)
   t66 = (v5761 + v6266)
   t67 = (v6318 + v6310)
   t68 = (v5475 + v3020)
   t69 = (v6368 + v6360)
   t70 = (v6421 | v4568)
   t71 = (v6508 * v6500)
   t72 = (v6521 - v6510)
   t73 = (v6500 - v6510)
   t74 = (v7018 - v6998)
   t75 = (v7028 * v7032)
   t76 = (v7034 + v6998)
   t77 = (v7062 - v7034)
   t78 = (v7080 - v7034)
   t79 = (v7410 - v7403)
   t80 = (v7420 * v7032)
   t81 = (v7426 - v7403)
   t82 = (v7403 + v7422)
   t83 = (v7428 - v7422)
   t84 = (v7412 - v7422)
   t85 = concat(0x0, (((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)))
   t86 = concat(0x0, ((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)))
   t87 = zext<?>(v7558)
   t88 = concat(0x0, (((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)) & 0x1))
   t89 = concat(extract<63:8>(v7568), (extract<7:0>((v7534 + v7551)) - (((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)) & 0x1)))
   t90 = concat(extract<63:8>(v7578), (extract<7:0>((v7534 + v7551)) & 0x1f))
   t91 = concat(extract<63:8>(v7559), (((~(v7589) & ~(v7593)) == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v7568), ((extract<7:0>((v7534 + v7551)) - (((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)) & 0x1)) & 0x1f))
   t93 = concat(extract<63:8>(v7578), (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v7559), ((((~(v7589) & ~(v7593)) == 1) ? 0x1 : 0x0) - (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0)))
   t95 = concat(extract<63:8>(v7559), (((((~(v7589) & ~(v7593)) == 1) ? 0x1 : 0x0) - (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0)) << 0x5))
   t96 = concat(extract<63:8>(v7559), ((((((~(v7589) & ~(v7593)) == 1) ? 0x1 : 0x0) - (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0)) << 0x5) | ((extract<7:0>((v7534 + v7551)) - (((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)) & 0x1)) & 0x1f)))
   t97 = zext<?>(v7752)
   t98 = (v7764 * v7762)
   t99 = (v7782 * v7790)
  t100 = (v7796 - v7792)
  t101 = (v7496 + v7792)
  t102 = -(v7818)
  t103 = (v7847 + v7770)
  t104 = -(v7792)
  t105 = (v7887 * v7790)
  t106 = (v7901 + v7897)
  t107 = (v7968 * v7949)
  t108 = -(v7970)
  t109 = (v7895 * v7998)
  t110 = (v8012 + v8004)
  t111 = (v7998 + v8026)
  t112 = (v8065 + v8057)
  t113 = (v8140 + v8138)
  t114 = (v8181 - v7970)
  t115 = (v8331 + v8323)
  t116 = (v8000 + v3072)
  t117 = (v8385 + v6393)
  t118 = (v8401 + v8393)
  t119 = (v8545 ^ v8543)
  t120 = (v8547 * v8543)
  t121 = (v8558 >> 0x3c)
  t122 = (v8567 >> 0x20)
  t123 = (v8569 >> (zext<64>(extract<7:0>(v8560)) & 0x3f))
  t124 = (v8585 ^ v8583)
  t125 = (v8587 * v8583)
  t126 = (v8598 >> 0x3c)
  t127 = (v8607 >> 0x20)
  t128 = (v8609 >> (zext<64>(extract<7:0>(v8600)) & 0x3f))
  t129 = (v8576 ^ v8554)
  t130 = (v8623 * v8543)
  t131 = (v8616 ^ v8594)
  t132 = (v8634 * v8583)
  t133 = (v8630 ^ v8641)
  t134 = (v8652 ^ v8645)
  t135 = (v8674 ^ v8661)
  t136 = (v8676 * v8661)
  t137 = (v8687 >> 0x3c)
  t138 = (v8696 >> 0x20)
  t139 = (v8698 >> (zext<64>(extract<7:0>(v8689)) & 0x3f))
  t140 = (v8705 ^ v8683)
  t141 = (v8712 * v8661)
  t142 = (v8741 ^ v8641)
  t143 = (v8752 ^ v8745)
  t144 = (v8754 | v8654)
  t145 = concat(0x6a8e46d8eb4559, ((v8766 == 1) ? 0x1 : 0x0))
  t146 = (v8772 ^ v8770)
  t147 = (v8774 * v8770)
  t148 = (v8785 >> 0x3c)
  t149 = (v8794 >> 0x20)
  t150 = (v8796 >> (zext<64>(extract<7:0>(v8787)) & 0x3f))
  t151 = (v8803 ^ v8781)
  t152 = (v8810 * v8770)
  t153 = (v8826 ^ v8641)
  t154 = concat(0x0, ((v8845 == 1) ? 0x1 : 0x0))
  t155 = (v8897 * v8150)
  t156 = (v9635 ^ v9633)
  t157 = (v9637 * v9633)
  t158 = (v9648 >> 0x3c)
  t159 = (v9657 >> 0x20)
  t160 = (v9659 >> (zext<64>(extract<7:0>(v9650)) & 0x3f))
  t161 = (v9666 ^ v9644)
  t162 = (v9677 * v9633)
  t163 = (v9684 ^ v8641)
  t164 = (v9713 + v9705)
  t165 = (v9739 + v9731)
  t166 = (v9849 - v8987)
  t167 = zext<?>(v9921)
  t168 = zext<?>(v9929)
  t169 = zext<?>(v9953)
  t170 = (v9986 >> 0x1f)
  t171 = zext<?>(v9995)
  t172 = zext<?>(v9998)
  t173 = concat(0x0, (((~(v10015) & ~(v10019)) == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((~(v10032) & ~(v10036)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v10057)
  t176 = zext<?>(v10068)
  t177 = zext<?>(v10076)
  t178 = zext<?>(v10085)
  t179 = zext<?>(v10094)
  t180 = (v10086 << 0x1f)
  t181 = (v9919 >> 0x3e)
  t182 = concat(0x0, extract<7:0>(v10116))
  t183 = concat(0x0, (((~(v10141) & ~(v10145)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v10149)
  t185 = concat(extract<63:8>(v10150), ((v10163 == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((((~(v10015) & ~(v10019)) == 1) ? 0x1 : 0x0) & ((v10163 == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((((~(v10015) & ~(v10019)) == 1) ? 0x1 : 0x0) & ((v10163 == 1) ? 0x1 : 0x0)) | (((~(v10141) & ~(v10145)) == 1) ? 0x1 : 0x0)))
  t188 = concat(0x0, (((~(v10183) & ~(v10187)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v10245)
  t190 = zext<?>(v10254)
  t191 = concat(extract<63:8>(v10255), ((v10268 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (extract<7:0>(v10116) + (((((~(v10015) & ~(v10019)) == 1) ? 0x1 : 0x0) & ((v10163 == 1) ? 0x1 : 0x0)) | (((~(v10141) & ~(v10145)) == 1) ? 0x1 : 0x0))))
  t193 = concat(0x0, ((((~(v10032) & ~(v10036)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((~(v10032) & ~(v10036)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10183) & ~(v10187)) == 1) ? 0x1 : 0x0)))
  t195 = concat(0x0, ((((((~(v10032) & ~(v10036)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10183) & ~(v10187)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116)))
  t196 = concat(0x0, ((extract<7:0>(v10116) + (((((~(v10015) & ~(v10019)) == 1) ? 0x1 : 0x0) & ((v10163 == 1) ? 0x1 : 0x0)) | (((~(v10141) & ~(v10145)) == 1) ? 0x1 : 0x0))) - ((((((~(v10032) & ~(v10036)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10183) & ~(v10187)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116))))
  t197 = (v10318 & v10109)
  t198 = zext<?>(v10328)
  t199 = (v10329 << 0x3e)
  t200 = (v10320 | v10331)
  t201 = (v10345 - v10338)
  t202 = (v10458 + v9688)
  t203 = (v10472 + v10474)
  t204 = (v10484 + v10476)
  t205 = (v10529 + v10191)
  t206 = (v10711 * v10709)
  t207 = (v10717 >> 0x20)
  t208 = (v10726 >> 0x3c)
  t209 = (v10719 >> (zext<64>(extract<7:0>(v10728)) & 0x3f))
  t210 = (v10735 ^ v10713)
  t211 = (v10744 * v10709)
  t212 = (v10751 ^ v10705)
  t213 = (v10776 * v10755)
  t214 = -(v10778)
  t215 = (v10794 * v10755)
  t216 = (v10800 ^ v10705)
  t217 = (v10802 ^ v10796)
  t218 = (v10816 * v10755)
  t219 = (v10822 - v10818)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2050)
  t228 = extract<55:48>(v2050)
  t229 = extract<47:40>(v2050)
  t230 = extract<39:32>(v2050)
  t231 = extract<31:24>(v2050)
  t232 = extract<23:16>(v2050)
  t233 = extract<15:8>(v2050)
  t234 = extract<63:56>(v2054)
  t235 = extract<55:48>(v2054)
  t236 = extract<47:40>(v2054)
  t237 = extract<39:32>(v2054)
  t238 = extract<31:24>(v2054)
  t239 = extract<23:16>(v2054)
  t240 = extract<15:8>(v2054)
  t241 = extract<63:56>(v2058)
  t242 = extract<55:48>(v2058)
  t243 = extract<47:40>(v2058)
  t244 = extract<39:32>(v2058)
  t245 = extract<31:24>(v2058)
  t246 = extract<23:16>(v2058)
  t247 = extract<15:8>(v2058)
  t248 = extract<63:56>(v2056)
  t249 = extract<55:48>(v2056)
  t250 = extract<47:40>(v2056)
  t251 = extract<39:32>(v2056)
  t252 = extract<31:24>(v2056)
  t253 = extract<23:16>(v2056)
  t254 = extract<15:8>(v2056)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2053)
  t263 = extract<55:48>(v2053)
  t264 = extract<47:40>(v2053)
  t265 = extract<39:32>(v2053)
  t266 = extract<31:24>(v2053)
  t267 = extract<23:16>(v2053)
  t268 = extract<15:8>(v2053)
  t269 = extract<63:56>(v2055)
  t270 = extract<55:48>(v2055)
  t271 = extract<47:40>(v2055)
  t272 = extract<39:32>(v2055)
  t273 = extract<31:24>(v2055)
  t274 = extract<23:16>(v2055)
  t275 = extract<15:8>(v2055)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2403)
  t284 = extract<55:48>(v2403)
  t285 = extract<47:40>(v2403)
  t286 = extract<39:32>(v2403)
  t287 = extract<31:24>(v2403)
  t288 = extract<23:16>(v2403)
  t289 = extract<15:8>(v2403)
  t290 = extract<63:56>(v2059)
  t291 = extract<55:48>(v2059)
  t292 = extract<47:40>(v2059)
  t293 = extract<39:32>(v2059)
  t294 = extract<31:24>(v2059)
  t295 = extract<23:16>(v2059)
  t296 = extract<15:8>(v2059)
  t297 = extract<63:56>(v2049)
  t298 = extract<55:48>(v2049)
  t299 = extract<47:40>(v2049)
  t300 = extract<39:32>(v2049)
  t301 = extract<31:24>(v2049)
  t302 = extract<23:16>(v2049)
  t303 = extract<15:8>(v2049)
  t304 = extract<63:56>(v3002)
  t305 = extract<55:48>(v3002)
  t306 = extract<47:40>(v3002)
  t307 = extract<39:32>(v3002)
  t308 = extract<31:24>(v3002)
  t309 = extract<23:16>(v3002)
  t310 = extract<15:8>(v3002)
  t311 = extract<63:56>(v3033)
  t312 = extract<55:48>(v3033)
  t313 = extract<47:40>(v3033)
  t314 = extract<39:32>(v3033)
  t315 = extract<31:24>(v3033)
  t316 = extract<23:16>(v3033)
  t317 = extract<15:8>(v3033)
  t318 = extract<63:56>(v3046)
  t319 = extract<55:48>(v3046)
  t320 = extract<47:40>(v3046)
  t321 = extract<39:32>(v3046)
  t322 = extract<31:24>(v3046)
  t323 = extract<23:16>(v3046)
  t324 = extract<15:8>(v3046)
  t325 = extract<63:56>(v3059)
  t326 = extract<55:48>(v3059)
  t327 = extract<47:40>(v3059)
  t328 = extract<39:32>(v3059)
  t329 = extract<31:24>(v3059)
  t330 = extract<23:16>(v3059)
  t331 = extract<15:8>(v3059)
  t332 = extract<63:56>(v3085)
  t333 = extract<55:48>(v3085)
  t334 = extract<47:40>(v3085)
  t335 = extract<39:32>(v3085)
  t336 = extract<31:24>(v3085)
  t337 = extract<23:16>(v3085)
  t338 = extract<15:8>(v3085)
  t339 = extract<31:0>(v2057)
  t340 = extract<63:56>(v3101)
  t341 = extract<55:48>(v3101)
  t342 = extract<47:40>(v3101)
  t343 = extract<39:32>(v3101)
  t344 = extract<31:24>(v3101)
  t345 = extract<23:16>(v3101)
  t346 = extract<15:8>(v3101)
  t347 = (v4071 - v4078)
  t348 = ((v4086 == 1) ? 0x1 : 0x0)
  t349 = extract<63:56>(v3099)
  t350 = extract<55:48>(v3099)
  t351 = extract<47:40>(v3099)
  t352 = extract<39:32>(v3099)
  t353 = (v4156 - v4163)
  t354 = ((v4171 == 1) ? 0x1 : 0x0)
  t355 = extract<31:0>(v4173)
  t356 = (v4228 - v4245)
  t357 = (((v4171 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v4274)
  t359 = (v4275 & extract<31:0>(v4261))
  t360 = (v4278 | 0x1)
  t361 = extract<63:56>(v4287)
  t362 = extract<55:48>(v4287)
  t363 = extract<47:40>(v4287)
  t364 = extract<39:32>(v4287)
  t365 = extract<31:24>(v4286)
  t366 = extract<23:16>(v4286)
  t367 = extract<15:8>(v4286)
  t368 = extract<63:56>(v4568)
  t369 = extract<55:48>(v4568)
  t370 = extract<47:40>(v4568)
  t371 = extract<39:32>(v4568)
  t372 = extract<63:56>(v4763)
  t373 = extract<55:48>(v4763)
  t374 = extract<47:40>(v4763)
  t375 = extract<39:32>(v4763)
  t376 = extract<31:24>(v4763)
  t377 = extract<23:16>(v4763)
  t378 = extract<15:8>(v4763)
  t379 = extract<63:56>(v4849)
  t380 = extract<55:48>(v4849)
  t381 = extract<47:40>(v4849)
  t382 = extract<39:32>(v4849)
  t383 = extract<31:24>(v4849)
  t384 = extract<23:16>(v4849)
  t385 = extract<15:8>(v4849)
  t386 = extract<63:56>(v4929)
  t387 = extract<55:48>(v4929)
  t388 = extract<47:40>(v4929)
  t389 = extract<39:32>(v4929)
  t390 = extract<31:24>(v4929)
  t391 = extract<23:16>(v4929)
  t392 = extract<15:8>(v4929)
  t393 = extract<63:56>(v5009)
  t394 = extract<55:48>(v5009)
  t395 = extract<47:40>(v5009)
  t396 = extract<39:32>(v5009)
  t397 = extract<31:24>(v5009)
  t398 = extract<23:16>(v5009)
  t399 = extract<15:8>(v5009)
  t400 = extract<63:56>(v5128)
  t401 = extract<55:48>(v5128)
  t402 = extract<47:40>(v5128)
  t403 = extract<39:32>(v5128)
  t404 = extract<31:24>(v5128)
  t405 = extract<23:16>(v5128)
  t406 = extract<15:8>(v5128)
  t407 = extract<63:56>(v5451)
  t408 = extract<55:48>(v5451)
  t409 = extract<47:40>(v5451)
  t410 = extract<39:32>(v5451)
  t411 = extract<31:24>(v5451)
  t412 = extract<23:16>(v5451)
  t413 = extract<15:8>(v5451)
  t414 = extract<63:56>(v6393)
  t415 = extract<55:48>(v6393)
  t416 = extract<47:40>(v6393)
  t417 = extract<39:32>(v6393)
  t418 = extract<31:24>(v6393)
  t419 = extract<23:16>(v6393)
  t420 = extract<15:8>(v6393)
  t421 = extract<63:56>(v6428)
  t422 = extract<55:48>(v6428)
  t423 = extract<47:40>(v6428)
  t424 = extract<39:32>(v6428)
  t425 = extract<31:24>(v6428)
  t426 = extract<23:16>(v6428)
  t427 = extract<15:8>(v6428)
  t428 = extract<63:56>(v6577)
  t429 = extract<55:48>(v6577)
  t430 = extract<47:40>(v6577)
  t431 = extract<39:32>(v6577)
  t432 = extract<31:24>(v6577)
  t433 = extract<23:16>(v6577)
  t434 = extract<15:8>(v6577)
  t435 = extract<63:56>(v7118)
  t436 = extract<55:48>(v7118)
  t437 = extract<47:40>(v7118)
  t438 = extract<39:32>(v7118)
  t439 = extract<31:24>(v7118)
  t440 = extract<23:16>(v7118)
  t441 = extract<15:8>(v7118)
  t442 = extract<31:0>((v7534 + v7551))
  t443 = (0x1 - extract<7:0>((v7534 + v7551)))
  t444 = (((extract<7:0>((v7534 + v7551)) - (((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)) & 0x1)) & 0x1f) - (extract<7:0>((v7534 + v7551)) & 0x1f))
  t445 = extract<63:56>(v7657)
  t446 = extract<55:48>(v7657)
  t447 = extract<47:40>(v7657)
  t448 = extract<39:32>(v7657)
  t449 = extract<31:24>(v7657)
  t450 = extract<23:16>(v7657)
  t451 = extract<15:8>(v7657)
  t452 = extract<63:56>(v7670)
  t453 = extract<55:48>(v7670)
  t454 = extract<47:40>(v7670)
  t455 = extract<39:32>(v7670)
  t456 = extract<31:24>(v7670)
  t457 = extract<23:16>(v7670)
  t458 = extract<15:8>(v7670)
  t459 = extract<63:56>(v7683)
  t460 = extract<55:48>(v7683)
  t461 = extract<47:40>(v7683)
  t462 = extract<39:32>(v7683)
  t463 = extract<31:24>(v7683)
  t464 = extract<23:16>(v7683)
  t465 = extract<15:8>(v7683)
  t466 = extract<63:56>(v7187)
  t467 = extract<55:48>(v7187)
  t468 = extract<47:40>(v7187)
  t469 = extract<39:32>(v7187)
  t470 = extract<31:24>(v7187)
  t471 = extract<23:16>(v7187)
  t472 = extract<15:8>(v7187)
  t473 = extract<63:56>(v7492)
  t474 = extract<55:48>(v7492)
  t475 = extract<47:40>(v7492)
  t476 = extract<39:32>(v7492)
  t477 = extract<31:24>(v7492)
  t478 = extract<23:16>(v7492)
  t479 = extract<15:8>(v7492)
  t480 = ((((((~(v7589) & ~(v7593)) == 1) ? 0x1 : 0x0) - (((~(v7606) & ~(v7610)) == 1) ? 0x1 : 0x0)) << 0x5) | ((extract<7:0>((v7534 + v7551)) - (((((v4253 == 1) ? 0x1 : 0x0) & ((v4086 == 1) ? 0x1 : 0x0)) & ((v4171 == 1) ? 0x1 : 0x0)) & 0x1)) & 0x1f))
  t481 = zext<?>(v7751)
  t482 = extract<63:56>(v7818)
  t483 = extract<55:48>(v7818)
  t484 = extract<47:40>(v7818)
  t485 = extract<39:32>(v7818)
  t486 = extract<31:24>(v7818)
  t487 = extract<23:16>(v7818)
  t488 = extract<15:8>(v7818)
  t489 = extract<63:56>(v7949)
  t490 = extract<55:48>(v7949)
  t491 = extract<47:40>(v7949)
  t492 = extract<39:32>(v7949)
  t493 = extract<31:24>(v7949)
  t494 = extract<23:16>(v7949)
  t495 = extract<15:8>(v7949)
  t496 = extract<63:56>(v8150)
  t497 = extract<55:48>(v8150)
  t498 = extract<47:40>(v8150)
  t499 = extract<39:32>(v8150)
  t500 = extract<31:24>(v8150)
  t501 = extract<23:16>(v8150)
  t502 = extract<15:8>(v8150)
  t503 = extract<63:56>(v8211)
  t504 = extract<55:48>(v8211)
  t505 = extract<47:40>(v8211)
  t506 = extract<39:32>(v8211)
  t507 = extract<31:24>(v8211)
  t508 = extract<23:16>(v8211)
  t509 = extract<15:8>(v8211)
  t510 = extract<63:56>(v8419)
  t511 = extract<55:48>(v8419)
  t512 = extract<47:40>(v8419)
  t513 = extract<39:32>(v8419)
  t514 = extract<31:24>(v8419)
  t515 = extract<23:16>(v8419)
  t516 = extract<15:8>(v8419)
  t517 = extract<63:56>(v8459)
  t518 = extract<55:48>(v8459)
  t519 = extract<47:40>(v8459)
  t520 = extract<39:32>(v8459)
  t521 = extract<31:24>(v8459)
  t522 = extract<23:16>(v8459)
  t523 = extract<15:8>(v8459)
  t524 = (v8830 - v8837)
  t525 = extract<63:56>(v8905)
  t526 = extract<55:48>(v8905)
  t527 = extract<47:40>(v8905)
  t528 = extract<39:32>(v8905)
  t529 = extract<31:24>(v8905)
  t530 = extract<23:16>(v8905)
  t531 = extract<15:8>(v8905)
  t532 = extract<63:56>(v8920)
  t533 = extract<55:48>(v8920)
  t534 = extract<47:40>(v8920)
  t535 = extract<39:32>(v8920)
  t536 = extract<31:24>(v8920)
  t537 = extract<23:16>(v8920)
  t538 = extract<15:8>(v8920)
  t539 = extract<63:56>(v8933)
  t540 = extract<55:48>(v8933)
  t541 = extract<47:40>(v8933)
  t542 = extract<39:32>(v8933)
  t543 = extract<31:24>(v8933)
  t544 = extract<23:16>(v8933)
  t545 = extract<15:8>(v8933)
  t546 = extract<63:56>(v8946)
  t547 = extract<55:48>(v8946)
  t548 = extract<47:40>(v8946)
  t549 = extract<39:32>(v8946)
  t550 = extract<31:24>(v8946)
  t551 = extract<23:16>(v8946)
  t552 = extract<15:8>(v8946)
  t553 = extract<63:56>(v8959)
  t554 = extract<55:48>(v8959)
  t555 = extract<47:40>(v8959)
  t556 = extract<39:32>(v8959)
  t557 = extract<31:24>(v8959)
  t558 = extract<23:16>(v8959)
  t559 = extract<15:8>(v8959)
  t560 = extract<63:56>(v8972)
  t561 = extract<55:48>(v8972)
  t562 = extract<47:40>(v8972)
  t563 = extract<39:32>(v8972)
  t564 = extract<31:24>(v8972)
  t565 = extract<23:16>(v8972)
  t566 = extract<15:8>(v8972)
  t567 = extract<63:56>(v8989)
  t568 = extract<55:48>(v8989)
  t569 = extract<47:40>(v8989)
  t570 = extract<39:32>(v8989)
  t571 = extract<31:24>(v8989)
  t572 = extract<23:16>(v8989)
  t573 = extract<15:8>(v8989)
  t574 = extract<63:56>(v9753)
  t575 = extract<55:48>(v9753)
  t576 = extract<47:40>(v9753)
  t577 = extract<39:32>(v9753)
  t578 = extract<31:24>(v9753)
  t579 = extract<23:16>(v9753)
  t580 = extract<15:8>(v9753)
  t581 = extract<63:56>(v9863)
  t582 = extract<55:48>(v9863)
  t583 = extract<47:40>(v9863)
  t584 = extract<39:32>(v9863)
  t585 = extract<31:24>(v9863)
  t586 = extract<23:16>(v9863)
  t587 = extract<15:8>(v9863)
  t588 = extract<31:0>(v9919)
  t589 = (v9929 & 0x7fffffff)
  t590 = extract<31:0>(v9988)
  t591 = -(v9953)
  t592 = (v9995 + extract<31:0>(v10021))
  t593 = (v10057 & 0x7fffffff)
  t594 = (v10057 - v9998)
  t595 = (v10076 - extract<31:0>(v10038))
  t596 = (0x7fffffff & v10085)
  t597 = -(v10068)
  t598 = (extract<31:0>(v9988) + extract<31:0>(v10021))
  t599 = (v10149 & 0x7fffffff)
  t600 = (v10094 - v10068)
  t601 = extract<63:56>(v10191)
  t602 = extract<55:48>(v10191)
  t603 = extract<47:40>(v10191)
  t604 = extract<39:32>(v10191)
  t605 = extract<31:24>(v10191)
  t606 = extract<23:16>(v10191)
  t607 = extract<15:8>(v10191)
  t608 = extract<63:56>(v10217)
  t609 = extract<55:48>(v10217)
  t610 = extract<47:40>(v10217)
  t611 = extract<39:32>(v10217)
  t612 = extract<31:24>(v10217)
  t613 = extract<23:16>(v10217)
  t614 = extract<15:8>(v10217)
  t615 = (v9998 + extract<31:0>(v10038))
  t616 = -(v10245)
  t617 = (v10254 & 0x7fffffff)
  t618 = ((extract<7:0>(v10116) + (((((~(v10015) & ~(v10019)) == 1) ? 0x1 : 0x0) & ((v10163 == 1) ? 0x1 : 0x0)) | (((~(v10141) & ~(v10145)) == 1) ? 0x1 : 0x0))) - ((((((~(v10032) & ~(v10036)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10183) & ~(v10187)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116)))
  t619 = zext<?>(v10327)
  t620 = extract<63:56>(v10361)
  t621 = extract<55:48>(v10361)
  t622 = extract<47:40>(v10361)
  t623 = extract<39:32>(v10361)
  t624 = extract<31:24>(v10361)
  t625 = extract<23:16>(v10361)
  t626 = extract<15:8>(v10361)
  t627 = extract<63:56>(v10380)
  t628 = extract<55:48>(v10380)
  t629 = extract<47:40>(v10380)
  t630 = extract<39:32>(v10380)
  t631 = extract<31:24>(v10380)
  t632 = extract<23:16>(v10380)
  t633 = extract<15:8>(v10380)
  t634 = extract<63:56>(v10494)
  t635 = extract<55:48>(v10494)
  t636 = extract<47:40>(v10494)
  t637 = extract<39:32>(v10494)
  t638 = extract<31:24>(v10494)
  t639 = extract<23:16>(v10494)
  t640 = extract<15:8>(v10494)
  t641 = extract<63:56>(v10591)
  t642 = extract<55:48>(v10591)
  t643 = extract<47:40>(v10591)
  t644 = extract<39:32>(v10591)
  t645 = extract<31:24>(v10591)
  t646 = extract<23:16>(v10591)
  t647 = extract<15:8>(v10591)
  t648 = extract<63:56>(v10623)
  t649 = extract<55:48>(v10623)
  t650 = extract<47:40>(v10623)
  t651 = extract<39:32>(v10623)
  t652 = extract<31:24>(v10623)
  t653 = extract<23:16>(v10623)
  t654 = extract<15:8>(v10623)
  t655 = extract<63:56>(v10621)
  t656 = extract<55:48>(v10621)
  t657 = extract<47:40>(v10621)
  t658 = extract<39:32>(v10621)
  t659 = extract<31:24>(v10621)
  t660 = extract<23:16>(v10621)
  t661 = extract<15:8>(v10621)
  t662 = extract<7:0>(v10769)
  t663 = (0x2 * extract<7:0>(v10769))
  t664 = (0x3 * extract<7:0>(v10769))
  t665 = (0x4 * extract<7:0>(v10769))
  t666 = (0x5 * extract<7:0>(v10769))
  t667 = (0x6 * extract<7:0>(v10769))
  t668 = (0x7 * extract<7:0>(v10769))
  t669 = (0x8 * extract<7:0>(v10769))
  t670 = (0x9 * extract<7:0>(v10769))
  t671 = (0xa * extract<7:0>(v10769))
  t672 = (0xb * extract<7:0>(v10769))
  t673 = (0xc * extract<7:0>(v10769))
  t674 = (0xd * extract<7:0>(v10769))
  t675 = (0xe * extract<7:0>(v10769))
  t676 = (0xf * extract<7:0>(v10769))
  t677 = (0x10 * extract<7:0>(v10769))
  t678 = (0x11 * extract<7:0>(v10769))
  t679 = (0x12 * extract<7:0>(v10769))
  t680 = (0x13 * extract<7:0>(v10769))
  t681 = (0x14 * extract<7:0>(v10769))
  t682 = (0x15 * extract<7:0>(v10769))
  t683 = (0x16 * extract<7:0>(v10769))
  t684 = (0x17 * extract<7:0>(v10769))
  t685 = (0x18 * extract<7:0>(v10769))
  t686 = (0x19 * extract<7:0>(v10769))
  t687 = (0x1a * extract<7:0>(v10769))
  t688 = (0x1b * extract<7:0>(v10769))
  t689 = (0x1c * extract<7:0>(v10769))
  t690 = (0x1d * extract<7:0>(v10769))
  t691 = (0x1e * extract<7:0>(v10769))
  t692 = (0x1f * extract<7:0>(v10769))
  t693 = (0x20 * extract<7:0>(v10769))
  t694 = (0x21 * extract<7:0>(v10769))
  t695 = (0x22 * extract<7:0>(v10769))
  t696 = (0x23 * extract<7:0>(v10769))
  t697 = (0x24 * extract<7:0>(v10769))
  t698 = (0x25 * extract<7:0>(v10769))
  t699 = (0x26 * extract<7:0>(v10769))
  t700 = (0x27 * extract<7:0>(v10769))
  t701 = (0x28 * extract<7:0>(v10769))
  t702 = (0x29 * extract<7:0>(v10769))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019a8fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14149f0b9: mov rbp, rsp
    rbp = v2770;

    // 0x14149f0c3: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14149f0cb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14149f0da: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14149f0f2: mov rsi, rcx
    rsi = v2818;

    // 0x14149f110: mov r11, r8
    r11 = v2829;

    // 0x14149f117: mov r10, rsi
    r10 = v2825;

    // 0x14149f14a: mov rsi, r9
    rsi = v2901;

    // 0x14149f14d: mov r13, r9
    r13 = v2901;

    // 0x14149f15a: sub rcx, rdx
    rcx = v2915;

    // 0x14149f164: add rax, rdx
    rax = v2942;

    // 0x14149f16b: mov r15, r8
    r15 = v2899;

    // 0x14149f16e: add rax, rcx
    rax = v2961;

    // 0x14149f18b: xor rdx, qword ptr [r12 + 0x100]
    rdx = t1;

    // 0x14149f19a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14149f1a5: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14149f1b1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14149f1ba: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14149f1c6: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14149f1d5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14149f1e4: mov r8d, dword ptr [r12 + 0x120]
    r8 = t2;

    // 0x14149f1ec: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14149f232: sub rcx, rdx
    rcx = v3154;

    // 0x14149f238: add rax, rdx
    rax = v3170;

    // 0x14149f23f: mov r14, r15
    r14 = v2973;

    // 0x14149f246: add rax, rcx
    rax = v3178;

    // 0x14149f264: mov rcx, r9
    rcx = v3072;

    // 0x14149f28b: mov rax, r11
    rax = v2849;

    // 0x14149f2ac: mov r15, rsi
    r15 = v3213;

    // 0x14149f2af: xor r15, r11
    r15 = v3303;

    // 0x14149f2b6: mov rcx, r15
    rcx = v3314;

    // 0x14149f2bd: mov rdx, r15
    rdx = v3314;

    // 0x14149f2d8: mov rax, rsi
    rax = v3213;

    // 0x14149f2db: xor rax, r12
    rax = v3354;

    // 0x14149f2e2: mov rcx, rax
    rcx = v3365;

    // 0x14149f2e9: mov r13, rax
    r13 = v3365;

    // 0x14149f31b: mov r15, rsi
    r15 = v3213;

    // 0x14149f322: xor r15, r11
    r15 = v3432;

    // 0x14149f329: mov rcx, r15
    rcx = v3454;

    // 0x14149f330: mov r12, r15
    r12 = v3454;

    // 0x14149f337: shr r12, cl
    r12 = v3469;

    // 0x14149f358: or rcx, rax
    rcx = v3425;

    // 0x14149f373: mov r11, rsi
    r11 = v3213;

    // 0x14149f376: xor r11, rax
    r11 = v3539;

    // 0x14149f37d: mov rcx, r11
    rcx = v3550;

    // 0x14149f384: mov r15, r11
    r15 = v3550;

    // 0x14149f3bc: mov rdx, rdi
    rdx = v3116;

    // 0x14149f3bf: xor rdx, r11
    rdx = v3627;

    // 0x14149f3c6: mov rcx, rdx
    rcx = v3638;

    // 0x14149f3cd: mov rax, rdx
    rax = v3638;

    // 0x14149f3e4: mov r12, rdi
    r12 = v3116;

    // 0x14149f3e7: xor r12, rdx
    r12 = v3674;

    // 0x14149f3ee: mov rcx, r12
    rcx = v3685;

    // 0x14149f3f5: mov r15, r12
    r15 = v3685;

    // 0x14149f417: mov r11, rdi
    r11 = v3116;

    // 0x14149f41a: mov r9, rdi
    r9 = v3116;

    // 0x14149f424: xor r11, rdx
    r11 = v3736;

    // 0x14149f42b: mov rcx, r11
    rcx = v3760;

    // 0x14149f432: mov r12, r11
    r12 = v3760;

    // 0x14149f465: mov r13, rdi
    r13 = v3827;

    // 0x14149f46e: or rdx, rcx
    rdx = v3791;

    // 0x14149f485: mov r11, r9
    r11 = v3740;

    // 0x14149f488: xor r11, rdx
    r11 = v3870;

    // 0x14149f48f: mov rcx, r11
    rcx = v3881;

    // 0x14149f496: mov r15, r11
    r15 = v3881;

    // 0x14149f4bc: mov r9, rcx
    r9 = v3945;

    // 0x14149f4d0: mov r11, r8
    r11 = v3099;

    // 0x14149f4d3: xor r11, rdx
    r11 = t3;

    // 0x14149f4d6: imul r11, rdx
    r11 = t4;

    // 0x14149f4da: mov rcx, r11
    rcx = v3971;

    // 0x14149f4dd: shr rcx, 0x3c
    rcx = t5;

    // 0x14149f4e1: mov rax, r11
    rax = v3971;

    // 0x14149f4e4: shr rax, 0x20
    rax = t6;

    // 0x14149f4e8: shr rax, cl
    rax = t7;

    // 0x14149f4eb: xor rax, r11
    rax = t8;

    // 0x14149f4ee: imul rax, rdx
    rax = t9;

    // 0x14149f4fc: mov r11, r8
    r11 = v3099;

    // 0x14149f4ff: xor r11, rdx
    r11 = t10;

    // 0x14149f502: imul r11, rdx
    r11 = t11;

    // 0x14149f506: mov rcx, r11
    rcx = v4022;

    // 0x14149f509: shr rcx, 0x3c
    rcx = t12;

    // 0x14149f50d: mov r15, r11
    r15 = v4022;

    // 0x14149f510: shr r15, 0x20
    r15 = t13;

    // 0x14149f514: shr r15, cl
    r15 = t14;

    // 0x14149f517: xor r15, r11
    r15 = t15;

    // 0x14149f51a: imul r15, rdx
    r15 = t16;

    // 0x14149f524: xor r15, rax
    r15 = t17;

    // 0x14149f534: sete sil
    rsi = t18;

    // 0x14149f546: mov r15, r8
    r15 = v3099;

    // 0x14149f550: xor r15, rdx
    r15 = t19;

    // 0x14149f553: imul r15, rdx
    r15 = t20;

    // 0x14149f557: mov rcx, r15
    rcx = v4116;

    // 0x14149f55a: shr rcx, 0x3c
    rcx = t21;

    // 0x14149f55e: mov r12, r15
    r12 = v4116;

    // 0x14149f561: shr r12, 0x20
    r12 = t22;

    // 0x14149f565: shr r12, cl
    r12 = t23;

    // 0x14149f568: xor r12, r15
    r12 = t24;

    // 0x14149f56b: imul r12, rdx
    r12 = t25;

    // 0x14149f56f: xor r12, rax
    r12 = t26;

    // 0x14149f57f: sete dil
    rdi = t27;

    // 0x14149f591: xor r8, rdx
    r8 = t28;

    // 0x14149f594: imul r8, rdx
    r8 = t29;

    // 0x14149f598: mov rcx, r8
    rcx = v4188;

    // 0x14149f59b: shr rcx, 0x3c
    rcx = t30;

    // 0x14149f59f: mov r12, r8
    r12 = v4188;

    // 0x14149f5a2: shr r12, 0x20
    r12 = t31;

    // 0x14149f5a6: shr r12, cl
    r12 = t32;

    // 0x14149f5a9: xor r12, r8
    r12 = t33;

    // 0x14149f5ac: imul r12, rdx
    r12 = t34;

    // 0x14149f5b0: xor r12, rax
    r12 = t35;

    // 0x14149f5b3: mov eax, edi
    rax = t36;

    // 0x14149f5b5: and al, sil
    rax = t37;

    // 0x14149f5d6: sete cl
    rcx = t38;

    // 0x14149f5e0: movzx eax, al
    rax = t39;

    // 0x14149f5e3: and eax, ecx
    rax = t40;

    // 0x14149f5e5: or eax, r11d
    rax = t41;

    // 0x14149f5e8: mov r8, rax
    r8 = v4287;

    // 0x14149f5f2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x14149f61e: mov r15, r14
    r15 = v4257;

    // 0x14149f621: xor r15, rdi
    r15 = v4347;

    // 0x14149f628: mov rcx, r15
    rcx = v4358;

    // 0x14149f62f: mov r11, r15
    r11 = v4358;

    // 0x14149f657: mov r15, r14
    r15 = v4257;

    // 0x14149f65a: xor r15, rdx
    r15 = v4408;

    // 0x14149f661: mov rcx, r15
    rcx = v4419;

    // 0x14149f668: mov r9, r15
    r9 = v4419;

    // 0x14149f686: mov r15, r14
    r15 = v4257;

    // 0x14149f689: xor r15, rdx
    r15 = v4466;

    // 0x14149f690: mov rcx, r15
    rcx = v4477;

    // 0x14149f697: mov r12, r15
    r12 = v4477;

    // 0x14149f6ae: mov rsi, rcx
    rsi = v4508;

    // 0x14149f6d6: mov r12, r8
    r12 = v4294;

    // 0x14149f6d9: or r12, qword ptr [rbp - 0x60]
    r12 = v4566;

    // 0x14149f6e1: or r12, r13
    r12 = t42;

    // 0x14149f6e4: mov r11, r12
    r11 = v4586;

    // 0x14149f6e7: mov rax, qword ptr [rbp - 0x50]
    rax = v3284;

    // 0x14149f6eb: imul r11, rax
    r11 = t43;

    // 0x14149f6f2: or rcx, rsi
    rcx = v4515;

    // 0x14149f703: mov r8, r14
    r8 = v4257;

    // 0x14149f706: xor r8, rdx
    r8 = v4617;

    // 0x14149f70d: mov rcx, r8
    rcx = v4628;

    // 0x14149f714: mov r13, r8
    r13 = v4628;

    // 0x14149f74b: imul r10, rcx
    r10 = v4389;

    // 0x14149f752: sub r10, r11
    r10 = t44;

    // 0x14149f755: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2792;

    // 0x14149f759: mov rax, qword ptr [rbp - 0x10]
    rax = v3254;

    // 0x14149f760: add rax, r11
    rax = t45;

    // 0x14149f763: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2973;

    // 0x14149f76b: add rax, r10
    rax = v4749;

    // 0x14149f78c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2849;

    // 0x14149f794: imul rdx, r12
    rdx = t46;

    // 0x14149f798: mov r10, qword ptr [rbp - 0x38]
    r10 = v2907;

    // 0x14149f79f: sub rcx, rdx
    rcx = t47;

    // 0x14149f7a5: mov r11, rsi
    r11 = v4737;

    // 0x14149f7a8: add rax, rdx
    rax = t48;

    // 0x14149f7af: add rax, rcx
    rax = v4837;

    // 0x14149f7d4: imul rdx, r12
    rdx = t49;

    // 0x14149f7db: sub rcx, rdx
    rcx = t50;

    // 0x14149f7e1: add rsi, rdx
    rsi = t51;

    // 0x14149f7e8: add rsi, rcx
    rsi = v4917;

    // 0x14149f813: imul rdx, r12
    rdx = t52;

    // 0x14149f817: sub rcx, rdx
    rcx = t53;

    // 0x14149f81d: add rsi, rdx
    rsi = t54;

    // 0x14149f824: add rsi, rcx
    rsi = v4997;

    // 0x14149f83b: mov rdx, r8
    rdx = v4801;

    // 0x14149f86c: imul r12, rcx
    r12 = t55;

    // 0x14149f870: imul rax, qword ptr [rbp - 0x18]
    rax = v5076;

    // 0x14149f878: sub rax, r12
    rax = t56;

    // 0x14149f87e: add rsi, r12
    rsi = t57;

    // 0x14149f885: add rsi, rax
    rsi = v5116;

    // 0x14149f8ca: mov r11, rdx
    r11 = v5193;

    // 0x14149f8d7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2794;

    // 0x14149f8de: mov r8, r10
    r8 = v5205;

    // 0x14149f8e1: xor r8, rdx
    r8 = v5203;

    // 0x14149f8e8: mov rcx, r8
    rcx = v5216;

    // 0x14149f8ef: mov rsi, r8
    rsi = v5216;

    // 0x14149f8fd: add r11, rax
    r11 = v5201;

    // 0x14149f918: mov r8, r10
    r8 = v5205;

    // 0x14149f91b: xor r8, rdx
    r8 = v5279;

    // 0x14149f922: mov rcx, r8
    rcx = v5290;

    // 0x14149f929: mov rax, r8
    rax = v5290;

    // 0x14149f947: mov r8, r10
    r8 = v5205;

    // 0x14149f94a: mov r15, r10
    r15 = v5205;

    // 0x14149f94d: xor r8, rdx
    r8 = v5337;

    // 0x14149f954: mov rcx, r8
    rcx = v5350;

    // 0x14149f95b: mov r10, r8
    r10 = v5350;

    // 0x14149f98b: mov r11, rbx
    r11 = v2807;

    // 0x14149f999: mov r8, qword ptr [rbp - 0x88]
    r8 = v4287;

    // 0x14149f9a0: or r8, qword ptr [rbp - 0x20]
    r8 = t58;

    // 0x14149f9ae: mov r13, r8
    r13 = v5451;

    // 0x14149f9b1: mov r12, r8
    r12 = v5451;

    // 0x14149f9bb: imul r13, rax
    r13 = t59;

    // 0x14149f9d1: mov r8, r15
    r8 = v5341;

    // 0x14149f9d4: xor r8, rdx
    r8 = v5495;

    // 0x14149f9db: mov rcx, r8
    rcx = v5506;

    // 0x14149f9e2: mov r10, r8
    r10 = v5506;

    // 0x14149fa0d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4763;

    // 0x14149fa23: mov rbx, rcx
    rbx = v5584;

    // 0x14149fa34: mov r8, r15
    r8 = v5341;

    // 0x14149fa37: xor r8, rdx
    r8 = v5604;

    // 0x14149fa3e: mov rcx, r8
    rcx = v5615;

    // 0x14149fa45: mov r10, r8
    r10 = v5615;

    // 0x14149fa70: xor r14, r8
    r14 = v5672;

    // 0x14149fa77: mov rcx, r14
    rcx = v5681;

    // 0x14149fa7e: mov rsi, r14
    rsi = v5681;

    // 0x14149fa85: shr rsi, cl
    rsi = v5696;

    // 0x14149faa5: imul r8, r12
    r8 = t60;

    // 0x14149faa9: add rdx, r8
    rdx = t61;

    // 0x14149fab7: sub r8, rdx
    r8 = v5734;

    // 0x14149fac4: add rdi, r8
    rdi = t62;

    // 0x14149facc: mov r14, qword ptr [rbp - 0x28]
    r14 = v2973;

    // 0x14149fad6: mov rbx, r8
    rbx = v5761;

    // 0x14149fad9: sub rbx, rdi
    rbx = v5794;

    // 0x14149fadc: add rbx, rax
    rbx = t63;

    // 0x14149faea: add rsi, r8
    rsi = t64;

    // 0x14149faed: sub rsi, rdi
    rsi = v5829;

    // 0x14149faf0: sub rsi, rbx
    rsi = v5837;

    // 0x14149fafd: add rax, rsi
    rax = t65;

    // 0x14149fb0a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5567;

    // 0x14149fb0e: mov r11, rdx
    r11 = v5865;

    // 0x14149fb11: xor r11, r10
    r11 = v5863;

    // 0x14149fb18: mov rcx, r11
    rcx = v5876;

    // 0x14149fb1f: mov rsi, r11
    rsi = v5876;

    // 0x14149fb26: shr rsi, cl
    rsi = v5891;

    // 0x14149fb33: mov r15, rdx
    r15 = v5865;

    // 0x14149fb36: xor r15, r9
    r15 = v5905;

    // 0x14149fb3d: mov rcx, r15
    rcx = v5916;

    // 0x14149fb44: mov r12, r15
    r12 = v5916;

    // 0x14149fb5c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4699;

    // 0x14149fb60: mov r9, r14
    r9 = v5783;

    // 0x14149fb99: mov rax, rdx
    rax = v5865;

    // 0x14149fb9c: mov r10, rdx
    r10 = v5865;

    // 0x14149fb9f: xor r10, r9
    r10 = v6037;

    // 0x14149fba6: mov rcx, r10
    rcx = v6050;

    // 0x14149fbad: mov r15, r10
    r15 = v6050;

    // 0x14149fbdf: mov r15, rdx
    r15 = v5865;

    // 0x14149fbe2: xor r15, r9
    r15 = v6116;

    // 0x14149fbe9: mov rcx, r15
    rcx = v6127;

    // 0x14149fbf0: mov r12, r15
    r12 = v6127;

    // 0x14149fc08: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4849;

    // 0x14149fc38: xor rax, r9
    rax = v6203;

    // 0x14149fc3f: mov rcx, rax
    rcx = v6212;

    // 0x14149fc46: mov r12, rax
    r12 = v6212;

    // 0x14149fc67: add r8, r12
    r8 = t66;

    // 0x14149fc6a: sub r8, rdi
    r8 = v6284;

    // 0x14149fc6d: sub r8, rbx
    r8 = v6292;

    // 0x14149fc70: mov rax, qword ptr [rbp - 0xd0]
    rax = v5989;

    // 0x14149fc77: sub r8, rax
    r8 = v6300;

    // 0x14149fc84: add rcx, r8
    rcx = t67;

    // 0x14149fc87: add r13, qword ptr [rbp - 0xc8]
    r13 = t68;

    // 0x14149fc8e: add r13, qword ptr [rbp - 0xd8]
    r13 = v6328;

    // 0x14149fc95: add r13, rdi
    r13 = v6336;

    // 0x14149fc98: add r13, rbx
    r13 = v6344;

    // 0x14149fc9b: add r13, rax
    r13 = v6352;

    // 0x14149fca8: add rdx, r13
    rdx = t69;

    // 0x14149fcb3: add rdx, rcx
    rdx = v6370;

    // 0x14149fcba: mov rax, qword ptr [rbp - 0x38]
    rax = v5812;

    // 0x14149fcbe: or rax, qword ptr [rbp - 0x58]
    rax = v5584;

    // 0x14149fcc2: or rax, qword ptr [rbp - 0x20]
    rax = v3827;

    // 0x14149fcc6: or rax, qword ptr [rbp - 0x68]
    rax = t70;

    // 0x14149fcca: mov r8, rax
    r8 = v6428;

    // 0x14149fcdb: mov r9, qword ptr [rbp - 0x80]
    r9 = v2807;

    // 0x14149fd0d: mov rax, qword ptr [rbp - 0x90]
    rax = v3033;

    // 0x14149fd14: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3213;

    // 0x14149fd18: sub rax, rsi
    rax = v6496;

    // 0x14149fd1b: mov rdx, r8
    rdx = v6435;

    // 0x14149fd1e: imul rdx, rax
    rdx = t71;

    // 0x14149fd25: sub rcx, rsi
    rcx = v6514;

    // 0x14149fd28: add rsi, rdx
    rsi = v6510;

    // 0x14149fd2b: sub rcx, rdx
    rcx = t72;

    // 0x14149fd2e: sub rax, rdx
    rax = t73;

    // 0x14149fd36: add rsi, rcx
    rsi = v6529;

    // 0x14149fd39: sub rax, rcx
    rax = v6545;

    // 0x14149fd40: add rax, rsi
    rax = v6557;

    // 0x14149fd59: mov rax, qword ptr [rbp - 0x10]
    rax = v5567;

    // 0x14149fd7f: mov rsi, rax
    rsi = v6619;

    // 0x14149fd90: mov r10, rax
    r10 = v6619;

    // 0x14149fda0: mov r14, rax
    r14 = v6619;

    // 0x14149fdd5: mov rdx, r8
    rdx = v6795;

    // 0x14149fddf: mov r15, r14
    r15 = v6723;

    // 0x14149fe18: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4929;

    // 0x14149fe60: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3099;

    // 0x14149fe67: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5009;

    // 0x14149fe72: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3046;

    // 0x14149fe76: sub rcx, rdx
    rcx = t74;

    // 0x14149fe79: mov rax, rcx
    rax = v7020;

    // 0x14149fe7c: mov r14, rcx
    r14 = v7020;

    // 0x14149fe7f: mov r12, qword ptr [rbp - 0x20]
    r12 = v6428;

    // 0x14149fe83: imul rax, r12
    rax = t75;

    // 0x14149fe87: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2807;

    // 0x14149fe97: lea rcx, [rax + rdx]
    rcx = t76;

    // 0x14149fe9b: sub rdi, rax
    rdi = t77;

    // 0x14149fe9e: mov r10, r14
    r10 = v7030;

    // 0x14149fea1: sub r10, rax
    r10 = t78;

    // 0x14149fea4: mov r15, qword ptr [rbp - 0x18]
    r15 = v5971;

    // 0x14149feac: add rcx, rdi
    rcx = v7070;

    // 0x14149feaf: sub r10, rdi
    r10 = v7082;

    // 0x14149feb2: mov r14, qword ptr [rbp - 0x48]
    r14 = v6248;

    // 0x14149feba: add r10, rcx
    r10 = v7096;

    // 0x14149fec1: mov rax, qword ptr [rbp - 0x100]
    rax = v4677;

    // 0x14149fec8: or rax, qword ptr [rbp - 0x108]
    rax = v4548;

    // 0x14149fecf: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3059;

    // 0x14149fed6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5567;

    // 0x14149feda: sub rcx, rdi
    rcx = v7146;

    // 0x14149fedd: or rax, qword ptr [rbp - 0x110]
    rax = v4508;

    // 0x14149feed: or rax, r14
    rax = v7174;

    // 0x14149fef0: imul rax, rcx
    rax = v7150;

    // 0x14149fef4: add rax, rdi
    rax = v7183;

    // 0x14149ff69: or rcx, rdx
    rcx = v7381;

    // 0x14149ff6c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3085;

    // 0x14149ff73: sub rsi, rcx
    rsi = t79;

    // 0x14149ff76: mov rdx, rsi
    rdx = v7412;

    // 0x14149ff79: imul rdx, r12
    rdx = t80;

    // 0x14149ff7d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3002;

    // 0x14149ff84: sub rdi, rcx
    rdi = t81;

    // 0x14149ff87: add rcx, rdx
    rcx = t82;

    // 0x14149ff8a: sub rdi, rdx
    rdi = t83;

    // 0x14149ff8d: sub rsi, rdx
    rsi = t84;

    // 0x14149ff94: add rcx, rdi
    rcx = v7436;

    // 0x14149ff97: sub rsi, rdi
    rsi = v7452;

    // 0x14149ff9e: add rsi, rcx
    rsi = v7464;

    // 0x14149ffa1: mov r10, rsi
    r10 = v7484;

    // 0x14149ffb2: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3614;

    // 0x14149ffc0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3945;

    // 0x14149ffd4: mov r11, rsi
    r11 = v7505;

    // 0x14149ffdc: mov r8, qword ptr [rbp - 0x120]
    r8 = v4261;

    // 0x14149ffe3: and r8b, byte ptr [rbp - 1]
    r8 = t85;

    // 0x14149ffe7: and r8b, byte ptr [rbp - 2]
    r8 = t86;

    // 0x14149ffeb: lea edi, [rsi + r8]
    rdi = t87;

    // 0x14149ffef: and r8b, sil
    r8 = t88;

    // 0x14149fff2: mov ebx, edi
    rbx = t87;

    // 0x14149fff4: sub bl, r8b
    rbx = t89;

    // 0x14149fff7: mov r8d, edi
    r8 = t87;

    // 0x14149fffa: and r8b, 0x1f
    r8 = t90;

    // 0x1414a0001: seta dil
    rdi = t91;

    // 0x1414a0005: and bl, 0x1f
    rbx = t92;

    // 0x1414a000b: seta r8b
    r8 = t93;

    // 0x1414a0019: mov r15, qword ptr [rbp - 0x70]
    r15 = v5128;

    // 0x1414a001d: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5249;

    // 0x1414a002b: adc dil, 0
    rdi = t91;

    // 0x1414a0032: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1414a0039: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6393;

    // 0x1414a0040: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6577;

    // 0x1414a004b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7118;

    // 0x1414a005e: sbb dil, r8b
    rdi = t94;

    // 0x1414a0061: shl dil, 5
    rdi = t95;

    // 0x1414a0065: or dil, bl
    rdi = t96;

    // 0x1414a0068: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2794;

    // 0x1414a006f: mov rdx, r13
    rdx = v7740;

    // 0x1414a0079: movzx ecx, dil
    rcx = t97;

    // 0x1414a007d: or rcx, rdx
    rcx = v7753;

    // 0x1414a008a: mov rsi, rcx
    rsi = v7755;

    // 0x1414a008d: imul rsi, rdi
    rsi = t98;

    // 0x1414a009b: mov r9, r8
    r9 = v7770;

    // 0x1414a00a1: add rsi, r9
    rsi = v7766;

    // 0x1414a00a4: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5451;

    // 0x1414a00ab: imul rsi, rbx
    rsi = t99;

    // 0x1414a00af: add rcx, r9
    rcx = v7755;

    // 0x1414a00b2: sub rcx, rsi
    rcx = t100;

    // 0x1414a00b5: mov rax, qword ptr [rbp - 0x58]
    rax = v5584;

    // 0x1414a00bd: add r14, rsi
    r14 = t101;

    // 0x1414a00c4: mov rdx, r13
    rdx = v7740;

    // 0x1414a00c7: sub rdx, r14
    rdx = t102;

    // 0x1414a00ca: sub rdx, rcx
    rdx = v7839;

    // 0x1414a00cd: add rdx, r8
    rdx = t103;

    // 0x1414a00d4: add r13, r9
    r13 = v7774;

    // 0x1414a00d7: sub r13, rsi
    r13 = t104;

    // 0x1414a00ec: mov rdi, rbx
    rdi = v7790;

    // 0x1414a00ef: imul r11, rbx
    r11 = t105;

    // 0x1414a00fd: add r14, r11
    r14 = t106;

    // 0x1414a0104: mov r10, rdx
    r10 = v7855;

    // 0x1414a0107: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2825;

    // 0x1414a010f: sub r13, rcx
    r13 = v7875;

    // 0x1414a0112: sub r13, r10
    r13 = v7923;

    // 0x1414a0115: mov rax, qword ptr [rbp - 0x38]
    rax = v5812;

    // 0x1414a011d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3101;

    // 0x1414a0124: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3116;

    // 0x1414a012b: sub rsi, r9
    rsi = v7945;

    // 0x1414a0135: mov r12, qword ptr [rbp - 0x20]
    r12 = v6428;

    // 0x1414a0139: imul r12, rsi
    r12 = t107;

    // 0x1414a013d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5567;

    // 0x1414a0141: sub r15, r9
    r15 = v7974;

    // 0x1414a0144: sub r15, r12
    r15 = t108;

    // 0x1414a0147: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5971;

    // 0x1414a0159: imul rdi, r9
    rdi = t109;

    // 0x1414a015d: sub r11, r14
    r11 = v7897;

    // 0x1414a016a: add r8, r11
    r8 = t110;

    // 0x1414a0171: sub r11, r8
    r11 = v8004;

    // 0x1414a0174: add r9, r11
    r9 = t111;

    // 0x1414a017f: sub r11, r9
    r11 = v8026;

    // 0x1414a018c: add r9, r11
    r9 = t112;

    // 0x1414a018f: mov rbx, r11
    rbx = v8057;

    // 0x1414a0192: mov r11, rsi
    r11 = v7992;

    // 0x1414a0199: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6248;

    // 0x1414a019d: or r11, rsi
    r11 = v8083;

    // 0x1414a01a0: sub rdx, r10
    rdx = v7855;

    // 0x1414a01a3: sub rdx, r13
    rdx = v8092;

    // 0x1414a01aa: mov rax, qword ptr [rbp - 0x40]
    rax = v7818;

    // 0x1414a01ae: add rax, rcx
    rax = v8112;

    // 0x1414a01b1: add rax, r10
    rax = v8114;

    // 0x1414a01b4: add rax, r13
    rax = v8122;

    // 0x1414a01b7: mov rcx, rax
    rcx = v8130;

    // 0x1414a01c4: add rax, rcx
    rax = t113;

    // 0x1414a01c7: add rax, rdx
    rax = v8142;

    // 0x1414a01ca: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1414a01d8: mov rax, qword ptr [rbp - 0xb0]
    rax = v3116;

    // 0x1414a01df: add rax, r12
    rax = v7970;

    // 0x1414a01e2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7949;

    // 0x1414a01e9: sub rcx, r12
    rcx = t114;

    // 0x1414a01ec: add rax, r15
    rax = v8173;

    // 0x1414a01ef: sub rcx, r15
    rcx = v8183;

    // 0x1414a01f6: add rcx, rax
    rcx = v8191;

    // 0x1414a0200: mov r12, rdx
    r12 = v8158;

    // 0x1414a0203: mov rax, qword ptr [rbp - 0x60]
    rax = v2825;

    // 0x1414a0207: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5812;

    // 0x1414a021c: imul rcx, rax
    rcx = v8252;

    // 0x1414a022a: imul rdx, rax
    rdx = v8258;

    // 0x1414a025a: add rdx, rax
    rdx = v8292;

    // 0x1414a0265: sub rbx, r9
    rbx = v8075;

    // 0x1414a0272: add rax, rbx
    rax = t115;

    // 0x1414a0279: add rdi, qword ptr [rbp - 0xc0]
    rdi = t116;

    // 0x1414a0280: add rdi, r14
    rdi = v8345;

    // 0x1414a0283: add rdi, r8
    rdi = v8353;

    // 0x1414a0286: add rdi, qword ptr [rbp - 0x10]
    rdi = v8361;

    // 0x1414a028a: add rdi, r9
    rdi = v8369;

    // 0x1414a028d: add rdi, rax
    rdi = v8377;

    // 0x1414a0290: add rdi, qword ptr [rbp - 0x28]
    rdi = t117;

    // 0x1414a029e: add rax, rdi
    rax = t118;

    // 0x1414a02a8: pop rbp
    rbp = v2057;

    // 0x1418603c7: mov rbp, rsp
    rbp = v8424;

    // 0x1418603d1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1418603dd: mov r13, qword ptr [r12 + 0xe8]
    r13 = v7492;

    // 0x1418603e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8304;

    // 0x141860414: mov r9, rdi
    r9 = v8491;

    // 0x14186041a: mov rcx, r9
    rcx = v8495;

    // 0x141860434: add rax, rdx
    rax = v8527;

    // 0x141860441: mov r11, r13
    r11 = v8459;

    // 0x141860444: xor r11, r10
    r11 = t119;

    // 0x141860447: imul r11, r10
    r11 = t120;

    // 0x14186044b: mov rcx, r11
    rcx = v8554;

    // 0x14186044e: shr rcx, 0x3c
    rcx = t121;

    // 0x141860452: mov rdx, r11
    rdx = v8554;

    // 0x141860455: shr rdx, 0x20
    rdx = t122;

    // 0x141860459: shr rdx, cl
    rdx = t123;

    // 0x141860466: mov r14, r13
    r14 = v8459;

    // 0x141860469: xor r14, rbx
    r14 = t124;

    // 0x14186046c: imul r14, rbx
    r14 = t125;

    // 0x141860470: mov rcx, r14
    rcx = v8594;

    // 0x141860473: shr rcx, 0x3c
    rcx = t126;

    // 0x141860477: mov r8, r14
    r8 = v8594;

    // 0x14186047a: shr r8, 0x20
    r8 = t127;

    // 0x14186047e: shr r8, cl
    r8 = t128;

    // 0x141860481: xor rdx, r11
    rdx = t129;

    // 0x141860484: imul rdx, r10
    rdx = t130;

    // 0x141860488: xor r8, r14
    r8 = t131;

    // 0x14186048b: imul r8, rbx
    r8 = t132;

    // 0x14186048f: xor rdx, r8
    rdx = t133;

    // 0x14186049c: xor r10, rdx
    r10 = t134;

    // 0x1418604ad: mov r11, r13
    r11 = v8459;

    // 0x1418604b0: xor r11, rdx
    r11 = t135;

    // 0x1418604b3: imul r11, rdx
    r11 = t136;

    // 0x1418604b7: mov rcx, r11
    rcx = v8683;

    // 0x1418604ba: shr rcx, 0x3c
    rcx = t137;

    // 0x1418604be: mov rbx, r11
    rbx = v8683;

    // 0x1418604c1: shr rbx, 0x20
    rbx = t138;

    // 0x1418604c5: shr rbx, cl
    rbx = t139;

    // 0x1418604c8: xor rbx, r11
    rbx = t140;

    // 0x1418604d0: mov r14, rcx
    r14 = v8721;

    // 0x1418604d7: imul rbx, rdx
    rbx = t141;

    // 0x1418604db: xor rbx, r8
    rbx = t142;

    // 0x1418604e8: xor rcx, rbx
    rcx = t143;

    // 0x1418604eb: or rcx, r10
    rcx = t144;

    // 0x1418604ee: sete dl
    rdx = t145;

    // 0x1418604fb: mov r11, r13
    r11 = v8459;

    // 0x1418604fe: xor r11, r10
    r11 = t146;

    // 0x141860501: imul r11, r10
    r11 = t147;

    // 0x141860505: mov rcx, r11
    rcx = v8781;

    // 0x141860508: shr rcx, 0x3c
    rcx = t148;

    // 0x14186050c: mov rbx, r11
    rbx = v8781;

    // 0x14186050f: shr rbx, 0x20
    rbx = t149;

    // 0x141860513: shr rbx, cl
    rbx = t150;

    // 0x141860516: xor rbx, r11
    rbx = t151;

    // 0x14186051d: imul rbx, r10
    rbx = t152;

    // 0x141860521: xor rbx, r8
    rbx = t153;

    // 0x141860536: sete dl
    rdx = t154;

    // 0x141860542: or rdx, r14
    rdx = v8728;

    // 0x141860561: add rdx, rcx
    rdx = v8895;

    // 0x141860564: imul rdx, qword ptr [r12 + 0xf0]
    rdx = t155;

    // 0x141860574: mov rbx, qword ptr [r12]
    rbx = v7657;

    // 0x14186057c: mov rcx, qword ptr [r12 + 8]
    rcx = v7670;

    // 0x141860585: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7683;

    // 0x14186058e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7187;

    // 0x141860597: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418605a3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1418605ab: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1418605b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8211;

    // 0x1418605e4: mov rcx, rdi
    rcx = v9026;

    // 0x1418605fe: add rax, rdx
    rax = v9058;

    // 0x14186063a: add rdx, rax
    rdx = v9120;

    // 0x141860662: add rcx, rax
    rcx = v9167;

    // 0x141860698: mov rsi, r14
    rsi = v9076;

    // 0x14186069b: xor rsi, rax
    rsi = v9243;

    // 0x1418606a2: mov rcx, rsi
    rcx = v9254;

    // 0x1418606a9: mov rdi, rsi
    rdi = v9254;

    // 0x1418606c0: mov r10, r14
    r10 = v9076;

    // 0x1418606c3: xor r10, r9
    r10 = v9290;

    // 0x1418606ca: mov rcx, r10
    rcx = v9301;

    // 0x1418606d1: mov rsi, r10
    rsi = v9301;

    // 0x1418606f3: mov r10, r14
    r10 = v9076;

    // 0x1418606f6: xor r10, r9
    r10 = v9352;

    // 0x1418606fd: mov rcx, r10
    rcx = v9363;

    // 0x141860704: mov r11, r10
    r11 = v9363;

    // 0x14186073c: mov r10, r14
    r10 = v9076;

    // 0x14186073f: xor r10, rdi
    r10 = v9429;

    // 0x141860746: mov rcx, r10
    rcx = v9440;

    // 0x14186074d: mov r11, r10
    r11 = v9440;

    // 0x141860781: mov r10, r14
    r10 = v9076;

    // 0x141860784: xor r10, r9
    r10 = v9512;

    // 0x14186078b: mov rcx, r10
    rcx = v9523;

    // 0x141860792: mov r11, r10
    r11 = v9523;

    // 0x1418607d7: mov r9, rcx
    r9 = v9610;

    // 0x1418607e4: sub rdx, rax
    rdx = v9623;

    // 0x1418607f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8459;

    // 0x1418607f5: xor rdi, rsi
    rdi = t156;

    // 0x1418607f8: imul rdi, rsi
    rdi = t157;

    // 0x1418607fc: mov rcx, rdi
    rcx = v9644;

    // 0x1418607ff: shr rcx, 0x3c
    rcx = t158;

    // 0x141860803: mov r10, rdi
    r10 = v9644;

    // 0x141860806: shr r10, 0x20
    r10 = t159;

    // 0x14186080a: shr r10, cl
    r10 = t160;

    // 0x141860812: xor r10, rdi
    r10 = t161;

    // 0x141860815: imul r10, rsi
    r10 = t162;

    // 0x141860819: xor r10, r8
    r10 = t163;

    // 0x14186081c: mov rcx, r10
    rcx = v9688;

    // 0x14186081f: sub rcx, rax
    rcx = v9695;

    // 0x141860822: sub rcx, rdx
    rcx = v9697;

    // 0x14186082f: add rsi, rcx
    rsi = t164;

    // 0x141860832: add rax, rbx
    rax = v8920;

    // 0x141860835: add rax, rdx
    rax = v9723;

    // 0x141860842: add rcx, rax
    rcx = t165;

    // 0x14186084a: add rcx, rsi
    rcx = v9741;

    // 0x14186085a: mov rax, r14
    rax = v9076;

    // 0x141860860: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8933;

    // 0x141860864: sub rcx, rax
    rcx = v9798;

    // 0x141860867: or r9, qword ptr [rbp - 0x38]
    r9 = v8871;

    // 0x141860873: add rcx, rax
    rcx = v9791;

    // 0x14186087a: mov rax, qword ptr [rbp - 0x20]
    rax = v8946;

    // 0x14186087e: sub rax, r13
    rax = t166;

    // 0x141860885: add rax, r13
    rax = v8987;

    // 0x14186088c: mov rax, qword ptr [rbp - 0x28]
    rax = v8959;

    // 0x141860890: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9004;

    // 0x141860894: sub rax, rcx
    rax = v9882;

    // 0x14186089b: add rax, rcx
    rax = v9884;

    // 0x1418608a5: mov r15, qword ptr [rbp - 0x80]
    r15 = v8972;

    // 0x1418608a9: or eax, r15d
    rax = t167;

    // 0x1418608ac: lea r8d, [r14 + r15]
    r8 = t168;

    // 0x1418608b0: mov ebx, r8d
    rbx = t168;

    // 0x1418608c0: and ebx, edi
    rbx = t169;

    // 0x1418608c5: mov rcx, r14
    rcx = v9076;

    // 0x1418608d2: mov rdx, r15
    rdx = v9919;

    // 0x1418608d5: shr rdx, 0x1f
    rdx = t170;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    r11 = t171;

    // 0x1418608dd: or ecx, edx
    rcx = t172;

    // 0x1418608e3: seta sil
    rsi = t173;

    // 0x1418608ec: seta al
    rax = t174;

    // 0x1418608f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v9175;

    // 0x1418608fd: mov r12, qword ptr [rbp - 0x70]
    r12 = v9224;

    // 0x141860905: add r11d, esi
    r11 = t175;

    // 0x141860908: mov ebx, r11d
    rbx = t175;

    // 0x14186090b: and ebx, edi
    rbx = t176;

    // 0x14186090d: sub r11d, ecx
    r11 = t177;

    // 0x141860910: sub r11d, eax
    r11 = t178;

    // 0x141860913: and edi, r11d
    rdi = t179;

    // 0x141860916: shl r11, 0x1f
    r11 = t180;

    // 0x14186091a: or r8, r11
    r8 = v10102;

    // 0x14186091d: shr r15, 0x3e
    r15 = t181;

    // 0x141860928: or r11b, r15b
    r11 = t182;

    // 0x14186092e: seta r9b
    r9 = t183;

    // 0x141860932: add edx, esi
    rdx = t184;

    // 0x14186093a: sete dl
    rdx = t185;

    // 0x14186093d: and sil, dl
    rsi = t186;

    // 0x141860940: or sil, r9b
    rsi = t187;

    // 0x141860945: mov r12, qword ptr [rbp - 0x58]
    r12 = v8230;

    // 0x141860949: mov r9, qword ptr [rbp - 0x48]
    r9 = v9753;

    // 0x141860951: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9830;

    // 0x14186095a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9863;

    // 0x141860963: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9898;

    // 0x14186096c: seta dl
    rdx = t188;

    // 0x14186096f: add ecx, eax
    rcx = t189;

    // 0x141860971: neg ecx
    rcx = t190;

    // 0x141860979: sete cl
    rcx = t191;

    // 0x14186097c: add r14b, r15b
    r14 = t182;

    // 0x14186097f: add r14b, sil
    r14 = t192;

    // 0x141860982: and al, cl
    rax = t193;

    // 0x141860984: or al, dl
    rax = t194;

    // 0x141860986: add al, r11b
    rax = t195;

    // 0x141860989: sub r14b, al
    r14 = t196;

    // 0x141860996: and rax, r8
    rax = t197;

    // 0x141860999: movzx ecx, r14b
    rcx = t198;

    // 0x14186099d: shl rcx, 0x3e
    rcx = t199;

    // 0x1418609a1: or rax, rcx
    rax = t200;

    // 0x1418609a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8459;

    // 0x1418609a8: sub rcx, rax
    rcx = t201;

    // 0x1418609ab: mov rdx, qword ptr [rbp - 8]
    rdx = v9808;

    // 0x1418609b3: add rcx, rax
    rcx = v10338;

    // 0x1418609be: mov rax, qword ptr [rbp - 0x98]
    rax = v8905;

    // 0x1418609cd: mov rax, qword ptr [rbp - 0x90]
    rax = v8989;

    // 0x1418609d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9593;

    // 0x1418609d8: sub rax, rcx
    rax = v10393;

    // 0x1418609df: add rax, rcx
    rax = v10395;

    // 0x141860a17: add rax, r10
    rax = t202;

    // 0x141860a1f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8920;

    // 0x141860a23: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8985;

    // 0x141860a2a: add rdx, rsi
    rdx = t203;

    // 0x141860a37: add rcx, rdx
    rcx = t204;

    // 0x141860a3a: add rcx, rax
    rcx = v10486;

    // 0x141860a54: add rax, rsi
    rax = v10474;

    // 0x141860a64: add rcx, r9
    rcx = t205;

    // 0x141860a6e: pop rbp
    rbp = v8419;

    // 0x1404706e8: mov rsp, r12
    rsp = v10189;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10204;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10217;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10230;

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
    r9 = v10361;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10380;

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
    rdx = v10409;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10577;

    // 0x14014ff7b: mov rax, rcx
    rax = v10571;

    // 0x14014ff88: mov r10, rsi
    r10 = v10705;

    // 0x14014ff8b: imul r10, r8
    r10 = t206;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10713;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t207;

    // 0x14014ff96: mov rcx, r10
    rcx = v10713;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t208;

    // 0x14014ff9d: shr rbx, cl
    rbx = t209;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10627;

    // 0x14014ffa3: xor rbx, r10
    rbx = t210;

    // 0x14014ffa6: imul rbx, r8
    rbx = t211;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t212;

    // 0x14014ffb1: or rax, r9
    rax = v10601;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t213;

    // 0x14014ffc9: neg rcx
    rcx = t214;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t215;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t216;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t217;

    // 0x14014fff8: imul rdx, rbx
    rdx = t218;

    // 0x140150003: sub r9, rdx
    r9 = t219;

    // 0x140150006: mov rdx, rax
    rdx = v10769;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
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
    *(uint8_t*)0x7fff001fee77 = t227;
    *(uint8_t*)0x7fff001fee76 = t228;
    *(uint8_t*)0x7fff001fee75 = t229;
    *(uint8_t*)0x7fff001fee74 = t230;
    *(uint8_t*)0x7fff001fee73 = t231;
    *(uint8_t*)0x7fff001fee72 = t232;
    *(uint8_t*)0x7fff001fee71 = t233;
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
    *(uint8_t*)0x7fff001fee97 = t234;
    *(uint8_t*)0x7fff001fee96 = t235;
    *(uint8_t*)0x7fff001fee95 = t236;
    *(uint8_t*)0x7fff001fee94 = t237;
    *(uint8_t*)0x7fff001fee93 = t238;
    *(uint8_t*)0x7fff001fee92 = t239;
    *(uint8_t*)0x7fff001fee91 = t240;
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
    *(uint8_t*)0x7fff001feecf = t241;
    *(uint8_t*)0x7fff001feece = t242;
    *(uint8_t*)0x7fff001feecd = t243;
    *(uint8_t*)0x7fff001feecc = t244;
    *(uint8_t*)0x7fff001feecb = t245;
    *(uint8_t*)0x7fff001feeca = t246;
    *(uint8_t*)0x7fff001feec9 = t247;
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
    *(uint8_t*)0x7fff001fee27 = t248;
    *(uint8_t*)0x7fff001fee26 = t249;
    *(uint8_t*)0x7fff001fee25 = t250;
    *(uint8_t*)0x7fff001fee24 = t251;
    *(uint8_t*)0x7fff001fee23 = t252;
    *(uint8_t*)0x7fff001fee22 = t253;
    *(uint8_t*)0x7fff001fee21 = t254;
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
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef97 = t283;
    *(uint8_t*)0x7fff001fef96 = t284;
    *(uint8_t*)0x7fff001fef95 = t285;
    *(uint8_t*)0x7fff001fef94 = t286;
    *(uint8_t*)0x7fff001fef93 = t287;
    *(uint8_t*)0x7fff001fef92 = t288;
    *(uint8_t*)0x7fff001fef91 = t289;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t290;
    *(uint8_t*)0x7fff001fef9e = t291;
    *(uint8_t*)0x7fff001fef9d = t292;
    *(uint8_t*)0x7fff001fef9c = t293;
    *(uint8_t*)0x7fff001fef9b = t294;
    *(uint8_t*)0x7fff001fef9a = t295;
    *(uint8_t*)0x7fff001fef99 = t296;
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
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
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

    // 0x140443b50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019a90c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019a91d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14149f0b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14149f0d3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x14149f11a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2825;

    // 0x14149f128: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xefe74c88a95af45f;

    // 0x14149f13c: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xefe74c88a95af460;

    // 0x14149f156: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2907;

    // 0x14149f160: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x14149f193: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t304;
    *(uint8_t*)0x7fff001fecee = t305;
    *(uint8_t*)0x7fff001feced = t306;
    *(uint8_t*)0x7fff001fecec = t307;
    *(uint8_t*)0x7fff001feceb = t308;
    *(uint8_t*)0x7fff001fecea = t309;
    *(uint8_t*)0x7fff001fece9 = t310;
    *(uint64_t*)0x7fff001fece8 = v3002;

    // 0x14149f19e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xa0;
    *(uint8_t*)0x7fff001fed6e = 0x6e;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0xf2;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0xe5;
    *(uint64_t*)0x7fff001fed68 = v3020;

    // 0x14149f1aa: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t311;
    *(uint8_t*)0x7fff001feda6 = t312;
    *(uint8_t*)0x7fff001feda5 = t313;
    *(uint8_t*)0x7fff001feda4 = t314;
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint64_t*)0x7fff001feda0 = v3033;

    // 0x14149f1b6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t318;
    *(uint8_t*)0x7fff001fedf6 = t319;
    *(uint8_t*)0x7fff001fedf5 = t320;
    *(uint8_t*)0x7fff001fedf4 = t321;
    *(uint8_t*)0x7fff001fedf3 = t322;
    *(uint8_t*)0x7fff001fedf2 = t323;
    *(uint8_t*)0x7fff001fedf1 = t324;
    *(uint64_t*)0x7fff001fedf0 = v3046;

    // 0x14149f1bf: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t325;
    *(uint8_t*)0x7fff001fecfe = t326;
    *(uint8_t*)0x7fff001fecfd = t327;
    *(uint8_t*)0x7fff001fecfc = t328;
    *(uint8_t*)0x7fff001fecfb = t329;
    *(uint8_t*)0x7fff001fecfa = t330;
    *(uint8_t*)0x7fff001fecf9 = t331;
    *(uint64_t*)0x7fff001fecf8 = v3059;

    // 0x14149f1ce: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3072;

    // 0x14149f1dd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t332;
    *(uint8_t*)0x7fff001fecf6 = t333;
    *(uint8_t*)0x7fff001fecf5 = t334;
    *(uint8_t*)0x7fff001fecf4 = t335;
    *(uint8_t*)0x7fff001fecf3 = t336;
    *(uint8_t*)0x7fff001fecf2 = t337;
    *(uint8_t*)0x7fff001fecf1 = t338;
    *(uint64_t*)0x7fff001fecf0 = v3085;

    // 0x14149f1e4: mov r8d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t339;

    // 0x14149f1f4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t340;
    *(uint8_t*)0x7fff001fed9e = t341;
    *(uint8_t*)0x7fff001fed9d = t342;
    *(uint8_t*)0x7fff001fed9c = t343;
    *(uint8_t*)0x7fff001fed9b = t344;
    *(uint8_t*)0x7fff001fed9a = t345;
    *(uint8_t*)0x7fff001fed99 = t346;
    *(uint64_t*)0x7fff001fed98 = v3101;

    // 0x14149f223: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v2849;

    // 0x14149f242: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2973;

    // 0x14149f287: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3254;

    // 0x14149f29e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3284;

    // 0x14149f2c7: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x14149f31e: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3213;

    // 0x14149f362: mov dword ptr [rbp - 0xa0], r9d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x14149f3a4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14149f3ab: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3614;

    // 0x14149f41d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3116;

    // 0x14149f468: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3827;

    // 0x14149f475: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x14149f4b6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14149f4bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3945;

    // 0x14149f531: cmp r15, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x14149f538: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t348;
    *(uint8_t*)0x7fff001fee2f = t348;

    // 0x14149f549: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t349;
    *(uint8_t*)0x7fff001fed1e = t350;
    *(uint8_t*)0x7fff001fed1d = t351;
    *(uint8_t*)0x7fff001fed1c = t352;
    *(uint8_t*)0x7fff001fed1b = t280;
    *(uint8_t*)0x7fff001fed1a = t281;
    *(uint8_t*)0x7fff001fed19 = t282;
    *(uint64_t*)0x7fff001fed18 = v3099;

    // 0x14149f57c: cmp r12, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x14149f583: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t354;
    *(uint8_t*)0x7fff001fee2e = t354;

    // 0x14149f5b3: mov eax, edi
    *(bytes<0>*)<sym> = t355;

    // 0x14149f5c2: cmp r12, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x14149f5d9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4261;

    // 0x14149f5e0: movzx eax, al
    *(bytes<0>*)<sym> = t357;
    *(bytes<0>*)<sym> = t358;

    // 0x14149f5e3: and eax, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x14149f5e5: or eax, r11d
    *(bytes<0>*)<sym> = t360;

    // 0x14149f5eb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t361;
    *(uint8_t*)0x7fff001fedae = t362;
    *(uint8_t*)0x7fff001fedad = t363;
    *(uint8_t*)0x7fff001fedac = t364;
    *(uint8_t*)0x7fff001fedab = t365;
    *(uint8_t*)0x7fff001fedaa = t366;
    *(uint8_t*)0x7fff001feda9 = t367;
    *(uint64_t*)0x7fff001feda8 = v4287;

    // 0x14149f600: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4311;

    // 0x14149f6b1: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4508;

    // 0x14149f6cf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4548;

    // 0x14149f6dd: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t368;
    *(uint8_t*)0x7fff001fedce = t369;
    *(uint8_t*)0x7fff001fedcd = t370;
    *(uint8_t*)0x7fff001fedcc = t371;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v4568;

    // 0x14149f735: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4677;

    // 0x14149f747: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4699;

    // 0x14149f76e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v4763;

    // 0x14149f7b2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v4849;

    // 0x14149f7eb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t386;
    *(uint8_t*)0x7fff001fed4e = t387;
    *(uint8_t*)0x7fff001fed4d = t388;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint64_t*)0x7fff001fed48 = v4929;

    // 0x14149f827: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t393;
    *(uint8_t*)0x7fff001fed46 = t394;
    *(uint8_t*)0x7fff001fed45 = t395;
    *(uint8_t*)0x7fff001fed44 = t396;
    *(uint8_t*)0x7fff001fed43 = t397;
    *(uint8_t*)0x7fff001fed42 = t398;
    *(uint8_t*)0x7fff001fed41 = t399;
    *(uint64_t*)0x7fff001fed40 = v5009;

    // 0x14149f888: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t400;
    *(uint8_t*)0x7fff001fedc6 = t401;
    *(uint8_t*)0x7fff001fedc5 = t402;
    *(uint8_t*)0x7fff001fedc4 = t403;
    *(uint8_t*)0x7fff001fedc3 = t404;
    *(uint8_t*)0x7fff001fedc2 = t405;
    *(uint8_t*)0x7fff001fedc1 = t406;
    *(uint64_t*)0x7fff001fedc0 = v5128;

    // 0x14149f900: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x10;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v5249;

    // 0x14149f98e: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14149f9b4: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t407;
    *(uint8_t*)0x7fff001fedae = t408;
    *(uint8_t*)0x7fff001fedad = t409;
    *(uint8_t*)0x7fff001fedac = t410;
    *(uint8_t*)0x7fff001fedab = t411;
    *(uint8_t*)0x7fff001fedaa = t412;
    *(uint8_t*)0x7fff001feda9 = t413;
    *(uint64_t*)0x7fff001feda8 = v5451;

    // 0x14149fa00: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe595e8a9ed67522d;

    // 0x14149fa15: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5567;

    // 0x14149fa26: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5584;

    // 0x14149fab0: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5746;

    // 0x14149fae2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5812;

    // 0x14149fb66: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5971;

    // 0x14149fb6e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5989;

    // 0x14149fb85: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x77e38c1de3a03ade;

    // 0x14149fbce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbba87c1c5848fbb0;

    // 0x14149fc27: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x50e0b50349da0958;

    // 0x14149fc60: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0xb2;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0xbe;
    *(uint8_t*)0x7fff001fed54 = 0xda;
    *(uint8_t*)0x7fff001fed53 = 0xa2;
    *(uint8_t*)0x7fff001fed52 = 0x84;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v6266;

    // 0x14149fcab: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6248;

    // 0x14149fcb6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v6393;

    // 0x14149fccd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t425;
    *(uint8_t*)0x7fff001fee12 = t426;
    *(uint8_t*)0x7fff001fee11 = t427;
    *(uint64_t*)0x7fff001fee10 = v6428;

    // 0x14149fd43: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t428;
    *(uint8_t*)0x7fff001feda6 = t429;
    *(uint8_t*)0x7fff001feda5 = t430;
    *(uint8_t*)0x7fff001feda4 = t431;
    *(uint8_t*)0x7fff001feda3 = t432;
    *(uint8_t*)0x7fff001feda2 = t433;
    *(uint8_t*)0x7fff001feda1 = t434;
    *(uint64_t*)0x7fff001feda0 = v6577;

    // 0x14149fd8c: mov dword ptr [rbp - 0x68], r8d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14149fdaa: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x325824;

    // 0x14149fdb7: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14149fdd2: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x15d723;

    // 0x14149fdfb: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14149fe09: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14149fe2b: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x15d723;

    // 0x14149fe6e: mov dword ptr [rax + r10], ecx
    *(uint8_t*)0x7fff001fece3 = t280;
    *(uint8_t*)0x7fff001fece2 = t281;
    *(uint8_t*)0x7fff001fece1 = t282;
    *(uint32_t*)0x7fff001fece0 = v3098;

    // 0x14149febd: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t435;
    *(uint8_t*)0x7fff001fedf6 = t436;
    *(uint8_t*)0x7fff001fedf5 = t437;
    *(uint8_t*)0x7fff001fedf4 = t438;
    *(uint8_t*)0x7fff001fedf3 = t439;
    *(uint8_t*)0x7fff001fedf2 = t440;
    *(uint8_t*)0x7fff001fedf1 = t441;
    *(uint64_t*)0x7fff001fedf0 = v7118;

    // 0x14149ff29: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14149ff3e: cmp edx, edi
    *(bytes<0>*)<sym> = 0xffea2800;

    // 0x14149ff4b: test r8d, 0x3ff801
    *(bytes<0>*)<sym> = 0x2a2800;

    // 0x14149ff5a: cmp edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x800;

    // 0x14149ffeb: lea edi, [rsi + r8]
    *(bytes<0>*)<sym> = t442;

    // 0x14149fffe: cmp sil, dil
    *(bytes<0>*)<sym> = t443;

    // 0x1414a0008: cmp bl, r8b
    *(bytes<0>*)<sym> = t444;

    // 0x1414a0024: mov qword ptr [r9 + r15], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x10;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v7618;

    // 0x1414a0028: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414a002f: cmp dl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414a003d: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v7657;

    // 0x1414a0047: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
    *(uint64_t*)0x7fff001fee48 = v7670;

    // 0x1414a004f: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t459;
    *(uint8_t*)0x7fff001fee76 = t460;
    *(uint8_t*)0x7fff001fee75 = t461;
    *(uint8_t*)0x7fff001fee74 = t462;
    *(uint8_t*)0x7fff001fee73 = t463;
    *(uint8_t*)0x7fff001fee72 = t464;
    *(uint8_t*)0x7fff001fee71 = t465;
    *(uint64_t*)0x7fff001fee70 = v7683;

    // 0x1414a0053: mov qword ptr [rdx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t466;
    *(uint8_t*)0x7fff001fee96 = t467;
    *(uint8_t*)0x7fff001fee95 = t468;
    *(uint8_t*)0x7fff001fee94 = t469;
    *(uint8_t*)0x7fff001fee93 = t470;
    *(uint8_t*)0x7fff001fee92 = t471;
    *(uint8_t*)0x7fff001fee91 = t472;
    *(uint64_t*)0x7fff001fee90 = v7187;

    // 0x1414a0057: mov qword ptr [rdx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v7492;

    // 0x1414a0079: movzx ecx, dil
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x1414a00c0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t482;
    *(uint8_t*)0x7fff001fedf6 = t483;
    *(uint8_t*)0x7fff001fedf5 = t484;
    *(uint8_t*)0x7fff001fedf4 = t485;
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint64_t*)0x7fff001fedf0 = v7818;

    // 0x1414a012e: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t489;
    *(uint8_t*)0x7fff001fed9e = t490;
    *(uint8_t*)0x7fff001fed9d = t491;
    *(uint8_t*)0x7fff001fed9c = t492;
    *(uint8_t*)0x7fff001fed9b = t493;
    *(uint8_t*)0x7fff001fed9a = t494;
    *(uint8_t*)0x7fff001fed99 = t495;
    *(uint64_t*)0x7fff001fed98 = v7949;

    // 0x1414a017b: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8042;

    // 0x1414a01d1: mov qword ptr [rdx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v8150;

    // 0x1414a01f9: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v8211;

    // 0x1414a025d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8304;

    // 0x1418603c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t510;
    *(uint8_t*)0x7fff001fee36 = t511;
    *(uint8_t*)0x7fff001fee35 = t512;
    *(uint8_t*)0x7fff001fee34 = t513;
    *(uint8_t*)0x7fff001fee33 = t514;
    *(uint8_t*)0x7fff001fee32 = t515;
    *(uint8_t*)0x7fff001fee31 = t516;
    *(uint64_t*)0x7fff001fee30 = v8419;

    // 0x1418603d9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8446;

    // 0x141860406: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf96bb553ed8299a8;

    // 0x1418604a9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v8459;

    // 0x1418604d3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8721;

    // 0x14186052e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t524;

    // 0x14186053e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8853;

    // 0x141860545: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8871;

    // 0x14186056d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t525;
    *(uint8_t*)0x7fff001fed9e = t526;
    *(uint8_t*)0x7fff001fed9d = t527;
    *(uint8_t*)0x7fff001fed9c = t528;
    *(uint8_t*)0x7fff001fed9b = t529;
    *(uint8_t*)0x7fff001fed9a = t530;
    *(uint8_t*)0x7fff001fed99 = t531;
    *(uint64_t*)0x7fff001fed98 = v8905;

    // 0x141860578: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t532;
    *(uint8_t*)0x7fff001fedd6 = t533;
    *(uint8_t*)0x7fff001fedd5 = t534;
    *(uint8_t*)0x7fff001fedd4 = t535;
    *(uint8_t*)0x7fff001fedd3 = t536;
    *(uint8_t*)0x7fff001fedd2 = t537;
    *(uint8_t*)0x7fff001fedd1 = t538;
    *(uint64_t*)0x7fff001fedd0 = v8920;

    // 0x141860581: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t539;
    *(uint8_t*)0x7fff001fee1e = t540;
    *(uint8_t*)0x7fff001fee1d = t541;
    *(uint8_t*)0x7fff001fee1c = t542;
    *(uint8_t*)0x7fff001fee1b = t543;
    *(uint8_t*)0x7fff001fee1a = t544;
    *(uint8_t*)0x7fff001fee19 = t545;
    *(uint64_t*)0x7fff001fee18 = v8933;

    // 0x14186058a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t546;
    *(uint8_t*)0x7fff001fee16 = t547;
    *(uint8_t*)0x7fff001fee15 = t548;
    *(uint8_t*)0x7fff001fee14 = t549;
    *(uint8_t*)0x7fff001fee13 = t550;
    *(uint8_t*)0x7fff001fee12 = t551;
    *(uint8_t*)0x7fff001fee11 = t552;
    *(uint64_t*)0x7fff001fee10 = v8946;

    // 0x141860593: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t553;
    *(uint8_t*)0x7fff001fee0e = t554;
    *(uint8_t*)0x7fff001fee0d = t555;
    *(uint8_t*)0x7fff001fee0c = t556;
    *(uint8_t*)0x7fff001fee0b = t557;
    *(uint8_t*)0x7fff001fee0a = t558;
    *(uint8_t*)0x7fff001fee09 = t559;
    *(uint64_t*)0x7fff001fee08 = v8959;

    // 0x14186059f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t560;
    *(uint8_t*)0x7fff001fedb6 = t561;
    *(uint8_t*)0x7fff001fedb5 = t562;
    *(uint8_t*)0x7fff001fedb4 = t563;
    *(uint8_t*)0x7fff001fedb3 = t564;
    *(uint8_t*)0x7fff001fedb2 = t565;
    *(uint8_t*)0x7fff001fedb1 = t566;
    *(uint64_t*)0x7fff001fedb0 = v8972;

    // 0x1418605bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t567;
    *(uint8_t*)0x7fff001feda6 = t568;
    *(uint8_t*)0x7fff001feda5 = t569;
    *(uint8_t*)0x7fff001feda4 = t570;
    *(uint8_t*)0x7fff001feda3 = t571;
    *(uint8_t*)0x7fff001feda2 = t572;
    *(uint8_t*)0x7fff001feda1 = t573;
    *(uint64_t*)0x7fff001feda0 = v8989;

    // 0x1418605d0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9004;

    // 0x141860630: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8985;

    // 0x141860665: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xd9;
    *(uint8_t*)0x7fff001fee26 = 0xfe;
    *(uint8_t*)0x7fff001fee25 = 0xe4;
    *(uint8_t*)0x7fff001fee24 = 0x33;
    *(uint8_t*)0x7fff001fee23 = 0x23;
    *(uint8_t*)0x7fff001fee22 = 0x76;
    *(uint8_t*)0x7fff001fee21 = 0x84;
    *(uint64_t*)0x7fff001fee20 = v9175;

    // 0x141860676: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x9b;
    *(uint8_t*)0x7fff001fede6 = 0x3b;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0xa;
    *(uint8_t*)0x7fff001fede3 = 0x5a;
    *(uint8_t*)0x7fff001fede2 = 0xbe;
    *(uint8_t*)0x7fff001fede1 = 0x9d;
    *(uint64_t*)0x7fff001fede0 = v8461;

    // 0x14186068a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x14;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v9224;

    // 0x1418607b0: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8230;

    // 0x1418607b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7e8e2d2705d0ec6c;

    // 0x1418607c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9593;

    // 0x14186084d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t574;
    *(uint8_t*)0x7fff001fedee = t575;
    *(uint8_t*)0x7fff001feded = t576;
    *(uint8_t*)0x7fff001fedec = t577;
    *(uint8_t*)0x7fff001fedeb = t578;
    *(uint8_t*)0x7fff001fedea = t579;
    *(uint8_t*)0x7fff001fede9 = t580;
    *(uint64_t*)0x7fff001fede8 = v9753;

    // 0x14186086b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9808;

    // 0x141860876: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9830;

    // 0x141860888: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t581;
    *(uint8_t*)0x7fff001fee16 = t582;
    *(uint8_t*)0x7fff001fee15 = t583;
    *(uint8_t*)0x7fff001fee14 = t584;
    *(uint8_t*)0x7fff001fee13 = t585;
    *(uint8_t*)0x7fff001fee12 = t586;
    *(uint8_t*)0x7fff001fee11 = t587;
    *(uint64_t*)0x7fff001fee10 = v9863;

    // 0x14186089e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9898;

    // 0x1418608a9: or eax, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x1418608ac: lea r8d, [r14 + r15]
    *(bytes<0>*)<sym> = t588;

    // 0x1418608c0: and ebx, edi
    *(bytes<0>*)<sym> = t589;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t590;

    // 0x1418608dd: or ecx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1418608e1: cmp eax, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x1418608e9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x141860901: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10044;

    // 0x141860905: add r11d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x14186090b: and ebx, edi
    *(bytes<0>*)<sym> = t593;

    // 0x14186090d: sub r11d, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x141860910: sub r11d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x141860913: and edi, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x14186092b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t597;

    // 0x141860932: add edx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x141860934: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t599;

    // 0x141860943: cmp edi, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x14186094d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t601;
    *(uint8_t*)0x7fff001fee46 = t602;
    *(uint8_t*)0x7fff001fee45 = t603;
    *(uint8_t*)0x7fff001fee44 = t604;
    *(uint8_t*)0x7fff001fee43 = t605;
    *(uint8_t*)0x7fff001fee42 = t606;
    *(uint8_t*)0x7fff001fee41 = t607;
    *(uint64_t*)0x7fff001fee40 = v10191;

    // 0x141860955: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10204;

    // 0x14186095e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t608;
    *(uint8_t*)0x7fff001fee76 = t609;
    *(uint8_t*)0x7fff001fee75 = t610;
    *(uint8_t*)0x7fff001fee74 = t611;
    *(uint8_t*)0x7fff001fee73 = t612;
    *(uint8_t*)0x7fff001fee72 = t613;
    *(uint8_t*)0x7fff001fee71 = t614;
    *(uint64_t*)0x7fff001fee70 = v10217;

    // 0x141860967: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v10230;

    // 0x14186096f: add ecx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x141860971: neg ecx
    *(bytes<0>*)<sym> = t616;

    // 0x141860973: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t617;

    // 0x141860999: movzx ecx, r14b
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x1418609b6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t620;
    *(uint8_t*)0x7fff001fef2e = t621;
    *(uint8_t*)0x7fff001fef2d = t622;
    *(uint8_t*)0x7fff001fef2c = t623;
    *(uint8_t*)0x7fff001fef2b = t624;
    *(uint8_t*)0x7fff001fef2a = t625;
    *(uint8_t*)0x7fff001fef29 = t626;
    *(uint64_t*)0x7fff001fef28 = v10361;

    // 0x1418609c5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t627;
    *(uint8_t*)0x7fff001fef36 = t628;
    *(uint8_t*)0x7fff001fef35 = t629;
    *(uint8_t*)0x7fff001fef34 = t630;
    *(uint8_t*)0x7fff001fef33 = t631;
    *(uint8_t*)0x7fff001fef32 = t632;
    *(uint8_t*)0x7fff001fef31 = t633;
    *(uint64_t*)0x7fff001fef30 = v10380;

    // 0x1418609e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10409;

    // 0x141860a05: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10439;

    // 0x141860a3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t634;
    *(uint8_t*)0x7fff001fefe6 = t635;
    *(uint8_t*)0x7fff001fefe5 = t636;
    *(uint8_t*)0x7fff001fefe4 = t637;
    *(uint8_t*)0x7fff001fefe3 = t638;
    *(uint8_t*)0x7fff001fefe2 = t639;
    *(uint8_t*)0x7fff001fefe1 = t640;
    *(uint64_t*)0x7fff001fefe0 = v10494;

    // 0x1404706eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404706f0;

    // 0x1404706f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404706fc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10583;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v10591;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t648;
    *(uint8_t*)0x7fff001fefe6 = t649;
    *(uint8_t*)0x7fff001fefe5 = t650;
    *(uint8_t*)0x7fff001fefe4 = t651;
    *(uint8_t*)0x7fff001fefe3 = t652;
    *(uint8_t*)0x7fff001fefe2 = t653;
    *(uint8_t*)0x7fff001fefe1 = t654;
    *(uint64_t*)0x7fff001fefe0 = v10623;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v10621;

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
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;
```
