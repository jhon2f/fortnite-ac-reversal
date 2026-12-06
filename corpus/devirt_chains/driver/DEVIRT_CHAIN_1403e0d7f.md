# Devirtualized pseudocode — chain driver_1403e0d7f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e0d7f` |
| seed | `0xb194b416297fa84a` |
| insns_emulated | `4000` |
| expected_insns | `7174` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141e21239` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3635 |
| raw mem_writes | 2452 |
| stmts after lifting | 6087 |
| constant-only writes before fold | 4435 |
| constant-only writes after fold  | 4435 |
| byte-stores coalesced | 258 |
| stmts killed by DCE | 3080 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x3936d9a2b4b8b34b
   rcx = 0x9
   rdx = 0xffffffff
   r12 = 0xa4a2716e8aa72319
   r13 = 0x0
   rsp = 0x7fff001fea70
   rip = 0x141e2123d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2816)
    t4 = zext<?>(v2819)
    t5 = (v2827 >> 0x1e)
    t6 = zext<?>(v2836)
    t7 = zext<?>(v2839)
    t8 = concat(0x0, ((v2863 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2871)
   t10 = (v2885 << 0x1e)
   t11 = (v2820 | v2887)
   t12 = (v2901 >> 0x3c)
   t13 = concat(extract<63:8>(v2872), ((v2926 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2863 == 1) ? 0x1 : 0x0) & ((v2926 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2863 == 1) ? 0x1 : 0x0) & ((v2926 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2914)))
   t16 = zext<?>(v2959)
   t17 = (v2960 << 0x3c)
   t18 = (v2894 & v2969)
   t19 = (v2971 | v2962)
   t20 = (v3058 - v2978)
   t21 = (v3664 - v2978)
   t22 = zext<?>(v3709)
   t23 = zext<?>(v3714)
   t24 = zext<?>(v3730)
   t25 = zext<?>(v3733)
   t26 = (v3734 << 0x1e)
   t27 = (v3715 | v3744)
   t28 = zext<?>(v3758)
   t29 = zext<?>(v3774)
   t30 = concat(extract<63:8>(v3775), (extract<7:0>(v2945) + zext<?>(v3768)))
   t31 = zext<?>(v3786)
   t32 = (v3787 << 0x3c)
   t33 = (v3751 & v3796)
   t34 = (v3798 | v3789)
   t35 = (v3866 - v3805)
   t36 = concat(extract<63:8>(v2829), 0x1)
   t37 = concat(extract<63:8>(v2829), 0x0)
   t38 = zext<?>(v4795)
   t39 = zext<?>(v4806)
   t40 = concat(0x0, (((~(v4823) & ~(v4827)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4839)
   t42 = zext<?>(v4852)
   t43 = (v4855 << 0x1e)
   t44 = (v4807 | v4857)
   t45 = zext<?>(v4873)
   t46 = concat(extract<63:8>(v2829), (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))
   t47 = concat(extract<63:8>(v4842), ((v4911 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, ((((~(v4823) & ~(v4827)) == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, (((((~(v4823) & ~(v4827)) == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)) | (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, ((((((~(v4823) & ~(v4827)) == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)) | (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0)) + v2955))
   t51 = zext<?>(v4938)
   t52 = (v4939 << 0x3c)
   t53 = (v4864 & v4959)
   t54 = (v4961 | v4952)
   t55 = (v4977 - v4968)
   t56 = (v4995 - v4968)
   t57 = zext<?>(v5268)
   t58 = zext<?>(v5271)
   t59 = zext<?>(v5282)
   t60 = concat(0x0, ((v5299 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5307)
   t62 = (v5310 << 0x1e)
   t63 = (v5283 | v5312)
   t64 = concat(extract<63:8>(v5308), ((v5331 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((v5299 == 1) ? 0x1 : 0x0) & ((v5331 == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, ((((v5299 == 1) ? 0x1 : 0x0) & ((v5331 == 1) ? 0x1 : 0x0)) + v4937))
   t67 = zext<?>(v5353)
   t68 = (v5354 << 0x3c)
   t69 = (v5319 & v5211)
   t70 = (v5363 | v5356)
   t71 = (v5379 - v5370)
   t72 = (v5395 - v5370)
   t73 = zext<?>(v5444)
   t74 = zext<?>(v5447)
   t75 = zext<?>(v5458)
   t76 = concat(0x0, ((v5475 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5483)
   t78 = (v5492 << 0x1e)
   t79 = (v5459 | v5494)
   t80 = concat(extract<63:8>(v5494), ((v5513 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v5475 == 1) ? 0x1 : 0x0) & ((v5513 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, ((((v5475 == 1) ? 0x1 : 0x0) & ((v5513 == 1) ? 0x1 : 0x0)) + v4937))
   t83 = zext<?>(v5533)
   t84 = (v5534 << 0x3c)
   t85 = (v5501 & v5543)
   t86 = (v5545 | v5536)
   t87 = (v5559 - v5552)
   t88 = (v5573 - v5552)
   t89 = (v5624 - v5628)
   t90 = zext<?>(v5928)
   t91 = zext<?>(v5933)
   t92 = concat(0x0, ((v5950 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5960)
   t94 = (v5969 << 0x1e)
   t95 = (v5934 | v5971)
   t96 = concat(extract<63:8>(v5971), ((v5990 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((v5950 == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((v5950 == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)) + v2955))
   t99 = (v5978 & v6009)
  t100 = zext<?>(v6019)
  t101 = (v6020 << 0x3c)
  t102 = (v6011 | v6022)
  t103 = (v5626 - v6029)
  t104 = (v13699 - v13701)
  t105 = (v15347 * v15681)
  t106 = (v15683 + v15687)
  t107 = (v15687 + v15681)
  t108 = (v15750 - v15738)
  t109 = (v15758 + v15738)
  t110 = (v15774 + v15791)
  t111 = (v15901 * v15903)
  t112 = (v15915 * v15911)
  t113 = (v15917 + v15905)
  t114 = (v15929 * v15911)
  t115 = (v15935 * v15903)
  t116 = (v15941 * v15903)
  t117 = (v15937 + v15931)
  t118 = (v15943 + v15931)
  t119 = (v15983 + v15967)
  t120 = (v21962 * v21964)
  t121 = (v21978 * v21974)
  t122 = (v21980 + v21966)
  t123 = (v21992 * v21974)
  t124 = (v21998 * v21964)
  t125 = (v22004 * v21964)
  t126 = (v22000 + v21994)
  t127 = (v22006 + v21994)
  t128 = (v22048 + v22030)
  t129 = (v22102 * v22104)
  t130 = (v22118 * v22112)
  t131 = (v22120 + v22106)
  t132 = (v22132 * v22116)
  t133 = (v22138 * v22112)
  t134 = (v22140 + v22134)
  t135 = (v22159 + v22124)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2050)
  t144 = extract<55:48>(v2050)
  t145 = extract<47:40>(v2050)
  t146 = extract<39:32>(v2050)
  t147 = extract<31:24>(v2050)
  t148 = extract<23:16>(v2050)
  t149 = extract<15:8>(v2050)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2058)
  t158 = extract<55:48>(v2058)
  t159 = extract<47:40>(v2058)
  t160 = extract<39:32>(v2058)
  t161 = extract<31:24>(v2058)
  t162 = extract<23:16>(v2058)
  t163 = extract<15:8>(v2058)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2051)
  t172 = extract<55:48>(v2051)
  t173 = extract<47:40>(v2051)
  t174 = extract<39:32>(v2051)
  t175 = extract<31:24>(v2051)
  t176 = extract<23:16>(v2051)
  t177 = extract<15:8>(v2051)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
  t199 = extract<63:56>(v2403)
  t200 = extract<55:48>(v2403)
  t201 = extract<47:40>(v2403)
  t202 = extract<39:32>(v2403)
  t203 = extract<31:24>(v2403)
  t204 = extract<23:16>(v2403)
  t205 = extract<15:8>(v2403)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<31:0>(v2792)
  t221 = (v2796 & 0x3fffffff)
  t222 = extract<31:24>(v2799)
  t223 = extract<23:16>(v2799)
  t224 = extract<15:8>(v2799)
  t225 = extract<31:0>((v2792 + v2814))
  t226 = (v2816 & 0x3fffffff)
  t227 = extract<31:0>(v2829)
  t228 = (v2836 & 0x3fffffff)
  t229 = extract<31:24>(v2839)
  t230 = extract<23:16>(v2839)
  t231 = extract<15:8>(v2839)
  t232 = (v2819 - 0x480)
  t233 = extract<31:0>((v2869 + v2829))
  t234 = extract<63:56>(v2829)
  t235 = extract<55:48>(v2829)
  t236 = extract<47:40>(v2829)
  t237 = extract<39:32>(v2829)
  t238 = extract<31:24>(v2829)
  t239 = extract<23:16>(v2829)
  t240 = extract<15:8>(v2829)
  t241 = extract<63:56>(v2792)
  t242 = extract<55:48>(v2792)
  t243 = extract<47:40>(v2792)
  t244 = extract<39:32>(v2792)
  t245 = extract<31:24>(v2792)
  t246 = extract<23:16>(v2792)
  t247 = extract<15:8>(v2792)
  t248 = (v2871 & 0x3fffffff)
  t249 = extract<63:56>(v2914)
  t250 = extract<55:48>(v2914)
  t251 = extract<47:40>(v2914)
  t252 = extract<39:32>(v2914)
  t253 = extract<31:24>(v2914)
  t254 = extract<23:16>(v2914)
  t255 = extract<15:8>(v2914)
  t256 = ((((v2863 == 1) ? 0x1 : 0x0) & ((v2926 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2914))
  t257 = zext<?>(v2958)
  t258 = extract<63:56>(v3142)
  t259 = extract<55:48>(v3142)
  t260 = extract<47:40>(v3142)
  t261 = extract<39:32>(v3142)
  t262 = extract<31:24>(v3142)
  t263 = extract<23:16>(v3142)
  t264 = extract<15:8>(v3142)
  t265 = extract<63:56>(v3168)
  t266 = extract<55:48>(v3168)
  t267 = extract<47:40>(v3168)
  t268 = extract<39:32>(v3168)
  t269 = extract<31:24>(v3168)
  t270 = extract<23:16>(v3168)
  t271 = extract<15:8>(v3168)
  t272 = extract<63:56>(v3207)
  t273 = extract<55:48>(v3207)
  t274 = extract<47:40>(v3207)
  t275 = extract<39:32>(v3207)
  t276 = extract<31:24>(v3207)
  t277 = extract<23:16>(v3207)
  t278 = extract<15:8>(v3207)
  t279 = extract<63:56>(v3220)
  t280 = extract<55:48>(v3220)
  t281 = extract<47:40>(v3220)
  t282 = extract<39:32>(v3220)
  t283 = extract<31:24>(v3220)
  t284 = extract<23:16>(v3220)
  t285 = extract<15:8>(v3220)
  t286 = extract<63:56>(v3233)
  t287 = extract<55:48>(v3233)
  t288 = extract<47:40>(v3233)
  t289 = extract<39:32>(v3233)
  t290 = extract<31:24>(v3233)
  t291 = extract<23:16>(v3233)
  t292 = extract<15:8>(v3233)
  t293 = extract<63:56>(v3246)
  t294 = extract<55:48>(v3246)
  t295 = extract<47:40>(v3246)
  t296 = extract<39:32>(v3246)
  t297 = extract<31:24>(v3246)
  t298 = extract<23:16>(v3246)
  t299 = extract<15:8>(v3246)
  t300 = extract<63:56>(v3259)
  t301 = extract<55:48>(v3259)
  t302 = extract<47:40>(v3259)
  t303 = extract<39:32>(v3259)
  t304 = extract<31:24>(v3259)
  t305 = extract<23:16>(v3259)
  t306 = extract<15:8>(v3259)
  t307 = extract<31:0>((0x482 + v2792))
  t308 = (v3709 & 0x3fffffff)
  t309 = (v3714 - v2799)
  t310 = (v3730 + zext<?>(v3724))
  t311 = (v3733 & 0x3fffffff)
  t312 = (v3758 - v2839)
  t313 = extract<31:0>(v2945)
  t314 = (extract<7:0>(v2945) + zext<?>(v3768))
  t315 = zext<?>(v3785)
  t316 = extract<63:56>(v3805)
  t317 = extract<55:48>(v3805)
  t318 = extract<47:40>(v3805)
  t319 = extract<39:32>(v3805)
  t320 = extract<31:24>(v3805)
  t321 = extract<23:16>(v3805)
  t322 = extract<15:8>(v3805)
  t323 = extract<63:56>(v3879)
  t324 = extract<55:48>(v3879)
  t325 = extract<47:40>(v3879)
  t326 = extract<39:32>(v3879)
  t327 = extract<31:24>(v3879)
  t328 = extract<23:16>(v3879)
  t329 = extract<15:8>(v3879)
  t330 = (extract<31:0>(v4793) + 0x24)
  t331 = (v4795 & 0x3fffffff)
  t332 = (v2799 - v4806)
  t333 = extract<31:0>(v4829)
  t334 = extract<31:0>((v4842 + v4850))
  t335 = (v4852 & 0x3fffffff)
  t336 = (v2839 - v4873)
  t337 = ((((((~(v4823) & ~(v4827)) == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)) | (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0)) + v2955)
  t338 = zext<?>(v4937)
  t339 = extract<63:56>(v4939)
  t340 = extract<55:48>(v4939)
  t341 = extract<47:40>(v4939)
  t342 = extract<39:32>(v4939)
  t343 = extract<31:24>(v4938)
  t344 = extract<23:16>(v4938)
  t345 = extract<15:8>(v4938)
  t346 = extract<31:0>((v5266 + v4785))
  t347 = (v5268 + 0x4)
  t348 = (v5271 & 0x3fffffff)
  t349 = (v5282 - 0x4)
  t350 = extract<31:0>((v4853 + v5305))
  t351 = (v5307 & 0x3fffffff)
  t352 = ((((v5299 == 1) ? 0x1 : 0x0) & ((v5331 == 1) ? 0x1 : 0x0)) + v4937)
  t353 = zext<?>(v5352)
  t354 = (v5444 + 0x14)
  t355 = (v5447 & 0x3fffffff)
  t356 = (v5458 - 0x14)
  t357 = (v4852 + extract<31:0>(v5481))
  t358 = (v5483 & 0x3fffffff)
  t359 = ((((v5475 == 1) ? 0x1 : 0x0) & ((v5513 == 1) ? 0x1 : 0x0)) + v4937)
  t360 = zext<?>(v5532)
  t361 = extract<31:0>((v5266 + v5926))
  t362 = (v5928 & 0x3fffffff)
  t363 = (v5933 - 0x484)
  t364 = (extract<31:0>(v5958) + extract<31:0>(v5956))
  t365 = (v5960 & 0x3fffffff)
  t366 = ((((v5950 == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)) + v2955)
  t367 = zext<?>(v6018)
  t368 = extract<63:56>(v6029)
  t369 = extract<55:48>(v6029)
  t370 = extract<47:40>(v6029)
  t371 = extract<39:32>(v6029)
  t372 = extract<31:24>(v6029)
  t373 = extract<23:16>(v6029)
  t374 = extract<15:8>(v6029)
  t375 = extract<63:56>(v6051)
  t376 = extract<55:48>(v6051)
  t377 = extract<47:40>(v6051)
  t378 = extract<39:32>(v6051)
  t379 = extract<31:24>(v6051)
  t380 = extract<23:16>(v6051)
  t381 = extract<15:8>(v6051)
  t382 = extract<63:56>(v15795)
  t383 = extract<55:48>(v15795)
  t384 = extract<47:40>(v15795)
  t385 = extract<39:32>(v15795)
  t386 = extract<31:24>(v15795)
  t387 = extract<23:16>(v15795)
  t388 = extract<15:8>(v15795)
  t389 = extract<63:56>(v15987)
  t390 = extract<55:48>(v15987)
  t391 = extract<47:40>(v15987)
  t392 = extract<39:32>(v15987)
  t393 = extract<31:24>(v15987)
  t394 = extract<23:16>(v15987)
  t395 = extract<15:8>(v15987)
  t396 = extract<63:56>(v21916)
  t397 = extract<55:48>(v21916)
  t398 = extract<47:40>(v21916)
  t399 = extract<39:32>(v21916)
  t400 = extract<31:24>(v21916)
  t401 = extract<23:16>(v21916)
  t402 = extract<15:8>(v21916)
  t403 = extract<63:56>(v21947)
  t404 = extract<55:48>(v21947)
  t405 = extract<47:40>(v21947)
  t406 = extract<39:32>(v21947)
  t407 = extract<31:24>(v21947)
  t408 = extract<23:16>(v21947)
  t409 = extract<15:8>(v21947)
  t410 = extract<63:56>(v22052)
  t411 = extract<55:48>(v22052)
  t412 = extract<47:40>(v22052)
  t413 = extract<39:32>(v22052)
  t414 = extract<31:24>(v22052)
  t415 = extract<23:16>(v22052)
  t416 = extract<15:8>(v22052)
  t417 = extract<63:56>(v22087)
  t418 = extract<55:48>(v22087)
  t419 = extract<47:40>(v22087)
  t420 = extract<39:32>(v22087)
  t421 = extract<31:24>(v22087)
  t422 = extract<23:16>(v22087)
  t423 = extract<15:8>(v22087)
  t424 = extract<63:56>(v22163)
  t425 = extract<55:48>(v22163)
  t426 = extract<47:40>(v22163)
  t427 = extract<39:32>(v22163)
  t428 = extract<31:24>(v22163)
  t429 = extract<23:16>(v22163)
  t430 = extract<15:8>(v22163)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c6b0c4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e1d303: mov rbp, rsp
    rbp = v2770;

    // 0x141e1d306: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x141e1d30d: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141e1d31a: mov eax, r8d
    rax = t1;

    // 0x141e1d31d: and eax, edx
    rax = t2;

    // 0x141e1d327: lea r9d, [r8 + rax]
    r9 = t3;

    // 0x141e1d32b: and r9d, edx
    r9 = t4;

    // 0x141e1d32e: mov rbx, r8
    rbx = v2792;

    // 0x141e1d331: shr rbx, 0x1e
    rbx = t5;

    // 0x141e1d335: mov ecx, ebx
    rcx = t6;

    // 0x141e1d337: and ecx, edx
    rcx = t7;

    // 0x141e1d341: setb cl
    rcx = t8;

    // 0x141e1d344: lea eax, [rcx + rbx]
    rax = t9;

    // 0x141e1d34b: mov rdx, rax
    rdx = v2872;

    // 0x141e1d34e: shl rdx, 0x1e
    rdx = t10;

    // 0x141e1d352: or r9, rdx
    r9 = t11;

    // 0x141e1d355: mov rdx, r8
    rdx = v2792;

    // 0x141e1d35c: shr rdx, 0x3c
    rdx = t12;

    // 0x141e1d365: sete al
    rax = t13;

    // 0x141e1d368: and cl, al
    rcx = t14;

    // 0x141e1d36a: add cl, dl
    rcx = t15;

    // 0x141e1d36c: mov r11, rdx
    r11 = v2914;

    // 0x141e1d373: movzx eax, cl
    rax = t16;

    // 0x141e1d376: shl rax, 0x3c
    rax = t17;

    // 0x141e1d384: and r9, rcx
    r9 = t18;

    // 0x141e1d387: or r9, rax
    r9 = t19;

    // 0x141e1d38a: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141e1d3d2: sub r10, r9
    r10 = t20;

    // 0x141e1d3d5: mov rax, r10
    rax = v3060;

    // 0x141e1d3d8: imul rax, rdx
    rax = v3068;

    // 0x141e1d3fc: imul rcx, rdx
    rcx = v3098;

    // 0x141e1d40f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141e1d41a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141e1d432: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e1d43e: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141e1d44a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141e1d459: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141e1d468: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141e1d477: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141e1d486: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141e1d495: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e1d4ef: mov r14, rax
    r14 = v3324;

    // 0x141e1d4f2: mov rsi, rax
    rsi = v3324;

    // 0x141e1d4f5: xor r14, rdx
    r14 = v3326;

    // 0x141e1d4fc: mov rcx, r14
    rcx = v3339;

    // 0x141e1d503: mov rax, r14
    rax = v3339;

    // 0x141e1d51e: mov r14, rsi
    r14 = v3330;

    // 0x141e1d521: xor r14, rdx
    r14 = v3379;

    // 0x141e1d528: mov rcx, r14
    rcx = v3390;

    // 0x141e1d52f: mov rdi, r14
    rdi = v3390;

    // 0x141e1d55a: mov r14, rsi
    r14 = v3330;

    // 0x141e1d55d: xor r14, rax
    r14 = v3446;

    // 0x141e1d564: mov rcx, r14
    rcx = v3457;

    // 0x141e1d56b: mov r15, r14
    r15 = v3457;

    // 0x141e1d5ac: mov r14, rsi
    r14 = v3330;

    // 0x141e1d5b6: xor r14, rdx
    r14 = v3551;

    // 0x141e1d5bd: mov rcx, r14
    rcx = v3573;

    // 0x141e1d5c4: mov r15, r14
    r15 = v3573;

    // 0x141e1d604: mov rax, rdx
    rax = v3662;

    // 0x141e1d607: mov r15, rdx
    r15 = v3662;

    // 0x141e1d60a: sub rax, r9
    rax = t21;

    // 0x141e1d611: add r9, rax
    r9 = v2978;

    // 0x141e1d614: sub r10, rax
    r10 = v3060;

    // 0x141e1d617: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3045;

    // 0x141e1d61e: imul r10, rdi
    r10 = v3688;

    // 0x141e1d62a: lea esi, [r8 + 0x482]
    rsi = t22;

    // 0x141e1d636: and esi, edx
    rsi = t23;

    // 0x141e1d63b: mov eax, ebx
    rax = t24;

    // 0x141e1d63d: adc eax, 0
    rax = t25;

    // 0x141e1d640: mov ecx, eax
    rcx = t25;

    // 0x141e1d642: shl rax, 0x1e
    rax = t26;

    // 0x141e1d646: or rsi, rax
    rsi = t27;

    // 0x141e1d649: and ecx, edx
    rcx = t28;

    // 0x141e1d64e: mov eax, r11d
    rax = t29;

    // 0x141e1d651: adc al, 0
    rax = t30;

    // 0x141e1d653: movzx eax, al
    rax = t31;

    // 0x141e1d656: shl rax, 0x3c
    rax = t32;

    // 0x141e1d664: and rsi, rcx
    rsi = t33;

    // 0x141e1d667: or rsi, rax
    rsi = t34;

    // 0x141e1d674: mov r9, qword ptr [rbp - 0x140]
    r9 = v2985;

    // 0x141e1d67e: mov rcx, r15
    rcx = v3666;

    // 0x141e1d684: mov rax, rcx
    rax = v3825;

    // 0x141e1d687: mov r8, rcx
    r8 = v3825;

    // 0x141e1d6ac: sub rax, rsi
    rax = t35;

    // 0x141e1d6b3: imul rax, rdi
    rax = v3879;

    // 0x141e1d6e5: mov r12, r10
    r12 = v3902;

    // 0x141e1d6ef: mov rcx, r12
    rcx = v3967;

    // 0x141e1d6f6: mov rsi, r12
    rsi = v3967;

    // 0x141e1d711: mov r13, r10
    r13 = v3902;

    // 0x141e1d71b: mov rcx, r13
    rcx = v4018;

    // 0x141e1d722: mov r12, r13
    r12 = v4018;

    // 0x141e1d740: mov rdx, r10
    rdx = v3902;

    // 0x141e1d74a: mov rcx, rdx
    rcx = v4076;

    // 0x141e1d751: mov rax, rdx
    rax = v4076;

    // 0x141e1d795: mov rsi, r10
    rsi = v3902;

    // 0x141e1d79f: mov rcx, rsi
    rcx = v4172;

    // 0x141e1d7a6: mov rdi, rsi
    rdi = v4172;

    // 0x141e1d7d4: setne bl
    rbx = t36;

    // 0x141e1d7e4: mov rax, r8
    rax = v3835;

    // 0x141e1d7fc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3194;

    // 0x141e1d810: mov rsi, rdx
    rsi = v4288;

    // 0x141e1d813: xor rsi, r11
    rsi = v4295;

    // 0x141e1d81a: mov rcx, rsi
    rcx = v4306;

    // 0x141e1d821: mov rax, rsi
    rax = v4306;

    // 0x141e1d838: mov rdi, rdx
    rdi = v4288;

    // 0x141e1d83b: mov rsi, rdx
    rsi = v4288;

    // 0x141e1d83e: xor rdi, r8
    rdi = v4342;

    // 0x141e1d845: mov rcx, rdi
    rcx = v4355;

    // 0x141e1d84c: mov rdx, rdi
    rdx = v4355;

    // 0x141e1d865: and bl, cl
    rbx = t37;

    // 0x141e1d87c: mov rdi, rdx
    rdi = v4391;

    // 0x141e1d88c: sete bl
    rbx = t36;

    // 0x141e1d89c: mov rdx, rsi
    rdx = v4346;

    // 0x141e1d89f: mov r11, rsi
    r11 = v4346;

    // 0x141e1d8a9: xor rdx, rax
    rdx = v4452;

    // 0x141e1d8b0: mov rcx, rdx
    rcx = v4476;

    // 0x141e1d8b7: mov rsi, rdx
    rsi = v4476;

    // 0x141e1d8cb: mov r8, rdi
    r8 = v4434;

    // 0x141e1d8f8: mov rdx, r11
    rdx = v4456;

    // 0x141e1d8fb: xor rdx, rax
    rdx = v4562;

    // 0x141e1d902: mov rcx, rdx
    rcx = v4573;

    // 0x141e1d909: mov rsi, rdx
    rsi = v4573;

    // 0x141e1d948: imul r13, rax
    r13 = v4276;

    // 0x141e1d952: sub r12, r15
    r12 = v4682;

    // 0x141e1d966: add r14, r15
    r14 = v4708;

    // 0x141e1d969: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3045;

    // 0x141e1d970: imul rax, r11
    rax = v4700;

    // 0x141e1d99d: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x141e1d9a1: add eax, r9d
    rax = t38;

    // 0x141e1d9a9: and eax, edi
    rax = t39;

    // 0x141e1d9b0: seta cl
    rcx = t40;

    // 0x141e1d9b6: mov edx, ecx
    rdx = t41;

    // 0x141e1d9b8: adc edx, 0
    rdx = t41;

    // 0x141e1d9bb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2829;

    // 0x141e1d9bf: lea r12d, [rdx + rsi]
    r12 = t42;

    // 0x141e1d9c3: mov rsi, r12
    rsi = v4853;

    // 0x141e1d9c6: shl rsi, 0x1e
    rsi = t43;

    // 0x141e1d9ca: or rax, rsi
    rax = t44;

    // 0x141e1d9cd: mov esi, r12d
    rsi = t42;

    // 0x141e1d9d0: and esi, edi
    rsi = t45;

    // 0x141e1d9ea: seta bl
    rbx = t46;

    // 0x141e1d9ef: sete dl
    rdx = t47;

    // 0x141e1d9f2: and cl, dl
    rcx = t48;

    // 0x141e1d9f4: or cl, bl
    rcx = t49;

    // 0x141e1d9f6: add cl, byte ptr [rbp - 8]
    rcx = t50;

    // 0x141e1d9f9: movzx ecx, cl
    rcx = t51;

    // 0x141e1da00: shl rcx, 0x3c
    rcx = t52;

    // 0x141e1da0e: and rax, r13
    rax = t53;

    // 0x141e1da11: or rax, rcx
    rax = t54;

    // 0x141e1da1b: mov rcx, r15
    rcx = v4975;

    // 0x141e1da1e: sub rcx, rax
    rcx = t55;

    // 0x141e1da21: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4406;

    // 0x141e1da33: mov rdx, rsi
    rdx = v4993;

    // 0x141e1da36: sub rdx, rax
    rdx = t56;

    // 0x141e1da39: add rax, rcx
    rax = v4968;

    // 0x141e1da3c: sub rdx, rcx
    rdx = v4997;

    // 0x141e1da3f: mov r14, r11
    r14 = v4724;

    // 0x141e1da42: imul rdx, r11
    rdx = v5013;

    // 0x141e1da54: mov rax, qword ptr [rbp - 0xc0]
    rax = v3194;

    // 0x141e1da6d: lea rax, [r11 + r15]
    rax = v4975;

    // 0x141e1da75: mov r10, r8
    r10 = v4987;

    // 0x141e1da78: add r11, rsi
    r11 = v4993;

    // 0x141e1da7b: mov rdi, rsi
    rdi = v4993;

    // 0x141e1da7e: mov rdx, r11
    rdx = v5056;

    // 0x141e1da81: sub rdx, rax
    rdx = v5066;

    // 0x141e1da84: add rax, rcx
    rax = v5038;

    // 0x141e1da87: imul rdx, r14
    rdx = v5068;

    // 0x141e1da99: mov rax, rcx
    rax = v5038;

    // 0x141e1daae: mov rsi, rax
    rsi = v5138;

    // 0x141e1dab5: or rbx, rsi
    rbx = v5094;

    // 0x141e1dab8: mov rsi, rcx
    rsi = v5038;

    // 0x141e1dad6: mov r8, r13
    r8 = v4959;

    // 0x141e1dad9: or rbx, rax
    rbx = v5204;

    // 0x141e1dae3: mov r13, rdi
    r13 = v5064;

    // 0x141e1dae9: mov rdx, r13
    rdx = v5234;

    // 0x141e1daec: sub rdx, r15
    rdx = v5242;

    // 0x141e1daef: add r15, rbx
    r15 = v5213;

    // 0x141e1daf2: imul rdx, r14
    rdx = v5244;

    // 0x141e1dafb: mov r15, qword ptr [rbp - 0x38]
    r15 = v2792;

    // 0x141e1daff: lea eax, [r15 + r9]
    rax = t57;

    // 0x141e1db03: add eax, 4
    rax = t58;

    // 0x141e1db0b: and eax, ecx
    rax = t59;

    // 0x141e1db12: setb dl
    rdx = t60;

    // 0x141e1db15: lea esi, [r12 + rdx]
    rsi = t61;

    // 0x141e1db19: mov rdi, rsi
    rdi = v5308;

    // 0x141e1db1c: shl rdi, 0x1e
    rdi = t62;

    // 0x141e1db20: or rax, rdi
    rax = t63;

    // 0x141e1db29: sete sil
    rsi = t64;

    // 0x141e1db2d: and dl, sil
    rdx = t65;

    // 0x141e1db30: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4939;

    // 0x141e1db34: add dl, cl
    rdx = t66;

    // 0x141e1db36: movzx edx, dl
    rdx = t67;

    // 0x141e1db39: shl rdx, 0x3c
    rdx = t68;

    // 0x141e1db3d: and rax, r8
    rax = t69;

    // 0x141e1db40: or rax, rdx
    rax = t70;

    // 0x141e1db4a: mov rdx, rdi
    rdx = v5377;

    // 0x141e1db4d: sub rdx, rax
    rdx = t71;

    // 0x141e1db5b: mov rsi, r8
    rsi = v5393;

    // 0x141e1db5e: sub rsi, rax
    rsi = t72;

    // 0x141e1db61: add rax, rdx
    rax = v5370;

    // 0x141e1db64: sub rsi, rdx
    rsi = v5397;

    // 0x141e1db67: imul rsi, r14
    rsi = v5413;

    // 0x141e1db6f: lea eax, [r15 + r9]
    rax = t73;

    // 0x141e1db73: add eax, 0x14
    rax = t74;

    // 0x141e1db7b: and eax, edx
    rax = t75;

    // 0x141e1db82: setb dl
    rdx = t76;

    // 0x141e1db85: add r12d, edx
    r12 = t77;

    // 0x141e1db88: mov rsi, r12
    rsi = v5484;

    // 0x141e1db8b: shl rsi, 0x1e
    rsi = t78;

    // 0x141e1db8f: or rax, rsi
    rax = t79;

    // 0x141e1db99: sete sil
    rsi = t80;

    // 0x141e1db9d: and dl, sil
    rdx = t81;

    // 0x141e1dba0: add dl, cl
    rdx = t82;

    // 0x141e1dba2: movzx edx, dl
    rdx = t83;

    // 0x141e1dba5: shl rdx, 0x3c
    rdx = t84;

    // 0x141e1dbb3: and rax, rsi
    rax = t85;

    // 0x141e1dbb6: or rax, rdx
    rax = t86;

    // 0x141e1dbb9: mov rdx, rdi
    rdx = v5377;

    // 0x141e1dbbc: sub rdx, rax
    rdx = t87;

    // 0x141e1dbc3: mov rsi, r8
    rsi = v5393;

    // 0x141e1dbc6: sub rsi, rax
    rsi = t88;

    // 0x141e1dbc9: add rax, rdx
    rax = v5552;

    // 0x141e1dbcc: sub rsi, rdx
    rsi = v5575;

    // 0x141e1dbcf: mov r9, r14
    r9 = v5021;

    // 0x141e1dbd2: imul rsi, r14
    rsi = v5591;

    // 0x141e1dbda: mov rax, rdi
    rax = v5377;

    // 0x141e1dbdd: mov r14, rdi
    r14 = v5377;

    // 0x141e1dbe0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3805;

    // 0x141e1dbe4: sub rax, rdx
    rax = t89;

    // 0x141e1dbeb: add rdx, rax
    rdx = v5628;

    // 0x141e1dbee: mov r12, qword ptr [rbp - 0x48]
    r12 = v3879;

    // 0x141e1dbf2: sub r12, rax
    r12 = v5650;

    // 0x141e1dbf5: imul r12, r9
    r12 = v5652;

    // 0x141e1dbfe: mov r10, rdx
    r10 = v5642;

    // 0x141e1dc49: imul r11, r9
    r11 = v5056;

    // 0x141e1dc4d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5038;

    // 0x141e1dc57: imul r13, r9
    r13 = v5234;

    // 0x141e1dc5b: movdqu xmm0, xmmword ptr [r13 + rbx]
    zmm0 = 0x1;

    // 0x141e1dc6c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2985;

    // 0x141e1dc76: mov rcx, r8
    rcx = v5393;

    // 0x141e1dc79: mov r8, qword ptr [rbp - 0x50]
    r8 = v3181;

    // 0x141e1dc80: mov rdx, rcx
    rdx = v5823;

    // 0x141e1dc93: imul rsi, r9
    rsi = v5843;

    // 0x141e1dca7: movdqu xmm1, xmmword ptr [rdx + rax]
    zmm1 = 0x1;

    // 0x141e1dcc9: imul rdx, r9
    rdx = v5894;

    // 0x141e1dce7: lea edx, [r15 + rax]
    rdx = t90;

    // 0x141e1dcf0: and edx, ecx
    rdx = t91;

    // 0x141e1dcf6: setb cl
    rcx = t92;

    // 0x141e1dcf9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2829;

    // 0x141e1dcfd: add esi, ecx
    rsi = t93;

    // 0x141e1dcff: mov rax, rsi
    rax = v5961;

    // 0x141e1dd02: shl rax, 0x1e
    rax = t94;

    // 0x141e1dd06: or rdx, rax
    rdx = t95;

    // 0x141e1dd0f: sete al
    rax = t96;

    // 0x141e1dd12: and cl, al
    rcx = t97;

    // 0x141e1dd14: add cl, byte ptr [rbp - 8]
    rcx = t98;

    // 0x141e1dd21: and rdx, rax
    rdx = t99;

    // 0x141e1dd24: movzx eax, cl
    rax = t100;

    // 0x141e1dd27: shl rax, 0x3c
    rax = t101;

    // 0x141e1dd2b: or rdx, rax
    rdx = t102;

    // 0x141e1dd35: pshufd xmm4, xmm2, 0xee
    zmm4 = 0x0;

    // 0x141e1dd3a: pshufd xmm5, xmm3, 0xee
    zmm5 = 0x0;

    // 0x141e1dd3f: sub r14, rdx
    r14 = t103;

    // 0x141e1dd50: mov rdi, rcx
    rdi = v6070;

    // 0x141e1dd67: mov rdx, rax
    rdx = v6101;

    // 0x141e1dd91: mov rax, rdi
    rax = v6074;

    // 0x141e1dda4: mov rdx, r11
    rdx = v6125;

    // 0x141e1ddcb: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141e1ddd0: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x141e1ddda: mov rdx, rcx
    rdx = v6300;

    // 0x141e1dddd: mov r15, rcx
    r15 = v6300;

    // 0x141e1ddf0: mov rsi, r8
    rsi = v6324;

    // 0x141e1de06: mov r14, r10
    r14 = v6355;

    // 0x141e1de12: mov rcx, r9
    rcx = v6366;

    // 0x141e1de40: mov rax, r8
    rax = v6324;

    // 0x141e1de47: mov rdx, r15
    rdx = v6304;

    // 0x141e1de5a: mov r8, r10
    r8 = v6355;

    // 0x141e1de96: mov r9, qword ptr [rbp - 8]
    r9 = v6101;

    // 0x141e1de9a: mov rsi, r9
    rsi = v6590;

    // 0x141e1dea1: mov rcx, rbx
    rcx = v6143;

    // 0x141e1dec2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6070;

    // 0x141e1dec6: mov rdx, r10
    rdx = v6647;

    // 0x141e1ded3: mov rdx, r11
    rdx = v6125;

    // 0x141e1dee3: mov rdx, r10
    rdx = v6647;

    // 0x141e1def1: mov rsi, r9
    rsi = v6590;

    // 0x141e1def8: mov rdx, r11
    rdx = v6125;

    // 0x141e1df06: mov rdi, rbx
    rdi = v6143;

    // 0x141e1df43: mov r13, rbx
    r13 = v6143;

    // 0x141e1df50: mov rbx, r9
    rbx = v6590;

    // 0x141e1dfd3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6306;

    // 0x141e1dfe2: mov rcx, rsi
    rcx = v7111;

    // 0x141e1dff0: or r12, rcx
    r12 = v7126;

    // 0x141e1e031: or r12, rax
    r12 = v7228;

    // 0x141e1e03a: mov rdx, r11
    rdx = v6125;

    // 0x141e1e04f: mov rax, r8
    rax = v7292;

    // 0x141e1e052: mov r11, r8
    r11 = v7292;

    // 0x141e1e06d: or r12, rax
    r12 = v7309;

    // 0x141e1e0bb: or r12, rax
    r12 = v7438;

    // 0x141e1e0ce: mov rcx, rsi
    rcx = v7475;

    // 0x141e1e0d1: mov r8, rsi
    r8 = v7475;

    // 0x141e1e0ec: or r12, rcx
    r12 = v7492;

    // 0x141e1e105: mov rax, qword ptr [rbp - 0x80]
    rax = v6208;

    // 0x141e1e131: or r12, rax
    r12 = v7609;

    // 0x141e1e134: mov r9, qword ptr [rbp - 0x38]
    r9 = v6324;

    // 0x141e1e138: mov rax, r9
    rax = v7632;

    // 0x141e1e13f: mov r11, qword ptr [rbp - 0x48]
    r11 = v6366;

    // 0x141e1e143: mov rcx, r11
    rcx = v7643;

    // 0x141e1e151: mov rax, rsi
    rax = v7664;

    // 0x141e1e154: mov r8, rsi
    r8 = v7664;

    // 0x141e1e16f: or r12, rax
    r12 = v7681;

    // 0x141e1e172: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6304;

    // 0x141e1e176: mov rax, rdi
    rax = v7704;

    // 0x141e1e187: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6355;

    // 0x141e1e18b: mov r15, rsi
    r15 = v7733;

    // 0x141e1e197: mov r14, rdi
    r14 = v7704;

    // 0x141e1e19e: mov rax, r9
    rax = v7632;

    // 0x141e1e1a5: mov r10, rsi
    r10 = v7733;

    // 0x141e1e1a8: mov r9, rsi
    r9 = v7733;

    // 0x141e1e1b6: mov rsi, r11
    rsi = v7643;

    // 0x141e1e1e7: mov r8, r12
    r8 = v7697;

    // 0x141e1e1ed: or r8, rax
    r8 = v7874;

    // 0x141e1e1fa: mov rsi, r8
    rsi = v7892;

    // 0x141e1e204: xor rsi, rdx
    rsi = v7899;

    // 0x141e1e20b: mov rcx, rsi
    rcx = v7921;

    // 0x141e1e212: mov r10, rsi
    r10 = v7921;

    // 0x141e1e226: xor r8, rax
    r8 = v7950;

    // 0x141e1e22d: mov rcx, r8
    rcx = v7959;

    // 0x141e1e234: mov r11, r8
    r11 = v7959;

    // 0x141e1e26a: mov rdx, rdi
    rdx = v7704;

    // 0x141e1e275: mov rsi, r9
    rsi = v7779;

    // 0x141e1e286: mov rcx, rdi
    rcx = v7704;

    // 0x141e1e289: mov r11, rdi
    r11 = v7704;

    // 0x141e1e290: mov r8, r9
    r8 = v7779;

    // 0x141e1e2ae: mov r8, qword ptr [rbp - 0x18]
    r8 = v6070;

    // 0x141e1e2b2: mov rax, r8
    rax = v8179;

    // 0x141e1e2b9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6125;

    // 0x141e1e2bd: mov rsi, rdi
    rsi = v8190;

    // 0x141e1e2e5: mov rax, r8
    rax = v8179;

    // 0x141e1e2ec: mov rcx, rdi
    rcx = v8190;

    // 0x141e1e34b: mov rax, r11
    rax = v8100;

    // 0x141e1e34e: mov r8, r11
    r8 = v8100;

    // 0x141e1e355: mov rsi, r9
    rsi = v7779;

    // 0x141e1e388: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6143;

    // 0x141e1e38f: mov rax, rdi
    rax = v8542;

    // 0x141e1e396: mov r10, qword ptr [rbp - 8]
    r10 = v6101;

    // 0x141e1e39a: mov rcx, r10
    rcx = v8553;

    // 0x141e1e3aa: mov r11, rdx
    r11 = v8574;

    // 0x141e1e3c2: mov r9, qword ptr [rbp - 0x30]
    r9 = v6125;

    // 0x141e1e3c6: mov rdx, r9
    rdx = v8614;

    // 0x141e1e3d7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6070;

    // 0x141e1e3db: mov rdx, rsi
    rdx = v8643;

    // 0x141e1e3ee: mov rdx, r9
    rdx = v8614;

    // 0x141e1e3f9: mov rax, rdi
    rax = v8542;

    // 0x141e1e400: mov rdx, rsi
    rdx = v8643;

    // 0x141e1e403: mov rdi, rsi
    rdi = v8643;

    // 0x141e1e411: mov rsi, r10
    rsi = v8553;

    // 0x141e1e44f: mov rax, rcx
    rax = v8837;

    // 0x141e1e45d: or r12, rax
    r12 = v8852;

    // 0x141e1e49e: or r12, rax
    r12 = v8951;

    // 0x141e1e4a1: mov rcx, r9
    rcx = v8614;

    // 0x141e1e4a8: mov rsi, rdi
    rsi = v8711;

    // 0x141e1e4ab: mov rax, rdi
    rax = v8711;

    // 0x141e1e4b7: mov rcx, rdi
    rcx = v9002;

    // 0x141e1e4cb: or r12, rcx
    r12 = v9006;

    // 0x141e1e511: or r12, rax
    r12 = v9129;

    // 0x141e1e514: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6366;

    // 0x141e1e51d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6324;

    // 0x141e1e52b: mov rcx, rdx
    rcx = v9182;

    // 0x141e1e52e: mov r11, rdx
    r11 = v9182;

    // 0x141e1e549: or r12, rcx
    r12 = v9199;

    // 0x141e1e54c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6355;

    // 0x141e1e55b: mov rdx, r8
    rdx = v8438;

    // 0x141e1e56c: mov r13, rcx
    r13 = v9222;

    // 0x141e1e577: mov rbx, rsi
    rbx = v9152;

    // 0x141e1e57f: mov r10, r8
    r10 = v8438;

    // 0x141e1e58a: mov r8, rdi
    r8 = v9163;

    // 0x141e1e5be: or r12, rax
    r12 = v9397;

    // 0x141e1e5c1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6651;

    // 0x141e1e5c5: mov rax, qword ptr [rbp - 0x60]
    rax = v6678;

    // 0x141e1e5cf: mov rax, rcx
    rax = v9432;

    // 0x141e1e5d2: mov rdx, rcx
    rdx = v9432;

    // 0x141e1e5ed: or r12, rax
    r12 = v9449;

    // 0x141e1e5f0: mov rcx, rsi
    rcx = v9420;

    // 0x141e1e601: mov rax, qword ptr [rbp - 0x88]
    rax = v6742;

    // 0x141e1e630: or r12, rax
    r12 = v9557;

    // 0x141e1e63d: mov r11, r12
    r11 = v9573;

    // 0x141e1e640: xor r11, rsi
    r11 = v9580;

    // 0x141e1e647: mov rcx, r11
    rcx = v9591;

    // 0x141e1e64e: mov rax, r11
    rax = v9591;

    // 0x141e1e669: mov r11, r12
    r11 = v9573;

    // 0x141e1e66c: xor r11, rsi
    r11 = v9631;

    // 0x141e1e673: mov rcx, r11
    rcx = v9642;

    // 0x141e1e67a: mov rdx, r11
    rdx = v9642;

    // 0x141e1e6a9: mov rax, qword ptr [rbp - 0x1f0]
    rax = v7708;

    // 0x141e1e6ec: mov rdi, r10
    rdi = v9304;

    // 0x141e1e7b8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6125;

    // 0x141e1e7be: mov r14, qword ptr [rbp - 0x18]
    r14 = v6070;

    // 0x141e1e81d: mov r13, qword ptr [rbp - 0x48]
    r13 = v6366;

    // 0x141e1e82c: mov rcx, rdx
    rcx = v10364;

    // 0x141e1e82f: mov rdi, rdx
    rdi = v10364;

    // 0x141e1e83d: or rsi, rcx
    rsi = v10381;

    // 0x141e1e844: mov rcx, r8
    rcx = v9322;

    // 0x141e1e847: mov r11, r8
    r11 = v9322;

    // 0x141e1e84e: mov rdx, r13
    rdx = v10345;

    // 0x141e1e885: or rsi, rax
    rsi = v10496;

    // 0x141e1e89a: mov rcx, r9
    rcx = v10533;

    // 0x141e1e8ae: or rsi, rcx
    rsi = v10537;

    // 0x141e1e8f0: or rsi, rax
    rsi = v10657;

    // 0x141e1e8f3: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6143;

    // 0x141e1e8fa: mov rax, r10
    rax = v10680;

    // 0x141e1e901: mov r8, qword ptr [rbp - 8]
    r8 = v6101;

    // 0x141e1e905: mov rcx, r8
    rcx = v10691;

    // 0x141e1e911: mov rax, rdx
    rax = v10710;

    // 0x141e1e914: mov rdi, rdx
    rdi = v10710;

    // 0x141e1e92f: or rsi, rax
    rsi = v10727;

    // 0x141e1e93c: mov rax, r8
    rax = v10691;

    // 0x141e1e94d: mov rdx, rbx
    rdx = v10758;

    // 0x141e1e97a: or rsi, rax
    rsi = v10851;

    // 0x141e1e97d: mov rcx, r13
    rcx = v10345;

    // 0x141e1e984: mov rax, r11
    rax = v10412;

    // 0x141e1e990: mov rcx, rdi
    rcx = v10900;

    // 0x141e1e9a4: or rsi, rcx
    rsi = v10904;

    // 0x141e1e9ab: mov rcx, r13
    rcx = v10345;

    // 0x141e1e9b2: mov rdx, r11
    rdx = v10412;

    // 0x141e1e9ec: or rsi, rax
    rsi = v11031;

    // 0x141e1e9f9: mov rdx, rsi
    rdx = v11047;

    // 0x141e1e9fc: xor rdx, rax
    rdx = v11054;

    // 0x141e1ea03: mov rcx, rdx
    rcx = v11065;

    // 0x141e1ea0a: mov rdi, rdx
    rdi = v11065;

    // 0x141e1ea25: mov rdx, rsi
    rdx = v11047;

    // 0x141e1ea28: xor rdx, rax
    rdx = v11105;

    // 0x141e1ea2f: mov rcx, rdx
    rcx = v11116;

    // 0x141e1ea36: mov r9, rdx
    r9 = v11116;

    // 0x141e1ea4a: mov rbx, r9
    rbx = v11152;

    // 0x141e1ea5e: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7892;

    // 0x141e1ea65: xor r9, rdx
    r9 = v11176;

    // 0x141e1ea6c: mov rcx, r9
    rcx = v11187;

    // 0x141e1ea73: mov rax, r9
    rax = v11187;

    // 0x141e1eaa6: mov rdi, rsi
    rdi = v11047;

    // 0x141e1eaa9: xor rdi, rdx
    rdi = v11254;

    // 0x141e1eab0: mov rcx, rdi
    rcx = v11265;

    // 0x141e1eab7: mov r9, rdi
    r9 = v11265;

    // 0x141e1eafd: mov rdx, r12
    rdx = v9573;

    // 0x141e1eb00: xor rdx, rax
    rdx = v11352;

    // 0x141e1eb07: mov rcx, rdx
    rcx = v11363;

    // 0x141e1eb0e: mov r9, rdx
    r9 = v11363;

    // 0x141e1eb3a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6304;

    // 0x141e1eb3e: mov r15, rdi
    r15 = v11430;

    // 0x141e1eb45: mov r14, r11
    r14 = v10412;

    // 0x141e1eb48: mov rdx, r11
    rdx = v10412;

    // 0x141e1eb4f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6355;

    // 0x141e1eb53: mov r8, rbx
    r8 = v11452;

    // 0x141e1eb5a: mov rax, r13
    rax = v10345;

    // 0x141e1eb63: mov r9, rdx
    r9 = v11472;

    // 0x141e1eb71: mov rdx, rdi
    rdx = v11430;

    // 0x141e1eb84: mov rdx, r13
    rdx = v10345;

    // 0x141e1ebb6: mov rdi, qword ptr [rbp - 8]
    rdi = v6101;

    // 0x141e1ebce: mov rcx, rax
    rcx = v11660;

    // 0x141e1ec94: mov r14, qword ptr [rbp - 0x40]
    r14 = v6355;

    // 0x141e1ec9b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6304;

    // 0x141e1eca6: mov r11, rdx
    r11 = v12013;

    // 0x141e1ecdf: mov rax, r14
    rax = v12079;

    // 0x141e1ecff: mov rcx, qword ptr [rbp - 0x220]
    rcx = v8618;

    // 0x141e1ed06: mov rax, qword ptr [rbp - 0x178]
    rax = v8647;

    // 0x141e1ed12: mov rax, rdx
    rax = v12190;

    // 0x141e1ed20: or r9, rax
    r9 = v12205;

    // 0x141e1ed23: mov rax, rcx
    rax = v12178;

    // 0x141e1ed2c: mov rcx, rax
    rcx = v12229;

    // 0x141e1ed2f: mov r11, qword ptr [rbp - 0x268]
    r11 = v8713;

    // 0x141e1ed67: or r9, rax
    r9 = v12315;

    // 0x141e1ed71: mov rax, rdx
    rax = v12337;

    // 0x141e1ed74: mov r11, rdx
    r11 = v12337;

    // 0x141e1ed8f: or r9, rax
    r9 = v12354;

    // 0x141e1edcc: or r9, rax
    r9 = v12467;

    // 0x141e1edd2: mov r8, qword ptr [rbp - 0x38]
    r8 = v6324;

    // 0x141e1eddc: mov rax, rdx
    rax = v12493;

    // 0x141e1edf0: or r9, rax
    r9 = v12497;

    // 0x141e1edf3: mov rcx, r8
    rcx = v12483;

    // 0x141e1ee35: or r9, rax
    r9 = v12633;

    // 0x141e1ee38: mov rcx, r10
    rcx = v10680;

    // 0x141e1ee3f: mov rax, rdi
    rax = v11629;

    // 0x141e1ee4c: mov rcx, r11
    rcx = v12673;

    // 0x141e1ee60: or r9, rcx
    r9 = v12677;

    // 0x141e1eea3: or r9, rax
    r9 = v12809;

    // 0x141e1eeb0: mov rdx, r9
    rdx = v12816;

    // 0x141e1eeb3: xor rdx, rax
    rdx = v12823;

    // 0x141e1eeba: mov rcx, rdx
    rcx = v12834;

    // 0x141e1eec1: mov rbx, rdx
    rbx = v12834;

    // 0x141e1eedc: mov rdx, r9
    rdx = v12816;

    // 0x141e1eedf: xor rdx, rax
    rdx = v12874;

    // 0x141e1eee6: mov rcx, rdx
    rcx = v12885;

    // 0x141e1eeed: mov r10, rdx
    r10 = v12885;

    // 0x141e1ef0b: mov rdx, r9
    rdx = v12816;

    // 0x141e1ef0e: xor rdx, r15
    rdx = v12932;

    // 0x141e1ef15: mov rcx, rdx
    rcx = v12943;

    // 0x141e1ef1c: mov r14, rdx
    r14 = v12943;

    // 0x141e1ef47: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7892;

    // 0x141e1ef4e: xor rdi, rdx
    rdi = v12999;

    // 0x141e1ef55: mov rcx, rdi
    rcx = v13010;

    // 0x141e1ef5c: mov r15, rdi
    r15 = v13010;

    // 0x141e1ef73: or rbx, rax
    rbx = v12974;

    // 0x141e1ef8e: xor r9, rax
    r9 = v13073;

    // 0x141e1ef95: mov rcx, r9
    rcx = v13082;

    // 0x141e1ef9c: mov rdx, r9
    rdx = v13082;

    // 0x141e1efca: or rax, rbx
    rax = v13048;

    // 0x141e1efd7: xor r12, rdx
    r12 = v13154;

    // 0x141e1efde: mov rcx, r12
    rcx = v13163;

    // 0x141e1efe5: mov r9, r12
    r9 = v13163;

    // 0x141e1f00a: or rdx, rax
    rdx = v13147;

    // 0x141e1f017: xor rsi, rax
    rsi = v13226;

    // 0x141e1f01e: mov rcx, rsi
    rcx = v13235;

    // 0x141e1f025: mov r8, rsi
    r8 = v13235;

    // 0x141e1f04a: or rax, qword ptr [rbp - 0x238]
    rax = v8030;

    // 0x141e1f051: or rax, qword ptr [rbp - 0x160]
    rax = v11296;

    // 0x141e1f058: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11218;

    // 0x141e1f05c: or rcx, qword ptr [rbp - 0x168]
    rcx = v9702;

    // 0x141e1f063: mov rsi, qword ptr [rbp - 0x148]
    rsi = v11412;

    // 0x141e1f06a: or rsi, qword ptr [rbp - 0x158]
    rsi = v11334;

    // 0x141e1f071: or rsi, rcx
    rsi = v13307;

    // 0x141e1f074: or rsi, rdx
    rsi = v13219;

    // 0x141e1f077: or rsi, rax
    rsi = v13298;

    // 0x141e1f07c: or rsi, r14
    rsi = v13113;

    // 0x141e1f094: mov r10, qword ptr [rbp - 0x140]
    r10 = v2985;

    // 0x141e1f09e: mov rsi, qword ptr [rbp - 0x250]
    rsi = v3825;

    // 0x141e1f0b5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3181;

    // 0x141e1f0d3: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v13387;

    // 0x141e1f0e8: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3330;

    // 0x141e1f0ef: xor rdx, rsi
    rdx = v13437;

    // 0x141e1f0f6: mov rcx, rdx
    rcx = v13448;

    // 0x141e1f0fd: mov rdi, rdx
    rdi = v13448;

    // 0x141e1f10a: mov r9, rdi
    r9 = v13477;

    // 0x141e1f117: mov r11, qword ptr [rbp - 0x230]
    r11 = v4891;

    // 0x141e1f11e: mov r8, r11
    r8 = v13488;

    // 0x141e1f121: xor r8, rdi
    r8 = v13486;

    // 0x141e1f128: mov rcx, r8
    rcx = v13499;

    // 0x141e1f12f: mov rdx, r8
    rdx = v13499;

    // 0x141e1f144: mov r14, r9
    r14 = v13532;

    // 0x141e1f15f: mov r8, r11
    r8 = v13488;

    // 0x141e1f162: xor r8, rdi
    r8 = v13563;

    // 0x141e1f169: mov rcx, r8
    rcx = v13574;

    // 0x141e1f170: mov rsi, r8
    rsi = v13574;

    // 0x141e1f18e: mov r8, r11
    r8 = v13488;

    // 0x141e1f191: xor r8, rdi
    r8 = v13621;

    // 0x141e1f198: mov rcx, r8
    rcx = v13632;

    // 0x141e1f19f: mov r9, r8
    r9 = v13632;

    // 0x141e1f1cd: mov r9, rsi
    r9 = v13690;

    // 0x141e1f1d0: mov r8, rbx
    r8 = v13397;

    // 0x141e1f1d3: mov r13, qword ptr [rbp - 0x248]
    r13 = v6029;

    // 0x141e1f1da: sub r8, r13
    r8 = t104;

    // 0x141e1f1dd: sub r8, rax
    r8 = v13703;

    // 0x141e1f1e0: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3045;

    // 0x141e1f1e7: imul r8, r15
    r8 = v13711;

    // 0x141e1f1f4: imul r12, r15
    r12 = v13429;

    // 0x141e1f21c: mov r10, r11
    r10 = v13488;

    // 0x141e1f21f: xor r10, r9
    r10 = v13783;

    // 0x141e1f226: mov rcx, r10
    rcx = v13794;

    // 0x141e1f22d: mov r14, r10
    r14 = v13794;

    // 0x141e1f237: add rax, r13
    rax = v13701;

    // 0x141e1f26d: mov r13, qword ptr [rbp - 0x100]
    r13 = v3644;

    // 0x141e1f284: or r13, rdx
    r13 = v13899;

    // 0x141e1f287: or r13, rax
    r13 = v13877;

    // 0x141e1f298: mov r8, r11
    r8 = v13488;

    // 0x141e1f29b: mov rdx, r11
    rdx = v13488;

    // 0x141e1f29e: xor rdx, rax
    rdx = v13935;

    // 0x141e1f2a5: mov rcx, rdx
    rcx = v13948;

    // 0x141e1f2ac: mov rsi, rdx
    rsi = v13948;

    // 0x141e1f2b9: mov rdi, rsi
    rdi = v13977;

    // 0x141e1f2c6: mov rsi, r11
    rsi = v13488;

    // 0x141e1f2c9: xor rsi, rdx
    rsi = v13986;

    // 0x141e1f2d0: mov rcx, rsi
    rcx = v13997;

    // 0x141e1f2d7: mov r9, rsi
    r9 = v13997;

    // 0x141e1f2f6: mov rax, rdi
    rax = v14041;

    // 0x141e1f2f9: sub rax, r13
    rax = v14059;

    // 0x141e1f313: mov rdi, r8
    rdi = v13937;

    // 0x141e1f316: xor rdi, rsi
    rdi = v14079;

    // 0x141e1f31d: mov rcx, rdi
    rcx = v14090;

    // 0x141e1f324: mov rdx, rdi
    rdx = v14090;

    // 0x141e1f338: mov rbx, r8
    rbx = v13937;

    // 0x141e1f33b: xor rbx, r10
    rbx = v14119;

    // 0x141e1f342: mov rcx, rbx
    rcx = v14130;

    // 0x141e1f349: mov rax, rbx
    rax = v14130;

    // 0x141e1f361: imul r11, qword ptr [rbp - 0x138]
    r11 = v14071;

    // 0x141e1f389: mov r10, rsi
    r10 = v14229;

    // 0x141e1f39a: mov rsi, r8
    rsi = v13937;

    // 0x141e1f39d: xor rsi, rdx
    rsi = v14244;

    // 0x141e1f3a4: mov rcx, rsi
    rcx = v14255;

    // 0x141e1f3ab: mov rdi, rsi
    rdi = v14255;

    // 0x141e1f3f8: mov rdi, r8
    rdi = v13937;

    // 0x141e1f3fb: xor rdi, rsi
    rdi = v14359;

    // 0x141e1f402: mov rcx, rdi
    rcx = v14370;

    // 0x141e1f409: mov r10, rdi
    r10 = v14370;

    // 0x141e1f468: mov rsi, r8
    rsi = v13937;

    // 0x141e1f46b: xor rsi, rdx
    rsi = v14489;

    // 0x141e1f472: mov rcx, rsi
    rcx = v14500;

    // 0x141e1f479: mov rdi, rsi
    rdi = v14500;

    // 0x141e1f494: add r11, r13
    r11 = v14181;

    // 0x141e1f497: mov rax, rdi
    rax = v14540;

    // 0x141e1f4b4: mov rsi, r8
    rsi = v13937;

    // 0x141e1f4b7: xor rsi, rdx
    rsi = v14586;

    // 0x141e1f4be: mov rcx, rsi
    rcx = v14597;

    // 0x141e1f4c5: mov rax, rsi
    rax = v14597;

    // 0x141e1f4e3: mov rsi, r8
    rsi = v13937;

    // 0x141e1f4e6: xor rsi, rdx
    rsi = v14644;

    // 0x141e1f4ed: mov rcx, rsi
    rcx = v14655;

    // 0x141e1f4f4: mov rdi, rsi
    rdi = v14655;

    // 0x141e1f52f: mov rsi, r12
    rsi = v14436;

    // 0x141e1f532: xor rsi, rdx
    rsi = v14727;

    // 0x141e1f539: mov rcx, rsi
    rcx = v14738;

    // 0x141e1f540: mov rax, rsi
    rax = v14738;

    // 0x141e1f557: mov rdi, r12
    rdi = v14436;

    // 0x141e1f55a: xor rdi, rsi
    rdi = v14774;

    // 0x141e1f561: mov rcx, rdi
    rcx = v14785;

    // 0x141e1f568: mov rbx, rdi
    rbx = v14785;

    // 0x141e1f5a4: mov rsi, r12
    rsi = v14436;

    // 0x141e1f5ae: xor rsi, rdx
    rsi = v14856;

    // 0x141e1f5b5: mov rcx, rsi
    rcx = v14878;

    // 0x141e1f5bc: mov rdi, rsi
    rdi = v14878;

    // 0x141e1f5e7: mov rsi, r12
    rsi = v14436;

    // 0x141e1f5f5: xor rsi, rdx
    rsi = v14935;

    // 0x141e1f5fc: mov rcx, rsi
    rcx = v14952;

    // 0x141e1f603: mov rdi, rsi
    rdi = v14952;

    // 0x141e1f63c: xor r8, rdx
    r8 = v15018;

    // 0x141e1f643: mov rcx, r8
    rcx = v15033;

    // 0x141e1f64a: mov rsi, r8
    rsi = v15033;

    // 0x141e1f683: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4346;

    // 0x141e1f68a: xor rdi, rdx
    rdi = v15103;

    // 0x141e1f691: mov rcx, rdi
    rcx = v15120;

    // 0x141e1f698: mov rsi, rdi
    rsi = v15120;

    // 0x141e1f6a7: add r14, r11
    r14 = v14558;

    // 0x141e1f6bf: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3045;

    // 0x141e1f6cd: mov rax, r14
    rax = v15158;

    // 0x141e1f6d3: imul rax, rcx
    rax = v15217;

    // 0x141e1f6d7: mov rcx, rsi
    rcx = v15177;

    // 0x141e1f704: mov rax, qword ptr [rbp - 0xa8]
    rax = v4652;

    // 0x141e1f719: add r14, rdx
    r14 = v15275;

    // 0x141e1f73b: mov r12, qword ptr [rbp - 0x110]
    r12 = v3330;

    // 0x141e1f754: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3902;

    // 0x141e1f75b: imul rcx, r8
    rcx = v15347;

    // 0x141e1f75f: add rcx, r9
    rcx = v15355;

    // 0x141e1f762: mov rdi, rcx
    rdi = v15359;

    // 0x141e1f779: mov rax, qword ptr [rbp - 0x2d8]
    rax = v12620;

    // 0x141e1f790: mov r15, qword ptr [rbp - 0x2e0]
    r15 = v11660;

    // 0x141e1f7bb: mov r10, r15
    r10 = v15453;

    // 0x141e1f7be: xor r10, rax
    r10 = v15460;

    // 0x141e1f7cc: mov rcx, r10
    rcx = v15471;

    // 0x141e1f7e4: mov r14, r15
    r14 = v15453;

    // 0x141e1f7e7: xor r14, rax
    r14 = v15509;

    // 0x141e1f7f5: mov rcx, r14
    rcx = v15520;

    // 0x141e1f80d: mov rsi, r15
    rsi = v15453;

    // 0x141e1f810: xor rsi, rax
    rsi = v15558;

    // 0x141e1f817: mov rcx, rsi
    rcx = v15569;

    // 0x141e1f81e: mov rdx, rsi
    rdx = v15569;

    // 0x141e1f832: xor r15, rax
    r15 = v15598;

    // 0x141e1f839: mov rcx, r15
    rcx = v15607;

    // 0x141e1f840: mov rax, r15
    rax = v15607;

    // 0x141e1f84a: mov rcx, qword ptr [rbp - 0x270]
    rcx = v4148;

    // 0x141e1f85b: or rbx, rcx
    rbx = v15371;

    // 0x141e1f85e: or rbx, qword ptr [rbp - 0x100]
    rbx = v15656;

    // 0x141e1f865: or rbx, qword ptr [rbp - 0x158]
    rbx = v15663;

    // 0x141e1f86c: imul rbx, rdi
    rbx = v15367;

    // 0x141e1f870: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3142;

    // 0x141e1f877: imul r8, rcx
    r8 = t105;

    // 0x141e1f87e: add r8, r9
    r8 = t106;

    // 0x141e1f881: add r9, rcx
    r9 = t107;

    // 0x141e1f884: mov r11, qword ptr [rbp - 0x160]
    r11 = v13899;

    // 0x141e1f88f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14471;

    // 0x141e1f893: mov rcx, rdi
    rcx = v15717;

    // 0x141e1f896: mov r13, qword ptr [rbp - 0x138]
    r13 = v3083;

    // 0x141e1f89d: or rcx, r13
    rcx = v15721;

    // 0x141e1f8a0: sub r9, r11
    r9 = v15703;

    // 0x141e1f8a3: imul r9, rcx
    r9 = v15730;

    // 0x141e1f8a7: add rbx, r12
    rbx = v15677;

    // 0x141e1f8aa: sub r8, r11
    r8 = v15695;

    // 0x141e1f8ad: add rbx, r11
    rbx = v15742;

    // 0x141e1f8b0: sub r8, r9
    r8 = t108;

    // 0x141e1f8b3: add rbx, r9
    rbx = t109;

    // 0x141e1f8b6: mov r11, qword ptr [rbp - 0x40]
    r11 = v15197;

    // 0x141e1f8c1: imul r8, r11
    r8 = v15766;

    // 0x141e1f8c5: add rbx, r8
    rbx = t110;

    // 0x141e1f8cf: mov r8, qword ptr [rbp - 0x148]
    r8 = v14438;

    // 0x141e1f8d6: or r8, qword ptr [rbp - 0x228]
    r8 = v15814;

    // 0x141e1f8dd: mov r9, qword ptr [rbp - 0x150]
    r9 = v14335;

    // 0x141e1f8e7: mov r8, qword ptr [rbp - 8]
    r8 = v14216;

    // 0x141e1f8ee: or r8, r11
    r8 = v15834;

    // 0x141e1f903: imul rcx, r8
    rcx = v15870;

    // 0x141e1f914: imul r8, qword ptr [rbp - 0x1b8]
    r8 = v3155;

    // 0x141e1f92d: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3168;

    // 0x141e1f934: imul rcx, r12
    rcx = t111;

    // 0x141e1f938: mov r8, r13
    r8 = v15721;

    // 0x141e1f93b: imul r8, r12
    r8 = v15903;

    // 0x141e1f949: imul r9, r8
    r9 = t112;

    // 0x141e1f94d: add r9, rcx
    r9 = t113;

    // 0x141e1f95a: imul rcx, r8
    rcx = t114;

    // 0x141e1f968: imul r8, r12
    r8 = t115;

    // 0x141e1f976: imul rbx, r12
    rbx = t116;

    // 0x141e1f97a: add r8, rcx
    r8 = t117;

    // 0x141e1f97d: add rbx, rcx
    rbx = t118;

    // 0x141e1f984: add r9, r8
    r9 = v15921;

    // 0x141e1f987: sub rbx, r8
    rbx = v15955;

    // 0x141e1f98a: imul rbx, r11
    rbx = v15975;

    // 0x141e1f98e: add rbx, r9
    rbx = t119;

    // 0x141e1f9f3: or rsi, rcx
    rsi = v16041;

    // 0x141e1fa17: or rcx, rsi
    rcx = v16077;

    // 0x141e1fa30: mov rdx, qword ptr [rbp - 0x310]
    rdx = v9182;

    // 0x141e1fa46: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9384;

    // 0x141e1fa69: mov rdi, rdx
    rdi = v16197;

    // 0x141e1fa6c: mov rax, rdx
    rax = v16197;

    // 0x141e1fa6f: xor rdi, rsi
    rdi = v16204;

    // 0x141e1fa76: mov rcx, rdi
    rcx = v16217;

    // 0x141e1fa7d: mov rdx, rdi
    rdx = v16217;

    // 0x141e1fa91: mov r9, rax
    r9 = v16208;

    // 0x141e1fa94: xor r9, r8
    r9 = v16246;

    // 0x141e1fa9b: mov rcx, r9
    rcx = v16257;

    // 0x141e1faa2: mov r10, r9
    r10 = v16257;

    // 0x141e1fab6: mov rbx, rax
    rbx = v16208;

    // 0x141e1fab9: xor rbx, r11
    rbx = v16286;

    // 0x141e1fac0: mov rcx, rbx
    rcx = v16297;

    // 0x141e1fac7: mov r14, rbx
    r14 = v16297;

    // 0x141e1fadb: xor rax, r15
    rax = v16326;

    // 0x141e1fae2: mov rcx, rax
    rcx = v16335;

    // 0x141e1fae9: mov r12, rax
    r12 = v16335;

    // 0x141e1fb28: or rsi, rcx
    rsi = v16395;

    // 0x141e1fb42: or rcx, rsi
    rcx = v16429;

    // 0x141e1fb58: mov rdx, qword ptr [rbp - 0x2e8]
    rdx = v11836;

    // 0x141e1fb8a: mov r8, rdx
    r8 = v16543;

    // 0x141e1fb8d: xor r8, rdi
    r8 = v16550;

    // 0x141e1fb94: mov rcx, r8
    rcx = v16561;

    // 0x141e1fb9b: mov rsi, r8
    rsi = v16561;

    // 0x141e1fbaf: mov r10, rdx
    r10 = v16543;

    // 0x141e1fbb2: xor r10, rax
    r10 = v16590;

    // 0x141e1fbb9: mov rcx, r10
    rcx = v16601;

    // 0x141e1fbc0: mov r11, r10
    r11 = v16601;

    // 0x141e1fbd4: mov r14, rdx
    r14 = v16543;

    // 0x141e1fbd7: xor r14, rbx
    r14 = v16630;

    // 0x141e1fbde: mov rcx, r14
    rcx = v16641;

    // 0x141e1fbe5: mov r15, r14
    r15 = v16641;

    // 0x141e1fbf9: xor rdx, r12
    rdx = v16670;

    // 0x141e1fc00: mov rcx, rdx
    rcx = v16679;

    // 0x141e1fc07: mov r13, rdx
    r13 = v16679;

    // 0x141e1fc50: or rcx, rax
    rcx = v16755;

    // 0x141e1fc6a: or rax, rcx
    rax = v16789;

    // 0x141e1fc70: mov rdx, qword ptr [rbp - 0x308]
    rdx = v10364;

    // 0x141e1fc80: mov rax, qword ptr [rbp - 0x60]
    rax = v10483;

    // 0x141e1fca1: mov rsi, rdx
    rsi = v16876;

    // 0x141e1fca4: xor rsi, rax
    rsi = v16883;

    // 0x141e1fcab: mov rcx, rsi
    rcx = v16894;

    // 0x141e1fcb2: mov rdi, rsi
    rdi = v16894;

    // 0x141e1fcc6: mov r10, rdx
    r10 = v16876;

    // 0x141e1fcc9: xor r10, rax
    r10 = v16923;

    // 0x141e1fcd0: mov rcx, r10
    rcx = v16934;

    // 0x141e1fcd7: mov r8, r10
    r8 = v16934;

    // 0x141e1fceb: mov r14, rdx
    r14 = v16876;

    // 0x141e1fcee: xor r14, r11
    r14 = v16963;

    // 0x141e1fcf5: mov rcx, r14
    rcx = v16974;

    // 0x141e1fcfc: mov r15, r14
    r15 = v16974;

    // 0x141e1fd10: xor rdx, r12
    rdx = v17003;

    // 0x141e1fd17: mov rcx, rdx
    rcx = v17012;

    // 0x141e1fd1e: mov r13, rdx
    r13 = v17012;

    // 0x141e1fd6d: or rcx, rax
    rcx = v17088;

    // 0x141e1fd87: or rax, rcx
    rax = v17122;

    // 0x141e1fd9d: mov rdx, qword ptr [rbp - 0x350]
    rdx = v7664;

    // 0x141e1fdb3: mov rax, qword ptr [rbp - 0x80]
    rax = v7861;

    // 0x141e1fdd4: mov rsi, rdx
    rsi = v17238;

    // 0x141e1fdd7: xor rsi, rax
    rsi = v17245;

    // 0x141e1fdde: mov rcx, rsi
    rcx = v17256;

    // 0x141e1fde5: mov rdi, rsi
    rdi = v17256;

    // 0x141e1fdf9: mov r10, rdx
    r10 = v17238;

    // 0x141e1fdfc: xor r10, rax
    r10 = v17285;

    // 0x141e1fe03: mov rcx, r10
    rcx = v17296;

    // 0x141e1fe0a: mov r8, r10
    r8 = v17296;

    // 0x141e1fe1e: mov r14, rdx
    r14 = v17238;

    // 0x141e1fe21: xor r14, r11
    r14 = v17325;

    // 0x141e1fe28: mov rcx, r14
    rcx = v17336;

    // 0x141e1fe2f: mov r15, r14
    r15 = v17336;

    // 0x141e1fe43: xor rdx, r12
    rdx = v17365;

    // 0x141e1fe4a: mov rcx, rdx
    rcx = v17374;

    // 0x141e1fe51: mov r13, rdx
    r13 = v17374;

    // 0x141e1fea1: or rcx, rax
    rcx = v17450;

    // 0x141e1febb: or rax, rcx
    rax = v17484;

    // 0x141e1fec1: mov rax, qword ptr [rbp - 0x2f0]
    rax = v12796;

    // 0x141e1fece: mov rcx, rax
    rcx = v17536;

    // 0x141e1ff11: mov rax, r8
    rax = v17602;

    // 0x141e1ff14: xor rax, rcx
    rax = v17609;

    // 0x141e1ff1b: mov rcx, rax
    rcx = v17620;

    // 0x141e1ff22: mov rsi, rax
    rsi = v17620;

    // 0x141e1ff36: mov r10, r8
    r10 = v17602;

    // 0x141e1ff39: xor r10, rdi
    r10 = v17649;

    // 0x141e1ff40: mov rcx, r10
    rcx = v17660;

    // 0x141e1ff47: mov r11, r10
    r11 = v17660;

    // 0x141e1ff5b: mov r15, r8
    r15 = v17602;

    // 0x141e1ff5e: xor r15, r14
    r15 = v17689;

    // 0x141e1ff65: mov rcx, r15
    rcx = v17700;

    // 0x141e1ff6c: mov r12, r15
    r12 = v17700;

    // 0x141e1ff80: xor r8, r13
    r8 = v17729;

    // 0x141e1ff87: mov rcx, r8
    rcx = v17738;

    // 0x141e1ff8e: mov rdx, r8
    rdx = v17738;

    // 0x141e1ffdd: or rcx, rax
    rcx = v17814;

    // 0x141e1fff7: or rax, rcx
    rax = v17848;

    // 0x141e1fffe: mov rax, qword ptr [rbp - 0x320]
    rax = v11018;

    // 0x141e2000e: mov rcx, rax
    rcx = v17902;

    // 0x141e20011: mov rax, qword ptr [rbp - 0x358]
    rax = v8574;

    // 0x141e2004a: mov rsi, rax
    rsi = v17968;

    // 0x141e2004d: xor rsi, rdx
    rsi = v17975;

    // 0x141e20054: mov rcx, rsi
    rcx = v17986;

    // 0x141e2005b: mov rdi, rsi
    rdi = v17986;

    // 0x141e2006f: mov r10, rax
    r10 = v17968;

    // 0x141e20072: xor r10, r9
    r10 = v18015;

    // 0x141e20079: mov rcx, r10
    rcx = v18026;

    // 0x141e20080: mov r8, r10
    r8 = v18026;

    // 0x141e20094: mov r14, rax
    r14 = v17968;

    // 0x141e20097: xor r14, r11
    r14 = v18055;

    // 0x141e2009e: mov rcx, r14
    rcx = v18066;

    // 0x141e200a5: mov r15, r14
    r15 = v18066;

    // 0x141e200b9: xor rax, r12
    rax = v18095;

    // 0x141e200c0: mov rcx, rax
    rcx = v18104;

    // 0x141e200c7: mov r13, rax
    r13 = v18104;

    // 0x141e20111: or rdx, rcx
    rdx = v18184;

    // 0x141e2012b: or rcx, rdx
    rcx = v18218;

    // 0x141e20140: mov rax, qword ptr [rbp - 0x330]
    rax = v10710;

    // 0x141e20156: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10838;

    // 0x141e2017a: mov rdi, rax
    rdi = v18334;

    // 0x141e2017d: xor rdi, rsi
    rdi = v18341;

    // 0x141e20184: mov rcx, rdi
    rcx = v18352;

    // 0x141e2018b: mov r8, rdi
    r8 = v18352;

    // 0x141e2019f: mov r11, rax
    r11 = v18334;

    // 0x141e201a2: xor r11, r10
    r11 = v18381;

    // 0x141e201a9: mov rcx, r11
    rcx = v18392;

    // 0x141e201b0: mov r9, r11
    r9 = v18392;

    // 0x141e201c4: mov r14, rax
    r14 = v18334;

    // 0x141e201c7: xor r14, rbx
    r14 = v18421;

    // 0x141e201ce: mov rcx, r14
    rcx = v18432;

    // 0x141e201d5: mov r15, r14
    r15 = v18432;

    // 0x141e201e9: xor rax, r12
    rax = v18461;

    // 0x141e201f0: mov rcx, rax
    rcx = v18470;

    // 0x141e201f7: mov r13, rax
    r13 = v18470;

    // 0x141e20236: or rsi, rcx
    rsi = v18530;

    // 0x141e20253: or rcx, rsi
    rcx = v18564;

    // 0x141e2026d: mov rsi, qword ptr [rbp - 0x318]
    rsi = v12013;

    // 0x141e202a3: mov rdi, rsi
    rdi = v18701;

    // 0x141e202a6: xor rdi, rax
    rdi = v18708;

    // 0x141e202ad: mov rcx, rdi
    rcx = v18719;

    // 0x141e202b4: mov rdx, rdi
    rdx = v18719;

    // 0x141e202c8: mov r9, rsi
    r9 = v18701;

    // 0x141e202cb: xor r9, r8
    r9 = v18748;

    // 0x141e202d2: mov rcx, r9
    rcx = v18759;

    // 0x141e202d9: mov r10, r9
    r10 = v18759;

    // 0x141e202ed: mov r14, rsi
    r14 = v18701;

    // 0x141e202f0: xor r14, r11
    r14 = v18788;

    // 0x141e202f7: mov rcx, r14
    rcx = v18799;

    // 0x141e202fe: mov r15, r14
    r15 = v18799;

    // 0x141e20315: xor rsi, r12
    rsi = v18835;

    // 0x141e2031c: mov rcx, rsi
    rcx = v18844;

    // 0x141e20323: mov r13, rsi
    r13 = v18844;

    // 0x141e20368: or rcx, rax
    rcx = v18913;

    // 0x141e20384: or rax, rcx
    rax = v18947;

    // 0x141e2038a: mov rax, qword ptr [rbp - 0x338]
    rax = v10644;

    // 0x141e2039a: mov rsi, qword ptr [rbp - 0x190]
    rsi = v8837;

    // 0x141e203b0: mov rax, qword ptr [rbp - 0x120]
    rax = v8938;

    // 0x141e203d4: mov rdi, rsi
    rdi = v19070;

    // 0x141e203d7: xor rdi, r12
    rdi = v19077;

    // 0x141e203de: mov rcx, rdi
    rcx = v19088;

    // 0x141e203e5: mov r8, rdi
    r8 = v19088;

    // 0x141e203f9: mov r10, rsi
    r10 = v19070;

    // 0x141e203fc: xor r10, r13
    r10 = v19117;

    // 0x141e20403: mov rcx, r10
    rcx = v19128;

    // 0x141e2040a: mov r9, r10
    r9 = v19128;

    // 0x141e2041e: mov rbx, rsi
    rbx = v19070;

    // 0x141e20421: xor rbx, r11
    rbx = v19157;

    // 0x141e20428: mov rcx, rbx
    rcx = v19168;

    // 0x141e2042f: mov r14, rbx
    r14 = v19168;

    // 0x141e20443: xor rsi, r15
    rsi = v19197;

    // 0x141e2044a: mov rcx, rsi
    rcx = v19206;

    // 0x141e20451: mov rax, rsi
    rax = v19206;

    // 0x141e20496: or rdx, rcx
    rdx = v19286;

    // 0x141e204b3: or rcx, rdx
    rcx = v19320;

    // 0x141e204c9: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v7292;

    // 0x141e204df: mov rax, qword ptr [rbp - 0x128]
    rax = v7425;

    // 0x141e20503: mov rdi, rsi
    rdi = v19443;

    // 0x141e20506: xor rdi, r13
    rdi = v19450;

    // 0x141e2050d: mov rcx, rdi
    rcx = v19461;

    // 0x141e20514: mov r8, rdi
    r8 = v19461;

    // 0x141e20528: mov r11, rsi
    r11 = v19443;

    // 0x141e2052b: xor r11, rdx
    r11 = v19490;

    // 0x141e20532: mov rcx, r11
    rcx = v19501;

    // 0x141e20539: mov r9, r11
    r9 = v19501;

    // 0x141e2054d: mov r14, rsi
    r14 = v19443;

    // 0x141e20550: xor r14, rbx
    r14 = v19530;

    // 0x141e20557: mov rcx, r14
    rcx = v19541;

    // 0x141e2055e: mov r15, r14
    r15 = v19541;

    // 0x141e20572: xor rsi, rax
    rsi = v19570;

    // 0x141e20579: mov rcx, rsi
    rcx = v19579;

    // 0x141e20580: mov r12, rsi
    r12 = v19579;

    // 0x141e205bf: or rdx, rcx
    rdx = v19639;

    // 0x141e205e6: or rax, rdx
    rax = v19673;

    // 0x141e205fb: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v7475;

    // 0x141e20611: mov rax, qword ptr [rbp - 0x90]
    rax = v7596;

    // 0x141e20635: mov r8, rsi
    r8 = v19810;

    // 0x141e20638: xor r8, rdi
    r8 = v19817;

    // 0x141e2063f: mov rcx, r8
    rcx = v19828;

    // 0x141e20646: mov rdx, r8
    rdx = v19828;

    // 0x141e2065a: mov r10, rsi
    r10 = v19810;

    // 0x141e2065d: xor r10, r9
    r10 = v19857;

    // 0x141e20664: mov rcx, r10
    rcx = v19868;

    // 0x141e2066b: mov r11, r10
    r11 = v19868;

    // 0x141e2067f: mov r15, rsi
    r15 = v19810;

    // 0x141e20682: xor r15, r14
    r15 = v19897;

    // 0x141e20689: mov rcx, r15
    rcx = v19908;

    // 0x141e20690: mov r12, r15
    r12 = v19908;

    // 0x141e20697: shr r12, cl
    r12 = v19923;

    // 0x141e206a4: xor rsi, r13
    rsi = v19937;

    // 0x141e206ab: mov rcx, rsi
    rcx = v19946;

    // 0x141e206b2: mov rax, rsi
    rax = v19946;

    // 0x141e206fa: or rdi, rcx
    rdi = v20020;

    // 0x141e20717: or rcx, rdi
    rcx = v20054;

    // 0x141e2071e: mov rsi, qword ptr [rbp - 0x360]
    rsi = v9432;

    // 0x141e2072e: mov rax, qword ptr [rbp - 0x88]
    rax = v9544;

    // 0x141e20752: mov r8, rsi
    r8 = v20148;

    // 0x141e20755: xor r8, rax
    r8 = v20155;

    // 0x141e2075c: mov rcx, r8
    rcx = v20166;

    // 0x141e20763: mov rdx, r8
    rdx = v20166;

    // 0x141e20777: mov r10, rsi
    r10 = v20148;

    // 0x141e2077a: xor r10, rdi
    r10 = v20195;

    // 0x141e20781: mov rcx, r10
    rcx = v20206;

    // 0x141e20788: mov r11, r10
    r11 = v20206;

    // 0x141e2079c: mov r15, rsi
    r15 = v20148;

    // 0x141e2079f: xor r15, r14
    r15 = v20235;

    // 0x141e207a6: mov rcx, r15
    rcx = v20246;

    // 0x141e207ad: mov r12, r15
    r12 = v20246;

    // 0x141e207c1: xor rsi, r13
    rsi = v20275;

    // 0x141e207c8: mov rcx, rsi
    rcx = v20284;

    // 0x141e207cf: mov rax, rsi
    rax = v20284;

    // 0x141e2081f: or rdi, rcx
    rdi = v20360;

    // 0x141e2083b: or rcx, rdi
    rcx = v20394;

    // 0x141e20850: mov rdi, qword ptr [rbp - 0x348]
    rdi = v12337;

    // 0x141e20866: mov rax, qword ptr [rbp - 0x30]
    rax = v12454;

    // 0x141e20887: mov r8, rdi
    r8 = v20517;

    // 0x141e2088a: xor r8, rax
    r8 = v20524;

    // 0x141e20891: mov rcx, r8
    rcx = v20535;

    // 0x141e20898: mov rdx, r8
    rdx = v20535;

    // 0x141e208ac: mov r10, rdi
    r10 = v20517;

    // 0x141e208af: xor r10, rsi
    r10 = v20564;

    // 0x141e208b6: mov rcx, r10
    rcx = v20575;

    // 0x141e208bd: mov r11, r10
    r11 = v20575;

    // 0x141e208d1: mov r15, rdi
    r15 = v20517;

    // 0x141e208d4: xor r15, r14
    r15 = v20604;

    // 0x141e208db: mov rcx, r15
    rcx = v20615;

    // 0x141e208e2: mov r12, r15
    r12 = v20615;

    // 0x141e208f6: xor rdi, r13
    rdi = v20644;

    // 0x141e208fd: mov rcx, rdi
    rcx = v20653;

    // 0x141e20904: mov rax, rdi
    rax = v20653;

    // 0x141e20953: or rsi, rcx
    rsi = v20729;

    // 0x141e20970: or rcx, rsi
    rcx = v20763;

    // 0x141e20977: mov rdi, qword ptr [rbp - 0x178]
    rdi = v12190;

    // 0x141e20987: mov rax, qword ptr [rbp - 0x78]
    rax = v12302;

    // 0x141e209a8: mov rsi, rdi
    rsi = v20857;

    // 0x141e209ab: xor rsi, rax
    rsi = v20864;

    // 0x141e209b2: mov rcx, rsi
    rcx = v20875;

    // 0x141e209b9: mov rdx, rsi
    rdx = v20875;

    // 0x141e209cd: mov r9, rdi
    r9 = v20857;

    // 0x141e209d0: xor r9, r8
    r9 = v20904;

    // 0x141e209d7: mov rcx, r9
    rcx = v20915;

    // 0x141e209de: mov r10, r9
    r10 = v20915;

    // 0x141e209f2: mov r15, rdi
    r15 = v20857;

    // 0x141e209f5: xor r15, r14
    r15 = v20944;

    // 0x141e209fc: mov rcx, r15
    rcx = v20955;

    // 0x141e20a03: mov r12, r15
    r12 = v20955;

    // 0x141e20a17: xor rdi, r13
    rdi = v20984;

    // 0x141e20a1e: mov rcx, rdi
    rcx = v20993;

    // 0x141e20a25: mov rax, rdi
    rax = v20993;

    // 0x141e20a75: or rsi, rcx
    rsi = v21069;

    // 0x141e20a91: or rcx, rsi
    rcx = v21103;

    // 0x141e20a97: mov rax, qword ptr [rbp - 0x368]
    rax = v9116;

    // 0x141e20aa7: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v7111;

    // 0x141e20ac4: mov rax, qword ptr [rbp - 0x130]
    rax = v7215;

    // 0x141e20ae1: mov rsi, rdi
    rsi = v21226;

    // 0x141e20ae4: xor rsi, rax
    rsi = v21233;

    // 0x141e20aeb: mov rcx, rsi
    rcx = v21244;

    // 0x141e20af2: mov rdx, rsi
    rdx = v21244;

    // 0x141e20b06: mov r9, rdi
    r9 = v21226;

    // 0x141e20b09: xor r9, r8
    r9 = v21273;

    // 0x141e20b10: mov rcx, r9
    rcx = v21284;

    // 0x141e20b17: mov r10, r9
    r10 = v21284;

    // 0x141e20b1e: shr r10, cl
    r10 = v21299;

    // 0x141e20b2b: mov r15, rdi
    r15 = v21226;

    // 0x141e20b2e: xor r15, r14
    r15 = v21313;

    // 0x141e20b35: mov rcx, r15
    rcx = v21324;

    // 0x141e20b3c: mov r12, r15
    r12 = v21324;

    // 0x141e20b50: xor rdi, r13
    rdi = v21353;

    // 0x141e20b57: mov rcx, rdi
    rcx = v21362;

    // 0x141e20b5e: mov rax, rdi
    rax = v21362;

    // 0x141e20b65: shr rax, cl
    rax = v21377;

    // 0x141e20bb0: or rsi, rcx
    rsi = v21445;

    // 0x141e20bcd: or rcx, rsi
    rcx = v21479;

    // 0x141e20bf1: mov r12, r15
    r12 = v21546;

    // 0x141e20bf4: xor r12, rax
    r12 = v21548;

    // 0x141e20bff: mov rcx, r12
    rcx = v21559;

    // 0x141e20c17: mov r13, r15
    r13 = v21546;

    // 0x141e20c1a: xor r13, rax
    r13 = v21597;

    // 0x141e20c28: mov rcx, r13
    rcx = v21608;

    // 0x141e20c40: mov r10, r15
    r10 = v21546;

    // 0x141e20c43: xor r10, rax
    r10 = v21646;

    // 0x141e20c4a: mov rcx, r10
    rcx = v21657;

    // 0x141e20c51: mov r9, r10
    r9 = v21657;

    // 0x141e20c65: xor r15, rax
    r15 = v21686;

    // 0x141e20c6c: mov rcx, r15
    rcx = v21695;

    // 0x141e20c73: mov r11, r15
    r11 = v21695;

    // 0x141e20cb2: mov rsi, qword ptr [rbp - 0x168]
    rsi = v14436;

    // 0x141e20cbd: add rax, rcx
    rax = v21749;

    // 0x141e20cc0: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3083;

    // 0x141e20cc7: imul rax, rdi
    rax = v21767;

    // 0x141e20cd5: mov rax, qword ptr [rbp - 0xc0]
    rax = v3194;

    // 0x141e20ce4: add rsi, rcx
    rsi = v21789;

    // 0x141e20ce7: add rax, rcx
    rax = v21789;

    // 0x141e20cea: mov r14, qword ptr [rbp - 0x50]
    r14 = v14471;

    // 0x141e20cf2: add r8, rdx
    r8 = v21827;

    // 0x141e20cf5: sub rsi, rdx
    rsi = v21809;

    // 0x141e20cf8: sub rax, rdx
    rax = v21817;

    // 0x141e20d00: add r8, rsi
    r8 = v21855;

    // 0x141e20d03: sub rax, rsi
    rax = v21847;

    // 0x141e20d0e: add rax, r8
    rax = v21859;

    // 0x141e20d22: mov rsi, qword ptr [rbp - 8]
    rsi = v15841;

    // 0x141e20d26: imul rax, rsi
    rax = v21898;

    // 0x141e20d37: imul rcx, qword ptr [rbp - 0x1f8]
    rcx = v3207;

    // 0x141e20d50: imul rax, rsi
    rax = v21931;

    // 0x141e20d61: imul rcx, qword ptr [rbp - 0x200]
    rcx = v3220;

    // 0x141e20d7a: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3233;

    // 0x141e20d81: imul rax, rdx
    rax = t120;

    // 0x141e20d85: mov rcx, rdi
    rcx = v21775;

    // 0x141e20d88: mov rbx, rdi
    rbx = v21775;

    // 0x141e20d8b: imul rcx, rdx
    rcx = v21964;

    // 0x141e20d99: imul r8, rcx
    r8 = t121;

    // 0x141e20d9d: add r8, rax
    r8 = t122;

    // 0x141e20daa: imul rdi, rcx
    rdi = t123;

    // 0x141e20db8: imul rcx, rdx
    rcx = t124;

    // 0x141e20dc6: imul rax, rdx
    rax = t125;

    // 0x141e20dca: add rcx, rdi
    rcx = t126;

    // 0x141e20dcd: add rax, rdi
    rax = t127;

    // 0x141e20dd4: add r8, rcx
    r8 = v21984;

    // 0x141e20dd7: sub rax, rcx
    rax = v22018;

    // 0x141e20dda: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15784;

    // 0x141e20dde: imul rax, rdx
    rax = v22038;

    // 0x141e20de2: add rax, r8
    rax = t128;

    // 0x141e20df6: imul rax, rsi
    rax = v22071;

    // 0x141e20e07: imul rcx, qword ptr [rbp - 0x210]
    rcx = v3246;

    // 0x141e20e20: mov r8, qword ptr [rbp - 0x218]
    r8 = v3259;

    // 0x141e20e27: imul rax, r8
    rax = t129;

    // 0x141e20e2b: mov rcx, rbx
    rcx = v21972;

    // 0x141e20e2e: imul rcx, r8
    rcx = v22104;

    // 0x141e20e32: mov rbx, r8
    rbx = v22104;

    // 0x141e20e3f: imul r8, rcx
    r8 = t130;

    // 0x141e20e43: add r8, rax
    r8 = t131;

    // 0x141e20e50: imul rax, rbx
    rax = t132;

    // 0x141e20e5e: imul rbx, rcx
    rbx = t133;

    // 0x141e20e62: add rbx, rax
    rbx = t134;

    // 0x141e20e65: or rdx, r14
    rdx = v22046;

    // 0x141e20e68: imul rdx, rbx
    rdx = v22144;

    // 0x141e20e6c: add rdx, r8
    rdx = t135;

    // 0x141e20ece: or rcx, rax
    rcx = v22217;

    // 0x141e20ef2: or rax, rcx
    rax = v22253;

    // 0x141e20eff: mov r12, qword ptr [rbp - 0xb0]
    r12 = v16150;

    // 0x141e20f06: mov rsi, r12
    rsi = v22298;

    // 0x141e20f0d: xor rsi, rdx
    rsi = v22296;

    // 0x141e20f14: mov rcx, rsi
    rcx = v22311;

    // 0x141e20f1b: mov rdi, rsi
    rdi = v22311;

    // 0x141e20f2f: mov r10, r12
    r10 = v22298;

    // 0x141e20f32: xor r10, r9
    r10 = v22340;

    // 0x141e20f39: mov rcx, r10
    rcx = v22351;

    // 0x141e20f40: mov r8, r10
    r8 = v22351;

    // 0x141e20f54: mov rbx, r12
    rbx = v22298;

    // 0x141e20f57: xor rbx, r11
    rbx = v22380;

    // 0x141e20f5e: mov rcx, rbx
    rcx = v22391;

    // 0x141e20f65: mov r14, rbx
    r14 = v22391;

    // 0x141e20f6c: shr r14, cl
    r14 = v22406;

    // 0x141e20f79: xor r12, rax
    r12 = v22420;

    // 0x141e20f80: mov rcx, r12
    rcx = v22429;

    // 0x141e20f87: mov r15, r12
    r15 = v22429;

    // 0x141e20fc6: or rsi, rcx
    rsi = v22489;

    // 0x141e20fe9: or rax, rsi
    rax = v22523;

    // 0x141e21006: mov rax, r8
    rax = v22602;

    // 0x141e21009: xor rax, rdi
    rax = v22604;

    // 0x141e21010: mov rcx, rax
    rcx = v22615;

    // 0x141e21017: mov r9, rax
    r9 = v22615;

    // 0x141e2102b: mov rbx, r8
    rbx = v22602;

    // 0x141e2102e: xor rbx, r11
    rbx = v22644;

    // 0x141e21035: mov rcx, rbx
    rcx = v22655;

    // 0x141e2103c: mov r10, rbx
    r10 = v22655;

    // 0x141e21050: mov r15, r8
    r15 = v22602;

    // 0x141e21053: xor r15, r14
    r15 = v22684;

    // 0x141e2105a: mov rcx, r15
    rcx = v22695;

    // 0x141e21061: mov r12, r15
    r12 = v22695;

    // 0x141e21075: xor r8, r13
    r8 = v22724;

    // 0x141e2107c: mov rcx, r8
    rcx = v22733;

    // 0x141e21083: mov rsi, r8
    rsi = v22733;

    // 0x141e21096: mov rdx, rcx
    rdx = v22771;

    // 0x141e210ce: or rcx, rax
    rcx = v22812;

    // 0x141e210ea: or rax, rcx
    rax = v22846;

    // 0x141e210fb: mov r13, qword ptr [rbp - 0x2c8]
    r13 = v6424;

    // 0x141e21102: mov rdi, r13
    rdi = v22898;

    // 0x141e21105: xor rdi, rax
    rdi = v22896;

    // 0x141e2110c: mov rcx, rdi
    rcx = v22909;

    // 0x141e21113: mov r8, rdi
    r8 = v22909;

    // 0x141e21127: mov r11, r13
    r11 = v22898;

    // 0x141e2112a: xor r11, r10
    r11 = v22938;

    // 0x141e21131: mov rcx, r11
    rcx = v22949;

    // 0x141e21138: mov r9, r11
    r9 = v22949;

    // 0x141e2113f: shr r9, cl
    r9 = v22964;

    // 0x141e2114c: mov r14, r13
    r14 = v22898;

    // 0x141e2114f: xor r14, rbx
    r14 = v22978;

    // 0x141e21152: imul r14, rbx
    r14 = 0x1b4628bee683d149;

    // 0x141e21156: mov rcx, r14
    rcx = v22989;

    // 0x141e2115d: mov r15, r14
    r15 = v22989;

    // 0x141e21167: movabs r12, 0xa4a2716e8aa72319
    r12 = 0xa4a2716e8aa72319;

    // 0x141e21171: xor r13, r12
    r13 = v23018;

    // 0x141e21178: mov rcx, r13
    rcx = v23027;

    // 0x141e2117f: mov rax, r13
    rax = v23027;

    // 0x141e21193: sub edx, esi
    rdx = 0xffffffff;

    // 0x141e211a9: imul r9, r10
    r9 = 0x6f8a2933a32c3bc2;

    // 0x141e211c4: xor r15, r9
    r15 = 0xe846763ccd87b140;

    // 0x141e211d4: or rsi, rcx
    rsi = v23113;

    // 0x141e211f0: or rcx, rsi
    rcx = v23147;

    // 0x141e211f3: sete bl
    rbx = 0x1;

    // 0x141e211f6: movabs rax, 0x3936d9a2b4b8b34b
    rax = 0x3936d9a2b4b8b34b;

    // 0x141e21200: mov r13, qword ptr [rbp - 0x188]
    r13 = v17191;

    // 0x141e21207: mov rdi, r13
    rdi = v23199;

    // 0x141e2120a: xor rdi, rax
    rdi = v23197;

    // 0x141e2120d: imul rdi, rax
    rdi = 0x62f0524fb161f7f9;

    // 0x141e21211: mov rcx, rdi
    rcx = v23210;

    // 0x141e21218: mov r8, rdi
    r8 = v23210;

    // 0x141e2121f: shr r8, cl
    r8 = 0x18bc149;

    // 0x141e21222: movabs r10, 0x64764493511bb72f
    r10 = 0x64764493511bb72f;

    // 0x141e2122c: mov r11, r13
    r11 = v23199;

    // 0x141e2122f: xor r11, r10
    r11 = v23239;

    // 0x141e21232: imul r11, r10
    r11 = 0x902be4e5e4fe3aa1;

    // 0x141e21236: mov rcx, r11
    rcx = v23250;

    // 0x141e21239: shr rcx, 0x3c
    rcx = 0x9;

    // 0x1403e0d87: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1403e0d8c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t136;
    *(uint8_t*)0x7fff001fee4e = t137;
    *(uint8_t*)0x7fff001fee4d = t138;
    *(uint8_t*)0x7fff001fee4c = t139;
    *(uint8_t*)0x7fff001fee4b = t140;
    *(uint8_t*)0x7fff001fee4a = t141;
    *(uint8_t*)0x7fff001fee49 = t142;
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
    *(uint8_t*)0x7fff001fee77 = t143;
    *(uint8_t*)0x7fff001fee76 = t144;
    *(uint8_t*)0x7fff001fee75 = t145;
    *(uint8_t*)0x7fff001fee74 = t146;
    *(uint8_t*)0x7fff001fee73 = t147;
    *(uint8_t*)0x7fff001fee72 = t148;
    *(uint8_t*)0x7fff001fee71 = t149;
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
    *(uint8_t*)0x7fff001fee97 = t150;
    *(uint8_t*)0x7fff001fee96 = t151;
    *(uint8_t*)0x7fff001fee95 = t152;
    *(uint8_t*)0x7fff001fee94 = t153;
    *(uint8_t*)0x7fff001fee93 = t154;
    *(uint8_t*)0x7fff001fee92 = t155;
    *(uint8_t*)0x7fff001fee91 = t156;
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
    *(uint8_t*)0x7fff001feecf = t157;
    *(uint8_t*)0x7fff001feece = t158;
    *(uint8_t*)0x7fff001feecd = t159;
    *(uint8_t*)0x7fff001feecc = t160;
    *(uint8_t*)0x7fff001feecb = t161;
    *(uint8_t*)0x7fff001feeca = t162;
    *(uint8_t*)0x7fff001feec9 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001fef2f = t171;
    *(uint8_t*)0x7fff001fef2e = t172;
    *(uint8_t*)0x7fff001fef2d = t173;
    *(uint8_t*)0x7fff001fef2c = t174;
    *(uint8_t*)0x7fff001fef2b = t175;
    *(uint8_t*)0x7fff001fef2a = t176;
    *(uint8_t*)0x7fff001fef29 = t177;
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
    *(uint8_t*)0x7fff001fef3f = t178;
    *(uint8_t*)0x7fff001fef3e = t179;
    *(uint8_t*)0x7fff001fef3d = t180;
    *(uint8_t*)0x7fff001fef3c = t181;
    *(uint8_t*)0x7fff001fef3b = t182;
    *(uint8_t*)0x7fff001fef3a = t183;
    *(uint8_t*)0x7fff001fef39 = t184;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t185;
    *(uint8_t*)0x7fff001fef46 = t186;
    *(uint8_t*)0x7fff001fef45 = t187;
    *(uint8_t*)0x7fff001fef44 = t188;
    *(uint8_t*)0x7fff001fef43 = t189;
    *(uint8_t*)0x7fff001fef42 = t190;
    *(uint8_t*)0x7fff001fef41 = t191;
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
    *(uint8_t*)0x7fff001fef67 = t192;
    *(uint8_t*)0x7fff001fef66 = t193;
    *(uint8_t*)0x7fff001fef65 = t194;
    *(uint8_t*)0x7fff001fef64 = t195;
    *(uint8_t*)0x7fff001fef63 = t196;
    *(uint8_t*)0x7fff001fef62 = t197;
    *(uint8_t*)0x7fff001fef61 = t198;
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
    *(uint8_t*)0x7fff001fef97 = t199;
    *(uint8_t*)0x7fff001fef96 = t200;
    *(uint8_t*)0x7fff001fef95 = t201;
    *(uint8_t*)0x7fff001fef94 = t202;
    *(uint8_t*)0x7fff001fef93 = t203;
    *(uint8_t*)0x7fff001fef92 = t204;
    *(uint8_t*)0x7fff001fef91 = t205;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t206;
    *(uint8_t*)0x7fff001fef9e = t207;
    *(uint8_t*)0x7fff001fef9d = t208;
    *(uint8_t*)0x7fff001fef9c = t209;
    *(uint8_t*)0x7fff001fef9b = t210;
    *(uint8_t*)0x7fff001fef9a = t211;
    *(uint8_t*)0x7fff001fef99 = t212;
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
    *(uint8_t*)0x7fff001fefb7 = t213;
    *(uint8_t*)0x7fff001fefb6 = t214;
    *(uint8_t*)0x7fff001fefb5 = t215;
    *(uint8_t*)0x7fff001fefb4 = t216;
    *(uint8_t*)0x7fff001fefb3 = t217;
    *(uint8_t*)0x7fff001fefb2 = t218;
    *(uint8_t*)0x7fff001fefb1 = t219;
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

    // 0x1403e0d96: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c6b0d5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x18;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xbd;
    *(uint8_t*)0x7fff001fee43 = 0x4e;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c6b0e6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe9;
    *(uint8_t*)0x7fff001fefde = 0xf7;
    *(uint8_t*)0x7fff001fefdd = 0xa6;
    *(uint8_t*)0x7fff001fefdc = 0x87;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0xe5;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e1d302: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e1d31a: mov eax, r8d
    *(bytes<0>*)<sym> = t220;

    // 0x141e1d31d: and eax, edx
    *(bytes<0>*)<sym> = t221;

    // 0x141e1d31f: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t222;
    *(uint8_t*)0x7fff001fee1a = t223;
    *(uint8_t*)0x7fff001fee19 = t224;
    *(uint32_t*)0x7fff001fee18 = v2799;

    // 0x141e1d327: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t225;

    // 0x141e1d32b: and r9d, edx
    *(bytes<0>*)<sym> = t226;

    // 0x141e1d335: mov ecx, ebx
    *(bytes<0>*)<sym> = t227;

    // 0x141e1d337: and ecx, edx
    *(bytes<0>*)<sym> = t228;

    // 0x141e1d339: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
    *(uint32_t*)0x7fff001fee20 = v2839;

    // 0x141e1d33e: cmp r9d, eax
    *(bytes<0>*)<sym> = t232;

    // 0x141e1d344: lea eax, [rcx + rbx]
    *(bytes<0>*)<sym> = t233;

    // 0x141e1d347: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t234;
    *(uint8_t*)0x7fff001fedf6 = t235;
    *(uint8_t*)0x7fff001fedf5 = t236;
    *(uint8_t*)0x7fff001fedf4 = t237;
    *(uint8_t*)0x7fff001fedf3 = t238;
    *(uint8_t*)0x7fff001fedf2 = t239;
    *(uint8_t*)0x7fff001fedf1 = t240;
    *(uint64_t*)0x7fff001fedf0 = v2829;

    // 0x141e1d358: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t241;
    *(uint8_t*)0x7fff001fedfe = t242;
    *(uint8_t*)0x7fff001fedfd = t243;
    *(uint8_t*)0x7fff001fedfc = t244;
    *(uint8_t*)0x7fff001fedfb = t245;
    *(uint8_t*)0x7fff001fedfa = t246;
    *(uint8_t*)0x7fff001fedf9 = t247;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141e1d360: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t248;

    // 0x141e1d36f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t249;
    *(uint8_t*)0x7fff001fee2e = t250;
    *(uint8_t*)0x7fff001fee2d = t251;
    *(uint8_t*)0x7fff001fee2c = t252;
    *(uint8_t*)0x7fff001fee2b = t253;
    *(uint8_t*)0x7fff001fee2a = t254;
    *(uint8_t*)0x7fff001fee29 = t255;
    *(uint64_t*)0x7fff001fee28 = v2914;

    // 0x141e1d373: movzx eax, cl
    *(bytes<0>*)<sym> = t256;
    *(bytes<0>*)<sym> = t257;

    // 0x141e1d39e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6c166d9161f91445;

    // 0x141e1d3a4: mov qword ptr [rbp - 0x228], rdx
    *(uint64_t*)0x7fff001fec08 = v3004;

    // 0x141e1d3b7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6c166d9161f91446;

    // 0x141e1d3ba: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xe9;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0xa6;
    *(uint8_t*)0x7fff001fecf4 = 0x87;
    *(uint8_t*)0x7fff001fecf3 = 0x90;
    *(uint8_t*)0x7fff001fecf2 = 0xe5;
    *(uint8_t*)0x7fff001fecf1 = 0x71;
    *(uint64_t*)0x7fff001fecf0 = v2985;

    // 0x141e1d3c4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3045;

    // 0x141e1d3e4: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3083;

    // 0x141e1d408: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x79;
    *(uint8_t*)0x7fff001fea8e = 0x16;
    *(uint8_t*)0x7fff001fea8d = 0x31;
    *(uint8_t*)0x7fff001fea8c = 0x35;
    *(uint8_t*)0x7fff001fea8b = 0x80;
    *(uint8_t*)0x7fff001fea8a = 0xc8;
    *(uint8_t*)0x7fff001fea89 = 0x4a;
    *(uint64_t*)0x7fff001fea88 = v3110;

    // 0x141e1d413: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x18;
    *(uint8_t*)0x7fff001feb66 = 0x18;
    *(uint8_t*)0x7fff001feb65 = 0xc7;
    *(uint8_t*)0x7fff001feb64 = 0xbd;
    *(uint8_t*)0x7fff001feb63 = 0x4e;
    *(uint8_t*)0x7fff001feb62 = 0x3;
    *(uint8_t*)0x7fff001feb61 = 0xab;
    *(uint64_t*)0x7fff001feb60 = v3129;

    // 0x141e1d41f: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t258;
    *(uint8_t*)0x7fff001fec86 = t259;
    *(uint8_t*)0x7fff001fec85 = t260;
    *(uint8_t*)0x7fff001fec84 = t261;
    *(uint8_t*)0x7fff001fec83 = t262;
    *(uint8_t*)0x7fff001fec82 = t263;
    *(uint8_t*)0x7fff001fec81 = t264;
    *(uint64_t*)0x7fff001fec80 = v3142;

    // 0x141e1d42b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3155;

    // 0x141e1d437: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t265;
    *(uint8_t*)0x7fff001fed7e = t266;
    *(uint8_t*)0x7fff001fed7d = t267;
    *(uint8_t*)0x7fff001fed7c = t268;
    *(uint8_t*)0x7fff001fed7b = t269;
    *(uint8_t*)0x7fff001fed7a = t270;
    *(uint8_t*)0x7fff001fed79 = t271;
    *(uint64_t*)0x7fff001fed78 = v3168;

    // 0x141e1d446: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3181;

    // 0x141e1d452: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3194;

    // 0x141e1d461: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t272;
    *(uint8_t*)0x7fff001fec3e = t273;
    *(uint8_t*)0x7fff001fec3d = t274;
    *(uint8_t*)0x7fff001fec3c = t275;
    *(uint8_t*)0x7fff001fec3b = t276;
    *(uint8_t*)0x7fff001fec3a = t277;
    *(uint8_t*)0x7fff001fec39 = t278;
    *(uint64_t*)0x7fff001fec38 = v3207;

    // 0x141e1d470: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t279;
    *(uint8_t*)0x7fff001fec36 = t280;
    *(uint8_t*)0x7fff001fec35 = t281;
    *(uint8_t*)0x7fff001fec34 = t282;
    *(uint8_t*)0x7fff001fec33 = t283;
    *(uint8_t*)0x7fff001fec32 = t284;
    *(uint8_t*)0x7fff001fec31 = t285;
    *(uint64_t*)0x7fff001fec30 = v3220;

    // 0x141e1d47f: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t286;
    *(uint8_t*)0x7fff001fec2e = t287;
    *(uint8_t*)0x7fff001fec2d = t288;
    *(uint8_t*)0x7fff001fec2c = t289;
    *(uint8_t*)0x7fff001fec2b = t290;
    *(uint8_t*)0x7fff001fec2a = t291;
    *(uint8_t*)0x7fff001fec29 = t292;
    *(uint64_t*)0x7fff001fec28 = v3233;

    // 0x141e1d48e: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t293;
    *(uint8_t*)0x7fff001fec26 = t294;
    *(uint8_t*)0x7fff001fec25 = t295;
    *(uint8_t*)0x7fff001fec24 = t296;
    *(uint8_t*)0x7fff001fec23 = t297;
    *(uint8_t*)0x7fff001fec22 = t298;
    *(uint8_t*)0x7fff001fec21 = t299;
    *(uint64_t*)0x7fff001fec20 = v3246;

    // 0x141e1d49d: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t300;
    *(uint8_t*)0x7fff001fec1e = t301;
    *(uint8_t*)0x7fff001fec1d = t302;
    *(uint8_t*)0x7fff001fec1c = t303;
    *(uint8_t*)0x7fff001fec1b = t304;
    *(uint8_t*)0x7fff001fec1a = t305;
    *(uint8_t*)0x7fff001fec19 = t306;
    *(uint64_t*)0x7fff001fec18 = v3259;

    // 0x141e1d4ac: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3272;

    // 0x141e1d4bb: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v3285;

    // 0x141e1d4ca: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3298;

    // 0x141e1d4d9: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v3311;

    // 0x141e1d57f: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x62;
    *(uint8_t*)0x7fff001febde = 0x8f;
    *(uint8_t*)0x7fff001febdd = 0x96;
    *(uint8_t*)0x7fff001febdc = 0x88;
    *(uint64_t*)0x7fff001febd8 = v3426;

    // 0x141e1d598: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0xf7;
    *(uint8_t*)0x7fff001fea96 = 0xa3;
    *(uint8_t*)0x7fff001fea95 = 0xd6;
    *(uint8_t*)0x7fff001fea94 = 0xf5;
    *(uint8_t*)0x7fff001fea93 = 0xfc;
    *(uint8_t*)0x7fff001fea92 = 0xdf;
    *(uint8_t*)0x7fff001fea91 = 0xd2;
    *(uint64_t*)0x7fff001fea90 = v3531;

    // 0x141e1d5af: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v3330;

    // 0x141e1d5e5: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0xae;
    *(uint8_t*)0x7fff001feaae = 0xc9;
    *(uint8_t*)0x7fff001feaad = 0xb;
    *(uint8_t*)0x7fff001feaac = 0x7c;
    *(uint8_t*)0x7fff001feaab = 0x45;
    *(uint8_t*)0x7fff001feaaa = 0x14;
    *(uint8_t*)0x7fff001feaa9 = 0x21;
    *(uint64_t*)0x7fff001feaa8 = v3622;

    // 0x141e1d5f6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3644;

    // 0x141e1d62a: lea esi, [r8 + 0x482]
    *(bytes<0>*)<sym> = t307;

    // 0x141e1d636: and esi, edx
    *(bytes<0>*)<sym> = t308;

    // 0x141e1d638: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t309;

    // 0x141e1d63b: mov eax, ebx
    *(bytes<0>*)<sym> = t227;

    // 0x141e1d63d: adc eax, 0
    *(bytes<0>*)<sym> = t310;

    // 0x141e1d649: and ecx, edx
    *(bytes<0>*)<sym> = t311;

    // 0x141e1d64b: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t312;

    // 0x141e1d64e: mov eax, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x141e1d653: movzx eax, al
    *(bytes<0>*)<sym> = t314;
    *(bytes<0>*)<sym> = t315;

    // 0x141e1d68a: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0xff;
    *(uint8_t*)0x7fff001febe6 = 0xff;
    *(uint8_t*)0x7fff001febe5 = 0xff;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint64_t*)0x7fff001febe0 = v3825;

    // 0x141e1d6a8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t316;
    *(uint8_t*)0x7fff001fee06 = t317;
    *(uint8_t*)0x7fff001fee05 = t318;
    *(uint8_t*)0x7fff001fee04 = t319;
    *(uint8_t*)0x7fff001fee03 = t320;
    *(uint8_t*)0x7fff001fee02 = t321;
    *(uint8_t*)0x7fff001fee01 = t322;
    *(uint64_t*)0x7fff001fee00 = v3805;

    // 0x141e1d6af: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t323;
    *(uint8_t*)0x7fff001fedee = t324;
    *(uint8_t*)0x7fff001feded = t325;
    *(uint8_t*)0x7fff001fedec = t326;
    *(uint8_t*)0x7fff001fedeb = t327;
    *(uint8_t*)0x7fff001fedea = t328;
    *(uint8_t*)0x7fff001fede9 = t329;
    *(uint64_t*)0x7fff001fede8 = v3879;

    // 0x141e1d6c9: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141e1d6ce: mov dword ptr [rbp - 0x108], edx
    *(uint32_t*)0x7fff001fed28 = 0xf;

    // 0x141e1d6de: mov qword ptr [rbp - 0x380], r12
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x7f;
    *(uint8_t*)0x7fff001feab4 = 0xff;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x1f;
    *(uint8_t*)0x7fff001feab1 = 0xee;
    *(uint64_t*)0x7fff001feab0 = v2673;

    // 0x141e1d784: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v4148;

    // 0x141e1d7ca: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v4228;

    // 0x141e1d86a: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4406;

    // 0x141e1d889: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1d88f: mov byte ptr [rbp - 0x22], bl
    *(uint8_t*)0x7fff001fee0e = 0x1;

    // 0x141e1d8a2: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v4346;

    // 0x141e1d8ce: mov qword ptr [rbp - 0x260], rdi
    *(uint64_t*)0x7fff001febd0 = v4434;

    // 0x141e1d8e1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1d8e8: mov dword ptr [rbp - 0x2b0], edi
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x1;
    *(uint32_t*)0x7fff001feb80 = 0x1;

    // 0x141e1d92b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1d936: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint32_t*)0x7fff001feb84 = 0x1;

    // 0x141e1d941: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4652;

    // 0x141e1d977: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3902;

    // 0x141e1d9a1: add eax, r9d
    *(bytes<0>*)<sym> = t330;

    // 0x141e1d9a9: and eax, edi
    *(bytes<0>*)<sym> = t331;

    // 0x141e1d9ad: cmp dword ptr [rbp - 0x18], eax
    *(bytes<0>*)<sym> = t332;

    // 0x141e1d9b3: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1d9b6: mov edx, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x141e1d9bf: lea r12d, [rdx + rsi]
    *(bytes<0>*)<sym> = t334;

    // 0x141e1d9d0: and esi, edi
    *(bytes<0>*)<sym> = t335;

    // 0x141e1d9d2: cmp dword ptr [rbp - 0x10], esi
    *(bytes<0>*)<sym> = t336;

    // 0x141e1d9e3: mov qword ptr [rbp - 0x230], r10
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4891;

    // 0x141e1d9ed: test edx, edx
    *(bytes<0>*)<sym> = v4839;

    // 0x141e1d9f9: movzx ecx, cl
    *(bytes<0>*)<sym> = t337;
    *(bytes<0>*)<sym> = t338;

    // 0x141e1d9fc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
    *(uint64_t*)0x7fff001fee20 = v4939;

    // 0x141e1da46: mov dword ptr [rdx + rax], r10d
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x141e1da9c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5038;

    // 0x141e1daa6: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1dabf: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1daff: lea eax, [r15 + r9]
    *(bytes<0>*)<sym> = t346;

    // 0x141e1db03: add eax, 4
    *(bytes<0>*)<sym> = t347;

    // 0x141e1db0b: and eax, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x141e1db0f: cmp eax, 4
    *(bytes<0>*)<sym> = t349;

    // 0x141e1db15: lea esi, [r12 + rdx]
    *(bytes<0>*)<sym> = t350;

    // 0x141e1db23: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t351;

    // 0x141e1db36: movzx edx, dl
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x141e1db6f: lea eax, [r15 + r9]
    *(bytes<0>*)<sym> = t346;

    // 0x141e1db73: add eax, 0x14
    *(bytes<0>*)<sym> = t354;

    // 0x141e1db7b: and eax, edx
    *(bytes<0>*)<sym> = t355;

    // 0x141e1db7f: cmp eax, 0x14
    *(bytes<0>*)<sym> = t356;

    // 0x141e1db85: add r12d, edx
    *(bytes<0>*)<sym> = t357;

    // 0x141e1db92: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t358;

    // 0x141e1dba2: movzx edx, dl
    *(bytes<0>*)<sym> = t359;
    *(bytes<0>*)<sym> = t360;

    // 0x141e1dbd6: movups xmmword ptr [rsi + rax], xmm1
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint128_t*)0x7fff001feb70 = 0x0;

    // 0x141e1dc0f: cmp sil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1dc30: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1dc44: mov word ptr [r12 + r10], dx
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint16_t*)0x7fff001feb70 = 0x1;

    // 0x141e1dce7: lea edx, [r15 + rax]
    *(bytes<0>*)<sym> = t361;

    // 0x141e1dcf0: and edx, ecx
    *(bytes<0>*)<sym> = t362;

    // 0x141e1dcf4: cmp edx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x141e1dcfd: add esi, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x141e1dd09: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t365;

    // 0x141e1dd24: movzx eax, cl
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x141e1dd2e: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = t368;
    *(uint8_t*)0x7fff001febee = t369;
    *(uint8_t*)0x7fff001febed = t370;
    *(uint8_t*)0x7fff001febec = t371;
    *(uint8_t*)0x7fff001febeb = t372;
    *(uint8_t*)0x7fff001febea = t373;
    *(uint8_t*)0x7fff001febe9 = t374;
    *(uint64_t*)0x7fff001febe8 = v6029;

    // 0x141e1dd42: mov qword ptr [rbp - 0x240], r14
    *(uint8_t*)0x7fff001febf7 = t375;
    *(uint8_t*)0x7fff001febf6 = t376;
    *(uint8_t*)0x7fff001febf5 = t377;
    *(uint8_t*)0x7fff001febf4 = t378;
    *(uint8_t*)0x7fff001febf3 = t379;
    *(uint8_t*)0x7fff001febf2 = t380;
    *(uint8_t*)0x7fff001febf1 = t381;
    *(uint64_t*)0x7fff001febf0 = v6051;

    // 0x141e1dd53: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6070;

    // 0x141e1dd5a: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141e1dd6a: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6101;

    // 0x141e1dd7c: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141e1dd98: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v6179;

    // 0x141e1ddab: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6208;

    // 0x141e1ddb4: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1ddc0: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1dde4: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v6306;

    // 0x141e1ddf3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6324;

    // 0x141e1de15: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6366;

    // 0x141e1de36: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6424;

    // 0x141e1de4a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6304;

    // 0x141e1de56: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6355;

    // 0x141e1de65: mov dword ptr [rbp - 0x1a8], r13d
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x141e1de6c: cmp r13b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1de74: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1de82: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141e1decd: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6651;

    // 0x141e1deda: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6678;

    // 0x141e1deea: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6713;

    // 0x141e1deff: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6742;

    // 0x141e1df0d: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1df1b: mov dword ptr [rbp - 0x188], r13d
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141e1df22: cmp r13b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1df2d: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141e1df46: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v6143;

    // 0x141e1df73: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141e1df8a: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x141e1dfa5: mov dword ptr [rbp - 0x284], edx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x141e1dfab: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1dfb1: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1dfbf: mov dword ptr [rbp - 0x280], eax
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x141e1dfe5: mov qword ptr [rbp - 0x1e0], rsi
    *(uint64_t*)0x7fff001fec50 = v7111;

    // 0x141e1e001: mov byte ptr [rbp - 0x21], cl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x141e1e004: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e00a: cmp r14b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e019: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7215;

    // 0x141e1e03d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6125;

    // 0x141e1e055: mov qword ptr [rbp - 0x1d8], r8
    *(uint64_t*)0x7fff001fec58 = v7292;

    // 0x141e1e087: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e097: mov byte ptr [rbp - 0x1f], sil
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x141e1e09b: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e0a3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7425;

    // 0x141e1e0d4: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v7475;

    // 0x141e1e100: mov byte ptr [rbp - 0x20], cl
    *(uint8_t*)0x7fff001fee10 = 0x0;

    // 0x141e1e103: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e10b: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e119: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7596;

    // 0x141e1e157: mov qword ptr [rbp - 0x350], rsi
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v7664;

    // 0x141e1e17d: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v7708;

    // 0x141e1e1af: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v7781;

    // 0x141e1e1c3: mov byte ptr [rbp - 0x1c], bl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x141e1e1c6: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e1ca: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e1d5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7861;

    // 0x141e1e1fd: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v7892;

    // 0x141e1e245: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v7995;

    // 0x141e1e263: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8030;

    // 0x141e1e29a: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e29f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e2db: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8235;

    // 0x141e1e2f3: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e2fe: mov dword ptr [rbp - 0x1c0], edx
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x141e1e304: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e30c: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x141e1e35f: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x141e1e365: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e369: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e374: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x141e1e3ad: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v8574;

    // 0x141e1e3cd: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v8618;

    // 0x141e1e3e2: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v8647;

    // 0x141e1e3f5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8682;

    // 0x141e1e40a: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8713;

    // 0x141e1e41e: mov byte ptr [rbp - 0x19], dl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x141e1e421: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e425: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e430: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x141e1e452: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8837;

    // 0x141e1e466: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e479: mov byte ptr [rbp - 0x1d], al
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x141e1e47c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e486: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8938;

    // 0x141e1e4de: mov qword ptr [rbp - 0x1d0], rdi
    *(uint64_t*)0x7fff001fec60 = v9058;

    // 0x141e1e4e5: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e4ec: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e4f9: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v9116;

    // 0x141e1e531: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v9182;

    // 0x141e1e555: mov dword ptr [rbp - 0x1e8], edx
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x141e1e563: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141e1e585: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141e1e596: mov byte ptr [rbp - 0x1b], dl
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x141e1e599: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e59e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e5a9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9384;

    // 0x141e1e5d5: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v9432;

    // 0x141e1e5fc: mov byte ptr [rbp - 0x1e], al
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x141e1e5ff: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e60a: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e618: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9544;

    // 0x141e1e68b: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v9678;

    // 0x141e1e6a2: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v9702;

    // 0x141e1e6bc: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e6c3: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e70f: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9887;

    // 0x141e1e737: mov dword ptr [rbp - 0x27c], r10d
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x141e1e73e: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e745: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e752: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x141e1e78a: mov dword ptr [rbp - 0x294], r9d
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x141e1e791: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e798: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e7a6: mov dword ptr [rbp - 0x290], eax
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x141e1e7ee: mov dword ptr [rbp - 0x28c], r9d
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x141e1e7f5: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e7fb: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e805: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x141e1e832: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10364;

    // 0x141e1e85c: mov byte ptr [rbp - 0x1a], r9b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x141e1e860: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e866: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e870: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10483;

    // 0x141e1e8be: mov qword ptr [rbp - 0x340], r9
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v10584;

    // 0x141e1e8c5: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e8cd: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e8d8: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v10644;

    // 0x141e1e917: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v10710;

    // 0x141e1e948: mov byte ptr [rbp - 0x58], dl
    *(uint8_t*)0x7fff001fedd8 = 0x0;

    // 0x141e1e94b: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e953: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e962: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10838;

    // 0x141e1e9bd: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v10960;

    // 0x141e1e9c4: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1e9ca: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1e9d4: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v11018;

    // 0x141e1ea4d: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v11152;

    // 0x141e1ea8a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11218;

    // 0x141e1eace: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v11296;

    // 0x141e1eaec: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v11334;

    // 0x141e1eb33: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v11412;

    // 0x141e1eb66: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v11472;

    // 0x141e1eb78: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11510;

    // 0x141e1eb92: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1eb99: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1eba2: mov qword ptr [rbp - 0x2f8], r14
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11592;

    // 0x141e1ebd1: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v11660;

    // 0x141e1ebe9: mov dword ptr [rbp - 0x29c], r14d
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x141e1ebf0: cmp r14b, dl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x141e1ebf5: cmp dl, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x141e1ec00: mov dword ptr [rbp - 0x298], eax
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x141e1ec0b: mov dword ptr [rbp - 0x274], edx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x141e1ec15: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11777;

    // 0x141e1ec40: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v11836;

    // 0x141e1ec6b: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1ec78: mov byte ptr [rbp - 0x54], dl
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x141e1ec7b: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1ec8b: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x141e1eca9: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v12013;

    // 0x141e1ecdc: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1ece4: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1ecf6: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141e1ed15: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v12190;

    // 0x141e1ed2a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1ed48: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1ed5f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12302;

    // 0x141e1ed77: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v12337;

    // 0x141e1eda4: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1edaa: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1edc4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12454;

    // 0x141e1ee06: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v12553;

    // 0x141e1ee0a: cmp dl, al
    *(bytes<0>*)<sym> = 0xe1;

    // 0x141e1ee10: cmp al, 1
    *(bytes<0>*)<sym> = 0x1e;

    // 0x141e1ee2a: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v12620;

    // 0x141e1ee73: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v12729;

    // 0x141e1ee77: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1ee7e: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141e1ee98: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v12796;

    // 0x141e1f147: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x97;
    *(uint8_t*)0x7fff001fed45 = 0x81;
    *(uint8_t*)0x7fff001fed44 = 0x84;
    *(uint8_t*)0x7fff001fed43 = 0x1a;
    *(uint8_t*)0x7fff001fed42 = 0x6a;
    *(uint8_t*)0x7fff001fed41 = 0xb;
    *(uint64_t*)0x7fff001fed40 = v13532;

    // 0x141e1f20a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x57;
    *(uint8_t*)0x7fff001fedee = 0xa3;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0xdf;
    *(uint8_t*)0x7fff001fedeb = 0xfc;
    *(uint8_t*)0x7fff001fedea = 0xfb;
    *(uint8_t*)0x7fff001fede9 = 0x7a;
    *(uint64_t*)0x7fff001fede8 = v13763;

    // 0x141e1f255: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd6;
    *(uint8_t*)0x7fff001fed4e = 0xaa;
    *(uint8_t*)0x7fff001fed4d = 0x5;
    *(uint8_t*)0x7fff001fed4c = 0x1f;
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0xce;
    *(uint8_t*)0x7fff001fed49 = 0x90;
    *(uint64_t*)0x7fff001fed48 = v13855;

    // 0x141e1f266: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13877;

    // 0x141e1f27d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13899;

    // 0x141e1f2ef: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xae;
    *(uint8_t*)0x7fff001fed3e = 0x13;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0xd4;
    *(uint8_t*)0x7fff001fed3b = 0xc5;
    *(uint8_t*)0x7fff001fed3a = 0x30;
    *(uint8_t*)0x7fff001fed39 = 0xbe;
    *(uint64_t*)0x7fff001fed38 = v14041;

    // 0x141e1f37a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb64c0699a5dbec00;

    // 0x141e1f381: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v14216;

    // 0x141e1f38c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14229;

    // 0x141e1f3d4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc60f1f82e9a5f1fe;

    // 0x141e1f3db: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14335;

    // 0x141e1f3e8: mov dword ptr [rbp - 0x258], esi
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x141e1f429: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x81935c5f6f040fd3;

    // 0x141e1f43b: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14438;

    // 0x141e1f44b: mov dword ptr [rbp - 0x250], esi
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x141e1f45a: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14471;

    // 0x141e1f48d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x73;
    *(uint8_t*)0x7fff001fed56 = 0x99;
    *(uint8_t*)0x7fff001fed55 = 0xa0;
    *(uint8_t*)0x7fff001fed54 = 0x45;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0xc1;
    *(uint8_t*)0x7fff001fed51 = 0x96;
    *(uint64_t*)0x7fff001fed50 = v14540;

    // 0x141e1f58e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1f5a7: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14436;

    // 0x141e1f5da: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1f626: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1f6b8: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x49;
    *(uint8_t*)0x7fff001fed5e = 0x29;
    *(uint8_t*)0x7fff001fed5d = 0x68;
    *(uint8_t*)0x7fff001fed5c = 0x24;
    *(uint8_t*)0x7fff001fed5b = 0x89;
    *(uint8_t*)0x7fff001fed5a = 0x6;
    *(uint8_t*)0x7fff001fed59 = 0x2e;
    *(uint64_t*)0x7fff001fed58 = v15177;

    // 0x141e1f6c9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15197;

    // 0x141e1f70e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15285;

    // 0x141e1f71c: mov qword ptr [rbp - 0x260], r14
    *(uint8_t*)0x7fff001febd7 = 0x91;
    *(uint8_t*)0x7fff001febd6 = 0x2e;
    *(uint8_t*)0x7fff001febd5 = 0xf8;
    *(uint8_t*)0x7fff001febd4 = 0xf1;
    *(uint8_t*)0x7fff001febd3 = 0x8e;
    *(uint8_t*)0x7fff001febd2 = 0xc9;
    *(uint8_t*)0x7fff001febd1 = 0x5f;
    *(uint64_t*)0x7fff001febd0 = v15307;

    // 0x141e1f72a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15326;

    // 0x141e1f76d: cmp qword ptr [rbp - 0x198], 0
    *(bytes<0>*)<sym> = v4228;

    // 0x141e1f789: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15412;

    // 0x141e1f7c5: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v15471;

    // 0x141e1f7ee: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x6b;
    *(uint8_t*)0x7fff001fecc6 = 0xba;
    *(uint8_t*)0x7fff001fecc5 = 0x1a;
    *(uint8_t*)0x7fff001fecc4 = 0x4c;
    *(uint8_t*)0x7fff001fecc3 = 0x1;
    *(uint8_t*)0x7fff001fecc2 = 0x91;
    *(uint8_t*)0x7fff001fecc1 = 0x89;
    *(uint64_t*)0x7fff001fecc0 = v15520;

    // 0x141e1f854: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v15638;

    // 0x141e1f8c8: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t382;
    *(uint8_t*)0x7fff001fed26 = t383;
    *(uint8_t*)0x7fff001fed25 = t384;
    *(uint8_t*)0x7fff001fed24 = t385;
    *(uint8_t*)0x7fff001fed23 = t386;
    *(uint8_t*)0x7fff001fed22 = t387;
    *(uint8_t*)0x7fff001fed21 = t388;
    *(uint64_t*)0x7fff001fed20 = v15795;

    // 0x141e1f8f1: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15841;

    // 0x141e1f8f5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15784;

    // 0x141e1f91c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v15886;

    // 0x141e1f991: mov qword ptr [rbp - 0x228], rbx
    *(uint8_t*)0x7fff001fec0f = t389;
    *(uint8_t*)0x7fff001fec0e = t390;
    *(uint8_t*)0x7fff001fec0d = t391;
    *(uint8_t*)0x7fff001fec0c = t392;
    *(uint8_t*)0x7fff001fec0b = t393;
    *(uint8_t*)0x7fff001fec0a = t394;
    *(uint8_t*)0x7fff001fec09 = t395;
    *(uint64_t*)0x7fff001fec08 = v15987;

    // 0x141e1fa3d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16150;

    // 0x141e1fb65: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v16498;

    // 0x141e1fdaa: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17191;

    // 0x141e1fee7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17557;

    // 0x141e2001e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v17921;

    // 0x141e2014d: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v18287;

    // 0x141e2027a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18654;

    // 0x141e203a7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19023;

    // 0x141e2045e: add dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x1ff;

    // 0x141e204d6: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v19396;

    // 0x141e205dd: mov dword ptr [rbp - 0x190], r10d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x2;
    *(uint32_t*)0x7fff001feca0 = 0x200;

    // 0x141e20608: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v19763;

    // 0x141e2085d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20470;

    // 0x141e20ab4: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21179;

    // 0x141e20bfb: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x61;
    *(uint8_t*)0x7fff001fee26 = 0x35;
    *(uint8_t*)0x7fff001fee25 = 0x87;
    *(uint8_t*)0x7fff001fee24 = 0x4e;
    *(uint8_t*)0x7fff001fee23 = 0x9c;
    *(uint8_t*)0x7fff001fee22 = 0xc6;
    *(uint8_t*)0x7fff001fee21 = 0x25;
    *(uint64_t*)0x7fff001fee20 = v21559;

    // 0x141e20c21: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = 0x32;
    *(uint8_t*)0x7fff001fec66 = 0x11;
    *(uint8_t*)0x7fff001fec65 = 0xdd;
    *(uint8_t*)0x7fff001fec64 = 0xec;
    *(uint8_t*)0x7fff001fec63 = 0x49;
    *(uint8_t*)0x7fff001fec62 = 0xbc;
    *(uint8_t*)0x7fff001fec61 = 0xe1;
    *(uint64_t*)0x7fff001fec60 = v21608;

    // 0x141e20d11: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21879;

    // 0x141e20d3f: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t396;
    *(uint8_t*)0x7fff001fec3e = t397;
    *(uint8_t*)0x7fff001fec3d = t398;
    *(uint8_t*)0x7fff001fec3c = t399;
    *(uint8_t*)0x7fff001fec3b = t400;
    *(uint8_t*)0x7fff001fec3a = t401;
    *(uint8_t*)0x7fff001fec39 = t402;
    *(uint64_t*)0x7fff001fec38 = v21916;

    // 0x141e20d69: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t403;
    *(uint8_t*)0x7fff001fec36 = t404;
    *(uint8_t*)0x7fff001fec35 = t405;
    *(uint8_t*)0x7fff001fec34 = t406;
    *(uint8_t*)0x7fff001fec33 = t407;
    *(uint8_t*)0x7fff001fec32 = t408;
    *(uint8_t*)0x7fff001fec31 = t409;
    *(uint64_t*)0x7fff001fec30 = v21947;

    // 0x141e20de5: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t410;
    *(uint8_t*)0x7fff001fec2e = t411;
    *(uint8_t*)0x7fff001fec2d = t412;
    *(uint8_t*)0x7fff001fec2c = t413;
    *(uint8_t*)0x7fff001fec2b = t414;
    *(uint8_t*)0x7fff001fec2a = t415;
    *(uint8_t*)0x7fff001fec29 = t416;
    *(uint64_t*)0x7fff001fec28 = v22052;

    // 0x141e20e0f: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t417;
    *(uint8_t*)0x7fff001fec26 = t418;
    *(uint8_t*)0x7fff001fec25 = t419;
    *(uint8_t*)0x7fff001fec24 = t420;
    *(uint8_t*)0x7fff001fec23 = t421;
    *(uint8_t*)0x7fff001fec22 = t422;
    *(uint8_t*)0x7fff001fec21 = t423;
    *(uint64_t*)0x7fff001fec20 = v22087;

    // 0x141e20e6f: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t424;
    *(uint8_t*)0x7fff001fec1e = t425;
    *(uint8_t*)0x7fff001fec1d = t426;
    *(uint8_t*)0x7fff001fec1c = t427;
    *(uint8_t*)0x7fff001fec1b = t428;
    *(uint8_t*)0x7fff001fec1a = t429;
    *(uint8_t*)0x7fff001fec19 = t430;
    *(uint64_t*)0x7fff001fec18 = v22163;
```
